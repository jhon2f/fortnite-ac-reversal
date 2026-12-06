# Devirtualized pseudocode — chain driver_1403c7a26

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403c7a26` |
| seed | `0xa7a8cc91f756b947` |
| insns_emulated | `3443` |
| expected_insns | `996` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xde6094d4e1c0cbef` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 924 |
| raw mem_writes | 5970 |
| stmts after lifting | 2208 |
| constant-only writes before fold | 1195 |
| constant-only writes after fold  | 1195 |
| byte-stores coalesced | 120 |
| stmts killed by DCE | 603 |
| CSE duplicate RHS avoided | 63 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.67 |

## Final register state (meta.final_regs)

```
   rax = 0xde6094d4e1c0b94d
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0xde6094d4e1c0cbf1
```

## CSE common sub-expressions

```
    t1 = (v2929 - v2838)
    t2 = (v2941 - v2909)
    t3 = (v2951 + v2943)
    t4 = (v2909 + v2838)
    t5 = (v2965 + v2961)
    t6 = (v2990 + v2838)
    t7 = (v2992 + v2983)
    t8 = (v3214 - v3047)
    t9 = (v3224 - v3207)
   t10 = (v3234 + v3226)
   t11 = (v3207 + v3047)
   t12 = (v3248 + v3244)
   t13 = (v3284 - v3277)
   t14 = (v3294 + v3286)
   t15 = (v3277 + v2838)
   t16 = (v3321 + v3304)
   t17 = zext<?>(v3340)
   t18 = (v3359 - v3352)
   t19 = (v3369 + v3361)
   t20 = (v3352 + v3047)
   t21 = (v3383 + v3379)
   t22 = zext<?>(v3401)
   t23 = (v2933 - v3417)
   t24 = (v3432 + v3424)
   t25 = (v3417 + v3308)
   t26 = (v3446 + v3442)
   t27 = (v3462 - v3464)
   t28 = (v3216 + v3588)
   t29 = (v3588 - v3047)
   t30 = (v3619 + v3140)
   t31 = (v3627 - v3604)
   t32 = (v3579 + v3047)
   t33 = (v3643 + v3604)
   t34 = (v5116 ^ v5112)
   t35 = (v5118 * v5112)
   t36 = (v5129 >> 0x3c)
   t37 = (v5138 >> 0x20)
   t38 = (v5140 >> (zext<64>(extract<7:0>(v5131)) & 0x3f))
   t39 = (v5147 ^ v5125)
   t40 = (v5165 ^ v5163)
   t41 = (v5167 * v5163)
   t42 = (v5178 >> 0x3c)
   t43 = (v5187 >> 0x20)
   t44 = (v5189 >> (zext<64>(extract<7:0>(v5180)) & 0x3f))
   t45 = (v5161 * v5112)
   t46 = (v5196 ^ v5174)
   t47 = (v5207 * v5163)
   t48 = (v5220 ^ v5218)
   t49 = (v5222 * v5218)
   t50 = (v5233 >> 0x3c)
   t51 = (v5242 >> 0x20)
   t52 = (v5244 >> (zext<64>(extract<7:0>(v5235)) & 0x3f))
   t53 = (v5251 ^ v5229)
   t54 = (v5258 * v5218)
   t55 = (v5265 ^ v5214)
   t56 = (v5276 ^ v5269)
   t57 = (v5287 ^ v5285)
   t58 = (v5289 * v5285)
   t59 = (v5300 >> 0x3c)
   t60 = (v5309 >> 0x20)
   t61 = (v5311 >> (zext<64>(extract<7:0>(v5302)) & 0x3f))
   t62 = (v5318 ^ v5296)
   t63 = (v5325 * v5285)
   t64 = (v5332 ^ v5214)
   t65 = (v5343 ^ v5336)
   t66 = (v5203 ^ v5214)
   t67 = (v5370 + v5352)
   t68 = (v5345 | v5278)
   t69 = concat(0x0, ((v5392 == 1) ? 0x1 : 0x0))
   t70 = (v5398 ^ v5396)
   t71 = (v5400 * v5396)
   t72 = (v5411 >> 0x3c)
   t73 = (v5420 >> 0x20)
   t74 = (v5422 >> (zext<64>(extract<7:0>(v5413)) & 0x3f))
   t75 = (v5429 ^ v5407)
   t76 = (v5436 * v5396)
   t77 = (v5443 ^ v5214)
   t78 = concat(0x0, ((v5469 == 1) ? 0x1 : 0x0))
   t79 = zext<?>(v5523)
   t80 = (v5372 * v5531)
   t81 = (v5708 - v5691)
   t82 = (v5731 + v5691)
   t83 = (v5935 - v5942)
   t84 = (v5958 + v5950)
   t85 = (v5972 ^ v5968)
   t86 = (v5974 * v5968)
   t87 = (v5985 >> 0x3c)
   t88 = (v5994 >> 0x20)
   t89 = (v5996 >> (zext<64>(extract<7:0>(v5987)) & 0x3f))
   t90 = (v6003 ^ v5981)
   t91 = (v6022 * v5968)
   t92 = (v6035 ^ v6033)
   t93 = (v6037 * v6033)
   t94 = (v6048 >> 0x3c)
   t95 = (v6057 >> 0x20)
   t96 = (v6059 >> (zext<64>(extract<7:0>(v6050)) & 0x3f))
   t97 = (v6066 ^ v6044)
   t98 = (v6073 * v6033)
   t99 = (v6029 ^ v6080)
  t100 = (v6093 ^ v6091)
  t101 = (v6095 * v6091)
  t102 = (v6106 >> 0x3c)
  t103 = (v6115 >> 0x20)
  t104 = (v6117 >> (zext<64>(extract<7:0>(v6108)) & 0x3f))
  t105 = (v6131 ^ v6084)
  t106 = (v6124 ^ v6102)
  t107 = (v6140 * v6091)
  t108 = (v6147 ^ v6080)
  t109 = (v6158 ^ v6151)
  t110 = (v6189 - v6014)
  t111 = (v6160 | v6133)
  t112 = concat(extract<63:8>(v6218), ((v6223 == 1) ? 0x1 : 0x0))
  t113 = (v6229 ^ v6227)
  t114 = (v6231 * v6227)
  t115 = (v6242 >> 0x3c)
  t116 = (v6251 >> 0x20)
  t117 = (v6253 >> (zext<64>(extract<7:0>(v6244)) & 0x3f))
  t118 = concat(extract<63:8>(v6218), (((v6223 == 1) ? 0x1 : 0x0) & 0x1))
  t119 = (v6260 ^ v6238)
  t120 = (v6274 * v6227)
  t121 = (v6281 ^ v6080)
  t122 = concat(0x0, ((v6307 == 1) ? 0x1 : 0x0))
  t123 = (v6315 ^ v6313)
  t124 = (v6317 * v6313)
  t125 = (v6328 >> 0x3c)
  t126 = (v6337 >> 0x20)
  t127 = (v6339 >> (zext<64>(extract<7:0>(v6330)) & 0x3f))
  t128 = zext<?>(v6354)
  t129 = zext<?>(v6357)
  t130 = (v6346 ^ v6324)
  t131 = (v6378 * v6313)
  t132 = (v6385 ^ v6080)
  t133 = (v6407 - v6014)
  t134 = (v6409 - v6216)
  t135 = (v6438 + v6430)
  t136 = (v6463 ^ v6459)
  t137 = (v6465 * v6459)
  t138 = (v6476 >> 0x3c)
  t139 = (v6485 >> 0x20)
  t140 = (v6487 >> (zext<64>(extract<7:0>(v6478)) & 0x3f))
  t141 = (v6494 ^ v6472)
  t142 = (v6510 ^ v6508)
  t143 = (v6512 * v6508)
  t144 = (v6523 >> 0x3c)
  t145 = (v6532 >> 0x20)
  t146 = (v6534 >> (zext<64>(extract<7:0>(v6525)) & 0x3f))
  t147 = (v6501 * v6459)
  t148 = (v6541 ^ v6519)
  t149 = (v6552 * v6508)
  t150 = (v6440 * v6365)
  t151 = (v6417 + v6563)
  t152 = (v6567 + v6014)
  t153 = (v6577 - v6569)
  t154 = (v6559 ^ v6548)
  t155 = concat(extract<63:8>(v6417), ((v6619 == 1) ? 0x1 : 0x0))
  t156 = (v6646 ^ v6644)
  t157 = (v6648 * v6644)
  t158 = (v6659 >> 0x3c)
  t159 = (v6668 >> 0x20)
  t160 = (v6670 >> (zext<64>(extract<7:0>(v6661)) & 0x3f))
  t161 = (v6677 ^ v6655)
  t162 = (v6701 * v6644)
  t163 = (v6708 ^ v6548)
  t164 = concat(extract<63:8>(v6365), ((v6727 == 1) ? 0x1 : 0x0))
  t165 = (v6737 ^ v6735)
  t166 = (v6739 * v6735)
  t167 = (v6750 >> 0x3c)
  t168 = (v6759 >> 0x20)
  t169 = (v6761 >> (zext<64>(extract<7:0>(v6752)) & 0x3f))
  t170 = (v6768 ^ v6746)
  t171 = (v6775 * v6735)
  t172 = (v6782 ^ v6548)
  t173 = concat(0xa8ce35b68892a2, ((v6801 == 1) ? 0x1 : 0x0))
  t174 = (v6461 ^ v6809)
  t175 = (v6811 * v6809)
  t176 = (v6822 >> 0x3c)
  t177 = (v6831 >> 0x20)
  t178 = (v6833 >> (zext<64>(extract<7:0>(v6824)) & 0x3f))
  t179 = (v6840 ^ v6818)
  t180 = (v6847 * v6809)
  t181 = (v6854 ^ v6548)
  t182 = (v6865 - v6014)
  t183 = (v6867 - v6216)
  t184 = (v6875 - v6563)
  t185 = (v6899 + v6891)
  t186 = (v6569 + v3021)
  t187 = concat(extract<63:8>(v6365), (((v6727 == 1) ? 0x1 : 0x0) & ((v6619 == 1) ? 0x1 : 0x0)))
  t188 = concat(extract<63:8>(v6365), ((((v6727 == 1) ? 0x1 : 0x0) & ((v6619 == 1) ? 0x1 : 0x0)) & ((v6801 == 1) ? 0x1 : 0x0)))
  t189 = zext<?>(v6940)
  t190 = (v6984 - v6986)
  t191 = (v6996 + v6986)
  t192 = (v7008 - v7000)
  t193 = (v7024 - v7000)
  t194 = (v7026 - v7020)
  t195 = (v7020 + v7000)
  t196 = (v7042 * v7061)
  t197 = (v7044 + v7068)
  t198 = (v7080 - v7082)
  t199 = (0x4973b + (v7114 + v6967))
  t200 = concat(extract<63:8>(v7072), 0x1)
  t201 = concat(extract<63:8>(v7072), 0x0)
  t202 = (v7169 - v7171)
  t203 = (v7185 - v7181)
  t204 = (v7207 - v7195)
  t205 = (v7215 - v7199)
  t206 = (v7223 * v7061)
  t207 = (v7237 | v7197)
  t208 = (v7084 * v7248)
  t209 = (v7255 + v7082)
  t210 = (v7195 + v7171)
  t211 = (v7278 + v7203)
  t212 = (v7235 + v7280)
  t213 = (v7314 - v7316)
  t214 = (v7346 + v7316)
  t215 = (v7369 * v7248)
  t216 = (v7375 + v7371)
  t217 = (v7377 * v3127)
  t218 = concat(0x8d4627eb1f761a, ((v6801 == 1) ? 0x1 : 0x0))
  t219 = concat(0x8d4627eb1f761a, (((v6801 == 1) ? 0x1 : 0x0) & ((v6619 == 1) ? 0x1 : 0x0)))
  t220 = concat(0x8d4627eb1f761a, ((((v6801 == 1) ? 0x1 : 0x0) & ((v6619 == 1) ? 0x1 : 0x0)) & ((v6727 == 1) ? 0x1 : 0x0)))
  t221 = zext<?>(v7488)
  t222 = (v7551 - v7316)
  t223 = (v7553 * v7248)
  t224 = (v7561 + v7316)
  t225 = (v7586 - v7584)
  t226 = (v7596 + v7588)
  t227 = (v7598 * v7606)
  t228 = (v7608 + v7584)
  t229 = (v7620 - v7612)
  t230 = (v6858 - v7612)
  t231 = (v7652 + v7644)
  t232 = (v7612 + v3021)
  t233 = (v7678 + v7670)
  t234 = (v7713 * v7715)
  t235 = (v7721 + v7717)
  t236 = (v7717 - v7731)
  t237 = (v7743 + v7735)
  t238 = (v7715 * v7757)
  t239 = (v7735 - v7753)
  t240 = (v7757 + v7763)
  t241 = (v7771 * v7606)
  t242 = (v7763 - v7779)
  t243 = (v7791 + v7783)
  t244 = (v7805 + v7813)
  t245 = (v7759 + v3088)
  t246 = (v7827 + v7731)
  t247 = (v7835 + v7753)
  t248 = (v7843 + v7779)
  t249 = (v7875 + v7867)
  t250 = (v7877 + v7116)
  t251 = extract<63:56>(v2048)
  t252 = extract<55:48>(v2048)
  t253 = extract<47:40>(v2048)
  t254 = extract<39:32>(v2048)
  t255 = extract<31:24>(v2048)
  t256 = extract<23:16>(v2048)
  t257 = extract<15:8>(v2048)
  t258 = extract<63:56>(v2050)
  t259 = extract<55:48>(v2050)
  t260 = extract<47:40>(v2050)
  t261 = extract<39:32>(v2050)
  t262 = extract<31:24>(v2050)
  t263 = extract<23:16>(v2050)
  t264 = extract<15:8>(v2050)
  t265 = extract<63:56>(v2054)
  t266 = extract<55:48>(v2054)
  t267 = extract<47:40>(v2054)
  t268 = extract<39:32>(v2054)
  t269 = extract<31:24>(v2054)
  t270 = extract<23:16>(v2054)
  t271 = extract<15:8>(v2054)
  t272 = extract<63:56>(v2058)
  t273 = extract<55:48>(v2058)
  t274 = extract<47:40>(v2058)
  t275 = extract<39:32>(v2058)
  t276 = extract<31:24>(v2058)
  t277 = extract<23:16>(v2058)
  t278 = extract<15:8>(v2058)
  t279 = extract<63:56>(v2056)
  t280 = extract<55:48>(v2056)
  t281 = extract<47:40>(v2056)
  t282 = extract<39:32>(v2056)
  t283 = extract<31:24>(v2056)
  t284 = extract<23:16>(v2056)
  t285 = extract<15:8>(v2056)
  t286 = extract<63:56>(v2051)
  t287 = extract<55:48>(v2051)
  t288 = extract<47:40>(v2051)
  t289 = extract<39:32>(v2051)
  t290 = extract<31:24>(v2051)
  t291 = extract<23:16>(v2051)
  t292 = extract<15:8>(v2051)
  t293 = extract<63:56>(v2053)
  t294 = extract<55:48>(v2053)
  t295 = extract<47:40>(v2053)
  t296 = extract<39:32>(v2053)
  t297 = extract<31:24>(v2053)
  t298 = extract<23:16>(v2053)
  t299 = extract<15:8>(v2053)
  t300 = extract<63:56>(v2055)
  t301 = extract<55:48>(v2055)
  t302 = extract<47:40>(v2055)
  t303 = extract<39:32>(v2055)
  t304 = extract<31:24>(v2055)
  t305 = extract<23:16>(v2055)
  t306 = extract<15:8>(v2055)
  t307 = extract<63:56>(v2057)
  t308 = extract<55:48>(v2057)
  t309 = extract<47:40>(v2057)
  t310 = extract<39:32>(v2057)
  t311 = extract<31:24>(v2057)
  t312 = extract<23:16>(v2057)
  t313 = extract<15:8>(v2057)
  t314 = extract<63:56>(v2403)
  t315 = extract<55:48>(v2403)
  t316 = extract<47:40>(v2403)
  t317 = extract<39:32>(v2403)
  t318 = extract<31:24>(v2403)
  t319 = extract<23:16>(v2403)
  t320 = extract<15:8>(v2403)
  t321 = extract<63:56>(v2059)
  t322 = extract<55:48>(v2059)
  t323 = extract<47:40>(v2059)
  t324 = extract<39:32>(v2059)
  t325 = extract<31:24>(v2059)
  t326 = extract<23:16>(v2059)
  t327 = extract<15:8>(v2059)
  t328 = extract<63:56>(v2049)
  t329 = extract<55:48>(v2049)
  t330 = extract<47:40>(v2049)
  t331 = extract<39:32>(v2049)
  t332 = extract<31:24>(v2049)
  t333 = extract<23:16>(v2049)
  t334 = extract<15:8>(v2049)
  t335 = extract<63:56>(v3000)
  t336 = extract<55:48>(v3000)
  t337 = extract<47:40>(v3000)
  t338 = extract<39:32>(v3000)
  t339 = extract<31:24>(v3000)
  t340 = extract<23:16>(v3000)
  t341 = extract<15:8>(v3000)
  t342 = extract<63:56>(v3034)
  t343 = extract<55:48>(v3034)
  t344 = extract<47:40>(v3034)
  t345 = extract<39:32>(v3034)
  t346 = extract<31:24>(v3034)
  t347 = extract<23:16>(v3034)
  t348 = extract<15:8>(v3034)
  t349 = extract<63:56>(v3049)
  t350 = extract<55:48>(v3049)
  t351 = extract<47:40>(v3049)
  t352 = extract<39:32>(v3049)
  t353 = extract<31:24>(v3049)
  t354 = extract<23:16>(v3049)
  t355 = extract<15:8>(v3049)
  t356 = extract<63:56>(v3062)
  t357 = extract<55:48>(v3062)
  t358 = extract<47:40>(v3062)
  t359 = extract<39:32>(v3062)
  t360 = extract<31:24>(v3062)
  t361 = extract<23:16>(v3062)
  t362 = extract<15:8>(v3062)
  t363 = extract<63:56>(v3114)
  t364 = extract<55:48>(v3114)
  t365 = extract<47:40>(v3114)
  t366 = extract<39:32>(v3114)
  t367 = extract<31:24>(v3114)
  t368 = extract<23:16>(v3114)
  t369 = extract<15:8>(v3114)
  t370 = extract<63:56>(v3127)
  t371 = extract<55:48>(v3127)
  t372 = extract<47:40>(v3127)
  t373 = extract<39:32>(v3127)
  t374 = extract<31:24>(v3127)
  t375 = extract<23:16>(v3127)
  t376 = extract<15:8>(v3127)
  t377 = extract<63:56>(v3140)
  t378 = extract<55:48>(v3140)
  t379 = extract<47:40>(v3140)
  t380 = extract<39:32>(v3140)
  t381 = extract<31:24>(v3140)
  t382 = extract<23:16>(v3140)
  t383 = extract<15:8>(v3140)
  t384 = extract<63:56>(v3179)
  t385 = extract<55:48>(v3179)
  t386 = extract<47:40>(v3179)
  t387 = extract<39:32>(v3179)
  t388 = extract<31:24>(v3179)
  t389 = extract<23:16>(v3179)
  t390 = extract<15:8>(v3179)
  t391 = extract<63:56>(v3008)
  t392 = extract<55:48>(v3008)
  t393 = extract<47:40>(v3008)
  t394 = extract<39:32>(v3008)
  t395 = extract<31:24>(v3008)
  t396 = extract<23:16>(v3008)
  t397 = extract<15:8>(v3008)
  t398 = extract<63:56>(v3256)
  t399 = extract<55:48>(v3256)
  t400 = extract<47:40>(v3256)
  t401 = extract<39:32>(v3256)
  t402 = extract<31:24>(v3256)
  t403 = extract<23:16>(v3256)
  t404 = extract<15:8>(v3256)
  t405 = extract<63:56>(v2838)
  t406 = extract<55:48>(v2838)
  t407 = extract<47:40>(v2838)
  t408 = extract<39:32>(v2838)
  t409 = extract<31:24>(v2838)
  t410 = extract<23:16>(v2838)
  t411 = extract<15:8>(v2838)
  t412 = extract<15:0>(v3008)
  t413 = zext<?>(v3339)
  t414 = extract<63:56>(v3402)
  t415 = extract<55:48>(v3402)
  t416 = extract<47:40>(v3402)
  t417 = extract<39:32>(v3402)
  t418 = extract<31:24>(v3401)
  t419 = extract<23:16>(v3401)
  t420 = extract<63:56>(v3047)
  t421 = extract<55:48>(v3047)
  t422 = extract<47:40>(v3047)
  t423 = extract<39:32>(v3047)
  t424 = extract<31:24>(v3047)
  t425 = extract<23:16>(v3047)
  t426 = extract<15:8>(v3047)
  t427 = extract<63:56>(v3674)
  t428 = extract<55:48>(v3674)
  t429 = extract<47:40>(v3674)
  t430 = extract<39:32>(v3674)
  t431 = extract<31:24>(v3674)
  t432 = extract<23:16>(v3674)
  t433 = extract<15:8>(v3674)
  t434 = extract<63:56>(v5352)
  t435 = extract<55:48>(v5352)
  t436 = extract<47:40>(v5352)
  t437 = extract<39:32>(v5352)
  t438 = extract<31:24>(v5352)
  t439 = extract<23:16>(v5352)
  t440 = extract<15:8>(v5352)
  t441 = (v5447 - v5454)
  t442 = (extract<31:0>(v5479) & extract<31:0>(v5394))
  t443 = extract<63:56>(v5524)
  t444 = extract<55:48>(v5524)
  t445 = extract<47:40>(v5524)
  t446 = extract<39:32>(v5524)
  t447 = extract<31:24>(v5523)
  t448 = extract<23:16>(v5523)
  t449 = extract<15:8>(v5523)
  t450 = (v6285 - v6292)
  t451 = (((v6223 == 1) ? 0x1 : 0x0) & 0x1)
  t452 = zext<?>(v6353)
  t453 = (extract<31:0>(v6311) & v6354)
  t454 = extract<63:56>(v6358)
  t455 = extract<55:48>(v6358)
  t456 = extract<47:40>(v6358)
  t457 = extract<39:32>(v6358)
  t458 = extract<31:24>(v6357)
  t459 = extract<23:16>(v6357)
  t460 = extract<15:8>(v6357)
  t461 = extract<63:56>(v6389)
  t462 = extract<55:48>(v6389)
  t463 = extract<47:40>(v6389)
  t464 = extract<39:32>(v6389)
  t465 = extract<31:24>(v6389)
  t466 = extract<23:16>(v6389)
  t467 = extract<15:8>(v6389)
  t468 = extract<63:56>(v6216)
  t469 = extract<55:48>(v6216)
  t470 = extract<47:40>(v6216)
  t471 = extract<39:32>(v6216)
  t472 = extract<31:24>(v6216)
  t473 = extract<23:16>(v6216)
  t474 = extract<15:8>(v6216)
  t475 = (v6604 - v6611)
  t476 = ((v6619 == 1) ? 0x1 : 0x0)
  t477 = (v6712 - v6719)
  t478 = (v6786 - v6793)
  t479 = ((((v6727 == 1) ? 0x1 : 0x0) & ((v6619 == 1) ? 0x1 : 0x0)) & ((v6801 == 1) ? 0x1 : 0x0))
  t480 = zext<?>(v6939)
  t481 = extract<63:56>(v7116)
  t482 = extract<55:48>(v7116)
  t483 = extract<47:40>(v7116)
  t484 = extract<39:32>(v7116)
  t485 = extract<31:24>(v7116)
  t486 = extract<23:16>(v7116)
  t487 = extract<15:8>(v7116)
  t488 = extract<63:56>(v7072)
  t489 = extract<55:48>(v7072)
  t490 = extract<47:40>(v7072)
  t491 = extract<39:32>(v7072)
  t492 = extract<31:24>(v7072)
  t493 = extract<23:16>(v7072)
  t494 = extract<15:8>(v7072)
  t495 = extract<63:56>(v7259)
  t496 = extract<55:48>(v7259)
  t497 = extract<47:40>(v7259)
  t498 = extract<39:32>(v7259)
  t499 = extract<31:24>(v7259)
  t500 = extract<23:16>(v7259)
  t501 = extract<15:8>(v7259)
  t502 = extract<63:56>(v7288)
  t503 = extract<55:48>(v7288)
  t504 = extract<47:40>(v7288)
  t505 = extract<39:32>(v7288)
  t506 = extract<31:24>(v7288)
  t507 = extract<23:16>(v7288)
  t508 = extract<15:8>(v7288)
  t509 = extract<63:56>(v7350)
  t510 = extract<55:48>(v7350)
  t511 = extract<47:40>(v7350)
  t512 = extract<39:32>(v7350)
  t513 = extract<31:24>(v7350)
  t514 = extract<23:16>(v7350)
  t515 = extract<15:8>(v7350)
  t516 = extract<63:56>(v7385)
  t517 = extract<55:48>(v7385)
  t518 = extract<47:40>(v7385)
  t519 = extract<39:32>(v7385)
  t520 = extract<31:24>(v7385)
  t521 = extract<23:16>(v7385)
  t522 = extract<15:8>(v7385)
  t523 = extract<63:56>(v7416)
  t524 = extract<55:48>(v7416)
  t525 = extract<47:40>(v7416)
  t526 = extract<39:32>(v7416)
  t527 = extract<31:24>(v7416)
  t528 = extract<23:16>(v7416)
  t529 = extract<15:8>(v7416)
  t530 = ((((v6801 == 1) ? 0x1 : 0x0) & ((v6619 == 1) ? 0x1 : 0x0)) & ((v6727 == 1) ? 0x1 : 0x0))
  t531 = zext<?>(v7487)
  t532 = extract<63:56>(v7565)
  t533 = extract<55:48>(v7565)
  t534 = extract<47:40>(v7565)
  t535 = extract<39:32>(v7565)
  t536 = extract<31:24>(v7565)
  t537 = extract<23:16>(v7565)
  t538 = extract<15:8>(v7565)
  t539 = extract<63:56>(v7694)
  t540 = extract<55:48>(v7694)
  t541 = extract<47:40>(v7694)
  t542 = extract<39:32>(v7694)
  t543 = extract<31:24>(v7694)
  t544 = extract<23:16>(v7694)
  t545 = extract<15:8>(v7694)
  t546 = extract<7:0>(v7953)
  t547 = (0x2 * extract<7:0>(v7953))
  t548 = (0x3 * extract<7:0>(v7953))
  t549 = (0x4 * extract<7:0>(v7953))
  t550 = (0x5 * extract<7:0>(v7953))
  t551 = (0x6 * extract<7:0>(v7953))
  t552 = (0x7 * extract<7:0>(v7953))
  t553 = (0x8 * extract<7:0>(v7953))
  t554 = (0x9 * extract<7:0>(v7953))
  t555 = (0xa * extract<7:0>(v7953))
  t556 = (0xb * extract<7:0>(v7953))
  t557 = (0xc * extract<7:0>(v7953))
  t558 = (0xd * extract<7:0>(v7953))
  t559 = (0xe * extract<7:0>(v7953))
  t560 = (0xf * extract<7:0>(v7953))
  t561 = (0x10 * extract<7:0>(v7953))
  t562 = (0x11 * extract<7:0>(v7953))
  t563 = (0x12 * extract<7:0>(v7953))
  t564 = (0x13 * extract<7:0>(v7953))
  t565 = (0x14 * extract<7:0>(v7953))
  t566 = (0x15 * extract<7:0>(v7953))
  t567 = (0x16 * extract<7:0>(v7953))
  t568 = (0x17 * extract<7:0>(v7953))
  t569 = (0x18 * extract<7:0>(v7953))
  t570 = (0x19 * extract<7:0>(v7953))
  t571 = (0x1a * extract<7:0>(v7953))
  t572 = (0x1b * extract<7:0>(v7953))
  t573 = (0x1c * extract<7:0>(v7953))
  t574 = (0x1d * extract<7:0>(v7953))
  t575 = (0x1e * extract<7:0>(v7953))
  t576 = (0x1f * extract<7:0>(v7953))
  t577 = (0x20 * extract<7:0>(v7953))
  t578 = (0x21 * extract<7:0>(v7953))
  t579 = (0x22 * extract<7:0>(v7953))
  t580 = (0x23 * extract<7:0>(v7953))
  t581 = (0x24 * extract<7:0>(v7953))
  t582 = (0x25 * extract<7:0>(v7953))
  t583 = (0x26 * extract<7:0>(v7953))
  t584 = (0x27 * extract<7:0>(v7953))
  t585 = (0x28 * extract<7:0>(v7953))
  t586 = (0x29 * extract<7:0>(v7953))
  t587 = (0x2a * extract<7:0>(v7953))
  t588 = (0x2b * extract<7:0>(v7953))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14223f7d0: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140f97611: mov rbp, rsp
    rbp = v2770;

    // 0x140f9761b: mov r15, qword ptr [r12 + 0x198]
    r15 = v2731;

    // 0x140f9764a: mov rbx, qword ptr [r12 + 0x150]
    rbx = v2403;

    // 0x140f97664: mov r11, rcx
    r11 = v2857;

    // 0x140f976ad: mov rdx, rax
    rdx = v2927;

    // 0x140f976b0: mov r10, rax
    r10 = v2927;

    // 0x140f976b3: sub rdx, rbx
    rdx = t1;

    // 0x140f976b6: mov rcx, rdx
    rcx = v2933;

    // 0x140f976b9: sub rcx, rdi
    rcx = t2;

    // 0x140f976c6: add r8, rcx
    r8 = t3;

    // 0x140f976c9: imul r8, rsi
    r8 = v2953;

    // 0x140f976cd: add rdi, rbx
    rdi = t4;

    // 0x140f976d0: add rdi, r8
    rdi = t5;

    // 0x140f976ea: add r8, rbx
    r8 = t6;

    // 0x140f976ed: add r8, rcx
    r8 = t7;

    // 0x140f976f0: mov rax, r8
    rax = v3000;

    // 0x140f976fa: mov rcx, qword ptr [r12]
    rcx = v2710;

    // 0x140f97705: mov rcx, qword ptr [r12 + 8]
    rcx = v2048;

    // 0x140f97711: mov r13, qword ptr [r12 + 0x30]
    r13 = v2050;

    // 0x140f97716: mov rcx, qword ptr [r12 + 0x50]
    rcx = v2054;

    // 0x140f9771f: mov rcx, qword ptr [r12 + 0x88]
    rcx = v2058;

    // 0x140f9772e: mov rcx, qword ptr [r12 + 0xa8]
    rcx = v2315;

    // 0x140f9773a: mov r8, qword ptr [r12 + 0xc0]
    r8 = v2390;

    // 0x140f97749: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2406;

    // 0x140f97755: mov rcx, qword ptr [r12 + 0xf8]
    rcx = v2053;

    // 0x140f97764: mov r8, qword ptr [r12 + 0x100]
    r8 = v2055;

    // 0x140f97773: mov r8, qword ptr [r12 + 0x158]
    r8 = v2059;

    // 0x140f9779d: mov r8, qword ptr [r12 + 0x170]
    r8 = v2049;

    // 0x140f977c7: mov rdi, r10
    rdi = v2931;

    // 0x140f977ca: sub rdi, r13
    rdi = t8;

    // 0x140f977cd: mov r8, rdi
    r8 = v3216;

    // 0x140f977d0: sub r8, rax
    r8 = t9;

    // 0x140f977dd: add r9, r8
    r9 = t10;

    // 0x140f977e0: imul r9, rsi
    r9 = v3236;

    // 0x140f977e4: add rax, r13
    rax = t11;

    // 0x140f977e7: add rax, r9
    rax = t12;

    // 0x140f977fb: mov r9, rdx
    r9 = v2933;

    // 0x140f977fe: sub r9, r8
    r9 = t13;

    // 0x140f9780b: add r10, r9
    r10 = t14;

    // 0x140f9780e: imul r10, rsi
    r10 = v3296;

    // 0x140f97812: mov r14, rbx
    r14 = v2838;

    // 0x140f9781c: add r8, rbx
    r8 = t15;

    // 0x140f9781f: add r8, r10
    r8 = t16;

    // 0x140f9782c: movzx ebx, word ptr [r9 + rax]
    rbx = t17;

    // 0x140f9784d: mov r9, rdi
    r9 = v3216;

    // 0x140f97850: sub r9, r8
    r9 = t18;

    // 0x140f9785d: add r10, r9
    r10 = t19;

    // 0x140f97860: imul r10, rsi
    r10 = v3371;

    // 0x140f97864: add r8, r13
    r8 = t20;

    // 0x140f97867: add r8, r10
    r8 = t21;

    // 0x140f97874: movzx eax, word ptr [r9 + r8]
    rax = t22;

    // 0x140f9788d: sub rdx, r8
    rdx = t23;

    // 0x140f9789a: add r9, rdx
    r9 = t24;

    // 0x140f9789d: imul r9, rsi
    r9 = v3434;

    // 0x140f978a1: add r8, r14
    r8 = t25;

    // 0x140f978a4: add r8, r9
    r8 = t26;

    // 0x140f978a7: mov rdx, rcx
    rdx = v3114;

    // 0x140f978b1: sub rdx, rcx
    rdx = t27;

    // 0x140f9792a: add rdi, rdx
    rdi = t28;

    // 0x140f9792d: imul rdi, rsi
    rdi = v3596;

    // 0x140f97938: sub rdx, r13
    rdx = t29;

    // 0x140f9793b: add rdx, qword ptr [rbp - 0x28]
    rdx = t30;

    // 0x140f9793f: sub rdx, rdi
    rdx = t31;

    // 0x140f97942: add rax, r13
    rax = t32;

    // 0x140f97945: add rax, rdi
    rax = t33;

    // 0x140f97950: add rax, rdx
    rax = v3651;

    // 0x140f97985: imul rax, qword ptr [rbp - 0x18]
    rax = v3732;

    // 0x140f979aa: imul rsi, qword ptr [rbp - 0x30]
    rsi = v3771;

    // 0x140f979b2: mov rdi, qword ptr [rbp - 0x10]
    rdi = v3075;

    // 0x140f979d3: add rax, rdx
    rax = v3827;

    // 0x140f979e6: mov rcx, qword ptr [rbp - 0x80]
    rcx = v3101;

    // 0x140f979ea: mov r12, rcx
    r12 = v3871;

    // 0x140f97a02: mov rax, rdx
    rax = v3907;

    // 0x140f97a10: mov rsi, rdi
    rsi = v3920;

    // 0x140f97a22: add rsi, rcx
    rsi = v3933;

    // 0x140f97a25: mov r14, rsi
    r14 = v3948;

    // 0x140f97a28: add rsi, rax
    rsi = v3913;

    // 0x140f97a38: mov r8, rsi
    r8 = v3958;

    // 0x140f97a6b: mov r11, rsi
    r11 = v3958;

    // 0x140f97a7b: mov r13, rsi
    r13 = v3958;

    // 0x140f97ac5: mov rcx, qword ptr [rbp - 0x80]
    rcx = v3101;

    // 0x140f97ade: mov rcx, r8
    rcx = v3977;

    // 0x140f97b78: imul r10, qword ptr [rbp - 0x18]
    r10 = v4482;

    // 0x140f97b85: mov r9, rdx
    r9 = v4494;

    // 0x140f97b97: add r9, rax
    r9 = v4507;

    // 0x140f97ba1: mov rsi, rdi
    rsi = v4530;

    // 0x140f97ba8: add rsi, r9
    rsi = v4522;

    // 0x140f97bdb: mov r11, rsi
    r11 = v4543;

    // 0x140f97c44: mov rdx, r15
    rdx = v4558;

    // 0x140f97cc4: mov r14, qword ptr [rbp - 0x30]
    r14 = v2894;

    // 0x140f97cc8: imul rcx, r14
    rcx = v5071;

    // 0x140f97ce0: mov r13, qword ptr [rbp - 0x48]
    r13 = v3049;

    // 0x140f97ce4: mov rdx, r13
    rdx = v5114;

    // 0x140f97ce7: xor rdx, rax
    rdx = t34;

    // 0x140f97cea: imul rdx, rax
    rdx = t35;

    // 0x140f97cee: mov rcx, rdx
    rcx = v5125;

    // 0x140f97cf1: shr rcx, 0x3c
    rcx = t36;

    // 0x140f97cf5: mov rsi, rdx
    rsi = v5125;

    // 0x140f97cf8: shr rsi, 0x20
    rsi = t37;

    // 0x140f97cfc: shr rsi, cl
    rsi = t38;

    // 0x140f97cff: xor rsi, rdx
    rsi = t39;

    // 0x140f97d02: mov r9, rsi
    r9 = v5154;

    // 0x140f97d0f: mov rdi, r13
    rdi = v5114;

    // 0x140f97d12: xor rdi, rsi
    rdi = t40;

    // 0x140f97d15: imul rdi, rsi
    rdi = t41;

    // 0x140f97d19: mov rcx, rdi
    rcx = v5174;

    // 0x140f97d1c: shr rcx, 0x3c
    rcx = t42;

    // 0x140f97d20: mov rdx, rdi
    rdx = v5174;

    // 0x140f97d23: shr rdx, 0x20
    rdx = t43;

    // 0x140f97d27: shr rdx, cl
    rdx = t44;

    // 0x140f97d2a: imul r9, rax
    r9 = t45;

    // 0x140f97d2e: xor rdx, rdi
    rdx = t46;

    // 0x140f97d31: imul rdx, rsi
    rdx = t47;

    // 0x140f97d3f: mov rsi, r13
    rsi = v5114;

    // 0x140f97d42: xor rsi, rax
    rsi = t48;

    // 0x140f97d45: imul rsi, rax
    rsi = t49;

    // 0x140f97d49: mov rcx, rsi
    rcx = v5229;

    // 0x140f97d4c: shr rcx, 0x3c
    rcx = t50;

    // 0x140f97d50: mov r8, rsi
    r8 = v5229;

    // 0x140f97d53: shr r8, 0x20
    r8 = t51;

    // 0x140f97d57: shr r8, cl
    r8 = t52;

    // 0x140f97d5a: xor r8, rsi
    r8 = t53;

    // 0x140f97d5d: imul r8, rax
    r8 = t54;

    // 0x140f97d61: xor r8, rdx
    r8 = t55;

    // 0x140f97d6e: xor rdi, r8
    rdi = t56;

    // 0x140f97d7b: mov rsi, r13
    rsi = v5114;

    // 0x140f97d7e: xor rsi, rax
    rsi = t57;

    // 0x140f97d81: imul rsi, rax
    rsi = t58;

    // 0x140f97d85: mov rcx, rsi
    rcx = v5296;

    // 0x140f97d88: shr rcx, 0x3c
    rcx = t59;

    // 0x140f97d8c: mov r8, rsi
    r8 = v5296;

    // 0x140f97d8f: shr r8, 0x20
    r8 = t60;

    // 0x140f97d93: shr r8, cl
    r8 = t61;

    // 0x140f97d96: xor r8, rsi
    r8 = t62;

    // 0x140f97d99: imul r8, rax
    r8 = t63;

    // 0x140f97d9d: xor r8, rdx
    r8 = t64;

    // 0x140f97daa: xor rcx, r8
    rcx = t65;

    // 0x140f97dad: xor r9, rdx
    r9 = t66;

    // 0x140f97dbe: add rax, r9
    rax = t67;

    // 0x140f97dc3: or rcx, rdi
    rcx = t68;

    // 0x140f97dc6: sete sil
    rsi = t69;

    // 0x140f97dd4: mov r8, r13
    r8 = v5114;

    // 0x140f97dd7: xor r8, rdi
    r8 = t70;

    // 0x140f97dda: imul r8, rdi
    r8 = t71;

    // 0x140f97dde: mov rcx, r8
    rcx = v5407;

    // 0x140f97de1: shr rcx, 0x3c
    rcx = t72;

    // 0x140f97de5: mov r9, r8
    r9 = v5407;

    // 0x140f97de8: shr r9, 0x20
    r9 = t73;

    // 0x140f97dec: shr r9, cl
    r9 = t74;

    // 0x140f97def: xor r9, r8
    r9 = t75;

    // 0x140f97df2: imul r9, rdi
    r9 = t76;

    // 0x140f97df6: xor r9, rdx
    r9 = t77;

    // 0x140f97e12: mov rdi, qword ptr [rbp - 0x50]
    rdi = v3674;

    // 0x140f97e1a: sete dl
    rdx = t78;

    // 0x140f97e1d: mov r9, rdx
    r9 = v5477;

    // 0x140f97e2a: mov r8, rcx
    r8 = v5475;

    // 0x140f97e2d: mov r11, rcx
    r11 = v5475;

    // 0x140f97e37: mov rcx, r8
    rcx = v5494;

    // 0x140f97e3e: mov rdi, r8
    rdi = v5494;

    // 0x140f97e48: and r9d, esi
    r9 = t79;

    // 0x140f97e4b: mov r10, r9
    r10 = v5524;

    // 0x140f97e63: mov r8, r11
    r8 = v5485;

    // 0x140f97e6d: mov rcx, r8
    rcx = v5566;

    // 0x140f97e74: mov rdx, r8
    rdx = v5566;

    // 0x140f97e92: mov r8, r11
    r8 = v5485;

    // 0x140f97e95: mov r15, r11
    r15 = v5485;

    // 0x140f97e9f: mov rcx, r8
    rcx = v5626;

    // 0x140f97ea6: mov r9, r8
    r9 = v5626;

    // 0x140f97ed4: imul rax, r10
    rax = t80;

    // 0x140f97ed8: mov rdi, qword ptr [rbp - 0x18]
    rdi = v2825;

    // 0x140f97ede: mov r11, qword ptr [rbp - 0x38]
    r11 = v2792;

    // 0x140f97eef: sub rsi, rax
    rsi = t81;

    // 0x140f97efd: imul rsi, r9
    rsi = v5710;

    // 0x140f97f1b: mov r8, r15
    r8 = v5617;

    // 0x140f97f2c: mov rcx, r8
    rcx = v5784;

    // 0x140f97f33: mov r9, r8
    r9 = v5784;

    // 0x140f97f61: mov r10, rdi
    r10 = v5858;

    // 0x140f97f6e: mov r8, r15
    r8 = v5617;

    // 0x140f97f78: mov rcx, r8
    rcx = v5873;

    // 0x140f97f7f: mov r9, r8
    r9 = v5873;

    // 0x140f97f8f: mov rbx, r10
    rbx = v5904;

    // 0x140f97fa3: add rsi, rax
    rsi = t82;

    // 0x140f97fa6: sub r9, rsi
    r9 = t83;

    // 0x140f97fb3: add r10, r9
    r10 = t84;

    // 0x140f97fc0: mov r15, qword ptr [rbp - 0x28]
    r15 = v3140;

    // 0x140f97fc4: mov rdi, r15
    rdi = v5970;

    // 0x140f97fc7: xor rdi, rax
    rdi = t85;

    // 0x140f97fca: imul rdi, rax
    rdi = t86;

    // 0x140f97fce: mov rcx, rdi
    rcx = v5981;

    // 0x140f97fd1: shr rcx, 0x3c
    rcx = t87;

    // 0x140f97fd5: mov rdx, rdi
    rdx = v5981;

    // 0x140f97fd8: shr rdx, 0x20
    rdx = t88;

    // 0x140f97fdc: shr rdx, cl
    rdx = t89;

    // 0x140f97fe3: add r10, rsi
    r10 = v5942;

    // 0x140f97fe6: xor rdx, rdi
    rdx = t90;

    // 0x140f97fe9: imul rdx, rax
    rdx = t91;

    // 0x140f97ff7: mov rdi, r15
    rdi = v5970;

    // 0x140f97ffa: xor rdi, rsi
    rdi = t92;

    // 0x140f97ffd: imul rdi, rsi
    rdi = t93;

    // 0x140f98001: mov rcx, rdi
    rcx = v6044;

    // 0x140f98004: shr rcx, 0x3c
    rcx = t94;

    // 0x140f98008: mov rax, rdi
    rax = v6044;

    // 0x140f9800b: shr rax, 0x20
    rax = t95;

    // 0x140f9800f: shr rax, cl
    rax = t96;

    // 0x140f98012: xor rax, rdi
    rax = t97;

    // 0x140f98015: imul rax, rsi
    rax = t98;

    // 0x140f98019: xor rdx, rax
    rdx = t99;

    // 0x140f98026: mov rdi, r15
    rdi = v5970;

    // 0x140f98029: xor rdi, rsi
    rdi = t100;

    // 0x140f9802c: imul rdi, rsi
    rdi = t101;

    // 0x140f98030: mov rcx, rdi
    rcx = v6102;

    // 0x140f98033: shr rcx, 0x3c
    rcx = t102;

    // 0x140f98037: mov r9, rdi
    r9 = v6102;

    // 0x140f9803a: shr r9, 0x20
    r9 = t103;

    // 0x140f9803e: shr r9, cl
    r9 = t104;

    // 0x140f9804b: xor rcx, rdx
    rcx = t105;

    // 0x140f9804e: xor r9, rdi
    r9 = t106;

    // 0x140f98051: imul r9, rsi
    r9 = t107;

    // 0x140f98055: xor r9, rax
    r9 = t108;

    // 0x140f98062: xor rdx, r9
    rdx = t109;

    // 0x140f9807e: sub rdi, r10
    rdi = t110;

    // 0x140f98088: imul rdi, rsi
    rdi = v6191;

    // 0x140f9808c: mov rbx, rdi
    rbx = v6212;

    // 0x140f9808f: or rdx, rcx
    rdx = t111;

    // 0x140f98092: sete dl
    rdx = t112;

    // 0x140f9809f: mov rdi, r15
    rdi = v5970;

    // 0x140f980a2: xor rdi, rsi
    rdi = t113;

    // 0x140f980a5: imul rdi, rsi
    rdi = t114;

    // 0x140f980a9: mov rcx, rdi
    rcx = v6238;

    // 0x140f980ac: shr rcx, 0x3c
    rcx = t115;

    // 0x140f980b0: mov r9, rdi
    r9 = v6238;

    // 0x140f980b3: shr r9, 0x20
    r9 = t116;

    // 0x140f980b7: shr r9, cl
    r9 = t117;

    // 0x140f980ba: and dl, r14b
    rdx = t118;

    // 0x140f980bd: xor r9, rdi
    r9 = t119;

    // 0x140f980c0: imul r9, rsi
    r9 = t120;

    // 0x140f980c4: xor r9, rax
    r9 = t121;

    // 0x140f980d6: sete sil
    rsi = t122;

    // 0x140f980da: mov r8, rsi
    r8 = v6309;

    // 0x140f980e7: mov rdi, r15
    rdi = v5970;

    // 0x140f980ea: xor rdi, rsi
    rdi = t123;

    // 0x140f980ed: imul rdi, rsi
    rdi = t124;

    // 0x140f980f1: mov rcx, rdi
    rcx = v6324;

    // 0x140f980f4: shr rcx, 0x3c
    rcx = t125;

    // 0x140f980f8: mov r9, rdi
    r9 = v6324;

    // 0x140f980fb: shr r9, 0x20
    r9 = t126;

    // 0x140f980ff: shr r9, cl
    r9 = t127;

    // 0x140f98102: movzx ecx, dl
    rcx = t128;

    // 0x140f98105: and r8d, ecx
    r8 = t129;

    // 0x140f98108: mov r14, r8
    r14 = v6358;

    // 0x140f9810f: xor r9, rdi
    r9 = t130;

    // 0x140f98112: imul r9, rsi
    r9 = t131;

    // 0x140f98116: xor r9, rax
    r9 = t132;

    // 0x140f9811d: mov rax, r9
    rax = v6389;

    // 0x140f98120: sub rax, r10
    rax = t133;

    // 0x140f98123: mov r15, rbx
    r15 = v6216;

    // 0x140f9812d: sub rax, rbx
    rax = t134;

    // 0x140f9813a: add rdi, rax
    rdi = t135;

    // 0x140f9813d: mov rax, qword ptr [rbp - 0x78]
    rax = v2859;

    // 0x140f98150: mov r8, r13
    r8 = v5114;

    // 0x140f98153: mov rsi, r13
    rsi = v5114;

    // 0x140f98156: xor rsi, rdx
    rsi = t136;

    // 0x140f98159: imul rsi, rdx
    rsi = t137;

    // 0x140f9815d: mov rcx, rsi
    rcx = v6472;

    // 0x140f98160: shr rcx, 0x3c
    rcx = t138;

    // 0x140f98164: mov rax, rsi
    rax = v6472;

    // 0x140f98167: shr rax, 0x20
    rax = t139;

    // 0x140f9816b: shr rax, cl
    rax = t140;

    // 0x140f9816e: xor rax, rsi
    rax = t141;

    // 0x140f9817b: mov r9, r13
    r9 = v5114;

    // 0x140f9817e: xor r9, rsi
    r9 = t142;

    // 0x140f98181: imul r9, rsi
    r9 = t143;

    // 0x140f98185: mov rcx, r9
    rcx = v6519;

    // 0x140f98188: shr rcx, 0x3c
    rcx = t144;

    // 0x140f9818c: mov r12, r9
    r12 = v6519;

    // 0x140f9818f: shr r12, 0x20
    r12 = t145;

    // 0x140f98193: shr r12, cl
    r12 = t146;

    // 0x140f98196: imul rax, rdx
    rax = t147;

    // 0x140f9819a: xor r12, r9
    r12 = t148;

    // 0x140f9819d: imul r12, rsi
    r12 = t149;

    // 0x140f981a1: imul rdi, r14
    rdi = t150;

    // 0x140f981a5: lea rdx, [r15 + rdi]
    rdx = t151;

    // 0x140f981a9: add rdx, r10
    rdx = t152;

    // 0x140f981b6: sub rsi, rdx
    rsi = t153;

    // 0x140f981c4: xor r12, rax
    r12 = t154;

    // 0x140f981de: mov r9, qword ptr [rbp - 0x70]
    r9 = v3256;

    // 0x140f981ee: sete r15b
    r15 = t155;

    // 0x140f98200: mov rbx, r13
    rbx = v5114;

    // 0x140f98203: xor rbx, r9
    rbx = t156;

    // 0x140f98206: imul rbx, r9
    rbx = t157;

    // 0x140f9820a: mov rcx, rbx
    rcx = v6655;

    // 0x140f9820d: shr rcx, 0x3c
    rcx = t158;

    // 0x140f98211: mov r12, rbx
    r12 = v6655;

    // 0x140f98214: shr r12, 0x20
    r12 = t159;

    // 0x140f98218: shr r12, cl
    r12 = t160;

    // 0x140f98225: mov r11, qword ptr [rbp - 0x68]
    r11 = v3839;

    // 0x140f98229: mov r13, qword ptr [rbp - 0x40]
    r13 = v5093;

    // 0x140f98231: xor r12, rbx
    r12 = t161;

    // 0x140f98234: imul r12, r9
    r12 = t162;

    // 0x140f98238: xor r12, rax
    r12 = t163;

    // 0x140f98248: sete r14b
    r14 = t164;

    // 0x140f9825a: mov rbx, r8
    rbx = v6461;

    // 0x140f9825d: xor rbx, r9
    rbx = t165;

    // 0x140f98260: imul rbx, r9
    rbx = t166;

    // 0x140f98264: mov rcx, rbx
    rcx = v6746;

    // 0x140f98267: shr rcx, 0x3c
    rcx = t167;

    // 0x140f9826b: mov r12, rbx
    r12 = v6746;

    // 0x140f9826e: shr r12, 0x20
    r12 = t168;

    // 0x140f98272: shr r12, cl
    r12 = t169;

    // 0x140f98275: xor r12, rbx
    r12 = t170;

    // 0x140f98278: imul r12, r9
    r12 = t171;

    // 0x140f9827c: xor r12, rax
    r12 = t172;

    // 0x140f9828c: sete r9b
    r9 = t173;

    // 0x140f9829e: xor r8, r12
    r8 = t174;

    // 0x140f982a1: imul r8, r12
    r8 = t175;

    // 0x140f982a5: mov rcx, r8
    rcx = v6818;

    // 0x140f982a8: shr rcx, 0x3c
    rcx = t176;

    // 0x140f982ac: mov r11, r8
    r11 = v6818;

    // 0x140f982af: shr r11, 0x20
    r11 = t177;

    // 0x140f982b3: shr r11, cl
    r11 = t178;

    // 0x140f982b6: xor r11, r8
    r11 = t179;

    // 0x140f982b9: imul r11, r12
    r11 = t180;

    // 0x140f982bd: xor r11, rax
    r11 = t181;

    // 0x140f982c0: mov rax, r11
    rax = v6858;

    // 0x140f982c3: sub rax, r10
    rax = t182;

    // 0x140f982c6: sub rax, qword ptr [rbp - 0xa0]
    rax = t183;

    // 0x140f982cd: sub rax, rdi
    rax = t184;

    // 0x140f982d0: sub rax, rsi
    rax = v6883;

    // 0x140f982dd: add rcx, rax
    rcx = t185;

    // 0x140f982e0: add rdx, qword ptr [rbp - 0x88]
    rdx = t186;

    // 0x140f982e7: add rdx, rsi
    rdx = v6909;

    // 0x140f982ea: and r14b, r15b
    r14 = t187;

    // 0x140f982ed: and r14b, r9b
    r14 = t188;

    // 0x140f982f0: movzx eax, r14b
    rax = t189;

    // 0x140f982fb: mov r10, rax
    r10 = v6943;

    // 0x140f98302: add rdx, rcx
    rdx = v6917;

    // 0x140f98305: mov r12, qword ptr [rbp - 0xb0]
    r12 = v5904;

    // 0x140f9830c: or r12, qword ptr [rbp - 0xb8]
    r12 = v5718;

    // 0x140f98313: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v3000;

    // 0x140f9831a: mov rax, qword ptr [rbp - 0xf8]
    rax = v3062;

    // 0x140f98321: sub rcx, rax
    rcx = t190;

    // 0x140f98324: imul rcx, r12
    rcx = v6988;

    // 0x140f98328: add rcx, rax
    rcx = t191;

    // 0x140f9832b: mov rdi, qword ptr [rbp - 0x90]
    rdi = v3127;

    // 0x140f98332: sub rdi, rcx
    rdi = t192;

    // 0x140f98335: mov r9, qword ptr [rbp - 0x10]
    r9 = v6199;

    // 0x140f98339: imul rdi, r9
    rdi = v7010;

    // 0x140f9833d: mov rsi, qword ptr [rbp - 0x108]
    rsi = v3034;

    // 0x140f98344: sub rsi, rcx
    rsi = t193;

    // 0x140f98347: sub rsi, rdi
    rsi = t194;

    // 0x140f9834a: mov r8, rsi
    r8 = v7034;

    // 0x140f9834d: add rdi, rcx
    rdi = t195;

    // 0x140f98350: mov rsi, r10
    rsi = v6954;

    // 0x140f98353: or rsi, qword ptr [rbp - 0x28]
    rsi = v6587;

    // 0x140f98357: or rsi, qword ptr [rbp - 0x18]
    rsi = v6358;

    // 0x140f9835b: imul r8, rsi
    r8 = t196;

    // 0x140f9835f: add rdi, r8
    rdi = t197;

    // 0x140f98362: mov r14, qword ptr [rbp - 0xe0]
    r14 = v3047;

    // 0x140f98369: mov r15, qword ptr [rbp - 0xa8]
    r15 = v6625;

    // 0x140f98370: sub r14, r15
    r14 = t198;

    // 0x140f98381: mov rax, qword ptr [rbp - 0xc0]
    rax = v5840;

    // 0x140f98399: lea rax, [rax + rdx + 0x4973b]
    rax = t199;

    // 0x140f983a5: mov rbx, qword ptr [rbp - 0xd8]
    rbx = v2673;

    // 0x140f983b3: setne dil
    rdi = t200;

    // 0x140f983b7: or dil, r10b
    rdi = t200;

    // 0x140f983ba: and dil, r8b
    rdi = t201;

    // 0x140f983bd: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v3402;

    // 0x140f983c4: mov rax, qword ptr [rbp - 0x58]
    rax = v4448;

    // 0x140f983c8: sub rdx, rax
    rdx = t202;

    // 0x140f983cb: imul rdx, r12
    rdx = v7173;

    // 0x140f983cf: mov r8, qword ptr [rbp - 0x20]
    r8 = v5052;

    // 0x140f983d3: sub r8, rdx
    r8 = t203;

    // 0x140f983d6: mov r10, rdx
    r10 = v7181;

    // 0x140f983d9: mov rcx, r9
    rcx = v7018;

    // 0x140f983dc: imul r8, r9
    r8 = v7187;

    // 0x140f983e0: mov r9, r8
    r9 = v7199;

    // 0x140f983e3: mov rdx, qword ptr [rbp - 0x80]
    rdx = v3101;

    // 0x140f983ea: sub rdx, r10
    rdx = t204;

    // 0x140f983ed: sub rdx, r8
    rdx = t205;

    // 0x140f983f0: imul rdx, rsi
    rdx = t206;

    // 0x140f983f4: mov r8, rdx
    r8 = v7231;

    // 0x140f983f7: mov rdx, rsi
    rdx = v7061;

    // 0x140f983fa: or rdx, rcx
    rdx = t207;

    // 0x140f98401: or rdx, rsi
    rdx = v7239;

    // 0x140f98404: imul r14, rdx
    r14 = t208;

    // 0x140f98408: add r14, r15
    r14 = t209;

    // 0x140f9840f: lea rsi, [r10 + rax]
    rsi = t210;

    // 0x140f98413: add rsi, r9
    rsi = t211;

    // 0x140f98416: add r8, rsi
    r8 = t212;

    // 0x140f98424: mov r8, qword ptr [rbp - 0x100]
    r8 = v3114;

    // 0x140f9842b: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v5617;

    // 0x140f98432: sub r8, rcx
    r8 = t213;

    // 0x140f9843c: mov rdi, rsi
    rdi = v7328;

    // 0x140f9843f: mov r9, qword ptr [rbp - 0x48]
    r9 = v6943;

    // 0x140f98443: or rdi, r9
    rdi = v7335;

    // 0x140f98446: imul r8, rdi
    r8 = v7318;

    // 0x140f9844a: add r8, rcx
    r8 = t214;

    // 0x140f9845e: imul r8, rdx
    r8 = t215;

    // 0x140f9846c: add r10, r8
    r10 = t216;

    // 0x140f9846f: imul r10, qword ptr [rbp - 0x90]
    r10 = t217;

    // 0x140f98488: imul r8, rdi
    r8 = v7400;

    // 0x140f98499: imul rdi, qword ptr [rbp - 0x118]
    rdi = v2838;

    // 0x140f984a1: mov rax, qword ptr [rbp - 0x130]
    rax = v3166;

    // 0x140f984b9: mov r15, qword ptr [rbp - 0x138]
    r15 = v3153;

    // 0x140f984da: mov al, byte ptr [rbp - 0x68]
    rax = t218;

    // 0x140f984dd: and al, byte ptr [rbp - 1]
    rax = t219;

    // 0x140f984e0: and al, byte ptr [rbp - 0x70]
    rax = t220;

    // 0x140f984e3: movzx edi, al
    rdi = t221;

    // 0x140f984e9: or rdi, rsi
    rdi = v7328;

    // 0x140f984ec: imul r15, rdi
    r15 = v7452;

    // 0x140f984f0: imul rdi, r10
    rdi = v7444;

    // 0x140f98510: mov rsi, qword ptr [rbp - 0x140]
    rsi = v3179;

    // 0x140f98517: sub rsi, rcx
    rsi = t222;

    // 0x140f9851a: imul rsi, rdx
    rsi = t223;

    // 0x140f9851e: add rsi, rcx
    rsi = t224;

    // 0x140f98528: mov rax, qword ptr [rbp - 0x60]
    rax = v5352;

    // 0x140f9852c: mov rcx, qword ptr [rbp - 0x30]
    rcx = v6389;

    // 0x140f98530: sub rcx, rax
    rcx = t225;

    // 0x140f9853d: add rdx, rcx
    rdx = t226;

    // 0x140f98540: mov rcx, qword ptr [rbp - 0x18]
    rcx = v6358;

    // 0x140f98544: imul rdx, rcx
    rdx = t227;

    // 0x140f98548: add rdx, rax
    rdx = t228;

    // 0x140f98555: sub rsi, rdx
    rsi = t229;

    // 0x140f98558: mov rax, qword ptr [rbp - 0x28]
    rax = v6587;

    // 0x140f98560: sub r11, rdx
    r11 = t230;

    // 0x140f98563: sub r11, rsi
    r11 = v7636;

    // 0x140f98570: add rdi, r11
    rdi = t231;

    // 0x140f98573: add rdx, qword ptr [rbp - 0x88]
    rdx = t232;

    // 0x140f9857a: add rdx, rsi
    rdx = v7662;

    // 0x140f98587: add rsi, rdx
    rsi = t233;

    // 0x140f9858a: mov r11, r9
    r11 = v7337;

    // 0x140f98591: add rsi, rdi
    rsi = v7680;

    // 0x140f985a5: mov rdi, qword ptr [rbp - 0x50]
    rdi = v5524;

    // 0x140f985a9: imul rdx, rdi
    rdx = t234;

    // 0x140f985b7: add rsi, rdx
    rsi = t235;

    // 0x140f985ba: imul rsi, r12
    rsi = v7723;

    // 0x140f985be: sub rdx, rsi
    rdx = t236;

    // 0x140f985cb: add r8, rdx
    r8 = t237;

    // 0x140f985ce: imul r8, qword ptr [rbp - 0x10]
    r8 = v7745;

    // 0x140f985dd: imul rdi, r9
    rdi = t238;

    // 0x140f985e1: sub rdx, r8
    rdx = t239;

    // 0x140f985e4: add r9, rdx
    r9 = t240;

    // 0x140f985e7: imul r9, rcx
    r9 = t241;

    // 0x140f985eb: sub rdx, r9
    rdx = t242;

    // 0x140f985f8: add r10, rdx
    r10 = t243;

    // 0x140f985ff: sub rdx, r10
    rdx = v7783;

    // 0x140f9860c: add rdx, rax
    rdx = t244;

    // 0x140f98613: add rdi, qword ptr [rbp - 0x98]
    rdi = t245;

    // 0x140f9861a: add rdi, rsi
    rdi = t246;

    // 0x140f9861d: add rdi, r8
    rdi = t247;

    // 0x140f98620: add rdi, r9
    rdi = t248;

    // 0x140f98623: add rdi, r10
    rdi = v7851;

    // 0x140f98626: add rdi, rdx
    rdi = v7859;

    // 0x140f98633: add rax, rdi
    rax = t249;

    // 0x140f98636: add rax, qword ptr [rbp - 0x38]
    rax = t250;

    // 0x140f9863a: mov r12, rbx
    r12 = v7129;

    // 0x140f98644: pop rbp
    rbp = v2057;

    // 0x140427215: mov rsp, r12
    rsp = v7893;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7072;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7259;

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
    rax = v7288;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v7350;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v7385;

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
    rbx = v7416;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7565;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140427225: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t251;
    *(uint8_t*)0x7fff001fee4e = t252;
    *(uint8_t*)0x7fff001fee4d = t253;
    *(uint8_t*)0x7fff001fee4c = t254;
    *(uint8_t*)0x7fff001fee4b = t255;
    *(uint8_t*)0x7fff001fee4a = t256;
    *(uint8_t*)0x7fff001fee49 = t257;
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
    *(uint8_t*)0x7fff001fee77 = t258;
    *(uint8_t*)0x7fff001fee76 = t259;
    *(uint8_t*)0x7fff001fee75 = t260;
    *(uint8_t*)0x7fff001fee74 = t261;
    *(uint8_t*)0x7fff001fee73 = t262;
    *(uint8_t*)0x7fff001fee72 = t263;
    *(uint8_t*)0x7fff001fee71 = t264;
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
    *(uint8_t*)0x7fff001fee97 = t265;
    *(uint8_t*)0x7fff001fee96 = t266;
    *(uint8_t*)0x7fff001fee95 = t267;
    *(uint8_t*)0x7fff001fee94 = t268;
    *(uint8_t*)0x7fff001fee93 = t269;
    *(uint8_t*)0x7fff001fee92 = t270;
    *(uint8_t*)0x7fff001fee91 = t271;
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
    *(uint8_t*)0x7fff001feecf = t272;
    *(uint8_t*)0x7fff001feece = t273;
    *(uint8_t*)0x7fff001feecd = t274;
    *(uint8_t*)0x7fff001feecc = t275;
    *(uint8_t*)0x7fff001feecb = t276;
    *(uint8_t*)0x7fff001feeca = t277;
    *(uint8_t*)0x7fff001feec9 = t278;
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
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t279;
    *(uint8_t*)0x7fff001fee26 = t280;
    *(uint8_t*)0x7fff001fee25 = t281;
    *(uint8_t*)0x7fff001fee24 = t282;
    *(uint8_t*)0x7fff001fee23 = t283;
    *(uint8_t*)0x7fff001fee22 = t284;
    *(uint8_t*)0x7fff001fee21 = t285;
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
    *(uint8_t*)0x7fff001fef2f = t286;
    *(uint8_t*)0x7fff001fef2e = t287;
    *(uint8_t*)0x7fff001fef2d = t288;
    *(uint8_t*)0x7fff001fef2c = t289;
    *(uint8_t*)0x7fff001fef2b = t290;
    *(uint8_t*)0x7fff001fef2a = t291;
    *(uint8_t*)0x7fff001fef29 = t292;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t293;
    *(uint8_t*)0x7fff001fef3e = t294;
    *(uint8_t*)0x7fff001fef3d = t295;
    *(uint8_t*)0x7fff001fef3c = t296;
    *(uint8_t*)0x7fff001fef3b = t297;
    *(uint8_t*)0x7fff001fef3a = t298;
    *(uint8_t*)0x7fff001fef39 = t299;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t300;
    *(uint8_t*)0x7fff001fef46 = t301;
    *(uint8_t*)0x7fff001fef45 = t302;
    *(uint8_t*)0x7fff001fef44 = t303;
    *(uint8_t*)0x7fff001fef43 = t304;
    *(uint8_t*)0x7fff001fef42 = t305;
    *(uint8_t*)0x7fff001fef41 = t306;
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
    *(uint8_t*)0x7fff001fef67 = t307;
    *(uint8_t*)0x7fff001fef66 = t308;
    *(uint8_t*)0x7fff001fef65 = t309;
    *(uint8_t*)0x7fff001fef64 = t310;
    *(uint8_t*)0x7fff001fef63 = t311;
    *(uint8_t*)0x7fff001fef62 = t312;
    *(uint8_t*)0x7fff001fef61 = t313;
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
    *(uint8_t*)0x7fff001fef97 = t314;
    *(uint8_t*)0x7fff001fef96 = t315;
    *(uint8_t*)0x7fff001fef95 = t316;
    *(uint8_t*)0x7fff001fef94 = t317;
    *(uint8_t*)0x7fff001fef93 = t318;
    *(uint8_t*)0x7fff001fef92 = t319;
    *(uint8_t*)0x7fff001fef91 = t320;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t321;
    *(uint8_t*)0x7fff001fef9e = t322;
    *(uint8_t*)0x7fff001fef9d = t323;
    *(uint8_t*)0x7fff001fef9c = t324;
    *(uint8_t*)0x7fff001fef9b = t325;
    *(uint8_t*)0x7fff001fef9a = t326;
    *(uint8_t*)0x7fff001fef99 = t327;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t328;
    *(uint8_t*)0x7fff001fefb6 = t329;
    *(uint8_t*)0x7fff001fefb5 = t330;
    *(uint8_t*)0x7fff001fefb4 = t331;
    *(uint8_t*)0x7fff001fefb3 = t332;
    *(uint8_t*)0x7fff001fefb2 = t333;
    *(uint8_t*)0x7fff001fefb1 = t334;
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

    // 0x1403c7a3d: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14223f7e1: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14223f7f2: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x140f97610: push rbp
    *(uint8_t*)0x7fff001fee37 = t307;
    *(uint8_t*)0x7fff001fee36 = t308;
    *(uint8_t*)0x7fff001fee35 = t309;
    *(uint8_t*)0x7fff001fee34 = t310;
    *(uint8_t*)0x7fff001fee33 = t311;
    *(uint8_t*)0x7fff001fee32 = t312;
    *(uint8_t*)0x7fff001fee31 = t313;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140f9762d: cmp r15, rax
    *(bytes<0>*)<sym> = 0xe621ecf82207470d;

    // 0x140f97630: setb byte ptr [rbp - 4]
    *(uint8_t*)0x7fff001fee2c = 0x1;

    // 0x140f97640: cmp r15, rax
    *(bytes<0>*)<sym> = 0x5bcbccd5f7baca32;

    // 0x140f97646: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v2825;

    // 0x140f9765e: cmp r15, rax
    *(bytes<0>*)<sym> = 0xe621ecf82207470e;

    // 0x140f97671: cmp r15, rax
    *(bytes<0>*)<sym> = 0x5bcbccd5f7baca31;

    // 0x140f97677: mov byte ptr [rbp - 3], cl
    *(uint8_t*)0x7fff001fee2d = 0x0;

    // 0x140f97686: cmp r15, rax
    *(bytes<0>*)<sym> = 0x1d04931162b8e330;

    // 0x140f9768d: mov qword ptr [rbp - 0x30], rsi
    *(uint64_t*)0x7fff001fee00 = v2894;

    // 0x140f976f3: mov qword ptr [rbp - 0xf0], r8
    *(uint8_t*)0x7fff001fed47 = t335;
    *(uint8_t*)0x7fff001fed46 = t336;
    *(uint8_t*)0x7fff001fed45 = t337;
    *(uint8_t*)0x7fff001fed44 = t338;
    *(uint8_t*)0x7fff001fed43 = t339;
    *(uint8_t*)0x7fff001fed42 = t340;
    *(uint8_t*)0x7fff001fed41 = t341;
    *(uint64_t*)0x7fff001fed40 = v3000;

    // 0x140f976fe: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = 0xda;
    *(uint8_t*)0x7fff001fedae = 0xe5;
    *(uint8_t*)0x7fff001fedad = 0xf4;
    *(uint8_t*)0x7fff001fedac = 0x7e;
    *(uint8_t*)0x7fff001fedab = 0x1;
    *(uint8_t*)0x7fff001fedaa = 0x92;
    *(uint8_t*)0x7fff001feda9 = 0x29;
    *(uint64_t*)0x7fff001feda8 = v3021;

    // 0x140f9770a: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = t342;
    *(uint8_t*)0x7fff001fed2e = t343;
    *(uint8_t*)0x7fff001fed2d = t344;
    *(uint8_t*)0x7fff001fed2c = t345;
    *(uint8_t*)0x7fff001fed2b = t346;
    *(uint8_t*)0x7fff001fed2a = t347;
    *(uint8_t*)0x7fff001fed29 = t348;
    *(uint64_t*)0x7fff001fed28 = v3034;

    // 0x140f9771b: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t349;
    *(uint8_t*)0x7fff001fedee = t350;
    *(uint8_t*)0x7fff001feded = t351;
    *(uint8_t*)0x7fff001fedec = t352;
    *(uint8_t*)0x7fff001fedeb = t353;
    *(uint8_t*)0x7fff001fedea = t354;
    *(uint8_t*)0x7fff001fede9 = t355;
    *(uint64_t*)0x7fff001fede8 = v3049;

    // 0x140f97727: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = t356;
    *(uint8_t*)0x7fff001fed3e = t357;
    *(uint8_t*)0x7fff001fed3d = t358;
    *(uint8_t*)0x7fff001fed3c = t359;
    *(uint8_t*)0x7fff001fed3b = t360;
    *(uint8_t*)0x7fff001fed3a = t361;
    *(uint8_t*)0x7fff001fed39 = t362;
    *(uint64_t*)0x7fff001fed38 = v3062;

    // 0x140f97736: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v3075;

    // 0x140f97742: mov qword ptr [rbp - 0x98], r8
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x1;
    *(uint8_t*)0x7fff001fed9b = 0x40;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x3d;
    *(uint64_t*)0x7fff001fed98 = v3088;

    // 0x140f97751: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v3101;

    // 0x140f9775d: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = t363;
    *(uint8_t*)0x7fff001fed36 = t364;
    *(uint8_t*)0x7fff001fed35 = t365;
    *(uint8_t*)0x7fff001fed34 = t366;
    *(uint8_t*)0x7fff001fed33 = t367;
    *(uint8_t*)0x7fff001fed32 = t368;
    *(uint8_t*)0x7fff001fed31 = t369;
    *(uint64_t*)0x7fff001fed30 = v3114;

    // 0x140f9776c: mov qword ptr [rbp - 0x90], r8
    *(uint8_t*)0x7fff001feda7 = t370;
    *(uint8_t*)0x7fff001feda6 = t371;
    *(uint8_t*)0x7fff001feda5 = t372;
    *(uint8_t*)0x7fff001feda4 = t373;
    *(uint8_t*)0x7fff001feda3 = t374;
    *(uint8_t*)0x7fff001feda2 = t375;
    *(uint8_t*)0x7fff001feda1 = t376;
    *(uint64_t*)0x7fff001feda0 = v3127;

    // 0x140f9777b: mov qword ptr [rbp - 0x28], r8
    *(uint8_t*)0x7fff001fee0f = t377;
    *(uint8_t*)0x7fff001fee0e = t378;
    *(uint8_t*)0x7fff001fee0d = t379;
    *(uint8_t*)0x7fff001fee0c = t380;
    *(uint8_t*)0x7fff001fee0b = t381;
    *(uint8_t*)0x7fff001fee0a = t382;
    *(uint8_t*)0x7fff001fee09 = t383;
    *(uint64_t*)0x7fff001fee08 = v3140;

    // 0x140f97787: mov qword ptr [rbp - 0x138], r8
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v3153;

    // 0x140f97796: mov qword ptr [rbp - 0x130], r8
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v3166;

    // 0x140f977a5: mov qword ptr [rbp - 0x140], r8
    *(uint8_t*)0x7fff001fecf7 = t384;
    *(uint8_t*)0x7fff001fecf6 = t385;
    *(uint8_t*)0x7fff001fecf5 = t386;
    *(uint8_t*)0x7fff001fecf4 = t387;
    *(uint8_t*)0x7fff001fecf3 = t388;
    *(uint8_t*)0x7fff001fecf2 = t389;
    *(uint8_t*)0x7fff001fecf1 = t390;
    *(uint64_t*)0x7fff001fecf0 = v3179;

    // 0x140f977b6: mov qword ptr [r8 + rdi], rax
    *(uint8_t*)0x7fff001fece7 = t391;
    *(uint8_t*)0x7fff001fece6 = t392;
    *(uint8_t*)0x7fff001fece5 = t393;
    *(uint8_t*)0x7fff001fece4 = t394;
    *(uint8_t*)0x7fff001fece3 = t395;
    *(uint8_t*)0x7fff001fece2 = t396;
    *(uint8_t*)0x7fff001fece1 = t397;
    *(uint64_t*)0x7fff001fece0 = v3008;

    // 0x140f977ea: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t398;
    *(uint8_t*)0x7fff001fedc6 = t399;
    *(uint8_t*)0x7fff001fedc5 = t400;
    *(uint8_t*)0x7fff001fedc4 = t401;
    *(uint8_t*)0x7fff001fedc3 = t402;
    *(uint8_t*)0x7fff001fedc2 = t403;
    *(uint8_t*)0x7fff001fedc1 = t404;
    *(uint64_t*)0x7fff001fedc0 = v3256;

    // 0x140f97815: mov qword ptr [rbp - 0x118], rbx
    *(uint8_t*)0x7fff001fed1f = t405;
    *(uint8_t*)0x7fff001fed1e = t406;
    *(uint8_t*)0x7fff001fed1d = t407;
    *(uint8_t*)0x7fff001fed1c = t408;
    *(uint8_t*)0x7fff001fed1b = t409;
    *(uint8_t*)0x7fff001fed1a = t410;
    *(uint8_t*)0x7fff001fed19 = t411;
    *(uint64_t*)0x7fff001fed18 = v2838;

    // 0x140f9782c: movzx ebx, word ptr [r9 + rax]
    *(bytes<0>*)<sym> = t412;
    *(bytes<0>*)<sym> = t413;

    // 0x140f9783b: mov word ptr [r9 + r8], bx
    *(uint8_t*)0x7fff001fece1 = t397;
    *(uint16_t*)0x7fff001fece0 = v3339;

    // 0x140f97874: movzx eax, word ptr [r9 + r8]
    *(bytes<0>*)<sym> = t413;

    // 0x140f97879: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = t414;
    *(uint8_t*)0x7fff001fed4e = t415;
    *(uint8_t*)0x7fff001fed4d = t416;
    *(uint8_t*)0x7fff001fed4c = t417;
    *(uint8_t*)0x7fff001fed4b = t418;
    *(uint8_t*)0x7fff001fed4a = t419;
    *(uint8_t*)0x7fff001fed49 = t397;
    *(uint64_t*)0x7fff001fed48 = v3402;

    // 0x140f978c5: mov qword ptr [rbp - 0x110], r9
    *(uint8_t*)0x7fff001fed27 = 0x72;
    *(uint8_t*)0x7fff001fed26 = 0xb9;
    *(uint8_t*)0x7fff001fed25 = 0xd8;
    *(uint8_t*)0x7fff001fed24 = 0x14;
    *(uint8_t*)0x7fff001fed23 = 0xe0;
    *(uint8_t*)0x7fff001fed22 = 0x89;
    *(uint8_t*)0x7fff001fed21 = 0xe5;
    *(uint64_t*)0x7fff001fed20 = v3480;

    // 0x140f978dc: mov qword ptr [rbp - 0x120], rbx
    *(uint8_t*)0x7fff001fed17 = 0x72;
    *(uint8_t*)0x7fff001fed16 = 0x4c;
    *(uint8_t*)0x7fff001fed15 = 0x6a;
    *(uint8_t*)0x7fff001fed14 = 0x9b;
    *(uint8_t*)0x7fff001fed13 = 0xf6;
    *(uint8_t*)0x7fff001fed12 = 0xc4;
    *(uint8_t*)0x7fff001fed11 = 0xe1;
    *(uint64_t*)0x7fff001fed10 = v3507;

    // 0x140f978e7: mov qword ptr [rbp - 0x128], r10
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v3526;

    // 0x140f978f8: mov word ptr [r9 + r8], ax
    *(uint8_t*)0x7fff001fece1 = t397;
    *(uint16_t*)0x7fff001fece0 = v3339;

    // 0x140f9790b: movdqu xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint8_t*)0x7fff001fece8 = 0x0;
    *(uint8_t*)0x7fff001fece7 = 0x72;
    *(uint8_t*)0x7fff001fece6 = 0x4c;
    *(uint8_t*)0x7fff001fece5 = 0x6a;
    *(uint8_t*)0x7fff001fece4 = 0x9b;
    *(uint8_t*)0x7fff001fece3 = 0xf6;
    *(uint8_t*)0x7fff001fece2 = 0xc4;
    *(uint8_t*)0x7fff001fece1 = 0xe1;
    *(uint128_t*)0x7fff001fece0 = 0x724c6a9bf6c4e132;

    // 0x140f97931: mov qword ptr [rbp - 0xe0], r13
    *(uint8_t*)0x7fff001fed57 = t420;
    *(uint8_t*)0x7fff001fed56 = t421;
    *(uint8_t*)0x7fff001fed55 = t422;
    *(uint8_t*)0x7fff001fed54 = t423;
    *(uint8_t*)0x7fff001fed53 = t424;
    *(uint8_t*)0x7fff001fed52 = t425;
    *(uint8_t*)0x7fff001fed51 = t426;
    *(uint64_t*)0x7fff001fed50 = v3047;

    // 0x140f9794c: mov qword ptr [rbp - 0x78], r11
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v2859;

    // 0x140f97953: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t427;
    *(uint8_t*)0x7fff001fede6 = t428;
    *(uint8_t*)0x7fff001fede5 = t429;
    *(uint8_t*)0x7fff001fede4 = t430;
    *(uint8_t*)0x7fff001fede3 = t431;
    *(uint8_t*)0x7fff001fede2 = t432;
    *(uint8_t*)0x7fff001fede1 = t433;
    *(uint64_t*)0x7fff001fede0 = v3674;

    // 0x140f97971: mov qword ptr [rbp - 0x38], r15
    *(uint64_t*)0x7fff001fedf8 = v2792;

    // 0x140f979d6: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0x4b;
    *(uint8_t*)0x7fff001fedce = 0x47;
    *(uint8_t*)0x7fff001fedcd = 0xdc;
    *(uint8_t*)0x7fff001fedcc = 0x61;
    *(uint8_t*)0x7fff001fedcb = 0x4f;
    *(uint8_t*)0x7fff001fedca = 0x59;
    *(uint8_t*)0x7fff001fedc9 = 0xc6;
    *(uint64_t*)0x7fff001fedc8 = v3839;

    // 0x140f979df: mov qword ptr [rbp - 0xd8], r12
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x7f;
    *(uint8_t*)0x7fff001fed5c = 0xff;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x1f;
    *(uint8_t*)0x7fff001fed59 = 0xee;
    *(uint64_t*)0x7fff001fed58 = v2673;

    // 0x140f979f7: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v3889;

    // 0x140f97a1e: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v3933;

    // 0x140f97a8b: cmp r10d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140f97a91: cmp ecx, ebx
    *(bytes<0>*)<sym> = 0x7c8ba93;

    // 0x140f97acd: mov qword ptr [rbp - 0x60], rcx
    *(uint64_t*)0x7fff001fedd0 = v4204;

    // 0x140f97ae7: cmp qword ptr [rbp - 0x58], r14
    *(bytes<0>*)<sym> = v3933;

    // 0x140f97af4: cmp r14, r8
    *(bytes<0>*)<sym> = v3968;

    // 0x140f97b14: test r13d, 0x7ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140f97b22: cmp ebx, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140f97b2f: cmp r11d, dword ptr [rbp - 0x20]
    *(bytes<0>*)<sym> = 0x67dcf58;

    // 0x140f97b93: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v4507;

    // 0x140f97be7: mov dword ptr [rbp - 0x20], ecx
    *(uint32_t*)0x7fff001fee10 = 0x0;

    // 0x140f97bf6: cmp r14d, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x140f97bfc: cmp eax, r8d
    *(bytes<0>*)<sym> = 0x1c0b94d;

    // 0x140f97c4d: cmp qword ptr [rbp - 0x40], r9
    *(bytes<0>*)<sym> = v4507;

    // 0x140f97c58: cmp r9, r15
    *(bytes<0>*)<sym> = v4551;

    // 0x140f97c75: cmp r8d, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140f97c7f: test esi, 0xfffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140f97c93: cmp r11d, dword ptr [rbp - 0x20]
    *(bytes<0>*)<sym> = 0x6094d4e;

    // 0x140f97cb6: mov qword ptr [rbp - 0x58], r13
    *(uint8_t*)0x7fff001feddf = 0xb4;
    *(uint8_t*)0x7fff001fedde = 0x73;
    *(uint8_t*)0x7fff001feddd = 0xee;
    *(uint8_t*)0x7fff001feddc = 0x7a;
    *(uint8_t*)0x7fff001feddb = 0xc7;
    *(uint8_t*)0x7fff001fedda = 0xc8;
    *(uint8_t*)0x7fff001fedd9 = 0xba;
    *(uint64_t*)0x7fff001fedd8 = v4448;

    // 0x140f97cbd: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x29;
    *(uint8_t*)0x7fff001fee16 = 0xec;
    *(uint8_t*)0x7fff001fee15 = 0xa6;
    *(uint8_t*)0x7fff001fee14 = 0x5a;
    *(uint8_t*)0x7fff001fee13 = 0x19;
    *(uint8_t*)0x7fff001fee12 = 0xf7;
    *(uint8_t*)0x7fff001fee11 = 0xfe;
    *(uint64_t*)0x7fff001fee10 = v5052;

    // 0x140f97cd2: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0xde;
    *(uint8_t*)0x7fff001fedf6 = 0x60;
    *(uint8_t*)0x7fff001fedf5 = 0x94;
    *(uint8_t*)0x7fff001fedf4 = 0xd4;
    *(uint8_t*)0x7fff001fedf3 = 0xe1;
    *(uint8_t*)0x7fff001fedf2 = 0xc0;
    *(uint8_t*)0x7fff001fedf1 = 0xb9;
    *(uint64_t*)0x7fff001fedf0 = v5093;

    // 0x140f97db0: mov qword ptr [rbp - 0x60], r9
    *(uint8_t*)0x7fff001fedd7 = t434;
    *(uint8_t*)0x7fff001fedd6 = t435;
    *(uint8_t*)0x7fff001fedd5 = t436;
    *(uint8_t*)0x7fff001fedd4 = t437;
    *(uint8_t*)0x7fff001fedd3 = t438;
    *(uint8_t*)0x7fff001fedd2 = t439;
    *(uint8_t*)0x7fff001fedd1 = t440;
    *(uint64_t*)0x7fff001fedd0 = v5352;

    // 0x140f97e05: cmp r9, rcx
    *(bytes<0>*)<sym> = t441;

    // 0x140f97e48: and r9d, esi
    *(bytes<0>*)<sym> = t442;

    // 0x140f97e4e: mov qword ptr [rbp - 0x50], r9
    *(uint8_t*)0x7fff001fede7 = t443;
    *(uint8_t*)0x7fff001fede6 = t444;
    *(uint8_t*)0x7fff001fede5 = t445;
    *(uint8_t*)0x7fff001fede4 = t446;
    *(uint8_t*)0x7fff001fede3 = t447;
    *(uint8_t*)0x7fff001fede2 = t448;
    *(uint8_t*)0x7fff001fede1 = t449;
    *(uint64_t*)0x7fff001fede0 = v5524;

    // 0x140f97ef6: mov qword ptr [rbp - 0xb8], r9
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v5718;

    // 0x140f97f04: mov qword ptr [rbp - 0xc8], r8
    *(uint8_t*)0x7fff001fed6f = 0xaf;
    *(uint8_t*)0x7fff001fed6e = 0xff;
    *(uint8_t*)0x7fff001fed6d = 0xbb;
    *(uint8_t*)0x7fff001fed6c = 0x3c;
    *(uint8_t*)0x7fff001fed6b = 0xff;
    *(uint8_t*)0x7fff001fed6a = 0xb9;
    *(uint8_t*)0x7fff001fed69 = 0xfd;
    *(uint64_t*)0x7fff001fed68 = v5735;

    // 0x140f97f1e: mov qword ptr [rbp - 0xd0], r15
    *(uint8_t*)0x7fff001fed67 = 0x72;
    *(uint8_t*)0x7fff001fed66 = 0x4c;
    *(uint8_t*)0x7fff001fed65 = 0x6a;
    *(uint8_t*)0x7fff001fed64 = 0x9b;
    *(uint8_t*)0x7fff001fed63 = 0xf6;
    *(uint8_t*)0x7fff001fed62 = 0xc4;
    *(uint8_t*)0x7fff001fed61 = 0xe1;
    *(uint64_t*)0x7fff001fed60 = v5617;

    // 0x140f97f56: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = 0x17;
    *(uint8_t*)0x7fff001fed76 = 0x25;
    *(uint8_t*)0x7fff001fed75 = 0xb0;
    *(uint8_t*)0x7fff001fed74 = 0x6f;
    *(uint8_t*)0x7fff001fed73 = 0xf6;
    *(uint8_t*)0x7fff001fed72 = 0xa;
    *(uint8_t*)0x7fff001fed71 = 0x57;
    *(uint64_t*)0x7fff001fed70 = v5840;

    // 0x140f97f92: mov qword ptr [rbp - 0xb0], r10
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v5904;

    // 0x140f9806b: mov byte ptr [rbp - 2], bl
    *(uint8_t*)0x7fff001fee2e = 0x9a;

    // 0x140f98084: mov qword ptr [rbp - 0x10], rsi
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6199;

    // 0x140f980d3: cmp r9, rcx
    *(bytes<0>*)<sym> = t450;

    // 0x140f98102: movzx ecx, dl
    *(bytes<0>*)<sym> = t451;
    *(bytes<0>*)<sym> = t452;

    // 0x140f98105: and r8d, ecx
    *(bytes<0>*)<sym> = t453;

    // 0x140f9810b: mov qword ptr [rbp - 0x18], r8
    *(uint8_t*)0x7fff001fee1f = t454;
    *(uint8_t*)0x7fff001fee1e = t455;
    *(uint8_t*)0x7fff001fee1d = t456;
    *(uint8_t*)0x7fff001fee1c = t457;
    *(uint8_t*)0x7fff001fee1b = t458;
    *(uint8_t*)0x7fff001fee1a = t459;
    *(uint8_t*)0x7fff001fee19 = t460;
    *(uint64_t*)0x7fff001fee18 = v6358;

    // 0x140f98119: mov qword ptr [rbp - 0x30], r9
    *(uint8_t*)0x7fff001fee07 = t461;
    *(uint8_t*)0x7fff001fee06 = t462;
    *(uint8_t*)0x7fff001fee05 = t463;
    *(uint8_t*)0x7fff001fee04 = t464;
    *(uint8_t*)0x7fff001fee03 = t465;
    *(uint8_t*)0x7fff001fee02 = t466;
    *(uint8_t*)0x7fff001fee01 = t467;
    *(uint64_t*)0x7fff001fee00 = v6389;

    // 0x140f98126: mov qword ptr [rbp - 0xa0], rbx
    *(uint8_t*)0x7fff001fed97 = t468;
    *(uint8_t*)0x7fff001fed96 = t469;
    *(uint8_t*)0x7fff001fed95 = t470;
    *(uint8_t*)0x7fff001fed94 = t471;
    *(uint8_t*)0x7fff001fed93 = t472;
    *(uint8_t*)0x7fff001fed92 = t473;
    *(uint8_t*)0x7fff001fed91 = t474;
    *(uint64_t*)0x7fff001fed90 = v6216;

    // 0x140f981bc: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v6587;

    // 0x140f981d1: cmp r12, rcx
    *(bytes<0>*)<sym> = t475;

    // 0x140f981e7: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0xe1;
    *(uint64_t*)0x7fff001fed88 = v6625;

    // 0x140f981f2: mov byte ptr [rbp - 1], r15b
    *(uint8_t*)0x7fff001fee2f = t476;
    *(uint8_t*)0x7fff001fee2f = t476;

    // 0x140f9822d: mov qword ptr [rcx + r11], r13
    *(uint8_t*)0x7fff001ff00f = 0xde;
    *(uint8_t*)0x7fff001ff00e = 0x60;
    *(uint8_t*)0x7fff001ff00d = 0x94;
    *(uint8_t*)0x7fff001ff00c = 0xd4;
    *(uint8_t*)0x7fff001ff00b = 0xe1;
    *(uint8_t*)0x7fff001ff00a = 0xc0;
    *(uint8_t*)0x7fff001ff009 = 0xb9;
    *(uint64_t*)0x7fff001ff008 = v6688;

    // 0x140f98245: cmp r12, rcx
    *(bytes<0>*)<sym> = t477;

    // 0x140f98289: cmp r12, rcx
    *(bytes<0>*)<sym> = t478;

    // 0x140f982f0: movzx eax, r14b
    *(bytes<0>*)<sym> = t479;
    *(bytes<0>*)<sym> = t480;

    // 0x140f982fe: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v6943;

    // 0x140f983a1: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t481;
    *(uint8_t*)0x7fff001fedfe = t482;
    *(uint8_t*)0x7fff001fedfd = t483;
    *(uint8_t*)0x7fff001fedfc = t484;
    *(uint8_t*)0x7fff001fedfb = t485;
    *(uint8_t*)0x7fff001fedfa = t486;
    *(uint8_t*)0x7fff001fedf9 = t487;
    *(uint64_t*)0x7fff001fedf8 = v7116;

    // 0x140f983ac: mov qword ptr [rbx], rax
    *(uint8_t*)0x7fff001fee47 = t481;
    *(uint8_t*)0x7fff001fee46 = t482;
    *(uint8_t*)0x7fff001fee45 = t483;
    *(uint8_t*)0x7fff001fee44 = t484;
    *(uint8_t*)0x7fff001fee43 = t485;
    *(uint8_t*)0x7fff001fee42 = t486;
    *(uint8_t*)0x7fff001fee41 = t487;
    *(uint64_t*)0x7fff001fee40 = v7116;

    // 0x140f983af: mov qword ptr [rbx + 8], rdi
    *(uint8_t*)0x7fff001fee4f = t488;
    *(uint8_t*)0x7fff001fee4e = t489;
    *(uint8_t*)0x7fff001fee4d = t490;
    *(uint8_t*)0x7fff001fee4c = t491;
    *(uint8_t*)0x7fff001fee4b = t492;
    *(uint8_t*)0x7fff001fee4a = t493;
    *(uint8_t*)0x7fff001fee49 = t494;
    *(uint64_t*)0x7fff001fee48 = v7072;

    // 0x140f9840b: mov qword ptr [rbx + 0x30], r14
    *(uint8_t*)0x7fff001fee77 = t495;
    *(uint8_t*)0x7fff001fee76 = t496;
    *(uint8_t*)0x7fff001fee75 = t497;
    *(uint8_t*)0x7fff001fee74 = t498;
    *(uint8_t*)0x7fff001fee73 = t499;
    *(uint8_t*)0x7fff001fee72 = t500;
    *(uint8_t*)0x7fff001fee71 = t501;
    *(uint64_t*)0x7fff001fee70 = v7259;

    // 0x140f98419: mov qword ptr [rbx + 0xf0], r8
    *(uint8_t*)0x7fff001fef37 = t502;
    *(uint8_t*)0x7fff001fef36 = t503;
    *(uint8_t*)0x7fff001fef35 = t504;
    *(uint8_t*)0x7fff001fef34 = t505;
    *(uint8_t*)0x7fff001fef33 = t506;
    *(uint8_t*)0x7fff001fef32 = t507;
    *(uint8_t*)0x7fff001fef31 = t508;
    *(uint64_t*)0x7fff001fef30 = v7288;

    // 0x140f9844d: mov qword ptr [rbx + 0xf8], r8
    *(uint8_t*)0x7fff001fef3f = t509;
    *(uint8_t*)0x7fff001fef3e = t510;
    *(uint8_t*)0x7fff001fef3d = t511;
    *(uint8_t*)0x7fff001fef3c = t512;
    *(uint8_t*)0x7fff001fef3b = t513;
    *(uint8_t*)0x7fff001fef3a = t514;
    *(uint8_t*)0x7fff001fef39 = t515;
    *(uint64_t*)0x7fff001fef38 = v7350;

    // 0x140f98477: mov qword ptr [rbx + 0x100], r10
    *(uint8_t*)0x7fff001fef47 = t516;
    *(uint8_t*)0x7fff001fef46 = t517;
    *(uint8_t*)0x7fff001fef45 = t518;
    *(uint8_t*)0x7fff001fef44 = t519;
    *(uint8_t*)0x7fff001fef43 = t520;
    *(uint8_t*)0x7fff001fef42 = t521;
    *(uint8_t*)0x7fff001fef41 = t522;
    *(uint64_t*)0x7fff001fef40 = v7385;

    // 0x140f984d3: mov qword ptr [rbx + 0x150], rdi
    *(uint8_t*)0x7fff001fef97 = t523;
    *(uint8_t*)0x7fff001fef96 = t524;
    *(uint8_t*)0x7fff001fef95 = t525;
    *(uint8_t*)0x7fff001fef94 = t526;
    *(uint8_t*)0x7fff001fef93 = t527;
    *(uint8_t*)0x7fff001fef92 = t528;
    *(uint8_t*)0x7fff001fef91 = t529;
    *(uint64_t*)0x7fff001fef90 = v7416;

    // 0x140f984e3: movzx edi, al
    *(bytes<0>*)<sym> = t530;
    *(bytes<0>*)<sym> = t531;

    // 0x140f98502: mov qword ptr [rbx + 0x168], r15
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = v7521;

    // 0x140f98509: mov qword ptr [rbx + 0x160], rdi
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint64_t*)0x7fff001fefa0 = v7513;

    // 0x140f98521: mov qword ptr [rbx + 0x170], rsi
    *(uint8_t*)0x7fff001fefb7 = t532;
    *(uint8_t*)0x7fff001fefb6 = t533;
    *(uint8_t*)0x7fff001fefb5 = t534;
    *(uint8_t*)0x7fff001fefb4 = t535;
    *(uint8_t*)0x7fff001fefb3 = t536;
    *(uint8_t*)0x7fff001fefb2 = t537;
    *(uint8_t*)0x7fff001fefb1 = t538;
    *(uint64_t*)0x7fff001fefb0 = v7565;

    // 0x140f98594: mov qword ptr [rbx + 0x198], rsi
    *(uint8_t*)0x7fff001fefdf = t539;
    *(uint8_t*)0x7fff001fefde = t540;
    *(uint8_t*)0x7fff001fefdd = t541;
    *(uint8_t*)0x7fff001fefdc = t542;
    *(uint8_t*)0x7fff001fefdb = t543;
    *(uint8_t*)0x7fff001fefda = t544;
    *(uint8_t*)0x7fff001fefd9 = t545;
    *(uint64_t*)0x7fff001fefd8 = v7694;

    // 0x140427218: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x42;
    *(uint8_t*)0x7fff001fee39 = 0x72;
    *(uint64_t*)0x7fff001fee38 = 0x14042721d;

    // 0x140427225: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x42;
    *(uint8_t*)0x7fff001feff9 = 0x72;
    *(uint64_t*)0x7fff001feff8 = 0x140427229;

    // 0xde6094d4e1c0b94d: add byte ptr [rax], al
    *(uint8_t*)0xde6094d4e1c0b94d = t546;
    *(uint8_t*)0xde6094d4e1c0b94d = t546;

    // 0xde6094d4e1c0b94f: add byte ptr [rax], al
    *(uint8_t*)0xde6094d4e1c0b94d = t547;
    *(uint8_t*)0xde6094d4e1c0b94d = t547;

    // 0xde6094d4e1c0b951: add byte ptr [rax], al
    *(uint8_t*)0xde6094d4e1c0b94d = t548;
    *(uint8_t*)0xde6094d4e1c0b94d = t548;

    // 0xde6094d4e1c0b953: add byte ptr [rax], al
    *(uint8_t*)0xde6094d4e1c0b94d = t549;
    *(uint8_t*)0xde6094d4e1c0b94d = t549;

    // 0xde6094d4e1c0b955: add byte ptr [rax], al
    *(uint8_t*)0xde6094d4e1c0b94d = t550;
    *(uint8_t*)0xde6094d4e1c0b94d = t550;

    // 0xde6094d4e1c0b957: add byte ptr [rax], al
    *(uint8_t*)0xde6094d4e1c0b94d = t551;
    *(uint8_t*)0xde6094d4e1c0b94d = t551;

    // 0xde6094d4e1c0b959: add byte ptr [rax], al
    *(uint8_t*)0xde6094d4e1c0b94d = t552;
    *(uint8_t*)0xde6094d4e1c0b94d = t552;

    // 0xde6094d4e1c0b95b: add byte ptr [rax], al
    *(uint8_t*)0xde6094d4e1c0b94d = t553;
    *(uint8_t*)0xde6094d4e1c0b94d = t553;

    // 0xde6094d4e1c0b95d: add byte ptr [rax], al
    *(uint8_t*)0xde6094d4e1c0b94d = t554;
    *(uint8_t*)0xde6094d4e1c0b94d = t554;

    // 0xde6094d4e1c0b95f: add byte ptr [rax], al
    *(uint8_t*)0xde6094d4e1c0b94d = t555;
    *(uint8_t*)0xde6094d4e1c0b94d = t555;

    // 0xde6094d4e1c0b961: add byte ptr [rax], al
    *(uint8_t*)0xde6094d4e1c0b94d = t556;
    *(uint8_t*)0xde6094d4e1c0b94d = t556;

    // 0xde6094d4e1c0b963: add byte ptr [rax], al
    *(uint8_t*)0xde6094d4e1c0b94d = t557;
    *(uint8_t*)0xde6094d4e1c0b94d = t557;

    // 0xde6094d4e1c0b965: add byte ptr [rax], al
    *(uint8_t*)0xde6094d4e1c0b94d = t558;
    *(uint8_t*)0xde6094d4e1c0b94d = t558;

    // 0xde6094d4e1c0b967: add byte ptr [rax], al
    *(uint8_t*)0xde6094d4e1c0b94d = t559;
    *(uint8_t*)0xde6094d4e1c0b94d = t559;

    // 0xde6094d4e1c0b969: add byte ptr [rax], al
    *(uint8_t*)0xde6094d4e1c0b94d = t560;
    *(uint8_t*)0xde6094d4e1c0b94d = t560;

    // 0xde6094d4e1c0b96b: add byte ptr [rax], al
    *(uint8_t*)0xde6094d4e1c0b94d = t561;
    *(uint8_t*)0xde6094d4e1c0b94d = t561;

    // 0xde6094d4e1c0b96d: add byte ptr [rax], al
    *(uint8_t*)0xde6094d4e1c0b94d = t562;
    *(uint8_t*)0xde6094d4e1c0b94d = t562;

    // 0xde6094d4e1c0b96f: add byte ptr [rax], al
    *(uint8_t*)0xde6094d4e1c0b94d = t563;
    *(uint8_t*)0xde6094d4e1c0b94d = t563;

    // 0xde6094d4e1c0b971: add byte ptr [rax], al
    *(uint8_t*)0xde6094d4e1c0b94d = t564;
    *(uint8_t*)0xde6094d4e1c0b94d = t564;

    // 0xde6094d4e1c0b973: add byte ptr [rax], al
    *(uint8_t*)0xde6094d4e1c0b94d = t565;
    *(uint8_t*)0xde6094d4e1c0b94d = t565;

    // 0xde6094d4e1c0b975: add byte ptr [rax], al
    *(uint8_t*)0xde6094d4e1c0b94d = t566;
    *(uint8_t*)0xde6094d4e1c0b94d = t566;

    // 0xde6094d4e1c0b977: add byte ptr [rax], al
    *(uint8_t*)0xde6094d4e1c0b94d = t567;
    *(uint8_t*)0xde6094d4e1c0b94d = t567;

    // 0xde6094d4e1c0b979: add byte ptr [rax], al
    *(uint8_t*)0xde6094d4e1c0b94d = t568;
    *(uint8_t*)0xde6094d4e1c0b94d = t568;

    // 0xde6094d4e1c0b97b: add byte ptr [rax], al
    *(uint8_t*)0xde6094d4e1c0b94d = t569;
    *(uint8_t*)0xde6094d4e1c0b94d = t569;

    // 0xde6094d4e1c0b97d: add byte ptr [rax], al
    *(uint8_t*)0xde6094d4e1c0b94d = t570;
    *(uint8_t*)0xde6094d4e1c0b94d = t570;

    // 0xde6094d4e1c0b97f: add byte ptr [rax], al
    *(uint8_t*)0xde6094d4e1c0b94d = t571;
    *(uint8_t*)0xde6094d4e1c0b94d = t571;

    // 0xde6094d4e1c0b981: add byte ptr [rax], al
    *(uint8_t*)0xde6094d4e1c0b94d = t572;
    *(uint8_t*)0xde6094d4e1c0b94d = t572;

    // 0xde6094d4e1c0b983: add byte ptr [rax], al
    *(uint8_t*)0xde6094d4e1c0b94d = t573;
    *(uint8_t*)0xde6094d4e1c0b94d = t573;

    // 0xde6094d4e1c0b985: add byte ptr [rax], al
    *(uint8_t*)0xde6094d4e1c0b94d = t574;
    *(uint8_t*)0xde6094d4e1c0b94d = t574;

    // 0xde6094d4e1c0b987: add byte ptr [rax], al
    *(uint8_t*)0xde6094d4e1c0b94d = t575;
    *(uint8_t*)0xde6094d4e1c0b94d = t575;

    // 0xde6094d4e1c0b989: add byte ptr [rax], al
    *(uint8_t*)0xde6094d4e1c0b94d = t576;
    *(uint8_t*)0xde6094d4e1c0b94d = t576;

    // 0xde6094d4e1c0b98b: add byte ptr [rax], al
    *(uint8_t*)0xde6094d4e1c0b94d = t577;
    *(uint8_t*)0xde6094d4e1c0b94d = t577;

    // 0xde6094d4e1c0b98d: add byte ptr [rax], al
    *(uint8_t*)0xde6094d4e1c0b94d = t578;
    *(uint8_t*)0xde6094d4e1c0b94d = t578;

    // 0xde6094d4e1c0b98f: add byte ptr [rax], al
    *(uint8_t*)0xde6094d4e1c0b94d = t579;
    *(uint8_t*)0xde6094d4e1c0b94d = t579;

    // 0xde6094d4e1c0b991: add byte ptr [rax], al
    *(uint8_t*)0xde6094d4e1c0b94d = t580;
    *(uint8_t*)0xde6094d4e1c0b94d = t580;

    // 0xde6094d4e1c0b993: add byte ptr [rax], al
    *(uint8_t*)0xde6094d4e1c0b94d = t581;
    *(uint8_t*)0xde6094d4e1c0b94d = t581;

    // 0xde6094d4e1c0b995: add byte ptr [rax], al
    *(uint8_t*)0xde6094d4e1c0b94d = t582;
    *(uint8_t*)0xde6094d4e1c0b94d = t582;

    // 0xde6094d4e1c0b997: add byte ptr [rax], al
    *(uint8_t*)0xde6094d4e1c0b94d = t583;
    *(uint8_t*)0xde6094d4e1c0b94d = t583;

    // 0xde6094d4e1c0b999: add byte ptr [rax], al
    *(uint8_t*)0xde6094d4e1c0b94d = t584;
    *(uint8_t*)0xde6094d4e1c0b94d = t584;

    // 0xde6094d4e1c0b99b: add byte ptr [rax], al
    *(uint8_t*)0xde6094d4e1c0b94d = t585;
    *(uint8_t*)0xde6094d4e1c0b94d = t585;

    // 0xde6094d4e1c0b99d: add byte ptr [rax], al
    *(uint8_t*)0xde6094d4e1c0b94d = t586;
    *(uint8_t*)0xde6094d4e1c0b94d = t586;

    // 0xde6094d4e1c0b99f: add byte ptr [rax], al
    *(uint8_t*)0xde6094d4e1c0b94d = t587;
    *(uint8_t*)0xde6094d4e1c0b94d = t587;

    // 0xde6094d4e1c0b9a1: add byte ptr [rax], al
    *(uint8_t*)0xde6094d4e1c0b94d = t588;
    *(uint8_t*)0xde6094d4e1c0b94d = t588;
```
