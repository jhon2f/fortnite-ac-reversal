# Devirtualized pseudocode — chain driver_1404980ca

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1404980ca` |
| seed | `0x81e5e34844bd5de4` |
| insns_emulated | `3833` |
| expected_insns | `966` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x6000000019ea` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 903 |
| raw mem_writes | 6877 |
| stmts after lifting | 2254 |
| constant-only writes before fold | 1178 |
| constant-only writes after fold  | 1178 |
| byte-stores coalesced | 125 |
| stmts killed by DCE | 568 |
| CSE duplicate RHS avoided | 52 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.26 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0xa
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x6000000019ec
```

## CSE common sub-expressions

```
    t1 = (v2941 ^ v2937)
    t2 = (v2943 * v2937)
    t3 = (v2954 >> 0x3c)
    t4 = (v2963 >> 0x20)
    t5 = (v2965 >> (zext<64>(extract<7:0>(v2956)) & 0x3f))
    t6 = (v2972 ^ v2950)
    t7 = (v2987 * v2937)
    t8 = (v3000 ^ v2998)
    t9 = (v3002 * v2998)
   t10 = (v3013 >> 0x3c)
   t11 = (v3022 >> 0x20)
   t12 = (v3024 >> (zext<64>(extract<7:0>(v3015)) & 0x3f))
   t13 = (v3031 ^ v3009)
   t14 = (v3038 * v2998)
   t15 = (v3045 ^ v2994)
   t16 = (v3056 ^ v3049)
   t17 = (v3067 ^ v3065)
   t18 = (v3080 * v3065)
   t19 = (v3091 >> 0x3c)
   t20 = (v3100 >> 0x20)
   t21 = (v3102 >> (zext<64>(extract<7:0>(v3093)) & 0x3f))
   t22 = (v3109 ^ v3087)
   t23 = (v3116 * v3065)
   t24 = (v3123 ^ v2994)
   t25 = (v3145 ^ v3127)
   t26 = (v3147 | v3058)
   t27 = concat(0x0, ((v3166 == 1) ? 0x1 : 0x0))
   t28 = (v3172 ^ v3170)
   t29 = (v3174 * v3170)
   t30 = (v3185 >> 0x3c)
   t31 = (v3194 >> 0x20)
   t32 = (v3196 >> (zext<64>(extract<7:0>(v3187)) & 0x3f))
   t33 = (v3203 ^ v3181)
   t34 = (v3210 * v3170)
   t35 = (v3217 ^ v2994)
   t36 = concat(0x0, ((v3236 == 1) ? 0x1 : 0x0))
   t37 = zext<?>(v3389)
   t38 = (v3419 * v3390)
   t39 = (v3442 - v3427)
   t40 = (v3359 + v3444)
   t41 = (v3906 - v3860)
   t42 = (v3484 - v3918)
   t43 = (v3918 + v3860)
   t44 = (v4075 + v3908)
   t45 = (v4082 - v3621)
   t46 = (v4098 + v4090)
   t47 = (v3695 - v4108)
   t48 = (v4108 + v3800)
   t49 = (v4225 - v4290)
   t50 = (v4292 + v4313)
   t51 = (v4313 - v4290)
   t52 = (v4333 - v4329)
   t53 = (v4272 + v4290)
   t54 = (v4349 + v4329)
   t55 = (v4357 + v4373)
   t56 = (v4852 - v4290)
   t57 = (v4877 ^ v4875)
   t58 = (v4879 * v4875)
   t59 = (v4890 >> 0x3c)
   t60 = (v4899 >> 0x20)
   t61 = (v4901 >> (zext<64>(extract<7:0>(v4892)) & 0x3f))
   t62 = (v4908 ^ v4886)
   t63 = (v4928 ^ v4924)
   t64 = (v4930 * v4924)
   t65 = (v4941 >> 0x3c)
   t66 = (v4950 >> 0x20)
   t67 = (v4952 >> (zext<64>(extract<7:0>(v4943)) & 0x3f))
   t68 = (v4922 * v4875)
   t69 = (v4966 ^ v2994)
   t70 = (v4959 ^ v4937)
   t71 = (v4990 * v4924)
   t72 = (v5003 ^ v5001)
   t73 = (v5005 * v5001)
   t74 = (v5016 >> 0x3c)
   t75 = (v5025 >> 0x20)
   t76 = (v5027 >> (zext<64>(extract<7:0>(v5018)) & 0x3f))
   t77 = (v5034 ^ v5012)
   t78 = (v5041 * v5001)
   t79 = (v4997 ^ v5048)
   t80 = (v5061 ^ v5059)
   t81 = (v5063 * v5059)
   t82 = (v5074 >> 0x3c)
   t83 = (v5083 >> 0x20)
   t84 = (v5085 >> (zext<64>(extract<7:0>(v5076)) & 0x3f))
   t85 = (v5099 ^ v5052)
   t86 = (v5092 ^ v5070)
   t87 = (v5108 * v5059)
   t88 = (v5115 ^ v5048)
   t89 = (v5126 ^ v5119)
   t90 = (v5128 | v5101)
   t91 = (v5144 ^ v5142)
   t92 = (v5146 * v5142)
   t93 = (v5157 >> 0x3c)
   t94 = (v5166 >> 0x20)
   t95 = (v5168 >> (zext<64>(extract<7:0>(v5159)) & 0x3f))
   t96 = (v5175 ^ v5153)
   t97 = (v5182 * v5142)
   t98 = (v5189 ^ v5048)
   t99 = (v5200 ^ v5193)
  t100 = (v4873 + v4290)
  t101 = (v5228 + v4977)
  t102 = (v5230 * v3390)
  t103 = (v5284 - v5238)
  t104 = (v5202 | v5135)
  t105 = concat(0x0, ((v5310 == 1) ? 0x1 : 0x0))
  t106 = (v5329 ^ v5327)
  t107 = (v5331 * v5327)
  t108 = (v5342 >> 0x3c)
  t109 = (v5338 >> 0x20)
  t110 = (v5353 >> (zext<64>(extract<7:0>(v5346)) & 0x3f))
  t111 = (v5360 ^ v5344)
  t112 = (v5367 * v5327)
  t113 = (v5374 ^ v5048)
  t114 = (v5294 + v5238)
  t115 = (v5378 - v5385)
  t116 = (v5401 + v5393)
  t117 = zext<?>(v5411)
  t118 = zext<?>(v5414)
  t119 = (v5437 ^ v5435)
  t120 = (v5439 * v5435)
  t121 = (v5450 >> 0x3c)
  t122 = (v5459 >> 0x20)
  t123 = (v5461 >> (zext<64>(extract<7:0>(v5452)) & 0x3f))
  t124 = (v5403 * v5422)
  t125 = (v5475 + v5385)
  t126 = (v5468 ^ v5446)
  t127 = (v5487 * v5435)
  t128 = (v5500 ^ v5498)
  t129 = (v5502 * v5498)
  t130 = (v5513 >> 0x3c)
  t131 = (v5522 >> 0x20)
  t132 = (v5524 >> (zext<64>(extract<7:0>(v5515)) & 0x3f))
  t133 = (v5531 ^ v5509)
  t134 = (v5538 * v5498)
  t135 = (v5494 ^ v5545)
  t136 = (v5558 ^ v5556)
  t137 = (v5560 * v5556)
  t138 = (v5571 >> 0x3c)
  t139 = (v5580 >> 0x20)
  t140 = (v5582 >> (zext<64>(extract<7:0>(v5573)) & 0x3f))
  t141 = (v5596 ^ v5549)
  t142 = (v5589 ^ v5567)
  t143 = (v5605 * v5556)
  t144 = (v5612 ^ v5545)
  t145 = (v5623 ^ v5616)
  t146 = -(v5643)
  t147 = (v5653 - v5479)
  t148 = (v5625 | v5598)
  t149 = concat(0x0, ((v5687 == 1) ? 0x1 : 0x0))
  t150 = (v5704 ^ v5702)
  t151 = (v5706 * v5702)
  t152 = (v5717 >> 0x3c)
  t153 = (v5726 >> 0x20)
  t154 = (v5728 >> (zext<64>(extract<7:0>(v5719)) & 0x3f))
  t155 = (v5735 ^ v5713)
  t156 = (v5757 * v5702)
  t157 = concat(0x0, (((v5687 == 1) ? 0x1 : 0x0) & 0x1))
  t158 = (v5764 ^ v5545)
  t159 = (v5782 ^ v5775)
  t160 = concat(0x0, ((v5789 == 1) ? 0x1 : 0x0))
  t161 = zext<?>(v5807)
  t162 = zext<?>(v5810)
  t163 = (v4290 ^ v5831)
  t164 = (v5833 * v5831)
  t165 = (v5844 >> 0x3c)
  t166 = (v5853 >> 0x20)
  t167 = (v5855 >> (zext<64>(extract<7:0>(v5846)) & 0x3f))
  t168 = (v5862 ^ v5840)
  t169 = (v5869 * v5831)
  t170 = (v5876 ^ v5545)
  t171 = (v5887 + v5880)
  t172 = (v5897 - v5680)
  t173 = (v5889 + v5899)
  t174 = (v5918 * v5818)
  t175 = (v5680 + v5926)
  t176 = (v5645 - v5930)
  t177 = (v5957 + v5949)
  t178 = (v6408 + v5899)
  t179 = (v6415 - v5926)
  t180 = (v6423 - v6108)
  t181 = (v6439 + v6431)
  t182 = (v5479 + v3238)
  t183 = (v6449 + v5930)
  t184 = (v6457 + v6108)
  t185 = (v6473 + v6465)
  t186 = (v6523 | v6530)
  t187 = (v6532 | v6539)
  t188 = (v6548 * v6541)
  t189 = (v6554 + v3281)
  t190 = (v6556 - v6550)
  t191 = (v6550 + v3427)
  t192 = (v6580 + v6572)
  t193 = (v6582 + v6614)
  t194 = (v6644 | v6539)
  t195 = (v6653 | v6530)
  t196 = (v6662 | v6646)
  t197 = (v6711 * v6691)
  t198 = (v6717 + v6713)
  t199 = (v6719 * v3609)
  t200 = (v6751 * v3390)
  t201 = (v6763 - v6759)
  t202 = (v6775 + v6767)
  t203 = (v6791 + v6767)
  t204 = (v6798 - v6785)
  t205 = (v6814 + v6806)
  t206 = (v6816 * v6669)
  t207 = (v6824 - v6785)
  t208 = (v6836 - v6832)
  t209 = (v6852 + v6844)
  t210 = (v6678 | v6660)
  t211 = (v6854 * v6869)
  t212 = (v6759 + v6882)
  t213 = (v6888 + v6785)
  t214 = (v6896 + v6832)
  t215 = (v6912 + v6904)
  t216 = (v6914 + v6876)
  t217 = (v6930 - v6932)
  t218 = concat(extract<63:8>(v6876), 0x0)
  t219 = (v6951 | v5682)
  t220 = concat(extract<63:8>(v6922), ((v6958 == 0) ? 0x1 : 0x0))
  t221 = concat(extract<63:8>(v6922), (((v6958 == 0) ? 0x1 : 0x0) & 0x56))
  t222 = zext<?>(v7025)
  t223 = (v7026 | v7028)
  t224 = (v7030 * v6934)
  t225 = (v7037 + v6932)
  t226 = (v7062 * v7064)
  t227 = (v6541 | v7070)
  t228 = (v7072 * v7064)
  t229 = (v7085 * v7079)
  t230 = (v7087 + v7066)
  t231 = (v7064 * v7083)
  t232 = (v7079 * v7060)
  t233 = (v7111 + v7103)
  t234 = (v7123 + v7091)
  t235 = zext<?>(v7150)
  t236 = zext<?>(v7158)
  t237 = (v7172 * v7159)
  t238 = zext<?>(v7225)
  t239 = (v7242 - v7174)
  t240 = (v7254 - (v7168 + zext<?>(v7264)))
  t241 = (v7280 + v7270)
  t242 = ((v7272 + v7252) + zext<?>(v7284))
  t243 = (v7290 * v7233)
  t244 = (v7282 * v7233)
  t245 = (v7306 + v3516)
  t246 = ((v7168 + v3546) + zext<?>(v7310))
  t247 = (v7308 + v7302)
  t248 = ((v7332 + v7298) + zext<?>(v7326))
  t249 = (v7366 - v7373)
  t250 = (v7383 + v7375)
  t251 = (v7393 + v7373)
  t252 = (v7416 + v4970)
  t253 = (v7418 * v7070)
  t254 = (v7430 - v7426)
  t255 = (v7426 + v3238)
  t256 = (v7448 + v7440)
  t257 = (v7450 + v7460)
  t258 = (v7483 * v7070)
  t259 = (v7489 * v7070)
  t260 = (v7495 + v7491)
  t261 = (v7491 - v7505)
  t262 = (v7517 + v7509)
  t263 = (v7519 * v5415)
  t264 = (v7509 - v7527)
  t265 = (v7539 + v7531)
  t266 = (v7541 * v6646)
  t267 = (v7531 - v7549)
  t268 = (v7561 + v7553)
  t269 = (v7553 - v7571)
  t270 = (v7583 + v7575)
  t271 = (v7485 + v6886)
  t272 = (v7597 + v7505)
  t273 = (v7605 + v7527)
  t274 = (v7613 + v7549)
  t275 = (v7621 + v7571)
  t276 = (v7645 + v7637)
  t277 = (v7647 + v6498)
  t278 = zext<?>(v7745)
  t279 = extract<63:56>(v2048)
  t280 = extract<55:48>(v2048)
  t281 = extract<47:40>(v2048)
  t282 = extract<39:32>(v2048)
  t283 = extract<31:24>(v2048)
  t284 = extract<23:16>(v2048)
  t285 = extract<15:8>(v2048)
  t286 = extract<63:56>(v2050)
  t287 = extract<55:48>(v2050)
  t288 = extract<47:40>(v2050)
  t289 = extract<39:32>(v2050)
  t290 = extract<31:24>(v2050)
  t291 = extract<23:16>(v2050)
  t292 = extract<15:8>(v2050)
  t293 = extract<63:56>(v2054)
  t294 = extract<55:48>(v2054)
  t295 = extract<47:40>(v2054)
  t296 = extract<39:32>(v2054)
  t297 = extract<31:24>(v2054)
  t298 = extract<23:16>(v2054)
  t299 = extract<15:8>(v2054)
  t300 = extract<63:56>(v2058)
  t301 = extract<55:48>(v2058)
  t302 = extract<47:40>(v2058)
  t303 = extract<39:32>(v2058)
  t304 = extract<31:24>(v2058)
  t305 = extract<23:16>(v2058)
  t306 = extract<15:8>(v2058)
  t307 = extract<63:56>(v2056)
  t308 = extract<55:48>(v2056)
  t309 = extract<47:40>(v2056)
  t310 = extract<39:32>(v2056)
  t311 = extract<31:24>(v2056)
  t312 = extract<23:16>(v2056)
  t313 = extract<15:8>(v2056)
  t314 = extract<63:56>(v2051)
  t315 = extract<55:48>(v2051)
  t316 = extract<47:40>(v2051)
  t317 = extract<39:32>(v2051)
  t318 = extract<31:24>(v2051)
  t319 = extract<23:16>(v2051)
  t320 = extract<15:8>(v2051)
  t321 = extract<63:56>(v2053)
  t322 = extract<55:48>(v2053)
  t323 = extract<47:40>(v2053)
  t324 = extract<39:32>(v2053)
  t325 = extract<31:24>(v2053)
  t326 = extract<23:16>(v2053)
  t327 = extract<15:8>(v2053)
  t328 = extract<63:56>(v2055)
  t329 = extract<55:48>(v2055)
  t330 = extract<47:40>(v2055)
  t331 = extract<39:32>(v2055)
  t332 = extract<31:24>(v2055)
  t333 = extract<23:16>(v2055)
  t334 = extract<15:8>(v2055)
  t335 = extract<63:56>(v2057)
  t336 = extract<55:48>(v2057)
  t337 = extract<47:40>(v2057)
  t338 = extract<39:32>(v2057)
  t339 = extract<31:24>(v2057)
  t340 = extract<23:16>(v2057)
  t341 = extract<15:8>(v2057)
  t342 = extract<63:56>(v2403)
  t343 = extract<55:48>(v2403)
  t344 = extract<47:40>(v2403)
  t345 = extract<39:32>(v2403)
  t346 = extract<31:24>(v2403)
  t347 = extract<23:16>(v2403)
  t348 = extract<15:8>(v2403)
  t349 = extract<63:56>(v2059)
  t350 = extract<55:48>(v2059)
  t351 = extract<47:40>(v2059)
  t352 = extract<39:32>(v2059)
  t353 = extract<31:24>(v2059)
  t354 = extract<23:16>(v2059)
  t355 = extract<15:8>(v2059)
  t356 = extract<63:56>(v2049)
  t357 = extract<55:48>(v2049)
  t358 = extract<47:40>(v2049)
  t359 = extract<39:32>(v2049)
  t360 = extract<31:24>(v2049)
  t361 = extract<23:16>(v2049)
  t362 = extract<15:8>(v2049)
  t363 = extract<63:56>(v2939)
  t364 = extract<55:48>(v2939)
  t365 = extract<47:40>(v2939)
  t366 = extract<39:32>(v2939)
  t367 = extract<31:24>(v2939)
  t368 = extract<23:16>(v2939)
  t369 = extract<15:8>(v2939)
  t370 = extract<63:56>(v2994)
  t371 = extract<55:48>(v2994)
  t372 = extract<47:40>(v2994)
  t373 = extract<39:32>(v2994)
  t374 = extract<31:24>(v2994)
  t375 = extract<23:16>(v2994)
  t376 = extract<15:8>(v2994)
  t377 = (v3221 - v3228)
  t378 = extract<63:56>(v3253)
  t379 = extract<55:48>(v3253)
  t380 = extract<47:40>(v3253)
  t381 = extract<39:32>(v3253)
  t382 = extract<31:24>(v3253)
  t383 = extract<23:16>(v3253)
  t384 = extract<15:8>(v3253)
  t385 = extract<63:56>(v3281)
  t386 = extract<55:48>(v3281)
  t387 = extract<47:40>(v3281)
  t388 = extract<39:32>(v3281)
  t389 = extract<31:24>(v3281)
  t390 = extract<23:16>(v3281)
  t391 = extract<15:8>(v3281)
  t392 = extract<63:56>(v3294)
  t393 = extract<55:48>(v3294)
  t394 = extract<47:40>(v3294)
  t395 = extract<39:32>(v3294)
  t396 = extract<31:24>(v3294)
  t397 = extract<23:16>(v3294)
  t398 = extract<15:8>(v3294)
  t399 = extract<63:56>(v3333)
  t400 = extract<55:48>(v3333)
  t401 = extract<47:40>(v3333)
  t402 = extract<39:32>(v3333)
  t403 = extract<31:24>(v3333)
  t404 = extract<23:16>(v3333)
  t405 = extract<15:8>(v3333)
  t406 = (extract<31:0>(v3387) & extract<31:0>(v3168))
  t407 = extract<63:56>(v3390)
  t408 = extract<55:48>(v3390)
  t409 = extract<47:40>(v3390)
  t410 = extract<39:32>(v3390)
  t411 = extract<31:24>(v3389)
  t412 = extract<23:16>(v3389)
  t413 = extract<15:8>(v3389)
  t414 = extract<63:56>(v3427)
  t415 = extract<55:48>(v3427)
  t416 = extract<47:40>(v3427)
  t417 = extract<39:32>(v3427)
  t418 = extract<31:24>(v3427)
  t419 = extract<23:16>(v3427)
  t420 = extract<15:8>(v3427)
  t421 = extract<63:56>(v3444)
  t422 = extract<55:48>(v3444)
  t423 = extract<47:40>(v3444)
  t424 = extract<39:32>(v3444)
  t425 = extract<31:24>(v3444)
  t426 = extract<23:16>(v3444)
  t427 = extract<15:8>(v3444)
  t428 = extract<63:56>(v3463)
  t429 = extract<55:48>(v3463)
  t430 = extract<47:40>(v3463)
  t431 = extract<39:32>(v3463)
  t432 = extract<31:24>(v3463)
  t433 = extract<23:16>(v3463)
  t434 = extract<15:8>(v3463)
  t435 = extract<63:56>(v4292)
  t436 = extract<55:48>(v4292)
  t437 = extract<47:40>(v4292)
  t438 = extract<39:32>(v4292)
  t439 = extract<31:24>(v4292)
  t440 = extract<23:16>(v4292)
  t441 = extract<15:8>(v4292)
  t442 = extract<63:56>(v4576)
  t443 = extract<55:48>(v4576)
  t444 = extract<47:40>(v4576)
  t445 = extract<39:32>(v4576)
  t446 = extract<31:24>(v4576)
  t447 = extract<23:16>(v4576)
  t448 = extract<15:8>(v4576)
  t449 = extract<63:56>(v4970)
  t450 = extract<55:48>(v4970)
  t451 = extract<47:40>(v4970)
  t452 = extract<39:32>(v4970)
  t453 = extract<31:24>(v4970)
  t454 = extract<23:16>(v4970)
  t455 = extract<15:8>(v4970)
  t456 = extract<63:56>(v5209)
  t457 = extract<55:48>(v5209)
  t458 = extract<47:40>(v5209)
  t459 = extract<39:32>(v5209)
  t460 = extract<31:24>(v5209)
  t461 = extract<23:16>(v5209)
  t462 = extract<15:8>(v5209)
  t463 = extract<31:0>(v5314)
  t464 = (v5411 & 0x1)
  t465 = extract<63:56>(v5415)
  t466 = extract<55:48>(v5415)
  t467 = extract<47:40>(v5415)
  t468 = extract<39:32>(v5415)
  t469 = extract<31:24>(v5414)
  t470 = extract<23:16>(v5414)
  t471 = extract<15:8>(v5414)
  t472 = extract<63:56>(v5682)
  t473 = extract<55:48>(v5682)
  t474 = extract<47:40>(v5682)
  t475 = extract<39:32>(v5682)
  t476 = extract<31:24>(v5682)
  t477 = extract<23:16>(v5682)
  t478 = extract<15:8>(v5682)
  t479 = extract<63:56>(v5784)
  t480 = extract<55:48>(v5784)
  t481 = extract<47:40>(v5784)
  t482 = extract<39:32>(v5784)
  t483 = extract<31:24>(v5784)
  t484 = extract<23:16>(v5784)
  t485 = extract<15:8>(v5784)
  t486 = (((v5687 == 1) ? 0x1 : 0x0) & 0x1)
  t487 = zext<?>(v5806)
  t488 = (extract<31:0>(v5804) & v5807)
  t489 = extract<63:56>(v5811)
  t490 = extract<55:48>(v5811)
  t491 = extract<47:40>(v5811)
  t492 = extract<39:32>(v5811)
  t493 = extract<31:24>(v5810)
  t494 = extract<23:16>(v5810)
  t495 = extract<15:8>(v5810)
  t496 = extract<63:56>(v5899)
  t497 = extract<55:48>(v5899)
  t498 = extract<47:40>(v5899)
  t499 = extract<39:32>(v5899)
  t500 = extract<31:24>(v5899)
  t501 = extract<23:16>(v5899)
  t502 = extract<15:8>(v5899)
  t503 = extract<63:56>(v5930)
  t504 = extract<55:48>(v5930)
  t505 = extract<47:40>(v5930)
  t506 = extract<39:32>(v5930)
  t507 = extract<31:24>(v5930)
  t508 = extract<23:16>(v5930)
  t509 = extract<15:8>(v5930)
  t510 = extract<63:56>(v6280)
  t511 = extract<55:48>(v6280)
  t512 = extract<47:40>(v6280)
  t513 = extract<39:32>(v6280)
  t514 = extract<31:24>(v6280)
  t515 = extract<23:16>(v6280)
  t516 = extract<15:8>(v6280)
  t517 = extract<63:56>(v6498)
  t518 = extract<55:48>(v6498)
  t519 = extract<47:40>(v6498)
  t520 = extract<39:32>(v6498)
  t521 = extract<31:24>(v6498)
  t522 = extract<23:16>(v6498)
  t523 = extract<15:8>(v6498)
  t524 = extract<63:56>(v6646)
  t525 = extract<55:48>(v6646)
  t526 = extract<47:40>(v6646)
  t527 = extract<39:32>(v6646)
  t528 = extract<31:24>(v6646)
  t529 = extract<23:16>(v6646)
  t530 = extract<15:8>(v6646)
  t531 = extract<63:56>(v6962)
  t532 = extract<55:48>(v6962)
  t533 = extract<47:40>(v6962)
  t534 = extract<39:32>(v6962)
  t535 = extract<31:24>(v6962)
  t536 = extract<23:16>(v6962)
  t537 = extract<15:8>(v6962)
  t538 = extract<63:56>(v6618)
  t539 = extract<55:48>(v6618)
  t540 = extract<47:40>(v6618)
  t541 = extract<39:32>(v6618)
  t542 = extract<31:24>(v6618)
  t543 = extract<23:16>(v6618)
  t544 = extract<15:8>(v6618)
  t545 = extract<63:56>(v6727)
  t546 = extract<55:48>(v6727)
  t547 = extract<47:40>(v6727)
  t548 = extract<39:32>(v6727)
  t549 = extract<31:24>(v6727)
  t550 = extract<23:16>(v6727)
  t551 = extract<15:8>(v6727)
  t552 = extract<63:56>(v6922)
  t553 = extract<55:48>(v6922)
  t554 = extract<47:40>(v6922)
  t555 = extract<39:32>(v6922)
  t556 = extract<31:24>(v6922)
  t557 = extract<23:16>(v6922)
  t558 = extract<15:8>(v6922)
  t559 = (((v6958 == 0) ? 0x1 : 0x0) & 0x56)
  t560 = zext<?>(v7024)
  t561 = extract<63:56>(v7041)
  t562 = extract<55:48>(v7041)
  t563 = extract<47:40>(v7041)
  t564 = extract<39:32>(v7041)
  t565 = extract<31:24>(v7041)
  t566 = extract<23:16>(v7041)
  t567 = extract<15:8>(v7041)
  t568 = extract<63:56>(v7127)
  t569 = extract<55:48>(v7127)
  t570 = extract<47:40>(v7127)
  t571 = extract<39:32>(v7127)
  t572 = extract<31:24>(v7127)
  t573 = extract<23:16>(v7127)
  t574 = extract<15:8>(v7127)
  t575 = (extract<31:0>(v7146) | 0xcebc8357)
  t576 = (v7150 & 0x1)
  t577 = (0x1 | v5810)
  t578 = extract<63:56>(v7324)
  t579 = extract<55:48>(v7324)
  t580 = extract<47:40>(v7324)
  t581 = extract<39:32>(v7324)
  t582 = extract<31:24>(v7324)
  t583 = extract<23:16>(v7324)
  t584 = extract<15:8>(v7324)
  t585 = extract<63:56>(v7334)
  t586 = extract<55:48>(v7334)
  t587 = extract<47:40>(v7334)
  t588 = extract<39:32>(v7334)
  t589 = extract<31:24>(v7334)
  t590 = extract<23:16>(v7334)
  t591 = extract<15:8>(v7334)
  t592 = extract<63:56>(v7397)
  t593 = extract<55:48>(v7397)
  t594 = extract<47:40>(v7397)
  t595 = extract<39:32>(v7397)
  t596 = extract<31:24>(v7397)
  t597 = extract<23:16>(v7397)
  t598 = extract<15:8>(v7397)
  t599 = extract<63:56>(v7464)
  t600 = extract<55:48>(v7464)
  t601 = extract<47:40>(v7464)
  t602 = extract<39:32>(v7464)
  t603 = extract<31:24>(v7464)
  t604 = extract<23:16>(v7464)
  t605 = extract<15:8>(v7464)
  t606 = concat(v7354, v7355, v7356, v7357, v7358, v7359, v7360, v7361, v7343, v7344, v7345, v7346, v7347, v7348, v7349, v7350)
  t607 = extract<7:0>(v7723)
  t608 = (0x2 * extract<7:0>(v7723))
  t609 = (0x3 * extract<7:0>(v7723))
  t610 = (0x4 * extract<7:0>(v7723))
  t611 = (0x5 * extract<7:0>(v7723))
  t612 = (0x6 * extract<7:0>(v7723))
  t613 = (0x7 * extract<7:0>(v7723))
  t614 = (0x8 * extract<7:0>(v7723))
  t615 = (0x9 * extract<7:0>(v7723))
  t616 = (0xa * extract<7:0>(v7723))
  t617 = (0xb * extract<7:0>(v7723))
  t618 = (0xc * extract<7:0>(v7723))
  t619 = (0xd * extract<7:0>(v7723))
  t620 = (0xe * extract<7:0>(v7723))
  t621 = (0xf * extract<7:0>(v7723))
  t622 = (0x10 * extract<7:0>(v7723))
  t623 = (0x11 * extract<7:0>(v7723))
  t624 = (0x12 * extract<7:0>(v7723))
  t625 = (0x13 * extract<7:0>(v7723))
  t626 = (0x14 * extract<7:0>(v7723))
  t627 = (0x15 * extract<7:0>(v7723))
  t628 = (0x16 * extract<7:0>(v7723))
  t629 = (0x17 * extract<7:0>(v7723))
  t630 = (0x18 * extract<7:0>(v7723))
  t631 = (0x19 * extract<7:0>(v7723))
  t632 = (0x1a * extract<7:0>(v7723))
  t633 = (0x1b * extract<7:0>(v7723))
  t634 = (0x1c * extract<7:0>(v7723))
  t635 = (0x1d * extract<7:0>(v7723))
  t636 = (0x1e * extract<7:0>(v7723))
  t637 = (0x1f * extract<7:0>(v7723))
  t638 = (0x20 * extract<7:0>(v7723))
  t639 = (0x21 * extract<7:0>(v7723))
  t640 = (0x22 * extract<7:0>(v7723))
  t641 = (0x23 * extract<7:0>(v7723))
  t642 = (0x24 * extract<7:0>(v7723))
  t643 = (0x25 * extract<7:0>(v7723))
  t644 = (0x26 * extract<7:0>(v7723))
  t645 = (0x27 * extract<7:0>(v7723))
  t646 = (0x28 * extract<7:0>(v7723))
  t647 = (0x29 * extract<7:0>(v7723))
  t648 = (0x2a * extract<7:0>(v7723))
  t649 = (0x2b * extract<7:0>(v7723))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141a021e2: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14055c26c: mov rbp, rsp
    rbp = v2783;

    // 0x14055c276: mov rsi, qword ptr [r12 + 0x50]
    rsi = v2054;

    // 0x14055c27b: mov rdx, qword ptr [r12 + 0xa8]
    rdx = v2315;

    // 0x14055c283: mov r13, qword ptr [r12 + 0x1a0]
    r13 = v2744;

    // 0x14055c2cc: mov rax, rcx
    rax = v2869;

    // 0x14055c2cf: mov r11, rcx
    r11 = v2869;

    // 0x14055c2e9: imul r8, r14
    r8 = v2904;

    // 0x14055c2f0: mov r15, rdx
    r15 = v2807;

    // 0x14055c301: mov rdx, rsi
    rdx = v2805;

    // 0x14055c304: mov r9, rsi
    r9 = v2805;

    // 0x14055c307: xor r9, rax
    r9 = t1;

    // 0x14055c30a: imul r9, rax
    r9 = t2;

    // 0x14055c30e: mov rcx, r9
    rcx = v2950;

    // 0x14055c311: shr rcx, 0x3c
    rcx = t3;

    // 0x14055c315: mov rsi, r9
    rsi = v2950;

    // 0x14055c318: shr rsi, 0x20
    rsi = t4;

    // 0x14055c31c: shr rsi, cl
    rsi = t5;

    // 0x14055c322: xor rsi, r9
    rsi = t6;

    // 0x14055c325: imul rsi, rax
    rsi = t7;

    // 0x14055c333: mov r8, rdx
    r8 = v2939;

    // 0x14055c336: xor r8, rax
    r8 = t8;

    // 0x14055c339: imul r8, rax
    r8 = t9;

    // 0x14055c33d: mov rcx, r8
    rcx = v3009;

    // 0x14055c340: shr rcx, 0x3c
    rcx = t10;

    // 0x14055c344: mov r9, r8
    r9 = v3009;

    // 0x14055c347: shr r9, 0x20
    r9 = t11;

    // 0x14055c34b: shr r9, cl
    r9 = t12;

    // 0x14055c34e: xor r9, r8
    r9 = t13;

    // 0x14055c351: imul r9, rax
    r9 = t14;

    // 0x14055c355: xor r9, rsi
    r9 = t15;

    // 0x14055c362: xor rax, r9
    rax = t16;

    // 0x14055c36f: mov r9, rdx
    r9 = v2939;

    // 0x14055c376: xor r9, r8
    r9 = t17;

    // 0x14055c379: imul r9, r8
    r9 = t18;

    // 0x14055c37d: mov rcx, r9
    rcx = v3087;

    // 0x14055c380: shr rcx, 0x3c
    rcx = t19;

    // 0x14055c384: mov r10, r9
    r10 = v3087;

    // 0x14055c387: shr r10, 0x20
    r10 = t20;

    // 0x14055c38b: shr r10, cl
    r10 = t21;

    // 0x14055c38e: xor r10, r9
    r10 = t22;

    // 0x14055c391: imul r10, r8
    r10 = t23;

    // 0x14055c395: xor r10, rsi
    r10 = t24;

    // 0x14055c3a6: xor rcx, r10
    rcx = t25;

    // 0x14055c3ac: or rcx, rax
    rcx = t26;

    // 0x14055c3af: sete r8b
    r8 = t27;

    // 0x14055c3bd: mov r9, rdx
    r9 = v2939;

    // 0x14055c3c0: xor r9, rax
    r9 = t28;

    // 0x14055c3c3: imul r9, rax
    r9 = t29;

    // 0x14055c3c7: mov rcx, r9
    rcx = v3181;

    // 0x14055c3ca: shr rcx, 0x3c
    rcx = t30;

    // 0x14055c3ce: mov r10, r9
    r10 = v3181;

    // 0x14055c3d1: shr r10, 0x20
    r10 = t31;

    // 0x14055c3d5: shr r10, cl
    r10 = t32;

    // 0x14055c3d8: xor r10, r9
    r10 = t33;

    // 0x14055c3db: imul r10, rax
    r10 = t34;

    // 0x14055c3df: xor r10, rsi
    r10 = t35;

    // 0x14055c3ef: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x14055c3ff: mov rax, qword ptr [r12 + 0x88]
    rax = v2058;

    // 0x14055c40b: mov rax, qword ptr [r12 + 0xc0]
    rax = v2390;

    // 0x14055c41a: mov rsi, qword ptr [r12 + 0xf0]
    rsi = v2406;

    // 0x14055c422: mov rax, qword ptr [r12 + 0x100]
    rax = v2055;

    // 0x14055c431: mov rax, qword ptr [r12 + 0x150]
    rax = v2403;

    // 0x14055c45b: mov rax, qword ptr [r12 + 0x170]
    rax = v2049;

    // 0x14055c46a: mov rax, qword ptr [r12 + 0x198]
    rax = v2729;

    // 0x14055c479: mov r10, qword ptr [r12 + 8]
    r10 = v2048;

    // 0x14055c498: sete cl
    rcx = t36;

    // 0x14055c49b: and ecx, r8d
    rcx = t37;

    // 0x14055c4bc: imul rdx, rcx
    rdx = t38;

    // 0x14055c4ce: sub rax, rdx
    rax = t39;

    // 0x14055c4d8: add r10, rax
    r10 = t40;

    // 0x14055c4e2: mov r8, r11
    r8 = v2873;

    // 0x14055c4e8: mov rax, r14
    rax = v2867;

    // 0x14055c4eb: imul rax, r8
    rax = v3484;

    // 0x14055c545: mov rdi, r15
    rdi = v2924;

    // 0x14055c54b: mov rdx, r9
    rdx = v3251;

    // 0x14055c56e: imul r10, r14
    r10 = v3638;

    // 0x14055c595: mov rax, r8
    rax = v3484;

    // 0x14055c5b5: mov r9, rsi
    r9 = v3279;

    // 0x14055c5dc: imul r15, r14
    r15 = v3724;

    // 0x14055c5e3: mov rax, rdi
    rax = v3695;

    // 0x14055c5e9: imul rax, rcx
    rax = v3767;

    // 0x14055c615: mov rax, r8
    rax = v3484;

    // 0x14055c628: imul r15, r14
    r15 = v3848;

    // 0x14055c62c: mov rax, rdx
    rax = v3609;

    // 0x14055c64b: mov r15, qword ptr [rbp - 0x68]
    r15 = v3294;

    // 0x14055c64f: sub r15, rax
    r15 = t41;

    // 0x14055c652: mov r12, r14
    r12 = v2867;

    // 0x14055c655: imul r12, r15
    r12 = v3908;

    // 0x14055c659: sub r8, r12
    r8 = t42;

    // 0x14055c65c: add r12, rax
    r12 = t43;

    // 0x14055c65f: imul r8, rcx
    r8 = v3922;

    // 0x14055c6c0: mov rax, rbx
    rax = v3994;

    // 0x14055c6c3: imul rax, r14
    rax = v2867;

    // 0x14055c6c7: imul rsi, r14
    rsi = v3973;

    // 0x14055c6fa: add rax, r15
    rax = t44;

    // 0x14055c6fd: sub rax, r11
    rax = t45;

    // 0x14055c70a: add rcx, rax
    rcx = t46;

    // 0x14055c70d: imul rcx, r14
    rcx = v4100;

    // 0x14055c711: sub rdi, rcx
    rdi = t47;

    // 0x14055c714: add rcx, r9
    rcx = t48;

    // 0x14055c73b: mov rsi, qword ptr [rbp - 0x70]
    rsi = v3681;

    // 0x14055c73f: imul rdi, rsi
    rdi = v4112;

    // 0x14055c768: mov rbx, qword ptr [rbp - 0x18]
    rbx = v2807;

    // 0x14055c76c: mov rcx, rbx
    rcx = v4221;

    // 0x14055c789: imul rax, r11
    rax = v4245;

    // 0x14055c7a5: mov r10, qword ptr [rbp - 0x98]
    r10 = v2837;

    // 0x14055c7ac: mov rcx, r10
    rcx = v4279;

    // 0x14055c7af: or rcx, rsi
    rcx = v4182;

    // 0x14055c7b2: mov r12, qword ptr [rbp - 0x68]
    r12 = v3294;

    // 0x14055c7b6: sub rdx, r12
    rdx = t49;

    // 0x14055c7ca: add rdx, rax
    rdx = t50;

    // 0x14055c7cd: imul rdx, rcx
    rdx = v4321;

    // 0x14055c7d1: sub rax, r12
    rax = t51;

    // 0x14055c7d4: sub rax, rdx
    rax = t52;

    // 0x14055c7d7: add rdi, r12
    rdi = t53;

    // 0x14055c7da: add rdi, rdx
    rdi = t54;

    // 0x14055c7dd: add rax, r8
    rax = v4341;

    // 0x14055c7e0: imul rax, r11
    rax = v4365;

    // 0x14055c7e4: add rdi, rax
    rdi = t55;

    // 0x14055c7ef: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v3279;

    // 0x14055c840: imul rsi, r14
    rsi = v4469;

    // 0x14055c847: mov r9, rsi
    r9 = v4481;

    // 0x14055c867: mov rax, qword ptr [rbp - 0x38]
    rax = v2875;

    // 0x14055c86b: mov r8, rax
    r8 = v4517;

    // 0x14055c871: mov rdx, rbx
    rdx = v4221;

    // 0x14055c87a: mov rbx, rax
    rbx = v4539;

    // 0x14055c890: mov rax, qword ptr [rbp - 0x10]
    rax = v4292;

    // 0x14055c894: imul rax, rcx
    rax = v4574;

    // 0x14055c8c7: imul rax, r14
    rax = v4623;

    // 0x14055c8de: mov rdx, qword ptr [rbp - 0x70]
    rdx = v3681;

    // 0x14055c8e2: imul rcx, rdx
    rcx = v4645;

    // 0x14055c91e: mov rax, qword ptr [rbp - 0xb8]
    rax = v3266;

    // 0x14055c935: imul rcx, r14
    rcx = v4725;

    // 0x14055c94d: imul rax, rdx
    rax = v4778;

    // 0x14055c951: mov rbx, rdx
    rbx = v4661;

    // 0x14055c96e: imul rcx, r11
    rcx = v4802;

    // 0x14055c97c: mov rax, qword ptr [rbp - 0xa0]
    rax = v3609;

    // 0x14055c983: sub rax, r12
    rax = t56;

    // 0x14055c986: or r10, r11
    r10 = v4210;

    // 0x14055c989: imul r10, rax
    r10 = v4854;

    // 0x14055c98d: mov r15, r10
    r15 = v4869;

    // 0x14055c99a: mov rdx, qword ptr [rbp - 0x28]
    rdx = v2939;

    // 0x14055c99e: xor rdx, rsi
    rdx = t57;

    // 0x14055c9a1: imul rdx, rsi
    rdx = t58;

    // 0x14055c9a5: mov rcx, rdx
    rcx = v4886;

    // 0x14055c9a8: shr rcx, 0x3c
    rcx = t59;

    // 0x14055c9ac: mov rax, rdx
    rax = v4886;

    // 0x14055c9af: shr rax, 0x20
    rax = t60;

    // 0x14055c9b3: shr rax, cl
    rax = t61;

    // 0x14055c9b6: xor rax, rdx
    rax = t62;

    // 0x14055c9b9: mov r8, rax
    r8 = v4915;

    // 0x14055c9c6: mov r11, qword ptr [rbp - 0x30]
    r11 = v3253;

    // 0x14055c9ca: mov rdi, r11
    rdi = v4926;

    // 0x14055c9cd: xor rdi, rax
    rdi = t63;

    // 0x14055c9d0: imul rdi, rax
    rdi = t64;

    // 0x14055c9d4: mov rcx, rdi
    rcx = v4937;

    // 0x14055c9d7: shr rcx, 0x3c
    rcx = t65;

    // 0x14055c9db: mov rdx, rdi
    rdx = v4937;

    // 0x14055c9de: shr rdx, 0x20
    rdx = t66;

    // 0x14055c9e2: shr rdx, cl
    rdx = t67;

    // 0x14055c9e5: imul r8, rsi
    r8 = t68;

    // 0x14055c9e9: xor r8, qword ptr [rbp - 0x20]
    r8 = t69;

    // 0x14055c9ed: mov r10, r8
    r10 = v4970;

    // 0x14055c9f7: xor rdx, rdi
    rdx = t70;

    // 0x14055c9fa: imul rdx, rax
    rdx = t71;

    // 0x14055ca08: mov rdi, r11
    rdi = v4926;

    // 0x14055ca0b: xor rdi, rsi
    rdi = t72;

    // 0x14055ca0e: imul rdi, rsi
    rdi = t73;

    // 0x14055ca12: mov rcx, rdi
    rcx = v5012;

    // 0x14055ca15: shr rcx, 0x3c
    rcx = t74;

    // 0x14055ca19: mov rax, rdi
    rax = v5012;

    // 0x14055ca1c: shr rax, 0x20
    rax = t75;

    // 0x14055ca20: shr rax, cl
    rax = t76;

    // 0x14055ca23: xor rax, rdi
    rax = t77;

    // 0x14055ca26: imul rax, rsi
    rax = t78;

    // 0x14055ca2a: xor rdx, rax
    rdx = t79;

    // 0x14055ca37: mov rdi, r11
    rdi = v4926;

    // 0x14055ca3a: xor rdi, rsi
    rdi = t80;

    // 0x14055ca3d: imul rdi, rsi
    rdi = t81;

    // 0x14055ca41: mov rcx, rdi
    rcx = v5070;

    // 0x14055ca44: shr rcx, 0x3c
    rcx = t82;

    // 0x14055ca48: mov r8, rdi
    r8 = v5070;

    // 0x14055ca4b: shr r8, 0x20
    r8 = t83;

    // 0x14055ca4f: shr r8, cl
    r8 = t84;

    // 0x14055ca5c: xor rcx, rdx
    rcx = t85;

    // 0x14055ca5f: xor r8, rdi
    r8 = t86;

    // 0x14055ca62: imul r8, rsi
    r8 = t87;

    // 0x14055ca66: xor r8, rax
    r8 = t88;

    // 0x14055ca73: xor rsi, r8
    rsi = t89;

    // 0x14055ca76: or rsi, rcx
    rsi = t90;

    // 0x14055ca83: mov rdi, r11
    rdi = v4926;

    // 0x14055ca86: xor rdi, rdx
    rdi = t91;

    // 0x14055ca89: imul rdi, rdx
    rdi = t92;

    // 0x14055ca8d: mov rcx, rdi
    rcx = v5153;

    // 0x14055ca90: shr rcx, 0x3c
    rcx = t93;

    // 0x14055ca94: mov r8, rdi
    r8 = v5153;

    // 0x14055ca97: shr r8, 0x20
    r8 = t94;

    // 0x14055ca9b: shr r8, cl
    r8 = t95;

    // 0x14055ca9e: xor r8, rdi
    r8 = t96;

    // 0x14055caa1: imul r8, rdx
    r8 = t97;

    // 0x14055caa5: xor r8, rax
    r8 = t98;

    // 0x14055cab2: xor rcx, r8
    rcx = t99;

    // 0x14055cab5: add r15, r12
    r15 = t100;

    // 0x14055cac6: add rdi, r10
    rdi = t101;

    // 0x14055cac9: imul rdi, qword ptr [rbp - 0x78]
    rdi = t102;

    // 0x14055caed: sub rdx, rdi
    rdx = t103;

    // 0x14055caf0: imul rdx, r8
    rdx = v5286;

    // 0x14055caf7: or rcx, rsi
    rcx = t104;

    // 0x14055cafa: sete r8b
    r8 = t105;

    // 0x14055cafe: mov r15, r8
    r15 = v5312;

    // 0x14055cb12: mov r8, r11
    r8 = v4926;

    // 0x14055cb15: xor r8, rsi
    r8 = t106;

    // 0x14055cb18: imul r8, rsi
    r8 = t107;

    // 0x14055cb1c: mov rcx, r8
    rcx = v5338;

    // 0x14055cb1f: mov r10, r8
    r10 = v5338;

    // 0x14055cb22: shr rcx, 0x3c
    rcx = t108;

    // 0x14055cb26: shr r8, 0x20
    r8 = t109;

    // 0x14055cb2a: shr r8, cl
    r8 = t110;

    // 0x14055cb2d: xor r8, r10
    r8 = t111;

    // 0x14055cb30: imul r8, rsi
    r8 = t112;

    // 0x14055cb34: xor r8, rax
    r8 = t113;

    // 0x14055cb37: add rdx, rdi
    rdx = t114;

    // 0x14055cb3a: sub r8, rdx
    r8 = t115;

    // 0x14055cb47: add r10, r8
    r10 = t116;

    // 0x14055cb4a: mov eax, r15d
    rax = t117;

    // 0x14055cb4d: and eax, r14d
    rax = t118;

    // 0x14055cb50: mov rsi, rax
    rsi = v5415;

    // 0x14055cb61: mov r8, r12
    r8 = v4290;

    // 0x14055cb64: xor r8, rax
    r8 = t119;

    // 0x14055cb67: imul r8, rax
    r8 = t120;

    // 0x14055cb6b: mov rcx, r8
    rcx = v5446;

    // 0x14055cb6e: shr rcx, 0x3c
    rcx = t121;

    // 0x14055cb72: mov rdi, r8
    rdi = v5446;

    // 0x14055cb75: shr rdi, 0x20
    rdi = t122;

    // 0x14055cb79: shr rdi, cl
    rdi = t123;

    // 0x14055cb7c: imul r10, rsi
    r10 = t124;

    // 0x14055cb80: add r10, rdx
    r10 = t125;

    // 0x14055cb83: xor rdi, r8
    rdi = t126;

    // 0x14055cb86: imul rdi, rax
    rdi = t127;

    // 0x14055cb94: mov r8, r12
    r8 = v4290;

    // 0x14055cb97: xor r8, rdx
    r8 = t128;

    // 0x14055cb9a: imul r8, rdx
    r8 = t129;

    // 0x14055cb9e: mov rcx, r8
    rcx = v5509;

    // 0x14055cba1: shr rcx, 0x3c
    rcx = t130;

    // 0x14055cba5: mov rax, r8
    rax = v5509;

    // 0x14055cba8: shr rax, 0x20
    rax = t131;

    // 0x14055cbac: shr rax, cl
    rax = t132;

    // 0x14055cbaf: xor rax, r8
    rax = t133;

    // 0x14055cbb2: imul rax, rdx
    rax = t134;

    // 0x14055cbb6: xor rdi, rax
    rdi = t135;

    // 0x14055cbc3: mov r8, r12
    r8 = v4290;

    // 0x14055cbc6: xor r8, rdx
    r8 = t136;

    // 0x14055cbc9: imul r8, rdx
    r8 = t137;

    // 0x14055cbcd: mov rcx, r8
    rcx = v5567;

    // 0x14055cbd0: shr rcx, 0x3c
    rcx = t138;

    // 0x14055cbd4: mov r11, r8
    r11 = v5567;

    // 0x14055cbd7: shr r11, 0x20
    r11 = t139;

    // 0x14055cbdb: shr r11, cl
    r11 = t140;

    // 0x14055cbe8: xor rcx, rdi
    rcx = t141;

    // 0x14055cbeb: xor r11, r8
    r11 = t142;

    // 0x14055cbee: imul r11, rdx
    r11 = t143;

    // 0x14055cbf2: xor r11, rax
    r11 = t144;

    // 0x14055cbff: xor rdi, r11
    rdi = t145;

    // 0x14055cc05: mov rsi, rbx
    rsi = v4790;

    // 0x14055cc0b: mov rbx, r10
    rbx = v5479;

    // 0x14055cc0e: neg rbx
    rbx = t146;

    // 0x14055cc1b: sub r8, r10
    r8 = t147;

    // 0x14055cc25: imul r8, rdx
    r8 = v5655;

    // 0x14055cc29: mov r9, r8
    r9 = v5676;

    // 0x14055cc2c: or rdi, rcx
    rdi = t148;

    // 0x14055cc36: sete dl
    rdx = t149;

    // 0x14055cc43: mov r11, r12
    r11 = v4290;

    // 0x14055cc46: xor r11, rdi
    r11 = t150;

    // 0x14055cc49: imul r11, rdi
    r11 = t151;

    // 0x14055cc4d: mov rcx, r11
    rcx = v5713;

    // 0x14055cc50: shr rcx, 0x3c
    rcx = t152;

    // 0x14055cc54: mov r15, r11
    r15 = v5713;

    // 0x14055cc57: shr r15, 0x20
    r15 = t153;

    // 0x14055cc5b: shr r15, cl
    r15 = t154;

    // 0x14055cc5e: mov rcx, qword ptr [rbp - 0x10]
    rcx = v4576;

    // 0x14055cc62: mov r8, qword ptr [rbp - 0x18]
    r8 = v4602;

    // 0x14055cc6a: xor r15, r11
    r15 = t155;

    // 0x14055cc6d: imul r15, rdi
    r15 = t156;

    // 0x14055cc71: and dl, sil
    rdx = t157;

    // 0x14055cc74: xor r15, rax
    r15 = t158;

    // 0x14055cc81: xor rcx, r15
    rcx = t159;

    // 0x14055cc90: sete sil
    rsi = t160;

    // 0x14055cc94: movzx ecx, dl
    rcx = t161;

    // 0x14055cc97: and esi, ecx
    rsi = t162;

    // 0x14055cc99: mov r8, rsi
    r8 = v5811;

    // 0x14055ccaa: xor r12, rdx
    r12 = t163;

    // 0x14055ccad: imul r12, rdx
    r12 = t164;

    // 0x14055ccb1: mov rcx, r12
    rcx = v5840;

    // 0x14055ccb4: shr rcx, 0x3c
    rcx = t165;

    // 0x14055ccb8: mov r11, r12
    r11 = v5840;

    // 0x14055ccbb: shr r11, 0x20
    r11 = t166;

    // 0x14055ccbf: shr r11, cl
    r11 = t167;

    // 0x14055ccc2: xor r11, r12
    r11 = t168;

    // 0x14055ccc5: imul r11, rdx
    r11 = t169;

    // 0x14055ccc9: xor r11, rax
    r11 = t170;

    // 0x14055ccd6: add rsi, r11
    rsi = t171;

    // 0x14055ccd9: mov rax, rbx
    rax = v5645;

    // 0x14055ccdc: sub rax, r9
    rax = t172;

    // 0x14055cce6: add rsi, rax
    rsi = t173;

    // 0x14055cce9: imul rsi, r8
    rsi = t174;

    // 0x14055cced: add r9, rsi
    r9 = t175;

    // 0x14055ccf4: sub rbx, r9
    rbx = t176;

    // 0x14055cd01: add r14, rbx
    r14 = t177;

    // 0x14055cd0e: mov r9, qword ptr [rbp - 0x90]
    r9 = v4257;

    // 0x14055cd15: mov r15, r9
    r15 = v5969;

    // 0x14055cd18: xor r15, rbx
    r15 = v5967;

    // 0x14055cd1f: mov rcx, r15
    rcx = v5980;

    // 0x14055cd26: mov r13, r15
    r13 = v5980;

    // 0x14055cd3a: mov rax, r9
    rax = v5969;

    // 0x14055cd3d: xor rax, r12
    rax = v6009;

    // 0x14055cd44: mov rcx, rax
    rcx = v6020;

    // 0x14055cd4b: mov rdx, rax
    rdx = v6020;

    // 0x14055cd63: mov rax, qword ptr [rbp - 0x60]
    rax = v2809;

    // 0x14055cd6f: mov rdi, qword ptr [rbp - 0x88]
    rdi = v4210;

    // 0x14055cd80: imul r14, rax
    r14 = v5959;

    // 0x14055cda9: mov r15, r9
    r15 = v5969;

    // 0x14055cdac: xor r15, rax
    r15 = v6145;

    // 0x14055cdb3: mov rcx, r15
    rcx = v6156;

    // 0x14055cdba: mov r13, r15
    r13 = v6156;

    // 0x14055cdce: mov r12, qword ptr [rbp - 0x50]
    r12 = v4667;

    // 0x14055cdd2: mov rbx, qword ptr [rbp - 0x48]
    rbx = v4757;

    // 0x14055ce01: mov r12, r9
    r12 = v5969;

    // 0x14055ce04: mov r15, r9
    r15 = v5969;

    // 0x14055ce07: xor r15, r8
    r15 = v6236;

    // 0x14055ce0e: mov rcx, r15
    rcx = v6249;

    // 0x14055ce15: mov r13, r15
    r13 = v6249;

    // 0x14055ce29: mov rbx, qword ptr [rbp - 0x40]
    rbx = v5209;

    // 0x14055ce2d: mov r9, qword ptr [rbp - 0xe0]
    r9 = v4833;

    // 0x14055ce6c: mov rax, r12
    rax = v6238;

    // 0x14055ce6f: xor rax, rdi
    rax = v6357;

    // 0x14055ce76: mov rcx, rax
    rcx = v6368;

    // 0x14055ce7d: mov r13, rax
    r13 = v6368;

    // 0x14055ce91: add r13, qword ptr [rbp - 0xd8]
    r13 = t178;

    // 0x14055ce98: sub r13, rsi
    r13 = t179;

    // 0x14055ce9b: sub r13, r14
    r13 = t180;

    // 0x14055cea8: add rax, r13
    rax = t181;

    // 0x14055ceab: add r10, qword ptr [rbp - 0xd0]
    r10 = t182;

    // 0x14055ceb2: add r10, qword ptr [rbp - 0x10]
    r10 = t183;

    // 0x14055ceb6: add r10, r14
    r10 = t184;

    // 0x14055cec3: add rcx, r10
    rcx = t185;

    // 0x14055ced0: mov rdi, rdx
    rdi = v6485;

    // 0x14055ced3: add rcx, rax
    rcx = v6475;

    // 0x14055ceda: mov r12, qword ptr [rbp - 0x20]
    r12 = v5663;

    // 0x14055cede: mov r9, r12
    r9 = v6517;

    // 0x14055cee1: mov r14, qword ptr [rbp - 0x38]
    r14 = v5266;

    // 0x14055cee8: mov r8, qword ptr [rbp - 0x30]
    r8 = v5415;

    // 0x14055ceec: or r9, r8
    r9 = t186;

    // 0x14055ceef: mov rdx, qword ptr [rbp - 0x18]
    rdx = v5811;

    // 0x14055cef3: or r9, rdx
    r9 = t187;

    // 0x14055cef6: mov rax, qword ptr [rbp - 0x118]
    rax = v3463;

    // 0x14055cefd: imul rax, r9
    rax = t188;

    // 0x14055cf01: mov rcx, qword ptr [rbp - 0x120]
    rcx = v3444;

    // 0x14055cf08: add rcx, qword ptr [rbp - 0xb0]
    rcx = t189;

    // 0x14055cf0f: sub rcx, rax
    rcx = t190;

    // 0x14055cf12: add rax, qword ptr [rbp - 0x58]
    rax = t191;

    // 0x14055cf20: add rsi, rax
    rsi = t192;

    // 0x14055cf23: mov rax, rdi
    rax = v6496;

    // 0x14055cf26: mov rbx, rdi
    rbx = v6496;

    // 0x14055cf29: mov r10, qword ptr [rbp - 0x28]
    r10 = v6095;

    // 0x14055cf2d: or rax, r10
    rax = v6594;

    // 0x14055cf34: imul rcx, rax
    rcx = v6564;

    // 0x14055cf38: add rsi, rcx
    rsi = t193;

    // 0x14055cf46: or rax, qword ptr [rbp - 0x98]
    rax = v2837;

    // 0x14055cf4d: mov rcx, r12
    rcx = v6517;

    // 0x14055cf50: or rcx, rdx
    rcx = t194;

    // 0x14055cf53: or rax, r10
    rax = v6594;

    // 0x14055cf56: mov r12, r10
    r12 = v6594;

    // 0x14055cf59: or rax, r8
    rax = t195;

    // 0x14055cf5c: mov rdi, r8
    rdi = v6530;

    // 0x14055cf5f: or rax, rcx
    rax = t196;

    // 0x14055cf62: mov r10, rcx
    r10 = v6646;

    // 0x14055cf69: or rax, rbx
    rax = v6671;

    // 0x14055cf6c: mov r13, rbx
    r13 = v6592;

    // 0x14055cf7d: imul rcx, rax
    rcx = t197;

    // 0x14055cf8b: add r8, rcx
    r8 = t198;

    // 0x14055cf8e: imul r8, qword ptr [rbp - 0xa0]
    r8 = t199;

    // 0x14055cfb5: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v3266;

    // 0x14055cfc3: imul r11, qword ptr [rbp - 0x78]
    r11 = t200;

    // 0x14055cfcc: sub rbx, r11
    rbx = t201;

    // 0x14055cfd9: add rcx, rbx
    rcx = t202;

    // 0x14055cfdc: imul rcx, r14
    rcx = v6777;

    // 0x14055cfee: add r14, rbx
    r14 = t203;

    // 0x14055cff1: sub r14, rcx
    r14 = t204;

    // 0x14055cffe: add rax, r14
    rax = t205;

    // 0x14055d001: add rbx, qword ptr [rbp - 0xa8]
    rbx = v6767;

    // 0x14055d008: imul rax, rdi
    rax = t206;

    // 0x14055d00c: sub rbx, rcx
    rbx = t207;

    // 0x14055d00f: sub rbx, rax
    rbx = t208;

    // 0x14055d01c: add r14, rbx
    r14 = t209;

    // 0x14055d01f: or r10, r12
    r10 = t210;

    // 0x14055d022: or r10, r13
    r10 = v6862;

    // 0x14055d025: imul r14, r10
    r14 = t211;

    // 0x14055d037: mov r12, rdx
    r12 = v6745;

    // 0x14055d03a: add r11, rbx
    r11 = t212;

    // 0x14055d03d: add r11, rcx
    r11 = t213;

    // 0x14055d040: add r11, rax
    r11 = t214;

    // 0x14055d04d: add rax, r11
    rax = t215;

    // 0x14055d050: add rax, r14
    rax = t216;

    // 0x14055d053: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v3281;

    // 0x14055d05a: mov rbx, qword ptr [rbp - 0x148]
    rbx = v3346;

    // 0x14055d061: sub rcx, rbx
    rcx = t217;

    // 0x14055d064: mov r14b, byte ptr [rbp - 2]
    r14 = t218;

    // 0x14055d06b: mov r11, qword ptr [rbp - 0xe8]
    r11 = v5784;

    // 0x14055d072: or r11, qword ptr [rbp - 0xf0]
    r11 = t219;

    // 0x14055d079: mov r11, qword ptr [rbp - 0x138]
    r11 = v2673;

    // 0x14055d080: mov r13, qword ptr [rbp - 0x10]
    r13 = v6498;

    // 0x14055d096: setne al
    rax = t220;

    // 0x14055d099: or al, r14b
    rax = t220;

    // 0x14055d09c: and al, r15b
    rax = t221;

    // 0x14055d09f: movzx eax, al
    rax = t222;

    // 0x14055d0a2: mov r15, qword ptr [rbp - 0x58]
    r15 = v6596;

    // 0x14055d0a6: or rax, r15
    rax = t223;

    // 0x14055d0a9: imul rax, rcx
    rax = t224;

    // 0x14055d0ad: add rax, rbx
    rax = t225;

    // 0x14055d0c5: mov rbx, qword ptr [rbp - 0x68]
    rbx = v3294;

    // 0x14055d0c9: imul rcx, rbx
    rcx = t226;

    // 0x14055d0cd: mov r8, qword ptr [rbp - 0x78]
    r8 = v3390;

    // 0x14055d0d1: or r9, r8
    r9 = t227;

    // 0x14055d0d4: imul r9, rbx
    r9 = t228;

    // 0x14055d0e6: imul rdi, r9
    rdi = t229;

    // 0x14055d0ea: add rdi, rcx
    rdi = t230;

    // 0x14055d0ed: imul rbx, rsi
    rbx = t231;

    // 0x14055d0f1: add rbx, qword ptr [rbp - 0x90]
    rbx = v7099;

    // 0x14055d0f8: imul r9, rax
    r9 = t232;

    // 0x14055d0fc: add r9, rbx
    r9 = t233;

    // 0x14055d0ff: imul r9, r15
    r9 = v7115;

    // 0x14055d103: add r9, rdi
    r9 = t234;

    // 0x14055d10d: mov rax, qword ptr [rbp - 0xf8]
    rax = v5312;

    // 0x14055d114: mov r14, qword ptr [rbp - 0x60]
    r14 = v2809;

    // 0x14055d118: or eax, r14d
    rax = t235;

    // 0x14055d11b: and eax, dword ptr [rbp - 0x100]
    rax = t236;

    // 0x14055d121: mov r9, qword ptr [rbp - 0x130]
    r9 = v3994;

    // 0x14055d128: imul r9, rax
    r9 = v7159;

    // 0x14055d12c: mov r10, qword ptr [rbp - 0x128]
    r10 = v3973;

    // 0x14055d133: imul r10, rax
    r10 = t237;

    // 0x14055d13d: mov rcx, qword ptr [rbp - 0x70]
    rcx = v3681;

    // 0x14055d141: mov rax, qword ptr [rbp - 0x88]
    rax = v4210;

    // 0x14055d15a: or eax, dword ptr [rbp - 0x18]
    rax = t238;

    // 0x14055d15d: or eax, esi
    rax = t238;

    // 0x14055d15f: mov rcx, qword ptr [rbp - 0x150]
    rcx = v3320;

    // 0x14055d16d: mov rsi, qword ptr [rbp - 0x158]
    rsi = v3307;

    // 0x14055d181: sub rcx, r10
    rcx = t239;

    // 0x14055d184: mov rdi, rcx
    rdi = v7262;

    // 0x14055d187: sbb rsi, r9
    rsi = t240;

    // 0x14055d194: add rcx, rdi
    rcx = t241;

    // 0x14055d197: adc rsi, rbx
    rsi = t242;

    // 0x14055d19a: imul rsi, rax
    rsi = t243;

    // 0x14055d19e: imul rcx, rax
    rcx = t244;

    // 0x14055d1a2: mov rax, r10
    rax = v7174;

    // 0x14055d1a5: add rax, qword ptr [rbp - 0xc0]
    rax = t245;

    // 0x14055d1ac: adc r9, qword ptr [rbp - 0xc8]
    r9 = t246;

    // 0x14055d1b3: add rax, rcx
    rax = t247;

    // 0x14055d1b6: mov rcx, r9
    rcx = v7316;

    // 0x14055d1b9: adc rcx, rsi
    rcx = t248;

    // 0x14055d1d7: mov rsi, qword ptr [rbp - 0x160]
    rsi = v3333;

    // 0x14055d1de: sub rax, rsi
    rax = t249;

    // 0x14055d1eb: add rcx, rax
    rcx = t250;

    // 0x14055d1ee: imul rcx, r15
    rcx = v7385;

    // 0x14055d1f2: add rcx, rsi
    rcx = t251;

    // 0x14055d206: add rax, qword ptr [rbp - 0x110]
    rax = t252;

    // 0x14055d20d: imul rax, r8
    rax = t253;

    // 0x14055d21b: sub rcx, rax
    rcx = t254;

    // 0x14055d21e: add rax, qword ptr [rbp - 0xd0]
    rax = t255;

    // 0x14055d22f: add rdx, rax
    rdx = t256;

    // 0x14055d232: mov rdi, qword ptr [rbp - 0x38]
    rdi = v5266;

    // 0x14055d236: imul rcx, rdi
    rcx = v7432;

    // 0x14055d23a: add rdx, rcx
    rdx = t257;

    // 0x14055d24e: imul rdx, r8
    rdx = t258;

    // 0x14055d25c: imul rsi, r8
    rsi = t259;

    // 0x14055d26a: add rax, rsi
    rax = t260;

    // 0x14055d26d: imul rax, rdi
    rax = v7497;

    // 0x14055d271: sub rsi, rax
    rsi = t261;

    // 0x14055d27e: add rcx, rsi
    rcx = t262;

    // 0x14055d281: imul rcx, qword ptr [rbp - 0x30]
    rcx = t263;

    // 0x14055d286: sub rsi, rcx
    rsi = t264;

    // 0x14055d293: add rdi, rsi
    rdi = t265;

    // 0x14055d296: imul rdi, qword ptr [rbp - 0x20]
    rdi = t266;

    // 0x14055d29b: sub rsi, rdi
    rsi = t267;

    // 0x14055d2a8: add r8, rsi
    r8 = t268;

    // 0x14055d2ab: imul r8, qword ptr [rbp - 0x28]
    r8 = v7563;

    // 0x14055d2b0: sub rsi, r8
    rsi = t269;

    // 0x14055d2bd: add r9, rsi
    r9 = t270;

    // 0x14055d2c5: add rdx, r12
    rdx = t271;

    // 0x14055d2c8: add rdx, rax
    rdx = t272;

    // 0x14055d2cb: add rdx, rcx
    rdx = t273;

    // 0x14055d2ce: add rdx, rdi
    rdx = t274;

    // 0x14055d2d1: add rdx, r8
    rdx = t275;

    // 0x14055d2d4: add rdx, r9
    rdx = v7629;

    // 0x14055d2e1: add rax, rdx
    rax = t276;

    // 0x14055d2e4: add rax, qword ptr [rbp - 0x10]
    rax = t277;

    // 0x14055d2e8: mov r12, r11
    r12 = v6960;

    // 0x14055d2f2: pop rbp
    rbp = v2057;

    // 0x1403c6584: mov rsp, r12
    rsp = v7663;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6618;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v2050;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v6727;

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
    r9 = v2051;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v6922;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v7041;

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
    rbx = v7127;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = t278;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7397;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1403c6594: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t279;
    *(uint8_t*)0x7fff001fee4e = t280;
    *(uint8_t*)0x7fff001fee4d = t281;
    *(uint8_t*)0x7fff001fee4c = t282;
    *(uint8_t*)0x7fff001fee4b = t283;
    *(uint8_t*)0x7fff001fee4a = t284;
    *(uint8_t*)0x7fff001fee49 = t285;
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
    *(uint8_t*)0x7fff001fee77 = t286;
    *(uint8_t*)0x7fff001fee76 = t287;
    *(uint8_t*)0x7fff001fee75 = t288;
    *(uint8_t*)0x7fff001fee74 = t289;
    *(uint8_t*)0x7fff001fee73 = t290;
    *(uint8_t*)0x7fff001fee72 = t291;
    *(uint8_t*)0x7fff001fee71 = t292;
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
    *(uint8_t*)0x7fff001fee97 = t293;
    *(uint8_t*)0x7fff001fee96 = t294;
    *(uint8_t*)0x7fff001fee95 = t295;
    *(uint8_t*)0x7fff001fee94 = t296;
    *(uint8_t*)0x7fff001fee93 = t297;
    *(uint8_t*)0x7fff001fee92 = t298;
    *(uint8_t*)0x7fff001fee91 = t299;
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
    *(uint8_t*)0x7fff001feecf = t300;
    *(uint8_t*)0x7fff001feece = t301;
    *(uint8_t*)0x7fff001feecd = t302;
    *(uint8_t*)0x7fff001feecc = t303;
    *(uint8_t*)0x7fff001feecb = t304;
    *(uint8_t*)0x7fff001feeca = t305;
    *(uint8_t*)0x7fff001feec9 = t306;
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
    *(uint8_t*)0x7fff001fee27 = t307;
    *(uint8_t*)0x7fff001fee26 = t308;
    *(uint8_t*)0x7fff001fee25 = t309;
    *(uint8_t*)0x7fff001fee24 = t310;
    *(uint8_t*)0x7fff001fee23 = t311;
    *(uint8_t*)0x7fff001fee22 = t312;
    *(uint8_t*)0x7fff001fee21 = t313;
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
    *(uint8_t*)0x7fff001fef2f = t314;
    *(uint8_t*)0x7fff001fef2e = t315;
    *(uint8_t*)0x7fff001fef2d = t316;
    *(uint8_t*)0x7fff001fef2c = t317;
    *(uint8_t*)0x7fff001fef2b = t318;
    *(uint8_t*)0x7fff001fef2a = t319;
    *(uint8_t*)0x7fff001fef29 = t320;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t321;
    *(uint8_t*)0x7fff001fef3e = t322;
    *(uint8_t*)0x7fff001fef3d = t323;
    *(uint8_t*)0x7fff001fef3c = t324;
    *(uint8_t*)0x7fff001fef3b = t325;
    *(uint8_t*)0x7fff001fef3a = t326;
    *(uint8_t*)0x7fff001fef39 = t327;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t328;
    *(uint8_t*)0x7fff001fef46 = t329;
    *(uint8_t*)0x7fff001fef45 = t330;
    *(uint8_t*)0x7fff001fef44 = t331;
    *(uint8_t*)0x7fff001fef43 = t332;
    *(uint8_t*)0x7fff001fef42 = t333;
    *(uint8_t*)0x7fff001fef41 = t334;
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
    *(uint8_t*)0x7fff001fef67 = t335;
    *(uint8_t*)0x7fff001fef66 = t336;
    *(uint8_t*)0x7fff001fef65 = t337;
    *(uint8_t*)0x7fff001fef64 = t338;
    *(uint8_t*)0x7fff001fef63 = t339;
    *(uint8_t*)0x7fff001fef62 = t340;
    *(uint8_t*)0x7fff001fef61 = t341;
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
    *(uint8_t*)0x7fff001fef97 = t342;
    *(uint8_t*)0x7fff001fef96 = t343;
    *(uint8_t*)0x7fff001fef95 = t344;
    *(uint8_t*)0x7fff001fef94 = t345;
    *(uint8_t*)0x7fff001fef93 = t346;
    *(uint8_t*)0x7fff001fef92 = t347;
    *(uint8_t*)0x7fff001fef91 = t348;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t349;
    *(uint8_t*)0x7fff001fef9e = t350;
    *(uint8_t*)0x7fff001fef9d = t351;
    *(uint8_t*)0x7fff001fef9c = t352;
    *(uint8_t*)0x7fff001fef9b = t353;
    *(uint8_t*)0x7fff001fef9a = t354;
    *(uint8_t*)0x7fff001fef99 = t355;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t356;
    *(uint8_t*)0x7fff001fefb6 = t357;
    *(uint8_t*)0x7fff001fefb5 = t358;
    *(uint8_t*)0x7fff001fefb4 = t359;
    *(uint8_t*)0x7fff001fefb3 = t360;
    *(uint8_t*)0x7fff001fefb2 = t361;
    *(uint8_t*)0x7fff001fefb1 = t362;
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

    // 0x1404980e1: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141a021f3: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141a02201: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x141a02216: mov qword ptr [r12 + 0x1a0], rdx
    *(uint8_t*)0x7fff001fefe7 = 0xf9;
    *(uint8_t*)0x7fff001fefe6 = 0xc4;
    *(uint8_t*)0x7fff001fefe5 = 0x92;
    *(uint8_t*)0x7fff001fefe4 = 0x4b;
    *(uint8_t*)0x7fff001fefe3 = 0xce;
    *(uint8_t*)0x7fff001fefe2 = 0xbc;
    *(uint8_t*)0x7fff001fefe1 = 0x83;
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x14055c26b: push rbp
    *(uint8_t*)0x7fff001fee37 = t335;
    *(uint8_t*)0x7fff001fee36 = t336;
    *(uint8_t*)0x7fff001fee35 = t337;
    *(uint8_t*)0x7fff001fee34 = t338;
    *(uint8_t*)0x7fff001fee33 = t339;
    *(uint8_t*)0x7fff001fee32 = t340;
    *(uint8_t*)0x7fff001fee31 = t341;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14055c2a4: cmp r13, rax
    *(bytes<0>*)<sym> = 0xb091a23198a8d97f;

    // 0x14055c2aa: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v2837;

    // 0x14055c2be: cmp r13, rax
    *(bytes<0>*)<sym> = 0xb091a23198a8d980;

    // 0x14055c2d5: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v2875;

    // 0x14055c2f3: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v2807;

    // 0x14055c372: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = t363;
    *(uint8_t*)0x7fff001fee0e = t364;
    *(uint8_t*)0x7fff001fee0d = t365;
    *(uint8_t*)0x7fff001fee0c = t366;
    *(uint8_t*)0x7fff001fee0b = t367;
    *(uint8_t*)0x7fff001fee0a = t368;
    *(uint8_t*)0x7fff001fee09 = t369;
    *(uint64_t*)0x7fff001fee08 = v2939;

    // 0x14055c398: mov qword ptr [rbp - 0x20], rsi
    *(uint8_t*)0x7fff001fee17 = t370;
    *(uint8_t*)0x7fff001fee16 = t371;
    *(uint8_t*)0x7fff001fee15 = t372;
    *(uint8_t*)0x7fff001fee14 = t373;
    *(uint8_t*)0x7fff001fee13 = t374;
    *(uint8_t*)0x7fff001fee12 = t375;
    *(uint8_t*)0x7fff001fee11 = t376;
    *(uint64_t*)0x7fff001fee10 = v2994;

    // 0x14055c3ec: cmp r10, rax
    *(bytes<0>*)<sym> = t377;

    // 0x14055c3f3: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = 0x2e;
    *(uint8_t*)0x7fff001fed66 = 0xd9;
    *(uint8_t*)0x7fff001fed65 = 0x98;
    *(uint8_t*)0x7fff001fed64 = 0xef;
    *(uint8_t*)0x7fff001fed63 = 0xef;
    *(uint8_t*)0x7fff001fed62 = 0xa5;
    *(uint8_t*)0x7fff001fed61 = 0x63;
    *(uint64_t*)0x7fff001fed60 = v3238;

    // 0x14055c407: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t378;
    *(uint8_t*)0x7fff001fee06 = t379;
    *(uint8_t*)0x7fff001fee05 = t380;
    *(uint8_t*)0x7fff001fee04 = t381;
    *(uint8_t*)0x7fff001fee03 = t382;
    *(uint8_t*)0x7fff001fee02 = t383;
    *(uint8_t*)0x7fff001fee01 = t384;
    *(uint64_t*)0x7fff001fee00 = v3253;

    // 0x14055c413: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x1;
    *(uint8_t*)0x7fff001fed7b = 0x40;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x3d;
    *(uint64_t*)0x7fff001fed78 = v3266;

    // 0x14055c42a: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = t385;
    *(uint8_t*)0x7fff001fed86 = t386;
    *(uint8_t*)0x7fff001fed85 = t387;
    *(uint8_t*)0x7fff001fed84 = t388;
    *(uint8_t*)0x7fff001fed83 = t389;
    *(uint8_t*)0x7fff001fed82 = t390;
    *(uint8_t*)0x7fff001fed81 = t391;
    *(uint64_t*)0x7fff001fed80 = v3281;

    // 0x14055c439: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t392;
    *(uint8_t*)0x7fff001fedce = t393;
    *(uint8_t*)0x7fff001fedcd = t394;
    *(uint8_t*)0x7fff001fedcc = t395;
    *(uint8_t*)0x7fff001fedcb = t396;
    *(uint8_t*)0x7fff001fedca = t397;
    *(uint8_t*)0x7fff001fedc9 = t398;
    *(uint64_t*)0x7fff001fedc8 = v3294;

    // 0x14055c445: mov qword ptr [rbp - 0x158], rax
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v3307;

    // 0x14055c454: mov qword ptr [rbp - 0x150], rax
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v3320;

    // 0x14055c463: mov qword ptr [rbp - 0x160], rax
    *(uint8_t*)0x7fff001fecd7 = t399;
    *(uint8_t*)0x7fff001fecd6 = t400;
    *(uint8_t*)0x7fff001fecd5 = t401;
    *(uint8_t*)0x7fff001fecd4 = t402;
    *(uint8_t*)0x7fff001fecd3 = t403;
    *(uint8_t*)0x7fff001fecd2 = t404;
    *(uint8_t*)0x7fff001fecd1 = t405;
    *(uint64_t*)0x7fff001fecd0 = v3333;

    // 0x14055c472: mov qword ptr [rbp - 0x148], rax
    *(uint8_t*)0x7fff001fecef = 0xbc;
    *(uint8_t*)0x7fff001fecee = 0x7d;
    *(uint8_t*)0x7fff001feced = 0xf7;
    *(uint8_t*)0x7fff001fecec = 0x97;
    *(uint8_t*)0x7fff001feceb = 0x70;
    *(uint8_t*)0x7fff001fecea = 0xcc;
    *(uint8_t*)0x7fff001fece9 = 0x92;
    *(uint64_t*)0x7fff001fece8 = v3346;

    // 0x14055c488: mov qword ptr [rax + rdi], rsi
    *(uint64_t*)0x7fff001fecc0 = v3279;

    // 0x14055c48c: mov qword ptr [rbp - 0xa8], rsi
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v3279;

    // 0x14055c49b: and ecx, r8d
    *(bytes<0>*)<sym> = t406;

    // 0x14055c49e: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = t407;
    *(uint8_t*)0x7fff001fedbe = t408;
    *(uint8_t*)0x7fff001fedbd = t409;
    *(uint8_t*)0x7fff001fedbc = t410;
    *(uint8_t*)0x7fff001fedbb = t411;
    *(uint8_t*)0x7fff001fedba = t412;
    *(uint8_t*)0x7fff001fedb9 = t413;
    *(uint64_t*)0x7fff001fedb8 = v3390;

    // 0x14055c4c0: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = t414;
    *(uint8_t*)0x7fff001fedde = t415;
    *(uint8_t*)0x7fff001feddd = t416;
    *(uint8_t*)0x7fff001feddc = t417;
    *(uint8_t*)0x7fff001feddb = t418;
    *(uint8_t*)0x7fff001fedda = t419;
    *(uint8_t*)0x7fff001fedd9 = t420;
    *(uint64_t*)0x7fff001fedd8 = v3427;

    // 0x14055c4d1: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = t421;
    *(uint8_t*)0x7fff001fed16 = t422;
    *(uint8_t*)0x7fff001fed15 = t423;
    *(uint8_t*)0x7fff001fed14 = t424;
    *(uint8_t*)0x7fff001fed13 = t425;
    *(uint8_t*)0x7fff001fed12 = t426;
    *(uint8_t*)0x7fff001fed11 = t427;
    *(uint64_t*)0x7fff001fed10 = v3444;

    // 0x14055c4db: mov qword ptr [rbp - 0x118], r10
    *(uint8_t*)0x7fff001fed1f = t428;
    *(uint8_t*)0x7fff001fed1e = t429;
    *(uint8_t*)0x7fff001fed1d = t430;
    *(uint8_t*)0x7fff001fed1c = t431;
    *(uint8_t*)0x7fff001fed1b = t432;
    *(uint8_t*)0x7fff001fed1a = t433;
    *(uint8_t*)0x7fff001fed19 = t434;
    *(uint64_t*)0x7fff001fed18 = v3463;

    // 0x14055c50b: mov qword ptr [rbp - 0x140], rbx
    *(uint8_t*)0x7fff001fecf7 = 0x3e;
    *(uint8_t*)0x7fff001fecf6 = 0x45;
    *(uint8_t*)0x7fff001fecf5 = 0x43;
    *(uint8_t*)0x7fff001fecf4 = 0x7a;
    *(uint8_t*)0x7fff001fecf3 = 0xc6;
    *(uint8_t*)0x7fff001fecf2 = 0x43;
    *(uint8_t*)0x7fff001fecf1 = 0xe6;
    *(uint64_t*)0x7fff001fecf0 = v3500;

    // 0x14055c512: mov qword ptr [rbp - 0xc0], rdx
    *(uint8_t*)0x7fff001fed77 = 0x4e;
    *(uint8_t*)0x7fff001fed76 = 0x39;
    *(uint8_t*)0x7fff001fed75 = 0x3a;
    *(uint8_t*)0x7fff001fed74 = 0x3b;
    *(uint8_t*)0x7fff001fed73 = 0x1;
    *(uint8_t*)0x7fff001fed72 = 0xd6;
    *(uint8_t*)0x7fff001fed71 = 0x8e;
    *(uint64_t*)0x7fff001fed70 = v3516;

    // 0x14055c51d: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = 0xff;
    *(uint8_t*)0x7fff001fed6e = 0xff;
    *(uint8_t*)0x7fff001fed6d = 0xff;
    *(uint8_t*)0x7fff001fed6c = 0xff;
    *(uint8_t*)0x7fff001fed6b = 0xff;
    *(uint8_t*)0x7fff001fed6a = 0xff;
    *(uint8_t*)0x7fff001fed69 = 0xff;
    *(uint64_t*)0x7fff001fed68 = v3546;

    // 0x14055c57c: cmp r13, rax
    *(bytes<0>*)<sym> = 0x8c8f40784afe4923;

    // 0x14055c57f: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x14055c58f: cmp r13, rax
    *(bytes<0>*)<sym> = 0x8c8f40784afe4924;

    // 0x14055c5c8: mov qword ptr [rbp - 0x138], r12
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x7f;
    *(uint8_t*)0x7fff001fecfc = 0xff;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x1f;
    *(uint8_t*)0x7fff001fecf9 = 0xee;
    *(uint64_t*)0x7fff001fecf8 = v2673;

    // 0x14055c5ed: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v3681;

    // 0x14055c604: mov qword ptr [rax + r10], r12
    *(uint64_t*)0x7fff001fecc0 = v3757;

    // 0x14055c62f: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x60;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x4;
    *(uint64_t*)0x7fff001fed90 = v3609;

    // 0x14055c697: mov qword ptr [rbp - 0x128], rsi
    *(uint8_t*)0x7fff001fed0f = 0x49;
    *(uint8_t*)0x7fff001fed0e = 0x41;
    *(uint8_t*)0x7fff001fed0d = 0xba;
    *(uint8_t*)0x7fff001fed0c = 0x3a;
    *(uint8_t*)0x7fff001fed0b = 0xc0;
    *(uint8_t*)0x7fff001fed0a = 0x1f;
    *(uint8_t*)0x7fff001fed09 = 0x21;
    *(uint64_t*)0x7fff001fed08 = v3973;

    // 0x14055c6ab: mov qword ptr [rbp - 0x130], rbx
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v3994;

    // 0x14055c6bc: mov dword ptr [rax + r10], edx
    *(uint32_t*)0x7fff001fecc0 = 0xfdde8ec0;

    // 0x14055c6e7: movdqu xmmword ptr [r8 + r12], xmm1
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint8_t*)0x7fff001fecc8 = 0x0;
    *(uint128_t*)0x7fff001fecc0 = 0x977af475c1f5b0ba;

    // 0x14055c743: mov word ptr [rdi + rcx], ax
    *(uint16_t*)0x7fff001fecc0 = 0x4f3a;

    // 0x14055c754: cmp r13, rax
    *(bytes<0>*)<sym> = 0xb41416593eb3c66;

    // 0x14055c791: mov qword ptr [rbp - 0x90], r8
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v4257;

    // 0x14055c7b9: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = t435;
    *(uint8_t*)0x7fff001fee26 = t436;
    *(uint8_t*)0x7fff001fee25 = t437;
    *(uint8_t*)0x7fff001fee24 = t438;
    *(uint8_t*)0x7fff001fee23 = t439;
    *(uint8_t*)0x7fff001fee22 = t440;
    *(uint8_t*)0x7fff001fee21 = t441;
    *(uint64_t*)0x7fff001fee20 = v4292;

    // 0x14055c813: mov dword ptr [rdx + rdi], eax
    *(uint8_t*)0x3 = 0x0;
    *(uint8_t*)0x2 = 0x0;
    *(uint8_t*)0x1 = 0x0;
    *(uint32_t*)0x0 = 0x0;

    // 0x14055c898: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t442;
    *(uint8_t*)0x7fff001fee26 = t443;
    *(uint8_t*)0x7fff001fee25 = t444;
    *(uint8_t*)0x7fff001fee24 = t445;
    *(uint8_t*)0x7fff001fee23 = t446;
    *(uint8_t*)0x7fff001fee22 = t447;
    *(uint8_t*)0x7fff001fee21 = t448;
    *(uint64_t*)0x7fff001fee20 = v4576;

    // 0x14055c8b6: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v4602;

    // 0x14055c8e9: mov qword ptr [rbp - 0x50], rsi
    *(uint8_t*)0x7fff001fede7 = 0x48;
    *(uint8_t*)0x7fff001fede6 = 0xb4;
    *(uint8_t*)0x7fff001fede5 = 0x22;
    *(uint8_t*)0x7fff001fede4 = 0x51;
    *(uint8_t*)0x7fff001fede3 = 0x76;
    *(uint8_t*)0x7fff001fede2 = 0x4;
    *(uint8_t*)0x7fff001fede1 = 0xa0;
    *(uint64_t*)0x7fff001fede0 = v4667;

    // 0x14055c8fa: mov qword ptr [rbp - 0x108], rsi
    *(uint8_t*)0x7fff001fed2f = 0x71;
    *(uint8_t*)0x7fff001fed2e = 0x4d;
    *(uint8_t*)0x7fff001fed2d = 0xb;
    *(uint8_t*)0x7fff001fed2c = 0x34;
    *(uint8_t*)0x7fff001fed2b = 0xad;
    *(uint8_t*)0x7fff001fed2a = 0x5;
    *(uint8_t*)0x7fff001fed29 = 0xd0;
    *(uint64_t*)0x7fff001fed28 = v4688;

    // 0x14055c93c: mov qword ptr [rbp - 0x48], rsi
    *(uint8_t*)0x7fff001fedef = 0x97;
    *(uint8_t*)0x7fff001fedee = 0x81;
    *(uint8_t*)0x7fff001feded = 0xb;
    *(uint8_t*)0x7fff001fedec = 0x87;
    *(uint64_t*)0x7fff001fede8 = v4757;

    // 0x14055c967: mov qword ptr [rbp - 0x88], r11
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v4210;

    // 0x14055c975: mov qword ptr [rbp - 0xe0], r9
    *(uint8_t*)0x7fff001fed57 = 0x97;
    *(uint8_t*)0x7fff001fed56 = 0x1c;
    *(uint8_t*)0x7fff001fed55 = 0xb6;
    *(uint8_t*)0x7fff001fed54 = 0x6;
    *(uint8_t*)0x7fff001fed53 = 0xcc;
    *(uint8_t*)0x7fff001fed52 = 0xba;
    *(uint8_t*)0x7fff001fed51 = 0x21;
    *(uint64_t*)0x7fff001fed50 = v4833;

    // 0x14055c9f0: mov qword ptr [rbp - 0x110], r8
    *(uint8_t*)0x7fff001fed27 = t449;
    *(uint8_t*)0x7fff001fed26 = t450;
    *(uint8_t*)0x7fff001fed25 = t451;
    *(uint8_t*)0x7fff001fed24 = t452;
    *(uint8_t*)0x7fff001fed23 = t453;
    *(uint8_t*)0x7fff001fed22 = t454;
    *(uint8_t*)0x7fff001fed21 = t455;
    *(uint64_t*)0x7fff001fed20 = v4970;

    // 0x14055cab8: mov qword ptr [rbp - 0x40], r15
    *(uint8_t*)0x7fff001fedf7 = t456;
    *(uint8_t*)0x7fff001fedf6 = t457;
    *(uint8_t*)0x7fff001fedf5 = t458;
    *(uint8_t*)0x7fff001fedf4 = t459;
    *(uint8_t*)0x7fff001fedf3 = t460;
    *(uint8_t*)0x7fff001fedf2 = t461;
    *(uint8_t*)0x7fff001fedf1 = t462;
    *(uint64_t*)0x7fff001fedf0 = v5209;

    // 0x14055cace: mov qword ptr [rbp - 0x60], r13
    *(uint8_t*)0x7fff001fedd7 = 0xf9;
    *(uint8_t*)0x7fff001fedd6 = 0xc4;
    *(uint8_t*)0x7fff001fedd5 = 0x92;
    *(uint8_t*)0x7fff001fedd4 = 0x4b;
    *(uint8_t*)0x7fff001fedd3 = 0xce;
    *(uint8_t*)0x7fff001fedd2 = 0xbc;
    *(uint8_t*)0x7fff001fedd1 = 0x83;
    *(uint64_t*)0x7fff001fedd0 = v2809;

    // 0x14055cad5: mov qword ptr [rbp - 0x100], r14
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v2867;

    // 0x14055cadf: mov qword ptr [rbp - 0x38], r8
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v5266;

    // 0x14055cb01: mov qword ptr [rbp - 0xf8], r8
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v5312;

    // 0x14055cb4a: mov eax, r15d
    *(bytes<0>*)<sym> = t463;

    // 0x14055cb4d: and eax, r14d
    *(bytes<0>*)<sym> = t464;

    // 0x14055cb53: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t465;
    *(uint8_t*)0x7fff001fee06 = t466;
    *(uint8_t*)0x7fff001fee05 = t467;
    *(uint8_t*)0x7fff001fee04 = t468;
    *(uint8_t*)0x7fff001fee03 = t469;
    *(uint8_t*)0x7fff001fee02 = t470;
    *(uint8_t*)0x7fff001fee01 = t471;
    *(uint64_t*)0x7fff001fee00 = v5415;

    // 0x14055cc21: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v5663;

    // 0x14055cc2f: mov qword ptr [rbp - 0xf0], rdi
    *(uint8_t*)0x7fff001fed47 = t472;
    *(uint8_t*)0x7fff001fed46 = t473;
    *(uint8_t*)0x7fff001fed45 = t474;
    *(uint8_t*)0x7fff001fed44 = t475;
    *(uint8_t*)0x7fff001fed43 = t476;
    *(uint8_t*)0x7fff001fed42 = t477;
    *(uint8_t*)0x7fff001fed41 = t478;
    *(uint64_t*)0x7fff001fed40 = v5682;

    // 0x14055cc66: mov qword ptr [rcx + r12], r8
    *(uint64_t*)0x7fff001fecc0 = v5744;

    // 0x14055cc84: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = t479;
    *(uint8_t*)0x7fff001fed4e = t480;
    *(uint8_t*)0x7fff001fed4d = t481;
    *(uint8_t*)0x7fff001fed4c = t482;
    *(uint8_t*)0x7fff001fed4b = t483;
    *(uint8_t*)0x7fff001fed4a = t484;
    *(uint8_t*)0x7fff001fed49 = t485;
    *(uint64_t*)0x7fff001fed48 = v5784;

    // 0x14055cc94: movzx ecx, dl
    *(bytes<0>*)<sym> = t486;
    *(bytes<0>*)<sym> = t487;

    // 0x14055cc97: and esi, ecx
    *(bytes<0>*)<sym> = t488;

    // 0x14055cc9c: mov qword ptr [rbp - 0x18], rsi
    *(uint8_t*)0x7fff001fee1f = t489;
    *(uint8_t*)0x7fff001fee1e = t490;
    *(uint8_t*)0x7fff001fee1d = t491;
    *(uint8_t*)0x7fff001fee1c = t492;
    *(uint8_t*)0x7fff001fee1b = t493;
    *(uint8_t*)0x7fff001fee1a = t494;
    *(uint8_t*)0x7fff001fee19 = t495;
    *(uint64_t*)0x7fff001fee18 = v5811;

    // 0x14055ccdf: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = t496;
    *(uint8_t*)0x7fff001fed5e = t497;
    *(uint8_t*)0x7fff001fed5d = t498;
    *(uint8_t*)0x7fff001fed5c = t499;
    *(uint8_t*)0x7fff001fed5b = t500;
    *(uint8_t*)0x7fff001fed5a = t501;
    *(uint8_t*)0x7fff001fed59 = t502;
    *(uint64_t*)0x7fff001fed58 = v5899;

    // 0x14055ccf0: mov qword ptr [rbp - 0x10], r9
    *(uint8_t*)0x7fff001fee27 = t503;
    *(uint8_t*)0x7fff001fee26 = t504;
    *(uint8_t*)0x7fff001fee25 = t505;
    *(uint8_t*)0x7fff001fee24 = t506;
    *(uint8_t*)0x7fff001fee23 = t507;
    *(uint8_t*)0x7fff001fee22 = t508;
    *(uint8_t*)0x7fff001fee21 = t509;
    *(uint64_t*)0x7fff001fee20 = v5930;

    // 0x14055cd6c: mov byte ptr [rbp - 1], cl
    *(uint8_t*)0x7fff001fee2f = 0x56;

    // 0x14055cd7c: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v6095;

    // 0x14055cd94: cmp r13, rax
    *(bytes<0>*)<sym> = 0x42e26b5401c4ed94;

    // 0x14055cd9b: mov dword ptr [rbp - 0x7c], r11d
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint32_t*)0x7fff001fedb4 = 0x0;

    // 0x14055cdd6: mov qword ptr [rcx + r12], rbx
    *(uint8_t*)0x7fff001fecc7 = 0x97;
    *(uint8_t*)0x7fff001fecc6 = 0x81;
    *(uint8_t*)0x7fff001fecc5 = 0xb;
    *(uint8_t*)0x7fff001fecc4 = 0x87;
    *(uint8_t*)0x7fff001fecc3 = 0x7e;
    *(uint8_t*)0x7fff001fecc2 = 0x79;
    *(uint8_t*)0x7fff001fecc1 = 0xca;
    *(uint64_t*)0x7fff001fecc0 = v6189;

    // 0x14055cdee: cmp r13, rax
    *(bytes<0>*)<sym> = 0xc5fdecaca39d5702;

    // 0x14055ce34: mov qword ptr [rcx + r9], rbx
    *(uint8_t*)0x7fff001ff00f = t510;
    *(uint8_t*)0x7fff001ff00e = t511;
    *(uint8_t*)0x7fff001ff00d = t512;
    *(uint8_t*)0x7fff001ff00c = t513;
    *(uint8_t*)0x7fff001ff00b = t514;
    *(uint8_t*)0x7fff001ff00a = t515;
    *(uint8_t*)0x7fff001ff009 = t516;
    *(uint64_t*)0x7fff001ff008 = v6280;

    // 0x14055ce57: cmp r13, rax
    *(bytes<0>*)<sym> = 0x6747842999f4bff9;

    // 0x14055ce5f: mov dword ptr [rbp - 0x48], ecx
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint32_t*)0x7fff001fede8 = 0x0;

    // 0x14055ced6: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t517;
    *(uint8_t*)0x7fff001fee26 = t518;
    *(uint8_t*)0x7fff001fee25 = t519;
    *(uint8_t*)0x7fff001fee24 = t520;
    *(uint8_t*)0x7fff001fee23 = t521;
    *(uint8_t*)0x7fff001fee22 = t522;
    *(uint8_t*)0x7fff001fee21 = t523;
    *(uint64_t*)0x7fff001fee20 = v6498;

    // 0x14055cf30: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v6596;

    // 0x14055cf65: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t524;
    *(uint8_t*)0x7fff001fee16 = t525;
    *(uint8_t*)0x7fff001fee15 = t526;
    *(uint8_t*)0x7fff001fee14 = t527;
    *(uint8_t*)0x7fff001fee13 = t528;
    *(uint8_t*)0x7fff001fee12 = t529;
    *(uint8_t*)0x7fff001fee11 = t530;
    *(uint64_t*)0x7fff001fee10 = v6646;

    // 0x14055cf6f: mov qword ptr [rbp - 0x40], rbx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v6592;

    // 0x14055d084: mov qword ptr [r11], r13
    *(uint8_t*)0x7fff001fee47 = t531;
    *(uint8_t*)0x7fff001fee46 = t532;
    *(uint8_t*)0x7fff001fee45 = t533;
    *(uint8_t*)0x7fff001fee44 = t534;
    *(uint8_t*)0x7fff001fee43 = t535;
    *(uint8_t*)0x7fff001fee42 = t536;
    *(uint8_t*)0x7fff001fee41 = t537;
    *(uint64_t*)0x7fff001fee40 = v6962;

    // 0x14055d087: mov qword ptr [r11 + 8], rsi
    *(uint8_t*)0x7fff001fee4f = t538;
    *(uint8_t*)0x7fff001fee4e = t539;
    *(uint8_t*)0x7fff001fee4d = t540;
    *(uint8_t*)0x7fff001fee4c = t541;
    *(uint8_t*)0x7fff001fee4b = t542;
    *(uint8_t*)0x7fff001fee4a = t543;
    *(uint8_t*)0x7fff001fee49 = t544;
    *(uint64_t*)0x7fff001fee48 = v6618;

    // 0x14055d08b: mov qword ptr [r11 + 0x48], r8
    *(uint8_t*)0x7fff001fee8f = t545;
    *(uint8_t*)0x7fff001fee8e = t546;
    *(uint8_t*)0x7fff001fee8d = t547;
    *(uint8_t*)0x7fff001fee8c = t548;
    *(uint8_t*)0x7fff001fee8b = t549;
    *(uint8_t*)0x7fff001fee8a = t550;
    *(uint8_t*)0x7fff001fee89 = t551;
    *(uint64_t*)0x7fff001fee88 = v6727;

    // 0x14055d08f: mov qword ptr [r11 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = t552;
    *(uint8_t*)0x7fff001fef36 = t553;
    *(uint8_t*)0x7fff001fef35 = t554;
    *(uint8_t*)0x7fff001fef34 = t555;
    *(uint8_t*)0x7fff001fef33 = t556;
    *(uint8_t*)0x7fff001fef32 = t557;
    *(uint8_t*)0x7fff001fef31 = t558;
    *(uint64_t*)0x7fff001fef30 = v6922;

    // 0x14055d09f: movzx eax, al
    *(bytes<0>*)<sym> = t559;
    *(bytes<0>*)<sym> = t560;

    // 0x14055d0b0: mov qword ptr [r11 + 0x100], rax
    *(uint8_t*)0x7fff001fef47 = t561;
    *(uint8_t*)0x7fff001fef46 = t562;
    *(uint8_t*)0x7fff001fef45 = t563;
    *(uint8_t*)0x7fff001fef44 = t564;
    *(uint8_t*)0x7fff001fef43 = t565;
    *(uint8_t*)0x7fff001fef42 = t566;
    *(uint8_t*)0x7fff001fef41 = t567;
    *(uint64_t*)0x7fff001fef40 = v7041;

    // 0x14055d106: mov qword ptr [r11 + 0x150], r9
    *(uint8_t*)0x7fff001fef97 = t568;
    *(uint8_t*)0x7fff001fef96 = t569;
    *(uint8_t*)0x7fff001fef95 = t570;
    *(uint8_t*)0x7fff001fef94 = t571;
    *(uint8_t*)0x7fff001fef93 = t572;
    *(uint8_t*)0x7fff001fef92 = t573;
    *(uint8_t*)0x7fff001fef91 = t574;
    *(uint64_t*)0x7fff001fef90 = v7127;

    // 0x14055d118: or eax, r14d
    *(bytes<0>*)<sym> = t575;

    // 0x14055d11b: and eax, dword ptr [rbp - 0x100]
    *(bytes<0>*)<sym> = t576;

    // 0x14055d15a: or eax, dword ptr [rbp - 0x18]
    *(bytes<0>*)<sym> = t577;

    // 0x14055d1bc: mov qword ptr [r11 + 0x160], rax
    *(uint8_t*)0x7fff001fefa7 = t578;
    *(uint8_t*)0x7fff001fefa6 = t579;
    *(uint8_t*)0x7fff001fefa5 = t580;
    *(uint8_t*)0x7fff001fefa4 = t581;
    *(uint8_t*)0x7fff001fefa3 = t582;
    *(uint8_t*)0x7fff001fefa2 = t583;
    *(uint8_t*)0x7fff001fefa1 = t584;
    *(uint64_t*)0x7fff001fefa0 = v7324;

    // 0x14055d1c3: mov qword ptr [r11 + 0x168], rcx
    *(uint8_t*)0x7fff001fefaf = t585;
    *(uint8_t*)0x7fff001fefae = t586;
    *(uint8_t*)0x7fff001fefad = t587;
    *(uint8_t*)0x7fff001fefac = t588;
    *(uint8_t*)0x7fff001fefab = t589;
    *(uint8_t*)0x7fff001fefaa = t590;
    *(uint8_t*)0x7fff001fefa9 = t591;
    *(uint64_t*)0x7fff001fefa8 = v7334;

    // 0x14055d1f5: mov qword ptr [r11 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t592;
    *(uint8_t*)0x7fff001fefb6 = t593;
    *(uint8_t*)0x7fff001fefb5 = t594;
    *(uint8_t*)0x7fff001fefb4 = t595;
    *(uint8_t*)0x7fff001fefb3 = t596;
    *(uint8_t*)0x7fff001fefb2 = t597;
    *(uint8_t*)0x7fff001fefb1 = t598;
    *(uint64_t*)0x7fff001fefb0 = v7397;

    // 0x14055d23d: mov qword ptr [r11 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = t599;
    *(uint8_t*)0x7fff001fefde = t600;
    *(uint8_t*)0x7fff001fefdd = t601;
    *(uint8_t*)0x7fff001fefdc = t602;
    *(uint8_t*)0x7fff001fefdb = t603;
    *(uint8_t*)0x7fff001fefda = t604;
    *(uint8_t*)0x7fff001fefd9 = t605;
    *(uint64_t*)0x7fff001fefd8 = v7464;

    // 0x1403c6587: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3c;
    *(uint8_t*)0x7fff001fee39 = 0x65;
    *(uint64_t*)0x7fff001fee38 = 0x1403c658c;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    *(bytes<0>*)<sym> = t606;

    // 0x1403c6594: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3c;
    *(uint8_t*)0x7fff001feff9 = 0x65;
    *(uint64_t*)0x7fff001feff8 = 0x1403c6598;

    // 0x600000000400: add byte ptr [rax], al
    *(uint8_t*)0x0 = t607;
    *(uint8_t*)0x0 = t607;

    // 0x600000000402: add byte ptr [rax], al
    *(uint8_t*)0x0 = t608;
    *(uint8_t*)0x0 = t608;

    // 0x600000000404: add byte ptr [rax], al
    *(uint8_t*)0x0 = t609;
    *(uint8_t*)0x0 = t609;

    // 0x600000000406: add byte ptr [rax], al
    *(uint8_t*)0x0 = t610;
    *(uint8_t*)0x0 = t610;

    // 0x600000000408: add byte ptr [rax], al
    *(uint8_t*)0x0 = t611;
    *(uint8_t*)0x0 = t611;

    // 0x60000000040a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t612;
    *(uint8_t*)0x0 = t612;

    // 0x60000000040c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t613;
    *(uint8_t*)0x0 = t613;

    // 0x60000000040e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t614;
    *(uint8_t*)0x0 = t614;

    // 0x600000000410: add byte ptr [rax], al
    *(uint8_t*)0x0 = t615;
    *(uint8_t*)0x0 = t615;

    // 0x600000000412: add byte ptr [rax], al
    *(uint8_t*)0x0 = t616;
    *(uint8_t*)0x0 = t616;

    // 0x600000000414: add byte ptr [rax], al
    *(uint8_t*)0x0 = t617;
    *(uint8_t*)0x0 = t617;

    // 0x600000000416: add byte ptr [rax], al
    *(uint8_t*)0x0 = t618;
    *(uint8_t*)0x0 = t618;

    // 0x600000000418: add byte ptr [rax], al
    *(uint8_t*)0x0 = t619;
    *(uint8_t*)0x0 = t619;

    // 0x60000000041a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t620;
    *(uint8_t*)0x0 = t620;

    // 0x60000000041c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t621;
    *(uint8_t*)0x0 = t621;

    // 0x60000000041e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t622;
    *(uint8_t*)0x0 = t622;

    // 0x600000000420: add byte ptr [rax], al
    *(uint8_t*)0x0 = t623;
    *(uint8_t*)0x0 = t623;

    // 0x600000000422: add byte ptr [rax], al
    *(uint8_t*)0x0 = t624;
    *(uint8_t*)0x0 = t624;

    // 0x600000000424: add byte ptr [rax], al
    *(uint8_t*)0x0 = t625;
    *(uint8_t*)0x0 = t625;

    // 0x600000000426: add byte ptr [rax], al
    *(uint8_t*)0x0 = t626;
    *(uint8_t*)0x0 = t626;

    // 0x600000000428: add byte ptr [rax], al
    *(uint8_t*)0x0 = t627;
    *(uint8_t*)0x0 = t627;

    // 0x60000000042a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t628;
    *(uint8_t*)0x0 = t628;

    // 0x60000000042c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t629;
    *(uint8_t*)0x0 = t629;

    // 0x60000000042e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t630;
    *(uint8_t*)0x0 = t630;

    // 0x600000000430: add byte ptr [rax], al
    *(uint8_t*)0x0 = t631;
    *(uint8_t*)0x0 = t631;

    // 0x600000000432: add byte ptr [rax], al
    *(uint8_t*)0x0 = t632;
    *(uint8_t*)0x0 = t632;

    // 0x600000000434: add byte ptr [rax], al
    *(uint8_t*)0x0 = t633;
    *(uint8_t*)0x0 = t633;

    // 0x600000000436: add byte ptr [rax], al
    *(uint8_t*)0x0 = t634;
    *(uint8_t*)0x0 = t634;

    // 0x600000000438: add byte ptr [rax], al
    *(uint8_t*)0x0 = t635;
    *(uint8_t*)0x0 = t635;

    // 0x60000000043a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t636;
    *(uint8_t*)0x0 = t636;

    // 0x60000000043c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t637;
    *(uint8_t*)0x0 = t637;

    // 0x60000000043e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t638;
    *(uint8_t*)0x0 = t638;

    // 0x600000000440: add byte ptr [rax], al
    *(uint8_t*)0x0 = t639;
    *(uint8_t*)0x0 = t639;

    // 0x600000000442: add byte ptr [rax], al
    *(uint8_t*)0x0 = t640;
    *(uint8_t*)0x0 = t640;

    // 0x600000000444: add byte ptr [rax], al
    *(uint8_t*)0x0 = t641;
    *(uint8_t*)0x0 = t641;

    // 0x600000000446: add byte ptr [rax], al
    *(uint8_t*)0x0 = t642;
    *(uint8_t*)0x0 = t642;

    // 0x600000000448: add byte ptr [rax], al
    *(uint8_t*)0x0 = t643;
    *(uint8_t*)0x0 = t643;

    // 0x60000000044a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t644;
    *(uint8_t*)0x0 = t644;

    // 0x60000000044c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t645;
    *(uint8_t*)0x0 = t645;

    // 0x60000000044e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t646;
    *(uint8_t*)0x0 = t646;

    // 0x600000000450: add byte ptr [rax], al
    *(uint8_t*)0x0 = t647;
    *(uint8_t*)0x0 = t647;

    // 0x600000000452: add byte ptr [rax], al
    *(uint8_t*)0x0 = t648;
    *(uint8_t*)0x0 = t648;

    // 0x600000000454: add byte ptr [rax], al
    *(uint8_t*)0x0 = t649;
    *(uint8_t*)0x0 = t649;
```
