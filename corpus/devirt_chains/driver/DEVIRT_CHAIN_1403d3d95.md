# Devirtualized pseudocode — chain driver_1403d3d95

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403d3d95` |
| seed | `0x4412097786a0eff2` |
| insns_emulated | `1107` |
| expected_insns | `892` |
| halt_reason | `cpu_fault=1 (disasm='div r8' va=0x140097e22)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x140097e22` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1004 |
| raw mem_writes | 1332 |
| stmts after lifting | 2336 |
| constant-only writes before fold | 1081 |
| constant-only writes after fold  | 1081 |
| byte-stores coalesced | 138 |
| stmts killed by DCE | 707 |
| CSE duplicate RHS avoided | 45 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.07 |

## Final register state (meta.final_regs)

```
   rax = 0xffffffffffffffff
   rcx = 0x1
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feea0
   rip = 0x140097e22
```

## CSE common sub-expressions

```
    t1 = (v2953 ^ v2951)
    t2 = (v2955 * v2951)
    t3 = (v2966 >> 0x3c)
    t4 = (v2975 >> 0x20)
    t5 = (v2977 >> (zext<64>(extract<7:0>(v2968)) & 0x3f))
    t6 = (v2993 ^ v2991)
    t7 = (v2995 * v2991)
    t8 = (v3006 >> 0x3c)
    t9 = (v3015 >> 0x20)
   t10 = (v3017 >> (zext<64>(extract<7:0>(v3008)) & 0x3f))
   t11 = (v2984 ^ v2962)
   t12 = (v3031 * v2951)
   t13 = (v3024 ^ v3002)
   t14 = (v3042 * v2991)
   t15 = (v3049 ^ v3038)
   t16 = (v3060 ^ v3053)
   t17 = (v3093 ^ v3080)
   t18 = (v3095 * v3080)
   t19 = (v3106 >> 0x3c)
   t20 = (v3115 >> 0x20)
   t21 = (v3117 >> (zext<64>(extract<7:0>(v3108)) & 0x3f))
   t22 = (v3124 ^ v3102)
   t23 = (v3131 * v3080)
   t24 = (v3138 ^ v3038)
   t25 = (v3160 ^ v3153)
   t26 = (v3171 ^ v3169)
   t27 = (v3173 * v3169)
   t28 = (v3184 >> 0x3c)
   t29 = (v3193 >> 0x20)
   t30 = (v3195 >> (zext<64>(extract<7:0>(v3186)) & 0x3f))
   t31 = (v3202 ^ v3180)
   t32 = (v3209 * v3169)
   t33 = (v3216 ^ v3038)
   t34 = (v3227 ^ v3220)
   t35 = concat(0x0, ((v3241 == 1) ? 0x1 : 0x0))
   t36 = (v3260 ^ v3258)
   t37 = (v3262 * v3258)
   t38 = (v3273 >> 0x3c)
   t39 = (v3282 >> 0x20)
   t40 = (v3284 >> (zext<64>(extract<7:0>(v3275)) & 0x3f))
   t41 = (v3300 ^ v3298)
   t42 = (v3302 * v3298)
   t43 = (v3313 >> 0x3c)
   t44 = (v3322 >> 0x20)
   t45 = (v3324 >> (zext<64>(extract<7:0>(v3315)) & 0x3f))
   t46 = (v3291 ^ v3269)
   t47 = (v3338 * v3258)
   t48 = (v3331 ^ v3309)
   t49 = (v3349 * v3298)
   t50 = (v3356 ^ v3345)
   t51 = (v3367 ^ v3360)
   t52 = (v3378 ^ v3376)
   t53 = (v3391 * v3376)
   t54 = (v3402 >> 0x3c)
   t55 = (v3411 >> 0x20)
   t56 = (v3413 >> (zext<64>(extract<7:0>(v3404)) & 0x3f))
   t57 = (v3420 ^ v3398)
   t58 = (v3427 * v3376)
   t59 = (v3434 ^ v3345)
   t60 = (v3445 ^ v3438)
   t61 = (v3447 | v3369)
   t62 = concat(0x0, ((v3479 == 1) ? 0x1 : 0x0))
   t63 = (v3256 ^ v3483)
   t64 = (v3485 * v3483)
   t65 = (v3496 >> 0x3c)
   t66 = (v3505 >> 0x20)
   t67 = (v3507 >> (zext<64>(extract<7:0>(v3498)) & 0x3f))
   t68 = (v3514 ^ v3492)
   t69 = (v3521 * v3483)
   t70 = concat(0x0, (0x1 & ((v3479 == 1) ? 0x1 : 0x0)))
   t71 = (v3528 ^ v3345)
   t72 = concat(0x0, ((v3563 == 1) ? 0x1 : 0x0))
   t73 = (v3582 ^ v3580)
   t74 = (v3586 * v3580)
   t75 = (v3597 >> 0x3c)
   t76 = (v3606 >> 0x20)
   t77 = (v3608 >> (zext<64>(extract<7:0>(v3599)) & 0x3f))
   t78 = zext<?>(v3623)
   t79 = zext<?>(v3626)
   t80 = (v3615 ^ v3593)
   t81 = (v3647 * v3580)
   t82 = (v3660 ^ v3658)
   t83 = (v3662 * v3658)
   t84 = (v3673 >> 0x3c)
   t85 = (v3682 >> 0x20)
   t86 = (v3684 >> (zext<64>(extract<7:0>(v3675)) & 0x3f))
   t87 = (v3691 ^ v3669)
   t88 = (v3698 * v3658)
   t89 = (v3654 ^ v3705)
   t90 = (v3718 ^ v3716)
   t91 = (v3731 * v3716)
   t92 = (v3742 >> 0x3c)
   t93 = (v3751 >> 0x20)
   t94 = (v3753 >> (zext<64>(extract<7:0>(v3744)) & 0x3f))
   t95 = (v3767 ^ v3709)
   t96 = (v3760 ^ v3738)
   t97 = (v3776 * v3716)
   t98 = (v3783 ^ v3705)
   t99 = (v3794 ^ v3787)
  t100 = (v3796 | v3769)
  t101 = (v3812 ^ v3810)
  t102 = (v3814 * v3810)
  t103 = (v3825 >> 0x3c)
  t104 = (v3834 >> 0x20)
  t105 = (v3836 >> (zext<64>(extract<7:0>(v3827)) & 0x3f))
  t106 = (v3843 ^ v3821)
  t107 = (v3850 * v3810)
  t108 = (v3857 ^ v3705)
  t109 = (v3868 ^ v3861)
  t110 = (v3870 | v3803)
  t111 = concat(0x0, ((v3893 == 1) ? 0x1 : 0x0))
  t112 = (v3162 | v3062)
  t113 = zext<?>(v3917)
  t114 = (v3236 | v3899)
  t115 = concat(0x0, ((v3983 == 0) ? 0x1 : 0x0))
  t116 = (v3985 | v3953)
  t117 = (v3987 | v3634)
  t118 = (v3994 | v3925)
  t119 = (v4019 * v4012)
  t120 = (v4025 + v4021)
  t121 = (v4027 * v2051)
  t122 = (v5038 ^ v5034)
  t123 = (v5040 * v5034)
  t124 = (v5051 >> 0x3c)
  t125 = (v5060 >> 0x20)
  t126 = (v5062 >> (zext<64>(extract<7:0>(v5053)) & 0x3f))
  t127 = (v5069 ^ v5047)
  t128 = (v5076 * v5034)
  t129 = (v5083 ^ v3038)
  t130 = (v5105 + v5087)
  t131 = concat(0x0, ((v5128 == 1) ? 0x1 : 0x0))
  t132 = zext<?>(v5134)
  t133 = (v5144 ^ v5142)
  t134 = (v5146 * v5142)
  t135 = (v5157 >> 0x3c)
  t136 = (v5166 >> 0x20)
  t137 = (v5168 >> (zext<64>(extract<7:0>(v5159)) & 0x3f))
  t138 = (v5175 ^ v5153)
  t139 = (v5182 * v5142)
  t140 = (v5189 ^ v3345)
  t141 = (v5107 * v5135)
  t142 = (v5230 - v5213)
  t143 = (v5242 + v5213)
  t144 = (v5200 - v5246)
  t145 = (v5262 + v5254)
  t146 = (v5264 * v5272)
  t147 = (v5280 ^ v5278)
  t148 = (v5282 * v5278)
  t149 = (v5293 >> 0x3c)
  t150 = (v5302 >> 0x20)
  t151 = (v5304 >> (zext<64>(extract<7:0>(v5295)) & 0x3f))
  t152 = (v5318 - v5246)
  t153 = (v5320 - v5274)
  t154 = (v5311 ^ v5289)
  t155 = (v5336 * v5278)
  t156 = (v5343 ^ v3705)
  t157 = (v5371 - v5246)
  t158 = (v5373 - v5274)
  t159 = (v5381 - v5367)
  t160 = (v5397 + v5389)
  t161 = (v5246 + v4052)
  t162 = (v5407 + v5274)
  t163 = (v5415 + v5367)
  t164 = (v5431 + v5423)
  t165 = (v5399 * v5441)
  t166 = (v5433 + v5443)
  t167 = (v5036 - v5468)
  t168 = (v5483 + v5475)
  t169 = (v5493 * v5217)
  t170 = (v5468 + v5495)
  t171 = (v5501 - v5508)
  t172 = (v5524 + v5516)
  t173 = (v5495 + v5534)
  t174 = (v5485 - v5538)
  t175 = (v5546 * v5272)
  t176 = (v5562 + v5569)
  t177 = (v5579 - v5508)
  t178 = (v5581 - v5534)
  t179 = (v5589 - v5554)
  t180 = (v5605 + v5597)
  t181 = (v5621 * v5569)
  t182 = (v5623 - v5508)
  t183 = (v5627 - v5534)
  t184 = (v5635 - v5554)
  t185 = (v5643 - v5615)
  t186 = (v5659 + v5651)
  t187 = (v5534 + v5508)
  t188 = (v5669 + v5554)
  t189 = (v5677 + v5615)
  t190 = (v5693 + v5685)
  t191 = (v5661 * v5441)
  t192 = (v5695 + v5705)
  t193 = (v5743 - v5750)
  t194 = (v5760 + v5752)
  t195 = (v5770 | v5619)
  t196 = (v5762 * v5774)
  t197 = (v5792 + v5750)
  t198 = (v5815 + v4082)
  t199 = (v5817 + v5838)
  t200 = (v5854 | v5856)
  t201 = (v5865 | v5772)
  t202 = (v5867 | v5858)
  t203 = (v5858 | v5892)
  t204 = (v5846 * v5894)
  t205 = (v5571 + v5838)
  t206 = (v5916 - v5912)
  t207 = (v5932 + v5924)
  t208 = (v5942 * v4136)
  t209 = (v5944 + v5838)
  t210 = (v5948 - v5912)
  t211 = (v5960 - v5956)
  t212 = (v5976 + v5968)
  t213 = (v5988 + v5912)
  t214 = (v5996 + v5956)
  t215 = (v6012 + v6004)
  t216 = (v5978 * v5772)
  t217 = (v6014 + v6022)
  t218 = (v6077 + v6079)
  t219 = (v6069 + v6081)
  t220 = zext<?>(v6114)
  t221 = (v6156 * v5856)
  t222 = (v6067 - v6158)
  t223 = (v6089 - v6158)
  t224 = (v6158 + v6148)
  t225 = (v6278 * v5856)
  t226 = (v6286 + v6199)
  t227 = -(v6290)
  t228 = (v6290 + v6329)
  t229 = (v6333 - v6329)
  t230 = (v6357 | v3627)
  t231 = (v6349 * v6359)
  t232 = (v6366 + v6341)
  t233 = (v6433 - v6431)
  t234 = (v6435 - v6424)
  t235 = (v6453 + v6451)
  t236 = (v6463 * v6455)
  t237 = (v6479 + v6465)
  t238 = (v6577 - v6060)
  t239 = (v6587 + v6589)
  t240 = (v6591 + v6579)
  t241 = (v6181 - v6607)
  t242 = (v6611 * v6359)
  t243 = (v6189 + v6607)
  t244 = (v6623 + v6619)
  t245 = (v6723 - v6714)
  t246 = (v6725 * v5894)
  t247 = (v6733 + v6714)
  t248 = (v6956 & v6721)
  t249 = (v6958 | v6933)
  t250 = (v6933 - v6737)
  t251 = (v6987 + v6973)
  t252 = (v7003 * v6980)
  t253 = (v7005 - v6737)
  t254 = (v7015 - v7011)
  t255 = (v7011 + v6737)
  t256 = (v7023 * v7039)
  t257 = (v7031 + v7041)
  t258 = (v7066 - v7064)
  t259 = (v7076 + v7068)
  t260 = (v7078 * v7086)
  t261 = (v7092 - v7064)
  t262 = (v7094 - v7088)
  t263 = (v7112 + v7110)
  t264 = (v7064 + v4052)
  t265 = (v7122 + v7088)
  t266 = (v7138 + v7130)
  t267 = (v7114 * v7039)
  t268 = (v7140 + v7148)
  t269 = (v7171 * v7173)
  t270 = (v7179 * v7173)
  t271 = (v7185 + v7181)
  t272 = (v7181 - v7195)
  t273 = (v7207 + v7199)
  t274 = (v7209 * v7086)
  t275 = (v7199 - v7217)
  t276 = (v7229 + v7221)
  t277 = (v7221 - v7239)
  t278 = (v7251 + v7243)
  t279 = (v7253 * v7039)
  t280 = (v7175 + v4095)
  t281 = (v7265 + v7195)
  t282 = (v7273 + v7217)
  t283 = (v7281 + v7239)
  t284 = (v7289 + v7261)
  t285 = (v7305 + v7297)
  t286 = (v7307 + v5447)
  t287 = (v7489 * v7487)
  t288 = (v7495 >> 0x20)
  t289 = (v7504 >> 0x3c)
  t290 = (v7497 >> (zext<64>(extract<7:0>(v7506)) & 0x3f))
  t291 = (v7513 ^ v7491)
  t292 = (v7520 * v7487)
  t293 = (v7527 ^ v7355)
  t294 = (v7551 * v7531)
  t295 = (v7557 ^ v7355)
  t296 = (v7559 ^ v7553)
  t297 = (v7531 * v7485)
  t298 = (v7577 - v7573)
  t299 = (v7709 * v7707)
  t300 = (v7715 >> 0x20)
  t301 = (v7724 >> 0x3c)
  t302 = (v7717 >> (zext<64>(extract<7:0>(v7726)) & 0x3f))
  t303 = (v7733 ^ v7711)
  t304 = (v7742 * v7707)
  t305 = (v7749 ^ v7705)
  t306 = (v7740 * v7753)
  t307 = -(v7760)
  t308 = zext<?>(v7776)
  t309 = zext<?>(v7783)
  t310 = (v7800 * v7753)
  t311 = -(v7802)
  t312 = (v7818 * v7753)
  t313 = -(v7820)
  t314 = (v7836 * v7753)
  t315 = (v7842 ^ v7705)
  t316 = (v7844 ^ v7838)
  t317 = (v7874 * v7753)
  t318 = (v7880 - v7876)
  t319 = (v7964 * v7962)
  t320 = (v7970 >> 0x20)
  t321 = (v7979 >> 0x3c)
  t322 = (v7972 >> (zext<64>(extract<7:0>(v7981)) & 0x3f))
  t323 = (v7988 ^ v7966)
  t324 = (v7997 * v7962)
  t325 = (v8004 ^ v7958)
  t326 = (v8029 * v8008)
  t327 = -(v8031)
  t328 = (v8047 * v8008)
  t329 = (v8053 ^ v7958)
  t330 = (v8055 ^ v8049)
  t331 = (v8069 * v8008)
  t332 = (v8075 - v8071)
  t333 = (v8141 * v8139)
  t334 = (v8147 >> 0x20)
  t335 = (v8156 >> 0x3c)
  t336 = (v8149 >> (zext<64>(extract<7:0>(v8158)) & 0x3f))
  t337 = (v8165 ^ v8143)
  t338 = (v8172 * v8139)
  t339 = (v8179 ^ v8137)
  t340 = (v8190 * v8183)
  t341 = (v8196 ^ v8192)
  t342 = (v8205 * v8183)
  t343 = (v8211 ^ v8207)
  t344 = (v8220 * v8183)
  t345 = (v8226 ^ v8222)
  t346 = extract<63:56>(v2048)
  t347 = extract<55:48>(v2048)
  t348 = extract<47:40>(v2048)
  t349 = extract<39:32>(v2048)
  t350 = extract<31:24>(v2048)
  t351 = extract<23:16>(v2048)
  t352 = extract<15:8>(v2048)
  t353 = extract<63:56>(v2050)
  t354 = extract<55:48>(v2050)
  t355 = extract<47:40>(v2050)
  t356 = extract<39:32>(v2050)
  t357 = extract<31:24>(v2050)
  t358 = extract<23:16>(v2050)
  t359 = extract<15:8>(v2050)
  t360 = extract<63:56>(v2054)
  t361 = extract<55:48>(v2054)
  t362 = extract<47:40>(v2054)
  t363 = extract<39:32>(v2054)
  t364 = extract<31:24>(v2054)
  t365 = extract<23:16>(v2054)
  t366 = extract<15:8>(v2054)
  t367 = extract<63:56>(v2058)
  t368 = extract<55:48>(v2058)
  t369 = extract<47:40>(v2058)
  t370 = extract<39:32>(v2058)
  t371 = extract<31:24>(v2058)
  t372 = extract<23:16>(v2058)
  t373 = extract<15:8>(v2058)
  t374 = extract<63:56>(v2056)
  t375 = extract<55:48>(v2056)
  t376 = extract<47:40>(v2056)
  t377 = extract<39:32>(v2056)
  t378 = extract<31:24>(v2056)
  t379 = extract<23:16>(v2056)
  t380 = extract<15:8>(v2056)
  t381 = extract<63:56>(v2051)
  t382 = extract<55:48>(v2051)
  t383 = extract<47:40>(v2051)
  t384 = extract<39:32>(v2051)
  t385 = extract<31:24>(v2051)
  t386 = extract<23:16>(v2051)
  t387 = extract<15:8>(v2051)
  t388 = extract<63:56>(v2053)
  t389 = extract<55:48>(v2053)
  t390 = extract<47:40>(v2053)
  t391 = extract<39:32>(v2053)
  t392 = extract<31:24>(v2053)
  t393 = extract<23:16>(v2053)
  t394 = extract<15:8>(v2053)
  t395 = extract<63:56>(v2055)
  t396 = extract<55:48>(v2055)
  t397 = extract<47:40>(v2055)
  t398 = extract<39:32>(v2055)
  t399 = extract<31:24>(v2055)
  t400 = extract<23:16>(v2055)
  t401 = extract<15:8>(v2055)
  t402 = extract<63:56>(v2057)
  t403 = extract<55:48>(v2057)
  t404 = extract<47:40>(v2057)
  t405 = extract<39:32>(v2057)
  t406 = extract<31:24>(v2057)
  t407 = extract<23:16>(v2057)
  t408 = extract<15:8>(v2057)
  t409 = extract<63:56>(v2403)
  t410 = extract<55:48>(v2403)
  t411 = extract<47:40>(v2403)
  t412 = extract<39:32>(v2403)
  t413 = extract<31:24>(v2403)
  t414 = extract<23:16>(v2403)
  t415 = extract<15:8>(v2403)
  t416 = extract<63:56>(v2059)
  t417 = extract<55:48>(v2059)
  t418 = extract<47:40>(v2059)
  t419 = extract<39:32>(v2059)
  t420 = extract<31:24>(v2059)
  t421 = extract<23:16>(v2059)
  t422 = extract<15:8>(v2059)
  t423 = extract<63:56>(v2049)
  t424 = extract<55:48>(v2049)
  t425 = extract<47:40>(v2049)
  t426 = extract<39:32>(v2049)
  t427 = extract<31:24>(v2049)
  t428 = extract<23:16>(v2049)
  t429 = extract<15:8>(v2049)
  t430 = extract<63:56>(v3062)
  t431 = extract<55:48>(v3062)
  t432 = extract<47:40>(v3062)
  t433 = extract<39:32>(v3062)
  t434 = extract<31:24>(v3062)
  t435 = extract<23:16>(v3062)
  t436 = extract<15:8>(v3062)
  t437 = extract<63:56>(v2794)
  t438 = extract<55:48>(v2794)
  t439 = extract<47:40>(v2794)
  t440 = extract<39:32>(v2794)
  t441 = extract<31:24>(v2794)
  t442 = extract<23:16>(v2794)
  t443 = extract<15:8>(v2794)
  t444 = extract<63:56>(v3038)
  t445 = extract<55:48>(v3038)
  t446 = extract<47:40>(v3038)
  t447 = extract<39:32>(v3038)
  t448 = extract<31:24>(v3038)
  t449 = extract<23:16>(v3038)
  t450 = extract<15:8>(v3038)
  t451 = extract<63:56>(v3256)
  t452 = extract<55:48>(v3256)
  t453 = extract<47:40>(v3256)
  t454 = extract<39:32>(v3256)
  t455 = extract<31:24>(v3256)
  t456 = extract<23:16>(v3256)
  t457 = extract<15:8>(v3256)
  t458 = (v3541 - v3548)
  t459 = (0x1 & ((v3479 == 1) ? 0x1 : 0x0))
  t460 = zext<?>(v3622)
  t461 = (extract<31:0>(v3565) & v3623)
  t462 = extract<63:56>(v3627)
  t463 = extract<55:48>(v3627)
  t464 = extract<47:40>(v3627)
  t465 = extract<39:32>(v3627)
  t466 = extract<31:24>(v3626)
  t467 = extract<23:16>(v3626)
  t468 = extract<15:8>(v3626)
  t469 = extract<63:56>(v3584)
  t470 = extract<55:48>(v3584)
  t471 = extract<47:40>(v3584)
  t472 = extract<39:32>(v3584)
  t473 = extract<31:24>(v3584)
  t474 = extract<23:16>(v3584)
  t475 = extract<15:8>(v3584)
  t476 = extract<63:56>(v3899)
  t477 = extract<55:48>(v3899)
  t478 = extract<47:40>(v3899)
  t479 = extract<39:32>(v3899)
  t480 = extract<31:24>(v3899)
  t481 = extract<23:16>(v3899)
  t482 = extract<15:8>(v3899)
  t483 = (extract<31:0>(v3897) & 0x1)
  t484 = extract<63:56>(v3918)
  t485 = extract<55:48>(v3918)
  t486 = extract<47:40>(v3918)
  t487 = extract<39:32>(v3918)
  t488 = extract<31:24>(v3917)
  t489 = extract<23:16>(v3917)
  t490 = extract<15:8>(v3917)
  t491 = extract<63:56>(v3994)
  t492 = extract<55:48>(v3994)
  t493 = extract<47:40>(v3994)
  t494 = extract<39:32>(v3994)
  t495 = extract<31:24>(v3994)
  t496 = extract<23:16>(v3994)
  t497 = extract<15:8>(v3994)
  t498 = extract<63:56>(v4037)
  t499 = extract<55:48>(v4037)
  t500 = extract<47:40>(v4037)
  t501 = extract<39:32>(v4037)
  t502 = extract<31:24>(v4037)
  t503 = extract<23:16>(v4037)
  t504 = extract<15:8>(v4037)
  t505 = extract<63:56>(v4065)
  t506 = extract<55:48>(v4065)
  t507 = extract<47:40>(v4065)
  t508 = extract<39:32>(v4065)
  t509 = extract<31:24>(v4065)
  t510 = extract<23:16>(v4065)
  t511 = extract<15:8>(v4065)
  t512 = extract<63:56>(v4082)
  t513 = extract<55:48>(v4082)
  t514 = extract<47:40>(v4082)
  t515 = extract<39:32>(v4082)
  t516 = extract<31:24>(v4082)
  t517 = extract<23:16>(v4082)
  t518 = extract<15:8>(v4082)
  t519 = extract<63:56>(v4136)
  t520 = extract<55:48>(v4136)
  t521 = extract<47:40>(v4136)
  t522 = extract<39:32>(v4136)
  t523 = extract<31:24>(v4136)
  t524 = extract<23:16>(v4136)
  t525 = extract<15:8>(v4136)
  t526 = extract<63:56>(v4162)
  t527 = extract<55:48>(v4162)
  t528 = extract<47:40>(v4162)
  t529 = extract<39:32>(v4162)
  t530 = extract<31:24>(v4162)
  t531 = extract<23:16>(v4162)
  t532 = extract<15:8>(v4162)
  t533 = extract<63:56>(v4175)
  t534 = extract<55:48>(v4175)
  t535 = extract<47:40>(v4175)
  t536 = extract<39:32>(v4175)
  t537 = extract<31:24>(v4175)
  t538 = extract<23:16>(v4175)
  t539 = extract<15:8>(v4175)
  t540 = extract<63:56>(v4121)
  t541 = extract<55:48>(v4121)
  t542 = extract<47:40>(v4121)
  t543 = extract<39:32>(v4121)
  t544 = extract<31:24>(v4121)
  t545 = extract<23:16>(v4121)
  t546 = extract<15:8>(v4121)
  t547 = extract<63:56>(v4080)
  t548 = extract<55:48>(v4080)
  t549 = extract<47:40>(v4080)
  t550 = extract<39:32>(v4080)
  t551 = extract<31:24>(v4080)
  t552 = extract<23:16>(v4080)
  t553 = extract<15:8>(v4080)
  t554 = extract<63:56>(v4504)
  t555 = extract<55:48>(v4504)
  t556 = extract<47:40>(v4504)
  t557 = extract<39:32>(v4504)
  t558 = extract<31:24>(v4504)
  t559 = extract<23:16>(v4504)
  t560 = extract<15:8>(v4504)
  t561 = extract<63:56>(v5087)
  t562 = extract<55:48>(v5087)
  t563 = extract<47:40>(v5087)
  t564 = extract<39:32>(v5087)
  t565 = extract<31:24>(v5087)
  t566 = extract<23:16>(v5087)
  t567 = extract<15:8>(v5087)
  t568 = (extract<31:0>(v5132) & extract<31:0>(v5130))
  t569 = extract<63:56>(v5193)
  t570 = extract<55:48>(v5193)
  t571 = extract<47:40>(v5193)
  t572 = extract<39:32>(v5193)
  t573 = extract<31:24>(v5193)
  t574 = extract<23:16>(v5193)
  t575 = extract<15:8>(v5193)
  t576 = extract<63:56>(v5135)
  t577 = extract<55:48>(v5135)
  t578 = extract<47:40>(v5135)
  t579 = extract<39:32>(v5135)
  t580 = extract<31:24>(v5134)
  t581 = extract<23:16>(v5134)
  t582 = extract<15:8>(v5134)
  t583 = extract<63:56>(v5347)
  t584 = extract<55:48>(v5347)
  t585 = extract<47:40>(v5347)
  t586 = extract<39:32>(v5347)
  t587 = extract<31:24>(v5347)
  t588 = extract<23:16>(v5347)
  t589 = extract<15:8>(v5347)
  t590 = extract<63:56>(v5447)
  t591 = extract<55:48>(v5447)
  t592 = extract<47:40>(v5447)
  t593 = extract<39:32>(v5447)
  t594 = extract<31:24>(v5447)
  t595 = extract<23:16>(v5447)
  t596 = extract<15:8>(v5447)
  t597 = extract<63:56>(v5709)
  t598 = extract<55:48>(v5709)
  t599 = extract<47:40>(v5709)
  t600 = extract<39:32>(v5709)
  t601 = extract<31:24>(v5709)
  t602 = extract<23:16>(v5709)
  t603 = extract<15:8>(v5709)
  t604 = extract<63:56>(v5774)
  t605 = extract<55:48>(v5774)
  t606 = extract<47:40>(v5774)
  t607 = extract<39:32>(v5774)
  t608 = extract<31:24>(v5774)
  t609 = extract<23:16>(v5774)
  t610 = extract<15:8>(v5774)
  t611 = extract<63:56>(v5796)
  t612 = extract<55:48>(v5796)
  t613 = extract<47:40>(v5796)
  t614 = extract<39:32>(v5796)
  t615 = extract<31:24>(v5796)
  t616 = extract<23:16>(v5796)
  t617 = extract<15:8>(v5796)
  t618 = extract<63:56>(v5874)
  t619 = extract<55:48>(v5874)
  t620 = extract<47:40>(v5874)
  t621 = extract<39:32>(v5874)
  t622 = extract<31:24>(v5874)
  t623 = extract<23:16>(v5874)
  t624 = extract<15:8>(v5874)
  t625 = extract<63:56>(v5894)
  t626 = extract<55:48>(v5894)
  t627 = extract<47:40>(v5894)
  t628 = extract<39:32>(v5894)
  t629 = extract<31:24>(v5894)
  t630 = extract<23:16>(v5894)
  t631 = extract<15:8>(v5894)
  t632 = extract<63:56>(v6026)
  t633 = extract<55:48>(v6026)
  t634 = extract<47:40>(v6026)
  t635 = extract<39:32>(v6026)
  t636 = extract<31:24>(v6026)
  t637 = extract<23:16>(v6026)
  t638 = extract<15:8>(v6026)
  t639 = extract<63:56>(v6045)
  t640 = extract<55:48>(v6045)
  t641 = extract<47:40>(v6045)
  t642 = extract<39:32>(v6045)
  t643 = extract<31:24>(v6045)
  t644 = extract<23:16>(v6045)
  t645 = extract<15:8>(v6045)
  t646 = (extract<31:0>(v6079) * 0x78d68704)
  t647 = extract<63:56>(v6162)
  t648 = extract<55:48>(v6162)
  t649 = extract<47:40>(v6162)
  t650 = extract<39:32>(v6162)
  t651 = extract<31:24>(v6162)
  t652 = extract<23:16>(v6162)
  t653 = extract<15:8>(v6162)
  t654 = extract<63:56>(v6300)
  t655 = extract<55:48>(v6300)
  t656 = extract<47:40>(v6300)
  t657 = extract<39:32>(v6300)
  t658 = extract<31:24>(v6114)
  t659 = extract<23:16>(v6114)
  t660 = extract<15:8>(v6114)
  t661 = extract<63:56>(v6370)
  t662 = extract<55:48>(v6370)
  t663 = extract<47:40>(v6370)
  t664 = extract<39:32>(v6370)
  t665 = extract<31:24>(v6370)
  t666 = extract<23:16>(v6370)
  t667 = extract<15:8>(v6370)
  t668 = extract<63:56>(v6487)
  t669 = extract<55:48>(v6487)
  t670 = extract<47:40>(v6487)
  t671 = extract<39:32>(v6487)
  t672 = extract<31:24>(v6487)
  t673 = extract<23:16>(v6487)
  t674 = extract<15:8>(v6487)
  t675 = extract<63:56>(v6631)
  t676 = extract<55:48>(v6631)
  t677 = extract<47:40>(v6631)
  t678 = extract<39:32>(v6631)
  t679 = extract<31:24>(v6631)
  t680 = extract<23:16>(v6631)
  t681 = extract<15:8>(v6631)
  t682 = extract<63:56>(v7045)
  t683 = extract<55:48>(v7045)
  t684 = extract<47:40>(v7045)
  t685 = extract<39:32>(v7045)
  t686 = extract<31:24>(v7045)
  t687 = extract<23:16>(v7045)
  t688 = extract<15:8>(v7045)
  t689 = extract<63:56>(v7152)
  t690 = extract<55:48>(v7152)
  t691 = extract<47:40>(v7152)
  t692 = extract<39:32>(v7152)
  t693 = extract<31:24>(v7152)
  t694 = extract<23:16>(v7152)
  t695 = extract<15:8>(v7152)
  t696 = extract<63:56>(v7361)
  t697 = extract<55:48>(v7361)
  t698 = extract<47:40>(v7361)
  t699 = extract<39:32>(v7361)
  t700 = extract<31:24>(v7361)
  t701 = extract<23:16>(v7361)
  t702 = extract<15:8>(v7361)
  t703 = extract<63:56>(v7369)
  t704 = extract<55:48>(v7369)
  t705 = extract<47:40>(v7369)
  t706 = extract<39:32>(v7369)
  t707 = extract<31:24>(v7369)
  t708 = extract<23:16>(v7369)
  t709 = extract<15:8>(v7369)
  t710 = extract<63:56>(v7401)
  t711 = extract<55:48>(v7401)
  t712 = extract<47:40>(v7401)
  t713 = extract<39:32>(v7401)
  t714 = extract<31:24>(v7401)
  t715 = extract<23:16>(v7401)
  t716 = extract<15:8>(v7401)
  t717 = extract<63:56>(v7399)
  t718 = extract<55:48>(v7399)
  t719 = extract<47:40>(v7399)
  t720 = extract<39:32>(v7399)
  t721 = extract<31:24>(v7399)
  t722 = extract<23:16>(v7399)
  t723 = extract<15:8>(v7399)
  t724 = extract<63:56>(v7405)
  t725 = extract<55:48>(v7405)
  t726 = extract<47:40>(v7405)
  t727 = extract<39:32>(v7405)
  t728 = extract<31:24>(v7405)
  t729 = extract<23:16>(v7405)
  t730 = extract<15:8>(v7405)
  t731 = extract<63:56>(v7385)
  t732 = extract<55:48>(v7385)
  t733 = extract<47:40>(v7385)
  t734 = extract<39:32>(v7385)
  t735 = extract<31:24>(v7385)
  t736 = extract<23:16>(v7385)
  t737 = extract<15:8>(v7385)
  t738 = extract<63:56>(v7383)
  t739 = extract<55:48>(v7383)
  t740 = extract<47:40>(v7383)
  t741 = extract<39:32>(v7383)
  t742 = extract<31:24>(v7383)
  t743 = extract<23:16>(v7383)
  t744 = extract<15:8>(v7383)
  t745 = extract<63:56>(v7483)
  t746 = extract<55:48>(v7483)
  t747 = extract<47:40>(v7483)
  t748 = extract<39:32>(v7483)
  t749 = extract<31:24>(v7483)
  t750 = extract<23:16>(v7483)
  t751 = extract<15:8>(v7483)
  t752 = extract<63:56>(v7566)
  t753 = extract<55:48>(v7566)
  t754 = extract<47:40>(v7566)
  t755 = extract<39:32>(v7566)
  t756 = extract<31:24>(v7566)
  t757 = extract<23:16>(v7566)
  t758 = extract<15:8>(v7566)
  t759 = extract<63:56>(v7391)
  t760 = extract<55:48>(v7391)
  t761 = extract<47:40>(v7391)
  t762 = extract<39:32>(v7391)
  t763 = extract<31:24>(v7391)
  t764 = extract<23:16>(v7391)
  t765 = extract<15:8>(v7391)
  t766 = extract<63:56>(v7573)
  t767 = extract<55:48>(v7573)
  t768 = extract<47:40>(v7573)
  t769 = extract<39:32>(v7573)
  t770 = extract<31:24>(v7573)
  t771 = extract<23:16>(v7573)
  t772 = extract<15:8>(v7573)
  t773 = (extract<31:0>(v7753) * 0xcdddc476)
  t774 = (v7776 ^ 0xffffffff)
  t775 = (v7783 - 0xe2eaae55)
  t776 = extract<63:56>(v7766)
  t777 = extract<55:48>(v7766)
  t778 = extract<47:40>(v7766)
  t779 = extract<39:32>(v7766)
  t780 = extract<31:24>(v7766)
  t781 = extract<23:16>(v7766)
  t782 = extract<15:8>(v7766)
  t783 = extract<63:56>(v7705)
  t784 = extract<55:48>(v7705)
  t785 = extract<47:40>(v7705)
  t786 = extract<39:32>(v7705)
  t787 = extract<31:24>(v7705)
  t788 = extract<23:16>(v7705)
  t789 = extract<15:8>(v7705)
  t790 = extract<63:56>(v7777)
  t791 = extract<55:48>(v7777)
  t792 = extract<47:40>(v7777)
  t793 = extract<39:32>(v7777)
  t794 = extract<31:24>(v7776)
  t795 = extract<23:16>(v7776)
  t796 = extract<15:8>(v7776)
  t797 = extract<63:56>(v7958)
  t798 = extract<55:48>(v7958)
  t799 = extract<47:40>(v7958)
  t800 = extract<39:32>(v7958)
  t801 = extract<31:24>(v7958)
  t802 = extract<23:16>(v7958)
  t803 = extract<15:8>(v7958)
  t804 = extract<63:56>(v8008)
  t805 = extract<55:48>(v8008)
  t806 = extract<47:40>(v8008)
  t807 = extract<39:32>(v8008)
  t808 = extract<31:24>(v8008)
  t809 = extract<23:16>(v8008)
  t810 = extract<15:8>(v8008)
  t811 = (v8213 & v8198)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x140ef9281: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140901647: mov rbp, rsp
    rbp = v2770;

    // 0x140901651: mov rbx, r12
    rbx = v2673;

    // 0x140901654: mov rsi, qword ptr [r12 + 8]
    rsi = v2048;

    // 0x140901659: mov rdx, qword ptr [r12 + 0xa8]
    rdx = v2315;

    // 0x140901665: mov r15, qword ptr [r12 + 0x198]
    r15 = v2731;

    // 0x14090168e: mov rax, rdx
    rax = v2796;

    // 0x1409016a2: mov rax, r12
    rax = v2862;

    // 0x1409016b5: imul rcx, r9
    rcx = v2882;

    // 0x1409016e3: mov rdi, rsi
    rdi = v2794;

    // 0x1409016e6: xor rdi, rax
    rdi = t1;

    // 0x1409016e9: imul rdi, rax
    rdi = t2;

    // 0x1409016ed: mov rcx, rdi
    rcx = v2962;

    // 0x1409016f0: shr rcx, 0x3c
    rcx = t3;

    // 0x1409016f4: mov r14, rdi
    r14 = v2962;

    // 0x1409016f7: shr r14, 0x20
    r14 = t4;

    // 0x1409016fb: shr r14, cl
    r14 = t5;

    // 0x140901708: mov r10, rsi
    r10 = v2794;

    // 0x14090170b: xor r10, r8
    r10 = t6;

    // 0x14090170e: imul r10, r8
    r10 = t7;

    // 0x140901712: mov rcx, r10
    rcx = v3002;

    // 0x140901715: shr rcx, 0x3c
    rcx = t8;

    // 0x140901719: mov r11, r10
    r11 = v3002;

    // 0x14090171c: shr r11, 0x20
    r11 = t9;

    // 0x140901720: shr r11, cl
    r11 = t10;

    // 0x140901723: xor r14, rdi
    r14 = t11;

    // 0x140901726: imul r14, rax
    r14 = t12;

    // 0x14090172a: xor r11, r10
    r11 = t13;

    // 0x14090172d: imul r11, r8
    r11 = t14;

    // 0x140901731: xor r11, r14
    r11 = t15;

    // 0x14090173e: xor rax, r11
    rax = t16;

    // 0x140901753: mov rdi, rsi
    rdi = v2794;

    // 0x140901756: xor rdi, rax
    rdi = t17;

    // 0x140901759: imul rdi, rax
    rdi = t18;

    // 0x14090175d: mov rcx, rdi
    rcx = v3102;

    // 0x140901760: shr rcx, 0x3c
    rcx = t19;

    // 0x140901764: mov r10, rdi
    r10 = v3102;

    // 0x140901767: shr r10, 0x20
    r10 = t20;

    // 0x14090176b: shr r10, cl
    r10 = t21;

    // 0x14090176e: xor r10, rdi
    r10 = t22;

    // 0x140901771: imul r10, rax
    r10 = t23;

    // 0x140901779: xor r10, r14
    r10 = t24;

    // 0x140901786: xor r8, r10
    r8 = t25;

    // 0x140901793: mov rdi, rsi
    rdi = v2794;

    // 0x140901796: xor rdi, rax
    rdi = t26;

    // 0x140901799: imul rdi, rax
    rdi = t27;

    // 0x14090179d: mov rcx, rdi
    rcx = v3180;

    // 0x1409017a0: shr rcx, 0x3c
    rcx = t28;

    // 0x1409017a4: mov r10, rdi
    r10 = v3180;

    // 0x1409017a7: shr r10, 0x20
    r10 = t29;

    // 0x1409017ab: shr r10, cl
    r10 = t30;

    // 0x1409017ae: xor r10, rdi
    r10 = t31;

    // 0x1409017b1: imul r10, rax
    r10 = t32;

    // 0x1409017b5: xor r10, r14
    r10 = t33;

    // 0x1409017c4: xor rsi, r10
    rsi = t34;

    // 0x1409017c7: sete al
    rax = t35;

    // 0x1409017ce: mov rdx, qword ptr [rbx + 0x158]
    rdx = v2059;

    // 0x1409017df: mov rdi, rdx
    rdi = v3256;

    // 0x1409017e2: xor rdi, rax
    rdi = t36;

    // 0x1409017e5: imul rdi, rax
    rdi = t37;

    // 0x1409017e9: mov rcx, rdi
    rcx = v3269;

    // 0x1409017ec: shr rcx, 0x3c
    rcx = t38;

    // 0x1409017f0: mov r10, rdi
    r10 = v3269;

    // 0x1409017f3: shr r10, 0x20
    r10 = t39;

    // 0x1409017f7: shr r10, cl
    r10 = t40;

    // 0x140901804: mov r14, rdx
    r14 = v3256;

    // 0x140901807: xor r14, r13
    r14 = t41;

    // 0x14090180a: imul r14, r13
    r14 = t42;

    // 0x14090180e: mov rcx, r14
    rcx = v3309;

    // 0x140901811: shr rcx, 0x3c
    rcx = t43;

    // 0x140901815: mov r11, r14
    r11 = v3309;

    // 0x140901818: shr r11, 0x20
    r11 = t44;

    // 0x14090181c: shr r11, cl
    r11 = t45;

    // 0x14090181f: xor r10, rdi
    r10 = t46;

    // 0x140901822: imul r10, rax
    r10 = t47;

    // 0x140901826: xor r11, r14
    r11 = t48;

    // 0x140901829: imul r11, r13
    r11 = t49;

    // 0x14090182d: xor r11, r10
    r11 = t50;

    // 0x14090183a: xor rax, r11
    rax = t51;

    // 0x140901847: mov r11, rdx
    r11 = v3256;

    // 0x140901851: xor r11, rdi
    r11 = t52;

    // 0x140901854: imul r11, rdi
    r11 = t53;

    // 0x140901858: mov rcx, r11
    rcx = v3398;

    // 0x14090185b: shr rcx, 0x3c
    rcx = t54;

    // 0x14090185f: mov r14, r11
    r14 = v3398;

    // 0x140901862: shr r14, 0x20
    r14 = t55;

    // 0x140901866: shr r14, cl
    r14 = t56;

    // 0x140901869: xor r14, r11
    r14 = t57;

    // 0x14090186c: imul r14, rdi
    r14 = t58;

    // 0x140901870: xor r14, r10
    r14 = t59;

    // 0x14090187d: xor rcx, r14
    rcx = t60;

    // 0x14090188a: or rcx, rax
    rcx = t61;

    // 0x14090188d: sete dil
    rdi = t62;

    // 0x14090189b: xor rdx, rax
    rdx = t63;

    // 0x14090189e: imul rdx, rax
    rdx = t64;

    // 0x1409018a2: mov rcx, rdx
    rcx = v3492;

    // 0x1409018a5: shr rcx, 0x3c
    rcx = t65;

    // 0x1409018a9: mov r14, rdx
    r14 = v3492;

    // 0x1409018ac: shr r14, 0x20
    r14 = t66;

    // 0x1409018b0: shr r14, cl
    r14 = t67;

    // 0x1409018b3: xor r14, rdx
    r14 = t68;

    // 0x1409018b6: imul r14, rax
    r14 = t69;

    // 0x1409018bd: and al, dil
    rax = t70;

    // 0x1409018c0: xor r14, r10
    r14 = t71;

    // 0x1409018d2: sete dil
    rdi = t72;

    // 0x1409018dd: mov rcx, qword ptr [rbx + 0xf8]
    rcx = v2053;

    // 0x1409018ee: mov r14, rcx
    r14 = v3578;

    // 0x1409018f1: mov rdx, rcx
    rdx = v3578;

    // 0x1409018f4: xor r14, r11
    r14 = t73;

    // 0x1409018f7: imul r14, r11
    r14 = t74;

    // 0x1409018fb: mov rcx, r14
    rcx = v3593;

    // 0x1409018fe: shr rcx, 0x3c
    rcx = t75;

    // 0x140901902: mov r13, r14
    r13 = v3593;

    // 0x140901905: shr r13, 0x20
    r13 = t76;

    // 0x140901909: shr r13, cl
    r13 = t77;

    // 0x14090190c: movzx eax, al
    rax = t78;

    // 0x14090190f: and edi, eax
    rdi = t79;

    // 0x140901911: mov rbx, rdi
    rbx = v3627;

    // 0x140901918: xor r13, r14
    r13 = t80;

    // 0x14090191b: imul r13, r11
    r13 = t81;

    // 0x140901929: mov r14, rdx
    r14 = v3584;

    // 0x14090192c: xor r14, r11
    r14 = t82;

    // 0x14090192f: imul r14, r11
    r14 = t83;

    // 0x140901933: mov rcx, r14
    rcx = v3669;

    // 0x140901936: shr rcx, 0x3c
    rcx = t84;

    // 0x14090193a: mov rax, r14
    rax = v3669;

    // 0x14090193d: shr rax, 0x20
    rax = t85;

    // 0x140901941: shr rax, cl
    rax = t86;

    // 0x140901944: xor rax, r14
    rax = t87;

    // 0x140901947: imul rax, r11
    rax = t88;

    // 0x14090194b: xor r13, rax
    r13 = t89;

    // 0x140901958: mov rdi, rdx
    rdi = v3584;

    // 0x14090195f: xor rdi, r11
    rdi = t90;

    // 0x140901962: imul rdi, r11
    rdi = t91;

    // 0x140901966: mov rcx, rdi
    rcx = v3738;

    // 0x140901969: shr rcx, 0x3c
    rcx = t92;

    // 0x14090196d: mov r14, rdi
    r14 = v3738;

    // 0x140901970: shr r14, 0x20
    r14 = t93;

    // 0x140901974: shr r14, cl
    r14 = t94;

    // 0x140901981: xor rcx, r13
    rcx = t95;

    // 0x140901984: xor r14, rdi
    r14 = t96;

    // 0x140901987: imul r14, r11
    r14 = t97;

    // 0x14090198b: xor r14, rax
    r14 = t98;

    // 0x140901998: xor r13, r14
    r13 = t99;

    // 0x14090199b: or r13, rcx
    r13 = t100;

    // 0x1409019a8: mov r11, rdx
    r11 = v3584;

    // 0x1409019ab: xor r11, rdi
    r11 = t101;

    // 0x1409019ae: imul r11, rdi
    r11 = t102;

    // 0x1409019b2: mov rcx, r11
    rcx = v3821;

    // 0x1409019b5: shr rcx, 0x3c
    rcx = t103;

    // 0x1409019b9: mov r14, r11
    r14 = v3821;

    // 0x1409019bc: shr r14, 0x20
    r14 = t104;

    // 0x1409019c0: shr r14, cl
    r14 = t105;

    // 0x1409019c3: xor r14, r11
    r14 = t106;

    // 0x1409019c6: imul r14, rdi
    r14 = t107;

    // 0x1409019ca: xor r14, rax
    r14 = t108;

    // 0x1409019d7: xor rcx, r14
    rcx = t109;

    // 0x1409019da: mov rdx, qword ptr [rbp - 0x10]
    rdx = v2938;

    // 0x1409019e3: or rcx, r13
    rcx = t110;

    // 0x1409019eb: sete cl
    rcx = t111;

    // 0x1409019ee: or r8, qword ptr [rbp - 8]
    r8 = t112;

    // 0x1409019f9: and ecx, edx
    rcx = t113;

    // 0x1409019fb: mov rdx, rcx
    rdx = v3918;

    // 0x140901a0a: mov rdi, rcx
    rdi = v3938;

    // 0x140901a17: or rsi, r8
    rsi = t114;

    // 0x140901a1a: setne cl
    rcx = t115;

    // 0x140901a1d: or rcx, rdi
    rcx = t116;

    // 0x140901a20: or rcx, rbx
    rcx = t117;

    // 0x140901a2a: or rcx, rdx
    rcx = t118;

    // 0x140901a37: imul rdi, rcx
    rdi = t119;

    // 0x140901a45: add rcx, rdi
    rcx = t120;

    // 0x140901a48: mov r11, qword ptr [rbp - 0x88]
    r11 = v2792;

    // 0x140901a4f: imul rcx, qword ptr [r11 + 0xe8]
    rcx = t121;

    // 0x140901a5e: mov rcx, qword ptr [r11]
    rcx = v2710;

    // 0x140901a68: mov rcx, qword ptr [r11 + 0x30]
    rcx = v2050;

    // 0x140901a74: mov rsi, qword ptr [r11 + 0x50]
    rsi = v2054;

    // 0x140901a78: mov rdx, qword ptr [r11 + 0x88]
    rdx = v2058;

    // 0x140901a86: mov rdi, qword ptr [r11 + 0xc0]
    rdi = v2390;

    // 0x140901a94: mov rdi, qword ptr [r11 + 0xf0]
    rdi = v2406;

    // 0x140901aa2: mov rdi, qword ptr [r11 + 0x100]
    rdi = v2055;

    // 0x140901ab7: mov rbx, qword ptr [r11 + 0x120]
    rbx = v2057;

    // 0x140901ad0: mov r8, qword ptr [r11 + 0x150]
    r8 = v2403;

    // 0x140901adb: mov r14, qword ptr [r11 + 0x170]
    r14 = v2049;

    // 0x140901af3: mov r14, qword ptr [rbp - 0x28]
    r14 = v2902;

    // 0x140901b08: mov rbx, r12
    rbx = v2862;

    // 0x140901b1b: imul r14, r9
    r14 = v4224;

    // 0x140901b1f: mov r13, qword ptr [rbp - 0x58]
    r13 = v2796;

    // 0x140901b44: mov r11, r12
    r11 = v2862;

    // 0x140901b57: imul rbx, r9
    rbx = v4288;

    // 0x140901b7c: mov r11, r12
    r11 = v2862;

    // 0x140901b8f: imul rbx, r9
    rbx = v4350;

    // 0x140901bb4: mov rdi, r12
    rdi = v2862;

    // 0x140901bc7: imul r11, r9
    r11 = v4412;

    // 0x140901bec: mov rdi, r12
    rdi = v2862;

    // 0x140901bff: imul r11, r9
    r11 = v4474;

    // 0x140901c13: mov r14, qword ptr [rbp - 0xa8]
    r14 = v3256;

    // 0x140901c2b: mov rdi, r12
    rdi = v2862;

    // 0x140901c3e: imul r11, r9
    r11 = v4538;

    // 0x140901c63: mov rdi, r12
    rdi = v2862;

    // 0x140901ca0: imul r11, r9
    r11 = v4600;

    // 0x140901cb5: mov rsi, qword ptr [rbp - 0x98]
    rsi = v4095;

    // 0x140901cd6: imul r11, r9
    r11 = v4691;

    // 0x140901d08: imul rdi, r9
    rdi = v4743;

    // 0x140901d64: imul rdi, r9
    rdi = v4831;

    // 0x140901d8e: mov r8, qword ptr [rbp - 0x10]
    r8 = v2938;

    // 0x140901d92: imul r11, r8
    r11 = v4870;

    // 0x140901dc3: imul r11, r9
    r11 = v4936;

    // 0x140901de7: imul r9, r8
    r9 = v4975;

    // 0x140901e19: mov r8, qword ptr [rbp - 0x30]
    r8 = v2794;

    // 0x140901e1d: mov rdi, r8
    rdi = v5036;

    // 0x140901e20: xor rdi, rdx
    rdi = t122;

    // 0x140901e23: imul rdi, rdx
    rdi = t123;

    // 0x140901e27: mov rcx, rdi
    rcx = v5047;

    // 0x140901e2a: shr rcx, 0x3c
    rcx = t124;

    // 0x140901e2e: mov rsi, rdi
    rsi = v5047;

    // 0x140901e31: shr rsi, 0x20
    rsi = t125;

    // 0x140901e35: shr rsi, cl
    rsi = t126;

    // 0x140901e38: xor rsi, rdi
    rsi = t127;

    // 0x140901e3b: imul rsi, rdx
    rsi = t128;

    // 0x140901e3f: xor rsi, qword ptr [rbp - 0x40]
    rsi = t129;

    // 0x140901e51: add r9, rsi
    r9 = t130;

    // 0x140901e5e: sete cl
    rcx = t131;

    // 0x140901e61: mov rsi, qword ptr [rbp - 0x18]
    rsi = v3243;

    // 0x140901e65: and esi, ecx
    rsi = t132;

    // 0x140901e71: mov r11, r14
    r11 = v4504;

    // 0x140901e74: xor r11, rdx
    r11 = t133;

    // 0x140901e77: imul r11, rdx
    r11 = t134;

    // 0x140901e7b: mov rcx, r11
    rcx = v5153;

    // 0x140901e7e: shr rcx, 0x3c
    rcx = t135;

    // 0x140901e82: mov rdi, r11
    rdi = v5153;

    // 0x140901e85: shr rdi, 0x20
    rdi = t136;

    // 0x140901e89: shr rdi, cl
    rdi = t137;

    // 0x140901e8c: xor rdi, r11
    rdi = t138;

    // 0x140901e8f: imul rdi, rdx
    rdi = t139;

    // 0x140901e93: xor rdi, r10
    rdi = t140;

    // 0x140901e96: mov rcx, rdi
    rcx = v5193;

    // 0x140901e9d: imul r9, rsi
    r9 = t141;

    // 0x140901ea1: mov r12, rsi
    r12 = v5135;

    // 0x140901eb2: sub rdx, r9
    rdx = t142;

    // 0x140901eb5: mov r13, qword ptr [rbp - 0x68]
    r13 = v3456;

    // 0x140901eb9: imul rdx, r13
    rdx = v5232;

    // 0x140901ebd: add rdx, r9
    rdx = t143;

    // 0x140901ec0: sub rcx, rdx
    rcx = t144;

    // 0x140901ecd: add r10, rcx
    r10 = t145;

    // 0x140901ed0: mov rsi, qword ptr [rbp - 0x60]
    rsi = v3627;

    // 0x140901ed4: imul r10, rsi
    r10 = t146;

    // 0x140901ee2: mov r9, qword ptr [rbp - 0x38]
    r9 = v3584;

    // 0x140901ee6: xor r9, rdi
    r9 = t147;

    // 0x140901ee9: imul r9, rdi
    r9 = t148;

    // 0x140901eed: mov rcx, r9
    rcx = v5289;

    // 0x140901ef0: shr rcx, 0x3c
    rcx = t149;

    // 0x140901ef4: mov rbx, r9
    rbx = v5289;

    // 0x140901ef7: shr rbx, 0x20
    rbx = t150;

    // 0x140901efb: shr rbx, cl
    rbx = t151;

    // 0x140901f08: sub r11, rdx
    r11 = t152;

    // 0x140901f0b: sub r11, r10
    r11 = t153;

    // 0x140901f0e: xor rbx, r9
    rbx = t154;

    // 0x140901f11: imul rbx, rdi
    rbx = t155;

    // 0x140901f15: xor rbx, rax
    rbx = t156;

    // 0x140901f1c: mov r14, qword ptr [rbp - 0x80]
    r14 = v3938;

    // 0x140901f20: imul r11, r14
    r11 = v5328;

    // 0x140901f24: mov rax, rbx
    rax = v5347;

    // 0x140901f27: sub rax, rdx
    rax = t157;

    // 0x140901f2a: sub rax, r10
    rax = t158;

    // 0x140901f2d: sub rax, r11
    rax = t159;

    // 0x140901f3a: add rcx, rax
    rcx = t160;

    // 0x140901f3d: add rdx, qword ptr [rbp - 0xa0]
    rdx = t161;

    // 0x140901f44: add rdx, r10
    rdx = t162;

    // 0x140901f47: add rdx, r11
    rdx = t163;

    // 0x140901f54: add rbx, rdx
    rbx = t164;

    // 0x140901f57: mov r9, qword ptr [rbp - 0x48]
    r9 = v3918;

    // 0x140901f5b: imul rcx, r9
    rcx = t165;

    // 0x140901f5f: add rbx, rcx
    rbx = t166;

    // 0x140901f73: sub r8, rax
    r8 = t167;

    // 0x140901f80: add rdx, r8
    rdx = t168;

    // 0x140901f83: mov rcx, rdx
    rcx = v5485;

    // 0x140901f86: imul rcx, r12
    rcx = t169;

    // 0x140901f97: add rax, rcx
    rax = t170;

    // 0x140901f9a: sub r10, rax
    r10 = t171;

    // 0x140901fa7: add rdi, r10
    rdi = t172;

    // 0x140901faa: imul rdi, r13
    rdi = v5526;

    // 0x140901fae: add rcx, rdi
    rcx = t173;

    // 0x140901fb1: sub rdx, rcx
    rdx = t174;

    // 0x140901fb4: imul rdx, rsi
    rdx = t175;

    // 0x140901fb8: mov r12, rsi
    r12 = v5272;

    // 0x140901fc8: mov rsi, qword ptr [rbp - 0x50]
    rsi = v4136;

    // 0x140901fcc: add rcx, rsi
    rcx = t176;

    // 0x140901fcf: mov r10, rcx
    r10 = v5571;

    // 0x140901fd2: sub r10, rax
    r10 = t177;

    // 0x140901fd5: sub r10, rdi
    r10 = t178;

    // 0x140901fd8: sub r10, rdx
    r10 = t179;

    // 0x140901fe5: add r11, r10
    r11 = t180;

    // 0x140901fe8: imul r11, r14
    r11 = v5607;

    // 0x140901fec: mov r8, r14
    r8 = v5365;

    // 0x140901ff9: imul r10, rsi
    r10 = t181;

    // 0x140901ffd: sub r10, rax
    r10 = t182;

    // 0x140902000: sub r10, rdi
    r10 = t183;

    // 0x140902003: sub r10, rdx
    r10 = t184;

    // 0x140902006: sub r10, r11
    r10 = t185;

    // 0x140902013: add r14, r10
    r14 = t186;

    // 0x140902016: add rdi, rax
    rdi = t187;

    // 0x140902019: add rdi, rdx
    rdi = t188;

    // 0x14090201c: add rdi, r11
    rdi = t189;

    // 0x140902029: add rax, rdi
    rax = t190;

    // 0x14090202c: mov rsi, r9
    rsi = v5441;

    // 0x14090202f: imul r14, r9
    r14 = t191;

    // 0x140902033: add rax, r14
    rax = t192;

    // 0x140902036: mov r9, qword ptr [rbp - 0x88]
    r9 = v2792;

    // 0x140902051: mov rdi, qword ptr [rbp - 0x20]
    rdi = v4065;

    // 0x140902055: sub rax, rdi
    rax = t193;

    // 0x140902062: add rdx, rax
    rdx = t194;

    // 0x140902065: mov rax, rsi
    rax = v5703;

    // 0x140902068: mov r13, rsi
    r13 = v5703;

    // 0x14090206b: or rax, r8
    rax = t195;

    // 0x140902072: imul rdx, rax
    rdx = t196;

    // 0x140902076: add rdx, rdi
    rdx = t197;

    // 0x140902087: add r10, qword ptr [rbp - 0xb8]
    r10 = t198;

    // 0x14090209b: mov rsi, qword ptr [rbp - 0x78]
    rsi = v2841;

    // 0x14090209f: mov r14, rsi
    r14 = v5834;

    // 0x1409020a5: add r10, r14
    r10 = t199;

    // 0x1409020a8: mov rdi, r12
    rdi = v5558;

    // 0x1409020ab: mov r12, qword ptr [rbp - 0x18]
    r12 = v5135;

    // 0x1409020af: or rdi, r12
    rdi = t200;

    // 0x1409020b2: mov rax, qword ptr [rbp - 8]
    rax = v3953;

    // 0x1409020b6: or rax, r13
    rax = t201;

    // 0x1409020b9: or rax, rdi
    rax = t202;

    // 0x1409020c0: mov rbx, qword ptr [rbp - 0x68]
    rbx = v3456;

    // 0x1409020c4: or rdi, rbx
    rdi = t203;

    // 0x1409020cb: imul r10, rdi
    r10 = t204;

    // 0x1409020cf: add rcx, r14
    rcx = t205;

    // 0x1409020d2: sub rcx, r10
    rcx = t206;

    // 0x1409020df: add rax, rcx
    rax = t207;

    // 0x1409020ec: imul rcx, qword ptr [rbp - 0x50]
    rcx = t208;

    // 0x1409020f1: add rcx, r14
    rcx = t209;

    // 0x1409020f4: imul rax, r8
    rax = v5934;

    // 0x1409020f8: sub rcx, r10
    rcx = t210;

    // 0x1409020fb: sub rcx, rax
    rcx = t211;

    // 0x140902108: add rdx, rcx
    rdx = t212;

    // 0x14090210b: mov rdi, qword ptr [rbp - 0x58]
    rdi = v2796;

    // 0x140902112: add r11, r10
    r11 = t213;

    // 0x140902115: add r11, rax
    r11 = t214;

    // 0x140902122: add rax, r11
    rax = t215;

    // 0x140902125: imul rdx, r13
    rdx = t216;

    // 0x140902129: add rax, rdx
    rax = t217;

    // 0x140902133: mov rax, qword ptr [rbp - 0xc0]
    rax = v4037;

    // 0x14090214e: mov rax, rsi
    rax = v5834;

    // 0x14090215e: mov r8, qword ptr [rbp - 0x70]
    r8 = v4162;

    // 0x140902162: add rcx, r8
    rcx = t218;

    // 0x140902165: add rsi, rcx
    rsi = t219;

    // 0x140902177: imul r8d, ecx
    r8 = t220;

    // 0x14090217b: mov r14, r8
    r14 = v6115;

    // 0x140902197: mov r11, rsi
    r11 = v6089;

    // 0x14090219a: imul r11, r12
    r11 = t221;

    // 0x14090219e: sub rax, r11
    rax = t222;

    // 0x1409021a5: sub rsi, r11
    rsi = t223;

    // 0x1409021a8: add r11, rdx
    r11 = t224;

    // 0x1409021b1: mov rdi, qword ptr [rbp - 0x90]
    rdi = v4108;

    // 0x1409021e6: mov rax, rdi
    rax = v6206;

    // 0x1409021ec: imul rdx, r12
    rdx = t225;

    // 0x1409021f0: add rdx, r10
    rdx = t226;

    // 0x1409021f6: add r14d, ecx
    r14 = t220;

    // 0x1409021fd: sub rcx, rdx
    rcx = t227;

    // 0x140902200: mov r14, rbx
    r14 = v5892;

    // 0x140902203: imul rcx, rbx
    rcx = v6319;

    // 0x140902207: sub rax, rdx
    rax = t227;

    // 0x14090220a: add rdx, rcx
    rdx = t228;

    // 0x14090220d: sub rax, rcx
    rax = t229;

    // 0x140902210: mov r12, qword ptr [rbp - 0x30]
    r12 = v5774;

    // 0x140902214: or r12, qword ptr [rbp - 0x60]
    r12 = t230;

    // 0x140902218: imul rax, r12
    rax = t231;

    // 0x14090221c: add rax, rdx
    rax = t232;

    // 0x140902230: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v4123;

    // 0x14090223b: mov r8, qword ptr [rbp - 0x48]
    r8 = v3918;

    // 0x140902243: add rax, rcx
    rax = v6391;

    // 0x14090225a: mov rdi, qword ptr [rbp - 0x58]
    rdi = v2796;

    // 0x14090225e: mov rcx, qword ptr [rbp - 0x50]
    rcx = v4136;

    // 0x140902262: sub rcx, rdi
    rcx = t233;

    // 0x140902265: sub rcx, rax
    rcx = t234;

    // 0x140902268: mov rdx, rcx
    rdx = v6443;

    // 0x140902275: add rcx, rdx
    rcx = t235;

    // 0x140902278: mov rdx, qword ptr [rbp - 8]
    rdx = v5874;

    // 0x14090227c: imul rdx, rcx
    rdx = t236;

    // 0x140902290: add rcx, rdx
    rcx = t237;

    // 0x1409022a8: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v4149;

    // 0x1409022b3: mov rax, qword ptr [rbp - 0xd8]
    rax = v3994;

    // 0x1409022cc: add rbx, rcx
    rbx = v6512;

    // 0x1409022e1: add rax, rcx
    rax = v6538;

    // 0x1409022e8: add rax, rbx
    rax = v6528;

    // 0x1409022f2: mov rax, qword ptr [rbp - 0x78]
    rax = v6162;

    // 0x1409022f6: sub rax, r13
    rax = t238;

    // 0x1409022f9: mov rcx, qword ptr [rbp - 0x70]
    rcx = v6300;

    // 0x140902307: add rcx, rdx
    rcx = t239;

    // 0x14090230a: add rcx, rax
    rcx = t240;

    // 0x14090230d: imul rcx, r14
    rcx = v6599;

    // 0x140902311: sub rsi, rcx
    rsi = t241;

    // 0x140902314: imul rsi, r12
    rsi = t242;

    // 0x140902318: add r11, rcx
    r11 = t243;

    // 0x14090231b: add r11, rsi
    r11 = t244;

    // 0x140902325: mov r12, r9
    r12 = v5717;

    // 0x140902367: mov r11, qword ptr [rbp - 0xe0]
    r11 = v4175;

    // 0x14090236e: mov r10, r11
    r10 = v6721;

    // 0x140902371: sub r10, r15
    r10 = t245;

    // 0x140902374: imul r10, qword ptr [rbp - 0x20]
    r10 = t246;

    // 0x140902379: add r10, r15
    r10 = t247;

    // 0x140902386: mov rsi, qword ptr [rbp - 0x90]
    rsi = v4108;

    // 0x14090239e: mov rax, rsi
    rax = v6756;

    // 0x1409023a4: mov r8, rax
    r8 = v6767;

    // 0x1409023a7: mov rdi, rdx
    rdi = v6768;

    // 0x1409023bd: mov rax, rcx
    rax = v6749;

    // 0x1409023cd: add rax, r8
    rax = v6772;

    // 0x1409023dc: add rcx, rax
    rcx = v6825;

    // 0x1409023ec: add rdx, rdx
    rdx = v6837;

    // 0x1409023ef: mov rdi, rcx
    rdi = v6827;

    // 0x1409023f2: sub rcx, rdx
    rcx = v6827;

    // 0x1409023f8: mov rdx, rax
    rdx = v6809;

    // 0x14090240b: mov r8, rax
    r8 = v6809;

    // 0x140902435: and rax, r11
    rax = t248;

    // 0x140902442: or rax, rcx
    rax = t249;

    // 0x140902445: sub rcx, r10
    rcx = t250;

    // 0x140902448: add rcx, rdx
    rcx = t251;

    // 0x140902455: imul rdx, rax
    rdx = t252;

    // 0x140902459: mov r8, qword ptr [rbp - 0x80]
    r8 = v3938;

    // 0x14090245d: imul rcx, r8
    rcx = v6995;

    // 0x140902461: sub rdx, r10
    rdx = t253;

    // 0x140902464: sub rdx, rcx
    rdx = t254;

    // 0x140902467: add rcx, r10
    rcx = t255;

    // 0x14090246a: mov r9, qword ptr [rbp - 0x48]
    r9 = v3918;

    // 0x14090246e: imul rdx, r9
    rdx = t256;

    // 0x140902472: add rcx, rdx
    rcx = t257;

    // 0x14090247d: mov rdx, qword ptr [rbp - 0x10]
    rdx = v5087;

    // 0x140902481: mov rcx, qword ptr [rbp - 0x40]
    rcx = v5193;

    // 0x140902485: sub rcx, rdx
    rcx = t258;

    // 0x140902492: add rax, rcx
    rax = t259;

    // 0x140902495: mov rdi, qword ptr [rbp - 0x60]
    rdi = v3627;

    // 0x140902499: imul rax, rdi
    rax = t260;

    // 0x14090249d: mov rcx, qword ptr [rbp - 0x28]
    rcx = v5347;

    // 0x1409024a1: sub rcx, rdx
    rcx = t261;

    // 0x1409024a4: sub rcx, rax
    rcx = t262;

    // 0x1409024a7: mov rsi, rcx
    rsi = v7102;

    // 0x1409024b4: add rcx, rsi
    rcx = t263;

    // 0x1409024b7: add rdx, qword ptr [rbp - 0xa0]
    rdx = t264;

    // 0x1409024be: add rdx, rax
    rdx = t265;

    // 0x1409024cb: add rax, rdx
    rax = t266;

    // 0x1409024ce: imul rcx, r9
    rcx = t267;

    // 0x1409024d2: add rax, rcx
    rax = t268;

    // 0x1409024e7: mov rcx, qword ptr [rbp - 0x18]
    rcx = v5135;

    // 0x1409024eb: imul rax, rcx
    rax = t269;

    // 0x1409024f9: imul rdx, rcx
    rdx = t270;

    // 0x140902507: add rcx, rdx
    rcx = t271;

    // 0x14090250a: imul rcx, r14
    rcx = v7187;

    // 0x14090250e: sub rdx, rcx
    rdx = t272;

    // 0x14090251b: add rsi, rdx
    rsi = t273;

    // 0x14090251e: imul rsi, rdi
    rsi = t274;

    // 0x140902522: sub rdx, rsi
    rdx = t275;

    // 0x14090252f: add rdi, rdx
    rdi = t276;

    // 0x140902532: imul rdi, r8
    rdi = v7231;

    // 0x140902536: sub rdx, rdi
    rdx = t277;

    // 0x140902543: add r8, rdx
    r8 = t278;

    // 0x140902546: imul r8, r9
    r8 = t279;

    // 0x14090254a: add rax, qword ptr [rbp - 0x98]
    rax = t280;

    // 0x140902551: add rax, rcx
    rax = t281;

    // 0x140902554: add rax, rsi
    rax = t282;

    // 0x140902557: add rax, rdi
    rax = t283;

    // 0x14090255a: add rax, r8
    rax = t284;

    // 0x140902567: add rcx, rax
    rcx = t285;

    // 0x14090256a: add rcx, qword ptr [rbp - 0x38]
    rcx = t286;

    // 0x140902575: pop rbp
    rbp = v2057;

    // 0x140461109: mov rsp, r12
    rsp = v6650;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v5709;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v5796;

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
    rsi = v6026;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v6045;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v6370;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = v6403;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v6487;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = v6558;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v6631;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7045;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14000fb85: mov rsi, rcx
    rsi = v7349;

    // 0x14000fb9c: mov r10, r8
    r10 = v7355;

    // 0x14000fb9f: imul r10, r9
    r10 = t287;

    // 0x14000fba3: mov rbx, r10
    rbx = v7491;

    // 0x14000fba6: shr rbx, 0x20
    rbx = t288;

    // 0x14000fbaa: mov rcx, r10
    rcx = v7491;

    // 0x14000fbad: shr rcx, 0x3c
    rcx = t289;

    // 0x14000fbb1: shr rbx, cl
    rbx = t290;

    // 0x14000fbb4: xor rbx, r10
    rbx = t291;

    // 0x14000fbb7: imul rbx, r9
    rbx = t292;

    // 0x14000fbbb: xor rbx, r8
    rbx = t293;

    // 0x14000fbd4: imul rcx, rbx
    rcx = t294;

    // 0x14000fbe2: xor rdi, r8
    rdi = t295;

    // 0x14000fbe5: xor rdi, rcx
    rdi = t296;

    // 0x14000fbe8: imul rbx, rax
    rbx = t297;

    // 0x14000fbf3: sub rax, rbx
    rax = t298;

    // 0x14000fbf6: mov rcx, rdi
    rcx = v7566;

    // 0x1400bd968: mov rsi, rcx
    rsi = v7587;

    // 0x1400bd975: mov rdx, rcx
    rdx = v7587;

    // 0x1400bd978: imul rdx, rax
    rdx = t299;

    // 0x1400bd97c: mov r15, rdx
    r15 = v7711;

    // 0x1400bd97f: shr r15, 0x20
    r15 = t300;

    // 0x1400bd983: mov rcx, rdx
    rcx = v7711;

    // 0x1400bd986: shr rcx, 0x3c
    rcx = t301;

    // 0x1400bd98a: shr r15, cl
    r15 = t302;

    // 0x1400bd997: xor r15, rdx
    r15 = t303;

    // 0x1400bd99a: imul r15, rax
    r15 = t304;

    // 0x1400bd99e: xor r15, rsi
    r15 = t305;

    // 0x1400bd9a1: imul r14, r15
    r14 = t306;

    // 0x1400bd9ac: neg r14
    r14 = t307;

    // 0x1400bd9b3: imul ebx, r15d, 0xcdddc476
    rbx = t308;

    // 0x1400bd9ba: mov ecx, ebx
    rcx = t308;

    // 0x1400bd9bc: xor ecx, eax
    rcx = t309;

    // 0x1400bd9d4: imul rax, r15
    rax = t310;

    // 0x1400bd9df: neg rax
    rax = t311;

    // 0x1400bd9f0: imul rax, r15
    rax = t312;

    // 0x1400bd9fb: neg rax
    rax = t313;

    // 0x1400bda0c: imul rax, r15
    rax = t314;

    // 0x1400bda1a: xor r8, rsi
    r8 = t315;

    // 0x1400bda1d: xor r8, rax
    r8 = t316;

    // 0x1400bda3b: imul rax, r15
    rax = t317;

    // 0x1400bda46: sub r10, rax
    r10 = t318;

    // 0x14014ff78: mov rsi, r8
    rsi = v7851;

    // 0x14014ff7b: mov rax, rcx
    rax = v7867;

    // 0x14014ff88: mov r10, rsi
    r10 = v7958;

    // 0x14014ff8b: imul r10, r8
    r10 = t319;

    // 0x14014ff8f: mov rbx, r10
    rbx = v7966;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t320;

    // 0x14014ff96: mov rcx, r10
    rcx = v7966;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t321;

    // 0x14014ff9d: shr rbx, cl
    rbx = t322;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v7834;

    // 0x14014ffa3: xor rbx, r10
    rbx = t323;

    // 0x14014ffa6: imul rbx, r8
    rbx = t324;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t325;

    // 0x14014ffb1: or rax, r9
    rax = v7860;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t326;

    // 0x14014ffc9: neg rcx
    rcx = t327;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t328;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t329;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t330;

    // 0x14014fff8: imul rdx, rbx
    rdx = t331;

    // 0x140150003: sub r9, rdx
    r9 = t332;

    // 0x140150006: mov rdx, rax
    rdx = v8022;

    // 0x140097d90: push rbx
    rsp = 0x7fff001feea0;

    // 0x140097d91: mov r9, rdx
    r9 = v8085;

    // 0x140097d94: mov rax, rcx
    rax = v8062;

    // 0x140097da1: mov r10, rcx
    r10 = v8062;

    // 0x140097da4: imul r10, rdx
    r10 = t333;

    // 0x140097da8: mov rsi, r10
    rsi = v8143;

    // 0x140097dab: shr rsi, 0x20
    rsi = t334;

    // 0x140097daf: mov rcx, r10
    rcx = v8143;

    // 0x140097db2: shr rcx, 0x3c
    rcx = t335;

    // 0x140097db6: shr rsi, cl
    rsi = t336;

    // 0x140097db9: xor rsi, r10
    rsi = t337;

    // 0x140097dbc: imul rsi, rdx
    rsi = t338;

    // 0x140097dc0: xor rsi, rax
    rsi = t339;

    // 0x140097dcd: imul rax, rsi
    rax = t340;

    // 0x140097ddb: xor rcx, rax
    rcx = t341;

    // 0x140097de8: imul rax, rsi
    rax = t342;

    // 0x140097df6: xor r11, rax
    r11 = t343;

    // 0x140097e03: imul rax, rsi
    rax = t344;

    // 0x140097e11: xor rsi, rax
    rsi = t345;

    // 0x140097e14: mov r10, rcx
    r10 = v8198;

    // 0x140097e1c: mov rax, r10
    rax = v8235;

    // 0x140097e22: div r8
    rax = 0xffffffffffffffff;
    rdx = 0x0;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t346;
    *(uint8_t*)0x7fff001fee4e = t347;
    *(uint8_t*)0x7fff001fee4d = t348;
    *(uint8_t*)0x7fff001fee4c = t349;
    *(uint8_t*)0x7fff001fee4b = t350;
    *(uint8_t*)0x7fff001fee4a = t351;
    *(uint8_t*)0x7fff001fee49 = t352;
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
    *(uint8_t*)0x7fff001fee77 = t353;
    *(uint8_t*)0x7fff001fee76 = t354;
    *(uint8_t*)0x7fff001fee75 = t355;
    *(uint8_t*)0x7fff001fee74 = t356;
    *(uint8_t*)0x7fff001fee73 = t357;
    *(uint8_t*)0x7fff001fee72 = t358;
    *(uint8_t*)0x7fff001fee71 = t359;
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
    *(uint8_t*)0x7fff001fee97 = t360;
    *(uint8_t*)0x7fff001fee96 = t361;
    *(uint8_t*)0x7fff001fee95 = t362;
    *(uint8_t*)0x7fff001fee94 = t363;
    *(uint8_t*)0x7fff001fee93 = t364;
    *(uint8_t*)0x7fff001fee92 = t365;
    *(uint8_t*)0x7fff001fee91 = t366;
    *(uint64_t*)0x7fff001fee90 = v2054;

    // 0x14038d088: movups xmmword ptr [rsp + 0x60], xmm3
    *(uint8_t*)0x7fff001fee9f = 0x0;
    *(uint8_t*)0x7fff001fee9e = 0x0;
    *(uint8_t*)0x7fff001fee9d = 0x0;
    *(uint8_t*)0x7fff001fee9c = 0x0;
    *(uint8_t*)0x7fff001fee9b = 0x0;
    *(uint8_t*)0x7fff001fee9a = 0x0;
    *(uint8_t*)0x7fff001fee99 = 0x0;
    *(uint128_t*)0x7fff001fee98 = 0x0;

    // 0x14038d08d: movups xmmword ptr [rsp + 0x70], xmm8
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
    *(uint128_t*)0x7fff001feeb8 = 0x0;

    // 0x14038d09b: mov qword ptr [rsp + 0x90], rsi
    *(uint8_t*)0x7fff001feecf = t367;
    *(uint8_t*)0x7fff001feece = t368;
    *(uint8_t*)0x7fff001feecd = t369;
    *(uint8_t*)0x7fff001feecc = t370;
    *(uint8_t*)0x7fff001feecb = t371;
    *(uint8_t*)0x7fff001feeca = t372;
    *(uint8_t*)0x7fff001feec9 = t373;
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
    *(uint64_t*)0x7fff001feee8 = v2315;

    // 0x14038d0ca: movups xmmword ptr [rsp + 0xb8], xmm7
    *(uint128_t*)0x7fff001feef0 = 0x0;

    // 0x14038d171: push rax
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t374;
    *(uint8_t*)0x7fff001fee26 = t375;
    *(uint8_t*)0x7fff001fee25 = t376;
    *(uint8_t*)0x7fff001fee24 = t377;
    *(uint8_t*)0x7fff001fee23 = t378;
    *(uint8_t*)0x7fff001fee22 = t379;
    *(uint8_t*)0x7fff001fee21 = t380;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x14038d183: mov qword ptr [rsp + 0xe0], rbx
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
    *(uint8_t*)0x7fff001fef2f = t381;
    *(uint8_t*)0x7fff001fef2e = t382;
    *(uint8_t*)0x7fff001fef2d = t383;
    *(uint8_t*)0x7fff001fef2c = t384;
    *(uint8_t*)0x7fff001fef2b = t385;
    *(uint8_t*)0x7fff001fef2a = t386;
    *(uint8_t*)0x7fff001fef29 = t387;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t388;
    *(uint8_t*)0x7fff001fef3e = t389;
    *(uint8_t*)0x7fff001fef3d = t390;
    *(uint8_t*)0x7fff001fef3c = t391;
    *(uint8_t*)0x7fff001fef3b = t392;
    *(uint8_t*)0x7fff001fef3a = t393;
    *(uint8_t*)0x7fff001fef39 = t394;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t395;
    *(uint8_t*)0x7fff001fef46 = t396;
    *(uint8_t*)0x7fff001fef45 = t397;
    *(uint8_t*)0x7fff001fef44 = t398;
    *(uint8_t*)0x7fff001fef43 = t399;
    *(uint8_t*)0x7fff001fef42 = t400;
    *(uint8_t*)0x7fff001fef41 = t401;
    *(uint64_t*)0x7fff001fef40 = v2055;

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
    *(uint8_t*)0x7fff001fef67 = t402;
    *(uint8_t*)0x7fff001fef66 = t403;
    *(uint8_t*)0x7fff001fef65 = t404;
    *(uint8_t*)0x7fff001fef64 = t405;
    *(uint8_t*)0x7fff001fef63 = t406;
    *(uint8_t*)0x7fff001fef62 = t407;
    *(uint8_t*)0x7fff001fef61 = t408;
    *(uint64_t*)0x7fff001fef60 = v2057;

    // 0x14038d129: movups xmmword ptr [rsp + 0x138], xmm4
    *(uint128_t*)0x7fff001fef70 = 0x0;

    // 0x14038d131: movups xmmword ptr [rsp + 0x148], xmm10
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t409;
    *(uint8_t*)0x7fff001fef96 = t410;
    *(uint8_t*)0x7fff001fef95 = t411;
    *(uint8_t*)0x7fff001fef94 = t412;
    *(uint8_t*)0x7fff001fef93 = t413;
    *(uint8_t*)0x7fff001fef92 = t414;
    *(uint8_t*)0x7fff001fef91 = t415;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t416;
    *(uint8_t*)0x7fff001fef9e = t417;
    *(uint8_t*)0x7fff001fef9d = t418;
    *(uint8_t*)0x7fff001fef9c = t419;
    *(uint8_t*)0x7fff001fef9b = t420;
    *(uint8_t*)0x7fff001fef9a = t421;
    *(uint8_t*)0x7fff001fef99 = t422;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t423;
    *(uint8_t*)0x7fff001fefb6 = t424;
    *(uint8_t*)0x7fff001fefb5 = t425;
    *(uint8_t*)0x7fff001fefb4 = t426;
    *(uint8_t*)0x7fff001fefb3 = t427;
    *(uint8_t*)0x7fff001fefb2 = t428;
    *(uint8_t*)0x7fff001fefb1 = t429;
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

    // 0x1403d3dac: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x140ef9292: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x140ef92a3: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x140901646: push rbp
    *(uint8_t*)0x7fff001fee37 = t402;
    *(uint8_t*)0x7fff001fee36 = t403;
    *(uint8_t*)0x7fff001fee35 = t404;
    *(uint8_t*)0x7fff001fee34 = t405;
    *(uint8_t*)0x7fff001fee33 = t406;
    *(uint8_t*)0x7fff001fee32 = t407;
    *(uint8_t*)0x7fff001fee31 = t408;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140901661: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x7f;
    *(uint8_t*)0x7fff001feddc = 0xff;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x1f;
    *(uint8_t*)0x7fff001fedd9 = 0xf0;
    *(uint64_t*)0x7fff001fedd8 = v2796;

    // 0x140901687: cmp r15, rax
    *(bytes<0>*)<sym> = 0x3c05ee67ad873166;

    // 0x140901694: mov qword ptr [rbp - 0x78], rax
    *(uint64_t*)0x7fff001fedb8 = v2841;

    // 0x1409016bf: mov qword ptr [rbp - 0x28], rdi
    *(uint64_t*)0x7fff001fee08 = v2902;

    // 0x1409016cf: cmp r15, rax
    *(bytes<0>*)<sym> = 0x6cd36cf4c616f6c;

    // 0x1409016d5: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v2938;

    // 0x140901741: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = t430;
    *(uint8_t*)0x7fff001fee2e = t431;
    *(uint8_t*)0x7fff001fee2d = t432;
    *(uint8_t*)0x7fff001fee2c = t433;
    *(uint8_t*)0x7fff001fee2b = t434;
    *(uint8_t*)0x7fff001fee2a = t435;
    *(uint8_t*)0x7fff001fee29 = t436;
    *(uint64_t*)0x7fff001fee28 = v3062;

    // 0x14090174f: mov qword ptr [rbp - 0x30], rsi
    *(uint8_t*)0x7fff001fee07 = t437;
    *(uint8_t*)0x7fff001fee06 = t438;
    *(uint8_t*)0x7fff001fee05 = t439;
    *(uint8_t*)0x7fff001fee04 = t440;
    *(uint8_t*)0x7fff001fee03 = t441;
    *(uint8_t*)0x7fff001fee02 = t442;
    *(uint8_t*)0x7fff001fee01 = t443;
    *(uint64_t*)0x7fff001fee00 = v2794;

    // 0x140901775: mov qword ptr [rbp - 0x40], r14
    *(uint8_t*)0x7fff001fedf7 = t444;
    *(uint8_t*)0x7fff001fedf6 = t445;
    *(uint8_t*)0x7fff001fedf5 = t446;
    *(uint8_t*)0x7fff001fedf4 = t447;
    *(uint8_t*)0x7fff001fedf3 = t448;
    *(uint8_t*)0x7fff001fedf2 = t449;
    *(uint8_t*)0x7fff001fedf1 = t450;
    *(uint64_t*)0x7fff001fedf0 = v3038;

    // 0x1409017ca: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v3243;

    // 0x14090184a: mov qword ptr [rbp - 0xa8], rdx
    *(uint8_t*)0x7fff001fed8f = t451;
    *(uint8_t*)0x7fff001fed8e = t452;
    *(uint8_t*)0x7fff001fed8d = t453;
    *(uint8_t*)0x7fff001fed8c = t454;
    *(uint8_t*)0x7fff001fed8b = t455;
    *(uint8_t*)0x7fff001fed8a = t456;
    *(uint8_t*)0x7fff001fed89 = t457;
    *(uint64_t*)0x7fff001fed88 = v3256;

    // 0x140901886: mov qword ptr [rbp - 0x68], rdi
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v3456;

    // 0x1409018cf: cmp r14, rcx
    *(bytes<0>*)<sym> = t458;

    // 0x1409018d6: mov qword ptr [rbp - 0x88], rbx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x7f;
    *(uint8_t*)0x7fff001fedac = 0xff;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x1f;
    *(uint8_t*)0x7fff001feda9 = 0xee;
    *(uint64_t*)0x7fff001feda8 = v2792;

    // 0x14090190c: movzx eax, al
    *(bytes<0>*)<sym> = t459;
    *(bytes<0>*)<sym> = t460;

    // 0x14090190f: and edi, eax
    *(bytes<0>*)<sym> = t461;

    // 0x140901914: mov qword ptr [rbp - 0x60], rdi
    *(uint8_t*)0x7fff001fedd7 = t462;
    *(uint8_t*)0x7fff001fedd6 = t463;
    *(uint8_t*)0x7fff001fedd5 = t464;
    *(uint8_t*)0x7fff001fedd4 = t465;
    *(uint8_t*)0x7fff001fedd3 = t466;
    *(uint8_t*)0x7fff001fedd2 = t467;
    *(uint8_t*)0x7fff001fedd1 = t468;
    *(uint64_t*)0x7fff001fedd0 = v3627;

    // 0x14090195b: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = t469;
    *(uint8_t*)0x7fff001fedfe = t470;
    *(uint8_t*)0x7fff001fedfd = t471;
    *(uint8_t*)0x7fff001fedfc = t472;
    *(uint8_t*)0x7fff001fedfb = t473;
    *(uint8_t*)0x7fff001fedfa = t474;
    *(uint8_t*)0x7fff001fedf9 = t475;
    *(uint64_t*)0x7fff001fedf8 = v3584;

    // 0x1409019f2: mov qword ptr [rbp - 0xb0], r8
    *(uint8_t*)0x7fff001fed87 = t476;
    *(uint8_t*)0x7fff001fed86 = t477;
    *(uint8_t*)0x7fff001fed85 = t478;
    *(uint8_t*)0x7fff001fed84 = t479;
    *(uint8_t*)0x7fff001fed83 = t480;
    *(uint8_t*)0x7fff001fed82 = t481;
    *(uint8_t*)0x7fff001fed81 = t482;
    *(uint64_t*)0x7fff001fed80 = v3899;

    // 0x1409019f9: and ecx, edx
    *(bytes<0>*)<sym> = t483;

    // 0x1409019fe: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t484;
    *(uint8_t*)0x7fff001fedee = t485;
    *(uint8_t*)0x7fff001feded = t486;
    *(uint8_t*)0x7fff001fedec = t487;
    *(uint8_t*)0x7fff001fedeb = t488;
    *(uint8_t*)0x7fff001fedea = t489;
    *(uint8_t*)0x7fff001fede9 = t490;
    *(uint64_t*)0x7fff001fede8 = v3918;

    // 0x140901a06: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v3938;

    // 0x140901a11: mov qword ptr [rbp - 8], rdi
    *(uint64_t*)0x7fff001fee28 = v3953;

    // 0x140901a23: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = t491;
    *(uint8_t*)0x7fff001fed5e = t492;
    *(uint8_t*)0x7fff001fed5d = t493;
    *(uint8_t*)0x7fff001fed5c = t494;
    *(uint8_t*)0x7fff001fed5b = t495;
    *(uint8_t*)0x7fff001fed5a = t496;
    *(uint8_t*)0x7fff001fed59 = t497;
    *(uint64_t*)0x7fff001fed58 = v3994;

    // 0x140901a57: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = t498;
    *(uint8_t*)0x7fff001fed76 = t499;
    *(uint8_t*)0x7fff001fed75 = t500;
    *(uint8_t*)0x7fff001fed74 = t501;
    *(uint8_t*)0x7fff001fed73 = t502;
    *(uint8_t*)0x7fff001fed72 = t503;
    *(uint8_t*)0x7fff001fed71 = t504;
    *(uint64_t*)0x7fff001fed70 = v4037;

    // 0x140901a61: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = 0xa3;
    *(uint8_t*)0x7fff001fed96 = 0x14;
    *(uint8_t*)0x7fff001fed95 = 0x16;
    *(uint8_t*)0x7fff001fed94 = 0x1b;
    *(uint8_t*)0x7fff001fed93 = 0x3a;
    *(uint8_t*)0x7fff001fed92 = 0x6e;
    *(uint8_t*)0x7fff001fed91 = 0xc1;
    *(uint64_t*)0x7fff001fed90 = v4052;

    // 0x140901a6c: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t505;
    *(uint8_t*)0x7fff001fee16 = t506;
    *(uint8_t*)0x7fff001fee15 = t507;
    *(uint8_t*)0x7fff001fee14 = t508;
    *(uint8_t*)0x7fff001fee13 = t509;
    *(uint8_t*)0x7fff001fee12 = t510;
    *(uint8_t*)0x7fff001fee11 = t511;
    *(uint64_t*)0x7fff001fee10 = v4065;

    // 0x140901a7f: mov qword ptr [rbp - 0xb8], rdx
    *(uint8_t*)0x7fff001fed7f = t512;
    *(uint8_t*)0x7fff001fed7e = t513;
    *(uint8_t*)0x7fff001fed7d = t514;
    *(uint8_t*)0x7fff001fed7c = t515;
    *(uint8_t*)0x7fff001fed7b = t516;
    *(uint8_t*)0x7fff001fed7a = t517;
    *(uint8_t*)0x7fff001fed79 = t518;
    *(uint64_t*)0x7fff001fed78 = v4082;

    // 0x140901a8d: mov qword ptr [rbp - 0x98], rdi
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x1;
    *(uint8_t*)0x7fff001fed9b = 0x40;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x3d;
    *(uint64_t*)0x7fff001fed98 = v4095;

    // 0x140901a9b: mov qword ptr [rbp - 0x90], rdi
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v4108;

    // 0x140901ab0: mov qword ptr [rbp - 0xc8], r8
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v4123;

    // 0x140901abe: mov qword ptr [rbp - 0x50], rbx
    *(uint8_t*)0x7fff001fede7 = t519;
    *(uint8_t*)0x7fff001fede6 = t520;
    *(uint8_t*)0x7fff001fede5 = t521;
    *(uint8_t*)0x7fff001fede4 = t522;
    *(uint8_t*)0x7fff001fede3 = t523;
    *(uint8_t*)0x7fff001fede2 = t524;
    *(uint8_t*)0x7fff001fede1 = t525;
    *(uint64_t*)0x7fff001fede0 = v4136;

    // 0x140901ac9: mov qword ptr [rbp - 0xd0], r8
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v4149;

    // 0x140901ad7: mov qword ptr [rbp - 0x70], r8
    *(uint8_t*)0x7fff001fedc7 = t526;
    *(uint8_t*)0x7fff001fedc6 = t527;
    *(uint8_t*)0x7fff001fedc5 = t528;
    *(uint8_t*)0x7fff001fedc4 = t529;
    *(uint8_t*)0x7fff001fedc3 = t530;
    *(uint8_t*)0x7fff001fedc2 = t531;
    *(uint8_t*)0x7fff001fedc1 = t532;
    *(uint64_t*)0x7fff001fedc0 = v4162;

    // 0x140901ae2: mov qword ptr [rbp - 0xe0], r14
    *(uint8_t*)0x7fff001fed57 = t533;
    *(uint8_t*)0x7fff001fed56 = t534;
    *(uint8_t*)0x7fff001fed55 = t535;
    *(uint8_t*)0x7fff001fed54 = t536;
    *(uint8_t*)0x7fff001fed53 = t537;
    *(uint8_t*)0x7fff001fed52 = t538;
    *(uint8_t*)0x7fff001fed51 = t539;
    *(uint64_t*)0x7fff001fed50 = v4175;

    // 0x140901af7: mov qword ptr [r11 + r14], rbx
    *(uint8_t*)0x7fff001fed4f = t519;
    *(uint8_t*)0x7fff001fed4e = t520;
    *(uint8_t*)0x7fff001fed4d = t521;
    *(uint8_t*)0x7fff001fed4c = t522;
    *(uint8_t*)0x7fff001fed4b = t523;
    *(uint8_t*)0x7fff001fed4a = t524;
    *(uint8_t*)0x7fff001fed49 = t525;
    *(uint64_t*)0x7fff001fed48 = v4136;

    // 0x140901b33: mov qword ptr [rbx + r11], rdi
    *(uint8_t*)0x7fff001fed4f = t540;
    *(uint8_t*)0x7fff001fed4e = t541;
    *(uint8_t*)0x7fff001fed4d = t542;
    *(uint8_t*)0x7fff001fed4c = t543;
    *(uint8_t*)0x7fff001fed4b = t544;
    *(uint8_t*)0x7fff001fed4a = t545;
    *(uint8_t*)0x7fff001fed49 = t546;
    *(uint64_t*)0x7fff001fed48 = v4121;

    // 0x140901b6b: mov qword ptr [r11 + rdi], rsi
    *(uint8_t*)0x7fff001fed4f = t547;
    *(uint8_t*)0x7fff001fed4e = t548;
    *(uint8_t*)0x7fff001fed4d = t549;
    *(uint8_t*)0x7fff001fed4c = t550;
    *(uint8_t*)0x7fff001fed4b = t551;
    *(uint8_t*)0x7fff001fed4a = t552;
    *(uint8_t*)0x7fff001fed49 = t553;
    *(uint64_t*)0x7fff001fed48 = v4080;

    // 0x140901ba3: mov qword ptr [r11 + rdi], rcx
    *(uint64_t*)0x7fff001fed48 = v4078;

    // 0x140901bdb: mov qword ptr [rdi + rcx], rdx
    *(uint8_t*)0x7fff001fed4f = t512;
    *(uint8_t*)0x7fff001fed4e = t513;
    *(uint8_t*)0x7fff001fed4d = t514;
    *(uint8_t*)0x7fff001fed4c = t515;
    *(uint8_t*)0x7fff001fed4b = t516;
    *(uint8_t*)0x7fff001fed4a = t517;
    *(uint8_t*)0x7fff001fed49 = t518;
    *(uint64_t*)0x7fff001fed48 = v4082;

    // 0x140901c1a: mov qword ptr [rdi + rcx], r14
    *(uint8_t*)0x7fff001fed4f = t554;
    *(uint8_t*)0x7fff001fed4e = t555;
    *(uint8_t*)0x7fff001fed4d = t556;
    *(uint8_t*)0x7fff001fed4c = t557;
    *(uint8_t*)0x7fff001fed4b = t558;
    *(uint8_t*)0x7fff001fed4a = t559;
    *(uint8_t*)0x7fff001fed49 = t560;
    *(uint64_t*)0x7fff001fed48 = v4504;

    // 0x140901c52: mov qword ptr [rdi + rcx], r8
    *(uint8_t*)0x7fff001fed4f = t526;
    *(uint8_t*)0x7fff001fed4e = t527;
    *(uint8_t*)0x7fff001fed4d = t528;
    *(uint8_t*)0x7fff001fed4c = t529;
    *(uint8_t*)0x7fff001fed4b = t530;
    *(uint8_t*)0x7fff001fed4a = t531;
    *(uint8_t*)0x7fff001fed49 = t532;
    *(uint64_t*)0x7fff001fed48 = v4162;

    // 0x140901ca4: mov qword ptr [r11 + rdi], rbx
    *(uint64_t*)0x7fff001fed48 = v4637;

    // 0x140901ce7: mov qword ptr [rcx + r11], rdi
    *(uint64_t*)0x7fff001fed48 = v4618;

    // 0x140901d36: mov qword ptr [rdx + rcx], rdi
    *(uint8_t*)0x7fff001fed4f = 0x79;
    *(uint8_t*)0x7fff001fed4e = 0x9d;
    *(uint8_t*)0x7fff001fed4d = 0xb4;
    *(uint8_t*)0x7fff001fed4c = 0x8e;
    *(uint8_t*)0x7fff001fed4b = 0x4c;
    *(uint8_t*)0x7fff001fed4a = 0xb2;
    *(uint8_t*)0x7fff001fed49 = 0xee;
    *(uint64_t*)0x7fff001fed48 = v4782;

    // 0x140901e0b: mov qword ptr [rdx + rcx], rdi
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x0;
    *(uint8_t*)0x7fff001ff009 = 0xfb;
    *(uint64_t*)0x7fff001ff008 = v5013;

    // 0x140901e43: mov qword ptr [rbp - 0x10], rsi
    *(uint8_t*)0x7fff001fee27 = t561;
    *(uint8_t*)0x7fff001fee26 = t562;
    *(uint8_t*)0x7fff001fee25 = t563;
    *(uint8_t*)0x7fff001fee24 = t564;
    *(uint8_t*)0x7fff001fee23 = t565;
    *(uint8_t*)0x7fff001fee22 = t566;
    *(uint8_t*)0x7fff001fee21 = t567;
    *(uint64_t*)0x7fff001fee20 = v5087;

    // 0x140901e56: cmp qword ptr [rbp - 0xb0], 0
    *(bytes<0>*)<sym> = v3899;

    // 0x140901e65: and esi, ecx
    *(bytes<0>*)<sym> = t568;

    // 0x140901e99: mov qword ptr [rbp - 0x40], rdi
    *(uint8_t*)0x7fff001fedf7 = t569;
    *(uint8_t*)0x7fff001fedf6 = t570;
    *(uint8_t*)0x7fff001fedf5 = t571;
    *(uint8_t*)0x7fff001fedf4 = t572;
    *(uint8_t*)0x7fff001fedf3 = t573;
    *(uint8_t*)0x7fff001fedf2 = t574;
    *(uint8_t*)0x7fff001fedf1 = t575;
    *(uint64_t*)0x7fff001fedf0 = v5193;

    // 0x140901ea4: mov qword ptr [rbp - 0x18], rsi
    *(uint8_t*)0x7fff001fee1f = t576;
    *(uint8_t*)0x7fff001fee1e = t577;
    *(uint8_t*)0x7fff001fee1d = t578;
    *(uint8_t*)0x7fff001fee1c = t579;
    *(uint8_t*)0x7fff001fee1b = t580;
    *(uint8_t*)0x7fff001fee1a = t581;
    *(uint8_t*)0x7fff001fee19 = t582;
    *(uint64_t*)0x7fff001fee18 = v5135;

    // 0x140901f18: mov qword ptr [rbp - 0x28], rbx
    *(uint8_t*)0x7fff001fee0f = t583;
    *(uint8_t*)0x7fff001fee0e = t584;
    *(uint8_t*)0x7fff001fee0d = t585;
    *(uint8_t*)0x7fff001fee0c = t586;
    *(uint8_t*)0x7fff001fee0b = t587;
    *(uint8_t*)0x7fff001fee0a = t588;
    *(uint8_t*)0x7fff001fee09 = t589;
    *(uint64_t*)0x7fff001fee08 = v5347;

    // 0x140901f62: mov qword ptr [rbp - 0x38], rbx
    *(uint8_t*)0x7fff001fedff = t590;
    *(uint8_t*)0x7fff001fedfe = t591;
    *(uint8_t*)0x7fff001fedfd = t592;
    *(uint8_t*)0x7fff001fedfc = t593;
    *(uint8_t*)0x7fff001fedfb = t594;
    *(uint8_t*)0x7fff001fedfa = t595;
    *(uint8_t*)0x7fff001fedf9 = t596;
    *(uint64_t*)0x7fff001fedf8 = v5447;

    // 0x14090203d: mov qword ptr [r9], rbx
    *(uint8_t*)0x7fff001fee47 = t590;
    *(uint8_t*)0x7fff001fee46 = t591;
    *(uint8_t*)0x7fff001fee45 = t592;
    *(uint8_t*)0x7fff001fee44 = t593;
    *(uint8_t*)0x7fff001fee43 = t594;
    *(uint8_t*)0x7fff001fee42 = t595;
    *(uint8_t*)0x7fff001fee41 = t596;
    *(uint64_t*)0x7fff001fee40 = v5447;

    // 0x140902040: mov qword ptr [r9 + 8], rax
    *(uint8_t*)0x7fff001fee4f = t597;
    *(uint8_t*)0x7fff001fee4e = t598;
    *(uint8_t*)0x7fff001fee4d = t599;
    *(uint8_t*)0x7fff001fee4c = t600;
    *(uint8_t*)0x7fff001fee4b = t601;
    *(uint8_t*)0x7fff001fee4a = t602;
    *(uint8_t*)0x7fff001fee49 = t603;
    *(uint64_t*)0x7fff001fee48 = v5709;

    // 0x14090206e: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t604;
    *(uint8_t*)0x7fff001fee06 = t605;
    *(uint8_t*)0x7fff001fee05 = t606;
    *(uint8_t*)0x7fff001fee04 = t607;
    *(uint8_t*)0x7fff001fee03 = t608;
    *(uint8_t*)0x7fff001fee02 = t609;
    *(uint8_t*)0x7fff001fee01 = t610;
    *(uint64_t*)0x7fff001fee00 = v5774;

    // 0x140902079: mov qword ptr [r9 + 0x30], rdx
    *(uint8_t*)0x7fff001fee77 = t611;
    *(uint8_t*)0x7fff001fee76 = t612;
    *(uint8_t*)0x7fff001fee75 = t613;
    *(uint8_t*)0x7fff001fee74 = t614;
    *(uint8_t*)0x7fff001fee73 = t615;
    *(uint8_t*)0x7fff001fee72 = t616;
    *(uint8_t*)0x7fff001fee71 = t617;
    *(uint64_t*)0x7fff001fee70 = v5796;

    // 0x1409020bc: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = t618;
    *(uint8_t*)0x7fff001fee2e = t619;
    *(uint8_t*)0x7fff001fee2d = t620;
    *(uint8_t*)0x7fff001fee2c = t621;
    *(uint8_t*)0x7fff001fee2b = t622;
    *(uint8_t*)0x7fff001fee2a = t623;
    *(uint8_t*)0x7fff001fee29 = t624;
    *(uint64_t*)0x7fff001fee28 = v5874;

    // 0x1409020c7: mov qword ptr [rbp - 0x20], rdi
    *(uint8_t*)0x7fff001fee17 = t625;
    *(uint8_t*)0x7fff001fee16 = t626;
    *(uint8_t*)0x7fff001fee15 = t627;
    *(uint8_t*)0x7fff001fee14 = t628;
    *(uint8_t*)0x7fff001fee13 = t629;
    *(uint8_t*)0x7fff001fee12 = t630;
    *(uint8_t*)0x7fff001fee11 = t631;
    *(uint64_t*)0x7fff001fee10 = v5894;

    // 0x14090212c: mov qword ptr [r9 + 0x88], rax
    *(uint8_t*)0x7fff001feecf = t632;
    *(uint8_t*)0x7fff001feece = t633;
    *(uint8_t*)0x7fff001feecd = t634;
    *(uint8_t*)0x7fff001feecc = t635;
    *(uint8_t*)0x7fff001feecb = t636;
    *(uint8_t*)0x7fff001feeca = t637;
    *(uint8_t*)0x7fff001feec9 = t638;
    *(uint64_t*)0x7fff001feec8 = v6026;

    // 0x14090213a: mov qword ptr [r9 + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t639;
    *(uint8_t*)0x7fff001fef2e = t640;
    *(uint8_t*)0x7fff001fef2d = t641;
    *(uint8_t*)0x7fff001fef2c = t642;
    *(uint8_t*)0x7fff001fef2b = t643;
    *(uint8_t*)0x7fff001fef2a = t644;
    *(uint8_t*)0x7fff001fef29 = t645;
    *(uint64_t*)0x7fff001fef28 = v6045;

    // 0x140902177: imul r8d, ecx
    *(bytes<0>*)<sym> = t646;

    // 0x1409021a1: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t647;
    *(uint8_t*)0x7fff001fedbe = t648;
    *(uint8_t*)0x7fff001fedbd = t649;
    *(uint8_t*)0x7fff001fedbc = t650;
    *(uint8_t*)0x7fff001fedbb = t651;
    *(uint8_t*)0x7fff001fedba = t652;
    *(uint8_t*)0x7fff001fedb9 = t653;
    *(uint64_t*)0x7fff001fedb8 = v6162;

    // 0x1409021f9: mov qword ptr [rbp - 0x70], r14
    *(uint8_t*)0x7fff001fedc7 = t654;
    *(uint8_t*)0x7fff001fedc6 = t655;
    *(uint8_t*)0x7fff001fedc5 = t656;
    *(uint8_t*)0x7fff001fedc4 = t657;
    *(uint8_t*)0x7fff001fedc3 = t658;
    *(uint8_t*)0x7fff001fedc2 = t659;
    *(uint8_t*)0x7fff001fedc1 = t660;
    *(uint64_t*)0x7fff001fedc0 = v6300;

    // 0x14090221f: mov qword ptr [r9 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = t661;
    *(uint8_t*)0x7fff001fef36 = t662;
    *(uint8_t*)0x7fff001fef35 = t663;
    *(uint8_t*)0x7fff001fef34 = t664;
    *(uint8_t*)0x7fff001fef33 = t665;
    *(uint8_t*)0x7fff001fef32 = t666;
    *(uint8_t*)0x7fff001fef31 = t667;
    *(uint64_t*)0x7fff001fef30 = v6370;

    // 0x140902246: mov qword ptr [r9 + 0x108], rax
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint64_t*)0x7fff001fef48 = v6403;

    // 0x140902293: mov qword ptr [r9 + 0x120], rcx
    *(uint8_t*)0x7fff001fef67 = t668;
    *(uint8_t*)0x7fff001fef66 = t669;
    *(uint8_t*)0x7fff001fef65 = t670;
    *(uint8_t*)0x7fff001fef64 = t671;
    *(uint8_t*)0x7fff001fef63 = t672;
    *(uint8_t*)0x7fff001fef62 = t673;
    *(uint8_t*)0x7fff001fef61 = t674;
    *(uint64_t*)0x7fff001fef60 = v6487;

    // 0x1409022eb: mov qword ptr [r9 + 0x128], rax
    *(uint64_t*)0x7fff001fef68 = v6558;

    // 0x14090231e: mov qword ptr [r9 + 0x150], r11
    *(uint8_t*)0x7fff001fef97 = t675;
    *(uint8_t*)0x7fff001fef96 = t676;
    *(uint8_t*)0x7fff001fef95 = t677;
    *(uint8_t*)0x7fff001fef94 = t678;
    *(uint8_t*)0x7fff001fef93 = t679;
    *(uint8_t*)0x7fff001fef92 = t680;
    *(uint8_t*)0x7fff001fef91 = t681;
    *(uint64_t*)0x7fff001fef90 = v6631;

    // 0x14090241d: cmp rdi, r8
    *(bytes<0>*)<sym> = v6896;

    // 0x140902426: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140902475: mov qword ptr [r12 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t682;
    *(uint8_t*)0x7fff001fefb6 = t683;
    *(uint8_t*)0x7fff001fefb5 = t684;
    *(uint8_t*)0x7fff001fefb4 = t685;
    *(uint8_t*)0x7fff001fefb3 = t686;
    *(uint8_t*)0x7fff001fefb2 = t687;
    *(uint8_t*)0x7fff001fefb1 = t688;
    *(uint64_t*)0x7fff001fefb0 = v7045;

    // 0x1409024d5: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t689;
    *(uint8_t*)0x7fff001fefde = t690;
    *(uint8_t*)0x7fff001fefdd = t691;
    *(uint8_t*)0x7fff001fefdc = t692;
    *(uint8_t*)0x7fff001fefdb = t693;
    *(uint8_t*)0x7fff001fefda = t694;
    *(uint8_t*)0x7fff001fefd9 = t695;
    *(uint64_t*)0x7fff001fefd8 = v7152;

    // 0x14046110c: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x46;
    *(uint8_t*)0x7fff001fee39 = 0x11;
    *(uint64_t*)0x7fff001fee38 = 0x140461111;

    // 0x140461119: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x46;
    *(uint8_t*)0x7fff001feff9 = 0x11;
    *(uint64_t*)0x7fff001feff8 = 0x14046111d;

    // 0x14000fb7c: push r14
    *(uint8_t*)0x7fff001feff7 = t696;
    *(uint8_t*)0x7fff001feff6 = t697;
    *(uint8_t*)0x7fff001feff5 = t698;
    *(uint8_t*)0x7fff001feff4 = t699;
    *(uint8_t*)0x7fff001feff3 = t700;
    *(uint8_t*)0x7fff001feff2 = t701;
    *(uint8_t*)0x7fff001feff1 = t702;
    *(uint64_t*)0x7fff001feff0 = v7361;

    // 0x14000fb7e: push rsi
    *(uint8_t*)0x7fff001fefef = t703;
    *(uint8_t*)0x7fff001fefee = t704;
    *(uint8_t*)0x7fff001fefed = t705;
    *(uint8_t*)0x7fff001fefec = t706;
    *(uint8_t*)0x7fff001fefeb = t707;
    *(uint8_t*)0x7fff001fefea = t708;
    *(uint8_t*)0x7fff001fefe9 = t709;
    *(uint64_t*)0x7fff001fefe8 = v7369;

    // 0x14000fb7f: push rdi
    *(uint8_t*)0x7fff001fefe7 = t710;
    *(uint8_t*)0x7fff001fefe6 = t711;
    *(uint8_t*)0x7fff001fefe5 = t712;
    *(uint8_t*)0x7fff001fefe4 = t713;
    *(uint8_t*)0x7fff001fefe3 = t714;
    *(uint8_t*)0x7fff001fefe2 = t715;
    *(uint8_t*)0x7fff001fefe1 = t716;
    *(uint64_t*)0x7fff001fefe0 = v7401;

    // 0x14000fb80: push rbx
    *(uint8_t*)0x7fff001fefdf = t717;
    *(uint8_t*)0x7fff001fefde = t718;
    *(uint8_t*)0x7fff001fefdd = t719;
    *(uint8_t*)0x7fff001fefdc = t720;
    *(uint8_t*)0x7fff001fefdb = t721;
    *(uint8_t*)0x7fff001fefda = t722;
    *(uint8_t*)0x7fff001fefd9 = t723;
    *(uint64_t*)0x7fff001fefd8 = v7399;

    // 0x14000fbbe: mov qword ptr [rsi], rdx
    *(uint8_t*)0xffffffffffffffd7 = t724;
    *(uint8_t*)0xffffffffffffffd6 = t725;
    *(uint8_t*)0xffffffffffffffd5 = t726;
    *(uint8_t*)0xffffffffffffffd4 = t727;
    *(uint8_t*)0xffffffffffffffd3 = t728;
    *(uint8_t*)0xffffffffffffffd2 = t729;
    *(uint8_t*)0xffffffffffffffd1 = t730;
    *(uint64_t*)0xffffffffffffffd0 = v7405;

    // 0x14000fbf9: call rax
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0xfb;
    *(uint64_t*)0x7fff001fefa8 = 0x14000fbfb;

    // 0x1400bd958: push r15
    *(uint8_t*)0x7fff001fefa7 = t731;
    *(uint8_t*)0x7fff001fefa6 = t732;
    *(uint8_t*)0x7fff001fefa5 = t733;
    *(uint8_t*)0x7fff001fefa4 = t734;
    *(uint8_t*)0x7fff001fefa3 = t735;
    *(uint8_t*)0x7fff001fefa2 = t736;
    *(uint8_t*)0x7fff001fefa1 = t737;
    *(uint64_t*)0x7fff001fefa0 = v7385;

    // 0x1400bd95a: push r14
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint64_t*)0x7fff001fef98 = v7549;

    // 0x1400bd95c: push r13
    *(uint8_t*)0x7fff001fef97 = t738;
    *(uint8_t*)0x7fff001fef96 = t739;
    *(uint8_t*)0x7fff001fef95 = t740;
    *(uint8_t*)0x7fff001fef94 = t741;
    *(uint8_t*)0x7fff001fef93 = t742;
    *(uint8_t*)0x7fff001fef92 = t743;
    *(uint8_t*)0x7fff001fef91 = t744;
    *(uint64_t*)0x7fff001fef90 = v7383;

    // 0x1400bd95e: push r12
    *(uint8_t*)0x7fff001fef8f = 0x0;
    *(uint8_t*)0x7fff001fef8e = 0x0;
    *(uint8_t*)0x7fff001fef8d = 0x60;
    *(uint8_t*)0x7fff001fef8c = 0x0;
    *(uint8_t*)0x7fff001fef8b = 0x0;
    *(uint8_t*)0x7fff001fef8a = 0x0;
    *(uint8_t*)0x7fff001fef89 = 0x4;
    *(uint64_t*)0x7fff001fef88 = v7359;

    // 0x1400bd960: push rsi
    *(uint8_t*)0x7fff001fef87 = t745;
    *(uint8_t*)0x7fff001fef86 = t746;
    *(uint8_t*)0x7fff001fef85 = t747;
    *(uint8_t*)0x7fff001fef84 = t748;
    *(uint8_t*)0x7fff001fef83 = t749;
    *(uint8_t*)0x7fff001fef82 = t750;
    *(uint8_t*)0x7fff001fef81 = t751;
    *(uint64_t*)0x7fff001fef80 = v7483;

    // 0x1400bd961: push rdi
    *(uint8_t*)0x7fff001fef7f = t752;
    *(uint8_t*)0x7fff001fef7e = t753;
    *(uint8_t*)0x7fff001fef7d = t754;
    *(uint8_t*)0x7fff001fef7c = t755;
    *(uint8_t*)0x7fff001fef7b = t756;
    *(uint8_t*)0x7fff001fef7a = t757;
    *(uint8_t*)0x7fff001fef79 = t758;
    *(uint64_t*)0x7fff001fef78 = v7566;

    // 0x1400bd962: push rbp
    *(uint8_t*)0x7fff001fef77 = t759;
    *(uint8_t*)0x7fff001fef76 = t760;
    *(uint8_t*)0x7fff001fef75 = t761;
    *(uint8_t*)0x7fff001fef74 = t762;
    *(uint8_t*)0x7fff001fef73 = t763;
    *(uint8_t*)0x7fff001fef72 = t764;
    *(uint8_t*)0x7fff001fef71 = t765;
    *(uint64_t*)0x7fff001fef70 = v7391;

    // 0x1400bd963: push rbx
    *(uint8_t*)0x7fff001fef6f = t766;
    *(uint8_t*)0x7fff001fef6e = t767;
    *(uint8_t*)0x7fff001fef6d = t768;
    *(uint8_t*)0x7fff001fef6c = t769;
    *(uint8_t*)0x7fff001fef6b = t770;
    *(uint8_t*)0x7fff001fef6a = t771;
    *(uint8_t*)0x7fff001fef69 = t772;
    *(uint64_t*)0x7fff001fef68 = v7573;

    // 0x1400bd9b3: imul ebx, r15d, 0xcdddc476
    *(bytes<0>*)<sym> = t773;

    // 0x1400bd9bc: xor ecx, eax
    *(bytes<0>*)<sym> = t774;

    // 0x1400bd9be: cmp ecx, 0xe2eaae55
    *(bytes<0>*)<sym> = t775;

    // 0x1400bda49: call r10
    *(uint8_t*)0x7fff001fef0f = 0x0;
    *(uint8_t*)0x7fff001fef0e = 0x0;
    *(uint8_t*)0x7fff001fef0d = 0x0;
    *(uint8_t*)0x7fff001fef0c = 0x1;
    *(uint8_t*)0x7fff001fef0b = 0x40;
    *(uint8_t*)0x7fff001fef0a = 0xb;
    *(uint8_t*)0x7fff001fef09 = 0xda;
    *(uint64_t*)0x7fff001fef08 = 0x1400bda4c;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001fef07 = t776;
    *(uint8_t*)0x7fff001fef06 = t777;
    *(uint8_t*)0x7fff001fef05 = t778;
    *(uint8_t*)0x7fff001fef04 = t779;
    *(uint8_t*)0x7fff001fef03 = t780;
    *(uint8_t*)0x7fff001fef02 = t781;
    *(uint8_t*)0x7fff001fef01 = t782;
    *(uint64_t*)0x7fff001fef00 = v7766;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001feeff = t783;
    *(uint8_t*)0x7fff001feefe = t784;
    *(uint8_t*)0x7fff001feefd = t785;
    *(uint8_t*)0x7fff001feefc = t786;
    *(uint8_t*)0x7fff001feefb = t787;
    *(uint8_t*)0x7fff001feefa = t788;
    *(uint8_t*)0x7fff001feef9 = t789;
    *(uint64_t*)0x7fff001feef8 = v7705;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001feef7 = t752;
    *(uint8_t*)0x7fff001feef6 = t753;
    *(uint8_t*)0x7fff001feef5 = t754;
    *(uint8_t*)0x7fff001feef4 = t755;
    *(uint8_t*)0x7fff001feef3 = t756;
    *(uint8_t*)0x7fff001feef2 = t757;
    *(uint8_t*)0x7fff001feef1 = t758;
    *(uint64_t*)0x7fff001feef0 = v7566;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001feeef = t790;
    *(uint8_t*)0x7fff001feeee = t791;
    *(uint8_t*)0x7fff001feeed = t792;
    *(uint8_t*)0x7fff001feeec = t793;
    *(uint8_t*)0x7fff001feeeb = t794;
    *(uint8_t*)0x7fff001feeea = t795;
    *(uint8_t*)0x7fff001feee9 = t796;
    *(uint64_t*)0x7fff001feee8 = v7777;

    // 0x140150009: call r9
    *(uint8_t*)0x7fff001feebf = 0x0;
    *(uint8_t*)0x7fff001feebe = 0x0;
    *(uint8_t*)0x7fff001feebd = 0x0;
    *(uint8_t*)0x7fff001feebc = 0x1;
    *(uint8_t*)0x7fff001feebb = 0x40;
    *(uint8_t*)0x7fff001feeba = 0x15;
    *(uint8_t*)0x7fff001feeb9 = 0x0;
    *(uint64_t*)0x7fff001feeb8 = 0x14015000c;

    // 0x140097d8e: push rsi
    *(uint8_t*)0x7fff001feeb7 = t797;
    *(uint8_t*)0x7fff001feeb6 = t798;
    *(uint8_t*)0x7fff001feeb5 = t799;
    *(uint8_t*)0x7fff001feeb4 = t800;
    *(uint8_t*)0x7fff001feeb3 = t801;
    *(uint8_t*)0x7fff001feeb2 = t802;
    *(uint8_t*)0x7fff001feeb1 = t803;
    *(uint64_t*)0x7fff001feeb0 = v7958;

    // 0x140097d8f: push rdi
    *(uint8_t*)0x7fff001feeaf = 0x0;
    *(uint8_t*)0x7fff001feeae = 0x0;
    *(uint8_t*)0x7fff001feead = 0x0;
    *(uint8_t*)0x7fff001feeac = 0x0;
    *(uint8_t*)0x7fff001feeab = 0x0;
    *(uint8_t*)0x7fff001feeaa = 0x0;
    *(uint8_t*)0x7fff001feea9 = 0x0;
    *(uint64_t*)0x7fff001feea8 = v7995;

    // 0x140097d90: push rbx
    *(uint8_t*)0x7fff001feea7 = t804;
    *(uint8_t*)0x7fff001feea6 = t805;
    *(uint8_t*)0x7fff001feea5 = t806;
    *(uint8_t*)0x7fff001feea4 = t807;
    *(uint8_t*)0x7fff001feea3 = t808;
    *(uint8_t*)0x7fff001feea2 = t809;
    *(uint8_t*)0x7fff001feea1 = t810;
    *(uint64_t*)0x7fff001feea0 = v8008;

    // 0x140097e17: test r11, rcx
    *(bytes<0>*)<sym> = t811;
```
