# Devirtualized pseudocode — chain driver_14040bfb6

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14040bfb6` |
| seed | `0xa7db26e483973e` |
| insns_emulated | `3653` |
| expected_insns | `953` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x32d9e8de9b335440` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 922 |
| raw mem_writes | 6467 |
| stmts after lifting | 2259 |
| constant-only writes before fold | 1166 |
| constant-only writes after fold  | 1166 |
| byte-stores coalesced | 124 |
| stmts killed by DCE | 625 |
| CSE duplicate RHS avoided | 52 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.40 |

## Final register state (meta.final_regs)

```
   rax = 0x32d9e8de9b333fe2
   rcx = 0xa20f45fab90c68d8
   rdx = 0x8868ce2d8b3b10e5
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x32d9e8de9b335442
```

## CSE common sub-expressions

```
    t1 = (v3023 ^ v3021)
    t2 = (v3025 * v3021)
    t3 = (v3036 >> 0x3c)
    t4 = (v3045 >> 0x20)
    t5 = (v3047 >> (zext<64>(extract<7:0>(v3038)) & 0x3f))
    t6 = (v3054 ^ v3032)
    t7 = (v3061 * v3021)
    t8 = (v3074 ^ v3072)
    t9 = (v3076 * v3072)
   t10 = (v3087 >> 0x3c)
   t11 = (v3096 >> 0x20)
   t12 = (v3098 >> (zext<64>(extract<7:0>(v3089)) & 0x3f))
   t13 = (v3105 ^ v3083)
   t14 = (v3112 * v3072)
   t15 = (v3068 ^ v3119)
   t16 = (v3132 ^ v3130)
   t17 = (v3134 * v3130)
   t18 = (v3145 >> 0x3c)
   t19 = (v3154 >> 0x20)
   t20 = (v3156 >> (zext<64>(extract<7:0>(v3147)) & 0x3f))
   t21 = (v3170 ^ v3123)
   t22 = (v3163 ^ v3141)
   t23 = (v3179 * v3130)
   t24 = (v3186 ^ v3119)
   t25 = (v3208 ^ v3190)
   t26 = (v3210 | v3172)
   t27 = (v3226 ^ v3224)
   t28 = (v3228 * v3224)
   t29 = (v3239 >> 0x3c)
   t30 = (v3248 >> 0x20)
   t31 = (v3250 >> (zext<64>(extract<7:0>(v3241)) & 0x3f))
   t32 = (v3257 ^ v3235)
   t33 = (v3264 * v3224)
   t34 = (v3271 ^ v3119)
   t35 = (v3282 ^ v3275)
   t36 = (v3284 | v3217)
   t37 = concat(0x0, ((v3303 == 1) ? 0x1 : 0x0))
   t38 = (v3309 ^ v3307)
   t39 = (v3311 * v3307)
   t40 = (v3322 >> 0x3c)
   t41 = (v3331 >> 0x20)
   t42 = (v3333 >> (zext<64>(extract<7:0>(v3324)) & 0x3f))
   t43 = (v3340 ^ v3318)
   t44 = (v3369 ^ v3354)
   t45 = (v3371 * v3354)
   t46 = (v3382 >> 0x3c)
   t47 = (v3391 >> 0x20)
   t48 = (v3393 >> (zext<64>(extract<7:0>(v3384)) & 0x3f))
   t49 = (v3347 * v3307)
   t50 = (v3400 ^ v3378)
   t51 = (v3411 * v3354)
   t52 = (v3407 ^ v3418)
   t53 = (v3431 ^ v3429)
   t54 = (v3433 * v3429)
   t55 = (v3444 >> 0x3c)
   t56 = (v3453 >> 0x20)
   t57 = (v3455 >> (zext<64>(extract<7:0>(v3446)) & 0x3f))
   t58 = (v3469 ^ v3422)
   t59 = (v3462 ^ v3440)
   t60 = (v3478 * v3429)
   t61 = (v3485 ^ v3418)
   t62 = (v3496 ^ v3489)
   t63 = (v3498 | v3471)
   t64 = (v3514 ^ v3512)
   t65 = (v3516 * v3512)
   t66 = (v3527 >> 0x3c)
   t67 = (v3536 >> 0x20)
   t68 = (v3538 >> (zext<64>(extract<7:0>(v3529)) & 0x3f))
   t69 = (v3545 ^ v3523)
   t70 = (v3552 * v3512)
   t71 = (v3559 ^ v3418)
   t72 = (v3570 ^ v3563)
   t73 = zext<?>(v3579)
   t74 = (v3572 | v3505)
   t75 = concat(0x0, ((v3634 == 1) ? 0x1 : 0x0))
   t76 = zext<?>(v3825)
   t77 = (v4016 | v3826)
   t78 = (v4032 | v4023)
   t79 = (v4057 * v4039)
   t80 = (v4063 + v4059)
   t81 = (v4065 * v2055)
   t82 = (v4874 ^ v4872)
   t83 = (v4876 * v4872)
   t84 = (v4887 >> 0x3c)
   t85 = (v4896 >> 0x20)
   t86 = (v4898 >> (zext<64>(extract<7:0>(v4889)) & 0x3f))
   t87 = (v4905 ^ v4883)
   t88 = (v4912 * v4872)
   t89 = (v4919 ^ v3119)
   t90 = (v4923 - v4968)
   t91 = (v4984 + v4976)
   t92 = (v4996 ^ v4994)
   t93 = (v4998 * v4994)
   t94 = (v5009 >> 0x3c)
   t95 = (v5018 >> 0x20)
   t96 = (v5020 >> (zext<64>(extract<7:0>(v5011)) & 0x3f))
   t97 = (v4986 * v5034)
   t98 = (v5036 + v4968)
   t99 = (v5027 ^ v5005)
  t100 = (v5048 * v4994)
  t101 = (v5055 ^ v3418)
  t102 = (v5077 - v5040)
  t103 = (v5104 - v5040)
  t104 = (v5106 - v5100)
  t105 = (v5160 + v5114)
  t106 = (v5162 * v3826)
  t107 = (v5100 + v5199)
  t108 = (v5203 + v5040)
  t109 = (v5213 - v5040)
  t110 = (v5215 - v5100)
  t111 = (v5223 - v5199)
  t112 = (v5239 - v5205)
  t113 = (v5261 + v5253)
  t114 = (v5205 + v4090)
  t115 = (v5287 + v5279)
  t116 = (v5345 | v4955)
  t117 = (v5347 * v5326)
  t118 = zext<?>(v5369)
  t119 = zext<?>(v5372)
  t120 = zext<?>(v5380)
  t121 = zext<?>(v5391)
  t122 = zext<?>(v5396)
  t123 = zext<?>(v5404)
  t124 = zext<?>(v5413)
  t125 = zext<?>(v5422)
  t126 = zext<?>(v5431)
  t127 = (v5439 >> 0x19)
  t128 = (v5448 >> 0x18)
  t129 = zext<?>(v5457)
  t130 = concat(0x0, ((v5474 == 1) ? 0x1 : 0x0))
  t131 = concat(0x0, (((~(v5491) & ~(v5495)) == 1) ? 0x1 : 0x0))
  t132 = zext<?>(v5499)
  t133 = zext<?>(v5510)
  t134 = zext<?>(v5515)
  t135 = zext<?>(v5524)
  t136 = (v5525 << 0x19)
  t137 = (v5432 | v5535)
  t138 = zext<?>(v5549)
  t139 = zext<?>(v5557)
  t140 = (v5565 >> 0x32)
  t141 = (v2935 >> 0x31)
  t142 = zext<?>(v5581)
  t143 = concat(0x0, ((v5601 == 1) ? 0x1 : 0x0))
  t144 = zext<?>(v5605)
  t145 = concat(0x0, ((v5622 == 1) ? 0x1 : 0x0))
  t146 = zext<?>(v5630)
  t147 = concat(0x0, (((~(v5647) & ~(v5651)) == 1) ? 0x1 : 0x0))
  t148 = zext<?>(v5655)
  t149 = zext<?>(v5664)
  t150 = concat(0x0, ((v5685 == 1) ? 0x1 : 0x0))
  t151 = zext<?>(v5689)
  t152 = zext<?>(v5697)
  t153 = zext<?>(v5705)
  t154 = zext<?>(v5714)
  t155 = zext<?>(v5723)
  t156 = zext<?>(v5732)
  t157 = (v5733 << 0x32)
  t158 = (v5542 & v5748)
  t159 = (v5750 | v5741)
  t160 = (v5764 * v5757)
  t161 = (v5757 - v5770)
  t162 = (v5766 - v5770)
  t163 = (v5792 - v5770)
  t164 = (v5770 + v5780)
  t165 = (v5784 - v5780)
  t166 = (v5794 - v5780)
  t167 = (v5780 + v5365)
  t168 = (v5834 - v5826)
  t169 = (v5810 * v3826)
  t170 = (v5802 + v5844)
  t171 = (v5818 - v5844)
  t172 = (v5836 - v5844)
  t173 = (v6033 - v6014)
  t174 = (v6035 + v6043)
  t175 = (v6064 * v6045)
  t176 = (v6619 + v6066)
  t177 = (v6640 - v6621)
  t178 = (v6642 + v6612)
  t179 = (v6652 + v6642)
  t180 = (v6724 - v6722)
  t181 = (v6734 * v6726)
  t182 = (v6722 + v6736)
  t183 = (v6714 - v6742)
  t184 = (v6761 + v6697)
  t185 = (v6798 - v6769)
  t186 = (v6802 - v6792)
  t187 = (v6818 + v6810)
  t188 = (v6736 + v6792)
  t189 = (v6740 - v6828)
  t190 = (v6915 + v5059)
  t191 = (v6923 * v6939)
  t192 = (v6931 - v6941)
  t193 = (v6953 + v6945)
  t194 = (v7004 * v3580)
  t195 = (v6994 - v7012)
  t196 = (v7035 + v7027)
  t197 = (v7027 - v7045)
  t198 = (v7057 + v7049)
  t199 = (v7059 * v6939)
  t200 = (v7049 - v7067)
  t201 = (v7079 + v7071)
  t202 = (v7103 + v7095)
  t203 = (v6820 * v6939)
  t204 = -(v6742)
  t205 = (v7119 - v6792)
  t206 = (v7127 - v7113)
  t207 = (v7169 - v7113)
  t208 = (v7241 - v6066)
  t209 = (v7257 - v7253)
  t210 = (v7243 - v7253)
  t211 = (v7253 + v6621)
  t212 = (v7259 * v6939)
  t213 = (v7267 - v7283)
  t214 = (v7275 + v7283)
  t215 = (v7303 + v7295)
  t216 = (v7338 | v3580)
  t217 = (v7340 * v7351)
  t218 = (v7363 * v7361)
  t219 = (v7365 + v7353)
  t220 = (v7357 * v7347)
  t221 = (v7383 + v7377)
  t222 = (v7387 + v7377)
  t223 = (v7391 * v6939)
  t224 = (v7369 + v7407)
  t225 = (v7399 - v7407)
  t226 = (v7450 * v4039)
  t227 = (v7456 + v7452)
  t228 = (v7496 - v7494)
  t229 = (v7498 + v6690)
  t230 = (v7520 - v7494)
  t231 = (v7524 - v7514)
  t232 = (v7542 + v7532)
  t233 = (v7544 * v6939)
  t234 = (v7552 + v7540)
  t235 = (v7494 + v7556)
  t236 = -(v7556)
  t237 = (v6792 + v6742)
  t238 = (v7603 + v7113)
  t239 = (v6941 + v6869)
  t240 = (v7654 + v7646)
  t241 = (v7718 + v7012)
  t242 = (v7726 + v7045)
  t243 = (v7734 + v7067)
  t244 = (v7766 + v7758)
  t245 = (v7768 + v5303)
  t246 = (v7954 * v7952)
  t247 = (v7960 >> 0x20)
  t248 = (v7969 >> 0x3c)
  t249 = (v7962 >> (zext<64>(extract<7:0>(v7971)) & 0x3f))
  t250 = (v7978 ^ v7956)
  t251 = (v7985 * v7952)
  t252 = (v7992 ^ v7948)
  t253 = (v8016 * v7996)
  t254 = (v8022 ^ v7948)
  t255 = (v8024 ^ v8018)
  t256 = (v7996 * v7950)
  t257 = (v8042 - v8038)
  t258 = extract<63:56>(v2048)
  t259 = extract<55:48>(v2048)
  t260 = extract<47:40>(v2048)
  t261 = extract<39:32>(v2048)
  t262 = extract<31:24>(v2048)
  t263 = extract<23:16>(v2048)
  t264 = extract<15:8>(v2048)
  t265 = extract<63:56>(v2050)
  t266 = extract<55:48>(v2050)
  t267 = extract<47:40>(v2050)
  t268 = extract<39:32>(v2050)
  t269 = extract<31:24>(v2050)
  t270 = extract<23:16>(v2050)
  t271 = extract<15:8>(v2050)
  t272 = extract<63:56>(v2054)
  t273 = extract<55:48>(v2054)
  t274 = extract<47:40>(v2054)
  t275 = extract<39:32>(v2054)
  t276 = extract<31:24>(v2054)
  t277 = extract<23:16>(v2054)
  t278 = extract<15:8>(v2054)
  t279 = extract<63:56>(v2058)
  t280 = extract<55:48>(v2058)
  t281 = extract<47:40>(v2058)
  t282 = extract<39:32>(v2058)
  t283 = extract<31:24>(v2058)
  t284 = extract<23:16>(v2058)
  t285 = extract<15:8>(v2058)
  t286 = extract<63:56>(v2056)
  t287 = extract<55:48>(v2056)
  t288 = extract<47:40>(v2056)
  t289 = extract<39:32>(v2056)
  t290 = extract<31:24>(v2056)
  t291 = extract<23:16>(v2056)
  t292 = extract<15:8>(v2056)
  t293 = extract<63:56>(v2051)
  t294 = extract<55:48>(v2051)
  t295 = extract<47:40>(v2051)
  t296 = extract<39:32>(v2051)
  t297 = extract<31:24>(v2051)
  t298 = extract<23:16>(v2051)
  t299 = extract<15:8>(v2051)
  t300 = extract<63:56>(v2053)
  t301 = extract<55:48>(v2053)
  t302 = extract<47:40>(v2053)
  t303 = extract<39:32>(v2053)
  t304 = extract<31:24>(v2053)
  t305 = extract<23:16>(v2053)
  t306 = extract<15:8>(v2053)
  t307 = extract<63:56>(v2055)
  t308 = extract<55:48>(v2055)
  t309 = extract<47:40>(v2055)
  t310 = extract<39:32>(v2055)
  t311 = extract<31:24>(v2055)
  t312 = extract<23:16>(v2055)
  t313 = extract<15:8>(v2055)
  t314 = extract<63:56>(v2057)
  t315 = extract<55:48>(v2057)
  t316 = extract<47:40>(v2057)
  t317 = extract<39:32>(v2057)
  t318 = extract<31:24>(v2057)
  t319 = extract<23:16>(v2057)
  t320 = extract<15:8>(v2057)
  t321 = extract<63:56>(v2403)
  t322 = extract<55:48>(v2403)
  t323 = extract<47:40>(v2403)
  t324 = extract<39:32>(v2403)
  t325 = extract<31:24>(v2403)
  t326 = extract<23:16>(v2403)
  t327 = extract<15:8>(v2403)
  t328 = extract<63:56>(v2059)
  t329 = extract<55:48>(v2059)
  t330 = extract<47:40>(v2059)
  t331 = extract<39:32>(v2059)
  t332 = extract<31:24>(v2059)
  t333 = extract<23:16>(v2059)
  t334 = extract<15:8>(v2059)
  t335 = extract<63:56>(v2049)
  t336 = extract<55:48>(v2049)
  t337 = extract<47:40>(v2049)
  t338 = extract<39:32>(v2049)
  t339 = extract<31:24>(v2049)
  t340 = extract<23:16>(v2049)
  t341 = extract<15:8>(v2049)
  t342 = extract<63:56>(v3119)
  t343 = extract<55:48>(v3119)
  t344 = extract<47:40>(v3119)
  t345 = extract<39:32>(v3119)
  t346 = extract<31:24>(v3119)
  t347 = extract<23:16>(v3119)
  t348 = extract<15:8>(v3119)
  t349 = (extract<31:0>(v3305) & 0x1)
  t350 = extract<63:56>(v3580)
  t351 = extract<55:48>(v3580)
  t352 = extract<47:40>(v3580)
  t353 = extract<39:32>(v3580)
  t354 = extract<31:24>(v3579)
  t355 = extract<23:16>(v3579)
  t356 = extract<15:8>(v3579)
  t357 = (extract<31:0>(v3636) & 0x1)
  t358 = extract<63:56>(v3826)
  t359 = extract<55:48>(v3826)
  t360 = extract<47:40>(v3826)
  t361 = extract<39:32>(v3826)
  t362 = extract<31:24>(v3825)
  t363 = extract<23:16>(v3825)
  t364 = extract<15:8>(v3825)
  t365 = extract<63:56>(v4039)
  t366 = extract<55:48>(v4039)
  t367 = extract<47:40>(v4039)
  t368 = extract<39:32>(v4039)
  t369 = extract<31:24>(v4039)
  t370 = extract<23:16>(v4039)
  t371 = extract<15:8>(v4039)
  t372 = extract<63:56>(v4075)
  t373 = extract<55:48>(v4075)
  t374 = extract<47:40>(v4075)
  t375 = extract<39:32>(v4075)
  t376 = extract<31:24>(v4075)
  t377 = extract<23:16>(v4075)
  t378 = extract<15:8>(v4075)
  t379 = extract<63:56>(v4103)
  t380 = extract<55:48>(v4103)
  t381 = extract<47:40>(v4103)
  t382 = extract<39:32>(v4103)
  t383 = extract<31:24>(v4103)
  t384 = extract<23:16>(v4103)
  t385 = extract<15:8>(v4103)
  t386 = extract<63:56>(v4116)
  t387 = extract<55:48>(v4116)
  t388 = extract<47:40>(v4116)
  t389 = extract<39:32>(v4116)
  t390 = extract<31:24>(v4116)
  t391 = extract<23:16>(v4116)
  t392 = extract<15:8>(v4116)
  t393 = extract<63:56>(v4155)
  t394 = extract<55:48>(v4155)
  t395 = extract<47:40>(v4155)
  t396 = extract<39:32>(v4155)
  t397 = extract<31:24>(v4155)
  t398 = extract<23:16>(v4155)
  t399 = extract<15:8>(v4155)
  t400 = extract<63:56>(v4168)
  t401 = extract<55:48>(v4168)
  t402 = extract<47:40>(v4168)
  t403 = extract<39:32>(v4168)
  t404 = extract<31:24>(v4168)
  t405 = extract<23:16>(v4168)
  t406 = extract<15:8>(v4168)
  t407 = extract<63:56>(v4181)
  t408 = extract<55:48>(v4181)
  t409 = extract<47:40>(v4181)
  t410 = extract<39:32>(v4181)
  t411 = extract<31:24>(v4181)
  t412 = extract<23:16>(v4181)
  t413 = extract<15:8>(v4181)
  t414 = extract<63:56>(v5059)
  t415 = extract<55:48>(v5059)
  t416 = extract<47:40>(v5059)
  t417 = extract<39:32>(v5059)
  t418 = extract<31:24>(v5059)
  t419 = extract<23:16>(v5059)
  t420 = extract<15:8>(v5059)
  t421 = extract<63:56>(v5303)
  t422 = extract<55:48>(v5303)
  t423 = extract<47:40>(v5303)
  t424 = extract<39:32>(v5303)
  t425 = extract<31:24>(v5303)
  t426 = extract<23:16>(v5303)
  t427 = extract<15:8>(v5303)
  t428 = extract<63:56>(v5326)
  t429 = extract<55:48>(v5326)
  t430 = extract<47:40>(v5326)
  t431 = extract<39:32>(v5326)
  t432 = extract<31:24>(v5326)
  t433 = extract<23:16>(v5326)
  t434 = extract<15:8>(v5326)
  t435 = extract<63:56>(v5347)
  t436 = extract<55:48>(v5347)
  t437 = extract<47:40>(v5347)
  t438 = extract<39:32>(v5347)
  t439 = extract<31:24>(v5347)
  t440 = extract<23:16>(v5347)
  t441 = extract<15:8>(v5347)
  t442 = extract<31:0>(v2935)
  t443 = (v5369 & 0x67a238)
  t444 = (v5372 + v5372)
  t445 = extract<31:0>((v2935 + v5389))
  t446 = (v5391 & 0x1ffffff)
  t447 = -(v5380)
  t448 = (v5404 + extract<31:0>(v2935))
  t449 = (v5413 + 0x167a238)
  t450 = (v5422 & 0x1ffffff)
  t451 = (extract<31:0>(v5450) & 0x16e51fb)
  t452 = (v5396 - 0x167a238)
  t453 = (v5431 - v5396)
  t454 = (extract<31:0>(v5441) + extract<31:0>(v5480))
  t455 = extract<31:0>((v5500 + v5508))
  t456 = (v5510 - v5457)
  t457 = (v5515 - extract<31:0>(v5497))
  t458 = (v5510 & 0x1ffffff)
  t459 = (v5524 & 0x1ffffff)
  t460 = (extract<31:0>(v5574) & 0x2797)
  t461 = (v5499 & 0x1ffffff)
  t462 = (extract<31:0>(v5603) & extract<31:0>(v5480))
  t463 = (v5549 - 0x1b728fd)
  t464 = (extract<31:0>(v5628) | v5605)
  t465 = (v5557 - v5549)
  t466 = (v5457 + extract<31:0>(v5497))
  t467 = -(v5655)
  t468 = (v5664 & 0x1ffffff)
  t469 = (extract<31:0>(v5687) & extract<31:0>(v5497))
  t470 = (v5689 | extract<31:0>(v5653))
  t471 = (v5697 + v5581)
  t472 = (v5630 + extract<31:0>(v5567))
  t473 = (v5714 - v5705)
  t474 = (v5723 + 0x33cb)
  t475 = extract<63:56>(v5896)
  t476 = extract<55:48>(v5896)
  t477 = extract<47:40>(v5896)
  t478 = extract<39:32>(v5896)
  t479 = extract<31:24>(v5896)
  t480 = extract<23:16>(v5896)
  t481 = extract<15:8>(v5896)
  t482 = extract<63:56>(v6045)
  t483 = extract<55:48>(v6045)
  t484 = extract<47:40>(v6045)
  t485 = extract<39:32>(v6045)
  t486 = extract<31:24>(v6045)
  t487 = extract<23:16>(v6045)
  t488 = extract<15:8>(v6045)
  t489 = extract<63:56>(v6066)
  t490 = extract<55:48>(v6066)
  t491 = extract<47:40>(v6066)
  t492 = extract<39:32>(v6066)
  t493 = extract<31:24>(v6066)
  t494 = extract<23:16>(v6066)
  t495 = extract<15:8>(v6066)
  t496 = extract<63:56>(v6546)
  t497 = extract<55:48>(v6546)
  t498 = extract<47:40>(v6546)
  t499 = extract<39:32>(v6546)
  t500 = extract<31:24>(v6546)
  t501 = extract<23:16>(v6546)
  t502 = extract<15:8>(v6546)
  t503 = extract<63:56>(v6567)
  t504 = extract<55:48>(v6567)
  t505 = extract<47:40>(v6567)
  t506 = extract<39:32>(v6567)
  t507 = extract<31:24>(v6567)
  t508 = extract<23:16>(v6567)
  t509 = extract<15:8>(v6567)
  t510 = extract<63:56>(v6621)
  t511 = extract<55:48>(v6621)
  t512 = extract<47:40>(v6621)
  t513 = extract<39:32>(v6621)
  t514 = extract<31:24>(v6621)
  t515 = extract<23:16>(v6621)
  t516 = extract<15:8>(v6621)
  t517 = extract<63:56>(v6656)
  t518 = extract<55:48>(v6656)
  t519 = extract<47:40>(v6656)
  t520 = extract<39:32>(v6656)
  t521 = extract<31:24>(v6656)
  t522 = extract<23:16>(v6656)
  t523 = extract<15:8>(v6656)
  t524 = extract<63:56>(v6669)
  t525 = extract<55:48>(v6669)
  t526 = extract<47:40>(v6669)
  t527 = extract<39:32>(v6669)
  t528 = extract<31:24>(v6669)
  t529 = extract<23:16>(v6669)
  t530 = extract<15:8>(v6669)
  t531 = extract<63:56>(v6742)
  t532 = extract<55:48>(v6742)
  t533 = extract<47:40>(v6742)
  t534 = extract<39:32>(v6742)
  t535 = extract<31:24>(v6742)
  t536 = extract<23:16>(v6742)
  t537 = extract<15:8>(v6742)
  t538 = extract<63:56>(v6836)
  t539 = extract<55:48>(v6836)
  t540 = extract<47:40>(v6836)
  t541 = extract<39:32>(v6836)
  t542 = extract<31:24>(v6836)
  t543 = extract<23:16>(v6836)
  t544 = extract<15:8>(v6836)
  t545 = extract<63:56>(v7012)
  t546 = extract<55:48>(v7012)
  t547 = extract<47:40>(v7012)
  t548 = extract<39:32>(v7012)
  t549 = extract<31:24>(v7012)
  t550 = extract<23:16>(v7012)
  t551 = extract<15:8>(v7012)
  t552 = extract<63:56>(v7113)
  t553 = extract<55:48>(v7113)
  t554 = extract<47:40>(v7113)
  t555 = extract<39:32>(v7113)
  t556 = extract<31:24>(v7113)
  t557 = extract<23:16>(v7113)
  t558 = extract<15:8>(v7113)
  t559 = extract<63:56>(v7317)
  t560 = extract<55:48>(v7317)
  t561 = extract<47:40>(v7317)
  t562 = extract<39:32>(v7317)
  t563 = extract<31:24>(v7317)
  t564 = extract<23:16>(v7317)
  t565 = extract<15:8>(v7317)
  t566 = extract<63:56>(v7431)
  t567 = extract<55:48>(v7431)
  t568 = extract<47:40>(v7431)
  t569 = extract<39:32>(v7431)
  t570 = extract<31:24>(v7431)
  t571 = extract<23:16>(v7431)
  t572 = extract<15:8>(v7431)
  t573 = extract<63:56>(v7481)
  t574 = extract<55:48>(v7481)
  t575 = extract<47:40>(v7481)
  t576 = extract<39:32>(v7481)
  t577 = extract<31:24>(v7481)
  t578 = extract<23:16>(v7481)
  t579 = extract<15:8>(v7481)
  t580 = extract<63:56>(v7584)
  t581 = extract<55:48>(v7584)
  t582 = extract<47:40>(v7584)
  t583 = extract<39:32>(v7584)
  t584 = extract<31:24>(v7584)
  t585 = extract<23:16>(v7584)
  t586 = extract<15:8>(v7584)
  t587 = extract<63:56>(v7627)
  t588 = extract<55:48>(v7627)
  t589 = extract<47:40>(v7627)
  t590 = extract<39:32>(v7627)
  t591 = extract<31:24>(v7627)
  t592 = extract<23:16>(v7627)
  t593 = extract<15:8>(v7627)
  t594 = extract<63:56>(v7664)
  t595 = extract<55:48>(v7664)
  t596 = extract<47:40>(v7664)
  t597 = extract<39:32>(v7664)
  t598 = extract<31:24>(v7664)
  t599 = extract<23:16>(v7664)
  t600 = extract<15:8>(v7664)
  t601 = extract<63:56>(v7824)
  t602 = extract<55:48>(v7824)
  t603 = extract<47:40>(v7824)
  t604 = extract<39:32>(v7824)
  t605 = extract<31:24>(v7824)
  t606 = extract<23:16>(v7824)
  t607 = extract<15:8>(v7824)
  t608 = extract<63:56>(v7832)
  t609 = extract<55:48>(v7832)
  t610 = extract<47:40>(v7832)
  t611 = extract<39:32>(v7832)
  t612 = extract<31:24>(v7832)
  t613 = extract<23:16>(v7832)
  t614 = extract<15:8>(v7832)
  t615 = extract<63:56>(v7864)
  t616 = extract<55:48>(v7864)
  t617 = extract<47:40>(v7864)
  t618 = extract<39:32>(v7864)
  t619 = extract<31:24>(v7864)
  t620 = extract<23:16>(v7864)
  t621 = extract<15:8>(v7864)
  t622 = extract<63:56>(v7862)
  t623 = extract<55:48>(v7862)
  t624 = extract<47:40>(v7862)
  t625 = extract<39:32>(v7862)
  t626 = extract<31:24>(v7862)
  t627 = extract<23:16>(v7862)
  t628 = extract<15:8>(v7862)
  t629 = extract<63:56>(v7818)
  t630 = extract<55:48>(v7818)
  t631 = extract<47:40>(v7818)
  t632 = extract<39:32>(v7818)
  t633 = extract<31:24>(v7818)
  t634 = extract<23:16>(v7818)
  t635 = extract<15:8>(v7818)
  t636 = extract<7:0>(v8044)
  t637 = (0x2 * extract<7:0>(v8044))
  t638 = (0x3 * extract<7:0>(v8044))
  t639 = (0x4 * extract<7:0>(v8044))
  t640 = (0x5 * extract<7:0>(v8044))
  t641 = (0x6 * extract<7:0>(v8044))
  t642 = (0x7 * extract<7:0>(v8044))
  t643 = (0x8 * extract<7:0>(v8044))
  t644 = (0x9 * extract<7:0>(v8044))
  t645 = (0xa * extract<7:0>(v8044))
  t646 = (0xb * extract<7:0>(v8044))
  t647 = (0xc * extract<7:0>(v8044))
  t648 = (0xd * extract<7:0>(v8044))
  t649 = (0xe * extract<7:0>(v8044))
  t650 = (0xf * extract<7:0>(v8044))
  t651 = (0x10 * extract<7:0>(v8044))
  t652 = (0x11 * extract<7:0>(v8044))
  t653 = (0x12 * extract<7:0>(v8044))
  t654 = (0x13 * extract<7:0>(v8044))
  t655 = (0x14 * extract<7:0>(v8044))
  t656 = (0x15 * extract<7:0>(v8044))
  t657 = (0x16 * extract<7:0>(v8044))
  t658 = (0x17 * extract<7:0>(v8044))
  t659 = (0x18 * extract<7:0>(v8044))
  t660 = (0x19 * extract<7:0>(v8044))
  t661 = (0x1a * extract<7:0>(v8044))
  t662 = (0x1b * extract<7:0>(v8044))
  t663 = (0x1c * extract<7:0>(v8044))
  t664 = (0x1d * extract<7:0>(v8044))
  t665 = (0x1e * extract<7:0>(v8044))
  t666 = (0x1f * extract<7:0>(v8044))
  t667 = (0x20 * extract<7:0>(v8044))
  t668 = (0x21 * extract<7:0>(v8044))
  t669 = (0x22 * extract<7:0>(v8044))
  t670 = (0x23 * extract<7:0>(v8044))
  t671 = (0x24 * extract<7:0>(v8044))
  t672 = (0x25 * extract<7:0>(v8044))
  t673 = (0x26 * extract<7:0>(v8044))
  t674 = (0x27 * extract<7:0>(v8044))
  t675 = (0x28 * extract<7:0>(v8044))
  t676 = (0x29 * extract<7:0>(v8044))
  t677 = (0x2a * extract<7:0>(v8044))
  t678 = (0x2b * extract<7:0>(v8044))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1418f0089: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1411008c5: mov rbp, rsp
    rbp = v2770;

    // 0x1411008cf: mov rax, qword ptr [r12 + 0xa8]
    rax = v2315;

    // 0x1411008d7: mov r10, qword ptr [r12 + 0x198]
    r10 = v2731;

    // 0x141100931: imul rsi, rdx
    rsi = v2880;

    // 0x14110094c: mov r8, rdi
    r8 = v2920;

    // 0x141100953: mov r11, qword ptr [r12 + 0x88]
    r11 = v2058;

    // 0x141100985: add r9, rdi
    r9 = v2984;

    // 0x14110099a: mov rbx, rax
    rbx = v3017;

    // 0x1411009a7: mov r8, r11
    r8 = v2935;

    // 0x1411009aa: xor r8, rdi
    r8 = t1;

    // 0x1411009ad: imul r8, rdi
    r8 = t2;

    // 0x1411009b1: mov rcx, r8
    rcx = v3032;

    // 0x1411009b4: shr rcx, 0x3c
    rcx = t3;

    // 0x1411009b8: mov rsi, r8
    rsi = v3032;

    // 0x1411009bb: shr rsi, 0x20
    rsi = t4;

    // 0x1411009bf: shr rsi, cl
    rsi = t5;

    // 0x1411009c2: xor rsi, r8
    rsi = t6;

    // 0x1411009c5: imul rsi, rdi
    rsi = t7;

    // 0x1411009d3: mov r14, r11
    r14 = v2935;

    // 0x1411009d6: xor r14, rdi
    r14 = t8;

    // 0x1411009d9: imul r14, rdi
    r14 = t9;

    // 0x1411009dd: mov rcx, r14
    rcx = v3083;

    // 0x1411009e0: shr rcx, 0x3c
    rcx = t10;

    // 0x1411009e4: mov rax, r14
    rax = v3083;

    // 0x1411009e7: shr rax, 0x20
    rax = t11;

    // 0x1411009eb: shr rax, cl
    rax = t12;

    // 0x1411009ee: xor rax, r14
    rax = t13;

    // 0x1411009f1: imul rax, rdi
    rax = t14;

    // 0x1411009f5: xor rsi, rax
    rsi = t15;

    // 0x141100a02: mov r14, r11
    r14 = v2935;

    // 0x141100a05: xor r14, rdi
    r14 = t16;

    // 0x141100a08: imul r14, rdi
    r14 = t17;

    // 0x141100a0c: mov rcx, r14
    rcx = v3141;

    // 0x141100a0f: shr rcx, 0x3c
    rcx = t18;

    // 0x141100a13: mov r15, r14
    r15 = v3141;

    // 0x141100a16: shr r15, 0x20
    r15 = t19;

    // 0x141100a1a: shr r15, cl
    r15 = t20;

    // 0x141100a27: xor rcx, rsi
    rcx = t21;

    // 0x141100a2a: xor r15, r14
    r15 = t22;

    // 0x141100a2d: imul r15, rdi
    r15 = t23;

    // 0x141100a31: xor r15, rax
    r15 = t24;

    // 0x141100a42: xor rsi, r15
    rsi = t25;

    // 0x141100a45: or rsi, rcx
    rsi = t26;

    // 0x141100a52: mov r14, r11
    r14 = v2935;

    // 0x141100a55: xor r14, rdi
    r14 = t27;

    // 0x141100a58: imul r14, rdi
    r14 = t28;

    // 0x141100a5c: mov rcx, r14
    rcx = v3235;

    // 0x141100a5f: shr rcx, 0x3c
    rcx = t29;

    // 0x141100a63: mov r15, r14
    r15 = v3235;

    // 0x141100a66: shr r15, 0x20
    r15 = t30;

    // 0x141100a6a: shr r15, cl
    r15 = t31;

    // 0x141100a6d: xor r15, r14
    r15 = t32;

    // 0x141100a70: imul r15, rdi
    r15 = t33;

    // 0x141100a74: xor r15, rax
    r15 = t34;

    // 0x141100a81: xor rcx, r15
    rcx = t35;

    // 0x141100a86: or rcx, rsi
    rcx = t36;

    // 0x141100a89: sete al
    rax = t37;

    // 0x141100a96: mov rdi, r11
    rdi = v2935;

    // 0x141100a99: xor rdi, r14
    rdi = t38;

    // 0x141100a9c: imul rdi, r14
    rdi = t39;

    // 0x141100aa0: mov rcx, rdi
    rcx = v3318;

    // 0x141100aa3: shr rcx, 0x3c
    rcx = t40;

    // 0x141100aa7: mov rsi, rdi
    rsi = v3318;

    // 0x141100aaa: shr rsi, 0x20
    rsi = t41;

    // 0x141100aae: shr rsi, cl
    rsi = t42;

    // 0x141100ab1: xor rsi, rdi
    rsi = t43;

    // 0x141100abe: mov r8, r12
    r8 = v2673;

    // 0x141100ac8: mov r12, r11
    r12 = v2935;

    // 0x141100acb: xor r12, r15
    r12 = t44;

    // 0x141100ace: imul r12, r15
    r12 = t45;

    // 0x141100ad2: mov rcx, r12
    rcx = v3378;

    // 0x141100ad5: shr rcx, 0x3c
    rcx = t46;

    // 0x141100ad9: mov rdi, r12
    rdi = v3378;

    // 0x141100adc: shr rdi, 0x20
    rdi = t47;

    // 0x141100ae0: shr rdi, cl
    rdi = t48;

    // 0x141100ae3: imul rsi, r14
    rsi = t49;

    // 0x141100ae7: xor rdi, r12
    rdi = t50;

    // 0x141100aea: imul rdi, r15
    rdi = t51;

    // 0x141100aee: xor rsi, rdi
    rsi = t52;

    // 0x141100afb: mov r15, r11
    r15 = v2935;

    // 0x141100afe: xor r15, r14
    r15 = t53;

    // 0x141100b01: imul r15, r14
    r15 = t54;

    // 0x141100b05: mov rcx, r15
    rcx = v3440;

    // 0x141100b08: shr rcx, 0x3c
    rcx = t55;

    // 0x141100b0c: mov r12, r15
    r12 = v3440;

    // 0x141100b0f: shr r12, 0x20
    r12 = t56;

    // 0x141100b13: shr r12, cl
    r12 = t57;

    // 0x141100b20: xor rcx, rsi
    rcx = t58;

    // 0x141100b23: xor r12, r15
    r12 = t59;

    // 0x141100b26: imul r12, r14
    r12 = t60;

    // 0x141100b2a: xor r12, rdi
    r12 = t61;

    // 0x141100b37: xor rsi, r12
    rsi = t62;

    // 0x141100b3a: or rsi, rcx
    rsi = t63;

    // 0x141100b47: mov r15, r11
    r15 = v2935;

    // 0x141100b4a: xor r15, r14
    r15 = t64;

    // 0x141100b4d: imul r15, r14
    r15 = t65;

    // 0x141100b51: mov rcx, r15
    rcx = v3523;

    // 0x141100b54: shr rcx, 0x3c
    rcx = t66;

    // 0x141100b58: mov r12, r15
    r12 = v3523;

    // 0x141100b5b: shr r12, 0x20
    r12 = t67;

    // 0x141100b5f: shr r12, cl
    r12 = t68;

    // 0x141100b62: xor r12, r15
    r12 = t69;

    // 0x141100b65: imul r12, r14
    r12 = t70;

    // 0x141100b69: xor r12, rdi
    r12 = t71;

    // 0x141100b76: xor rcx, r12
    rcx = t72;

    // 0x141100b79: and eax, edx
    rax = t73;

    // 0x141100b8d: or rcx, rsi
    rcx = t74;

    // 0x141100b90: sete dl
    rdx = t75;

    // 0x141100b93: mov r8, qword ptr [r8 + 0xf0]
    r8 = v2406;

    // 0x141100ba4: mov r15, r8
    r15 = v3638;

    // 0x141100ba7: xor r15, r14
    r15 = v3640;

    // 0x141100bae: mov rcx, r15
    rcx = v3651;

    // 0x141100bb5: mov rsi, r15
    rsi = v3651;

    // 0x141100bd0: mov r12, r8
    r12 = v3638;

    // 0x141100bd3: xor r12, r15
    r12 = v3691;

    // 0x141100bda: mov rcx, r12
    rcx = v3702;

    // 0x141100be1: mov r14, r12
    r14 = v3702;

    // 0x141100bff: mov r12, r8
    r12 = v3638;

    // 0x141100c02: xor r12, r15
    r12 = v3749;

    // 0x141100c09: mov rcx, r12
    rcx = v3760;

    // 0x141100c10: mov r13, r12
    r13 = v3760;

    // 0x141100c3e: and edx, ebx
    rdx = t76;

    // 0x141100c47: mov rbx, qword ptr [rbp - 0x40]
    rbx = v2920;

    // 0x141100c62: mov rax, r8
    rax = v3638;

    // 0x141100c65: xor rax, r12
    rax = v3864;

    // 0x141100c6c: mov rcx, rax
    rcx = v3875;

    // 0x141100c73: mov r13, rax
    r13 = v3875;

    // 0x141100ca5: mov r15, rcx
    r15 = v3945;

    // 0x141100cd2: or rax, rcx
    rax = v3985;

    // 0x141100cd5: or rax, rdx
    rax = t77;

    // 0x141100cd8: mov rcx, qword ptr [rbp - 0x68]
    rcx = v3580;

    // 0x141100cdc: or rcx, r15
    rcx = v4030;

    // 0x141100cdf: or rcx, rax
    rcx = t78;

    // 0x141100cf3: imul rax, rcx
    rax = t79;

    // 0x141100d01: add rcx, rax
    rcx = t80;

    // 0x141100d04: mov rax, qword ptr [rbp - 0xa8]
    rax = v2673;

    // 0x141100d0b: imul rcx, qword ptr [rax + 0x100]
    rcx = t81;

    // 0x141100d1a: mov rcx, qword ptr [rax]
    rcx = v2710;

    // 0x141100d21: mov rcx, qword ptr [rax + 8]
    rcx = v2048;

    // 0x141100d29: mov rcx, qword ptr [rax + 0x30]
    rcx = v2050;

    // 0x141100d3f: mov r14, qword ptr [rax + 0xc0]
    r14 = v2390;

    // 0x141100d4d: mov rcx, qword ptr [rax + 0x120]
    rcx = v2057;

    // 0x141100d58: mov rcx, qword ptr [rax + 0x150]
    rcx = v2403;

    // 0x141100d66: mov rcx, qword ptr [rax + 0x170]
    rcx = v2049;

    // 0x141100d90: mov rdx, qword ptr [rbp - 0x50]
    rdx = v2840;

    // 0x141100da4: mov r13, qword ptr [rbp - 0x30]
    r13 = v2836;

    // 0x141100da8: imul rax, r13
    rax = v4230;

    // 0x141100dcc: mov r15, qword ptr [rbp - 0x18]
    r15 = v3019;

    // 0x141100dd0: imul rdx, r15
    rdx = v4271;

    // 0x141100dff: add rax, r9
    rax = v4328;

    // 0x141100e0c: mov r12, r10
    r12 = v2794;

    // 0x141100e2f: imul r9, r15
    r9 = v4378;

    // 0x141100e6e: add rdx, r10
    rdx = v4458;

    // 0x141100e89: mov r15, r8
    r15 = v3638;

    // 0x141100e8c: mov r10, r8
    r10 = v3638;

    // 0x141100e8f: xor r10, r9
    r10 = v4487;

    // 0x141100e96: mov rcx, r10
    rcx = v4500;

    // 0x141100e9d: mov rax, r10
    rax = v4500;

    // 0x141100eb1: mov rbx, r8
    rbx = v3638;

    // 0x141100eb4: xor rbx, rdx
    rbx = v4529;

    // 0x141100ebb: mov rcx, rbx
    rcx = v4540;

    // 0x141100ec2: mov r14, rbx
    r14 = v4540;

    // 0x141100ee4: mov r10, r8
    r10 = v3638;

    // 0x141100ee7: xor r10, rdx
    r10 = v4591;

    // 0x141100eee: mov rcx, r10
    rcx = v4602;

    // 0x141100ef5: mov r9, r10
    r9 = v4602;

    // 0x141100f13: mov r10, r8
    r10 = v3638;

    // 0x141100f16: xor r10, rdx
    r10 = v4649;

    // 0x141100f1d: mov rcx, r10
    rcx = v4660;

    // 0x141100f24: mov rbx, r10
    rbx = v4660;

    // 0x141100f7b: mov r10, r8
    r10 = v3638;

    // 0x141100f85: xor r10, rdx
    r10 = v4769;

    // 0x141100f8c: mov rcx, r10
    rcx = v4791;

    // 0x141100f93: mov r14, r10
    r14 = v4791;

    // 0x141100fbe: mov rbx, rax
    rbx = v4852;

    // 0x141100fcf: mov rdx, r11
    rdx = v2935;

    // 0x141100fd2: xor rdx, rax
    rdx = t82;

    // 0x141100fd5: imul rdx, rax
    rdx = t83;

    // 0x141100fd9: mov rcx, rdx
    rcx = v4883;

    // 0x141100fdc: shr rcx, 0x3c
    rcx = t84;

    // 0x141100fe0: mov r10, rdx
    r10 = v4883;

    // 0x141100fe3: shr r10, 0x20
    r10 = t85;

    // 0x141100fe7: shr r10, cl
    r10 = t86;

    // 0x141100fea: xor r10, rdx
    r10 = t87;

    // 0x141100fed: imul r10, rax
    r10 = t88;

    // 0x141100ff1: xor r10, qword ptr [rbp - 0x28]
    r10 = t89;

    // 0x141101006: sub r8, r9
    r8 = v4941;

    // 0x141101009: imul r8, r13
    r8 = v4943;

    // 0x14110100d: mov r14, r13
    r14 = v4934;

    // 0x141101014: add r8, r9
    r8 = v4951;

    // 0x141101017: sub r10, r8
    r10 = t90;

    // 0x141101024: add rax, r10
    rax = t91;

    // 0x141101031: mov r9, r11
    r9 = v2935;

    // 0x141101034: xor r9, rdx
    r9 = t92;

    // 0x141101037: imul r9, rdx
    r9 = t93;

    // 0x14110103b: mov rcx, r9
    rcx = v5005;

    // 0x14110103e: shr rcx, 0x3c
    rcx = t94;

    // 0x141101042: mov rbx, r9
    rbx = v5005;

    // 0x141101045: shr rbx, 0x20
    rbx = t95;

    // 0x141101049: shr rbx, cl
    rbx = t96;

    // 0x14110104c: mov r10, qword ptr [rbp - 0x68]
    r10 = v3580;

    // 0x141101050: imul rax, r10
    rax = t97;

    // 0x141101054: add rax, r8
    rax = t98;

    // 0x141101057: xor rbx, r9
    rbx = t99;

    // 0x14110105a: imul rbx, rdx
    rbx = t100;

    // 0x14110105e: xor rbx, rdi
    rbx = t101;

    // 0x141101072: sub rdi, rax
    rdi = t102;

    // 0x14110107d: imul rdi, rcx
    rdi = v5079;

    // 0x141101081: mov r8, rbx
    r8 = v5059;

    // 0x141101084: sub r8, rax
    r8 = t103;

    // 0x141101087: sub r8, rdi
    r8 = t104;

    // 0x141101094: xor r15, rdx
    r15 = v5122;

    // 0x14110109b: mov rcx, r15
    rcx = v5131;

    // 0x1411010a2: mov rbx, r15
    rbx = v5131;

    // 0x1411010b6: add rcx, r8
    rcx = t105;

    // 0x1411010c7: imul rcx, qword ptr [rbp - 0xa0]
    rcx = t106;

    // 0x1411010cf: lea rdx, [rdi + rcx]
    rdx = t107;

    // 0x1411010d3: add rdx, rax
    rdx = t108;

    // 0x1411010d6: mov rsi, rbx
    rsi = v5181;

    // 0x1411010d9: sub rsi, rax
    rsi = t109;

    // 0x1411010dc: sub rsi, rdi
    rsi = t110;

    // 0x1411010df: sub rsi, rcx
    rsi = t111;

    // 0x1411010ec: sub rax, rdx
    rax = t112;

    // 0x1411010f7: sub rsi, rax
    rsi = v5231;

    // 0x141101104: add rcx, rsi
    rcx = t113;

    // 0x141101107: add rdx, qword ptr [rbp - 0x48]
    rdx = t114;

    // 0x14110110b: add rdx, rax
    rdx = v5271;

    // 0x141101118: add rax, rdx
    rax = t115;

    // 0x14110111b: mov r13, qword ptr [rbp - 0xc0]
    r13 = v3945;

    // 0x141101126: add rax, rcx
    rax = v5289;

    // 0x14110112d: mov r12, qword ptr [rbp - 0x58]
    r12 = v4196;

    // 0x141101131: mov rcx, qword ptr [rbp - 8]
    rcx = v4103;

    // 0x141101135: sub rcx, r12
    rcx = v5324;

    // 0x14110113c: mov rax, r10
    rax = v5034;

    // 0x14110113f: or rax, r14
    rax = t116;

    // 0x141101146: imul rax, rcx
    rax = t117;

    // 0x14110114a: mov ecx, r11d
    rcx = t118;

    // 0x14110114d: and ecx, 0x67a238
    rcx = t119;

    // 0x141101153: add ecx, ecx
    rcx = t120;

    // 0x14110115a: lea r9d, [r11 + rdx]
    r9 = t121;

    // 0x141101164: and r9d, r15d
    r9 = t122;

    // 0x141101167: neg ecx
    rcx = t123;

    // 0x141101169: add ecx, r11d
    rcx = t124;

    // 0x14110116c: add ecx, 0x167a238
    rcx = t125;

    // 0x141101172: and ecx, r15d
    rcx = t126;

    // 0x141101175: mov r8, r11
    r8 = v2935;

    // 0x141101178: shr r8, 0x19
    r8 = t127;

    // 0x14110117c: mov rsi, r11
    rsi = v2935;

    // 0x14110117f: shr rsi, 0x18
    rsi = t128;

    // 0x141101183: and esi, 0x16e51fb
    rsi = t129;

    // 0x14110118e: setb bl
    rbx = t130;

    // 0x141101196: seta dil
    rdi = t131;

    // 0x14110119a: add r8d, ebx
    r8 = t132;

    // 0x1411011a2: lea r9d, [r8 + rdx]
    r9 = t133;

    // 0x1411011a6: mov r10d, r9d
    r10 = t133;

    // 0x1411011a9: sub r9d, esi
    r9 = t134;

    // 0x1411011ac: sub r9d, edi
    r9 = t135;

    // 0x1411011af: mov r14d, r9d
    r14 = t135;

    // 0x1411011b2: shl r9, 0x19
    r9 = t136;

    // 0x1411011b6: or rcx, r9
    rcx = t137;

    // 0x1411011b9: and r10d, r15d
    r10 = t138;

    // 0x1411011bc: and r14d, r15d
    r14 = t139;

    // 0x1411011bf: mov r9, r11
    r9 = v2935;

    // 0x1411011c2: shr r9, 0x32
    r9 = t140;

    // 0x1411011c6: shr r11, 0x31
    r11 = t141;

    // 0x1411011ca: and r11d, 0x2797
    r11 = t142;

    // 0x1411011db: sete r15b
    r15 = t143;

    // 0x1411011df: and r15d, ebx
    r15 = t144;

    // 0x1411011e8: setb r8b
    r8 = t145;

    // 0x1411011ec: or r8d, r15d
    r8 = t146;

    // 0x1411011f4: seta dl
    rdx = t147;

    // 0x1411011f7: add esi, edi
    rsi = t148;

    // 0x1411011f9: neg esi
    rsi = t149;

    // 0x141101203: sete bl
    rbx = t150;

    // 0x141101206: and ebx, edi
    rbx = t151;

    // 0x141101208: or ebx, edx
    rbx = t152;

    // 0x14110120a: add ebx, r11d
    rbx = t153;

    // 0x14110120d: add r8d, r9d
    r8 = t154;

    // 0x141101210: sub r8d, ebx
    r8 = t155;

    // 0x141101213: add r8d, 0x33cb
    r8 = t156;

    // 0x14110121a: shl r8, 0x32
    r8 = t157;

    // 0x141101228: and rcx, rdx
    rcx = t158;

    // 0x14110122b: or rcx, r8
    rcx = t159;

    // 0x141101238: imul rdx, rcx
    rdx = t160;

    // 0x14110123c: lea rsi, [rax + r12]
    rsi = v5365;

    // 0x141101240: sub rcx, rsi
    rcx = t161;

    // 0x141101243: imul rcx, qword ptr [rbp - 0x20]
    rcx = v5772;

    // 0x141101248: sub rdx, rsi
    rdx = t162;

    // 0x14110124b: mov rdi, qword ptr [rbp - 0xc8]
    rdi = v4168;

    // 0x141101252: sub rdi, rsi
    rdi = t163;

    // 0x141101255: add rsi, rcx
    rsi = t164;

    // 0x141101258: sub rdx, rcx
    rdx = t165;

    // 0x14110125b: sub rdi, rcx
    rdi = t166;

    // 0x14110125e: add rcx, rax
    rcx = t167;

    // 0x141101261: mov rax, qword ptr [rbp - 8]
    rax = v5326;

    // 0x141101265: sub rax, rcx
    rax = t168;

    // 0x141101268: imul rdx, qword ptr [rbp - 0xa0]
    rdx = t169;

    // 0x141101270: add rsi, rdx
    rsi = t170;

    // 0x141101273: sub rdi, rdx
    rdi = t171;

    // 0x141101276: sub rax, rdx
    rax = t172;

    // 0x141101281: add rsi, rdi
    rsi = v5848;

    // 0x141101284: sub rax, rdi
    rax = v5864;

    // 0x14110128b: add rax, rsi
    rax = v5876;

    // 0x141101297: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v3638;

    // 0x14110129e: mov r10, rcx
    r10 = v5917;

    // 0x1411012a4: mov rdi, rcx
    rdi = v5917;

    // 0x1411012a7: mov r14, rcx
    r14 = v5917;

    // 0x1411012b8: mov rax, r12
    rax = v5946;

    // 0x1411012c6: mov rsi, r9
    rsi = v5959;

    // 0x1411012d8: add rsi, rcx
    rsi = v5972;

    // 0x1411012db: mov rbx, rsi
    rbx = v5987;

    // 0x1411012de: add rsi, rax
    rsi = v5952;

    // 0x1411012f7: mov rax, qword ptr [rbp - 0x98]
    rax = v4116;

    // 0x1411012fe: sub rax, rcx
    rax = t173;

    // 0x14110130b: add rax, rcx
    rax = t174;

    // 0x141101315: mov rcx, qword ptr [rbp - 0x18]
    rcx = v5347;

    // 0x141101319: imul rcx, rax
    rcx = t175;

    // 0x14110136c: mov rsi, rcx
    rsi = v6090;

    // 0x141101373: mov r8, r14
    r8 = v5930;

    // 0x14110143f: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v2673;

    // 0x141101446: mov rsi, qword ptr [rbp - 0x40]
    rsi = v5303;

    // 0x141101451: mov rsi, qword ptr [rbp - 8]
    rsi = v5896;

    // 0x141101474: mov rax, qword ptr [rbp - 0x28]
    rax = v6014;

    // 0x141101478: add rax, qword ptr [rbp - 0xb0]
    rax = t176;

    // 0x14110148d: sub rcx, rax
    rcx = t177;

    // 0x14110149e: lea rdx, [rcx + r11]
    rdx = t178;

    // 0x1411014a9: add rax, rcx
    rax = t179;

    // 0x1411014c1: mov rdx, rax
    rdx = v6690;

    // 0x1411014d2: mov rcx, qword ptr [rbp - 0x60]
    rcx = v2792;

    // 0x1411014d9: mov rax, qword ptr [rbp - 0x70]
    rax = v4155;

    // 0x1411014dd: mov rdi, qword ptr [rbp - 0x10]
    rdi = v4181;

    // 0x1411014e1: sub rdi, rax
    rdi = t180;

    // 0x1411014e4: mov rsi, qword ptr [rbp - 0x18]
    rsi = v5347;

    // 0x1411014e8: imul rsi, rdi
    rsi = t181;

    // 0x1411014ec: mov r9, rdi
    r9 = v6726;

    // 0x1411014ef: add rax, rsi
    rax = t182;

    // 0x1411014f6: sub r10, rax
    r10 = t183;

    // 0x1411014f9: mov r8, rax
    r8 = v6742;

    // 0x141101500: add r10, rdx
    r10 = t184;

    // 0x141101503: mov r11, qword ptr [rbp - 0x20]
    r11 = v5087;

    // 0x141101507: imul r10, r11
    r10 = v6782;

    // 0x141101519: sub rax, r8
    rax = t185;

    // 0x14110151c: sub rax, r10
    rax = t186;

    // 0x141101529: add rdi, rax
    rdi = t187;

    // 0x14110152c: add rsi, r10
    rsi = t188;

    // 0x14110152f: sub r9, rsi
    r9 = t189;

    // 0x141101540: mov rax, qword ptr [rbp - 0x48]
    rax = v4090;

    // 0x141101547: mov rcx, qword ptr [rbp - 0x30]
    rcx = v4934;

    // 0x14110154b: imul rsi, rcx
    rsi = v6859;

    // 0x141101574: add r8, qword ptr [rbp - 0x88]
    r8 = t190;

    // 0x14110157f: mov r12, qword ptr [rbp - 0xa0]
    r12 = v3826;

    // 0x141101586: imul r8, r12
    r8 = t191;

    // 0x14110158a: sub rax, r8
    rax = t192;

    // 0x141101597: add r15, rax
    r15 = t193;

    // 0x1411015b3: add rsi, rax
    rsi = v6969;

    // 0x1411015b6: imul rsi, rcx
    rsi = v6971;

    // 0x1411015ce: imul rcx, qword ptr [rbp - 0x68]
    rcx = t194;

    // 0x1411015da: sub rax, rcx
    rax = t195;

    // 0x1411015e7: add r13, rax
    r13 = t196;

    // 0x1411015ea: imul r13, r11
    r13 = v7037;

    // 0x1411015ee: sub rax, r13
    rax = t197;

    // 0x1411015fb: add r14, rax
    r14 = t198;

    // 0x1411015fe: imul r14, r12
    r14 = t199;

    // 0x141101602: sub rax, r14
    rax = t200;

    // 0x14110160f: add rbx, rax
    rbx = t201;

    // 0x141101612: mov r9, qword ptr [rbp - 0x90]
    r9 = v4003;

    // 0x14110161d: sub rax, rbx
    rax = v7071;

    // 0x14110162a: add rcx, rax
    rcx = t202;

    // 0x14110162d: imul rdi, r12
    rdi = t203;

    // 0x141101631: mov rdx, qword ptr [rbp - 0x58]
    rdx = v4196;

    // 0x141101635: sub rdx, qword ptr [rbp - 0x70]
    rdx = t204;

    // 0x141101639: sub rdx, r10
    rdx = t205;

    // 0x14110163c: sub rdx, rdi
    rdx = t206;

    // 0x14110164e: mov rax, qword ptr [rbp - 0x10]
    rax = v6836;

    // 0x141101652: sub rax, rdi
    rax = t207;

    // 0x141101655: sub rax, rdx
    rax = v7171;

    // 0x141101658: mov rdi, qword ptr [rbp - 0xc0]
    rdi = v3945;

    // 0x141101677: or rdi, r9
    rdi = v7089;

    // 0x14110167a: mov rax, qword ptr [rbp - 0x98]
    rax = v6045;

    // 0x141101681: sub rax, qword ptr [rbp - 0xb0]
    rax = t208;

    // 0x141101688: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v6656;

    // 0x14110168f: imul rdx, r11
    rdx = v7251;

    // 0x141101693: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v6669;

    // 0x14110169a: sub rcx, rdx
    rcx = t209;

    // 0x14110169d: sub rax, rdx
    rax = t210;

    // 0x1411016a0: add rdx, qword ptr [rbp - 0x28]
    rdx = t211;

    // 0x1411016a4: imul rcx, r12
    rcx = t212;

    // 0x1411016a8: sub rax, rcx
    rax = t213;

    // 0x1411016ab: add rdx, rcx
    rdx = t214;

    // 0x1411016b8: add r9, rdx
    r9 = t215;

    // 0x1411016bf: add r9, rax
    r9 = v7305;

    // 0x1411016c2: mov r11, qword ptr [rbp - 0xa8]
    r11 = v2673;

    // 0x1411016cd: mov rdx, qword ptr [rbp - 0x100]
    rdx = v3985;

    // 0x1411016d4: or rdx, qword ptr [rbp - 0x68]
    rdx = t216;

    // 0x1411016e6: mov rax, qword ptr [rbp - 0xf8]
    rax = v4129;

    // 0x1411016f1: imul rdx, rax
    rdx = t217;

    // 0x1411016ff: mov rsi, rdx
    rsi = v7357;

    // 0x141101702: imul rsi, r9
    rsi = t218;

    // 0x141101706: add rsi, rcx
    rsi = t219;

    // 0x141101709: imul rdx, r15
    rdx = t220;

    // 0x14110171f: add rcx, rdx
    rcx = t221;

    // 0x141101722: add rax, rdx
    rax = t222;

    // 0x141101725: imul rcx, r12
    rcx = t223;

    // 0x141101729: add rsi, rcx
    rsi = t224;

    // 0x14110172c: sub rax, rcx
    rax = t225;

    // 0x141101733: add rax, rsi
    rax = v7411;

    // 0x141101744: imul rax, qword ptr [rbp - 0x110]
    rax = t226;

    // 0x141101756: add rcx, rax
    rcx = t227;

    // 0x141101768: mov rax, qword ptr [rbp - 0x108]
    rax = v4075;

    // 0x141101776: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v4168;

    // 0x14110177d: mov rcx, qword ptr [rbp - 8]
    rcx = v6714;

    // 0x141101781: sub rcx, rdx
    rcx = t228;

    // 0x141101784: add rcx, qword ptr [rbp - 0x38]
    rcx = t229;

    // 0x141101788: imul rcx, qword ptr [rbp - 0x20]
    rcx = v7506;

    // 0x14110179c: sub rax, rdx
    rax = t230;

    // 0x14110179f: sub rax, rcx
    rax = t231;

    // 0x1411017a2: mov rsi, rcx
    rsi = v7514;

    // 0x1411017af: add rcx, rax
    rcx = t232;

    // 0x1411017b2: imul rcx, r12
    rcx = t233;

    // 0x1411017b6: add rcx, rsi
    rcx = t234;

    // 0x1411017b9: add rdx, rcx
    rdx = t235;

    // 0x1411017bc: neg rcx
    rcx = t236;

    // 0x1411017c3: add rcx, rdx
    rcx = v7564;

    // 0x1411017cd: add r10, qword ptr [rbp - 0x70]
    r10 = t237;

    // 0x1411017d1: add r10, qword ptr [rbp - 0xd0]
    r10 = t238;

    // 0x1411017d8: add r10, qword ptr [rbp - 0x58]
    r10 = v7611;

    // 0x1411017dc: add r10, qword ptr [rbp - 0x10]
    r10 = v7619;

    // 0x1411017e7: add r8, qword ptr [rbp - 0x78]
    r8 = t239;

    // 0x1411017f5: add rax, r8
    rax = t240;

    // 0x1411017f8: add rax, qword ptr [rbp - 0x80]
    rax = v7656;

    // 0x141101803: mov rax, qword ptr [rbp - 0x18]
    rax = v6886;

    // 0x141101824: add rax, qword ptr [rbp - 0xf0]
    rax = v4142;

    // 0x14110182f: add rax, qword ptr [rbp - 0x88]
    rax = t241;

    // 0x141101836: add rax, r13
    rax = t242;

    // 0x141101839: add rax, r14
    rax = t243;

    // 0x14110183c: add rax, rbx
    rax = v7742;

    // 0x14110183f: add rax, qword ptr [rbp - 0x48]
    rax = v7750;

    // 0x14110184d: add rcx, rax
    rcx = t244;

    // 0x141101850: add rcx, qword ptr [rbp - 0x40]
    rcx = t245;

    // 0x141101854: mov r12, r11
    r12 = v7325;

    // 0x14110185e: pop rbp
    rbp = v2057;

    // 0x1404537be: mov rsp, r12
    rsp = v7784;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6567;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7317;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v7431;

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
    rax = v7466;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v7481;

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
    rbx = v7584;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7627;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140016039: mov rsi, rdx
    rsi = v7868;

    // 0x14001603c: mov rax, rcx
    rax = v7812;

    // 0x14001603f: movabs rdx, 0x8868ce2d8b3b10e5
    rdx = 0x8868ce2d8b3b10e5;

    // 0x140016049: movabs r9, 0xff51afd7ed558ccd
    r9 = 0xff51afd7ed558ccd;

    // 0x140016053: mov r10, rcx
    r10 = v7812;

    // 0x140016056: imul r10, r9
    r10 = t246;

    // 0x14001605a: mov rbx, r10
    rbx = v7956;

    // 0x14001605d: shr rbx, 0x20
    rbx = t247;

    // 0x140016061: mov rcx, r10
    rcx = v7956;

    // 0x140016064: shr rcx, 0x3c
    rcx = t248;

    // 0x140016068: shr rbx, cl
    rbx = t249;

    // 0x14001606b: xor rbx, r10
    rbx = t250;

    // 0x14001606e: imul rbx, r9
    rbx = t251;

    // 0x140016072: xor rbx, rax
    rbx = t252;

    // 0x140016078: mov r14, qword ptr gs:[0x188]
    r14 = 0x0;

    // 0x14001608b: imul rcx, rbx
    rcx = t253;

    // 0x140016099: xor rdi, rax
    rdi = t254;

    // 0x14001609c: xor rdi, rcx
    rdi = t255;

    // 0x14001609f: imul rbx, rdx
    rbx = t256;

    // 0x1400160aa: sub rax, rbx
    rax = t257;

    // 0x1400160ad: mov rcx, rdi
    rcx = v8031;

    // 0x1400160b0: call rax
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t258;
    *(uint8_t*)0x7fff001fee4e = t259;
    *(uint8_t*)0x7fff001fee4d = t260;
    *(uint8_t*)0x7fff001fee4c = t261;
    *(uint8_t*)0x7fff001fee4b = t262;
    *(uint8_t*)0x7fff001fee4a = t263;
    *(uint8_t*)0x7fff001fee49 = t264;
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
    *(uint8_t*)0x7fff001fee77 = t265;
    *(uint8_t*)0x7fff001fee76 = t266;
    *(uint8_t*)0x7fff001fee75 = t267;
    *(uint8_t*)0x7fff001fee74 = t268;
    *(uint8_t*)0x7fff001fee73 = t269;
    *(uint8_t*)0x7fff001fee72 = t270;
    *(uint8_t*)0x7fff001fee71 = t271;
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
    *(uint8_t*)0x7fff001fee97 = t272;
    *(uint8_t*)0x7fff001fee96 = t273;
    *(uint8_t*)0x7fff001fee95 = t274;
    *(uint8_t*)0x7fff001fee94 = t275;
    *(uint8_t*)0x7fff001fee93 = t276;
    *(uint8_t*)0x7fff001fee92 = t277;
    *(uint8_t*)0x7fff001fee91 = t278;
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
    *(uint8_t*)0x7fff001feecf = t279;
    *(uint8_t*)0x7fff001feece = t280;
    *(uint8_t*)0x7fff001feecd = t281;
    *(uint8_t*)0x7fff001feecc = t282;
    *(uint8_t*)0x7fff001feecb = t283;
    *(uint8_t*)0x7fff001feeca = t284;
    *(uint8_t*)0x7fff001feec9 = t285;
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
    *(uint8_t*)0x7fff001fee27 = t286;
    *(uint8_t*)0x7fff001fee26 = t287;
    *(uint8_t*)0x7fff001fee25 = t288;
    *(uint8_t*)0x7fff001fee24 = t289;
    *(uint8_t*)0x7fff001fee23 = t290;
    *(uint8_t*)0x7fff001fee22 = t291;
    *(uint8_t*)0x7fff001fee21 = t292;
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
    *(uint8_t*)0x7fff001fef2f = t293;
    *(uint8_t*)0x7fff001fef2e = t294;
    *(uint8_t*)0x7fff001fef2d = t295;
    *(uint8_t*)0x7fff001fef2c = t296;
    *(uint8_t*)0x7fff001fef2b = t297;
    *(uint8_t*)0x7fff001fef2a = t298;
    *(uint8_t*)0x7fff001fef29 = t299;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t300;
    *(uint8_t*)0x7fff001fef3e = t301;
    *(uint8_t*)0x7fff001fef3d = t302;
    *(uint8_t*)0x7fff001fef3c = t303;
    *(uint8_t*)0x7fff001fef3b = t304;
    *(uint8_t*)0x7fff001fef3a = t305;
    *(uint8_t*)0x7fff001fef39 = t306;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t307;
    *(uint8_t*)0x7fff001fef46 = t308;
    *(uint8_t*)0x7fff001fef45 = t309;
    *(uint8_t*)0x7fff001fef44 = t310;
    *(uint8_t*)0x7fff001fef43 = t311;
    *(uint8_t*)0x7fff001fef42 = t312;
    *(uint8_t*)0x7fff001fef41 = t313;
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
    *(uint8_t*)0x7fff001fef67 = t314;
    *(uint8_t*)0x7fff001fef66 = t315;
    *(uint8_t*)0x7fff001fef65 = t316;
    *(uint8_t*)0x7fff001fef64 = t317;
    *(uint8_t*)0x7fff001fef63 = t318;
    *(uint8_t*)0x7fff001fef62 = t319;
    *(uint8_t*)0x7fff001fef61 = t320;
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
    *(uint8_t*)0x7fff001fef97 = t321;
    *(uint8_t*)0x7fff001fef96 = t322;
    *(uint8_t*)0x7fff001fef95 = t323;
    *(uint8_t*)0x7fff001fef94 = t324;
    *(uint8_t*)0x7fff001fef93 = t325;
    *(uint8_t*)0x7fff001fef92 = t326;
    *(uint8_t*)0x7fff001fef91 = t327;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t328;
    *(uint8_t*)0x7fff001fef9e = t329;
    *(uint8_t*)0x7fff001fef9d = t330;
    *(uint8_t*)0x7fff001fef9c = t331;
    *(uint8_t*)0x7fff001fef9b = t332;
    *(uint8_t*)0x7fff001fef9a = t333;
    *(uint8_t*)0x7fff001fef99 = t334;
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
    *(uint8_t*)0x7fff001fefb7 = t335;
    *(uint8_t*)0x7fff001fefb6 = t336;
    *(uint8_t*)0x7fff001fefb5 = t337;
    *(uint8_t*)0x7fff001fefb4 = t338;
    *(uint8_t*)0x7fff001fefb3 = t339;
    *(uint8_t*)0x7fff001fefb2 = t340;
    *(uint8_t*)0x7fff001fefb1 = t341;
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

    // 0x14040bfcd: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1418f009a: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1418f00ab: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1411008c4: push rbp
    *(uint8_t*)0x7fff001fee37 = t314;
    *(uint8_t*)0x7fff001fee36 = t315;
    *(uint8_t*)0x7fff001fee35 = t316;
    *(uint8_t*)0x7fff001fee34 = t317;
    *(uint8_t*)0x7fff001fee33 = t318;
    *(uint8_t*)0x7fff001fee32 = t319;
    *(uint8_t*)0x7fff001fee31 = t320;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1411008f6: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x9b3922af2a896639;

    // 0x141100909: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x9b3922af2a89663a;

    // 0x141100919: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v2840;

    // 0x14110091d: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x7f;
    *(uint8_t*)0x7fff001fedd4 = 0xff;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x1f;
    *(uint8_t*)0x7fff001fedd1 = 0xf0;
    *(uint64_t*)0x7fff001fedd0 = v2792;

    // 0x141100935: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v2836;

    // 0x141100945: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xf770289068699e0e;

    // 0x14110094f: mov qword ptr [rbp - 0x40], rdi
    *(uint64_t*)0x7fff001fedf0 = v2920;

    // 0x141100994: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x3676a05536284d64;

    // 0x141100a34: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t342;
    *(uint8_t*)0x7fff001fee0e = t343;
    *(uint8_t*)0x7fff001fee0d = t344;
    *(uint8_t*)0x7fff001fee0c = t345;
    *(uint8_t*)0x7fff001fee0b = t346;
    *(uint8_t*)0x7fff001fee0a = t347;
    *(uint8_t*)0x7fff001fee09 = t348;
    *(uint64_t*)0x7fff001fee08 = v3119;

    // 0x141100ac1: mov qword ptr [rbp - 0xa8], r12
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x7f;
    *(uint8_t*)0x7fff001fed8c = 0xff;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x1f;
    *(uint8_t*)0x7fff001fed89 = 0xee;
    *(uint64_t*)0x7fff001fed88 = v2673;

    // 0x141100b79: and eax, edx
    *(bytes<0>*)<sym> = t349;

    // 0x141100b7b: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t350;
    *(uint8_t*)0x7fff001fedce = t351;
    *(uint8_t*)0x7fff001fedcd = t352;
    *(uint8_t*)0x7fff001fedcc = t353;
    *(uint8_t*)0x7fff001fedcb = t354;
    *(uint8_t*)0x7fff001fedca = t355;
    *(uint8_t*)0x7fff001fedc9 = t356;
    *(uint64_t*)0x7fff001fedc8 = v3580;

    // 0x141100b7f: mov qword ptr [rbp - 0x18], rbx
    *(uint64_t*)0x7fff001fee18 = v3019;

    // 0x141100c3e: and edx, ebx
    *(bytes<0>*)<sym> = t357;

    // 0x141100c40: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed97 = t358;
    *(uint8_t*)0x7fff001fed96 = t359;
    *(uint8_t*)0x7fff001fed95 = t360;
    *(uint8_t*)0x7fff001fed94 = t361;
    *(uint8_t*)0x7fff001fed93 = t362;
    *(uint8_t*)0x7fff001fed92 = t363;
    *(uint8_t*)0x7fff001fed91 = t364;
    *(uint64_t*)0x7fff001fed90 = v3826;

    // 0x141100c94: cmp r13, rax
    *(bytes<0>*)<sym> = 0x4d26097ea5771ef0;

    // 0x141100ca8: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v3945;

    // 0x141100cc0: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v3985;

    // 0x141100ccb: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v4003;

    // 0x141100ce2: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = t365;
    *(uint8_t*)0x7fff001fed26 = t366;
    *(uint8_t*)0x7fff001fed25 = t367;
    *(uint8_t*)0x7fff001fed24 = t368;
    *(uint8_t*)0x7fff001fed23 = t369;
    *(uint8_t*)0x7fff001fed22 = t370;
    *(uint8_t*)0x7fff001fed21 = t371;
    *(uint64_t*)0x7fff001fed20 = v4039;

    // 0x141100d13: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = t372;
    *(uint8_t*)0x7fff001fed2e = t373;
    *(uint8_t*)0x7fff001fed2d = t374;
    *(uint8_t*)0x7fff001fed2c = t375;
    *(uint8_t*)0x7fff001fed2b = t376;
    *(uint8_t*)0x7fff001fed2a = t377;
    *(uint8_t*)0x7fff001fed29 = t378;
    *(uint64_t*)0x7fff001fed28 = v4075;

    // 0x141100d1d: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v4090;

    // 0x141100d25: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2f = t379;
    *(uint8_t*)0x7fff001fee2e = t380;
    *(uint8_t*)0x7fff001fee2d = t381;
    *(uint8_t*)0x7fff001fee2c = t382;
    *(uint8_t*)0x7fff001fee2b = t383;
    *(uint8_t*)0x7fff001fee2a = t384;
    *(uint8_t*)0x7fff001fee29 = t385;
    *(uint64_t*)0x7fff001fee28 = v4103;

    // 0x141100d2d: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = t386;
    *(uint8_t*)0x7fff001fed9e = t387;
    *(uint8_t*)0x7fff001fed9d = t388;
    *(uint8_t*)0x7fff001fed9c = t389;
    *(uint8_t*)0x7fff001fed9b = t390;
    *(uint8_t*)0x7fff001fed9a = t391;
    *(uint8_t*)0x7fff001fed99 = t392;
    *(uint64_t*)0x7fff001fed98 = v4116;

    // 0x141100d38: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x60;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x4;
    *(uint64_t*)0x7fff001fed38 = v4129;

    // 0x141100d46: mov qword ptr [rbp - 0xf0], r14
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x1;
    *(uint8_t*)0x7fff001fed43 = 0x40;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x3d;
    *(uint64_t*)0x7fff001fed40 = v4142;

    // 0x141100d54: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = t393;
    *(uint8_t*)0x7fff001fedc6 = t394;
    *(uint8_t*)0x7fff001fedc5 = t395;
    *(uint8_t*)0x7fff001fedc4 = t396;
    *(uint8_t*)0x7fff001fedc3 = t397;
    *(uint8_t*)0x7fff001fedc2 = t398;
    *(uint8_t*)0x7fff001fedc1 = t399;
    *(uint64_t*)0x7fff001fedc0 = v4155;

    // 0x141100d5f: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = t400;
    *(uint8_t*)0x7fff001fed6e = t401;
    *(uint8_t*)0x7fff001fed6d = t402;
    *(uint8_t*)0x7fff001fed6c = t403;
    *(uint8_t*)0x7fff001fed6b = t404;
    *(uint8_t*)0x7fff001fed6a = t405;
    *(uint8_t*)0x7fff001fed69 = t406;
    *(uint64_t*)0x7fff001fed68 = v4168;

    // 0x141100d6d: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t407;
    *(uint8_t*)0x7fff001fee26 = t408;
    *(uint8_t*)0x7fff001fee25 = t409;
    *(uint8_t*)0x7fff001fee24 = t410;
    *(uint8_t*)0x7fff001fee23 = t411;
    *(uint8_t*)0x7fff001fee22 = t412;
    *(uint8_t*)0x7fff001fee21 = t413;
    *(uint64_t*)0x7fff001fee20 = v4181;

    // 0x141100d7f: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v4196;

    // 0x141100e40: mov qword ptr [rbp - 0x38], r10
    *(uint64_t*)0x7fff001fedf8 = v2794;

    // 0x141100e7b: mov qword ptr [rcx + rax], rdx
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x1;
    *(uint8_t*)0x7fff001ff009 = 0x60;
    *(uint64_t*)0x7fff001ff008 = v4466;

    // 0x141100f55: mov qword ptr [rbp - 0xe8], r14
    *(uint8_t*)0x7fff001fed4f = 0xb2;
    *(uint8_t*)0x7fff001fed4e = 0x2d;
    *(uint8_t*)0x7fff001fed4d = 0xf4;
    *(uint8_t*)0x7fff001fed4c = 0xce;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0xc0;
    *(uint8_t*)0x7fff001fed49 = 0x88;
    *(uint64_t*)0x7fff001fed48 = v4725;

    // 0x141100f7e: mov qword ptr [rbp - 0xb8], r8
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v3638;

    // 0x141100fb1: cmp r14, rax
    *(bytes<0>*)<sym> = 0x22f127c953c68316;

    // 0x141100fc1: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v4852;

    // 0x141101010: mov qword ptr [rbp - 0x30], r13
    *(uint64_t*)0x7fff001fee00 = v4934;

    // 0x141101061: mov qword ptr [rbp - 0x88], rbx
    *(uint8_t*)0x7fff001fedaf = t414;
    *(uint8_t*)0x7fff001fedae = t415;
    *(uint8_t*)0x7fff001fedad = t416;
    *(uint8_t*)0x7fff001fedac = t417;
    *(uint8_t*)0x7fff001fedab = t418;
    *(uint8_t*)0x7fff001fedaa = t419;
    *(uint8_t*)0x7fff001feda9 = t420;
    *(uint64_t*)0x7fff001feda8 = v5059;

    // 0x141101079: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5087;

    // 0x1411010c3: mov qword ptr [rbp - 0x80], rbx
    *(uint64_t*)0x7fff001fedb0 = v5181;

    // 0x141101129: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t421;
    *(uint8_t*)0x7fff001fedf6 = t422;
    *(uint8_t*)0x7fff001fedf5 = t423;
    *(uint8_t*)0x7fff001fedf4 = t424;
    *(uint8_t*)0x7fff001fedf3 = t425;
    *(uint8_t*)0x7fff001fedf2 = t426;
    *(uint8_t*)0x7fff001fedf1 = t427;
    *(uint64_t*)0x7fff001fedf0 = v5303;

    // 0x141101138: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2f = t428;
    *(uint8_t*)0x7fff001fee2e = t429;
    *(uint8_t*)0x7fff001fee2d = t430;
    *(uint8_t*)0x7fff001fee2c = t431;
    *(uint8_t*)0x7fff001fee2b = t432;
    *(uint8_t*)0x7fff001fee2a = t433;
    *(uint8_t*)0x7fff001fee29 = t434;
    *(uint64_t*)0x7fff001fee28 = v5326;

    // 0x141101142: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t435;
    *(uint8_t*)0x7fff001fee1e = t436;
    *(uint8_t*)0x7fff001fee1d = t437;
    *(uint8_t*)0x7fff001fee1c = t438;
    *(uint8_t*)0x7fff001fee1b = t439;
    *(uint8_t*)0x7fff001fee1a = t440;
    *(uint8_t*)0x7fff001fee19 = t441;
    *(uint64_t*)0x7fff001fee18 = v5347;

    // 0x14110114a: mov ecx, r11d
    *(bytes<0>*)<sym> = t442;

    // 0x14110114d: and ecx, 0x67a238
    *(bytes<0>*)<sym> = t443;

    // 0x141101153: add ecx, ecx
    *(bytes<0>*)<sym> = t444;

    // 0x14110115a: lea r9d, [r11 + rdx]
    *(bytes<0>*)<sym> = t445;

    // 0x141101164: and r9d, r15d
    *(bytes<0>*)<sym> = t446;

    // 0x141101167: neg ecx
    *(bytes<0>*)<sym> = t447;

    // 0x141101169: add ecx, r11d
    *(bytes<0>*)<sym> = t448;

    // 0x14110116c: add ecx, 0x167a238
    *(bytes<0>*)<sym> = t449;

    // 0x141101172: and ecx, r15d
    *(bytes<0>*)<sym> = t450;

    // 0x141101183: and esi, 0x16e51fb
    *(bytes<0>*)<sym> = t451;

    // 0x14110118b: cmp r9d, edx
    *(bytes<0>*)<sym> = t452;

    // 0x141101193: cmp ecx, r9d
    *(bytes<0>*)<sym> = t453;

    // 0x14110119a: add r8d, ebx
    *(bytes<0>*)<sym> = t454;

    // 0x1411011a2: lea r9d, [r8 + rdx]
    *(bytes<0>*)<sym> = t455;

    // 0x1411011a9: sub r9d, esi
    *(bytes<0>*)<sym> = t456;

    // 0x1411011ac: sub r9d, edi
    *(bytes<0>*)<sym> = t457;

    // 0x1411011b9: and r10d, r15d
    *(bytes<0>*)<sym> = t458;

    // 0x1411011bc: and r14d, r15d
    *(bytes<0>*)<sym> = t459;

    // 0x1411011ca: and r11d, 0x2797
    *(bytes<0>*)<sym> = t460;

    // 0x1411011d4: test r8d, 0x1ffffff
    *(bytes<0>*)<sym> = t461;

    // 0x1411011df: and r15d, ebx
    *(bytes<0>*)<sym> = t462;

    // 0x1411011e5: cmp r10d, edx
    *(bytes<0>*)<sym> = t463;

    // 0x1411011ec: or r8d, r15d
    *(bytes<0>*)<sym> = t464;

    // 0x1411011f1: cmp r14d, r10d
    *(bytes<0>*)<sym> = t465;

    // 0x1411011f7: add esi, edi
    *(bytes<0>*)<sym> = t466;

    // 0x1411011f9: neg esi
    *(bytes<0>*)<sym> = t467;

    // 0x1411011fd: test esi, 0x1ffffff
    *(bytes<0>*)<sym> = t468;

    // 0x141101206: and ebx, edi
    *(bytes<0>*)<sym> = t469;

    // 0x141101208: or ebx, edx
    *(bytes<0>*)<sym> = t470;

    // 0x14110120a: add ebx, r11d
    *(bytes<0>*)<sym> = t471;

    // 0x14110120d: add r8d, r9d
    *(bytes<0>*)<sym> = t472;

    // 0x141101210: sub r8d, ebx
    *(bytes<0>*)<sym> = t473;

    // 0x141101213: add r8d, 0x33cb
    *(bytes<0>*)<sym> = t474;

    // 0x14110128e: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = t475;
    *(uint8_t*)0x7fff001fee2e = t476;
    *(uint8_t*)0x7fff001fee2d = t477;
    *(uint8_t*)0x7fff001fee2c = t478;
    *(uint8_t*)0x7fff001fee2b = t479;
    *(uint8_t*)0x7fff001fee2a = t480;
    *(uint8_t*)0x7fff001fee29 = t481;
    *(uint64_t*)0x7fff001fee28 = v5896;

    // 0x1411012d4: mov qword ptr [rbp - 0x78], rcx
    *(uint64_t*)0x7fff001fedb8 = v5972;

    // 0x1411012f3: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v6014;

    // 0x14110130e: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = t482;
    *(uint8_t*)0x7fff001fed9e = t483;
    *(uint8_t*)0x7fff001fed9d = t484;
    *(uint8_t*)0x7fff001fed9c = t485;
    *(uint8_t*)0x7fff001fed9b = t486;
    *(uint8_t*)0x7fff001fed9a = t487;
    *(uint8_t*)0x7fff001fed99 = t488;
    *(uint64_t*)0x7fff001fed98 = v6045;

    // 0x14110131d: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = t489;
    *(uint8_t*)0x7fff001fed86 = t490;
    *(uint8_t*)0x7fff001fed85 = t491;
    *(uint8_t*)0x7fff001fed84 = t492;
    *(uint8_t*)0x7fff001fed83 = t493;
    *(uint8_t*)0x7fff001fed82 = t494;
    *(uint8_t*)0x7fff001fed81 = t495;
    *(uint64_t*)0x7fff001fed80 = v6066;

    // 0x141101365: cmp r11d, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141101398: cmp qword ptr [rbp - 0x78], rbx
    *(bytes<0>*)<sym> = v5972;

    // 0x1411013c2: cmp rcx, rbx
    *(bytes<0>*)<sym> = v6090;

    // 0x1411013eb: cmp edx, r13d
    *(bytes<0>*)<sym> = 0xefe44c;

    // 0x141101420: cmp edx, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x14110142c: test ecx, 0x1ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14110143d: cmp esi, edi
    *(bytes<0>*)<sym> = 0xa25af9;

    // 0x14110144a: mov qword ptr [rcx], rsi
    *(uint8_t*)0x7fff001fee47 = t496;
    *(uint8_t*)0x7fff001fee46 = t497;
    *(uint8_t*)0x7fff001fee45 = t498;
    *(uint8_t*)0x7fff001fee44 = t499;
    *(uint8_t*)0x7fff001fee43 = t500;
    *(uint8_t*)0x7fff001fee42 = t501;
    *(uint8_t*)0x7fff001fee41 = t502;
    *(uint64_t*)0x7fff001fee40 = v6546;

    // 0x141101455: mov qword ptr [rcx + 8], rsi
    *(uint8_t*)0x7fff001fee4f = t503;
    *(uint8_t*)0x7fff001fee4e = t504;
    *(uint8_t*)0x7fff001fee4d = t505;
    *(uint8_t*)0x7fff001fee4c = t506;
    *(uint8_t*)0x7fff001fee4b = t507;
    *(uint8_t*)0x7fff001fee4a = t508;
    *(uint8_t*)0x7fff001fee49 = t509;
    *(uint64_t*)0x7fff001fee48 = v6567;

    // 0x14110147f: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t510;
    *(uint8_t*)0x7fff001fee0e = t511;
    *(uint8_t*)0x7fff001fee0d = t512;
    *(uint8_t*)0x7fff001fee0c = t513;
    *(uint8_t*)0x7fff001fee0b = t514;
    *(uint8_t*)0x7fff001fee0a = t515;
    *(uint8_t*)0x7fff001fee09 = t516;
    *(uint64_t*)0x7fff001fee08 = v6621;

    // 0x1411014a2: mov qword ptr [rbp - 0xd8], rdx
    *(uint8_t*)0x7fff001fed5f = t517;
    *(uint8_t*)0x7fff001fed5e = t518;
    *(uint8_t*)0x7fff001fed5d = t519;
    *(uint8_t*)0x7fff001fed5c = t520;
    *(uint8_t*)0x7fff001fed5b = t521;
    *(uint8_t*)0x7fff001fed5a = t522;
    *(uint8_t*)0x7fff001fed59 = t523;
    *(uint64_t*)0x7fff001fed58 = v6656;

    // 0x1411014ac: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = t524;
    *(uint8_t*)0x7fff001fed56 = t525;
    *(uint8_t*)0x7fff001fed55 = t526;
    *(uint8_t*)0x7fff001fed54 = t527;
    *(uint8_t*)0x7fff001fed53 = t528;
    *(uint8_t*)0x7fff001fed52 = t529;
    *(uint8_t*)0x7fff001fed51 = t530;
    *(uint64_t*)0x7fff001fed50 = v6669;

    // 0x1411014c4: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0xbf;
    *(uint8_t*)0x7fff001fedfe = 0x4c;
    *(uint8_t*)0x7fff001fedfd = 0x93;
    *(uint8_t*)0x7fff001fedfc = 0xf2;
    *(uint8_t*)0x7fff001fedfb = 0xc6;
    *(uint8_t*)0x7fff001fedfa = 0x1f;
    *(uint8_t*)0x7fff001fedf9 = 0xe;
    *(uint64_t*)0x7fff001fedf8 = v6690;

    // 0x1411014f2: mov qword ptr [rbp - 8], r10
    *(uint8_t*)0x7fff001fee2f = 0x40;
    *(uint8_t*)0x7fff001fee2e = 0xb3;
    *(uint8_t*)0x7fff001fee2d = 0xec;
    *(uint8_t*)0x7fff001fee2c = 0xc;
    *(uint8_t*)0x7fff001fee2b = 0x3a;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0xe1;
    *(uint64_t*)0x7fff001fee28 = v6714;

    // 0x1411014fc: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t531;
    *(uint8_t*)0x7fff001fedc6 = t532;
    *(uint8_t*)0x7fff001fedc5 = t533;
    *(uint8_t*)0x7fff001fedc4 = t534;
    *(uint8_t*)0x7fff001fedc3 = t535;
    *(uint8_t*)0x7fff001fedc2 = t536;
    *(uint8_t*)0x7fff001fedc1 = t537;
    *(uint64_t*)0x7fff001fedc0 = v6742;

    // 0x141101532: mov qword ptr [rbp - 0x10], r9
    *(uint8_t*)0x7fff001fee27 = t538;
    *(uint8_t*)0x7fff001fee26 = t539;
    *(uint8_t*)0x7fff001fee25 = t540;
    *(uint8_t*)0x7fff001fee24 = t541;
    *(uint8_t*)0x7fff001fee23 = t542;
    *(uint8_t*)0x7fff001fee22 = t543;
    *(uint8_t*)0x7fff001fee21 = t544;
    *(uint64_t*)0x7fff001fee20 = v6836;

    // 0x14110154f: mov qword ptr [rbp - 0x78], rsi
    *(uint8_t*)0x7fff001fedbf = 0xe1;
    *(uint8_t*)0x7fff001fedbe = 0x1;
    *(uint8_t*)0x7fff001fedbd = 0x39;
    *(uint8_t*)0x7fff001fedbc = 0xfb;
    *(uint8_t*)0x7fff001fedbb = 0xb4;
    *(uint8_t*)0x7fff001fedba = 0x50;
    *(uint8_t*)0x7fff001fedb9 = 0xa9;
    *(uint64_t*)0x7fff001fedb8 = v6869;

    // 0x141101560: mov qword ptr [rbp - 0x18], r8
    *(uint8_t*)0x7fff001fee1f = 0xd;
    *(uint8_t*)0x7fff001fee1e = 0x96;
    *(uint8_t*)0x7fff001fee1d = 0x38;
    *(uint8_t*)0x7fff001fee1c = 0xd0;
    *(uint8_t*)0x7fff001fee1b = 0x80;
    *(uint8_t*)0x7fff001fee1a = 0xec;
    *(uint8_t*)0x7fff001fee19 = 0x8e;
    *(uint64_t*)0x7fff001fee18 = v6886;

    // 0x1411015ba: mov qword ptr [rbp - 0x30], rsi
    *(uint8_t*)0x7fff001fee07 = 0x53;
    *(uint8_t*)0x7fff001fee06 = 0x7f;
    *(uint8_t*)0x7fff001fee05 = 0xb7;
    *(uint8_t*)0x7fff001fee04 = 0x62;
    *(uint8_t*)0x7fff001fee03 = 0xc4;
    *(uint8_t*)0x7fff001fee02 = 0xe6;
    *(uint8_t*)0x7fff001fee01 = 0x5c;
    *(uint64_t*)0x7fff001fee00 = v6979;

    // 0x1411015d3: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = t545;
    *(uint8_t*)0x7fff001fedae = t546;
    *(uint8_t*)0x7fff001fedad = t547;
    *(uint8_t*)0x7fff001fedac = t548;
    *(uint8_t*)0x7fff001fedab = t549;
    *(uint8_t*)0x7fff001fedaa = t550;
    *(uint8_t*)0x7fff001feda9 = t551;
    *(uint64_t*)0x7fff001feda8 = v7012;

    // 0x14110163f: mov qword ptr [rbp - 0xd0], rdi
    *(uint8_t*)0x7fff001fed67 = t552;
    *(uint8_t*)0x7fff001fed66 = t553;
    *(uint8_t*)0x7fff001fed65 = t554;
    *(uint8_t*)0x7fff001fed64 = t555;
    *(uint8_t*)0x7fff001fed63 = t556;
    *(uint8_t*)0x7fff001fed62 = t557;
    *(uint8_t*)0x7fff001fed61 = t558;
    *(uint64_t*)0x7fff001fed60 = v7113;

    // 0x14110164a: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v7154;

    // 0x141101663: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v7189;

    // 0x14110166b: mov qword ptr [rbp - 0x80], r15
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v7204;

    // 0x141101673: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v7219;

    // 0x1411016c9: mov qword ptr [r11 + 0x30], r9
    *(uint8_t*)0x7fff001fee77 = t559;
    *(uint8_t*)0x7fff001fee76 = t560;
    *(uint8_t*)0x7fff001fee75 = t561;
    *(uint8_t*)0x7fff001fee74 = t562;
    *(uint8_t*)0x7fff001fee73 = t563;
    *(uint8_t*)0x7fff001fee72 = t564;
    *(uint8_t*)0x7fff001fee71 = t565;
    *(uint64_t*)0x7fff001fee70 = v7317;

    // 0x141101736: mov qword ptr [r11 + 0x48], rax
    *(uint8_t*)0x7fff001fee8f = t566;
    *(uint8_t*)0x7fff001fee8e = t567;
    *(uint8_t*)0x7fff001fee8d = t568;
    *(uint8_t*)0x7fff001fee8c = t569;
    *(uint8_t*)0x7fff001fee8b = t570;
    *(uint8_t*)0x7fff001fee8a = t571;
    *(uint8_t*)0x7fff001fee89 = t572;
    *(uint64_t*)0x7fff001fee88 = v7431;

    // 0x141101761: mov qword ptr [r11 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v7466;

    // 0x14110176f: mov qword ptr [r11 + 0x100], rax
    *(uint8_t*)0x7fff001fef47 = t573;
    *(uint8_t*)0x7fff001fef46 = t574;
    *(uint8_t*)0x7fff001fef45 = t575;
    *(uint8_t*)0x7fff001fef44 = t576;
    *(uint8_t*)0x7fff001fef43 = t577;
    *(uint8_t*)0x7fff001fef42 = t578;
    *(uint8_t*)0x7fff001fef41 = t579;
    *(uint64_t*)0x7fff001fef40 = v7481;

    // 0x1411017c6: mov qword ptr [r11 + 0x150], rcx
    *(uint8_t*)0x7fff001fef97 = t580;
    *(uint8_t*)0x7fff001fef96 = t581;
    *(uint8_t*)0x7fff001fef95 = t582;
    *(uint8_t*)0x7fff001fef94 = t583;
    *(uint8_t*)0x7fff001fef93 = t584;
    *(uint8_t*)0x7fff001fef92 = t585;
    *(uint8_t*)0x7fff001fef91 = t586;
    *(uint64_t*)0x7fff001fef90 = v7584;

    // 0x1411017e0: mov qword ptr [r11 + 0x170], r10
    *(uint8_t*)0x7fff001fefb7 = t587;
    *(uint8_t*)0x7fff001fefb6 = t588;
    *(uint8_t*)0x7fff001fefb5 = t589;
    *(uint8_t*)0x7fff001fefb4 = t590;
    *(uint8_t*)0x7fff001fefb3 = t591;
    *(uint8_t*)0x7fff001fefb2 = t592;
    *(uint8_t*)0x7fff001fefb1 = t593;
    *(uint64_t*)0x7fff001fefb0 = v7627;

    // 0x1411017fc: mov qword ptr [r11 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t594;
    *(uint8_t*)0x7fff001fefde = t595;
    *(uint8_t*)0x7fff001fefdd = t596;
    *(uint8_t*)0x7fff001fefdc = t597;
    *(uint8_t*)0x7fff001fefdb = t598;
    *(uint8_t*)0x7fff001fefda = t599;
    *(uint8_t*)0x7fff001fefd9 = t600;
    *(uint64_t*)0x7fff001fefd8 = v7664;

    // 0x14110180e: mov qword ptr [r11 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v7685;

    // 0x1404537c1: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x45;
    *(uint8_t*)0x7fff001fee39 = 0x37;
    *(uint64_t*)0x7fff001fee38 = 0x1404537c6;

    // 0x1404537ce: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x45;
    *(uint8_t*)0x7fff001feff9 = 0x37;
    *(uint64_t*)0x7fff001feff8 = 0x1404537d2;

    // 0x140016030: push r14
    *(uint8_t*)0x7fff001feff7 = t601;
    *(uint8_t*)0x7fff001feff6 = t602;
    *(uint8_t*)0x7fff001feff5 = t603;
    *(uint8_t*)0x7fff001feff4 = t604;
    *(uint8_t*)0x7fff001feff3 = t605;
    *(uint8_t*)0x7fff001feff2 = t606;
    *(uint8_t*)0x7fff001feff1 = t607;
    *(uint64_t*)0x7fff001feff0 = v7824;

    // 0x140016032: push rsi
    *(uint8_t*)0x7fff001fefef = t608;
    *(uint8_t*)0x7fff001fefee = t609;
    *(uint8_t*)0x7fff001fefed = t610;
    *(uint8_t*)0x7fff001fefec = t611;
    *(uint8_t*)0x7fff001fefeb = t612;
    *(uint8_t*)0x7fff001fefea = t613;
    *(uint8_t*)0x7fff001fefe9 = t614;
    *(uint64_t*)0x7fff001fefe8 = v7832;

    // 0x140016033: push rdi
    *(uint8_t*)0x7fff001fefe7 = t615;
    *(uint8_t*)0x7fff001fefe6 = t616;
    *(uint8_t*)0x7fff001fefe5 = t617;
    *(uint8_t*)0x7fff001fefe4 = t618;
    *(uint8_t*)0x7fff001fefe3 = t619;
    *(uint8_t*)0x7fff001fefe2 = t620;
    *(uint8_t*)0x7fff001fefe1 = t621;
    *(uint64_t*)0x7fff001fefe0 = v7864;

    // 0x140016034: push rbx
    *(uint8_t*)0x7fff001fefdf = t622;
    *(uint8_t*)0x7fff001fefde = t623;
    *(uint8_t*)0x7fff001fefdd = t624;
    *(uint8_t*)0x7fff001fefdc = t625;
    *(uint8_t*)0x7fff001fefdb = t626;
    *(uint8_t*)0x7fff001fefda = t627;
    *(uint8_t*)0x7fff001fefd9 = t628;
    *(uint64_t*)0x7fff001fefd8 = v7862;

    // 0x140016075: mov qword ptr [rsi], r8
    *(uint8_t*)0x7fff001ff0e7 = t629;
    *(uint8_t*)0x7fff001ff0e6 = t630;
    *(uint8_t*)0x7fff001ff0e5 = t631;
    *(uint8_t*)0x7fff001ff0e4 = t632;
    *(uint8_t*)0x7fff001ff0e3 = t633;
    *(uint8_t*)0x7fff001ff0e2 = t634;
    *(uint8_t*)0x7fff001ff0e1 = t635;
    *(uint64_t*)0x7fff001ff0e0 = v7818;

    // 0x1400160b0: call rax
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x1;
    *(uint8_t*)0x7fff001fefa9 = 0x60;
    *(uint64_t*)0x7fff001fefa8 = 0x1400160b2;

    // 0x32d9e8de9b333fe2: add byte ptr [rax], al
    *(uint8_t*)0x32d9e8de9b333fe2 = t636;
    *(uint8_t*)0x32d9e8de9b333fe2 = t636;

    // 0x32d9e8de9b333fe4: add byte ptr [rax], al
    *(uint8_t*)0x32d9e8de9b333fe2 = t637;
    *(uint8_t*)0x32d9e8de9b333fe2 = t637;

    // 0x32d9e8de9b333fe6: add byte ptr [rax], al
    *(uint8_t*)0x32d9e8de9b333fe2 = t638;
    *(uint8_t*)0x32d9e8de9b333fe2 = t638;

    // 0x32d9e8de9b333fe8: add byte ptr [rax], al
    *(uint8_t*)0x32d9e8de9b333fe2 = t639;
    *(uint8_t*)0x32d9e8de9b333fe2 = t639;

    // 0x32d9e8de9b333fea: add byte ptr [rax], al
    *(uint8_t*)0x32d9e8de9b333fe2 = t640;
    *(uint8_t*)0x32d9e8de9b333fe2 = t640;

    // 0x32d9e8de9b333fec: add byte ptr [rax], al
    *(uint8_t*)0x32d9e8de9b333fe2 = t641;
    *(uint8_t*)0x32d9e8de9b333fe2 = t641;

    // 0x32d9e8de9b333fee: add byte ptr [rax], al
    *(uint8_t*)0x32d9e8de9b333fe2 = t642;
    *(uint8_t*)0x32d9e8de9b333fe2 = t642;

    // 0x32d9e8de9b333ff0: add byte ptr [rax], al
    *(uint8_t*)0x32d9e8de9b333fe2 = t643;
    *(uint8_t*)0x32d9e8de9b333fe2 = t643;

    // 0x32d9e8de9b333ff2: add byte ptr [rax], al
    *(uint8_t*)0x32d9e8de9b333fe2 = t644;
    *(uint8_t*)0x32d9e8de9b333fe2 = t644;

    // 0x32d9e8de9b333ff4: add byte ptr [rax], al
    *(uint8_t*)0x32d9e8de9b333fe2 = t645;
    *(uint8_t*)0x32d9e8de9b333fe2 = t645;

    // 0x32d9e8de9b333ff6: add byte ptr [rax], al
    *(uint8_t*)0x32d9e8de9b333fe2 = t646;
    *(uint8_t*)0x32d9e8de9b333fe2 = t646;

    // 0x32d9e8de9b333ff8: add byte ptr [rax], al
    *(uint8_t*)0x32d9e8de9b333fe2 = t647;
    *(uint8_t*)0x32d9e8de9b333fe2 = t647;

    // 0x32d9e8de9b333ffa: add byte ptr [rax], al
    *(uint8_t*)0x32d9e8de9b333fe2 = t648;
    *(uint8_t*)0x32d9e8de9b333fe2 = t648;

    // 0x32d9e8de9b333ffc: add byte ptr [rax], al
    *(uint8_t*)0x32d9e8de9b333fe2 = t649;
    *(uint8_t*)0x32d9e8de9b333fe2 = t649;

    // 0x32d9e8de9b333ffe: add byte ptr [rax], al
    *(uint8_t*)0x32d9e8de9b333fe2 = t650;
    *(uint8_t*)0x32d9e8de9b333fe2 = t650;

    // 0x32d9e8de9b334000: add byte ptr [rax], al
    *(uint8_t*)0x32d9e8de9b333fe2 = t651;
    *(uint8_t*)0x32d9e8de9b333fe2 = t651;

    // 0x32d9e8de9b334002: add byte ptr [rax], al
    *(uint8_t*)0x32d9e8de9b333fe2 = t652;
    *(uint8_t*)0x32d9e8de9b333fe2 = t652;

    // 0x32d9e8de9b334004: add byte ptr [rax], al
    *(uint8_t*)0x32d9e8de9b333fe2 = t653;
    *(uint8_t*)0x32d9e8de9b333fe2 = t653;

    // 0x32d9e8de9b334006: add byte ptr [rax], al
    *(uint8_t*)0x32d9e8de9b333fe2 = t654;
    *(uint8_t*)0x32d9e8de9b333fe2 = t654;

    // 0x32d9e8de9b334008: add byte ptr [rax], al
    *(uint8_t*)0x32d9e8de9b333fe2 = t655;
    *(uint8_t*)0x32d9e8de9b333fe2 = t655;

    // 0x32d9e8de9b33400a: add byte ptr [rax], al
    *(uint8_t*)0x32d9e8de9b333fe2 = t656;
    *(uint8_t*)0x32d9e8de9b333fe2 = t656;

    // 0x32d9e8de9b33400c: add byte ptr [rax], al
    *(uint8_t*)0x32d9e8de9b333fe2 = t657;
    *(uint8_t*)0x32d9e8de9b333fe2 = t657;

    // 0x32d9e8de9b33400e: add byte ptr [rax], al
    *(uint8_t*)0x32d9e8de9b333fe2 = t658;
    *(uint8_t*)0x32d9e8de9b333fe2 = t658;

    // 0x32d9e8de9b334010: add byte ptr [rax], al
    *(uint8_t*)0x32d9e8de9b333fe2 = t659;
    *(uint8_t*)0x32d9e8de9b333fe2 = t659;

    // 0x32d9e8de9b334012: add byte ptr [rax], al
    *(uint8_t*)0x32d9e8de9b333fe2 = t660;
    *(uint8_t*)0x32d9e8de9b333fe2 = t660;

    // 0x32d9e8de9b334014: add byte ptr [rax], al
    *(uint8_t*)0x32d9e8de9b333fe2 = t661;
    *(uint8_t*)0x32d9e8de9b333fe2 = t661;

    // 0x32d9e8de9b334016: add byte ptr [rax], al
    *(uint8_t*)0x32d9e8de9b333fe2 = t662;
    *(uint8_t*)0x32d9e8de9b333fe2 = t662;

    // 0x32d9e8de9b334018: add byte ptr [rax], al
    *(uint8_t*)0x32d9e8de9b333fe2 = t663;
    *(uint8_t*)0x32d9e8de9b333fe2 = t663;

    // 0x32d9e8de9b33401a: add byte ptr [rax], al
    *(uint8_t*)0x32d9e8de9b333fe2 = t664;
    *(uint8_t*)0x32d9e8de9b333fe2 = t664;

    // 0x32d9e8de9b33401c: add byte ptr [rax], al
    *(uint8_t*)0x32d9e8de9b333fe2 = t665;
    *(uint8_t*)0x32d9e8de9b333fe2 = t665;

    // 0x32d9e8de9b33401e: add byte ptr [rax], al
    *(uint8_t*)0x32d9e8de9b333fe2 = t666;
    *(uint8_t*)0x32d9e8de9b333fe2 = t666;

    // 0x32d9e8de9b334020: add byte ptr [rax], al
    *(uint8_t*)0x32d9e8de9b333fe2 = t667;
    *(uint8_t*)0x32d9e8de9b333fe2 = t667;

    // 0x32d9e8de9b334022: add byte ptr [rax], al
    *(uint8_t*)0x32d9e8de9b333fe2 = t668;
    *(uint8_t*)0x32d9e8de9b333fe2 = t668;

    // 0x32d9e8de9b334024: add byte ptr [rax], al
    *(uint8_t*)0x32d9e8de9b333fe2 = t669;
    *(uint8_t*)0x32d9e8de9b333fe2 = t669;

    // 0x32d9e8de9b334026: add byte ptr [rax], al
    *(uint8_t*)0x32d9e8de9b333fe2 = t670;
    *(uint8_t*)0x32d9e8de9b333fe2 = t670;

    // 0x32d9e8de9b334028: add byte ptr [rax], al
    *(uint8_t*)0x32d9e8de9b333fe2 = t671;
    *(uint8_t*)0x32d9e8de9b333fe2 = t671;

    // 0x32d9e8de9b33402a: add byte ptr [rax], al
    *(uint8_t*)0x32d9e8de9b333fe2 = t672;
    *(uint8_t*)0x32d9e8de9b333fe2 = t672;

    // 0x32d9e8de9b33402c: add byte ptr [rax], al
    *(uint8_t*)0x32d9e8de9b333fe2 = t673;
    *(uint8_t*)0x32d9e8de9b333fe2 = t673;

    // 0x32d9e8de9b33402e: add byte ptr [rax], al
    *(uint8_t*)0x32d9e8de9b333fe2 = t674;
    *(uint8_t*)0x32d9e8de9b333fe2 = t674;

    // 0x32d9e8de9b334030: add byte ptr [rax], al
    *(uint8_t*)0x32d9e8de9b333fe2 = t675;
    *(uint8_t*)0x32d9e8de9b333fe2 = t675;

    // 0x32d9e8de9b334032: add byte ptr [rax], al
    *(uint8_t*)0x32d9e8de9b333fe2 = t676;
    *(uint8_t*)0x32d9e8de9b333fe2 = t676;

    // 0x32d9e8de9b334034: add byte ptr [rax], al
    *(uint8_t*)0x32d9e8de9b333fe2 = t677;
    *(uint8_t*)0x32d9e8de9b333fe2 = t677;

    // 0x32d9e8de9b334036: add byte ptr [rax], al
    *(uint8_t*)0x32d9e8de9b333fe2 = t678;
    *(uint8_t*)0x32d9e8de9b333fe2 = t678;
```
