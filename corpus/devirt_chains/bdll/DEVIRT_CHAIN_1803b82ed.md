# Devirtualized pseudocode — chain bdll_1803b82ed

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803b82ed` |
| seed | `0x11a12bfb7ab3350a` |
| insns_emulated | `3428` |
| expected_insns | `874` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x8d8b6a478eac1cf` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 878 |
| raw mem_writes | 6045 |
| stmts after lifting | 2111 |
| constant-only writes before fold | 1103 |
| constant-only writes after fold  | 1103 |
| byte-stores coalesced | 113 |
| stmts killed by DCE | 561 |
| CSE duplicate RHS avoided | 52 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.17 |

## Final register state (meta.final_regs)

```
   rax = 0x79ba038563653068
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x8d8b6a478eac1d1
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
   t17 = (v3082 ^ v3069)
   t18 = (v3084 * v3069)
   t19 = (v3095 >> 0x3c)
   t20 = (v3104 >> 0x20)
   t21 = (v3106 >> (zext<64>(extract<7:0>(v3097)) & 0x3f))
   t22 = (v3113 ^ v3091)
   t23 = (v3120 * v3069)
   t24 = (v3127 ^ v3038)
   t25 = (v3149 ^ v3131)
   t26 = (v3160 ^ v3158)
   t27 = (v3162 * v3158)
   t28 = (v3173 >> 0x3c)
   t29 = (v3182 >> 0x20)
   t30 = (v3184 >> (zext<64>(extract<7:0>(v3175)) & 0x3f))
   t31 = (v3151 | v3062)
   t32 = (v3191 ^ v3169)
   t33 = (v3205 * v3158)
   t34 = (v3212 ^ v3038)
   t35 = (v3223 ^ v3216)
   t36 = (v3225 | v3198)
   t37 = concat(0x0, ((v3277 == 1) ? 0x1 : 0x0))
   t38 = zext<?>(v3505)
   t39 = (v4044 | v3506)
   t40 = (v4072 * v4065)
   t41 = (v4089 + v4074)
   t42 = (v4099 * v4065)
   t43 = (v4105 + v4101)
   t44 = (v4239 >> 0x6)
   t45 = (v4265 - v4454)
   t46 = (v5067 ^ v5065)
   t47 = (v5069 * v5065)
   t48 = (v5080 >> 0x3c)
   t49 = (v5089 >> 0x20)
   t50 = (v5091 >> (zext<64>(extract<7:0>(v5082)) & 0x3f))
   t51 = (v5107 ^ v5105)
   t52 = (v5109 * v5105)
   t53 = (v5120 >> 0x3c)
   t54 = (v5129 >> 0x20)
   t55 = (v5131 >> (zext<64>(extract<7:0>(v5122)) & 0x3f))
   t56 = (v5098 ^ v5076)
   t57 = (v5145 * v5065)
   t58 = (v5138 ^ v5116)
   t59 = (v5156 * v5105)
   t60 = (v5169 ^ v5167)
   t61 = (v5171 * v5167)
   t62 = (v5182 >> 0x3c)
   t63 = (v5191 >> 0x20)
   t64 = (v5193 >> (zext<64>(extract<7:0>(v5184)) & 0x3f))
   t65 = (v5200 ^ v5178)
   t66 = (v5207 * v5167)
   t67 = (v5214 ^ v5152)
   t68 = (v5227 ^ v5225)
   t69 = (v5229 * v5225)
   t70 = (v5240 >> 0x3c)
   t71 = (v5249 >> 0x20)
   t72 = (v5251 >> (zext<64>(extract<7:0>(v5242)) & 0x3f))
   t73 = (v5265 ^ v5218)
   t74 = (v5258 ^ v5236)
   t75 = (v5274 * v5225)
   t76 = (v5281 ^ v5152)
   t77 = (v5292 ^ v5285)
   t78 = (v5163 ^ v5152)
   t79 = (v5329 + v5311)
   t80 = (v5294 | v5267)
   t81 = concat(0x0, ((v5351 == 1) ? 0x1 : 0x0))
   t82 = (v4645 ^ v5355)
   t83 = (v5357 * v5355)
   t84 = (v5368 >> 0x3c)
   t85 = (v5377 >> 0x20)
   t86 = (v5379 >> (zext<64>(extract<7:0>(v5370)) & 0x3f))
   t87 = (v5386 ^ v5364)
   t88 = (v5406 * v5355)
   t89 = (v5413 ^ v5152)
   t90 = concat(0x0, ((v5439 == 1) ? 0x1 : 0x0))
   t91 = (v5460 ^ v5458)
   t92 = (v5462 * v5458)
   t93 = (v5473 >> 0x3c)
   t94 = (v5482 >> 0x20)
   t95 = (v5484 >> (zext<64>(extract<7:0>(v5475)) & 0x3f))
   t96 = zext<?>(v5502)
   t97 = (v5491 ^ v5469)
   t98 = (v5510 * v5458)
   t99 = (v5517 ^ v3038)
  t100 = (v5331 * v5503)
  t101 = (v5532 - v5528)
  t102 = (v5544 + v5528)
  t103 = (v5521 - v5548)
  t104 = (v5564 + v5556)
  t105 = (v5566 * v5574)
  t106 = (v5576 + v5548)
  t107 = (v5659 - v5580)
  t108 = (v5673 - v5580)
  t109 = (v5729 + v5683)
  t110 = (v5782 - v5580)
  t111 = (v5808 - v5774)
  t112 = (v5830 + v5822)
  t113 = (v5774 + v4174)
  t114 = (v5856 + v5848)
  t115 = (v5978 * v5980)
  t116 = (v5986 * v5503)
  t117 = (v6006 * v6008)
  t118 = (v6022 | v5542)
  t119 = (v6031 - v5998)
  t120 = (v6033 * v6024)
  t121 = (v6056 * v6058)
  t122 = (v6066 * v5503)
  t123 = (v6086 - v6078)
  t124 = (v6088 * v6024)
  t125 = (v6024 | v5503)
  t126 = (v6014 * v6100)
  t127 = -(v6122)
  t128 = (v6010 - v6122)
  t129 = (v6209 & v6217)
  t130 = (v6219 - v5998)
  t131 = (v6226 - v6234)
  t132 = (v5982 - v5998)
  t133 = (v6244 - v6234)
  t134 = (v6234 + v5998)
  t135 = -(v6078)
  t136 = (v6313 - v6096)
  t137 = (v6060 - v6078)
  t138 = (v6329 - v6096)
  t139 = (v6096 + v6078)
  t140 = (v6400 - v6402)
  t141 = (v6412 | v5503)
  t142 = (v6414 * v6404)
  t143 = (v6421 + v6402)
  t144 = zext<?>(v6450)
  t145 = (v6460 * v6462)
  t146 = (v6462 - v6451)
  t147 = (v6468 * v6100)
  t148 = (v6501 >> 0x23)
  t149 = (v6476 + v6458)
  t150 = (v6518 - v6510)
  t151 = (v6464 - v6510)
  t152 = (v6499 - v6503)
  t153 = concat(extract<63:8>(v6562), 0x1)
  t154 = (v6833 + v6503)
  t155 = (v6871 - v6869)
  t156 = (v6881 + v6873)
  t157 = (v6905 - v6897)
  t158 = (v6919 - v6897)
  t159 = (v6939 + v6937)
  t160 = (v6897 + v4174)
  t161 = (v6969 + v6961)
  t162 = (v6998 * v7000)
  t163 = (v7002 + v4200)
  t164 = (v7014 * v7000)
  t165 = (v7020 + v7016)
  t166 = (v7016 - v7030)
  t167 = (v7042 + v7034)
  t168 = (v7044 * v3506)
  t169 = (v7034 - v7052)
  t170 = (v7064 + v7056)
  t171 = (v7086 + v7078)
  t172 = (v7108 + v7100)
  t173 = (v7030 + v7006)
  t174 = (v7122 + v7052)
  t175 = (v7162 + v7154)
  t176 = (v7164 + v6708)
  t177 = (v7356 * v7354)
  t178 = (v7362 >> 0x20)
  t179 = (v7371 >> 0x3c)
  t180 = (v7364 >> (zext<64>(extract<7:0>(v7373)) & 0x3f))
  t181 = (v7380 ^ v7358)
  t182 = (v7389 * v7354)
  t183 = (v7396 ^ v7352)
  t184 = (v7407 * v7400)
  t185 = -(v7409)
  t186 = (v7425 * v7400)
  t187 = -(v7427)
  t188 = (v7443 * v7400)
  t189 = -(v7445)
  t190 = (v7461 * v7400)
  t191 = (v7467 ^ v7352)
  t192 = (v7469 ^ v7463)
  t193 = (v7483 * v7400)
  t194 = (v7489 - v7485)
  t195 = extract<63:56>(v2059)
  t196 = extract<55:48>(v2059)
  t197 = extract<47:40>(v2059)
  t198 = extract<39:32>(v2059)
  t199 = extract<31:24>(v2059)
  t200 = extract<23:16>(v2059)
  t201 = extract<15:8>(v2059)
  t202 = extract<63:56>(v2050)
  t203 = extract<55:48>(v2050)
  t204 = extract<47:40>(v2050)
  t205 = extract<39:32>(v2050)
  t206 = extract<31:24>(v2050)
  t207 = extract<23:16>(v2050)
  t208 = extract<15:8>(v2050)
  t209 = extract<63:56>(v2056)
  t210 = extract<55:48>(v2056)
  t211 = extract<47:40>(v2056)
  t212 = extract<39:32>(v2056)
  t213 = extract<31:24>(v2056)
  t214 = extract<23:16>(v2056)
  t215 = extract<15:8>(v2056)
  t216 = extract<63:56>(v2048)
  t217 = extract<55:48>(v2048)
  t218 = extract<47:40>(v2048)
  t219 = extract<39:32>(v2048)
  t220 = extract<31:24>(v2048)
  t221 = extract<23:16>(v2048)
  t222 = extract<15:8>(v2048)
  t223 = extract<63:56>(v2049)
  t224 = extract<55:48>(v2049)
  t225 = extract<47:40>(v2049)
  t226 = extract<39:32>(v2049)
  t227 = extract<31:24>(v2049)
  t228 = extract<23:16>(v2049)
  t229 = extract<15:8>(v2049)
  t230 = extract<63:56>(v2055)
  t231 = extract<55:48>(v2055)
  t232 = extract<47:40>(v2055)
  t233 = extract<39:32>(v2055)
  t234 = extract<31:24>(v2055)
  t235 = extract<23:16>(v2055)
  t236 = extract<15:8>(v2055)
  t237 = extract<63:56>(v2054)
  t238 = extract<55:48>(v2054)
  t239 = extract<47:40>(v2054)
  t240 = extract<39:32>(v2054)
  t241 = extract<31:24>(v2054)
  t242 = extract<23:16>(v2054)
  t243 = extract<15:8>(v2054)
  t244 = extract<63:56>(v2051)
  t245 = extract<55:48>(v2051)
  t246 = extract<47:40>(v2051)
  t247 = extract<39:32>(v2051)
  t248 = extract<31:24>(v2051)
  t249 = extract<23:16>(v2051)
  t250 = extract<15:8>(v2051)
  t251 = extract<63:56>(v2247)
  t252 = extract<55:48>(v2247)
  t253 = extract<47:40>(v2247)
  t254 = extract<39:32>(v2247)
  t255 = extract<31:24>(v2247)
  t256 = extract<23:16>(v2247)
  t257 = extract<15:8>(v2247)
  t258 = extract<63:56>(v2058)
  t259 = extract<55:48>(v2058)
  t260 = extract<47:40>(v2058)
  t261 = extract<39:32>(v2058)
  t262 = extract<31:24>(v2058)
  t263 = extract<23:16>(v2058)
  t264 = extract<15:8>(v2058)
  t265 = extract<63:56>(v2053)
  t266 = extract<55:48>(v2053)
  t267 = extract<47:40>(v2053)
  t268 = extract<39:32>(v2053)
  t269 = extract<31:24>(v2053)
  t270 = extract<23:16>(v2053)
  t271 = extract<15:8>(v2053)
  t272 = extract<63:56>(v2057)
  t273 = extract<55:48>(v2057)
  t274 = extract<47:40>(v2057)
  t275 = extract<39:32>(v2057)
  t276 = extract<31:24>(v2057)
  t277 = extract<23:16>(v2057)
  t278 = extract<15:8>(v2057)
  t279 = extract<63:56>(v2792)
  t280 = extract<55:48>(v2792)
  t281 = extract<47:40>(v2792)
  t282 = extract<39:32>(v2792)
  t283 = extract<31:24>(v2792)
  t284 = extract<23:16>(v2792)
  t285 = extract<15:8>(v2792)
  t286 = extract<63:56>(v3038)
  t287 = extract<55:48>(v3038)
  t288 = extract<47:40>(v3038)
  t289 = extract<39:32>(v3038)
  t290 = extract<31:24>(v3038)
  t291 = extract<23:16>(v3038)
  t292 = extract<15:8>(v3038)
  t293 = (extract<31:0>(v3283) & 0x1)
  t294 = extract<63:56>(v3506)
  t295 = extract<55:48>(v3506)
  t296 = extract<47:40>(v3506)
  t297 = extract<39:32>(v3506)
  t298 = extract<31:24>(v3505)
  t299 = extract<23:16>(v3505)
  t300 = extract<15:8>(v3505)
  t301 = extract<63:56>(v4065)
  t302 = extract<55:48>(v4065)
  t303 = extract<47:40>(v4065)
  t304 = extract<39:32>(v4065)
  t305 = extract<31:24>(v4065)
  t306 = extract<23:16>(v4065)
  t307 = extract<15:8>(v4065)
  t308 = extract<63:56>(v4187)
  t309 = extract<55:48>(v4187)
  t310 = extract<47:40>(v4187)
  t311 = extract<39:32>(v4187)
  t312 = extract<31:24>(v4187)
  t313 = extract<23:16>(v4187)
  t314 = extract<15:8>(v4187)
  t315 = extract<63:56>(v4213)
  t316 = extract<55:48>(v4213)
  t317 = extract<47:40>(v4213)
  t318 = extract<39:32>(v4213)
  t319 = extract<31:24>(v4213)
  t320 = extract<23:16>(v4213)
  t321 = extract<15:8>(v4213)
  t322 = extract<63:56>(v4226)
  t323 = extract<55:48>(v4226)
  t324 = extract<47:40>(v4226)
  t325 = extract<39:32>(v4226)
  t326 = extract<31:24>(v4226)
  t327 = extract<23:16>(v4226)
  t328 = extract<15:8>(v4226)
  t329 = extract<63:56>(v4239)
  t330 = extract<55:48>(v4239)
  t331 = extract<47:40>(v4239)
  t332 = extract<39:32>(v4239)
  t333 = extract<31:24>(v4239)
  t334 = extract<23:16>(v4239)
  t335 = extract<15:8>(v4239)
  t336 = extract<63:56>(v4252)
  t337 = extract<55:48>(v4252)
  t338 = extract<47:40>(v4252)
  t339 = extract<39:32>(v4252)
  t340 = extract<31:24>(v4252)
  t341 = extract<23:16>(v4252)
  t342 = extract<15:8>(v4252)
  t343 = extract<63:56>(v4267)
  t344 = extract<55:48>(v4267)
  t345 = extract<47:40>(v4267)
  t346 = extract<39:32>(v4267)
  t347 = extract<31:24>(v4267)
  t348 = extract<23:16>(v4267)
  t349 = extract<15:8>(v4267)
  t350 = extract<63:56>(v4454)
  t351 = extract<55:48>(v4454)
  t352 = extract<47:40>(v4454)
  t353 = extract<39:32>(v4454)
  t354 = extract<31:24>(v4454)
  t355 = extract<23:16>(v4454)
  t356 = extract<15:8>(v4454)
  t357 = extract<63:56>(v4492)
  t358 = extract<55:48>(v4492)
  t359 = extract<47:40>(v4492)
  t360 = extract<39:32>(v4492)
  t361 = extract<31:24>(v4492)
  t362 = extract<23:16>(v4492)
  t363 = extract<15:8>(v4492)
  t364 = extract<63:56>(v4645)
  t365 = extract<55:48>(v4645)
  t366 = extract<47:40>(v4645)
  t367 = extract<39:32>(v4645)
  t368 = extract<31:24>(v4645)
  t369 = extract<23:16>(v4645)
  t370 = extract<15:8>(v4645)
  t371 = extract<63:56>(v4955)
  t372 = extract<55:48>(v4955)
  t373 = extract<47:40>(v4955)
  t374 = extract<39:32>(v4955)
  t375 = extract<31:24>(v4955)
  t376 = extract<23:16>(v4955)
  t377 = extract<15:8>(v4955)
  t378 = extract<63:56>(v5311)
  t379 = extract<55:48>(v5311)
  t380 = extract<47:40>(v5311)
  t381 = extract<39:32>(v5311)
  t382 = extract<31:24>(v5311)
  t383 = extract<23:16>(v5311)
  t384 = extract<15:8>(v5311)
  t385 = (v5417 - v5424)
  t386 = (extract<31:0>(v5456) & extract<31:0>(v5353))
  t387 = extract<63:56>(v5870)
  t388 = extract<55:48>(v5870)
  t389 = extract<47:40>(v5870)
  t390 = extract<39:32>(v5870)
  t391 = extract<31:24>(v5870)
  t392 = extract<23:16>(v5870)
  t393 = extract<15:8>(v5870)
  t394 = extract<63:56>(v6041)
  t395 = extract<55:48>(v6041)
  t396 = extract<47:40>(v6041)
  t397 = extract<39:32>(v6041)
  t398 = extract<31:24>(v6041)
  t399 = extract<23:16>(v6041)
  t400 = extract<15:8>(v6041)
  t401 = extract<63:56>(v5503)
  t402 = extract<55:48>(v5503)
  t403 = extract<47:40>(v5503)
  t404 = extract<39:32>(v5503)
  t405 = extract<31:24>(v5502)
  t406 = extract<23:16>(v5502)
  t407 = extract<15:8>(v5502)
  t408 = extract<63:56>(v6292)
  t409 = extract<55:48>(v6292)
  t410 = extract<47:40>(v6292)
  t411 = extract<39:32>(v6292)
  t412 = extract<31:24>(v6292)
  t413 = extract<23:16>(v6292)
  t414 = extract<15:8>(v6292)
  t415 = extract<63:56>(v6379)
  t416 = extract<55:48>(v6379)
  t417 = extract<47:40>(v6379)
  t418 = extract<39:32>(v6379)
  t419 = extract<31:24>(v6379)
  t420 = extract<23:16>(v6379)
  t421 = extract<15:8>(v6379)
  t422 = (extract<31:0>(v6398) & 0x85df9875)
  t423 = extract<63:56>(v6708)
  t424 = extract<55:48>(v6708)
  t425 = extract<47:40>(v6708)
  t426 = extract<39:32>(v6708)
  t427 = extract<31:24>(v6708)
  t428 = extract<23:16>(v6708)
  t429 = extract<15:8>(v6708)
  t430 = extract<63:56>(v6188)
  t431 = extract<55:48>(v6188)
  t432 = extract<47:40>(v6188)
  t433 = extract<39:32>(v6188)
  t434 = extract<31:24>(v6188)
  t435 = extract<23:16>(v6188)
  t436 = extract<15:8>(v6188)
  t437 = extract<63:56>(v6732)
  t438 = extract<55:48>(v6732)
  t439 = extract<47:40>(v6732)
  t440 = extract<39:32>(v6732)
  t441 = extract<31:24>(v6732)
  t442 = extract<23:16>(v6732)
  t443 = extract<15:8>(v6732)
  t444 = extract<63:56>(v6745)
  t445 = extract<55:48>(v6745)
  t446 = extract<47:40>(v6745)
  t447 = extract<39:32>(v6745)
  t448 = extract<31:24>(v6745)
  t449 = extract<23:16>(v6745)
  t450 = extract<15:8>(v6745)
  t451 = extract<63:56>(v6425)
  t452 = extract<55:48>(v6425)
  t453 = extract<47:40>(v6425)
  t454 = extract<39:32>(v6425)
  t455 = extract<31:24>(v6425)
  t456 = extract<23:16>(v6425)
  t457 = extract<15:8>(v6425)
  t458 = extract<63:56>(v6562)
  t459 = extract<55:48>(v6562)
  t460 = extract<47:40>(v6562)
  t461 = extract<39:32>(v6562)
  t462 = extract<31:24>(v6562)
  t463 = extract<23:16>(v6562)
  t464 = extract<15:8>(v6562)
  t465 = extract<63:56>(v6837)
  t466 = extract<55:48>(v6837)
  t467 = extract<47:40>(v6837)
  t468 = extract<39:32>(v6837)
  t469 = extract<31:24>(v6837)
  t470 = extract<23:16>(v6837)
  t471 = extract<15:8>(v6837)
  t472 = extract<63:56>(v6979)
  t473 = extract<55:48>(v6979)
  t474 = extract<47:40>(v6979)
  t475 = extract<39:32>(v6979)
  t476 = extract<31:24>(v6979)
  t477 = extract<23:16>(v6979)
  t478 = extract<15:8>(v6979)
  t479 = extract<63:56>(v7232)
  t480 = extract<55:48>(v7232)
  t481 = extract<47:40>(v7232)
  t482 = extract<39:32>(v7232)
  t483 = extract<31:24>(v7232)
  t484 = extract<23:16>(v7232)
  t485 = extract<15:8>(v7232)
  t486 = extract<63:56>(v7248)
  t487 = extract<55:48>(v7248)
  t488 = extract<47:40>(v7248)
  t489 = extract<39:32>(v7248)
  t490 = extract<31:24>(v7248)
  t491 = extract<23:16>(v7248)
  t492 = extract<15:8>(v7248)
  t493 = extract<63:56>(v7206)
  t494 = extract<55:48>(v7206)
  t495 = extract<47:40>(v7206)
  t496 = extract<39:32>(v7206)
  t497 = extract<31:24>(v7206)
  t498 = extract<23:16>(v7206)
  t499 = extract<15:8>(v7206)
  t500 = extract<63:56>(v7262)
  t501 = extract<55:48>(v7262)
  t502 = extract<47:40>(v7262)
  t503 = extract<39:32>(v7262)
  t504 = extract<31:24>(v7262)
  t505 = extract<23:16>(v7262)
  t506 = extract<15:8>(v7262)
  t507 = extract<63:56>(v7240)
  t508 = extract<55:48>(v7240)
  t509 = extract<47:40>(v7240)
  t510 = extract<39:32>(v7240)
  t511 = extract<31:24>(v7240)
  t512 = extract<23:16>(v7240)
  t513 = extract<15:8>(v7240)
  t514 = extract<7:0>(v7485)
  t515 = (0x2 * extract<7:0>(v7485))
  t516 = (0x3 * extract<7:0>(v7485))
  t517 = (0x4 * extract<7:0>(v7485))
  t518 = (0x5 * extract<7:0>(v7485))
  t519 = (0x6 * extract<7:0>(v7485))
  t520 = (0x7 * extract<7:0>(v7485))
  t521 = (0x8 * extract<7:0>(v7485))
  t522 = (0x9 * extract<7:0>(v7485))
  t523 = (0xa * extract<7:0>(v7485))
  t524 = (0xb * extract<7:0>(v7485))
  t525 = (0xc * extract<7:0>(v7485))
  t526 = (0xd * extract<7:0>(v7485))
  t527 = (0xe * extract<7:0>(v7485))
  t528 = (0xf * extract<7:0>(v7485))
  t529 = (0x10 * extract<7:0>(v7485))
  t530 = (0x11 * extract<7:0>(v7485))
  t531 = (0x12 * extract<7:0>(v7485))
  t532 = (0x13 * extract<7:0>(v7485))
  t533 = (0x14 * extract<7:0>(v7485))
  t534 = (0x15 * extract<7:0>(v7485))
  t535 = (0x16 * extract<7:0>(v7485))
  t536 = (0x17 * extract<7:0>(v7485))
  t537 = (0x18 * extract<7:0>(v7485))
  t538 = (0x19 * extract<7:0>(v7485))
  t539 = (0x1a * extract<7:0>(v7485))
  t540 = (0x1b * extract<7:0>(v7485))
  t541 = (0x1c * extract<7:0>(v7485))
  t542 = (0x1d * extract<7:0>(v7485))
  t543 = (0x1e * extract<7:0>(v7485))
  t544 = (0x1f * extract<7:0>(v7485))
  t545 = (0x20 * extract<7:0>(v7485))
  t546 = (0x21 * extract<7:0>(v7485))
  t547 = (0x22 * extract<7:0>(v7485))
  t548 = (0x23 * extract<7:0>(v7485))
  t549 = (0x24 * extract<7:0>(v7485))
  t550 = (0x25 * extract<7:0>(v7485))
  t551 = (0x26 * extract<7:0>(v7485))
  t552 = (0x27 * extract<7:0>(v7485))
  t553 = (0x28 * extract<7:0>(v7485))
  t554 = (0x29 * extract<7:0>(v7485))
  t555 = (0x2a * extract<7:0>(v7485))
  t556 = (0x2b * extract<7:0>(v7485))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x180f3dfc5: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x181306788: mov rbp, rsp
    rbp = v2770;

    // 0x181306792: mov rbx, qword ptr [r12 + 8]
    rbx = v2059;

    // 0x181306797: mov r14, qword ptr [r12 + 0x198]
    r14 = v2731;

    // 0x1813067be: mov rdi, rax
    rdi = v2822;

    // 0x1813067c1: mov rax, qword ptr [r12 + 0xc0]
    rax = v2398;

    // 0x1813067eb: imul rdx, rdi
    rdx = v2870;

    // 0x1813067ef: mov r9, rdi
    r9 = v2824;

    // 0x18130680a: mov r13, rax
    r13 = v2917;

    // 0x18130682d: mov rsi, rbx
    rsi = v2792;

    // 0x181306830: xor rsi, rdx
    rsi = t1;

    // 0x181306833: imul rsi, rdx
    rsi = t2;

    // 0x181306837: mov rcx, rsi
    rcx = v2962;

    // 0x18130683a: shr rcx, 0x3c
    rcx = t3;

    // 0x18130683e: mov rax, rsi
    rax = v2962;

    // 0x181306841: shr rax, 0x20
    rax = t4;

    // 0x181306845: shr rax, cl
    rax = t5;

    // 0x181306852: mov r8, rbx
    r8 = v2792;

    // 0x181306855: xor r8, rdi
    r8 = t6;

    // 0x181306858: imul r8, rdi
    r8 = t7;

    // 0x18130685c: mov rcx, r8
    rcx = v3002;

    // 0x18130685f: shr rcx, 0x3c
    rcx = t8;

    // 0x181306863: mov r10, r8
    r10 = v3002;

    // 0x181306866: shr r10, 0x20
    r10 = t9;

    // 0x18130686a: shr r10, cl
    r10 = t10;

    // 0x18130686d: xor rax, rsi
    rax = t11;

    // 0x181306870: imul rax, rdx
    rax = t12;

    // 0x181306874: xor r10, r8
    r10 = t13;

    // 0x181306877: imul r10, rdi
    r10 = t14;

    // 0x18130687b: xor r10, rax
    r10 = t15;

    // 0x181306888: xor rdx, r10
    rdx = t16;

    // 0x181306899: mov rdi, rbx
    rdi = v2792;

    // 0x18130689c: xor rdi, rsi
    rdi = t17;

    // 0x18130689f: imul rdi, rsi
    rdi = t18;

    // 0x1813068a3: mov rcx, rdi
    rcx = v3091;

    // 0x1813068a6: shr rcx, 0x3c
    rcx = t19;

    // 0x1813068aa: mov r8, rdi
    r8 = v3091;

    // 0x1813068ad: shr r8, 0x20
    r8 = t20;

    // 0x1813068b1: shr r8, cl
    r8 = t21;

    // 0x1813068b4: xor r8, rdi
    r8 = t22;

    // 0x1813068b7: imul r8, rsi
    r8 = t23;

    // 0x1813068bb: xor r8, rax
    r8 = t24;

    // 0x1813068cc: xor rsi, r8
    rsi = t25;

    // 0x1813068d9: mov r8, rbx
    r8 = v2792;

    // 0x1813068dc: xor r8, rdi
    r8 = t26;

    // 0x1813068df: imul r8, rdi
    r8 = t27;

    // 0x1813068e3: mov rcx, r8
    rcx = v3169;

    // 0x1813068e6: shr rcx, 0x3c
    rcx = t28;

    // 0x1813068ea: mov r10, r8
    r10 = v3169;

    // 0x1813068ed: shr r10, 0x20
    r10 = t29;

    // 0x1813068f1: shr r10, cl
    r10 = t30;

    // 0x1813068f4: or rsi, rdx
    rsi = t31;

    // 0x1813068f7: xor r10, r8
    r10 = t32;

    // 0x1813068fa: imul r10, rdi
    r10 = t33;

    // 0x1813068fe: xor r10, rax
    r10 = t34;

    // 0x18130690b: xor rcx, r10
    rcx = t35;

    // 0x181306911: mov rbx, r9
    rbx = v2882;

    // 0x181306923: or rcx, rsi
    rcx = t36;

    // 0x181306926: mov r15, qword ptr [r12 + 0x170]
    r15 = v2411;

    // 0x18130692e: sete dl
    rdx = t37;

    // 0x181306931: mov r10, rdx
    r10 = v3281;

    // 0x18130693e: mov rdi, r15
    rdi = v3279;

    // 0x181306941: xor rdi, rsi
    rdi = v3285;

    // 0x181306948: mov rcx, rdi
    rcx = v3296;

    // 0x18130694f: mov rdx, rdi
    rdx = v3296;

    // 0x18130696a: mov rdi, r15
    rdi = v3279;

    // 0x18130696d: xor rdi, rsi
    rdi = v3336;

    // 0x181306974: mov rcx, rdi
    rcx = v3347;

    // 0x18130697b: mov rax, rdi
    rax = v3347;

    // 0x181306999: mov rdi, r15
    rdi = v3279;

    // 0x18130699c: xor rdi, rsi
    rdi = v3394;

    // 0x1813069a3: mov rcx, rdi
    rcx = v3405;

    // 0x1813069aa: mov r8, rdi
    r8 = v3405;

    // 0x1813069d2: mov r9, rax
    r9 = v3383;

    // 0x1813069ed: and r10d, ebx
    r10 = t38;

    // 0x181306a0e: mov rdi, r15
    rdi = v3279;

    // 0x181306a11: xor rdi, rsi
    rdi = v3553;

    // 0x181306a18: mov rcx, rdi
    rcx = v3564;

    // 0x181306a1f: mov r8, rdi
    r8 = v3564;

    // 0x181306a68: mov r8, r15
    r8 = v3279;

    // 0x181306a6b: xor r8, rdi
    r8 = v3662;

    // 0x181306a72: mov rcx, r8
    rcx = v3673;

    // 0x181306a79: mov rsi, r8
    rsi = v3673;

    // 0x181306a90: mov rax, r15
    rax = v3279;

    // 0x181306a93: xor r15, r8
    r15 = v3709;

    // 0x181306a9a: mov rcx, r15
    rcx = v3720;

    // 0x181306aa1: mov r9, r15
    r9 = v3720;

    // 0x181306ab9: mov rbx, r9
    rbx = v3760;

    // 0x181306ac6: mov r8, rax
    r8 = v3711;

    // 0x181306acd: xor r8, rdi
    r8 = v3773;

    // 0x181306ad4: mov rcx, r8
    rcx = v3795;

    // 0x181306adb: mov r15, r8
    r15 = v3795;

    // 0x181306b10: mov r13, qword ptr [rbp - 0x28]
    r13 = v2938;

    // 0x181306b28: mov r15, rax
    r15 = v3711;

    // 0x181306b2b: xor r15, r8
    r15 = v3891;

    // 0x181306b32: mov rcx, r15
    rcx = v3902;

    // 0x181306b39: mov r9, r12
    r9 = v2673;

    // 0x181306b3c: mov r12, r15
    r12 = v3902;

    // 0x181306b99: or rcx, qword ptr [rbp - 0x78]
    rcx = v3247;

    // 0x181306ba5: or rcx, rdx
    rcx = v4024;

    // 0x181306ba8: or rcx, qword ptr [rbp - 0x70]
    rcx = t39;

    // 0x181306bac: or r10, r8
    r10 = v3974;

    // 0x181306baf: or r10, rcx
    r10 = v4051;

    // 0x181306bbc: imul rcx, r10
    rcx = t40;

    // 0x181306bd1: add rsi, rcx
    rsi = t41;

    // 0x181306bde: imul rcx, r10
    rcx = t42;

    // 0x181306bec: add rdx, rcx
    rdx = t43;

    // 0x181306c1f: mov rcx, qword ptr [r9]
    rcx = v2710;

    // 0x181306c29: mov rcx, qword ptr [r9 + 0x38]
    rcx = v2050;

    // 0x181306c34: mov rcx, qword ptr [r9 + 0x50]
    rcx = v2234;

    // 0x181306c3f: mov rcx, qword ptr [r9 + 0x78]
    rcx = v2048;

    // 0x181306c4a: mov rcx, qword ptr [r9 + 0x80]
    rcx = v2049;

    // 0x181306c58: mov r15, qword ptr [r9 + 0xa0]
    r15 = v2055;

    // 0x181306c66: mov rcx, qword ptr [r9 + 0xc8]
    rcx = v2051;

    // 0x181306c74: mov rdx, qword ptr [r9 + 0x120]
    rdx = v2058;

    // 0x181306c7b: mov rax, qword ptr [r9 + 0x178]
    rax = v2057;

    // 0x181306cab: mov r9, qword ptr [rbp - 0x40]
    r9 = v2841;

    // 0x181306caf: mov rcx, r9
    rcx = v4304;

    // 0x181306cc2: mov rcx, rsi
    rcx = v4318;

    // 0x181306cc5: mov r12, qword ptr [rbp - 0x98]
    r12 = v2882;

    // 0x181306ccc: imul rcx, r12
    rcx = v4326;

    // 0x181306d04: mov r11, qword ptr [rbp - 0x38]
    r11 = v2826;

    // 0x181306d0e: mov rbx, qword ptr [rbp - 0x20]
    rbx = v2919;

    // 0x181306d16: sub rsi, r8
    rsi = v4383;

    // 0x181306d19: add rax, r8
    rax = v4401;

    // 0x181306d1c: mov r10, r13
    r10 = v3873;

    // 0x181306d2c: shr r15, cl
    r15 = t44;

    // 0x181306d36: add rax, rsi
    rax = v4423;

    // 0x181306d39: sub rdx, r15
    rdx = t45;

    // 0x181306d40: add rdx, r15
    rdx = v4454;

    // 0x181306d5e: mov r8, r9
    r8 = v4304;

    // 0x181306d61: mov rdx, r9
    rdx = v4304;

    // 0x181306d74: mov rdx, rcx
    rdx = v4536;

    // 0x181306d77: imul rdx, r12
    rdx = v4544;

    // 0x181306d9e: mov r13, r11
    r13 = v4391;

    // 0x181306dab: sub rcx, rdi
    rcx = v4585;

    // 0x181306dae: add rax, rdi
    rax = v4603;

    // 0x181306db5: add rax, rcx
    rax = v4623;

    // 0x181306dc2: mov rsi, qword ptr [rcx + rax]
    rsi = v4492;

    // 0x181306dd0: mov r9, r14
    r9 = v2794;

    // 0x181306dd6: mov r14, r8
    r14 = v4522;

    // 0x181306dd9: mov rcx, r8
    rcx = v4522;

    // 0x181306dec: imul rdx, r12
    rdx = v4672;

    // 0x181306e11: mov rcx, r8
    rcx = v4522;

    // 0x181306e24: mov rcx, rax
    rcx = v4734;

    // 0x181306e27: imul rcx, r12
    rcx = v4742;

    // 0x181306e58: sub rax, rdi
    rax = v4783;

    // 0x181306e5b: add r15, rdi
    r15 = v4799;

    // 0x181306e62: mov r11, r10
    r11 = v4431;

    // 0x181306e65: add r15, rax
    r15 = v4819;

    // 0x181306e75: mov rcx, r14
    rcx = v4658;

    // 0x181306e95: mov r10, r9
    r10 = v4649;

    // 0x181306e9f: mov rdi, r14
    rdi = v4658;

    // 0x181306eb2: mov rdi, rcx
    rdi = v4904;

    // 0x181306eb5: imul rdi, r12
    rdi = v4912;

    // 0x181306ed9: mov r14, rsi
    r14 = v4645;

    // 0x181306edc: sub r14, qword ptr [rbp - 0x58]
    r14 = v4953;

    // 0x181306eef: sub rcx, r12
    rcx = v4982;

    // 0x181306f01: imul r9, rax
    r9 = v4862;

    // 0x181306f11: add rdx, r12
    rdx = v5041;

    // 0x181306f14: add rdx, rcx
    rdx = v5049;

    // 0x181306f21: mov rdi, rsi
    rdi = v4645;

    // 0x181306f24: xor rdi, rax
    rdi = t46;

    // 0x181306f27: imul rdi, rax
    rdi = t47;

    // 0x181306f2b: mov rcx, rdi
    rcx = v5076;

    // 0x181306f2e: shr rcx, 0x3c
    rcx = t48;

    // 0x181306f32: mov r11, rdi
    r11 = v5076;

    // 0x181306f35: shr r11, 0x20
    r11 = t49;

    // 0x181306f39: shr r11, cl
    r11 = t50;

    // 0x181306f46: mov r12, rsi
    r12 = v4645;

    // 0x181306f49: xor r12, r9
    r12 = t51;

    // 0x181306f4c: imul r12, r9
    r12 = t52;

    // 0x181306f50: mov rcx, r12
    rcx = v5116;

    // 0x181306f53: shr rcx, 0x3c
    rcx = t53;

    // 0x181306f57: mov r10, r12
    r10 = v5116;

    // 0x181306f5a: shr r10, 0x20
    r10 = t54;

    // 0x181306f5e: shr r10, cl
    r10 = t55;

    // 0x181306f61: xor r11, rdi
    r11 = t56;

    // 0x181306f64: imul r11, rax
    r11 = t57;

    // 0x181306f68: xor r10, r12
    r10 = t58;

    // 0x181306f6b: imul r10, r9
    r10 = t59;

    // 0x181306f79: mov r9, rsi
    r9 = v4645;

    // 0x181306f7c: xor r9, rdi
    r9 = t60;

    // 0x181306f7f: imul r9, rdi
    r9 = t61;

    // 0x181306f83: mov rcx, r9
    rcx = v5178;

    // 0x181306f86: shr rcx, 0x3c
    rcx = t62;

    // 0x181306f8a: mov rax, r9
    rax = v5178;

    // 0x181306f8d: shr rax, 0x20
    rax = t63;

    // 0x181306f91: shr rax, cl
    rax = t64;

    // 0x181306f94: xor rax, r9
    rax = t65;

    // 0x181306f97: imul rax, rdi
    rax = t66;

    // 0x181306f9b: xor rax, r11
    rax = t67;

    // 0x181306fa8: mov r9, rsi
    r9 = v4645;

    // 0x181306fab: xor r9, rdi
    r9 = t68;

    // 0x181306fae: imul r9, rdi
    r9 = t69;

    // 0x181306fb2: mov rcx, r9
    rcx = v5236;

    // 0x181306fb5: shr rcx, 0x3c
    rcx = t70;

    // 0x181306fb9: mov r12, r9
    r12 = v5236;

    // 0x181306fbc: shr r12, 0x20
    r12 = t71;

    // 0x181306fc0: shr r12, cl
    r12 = t72;

    // 0x181306fcd: xor rcx, rax
    rcx = t73;

    // 0x181306fd0: xor r12, r9
    r12 = t74;

    // 0x181306fd3: imul r12, rdi
    r12 = t75;

    // 0x181306fd7: xor r12, r11
    r12 = t76;

    // 0x181306fe4: xor r9, r12
    r9 = t77;

    // 0x181306fe7: mov rbx, qword ptr [rbp - 0x58]
    rbx = v3711;

    // 0x181306feb: add r14, rbx
    r14 = v5301;

    // 0x181306fee: xor r10, r11
    r10 = t78;

    // 0x181306fff: add rax, r10
    rax = t79;

    // 0x181307004: or r9, rcx
    r9 = t80;

    // 0x181307007: sete dil
    rdi = t81;

    // 0x181307015: xor rsi, r9
    rsi = t82;

    // 0x181307018: imul rsi, r9
    rsi = t83;

    // 0x18130701c: mov rcx, rsi
    rcx = v5364;

    // 0x18130701f: shr rcx, 0x3c
    rcx = t84;

    // 0x181307023: mov r12, rsi
    r12 = v5364;

    // 0x181307026: shr r12, 0x20
    r12 = t85;

    // 0x18130702a: shr r12, cl
    r12 = t86;

    // 0x18130703b: xor r12, rsi
    r12 = t87;

    // 0x18130703e: imul r12, r9
    r12 = t88;

    // 0x181307042: xor r12, r11
    r12 = t89;

    // 0x18130705f: mov rcx, qword ptr [rcx + r8]
    rcx = v5303;

    // 0x181307067: sete r14b
    r14 = t90;

    // 0x181307075: mov r8, qword ptr [rbp - 0x18]
    r8 = v2792;

    // 0x181307079: xor r8, rsi
    r8 = t91;

    // 0x18130707c: imul r8, rsi
    r8 = t92;

    // 0x181307080: mov rcx, r8
    rcx = v5469;

    // 0x181307083: shr rcx, 0x3c
    rcx = t93;

    // 0x181307087: mov r9, r8
    r9 = v5469;

    // 0x18130708a: shr r9, 0x20
    r9 = t94;

    // 0x18130708e: shr r9, cl
    r9 = t95;

    // 0x18130709b: mov r11, qword ptr [rcx + rdx]
    r11 = v5303;

    // 0x18130709f: and r14d, edi
    r14 = t96;

    // 0x1813070a2: xor r9, r8
    r9 = t97;

    // 0x1813070a5: imul r9, rsi
    r9 = t98;

    // 0x1813070a9: xor r9, qword ptr [rbp - 0x50]
    r9 = t99;

    // 0x1813070ad: imul rax, r14
    rax = t100;

    // 0x1813070bb: sub rcx, rax
    rcx = t101;

    // 0x1813070be: mov r15, qword ptr [rbp - 0x78]
    r15 = v3247;

    // 0x1813070c2: imul rcx, r15
    rcx = v5534;

    // 0x1813070c6: add rcx, rax
    rcx = t102;

    // 0x1813070c9: sub r9, rcx
    r9 = t103;

    // 0x1813070d6: add rax, r9
    rax = t104;

    // 0x1813070d9: mov r9, qword ptr [rbp - 0x70]
    r9 = v3506;

    // 0x1813070dd: imul rax, r9
    rax = t105;

    // 0x1813070e1: add rax, rcx
    rax = t106;

    // 0x1813070ee: mov r8, rbx
    r8 = v5301;

    // 0x1813070f1: mov rsi, rbx
    rsi = v5301;

    // 0x1813070f4: xor rsi, rdx
    rsi = v5588;

    // 0x1813070fb: mov rcx, rsi
    rcx = v5601;

    // 0x181307102: mov rdi, rsi
    rdi = v5601;

    // 0x181307125: sub rdx, rax
    rdx = t107;

    // 0x181307130: mov rsi, rdi
    rsi = v5641;

    // 0x181307133: sub rsi, rax
    rsi = t108;

    // 0x181307136: sub rsi, rdx
    rsi = v5675;

    // 0x181307143: xor r8, rdi
    r8 = v5691;

    // 0x18130714a: mov rcx, r8
    rcx = v5700;

    // 0x181307151: mov r10, r8
    r10 = v5700;

    // 0x181307165: add rcx, rsi
    rcx = t109;

    // 0x181307180: add rsi, rax
    rsi = v5580;

    // 0x181307183: mov rdi, r10
    rdi = v5750;

    // 0x181307186: sub rdi, rax
    rdi = t110;

    // 0x181307189: sub rdi, rdx
    rdi = v5784;

    // 0x18130718c: sub rdi, rcx
    rdi = v5792;

    // 0x181307199: sub rax, rsi
    rax = t111;

    // 0x1813071a1: sub rdi, rax
    rdi = v5800;

    // 0x1813071ae: add rcx, rdi
    rcx = t112;

    // 0x1813071b1: add rsi, qword ptr [rbp - 0x90]
    rsi = t113;

    // 0x1813071b8: add rsi, rax
    rsi = v5840;

    // 0x1813071c5: add rdx, rsi
    rdx = t114;

    // 0x1813071cd: add rdx, rcx
    rdx = v5858;

    // 0x1813071d4: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v4282;

    // 0x1813071db: mov rcx, rsi
    rcx = v5889;

    // 0x181307200: or rax, rcx
    rax = v5927;

    // 0x181307203: mov r12, qword ptr [rbp - 0xa0]
    r12 = v4649;

    // 0x181307213: mov rbx, rsi
    rbx = v5889;

    // 0x181307223: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v4213;

    // 0x18130722a: imul r13, rcx
    r13 = t115;

    // 0x18130722e: sub rcx, rax
    rcx = v5980;

    // 0x181307231: imul rcx, r14
    rcx = t116;

    // 0x181307235: add rcx, rax
    rcx = v5994;

    // 0x181307242: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v4187;

    // 0x181307249: imul rdx, rsi
    rdx = t117;

    // 0x18130724d: sub rsi, rbx
    rsi = v6008;

    // 0x181307250: mov r10, r9
    r10 = v5574;

    // 0x181307253: or r10, r15
    r10 = t118;

    // 0x181307256: mov rax, qword ptr [rbp - 0x10]
    rax = v4126;

    // 0x18130725a: sub rax, rcx
    rax = t119;

    // 0x18130725d: imul rax, r10
    rax = t120;

    // 0x18130726f: mov rax, qword ptr [rbp - 0xd0]
    rax = v4226;

    // 0x181307276: imul r8, rax
    r8 = t121;

    // 0x18130727a: mov rdi, r11
    rdi = v5500;

    // 0x18130727d: sub rax, r11
    rax = v6058;

    // 0x181307280: imul rax, r14
    rax = t122;

    // 0x181307284: add rax, r11
    rax = v6074;

    // 0x181307287: mov r11, qword ptr [rbp - 0x18]
    r11 = v2792;

    // 0x18130728b: sub r11, rax
    r11 = t123;

    // 0x18130728e: imul r11, r10
    r11 = t124;

    // 0x181307292: or r10, r14
    r10 = t125;

    // 0x181307299: imul rsi, r10
    rsi = t126;

    // 0x18130729d: add rsi, rbx
    rsi = v6118;

    // 0x1813072a0: mov rbx, qword ptr [rbp - 0x60]
    rbx = v3644;

    // 0x1813072a4: or rbx, qword ptr [rbp - 0x88]
    rbx = v4011;

    // 0x1813072ab: sub rdi, rsi
    rdi = t127;

    // 0x1813072b2: sub rdx, rsi
    rdx = t128;

    // 0x1813072b5: sub rdx, rdi
    rdx = v6151;

    // 0x1813072b8: add rdi, rsi
    rdi = v6122;

    // 0x1813072bb: mov rsi, qword ptr [rbp - 0x68]
    rsi = v3974;

    // 0x1813072bf: or rsi, qword ptr [rbp - 0x80]
    rsi = v4031;

    // 0x1813072c7: add rdi, rdx
    rdi = v6167;

    // 0x1813072d4: mov r9, r12
    r9 = v5950;

    // 0x1813072e7: mov r15, qword ptr [rbp - 0xd8]
    r15 = v4267;

    // 0x1813072ee: and r12, r15
    r12 = t129;

    // 0x1813072f1: sub r12, rcx
    r12 = t130;

    // 0x1813072f4: mov rdx, qword ptr [rbp - 0x10]
    rdx = v6041;

    // 0x1813072f8: sub r12, rdx
    r12 = t131;

    // 0x1813072fb: sub r13, rcx
    r13 = t132;

    // 0x1813072fe: sub r13, rdx
    r13 = t133;

    // 0x181307301: add rdx, rcx
    rdx = t134;

    // 0x181307308: sub r13, r12
    r13 = v6252;

    // 0x18130730b: add rdx, r12
    rdx = v6260;

    // 0x181307312: add rdx, r13
    rdx = v6280;

    // 0x181307319: mov rcx, qword ptr [rbp - 0x28]
    rcx = v5443;

    // 0x18130731d: sub rcx, rax
    rcx = t135;

    // 0x181307320: sub rcx, r11
    rcx = t136;

    // 0x181307323: sub r8, rax
    r8 = t137;

    // 0x181307326: sub r8, r11
    r8 = t138;

    // 0x181307329: add r11, rax
    r11 = t139;

    // 0x181307330: sub r8, rcx
    r8 = v6337;

    // 0x181307333: add r11, rcx
    r11 = v6345;

    // 0x18130733a: mov r13, rsi
    r13 = v6177;

    // 0x18130733d: add r11, r8
    r11 = v6365;

    // 0x181307344: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v4239;

    // 0x18130734b: mov rax, rcx
    rax = v6398;

    // 0x18130734e: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v4454;

    // 0x181307355: sub rax, rdx
    rax = t140;

    // 0x181307358: mov r12, qword ptr [rbp - 0xe0]
    r12 = v4065;

    // 0x18130735f: or r12, r14
    r12 = t141;

    // 0x181307362: imul r12, rax
    r12 = t142;

    // 0x181307366: add r12, rdx
    r12 = t143;

    // 0x181307376: and ecx, eax
    rcx = t144;

    // 0x181307378: mov rax, rcx
    rax = v6451;

    // 0x181307385: mov r8, qword ptr [rbp - 0xe8]
    r8 = v4252;

    // 0x18130738c: imul rdx, r8
    rdx = t145;

    // 0x181307390: sub r8, rcx
    r8 = t146;

    // 0x181307393: imul r8, r10
    r8 = t147;

    // 0x18130739a: mov r11, r9
    r11 = v6198;

    // 0x1813073a3: mov r14, r15
    r14 = v6217;

    // 0x1813073a6: mov rsi, r15
    rsi = v6217;

    // 0x1813073a9: shr rsi, cl
    rsi = t148;

    // 0x1813073ac: add r8, rax
    r8 = t149;

    // 0x1813073af: mov rax, rsi
    rax = v6503;

    // 0x1813073b2: sub rax, r8
    rax = t150;

    // 0x1813073b9: sub rdx, r8
    rdx = t151;

    // 0x1813073bc: sub rdx, rax
    rdx = v6532;

    // 0x1813073bf: add rax, r8
    rax = v6510;

    // 0x1813073c2: mov r10, r13
    r10 = v6377;

    // 0x1813073c9: add rax, rdx
    rax = v6548;

    // 0x1813073de: mov r8, qword ptr [rbp - 0x58]
    r8 = v3711;

    // 0x1813073e2: sub rcx, r8
    rcx = v6576;

    // 0x1813073e5: sub rcx, rbx
    rcx = v6585;

    // 0x181307403: add r8, rbx
    r8 = v6570;

    // 0x181307406: sub rcx, rbx
    rcx = v6613;

    // 0x181307409: mov r9, qword ptr [rbp - 0x80]
    r9 = v4031;

    // 0x181307411: add r8, rdx
    r8 = v6635;

    // 0x181307414: sub rcx, rdx
    rcx = v6625;

    // 0x181307417: mov r15, qword ptr [rbp - 0x68]
    r15 = v3974;

    // 0x18130741f: add rcx, r8
    rcx = v6639;

    // 0x181307422: mov r8, qword ptr [rbp - 0x110]
    r8 = v3620;

    // 0x181307435: sub r14, rsi
    r14 = t152;

    // 0x181307444: mov r8, qword ptr [rbp - 0xf0]
    r8 = v3915;

    // 0x18130744b: mov r13, qword ptr [rbp - 0x48]
    r13 = v5870;

    // 0x181307456: mov rdi, qword ptr [rbp - 0x10]
    rdi = v6292;

    // 0x18130745e: mov rdi, qword ptr [rbp - 0x18]
    rdi = v6379;

    // 0x181307469: mov rdi, qword ptr [rbp - 0xf8]
    rdi = v4144;

    // 0x18130748c: mov r12, r8
    r12 = v6706;

    // 0x18130748f: setne al
    rax = t153;

    // 0x181307492: or al, bl
    rax = t153;

    // 0x181307494: and al, dl
    rax = t153;

    // 0x181307499: or rax, r10
    rax = v6822;

    // 0x18130749c: mov rbx, r10
    rbx = v6556;

    // 0x18130749f: imul rax, r14
    rax = v6682;

    // 0x1813074a3: add rax, rsi
    rax = t154;

    // 0x1813074ad: mov rax, qword ptr [rbp - 0x100]
    rax = v4159;

    // 0x1813074bb: mov rcx, qword ptr [rbp - 0x38]
    rcx = v5311;

    // 0x1813074bf: mov rdx, qword ptr [rbp - 0x50]
    rdx = v5641;

    // 0x1813074c3: sub rdx, rcx
    rdx = t155;

    // 0x1813074d0: add rax, rdx
    rax = t156;

    // 0x1813074d3: mov r11, qword ptr [rbp - 0x60]
    r11 = v3644;

    // 0x1813074db: add rax, rcx
    rax = v6869;

    // 0x1813074e8: sub rcx, rax
    rcx = t157;

    // 0x1813074ef: mov rdx, qword ptr [rbp - 0x30]
    rdx = v5750;

    // 0x1813074f3: sub rdx, rax
    rdx = t158;

    // 0x1813074f6: sub rdx, rcx
    rdx = v6921;

    // 0x1813074f9: mov rsi, rdx
    rsi = v6929;

    // 0x181307506: add rdx, rsi
    rdx = t159;

    // 0x18130750d: add rax, qword ptr [rbp - 0x90]
    rax = t160;

    // 0x181307514: add rax, rcx
    rax = v6953;

    // 0x181307521: add rcx, rax
    rcx = t161;

    // 0x181307524: add rcx, rdx
    rcx = v6971;

    // 0x181307538: mov rax, qword ptr [rbp - 0x20]
    rax = v5503;

    // 0x18130753c: imul rcx, rax
    rcx = t162;

    // 0x181307540: add rcx, qword ptr [rbp - 0x108]
    rcx = t163;

    // 0x181307551: imul rdx, rax
    rdx = t164;

    // 0x18130755f: add rax, rdx
    rax = t165;

    // 0x181307562: imul rax, qword ptr [rbp - 0x78]
    rax = v7022;

    // 0x181307567: sub rdx, rax
    rdx = t166;

    // 0x181307574: add rdi, rdx
    rdi = t167;

    // 0x181307577: imul rdi, qword ptr [rbp - 0x70]
    rdi = t168;

    // 0x18130757c: sub rdx, rdi
    rdx = t169;

    // 0x181307589: add r8, rdx
    r8 = t170;

    // 0x181307594: sub rdx, r8
    rdx = v7056;

    // 0x1813075a1: add r9, rdx
    r9 = t171;

    // 0x1813075a8: sub rdx, r9
    rdx = v7078;

    // 0x1813075b5: add r10, rdx
    r10 = t172;

    // 0x1813075bc: add rax, rcx
    rax = t173;

    // 0x1813075bf: add rax, rdi
    rax = t174;

    // 0x1813075c2: add rax, r8
    rax = v7130;

    // 0x1813075c5: add rax, r9
    rax = v7138;

    // 0x1813075c8: add rax, r10
    rax = v7146;

    // 0x1813075d5: add rcx, rax
    rcx = t175;

    // 0x1813075d8: add rcx, r13
    rcx = t176;

    // 0x1813075e2: pop rbp
    rbp = v2057;

    // 0x18039eb1a: mov rsp, r12
    rsp = v6804;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v6188;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v6732;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v6745;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = v6758;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v6425;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v6562;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v2247;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = 0x600000000400;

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
    rax = v6661;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v6837;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = v6856;

    // 0x18019f203: mov rdi, rcx
    rdi = v7220;

    // 0x18019f210: mov r8, rcx
    r8 = v7220;

    // 0x18019f213: imul r8, rax
    r8 = t177;

    // 0x18019f217: mov r14, r8
    r14 = v7358;

    // 0x18019f21a: shr r14, 0x20
    r14 = t178;

    // 0x18019f21e: mov rcx, r8
    rcx = v7358;

    // 0x18019f221: shr rcx, 0x3c
    rcx = t179;

    // 0x18019f225: shr r14, cl
    r14 = t180;

    // 0x18019f228: mov rsi, rdx
    rsi = v7222;

    // 0x18019f22b: xor r14, r8
    r14 = t181;

    // 0x18019f22e: imul r14, rax
    r14 = t182;

    // 0x18019f232: xor r14, rdi
    r14 = t183;

    // 0x18019f23f: imul rax, r14
    rax = t184;

    // 0x18019f24a: neg rax
    rax = t185;

    // 0x18019f24d: mov rcx, qword ptr [rcx + rax]
    rcx = 0x0;

    // 0x18019f25b: imul rax, r14
    rax = t186;

    // 0x18019f266: neg rax
    rax = t187;

    // 0x18019f269: mov rbx, qword ptr [rdx + rax]
    rbx = 0x0;

    // 0x18019f277: imul rax, r14
    rax = t188;

    // 0x18019f282: neg rax
    rax = t189;

    // 0x18019f285: mov rdx, qword ptr [rdx + rax]
    rdx = 0x0;

    // 0x18019f293: imul rax, r14
    rax = t190;

    // 0x18019f2a1: xor r8, rdi
    r8 = t191;

    // 0x18019f2a4: xor r8, rax
    r8 = t192;

    // 0x18019f2b1: imul rax, r14
    rax = t193;

    // 0x18019f2bc: sub r9, rax
    r9 = t194;

    // 0x18019f2bf: call r9
    rsp = 0x7fff001fefa8;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t195;
    *(uint8_t*)0x7fff001fee4e = t196;
    *(uint8_t*)0x7fff001fee4d = t197;
    *(uint8_t*)0x7fff001fee4c = t198;
    *(uint8_t*)0x7fff001fee4b = t199;
    *(uint8_t*)0x7fff001fee4a = t200;
    *(uint8_t*)0x7fff001fee49 = t201;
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
    *(uint8_t*)0x7fff001fee7f = t202;
    *(uint8_t*)0x7fff001fee7e = t203;
    *(uint8_t*)0x7fff001fee7d = t204;
    *(uint8_t*)0x7fff001fee7c = t205;
    *(uint8_t*)0x7fff001fee7b = t206;
    *(uint8_t*)0x7fff001fee7a = t207;
    *(uint8_t*)0x7fff001fee79 = t208;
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
    *(uint8_t*)0x7fff001fee27 = t209;
    *(uint8_t*)0x7fff001fee26 = t210;
    *(uint8_t*)0x7fff001fee25 = t211;
    *(uint8_t*)0x7fff001fee24 = t212;
    *(uint8_t*)0x7fff001fee23 = t213;
    *(uint8_t*)0x7fff001fee22 = t214;
    *(uint8_t*)0x7fff001fee21 = t215;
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
    *(uint8_t*)0x7fff001feebf = t216;
    *(uint8_t*)0x7fff001feebe = t217;
    *(uint8_t*)0x7fff001feebd = t218;
    *(uint8_t*)0x7fff001feebc = t219;
    *(uint8_t*)0x7fff001feebb = t220;
    *(uint8_t*)0x7fff001feeba = t221;
    *(uint8_t*)0x7fff001feeb9 = t222;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t223;
    *(uint8_t*)0x7fff001feec6 = t224;
    *(uint8_t*)0x7fff001feec5 = t225;
    *(uint8_t*)0x7fff001feec4 = t226;
    *(uint8_t*)0x7fff001feec3 = t227;
    *(uint8_t*)0x7fff001feec2 = t228;
    *(uint8_t*)0x7fff001feec1 = t229;
    *(uint64_t*)0x7fff001feec0 = v2049;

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
    *(uint8_t*)0x7fff001feee7 = t230;
    *(uint8_t*)0x7fff001feee6 = t231;
    *(uint8_t*)0x7fff001feee5 = t232;
    *(uint8_t*)0x7fff001feee4 = t233;
    *(uint8_t*)0x7fff001feee3 = t234;
    *(uint8_t*)0x7fff001feee2 = t235;
    *(uint8_t*)0x7fff001feee1 = t236;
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
    *(uint8_t*)0x7fff001feeff = t237;
    *(uint8_t*)0x7fff001feefe = t238;
    *(uint8_t*)0x7fff001feefd = t239;
    *(uint8_t*)0x7fff001feefc = t240;
    *(uint8_t*)0x7fff001feefb = t241;
    *(uint8_t*)0x7fff001feefa = t242;
    *(uint8_t*)0x7fff001feef9 = t243;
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
    *(uint8_t*)0x7fff001fef0f = t244;
    *(uint8_t*)0x7fff001fef0e = t245;
    *(uint8_t*)0x7fff001fef0d = t246;
    *(uint8_t*)0x7fff001fef0c = t247;
    *(uint8_t*)0x7fff001fef0b = t248;
    *(uint8_t*)0x7fff001fef0a = t249;
    *(uint8_t*)0x7fff001fef09 = t250;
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
    *(uint8_t*)0x7fff001fef37 = t251;
    *(uint8_t*)0x7fff001fef36 = t252;
    *(uint8_t*)0x7fff001fef35 = t253;
    *(uint8_t*)0x7fff001fef34 = t254;
    *(uint8_t*)0x7fff001fef33 = t255;
    *(uint8_t*)0x7fff001fef32 = t256;
    *(uint8_t*)0x7fff001fef31 = t257;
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
    *(uint8_t*)0x7fff001fef67 = t258;
    *(uint8_t*)0x7fff001fef66 = t259;
    *(uint8_t*)0x7fff001fef65 = t260;
    *(uint8_t*)0x7fff001fef64 = t261;
    *(uint8_t*)0x7fff001fef63 = t262;
    *(uint8_t*)0x7fff001fef62 = t263;
    *(uint8_t*)0x7fff001fef61 = t264;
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
    *(uint8_t*)0x7fff001fef7f = t265;
    *(uint8_t*)0x7fff001fef7e = t266;
    *(uint8_t*)0x7fff001fef7d = t267;
    *(uint8_t*)0x7fff001fef7c = t268;
    *(uint8_t*)0x7fff001fef7b = t269;
    *(uint8_t*)0x7fff001fef7a = t270;
    *(uint8_t*)0x7fff001fef79 = t271;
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
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint8_t*)0x7fff001fef98 = 0x0;
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint128_t*)0x7fff001fef90 = 0x0;

    // 0x180390218: movups xmmword ptr [rsp + 0x168], xmm12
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
    *(uint8_t*)0x7fff001fefbf = t272;
    *(uint8_t*)0x7fff001fefbe = t273;
    *(uint8_t*)0x7fff001fefbd = t274;
    *(uint8_t*)0x7fff001fefbc = t275;
    *(uint8_t*)0x7fff001fefbb = t276;
    *(uint8_t*)0x7fff001fefba = t277;
    *(uint8_t*)0x7fff001fefb9 = t278;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint8_t*)0x7fff001fefc8 = 0x0;
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803b8304: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x180f3dfd6: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x180f3dfe7: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x181306787: push rbp
    *(uint8_t*)0x7fff001fee37 = t272;
    *(uint8_t*)0x7fff001fee36 = t273;
    *(uint8_t*)0x7fff001fee35 = t274;
    *(uint8_t*)0x7fff001fee34 = t275;
    *(uint8_t*)0x7fff001fee33 = t276;
    *(uint8_t*)0x7fff001fee32 = t277;
    *(uint8_t*)0x7fff001fee31 = t278;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1813067b8: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x12da6de1a742519c;

    // 0x1813067c9: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v2826;

    // 0x1813067d7: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v2841;

    // 0x181306804: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xf64e3032491de59c;

    // 0x181306819: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xe9cfed716ef7bdd6;

    // 0x18130681f: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v2938;

    // 0x181306895: mov qword ptr [rbp - 0x18], rbx
    *(uint8_t*)0x7fff001fee1f = t279;
    *(uint8_t*)0x7fff001fee1e = t280;
    *(uint8_t*)0x7fff001fee1d = t281;
    *(uint8_t*)0x7fff001fee1c = t282;
    *(uint8_t*)0x7fff001fee1b = t283;
    *(uint8_t*)0x7fff001fee1a = t284;
    *(uint8_t*)0x7fff001fee19 = t285;
    *(uint64_t*)0x7fff001fee18 = v2792;

    // 0x1813068be: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t286;
    *(uint8_t*)0x7fff001fede6 = t287;
    *(uint8_t*)0x7fff001fede5 = t288;
    *(uint8_t*)0x7fff001fede4 = t289;
    *(uint8_t*)0x7fff001fede3 = t290;
    *(uint8_t*)0x7fff001fede2 = t291;
    *(uint8_t*)0x7fff001fede1 = t292;
    *(uint64_t*)0x7fff001fede0 = v3038;

    // 0x181306914: mov qword ptr [rbp - 0x98], r9
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v2882;

    // 0x18130691d: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v3247;

    // 0x1813069c1: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = 0x58;
    *(uint8_t*)0x7fff001fed16 = 0xa7;
    *(uint8_t*)0x7fff001fed15 = 0xc3;
    *(uint8_t*)0x7fff001fed14 = 0x17;
    *(uint8_t*)0x7fff001fed13 = 0xad;
    *(uint8_t*)0x7fff001fed12 = 0x3c;
    *(uint8_t*)0x7fff001fed11 = 0xb2;
    *(uint64_t*)0x7fff001fed10 = v3436;

    // 0x1813069d5: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v3383;

    // 0x1813069e6: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = 0x78;
    *(uint8_t*)0x7fff001fed1e = 0x84;
    *(uint8_t*)0x7fff001fed1d = 0x38;
    *(uint8_t*)0x7fff001fed1c = 0x92;
    *(uint8_t*)0x7fff001fed1b = 0x1e;
    *(uint8_t*)0x7fff001fed1a = 0x22;
    *(uint8_t*)0x7fff001fed19 = 0x37;
    *(uint64_t*)0x7fff001fed18 = v3487;

    // 0x1813069ed: and r10d, ebx
    *(bytes<0>*)<sym> = t293;

    // 0x1813069f0: mov qword ptr [rbp - 0x70], r10
    *(uint8_t*)0x7fff001fedc7 = t294;
    *(uint8_t*)0x7fff001fedc6 = t295;
    *(uint8_t*)0x7fff001fedc5 = t296;
    *(uint8_t*)0x7fff001fedc4 = t297;
    *(uint8_t*)0x7fff001fedc3 = t298;
    *(uint8_t*)0x7fff001fedc2 = t299;
    *(uint8_t*)0x7fff001fedc1 = t300;
    *(uint64_t*)0x7fff001fedc0 = v3506;

    // 0x1813069f7: mov qword ptr [rbp - 0x20], r13
    *(uint64_t*)0x7fff001fee10 = v2919;

    // 0x181306a43: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = 0x85;
    *(uint8_t*)0x7fff001fed26 = 0x2d;
    *(uint8_t*)0x7fff001fed25 = 0xf3;
    *(uint8_t*)0x7fff001fed24 = 0x76;
    *(uint8_t*)0x7fff001fed23 = 0x74;
    *(uint8_t*)0x7fff001fed22 = 0x35;
    *(uint8_t*)0x7fff001fed21 = 0xb9;
    *(uint64_t*)0x7fff001fed20 = v3620;

    // 0x181306a5a: mov qword ptr [rbp - 0x60], r10
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v3644;

    // 0x181306ac9: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v3711;

    // 0x181306afc: mov qword ptr [rbp - 0x30], r9
    *(uint64_t*)0x7fff001fee00 = v3760;

    // 0x181306b5d: cmp r12, rcx
    *(bytes<0>*)<sym> = 0xc47fe7b56652f86c;

    // 0x181306b71: mov qword ptr [rbp - 0x68], r8
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v3974;

    // 0x181306b92: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v4011;

    // 0x181306ba1: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v4031;

    // 0x181306bc0: mov qword ptr [rbp - 0xe0], r10
    *(uint8_t*)0x7fff001fed57 = t301;
    *(uint8_t*)0x7fff001fed56 = t302;
    *(uint8_t*)0x7fff001fed55 = t303;
    *(uint8_t*)0x7fff001fed54 = t304;
    *(uint8_t*)0x7fff001fed53 = t305;
    *(uint8_t*)0x7fff001fed52 = t306;
    *(uint8_t*)0x7fff001fed51 = t307;
    *(uint64_t*)0x7fff001fed50 = v4065;

    // 0x181306bef: mov qword ptr [rbp - 0xf0], r9
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x7f;
    *(uint8_t*)0x7fff001fed44 = 0xff;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x1f;
    *(uint8_t*)0x7fff001fed41 = 0xee;
    *(uint64_t*)0x7fff001fed40 = v3915;

    // 0x181306bfd: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v4126;

    // 0x181306c09: mov qword ptr [rbp - 0xf8], rsi
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v4144;

    // 0x181306c18: mov qword ptr [rbp - 0x100], rdx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v4159;

    // 0x181306c22: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = 0xf6;
    *(uint8_t*)0x7fff001feda6 = 0xe9;
    *(uint8_t*)0x7fff001feda5 = 0xac;
    *(uint8_t*)0x7fff001feda4 = 0x7e;
    *(uint8_t*)0x7fff001feda3 = 0x55;
    *(uint8_t*)0x7fff001feda2 = 0xfe;
    *(uint8_t*)0x7fff001feda1 = 0xac;
    *(uint64_t*)0x7fff001feda0 = v4174;

    // 0x181306c2d: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = t308;
    *(uint8_t*)0x7fff001fed7e = t309;
    *(uint8_t*)0x7fff001fed7d = t310;
    *(uint8_t*)0x7fff001fed7c = t311;
    *(uint8_t*)0x7fff001fed7b = t312;
    *(uint8_t*)0x7fff001fed7a = t313;
    *(uint8_t*)0x7fff001fed79 = t314;
    *(uint64_t*)0x7fff001fed78 = v4187;

    // 0x181306c38: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x1;
    *(uint8_t*)0x7fff001fed2b = 0x7f;
    *(uint8_t*)0x7fff001fed2a = 0xff;
    *(uint8_t*)0x7fff001fed29 = 0xb6;
    *(uint64_t*)0x7fff001fed28 = v4200;

    // 0x181306c43: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = t315;
    *(uint8_t*)0x7fff001fed86 = t316;
    *(uint8_t*)0x7fff001fed85 = t317;
    *(uint8_t*)0x7fff001fed84 = t318;
    *(uint8_t*)0x7fff001fed83 = t319;
    *(uint8_t*)0x7fff001fed82 = t320;
    *(uint8_t*)0x7fff001fed81 = t321;
    *(uint64_t*)0x7fff001fed80 = v4213;

    // 0x181306c51: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = t322;
    *(uint8_t*)0x7fff001fed66 = t323;
    *(uint8_t*)0x7fff001fed65 = t324;
    *(uint8_t*)0x7fff001fed64 = t325;
    *(uint8_t*)0x7fff001fed63 = t326;
    *(uint8_t*)0x7fff001fed62 = t327;
    *(uint8_t*)0x7fff001fed61 = t328;
    *(uint64_t*)0x7fff001fed60 = v4226;

    // 0x181306c5f: mov qword ptr [rbp - 0xc8], r15
    *(uint8_t*)0x7fff001fed6f = t329;
    *(uint8_t*)0x7fff001fed6e = t330;
    *(uint8_t*)0x7fff001fed6d = t331;
    *(uint8_t*)0x7fff001fed6c = t332;
    *(uint8_t*)0x7fff001fed6b = t333;
    *(uint8_t*)0x7fff001fed6a = t334;
    *(uint8_t*)0x7fff001fed69 = t335;
    *(uint64_t*)0x7fff001fed68 = v4239;

    // 0x181306c6d: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = t336;
    *(uint8_t*)0x7fff001fed4e = t337;
    *(uint8_t*)0x7fff001fed4d = t338;
    *(uint8_t*)0x7fff001fed4c = t339;
    *(uint8_t*)0x7fff001fed4b = t340;
    *(uint8_t*)0x7fff001fed4a = t341;
    *(uint8_t*)0x7fff001fed49 = t342;
    *(uint64_t*)0x7fff001fed48 = v4252;

    // 0x181306c82: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = t343;
    *(uint8_t*)0x7fff001fed5e = t344;
    *(uint8_t*)0x7fff001fed5d = t345;
    *(uint8_t*)0x7fff001fed5c = t346;
    *(uint8_t*)0x7fff001fed5b = t347;
    *(uint8_t*)0x7fff001fed5a = t348;
    *(uint8_t*)0x7fff001fed59 = t349;
    *(uint64_t*)0x7fff001fed58 = v4267;

    // 0x181306c97: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v4282;

    // 0x181306cda: cmp r14, rdi
    *(bytes<0>*)<sym> = 0xf64e3032491de59b;

    // 0x181306cdd: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x181306d2f: mov qword ptr [rbp - 0xc0], r15
    *(uint8_t*)0x7fff001fed77 = t350;
    *(uint8_t*)0x7fff001fed76 = t351;
    *(uint8_t*)0x7fff001fed75 = t352;
    *(uint8_t*)0x7fff001fed74 = t353;
    *(uint8_t*)0x7fff001fed73 = t354;
    *(uint8_t*)0x7fff001fed72 = t355;
    *(uint8_t*)0x7fff001fed71 = t356;
    *(uint64_t*)0x7fff001fed70 = v4454;

    // 0x181306d4d: mov qword ptr [rcx + rax], rdx
    *(uint8_t*)0x7fff001fed0f = t357;
    *(uint8_t*)0x7fff001fed0e = t358;
    *(uint8_t*)0x7fff001fed0d = t359;
    *(uint8_t*)0x7fff001fed0c = t360;
    *(uint8_t*)0x7fff001fed0b = t361;
    *(uint8_t*)0x7fff001fed0a = t362;
    *(uint8_t*)0x7fff001fed09 = t363;
    *(uint64_t*)0x7fff001fed08 = v4492;

    // 0x181306e00: mov qword ptr [rcx + rax], rsi
    *(uint8_t*)0x7fff001fed0f = t364;
    *(uint8_t*)0x7fff001fed0e = t365;
    *(uint8_t*)0x7fff001fed0d = t366;
    *(uint8_t*)0x7fff001fed0c = t367;
    *(uint8_t*)0x7fff001fed0b = t368;
    *(uint8_t*)0x7fff001fed0a = t369;
    *(uint8_t*)0x7fff001fed09 = t370;
    *(uint64_t*)0x7fff001fed08 = v4645;

    // 0x181306e98: mov qword ptr [rbp - 0xa0], r9
    *(uint8_t*)0x7fff001fed97 = 0x6e;
    *(uint8_t*)0x7fff001fed96 = 0x4d;
    *(uint8_t*)0x7fff001fed95 = 0x37;
    *(uint8_t*)0x7fff001fed94 = 0x4b;
    *(uint8_t*)0x7fff001fed93 = 0xf0;
    *(uint8_t*)0x7fff001fed92 = 0x5d;
    *(uint8_t*)0x7fff001fed91 = 0xab;
    *(uint64_t*)0x7fff001fed90 = v4649;

    // 0x181306ee0: mov qword ptr [rbp - 0x40], r14
    *(uint8_t*)0x7fff001fedf7 = t371;
    *(uint8_t*)0x7fff001fedf6 = t372;
    *(uint8_t*)0x7fff001fedf5 = t373;
    *(uint8_t*)0x7fff001fedf4 = t374;
    *(uint8_t*)0x7fff001fedf3 = t375;
    *(uint8_t*)0x7fff001fedf2 = t376;
    *(uint8_t*)0x7fff001fedf1 = t377;
    *(uint64_t*)0x7fff001fedf0 = v4955;

    // 0x181306ff1: mov qword ptr [rbp - 0x38], r10
    *(uint8_t*)0x7fff001fedff = t378;
    *(uint8_t*)0x7fff001fedfe = t379;
    *(uint8_t*)0x7fff001fedfd = t380;
    *(uint8_t*)0x7fff001fedfc = t381;
    *(uint8_t*)0x7fff001fedfb = t382;
    *(uint8_t*)0x7fff001fedfa = t383;
    *(uint8_t*)0x7fff001fedf9 = t384;
    *(uint64_t*)0x7fff001fedf8 = v5311;

    // 0x181307037: mov qword ptr [rcx + r15], r14
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v5303;

    // 0x181307052: cmp r12, rcx
    *(bytes<0>*)<sym> = t385;

    // 0x181307063: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5443;

    // 0x18130709f: and r14d, edi
    *(bytes<0>*)<sym> = t386;

    // 0x181307117: mov qword ptr [rbp - 0x50], rdi
    *(uint8_t*)0x7fff001fede7 = 0x46;
    *(uint8_t*)0x7fff001fede6 = 0xf3;
    *(uint8_t*)0x7fff001fede5 = 0x57;
    *(uint8_t*)0x7fff001fede4 = 0x9f;
    *(uint8_t*)0x7fff001fede3 = 0x94;
    *(uint8_t*)0x7fff001fede2 = 0xa9;
    *(uint8_t*)0x7fff001fede1 = 0x39;
    *(uint64_t*)0x7fff001fede0 = v5641;

    // 0x181307173: mov qword ptr [rbp - 0x30], r10
    *(uint8_t*)0x7fff001fee07 = 0x16;
    *(uint8_t*)0x7fff001fee06 = 0x39;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x66;
    *(uint8_t*)0x7fff001fee03 = 0x75;
    *(uint8_t*)0x7fff001fee02 = 0x7e;
    *(uint8_t*)0x7fff001fee01 = 0x7;
    *(uint64_t*)0x7fff001fee00 = v5750;

    // 0x1813071d0: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fedef = t387;
    *(uint8_t*)0x7fff001fedee = t388;
    *(uint8_t*)0x7fff001feded = t389;
    *(uint8_t*)0x7fff001fedec = t390;
    *(uint8_t*)0x7fff001fedeb = t391;
    *(uint8_t*)0x7fff001fedea = t392;
    *(uint8_t*)0x7fff001fede9 = t393;
    *(uint64_t*)0x7fff001fede8 = v5870;

    // 0x181307261: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t394;
    *(uint8_t*)0x7fff001fee26 = t395;
    *(uint8_t*)0x7fff001fee25 = t396;
    *(uint8_t*)0x7fff001fee24 = t397;
    *(uint8_t*)0x7fff001fee23 = t398;
    *(uint8_t*)0x7fff001fee22 = t399;
    *(uint8_t*)0x7fff001fee21 = t400;
    *(uint64_t*)0x7fff001fee20 = v6041;

    // 0x181307295: mov qword ptr [rbp - 0x20], r14
    *(uint8_t*)0x7fff001fee17 = t401;
    *(uint8_t*)0x7fff001fee16 = t402;
    *(uint8_t*)0x7fff001fee15 = t403;
    *(uint8_t*)0x7fff001fee14 = t404;
    *(uint8_t*)0x7fff001fee13 = t405;
    *(uint8_t*)0x7fff001fee12 = t406;
    *(uint8_t*)0x7fff001fee11 = t407;
    *(uint64_t*)0x7fff001fee10 = v5503;

    // 0x181307315: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = t408;
    *(uint8_t*)0x7fff001fee26 = t409;
    *(uint8_t*)0x7fff001fee25 = t410;
    *(uint8_t*)0x7fff001fee24 = t411;
    *(uint8_t*)0x7fff001fee23 = t412;
    *(uint8_t*)0x7fff001fee22 = t413;
    *(uint8_t*)0x7fff001fee21 = t414;
    *(uint64_t*)0x7fff001fee20 = v6292;

    // 0x181307340: mov qword ptr [rbp - 0x18], r11
    *(uint8_t*)0x7fff001fee1f = t415;
    *(uint8_t*)0x7fff001fee1e = t416;
    *(uint8_t*)0x7fff001fee1d = t417;
    *(uint8_t*)0x7fff001fee1c = t418;
    *(uint8_t*)0x7fff001fee1b = t419;
    *(uint8_t*)0x7fff001fee1a = t420;
    *(uint8_t*)0x7fff001fee19 = t421;
    *(uint64_t*)0x7fff001fee18 = v6379;

    // 0x181307376: and ecx, eax
    *(bytes<0>*)<sym> = t422;

    // 0x18130744f: mov qword ptr [r8], r13
    *(uint8_t*)0x7fff001fee47 = t423;
    *(uint8_t*)0x7fff001fee46 = t424;
    *(uint8_t*)0x7fff001fee45 = t425;
    *(uint8_t*)0x7fff001fee44 = t426;
    *(uint8_t*)0x7fff001fee43 = t427;
    *(uint8_t*)0x7fff001fee42 = t428;
    *(uint8_t*)0x7fff001fee41 = t429;
    *(uint64_t*)0x7fff001fee40 = v6708;

    // 0x181307452: mov qword ptr [r8 + 0x38], rdi
    *(uint8_t*)0x7fff001fee7f = t430;
    *(uint8_t*)0x7fff001fee7e = t431;
    *(uint8_t*)0x7fff001fee7d = t432;
    *(uint8_t*)0x7fff001fee7c = t433;
    *(uint8_t*)0x7fff001fee7b = t434;
    *(uint8_t*)0x7fff001fee7a = t435;
    *(uint8_t*)0x7fff001fee79 = t436;
    *(uint64_t*)0x7fff001fee78 = v6188;

    // 0x18130745a: mov qword ptr [r8 + 0x78], rdi
    *(uint8_t*)0x7fff001feebf = t437;
    *(uint8_t*)0x7fff001feebe = t438;
    *(uint8_t*)0x7fff001feebd = t439;
    *(uint8_t*)0x7fff001feebc = t440;
    *(uint8_t*)0x7fff001feebb = t441;
    *(uint8_t*)0x7fff001feeba = t442;
    *(uint8_t*)0x7fff001feeb9 = t443;
    *(uint64_t*)0x7fff001feeb8 = v6732;

    // 0x181307462: mov qword ptr [r8 + 0x80], rdi
    *(uint8_t*)0x7fff001feec7 = t444;
    *(uint8_t*)0x7fff001feec6 = t445;
    *(uint8_t*)0x7fff001feec5 = t446;
    *(uint8_t*)0x7fff001feec4 = t447;
    *(uint8_t*)0x7fff001feec3 = t448;
    *(uint8_t*)0x7fff001feec2 = t449;
    *(uint8_t*)0x7fff001feec1 = t450;
    *(uint64_t*)0x7fff001feec0 = v6745;

    // 0x181307470: mov qword ptr [r8 + 0x88], rdi
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint64_t*)0x7fff001feec8 = v6758;

    // 0x181307477: mov qword ptr [r8 + 0xa0], r12
    *(uint8_t*)0x7fff001feee7 = t451;
    *(uint8_t*)0x7fff001feee6 = t452;
    *(uint8_t*)0x7fff001feee5 = t453;
    *(uint8_t*)0x7fff001feee4 = t454;
    *(uint8_t*)0x7fff001feee3 = t455;
    *(uint8_t*)0x7fff001feee2 = t456;
    *(uint8_t*)0x7fff001feee1 = t457;
    *(uint64_t*)0x7fff001feee0 = v6425;

    // 0x18130747e: mov qword ptr [r8 + 0xc8], rax
    *(uint8_t*)0x7fff001fef0f = t458;
    *(uint8_t*)0x7fff001fef0e = t459;
    *(uint8_t*)0x7fff001fef0d = t460;
    *(uint8_t*)0x7fff001fef0c = t461;
    *(uint8_t*)0x7fff001fef0b = t462;
    *(uint8_t*)0x7fff001fef0a = t463;
    *(uint8_t*)0x7fff001fef09 = t464;
    *(uint64_t*)0x7fff001fef08 = v6562;

    // 0x181307485: mov qword ptr [r8 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v6661;

    // 0x1813074a6: mov qword ptr [r8 + 0x178], rax
    *(uint8_t*)0x7fff001fefbf = t465;
    *(uint8_t*)0x7fff001fefbe = t466;
    *(uint8_t*)0x7fff001fefbd = t467;
    *(uint8_t*)0x7fff001fefbc = t468;
    *(uint8_t*)0x7fff001fefbb = t469;
    *(uint8_t*)0x7fff001fefba = t470;
    *(uint8_t*)0x7fff001fefb9 = t471;
    *(uint64_t*)0x7fff001fefb8 = v6837;

    // 0x1813074b4: mov qword ptr [r8 + 0x190], rax
    *(uint64_t*)0x7fff001fefd0 = v6856;

    // 0x181307527: mov qword ptr [r8 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t472;
    *(uint8_t*)0x7fff001fefde = t473;
    *(uint8_t*)0x7fff001fefdd = t474;
    *(uint8_t*)0x7fff001fefdc = t475;
    *(uint8_t*)0x7fff001fefdb = t476;
    *(uint8_t*)0x7fff001fefda = t477;
    *(uint8_t*)0x7fff001fefd9 = t478;
    *(uint64_t*)0x7fff001fefd8 = v6979;

    // 0x18039eb1d: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x39;
    *(uint8_t*)0x7fff001fee39 = 0xeb;
    *(uint64_t*)0x7fff001fee38 = 0x18039eb22;

    // 0x18039eb2a: call 0x18019f1f9
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x39;
    *(uint8_t*)0x7fff001feff9 = 0xeb;
    *(uint64_t*)0x7fff001feff8 = 0x18039eb2f;

    // 0x18019f1f9: push r14
    *(uint8_t*)0x7fff001feff7 = t479;
    *(uint8_t*)0x7fff001feff6 = t480;
    *(uint8_t*)0x7fff001feff5 = t481;
    *(uint8_t*)0x7fff001feff4 = t482;
    *(uint8_t*)0x7fff001feff3 = t483;
    *(uint8_t*)0x7fff001feff2 = t484;
    *(uint8_t*)0x7fff001feff1 = t485;
    *(uint64_t*)0x7fff001feff0 = v7232;

    // 0x18019f1fb: push rsi
    *(uint8_t*)0x7fff001fefef = t486;
    *(uint8_t*)0x7fff001fefee = t487;
    *(uint8_t*)0x7fff001fefed = t488;
    *(uint8_t*)0x7fff001fefec = t489;
    *(uint8_t*)0x7fff001fefeb = t490;
    *(uint8_t*)0x7fff001fefea = t491;
    *(uint8_t*)0x7fff001fefe9 = t492;
    *(uint64_t*)0x7fff001fefe8 = v7248;

    // 0x18019f1fc: push rdi
    *(uint8_t*)0x7fff001fefe7 = t493;
    *(uint8_t*)0x7fff001fefe6 = t494;
    *(uint8_t*)0x7fff001fefe5 = t495;
    *(uint8_t*)0x7fff001fefe4 = t496;
    *(uint8_t*)0x7fff001fefe3 = t497;
    *(uint8_t*)0x7fff001fefe2 = t498;
    *(uint8_t*)0x7fff001fefe1 = t499;
    *(uint64_t*)0x7fff001fefe0 = v7206;

    // 0x18019f1fd: push rbp
    *(uint8_t*)0x7fff001fefdf = t500;
    *(uint8_t*)0x7fff001fefde = t501;
    *(uint8_t*)0x7fff001fefdd = t502;
    *(uint8_t*)0x7fff001fefdc = t503;
    *(uint8_t*)0x7fff001fefdb = t504;
    *(uint8_t*)0x7fff001fefda = t505;
    *(uint8_t*)0x7fff001fefd9 = t506;
    *(uint64_t*)0x7fff001fefd8 = v7262;

    // 0x18019f1fe: push rbx
    *(uint8_t*)0x7fff001fefd7 = t507;
    *(uint8_t*)0x7fff001fefd6 = t508;
    *(uint8_t*)0x7fff001fefd5 = t509;
    *(uint8_t*)0x7fff001fefd4 = t510;
    *(uint8_t*)0x7fff001fefd3 = t511;
    *(uint8_t*)0x7fff001fefd2 = t512;
    *(uint8_t*)0x7fff001fefd1 = t513;
    *(uint64_t*)0x7fff001fefd0 = v7240;

    // 0x18019f2bf: call r9
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x80;
    *(uint8_t*)0x7fff001fefaa = 0x19;
    *(uint8_t*)0x7fff001fefa9 = 0xf2;
    *(uint64_t*)0x7fff001fefa8 = 0x18019f2c2;

    // 0x8d8b6a478eaaeaf: add byte ptr [rax], al
    *(uint8_t*)0x79ba038563653068 = t514;
    *(uint8_t*)0x79ba038563653068 = t514;

    // 0x8d8b6a478eaaeb1: add byte ptr [rax], al
    *(uint8_t*)0x79ba038563653068 = t515;
    *(uint8_t*)0x79ba038563653068 = t515;

    // 0x8d8b6a478eaaeb3: add byte ptr [rax], al
    *(uint8_t*)0x79ba038563653068 = t516;
    *(uint8_t*)0x79ba038563653068 = t516;

    // 0x8d8b6a478eaaeb5: add byte ptr [rax], al
    *(uint8_t*)0x79ba038563653068 = t517;
    *(uint8_t*)0x79ba038563653068 = t517;

    // 0x8d8b6a478eaaeb7: add byte ptr [rax], al
    *(uint8_t*)0x79ba038563653068 = t518;
    *(uint8_t*)0x79ba038563653068 = t518;

    // 0x8d8b6a478eaaeb9: add byte ptr [rax], al
    *(uint8_t*)0x79ba038563653068 = t519;
    *(uint8_t*)0x79ba038563653068 = t519;

    // 0x8d8b6a478eaaebb: add byte ptr [rax], al
    *(uint8_t*)0x79ba038563653068 = t520;
    *(uint8_t*)0x79ba038563653068 = t520;

    // 0x8d8b6a478eaaebd: add byte ptr [rax], al
    *(uint8_t*)0x79ba038563653068 = t521;
    *(uint8_t*)0x79ba038563653068 = t521;

    // 0x8d8b6a478eaaebf: add byte ptr [rax], al
    *(uint8_t*)0x79ba038563653068 = t522;
    *(uint8_t*)0x79ba038563653068 = t522;

    // 0x8d8b6a478eaaec1: add byte ptr [rax], al
    *(uint8_t*)0x79ba038563653068 = t523;
    *(uint8_t*)0x79ba038563653068 = t523;

    // 0x8d8b6a478eaaec3: add byte ptr [rax], al
    *(uint8_t*)0x79ba038563653068 = t524;
    *(uint8_t*)0x79ba038563653068 = t524;

    // 0x8d8b6a478eaaec5: add byte ptr [rax], al
    *(uint8_t*)0x79ba038563653068 = t525;
    *(uint8_t*)0x79ba038563653068 = t525;

    // 0x8d8b6a478eaaec7: add byte ptr [rax], al
    *(uint8_t*)0x79ba038563653068 = t526;
    *(uint8_t*)0x79ba038563653068 = t526;

    // 0x8d8b6a478eaaec9: add byte ptr [rax], al
    *(uint8_t*)0x79ba038563653068 = t527;
    *(uint8_t*)0x79ba038563653068 = t527;

    // 0x8d8b6a478eaaecb: add byte ptr [rax], al
    *(uint8_t*)0x79ba038563653068 = t528;
    *(uint8_t*)0x79ba038563653068 = t528;

    // 0x8d8b6a478eaaecd: add byte ptr [rax], al
    *(uint8_t*)0x79ba038563653068 = t529;
    *(uint8_t*)0x79ba038563653068 = t529;

    // 0x8d8b6a478eaaecf: add byte ptr [rax], al
    *(uint8_t*)0x79ba038563653068 = t530;
    *(uint8_t*)0x79ba038563653068 = t530;

    // 0x8d8b6a478eaaed1: add byte ptr [rax], al
    *(uint8_t*)0x79ba038563653068 = t531;
    *(uint8_t*)0x79ba038563653068 = t531;

    // 0x8d8b6a478eaaed3: add byte ptr [rax], al
    *(uint8_t*)0x79ba038563653068 = t532;
    *(uint8_t*)0x79ba038563653068 = t532;

    // 0x8d8b6a478eaaed5: add byte ptr [rax], al
    *(uint8_t*)0x79ba038563653068 = t533;
    *(uint8_t*)0x79ba038563653068 = t533;

    // 0x8d8b6a478eaaed7: add byte ptr [rax], al
    *(uint8_t*)0x79ba038563653068 = t534;
    *(uint8_t*)0x79ba038563653068 = t534;

    // 0x8d8b6a478eaaed9: add byte ptr [rax], al
    *(uint8_t*)0x79ba038563653068 = t535;
    *(uint8_t*)0x79ba038563653068 = t535;

    // 0x8d8b6a478eaaedb: add byte ptr [rax], al
    *(uint8_t*)0x79ba038563653068 = t536;
    *(uint8_t*)0x79ba038563653068 = t536;

    // 0x8d8b6a478eaaedd: add byte ptr [rax], al
    *(uint8_t*)0x79ba038563653068 = t537;
    *(uint8_t*)0x79ba038563653068 = t537;

    // 0x8d8b6a478eaaedf: add byte ptr [rax], al
    *(uint8_t*)0x79ba038563653068 = t538;
    *(uint8_t*)0x79ba038563653068 = t538;

    // 0x8d8b6a478eaaee1: add byte ptr [rax], al
    *(uint8_t*)0x79ba038563653068 = t539;
    *(uint8_t*)0x79ba038563653068 = t539;

    // 0x8d8b6a478eaaee3: add byte ptr [rax], al
    *(uint8_t*)0x79ba038563653068 = t540;
    *(uint8_t*)0x79ba038563653068 = t540;

    // 0x8d8b6a478eaaee5: add byte ptr [rax], al
    *(uint8_t*)0x79ba038563653068 = t541;
    *(uint8_t*)0x79ba038563653068 = t541;

    // 0x8d8b6a478eaaee7: add byte ptr [rax], al
    *(uint8_t*)0x79ba038563653068 = t542;
    *(uint8_t*)0x79ba038563653068 = t542;

    // 0x8d8b6a478eaaee9: add byte ptr [rax], al
    *(uint8_t*)0x79ba038563653068 = t543;
    *(uint8_t*)0x79ba038563653068 = t543;

    // 0x8d8b6a478eaaeeb: add byte ptr [rax], al
    *(uint8_t*)0x79ba038563653068 = t544;
    *(uint8_t*)0x79ba038563653068 = t544;

    // 0x8d8b6a478eaaeed: add byte ptr [rax], al
    *(uint8_t*)0x79ba038563653068 = t545;
    *(uint8_t*)0x79ba038563653068 = t545;

    // 0x8d8b6a478eaaeef: add byte ptr [rax], al
    *(uint8_t*)0x79ba038563653068 = t546;
    *(uint8_t*)0x79ba038563653068 = t546;

    // 0x8d8b6a478eaaef1: add byte ptr [rax], al
    *(uint8_t*)0x79ba038563653068 = t547;
    *(uint8_t*)0x79ba038563653068 = t547;

    // 0x8d8b6a478eaaef3: add byte ptr [rax], al
    *(uint8_t*)0x79ba038563653068 = t548;
    *(uint8_t*)0x79ba038563653068 = t548;

    // 0x8d8b6a478eaaef5: add byte ptr [rax], al
    *(uint8_t*)0x79ba038563653068 = t549;
    *(uint8_t*)0x79ba038563653068 = t549;

    // 0x8d8b6a478eaaef7: add byte ptr [rax], al
    *(uint8_t*)0x79ba038563653068 = t550;
    *(uint8_t*)0x79ba038563653068 = t550;

    // 0x8d8b6a478eaaef9: add byte ptr [rax], al
    *(uint8_t*)0x79ba038563653068 = t551;
    *(uint8_t*)0x79ba038563653068 = t551;

    // 0x8d8b6a478eaaefb: add byte ptr [rax], al
    *(uint8_t*)0x79ba038563653068 = t552;
    *(uint8_t*)0x79ba038563653068 = t552;

    // 0x8d8b6a478eaaefd: add byte ptr [rax], al
    *(uint8_t*)0x79ba038563653068 = t553;
    *(uint8_t*)0x79ba038563653068 = t553;

    // 0x8d8b6a478eaaeff: add byte ptr [rax], al
    *(uint8_t*)0x79ba038563653068 = t554;
    *(uint8_t*)0x79ba038563653068 = t554;

    // 0x8d8b6a478eaaf01: add byte ptr [rax], al
    *(uint8_t*)0x79ba038563653068 = t555;
    *(uint8_t*)0x79ba038563653068 = t555;

    // 0x8d8b6a478eaaf03: add byte ptr [rax], al
    *(uint8_t*)0x79ba038563653068 = t556;
    *(uint8_t*)0x79ba038563653068 = t556;
```
