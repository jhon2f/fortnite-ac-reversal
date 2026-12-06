# Devirtualized pseudocode — chain driver_1403a7d22

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403a7d22` |
| seed | `0x9d92383aae8c0e4a` |
| insns_emulated | `3056` |
| expected_insns | `970` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x8f704458a60ceac2` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 938 |
| raw mem_writes | 5288 |
| stmts after lifting | 2326 |
| constant-only writes before fold | 1203 |
| constant-only writes after fold  | 1203 |
| byte-stores coalesced | 132 |
| stmts killed by DCE | 587 |
| CSE duplicate RHS avoided | 57 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 4.30 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0xdc3596107e73cb60
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefb8
   rip = 0x8f704458a60ceac4
```

## CSE common sub-expressions

```
    t1 = (v2924 - v2849)
    t2 = (v2885 + v2937)
    t3 = (v2956 - v2901)
    t4 = (v3067 ^ v3065)
    t5 = (v3071 * v3065)
    t6 = (v3082 >> 0x3c)
    t7 = (v3091 >> 0x20)
    t8 = (v3093 >> (zext<64>(extract<7:0>(v3084)) & 0x3f))
    t9 = (v3100 ^ v3078)
   t10 = (v3107 * v3065)
   t11 = (v3120 ^ v3118)
   t12 = (v3122 * v3118)
   t13 = (v3133 >> 0x3c)
   t14 = (v3142 >> 0x20)
   t15 = (v3144 >> (zext<64>(extract<7:0>(v3135)) & 0x3f))
   t16 = (v3151 ^ v3129)
   t17 = (v3158 * v3118)
   t18 = (v3114 ^ v3165)
   t19 = (v3176 ^ v3169)
   t20 = (v3198 ^ v3196)
   t21 = (v3200 * v3196)
   t22 = (v3211 >> 0x3c)
   t23 = (v3220 >> 0x20)
   t24 = (v3222 >> (zext<64>(extract<7:0>(v3213)) & 0x3f))
   t25 = (v3229 ^ v3207)
   t26 = (v3236 * v3196)
   t27 = (v3243 ^ v3165)
   t28 = (v3269 ^ v3267)
   t29 = (v3271 * v3267)
   t30 = (v3282 >> 0x3c)
   t31 = (v3291 >> 0x20)
   t32 = (v3293 >> (zext<64>(extract<7:0>(v3284)) & 0x3f))
   t33 = (v3307 ^ v3247)
   t34 = (v3300 ^ v3278)
   t35 = (v3327 * v3267)
   t36 = (v3334 ^ v3254)
   t37 = (v3347 ^ v3345)
   t38 = (v3349 * v3345)
   t39 = (v3360 >> 0x3c)
   t40 = (v3369 >> 0x20)
   t41 = (v3371 >> (zext<64>(extract<7:0>(v3362)) & 0x3f))
   t42 = (v3385 ^ v3338)
   t43 = (v3378 ^ v3356)
   t44 = (v3405 * v3345)
   t45 = (v3418 ^ v3416)
   t46 = (v3422 * v3416)
   t47 = (v3433 >> 0x3c)
   t48 = (v3442 >> 0x20)
   t49 = (v3444 >> (zext<64>(extract<7:0>(v3435)) & 0x3f))
   t50 = (v3451 ^ v3429)
   t51 = (v3458 * v3416)
   t52 = (v3412 ^ v3465)
   t53 = concat(0x2a46db622dc8d2, ((v3508 == 1) ? 0x1 : 0x0))
   t54 = (v3518 ^ v3516)
   t55 = (v3533 * v3516)
   t56 = (v3544 >> 0x3c)
   t57 = (v3553 >> 0x20)
   t58 = (v3555 >> (zext<64>(extract<7:0>(v3546)) & 0x3f))
   t59 = zext<?>(v3696)
   t60 = (v3562 ^ v3540)
   t61 = (v3769 * v3516)
   t62 = (v3776 ^ v3780)
   t63 = concat(extract<63:8>(v3782), ((v3797 == 1) ? 0x1 : 0x0))
   t64 = (v3520 ^ v3805)
   t65 = (v3807 * v3805)
   t66 = (v3818 >> 0x3c)
   t67 = (v3827 >> 0x20)
   t68 = (v3829 >> (zext<64>(extract<7:0>(v3820)) & 0x3f))
   t69 = (v3836 ^ v3814)
   t70 = (v3843 * v3805)
   t71 = (v3850 ^ v3780)
   t72 = concat(0x4eb764dfbee346, ((v3869 == 1) ? 0x1 : 0x0))
   t73 = concat(0x4eb764dfbee346, (((v3869 == 1) ? 0x1 : 0x0) & ((v3508 == 1) ? 0x1 : 0x0)))
   t74 = concat(0x4eb764dfbee346, ((((v3869 == 1) ? 0x1 : 0x0) & ((v3508 == 1) ? 0x1 : 0x0)) & ((v3797 == 1) ? 0x1 : 0x0)))
   t75 = zext<?>(v3892)
   t76 = zext<?>(v3895)
   t77 = concat(extract<63:8>(v3782), 0x1)
   t78 = (v3921 | v3387)
   t79 = (v3923 | v3178)
   t80 = concat(extract<63:8>(v3930), ((v3935 == 0) ? 0x1 : 0x0))
   t81 = concat(extract<63:8>(v3930), (((v3935 == 0) ? 0x1 : 0x0) | 0x1))
   t82 = concat(extract<63:8>(v3930), ((((v3935 == 0) ? 0x1 : 0x0) | 0x1) & 0xab))
   t83 = zext<?>(v3954)
   t84 = (v3964 * v3957)
   t85 = (v3970 * v3957)
   t86 = (v3976 * v3957)
   t87 = (v3982 * v3957)
   t88 = (v3988 + v3984)
   t89 = ((v4009 + v3978) + zext<?>(v3992))
   t90 = (v4030 + v3972)
   t91 = ((v4051 + v3966) + zext<?>(v4034))
   t92 = (v4105 + v2937)
   t93 = (v4112 - v4074)
   t94 = (v4126 - v4122)
   t95 = (v4142 + v4134)
   t96 = (v4683 - v4685)
   t97 = (v5414 ^ v5410)
   t98 = (v5416 * v5410)
   t99 = (v5427 >> 0x3c)
  t100 = (v5436 >> 0x20)
  t101 = (v5438 >> (zext<64>(extract<7:0>(v5429)) & 0x3f))
  t102 = (v5445 ^ v5423)
  t103 = (v5461 ^ v5459)
  t104 = (v5463 * v5459)
  t105 = (v5474 >> 0x3c)
  t106 = (v5483 >> 0x20)
  t107 = (v5485 >> (zext<64>(extract<7:0>(v5476)) & 0x3f))
  t108 = (v5452 * v5410)
  t109 = (v5492 ^ v5470)
  t110 = (v5503 * v5459)
  t111 = (v5510 ^ v5499)
  t112 = (v5523 ^ v5521)
  t113 = (v5525 * v5521)
  t114 = (v5536 >> 0x3c)
  t115 = (v5545 >> 0x20)
  t116 = (v5547 >> (zext<64>(extract<7:0>(v5538)) & 0x3f))
  t117 = (v5561 ^ v5514)
  t118 = (v5554 ^ v5532)
  t119 = (v5583 * v5521)
  t120 = (v5590 ^ v5499)
  t121 = (v5601 ^ v5594)
  t122 = (v5625 ^ v5623)
  t123 = (v5627 * v5623)
  t124 = (v5638 >> 0x3c)
  t125 = (v5647 >> 0x20)
  t126 = (v5649 >> (zext<64>(extract<7:0>(v5640)) & 0x3f))
  t127 = (v5656 ^ v5634)
  t128 = (v5663 * v5623)
  t129 = (v5670 ^ v5499)
  t130 = (v5681 ^ v5674)
  t131 = (v5743 | v5570)
  t132 = (v5745 | v5690)
  t133 = concat(0x0, ((v5764 == 1) ? 0x1 : 0x0))
  t134 = (v5412 ^ v5770)
  t135 = (v5772 * v5770)
  t136 = (v5783 >> 0x3c)
  t137 = (v5792 >> 0x20)
  t138 = (v5794 >> (zext<64>(extract<7:0>(v5785)) & 0x3f))
  t139 = zext<?>(v5825)
  t140 = (v5801 ^ v5779)
  t141 = (v5833 * v5770)
  t142 = (v5840 ^ v5499)
  t143 = (v5844 - v5851)
  t144 = (v5867 + v5859)
  t145 = (v5869 * v5826)
  t146 = (v5877 + v5851)
  t147 = (v5902 | v3178)
  t148 = (v5922 - v5894)
  t149 = (v5904 | v3387)
  t150 = concat(0x0, ((v5961 == 1) ? 0x1 : 0x0))
  t151 = (v5977 ^ v5973)
  t152 = (v5979 * v5973)
  t153 = (v5990 >> 0x3c)
  t154 = (v5999 >> 0x20)
  t155 = (v6001 >> (zext<64>(extract<7:0>(v5992)) & 0x3f))
  t156 = (v6008 ^ v5986)
  t157 = (v6037 * v5973)
  t158 = (v6044 ^ v3165)
  t159 = (v6055 - v5894)
  t160 = (v5975 ^ v6073)
  t161 = (v6075 * v6073)
  t162 = (v6086 >> 0x3c)
  t163 = (v6095 >> 0x20)
  t164 = (v6097 >> (zext<64>(extract<7:0>(v6088)) & 0x3f))
  t165 = (v6111 + v6065)
  t166 = (v6104 ^ v6082)
  t167 = (v6121 * v6073)
  t168 = (v6128 ^ v3465)
  t169 = (v6132 - v5894)
  t170 = concat(0x0, ((v3797 == 1) ? 0x1 : 0x0))
  t171 = concat(0x0, (((v3797 == 1) ? 0x1 : 0x0) & ((v3508 == 1) ? 0x1 : 0x0)))
  t172 = concat(0x0, ((((v3797 == 1) ? 0x1 : 0x0) & ((v3508 == 1) ? 0x1 : 0x0)) & ((v3869 == 1) ? 0x1 : 0x0)))
  t173 = zext<?>(v6207)
  t174 = (v6228 - v6158)
  t175 = (v6254 + v6246)
  t176 = (v6158 + v3579)
  t177 = (v6280 + v6272)
  t178 = (v6326 - v5967)
  t179 = (v5881 | v5711)
  t180 = (v6328 * v6336)
  t181 = (v5967 + v6343)
  t182 = (v6375 * v6377)
  t183 = (v6379 - v6358)
  t184 = (v6377 - v6358)
  t185 = -(v6416)
  t186 = (v6538 * v6540)
  t187 = (v6540 - v6531)
  t188 = (v6546 + v6554)
  t189 = (v6336 * v6556)
  t190 = (v6531 + v6564)
  t191 = (v6542 - v6568)
  t192 = (v6576 + v6554)
  t193 = (v6598 - v6568)
  t194 = (v6623 + v6615)
  t195 = (v6556 - v6564)
  t196 = (v6688 + v6680)
  t197 = (v6744 & 0xffffffffffffff00)
  t198 = (v6746 | v6753)
  t199 = (v6764 * v6755)
  t200 = (v6766 - v6742)
  t201 = (v6762 * v6742)
  t202 = (v6904 - v6896)
  t203 = (v6906 + v6914)
  t204 = (v6933 * v6916)
  t205 = (v6941 - v6896)
  t206 = (v6943 - v6935)
  t207 = (v6951 + v6914)
  t208 = (v6916 - v6935)
  t209 = (v6935 + v6896)
  t210 = (v7005 + v6997)
  t211 = (v6926 * v7051)
  t212 = (v7063 - v7059)
  t213 = (v7051 - v7059)
  t214 = (v7059 + v4723)
  t215 = (v7121 | v5603)
  t216 = (v7123 | v5563)
  t217 = concat(extract<63:8>(v7021), ((v7156 == 0) ? 0x1 : 0x0))
  t218 = concat(extract<63:8>(v7021), (((v7156 == 0) ? 0x1 : 0x0) & 0xaa))
  t219 = zext<?>(v7306)
  t220 = (v7309 * v7132)
  t221 = -(v7341)
  t222 = (v7343 * v6336)
  t223 = (v7351 + v7341)
  t224 = (v7374 * v7376)
  t225 = (v7378 - v7363)
  t226 = (v7367 - v7363)
  t227 = (v7410 + v7402)
  t228 = (v7376 - v7363)
  t229 = (v6048 - v7489)
  t230 = (v7519 + v7511)
  t231 = (v7616 * v5826)
  t232 = (v7606 - v7624)
  t233 = (v7636 + v7628)
  t234 = (v7658 + v7650)
  t235 = (v7680 + v7672)
  t236 = (v7702 + v7624)
  t237 = (v7742 + v7734)
  t238 = (v7744 + v6307)
  t239 = (v7914 * v7912)
  t240 = (v7920 >> 0x20)
  t241 = (v7929 >> 0x3c)
  t242 = (v7922 >> (zext<64>(extract<7:0>(v7931)) & 0x3f))
  t243 = (v7938 ^ v7916)
  t244 = (v7945 * v7912)
  t245 = (v7952 ^ v7910)
  t246 = (v7963 * v7956)
  t247 = (v7969 ^ v7910)
  t248 = (v7971 ^ v7965)
  t249 = (v7985 * v7956)
  t250 = (v7991 ^ v7987)
  t251 = (v8000 * v7956)
  t252 = (v8006 - v8002)
  t253 = extract<63:56>(v2048)
  t254 = extract<55:48>(v2048)
  t255 = extract<47:40>(v2048)
  t256 = extract<39:32>(v2048)
  t257 = extract<31:24>(v2048)
  t258 = extract<23:16>(v2048)
  t259 = extract<15:8>(v2048)
  t260 = extract<63:56>(v2050)
  t261 = extract<55:48>(v2050)
  t262 = extract<47:40>(v2050)
  t263 = extract<39:32>(v2050)
  t264 = extract<31:24>(v2050)
  t265 = extract<23:16>(v2050)
  t266 = extract<15:8>(v2050)
  t267 = extract<63:56>(v2054)
  t268 = extract<55:48>(v2054)
  t269 = extract<47:40>(v2054)
  t270 = extract<39:32>(v2054)
  t271 = extract<31:24>(v2054)
  t272 = extract<23:16>(v2054)
  t273 = extract<15:8>(v2054)
  t274 = extract<63:56>(v2058)
  t275 = extract<55:48>(v2058)
  t276 = extract<47:40>(v2058)
  t277 = extract<39:32>(v2058)
  t278 = extract<31:24>(v2058)
  t279 = extract<23:16>(v2058)
  t280 = extract<15:8>(v2058)
  t281 = extract<63:56>(v2056)
  t282 = extract<55:48>(v2056)
  t283 = extract<47:40>(v2056)
  t284 = extract<39:32>(v2056)
  t285 = extract<31:24>(v2056)
  t286 = extract<23:16>(v2056)
  t287 = extract<15:8>(v2056)
  t288 = extract<63:56>(v2051)
  t289 = extract<55:48>(v2051)
  t290 = extract<47:40>(v2051)
  t291 = extract<39:32>(v2051)
  t292 = extract<31:24>(v2051)
  t293 = extract<23:16>(v2051)
  t294 = extract<15:8>(v2051)
  t295 = extract<63:56>(v2053)
  t296 = extract<55:48>(v2053)
  t297 = extract<47:40>(v2053)
  t298 = extract<39:32>(v2053)
  t299 = extract<31:24>(v2053)
  t300 = extract<23:16>(v2053)
  t301 = extract<15:8>(v2053)
  t302 = extract<63:56>(v2055)
  t303 = extract<55:48>(v2055)
  t304 = extract<47:40>(v2055)
  t305 = extract<39:32>(v2055)
  t306 = extract<31:24>(v2055)
  t307 = extract<23:16>(v2055)
  t308 = extract<15:8>(v2055)
  t309 = extract<63:56>(v2057)
  t310 = extract<55:48>(v2057)
  t311 = extract<47:40>(v2057)
  t312 = extract<39:32>(v2057)
  t313 = extract<31:24>(v2057)
  t314 = extract<23:16>(v2057)
  t315 = extract<15:8>(v2057)
  t316 = extract<63:56>(v2403)
  t317 = extract<55:48>(v2403)
  t318 = extract<47:40>(v2403)
  t319 = extract<39:32>(v2403)
  t320 = extract<31:24>(v2403)
  t321 = extract<23:16>(v2403)
  t322 = extract<15:8>(v2403)
  t323 = extract<63:56>(v2059)
  t324 = extract<55:48>(v2059)
  t325 = extract<47:40>(v2059)
  t326 = extract<39:32>(v2059)
  t327 = extract<31:24>(v2059)
  t328 = extract<23:16>(v2059)
  t329 = extract<15:8>(v2059)
  t330 = extract<63:56>(v2049)
  t331 = extract<55:48>(v2049)
  t332 = extract<47:40>(v2049)
  t333 = extract<39:32>(v2049)
  t334 = extract<31:24>(v2049)
  t335 = extract<23:16>(v2049)
  t336 = extract<15:8>(v2049)
  t337 = extract<63:56>(v2924)
  t338 = extract<55:48>(v2924)
  t339 = extract<47:40>(v2924)
  t340 = extract<39:32>(v2924)
  t341 = extract<31:24>(v2924)
  t342 = extract<23:16>(v2924)
  t343 = extract<15:8>(v2924)
  t344 = extract<63:56>(v2937)
  t345 = extract<55:48>(v2937)
  t346 = extract<47:40>(v2937)
  t347 = extract<39:32>(v2937)
  t348 = extract<31:24>(v2937)
  t349 = extract<23:16>(v2937)
  t350 = extract<15:8>(v2937)
  t351 = extract<63:56>(v3178)
  t352 = extract<55:48>(v3178)
  t353 = extract<47:40>(v3178)
  t354 = extract<39:32>(v3178)
  t355 = extract<31:24>(v3178)
  t356 = extract<23:16>(v3178)
  t357 = extract<15:8>(v3178)
  t358 = extract<63:56>(v3165)
  t359 = extract<55:48>(v3165)
  t360 = extract<47:40>(v3165)
  t361 = extract<39:32>(v3165)
  t362 = extract<31:24>(v3165)
  t363 = extract<23:16>(v3165)
  t364 = extract<15:8>(v3165)
  t365 = extract<63:56>(v3309)
  t366 = extract<55:48>(v3309)
  t367 = extract<47:40>(v3309)
  t368 = extract<39:32>(v3309)
  t369 = extract<31:24>(v3309)
  t370 = extract<23:16>(v3309)
  t371 = extract<15:8>(v3309)
  t372 = extract<63:56>(v3387)
  t373 = extract<55:48>(v3387)
  t374 = extract<47:40>(v3387)
  t375 = extract<39:32>(v3387)
  t376 = extract<31:24>(v3387)
  t377 = extract<23:16>(v3387)
  t378 = extract<15:8>(v3387)
  t379 = extract<63:56>(v3465)
  t380 = extract<55:48>(v3465)
  t381 = extract<47:40>(v3465)
  t382 = extract<39:32>(v3465)
  t383 = extract<31:24>(v3465)
  t384 = extract<23:16>(v3465)
  t385 = extract<15:8>(v3465)
  t386 = (v3493 - v3500)
  t387 = ((v3508 == 1) ? 0x1 : 0x0)
  t388 = extract<63:56>(v3420)
  t389 = extract<55:48>(v3420)
  t390 = extract<47:40>(v3420)
  t391 = extract<39:32>(v3420)
  t392 = extract<31:24>(v3420)
  t393 = extract<23:16>(v3420)
  t394 = extract<15:8>(v3420)
  t395 = extract<63:56>(v3592)
  t396 = extract<55:48>(v3592)
  t397 = extract<47:40>(v3592)
  t398 = extract<39:32>(v3592)
  t399 = extract<31:24>(v3592)
  t400 = extract<23:16>(v3592)
  t401 = extract<15:8>(v3592)
  t402 = extract<63:56>(v3618)
  t403 = extract<55:48>(v3618)
  t404 = extract<47:40>(v3618)
  t405 = extract<39:32>(v3618)
  t406 = extract<31:24>(v3618)
  t407 = extract<23:16>(v3618)
  t408 = extract<15:8>(v3618)
  t409 = extract<63:56>(v3670)
  t410 = extract<55:48>(v3670)
  t411 = extract<47:40>(v3670)
  t412 = extract<39:32>(v3670)
  t413 = extract<31:24>(v3670)
  t414 = extract<23:16>(v3670)
  t415 = extract<15:8>(v3670)
  t416 = extract<31:0>(v2057)
  t417 = extract<63:56>(v3697)
  t418 = extract<55:48>(v3697)
  t419 = extract<47:40>(v3697)
  t420 = extract<39:32>(v3697)
  t421 = extract<63:56>(v3710)
  t422 = extract<55:48>(v3710)
  t423 = extract<47:40>(v3710)
  t424 = extract<39:32>(v3710)
  t425 = extract<31:24>(v3710)
  t426 = extract<23:16>(v3710)
  t427 = extract<15:8>(v3710)
  t428 = extract<63:56>(v3723)
  t429 = extract<55:48>(v3723)
  t430 = extract<47:40>(v3723)
  t431 = extract<39:32>(v3723)
  t432 = extract<31:24>(v3723)
  t433 = extract<23:16>(v3723)
  t434 = extract<15:8>(v3723)
  t435 = (v3782 - v3789)
  t436 = ((v3797 == 1) ? 0x1 : 0x0)
  t437 = (v3854 - v3861)
  t438 = ((v3869 == 1) ? 0x1 : 0x0)
  t439 = ((((v3869 == 1) ? 0x1 : 0x0) & ((v3508 == 1) ? 0x1 : 0x0)) & ((v3797 == 1) ? 0x1 : 0x0))
  t440 = zext<?>(v3891)
  t441 = (v3892 | 0xb2789bab)
  t442 = ((((v3935 == 0) ? 0x1 : 0x0) | 0x1) & 0xab)
  t443 = zext<?>(v3953)
  t444 = extract<63:56>(v3990)
  t445 = extract<55:48>(v3990)
  t446 = extract<47:40>(v3990)
  t447 = extract<39:32>(v3990)
  t448 = extract<31:24>(v3990)
  t449 = extract<23:16>(v3990)
  t450 = extract<15:8>(v3990)
  t451 = extract<63:56>(v4011)
  t452 = extract<55:48>(v4011)
  t453 = extract<47:40>(v4011)
  t454 = extract<39:32>(v4011)
  t455 = extract<31:24>(v4011)
  t456 = extract<23:16>(v4011)
  t457 = extract<15:8>(v4011)
  t458 = extract<63:56>(v4032)
  t459 = extract<55:48>(v4032)
  t460 = extract<47:40>(v4032)
  t461 = extract<39:32>(v4032)
  t462 = extract<31:24>(v4032)
  t463 = extract<23:16>(v4032)
  t464 = extract<15:8>(v4032)
  t465 = extract<63:56>(v4053)
  t466 = extract<55:48>(v4053)
  t467 = extract<47:40>(v4053)
  t468 = extract<39:32>(v4053)
  t469 = extract<31:24>(v4053)
  t470 = extract<23:16>(v4053)
  t471 = extract<15:8>(v4053)
  t472 = extract<63:56>(v4701)
  t473 = extract<55:48>(v4701)
  t474 = extract<47:40>(v4701)
  t475 = extract<39:32>(v4701)
  t476 = extract<31:24>(v4701)
  t477 = extract<23:16>(v4701)
  t478 = extract<15:8>(v4701)
  t479 = extract<63:56>(v5563)
  t480 = extract<55:48>(v5563)
  t481 = extract<47:40>(v5563)
  t482 = extract<39:32>(v5563)
  t483 = extract<31:24>(v5563)
  t484 = extract<23:16>(v5563)
  t485 = extract<15:8>(v5563)
  t486 = extract<63:56>(v5603)
  t487 = extract<55:48>(v5603)
  t488 = extract<47:40>(v5603)
  t489 = extract<39:32>(v5603)
  t490 = extract<31:24>(v5603)
  t491 = extract<23:16>(v5603)
  t492 = extract<15:8>(v5603)
  t493 = extract<63:56>(v5683)
  t494 = extract<55:48>(v5683)
  t495 = extract<47:40>(v5683)
  t496 = extract<39:32>(v5683)
  t497 = extract<31:24>(v5683)
  t498 = extract<23:16>(v5683)
  t499 = extract<15:8>(v5683)
  t500 = (extract<31:0>(v5768) & 0x1)
  t501 = extract<63:56>(v5826)
  t502 = extract<55:48>(v5826)
  t503 = extract<47:40>(v5826)
  t504 = extract<39:32>(v5826)
  t505 = extract<31:24>(v5825)
  t506 = extract<23:16>(v5825)
  t507 = extract<15:8>(v5825)
  t508 = ((((v3797 == 1) ? 0x1 : 0x0) & ((v3508 == 1) ? 0x1 : 0x0)) & ((v3869 == 1) ? 0x1 : 0x0))
  t509 = zext<?>(v6206)
  t510 = extract<63:56>(v6307)
  t511 = extract<55:48>(v6307)
  t512 = extract<47:40>(v6307)
  t513 = extract<39:32>(v6307)
  t514 = extract<31:24>(v6307)
  t515 = extract<23:16>(v6307)
  t516 = extract<15:8>(v6307)
  t517 = extract<63:56>(v6336)
  t518 = extract<55:48>(v6336)
  t519 = extract<47:40>(v6336)
  t520 = extract<39:32>(v6336)
  t521 = extract<31:24>(v6336)
  t522 = extract<23:16>(v6336)
  t523 = extract<15:8>(v6336)
  t524 = extract<63:56>(v6466)
  t525 = extract<55:48>(v6466)
  t526 = extract<47:40>(v6466)
  t527 = extract<39:32>(v6466)
  t528 = extract<31:24>(v6466)
  t529 = extract<23:16>(v6466)
  t530 = extract<15:8>(v6466)
  t531 = extract<63:56>(v7160)
  t532 = extract<55:48>(v7160)
  t533 = extract<47:40>(v7160)
  t534 = extract<39:32>(v7160)
  t535 = extract<31:24>(v7160)
  t536 = extract<23:16>(v7160)
  t537 = extract<15:8>(v7160)
  t538 = extract<63:56>(v7173)
  t539 = extract<55:48>(v7173)
  t540 = extract<47:40>(v7173)
  t541 = extract<39:32>(v7173)
  t542 = extract<31:24>(v7173)
  t543 = extract<23:16>(v7173)
  t544 = extract<15:8>(v7173)
  t545 = extract<63:56>(v6704)
  t546 = extract<55:48>(v6704)
  t547 = extract<47:40>(v6704)
  t548 = extract<39:32>(v6704)
  t549 = extract<31:24>(v6704)
  t550 = extract<23:16>(v6704)
  t551 = extract<15:8>(v6704)
  t552 = extract<63:56>(v6833)
  t553 = extract<55:48>(v6833)
  t554 = extract<47:40>(v6833)
  t555 = extract<39:32>(v6833)
  t556 = extract<31:24>(v6833)
  t557 = extract<23:16>(v6833)
  t558 = extract<15:8>(v6833)
  t559 = extract<63:56>(v7021)
  t560 = extract<55:48>(v7021)
  t561 = extract<47:40>(v7021)
  t562 = extract<39:32>(v7021)
  t563 = extract<31:24>(v7021)
  t564 = extract<23:16>(v7021)
  t565 = extract<15:8>(v7021)
  t566 = extract<63:56>(v7113)
  t567 = extract<55:48>(v7113)
  t568 = extract<47:40>(v7113)
  t569 = extract<39:32>(v7113)
  t570 = extract<31:24>(v7113)
  t571 = extract<23:16>(v7113)
  t572 = extract<15:8>(v7113)
  t573 = (((v7156 == 0) ? 0x1 : 0x0) & 0xaa)
  t574 = zext<?>(v7305)
  t575 = extract<63:56>(v7322)
  t576 = extract<55:48>(v7322)
  t577 = extract<47:40>(v7322)
  t578 = extract<39:32>(v7322)
  t579 = extract<31:24>(v7322)
  t580 = extract<23:16>(v7322)
  t581 = extract<15:8>(v7322)
  t582 = extract<63:56>(v7468)
  t583 = extract<55:48>(v7468)
  t584 = extract<47:40>(v7468)
  t585 = extract<39:32>(v7468)
  t586 = extract<31:24>(v7468)
  t587 = extract<23:16>(v7468)
  t588 = extract<15:8>(v7468)
  t589 = extract<63:56>(v7806)
  t590 = extract<55:48>(v7806)
  t591 = extract<47:40>(v7806)
  t592 = extract<39:32>(v7806)
  t593 = extract<31:24>(v7806)
  t594 = extract<23:16>(v7806)
  t595 = extract<15:8>(v7806)
  t596 = extract<63:56>(v7838)
  t597 = extract<55:48>(v7838)
  t598 = extract<47:40>(v7838)
  t599 = extract<39:32>(v7838)
  t600 = extract<31:24>(v7838)
  t601 = extract<23:16>(v7838)
  t602 = extract<15:8>(v7838)
  t603 = extract<63:56>(v7836)
  t604 = extract<55:48>(v7836)
  t605 = extract<47:40>(v7836)
  t606 = extract<39:32>(v7836)
  t607 = extract<31:24>(v7836)
  t608 = extract<23:16>(v7836)
  t609 = extract<15:8>(v7836)
  t610 = extract<7:0>(v8002)
  t611 = (0x2 * extract<7:0>(v8002))
  t612 = (0x3 * extract<7:0>(v8002))
  t613 = (0x4 * extract<7:0>(v8002))
  t614 = (0x5 * extract<7:0>(v8002))
  t615 = (0x6 * extract<7:0>(v8002))
  t616 = (0x7 * extract<7:0>(v8002))
  t617 = (0x8 * extract<7:0>(v8002))
  t618 = (0x9 * extract<7:0>(v8002))
  t619 = (0xa * extract<7:0>(v8002))
  t620 = (0xb * extract<7:0>(v8002))
  t621 = (0xc * extract<7:0>(v8002))
  t622 = (0xd * extract<7:0>(v8002))
  t623 = (0xe * extract<7:0>(v8002))
  t624 = (0xf * extract<7:0>(v8002))
  t625 = (0x10 * extract<7:0>(v8002))
  t626 = (0x11 * extract<7:0>(v8002))
  t627 = (0x12 * extract<7:0>(v8002))
  t628 = (0x13 * extract<7:0>(v8002))
  t629 = (0x14 * extract<7:0>(v8002))
  t630 = (0x15 * extract<7:0>(v8002))
  t631 = (0x16 * extract<7:0>(v8002))
  t632 = (0x17 * extract<7:0>(v8002))
  t633 = (0x18 * extract<7:0>(v8002))
  t634 = (0x19 * extract<7:0>(v8002))
  t635 = (0x1a * extract<7:0>(v8002))
  t636 = (0x1b * extract<7:0>(v8002))
  t637 = (0x1c * extract<7:0>(v8002))
  t638 = (0x1d * extract<7:0>(v8002))
  t639 = (0x1e * extract<7:0>(v8002))
  t640 = (0x1f * extract<7:0>(v8002))
  t641 = (0x20 * extract<7:0>(v8002))
  t642 = (0x21 * extract<7:0>(v8002))
  t643 = (0x22 * extract<7:0>(v8002))
  t644 = (0x23 * extract<7:0>(v8002))
  t645 = (0x24 * extract<7:0>(v8002))
  t646 = (0x25 * extract<7:0>(v8002))
  t647 = (0x26 * extract<7:0>(v8002))
  t648 = (0x27 * extract<7:0>(v8002))
  t649 = (0x28 * extract<7:0>(v8002))
  t650 = (0x29 * extract<7:0>(v8002))
  t651 = (0x2a * extract<7:0>(v8002))
  t652 = (0x2b * extract<7:0>(v8002))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14014ecb9: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140abff95: mov rbp, rsp
    rbp = v2770;

    // 0x140abff9f: mov r15, qword ptr [r12 + 0x198]
    r15 = v2731;

    // 0x140abffd7: mov rsi, rcx
    rsi = v2834;

    // 0x140abffde: mov rdi, qword ptr [r12 + 0xa8]
    rdi = v2315;

    // 0x140ac000b: imul rcx, rsi
    rcx = v2893;

    // 0x140ac0023: mov rsi, qword ptr [r12 + 0x50]
    rsi = v2054;

    // 0x140ac002c: sub rsi, rdi
    rsi = t1;

    // 0x140ac0033: add rax, rsi
    rax = t2;

    // 0x140ac0036: sub rax, rcx
    rax = t3;

    // 0x140ac0047: add rdx, rax
    rdx = v2995;

    // 0x140ac0078: mov rax, qword ptr [r12 + 0x88]
    rax = v2058;

    // 0x140ac008e: mov r11, rax
    r11 = v3059;

    // 0x140ac0091: mov rsi, rax
    rsi = v3059;

    // 0x140ac0094: xor r11, r9
    r11 = t4;

    // 0x140ac0097: imul r11, r9
    r11 = t5;

    // 0x140ac009b: mov rcx, r11
    rcx = v3078;

    // 0x140ac009e: shr rcx, 0x3c
    rcx = t6;

    // 0x140ac00a2: mov rax, r11
    rax = v3078;

    // 0x140ac00a5: shr rax, 0x20
    rax = t7;

    // 0x140ac00a9: shr rax, cl
    rax = t8;

    // 0x140ac00ac: xor rax, r11
    rax = t9;

    // 0x140ac00af: imul rax, r9
    rax = t10;

    // 0x140ac00bd: mov r11, rsi
    r11 = v3069;

    // 0x140ac00c0: xor r11, r9
    r11 = t11;

    // 0x140ac00c3: imul r11, r9
    r11 = t12;

    // 0x140ac00c7: mov rcx, r11
    rcx = v3129;

    // 0x140ac00ca: shr rcx, 0x3c
    rcx = t13;

    // 0x140ac00ce: mov rbx, r11
    rbx = v3129;

    // 0x140ac00d1: shr rbx, 0x20
    rbx = t14;

    // 0x140ac00d5: shr rbx, cl
    rbx = t15;

    // 0x140ac00d8: xor rbx, r11
    rbx = t16;

    // 0x140ac00db: imul rbx, r9
    rbx = t17;

    // 0x140ac00df: xor rax, rbx
    rax = t18;

    // 0x140ac00ec: xor rcx, rax
    rcx = t19;

    // 0x140ac00fd: mov r11, rsi
    r11 = v3069;

    // 0x140ac0100: xor r11, r9
    r11 = t20;

    // 0x140ac0103: imul r11, r9
    r11 = t21;

    // 0x140ac0107: mov rcx, r11
    rcx = v3207;

    // 0x140ac010a: shr rcx, 0x3c
    rcx = t22;

    // 0x140ac010e: mov rax, r11
    rax = v3207;

    // 0x140ac0111: shr rax, 0x20
    rax = t23;

    // 0x140ac0115: shr rax, cl
    rax = t24;

    // 0x140ac0118: xor rax, r11
    rax = t25;

    // 0x140ac011b: imul rax, r9
    rax = t26;

    // 0x140ac011f: xor rax, rbx
    rax = t27;

    // 0x140ac0122: mov r8, rbx
    r8 = v3165;

    // 0x140ac0133: mov rbx, rsi
    rbx = v3069;

    // 0x140ac0136: xor rbx, r11
    rbx = t28;

    // 0x140ac0139: imul rbx, r11
    rbx = t29;

    // 0x140ac013d: mov rcx, rbx
    rcx = v3278;

    // 0x140ac0140: shr rcx, 0x3c
    rcx = t30;

    // 0x140ac0144: mov r9, rbx
    r9 = v3278;

    // 0x140ac0147: shr r9, 0x20
    r9 = t31;

    // 0x140ac014b: shr r9, cl
    r9 = t32;

    // 0x140ac0158: xor rcx, rax
    rcx = t33;

    // 0x140ac015f: xor r9, rbx
    r9 = t34;

    // 0x140ac0162: imul r9, r11
    r9 = t35;

    // 0x140ac0166: xor r9, r8
    r9 = t36;

    // 0x140ac0173: mov rbx, rsi
    rbx = v3069;

    // 0x140ac0176: xor rbx, r11
    rbx = t37;

    // 0x140ac0179: imul rbx, r11
    rbx = t38;

    // 0x140ac017d: mov rcx, rbx
    rcx = v3356;

    // 0x140ac0180: shr rcx, 0x3c
    rcx = t39;

    // 0x140ac0184: mov rax, rbx
    rax = v3356;

    // 0x140ac0187: shr rax, 0x20
    rax = t40;

    // 0x140ac018b: shr rax, cl
    rax = t41;

    // 0x140ac0198: xor rcx, r9
    rcx = t42;

    // 0x140ac019f: xor rax, rbx
    rax = t43;

    // 0x140ac01a2: imul rax, r11
    rax = t44;

    // 0x140ac01b0: mov r11, rsi
    r11 = v3069;

    // 0x140ac01b3: mov r8, rsi
    r8 = v3069;

    // 0x140ac01b6: xor r11, r9
    r11 = t45;

    // 0x140ac01b9: imul r11, r9
    r11 = t46;

    // 0x140ac01bd: mov rcx, r11
    rcx = v3429;

    // 0x140ac01c0: shr rcx, 0x3c
    rcx = t47;

    // 0x140ac01c4: mov rsi, r11
    rsi = v3429;

    // 0x140ac01c7: shr rsi, 0x20
    rsi = t48;

    // 0x140ac01cb: shr rsi, cl
    rsi = t49;

    // 0x140ac01ce: xor rsi, r11
    rsi = t50;

    // 0x140ac01d1: imul rsi, r9
    rsi = t51;

    // 0x140ac01e4: xor rax, rsi
    rax = t52;

    // 0x140ac01f4: sete r9b
    r9 = t53;

    // 0x140ac0206: mov r14, r8
    r14 = v3420;

    // 0x140ac0209: mov rsi, r8
    rsi = v3420;

    // 0x140ac0213: xor r14, rax
    r14 = t54;

    // 0x140ac0216: imul r14, rax
    r14 = t55;

    // 0x140ac021a: mov rcx, r14
    rcx = v3540;

    // 0x140ac021d: shr rcx, 0x3c
    rcx = t56;

    // 0x140ac0221: mov rbx, r14
    rbx = v3540;

    // 0x140ac0224: shr rbx, 0x20
    rbx = t57;

    // 0x140ac0228: shr rbx, cl
    rbx = t58;

    // 0x140ac0235: mov rdi, qword ptr [r12]
    rdi = v2710;

    // 0x140ac0240: mov rdi, qword ptr [r12 + 8]
    rdi = v2048;

    // 0x140ac0258: mov rdi, qword ptr [r12 + 0x30]
    rdi = v2050;

    // 0x140ac0279: mov rdi, qword ptr [r12 + 0xc0]
    rdi = v2390;

    // 0x140ac0288: mov rdi, qword ptr [r12 + 0xe8]
    rdi = v2051;

    // 0x140ac0297: mov rdi, qword ptr [r12 + 0xf0]
    rdi = v2406;

    // 0x140ac02a6: mov edi, dword ptr [r12 + 0x120]
    rdi = t59;

    // 0x140ac02b5: mov rdi, qword ptr [r12 + 0x158]
    rdi = v2059;

    // 0x140ac02c4: mov rdi, qword ptr [r12 + 0x170]
    rdi = v2049;

    // 0x140ac02f3: xor rbx, r14
    rbx = t60;

    // 0x140ac02f6: imul rbx, rax
    rbx = t61;

    // 0x140ac02fa: mov r8, qword ptr [rbp - 0x38]
    r8 = v3465;

    // 0x140ac02fe: xor rbx, r8
    rbx = t62;

    // 0x140ac030e: sete bl
    rbx = t63;

    // 0x140ac031e: xor rsi, rax
    rsi = t64;

    // 0x140ac0321: imul rsi, rax
    rsi = t65;

    // 0x140ac0325: mov rcx, rsi
    rcx = v3814;

    // 0x140ac0328: shr rcx, 0x3c
    rcx = t66;

    // 0x140ac032c: mov rdi, rsi
    rdi = v3814;

    // 0x140ac032f: shr rdi, 0x20
    rdi = t67;

    // 0x140ac0333: shr rdi, cl
    rdi = t68;

    // 0x140ac0336: xor rdi, rsi
    rdi = t69;

    // 0x140ac0339: imul rdi, rax
    rdi = t70;

    // 0x140ac033d: xor rdi, r8
    rdi = t71;

    // 0x140ac034d: sete al
    rax = t72;

    // 0x140ac0353: and al, r9b
    rax = t73;

    // 0x140ac0356: and al, bl
    rax = t74;

    // 0x140ac0358: movzx eax, al
    rax = t75;

    // 0x140ac035b: or eax, r15d
    rax = t76;

    // 0x140ac035e: mov r10, qword ptr [rbp - 0x30]
    r10 = v2922;

    // 0x140ac0365: mov bl, byte ptr [rbp - 0x10]
    rbx = t77;

    // 0x140ac036b: mov rdx, qword ptr [rbp - 0x48]
    rdx = v3309;

    // 0x140ac036f: or rdx, qword ptr [rbp - 0x40]
    rdx = t78;

    // 0x140ac0373: or rdx, qword ptr [rbp - 0x18]
    rdx = t79;

    // 0x140ac0377: setne dl
    rdx = t80;

    // 0x140ac037a: or dl, bl
    rdx = t81;

    // 0x140ac037c: and dl, r13b
    rdx = t82;

    // 0x140ac037f: movzx ecx, dl
    rcx = t83;

    // 0x140ac0382: or rcx, rax
    rcx = v3955;

    // 0x140ac038f: imul rax, rcx
    rax = t84;

    // 0x140ac039d: imul rdx, rcx
    rdx = t85;

    // 0x140ac03ab: imul rdi, rcx
    rdi = t86;

    // 0x140ac03b9: imul r9, rcx
    r9 = t87;

    // 0x140ac03c7: add rcx, r9
    rcx = t88;

    // 0x140ac03db: adc rcx, rdi
    rcx = t89;

    // 0x140ac03ef: add rcx, rdx
    rcx = t90;

    // 0x140ac0400: adc rcx, rax
    rcx = t91;

    // 0x140ac0417: mov r13, qword ptr [rbp - 0x58]
    r13 = v2853;

    // 0x140ac041b: mov rcx, r13
    rcx = v4081;

    // 0x140ac043b: add rcx, qword ptr [rbp - 0x70]
    rcx = t92;

    // 0x140ac043f: mov r14, qword ptr [rbp - 0x28]
    r14 = v2834;

    // 0x140ac0443: imul rdx, r14
    rdx = v4095;

    // 0x140ac0447: sub rcx, rax
    rcx = t93;

    // 0x140ac044a: sub rcx, rdx
    rcx = t94;

    // 0x140ac0457: add rsi, rcx
    rsi = t95;

    // 0x140ac045a: mov rbx, qword ptr [rbp - 0x90]
    rbx = v2849;

    // 0x140ac046b: add rax, rsi
    rax = v4162;

    // 0x140ac04ae: mov rax, r13
    rax = v4081;

    // 0x140ac04c1: imul rdx, r14
    rdx = v4266;

    // 0x140ac04ef: add rcx, rsi
    rcx = v4321;

    // 0x140ac04ff: mov rax, r13
    rax = v4081;

    // 0x140ac0512: imul rdx, r14
    rdx = v4362;

    // 0x140ac0540: add rdi, rsi
    rdi = v4417;

    // 0x140ac058c: mov rax, r13
    rax = v4081;

    // 0x140ac059f: imul rdx, r14
    rdx = v4527;

    // 0x140ac05cd: add rdi, rsi
    rdi = v4582;

    // 0x140ac0601: mov rax, qword ptr [rbp - 0x80]
    rax = v3736;

    // 0x140ac060e: mov rax, qword ptr [rbp - 0x78]
    rax = v3749;

    // 0x140ac061e: mov rax, r11
    rax = v3631;

    // 0x140ac0621: mov rdi, qword ptr [rbp - 0x20]
    rdi = v2924;

    // 0x140ac0625: sub rax, rdi
    rax = t96;

    // 0x140ac0628: mov r11, r10
    r11 = v3903;

    // 0x140ac062f: add rax, rdi
    rax = v4685;

    // 0x140ac064a: add r8, rdi
    r8 = v4723;

    // 0x140ac0654: imul rsi, r14
    rsi = v4641;

    // 0x140ac06a7: sub rcx, rax
    rcx = v4847;

    // 0x140ac06ba: add rsi, rax
    rsi = v4873;

    // 0x140ac06c1: add rsi, rdx
    rsi = v4881;

    // 0x140ac06ee: imul rdx, r14
    rdx = v4929;

    // 0x140ac072d: add rcx, r10
    rcx = v4994;

    // 0x140ac0741: mov r9, qword ptr [rbp - 0x68]
    r9 = v3631;

    // 0x140ac0745: mov rdx, r9
    rdx = v5027;

    // 0x140ac074f: mov rcx, rdx
    rcx = v5038;

    // 0x140ac0756: mov r14, rdx
    r14 = v5038;

    // 0x140ac076a: mov r10, r9
    r10 = v5027;

    // 0x140ac0774: mov rcx, r10
    rcx = v5078;

    // 0x140ac0782: mov r8, r10
    r8 = v5078;

    // 0x140ac07a4: mov rdx, r9
    rdx = v5027;

    // 0x140ac07ae: mov rcx, rdx
    rcx = v5151;

    // 0x140ac07b5: mov rdi, rdx
    rdi = v5151;

    // 0x140ac07d3: mov rdx, r9
    rdx = v5027;

    // 0x140ac07dd: mov rcx, rdx
    rcx = v5209;

    // 0x140ac07e4: mov r10, rdx
    r10 = v5209;

    // 0x140ac083b: mov r8, r9
    r8 = v5027;

    // 0x140ac0845: mov rcx, r8
    rcx = v5329;

    // 0x140ac084c: mov r10, r8
    r10 = v5329;

    // 0x140ac0877: mov r8, rcx
    r8 = v5390;

    // 0x140ac0888: mov r12, qword ptr [rbp - 0x20]
    r12 = v2924;

    // 0x140ac088c: mov rdi, r12
    rdi = v5412;

    // 0x140ac088f: xor rdi, rax
    rdi = t97;

    // 0x140ac0892: imul rdi, rax
    rdi = t98;

    // 0x140ac0896: mov rcx, rdi
    rcx = v5423;

    // 0x140ac0899: shr rcx, 0x3c
    rcx = t99;

    // 0x140ac089d: mov r11, rdi
    r11 = v5423;

    // 0x140ac08a0: shr r11, 0x20
    r11 = t100;

    // 0x140ac08a4: shr r11, cl
    r11 = t101;

    // 0x140ac08a7: xor r11, rdi
    r11 = t102;

    // 0x140ac08b4: mov r10, r12
    r10 = v5412;

    // 0x140ac08b7: xor r10, rdi
    r10 = t103;

    // 0x140ac08ba: imul r10, rdi
    r10 = t104;

    // 0x140ac08be: mov rcx, r10
    rcx = v5470;

    // 0x140ac08c1: shr rcx, 0x3c
    rcx = t105;

    // 0x140ac08c5: mov r14, r10
    r14 = v5470;

    // 0x140ac08c8: shr r14, 0x20
    r14 = t106;

    // 0x140ac08cc: shr r14, cl
    r14 = t107;

    // 0x140ac08cf: imul r11, rax
    r11 = t108;

    // 0x140ac08d3: xor r14, r10
    r14 = t109;

    // 0x140ac08d6: imul r14, rdi
    r14 = t110;

    // 0x140ac08da: xor r14, r11
    r14 = t111;

    // 0x140ac08e7: mov rdi, r12
    rdi = v5412;

    // 0x140ac08ea: xor rdi, rax
    rdi = t112;

    // 0x140ac08ed: imul rdi, rax
    rdi = t113;

    // 0x140ac08f1: mov rcx, rdi
    rcx = v5532;

    // 0x140ac08f4: shr rcx, 0x3c
    rcx = t114;

    // 0x140ac08f8: mov r10, rdi
    r10 = v5532;

    // 0x140ac08fb: shr r10, 0x20
    r10 = t115;

    // 0x140ac08ff: shr r10, cl
    r10 = t116;

    // 0x140ac090c: xor rcx, r14
    rcx = t117;

    // 0x140ac090f: mov r9, rcx
    r9 = v5563;

    // 0x140ac0919: xor r10, rdi
    r10 = t118;

    // 0x140ac091c: imul r10, rax
    r10 = t119;

    // 0x140ac0920: xor r10, r11
    r10 = t120;

    // 0x140ac092d: xor rax, r10
    rax = t121;

    // 0x140ac0930: mov rbx, rax
    rbx = v5603;

    // 0x140ac0944: mov rdi, r12
    rdi = v5412;

    // 0x140ac0947: xor rdi, rax
    rdi = t122;

    // 0x140ac094a: imul rdi, rax
    rdi = t123;

    // 0x140ac094e: mov rcx, rdi
    rcx = v5634;

    // 0x140ac0951: shr rcx, 0x3c
    rcx = t124;

    // 0x140ac0955: mov r10, rdi
    r10 = v5634;

    // 0x140ac0958: shr r10, 0x20
    r10 = t125;

    // 0x140ac095c: shr r10, cl
    r10 = t126;

    // 0x140ac095f: xor r10, rdi
    r10 = t127;

    // 0x140ac0962: imul r10, rax
    r10 = t128;

    // 0x140ac0966: xor r10, r11
    r10 = t129;

    // 0x140ac0973: xor rax, r10
    rax = t130;

    // 0x140ac0976: mov rdi, rax
    rdi = v5683;

    // 0x140ac0987: mov rdx, qword ptr [rbp - 0x28]
    rdx = v2834;

    // 0x140ac099b: sub r14, r13
    r14 = v5729;

    // 0x140ac099e: imul r14, rax
    r14 = v5731;

    // 0x140ac09a2: mov rax, rbx
    rax = v5610;

    // 0x140ac09a5: or rax, r9
    rax = t131;

    // 0x140ac09aa: or rax, rdi
    rax = t132;

    // 0x140ac09ad: sete cl
    rcx = t133;

    // 0x140ac09b0: mov r8, rcx
    r8 = v5766;

    // 0x140ac09bd: xor r12, rax
    r12 = t134;

    // 0x140ac09c0: imul r12, rax
    r12 = t135;

    // 0x140ac09c4: mov rcx, r12
    rcx = v5779;

    // 0x140ac09c7: shr rcx, 0x3c
    rcx = t136;

    // 0x140ac09cb: mov r10, r12
    r10 = v5779;

    // 0x140ac09ce: shr r10, 0x20
    r10 = t137;

    // 0x140ac09d2: shr r10, cl
    r10 = t138;

    // 0x140ac09df: mov r9, qword ptr [rbp - 0x60]
    r9 = v4429;

    // 0x140ac09e3: mov rbx, qword ptr [rbp - 0xc8]
    rbx = v4742;

    // 0x140ac09ee: and r8d, edx
    r8 = t139;

    // 0x140ac09f1: xor r10, r12
    r10 = t140;

    // 0x140ac09f4: imul r10, rax
    r10 = t141;

    // 0x140ac09f8: xor r10, r11
    r10 = t142;

    // 0x140ac09fb: add r14, r13
    r14 = v5739;

    // 0x140ac09fe: sub r10, r14
    r10 = t143;

    // 0x140ac0a0b: add rdi, r10
    rdi = t144;

    // 0x140ac0a0e: imul rdi, r8
    rdi = t145;

    // 0x140ac0a12: mov r10, r8
    r10 = v5826;

    // 0x140ac0a19: add rdi, r14
    rdi = t146;

    // 0x140ac0a1c: mov rcx, qword ptr [rbp - 0x48]
    rcx = v3309;

    // 0x140ac0a20: or rcx, qword ptr [rbp - 0x18]
    rcx = t147;

    // 0x140ac0a24: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v4782;

    // 0x140ac0a3a: sub r11, rdi
    r11 = t148;

    // 0x140ac0a4b: or rcx, qword ptr [rbp - 0x40]
    rcx = t149;

    // 0x140ac0a59: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v4594;

    // 0x140ac0a60: mov r13, qword ptr [rax + rcx]
    r13 = v5812;

    // 0x140ac0a64: sete r8b
    r8 = t150;

    // 0x140ac0a68: mov rbx, r8
    rbx = v5969;

    // 0x140ac0a75: mov r8, qword ptr [rbp - 0xf0]
    r8 = v3420;

    // 0x140ac0a7c: mov r9, r8
    r9 = v5975;

    // 0x140ac0a7f: xor r9, rax
    r9 = t151;

    // 0x140ac0a82: imul r9, rax
    r9 = t152;

    // 0x140ac0a86: mov rcx, r9
    rcx = v5986;

    // 0x140ac0a89: shr rcx, 0x3c
    rcx = t153;

    // 0x140ac0a8d: mov r14, r9
    r14 = v5986;

    // 0x140ac0a90: shr r14, 0x20
    r14 = t154;

    // 0x140ac0a94: shr r14, cl
    r14 = t155;

    // 0x140ac0aa1: mov r12, qword ptr [rbp - 0xc0]
    r12 = v5006;

    // 0x140ac0aae: xor r14, r9
    r14 = t156;

    // 0x140ac0ab1: imul r14, rax
    r14 = t157;

    // 0x140ac0ab5: xor r14, qword ptr [rbp - 0x50]
    r14 = t158;

    // 0x140ac0ab9: mov rax, r14
    rax = v6048;

    // 0x140ac0abc: sub rax, rdi
    rax = t159;

    // 0x140ac0abf: sub rax, r11
    rax = v6057;

    // 0x140ac0acc: xor r8, rsi
    r8 = t160;

    // 0x140ac0acf: imul r8, rsi
    r8 = t161;

    // 0x140ac0ad3: mov rcx, r8
    rcx = v6082;

    // 0x140ac0ad6: shr rcx, 0x3c
    rcx = t162;

    // 0x140ac0ada: mov r9, r8
    r9 = v6082;

    // 0x140ac0add: shr r9, 0x20
    r9 = t163;

    // 0x140ac0ae1: shr r9, cl
    r9 = t164;

    // 0x140ac0aee: add rcx, rax
    rcx = t165;

    // 0x140ac0af1: xor r9, r8
    r9 = t166;

    // 0x140ac0af4: imul r9, rsi
    r9 = t167;

    // 0x140ac0af8: xor r9, qword ptr [rbp - 0x38]
    r9 = t168;

    // 0x140ac0afc: mov r8, rbx
    r8 = v6030;

    // 0x140ac0b0b: add rax, rdi
    rax = v5894;

    // 0x140ac0b0e: sub r9, rdi
    r9 = t169;

    // 0x140ac0b11: sub r9, r11
    r9 = v6166;

    // 0x140ac0b14: sub r9, rcx
    r9 = v6174;

    // 0x140ac0b17: mov cl, byte ptr [rbp - 1]
    rcx = t170;

    // 0x140ac0b1a: and cl, byte ptr [rbp - 2]
    rcx = t171;

    // 0x140ac0b1d: and cl, byte ptr [rbp - 3]
    rcx = t172;

    // 0x140ac0b20: movzx esi, cl
    rsi = t173;

    // 0x140ac0b23: mov rcx, qword ptr [rbp - 0x30]
    rcx = v2922;

    // 0x140ac0b29: mov rdx, rsi
    rdx = v6212;

    // 0x140ac0b39: sub rsi, rax
    rsi = t174;

    // 0x140ac0b43: mov r11, rcx
    r11 = v6238;

    // 0x140ac0b46: sub r9, rsi
    r9 = v6182;

    // 0x140ac0b53: add rcx, r9
    rcx = t175;

    // 0x140ac0b56: add rax, qword ptr [rbp - 0xa0]
    rax = t176;

    // 0x140ac0b5d: add rax, rsi
    rax = v6264;

    // 0x140ac0b6a: add rsi, rax
    rsi = t177;

    // 0x140ac0b71: mov rdi, rdx
    rdi = v6219;

    // 0x140ac0b78: add rsi, rcx
    rsi = v6282;

    // 0x140ac0b7f: mov rax, qword ptr [rbp - 0x20]
    rax = v2924;

    // 0x140ac0b83: sub rax, r13
    rax = t178;

    // 0x140ac0b86: or r10, qword ptr [rbp - 0x58]
    r10 = t179;

    // 0x140ac0b8a: imul rax, r10
    rax = t180;

    // 0x140ac0b92: add r13, rax
    r13 = t181;

    // 0x140ac0b95: mov r9, qword ptr [rbp - 0x28]
    r9 = v5932;

    // 0x140ac0b99: or r8, r9
    r8 = v6366;

    // 0x140ac0ba6: mov rsi, qword ptr [rbp - 0x88]
    rsi = v3592;

    // 0x140ac0bad: imul rcx, rsi
    rcx = t182;

    // 0x140ac0bb1: sub rcx, r13
    rcx = t183;

    // 0x140ac0bbc: sub rsi, r13
    rsi = t184;

    // 0x140ac0bbf: lea rdx, [rcx + r13]
    rdx = v6358;

    // 0x140ac0bc3: add rax, rcx
    rax = v6343;

    // 0x140ac0bc6: sub rsi, rcx
    rsi = v6406;

    // 0x140ac0bc9: mov rcx, rsi
    rcx = v6424;

    // 0x140ac0bcc: neg rax
    rax = t185;

    // 0x140ac0bd3: add rdx, rax
    rdx = v6414;

    // 0x140ac0bd6: sub rcx, rax
    rcx = v6432;

    // 0x140ac0bdd: add rcx, rdx
    rcx = v6446;

    // 0x140ac0be7: mov rcx, qword ptr [rbp - 0x128]
    rcx = v3605;

    // 0x140ac0bee: mov rsi, qword ptr [rbp - 0x118]
    rsi = v4053;

    // 0x140ac0bf9: mov rax, qword ptr [rbp - 0x10]
    rax = v4032;

    // 0x140ac0c04: mov r12, rdx
    r12 = v6496;

    // 0x140ac0c07: add r12, rsi
    r12 = v6489;

    // 0x140ac0c0a: add r12, qword ptr [rbp - 0x80]
    r12 = v4651;

    // 0x140ac0c25: mov rcx, qword ptr [rbp - 0x130]
    rcx = v3618;

    // 0x140ac0c2c: imul rdx, rcx
    rdx = t186;

    // 0x140ac0c30: sub rcx, rax
    rcx = t187;

    // 0x140ac0c3d: add rcx, rdi
    rcx = t188;

    // 0x140ac0c40: imul r10, rcx
    r10 = t189;

    // 0x140ac0c44: add rax, r10
    rax = t190;

    // 0x140ac0c47: sub rdx, rax
    rdx = t191;

    // 0x140ac0c4a: add rdx, rdi
    rdx = t192;

    // 0x140ac0c5e: mov rsi, r15
    rsi = v2792;

    // 0x140ac0c61: sub rdi, rax
    rdi = t193;

    // 0x140ac0c64: sub rdi, rdx
    rdi = v6607;

    // 0x140ac0c71: add r13, rdi
    r13 = t194;

    // 0x140ac0c74: sub rcx, r10
    rcx = t195;

    // 0x140ac0c77: sub rcx, rdx
    rcx = v6633;

    // 0x140ac0c7a: add rdx, rax
    rdx = v6568;

    // 0x140ac0c85: sub rcx, r13
    rcx = v6641;

    // 0x140ac0c88: add rdx, r13
    rdx = v6649;

    // 0x140ac0c95: add r15, rdx
    r15 = t196;

    // 0x140ac0c98: mov rbx, qword ptr [rbp - 0x18]
    rbx = v6219;

    // 0x140ac0ca0: add r15, rcx
    r15 = v6690;

    // 0x140ac0ca5: mov r10, rsi
    r10 = v6605;

    // 0x140ac0cb3: mov rcx, qword ptr [rbp - 0x20]
    rcx = v2924;

    // 0x140ac0cb7: mov rdx, rcx
    rdx = v6742;

    // 0x140ac0cba: and rdx, 0xffffffffffffff00
    rdx = t197;

    // 0x140ac0cc4: or rdx, rax
    rdx = t198;

    // 0x140ac0cd5: imul rax, rdx
    rax = t199;

    // 0x140ac0cd9: sub rax, rcx
    rax = t200;

    // 0x140ac0ce0: imul rsi, rcx
    rsi = t201;

    // 0x140ac0ce4: sub rsi, rax
    rsi = v6782;

    // 0x140ac0cec: add rsi, rax
    rsi = v6778;

    // 0x140ac0cef: add rcx, rsi
    rcx = v6742;

    // 0x140ac0cf2: or rbx, r11
    rbx = v6244;

    // 0x140ac0cfc: add rsi, rcx
    rsi = v6806;

    // 0x140ac0cff: mov rcx, qword ptr [rbp - 0x138]
    rcx = v3644;

    // 0x140ac0d06: mov rdi, qword ptr [rbp - 0x120]
    rdi = v4011;

    // 0x140ac0d11: mov rax, qword ptr [rbp - 0x98]
    rax = v3990;

    // 0x140ac0d1f: mov r8, rdx
    r8 = v6852;

    // 0x140ac0d22: add r8, rdi
    r8 = v6845;

    // 0x140ac0d25: add r8, qword ptr [rbp - 0x78]
    r8 = v4668;

    // 0x140ac0d36: mov rdi, qword ptr [rbp - 0x90]
    rdi = v2849;

    // 0x140ac0d40: mov rcx, qword ptr [rbp - 0x140]
    rcx = v3670;

    // 0x140ac0d47: sub rcx, rdx
    rcx = t202;

    // 0x140ac0d54: add rcx, r9
    rcx = t203;

    // 0x140ac0d57: mov r10, qword ptr [rbp - 0x30]
    r10 = v6368;

    // 0x140ac0d5b: or r10, qword ptr [rbp - 0x38]
    r10 = v6336;

    // 0x140ac0d5f: mov r13, r10
    r13 = v6926;

    // 0x140ac0d62: imul r13, rcx
    r13 = t204;

    // 0x140ac0d66: mov r11, qword ptr [rbp - 0x148]
    r11 = v3710;

    // 0x140ac0d6d: mov rax, r11
    rax = v6939;

    // 0x140ac0d70: sub rax, rdx
    rax = t205;

    // 0x140ac0d73: sub rax, r13
    rax = t206;

    // 0x140ac0d76: add rax, r9
    rax = t207;

    // 0x140ac0d79: sub rcx, r13
    rcx = t208;

    // 0x140ac0d7c: add r13, rdx
    r13 = t209;

    // 0x140ac0d7f: mov r9, qword ptr [rbp - 0x50]
    r9 = v6244;

    // 0x140ac0d87: sub rcx, rax
    rcx = v6967;

    // 0x140ac0d8a: add r13, rax
    r13 = v6975;

    // 0x140ac0d97: add rax, r13
    rax = t210;

    // 0x140ac0d9a: mov rdx, qword ptr [rbp - 0x18]
    rdx = v6219;

    // 0x140ac0da2: add rax, rcx
    rax = v7007;

    // 0x140ac0da5: mov r13, qword ptr [rbp - 0x150]
    r13 = v3683;

    // 0x140ac0dac: mov rcx, r13
    rcx = v7029;

    // 0x140ac0dc6: imul r10, rdi
    r10 = t211;

    // 0x140ac0dca: mov rcx, qword ptr [rbp - 0x110]
    rcx = v4487;

    // 0x140ac0dd1: sub rcx, r10
    rcx = t212;

    // 0x140ac0dd4: sub rdi, r10
    rdi = t213;

    // 0x140ac0dd7: add r10, qword ptr [rbp - 0x70]
    r10 = t214;

    // 0x140ac0ddf: sub rdi, rcx
    rdi = v7073;

    // 0x140ac0de2: add r10, rcx
    r10 = v7081;

    // 0x140ac0de9: add r10, rdi
    r10 = v7101;

    // 0x140ac0dec: mov r9, qword ptr [rbp - 0xd8]
    r9 = v5683;

    // 0x140ac0df3: or r9, qword ptr [rbp - 0xe0]
    r9 = t215;

    // 0x140ac0dfa: mov rcx, r11
    rcx = v6939;

    // 0x140ac0dfd: sub rcx, r13
    rcx = v7130;

    // 0x140ac0e0a: or r9, qword ptr [rbp - 0xe8]
    r9 = t216;

    // 0x140ac0e11: mov r11, qword ptr [rbp - 0xf8]
    r11 = v2673;

    // 0x140ac0e18: mov r9, qword ptr [rbp - 0x48]
    r9 = v6307;

    // 0x140ac0e1f: mov r9, qword ptr [rbp - 0x88]
    r9 = v6466;

    // 0x140ac0e2e: mov r9, qword ptr [rbp - 0x10]
    r9 = v6495;

    // 0x140ac0e42: mov rsi, qword ptr [rbp - 0x20]
    rsi = v6851;

    // 0x140ac0e58: mov r12, r11
    r12 = v7158;

    // 0x140ac0e5b: setne al
    rax = t217;

    // 0x140ac0e5e: or al, dl
    rax = t217;

    // 0x140ac0e60: and al, dil
    rax = t218;

    // 0x140ac0e63: mov r8, qword ptr [rbp - 0x30]
    r8 = v6368;

    // 0x140ac0e67: or rbx, r8
    rbx = v7296;

    // 0x140ac0e6a: movzx eax, al
    rax = t219;

    // 0x140ac0e6d: or rbx, rax
    rbx = v7307;

    // 0x140ac0e70: imul rbx, rcx
    rbx = t220;

    // 0x140ac0e74: mov rax, r13
    rax = v7029;

    // 0x140ac0e77: add rbx, r13
    rbx = v7316;

    // 0x140ac0e81: mov rcx, qword ptr [rbp - 0x158]
    rcx = v3697;

    // 0x140ac0e88: sub rax, rcx
    rax = t221;

    // 0x140ac0e8b: imul rax, qword ptr [rbp - 0x38]
    rax = t222;

    // 0x140ac0e90: add rax, rcx
    rax = t223;

    // 0x140ac0e93: mov rdi, rax
    rdi = v7355;

    // 0x140ac0eb1: mov rsi, qword ptr [rbp - 0x160]
    rsi = v3723;

    // 0x140ac0eb8: imul rcx, rsi
    rcx = t224;

    // 0x140ac0ebc: sub rcx, rdi
    rcx = t225;

    // 0x140ac0ec3: sub rax, rdi
    rax = t226;

    // 0x140ac0ec6: sub rax, rcx
    rax = v7394;

    // 0x140ac0ed3: add rdx, rax
    rdx = t227;

    // 0x140ac0ed6: sub rsi, rdi
    rsi = t228;

    // 0x140ac0ed9: lea rax, [rdi + rcx]
    rax = v7363;

    // 0x140ac0edd: sub rsi, rcx
    rsi = v7420;

    // 0x140ac0ee0: mov rcx, rsi
    rcx = v7430;

    // 0x140ac0ee3: mov r9, qword ptr [rbp - 0x50]
    r9 = v6244;

    // 0x140ac0eeb: add rax, rdx
    rax = v7428;

    // 0x140ac0eee: sub rcx, rdx
    rcx = v7438;

    // 0x140ac0ef1: mov r10, qword ptr [rbp - 0x18]
    r10 = v6219;

    // 0x140ac0ef9: add rcx, rax
    rcx = v7446;

    // 0x140ac0f0d: mov rdx, qword ptr [rbp - 0x100]
    rdx = v5274;

    // 0x140ac0f1c: sub r14, rdx
    r14 = t229;

    // 0x140ac0f1f: sub r14, rax
    r14 = v7503;

    // 0x140ac0f2c: add rcx, r14
    rcx = t230;

    // 0x140ac0f3b: add rdx, rax
    rdx = v7533;

    // 0x140ac0f4b: add rax, rcx
    rax = v7551;

    // 0x140ac0f5f: mov rcx, qword ptr [rbp - 0x68]
    rcx = v5390;

    // 0x140ac0f7f: add rcx, rdx
    rcx = v7592;

    // 0x140ac0f82: imul rcx, qword ptr [rbp - 0x58]
    rcx = v7594;

    // 0x140ac0f97: imul rdi, qword ptr [rbp - 0x60]
    rdi = t231;

    // 0x140ac0f9c: sub rdx, rdi
    rdx = t232;

    // 0x140ac0fa9: add rsi, rdx
    rsi = t233;

    // 0x140ac0fb0: sub rdx, rsi
    rdx = v7628;

    // 0x140ac0fbd: add r8, rdx
    r8 = t234;

    // 0x140ac0fc4: sub rdx, r8
    rdx = v7650;

    // 0x140ac0fd1: add r9, rdx
    r9 = t235;

    // 0x140ac0fd8: add rax, qword ptr [rbp - 0xa8]
    rax = v3657;

    // 0x140ac0fe2: add rax, rdi
    rax = t236;

    // 0x140ac0fe5: add rax, rsi
    rax = v7710;

    // 0x140ac0fe8: add rax, r8
    rax = v7718;

    // 0x140ac0feb: add rax, r9
    rax = v7726;

    // 0x140ac0ff8: add rcx, rax
    rcx = t237;

    // 0x140ac0ffb: add rcx, qword ptr [rbp - 0x48]
    rcx = t238;

    // 0x140ac1006: pop rbp
    rbp = v2057;

    // 0x1403b38a5: mov rsp, r12
    rsp = v7278;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7173;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6704;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v6833;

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
    r9 = v7021;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7113;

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

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v7322;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7468;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1401b0885: mov rsi, rdx
    rsi = v7842;

    // 0x1401b0888: mov rdi, rcx
    rdi = v7786;

    // 0x1401b0895: mov rdx, rcx
    rdx = v7786;

    // 0x1401b0898: imul rdx, rax
    rdx = t239;

    // 0x1401b089c: mov rbx, rdx
    rbx = v7916;

    // 0x1401b089f: shr rbx, 0x20
    rbx = t240;

    // 0x1401b08a3: mov rcx, rdx
    rcx = v7916;

    // 0x1401b08a6: shr rcx, 0x3c
    rcx = t241;

    // 0x1401b08aa: shr rbx, cl
    rbx = t242;

    // 0x1401b08ad: xor rbx, rdx
    rbx = t243;

    // 0x1401b08b0: imul rbx, rax
    rbx = t244;

    // 0x1401b08b4: xor rbx, rdi
    rbx = t245;

    // 0x1401b08c1: imul rax, rbx
    rax = t246;

    // 0x1401b08cf: xor rcx, rdi
    rcx = t247;

    // 0x1401b08d2: xor rcx, rax
    rcx = t248;

    // 0x1401b08df: imul rax, rbx
    rax = t249;

    // 0x1401b08ed: xor r8, rax
    r8 = t250;

    // 0x1401b08fa: imul rax, rbx
    rax = t251;

    // 0x1401b0905: sub r9, rax
    r9 = t252;

    // 0x1401b0908: xor edx, edx
    rdx = 0x0;

    // 0x1401b090a: call r9
    rsp = 0x7fff001fefb8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t253;
    *(uint8_t*)0x7fff001fee4e = t254;
    *(uint8_t*)0x7fff001fee4d = t255;
    *(uint8_t*)0x7fff001fee4c = t256;
    *(uint8_t*)0x7fff001fee4b = t257;
    *(uint8_t*)0x7fff001fee4a = t258;
    *(uint8_t*)0x7fff001fee49 = t259;
    *(uint64_t*)0x7fff001fee48 = v2048;

    // 0x14038d068: movups xmmword ptr [rsp + 0x18], xmm2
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
    *(uint8_t*)0x7fff001fee77 = t260;
    *(uint8_t*)0x7fff001fee76 = t261;
    *(uint8_t*)0x7fff001fee75 = t262;
    *(uint8_t*)0x7fff001fee74 = t263;
    *(uint8_t*)0x7fff001fee73 = t264;
    *(uint8_t*)0x7fff001fee72 = t265;
    *(uint8_t*)0x7fff001fee71 = t266;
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
    *(uint8_t*)0x7fff001fee97 = t267;
    *(uint8_t*)0x7fff001fee96 = t268;
    *(uint8_t*)0x7fff001fee95 = t269;
    *(uint8_t*)0x7fff001fee94 = t270;
    *(uint8_t*)0x7fff001fee93 = t271;
    *(uint8_t*)0x7fff001fee92 = t272;
    *(uint8_t*)0x7fff001fee91 = t273;
    *(uint64_t*)0x7fff001fee90 = v2054;

    // 0x14038d088: movups xmmword ptr [rsp + 0x60], xmm3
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
    *(uint8_t*)0x7fff001feecf = t274;
    *(uint8_t*)0x7fff001feece = t275;
    *(uint8_t*)0x7fff001feecd = t276;
    *(uint8_t*)0x7fff001feecc = t277;
    *(uint8_t*)0x7fff001feecb = t278;
    *(uint8_t*)0x7fff001feeca = t279;
    *(uint8_t*)0x7fff001feec9 = t280;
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
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t281;
    *(uint8_t*)0x7fff001fee26 = t282;
    *(uint8_t*)0x7fff001fee25 = t283;
    *(uint8_t*)0x7fff001fee24 = t284;
    *(uint8_t*)0x7fff001fee23 = t285;
    *(uint8_t*)0x7fff001fee22 = t286;
    *(uint8_t*)0x7fff001fee21 = t287;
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
    *(uint8_t*)0x7fff001fef2f = t288;
    *(uint8_t*)0x7fff001fef2e = t289;
    *(uint8_t*)0x7fff001fef2d = t290;
    *(uint8_t*)0x7fff001fef2c = t291;
    *(uint8_t*)0x7fff001fef2b = t292;
    *(uint8_t*)0x7fff001fef2a = t293;
    *(uint8_t*)0x7fff001fef29 = t294;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t295;
    *(uint8_t*)0x7fff001fef3e = t296;
    *(uint8_t*)0x7fff001fef3d = t297;
    *(uint8_t*)0x7fff001fef3c = t298;
    *(uint8_t*)0x7fff001fef3b = t299;
    *(uint8_t*)0x7fff001fef3a = t300;
    *(uint8_t*)0x7fff001fef39 = t301;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t302;
    *(uint8_t*)0x7fff001fef46 = t303;
    *(uint8_t*)0x7fff001fef45 = t304;
    *(uint8_t*)0x7fff001fef44 = t305;
    *(uint8_t*)0x7fff001fef43 = t306;
    *(uint8_t*)0x7fff001fef42 = t307;
    *(uint8_t*)0x7fff001fef41 = t308;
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
    *(uint8_t*)0x7fff001fef67 = t309;
    *(uint8_t*)0x7fff001fef66 = t310;
    *(uint8_t*)0x7fff001fef65 = t311;
    *(uint8_t*)0x7fff001fef64 = t312;
    *(uint8_t*)0x7fff001fef63 = t313;
    *(uint8_t*)0x7fff001fef62 = t314;
    *(uint8_t*)0x7fff001fef61 = t315;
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
    *(uint8_t*)0x7fff001fef97 = t316;
    *(uint8_t*)0x7fff001fef96 = t317;
    *(uint8_t*)0x7fff001fef95 = t318;
    *(uint8_t*)0x7fff001fef94 = t319;
    *(uint8_t*)0x7fff001fef93 = t320;
    *(uint8_t*)0x7fff001fef92 = t321;
    *(uint8_t*)0x7fff001fef91 = t322;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t323;
    *(uint8_t*)0x7fff001fef9e = t324;
    *(uint8_t*)0x7fff001fef9d = t325;
    *(uint8_t*)0x7fff001fef9c = t326;
    *(uint8_t*)0x7fff001fef9b = t327;
    *(uint8_t*)0x7fff001fef9a = t328;
    *(uint8_t*)0x7fff001fef99 = t329;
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
    *(uint8_t*)0x7fff001fefb7 = t330;
    *(uint8_t*)0x7fff001fefb6 = t331;
    *(uint8_t*)0x7fff001fefb5 = t332;
    *(uint8_t*)0x7fff001fefb4 = t333;
    *(uint8_t*)0x7fff001fefb3 = t334;
    *(uint8_t*)0x7fff001fefb2 = t335;
    *(uint8_t*)0x7fff001fefb1 = t336;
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

    // 0x1403a7d39: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14014ecca: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14014ecdb: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x140abff94: push rbp
    *(uint8_t*)0x7fff001fee37 = t309;
    *(uint8_t*)0x7fff001fee36 = t310;
    *(uint8_t*)0x7fff001fee35 = t311;
    *(uint8_t*)0x7fff001fee34 = t312;
    *(uint8_t*)0x7fff001fee33 = t313;
    *(uint8_t*)0x7fff001fee32 = t314;
    *(uint8_t*)0x7fff001fee31 = t315;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140abffbe: cmp r15, rax
    *(bytes<0>*)<sym> = 0x49111d6428a070f5;

    // 0x140abffc1: setb byte ptr [rbp - 5]
    *(uint8_t*)0x7fff001fee2b = 0x0;

    // 0x140abffd1: cmp r15, rax
    *(bytes<0>*)<sym> = 0x49111d6428a070f6;

    // 0x140abffda: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v2834;

    // 0x140abfff0: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v2853;

    // 0x140abfff4: mov qword ptr [rbp - 0x90], rdi
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x7f;
    *(uint8_t*)0x7fff001feda4 = 0xff;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x1f;
    *(uint8_t*)0x7fff001feda1 = 0xf0;
    *(uint64_t*)0x7fff001feda0 = v2849;

    // 0x140ac001c: cmp r15, rsi
    *(bytes<0>*)<sym> = 0xab021b88ef545d62;

    // 0x140ac0028: mov qword ptr [rbp - 0x20], rsi
    *(uint8_t*)0x7fff001fee17 = t337;
    *(uint8_t*)0x7fff001fee16 = t338;
    *(uint8_t*)0x7fff001fee15 = t339;
    *(uint8_t*)0x7fff001fee14 = t340;
    *(uint8_t*)0x7fff001fee13 = t341;
    *(uint8_t*)0x7fff001fee12 = t342;
    *(uint8_t*)0x7fff001fee11 = t343;
    *(uint64_t*)0x7fff001fee10 = v2924;

    // 0x140ac002f: mov qword ptr [rbp - 0x70], rsi
    *(uint8_t*)0x7fff001fedc7 = t344;
    *(uint8_t*)0x7fff001fedc6 = t345;
    *(uint8_t*)0x7fff001fedc5 = t346;
    *(uint8_t*)0x7fff001fedc4 = t347;
    *(uint8_t*)0x7fff001fedc3 = t348;
    *(uint8_t*)0x7fff001fedc2 = t349;
    *(uint8_t*)0x7fff001fedc1 = t350;
    *(uint64_t*)0x7fff001fedc0 = v2937;

    // 0x140ac0039: mov qword ptr [rbp - 0x30], r9
    *(uint64_t*)0x7fff001fee00 = v2922;

    // 0x140ac0075: cmp r15, rax
    *(bytes<0>*)<sym> = 0xc2f8261de16105b5;

    // 0x140ac00ef: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t351;
    *(uint8_t*)0x7fff001fee1e = t352;
    *(uint8_t*)0x7fff001fee1d = t353;
    *(uint8_t*)0x7fff001fee1c = t354;
    *(uint8_t*)0x7fff001fee1b = t355;
    *(uint8_t*)0x7fff001fee1a = t356;
    *(uint8_t*)0x7fff001fee19 = t357;
    *(uint64_t*)0x7fff001fee18 = v3178;

    // 0x140ac0125: mov qword ptr [rbp - 0x50], rbx
    *(uint8_t*)0x7fff001fede7 = t358;
    *(uint8_t*)0x7fff001fede6 = t359;
    *(uint8_t*)0x7fff001fede5 = t360;
    *(uint8_t*)0x7fff001fede4 = t361;
    *(uint8_t*)0x7fff001fede3 = t362;
    *(uint8_t*)0x7fff001fede2 = t363;
    *(uint8_t*)0x7fff001fede1 = t364;
    *(uint64_t*)0x7fff001fede0 = v3165;

    // 0x140ac015b: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t365;
    *(uint8_t*)0x7fff001fedee = t366;
    *(uint8_t*)0x7fff001feded = t367;
    *(uint8_t*)0x7fff001fedec = t368;
    *(uint8_t*)0x7fff001fedeb = t369;
    *(uint8_t*)0x7fff001fedea = t370;
    *(uint8_t*)0x7fff001fede9 = t371;
    *(uint64_t*)0x7fff001fede8 = v3309;

    // 0x140ac019b: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = t372;
    *(uint8_t*)0x7fff001fedf6 = t373;
    *(uint8_t*)0x7fff001fedf5 = t374;
    *(uint8_t*)0x7fff001fedf4 = t375;
    *(uint8_t*)0x7fff001fedf3 = t376;
    *(uint8_t*)0x7fff001fedf2 = t377;
    *(uint8_t*)0x7fff001fedf1 = t378;
    *(uint64_t*)0x7fff001fedf0 = v3387;

    // 0x140ac01d5: mov qword ptr [rbp - 0x38], rsi
    *(uint8_t*)0x7fff001fedff = t379;
    *(uint8_t*)0x7fff001fedfe = t380;
    *(uint8_t*)0x7fff001fedfd = t381;
    *(uint8_t*)0x7fff001fedfc = t382;
    *(uint8_t*)0x7fff001fedfb = t383;
    *(uint8_t*)0x7fff001fedfa = t384;
    *(uint8_t*)0x7fff001fedf9 = t385;
    *(uint64_t*)0x7fff001fedf8 = v3465;

    // 0x140ac01e0: mov byte ptr [rbp - 4], r13b
    *(uint8_t*)0x7fff001fee2c = 0xaa;

    // 0x140ac01f1: cmp rax, rcx
    *(bytes<0>*)<sym> = t386;

    // 0x140ac01f8: mov byte ptr [rbp - 2], r9b
    *(uint8_t*)0x7fff001fee2e = t387;
    *(uint8_t*)0x7fff001fee2e = t387;

    // 0x140ac020c: mov qword ptr [rbp - 0xf0], r8
    *(uint8_t*)0x7fff001fed47 = t388;
    *(uint8_t*)0x7fff001fed46 = t389;
    *(uint8_t*)0x7fff001fed45 = t390;
    *(uint8_t*)0x7fff001fed44 = t391;
    *(uint8_t*)0x7fff001fed43 = t392;
    *(uint8_t*)0x7fff001fed42 = t393;
    *(uint8_t*)0x7fff001fed41 = t394;
    *(uint64_t*)0x7fff001fed40 = v3420;

    // 0x140ac0239: mov qword ptr [rbp - 0xa0], rdi
    *(uint8_t*)0x7fff001fed97 = 0x98;
    *(uint8_t*)0x7fff001fed96 = 0x9e;
    *(uint8_t*)0x7fff001fed95 = 0x97;
    *(uint8_t*)0x7fff001fed94 = 0xd;
    *(uint8_t*)0x7fff001fed93 = 0xf9;
    *(uint8_t*)0x7fff001fed92 = 0xec;
    *(uint8_t*)0x7fff001fed91 = 0xa1;
    *(uint64_t*)0x7fff001fed90 = v3579;

    // 0x140ac0245: mov qword ptr [rbp - 0x88], rdi
    *(uint8_t*)0x7fff001fedaf = t395;
    *(uint8_t*)0x7fff001fedae = t396;
    *(uint8_t*)0x7fff001fedad = t397;
    *(uint8_t*)0x7fff001fedac = t398;
    *(uint8_t*)0x7fff001fedab = t399;
    *(uint8_t*)0x7fff001fedaa = t400;
    *(uint8_t*)0x7fff001feda9 = t401;
    *(uint64_t*)0x7fff001feda8 = v3592;

    // 0x140ac0251: mov qword ptr [rbp - 0x128], rdi
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v3605;

    // 0x140ac025d: mov qword ptr [rbp - 0x130], rdi
    *(uint8_t*)0x7fff001fed07 = t402;
    *(uint8_t*)0x7fff001fed06 = t403;
    *(uint8_t*)0x7fff001fed05 = t404;
    *(uint8_t*)0x7fff001fed04 = t405;
    *(uint8_t*)0x7fff001fed03 = t406;
    *(uint8_t*)0x7fff001fed02 = t407;
    *(uint8_t*)0x7fff001fed01 = t408;
    *(uint64_t*)0x7fff001fed00 = v3618;

    // 0x140ac0269: mov qword ptr [rbp - 0x68], r11
    *(uint64_t*)0x7fff001fedc8 = v3631;

    // 0x140ac0272: mov qword ptr [rbp - 0x138], rdi
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v3644;

    // 0x140ac0281: mov qword ptr [rbp - 0xa8], rdi
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x1;
    *(uint8_t*)0x7fff001fed8b = 0x40;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x3d;
    *(uint64_t*)0x7fff001fed88 = v3657;

    // 0x140ac0290: mov qword ptr [rbp - 0x140], rdi
    *(uint8_t*)0x7fff001fecf7 = t409;
    *(uint8_t*)0x7fff001fecf6 = t410;
    *(uint8_t*)0x7fff001fecf5 = t411;
    *(uint8_t*)0x7fff001fecf4 = t412;
    *(uint8_t*)0x7fff001fecf3 = t413;
    *(uint8_t*)0x7fff001fecf2 = t414;
    *(uint8_t*)0x7fff001fecf1 = t415;
    *(uint64_t*)0x7fff001fecf0 = v3670;

    // 0x140ac029f: mov qword ptr [rbp - 0x150], rdi
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v3683;

    // 0x140ac02a6: mov edi, dword ptr [r12 + 0x120]
    *(bytes<0>*)<sym> = t416;

    // 0x140ac02ae: mov qword ptr [rbp - 0x158], rdi
    *(uint8_t*)0x7fff001fecdf = t417;
    *(uint8_t*)0x7fff001fecde = t418;
    *(uint8_t*)0x7fff001fecdd = t419;
    *(uint8_t*)0x7fff001fecdc = t420;
    *(uint8_t*)0x7fff001fecdb = t313;
    *(uint8_t*)0x7fff001fecda = t314;
    *(uint8_t*)0x7fff001fecd9 = t315;
    *(uint64_t*)0x7fff001fecd8 = v3697;

    // 0x140ac02bd: mov qword ptr [rbp - 0x148], rdi
    *(uint8_t*)0x7fff001fecef = t421;
    *(uint8_t*)0x7fff001fecee = t422;
    *(uint8_t*)0x7fff001feced = t423;
    *(uint8_t*)0x7fff001fecec = t424;
    *(uint8_t*)0x7fff001feceb = t425;
    *(uint8_t*)0x7fff001fecea = t426;
    *(uint8_t*)0x7fff001fece9 = t427;
    *(uint64_t*)0x7fff001fece8 = v3710;

    // 0x140ac02cc: mov qword ptr [rbp - 0x160], rdi
    *(uint8_t*)0x7fff001fecd7 = t428;
    *(uint8_t*)0x7fff001fecd6 = t429;
    *(uint8_t*)0x7fff001fecd5 = t430;
    *(uint8_t*)0x7fff001fecd4 = t431;
    *(uint8_t*)0x7fff001fecd3 = t432;
    *(uint8_t*)0x7fff001fecd2 = t433;
    *(uint8_t*)0x7fff001fecd1 = t434;
    *(uint64_t*)0x7fff001fecd0 = v3723;

    // 0x140ac02d8: mov qword ptr [rbp - 0x80], rdi
    *(uint64_t*)0x7fff001fedb0 = v3736;

    // 0x140ac02e1: mov qword ptr [rbp - 0x78], rdi
    *(uint64_t*)0x7fff001fedb8 = v3749;

    // 0x140ac02ef: mov word ptr [rdi + rdx], cx
    *(uint16_t*)0x7fff001fecc8 = 0x845b;

    // 0x140ac030b: cmp rbx, rax
    *(bytes<0>*)<sym> = t435;

    // 0x140ac0311: mov byte ptr [rbp - 1], bl
    *(uint8_t*)0x7fff001fee2f = t436;
    *(uint8_t*)0x7fff001fee2f = t436;

    // 0x140ac034a: cmp rdi, rax
    *(bytes<0>*)<sym> = t437;

    // 0x140ac0350: mov byte ptr [rbp - 3], al
    *(uint8_t*)0x7fff001fee2d = t438;
    *(uint8_t*)0x7fff001fee2d = t438;

    // 0x140ac0358: movzx eax, al
    *(bytes<0>*)<sym> = t439;
    *(bytes<0>*)<sym> = t440;

    // 0x140ac035b: or eax, r15d
    *(bytes<0>*)<sym> = t441;

    // 0x140ac037f: movzx ecx, dl
    *(bytes<0>*)<sym> = t442;
    *(bytes<0>*)<sym> = t443;

    // 0x140ac03ca: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = t444;
    *(uint8_t*)0x7fff001fed9e = t445;
    *(uint8_t*)0x7fff001fed9d = t446;
    *(uint8_t*)0x7fff001fed9c = t447;
    *(uint8_t*)0x7fff001fed9b = t448;
    *(uint8_t*)0x7fff001fed9a = t449;
    *(uint8_t*)0x7fff001fed99 = t450;
    *(uint64_t*)0x7fff001fed98 = v3990;

    // 0x140ac03de: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = t451;
    *(uint8_t*)0x7fff001fed16 = t452;
    *(uint8_t*)0x7fff001fed15 = t453;
    *(uint8_t*)0x7fff001fed14 = t454;
    *(uint8_t*)0x7fff001fed13 = t455;
    *(uint8_t*)0x7fff001fed12 = t456;
    *(uint8_t*)0x7fff001fed11 = t457;
    *(uint64_t*)0x7fff001fed10 = v4011;

    // 0x140ac03f2: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t458;
    *(uint8_t*)0x7fff001fee26 = t459;
    *(uint8_t*)0x7fff001fee25 = t460;
    *(uint8_t*)0x7fff001fee24 = t461;
    *(uint8_t*)0x7fff001fee23 = t462;
    *(uint8_t*)0x7fff001fee22 = t463;
    *(uint8_t*)0x7fff001fee21 = t464;
    *(uint64_t*)0x7fff001fee20 = v4032;

    // 0x140ac0403: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = t465;
    *(uint8_t*)0x7fff001fed1e = t466;
    *(uint8_t*)0x7fff001fed1d = t467;
    *(uint8_t*)0x7fff001fed1c = t468;
    *(uint8_t*)0x7fff001fed1b = t469;
    *(uint8_t*)0x7fff001fed1a = t470;
    *(uint8_t*)0x7fff001fed19 = t471;
    *(uint64_t*)0x7fff001fed18 = v4053;

    // 0x140ac049e: mov dword ptr [rdx + rax], ecx
    *(uint32_t*)0x7fff001fecc8 = 0x77799bbf;

    // 0x140ac0543: mov qword ptr [rbp - 0x60], rdi
    *(uint64_t*)0x7fff001fedd0 = v4429;

    // 0x140ac0564: mov qword ptr [rbp - 0x108], r9
    *(uint8_t*)0x7fff001fed2f = 0xde;
    *(uint8_t*)0x7fff001fed2e = 0xfc;
    *(uint8_t*)0x7fff001fed2d = 0xf3;
    *(uint8_t*)0x7fff001fed2c = 0xbd;
    *(uint8_t*)0x7fff001fed2b = 0xa8;
    *(uint8_t*)0x7fff001fed2a = 0x17;
    *(uint8_t*)0x7fff001fed29 = 0x5a;
    *(uint64_t*)0x7fff001fed28 = v4450;

    // 0x140ac0578: mov qword ptr [rbp - 0x110], r8
    *(uint8_t*)0x7fff001fed27 = 0x18;
    *(uint8_t*)0x7fff001fed26 = 0xde;
    *(uint8_t*)0x7fff001fed25 = 0x65;
    *(uint8_t*)0x7fff001fed24 = 0x2d;
    *(uint8_t*)0x7fff001fed23 = 0xfa;
    *(uint8_t*)0x7fff001fed22 = 0xca;
    *(uint8_t*)0x7fff001fed21 = 0xc6;
    *(uint64_t*)0x7fff001fed20 = v4487;

    // 0x140ac05d0: mov qword ptr [rbp - 0xb8], rdi
    *(uint8_t*)0x7fff001fed7f = 0x43;
    *(uint8_t*)0x7fff001fed7e = 0x74;
    *(uint8_t*)0x7fff001fed7d = 0x93;
    *(uint8_t*)0x7fff001fed7c = 0x72;
    *(uint8_t*)0x7fff001fed7b = 0xad;
    *(uint8_t*)0x7fff001fed7a = 0x34;
    *(uint8_t*)0x7fff001fed79 = 0xfa;
    *(uint64_t*)0x7fff001fed78 = v4594;

    // 0x140ac060a: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v4651;

    // 0x140ac061a: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v4668;

    // 0x140ac0646: mov qword ptr [rbp - 0x70], rdi
    *(uint8_t*)0x7fff001fedc7 = 0x32;
    *(uint8_t*)0x7fff001fedc6 = 0x43;
    *(uint8_t*)0x7fff001fedc5 = 0xb7;
    *(uint8_t*)0x7fff001fedc4 = 0xd0;
    *(uint8_t*)0x7fff001fedc3 = 0x40;
    *(uint8_t*)0x7fff001fedc2 = 0x49;
    *(uint8_t*)0x7fff001fedc1 = 0x84;
    *(uint64_t*)0x7fff001fedc0 = v4723;

    // 0x140ac064d: mov qword ptr [rbp - 0xc8], r8
    *(uint8_t*)0x7fff001fed6f = 0x32;
    *(uint8_t*)0x7fff001fed6e = 0x43;
    *(uint8_t*)0x7fff001fed6d = 0xb7;
    *(uint8_t*)0x7fff001fed6c = 0xd0;
    *(uint8_t*)0x7fff001fed6b = 0x40;
    *(uint8_t*)0x7fff001fed6a = 0x49;
    *(uint8_t*)0x7fff001fed69 = 0x84;
    *(uint64_t*)0x7fff001fed68 = v4742;

    // 0x140ac0664: cmp r15, r10
    *(bytes<0>*)<sym> = 0xc2f8261de16105b6;

    // 0x140ac066b: mov qword ptr [rbp - 0xd0], rdi
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v4782;

    // 0x140ac067c: mov qword ptr [r10 + rcx], rax
    *(uint8_t*)0x7fff001feccf = t472;
    *(uint8_t*)0x7fff001fecce = t473;
    *(uint8_t*)0x7fff001feccd = t474;
    *(uint8_t*)0x7fff001feccc = t475;
    *(uint8_t*)0x7fff001feccb = t476;
    *(uint8_t*)0x7fff001fecca = t477;
    *(uint8_t*)0x7fff001fecc9 = t478;
    *(uint64_t*)0x7fff001fecc8 = v4701;

    // 0x140ac0730: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x1;
    *(uint8_t*)0x7fff001fed73 = 0x40;
    *(uint8_t*)0x7fff001fed72 = 0x1b;
    *(uint8_t*)0x7fff001fed71 = 0x8;
    *(uint64_t*)0x7fff001fed70 = v5006;

    // 0x140ac077b: mov qword ptr [rbp - 0xf8], r12
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x7f;
    *(uint8_t*)0x7fff001fed3c = 0xff;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x1f;
    *(uint8_t*)0x7fff001fed39 = 0xee;
    *(uint64_t*)0x7fff001fed38 = v2673;

    // 0x140ac0815: mov qword ptr [rbp - 0x100], r8
    *(uint8_t*)0x7fff001fed37 = 0x33;
    *(uint8_t*)0x7fff001fed36 = 0xb5;
    *(uint8_t*)0x7fff001fed35 = 0xb8;
    *(uint8_t*)0x7fff001fed34 = 0x2a;
    *(uint8_t*)0x7fff001fed33 = 0x2c;
    *(uint8_t*)0x7fff001fed32 = 0x54;
    *(uint8_t*)0x7fff001fed31 = 0x75;
    *(uint64_t*)0x7fff001fed30 = v5274;

    // 0x140ac086a: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x79a6efeb7b3ac9ab;

    // 0x140ac087a: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v5390;

    // 0x140ac0912: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = t479;
    *(uint8_t*)0x7fff001fed4e = t480;
    *(uint8_t*)0x7fff001fed4d = t481;
    *(uint8_t*)0x7fff001fed4c = t482;
    *(uint8_t*)0x7fff001fed4b = t483;
    *(uint8_t*)0x7fff001fed4a = t484;
    *(uint8_t*)0x7fff001fed49 = t485;
    *(uint64_t*)0x7fff001fed48 = v5563;

    // 0x140ac0933: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = t486;
    *(uint8_t*)0x7fff001fed56 = t487;
    *(uint8_t*)0x7fff001fed55 = t488;
    *(uint8_t*)0x7fff001fed54 = t489;
    *(uint8_t*)0x7fff001fed53 = t490;
    *(uint8_t*)0x7fff001fed52 = t491;
    *(uint8_t*)0x7fff001fed51 = t492;
    *(uint64_t*)0x7fff001fed50 = v5603;

    // 0x140ac0979: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = t493;
    *(uint8_t*)0x7fff001fed5e = t494;
    *(uint8_t*)0x7fff001fed5d = t495;
    *(uint8_t*)0x7fff001fed5c = t496;
    *(uint8_t*)0x7fff001fed5b = t497;
    *(uint8_t*)0x7fff001fed5a = t498;
    *(uint8_t*)0x7fff001fed59 = t499;
    *(uint64_t*)0x7fff001fed58 = v5683;

    // 0x140ac098d: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v5711;

    // 0x140ac09ea: mov qword ptr [rcx + r9], rbx
    *(uint8_t*)0x7fff001feccf = 0x32;
    *(uint8_t*)0x7fff001fecce = 0x43;
    *(uint8_t*)0x7fff001feccd = 0xb7;
    *(uint8_t*)0x7fff001feccc = 0xd0;
    *(uint8_t*)0x7fff001feccb = 0x40;
    *(uint8_t*)0x7fff001fecca = 0x49;
    *(uint8_t*)0x7fff001fecc9 = 0x84;
    *(uint64_t*)0x7fff001fecc8 = v5812;

    // 0x140ac09ee: and r8d, edx
    *(bytes<0>*)<sym> = t500;

    // 0x140ac0a15: mov qword ptr [rbp - 0x60], r8
    *(uint8_t*)0x7fff001fedd7 = t501;
    *(uint8_t*)0x7fff001fedd6 = t502;
    *(uint8_t*)0x7fff001fedd5 = t503;
    *(uint8_t*)0x7fff001fedd4 = t504;
    *(uint8_t*)0x7fff001fedd3 = t505;
    *(uint8_t*)0x7fff001fedd2 = t506;
    *(uint8_t*)0x7fff001fedd1 = t507;
    *(uint64_t*)0x7fff001fedd0 = v5826;

    // 0x140ac0a40: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5932;

    // 0x140ac0aa8: mov qword ptr [rcx + rsi], r12
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x1b;
    *(uint8_t*)0x7fff001ff009 = 0x8;
    *(uint64_t*)0x7fff001ff008 = v6017;

    // 0x140ac0aff: mov qword ptr [rbp - 0x40], rbx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v6030;

    // 0x140ac0b20: movzx esi, cl
    *(bytes<0>*)<sym> = t508;
    *(bytes<0>*)<sym> = t509;

    // 0x140ac0b74: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v6219;

    // 0x140ac0b7b: mov qword ptr [rbp - 0x48], rsi
    *(uint8_t*)0x7fff001fedef = t510;
    *(uint8_t*)0x7fff001fedee = t511;
    *(uint8_t*)0x7fff001feded = t512;
    *(uint8_t*)0x7fff001fedec = t513;
    *(uint8_t*)0x7fff001fedeb = t514;
    *(uint8_t*)0x7fff001fedea = t515;
    *(uint8_t*)0x7fff001fede9 = t516;
    *(uint64_t*)0x7fff001fede8 = v6307;

    // 0x140ac0b8e: mov qword ptr [rbp - 0x38], r10
    *(uint8_t*)0x7fff001fedff = t517;
    *(uint8_t*)0x7fff001fedfe = t518;
    *(uint8_t*)0x7fff001fedfd = t519;
    *(uint8_t*)0x7fff001fedfc = t520;
    *(uint8_t*)0x7fff001fedfb = t521;
    *(uint8_t*)0x7fff001fedfa = t522;
    *(uint8_t*)0x7fff001fedf9 = t523;
    *(uint64_t*)0x7fff001fedf8 = v6336;

    // 0x140ac0bb8: mov qword ptr [rbp - 0x30], r8
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v6368;

    // 0x140ac0be0: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = t524;
    *(uint8_t*)0x7fff001fedae = t525;
    *(uint8_t*)0x7fff001fedad = t526;
    *(uint8_t*)0x7fff001fedac = t527;
    *(uint8_t*)0x7fff001fedab = t528;
    *(uint8_t*)0x7fff001fedaa = t529;
    *(uint8_t*)0x7fff001feda9 = t530;
    *(uint64_t*)0x7fff001feda8 = v6466;

    // 0x140ac0c00: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6495;

    // 0x140ac0c7d: mov qword ptr [rbp - 0x50], r11
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v6244;

    // 0x140ac0ca8: mov qword ptr [rbp - 0xb0], rsi
    *(uint8_t*)0x7fff001fed87 = 0x6c;
    *(uint8_t*)0x7fff001fed86 = 0x70;
    *(uint8_t*)0x7fff001fed85 = 0x6d;
    *(uint8_t*)0x7fff001fed84 = 0xe7;
    *(uint8_t*)0x7fff001fed83 = 0xb2;
    *(uint8_t*)0x7fff001fed82 = 0x78;
    *(uint8_t*)0x7fff001fed81 = 0x9b;
    *(uint64_t*)0x7fff001fed80 = v6605;

    // 0x140ac0d1b: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v6851;

    // 0x140ac0e1c: mov qword ptr [r11], r9
    *(uint8_t*)0x7fff001fee47 = t531;
    *(uint8_t*)0x7fff001fee46 = t532;
    *(uint8_t*)0x7fff001fee45 = t533;
    *(uint8_t*)0x7fff001fee44 = t534;
    *(uint8_t*)0x7fff001fee43 = t535;
    *(uint8_t*)0x7fff001fee42 = t536;
    *(uint8_t*)0x7fff001fee41 = t537;
    *(uint64_t*)0x7fff001fee40 = v7160;

    // 0x140ac0e26: mov qword ptr [r11 + 8], r9
    *(uint8_t*)0x7fff001fee4f = t538;
    *(uint8_t*)0x7fff001fee4e = t539;
    *(uint8_t*)0x7fff001fee4d = t540;
    *(uint8_t*)0x7fff001fee4c = t541;
    *(uint8_t*)0x7fff001fee4b = t542;
    *(uint8_t*)0x7fff001fee4a = t543;
    *(uint8_t*)0x7fff001fee49 = t544;
    *(uint64_t*)0x7fff001fee48 = v7173;

    // 0x140ac0e2a: mov qword ptr [r11 + 0x18], r12
    *(uint8_t*)0x7fff001fee5f = 0x0;
    *(uint8_t*)0x7fff001fee5e = 0x0;
    *(uint8_t*)0x7fff001fee5d = 0x0;
    *(uint8_t*)0x7fff001fee5c = 0x0;
    *(uint8_t*)0x7fff001fee5b = 0x0;
    *(uint8_t*)0x7fff001fee5a = 0x0;
    *(uint8_t*)0x7fff001fee59 = 0x0;
    *(uint64_t*)0x7fff001fee58 = v6521;

    // 0x140ac0e32: mov qword ptr [r11 + 0x10], r9
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x0;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x0;
    *(uint64_t*)0x7fff001fee50 = v7197;

    // 0x140ac0e36: mov qword ptr [r11 + 0x30], r15
    *(uint8_t*)0x7fff001fee77 = t545;
    *(uint8_t*)0x7fff001fee76 = t546;
    *(uint8_t*)0x7fff001fee75 = t547;
    *(uint8_t*)0x7fff001fee74 = t548;
    *(uint8_t*)0x7fff001fee73 = t549;
    *(uint8_t*)0x7fff001fee72 = t550;
    *(uint8_t*)0x7fff001fee71 = t551;
    *(uint64_t*)0x7fff001fee70 = v6704;

    // 0x140ac0e3a: mov qword ptr [r11 + 0x50], rsi
    *(uint8_t*)0x7fff001fee97 = t552;
    *(uint8_t*)0x7fff001fee96 = t553;
    *(uint8_t*)0x7fff001fee95 = t554;
    *(uint8_t*)0x7fff001fee94 = t555;
    *(uint8_t*)0x7fff001fee93 = t556;
    *(uint8_t*)0x7fff001fee92 = t557;
    *(uint8_t*)0x7fff001fee91 = t558;
    *(uint64_t*)0x7fff001fee90 = v6833;

    // 0x140ac0e3e: mov qword ptr [r11 + 0x60], r8
    *(uint8_t*)0x7fff001feea7 = 0x0;
    *(uint8_t*)0x7fff001feea6 = 0x0;
    *(uint8_t*)0x7fff001feea5 = 0x0;
    *(uint8_t*)0x7fff001feea4 = 0x0;
    *(uint8_t*)0x7fff001feea3 = 0x0;
    *(uint8_t*)0x7fff001feea2 = 0x0;
    *(uint8_t*)0x7fff001feea1 = 0x0;
    *(uint64_t*)0x7fff001feea0 = v6877;

    // 0x140ac0e46: mov qword ptr [r11 + 0x58], rsi
    *(uint8_t*)0x7fff001fee9f = 0x0;
    *(uint8_t*)0x7fff001fee9e = 0x0;
    *(uint8_t*)0x7fff001fee9d = 0x0;
    *(uint8_t*)0x7fff001fee9c = 0x0;
    *(uint8_t*)0x7fff001fee9b = 0x0;
    *(uint8_t*)0x7fff001fee9a = 0x0;
    *(uint8_t*)0x7fff001fee99 = 0x0;
    *(uint64_t*)0x7fff001fee98 = v7243;

    // 0x140ac0e4a: mov qword ptr [r11 + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t559;
    *(uint8_t*)0x7fff001fef2e = t560;
    *(uint8_t*)0x7fff001fef2d = t561;
    *(uint8_t*)0x7fff001fef2c = t562;
    *(uint8_t*)0x7fff001fef2b = t563;
    *(uint8_t*)0x7fff001fef2a = t564;
    *(uint8_t*)0x7fff001fef29 = t565;
    *(uint64_t*)0x7fff001fef28 = v7021;

    // 0x140ac0e51: mov qword ptr [r11 + 0xf0], r10
    *(uint8_t*)0x7fff001fef37 = t566;
    *(uint8_t*)0x7fff001fef36 = t567;
    *(uint8_t*)0x7fff001fef35 = t568;
    *(uint8_t*)0x7fff001fef34 = t569;
    *(uint8_t*)0x7fff001fef33 = t570;
    *(uint8_t*)0x7fff001fef32 = t571;
    *(uint8_t*)0x7fff001fef31 = t572;
    *(uint64_t*)0x7fff001fef30 = v7113;

    // 0x140ac0e6a: movzx eax, al
    *(bytes<0>*)<sym> = t573;
    *(bytes<0>*)<sym> = t574;

    // 0x140ac0e7a: mov qword ptr [r11 + 0x158], rbx
    *(uint8_t*)0x7fff001fef9f = t575;
    *(uint8_t*)0x7fff001fef9e = t576;
    *(uint8_t*)0x7fff001fef9d = t577;
    *(uint8_t*)0x7fff001fef9c = t578;
    *(uint8_t*)0x7fff001fef9b = t579;
    *(uint8_t*)0x7fff001fef9a = t580;
    *(uint8_t*)0x7fff001fef99 = t581;
    *(uint64_t*)0x7fff001fef98 = v7322;

    // 0x140ac0efc: mov qword ptr [r11 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t582;
    *(uint8_t*)0x7fff001fefb6 = t583;
    *(uint8_t*)0x7fff001fefb5 = t584;
    *(uint8_t*)0x7fff001fefb4 = t585;
    *(uint8_t*)0x7fff001fefb3 = t586;
    *(uint8_t*)0x7fff001fefb2 = t587;
    *(uint8_t*)0x7fff001fefb1 = t588;
    *(uint64_t*)0x7fff001fefb0 = v7468;

    // 0x140ac0f4e: mov qword ptr [r11 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = 0x6c;
    *(uint8_t*)0x7fff001fefde = 0x42;
    *(uint8_t*)0x7fff001fefdd = 0x99;
    *(uint8_t*)0x7fff001fefdc = 0x61;
    *(uint8_t*)0x7fff001fefdb = 0x49;
    *(uint8_t*)0x7fff001fefda = 0x8d;
    *(uint8_t*)0x7fff001fefd9 = 0xd3;
    *(uint64_t*)0x7fff001fefd8 = v7559;

    // 0x1403b38a8: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3b;
    *(uint8_t*)0x7fff001fee39 = 0x38;
    *(uint64_t*)0x7fff001fee38 = 0x1403b38ad;

    // 0x1403b38b5: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3b;
    *(uint8_t*)0x7fff001feff9 = 0x38;
    *(uint64_t*)0x7fff001feff8 = 0x1403b38b9;

    // 0x1401b087e: push rsi
    *(uint8_t*)0x7fff001feff7 = t589;
    *(uint8_t*)0x7fff001feff6 = t590;
    *(uint8_t*)0x7fff001feff5 = t591;
    *(uint8_t*)0x7fff001feff4 = t592;
    *(uint8_t*)0x7fff001feff3 = t593;
    *(uint8_t*)0x7fff001feff2 = t594;
    *(uint8_t*)0x7fff001feff1 = t595;
    *(uint64_t*)0x7fff001feff0 = v7806;

    // 0x1401b087f: push rdi
    *(uint8_t*)0x7fff001fefef = t596;
    *(uint8_t*)0x7fff001fefee = t597;
    *(uint8_t*)0x7fff001fefed = t598;
    *(uint8_t*)0x7fff001fefec = t599;
    *(uint8_t*)0x7fff001fefeb = t600;
    *(uint8_t*)0x7fff001fefea = t601;
    *(uint8_t*)0x7fff001fefe9 = t602;
    *(uint64_t*)0x7fff001fefe8 = v7838;

    // 0x1401b0880: push rbx
    *(uint8_t*)0x7fff001fefe7 = t603;
    *(uint8_t*)0x7fff001fefe6 = t604;
    *(uint8_t*)0x7fff001fefe5 = t605;
    *(uint8_t*)0x7fff001fefe4 = t606;
    *(uint8_t*)0x7fff001fefe3 = t607;
    *(uint8_t*)0x7fff001fefe2 = t608;
    *(uint8_t*)0x7fff001fefe1 = t609;
    *(uint64_t*)0x7fff001fefe0 = v7836;

    // 0x1401b090a: call r9
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x1;
    *(uint8_t*)0x7fff001fefbb = 0x40;
    *(uint8_t*)0x7fff001fefba = 0x1b;
    *(uint8_t*)0x7fff001fefb9 = 0x9;
    *(uint64_t*)0x7fff001fefb8 = 0x1401b090d;

    // 0x8f704458a60cdb32: add byte ptr [rax], al
    *(uint8_t*)0x0 = t610;
    *(uint8_t*)0x0 = t610;

    // 0x8f704458a60cdb34: add byte ptr [rax], al
    *(uint8_t*)0x0 = t611;
    *(uint8_t*)0x0 = t611;

    // 0x8f704458a60cdb36: add byte ptr [rax], al
    *(uint8_t*)0x0 = t612;
    *(uint8_t*)0x0 = t612;

    // 0x8f704458a60cdb38: add byte ptr [rax], al
    *(uint8_t*)0x0 = t613;
    *(uint8_t*)0x0 = t613;

    // 0x8f704458a60cdb3a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t614;
    *(uint8_t*)0x0 = t614;

    // 0x8f704458a60cdb3c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t615;
    *(uint8_t*)0x0 = t615;

    // 0x8f704458a60cdb3e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t616;
    *(uint8_t*)0x0 = t616;

    // 0x8f704458a60cdb40: add byte ptr [rax], al
    *(uint8_t*)0x0 = t617;
    *(uint8_t*)0x0 = t617;

    // 0x8f704458a60cdb42: add byte ptr [rax], al
    *(uint8_t*)0x0 = t618;
    *(uint8_t*)0x0 = t618;

    // 0x8f704458a60cdb44: add byte ptr [rax], al
    *(uint8_t*)0x0 = t619;
    *(uint8_t*)0x0 = t619;

    // 0x8f704458a60cdb46: add byte ptr [rax], al
    *(uint8_t*)0x0 = t620;
    *(uint8_t*)0x0 = t620;

    // 0x8f704458a60cdb48: add byte ptr [rax], al
    *(uint8_t*)0x0 = t621;
    *(uint8_t*)0x0 = t621;

    // 0x8f704458a60cdb4a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t622;
    *(uint8_t*)0x0 = t622;

    // 0x8f704458a60cdb4c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t623;
    *(uint8_t*)0x0 = t623;

    // 0x8f704458a60cdb4e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t624;
    *(uint8_t*)0x0 = t624;

    // 0x8f704458a60cdb50: add byte ptr [rax], al
    *(uint8_t*)0x0 = t625;
    *(uint8_t*)0x0 = t625;

    // 0x8f704458a60cdb52: add byte ptr [rax], al
    *(uint8_t*)0x0 = t626;
    *(uint8_t*)0x0 = t626;

    // 0x8f704458a60cdb54: add byte ptr [rax], al
    *(uint8_t*)0x0 = t627;
    *(uint8_t*)0x0 = t627;

    // 0x8f704458a60cdb56: add byte ptr [rax], al
    *(uint8_t*)0x0 = t628;
    *(uint8_t*)0x0 = t628;

    // 0x8f704458a60cdb58: add byte ptr [rax], al
    *(uint8_t*)0x0 = t629;
    *(uint8_t*)0x0 = t629;

    // 0x8f704458a60cdb5a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t630;
    *(uint8_t*)0x0 = t630;

    // 0x8f704458a60cdb5c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t631;
    *(uint8_t*)0x0 = t631;

    // 0x8f704458a60cdb5e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t632;
    *(uint8_t*)0x0 = t632;

    // 0x8f704458a60cdb60: add byte ptr [rax], al
    *(uint8_t*)0x0 = t633;
    *(uint8_t*)0x0 = t633;

    // 0x8f704458a60cdb62: add byte ptr [rax], al
    *(uint8_t*)0x0 = t634;
    *(uint8_t*)0x0 = t634;

    // 0x8f704458a60cdb64: add byte ptr [rax], al
    *(uint8_t*)0x0 = t635;
    *(uint8_t*)0x0 = t635;

    // 0x8f704458a60cdb66: add byte ptr [rax], al
    *(uint8_t*)0x0 = t636;
    *(uint8_t*)0x0 = t636;

    // 0x8f704458a60cdb68: add byte ptr [rax], al
    *(uint8_t*)0x0 = t637;
    *(uint8_t*)0x0 = t637;

    // 0x8f704458a60cdb6a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t638;
    *(uint8_t*)0x0 = t638;

    // 0x8f704458a60cdb6c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t639;
    *(uint8_t*)0x0 = t639;

    // 0x8f704458a60cdb6e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t640;
    *(uint8_t*)0x0 = t640;

    // 0x8f704458a60cdb70: add byte ptr [rax], al
    *(uint8_t*)0x0 = t641;
    *(uint8_t*)0x0 = t641;

    // 0x8f704458a60cdb72: add byte ptr [rax], al
    *(uint8_t*)0x0 = t642;
    *(uint8_t*)0x0 = t642;

    // 0x8f704458a60cdb74: add byte ptr [rax], al
    *(uint8_t*)0x0 = t643;
    *(uint8_t*)0x0 = t643;

    // 0x8f704458a60cdb76: add byte ptr [rax], al
    *(uint8_t*)0x0 = t644;
    *(uint8_t*)0x0 = t644;

    // 0x8f704458a60cdb78: add byte ptr [rax], al
    *(uint8_t*)0x0 = t645;
    *(uint8_t*)0x0 = t645;

    // 0x8f704458a60cdb7a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t646;
    *(uint8_t*)0x0 = t646;

    // 0x8f704458a60cdb7c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t647;
    *(uint8_t*)0x0 = t647;

    // 0x8f704458a60cdb7e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t648;
    *(uint8_t*)0x0 = t648;

    // 0x8f704458a60cdb80: add byte ptr [rax], al
    *(uint8_t*)0x0 = t649;
    *(uint8_t*)0x0 = t649;

    // 0x8f704458a60cdb82: add byte ptr [rax], al
    *(uint8_t*)0x0 = t650;
    *(uint8_t*)0x0 = t650;

    // 0x8f704458a60cdb84: add byte ptr [rax], al
    *(uint8_t*)0x0 = t651;
    *(uint8_t*)0x0 = t651;

    // 0x8f704458a60cdb86: add byte ptr [rax], al
    *(uint8_t*)0x0 = t652;
    *(uint8_t*)0x0 = t652;
```
