# Devirtualized pseudocode — chain bdll_1803eafdb

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803eafdb` |
| seed | `0x2107fff860659e3f` |
| insns_emulated | `3800` |
| expected_insns | `1073` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xc81c892fb47dd748` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1057 |
| raw mem_writes | 6566 |
| stmts after lifting | 2477 |
| constant-only writes before fold | 1206 |
| constant-only writes after fold  | 1206 |
| byte-stores coalesced | 134 |
| stmts killed by DCE | 650 |
| CSE duplicate RHS avoided | 62 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.60 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fef98
   rip = 0xc81c892fb47dd74a
```

## CSE common sub-expressions

```
    t1 = concat(extract<63:8>(v2055), 0x1)
    t2 = (v2922 - v2920)
    t3 = (v2932 - v2800)
    t4 = (v2934 - v2855)
    t5 = (v2950 + v2942)
    t6 = (v2800 + v2920)
    t7 = (v2964 + v2855)
    t8 = (v2982 ^ v2980)
    t9 = (v2984 * v2980)
   t10 = (v2995 >> 0x3c)
   t11 = (v3004 >> 0x20)
   t12 = (v3006 >> (zext<64>(extract<7:0>(v2997)) & 0x3f))
   t13 = (v3013 ^ v2991)
   t14 = (v3028 * v2980)
   t15 = (v3041 ^ v3039)
   t16 = (v3043 * v3039)
   t17 = (v3054 >> 0x3c)
   t18 = (v3063 >> 0x20)
   t19 = (v3065 >> (zext<64>(extract<7:0>(v3056)) & 0x3f))
   t20 = (v3072 ^ v3050)
   t21 = (v3079 * v3039)
   t22 = (v3086 ^ v3035)
   t23 = (v3099 ^ v3090)
   t24 = (v3110 ^ v3108)
   t25 = (v3125 * v3108)
   t26 = (v3136 >> 0x3c)
   t27 = (v3145 >> 0x20)
   t28 = (v3147 >> (zext<64>(extract<7:0>(v3138)) & 0x3f))
   t29 = (v3154 ^ v3132)
   t30 = (v3161 * v3108)
   t31 = (v3168 ^ v3097)
   t32 = (v3190 ^ v3172)
   t33 = (v3192 | v3101)
   t34 = concat(0x0, ((v3211 == 1) ? 0x1 : 0x0))
   t35 = (v3217 ^ v3215)
   t36 = (v3219 * v3215)
   t37 = (v3230 >> 0x3c)
   t38 = (v3239 >> 0x20)
   t39 = (v3241 >> (zext<64>(extract<7:0>(v3232)) & 0x3f))
   t40 = (v3248 ^ v3226)
   t41 = (v3255 * v3215)
   t42 = (v3262 ^ v3097)
   t43 = concat(0x0, ((v3281 == 1) ? 0x1 : 0x0))
   t44 = zext<?>(v3289)
   t45 = (v3308 * v3290)
   t46 = (v3310 + v2234)
   t47 = zext<?>(v3491)
   t48 = (v3519 - v3512)
   t49 = (v3529 + v3521)
   t50 = (v3512 + v2920)
   t51 = (v3543 + v3539)
   t52 = (v3624 - v3578)
   t53 = (v3634 + v3626)
   t54 = zext<?>(v3644)
   t55 = concat(extract<63:8>(v3645), 0x1)
   t56 = (v3578 + v2920)
   t57 = (v3673 + v3656)
   t58 = (v3752 - v3745)
   t59 = (v3762 + v3754)
   t60 = (v3745 + v2920)
   t61 = (v3776 + v3772)
   t62 = (v3833 + v3411)
   t63 = (v3835 + v3826)
   t64 = (v3843 ^ v3816)
   t65 = (v3784 - v3880)
   t66 = (v3873 + v3882)
   t67 = (v3898 + v3890)
   t68 = (v3938 ^ v3450)
   t69 = (v3946 * v3919)
   t70 = (v3953 + v3959)
   t71 = -(v3966)
   t72 = (v3984 + v3976)
   t73 = (v3994 + v3966)
   t74 = (v4065 + v3882)
   t75 = (v4080 + v4072)
   t76 = (v4260 + v3882)
   t77 = (v4275 + v4267)
   t78 = (v4291 + v3882)
   t79 = (v4314 + v4306)
   t80 = (v4407 - v4400)
   t81 = (v4417 + v4409)
   t82 = (v4400 + v4433)
   t83 = (v4435 + v4429)
   t84 = (v4477 + v3882)
   t85 = (v4492 + v4484)
   t86 = (v4508 + v3882)
   t87 = (v4531 + v4523)
   t88 = (v4553 + v4211)
   t89 = (v4595 - v4588)
   t90 = (v4605 + v4597)
   t91 = (v4588 + v4433)
   t92 = (v4619 + v4615)
   t93 = (v2924 - v4658)
   t94 = (v4673 + v4665)
   t95 = (v4658 + v4433)
   t96 = (v4687 + v4683)
   t97 = (v4726 + v3882)
   t98 = (v4741 + v4733)
   t99 = (v4759 + v3882)
  t100 = (v4766 - v4753)
  t101 = (v4782 + v4774)
  t102 = (v4814 + v3882)
  t103 = (v4833 - v4753)
  t104 = (v4753 + v3880)
  t105 = (v4896 + v3882)
  t106 = (v4911 + v4903)
  t107 = (v4957 + v3882)
  t108 = (v4972 + v4964)
  t109 = (v4988 + v3882)
  t110 = (v5011 + v5003)
  t111 = (v5085 + v3882)
  t112 = (v5100 + v5092)
  t113 = (v5112 + v3882)
  t114 = (v5127 + v5119)
  t115 = (v5186 & v5188)
  t116 = (v5190 + v5190)
  t117 = (v5205 - v5197)
  t118 = (v5228 >> 0x22)
  t119 = (v5237 >> 0x21)
  t120 = zext<?>(v5246)
  t121 = zext<?>(v5254)
  t122 = (v5215 + v5301)
  t123 = (v5303 & v5305)
  t124 = (v5188 + v5301)
  t125 = (v5325 & v5305)
  t126 = zext<?>(v5342)
  t127 = zext<?>(v5368)
  t128 = zext<?>(v5388)
  t129 = (v5389 << 0x22)
  t130 = (v5402 | v5307)
  t131 = (v5409 >> 0x6)
  t132 = (v5416 - v5423)
  t133 = (v5447 ^ v5445)
  t134 = (v5449 * v5445)
  t135 = (v5460 >> 0x3c)
  t136 = (v5469 >> 0x20)
  t137 = (v5471 >> (zext<64>(extract<7:0>(v5462)) & 0x3f))
  t138 = (v5478 ^ v5456)
  t139 = (v5494 ^ v5492)
  t140 = (v5496 * v5492)
  t141 = (v5507 >> 0x3c)
  t142 = (v5516 >> 0x20)
  t143 = (v5518 >> (zext<64>(extract<7:0>(v5509)) & 0x3f))
  t144 = (v5485 * v5445)
  t145 = (v5532 ^ v3097)
  t146 = (v5525 ^ v5503)
  t147 = (v5556 * v5492)
  t148 = (v5569 ^ v5567)
  t149 = (v5571 * v5567)
  t150 = (v5582 >> 0x3c)
  t151 = (v5591 >> 0x20)
  t152 = (v5593 >> (zext<64>(extract<7:0>(v5584)) & 0x3f))
  t153 = (v5600 ^ v5578)
  t154 = (v5607 * v5567)
  t155 = (v5614 ^ v5563)
  t156 = (v5627 ^ v5625)
  t157 = (v5629 * v5625)
  t158 = (v5640 >> 0x3c)
  t159 = (v5649 >> 0x20)
  t160 = (v5651 >> (zext<64>(extract<7:0>(v5642)) & 0x3f))
  t161 = (v5665 ^ v5618)
  t162 = (v5658 ^ v5636)
  t163 = (v5674 * v5625)
  t164 = (v5681 ^ v5563)
  t165 = (v5692 ^ v5685)
  t166 = (v5694 | v5667)
  t167 = (v5710 ^ v5708)
  t168 = (v5712 * v5708)
  t169 = (v5723 >> 0x3c)
  t170 = (v5732 >> 0x20)
  t171 = (v5734 >> (zext<64>(extract<7:0>(v5725)) & 0x3f))
  t172 = (v5741 ^ v5719)
  t173 = (v5748 * v5708)
  t174 = (v5755 ^ v5563)
  t175 = (v5766 ^ v5759)
  t176 = (v5775 + v5543)
  t177 = (v5777 * v3290)
  t178 = (v5811 - v5785)
  t179 = (v5768 | v5701)
  t180 = concat(0x0, ((v5837 == 1) ? 0x1 : 0x0))
  t181 = (v5847 ^ v5845)
  t182 = (v5849 * v5845)
  t183 = (v5860 >> 0x3c)
  t184 = (v5869 >> 0x20)
  t185 = (v5871 >> (zext<64>(extract<7:0>(v5862)) & 0x3f))
  t186 = zext<?>(v5896)
  t187 = (v5878 ^ v5856)
  t188 = (v5915 * v5845)
  t189 = (v5922 ^ v5563)
  t190 = (v5821 + v5785)
  t191 = (v5926 - v5933)
  t192 = (v5949 + v5941)
  t193 = (v5951 * v5897)
  t194 = (v5959 + v5933)
  t195 = (v6171 - v5971)
  t196 = (v6385 - v5971)
  t197 = (v6410 + v6402)
  t198 = (v6424 ^ v6420)
  t199 = (v6426 * v6420)
  t200 = (v6437 >> 0x3c)
  t201 = (v6446 >> 0x20)
  t202 = (v6448 >> (zext<64>(extract<7:0>(v6439)) & 0x3f))
  t203 = (v6464 ^ v6462)
  t204 = (v6466 * v6462)
  t205 = (v6477 >> 0x3c)
  t206 = (v6486 >> 0x20)
  t207 = (v6488 >> (zext<64>(extract<7:0>(v6479)) & 0x3f))
  t208 = (v6455 ^ v6433)
  t209 = (v6502 * v6420)
  t210 = (v6495 ^ v6473)
  t211 = (v6513 * v6462)
  t212 = (v6509 ^ v6520)
  t213 = (v6531 ^ v6524)
  t214 = (v6542 ^ v6540)
  t215 = (v6544 * v6540)
  t216 = (v6555 >> 0x3c)
  t217 = (v6564 >> 0x20)
  t218 = (v6566 >> (zext<64>(extract<7:0>(v6557)) & 0x3f))
  t219 = (v6573 ^ v6551)
  t220 = (v6580 * v6540)
  t221 = (v6587 ^ v6520)
  t222 = (v6598 ^ v6591)
  t223 = (v6609 ^ v6607)
  t224 = (v6611 * v6607)
  t225 = (v6622 >> 0x3c)
  t226 = (v6631 >> 0x20)
  t227 = (v6633 >> (zext<64>(extract<7:0>(v6624)) & 0x3f))
  t228 = (v6600 | v6533)
  t229 = (v6640 ^ v6618)
  t230 = (v6654 * v6607)
  t231 = (v6661 ^ v6520)
  t232 = (v6672 ^ v6665)
  t233 = (v6719 - v6711)
  t234 = (v6674 | v6647)
  t235 = concat(0x0, ((v6758 == 1) ? 0x1 : 0x0))
  t236 = (v6422 ^ v6762)
  t237 = (v6764 * v6762)
  t238 = (v6775 >> 0x3c)
  t239 = (v6784 >> 0x20)
  t240 = (v6786 >> (zext<64>(extract<7:0>(v6777)) & 0x3f))
  t241 = (v6793 ^ v6771)
  t242 = (v6807 * v6762)
  t243 = (v6814 ^ v6520)
  t244 = (v6836 - v6400)
  t245 = (v6870 + v6862)
  t246 = (v6711 + v3346)
  t247 = (v6896 + v6888)
  t248 = (v6960 + v6953)
  t249 = (v6964 - v6962)
  t250 = (v6966 + v6974)
  t251 = (v6976 * v6978)
  t252 = (v6953 + v6980)
  t253 = (v6986 - v6993)
  t254 = (v7009 | v5793)
  t255 = (v6966 + v7018)
  t256 = (v7020 - v6980)
  t257 = (v7022 * v7011)
  t258 = (v7001 - v7030)
  t259 = (v7042 + v7034)
  t260 = (v7058 - v6962)
  t261 = (v7065 - v6980)
  t262 = (v7073 - v7030)
  t263 = (v7097 + v7089)
  t264 = (v7107 * v6974)
  t265 = (v7109 + v6966)
  t266 = (v7113 - v6980)
  t267 = (v6980 + v6962)
  t268 = (v7121 - v7030)
  t269 = (v7129 + v7030)
  t270 = (v7189 + v7181)
  t271 = (v7222 - v7220)
  t272 = (v7243 * v7224)
  t273 = (v7245 + v7220)
  t274 = (v7213 - v7249)
  t275 = (v7259 + v7251)
  t276 = (v7261 * v7011)
  t277 = (v7273 & v7275)
  t278 = (v7277 + v7277)
  t279 = (v7275 + v7292)
  t280 = (v7294 - v7284)
  t281 = concat(extract<63:8>(v6978), 0xb6)
  t282 = (v7296 & v7379)
  t283 = (v7390 >> 0x25)
  t284 = (v7388 >> 0x24)
  t285 = zext<?>(v7406)
  t286 = zext<?>(v7422)
  t287 = (v7298 & v7379)
  t288 = zext<?>(v7446)
  t289 = zext<?>(v7455)
  t290 = (v7456 << 0x25)
  t291 = (v7464 | v7431)
  t292 = (v7478 + v5207)
  t293 = (v7488 - v7249)
  t294 = (v7490 - v7269)
  t295 = (v7249 + v7269)
  t296 = (v7480 & v7520)
  t297 = concat(0x0, ((v7542 == 0) ? 0x1 : 0x0))
  t298 = zext<?>(v7546)
  t299 = zext<?>(v7557)
  t300 = zext<?>(v7575)
  t301 = (v7565 - v7249)
  t302 = zext<?>(v7592)
  t303 = (v7593 << 0x22)
  t304 = (v7584 + v7601)
  t305 = (v7608 - v7269)
  t306 = (v7269 + v7245)
  t307 = (v7632 - v7624)
  t308 = (v7703 * v7705)
  t309 = (v7723 + v3411)
  t310 = concat(extract<63:8>(v7662), 0x1)
  t311 = zext<?>(v7735)
  t312 = concat(extract<63:8>(v7736), 0xb7)
  t313 = concat(extract<63:8>(v7203), 0x1)
  t314 = (v7840 * v3290)
  t315 = (v7846 + v7842)
  t316 = (v7842 - v7856)
  t317 = (v7868 + v7860)
  t318 = (v7870 * v5897)
  t319 = (v7860 - v7878)
  t320 = (v7890 + v7882)
  t321 = (v7926 + v7918)
  t322 = (v7972 + v4174)
  t323 = (v7997 - v7995)
  t324 = (v7999 - v4794)
  t325 = (v8015 + v8007)
  t326 = (v8029 + v7995)
  t327 = (v8031 + v8025)
  t328 = (v8058 - v7471)
  t329 = (v8068 + v7471)
  t330 = (v8177 - v8175)
  t331 = (v8187 + v8179)
  t332 = (v8175 + v3346)
  t333 = (v8207 + v8205)
  t334 = (v8248 + v8240)
  t335 = (v7856 + v3327)
  t336 = (v8262 + v7878)
  t337 = (v8302 + v8294)
  t338 = (v8304 + v6912)
  t339 = (v8512 * v8510)
  t340 = (v8518 >> 0x20)
  t341 = (v8527 >> 0x3c)
  t342 = (v8520 >> (zext<64>(extract<7:0>(v8529)) & 0x3f))
  t343 = (v8536 ^ v8514)
  t344 = (v8543 * v8510)
  t345 = (v8550 ^ v8508)
  t346 = (v8561 * v8554)
  t347 = -(v8563)
  t348 = (v8579 * v8554)
  t349 = -(v8581)
  t350 = (v8597 * v8554)
  t351 = -(v8599)
  t352 = (v8615 * v8554)
  t353 = -(v8617)
  t354 = (v8633 * v8554)
  t355 = (v8639 ^ v8508)
  t356 = (v8641 ^ v8635)
  t357 = (v8655 * v8554)
  t358 = (v8661 - v8657)
  t359 = extract<63:56>(v2059)
  t360 = extract<55:48>(v2059)
  t361 = extract<47:40>(v2059)
  t362 = extract<39:32>(v2059)
  t363 = extract<31:24>(v2059)
  t364 = extract<23:16>(v2059)
  t365 = extract<15:8>(v2059)
  t366 = extract<63:56>(v2050)
  t367 = extract<55:48>(v2050)
  t368 = extract<47:40>(v2050)
  t369 = extract<39:32>(v2050)
  t370 = extract<31:24>(v2050)
  t371 = extract<23:16>(v2050)
  t372 = extract<15:8>(v2050)
  t373 = extract<63:56>(v2056)
  t374 = extract<55:48>(v2056)
  t375 = extract<47:40>(v2056)
  t376 = extract<39:32>(v2056)
  t377 = extract<31:24>(v2056)
  t378 = extract<23:16>(v2056)
  t379 = extract<15:8>(v2056)
  t380 = extract<63:56>(v2048)
  t381 = extract<55:48>(v2048)
  t382 = extract<47:40>(v2048)
  t383 = extract<39:32>(v2048)
  t384 = extract<31:24>(v2048)
  t385 = extract<23:16>(v2048)
  t386 = extract<15:8>(v2048)
  t387 = extract<63:56>(v2049)
  t388 = extract<55:48>(v2049)
  t389 = extract<47:40>(v2049)
  t390 = extract<39:32>(v2049)
  t391 = extract<31:24>(v2049)
  t392 = extract<23:16>(v2049)
  t393 = extract<15:8>(v2049)
  t394 = extract<63:56>(v2055)
  t395 = extract<55:48>(v2055)
  t396 = extract<47:40>(v2055)
  t397 = extract<39:32>(v2055)
  t398 = extract<31:24>(v2055)
  t399 = extract<23:16>(v2055)
  t400 = extract<15:8>(v2055)
  t401 = extract<63:56>(v2054)
  t402 = extract<55:48>(v2054)
  t403 = extract<47:40>(v2054)
  t404 = extract<39:32>(v2054)
  t405 = extract<31:24>(v2054)
  t406 = extract<23:16>(v2054)
  t407 = extract<15:8>(v2054)
  t408 = extract<63:56>(v2051)
  t409 = extract<55:48>(v2051)
  t410 = extract<47:40>(v2051)
  t411 = extract<39:32>(v2051)
  t412 = extract<31:24>(v2051)
  t413 = extract<23:16>(v2051)
  t414 = extract<15:8>(v2051)
  t415 = extract<63:56>(v2247)
  t416 = extract<55:48>(v2247)
  t417 = extract<47:40>(v2247)
  t418 = extract<39:32>(v2247)
  t419 = extract<31:24>(v2247)
  t420 = extract<23:16>(v2247)
  t421 = extract<15:8>(v2247)
  t422 = extract<63:56>(v2058)
  t423 = extract<55:48>(v2058)
  t424 = extract<47:40>(v2058)
  t425 = extract<39:32>(v2058)
  t426 = extract<31:24>(v2058)
  t427 = extract<23:16>(v2058)
  t428 = extract<15:8>(v2058)
  t429 = extract<63:56>(v2053)
  t430 = extract<55:48>(v2053)
  t431 = extract<47:40>(v2053)
  t432 = extract<39:32>(v2053)
  t433 = extract<31:24>(v2053)
  t434 = extract<23:16>(v2053)
  t435 = extract<15:8>(v2053)
  t436 = extract<63:56>(v2057)
  t437 = extract<55:48>(v2057)
  t438 = extract<47:40>(v2057)
  t439 = extract<39:32>(v2057)
  t440 = extract<31:24>(v2057)
  t441 = extract<23:16>(v2057)
  t442 = extract<15:8>(v2057)
  t443 = extract<63:56>(v2794)
  t444 = extract<55:48>(v2794)
  t445 = extract<47:40>(v2794)
  t446 = extract<39:32>(v2794)
  t447 = extract<31:24>(v2794)
  t448 = extract<23:16>(v2794)
  t449 = extract<15:8>(v2794)
  t450 = extract<63:56>(v3097)
  t451 = extract<55:48>(v3097)
  t452 = extract<47:40>(v3097)
  t453 = extract<39:32>(v3097)
  t454 = extract<31:24>(v3097)
  t455 = extract<23:16>(v3097)
  t456 = extract<15:8>(v3097)
  t457 = (v3266 - v3273)
  t458 = (extract<31:0>(v3287) & extract<31:0>(v3213))
  t459 = extract<63:56>(v3290)
  t460 = extract<55:48>(v3290)
  t461 = extract<47:40>(v3290)
  t462 = extract<39:32>(v3290)
  t463 = extract<31:24>(v3289)
  t464 = extract<23:16>(v3289)
  t465 = extract<15:8>(v3289)
  t466 = extract<63:56>(v3327)
  t467 = extract<55:48>(v3327)
  t468 = extract<47:40>(v3327)
  t469 = extract<39:32>(v3327)
  t470 = extract<31:24>(v3327)
  t471 = extract<23:16>(v3327)
  t472 = extract<15:8>(v3327)
  t473 = extract<63:56>(v3359)
  t474 = extract<55:48>(v3359)
  t475 = extract<47:40>(v3359)
  t476 = extract<39:32>(v3359)
  t477 = extract<31:24>(v3359)
  t478 = extract<23:16>(v3359)
  t479 = extract<15:8>(v3359)
  t480 = extract<63:56>(v3372)
  t481 = extract<55:48>(v3372)
  t482 = extract<47:40>(v3372)
  t483 = extract<39:32>(v3372)
  t484 = extract<31:24>(v3372)
  t485 = extract<23:16>(v3372)
  t486 = extract<15:8>(v3372)
  t487 = extract<63:56>(v3385)
  t488 = extract<55:48>(v3385)
  t489 = extract<47:40>(v3385)
  t490 = extract<39:32>(v3385)
  t491 = extract<31:24>(v3385)
  t492 = extract<23:16>(v3385)
  t493 = extract<15:8>(v3385)
  t494 = extract<63:56>(v3398)
  t495 = extract<55:48>(v3398)
  t496 = extract<47:40>(v3398)
  t497 = extract<39:32>(v3398)
  t498 = extract<31:24>(v3398)
  t499 = extract<23:16>(v3398)
  t500 = extract<15:8>(v3398)
  t501 = extract<63:56>(v3411)
  t502 = extract<55:48>(v3411)
  t503 = extract<47:40>(v3411)
  t504 = extract<39:32>(v3411)
  t505 = extract<31:24>(v3411)
  t506 = extract<23:16>(v3411)
  t507 = extract<15:8>(v3411)
  t508 = extract<63:56>(v3437)
  t509 = extract<55:48>(v3437)
  t510 = extract<47:40>(v3437)
  t511 = extract<39:32>(v3437)
  t512 = extract<31:24>(v3437)
  t513 = extract<23:16>(v3437)
  t514 = extract<15:8>(v3437)
  t515 = extract<63:56>(v3450)
  t516 = extract<55:48>(v3450)
  t517 = extract<47:40>(v3450)
  t518 = extract<39:32>(v3450)
  t519 = extract<31:24>(v3450)
  t520 = extract<23:16>(v3450)
  t521 = extract<15:8>(v3450)
  t522 = extract<63:56>(v3476)
  t523 = extract<55:48>(v3476)
  t524 = extract<47:40>(v3476)
  t525 = extract<39:32>(v3476)
  t526 = extract<31:24>(v3476)
  t527 = extract<23:16>(v3476)
  t528 = extract<15:8>(v3476)
  t529 = extract<31:0>(v2057)
  t530 = extract<7:0>(v3476)
  t531 = extract<31:0>(v3476)
  t532 = extract<31:0>(v2882)
  t533 = extract<63:56>(v2920)
  t534 = extract<55:48>(v2920)
  t535 = extract<47:40>(v2920)
  t536 = extract<39:32>(v2920)
  t537 = extract<31:24>(v2920)
  t538 = extract<23:16>(v2920)
  t539 = extract<15:8>(v2920)
  t540 = extract<63:56>(v3851)
  t541 = extract<55:48>(v3851)
  t542 = extract<47:40>(v3851)
  t543 = extract<39:32>(v3851)
  t544 = extract<31:24>(v3851)
  t545 = extract<23:16>(v3851)
  t546 = extract<15:8>(v3851)
  t547 = extract<63:56>(v4008)
  t548 = extract<55:48>(v4008)
  t549 = extract<47:40>(v4008)
  t550 = extract<39:32>(v4008)
  t551 = extract<31:24>(v4008)
  t552 = extract<23:16>(v4008)
  t553 = extract<15:8>(v4008)
  t554 = extract<63:56>(v5207)
  t555 = extract<55:48>(v5207)
  t556 = extract<47:40>(v5207)
  t557 = extract<39:32>(v5207)
  t558 = extract<31:24>(v5207)
  t559 = extract<23:16>(v5207)
  t560 = extract<15:8>(v5207)
  t561 = (extract<31:0>(v5239) & 0x144a2747)
  t562 = (extract<31:0>(v5230) - v5246)
  t563 = extract<63:56>(v5307)
  t564 = extract<55:48>(v5307)
  t565 = extract<47:40>(v5307)
  t566 = extract<39:32>(v5307)
  t567 = extract<31:24>(v5307)
  t568 = extract<23:16>(v5307)
  t569 = extract<15:8>(v5307)
  t570 = (v5327 - v5301)
  t571 = (v5254 + zext<?>(v5336))
  t572 = (v5327 - v5307)
  t573 = (v5342 - zext<?>(v5362))
  t574 = extract<63:56>(v5369)
  t575 = extract<55:48>(v5369)
  t576 = extract<47:40>(v5369)
  t577 = extract<39:32>(v5369)
  t578 = extract<31:24>(v5368)
  t579 = extract<23:16>(v5368)
  t580 = extract<15:8>(v5368)
  t581 = extract<31:0>((0xa2513a3 + v5369))
  t582 = extract<63:56>(v5389)
  t583 = extract<55:48>(v5389)
  t584 = extract<47:40>(v5389)
  t585 = extract<39:32>(v5389)
  t586 = extract<31:24>((0xa2513a3 + v5369))
  t587 = extract<23:16>((0xa2513a3 + v5369))
  t588 = extract<15:8>((0xa2513a3 + v5369))
  t589 = extract<63:56>(v5536)
  t590 = extract<55:48>(v5536)
  t591 = extract<47:40>(v5536)
  t592 = extract<39:32>(v5536)
  t593 = extract<31:24>(v5536)
  t594 = extract<23:16>(v5536)
  t595 = extract<15:8>(v5536)
  t596 = extract<63:56>(v5437)
  t597 = extract<55:48>(v5437)
  t598 = extract<47:40>(v5437)
  t599 = extract<39:32>(v5437)
  t600 = extract<31:24>(v5437)
  t601 = extract<23:16>(v5437)
  t602 = extract<15:8>(v5437)
  t603 = (extract<31:0>(v5843) & 0x1)
  t604 = extract<63:56>(v5897)
  t605 = extract<55:48>(v5897)
  t606 = extract<47:40>(v5897)
  t607 = extract<39:32>(v5897)
  t608 = extract<31:24>(v5896)
  t609 = extract<23:16>(v5896)
  t610 = extract<15:8>(v5896)
  t611 = extract<63:56>(v6818)
  t612 = extract<55:48>(v6818)
  t613 = extract<47:40>(v6818)
  t614 = extract<39:32>(v6818)
  t615 = extract<31:24>(v6818)
  t616 = extract<23:16>(v6818)
  t617 = extract<15:8>(v6818)
  t618 = extract<63:56>(v6912)
  t619 = extract<55:48>(v6912)
  t620 = extract<47:40>(v6912)
  t621 = extract<39:32>(v6912)
  t622 = extract<31:24>(v6912)
  t623 = extract<23:16>(v6912)
  t624 = extract<15:8>(v6912)
  t625 = extract<63:56>(v7224)
  t626 = extract<55:48>(v7224)
  t627 = extract<47:40>(v7224)
  t628 = extract<39:32>(v7224)
  t629 = extract<31:24>(v7224)
  t630 = extract<23:16>(v7224)
  t631 = extract<15:8>(v7224)
  t632 = extract<63:56>(v7360)
  t633 = extract<55:48>(v7360)
  t634 = extract<47:40>(v7360)
  t635 = extract<39:32>(v7360)
  t636 = extract<31:24>(v7360)
  t637 = extract<23:16>(v7360)
  t638 = extract<15:8>(v7360)
  t639 = (extract<31:0>(v7399) & 0x43e33c9)
  t640 = (v7381 - v7292)
  t641 = (extract<31:0>(v7392) + zext<?>(v7416))
  t642 = (v7381 - v7431)
  t643 = (v7422 - (v7406 + zext<?>(v7440)))
  t644 = (v7446 + 0x61f19e4)
  t645 = (v7522 - v7520)
  t646 = (extract<31:0>(v7544) + v5368)
  t647 = (v5388 | 0x3f)
  t648 = (v7522 - v7565)
  t649 = (v7546 - (v7557 + zext<?>(v7569)))
  t650 = (v7575 + 0xa2513e2)
  t651 = extract<31:0>(v7320)
  t652 = extract<63:56>(v7756)
  t653 = extract<55:48>(v7756)
  t654 = extract<47:40>(v7756)
  t655 = extract<39:32>(v7756)
  t656 = extract<31:24>(v7756)
  t657 = extract<23:16>(v7756)
  t658 = extract<15:8>(v7756)
  t659 = extract<63:56>(v7769)
  t660 = extract<55:48>(v7769)
  t661 = extract<47:40>(v7769)
  t662 = extract<39:32>(v7769)
  t663 = extract<31:24>(v7769)
  t664 = extract<23:16>(v7769)
  t665 = extract<15:8>(v7769)
  t666 = extract<63:56>(v7203)
  t667 = extract<55:48>(v7203)
  t668 = extract<47:40>(v7203)
  t669 = extract<39:32>(v7203)
  t670 = extract<31:24>(v7203)
  t671 = extract<23:16>(v7203)
  t672 = extract<15:8>(v7203)
  t673 = extract<63:56>(v7701)
  t674 = extract<55:48>(v7701)
  t675 = extract<47:40>(v7701)
  t676 = extract<39:32>(v7701)
  t677 = extract<31:24>(v7701)
  t678 = extract<23:16>(v7701)
  t679 = extract<15:8>(v7701)
  t680 = extract<63:56>(v7715)
  t681 = extract<55:48>(v7715)
  t682 = extract<47:40>(v7715)
  t683 = extract<39:32>(v7715)
  t684 = extract<31:24>(v7715)
  t685 = extract<23:16>(v7715)
  t686 = extract<15:8>(v7715)
  t687 = extract<63:56>(v7976)
  t688 = extract<55:48>(v7976)
  t689 = extract<47:40>(v7976)
  t690 = extract<39:32>(v7976)
  t691 = extract<31:24>(v7976)
  t692 = extract<23:16>(v7976)
  t693 = extract<15:8>(v7976)
  t694 = extract<63:56>(v8039)
  t695 = extract<55:48>(v8039)
  t696 = extract<47:40>(v8039)
  t697 = extract<39:32>(v8039)
  t698 = extract<31:24>(v8039)
  t699 = extract<23:16>(v8039)
  t700 = extract<15:8>(v8039)
  t701 = extract<63:56>(v8072)
  t702 = extract<55:48>(v8072)
  t703 = extract<47:40>(v8072)
  t704 = extract<39:32>(v8072)
  t705 = extract<31:24>(v8072)
  t706 = extract<23:16>(v8072)
  t707 = extract<15:8>(v8072)
  t708 = extract<63:56>(v8221)
  t709 = extract<55:48>(v8221)
  t710 = extract<47:40>(v8221)
  t711 = extract<39:32>(v8221)
  t712 = extract<31:24>(v8221)
  t713 = extract<23:16>(v8221)
  t714 = extract<15:8>(v8221)
  t715 = extract<63:56>(v8370)
  t716 = extract<55:48>(v8370)
  t717 = extract<47:40>(v8370)
  t718 = extract<39:32>(v8370)
  t719 = extract<31:24>(v8370)
  t720 = extract<23:16>(v8370)
  t721 = extract<15:8>(v8370)
  t722 = extract<63:56>(v8374)
  t723 = extract<55:48>(v8374)
  t724 = extract<47:40>(v8374)
  t725 = extract<39:32>(v8374)
  t726 = extract<31:24>(v8374)
  t727 = extract<23:16>(v8374)
  t728 = extract<15:8>(v8374)
  t729 = extract<63:56>(v8390)
  t730 = extract<55:48>(v8390)
  t731 = extract<47:40>(v8390)
  t732 = extract<39:32>(v8390)
  t733 = extract<31:24>(v8390)
  t734 = extract<23:16>(v8390)
  t735 = extract<15:8>(v8390)
  t736 = extract<63:56>(v8348)
  t737 = extract<55:48>(v8348)
  t738 = extract<47:40>(v8348)
  t739 = extract<39:32>(v8348)
  t740 = extract<31:24>(v8348)
  t741 = extract<23:16>(v8348)
  t742 = extract<15:8>(v8348)
  t743 = extract<63:56>(v8382)
  t744 = extract<55:48>(v8382)
  t745 = extract<47:40>(v8382)
  t746 = extract<39:32>(v8382)
  t747 = extract<31:24>(v8382)
  t748 = extract<23:16>(v8382)
  t749 = extract<15:8>(v8382)
  t750 = extract<7:0>(v8657)
  t751 = (0x2 * extract<7:0>(v8657))
  t752 = (0x3 * extract<7:0>(v8657))
  t753 = (0x4 * extract<7:0>(v8657))
  t754 = (0x5 * extract<7:0>(v8657))
  t755 = (0x6 * extract<7:0>(v8657))
  t756 = (0x7 * extract<7:0>(v8657))
  t757 = (0x8 * extract<7:0>(v8657))
  t758 = (0x9 * extract<7:0>(v8657))
  t759 = (0xa * extract<7:0>(v8657))
  t760 = (0xb * extract<7:0>(v8657))
  t761 = (0xc * extract<7:0>(v8657))
  t762 = (0xd * extract<7:0>(v8657))
  t763 = (0xe * extract<7:0>(v8657))
  t764 = (0xf * extract<7:0>(v8657))
  t765 = (0x10 * extract<7:0>(v8657))
  t766 = (0x11 * extract<7:0>(v8657))
  t767 = (0x12 * extract<7:0>(v8657))
  t768 = (0x13 * extract<7:0>(v8657))
  t769 = (0x14 * extract<7:0>(v8657))
  t770 = (0x15 * extract<7:0>(v8657))
  t771 = (0x16 * extract<7:0>(v8657))
  t772 = (0x17 * extract<7:0>(v8657))
  t773 = (0x18 * extract<7:0>(v8657))
  t774 = (0x19 * extract<7:0>(v8657))
  t775 = (0x1a * extract<7:0>(v8657))
  t776 = (0x1b * extract<7:0>(v8657))
  t777 = (0x1c * extract<7:0>(v8657))
  t778 = (0x1d * extract<7:0>(v8657))
  t779 = (0x1e * extract<7:0>(v8657))
  t780 = (0x1f * extract<7:0>(v8657))
  t781 = (0x20 * extract<7:0>(v8657))
  t782 = (0x21 * extract<7:0>(v8657))
  t783 = (0x22 * extract<7:0>(v8657))
  t784 = (0x23 * extract<7:0>(v8657))
  t785 = (0x24 * extract<7:0>(v8657))
  t786 = (0x25 * extract<7:0>(v8657))
  t787 = (0x26 * extract<7:0>(v8657))
  t788 = (0x27 * extract<7:0>(v8657))
  t789 = (0x28 * extract<7:0>(v8657))
  t790 = (0x29 * extract<7:0>(v8657))
  t791 = (0x2a * extract<7:0>(v8657))
  t792 = (0x2b * extract<7:0>(v8657))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x180bf3889: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180b6142d: mov rbp, rsp
    rbp = v2770;

    // 0x180b61437: mov r9, r12
    r9 = v2673;

    // 0x180b6143a: mov r11, qword ptr [r12 + 8]
    r11 = v2059;

    // 0x180b6143f: mov r13, qword ptr [r12 + 0x198]
    r13 = v2731;

    // 0x180b61466: mov rdx, rcx
    rdx = v2824;

    // 0x180b61486: imul rax, rdx
    rax = v2847;

    // 0x180b6148a: mov rbx, rdx
    rbx = v2826;

    // 0x180b6149e: setb r15b
    r15 = t1;

    // 0x180b614b8: mov r10, rdx
    r10 = v2905;

    // 0x180b614bf: mov r14, qword ptr [r12 + 0x120]
    r14 = v2058;

    // 0x180b614ce: sub rdx, r14
    rdx = t2;

    // 0x180b614d1: mov rcx, rdx
    rcx = v2924;

    // 0x180b614d4: sub rcx, rdi
    rcx = t3;

    // 0x180b614d7: sub rcx, rax
    rcx = t4;

    // 0x180b614e4: add rsi, rcx
    rsi = t5;

    // 0x180b614eb: add rdi, r14
    rdi = t6;

    // 0x180b614ee: add rdi, rax
    rdi = t7;

    // 0x180b614fb: mov r8, r11
    r8 = v2794;

    // 0x180b614fe: xor r8, rax
    r8 = t8;

    // 0x180b61501: imul r8, rax
    r8 = t9;

    // 0x180b61505: mov rcx, r8
    rcx = v2991;

    // 0x180b61508: shr rcx, 0x3c
    rcx = t10;

    // 0x180b6150c: mov r10, r8
    r10 = v2991;

    // 0x180b6150f: shr r10, 0x20
    r10 = t11;

    // 0x180b61513: shr r10, cl
    r10 = t12;

    // 0x180b61516: add rdi, rsi
    rdi = v2972;

    // 0x180b61519: xor r10, r8
    r10 = t13;

    // 0x180b6151c: imul r10, rax
    r10 = t14;

    // 0x180b6152a: mov rsi, r11
    rsi = v2794;

    // 0x180b6152d: xor rsi, rax
    rsi = t15;

    // 0x180b61530: imul rsi, rax
    rsi = t16;

    // 0x180b61534: mov rcx, rsi
    rcx = v3050;

    // 0x180b61537: shr rcx, 0x3c
    rcx = t17;

    // 0x180b6153b: mov r8, rsi
    r8 = v3050;

    // 0x180b6153e: shr r8, 0x20
    r8 = t18;

    // 0x180b61542: shr r8, cl
    r8 = t19;

    // 0x180b61545: xor r8, rsi
    r8 = t20;

    // 0x180b61548: imul r8, rax
    r8 = t21;

    // 0x180b6154c: xor r8, r10
    r8 = t22;

    // 0x180b6154f: mov r12, r10
    r12 = v3035;

    // 0x180b6155c: xor rsi, r8
    rsi = t23;

    // 0x180b61569: mov r8, r11
    r8 = v2794;

    // 0x180b6156c: mov r10, r11
    r10 = v2794;

    // 0x180b61576: xor r8, rax
    r8 = t24;

    // 0x180b61579: imul r8, rax
    r8 = t25;

    // 0x180b6157d: mov rcx, r8
    rcx = v3132;

    // 0x180b61580: shr rcx, 0x3c
    rcx = t26;

    // 0x180b61584: mov r11, r8
    r11 = v3132;

    // 0x180b61587: shr r11, 0x20
    r11 = t27;

    // 0x180b6158b: shr r11, cl
    r11 = t28;

    // 0x180b6158e: xor r11, r8
    r11 = t29;

    // 0x180b61591: imul r11, rax
    r11 = t30;

    // 0x180b61595: xor r11, r12
    r11 = t31;

    // 0x180b615a6: xor rcx, r11
    rcx = t32;

    // 0x180b615ab: or rcx, rsi
    rcx = t33;

    // 0x180b615ae: sete al
    rax = t34;

    // 0x180b615bb: mov r8, r10
    r8 = v3112;

    // 0x180b615be: xor r8, rsi
    r8 = t35;

    // 0x180b615c1: imul r8, rsi
    r8 = t36;

    // 0x180b615c5: mov rcx, r8
    rcx = v3226;

    // 0x180b615c8: shr rcx, 0x3c
    rcx = t37;

    // 0x180b615cc: mov r11, r8
    r11 = v3226;

    // 0x180b615cf: shr r11, 0x20
    r11 = t38;

    // 0x180b615d3: shr r11, cl
    r11 = t39;

    // 0x180b615d6: xor r11, r8
    r11 = t40;

    // 0x180b615d9: imul r11, rsi
    r11 = t41;

    // 0x180b615dd: xor r11, r12
    r11 = t42;

    // 0x180b615fa: sete cl
    rcx = t43;

    // 0x180b615fd: and ecx, eax
    rcx = t44;

    // 0x180b6160d: imul rax, rcx
    rax = t45;

    // 0x180b61611: mov rcx, r9
    rcx = v2792;

    // 0x180b6161b: add rax, qword ptr [r9 + 0x50]
    rax = t46;

    // 0x180b61626: mov rax, qword ptr [r9]
    rax = v2710;

    // 0x180b61630: mov rax, qword ptr [r9 + 0x38]
    rax = v2050;

    // 0x180b61638: mov rax, qword ptr [r9 + 0x78]
    rax = v2048;

    // 0x180b61643: mov rax, qword ptr [r9 + 0x80]
    rax = v2049;

    // 0x180b6164e: mov rax, qword ptr [r9 + 0xa0]
    rax = v2055;

    // 0x180b6165c: mov r8, qword ptr [r9 + 0xb8]
    r8 = v2054;

    // 0x180b6166a: mov rax, qword ptr [r9 + 0xc0]
    rax = v2398;

    // 0x180b61675: mov rax, qword ptr [r9 + 0xc8]
    rax = v2051;

    // 0x180b61683: mov rax, qword ptr [r9 + 0xf0]
    rax = v2247;

    // 0x180b6169c: mov rax, qword ptr [r9 + 0x138]
    rax = v2053;

    // 0x180b616a7: mov r9, qword ptr [r9 + 0x170]
    r9 = v2411;

    // 0x180b616ae: mov ecx, dword ptr [rcx + 0x178]
    rcx = t47;

    // 0x180b616d1: mov rcx, rdx
    rcx = v2924;

    // 0x180b616d4: sub rcx, rsi
    rcx = t48;

    // 0x180b616e1: add rdi, rcx
    rdi = t49;

    // 0x180b616e4: imul rdi, rbx
    rdi = v3531;

    // 0x180b616e8: add rsi, r14
    rsi = t50;

    // 0x180b616eb: add rsi, rdi
    rsi = t51;

    // 0x180b61739: mov rsi, rdx
    rsi = v2924;

    // 0x180b6173c: sub rsi, rcx
    rsi = t52;

    // 0x180b61749: add r11, rsi
    r11 = t53;

    // 0x180b6174c: mov esi, r15d
    rsi = t54;

    // 0x180b6174f: or sil, r10b
    rsi = t55;

    // 0x180b61756: imul r11, rax
    r11 = v3636;

    // 0x180b6175a: mov rdi, rax
    rdi = v3654;

    // 0x180b61761: add rcx, r14
    rcx = t56;

    // 0x180b61764: add rcx, r11
    rcx = t57;

    // 0x180b617aa: mov rsi, rdx
    rsi = v2924;

    // 0x180b617ad: sub rsi, rcx
    rsi = t58;

    // 0x180b617ba: add r11, rsi
    r11 = t59;

    // 0x180b617bd: imul r11, rdi
    r11 = v3764;

    // 0x180b617c1: add rcx, r14
    rcx = t60;

    // 0x180b617c4: mov rdi, r14
    rdi = v2920;

    // 0x180b617cb: add rcx, r11
    rcx = t61;

    // 0x180b617ff: add r15, r8
    r15 = t62;

    // 0x180b61802: add r15, rsi
    r15 = t63;

    // 0x180b61805: xor r15, r11
    r15 = t64;

    // 0x180b6182a: sub rdi, r12
    rdi = t65;

    // 0x180b6182d: add rsi, rdi
    rsi = t66;

    // 0x180b6183a: add r11, rsi
    r11 = t67;

    // 0x180b61871: xor rax, qword ptr [rbp - 0x78]
    rax = t68;

    // 0x180b61875: imul rax, r15
    rax = t69;

    // 0x180b61886: add rax, rsi
    rax = t70;

    // 0x180b61889: mov rsi, r9
    rsi = v3489;

    // 0x180b6188c: sub rsi, rax
    rsi = t71;

    // 0x180b61899: add r15, rsi
    r15 = t72;

    // 0x180b618a6: add rsi, rax
    rsi = t73;

    // 0x180b618ad: add rsi, r15
    rsi = v3996;

    // 0x180b618b0: mov rbx, qword ptr [rbp - 0x18]
    rbx = v2905;

    // 0x180b618b8: mov rax, r9
    rax = v3489;

    // 0x180b618be: sub rax, r11
    rax = v4024;

    // 0x180b618c1: add r11, r12
    r11 = v3880;

    // 0x180b618d9: add rax, rdi
    rax = t74;

    // 0x180b618e6: add r11, rax
    r11 = t75;

    // 0x180b618ed: mov rax, r9
    rax = v3489;

    // 0x180b61913: add r15, rax
    r15 = v4137;

    // 0x180b6193d: sub r15, r11
    r15 = v4145;

    // 0x180b61940: lea rax, [r11 + r12]
    rax = v3880;

    // 0x180b61948: lea rsi, [rcx + r9]
    rsi = v4164;

    // 0x180b6194c: mov r14, r9
    r14 = v3489;

    // 0x180b61953: mov r9, rcx
    r9 = v4164;

    // 0x180b61961: add rsi, r8
    rsi = v4174;

    // 0x180b6197c: add rax, rdi
    rax = t76;

    // 0x180b61989: add r11, rax
    r11 = t77;

    // 0x180b6199d: add rax, rdi
    rax = t78;

    // 0x180b619a0: sub rax, r11
    rax = v4298;

    // 0x180b619ad: add rsi, rax
    rsi = t79;

    // 0x180b619bd: mov r15, r14
    r15 = v4198;

    // 0x180b619e1: add r15, rax
    r15 = v4355;

    // 0x180b619e4: add r11, r12
    r11 = v3880;

    // 0x180b619fc: mov rcx, rdx
    rcx = v2924;

    // 0x180b619ff: sub rcx, rax
    rcx = t80;

    // 0x180b61a0c: add rsi, rcx
    rsi = t81;

    // 0x180b61a0f: mov r15, qword ptr [rbp - 0x50]
    r15 = v3654;

    // 0x180b61a13: imul rsi, r15
    rsi = v4419;

    // 0x180b61a17: mov r14, qword ptr [rbp - 0x68]
    r14 = v2920;

    // 0x180b61a1b: add rax, r14
    rax = t82;

    // 0x180b61a1e: add rax, rsi
    rax = t83;

    // 0x180b61a4b: add rax, rdi
    rax = t84;

    // 0x180b61a58: add rcx, rax
    rcx = t85;

    // 0x180b61a6c: add rax, rdi
    rax = t86;

    // 0x180b61a6f: sub rax, rcx
    rax = v4515;

    // 0x180b61a7c: add rsi, rax
    rsi = t87;

    // 0x180b61a7f: add rcx, r12
    rcx = v3880;

    // 0x180b61a86: mov rax, qword ptr [rbp - 0x10]
    rax = v3476;

    // 0x180b61a8a: add rax, r9
    rax = t88;

    // 0x180b61a91: add rax, r8
    rax = v4174;

    // 0x180b61aa5: mov rcx, rdx
    rcx = v2924;

    // 0x180b61aa8: sub rcx, rax
    rcx = t89;

    // 0x180b61ab5: add rsi, rcx
    rsi = t90;

    // 0x180b61ab8: imul rsi, r15
    rsi = v4607;

    // 0x180b61abc: add rax, r14
    rax = t91;

    // 0x180b61abf: add rax, rsi
    rax = t92;

    // 0x180b61add: sub rdx, rax
    rdx = t93;

    // 0x180b61aea: add rcx, rdx
    rcx = t94;

    // 0x180b61aed: imul rcx, r15
    rcx = v4675;

    // 0x180b61af1: add rax, r14
    rax = t95;

    // 0x180b61af4: add rax, rcx
    rax = t96;

    // 0x180b61b12: add rax, rdi
    rax = t97;

    // 0x180b61b1f: add rdx, rax
    rdx = t98;

    // 0x180b61b22: mov r14, qword ptr [rbp - 0x40]
    r14 = v2826;

    // 0x180b61b26: imul rdx, r14
    rdx = v4743;

    // 0x180b61b37: add rax, rdi
    rax = t99;

    // 0x180b61b3a: sub rax, rdx
    rax = t100;

    // 0x180b61b47: add rcx, rax
    rcx = t101;

    // 0x180b61b6f: lea rax, [rsi + rdi]
    rax = t102;

    // 0x180b61b73: sub rax, rdx
    rax = t103;

    // 0x180b61b76: add rdx, r12
    rdx = t104;

    // 0x180b61b7d: add rdx, rcx
    rdx = v4843;

    // 0x180b61b80: sub rax, rcx
    rax = v4835;

    // 0x180b61b98: add rax, rdi
    rax = t105;

    // 0x180b61ba5: add rcx, rax
    rcx = t106;

    // 0x180b61bd7: add rax, rdi
    rax = t107;

    // 0x180b61be4: add rdx, rax
    rdx = t108;

    // 0x180b61bf8: add rax, rdi
    rax = t109;

    // 0x180b61bfb: sub rax, rdx
    rax = v4995;

    // 0x180b61c08: add rcx, rax
    rcx = t110;

    // 0x180b61c2c: add rdx, r12
    rdx = v3880;

    // 0x180b61c37: add rsi, qword ptr [rbp - 0xa0]
    rsi = v3711;

    // 0x180b61c4f: add rax, rdi
    rax = t111;

    // 0x180b61c5c: add r15, rax
    r15 = t112;

    // 0x180b61c6c: add rax, rdi
    rax = t113;

    // 0x180b61c79: add rdi, rax
    rdi = t114;

    // 0x180b61c89: mov rcx, qword ptr [rbp - 0x30]
    rcx = v3424;

    // 0x180b61c97: sub rcx, rdi
    rcx = v5156;

    // 0x180b61cb1: mov rbx, qword ptr [rbp - 0x88]
    rbx = v2794;

    // 0x180b61cb8: and rax, rbx
    rax = t115;

    // 0x180b61cbb: add rax, rax
    rax = t116;

    // 0x180b61cbe: mov rcx, rbx
    rcx = v5188;

    // 0x180b61cc1: sub rcx, rax
    rcx = t117;

    // 0x180b61cc4: mov rdx, rcx
    rdx = v5207;

    // 0x180b61cce: mov r9, rbx
    r9 = v5188;

    // 0x180b61cd1: shr r9, 0x22
    r9 = t118;

    // 0x180b61cd5: mov rax, rbx
    rax = v5188;

    // 0x180b61cd8: shr rax, 0x21
    rax = t119;

    // 0x180b61cdc: and eax, 0x144a2747
    rax = t120;

    // 0x180b61ce1: sub r9d, eax
    r9 = t121;

    // 0x180b61cec: mov r11, r10
    r11 = v3616;

    // 0x180b61d06: lea r10, [rdx + rax]
    r10 = t122;

    // 0x180b61d14: and r10, r8
    r10 = t123;

    // 0x180b61d1e: lea rdx, [rbx + rax]
    rdx = t124;

    // 0x180b61d22: and rdx, r8
    rdx = t125;

    // 0x180b61d28: adc r9d, 0
    r9 = t126;

    // 0x180b61d2c: mov eax, dword ptr [rbp - 0x38]
    rax = t47;

    // 0x180b61d36: sbb r9d, 0
    r9 = t127;

    // 0x180b61d41: lea edx, [r9 + 0xa2513a3]
    rdx = t128;

    // 0x180b61d4f: shl rdx, 0x22
    rdx = t129;

    // 0x180b61d53: or rdx, r10
    rdx = t130;

    // 0x180b61d56: shr rdx, cl
    rdx = t131;

    // 0x180b61d59: mov rax, qword ptr [rbp - 0x10]
    rax = v3476;

    // 0x180b61d5d: sub rdx, rax
    rdx = t132;

    // 0x180b61d64: add rdx, rax
    rdx = v5423;

    // 0x180b61d71: mov rax, rbx
    rax = v5188;

    // 0x180b61d74: xor rax, r8
    rax = t133;

    // 0x180b61d77: imul rax, r8
    rax = t134;

    // 0x180b61d7b: mov rcx, rax
    rcx = v5456;

    // 0x180b61d7e: shr rcx, 0x3c
    rcx = t135;

    // 0x180b61d82: mov r9, rax
    r9 = v5456;

    // 0x180b61d85: shr r9, 0x20
    r9 = t136;

    // 0x180b61d89: shr r9, cl
    r9 = t137;

    // 0x180b61d8c: xor r9, rax
    r9 = t138;

    // 0x180b61d99: mov r10, rbx
    r10 = v5188;

    // 0x180b61d9c: xor r10, rax
    r10 = t139;

    // 0x180b61d9f: imul r10, rax
    r10 = t140;

    // 0x180b61da3: mov rcx, r10
    rcx = v5503;

    // 0x180b61da6: shr rcx, 0x3c
    rcx = t141;

    // 0x180b61daa: mov r15, r10
    r15 = v5503;

    // 0x180b61dad: shr r15, 0x20
    r15 = t142;

    // 0x180b61db1: shr r15, cl
    r15 = t143;

    // 0x180b61db4: imul r9, r8
    r9 = t144;

    // 0x180b61db8: xor r9, qword ptr [rbp - 0x48]
    r9 = t145;

    // 0x180b61dbc: mov r11, r9
    r11 = v5536;

    // 0x180b61dc3: xor r15, r10
    r15 = t146;

    // 0x180b61dc6: imul r15, rax
    r15 = t147;

    // 0x180b61dd4: mov r9, rbx
    r9 = v5188;

    // 0x180b61dd7: xor r9, r8
    r9 = t148;

    // 0x180b61dda: imul r9, r8
    r9 = t149;

    // 0x180b61dde: mov rcx, r9
    rcx = v5578;

    // 0x180b61de1: shr rcx, 0x3c
    rcx = t150;

    // 0x180b61de5: mov rax, r9
    rax = v5578;

    // 0x180b61de8: shr rax, 0x20
    rax = t151;

    // 0x180b61dec: shr rax, cl
    rax = t152;

    // 0x180b61def: xor rax, r9
    rax = t153;

    // 0x180b61df2: imul rax, r8
    rax = t154;

    // 0x180b61df6: xor rax, r15
    rax = t155;

    // 0x180b61e03: mov r9, rbx
    r9 = v5188;

    // 0x180b61e06: xor r9, r8
    r9 = t156;

    // 0x180b61e09: imul r9, r8
    r9 = t157;

    // 0x180b61e0d: mov rcx, r9
    rcx = v5636;

    // 0x180b61e10: shr rcx, 0x3c
    rcx = t158;

    // 0x180b61e14: mov r10, r9
    r10 = v5636;

    // 0x180b61e17: shr r10, 0x20
    r10 = t159;

    // 0x180b61e1b: shr r10, cl
    r10 = t160;

    // 0x180b61e28: xor rcx, rax
    rcx = t161;

    // 0x180b61e2b: xor r10, r9
    r10 = t162;

    // 0x180b61e2e: imul r10, r8
    r10 = t163;

    // 0x180b61e32: xor r10, r15
    r10 = t164;

    // 0x180b61e3f: xor rax, r10
    rax = t165;

    // 0x180b61e42: or rax, rcx
    rax = t166;

    // 0x180b61e4f: mov r9, rbx
    r9 = v5188;

    // 0x180b61e52: xor r9, r8
    r9 = t167;

    // 0x180b61e55: imul r9, r8
    r9 = t168;

    // 0x180b61e59: mov rcx, r9
    rcx = v5719;

    // 0x180b61e5c: shr rcx, 0x3c
    rcx = t169;

    // 0x180b61e60: mov r10, r9
    r10 = v5719;

    // 0x180b61e63: shr r10, 0x20
    r10 = t170;

    // 0x180b61e67: shr r10, cl
    r10 = t171;

    // 0x180b61e6a: xor r10, r9
    r10 = t172;

    // 0x180b61e6d: imul r10, r8
    r10 = t173;

    // 0x180b61e71: xor r10, r15
    r10 = t174;

    // 0x180b61e7e: xor rcx, r10
    rcx = t175;

    // 0x180b61e8b: add r9, r11
    r9 = t176;

    // 0x180b61e8e: imul r9, qword ptr [rbp - 0x70]
    r9 = t177;

    // 0x180b61e96: mov r11, r14
    r11 = v4751;

    // 0x180b61eaa: sub r8, r9
    r8 = t178;

    // 0x180b61ead: imul r8, r10
    r8 = v5813;

    // 0x180b61eb4: or rcx, rax
    rcx = t179;

    // 0x180b61eb7: lea rax, [rdi + r12]
    rax = v3880;

    // 0x180b61ebb: sete r10b
    r10 = t180;

    // 0x180b61ebf: mov r12, r10
    r12 = v5841;

    // 0x180b61ecc: mov r14, rbx
    r14 = v5188;

    // 0x180b61ecf: xor r14, rdi
    r14 = t181;

    // 0x180b61ed2: imul r14, rdi
    r14 = t182;

    // 0x180b61ed6: mov rcx, r14
    rcx = v5856;

    // 0x180b61ed9: shr rcx, 0x3c
    rcx = t183;

    // 0x180b61edd: mov r10, r14
    r10 = v5856;

    // 0x180b61ee0: shr r10, 0x20
    r10 = t184;

    // 0x180b61ee4: shr r10, cl
    r10 = t185;

    // 0x180b61eeb: and r12d, r11d
    r12 = t186;

    // 0x180b61ef2: xor r10, r14
    r10 = t187;

    // 0x180b61ef5: imul r10, rdi
    r10 = t188;

    // 0x180b61ef9: xor r10, r15
    r10 = t189;

    // 0x180b61efc: add r8, r9
    r8 = t190;

    // 0x180b61eff: sub r10, r8
    r10 = t191;

    // 0x180b61f0c: add rax, r10
    rax = t192;

    // 0x180b61f0f: imul rax, r12
    rax = t193;

    // 0x180b61f13: add rax, r8
    rax = t194;

    // 0x180b61f16: mov r9, rax
    r9 = v5963;

    // 0x180b61f23: mov r10, qword ptr [rbp - 0x60]
    r10 = v3489;

    // 0x180b61f27: mov rax, r10
    rax = v5975;

    // 0x180b61f2a: xor rax, rsi
    rax = v5973;

    // 0x180b61f31: mov rcx, rax
    rcx = v5986;

    // 0x180b61f38: mov rdx, rax
    rdx = v5986;

    // 0x180b61f4f: mov r8, r10
    r8 = v5975;

    // 0x180b61f52: xor r8, rdi
    r8 = v6022;

    // 0x180b61f59: mov rcx, r8
    rcx = v6033;

    // 0x180b61f60: mov rax, r8
    rax = v6033;

    // 0x180b61f67: shr rax, cl
    rax = v6048;

    // 0x180b61f82: mov rdi, r10
    rdi = v5975;

    // 0x180b61f85: xor rdi, rsi
    rdi = v6084;

    // 0x180b61f8c: mov rcx, rdi
    rcx = v6095;

    // 0x180b61f93: mov r8, rdi
    r8 = v6095;

    // 0x180b61fc1: mov rsi, qword ptr [rbp - 0x18]
    rsi = v2905;

    // 0x180b61fd4: sub r12, r9
    r12 = t195;

    // 0x180b61ffc: mov rdi, r10
    rdi = v5975;

    // 0x180b61fff: mov r14, r10
    r14 = v5975;

    // 0x180b62002: xor rdi, rsi
    rdi = v6225;

    // 0x180b62009: mov rcx, rdi
    rcx = v6238;

    // 0x180b62010: mov r10, rdi
    r10 = v6238;

    // 0x180b62017: shr r10, cl
    r10 = v6253;

    // 0x180b62049: mov rdi, r14
    rdi = v6229;

    // 0x180b6204c: xor rdi, rsi
    rdi = v6314;

    // 0x180b62053: mov rcx, rdi
    rcx = v6325;

    // 0x180b6205a: mov r10, rdi
    r10 = v6325;

    // 0x180b62078: sub r10, r9
    r10 = t196;

    // 0x180b6207b: mov rdi, r9
    rdi = v5971;

    // 0x180b6207e: sub r10, r12
    r10 = v6392;

    // 0x180b6208b: add r11, r10
    r11 = t197;

    // 0x180b62098: mov r9, rbx
    r9 = v5188;

    // 0x180b6209b: mov r10, rbx
    r10 = v5188;

    // 0x180b6209e: xor r10, rax
    r10 = t198;

    // 0x180b620a1: imul r10, rax
    r10 = t199;

    // 0x180b620a5: mov rcx, r10
    rcx = v6433;

    // 0x180b620a8: shr rcx, 0x3c
    rcx = t200;

    // 0x180b620ac: mov rsi, r10
    rsi = v6433;

    // 0x180b620af: shr rsi, 0x20
    rsi = t201;

    // 0x180b620b3: shr rsi, cl
    rsi = t202;

    // 0x180b620c0: mov r15, rbx
    r15 = v5188;

    // 0x180b620c3: xor r15, r14
    r15 = t203;

    // 0x180b620c6: imul r15, r14
    r15 = t204;

    // 0x180b620ca: mov rcx, r15
    rcx = v6473;

    // 0x180b620cd: shr rcx, 0x3c
    rcx = t205;

    // 0x180b620d1: mov rdx, r15
    rdx = v6473;

    // 0x180b620d4: shr rdx, 0x20
    rdx = t206;

    // 0x180b620d8: shr rdx, cl
    rdx = t207;

    // 0x180b620db: xor rsi, r10
    rsi = t208;

    // 0x180b620de: imul rsi, rax
    rsi = t209;

    // 0x180b620e2: xor rdx, r15
    rdx = t210;

    // 0x180b620e5: imul rdx, r14
    rdx = t211;

    // 0x180b620e9: xor rsi, rdx
    rsi = t212;

    // 0x180b620f6: xor rax, rsi
    rax = t213;

    // 0x180b62103: mov r10, rbx
    r10 = v5188;

    // 0x180b62106: xor r10, rsi
    r10 = t214;

    // 0x180b62109: imul r10, rsi
    r10 = t215;

    // 0x180b6210d: mov rcx, r10
    rcx = v6551;

    // 0x180b62110: shr rcx, 0x3c
    rcx = t216;

    // 0x180b62114: mov r14, r10
    r14 = v6551;

    // 0x180b62117: shr r14, 0x20
    r14 = t217;

    // 0x180b6211b: shr r14, cl
    r14 = t218;

    // 0x180b6211e: xor r14, r10
    r14 = t219;

    // 0x180b62121: imul r14, rsi
    r14 = t220;

    // 0x180b62125: xor r14, rdx
    r14 = t221;

    // 0x180b62132: xor r10, r14
    r10 = t222;

    // 0x180b6213f: mov r14, rbx
    r14 = v5188;

    // 0x180b62142: xor r14, rsi
    r14 = t223;

    // 0x180b62145: imul r14, rsi
    r14 = t224;

    // 0x180b62149: mov rcx, r14
    rcx = v6618;

    // 0x180b6214c: shr rcx, 0x3c
    rcx = t225;

    // 0x180b62150: mov r15, r14
    r15 = v6618;

    // 0x180b62153: shr r15, 0x20
    r15 = t226;

    // 0x180b62157: shr r15, cl
    r15 = t227;

    // 0x180b6215a: or r10, rax
    r10 = t228;

    // 0x180b6215d: xor r15, r14
    r15 = t229;

    // 0x180b62160: imul r15, rsi
    r15 = t230;

    // 0x180b62164: xor r15, rdx
    r15 = t231;

    // 0x180b62171: xor rcx, r15
    rcx = t232;

    // 0x180b62183: mov rbx, qword ptr [rbp - 0x28]
    rbx = v3616;

    // 0x180b6218e: add rax, rdi
    rax = v6400;

    // 0x180b6219b: sub rsi, rax
    rsi = t233;

    // 0x180b621ad: or rcx, r10
    rcx = t234;

    // 0x180b621b0: sete r14b
    r14 = t235;

    // 0x180b621be: xor r9, r8
    r9 = t236;

    // 0x180b621c1: imul r9, r8
    r9 = t237;

    // 0x180b621c5: mov rcx, r9
    rcx = v6771;

    // 0x180b621c8: shr rcx, 0x3c
    rcx = t238;

    // 0x180b621cc: mov r15, r9
    r15 = v6771;

    // 0x180b621cf: shr r15, 0x20
    r15 = t239;

    // 0x180b621d3: shr r15, cl
    r15 = t240;

    // 0x180b621d9: xor r15, r9
    r15 = t241;

    // 0x180b621dc: imul r15, r8
    r15 = t242;

    // 0x180b621e0: xor r15, rdx
    r15 = t243;

    // 0x180b621ea: mov rcx, r15
    rcx = v6818;

    // 0x180b621ed: sub rcx, rdi
    rcx = t244;

    // 0x180b621f0: sub rcx, r12
    rcx = v6838;

    // 0x180b621f3: sub rcx, r11
    rcx = v6846;

    // 0x180b621f6: sub rcx, rsi
    rcx = v6854;

    // 0x180b62203: add rdx, rcx
    rdx = t245;

    // 0x180b62206: add rax, qword ptr [rbp - 0xa8]
    rax = t246;

    // 0x180b6220d: add rax, rsi
    rax = v6880;

    // 0x180b6221a: add rcx, rax
    rcx = t247;

    // 0x180b62221: mov r12, r14
    r12 = v6800;

    // 0x180b62224: add rcx, rdx
    rcx = v6898;

    // 0x180b6222b: mov rbx, qword ptr [rbp - 0x10]
    rbx = v6356;

    // 0x180b6222f: or rbx, qword ptr [rbp - 0xc0]
    rbx = v6181;

    // 0x180b62247: mov rcx, qword ptr [rbp - 0x68]
    rcx = v2920;

    // 0x180b6224b: lea rdx, [rcx + rax]
    rdx = t248;

    // 0x180b62259: sub r8, rdx
    r8 = t249;

    // 0x180b6225c: mov r11, qword ptr [rbp - 0x108]
    r11 = v3372;

    // 0x180b62263: lea rsi, [r8 + r11]
    rsi = t250;

    // 0x180b62267: mov r14, qword ptr [rbp - 0x70]
    r14 = v3290;

    // 0x180b6226b: imul rsi, r14
    rsi = t251;

    // 0x180b6227c: add rax, rsi
    rax = t252;

    // 0x180b6227f: sub r10, rax
    r10 = t253;

    // 0x180b62282: mov rcx, qword ptr [rbp - 0x30]
    rcx = v5897;

    // 0x180b62286: or rcx, qword ptr [rbp - 0x38]
    rcx = t254;

    // 0x180b6228a: mov rax, qword ptr [rbp - 0x98]
    rax = v3398;

    // 0x180b62291: lea rdi, [r8 + rax]
    rdi = t255;

    // 0x180b62295: sub rdi, rsi
    rdi = t256;

    // 0x180b62298: imul rdi, rcx
    rdi = t257;

    // 0x180b6229c: sub r10, rdi
    r10 = t258;

    // 0x180b622a9: add r9, r10
    r9 = t259;

    // 0x180b622bd: sub r10, rdx
    r10 = t260;

    // 0x180b622c0: sub r10, rsi
    r10 = t261;

    // 0x180b622c3: sub r10, rdi
    r10 = t262;

    // 0x180b622c6: sub r10, r9
    r10 = v7081;

    // 0x180b622d3: add rax, r10
    rax = t263;

    // 0x180b622e0: imul rbx, r11
    rbx = t264;

    // 0x180b622e4: add rbx, r8
    rbx = t265;

    // 0x180b622e7: sub rbx, rsi
    rbx = t266;

    // 0x180b622ea: add rsi, rdx
    rsi = t267;

    // 0x180b622ed: sub rbx, rdi
    rbx = t268;

    // 0x180b622f0: add rsi, rdi
    rsi = t269;

    // 0x180b622f3: sub rbx, r9
    rbx = v7137;

    // 0x180b622f6: add rsi, r9
    rsi = v7145;

    // 0x180b622fe: sub rbx, rax
    rbx = v7153;

    // 0x180b62301: add rsi, rax
    rsi = v7161;

    // 0x180b6230e: add rdx, rsi
    rdx = t270;

    // 0x180b62315: add rdx, rbx
    rdx = v7191;

    // 0x180b62325: mov r8, qword ptr [rbp - 0x78]
    r8 = v3450;

    // 0x180b62329: mov rdi, qword ptr [rbp - 0x80]
    rdi = v3385;

    // 0x180b6232d: sub rdi, r8
    rdi = t271;

    // 0x180b62334: mov rsi, r14
    rsi = v6978;

    // 0x180b62337: imul rsi, rdi
    rsi = t272;

    // 0x180b6233b: lea rdi, [rsi + r8]
    rdi = t273;

    // 0x180b6233f: sub rax, rdi
    rax = t274;

    // 0x180b6234c: add r13, rax
    r13 = t275;

    // 0x180b6234f: imul r13, rcx
    r13 = t276;

    // 0x180b6235d: mov r11, qword ptr [rbp - 0x88]
    r11 = v2794;

    // 0x180b62364: and rax, r11
    rax = t277;

    // 0x180b62367: add rax, rax
    rax = t278;

    // 0x180b62374: lea r9, [r11 + rcx]
    r9 = t279;

    // 0x180b62378: mov r10, r9
    r10 = v7294;

    // 0x180b6237b: sub r9, rax
    r9 = t280;

    // 0x180b6237e: mov rax, qword ptr [rbp - 0x20]
    rax = v3359;

    // 0x180b62382: mov r8, qword ptr [rbp - 0x60]
    r8 = v3489;

    // 0x180b62386: sub rax, r8
    rax = v7306;

    // 0x180b6238c: mov r14b, byte ptr [rbp - 1]
    r14 = t281;

    // 0x180b62399: or rbx, r12
    rbx = v7331;

    // 0x180b623a0: imul rax, rbx
    rax = v7310;

    // 0x180b623a4: add rax, r8
    rax = v7356;

    // 0x180b623b5: and r10, rbx
    r10 = t282;

    // 0x180b623b8: mov rax, r11
    rax = v7275;

    // 0x180b623bb: mov r15, r11
    r15 = v7275;

    // 0x180b623be: shr r15, 0x25
    r15 = t283;

    // 0x180b623c2: shr rax, 0x24
    rax = t284;

    // 0x180b623c6: and eax, 0x43e33c9
    rax = t285;

    // 0x180b623ce: adc r15d, 0
    r15 = t286;

    // 0x180b623d2: and r9, rbx
    r9 = t287;

    // 0x180b623d8: sbb r15d, eax
    r15 = t288;

    // 0x180b623db: add r15d, 0x61f19e4
    r15 = t289;

    // 0x180b623e2: shl r15, 0x25
    r15 = t290;

    // 0x180b623e6: or r15, r9
    r15 = t291;

    // 0x180b623f3: add rcx, qword ptr [rbp - 0xd0]
    rcx = t292;

    // 0x180b623fa: mov r9, r15
    r9 = v7471;

    // 0x180b623fd: sub r9, rdi
    r9 = t293;

    // 0x180b62400: sub r9, r13
    r9 = t294;

    // 0x180b62408: lea rbx, [rdi + r13]
    rbx = t295;

    // 0x180b6240c: add rbx, r9
    rbx = v7510;

    // 0x180b62419: and rcx, r11
    rcx = t296;

    // 0x180b62422: setne r10b
    r10 = t297;

    // 0x180b62426: add r10d, dword ptr [rbp - 0xe8]
    r10 = t298;

    // 0x180b6242d: mov rax, qword ptr [rbp - 0xe0]
    rax = v5389;

    // 0x180b62434: or eax, 0x3f
    rax = t299;

    // 0x180b62437: mov r11, qword ptr [rbp - 0xd8]
    r11 = v5307;

    // 0x180b62441: sbb r10d, eax
    r10 = t300;

    // 0x180b62444: sub r11, rdi
    r11 = t301;

    // 0x180b62447: add r10d, 0xa2513e2
    r10 = t302;

    // 0x180b6244e: shl r10, 0x22
    r10 = t303;

    // 0x180b62452: add r11, r10
    r11 = t304;

    // 0x180b62455: sub r11, r13
    r11 = t305;

    // 0x180b62458: add r13, rsi
    r13 = t306;

    // 0x180b6245b: mov rcx, qword ptr [rbp - 0x80]
    rcx = v7224;

    // 0x180b6245f: sub rcx, r13
    rcx = t307;

    // 0x180b62462: sub r11, r9
    r11 = v7616;

    // 0x180b62465: sub rcx, r9
    rcx = v7634;

    // 0x180b6246d: add rbx, r11
    rbx = v7512;

    // 0x180b62470: sub rcx, r11
    rcx = v7650;

    // 0x180b6247e: add rcx, rbx
    rcx = v7662;

    // 0x180b62481: mov r8, rcx
    r8 = v7693;

    // 0x180b6248e: mov rdi, qword ptr [rbp - 0x98]
    rdi = v3398;

    // 0x180b62495: imul rcx, rdi
    rcx = t308;

    // 0x180b6249d: add rcx, rdi
    rcx = v7705;

    // 0x180b624a0: mov r9, qword ptr [rbp - 0xf8]
    r9 = v4164;

    // 0x180b624a7: add r9, qword ptr [rbp - 0x118]
    r9 = t309;

    // 0x180b624ae: mov bl, byte ptr [rbp - 2]
    rbx = t310;

    // 0x180b624b1: mov r10d, r14d
    r10 = t311;

    // 0x180b624b4: or r10b, bl
    r10 = t312;

    // 0x180b624b7: mov rax, qword ptr [rbp - 0xc8]
    rax = v6294;

    // 0x180b624c2: mov rsi, qword ptr [rbp - 0xf0]
    rsi = v2792;

    // 0x180b624c9: mov rax, qword ptr [rbp - 0x28]
    rax = v6912;

    // 0x180b624d0: mov rax, qword ptr [rbp - 0x20]
    rax = v7360;

    // 0x180b624ea: setne dl
    rdx = t313;

    // 0x180b624fe: mov r8, rax
    r8 = v7819;

    // 0x180b6250f: imul r11, qword ptr [rbp - 0x70]
    r11 = t314;

    // 0x180b6251e: add rdi, r11
    rdi = t315;

    // 0x180b62521: imul rdi, qword ptr [rbp - 0x38]
    rdi = v7848;

    // 0x180b62526: sub r11, rdi
    r11 = t316;

    // 0x180b62533: add r14, r11
    r14 = t317;

    // 0x180b62536: imul r14, qword ptr [rbp - 0x30]
    r14 = t318;

    // 0x180b6253b: sub r11, r14
    r11 = t319;

    // 0x180b62548: add r13, r11
    r13 = t320;

    // 0x180b62550: or dl, bl
    rdx = t313;

    // 0x180b62552: and dl, r10b
    rdx = t313;

    // 0x180b62555: sub r11, r13
    r11 = v7882;

    // 0x180b62562: add rbx, r11
    rbx = t321;

    // 0x180b62565: mov rax, qword ptr [rbp - 0x18]
    rax = v6729;

    // 0x180b62574: mov r12, qword ptr [rbp - 0x60]
    r12 = v3489;

    // 0x180b62578: lea rcx, [r8 + r12]
    rcx = v7827;

    // 0x180b6257c: imul rcx, rdx
    rcx = v7955;

    // 0x180b62580: mov r8, qword ptr [rbp - 0xb0]
    r8 = v6910;

    // 0x180b62587: or rdx, r8
    rdx = v7951;

    // 0x180b6258a: mov rax, r9
    rax = v7725;

    // 0x180b6258d: imul rax, rdx
    rax = v7970;

    // 0x180b62591: add rax, qword ptr [rbp - 0x110]
    rax = t322;

    // 0x180b6259f: mov r10, qword ptr [rbp - 0x68]
    r10 = v2920;

    // 0x180b625a3: mov rax, qword ptr [rbp - 0x120]
    rax = v3437;

    // 0x180b625aa: sub rax, r10
    rax = t323;

    // 0x180b625ad: sub rax, qword ptr [rbp - 0x100]
    rax = t324;

    // 0x180b625be: add r9, rax
    r9 = t325;

    // 0x180b625c1: imul r9, qword ptr [rbp - 0x58]
    r9 = v8017;

    // 0x180b625c6: mov rax, qword ptr [rbp - 0x50]
    rax = v4814;

    // 0x180b625ca: add rax, r10
    rax = t326;

    // 0x180b625cd: add rax, r9
    rax = t327;

    // 0x180b625d7: mov rax, qword ptr [rbp - 0x78]
    rax = v3450;

    // 0x180b625db: sub rax, r15
    rax = t328;

    // 0x180b625de: imul rax, rdx
    rax = v8060;

    // 0x180b625e2: add rax, r15
    rax = t329;

    // 0x180b625f6: mov rdx, qword ptr [rbp - 0x128]
    rdx = v3463;

    // 0x180b62605: add rax, rdx
    rax = v8093;

    // 0x180b6261d: add rax, qword ptr [rbp - 0x20]
    rax = v7819;

    // 0x180b6262f: add rcx, rax
    rcx = v8152;

    // 0x180b62639: mov rcx, qword ptr [rbp - 0x48]
    rcx = v5536;

    // 0x180b6263d: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v6818;

    // 0x180b62644: sub rdx, rcx
    rdx = t330;

    // 0x180b62651: add rax, rdx
    rax = t331;

    // 0x180b62654: add rcx, qword ptr [rbp - 0xa8]
    rcx = t332;

    // 0x180b6265b: mov rdx, rcx
    rdx = v8197;

    // 0x180b62668: add rcx, rdx
    rcx = t333;

    // 0x180b6266f: add rcx, rax
    rcx = v8209;

    // 0x180b62679: sub r11, rbx
    r11 = v7918;

    // 0x180b62686: add rax, r11
    rax = t334;

    // 0x180b6268d: add rdi, qword ptr [rbp - 0x130]
    rdi = t335;

    // 0x180b62694: add rdi, r14
    rdi = t336;

    // 0x180b62697: add rdi, r13
    rdi = v8270;

    // 0x180b6269a: add rdi, rbx
    rdi = v8278;

    // 0x180b6269d: add rdi, rax
    rdi = v8286;

    // 0x180b626aa: add rax, rdi
    rax = t337;

    // 0x180b626ad: add rax, qword ptr [rbp - 0x28]
    rax = t338;

    // 0x180b626b1: mov r12, rsi
    r12 = v7754;

    // 0x180b626bb: pop rbp
    rbp = v2057;

    // 0x1803b359c: mov rsp, r12
    rsp = v8320;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v7769;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v7203;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v7701;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v7715;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v7976;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v8039;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v8072;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v8103;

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
    rax = v8156;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x180185a9d: mov rsi, rdx
    rsi = v8364;

    // 0x180185aa0: mov rbx, rcx
    rbx = v8362;

    // 0x180185aad: mov rdx, rcx
    rdx = v8362;

    // 0x180185ab0: imul rdx, rax
    rdx = t339;

    // 0x180185ab4: mov r15, rdx
    r15 = v8514;

    // 0x180185ab7: shr r15, 0x20
    r15 = t340;

    // 0x180185abb: mov rcx, rdx
    rcx = v8514;

    // 0x180185abe: shr rcx, 0x3c
    rcx = t341;

    // 0x180185ac2: shr r15, cl
    r15 = t342;

    // 0x180185ac5: xor r15, rdx
    r15 = t343;

    // 0x180185ac8: imul r15, rax
    r15 = t344;

    // 0x180185acc: xor r15, rbx
    r15 = t345;

    // 0x180185ad9: imul rax, r15
    rax = t346;

    // 0x180185ae4: neg rax
    rax = t347;

    // 0x180185ae7: mov rdi, qword ptr [rcx + rax]
    rdi = 0x0;

    // 0x180185af5: imul rax, r15
    rax = t348;

    // 0x180185b00: neg rax
    rax = t349;

    // 0x180185b03: mov rcx, qword ptr [rcx + rax]
    rcx = 0x0;

    // 0x180185b11: imul rax, r15
    rax = t350;

    // 0x180185b1c: neg rax
    rax = t351;

    // 0x180185b1f: mov r14, qword ptr [rdx + rax]
    r14 = 0x0;

    // 0x180185b2d: imul rax, r15
    rax = t352;

    // 0x180185b38: neg rax
    rax = t353;

    // 0x180185b3b: mov rdx, qword ptr [rdx + rax]
    rdx = 0x0;

    // 0x180185b49: imul rax, r15
    rax = t354;

    // 0x180185b57: xor r8, rbx
    r8 = t355;

    // 0x180185b5a: xor r8, rax
    r8 = t356;

    // 0x180185b67: imul rax, r15
    rax = t357;

    // 0x180185b72: sub r9, rax
    r9 = t358;

    // 0x180185b75: call r9
    rsp = 0x7fff001fef98;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t359;
    *(uint8_t*)0x7fff001fee4e = t360;
    *(uint8_t*)0x7fff001fee4d = t361;
    *(uint8_t*)0x7fff001fee4c = t362;
    *(uint8_t*)0x7fff001fee4b = t363;
    *(uint8_t*)0x7fff001fee4a = t364;
    *(uint8_t*)0x7fff001fee49 = t365;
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
    *(uint8_t*)0x7fff001fee7f = t366;
    *(uint8_t*)0x7fff001fee7e = t367;
    *(uint8_t*)0x7fff001fee7d = t368;
    *(uint8_t*)0x7fff001fee7c = t369;
    *(uint8_t*)0x7fff001fee7b = t370;
    *(uint8_t*)0x7fff001fee7a = t371;
    *(uint8_t*)0x7fff001fee79 = t372;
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
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t373;
    *(uint8_t*)0x7fff001fee26 = t374;
    *(uint8_t*)0x7fff001fee25 = t375;
    *(uint8_t*)0x7fff001fee24 = t376;
    *(uint8_t*)0x7fff001fee23 = t377;
    *(uint8_t*)0x7fff001fee22 = t378;
    *(uint8_t*)0x7fff001fee21 = t379;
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
    *(uint8_t*)0x7fff001feebf = t380;
    *(uint8_t*)0x7fff001feebe = t381;
    *(uint8_t*)0x7fff001feebd = t382;
    *(uint8_t*)0x7fff001feebc = t383;
    *(uint8_t*)0x7fff001feebb = t384;
    *(uint8_t*)0x7fff001feeba = t385;
    *(uint8_t*)0x7fff001feeb9 = t386;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t387;
    *(uint8_t*)0x7fff001feec6 = t388;
    *(uint8_t*)0x7fff001feec5 = t389;
    *(uint8_t*)0x7fff001feec4 = t390;
    *(uint8_t*)0x7fff001feec3 = t391;
    *(uint8_t*)0x7fff001feec2 = t392;
    *(uint8_t*)0x7fff001feec1 = t393;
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
    *(uint8_t*)0x7fff001feee7 = t394;
    *(uint8_t*)0x7fff001feee6 = t395;
    *(uint8_t*)0x7fff001feee5 = t396;
    *(uint8_t*)0x7fff001feee4 = t397;
    *(uint8_t*)0x7fff001feee3 = t398;
    *(uint8_t*)0x7fff001feee2 = t399;
    *(uint8_t*)0x7fff001feee1 = t400;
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
    *(uint8_t*)0x7fff001feeff = t401;
    *(uint8_t*)0x7fff001feefe = t402;
    *(uint8_t*)0x7fff001feefd = t403;
    *(uint8_t*)0x7fff001feefc = t404;
    *(uint8_t*)0x7fff001feefb = t405;
    *(uint8_t*)0x7fff001feefa = t406;
    *(uint8_t*)0x7fff001feef9 = t407;
    *(uint64_t*)0x7fff001feef8 = v2054;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v2250;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x7f;
    *(uint8_t*)0x7fff001fef04 = 0xff;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x1f;
    *(uint8_t*)0x7fff001fef01 = 0xf0;
    *(uint64_t*)0x7fff001fef00 = v2398;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t408;
    *(uint8_t*)0x7fff001fef0e = t409;
    *(uint8_t*)0x7fff001fef0d = t410;
    *(uint8_t*)0x7fff001fef0c = t411;
    *(uint8_t*)0x7fff001fef0b = t412;
    *(uint8_t*)0x7fff001fef0a = t413;
    *(uint8_t*)0x7fff001fef09 = t414;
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
    *(uint8_t*)0x7fff001fef37 = t415;
    *(uint8_t*)0x7fff001fef36 = t416;
    *(uint8_t*)0x7fff001fef35 = t417;
    *(uint8_t*)0x7fff001fef34 = t418;
    *(uint8_t*)0x7fff001fef33 = t419;
    *(uint8_t*)0x7fff001fef32 = t420;
    *(uint8_t*)0x7fff001fef31 = t421;
    *(uint64_t*)0x7fff001fef30 = v2247;

    // 0x1803901de: movups xmmword ptr [rsp + 0x108], xmm15
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint8_t*)0x7fff001fef48 = 0x0;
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
    *(uint8_t*)0x7fff001fef67 = t422;
    *(uint8_t*)0x7fff001fef66 = t423;
    *(uint8_t*)0x7fff001fef65 = t424;
    *(uint8_t*)0x7fff001fef64 = t425;
    *(uint8_t*)0x7fff001fef63 = t426;
    *(uint8_t*)0x7fff001fef62 = t427;
    *(uint8_t*)0x7fff001fef61 = t428;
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
    *(uint8_t*)0x7fff001fef7f = t429;
    *(uint8_t*)0x7fff001fef7e = t430;
    *(uint8_t*)0x7fff001fef7d = t431;
    *(uint8_t*)0x7fff001fef7c = t432;
    *(uint8_t*)0x7fff001fef7b = t433;
    *(uint8_t*)0x7fff001fef7a = t434;
    *(uint8_t*)0x7fff001fef79 = t435;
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
    *(uint8_t*)0x7fff001fef87 = 0x0;
    *(uint8_t*)0x7fff001fef86 = 0x0;
    *(uint8_t*)0x7fff001fef85 = 0x0;
    *(uint8_t*)0x7fff001fef84 = 0x0;
    *(uint8_t*)0x7fff001fef83 = 0x0;
    *(uint8_t*)0x7fff001fef82 = 0x0;
    *(uint8_t*)0x7fff001fef81 = 0x0;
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

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t436;
    *(uint8_t*)0x7fff001fefbe = t437;
    *(uint8_t*)0x7fff001fefbd = t438;
    *(uint8_t*)0x7fff001fefbc = t439;
    *(uint8_t*)0x7fff001fefbb = t440;
    *(uint8_t*)0x7fff001fefba = t441;
    *(uint8_t*)0x7fff001fefb9 = t442;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803eaff2: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x180bf389a: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x180bf38ab: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x180b6142c: push rbp
    *(uint8_t*)0x7fff001fee37 = t436;
    *(uint8_t*)0x7fff001fee36 = t437;
    *(uint8_t*)0x7fff001fee35 = t438;
    *(uint8_t*)0x7fff001fee34 = t439;
    *(uint8_t*)0x7fff001fee33 = t440;
    *(uint8_t*)0x7fff001fee32 = t441;
    *(uint8_t*)0x7fff001fee31 = t442;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180b61460: cmp r13, rax
    *(bytes<0>*)<sym> = 0x4a05cba9187feb8;

    // 0x180b6148d: mov qword ptr [rbp - 0x40], rdx
    *(uint64_t*)0x7fff001fedf0 = v2826;

    // 0x180b6149b: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xff23b234686171a3;

    // 0x180b614a2: mov byte ptr [rbp - 2], r15b
    *(uint8_t*)0x7fff001fee2e = 0x1;

    // 0x180b614b2: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xff23b234686171a4;

    // 0x180b614bb: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v2905;

    // 0x180b6156f: mov qword ptr [rbp - 0x88], r11
    *(uint8_t*)0x7fff001fedaf = t443;
    *(uint8_t*)0x7fff001fedae = t444;
    *(uint8_t*)0x7fff001fedad = t445;
    *(uint8_t*)0x7fff001fedac = t446;
    *(uint8_t*)0x7fff001fedab = t447;
    *(uint8_t*)0x7fff001fedaa = t448;
    *(uint8_t*)0x7fff001feda9 = t449;
    *(uint64_t*)0x7fff001feda8 = v2794;

    // 0x180b61598: mov qword ptr [rbp - 0x48], r12
    *(uint8_t*)0x7fff001fedef = t450;
    *(uint8_t*)0x7fff001fedee = t451;
    *(uint8_t*)0x7fff001feded = t452;
    *(uint8_t*)0x7fff001fedec = t453;
    *(uint8_t*)0x7fff001fedeb = t454;
    *(uint8_t*)0x7fff001fedea = t455;
    *(uint8_t*)0x7fff001fede9 = t456;
    *(uint64_t*)0x7fff001fede8 = v3097;

    // 0x180b615ea: cmp r11, rcx
    *(bytes<0>*)<sym> = t457;

    // 0x180b615fd: and ecx, eax
    *(bytes<0>*)<sym> = t458;

    // 0x180b615ff: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = t459;
    *(uint8_t*)0x7fff001fedc6 = t460;
    *(uint8_t*)0x7fff001fedc5 = t461;
    *(uint8_t*)0x7fff001fedc4 = t462;
    *(uint8_t*)0x7fff001fedc3 = t463;
    *(uint8_t*)0x7fff001fedc2 = t464;
    *(uint8_t*)0x7fff001fedc1 = t465;
    *(uint64_t*)0x7fff001fedc0 = v3290;

    // 0x180b61614: mov qword ptr [rbp - 0xf0], r9
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x7f;
    *(uint8_t*)0x7fff001fed44 = 0xff;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x1f;
    *(uint8_t*)0x7fff001fed41 = 0xee;
    *(uint64_t*)0x7fff001fed40 = v2792;

    // 0x180b6161f: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = t466;
    *(uint8_t*)0x7fff001fed06 = t467;
    *(uint8_t*)0x7fff001fed05 = t468;
    *(uint8_t*)0x7fff001fed04 = t469;
    *(uint8_t*)0x7fff001fed03 = t470;
    *(uint8_t*)0x7fff001fed02 = t471;
    *(uint8_t*)0x7fff001fed01 = t472;
    *(uint64_t*)0x7fff001fed00 = v3327;

    // 0x180b61629: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0x1a;
    *(uint8_t*)0x7fff001fed8e = 0x53;
    *(uint8_t*)0x7fff001fed8d = 0xdb;
    *(uint8_t*)0x7fff001fed8c = 0xf7;
    *(uint8_t*)0x7fff001fed8b = 0xfe;
    *(uint8_t*)0x7fff001fed8a = 0x7a;
    *(uint8_t*)0x7fff001fed89 = 0x3e;
    *(uint64_t*)0x7fff001fed88 = v3346;

    // 0x180b61634: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t473;
    *(uint8_t*)0x7fff001fee16 = t474;
    *(uint8_t*)0x7fff001fee15 = t475;
    *(uint8_t*)0x7fff001fee14 = t476;
    *(uint8_t*)0x7fff001fee13 = t477;
    *(uint8_t*)0x7fff001fee12 = t478;
    *(uint8_t*)0x7fff001fee11 = t479;
    *(uint64_t*)0x7fff001fee10 = v3359;

    // 0x180b6163c: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = t480;
    *(uint8_t*)0x7fff001fed2e = t481;
    *(uint8_t*)0x7fff001fed2d = t482;
    *(uint8_t*)0x7fff001fed2c = t483;
    *(uint8_t*)0x7fff001fed2b = t484;
    *(uint8_t*)0x7fff001fed2a = t485;
    *(uint8_t*)0x7fff001fed29 = t486;
    *(uint64_t*)0x7fff001fed28 = v3372;

    // 0x180b6164a: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t487;
    *(uint8_t*)0x7fff001fedb6 = t488;
    *(uint8_t*)0x7fff001fedb5 = t489;
    *(uint8_t*)0x7fff001fedb4 = t490;
    *(uint8_t*)0x7fff001fedb3 = t491;
    *(uint8_t*)0x7fff001fedb2 = t492;
    *(uint8_t*)0x7fff001fedb1 = t493;
    *(uint64_t*)0x7fff001fedb0 = v3385;

    // 0x180b61655: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = t494;
    *(uint8_t*)0x7fff001fed9e = t495;
    *(uint8_t*)0x7fff001fed9d = t496;
    *(uint8_t*)0x7fff001fed9c = t497;
    *(uint8_t*)0x7fff001fed9b = t498;
    *(uint8_t*)0x7fff001fed9a = t499;
    *(uint8_t*)0x7fff001fed99 = t500;
    *(uint64_t*)0x7fff001fed98 = v3398;

    // 0x180b61663: mov qword ptr [rbp - 0x118], r8
    *(uint8_t*)0x7fff001fed1f = t501;
    *(uint8_t*)0x7fff001fed1e = t502;
    *(uint8_t*)0x7fff001fed1d = t503;
    *(uint8_t*)0x7fff001fed1c = t504;
    *(uint8_t*)0x7fff001fed1b = t505;
    *(uint8_t*)0x7fff001fed1a = t506;
    *(uint8_t*)0x7fff001fed19 = t507;
    *(uint64_t*)0x7fff001fed18 = v3411;

    // 0x180b61671: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v3424;

    // 0x180b6167c: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = t508;
    *(uint8_t*)0x7fff001fed16 = t509;
    *(uint8_t*)0x7fff001fed15 = t510;
    *(uint8_t*)0x7fff001fed14 = t511;
    *(uint8_t*)0x7fff001fed13 = t512;
    *(uint8_t*)0x7fff001fed12 = t513;
    *(uint8_t*)0x7fff001fed11 = t514;
    *(uint64_t*)0x7fff001fed10 = v3437;

    // 0x180b6168a: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t515;
    *(uint8_t*)0x7fff001fedbe = t516;
    *(uint8_t*)0x7fff001fedbd = t517;
    *(uint8_t*)0x7fff001fedbc = t518;
    *(uint8_t*)0x7fff001fedbb = t519;
    *(uint8_t*)0x7fff001fedba = t520;
    *(uint8_t*)0x7fff001fedb9 = t521;
    *(uint64_t*)0x7fff001fedb8 = v3450;

    // 0x180b61695: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x60;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x4;
    *(uint64_t*)0x7fff001fed08 = v3463;

    // 0x180b616a3: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t522;
    *(uint8_t*)0x7fff001fee26 = t523;
    *(uint8_t*)0x7fff001fee25 = t524;
    *(uint8_t*)0x7fff001fee24 = t525;
    *(uint8_t*)0x7fff001fee23 = t526;
    *(uint8_t*)0x7fff001fee22 = t527;
    *(uint8_t*)0x7fff001fee21 = t528;
    *(uint64_t*)0x7fff001fee20 = v3476;

    // 0x180b616ae: mov ecx, dword ptr [rcx + 0x178]
    *(bytes<0>*)<sym> = t529;

    // 0x180b616b4: mov dword ptr [rbp - 0x38], ecx
    *(uint8_t*)0x7fff001fedfb = t440;
    *(uint8_t*)0x7fff001fedfa = t441;
    *(uint8_t*)0x7fff001fedf9 = t442;
    *(uint32_t*)0x7fff001fedf8 = v3491;

    // 0x180b616c1: mov dword ptr [rcx + rdi], eax
    *(uint8_t*)0x4b = t526;
    *(uint8_t*)0x4a = t527;
    *(uint8_t*)0x49 = t528;
    *(uint8_t*)0x48 = t530;
    *(uint32_t*)0x48 = t531;

    // 0x180b61710: cmp r13, r11
    *(bytes<0>*)<sym> = 0xe66f5f9e7fdc453b;

    // 0x180b61724: cmp r13, r11
    *(bytes<0>*)<sym> = 0xe66f5f9e7fdc453c;

    // 0x180b6174c: mov esi, r15d
    *(bytes<0>*)<sym> = t532;

    // 0x180b6175d: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v3654;

    // 0x180b61774: mov qword ptr [rbp - 0x90], rsi
    *(uint8_t*)0x7fff001feda7 = 0x3f;
    *(uint8_t*)0x7fff001feda6 = 0xf0;
    *(uint8_t*)0x7fff001feda5 = 0xcd;
    *(uint8_t*)0x7fff001feda4 = 0x88;
    *(uint8_t*)0x7fff001feda3 = 0x4d;
    *(uint8_t*)0x7fff001feda2 = 0x56;
    *(uint8_t*)0x7fff001feda1 = 0xd6;
    *(uint64_t*)0x7fff001feda0 = v3691;

    // 0x180b61788: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = 0x2;
    *(uint8_t*)0x7fff001fed96 = 0xc1;
    *(uint8_t*)0x7fff001fed95 = 0x8c;
    *(uint8_t*)0x7fff001fed94 = 0x84;
    *(uint8_t*)0x7fff001fed93 = 0x7c;
    *(uint8_t*)0x7fff001fed92 = 0x8b;
    *(uint8_t*)0x7fff001fed91 = 0x6c;
    *(uint64_t*)0x7fff001fed90 = v3711;

    // 0x180b61799: mov qword ptr [rsi + rcx], rax
    *(uint64_t*)0x7fff001fecf0 = v3711;

    // 0x180b617c7: mov qword ptr [rbp - 0x68], r14
    *(uint8_t*)0x7fff001fedcf = t533;
    *(uint8_t*)0x7fff001fedce = t534;
    *(uint8_t*)0x7fff001fedcd = t535;
    *(uint8_t*)0x7fff001fedcc = t536;
    *(uint8_t*)0x7fff001fedcb = t537;
    *(uint8_t*)0x7fff001fedca = t538;
    *(uint8_t*)0x7fff001fedc9 = t539;
    *(uint64_t*)0x7fff001fedc8 = v2920;

    // 0x180b61812: mov qword ptr [rsi + rcx], r15
    *(uint8_t*)0x7fff001fecf7 = t540;
    *(uint8_t*)0x7fff001fecf6 = t541;
    *(uint8_t*)0x7fff001fecf5 = t542;
    *(uint8_t*)0x7fff001fecf4 = t543;
    *(uint8_t*)0x7fff001fecf3 = t544;
    *(uint8_t*)0x7fff001fecf2 = t545;
    *(uint8_t*)0x7fff001fecf1 = t546;
    *(uint64_t*)0x7fff001fecf0 = v3851;

    // 0x180b618c8: mov qword ptr [rax + r11], rsi
    *(uint8_t*)0x7fff001fecf7 = t547;
    *(uint8_t*)0x7fff001fecf6 = t548;
    *(uint8_t*)0x7fff001fecf5 = t549;
    *(uint8_t*)0x7fff001fecf4 = t550;
    *(uint8_t*)0x7fff001fecf3 = t551;
    *(uint8_t*)0x7fff001fecf2 = t552;
    *(uint8_t*)0x7fff001fecf1 = t553;
    *(uint64_t*)0x7fff001fecf0 = v4008;

    // 0x180b61905: cmp r15, 8
    *(bytes<0>*)<sym> = 0x0;

    // 0x180b6194f: mov qword ptr [rbp - 0x60], r9
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v3489;

    // 0x180b61956: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = 0xfa;
    *(uint8_t*)0x7fff001fed3e = 0xbc;
    *(uint8_t*)0x7fff001fed3d = 0x61;
    *(uint8_t*)0x7fff001fed3c = 0x9e;
    *(uint8_t*)0x7fff001fed3b = 0x7c;
    *(uint8_t*)0x7fff001fed3a = 0x57;
    *(uint8_t*)0x7fff001fed39 = 0x6b;
    *(uint64_t*)0x7fff001fed38 = v4164;

    // 0x180b61964: mov qword ptr [rbp - 0x110], r8
    *(uint8_t*)0x7fff001fed27 = 0x5;
    *(uint8_t*)0x7fff001fed26 = 0x43;
    *(uint8_t*)0x7fff001fed25 = 0x9e;
    *(uint8_t*)0x7fff001fed24 = 0x61;
    *(uint8_t*)0x7fff001fed23 = 0x83;
    *(uint8_t*)0x7fff001fed22 = 0xa8;
    *(uint8_t*)0x7fff001fed21 = 0x94;
    *(uint64_t*)0x7fff001fed20 = v4174;

    // 0x180b6196b: mov qword ptr [r15 + rax], rsi
    *(uint64_t*)0x7fff001fecf0 = v4228;

    // 0x180b619eb: mov qword ptr [rsi + r11], r15
    *(uint64_t*)0x7fff001fecf0 = v4367;

    // 0x180b61a3a: mov word ptr [rsi + rax], cx
    *(uint16_t*)0x7fff001fecf0 = 0x1c1b;

    // 0x180b61a94: mov qword ptr [rsi + rcx], rax
    *(uint64_t*)0x7fff001fecf0 = v4567;

    // 0x180b61b01: movups xmmword ptr [rcx + rax], xmm0
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint8_t*)0x7fff001fecf8 = 0x0;
    *(uint128_t*)0x7fff001fecf0 = 0x0;

    // 0x180b61b57: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = 0x4a;
    *(uint8_t*)0x7fff001fed36 = 0x8;
    *(uint8_t*)0x7fff001fed35 = 0xdf;
    *(uint8_t*)0x7fff001fed34 = 0x3b;
    *(uint8_t*)0x7fff001fed33 = 0xb1;
    *(uint8_t*)0x7fff001fed32 = 0x22;
    *(uint8_t*)0x7fff001fed31 = 0x59;
    *(uint64_t*)0x7fff001fed30 = v4794;

    // 0x180b61b6b: mov qword ptr [rbp - 0x50], rsi
    *(uint8_t*)0x7fff001fede7 = 0x1e;
    *(uint8_t*)0x7fff001fede6 = 0x68;
    *(uint8_t*)0x7fff001fede5 = 0x92;
    *(uint8_t*)0x7fff001fede4 = 0xf8;
    *(uint8_t*)0x7fff001fede3 = 0x28;
    *(uint8_t*)0x7fff001fede2 = 0xf9;
    *(uint8_t*)0x7fff001fede1 = 0x75;
    *(uint64_t*)0x7fff001fede0 = v4814;

    // 0x180b61b87: movups xmmword ptr [rax + rdx], xmm0
    *(uint8_t*)0x5f = 0x0;
    *(uint8_t*)0x5e = 0x0;
    *(uint8_t*)0x5d = 0x0;
    *(uint8_t*)0x5c = 0x0;
    *(uint8_t*)0x5b = 0x0;
    *(uint8_t*)0x5a = 0x0;
    *(uint8_t*)0x59 = 0x0;
    *(uint8_t*)0x58 = 0x0;
    *(uint8_t*)0x57 = 0x0;
    *(uint8_t*)0x56 = 0x0;
    *(uint8_t*)0x55 = 0x0;
    *(uint8_t*)0x54 = 0x0;
    *(uint8_t*)0x53 = 0x0;
    *(uint8_t*)0x52 = 0x0;
    *(uint8_t*)0x51 = 0x0;
    *(uint128_t*)0x50 = 0x0;

    // 0x180b61bc6: mov qword ptr [rcx + r12], rdx
    *(uint64_t*)0x7fff001fecf0 = v4932;

    // 0x180b61c3e: mov qword ptr [rcx + rdx], rsi
    *(uint64_t*)0x7fff001fecf0 = v5064;

    // 0x180b61cc7: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = t554;
    *(uint8_t*)0x7fff001fed66 = t555;
    *(uint8_t*)0x7fff001fed65 = t556;
    *(uint8_t*)0x7fff001fed64 = t557;
    *(uint8_t*)0x7fff001fed63 = t558;
    *(uint8_t*)0x7fff001fed62 = t559;
    *(uint8_t*)0x7fff001fed61 = t560;
    *(uint64_t*)0x7fff001fed60 = v5207;

    // 0x180b61cdc: and eax, 0x144a2747
    *(bytes<0>*)<sym> = t561;

    // 0x180b61ce1: sub r9d, eax
    *(bytes<0>*)<sym> = t562;

    // 0x180b61cef: mov qword ptr [rbp - 0x28], r10
    *(uint64_t*)0x7fff001fee08 = v3616;

    // 0x180b61d17: mov qword ptr [rbp - 0xd8], r10
    *(uint8_t*)0x7fff001fed5f = t563;
    *(uint8_t*)0x7fff001fed5e = t564;
    *(uint8_t*)0x7fff001fed5d = t565;
    *(uint8_t*)0x7fff001fed5c = t566;
    *(uint8_t*)0x7fff001fed5b = t567;
    *(uint8_t*)0x7fff001fed5a = t568;
    *(uint8_t*)0x7fff001fed59 = t569;
    *(uint64_t*)0x7fff001fed58 = v5307;

    // 0x180b61d25: cmp rdx, rax
    *(bytes<0>*)<sym> = t570;

    // 0x180b61d28: adc r9d, 0
    *(bytes<0>*)<sym> = t571;

    // 0x180b61d2f: mov dword ptr [r15 + r12], eax
    *(uint8_t*)0x7fff001fecf3 = t440;
    *(uint8_t*)0x7fff001fecf2 = t441;
    *(uint8_t*)0x7fff001fecf1 = t442;
    *(uint32_t*)0x7fff001fecf0 = v3491;

    // 0x180b61d33: cmp rdx, r10
    *(bytes<0>*)<sym> = t572;

    // 0x180b61d36: sbb r9d, 0
    *(bytes<0>*)<sym> = t573;

    // 0x180b61d3a: mov qword ptr [rbp - 0xe8], r9
    *(uint8_t*)0x7fff001fed4f = t574;
    *(uint8_t*)0x7fff001fed4e = t575;
    *(uint8_t*)0x7fff001fed4d = t576;
    *(uint8_t*)0x7fff001fed4c = t577;
    *(uint8_t*)0x7fff001fed4b = t578;
    *(uint8_t*)0x7fff001fed4a = t579;
    *(uint8_t*)0x7fff001fed49 = t580;
    *(uint64_t*)0x7fff001fed48 = v5369;

    // 0x180b61d41: lea edx, [r9 + 0xa2513a3]
    *(bytes<0>*)<sym> = t581;

    // 0x180b61d48: mov qword ptr [rbp - 0xe0], rdx
    *(uint8_t*)0x7fff001fed57 = t582;
    *(uint8_t*)0x7fff001fed56 = t583;
    *(uint8_t*)0x7fff001fed55 = t584;
    *(uint8_t*)0x7fff001fed54 = t585;
    *(uint8_t*)0x7fff001fed53 = t586;
    *(uint8_t*)0x7fff001fed52 = t587;
    *(uint8_t*)0x7fff001fed51 = t588;
    *(uint64_t*)0x7fff001fed50 = v5389;

    // 0x180b61dbf: mov qword ptr [rbp - 0x48], r9
    *(uint8_t*)0x7fff001fedef = t589;
    *(uint8_t*)0x7fff001fedee = t590;
    *(uint8_t*)0x7fff001feded = t591;
    *(uint8_t*)0x7fff001fedec = t592;
    *(uint8_t*)0x7fff001fedeb = t593;
    *(uint8_t*)0x7fff001fedea = t594;
    *(uint8_t*)0x7fff001fede9 = t595;
    *(uint64_t*)0x7fff001fede8 = v5536;

    // 0x180b61e9c: mov qword ptr [rbp - 0x38], r10
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v5793;

    // 0x180b61ee7: mov qword ptr [rsi + rax], rdx
    *(uint8_t*)0x7fff001fecf7 = t596;
    *(uint8_t*)0x7fff001fecf6 = t597;
    *(uint8_t*)0x7fff001fecf5 = t598;
    *(uint8_t*)0x7fff001fecf4 = t599;
    *(uint8_t*)0x7fff001fecf3 = t600;
    *(uint8_t*)0x7fff001fecf2 = t601;
    *(uint8_t*)0x7fff001fecf1 = t602;
    *(uint64_t*)0x7fff001fecf0 = v5437;

    // 0x180b61eeb: and r12d, r11d
    *(bytes<0>*)<sym> = t603;

    // 0x180b61eee: mov qword ptr [rbp - 0x30], r12
    *(uint8_t*)0x7fff001fee07 = t604;
    *(uint8_t*)0x7fff001fee06 = t605;
    *(uint8_t*)0x7fff001fee05 = t606;
    *(uint8_t*)0x7fff001fee04 = t607;
    *(uint8_t*)0x7fff001fee03 = t608;
    *(uint8_t*)0x7fff001fee02 = t609;
    *(uint8_t*)0x7fff001fee01 = t610;
    *(uint64_t*)0x7fff001fee00 = v5897;

    // 0x180b61fda: mov qword ptr [rbp - 0xc0], rdx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v6181;

    // 0x180b61fe8: mov qword ptr [rbp - 0x40], rdi
    *(uint8_t*)0x7fff001fedf7 = 0xff;
    *(uint8_t*)0x7fff001fedf6 = 0x69;
    *(uint8_t*)0x7fff001fedf5 = 0xf0;
    *(uint8_t*)0x7fff001fedf4 = 0xeb;
    *(uint8_t*)0x7fff001fedf3 = 0xfb;
    *(uint8_t*)0x7fff001fedf2 = 0x6f;
    *(uint8_t*)0x7fff001fedf1 = 0x9f;
    *(uint64_t*)0x7fff001fedf0 = v6198;

    // 0x180b62034: mov qword ptr [rbp - 0xc8], rsi
    *(uint8_t*)0x7fff001fed6f = 0x33;
    *(uint8_t*)0x7fff001fed6e = 0x83;
    *(uint8_t*)0x7fff001fed6d = 0x58;
    *(uint8_t*)0x7fff001fed6c = 0x80;
    *(uint8_t*)0x7fff001fed6b = 0xe3;
    *(uint8_t*)0x7fff001fed6a = 0xb0;
    *(uint8_t*)0x7fff001fed69 = 0xbe;
    *(uint64_t*)0x7fff001fed68 = v6294;

    // 0x180b6206a: mov qword ptr [rbp - 0x10], r8
    *(uint64_t*)0x7fff001fee20 = v6356;

    // 0x180b6217d: mov byte ptr [rbp - 1], al
    *(uint8_t*)0x7fff001fee2f = 0xb6;

    // 0x180b621a2: mov qword ptr [rbp - 0x18], r14
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v6729;

    // 0x180b621e3: mov qword ptr [rbp - 0xb8], r15
    *(uint8_t*)0x7fff001fed7f = t611;
    *(uint8_t*)0x7fff001fed7e = t612;
    *(uint8_t*)0x7fff001fed7d = t613;
    *(uint8_t*)0x7fff001fed7c = t614;
    *(uint8_t*)0x7fff001fed7b = t615;
    *(uint8_t*)0x7fff001fed7a = t616;
    *(uint8_t*)0x7fff001fed79 = t617;
    *(uint64_t*)0x7fff001fed78 = v6818;

    // 0x180b62227: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t618;
    *(uint8_t*)0x7fff001fee0e = t619;
    *(uint8_t*)0x7fff001fee0d = t620;
    *(uint8_t*)0x7fff001fee0c = t621;
    *(uint8_t*)0x7fff001fee0b = t622;
    *(uint8_t*)0x7fff001fee0a = t623;
    *(uint8_t*)0x7fff001fee09 = t624;
    *(uint64_t*)0x7fff001fee08 = v6912;

    // 0x180b62236: mov qword ptr [rbp - 0x10], rbx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6933;

    // 0x180b62330: mov qword ptr [rbp - 0x80], rdi
    *(uint8_t*)0x7fff001fedb7 = t625;
    *(uint8_t*)0x7fff001fedb6 = t626;
    *(uint8_t*)0x7fff001fedb5 = t627;
    *(uint8_t*)0x7fff001fedb4 = t628;
    *(uint8_t*)0x7fff001fedb3 = t629;
    *(uint8_t*)0x7fff001fedb2 = t630;
    *(uint8_t*)0x7fff001fedb1 = t631;
    *(uint64_t*)0x7fff001fedb0 = v7224;

    // 0x180b6239c: mov qword ptr [rbp - 0x58], rbx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v7338;

    // 0x180b623a7: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t632;
    *(uint8_t*)0x7fff001fee16 = t633;
    *(uint8_t*)0x7fff001fee15 = t634;
    *(uint8_t*)0x7fff001fee14 = t635;
    *(uint8_t*)0x7fff001fee13 = t636;
    *(uint8_t*)0x7fff001fee12 = t637;
    *(uint8_t*)0x7fff001fee11 = t638;
    *(uint64_t*)0x7fff001fee10 = v7360;

    // 0x180b623c6: and eax, 0x43e33c9
    *(bytes<0>*)<sym> = t639;

    // 0x180b623cb: cmp r10, rcx
    *(bytes<0>*)<sym> = t640;

    // 0x180b623ce: adc r15d, 0
    *(bytes<0>*)<sym> = t641;

    // 0x180b623d5: cmp r10, r9
    *(bytes<0>*)<sym> = t642;

    // 0x180b623d8: sbb r15d, eax
    *(bytes<0>*)<sym> = t643;

    // 0x180b623db: add r15d, 0x61f19e4
    *(bytes<0>*)<sym> = t644;

    // 0x180b6241f: cmp rcx, r11
    *(bytes<0>*)<sym> = t645;

    // 0x180b62426: add r10d, dword ptr [rbp - 0xe8]
    *(bytes<0>*)<sym> = t646;

    // 0x180b62434: or eax, 0x3f
    *(bytes<0>*)<sym> = t647;

    // 0x180b6243e: cmp rcx, r11
    *(bytes<0>*)<sym> = t648;

    // 0x180b62441: sbb r10d, eax
    *(bytes<0>*)<sym> = t649;

    // 0x180b62447: add r10d, 0xa2513e2
    *(bytes<0>*)<sym> = t650;

    // 0x180b62473: mov qword ptr [rbp - 0xb0], r12
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v6910;

    // 0x180b624b1: mov r10d, r14d
    *(bytes<0>*)<sym> = t651;

    // 0x180b624cd: mov qword ptr [rsi], rax
    *(uint8_t*)0x7fff001fee47 = t652;
    *(uint8_t*)0x7fff001fee46 = t653;
    *(uint8_t*)0x7fff001fee45 = t654;
    *(uint8_t*)0x7fff001fee44 = t655;
    *(uint8_t*)0x7fff001fee43 = t656;
    *(uint8_t*)0x7fff001fee42 = t657;
    *(uint8_t*)0x7fff001fee41 = t658;
    *(uint64_t*)0x7fff001fee40 = v7756;

    // 0x180b624d4: mov qword ptr [rsi + 0x38], rax
    *(uint8_t*)0x7fff001fee7f = t659;
    *(uint8_t*)0x7fff001fee7e = t660;
    *(uint8_t*)0x7fff001fee7d = t661;
    *(uint8_t*)0x7fff001fee7c = t662;
    *(uint8_t*)0x7fff001fee7b = t663;
    *(uint8_t*)0x7fff001fee7a = t664;
    *(uint8_t*)0x7fff001fee79 = t665;
    *(uint64_t*)0x7fff001fee78 = v7769;

    // 0x180b624d8: mov qword ptr [rsi + 0x78], rdx
    *(uint8_t*)0x7fff001feebf = t666;
    *(uint8_t*)0x7fff001feebe = t667;
    *(uint8_t*)0x7fff001feebd = t668;
    *(uint8_t*)0x7fff001feebc = t669;
    *(uint8_t*)0x7fff001feebb = t670;
    *(uint8_t*)0x7fff001feeba = t671;
    *(uint8_t*)0x7fff001feeb9 = t672;
    *(uint64_t*)0x7fff001feeb8 = v7203;

    // 0x180b624dc: mov qword ptr [rsi + 0x80], r8
    *(uint8_t*)0x7fff001feec7 = t673;
    *(uint8_t*)0x7fff001feec6 = t674;
    *(uint8_t*)0x7fff001feec5 = t675;
    *(uint8_t*)0x7fff001feec4 = t676;
    *(uint8_t*)0x7fff001feec3 = t677;
    *(uint8_t*)0x7fff001feec2 = t678;
    *(uint8_t*)0x7fff001feec1 = t679;
    *(uint64_t*)0x7fff001feec0 = v7701;

    // 0x180b624e3: mov qword ptr [rsi + 0xa0], rcx
    *(uint8_t*)0x7fff001feee7 = t680;
    *(uint8_t*)0x7fff001feee6 = t681;
    *(uint8_t*)0x7fff001feee5 = t682;
    *(uint8_t*)0x7fff001feee4 = t683;
    *(uint8_t*)0x7fff001feee3 = t684;
    *(uint8_t*)0x7fff001feee2 = t685;
    *(uint8_t*)0x7fff001feee1 = t686;
    *(uint64_t*)0x7fff001feee0 = v7715;

    // 0x180b62501: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0xfd;
    *(uint8_t*)0x7fff001fee16 = 0x3e;
    *(uint8_t*)0x7fff001fee15 = 0x73;
    *(uint8_t*)0x7fff001fee14 = 0x7b;
    *(uint8_t*)0x7fff001fee13 = 0x83;
    *(uint8_t*)0x7fff001fee12 = 0x74;
    *(uint8_t*)0x7fff001fee11 = 0x93;
    *(uint64_t*)0x7fff001fee10 = v7819;

    // 0x180b62598: mov qword ptr [rsi + 0xb8], rax
    *(uint8_t*)0x7fff001feeff = t687;
    *(uint8_t*)0x7fff001feefe = t688;
    *(uint8_t*)0x7fff001feefd = t689;
    *(uint8_t*)0x7fff001feefc = t690;
    *(uint8_t*)0x7fff001feefb = t691;
    *(uint8_t*)0x7fff001feefa = t692;
    *(uint8_t*)0x7fff001feef9 = t693;
    *(uint64_t*)0x7fff001feef8 = v7976;

    // 0x180b625d0: mov qword ptr [rsi + 0xc8], rax
    *(uint8_t*)0x7fff001fef0f = t694;
    *(uint8_t*)0x7fff001fef0e = t695;
    *(uint8_t*)0x7fff001fef0d = t696;
    *(uint8_t*)0x7fff001fef0c = t697;
    *(uint8_t*)0x7fff001fef0b = t698;
    *(uint8_t*)0x7fff001fef0a = t699;
    *(uint8_t*)0x7fff001fef09 = t700;
    *(uint64_t*)0x7fff001fef08 = v8039;

    // 0x180b625e5: mov qword ptr [rsi + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = t701;
    *(uint8_t*)0x7fff001fef36 = t702;
    *(uint8_t*)0x7fff001fef35 = t703;
    *(uint8_t*)0x7fff001fef34 = t704;
    *(uint8_t*)0x7fff001fef33 = t705;
    *(uint8_t*)0x7fff001fef32 = t706;
    *(uint8_t*)0x7fff001fef31 = t707;
    *(uint64_t*)0x7fff001fef30 = v8072;

    // 0x180b62608: mov qword ptr [rsi + 0xf8], rax
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x60;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x4;
    *(uint64_t*)0x7fff001fef38 = v8103;

    // 0x180b62632: mov qword ptr [rsi + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v8156;

    // 0x180b62672: mov qword ptr [rsi + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t708;
    *(uint8_t*)0x7fff001fefde = t709;
    *(uint8_t*)0x7fff001fefdd = t710;
    *(uint8_t*)0x7fff001fefdc = t711;
    *(uint8_t*)0x7fff001fefdb = t712;
    *(uint8_t*)0x7fff001fefda = t713;
    *(uint8_t*)0x7fff001fefd9 = t714;
    *(uint64_t*)0x7fff001fefd8 = v8221;

    // 0x1803b359f: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3b;
    *(uint8_t*)0x7fff001fee39 = 0x35;
    *(uint64_t*)0x7fff001fee38 = 0x1803b35a4;

    // 0x1803b35ac: call 0x180185a90
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3b;
    *(uint8_t*)0x7fff001feff9 = 0x35;
    *(uint64_t*)0x7fff001feff8 = 0x1803b35b1;

    // 0x180185a90: push r15
    *(uint8_t*)0x7fff001feff7 = t715;
    *(uint8_t*)0x7fff001feff6 = t716;
    *(uint8_t*)0x7fff001feff5 = t717;
    *(uint8_t*)0x7fff001feff4 = t718;
    *(uint8_t*)0x7fff001feff3 = t719;
    *(uint8_t*)0x7fff001feff2 = t720;
    *(uint8_t*)0x7fff001feff1 = t721;
    *(uint64_t*)0x7fff001feff0 = v8370;

    // 0x180185a92: push r14
    *(uint8_t*)0x7fff001fefef = t722;
    *(uint8_t*)0x7fff001fefee = t723;
    *(uint8_t*)0x7fff001fefed = t724;
    *(uint8_t*)0x7fff001fefec = t725;
    *(uint8_t*)0x7fff001fefeb = t726;
    *(uint8_t*)0x7fff001fefea = t727;
    *(uint8_t*)0x7fff001fefe9 = t728;
    *(uint64_t*)0x7fff001fefe8 = v8374;

    // 0x180185a94: push r12
    *(uint8_t*)0x7fff001fefe7 = 0x0;
    *(uint8_t*)0x7fff001fefe6 = 0x0;
    *(uint8_t*)0x7fff001fefe5 = 0x60;
    *(uint8_t*)0x7fff001fefe4 = 0x0;
    *(uint8_t*)0x7fff001fefe3 = 0x0;
    *(uint8_t*)0x7fff001fefe2 = 0x0;
    *(uint8_t*)0x7fff001fefe1 = 0x4;
    *(uint64_t*)0x7fff001fefe0 = v8384;

    // 0x180185a96: push rsi
    *(uint8_t*)0x7fff001fefdf = t729;
    *(uint8_t*)0x7fff001fefde = t730;
    *(uint8_t*)0x7fff001fefdd = t731;
    *(uint8_t*)0x7fff001fefdc = t732;
    *(uint8_t*)0x7fff001fefdb = t733;
    *(uint8_t*)0x7fff001fefda = t734;
    *(uint8_t*)0x7fff001fefd9 = t735;
    *(uint64_t*)0x7fff001fefd8 = v8390;

    // 0x180185a97: push rdi
    *(uint8_t*)0x7fff001fefd7 = t736;
    *(uint8_t*)0x7fff001fefd6 = t737;
    *(uint8_t*)0x7fff001fefd5 = t738;
    *(uint8_t*)0x7fff001fefd4 = t739;
    *(uint8_t*)0x7fff001fefd3 = t740;
    *(uint8_t*)0x7fff001fefd2 = t741;
    *(uint8_t*)0x7fff001fefd1 = t742;
    *(uint64_t*)0x7fff001fefd0 = v8348;

    // 0x180185a98: push rbx
    *(uint8_t*)0x7fff001fefcf = t743;
    *(uint8_t*)0x7fff001fefce = t744;
    *(uint8_t*)0x7fff001fefcd = t745;
    *(uint8_t*)0x7fff001fefcc = t746;
    *(uint8_t*)0x7fff001fefcb = t747;
    *(uint8_t*)0x7fff001fefca = t748;
    *(uint8_t*)0x7fff001fefc9 = t749;
    *(uint64_t*)0x7fff001fefc8 = v8382;

    // 0x180185b75: call r9
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x1;
    *(uint8_t*)0x7fff001fef9b = 0x80;
    *(uint8_t*)0x7fff001fef9a = 0x18;
    *(uint8_t*)0x7fff001fef99 = 0x5b;
    *(uint64_t*)0x7fff001fef98 = 0x180185b78;

    // 0xc81c892fb47dc2da: add byte ptr [rax], al
    *(uint8_t*)0x0 = t750;
    *(uint8_t*)0x0 = t750;

    // 0xc81c892fb47dc2dc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t751;
    *(uint8_t*)0x0 = t751;

    // 0xc81c892fb47dc2de: add byte ptr [rax], al
    *(uint8_t*)0x0 = t752;
    *(uint8_t*)0x0 = t752;

    // 0xc81c892fb47dc2e0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t753;
    *(uint8_t*)0x0 = t753;

    // 0xc81c892fb47dc2e2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t754;
    *(uint8_t*)0x0 = t754;

    // 0xc81c892fb47dc2e4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t755;
    *(uint8_t*)0x0 = t755;

    // 0xc81c892fb47dc2e6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t756;
    *(uint8_t*)0x0 = t756;

    // 0xc81c892fb47dc2e8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t757;
    *(uint8_t*)0x0 = t757;

    // 0xc81c892fb47dc2ea: add byte ptr [rax], al
    *(uint8_t*)0x0 = t758;
    *(uint8_t*)0x0 = t758;

    // 0xc81c892fb47dc2ec: add byte ptr [rax], al
    *(uint8_t*)0x0 = t759;
    *(uint8_t*)0x0 = t759;

    // 0xc81c892fb47dc2ee: add byte ptr [rax], al
    *(uint8_t*)0x0 = t760;
    *(uint8_t*)0x0 = t760;

    // 0xc81c892fb47dc2f0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t761;
    *(uint8_t*)0x0 = t761;

    // 0xc81c892fb47dc2f2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t762;
    *(uint8_t*)0x0 = t762;

    // 0xc81c892fb47dc2f4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t763;
    *(uint8_t*)0x0 = t763;

    // 0xc81c892fb47dc2f6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t764;
    *(uint8_t*)0x0 = t764;

    // 0xc81c892fb47dc2f8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t765;
    *(uint8_t*)0x0 = t765;

    // 0xc81c892fb47dc2fa: add byte ptr [rax], al
    *(uint8_t*)0x0 = t766;
    *(uint8_t*)0x0 = t766;

    // 0xc81c892fb47dc2fc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t767;
    *(uint8_t*)0x0 = t767;

    // 0xc81c892fb47dc2fe: add byte ptr [rax], al
    *(uint8_t*)0x0 = t768;
    *(uint8_t*)0x0 = t768;

    // 0xc81c892fb47dc300: add byte ptr [rax], al
    *(uint8_t*)0x0 = t769;
    *(uint8_t*)0x0 = t769;

    // 0xc81c892fb47dc302: add byte ptr [rax], al
    *(uint8_t*)0x0 = t770;
    *(uint8_t*)0x0 = t770;

    // 0xc81c892fb47dc304: add byte ptr [rax], al
    *(uint8_t*)0x0 = t771;
    *(uint8_t*)0x0 = t771;

    // 0xc81c892fb47dc306: add byte ptr [rax], al
    *(uint8_t*)0x0 = t772;
    *(uint8_t*)0x0 = t772;

    // 0xc81c892fb47dc308: add byte ptr [rax], al
    *(uint8_t*)0x0 = t773;
    *(uint8_t*)0x0 = t773;

    // 0xc81c892fb47dc30a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t774;
    *(uint8_t*)0x0 = t774;

    // 0xc81c892fb47dc30c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t775;
    *(uint8_t*)0x0 = t775;

    // 0xc81c892fb47dc30e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t776;
    *(uint8_t*)0x0 = t776;

    // 0xc81c892fb47dc310: add byte ptr [rax], al
    *(uint8_t*)0x0 = t777;
    *(uint8_t*)0x0 = t777;

    // 0xc81c892fb47dc312: add byte ptr [rax], al
    *(uint8_t*)0x0 = t778;
    *(uint8_t*)0x0 = t778;

    // 0xc81c892fb47dc314: add byte ptr [rax], al
    *(uint8_t*)0x0 = t779;
    *(uint8_t*)0x0 = t779;

    // 0xc81c892fb47dc316: add byte ptr [rax], al
    *(uint8_t*)0x0 = t780;
    *(uint8_t*)0x0 = t780;

    // 0xc81c892fb47dc318: add byte ptr [rax], al
    *(uint8_t*)0x0 = t781;
    *(uint8_t*)0x0 = t781;

    // 0xc81c892fb47dc31a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t782;
    *(uint8_t*)0x0 = t782;

    // 0xc81c892fb47dc31c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t783;
    *(uint8_t*)0x0 = t783;

    // 0xc81c892fb47dc31e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t784;
    *(uint8_t*)0x0 = t784;

    // 0xc81c892fb47dc320: add byte ptr [rax], al
    *(uint8_t*)0x0 = t785;
    *(uint8_t*)0x0 = t785;

    // 0xc81c892fb47dc322: add byte ptr [rax], al
    *(uint8_t*)0x0 = t786;
    *(uint8_t*)0x0 = t786;

    // 0xc81c892fb47dc324: add byte ptr [rax], al
    *(uint8_t*)0x0 = t787;
    *(uint8_t*)0x0 = t787;

    // 0xc81c892fb47dc326: add byte ptr [rax], al
    *(uint8_t*)0x0 = t788;
    *(uint8_t*)0x0 = t788;

    // 0xc81c892fb47dc328: add byte ptr [rax], al
    *(uint8_t*)0x0 = t789;
    *(uint8_t*)0x0 = t789;

    // 0xc81c892fb47dc32a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t790;
    *(uint8_t*)0x0 = t790;

    // 0xc81c892fb47dc32c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t791;
    *(uint8_t*)0x0 = t791;

    // 0xc81c892fb47dc32e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t792;
    *(uint8_t*)0x0 = t792;
```
