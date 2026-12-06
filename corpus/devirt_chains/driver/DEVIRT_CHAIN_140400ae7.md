# Devirtualized pseudocode — chain driver_140400ae7

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140400ae7` |
| seed | `0x77a257c91e48b6e6` |
| insns_emulated | `3758` |
| expected_insns | `1131` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x208b52c096803e8e` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1067 |
| raw mem_writes | 6281 |
| stmts after lifting | 2302 |
| constant-only writes before fold | 1339 |
| constant-only writes after fold  | 1339 |
| byte-stores coalesced | 110 |
| stmts killed by DCE | 778 |
| CSE duplicate RHS avoided | 51 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.54 |

## Final register state (meta.final_regs)

```
   rax = 0x208b52c096802a84
   rcx = 0x4d
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x208b52c096803e90
```

## CSE common sub-expressions

```
    t1 = (v2839 * v2792)
    t2 = (v2846 - v2850)
    t3 = (v5182 ^ v5178)
    t4 = (v5184 * v5178)
    t5 = (v5195 >> 0x3c)
    t6 = (v5204 >> 0x20)
    t7 = (v5206 >> (zext<64>(extract<7:0>(v5197)) & 0x3f))
    t8 = (v5222 ^ v5220)
    t9 = (v5226 * v5220)
   t10 = (v5237 >> 0x3c)
   t11 = (v5246 >> 0x20)
   t12 = (v5248 >> (zext<64>(extract<7:0>(v5239)) & 0x3f))
   t13 = (v5213 ^ v5191)
   t14 = (v5262 * v5178)
   t15 = (v5255 ^ v5233)
   t16 = (v5273 * v5220)
   t17 = (v5280 ^ v5269)
   t18 = (v5291 + v5284)
   t19 = (v5303 ^ v5301)
   t20 = (v5305 * v5301)
   t21 = (v5316 >> 0x3c)
   t22 = (v5325 >> 0x20)
   t23 = (v5327 >> (zext<64>(extract<7:0>(v5318)) & 0x3f))
   t24 = (v5334 ^ v5312)
   t25 = (v5341 * v5301)
   t26 = (v5348 ^ v5269)
   t27 = (v5359 ^ v5352)
   t28 = (v5370 ^ v5368)
   t29 = (v5372 * v5368)
   t30 = (v5383 >> 0x3c)
   t31 = (v5392 >> 0x20)
   t32 = (v5394 >> (zext<64>(extract<7:0>(v5385)) & 0x3f))
   t33 = (v5401 ^ v5379)
   t34 = (v5408 * v5368)
   t35 = (v5415 ^ v5269)
   t36 = (v5426 ^ v5419)
   t37 = (v5428 | v5361)
   t38 = concat(0x0, ((v5447 == 1) ? 0x1 : 0x0))
   t39 = (v5474 ^ v5472)
   t40 = (v5476 * v5472)
   t41 = (v5487 >> 0x3c)
   t42 = (v5496 >> 0x20)
   t43 = (v5498 >> (zext<64>(extract<7:0>(v5489)) & 0x3f))
   t44 = (v5505 ^ v5483)
   t45 = (v5527 * v5472)
   t46 = (v5534 ^ v5269)
   t47 = concat(0x0, ((v5553 == 1) ? 0x1 : 0x0))
   t48 = zext<?>(v5559)
   t49 = (v5560 * v5293)
   t50 = (v5782 - v5567)
   t51 = (v5795 + 0x735b6)
   t52 = (v5811 + v5567)
   t53 = (v6017 - v6009)
   t54 = (v6027 + v6019)
   t55 = (v6045 ^ v6041)
   t56 = (v6047 * v6041)
   t57 = (v6058 >> 0x3c)
   t58 = (v6067 >> 0x20)
   t59 = (v6069 >> (zext<64>(extract<7:0>(v6060)) & 0x3f))
   t60 = (v6076 ^ v6054)
   t61 = (v6091 * v6041)
   t62 = (v6104 ^ v6102)
   t63 = (v6106 * v6102)
   t64 = (v6117 >> 0x3c)
   t65 = (v6126 >> 0x20)
   t66 = (v6128 >> (zext<64>(extract<7:0>(v6119)) & 0x3f))
   t67 = (v6135 ^ v6113)
   t68 = (v6142 * v6102)
   t69 = (v6149 ^ v6098)
   t70 = (v6160 ^ v6153)
   t71 = (v6171 ^ v6169)
   t72 = (v6173 * v6169)
   t73 = (v6184 >> 0x3c)
   t74 = (v6193 >> 0x20)
   t75 = (v6195 >> (zext<64>(extract<7:0>(v6186)) & 0x3f))
   t76 = (v6202 ^ v6180)
   t77 = (v6209 * v6169)
   t78 = (v6216 ^ v6098)
   t79 = (v6229 ^ v6227)
   t80 = (v6231 * v6227)
   t81 = (v6242 >> 0x3c)
   t82 = (v6251 >> 0x20)
   t83 = (v6253 >> (zext<64>(extract<7:0>(v6244)) & 0x3f))
   t84 = (v6267 ^ v6220)
   t85 = (v6269 | v6162)
   t86 = (v6260 ^ v6238)
   t87 = (v6283 * v6227)
   t88 = (v6290 ^ v6098)
   t89 = (v6301 ^ v6294)
   t90 = (v6323 - v6083)
   t91 = (v6303 | v6276)
   t92 = concat(0x0, ((v6355 == 1) ? 0x1 : 0x0))
   t93 = zext<?>(v6361)
   t94 = (v6371 ^ v6369)
   t95 = (v6373 * v6369)
   t96 = (v6384 >> 0x3c)
   t97 = (v6393 >> 0x20)
   t98 = (v6395 >> (zext<64>(extract<7:0>(v6386)) & 0x3f))
   t99 = (v6402 ^ v6380)
  t100 = (v6409 * v6369)
  t101 = (v6416 ^ v6098)
  t102 = (v6438 - v6083)
  t103 = (v6440 - v6346)
  t104 = (v6456 + v6448)
  t105 = (v6458 * v6362)
  t106 = (v6083 + v6346)
  t107 = (v6842 + v6751)
  t108 = (v6852 - v6844)
  t109 = (v6835 - v6844)
  t110 = (v6893 + v6885)
  t111 = (v6083 + v3082)
  t112 = (v6903 + v6346)
  t113 = (v6911 + v6751)
  t114 = (v6935 + v6927)
  t115 = (v7008 - v7125)
  t116 = (v7168 * v7161)
  t117 = (v7149 + v7170)
  t118 = (v7151 - v7170)
  t119 = (v7241 - v7239)
  t120 = -(v7239)
  t121 = (v7239 + v7296)
  t122 = (v7312 - v7296)
  t123 = (v7314 * v7161)
  t124 = (v7304 + v7322)
  t125 = (v7322 + v7296)
  t126 = -(v7334)
  t127 = (v7388 - v7379)
  t128 = (v7400 & v7398)
  t129 = (v7409 & v7398)
  t130 = (v7427 >> 0x25)
  t131 = zext<?>(v7438)
  t132 = zext<?>(v7454)
  t133 = (v7398 & v7390)
  t134 = zext<?>(v7478)
  t135 = (v7479 << 0x25)
  t136 = (v7487 | v7463)
  t137 = (v7501 - v7494)
  t138 = -(v7494)
  t139 = (v7503 - v7547)
  t140 = (v7555 * v7161)
  t141 = (v7527 + v7543)
  t142 = (v7567 + v7563)
  t143 = (v7581 & v7579)
  t144 = (v7386 & v7579)
  t145 = (v7377 >> 0x28)
  t146 = zext<?>(v7613)
  t147 = zext<?>(v7629)
  t148 = (v7390 & v7579)
  t149 = zext<?>(v7653)
  t150 = (v7638 - v7527)
  t151 = (v7654 << 0x28)
  t152 = (v7662 + v7670)
  t153 = (v7677 - v7543)
  t154 = (v7685 - v7577)
  t155 = (v7752 * v7744)
  t156 = (v7802 + v7750)
  t157 = -(v7806)
  t158 = (v7992 * v7161)
  t159 = (v8090 * v6362)
  t160 = (v8080 - v8098)
  t161 = (v8110 + v8102)
  t162 = (v8134 + v8126)
  t163 = -(v8020)
  t164 = (v8169 * v8171)
  t165 = (v8202 * v8200)
  t166 = (v8265 + v6420)
  t167 = (v8313 + v8311)
  t168 = (v8315 * v6362)
  t169 = (v8345 - v8323)
  t170 = (v8361 + v8353)
  t171 = (v8375 + v8323)
  t172 = (v8391 + v8383)
  t173 = (v8329 + v5567)
  t174 = (v8455 + v8098)
  t175 = (v8479 + v6949)
  t176 = (v8495 + v8487)
  t177 = extract<63:56>(v2048)
  t178 = extract<55:48>(v2048)
  t179 = extract<47:40>(v2048)
  t180 = extract<39:32>(v2048)
  t181 = extract<31:24>(v2048)
  t182 = extract<23:16>(v2048)
  t183 = extract<15:8>(v2048)
  t184 = extract<63:56>(v2050)
  t185 = extract<55:48>(v2050)
  t186 = extract<47:40>(v2050)
  t187 = extract<39:32>(v2050)
  t188 = extract<31:24>(v2050)
  t189 = extract<23:16>(v2050)
  t190 = extract<15:8>(v2050)
  t191 = extract<63:56>(v2054)
  t192 = extract<55:48>(v2054)
  t193 = extract<47:40>(v2054)
  t194 = extract<39:32>(v2054)
  t195 = extract<31:24>(v2054)
  t196 = extract<23:16>(v2054)
  t197 = extract<15:8>(v2054)
  t198 = extract<63:56>(v2058)
  t199 = extract<55:48>(v2058)
  t200 = extract<47:40>(v2058)
  t201 = extract<39:32>(v2058)
  t202 = extract<31:24>(v2058)
  t203 = extract<23:16>(v2058)
  t204 = extract<15:8>(v2058)
  t205 = extract<63:56>(v2056)
  t206 = extract<55:48>(v2056)
  t207 = extract<47:40>(v2056)
  t208 = extract<39:32>(v2056)
  t209 = extract<31:24>(v2056)
  t210 = extract<23:16>(v2056)
  t211 = extract<15:8>(v2056)
  t212 = extract<63:56>(v2051)
  t213 = extract<55:48>(v2051)
  t214 = extract<47:40>(v2051)
  t215 = extract<39:32>(v2051)
  t216 = extract<31:24>(v2051)
  t217 = extract<23:16>(v2051)
  t218 = extract<15:8>(v2051)
  t219 = extract<63:56>(v2053)
  t220 = extract<55:48>(v2053)
  t221 = extract<47:40>(v2053)
  t222 = extract<39:32>(v2053)
  t223 = extract<31:24>(v2053)
  t224 = extract<23:16>(v2053)
  t225 = extract<15:8>(v2053)
  t226 = extract<63:56>(v2055)
  t227 = extract<55:48>(v2055)
  t228 = extract<47:40>(v2055)
  t229 = extract<39:32>(v2055)
  t230 = extract<31:24>(v2055)
  t231 = extract<23:16>(v2055)
  t232 = extract<15:8>(v2055)
  t233 = extract<63:56>(v2057)
  t234 = extract<55:48>(v2057)
  t235 = extract<47:40>(v2057)
  t236 = extract<39:32>(v2057)
  t237 = extract<31:24>(v2057)
  t238 = extract<23:16>(v2057)
  t239 = extract<15:8>(v2057)
  t240 = extract<63:56>(v2403)
  t241 = extract<55:48>(v2403)
  t242 = extract<47:40>(v2403)
  t243 = extract<39:32>(v2403)
  t244 = extract<31:24>(v2403)
  t245 = extract<23:16>(v2403)
  t246 = extract<15:8>(v2403)
  t247 = extract<63:56>(v2059)
  t248 = extract<55:48>(v2059)
  t249 = extract<47:40>(v2059)
  t250 = extract<39:32>(v2059)
  t251 = extract<31:24>(v2059)
  t252 = extract<23:16>(v2059)
  t253 = extract<15:8>(v2059)
  t254 = extract<63:56>(v2049)
  t255 = extract<55:48>(v2049)
  t256 = extract<47:40>(v2049)
  t257 = extract<39:32>(v2049)
  t258 = extract<31:24>(v2049)
  t259 = extract<23:16>(v2049)
  t260 = extract<15:8>(v2049)
  t261 = extract<63:56>(v2792)
  t262 = extract<55:48>(v2792)
  t263 = extract<47:40>(v2792)
  t264 = extract<39:32>(v2792)
  t265 = extract<31:24>(v2792)
  t266 = extract<23:16>(v2792)
  t267 = extract<15:8>(v2792)
  t268 = extract<63:56>(v3095)
  t269 = extract<55:48>(v3095)
  t270 = extract<47:40>(v3095)
  t271 = extract<39:32>(v3095)
  t272 = extract<31:24>(v3095)
  t273 = extract<23:16>(v3095)
  t274 = extract<15:8>(v3095)
  t275 = extract<63:56>(v3108)
  t276 = extract<55:48>(v3108)
  t277 = extract<47:40>(v3108)
  t278 = extract<39:32>(v3108)
  t279 = extract<31:24>(v3108)
  t280 = extract<23:16>(v3108)
  t281 = extract<15:8>(v3108)
  t282 = extract<63:56>(v3121)
  t283 = extract<55:48>(v3121)
  t284 = extract<47:40>(v3121)
  t285 = extract<39:32>(v3121)
  t286 = extract<31:24>(v3121)
  t287 = extract<23:16>(v3121)
  t288 = extract<15:8>(v3121)
  t289 = extract<63:56>(v3134)
  t290 = extract<55:48>(v3134)
  t291 = extract<47:40>(v3134)
  t292 = extract<39:32>(v3134)
  t293 = extract<31:24>(v3134)
  t294 = extract<23:16>(v3134)
  t295 = extract<15:8>(v3134)
  t296 = extract<63:56>(v3160)
  t297 = extract<55:48>(v3160)
  t298 = extract<47:40>(v3160)
  t299 = extract<39:32>(v3160)
  t300 = extract<31:24>(v3160)
  t301 = extract<23:16>(v3160)
  t302 = extract<15:8>(v3160)
  t303 = extract<63:56>(v3175)
  t304 = extract<55:48>(v3175)
  t305 = extract<47:40>(v3175)
  t306 = extract<39:32>(v3175)
  t307 = extract<31:24>(v3175)
  t308 = extract<23:16>(v3175)
  t309 = extract<15:8>(v3175)
  t310 = extract<63:56>(v3188)
  t311 = extract<55:48>(v3188)
  t312 = extract<47:40>(v3188)
  t313 = extract<39:32>(v3188)
  t314 = extract<31:24>(v3188)
  t315 = extract<23:16>(v3188)
  t316 = extract<15:8>(v3188)
  t317 = extract<63:56>(v3201)
  t318 = extract<55:48>(v3201)
  t319 = extract<47:40>(v3201)
  t320 = extract<39:32>(v3201)
  t321 = extract<31:24>(v3201)
  t322 = extract<23:16>(v3201)
  t323 = extract<15:8>(v3201)
  t324 = (v5538 - v5545)
  t325 = (extract<31:0>(v5557) & extract<31:0>(v5470))
  t326 = extract<63:56>(v5567)
  t327 = extract<55:48>(v5567)
  t328 = extract<47:40>(v5567)
  t329 = extract<39:32>(v5567)
  t330 = extract<31:24>(v5567)
  t331 = extract<23:16>(v5567)
  t332 = extract<15:8>(v5567)
  t333 = (extract<31:0>(v6359) & 0x1)
  t334 = extract<63:56>(v6420)
  t335 = extract<55:48>(v6420)
  t336 = extract<47:40>(v6420)
  t337 = extract<39:32>(v6420)
  t338 = extract<31:24>(v6420)
  t339 = extract<23:16>(v6420)
  t340 = extract<15:8>(v6420)
  t341 = extract<63:56>(v6362)
  t342 = extract<55:48>(v6362)
  t343 = extract<47:40>(v6362)
  t344 = extract<39:32>(v6362)
  t345 = extract<31:24>(v6361)
  t346 = extract<23:16>(v6361)
  t347 = extract<15:8>(v6361)
  t348 = extract<63:56>(v6949)
  t349 = extract<55:48>(v6949)
  t350 = extract<47:40>(v6949)
  t351 = extract<39:32>(v6949)
  t352 = extract<31:24>(v6949)
  t353 = extract<23:16>(v6949)
  t354 = extract<15:8>(v6949)
  t355 = extract<63:56>(v6957)
  t356 = extract<55:48>(v6957)
  t357 = extract<47:40>(v6957)
  t358 = extract<39:32>(v6957)
  t359 = extract<31:24>(v6957)
  t360 = extract<23:16>(v6957)
  t361 = extract<15:8>(v6957)
  t362 = extract<63:56>(v7207)
  t363 = extract<55:48>(v7207)
  t364 = extract<47:40>(v7207)
  t365 = extract<39:32>(v7207)
  t366 = extract<31:24>(v7207)
  t367 = extract<23:16>(v7207)
  t368 = extract<15:8>(v7207)
  t369 = extract<63:56>(v7354)
  t370 = extract<55:48>(v7354)
  t371 = extract<47:40>(v7354)
  t372 = extract<39:32>(v7354)
  t373 = extract<31:24>(v7354)
  t374 = extract<23:16>(v7354)
  t375 = extract<15:8>(v7354)
  t376 = extract<31:0>(v7429)
  t377 = (v7411 - v7402)
  t378 = (extract<31:0>(v7429) + zext<?>(v7448))
  t379 = (v7411 - v7463)
  t380 = (v7454 - (v7438 + zext<?>(v7472)))
  t381 = extract<31:0>(v7597)
  t382 = (v7590 - v7638)
  t383 = (v7629 - (v7613 + zext<?>(v7647)))
  t384 = extract<63:56>(v7707)
  t385 = extract<55:48>(v7707)
  t386 = extract<47:40>(v7707)
  t387 = extract<39:32>(v7707)
  t388 = extract<31:24>(v7707)
  t389 = extract<23:16>(v7707)
  t390 = extract<15:8>(v7707)
  t391 = extract<63:56>(v7923)
  t392 = extract<55:48>(v7923)
  t393 = extract<47:40>(v7923)
  t394 = extract<39:32>(v7923)
  t395 = extract<31:24>(v7923)
  t396 = extract<23:16>(v7923)
  t397 = extract<15:8>(v7923)
  t398 = extract<63:56>(v8181)
  t399 = extract<55:48>(v8181)
  t400 = extract<47:40>(v8181)
  t401 = extract<39:32>(v8181)
  t402 = extract<31:24>(v8181)
  t403 = extract<23:16>(v8181)
  t404 = extract<15:8>(v8181)
  t405 = extract<63:56>(v8212)
  t406 = extract<55:48>(v8212)
  t407 = extract<47:40>(v8212)
  t408 = extract<39:32>(v8212)
  t409 = extract<31:24>(v8212)
  t410 = extract<23:16>(v8212)
  t411 = extract<15:8>(v8212)
  t412 = extract<63:56>(v8231)
  t413 = extract<55:48>(v8231)
  t414 = extract<47:40>(v8231)
  t415 = extract<39:32>(v8231)
  t416 = extract<31:24>(v8231)
  t417 = extract<23:16>(v8231)
  t418 = extract<15:8>(v8231)
  t419 = extract<63:56>(v8401)
  t420 = extract<55:48>(v8401)
  t421 = extract<47:40>(v8401)
  t422 = extract<39:32>(v8401)
  t423 = extract<31:24>(v8401)
  t424 = extract<23:16>(v8401)
  t425 = extract<15:8>(v8401)
  t426 = extract<63:56>(v8420)
  t427 = extract<55:48>(v8420)
  t428 = extract<47:40>(v8420)
  t429 = extract<39:32>(v8420)
  t430 = extract<31:24>(v8420)
  t431 = extract<23:16>(v8420)
  t432 = extract<15:8>(v8420)
  t433 = extract<7:0>(v8565)
  t434 = (0x2 * extract<7:0>(v8565))
  t435 = (0x3 * extract<7:0>(v8565))
  t436 = (0x4 * extract<7:0>(v8565))
  t437 = (0x5 * extract<7:0>(v8565))
  t438 = (0x6 * extract<7:0>(v8565))
  t439 = (0x7 * extract<7:0>(v8565))
  t440 = (0x8 * extract<7:0>(v8565))
  t441 = (0x9 * extract<7:0>(v8565))
  t442 = (0xa * extract<7:0>(v8565))
  t443 = (0xb * extract<7:0>(v8565))
  t444 = (0xc * extract<7:0>(v8565))
  t445 = (0xd * extract<7:0>(v8565))
  t446 = (0xe * extract<7:0>(v8565))
  t447 = (0xf * extract<7:0>(v8565))
  t448 = (0x10 * extract<7:0>(v8565))
  t449 = (0x11 * extract<7:0>(v8565))
  t450 = (0x12 * extract<7:0>(v8565))
  t451 = (0x13 * extract<7:0>(v8565))
  t452 = (0x14 * extract<7:0>(v8565))
  t453 = (0x15 * extract<7:0>(v8565))
  t454 = (0x16 * extract<7:0>(v8565))
  t455 = (0x17 * extract<7:0>(v8565))
  t456 = (0x18 * extract<7:0>(v8565))
  t457 = (0x19 * extract<7:0>(v8565))
  t458 = (0x1a * extract<7:0>(v8565))
  t459 = (0x1b * extract<7:0>(v8565))
  t460 = (0x1c * extract<7:0>(v8565))
  t461 = (0x1d * extract<7:0>(v8565))
  t462 = (0x1e * extract<7:0>(v8565))
  t463 = (0x1f * extract<7:0>(v8565))
  t464 = (0x20 * extract<7:0>(v8565))
  t465 = (0x21 * extract<7:0>(v8565))
  t466 = (0x22 * extract<7:0>(v8565))
  t467 = (0x23 * extract<7:0>(v8565))
  t468 = (0x24 * extract<7:0>(v8565))
  t469 = (0x25 * extract<7:0>(v8565))
  t470 = (0x26 * extract<7:0>(v8565))
  t471 = (0x27 * extract<7:0>(v8565))
  t472 = (0x28 * extract<7:0>(v8565))
  t473 = (0x29 * extract<7:0>(v8565))
  t474 = (0x2a * extract<7:0>(v8565))
  t475 = (0x2b * extract<7:0>(v8565))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x142134e80: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1423b934b: mov rbp, rsp
    rbp = v2770;

    // 0x1423b9355: mov rcx, qword ptr [r12 + 0x158]
    rcx = v2059;

    // 0x1423b9364: mov rdx, qword ptr [r12 + 0x198]
    rdx = v2731;

    // 0x1423b9390: imul rax, rcx
    rax = t1;

    // 0x1423b939b: sub rax, r8
    rax = t2;

    // 0x1423b93af: mov rbx, rcx
    rbx = v2866;

    // 0x1423b93e3: mov rdi, rsi
    rdi = v2933;

    // 0x1423b942c: mov rdx, qword ptr [r12 + 0xc0]
    rdx = v2390;

    // 0x1423b943b: mov r11, rdx
    r11 = v3028;

    // 0x1423b9459: mov rcx, qword ptr [r12]
    rcx = v2710;

    // 0x1423b9464: mov rcx, qword ptr [r12 + 8]
    rcx = v2048;

    // 0x1423b946d: mov rcx, qword ptr [r12 + 0x30]
    rcx = v2050;

    // 0x1423b9479: mov rcx, qword ptr [r12 + 0x50]
    rcx = v2054;

    // 0x1423b9482: mov rcx, qword ptr [r12 + 0x88]
    rcx = v2058;

    // 0x1423b9491: mov rcx, qword ptr [r12 + 0xa8]
    rcx = v2315;

    // 0x1423b949d: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v2051;

    // 0x1423b94ac: mov r9, qword ptr [r12 + 0xf0]
    r9 = v2406;

    // 0x1423b94b4: mov rcx, qword ptr [r12 + 0x120]
    rcx = v2057;

    // 0x1423b94c3: mov rcx, qword ptr [r12 + 0x150]
    rcx = v2403;

    // 0x1423b94d2: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2049;

    // 0x1423b94e5: or rsi, rdi
    rsi = v2935;

    // 0x1423b950e: imul rax, rsi
    rax = v3285;

    // 0x1423b951d: mov rsi, r9
    rsi = v3173;

    // 0x1423b9520: mov rax, r9
    rax = v3173;

    // 0x1423b953d: mov r10, r9
    r10 = v3173;

    // 0x1423b95b8: mov rcx, rsi
    rcx = v3327;

    // 0x1423b9666: mov rdx, rcx
    rdx = v3874;

    // 0x1423b9669: mov rsi, rcx
    rsi = v3874;

    // 0x1423b966c: xor rdx, rax
    rdx = v3882;

    // 0x1423b9673: mov rcx, rdx
    rcx = v3895;

    // 0x1423b967a: mov rdi, rdx
    rdi = v3895;

    // 0x1423b968b: mov r8, rdi
    r8 = v3931;

    // 0x1423b9698: mov rdx, rsi
    rdx = v3886;

    // 0x1423b969b: mov rdi, rsi
    rdi = v3886;

    // 0x1423b969e: xor rdx, rax
    rdx = v3937;

    // 0x1423b96a5: mov rcx, rdx
    rcx = v3950;

    // 0x1423b96ac: mov rsi, rdx
    rsi = v3950;

    // 0x1423b96c0: mov r9, r8
    r9 = v3935;

    // 0x1423b96da: mov rsi, rdi
    rsi = v3941;

    // 0x1423b96dd: mov r8, rdi
    r8 = v3941;

    // 0x1423b96e7: xor rsi, rax
    rsi = v4008;

    // 0x1423b96ee: mov rcx, rsi
    rcx = v4032;

    // 0x1423b96f5: mov rdi, rsi
    rdi = v4032;

    // 0x1423b971f: or rcx, rdx
    rcx = v4001;

    // 0x1423b972f: mov rsi, r8
    rsi = v4012;

    // 0x1423b9732: xor rsi, rdx
    rsi = v4115;

    // 0x1423b9739: mov rcx, rsi
    rcx = v4126;

    // 0x1423b9740: mov rdi, rsi
    rdi = v4126;

    // 0x1423b976b: mov rax, qword ptr [rbp - 0x18]
    rax = v3063;

    // 0x1423b976f: imul rax, rcx
    rax = v4194;

    // 0x1423b9773: mov r9, rcx
    r9 = v4187;

    // 0x1423b9776: mov rbx, qword ptr [rbp - 0x10]
    rbx = v3308;

    // 0x1423b977a: mov rcx, qword ptr [rbp - 0x50]
    rcx = v3266;

    // 0x1423b9781: mov rdx, qword ptr [rbp - 0x58]
    rdx = v3293;

    // 0x1423b978b: mov rsi, qword ptr [rbp - 0x98]
    rsi = v3028;

    // 0x1423b9792: mov rax, qword ptr [rbp - 8]
    rax = v2866;

    // 0x1423b979c: mov r10, qword ptr [rbp - 0x30]
    r10 = v2824;

    // 0x1423b97a4: add rax, rcx
    rax = v4244;

    // 0x1423b97b5: mov r8, qword ptr [rbp - 0x80]
    r8 = v2805;

    // 0x1423b97c9: mov rcx, qword ptr [rbp - 0x60]
    rcx = v3245;

    // 0x1423b97d0: imul rcx, qword ptr [rbp - 0x68]
    rcx = v4300;

    // 0x1423b97d5: mov r11, rcx
    r11 = v4308;

    // 0x1423b97f9: imul rdx, r9
    rdx = v4333;

    // 0x1423b9811: add rdi, rax
    rdi = v4388;

    // 0x1423b9821: mov rbx, qword ptr [rbp - 0x48]
    rbx = v3147;

    // 0x1423b982f: mov rcx, r11
    rcx = v4427;

    // 0x1423b9842: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v2903;

    // 0x1423b9849: or rcx, r10
    rcx = v4252;

    // 0x1423b9850: add r14, rax
    r14 = v4419;

    // 0x1423b9871: mov rax, rbx
    rax = v4417;

    // 0x1423b98a4: imul rdx, qword ptr [rbp - 0x28]
    rdx = v4529;

    // 0x1423b98d0: mov rdx, rbx
    rdx = v4417;

    // 0x1423b98e6: mov rbx, qword ptr [rbp - 0x20]
    rbx = v2933;

    // 0x1423b98ea: imul rax, rbx
    rax = v4576;

    // 0x1423b98ee: mov rdx, r11
    rdx = v4558;

    // 0x1423b98fe: imul rcx, r9
    rcx = v4615;

    // 0x1423b9905: mov rcx, qword ptr [rbp - 0x88]
    rcx = v3173;

    // 0x1423b990c: mov rax, rcx
    rax = v4678;

    // 0x1423b993c: add rcx, rdx
    rcx = v4691;

    // 0x1423b997b: mov r11, rcx
    r11 = v4710;

    // 0x1423b9982: mov r10, rcx
    r10 = v4710;

    // 0x1423b99c6: mov r12, rcx
    r12 = v4710;

    // 0x1423b9a29: mov rcx, qword ptr [rbp - 0x98]
    rcx = v3028;

    // 0x1423b9a33: mov rdx, r8
    rdx = v5059;

    // 0x1423b9a50: mov r15, qword ptr [rbp - 0x80]
    r15 = v2805;

    // 0x1423b9a5a: imul rsi, rbx
    rsi = v5099;

    // 0x1423b9a83: add rax, r8
    rax = v5158;

    // 0x1423b9a90: mov r11, qword ptr [rbp - 0xa0]
    r11 = v3201;

    // 0x1423b9a97: mov r8, r11
    r8 = v5180;

    // 0x1423b9a9a: xor r8, rdx
    r8 = t3;

    // 0x1423b9a9d: imul r8, rdx
    r8 = t4;

    // 0x1423b9aa1: mov rcx, r8
    rcx = v5191;

    // 0x1423b9aa4: shr rcx, 0x3c
    rcx = t5;

    // 0x1423b9aa8: mov rsi, r8
    rsi = v5191;

    // 0x1423b9aab: shr rsi, 0x20
    rsi = t6;

    // 0x1423b9aaf: shr rsi, cl
    rsi = t7;

    // 0x1423b9abc: mov r10, r11
    r10 = v5180;

    // 0x1423b9abf: mov rbx, r11
    rbx = v5180;

    // 0x1423b9ac2: xor r10, r9
    r10 = t8;

    // 0x1423b9ac5: imul r10, r9
    r10 = t9;

    // 0x1423b9ac9: mov rcx, r10
    rcx = v5233;

    // 0x1423b9acc: shr rcx, 0x3c
    rcx = t10;

    // 0x1423b9ad0: mov r11, r10
    r11 = v5233;

    // 0x1423b9ad3: shr r11, 0x20
    r11 = t11;

    // 0x1423b9ad7: shr r11, cl
    r11 = t12;

    // 0x1423b9ada: xor rsi, r8
    rsi = t13;

    // 0x1423b9add: imul rsi, rdx
    rsi = t14;

    // 0x1423b9ae1: xor r11, r10
    r11 = t15;

    // 0x1423b9ae4: imul r11, r9
    r11 = t16;

    // 0x1423b9ae8: xor r11, rsi
    r11 = t17;

    // 0x1423b9af5: add r8, r11
    r8 = t18;

    // 0x1423b9b02: mov r9, rbx
    r9 = v5224;

    // 0x1423b9b05: xor r9, rdx
    r9 = t19;

    // 0x1423b9b08: imul r9, rdx
    r9 = t20;

    // 0x1423b9b0c: mov rcx, r9
    rcx = v5312;

    // 0x1423b9b0f: shr rcx, 0x3c
    rcx = t21;

    // 0x1423b9b13: mov r10, r9
    r10 = v5312;

    // 0x1423b9b16: shr r10, 0x20
    r10 = t22;

    // 0x1423b9b1a: shr r10, cl
    r10 = t23;

    // 0x1423b9b1d: xor r10, r9
    r10 = t24;

    // 0x1423b9b20: imul r10, rdx
    r10 = t25;

    // 0x1423b9b24: xor r10, rsi
    r10 = t26;

    // 0x1423b9b31: xor r9, r10
    r9 = t27;

    // 0x1423b9b3e: mov r10, rbx
    r10 = v5224;

    // 0x1423b9b41: xor r10, rdx
    r10 = t28;

    // 0x1423b9b44: imul r10, rdx
    r10 = t29;

    // 0x1423b9b48: mov rcx, r10
    rcx = v5379;

    // 0x1423b9b4b: shr rcx, 0x3c
    rcx = t30;

    // 0x1423b9b4f: mov r11, r10
    r11 = v5379;

    // 0x1423b9b52: shr r11, 0x20
    r11 = t31;

    // 0x1423b9b56: shr r11, cl
    r11 = t32;

    // 0x1423b9b59: xor r11, r10
    r11 = t33;

    // 0x1423b9b5c: imul r11, rdx
    r11 = t34;

    // 0x1423b9b60: xor r11, rsi
    r11 = t35;

    // 0x1423b9b6d: xor rcx, r11
    rcx = t36;

    // 0x1423b9b72: or rcx, r9
    rcx = t37;

    // 0x1423b9b7f: mov r9, qword ptr [rbp - 8]
    r9 = v4258;

    // 0x1423b9b99: sete dl
    rdx = t38;

    // 0x1423b9ba6: mov r10, rbx
    r10 = v5224;

    // 0x1423b9ba9: xor r10, rdi
    r10 = t39;

    // 0x1423b9bac: imul r10, rdi
    r10 = t40;

    // 0x1423b9bb0: mov rcx, r10
    rcx = v5483;

    // 0x1423b9bb3: shr rcx, 0x3c
    rcx = t41;

    // 0x1423b9bb7: mov r11, r10
    r11 = v5483;

    // 0x1423b9bba: shr r11, 0x20
    r11 = t42;

    // 0x1423b9bbe: shr r11, cl
    r11 = t43;

    // 0x1423b9bcb: mov r9, qword ptr [rbp - 0x40]
    r9 = v4481;

    // 0x1423b9bd3: xor r11, r10
    r11 = t44;

    // 0x1423b9bd6: imul r11, rdi
    r11 = t45;

    // 0x1423b9bda: xor r11, rsi
    r11 = t46;

    // 0x1423b9bf0: sete r14b
    r14 = t47;

    // 0x1423b9bf4: and r14d, edx
    r14 = t48;

    // 0x1423b9bf7: imul r14, r8
    r14 = t49;

    // 0x1423b9c05: mov r9, qword ptr [rbp - 0x88]
    r9 = v3173;

    // 0x1423b9c0c: mov rdi, r9
    rdi = v5573;

    // 0x1423b9c0f: xor rdi, rdx
    rdi = v5571;

    // 0x1423b9c16: mov rcx, rdi
    rcx = v5584;

    // 0x1423b9c1d: mov rsi, rdi
    rsi = v5584;

    // 0x1423b9c34: mov r10, r9
    r10 = v5573;

    // 0x1423b9c37: xor r10, r8
    r10 = v5620;

    // 0x1423b9c3e: mov rcx, r10
    rcx = v5631;

    // 0x1423b9c45: mov rdi, r10
    rdi = v5631;

    // 0x1423b9c67: mov r8, r9
    r8 = v5573;

    // 0x1423b9c6a: mov rbx, r9
    rbx = v5573;

    // 0x1423b9c6d: xor r8, rdx
    r8 = v5682;

    // 0x1423b9c74: mov rcx, r8
    rcx = v5695;

    // 0x1423b9c7b: mov r10, r8
    r10 = v5695;

    // 0x1423b9cac: mov r9, qword ptr [rbp - 0x28]
    r9 = v2965;

    // 0x1423b9cc5: sub r10, r14
    r10 = t50;

    // 0x1423b9cc8: add r10, 0x735b6
    r10 = t51;

    // 0x1423b9ccf: imul r10, rsi
    r10 = v5803;

    // 0x1423b9ce3: mov r11, rbx
    r11 = v5686;

    // 0x1423b9ce6: mov rsi, rbx
    rsi = v5686;

    // 0x1423b9ce9: xor r11, r8
    r11 = v5824;

    // 0x1423b9cf0: mov rcx, r11
    rcx = v5837;

    // 0x1423b9cf7: mov rbx, r11
    rbx = v5837;

    // 0x1423b9d01: mov rcx, qword ptr [rbp - 0x18]
    rcx = v4639;

    // 0x1423b9d05: mov r13, qword ptr [rbp - 0x10]
    r13 = v4718;

    // 0x1423b9d15: mov rcx, r9
    rcx = v5762;

    // 0x1423b9d45: xor rsi, rax
    rsi = v5942;

    // 0x1423b9d4c: mov rcx, rsi
    rcx = v5951;

    // 0x1423b9d53: mov r9, rsi
    r9 = v5951;

    // 0x1423b9d6b: add r10, r14
    r10 = t52;

    // 0x1423b9d6e: mov rcx, r9
    rcx = v5991;

    // 0x1423b9d71: sub rcx, r10
    rcx = t53;

    // 0x1423b9d7e: add rsi, rcx
    rsi = t54;

    // 0x1423b9d8f: mov r9, qword ptr [rbp - 0x70]
    r9 = v3121;

    // 0x1423b9d93: mov rdi, r9
    rdi = v6043;

    // 0x1423b9d96: xor rdi, rdx
    rdi = t55;

    // 0x1423b9d99: imul rdi, rdx
    rdi = t56;

    // 0x1423b9d9d: mov rcx, rdi
    rcx = v6054;

    // 0x1423b9da0: shr rcx, 0x3c
    rcx = t57;

    // 0x1423b9da4: mov r8, rdi
    r8 = v6054;

    // 0x1423b9da7: shr r8, 0x20
    r8 = t58;

    // 0x1423b9dab: shr r8, cl
    r8 = t59;

    // 0x1423b9dae: add rsi, r10
    rsi = v6009;

    // 0x1423b9db1: xor r8, rdi
    r8 = t60;

    // 0x1423b9db4: imul r8, rdx
    r8 = t61;

    // 0x1423b9dc2: mov rdi, r9
    rdi = v6043;

    // 0x1423b9dc5: xor rdi, rdx
    rdi = t62;

    // 0x1423b9dc8: imul rdi, rdx
    rdi = t63;

    // 0x1423b9dcc: mov rcx, rdi
    rcx = v6113;

    // 0x1423b9dcf: shr rcx, 0x3c
    rcx = t64;

    // 0x1423b9dd3: mov r10, rdi
    r10 = v6113;

    // 0x1423b9dd6: shr r10, 0x20
    r10 = t65;

    // 0x1423b9dda: shr r10, cl
    r10 = t66;

    // 0x1423b9ddd: xor r10, rdi
    r10 = t67;

    // 0x1423b9de0: imul r10, rdx
    r10 = t68;

    // 0x1423b9de4: xor r10, r8
    r10 = t69;

    // 0x1423b9df1: xor rdi, r10
    rdi = t70;

    // 0x1423b9dfe: mov r11, r9
    r11 = v6043;

    // 0x1423b9e01: xor r11, r10
    r11 = t71;

    // 0x1423b9e04: imul r11, r10
    r11 = t72;

    // 0x1423b9e08: mov rcx, r11
    rcx = v6180;

    // 0x1423b9e0b: shr rcx, 0x3c
    rcx = t73;

    // 0x1423b9e0f: mov rdx, r11
    rdx = v6180;

    // 0x1423b9e12: shr rdx, 0x20
    rdx = t74;

    // 0x1423b9e16: shr rdx, cl
    rdx = t75;

    // 0x1423b9e19: xor rdx, r11
    rdx = t76;

    // 0x1423b9e1c: imul rdx, r10
    rdx = t77;

    // 0x1423b9e20: xor rdx, r8
    rdx = t78;

    // 0x1423b9e2d: mov r11, r9
    r11 = v6043;

    // 0x1423b9e30: xor r11, r10
    r11 = t79;

    // 0x1423b9e33: imul r11, r10
    r11 = t80;

    // 0x1423b9e37: mov rcx, r11
    rcx = v6238;

    // 0x1423b9e3a: shr rcx, 0x3c
    rcx = t81;

    // 0x1423b9e3e: mov rbx, r11
    rbx = v6238;

    // 0x1423b9e41: shr rbx, 0x20
    rbx = t82;

    // 0x1423b9e45: shr rbx, cl
    rbx = t83;

    // 0x1423b9e52: xor rcx, rdx
    rcx = t84;

    // 0x1423b9e55: or rcx, rdi
    rcx = t85;

    // 0x1423b9e58: xor rbx, r11
    rbx = t86;

    // 0x1423b9e5b: imul rbx, r10
    rbx = t87;

    // 0x1423b9e5f: xor rbx, r8
    rbx = t88;

    // 0x1423b9e6c: xor rdx, rbx
    rdx = t89;

    // 0x1423b9e6f: mov rax, qword ptr [rbp - 0x20]
    rax = v2933;

    // 0x1423b9e78: mov r13, r15
    r13 = v5109;

    // 0x1423b9e85: sub r11, rsi
    r11 = t90;

    // 0x1423b9e8f: imul r11, rdi
    r11 = v6325;

    // 0x1423b9e93: or rdx, rcx
    rdx = t91;

    // 0x1423b9e9c: sete r14b
    r14 = t92;

    // 0x1423b9ea0: and r14d, eax
    r14 = t93;

    // 0x1423b9ead: mov rax, r9
    rax = v6043;

    // 0x1423b9eb0: xor rax, rdx
    rax = t94;

    // 0x1423b9eb3: imul rax, rdx
    rax = t95;

    // 0x1423b9eb7: mov rcx, rax
    rcx = v6380;

    // 0x1423b9eba: shr rcx, 0x3c
    rcx = t96;

    // 0x1423b9ebe: mov rdi, rax
    rdi = v6380;

    // 0x1423b9ec1: shr rdi, 0x20
    rdi = t97;

    // 0x1423b9ec5: shr rdi, cl
    rdi = t98;

    // 0x1423b9ec8: xor rdi, rax
    rdi = t99;

    // 0x1423b9ecb: imul rdi, rdx
    rdi = t100;

    // 0x1423b9ecf: xor rdi, r8
    rdi = t101;

    // 0x1423b9ed6: mov rcx, rdi
    rcx = v6420;

    // 0x1423b9ed9: sub rcx, rsi
    rcx = t102;

    // 0x1423b9edc: sub rcx, r11
    rcx = t103;

    // 0x1423b9ee9: add rbx, rcx
    rbx = t104;

    // 0x1423b9ef6: mov rdi, r12
    rdi = v5468;

    // 0x1423b9ef9: mov r10, r12
    r10 = v5468;

    // 0x1423b9efc: xor r10, rdx
    r10 = v6466;

    // 0x1423b9f03: mov rcx, r10
    rcx = v6479;

    // 0x1423b9f0a: mov r8, r10
    r8 = v6479;

    // 0x1423b9f11: shr r8, cl
    r8 = v6494;

    // 0x1423b9f1e: mov rax, r12
    rax = v5468;

    // 0x1423b9f21: xor rax, r15
    rax = v6508;

    // 0x1423b9f28: mov rcx, rax
    rcx = v6519;

    // 0x1423b9f2f: mov r12, rax
    r12 = v6519;

    // 0x1423b9f65: mov rdx, rdi
    rdx = v6468;

    // 0x1423b9f68: xor rdx, rax
    rdx = v6586;

    // 0x1423b9f6f: mov rcx, rdx
    rcx = v6608;

    // 0x1423b9f76: mov r15, rdx
    r15 = v6608;

    // 0x1423b9fa1: mov r15, rdi
    r15 = v6468;

    // 0x1423b9fa4: xor r15, rax
    r15 = v6664;

    // 0x1423b9fab: mov rcx, r15
    rcx = v6675;

    // 0x1423b9fb2: mov r12, r15
    r12 = v6675;

    // 0x1423b9fd6: mov r9, r14
    r9 = v6362;

    // 0x1423b9fdd: imul rbx, r14
    rbx = t105;

    // 0x1423b9fee: mov rax, qword ptr [rbp - 0x30]
    rax = v2824;

    // 0x1423b9ff5: mov rdi, qword ptr [rbp - 0x38]
    rdi = v4200;

    // 0x1423ba005: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v3941;

    // 0x1423ba00c: xor rdx, rax
    rdx = v6784;

    // 0x1423ba013: mov rcx, rdx
    rcx = v6795;

    // 0x1423ba01a: mov r10, rdx
    r10 = v6795;

    // 0x1423ba021: shr r10, cl
    r10 = v6810;

    // 0x1423ba032: lea rax, [rsi + r11]
    rax = t106;

    // 0x1423ba036: add rax, rbx
    rax = t107;

    // 0x1423ba043: sub rcx, rax
    rcx = t108;

    // 0x1423ba046: sub r10, rax
    r10 = t109;

    // 0x1423ba051: sub r10, rcx
    r10 = v6862;

    // 0x1423ba05e: add rax, r10
    rax = t110;

    // 0x1423ba061: add rsi, qword ptr [rbp - 0xc0]
    rsi = t111;

    // 0x1423ba068: add rsi, r11
    rsi = t112;

    // 0x1423ba06b: add rsi, rbx
    rsi = t113;

    // 0x1423ba06e: add rsi, rcx
    rsi = v6919;

    // 0x1423ba07b: add rcx, rsi
    rcx = t114;

    // 0x1423ba082: add rcx, rax
    rcx = v6937;

    // 0x1423ba085: mov r12, rcx
    r12 = v6949;

    // 0x1423ba08c: mov rdx, r13
    rdx = v6321;

    // 0x1423ba097: mov rbx, qword ptr [rbp - 0x48]
    rbx = v5453;

    // 0x1423ba09b: mov r10, rbx
    r10 = v6989;

    // 0x1423ba0a3: mov rsi, r13
    rsi = v6321;

    // 0x1423ba0a8: mov rdx, qword ptr [rbp - 0x78]
    rdx = v3095;

    // 0x1423ba0ac: sub rdx, r10
    rdx = v7006;

    // 0x1423ba0b9: mov r8, qword ptr [rbp - 0x90]
    r8 = v3006;

    // 0x1423ba0c0: or r8, rax
    r8 = v7018;

    // 0x1423ba0c3: or r8, qword ptr [rbp - 8]
    r8 = v5924;

    // 0x1423ba0c7: mov rax, r8
    rax = v7045;

    // 0x1423ba0ce: add r10, rax
    r10 = v7054;

    // 0x1423ba0de: sub rcx, r10
    rcx = v7068;

    // 0x1423ba0ee: mov r15, qword ptr [rbp - 0x10]
    r15 = v6333;

    // 0x1423ba0f2: imul r11, r15
    r11 = v7085;

    // 0x1423ba0fe: mov rsi, rbx
    rsi = v6989;

    // 0x1423ba104: add rax, r11
    rax = v7095;

    // 0x1423ba107: sub rdx, rax
    rdx = t115;

    // 0x1423ba10a: sub rsi, r10
    rsi = v7118;

    // 0x1423ba10d: lea rax, [r10 + r11]
    rax = v7095;

    // 0x1423ba114: mov r13, r14
    r13 = v6768;

    // 0x1423ba117: or r13, r9
    r13 = v6738;

    // 0x1423ba11a: mov rcx, rdx
    rcx = v7133;

    // 0x1423ba11d: imul rcx, r13
    rcx = t116;

    // 0x1423ba121: add rax, rcx
    rax = t117;

    // 0x1423ba124: sub rsi, rcx
    rsi = t118;

    // 0x1423ba127: mov rdx, rdi
    rdx = v6777;

    // 0x1423ba132: add rsi, rax
    rsi = v7174;

    // 0x1423ba135: mov r9, qword ptr [rbp - 0xb0]
    r9 = v2673;

    // 0x1423ba143: mov rsi, qword ptr [rbp - 0xd0]
    rsi = v3134;

    // 0x1423ba14a: mov rdi, qword ptr [rbp - 0xd8]
    rdi = v3108;

    // 0x1423ba151: sub rdi, rsi
    rdi = t119;

    // 0x1423ba154: mov rbx, r8
    rbx = v7045;

    // 0x1423ba15e: mov rax, r8
    rax = v7045;

    // 0x1423ba165: mov r11, qword ptr [rbp - 0x40]
    r11 = v4481;

    // 0x1423ba169: mov rcx, r11
    rcx = v7270;

    // 0x1423ba16c: sub rcx, rsi
    rcx = t120;

    // 0x1423ba16f: sub rcx, rax
    rcx = v7274;

    // 0x1423ba172: imul rcx, r15
    rcx = v7282;

    // 0x1423ba176: mov r14, r15
    r14 = v7093;

    // 0x1423ba179: add rcx, rax
    rcx = v7290;

    // 0x1423ba17c: add rsi, rcx
    rsi = t121;

    // 0x1423ba17f: mov rax, rdi
    rax = v7243;

    // 0x1423ba182: sub rax, rcx
    rax = t122;

    // 0x1423ba185: imul rax, r13
    rax = t123;

    // 0x1423ba189: add rsi, rax
    rsi = t124;

    // 0x1423ba18c: add rax, rcx
    rax = t125;

    // 0x1423ba18f: neg rax
    rax = t126;

    // 0x1423ba196: add rax, rsi
    rax = v7326;

    // 0x1423ba19d: mov r9, qword ptr [rbp - 0x48]
    r9 = v5453;

    // 0x1423ba1a1: mov rax, r9
    rax = v7373;

    // 0x1423ba1a4: mov r8, qword ptr [rbp - 0xe0]
    r8 = v3188;

    // 0x1423ba1ab: or rax, r8
    rax = v7377;

    // 0x1423ba1ae: lea r10, [r9 + r8]
    r10 = v7377;

    // 0x1423ba1b2: mov rcx, r10
    rcx = v7386;

    // 0x1423ba1b5: sub rcx, rax
    rcx = t127;

    // 0x1423ba1c2: mov rdi, r8
    rdi = v7377;

    // 0x1423ba1c5: and rdi, rdx
    rdi = t128;

    // 0x1423ba1c8: mov r15, r10
    r15 = v7386;

    // 0x1423ba1cb: and r15, rdx
    r15 = t129;

    // 0x1423ba1ce: mov r12, r9
    r12 = v7373;

    // 0x1423ba1d5: mov rax, r8
    rax = v7377;

    // 0x1423ba1d8: shr rax, 0x25
    rax = t130;

    // 0x1423ba1df: or esi, eax
    rsi = t131;

    // 0x1423ba1e4: adc r12d, eax
    r12 = t132;

    // 0x1423ba1e7: and rdx, rcx
    rdx = t133;

    // 0x1423ba1ed: sbb r12d, esi
    r12 = t134;

    // 0x1423ba1f0: shl r12, 0x25
    r12 = t135;

    // 0x1423ba1f4: or r12, rdx
    r12 = t136;

    // 0x1423ba1f7: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v3160;

    // 0x1423ba1fe: sub rdx, r12
    rdx = t137;

    // 0x1423ba201: mov rax, rdx
    rax = v7503;

    // 0x1423ba208: mov r15, r11
    r15 = v7270;

    // 0x1423ba20b: sub r15, r12
    r15 = t138;

    // 0x1423ba20e: add r12, rax
    r12 = v7494;

    // 0x1423ba211: sub r15, rax
    r15 = v7519;

    // 0x1423ba214: imul r15, r14
    r15 = v7535;

    // 0x1423ba218: add rax, r15
    rax = v7543;

    // 0x1423ba21b: sub rdx, rax
    rdx = t139;

    // 0x1423ba21e: imul rdx, r13
    rdx = t140;

    // 0x1423ba222: lea rax, [r12 + r15]
    rax = t141;

    // 0x1423ba226: add rax, rdx
    rax = t142;

    // 0x1423ba229: mov r11, rdx
    r11 = v7563;

    // 0x1423ba236: mov rsi, r8
    rsi = v7377;

    // 0x1423ba239: and rsi, rdx
    rsi = t143;

    // 0x1423ba23c: and r10, rdx
    r10 = t144;

    // 0x1423ba23f: shr r8, 0x28
    r8 = t145;

    // 0x1423ba24a: or edi, r8d
    rdi = t146;

    // 0x1423ba250: adc r9d, r8d
    r9 = t147;

    // 0x1423ba253: and rcx, rdx
    rcx = t148;

    // 0x1423ba259: sbb r9d, edi
    r9 = t149;

    // 0x1423ba25c: sub rcx, r12
    rcx = t150;

    // 0x1423ba25f: shl r9, 0x28
    r9 = t151;

    // 0x1423ba263: add rcx, r9
    rcx = t152;

    // 0x1423ba266: sub rcx, r15
    rcx = t153;

    // 0x1423ba269: sub rcx, r11
    rcx = t154;

    // 0x1423ba26c: mov rbx, qword ptr [rbp - 0x38]
    rbx = v6777;

    // 0x1423ba274: add rcx, rax
    rcx = v7569;

    // 0x1423ba277: mov r15, qword ptr [rbp - 0xb0]
    r15 = v2673;

    // 0x1423ba285: mov rax, qword ptr [rbp - 0xb8]
    rax = v2903;

    // 0x1423ba28c: or rax, qword ptr [rbp - 0x78]
    rax = v7018;

    // 0x1423ba290: or rax, r13
    rax = v7161;

    // 0x1423ba293: mov rdi, rax
    rdi = v7737;

    // 0x1423ba296: mov r11, qword ptr [rbp - 0x88]
    r11 = v3173;

    // 0x1423ba29d: mov rdx, r11
    rdx = v7746;

    // 0x1423ba2a0: mov r9, qword ptr [rbp - 0x68]
    r9 = v5059;

    // 0x1423ba2b1: mov r8, qword ptr [rbp - 0xa8]
    r8 = v3941;

    // 0x1423ba2b8: mov rax, r8
    rax = v7762;

    // 0x1423ba2bb: xor rax, r10
    rax = v7760;

    // 0x1423ba2c2: mov rcx, rax
    rcx = v7773;

    // 0x1423ba2c9: mov rsi, rax
    rsi = v7773;

    // 0x1423ba2d3: imul rdx, rdi
    rdx = t155;

    // 0x1423ba2d7: add rdx, r9
    rdx = t156;

    // 0x1423ba2ea: mov rsi, r8
    rsi = v7762;

    // 0x1423ba2ed: xor rsi, rax
    rsi = v7825;

    // 0x1423ba2f4: mov rcx, rsi
    rcx = v7836;

    // 0x1423ba2f7: mov rdi, rsi
    rdi = v7836;

    // 0x1423ba313: mov rax, r11
    rax = v7746;

    // 0x1423ba319: sub rax, rdx
    rax = t157;

    // 0x1423ba320: mov r8, rbx
    r8 = v7701;

    // 0x1423ba323: add rax, rdx
    rax = v7806;

    // 0x1423ba32d: mov rbx, r15
    rbx = v7715;

    // 0x1423ba330: mov r15, qword ptr [rbp - 0xa0]
    r15 = v3201;

    // 0x1423ba337: mov r9, qword ptr [rbp - 0x50]
    r9 = v6468;

    // 0x1423ba33b: sub r15, r9
    r15 = v7944;

    // 0x1423ba33e: mov rcx, qword ptr [rbp - 0x90]
    rcx = v7045;

    // 0x1423ba349: mov rax, qword ptr [rbp - 0x40]
    rax = v4481;

    // 0x1423ba34d: sub rax, r9
    rax = v7962;

    // 0x1423ba350: sub rax, rcx
    rax = v7964;

    // 0x1423ba357: add rax, rcx
    rax = v7958;

    // 0x1423ba35a: sub r15, rax
    r15 = v7948;

    // 0x1423ba35d: imul r15, r13
    r15 = t158;

    // 0x1423ba361: add r9, rax
    r9 = v7984;

    // 0x1423ba364: add r9, r15
    r9 = v8000;

    // 0x1423ba367: add r15, rax
    r15 = v8000;

    // 0x1423ba374: mov rsi, qword ptr [rbp - 0x58]
    rsi = v5764;

    // 0x1423ba378: imul rax, rsi
    rax = v8028;

    // 0x1423ba386: imul rsi, rcx
    rsi = v8036;

    // 0x1423ba397: mov r12, qword ptr [rbp - 8]
    r12 = v5924;

    // 0x1423ba39f: sub rsi, rcx
    rsi = v8038;

    // 0x1423ba3af: imul rdx, r14
    rdx = v8068;

    // 0x1423ba3c3: imul r10, qword ptr [rbp - 0x20]
    r10 = t159;

    // 0x1423ba3c8: sub rsi, r10
    rsi = t160;

    // 0x1423ba3d5: add r11, rsi
    r11 = t161;

    // 0x1423ba3d8: mov rdi, qword ptr [rbp - 0x28]
    rdi = v6768;

    // 0x1423ba3e0: sub rsi, r11
    rsi = v8102;

    // 0x1423ba3ed: add r14, rsi
    r14 = t162;

    // 0x1423ba3f0: neg r15
    r15 = t163;

    // 0x1423ba3f3: mov rsi, r8
    rsi = v7921;

    // 0x1423ba3fe: or rsi, rdi
    rsi = v8120;

    // 0x1423ba40b: mov r8, qword ptr [rbp - 0xf0]
    r8 = v3175;

    // 0x1423ba412: imul rdi, r8
    rdi = t164;

    // 0x1423ba41a: add rdi, r8
    rdi = v8171;

    // 0x1423ba424: mov rdi, qword ptr [rbp - 0xf8]
    rdi = v2792;

    // 0x1423ba435: imul r8, rdi
    r8 = t165;

    // 0x1423ba43d: add r8, rdi
    r8 = v8200;

    // 0x1423ba447: add r15, r9
    r15 = v8012;

    // 0x1423ba45f: mov r9, qword ptr [rbp - 0xc0]
    r9 = v3082;

    // 0x1423ba466: mov r13, qword ptr [rbp - 0x98]
    r13 = v3028;

    // 0x1423ba489: add r9, qword ptr [rbp - 0x70]
    r9 = t166;

    // 0x1423ba48d: sub r9, r8
    r9 = v8295;

    // 0x1423ba490: mov r15, r9
    r15 = v8303;

    // 0x1423ba49d: add r9, r15
    r9 = t167;

    // 0x1423ba4a0: imul r9, qword ptr [rbp - 0x20]
    r9 = t168;

    // 0x1423ba4b5: sub rdi, r8
    rdi = v8337;

    // 0x1423ba4b8: sub rdi, r9
    rdi = t169;

    // 0x1423ba4c5: add r12, rdi
    r12 = t170;

    // 0x1423ba4cd: add r8, rsi
    r8 = v8252;

    // 0x1423ba4d0: add r8, r9
    r8 = t171;

    // 0x1423ba4dd: add rsi, r8
    rsi = t172;

    // 0x1423ba4e0: add rsi, r12
    rsi = v8393;

    // 0x1423ba4ea: add r15, qword ptr [rbp - 0x60]
    r15 = t173;

    // 0x1423ba4f8: add rax, rcx
    rax = v8439;

    // 0x1423ba4fe: add rax, r10
    rax = t174;

    // 0x1423ba501: add rax, r11
    rax = v8463;

    // 0x1423ba504: add rax, r14
    rax = v8471;

    // 0x1423ba507: add rax, qword ptr [rbp - 0x30]
    rax = t175;

    // 0x1423ba515: add rcx, rax
    rcx = t176;

    // 0x1423ba518: mov r12, rbx
    r12 = v7942;

    // 0x1423ba522: pop rbp
    rbp = v2057;

    // 0x1404161f7: mov rsp, r12
    rsp = v8505;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7207;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7354;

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
    r9 = v7707;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7923;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v8181;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v8212;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v8231;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140416207: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t177;
    *(uint8_t*)0x7fff001fee4e = t178;
    *(uint8_t*)0x7fff001fee4d = t179;
    *(uint8_t*)0x7fff001fee4c = t180;
    *(uint8_t*)0x7fff001fee4b = t181;
    *(uint8_t*)0x7fff001fee4a = t182;
    *(uint8_t*)0x7fff001fee49 = t183;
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
    *(uint8_t*)0x7fff001fee77 = t184;
    *(uint8_t*)0x7fff001fee76 = t185;
    *(uint8_t*)0x7fff001fee75 = t186;
    *(uint8_t*)0x7fff001fee74 = t187;
    *(uint8_t*)0x7fff001fee73 = t188;
    *(uint8_t*)0x7fff001fee72 = t189;
    *(uint8_t*)0x7fff001fee71 = t190;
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
    *(uint8_t*)0x7fff001fee97 = t191;
    *(uint8_t*)0x7fff001fee96 = t192;
    *(uint8_t*)0x7fff001fee95 = t193;
    *(uint8_t*)0x7fff001fee94 = t194;
    *(uint8_t*)0x7fff001fee93 = t195;
    *(uint8_t*)0x7fff001fee92 = t196;
    *(uint8_t*)0x7fff001fee91 = t197;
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
    *(uint8_t*)0x7fff001feecf = t198;
    *(uint8_t*)0x7fff001feece = t199;
    *(uint8_t*)0x7fff001feecd = t200;
    *(uint8_t*)0x7fff001feecc = t201;
    *(uint8_t*)0x7fff001feecb = t202;
    *(uint8_t*)0x7fff001feeca = t203;
    *(uint8_t*)0x7fff001feec9 = t204;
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
    *(uint8_t*)0x7fff001fee27 = t205;
    *(uint8_t*)0x7fff001fee26 = t206;
    *(uint8_t*)0x7fff001fee25 = t207;
    *(uint8_t*)0x7fff001fee24 = t208;
    *(uint8_t*)0x7fff001fee23 = t209;
    *(uint8_t*)0x7fff001fee22 = t210;
    *(uint8_t*)0x7fff001fee21 = t211;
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
    *(uint8_t*)0x7fff001fef2f = t212;
    *(uint8_t*)0x7fff001fef2e = t213;
    *(uint8_t*)0x7fff001fef2d = t214;
    *(uint8_t*)0x7fff001fef2c = t215;
    *(uint8_t*)0x7fff001fef2b = t216;
    *(uint8_t*)0x7fff001fef2a = t217;
    *(uint8_t*)0x7fff001fef29 = t218;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t219;
    *(uint8_t*)0x7fff001fef3e = t220;
    *(uint8_t*)0x7fff001fef3d = t221;
    *(uint8_t*)0x7fff001fef3c = t222;
    *(uint8_t*)0x7fff001fef3b = t223;
    *(uint8_t*)0x7fff001fef3a = t224;
    *(uint8_t*)0x7fff001fef39 = t225;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t226;
    *(uint8_t*)0x7fff001fef46 = t227;
    *(uint8_t*)0x7fff001fef45 = t228;
    *(uint8_t*)0x7fff001fef44 = t229;
    *(uint8_t*)0x7fff001fef43 = t230;
    *(uint8_t*)0x7fff001fef42 = t231;
    *(uint8_t*)0x7fff001fef41 = t232;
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
    *(uint8_t*)0x7fff001fef67 = t233;
    *(uint8_t*)0x7fff001fef66 = t234;
    *(uint8_t*)0x7fff001fef65 = t235;
    *(uint8_t*)0x7fff001fef64 = t236;
    *(uint8_t*)0x7fff001fef63 = t237;
    *(uint8_t*)0x7fff001fef62 = t238;
    *(uint8_t*)0x7fff001fef61 = t239;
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
    *(uint8_t*)0x7fff001fef97 = t240;
    *(uint8_t*)0x7fff001fef96 = t241;
    *(uint8_t*)0x7fff001fef95 = t242;
    *(uint8_t*)0x7fff001fef94 = t243;
    *(uint8_t*)0x7fff001fef93 = t244;
    *(uint8_t*)0x7fff001fef92 = t245;
    *(uint8_t*)0x7fff001fef91 = t246;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t247;
    *(uint8_t*)0x7fff001fef9e = t248;
    *(uint8_t*)0x7fff001fef9d = t249;
    *(uint8_t*)0x7fff001fef9c = t250;
    *(uint8_t*)0x7fff001fef9b = t251;
    *(uint8_t*)0x7fff001fef9a = t252;
    *(uint8_t*)0x7fff001fef99 = t253;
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
    *(uint8_t*)0x7fff001fefb7 = t254;
    *(uint8_t*)0x7fff001fefb6 = t255;
    *(uint8_t*)0x7fff001fefb5 = t256;
    *(uint8_t*)0x7fff001fefb4 = t257;
    *(uint8_t*)0x7fff001fefb3 = t258;
    *(uint8_t*)0x7fff001fefb2 = t259;
    *(uint8_t*)0x7fff001fefb1 = t260;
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

    // 0x140400afe: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x142134e91: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x142134ea2: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1423b934a: push rbp
    *(uint8_t*)0x7fff001fee37 = t233;
    *(uint8_t*)0x7fff001fee36 = t234;
    *(uint8_t*)0x7fff001fee35 = t235;
    *(uint8_t*)0x7fff001fee34 = t236;
    *(uint8_t*)0x7fff001fee33 = t237;
    *(uint8_t*)0x7fff001fee32 = t238;
    *(uint8_t*)0x7fff001fee31 = t239;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1423b935d: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = t261;
    *(uint8_t*)0x7fff001fed3e = t262;
    *(uint8_t*)0x7fff001fed3d = t263;
    *(uint8_t*)0x7fff001fed3c = t264;
    *(uint8_t*)0x7fff001fed3b = t265;
    *(uint8_t*)0x7fff001fed3a = t266;
    *(uint8_t*)0x7fff001fed39 = t267;
    *(uint64_t*)0x7fff001fed38 = v2792;

    // 0x1423b9378: cmp rdx, rax
    *(bytes<0>*)<sym> = 0xedb48ae5d8a0b304;

    // 0x1423b937f: mov qword ptr [rbp - 0x30], rsi
    *(uint64_t*)0x7fff001fee00 = v2824;

    // 0x1423b93b2: mov qword ptr [rbp - 8], rcx
    *(uint64_t*)0x7fff001fee28 = v2866;

    // 0x1423b93c2: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0xc14ba9dad1cabe7;

    // 0x1423b93c9: mov qword ptr [rbp - 0xb8], rsi
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v2903;

    // 0x1423b93dc: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0xc14ba9dad1cabe8;

    // 0x1423b93e6: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v2933;

    // 0x1423b93f6: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0x567f2323ef38f41a;

    // 0x1423b93fd: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v2965;

    // 0x1423b940d: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0x567f2323ef38f419;

    // 0x1423b9410: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fedb7 = 0xc1;
    *(uint8_t*)0x7fff001fedb6 = 0xa;
    *(uint8_t*)0x7fff001fedb5 = 0x9e;
    *(uint8_t*)0x7fff001fedb4 = 0x7b;
    *(uint8_t*)0x7fff001fedb3 = 0xe0;
    *(uint8_t*)0x7fff001fedb2 = 0x9e;
    *(uint8_t*)0x7fff001fedb1 = 0x26;
    *(uint64_t*)0x7fff001fedb0 = v2805;

    // 0x1423b9418: mov qword ptr [rbp - 0x90], rsi
    *(uint64_t*)0x7fff001feda0 = v3006;

    // 0x1423b9441: mov qword ptr [rbp - 0x40], r11
    *(uint64_t*)0x7fff001fedf0 = v3034;

    // 0x1423b9455: mov qword ptr [rbp - 0x18], r9
    *(uint64_t*)0x7fff001fee18 = v3063;

    // 0x1423b945d: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = 0x62;
    *(uint8_t*)0x7fff001fed76 = 0x25;
    *(uint8_t*)0x7fff001fed75 = 0x74;
    *(uint8_t*)0x7fff001fed74 = 0x43;
    *(uint8_t*)0x7fff001fed73 = 0x69;
    *(uint8_t*)0x7fff001fed72 = 0x7a;
    *(uint8_t*)0x7fff001fed71 = 0xd1;
    *(uint64_t*)0x7fff001fed70 = v3082;

    // 0x1423b9469: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = t268;
    *(uint8_t*)0x7fff001fedbe = t269;
    *(uint8_t*)0x7fff001fedbd = t270;
    *(uint8_t*)0x7fff001fedbc = t271;
    *(uint8_t*)0x7fff001fedbb = t272;
    *(uint8_t*)0x7fff001fedba = t273;
    *(uint8_t*)0x7fff001fedb9 = t274;
    *(uint64_t*)0x7fff001fedb8 = v3095;

    // 0x1423b9472: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = t275;
    *(uint8_t*)0x7fff001fed5e = t276;
    *(uint8_t*)0x7fff001fed5d = t277;
    *(uint8_t*)0x7fff001fed5c = t278;
    *(uint8_t*)0x7fff001fed5b = t279;
    *(uint8_t*)0x7fff001fed5a = t280;
    *(uint8_t*)0x7fff001fed59 = t281;
    *(uint64_t*)0x7fff001fed58 = v3108;

    // 0x1423b947e: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = t282;
    *(uint8_t*)0x7fff001fedc6 = t283;
    *(uint8_t*)0x7fff001fedc5 = t284;
    *(uint8_t*)0x7fff001fedc4 = t285;
    *(uint8_t*)0x7fff001fedc3 = t286;
    *(uint8_t*)0x7fff001fedc2 = t287;
    *(uint8_t*)0x7fff001fedc1 = t288;
    *(uint64_t*)0x7fff001fedc0 = v3121;

    // 0x1423b948a: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = t289;
    *(uint8_t*)0x7fff001fed66 = t290;
    *(uint8_t*)0x7fff001fed65 = t291;
    *(uint8_t*)0x7fff001fed64 = t292;
    *(uint8_t*)0x7fff001fed63 = t293;
    *(uint8_t*)0x7fff001fed62 = t294;
    *(uint8_t*)0x7fff001fed61 = t295;
    *(uint64_t*)0x7fff001fed60 = v3134;

    // 0x1423b9499: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v3147;

    // 0x1423b94a5: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = t296;
    *(uint8_t*)0x7fff001fed4e = t297;
    *(uint8_t*)0x7fff001fed4d = t298;
    *(uint8_t*)0x7fff001fed4c = t299;
    *(uint8_t*)0x7fff001fed4b = t300;
    *(uint8_t*)0x7fff001fed4a = t301;
    *(uint8_t*)0x7fff001fed49 = t302;
    *(uint64_t*)0x7fff001fed48 = v3160;

    // 0x1423b94bc: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = t303;
    *(uint8_t*)0x7fff001fed46 = t304;
    *(uint8_t*)0x7fff001fed45 = t305;
    *(uint8_t*)0x7fff001fed44 = t306;
    *(uint8_t*)0x7fff001fed43 = t307;
    *(uint8_t*)0x7fff001fed42 = t308;
    *(uint8_t*)0x7fff001fed41 = t309;
    *(uint64_t*)0x7fff001fed40 = v3175;

    // 0x1423b94cb: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = t310;
    *(uint8_t*)0x7fff001fed56 = t311;
    *(uint8_t*)0x7fff001fed55 = t312;
    *(uint8_t*)0x7fff001fed54 = t313;
    *(uint8_t*)0x7fff001fed53 = t314;
    *(uint8_t*)0x7fff001fed52 = t315;
    *(uint8_t*)0x7fff001fed51 = t316;
    *(uint64_t*)0x7fff001fed50 = v3188;

    // 0x1423b94da: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = t317;
    *(uint8_t*)0x7fff001fed96 = t318;
    *(uint8_t*)0x7fff001fed95 = t319;
    *(uint8_t*)0x7fff001fed94 = t320;
    *(uint8_t*)0x7fff001fed93 = t321;
    *(uint8_t*)0x7fff001fed92 = t322;
    *(uint8_t*)0x7fff001fed91 = t323;
    *(uint64_t*)0x7fff001fed90 = v3201;

    // 0x1423b94e8: mov qword ptr [rbp - 0x68], rsi
    *(uint64_t*)0x7fff001fedc8 = v3216;

    // 0x1423b94ec: mov qword ptr [rbp - 0x98], rdx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x1;
    *(uint8_t*)0x7fff001fed9b = 0x40;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x3d;
    *(uint64_t*)0x7fff001fed98 = v3028;

    // 0x1423b94f6: mov qword ptr [rbp - 0x60], r8
    *(uint64_t*)0x7fff001fedd0 = v3245;

    // 0x1423b9507: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v3266;

    // 0x1423b9512: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v3293;

    // 0x1423b9519: mov qword ptr [rbp - 0x10], r10
    *(uint64_t*)0x7fff001fee20 = v3308;

    // 0x1423b9540: mov qword ptr [rbp - 0x88], r9
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v3173;

    // 0x1423b955c: cmp dx, r14w
    *(bytes<0>*)<sym> = 0xf801;

    // 0x1423b9567: cmp cx, ax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1423b956e: mov qword ptr [rbp - 0xb0], r12
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x7f;
    *(uint8_t*)0x7fff001fed84 = 0xff;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x1f;
    *(uint8_t*)0x7fff001fed81 = 0xee;
    *(uint64_t*)0x7fff001fed80 = v2673;

    // 0x1423b9578: test ecx, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1423b9581: cmp r14d, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1423b95b5: mov dword ptr [rbp - 0x38], ecx
    *(uint32_t*)0x7fff001fedf8 = 0x3f;

    // 0x1423b95d4: cmp r8w, si
    *(bytes<0>*)<sym> = 0xf801;

    // 0x1423b95e1: test ebx, 0x7ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1423b95f5: cmp esi, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1423b9605: test r10d, 0x7ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1423b961c: cmp dx, r14w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1423b962a: test edx, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1423b96e0: mov qword ptr [rbp - 0xa8], rdi
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v3941;

    // 0x1423b9709: mov qword ptr [rbp - 0xc8], r9
    *(uint8_t*)0x7fff001fed6f = 0x8c;
    *(uint8_t*)0x7fff001fed6e = 0x2f;
    *(uint8_t*)0x7fff001fed6d = 0x9f;
    *(uint8_t*)0x7fff001fed6c = 0xa5;
    *(uint8_t*)0x7fff001fed6b = 0x5f;
    *(uint8_t*)0x7fff001fed6a = 0x5e;
    *(uint8_t*)0x7fff001fed69 = 0x54;
    *(uint64_t*)0x7fff001fed68 = v3997;

    // 0x1423b975e: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1423b97a7: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v4258;

    // 0x1423b97fd: mov qword ptr [rbp - 0x38], r9
    *(uint64_t*)0x7fff001fedf8 = v4200;

    // 0x1423b986d: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v4481;

    // 0x1423b98f7: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v4639;

    // 0x1423b9943: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v4718;

    // 0x1423b9992: cmp r15d, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1423b999c: cmp edx, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1423b99d4: cmp r15d, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1423b99db: test r11d, 0xfffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1423b99ec: cmp r8d, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1423b9a25: mov qword ptr [rbp - 0x68], r8
    *(uint8_t*)0x7fff001fedcf = 0x20;
    *(uint8_t*)0x7fff001fedce = 0x8b;
    *(uint8_t*)0x7fff001fedcd = 0x52;
    *(uint8_t*)0x7fff001fedcc = 0xc0;
    *(uint8_t*)0x7fff001fedcb = 0x96;
    *(uint8_t*)0x7fff001fedca = 0x80;
    *(uint8_t*)0x7fff001fedc9 = 0x2a;
    *(uint64_t*)0x7fff001fedc8 = v5059;

    // 0x1423b9b87: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v5453;

    // 0x1423b9bcf: mov qword ptr [rcx + r14], r9
    *(uint8_t*)0x7fff001ff027 = 0x0;
    *(uint8_t*)0x7fff001ff026 = 0x0;
    *(uint8_t*)0x7fff001ff025 = 0x0;
    *(uint8_t*)0x7fff001ff024 = 0x0;
    *(uint8_t*)0x7fff001ff023 = 0x0;
    *(uint8_t*)0x7fff001ff022 = 0x0;
    *(uint8_t*)0x7fff001ff021 = 0x0;
    *(uint64_t*)0x7fff001ff020 = v5514;

    // 0x1423b9be7: cmp r11, rcx
    *(bytes<0>*)<sym> = t324;

    // 0x1423b9bf4: and r14d, edx
    *(bytes<0>*)<sym> = t325;

    // 0x1423b9cb3: mov qword ptr [rbp - 0x58], rsi
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v5764;

    // 0x1423b9cc1: mov qword ptr [rbp - 0x60], r14
    *(uint8_t*)0x7fff001fedd7 = t326;
    *(uint8_t*)0x7fff001fedd6 = t327;
    *(uint8_t*)0x7fff001fedd5 = t328;
    *(uint8_t*)0x7fff001fedd4 = t329;
    *(uint8_t*)0x7fff001fedd3 = t330;
    *(uint8_t*)0x7fff001fedd2 = t331;
    *(uint8_t*)0x7fff001fedd1 = t332;
    *(uint64_t*)0x7fff001fedd0 = v5567;

    // 0x1423b9d09: mov qword ptr [r13 + rcx], rax
    *(uint8_t*)0x7fff001ff00f = 0x20;
    *(uint8_t*)0x7fff001ff00e = 0x8b;
    *(uint8_t*)0x7fff001ff00d = 0x52;
    *(uint8_t*)0x7fff001ff00c = 0xc0;
    *(uint8_t*)0x7fff001ff00b = 0x96;
    *(uint8_t*)0x7fff001ff00a = 0x80;
    *(uint8_t*)0x7fff001ff009 = 0x2a;
    *(uint64_t*)0x7fff001ff008 = v5170;

    // 0x1423b9d27: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x324cf50f7409c9b9;

    // 0x1423b9d37: mov qword ptr [rbp - 8], rdx
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v5924;

    // 0x1423b9d67: mov qword ptr [rbp - 0x18], r9
    *(uint8_t*)0x7fff001fee1f = 0xf3;
    *(uint8_t*)0x7fff001fee1e = 0xc0;
    *(uint8_t*)0x7fff001fee1d = 0x20;
    *(uint8_t*)0x7fff001fee1c = 0x5c;
    *(uint8_t*)0x7fff001fee1b = 0x3c;
    *(uint8_t*)0x7fff001fee1a = 0x53;
    *(uint8_t*)0x7fff001fee19 = 0x82;
    *(uint64_t*)0x7fff001fee18 = v5991;

    // 0x1423b9e8b: mov qword ptr [rbp - 0x10], rdi
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6333;

    // 0x1423b9ea0: and r14d, eax
    *(bytes<0>*)<sym> = t333;

    // 0x1423b9ed2: mov qword ptr [rbp - 0x70], rdi
    *(uint8_t*)0x7fff001fedc7 = t334;
    *(uint8_t*)0x7fff001fedc6 = t335;
    *(uint8_t*)0x7fff001fedc5 = t336;
    *(uint8_t*)0x7fff001fedc4 = t337;
    *(uint8_t*)0x7fff001fedc3 = t338;
    *(uint8_t*)0x7fff001fedc2 = t339;
    *(uint8_t*)0x7fff001fedc1 = t340;
    *(uint64_t*)0x7fff001fedc0 = v6420;

    // 0x1423b9f61: mov qword ptr [rbp - 0x50], rdi
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v6468;

    // 0x1423b9fd9: mov qword ptr [rbp - 0x20], r14
    *(uint8_t*)0x7fff001fee17 = t341;
    *(uint8_t*)0x7fff001fee16 = t342;
    *(uint8_t*)0x7fff001fee15 = t343;
    *(uint8_t*)0x7fff001fee14 = t344;
    *(uint8_t*)0x7fff001fee13 = t345;
    *(uint8_t*)0x7fff001fee12 = t346;
    *(uint8_t*)0x7fff001fee11 = t347;
    *(uint64_t*)0x7fff001fee10 = v6362;

    // 0x1423ba04d: mov qword ptr [rbp - 0x28], r14
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v6768;

    // 0x1423ba088: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t348;
    *(uint8_t*)0x7fff001fee06 = t349;
    *(uint8_t*)0x7fff001fee05 = t350;
    *(uint8_t*)0x7fff001fee04 = t351;
    *(uint8_t*)0x7fff001fee03 = t352;
    *(uint8_t*)0x7fff001fee02 = t353;
    *(uint8_t*)0x7fff001fee01 = t354;
    *(uint64_t*)0x7fff001fee00 = v6949;

    // 0x1423ba0b5: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v7018;

    // 0x1423ba12a: mov qword ptr [rbp - 0x38], rdi
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v6777;

    // 0x1423ba13c: mov qword ptr [r9], r12
    *(uint8_t*)0x7fff001fee47 = t355;
    *(uint8_t*)0x7fff001fee46 = t356;
    *(uint8_t*)0x7fff001fee45 = t357;
    *(uint8_t*)0x7fff001fee44 = t358;
    *(uint8_t*)0x7fff001fee43 = t359;
    *(uint8_t*)0x7fff001fee42 = t360;
    *(uint8_t*)0x7fff001fee41 = t361;
    *(uint64_t*)0x7fff001fee40 = v6957;

    // 0x1423ba13f: mov qword ptr [r9 + 8], rsi
    *(uint8_t*)0x7fff001fee4f = t362;
    *(uint8_t*)0x7fff001fee4e = t363;
    *(uint8_t*)0x7fff001fee4d = t364;
    *(uint8_t*)0x7fff001fee4c = t365;
    *(uint8_t*)0x7fff001fee4b = t366;
    *(uint8_t*)0x7fff001fee4a = t367;
    *(uint8_t*)0x7fff001fee49 = t368;
    *(uint64_t*)0x7fff001fee48 = v7207;

    // 0x1423ba157: mov qword ptr [rbp - 0x90], r8
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v7045;

    // 0x1423ba199: mov qword ptr [r9 + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t369;
    *(uint8_t*)0x7fff001fee76 = t370;
    *(uint8_t*)0x7fff001fee75 = t371;
    *(uint8_t*)0x7fff001fee74 = t372;
    *(uint8_t*)0x7fff001fee73 = t373;
    *(uint8_t*)0x7fff001fee72 = t374;
    *(uint8_t*)0x7fff001fee71 = t375;
    *(uint64_t*)0x7fff001fee70 = v7354;

    // 0x1423ba1df: or esi, eax
    *(bytes<0>*)<sym> = t376;

    // 0x1423ba1e1: cmp r15, rdi
    *(bytes<0>*)<sym> = t377;

    // 0x1423ba1e4: adc r12d, eax
    *(bytes<0>*)<sym> = t378;

    // 0x1423ba1ea: cmp r15, rdx
    *(bytes<0>*)<sym> = t379;

    // 0x1423ba1ed: sbb r12d, esi
    *(bytes<0>*)<sym> = t380;

    // 0x1423ba24a: or edi, r8d
    *(bytes<0>*)<sym> = t381;

    // 0x1423ba24d: cmp r10, rsi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1423ba250: adc r9d, r8d
    *(bytes<0>*)<sym> = t381;

    // 0x1423ba256: cmp r10, rcx
    *(bytes<0>*)<sym> = t382;

    // 0x1423ba259: sbb r9d, edi
    *(bytes<0>*)<sym> = t383;

    // 0x1423ba27e: mov qword ptr [r15 + 0xe8], rcx
    *(uint8_t*)0x7fff001fef2f = t384;
    *(uint8_t*)0x7fff001fef2e = t385;
    *(uint8_t*)0x7fff001fef2d = t386;
    *(uint8_t*)0x7fff001fef2c = t387;
    *(uint8_t*)0x7fff001fef2b = t388;
    *(uint8_t*)0x7fff001fef2a = t389;
    *(uint8_t*)0x7fff001fef29 = t390;
    *(uint64_t*)0x7fff001fef28 = v7707;

    // 0x1423ba326: mov qword ptr [r15 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = t391;
    *(uint8_t*)0x7fff001fef36 = t392;
    *(uint8_t*)0x7fff001fef35 = t393;
    *(uint8_t*)0x7fff001fef34 = t394;
    *(uint8_t*)0x7fff001fef33 = t395;
    *(uint8_t*)0x7fff001fef32 = t396;
    *(uint8_t*)0x7fff001fef31 = t397;
    *(uint64_t*)0x7fff001fef30 = v7923;

    // 0x1423ba41d: mov qword ptr [rbx + 0x120], rdi
    *(uint8_t*)0x7fff001fef67 = t398;
    *(uint8_t*)0x7fff001fef66 = t399;
    *(uint8_t*)0x7fff001fef65 = t400;
    *(uint8_t*)0x7fff001fef64 = t401;
    *(uint8_t*)0x7fff001fef63 = t402;
    *(uint8_t*)0x7fff001fef62 = t403;
    *(uint8_t*)0x7fff001fef61 = t404;
    *(uint64_t*)0x7fff001fef60 = v8181;

    // 0x1423ba440: mov qword ptr [rbx + 0x158], r8
    *(uint8_t*)0x7fff001fef9f = t405;
    *(uint8_t*)0x7fff001fef9e = t406;
    *(uint8_t*)0x7fff001fef9d = t407;
    *(uint8_t*)0x7fff001fef9c = t408;
    *(uint8_t*)0x7fff001fef9b = t409;
    *(uint8_t*)0x7fff001fef9a = t410;
    *(uint8_t*)0x7fff001fef99 = t411;
    *(uint64_t*)0x7fff001fef98 = v8212;

    // 0x1423ba44a: mov qword ptr [rbx + 0x170], r15
    *(uint8_t*)0x7fff001fefb7 = t412;
    *(uint8_t*)0x7fff001fefb6 = t413;
    *(uint8_t*)0x7fff001fefb5 = t414;
    *(uint8_t*)0x7fff001fefb4 = t415;
    *(uint8_t*)0x7fff001fefb3 = t416;
    *(uint8_t*)0x7fff001fefb2 = t417;
    *(uint8_t*)0x7fff001fefb1 = t418;
    *(uint64_t*)0x7fff001fefb0 = v8231;

    // 0x1423ba4e3: mov qword ptr [rbx + 0x198], rsi
    *(uint8_t*)0x7fff001fefdf = t419;
    *(uint8_t*)0x7fff001fefde = t420;
    *(uint8_t*)0x7fff001fefdd = t421;
    *(uint8_t*)0x7fff001fefdc = t422;
    *(uint8_t*)0x7fff001fefdb = t423;
    *(uint8_t*)0x7fff001fefda = t424;
    *(uint8_t*)0x7fff001fefd9 = t425;
    *(uint64_t*)0x7fff001fefd8 = v8401;

    // 0x1423ba4ee: mov qword ptr [rbx + 0x1a0], r15
    *(uint8_t*)0x7fff001fefe7 = t426;
    *(uint8_t*)0x7fff001fefe6 = t427;
    *(uint8_t*)0x7fff001fefe5 = t428;
    *(uint8_t*)0x7fff001fefe4 = t429;
    *(uint8_t*)0x7fff001fefe3 = t430;
    *(uint8_t*)0x7fff001fefe2 = t431;
    *(uint8_t*)0x7fff001fefe1 = t432;
    *(uint64_t*)0x7fff001fefe0 = v8420;

    // 0x1404161fa: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x41;
    *(uint8_t*)0x7fff001fee39 = 0x61;
    *(uint64_t*)0x7fff001fee38 = 0x1404161ff;

    // 0x140416207: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x41;
    *(uint8_t*)0x7fff001feff9 = 0x62;
    *(uint64_t*)0x7fff001feff8 = 0x14041620b;

    // 0x208b52c096802a84: add byte ptr [rax], al
    *(uint8_t*)0x208b52c096802a84 = t433;
    *(uint8_t*)0x208b52c096802a84 = t433;

    // 0x208b52c096802a86: add byte ptr [rax], al
    *(uint8_t*)0x208b52c096802a84 = t434;
    *(uint8_t*)0x208b52c096802a84 = t434;

    // 0x208b52c096802a88: add byte ptr [rax], al
    *(uint8_t*)0x208b52c096802a84 = t435;
    *(uint8_t*)0x208b52c096802a84 = t435;

    // 0x208b52c096802a8a: add byte ptr [rax], al
    *(uint8_t*)0x208b52c096802a84 = t436;
    *(uint8_t*)0x208b52c096802a84 = t436;

    // 0x208b52c096802a8c: add byte ptr [rax], al
    *(uint8_t*)0x208b52c096802a84 = t437;
    *(uint8_t*)0x208b52c096802a84 = t437;

    // 0x208b52c096802a8e: add byte ptr [rax], al
    *(uint8_t*)0x208b52c096802a84 = t438;
    *(uint8_t*)0x208b52c096802a84 = t438;

    // 0x208b52c096802a90: add byte ptr [rax], al
    *(uint8_t*)0x208b52c096802a84 = t439;
    *(uint8_t*)0x208b52c096802a84 = t439;

    // 0x208b52c096802a92: add byte ptr [rax], al
    *(uint8_t*)0x208b52c096802a84 = t440;
    *(uint8_t*)0x208b52c096802a84 = t440;

    // 0x208b52c096802a94: add byte ptr [rax], al
    *(uint8_t*)0x208b52c096802a84 = t441;
    *(uint8_t*)0x208b52c096802a84 = t441;

    // 0x208b52c096802a96: add byte ptr [rax], al
    *(uint8_t*)0x208b52c096802a84 = t442;
    *(uint8_t*)0x208b52c096802a84 = t442;

    // 0x208b52c096802a98: add byte ptr [rax], al
    *(uint8_t*)0x208b52c096802a84 = t443;
    *(uint8_t*)0x208b52c096802a84 = t443;

    // 0x208b52c096802a9a: add byte ptr [rax], al
    *(uint8_t*)0x208b52c096802a84 = t444;
    *(uint8_t*)0x208b52c096802a84 = t444;

    // 0x208b52c096802a9c: add byte ptr [rax], al
    *(uint8_t*)0x208b52c096802a84 = t445;
    *(uint8_t*)0x208b52c096802a84 = t445;

    // 0x208b52c096802a9e: add byte ptr [rax], al
    *(uint8_t*)0x208b52c096802a84 = t446;
    *(uint8_t*)0x208b52c096802a84 = t446;

    // 0x208b52c096802aa0: add byte ptr [rax], al
    *(uint8_t*)0x208b52c096802a84 = t447;
    *(uint8_t*)0x208b52c096802a84 = t447;

    // 0x208b52c096802aa2: add byte ptr [rax], al
    *(uint8_t*)0x208b52c096802a84 = t448;
    *(uint8_t*)0x208b52c096802a84 = t448;

    // 0x208b52c096802aa4: add byte ptr [rax], al
    *(uint8_t*)0x208b52c096802a84 = t449;
    *(uint8_t*)0x208b52c096802a84 = t449;

    // 0x208b52c096802aa6: add byte ptr [rax], al
    *(uint8_t*)0x208b52c096802a84 = t450;
    *(uint8_t*)0x208b52c096802a84 = t450;

    // 0x208b52c096802aa8: add byte ptr [rax], al
    *(uint8_t*)0x208b52c096802a84 = t451;
    *(uint8_t*)0x208b52c096802a84 = t451;

    // 0x208b52c096802aaa: add byte ptr [rax], al
    *(uint8_t*)0x208b52c096802a84 = t452;
    *(uint8_t*)0x208b52c096802a84 = t452;

    // 0x208b52c096802aac: add byte ptr [rax], al
    *(uint8_t*)0x208b52c096802a84 = t453;
    *(uint8_t*)0x208b52c096802a84 = t453;

    // 0x208b52c096802aae: add byte ptr [rax], al
    *(uint8_t*)0x208b52c096802a84 = t454;
    *(uint8_t*)0x208b52c096802a84 = t454;

    // 0x208b52c096802ab0: add byte ptr [rax], al
    *(uint8_t*)0x208b52c096802a84 = t455;
    *(uint8_t*)0x208b52c096802a84 = t455;

    // 0x208b52c096802ab2: add byte ptr [rax], al
    *(uint8_t*)0x208b52c096802a84 = t456;
    *(uint8_t*)0x208b52c096802a84 = t456;

    // 0x208b52c096802ab4: add byte ptr [rax], al
    *(uint8_t*)0x208b52c096802a84 = t457;
    *(uint8_t*)0x208b52c096802a84 = t457;

    // 0x208b52c096802ab6: add byte ptr [rax], al
    *(uint8_t*)0x208b52c096802a84 = t458;
    *(uint8_t*)0x208b52c096802a84 = t458;

    // 0x208b52c096802ab8: add byte ptr [rax], al
    *(uint8_t*)0x208b52c096802a84 = t459;
    *(uint8_t*)0x208b52c096802a84 = t459;

    // 0x208b52c096802aba: add byte ptr [rax], al
    *(uint8_t*)0x208b52c096802a84 = t460;
    *(uint8_t*)0x208b52c096802a84 = t460;

    // 0x208b52c096802abc: add byte ptr [rax], al
    *(uint8_t*)0x208b52c096802a84 = t461;
    *(uint8_t*)0x208b52c096802a84 = t461;

    // 0x208b52c096802abe: add byte ptr [rax], al
    *(uint8_t*)0x208b52c096802a84 = t462;
    *(uint8_t*)0x208b52c096802a84 = t462;

    // 0x208b52c096802ac0: add byte ptr [rax], al
    *(uint8_t*)0x208b52c096802a84 = t463;
    *(uint8_t*)0x208b52c096802a84 = t463;

    // 0x208b52c096802ac2: add byte ptr [rax], al
    *(uint8_t*)0x208b52c096802a84 = t464;
    *(uint8_t*)0x208b52c096802a84 = t464;

    // 0x208b52c096802ac4: add byte ptr [rax], al
    *(uint8_t*)0x208b52c096802a84 = t465;
    *(uint8_t*)0x208b52c096802a84 = t465;

    // 0x208b52c096802ac6: add byte ptr [rax], al
    *(uint8_t*)0x208b52c096802a84 = t466;
    *(uint8_t*)0x208b52c096802a84 = t466;

    // 0x208b52c096802ac8: add byte ptr [rax], al
    *(uint8_t*)0x208b52c096802a84 = t467;
    *(uint8_t*)0x208b52c096802a84 = t467;

    // 0x208b52c096802aca: add byte ptr [rax], al
    *(uint8_t*)0x208b52c096802a84 = t468;
    *(uint8_t*)0x208b52c096802a84 = t468;

    // 0x208b52c096802acc: add byte ptr [rax], al
    *(uint8_t*)0x208b52c096802a84 = t469;
    *(uint8_t*)0x208b52c096802a84 = t469;

    // 0x208b52c096802ace: add byte ptr [rax], al
    *(uint8_t*)0x208b52c096802a84 = t470;
    *(uint8_t*)0x208b52c096802a84 = t470;

    // 0x208b52c096802ad0: add byte ptr [rax], al
    *(uint8_t*)0x208b52c096802a84 = t471;
    *(uint8_t*)0x208b52c096802a84 = t471;

    // 0x208b52c096802ad2: add byte ptr [rax], al
    *(uint8_t*)0x208b52c096802a84 = t472;
    *(uint8_t*)0x208b52c096802a84 = t472;

    // 0x208b52c096802ad4: add byte ptr [rax], al
    *(uint8_t*)0x208b52c096802a84 = t473;
    *(uint8_t*)0x208b52c096802a84 = t473;

    // 0x208b52c096802ad6: add byte ptr [rax], al
    *(uint8_t*)0x208b52c096802a84 = t474;
    *(uint8_t*)0x208b52c096802a84 = t474;

    // 0x208b52c096802ad8: add byte ptr [rax], al
    *(uint8_t*)0x208b52c096802a84 = t475;
    *(uint8_t*)0x208b52c096802a84 = t475;
```
