# Devirtualized pseudocode — chain bdll_1803abb4f

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803abb4f` |
| seed | `0x5a0a4512c5b1ffc3` |
| insns_emulated | `3453` |
| expected_insns | `932` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xf8d9d311a5808982` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 938 |
| raw mem_writes | 6035 |
| stmts after lifting | 2261 |
| constant-only writes before fold | 1062 |
| constant-only writes after fold  | 1062 |
| byte-stores coalesced | 122 |
| stmts killed by DCE | 513 |
| CSE duplicate RHS avoided | 53 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.32 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x0
   r13 = 0x0
   rsp = 0x7fff001fef98
   rip = 0xf8d9d311a5808984
```

## CSE common sub-expressions

```
    t1 = (v2859 & v2857)
    t2 = (0x30 + v2831)
    t3 = (v2868 & v2857)
    t4 = (v2831 >> 0x24)
    t5 = zext<?>(v2892)
    t6 = zext<?>(v2895)
    t7 = (v2896 << 0x24)
    t8 = (v2904 | v2870)
    t9 = concat(extract<63:8>(v2247), 0x0)
   t10 = (v3056 ^ v3054)
   t11 = (v3058 * v3054)
   t12 = (v3069 >> 0x3c)
   t13 = (v3078 >> 0x20)
   t14 = (v3080 >> (zext<64>(extract<7:0>(v3071)) & 0x3f))
   t15 = (v3096 ^ v3094)
   t16 = (v3098 * v3094)
   t17 = (v3109 >> 0x3c)
   t18 = (v3118 >> 0x20)
   t19 = (v3120 >> (zext<64>(extract<7:0>(v3111)) & 0x3f))
   t20 = (v3087 ^ v3065)
   t21 = (v3134 * v3054)
   t22 = (v3127 ^ v3105)
   t23 = (v3145 * v3094)
   t24 = zext<?>(v3156)
   t25 = concat(extract<63:8>(v3157), 0x1)
   t26 = (v3166 - v2918)
   t27 = (v3141 ^ v3152)
   t28 = (v3213 ^ v3204)
   t29 = concat(0x0, ((v3227 == 0) ? 0x1 : 0x0))
   t30 = (v3255 ^ v3242)
   t31 = (v3257 * v3242)
   t32 = (v3268 >> 0x3c)
   t33 = (v3277 >> 0x20)
   t34 = (v3279 >> (zext<64>(extract<7:0>(v3270)) & 0x3f))
   t35 = (v3286 ^ v3264)
   t36 = (v3293 * v3242)
   t37 = (v3300 ^ v3211)
   t38 = (v3322 ^ v3304)
   t39 = concat(0x0, ((v3336 == 0) ? 0x1 : 0x0))
   t40 = (v3353 ^ v3351)
   t41 = (v3355 * v3351)
   t42 = (v3366 >> 0x3c)
   t43 = (v3375 >> 0x20)
   t44 = (v3377 >> (zext<64>(extract<7:0>(v3368)) & 0x3f))
   t45 = (v3384 ^ v3362)
   t46 = (v3391 * v3351)
   t47 = (v3398 ^ v3211)
   t48 = concat(0x0, ((v3431 == 1) ? 0x1 : 0x0))
   t49 = concat(0x0, ((v3431 == 0) ? 0x1 : 0x0))
   t50 = (v3473 ^ v3471)
   t51 = (v3475 * v3471)
   t52 = (v3486 >> 0x3c)
   t53 = (v3495 >> 0x20)
   t54 = (v3497 >> (zext<64>(extract<7:0>(v3488)) & 0x3f))
   t55 = (v3504 ^ v3482)
   t56 = (v3511 * v3471)
   t57 = (v3524 ^ v3522)
   t58 = (v3526 * v3522)
   t59 = (v3537 >> 0x3c)
   t60 = (v3546 >> 0x20)
   t61 = (v3548 >> (zext<64>(extract<7:0>(v3539)) & 0x3f))
   t62 = (v3555 ^ v3533)
   t63 = (v3562 * v3522)
   t64 = (v3518 ^ v3569)
   t65 = (v3582 ^ v3580)
   t66 = (v3595 * v3580)
   t67 = (v3606 >> 0x3c)
   t68 = (v3615 >> 0x20)
   t69 = (v3617 >> (zext<64>(extract<7:0>(v3608)) & 0x3f))
   t70 = (v3631 ^ v3573)
   t71 = (v3624 ^ v3602)
   t72 = (v3640 * v3580)
   t73 = (v3647 ^ v3569)
   t74 = (v3658 ^ v3651)
   t75 = (v3660 | v3633)
   t76 = (v3469 ^ v3674)
   t77 = (v3676 * v3674)
   t78 = (v3687 >> 0x3c)
   t79 = (v3696 >> 0x20)
   t80 = (v3698 >> (zext<64>(extract<7:0>(v3689)) & 0x3f))
   t81 = (v3705 ^ v3683)
   t82 = (v3712 * v3674)
   t83 = (v3719 ^ v3569)
   t84 = (v3730 ^ v3723)
   t85 = (v3732 | v3667)
   t86 = concat(0x0, ((v3751 == 0) ? 0x1 : 0x0))
   t87 = (v3240 | v4092)
   t88 = (v3446 | v4099)
   t89 = (v4138 * v4131)
   t90 = (v4144 + v4140)
   t91 = (v4146 * v2054)
   t92 = (0x18 + v4188)
   t93 = (v4190 & v4192)
   t94 = zext<?>(v4209)
   t95 = zext<?>(v4212)
   t96 = (v4213 << 0x24)
   t97 = (v4337 | v4194)
   t98 = (v4612 - v4351)
   t99 = (v4800 - v4351)
  t100 = (v4813 - v4794)
  t101 = (v4794 + v4351)
  t102 = (0x28 + v4188)
  t103 = (v4856 & v4650)
  t104 = zext<?>(v4873)
  t105 = (v4874 << 0x24)
  t106 = (v4882 | v4858)
  t107 = (v4896 - v4889)
  t108 = (v4798 - v4316)
  t109 = (v4933 - v4918)
  t110 = (v4943 + v4935)
  t111 = (v4918 + v4316)
  t112 = (v4957 + v4953)
  t113 = (v4286 - v4965)
  t114 = (v4988 + v4981)
  t115 = (v5009 - v5019)
  t116 = (v5034 + v5026)
  t117 = (v5050 - v5019)
  t118 = (v5052 - v5046)
  t119 = (v5070 + v5068)
  t120 = (v5019 + v4996)
  t121 = (v5080 + v5046)
  t122 = (v5088 + v5098)
  t123 = (v5253 ^ v5251)
  t124 = (v5255 * v5251)
  t125 = (v5266 >> 0x3c)
  t126 = (v5275 >> 0x20)
  t127 = (v5277 >> (zext<64>(extract<7:0>(v5268)) & 0x3f))
  t128 = (v5293 ^ v5291)
  t129 = (v5295 * v5291)
  t130 = (v5306 >> 0x3c)
  t131 = (v5315 >> 0x20)
  t132 = (v5317 >> (zext<64>(extract<7:0>(v5308)) & 0x3f))
  t133 = (v5284 ^ v5262)
  t134 = (v5331 * v5251)
  t135 = (v5324 ^ v5302)
  t136 = (v5342 * v5291)
  t137 = (v5355 ^ v5353)
  t138 = (v5357 * v5353)
  t139 = (v5368 >> 0x3c)
  t140 = (v5377 >> 0x20)
  t141 = (v5379 >> (zext<64>(extract<7:0>(v5370)) & 0x3f))
  t142 = (v5386 ^ v5364)
  t143 = (v5393 * v5353)
  t144 = (v5400 ^ v5349)
  t145 = (v5413 ^ v5411)
  t146 = (v5426 * v5411)
  t147 = (v5437 >> 0x3c)
  t148 = (v5446 >> 0x20)
  t149 = (v5448 >> (zext<64>(extract<7:0>(v5439)) & 0x3f))
  t150 = (v5462 ^ v5404)
  t151 = (v5455 ^ v5433)
  t152 = (v5471 * v5411)
  t153 = (v5478 ^ v5349)
  t154 = (v5489 ^ v5482)
  t155 = (v5338 ^ v5349)
  t156 = (v5516 + v5498)
  t157 = (v5491 | v5464)
  t158 = concat(0x0, ((v5538 == 1) ? 0x1 : 0x0))
  t159 = (v5544 ^ v5542)
  t160 = (v5546 * v5542)
  t161 = (v5557 >> 0x3c)
  t162 = (v5566 >> 0x20)
  t163 = (v5568 >> (zext<64>(extract<7:0>(v5559)) & 0x3f))
  t164 = (v5575 ^ v5553)
  t165 = (v5582 * v5542)
  t166 = (v5589 ^ v5349)
  t167 = concat(0x0, ((v5608 == 1) ? 0x1 : 0x0))
  t168 = zext<?>(v5614)
  t169 = (v5518 * v5615)
  t170 = (v5637 - v5633)
  t171 = (v5698 + v5633)
  t172 = (v5721 - v5704)
  t173 = (v5739 | v3222)
  t174 = concat(0x0, ((v5746 == 1) ? 0x1 : 0x0))
  t175 = concat(0x0, (((v5746 == 1) ? 0x1 : 0x0) & 0x1))
  t176 = (v5759 ^ v5757)
  t177 = (v5761 * v5757)
  t178 = (v5772 >> 0x3c)
  t179 = (v5781 >> 0x20)
  t180 = (v5783 >> (zext<64>(extract<7:0>(v5774)) & 0x3f))
  t181 = zext<?>(v5798)
  t182 = zext<?>(v5803)
  t183 = (v5790 ^ v5768)
  t184 = (v5811 * v5757)
  t185 = (v5818 ^ v3211)
  t186 = (v5840 - v5704)
  t187 = (v5842 - v5733)
  t188 = (v5858 + v5850)
  t189 = (v5860 * v5804)
  t190 = (v5733 + v5937)
  t191 = (v5943 + v5704)
  t192 = (v5953 - v5704)
  t193 = (v5955 - v5733)
  t194 = (v5963 - v5937)
  t195 = (v5979 - v5945)
  t196 = (v6001 + v5993)
  t197 = (v5945 + v4221)
  t198 = (v6027 + v6019)
  t199 = (v6060 * v6062)
  t200 = (v6068 - v6070)
  t201 = zext<?>(v6103)
  t202 = (v6104 - v6070)
  t203 = (v6111 - v6082)
  t204 = (v6127 + v6082)
  t205 = (v6064 + v6141)
  t206 = (v5121 + v6151)
  t207 = (v6062 - v6166)
  t208 = (v6176 + v6184)
  t209 = (v6194 * v6174)
  t210 = (v6196 + v6141)
  t211 = (v6070 + v6133)
  t212 = (v6200 - v6218)
  t213 = (v6222 - v6151)
  t214 = (v6230 * v5941)
  t215 = (v6186 - v6218)
  t216 = (v6253 - v6249)
  t217 = -(v6133)
  t218 = (v6282 * v6275)
  t219 = (v6290 + v6208)
  t220 = -(v6330)
  t221 = -(v6328)
  t222 = (v6352 - v6348)
  t223 = (v6354 + v6174)
  t224 = (v6354 + v4273)
  t225 = (v6364 - v6372)
  t226 = (v6348 + v6328)
  t227 = (v6384 + v6372)
  t228 = (v6376 * v6275)
  t229 = (v6392 + v6400)
  t230 = (v6332 - v6433)
  t231 = (v6447 + v6437)
  t232 = (v6465 + v6437)
  t233 = (v6472 - v6457)
  t234 = (v6488 + v6480)
  t235 = (v6457 + v6445)
  t236 = (v6498 + v6506)
  t237 = (v6328 + v6512)
  t238 = -(v6512)
  t239 = (v6528 * v6275)
  t240 = (v6536 + v6520)
  t241 = (v6574 - v6576)
  t242 = (v6609 >> 0x9)
  t243 = (v6611 - v6576)
  t244 = (v6618 - v6588)
  t245 = (v6634 + v6588)
  t246 = (v6576 + v6638)
  t247 = -(v6638)
  t248 = (v6654 * v6275)
  t249 = (v6662 + v6646)
  t250 = (v6151 + v5211)
  t251 = (v6685 + v6218)
  t252 = (v6693 + v6249)
  t253 = (v6728 + v5498)
  t254 = (v6738 * v6740)
  t255 = (v6746 + v6742)
  t256 = (v6806 * v6814)
  t257 = (v6730 * v6740)
  t258 = (v6824 - v6820)
  t259 = (v6840 + v6832)
  t260 = (v6842 * v6814)
  t261 = (v6742 - v6760)
  t262 = (v6862 + v6854)
  t263 = (v6854 - v6872)
  t264 = (v6895 + v6887)
  t265 = (v6897 * v6814)
  t266 = (v6814 | v6510)
  t267 = (v6965 * v6976)
  t268 = (v6984 + v6974)
  t269 = (v6996 - v6988)
  t270 = (v7012 - v6988)
  t271 = (v6920 + v4965)
  t272 = (v7067 + v6796)
  t273 = (v7075 - v6816)
  t274 = (v7091 + v7083)
  t275 = (v6796 - v6816)
  t276 = (v7123 + v7115)
  t277 = (v7135 + v6816)
  t278 = (v7159 + v7151)
  t279 = (v6820 + v6850)
  t280 = (v6832 - v6850)
  t281 = (v7208 - v7192)
  t282 = (v7230 + v7222)
  t283 = (v7192 + v7240)
  t284 = (v7242 + v7133)
  t285 = (v7266 + v7258)
  t286 = (v7330 - v7328)
  t287 = (v7340 + v7332)
  t288 = (v7328 + v7240)
  t289 = (v7360 + v7358)
  t290 = (v7393 * v5615)
  t291 = (v6887 - v6905)
  t292 = (v7407 + v7399)
  t293 = (v7429 + v7421)
  t294 = (v7395 + v7133)
  t295 = (v7443 + v6756)
  t296 = (v7451 + v6872)
  t297 = (v7459 + v6905)
  t298 = (v7491 + v7483)
  t299 = (v7493 + v6041)
  t300 = (v7713 * v7711)
  t301 = (v7719 >> 0x20)
  t302 = (v7728 >> 0x3c)
  t303 = zext<?>(v7739)
  t304 = (v7737 >> (zext<64>(extract<7:0>(v7730)) & 0x3f))
  t305 = (v7742 ^ v7715)
  t306 = (v7749 * v7711)
  t307 = (v7756 ^ v7709)
  t308 = (v7707 << 0x9)
  t309 = (v7767 | v7543)
  t310 = zext<?>(v7782)
  t311 = (v7721 >> (zext<64>(extract<7:0>(v7730)) & 0x3f))
  t312 = (v7715 ^ v7785)
  t313 = (v7792 * v7711)
  t314 = (v7799 ^ v7709)
  t315 = (v7810 * v7760)
  t316 = -(v7812)
  t317 = (v7828 * v7760)
  t318 = -(v7830)
  t319 = (v7846 * v7760)
  t320 = -(v7848)
  t321 = (v7864 * v7760)
  t322 = -(v7866)
  t323 = (v7882 * v7803)
  t324 = (v7888 ^ v7709)
  t325 = (v7890 ^ v7884)
  t326 = (v7904 * v7760)
  t327 = (v7910 - v7906)
  t328 = extract<63:56>(v2059)
  t329 = extract<55:48>(v2059)
  t330 = extract<47:40>(v2059)
  t331 = extract<39:32>(v2059)
  t332 = extract<31:24>(v2059)
  t333 = extract<23:16>(v2059)
  t334 = extract<15:8>(v2059)
  t335 = extract<63:56>(v2050)
  t336 = extract<55:48>(v2050)
  t337 = extract<47:40>(v2050)
  t338 = extract<39:32>(v2050)
  t339 = extract<31:24>(v2050)
  t340 = extract<23:16>(v2050)
  t341 = extract<15:8>(v2050)
  t342 = extract<63:56>(v2056)
  t343 = extract<55:48>(v2056)
  t344 = extract<47:40>(v2056)
  t345 = extract<39:32>(v2056)
  t346 = extract<31:24>(v2056)
  t347 = extract<23:16>(v2056)
  t348 = extract<15:8>(v2056)
  t349 = extract<63:56>(v2048)
  t350 = extract<55:48>(v2048)
  t351 = extract<47:40>(v2048)
  t352 = extract<39:32>(v2048)
  t353 = extract<31:24>(v2048)
  t354 = extract<23:16>(v2048)
  t355 = extract<15:8>(v2048)
  t356 = extract<63:56>(v2049)
  t357 = extract<55:48>(v2049)
  t358 = extract<47:40>(v2049)
  t359 = extract<39:32>(v2049)
  t360 = extract<31:24>(v2049)
  t361 = extract<23:16>(v2049)
  t362 = extract<15:8>(v2049)
  t363 = extract<63:56>(v2055)
  t364 = extract<55:48>(v2055)
  t365 = extract<47:40>(v2055)
  t366 = extract<39:32>(v2055)
  t367 = extract<31:24>(v2055)
  t368 = extract<23:16>(v2055)
  t369 = extract<15:8>(v2055)
  t370 = extract<63:56>(v2054)
  t371 = extract<55:48>(v2054)
  t372 = extract<47:40>(v2054)
  t373 = extract<39:32>(v2054)
  t374 = extract<31:24>(v2054)
  t375 = extract<23:16>(v2054)
  t376 = extract<15:8>(v2054)
  t377 = extract<63:56>(v2051)
  t378 = extract<55:48>(v2051)
  t379 = extract<47:40>(v2051)
  t380 = extract<39:32>(v2051)
  t381 = extract<31:24>(v2051)
  t382 = extract<23:16>(v2051)
  t383 = extract<15:8>(v2051)
  t384 = extract<63:56>(v2247)
  t385 = extract<55:48>(v2247)
  t386 = extract<47:40>(v2247)
  t387 = extract<39:32>(v2247)
  t388 = extract<31:24>(v2247)
  t389 = extract<23:16>(v2247)
  t390 = extract<15:8>(v2247)
  t391 = extract<63:56>(v2058)
  t392 = extract<55:48>(v2058)
  t393 = extract<47:40>(v2058)
  t394 = extract<39:32>(v2058)
  t395 = extract<31:24>(v2058)
  t396 = extract<23:16>(v2058)
  t397 = extract<15:8>(v2058)
  t398 = extract<63:56>(v2053)
  t399 = extract<55:48>(v2053)
  t400 = extract<47:40>(v2053)
  t401 = extract<39:32>(v2053)
  t402 = extract<31:24>(v2053)
  t403 = extract<23:16>(v2053)
  t404 = extract<15:8>(v2053)
  t405 = extract<63:56>(v2057)
  t406 = extract<55:48>(v2057)
  t407 = extract<47:40>(v2057)
  t408 = extract<39:32>(v2057)
  t409 = extract<31:24>(v2057)
  t410 = extract<23:16>(v2057)
  t411 = extract<15:8>(v2057)
  t412 = extract<63:56>(v2831)
  t413 = extract<55:48>(v2831)
  t414 = extract<47:40>(v2831)
  t415 = extract<39:32>(v2831)
  t416 = extract<31:24>(v2831)
  t417 = extract<23:16>(v2831)
  t418 = extract<15:8>(v2831)
  t419 = (v2870 - v2861)
  t420 = extract<31:0>(v2877)
  t421 = (v2892 + zext<?>(v2886))
  t422 = extract<63:56>(v2911)
  t423 = extract<55:48>(v2911)
  t424 = extract<47:40>(v2911)
  t425 = extract<39:32>(v2911)
  t426 = extract<31:24>(v2911)
  t427 = extract<23:16>(v2911)
  t428 = extract<15:8>(v2911)
  t429 = extract<31:0>(v3048)
  t430 = extract<63:56>(v3189)
  t431 = extract<55:48>(v3189)
  t432 = extract<47:40>(v3189)
  t433 = extract<39:32>(v3189)
  t434 = extract<31:24>(v3189)
  t435 = extract<23:16>(v3189)
  t436 = extract<15:8>(v3189)
  t437 = extract<63:56>(v3222)
  t438 = extract<55:48>(v3222)
  t439 = extract<47:40>(v3222)
  t440 = extract<39:32>(v3222)
  t441 = extract<31:24>(v3222)
  t442 = extract<23:16>(v3222)
  t443 = extract<15:8>(v3222)
  t444 = extract<63:56>(v3023)
  t445 = extract<55:48>(v3023)
  t446 = extract<47:40>(v3023)
  t447 = extract<39:32>(v3023)
  t448 = extract<31:24>(v3023)
  t449 = extract<23:16>(v3023)
  t450 = extract<15:8>(v3023)
  t451 = extract<63:56>(v3211)
  t452 = extract<55:48>(v3211)
  t453 = extract<47:40>(v3211)
  t454 = extract<39:32>(v3211)
  t455 = extract<31:24>(v3211)
  t456 = extract<23:16>(v3211)
  t457 = extract<15:8>(v3211)
  t458 = extract<63:56>(v3331)
  t459 = extract<55:48>(v3331)
  t460 = extract<47:40>(v3331)
  t461 = extract<39:32>(v3331)
  t462 = extract<31:24>(v3331)
  t463 = extract<23:16>(v3331)
  t464 = extract<15:8>(v3331)
  t465 = (v3402 - v3409)
  t466 = extract<63:56>(v3469)
  t467 = extract<55:48>(v3469)
  t468 = extract<47:40>(v3469)
  t469 = extract<39:32>(v3469)
  t470 = extract<31:24>(v3469)
  t471 = extract<23:16>(v3469)
  t472 = extract<15:8>(v3469)
  t473 = extract<63:56>(v4154)
  t474 = extract<55:48>(v4154)
  t475 = extract<47:40>(v4154)
  t476 = extract<39:32>(v4154)
  t477 = extract<31:24>(v4154)
  t478 = extract<23:16>(v4154)
  t479 = extract<15:8>(v4154)
  t480 = (v4194 - 0x18)
  t481 = (v4209 + zext<?>(v4203))
  t482 = extract<63:56>(v4234)
  t483 = extract<55:48>(v4234)
  t484 = extract<47:40>(v4234)
  t485 = extract<39:32>(v4234)
  t486 = extract<31:24>(v4234)
  t487 = extract<23:16>(v4234)
  t488 = extract<15:8>(v4234)
  t489 = extract<63:56>(v4247)
  t490 = extract<55:48>(v4247)
  t491 = extract<47:40>(v4247)
  t492 = extract<39:32>(v4247)
  t493 = extract<31:24>(v4247)
  t494 = extract<23:16>(v4247)
  t495 = extract<15:8>(v4247)
  t496 = extract<63:56>(v4273)
  t497 = extract<55:48>(v4273)
  t498 = extract<47:40>(v4273)
  t499 = extract<39:32>(v4273)
  t500 = extract<31:24>(v4273)
  t501 = extract<23:16>(v4273)
  t502 = extract<15:8>(v4273)
  t503 = extract<63:56>(v4288)
  t504 = extract<55:48>(v4288)
  t505 = extract<47:40>(v4288)
  t506 = extract<39:32>(v4288)
  t507 = extract<31:24>(v4288)
  t508 = extract<23:16>(v4288)
  t509 = extract<15:8>(v4288)
  t510 = extract<63:56>(v4351)
  t511 = extract<55:48>(v4351)
  t512 = extract<47:40>(v4351)
  t513 = extract<39:32>(v4351)
  t514 = extract<31:24>(v4351)
  t515 = extract<23:16>(v4351)
  t516 = extract<15:8>(v4351)
  t517 = (v4858 - 0x28)
  t518 = (extract<31:0>(v2877) + zext<?>(v4867))
  t519 = extract<63:56>(v4965)
  t520 = extract<55:48>(v4965)
  t521 = extract<47:40>(v4965)
  t522 = extract<39:32>(v4965)
  t523 = extract<31:24>(v4965)
  t524 = extract<23:16>(v4965)
  t525 = extract<15:8>(v4965)
  t526 = extract<63:56>(v4301)
  t527 = extract<55:48>(v4301)
  t528 = extract<47:40>(v4301)
  t529 = extract<39:32>(v4301)
  t530 = extract<31:24>(v4301)
  t531 = extract<23:16>(v4301)
  t532 = extract<15:8>(v4301)
  t533 = extract<63:56>(v5498)
  t534 = extract<55:48>(v5498)
  t535 = extract<47:40>(v5498)
  t536 = extract<39:32>(v5498)
  t537 = extract<31:24>(v5498)
  t538 = extract<23:16>(v5498)
  t539 = extract<15:8>(v5498)
  t540 = (v5593 - v5600)
  t541 = (extract<31:0>(v5612) & extract<31:0>(v5540))
  t542 = extract<63:56>(v5615)
  t543 = extract<55:48>(v5615)
  t544 = extract<47:40>(v5615)
  t545 = extract<39:32>(v5615)
  t546 = extract<31:24>(v5614)
  t547 = extract<23:16>(v5614)
  t548 = extract<15:8>(v5614)
  t549 = (((v5746 == 1) ? 0x1 : 0x0) & 0x1)
  t550 = zext<?>(v5797)
  t551 = (extract<31:0>(v5801) & v5798)
  t552 = extract<63:56>(v5822)
  t553 = extract<55:48>(v5822)
  t554 = extract<47:40>(v5822)
  t555 = extract<39:32>(v5822)
  t556 = extract<31:24>(v5822)
  t557 = extract<23:16>(v5822)
  t558 = extract<15:8>(v5822)
  t559 = extract<63:56>(v6041)
  t560 = extract<55:48>(v6041)
  t561 = extract<47:40>(v6041)
  t562 = extract<39:32>(v6041)
  t563 = extract<31:24>(v6041)
  t564 = extract<23:16>(v6041)
  t565 = extract<15:8>(v6041)
  t566 = (0x1ff & extract<31:0>(v2831))
  t567 = extract<63:56>(v5941)
  t568 = extract<55:48>(v5941)
  t569 = extract<47:40>(v5941)
  t570 = extract<39:32>(v5941)
  t571 = extract<31:24>(v5803)
  t572 = extract<23:16>(v5803)
  t573 = extract<15:8>(v5803)
  t574 = extract<63:56>(v6304)
  t575 = extract<55:48>(v6304)
  t576 = extract<47:40>(v6304)
  t577 = extract<39:32>(v6304)
  t578 = extract<31:24>(v6304)
  t579 = extract<23:16>(v6304)
  t580 = extract<15:8>(v6304)
  t581 = extract<63:56>(v6294)
  t582 = extract<55:48>(v6294)
  t583 = extract<47:40>(v6294)
  t584 = extract<39:32>(v6294)
  t585 = extract<31:24>(v6294)
  t586 = extract<23:16>(v6294)
  t587 = extract<15:8>(v6294)
  t588 = extract<63:56>(v6404)
  t589 = extract<55:48>(v6404)
  t590 = extract<47:40>(v6404)
  t591 = extract<39:32>(v6404)
  t592 = extract<31:24>(v6404)
  t593 = extract<23:16>(v6404)
  t594 = extract<15:8>(v6404)
  t595 = extract<63:56>(v6540)
  t596 = extract<55:48>(v6540)
  t597 = extract<47:40>(v6540)
  t598 = extract<39:32>(v6540)
  t599 = extract<31:24>(v6540)
  t600 = extract<23:16>(v6540)
  t601 = extract<15:8>(v6540)
  t602 = extract<63:56>(v6559)
  t603 = extract<55:48>(v6559)
  t604 = extract<47:40>(v6559)
  t605 = extract<39:32>(v6559)
  t606 = extract<31:24>(v6559)
  t607 = extract<23:16>(v6559)
  t608 = extract<15:8>(v6559)
  t609 = extract<63:56>(v6666)
  t610 = extract<55:48>(v6666)
  t611 = extract<47:40>(v6666)
  t612 = extract<39:32>(v6666)
  t613 = extract<31:24>(v6666)
  t614 = extract<23:16>(v6666)
  t615 = extract<15:8>(v6666)
  t616 = extract<63:56>(v6709)
  t617 = extract<55:48>(v6709)
  t618 = extract<47:40>(v6709)
  t619 = extract<39:32>(v6709)
  t620 = extract<31:24>(v6709)
  t621 = extract<23:16>(v6709)
  t622 = extract<15:8>(v6709)
  t623 = extract<63:56>(v6756)
  t624 = extract<55:48>(v6756)
  t625 = extract<47:40>(v6756)
  t626 = extract<39:32>(v6756)
  t627 = extract<31:24>(v6756)
  t628 = extract<23:16>(v6756)
  t629 = extract<15:8>(v6756)
  t630 = extract<63:56>(v6872)
  t631 = extract<55:48>(v6872)
  t632 = extract<47:40>(v6872)
  t633 = extract<39:32>(v6872)
  t634 = extract<31:24>(v6872)
  t635 = extract<23:16>(v6872)
  t636 = extract<15:8>(v6872)
  t637 = extract<63:56>(v7046)
  t638 = extract<55:48>(v7046)
  t639 = extract<47:40>(v7046)
  t640 = extract<39:32>(v7046)
  t641 = extract<31:24>(v7046)
  t642 = extract<23:16>(v7046)
  t643 = extract<15:8>(v7046)
  t644 = extract<63:56>(v7173)
  t645 = extract<55:48>(v7173)
  t646 = extract<47:40>(v7173)
  t647 = extract<39:32>(v7173)
  t648 = extract<31:24>(v7173)
  t649 = extract<23:16>(v7173)
  t650 = extract<15:8>(v7173)
  t651 = extract<63:56>(v7280)
  t652 = extract<55:48>(v7280)
  t653 = extract<47:40>(v7280)
  t654 = extract<39:32>(v7280)
  t655 = extract<31:24>(v7280)
  t656 = extract<23:16>(v7280)
  t657 = extract<15:8>(v7280)
  t658 = extract<63:56>(v7374)
  t659 = extract<55:48>(v7374)
  t660 = extract<47:40>(v7374)
  t661 = extract<39:32>(v7374)
  t662 = extract<31:24>(v7374)
  t663 = extract<23:16>(v7374)
  t664 = extract<15:8>(v7374)
  t665 = extract<63:56>(v7559)
  t666 = extract<55:48>(v7559)
  t667 = extract<47:40>(v7559)
  t668 = extract<39:32>(v7559)
  t669 = extract<31:24>(v7559)
  t670 = extract<23:16>(v7559)
  t671 = extract<15:8>(v7559)
  t672 = extract<63:56>(v7563)
  t673 = extract<55:48>(v7563)
  t674 = extract<47:40>(v7563)
  t675 = extract<39:32>(v7563)
  t676 = extract<31:24>(v7563)
  t677 = extract<23:16>(v7563)
  t678 = extract<15:8>(v7563)
  t679 = extract<63:56>(v7583)
  t680 = extract<55:48>(v7583)
  t681 = extract<47:40>(v7583)
  t682 = extract<39:32>(v7583)
  t683 = extract<31:24>(v7583)
  t684 = extract<23:16>(v7583)
  t685 = extract<15:8>(v7583)
  t686 = extract<63:56>(v7579)
  t687 = extract<55:48>(v7579)
  t688 = extract<47:40>(v7579)
  t689 = extract<39:32>(v7579)
  t690 = extract<31:24>(v7579)
  t691 = extract<23:16>(v7579)
  t692 = extract<15:8>(v7579)
  t693 = extract<63:56>(v7537)
  t694 = extract<55:48>(v7537)
  t695 = extract<47:40>(v7537)
  t696 = extract<39:32>(v7537)
  t697 = extract<31:24>(v7537)
  t698 = extract<23:16>(v7537)
  t699 = extract<15:8>(v7537)
  t700 = extract<63:56>(v7571)
  t701 = extract<55:48>(v7571)
  t702 = extract<47:40>(v7571)
  t703 = extract<39:32>(v7571)
  t704 = extract<31:24>(v7571)
  t705 = extract<23:16>(v7571)
  t706 = extract<15:8>(v7571)
  t707 = extract<31:0>(v7730)
  t708 = extract<7:0>(v7906)
  t709 = (0x2 * extract<7:0>(v7906))
  t710 = (0x3 * extract<7:0>(v7906))
  t711 = (0x4 * extract<7:0>(v7906))
  t712 = (0x5 * extract<7:0>(v7906))
  t713 = (0x6 * extract<7:0>(v7906))
  t714 = (0x7 * extract<7:0>(v7906))
  t715 = (0x8 * extract<7:0>(v7906))
  t716 = (0x9 * extract<7:0>(v7906))
  t717 = (0xa * extract<7:0>(v7906))
  t718 = (0xb * extract<7:0>(v7906))
  t719 = (0xc * extract<7:0>(v7906))
  t720 = (0xd * extract<7:0>(v7906))
  t721 = (0xe * extract<7:0>(v7906))
  t722 = (0xf * extract<7:0>(v7906))
  t723 = (0x10 * extract<7:0>(v7906))
  t724 = (0x11 * extract<7:0>(v7906))
  t725 = (0x12 * extract<7:0>(v7906))
  t726 = (0x13 * extract<7:0>(v7906))
  t727 = (0x14 * extract<7:0>(v7906))
  t728 = (0x15 * extract<7:0>(v7906))
  t729 = (0x16 * extract<7:0>(v7906))
  t730 = (0x17 * extract<7:0>(v7906))
  t731 = (0x18 * extract<7:0>(v7906))
  t732 = (0x19 * extract<7:0>(v7906))
  t733 = (0x1a * extract<7:0>(v7906))
  t734 = (0x1b * extract<7:0>(v7906))
  t735 = (0x1c * extract<7:0>(v7906))
  t736 = (0x1d * extract<7:0>(v7906))
  t737 = (0x1e * extract<7:0>(v7906))
  t738 = (0x1f * extract<7:0>(v7906))
  t739 = (0x20 * extract<7:0>(v7906))
  t740 = (0x21 * extract<7:0>(v7906))
  t741 = (0x22 * extract<7:0>(v7906))
  t742 = (0x23 * extract<7:0>(v7906))
  t743 = (0x24 * extract<7:0>(v7906))
  t744 = (0x25 * extract<7:0>(v7906))
  t745 = (0x26 * extract<7:0>(v7906))
  t746 = (0x27 * extract<7:0>(v7906))
  t747 = (0x28 * extract<7:0>(v7906))
  t748 = (0x29 * extract<7:0>(v7906))
  t749 = (0x2a * extract<7:0>(v7906))
  t750 = (0x2b * extract<7:0>(v7906))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x18014b791: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180ff3a55: mov rbp, rsp
    rbp = v2809;

    // 0x180ff3a5f: mov r14, qword ptr [r12 + 0x138]
    r14 = v2053;

    // 0x180ff3a6b: mov rdx, qword ptr [r12 + 0x1b0]
    rdx = v2770;

    // 0x180ff3a81: mov rax, r14
    rax = v2831;

    // 0x180ff3a84: and rax, rdi
    rax = t1;

    // 0x180ff3a87: lea rcx, [r14 + 0x30]
    rcx = t2;

    // 0x180ff3a8b: and rcx, rdi
    rcx = t3;

    // 0x180ff3a8e: shr r14, 0x24
    r14 = t4;

    // 0x180ff3a95: mov eax, r14d
    rax = t5;

    // 0x180ff3a98: adc eax, 0
    rax = t6;

    // 0x180ff3a9b: shl rax, 0x24
    rax = t7;

    // 0x180ff3a9f: or rax, rcx
    rax = t8;

    // 0x180ff3aa2: mov r11, rax
    r11 = v2911;

    // 0x180ff3ad1: mov r10, rcx
    r10 = v2978;

    // 0x180ff3af1: mov rsi, qword ptr [r12 + 0x120]
    rsi = v2058;

    // 0x180ff3b06: mov r12, rdx
    r12 = v2844;

    // 0x180ff3b0d: setb bl
    rbx = t9;

    // 0x180ff3b1d: mov rdi, rsi
    rdi = v3023;

    // 0x180ff3b20: xor rdi, rdx
    rdi = t10;

    // 0x180ff3b23: imul rdi, rdx
    rdi = t11;

    // 0x180ff3b27: mov rcx, rdi
    rcx = v3065;

    // 0x180ff3b2a: shr rcx, 0x3c
    rcx = t12;

    // 0x180ff3b2e: mov rax, rdi
    rax = v3065;

    // 0x180ff3b31: shr rax, 0x20
    rax = t13;

    // 0x180ff3b35: shr rax, cl
    rax = t14;

    // 0x180ff3b42: mov r9, rsi
    r9 = v3023;

    // 0x180ff3b45: xor r9, r8
    r9 = t15;

    // 0x180ff3b48: imul r9, r8
    r9 = t16;

    // 0x180ff3b4c: mov rcx, r9
    rcx = v3105;

    // 0x180ff3b4f: shr rcx, 0x3c
    rcx = t17;

    // 0x180ff3b53: mov r15, r9
    r15 = v3105;

    // 0x180ff3b56: shr r15, 0x20
    r15 = t18;

    // 0x180ff3b5a: shr r15, cl
    r15 = t19;

    // 0x180ff3b5d: xor rax, rdi
    rax = t20;

    // 0x180ff3b60: imul rax, rdx
    rax = t21;

    // 0x180ff3b64: xor r15, r9
    r15 = t22;

    // 0x180ff3b67: imul r15, r8
    r15 = t23;

    // 0x180ff3b6b: mov ecx, ebx
    rcx = t24;

    // 0x180ff3b6d: or cl, r10b
    rcx = t25;

    // 0x180ff3b77: sub rdx, r11
    rdx = t26;

    // 0x180ff3b81: imul rdx, rcx
    rdx = v3168;

    // 0x180ff3b89: xor rax, r15
    rax = t27;

    // 0x180ff3b8c: mov r8, r15
    r8 = v3152;

    // 0x180ff3b9c: xor rcx, rax
    rcx = t28;

    // 0x180ff3ba3: setne r15b
    r15 = t29;

    // 0x180ff3bb5: mov rdx, rsi
    rdx = v3023;

    // 0x180ff3bb8: xor rdx, rax
    rdx = t30;

    // 0x180ff3bbb: imul rdx, rax
    rdx = t31;

    // 0x180ff3bbf: mov rcx, rdx
    rcx = v3264;

    // 0x180ff3bc2: shr rcx, 0x3c
    rcx = t32;

    // 0x180ff3bc6: mov rdi, rdx
    rdi = v3264;

    // 0x180ff3bc9: shr rdi, 0x20
    rdi = t33;

    // 0x180ff3bcd: shr rdi, cl
    rdi = t34;

    // 0x180ff3bd0: xor rdi, rdx
    rdi = t35;

    // 0x180ff3bd3: imul rdi, rax
    rdi = t36;

    // 0x180ff3bd7: xor rdi, r8
    rdi = t37;

    // 0x180ff3beb: xor rax, rdi
    rax = t38;

    // 0x180ff3bf5: setne r13b
    r13 = t39;

    // 0x180ff3c03: mov rdx, rsi
    rdx = v3023;

    // 0x180ff3c06: xor rdx, rax
    rdx = t40;

    // 0x180ff3c09: imul rdx, rax
    rdx = t41;

    // 0x180ff3c0d: mov rcx, rdx
    rcx = v3362;

    // 0x180ff3c10: shr rcx, 0x3c
    rcx = t42;

    // 0x180ff3c14: mov rdi, rdx
    rdi = v3362;

    // 0x180ff3c17: shr rdi, 0x20
    rdi = t43;

    // 0x180ff3c1b: shr rdi, cl
    rdi = t44;

    // 0x180ff3c1e: xor rdi, rdx
    rdi = t45;

    // 0x180ff3c21: imul rdi, rax
    rdi = t46;

    // 0x180ff3c25: xor rdi, r8
    rdi = t47;

    // 0x180ff3c3a: sete cl
    rcx = t48;

    // 0x180ff3c41: setne r11b
    r11 = t49;

    // 0x180ff3c59: mov r12, qword ptr [rbp - 0x60]
    r12 = v2673;

    // 0x180ff3c5d: mov rdx, qword ptr [r12 + 0x80]
    rdx = v2049;

    // 0x180ff3c6f: mov r9, rdx
    r9 = v3469;

    // 0x180ff3c72: xor r9, rdi
    r9 = t50;

    // 0x180ff3c75: imul r9, rdi
    r9 = t51;

    // 0x180ff3c79: mov rcx, r9
    rcx = v3482;

    // 0x180ff3c7c: shr rcx, 0x3c
    rcx = t52;

    // 0x180ff3c80: mov r8, r9
    r8 = v3482;

    // 0x180ff3c83: shr r8, 0x20
    r8 = t53;

    // 0x180ff3c87: shr r8, cl
    r8 = t54;

    // 0x180ff3c8a: xor r8, r9
    r8 = t55;

    // 0x180ff3c8d: imul r8, rdi
    r8 = t56;

    // 0x180ff3c9b: mov rbx, rdx
    rbx = v3469;

    // 0x180ff3c9e: xor rbx, r9
    rbx = t57;

    // 0x180ff3ca1: imul rbx, r9
    rbx = t58;

    // 0x180ff3ca5: mov rcx, rbx
    rcx = v3533;

    // 0x180ff3ca8: shr rcx, 0x3c
    rcx = t59;

    // 0x180ff3cac: mov rdi, rbx
    rdi = v3533;

    // 0x180ff3caf: shr rdi, 0x20
    rdi = t60;

    // 0x180ff3cb3: shr rdi, cl
    rdi = t61;

    // 0x180ff3cb6: xor rdi, rbx
    rdi = t62;

    // 0x180ff3cb9: imul rdi, r9
    rdi = t63;

    // 0x180ff3cbd: xor r8, rdi
    r8 = t64;

    // 0x180ff3cca: mov rax, rdx
    rax = v3469;

    // 0x180ff3cd1: xor rax, r9
    rax = t65;

    // 0x180ff3cd4: imul rax, r9
    rax = t66;

    // 0x180ff3cd8: mov rcx, rax
    rcx = v3602;

    // 0x180ff3cdb: shr rcx, 0x3c
    rcx = t67;

    // 0x180ff3cdf: mov rbx, rax
    rbx = v3602;

    // 0x180ff3ce2: shr rbx, 0x20
    rbx = t68;

    // 0x180ff3ce6: shr rbx, cl
    rbx = t69;

    // 0x180ff3cf3: xor rcx, r8
    rcx = t70;

    // 0x180ff3cf6: xor rbx, rax
    rbx = t71;

    // 0x180ff3cf9: imul rbx, r9
    rbx = t72;

    // 0x180ff3cfd: xor rbx, rdi
    rbx = t73;

    // 0x180ff3d0a: xor r8, rbx
    r8 = t74;

    // 0x180ff3d0d: or r8, rcx
    r8 = t75;

    // 0x180ff3d1a: xor rdx, rax
    rdx = t76;

    // 0x180ff3d1d: imul rdx, rax
    rdx = t77;

    // 0x180ff3d21: mov rcx, rdx
    rcx = v3683;

    // 0x180ff3d24: shr rcx, 0x3c
    rcx = t78;

    // 0x180ff3d28: mov rbx, rdx
    rbx = v3683;

    // 0x180ff3d2b: shr rbx, 0x20
    rbx = t79;

    // 0x180ff3d2f: shr rbx, cl
    rbx = t80;

    // 0x180ff3d32: xor rbx, rdx
    rbx = t81;

    // 0x180ff3d35: imul rbx, rax
    rbx = t82;

    // 0x180ff3d39: xor rbx, rdi
    rbx = t83;

    // 0x180ff3d46: xor rax, rbx
    rax = t84;

    // 0x180ff3d4b: or rax, r8
    rax = t85;

    // 0x180ff3d4e: setne bl
    rbx = t86;

    // 0x180ff3d51: mov rcx, qword ptr [r12 + 0x1a8]
    rcx = v2755;

    // 0x180ff3d63: mov r8, rcx
    r8 = v3755;

    // 0x180ff3d66: mov rdx, rcx
    rdx = v3755;

    // 0x180ff3d70: mov rcx, r8
    rcx = v3770;

    // 0x180ff3d77: mov rdi, r8
    rdi = v3770;

    // 0x180ff3d92: mov r8, rdx
    r8 = v3761;

    // 0x180ff3d9c: mov rcx, r8
    rcx = v3821;

    // 0x180ff3da3: mov rsi, r8
    rsi = v3821;

    // 0x180ff3dd5: mov r8, rdx
    r8 = v3761;

    // 0x180ff3ddf: mov rcx, r8
    rcx = v3899;

    // 0x180ff3de6: mov r9, r8
    r9 = v3899;

    // 0x180ff3e25: mov r8, rdx
    r8 = v3761;

    // 0x180ff3e2f: mov rcx, r8
    rcx = v4004;

    // 0x180ff3e36: mov r9, r8
    r9 = v4004;

    // 0x180ff3e6f: or r13, qword ptr [rbp - 0x10]
    r13 = v3349;

    // 0x180ff3e73: or r15, r13
    r15 = t87;

    // 0x180ff3e76: or r11, r15
    r11 = t88;

    // 0x180ff3e79: or rcx, rbx
    rcx = v3966;

    // 0x180ff3e83: or r11, rcx
    r11 = v4106;

    // 0x180ff3e90: imul rax, r11
    rax = t89;

    // 0x180ff3e9e: add rcx, rax
    rcx = t90;

    // 0x180ff3ea1: imul rcx, qword ptr [r12 + 0xb8]
    rcx = t91;

    // 0x180ff3ec4: mov rcx, r12
    rcx = v3467;

    // 0x180ff3ece: mov rdi, qword ptr [rbp - 0x18]
    rdi = v2831;

    // 0x180ff3ed2: lea rax, [rdi + 0x18]
    rax = t92;

    // 0x180ff3ee0: and rax, r11
    rax = t93;

    // 0x180ff3ee7: mov esi, r14d
    rsi = t94;

    // 0x180ff3eea: adc esi, 0
    rsi = t95;

    // 0x180ff3eed: mov rdx, qword ptr [r12]
    rdx = v2710;

    // 0x180ff3ef5: mov rdx, qword ptr [r12 + 8]
    rdx = v2059;

    // 0x180ff3f01: mov rdx, qword ptr [r12 + 0x38]
    rdx = v2050;

    // 0x180ff3f0d: mov rdx, qword ptr [r12 + 0x50]
    rdx = v2234;

    // 0x180ff3f16: mov rdx, qword ptr [r12 + 0x78]
    rdx = v2048;

    // 0x180ff3f22: mov r15, qword ptr [r12 + 0xc0]
    r15 = v2398;

    // 0x180ff3f2a: mov rdx, qword ptr [r12 + 0xc8]
    rdx = v2051;

    // 0x180ff3f39: mov r12, qword ptr [r12 + 0xf0]
    r12 = v2247;

    // 0x180ff3f41: mov rdx, qword ptr [rcx + 0x170]
    rdx = v2411;

    // 0x180ff3f4f: mov r13, qword ptr [rcx + 0x178]
    r13 = v2057;

    // 0x180ff3f56: mov rdx, qword ptr [rcx + 0x198]
    rdx = v2729;

    // 0x180ff3f64: mov rcx, qword ptr [rbp - 0x30]
    rcx = v2911;

    // 0x180ff3f68: mov rdx, qword ptr [rbp - 0x40]
    rdx = v3189;

    // 0x180ff3f70: shl rsi, 0x24
    rsi = t96;

    // 0x180ff3f74: or rsi, rax
    rsi = t97;

    // 0x180ff3f77: mov rbx, rsi
    rbx = v4344;

    // 0x180ff3f84: mov r8, rdx
    r8 = v4335;

    // 0x180ff3f87: xor r8, rsi
    r8 = v4353;

    // 0x180ff3f8e: mov rcx, r8
    rcx = v4364;

    // 0x180ff3f95: mov rax, r8
    rax = v4364;

    // 0x180ff3fac: mov r10, rdx
    r10 = v4335;

    // 0x180ff3faf: xor r10, r9
    r10 = v4400;

    // 0x180ff3fb6: mov rcx, r10
    rcx = v4411;

    // 0x180ff3fbd: mov r8, r10
    r8 = v4411;

    // 0x180ff3fdf: mov r9, rdx
    r9 = v4335;

    // 0x180ff3fe2: xor r9, rsi
    r9 = v4462;

    // 0x180ff3fe9: mov rcx, r9
    rcx = v4473;

    // 0x180ff3ff0: mov r10, r9
    r10 = v4473;

    // 0x180ff402b: mov r9, rdx
    r9 = v4335;

    // 0x180ff402e: xor r9, r8
    r9 = v4545;

    // 0x180ff4035: mov rcx, r9
    rcx = v4556;

    // 0x180ff403c: mov r10, r9
    r10 = v4556;

    // 0x180ff4064: sub rax, rbx
    rax = t98;

    // 0x180ff406d: mov rsi, rdx
    rsi = v4335;

    // 0x180ff4074: mov r8, rdx
    r8 = v4335;

    // 0x180ff407a: mov r10, r11
    r10 = v4192;

    // 0x180ff4086: sub r9, rdx
    r9 = v4659;

    // 0x180ff40c3: imul rax, rcx
    rax = v4614;

    // 0x180ff40ce: mov rcx, r11
    rcx = v4798;

    // 0x180ff40d8: sub rcx, rbx
    rcx = t99;

    // 0x180ff40db: sub rcx, rax
    rcx = t100;

    // 0x180ff40de: add rax, rbx
    rax = t101;

    // 0x180ff40e1: mov rdx, qword ptr [rbp - 0x28]
    rdx = v3176;

    // 0x180ff40e5: imul rcx, rdx
    rcx = v4821;

    // 0x180ff40f4: lea rax, [rdi + 0x28]
    rax = t102;

    // 0x180ff40f8: and rax, r10
    rax = t103;

    // 0x180ff40ff: adc r14d, 0
    r14 = t104;

    // 0x180ff4103: shl r14, 0x24
    r14 = t105;

    // 0x180ff4107: or r14, rax
    r14 = t106;

    // 0x180ff410a: mov rax, r11
    rax = v4798;

    // 0x180ff410d: sub rax, r14
    rax = t107;

    // 0x180ff4110: imul rax, rdx
    rax = v4898;

    // 0x180ff4114: mov rdi, rdx
    rdi = v4837;

    // 0x180ff4125: mov rbx, qword ptr [rbp - 0x70]
    rbx = v2844;

    // 0x180ff412c: sub r11, r13
    r11 = t108;

    // 0x180ff412f: mov rcx, r11
    rcx = v4925;

    // 0x180ff4132: sub rcx, rax
    rcx = t109;

    // 0x180ff413f: add rdx, rcx
    rdx = t110;

    // 0x180ff4142: imul rdx, rdi
    rdx = v4945;

    // 0x180ff4146: add rax, r13
    rax = t111;

    // 0x180ff4149: mov rdi, r13
    rdi = v4316;

    // 0x180ff414c: add rax, rdx
    rax = t112;

    // 0x180ff416a: sub r15, rdi
    r15 = t113;

    // 0x180ff416d: mov r9, rdi
    r9 = v4965;

    // 0x180ff4177: add r15, rax
    r15 = t114;

    // 0x180ff4187: sub r15, rax
    r15 = t115;

    // 0x180ff4194: add rcx, r15
    rcx = t116;

    // 0x180ff4197: mov rdi, qword ptr [rbp - 0x38]
    rdi = v3010;

    // 0x180ff419b: imul rcx, rdi
    rcx = v5036;

    // 0x180ff419f: mov rdx, r11
    rdx = v4925;

    // 0x180ff41a2: sub rdx, rax
    rdx = t117;

    // 0x180ff41a5: sub rdx, rcx
    rdx = t118;

    // 0x180ff41a8: mov r8, rdx
    r8 = v5060;

    // 0x180ff41b5: add rdx, r8
    rdx = t119;

    // 0x180ff41b8: add rax, r9
    rax = t120;

    // 0x180ff41bb: add rax, rcx
    rax = t121;

    // 0x180ff41be: mov r8, qword ptr [rbp - 0xd8]
    r8 = v2978;

    // 0x180ff41c5: imul rdx, r8
    rdx = v5072;

    // 0x180ff41c9: add rax, rdx
    rax = t122;

    // 0x180ff41ef: or rsi, rcx
    rsi = v5112;

    // 0x180ff420d: imul rcx, rdi
    rcx = v5197;

    // 0x180ff4240: mov rsi, r12
    rsi = v4301;

    // 0x180ff4243: xor rsi, rdx
    rsi = t123;

    // 0x180ff4246: imul rsi, rdx
    rsi = t124;

    // 0x180ff424a: mov rcx, rsi
    rcx = v5262;

    // 0x180ff424d: shr rcx, 0x3c
    rcx = t125;

    // 0x180ff4251: mov r15, rsi
    r15 = v5262;

    // 0x180ff4254: shr r15, 0x20
    r15 = t126;

    // 0x180ff4258: shr r15, cl
    r15 = t127;

    // 0x180ff4265: mov r11, r12
    r11 = v4301;

    // 0x180ff4268: xor r11, r10
    r11 = t128;

    // 0x180ff426b: imul r11, r10
    r11 = t129;

    // 0x180ff426f: mov rcx, r11
    rcx = v5302;

    // 0x180ff4272: shr rcx, 0x3c
    rcx = t130;

    // 0x180ff4276: mov rax, r11
    rax = v5302;

    // 0x180ff4279: shr rax, 0x20
    rax = t131;

    // 0x180ff427d: shr rax, cl
    rax = t132;

    // 0x180ff4280: xor r15, rsi
    r15 = t133;

    // 0x180ff4283: imul r15, rdx
    r15 = t134;

    // 0x180ff4287: xor rax, r11
    rax = t135;

    // 0x180ff428a: imul rax, r10
    rax = t136;

    // 0x180ff4298: mov rsi, r12
    rsi = v4301;

    // 0x180ff429b: xor rsi, rdx
    rsi = t137;

    // 0x180ff429e: imul rsi, rdx
    rsi = t138;

    // 0x180ff42a2: mov rcx, rsi
    rcx = v5364;

    // 0x180ff42a5: shr rcx, 0x3c
    rcx = t139;

    // 0x180ff42a9: mov r10, rsi
    r10 = v5364;

    // 0x180ff42ac: shr r10, 0x20
    r10 = t140;

    // 0x180ff42b0: shr r10, cl
    r10 = t141;

    // 0x180ff42b3: xor r10, rsi
    r10 = t142;

    // 0x180ff42b6: imul r10, rdx
    r10 = t143;

    // 0x180ff42ba: xor r10, rax
    r10 = t144;

    // 0x180ff42c7: mov rsi, r12
    rsi = v4301;

    // 0x180ff42d1: xor rsi, rdx
    rsi = t145;

    // 0x180ff42d4: imul rsi, rdx
    rsi = t146;

    // 0x180ff42d8: mov rcx, rsi
    rcx = v5433;

    // 0x180ff42db: shr rcx, 0x3c
    rcx = t147;

    // 0x180ff42df: mov r11, rsi
    r11 = v5433;

    // 0x180ff42e2: shr r11, 0x20
    r11 = t148;

    // 0x180ff42e6: shr r11, cl
    r11 = t149;

    // 0x180ff42f3: xor rcx, r10
    rcx = t150;

    // 0x180ff42f6: xor r11, rsi
    r11 = t151;

    // 0x180ff42f9: imul r11, rdx
    r11 = t152;

    // 0x180ff42fd: xor r11, rax
    r11 = t153;

    // 0x180ff430a: xor r10, r11
    r10 = t154;

    // 0x180ff430d: xor r15, rax
    r15 = t155;

    // 0x180ff4321: add rdx, r15
    rdx = t156;

    // 0x180ff4326: or r10, rcx
    r10 = t157;

    // 0x180ff4329: sete sil
    rsi = t158;

    // 0x180ff4337: mov r11, r12
    r11 = v4301;

    // 0x180ff433a: xor r11, r10
    r11 = t159;

    // 0x180ff433d: imul r11, r10
    r11 = t160;

    // 0x180ff4341: mov rcx, r11
    rcx = v5553;

    // 0x180ff4344: shr rcx, 0x3c
    rcx = t161;

    // 0x180ff4348: mov r15, r11
    r15 = v5553;

    // 0x180ff434b: shr r15, 0x20
    r15 = t162;

    // 0x180ff434f: shr r15, cl
    r15 = t163;

    // 0x180ff4352: xor r15, r11
    r15 = t164;

    // 0x180ff4355: imul r15, r10
    r15 = t165;

    // 0x180ff4359: xor r15, rax
    r15 = t166;

    // 0x180ff436e: sete al
    rax = t167;

    // 0x180ff4371: and eax, esi
    rax = t168;

    // 0x180ff4377: imul rdx, rax
    rdx = t169;

    // 0x180ff4385: sub rax, rdx
    rax = t170;

    // 0x180ff4388: mov r9, rbx
    r9 = v4916;

    // 0x180ff438e: mov rcx, rdi
    rcx = v5044;

    // 0x180ff43a4: or rcx, rsi
    rcx = v5678;

    // 0x180ff43a7: imul rax, rcx
    rax = v5639;

    // 0x180ff43ab: mov r15, rcx
    r15 = v5691;

    // 0x180ff43ae: add rax, rdx
    rax = t171;

    // 0x180ff43c1: sub rdx, rax
    rdx = t172;

    // 0x180ff43c7: imul rdx, rcx
    rdx = v5723;

    // 0x180ff43cb: mov r12, rcx
    r12 = v5731;

    // 0x180ff43ce: mov rcx, qword ptr [rbp - 0x100]
    rcx = v3331;

    // 0x180ff43d5: or rcx, qword ptr [rbp - 0x20]
    rcx = t173;

    // 0x180ff43d9: sete sil
    rsi = t174;

    // 0x180ff43dd: and sil, r8b
    rsi = t175;

    // 0x180ff43ea: mov rdi, qword ptr [rbp - 0x48]
    rdi = v3023;

    // 0x180ff43ee: xor rdi, r10
    rdi = t176;

    // 0x180ff43f1: imul rdi, r10
    rdi = t177;

    // 0x180ff43f5: mov rcx, rdi
    rcx = v5768;

    // 0x180ff43f8: shr rcx, 0x3c
    rcx = t178;

    // 0x180ff43fc: mov r11, rdi
    r11 = v5768;

    // 0x180ff43ff: shr r11, 0x20
    r11 = t179;

    // 0x180ff4403: shr r11, cl
    r11 = t180;

    // 0x180ff4406: movzx ecx, sil
    rcx = t181;

    // 0x180ff440a: mov r8, qword ptr [rbp - 0x68]
    r8 = v3433;

    // 0x180ff440e: and r8d, ecx
    r8 = t182;

    // 0x180ff4411: xor r11, rdi
    r11 = t183;

    // 0x180ff4414: imul r11, r10
    r11 = t184;

    // 0x180ff4418: xor r11, qword ptr [rbp - 0x50]
    r11 = t185;

    // 0x180ff4420: mov rcx, r11
    rcx = v5822;

    // 0x180ff4423: sub rcx, rax
    rcx = t186;

    // 0x180ff4426: sub rcx, rdx
    rcx = t187;

    // 0x180ff4433: add rsi, rcx
    rsi = t188;

    // 0x180ff4440: mov r10, qword ptr [rbp - 0xe8]
    r10 = v3761;

    // 0x180ff444e: mov rcx, r10
    rcx = v5879;

    // 0x180ff4455: mov r11, r10
    r11 = v5879;

    // 0x180ff445c: shr r11, cl
    r11 = v5894;

    // 0x180ff4471: imul rsi, r8
    rsi = t189;

    // 0x180ff4475: mov r10, r8
    r10 = v5804;

    // 0x180ff4478: lea rcx, [rdx + rsi]
    rcx = t190;

    // 0x180ff447c: add rcx, rax
    rcx = t191;

    // 0x180ff447f: mov rdi, r11
    rdi = v5919;

    // 0x180ff4482: sub rdi, rax
    rdi = t192;

    // 0x180ff4485: sub rdi, rdx
    rdi = t193;

    // 0x180ff4488: sub rdi, rsi
    rdi = t194;

    // 0x180ff4495: sub rax, rcx
    rax = t195;

    // 0x180ff449d: sub rdi, rax
    rdi = v5971;

    // 0x180ff44aa: add rdx, rdi
    rdx = t196;

    // 0x180ff44ad: add rcx, qword ptr [rbp - 0x10]
    rcx = t197;

    // 0x180ff44b1: add rcx, rax
    rcx = v6011;

    // 0x180ff44be: add rax, rcx
    rax = t198;

    // 0x180ff44c9: add rax, rdx
    rax = v6029;

    // 0x180ff44da: mov rsi, qword ptr [rbp - 0x98]
    rsi = v4301;

    // 0x180ff44e1: imul rbx, rsi
    rbx = t199;

    // 0x180ff44e5: mov rax, rbx
    rax = v6064;

    // 0x180ff44e8: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v4247;

    // 0x180ff44ef: sub rax, rdx
    rax = t200;

    // 0x180ff44f2: mov rdi, r15
    rdi = v5702;

    // 0x180ff44f5: imul rax, r15
    rax = v6072;

    // 0x180ff4508: and ecx, dword ptr [rbp - 0x18]
    rcx = t201;

    // 0x180ff450b: sub rcx, rdx
    rcx = t202;

    // 0x180ff450e: sub rcx, rax
    rcx = t203;

    // 0x180ff4511: imul rcx, r12
    rcx = v6119;

    // 0x180ff4515: mov r11, r12
    r11 = v5737;

    // 0x180ff4518: add rcx, rax
    rcx = t204;

    // 0x180ff451b: mov r8, qword ptr [rbp - 0xb0]
    r8 = v5178;

    // 0x180ff4522: add rbx, r8
    rbx = t205;

    // 0x180ff4525: imul rbx, r15
    rbx = v6143;

    // 0x180ff4530: add r14, rbx
    r14 = t206;

    // 0x180ff4533: mov r12, rsi
    r12 = v6062;

    // 0x180ff4536: sub rsi, r14
    rsi = t207;

    // 0x180ff4543: add rsi, r9
    rsi = t208;

    // 0x180ff4550: imul r14, r12
    r14 = t209;

    // 0x180ff4554: add r14, r8
    r14 = t210;

    // 0x180ff4557: add rdx, rcx
    rdx = t211;

    // 0x180ff455a: mov r9, rsi
    r9 = v6186;

    // 0x180ff455d: imul r9, r11
    r9 = v6216;

    // 0x180ff4561: sub r14, r9
    r14 = t212;

    // 0x180ff4564: sub r14, rbx
    r14 = t213;

    // 0x180ff456b: imul r14, r10
    r14 = t214;

    // 0x180ff456f: sub rsi, r9
    rsi = t215;

    // 0x180ff4572: sub rsi, r14
    rsi = t216;

    // 0x180ff4575: mov r8, qword ptr [rbp - 0xf8]
    r8 = v4113;

    // 0x180ff4580: or r8, r10
    r8 = v5941;

    // 0x180ff4583: neg rcx
    rcx = t217;

    // 0x180ff4586: imul rcx, r8
    rcx = t218;

    // 0x180ff458a: add rcx, rdx
    rcx = t219;

    // 0x180ff458d: mov r15, qword ptr [rbp - 0x60]
    r15 = v2673;

    // 0x180ff4591: mov rdx, qword ptr [rbp - 0x20]
    rdx = v6041;

    // 0x180ff459c: mov rdx, qword ptr [rbp - 0x58]
    rdx = v3469;

    // 0x180ff45a0: mov rcx, rdx
    rcx = v6328;

    // 0x180ff45a3: neg rcx
    rcx = t220;

    // 0x180ff45a6: sub r13, rdx
    r13 = t221;

    // 0x180ff45a9: imul r13, rdi
    r13 = v6340;

    // 0x180ff45ad: mov rdi, rcx
    rdi = v6332;

    // 0x180ff45b0: sub rdi, r13
    rdi = t222;

    // 0x180ff45b3: lea rax, [rdi + r12]
    rax = t223;

    // 0x180ff45b7: add rdi, qword ptr [rbp - 0xf0]
    rdi = t224;

    // 0x180ff45be: imul rax, r11
    rax = v6362;

    // 0x180ff45c2: sub rdi, rax
    rdi = t225;

    // 0x180ff45c5: add r13, rdx
    r13 = t226;

    // 0x180ff45c8: add r13, rax
    r13 = t227;

    // 0x180ff45cb: imul rdi, r8
    rdi = t228;

    // 0x180ff45cf: add r13, rdi
    r13 = t229;

    // 0x180ff45d6: mov rax, qword ptr [rbp - 0xd0]
    rax = v4843;

    // 0x180ff45dd: sub rax, rdx
    rax = t221;

    // 0x180ff45e0: imul rax, qword ptr [rbp - 0xa8]
    rax = v6425;

    // 0x180ff45e8: sub rcx, rax
    rcx = t230;

    // 0x180ff45eb: mov rdi, rax
    rdi = v6433;

    // 0x180ff45ee: mov r12, qword ptr [rbp - 0xa0]
    r12 = v4351;

    // 0x180ff45f5: add r12, rcx
    r12 = t231;

    // 0x180ff45f8: imul r12, qword ptr [rbp - 0x38]
    r12 = v6449;

    // 0x180ff4607: mov r13, qword ptr [rbp - 0x70]
    r13 = v2844;

    // 0x180ff460e: add rax, rcx
    rax = t232;

    // 0x180ff4611: sub rax, r12
    rax = t233;

    // 0x180ff461e: add rcx, rax
    rcx = t234;

    // 0x180ff4621: add r12, rdi
    r12 = t235;

    // 0x180ff4624: imul rcx, r11
    rcx = v6490;

    // 0x180ff4628: mov r10, r11
    r10 = v6131;

    // 0x180ff462b: add r12, rcx
    r12 = t236;

    // 0x180ff462e: add rdx, r12
    rdx = t237;

    // 0x180ff4631: neg r12
    r12 = t238;

    // 0x180ff4634: imul r12, r8
    r12 = t239;

    // 0x180ff4638: add r12, rdx
    r12 = t240;

    // 0x180ff4642: mov rax, qword ptr [rbp - 0x120]
    rax = v4154;

    // 0x180ff4650: mov r11, r15
    r11 = v6302;

    // 0x180ff4653: mov rdx, qword ptr [rbp - 0x110]
    rdx = v4234;

    // 0x180ff465a: mov rdi, qword ptr [rbp - 0x108]
    rdi = v4288;

    // 0x180ff4661: sub rdx, rdi
    rdx = t241;

    // 0x180ff4664: mov r15, qword ptr [rbp - 0x90]
    r15 = v5702;

    // 0x180ff466b: imul rdx, r15
    rdx = v6578;

    // 0x180ff4678: mov rax, qword ptr [rbp - 0x18]
    rax = v2831;

    // 0x180ff467c: shr rax, cl
    rax = t242;

    // 0x180ff467f: sub rax, rdi
    rax = t243;

    // 0x180ff4682: sub rax, rdx
    rax = t244;

    // 0x180ff4685: imul rax, r10
    rax = v6626;

    // 0x180ff4689: add rax, rdx
    rax = t245;

    // 0x180ff468c: add rdi, rax
    rdi = t246;

    // 0x180ff468f: neg rax
    rax = t247;

    // 0x180ff4692: imul rax, r8
    rax = t248;

    // 0x180ff4696: add rax, rdi
    rax = t249;

    // 0x180ff46a0: add rbx, qword ptr [rbp - 0xb8]
    rbx = t250;

    // 0x180ff46a7: add rbx, r9
    rbx = t251;

    // 0x180ff46aa: add rbx, r14
    rbx = t252;

    // 0x180ff46ad: add rbx, rsi
    rbx = v6701;

    // 0x180ff46c1: add rsi, qword ptr [rbp - 0xc0]
    rsi = t253;

    // 0x180ff46d2: mov rax, qword ptr [rbp - 0x28]
    rax = v5615;

    // 0x180ff46d6: imul rdx, rax
    rdx = t254;

    // 0x180ff46e4: add rcx, rdx
    rcx = t255;

    // 0x180ff46e7: imul rcx, r15
    rcx = v6748;

    // 0x180ff46eb: mov rdi, rcx
    rdi = v6756;

    // 0x180ff46fc: mov rcx, r13
    rcx = v6463;

    // 0x180ff4702: mov r8, qword ptr [rbp - 0x80]
    r8 = v4260;

    // 0x180ff4709: mov r15, r8
    r15 = v6786;

    // 0x180ff471c: mov r12, qword ptr [rbp - 0x68]
    r12 = v5941;

    // 0x180ff4720: imul r14, r12
    r14 = t256;

    // 0x180ff4724: imul rsi, rax
    rsi = t257;

    // 0x180ff472c: sub r8, rsi
    r8 = t258;

    // 0x180ff4739: add rbx, r8
    rbx = t259;

    // 0x180ff473c: imul rbx, r12
    rbx = t260;

    // 0x180ff4740: sub rdx, rdi
    rdx = t261;

    // 0x180ff474d: add rdi, rdx
    rdi = t262;

    // 0x180ff4750: imul rdi, r10
    rdi = v6864;

    // 0x180ff4758: sub rdx, rdi
    rdx = t263;

    // 0x180ff4765: add r11, rdx
    r11 = t264;

    // 0x180ff4768: imul r11, r12
    r11 = t265;

    // 0x180ff476c: or r12, r10
    r12 = t266;

    // 0x180ff4779: mov rax, rcx
    rax = v6775;

    // 0x180ff4786: mov rdi, qword ptr [rbp - 0x30]
    rdi = v4781;

    // 0x180ff479a: or rax, r12
    rax = v6909;

    // 0x180ff479d: mov rcx, qword ptr [rbp - 0x128]
    rcx = v4303;

    // 0x180ff47a4: mov rdi, qword ptr [rbp - 0x40]
    rdi = v5158;

    // 0x180ff47ab: imul rax, rcx
    rax = t267;

    // 0x180ff47af: add rax, rdi
    rax = t268;

    // 0x180ff47b2: mov rdi, qword ptr [rbp - 0x130]
    rdi = v4318;

    // 0x180ff47b9: sub rdi, rax
    rdi = t269;

    // 0x180ff47bc: mov rcx, qword ptr [rbp - 0x78]
    rcx = v3966;

    // 0x180ff47c4: mov r12, qword ptr [rbp - 0x138]
    r12 = v4171;

    // 0x180ff47cb: sub r12, rax
    r12 = t270;

    // 0x180ff47ce: sub r12, rdi
    r12 = v7014;

    // 0x180ff47d1: add rdi, rax
    rdi = v6988;

    // 0x180ff47d4: mov rax, rdi
    rax = v7030;

    // 0x180ff47d7: mov rdi, qword ptr [rbp - 0x88]
    rdi = v4074;

    // 0x180ff47e2: add rax, r12
    rax = v7038;

    // 0x180ff47e5: mov r10, qword ptr [rbp - 0x60]
    r10 = v2673;

    // 0x180ff47f0: add r13, qword ptr [rbp - 0x118]
    r13 = t271;

    // 0x180ff47f7: add r13, r15
    r13 = t272;

    // 0x180ff47fa: sub r13, r14
    r13 = t273;

    // 0x180ff4807: add rax, r13
    rax = t274;

    // 0x180ff480e: mov r13, rcx
    r13 = v7006;

    // 0x180ff4811: sub r15, r14
    r15 = t275;

    // 0x180ff4814: sub r15, rax
    r15 = v7107;

    // 0x180ff4821: add r12, r15
    r12 = t276;

    // 0x180ff4824: mov r15, qword ptr [rbp - 0x80]
    r15 = v4260;

    // 0x180ff482b: add r9, r14
    r9 = t277;

    // 0x180ff482e: add r9, rax
    r9 = v7143;

    // 0x180ff483b: add rax, r9
    rax = t278;

    // 0x180ff4842: add rax, r12
    rax = v7161;

    // 0x180ff484c: add rsi, rbx
    rsi = t279;

    // 0x180ff484f: sub r8, rbx
    r8 = t280;

    // 0x180ff4859: sub rax, rsi
    rax = t281;

    // 0x180ff4860: sub r8, rax
    r8 = v7200;

    // 0x180ff486d: add r9, r8
    r9 = t282;

    // 0x180ff4870: mov r14, qword ptr [rbp - 0x10]
    r14 = v4221;

    // 0x180ff4874: add rsi, r14
    rsi = t283;

    // 0x180ff4877: add rsi, r15
    rsi = t284;

    // 0x180ff487a: add rsi, rax
    rsi = v7250;

    // 0x180ff4887: add rax, rsi
    rax = t285;

    // 0x180ff488e: add rax, r9
    rax = v7268;

    // 0x180ff48a6: mov rsi, rdi
    rsi = v7040;

    // 0x180ff48b3: add rcx, rax
    rcx = v7307;

    // 0x180ff48bd: mov rcx, qword ptr [rbp - 0x50]
    rcx = v5822;

    // 0x180ff48c1: mov rdi, qword ptr [rbp - 0x48]
    rdi = v5919;

    // 0x180ff48c5: sub rdi, rcx
    rdi = t286;

    // 0x180ff48d2: add rax, rdi
    rax = t287;

    // 0x180ff48d5: add rcx, r14
    rcx = t288;

    // 0x180ff48d8: mov rdi, rcx
    rdi = v7350;

    // 0x180ff48e5: add rcx, rdi
    rcx = t289;

    // 0x180ff48ec: add rcx, rax
    rcx = v7362;

    // 0x180ff4900: imul rax, qword ptr [rbp - 0x28]
    rax = t290;

    // 0x180ff4905: sub rdx, r11
    rdx = t291;

    // 0x180ff4912: add rcx, rdx
    rcx = t292;

    // 0x180ff4919: sub rdx, rcx
    rdx = v7399;

    // 0x180ff4926: add r8, rdx
    r8 = t293;

    // 0x180ff492d: add rax, r15
    rax = t294;

    // 0x180ff4930: add rax, qword ptr [rbp - 0x18]
    rax = t295;

    // 0x180ff4934: add rax, qword ptr [rbp - 0x58]
    rax = t296;

    // 0x180ff4938: add rax, r11
    rax = t297;

    // 0x180ff493b: add rax, rcx
    rax = v7467;

    // 0x180ff493e: add rax, r8
    rax = v7475;

    // 0x180ff494b: add rcx, rax
    rcx = t298;

    // 0x180ff494e: add rcx, qword ptr [rbp - 0x20]
    rcx = t299;

    // 0x180ff4952: mov r12, r10
    r12 = v7054;

    // 0x180ff495c: pop rbp
    rbp = v2057;

    // 0x1803aa6f8: mov rsp, r12
    rsp = v7509;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v6294;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v6404;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v6540;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v6559;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v6666;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v6709;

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
    rax = v7046;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x180185f47: mov rsi, r9
    rsi = v7565;

    // 0x180185f4a: mov rdi, rcx
    rdi = v7551;

    // 0x180185f57: mov r15, rcx
    r15 = v7551;

    // 0x180185f5a: imul r15, r14
    r15 = t300;

    // 0x180185f5e: mov r13, r15
    r13 = v7715;

    // 0x180185f61: shr r13, 0x20
    r13 = t301;

    // 0x180185f65: mov rbx, r15
    rbx = v7715;

    // 0x180185f68: shr rbx, 0x3c
    rbx = t302;

    // 0x180185f6c: mov r12, r13
    r12 = v7721;

    // 0x180185f6f: mov ecx, ebx
    rcx = t303;

    // 0x180185f71: shr r12, cl
    r12 = t304;

    // 0x180185f74: xor r12, r15
    r12 = t305;

    // 0x180185f77: imul r12, r14
    r12 = t306;

    // 0x180185f7b: xor r12, rdi
    r12 = t307;

    // 0x180185f7e: shl rsi, 9
    rsi = t308;

    // 0x180185f82: or rsi, r8
    rsi = t309;

    // 0x180185f97: mov ecx, ebx
    rcx = t310;

    // 0x180185f99: shr r13, cl
    r13 = t311;

    // 0x180185f9c: xor r15, r13
    r15 = t312;

    // 0x180185f9f: imul r15, r14
    r15 = t313;

    // 0x180185fa3: xor r15, rdi
    r15 = t314;

    // 0x180185fb0: imul rax, r12
    rax = t315;

    // 0x180185fbb: neg rax
    rax = t316;

    // 0x180185fbe: mov rbx, qword ptr [rcx + rax]
    rbx = 0x0;

    // 0x180185fcc: imul rax, r12
    rax = t317;

    // 0x180185fd7: neg rax
    rax = t318;

    // 0x180185fda: mov rcx, qword ptr [rcx + rax]
    rcx = 0x0;

    // 0x180185fe8: imul rax, r12
    rax = t319;

    // 0x180185ff3: neg rax
    rax = t320;

    // 0x180185ff6: mov r14, qword ptr [rdx + rax]
    r14 = 0x0;

    // 0x180186004: imul rax, r12
    rax = t321;

    // 0x18018600f: neg rax
    rax = t322;

    // 0x180186012: mov rdx, qword ptr [rdx + rax]
    rdx = 0x0;

    // 0x180186020: imul rax, r15
    rax = t323;

    // 0x18018602e: xor r8, rdi
    r8 = t324;

    // 0x180186031: xor r8, rax
    r8 = t325;

    // 0x18018603e: imul rax, r12
    rax = t326;

    // 0x180186049: sub r9, rax
    r9 = t327;

    // 0x18018604c: call r9
    rsp = 0x7fff001fef98;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t328;
    *(uint8_t*)0x7fff001fee4e = t329;
    *(uint8_t*)0x7fff001fee4d = t330;
    *(uint8_t*)0x7fff001fee4c = t331;
    *(uint8_t*)0x7fff001fee4b = t332;
    *(uint8_t*)0x7fff001fee4a = t333;
    *(uint8_t*)0x7fff001fee49 = t334;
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
    *(uint8_t*)0x7fff001fee7f = t335;
    *(uint8_t*)0x7fff001fee7e = t336;
    *(uint8_t*)0x7fff001fee7d = t337;
    *(uint8_t*)0x7fff001fee7c = t338;
    *(uint8_t*)0x7fff001fee7b = t339;
    *(uint8_t*)0x7fff001fee7a = t340;
    *(uint8_t*)0x7fff001fee79 = t341;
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
    *(uint8_t*)0x7fff001fee27 = t342;
    *(uint8_t*)0x7fff001fee26 = t343;
    *(uint8_t*)0x7fff001fee25 = t344;
    *(uint8_t*)0x7fff001fee24 = t345;
    *(uint8_t*)0x7fff001fee23 = t346;
    *(uint8_t*)0x7fff001fee22 = t347;
    *(uint8_t*)0x7fff001fee21 = t348;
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
    *(uint8_t*)0x7fff001feebf = t349;
    *(uint8_t*)0x7fff001feebe = t350;
    *(uint8_t*)0x7fff001feebd = t351;
    *(uint8_t*)0x7fff001feebc = t352;
    *(uint8_t*)0x7fff001feebb = t353;
    *(uint8_t*)0x7fff001feeba = t354;
    *(uint8_t*)0x7fff001feeb9 = t355;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t356;
    *(uint8_t*)0x7fff001feec6 = t357;
    *(uint8_t*)0x7fff001feec5 = t358;
    *(uint8_t*)0x7fff001feec4 = t359;
    *(uint8_t*)0x7fff001feec3 = t360;
    *(uint8_t*)0x7fff001feec2 = t361;
    *(uint8_t*)0x7fff001feec1 = t362;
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
    *(uint8_t*)0x7fff001feee7 = t363;
    *(uint8_t*)0x7fff001feee6 = t364;
    *(uint8_t*)0x7fff001feee5 = t365;
    *(uint8_t*)0x7fff001feee4 = t366;
    *(uint8_t*)0x7fff001feee3 = t367;
    *(uint8_t*)0x7fff001feee2 = t368;
    *(uint8_t*)0x7fff001feee1 = t369;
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
    *(uint8_t*)0x7fff001feeff = t370;
    *(uint8_t*)0x7fff001feefe = t371;
    *(uint8_t*)0x7fff001feefd = t372;
    *(uint8_t*)0x7fff001feefc = t373;
    *(uint8_t*)0x7fff001feefb = t374;
    *(uint8_t*)0x7fff001feefa = t375;
    *(uint8_t*)0x7fff001feef9 = t376;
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
    *(uint8_t*)0x7fff001fef0f = t377;
    *(uint8_t*)0x7fff001fef0e = t378;
    *(uint8_t*)0x7fff001fef0d = t379;
    *(uint8_t*)0x7fff001fef0c = t380;
    *(uint8_t*)0x7fff001fef0b = t381;
    *(uint8_t*)0x7fff001fef0a = t382;
    *(uint8_t*)0x7fff001fef09 = t383;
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
    *(uint8_t*)0x7fff001fef37 = t384;
    *(uint8_t*)0x7fff001fef36 = t385;
    *(uint8_t*)0x7fff001fef35 = t386;
    *(uint8_t*)0x7fff001fef34 = t387;
    *(uint8_t*)0x7fff001fef33 = t388;
    *(uint8_t*)0x7fff001fef32 = t389;
    *(uint8_t*)0x7fff001fef31 = t390;
    *(uint64_t*)0x7fff001fef30 = v2247;

    // 0x1803901d6: mov qword ptr [rsp + 0x100], r12
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x60;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x4;
    *(uint64_t*)0x7fff001fef38 = 0x600000000400;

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
    *(uint8_t*)0x7fff001fef67 = t391;
    *(uint8_t*)0x7fff001fef66 = t392;
    *(uint8_t*)0x7fff001fef65 = t393;
    *(uint8_t*)0x7fff001fef64 = t394;
    *(uint8_t*)0x7fff001fef63 = t395;
    *(uint8_t*)0x7fff001fef62 = t396;
    *(uint8_t*)0x7fff001fef61 = t397;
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
    *(uint8_t*)0x7fff001fef7f = t398;
    *(uint8_t*)0x7fff001fef7e = t399;
    *(uint8_t*)0x7fff001fef7d = t400;
    *(uint8_t*)0x7fff001fef7c = t401;
    *(uint8_t*)0x7fff001fef7b = t402;
    *(uint8_t*)0x7fff001fef7a = t403;
    *(uint8_t*)0x7fff001fef79 = t404;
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
    *(uint8_t*)0x7fff001fefbf = t405;
    *(uint8_t*)0x7fff001fefbe = t406;
    *(uint8_t*)0x7fff001fefbd = t407;
    *(uint8_t*)0x7fff001fefbc = t408;
    *(uint8_t*)0x7fff001fefbb = t409;
    *(uint8_t*)0x7fff001fefba = t410;
    *(uint8_t*)0x7fff001fefb9 = t411;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803abb66: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x18014b7a2: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x18014b7b0: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x18014b7c2: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2742;

    // 0x18014b7d4: mov qword ptr [r12 + 0x1a8], rdx
    *(uint64_t*)0x7fff001fefe8 = v2755;

    // 0x18014b7e9: mov qword ptr [r12 + 0x1b0], rdx
    *(uint64_t*)0x7fff001feff0 = v2770;

    // 0x180ff3a54: push rbp
    *(uint8_t*)0x7fff001fee37 = t405;
    *(uint8_t*)0x7fff001fee36 = t406;
    *(uint8_t*)0x7fff001fee35 = t407;
    *(uint8_t*)0x7fff001fee34 = t408;
    *(uint8_t*)0x7fff001fee33 = t409;
    *(uint8_t*)0x7fff001fee32 = t410;
    *(uint8_t*)0x7fff001fee31 = t411;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180ff3a67: mov qword ptr [rbp - 0x18], r14
    *(uint8_t*)0x7fff001fee1f = t412;
    *(uint8_t*)0x7fff001fee1e = t413;
    *(uint8_t*)0x7fff001fee1d = t414;
    *(uint8_t*)0x7fff001fee1c = t415;
    *(uint8_t*)0x7fff001fee1b = t416;
    *(uint8_t*)0x7fff001fee1a = t417;
    *(uint8_t*)0x7fff001fee19 = t418;
    *(uint64_t*)0x7fff001fee18 = v2831;

    // 0x180ff3a73: mov qword ptr [rbp - 0x60], r12
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x7f;
    *(uint8_t*)0x7fff001fedd4 = 0xff;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x1f;
    *(uint8_t*)0x7fff001fedd1 = 0xee;
    *(uint64_t*)0x7fff001fedd0 = v2673;

    // 0x180ff3a92: cmp rcx, rax
    *(bytes<0>*)<sym> = t419;

    // 0x180ff3a95: mov eax, r14d
    *(bytes<0>*)<sym> = t420;

    // 0x180ff3a98: adc eax, 0
    *(bytes<0>*)<sym> = t421;

    // 0x180ff3aa5: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t422;
    *(uint8_t*)0x7fff001fee06 = t423;
    *(uint8_t*)0x7fff001fee05 = t424;
    *(uint8_t*)0x7fff001fee04 = t425;
    *(uint8_t*)0x7fff001fee03 = t426;
    *(uint8_t*)0x7fff001fee02 = t427;
    *(uint8_t*)0x7fff001fee01 = t428;
    *(uint64_t*)0x7fff001fee00 = v2911;

    // 0x180ff3ab5: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x536832bdf4aa79f;

    // 0x180ff3abb: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v2948;

    // 0x180ff3acb: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x536832bdf4aa7a0;

    // 0x180ff3ad4: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v2978;

    // 0x180ff3ae7: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x297f06d6b18a9140;

    // 0x180ff3aed: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v3010;

    // 0x180ff3b03: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x297f06d6b18a913f;

    // 0x180ff3b09: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fedc7 = 0x8d;
    *(uint8_t*)0x7fff001fedc6 = 0xec;
    *(uint8_t*)0x7fff001fedc5 = 0xbd;
    *(uint8_t*)0x7fff001fedc4 = 0x67;
    *(uint8_t*)0x7fff001fedc3 = 0x56;
    *(uint8_t*)0x7fff001fedc2 = 0x86;
    *(uint8_t*)0x7fff001fedc1 = 0xc;
    *(uint64_t*)0x7fff001fedc0 = v2844;

    // 0x180ff3b10: mov byte ptr [rbp - 1], bl
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x180ff3b6b: mov ecx, ebx
    *(bytes<0>*)<sym> = t429;

    // 0x180ff3b7d: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v3176;

    // 0x180ff3b85: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = t430;
    *(uint8_t*)0x7fff001fedf6 = t431;
    *(uint8_t*)0x7fff001fedf5 = t432;
    *(uint8_t*)0x7fff001fedf4 = t433;
    *(uint8_t*)0x7fff001fedf3 = t434;
    *(uint8_t*)0x7fff001fedf2 = t435;
    *(uint8_t*)0x7fff001fedf1 = t436;
    *(uint64_t*)0x7fff001fedf0 = v3189;

    // 0x180ff3b9f: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t437;
    *(uint8_t*)0x7fff001fee16 = t438;
    *(uint8_t*)0x7fff001fee15 = t439;
    *(uint8_t*)0x7fff001fee14 = t440;
    *(uint8_t*)0x7fff001fee13 = t441;
    *(uint8_t*)0x7fff001fee12 = t442;
    *(uint8_t*)0x7fff001fee11 = t443;
    *(uint64_t*)0x7fff001fee10 = v3222;

    // 0x180ff3bb1: mov qword ptr [rbp - 0x48], rsi
    *(uint8_t*)0x7fff001fedef = t444;
    *(uint8_t*)0x7fff001fedee = t445;
    *(uint8_t*)0x7fff001feded = t446;
    *(uint8_t*)0x7fff001fedec = t447;
    *(uint8_t*)0x7fff001fedeb = t448;
    *(uint8_t*)0x7fff001fedea = t449;
    *(uint8_t*)0x7fff001fede9 = t450;
    *(uint64_t*)0x7fff001fede8 = v3023;

    // 0x180ff3bda: mov qword ptr [rbp - 0x50], r8
    *(uint8_t*)0x7fff001fede7 = t451;
    *(uint8_t*)0x7fff001fede6 = t452;
    *(uint8_t*)0x7fff001fede5 = t453;
    *(uint8_t*)0x7fff001fede4 = t454;
    *(uint8_t*)0x7fff001fede3 = t455;
    *(uint8_t*)0x7fff001fede2 = t456;
    *(uint8_t*)0x7fff001fede1 = t457;
    *(uint64_t*)0x7fff001fede0 = v3211;

    // 0x180ff3bee: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = t458;
    *(uint8_t*)0x7fff001fed36 = t459;
    *(uint8_t*)0x7fff001fed35 = t460;
    *(uint8_t*)0x7fff001fed34 = t461;
    *(uint8_t*)0x7fff001fed33 = t462;
    *(uint8_t*)0x7fff001fed32 = t463;
    *(uint8_t*)0x7fff001fed31 = t464;
    *(uint64_t*)0x7fff001fed30 = v3331;

    // 0x180ff3c37: cmp rdi, rax
    *(bytes<0>*)<sym> = t465;

    // 0x180ff3c3d: mov qword ptr [rbp - 0x68], rcx
    *(uint64_t*)0x7fff001fedc8 = v3433;

    // 0x180ff3c52: cmp r12, rcx
    *(bytes<0>*)<sym> = 0xc95bb7470da8444e;

    // 0x180ff3ccd: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = t466;
    *(uint8_t*)0x7fff001fedde = t467;
    *(uint8_t*)0x7fff001feddd = t468;
    *(uint8_t*)0x7fff001feddc = t469;
    *(uint8_t*)0x7fff001feddb = t470;
    *(uint8_t*)0x7fff001fedda = t471;
    *(uint8_t*)0x7fff001fedd9 = t472;
    *(uint64_t*)0x7fff001fedd8 = v3469;

    // 0x180ff3dce: mov qword ptr [rbp - 0xe8], rdx
    *(uint8_t*)0x7fff001fed4f = 0xe1;
    *(uint8_t*)0x7fff001fed4e = 0xb0;
    *(uint8_t*)0x7fff001fed4d = 0xb1;
    *(uint8_t*)0x7fff001fed4c = 0x92;
    *(uint8_t*)0x7fff001fed4b = 0x72;
    *(uint8_t*)0x7fff001fed4a = 0xad;
    *(uint8_t*)0x7fff001fed49 = 0xe5;
    *(uint64_t*)0x7fff001fed48 = v3761;

    // 0x180ff3dfa: mov qword ptr [rbp - 0xe0], rsi
    *(uint8_t*)0x7fff001fed57 = 0xec;
    *(uint8_t*)0x7fff001fed56 = 0x97;
    *(uint8_t*)0x7fff001fed55 = 0x5b;
    *(uint8_t*)0x7fff001fed54 = 0x70;
    *(uint8_t*)0x7fff001fed53 = 0xad;
    *(uint8_t*)0x7fff001fed52 = 0x35;
    *(uint8_t*)0x7fff001fed51 = 0xd1;
    *(uint64_t*)0x7fff001fed50 = v3857;

    // 0x180ff3e11: mov qword ptr [rbp - 0x78], rbx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v3966;

    // 0x180ff3e57: cmp r9, rax
    *(bytes<0>*)<sym> = 0x14351ebb278d6647;

    // 0x180ff3e68: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v4074;

    // 0x180ff3e7c: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v4113;

    // 0x180ff3eaa: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = t473;
    *(uint8_t*)0x7fff001fed16 = t474;
    *(uint8_t*)0x7fff001fed15 = t475;
    *(uint8_t*)0x7fff001fed14 = t476;
    *(uint8_t*)0x7fff001fed13 = t477;
    *(uint8_t*)0x7fff001fed12 = t478;
    *(uint8_t*)0x7fff001fed11 = t479;
    *(uint64_t*)0x7fff001fed10 = v4154;

    // 0x180ff3ec7: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = 0xa0;
    *(uint8_t*)0x7fff001fecfe = 0xaa;
    *(uint8_t*)0x7fff001fecfd = 0x3b;
    *(uint8_t*)0x7fff001fecfc = 0xe9;
    *(uint8_t*)0x7fff001fecfb = 0x74;
    *(uint8_t*)0x7fff001fecfa = 0x4e;
    *(uint8_t*)0x7fff001fecf9 = 0x9c;
    *(uint64_t*)0x7fff001fecf8 = v4171;

    // 0x180ff3ee3: cmp rax, 0x18
    *(bytes<0>*)<sym> = t480;

    // 0x180ff3ee7: mov esi, r14d
    *(bytes<0>*)<sym> = t420;

    // 0x180ff3eea: adc esi, 0
    *(bytes<0>*)<sym> = t481;

    // 0x180ff3ef1: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = 0xdb;
    *(uint8_t*)0x7fff001fee26 = 0x57;
    *(uint8_t*)0x7fff001fee25 = 0x1c;
    *(uint8_t*)0x7fff001fee24 = 0x6;
    *(uint8_t*)0x7fff001fee23 = 0x29;
    *(uint8_t*)0x7fff001fee22 = 0x78;
    *(uint8_t*)0x7fff001fee21 = 0xde;
    *(uint64_t*)0x7fff001fee20 = v4221;

    // 0x180ff3efa: mov qword ptr [rbp - 0x110], rdx
    *(uint8_t*)0x7fff001fed27 = t482;
    *(uint8_t*)0x7fff001fed26 = t483;
    *(uint8_t*)0x7fff001fed25 = t484;
    *(uint8_t*)0x7fff001fed24 = t485;
    *(uint8_t*)0x7fff001fed23 = t486;
    *(uint8_t*)0x7fff001fed22 = t487;
    *(uint8_t*)0x7fff001fed21 = t488;
    *(uint64_t*)0x7fff001fed20 = v4234;

    // 0x180ff3f06: mov qword ptr [rbp - 0xc8], rdx
    *(uint8_t*)0x7fff001fed6f = t489;
    *(uint8_t*)0x7fff001fed6e = t490;
    *(uint8_t*)0x7fff001fed6d = t491;
    *(uint8_t*)0x7fff001fed6c = t492;
    *(uint8_t*)0x7fff001fed6b = t493;
    *(uint8_t*)0x7fff001fed6a = t494;
    *(uint8_t*)0x7fff001fed69 = t495;
    *(uint64_t*)0x7fff001fed68 = v4247;

    // 0x180ff3f12: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x1;
    *(uint8_t*)0x7fff001fedb3 = 0x7f;
    *(uint8_t*)0x7fff001fedb2 = 0xff;
    *(uint8_t*)0x7fff001fedb1 = 0xb6;
    *(uint64_t*)0x7fff001fedb0 = v4260;

    // 0x180ff3f1b: mov qword ptr [rbp - 0xf0], rdx
    *(uint8_t*)0x7fff001fed47 = t496;
    *(uint8_t*)0x7fff001fed46 = t497;
    *(uint8_t*)0x7fff001fed45 = t498;
    *(uint8_t*)0x7fff001fed44 = t499;
    *(uint8_t*)0x7fff001fed43 = t500;
    *(uint8_t*)0x7fff001fed42 = t501;
    *(uint8_t*)0x7fff001fed41 = t502;
    *(uint64_t*)0x7fff001fed40 = v4273;

    // 0x180ff3f32: mov qword ptr [rbp - 0x108], rdx
    *(uint8_t*)0x7fff001fed2f = t503;
    *(uint8_t*)0x7fff001fed2e = t504;
    *(uint8_t*)0x7fff001fed2d = t505;
    *(uint8_t*)0x7fff001fed2c = t506;
    *(uint8_t*)0x7fff001fed2b = t507;
    *(uint8_t*)0x7fff001fed2a = t508;
    *(uint8_t*)0x7fff001fed29 = t509;
    *(uint64_t*)0x7fff001fed28 = v4288;

    // 0x180ff3f48: mov qword ptr [rbp - 0x128], rdx
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v4303;

    // 0x180ff3f5d: mov qword ptr [rbp - 0x130], rdx
    *(uint8_t*)0x7fff001fed07 = 0xb7;
    *(uint8_t*)0x7fff001fed06 = 0x45;
    *(uint8_t*)0x7fff001fed05 = 0xcb;
    *(uint8_t*)0x7fff001fed04 = 0x2c;
    *(uint8_t*)0x7fff001fed03 = 0x3a;
    *(uint8_t*)0x7fff001fed02 = 0x94;
    *(uint8_t*)0x7fff001fed01 = 0xdf;
    *(uint64_t*)0x7fff001fed00 = v4318;

    // 0x180ff408c: cmp r8, 1
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x180ff4093: cmp r9, 0x10
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ff40bf: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v4781;

    // 0x180ff40d1: mov qword ptr [rbp - 0xa0], rbx
    *(uint8_t*)0x7fff001fed97 = t510;
    *(uint8_t*)0x7fff001fed96 = t511;
    *(uint8_t*)0x7fff001fed95 = t512;
    *(uint8_t*)0x7fff001fed94 = t513;
    *(uint8_t*)0x7fff001fed93 = t514;
    *(uint8_t*)0x7fff001fed92 = t515;
    *(uint8_t*)0x7fff001fed91 = t516;
    *(uint64_t*)0x7fff001fed90 = v4351;

    // 0x180ff40ed: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v4843;

    // 0x180ff40fb: cmp rax, 0x28
    *(bytes<0>*)<sym> = t517;

    // 0x180ff40ff: adc r14d, 0
    *(bytes<0>*)<sym> = t518;

    // 0x180ff4170: mov qword ptr [rbp - 0x118], rdi
    *(uint8_t*)0x7fff001fed1f = t519;
    *(uint8_t*)0x7fff001fed1e = t520;
    *(uint8_t*)0x7fff001fed1d = t521;
    *(uint8_t*)0x7fff001fed1c = t522;
    *(uint8_t*)0x7fff001fed1b = t523;
    *(uint8_t*)0x7fff001fed1a = t524;
    *(uint8_t*)0x7fff001fed19 = t525;
    *(uint64_t*)0x7fff001fed18 = v4965;

    // 0x180ff41e4: cmp rcx, 1
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ff41f2: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v5158;

    // 0x180ff4203: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = 0x67;
    *(uint8_t*)0x7fff001fed86 = 0xdf;
    *(uint8_t*)0x7fff001fed85 = 0x34;
    *(uint8_t*)0x7fff001fed84 = 0x9a;
    *(uint8_t*)0x7fff001fed83 = 0x2d;
    *(uint8_t*)0x7fff001fed82 = 0xa0;
    *(uint8_t*)0x7fff001fed81 = 0x2b;
    *(uint64_t*)0x7fff001fed80 = v5178;

    // 0x180ff421e: mov qword ptr [rbp - 0xb8], rdx
    *(uint8_t*)0x7fff001fed7f = 0x98;
    *(uint8_t*)0x7fff001fed7e = 0x20;
    *(uint8_t*)0x7fff001fed7d = 0xcb;
    *(uint8_t*)0x7fff001fed7c = 0x65;
    *(uint8_t*)0x7fff001fed7b = 0xd2;
    *(uint8_t*)0x7fff001fed7a = 0x5f;
    *(uint8_t*)0x7fff001fed79 = 0xd4;
    *(uint64_t*)0x7fff001fed78 = v5211;

    // 0x180ff4232: mov qword ptr [rdx + rax], rcx
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v5230;

    // 0x180ff42ca: mov qword ptr [rbp - 0x98], r12
    *(uint8_t*)0x7fff001fed9f = t526;
    *(uint8_t*)0x7fff001fed9e = t527;
    *(uint8_t*)0x7fff001fed9d = t528;
    *(uint8_t*)0x7fff001fed9c = t529;
    *(uint8_t*)0x7fff001fed9b = t530;
    *(uint8_t*)0x7fff001fed9a = t531;
    *(uint8_t*)0x7fff001fed99 = t532;
    *(uint64_t*)0x7fff001fed98 = v4301;

    // 0x180ff4310: mov qword ptr [rbp - 0xc0], r15
    *(uint8_t*)0x7fff001fed77 = t533;
    *(uint8_t*)0x7fff001fed76 = t534;
    *(uint8_t*)0x7fff001fed75 = t535;
    *(uint8_t*)0x7fff001fed74 = t536;
    *(uint8_t*)0x7fff001fed73 = t537;
    *(uint8_t*)0x7fff001fed72 = t538;
    *(uint8_t*)0x7fff001fed71 = t539;
    *(uint64_t*)0x7fff001fed70 = v5498;

    // 0x180ff4366: cmp r15, rax
    *(bytes<0>*)<sym> = t540;

    // 0x180ff4371: and eax, esi
    *(bytes<0>*)<sym> = t541;

    // 0x180ff4373: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t542;
    *(uint8_t*)0x7fff001fee0e = t543;
    *(uint8_t*)0x7fff001fee0d = t544;
    *(uint8_t*)0x7fff001fee0c = t545;
    *(uint8_t*)0x7fff001fee0b = t546;
    *(uint8_t*)0x7fff001fee0a = t547;
    *(uint8_t*)0x7fff001fee09 = t548;
    *(uint64_t*)0x7fff001fee08 = v5615;

    // 0x180ff4393: mov qword ptr [rbp - 0xa8], rsi
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v5653;

    // 0x180ff43a0: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v5678;

    // 0x180ff4406: movzx ecx, sil
    *(bytes<0>*)<sym> = t549;
    *(bytes<0>*)<sym> = t550;

    // 0x180ff440e: and r8d, ecx
    *(bytes<0>*)<sym> = t551;

    // 0x180ff441c: mov qword ptr [rbp - 0x50], r11
    *(uint8_t*)0x7fff001fede7 = t552;
    *(uint8_t*)0x7fff001fede6 = t553;
    *(uint8_t*)0x7fff001fede5 = t554;
    *(uint8_t*)0x7fff001fede4 = t555;
    *(uint8_t*)0x7fff001fede3 = t556;
    *(uint8_t*)0x7fff001fede2 = t557;
    *(uint8_t*)0x7fff001fede1 = t558;
    *(uint64_t*)0x7fff001fede0 = v5822;

    // 0x180ff446d: mov qword ptr [rbp - 0x48], r11
    *(uint8_t*)0x7fff001fedef = 0x77;
    *(uint8_t*)0x7fff001fedee = 0x76;
    *(uint8_t*)0x7fff001feded = 0xbb;
    *(uint8_t*)0x7fff001fedec = 0x87;
    *(uint8_t*)0x7fff001fedeb = 0x56;
    *(uint8_t*)0x7fff001fedea = 0xb1;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v5919;

    // 0x180ff44cc: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t559;
    *(uint8_t*)0x7fff001fee16 = t560;
    *(uint8_t*)0x7fff001fee15 = t561;
    *(uint8_t*)0x7fff001fee14 = t562;
    *(uint8_t*)0x7fff001fee13 = t563;
    *(uint8_t*)0x7fff001fee12 = t564;
    *(uint8_t*)0x7fff001fee11 = t565;
    *(uint64_t*)0x7fff001fee10 = v6041;

    // 0x180ff4508: and ecx, dword ptr [rbp - 0x18]
    *(bytes<0>*)<sym> = t566;

    // 0x180ff4529: mov qword ptr [rbp - 0x90], r15
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v5702;

    // 0x180ff4567: mov qword ptr [rbp - 0x68], r10
    *(uint8_t*)0x7fff001fedcf = t567;
    *(uint8_t*)0x7fff001fedce = t568;
    *(uint8_t*)0x7fff001fedcd = t569;
    *(uint8_t*)0x7fff001fedcc = t570;
    *(uint8_t*)0x7fff001fedcb = t571;
    *(uint8_t*)0x7fff001fedca = t572;
    *(uint8_t*)0x7fff001fedc9 = t573;
    *(uint64_t*)0x7fff001fedc8 = v5941;

    // 0x180ff4595: mov qword ptr [r15], rdx
    *(uint8_t*)0x7fff001fee47 = t574;
    *(uint8_t*)0x7fff001fee46 = t575;
    *(uint8_t*)0x7fff001fee45 = t576;
    *(uint8_t*)0x7fff001fee44 = t577;
    *(uint8_t*)0x7fff001fee43 = t578;
    *(uint8_t*)0x7fff001fee42 = t579;
    *(uint8_t*)0x7fff001fee41 = t580;
    *(uint64_t*)0x7fff001fee40 = v6304;

    // 0x180ff4598: mov qword ptr [r15 + 0x38], rcx
    *(uint8_t*)0x7fff001fee7f = t581;
    *(uint8_t*)0x7fff001fee7e = t582;
    *(uint8_t*)0x7fff001fee7d = t583;
    *(uint8_t*)0x7fff001fee7c = t584;
    *(uint8_t*)0x7fff001fee7b = t585;
    *(uint8_t*)0x7fff001fee7a = t586;
    *(uint8_t*)0x7fff001fee79 = t587;
    *(uint64_t*)0x7fff001fee78 = v6294;

    // 0x180ff45d2: mov qword ptr [r15 + 0x78], r13
    *(uint8_t*)0x7fff001feebf = t588;
    *(uint8_t*)0x7fff001feebe = t589;
    *(uint8_t*)0x7fff001feebd = t590;
    *(uint8_t*)0x7fff001feebc = t591;
    *(uint8_t*)0x7fff001feebb = t592;
    *(uint8_t*)0x7fff001feeba = t593;
    *(uint8_t*)0x7fff001feeb9 = t594;
    *(uint64_t*)0x7fff001feeb8 = v6404;

    // 0x180ff463b: mov qword ptr [r15 + 0x80], r12
    *(uint8_t*)0x7fff001feec7 = t595;
    *(uint8_t*)0x7fff001feec6 = t596;
    *(uint8_t*)0x7fff001feec5 = t597;
    *(uint8_t*)0x7fff001feec4 = t598;
    *(uint8_t*)0x7fff001feec3 = t599;
    *(uint8_t*)0x7fff001feec2 = t600;
    *(uint8_t*)0x7fff001feec1 = t601;
    *(uint64_t*)0x7fff001feec0 = v6540;

    // 0x180ff4649: mov qword ptr [r15 + 0xb8], rax
    *(uint8_t*)0x7fff001feeff = t602;
    *(uint8_t*)0x7fff001feefe = t603;
    *(uint8_t*)0x7fff001feefd = t604;
    *(uint8_t*)0x7fff001feefc = t605;
    *(uint8_t*)0x7fff001feefb = t606;
    *(uint8_t*)0x7fff001feefa = t607;
    *(uint8_t*)0x7fff001feef9 = t608;
    *(uint64_t*)0x7fff001feef8 = v6559;

    // 0x180ff4699: mov qword ptr [r11 + 0xc8], rax
    *(uint8_t*)0x7fff001fef0f = t609;
    *(uint8_t*)0x7fff001fef0e = t610;
    *(uint8_t*)0x7fff001fef0d = t611;
    *(uint8_t*)0x7fff001fef0c = t612;
    *(uint8_t*)0x7fff001fef0b = t613;
    *(uint8_t*)0x7fff001fef0a = t614;
    *(uint8_t*)0x7fff001fef09 = t615;
    *(uint64_t*)0x7fff001fef08 = v6666;

    // 0x180ff46b0: mov qword ptr [r11 + 0xf0], rbx
    *(uint8_t*)0x7fff001fef37 = t616;
    *(uint8_t*)0x7fff001fef36 = t617;
    *(uint8_t*)0x7fff001fef35 = t618;
    *(uint8_t*)0x7fff001fef34 = t619;
    *(uint8_t*)0x7fff001fef33 = t620;
    *(uint8_t*)0x7fff001fef32 = t621;
    *(uint8_t*)0x7fff001fef31 = t622;
    *(uint64_t*)0x7fff001fef30 = v6709;

    // 0x180ff46ee: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t623;
    *(uint8_t*)0x7fff001fee1e = t624;
    *(uint8_t*)0x7fff001fee1d = t625;
    *(uint8_t*)0x7fff001fee1c = t626;
    *(uint8_t*)0x7fff001fee1b = t627;
    *(uint8_t*)0x7fff001fee1a = t628;
    *(uint8_t*)0x7fff001fee19 = t629;
    *(uint64_t*)0x7fff001fee18 = v6756;

    // 0x180ff4754: mov qword ptr [rbp - 0x58], rdi
    *(uint8_t*)0x7fff001feddf = t630;
    *(uint8_t*)0x7fff001fedde = t631;
    *(uint8_t*)0x7fff001feddd = t632;
    *(uint8_t*)0x7fff001feddc = t633;
    *(uint8_t*)0x7fff001feddb = t634;
    *(uint8_t*)0x7fff001fedda = t635;
    *(uint8_t*)0x7fff001fedd9 = t636;
    *(uint64_t*)0x7fff001fedd8 = v6872;

    // 0x180ff47e9: mov qword ptr [r10 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t637;
    *(uint8_t*)0x7fff001fefb6 = t638;
    *(uint8_t*)0x7fff001fefb5 = t639;
    *(uint8_t*)0x7fff001fefb4 = t640;
    *(uint8_t*)0x7fff001fefb3 = t641;
    *(uint8_t*)0x7fff001fefb2 = t642;
    *(uint8_t*)0x7fff001fefb1 = t643;
    *(uint64_t*)0x7fff001fefb0 = v7046;

    // 0x180ff4845: mov qword ptr [r10 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t644;
    *(uint8_t*)0x7fff001fefde = t645;
    *(uint8_t*)0x7fff001fefdd = t646;
    *(uint8_t*)0x7fff001fefdc = t647;
    *(uint8_t*)0x7fff001fefdb = t648;
    *(uint8_t*)0x7fff001fefda = t649;
    *(uint8_t*)0x7fff001fefd9 = t650;
    *(uint64_t*)0x7fff001fefd8 = v7173;

    // 0x180ff4891: mov qword ptr [r10 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = t651;
    *(uint8_t*)0x7fff001fefe6 = t652;
    *(uint8_t*)0x7fff001fefe5 = t653;
    *(uint8_t*)0x7fff001fefe4 = t654;
    *(uint8_t*)0x7fff001fefe3 = t655;
    *(uint8_t*)0x7fff001fefe2 = t656;
    *(uint8_t*)0x7fff001fefe1 = t657;
    *(uint64_t*)0x7fff001fefe0 = v7280;

    // 0x180ff48b6: mov qword ptr [r10 + 0x1a8], rcx
    *(uint64_t*)0x7fff001fefe8 = v7309;

    // 0x180ff48ef: mov qword ptr [r10 + 0x1b0], rcx
    *(uint8_t*)0x7fff001feff7 = t658;
    *(uint8_t*)0x7fff001feff6 = t659;
    *(uint8_t*)0x7fff001feff5 = t660;
    *(uint8_t*)0x7fff001feff4 = t661;
    *(uint8_t*)0x7fff001feff3 = t662;
    *(uint8_t*)0x7fff001feff2 = t663;
    *(uint8_t*)0x7fff001feff1 = t664;
    *(uint64_t*)0x7fff001feff0 = v7374;

    // 0x1803aa6fb: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3a;
    *(uint8_t*)0x7fff001fee39 = 0xa7;
    *(uint64_t*)0x7fff001fee38 = 0x1803aa700;

    // 0x1803aa708: call 0x180185f38
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3a;
    *(uint8_t*)0x7fff001feff9 = 0xa7;
    *(uint64_t*)0x7fff001feff8 = 0x1803aa70d;

    // 0x180185f38: push r15
    *(uint8_t*)0x7fff001feff7 = t665;
    *(uint8_t*)0x7fff001feff6 = t666;
    *(uint8_t*)0x7fff001feff5 = t667;
    *(uint8_t*)0x7fff001feff4 = t668;
    *(uint8_t*)0x7fff001feff3 = t669;
    *(uint8_t*)0x7fff001feff2 = t670;
    *(uint8_t*)0x7fff001feff1 = t671;
    *(uint64_t*)0x7fff001feff0 = v7559;

    // 0x180185f3a: push r14
    *(uint8_t*)0x7fff001fefef = t672;
    *(uint8_t*)0x7fff001fefee = t673;
    *(uint8_t*)0x7fff001fefed = t674;
    *(uint8_t*)0x7fff001fefec = t675;
    *(uint8_t*)0x7fff001fefeb = t676;
    *(uint8_t*)0x7fff001fefea = t677;
    *(uint8_t*)0x7fff001fefe9 = t678;
    *(uint64_t*)0x7fff001fefe8 = v7563;

    // 0x180185f3c: push r13
    *(uint8_t*)0x7fff001fefe7 = t679;
    *(uint8_t*)0x7fff001fefe6 = t680;
    *(uint8_t*)0x7fff001fefe5 = t681;
    *(uint8_t*)0x7fff001fefe4 = t682;
    *(uint8_t*)0x7fff001fefe3 = t683;
    *(uint8_t*)0x7fff001fefe2 = t684;
    *(uint8_t*)0x7fff001fefe1 = t685;
    *(uint64_t*)0x7fff001fefe0 = v7583;

    // 0x180185f3e: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v7573;

    // 0x180185f40: push rsi
    *(uint8_t*)0x7fff001fefd7 = t686;
    *(uint8_t*)0x7fff001fefd6 = t687;
    *(uint8_t*)0x7fff001fefd5 = t688;
    *(uint8_t*)0x7fff001fefd4 = t689;
    *(uint8_t*)0x7fff001fefd3 = t690;
    *(uint8_t*)0x7fff001fefd2 = t691;
    *(uint8_t*)0x7fff001fefd1 = t692;
    *(uint64_t*)0x7fff001fefd0 = v7579;

    // 0x180185f41: push rdi
    *(uint8_t*)0x7fff001fefcf = t693;
    *(uint8_t*)0x7fff001fefce = t694;
    *(uint8_t*)0x7fff001fefcd = t695;
    *(uint8_t*)0x7fff001fefcc = t696;
    *(uint8_t*)0x7fff001fefcb = t697;
    *(uint8_t*)0x7fff001fefca = t698;
    *(uint8_t*)0x7fff001fefc9 = t699;
    *(uint64_t*)0x7fff001fefc8 = v7537;

    // 0x180185f42: push rbx
    *(uint8_t*)0x7fff001fefc7 = t700;
    *(uint8_t*)0x7fff001fefc6 = t701;
    *(uint8_t*)0x7fff001fefc5 = t702;
    *(uint8_t*)0x7fff001fefc4 = t703;
    *(uint8_t*)0x7fff001fefc3 = t704;
    *(uint8_t*)0x7fff001fefc2 = t705;
    *(uint8_t*)0x7fff001fefc1 = t706;
    *(uint64_t*)0x7fff001fefc0 = v7571;

    // 0x180185f6f: mov ecx, ebx
    *(bytes<0>*)<sym> = t707;

    // 0x180185f97: mov ecx, ebx
    *(bytes<0>*)<sym> = t707;

    // 0x18018604c: call r9
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x1;
    *(uint8_t*)0x7fff001fef9b = 0x80;
    *(uint8_t*)0x7fff001fef9a = 0x18;
    *(uint8_t*)0x7fff001fef99 = 0x60;
    *(uint64_t*)0x7fff001fef98 = 0x18018604f;

    // 0xf8d9d311a58076c6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t708;
    *(uint8_t*)0x0 = t708;

    // 0xf8d9d311a58076c8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t709;
    *(uint8_t*)0x0 = t709;

    // 0xf8d9d311a58076ca: add byte ptr [rax], al
    *(uint8_t*)0x0 = t710;
    *(uint8_t*)0x0 = t710;

    // 0xf8d9d311a58076cc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t711;
    *(uint8_t*)0x0 = t711;

    // 0xf8d9d311a58076ce: add byte ptr [rax], al
    *(uint8_t*)0x0 = t712;
    *(uint8_t*)0x0 = t712;

    // 0xf8d9d311a58076d0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t713;
    *(uint8_t*)0x0 = t713;

    // 0xf8d9d311a58076d2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t714;
    *(uint8_t*)0x0 = t714;

    // 0xf8d9d311a58076d4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t715;
    *(uint8_t*)0x0 = t715;

    // 0xf8d9d311a58076d6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t716;
    *(uint8_t*)0x0 = t716;

    // 0xf8d9d311a58076d8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t717;
    *(uint8_t*)0x0 = t717;

    // 0xf8d9d311a58076da: add byte ptr [rax], al
    *(uint8_t*)0x0 = t718;
    *(uint8_t*)0x0 = t718;

    // 0xf8d9d311a58076dc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t719;
    *(uint8_t*)0x0 = t719;

    // 0xf8d9d311a58076de: add byte ptr [rax], al
    *(uint8_t*)0x0 = t720;
    *(uint8_t*)0x0 = t720;

    // 0xf8d9d311a58076e0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t721;
    *(uint8_t*)0x0 = t721;

    // 0xf8d9d311a58076e2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t722;
    *(uint8_t*)0x0 = t722;

    // 0xf8d9d311a58076e4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t723;
    *(uint8_t*)0x0 = t723;

    // 0xf8d9d311a58076e6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t724;
    *(uint8_t*)0x0 = t724;

    // 0xf8d9d311a58076e8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t725;
    *(uint8_t*)0x0 = t725;

    // 0xf8d9d311a58076ea: add byte ptr [rax], al
    *(uint8_t*)0x0 = t726;
    *(uint8_t*)0x0 = t726;

    // 0xf8d9d311a58076ec: add byte ptr [rax], al
    *(uint8_t*)0x0 = t727;
    *(uint8_t*)0x0 = t727;

    // 0xf8d9d311a58076ee: add byte ptr [rax], al
    *(uint8_t*)0x0 = t728;
    *(uint8_t*)0x0 = t728;

    // 0xf8d9d311a58076f0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t729;
    *(uint8_t*)0x0 = t729;

    // 0xf8d9d311a58076f2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t730;
    *(uint8_t*)0x0 = t730;

    // 0xf8d9d311a58076f4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t731;
    *(uint8_t*)0x0 = t731;

    // 0xf8d9d311a58076f6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t732;
    *(uint8_t*)0x0 = t732;

    // 0xf8d9d311a58076f8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t733;
    *(uint8_t*)0x0 = t733;

    // 0xf8d9d311a58076fa: add byte ptr [rax], al
    *(uint8_t*)0x0 = t734;
    *(uint8_t*)0x0 = t734;

    // 0xf8d9d311a58076fc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t735;
    *(uint8_t*)0x0 = t735;

    // 0xf8d9d311a58076fe: add byte ptr [rax], al
    *(uint8_t*)0x0 = t736;
    *(uint8_t*)0x0 = t736;

    // 0xf8d9d311a5807700: add byte ptr [rax], al
    *(uint8_t*)0x0 = t737;
    *(uint8_t*)0x0 = t737;

    // 0xf8d9d311a5807702: add byte ptr [rax], al
    *(uint8_t*)0x0 = t738;
    *(uint8_t*)0x0 = t738;

    // 0xf8d9d311a5807704: add byte ptr [rax], al
    *(uint8_t*)0x0 = t739;
    *(uint8_t*)0x0 = t739;

    // 0xf8d9d311a5807706: add byte ptr [rax], al
    *(uint8_t*)0x0 = t740;
    *(uint8_t*)0x0 = t740;

    // 0xf8d9d311a5807708: add byte ptr [rax], al
    *(uint8_t*)0x0 = t741;
    *(uint8_t*)0x0 = t741;

    // 0xf8d9d311a580770a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t742;
    *(uint8_t*)0x0 = t742;

    // 0xf8d9d311a580770c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t743;
    *(uint8_t*)0x0 = t743;

    // 0xf8d9d311a580770e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t744;
    *(uint8_t*)0x0 = t744;

    // 0xf8d9d311a5807710: add byte ptr [rax], al
    *(uint8_t*)0x0 = t745;
    *(uint8_t*)0x0 = t745;

    // 0xf8d9d311a5807712: add byte ptr [rax], al
    *(uint8_t*)0x0 = t746;
    *(uint8_t*)0x0 = t746;

    // 0xf8d9d311a5807714: add byte ptr [rax], al
    *(uint8_t*)0x0 = t747;
    *(uint8_t*)0x0 = t747;

    // 0xf8d9d311a5807716: add byte ptr [rax], al
    *(uint8_t*)0x0 = t748;
    *(uint8_t*)0x0 = t748;

    // 0xf8d9d311a5807718: add byte ptr [rax], al
    *(uint8_t*)0x0 = t749;
    *(uint8_t*)0x0 = t749;

    // 0xf8d9d311a580771a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t750;
    *(uint8_t*)0x0 = t750;
```
