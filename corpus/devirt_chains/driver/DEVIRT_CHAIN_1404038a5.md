# Devirtualized pseudocode — chain driver_1404038a5

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1404038a5` |
| seed | `0x9a43bc2a2fcf423b` |
| insns_emulated | `4000` |
| expected_insns | `996` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xb473ee7ac7c8d18f` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 924 |
| raw mem_writes | 7081 |
| stmts after lifting | 8005 |
| constant-only writes before fold | 7119 |
| constant-only writes after fold  | 7119 |
| byte-stores coalesced | 120 |
| stmts killed by DCE | 6502 |
| CSE duplicate RHS avoided | 21 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.15 |

## Final register state (meta.final_regs)

```
   rax = 0xb473ee7ac7c8ba93
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0xb473ee7ac7c8d191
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
   t82 = (v5935 - v5942)
   t83 = (v5958 + v5950)
   t84 = (v5972 ^ v5968)
   t85 = (v5974 * v5968)
   t86 = (v5985 >> 0x3c)
   t87 = (v5994 >> 0x20)
   t88 = (v5996 >> (zext<64>(extract<7:0>(v5987)) & 0x3f))
   t89 = (v6003 ^ v5981)
   t90 = (v6022 * v5968)
   t91 = (v6035 ^ v6033)
   t92 = (v6037 * v6033)
   t93 = (v6048 >> 0x3c)
   t94 = (v6057 >> 0x20)
   t95 = (v6059 >> (zext<64>(extract<7:0>(v6050)) & 0x3f))
   t96 = (v6066 ^ v6044)
   t97 = (v6073 * v6033)
   t98 = (v6029 ^ v6080)
   t99 = (v6093 ^ v6091)
  t100 = (v6095 * v6091)
  t101 = (v6106 >> 0x3c)
  t102 = (v6115 >> 0x20)
  t103 = (v6117 >> (zext<64>(extract<7:0>(v6108)) & 0x3f))
  t104 = (v6131 ^ v6084)
  t105 = (v6124 ^ v6102)
  t106 = (v6140 * v6091)
  t107 = (v6147 ^ v6080)
  t108 = (v6158 ^ v6151)
  t109 = (v6189 - v6014)
  t110 = (v6160 | v6133)
  t111 = concat(extract<63:8>(v6218), ((v6223 == 1) ? 0x1 : 0x0))
  t112 = (v6229 ^ v6227)
  t113 = (v6231 * v6227)
  t114 = (v6242 >> 0x3c)
  t115 = (v6251 >> 0x20)
  t116 = (v6253 >> (zext<64>(extract<7:0>(v6244)) & 0x3f))
  t117 = concat(extract<63:8>(v6218), 0x0)
  t118 = (v6260 ^ v6238)
  t119 = (v6274 * v6227)
  t120 = (v6281 ^ v6080)
  t121 = concat(0x0, ((v6307 == 1) ? 0x1 : 0x0))
  t122 = (v6315 ^ v6313)
  t123 = (v6317 * v6313)
  t124 = (v6328 >> 0x3c)
  t125 = (v6337 >> 0x20)
  t126 = (v6339 >> (zext<64>(extract<7:0>(v6330)) & 0x3f))
  t127 = (v6346 ^ v6324)
  t128 = (v6375 * v6313)
  t129 = (v6382 ^ v6080)
  t130 = (v6404 - v6014)
  t131 = (v6435 + v6427)
  t132 = (v6460 ^ v6456)
  t133 = (v6462 * v6456)
  t134 = (v6473 >> 0x3c)
  t135 = (v6482 >> 0x20)
  t136 = (v6484 >> (zext<64>(extract<7:0>(v6475)) & 0x3f))
  t137 = (v6491 ^ v6469)
  t138 = (v6507 ^ v6505)
  t139 = (v6509 * v6505)
  t140 = (v6520 >> 0x3c)
  t141 = (v6529 >> 0x20)
  t142 = (v6531 >> (zext<64>(extract<7:0>(v6522)) & 0x3f))
  t143 = (v6498 * v6456)
  t144 = (v6538 ^ v6516)
  t145 = (v6549 * v6505)
  t146 = (v6574 - v6566)
  t147 = (v6556 ^ v6545)
  t148 = concat(0x0, ((v6616 == 1) ? 0x1 : 0x0))
  t149 = (v6643 ^ v6641)
  t150 = (v6645 * v6641)
  t151 = (v6656 >> 0x3c)
  t152 = (v6665 >> 0x20)
  t153 = (v6667 >> (zext<64>(extract<7:0>(v6658)) & 0x3f))
  t154 = (v6674 ^ v6652)
  t155 = (v6698 * v6641)
  t156 = (v6705 ^ v6545)
  t157 = concat(0x0, ((v6724 == 1) ? 0x1 : 0x0))
  t158 = (v6734 ^ v6732)
  t159 = (v6736 * v6732)
  t160 = (v6747 >> 0x3c)
  t161 = (v6756 >> 0x20)
  t162 = (v6758 >> (zext<64>(extract<7:0>(v6749)) & 0x3f))
  t163 = (v6765 ^ v6743)
  t164 = (v6772 * v6732)
  t165 = (v6779 ^ v6545)
  t166 = concat(0xa8ce35b68892a2, ((v6798 == 1) ? 0x1 : 0x0))
  t167 = (v6458 ^ v6806)
  t168 = (v6808 * v6806)
  t169 = (v6819 >> 0x3c)
  t170 = (v6828 >> 0x20)
  t171 = (v6830 >> (zext<64>(extract<7:0>(v6821)) & 0x3f))
  t172 = (v6837 ^ v6815)
  t173 = (v6844 * v6806)
  t174 = (v6851 ^ v6545)
  t175 = (v6862 - v6014)
  t176 = (v6896 + v6888)
  t177 = (v6566 + v3021)
  t178 = concat(0x0, (((v6724 == 1) ? 0x1 : 0x0) & ((v6616 == 1) ? 0x1 : 0x0)))
  t179 = concat(0x0, ((((v6724 == 1) ? 0x1 : 0x0) & ((v6616 == 1) ? 0x1 : 0x0)) & ((v6798 == 1) ? 0x1 : 0x0)))
  t180 = zext<?>(v6937)
  t181 = (v6981 - v6983)
  t182 = (v7005 - v6997)
  t183 = (v7021 - v6997)
  t184 = (v7077 - v7079)
  t185 = (0x4973b + (v7111 + v6964))
  t186 = concat(extract<63:8>(v7069), 0x1)
  t187 = (v7166 - v7168)
  t188 = (v7252 + v7079)
  t189 = (v7311 - v7313)
  t190 = (v7343 + v7313)
  t191 = concat(0xfe945989728f5, ((v6798 == 1) ? 0x1 : 0x0))
  t192 = concat(0xfe945989728f5, (((v6798 == 1) ? 0x1 : 0x0) & ((v6616 == 1) ? 0x1 : 0x0)))
  t193 = concat(0xfe945989728f5, ((((v6798 == 1) ? 0x1 : 0x0) & ((v6616 == 1) ? 0x1 : 0x0)) & ((v6724 == 1) ? 0x1 : 0x0)))
  t194 = zext<?>(v7485)
  t195 = (v7548 - v7313)
  t196 = (v7558 + v7313)
  t197 = (v7583 - v7581)
  t198 = (v7593 + v7585)
  t199 = (v7617 - v7609)
  t200 = (v6855 - v7609)
  t201 = (v7649 + v7641)
  t202 = (v7609 + v3021)
  t203 = (v7675 + v7667)
  t204 = (v7710 * v7712)
  t205 = (v7718 + v7714)
  t206 = (v7740 + v7732)
  t207 = (v7712 * v7754)
  t208 = (v7754 + v7760)
  t209 = (v7788 + v7780)
  t210 = (v7802 + v7810)
  t211 = (v7756 + v3088)
  t212 = (v7872 + v7864)
  t213 = (v7874 + v7113)
  t214 = extract<63:56>(v2048)
  t215 = extract<55:48>(v2048)
  t216 = extract<47:40>(v2048)
  t217 = extract<39:32>(v2048)
  t218 = extract<31:24>(v2048)
  t219 = extract<23:16>(v2048)
  t220 = extract<15:8>(v2048)
  t221 = extract<63:56>(v2050)
  t222 = extract<55:48>(v2050)
  t223 = extract<47:40>(v2050)
  t224 = extract<39:32>(v2050)
  t225 = extract<31:24>(v2050)
  t226 = extract<23:16>(v2050)
  t227 = extract<15:8>(v2050)
  t228 = extract<63:56>(v2054)
  t229 = extract<55:48>(v2054)
  t230 = extract<47:40>(v2054)
  t231 = extract<39:32>(v2054)
  t232 = extract<31:24>(v2054)
  t233 = extract<23:16>(v2054)
  t234 = extract<15:8>(v2054)
  t235 = extract<63:56>(v2058)
  t236 = extract<55:48>(v2058)
  t237 = extract<47:40>(v2058)
  t238 = extract<39:32>(v2058)
  t239 = extract<31:24>(v2058)
  t240 = extract<23:16>(v2058)
  t241 = extract<15:8>(v2058)
  t242 = extract<63:56>(v2056)
  t243 = extract<55:48>(v2056)
  t244 = extract<47:40>(v2056)
  t245 = extract<39:32>(v2056)
  t246 = extract<31:24>(v2056)
  t247 = extract<23:16>(v2056)
  t248 = extract<15:8>(v2056)
  t249 = extract<63:56>(v2051)
  t250 = extract<55:48>(v2051)
  t251 = extract<47:40>(v2051)
  t252 = extract<39:32>(v2051)
  t253 = extract<31:24>(v2051)
  t254 = extract<23:16>(v2051)
  t255 = extract<15:8>(v2051)
  t256 = extract<63:56>(v2053)
  t257 = extract<55:48>(v2053)
  t258 = extract<47:40>(v2053)
  t259 = extract<39:32>(v2053)
  t260 = extract<31:24>(v2053)
  t261 = extract<23:16>(v2053)
  t262 = extract<15:8>(v2053)
  t263 = extract<63:56>(v2055)
  t264 = extract<55:48>(v2055)
  t265 = extract<47:40>(v2055)
  t266 = extract<39:32>(v2055)
  t267 = extract<31:24>(v2055)
  t268 = extract<23:16>(v2055)
  t269 = extract<15:8>(v2055)
  t270 = extract<63:56>(v2057)
  t271 = extract<55:48>(v2057)
  t272 = extract<47:40>(v2057)
  t273 = extract<39:32>(v2057)
  t274 = extract<31:24>(v2057)
  t275 = extract<23:16>(v2057)
  t276 = extract<15:8>(v2057)
  t277 = extract<63:56>(v2403)
  t278 = extract<55:48>(v2403)
  t279 = extract<47:40>(v2403)
  t280 = extract<39:32>(v2403)
  t281 = extract<31:24>(v2403)
  t282 = extract<23:16>(v2403)
  t283 = extract<15:8>(v2403)
  t284 = extract<63:56>(v2059)
  t285 = extract<55:48>(v2059)
  t286 = extract<47:40>(v2059)
  t287 = extract<39:32>(v2059)
  t288 = extract<31:24>(v2059)
  t289 = extract<23:16>(v2059)
  t290 = extract<15:8>(v2059)
  t291 = extract<63:56>(v2049)
  t292 = extract<55:48>(v2049)
  t293 = extract<47:40>(v2049)
  t294 = extract<39:32>(v2049)
  t295 = extract<31:24>(v2049)
  t296 = extract<23:16>(v2049)
  t297 = extract<15:8>(v2049)
  t298 = extract<63:56>(v3000)
  t299 = extract<55:48>(v3000)
  t300 = extract<47:40>(v3000)
  t301 = extract<39:32>(v3000)
  t302 = extract<31:24>(v3000)
  t303 = extract<23:16>(v3000)
  t304 = extract<15:8>(v3000)
  t305 = extract<63:56>(v3034)
  t306 = extract<55:48>(v3034)
  t307 = extract<47:40>(v3034)
  t308 = extract<39:32>(v3034)
  t309 = extract<31:24>(v3034)
  t310 = extract<23:16>(v3034)
  t311 = extract<15:8>(v3034)
  t312 = extract<63:56>(v3049)
  t313 = extract<55:48>(v3049)
  t314 = extract<47:40>(v3049)
  t315 = extract<39:32>(v3049)
  t316 = extract<31:24>(v3049)
  t317 = extract<23:16>(v3049)
  t318 = extract<15:8>(v3049)
  t319 = extract<63:56>(v3062)
  t320 = extract<55:48>(v3062)
  t321 = extract<47:40>(v3062)
  t322 = extract<39:32>(v3062)
  t323 = extract<31:24>(v3062)
  t324 = extract<23:16>(v3062)
  t325 = extract<15:8>(v3062)
  t326 = extract<63:56>(v3114)
  t327 = extract<55:48>(v3114)
  t328 = extract<47:40>(v3114)
  t329 = extract<39:32>(v3114)
  t330 = extract<31:24>(v3114)
  t331 = extract<23:16>(v3114)
  t332 = extract<15:8>(v3114)
  t333 = extract<63:56>(v3127)
  t334 = extract<55:48>(v3127)
  t335 = extract<47:40>(v3127)
  t336 = extract<39:32>(v3127)
  t337 = extract<31:24>(v3127)
  t338 = extract<23:16>(v3127)
  t339 = extract<15:8>(v3127)
  t340 = extract<63:56>(v3140)
  t341 = extract<55:48>(v3140)
  t342 = extract<47:40>(v3140)
  t343 = extract<39:32>(v3140)
  t344 = extract<31:24>(v3140)
  t345 = extract<23:16>(v3140)
  t346 = extract<15:8>(v3140)
  t347 = extract<63:56>(v3179)
  t348 = extract<55:48>(v3179)
  t349 = extract<47:40>(v3179)
  t350 = extract<39:32>(v3179)
  t351 = extract<31:24>(v3179)
  t352 = extract<23:16>(v3179)
  t353 = extract<15:8>(v3179)
  t354 = extract<63:56>(v3008)
  t355 = extract<55:48>(v3008)
  t356 = extract<47:40>(v3008)
  t357 = extract<39:32>(v3008)
  t358 = extract<31:24>(v3008)
  t359 = extract<23:16>(v3008)
  t360 = extract<15:8>(v3008)
  t361 = extract<63:56>(v3256)
  t362 = extract<55:48>(v3256)
  t363 = extract<47:40>(v3256)
  t364 = extract<39:32>(v3256)
  t365 = extract<31:24>(v3256)
  t366 = extract<23:16>(v3256)
  t367 = extract<15:8>(v3256)
  t368 = extract<63:56>(v2838)
  t369 = extract<55:48>(v2838)
  t370 = extract<47:40>(v2838)
  t371 = extract<39:32>(v2838)
  t372 = extract<31:24>(v2838)
  t373 = extract<23:16>(v2838)
  t374 = extract<15:8>(v2838)
  t375 = extract<15:0>(v3008)
  t376 = zext<?>(v3339)
  t377 = extract<63:56>(v3402)
  t378 = extract<55:48>(v3402)
  t379 = extract<47:40>(v3402)
  t380 = extract<39:32>(v3402)
  t381 = extract<31:24>(v3401)
  t382 = extract<23:16>(v3401)
  t383 = extract<63:56>(v3047)
  t384 = extract<55:48>(v3047)
  t385 = extract<47:40>(v3047)
  t386 = extract<39:32>(v3047)
  t387 = extract<31:24>(v3047)
  t388 = extract<23:16>(v3047)
  t389 = extract<15:8>(v3047)
  t390 = extract<63:56>(v3674)
  t391 = extract<55:48>(v3674)
  t392 = extract<47:40>(v3674)
  t393 = extract<39:32>(v3674)
  t394 = extract<31:24>(v3674)
  t395 = extract<23:16>(v3674)
  t396 = extract<15:8>(v3674)
  t397 = extract<63:56>(v5352)
  t398 = extract<55:48>(v5352)
  t399 = extract<47:40>(v5352)
  t400 = extract<39:32>(v5352)
  t401 = extract<31:24>(v5352)
  t402 = extract<23:16>(v5352)
  t403 = extract<15:8>(v5352)
  t404 = (v5447 - v5454)
  t405 = (extract<31:0>(v5479) & extract<31:0>(v5394))
  t406 = extract<63:56>(v5524)
  t407 = extract<55:48>(v5524)
  t408 = extract<47:40>(v5524)
  t409 = extract<39:32>(v5524)
  t410 = extract<31:24>(v5523)
  t411 = extract<23:16>(v5523)
  t412 = extract<15:8>(v5523)
  t413 = (v6285 - v6292)
  t414 = extract<63:56>(v6386)
  t415 = extract<55:48>(v6386)
  t416 = extract<47:40>(v6386)
  t417 = extract<39:32>(v6386)
  t418 = extract<31:24>(v6386)
  t419 = extract<23:16>(v6386)
  t420 = extract<15:8>(v6386)
  t421 = (v6601 - v6608)
  t422 = ((v6616 == 1) ? 0x1 : 0x0)
  t423 = (v6709 - v6716)
  t424 = (v6783 - v6790)
  t425 = ((((v6724 == 1) ? 0x1 : 0x0) & ((v6616 == 1) ? 0x1 : 0x0)) & ((v6798 == 1) ? 0x1 : 0x0))
  t426 = zext<?>(v6936)
  t427 = extract<63:56>(v7113)
  t428 = extract<55:48>(v7113)
  t429 = extract<47:40>(v7113)
  t430 = extract<39:32>(v7113)
  t431 = extract<31:24>(v7113)
  t432 = extract<23:16>(v7113)
  t433 = extract<15:8>(v7113)
  t434 = extract<63:56>(v7069)
  t435 = extract<55:48>(v7069)
  t436 = extract<47:40>(v7069)
  t437 = extract<39:32>(v7069)
  t438 = extract<31:24>(v7069)
  t439 = extract<23:16>(v7069)
  t440 = extract<15:8>(v7069)
  t441 = extract<63:56>(v7256)
  t442 = extract<55:48>(v7256)
  t443 = extract<47:40>(v7256)
  t444 = extract<39:32>(v7256)
  t445 = extract<31:24>(v7256)
  t446 = extract<23:16>(v7256)
  t447 = extract<15:8>(v7256)
  t448 = extract<63:56>(v7347)
  t449 = extract<55:48>(v7347)
  t450 = extract<47:40>(v7347)
  t451 = extract<39:32>(v7347)
  t452 = extract<31:24>(v7347)
  t453 = extract<23:16>(v7347)
  t454 = extract<15:8>(v7347)
  t455 = extract<63:56>(v7382)
  t456 = extract<55:48>(v7382)
  t457 = extract<47:40>(v7382)
  t458 = extract<39:32>(v7382)
  t459 = extract<31:24>(v7382)
  t460 = extract<23:16>(v7382)
  t461 = extract<15:8>(v7382)
  t462 = extract<63:56>(v7413)
  t463 = extract<55:48>(v7413)
  t464 = extract<47:40>(v7413)
  t465 = extract<39:32>(v7413)
  t466 = extract<31:24>(v7413)
  t467 = extract<23:16>(v7413)
  t468 = extract<15:8>(v7413)
  t469 = ((((v6798 == 1) ? 0x1 : 0x0) & ((v6616 == 1) ? 0x1 : 0x0)) & ((v6724 == 1) ? 0x1 : 0x0))
  t470 = zext<?>(v7484)
  t471 = extract<63:56>(v7562)
  t472 = extract<55:48>(v7562)
  t473 = extract<47:40>(v7562)
  t474 = extract<39:32>(v7562)
  t475 = extract<31:24>(v7562)
  t476 = extract<23:16>(v7562)
  t477 = extract<15:8>(v7562)
  t478 = extract<63:56>(v7691)
  t479 = extract<55:48>(v7691)
  t480 = extract<47:40>(v7691)
  t481 = extract<39:32>(v7691)
  t482 = extract<31:24>(v7691)
  t483 = extract<23:16>(v7691)
  t484 = extract<15:8>(v7691)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14016002c: mov rax, qword ptr [r12]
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

    // 0x140f9798a: add rax, rdx
    rax = v3695;

    // 0x140f979b2: mov rdi, qword ptr [rbp - 0x10]
    rdi = v3075;

    // 0x140f979b6: sub rcx, rsi
    rcx = v3783;

    // 0x140f979cc: add rax, rsi
    rax = v3819;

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

    // 0x140f97cc1: sub rcx, r10
    rcx = v5052;

    // 0x140f97cc4: mov r14, qword ptr [rbp - 0x30]
    r14 = v2894;

    // 0x140f97ccc: add rcx, r10
    rcx = v4490;

    // 0x140f97ccf: add rcx, r13
    rcx = v4448;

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

    // 0x140f97ead: shr r9, cl
    r9 = v5641;

    // 0x140f97ed4: imul rax, r10
    rax = t80;

    // 0x140f97ed8: mov rdi, qword ptr [rbp - 0x18]
    rdi = v2825;

    // 0x140f97ede: mov r11, qword ptr [rbp - 0x38]
    r11 = v2792;

    // 0x140f97eef: sub rsi, rax
    rsi = t81;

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
    rsi = v5691;

    // 0x140f97fa6: sub r9, rsi
    r9 = t82;

    // 0x140f97fb3: add r10, r9
    r10 = t83;

    // 0x140f97fc0: mov r15, qword ptr [rbp - 0x28]
    r15 = v3140;

    // 0x140f97fc4: mov rdi, r15
    rdi = v5970;

    // 0x140f97fc7: xor rdi, rax
    rdi = t84;

    // 0x140f97fca: imul rdi, rax
    rdi = t85;

    // 0x140f97fce: mov rcx, rdi
    rcx = v5981;

    // 0x140f97fd1: shr rcx, 0x3c
    rcx = t86;

    // 0x140f97fd5: mov rdx, rdi
    rdx = v5981;

    // 0x140f97fd8: shr rdx, 0x20
    rdx = t87;

    // 0x140f97fdc: shr rdx, cl
    rdx = t88;

    // 0x140f97fe3: add r10, rsi
    r10 = v5942;

    // 0x140f97fe6: xor rdx, rdi
    rdx = t89;

    // 0x140f97fe9: imul rdx, rax
    rdx = t90;

    // 0x140f97ff7: mov rdi, r15
    rdi = v5970;

    // 0x140f97ffa: xor rdi, rsi
    rdi = t91;

    // 0x140f97ffd: imul rdi, rsi
    rdi = t92;

    // 0x140f98001: mov rcx, rdi
    rcx = v6044;

    // 0x140f98004: shr rcx, 0x3c
    rcx = t93;

    // 0x140f98008: mov rax, rdi
    rax = v6044;

    // 0x140f9800b: shr rax, 0x20
    rax = t94;

    // 0x140f9800f: shr rax, cl
    rax = t95;

    // 0x140f98012: xor rax, rdi
    rax = t96;

    // 0x140f98015: imul rax, rsi
    rax = t97;

    // 0x140f98019: xor rdx, rax
    rdx = t98;

    // 0x140f98026: mov rdi, r15
    rdi = v5970;

    // 0x140f98029: xor rdi, rsi
    rdi = t99;

    // 0x140f9802c: imul rdi, rsi
    rdi = t100;

    // 0x140f98030: mov rcx, rdi
    rcx = v6102;

    // 0x140f98033: shr rcx, 0x3c
    rcx = t101;

    // 0x140f98037: mov r9, rdi
    r9 = v6102;

    // 0x140f9803a: shr r9, 0x20
    r9 = t102;

    // 0x140f9803e: shr r9, cl
    r9 = t103;

    // 0x140f9804b: xor rcx, rdx
    rcx = t104;

    // 0x140f9804e: xor r9, rdi
    r9 = t105;

    // 0x140f98051: imul r9, rsi
    r9 = t106;

    // 0x140f98055: xor r9, rax
    r9 = t107;

    // 0x140f98062: xor rdx, r9
    rdx = t108;

    // 0x140f9807e: sub rdi, r10
    rdi = t109;

    // 0x140f9808c: mov rbx, rdi
    rbx = v6212;

    // 0x140f9808f: or rdx, rcx
    rdx = t110;

    // 0x140f98092: sete dl
    rdx = t111;

    // 0x140f9809f: mov rdi, r15
    rdi = v5970;

    // 0x140f980a2: xor rdi, rsi
    rdi = t112;

    // 0x140f980a5: imul rdi, rsi
    rdi = t113;

    // 0x140f980a9: mov rcx, rdi
    rcx = v6238;

    // 0x140f980ac: shr rcx, 0x3c
    rcx = t114;

    // 0x140f980b0: mov r9, rdi
    r9 = v6238;

    // 0x140f980b3: shr r9, 0x20
    r9 = t115;

    // 0x140f980b7: shr r9, cl
    r9 = t116;

    // 0x140f980ba: and dl, r14b
    rdx = t117;

    // 0x140f980bd: xor r9, rdi
    r9 = t118;

    // 0x140f980c0: imul r9, rsi
    r9 = t119;

    // 0x140f980c4: xor r9, rax
    r9 = t120;

    // 0x140f980d6: sete sil
    rsi = t121;

    // 0x140f980da: mov r8, rsi
    r8 = v6309;

    // 0x140f980e7: mov rdi, r15
    rdi = v5970;

    // 0x140f980ea: xor rdi, rsi
    rdi = t122;

    // 0x140f980ed: imul rdi, rsi
    rdi = t123;

    // 0x140f980f1: mov rcx, rdi
    rcx = v6324;

    // 0x140f980f4: shr rcx, 0x3c
    rcx = t124;

    // 0x140f980f8: mov r9, rdi
    r9 = v6324;

    // 0x140f980fb: shr r9, 0x20
    r9 = t125;

    // 0x140f980ff: shr r9, cl
    r9 = t126;

    // 0x140f98108: mov r14, r8
    r14 = v6355;

    // 0x140f9810f: xor r9, rdi
    r9 = t127;

    // 0x140f98112: imul r9, rsi
    r9 = t128;

    // 0x140f98116: xor r9, rax
    r9 = t129;

    // 0x140f9811d: mov rax, r9
    rax = v6386;

    // 0x140f98120: sub rax, r10
    rax = t130;

    // 0x140f98123: mov r15, rbx
    r15 = v6216;

    // 0x140f9812d: sub rax, rbx
    rax = v6406;

    // 0x140f9813a: add rdi, rax
    rdi = t131;

    // 0x140f9813d: mov rax, qword ptr [rbp - 0x78]
    rax = v2859;

    // 0x140f98150: mov r8, r13
    r8 = v5114;

    // 0x140f98153: mov rsi, r13
    rsi = v5114;

    // 0x140f98156: xor rsi, rdx
    rsi = t132;

    // 0x140f98159: imul rsi, rdx
    rsi = t133;

    // 0x140f9815d: mov rcx, rsi
    rcx = v6469;

    // 0x140f98160: shr rcx, 0x3c
    rcx = t134;

    // 0x140f98164: mov rax, rsi
    rax = v6469;

    // 0x140f98167: shr rax, 0x20
    rax = t135;

    // 0x140f9816b: shr rax, cl
    rax = t136;

    // 0x140f9816e: xor rax, rsi
    rax = t137;

    // 0x140f9817b: mov r9, r13
    r9 = v5114;

    // 0x140f9817e: xor r9, rsi
    r9 = t138;

    // 0x140f98181: imul r9, rsi
    r9 = t139;

    // 0x140f98185: mov rcx, r9
    rcx = v6516;

    // 0x140f98188: shr rcx, 0x3c
    rcx = t140;

    // 0x140f9818c: mov r12, r9
    r12 = v6516;

    // 0x140f9818f: shr r12, 0x20
    r12 = t141;

    // 0x140f98193: shr r12, cl
    r12 = t142;

    // 0x140f98196: imul rax, rdx
    rax = t143;

    // 0x140f9819a: xor r12, r9
    r12 = t144;

    // 0x140f9819d: imul r12, rsi
    r12 = t145;

    // 0x140f981a9: add rdx, r10
    rdx = v6014;

    // 0x140f981b6: sub rsi, rdx
    rsi = t146;

    // 0x140f981c4: xor r12, rax
    r12 = t147;

    // 0x140f981de: mov r9, qword ptr [rbp - 0x70]
    r9 = v3256;

    // 0x140f981ee: sete r15b
    r15 = t148;

    // 0x140f98200: mov rbx, r13
    rbx = v5114;

    // 0x140f98203: xor rbx, r9
    rbx = t149;

    // 0x140f98206: imul rbx, r9
    rbx = t150;

    // 0x140f9820a: mov rcx, rbx
    rcx = v6652;

    // 0x140f9820d: shr rcx, 0x3c
    rcx = t151;

    // 0x140f98211: mov r12, rbx
    r12 = v6652;

    // 0x140f98214: shr r12, 0x20
    r12 = t152;

    // 0x140f98218: shr r12, cl
    r12 = t153;

    // 0x140f98225: mov r11, qword ptr [rbp - 0x68]
    r11 = v3839;

    // 0x140f98229: mov r13, qword ptr [rbp - 0x40]
    r13 = v5093;

    // 0x140f98231: xor r12, rbx
    r12 = t154;

    // 0x140f98234: imul r12, r9
    r12 = t155;

    // 0x140f98238: xor r12, rax
    r12 = t156;

    // 0x140f98248: sete r14b
    r14 = t157;

    // 0x140f9825a: mov rbx, r8
    rbx = v6458;

    // 0x140f9825d: xor rbx, r9
    rbx = t158;

    // 0x140f98260: imul rbx, r9
    rbx = t159;

    // 0x140f98264: mov rcx, rbx
    rcx = v6743;

    // 0x140f98267: shr rcx, 0x3c
    rcx = t160;

    // 0x140f9826b: mov r12, rbx
    r12 = v6743;

    // 0x140f9826e: shr r12, 0x20
    r12 = t161;

    // 0x140f98272: shr r12, cl
    r12 = t162;

    // 0x140f98275: xor r12, rbx
    r12 = t163;

    // 0x140f98278: imul r12, r9
    r12 = t164;

    // 0x140f9827c: xor r12, rax
    r12 = t165;

    // 0x140f9828c: sete r9b
    r9 = t166;

    // 0x140f9829e: xor r8, r12
    r8 = t167;

    // 0x140f982a1: imul r8, r12
    r8 = t168;

    // 0x140f982a5: mov rcx, r8
    rcx = v6815;

    // 0x140f982a8: shr rcx, 0x3c
    rcx = t169;

    // 0x140f982ac: mov r11, r8
    r11 = v6815;

    // 0x140f982af: shr r11, 0x20
    r11 = t170;

    // 0x140f982b3: shr r11, cl
    r11 = t171;

    // 0x140f982b6: xor r11, r8
    r11 = t172;

    // 0x140f982b9: imul r11, r12
    r11 = t173;

    // 0x140f982bd: xor r11, rax
    r11 = t174;

    // 0x140f982c0: mov rax, r11
    rax = v6855;

    // 0x140f982c3: sub rax, r10
    rax = t175;

    // 0x140f982c6: sub rax, qword ptr [rbp - 0xa0]
    rax = v6864;

    // 0x140f982cd: sub rax, rdi
    rax = v6872;

    // 0x140f982d0: sub rax, rsi
    rax = v6880;

    // 0x140f982dd: add rcx, rax
    rcx = t176;

    // 0x140f982e0: add rdx, qword ptr [rbp - 0x88]
    rdx = t177;

    // 0x140f982e7: add rdx, rsi
    rdx = v6906;

    // 0x140f982ea: and r14b, r15b
    r14 = t178;

    // 0x140f982ed: and r14b, r9b
    r14 = t179;

    // 0x140f982f0: movzx eax, r14b
    rax = t180;

    // 0x140f982fb: mov r10, rax
    r10 = v6940;

    // 0x140f98302: add rdx, rcx
    rdx = v6914;

    // 0x140f98305: mov r12, qword ptr [rbp - 0xb0]
    r12 = v5904;

    // 0x140f9830c: or r12, qword ptr [rbp - 0xb8]
    r12 = v5718;

    // 0x140f98313: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v3000;

    // 0x140f9831a: mov rax, qword ptr [rbp - 0xf8]
    rax = v3062;

    // 0x140f98321: sub rcx, rax
    rcx = t181;

    // 0x140f98328: add rcx, rax
    rcx = v6983;

    // 0x140f9832b: mov rdi, qword ptr [rbp - 0x90]
    rdi = v3127;

    // 0x140f98332: sub rdi, rcx
    rdi = t182;

    // 0x140f98335: mov r9, qword ptr [rbp - 0x10]
    r9 = v6199;

    // 0x140f9833d: mov rsi, qword ptr [rbp - 0x108]
    rsi = v3034;

    // 0x140f98344: sub rsi, rcx
    rsi = t183;

    // 0x140f98347: sub rsi, rdi
    rsi = v7023;

    // 0x140f9834a: mov r8, rsi
    r8 = v7031;

    // 0x140f9834d: add rdi, rcx
    rdi = v6997;

    // 0x140f98350: mov rsi, r10
    rsi = v6951;

    // 0x140f98353: or rsi, qword ptr [rbp - 0x28]
    rsi = v6584;

    // 0x140f98357: or rsi, qword ptr [rbp - 0x18]
    rsi = v6355;

    // 0x140f9835f: add rdi, r8
    rdi = v7041;

    // 0x140f98362: mov r14, qword ptr [rbp - 0xe0]
    r14 = v3047;

    // 0x140f98369: mov r15, qword ptr [rbp - 0xa8]
    r15 = v6622;

    // 0x140f98370: sub r14, r15
    r14 = t184;

    // 0x140f98381: mov rax, qword ptr [rbp - 0xc0]
    rax = v5840;

    // 0x140f98399: lea rax, [rax + rdx + 0x4973b]
    rax = t185;

    // 0x140f983a5: mov rbx, qword ptr [rbp - 0xd8]
    rbx = v2673;

    // 0x140f983b3: setne dil
    rdi = t186;

    // 0x140f983b7: or dil, r10b
    rdi = t186;

    // 0x140f983ba: and dil, r8b
    rdi = t186;

    // 0x140f983bd: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v3402;

    // 0x140f983c4: mov rax, qword ptr [rbp - 0x58]
    rax = v4448;

    // 0x140f983c8: sub rdx, rax
    rdx = t187;

    // 0x140f983cf: mov r8, qword ptr [rbp - 0x20]
    r8 = v5052;

    // 0x140f983d3: sub r8, rdx
    r8 = v7182;

    // 0x140f983d6: mov r10, rdx
    r10 = v7178;

    // 0x140f983d9: mov rcx, r9
    rcx = v7015;

    // 0x140f983e0: mov r9, r8
    r9 = v7196;

    // 0x140f983e3: mov rdx, qword ptr [rbp - 0x80]
    rdx = v3101;

    // 0x140f983ea: sub rdx, r10
    rdx = v7204;

    // 0x140f983ed: sub rdx, r8
    rdx = v7212;

    // 0x140f983f4: mov r8, rdx
    r8 = v7228;

    // 0x140f983f7: mov rdx, rsi
    rdx = v7058;

    // 0x140f983fa: or rdx, rcx
    rdx = v7194;

    // 0x140f98401: or rdx, rsi
    rdx = v7243;

    // 0x140f98404: imul r14, rdx
    r14 = v7081;

    // 0x140f98408: add r14, r15
    r14 = t188;

    // 0x140f9840f: lea rsi, [r10 + rax]
    rsi = v7168;

    // 0x140f98413: add rsi, r9
    rsi = v7275;

    // 0x140f98416: add r8, rsi
    r8 = v7277;

    // 0x140f98424: mov r8, qword ptr [rbp - 0x100]
    r8 = v3114;

    // 0x140f9842b: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v5617;

    // 0x140f98432: sub r8, rcx
    r8 = t189;

    // 0x140f9843c: mov rdi, rsi
    rdi = v7325;

    // 0x140f9843f: mov r9, qword ptr [rbp - 0x48]
    r9 = v6940;

    // 0x140f98443: or rdi, r9
    rdi = v7332;

    // 0x140f98446: imul r8, rdi
    r8 = v7315;

    // 0x140f9844a: add r8, rcx
    r8 = t190;

    // 0x140f9845e: imul r8, rdx
    r8 = v7366;

    // 0x140f9846f: imul r10, qword ptr [rbp - 0x90]
    r10 = v3127;

    // 0x140f98488: imul r8, rdi
    r8 = v7397;

    // 0x140f98499: imul rdi, qword ptr [rbp - 0x118]
    rdi = v2838;

    // 0x140f984a1: mov rax, qword ptr [rbp - 0x130]
    rax = v3166;

    // 0x140f984b9: mov r15, qword ptr [rbp - 0x138]
    r15 = v3153;

    // 0x140f984da: mov al, byte ptr [rbp - 0x68]
    rax = t191;

    // 0x140f984dd: and al, byte ptr [rbp - 1]
    rax = t192;

    // 0x140f984e0: and al, byte ptr [rbp - 0x70]
    rax = t193;

    // 0x140f984e3: movzx edi, al
    rdi = t194;

    // 0x140f984e9: or rdi, rsi
    rdi = v7325;

    // 0x140f984ec: imul r15, rdi
    r15 = v7449;

    // 0x140f984f0: imul rdi, r10
    rdi = v7441;

    // 0x140f98510: mov rsi, qword ptr [rbp - 0x140]
    rsi = v3179;

    // 0x140f98517: sub rsi, rcx
    rsi = t195;

    // 0x140f9851a: imul rsi, rdx
    rsi = v7550;

    // 0x140f9851e: add rsi, rcx
    rsi = t196;

    // 0x140f98528: mov rax, qword ptr [rbp - 0x60]
    rax = v5352;

    // 0x140f9852c: mov rcx, qword ptr [rbp - 0x30]
    rcx = v6386;

    // 0x140f98530: sub rcx, rax
    rcx = t197;

    // 0x140f9853d: add rdx, rcx
    rdx = t198;

    // 0x140f98540: mov rcx, qword ptr [rbp - 0x18]
    rcx = v6355;

    // 0x140f98548: add rdx, rax
    rdx = v7581;

    // 0x140f98555: sub rsi, rdx
    rsi = t199;

    // 0x140f98558: mov rax, qword ptr [rbp - 0x28]
    rax = v6584;

    // 0x140f98560: sub r11, rdx
    r11 = t200;

    // 0x140f98563: sub r11, rsi
    r11 = v7633;

    // 0x140f98570: add rdi, r11
    rdi = t201;

    // 0x140f98573: add rdx, qword ptr [rbp - 0x88]
    rdx = t202;

    // 0x140f9857a: add rdx, rsi
    rdx = v7659;

    // 0x140f98587: add rsi, rdx
    rsi = t203;

    // 0x140f9858a: mov r11, r9
    r11 = v7334;

    // 0x140f98591: add rsi, rdi
    rsi = v7677;

    // 0x140f985a5: mov rdi, qword ptr [rbp - 0x50]
    rdi = v5524;

    // 0x140f985a9: imul rdx, rdi
    rdx = t204;

    // 0x140f985b7: add rsi, rdx
    rsi = t205;

    // 0x140f985be: sub rdx, rsi
    rdx = v7714;

    // 0x140f985cb: add r8, rdx
    r8 = t206;

    // 0x140f985dd: imul rdi, r9
    rdi = t207;

    // 0x140f985e1: sub rdx, r8
    rdx = v7732;

    // 0x140f985e4: add r9, rdx
    r9 = t208;

    // 0x140f985eb: sub rdx, r9
    rdx = v7760;

    // 0x140f985f8: add r10, rdx
    r10 = t209;

    // 0x140f985ff: sub rdx, r10
    rdx = v7780;

    // 0x140f9860c: add rdx, rax
    rdx = t210;

    // 0x140f98613: add rdi, qword ptr [rbp - 0x98]
    rdi = t211;

    // 0x140f9861a: add rdi, rsi
    rdi = v7824;

    // 0x140f9861d: add rdi, r8
    rdi = v7832;

    // 0x140f98620: add rdi, r9
    rdi = v7840;

    // 0x140f98623: add rdi, r10
    rdi = v7848;

    // 0x140f98626: add rdi, rdx
    rdi = v7856;

    // 0x140f98633: add rax, rdi
    rax = t212;

    // 0x140f98636: add rax, qword ptr [rbp - 0x38]
    rax = t213;

    // 0x140f9863a: mov r12, rbx
    r12 = v7126;

    // 0x140f98644: pop rbp
    rbp = v2057;

    // 0x140429e5e: mov rsp, r12
    rsp = v7890;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7069;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7256;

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
    rax = v7285;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v7347;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v7382;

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
    rbx = v7413;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7562;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140429e6e: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t214;
    *(uint8_t*)0x7fff001fee4e = t215;
    *(uint8_t*)0x7fff001fee4d = t216;
    *(uint8_t*)0x7fff001fee4c = t217;
    *(uint8_t*)0x7fff001fee4b = t218;
    *(uint8_t*)0x7fff001fee4a = t219;
    *(uint8_t*)0x7fff001fee49 = t220;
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
    *(uint8_t*)0x7fff001fee77 = t221;
    *(uint8_t*)0x7fff001fee76 = t222;
    *(uint8_t*)0x7fff001fee75 = t223;
    *(uint8_t*)0x7fff001fee74 = t224;
    *(uint8_t*)0x7fff001fee73 = t225;
    *(uint8_t*)0x7fff001fee72 = t226;
    *(uint8_t*)0x7fff001fee71 = t227;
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
    *(uint8_t*)0x7fff001fee97 = t228;
    *(uint8_t*)0x7fff001fee96 = t229;
    *(uint8_t*)0x7fff001fee95 = t230;
    *(uint8_t*)0x7fff001fee94 = t231;
    *(uint8_t*)0x7fff001fee93 = t232;
    *(uint8_t*)0x7fff001fee92 = t233;
    *(uint8_t*)0x7fff001fee91 = t234;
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
    *(uint8_t*)0x7fff001feecf = t235;
    *(uint8_t*)0x7fff001feece = t236;
    *(uint8_t*)0x7fff001feecd = t237;
    *(uint8_t*)0x7fff001feecc = t238;
    *(uint8_t*)0x7fff001feecb = t239;
    *(uint8_t*)0x7fff001feeca = t240;
    *(uint8_t*)0x7fff001feec9 = t241;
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
    *(uint8_t*)0x7fff001fee27 = t242;
    *(uint8_t*)0x7fff001fee26 = t243;
    *(uint8_t*)0x7fff001fee25 = t244;
    *(uint8_t*)0x7fff001fee24 = t245;
    *(uint8_t*)0x7fff001fee23 = t246;
    *(uint8_t*)0x7fff001fee22 = t247;
    *(uint8_t*)0x7fff001fee21 = t248;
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
    *(uint8_t*)0x7fff001fef2f = t249;
    *(uint8_t*)0x7fff001fef2e = t250;
    *(uint8_t*)0x7fff001fef2d = t251;
    *(uint8_t*)0x7fff001fef2c = t252;
    *(uint8_t*)0x7fff001fef2b = t253;
    *(uint8_t*)0x7fff001fef2a = t254;
    *(uint8_t*)0x7fff001fef29 = t255;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t256;
    *(uint8_t*)0x7fff001fef3e = t257;
    *(uint8_t*)0x7fff001fef3d = t258;
    *(uint8_t*)0x7fff001fef3c = t259;
    *(uint8_t*)0x7fff001fef3b = t260;
    *(uint8_t*)0x7fff001fef3a = t261;
    *(uint8_t*)0x7fff001fef39 = t262;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t263;
    *(uint8_t*)0x7fff001fef46 = t264;
    *(uint8_t*)0x7fff001fef45 = t265;
    *(uint8_t*)0x7fff001fef44 = t266;
    *(uint8_t*)0x7fff001fef43 = t267;
    *(uint8_t*)0x7fff001fef42 = t268;
    *(uint8_t*)0x7fff001fef41 = t269;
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
    *(uint8_t*)0x7fff001fef67 = t270;
    *(uint8_t*)0x7fff001fef66 = t271;
    *(uint8_t*)0x7fff001fef65 = t272;
    *(uint8_t*)0x7fff001fef64 = t273;
    *(uint8_t*)0x7fff001fef63 = t274;
    *(uint8_t*)0x7fff001fef62 = t275;
    *(uint8_t*)0x7fff001fef61 = t276;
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
    *(uint8_t*)0x7fff001fef97 = t277;
    *(uint8_t*)0x7fff001fef96 = t278;
    *(uint8_t*)0x7fff001fef95 = t279;
    *(uint8_t*)0x7fff001fef94 = t280;
    *(uint8_t*)0x7fff001fef93 = t281;
    *(uint8_t*)0x7fff001fef92 = t282;
    *(uint8_t*)0x7fff001fef91 = t283;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t284;
    *(uint8_t*)0x7fff001fef9e = t285;
    *(uint8_t*)0x7fff001fef9d = t286;
    *(uint8_t*)0x7fff001fef9c = t287;
    *(uint8_t*)0x7fff001fef9b = t288;
    *(uint8_t*)0x7fff001fef9a = t289;
    *(uint8_t*)0x7fff001fef99 = t290;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t291;
    *(uint8_t*)0x7fff001fefb6 = t292;
    *(uint8_t*)0x7fff001fefb5 = t293;
    *(uint8_t*)0x7fff001fefb4 = t294;
    *(uint8_t*)0x7fff001fefb3 = t295;
    *(uint8_t*)0x7fff001fefb2 = t296;
    *(uint8_t*)0x7fff001fefb1 = t297;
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

    // 0x1404038bc: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14016003d: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14016004e: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x140f97610: push rbp
    *(uint8_t*)0x7fff001fee37 = t270;
    *(uint8_t*)0x7fff001fee36 = t271;
    *(uint8_t*)0x7fff001fee35 = t272;
    *(uint8_t*)0x7fff001fee34 = t273;
    *(uint8_t*)0x7fff001fee33 = t274;
    *(uint8_t*)0x7fff001fee32 = t275;
    *(uint8_t*)0x7fff001fee31 = t276;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140f9762d: cmp r15, rax
    *(bytes<0>*)<sym> = 0x68b28b0499d9ebb3;

    // 0x140f97630: setb byte ptr [rbp - 4]
    *(uint8_t*)0x7fff001fee2c = 0x1;

    // 0x140f97640: cmp r15, rax
    *(bytes<0>*)<sym> = 0xde5c6ae26f8d6ed8;

    // 0x140f97646: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v2825;

    // 0x140f9765e: cmp r15, rax
    *(bytes<0>*)<sym> = 0x68b28b0499d9ebb4;

    // 0x140f97671: cmp r15, rax
    *(bytes<0>*)<sym> = 0xde5c6ae26f8d6ed7;

    // 0x140f97677: mov byte ptr [rbp - 3], cl
    *(uint8_t*)0x7fff001fee2d = 0x1;

    // 0x140f97686: cmp r15, rax
    *(bytes<0>*)<sym> = 0x9f95311dda8b87d6;

    // 0x140f9768d: mov qword ptr [rbp - 0x30], rsi
    *(uint64_t*)0x7fff001fee00 = v2894;

    // 0x140f976f3: mov qword ptr [rbp - 0xf0], r8
    *(uint8_t*)0x7fff001fed47 = t298;
    *(uint8_t*)0x7fff001fed46 = t299;
    *(uint8_t*)0x7fff001fed45 = t300;
    *(uint8_t*)0x7fff001fed44 = t301;
    *(uint8_t*)0x7fff001fed43 = t302;
    *(uint8_t*)0x7fff001fed42 = t303;
    *(uint8_t*)0x7fff001fed41 = t304;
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
    *(uint8_t*)0x7fff001fed2f = t305;
    *(uint8_t*)0x7fff001fed2e = t306;
    *(uint8_t*)0x7fff001fed2d = t307;
    *(uint8_t*)0x7fff001fed2c = t308;
    *(uint8_t*)0x7fff001fed2b = t309;
    *(uint8_t*)0x7fff001fed2a = t310;
    *(uint8_t*)0x7fff001fed29 = t311;
    *(uint64_t*)0x7fff001fed28 = v3034;

    // 0x140f9771b: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t312;
    *(uint8_t*)0x7fff001fedee = t313;
    *(uint8_t*)0x7fff001feded = t314;
    *(uint8_t*)0x7fff001fedec = t315;
    *(uint8_t*)0x7fff001fedeb = t316;
    *(uint8_t*)0x7fff001fedea = t317;
    *(uint8_t*)0x7fff001fede9 = t318;
    *(uint64_t*)0x7fff001fede8 = v3049;

    // 0x140f97727: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = t319;
    *(uint8_t*)0x7fff001fed3e = t320;
    *(uint8_t*)0x7fff001fed3d = t321;
    *(uint8_t*)0x7fff001fed3c = t322;
    *(uint8_t*)0x7fff001fed3b = t323;
    *(uint8_t*)0x7fff001fed3a = t324;
    *(uint8_t*)0x7fff001fed39 = t325;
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
    *(uint8_t*)0x7fff001fed37 = t326;
    *(uint8_t*)0x7fff001fed36 = t327;
    *(uint8_t*)0x7fff001fed35 = t328;
    *(uint8_t*)0x7fff001fed34 = t329;
    *(uint8_t*)0x7fff001fed33 = t330;
    *(uint8_t*)0x7fff001fed32 = t331;
    *(uint8_t*)0x7fff001fed31 = t332;
    *(uint64_t*)0x7fff001fed30 = v3114;

    // 0x140f9776c: mov qword ptr [rbp - 0x90], r8
    *(uint8_t*)0x7fff001feda7 = t333;
    *(uint8_t*)0x7fff001feda6 = t334;
    *(uint8_t*)0x7fff001feda5 = t335;
    *(uint8_t*)0x7fff001feda4 = t336;
    *(uint8_t*)0x7fff001feda3 = t337;
    *(uint8_t*)0x7fff001feda2 = t338;
    *(uint8_t*)0x7fff001feda1 = t339;
    *(uint64_t*)0x7fff001feda0 = v3127;

    // 0x140f9777b: mov qword ptr [rbp - 0x28], r8
    *(uint8_t*)0x7fff001fee0f = t340;
    *(uint8_t*)0x7fff001fee0e = t341;
    *(uint8_t*)0x7fff001fee0d = t342;
    *(uint8_t*)0x7fff001fee0c = t343;
    *(uint8_t*)0x7fff001fee0b = t344;
    *(uint8_t*)0x7fff001fee0a = t345;
    *(uint8_t*)0x7fff001fee09 = t346;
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
    *(uint8_t*)0x7fff001fecf7 = t347;
    *(uint8_t*)0x7fff001fecf6 = t348;
    *(uint8_t*)0x7fff001fecf5 = t349;
    *(uint8_t*)0x7fff001fecf4 = t350;
    *(uint8_t*)0x7fff001fecf3 = t351;
    *(uint8_t*)0x7fff001fecf2 = t352;
    *(uint8_t*)0x7fff001fecf1 = t353;
    *(uint64_t*)0x7fff001fecf0 = v3179;

    // 0x140f977b6: mov qword ptr [r8 + rdi], rax
    *(uint8_t*)0x7fff001fece7 = t354;
    *(uint8_t*)0x7fff001fece6 = t355;
    *(uint8_t*)0x7fff001fece5 = t356;
    *(uint8_t*)0x7fff001fece4 = t357;
    *(uint8_t*)0x7fff001fece3 = t358;
    *(uint8_t*)0x7fff001fece2 = t359;
    *(uint8_t*)0x7fff001fece1 = t360;
    *(uint64_t*)0x7fff001fece0 = v3008;

    // 0x140f977ea: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t361;
    *(uint8_t*)0x7fff001fedc6 = t362;
    *(uint8_t*)0x7fff001fedc5 = t363;
    *(uint8_t*)0x7fff001fedc4 = t364;
    *(uint8_t*)0x7fff001fedc3 = t365;
    *(uint8_t*)0x7fff001fedc2 = t366;
    *(uint8_t*)0x7fff001fedc1 = t367;
    *(uint64_t*)0x7fff001fedc0 = v3256;

    // 0x140f97815: mov qword ptr [rbp - 0x118], rbx
    *(uint8_t*)0x7fff001fed1f = t368;
    *(uint8_t*)0x7fff001fed1e = t369;
    *(uint8_t*)0x7fff001fed1d = t370;
    *(uint8_t*)0x7fff001fed1c = t371;
    *(uint8_t*)0x7fff001fed1b = t372;
    *(uint8_t*)0x7fff001fed1a = t373;
    *(uint8_t*)0x7fff001fed19 = t374;
    *(uint64_t*)0x7fff001fed18 = v2838;

    // 0x140f9782c: movzx ebx, word ptr [r9 + rax]
    *(bytes<0>*)<sym> = t375;
    *(bytes<0>*)<sym> = t376;

    // 0x140f9783b: mov word ptr [r9 + r8], bx
    *(uint8_t*)0x7fff001fece1 = t360;
    *(uint16_t*)0x7fff001fece0 = v3339;

    // 0x140f97874: movzx eax, word ptr [r9 + r8]
    *(bytes<0>*)<sym> = t376;

    // 0x140f97879: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = t377;
    *(uint8_t*)0x7fff001fed4e = t378;
    *(uint8_t*)0x7fff001fed4d = t379;
    *(uint8_t*)0x7fff001fed4c = t380;
    *(uint8_t*)0x7fff001fed4b = t381;
    *(uint8_t*)0x7fff001fed4a = t382;
    *(uint8_t*)0x7fff001fed49 = t360;
    *(uint64_t*)0x7fff001fed48 = v3402;

    // 0x140f978c5: mov qword ptr [rbp - 0x110], r9
    *(uint8_t*)0x7fff001fed27 = 0xf0;
    *(uint8_t*)0x7fff001fed26 = 0x16;
    *(uint8_t*)0x7fff001fed25 = 0xba;
    *(uint8_t*)0x7fff001fed24 = 0x67;
    *(uint8_t*)0x7fff001fed23 = 0x68;
    *(uint8_t*)0x7fff001fed22 = 0xd7;
    *(uint8_t*)0x7fff001fed21 = 0xa;
    *(uint64_t*)0x7fff001fed20 = v3480;

    // 0x140f978dc: mov qword ptr [rbp - 0x120], rbx
    *(uint8_t*)0x7fff001fed17 = 0xef;
    *(uint8_t*)0x7fff001fed16 = 0xa9;
    *(uint8_t*)0x7fff001fed15 = 0x4c;
    *(uint8_t*)0x7fff001fed14 = 0xee;
    *(uint8_t*)0x7fff001fed13 = 0x7f;
    *(uint8_t*)0x7fff001fed12 = 0x12;
    *(uint8_t*)0x7fff001fed11 = 0x7;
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
    *(uint8_t*)0x7fff001fece1 = t360;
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
    *(uint8_t*)0x7fff001fece7 = 0xef;
    *(uint8_t*)0x7fff001fece6 = 0xa9;
    *(uint8_t*)0x7fff001fece5 = 0x4c;
    *(uint8_t*)0x7fff001fece4 = 0xee;
    *(uint8_t*)0x7fff001fece3 = 0x7f;
    *(uint8_t*)0x7fff001fece2 = 0x12;
    *(uint8_t*)0x7fff001fece1 = 0x7;
    *(uint128_t*)0x7fff001fece0 = 0xefa94cee7f12070c;

    // 0x140f97931: mov qword ptr [rbp - 0xe0], r13
    *(uint8_t*)0x7fff001fed57 = t383;
    *(uint8_t*)0x7fff001fed56 = t384;
    *(uint8_t*)0x7fff001fed55 = t385;
    *(uint8_t*)0x7fff001fed54 = t386;
    *(uint8_t*)0x7fff001fed53 = t387;
    *(uint8_t*)0x7fff001fed52 = t388;
    *(uint8_t*)0x7fff001fed51 = t389;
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
    *(uint8_t*)0x7fff001fede7 = t390;
    *(uint8_t*)0x7fff001fede6 = t391;
    *(uint8_t*)0x7fff001fede5 = t392;
    *(uint8_t*)0x7fff001fede4 = t393;
    *(uint8_t*)0x7fff001fede3 = t394;
    *(uint8_t*)0x7fff001fede2 = t395;
    *(uint8_t*)0x7fff001fede1 = t396;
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
    *(uint8_t*)0x7fff001fedf7 = 0xb4;
    *(uint8_t*)0x7fff001fedf6 = 0x73;
    *(uint8_t*)0x7fff001fedf5 = 0xee;
    *(uint8_t*)0x7fff001fedf4 = 0x7a;
    *(uint8_t*)0x7fff001fedf3 = 0xc7;
    *(uint8_t*)0x7fff001fedf2 = 0xc8;
    *(uint8_t*)0x7fff001fedf1 = 0xba;
    *(uint64_t*)0x7fff001fedf0 = v5093;

    // 0x140f97db0: mov qword ptr [rbp - 0x60], r9
    *(uint8_t*)0x7fff001fedd7 = t397;
    *(uint8_t*)0x7fff001fedd6 = t398;
    *(uint8_t*)0x7fff001fedd5 = t399;
    *(uint8_t*)0x7fff001fedd4 = t400;
    *(uint8_t*)0x7fff001fedd3 = t401;
    *(uint8_t*)0x7fff001fedd2 = t402;
    *(uint8_t*)0x7fff001fedd1 = t403;
    *(uint64_t*)0x7fff001fedd0 = v5352;

    // 0x140f97e05: cmp r9, rcx
    *(bytes<0>*)<sym> = t404;

    // 0x140f97e48: and r9d, esi
    *(bytes<0>*)<sym> = t405;

    // 0x140f97e4e: mov qword ptr [rbp - 0x50], r9
    *(uint8_t*)0x7fff001fede7 = t406;
    *(uint8_t*)0x7fff001fede6 = t407;
    *(uint8_t*)0x7fff001fede5 = t408;
    *(uint8_t*)0x7fff001fede4 = t409;
    *(uint8_t*)0x7fff001fede3 = t410;
    *(uint8_t*)0x7fff001fede2 = t411;
    *(uint8_t*)0x7fff001fede1 = t412;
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
    *(uint8_t*)0x7fff001fed6f = 0xe9;
    *(uint8_t*)0x7fff001fed6e = 0x75;
    *(uint8_t*)0x7fff001fed6d = 0x1c;
    *(uint8_t*)0x7fff001fed6c = 0x5f;
    *(uint8_t*)0x7fff001fed6b = 0x7d;
    *(uint8_t*)0x7fff001fed6a = 0xf7;
    *(uint8_t*)0x7fff001fed69 = 0xff;
    *(uint64_t*)0x7fff001fed68 = v5735;

    // 0x140f97f1e: mov qword ptr [rbp - 0xd0], r15
    *(uint8_t*)0x7fff001fed67 = 0xef;
    *(uint8_t*)0x7fff001fed66 = 0xa9;
    *(uint8_t*)0x7fff001fed65 = 0x4c;
    *(uint8_t*)0x7fff001fed64 = 0xee;
    *(uint8_t*)0x7fff001fed63 = 0x7f;
    *(uint8_t*)0x7fff001fed62 = 0x12;
    *(uint8_t*)0x7fff001fed61 = 0x7;
    *(uint64_t*)0x7fff001fed60 = v5617;

    // 0x140f97f56: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = 0xc6;
    *(uint8_t*)0x7fff001fed76 = 0xc5;
    *(uint8_t*)0x7fff001fed75 = 0xa9;
    *(uint8_t*)0x7fff001fed74 = 0xb6;
    *(uint8_t*)0x7fff001fed73 = 0xd9;
    *(uint8_t*)0x7fff001fed72 = 0x46;
    *(uint8_t*)0x7fff001fed71 = 0x45;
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
    *(uint8_t*)0x7fff001fee2e = 0x40;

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
    *(bytes<0>*)<sym> = t413;

    // 0x140f9810b: mov qword ptr [rbp - 0x18], r8
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v6355;

    // 0x140f98119: mov qword ptr [rbp - 0x30], r9
    *(uint8_t*)0x7fff001fee07 = t414;
    *(uint8_t*)0x7fff001fee06 = t415;
    *(uint8_t*)0x7fff001fee05 = t416;
    *(uint8_t*)0x7fff001fee04 = t417;
    *(uint8_t*)0x7fff001fee03 = t418;
    *(uint8_t*)0x7fff001fee02 = t419;
    *(uint8_t*)0x7fff001fee01 = t420;
    *(uint64_t*)0x7fff001fee00 = v6386;

    // 0x140f98126: mov qword ptr [rbp - 0xa0], rbx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v6216;

    // 0x140f981bc: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v6584;

    // 0x140f981d1: cmp r12, rcx
    *(bytes<0>*)<sym> = t421;

    // 0x140f981e7: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x7;
    *(uint64_t*)0x7fff001fed88 = v6622;

    // 0x140f981f2: mov byte ptr [rbp - 1], r15b
    *(uint8_t*)0x7fff001fee2f = t422;
    *(uint8_t*)0x7fff001fee2f = t422;

    // 0x140f9822d: mov qword ptr [rcx + r11], r13
    *(uint8_t*)0x7fff001ff00f = 0xb4;
    *(uint8_t*)0x7fff001ff00e = 0x73;
    *(uint8_t*)0x7fff001ff00d = 0xee;
    *(uint8_t*)0x7fff001ff00c = 0x7a;
    *(uint8_t*)0x7fff001ff00b = 0xc7;
    *(uint8_t*)0x7fff001ff00a = 0xc8;
    *(uint8_t*)0x7fff001ff009 = 0xba;
    *(uint64_t*)0x7fff001ff008 = v6685;

    // 0x140f98245: cmp r12, rcx
    *(bytes<0>*)<sym> = t423;

    // 0x140f98289: cmp r12, rcx
    *(bytes<0>*)<sym> = t424;

    // 0x140f982f0: movzx eax, r14b
    *(bytes<0>*)<sym> = t425;
    *(bytes<0>*)<sym> = t426;

    // 0x140f982fe: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v6940;

    // 0x140f983a1: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t427;
    *(uint8_t*)0x7fff001fedfe = t428;
    *(uint8_t*)0x7fff001fedfd = t429;
    *(uint8_t*)0x7fff001fedfc = t430;
    *(uint8_t*)0x7fff001fedfb = t431;
    *(uint8_t*)0x7fff001fedfa = t432;
    *(uint8_t*)0x7fff001fedf9 = t433;
    *(uint64_t*)0x7fff001fedf8 = v7113;

    // 0x140f983ac: mov qword ptr [rbx], rax
    *(uint8_t*)0x7fff001fee47 = t427;
    *(uint8_t*)0x7fff001fee46 = t428;
    *(uint8_t*)0x7fff001fee45 = t429;
    *(uint8_t*)0x7fff001fee44 = t430;
    *(uint8_t*)0x7fff001fee43 = t431;
    *(uint8_t*)0x7fff001fee42 = t432;
    *(uint8_t*)0x7fff001fee41 = t433;
    *(uint64_t*)0x7fff001fee40 = v7113;

    // 0x140f983af: mov qword ptr [rbx + 8], rdi
    *(uint8_t*)0x7fff001fee4f = t434;
    *(uint8_t*)0x7fff001fee4e = t435;
    *(uint8_t*)0x7fff001fee4d = t436;
    *(uint8_t*)0x7fff001fee4c = t437;
    *(uint8_t*)0x7fff001fee4b = t438;
    *(uint8_t*)0x7fff001fee4a = t439;
    *(uint8_t*)0x7fff001fee49 = t440;
    *(uint64_t*)0x7fff001fee48 = v7069;

    // 0x140f9840b: mov qword ptr [rbx + 0x30], r14
    *(uint8_t*)0x7fff001fee77 = t441;
    *(uint8_t*)0x7fff001fee76 = t442;
    *(uint8_t*)0x7fff001fee75 = t443;
    *(uint8_t*)0x7fff001fee74 = t444;
    *(uint8_t*)0x7fff001fee73 = t445;
    *(uint8_t*)0x7fff001fee72 = t446;
    *(uint8_t*)0x7fff001fee71 = t447;
    *(uint64_t*)0x7fff001fee70 = v7256;

    // 0x140f98419: mov qword ptr [rbx + 0xf0], r8
    *(uint8_t*)0x7fff001fef37 = 0xb4;
    *(uint8_t*)0x7fff001fef36 = 0x73;
    *(uint8_t*)0x7fff001fef35 = 0xee;
    *(uint8_t*)0x7fff001fef34 = 0x7a;
    *(uint8_t*)0x7fff001fef33 = 0xc7;
    *(uint8_t*)0x7fff001fef32 = 0xc8;
    *(uint8_t*)0x7fff001fef31 = 0xba;
    *(uint64_t*)0x7fff001fef30 = v7285;

    // 0x140f9844d: mov qword ptr [rbx + 0xf8], r8
    *(uint8_t*)0x7fff001fef3f = t448;
    *(uint8_t*)0x7fff001fef3e = t449;
    *(uint8_t*)0x7fff001fef3d = t450;
    *(uint8_t*)0x7fff001fef3c = t451;
    *(uint8_t*)0x7fff001fef3b = t452;
    *(uint8_t*)0x7fff001fef3a = t453;
    *(uint8_t*)0x7fff001fef39 = t454;
    *(uint64_t*)0x7fff001fef38 = v7347;

    // 0x140f98477: mov qword ptr [rbx + 0x100], r10
    *(uint8_t*)0x7fff001fef47 = t455;
    *(uint8_t*)0x7fff001fef46 = t456;
    *(uint8_t*)0x7fff001fef45 = t457;
    *(uint8_t*)0x7fff001fef44 = t458;
    *(uint8_t*)0x7fff001fef43 = t459;
    *(uint8_t*)0x7fff001fef42 = t460;
    *(uint8_t*)0x7fff001fef41 = t461;
    *(uint64_t*)0x7fff001fef40 = v7382;

    // 0x140f984d3: mov qword ptr [rbx + 0x150], rdi
    *(uint8_t*)0x7fff001fef97 = t462;
    *(uint8_t*)0x7fff001fef96 = t463;
    *(uint8_t*)0x7fff001fef95 = t464;
    *(uint8_t*)0x7fff001fef94 = t465;
    *(uint8_t*)0x7fff001fef93 = t466;
    *(uint8_t*)0x7fff001fef92 = t467;
    *(uint8_t*)0x7fff001fef91 = t468;
    *(uint64_t*)0x7fff001fef90 = v7413;

    // 0x140f984e3: movzx edi, al
    *(bytes<0>*)<sym> = t469;
    *(bytes<0>*)<sym> = t470;

    // 0x140f98502: mov qword ptr [rbx + 0x168], r15
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = v7518;

    // 0x140f98509: mov qword ptr [rbx + 0x160], rdi
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint64_t*)0x7fff001fefa0 = v7510;

    // 0x140f98521: mov qword ptr [rbx + 0x170], rsi
    *(uint8_t*)0x7fff001fefb7 = t471;
    *(uint8_t*)0x7fff001fefb6 = t472;
    *(uint8_t*)0x7fff001fefb5 = t473;
    *(uint8_t*)0x7fff001fefb4 = t474;
    *(uint8_t*)0x7fff001fefb3 = t475;
    *(uint8_t*)0x7fff001fefb2 = t476;
    *(uint8_t*)0x7fff001fefb1 = t477;
    *(uint64_t*)0x7fff001fefb0 = v7562;

    // 0x140f98594: mov qword ptr [rbx + 0x198], rsi
    *(uint8_t*)0x7fff001fefdf = t478;
    *(uint8_t*)0x7fff001fefde = t479;
    *(uint8_t*)0x7fff001fefdd = t480;
    *(uint8_t*)0x7fff001fefdc = t481;
    *(uint8_t*)0x7fff001fefdb = t482;
    *(uint8_t*)0x7fff001fefda = t483;
    *(uint8_t*)0x7fff001fefd9 = t484;
    *(uint64_t*)0x7fff001fefd8 = v7691;

    // 0x140429e61: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x42;
    *(uint8_t*)0x7fff001fee39 = 0x9e;
    *(uint64_t*)0x7fff001fee38 = 0x140429e66;

    // 0x140429e6e: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x42;
    *(uint8_t*)0x7fff001feff9 = 0x9e;
    *(uint64_t*)0x7fff001feff8 = 0x140429e72;

    // 0xb473ee7ac7c8d18f: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = 0xed;
```
