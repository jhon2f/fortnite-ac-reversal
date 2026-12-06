# Devirtualized pseudocode — chain driver_14046aab2

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14046aab2` |
| seed | `0x9b383f5e14b0fa2b` |
| insns_emulated | `3705` |
| expected_insns | `999` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd25a70` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 970 |
| raw mem_writes | 6467 |
| stmts after lifting | 2307 |
| constant-only writes before fold | 987 |
| constant-only writes after fold  | 987 |
| byte-stores coalesced | 118 |
| stmts killed by DCE | 509 |
| CSE duplicate RHS avoided | 66 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.47 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd25a72
```

## CSE common sub-expressions

```
    t1 = zext<?>(v2844)
    t2 = zext<?>(v2847)
    t3 = zext<?>(v2855)
    t4 = zext<?>(v2858)
    t5 = (v2866 >> 0x17)
    t6 = zext<?>(v2877)
    t7 = zext<?>(v2880)
    t8 = zext<?>(v2896)
    t9 = zext<?>(v2899)
   t10 = zext<?>(v2910)
   t11 = (v2900 << 0x17)
   t12 = (v2859 | v2918)
   t13 = (v2932 >> 0x2e)
   t14 = zext<?>(v2951)
   t15 = zext<?>(v2954)
   t16 = (v2955 << 0x2e)
   t17 = (v2925 & v2970)
   t18 = (v2972 - v2979)
   t19 = (v2981 + v2963)
   t20 = zext<?>(v3012)
   t21 = zext<?>(v3015)
   t22 = zext<?>(v3031)
   t23 = (v3032 << 0x17)
   t24 = (v3016 | v3042)
   t25 = zext<?>(v3056)
   t26 = zext<?>(v3072)
   t27 = (v3073 << 0x2e)
   t28 = (v3049 & v2970)
   t29 = (v3088 | v3081)
   t30 = (v3134 ^ v3132)
   t31 = (v3136 * v3132)
   t32 = (v3147 >> 0x3c)
   t33 = (v3156 >> 0x20)
   t34 = (v3158 >> (zext<64>(extract<7:0>(v3149)) & 0x3f))
   t35 = (v3165 ^ v3143)
   t36 = (v3172 * v3132)
   t37 = (v3187 ^ v3185)
   t38 = (v3189 * v3185)
   t39 = (v3200 >> 0x3c)
   t40 = (v3209 >> 0x20)
   t41 = (v3211 >> (zext<64>(extract<7:0>(v3202)) & 0x3f))
   t42 = (v3218 ^ v3196)
   t43 = (v3225 * v3185)
   t44 = (v3232 ^ v3183)
   t45 = (v3247 ^ v3245)
   t46 = (v3260 * v3245)
   t47 = (v3271 >> 0x3c)
   t48 = (v3280 >> 0x20)
   t49 = (v3282 >> (zext<64>(extract<7:0>(v3273)) & 0x3f))
   t50 = (v3296 ^ v3236)
   t51 = (v3289 ^ v3267)
   t52 = (v3305 * v3245)
   t53 = (v3312 ^ v3243)
   t54 = (v3334 ^ v3316)
   t55 = (v3336 | v3298)
   t56 = (v3352 ^ v3350)
   t57 = (v3354 * v3350)
   t58 = (v3365 >> 0x3c)
   t59 = (v3374 >> 0x20)
   t60 = (v3376 >> (zext<64>(extract<7:0>(v3367)) & 0x3f))
   t61 = (v3383 ^ v3361)
   t62 = (v3390 * v3350)
   t63 = (v3397 ^ v3243)
   t64 = (v3408 ^ v3401)
   t65 = (v3410 | v3343)
   t66 = concat(0x0, ((v3444 == 1) ? 0x1 : 0x0))
   t67 = zext<?>(v3450)
   t68 = (v3585 * v3598)
   t69 = (v3615 + v3600)
   t70 = (v3655 * v3636)
   t71 = (v3674 * v3672)
   t72 = (v3657 + v3676)
   t73 = (v3680 * v3451)
   t74 = (v3676 - v3688)
   t75 = (v3724 * v3636)
   t76 = (v3731 + v3703)
   t77 = (v3735 + v2403)
   t78 = (v3762 - v3491)
   t79 = (v4615 * v4547)
   t80 = (v4600 * v4632)
   t81 = (v4617 + v4634)
   t82 = (v4638 * v4646)
   t83 = (v4634 - v4648)
   t84 = (v4684 * v4547)
   t85 = (v4691 + v4663)
   t86 = (v4814 * v4816)
   t87 = (v4824 ^ v4822)
   t88 = (v4826 * v4822)
   t89 = (v4837 >> 0x3c)
   t90 = (v4846 >> 0x20)
   t91 = (v4848 >> (zext<64>(extract<7:0>(v4839)) & 0x3f))
   t92 = (v4855 ^ v4833)
   t93 = (v4872 * v4822)
   t94 = (v4885 ^ v4883)
   t95 = (v4887 * v4883)
   t96 = (v4898 >> 0x3c)
   t97 = (v4907 >> 0x20)
   t98 = (v4909 >> (zext<64>(extract<7:0>(v4900)) & 0x3f))
   t99 = (v4916 ^ v4894)
  t100 = (v4923 * v4883)
  t101 = (v4930 ^ v4879)
  t102 = (v4943 ^ v4941)
  t103 = (v4945 * v4941)
  t104 = (v4956 >> 0x3c)
  t105 = (v4965 >> 0x20)
  t106 = (v4967 >> (zext<64>(extract<7:0>(v4958)) & 0x3f))
  t107 = (v4981 + v4934)
  t108 = (v4974 ^ v4952)
  t109 = (v4991 * v4941)
  t110 = (v4998 ^ v4879)
  t111 = (v5011 ^ v5009)
  t112 = (v5013 * v5009)
  t113 = (v5024 >> 0x3c)
  t114 = (v5033 >> 0x20)
  t115 = (v5035 >> (zext<64>(extract<7:0>(v5026)) & 0x3f))
  t116 = (v5049 ^ v5002)
  t117 = (v5042 ^ v5020)
  t118 = (v5058 * v5009)
  t119 = (v5065 ^ v4879)
  t120 = (v5076 ^ v5069)
  t121 = (v5078 | v5051)
  t122 = concat(0x0, ((v5109 == 1) ? 0x1 : 0x0))
  t123 = (v4818 ^ v5113)
  t124 = (v5115 * v5113)
  t125 = (v5126 >> 0x3c)
  t126 = (v5135 >> 0x20)
  t127 = (v5137 >> (zext<64>(extract<7:0>(v5128)) & 0x3f))
  t128 = (v5144 ^ v5122)
  t129 = (v5166 * v5113)
  t130 = (v5173 ^ v4879)
  t131 = concat(0x0, ((v5199 == 1) ? 0x1 : 0x0))
  t132 = (v5205 ^ v5203)
  t133 = (v5207 * v5203)
  t134 = (v5218 >> 0x3c)
  t135 = (v5227 >> 0x20)
  t136 = (v5229 >> (zext<64>(extract<7:0>(v5220)) & 0x3f))
  t137 = zext<?>(v5243)
  t138 = (v5244 * v4983)
  t139 = (v5236 ^ v5214)
  t140 = (v5257 * v5203)
  t141 = (v5264 ^ v3243)
  t142 = (v5268 - v5251)
  t143 = (v5283 + v5275)
  t144 = (v5310 ^ v5306)
  t145 = (v5312 * v5306)
  t146 = (v5323 >> 0x3c)
  t147 = (v5332 >> 0x20)
  t148 = (v5334 >> (zext<64>(extract<7:0>(v5325)) & 0x3f))
  t149 = (v5350 ^ v5348)
  t150 = (v5354 * v5348)
  t151 = (v5365 >> 0x3c)
  t152 = (v5374 >> 0x20)
  t153 = (v5376 >> (zext<64>(extract<7:0>(v5367)) & 0x3f))
  t154 = (v5341 ^ v5319)
  t155 = (v5390 * v5306)
  t156 = (v5383 ^ v5361)
  t157 = (v5401 * v5348)
  t158 = (v5397 ^ v5408)
  t159 = (v5419 ^ v5412)
  t160 = (v5430 ^ v5428)
  t161 = (v5432 * v5428)
  t162 = (v5443 >> 0x3c)
  t163 = (v5452 >> 0x20)
  t164 = (v5454 >> (zext<64>(extract<7:0>(v5445)) & 0x3f))
  t165 = (v5461 ^ v5439)
  t166 = (v5468 * v5428)
  t167 = (v5475 ^ v5408)
  t168 = (v5486 ^ v5479)
  t169 = (v5497 ^ v5495)
  t170 = (v5499 * v5495)
  t171 = (v5510 >> 0x3c)
  t172 = (v5519 >> 0x20)
  t173 = (v5521 >> (zext<64>(extract<7:0>(v5512)) & 0x3f))
  t174 = (v5488 | v5421)
  t175 = (v5528 ^ v5506)
  t176 = (v5542 * v5495)
  t177 = (v5549 ^ v5408)
  t178 = (v5560 ^ v5553)
  t179 = (v5584 - v5255)
  t180 = (v5597 + 0x7c279)
  t181 = (v5617 - v5613)
  t182 = (v5619 * v4646)
  t183 = (v5255 + v5613)
  t184 = (v5653 + v5627)
  t185 = (v5663 - v5655)
  t186 = (v5562 | v5535)
  t187 = concat(0x0, ((v5702 == 1) ? 0x1 : 0x0))
  t188 = zext<?>(v5706)
  t189 = (v5727 ^ v5725)
  t190 = (v5729 * v5725)
  t191 = (v5740 >> 0x3c)
  t192 = (v5749 >> 0x20)
  t193 = (v5751 >> (zext<64>(extract<7:0>(v5742)) & 0x3f))
  t194 = (v5758 ^ v5736)
  t195 = (v5765 * v5725)
  t196 = (v5772 ^ v5408)
  t197 = (v5794 - v5655)
  t198 = (v5796 - v5686)
  t199 = (v5812 + v5804)
  t200 = (v5814 * v5707)
  t201 = (v5686 + v5864)
  t202 = (v5868 + v5655)
  t203 = (v5889 - v5881)
  t204 = (v6227 - v5655)
  t205 = (v6234 - v5686)
  t206 = (v6242 - v5864)
  t207 = (v6250 - v6070)
  t208 = (v6266 + v6258)
  t209 = (v6276 + v6278)
  t210 = (v5613 + v6280)
  t211 = (v6299 + v5627)
  t212 = (v6307 + v5868)
  t213 = (v6315 + v6070)
  t214 = (v6331 + v6323)
  t215 = (v6368 | v6370)
  t216 = (v6372 * v3617)
  t217 = (v6383 * v6385)
  t218 = (v6423 * v6385)
  t219 = (v6387 + v6379)
  t220 = (v6430 - v6379)
  t221 = (v6434 - v6379)
  t222 = (v6466 | v5707)
  t223 = (v6475 * v6468)
  t224 = (v6442 + v6477)
  t225 = (v6458 - v6477)
  t226 = (v6450 - v6477)
  t227 = (v6483 + v6509)
  t228 = (v6499 - v6509)
  t229 = (v6554 * v6561)
  t230 = (v6569 * v6571)
  t231 = (v6573 + v6567)
  t232 = (v6577 + v3688)
  t233 = (v6561 * v6571)
  t234 = (v6595 + v3703)
  t235 = (v6607 * v6481)
  t236 = (v6593 + v6609)
  t237 = (v6632 - v6609)
  t238 = (v6599 - v6609)
  t239 = (v6624 + v6650)
  t240 = (v6642 - v6650)
  t241 = (v6713 * v6715)
  t242 = (v6715 - v6706)
  t243 = (v6721 + v6729)
  t244 = (v6717 - v6741)
  t245 = (v6745 - v6706)
  t246 = (v6753 + v6729)
  t247 = (v6761 * v6366)
  t248 = (v6775 | v6481)
  t249 = (v6731 - v6741)
  t250 = (v6789 - v6769)
  t251 = (v6797 * v6782)
  t252 = (v6741 + v6706)
  t253 = (v6809 + v6769)
  t254 = (v6825 + v6817)
  t255 = (v6827 + v6805)
  t256 = zext<?>(v6849)
  t257 = zext<?>(v6857)
  t258 = zext<?>(v6881)
  t259 = (v6898 >> 0x17)
  t260 = zext<?>(v6925)
  t261 = zext<?>(v6928)
  t262 = concat(0x0, (((~(v6945) & ~(v6949)) == 1) ? 0x1 : 0x0))
  t263 = concat(0x0, (((~(v6962) & ~(v6966)) == 1) ? 0x1 : 0x0))
  t264 = zext<?>(v6970)
  t265 = zext<?>(v6981)
  t266 = zext<?>(v6989)
  t267 = zext<?>(v6998)
  t268 = zext<?>(v7007)
  t269 = (v6999 << 0x17)
  t270 = (v6847 >> 0x2e)
  t271 = zext<?>(v7045)
  t272 = concat(0x0, (((~(v7062) & ~(v7066)) == 1) ? 0x1 : 0x0))
  t273 = zext<?>(v7070)
  t274 = concat(0x0, ((v7091 == 1) ? 0x1 : 0x0))
  t275 = zext<?>(v7095)
  t276 = zext<?>(v7103)
  t277 = concat(0x0, (((~(v7120) & ~(v7124)) == 1) ? 0x1 : 0x0))
  t278 = zext<?>(v7180)
  t279 = zext<?>(v7189)
  t280 = concat(0x0, ((v7210 == 1) ? 0x1 : 0x0))
  t281 = zext<?>(v7214)
  t282 = zext<?>(v7222)
  t283 = zext<?>(v7230)
  t284 = zext<?>(v7241)
  t285 = zext<?>(v7250)
  t286 = zext<?>(v7259)
  t287 = (v7022 & v7268)
  t288 = (v7260 << 0x2e)
  t289 = (v7270 | v7277)
  t290 = (v7332 - v7284)
  t291 = (v7367 * v7374)
  t292 = (v7374 * v7391)
  t293 = (v7393 + v4663)
  t294 = (v7427 * v7418)
  t295 = (v7435 - v5255)
  t296 = (v7442 - v7429)
  t297 = (v7452 - v7450)
  t298 = (v7468 + v7460)
  t299 = (v7405 * v7478)
  t300 = (v7470 * v7478)
  t301 = (v7488 * v7420)
  t302 = (v7494 + v7490)
  t303 = (v7496 * v7478)
  t304 = (v7478 | v7420)
  t305 = (v7508 * v7519)
  t306 = (v7531 - v7517)
  t307 = (v7517 + v7527)
  t308 = (v7533 - v7527)
  t309 = (v7519 - v7527)
  t310 = (v7541 + v7567)
  t311 = (v7557 - v7567)
  t312 = (v7614 * v7616)
  t313 = (v7618 + v7376)
  t314 = (v7622 + v4648)
  t315 = (v7630 + v7480)
  t316 = (v7646 - v7480)
  t317 = (v7656 - v7480)
  t318 = (v7638 + v7666)
  t319 = (v7658 - v7666)
  t320 = (v7429 + v6280)
  t321 = (v7721 + v7713)
  t322 = (v7723 + v7484)
  t323 = (v7750 + v5776)
  t324 = (v7752 * v5707)
  t325 = (v7776 + v7760)
  t326 = (v7803 * v7420)
  t327 = (v7490 - v7504)
  t328 = (v7817 + v7809)
  t329 = (v7809 - v7827)
  t330 = (v7839 + v7831)
  t331 = (v7853 + v7764)
  t332 = (v7855 + v7504)
  t333 = (v7863 + v7827)
  t334 = (v7887 + v7879)
  t335 = (v7889 + v6347)
  t336 = (v8073 * v8071)
  t337 = (v8079 >> 0x20)
  t338 = (v8088 >> 0x3c)
  t339 = (v8081 >> (zext<64>(extract<7:0>(v8090)) & 0x3f))
  t340 = (v8097 ^ v8075)
  t341 = (v8106 * v8071)
  t342 = (v8113 ^ v8067)
  t343 = (v8069 << 0x30)
  t344 = (v8124 | v7963)
  t345 = (v8138 * v8117)
  t346 = -(v8140)
  t347 = (v8156 * v8117)
  t348 = (v8162 ^ v8067)
  t349 = (v8164 ^ v8158)
  t350 = (v8178 * v8117)
  t351 = (v8184 - v8180)
  t352 = extract<63:56>(v2048)
  t353 = extract<55:48>(v2048)
  t354 = extract<47:40>(v2048)
  t355 = extract<39:32>(v2048)
  t356 = extract<31:24>(v2048)
  t357 = extract<23:16>(v2048)
  t358 = extract<15:8>(v2048)
  t359 = extract<63:56>(v2050)
  t360 = extract<55:48>(v2050)
  t361 = extract<47:40>(v2050)
  t362 = extract<39:32>(v2050)
  t363 = extract<31:24>(v2050)
  t364 = extract<23:16>(v2050)
  t365 = extract<15:8>(v2050)
  t366 = extract<63:56>(v2054)
  t367 = extract<55:48>(v2054)
  t368 = extract<47:40>(v2054)
  t369 = extract<39:32>(v2054)
  t370 = extract<31:24>(v2054)
  t371 = extract<23:16>(v2054)
  t372 = extract<15:8>(v2054)
  t373 = extract<63:56>(v2058)
  t374 = extract<55:48>(v2058)
  t375 = extract<47:40>(v2058)
  t376 = extract<39:32>(v2058)
  t377 = extract<31:24>(v2058)
  t378 = extract<23:16>(v2058)
  t379 = extract<15:8>(v2058)
  t380 = extract<63:56>(v2056)
  t381 = extract<55:48>(v2056)
  t382 = extract<47:40>(v2056)
  t383 = extract<39:32>(v2056)
  t384 = extract<31:24>(v2056)
  t385 = extract<23:16>(v2056)
  t386 = extract<15:8>(v2056)
  t387 = extract<63:56>(v2051)
  t388 = extract<55:48>(v2051)
  t389 = extract<47:40>(v2051)
  t390 = extract<39:32>(v2051)
  t391 = extract<31:24>(v2051)
  t392 = extract<23:16>(v2051)
  t393 = extract<15:8>(v2051)
  t394 = extract<63:56>(v2053)
  t395 = extract<55:48>(v2053)
  t396 = extract<47:40>(v2053)
  t397 = extract<39:32>(v2053)
  t398 = extract<31:24>(v2053)
  t399 = extract<23:16>(v2053)
  t400 = extract<15:8>(v2053)
  t401 = extract<63:56>(v2055)
  t402 = extract<55:48>(v2055)
  t403 = extract<47:40>(v2055)
  t404 = extract<39:32>(v2055)
  t405 = extract<31:24>(v2055)
  t406 = extract<23:16>(v2055)
  t407 = extract<15:8>(v2055)
  t408 = extract<63:56>(v2057)
  t409 = extract<55:48>(v2057)
  t410 = extract<47:40>(v2057)
  t411 = extract<39:32>(v2057)
  t412 = extract<31:24>(v2057)
  t413 = extract<23:16>(v2057)
  t414 = extract<15:8>(v2057)
  t415 = extract<63:56>(v2403)
  t416 = extract<55:48>(v2403)
  t417 = extract<47:40>(v2403)
  t418 = extract<39:32>(v2403)
  t419 = extract<31:24>(v2403)
  t420 = extract<23:16>(v2403)
  t421 = extract<15:8>(v2403)
  t422 = extract<63:56>(v2059)
  t423 = extract<55:48>(v2059)
  t424 = extract<47:40>(v2059)
  t425 = extract<39:32>(v2059)
  t426 = extract<31:24>(v2059)
  t427 = extract<23:16>(v2059)
  t428 = extract<15:8>(v2059)
  t429 = extract<63:56>(v2049)
  t430 = extract<55:48>(v2049)
  t431 = extract<47:40>(v2049)
  t432 = extract<39:32>(v2049)
  t433 = extract<31:24>(v2049)
  t434 = extract<23:16>(v2049)
  t435 = extract<15:8>(v2049)
  t436 = extract<31:0>(v2840)
  t437 = (v2844 & 0x7fffff)
  t438 = extract<31:0>((0xf8 + v2840))
  t439 = (v2855 & 0x7fffff)
  t440 = extract<31:0>(v2870)
  t441 = (v2877 & 0x7fffff)
  t442 = (v2858 - v2847)
  t443 = (v2896 + zext<?>(v2890))
  t444 = (v2899 & 0x7fffff)
  t445 = (v2910 - v2880)
  t446 = extract<31:0>(v2936)
  t447 = (v2951 + zext<?>(v2945))
  t448 = extract<63:56>(v2997)
  t449 = extract<55:48>(v2997)
  t450 = extract<47:40>(v2997)
  t451 = extract<39:32>(v2997)
  t452 = extract<31:24>(v2997)
  t453 = extract<23:16>(v2997)
  t454 = extract<15:8>(v2997)
  t455 = extract<31:0>((0xf0 + v2934))
  t456 = (v3012 & 0x7fffff)
  t457 = (v3015 - v2847)
  t458 = (extract<31:0>(v2870) + zext<?>(v3025))
  t459 = (v3031 & 0x7fffff)
  t460 = (v3056 - v2880)
  t461 = (extract<31:0>(v2936) + zext<?>(v3066))
  t462 = extract<63:56>(v3095)
  t463 = extract<55:48>(v3095)
  t464 = extract<47:40>(v3095)
  t465 = extract<39:32>(v3095)
  t466 = extract<31:24>(v3095)
  t467 = extract<23:16>(v3095)
  t468 = extract<15:8>(v3095)
  t469 = extract<63:56>(v2934)
  t470 = extract<55:48>(v2934)
  t471 = extract<47:40>(v2934)
  t472 = extract<39:32>(v2934)
  t473 = extract<31:24>(v2934)
  t474 = extract<23:16>(v2934)
  t475 = extract<15:8>(v2934)
  t476 = extract<63:56>(v3243)
  t477 = extract<55:48>(v3243)
  t478 = extract<47:40>(v3243)
  t479 = extract<39:32>(v3243)
  t480 = extract<31:24>(v3243)
  t481 = extract<23:16>(v3243)
  t482 = extract<15:8>(v3243)
  t483 = (extract<31:0>(v3448) & 0x1)
  t484 = extract<63:56>(v3451)
  t485 = extract<55:48>(v3451)
  t486 = extract<47:40>(v3451)
  t487 = extract<39:32>(v3451)
  t488 = extract<31:24>(v3450)
  t489 = extract<23:16>(v3450)
  t490 = extract<15:8>(v3450)
  t491 = extract<63:56>(v3585)
  t492 = extract<55:48>(v3585)
  t493 = extract<47:40>(v3585)
  t494 = extract<39:32>(v3585)
  t495 = extract<31:24>(v3585)
  t496 = extract<23:16>(v3585)
  t497 = extract<15:8>(v3585)
  t498 = extract<63:56>(v3600)
  t499 = extract<55:48>(v3600)
  t500 = extract<47:40>(v3600)
  t501 = extract<39:32>(v3600)
  t502 = extract<31:24>(v3600)
  t503 = extract<23:16>(v3600)
  t504 = extract<15:8>(v3600)
  t505 = extract<63:56>(v3617)
  t506 = extract<55:48>(v3617)
  t507 = extract<47:40>(v3617)
  t508 = extract<39:32>(v3617)
  t509 = extract<31:24>(v3617)
  t510 = extract<23:16>(v3617)
  t511 = extract<15:8>(v3617)
  t512 = extract<63:56>(v3640)
  t513 = extract<55:48>(v3640)
  t514 = extract<47:40>(v3640)
  t515 = extract<39:32>(v3640)
  t516 = extract<31:24>(v3640)
  t517 = extract<23:16>(v3640)
  t518 = extract<15:8>(v3640)
  t519 = extract<63:56>(v3636)
  t520 = extract<55:48>(v3636)
  t521 = extract<47:40>(v3636)
  t522 = extract<39:32>(v3636)
  t523 = extract<31:24>(v3636)
  t524 = extract<23:16>(v3636)
  t525 = extract<15:8>(v3636)
  t526 = extract<63:56>(v3688)
  t527 = extract<55:48>(v3688)
  t528 = extract<47:40>(v3688)
  t529 = extract<39:32>(v3688)
  t530 = extract<31:24>(v3688)
  t531 = extract<23:16>(v3688)
  t532 = extract<15:8>(v3688)
  t533 = extract<63:56>(v3703)
  t534 = extract<55:48>(v3703)
  t535 = extract<47:40>(v3703)
  t536 = extract<39:32>(v3703)
  t537 = extract<31:24>(v3703)
  t538 = extract<23:16>(v3703)
  t539 = extract<15:8>(v3703)
  t540 = extract<63:56>(v3743)
  t541 = extract<55:48>(v3743)
  t542 = extract<47:40>(v3743)
  t543 = extract<39:32>(v3743)
  t544 = extract<31:24>(v3743)
  t545 = extract<23:16>(v3743)
  t546 = extract<15:8>(v3743)
  t547 = extract<63:56>(v3774)
  t548 = extract<55:48>(v3774)
  t549 = extract<47:40>(v3774)
  t550 = extract<39:32>(v3774)
  t551 = extract<31:24>(v3774)
  t552 = extract<23:16>(v3774)
  t553 = extract<15:8>(v3774)
  t554 = extract<63:56>(v4521)
  t555 = extract<55:48>(v4521)
  t556 = extract<47:40>(v4521)
  t557 = extract<39:32>(v4521)
  t558 = extract<31:24>(v4521)
  t559 = extract<23:16>(v4521)
  t560 = extract<15:8>(v4521)
  t561 = extract<63:56>(v4534)
  t562 = extract<55:48>(v4534)
  t563 = extract<47:40>(v4534)
  t564 = extract<39:32>(v4534)
  t565 = extract<31:24>(v4534)
  t566 = extract<23:16>(v4534)
  t567 = extract<15:8>(v4534)
  t568 = extract<63:56>(v4549)
  t569 = extract<55:48>(v4549)
  t570 = extract<47:40>(v4549)
  t571 = extract<39:32>(v4549)
  t572 = extract<31:24>(v4549)
  t573 = extract<23:16>(v4549)
  t574 = extract<15:8>(v4549)
  t575 = extract<63:56>(v4600)
  t576 = extract<55:48>(v4600)
  t577 = extract<47:40>(v4600)
  t578 = extract<39:32>(v4600)
  t579 = extract<31:24>(v4600)
  t580 = extract<23:16>(v4600)
  t581 = extract<15:8>(v4600)
  t582 = extract<63:56>(v4547)
  t583 = extract<55:48>(v4547)
  t584 = extract<47:40>(v4547)
  t585 = extract<39:32>(v4547)
  t586 = extract<31:24>(v4547)
  t587 = extract<23:16>(v4547)
  t588 = extract<15:8>(v4547)
  t589 = extract<63:56>(v4648)
  t590 = extract<55:48>(v4648)
  t591 = extract<47:40>(v4648)
  t592 = extract<39:32>(v4648)
  t593 = extract<31:24>(v4648)
  t594 = extract<23:16>(v4648)
  t595 = extract<15:8>(v4648)
  t596 = extract<63:56>(v4663)
  t597 = extract<55:48>(v4663)
  t598 = extract<47:40>(v4663)
  t599 = extract<39:32>(v4663)
  t600 = extract<31:24>(v4663)
  t601 = extract<23:16>(v4663)
  t602 = extract<15:8>(v4663)
  t603 = extract<63:56>(v4705)
  t604 = extract<55:48>(v4705)
  t605 = extract<47:40>(v4705)
  t606 = extract<39:32>(v4705)
  t607 = extract<31:24>(v4705)
  t608 = extract<23:16>(v4705)
  t609 = extract<15:8>(v4705)
  t610 = (v5177 - v5184)
  t611 = (extract<31:0>(v5201) & extract<31:0>(v5111))
  t612 = extract<63:56>(v5285)
  t613 = extract<55:48>(v5285)
  t614 = extract<47:40>(v5285)
  t615 = extract<39:32>(v5285)
  t616 = extract<31:24>(v5285)
  t617 = extract<23:16>(v5285)
  t618 = extract<15:8>(v5285)
  t619 = extract<63:56>(v5255)
  t620 = extract<55:48>(v5255)
  t621 = extract<47:40>(v5255)
  t622 = extract<39:32>(v5255)
  t623 = extract<31:24>(v5255)
  t624 = extract<23:16>(v5255)
  t625 = extract<15:8>(v5255)
  t626 = extract<63:56>(v5627)
  t627 = extract<55:48>(v5627)
  t628 = extract<47:40>(v5627)
  t629 = extract<39:32>(v5627)
  t630 = extract<31:24>(v5627)
  t631 = extract<23:16>(v5627)
  t632 = extract<15:8>(v5627)
  t633 = (0x1 & extract<31:0>(v5704))
  t634 = extract<63:56>(v5707)
  t635 = extract<55:48>(v5707)
  t636 = extract<47:40>(v5707)
  t637 = extract<39:32>(v5707)
  t638 = extract<31:24>(v5706)
  t639 = extract<23:16>(v5706)
  t640 = extract<15:8>(v5706)
  t641 = extract<63:56>(v5776)
  t642 = extract<55:48>(v5776)
  t643 = extract<47:40>(v5776)
  t644 = extract<39:32>(v5776)
  t645 = extract<31:24>(v5776)
  t646 = extract<23:16>(v5776)
  t647 = extract<15:8>(v5776)
  t648 = extract<63:56>(v5868)
  t649 = extract<55:48>(v5868)
  t650 = extract<47:40>(v5868)
  t651 = extract<39:32>(v5868)
  t652 = extract<31:24>(v5868)
  t653 = extract<23:16>(v5868)
  t654 = extract<15:8>(v5868)
  t655 = extract<63:56>(v6280)
  t656 = extract<55:48>(v6280)
  t657 = extract<47:40>(v6280)
  t658 = extract<39:32>(v6280)
  t659 = extract<31:24>(v6280)
  t660 = extract<23:16>(v6280)
  t661 = extract<15:8>(v6280)
  t662 = extract<63:56>(v6347)
  t663 = extract<55:48>(v6347)
  t664 = extract<47:40>(v6347)
  t665 = extract<39:32>(v6347)
  t666 = extract<31:24>(v6347)
  t667 = extract<23:16>(v6347)
  t668 = extract<15:8>(v6347)
  t669 = extract<63:56>(v6533)
  t670 = extract<55:48>(v6533)
  t671 = extract<47:40>(v6533)
  t672 = extract<39:32>(v6533)
  t673 = extract<31:24>(v6533)
  t674 = extract<23:16>(v6533)
  t675 = extract<15:8>(v6533)
  t676 = extract<63:56>(v6481)
  t677 = extract<55:48>(v6481)
  t678 = extract<47:40>(v6481)
  t679 = extract<39:32>(v6481)
  t680 = extract<31:24>(v6481)
  t681 = extract<23:16>(v6481)
  t682 = extract<15:8>(v6481)
  t683 = extract<63:56>(v6685)
  t684 = extract<55:48>(v6685)
  t685 = extract<47:40>(v6685)
  t686 = extract<39:32>(v6685)
  t687 = extract<31:24>(v6685)
  t688 = extract<23:16>(v6685)
  t689 = extract<15:8>(v6685)
  t690 = extract<31:0>(v6847)
  t691 = (v6857 & 0x7fffff)
  t692 = extract<31:0>(v6900)
  t693 = -(v6881)
  t694 = (v6925 + extract<31:0>(v6951))
  t695 = (v6970 & 0x7fffff)
  t696 = (v6970 - v6928)
  t697 = (v6989 - extract<31:0>(v6968))
  t698 = (0x7fffff & v6998)
  t699 = extract<31:0>(v7036)
  t700 = -(v6981)
  t701 = (extract<31:0>(v6900) + extract<31:0>(v6951))
  t702 = (v7070 & 0x7fffff)
  t703 = (extract<31:0>(v7093) & extract<31:0>(v6951))
  t704 = (v7095 | extract<31:0>(v7068))
  t705 = (v7007 - v6981)
  t706 = extract<63:56>(v7128)
  t707 = extract<55:48>(v7128)
  t708 = extract<47:40>(v7128)
  t709 = extract<39:32>(v7128)
  t710 = extract<31:24>(v7128)
  t711 = extract<23:16>(v7128)
  t712 = extract<15:8>(v7128)
  t713 = extract<63:56>(v7141)
  t714 = extract<55:48>(v7141)
  t715 = extract<47:40>(v7141)
  t716 = extract<39:32>(v7141)
  t717 = extract<31:24>(v7141)
  t718 = extract<23:16>(v7141)
  t719 = extract<15:8>(v7141)
  t720 = extract<63:56>(v7154)
  t721 = extract<55:48>(v7154)
  t722 = extract<47:40>(v7154)
  t723 = extract<39:32>(v7154)
  t724 = extract<31:24>(v7154)
  t725 = extract<23:16>(v7154)
  t726 = extract<15:8>(v7154)
  t727 = extract<63:56>(v6835)
  t728 = extract<55:48>(v6835)
  t729 = extract<47:40>(v6835)
  t730 = extract<39:32>(v6835)
  t731 = extract<31:24>(v6835)
  t732 = extract<23:16>(v6835)
  t733 = extract<15:8>(v6835)
  t734 = (v6928 + extract<31:0>(v6968))
  t735 = -(v7180)
  t736 = (v7189 & 0x7fffff)
  t737 = (extract<31:0>(v7212) & extract<31:0>(v6968))
  t738 = (v7214 | extract<31:0>(v7167))
  t739 = (v7222 + v7045)
  t740 = (v7241 + v7103)
  t741 = (v7250 - v7230)
  t742 = extract<63:56>(v7346)
  t743 = extract<55:48>(v7346)
  t744 = extract<47:40>(v7346)
  t745 = extract<39:32>(v7346)
  t746 = extract<31:24>(v7346)
  t747 = extract<23:16>(v7346)
  t748 = extract<15:8>(v7346)
  t749 = extract<63:56>(v7376)
  t750 = extract<55:48>(v7376)
  t751 = extract<47:40>(v7376)
  t752 = extract<39:32>(v7376)
  t753 = extract<31:24>(v7376)
  t754 = extract<23:16>(v7376)
  t755 = extract<15:8>(v7376)
  t756 = extract<63:56>(v7397)
  t757 = extract<55:48>(v7397)
  t758 = extract<47:40>(v7397)
  t759 = extract<39:32>(v7397)
  t760 = extract<31:24>(v7397)
  t761 = extract<23:16>(v7397)
  t762 = extract<15:8>(v7397)
  t763 = extract<63:56>(v7593)
  t764 = extract<55:48>(v7593)
  t765 = extract<47:40>(v7593)
  t766 = extract<39:32>(v7593)
  t767 = extract<31:24>(v7593)
  t768 = extract<23:16>(v7593)
  t769 = extract<15:8>(v7593)
  t770 = extract<63:56>(v7694)
  t771 = extract<55:48>(v7694)
  t772 = extract<47:40>(v7694)
  t773 = extract<39:32>(v7694)
  t774 = extract<31:24>(v7694)
  t775 = extract<23:16>(v7694)
  t776 = extract<15:8>(v7694)
  t777 = extract<63:56>(v7731)
  t778 = extract<55:48>(v7731)
  t779 = extract<47:40>(v7731)
  t780 = extract<39:32>(v7731)
  t781 = extract<31:24>(v7731)
  t782 = extract<23:16>(v7731)
  t783 = extract<15:8>(v7731)
  t784 = extract<63:56>(v7784)
  t785 = extract<55:48>(v7784)
  t786 = extract<47:40>(v7784)
  t787 = extract<39:32>(v7784)
  t788 = extract<31:24>(v7784)
  t789 = extract<23:16>(v7784)
  t790 = extract<15:8>(v7784)
  t791 = extract<63:56>(v7945)
  t792 = extract<55:48>(v7945)
  t793 = extract<47:40>(v7945)
  t794 = extract<39:32>(v7945)
  t795 = extract<31:24>(v7945)
  t796 = extract<23:16>(v7945)
  t797 = extract<15:8>(v7945)
  t798 = extract<63:56>(v7953)
  t799 = extract<55:48>(v7953)
  t800 = extract<47:40>(v7953)
  t801 = extract<39:32>(v7953)
  t802 = extract<31:24>(v7953)
  t803 = extract<23:16>(v7953)
  t804 = extract<15:8>(v7953)
  t805 = extract<63:56>(v7985)
  t806 = extract<55:48>(v7985)
  t807 = extract<47:40>(v7985)
  t808 = extract<39:32>(v7985)
  t809 = extract<31:24>(v7985)
  t810 = extract<23:16>(v7985)
  t811 = extract<15:8>(v7985)
  t812 = extract<63:56>(v7983)
  t813 = extract<55:48>(v7983)
  t814 = extract<47:40>(v7983)
  t815 = extract<39:32>(v7983)
  t816 = extract<31:24>(v7983)
  t817 = extract<23:16>(v7983)
  t818 = extract<15:8>(v7983)
  t819 = extract<7:0>(v8131)
  t820 = (0x2 * extract<7:0>(v8131))
  t821 = (0x3 * extract<7:0>(v8131))
  t822 = (0x4 * extract<7:0>(v8131))
  t823 = (0x5 * extract<7:0>(v8131))
  t824 = (0x6 * extract<7:0>(v8131))
  t825 = (0x7 * extract<7:0>(v8131))
  t826 = (0x8 * extract<7:0>(v8131))
  t827 = (0x9 * extract<7:0>(v8131))
  t828 = (0xa * extract<7:0>(v8131))
  t829 = (0xb * extract<7:0>(v8131))
  t830 = (0xc * extract<7:0>(v8131))
  t831 = (0xd * extract<7:0>(v8131))
  t832 = (0xe * extract<7:0>(v8131))
  t833 = (0xf * extract<7:0>(v8131))
  t834 = (0x10 * extract<7:0>(v8131))
  t835 = (0x11 * extract<7:0>(v8131))
  t836 = (0x12 * extract<7:0>(v8131))
  t837 = (0x13 * extract<7:0>(v8131))
  t838 = (0x14 * extract<7:0>(v8131))
  t839 = (0x15 * extract<7:0>(v8131))
  t840 = (0x16 * extract<7:0>(v8131))
  t841 = (0x17 * extract<7:0>(v8131))
  t842 = (0x18 * extract<7:0>(v8131))
  t843 = (0x19 * extract<7:0>(v8131))
  t844 = (0x1a * extract<7:0>(v8131))
  t845 = (0x1b * extract<7:0>(v8131))
  t846 = (0x1c * extract<7:0>(v8131))
  t847 = (0x1d * extract<7:0>(v8131))
  t848 = (0x1e * extract<7:0>(v8131))
  t849 = (0x1f * extract<7:0>(v8131))
  t850 = (0x20 * extract<7:0>(v8131))
  t851 = (0x21 * extract<7:0>(v8131))
  t852 = (0x22 * extract<7:0>(v8131))
  t853 = (0x23 * extract<7:0>(v8131))
  t854 = (0x24 * extract<7:0>(v8131))
  t855 = (0x25 * extract<7:0>(v8131))
  t856 = (0x26 * extract<7:0>(v8131))
  t857 = (0x27 * extract<7:0>(v8131))
  t858 = (0x28 * extract<7:0>(v8131))
  t859 = (0x29 * extract<7:0>(v8131))
  t860 = (0x2a * extract<7:0>(v8131))
  t861 = (0x2b * extract<7:0>(v8131))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14107be69: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1405d229d: mov rbp, rsp
    rbp = v2770;

    // 0x1405d22a7: mov r13, qword ptr [r12 + 0x198]
    r13 = v2731;

    // 0x1405d22d2: mov r10, rdx
    r10 = v2825;

    // 0x1405d22d9: mov rcx, qword ptr [r12 + 0x88]
    rcx = v2058;

    // 0x1405d22e6: mov edx, ecx
    rdx = t1;

    // 0x1405d22e8: and edx, ebx
    rdx = t2;

    // 0x1405d22ea: lea r11d, [rcx + 0xf8]
    r11 = t3;

    // 0x1405d22f1: and r11d, ebx
    r11 = t4;

    // 0x1405d22f4: mov rax, rcx
    rax = v2840;

    // 0x1405d22f7: mov r8, rcx
    r8 = v2840;

    // 0x1405d22fa: shr rax, 0x17
    rax = t5;

    // 0x1405d22fe: mov ecx, eax
    rcx = t6;

    // 0x1405d2300: and ecx, ebx
    rcx = t7;

    // 0x1405d2305: mov esi, eax
    rsi = t8;

    // 0x1405d2307: adc esi, 0
    rsi = t9;

    // 0x1405d230a: mov edi, esi
    rdi = t9;

    // 0x1405d230c: and edi, ebx
    rdi = t10;

    // 0x1405d230e: shl rsi, 0x17
    rsi = t11;

    // 0x1405d2312: or r11, rsi
    r11 = t12;

    // 0x1405d2315: mov rsi, r8
    rsi = v2868;

    // 0x1405d2318: mov r9, r8
    r9 = v2868;

    // 0x1405d231b: shr rsi, 0x2e
    rsi = t13;

    // 0x1405d2321: mov edi, esi
    rdi = t14;

    // 0x1405d2323: adc edi, 0
    rdi = t15;

    // 0x1405d2326: shl rdi, 0x2e
    rdi = t16;

    // 0x1405d2334: and r11, r8
    r11 = t17;

    // 0x1405d233e: sub r11, r15
    r11 = t18;

    // 0x1405d2341: add r11, rdi
    r11 = t19;

    // 0x1405d2344: imul r11, r10
    r11 = v2989;

    // 0x1405d234c: lea edi, [r9 + 0xf0]
    rdi = t20;

    // 0x1405d2353: and edi, ebx
    rdi = t21;

    // 0x1405d2357: adc eax, 0
    rax = t22;

    // 0x1405d235a: mov edx, eax
    rdx = t22;

    // 0x1405d235c: shl rax, 0x17
    rax = t23;

    // 0x1405d2360: or rdi, rax
    rdi = t24;

    // 0x1405d2363: and edx, ebx
    rdx = t25;

    // 0x1405d2367: adc esi, 0
    rsi = t26;

    // 0x1405d236a: shl rsi, 0x2e
    rsi = t27;

    // 0x1405d236e: and rdi, r8
    rdi = t28;

    // 0x1405d2371: or rdi, rsi
    rdi = t29;

    // 0x1405d2398: mov rdx, r9
    rdx = v2934;

    // 0x1405d239b: xor rdx, rax
    rdx = t30;

    // 0x1405d239e: imul rdx, rax
    rdx = t31;

    // 0x1405d23a2: mov rcx, rdx
    rcx = v3143;

    // 0x1405d23a5: shr rcx, 0x3c
    rcx = t32;

    // 0x1405d23a9: mov rdi, rdx
    rdi = v3143;

    // 0x1405d23ac: shr rdi, 0x20
    rdi = t33;

    // 0x1405d23b0: shr rdi, cl
    rdi = t34;

    // 0x1405d23b3: xor rdi, rdx
    rdi = t35;

    // 0x1405d23b6: imul rdi, rax
    rdi = t36;

    // 0x1405d23ba: mov r8, rdi
    r8 = v3179;

    // 0x1405d23c7: mov rdi, r9
    rdi = v2934;

    // 0x1405d23ca: xor rdi, rdx
    rdi = t37;

    // 0x1405d23cd: imul rdi, rdx
    rdi = t38;

    // 0x1405d23d1: mov rcx, rdi
    rcx = v3196;

    // 0x1405d23d4: shr rcx, 0x3c
    rcx = t39;

    // 0x1405d23d8: mov rax, rdi
    rax = v3196;

    // 0x1405d23db: shr rax, 0x20
    rax = t40;

    // 0x1405d23df: shr rax, cl
    rax = t41;

    // 0x1405d23e2: xor rax, rdi
    rax = t42;

    // 0x1405d23e5: imul rax, rdx
    rax = t43;

    // 0x1405d23e9: xor rax, r8
    rax = t44;

    // 0x1405d23ec: mov r11, r8
    r11 = v3183;

    // 0x1405d23f9: mov rdi, r9
    rdi = v2934;

    // 0x1405d2403: xor rdi, rdx
    rdi = t45;

    // 0x1405d2406: imul rdi, rdx
    rdi = t46;

    // 0x1405d240a: mov rcx, rdi
    rcx = v3267;

    // 0x1405d240d: shr rcx, 0x3c
    rcx = t47;

    // 0x1405d2411: mov r8, rdi
    r8 = v3267;

    // 0x1405d2414: shr r8, 0x20
    r8 = t48;

    // 0x1405d2418: shr r8, cl
    r8 = t49;

    // 0x1405d2425: xor rcx, rax
    rcx = t50;

    // 0x1405d2428: xor r8, rdi
    r8 = t51;

    // 0x1405d242b: imul r8, rdx
    r8 = t52;

    // 0x1405d242f: xor r8, r11
    r8 = t53;

    // 0x1405d2440: xor rax, r8
    rax = t54;

    // 0x1405d2443: or rax, rcx
    rax = t55;

    // 0x1405d2450: mov rdi, r9
    rdi = v2934;

    // 0x1405d2453: xor rdi, rdx
    rdi = t56;

    // 0x1405d2456: imul rdi, rdx
    rdi = t57;

    // 0x1405d245a: mov rcx, rdi
    rcx = v3361;

    // 0x1405d245d: shr rcx, 0x3c
    rcx = t58;

    // 0x1405d2461: mov r8, rdi
    r8 = v3361;

    // 0x1405d2464: shr r8, 0x20
    r8 = t59;

    // 0x1405d2468: shr r8, cl
    r8 = t60;

    // 0x1405d246b: xor r8, rdi
    r8 = t61;

    // 0x1405d246e: imul r8, rdx
    r8 = t62;

    // 0x1405d2472: xor r8, r11
    r8 = t63;

    // 0x1405d247f: xor rcx, r8
    rcx = t64;

    // 0x1405d2487: mov rdi, rdx
    rdi = v3419;

    // 0x1405d2491: or rcx, rax
    rcx = t65;

    // 0x1405d249a: sete r14b
    r14 = t66;

    // 0x1405d249e: and r14d, esi
    r14 = t67;

    // 0x1405d24b2: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2390;

    // 0x1405d24c1: mov r10, r15
    r10 = v2979;

    // 0x1405d2501: mov rax, qword ptr [r12 + 0xa8]
    rax = v2315;

    // 0x1405d2509: mov rdx, r15
    rdx = v2979;

    // 0x1405d251f: mov r8, qword ptr [r12 + 8]
    r8 = v2048;

    // 0x1405d2532: imul r8, r9
    r8 = t68;

    // 0x1405d253d: mov rdx, qword ptr [r12 + 0x158]
    rdx = v2059;

    // 0x1405d2545: add rdx, r8
    rdx = t69;

    // 0x1405d254f: mov r9, qword ptr [r12 + 0x30]
    r9 = v2050;

    // 0x1405d2554: mov r8, rdi
    r8 = v3426;

    // 0x1405d2557: imul r8, r9
    r8 = v3636;

    // 0x1405d256c: imul rdx, r9
    rdx = t70;

    // 0x1405d257e: mov rdi, r8
    rdi = v3640;

    // 0x1405d2581: imul rdi, r11
    rdi = t71;

    // 0x1405d2585: add rdx, rdi
    rdx = t72;

    // 0x1405d2588: imul rdx, r14
    rdx = t73;

    // 0x1405d2593: sub rdi, rdx
    rdi = t74;

    // 0x1405d25aa: imul rdx, r9
    rdx = t75;

    // 0x1405d25ae: add rdx, rdi
    rdx = t76;

    // 0x1405d25b1: add rdx, qword ptr [r12 + 0x150]
    rdx = t77;

    // 0x1405d25c0: mov rdx, qword ptr [rbp - 0x88]
    rdx = v3095;

    // 0x1405d25c7: sub rdx, r10
    rdx = t78;

    // 0x1405d25ca: mov r10, qword ptr [rbp - 0x10]
    r10 = v2825;

    // 0x1405d25ce: imul rdx, r10
    rdx = v3764;

    // 0x1405d25d6: imul rsi, r10
    rsi = v3511;

    // 0x1405d25de: imul rcx, r10
    rcx = v3538;

    // 0x1405d2623: imul rdx, r15
    rdx = v3577;

    // 0x1405d264d: imul rsi, r10
    rsi = v3932;

    // 0x1405d2658: mov rdx, qword ptr [r12 + 0xf0]
    rdx = v2406;

    // 0x1405d2665: mov rcx, rdx
    rcx = v3979;

    // 0x1405d266b: mov r8, rdx
    r8 = v3979;

    // 0x1405d266e: mov r13, rdx
    r13 = v3979;

    // 0x1405d267f: mov rsi, r15
    rsi = v4010;

    // 0x1405d2698: mov r11, rdx
    r11 = v4038;

    // 0x1405d269f: add r11, rax
    r11 = v4023;

    // 0x1405d26a2: mov r14, r11
    r14 = v4051;

    // 0x1405d26a5: add r11, rsi
    r11 = v4016;

    // 0x1405d26b5: mov r10, r11
    r10 = v4061;

    // 0x1405d26e8: mov rsi, r10
    rsi = v4080;

    // 0x1405d2707: mov rcx, rax
    rcx = v4146;

    // 0x1405d2730: mov rcx, r13
    rcx = v3994;

    // 0x1405d27a5: mov rcx, qword ptr [rbp - 0x78]
    rcx = v2673;

    // 0x1405d27a9: mov rsi, qword ptr [rcx]
    rsi = v2710;

    // 0x1405d27b3: mov rsi, qword ptr [rcx + 0x50]
    rsi = v2054;

    // 0x1405d27be: mov rsi, qword ptr [rcx + 0xe8]
    rsi = v2051;

    // 0x1405d27cc: mov r8, qword ptr [rcx + 0x170]
    r8 = v2049;

    // 0x1405d27d3: mov rcx, qword ptr [rbp - 0x88]
    rcx = v3095;

    // 0x1405d27e1: mov rdi, qword ptr [rbp - 0x48]
    rdi = v2997;

    // 0x1405d27e9: mov rdi, qword ptr [rbp - 0x60]
    rdi = v3774;

    // 0x1405d27f1: mov rcx, qword ptr [rbp - 0x68]
    rcx = v3789;

    // 0x1405d2803: mov r15, qword ptr [rbp - 0x90]
    r15 = v3419;

    // 0x1405d280a: mov rdi, r15
    rdi = v4596;

    // 0x1405d280d: imul rdi, r8
    rdi = v4547;

    // 0x1405d281f: imul rsi, r8
    rsi = t79;

    // 0x1405d2831: imul rdi, r9
    rdi = t80;

    // 0x1405d2835: add rsi, rdi
    rsi = t81;

    // 0x1405d2838: mov r13, qword ptr [rbp - 0x70]
    r13 = v3451;

    // 0x1405d283c: imul rsi, r13
    rsi = t82;

    // 0x1405d2844: sub rdi, rsi
    rdi = t83;

    // 0x1405d285b: imul rsi, r8
    rsi = t84;

    // 0x1405d285f: add rsi, rdi
    rsi = t85;

    // 0x1405d2862: mov rdi, qword ptr [rbp - 0x30]
    rdi = v3804;

    // 0x1405d2866: add rsi, qword ptr [rdi + r10]
    rsi = v4695;

    // 0x1405d2874: mov rsi, qword ptr [rbp - 0x80]
    rsi = v4269;

    // 0x1405d28ad: mov r14, rsi
    r14 = v4769;

    // 0x1405d28be: mov r11, qword ptr [rbp - 0x98]
    r11 = v2934;

    // 0x1405d28c5: imul rdx, r11
    rdx = t86;

    // 0x1405d28d3: mov r9, rdx
    r9 = v4818;

    // 0x1405d28d6: xor r9, rdi
    r9 = t87;

    // 0x1405d28d9: imul r9, rdi
    r9 = t88;

    // 0x1405d28dd: mov rcx, r9
    rcx = v4833;

    // 0x1405d28e0: shr rcx, 0x3c
    rcx = t89;

    // 0x1405d28e4: mov rsi, r9
    rsi = v4833;

    // 0x1405d28e7: shr rsi, 0x20
    rsi = t90;

    // 0x1405d28eb: shr rsi, cl
    rsi = t91;

    // 0x1405d28fb: xor rsi, r9
    rsi = t92;

    // 0x1405d28fe: imul rsi, rdi
    rsi = t93;

    // 0x1405d290c: mov rdi, rdx
    rdi = v4818;

    // 0x1405d290f: xor rdi, rax
    rdi = t94;

    // 0x1405d2912: imul rdi, rax
    rdi = t95;

    // 0x1405d2916: mov rcx, rdi
    rcx = v4894;

    // 0x1405d2919: shr rcx, 0x3c
    rcx = t96;

    // 0x1405d291d: mov r9, rdi
    r9 = v4894;

    // 0x1405d2920: shr r9, 0x20
    r9 = t97;

    // 0x1405d2924: shr r9, cl
    r9 = t98;

    // 0x1405d2927: xor r9, rdi
    r9 = t99;

    // 0x1405d292a: imul r9, rax
    r9 = t100;

    // 0x1405d292e: xor r9, rsi
    r9 = t101;

    // 0x1405d293b: mov rbx, rdx
    rbx = v4818;

    // 0x1405d293e: xor rbx, r10
    rbx = t102;

    // 0x1405d2941: imul rbx, r10
    rbx = t103;

    // 0x1405d2945: mov rcx, rbx
    rcx = v4952;

    // 0x1405d2948: shr rcx, 0x3c
    rcx = t104;

    // 0x1405d294c: mov rdi, rbx
    rdi = v4952;

    // 0x1405d294f: shr rdi, 0x20
    rdi = t105;

    // 0x1405d2953: shr rdi, cl
    rdi = t106;

    // 0x1405d2960: add rax, r9
    rax = t107;

    // 0x1405d2963: xor rdi, rbx
    rdi = t108;

    // 0x1405d2966: imul rdi, r10
    rdi = t109;

    // 0x1405d296a: xor rdi, rsi
    rdi = t110;

    // 0x1405d2977: mov r10, rdx
    r10 = v4818;

    // 0x1405d297a: xor r10, r9
    r10 = t111;

    // 0x1405d297d: imul r10, r9
    r10 = t112;

    // 0x1405d2981: mov rcx, r10
    rcx = v5020;

    // 0x1405d2984: shr rcx, 0x3c
    rcx = t113;

    // 0x1405d2988: mov rbx, r10
    rbx = v5020;

    // 0x1405d298b: shr rbx, 0x20
    rbx = t114;

    // 0x1405d298f: shr rbx, cl
    rbx = t115;

    // 0x1405d299c: xor rcx, rdi
    rcx = t116;

    // 0x1405d299f: xor rbx, r10
    rbx = t117;

    // 0x1405d29a2: imul rbx, r9
    rbx = t118;

    // 0x1405d29a6: xor rbx, rsi
    rbx = t119;

    // 0x1405d29b3: xor r9, rbx
    r9 = t120;

    // 0x1405d29b6: imul r8, qword ptr [rbp - 0x10]
    r8 = v4864;

    // 0x1405d29c0: or r9, rcx
    r9 = t121;

    // 0x1405d29c3: sete dil
    rdi = t122;

    // 0x1405d29d1: xor rdx, r9
    rdx = t123;

    // 0x1405d29d4: imul rdx, r9
    rdx = t124;

    // 0x1405d29d8: mov rcx, rdx
    rcx = v5122;

    // 0x1405d29db: shr rcx, 0x3c
    rcx = t125;

    // 0x1405d29df: mov r10, rdx
    r10 = v5122;

    // 0x1405d29e2: shr r10, 0x20
    r10 = t126;

    // 0x1405d29e6: shr r10, cl
    r10 = t127;

    // 0x1405d29f3: mov rbx, qword ptr [rbp - 0x38]
    rbx = v3960;

    // 0x1405d29fb: xor r10, rdx
    r10 = t128;

    // 0x1405d29fe: imul r10, r9
    r10 = t129;

    // 0x1405d2a02: xor r10, rsi
    r10 = t130;

    // 0x1405d2a15: sete r9b
    r9 = t131;

    // 0x1405d2a23: mov rsi, r11
    rsi = v4816;

    // 0x1405d2a26: xor rsi, rdx
    rsi = t132;

    // 0x1405d2a29: imul rsi, rdx
    rsi = t133;

    // 0x1405d2a2d: mov rcx, rsi
    rcx = v5214;

    // 0x1405d2a30: shr rcx, 0x3c
    rcx = t134;

    // 0x1405d2a34: mov r8, rsi
    r8 = v5214;

    // 0x1405d2a37: shr r8, 0x20
    r8 = t135;

    // 0x1405d2a3b: shr r8, cl
    r8 = t136;

    // 0x1405d2a3e: and r9d, edi
    r9 = t137;

    // 0x1405d2a41: imul r9, rax
    r9 = t138;

    // 0x1405d2a45: mov r10, r9
    r10 = v5251;

    // 0x1405d2a48: xor r8, rsi
    r8 = t139;

    // 0x1405d2a4b: imul r8, rdx
    r8 = t140;

    // 0x1405d2a4f: xor r8, qword ptr [rbp - 0x18]
    r8 = t141;

    // 0x1405d2a53: sub r8, r9
    r8 = t142;

    // 0x1405d2a60: add rax, r8
    rax = t143;

    // 0x1405d2a63: mov r12, rax
    r12 = v5285;

    // 0x1405d2a77: mov rax, qword ptr [rbp - 0x40]
    rax = v3585;

    // 0x1405d2a7b: mov rdi, rax
    rdi = v5308;

    // 0x1405d2a7e: xor rdi, rsi
    rdi = t144;

    // 0x1405d2a81: imul rdi, rsi
    rdi = t145;

    // 0x1405d2a85: mov rcx, rdi
    rcx = v5319;

    // 0x1405d2a88: shr rcx, 0x3c
    rcx = t146;

    // 0x1405d2a8c: mov rdx, rdi
    rdx = v5319;

    // 0x1405d2a8f: shr rdx, 0x20
    rdx = t147;

    // 0x1405d2a93: shr rdx, cl
    rdx = t148;

    // 0x1405d2aa0: mov r9, rax
    r9 = v5308;

    // 0x1405d2aa3: mov r11, rax
    r11 = v5308;

    // 0x1405d2aa6: xor r9, r8
    r9 = t149;

    // 0x1405d2aa9: imul r9, r8
    r9 = t150;

    // 0x1405d2aad: mov rcx, r9
    rcx = v5361;

    // 0x1405d2ab0: shr rcx, 0x3c
    rcx = t151;

    // 0x1405d2ab4: mov rax, r9
    rax = v5361;

    // 0x1405d2ab7: shr rax, 0x20
    rax = t152;

    // 0x1405d2abb: shr rax, cl
    rax = t153;

    // 0x1405d2abe: xor rdx, rdi
    rdx = t154;

    // 0x1405d2ac1: imul rdx, rsi
    rdx = t155;

    // 0x1405d2ac5: xor rax, r9
    rax = t156;

    // 0x1405d2ac8: imul rax, r8
    rax = t157;

    // 0x1405d2acc: xor rdx, rax
    rdx = t158;

    // 0x1405d2ad9: xor rsi, rdx
    rsi = t159;

    // 0x1405d2ae6: mov rdi, r11
    rdi = v5352;

    // 0x1405d2ae9: xor rdi, rdx
    rdi = t160;

    // 0x1405d2aec: imul rdi, rdx
    rdi = t161;

    // 0x1405d2af0: mov rcx, rdi
    rcx = v5439;

    // 0x1405d2af3: shr rcx, 0x3c
    rcx = t162;

    // 0x1405d2af7: mov r8, rdi
    r8 = v5439;

    // 0x1405d2afa: shr r8, 0x20
    r8 = t163;

    // 0x1405d2afe: shr r8, cl
    r8 = t164;

    // 0x1405d2b01: xor r8, rdi
    r8 = t165;

    // 0x1405d2b04: imul r8, rdx
    r8 = t166;

    // 0x1405d2b08: xor r8, rax
    r8 = t167;

    // 0x1405d2b15: xor rdx, r8
    rdx = t168;

    // 0x1405d2b22: mov r8, r11
    r8 = v5352;

    // 0x1405d2b25: xor r8, rdi
    r8 = t169;

    // 0x1405d2b28: imul r8, rdi
    r8 = t170;

    // 0x1405d2b2c: mov rcx, r8
    rcx = v5506;

    // 0x1405d2b2f: shr rcx, 0x3c
    rcx = t171;

    // 0x1405d2b33: mov r9, r8
    r9 = v5506;

    // 0x1405d2b36: shr r9, 0x20
    r9 = t172;

    // 0x1405d2b3a: shr r9, cl
    r9 = t173;

    // 0x1405d2b3d: or rdx, rsi
    rdx = t174;

    // 0x1405d2b40: xor r9, r8
    r9 = t175;

    // 0x1405d2b43: imul r9, rdi
    r9 = t176;

    // 0x1405d2b47: xor r9, rax
    r9 = t177;

    // 0x1405d2b54: xor rcx, r9
    rcx = t178;

    // 0x1405d2b57: mov rsi, qword ptr [rbp - 0x50]
    rsi = v2792;

    // 0x1405d2b71: sub r9, r10
    r9 = t179;

    // 0x1405d2b74: add r9, 0x7c279
    r9 = t180;

    // 0x1405d2b7b: imul r9, r15
    r9 = v5605;

    // 0x1405d2b7f: mov rdi, r12
    rdi = v5293;

    // 0x1405d2b82: sub rdi, r9
    rdi = t181;

    // 0x1405d2b85: imul rdi, r13
    rdi = t182;

    // 0x1405d2b92: mov rsi, qword ptr [rbp - 0x58]
    rsi = v3836;

    // 0x1405d2b99: lea r12, [r10 + r9]
    r12 = t183;

    // 0x1405d2b9d: add r12, rdi
    r12 = t184;

    // 0x1405d2baa: sub r15, r12
    r15 = t185;

    // 0x1405d2bb4: imul r15, rdi
    r15 = v5665;

    // 0x1405d2bba: or rcx, rdx
    rcx = t186;

    // 0x1405d2bbd: sete bl
    rbx = t187;

    // 0x1405d2bc0: and esi, ebx
    rsi = t188;

    // 0x1405d2bd0: mov r10, r11
    r10 = v5352;

    // 0x1405d2bd3: xor r10, rdx
    r10 = t189;

    // 0x1405d2bd6: imul r10, rdx
    r10 = t190;

    // 0x1405d2bda: mov rcx, r10
    rcx = v5736;

    // 0x1405d2bdd: shr rcx, 0x3c
    rcx = t191;

    // 0x1405d2be1: mov rdi, r10
    rdi = v5736;

    // 0x1405d2be4: shr rdi, 0x20
    rdi = t192;

    // 0x1405d2be8: shr rdi, cl
    rdi = t193;

    // 0x1405d2beb: xor rdi, r10
    rdi = t194;

    // 0x1405d2bee: imul rdi, rdx
    rdi = t195;

    // 0x1405d2bf2: xor rdi, rax
    rdi = t196;

    // 0x1405d2bfc: mov rax, rdi
    rax = v5776;

    // 0x1405d2bff: sub rax, r12
    rax = t197;

    // 0x1405d2c02: sub rax, r15
    rax = t198;

    // 0x1405d2c0f: add r11, rax
    r11 = t199;

    // 0x1405d2c1c: mov rdi, qword ptr [rbp - 0xa0]
    rdi = v4287;

    // 0x1405d2c23: mov r13, rdi
    r13 = v5824;

    // 0x1405d2c26: xor r13, r14
    r13 = v5822;

    // 0x1405d2c2d: mov rcx, r13
    rcx = v5835;

    // 0x1405d2c34: mov r10, r13
    r10 = v5835;

    // 0x1405d2c3b: shr r10, cl
    r10 = v5850;

    // 0x1405d2c3e: imul r11, rsi
    r11 = t200;

    // 0x1405d2c42: lea rcx, [r15 + r11]
    rcx = t201;

    // 0x1405d2c4d: add rcx, r12
    rcx = t202;

    // 0x1405d2c5a: sub r8, rcx
    r8 = t203;

    // 0x1405d2c6e: mov r14, rdi
    r14 = v5824;

    // 0x1405d2c71: xor r14, r13
    r14 = v5910;

    // 0x1405d2c78: mov rcx, r14
    rcx = v5921;

    // 0x1405d2c7f: mov rdx, r14
    rdx = v5921;

    // 0x1405d2caa: mov rax, rdi
    rax = v5824;

    // 0x1405d2cad: xor rax, r10
    rax = v5977;

    // 0x1405d2cb4: mov rcx, rax
    rcx = v5988;

    // 0x1405d2cbb: mov r14, rax
    r14 = v5988;

    // 0x1405d2cdc: mov rsi, qword ptr [rbp - 0x10]
    rsi = v2825;

    // 0x1405d2ce2: mov rbx, qword ptr [rbp - 0x50]
    rbx = v2792;

    // 0x1405d2cef: imul r8, rcx
    r8 = v5891;

    // 0x1405d2d07: mov r10, rdi
    r10 = v5824;

    // 0x1405d2d0a: xor r10, rax
    r10 = v6090;

    // 0x1405d2d11: mov rcx, r10
    rcx = v6101;

    // 0x1405d2d18: mov r14, r10
    r14 = v6101;

    // 0x1405d2d3e: mov r10, rcx
    r10 = v6165;

    // 0x1405d2d4b: xor rdi, rsi
    rdi = v6169;

    // 0x1405d2d52: mov rcx, rdi
    rcx = v6178;

    // 0x1405d2d59: mov r14, rdi
    r14 = v6178;

    // 0x1405d2d74: sub r14, r12
    r14 = t204;

    // 0x1405d2d77: sub r14, r15
    r14 = t205;

    // 0x1405d2d7a: sub r14, r11
    r14 = t206;

    // 0x1405d2d7d: sub r14, r8
    r14 = t207;

    // 0x1405d2d8a: add rax, r14
    rax = t208;

    // 0x1405d2d8d: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v4508;

    // 0x1405d2d94: mov rdx, qword ptr [rbp - 0x48]
    rdx = v5255;

    // 0x1405d2d98: add rcx, rdx
    rcx = t209;

    // 0x1405d2da2: add r9, rcx
    r9 = t210;

    // 0x1405d2da5: add r9, qword ptr [rbp - 0xc0]
    r9 = t211;

    // 0x1405d2dac: add r9, qword ptr [rbp - 0xb8]
    r9 = t212;

    // 0x1405d2db3: add r9, r8
    r9 = t213;

    // 0x1405d2dc0: add rcx, r9
    rcx = t214;

    // 0x1405d2dc7: mov r14, r10
    r14 = v6209;

    // 0x1405d2dca: add rcx, rax
    rcx = v6333;

    // 0x1405d2dd1: mov r15, qword ptr [rbp - 0x70]
    r15 = v3451;

    // 0x1405d2dd5: mov rdx, r15
    rdx = v6366;

    // 0x1405d2dd8: mov r8, qword ptr [rbp - 0x90]
    r8 = v3419;

    // 0x1405d2ddf: or rdx, r8
    rdx = t215;

    // 0x1405d2de2: imul rdx, qword ptr [rbp - 0xf0]
    rdx = t216;

    // 0x1405d2df4: mov r11, qword ptr [rbp - 0x40]
    r11 = v3585;

    // 0x1405d2df8: imul rax, r11
    rax = t217;

    // 0x1405d2dfc: mov r10, rbx
    r10 = v6048;

    // 0x1405d2e08: mov r9, qword ptr [rbp - 0xd8]
    r9 = v4581;

    // 0x1405d2e0f: mov rsi, r9
    rsi = v6410;

    // 0x1405d2e22: imul rdi, r11
    rdi = t218;

    // 0x1405d2e26: add rsi, qword ptr [rbp - 0xf8]
    rsi = v3600;

    // 0x1405d2e2d: add rax, rdx
    rax = t219;

    // 0x1405d2e30: sub rdi, rdx
    rdi = t220;

    // 0x1405d2e33: sub rsi, rdx
    rsi = t221;

    // 0x1405d2e36: mov rdx, qword ptr [rbp - 0x18]
    rdx = v5673;

    // 0x1405d2e3a: or rdx, qword ptr [rbp - 0x58]
    rdx = t222;

    // 0x1405d2e3e: mov rcx, rdi
    rcx = v6450;

    // 0x1405d2e41: imul rcx, rdx
    rcx = t223;

    // 0x1405d2e45: mov rbx, rdx
    rbx = v6468;

    // 0x1405d2e48: add rax, rcx
    rax = t224;

    // 0x1405d2e4b: sub rsi, rcx
    rsi = t225;

    // 0x1405d2e4e: sub rdi, rcx
    rdi = t226;

    // 0x1405d2e51: mov r11, qword ptr [rbp - 0x30]
    r11 = v6057;

    // 0x1405d2e55: imul rsi, r11
    rsi = v6491;

    // 0x1405d2e59: add rax, rsi
    rax = t227;

    // 0x1405d2e5c: sub rdi, rsi
    rdi = t228;

    // 0x1405d2e63: add rdi, rax
    rdi = v6513;

    // 0x1405d2e77: mov rcx, qword ptr [rbp - 0x20]
    rcx = v3636;

    // 0x1405d2e7b: imul rax, rcx
    rax = t229;

    // 0x1405d2e7f: mov rdx, rax
    rdx = v6563;

    // 0x1405d2e82: mov rax, qword ptr [rbp - 0x100]
    rax = v3640;

    // 0x1405d2e93: imul rax, rsi
    rax = t230;

    // 0x1405d2e97: add rax, rdx
    rax = t231;

    // 0x1405d2e9a: add rax, qword ptr [rbp - 0x108]
    rax = t232;

    // 0x1405d2ea1: mov rdx, rax
    rdx = v6585;

    // 0x1405d2ea4: imul rcx, rsi
    rcx = t233;

    // 0x1405d2ea8: add rcx, qword ptr [rbp - 0x110]
    rcx = t234;

    // 0x1405d2eaf: mov rax, rcx
    rax = v6599;

    // 0x1405d2eb2: imul rax, rbx
    rax = t235;

    // 0x1405d2eba: add rdx, rax
    rdx = t236;

    // 0x1405d2ebd: mov rsi, qword ptr [rbp - 0x118]
    rsi = v3743;

    // 0x1405d2ec4: sub rsi, rax
    rsi = t237;

    // 0x1405d2ec7: sub rcx, rax
    rcx = t238;

    // 0x1405d2eca: imul rsi, r11
    rsi = v6634;

    // 0x1405d2ece: add rdx, rsi
    rdx = t239;

    // 0x1405d2ed1: sub rcx, rsi
    rcx = t240;

    // 0x1405d2edc: add rcx, rdx
    rcx = v6654;

    // 0x1405d2efa: mov rcx, qword ptr [rbp - 0x98]
    rcx = v2934;

    // 0x1405d2f01: imul rdx, rcx
    rdx = t241;

    // 0x1405d2f05: sub rcx, rax
    rcx = t242;

    // 0x1405d2f12: add rcx, rsi
    rcx = t243;

    // 0x1405d2f15: mov rdi, r8
    rdi = v6370;

    // 0x1405d2f18: imul rdi, rcx
    rdi = v6731;

    // 0x1405d2f1c: sub rdx, rdi
    rdx = t244;

    // 0x1405d2f1f: sub rdx, rax
    rdx = t245;

    // 0x1405d2f22: add rdx, rsi
    rdx = t246;

    // 0x1405d2f25: imul rdx, r15
    rdx = t247;

    // 0x1405d2f29: mov rsi, r11
    rsi = v6507;

    // 0x1405d2f2c: or rsi, r14
    rsi = v6773;

    // 0x1405d2f2f: or rsi, rbx
    rsi = t248;

    // 0x1405d2f32: sub rcx, rdi
    rcx = t249;

    // 0x1405d2f35: sub rcx, rdx
    rcx = t250;

    // 0x1405d2f38: imul rcx, rsi
    rcx = t251;

    // 0x1405d2f3c: add rdi, rax
    rdi = t252;

    // 0x1405d2f3f: add rdi, rdx
    rdi = t253;

    // 0x1405d2f4c: add rax, rdi
    rax = t254;

    // 0x1405d2f4f: add rax, rcx
    rax = t255;

    // 0x1405d2f52: mov r13, r9
    r13 = v6410;

    // 0x1405d2f58: mov r10, qword ptr [rbp - 0xe8]
    r10 = v4521;

    // 0x1405d2f5f: or edx, r10d
    rdx = t256;

    // 0x1405d2f62: lea ecx, [r9 + r10]
    rcx = t257;

    // 0x1405d2f66: mov r11d, ecx
    r11 = t257;

    // 0x1405d2f75: and r11d, edx
    r11 = t258;

    // 0x1405d2f80: mov rdi, r10
    rdi = v6847;

    // 0x1405d2f83: shr rdi, 0x17
    rdi = t259;

    // 0x1405d2f87: mov rdx, r9
    rdx = v6410;

    // 0x1405d2f94: lea r14d, [rdx + rdi]
    r14 = t260;

    // 0x1405d2f98: or edx, edi
    rdx = t261;

    // 0x1405d2fa0: seta r8b
    r8 = t262;

    // 0x1405d2fa9: seta sil
    rsi = t263;

    // 0x1405d2fad: add r14d, r8d
    r14 = t264;

    // 0x1405d2fb0: mov r15d, r14d
    r15 = t264;

    // 0x1405d2fb3: and r15d, r12d
    r15 = t265;

    // 0x1405d2fb6: sub r14d, edx
    r14 = t266;

    // 0x1405d2fb9: sub r14d, esi
    r14 = t267;

    // 0x1405d2fbc: and r12d, r14d
    r12 = t268;

    // 0x1405d2fbf: shl r14, 0x17
    r14 = t269;

    // 0x1405d2fc3: or rcx, r14
    rcx = v7015;

    // 0x1405d2fca: shr r10, 0x2e
    r10 = t270;

    // 0x1405d2fd1: or r14d, r10d
    r14 = t271;

    // 0x1405d2fda: seta r11b
    r11 = t272;

    // 0x1405d2fde: add edi, r8d
    rdi = t273;

    // 0x1405d2fea: sete r9b
    r9 = t274;

    // 0x1405d2fee: and r9d, r8d
    r9 = t275;

    // 0x1405d2ff1: or r9d, r11d
    r9 = t276;

    // 0x1405d2ff9: mov r12, qword ptr [rbp - 0x78]
    r12 = v2673;

    // 0x1405d2ffd: mov r8, qword ptr [rbp - 0x10]
    r8 = v6347;

    // 0x1405d3005: mov r8, qword ptr [rbp - 0x40]
    r8 = v6533;

    // 0x1405d300e: mov r8, qword ptr [rbp - 0x20]
    r8 = v6685;

    // 0x1405d3017: seta dil
    rdi = t277;

    // 0x1405d3023: add edx, esi
    rdx = t278;

    // 0x1405d3025: neg edx
    rdx = t279;

    // 0x1405d302f: sete al
    rax = t280;

    // 0x1405d3032: and eax, esi
    rax = t281;

    // 0x1405d3034: or eax, edi
    rax = t282;

    // 0x1405d3036: add eax, r14d
    rax = t283;

    // 0x1405d3039: mov rdx, r13
    rdx = v7029;

    // 0x1405d303c: add edx, r10d
    rdx = t284;

    // 0x1405d303f: add edx, r9d
    rdx = t285;

    // 0x1405d3042: sub edx, eax
    rdx = t286;

    // 0x1405d304e: and rcx, rax
    rcx = t287;

    // 0x1405d3051: shl rdx, 0x2e
    rdx = t288;

    // 0x1405d3055: or rcx, rdx
    rcx = t289;

    // 0x1405d3063: or r15, qword ptr [rbp - 0x138]
    r15 = v3877;

    // 0x1405d3073: or rdx, qword ptr [rbp - 0x38]
    rdx = v6345;

    // 0x1405d3077: mov rsi, qword ptr [rbp - 0x128]
    rsi = v4534;

    // 0x1405d307e: sub rsi, rcx
    rsi = t290;

    // 0x1405d3085: add rsi, rcx
    rsi = v7284;

    // 0x1405d309d: mov r10, qword ptr [rbp - 0x28]
    r10 = v4547;

    // 0x1405d30a1: imul rax, r10
    rax = t291;

    // 0x1405d30b3: imul r10, rcx
    r10 = t292;

    // 0x1405d30b7: add r10, qword ptr [rbp - 0x120]
    r10 = t293;

    // 0x1405d30be: mov rdi, r10
    rdi = v7397;

    // 0x1405d30c5: mov rcx, qword ptr [rbp - 0x70]
    rcx = v3451;

    // 0x1405d30c9: or r15, rcx
    r15 = v7418;

    // 0x1405d30cc: mov r12, qword ptr [rbp - 0xd0]
    r12 = v5285;

    // 0x1405d30d3: imul r12, rcx
    r12 = t294;

    // 0x1405d30e5: sub rdx, qword ptr [rbp - 0x48]
    rdx = t295;

    // 0x1405d30e9: mov r13, qword ptr [rbp - 0xa8]
    r13 = v4508;

    // 0x1405d30f0: sub rdx, r12
    rdx = t296;

    // 0x1405d30f3: sub rdx, r13
    rdx = t297;

    // 0x1405d3100: add rbx, rdx
    rbx = t298;

    // 0x1405d3103: mov r8, qword ptr [rbp - 0x18]
    r8 = v6481;

    // 0x1405d3107: imul rdi, r8
    rdi = t299;

    // 0x1405d310b: imul rbx, r8
    rbx = t300;

    // 0x1405d3119: imul rsi, r15
    rsi = t301;

    // 0x1405d3127: add r10, rsi
    r10 = t302;

    // 0x1405d312a: imul r10, r8
    r10 = t303;

    // 0x1405d312e: or r8, r15
    r8 = t304;

    // 0x1405d3131: mov r14, qword ptr [rbp - 0xa0]
    r14 = v4287;

    // 0x1405d3138: mov r9, qword ptr [rbp - 0x80]
    r9 = v4769;

    // 0x1405d313f: imul r8, r14
    r8 = t305;

    // 0x1405d3143: mov r11, qword ptr [rbp - 0x88]
    r11 = v3095;

    // 0x1405d314a: sub r11, r9
    r11 = t306;

    // 0x1405d314d: add r9, r8
    r9 = t307;

    // 0x1405d3150: sub r11, r8
    r11 = t308;

    // 0x1405d3153: sub r14, r8
    r14 = t309;

    // 0x1405d3156: mov rax, qword ptr [rbp - 0x30]
    rax = v6057;

    // 0x1405d315a: imul r11, rax
    r11 = v7549;

    // 0x1405d315e: add r9, r11
    r9 = t310;

    // 0x1405d3161: sub r14, r11
    r14 = t311;

    // 0x1405d3164: mov rcx, qword ptr [rbp - 0x38]
    rcx = v6345;

    // 0x1405d316c: add r14, r9
    r14 = v7571;

    // 0x1405d316f: mov rdx, qword ptr [rbp - 0x78]
    rdx = v2673;

    // 0x1405d317a: mov r9, qword ptr [rbp - 0x68]
    r9 = v4600;

    // 0x1405d3188: imul r9, r8
    r9 = t312;

    // 0x1405d318c: add r9, qword ptr [rbp - 0x20]
    r9 = t313;

    // 0x1405d3190: add r9, qword ptr [rbp - 0x60]
    r9 = t314;

    // 0x1405d3194: add r9, rdi
    r9 = t315;

    // 0x1405d3197: mov r11, qword ptr [rbp - 0x130]
    r11 = v4705;

    // 0x1405d319e: sub r11, rdi
    r11 = t316;

    // 0x1405d31a1: mov r8, qword ptr [rbp - 0x28]
    r8 = v7397;

    // 0x1405d31a5: sub r8, rdi
    r8 = t317;

    // 0x1405d31a8: imul r11, rax
    r11 = v7648;

    // 0x1405d31ac: mov r14, rax
    r14 = v7565;

    // 0x1405d31af: add r9, r11
    r9 = t318;

    // 0x1405d31b2: sub r8, r11
    r8 = t319;

    // 0x1405d31b9: mov r11, rcx
    r11 = v7587;

    // 0x1405d31bc: add r8, r9
    r8 = v7672;

    // 0x1405d31c6: add r12, qword ptr [rbp - 0xc8]
    r12 = t320;

    // 0x1405d31d7: add rdi, r12
    rdi = t321;

    // 0x1405d31da: add rdi, rbx
    rdi = t322;

    // 0x1405d31ee: add rcx, qword ptr [rbp - 0xe0]
    rcx = t323;

    // 0x1405d31f5: imul rcx, qword ptr [rbp - 0x58]
    rcx = t324;

    // 0x1405d31fa: mov r8, qword ptr [rbp - 0xb0]
    r8 = v3478;

    // 0x1405d3211: add rdi, rcx
    rdi = t325;

    // 0x1405d3225: imul rdi, r15
    rdi = t326;

    // 0x1405d3229: sub rsi, r10
    rsi = t327;

    // 0x1405d3236: add rax, rsi
    rax = t328;

    // 0x1405d3239: imul rax, r14
    rax = v7819;

    // 0x1405d323d: sub rsi, rax
    rsi = t329;

    // 0x1405d324a: add rcx, rsi
    rcx = t330;

    // 0x1405d3251: mov rsi, rdi
    rsi = v7805;

    // 0x1405d3254: add rsi, r8
    rsi = t331;

    // 0x1405d3257: add rsi, r10
    rsi = t332;

    // 0x1405d325a: add rsi, rax
    rsi = t333;

    // 0x1405d325d: add rsi, rcx
    rsi = v7871;

    // 0x1405d326a: add rax, rsi
    rax = t334;

    // 0x1405d326d: add rax, qword ptr [rbp - 0x10]
    rax = t335;

    // 0x1405d3271: mov r12, rdx
    r12 = v7601;

    // 0x1405d327b: pop rbp
    rbp = v2057;

    // 0x14041b216: mov rsp, r12
    rsp = v7905;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7141;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7154;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v2054;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v6835;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v7346;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7593;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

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
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7694;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v7939;

    // 0x14014ff7b: mov rax, rcx
    rax = v7933;

    // 0x14014ff88: mov r10, rsi
    r10 = v8067;

    // 0x14014ff8b: imul r10, r8
    r10 = t336;

    // 0x14014ff8f: mov rbx, r10
    rbx = v8075;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t337;

    // 0x14014ff96: mov rcx, r10
    rcx = v8075;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t338;

    // 0x14014ff9d: shr rbx, cl
    rbx = t339;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v7989;

    // 0x14014ffa3: xor rbx, r10
    rbx = t340;

    // 0x14014ffa6: imul rbx, r8
    rbx = t341;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t342;

    // 0x14014ffad: shl rax, 0x30
    rax = t343;

    // 0x14014ffb1: or rax, r9
    rax = t344;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t345;

    // 0x14014ffc9: neg rcx
    rcx = t346;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t347;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t348;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t349;

    // 0x14014fff8: imul rdx, rbx
    rdx = t350;

    // 0x140150003: sub r9, rdx
    r9 = t351;

    // 0x140150006: mov rdx, rax
    rdx = v8131;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t352;
    *(uint8_t*)0x7fff001fee4e = t353;
    *(uint8_t*)0x7fff001fee4d = t354;
    *(uint8_t*)0x7fff001fee4c = t355;
    *(uint8_t*)0x7fff001fee4b = t356;
    *(uint8_t*)0x7fff001fee4a = t357;
    *(uint8_t*)0x7fff001fee49 = t358;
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
    *(uint8_t*)0x7fff001fee77 = t359;
    *(uint8_t*)0x7fff001fee76 = t360;
    *(uint8_t*)0x7fff001fee75 = t361;
    *(uint8_t*)0x7fff001fee74 = t362;
    *(uint8_t*)0x7fff001fee73 = t363;
    *(uint8_t*)0x7fff001fee72 = t364;
    *(uint8_t*)0x7fff001fee71 = t365;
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
    *(uint8_t*)0x7fff001fee97 = t366;
    *(uint8_t*)0x7fff001fee96 = t367;
    *(uint8_t*)0x7fff001fee95 = t368;
    *(uint8_t*)0x7fff001fee94 = t369;
    *(uint8_t*)0x7fff001fee93 = t370;
    *(uint8_t*)0x7fff001fee92 = t371;
    *(uint8_t*)0x7fff001fee91 = t372;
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
    *(uint8_t*)0x7fff001feecf = t373;
    *(uint8_t*)0x7fff001feece = t374;
    *(uint8_t*)0x7fff001feecd = t375;
    *(uint8_t*)0x7fff001feecc = t376;
    *(uint8_t*)0x7fff001feecb = t377;
    *(uint8_t*)0x7fff001feeca = t378;
    *(uint8_t*)0x7fff001feec9 = t379;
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
    *(uint8_t*)0x7fff001fee27 = t380;
    *(uint8_t*)0x7fff001fee26 = t381;
    *(uint8_t*)0x7fff001fee25 = t382;
    *(uint8_t*)0x7fff001fee24 = t383;
    *(uint8_t*)0x7fff001fee23 = t384;
    *(uint8_t*)0x7fff001fee22 = t385;
    *(uint8_t*)0x7fff001fee21 = t386;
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
    *(uint8_t*)0x7fff001fef2f = t387;
    *(uint8_t*)0x7fff001fef2e = t388;
    *(uint8_t*)0x7fff001fef2d = t389;
    *(uint8_t*)0x7fff001fef2c = t390;
    *(uint8_t*)0x7fff001fef2b = t391;
    *(uint8_t*)0x7fff001fef2a = t392;
    *(uint8_t*)0x7fff001fef29 = t393;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t394;
    *(uint8_t*)0x7fff001fef3e = t395;
    *(uint8_t*)0x7fff001fef3d = t396;
    *(uint8_t*)0x7fff001fef3c = t397;
    *(uint8_t*)0x7fff001fef3b = t398;
    *(uint8_t*)0x7fff001fef3a = t399;
    *(uint8_t*)0x7fff001fef39 = t400;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t401;
    *(uint8_t*)0x7fff001fef46 = t402;
    *(uint8_t*)0x7fff001fef45 = t403;
    *(uint8_t*)0x7fff001fef44 = t404;
    *(uint8_t*)0x7fff001fef43 = t405;
    *(uint8_t*)0x7fff001fef42 = t406;
    *(uint8_t*)0x7fff001fef41 = t407;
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
    *(uint8_t*)0x7fff001fef67 = t408;
    *(uint8_t*)0x7fff001fef66 = t409;
    *(uint8_t*)0x7fff001fef65 = t410;
    *(uint8_t*)0x7fff001fef64 = t411;
    *(uint8_t*)0x7fff001fef63 = t412;
    *(uint8_t*)0x7fff001fef62 = t413;
    *(uint8_t*)0x7fff001fef61 = t414;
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
    *(uint8_t*)0x7fff001fef97 = t415;
    *(uint8_t*)0x7fff001fef96 = t416;
    *(uint8_t*)0x7fff001fef95 = t417;
    *(uint8_t*)0x7fff001fef94 = t418;
    *(uint8_t*)0x7fff001fef93 = t419;
    *(uint8_t*)0x7fff001fef92 = t420;
    *(uint8_t*)0x7fff001fef91 = t421;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t422;
    *(uint8_t*)0x7fff001fef9e = t423;
    *(uint8_t*)0x7fff001fef9d = t424;
    *(uint8_t*)0x7fff001fef9c = t425;
    *(uint8_t*)0x7fff001fef9b = t426;
    *(uint8_t*)0x7fff001fef9a = t427;
    *(uint8_t*)0x7fff001fef99 = t428;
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
    *(uint8_t*)0x7fff001fefb7 = t429;
    *(uint8_t*)0x7fff001fefb6 = t430;
    *(uint8_t*)0x7fff001fefb5 = t431;
    *(uint8_t*)0x7fff001fefb4 = t432;
    *(uint8_t*)0x7fff001fefb3 = t433;
    *(uint8_t*)0x7fff001fefb2 = t434;
    *(uint8_t*)0x7fff001fefb1 = t435;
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

    // 0x14046aac9: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14107be7a: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14107be8b: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1405d229c: push rbp
    *(uint8_t*)0x7fff001fee37 = t408;
    *(uint8_t*)0x7fff001fee36 = t409;
    *(uint8_t*)0x7fff001fee35 = t410;
    *(uint8_t*)0x7fff001fee34 = t411;
    *(uint8_t*)0x7fff001fee33 = t412;
    *(uint8_t*)0x7fff001fee32 = t413;
    *(uint8_t*)0x7fff001fee31 = t414;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1405d22b9: cmp r13, rax
    *(bytes<0>*)<sym> = 0x3e36d96abfdc9f9;

    // 0x1405d22bc: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x1405d22cc: cmp r13, rax
    *(bytes<0>*)<sym> = 0x3e36d96abfdc9fa;

    // 0x1405d22d5: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v2825;

    // 0x1405d22e6: mov edx, ecx
    *(bytes<0>*)<sym> = t436;

    // 0x1405d22e8: and edx, ebx
    *(bytes<0>*)<sym> = t437;

    // 0x1405d22ea: lea r11d, [rcx + 0xf8]
    *(bytes<0>*)<sym> = t438;

    // 0x1405d22f1: and r11d, ebx
    *(bytes<0>*)<sym> = t439;

    // 0x1405d22fe: mov ecx, eax
    *(bytes<0>*)<sym> = t440;

    // 0x1405d2300: and ecx, ebx
    *(bytes<0>*)<sym> = t441;

    // 0x1405d2302: cmp r11d, edx
    *(bytes<0>*)<sym> = t442;

    // 0x1405d2305: mov esi, eax
    *(bytes<0>*)<sym> = t440;

    // 0x1405d2307: adc esi, 0
    *(bytes<0>*)<sym> = t443;

    // 0x1405d230c: and edi, ebx
    *(bytes<0>*)<sym> = t444;

    // 0x1405d231f: cmp edi, ecx
    *(bytes<0>*)<sym> = t445;

    // 0x1405d2321: mov edi, esi
    *(bytes<0>*)<sym> = t446;

    // 0x1405d2323: adc edi, 0
    *(bytes<0>*)<sym> = t447;

    // 0x1405d2348: mov qword ptr [rbp - 0x48], r11
    *(uint8_t*)0x7fff001fedef = t448;
    *(uint8_t*)0x7fff001fedee = t449;
    *(uint8_t*)0x7fff001feded = t450;
    *(uint8_t*)0x7fff001fedec = t451;
    *(uint8_t*)0x7fff001fedeb = t452;
    *(uint8_t*)0x7fff001fedea = t453;
    *(uint8_t*)0x7fff001fede9 = t454;
    *(uint64_t*)0x7fff001fede8 = v2997;

    // 0x1405d234c: lea edi, [r9 + 0xf0]
    *(bytes<0>*)<sym> = t455;

    // 0x1405d2353: and edi, ebx
    *(bytes<0>*)<sym> = t456;

    // 0x1405d2355: cmp edi, edx
    *(bytes<0>*)<sym> = t457;

    // 0x1405d2357: adc eax, 0
    *(bytes<0>*)<sym> = t458;

    // 0x1405d2363: and edx, ebx
    *(bytes<0>*)<sym> = t459;

    // 0x1405d2365: cmp edx, ecx
    *(bytes<0>*)<sym> = t460;

    // 0x1405d2367: adc esi, 0
    *(bytes<0>*)<sym> = t461;

    // 0x1405d2374: mov qword ptr [rbp - 0x88], rdi
    *(uint8_t*)0x7fff001fedaf = t462;
    *(uint8_t*)0x7fff001fedae = t463;
    *(uint8_t*)0x7fff001fedad = t464;
    *(uint8_t*)0x7fff001fedac = t465;
    *(uint8_t*)0x7fff001fedab = t466;
    *(uint8_t*)0x7fff001fedaa = t467;
    *(uint8_t*)0x7fff001feda9 = t468;
    *(uint64_t*)0x7fff001feda8 = v3095;

    // 0x1405d2387: cmp r13, rax
    *(bytes<0>*)<sym> = 0xa86ca81938add52e;

    // 0x1405d23fc: mov qword ptr [rbp - 0x98], r9
    *(uint8_t*)0x7fff001fed9f = t469;
    *(uint8_t*)0x7fff001fed9e = t470;
    *(uint8_t*)0x7fff001fed9d = t471;
    *(uint8_t*)0x7fff001fed9c = t472;
    *(uint8_t*)0x7fff001fed9b = t473;
    *(uint8_t*)0x7fff001fed9a = t474;
    *(uint8_t*)0x7fff001fed99 = t475;
    *(uint64_t*)0x7fff001fed98 = v2934;

    // 0x1405d2432: mov qword ptr [rbp - 0x18], r11
    *(uint8_t*)0x7fff001fee1f = t476;
    *(uint8_t*)0x7fff001fee1e = t477;
    *(uint8_t*)0x7fff001fee1d = t478;
    *(uint8_t*)0x7fff001fee1c = t479;
    *(uint8_t*)0x7fff001fee1b = t480;
    *(uint8_t*)0x7fff001fee1a = t481;
    *(uint8_t*)0x7fff001fee19 = t482;
    *(uint64_t*)0x7fff001fee18 = v3243;

    // 0x1405d248a: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v3419;

    // 0x1405d249e: and r14d, esi
    *(bytes<0>*)<sym> = t483;

    // 0x1405d24a1: mov qword ptr [rbp - 0x70], r14
    *(uint8_t*)0x7fff001fedc7 = t484;
    *(uint8_t*)0x7fff001fedc6 = t485;
    *(uint8_t*)0x7fff001fedc5 = t486;
    *(uint8_t*)0x7fff001fedc4 = t487;
    *(uint8_t*)0x7fff001fedc3 = t488;
    *(uint8_t*)0x7fff001fedc2 = t489;
    *(uint8_t*)0x7fff001fedc1 = t490;
    *(uint64_t*)0x7fff001fedc0 = v3451;

    // 0x1405d24ba: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x1;
    *(uint8_t*)0x7fff001fed83 = 0x40;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x3d;
    *(uint64_t*)0x7fff001fed80 = v3478;

    // 0x1405d2524: mov qword ptr [rbp - 0x40], r8
    *(uint8_t*)0x7fff001fedf7 = t491;
    *(uint8_t*)0x7fff001fedf6 = t492;
    *(uint8_t*)0x7fff001fedf5 = t493;
    *(uint8_t*)0x7fff001fedf4 = t494;
    *(uint8_t*)0x7fff001fedf3 = t495;
    *(uint8_t*)0x7fff001fedf2 = t496;
    *(uint8_t*)0x7fff001fedf1 = t497;
    *(uint64_t*)0x7fff001fedf0 = v3585;

    // 0x1405d2536: mov qword ptr [rbp - 0xf8], r8
    *(uint8_t*)0x7fff001fed3f = t498;
    *(uint8_t*)0x7fff001fed3e = t499;
    *(uint8_t*)0x7fff001fed3d = t500;
    *(uint8_t*)0x7fff001fed3c = t501;
    *(uint8_t*)0x7fff001fed3b = t502;
    *(uint8_t*)0x7fff001fed3a = t503;
    *(uint8_t*)0x7fff001fed39 = t504;
    *(uint64_t*)0x7fff001fed38 = v3600;

    // 0x1405d2548: mov qword ptr [rbp - 0xf0], rdx
    *(uint8_t*)0x7fff001fed47 = t505;
    *(uint8_t*)0x7fff001fed46 = t506;
    *(uint8_t*)0x7fff001fed45 = t507;
    *(uint8_t*)0x7fff001fed44 = t508;
    *(uint8_t*)0x7fff001fed43 = t509;
    *(uint8_t*)0x7fff001fed42 = t510;
    *(uint8_t*)0x7fff001fed41 = t511;
    *(uint64_t*)0x7fff001fed40 = v3617;

    // 0x1405d255b: mov qword ptr [rbp - 0x100], r8
    *(uint8_t*)0x7fff001fed37 = t512;
    *(uint8_t*)0x7fff001fed36 = t513;
    *(uint8_t*)0x7fff001fed35 = t514;
    *(uint8_t*)0x7fff001fed34 = t515;
    *(uint8_t*)0x7fff001fed33 = t516;
    *(uint8_t*)0x7fff001fed32 = t517;
    *(uint8_t*)0x7fff001fed31 = t518;
    *(uint64_t*)0x7fff001fed30 = v3640;

    // 0x1405d2570: mov qword ptr [rbp - 0x20], r9
    *(uint8_t*)0x7fff001fee17 = t519;
    *(uint8_t*)0x7fff001fee16 = t520;
    *(uint8_t*)0x7fff001fee15 = t521;
    *(uint8_t*)0x7fff001fee14 = t522;
    *(uint8_t*)0x7fff001fee13 = t523;
    *(uint8_t*)0x7fff001fee12 = t524;
    *(uint8_t*)0x7fff001fee11 = t525;
    *(uint64_t*)0x7fff001fee10 = v3636;

    // 0x1405d258c: mov qword ptr [rbp - 0x108], rdx
    *(uint8_t*)0x7fff001fed2f = t526;
    *(uint8_t*)0x7fff001fed2e = t527;
    *(uint8_t*)0x7fff001fed2d = t528;
    *(uint8_t*)0x7fff001fed2c = t529;
    *(uint8_t*)0x7fff001fed2b = t530;
    *(uint8_t*)0x7fff001fed2a = t531;
    *(uint8_t*)0x7fff001fed29 = t532;
    *(uint64_t*)0x7fff001fed28 = v3688;

    // 0x1405d2596: mov qword ptr [rbp - 0x110], rdi
    *(uint8_t*)0x7fff001fed27 = t533;
    *(uint8_t*)0x7fff001fed26 = t534;
    *(uint8_t*)0x7fff001fed25 = t535;
    *(uint8_t*)0x7fff001fed24 = t536;
    *(uint8_t*)0x7fff001fed23 = t537;
    *(uint8_t*)0x7fff001fed22 = t538;
    *(uint8_t*)0x7fff001fed21 = t539;
    *(uint64_t*)0x7fff001fed20 = v3703;

    // 0x1405d25b9: mov qword ptr [rbp - 0x118], rdx
    *(uint8_t*)0x7fff001fed1f = t540;
    *(uint8_t*)0x7fff001fed1e = t541;
    *(uint8_t*)0x7fff001fed1d = t542;
    *(uint8_t*)0x7fff001fed1c = t543;
    *(uint8_t*)0x7fff001fed1b = t544;
    *(uint8_t*)0x7fff001fed1a = t545;
    *(uint8_t*)0x7fff001fed19 = t546;
    *(uint64_t*)0x7fff001fed18 = v3743;

    // 0x1405d25d2: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = t547;
    *(uint8_t*)0x7fff001fedd6 = t548;
    *(uint8_t*)0x7fff001fedd5 = t549;
    *(uint8_t*)0x7fff001fedd4 = t550;
    *(uint8_t*)0x7fff001fedd3 = t551;
    *(uint8_t*)0x7fff001fedd2 = t552;
    *(uint8_t*)0x7fff001fedd1 = t553;
    *(uint64_t*)0x7fff001fedd0 = v3774;

    // 0x1405d25da: mov qword ptr [rbp - 0x68], rsi
    *(uint64_t*)0x7fff001fedc8 = v3789;

    // 0x1405d25e2: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v3804;

    // 0x1405d25f2: cmp r13, rdx
    *(bytes<0>*)<sym> = 0x610865072213186a;

    // 0x1405d25f9: mov qword ptr [rbp - 0x58], rsi
    *(uint64_t*)0x7fff001fedd8 = v3836;

    // 0x1405d2609: cmp r13, rdx
    *(bytes<0>*)<sym> = 0xa86ca81938add52d;

    // 0x1405d260c: mov qword ptr [rbp - 0x50], r13
    *(uint8_t*)0x7fff001fede7 = 0xec;
    *(uint8_t*)0x7fff001fede6 = 0x4c;
    *(uint8_t*)0x7fff001fede5 = 0xe6;
    *(uint8_t*)0x7fff001fede4 = 0x4;
    *(uint8_t*)0x7fff001fede3 = 0x7c;
    *(uint8_t*)0x7fff001fede2 = 0x4;
    *(uint8_t*)0x7fff001fede1 = 0x4;
    *(uint64_t*)0x7fff001fede0 = v2792;

    // 0x1405d2614: mov qword ptr [rbp - 0x138], rdi
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v3877;

    // 0x1405d2654: mov qword ptr [rbp - 0x38], rbx
    *(uint64_t*)0x7fff001fedf8 = v3960;

    // 0x1405d268d: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v4023;

    // 0x1405d26bb: mov qword ptr [rbp - 0x78], r12
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x7f;
    *(uint8_t*)0x7fff001fedbc = 0xff;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x1f;
    *(uint8_t*)0x7fff001fedb9 = 0xee;
    *(uint64_t*)0x7fff001fedb8 = v2673;

    // 0x1405d26fc: cmp edi, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1405d2705: cmp eax, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1405d272c: mov qword ptr [rbp - 0x80], rcx
    *(uint64_t*)0x7fff001fedb0 = v4269;

    // 0x1405d273b: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v4287;

    // 0x1405d2764: cmp qword ptr [rbp - 0x28], r14
    *(bytes<0>*)<sym> = v4023;

    // 0x1405d2770: cmp r14, r10
    *(bytes<0>*)<sym> = v4071;

    // 0x1405d2778: test esi, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1405d2788: cmp edi, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1405d2795: test r11d, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1405d27a2: cmp r9d, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1405d27ac: mov qword ptr [rbp - 0xa8], rsi
    *(uint8_t*)0x7fff001fed8f = 0xbf;
    *(uint8_t*)0x7fff001fed8e = 0x2c;
    *(uint8_t*)0x7fff001fed8d = 0x67;
    *(uint8_t*)0x7fff001fed8c = 0xe4;
    *(uint8_t*)0x7fff001fed8b = 0xa7;
    *(uint8_t*)0x7fff001fed8a = 0x55;
    *(uint8_t*)0x7fff001fed89 = 0xdf;
    *(uint64_t*)0x7fff001fed88 = v4508;

    // 0x1405d27b7: mov qword ptr [rbp - 0xe8], rsi
    *(uint8_t*)0x7fff001fed4f = t554;
    *(uint8_t*)0x7fff001fed4e = t555;
    *(uint8_t*)0x7fff001fed4d = t556;
    *(uint8_t*)0x7fff001fed4c = t557;
    *(uint8_t*)0x7fff001fed4b = t558;
    *(uint8_t*)0x7fff001fed4a = t559;
    *(uint8_t*)0x7fff001fed49 = t560;
    *(uint64_t*)0x7fff001fed48 = v4521;

    // 0x1405d27c5: mov qword ptr [rbp - 0x128], rsi
    *(uint8_t*)0x7fff001fed0f = t561;
    *(uint8_t*)0x7fff001fed0e = t562;
    *(uint8_t*)0x7fff001fed0d = t563;
    *(uint8_t*)0x7fff001fed0c = t564;
    *(uint8_t*)0x7fff001fed0b = t565;
    *(uint8_t*)0x7fff001fed0a = t566;
    *(uint8_t*)0x7fff001fed09 = t567;
    *(uint64_t*)0x7fff001fed08 = v4534;

    // 0x1405d27e5: mov qword ptr [rdi + r10], rcx
    *(uint8_t*)0xff = t568;
    *(uint8_t*)0xfe = t569;
    *(uint8_t*)0xfd = t570;
    *(uint8_t*)0xfc = t571;
    *(uint8_t*)0xfb = t572;
    *(uint8_t*)0xfa = t573;
    *(uint8_t*)0xf9 = t574;
    *(uint64_t*)0xf8 = v4549;

    // 0x1405d27ed: mov qword ptr [rdi + r10], rcx
    *(uint8_t*)0xf7 = t568;
    *(uint8_t*)0xf6 = t569;
    *(uint8_t*)0xf5 = t570;
    *(uint8_t*)0xf4 = t571;
    *(uint8_t*)0xf3 = t572;
    *(uint8_t*)0xf2 = t573;
    *(uint8_t*)0xf1 = t574;
    *(uint64_t*)0xf0 = v4549;

    // 0x1405d27f9: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v4581;

    // 0x1405d2811: mov qword ptr [rbp - 0x68], rdi
    *(uint8_t*)0x7fff001fedcf = t575;
    *(uint8_t*)0x7fff001fedce = t576;
    *(uint8_t*)0x7fff001fedcd = t577;
    *(uint8_t*)0x7fff001fedcc = t578;
    *(uint8_t*)0x7fff001fedcb = t579;
    *(uint8_t*)0x7fff001fedca = t580;
    *(uint8_t*)0x7fff001fedc9 = t581;
    *(uint64_t*)0x7fff001fedc8 = v4600;

    // 0x1405d2823: mov qword ptr [rbp - 0x28], r8
    *(uint8_t*)0x7fff001fee0f = t582;
    *(uint8_t*)0x7fff001fee0e = t583;
    *(uint8_t*)0x7fff001fee0d = t584;
    *(uint8_t*)0x7fff001fee0c = t585;
    *(uint8_t*)0x7fff001fee0b = t586;
    *(uint8_t*)0x7fff001fee0a = t587;
    *(uint8_t*)0x7fff001fee09 = t588;
    *(uint64_t*)0x7fff001fee08 = v4547;

    // 0x1405d2840: mov qword ptr [rbp - 0x60], rsi
    *(uint8_t*)0x7fff001fedd7 = t589;
    *(uint8_t*)0x7fff001fedd6 = t590;
    *(uint8_t*)0x7fff001fedd5 = t591;
    *(uint8_t*)0x7fff001fedd4 = t592;
    *(uint8_t*)0x7fff001fedd3 = t593;
    *(uint8_t*)0x7fff001fedd2 = t594;
    *(uint8_t*)0x7fff001fedd1 = t595;
    *(uint64_t*)0x7fff001fedd0 = v4648;

    // 0x1405d2847: mov qword ptr [rbp - 0x120], rdi
    *(uint8_t*)0x7fff001fed17 = t596;
    *(uint8_t*)0x7fff001fed16 = t597;
    *(uint8_t*)0x7fff001fed15 = t598;
    *(uint8_t*)0x7fff001fed14 = t599;
    *(uint8_t*)0x7fff001fed13 = t600;
    *(uint8_t*)0x7fff001fed12 = t601;
    *(uint8_t*)0x7fff001fed11 = t602;
    *(uint64_t*)0x7fff001fed10 = v4663;

    // 0x1405d286a: mov qword ptr [rbp - 0x130], rsi
    *(uint8_t*)0x7fff001fed07 = t603;
    *(uint8_t*)0x7fff001fed06 = t604;
    *(uint8_t*)0x7fff001fed05 = t605;
    *(uint8_t*)0x7fff001fed04 = t606;
    *(uint8_t*)0x7fff001fed03 = t607;
    *(uint8_t*)0x7fff001fed02 = t608;
    *(uint8_t*)0x7fff001fed01 = t609;
    *(uint64_t*)0x7fff001fed00 = v4705;

    // 0x1405d28b0: mov qword ptr [rbp - 0x80], rsi
    *(uint8_t*)0x7fff001fedb7 = 0xd7;
    *(uint8_t*)0x7fff001fedb6 = 0xff;
    *(uint8_t*)0x7fff001fedb5 = 0xbe;
    *(uint8_t*)0x7fff001fedb4 = 0x32;
    *(uint8_t*)0x7fff001fedb3 = 0x15;
    *(uint8_t*)0x7fff001fedb2 = 0x90;
    *(uint8_t*)0x7fff001fedb1 = 0xb5;
    *(uint64_t*)0x7fff001fedb0 = v4769;

    // 0x1405d29f7: mov qword ptr [rcx + rbx], r8
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v5089;

    // 0x1405d2a12: cmp r10, rcx
    *(bytes<0>*)<sym> = t610;

    // 0x1405d2a3e: and r9d, edi
    *(bytes<0>*)<sym> = t611;

    // 0x1405d2a66: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = t612;
    *(uint8_t*)0x7fff001fed66 = t613;
    *(uint8_t*)0x7fff001fed65 = t614;
    *(uint8_t*)0x7fff001fed64 = t615;
    *(uint8_t*)0x7fff001fed63 = t616;
    *(uint8_t*)0x7fff001fed62 = t617;
    *(uint8_t*)0x7fff001fed61 = t618;
    *(uint64_t*)0x7fff001fed60 = v5285;

    // 0x1405d2b60: mov byte ptr [rbp - 1], bl
    *(uint8_t*)0x7fff001fee2f = 0xf2;

    // 0x1405d2b6d: mov qword ptr [rbp - 0x48], r10
    *(uint8_t*)0x7fff001fedef = t619;
    *(uint8_t*)0x7fff001fedee = t620;
    *(uint8_t*)0x7fff001feded = t621;
    *(uint8_t*)0x7fff001fedec = t622;
    *(uint8_t*)0x7fff001fedeb = t623;
    *(uint8_t*)0x7fff001fedea = t624;
    *(uint8_t*)0x7fff001fede9 = t625;
    *(uint64_t*)0x7fff001fede8 = v5255;

    // 0x1405d2b89: mov qword ptr [rbp - 0xc0], rdi
    *(uint8_t*)0x7fff001fed77 = t626;
    *(uint8_t*)0x7fff001fed76 = t627;
    *(uint8_t*)0x7fff001fed75 = t628;
    *(uint8_t*)0x7fff001fed74 = t629;
    *(uint8_t*)0x7fff001fed73 = t630;
    *(uint8_t*)0x7fff001fed72 = t631;
    *(uint8_t*)0x7fff001fed71 = t632;
    *(uint64_t*)0x7fff001fed70 = v5627;

    // 0x1405d2bb0: mov qword ptr [rbp - 0x18], rdi
    *(uint64_t*)0x7fff001fee18 = v5673;

    // 0x1405d2bc0: and esi, ebx
    *(bytes<0>*)<sym> = t633;

    // 0x1405d2bc2: mov qword ptr [rbp - 0x58], rsi
    *(uint8_t*)0x7fff001feddf = t634;
    *(uint8_t*)0x7fff001fedde = t635;
    *(uint8_t*)0x7fff001feddd = t636;
    *(uint8_t*)0x7fff001feddc = t637;
    *(uint8_t*)0x7fff001feddb = t638;
    *(uint8_t*)0x7fff001fedda = t639;
    *(uint8_t*)0x7fff001fedd9 = t640;
    *(uint64_t*)0x7fff001fedd8 = v5707;

    // 0x1405d2bf5: mov qword ptr [rbp - 0xe0], rdi
    *(uint8_t*)0x7fff001fed57 = t641;
    *(uint8_t*)0x7fff001fed56 = t642;
    *(uint8_t*)0x7fff001fed55 = t643;
    *(uint8_t*)0x7fff001fed54 = t644;
    *(uint8_t*)0x7fff001fed53 = t645;
    *(uint8_t*)0x7fff001fed52 = t646;
    *(uint8_t*)0x7fff001fed51 = t647;
    *(uint64_t*)0x7fff001fed50 = v5776;

    // 0x1405d2c46: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = t648;
    *(uint8_t*)0x7fff001fed7e = t649;
    *(uint8_t*)0x7fff001fed7d = t650;
    *(uint8_t*)0x7fff001fed7c = t651;
    *(uint8_t*)0x7fff001fed7b = t652;
    *(uint8_t*)0x7fff001fed7a = t653;
    *(uint8_t*)0x7fff001fed79 = t654;
    *(uint64_t*)0x7fff001fed78 = v5868;

    // 0x1405d2ceb: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v6057;

    // 0x1405d2d38: cmp r14, rax
    *(bytes<0>*)<sym> = 0x1f785bf7daf32047;

    // 0x1405d2d9b: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = t655;
    *(uint8_t*)0x7fff001fed6e = t656;
    *(uint8_t*)0x7fff001fed6d = t657;
    *(uint8_t*)0x7fff001fed6c = t658;
    *(uint8_t*)0x7fff001fed6b = t659;
    *(uint8_t*)0x7fff001fed6a = t660;
    *(uint8_t*)0x7fff001fed69 = t661;
    *(uint64_t*)0x7fff001fed68 = v6280;

    // 0x1405d2dcd: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t662;
    *(uint8_t*)0x7fff001fee26 = t663;
    *(uint8_t*)0x7fff001fee25 = t664;
    *(uint8_t*)0x7fff001fee24 = t665;
    *(uint8_t*)0x7fff001fee23 = t666;
    *(uint8_t*)0x7fff001fee22 = t667;
    *(uint8_t*)0x7fff001fee21 = t668;
    *(uint64_t*)0x7fff001fee20 = v6347;

    // 0x1405d2e66: mov qword ptr [rbp - 0x40], rdi
    *(uint8_t*)0x7fff001fedf7 = t669;
    *(uint8_t*)0x7fff001fedf6 = t670;
    *(uint8_t*)0x7fff001fedf5 = t671;
    *(uint8_t*)0x7fff001fedf4 = t672;
    *(uint8_t*)0x7fff001fedf3 = t673;
    *(uint8_t*)0x7fff001fedf2 = t674;
    *(uint8_t*)0x7fff001fedf1 = t675;
    *(uint64_t*)0x7fff001fedf0 = v6533;

    // 0x1405d2eb6: mov qword ptr [rbp - 0x18], rbx
    *(uint8_t*)0x7fff001fee1f = t676;
    *(uint8_t*)0x7fff001fee1e = t677;
    *(uint8_t*)0x7fff001fee1d = t678;
    *(uint8_t*)0x7fff001fee1c = t679;
    *(uint8_t*)0x7fff001fee1b = t680;
    *(uint8_t*)0x7fff001fee1a = t681;
    *(uint8_t*)0x7fff001fee19 = t682;
    *(uint64_t*)0x7fff001fee18 = v6481;

    // 0x1405d2ed4: mov qword ptr [rbp - 0x38], r14
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v6345;

    // 0x1405d2edf: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t683;
    *(uint8_t*)0x7fff001fee16 = t684;
    *(uint8_t*)0x7fff001fee15 = t685;
    *(uint8_t*)0x7fff001fee14 = t686;
    *(uint8_t*)0x7fff001fee13 = t687;
    *(uint8_t*)0x7fff001fee12 = t688;
    *(uint8_t*)0x7fff001fee11 = t689;
    *(uint64_t*)0x7fff001fee10 = v6685;

    // 0x1405d2f5f: or edx, r10d
    *(bytes<0>*)<sym> = t690;

    // 0x1405d2f62: lea ecx, [r9 + r10]
    *(bytes<0>*)<sym> = t690;

    // 0x1405d2f75: and r11d, edx
    *(bytes<0>*)<sym> = t691;

    // 0x1405d2f94: lea r14d, [rdx + rdi]
    *(bytes<0>*)<sym> = t692;

    // 0x1405d2f98: or edx, edi
    *(bytes<0>*)<sym> = t692;

    // 0x1405d2f9d: cmp esi, r11d
    *(bytes<0>*)<sym> = t693;

    // 0x1405d2fa6: cmp ecx, r11d
    *(bytes<0>*)<sym> = t693;

    // 0x1405d2fad: add r14d, r8d
    *(bytes<0>*)<sym> = t694;

    // 0x1405d2fb3: and r15d, r12d
    *(bytes<0>*)<sym> = t695;

    // 0x1405d2fb6: sub r14d, edx
    *(bytes<0>*)<sym> = t696;

    // 0x1405d2fb9: sub r14d, esi
    *(bytes<0>*)<sym> = t697;

    // 0x1405d2fbc: and r12d, r14d
    *(bytes<0>*)<sym> = t698;

    // 0x1405d2fd1: or r14d, r10d
    *(bytes<0>*)<sym> = t699;

    // 0x1405d2fd7: cmp r9d, r15d
    *(bytes<0>*)<sym> = t700;

    // 0x1405d2fde: add edi, r8d
    *(bytes<0>*)<sym> = t701;

    // 0x1405d2fe4: test edi, 0x7fffff
    *(bytes<0>*)<sym> = t702;

    // 0x1405d2fee: and r9d, r8d
    *(bytes<0>*)<sym> = t703;

    // 0x1405d2ff1: or r9d, r11d
    *(bytes<0>*)<sym> = t704;

    // 0x1405d2ff6: cmp r12d, r15d
    *(bytes<0>*)<sym> = t705;

    // 0x1405d3001: mov qword ptr [r12], r8
    *(uint8_t*)0x7fff001fee47 = t706;
    *(uint8_t*)0x7fff001fee46 = t707;
    *(uint8_t*)0x7fff001fee45 = t708;
    *(uint8_t*)0x7fff001fee44 = t709;
    *(uint8_t*)0x7fff001fee43 = t710;
    *(uint8_t*)0x7fff001fee42 = t711;
    *(uint8_t*)0x7fff001fee41 = t712;
    *(uint64_t*)0x7fff001fee40 = v7128;

    // 0x1405d3009: mov qword ptr [r12 + 8], r8
    *(uint8_t*)0x7fff001fee4f = t713;
    *(uint8_t*)0x7fff001fee4e = t714;
    *(uint8_t*)0x7fff001fee4d = t715;
    *(uint8_t*)0x7fff001fee4c = t716;
    *(uint8_t*)0x7fff001fee4b = t717;
    *(uint8_t*)0x7fff001fee4a = t718;
    *(uint8_t*)0x7fff001fee49 = t719;
    *(uint64_t*)0x7fff001fee48 = v7141;

    // 0x1405d3012: mov qword ptr [r12 + 0x30], r8
    *(uint8_t*)0x7fff001fee77 = t720;
    *(uint8_t*)0x7fff001fee76 = t721;
    *(uint8_t*)0x7fff001fee75 = t722;
    *(uint8_t*)0x7fff001fee74 = t723;
    *(uint8_t*)0x7fff001fee73 = t724;
    *(uint8_t*)0x7fff001fee72 = t725;
    *(uint8_t*)0x7fff001fee71 = t726;
    *(uint64_t*)0x7fff001fee70 = v7154;

    // 0x1405d301b: mov qword ptr [r12 + 0x88], rax
    *(uint8_t*)0x7fff001feecf = t727;
    *(uint8_t*)0x7fff001feece = t728;
    *(uint8_t*)0x7fff001feecd = t729;
    *(uint8_t*)0x7fff001feecc = t730;
    *(uint8_t*)0x7fff001feecb = t731;
    *(uint8_t*)0x7fff001feeca = t732;
    *(uint8_t*)0x7fff001feec9 = t733;
    *(uint64_t*)0x7fff001feec8 = v6835;

    // 0x1405d3023: add edx, esi
    *(bytes<0>*)<sym> = t734;

    // 0x1405d3025: neg edx
    *(bytes<0>*)<sym> = t735;

    // 0x1405d3029: test edx, 0x7fffff
    *(bytes<0>*)<sym> = t736;

    // 0x1405d3032: and eax, esi
    *(bytes<0>*)<sym> = t737;

    // 0x1405d3034: or eax, edi
    *(bytes<0>*)<sym> = t738;

    // 0x1405d3036: add eax, r14d
    *(bytes<0>*)<sym> = t739;

    // 0x1405d303c: add edx, r10d
    *(bytes<0>*)<sym> = t699;

    // 0x1405d303f: add edx, r9d
    *(bytes<0>*)<sym> = t740;

    // 0x1405d3042: sub edx, eax
    *(bytes<0>*)<sym> = t741;

    // 0x1405d3088: mov qword ptr [r12 + 0xe8], rsi
    *(uint8_t*)0x7fff001fef2f = t742;
    *(uint8_t*)0x7fff001fef2e = t743;
    *(uint8_t*)0x7fff001fef2d = t744;
    *(uint8_t*)0x7fff001fef2c = t745;
    *(uint8_t*)0x7fff001fef2b = t746;
    *(uint8_t*)0x7fff001fef2a = t747;
    *(uint8_t*)0x7fff001fef29 = t748;
    *(uint64_t*)0x7fff001fef28 = v7346;

    // 0x1405d30a5: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t749;
    *(uint8_t*)0x7fff001fee16 = t750;
    *(uint8_t*)0x7fff001fee15 = t751;
    *(uint8_t*)0x7fff001fee14 = t752;
    *(uint8_t*)0x7fff001fee13 = t753;
    *(uint8_t*)0x7fff001fee12 = t754;
    *(uint8_t*)0x7fff001fee11 = t755;
    *(uint64_t*)0x7fff001fee10 = v7376;

    // 0x1405d30c1: mov qword ptr [rbp - 0x28], r10
    *(uint8_t*)0x7fff001fee0f = t756;
    *(uint8_t*)0x7fff001fee0e = t757;
    *(uint8_t*)0x7fff001fee0d = t758;
    *(uint8_t*)0x7fff001fee0c = t759;
    *(uint8_t*)0x7fff001fee0b = t760;
    *(uint8_t*)0x7fff001fee0a = t761;
    *(uint8_t*)0x7fff001fee09 = t762;
    *(uint64_t*)0x7fff001fee08 = v7397;

    // 0x1405d3173: mov qword ptr [rdx + 0xf0], r14
    *(uint8_t*)0x7fff001fef37 = t763;
    *(uint8_t*)0x7fff001fef36 = t764;
    *(uint8_t*)0x7fff001fef35 = t765;
    *(uint8_t*)0x7fff001fef34 = t766;
    *(uint8_t*)0x7fff001fef33 = t767;
    *(uint8_t*)0x7fff001fef32 = t768;
    *(uint8_t*)0x7fff001fef31 = t769;
    *(uint64_t*)0x7fff001fef30 = v7593;

    // 0x1405d31bf: mov qword ptr [rdx + 0x170], r8
    *(uint8_t*)0x7fff001fefb7 = t770;
    *(uint8_t*)0x7fff001fefb6 = t771;
    *(uint8_t*)0x7fff001fefb5 = t772;
    *(uint8_t*)0x7fff001fefb4 = t773;
    *(uint8_t*)0x7fff001fefb3 = t774;
    *(uint8_t*)0x7fff001fefb2 = t775;
    *(uint8_t*)0x7fff001fefb1 = t776;
    *(uint64_t*)0x7fff001fefb0 = v7694;

    // 0x1405d31dd: mov qword ptr [rdx + 0x198], rdi
    *(uint8_t*)0x7fff001fefdf = t777;
    *(uint8_t*)0x7fff001fefde = t778;
    *(uint8_t*)0x7fff001fefdd = t779;
    *(uint8_t*)0x7fff001fefdc = t780;
    *(uint8_t*)0x7fff001fefdb = t781;
    *(uint8_t*)0x7fff001fefda = t782;
    *(uint8_t*)0x7fff001fefd9 = t783;
    *(uint64_t*)0x7fff001fefd8 = v7731;

    // 0x1405d3214: mov qword ptr [rdx + 0x1a0], rdi
    *(uint8_t*)0x7fff001fefe7 = t784;
    *(uint8_t*)0x7fff001fefe6 = t785;
    *(uint8_t*)0x7fff001fefe5 = t786;
    *(uint8_t*)0x7fff001fefe4 = t787;
    *(uint8_t*)0x7fff001fefe3 = t788;
    *(uint8_t*)0x7fff001fefe2 = t789;
    *(uint8_t*)0x7fff001fefe1 = t790;
    *(uint64_t*)0x7fff001fefe0 = v7784;

    // 0x14041b219: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x41;
    *(uint8_t*)0x7fff001fee39 = 0xb2;
    *(uint64_t*)0x7fff001fee38 = 0x14041b21e;

    // 0x14041b226: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x41;
    *(uint8_t*)0x7fff001feff9 = 0xb2;
    *(uint64_t*)0x7fff001feff8 = 0x14041b22a;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t791;
    *(uint8_t*)0x7fff001feff6 = t792;
    *(uint8_t*)0x7fff001feff5 = t793;
    *(uint8_t*)0x7fff001feff4 = t794;
    *(uint8_t*)0x7fff001feff3 = t795;
    *(uint8_t*)0x7fff001feff2 = t796;
    *(uint8_t*)0x7fff001feff1 = t797;
    *(uint64_t*)0x7fff001feff0 = v7945;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t798;
    *(uint8_t*)0x7fff001fefee = t799;
    *(uint8_t*)0x7fff001fefed = t800;
    *(uint8_t*)0x7fff001fefec = t801;
    *(uint8_t*)0x7fff001fefeb = t802;
    *(uint8_t*)0x7fff001fefea = t803;
    *(uint8_t*)0x7fff001fefe9 = t804;
    *(uint64_t*)0x7fff001fefe8 = v7953;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t805;
    *(uint8_t*)0x7fff001fefe6 = t806;
    *(uint8_t*)0x7fff001fefe5 = t807;
    *(uint8_t*)0x7fff001fefe4 = t808;
    *(uint8_t*)0x7fff001fefe3 = t809;
    *(uint8_t*)0x7fff001fefe2 = t810;
    *(uint8_t*)0x7fff001fefe1 = t811;
    *(uint64_t*)0x7fff001fefe0 = v7985;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t812;
    *(uint8_t*)0x7fff001fefde = t813;
    *(uint8_t*)0x7fff001fefdd = t814;
    *(uint8_t*)0x7fff001fefdc = t815;
    *(uint8_t*)0x7fff001fefdb = t816;
    *(uint8_t*)0x7fff001fefda = t817;
    *(uint8_t*)0x7fff001fefd9 = t818;
    *(uint64_t*)0x7fff001fefd8 = v7983;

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
    *(uint8_t*)0x0 = t819;
    *(uint8_t*)0x0 = t819;

    // 0x17d7a31d5cd24614: add byte ptr [rax], al
    *(uint8_t*)0x0 = t820;
    *(uint8_t*)0x0 = t820;

    // 0x17d7a31d5cd24616: add byte ptr [rax], al
    *(uint8_t*)0x0 = t821;
    *(uint8_t*)0x0 = t821;

    // 0x17d7a31d5cd24618: add byte ptr [rax], al
    *(uint8_t*)0x0 = t822;
    *(uint8_t*)0x0 = t822;

    // 0x17d7a31d5cd2461a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t823;
    *(uint8_t*)0x0 = t823;

    // 0x17d7a31d5cd2461c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t824;
    *(uint8_t*)0x0 = t824;

    // 0x17d7a31d5cd2461e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t825;
    *(uint8_t*)0x0 = t825;

    // 0x17d7a31d5cd24620: add byte ptr [rax], al
    *(uint8_t*)0x0 = t826;
    *(uint8_t*)0x0 = t826;

    // 0x17d7a31d5cd24622: add byte ptr [rax], al
    *(uint8_t*)0x0 = t827;
    *(uint8_t*)0x0 = t827;

    // 0x17d7a31d5cd24624: add byte ptr [rax], al
    *(uint8_t*)0x0 = t828;
    *(uint8_t*)0x0 = t828;

    // 0x17d7a31d5cd24626: add byte ptr [rax], al
    *(uint8_t*)0x0 = t829;
    *(uint8_t*)0x0 = t829;

    // 0x17d7a31d5cd24628: add byte ptr [rax], al
    *(uint8_t*)0x0 = t830;
    *(uint8_t*)0x0 = t830;

    // 0x17d7a31d5cd2462a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t831;
    *(uint8_t*)0x0 = t831;

    // 0x17d7a31d5cd2462c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t832;
    *(uint8_t*)0x0 = t832;

    // 0x17d7a31d5cd2462e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t833;
    *(uint8_t*)0x0 = t833;

    // 0x17d7a31d5cd24630: add byte ptr [rax], al
    *(uint8_t*)0x0 = t834;
    *(uint8_t*)0x0 = t834;

    // 0x17d7a31d5cd24632: add byte ptr [rax], al
    *(uint8_t*)0x0 = t835;
    *(uint8_t*)0x0 = t835;

    // 0x17d7a31d5cd24634: add byte ptr [rax], al
    *(uint8_t*)0x0 = t836;
    *(uint8_t*)0x0 = t836;

    // 0x17d7a31d5cd24636: add byte ptr [rax], al
    *(uint8_t*)0x0 = t837;
    *(uint8_t*)0x0 = t837;

    // 0x17d7a31d5cd24638: add byte ptr [rax], al
    *(uint8_t*)0x0 = t838;
    *(uint8_t*)0x0 = t838;

    // 0x17d7a31d5cd2463a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t839;
    *(uint8_t*)0x0 = t839;

    // 0x17d7a31d5cd2463c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t840;
    *(uint8_t*)0x0 = t840;

    // 0x17d7a31d5cd2463e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t841;
    *(uint8_t*)0x0 = t841;

    // 0x17d7a31d5cd24640: add byte ptr [rax], al
    *(uint8_t*)0x0 = t842;
    *(uint8_t*)0x0 = t842;

    // 0x17d7a31d5cd24642: add byte ptr [rax], al
    *(uint8_t*)0x0 = t843;
    *(uint8_t*)0x0 = t843;

    // 0x17d7a31d5cd24644: add byte ptr [rax], al
    *(uint8_t*)0x0 = t844;
    *(uint8_t*)0x0 = t844;

    // 0x17d7a31d5cd24646: add byte ptr [rax], al
    *(uint8_t*)0x0 = t845;
    *(uint8_t*)0x0 = t845;

    // 0x17d7a31d5cd24648: add byte ptr [rax], al
    *(uint8_t*)0x0 = t846;
    *(uint8_t*)0x0 = t846;

    // 0x17d7a31d5cd2464a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t847;
    *(uint8_t*)0x0 = t847;

    // 0x17d7a31d5cd2464c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t848;
    *(uint8_t*)0x0 = t848;

    // 0x17d7a31d5cd2464e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t849;
    *(uint8_t*)0x0 = t849;

    // 0x17d7a31d5cd24650: add byte ptr [rax], al
    *(uint8_t*)0x0 = t850;
    *(uint8_t*)0x0 = t850;

    // 0x17d7a31d5cd24652: add byte ptr [rax], al
    *(uint8_t*)0x0 = t851;
    *(uint8_t*)0x0 = t851;

    // 0x17d7a31d5cd24654: add byte ptr [rax], al
    *(uint8_t*)0x0 = t852;
    *(uint8_t*)0x0 = t852;

    // 0x17d7a31d5cd24656: add byte ptr [rax], al
    *(uint8_t*)0x0 = t853;
    *(uint8_t*)0x0 = t853;

    // 0x17d7a31d5cd24658: add byte ptr [rax], al
    *(uint8_t*)0x0 = t854;
    *(uint8_t*)0x0 = t854;

    // 0x17d7a31d5cd2465a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t855;
    *(uint8_t*)0x0 = t855;

    // 0x17d7a31d5cd2465c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t856;
    *(uint8_t*)0x0 = t856;

    // 0x17d7a31d5cd2465e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t857;
    *(uint8_t*)0x0 = t857;

    // 0x17d7a31d5cd24660: add byte ptr [rax], al
    *(uint8_t*)0x0 = t858;
    *(uint8_t*)0x0 = t858;

    // 0x17d7a31d5cd24662: add byte ptr [rax], al
    *(uint8_t*)0x0 = t859;
    *(uint8_t*)0x0 = t859;

    // 0x17d7a31d5cd24664: add byte ptr [rax], al
    *(uint8_t*)0x0 = t860;
    *(uint8_t*)0x0 = t860;

    // 0x17d7a31d5cd24666: add byte ptr [rax], al
    *(uint8_t*)0x0 = t861;
    *(uint8_t*)0x0 = t861;
```
