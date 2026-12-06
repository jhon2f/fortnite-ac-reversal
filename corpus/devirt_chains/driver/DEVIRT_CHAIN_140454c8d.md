# Devirtualized pseudocode — chain driver_140454c8d

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140454c8d` |
| seed | `0xb00b756969eb210d` |
| insns_emulated | `3704` |
| expected_insns | `1037` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x145b` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 971 |
| raw mem_writes | 6437 |
| stmts after lifting | 2282 |
| constant-only writes before fold | 1168 |
| constant-only writes after fold  | 1168 |
| byte-stores coalesced | 117 |
| stmts killed by DCE | 554 |
| CSE duplicate RHS avoided | 58 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.49 |

## Final register state (meta.final_regs)

```
   rax = 0x8c
   rcx = 0xb
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x145d
```

## CSE common sub-expressions

```
    t1 = (v2894 - v2890)
    t2 = (v2906 - v2850)
    t3 = (v2916 + v2908)
    t4 = (v2850 + v2890)
    t5 = (v2943 + v2939)
    t6 = (v3130 & v3126)
    t7 = (0xa0 + v2983)
    t8 = (v3139 & v3126)
    t9 = (v2983 >> 0x22)
   t10 = zext<?>(v3163)
   t11 = zext<?>(v3166)
   t12 = (v3167 << 0x22)
   t13 = (v3175 | v3141)
   t14 = (v3191 - v3182)
   t15 = (v3216 - v3209)
   t16 = (v3226 + v3218)
   t17 = (v3209 + v2890)
   t18 = (v3242 + v3236)
   t19 = (v3343 + v3050)
   t20 = (v3380 + v3350)
   t21 = (v3410 - v3403)
   t22 = (v3420 + v3412)
   t23 = (v3307 - v3240)
   t24 = (v3439 + v3432)
   t25 = (v3447 - v3403)
   t26 = (v3459 - v3455)
   t27 = (v3475 + v3467)
   t28 = (v3403 + v3240)
   t29 = (v3485 + v3455)
   t30 = (v3495 + v3514)
   t31 = (0x20 + v3128)
   t32 = (v3600 & v3602)
   t33 = zext<?>(v3619)
   t34 = zext<?>(v3622)
   t35 = (v3623 << 0x22)
   t36 = (v3631 | v3604)
   t37 = (v3647 - v3638)
   t38 = (v3753 - v3746)
   t39 = (v3763 + v3755)
   t40 = (v3746 + v3493)
   t41 = (v3788 + v3773)
   t42 = (v3128 + v3804)
   t43 = (v3806 & v3602)
   t44 = zext<?>(v3823)
   t45 = (v3824 << 0x22)
   t46 = (v3839 | v3808)
   t47 = (v3855 - v3846)
   t48 = (v2898 - v3873)
   t49 = (v3888 + v3880)
   t50 = (v3873 + v3493)
   t51 = (v3902 + v3898)
   t52 = (v4191 + v3050)
   t53 = (v4208 + v4200)
   t54 = (v4216 - v4125)
   t55 = (v4232 + v4224)
   t56 = (v4109 + v2970)
   t57 = (v4242 - v4088)
   t58 = (v4250 - v4125)
   t59 = (v4258 - v4284)
   t60 = (v4276 + v4284)
   t61 = (v4296 + v4306)
   t62 = (v4902 ^ v4898)
   t63 = (v4904 * v4898)
   t64 = (v4915 >> 0x3c)
   t65 = (v4924 >> 0x20)
   t66 = (v4926 >> (zext<64>(extract<7:0>(v4917)) & 0x3f))
   t67 = (v4942 ^ v4940)
   t68 = (v4944 * v4940)
   t69 = (v4955 >> 0x3c)
   t70 = (v4964 >> 0x20)
   t71 = (v4966 >> (zext<64>(extract<7:0>(v4957)) & 0x3f))
   t72 = (v4933 ^ v4911)
   t73 = (v4980 * v4898)
   t74 = (v4973 ^ v4951)
   t75 = (v4991 * v4940)
   t76 = (v4998 ^ v4987)
   t77 = (v5078 ^ v5071)
   t78 = concat(extract<63:8>(v4951), ((v5085 == 1) ? 0x1 : 0x0))
   t79 = (v5106 ^ v5104)
   t80 = (v5108 * v5104)
   t81 = (v5119 >> 0x3c)
   t82 = (v5128 >> 0x20)
   t83 = (v5130 >> (zext<64>(extract<7:0>(v5121)) & 0x3f))
   t84 = (v5137 ^ v5115)
   t85 = (v5144 * v5104)
   t86 = (v5151 ^ v4987)
   t87 = (v5162 ^ v5155)
   t88 = concat(0x0, ((v5169 == 1) ? 0x1 : 0x0))
   t89 = (v5190 ^ v5188)
   t90 = (v5192 * v5188)
   t91 = (v5203 >> 0x3c)
   t92 = (v5212 >> 0x20)
   t93 = (v5214 >> (zext<64>(extract<7:0>(v5205)) & 0x3f))
   t94 = (v5221 ^ v5199)
   t95 = (v5228 * v5188)
   t96 = (v5235 ^ v4987)
   t97 = (v5246 ^ v5239)
   t98 = concat(extract<63:8>(v5239), ((v5253 == 1) ? 0x1 : 0x0))
   t99 = (v5274 ^ v5272)
  t100 = (v5276 * v5272)
  t101 = (v5287 >> 0x3c)
  t102 = (v5283 >> 0x20)
  t103 = (v5298 >> (zext<64>(extract<7:0>(v5291)) & 0x3f))
  t104 = (v5305 ^ v5289)
  t105 = (v5312 * v5272)
  t106 = (v5319 ^ v4987)
  t107 = (v5323 - v5330)
  t108 = (v5346 + v5338)
  t109 = zext<?>(v5356)
  t110 = concat(extract<63:8>(v5357), (((v5169 == 1) ? 0x1 : 0x0) & ((v5085 == 1) ? 0x1 : 0x0)))
  t111 = concat(extract<63:8>(v5357), ((((v5169 == 1) ? 0x1 : 0x0) & ((v5085 == 1) ? 0x1 : 0x0)) & ((v5253 == 1) ? 0x1 : 0x0)))
  t112 = zext<?>(v5374)
  t113 = zext<?>(v5377)
  t114 = (v5348 * v5378)
  t115 = (v5404 ^ v5400)
  t116 = (v5406 * v5400)
  t117 = (v5417 >> 0x3c)
  t118 = (v5426 >> 0x20)
  t119 = (v5428 >> (zext<64>(extract<7:0>(v5419)) & 0x3f))
  t120 = (v5396 + v5330)
  t121 = (v5435 ^ v5413)
  t122 = (v5450 * v5400)
  t123 = (v5463 ^ v5461)
  t124 = (v5467 * v5461)
  t125 = (v5478 >> 0x3c)
  t126 = (v5487 >> 0x20)
  t127 = (v5489 >> (zext<64>(extract<7:0>(v5480)) & 0x3f))
  t128 = (v5496 ^ v5474)
  t129 = (v5503 * v5461)
  t130 = (v5538 - v5442)
  t131 = (v5457 ^ v5510)
  t132 = (v5572 ^ v5565)
  t133 = concat(0x0, ((v5586 == 0) ? 0x1 : 0x0))
  t134 = (v5603 ^ v5601)
  t135 = (v5605 * v5601)
  t136 = (v5616 >> 0x3c)
  t137 = (v5625 >> 0x20)
  t138 = (v5627 >> (zext<64>(extract<7:0>(v5618)) & 0x3f))
  t139 = (v5634 ^ v5612)
  t140 = (v5641 * v5601)
  t141 = (v5648 ^ v5510)
  t142 = (v5659 ^ v5652)
  t143 = concat(0x0, ((v5673 == 0) ? 0x1 : 0x0))
  t144 = (v5690 ^ v5688)
  t145 = (v5694 * v5688)
  t146 = (v5705 >> 0x3c)
  t147 = (v5714 >> 0x20)
  t148 = (v5716 >> (zext<64>(extract<7:0>(v5707)) & 0x3f))
  t149 = (v5723 ^ v5701)
  t150 = (v5730 * v5688)
  t151 = (v5737 ^ v5510)
  t152 = (v5748 ^ v5741)
  t153 = concat(0x0, ((v5762 == 0) ? 0x1 : 0x0))
  t154 = (v5668 | v5581)
  t155 = (v5777 | v5757)
  t156 = concat(0x0, ((v5796 == 1) ? 0x1 : 0x0))
  t157 = (v5802 ^ v5800)
  t158 = (v5804 * v5800)
  t159 = (v5815 >> 0x3c)
  t160 = (v5824 >> 0x20)
  t161 = (v5826 >> (zext<64>(extract<7:0>(v5817)) & 0x3f))
  t162 = (v5833 ^ v5811)
  t163 = (v5840 * v5800)
  t164 = (v5847 ^ v5510)
  t165 = (v5869 - v5442)
  t166 = (v5871 - v5561)
  t167 = (v5929 + v5879)
  t168 = zext<?>(v6001)
  t169 = (v5931 * v6002)
  t170 = (v5561 + v6020)
  t171 = (v6033 + v5442)
  t172 = (v6043 - v6035)
  t173 = concat(extract<63:8>(v5701), 0x0)
  t174 = (v6307 - v5442)
  t175 = (v6314 - v5561)
  t176 = (v6322 - v6020)
  t177 = (v6330 - v6066)
  t178 = (v6346 + v6338)
  t179 = (v6035 + v2805)
  t180 = (v6356 + v6066)
  t181 = (v6372 + v6364)
  t182 = (v6458 * v6460)
  t183 = (v6476 | v5378)
  t184 = (v6497 * v6490)
  t185 = (v6462 - v6516)
  t186 = (v6524 * v6532)
  t187 = (v6540 - v6516)
  t188 = (v6549 - v6534)
  t189 = (v6565 + v6557)
  t190 = (v6516 + v6534)
  t191 = (v6534 + v6499)
  t192 = (v6466 - v6583)
  t193 = (v6575 + v6601)
  t194 = (v6591 - v6601)
  t195 = (v6633 * v6635)
  t196 = (v6635 - v6641)
  t197 = (v6651 * v6643)
  t198 = (v6641 + v6653)
  t199 = (v6637 - v6657)
  t200 = (v6665 * v6532)
  t201 = (v6679 - v6657)
  t202 = (v6686 - v6673)
  t203 = (v6702 + v6694)
  t204 = (v6653 + v6673)
  t205 = (v6643 - v6712)
  t206 = (v6673 + v6657)
  t207 = (v6720 - v6736)
  t208 = (v6728 + v6736)
  t209 = (v6801 | v6803)
  t210 = (v6814 | v6805)
  t211 = concat(0x0, (((v5673 == 0) ? 0x1 : 0x0) | ((v5586 == 0) ? 0x1 : 0x0)))
  t212 = concat(0x0, (((v5762 == 0) ? 0x1 : 0x0) | (((v5673 == 0) ? 0x1 : 0x0) | ((v5586 == 0) ? 0x1 : 0x0))))
  t213 = concat(0x0, ((((v5762 == 0) ? 0x1 : 0x0) | (((v5673 == 0) ? 0x1 : 0x0) | ((v5586 == 0) ? 0x1 : 0x0))) & 0xfe))
  t214 = zext<?>(v6888)
  t215 = (v6889 | v6878)
  t216 = (v6891 * v6791)
  t217 = (v6904 + v6898)
  t218 = (v6846 | v6878)
  t219 = (v6927 * v6920)
  t220 = (v6933 + v6929)
  t221 = (v6935 * v2970)
  t222 = (v7018 | v7020)
  t223 = (v7022 * v7010)
  t224 = (v7035 - v7029)
  t225 = (v7010 - v7029)
  t226 = (v7043 + v7061)
  t227 = (v7073 - v7061)
  t228 = (v7108 | v5039)
  t229 = (v7157 * v7149)
  t230 = (v7130 + v7164)
  t231 = -(v7168)
  t232 = (v7178 + v7147)
  t233 = (v7194 | v5548)
  t234 = (v7186 * v7196)
  t235 = (v7207 - v7168)
  t236 = (v7209 - v7203)
  t237 = (v7225 + v7217)
  t238 = (v7149 - v7203)
  t239 = (v7235 - v7164)
  t240 = (v7203 + v7168)
  t241 = (v7243 - v7259)
  t242 = (v7251 + v7259)
  t243 = (v7279 + v7271)
  t244 = (v7301 | v5080)
  t245 = (v7310 - v7312)
  t246 = concat(extract<63:8>(v7217), 0x0)
  t247 = (v7303 | v5164)
  t248 = concat(extract<63:8>(v7397), ((v7336 == 0) ? 0x1 : 0x0))
  t249 = (v7196 | v6878)
  t250 = concat(extract<63:8>(v7397), (((v7336 == 0) ? 0x1 : 0x0) & 0xfe))
  t251 = zext<?>(v7445)
  t252 = (v7423 | v7446)
  t253 = (v7448 * v7314)
  t254 = (v7455 + v7312)
  t255 = concat(extract<63:8>(v7446), ((v5085 == 1) ? 0x1 : 0x0))
  t256 = concat(extract<63:8>(v7446), (((v5085 == 1) ? 0x1 : 0x0) & ((v5253 == 1) ? 0x1 : 0x0)))
  t257 = concat(extract<63:8>(v7446), ((((v5085 == 1) ? 0x1 : 0x0) & ((v5253 == 1) ? 0x1 : 0x0)) & ((v5169 == 1) ? 0x1 : 0x0)))
  t258 = zext<?>(v7519)
  t259 = zext<?>(v7524)
  t260 = zext<?>(v7611)
  t261 = zext<?>(v7619)
  t262 = (v7691 * v7693)
  t263 = (v7709 * v7701)
  t264 = (v7695 - v7715)
  t265 = (v7725 * v7609)
  t266 = (v7739 - v7715)
  t267 = (v7715 + v7735)
  t268 = (v7741 - v7735)
  t269 = (v7735 + v7723)
  t270 = (v7701 - v7765)
  t271 = (v7749 + v7783)
  t272 = (v7773 - v7783)
  t273 = (v7826 + v5851)
  t274 = (v7828 * v7733)
  t275 = (v7838 + v7846)
  t276 = (v7887 * v7110)
  t277 = -(v7895)
  t278 = (v7907 + v7899)
  t279 = (v7899 - v7917)
  t280 = (v7929 + v7921)
  t281 = (v7931 * v7850)
  t282 = (v7921 - v7939)
  t283 = (v7951 + v7943)
  t284 = (v7943 - v7961)
  t285 = (v7973 + v7965)
  t286 = (v7987 + v7895)
  t287 = (v7995 + v7917)
  t288 = (v8003 + v7939)
  t289 = (v8011 + v7961)
  t290 = (v8035 + v8027)
  t291 = (v8037 + v6439)
  t292 = extract<63:56>(v2048)
  t293 = extract<55:48>(v2048)
  t294 = extract<47:40>(v2048)
  t295 = extract<39:32>(v2048)
  t296 = extract<31:24>(v2048)
  t297 = extract<23:16>(v2048)
  t298 = extract<15:8>(v2048)
  t299 = extract<63:56>(v2050)
  t300 = extract<55:48>(v2050)
  t301 = extract<47:40>(v2050)
  t302 = extract<39:32>(v2050)
  t303 = extract<31:24>(v2050)
  t304 = extract<23:16>(v2050)
  t305 = extract<15:8>(v2050)
  t306 = extract<63:56>(v2054)
  t307 = extract<55:48>(v2054)
  t308 = extract<47:40>(v2054)
  t309 = extract<39:32>(v2054)
  t310 = extract<31:24>(v2054)
  t311 = extract<23:16>(v2054)
  t312 = extract<15:8>(v2054)
  t313 = extract<63:56>(v2058)
  t314 = extract<55:48>(v2058)
  t315 = extract<47:40>(v2058)
  t316 = extract<39:32>(v2058)
  t317 = extract<31:24>(v2058)
  t318 = extract<23:16>(v2058)
  t319 = extract<15:8>(v2058)
  t320 = extract<63:56>(v2056)
  t321 = extract<55:48>(v2056)
  t322 = extract<47:40>(v2056)
  t323 = extract<39:32>(v2056)
  t324 = extract<31:24>(v2056)
  t325 = extract<23:16>(v2056)
  t326 = extract<15:8>(v2056)
  t327 = extract<63:56>(v2051)
  t328 = extract<55:48>(v2051)
  t329 = extract<47:40>(v2051)
  t330 = extract<39:32>(v2051)
  t331 = extract<31:24>(v2051)
  t332 = extract<23:16>(v2051)
  t333 = extract<15:8>(v2051)
  t334 = extract<63:56>(v2053)
  t335 = extract<55:48>(v2053)
  t336 = extract<47:40>(v2053)
  t337 = extract<39:32>(v2053)
  t338 = extract<31:24>(v2053)
  t339 = extract<23:16>(v2053)
  t340 = extract<15:8>(v2053)
  t341 = extract<63:56>(v2055)
  t342 = extract<55:48>(v2055)
  t343 = extract<47:40>(v2055)
  t344 = extract<39:32>(v2055)
  t345 = extract<31:24>(v2055)
  t346 = extract<23:16>(v2055)
  t347 = extract<15:8>(v2055)
  t348 = extract<63:56>(v2057)
  t349 = extract<55:48>(v2057)
  t350 = extract<47:40>(v2057)
  t351 = extract<39:32>(v2057)
  t352 = extract<31:24>(v2057)
  t353 = extract<23:16>(v2057)
  t354 = extract<15:8>(v2057)
  t355 = extract<63:56>(v2403)
  t356 = extract<55:48>(v2403)
  t357 = extract<47:40>(v2403)
  t358 = extract<39:32>(v2403)
  t359 = extract<31:24>(v2403)
  t360 = extract<23:16>(v2403)
  t361 = extract<15:8>(v2403)
  t362 = extract<63:56>(v2059)
  t363 = extract<55:48>(v2059)
  t364 = extract<47:40>(v2059)
  t365 = extract<39:32>(v2059)
  t366 = extract<31:24>(v2059)
  t367 = extract<23:16>(v2059)
  t368 = extract<15:8>(v2059)
  t369 = extract<63:56>(v2049)
  t370 = extract<55:48>(v2049)
  t371 = extract<47:40>(v2049)
  t372 = extract<39:32>(v2049)
  t373 = extract<31:24>(v2049)
  t374 = extract<23:16>(v2049)
  t375 = extract<15:8>(v2049)
  t376 = extract<63:56>(v2818)
  t377 = extract<55:48>(v2818)
  t378 = extract<47:40>(v2818)
  t379 = extract<39:32>(v2818)
  t380 = extract<31:24>(v2818)
  t381 = extract<23:16>(v2818)
  t382 = extract<15:8>(v2818)
  t383 = extract<63:56>(v2831)
  t384 = extract<55:48>(v2831)
  t385 = extract<47:40>(v2831)
  t386 = extract<39:32>(v2831)
  t387 = extract<31:24>(v2831)
  t388 = extract<23:16>(v2831)
  t389 = extract<15:8>(v2831)
  t390 = extract<63:56>(v2970)
  t391 = extract<55:48>(v2970)
  t392 = extract<47:40>(v2970)
  t393 = extract<39:32>(v2970)
  t394 = extract<31:24>(v2970)
  t395 = extract<23:16>(v2970)
  t396 = extract<15:8>(v2970)
  t397 = extract<63:56>(v3011)
  t398 = extract<55:48>(v3011)
  t399 = extract<47:40>(v3011)
  t400 = extract<39:32>(v3011)
  t401 = extract<31:24>(v3011)
  t402 = extract<23:16>(v3011)
  t403 = extract<15:8>(v3011)
  t404 = extract<63:56>(v3037)
  t405 = extract<55:48>(v3037)
  t406 = extract<47:40>(v3037)
  t407 = extract<39:32>(v3037)
  t408 = extract<31:24>(v3037)
  t409 = extract<23:16>(v3037)
  t410 = extract<15:8>(v3037)
  t411 = extract<63:56>(v3078)
  t412 = extract<55:48>(v3078)
  t413 = extract<47:40>(v3078)
  t414 = extract<39:32>(v3078)
  t415 = extract<31:24>(v3078)
  t416 = extract<23:16>(v3078)
  t417 = extract<15:8>(v3078)
  t418 = (v3141 - v3132)
  t419 = extract<31:0>(v3148)
  t420 = (v3163 + zext<?>(v3157))
  t421 = extract<63:56>(v3350)
  t422 = extract<55:48>(v3350)
  t423 = extract<47:40>(v3350)
  t424 = extract<39:32>(v3350)
  t425 = extract<31:24>(v3350)
  t426 = extract<23:16>(v3350)
  t427 = extract<15:8>(v3350)
  t428 = extract<63:56>(v3050)
  t429 = extract<55:48>(v3050)
  t430 = extract<47:40>(v3050)
  t431 = extract<39:32>(v3050)
  t432 = extract<31:24>(v3050)
  t433 = extract<23:16>(v3050)
  t434 = extract<15:8>(v3050)
  t435 = extract<63:56>(v3382)
  t436 = extract<55:48>(v3382)
  t437 = extract<47:40>(v3382)
  t438 = extract<39:32>(v3382)
  t439 = extract<31:24>(v3382)
  t440 = extract<23:16>(v3382)
  t441 = extract<15:8>(v3382)
  t442 = extract<63:56>(v3128)
  t443 = extract<55:48>(v3128)
  t444 = extract<47:40>(v3128)
  t445 = extract<39:32>(v3128)
  t446 = extract<31:24>(v3128)
  t447 = extract<23:16>(v3128)
  t448 = extract<15:8>(v3128)
  t449 = (v3604 - v3132)
  t450 = (v3619 + zext<?>(v3613))
  t451 = extract<63:56>(v3493)
  t452 = extract<55:48>(v3493)
  t453 = extract<47:40>(v3493)
  t454 = extract<39:32>(v3493)
  t455 = extract<31:24>(v3493)
  t456 = extract<23:16>(v3493)
  t457 = extract<15:8>(v3493)
  t458 = (v3808 - v3804)
  t459 = (extract<31:0>(v3148) + zext<?>(v3817))
  t460 = extract<63:56>(v5080)
  t461 = extract<55:48>(v5080)
  t462 = extract<47:40>(v5080)
  t463 = extract<39:32>(v5080)
  t464 = extract<31:24>(v5080)
  t465 = extract<23:16>(v5080)
  t466 = extract<15:8>(v5080)
  t467 = ((v5085 == 1) ? 0x1 : 0x0)
  t468 = extract<63:56>(v5164)
  t469 = extract<55:48>(v5164)
  t470 = extract<47:40>(v5164)
  t471 = extract<39:32>(v5164)
  t472 = extract<31:24>(v5164)
  t473 = extract<23:16>(v5164)
  t474 = extract<15:8>(v5164)
  t475 = ((v5169 == 1) ? 0x1 : 0x0)
  t476 = extract<63:56>(v5248)
  t477 = extract<55:48>(v5248)
  t478 = extract<47:40>(v5248)
  t479 = extract<39:32>(v5248)
  t480 = extract<31:24>(v5248)
  t481 = extract<23:16>(v5248)
  t482 = extract<15:8>(v5248)
  t483 = ((v5253 == 1) ? 0x1 : 0x0)
  t484 = extract<31:0>(v5182)
  t485 = ((((v5169 == 1) ? 0x1 : 0x0) & ((v5085 == 1) ? 0x1 : 0x0)) & ((v5253 == 1) ? 0x1 : 0x0))
  t486 = zext<?>(v5373)
  t487 = (v5374 & 0x1)
  t488 = extract<63:56>(v5378)
  t489 = extract<55:48>(v5378)
  t490 = extract<47:40>(v5378)
  t491 = extract<39:32>(v5378)
  t492 = extract<31:24>(v5377)
  t493 = extract<23:16>(v5377)
  t494 = extract<15:8>(v5377)
  t495 = extract<63:56>(v5851)
  t496 = extract<55:48>(v5851)
  t497 = extract<47:40>(v5851)
  t498 = extract<39:32>(v5851)
  t499 = extract<31:24>(v5851)
  t500 = extract<23:16>(v5851)
  t501 = extract<15:8>(v5851)
  t502 = (extract<31:0>(v5798) & 0x1)
  t503 = extract<63:56>(v6002)
  t504 = extract<55:48>(v6002)
  t505 = extract<47:40>(v6002)
  t506 = extract<39:32>(v6002)
  t507 = extract<31:24>(v6001)
  t508 = extract<23:16>(v6001)
  t509 = extract<15:8>(v6001)
  t510 = extract<63:56>(v6439)
  t511 = extract<55:48>(v6439)
  t512 = extract<47:40>(v6439)
  t513 = extract<39:32>(v6439)
  t514 = extract<31:24>(v6439)
  t515 = extract<23:16>(v6439)
  t516 = extract<15:8>(v6439)
  t517 = extract<63:56>(v6490)
  t518 = extract<55:48>(v6490)
  t519 = extract<47:40>(v6490)
  t520 = extract<39:32>(v6490)
  t521 = extract<31:24>(v6490)
  t522 = extract<23:16>(v6490)
  t523 = extract<15:8>(v6490)
  t524 = ((((v5762 == 0) ? 0x1 : 0x0) | (((v5673 == 0) ? 0x1 : 0x0) | ((v5586 == 0) ? 0x1 : 0x0))) & 0xfe)
  t525 = zext<?>(v6887)
  t526 = extract<63:56>(v7089)
  t527 = extract<55:48>(v7089)
  t528 = extract<47:40>(v7089)
  t529 = extract<39:32>(v7089)
  t530 = extract<31:24>(v7089)
  t531 = extract<23:16>(v7089)
  t532 = extract<15:8>(v7089)
  t533 = extract<63:56>(v7110)
  t534 = extract<55:48>(v7110)
  t535 = extract<47:40>(v7110)
  t536 = extract<39:32>(v7110)
  t537 = extract<31:24>(v7110)
  t538 = extract<23:16>(v7110)
  t539 = extract<15:8>(v7110)
  t540 = extract<63:56>(v7340)
  t541 = extract<55:48>(v7340)
  t542 = extract<47:40>(v7340)
  t543 = extract<39:32>(v7340)
  t544 = extract<31:24>(v7340)
  t545 = extract<23:16>(v7340)
  t546 = extract<15:8>(v7340)
  t547 = extract<63:56>(v6625)
  t548 = extract<55:48>(v6625)
  t549 = extract<47:40>(v6625)
  t550 = extract<39:32>(v6625)
  t551 = extract<31:24>(v6625)
  t552 = extract<23:16>(v6625)
  t553 = extract<15:8>(v6625)
  t554 = extract<63:56>(v6760)
  t555 = extract<55:48>(v6760)
  t556 = extract<47:40>(v6760)
  t557 = extract<39:32>(v6760)
  t558 = extract<31:24>(v6760)
  t559 = extract<23:16>(v6760)
  t560 = extract<15:8>(v6760)
  t561 = extract<63:56>(v6912)
  t562 = extract<55:48>(v6912)
  t563 = extract<47:40>(v6912)
  t564 = extract<39:32>(v6912)
  t565 = extract<31:24>(v6912)
  t566 = extract<23:16>(v6912)
  t567 = extract<15:8>(v6912)
  t568 = extract<63:56>(v6943)
  t569 = extract<55:48>(v6943)
  t570 = extract<47:40>(v6943)
  t571 = extract<39:32>(v6943)
  t572 = extract<31:24>(v6943)
  t573 = extract<23:16>(v6943)
  t574 = extract<15:8>(v6943)
  t575 = extract<63:56>(v7397)
  t576 = extract<55:48>(v7397)
  t577 = extract<47:40>(v7397)
  t578 = extract<39:32>(v7397)
  t579 = extract<31:24>(v7397)
  t580 = extract<23:16>(v7397)
  t581 = extract<15:8>(v7397)
  t582 = extract<63:56>(v7293)
  t583 = extract<55:48>(v7293)
  t584 = extract<47:40>(v7293)
  t585 = extract<39:32>(v7293)
  t586 = extract<31:24>(v7293)
  t587 = extract<23:16>(v7293)
  t588 = extract<15:8>(v7293)
  t589 = (((v7336 == 0) ? 0x1 : 0x0) & 0xfe)
  t590 = zext<?>(v7444)
  t591 = extract<63:56>(v7459)
  t592 = extract<55:48>(v7459)
  t593 = extract<47:40>(v7459)
  t594 = extract<39:32>(v7459)
  t595 = extract<31:24>(v7459)
  t596 = extract<23:16>(v7459)
  t597 = extract<15:8>(v7459)
  t598 = ((((v5085 == 1) ? 0x1 : 0x0) & ((v5253 == 1) ? 0x1 : 0x0)) & ((v5169 == 1) ? 0x1 : 0x0))
  t599 = zext<?>(v7518)
  t600 = (v7519 & 0x1)
  t601 = (0x1 | v6001)
  t602 = (v7611 | v7524)
  t603 = extract<63:56>(v7807)
  t604 = extract<55:48>(v7807)
  t605 = extract<47:40>(v7807)
  t606 = extract<39:32>(v7807)
  t607 = extract<31:24>(v7807)
  t608 = extract<23:16>(v7807)
  t609 = extract<15:8>(v7807)
  t610 = extract<63:56>(v7852)
  t611 = extract<55:48>(v7852)
  t612 = extract<47:40>(v7852)
  t613 = extract<39:32>(v7852)
  t614 = extract<31:24>(v7852)
  t615 = extract<23:16>(v7852)
  t616 = extract<15:8>(v7852)
  t617 = extract<7:0>(v8113)
  t618 = (0x2 * extract<7:0>(v8113))
  t619 = (0x3 * extract<7:0>(v8113))
  t620 = (0x4 * extract<7:0>(v8113))
  t621 = (0x5 * extract<7:0>(v8113))
  t622 = (0x6 * extract<7:0>(v8113))
  t623 = (0x7 * extract<7:0>(v8113))
  t624 = (0x8 * extract<7:0>(v8113))
  t625 = (0x9 * extract<7:0>(v8113))
  t626 = (0xa * extract<7:0>(v8113))
  t627 = (0xb * extract<7:0>(v8113))
  t628 = (0xc * extract<7:0>(v8113))
  t629 = (0xd * extract<7:0>(v8113))
  t630 = (0xe * extract<7:0>(v8113))
  t631 = (0xf * extract<7:0>(v8113))
  t632 = (0x10 * extract<7:0>(v8113))
  t633 = (0x11 * extract<7:0>(v8113))
  t634 = (0x12 * extract<7:0>(v8113))
  t635 = (0x13 * extract<7:0>(v8113))
  t636 = (0x14 * extract<7:0>(v8113))
  t637 = (0x15 * extract<7:0>(v8113))
  t638 = (0x16 * extract<7:0>(v8113))
  t639 = (0x17 * extract<7:0>(v8113))
  t640 = (0x18 * extract<7:0>(v8113))
  t641 = (0x19 * extract<7:0>(v8113))
  t642 = (0x1a * extract<7:0>(v8113))
  t643 = (0x1b * extract<7:0>(v8113))
  t644 = (0x1c * extract<7:0>(v8113))
  t645 = (0x1d * extract<7:0>(v8113))
  t646 = (0x1e * extract<7:0>(v8113))
  t647 = (0x1f * extract<7:0>(v8113))
  t648 = (0x20 * extract<7:0>(v8113))
  t649 = (0x21 * extract<7:0>(v8113))
  t650 = (0x22 * extract<7:0>(v8113))
  t651 = (0x23 * extract<7:0>(v8113))
  t652 = (0x24 * extract<7:0>(v8113))
  t653 = (0x25 * extract<7:0>(v8113))
  t654 = (0x26 * extract<7:0>(v8113))
  t655 = (0x27 * extract<7:0>(v8113))
  t656 = (0x28 * extract<7:0>(v8113))
  t657 = (0x29 * extract<7:0>(v8113))
  t658 = (0x2a * extract<7:0>(v8113))
  t659 = (0x2b * extract<7:0>(v8113))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14202cb75: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140e0adef: mov rbp, rsp
    rbp = v2783;

    // 0x140e0adf9: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x140e0ae04: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x140e0ae0d: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x140e0ae19: mov rdi, r12
    rdi = v2673;

    // 0x140e0ae1c: mov r14, qword ptr [r12 + 0x1a0]
    r14 = v2744;

    // 0x140e0ae56: mov r15, qword ptr [rdi + 0x158]
    r15 = v2059;

    // 0x140e0ae64: mov r13, rax
    r13 = v2892;

    // 0x140e0ae67: mov rcx, rax
    rcx = v2892;

    // 0x140e0ae6a: sub r13, r15
    r13 = t1;

    // 0x140e0ae6d: mov rdx, r13
    rdx = v2898;

    // 0x140e0ae70: sub rdx, r8
    rdx = t2;

    // 0x140e0ae7d: add rsi, rdx
    rsi = t3;

    // 0x140e0ae88: imul rsi, r12
    rsi = v2918;

    // 0x140e0ae8c: add r8, r15
    r8 = t4;

    // 0x140e0ae8f: add r8, rsi
    r8 = t5;

    // 0x140e0ae99: mov rax, qword ptr [rdi + 0x50]
    rax = v2054;

    // 0x140e0aea4: mov r10, qword ptr [rdi + 0x88]
    r10 = v2058;

    // 0x140e0aeab: mov rax, qword ptr [rdi + 0xa8]
    rax = v2315;

    // 0x140e0aeb6: mov rax, qword ptr [rdi + 0xc0]
    rax = v2390;

    // 0x140e0aec4: mov rax, qword ptr [rdi + 0xe8]
    rax = v2051;

    // 0x140e0aecf: mov rdx, qword ptr [rdi + 0xf0]
    rdx = v2406;

    // 0x140e0aedd: mov rax, qword ptr [rdi + 0x100]
    rax = v2055;

    // 0x140e0aeeb: mov rsi, qword ptr [rdi + 0x120]
    rsi = v2057;

    // 0x140e0af0e: mov rax, qword ptr [rdi + 0x170]
    rax = v2049;

    // 0x140e0af1c: mov rax, qword ptr [rdi + 0x198]
    rax = v2729;

    // 0x140e0af4d: mov rdi, r10
    rdi = v2983;

    // 0x140e0af50: mov r8, r10
    r8 = v2983;

    // 0x140e0af53: and r8, rax
    r8 = t6;

    // 0x140e0af56: lea r9, [r10 + 0xa0]
    r9 = t7;

    // 0x140e0af5d: and r9, rax
    r9 = t8;

    // 0x140e0af60: shr r10, 0x22
    r10 = t9;

    // 0x140e0af67: mov r11d, r10d
    r11 = t10;

    // 0x140e0af6a: adc r11d, 0
    r11 = t11;

    // 0x140e0af6e: shl r11, 0x22
    r11 = t12;

    // 0x140e0af72: or r11, r9
    r11 = t13;

    // 0x140e0af75: mov rax, rcx
    rax = v2896;

    // 0x140e0af78: mov r9, rcx
    r9 = v2896;

    // 0x140e0af7b: sub r9, r11
    r9 = t14;

    // 0x140e0af7e: imul r9, r12
    r9 = v3193;

    // 0x140e0af94: mov r11, r13
    r11 = v2898;

    // 0x140e0af97: sub r11, r9
    r11 = t15;

    // 0x140e0afa4: add rbx, r11
    rbx = t16;

    // 0x140e0afa7: imul rbx, r12
    rbx = v3228;

    // 0x140e0afab: mov rcx, r15
    rcx = v2890;

    // 0x140e0afae: add r9, r15
    r9 = t17;

    // 0x140e0afb1: add r9, rbx
    r9 = t18;

    // 0x140e0afe2: mov r15, qword ptr [rbp - 0x10]
    r15 = v2985;

    // 0x140e0afe6: mov r11, r15
    r11 = v3307;

    // 0x140e0affc: imul r9, rdx
    r9 = v3329;

    // 0x140e0b00d: add rbx, rsi
    rbx = t19;

    // 0x140e0b028: add r11, rbx
    r11 = t20;

    // 0x140e0b03c: mov r11, r13
    r11 = v2898;

    // 0x140e0b03f: sub r11, r9
    r11 = t21;

    // 0x140e0b04c: add rbx, r11
    rbx = t22;

    // 0x140e0b05c: sub r15, rcx
    r15 = t23;

    // 0x140e0b05f: add r15, r11
    r15 = t24;

    // 0x140e0b062: imul rbx, r12
    rbx = v3422;

    // 0x140e0b066: sub r15, r9
    r15 = t25;

    // 0x140e0b069: sub r15, rbx
    r15 = t26;

    // 0x140e0b076: add r11, r15
    r11 = t27;

    // 0x140e0b079: add r9, rcx
    r9 = t28;

    // 0x140e0b07c: mov rax, rcx
    rax = v3240;

    // 0x140e0b07f: add r9, rbx
    r9 = t29;

    // 0x140e0b086: imul r11, rdx
    r11 = v3477;

    // 0x140e0b08a: add r9, r11
    r9 = t30;

    // 0x140e0b0c7: lea r9, [rdi + 0x20]
    r9 = t31;

    // 0x140e0b0d5: and r9, rdx
    r9 = t32;

    // 0x140e0b0db: mov r8d, r10d
    r8 = t33;

    // 0x140e0b0de: adc r8d, 0
    r8 = t34;

    // 0x140e0b0e2: shl r8, 0x22
    r8 = t35;

    // 0x140e0b0e6: or r8, r9
    r8 = t36;

    // 0x140e0b0f0: mov r9, rcx
    r9 = v3645;

    // 0x140e0b0f3: sub r9, r8
    r9 = t37;

    // 0x140e0b0f6: imul r9, r12
    r9 = v3649;

    // 0x140e0b0fe: mov r9, r8
    r9 = v3661;

    // 0x140e0b10e: add r11, r8
    r11 = v3672;

    // 0x140e0b114: mov rbx, r8
    rbx = v3661;

    // 0x140e0b12b: mov r9, rcx
    r9 = v3645;

    // 0x140e0b131: imul r9, r12
    r9 = v3730;

    // 0x140e0b147: mov r11, r13
    r11 = v2898;

    // 0x140e0b14a: sub r11, r9
    r11 = t38;

    // 0x140e0b157: add r15, r11
    r15 = t39;

    // 0x140e0b15a: imul r15, r12
    r15 = v3765;

    // 0x140e0b165: add r9, rax
    r9 = t40;

    // 0x140e0b168: add r9, r15
    r9 = t41;

    // 0x140e0b171: lea r15, [rdi + r11]
    r15 = t42;

    // 0x140e0b175: and r15, rdx
    r15 = t43;

    // 0x140e0b17b: adc r10d, 0
    r10 = t44;

    // 0x140e0b18e: shl r10, 0x22
    r10 = t45;

    // 0x140e0b192: or r10, r15
    r10 = t46;

    // 0x140e0b195: mov rdx, rcx
    rdx = v3645;

    // 0x140e0b198: mov r9, rcx
    r9 = v3645;

    // 0x140e0b19b: sub r9, r10
    r9 = t47;

    // 0x140e0b19e: imul r9, r12
    r9 = v3857;

    // 0x140e0b1b3: sub r13, r9
    r13 = t48;

    // 0x140e0b1c0: add r11, r13
    r11 = t49;

    // 0x140e0b1c3: imul r11, r12
    r11 = v3890;

    // 0x140e0b1c7: add r9, rax
    r9 = t50;

    // 0x140e0b1ca: add r9, r11
    r9 = t51;

    // 0x140e0b1d7: mov rdi, qword ptr [rbp - 0x20]
    rdi = v3104;

    // 0x140e0b1e5: or rcx, rdi
    rcx = v3929;

    // 0x140e0b1f3: or rax, r10
    rax = v3956;

    // 0x140e0b228: mov rdi, rdx
    rdi = v3853;

    // 0x140e0b22b: mov r13, rdx
    r13 = v3853;

    // 0x140e0b22e: mov r11, qword ptr [rbp - 0x98]
    r11 = v2998;

    // 0x140e0b238: mov r9, rdi
    r9 = v4023;

    // 0x140e0b24b: imul r10, r12
    r10 = v4043;

    // 0x140e0b267: mov rax, r11
    rax = v4021;

    // 0x140e0b26a: mov rcx, r11
    rcx = v4021;

    // 0x140e0b28d: imul rdi, r12
    rdi = v4117;

    // 0x140e0b2cd: mov rbx, rax
    rbx = v4090;

    // 0x140e0b2d3: add r11, rsi
    r11 = t52;

    // 0x140e0b2d6: add r11, rbx
    r11 = t53;

    // 0x140e0b2d9: sub r11, rdi
    r11 = t54;

    // 0x140e0b2e6: add rbx, r11
    rbx = t55;

    // 0x140e0b2e9: add r10, qword ptr [rbp - 0x90]
    r10 = t56;

    // 0x140e0b2f0: sub r10, rcx
    r10 = t57;

    // 0x140e0b2f3: sub r10, rdi
    r10 = t58;

    // 0x140e0b2f9: mov r11, rcx
    r11 = v4088;

    // 0x140e0b2ff: imul rbx, rdx
    rbx = v4234;

    // 0x140e0b303: sub r10, rbx
    r10 = t59;

    // 0x140e0b306: add r9, rbx
    r9 = t60;

    // 0x140e0b309: mov rbx, qword ptr [rbp - 0x38]
    rbx = v3296;

    // 0x140e0b30d: imul r10, rbx
    r10 = v4288;

    // 0x140e0b311: add r9, r10
    r9 = t61;

    // 0x140e0b336: mov rsi, qword ptr [rbp - 0x10]
    rsi = v2985;

    // 0x140e0b33a: mov rcx, r13
    rcx = v4019;

    // 0x140e0b350: imul rdi, r12
    rdi = v4364;

    // 0x140e0b354: mov r13, r12
    r13 = v2888;

    // 0x140e0b364: mov r12, r14
    r12 = v2846;

    // 0x140e0b380: imul r9, rbx
    r9 = v4407;

    // 0x140e0b3b8: add rdx, r10
    rdx = v4473;

    // 0x140e0b3bb: imul rdx, rbx
    rdx = v4499;

    // 0x140e0b3d3: mov rdx, r8
    rdx = v3661;

    // 0x140e0b3d6: xor rdx, rax
    rdx = v4530;

    // 0x140e0b3dd: mov rcx, rdx
    rcx = v4541;

    // 0x140e0b3e4: mov rdi, rdx
    rdi = v4541;

    // 0x140e0b3fb: mov r11, r8
    r11 = v3661;

    // 0x140e0b3fe: xor r11, r9
    r11 = v4577;

    // 0x140e0b405: mov rcx, r11
    rcx = v4588;

    // 0x140e0b40c: mov rdx, r11
    rdx = v4588;

    // 0x140e0b42e: mov r11, r8
    r11 = v3661;

    // 0x140e0b431: xor r11, r9
    r11 = v4639;

    // 0x140e0b438: mov rcx, r11
    rcx = v4650;

    // 0x140e0b43f: mov rbx, r11
    rbx = v4650;

    // 0x140e0b47d: mov r9, r8
    r9 = v3661;

    // 0x140e0b480: xor r9, rdi
    r9 = v4723;

    // 0x140e0b487: mov rcx, r9
    rcx = v4734;

    // 0x140e0b48e: mov r11, r9
    r11 = v4734;

    // 0x140e0b495: shr r11, cl
    r11 = v4749;

    // 0x140e0b4c2: xor r8, rdi
    r8 = v4807;

    // 0x140e0b4c9: mov rcx, r8
    rcx = v4816;

    // 0x140e0b4d0: mov r9, r8
    r9 = v4816;

    // 0x140e0b508: mov r10, qword ptr [rbp - 0x28]
    r10 = v3128;

    // 0x140e0b50c: mov r9, r10
    r9 = v4900;

    // 0x140e0b50f: xor r9, r8
    r9 = t62;

    // 0x140e0b512: imul r9, r8
    r9 = t63;

    // 0x140e0b516: mov rcx, r9
    rcx = v4911;

    // 0x140e0b519: shr rcx, 0x3c
    rcx = t64;

    // 0x140e0b51d: mov rdi, r9
    rdi = v4911;

    // 0x140e0b520: shr rdi, 0x20
    rdi = t65;

    // 0x140e0b524: shr rdi, cl
    rdi = t66;

    // 0x140e0b531: mov rbx, r10
    rbx = v4900;

    // 0x140e0b534: xor rbx, r11
    rbx = t67;

    // 0x140e0b537: imul rbx, r11
    rbx = t68;

    // 0x140e0b53b: mov rcx, rbx
    rcx = v4951;

    // 0x140e0b53e: shr rcx, 0x3c
    rcx = t69;

    // 0x140e0b542: mov r15, rbx
    r15 = v4951;

    // 0x140e0b545: shr r15, 0x20
    r15 = t70;

    // 0x140e0b549: shr r15, cl
    r15 = t71;

    // 0x140e0b54c: xor rdi, r9
    rdi = t72;

    // 0x140e0b54f: imul rdi, r8
    rdi = t73;

    // 0x140e0b553: xor r15, rbx
    r15 = t74;

    // 0x140e0b556: imul r15, r11
    r15 = t75;

    // 0x140e0b582: sub rdx, rax
    rdx = v5057;

    // 0x140e0b585: imul rdx, rcx
    rdx = v5059;

    // 0x140e0b589: xor r15, rdi
    r15 = t76;

    // 0x140e0b596: xor rcx, r15
    rcx = t77;

    // 0x140e0b5a0: sete bl
    rbx = t78;

    // 0x140e0b5b0: mov r9, r10
    r9 = v4900;

    // 0x140e0b5b3: xor r9, r8
    r9 = t79;

    // 0x140e0b5b6: imul r9, r8
    r9 = t80;

    // 0x140e0b5ba: mov rcx, r9
    rcx = v5115;

    // 0x140e0b5bd: shr rcx, 0x3c
    rcx = t81;

    // 0x140e0b5c1: mov r11, r9
    r11 = v5115;

    // 0x140e0b5c4: shr r11, 0x20
    r11 = t82;

    // 0x140e0b5c8: shr r11, cl
    r11 = t83;

    // 0x140e0b5cb: xor r11, r9
    r11 = t84;

    // 0x140e0b5ce: imul r11, r8
    r11 = t85;

    // 0x140e0b5d2: xor r11, rdi
    r11 = t86;

    // 0x140e0b5df: xor rcx, r11
    rcx = t87;

    // 0x140e0b5e9: sete sil
    rsi = t88;

    // 0x140e0b5fb: mov r9, r10
    r9 = v4900;

    // 0x140e0b5fe: xor r9, r8
    r9 = t89;

    // 0x140e0b601: imul r9, r8
    r9 = t90;

    // 0x140e0b605: mov rcx, r9
    rcx = v5199;

    // 0x140e0b608: shr rcx, 0x3c
    rcx = t91;

    // 0x140e0b60c: mov r11, r9
    r11 = v5199;

    // 0x140e0b60f: shr r11, 0x20
    r11 = t92;

    // 0x140e0b613: shr r11, cl
    r11 = t93;

    // 0x140e0b616: xor r11, r9
    r11 = t94;

    // 0x140e0b619: imul r11, r8
    r11 = t95;

    // 0x140e0b61d: xor r11, rdi
    r11 = t96;

    // 0x140e0b62a: xor rcx, r11
    rcx = t97;

    // 0x140e0b634: sete r11b
    r11 = t98;

    // 0x140e0b646: mov r9, r10
    r9 = v4900;

    // 0x140e0b649: xor r9, r8
    r9 = t99;

    // 0x140e0b64c: imul r9, r8
    r9 = t100;

    // 0x140e0b650: mov rcx, r9
    rcx = v5283;

    // 0x140e0b653: mov r10, r9
    r10 = v5283;

    // 0x140e0b656: shr rcx, 0x3c
    rcx = t101;

    // 0x140e0b65a: shr r9, 0x20
    r9 = t102;

    // 0x140e0b65e: shr r9, cl
    r9 = t103;

    // 0x140e0b661: xor r9, r10
    r9 = t104;

    // 0x140e0b664: imul r9, r8
    r9 = t105;

    // 0x140e0b668: xor r9, rdi
    r9 = t106;

    // 0x140e0b66b: add rdx, rax
    rdx = v5067;

    // 0x140e0b66e: sub r9, rdx
    r9 = t107;

    // 0x140e0b67b: add r10, r9
    r10 = t108;

    // 0x140e0b67e: mov eax, esi
    rax = t109;

    // 0x140e0b680: and al, bl
    rax = t110;

    // 0x140e0b682: and al, r11b
    rax = t111;

    // 0x140e0b685: movzx eax, al
    rax = t112;

    // 0x140e0b688: and eax, r13d
    rax = t113;

    // 0x140e0b68f: imul r10, rax
    r10 = t114;

    // 0x140e0b69d: mov r14, qword ptr [rbp - 0x18]
    r14 = v2818;

    // 0x140e0b6a1: mov r8, r14
    r8 = v5402;

    // 0x140e0b6a4: xor r8, rax
    r8 = t115;

    // 0x140e0b6a7: imul r8, rax
    r8 = t116;

    // 0x140e0b6ab: mov rcx, r8
    rcx = v5413;

    // 0x140e0b6ae: shr rcx, 0x3c
    rcx = t117;

    // 0x140e0b6b2: mov rdi, r8
    rdi = v5413;

    // 0x140e0b6b5: shr rdi, 0x20
    rdi = t118;

    // 0x140e0b6b9: shr rdi, cl
    rdi = t119;

    // 0x140e0b6bc: add r10, rdx
    r10 = t120;

    // 0x140e0b6bf: xor rdi, r8
    rdi = t121;

    // 0x140e0b6c2: imul rdi, rax
    rdi = t122;

    // 0x140e0b6d0: mov r8, r14
    r8 = v5402;

    // 0x140e0b6d3: mov rsi, r14
    rsi = v5402;

    // 0x140e0b6d6: xor r8, rdx
    r8 = t123;

    // 0x140e0b6d9: imul r8, rdx
    r8 = t124;

    // 0x140e0b6dd: mov rcx, r8
    rcx = v5474;

    // 0x140e0b6e0: shr rcx, 0x3c
    rcx = t125;

    // 0x140e0b6e4: mov rax, r8
    rax = v5474;

    // 0x140e0b6e7: shr rax, 0x20
    rax = t126;

    // 0x140e0b6eb: shr rax, cl
    rax = t127;

    // 0x140e0b6ee: xor rax, r8
    rax = t128;

    // 0x140e0b6f1: imul rax, rdx
    rax = t129;

    // 0x140e0b6f5: mov r14, r12
    r14 = v4387;

    // 0x140e0b6ff: mov r11, qword ptr [rbp - 0x68]
    r11 = v4176;

    // 0x140e0b710: sub r12, r10
    r12 = t130;

    // 0x140e0b71a: imul r12, rcx
    r12 = v5540;

    // 0x140e0b71e: xor rdi, rax
    rdi = t131;

    // 0x140e0b72d: xor rdx, rdi
    rdx = t132;

    // 0x140e0b730: setne cl
    rcx = t133;

    // 0x140e0b744: mov r8, rsi
    r8 = v5465;

    // 0x140e0b747: xor r8, rdi
    r8 = t134;

    // 0x140e0b74a: imul r8, rdi
    r8 = t135;

    // 0x140e0b74e: mov rcx, r8
    rcx = v5612;

    // 0x140e0b751: shr rcx, 0x3c
    rcx = t136;

    // 0x140e0b755: mov rbx, r8
    rbx = v5612;

    // 0x140e0b758: shr rbx, 0x20
    rbx = t137;

    // 0x140e0b75c: shr rbx, cl
    rbx = t138;

    // 0x140e0b75f: xor rbx, r8
    rbx = t139;

    // 0x140e0b762: imul rbx, rdi
    rbx = t140;

    // 0x140e0b766: xor rbx, rax
    rbx = t141;

    // 0x140e0b775: xor rdi, rbx
    rdi = t142;

    // 0x140e0b778: setne cl
    rcx = t143;

    // 0x140e0b78c: mov rbx, rsi
    rbx = v5465;

    // 0x140e0b78f: mov r13, rsi
    r13 = v5465;

    // 0x140e0b792: xor rbx, r8
    rbx = t144;

    // 0x140e0b795: imul rbx, r8
    rbx = t145;

    // 0x140e0b799: mov rcx, rbx
    rcx = v5701;

    // 0x140e0b79c: shr rcx, 0x3c
    rcx = t146;

    // 0x140e0b7a0: mov r15, rbx
    r15 = v5701;

    // 0x140e0b7a3: shr r15, 0x20
    r15 = t147;

    // 0x140e0b7a7: shr r15, cl
    r15 = t148;

    // 0x140e0b7aa: xor r15, rbx
    r15 = t149;

    // 0x140e0b7ad: imul r15, r8
    r15 = t150;

    // 0x140e0b7b1: xor r15, rax
    r15 = t151;

    // 0x140e0b7c0: xor rcx, r15
    rcx = t152;

    // 0x140e0b7c3: setne sil
    rsi = t153;

    // 0x140e0b7ce: or rdi, rdx
    rdi = t154;

    // 0x140e0b7d4: or rdi, rcx
    rdi = t155;

    // 0x140e0b7d7: sete r9b
    r9 = t156;

    // 0x140e0b7e5: mov rdi, r13
    rdi = v5692;

    // 0x140e0b7e8: xor rdi, rdx
    rdi = t157;

    // 0x140e0b7eb: imul rdi, rdx
    rdi = t158;

    // 0x140e0b7ef: mov rcx, rdi
    rcx = v5811;

    // 0x140e0b7f2: shr rcx, 0x3c
    rcx = t159;

    // 0x140e0b7f6: mov rsi, rdi
    rsi = v5811;

    // 0x140e0b7f9: shr rsi, 0x20
    rsi = t160;

    // 0x140e0b7fd: shr rsi, cl
    rsi = t161;

    // 0x140e0b800: xor rsi, rdi
    rsi = t162;

    // 0x140e0b803: imul rsi, rdx
    rsi = t163;

    // 0x140e0b807: xor rsi, rax
    rsi = t164;

    // 0x140e0b811: mov rax, rsi
    rax = v5851;

    // 0x140e0b814: sub rax, r10
    rax = t165;

    // 0x140e0b817: sub rax, r12
    rax = t166;

    // 0x140e0b824: mov r13, qword ptr [rbp - 0x78]
    r13 = v2926;

    // 0x140e0b828: mov r15, r13
    r15 = v5889;

    // 0x140e0b832: mov rcx, r15
    rcx = v5900;

    // 0x140e0b839: mov r8, r15
    r8 = v5900;

    // 0x140e0b84d: add rsi, rax
    rsi = t167;

    // 0x140e0b861: mov rdx, r13
    rdx = v5889;

    // 0x140e0b86b: mov rcx, rdx
    rcx = v5961;

    // 0x140e0b872: mov r15, rdx
    r15 = v5961;

    // 0x140e0b883: and r9d, r11d
    r9 = t168;

    // 0x140e0b88a: imul rsi, r9
    rsi = t169;

    // 0x140e0b894: lea rdi, [r12 + rsi]
    rdi = t170;

    // 0x140e0b898: add rdi, r10
    rdi = t171;

    // 0x140e0b8a5: sub r9, rdi
    r9 = t172;

    // 0x140e0b8af: imul r9, rax
    r9 = v6045;

    // 0x140e0b8d1: mov rdx, r13
    rdx = v5889;

    // 0x140e0b8db: mov rcx, rdx
    rcx = v6102;

    // 0x140e0b8e2: mov rax, rdx
    rax = v6102;

    // 0x140e0b915: mov rdx, r13
    rdx = v5889;

    // 0x140e0b91f: mov rcx, rdx
    rcx = v6176;

    // 0x140e0b926: mov r15, rdx
    r15 = v6176;

    // 0x140e0b947: sete bl
    rbx = t173;

    // 0x140e0b957: mov rdx, r13
    rdx = v5889;

    // 0x140e0b961: mov rcx, rdx
    rcx = v6250;

    // 0x140e0b968: mov r15, rdx
    r15 = v6250;

    // 0x140e0b97c: mov r14, qword ptr [rbp - 0x30]
    r14 = v4435;

    // 0x140e0b980: mov r13, qword ptr [rbp - 0xc8]
    r13 = v4511;

    // 0x140e0b995: sub r15, r10
    r15 = t174;

    // 0x140e0b998: sub r15, r12
    r15 = t175;

    // 0x140e0b99b: sub r15, rsi
    r15 = t176;

    // 0x140e0b99e: sub r15, r9
    r15 = t177;

    // 0x140e0b9ab: add rsi, r15
    rsi = t178;

    // 0x140e0b9ae: add rdi, qword ptr [rbp - 0xa8]
    rdi = t179;

    // 0x140e0b9b5: add rdi, r9
    rdi = t180;

    // 0x140e0b9c2: add rax, rdi
    rax = t181;

    // 0x140e0b9c5: mov rdx, rax
    rdx = v6374;

    // 0x140e0b9d7: mov rdi, qword ptr [rbp - 0x40]
    rdi = v4387;

    // 0x140e0b9e3: mov rax, qword ptr [rbp - 0x80]
    rax = v4073;

    // 0x140e0b9ee: add rdx, rsi
    rdx = v6382;

    // 0x140e0b9ff: mov r8, qword ptr [rbp - 0x18]
    r8 = v2818;

    // 0x140e0ba03: imul rdx, r8
    rdx = t182;

    // 0x140e0ba07: sub r8, rax
    r8 = v6460;

    // 0x140e0ba0a: mov rsi, qword ptr [rbp - 0x70]
    rsi = v5039;

    // 0x140e0ba12: or rsi, qword ptr [rbp - 0x10]
    rsi = t183;

    // 0x140e0ba16: or rsi, qword ptr [rbp - 0x20]
    rsi = v6483;

    // 0x140e0ba1a: mov rcx, r8
    rcx = v6466;

    // 0x140e0ba1d: imul rcx, rsi
    rcx = t184;

    // 0x140e0ba21: mov r14, rsi
    r14 = v6490;

    // 0x140e0ba28: add rax, rcx
    rax = v6499;

    // 0x140e0ba2b: sub rdx, rax
    rdx = t185;

    // 0x140e0ba2e: mov r11, qword ptr [rbp - 0x48]
    r11 = v6002;

    // 0x140e0ba32: imul rdx, r11
    rdx = t186;

    // 0x140e0ba43: mov rbx, rdi
    rbx = v6407;

    // 0x140e0ba46: sub rsi, rax
    rsi = t187;

    // 0x140e0ba49: sub rsi, rdx
    rsi = t188;

    // 0x140e0ba56: add r9, rsi
    r9 = t189;

    // 0x140e0ba59: add rax, rdx
    rax = t190;

    // 0x140e0ba5c: add rdx, rcx
    rdx = t191;

    // 0x140e0ba5f: sub r8, rdx
    r8 = t192;

    // 0x140e0ba62: mov r13, qword ptr [rbp - 0x50]
    r13 = v6053;

    // 0x140e0ba66: imul r9, r13
    r9 = v6567;

    // 0x140e0ba6a: add rax, r9
    rax = t193;

    // 0x140e0ba6d: sub r8, r9
    r8 = t194;

    // 0x140e0ba74: add r8, rax
    r8 = v6605;

    // 0x140e0ba81: mov rdx, qword ptr [rbp - 0x120]
    rdx = v2831;

    // 0x140e0ba88: imul rdi, rdx
    rdi = t195;

    // 0x140e0ba8c: mov rcx, qword ptr [rbp - 0x108]
    rcx = v3037;

    // 0x140e0ba93: sub rdx, rcx
    rdx = t196;

    // 0x140e0ba96: mov rax, r14
    rax = v6503;

    // 0x140e0ba99: imul rax, rdx
    rax = t197;

    // 0x140e0ba9d: add rcx, rax
    rcx = t198;

    // 0x140e0baa0: sub rdi, rcx
    rdi = t199;

    // 0x140e0baa3: imul rdi, r11
    rdi = t200;

    // 0x140e0bab4: sub rsi, rcx
    rsi = t201;

    // 0x140e0bab7: sub rsi, rdi
    rsi = t202;

    // 0x140e0bac4: add r9, rsi
    r9 = t203;

    // 0x140e0bac7: add rax, rdi
    rax = t204;

    // 0x140e0baca: sub rdx, rax
    rdx = t205;

    // 0x140e0bacd: add rdi, rcx
    rdi = t206;

    // 0x140e0bad0: imul r9, r13
    r9 = v6704;

    // 0x140e0bad4: sub rdx, r9
    rdx = t207;

    // 0x140e0bad7: add rdi, r9
    rdi = t208;

    // 0x140e0bade: add rdi, rdx
    rdi = v6748;

    // 0x140e0baee: mov r14, rbx
    r14 = v6547;

    // 0x140e0baf1: mov rax, qword ptr [rbp - 0x78]
    rax = v2926;

    // 0x140e0bb05: mov r11, qword ptr [rbp - 0xb8]
    r11 = v5675;

    // 0x140e0bb0c: mov rax, r11
    rax = v6799;

    // 0x140e0bb0f: mov r10, qword ptr [rbp - 0xc0]
    r10 = v5588;

    // 0x140e0bb16: or rax, r10
    rax = t209;

    // 0x140e0bb19: mov rbx, qword ptr [rbp - 0xb0]
    rbx = v5764;

    // 0x140e0bb20: mov r9, rbx
    r9 = v6812;

    // 0x140e0bb23: or r9, rax
    r9 = t210;

    // 0x140e0bb26: or r11b, r10b
    r11 = t211;

    // 0x140e0bb29: mov rax, qword ptr [rbp - 0xf8]
    rax = v4146;

    // 0x140e0bb30: or bl, al
    rbx = t153;

    // 0x140e0bb32: or bl, r11b
    rbx = t212;

    // 0x140e0bb35: or r9, rax
    r9 = v6816;

    // 0x140e0bb42: and bl, al
    rbx = t213;

    // 0x140e0bb44: mov r15, r12
    r15 = v6400;

    // 0x140e0bb47: or r15, r13
    r15 = v6599;

    // 0x140e0bb4a: mov r14, r13
    r14 = v6599;

    // 0x140e0bb4d: movzx eax, bl
    rax = t214;

    // 0x140e0bb50: or rax, r15
    rax = t215;

    // 0x140e0bb53: imul rax, rsi
    rax = t216;

    // 0x140e0bb64: add r10, rax
    r10 = t217;

    // 0x140e0bb67: or r9, r15
    r9 = t218;

    // 0x140e0bb74: imul rax, r9
    rax = t219;

    // 0x140e0bb82: add rsi, rax
    rsi = t220;

    // 0x140e0bb85: imul rsi, qword ptr [rbp - 0x90]
    rsi = t221;

    // 0x140e0bb8d: mov rdx, qword ptr [rbp - 0x80]
    rdx = v4073;

    // 0x140e0bb91: mov rax, rdx
    rax = v6947;

    // 0x140e0bbb9: or rdx, rax
    rdx = v6994;

    // 0x140e0bbbc: mov rcx, qword ptr [rbp - 0x58]
    rcx = v3011;

    // 0x140e0bbc0: sub rcx, rdx
    rcx = v7008;

    // 0x140e0bbc3: mov rax, qword ptr [rbp - 0x18]
    rax = v6490;

    // 0x140e0bbc7: mov r13, qword ptr [rbp - 0x48]
    r13 = v6002;

    // 0x140e0bbcb: or rax, r13
    rax = t222;

    // 0x140e0bbce: imul rax, rcx
    rax = t223;

    // 0x140e0bbd2: mov r9, qword ptr [rbp - 0xa0]
    r9 = v3493;

    // 0x140e0bbd9: sub r9, rdx
    r9 = v7033;

    // 0x140e0bbdc: lea rbx, [rax + rdx]
    rbx = v7029;

    // 0x140e0bbe0: sub r9, rax
    r9 = t224;

    // 0x140e0bbe3: sub rcx, rax
    rcx = t225;

    // 0x140e0bbe6: imul r9, r14
    r9 = v7045;

    // 0x140e0bbea: add rbx, r9
    rbx = t226;

    // 0x140e0bbed: mov rax, rcx
    rax = v7053;

    // 0x140e0bbf0: sub rax, r9
    rax = t227;

    // 0x140e0bbf7: mov r14, r12
    r14 = v6400;

    // 0x140e0bbfa: add rax, rbx
    rax = v7065;

    // 0x140e0bc01: mov rcx, qword ptr [rbp - 0x10]
    rcx = v5378;

    // 0x140e0bc05: or rcx, qword ptr [rbp - 0x70]
    rcx = t228;

    // 0x140e0bc1b: mov rdx, qword ptr [rbp - 0x130]
    rdx = v3024;

    // 0x140e0bc32: or rcx, qword ptr [rbp - 0x20]
    rcx = v7110;

    // 0x140e0bc36: imul rcx, rdx
    rcx = t229;

    // 0x140e0bc3a: add rbx, rcx
    rbx = t230;

    // 0x140e0bc3d: mov rax, qword ptr [rbp - 0x88]
    rax = v4320;

    // 0x140e0bc44: sub rax, rbx
    rax = t231;

    // 0x140e0bc47: add rax, r9
    rax = t232;

    // 0x140e0bc4a: mov r9, r13
    r9 = v7020;

    // 0x140e0bc4d: or r9, qword ptr [rbp - 0x28]
    r9 = t233;

    // 0x140e0bc51: imul rax, r9
    rax = t234;

    // 0x140e0bc55: mov r12, qword ptr [rbp - 0x128]
    r12 = v3350;

    // 0x140e0bc5c: sub r12, rbx
    r12 = t235;

    // 0x140e0bc5f: sub r12, rax
    r12 = t236;

    // 0x140e0bc6c: add r13, r12
    r13 = t237;

    // 0x140e0bc6f: sub rdx, rax
    rdx = t238;

    // 0x140e0bc72: sub rdx, rcx
    rdx = t239;

    // 0x140e0bc75: add rax, rbx
    rax = t240;

    // 0x140e0bc78: imul r13, qword ptr [rbp - 0x50]
    r13 = v7227;

    // 0x140e0bc7d: sub rdx, r13
    rdx = t241;

    // 0x140e0bc80: add rax, r13
    rax = t242;

    // 0x140e0bc8d: add rcx, rax
    rcx = t243;

    // 0x140e0bc94: add rcx, rdx
    rcx = v7281;

    // 0x140e0bc97: mov rax, qword ptr [rbp - 0xd8]
    rax = v5248;

    // 0x140e0bc9e: or rax, qword ptr [rbp - 0xf0]
    rax = t244;

    // 0x140e0bca5: mov r13, qword ptr [rbp - 0x100]
    r13 = v3050;

    // 0x140e0bcac: mov rdx, qword ptr [rbp - 0x138]
    rdx = v3091;

    // 0x140e0bcb3: sub r13, rdx
    r13 = t245;

    // 0x140e0bcb6: mov r12b, byte ptr [rbp - 8]
    r12 = t246;

    // 0x140e0bcbd: or rax, qword ptr [rbp - 0xe8]
    rax = t247;

    // 0x140e0bcc4: mov rbx, qword ptr [rbp - 0x140]
    rbx = v2844;

    // 0x140e0bccb: mov rax, qword ptr [rbp - 0x30]
    rax = v6439;

    // 0x140e0bce2: mov rax, qword ptr [rbp - 0x58]
    rax = v7089;

    // 0x140e0bcf4: setne al
    rax = t248;

    // 0x140e0bcf7: or r9, r15
    r9 = t249;

    // 0x140e0bcfa: or al, r12b
    rax = t248;

    // 0x140e0bcfd: and al, r11b
    rax = t250;

    // 0x140e0bd00: movzx eax, al
    rax = t251;

    // 0x140e0bd03: or r9, rax
    r9 = t252;

    // 0x140e0bd06: imul r9, r13
    r9 = t253;

    // 0x140e0bd0a: add r9, rdx
    r9 = t254;

    // 0x140e0bd0d: mov rdi, qword ptr [rbp - 0x148]
    rdi = v3065;

    // 0x140e0bd14: mov r10, qword ptr [rbp - 0x110]
    r10 = v3938;

    // 0x140e0bd1b: sub rdi, r10
    rdi = v7467;

    // 0x140e0bd1e: mov rsi, qword ptr [rbp - 0x150]
    rsi = v3052;

    // 0x140e0bd25: mov r8, qword ptr [rbp - 0x118]
    r8 = v3963;

    // 0x140e0bd2c: sbb rsi, r8
    rsi = v7479;

    // 0x140e0bd36: mov al, byte ptr [rbp - 5]
    rax = t255;

    // 0x140e0bd39: and al, byte ptr [rbp - 4]
    rax = t256;

    // 0x140e0bd3c: and al, byte ptr [rbp - 6]
    rax = t257;

    // 0x140e0bd3f: movzx eax, al
    rax = t258;

    // 0x140e0bd42: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v4376;

    // 0x140e0bd49: and eax, ecx
    rax = t259;

    // 0x140e0bd4e: mov r9, qword ptr [rbp - 0x38]
    r9 = v3296;

    // 0x140e0bd7a: or edx, eax
    rdx = t259;

    // 0x140e0bd7c: mov r9, qword ptr [rbp - 0x48]
    r9 = v6002;

    // 0x140e0bd80: or ecx, r9d
    rcx = t260;

    // 0x140e0bd83: or ecx, edx
    rcx = t261;

    // 0x140e0bd85: or ecx, r11d
    rcx = t261;

    // 0x140e0bd88: mov rax, rcx
    rax = v7627;

    // 0x140e0bd92: add rsi, rdx
    rsi = v7637;

    // 0x140e0bd95: add rax, r10
    rax = v7469;

    // 0x140e0bdb3: mov rax, qword ptr [rbp - 0x158]
    rax = v3078;

    // 0x140e0bdba: imul rcx, rax
    rcx = t262;

    // 0x140e0bdbe: mov rsi, qword ptr [rbp - 0x88]
    rsi = v4320;

    // 0x140e0bdc5: sub rax, rsi
    rax = v7693;

    // 0x140e0bdc8: mov rdx, qword ptr [rbp - 0x18]
    rdx = v6490;

    // 0x140e0bdcc: imul rdx, rax
    rdx = t263;

    // 0x140e0bdd0: add rsi, rdx
    rsi = v7711;

    // 0x140e0bdd3: mov r8, rdx
    r8 = v7711;

    // 0x140e0bdd6: sub rcx, rsi
    rcx = t264;

    // 0x140e0bdd9: mov rdi, r9
    rdi = v7609;

    // 0x140e0bddc: imul rcx, r9
    rcx = t265;

    // 0x140e0bde0: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v3493;

    // 0x140e0bde7: sub rdx, rsi
    rdx = t266;

    // 0x140e0bdea: add rsi, rcx
    rsi = t267;

    // 0x140e0bded: sub rdx, rcx
    rdx = t268;

    // 0x140e0bdf0: add rcx, r8
    rcx = t269;

    // 0x140e0bdf3: sub rax, rcx
    rax = t270;

    // 0x140e0bdf6: mov r9, qword ptr [rbp - 0x50]
    r9 = v6053;

    // 0x140e0bdfa: imul rdx, r9
    rdx = v7757;

    // 0x140e0bdfe: add rsi, rdx
    rsi = t271;

    // 0x140e0be01: sub rax, rdx
    rax = t272;

    // 0x140e0be08: add rax, rsi
    rax = v7787;

    // 0x140e0be1c: add rax, qword ptr [rbp - 0xd0]
    rax = t273;

    // 0x140e0be34: imul rax, rdi
    rax = t274;

    // 0x140e0be38: mov r8, rdi
    r8 = v7733;

    // 0x140e0be3b: add rcx, rax
    rcx = t275;

    // 0x140e0be4f: mov rcx, qword ptr [rbp - 0x20]
    rcx = v5004;

    // 0x140e0be6f: add rcx, rdx
    rcx = v7885;

    // 0x140e0be72: imul rcx, qword ptr [rbp - 0x10]
    rcx = t276;

    // 0x140e0be77: sub rdx, rcx
    rdx = t277;

    // 0x140e0be84: add rsi, rdx
    rsi = t278;

    // 0x140e0be87: imul rsi, qword ptr [rbp - 0x28]
    rsi = v7909;

    // 0x140e0be8c: sub rdx, rsi
    rdx = t279;

    // 0x140e0be99: add rdi, rdx
    rdi = t280;

    // 0x140e0be9c: imul rdi, r8
    rdi = t281;

    // 0x140e0bea0: sub rdx, rdi
    rdx = t282;

    // 0x140e0bead: add r8, rdx
    r8 = t283;

    // 0x140e0beb0: imul r8, r9
    r8 = v7953;

    // 0x140e0beb4: sub rdx, r8
    rdx = t284;

    // 0x140e0bec1: add r9, rdx
    r9 = t285;

    // 0x140e0bec8: add rax, qword ptr [rbp - 0x98]
    rax = v2998;

    // 0x140e0becf: add rax, rcx
    rax = t286;

    // 0x140e0bed2: add rax, rsi
    rax = t287;

    // 0x140e0bed5: add rax, rdi
    rax = t288;

    // 0x140e0bed8: add rax, r8
    rax = t289;

    // 0x140e0bedb: add rax, r9
    rax = v8019;

    // 0x140e0bee8: add rcx, rax
    rcx = t290;

    // 0x140e0beeb: add rcx, qword ptr [rbp - 0x30]
    rcx = t291;

    // 0x140e0beef: mov r12, rbx
    r12 = v7338;

    // 0x140e0bef9: pop rbp
    rbp = v2057;

    // 0x14046648f: mov rsp, r12
    rsp = v8053;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6625;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6760;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v6912;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v6943;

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
    r9 = v7397;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7293;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v7459;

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
    rdx = v7807;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14046649f: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t292;
    *(uint8_t*)0x7fff001fee4e = t293;
    *(uint8_t*)0x7fff001fee4d = t294;
    *(uint8_t*)0x7fff001fee4c = t295;
    *(uint8_t*)0x7fff001fee4b = t296;
    *(uint8_t*)0x7fff001fee4a = t297;
    *(uint8_t*)0x7fff001fee49 = t298;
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
    *(uint8_t*)0x7fff001fee77 = t299;
    *(uint8_t*)0x7fff001fee76 = t300;
    *(uint8_t*)0x7fff001fee75 = t301;
    *(uint8_t*)0x7fff001fee74 = t302;
    *(uint8_t*)0x7fff001fee73 = t303;
    *(uint8_t*)0x7fff001fee72 = t304;
    *(uint8_t*)0x7fff001fee71 = t305;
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
    *(uint8_t*)0x7fff001fee97 = t306;
    *(uint8_t*)0x7fff001fee96 = t307;
    *(uint8_t*)0x7fff001fee95 = t308;
    *(uint8_t*)0x7fff001fee94 = t309;
    *(uint8_t*)0x7fff001fee93 = t310;
    *(uint8_t*)0x7fff001fee92 = t311;
    *(uint8_t*)0x7fff001fee91 = t312;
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
    *(uint8_t*)0x7fff001feecf = t313;
    *(uint8_t*)0x7fff001feece = t314;
    *(uint8_t*)0x7fff001feecd = t315;
    *(uint8_t*)0x7fff001feecc = t316;
    *(uint8_t*)0x7fff001feecb = t317;
    *(uint8_t*)0x7fff001feeca = t318;
    *(uint8_t*)0x7fff001feec9 = t319;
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
    *(uint8_t*)0x7fff001fee27 = t320;
    *(uint8_t*)0x7fff001fee26 = t321;
    *(uint8_t*)0x7fff001fee25 = t322;
    *(uint8_t*)0x7fff001fee24 = t323;
    *(uint8_t*)0x7fff001fee23 = t324;
    *(uint8_t*)0x7fff001fee22 = t325;
    *(uint8_t*)0x7fff001fee21 = t326;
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
    *(uint8_t*)0x7fff001fef2f = t327;
    *(uint8_t*)0x7fff001fef2e = t328;
    *(uint8_t*)0x7fff001fef2d = t329;
    *(uint8_t*)0x7fff001fef2c = t330;
    *(uint8_t*)0x7fff001fef2b = t331;
    *(uint8_t*)0x7fff001fef2a = t332;
    *(uint8_t*)0x7fff001fef29 = t333;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t334;
    *(uint8_t*)0x7fff001fef3e = t335;
    *(uint8_t*)0x7fff001fef3d = t336;
    *(uint8_t*)0x7fff001fef3c = t337;
    *(uint8_t*)0x7fff001fef3b = t338;
    *(uint8_t*)0x7fff001fef3a = t339;
    *(uint8_t*)0x7fff001fef39 = t340;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t341;
    *(uint8_t*)0x7fff001fef46 = t342;
    *(uint8_t*)0x7fff001fef45 = t343;
    *(uint8_t*)0x7fff001fef44 = t344;
    *(uint8_t*)0x7fff001fef43 = t345;
    *(uint8_t*)0x7fff001fef42 = t346;
    *(uint8_t*)0x7fff001fef41 = t347;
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
    *(uint8_t*)0x7fff001fef67 = t348;
    *(uint8_t*)0x7fff001fef66 = t349;
    *(uint8_t*)0x7fff001fef65 = t350;
    *(uint8_t*)0x7fff001fef64 = t351;
    *(uint8_t*)0x7fff001fef63 = t352;
    *(uint8_t*)0x7fff001fef62 = t353;
    *(uint8_t*)0x7fff001fef61 = t354;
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
    *(uint8_t*)0x7fff001fef97 = t355;
    *(uint8_t*)0x7fff001fef96 = t356;
    *(uint8_t*)0x7fff001fef95 = t357;
    *(uint8_t*)0x7fff001fef94 = t358;
    *(uint8_t*)0x7fff001fef93 = t359;
    *(uint8_t*)0x7fff001fef92 = t360;
    *(uint8_t*)0x7fff001fef91 = t361;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t362;
    *(uint8_t*)0x7fff001fef9e = t363;
    *(uint8_t*)0x7fff001fef9d = t364;
    *(uint8_t*)0x7fff001fef9c = t365;
    *(uint8_t*)0x7fff001fef9b = t366;
    *(uint8_t*)0x7fff001fef9a = t367;
    *(uint8_t*)0x7fff001fef99 = t368;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t369;
    *(uint8_t*)0x7fff001fefb6 = t370;
    *(uint8_t*)0x7fff001fefb5 = t371;
    *(uint8_t*)0x7fff001fefb4 = t372;
    *(uint8_t*)0x7fff001fefb3 = t373;
    *(uint8_t*)0x7fff001fefb2 = t374;
    *(uint8_t*)0x7fff001fefb1 = t375;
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

    // 0x140454ca4: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14202cb86: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14202cb94: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x14202cba9: mov qword ptr [r12 + 0x1a0], rdx
    *(uint8_t*)0x7fff001fefe7 = 0xb5;
    *(uint8_t*)0x7fff001fefe6 = 0x34;
    *(uint8_t*)0x7fff001fefe5 = 0x78;
    *(uint8_t*)0x7fff001fefe4 = 0xe5;
    *(uint8_t*)0x7fff001fefe3 = 0xc0;
    *(uint8_t*)0x7fff001fefe2 = 0xbd;
    *(uint8_t*)0x7fff001fefe1 = 0x53;
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x140e0adee: push rbp
    *(uint8_t*)0x7fff001fee37 = t348;
    *(uint8_t*)0x7fff001fee36 = t349;
    *(uint8_t*)0x7fff001fee35 = t350;
    *(uint8_t*)0x7fff001fee34 = t351;
    *(uint8_t*)0x7fff001fee33 = t352;
    *(uint8_t*)0x7fff001fee32 = t353;
    *(uint8_t*)0x7fff001fee31 = t354;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140e0adfd: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0xad;
    *(uint8_t*)0x7fff001fed8e = 0x21;
    *(uint8_t*)0x7fff001fed8d = 0x9a;
    *(uint8_t*)0x7fff001fed8c = 0xac;
    *(uint8_t*)0x7fff001fed8b = 0xf5;
    *(uint8_t*)0x7fff001fed8a = 0xb9;
    *(uint8_t*)0x7fff001fed89 = 0xe3;
    *(uint64_t*)0x7fff001fed88 = v2805;

    // 0x140e0ae09: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t376;
    *(uint8_t*)0x7fff001fee1e = t377;
    *(uint8_t*)0x7fff001fee1d = t378;
    *(uint8_t*)0x7fff001fee1c = t379;
    *(uint8_t*)0x7fff001fee1b = t380;
    *(uint8_t*)0x7fff001fee1a = t381;
    *(uint8_t*)0x7fff001fee19 = t382;
    *(uint64_t*)0x7fff001fee18 = v2818;

    // 0x140e0ae12: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = t383;
    *(uint8_t*)0x7fff001fed16 = t384;
    *(uint8_t*)0x7fff001fed15 = t385;
    *(uint8_t*)0x7fff001fed14 = t386;
    *(uint8_t*)0x7fff001fed13 = t387;
    *(uint8_t*)0x7fff001fed12 = t388;
    *(uint8_t*)0x7fff001fed11 = t389;
    *(uint64_t*)0x7fff001fed10 = v2831;

    // 0x140e0ae3b: cmp r14, rax
    *(bytes<0>*)<sym> = 0x2d47ed57fad26f8b;

    // 0x140e0ae4f: cmp r14, rax
    *(bytes<0>*)<sym> = 0x2d47ed57fad26f8c;

    // 0x140e0ae84: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x60;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x4;
    *(uint64_t*)0x7fff001fedb8 = v2926;

    // 0x140e0ae92: mov qword ptr [rbp - 0x140], rdi
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x7f;
    *(uint8_t*)0x7fff001fecf4 = 0xff;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x1f;
    *(uint8_t*)0x7fff001fecf1 = 0xee;
    *(uint64_t*)0x7fff001fecf0 = v2844;

    // 0x140e0ae9d: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t390;
    *(uint8_t*)0x7fff001feda6 = t391;
    *(uint8_t*)0x7fff001feda5 = t392;
    *(uint8_t*)0x7fff001feda4 = t393;
    *(uint8_t*)0x7fff001feda3 = t394;
    *(uint8_t*)0x7fff001feda2 = t395;
    *(uint8_t*)0x7fff001feda1 = t396;
    *(uint64_t*)0x7fff001feda0 = v2970;

    // 0x140e0aeb2: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v2985;

    // 0x140e0aebd: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x1;
    *(uint8_t*)0x7fff001fed9b = 0x40;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x3d;
    *(uint64_t*)0x7fff001fed98 = v2998;

    // 0x140e0aecb: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t397;
    *(uint8_t*)0x7fff001fedde = t398;
    *(uint8_t*)0x7fff001feddd = t399;
    *(uint8_t*)0x7fff001feddc = t400;
    *(uint8_t*)0x7fff001feddb = t401;
    *(uint8_t*)0x7fff001fedda = t402;
    *(uint8_t*)0x7fff001fedd9 = t403;
    *(uint64_t*)0x7fff001fedd8 = v3011;

    // 0x140e0aed6: mov qword ptr [rbp - 0x130], rdx
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v3024;

    // 0x140e0aee4: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = t404;
    *(uint8_t*)0x7fff001fed2e = t405;
    *(uint8_t*)0x7fff001fed2d = t406;
    *(uint8_t*)0x7fff001fed2c = t407;
    *(uint8_t*)0x7fff001fed2b = t408;
    *(uint8_t*)0x7fff001fed2a = t409;
    *(uint8_t*)0x7fff001fed29 = t410;
    *(uint64_t*)0x7fff001fed28 = v3037;

    // 0x140e0aef9: mov qword ptr [rbp - 0x150], rax
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v3052;

    // 0x140e0af07: mov qword ptr [rbp - 0x148], rax
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v3065;

    // 0x140e0af15: mov qword ptr [rbp - 0x158], rax
    *(uint8_t*)0x7fff001fecdf = t411;
    *(uint8_t*)0x7fff001fecde = t412;
    *(uint8_t*)0x7fff001fecdd = t413;
    *(uint8_t*)0x7fff001fecdc = t414;
    *(uint8_t*)0x7fff001fecdb = t415;
    *(uint8_t*)0x7fff001fecda = t416;
    *(uint8_t*)0x7fff001fecd9 = t417;
    *(uint64_t*)0x7fff001fecd8 = v3078;

    // 0x140e0af23: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = 0xc6;
    *(uint8_t*)0x7fff001fecfe = 0xd;
    *(uint8_t*)0x7fff001fecfd = 0x3b;
    *(uint8_t*)0x7fff001fecfc = 0xa;
    *(uint8_t*)0x7fff001fecfb = 0x81;
    *(uint8_t*)0x7fff001fecfa = 0x6b;
    *(uint8_t*)0x7fff001fecf9 = 0x53;
    *(uint64_t*)0x7fff001fecf8 = v3091;

    // 0x140e0af31: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v3104;

    // 0x140e0af3f: mov dword ptr [r9 + r8], edx
    *(uint32_t*)0x7fff001fecc0 = 0x0;

    // 0x140e0af64: cmp r9, r8
    *(bytes<0>*)<sym> = t418;

    // 0x140e0af67: mov r11d, r10d
    *(bytes<0>*)<sym> = t419;

    // 0x140e0af6a: adc r11d, 0
    *(bytes<0>*)<sym> = t420;

    // 0x140e0afcf: cmp r14, r9
    *(bytes<0>*)<sym> = 0x27706d9de9c91a;

    // 0x140e0b010: mov qword ptr [rbp - 0x128], rbx
    *(uint8_t*)0x7fff001fed0f = t421;
    *(uint8_t*)0x7fff001fed0e = t422;
    *(uint8_t*)0x7fff001fed0d = t423;
    *(uint8_t*)0x7fff001fed0c = t424;
    *(uint8_t*)0x7fff001fed0b = t425;
    *(uint8_t*)0x7fff001fed0a = t426;
    *(uint8_t*)0x7fff001fed09 = t427;
    *(uint64_t*)0x7fff001fed08 = v3350;

    // 0x140e0b017: mov qword ptr [rbp - 0x100], rsi
    *(uint8_t*)0x7fff001fed37 = t428;
    *(uint8_t*)0x7fff001fed36 = t429;
    *(uint8_t*)0x7fff001fed35 = t430;
    *(uint8_t*)0x7fff001fed34 = t431;
    *(uint8_t*)0x7fff001fed33 = t432;
    *(uint8_t*)0x7fff001fed32 = t433;
    *(uint8_t*)0x7fff001fed31 = t434;
    *(uint64_t*)0x7fff001fed30 = v3050;

    // 0x140e0b02b: mov qword ptr [r9 + rax], r11
    *(uint8_t*)0x7fff001ff02f = t435;
    *(uint8_t*)0x7fff001ff02e = t436;
    *(uint8_t*)0x7fff001ff02d = t437;
    *(uint8_t*)0x7fff001ff02c = t438;
    *(uint8_t*)0x7fff001ff02b = t439;
    *(uint8_t*)0x7fff001ff02a = t440;
    *(uint8_t*)0x7fff001ff029 = t441;
    *(uint64_t*)0x7fff001ff028 = v3382;

    // 0x140e0b082: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v3296;

    // 0x140e0b0bf: mov dword ptr [r11 + r9], ebx
    *(uint8_t*)0x7fff001ff023 = 0x0;
    *(uint8_t*)0x7fff001ff022 = 0x0;
    *(uint8_t*)0x7fff001ff021 = 0x0;
    *(uint8_t*)0x7fff001ff020 = 0x60;
    *(uint32_t*)0x7fff001ff020 = 0x60;

    // 0x140e0b0c3: mov qword ptr [rbp - 0x28], rdi
    *(uint8_t*)0x7fff001fee0f = t442;
    *(uint8_t*)0x7fff001fee0e = t443;
    *(uint8_t*)0x7fff001fee0d = t444;
    *(uint8_t*)0x7fff001fee0c = t445;
    *(uint8_t*)0x7fff001fee0b = t446;
    *(uint8_t*)0x7fff001fee0a = t447;
    *(uint8_t*)0x7fff001fee09 = t448;
    *(uint64_t*)0x7fff001fee08 = v3128;

    // 0x140e0b0d8: cmp r9, r8
    *(bytes<0>*)<sym> = t449;

    // 0x140e0b0db: mov r8d, r10d
    *(bytes<0>*)<sym> = t419;

    // 0x140e0b0de: adc r8d, 0
    *(bytes<0>*)<sym> = t450;

    // 0x140e0b11b: cmp r11, r9
    *(bytes<0>*)<sym> = v3682;

    // 0x140e0b15e: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = t451;
    *(uint8_t*)0x7fff001fed96 = t452;
    *(uint8_t*)0x7fff001fed95 = t453;
    *(uint8_t*)0x7fff001fed94 = t454;
    *(uint8_t*)0x7fff001fed93 = t455;
    *(uint8_t*)0x7fff001fed92 = t456;
    *(uint8_t*)0x7fff001fed91 = t457;
    *(uint64_t*)0x7fff001fed90 = v3493;

    // 0x140e0b178: cmp r15, r11
    *(bytes<0>*)<sym> = t458;

    // 0x140e0b17b: adc r10d, 0
    *(bytes<0>*)<sym> = t459;

    // 0x140e0b189: mov word ptr [r11 + r9], bx
    *(uint16_t*)0x7fff001fecc0 = 0x0;

    // 0x140e0b1e8: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v3938;

    // 0x140e0b1f6: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v3963;

    // 0x140e0b215: movdqu xmmword ptr [rax + r9], xmm1
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint8_t*)0x7fff001fecc8 = 0x0;
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint128_t*)0x7fff001fecc0 = 0x0;

    // 0x140e0b263: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v4073;

    // 0x140e0b29d: cmp r14, r11
    *(bytes<0>*)<sym> = 0x1f8585f8bfe36237;

    // 0x140e0b2a3: mov qword ptr [rbp - 0xf8], rdx
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v4146;

    // 0x140e0b2b6: cmp r14, r11
    *(bytes<0>*)<sym> = 0x1f8585f8bfe36238;

    // 0x140e0b2bc: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v4176;

    // 0x140e0b322: mov qword ptr [rbp - 0x88], r10
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v4320;

    // 0x140e0b387: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v4435;

    // 0x140e0b3c2: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v4511;

    // 0x140e0b46a: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x17d8c83d55be5932;

    // 0x140e0b470: mov byte ptr [rbp - 7], bl
    *(uint8_t*)0x7fff001fee29 = 0x0;

    // 0x140e0b4ae: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x1f05b63616ea1778;

    // 0x140e0b4b5: mov dword ptr [rbp - 0x60], esi
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint8_t*)0x7fff001fedd0 = 0x0;
    *(uint32_t*)0x7fff001fedd0 = 0x0;

    // 0x140e0b4f4: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x5b0a1441358e1ed9;

    // 0x140e0b4fb: mov dword ptr [rbp - 0x5c], esi
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint32_t*)0x7fff001fedd4 = 0x0;

    // 0x140e0b55f: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5004;

    // 0x140e0b56a: mov qword ptr [rbp - 0xe0], r13
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v4376;

    // 0x140e0b574: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v5039;

    // 0x140e0b599: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = t460;
    *(uint8_t*)0x7fff001fed46 = t461;
    *(uint8_t*)0x7fff001fed45 = t462;
    *(uint8_t*)0x7fff001fed44 = t463;
    *(uint8_t*)0x7fff001fed43 = t464;
    *(uint8_t*)0x7fff001fed42 = t465;
    *(uint8_t*)0x7fff001fed41 = t466;
    *(uint64_t*)0x7fff001fed40 = v5080;

    // 0x140e0b5a3: mov byte ptr [rbp - 5], bl
    *(uint8_t*)0x7fff001fee2b = t467;
    *(uint8_t*)0x7fff001fee2b = t467;

    // 0x140e0b5e2: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = t468;
    *(uint8_t*)0x7fff001fed4e = t469;
    *(uint8_t*)0x7fff001fed4d = t470;
    *(uint8_t*)0x7fff001fed4c = t471;
    *(uint8_t*)0x7fff001fed4b = t472;
    *(uint8_t*)0x7fff001fed4a = t473;
    *(uint8_t*)0x7fff001fed49 = t474;
    *(uint64_t*)0x7fff001fed48 = v5164;

    // 0x140e0b5ed: mov byte ptr [rbp - 6], sil
    *(uint8_t*)0x7fff001fee2a = t475;
    *(uint8_t*)0x7fff001fee2a = t475;

    // 0x140e0b62d: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = t476;
    *(uint8_t*)0x7fff001fed5e = t477;
    *(uint8_t*)0x7fff001fed5d = t478;
    *(uint8_t*)0x7fff001fed5c = t479;
    *(uint8_t*)0x7fff001fed5b = t480;
    *(uint8_t*)0x7fff001fed5a = t481;
    *(uint8_t*)0x7fff001fed59 = t482;
    *(uint64_t*)0x7fff001fed58 = v5248;

    // 0x140e0b638: mov byte ptr [rbp - 4], r11b
    *(uint8_t*)0x7fff001fee2c = t483;
    *(uint8_t*)0x7fff001fee2c = t483;

    // 0x140e0b67e: mov eax, esi
    *(bytes<0>*)<sym> = t484;

    // 0x140e0b685: movzx eax, al
    *(bytes<0>*)<sym> = t485;
    *(bytes<0>*)<sym> = t486;

    // 0x140e0b688: and eax, r13d
    *(bytes<0>*)<sym> = t487;

    // 0x140e0b68b: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t488;
    *(uint8_t*)0x7fff001fee26 = t489;
    *(uint8_t*)0x7fff001fee25 = t490;
    *(uint8_t*)0x7fff001fee24 = t491;
    *(uint8_t*)0x7fff001fee23 = t492;
    *(uint8_t*)0x7fff001fee22 = t493;
    *(uint8_t*)0x7fff001fee21 = t494;
    *(uint64_t*)0x7fff001fee20 = v5378;

    // 0x140e0b6f8: mov qword ptr [rbp - 0x40], r12
    *(uint8_t*)0x7fff001fedf7 = 0xb5;
    *(uint8_t*)0x7fff001fedf6 = 0x34;
    *(uint8_t*)0x7fff001fedf5 = 0x78;
    *(uint8_t*)0x7fff001fedf4 = 0xe5;
    *(uint8_t*)0x7fff001fedf3 = 0xc0;
    *(uint8_t*)0x7fff001fedf2 = 0xbd;
    *(uint8_t*)0x7fff001fedf1 = 0x53;
    *(uint64_t*)0x7fff001fedf0 = v4387;

    // 0x140e0b716: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5548;

    // 0x140e0b733: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v5588;

    // 0x140e0b77b: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v5675;

    // 0x140e0b7c7: mov qword ptr [rbp - 0xb0], rsi
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v5764;

    // 0x140e0b80a: mov qword ptr [rbp - 0xd0], rsi
    *(uint8_t*)0x7fff001fed67 = t495;
    *(uint8_t*)0x7fff001fed66 = t496;
    *(uint8_t*)0x7fff001fed65 = t497;
    *(uint8_t*)0x7fff001fed64 = t498;
    *(uint8_t*)0x7fff001fed63 = t499;
    *(uint8_t*)0x7fff001fed62 = t500;
    *(uint8_t*)0x7fff001fed61 = t501;
    *(uint64_t*)0x7fff001fed60 = v5851;

    // 0x140e0b883: and r9d, r11d
    *(bytes<0>*)<sym> = t502;

    // 0x140e0b886: mov qword ptr [rbp - 0x48], r9
    *(uint8_t*)0x7fff001fedef = t503;
    *(uint8_t*)0x7fff001fedee = t504;
    *(uint8_t*)0x7fff001feded = t505;
    *(uint8_t*)0x7fff001fedec = t506;
    *(uint8_t*)0x7fff001fedeb = t507;
    *(uint8_t*)0x7fff001fedea = t508;
    *(uint8_t*)0x7fff001fede9 = t509;
    *(uint64_t*)0x7fff001fede8 = v6002;

    // 0x140e0b8ab: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v6053;

    // 0x140e0b8c0: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x4234633956d5794c;

    // 0x140e0b8c3: sete byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x140e0b900: cmp rax, rcx
    *(bytes<0>*)<sym> = 0x1c19df3c555df47a;

    // 0x140e0b907: mov byte ptr [rbp - 3], r11b
    *(uint8_t*)0x7fff001fee2d = 0x0;

    // 0x140e0b944: cmp r15, rax
    *(bytes<0>*)<sym> = 0x40a462669cc6f5fe;

    // 0x140e0b94a: mov byte ptr [rbp - 2], bl
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x140e0b987: mov qword ptr [rcx + r14], r13
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x0;
    *(uint8_t*)0x7fff001ff00b = 0x0;
    *(uint8_t*)0x7fff001ff00a = 0x0;
    *(uint8_t*)0x7fff001ff009 = 0x0;
    *(uint64_t*)0x7fff001ff008 = v6283;

    // 0x140e0b9f1: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = t510;
    *(uint8_t*)0x7fff001fee06 = t511;
    *(uint8_t*)0x7fff001fee05 = t512;
    *(uint8_t*)0x7fff001fee04 = t513;
    *(uint8_t*)0x7fff001fee03 = t514;
    *(uint8_t*)0x7fff001fee02 = t515;
    *(uint8_t*)0x7fff001fee01 = t516;
    *(uint64_t*)0x7fff001fee00 = v6439;

    // 0x140e0ba24: mov qword ptr [rbp - 0x18], rsi
    *(uint8_t*)0x7fff001fee1f = t517;
    *(uint8_t*)0x7fff001fee1e = t518;
    *(uint8_t*)0x7fff001fee1d = t519;
    *(uint8_t*)0x7fff001fee1c = t520;
    *(uint8_t*)0x7fff001fee1b = t521;
    *(uint8_t*)0x7fff001fee1a = t522;
    *(uint8_t*)0x7fff001fee19 = t523;
    *(uint64_t*)0x7fff001fee18 = v6490;

    // 0x140e0bb4d: movzx eax, bl
    *(bytes<0>*)<sym> = t524;
    *(bytes<0>*)<sym> = t525;

    // 0x140e0bbfd: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t526;
    *(uint8_t*)0x7fff001fedde = t527;
    *(uint8_t*)0x7fff001feddd = t528;
    *(uint8_t*)0x7fff001feddc = t529;
    *(uint8_t*)0x7fff001feddb = t530;
    *(uint8_t*)0x7fff001fedda = t531;
    *(uint8_t*)0x7fff001fedd9 = t532;
    *(uint64_t*)0x7fff001fedd8 = v7089;

    // 0x140e0bc09: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t533;
    *(uint8_t*)0x7fff001fee26 = t534;
    *(uint8_t*)0x7fff001fee25 = t535;
    *(uint8_t*)0x7fff001fee24 = t536;
    *(uint8_t*)0x7fff001fee23 = t537;
    *(uint8_t*)0x7fff001fee22 = t538;
    *(uint8_t*)0x7fff001fee21 = t539;
    *(uint64_t*)0x7fff001fee20 = v7110;

    // 0x140e0bccf: mov qword ptr [rbx], rax
    *(uint8_t*)0x7fff001fee47 = t540;
    *(uint8_t*)0x7fff001fee46 = t541;
    *(uint8_t*)0x7fff001fee45 = t542;
    *(uint8_t*)0x7fff001fee44 = t543;
    *(uint8_t*)0x7fff001fee43 = t544;
    *(uint8_t*)0x7fff001fee42 = t545;
    *(uint8_t*)0x7fff001fee41 = t546;
    *(uint64_t*)0x7fff001fee40 = v7340;

    // 0x140e0bcd2: mov qword ptr [rbx + 8], r8
    *(uint8_t*)0x7fff001fee4f = t547;
    *(uint8_t*)0x7fff001fee4e = t548;
    *(uint8_t*)0x7fff001fee4d = t549;
    *(uint8_t*)0x7fff001fee4c = t550;
    *(uint8_t*)0x7fff001fee4b = t551;
    *(uint8_t*)0x7fff001fee4a = t552;
    *(uint8_t*)0x7fff001fee49 = t553;
    *(uint64_t*)0x7fff001fee48 = v6625;

    // 0x140e0bcd6: mov qword ptr [rbx + 0x30], rdi
    *(uint8_t*)0x7fff001fee77 = t554;
    *(uint8_t*)0x7fff001fee76 = t555;
    *(uint8_t*)0x7fff001fee75 = t556;
    *(uint8_t*)0x7fff001fee74 = t557;
    *(uint8_t*)0x7fff001fee73 = t558;
    *(uint8_t*)0x7fff001fee72 = t559;
    *(uint8_t*)0x7fff001fee71 = t560;
    *(uint64_t*)0x7fff001fee70 = v6760;

    // 0x140e0bcda: mov qword ptr [rbx + 0x48], r10
    *(uint8_t*)0x7fff001fee8f = t561;
    *(uint8_t*)0x7fff001fee8e = t562;
    *(uint8_t*)0x7fff001fee8d = t563;
    *(uint8_t*)0x7fff001fee8c = t564;
    *(uint8_t*)0x7fff001fee8b = t565;
    *(uint8_t*)0x7fff001fee8a = t566;
    *(uint8_t*)0x7fff001fee89 = t567;
    *(uint64_t*)0x7fff001fee88 = v6912;

    // 0x140e0bcde: mov qword ptr [rbx + 0x50], rsi
    *(uint8_t*)0x7fff001fee97 = t568;
    *(uint8_t*)0x7fff001fee96 = t569;
    *(uint8_t*)0x7fff001fee95 = t570;
    *(uint8_t*)0x7fff001fee94 = t571;
    *(uint8_t*)0x7fff001fee93 = t572;
    *(uint8_t*)0x7fff001fee92 = t573;
    *(uint8_t*)0x7fff001fee91 = t574;
    *(uint64_t*)0x7fff001fee90 = v6943;

    // 0x140e0bce6: mov qword ptr [rbx + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t575;
    *(uint8_t*)0x7fff001fef2e = t576;
    *(uint8_t*)0x7fff001fef2d = t577;
    *(uint8_t*)0x7fff001fef2c = t578;
    *(uint8_t*)0x7fff001fef2b = t579;
    *(uint8_t*)0x7fff001fef2a = t580;
    *(uint8_t*)0x7fff001fef29 = t581;
    *(uint64_t*)0x7fff001fef28 = v7397;

    // 0x140e0bced: mov qword ptr [rbx + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = t582;
    *(uint8_t*)0x7fff001fef36 = t583;
    *(uint8_t*)0x7fff001fef35 = t584;
    *(uint8_t*)0x7fff001fef34 = t585;
    *(uint8_t*)0x7fff001fef33 = t586;
    *(uint8_t*)0x7fff001fef32 = t587;
    *(uint8_t*)0x7fff001fef31 = t588;
    *(uint64_t*)0x7fff001fef30 = v7293;

    // 0x140e0bd00: movzx eax, al
    *(bytes<0>*)<sym> = t589;
    *(bytes<0>*)<sym> = t590;

    // 0x140e0bd2f: mov qword ptr [rbx + 0x120], r9
    *(uint8_t*)0x7fff001fef67 = t591;
    *(uint8_t*)0x7fff001fef66 = t592;
    *(uint8_t*)0x7fff001fef65 = t593;
    *(uint8_t*)0x7fff001fef64 = t594;
    *(uint8_t*)0x7fff001fef63 = t595;
    *(uint8_t*)0x7fff001fef62 = t596;
    *(uint8_t*)0x7fff001fef61 = t597;
    *(uint64_t*)0x7fff001fef60 = v7459;

    // 0x140e0bd3f: movzx eax, al
    *(bytes<0>*)<sym> = t598;
    *(bytes<0>*)<sym> = t599;

    // 0x140e0bd49: and eax, ecx
    *(bytes<0>*)<sym> = t600;

    // 0x140e0bd80: or ecx, r9d
    *(bytes<0>*)<sym> = t601;

    // 0x140e0bd83: or ecx, edx
    *(bytes<0>*)<sym> = t602;

    // 0x140e0bd9b: mov qword ptr [rbx + 0x168], rsi
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = v7661;

    // 0x140e0bda2: mov qword ptr [rbx + 0x160], rax
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint64_t*)0x7fff001fefa0 = v7653;

    // 0x140e0be0b: mov qword ptr [rbx + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t603;
    *(uint8_t*)0x7fff001fefb6 = t604;
    *(uint8_t*)0x7fff001fefb5 = t605;
    *(uint8_t*)0x7fff001fefb4 = t606;
    *(uint8_t*)0x7fff001fefb3 = t607;
    *(uint8_t*)0x7fff001fefb2 = t608;
    *(uint8_t*)0x7fff001fefb1 = t609;
    *(uint64_t*)0x7fff001fefb0 = v7807;

    // 0x140e0be3e: mov qword ptr [rbx + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t610;
    *(uint8_t*)0x7fff001fefde = t611;
    *(uint8_t*)0x7fff001fefdd = t612;
    *(uint8_t*)0x7fff001fefdc = t613;
    *(uint8_t*)0x7fff001fefdb = t614;
    *(uint8_t*)0x7fff001fefda = t615;
    *(uint8_t*)0x7fff001fefd9 = t616;
    *(uint64_t*)0x7fff001fefd8 = v7852;

    // 0x140466492: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x46;
    *(uint8_t*)0x7fff001fee39 = 0x64;
    *(uint64_t*)0x7fff001fee38 = 0x140466497;

    // 0x14046649f: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x46;
    *(uint8_t*)0x7fff001feff9 = 0x64;
    *(uint64_t*)0x7fff001feff8 = 0x1404664a3;

    // 0x0: add byte ptr [rax], al
    *(uint8_t*)0x8c = t617;
    *(uint8_t*)0x8c = t617;

    // 0x2: add byte ptr [rax], al
    *(uint8_t*)0x8c = t618;
    *(uint8_t*)0x8c = t618;

    // 0x4: add byte ptr [rax], al
    *(uint8_t*)0x8c = t619;
    *(uint8_t*)0x8c = t619;

    // 0x6: add byte ptr [rax], al
    *(uint8_t*)0x8c = t620;
    *(uint8_t*)0x8c = t620;

    // 0x8: add byte ptr [rax], al
    *(uint8_t*)0x8c = t621;
    *(uint8_t*)0x8c = t621;

    // 0xa: add byte ptr [rax], al
    *(uint8_t*)0x8c = t622;
    *(uint8_t*)0x8c = t622;

    // 0xc: add byte ptr [rax], al
    *(uint8_t*)0x8c = t623;
    *(uint8_t*)0x8c = t623;

    // 0xe: add byte ptr [rax], al
    *(uint8_t*)0x8c = t624;
    *(uint8_t*)0x8c = t624;

    // 0x10: add byte ptr [rax], al
    *(uint8_t*)0x8c = t625;
    *(uint8_t*)0x8c = t625;

    // 0x12: add byte ptr [rax], al
    *(uint8_t*)0x8c = t626;
    *(uint8_t*)0x8c = t626;

    // 0x14: add byte ptr [rax], al
    *(uint8_t*)0x8c = t627;
    *(uint8_t*)0x8c = t627;

    // 0x16: add byte ptr [rax], al
    *(uint8_t*)0x8c = t628;
    *(uint8_t*)0x8c = t628;

    // 0x18: add byte ptr [rax], al
    *(uint8_t*)0x8c = t629;
    *(uint8_t*)0x8c = t629;

    // 0x1a: add byte ptr [rax], al
    *(uint8_t*)0x8c = t630;
    *(uint8_t*)0x8c = t630;

    // 0x1c: add byte ptr [rax], al
    *(uint8_t*)0x8c = t631;
    *(uint8_t*)0x8c = t631;

    // 0x1e: add byte ptr [rax], al
    *(uint8_t*)0x8c = t632;
    *(uint8_t*)0x8c = t632;

    // 0x20: add byte ptr [rax], al
    *(uint8_t*)0x8c = t633;
    *(uint8_t*)0x8c = t633;

    // 0x22: add byte ptr [rax], al
    *(uint8_t*)0x8c = t634;
    *(uint8_t*)0x8c = t634;

    // 0x24: add byte ptr [rax], al
    *(uint8_t*)0x8c = t635;
    *(uint8_t*)0x8c = t635;

    // 0x26: add byte ptr [rax], al
    *(uint8_t*)0x8c = t636;
    *(uint8_t*)0x8c = t636;

    // 0x28: add byte ptr [rax], al
    *(uint8_t*)0x8c = t637;
    *(uint8_t*)0x8c = t637;

    // 0x2a: add byte ptr [rax], al
    *(uint8_t*)0x8c = t638;
    *(uint8_t*)0x8c = t638;

    // 0x2c: add byte ptr [rax], al
    *(uint8_t*)0x8c = t639;
    *(uint8_t*)0x8c = t639;

    // 0x2e: add byte ptr [rax], al
    *(uint8_t*)0x8c = t640;
    *(uint8_t*)0x8c = t640;

    // 0x30: add byte ptr [rax], al
    *(uint8_t*)0x8c = t641;
    *(uint8_t*)0x8c = t641;

    // 0x32: add byte ptr [rax], al
    *(uint8_t*)0x8c = t642;
    *(uint8_t*)0x8c = t642;

    // 0x34: add byte ptr [rax], al
    *(uint8_t*)0x8c = t643;
    *(uint8_t*)0x8c = t643;

    // 0x36: add byte ptr [rax], al
    *(uint8_t*)0x8c = t644;
    *(uint8_t*)0x8c = t644;

    // 0x38: add byte ptr [rax], al
    *(uint8_t*)0x8c = t645;
    *(uint8_t*)0x8c = t645;

    // 0x3a: add byte ptr [rax], al
    *(uint8_t*)0x8c = t646;
    *(uint8_t*)0x8c = t646;

    // 0x3c: add byte ptr [rax], al
    *(uint8_t*)0x8c = t647;
    *(uint8_t*)0x8c = t647;

    // 0x3e: add byte ptr [rax], al
    *(uint8_t*)0x8c = t648;
    *(uint8_t*)0x8c = t648;

    // 0x40: add byte ptr [rax], al
    *(uint8_t*)0x8c = t649;
    *(uint8_t*)0x8c = t649;

    // 0x42: add byte ptr [rax], al
    *(uint8_t*)0x8c = t650;
    *(uint8_t*)0x8c = t650;

    // 0x44: add byte ptr [rax], al
    *(uint8_t*)0x8c = t651;
    *(uint8_t*)0x8c = t651;

    // 0x46: add byte ptr [rax], al
    *(uint8_t*)0x8c = t652;
    *(uint8_t*)0x8c = t652;

    // 0x48: add byte ptr [rax], al
    *(uint8_t*)0x8c = t653;
    *(uint8_t*)0x8c = t653;

    // 0x4a: add byte ptr [rax], al
    *(uint8_t*)0x8c = t654;
    *(uint8_t*)0x8c = t654;

    // 0x4c: add byte ptr [rax], al
    *(uint8_t*)0x8c = t655;
    *(uint8_t*)0x8c = t655;

    // 0x4e: add byte ptr [rax], al
    *(uint8_t*)0x8c = t656;
    *(uint8_t*)0x8c = t656;

    // 0x50: add byte ptr [rax], al
    *(uint8_t*)0x8c = t657;
    *(uint8_t*)0x8c = t657;

    // 0x52: add byte ptr [rax], al
    *(uint8_t*)0x8c = t658;
    *(uint8_t*)0x8c = t658;

    // 0x54: add byte ptr [rax], al
    *(uint8_t*)0x8c = t659;
    *(uint8_t*)0x8c = t659;
```
