# Devirtualized pseudocode — chain driver_140472bce

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140472bce` |
| seed | `0x11d10763014e96d9` |
| insns_emulated | `1068` |
| expected_insns | `924` |
| halt_reason | `cpu_fault=3 (disasm='xgetbv' va=0x140272053)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x140272053` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 935 |
| raw mem_writes | 1487 |
| stmts after lifting | 2422 |
| constant-only writes before fold | 1221 |
| constant-only writes after fold  | 1221 |
| byte-stores coalesced | 153 |
| stmts killed by DCE | 686 |
| CSE duplicate RHS avoided | 14 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.05 |

## Final register state (meta.final_regs)

```
   rax = 0x306a9
   rcx = 0x0
   rdx = 0xbfebfbff
   r12 = 0x21ad7d4647644a01
   r13 = 0x0
   rsp = 0x7fff001fee10
   rip = 0x140272053
```

## CSE common sub-expressions

```
    t1 = (v2845 - v2792)
    t2 = (v2925 ^ v2923)
    t3 = (v2929 * v2923)
    t4 = (v2940 >> 0x3c)
    t5 = (v2966 >> 0x3c)
    t6 = zext<?>(v2977)
    t7 = (v2970 >> (zext<64>(extract<7:0>(v2942)) & 0x3f))
    t8 = (v3000 ^ v2987)
    t9 = (v3002 * v2987)
   t10 = (v3013 >> 0x3c)
   t11 = (v3022 >> 0x3c)
   t12 = zext<?>(v3033)
   t13 = (v3026 >> (zext<64>(extract<7:0>(v3015)) & 0x3f))
   t14 = (v2980 ^ v2936)
   t15 = (v3043 * v2923)
   t16 = (v3036 ^ v3009)
   t17 = (v3054 * v2987)
   t18 = (v3061 ^ v3050)
   t19 = (v3072 ^ v3065)
   t20 = concat(0x0, ((v3086 == 0) ? 0x1 : 0x0))
   t21 = (v3125 ^ v3112)
   t22 = (v3127 * v3112)
   t23 = (v3138 >> 0x3c)
   t24 = (v3147 >> 0x3c)
   t25 = zext<?>(v3162)
   t26 = (v3155 >> (zext<64>(extract<7:0>(v3140)) & 0x3f))
   t27 = (v3165 ^ v3134)
   t28 = (v3172 * v3112)
   t29 = (v3179 ^ v3050)
   t30 = (v3201 ^ v3194)
   t31 = concat(0x0, ((v3215 == 0) ? 0x1 : 0x0))
   t32 = (v3243 ^ v3241)
   t33 = (v3245 * v3241)
   t34 = (v3256 >> 0x3c)
   t35 = (v3265 >> 0x3c)
   t36 = zext<?>(v3276)
   t37 = (v3269 >> (zext<64>(extract<7:0>(v3258)) & 0x3f))
   t38 = (v3279 ^ v3252)
   t39 = (v3286 * v3241)
   t40 = (v3293 ^ v3050)
   t41 = concat(0x0, ((v3326 == 1) ? 0x1 : 0x0))
   t42 = concat(0x0, ((v3326 == 0) ? 0x1 : 0x0))
   t43 = (v3358 ^ v3354)
   t44 = (v3360 * v3354)
   t45 = (v3371 >> 0x3c)
   t46 = zext<?>(v3408)
   t47 = (v3401 >> (zext<64>(extract<7:0>(v3373)) & 0x3f))
   t48 = (v3411 ^ v3367)
   t49 = (v3418 * v3354)
   t50 = (v3431 ^ v3429)
   t51 = (v3433 * v3429)
   t52 = (v3444 >> 0x3c)
   t53 = zext<?>(v3464)
   t54 = (v3457 >> (zext<64>(extract<7:0>(v3446)) & 0x3f))
   t55 = (v3467 ^ v3440)
   t56 = (v3474 * v3429)
   t57 = (v3425 ^ v3481)
   t58 = (v3492 ^ v3485)
   t59 = (v3503 ^ v3501)
   t60 = (v3516 * v3501)
   t61 = (v3527 >> 0x3c)
   t62 = zext<?>(v3551)
   t63 = (v3544 >> (zext<64>(extract<7:0>(v3529)) & 0x3f))
   t64 = (v3554 ^ v3523)
   t65 = (v3561 * v3501)
   t66 = (v3568 ^ v3481)
   t67 = (v3590 ^ v3572)
   t68 = (v3592 | v3494)
   t69 = concat(0xc8aad5d2b1da95, ((v3624 == 1) ? 0x1 : 0x0))
   t70 = (v3630 ^ v3628)
   t71 = (v3632 * v3628)
   t72 = (v3643 >> 0x3c)
   t73 = zext<?>(v3663)
   t74 = (v3656 >> (zext<64>(extract<7:0>(v3645)) & 0x3f))
   t75 = (v3666 ^ v3639)
   t76 = (v3673 * v3628)
   t77 = concat(0xc8aad5d2b1da95, (((v3624 == 1) ? 0x1 : 0x0) & 0x1))
   t78 = (v3680 ^ v3481)
   t79 = concat(0x0, ((v3706 == 1) ? 0x1 : 0x0))
   t80 = zext<?>(v3713)
   t81 = zext<?>(v3716)
   t82 = (v4119 | v3099)
   t83 = (v4126 | v3341)
   t84 = (v4133 | v3228)
   t85 = (v4160 | v4147)
   t86 = (v4180 | v4162)
   t87 = (v4194 * v4187)
   t88 = (v4200 + v4196)
   t89 = (v4210 * v2057)
   t90 = (v4758 ^ v4756)
   t91 = (v4760 * v4756)
   t92 = (v4771 >> 0x3c)
   t93 = (v4810 >> 0x10)
   t94 = zext<?>(v4821)
   t95 = (v4814 >> (zext<64>(extract<7:0>(v4773)) & 0x3f))
   t96 = (v4824 ^ v4767)
   t97 = (v4831 * v4756)
   t98 = (v4844 ^ v4842)
   t99 = (v4846 * v4842)
  t100 = (v4857 >> 0x3c)
  t101 = (v4866 >> 0x10)
  t102 = zext<?>(v4877)
  t103 = (v4870 >> (zext<64>(extract<7:0>(v4859)) & 0x3f))
  t104 = (v4880 ^ v4853)
  t105 = (v4887 * v4842)
  t106 = (v4838 ^ v4894)
  t107 = (v4905 + v4898)
  t108 = (v4917 ^ v4915)
  t109 = (v4919 * v4915)
  t110 = (v4930 >> 0x3c)
  t111 = (v4939 >> 0x10)
  t112 = zext<?>(v4950)
  t113 = (v4943 >> (zext<64>(extract<7:0>(v4932)) & 0x3f))
  t114 = (v4953 ^ v4926)
  t115 = (v4960 * v4915)
  t116 = (v4967 ^ v4894)
  t117 = (v4978 ^ v4971)
  t118 = (v4989 ^ v4987)
  t119 = (v5002 * v4987)
  t120 = (v5013 >> 0x3c)
  t121 = (v5022 >> 0x10)
  t122 = zext<?>(v5033)
  t123 = (v5026 >> (zext<64>(extract<7:0>(v5015)) & 0x3f))
  t124 = (v5036 ^ v5009)
  t125 = (v5043 * v4987)
  t126 = (v5050 ^ v4894)
  t127 = (v5061 ^ v5054)
  t128 = (v5063 | v4980)
  t129 = concat(0x0, ((v5082 == 1) ? 0x1 : 0x0))
  t130 = (v5088 ^ v5086)
  t131 = (v5090 * v5086)
  t132 = (v5101 >> 0x3c)
  t133 = (v5110 >> 0x10)
  t134 = zext<?>(v5121)
  t135 = (v5114 >> (zext<64>(extract<7:0>(v5103)) & 0x3f))
  t136 = (v5124 ^ v5097)
  t137 = (v5131 * v5086)
  t138 = (v5138 ^ v4894)
  t139 = concat(0x0, ((v5157 == 1) ? 0x1 : 0x0))
  t140 = zext<?>(v5163)
  t141 = (v4907 * v5164)
  t142 = (v5197 - v5182)
  t143 = (v5224 | v3081)
  t144 = concat(extract<63:8>(v5226), ((v5231 == 1) ? 0x1 : 0x0))
  t145 = concat(0x0, (0x1 & ((v5231 == 1) ? 0x1 : 0x0)))
  t146 = zext<?>(v5243)
  t147 = zext<?>(v5248)
  t148 = (v5256 * v4348)
  t149 = (v4348 - v5262)
  t150 = (v5272 + v5262)
  t151 = (v5258 - v5276)
  t152 = (v5289 * v5249)
  t153 = (v5272 + v5297)
  t154 = (v5264 - v5301)
  t155 = -(v5301)
  t156 = (v5328 - v5262)
  t157 = (v5262 ^ v5355)
  t158 = (v5357 * v5355)
  t159 = (v5368 >> 0x3c)
  t160 = (v5377 >> 0x3c)
  t161 = zext<?>(v5388)
  t162 = (v5381 >> (zext<64>(extract<7:0>(v5370)) & 0x3f))
  t163 = (v5391 ^ v5364)
  t164 = (v5398 * v5355)
  t165 = (v5405 ^ v3050)
  t166 = (v5207 + v5182)
  t167 = (v5428 + v5409)
  t168 = (v5409 - v5416)
  t169 = (v5463 + v5455)
  t170 = (v5465 * v5249)
  t171 = (v5473 + v5416)
  t172 = (v5487 ^ v5485)
  t173 = (v5489 * v5485)
  t174 = (v5500 >> 0x3c)
  t175 = concat(extract<63:8>(v5436), 0xc0)
  t176 = zext<?>(v5520)
  t177 = (v5513 >> (zext<64>(extract<7:0>(v5502)) & 0x3f))
  t178 = (v5523 ^ v5496)
  t179 = (v5530 * v5485)
  t180 = (v5537 ^ v3481)
  t181 = (v5548 - v5477)
  t182 = (v5564 + v5541)
  t183 = (v5541 - v5477)
  t184 = (v5574 - v5560)
  t185 = (v5590 + v5582)
  t186 = concat(extract<63:8>(v5521), 0x20)
  t187 = (v5592 * v3717)
  t188 = (v5560 + v5662)
  t189 = (v5666 + v5477)
  t190 = (v5676 - v5668)
  t191 = (v5668 + v5426)
  t192 = (v5709 * v5696)
  t193 = (v5686 - v5711)
  t194 = (v5566 + v5747)
  t195 = (v5747 + v5655)
  t196 = (v5655 - v5477)
  t197 = (v5793 - v5560)
  t198 = (v5801 - v5662)
  t199 = (v5809 - v5819)
  t200 = (v5831 + v5823)
  t201 = (v5688 + v5819)
  t202 = (v5297 + v5276)
  t203 = (v5896 - v5892)
  t204 = (v5347 + v5874)
  t205 = (v5906 - v5892)
  t206 = (v5882 + v5892)
  t207 = (v5930 * v5932)
  t208 = (v5914 - v5934)
  t209 = (v5898 - v5934)
  t210 = (v5922 + v5934)
  t211 = (v5938 + v5962)
  t212 = (v5946 - v5972)
  t213 = (v5954 + v5972)
  t214 = (v6004 + v5855)
  t215 = (v6006 + 0x7452a)
  t216 = (v6061 - v6068)
  t217 = (v6078 + v6070)
  t218 = (v6088 | v6090)
  t219 = (v6080 * v6092)
  t220 = (v6068 + v6110)
  t221 = (v6116 - v6123)
  t222 = (v6133 + v6125)
  t223 = (v6147 * v6068)
  t224 = (v6110 + v6143)
  t225 = (v6149 - v6153)
  t226 = -(v6153)
  t227 = (v6177 - v6068)
  t228 = (v6179 + v4363)
  t229 = (v6143 + v6123)
  t230 = (v6161 * v5932)
  t231 = (v6187 - v6203)
  t232 = (v6169 - v6203)
  t233 = (v6195 + v6203)
  t234 = (v6215 - v6233)
  t235 = (v6223 + v6233)
  t236 = (v6301 | v6090)
  t237 = (v6291 ^ v4350)
  t238 = (v6319 * v6312)
  t239 = (v6312 - v4365)
  t240 = (v6348 * v6299)
  t241 = (v6354 + v6350)
  t242 = (v6379 | v6299)
  t243 = (v6407 | v6414)
  t244 = (v6416 | v6423)
  t245 = (v6425 * v6399)
  t246 = (v6455 * v6457)
  t247 = (v6305 * v6465)
  t248 = (v6459 - v6477)
  t249 = (v6479 * v6423)
  t250 = (v6465 - v6473)
  t251 = (v6491 - v6487)
  t252 = (v6507 - v6473)
  t253 = (v6477 + v6487)
  t254 = (v6515 - v6487)
  t255 = (v6539 * v6414)
  t256 = (v6531 - v6541)
  t257 = (v6547 + v6555)
  t258 = (v6523 + v6541)
  t259 = (v6499 - v6541)
  t260 = (v6565 + v6581)
  t261 = (v6573 - v6581)
  t262 = (v6649 * v6299)
  t263 = (v6736 ^ v6763)
  t264 = (v6755 ^ v6763)
  t265 = (v6781 * v6779)
  t266 = (v6798 - v6783)
  t267 = (v6808 + v6800)
  t268 = (v6829 + v6344)
  t269 = (v6839 - v6831)
  t270 = (v6841 * v6860)
  t271 = (v6350 - v6364)
  t272 = (v6874 + v6866)
  t273 = (v6876 * v6860)
  t274 = (v6765 - v6831)
  t275 = (v6899 - v6862)
  t276 = (v6866 - v6884)
  t277 = (v6929 + v6921)
  t278 = (v6344 + v6862)
  t279 = (v6943 + v6917)
  t280 = -(v6962)
  t281 = (v6978 * v6779)
  t282 = (v6921 - v6939)
  t283 = (v6992 + v6984)
  t284 = (v6994 * v6779)
  t285 = (v6984 - v7002)
  t286 = (v7025 + v7017)
  t287 = (v7017 - v7037)
  t288 = (v7049 + v7041)
  t289 = (v6772 - v6831)
  t290 = (v7059 - v6862)
  t291 = (v7067 - v6917)
  t292 = (v7075 - v6980)
  t293 = (v6970 - v6980)
  t294 = (v7095 - v7091)
  t295 = (v7217 + v7219)
  t296 = (v7221 + v6917)
  t297 = (v7229 + v6980)
  t298 = (v7237 + v7091)
  t299 = (v7272 + v5711)
  t300 = (v7282 + v7274)
  t301 = (v6651 + v4322)
  t302 = (v7324 + v6364)
  t303 = (v7332 + v6884)
  t304 = (v7340 + v6939)
  t305 = (v7348 + v7002)
  t306 = (v7356 + v7037)
  t307 = (v7380 + v7372)
  t308 = (v7382 + v6014)
  t309 = (v7480 * v7695)
  t310 = (v7701 >> 0x20)
  t311 = (v7710 >> 0x3c)
  t312 = (v7703 >> (zext<64>(extract<7:0>(v7712)) & 0x3f))
  t313 = (v7719 ^ v7697)
  t314 = (v7728 * v7695)
  t315 = (v7735 ^ v7691)
  t316 = (v7746 * v7739)
  t317 = (v7752 ^ v7748)
  t318 = concat(extract<63:8>(v7754), 0x0)
  t319 = concat(extract<63:8>(v7754), 0x8)
  t320 = extract<63:56>(v2048)
  t321 = extract<55:48>(v2048)
  t322 = extract<47:40>(v2048)
  t323 = extract<39:32>(v2048)
  t324 = extract<31:24>(v2048)
  t325 = extract<23:16>(v2048)
  t326 = extract<15:8>(v2048)
  t327 = extract<63:56>(v2050)
  t328 = extract<55:48>(v2050)
  t329 = extract<47:40>(v2050)
  t330 = extract<39:32>(v2050)
  t331 = extract<31:24>(v2050)
  t332 = extract<23:16>(v2050)
  t333 = extract<15:8>(v2050)
  t334 = extract<63:56>(v2054)
  t335 = extract<55:48>(v2054)
  t336 = extract<47:40>(v2054)
  t337 = extract<39:32>(v2054)
  t338 = extract<31:24>(v2054)
  t339 = extract<23:16>(v2054)
  t340 = extract<15:8>(v2054)
  t341 = extract<63:56>(v2058)
  t342 = extract<55:48>(v2058)
  t343 = extract<47:40>(v2058)
  t344 = extract<39:32>(v2058)
  t345 = extract<31:24>(v2058)
  t346 = extract<23:16>(v2058)
  t347 = extract<15:8>(v2058)
  t348 = extract<63:56>(v2056)
  t349 = extract<55:48>(v2056)
  t350 = extract<47:40>(v2056)
  t351 = extract<39:32>(v2056)
  t352 = extract<31:24>(v2056)
  t353 = extract<23:16>(v2056)
  t354 = extract<15:8>(v2056)
  t355 = extract<63:56>(v2051)
  t356 = extract<55:48>(v2051)
  t357 = extract<47:40>(v2051)
  t358 = extract<39:32>(v2051)
  t359 = extract<31:24>(v2051)
  t360 = extract<23:16>(v2051)
  t361 = extract<15:8>(v2051)
  t362 = extract<63:56>(v2053)
  t363 = extract<55:48>(v2053)
  t364 = extract<47:40>(v2053)
  t365 = extract<39:32>(v2053)
  t366 = extract<31:24>(v2053)
  t367 = extract<23:16>(v2053)
  t368 = extract<15:8>(v2053)
  t369 = extract<63:56>(v2055)
  t370 = extract<55:48>(v2055)
  t371 = extract<47:40>(v2055)
  t372 = extract<39:32>(v2055)
  t373 = extract<31:24>(v2055)
  t374 = extract<23:16>(v2055)
  t375 = extract<15:8>(v2055)
  t376 = extract<63:56>(v2057)
  t377 = extract<55:48>(v2057)
  t378 = extract<47:40>(v2057)
  t379 = extract<39:32>(v2057)
  t380 = extract<31:24>(v2057)
  t381 = extract<23:16>(v2057)
  t382 = extract<15:8>(v2057)
  t383 = extract<63:56>(v2403)
  t384 = extract<55:48>(v2403)
  t385 = extract<47:40>(v2403)
  t386 = extract<39:32>(v2403)
  t387 = extract<31:24>(v2403)
  t388 = extract<23:16>(v2403)
  t389 = extract<15:8>(v2403)
  t390 = extract<63:56>(v2059)
  t391 = extract<55:48>(v2059)
  t392 = extract<47:40>(v2059)
  t393 = extract<39:32>(v2059)
  t394 = extract<31:24>(v2059)
  t395 = extract<23:16>(v2059)
  t396 = extract<15:8>(v2059)
  t397 = extract<63:56>(v2049)
  t398 = extract<55:48>(v2049)
  t399 = extract<47:40>(v2049)
  t400 = extract<39:32>(v2049)
  t401 = extract<31:24>(v2049)
  t402 = extract<23:16>(v2049)
  t403 = extract<15:8>(v2049)
  t404 = extract<63:56>(v2855)
  t405 = extract<55:48>(v2855)
  t406 = extract<47:40>(v2855)
  t407 = extract<39:32>(v2855)
  t408 = extract<31:24>(v2855)
  t409 = extract<23:16>(v2855)
  t410 = extract<15:8>(v2855)
  t411 = extract<31:0>(v2942)
  t412 = extract<31:0>(v3015)
  t413 = extract<63:56>(v3081)
  t414 = extract<55:48>(v3081)
  t415 = extract<47:40>(v3081)
  t416 = extract<39:32>(v3081)
  t417 = extract<31:24>(v3081)
  t418 = extract<23:16>(v3081)
  t419 = extract<15:8>(v3081)
  t420 = extract<63:56>(v2927)
  t421 = extract<55:48>(v2927)
  t422 = extract<47:40>(v2927)
  t423 = extract<39:32>(v2927)
  t424 = extract<31:24>(v2927)
  t425 = extract<23:16>(v2927)
  t426 = extract<15:8>(v2927)
  t427 = extract<31:0>(v3140)
  t428 = extract<63:56>(v3050)
  t429 = extract<55:48>(v3050)
  t430 = extract<47:40>(v3050)
  t431 = extract<39:32>(v3050)
  t432 = extract<31:24>(v3050)
  t433 = extract<23:16>(v3050)
  t434 = extract<15:8>(v3050)
  t435 = extract<63:56>(v3210)
  t436 = extract<55:48>(v3210)
  t437 = extract<47:40>(v3210)
  t438 = extract<39:32>(v3210)
  t439 = extract<31:24>(v3210)
  t440 = extract<23:16>(v3210)
  t441 = extract<15:8>(v3210)
  t442 = extract<31:0>(v3258)
  t443 = (v3297 - v3304)
  t444 = extract<31:0>(v3373)
  t445 = extract<31:0>(v3446)
  t446 = extract<63:56>(v3356)
  t447 = extract<55:48>(v3356)
  t448 = extract<47:40>(v3356)
  t449 = extract<39:32>(v3356)
  t450 = extract<31:24>(v3356)
  t451 = extract<23:16>(v3356)
  t452 = extract<15:8>(v3356)
  t453 = extract<31:0>(v3529)
  t454 = extract<63:56>(v3481)
  t455 = extract<55:48>(v3481)
  t456 = extract<47:40>(v3481)
  t457 = extract<39:32>(v3481)
  t458 = extract<31:24>(v3481)
  t459 = extract<23:16>(v3481)
  t460 = extract<15:8>(v3481)
  t461 = extract<31:0>(v3645)
  t462 = (v3691 - v3698)
  t463 = (((v3624 == 1) ? 0x1 : 0x0) & 0x1)
  t464 = zext<?>(v3712)
  t465 = (extract<31:0>(v3710) & v3713)
  t466 = extract<63:56>(v3717)
  t467 = extract<55:48>(v3717)
  t468 = extract<47:40>(v3717)
  t469 = extract<39:32>(v3717)
  t470 = extract<31:24>(v3716)
  t471 = extract<23:16>(v3716)
  t472 = extract<15:8>(v3716)
  t473 = extract<63:56>(v4162)
  t474 = extract<55:48>(v4162)
  t475 = extract<47:40>(v4162)
  t476 = extract<39:32>(v4162)
  t477 = extract<31:24>(v4162)
  t478 = extract<23:16>(v4162)
  t479 = extract<15:8>(v4162)
  t480 = extract<63:56>(v4281)
  t481 = extract<55:48>(v4281)
  t482 = extract<47:40>(v4281)
  t483 = extract<39:32>(v4281)
  t484 = extract<31:24>(v4281)
  t485 = extract<23:16>(v4281)
  t486 = extract<15:8>(v4281)
  t487 = extract<63:56>(v4309)
  t488 = extract<55:48>(v4309)
  t489 = extract<47:40>(v4309)
  t490 = extract<39:32>(v4309)
  t491 = extract<31:24>(v4309)
  t492 = extract<23:16>(v4309)
  t493 = extract<15:8>(v4309)
  t494 = extract<63:56>(v4350)
  t495 = extract<55:48>(v4350)
  t496 = extract<47:40>(v4350)
  t497 = extract<39:32>(v4350)
  t498 = extract<31:24>(v4350)
  t499 = extract<23:16>(v4350)
  t500 = extract<15:8>(v4350)
  t501 = extract<63:56>(v4365)
  t502 = extract<55:48>(v4365)
  t503 = extract<47:40>(v4365)
  t504 = extract<39:32>(v4365)
  t505 = extract<31:24>(v4365)
  t506 = extract<23:16>(v4365)
  t507 = extract<15:8>(v4365)
  t508 = extract<31:0>(v4773)
  t509 = extract<31:0>(v4859)
  t510 = extract<31:0>(v4932)
  t511 = extract<63:56>(v4363)
  t512 = extract<55:48>(v4363)
  t513 = extract<47:40>(v4363)
  t514 = extract<39:32>(v4363)
  t515 = extract<31:24>(v4363)
  t516 = extract<23:16>(v4363)
  t517 = extract<15:8>(v4363)
  t518 = extract<31:0>(v5015)
  t519 = extract<31:0>(v5103)
  t520 = (v5142 - v5149)
  t521 = (extract<31:0>(v5161) & extract<31:0>(v5084))
  t522 = extract<63:56>(v5164)
  t523 = extract<55:48>(v5164)
  t524 = extract<47:40>(v5164)
  t525 = extract<39:32>(v5164)
  t526 = extract<31:24>(v5163)
  t527 = extract<23:16>(v5163)
  t528 = extract<15:8>(v5163)
  t529 = (0x1 & ((v5231 == 1) ? 0x1 : 0x0))
  t530 = zext<?>(v5242)
  t531 = (extract<31:0>(v5246) & v5243)
  t532 = extract<63:56>(v5276)
  t533 = extract<55:48>(v5276)
  t534 = extract<47:40>(v5276)
  t535 = extract<39:32>(v5276)
  t536 = extract<31:24>(v5276)
  t537 = extract<23:16>(v5276)
  t538 = extract<15:8>(v5276)
  t539 = extract<63:56>(v5309)
  t540 = extract<55:48>(v5309)
  t541 = extract<47:40>(v5309)
  t542 = extract<39:32>(v5309)
  t543 = extract<31:24>(v5309)
  t544 = extract<23:16>(v5309)
  t545 = extract<15:8>(v5309)
  t546 = extract<63:56>(v5328)
  t547 = extract<55:48>(v5328)
  t548 = extract<47:40>(v5328)
  t549 = extract<39:32>(v5328)
  t550 = extract<31:24>(v5328)
  t551 = extract<23:16>(v5328)
  t552 = extract<15:8>(v5328)
  t553 = extract<31:0>(v5370)
  t554 = extract<63:56>(v5436)
  t555 = extract<55:48>(v5436)
  t556 = extract<47:40>(v5436)
  t557 = extract<39:32>(v5436)
  t558 = extract<31:24>(v5436)
  t559 = extract<23:16>(v5436)
  t560 = extract<15:8>(v5436)
  t561 = extract<31:0>(v5502)
  t562 = extract<63:56>(v5249)
  t563 = extract<55:48>(v5249)
  t564 = extract<47:40>(v5249)
  t565 = extract<39:32>(v5249)
  t566 = extract<31:24>(v5248)
  t567 = extract<23:16>(v5248)
  t568 = extract<15:8>(v5248)
  t569 = extract<63:56>(v5711)
  t570 = extract<55:48>(v5711)
  t571 = extract<47:40>(v5711)
  t572 = extract<39:32>(v5711)
  t573 = extract<31:24>(v5711)
  t574 = extract<23:16>(v5711)
  t575 = extract<15:8>(v5711)
  t576 = extract<63:56>(v5755)
  t577 = extract<55:48>(v5755)
  t578 = extract<47:40>(v5755)
  t579 = extract<39:32>(v5755)
  t580 = extract<31:24>(v5755)
  t581 = extract<23:16>(v5755)
  t582 = extract<15:8>(v5755)
  t583 = extract<63:56>(v5774)
  t584 = extract<55:48>(v5774)
  t585 = extract<47:40>(v5774)
  t586 = extract<39:32>(v5774)
  t587 = extract<31:24>(v5774)
  t588 = extract<23:16>(v5774)
  t589 = extract<15:8>(v5774)
  t590 = extract<63:56>(v6014)
  t591 = extract<55:48>(v6014)
  t592 = extract<47:40>(v6014)
  t593 = extract<39:32>(v6014)
  t594 = extract<31:24>(v6014)
  t595 = extract<23:16>(v6014)
  t596 = extract<15:8>(v6014)
  t597 = extract<63:56>(v5996)
  t598 = extract<55:48>(v5996)
  t599 = extract<47:40>(v5996)
  t600 = extract<39:32>(v5996)
  t601 = extract<31:24>(v5996)
  t602 = extract<23:16>(v5996)
  t603 = extract<15:8>(v5996)
  t604 = extract<63:56>(v6092)
  t605 = extract<55:48>(v6092)
  t606 = extract<47:40>(v6092)
  t607 = extract<39:32>(v6092)
  t608 = extract<31:24>(v6092)
  t609 = extract<23:16>(v6092)
  t610 = extract<15:8>(v6092)
  t611 = extract<63:56>(v6259)
  t612 = extract<55:48>(v6259)
  t613 = extract<47:40>(v6259)
  t614 = extract<39:32>(v6259)
  t615 = extract<31:24>(v6259)
  t616 = extract<23:16>(v6259)
  t617 = extract<15:8>(v6259)
  t618 = extract<63:56>(v6321)
  t619 = extract<55:48>(v6321)
  t620 = extract<47:40>(v6321)
  t621 = extract<39:32>(v6321)
  t622 = extract<31:24>(v6321)
  t623 = extract<23:16>(v6321)
  t624 = extract<15:8>(v6321)
  t625 = extract<63:56>(v6364)
  t626 = extract<55:48>(v6364)
  t627 = extract<47:40>(v6364)
  t628 = extract<39:32>(v6364)
  t629 = extract<31:24>(v6364)
  t630 = extract<23:16>(v6364)
  t631 = extract<15:8>(v6364)
  t632 = extract<63:56>(v6436)
  t633 = extract<55:48>(v6436)
  t634 = extract<47:40>(v6436)
  t635 = extract<39:32>(v6436)
  t636 = extract<31:24>(v6436)
  t637 = extract<23:16>(v6436)
  t638 = extract<15:8>(v6436)
  t639 = extract<63:56>(v6605)
  t640 = extract<55:48>(v6605)
  t641 = extract<47:40>(v6605)
  t642 = extract<39:32>(v6605)
  t643 = extract<31:24>(v6605)
  t644 = extract<23:16>(v6605)
  t645 = extract<15:8>(v6605)
  t646 = extract<63:56>(v6783)
  t647 = extract<55:48>(v6783)
  t648 = extract<47:40>(v6783)
  t649 = extract<39:32>(v6783)
  t650 = extract<31:24>(v6783)
  t651 = extract<23:16>(v6783)
  t652 = extract<15:8>(v6783)
  t653 = extract<63:56>(v6810)
  t654 = extract<55:48>(v6810)
  t655 = extract<47:40>(v6810)
  t656 = extract<39:32>(v6810)
  t657 = extract<31:24>(v6810)
  t658 = extract<23:16>(v6810)
  t659 = extract<15:8>(v6810)
  t660 = extract<63:56>(v6831)
  t661 = extract<55:48>(v6831)
  t662 = extract<47:40>(v6831)
  t663 = extract<39:32>(v6831)
  t664 = extract<31:24>(v6831)
  t665 = extract<23:16>(v6831)
  t666 = extract<15:8>(v6831)
  t667 = extract<63:56>(v6884)
  t668 = extract<55:48>(v6884)
  t669 = extract<47:40>(v6884)
  t670 = extract<39:32>(v6884)
  t671 = extract<31:24>(v6884)
  t672 = extract<23:16>(v6884)
  t673 = extract<15:8>(v6884)
  t674 = extract<63:56>(v6862)
  t675 = extract<55:48>(v6862)
  t676 = extract<47:40>(v6862)
  t677 = extract<39:32>(v6862)
  t678 = extract<31:24>(v6862)
  t679 = extract<23:16>(v6862)
  t680 = extract<15:8>(v6862)
  t681 = extract<63:56>(v7002)
  t682 = extract<55:48>(v7002)
  t683 = extract<47:40>(v7002)
  t684 = extract<39:32>(v7002)
  t685 = extract<31:24>(v7002)
  t686 = extract<23:16>(v7002)
  t687 = extract<15:8>(v7002)
  t688 = extract<63:56>(v7204)
  t689 = extract<55:48>(v7204)
  t690 = extract<47:40>(v7204)
  t691 = extract<39:32>(v7204)
  t692 = extract<31:24>(v7204)
  t693 = extract<23:16>(v7204)
  t694 = extract<15:8>(v7204)
  t695 = extract<63:56>(v7253)
  t696 = extract<55:48>(v7253)
  t697 = extract<47:40>(v7253)
  t698 = extract<39:32>(v7253)
  t699 = extract<31:24>(v7253)
  t700 = extract<23:16>(v7253)
  t701 = extract<15:8>(v7253)
  t702 = extract<63:56>(v7292)
  t703 = extract<55:48>(v7292)
  t704 = extract<47:40>(v7292)
  t705 = extract<39:32>(v7292)
  t706 = extract<31:24>(v7292)
  t707 = extract<23:16>(v7292)
  t708 = extract<15:8>(v7292)
  t709 = extract<63:56>(v7460)
  t710 = extract<55:48>(v7460)
  t711 = extract<47:40>(v7460)
  t712 = extract<39:32>(v7460)
  t713 = extract<31:24>(v7460)
  t714 = extract<23:16>(v7460)
  t715 = extract<15:8>(v7460)
  t716 = extract<63:56>(v7436)
  t717 = extract<55:48>(v7436)
  t718 = extract<47:40>(v7436)
  t719 = extract<39:32>(v7436)
  t720 = extract<31:24>(v7436)
  t721 = extract<23:16>(v7436)
  t722 = extract<15:8>(v7436)
  t723 = extract<63:56>(v7458)
  t724 = extract<55:48>(v7458)
  t725 = extract<47:40>(v7458)
  t726 = extract<39:32>(v7458)
  t727 = extract<31:24>(v7458)
  t728 = extract<23:16>(v7458)
  t729 = extract<15:8>(v7458)
  t730 = extract<63:56>(v7434)
  t731 = extract<55:48>(v7434)
  t732 = extract<47:40>(v7434)
  t733 = extract<39:32>(v7434)
  t734 = extract<31:24>(v7434)
  t735 = extract<23:16>(v7434)
  t736 = extract<15:8>(v7434)
  t737 = extract<63:56>(v7444)
  t738 = extract<55:48>(v7444)
  t739 = extract<47:40>(v7444)
  t740 = extract<39:32>(v7444)
  t741 = extract<31:24>(v7444)
  t742 = extract<23:16>(v7444)
  t743 = extract<15:8>(v7444)
  t744 = extract<63:56>(v7476)
  t745 = extract<55:48>(v7476)
  t746 = extract<47:40>(v7476)
  t747 = extract<39:32>(v7476)
  t748 = extract<31:24>(v7476)
  t749 = extract<23:16>(v7476)
  t750 = extract<15:8>(v7476)
  t751 = extract<63:56>(v7474)
  t752 = extract<55:48>(v7474)
  t753 = extract<47:40>(v7474)
  t754 = extract<39:32>(v7474)
  t755 = extract<31:24>(v7474)
  t756 = extract<23:16>(v7474)
  t757 = extract<15:8>(v7474)
  t758 = (v7754 - 0x40)
  t759 = (v7754 - 0x320)
  t760 = extract<63:56>(v7693)
  t761 = extract<55:48>(v7693)
  t762 = extract<47:40>(v7693)
  t763 = extract<39:32>(v7693)
  t764 = extract<31:24>(v7693)
  t765 = extract<23:16>(v7693)
  t766 = extract<15:8>(v7693)
  t767 = extract<63:56>(v7754)
  t768 = extract<55:48>(v7754)
  t769 = extract<47:40>(v7754)
  t770 = extract<39:32>(v7754)
  t771 = extract<31:24>(v7754)
  t772 = extract<23:16>(v7754)
  t773 = extract<15:8>(v7754)
  t774 = extract<63:56>(v7691)
  t775 = extract<55:48>(v7691)
  t776 = extract<47:40>(v7691)
  t777 = extract<39:32>(v7691)
  t778 = extract<31:24>(v7691)
  t779 = extract<23:16>(v7691)
  t780 = extract<15:8>(v7691)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141bcf1ee: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140d09048: mov rbp, rsp
    rbp = v2770;

    // 0x140d09052: mov rdi, qword ptr [r12 + 0x50]
    rdi = v2054;

    // 0x140d09057: mov r15, qword ptr [r12 + 0x198]
    r15 = v2731;

    // 0x140d09090: sub rdx, rdi
    rdx = t1;

    // 0x140d09093: imul rdx, rcx
    rdx = v2847;

    // 0x140d090b0: mov rbx, rcx
    rbx = v2887;

    // 0x140d090b3: mov rcx, qword ptr [r12 + 8]
    rcx = v2048;

    // 0x140d090db: mov rsi, rcx
    rsi = v2891;

    // 0x140d090de: mov r11, rcx
    r11 = v2891;

    // 0x140d090e1: xor rsi, rdx
    rsi = t2;

    // 0x140d090e4: imul rsi, rdx
    rsi = t3;

    // 0x140d090e8: mov rax, rsi
    rax = v2936;

    // 0x140d090eb: shr rax, 0x3c
    rax = t4;

    // 0x140d090fa: mov r9, rsi
    r9 = v2936;

    // 0x140d09100: shr r9, cl
    r9 = t5;

    // 0x140d09103: mov ecx, eax
    rcx = t6;

    // 0x140d09105: shr r9, cl
    r9 = t7;

    // 0x140d09116: mov r12, r11
    r12 = v2927;

    // 0x140d09119: xor r12, r8
    r12 = t8;

    // 0x140d0911c: imul r12, r8
    r12 = t9;

    // 0x140d09120: mov rax, r12
    rax = v3009;

    // 0x140d09123: shr rax, 0x3c
    rax = t10;

    // 0x140d09127: mov r13, r12
    r13 = v3009;

    // 0x140d0912d: shr r13, cl
    r13 = t11;

    // 0x140d09130: mov ecx, eax
    rcx = t12;

    // 0x140d09132: shr r13, cl
    r13 = t13;

    // 0x140d09135: xor r9, rsi
    r9 = t14;

    // 0x140d09138: imul r9, rdx
    r9 = t15;

    // 0x140d0913c: xor r13, r12
    r13 = t16;

    // 0x140d0913f: imul r13, r8
    r13 = t17;

    // 0x140d09143: xor r13, r9
    r13 = t18;

    // 0x140d09152: xor rax, r13
    rax = t19;

    // 0x140d09159: setne cl
    rcx = t20;

    // 0x140d09171: mov rsi, r11
    rsi = v2927;

    // 0x140d09174: xor rsi, rdx
    rsi = t21;

    // 0x140d09177: imul rsi, rdx
    rsi = t22;

    // 0x140d0917b: mov rax, rsi
    rax = v3134;

    // 0x140d0917e: shr rax, 0x3c
    rax = t23;

    // 0x140d09182: mov r8, rsi
    r8 = v3134;

    // 0x140d0918c: shr r8, cl
    r8 = t24;

    // 0x140d0918f: mov ecx, eax
    rcx = t25;

    // 0x140d09191: shr r8, cl
    r8 = t26;

    // 0x140d09194: xor r8, rsi
    r8 = t27;

    // 0x140d09197: imul r8, rdx
    r8 = t28;

    // 0x140d091a2: xor r8, r9
    r8 = t29;

    // 0x140d091b1: xor rax, r8
    rax = t30;

    // 0x140d091b8: setne cl
    rcx = t31;

    // 0x140d091c9: mov rsi, r11
    rsi = v2927;

    // 0x140d091cc: xor rsi, rdx
    rsi = t32;

    // 0x140d091cf: imul rsi, rdx
    rsi = t33;

    // 0x140d091d3: mov rax, rsi
    rax = v3252;

    // 0x140d091d6: shr rax, 0x3c
    rax = t34;

    // 0x140d091da: mov r8, rsi
    r8 = v3252;

    // 0x140d091e0: shr r8, cl
    r8 = t35;

    // 0x140d091e3: mov ecx, eax
    rcx = t36;

    // 0x140d091e5: shr r8, cl
    r8 = t37;

    // 0x140d091e8: xor r8, rsi
    r8 = t38;

    // 0x140d091eb: imul r8, rdx
    r8 = t39;

    // 0x140d091ef: xor r8, r9
    r8 = t40;

    // 0x140d09203: sete al
    rax = t41;

    // 0x140d0920a: setne dl
    rdx = t42;

    // 0x140d0921b: mov rax, rdi
    rax = v2792;

    // 0x140d0921e: mov r12, rdi
    r12 = v2792;

    // 0x140d09221: xor r12, r8
    r12 = t43;

    // 0x140d09224: imul r12, r8
    r12 = t44;

    // 0x140d09228: mov rdx, r12
    rdx = v3367;

    // 0x140d0922b: shr rdx, 0x3c
    rdx = t45;

    // 0x140d0923a: mov rsi, r12
    rsi = v3367;

    // 0x140d0923f: shr rsi, cl
    rsi = v3397;

    // 0x140d09242: mov ecx, edx
    rcx = t46;

    // 0x140d09244: shr rsi, cl
    rsi = t47;

    // 0x140d09247: xor rsi, r12
    rsi = t48;

    // 0x140d0924a: imul rsi, r8
    rsi = t49;

    // 0x140d09258: mov r12, rax
    r12 = v3356;

    // 0x140d0925b: xor r12, r8
    r12 = t50;

    // 0x140d0925e: imul r12, r8
    r12 = t51;

    // 0x140d09262: mov rdx, r12
    rdx = v3440;

    // 0x140d09265: shr rdx, 0x3c
    rdx = t52;

    // 0x140d09269: mov r9, r12
    r9 = v3440;

    // 0x140d0926e: shr r9, cl
    r9 = v3453;

    // 0x140d09271: mov ecx, edx
    rcx = t53;

    // 0x140d09273: shr r9, cl
    r9 = t54;

    // 0x140d09276: xor r9, r12
    r9 = t55;

    // 0x140d09279: imul r9, r8
    r9 = t56;

    // 0x140d0927d: xor rsi, r9
    rsi = t57;

    // 0x140d0928a: xor r8, rsi
    r8 = t58;

    // 0x140d09297: mov r12, rax
    r12 = v3356;

    // 0x140d0929e: xor r12, rsi
    r12 = t59;

    // 0x140d092a1: imul r12, rsi
    r12 = t60;

    // 0x140d092a5: mov rdx, r12
    rdx = v3523;

    // 0x140d092a8: shr rdx, 0x3c
    rdx = t61;

    // 0x140d092ac: mov r13, r12
    r13 = v3523;

    // 0x140d092b5: shr r13, cl
    r13 = v3536;

    // 0x140d092b8: mov ecx, edx
    rcx = t62;

    // 0x140d092ba: shr r13, cl
    r13 = t63;

    // 0x140d092bd: xor r13, r12
    r13 = t64;

    // 0x140d092c0: imul r13, rsi
    r13 = t65;

    // 0x140d092c4: xor r13, r9
    r13 = t66;

    // 0x140d092d5: xor rcx, r13
    rcx = t67;

    // 0x140d092e2: or rcx, r8
    rcx = t68;

    // 0x140d092e5: sete sil
    rsi = t69;

    // 0x140d092f3: mov rdx, rax
    rdx = v3356;

    // 0x140d092f6: xor rdx, r8
    rdx = t70;

    // 0x140d092f9: imul rdx, r8
    rdx = t71;

    // 0x140d092fd: mov rax, rdx
    rax = v3639;

    // 0x140d09300: shr rax, 0x3c
    rax = t72;

    // 0x140d09304: mov r12, rdx
    r12 = v3639;

    // 0x140d09309: shr r12, cl
    r12 = v3652;

    // 0x140d0930c: mov ecx, eax
    rcx = t73;

    // 0x140d0930e: shr r12, cl
    r12 = t74;

    // 0x140d09311: xor r12, rdx
    r12 = t75;

    // 0x140d09314: imul r12, r8
    r12 = t76;

    // 0x140d09318: and sil, bl
    rsi = t77;

    // 0x140d0931b: xor r12, r9
    r12 = t78;

    // 0x140d09330: sete cl
    rcx = t79;

    // 0x140d09333: movzx eax, sil
    rax = t80;

    // 0x140d09337: and ecx, eax
    rcx = t81;

    // 0x140d0933d: mov rax, qword ptr [rbp - 0x60]
    rax = v2673;

    // 0x140d0934f: mov r8, rdi
    r8 = v3737;

    // 0x140d09359: mov rsi, r8
    rsi = v3750;

    // 0x140d0936b: mov rdx, r8
    rdx = v3750;

    // 0x140d0938a: mov r8, rdi
    r8 = v3737;

    // 0x140d09394: mov rsi, r8
    rsi = v3822;

    // 0x140d0939b: mov r12, r8
    r12 = v3822;

    // 0x140d093b3: mov rax, r12
    rax = v3862;

    // 0x140d093cd: mov rdx, rdi
    rdx = v3737;

    // 0x140d093db: mov rsi, rdx
    rsi = v3906;

    // 0x140d093e2: mov r12, rdx
    r12 = v3906;

    // 0x140d093f1: shr r12, cl
    r12 = v3927;

    // 0x140d093fe: mov r10, rax
    r10 = v3873;

    // 0x140d09418: mov r11, qword ptr [rbp - 0x88]
    r11 = v2910;

    // 0x140d0943a: mov rax, rdi
    rax = v4012;

    // 0x140d09441: mov r12, rdi
    r12 = v4012;

    // 0x140d09477: mov rsi, rcx
    rsi = v4086;

    // 0x140d0948b: or r14, rax
    r14 = v4106;

    // 0x140d0948e: or r14, qword ptr [rbp - 0x10]
    r14 = t82;

    // 0x140d09492: or r14, qword ptr [rbp - 0x48]
    r14 = t83;

    // 0x140d09496: or r14, qword ptr [rbp - 0x50]
    r14 = t84;

    // 0x140d094a2: mov rcx, qword ptr [rbp - 0x20]
    rcx = v3717;

    // 0x140d094a6: or rcx, rax
    rcx = t85;

    // 0x140d094b0: or r14, rsi
    r14 = v4140;

    // 0x140d094b3: or r14, rcx
    r14 = t86;

    // 0x140d094c0: imul rax, r14
    rax = t87;

    // 0x140d094ce: add rcx, rax
    rcx = t88;

    // 0x140d094d1: mov rdi, rcx
    rdi = v4202;

    // 0x140d094e1: mov r10, qword ptr [rbp - 0x60]
    r10 = v2673;

    // 0x140d094e5: mov r9, qword ptr [r10 + 0xa8]
    r9 = v2315;

    // 0x140d094f3: mov rax, rbx
    rax = v4225;

    // 0x140d094f9: mov rdx, rax
    rdx = v4229;

    // 0x140d0950c: mov r12, qword ptr [rbp - 0x68]
    r12 = v2832;

    // 0x140d09510: imul rsi, r12
    rsi = v4249;

    // 0x140d0951a: mov rdx, r10
    rdx = v4221;

    // 0x140d0951d: imul rdi, qword ptr [r10 + 0x120]
    rdi = t89;

    // 0x140d0952c: mov rsi, qword ptr [r10]
    rsi = v2710;

    // 0x140d09536: mov rsi, qword ptr [r10 + 0x30]
    rsi = v2050;

    // 0x140d09541: mov r8, qword ptr [r10 + 0xc0]
    r8 = v2390;

    // 0x140d0954f: mov rsi, qword ptr [r10 + 0xf0]
    rsi = v2406;

    // 0x140d0955d: mov r14, qword ptr [r10 + 0xf8]
    r14 = v2053;

    // 0x140d09564: mov rsi, qword ptr [r10 + 0x100]
    rsi = v2055;

    // 0x140d0956f: mov r10, qword ptr [r10 + 0x150]
    r10 = v2403;

    // 0x140d09576: mov rsi, qword ptr [rdx + 0x170]
    rsi = v2049;

    // 0x140d09581: mov rdx, qword ptr [rbp - 8]
    rdx = v3356;

    // 0x140d09585: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v2855;

    // 0x140d095c9: imul rdx, r12
    rdx = v4429;

    // 0x140d095fc: mov rax, r9
    rax = v4223;

    // 0x140d09612: imul rdx, r12
    rdx = v4512;

    // 0x140d09643: mov r9, r15
    r9 = v2794;

    // 0x140d09649: mov r15, rbx
    r15 = v4225;

    // 0x140d09652: mov rdi, qword ptr [rbp - 0x70]
    rdi = v2889;

    // 0x140d09656: imul rsi, rdi
    rsi = v4551;

    // 0x140d09697: imul rsi, rdi
    rsi = v4656;

    // 0x140d096bb: imul rax, r11
    rax = v4620;

    // 0x140d096bf: imul rdi, r11
    rdi = v4695;

    // 0x140d096e7: mov r8, r10
    r8 = v4363;

    // 0x140d096ea: xor r8, rax
    r8 = t90;

    // 0x140d096ed: imul r8, rax
    r8 = t91;

    // 0x140d096f1: mov rdi, r8
    rdi = v4767;

    // 0x140d096f4: shr rdi, 0x3c
    rdi = t92;

    // 0x140d096fb: mov r15, r9
    r15 = v4568;

    // 0x140d0970d: mov rdx, r8
    rdx = v4767;

    // 0x140d09712: shr rdx, cl
    rdx = t93;

    // 0x140d09715: mov ecx, edi
    rcx = t94;

    // 0x140d09717: shr rdx, cl
    rdx = t95;

    // 0x140d0971a: xor rdx, r8
    rdx = t96;

    // 0x140d0971d: imul rdx, rax
    rdx = t97;

    // 0x140d0972b: mov r9, r10
    r9 = v4363;

    // 0x140d0972e: xor r9, r8
    r9 = t98;

    // 0x140d09731: imul r9, r8
    r9 = t99;

    // 0x140d09735: mov rdi, r9
    rdi = v4853;

    // 0x140d09738: shr rdi, 0x3c
    rdi = t100;

    // 0x140d0973c: mov rax, r9
    rax = v4853;

    // 0x140d09741: shr rax, cl
    rax = t101;

    // 0x140d09744: mov ecx, edi
    rcx = t102;

    // 0x140d09746: shr rax, cl
    rax = t103;

    // 0x140d09749: xor rax, r9
    rax = t104;

    // 0x140d0974c: imul rax, r8
    rax = t105;

    // 0x140d09750: xor rdx, rax
    rdx = t106;

    // 0x140d0975d: add r13, rdx
    r13 = t107;

    // 0x140d0976a: mov r8, r10
    r8 = v4363;

    // 0x140d0976d: xor r8, rdx
    r8 = t108;

    // 0x140d09770: imul r8, rdx
    r8 = t109;

    // 0x140d09774: mov rdi, r8
    rdi = v4926;

    // 0x140d09777: shr rdi, 0x3c
    rdi = t110;

    // 0x140d0977b: mov r9, r8
    r9 = v4926;

    // 0x140d09780: shr r9, cl
    r9 = t111;

    // 0x140d09783: mov ecx, edi
    rcx = t112;

    // 0x140d09785: shr r9, cl
    r9 = t113;

    // 0x140d09788: xor r9, r8
    r9 = t114;

    // 0x140d0978b: imul r9, rdx
    r9 = t115;

    // 0x140d0978f: xor r9, rax
    r9 = t116;

    // 0x140d0979c: xor r8, r9
    r8 = t117;

    // 0x140d097a9: mov r9, r10
    r9 = v4363;

    // 0x140d097b3: xor r9, rdx
    r9 = t118;

    // 0x140d097b6: imul r9, rdx
    r9 = t119;

    // 0x140d097ba: mov rdi, r9
    rdi = v5009;

    // 0x140d097bd: shr rdi, 0x3c
    rdi = t120;

    // 0x140d097c1: mov rbx, r9
    rbx = v5009;

    // 0x140d097c6: shr rbx, cl
    rbx = t121;

    // 0x140d097c9: mov ecx, edi
    rcx = t122;

    // 0x140d097cb: shr rbx, cl
    rbx = t123;

    // 0x140d097ce: xor rbx, r9
    rbx = t124;

    // 0x140d097d1: imul rbx, rdx
    rbx = t125;

    // 0x140d097d5: xor rbx, rax
    rbx = t126;

    // 0x140d097e2: xor rcx, rbx
    rcx = t127;

    // 0x140d097e7: or rcx, r8
    rcx = t128;

    // 0x140d097ea: sete dl
    rdx = t129;

    // 0x140d097f7: mov r9, r10
    r9 = v4363;

    // 0x140d097fa: xor r9, r8
    r9 = t130;

    // 0x140d097fd: imul r9, r8
    r9 = t131;

    // 0x140d09801: mov rdi, r9
    rdi = v5097;

    // 0x140d09804: shr rdi, 0x3c
    rdi = t132;

    // 0x140d09808: mov rbx, r9
    rbx = v5097;

    // 0x140d0980d: shr rbx, cl
    rbx = t133;

    // 0x140d09810: mov ecx, edi
    rcx = t134;

    // 0x140d09812: shr rbx, cl
    rbx = t135;

    // 0x140d09815: xor rbx, r9
    rbx = t136;

    // 0x140d09818: imul rbx, r8
    rbx = t137;

    // 0x140d0981c: xor rbx, rax
    rbx = t138;

    // 0x140d09831: sete al
    rax = t139;

    // 0x140d09834: and eax, edx
    rax = t140;

    // 0x140d0983d: imul r13, rax
    r13 = t141;

    // 0x140d09844: mov rcx, r12
    rcx = v4257;

    // 0x140d09853: sub rbx, r13
    rbx = t142;

    // 0x140d09856: imul rbx, rax
    rbx = v5199;

    // 0x140d0985a: mov r15, rax
    r15 = v5190;

    // 0x140d09861: mov rax, qword ptr [rbp - 0x78]
    rax = v3210;

    // 0x140d09865: or rax, qword ptr [rbp - 0x80]
    rax = t143;

    // 0x140d09869: sete al
    rax = t144;

    // 0x140d0986c: and cl, al
    rcx = t145;

    // 0x140d0986e: movzx eax, cl
    rax = t146;

    // 0x140d09871: mov rdx, qword ptr [rbp - 0x18]
    rdx = v3328;

    // 0x140d09875: and edx, eax
    rdx = t147;

    // 0x140d09881: imul r10, r14
    r10 = t148;

    // 0x140d09885: mov r9, qword ptr [rbp - 0x90]
    r9 = v2927;

    // 0x140d0988c: sub r14, r9
    r14 = t149;

    // 0x140d0988f: imul r15, r14
    r15 = v5264;

    // 0x140d09893: lea rax, [r15 + r9]
    rax = t150;

    // 0x140d0989b: sub r10, rax
    r10 = t151;

    // 0x140d0989e: imul r10, rdx
    r10 = t152;

    // 0x140d098a2: add r15, r10
    r15 = t153;

    // 0x140d098a5: sub r14, r15
    r14 = t154;

    // 0x140d098ac: neg r15
    r15 = t155;

    // 0x140d098b3: sub r15, r9
    r15 = t156;

    // 0x140d098c0: xor r9, r12
    r9 = t157;

    // 0x140d098c3: imul r9, r12
    r9 = t158;

    // 0x140d098c7: mov rsi, r9
    rsi = v5364;

    // 0x140d098ca: shr rsi, 0x3c
    rsi = t159;

    // 0x140d098ce: mov rax, r9
    rax = v5364;

    // 0x140d098d4: shr rax, cl
    rax = t160;

    // 0x140d098d7: mov ecx, esi
    rcx = t161;

    // 0x140d098d9: shr rax, cl
    rax = t162;

    // 0x140d098dc: xor rax, r9
    rax = t163;

    // 0x140d098df: imul rax, r12
    rax = t164;

    // 0x140d098e3: xor rax, qword ptr [rbp - 0x98]
    rax = t165;

    // 0x140d098ea: add rbx, r13
    rbx = t166;

    // 0x140d098f7: mov r8, qword ptr [rbp - 0xd0]
    r8 = v4296;

    // 0x140d09901: add rcx, rax
    rcx = t167;

    // 0x140d09908: sub rax, rbx
    rax = t168;

    // 0x140d09915: add r13, rax
    r13 = t169;

    // 0x140d09918: imul r13, rdx
    r13 = t170;

    // 0x140d0991c: add r13, rbx
    r13 = t171;

    // 0x140d09929: mov r9, qword ptr [rbp - 8]
    r9 = v3356;

    // 0x140d0992d: xor r9, rax
    r9 = t172;

    // 0x140d09930: imul r9, rax
    r9 = t173;

    // 0x140d09934: mov rsi, r9
    rsi = v5496;

    // 0x140d09937: shr rsi, 0x3c
    rsi = t174;

    // 0x140d0993b: mov r11, r9
    r11 = v5496;

    // 0x140d0993e: mov cl, byte ptr [rbp - 0x30]
    rcx = t175;

    // 0x140d09941: shr r11, cl
    r11 = v5509;

    // 0x140d09944: mov ecx, esi
    rcx = t176;

    // 0x140d09946: shr r11, cl
    r11 = t177;

    // 0x140d09949: xor r11, r9
    r11 = t178;

    // 0x140d0994c: imul r11, rax
    r11 = t179;

    // 0x140d09950: xor r11, qword ptr [rbp - 0x28]
    r11 = t180;

    // 0x140d0995e: sub rsi, r13
    rsi = t181;

    // 0x140d09961: mov r14, qword ptr [rbp - 0x48]
    r14 = v4147;

    // 0x140d09965: imul rsi, r14
    rsi = v5550;

    // 0x140d09973: add rdi, r11
    rdi = t182;

    // 0x140d09976: sub r11, r13
    r11 = t183;

    // 0x140d09979: sub r11, rsi
    r11 = t184;

    // 0x140d09986: add r9, r11
    r9 = t185;

    // 0x140d09993: mov r12, qword ptr [rbp - 0x58]
    r12 = v3737;

    // 0x140d0999e: mov rax, r12
    rax = v5611;

    // 0x140d099a5: mov rbx, r12
    rbx = v5611;

    // 0x140d099a8: mov cl, byte ptr [rbp - 0x40]
    rcx = t186;

    // 0x140d099c1: imul r9, qword ptr [rbp - 0x20]
    r9 = t187;

    // 0x140d099c6: lea rcx, [rsi + r9]
    rcx = t188;

    // 0x140d099ca: add rcx, r13
    rcx = t189;

    // 0x140d099d7: sub rax, rcx
    rax = t190;

    // 0x140d099da: mov r11, r8
    r11 = v5426;

    // 0x140d099dd: add rcx, r8
    rcx = t191;

    // 0x140d099e0: mov r12, rdx
    r12 = v5249;

    // 0x140d099e7: mov rdx, qword ptr [rbp - 0x38]
    rdx = v5436;

    // 0x140d099eb: imul rdx, r12
    rdx = t192;

    // 0x140d09a07: sub r11, rdx
    r11 = t193;

    // 0x140d09a0a: add rdi, r11
    rdi = t194;

    // 0x140d09a11: add r11, rbx
    r11 = t195;

    // 0x140d09a1b: sub rbx, r13
    rbx = t196;

    // 0x140d09a1e: sub rbx, rsi
    rbx = t197;

    // 0x140d09a21: sub rbx, r9
    rbx = t198;

    // 0x140d09a24: mov rdi, qword ptr [rbp - 0xc0]
    rdi = v4106;

    // 0x140d09a2b: imul rax, rdi
    rax = v5678;

    // 0x140d09a2f: sub rbx, rax
    rbx = t199;

    // 0x140d09a3c: add rsi, rbx
    rsi = t200;

    // 0x140d09a3f: add rcx, rax
    rcx = t201;

    // 0x140d09a42: mov r9, qword ptr [rbp - 0xb8]
    r9 = v4086;

    // 0x140d09a4d: add rcx, rsi
    rcx = v5841;

    // 0x140d09a5a: mov r8, qword ptr [rbp - 0xc8]
    r8 = v4568;

    // 0x140d09a6b: add r10, qword ptr [rbp - 0x80]
    r10 = t202;

    // 0x140d09a6f: mov rsi, qword ptr [rbp - 0x78]
    rsi = v5309;

    // 0x140d09a73: imul rsi, r14
    rsi = v5890;

    // 0x140d09a77: mov rdx, qword ptr [rbp - 0x68]
    rdx = v5328;

    // 0x140d09a7b: sub rdx, rsi
    rdx = t203;

    // 0x140d09a7e: add r15, rax
    r15 = t204;

    // 0x140d09a81: sub r15, rsi
    r15 = t205;

    // 0x140d09a84: add r10, rsi
    r10 = t206;

    // 0x140d09a87: mov rsi, rdx
    rsi = v5898;

    // 0x140d09a8a: mov r11, qword ptr [rbp - 0x20]
    r11 = v3717;

    // 0x140d09a8e: imul rsi, r11
    rsi = t207;

    // 0x140d09a92: sub r15, rsi
    r15 = t208;

    // 0x140d09a95: sub rdx, rsi
    rdx = t209;

    // 0x140d09a98: add r10, rsi
    r10 = t210;

    // 0x140d09aa5: add r15, rsi
    r15 = t211;

    // 0x140d09aa8: imul r15, rdi
    r15 = v5964;

    // 0x140d09aac: sub rdx, r15
    rdx = t212;

    // 0x140d09aaf: add r10, r15
    r10 = t213;

    // 0x140d09ab6: add r10, rdx
    r10 = v5984;

    // 0x140d09ac3: add rdx, rcx
    rdx = t214;

    // 0x140d09ac6: add rdx, 0x7452a
    rdx = t215;

    // 0x140d09ad4: mov r13, qword ptr [rbp - 0x60]
    r13 = v2673;

    // 0x140d09aea: mov r15, r8
    r15 = v5865;

    // 0x140d09af0: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v4309;

    // 0x140d09af7: sub rsi, rdx
    rsi = t216;

    // 0x140d09b04: add rcx, rsi
    rcx = t217;

    // 0x140d09b07: mov rsi, r12
    rsi = v5696;

    // 0x140d09b0a: mov rdi, qword ptr [rbp - 0x70]
    rdi = v5190;

    // 0x140d09b0e: or rsi, rdi
    rsi = t218;

    // 0x140d09b18: imul rcx, rsi
    rcx = t219;

    // 0x140d09b29: lea r9, [rdx + rcx]
    r9 = t220;

    // 0x140d09b2d: sub r8, r9
    r8 = t221;

    // 0x140d09b3a: add r10, r8
    r10 = t222;

    // 0x140d09b3d: imul r10, r14
    r10 = v6135;

    // 0x140d09b4b: imul r8, rdx
    r8 = t223;

    // 0x140d09b4f: add rcx, r10
    rcx = t224;

    // 0x140d09b52: sub r8, rcx
    r8 = t225;

    // 0x140d09b55: neg rcx
    rcx = t226;

    // 0x140d09b58: mov rbx, rcx
    rbx = v6169;

    // 0x140d09b5b: sub rbx, rdx
    rbx = t227;

    // 0x140d09b5e: add rbx, qword ptr [rbp - 0xd8]
    rbx = t228;

    // 0x140d09b65: add r10, r9
    r10 = t229;

    // 0x140d09b68: imul r8, r11
    r8 = t230;

    // 0x140d09b6c: sub rbx, r8
    rbx = t231;

    // 0x140d09b6f: sub rcx, r8
    rcx = t232;

    // 0x140d09b72: add r10, r8
    r10 = t233;

    // 0x140d09b75: mov r14, qword ptr [rbp - 0xc0]
    r14 = v4106;

    // 0x140d09b7c: imul rbx, r14
    rbx = v6207;

    // 0x140d09b80: sub rcx, rbx
    rcx = t234;

    // 0x140d09b83: add r10, rbx
    r10 = t235;

    // 0x140d09b86: mov r11, qword ptr [rbp - 0xb8]
    r11 = v4086;

    // 0x140d09b91: add r10, rcx
    r10 = v6245;

    // 0x140d09b98: mov r12, r13
    r12 = v6033;

    // 0x140d09bb5: mov r15, qword ptr [rbp - 0x88]
    r15 = v5164;

    // 0x140d09bbc: mov rcx, r15
    rcx = v6299;

    // 0x140d09bbf: mov rdx, rdi
    rdx = v6090;

    // 0x140d09bc2: or rcx, rdi
    rcx = t236;

    // 0x140d09bc5: xor r10, qword ptr [rbp - 0x50]
    r10 = t237;

    // 0x140d09bd3: imul rsi, r10
    rsi = t238;

    // 0x140d09bdb: sub r10, qword ptr [rbp - 0x10]
    r10 = t239;

    // 0x140d09bdf: imul r10, rdi
    r10 = v6336;

    // 0x140d09bed: imul r13, r15
    r13 = t240;

    // 0x140d09bfb: add rdi, r13
    rdi = t241;

    // 0x140d09bfe: imul rdi, rdx
    rdi = v6356;

    // 0x140d09c09: mov rsi, r14
    rsi = v6231;

    // 0x140d09c0c: or rdx, r15
    rdx = t242;

    // 0x140d09c0f: mov r8, qword ptr [rbp - 0x58]
    r8 = v3737;

    // 0x140d09c13: mov r9, qword ptr [rbp - 0xe8]
    r9 = v4470;

    // 0x140d09c1a: sub r8, r9
    r8 = v6395;

    // 0x140d09c1d: or rdx, r11
    rdx = v6388;

    // 0x140d09c20: mov rdi, qword ptr [rbp - 0xf8]
    rdi = v4162;

    // 0x140d09c27: or rdx, rdi
    rdx = t243;

    // 0x140d09c2a: mov rbx, qword ptr [rbp - 0x18]
    rbx = v5249;

    // 0x140d09c2e: or rdx, rbx
    rdx = t244;

    // 0x140d09c31: imul rdx, r8
    rdx = t245;

    // 0x140d09c35: add rdx, r9
    rdx = v6432;

    // 0x140d09c47: mov r8, qword ptr [rbp - 8]
    r8 = v3356;

    // 0x140d09c4b: imul rdx, r8
    rdx = t246;

    // 0x140d09c4f: mov r14, qword ptr [rbp - 0xf0]
    r14 = v4397;

    // 0x140d09c56: sub r8, r14
    r8 = v6457;

    // 0x140d09c59: imul rcx, r8
    rcx = t247;

    // 0x140d09c5d: lea r9, [rcx + r14]
    r9 = v6473;

    // 0x140d09c61: sub rdx, r9
    rdx = t248;

    // 0x140d09c64: imul rdx, rbx
    rdx = t249;

    // 0x140d09c68: sub r8, rcx
    r8 = t250;

    // 0x140d09c6b: sub r8, rdx
    r8 = t251;

    // 0x140d09c6e: sub rax, r14
    rax = v5874;

    // 0x140d09c71: sub rax, rcx
    rax = t252;

    // 0x140d09c74: add r9, rdx
    r9 = t253;

    // 0x140d09c77: sub rax, rdx
    rax = t254;

    // 0x140d09c7a: mov rcx, r8
    rcx = v6499;

    // 0x140d09c7d: imul rcx, rdi
    rcx = t255;

    // 0x140d09c81: mov rbx, rdi
    rbx = v6414;

    // 0x140d09c84: sub rax, rcx
    rax = t256;

    // 0x140d09c91: add rax, rdx
    rax = t257;

    // 0x140d09c94: add r9, rcx
    r9 = t258;

    // 0x140d09c97: sub r8, rcx
    r8 = t259;

    // 0x140d09c9a: imul rax, rsi
    rax = v6557;

    // 0x140d09c9e: add r9, rax
    r9 = t260;

    // 0x140d09ca1: sub r8, rax
    r8 = t261;

    // 0x140d09ca8: add r8, r9
    r8 = v6585;

    // 0x140d09cba: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v4382;

    // 0x140d09ce1: imul rdx, r15
    rdx = t262;

    // 0x140d09ce5: mov r8, qword ptr [rbp - 0x100]
    r8 = v4335;

    // 0x140d09d02: sub rax, r15
    rax = v6645;

    // 0x140d09d05: add rcx, rax
    rcx = v6669;

    // 0x140d09d1e: add rdi, rax
    rdi = v6669;

    // 0x140d09d21: add r15, rcx
    r15 = v6685;

    // 0x140d09d24: sub rdi, rcx
    rdi = v6695;

    // 0x140d09d35: mov rsi, qword ptr [rbp - 0xc8]
    rsi = v4568;

    // 0x140d09d66: mov r8, qword ptr [rbp - 0x50]
    r8 = v4350;

    // 0x140d09d6a: xor rcx, r8
    rcx = t263;

    // 0x140d09d6d: xor rax, r8
    rax = t264;

    // 0x140d09d70: mov rsi, qword ptr [rbp - 0x20]
    rsi = v3717;

    // 0x140d09d74: mov r8, qword ptr [rbp - 0x30]
    r8 = v5755;

    // 0x140d09d78: imul r8, rsi
    r8 = t265;

    // 0x140d09d80: mov r11, qword ptr [rbp - 0x98]
    r11 = v5774;

    // 0x140d09d87: sub r11, r8
    r11 = t266;

    // 0x140d09d94: add r8, r11
    r8 = t267;

    // 0x140d09d9b: mov r8, qword ptr [rbp - 0x10]
    r8 = v4365;

    // 0x140d09d9f: add r8, r10
    r8 = t268;

    // 0x140d09da2: mov r12, qword ptr [rbp - 0x28]
    r12 = v6321;

    // 0x140d09da6: sub r12, r8
    r12 = t269;

    // 0x140d09dad: mov rbx, qword ptr [rbp - 0x18]
    rbx = v5249;

    // 0x140d09db1: imul r12, rbx
    r12 = t270;

    // 0x140d09db5: sub r13, qword ptr [rbp - 0x40]
    r13 = t271;

    // 0x140d09dc3: add r11, r13
    r11 = t272;

    // 0x140d09dc6: imul r11, rbx
    r11 = t273;

    // 0x140d09dce: sub rcx, r8
    rcx = t274;

    // 0x140d09dd1: sub rcx, r12
    rcx = t275;

    // 0x140d09dd4: mov r8, qword ptr [rbp - 0x48]
    r8 = v4147;

    // 0x140d09dd8: imul rcx, r8
    rcx = v6907;

    // 0x140d09ddc: sub r13, r11
    r13 = t276;

    // 0x140d09de9: add r14, r13
    r14 = t277;

    // 0x140d09dec: imul r14, r8
    r14 = v6931;

    // 0x140d09df0: add r10, r12
    r10 = t278;

    // 0x140d09df7: add r10, rcx
    r10 = t279;

    // 0x140d09dfa: neg r10
    r10 = t280;

    // 0x140d09dfd: mov r8, r10
    r8 = v6970;

    // 0x140d09e00: imul r8, rsi
    r8 = t281;

    // 0x140d09e04: sub r13, r14
    r13 = t282;

    // 0x140d09e11: add r11, r13
    r11 = t283;

    // 0x140d09e14: imul r11, rsi
    r11 = t284;

    // 0x140d09e1c: sub r13, r11
    r13 = t285;

    // 0x140d09e29: add r11, r13
    r11 = t286;

    // 0x140d09e2c: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v4106;

    // 0x140d09e33: imul r11, rsi
    r11 = v7027;

    // 0x140d09e37: sub r13, r11
    r13 = t287;

    // 0x140d09e44: add rbx, r13
    rbx = t288;

    // 0x140d09e47: sub rax, qword ptr [rbp - 0x10]
    rax = t289;

    // 0x140d09e4b: sub rax, r12
    rax = t290;

    // 0x140d09e4e: sub rax, rcx
    rax = t291;

    // 0x140d09e51: sub rax, r8
    rax = t292;

    // 0x140d09e54: imul rax, rsi
    rax = v7083;

    // 0x140d09e58: sub r10, r8
    r10 = t293;

    // 0x140d09e5b: sub r10, rax
    r10 = t294;

    // 0x140d09e5e: mov r13, qword ptr [rbp - 0xb8]
    r13 = v4086;

    // 0x140d09e69: mov r12, qword ptr [rbp - 8]
    r12 = v6810;

    // 0x140d09e79: or r13, rsi
    r13 = v7035;

    // 0x140d09e7c: mov rsi, qword ptr [rbp - 0x58]
    rsi = v6628;

    // 0x140d09e80: add rsi, r15
    rsi = v6703;

    // 0x140d09e83: sub r9, r15
    r9 = v6657;

    // 0x140d09e86: add rsi, rdi
    rsi = v6719;

    // 0x140d09e89: sub r9, rdi
    r9 = v7155;

    // 0x140d09e90: add r9, rsi
    r9 = v7163;

    // 0x140d09e93: mov r12, qword ptr [rbp - 0x60]
    r12 = v2673;

    // 0x140d09e9f: mov rsi, qword ptr [rbp - 0x110]
    rsi = v4281;

    // 0x140d09eae: mov rsi, qword ptr [rbp - 0x10]
    rsi = v6831;

    // 0x140d09eb2: mov rdi, qword ptr [rbp - 0x28]
    rdi = v6862;

    // 0x140d09eb6: add rsi, rdi
    rsi = t295;

    // 0x140d09eb9: add rsi, rcx
    rsi = t296;

    // 0x140d09ebc: add rsi, r8
    rsi = t297;

    // 0x140d09ebf: add rsi, rax
    rsi = t298;

    // 0x140d09ec2: add r10, rsi
    r10 = v7245;

    // 0x140d09ecd: mov rcx, qword ptr [rbp - 0x30]
    rcx = v6783;

    // 0x140d09ed1: add rcx, qword ptr [rbp - 0x38]
    rcx = t299;

    // 0x140d09edf: add rax, rcx
    rax = t300;

    // 0x140d09ee2: add rax, qword ptr [rbp - 8]
    rax = v7284;

    // 0x140d09eee: mov rax, qword ptr [rbp - 0xa8]
    rax = v5728;

    // 0x140d09efd: add rdx, qword ptr [rbp - 0x108]
    rdx = t301;

    // 0x140d09f04: add rdx, qword ptr [rbp - 0x40]
    rdx = t302;

    // 0x140d09f08: add rdx, qword ptr [rbp - 0x18]
    rdx = t303;

    // 0x140d09f0c: add rdx, r14
    rdx = t304;

    // 0x140d09f0f: add rdx, qword ptr [rbp - 0x20]
    rdx = t305;

    // 0x140d09f13: add rdx, r11
    rdx = t306;

    // 0x140d09f16: add rdx, rbx
    rdx = v7364;

    // 0x140d09f23: add rax, rdx
    rax = t307;

    // 0x140d09f26: add rax, qword ptr [rbp - 0xa0]
    rax = t308;

    // 0x140d09f34: pop rbp
    rbp = v2057;

    // 0x1403cd6e5: mov rsp, r12
    rsp = v7191;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v5996;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6259;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v6436;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v6605;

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
    rax = v7183;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v7204;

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

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7253;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14001ac2a: mov rsi, r8
    rsi = v7430;

    // 0x14001ac2d: mov rbx, rdx
    rbx = v7480;

    // 0x14001ac30: mov rdi, rcx
    rdi = v7424;

    // 0x14001ac3d: imul rdx, rax
    rdx = t309;

    // 0x14001ac41: mov r15, rdx
    r15 = v7697;

    // 0x14001ac44: shr r15, 0x20
    r15 = t310;

    // 0x14001ac48: mov rcx, rdx
    rcx = v7697;

    // 0x14001ac4b: shr rcx, 0x3c
    rcx = t311;

    // 0x14001ac4f: shr r15, cl
    r15 = t312;

    // 0x14001ac52: movabs r12, 0x21ad7d4647644a01
    r12 = 0x21ad7d4647644a01;

    // 0x14001ac5c: xor r15, rdx
    r15 = t313;

    // 0x14001ac5f: imul r15, rax
    r15 = t314;

    // 0x14001ac63: xor r15, rbx
    r15 = t315;

    // 0x14001ac70: imul rax, r15
    rax = t316;

    // 0x14001ac7e: xor r8, rax
    r8 = t317;

    // 0x14001ac81: xor r13d, r13d
    r13 = 0x0;

    // 0x14001ac84: lea r14, [rsp + 0x20]
    r14 = 0x7fff001feec0;

    // 0x14001ac89: mov rcx, r14
    rcx = v7768;

    // 0x14027c200: mov rax, rcx
    rax = v7770;

    // 0x14027c219: movlhps xmm0, xmm0
    zmm0 = 0x0;

    // 0x140272012: sub rsp, 0x10
    rsp = 0x7fff001fee10;

    // 0x14027201c: mov r9d, eax
    r9 = 0xd;

    // 0x140272026: xor r8b, r8b
    r8 = t318;

    // 0x140272029: cpuid
    rax = 0x306a9;
    rdx = 0xbfebfbff;

    // 0x140272040: mov bl, 8
    rbx = 0x2100808;

    // 0x140272042: mov r8b, bl
    r8 = t319;

    // 0x140272051: xor ecx, ecx
    rcx = 0x0;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t320;
    *(uint8_t*)0x7fff001fee4e = t321;
    *(uint8_t*)0x7fff001fee4d = t322;
    *(uint8_t*)0x7fff001fee4c = t323;
    *(uint8_t*)0x7fff001fee4b = t324;
    *(uint8_t*)0x7fff001fee4a = t325;
    *(uint8_t*)0x7fff001fee49 = t326;
    *(uint64_t*)0x7fff001fee48 = v2048;

    // 0x14038d06d: movups xmmword ptr [rsp + 0x28], xmm12
    *(uint128_t*)0x7fff001fee60 = 0x0;

    // 0x14038d073: mov qword ptr [rsp + 0x38], r8
    *(uint8_t*)0x7fff001fee77 = t327;
    *(uint8_t*)0x7fff001fee76 = t328;
    *(uint8_t*)0x7fff001fee75 = t329;
    *(uint8_t*)0x7fff001fee74 = t330;
    *(uint8_t*)0x7fff001fee73 = t331;
    *(uint8_t*)0x7fff001fee72 = t332;
    *(uint8_t*)0x7fff001fee71 = t333;
    *(uint64_t*)0x7fff001fee70 = v2050;

    // 0x14038d078: movups xmmword ptr [rsp + 0x40], xmm9
    *(uint128_t*)0x7fff001fee78 = 0x0;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t334;
    *(uint8_t*)0x7fff001fee96 = t335;
    *(uint8_t*)0x7fff001fee95 = t336;
    *(uint8_t*)0x7fff001fee94 = t337;
    *(uint8_t*)0x7fff001fee93 = t338;
    *(uint8_t*)0x7fff001fee92 = t339;
    *(uint8_t*)0x7fff001fee91 = t340;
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
    *(uint8_t*)0x7fff001feecf = t341;
    *(uint8_t*)0x7fff001feece = t342;
    *(uint8_t*)0x7fff001feecd = t343;
    *(uint8_t*)0x7fff001feecc = t344;
    *(uint8_t*)0x7fff001feecb = t345;
    *(uint8_t*)0x7fff001feeca = t346;
    *(uint8_t*)0x7fff001feec9 = t347;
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
    *(uint8_t*)0x7fff001fee27 = t348;
    *(uint8_t*)0x7fff001fee26 = t349;
    *(uint8_t*)0x7fff001fee25 = t350;
    *(uint8_t*)0x7fff001fee24 = t351;
    *(uint8_t*)0x7fff001fee23 = t352;
    *(uint8_t*)0x7fff001fee22 = t353;
    *(uint8_t*)0x7fff001fee21 = t354;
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
    *(uint8_t*)0x7fff001fef2f = t355;
    *(uint8_t*)0x7fff001fef2e = t356;
    *(uint8_t*)0x7fff001fef2d = t357;
    *(uint8_t*)0x7fff001fef2c = t358;
    *(uint8_t*)0x7fff001fef2b = t359;
    *(uint8_t*)0x7fff001fef2a = t360;
    *(uint8_t*)0x7fff001fef29 = t361;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t362;
    *(uint8_t*)0x7fff001fef3e = t363;
    *(uint8_t*)0x7fff001fef3d = t364;
    *(uint8_t*)0x7fff001fef3c = t365;
    *(uint8_t*)0x7fff001fef3b = t366;
    *(uint8_t*)0x7fff001fef3a = t367;
    *(uint8_t*)0x7fff001fef39 = t368;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t369;
    *(uint8_t*)0x7fff001fef46 = t370;
    *(uint8_t*)0x7fff001fef45 = t371;
    *(uint8_t*)0x7fff001fef44 = t372;
    *(uint8_t*)0x7fff001fef43 = t373;
    *(uint8_t*)0x7fff001fef42 = t374;
    *(uint8_t*)0x7fff001fef41 = t375;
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
    *(uint8_t*)0x7fff001fef67 = t376;
    *(uint8_t*)0x7fff001fef66 = t377;
    *(uint8_t*)0x7fff001fef65 = t378;
    *(uint8_t*)0x7fff001fef64 = t379;
    *(uint8_t*)0x7fff001fef63 = t380;
    *(uint8_t*)0x7fff001fef62 = t381;
    *(uint8_t*)0x7fff001fef61 = t382;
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
    *(uint8_t*)0x7fff001fef97 = t383;
    *(uint8_t*)0x7fff001fef96 = t384;
    *(uint8_t*)0x7fff001fef95 = t385;
    *(uint8_t*)0x7fff001fef94 = t386;
    *(uint8_t*)0x7fff001fef93 = t387;
    *(uint8_t*)0x7fff001fef92 = t388;
    *(uint8_t*)0x7fff001fef91 = t389;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t390;
    *(uint8_t*)0x7fff001fef9e = t391;
    *(uint8_t*)0x7fff001fef9d = t392;
    *(uint8_t*)0x7fff001fef9c = t393;
    *(uint8_t*)0x7fff001fef9b = t394;
    *(uint8_t*)0x7fff001fef9a = t395;
    *(uint8_t*)0x7fff001fef99 = t396;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t397;
    *(uint8_t*)0x7fff001fefb6 = t398;
    *(uint8_t*)0x7fff001fefb5 = t399;
    *(uint8_t*)0x7fff001fefb4 = t400;
    *(uint8_t*)0x7fff001fefb3 = t401;
    *(uint8_t*)0x7fff001fefb2 = t402;
    *(uint8_t*)0x7fff001fefb1 = t403;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14038d15a: movups xmmword ptr [rsp + 0x180], xmm1
    *(uint128_t*)0x7fff001fefb8 = 0x0;

    // 0x14038d162: movups xmmword ptr [rsp + 0x190], xmm13
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x140472be5: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141bcf1ff: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141bcf210: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x140d09047: push rbp
    *(uint8_t*)0x7fff001fee37 = t376;
    *(uint8_t*)0x7fff001fee36 = t377;
    *(uint8_t*)0x7fff001fee35 = t378;
    *(uint8_t*)0x7fff001fee34 = t379;
    *(uint8_t*)0x7fff001fee33 = t380;
    *(uint8_t*)0x7fff001fee32 = t381;
    *(uint8_t*)0x7fff001fee31 = t382;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140d0906c: cmp r15, rax
    *(bytes<0>*)<sym> = 0x9c846ec744b4d5a1;

    // 0x140d0907f: cmp r15, rax
    *(bytes<0>*)<sym> = 0x9c846ec744b4d5a2;

    // 0x140d09085: mov qword ptr [rbp - 0x68], rcx
    *(uint64_t*)0x7fff001fedc8 = v2832;

    // 0x140d09097: mov qword ptr [rbp - 0xb0], rdx
    *(uint8_t*)0x7fff001fed87 = t404;
    *(uint8_t*)0x7fff001fed86 = t405;
    *(uint8_t*)0x7fff001fed85 = t406;
    *(uint8_t*)0x7fff001fed84 = t407;
    *(uint8_t*)0x7fff001fed83 = t408;
    *(uint8_t*)0x7fff001fed82 = t409;
    *(uint8_t*)0x7fff001fed81 = t410;
    *(uint64_t*)0x7fff001fed80 = v2855;

    // 0x140d090aa: cmp r15, rax
    *(bytes<0>*)<sym> = 0x262ed84193654f3a;

    // 0x140d090c4: cmp r15, rax
    *(bytes<0>*)<sym> = 0xe39fc30f2ab0b46;

    // 0x140d090ca: mov qword ptr [rbp - 0x88], rdx
    *(uint64_t*)0x7fff001feda8 = v2910;

    // 0x140d09103: mov ecx, eax
    *(bytes<0>*)<sym> = t411;

    // 0x140d09112: mov qword ptr [rbp - 0x60], r12
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x7f;
    *(uint8_t*)0x7fff001fedd4 = 0xff;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x1f;
    *(uint8_t*)0x7fff001fedd1 = 0xee;
    *(uint64_t*)0x7fff001fedd0 = v2673;

    // 0x140d09130: mov ecx, eax
    *(bytes<0>*)<sym> = t412;

    // 0x140d09155: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t413;
    *(uint8_t*)0x7fff001fedb6 = t414;
    *(uint8_t*)0x7fff001fedb5 = t415;
    *(uint8_t*)0x7fff001fedb4 = t416;
    *(uint8_t*)0x7fff001fedb3 = t417;
    *(uint8_t*)0x7fff001fedb2 = t418;
    *(uint8_t*)0x7fff001fedb1 = t419;
    *(uint64_t*)0x7fff001fedb0 = v3081;

    // 0x140d0915c: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v3099;

    // 0x140d0916a: mov qword ptr [rbp - 0x90], r11
    *(uint8_t*)0x7fff001feda7 = t420;
    *(uint8_t*)0x7fff001feda6 = t421;
    *(uint8_t*)0x7fff001feda5 = t422;
    *(uint8_t*)0x7fff001feda4 = t423;
    *(uint8_t*)0x7fff001feda3 = t424;
    *(uint8_t*)0x7fff001feda2 = t425;
    *(uint8_t*)0x7fff001feda1 = t426;
    *(uint64_t*)0x7fff001feda0 = v2927;

    // 0x140d0918f: mov ecx, eax
    *(bytes<0>*)<sym> = t427;

    // 0x140d0919b: mov qword ptr [rbp - 0x98], r9
    *(uint8_t*)0x7fff001fed9f = t428;
    *(uint8_t*)0x7fff001fed9e = t429;
    *(uint8_t*)0x7fff001fed9d = t430;
    *(uint8_t*)0x7fff001fed9c = t431;
    *(uint8_t*)0x7fff001fed9b = t432;
    *(uint8_t*)0x7fff001fed9a = t433;
    *(uint8_t*)0x7fff001fed99 = t434;
    *(uint64_t*)0x7fff001fed98 = v3050;

    // 0x140d091b4: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t435;
    *(uint8_t*)0x7fff001fedbe = t436;
    *(uint8_t*)0x7fff001fedbd = t437;
    *(uint8_t*)0x7fff001fedbc = t438;
    *(uint8_t*)0x7fff001fedbb = t439;
    *(uint8_t*)0x7fff001fedba = t440;
    *(uint8_t*)0x7fff001fedb9 = t441;
    *(uint64_t*)0x7fff001fedb8 = v3210;

    // 0x140d091bb: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v3228;

    // 0x140d091e3: mov ecx, eax
    *(bytes<0>*)<sym> = t442;

    // 0x140d09200: cmp r8, rcx
    *(bytes<0>*)<sym> = t443;

    // 0x140d09206: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v3328;

    // 0x140d0920d: mov qword ptr [rbp - 0x48], rdx
    *(uint64_t*)0x7fff001fede8 = v3341;

    // 0x140d09242: mov ecx, edx
    *(bytes<0>*)<sym> = t444;

    // 0x140d09271: mov ecx, edx
    *(bytes<0>*)<sym> = t445;

    // 0x140d0929a: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = t446;
    *(uint8_t*)0x7fff001fee2e = t447;
    *(uint8_t*)0x7fff001fee2d = t448;
    *(uint8_t*)0x7fff001fee2c = t449;
    *(uint8_t*)0x7fff001fee2b = t450;
    *(uint8_t*)0x7fff001fee2a = t451;
    *(uint8_t*)0x7fff001fee29 = t452;
    *(uint64_t*)0x7fff001fee28 = v3356;

    // 0x140d092b8: mov ecx, edx
    *(bytes<0>*)<sym> = t453;

    // 0x140d092c7: mov qword ptr [rbp - 0x28], r9
    *(uint8_t*)0x7fff001fee0f = t454;
    *(uint8_t*)0x7fff001fee0e = t455;
    *(uint8_t*)0x7fff001fee0d = t456;
    *(uint8_t*)0x7fff001fee0c = t457;
    *(uint8_t*)0x7fff001fee0b = t458;
    *(uint8_t*)0x7fff001fee0a = t459;
    *(uint8_t*)0x7fff001fee09 = t460;
    *(uint64_t*)0x7fff001fee08 = v3481;

    // 0x140d092db: mov qword ptr [rbp - 0x70], rbx
    *(uint64_t*)0x7fff001fedc0 = v2889;

    // 0x140d0930c: mov ecx, eax
    *(bytes<0>*)<sym> = t461;

    // 0x140d09328: cmp r12, rax
    *(bytes<0>*)<sym> = t462;

    // 0x140d09333: movzx eax, sil
    *(bytes<0>*)<sym> = t463;
    *(bytes<0>*)<sym> = t464;

    // 0x140d09337: and ecx, eax
    *(bytes<0>*)<sym> = t465;

    // 0x140d09339: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t466;
    *(uint8_t*)0x7fff001fee16 = t467;
    *(uint8_t*)0x7fff001fee15 = t468;
    *(uint8_t*)0x7fff001fee14 = t469;
    *(uint8_t*)0x7fff001fee13 = t470;
    *(uint8_t*)0x7fff001fee12 = t471;
    *(uint8_t*)0x7fff001fee11 = t472;
    *(uint64_t*)0x7fff001fee10 = v3717;

    // 0x140d093d0: mov qword ptr [rbp - 0x58], rdi
    *(uint64_t*)0x7fff001fedd8 = v3737;

    // 0x140d09401: mov qword ptr [rbp - 0xa8], rax
    *(uint64_t*)0x7fff001fed88 = v3873;

    // 0x140d09466: cmp r12, rax
    *(bytes<0>*)<sym> = 0xf8b60916ef399471;

    // 0x140d0947a: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v4086;

    // 0x140d09484: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v4106;

    // 0x140d0949e: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v4147;

    // 0x140d094a9: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = t473;
    *(uint8_t*)0x7fff001fed3e = t474;
    *(uint8_t*)0x7fff001fed3d = t475;
    *(uint8_t*)0x7fff001fed3c = t476;
    *(uint8_t*)0x7fff001fed3b = t477;
    *(uint8_t*)0x7fff001fed3a = t478;
    *(uint8_t*)0x7fff001fed39 = t479;
    *(uint64_t*)0x7fff001fed38 = v4162;

    // 0x140d09525: mov qword ptr [rbp - 0x110], rdi
    *(uint8_t*)0x7fff001fed27 = t480;
    *(uint8_t*)0x7fff001fed26 = t481;
    *(uint8_t*)0x7fff001fed25 = t482;
    *(uint8_t*)0x7fff001fed24 = t483;
    *(uint8_t*)0x7fff001fed23 = t484;
    *(uint8_t*)0x7fff001fed22 = t485;
    *(uint8_t*)0x7fff001fed21 = t486;
    *(uint64_t*)0x7fff001fed20 = v4281;

    // 0x140d0952f: mov qword ptr [rbp - 0xd0], rsi
    *(uint8_t*)0x7fff001fed67 = 0x8e;
    *(uint8_t*)0x7fff001fed66 = 0x7f;
    *(uint8_t*)0x7fff001fed65 = 0xfa;
    *(uint8_t*)0x7fff001fed64 = 0x38;
    *(uint8_t*)0x7fff001fed63 = 0x71;
    *(uint8_t*)0x7fff001fed62 = 0x81;
    *(uint8_t*)0x7fff001fed61 = 0x8b;
    *(uint64_t*)0x7fff001fed60 = v4296;

    // 0x140d0953a: mov qword ptr [rbp - 0xe0], rsi
    *(uint8_t*)0x7fff001fed57 = t487;
    *(uint8_t*)0x7fff001fed56 = t488;
    *(uint8_t*)0x7fff001fed55 = t489;
    *(uint8_t*)0x7fff001fed54 = t490;
    *(uint8_t*)0x7fff001fed53 = t491;
    *(uint8_t*)0x7fff001fed52 = t492;
    *(uint8_t*)0x7fff001fed51 = t493;
    *(uint64_t*)0x7fff001fed50 = v4309;

    // 0x140d09548: mov qword ptr [rbp - 0x108], r8
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x1;
    *(uint8_t*)0x7fff001fed2b = 0x40;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x3d;
    *(uint64_t*)0x7fff001fed28 = v4322;

    // 0x140d09556: mov qword ptr [rbp - 0x100], rsi
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v4335;

    // 0x140d0956b: mov qword ptr [rbp - 0x50], rsi
    *(uint8_t*)0x7fff001fede7 = t494;
    *(uint8_t*)0x7fff001fede6 = t495;
    *(uint8_t*)0x7fff001fede5 = t496;
    *(uint8_t*)0x7fff001fede4 = t497;
    *(uint8_t*)0x7fff001fede3 = t498;
    *(uint8_t*)0x7fff001fede2 = t499;
    *(uint8_t*)0x7fff001fede1 = t500;
    *(uint64_t*)0x7fff001fede0 = v4350;

    // 0x140d0957d: mov qword ptr [rbp - 0x10], rsi
    *(uint8_t*)0x7fff001fee27 = t501;
    *(uint8_t*)0x7fff001fee26 = t502;
    *(uint8_t*)0x7fff001fee25 = t503;
    *(uint8_t*)0x7fff001fee24 = t504;
    *(uint8_t*)0x7fff001fee23 = t505;
    *(uint8_t*)0x7fff001fee22 = t506;
    *(uint8_t*)0x7fff001fee21 = t507;
    *(uint64_t*)0x7fff001fee20 = v4365;

    // 0x140d09590: mov qword ptr [rbp - 0xb0], rdx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v4382;

    // 0x140d095a5: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v4397;

    // 0x140d095cd: mov qword ptr [rbp - 0xa0], r9
    *(uint64_t*)0x7fff001fed90 = v4223;

    // 0x140d095e8: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v4470;

    // 0x140d096d9: mov qword ptr [rax + r15], rdx
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x1;
    *(uint8_t*)0x7fff001ff009 = 0xab;
    *(uint64_t*)0x7fff001ff008 = v4737;

    // 0x140d096fe: mov qword ptr [rbp - 0xc8], r9
    *(uint8_t*)0x7fff001fed6f = 0xd7;
    *(uint8_t*)0x7fff001fed6e = 0x84;
    *(uint8_t*)0x7fff001fed6d = 0xc1;
    *(uint8_t*)0x7fff001fed6c = 0x68;
    *(uint8_t*)0x7fff001fed6b = 0x62;
    *(uint8_t*)0x7fff001fed6a = 0xc1;
    *(uint8_t*)0x7fff001fed69 = 0x24;
    *(uint64_t*)0x7fff001fed68 = v4568;

    // 0x140d09715: mov ecx, edi
    *(bytes<0>*)<sym> = t508;

    // 0x140d09744: mov ecx, edi
    *(bytes<0>*)<sym> = t509;

    // 0x140d09783: mov ecx, edi
    *(bytes<0>*)<sym> = t510;

    // 0x140d097ac: mov qword ptr [rbp - 0xd8], r10
    *(uint8_t*)0x7fff001fed5f = t511;
    *(uint8_t*)0x7fff001fed5e = t512;
    *(uint8_t*)0x7fff001fed5d = t513;
    *(uint8_t*)0x7fff001fed5c = t514;
    *(uint8_t*)0x7fff001fed5b = t515;
    *(uint8_t*)0x7fff001fed5a = t516;
    *(uint8_t*)0x7fff001fed59 = t517;
    *(uint64_t*)0x7fff001fed58 = v4363;

    // 0x140d097c9: mov ecx, edi
    *(bytes<0>*)<sym> = t518;

    // 0x140d09810: mov ecx, edi
    *(bytes<0>*)<sym> = t519;

    // 0x140d09829: cmp rbx, rax
    *(bytes<0>*)<sym> = t520;

    // 0x140d09834: and eax, edx
    *(bytes<0>*)<sym> = t521;

    // 0x140d09836: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = t522;
    *(uint8_t*)0x7fff001fedae = t523;
    *(uint8_t*)0x7fff001fedad = t524;
    *(uint8_t*)0x7fff001fedac = t525;
    *(uint8_t*)0x7fff001fedab = t526;
    *(uint8_t*)0x7fff001fedaa = t527;
    *(uint8_t*)0x7fff001feda9 = t528;
    *(uint64_t*)0x7fff001feda8 = v5164;

    // 0x140d0985d: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v5190;

    // 0x140d0986e: movzx eax, cl
    *(bytes<0>*)<sym> = t529;
    *(bytes<0>*)<sym> = t530;

    // 0x140d09875: and edx, eax
    *(bytes<0>*)<sym> = t531;

    // 0x140d09897: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t532;
    *(uint8_t*)0x7fff001fedb6 = t533;
    *(uint8_t*)0x7fff001fedb5 = t534;
    *(uint8_t*)0x7fff001fedb4 = t535;
    *(uint8_t*)0x7fff001fedb3 = t536;
    *(uint8_t*)0x7fff001fedb2 = t537;
    *(uint8_t*)0x7fff001fedb1 = t538;
    *(uint64_t*)0x7fff001fedb0 = v5276;

    // 0x140d098a8: mov qword ptr [rbp - 0x78], r14
    *(uint8_t*)0x7fff001fedbf = t539;
    *(uint8_t*)0x7fff001fedbe = t540;
    *(uint8_t*)0x7fff001fedbd = t541;
    *(uint8_t*)0x7fff001fedbc = t542;
    *(uint8_t*)0x7fff001fedbb = t543;
    *(uint8_t*)0x7fff001fedba = t544;
    *(uint8_t*)0x7fff001fedb9 = t545;
    *(uint64_t*)0x7fff001fedb8 = v5309;

    // 0x140d098af: mov qword ptr [rbp - 0x68], r15
    *(uint8_t*)0x7fff001fedcf = t546;
    *(uint8_t*)0x7fff001fedce = t547;
    *(uint8_t*)0x7fff001fedcd = t548;
    *(uint8_t*)0x7fff001fedcc = t549;
    *(uint8_t*)0x7fff001fedcb = t550;
    *(uint8_t*)0x7fff001fedca = t551;
    *(uint8_t*)0x7fff001fedc9 = t552;
    *(uint64_t*)0x7fff001fedc8 = v5328;

    // 0x140d098d7: mov ecx, esi
    *(bytes<0>*)<sym> = t553;

    // 0x140d09904: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t554;
    *(uint8_t*)0x7fff001fedfe = t555;
    *(uint8_t*)0x7fff001fedfd = t556;
    *(uint8_t*)0x7fff001fedfc = t557;
    *(uint8_t*)0x7fff001fedfb = t558;
    *(uint8_t*)0x7fff001fedfa = t559;
    *(uint8_t*)0x7fff001fedf9 = t560;
    *(uint64_t*)0x7fff001fedf8 = v5436;

    // 0x140d09944: mov ecx, esi
    *(bytes<0>*)<sym> = t561;

    // 0x140d099e3: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = t562;
    *(uint8_t*)0x7fff001fee1e = t563;
    *(uint8_t*)0x7fff001fee1d = t564;
    *(uint8_t*)0x7fff001fee1c = t565;
    *(uint8_t*)0x7fff001fee1b = t566;
    *(uint8_t*)0x7fff001fee1a = t567;
    *(uint8_t*)0x7fff001fee19 = t568;
    *(uint64_t*)0x7fff001fee18 = v5249;

    // 0x140d099ef: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = t569;
    *(uint8_t*)0x7fff001fedfe = t570;
    *(uint8_t*)0x7fff001fedfd = t571;
    *(uint8_t*)0x7fff001fedfc = t572;
    *(uint8_t*)0x7fff001fedfb = t573;
    *(uint8_t*)0x7fff001fedfa = t574;
    *(uint8_t*)0x7fff001fedf9 = t575;
    *(uint64_t*)0x7fff001fedf8 = v5711;

    // 0x140d09a00: mov qword ptr [rbp - 0xa8], r8
    *(uint8_t*)0x7fff001fed8f = 0xf9;
    *(uint8_t*)0x7fff001fed8e = 0x5d;
    *(uint8_t*)0x7fff001fed8d = 0x28;
    *(uint8_t*)0x7fff001fed8c = 0xe;
    *(uint8_t*)0x7fff001fed8b = 0xe1;
    *(uint8_t*)0x7fff001fed8a = 0x89;
    *(uint8_t*)0x7fff001fed89 = 0x4;
    *(uint64_t*)0x7fff001fed88 = v5728;

    // 0x140d09a0d: mov qword ptr [rbp - 0x30], rdi
    *(uint8_t*)0x7fff001fee07 = t576;
    *(uint8_t*)0x7fff001fee06 = t577;
    *(uint8_t*)0x7fff001fee05 = t578;
    *(uint8_t*)0x7fff001fee04 = t579;
    *(uint8_t*)0x7fff001fee03 = t580;
    *(uint8_t*)0x7fff001fee02 = t581;
    *(uint8_t*)0x7fff001fee01 = t582;
    *(uint64_t*)0x7fff001fee00 = v5755;

    // 0x140d09a14: mov qword ptr [rbp - 0x98], r11
    *(uint8_t*)0x7fff001fed9f = t583;
    *(uint8_t*)0x7fff001fed9e = t584;
    *(uint8_t*)0x7fff001fed9d = t585;
    *(uint8_t*)0x7fff001fed9c = t586;
    *(uint8_t*)0x7fff001fed9b = t587;
    *(uint8_t*)0x7fff001fed9a = t588;
    *(uint8_t*)0x7fff001fed99 = t589;
    *(uint64_t*)0x7fff001fed98 = v5774;

    // 0x140d09acd: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed97 = t590;
    *(uint8_t*)0x7fff001fed96 = t591;
    *(uint8_t*)0x7fff001fed95 = t592;
    *(uint8_t*)0x7fff001fed94 = t593;
    *(uint8_t*)0x7fff001fed93 = t594;
    *(uint8_t*)0x7fff001fed92 = t595;
    *(uint8_t*)0x7fff001fed91 = t596;
    *(uint64_t*)0x7fff001fed90 = v6014;

    // 0x140d09ad8: mov qword ptr [r13], rdx
    *(uint8_t*)0x7fff001fee47 = t590;
    *(uint8_t*)0x7fff001fee46 = t591;
    *(uint8_t*)0x7fff001fee45 = t592;
    *(uint8_t*)0x7fff001fee44 = t593;
    *(uint8_t*)0x7fff001fee43 = t594;
    *(uint8_t*)0x7fff001fee42 = t595;
    *(uint8_t*)0x7fff001fee41 = t596;
    *(uint64_t*)0x7fff001fee40 = v6014;

    // 0x140d09adc: mov qword ptr [r13 + 8], r10
    *(uint8_t*)0x7fff001fee4f = t597;
    *(uint8_t*)0x7fff001fee4e = t598;
    *(uint8_t*)0x7fff001fee4d = t599;
    *(uint8_t*)0x7fff001fee4c = t600;
    *(uint8_t*)0x7fff001fee4b = t601;
    *(uint8_t*)0x7fff001fee4a = t602;
    *(uint8_t*)0x7fff001fee49 = t603;
    *(uint64_t*)0x7fff001fee48 = v5996;

    // 0x140d09b11: mov qword ptr [rbp - 0x90], rsi
    *(uint8_t*)0x7fff001feda7 = t604;
    *(uint8_t*)0x7fff001feda6 = t605;
    *(uint8_t*)0x7fff001feda5 = t606;
    *(uint8_t*)0x7fff001feda4 = t607;
    *(uint8_t*)0x7fff001feda3 = t608;
    *(uint8_t*)0x7fff001feda2 = t609;
    *(uint8_t*)0x7fff001feda1 = t610;
    *(uint64_t*)0x7fff001feda0 = v6092;

    // 0x140d09b94: mov qword ptr [r13 + 0x30], r10
    *(uint8_t*)0x7fff001fee77 = t611;
    *(uint8_t*)0x7fff001fee76 = t612;
    *(uint8_t*)0x7fff001fee75 = t613;
    *(uint8_t*)0x7fff001fee74 = t614;
    *(uint8_t*)0x7fff001fee73 = t615;
    *(uint8_t*)0x7fff001fee72 = t616;
    *(uint8_t*)0x7fff001fee71 = t617;
    *(uint64_t*)0x7fff001fee70 = v6259;

    // 0x140d09bd7: mov qword ptr [rbp - 0x28], rsi
    *(uint8_t*)0x7fff001fee0f = t618;
    *(uint8_t*)0x7fff001fee0e = t619;
    *(uint8_t*)0x7fff001fee0d = t620;
    *(uint8_t*)0x7fff001fee0c = t621;
    *(uint8_t*)0x7fff001fee0b = t622;
    *(uint8_t*)0x7fff001fee0a = t623;
    *(uint8_t*)0x7fff001fee09 = t624;
    *(uint64_t*)0x7fff001fee08 = v6321;

    // 0x140d09c02: mov qword ptr [rbp - 0x40], rdi
    *(uint8_t*)0x7fff001fedf7 = t625;
    *(uint8_t*)0x7fff001fedf6 = t626;
    *(uint8_t*)0x7fff001fedf5 = t627;
    *(uint8_t*)0x7fff001fedf4 = t628;
    *(uint8_t*)0x7fff001fedf3 = t629;
    *(uint8_t*)0x7fff001fedf2 = t630;
    *(uint8_t*)0x7fff001fedf1 = t631;
    *(uint64_t*)0x7fff001fedf0 = v6364;

    // 0x140d09c38: mov qword ptr [r12 + 0x48], rdx
    *(uint8_t*)0x7fff001fee8f = t632;
    *(uint8_t*)0x7fff001fee8e = t633;
    *(uint8_t*)0x7fff001fee8d = t634;
    *(uint8_t*)0x7fff001fee8c = t635;
    *(uint8_t*)0x7fff001fee8b = t636;
    *(uint8_t*)0x7fff001fee8a = t637;
    *(uint8_t*)0x7fff001fee89 = t638;
    *(uint64_t*)0x7fff001fee88 = v6436;

    // 0x140d09cab: mov qword ptr [r12 + 0x50], r8
    *(uint8_t*)0x7fff001fee97 = t639;
    *(uint8_t*)0x7fff001fee96 = t640;
    *(uint8_t*)0x7fff001fee95 = t641;
    *(uint8_t*)0x7fff001fee94 = t642;
    *(uint8_t*)0x7fff001fee93 = t643;
    *(uint8_t*)0x7fff001fee92 = t644;
    *(uint8_t*)0x7fff001fee91 = t645;
    *(uint64_t*)0x7fff001fee90 = v6605;

    // 0x140d09cc5: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v6628;

    // 0x140d09d7c: mov qword ptr [rbp - 0x30], r8
    *(uint8_t*)0x7fff001fee07 = t646;
    *(uint8_t*)0x7fff001fee06 = t647;
    *(uint8_t*)0x7fff001fee05 = t648;
    *(uint8_t*)0x7fff001fee04 = t649;
    *(uint8_t*)0x7fff001fee03 = t650;
    *(uint8_t*)0x7fff001fee02 = t651;
    *(uint8_t*)0x7fff001fee01 = t652;
    *(uint64_t*)0x7fff001fee00 = v6783;

    // 0x140d09d97: mov qword ptr [rbp - 8], r8
    *(uint8_t*)0x7fff001fee2f = t653;
    *(uint8_t*)0x7fff001fee2e = t654;
    *(uint8_t*)0x7fff001fee2d = t655;
    *(uint8_t*)0x7fff001fee2c = t656;
    *(uint8_t*)0x7fff001fee2b = t657;
    *(uint8_t*)0x7fff001fee2a = t658;
    *(uint8_t*)0x7fff001fee29 = t659;
    *(uint64_t*)0x7fff001fee28 = v6810;

    // 0x140d09da9: mov qword ptr [rbp - 0x10], r8
    *(uint8_t*)0x7fff001fee27 = t660;
    *(uint8_t*)0x7fff001fee26 = t661;
    *(uint8_t*)0x7fff001fee25 = t662;
    *(uint8_t*)0x7fff001fee24 = t663;
    *(uint8_t*)0x7fff001fee23 = t664;
    *(uint8_t*)0x7fff001fee22 = t665;
    *(uint8_t*)0x7fff001fee21 = t666;
    *(uint64_t*)0x7fff001fee20 = v6831;

    // 0x140d09dca: mov qword ptr [rbp - 0x18], r11
    *(uint8_t*)0x7fff001fee1f = t667;
    *(uint8_t*)0x7fff001fee1e = t668;
    *(uint8_t*)0x7fff001fee1d = t669;
    *(uint8_t*)0x7fff001fee1c = t670;
    *(uint8_t*)0x7fff001fee1b = t671;
    *(uint8_t*)0x7fff001fee1a = t672;
    *(uint8_t*)0x7fff001fee19 = t673;
    *(uint64_t*)0x7fff001fee18 = v6884;

    // 0x140d09df3: mov qword ptr [rbp - 0x28], r12
    *(uint8_t*)0x7fff001fee0f = t674;
    *(uint8_t*)0x7fff001fee0e = t675;
    *(uint8_t*)0x7fff001fee0d = t676;
    *(uint8_t*)0x7fff001fee0c = t677;
    *(uint8_t*)0x7fff001fee0b = t678;
    *(uint8_t*)0x7fff001fee0a = t679;
    *(uint8_t*)0x7fff001fee09 = t680;
    *(uint64_t*)0x7fff001fee08 = v6862;

    // 0x140d09e18: mov qword ptr [rbp - 0x20], r11
    *(uint8_t*)0x7fff001fee17 = t681;
    *(uint8_t*)0x7fff001fee16 = t682;
    *(uint8_t*)0x7fff001fee15 = t683;
    *(uint8_t*)0x7fff001fee14 = t684;
    *(uint8_t*)0x7fff001fee13 = t685;
    *(uint8_t*)0x7fff001fee12 = t686;
    *(uint8_t*)0x7fff001fee11 = t687;
    *(uint64_t*)0x7fff001fee10 = v7002;

    // 0x140d09e71: mov qword ptr [rbp - 8], r12
    *(uint64_t*)0x7fff001fee28 = v7119;

    // 0x140d09e97: mov qword ptr [r12 + 0xf0], r9
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v7183;

    // 0x140d09ea6: mov qword ptr [r12 + 0x120], rsi
    *(uint8_t*)0x7fff001fef67 = t688;
    *(uint8_t*)0x7fff001fef66 = t689;
    *(uint8_t*)0x7fff001fef65 = t690;
    *(uint8_t*)0x7fff001fef64 = t691;
    *(uint8_t*)0x7fff001fef63 = t692;
    *(uint8_t*)0x7fff001fef62 = t693;
    *(uint8_t*)0x7fff001fef61 = t694;
    *(uint64_t*)0x7fff001fef60 = v7204;

    // 0x140d09ec5: mov qword ptr [r12 + 0x170], r10
    *(uint8_t*)0x7fff001fefb7 = t695;
    *(uint8_t*)0x7fff001fefb6 = t696;
    *(uint8_t*)0x7fff001fefb5 = t697;
    *(uint8_t*)0x7fff001fefb4 = t698;
    *(uint8_t*)0x7fff001fefb3 = t699;
    *(uint8_t*)0x7fff001fefb2 = t700;
    *(uint8_t*)0x7fff001fefb1 = t701;
    *(uint64_t*)0x7fff001fefb0 = v7253;

    // 0x140d09ee6: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t702;
    *(uint8_t*)0x7fff001fefde = t703;
    *(uint8_t*)0x7fff001fefdd = t704;
    *(uint8_t*)0x7fff001fefdc = t705;
    *(uint8_t*)0x7fff001fefdb = t706;
    *(uint8_t*)0x7fff001fefda = t707;
    *(uint8_t*)0x7fff001fefd9 = t708;
    *(uint64_t*)0x7fff001fefd8 = v7292;

    // 0x140d09ef5: mov qword ptr [r12 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v7311;

    // 0x1403cd6e8: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3c;
    *(uint8_t*)0x7fff001fee39 = 0xd6;
    *(uint64_t*)0x7fff001fee38 = 0x1403cd6ed;

    // 0x1403cd6f5: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3c;
    *(uint8_t*)0x7fff001feff9 = 0xd6;
    *(uint64_t*)0x7fff001feff8 = 0x1403cd6f9;

    // 0x14001abe8: push r15
    *(uint8_t*)0x7fff001feff7 = t709;
    *(uint8_t*)0x7fff001feff6 = t710;
    *(uint8_t*)0x7fff001feff5 = t711;
    *(uint8_t*)0x7fff001feff4 = t712;
    *(uint8_t*)0x7fff001feff3 = t713;
    *(uint8_t*)0x7fff001feff2 = t714;
    *(uint8_t*)0x7fff001feff1 = t715;
    *(uint64_t*)0x7fff001feff0 = v7460;

    // 0x14001abea: push r14
    *(uint8_t*)0x7fff001fefef = t716;
    *(uint8_t*)0x7fff001fefee = t717;
    *(uint8_t*)0x7fff001fefed = t718;
    *(uint8_t*)0x7fff001fefec = t719;
    *(uint8_t*)0x7fff001fefeb = t720;
    *(uint8_t*)0x7fff001fefea = t721;
    *(uint8_t*)0x7fff001fefe9 = t722;
    *(uint64_t*)0x7fff001fefe8 = v7436;

    // 0x14001abec: push r13
    *(uint8_t*)0x7fff001fefe7 = t723;
    *(uint8_t*)0x7fff001fefe6 = t724;
    *(uint8_t*)0x7fff001fefe5 = t725;
    *(uint8_t*)0x7fff001fefe4 = t726;
    *(uint8_t*)0x7fff001fefe3 = t727;
    *(uint8_t*)0x7fff001fefe2 = t728;
    *(uint8_t*)0x7fff001fefe1 = t729;
    *(uint64_t*)0x7fff001fefe0 = v7458;

    // 0x14001abee: push r12
    *(uint8_t*)0x7fff001fefdf = t730;
    *(uint8_t*)0x7fff001fefde = t731;
    *(uint8_t*)0x7fff001fefdd = t732;
    *(uint8_t*)0x7fff001fefdc = t733;
    *(uint8_t*)0x7fff001fefdb = t734;
    *(uint8_t*)0x7fff001fefda = t735;
    *(uint8_t*)0x7fff001fefd9 = t736;
    *(uint64_t*)0x7fff001fefd8 = v7434;

    // 0x14001abf0: push rsi
    *(uint8_t*)0x7fff001fefd7 = t737;
    *(uint8_t*)0x7fff001fefd6 = t738;
    *(uint8_t*)0x7fff001fefd5 = t739;
    *(uint8_t*)0x7fff001fefd4 = t740;
    *(uint8_t*)0x7fff001fefd3 = t741;
    *(uint8_t*)0x7fff001fefd2 = t742;
    *(uint8_t*)0x7fff001fefd1 = t743;
    *(uint64_t*)0x7fff001fefd0 = v7444;

    // 0x14001abf1: push rdi
    *(uint8_t*)0x7fff001fefcf = t744;
    *(uint8_t*)0x7fff001fefce = t745;
    *(uint8_t*)0x7fff001fefcd = t746;
    *(uint8_t*)0x7fff001fefcc = t747;
    *(uint8_t*)0x7fff001fefcb = t748;
    *(uint8_t*)0x7fff001fefca = t749;
    *(uint8_t*)0x7fff001fefc9 = t750;
    *(uint64_t*)0x7fff001fefc8 = v7476;

    // 0x14001abf2: push rbx
    *(uint8_t*)0x7fff001fefc7 = t751;
    *(uint8_t*)0x7fff001fefc6 = t752;
    *(uint8_t*)0x7fff001fefc5 = t753;
    *(uint8_t*)0x7fff001fefc4 = t754;
    *(uint8_t*)0x7fff001fefc3 = t755;
    *(uint8_t*)0x7fff001fefc2 = t756;
    *(uint8_t*)0x7fff001fefc1 = t757;
    *(uint64_t*)0x7fff001fefc0 = v7474;

    // 0x14001abfa: movdqa xmmword ptr [rsp + 0x110], xmm10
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

    // 0x14001ac04: movdqa xmmword ptr [rsp + 0x100], xmm9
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

    // 0x14001ac0e: movdqa xmmword ptr [rsp + 0xf0], xmm8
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

    // 0x14001ac18: movdqa xmmword ptr [rsp + 0xe0], xmm7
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

    // 0x14001ac21: movdqa xmmword ptr [rsp + 0xd0], xmm6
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

    // 0x14001ac8e: call 0x14027c200
    *(uint8_t*)0x7fff001fee9f = 0x0;
    *(uint8_t*)0x7fff001fee9e = 0x0;
    *(uint8_t*)0x7fff001fee9d = 0x0;
    *(uint8_t*)0x7fff001fee9c = 0x1;
    *(uint8_t*)0x7fff001fee9b = 0x40;
    *(uint8_t*)0x7fff001fee9a = 0x1;
    *(uint8_t*)0x7fff001fee99 = 0xac;
    *(uint64_t*)0x7fff001fee98 = 0x14001ac93;

    // 0x14027c21c: cmp r8, 0x40
    *(bytes<0>*)<sym> = t758;

    // 0x14027c222: test byte ptr [rip + 0xab017], 2
    *(bytes<0>*)<sym> = 0x2;

    // 0x14027c22b: cmp r8, 0x320
    *(bytes<0>*)<sym> = t759;

    // 0x14027c340: push rdi
    *(uint8_t*)0x7fff001fee97 = t760;
    *(uint8_t*)0x7fff001fee96 = t761;
    *(uint8_t*)0x7fff001fee95 = t762;
    *(uint8_t*)0x7fff001fee94 = t763;
    *(uint8_t*)0x7fff001fee93 = t764;
    *(uint8_t*)0x7fff001fee92 = t765;
    *(uint8_t*)0x7fff001fee91 = t766;
    *(uint64_t*)0x7fff001fee90 = v7693;

    // 0x14027c341: test byte ptr [rip + 0xaaef8], 1
    *(bytes<0>*)<sym> = 0x0;

    // 0x14027c37c: call 0x14027c3c0
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x0;
    *(uint8_t*)0x7fff001fee8c = 0x1;
    *(uint8_t*)0x7fff001fee8b = 0x40;
    *(uint8_t*)0x7fff001fee8a = 0x27;
    *(uint8_t*)0x7fff001fee89 = 0xc3;
    *(uint64_t*)0x7fff001fee88 = 0x14027c381;

    // 0x14027c3c0: push r9
    *(uint8_t*)0x7fff001fee87 = 0x1;
    *(uint8_t*)0x7fff001fee86 = 0x1;
    *(uint8_t*)0x7fff001fee85 = 0x1;
    *(uint8_t*)0x7fff001fee84 = 0x1;
    *(uint8_t*)0x7fff001fee83 = 0x1;
    *(uint8_t*)0x7fff001fee82 = 0x1;
    *(uint8_t*)0x7fff001fee81 = 0x1;
    *(uint64_t*)0x7fff001fee80 = v7795;

    // 0x14027c3c2: push r8
    *(uint8_t*)0x7fff001fee7f = t767;
    *(uint8_t*)0x7fff001fee7e = t768;
    *(uint8_t*)0x7fff001fee7d = t769;
    *(uint8_t*)0x7fff001fee7c = t770;
    *(uint8_t*)0x7fff001fee7b = t771;
    *(uint8_t*)0x7fff001fee7a = t772;
    *(uint8_t*)0x7fff001fee79 = t773;
    *(uint64_t*)0x7fff001fee78 = v7754;

    // 0x14027c3c4: push rdx
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x0;
    *(uint8_t*)0x7fff001fee74 = 0x0;
    *(uint8_t*)0x7fff001fee73 = 0x0;
    *(uint8_t*)0x7fff001fee72 = 0x0;
    *(uint8_t*)0x7fff001fee71 = 0x0;
    *(uint64_t*)0x7fff001fee70 = v7797;

    // 0x14027c3c5: push rcx
    *(uint8_t*)0x7fff001fee6f = 0x0;
    *(uint8_t*)0x7fff001fee6e = 0x0;
    *(uint8_t*)0x7fff001fee6d = 0x7f;
    *(uint8_t*)0x7fff001fee6c = 0xff;
    *(uint8_t*)0x7fff001fee6b = 0x0;
    *(uint8_t*)0x7fff001fee6a = 0x1f;
    *(uint8_t*)0x7fff001fee69 = 0xee;
    *(uint64_t*)0x7fff001fee68 = v7770;

    // 0x14027c3c6: push rax
    *(uint8_t*)0x7fff001fee67 = 0x0;
    *(uint8_t*)0x7fff001fee66 = 0x0;
    *(uint8_t*)0x7fff001fee65 = 0x7f;
    *(uint8_t*)0x7fff001fee64 = 0xff;
    *(uint8_t*)0x7fff001fee63 = 0x0;
    *(uint8_t*)0x7fff001fee62 = 0x1f;
    *(uint8_t*)0x7fff001fee61 = 0xee;
    *(uint64_t*)0x7fff001fee60 = v7791;

    // 0x14027c3cb: movaps xmmword ptr [rsp + 0x20], xmm0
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

    // 0x14027c3d0: call 0x140272010
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x1;
    *(uint8_t*)0x7fff001fee2b = 0x40;
    *(uint8_t*)0x7fff001fee2a = 0x27;
    *(uint8_t*)0x7fff001fee29 = 0xc3;
    *(uint64_t*)0x7fff001fee28 = 0x14027c3d5;

    // 0x140272010: push rbx
    *(uint8_t*)0x7fff001fee27 = t774;
    *(uint8_t*)0x7fff001fee26 = t775;
    *(uint8_t*)0x7fff001fee25 = t776;
    *(uint8_t*)0x7fff001fee24 = t777;
    *(uint8_t*)0x7fff001fee23 = t778;
    *(uint8_t*)0x7fff001fee22 = t779;
    *(uint8_t*)0x7fff001fee21 = t780;
    *(uint64_t*)0x7fff001fee20 = v7691;

    // 0x14027202b: mov dword ptr [rsp], eax
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x3;
    *(uint8_t*)0x7fff001fee11 = 0x6;
    *(uint32_t*)0x7fff001fee10 = 0x306a9;

    // 0x14027202e: mov dword ptr [rsp + 4], ebx
    *(uint8_t*)0x7fff001fee17 = 0x2;
    *(uint8_t*)0x7fff001fee16 = 0x10;
    *(uint8_t*)0x7fff001fee15 = 0x8;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint32_t*)0x7fff001fee14 = 0x2100800;

    // 0x140272032: mov dword ptr [rsp + 8], ecx
    *(uint8_t*)0x7fff001fee1b = 0x7f;
    *(uint8_t*)0x7fff001fee1a = 0xba;
    *(uint8_t*)0x7fff001fee19 = 0xe3;
    *(uint32_t*)0x7fff001fee18 = 0x7fbae3ff;

    // 0x140272036: mov dword ptr [rsp + 0xc], edx
    *(uint8_t*)0x7fff001fee1f = 0xbf;
    *(uint8_t*)0x7fff001fee1e = 0xeb;
    *(uint8_t*)0x7fff001fee1d = 0xfb;
    *(uint8_t*)0x7fff001fee1c = 0xff;
    *(uint32_t*)0x7fff001fee1c = 0xbfebfbff;
```
