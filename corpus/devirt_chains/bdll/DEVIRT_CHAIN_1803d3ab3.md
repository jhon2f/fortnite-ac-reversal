# Devirtualized pseudocode — chain bdll_1803d3ab3

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803d3ab3` |
| seed | `0x77c3508548cef345` |
| insns_emulated | `3468` |
| expected_insns | `842` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x9277abb490f4c2c2` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 849 |
| raw mem_writes | 6142 |
| stmts after lifting | 2035 |
| constant-only writes before fold | 1092 |
| constant-only writes after fold  | 1092 |
| byte-stores coalesced | 109 |
| stmts killed by DCE | 561 |
| CSE duplicate RHS avoided | 59 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.54 |

## Final register state (meta.final_regs)

```
   rax = 0xf01b0e754b5b3005
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x9277abb490f4c2c4
```

## CSE common sub-expressions

```
    t1 = concat(extract<63:8>(v2054), 0x1)
    t2 = concat(extract<63:8>(v2054), 0x0)
    t3 = (v4153 >> 0x3d)
    t4 = (v5155 ^ v5151)
    t5 = (v5157 * v5151)
    t6 = (v5168 >> 0x3c)
    t7 = (v5177 >> 0x20)
    t8 = (v5179 >> (zext<64>(extract<7:0>(v5170)) & 0x3f))
    t9 = (v5186 ^ v5164)
   t10 = (v5210 * v5151)
   t11 = (v5223 ^ v5221)
   t12 = (v5225 * v5221)
   t13 = (v5236 >> 0x3c)
   t14 = (v5245 >> 0x20)
   t15 = (v5247 >> (zext<64>(extract<7:0>(v5238)) & 0x3f))
   t16 = (v5254 ^ v5232)
   t17 = (v5261 * v5221)
   t18 = (v5268 ^ v5217)
   t19 = (v5279 ^ v5272)
   t20 = (v5290 ^ v5288)
   t21 = (v5292 * v5288)
   t22 = (v5303 >> 0x3c)
   t23 = (v5312 >> 0x20)
   t24 = (v5314 >> (zext<64>(extract<7:0>(v5305)) & 0x3f))
   t25 = (v5321 ^ v5299)
   t26 = (v5328 * v5288)
   t27 = (v5335 ^ v5217)
   t28 = (v5348 ^ v5346)
   t29 = (v5350 * v5346)
   t30 = (v5361 >> 0x3c)
   t31 = (v5370 >> 0x20)
   t32 = (v5372 >> (zext<64>(extract<7:0>(v5363)) & 0x3f))
   t33 = (v5386 ^ v5339)
   t34 = (v5388 | v5281)
   t35 = (v5379 ^ v5357)
   t36 = (v5402 * v5346)
   t37 = (v5409 ^ v5217)
   t38 = (v5420 ^ v5413)
   t39 = (v5422 | v5395)
   t40 = concat(0x0, ((v5479 == 1) ? 0x1 : 0x0))
   t41 = (v5485 ^ v5483)
   t42 = (v5487 * v5483)
   t43 = (v5498 >> 0x3c)
   t44 = (v5507 >> 0x20)
   t45 = (v5509 >> (zext<64>(extract<7:0>(v5500)) & 0x3f))
   t46 = zext<?>(v5540)
   t47 = (v5516 ^ v5494)
   t48 = (v5548 * v5483)
   t49 = (v5555 ^ v5217)
   t50 = (v5568 - v4922)
   t51 = (v5584 - v5463)
   t52 = (v5600 + v5592)
   t53 = (v5602 * v5541)
   t54 = (v5636 + v5657)
   t55 = (v5703 >> 0xe)
   t56 = (v5712 - v5705)
   t57 = (v5735 | v5644)
   t58 = (v5744 | v5737)
   t59 = (v5809 | v5753)
   t60 = (v5716 * v5827)
   t61 = (v5834 + v5705)
   t62 = (v5870 ^ v5878)
   t63 = (v5887 - v5880)
   t64 = (v5889 * v5827)
   t65 = (v5897 + v5880)
   t66 = zext<?>(v5981)
   t67 = (v5991 ^ v5878)
   t68 = (v5982 - v6012)
   t69 = (v6040 - v6012)
   t70 = (v6060 ^ v6010)
   t71 = (v6068 - v6012)
   t72 = (v6093 + v6101)
   t73 = (v6085 - v6101)
   t74 = (v6113 * v5737)
   t75 = (v6121 + v6105)
   t76 = (v6135 >> 0x21)
   t77 = zext<?>(v6146)
   t78 = zext<?>(v6149)
   t79 = (0xffffffffffffffff + v5714)
   t80 = (v6157 & v6159)
   t81 = concat(0x0, ((v6181 == 0) ? 0x1 : 0x0))
   t82 = zext<?>(v6185)
   t83 = (v6133 & v6159)
   t84 = zext<?>(v6209)
   t85 = zext<?>(v6233)
   t86 = (v6234 << 0x21)
   t87 = (v6194 - v6249)
   t88 = (v6251 + v6242)
   t89 = (v6271 - v6249)
   t90 = (v6249 + v6293)
   t91 = -(v6293)
   t92 = (v6309 * v5737)
   t93 = (v6317 + v6301)
   t94 = (v6344 & v6340)
   t95 = (v5705 - v6353)
   t96 = (v6342 - v6353)
   t97 = (v6389 * v5746)
   t98 = (v6397 + v6381)
   t99 = (v6422 - v6012)
  t100 = (v6439 - v6441)
  t101 = (v6443 + v6451)
  t102 = (v6012 + v6486)
  t103 = (v6075 - v6486)
  t104 = (v6424 - v6486)
  t105 = (v6490 + v6518)
  t106 = (v6514 - v6518)
  t107 = (v6530 * v6538)
  t108 = (v6540 + v6522)
  t109 = (v6651 * v6538)
  t110 = (v6659 + v6667)
  t111 = (v6340 & v6690)
  t112 = (v6690 - v6699)
  t113 = (v6707 * v5746)
  t114 = (v6715 + v6699)
  t115 = (v5559 - v6740)
  t116 = (v6756 - v6752)
  t117 = (v6772 + v6764)
  t118 = (v6774 * v6538)
  t119 = (v6800 + v6808)
  t120 = (v6913 * v6538)
  t121 = (v6949 + v6921)
  t122 = (v6965 + v6957)
  t123 = (v6967 + v5661)
  t124 = (v7161 * v7159)
  t125 = (v7167 >> 0x20)
  t126 = (v7176 >> 0x3c)
  t127 = (v7169 >> (zext<64>(extract<7:0>(v7178)) & 0x3f))
  t128 = (v7185 ^ v7163)
  t129 = (v7194 * v7159)
  t130 = (v7201 ^ v7157)
  t131 = (v7212 * v7205)
  t132 = -(v7214)
  t133 = (v7230 * v7205)
  t134 = -(v7232)
  t135 = (v7248 * v7205)
  t136 = -(v7250)
  t137 = (v7266 * v7205)
  t138 = (v7272 ^ v7157)
  t139 = (v7274 ^ v7268)
  t140 = (v7288 * v7205)
  t141 = (v7294 - v7290)
  t142 = extract<63:56>(v2059)
  t143 = extract<55:48>(v2059)
  t144 = extract<47:40>(v2059)
  t145 = extract<39:32>(v2059)
  t146 = extract<31:24>(v2059)
  t147 = extract<23:16>(v2059)
  t148 = extract<15:8>(v2059)
  t149 = extract<63:56>(v2050)
  t150 = extract<55:48>(v2050)
  t151 = extract<47:40>(v2050)
  t152 = extract<39:32>(v2050)
  t153 = extract<31:24>(v2050)
  t154 = extract<23:16>(v2050)
  t155 = extract<15:8>(v2050)
  t156 = extract<63:56>(v2056)
  t157 = extract<55:48>(v2056)
  t158 = extract<47:40>(v2056)
  t159 = extract<39:32>(v2056)
  t160 = extract<31:24>(v2056)
  t161 = extract<23:16>(v2056)
  t162 = extract<15:8>(v2056)
  t163 = extract<63:56>(v2048)
  t164 = extract<55:48>(v2048)
  t165 = extract<47:40>(v2048)
  t166 = extract<39:32>(v2048)
  t167 = extract<31:24>(v2048)
  t168 = extract<23:16>(v2048)
  t169 = extract<15:8>(v2048)
  t170 = extract<63:56>(v2049)
  t171 = extract<55:48>(v2049)
  t172 = extract<47:40>(v2049)
  t173 = extract<39:32>(v2049)
  t174 = extract<31:24>(v2049)
  t175 = extract<23:16>(v2049)
  t176 = extract<15:8>(v2049)
  t177 = extract<63:56>(v2055)
  t178 = extract<55:48>(v2055)
  t179 = extract<47:40>(v2055)
  t180 = extract<39:32>(v2055)
  t181 = extract<31:24>(v2055)
  t182 = extract<23:16>(v2055)
  t183 = extract<15:8>(v2055)
  t184 = extract<63:56>(v2054)
  t185 = extract<55:48>(v2054)
  t186 = extract<47:40>(v2054)
  t187 = extract<39:32>(v2054)
  t188 = extract<31:24>(v2054)
  t189 = extract<23:16>(v2054)
  t190 = extract<15:8>(v2054)
  t191 = extract<63:56>(v2051)
  t192 = extract<55:48>(v2051)
  t193 = extract<47:40>(v2051)
  t194 = extract<39:32>(v2051)
  t195 = extract<31:24>(v2051)
  t196 = extract<23:16>(v2051)
  t197 = extract<15:8>(v2051)
  t198 = extract<63:56>(v2247)
  t199 = extract<55:48>(v2247)
  t200 = extract<47:40>(v2247)
  t201 = extract<39:32>(v2247)
  t202 = extract<31:24>(v2247)
  t203 = extract<23:16>(v2247)
  t204 = extract<15:8>(v2247)
  t205 = extract<63:56>(v2058)
  t206 = extract<55:48>(v2058)
  t207 = extract<47:40>(v2058)
  t208 = extract<39:32>(v2058)
  t209 = extract<31:24>(v2058)
  t210 = extract<23:16>(v2058)
  t211 = extract<15:8>(v2058)
  t212 = extract<63:56>(v2053)
  t213 = extract<55:48>(v2053)
  t214 = extract<47:40>(v2053)
  t215 = extract<39:32>(v2053)
  t216 = extract<31:24>(v2053)
  t217 = extract<23:16>(v2053)
  t218 = extract<15:8>(v2053)
  t219 = extract<63:56>(v2057)
  t220 = extract<55:48>(v2057)
  t221 = extract<47:40>(v2057)
  t222 = extract<39:32>(v2057)
  t223 = extract<31:24>(v2057)
  t224 = extract<23:16>(v2057)
  t225 = extract<15:8>(v2057)
  t226 = extract<63:56>(v2816)
  t227 = extract<55:48>(v2816)
  t228 = extract<47:40>(v2816)
  t229 = extract<39:32>(v2816)
  t230 = extract<31:24>(v2816)
  t231 = extract<23:16>(v2816)
  t232 = extract<15:8>(v2816)
  t233 = extract<63:56>(v2829)
  t234 = extract<55:48>(v2829)
  t235 = extract<47:40>(v2829)
  t236 = extract<39:32>(v2829)
  t237 = extract<31:24>(v2829)
  t238 = extract<23:16>(v2829)
  t239 = extract<15:8>(v2829)
  t240 = extract<63:56>(v2855)
  t241 = extract<55:48>(v2855)
  t242 = extract<47:40>(v2855)
  t243 = extract<39:32>(v2855)
  t244 = extract<31:24>(v2855)
  t245 = extract<23:16>(v2855)
  t246 = extract<15:8>(v2855)
  t247 = extract<63:56>(v2920)
  t248 = extract<55:48>(v2920)
  t249 = extract<47:40>(v2920)
  t250 = extract<39:32>(v2920)
  t251 = extract<31:24>(v2920)
  t252 = extract<23:16>(v2920)
  t253 = extract<15:8>(v2920)
  t254 = extract<63:56>(v2963)
  t255 = extract<55:48>(v2963)
  t256 = extract<47:40>(v2963)
  t257 = extract<39:32>(v2963)
  t258 = extract<31:24>(v2963)
  t259 = extract<23:16>(v2963)
  t260 = extract<15:8>(v2963)
  t261 = extract<63:56>(v2988)
  t262 = extract<55:48>(v2988)
  t263 = extract<47:40>(v2988)
  t264 = extract<39:32>(v2988)
  t265 = extract<31:24>(v2988)
  t266 = extract<23:16>(v2988)
  t267 = extract<15:8>(v2988)
  t268 = extract<63:56>(v3003)
  t269 = extract<55:48>(v3003)
  t270 = extract<47:40>(v3003)
  t271 = extract<39:32>(v3003)
  t272 = extract<31:24>(v3003)
  t273 = extract<23:16>(v3003)
  t274 = extract<15:8>(v3003)
  t275 = extract<63:56>(v3016)
  t276 = extract<55:48>(v3016)
  t277 = extract<47:40>(v3016)
  t278 = extract<39:32>(v3016)
  t279 = extract<31:24>(v3016)
  t280 = extract<23:16>(v3016)
  t281 = extract<15:8>(v3016)
  t282 = extract<63:56>(v3029)
  t283 = extract<55:48>(v3029)
  t284 = extract<47:40>(v3029)
  t285 = extract<39:32>(v3029)
  t286 = extract<31:24>(v3029)
  t287 = extract<23:16>(v3029)
  t288 = extract<15:8>(v3029)
  t289 = extract<63:56>(v3044)
  t290 = extract<55:48>(v3044)
  t291 = extract<47:40>(v3044)
  t292 = extract<39:32>(v3044)
  t293 = extract<31:24>(v3044)
  t294 = extract<23:16>(v3044)
  t295 = extract<15:8>(v3044)
  t296 = extract<63:56>(v4155)
  t297 = extract<55:48>(v4155)
  t298 = extract<47:40>(v4155)
  t299 = extract<39:32>(v4155)
  t300 = extract<31:24>(v4155)
  t301 = extract<23:16>(v4155)
  t302 = extract<15:8>(v4155)
  t303 = extract<63:56>(v5193)
  t304 = extract<55:48>(v5193)
  t305 = extract<47:40>(v5193)
  t306 = extract<39:32>(v5193)
  t307 = extract<31:24>(v5193)
  t308 = extract<23:16>(v5193)
  t309 = extract<15:8>(v5193)
  t310 = extract<63:56>(v5523)
  t311 = extract<55:48>(v5523)
  t312 = extract<47:40>(v5523)
  t313 = extract<39:32>(v5523)
  t314 = extract<31:24>(v5523)
  t315 = extract<23:16>(v5523)
  t316 = extract<15:8>(v5523)
  t317 = (0x1 & extract<31:0>(v5481))
  t318 = extract<63:56>(v5541)
  t319 = extract<55:48>(v5541)
  t320 = extract<47:40>(v5541)
  t321 = extract<39:32>(v5541)
  t322 = extract<31:24>(v5540)
  t323 = extract<23:16>(v5540)
  t324 = extract<15:8>(v5540)
  t325 = extract<63:56>(v5661)
  t326 = extract<55:48>(v5661)
  t327 = extract<47:40>(v5661)
  t328 = extract<39:32>(v5661)
  t329 = extract<31:24>(v5661)
  t330 = extract<23:16>(v5661)
  t331 = extract<15:8>(v5661)
  t332 = extract<63:56>(v5746)
  t333 = extract<55:48>(v5746)
  t334 = extract<47:40>(v5746)
  t335 = extract<39:32>(v5746)
  t336 = extract<31:24>(v5746)
  t337 = extract<23:16>(v5746)
  t338 = extract<15:8>(v5746)
  t339 = extract<63:56>(v5669)
  t340 = extract<55:48>(v5669)
  t341 = extract<47:40>(v5669)
  t342 = extract<39:32>(v5669)
  t343 = extract<31:24>(v5669)
  t344 = extract<23:16>(v5669)
  t345 = extract<15:8>(v5669)
  t346 = extract<63:56>(v5838)
  t347 = extract<55:48>(v5838)
  t348 = extract<47:40>(v5838)
  t349 = extract<39:32>(v5838)
  t350 = extract<31:24>(v5838)
  t351 = extract<23:16>(v5838)
  t352 = extract<15:8>(v5838)
  t353 = extract<63:56>(v5901)
  t354 = extract<55:48>(v5901)
  t355 = extract<47:40>(v5901)
  t356 = extract<39:32>(v5901)
  t357 = extract<31:24>(v5901)
  t358 = extract<23:16>(v5901)
  t359 = extract<15:8>(v5901)
  t360 = (extract<31:0>(v5979) & 0xe5f1e9a1)
  t361 = extract<31:0>(v6137)
  t362 = (v6146 | 0x7ff)
  t363 = (v6161 - v6159)
  t364 = (extract<31:0>(v6183) + extract<31:0>(v6137))
  t365 = (v6161 - v6194)
  t366 = (v6185 - (v6149 + zext<?>(v6203)))
  t367 = extract<63:56>(v6125)
  t368 = extract<55:48>(v6125)
  t369 = extract<47:40>(v6125)
  t370 = extract<39:32>(v6125)
  t371 = extract<31:24>(v6125)
  t372 = extract<23:16>(v6125)
  t373 = extract<15:8>(v6125)
  t374 = (v6209 + 0x7ff)
  t375 = extract<63:56>(v6321)
  t376 = extract<55:48>(v6321)
  t377 = extract<47:40>(v6321)
  t378 = extract<39:32>(v6321)
  t379 = extract<31:24>(v6321)
  t380 = extract<23:16>(v6321)
  t381 = extract<15:8>(v6321)
  t382 = extract<63:56>(v6401)
  t383 = extract<55:48>(v6401)
  t384 = extract<47:40>(v6401)
  t385 = extract<39:32>(v6401)
  t386 = extract<31:24>(v6401)
  t387 = extract<23:16>(v6401)
  t388 = extract<15:8>(v6401)
  t389 = extract<63:56>(v6544)
  t390 = extract<55:48>(v6544)
  t391 = extract<47:40>(v6544)
  t392 = extract<39:32>(v6544)
  t393 = extract<31:24>(v6544)
  t394 = extract<23:16>(v6544)
  t395 = extract<15:8>(v6544)
  t396 = extract<63:56>(v6671)
  t397 = extract<55:48>(v6671)
  t398 = extract<47:40>(v6671)
  t399 = extract<39:32>(v6671)
  t400 = extract<31:24>(v6671)
  t401 = extract<23:16>(v6671)
  t402 = extract<15:8>(v6671)
  t403 = extract<63:56>(v6719)
  t404 = extract<55:48>(v6719)
  t405 = extract<47:40>(v6719)
  t406 = extract<39:32>(v6719)
  t407 = extract<31:24>(v6719)
  t408 = extract<23:16>(v6719)
  t409 = extract<15:8>(v6719)
  t410 = extract<63:56>(v6812)
  t411 = extract<55:48>(v6812)
  t412 = extract<47:40>(v6812)
  t413 = extract<39:32>(v6812)
  t414 = extract<31:24>(v6812)
  t415 = extract<23:16>(v6812)
  t416 = extract<15:8>(v6812)
  t417 = extract<63:56>(v7037)
  t418 = extract<55:48>(v7037)
  t419 = extract<47:40>(v7037)
  t420 = extract<39:32>(v7037)
  t421 = extract<31:24>(v7037)
  t422 = extract<23:16>(v7037)
  t423 = extract<15:8>(v7037)
  t424 = extract<63:56>(v7053)
  t425 = extract<55:48>(v7053)
  t426 = extract<47:40>(v7053)
  t427 = extract<39:32>(v7053)
  t428 = extract<31:24>(v7053)
  t429 = extract<23:16>(v7053)
  t430 = extract<15:8>(v7053)
  t431 = extract<63:56>(v7011)
  t432 = extract<55:48>(v7011)
  t433 = extract<47:40>(v7011)
  t434 = extract<39:32>(v7011)
  t435 = extract<31:24>(v7011)
  t436 = extract<23:16>(v7011)
  t437 = extract<15:8>(v7011)
  t438 = extract<63:56>(v7067)
  t439 = extract<55:48>(v7067)
  t440 = extract<47:40>(v7067)
  t441 = extract<39:32>(v7067)
  t442 = extract<31:24>(v7067)
  t443 = extract<23:16>(v7067)
  t444 = extract<15:8>(v7067)
  t445 = extract<63:56>(v7045)
  t446 = extract<55:48>(v7045)
  t447 = extract<47:40>(v7045)
  t448 = extract<39:32>(v7045)
  t449 = extract<31:24>(v7045)
  t450 = extract<23:16>(v7045)
  t451 = extract<15:8>(v7045)
  t452 = extract<7:0>(v7290)
  t453 = (0x2 * extract<7:0>(v7290))
  t454 = (0x3 * extract<7:0>(v7290))
  t455 = (0x4 * extract<7:0>(v7290))
  t456 = (0x5 * extract<7:0>(v7290))
  t457 = (0x6 * extract<7:0>(v7290))
  t458 = (0x7 * extract<7:0>(v7290))
  t459 = (0x8 * extract<7:0>(v7290))
  t460 = (0x9 * extract<7:0>(v7290))
  t461 = (0xa * extract<7:0>(v7290))
  t462 = (0xb * extract<7:0>(v7290))
  t463 = (0xc * extract<7:0>(v7290))
  t464 = (0xd * extract<7:0>(v7290))
  t465 = (0xe * extract<7:0>(v7290))
  t466 = (0xf * extract<7:0>(v7290))
  t467 = (0x10 * extract<7:0>(v7290))
  t468 = (0x11 * extract<7:0>(v7290))
  t469 = (0x12 * extract<7:0>(v7290))
  t470 = (0x13 * extract<7:0>(v7290))
  t471 = (0x14 * extract<7:0>(v7290))
  t472 = (0x15 * extract<7:0>(v7290))
  t473 = (0x16 * extract<7:0>(v7290))
  t474 = (0x17 * extract<7:0>(v7290))
  t475 = (0x18 * extract<7:0>(v7290))
  t476 = (0x19 * extract<7:0>(v7290))
  t477 = (0x1a * extract<7:0>(v7290))
  t478 = (0x1b * extract<7:0>(v7290))
  t479 = (0x1c * extract<7:0>(v7290))
  t480 = (0x1d * extract<7:0>(v7290))
  t481 = (0x1e * extract<7:0>(v7290))
  t482 = (0x1f * extract<7:0>(v7290))
  t483 = (0x20 * extract<7:0>(v7290))
  t484 = (0x21 * extract<7:0>(v7290))
  t485 = (0x22 * extract<7:0>(v7290))
  t486 = (0x23 * extract<7:0>(v7290))
  t487 = (0x24 * extract<7:0>(v7290))
  t488 = (0x25 * extract<7:0>(v7290))
  t489 = (0x26 * extract<7:0>(v7290))
  t490 = (0x27 * extract<7:0>(v7290))
  t491 = (0x28 * extract<7:0>(v7290))
  t492 = (0x29 * extract<7:0>(v7290))
  t493 = (0x2a * extract<7:0>(v7290))
  t494 = (0x2b * extract<7:0>(v7290))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x180024bea: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180d63ecf: mov rbp, rsp
    rbp = v2770;

    // 0x180d63edd: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x180d63ee8: mov rax, qword ptr [r12 + 8]
    rax = v2059;

    // 0x180d63ef4: mov rax, qword ptr [r12 + 0x38]
    rax = v2050;

    // 0x180d63efd: mov rax, qword ptr [r12 + 0x50]
    rax = v2234;

    // 0x180d63f09: mov rax, qword ptr [r12 + 0x78]
    rax = v2048;

    // 0x180d63f15: mov rdi, qword ptr [r12 + 0x198]
    rdi = v2731;

    // 0x180d63f45: mov rcx, qword ptr [r12 + 0x80]
    rcx = v2049;

    // 0x180d63f63: mov rcx, r13
    rcx = v2941;

    // 0x180d63f76: mov rcx, qword ptr [r12 + 0xa0]
    rcx = v2055;

    // 0x180d63f82: imul rdx, rsi
    rdx = v2955;

    // 0x180d63f89: mov rbx, qword ptr [r12 + 0xb8]
    rbx = v2054;

    // 0x180d63f95: mov rax, qword ptr [r12 + 0xc0]
    rax = v2398;

    // 0x180d63f9d: mov rcx, qword ptr [r12 + 0xc8]
    rcx = v2051;

    // 0x180d63fac: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2247;

    // 0x180d63fb8: mov rcx, qword ptr [r12 + 0x120]
    rcx = v2058;

    // 0x180d63fc7: mov r10, qword ptr [r12 + 0x170]
    r10 = v2411;

    // 0x180d63fcf: mov rcx, qword ptr [r12 + 0x178]
    rcx = v2057;

    // 0x180d6401e: mov rsi, r15
    rsi = v3059;

    // 0x180d64021: xor rsi, r8
    rsi = v3098;

    // 0x180d64028: mov rcx, rsi
    rcx = v3109;

    // 0x180d6402f: mov rdi, rsi
    rdi = v3109;

    // 0x180d64046: mov r11, r15
    r11 = v3059;

    // 0x180d64049: xor r11, r9
    r11 = v3145;

    // 0x180d64050: mov rcx, r11
    rcx = v3156;

    // 0x180d64057: mov rsi, r11
    rsi = v3156;

    // 0x180d64079: mov r9, r15
    r9 = v3059;

    // 0x180d6407c: xor r9, r8
    r9 = v3207;

    // 0x180d64083: mov rcx, r9
    rcx = v3218;

    // 0x180d6408a: mov r11, r9
    r11 = v3218;

    // 0x180d640b8: or rdi, rcx
    rdi = v3249;

    // 0x180d640c5: mov r9, r15
    r9 = v3059;

    // 0x180d640c8: xor r9, r8
    r9 = v3290;

    // 0x180d640cf: mov rcx, r9
    rcx = v3301;

    // 0x180d640d6: mov r11, r9
    r11 = v3301;

    // 0x180d640dd: shr r11, cl
    r11 = v3316;

    // 0x180d640f7: or rcx, rdi
    rcx = v3283;

    // 0x180d64147: sete r14b
    r14 = t1;

    // 0x180d6414b: and r14b, r9b
    r14 = t2;

    // 0x180d64169: sub r14b, dil
    r14 = t2;

    // 0x180d6416c: shl r14b, 6
    r14 = t2;

    // 0x180d64183: mov rsi, rcx
    rsi = v3570;

    // 0x180d64186: mov r10, rcx
    r10 = v3570;

    // 0x180d64189: xor rsi, r8
    rsi = v3572;

    // 0x180d64190: mov rcx, rsi
    rcx = v3585;

    // 0x180d64197: mov rdi, rsi
    rdi = v3585;

    // 0x180d641ae: mov r11, r10
    r11 = v3576;

    // 0x180d641b1: xor r11, r9
    r11 = v3621;

    // 0x180d641b8: mov rcx, r11
    rcx = v3632;

    // 0x180d641bf: mov rsi, r11
    rsi = v3632;

    // 0x180d641e1: mov r9, r10
    r9 = v3576;

    // 0x180d641e4: xor r9, r8
    r9 = v3683;

    // 0x180d641eb: mov rcx, r9
    rcx = v3694;

    // 0x180d641f2: mov r11, r9
    r11 = v3694;

    // 0x180d64209: mov r14, rcx
    r14 = v3725;

    // 0x180d64241: mov r9, r10
    r9 = v3576;

    // 0x180d64244: mov r14, r10
    r14 = v3576;

    // 0x180d6424e: xor r9, r8
    r9 = v3799;

    // 0x180d64255: mov rcx, r9
    rcx = v3823;

    // 0x180d6425c: mov r11, r9
    r11 = v3823;

    // 0x180d64292: mov rdi, rcx
    rdi = v3894;

    // 0x180d64298: mov rcx, r13
    rcx = v3907;

    // 0x180d6429b: sub rcx, rdx
    rcx = v3915;

    // 0x180d6429e: add rdx, r12
    rdx = v3070;

    // 0x180d642a1: mov r11, qword ptr [rbp - 0x20]
    r11 = v2907;

    // 0x180d642a5: imul rcx, r11
    rcx = v3917;

    // 0x180d642b7: mov rdx, qword ptr [rbp - 8]
    rdx = v2868;

    // 0x180d6430c: mov r9, r13
    r9 = v3907;

    // 0x180d6430f: sub r13, r10
    r13 = v3907;

    // 0x180d64312: mov rcx, r12
    rcx = v3070;

    // 0x180d64315: add r10, r12
    r10 = v3070;

    // 0x180d6431c: mov r8, r9
    r8 = v4037;

    // 0x180d6431f: sub r8, rbx
    r8 = v4061;

    // 0x180d64322: add rbx, r12
    rbx = v3070;

    // 0x180d6432d: mov rbx, rdi
    rbx = v3905;

    // 0x180d64334: add rcx, rax
    rcx = v4047;

    // 0x180d6433b: sub r9, rax
    r9 = v4037;

    // 0x180d6433e: mov r12, r9
    r12 = v4126;

    // 0x180d64349: mov rax, qword ptr [rbp - 0x50]
    rax = v2963;

    // 0x180d6434d: shr rax, cl
    rax = t3;

    // 0x180d6435e: mov rdx, r14
    rdx = v3803;

    // 0x180d64361: xor rdx, rax
    rdx = v4173;

    // 0x180d64368: mov rcx, rdx
    rcx = v4184;

    // 0x180d6436f: mov r9, rdx
    r9 = v4184;

    // 0x180d6438d: mov r14, r15
    r14 = v3059;

    // 0x180d64390: xor r14, rsi
    r14 = v4231;

    // 0x180d64397: mov rcx, r14
    rcx = v4242;

    // 0x180d6439e: mov rdx, r14
    rdx = v4242;

    // 0x180d643c6: mov r9, r15
    r9 = v3059;

    // 0x180d643c9: xor r9, rsi
    r9 = v4292;

    // 0x180d643d0: mov rcx, r9
    rcx = v4303;

    // 0x180d643d7: mov r14, r9
    r14 = v4303;

    // 0x180d64402: mov rax, r15
    rax = v3059;

    // 0x180d64405: xor rax, rsi
    rax = v4359;

    // 0x180d6440c: mov rcx, rax
    rcx = v4370;

    // 0x180d64413: mov r14, rax
    r14 = v4370;

    // 0x180d64434: imul r13, r11
    r13 = v4039;

    // 0x180d64438: imul r8, r11
    r8 = v4063;

    // 0x180d64443: imul r12, r11
    r12 = v4134;

    // 0x180d6446c: mov r9, r15
    r9 = v3059;

    // 0x180d64473: xor r9, rax
    r9 = v4491;

    // 0x180d6447a: mov rcx, r9
    rcx = v4513;

    // 0x180d64481: mov r14, r9
    r14 = v4513;

    // 0x180d644b3: mov r8, rax
    r8 = v4584;

    // 0x180d644c4: xor r15, rax
    r15 = v4604;

    // 0x180d644cb: mov rcx, r15
    rcx = v4613;

    // 0x180d644d2: mov r9, r15
    r9 = v4613;

    // 0x180d644ed: mov rcx, r9
    rcx = v4653;

    // 0x180d644f0: sub rcx, rdi
    rcx = v4671;

    // 0x180d6450e: mov r15, qword ptr [rbp - 0x60]
    r15 = v3042;

    // 0x180d64512: mov rsi, r15
    rsi = v4697;

    // 0x180d64515: xor rsi, rax
    rsi = v4695;

    // 0x180d6451c: mov rcx, rsi
    rcx = v4708;

    // 0x180d64523: mov r14, rsi
    r14 = v4708;

    // 0x180d6452d: add rdx, rdi
    rdx = v4460;

    // 0x180d64541: mov rsi, r15
    rsi = v4697;

    // 0x180d64544: xor rsi, rax
    rsi = v4756;

    // 0x180d6454b: mov rcx, rsi
    rcx = v4767;

    // 0x180d64552: mov rdi, rsi
    rdi = v4767;

    // 0x180d6457d: mov rax, r15
    rax = v4697;

    // 0x180d64580: xor rax, r8
    rax = v4823;

    // 0x180d64587: mov rcx, rax
    rcx = v4834;

    // 0x180d6458e: mov rdi, rax
    rdi = v4834;

    // 0x180d645af: mov rbx, qword ptr [rbp - 8]
    rbx = v2868;

    // 0x180d645c6: sub r9, rdx
    r9 = v4912;

    // 0x180d645c9: imul r9, rax
    r9 = v4914;

    // 0x180d645de: mov rax, r15
    rax = v4697;

    // 0x180d645e1: xor rax, rdi
    rax = v4935;

    // 0x180d645e8: mov rcx, rax
    rcx = v4946;

    // 0x180d645ef: mov r8, rax
    r8 = v4946;

    // 0x180d645f9: mov rcx, qword ptr [rbp - 0x68]
    rcx = v3059;

    // 0x180d6462a: mov r10, rcx
    r10 = v5022;

    // 0x180d6463b: mov rsi, r15
    rsi = v4697;

    // 0x180d6463e: xor rsi, rax
    rsi = v5042;

    // 0x180d64645: mov rcx, rsi
    rcx = v5053;

    // 0x180d6464c: mov r8, rsi
    r8 = v5053;

    // 0x180d64660: sub r8, rdx
    r8 = v5093;

    // 0x180d64687: mov r11, rbx
    r11 = v4890;

    // 0x180d64698: mov r15, qword ptr [rbp - 0x30]
    r15 = v2988;

    // 0x180d6469c: mov rsi, r15
    rsi = v5153;

    // 0x180d6469f: xor rsi, rax
    rsi = t4;

    // 0x180d646a2: imul rsi, rax
    rsi = t5;

    // 0x180d646a6: mov rcx, rsi
    rcx = v5164;

    // 0x180d646a9: shr rcx, 0x3c
    rcx = t6;

    // 0x180d646ad: mov r14, rsi
    r14 = v5164;

    // 0x180d646b0: shr r14, 0x20
    r14 = t7;

    // 0x180d646b4: shr r14, cl
    r14 = t8;

    // 0x180d646b7: mov rcx, qword ptr [rbp - 0x18]
    rcx = v3016;

    // 0x180d646bb: mov r8, qword ptr [rbp - 0x28]
    r8 = v4071;

    // 0x180d646bf: mov r10, qword ptr [rbp - 0x98]
    r10 = v4430;

    // 0x180d646ca: xor r14, rsi
    r14 = t9;

    // 0x180d646cd: imul r14, rax
    r14 = t10;

    // 0x180d646db: mov rsi, r15
    rsi = v5153;

    // 0x180d646de: xor rsi, rax
    rsi = t11;

    // 0x180d646e1: imul rsi, rax
    rsi = t12;

    // 0x180d646e5: mov rcx, rsi
    rcx = v5232;

    // 0x180d646e8: shr rcx, 0x3c
    rcx = t13;

    // 0x180d646ec: mov r8, rsi
    r8 = v5232;

    // 0x180d646ef: shr r8, 0x20
    r8 = t14;

    // 0x180d646f3: shr r8, cl
    r8 = t15;

    // 0x180d646f6: xor r8, rsi
    r8 = t16;

    // 0x180d646f9: imul r8, rax
    r8 = t17;

    // 0x180d646fd: xor r8, r14
    r8 = t18;

    // 0x180d6470a: xor rsi, r8
    rsi = t19;

    // 0x180d64717: mov r10, r15
    r10 = v5153;

    // 0x180d6471a: xor r10, rax
    r10 = t20;

    // 0x180d6471d: imul r10, rax
    r10 = t21;

    // 0x180d64721: mov rcx, r10
    rcx = v5299;

    // 0x180d64724: shr rcx, 0x3c
    rcx = t22;

    // 0x180d64728: mov r8, r10
    r8 = v5299;

    // 0x180d6472b: shr r8, 0x20
    r8 = t23;

    // 0x180d6472f: shr r8, cl
    r8 = t24;

    // 0x180d64732: xor r8, r10
    r8 = t25;

    // 0x180d64735: imul r8, rax
    r8 = t26;

    // 0x180d64739: xor r8, r14
    r8 = t27;

    // 0x180d64746: mov r10, r15
    r10 = v5153;

    // 0x180d64749: xor r10, rax
    r10 = t28;

    // 0x180d6474c: imul r10, rax
    r10 = t29;

    // 0x180d64750: mov rcx, r10
    rcx = v5357;

    // 0x180d64753: shr rcx, 0x3c
    rcx = t30;

    // 0x180d64757: mov rbx, r10
    rbx = v5357;

    // 0x180d6475a: shr rbx, 0x20
    rbx = t31;

    // 0x180d6475e: shr rbx, cl
    rbx = t32;

    // 0x180d6476b: xor rcx, r8
    rcx = t33;

    // 0x180d6476e: or rcx, rsi
    rcx = t34;

    // 0x180d64771: xor rbx, r10
    rbx = t35;

    // 0x180d64774: imul rbx, rax
    rbx = t36;

    // 0x180d64778: xor rbx, r14
    rbx = t37;

    // 0x180d64785: xor rax, rbx
    rax = t38;

    // 0x180d6478e: lea r8, [r9 + rdi]
    r8 = v4922;

    // 0x180d64792: lea rsi, [r8 + rdx]
    rsi = v5438;

    // 0x180d647a1: imul rsi, r10
    rsi = v5442;

    // 0x180d647a7: or rax, rcx
    rax = t39;

    // 0x180d647aa: sete bl
    rbx = t40;

    // 0x180d647b7: mov r10, r15
    r10 = v5153;

    // 0x180d647ba: xor r10, rax
    r10 = t41;

    // 0x180d647bd: imul r10, rax
    r10 = t42;

    // 0x180d647c1: mov rcx, r10
    rcx = v5494;

    // 0x180d647c4: shr rcx, 0x3c
    rcx = t43;

    // 0x180d647c8: mov r15, r10
    r15 = v5494;

    // 0x180d647cb: shr r15, 0x20
    r15 = t44;

    // 0x180d647cf: shr r15, cl
    r15 = t45;

    // 0x180d647d2: mov rcx, qword ptr [rbp - 0x80]
    rcx = v4155;

    // 0x180d647d6: mov r13, qword ptr [rbp - 0x10]
    r13 = v4107;

    // 0x180d647da: mov r11, qword ptr [rbp - 0xa0]
    r11 = v4445;

    // 0x180d647e5: and r12d, ebx
    r12 = t46;

    // 0x180d647e8: xor r15, r10
    r15 = t47;

    // 0x180d647eb: imul r15, rax
    r15 = t48;

    // 0x180d647ef: xor r15, r14
    r15 = t49;

    // 0x180d647f2: mov rax, r15
    rax = v5559;

    // 0x180d647f5: sub rax, rdx
    rax = v5566;

    // 0x180d647f8: sub rax, r9
    rax = t50;

    // 0x180d647fb: sub rax, rdi
    rax = v5576;

    // 0x180d647fe: sub rax, rsi
    rax = t51;

    // 0x180d6480b: add rcx, rax
    rcx = t52;

    // 0x180d6480e: add rdx, qword ptr [rbp - 0x90]
    rdx = v2803;

    // 0x180d64828: mov rdi, r12
    rdi = v5541;

    // 0x180d6482f: imul rcx, r12
    rcx = t53;

    // 0x180d64833: add rax, rcx
    rax = t54;

    // 0x180d64836: mov r8, rax
    r8 = v5661;

    // 0x180d6483d: mov rsi, qword ptr [rbp - 8]
    rsi = v2868;

    // 0x180d64849: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v2816;

    // 0x180d64850: mov r14, rdx
    r14 = v5701;

    // 0x180d64853: shr r14, cl
    r14 = t55;

    // 0x180d64856: mov rax, rdx
    rax = v5701;

    // 0x180d64859: mov r11, rdx
    r11 = v5701;

    // 0x180d6485c: sub rax, r14
    rax = t56;

    // 0x180d6485f: mov r13, qword ptr [rbp - 0x20]
    r13 = v5022;

    // 0x180d64863: or r13, qword ptr [rbp - 0x70]
    r13 = v4894;

    // 0x180d64867: mov r10, qword ptr [rbp - 0x58]
    r10 = v2673;

    // 0x180d6486b: mov r12, qword ptr [rbp - 0x18]
    r12 = v5450;

    // 0x180d6486f: or r12, rdi
    r12 = t57;

    // 0x180d64872: mov rcx, r13
    rcx = v5726;

    // 0x180d64875: or rcx, r12
    rcx = t58;

    // 0x180d64878: mov r9, rcx
    r9 = v5746;

    // 0x180d64881: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v4562;

    // 0x180d64892: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v3872;

    // 0x180d648af: or rcx, r9
    rcx = t59;

    // 0x180d648b2: imul rax, rcx
    rax = t60;

    // 0x180d648b6: add rax, r14
    rax = t61;

    // 0x180d648c7: mov rdx, rsi
    rdx = v5682;

    // 0x180d648da: mov rsi, qword ptr [rbp - 0x88]
    rsi = v3029;

    // 0x180d648e1: xor rdi, rsi
    rdi = t62;

    // 0x180d648e4: mov rax, qword ptr [rbp - 0x40]
    rax = v2829;

    // 0x180d648e8: sub rax, rdi
    rax = t63;

    // 0x180d648eb: imul rax, rcx
    rax = t64;

    // 0x180d648ef: add rax, rdi
    rax = t65;

    // 0x180d64903: mov rcx, rax
    rcx = v5922;

    // 0x180d6490a: mov rax, rdx
    rax = v5859;

    // 0x180d64928: mov r9, qword ptr [rbp - 0x50]
    r9 = v2963;

    // 0x180d6492c: and r9d, eax
    r9 = t66;

    // 0x180d64940: mov rax, rsi
    rax = v5878;

    // 0x180d64943: xor rbx, rsi
    rbx = t67;

    // 0x180d64946: sub r9, rbx
    r9 = t68;

    // 0x180d64949: mov rdi, qword ptr [rbp - 0x78]
    rdi = v3905;

    // 0x180d6494d: or rdi, qword ptr [rbp - 0x48]
    rdi = v4584;

    // 0x180d64955: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v2855;

    // 0x180d6495c: sub rcx, rbx
    rcx = t69;

    // 0x180d6495f: sub rcx, r9
    rcx = v6042;

    // 0x180d6496f: xor rsi, rax
    rsi = t70;

    // 0x180d64972: sub rsi, rbx
    rsi = t71;

    // 0x180d64975: mov r8, rsi
    r8 = v6075;

    // 0x180d64978: sub r8, r9
    r8 = v6083;

    // 0x180d6497b: add r9, rbx
    r9 = v6012;

    // 0x180d6497e: imul rcx, r13
    rcx = v6050;

    // 0x180d64982: add r9, rcx
    r9 = t72;

    // 0x180d64985: sub r8, rcx
    r8 = t73;

    // 0x180d64988: imul r8, r12
    r8 = t74;

    // 0x180d6498c: add r8, r9
    r8 = t75;

    // 0x180d6498f: mov r10, r11
    r10 = v5714;

    // 0x180d64992: mov r9, r11
    r9 = v5714;

    // 0x180d64995: shr r9, 0x21
    r9 = t76;

    // 0x180d6499e: mov edx, r9d
    rdx = t77;

    // 0x180d649a1: or edx, ecx
    rdx = t78;

    // 0x180d649a3: lea rcx, [r11 - 1]
    rcx = t79;

    // 0x180d649b1: and rcx, r11
    rcx = t80;

    // 0x180d649b9: setne al
    rax = t81;

    // 0x180d649bc: add eax, r9d
    rax = t82;

    // 0x180d649bf: and r10, r11
    r10 = t83;

    // 0x180d649c5: sbb eax, edx
    rax = t84;

    // 0x180d649c7: mov r9, qword ptr [rbp - 0x58]
    r9 = v2673;

    // 0x180d649d4: add eax, edx
    rax = t85;

    // 0x180d649d6: shl rax, 0x21
    rax = t86;

    // 0x180d649da: mov rdx, qword ptr [rbp - 0x50]
    rdx = v2963;

    // 0x180d649de: sub r10, rdx
    r10 = t87;

    // 0x180d649e1: add r10, rax
    r10 = t88;

    // 0x180d649e8: mov rax, qword ptr [rbp - 0xf0]
    rax = v2920;

    // 0x180d649ef: sub rax, rdx
    rax = t89;

    // 0x180d649f2: sub rax, r10
    rax = v6273;

    // 0x180d649f5: imul rax, r13
    rax = v6281;

    // 0x180d649f9: add rax, r10
    rax = v6289;

    // 0x180d649fc: add rdx, rax
    rdx = t90;

    // 0x180d649ff: neg rax
    rax = t91;

    // 0x180d64a02: imul rax, r12
    rax = t92;

    // 0x180d64a06: add rax, rdx
    rax = t93;

    // 0x180d64a17: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v3003;

    // 0x180d64a1e: mov rax, rdx
    rax = v6342;

    // 0x180d64a21: and rax, rcx
    rax = t94;

    // 0x180d64a24: add rax, qword ptr [rbp - 0x68]
    rax = v6346;

    // 0x180d64a28: sub r14, rax
    r14 = t95;

    // 0x180d64a2f: sub rdx, rax
    rdx = t96;

    // 0x180d64a32: add rax, r14
    rax = v6353;

    // 0x180d64a35: sub rdx, r14
    rdx = v6373;

    // 0x180d64a38: imul rdx, qword ptr [rbp - 0x10]
    rdx = t97;

    // 0x180d64a3d: add rdx, rax
    rdx = t98;

    // 0x180d64a47: mov r14, r9
    r14 = v6218;

    // 0x180d64a4a: mov r10, qword ptr [rbp - 0x88]
    r10 = v3029;

    // 0x180d64a51: sub r10, rbx
    r10 = t99;

    // 0x180d64a54: or r13, qword ptr [rbp - 0x48]
    r13 = v5726;

    // 0x180d64a58: mov rdi, qword ptr [rbp - 0x80]
    rdi = v4155;

    // 0x180d64a5c: mov r9, qword ptr [rbp - 0x38]
    r9 = v5922;

    // 0x180d64a60: sub rdi, r9
    rdi = t100;

    // 0x180d64a6d: add rdi, r12
    rdi = t101;

    // 0x180d64a70: mov rdx, qword ptr [rbp - 0x78]
    rdx = v3905;

    // 0x180d64a94: or rdx, r13
    rdx = v6432;

    // 0x180d64a97: imul rdx, r10
    rdx = v6424;

    // 0x180d64a9b: add rbx, rdx
    rbx = t102;

    // 0x180d64a9e: sub rsi, rdx
    rsi = t103;

    // 0x180d64aa1: sub r10, rdx
    r10 = t104;

    // 0x180d64aa4: mov rdx, r10
    rdx = v6506;

    // 0x180d64aa7: mov r11, qword ptr [rbp - 0x18]
    r11 = v5450;

    // 0x180d64aab: imul rsi, r11
    rsi = v6498;

    // 0x180d64aaf: add rbx, rsi
    rbx = t105;

    // 0x180d64ab2: sub rdx, rsi
    rdx = t106;

    // 0x180d64ab5: mov r10, qword ptr [rbp - 0x28]
    r10 = v5541;

    // 0x180d64ab9: imul rdx, r10
    rdx = t107;

    // 0x180d64abd: add rdx, rbx
    rdx = t108;

    // 0x180d64ac7: add r9, rdi
    r9 = v6441;

    // 0x180d64aca: mov rsi, qword ptr [rbp - 0x60]
    rsi = v3042;

    // 0x180d64ad1: mov rdx, r9
    rdx = v6563;

    // 0x180d64ad7: mov r9, qword ptr [rbp - 0x40]
    r9 = v5946;

    // 0x180d64ade: imul r13, rsi
    r13 = v6583;

    // 0x180d64af2: add rdi, qword ptr [rbp - 8]
    rdi = v5991;

    // 0x180d64afc: imul rdx, r11
    rdx = v6615;

    // 0x180d64b03: add rdi, rdx
    rdi = v6647;

    // 0x180d64b06: imul rsi, r10
    rsi = t109;

    // 0x180d64b0a: add rdi, rsi
    rdi = t110;

    // 0x180d64b14: mov rdx, qword ptr [rbp - 0xf8]
    rdx = v3044;

    // 0x180d64b1b: and rcx, rdx
    rcx = t111;

    // 0x180d64b1e: add rcx, qword ptr [rbp - 0xd0]
    rcx = v6692;

    // 0x180d64b25: sub rdx, rcx
    rdx = t112;

    // 0x180d64b28: imul rdx, qword ptr [rbp - 0x10]
    rdx = t113;

    // 0x180d64b2d: add rdx, rcx
    rdx = t114;

    // 0x180d64b41: mov rsi, qword ptr [rbp - 0xc8]
    rsi = v4653;

    // 0x180d64b4b: mov rdi, qword ptr [rbp - 0x70]
    rdi = v4894;

    // 0x180d64b4f: imul rcx, rdi
    rcx = v6742;

    // 0x180d64b53: sub r15, rsi
    r15 = t115;

    // 0x180d64b56: sub r15, rcx
    r15 = t116;

    // 0x180d64b63: add rdx, r15
    rdx = t117;

    // 0x180d64b7d: imul rdx, r10
    rdx = t118;

    // 0x180d64b81: add rcx, rdx
    rcx = t119;

    // 0x180d64b8b: add r8, qword ptr [rbp - 0x100]
    r8 = v2842;

    // 0x180d64b9c: lea rdx, [rax + rcx]
    rdx = v6839;

    // 0x180d64ba5: sub rax, rdx
    rax = v6475;

    // 0x180d64bb2: add rsi, rax
    rsi = v6855;

    // 0x180d64bb5: imul rsi, rdi
    rsi = v6857;

    // 0x180d64bce: sub rax, rdi
    rax = v6869;

    // 0x180d64bd1: mov r9, r11
    r9 = v6516;

    // 0x180d64bd4: imul r9, rax
    r9 = v6891;

    // 0x180d64bdb: add rax, rcx
    rax = v6839;

    // 0x180d64bde: imul rax, r10
    rax = t120;

    // 0x180d64be2: add rdx, r8
    rdx = v6831;

    // 0x180d64be8: add rdx, rdi
    rdx = v6933;

    // 0x180d64bee: add rdx, rax
    rdx = t121;

    // 0x180d64bfb: add rax, rdx
    rax = t122;

    // 0x180d64bfe: add rax, qword ptr [rbp - 0x30]
    rax = t123;

    // 0x180d64c02: mov r12, r14
    r12 = v6420;

    // 0x180d64c0c: pop rbp
    rbp = v2057;

    // 0x180394404: mov rsp, r12
    rsp = v6983;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v5838;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v5901;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v6125;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v6321;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v6401;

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
    rsi = v6544;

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
    rax = v6671;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v6719;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x18019f203: mov rdi, rcx
    rdi = v7025;

    // 0x18019f210: mov r8, rcx
    r8 = v7025;

    // 0x18019f213: imul r8, rax
    r8 = t124;

    // 0x18019f217: mov r14, r8
    r14 = v7163;

    // 0x18019f21a: shr r14, 0x20
    r14 = t125;

    // 0x18019f21e: mov rcx, r8
    rcx = v7163;

    // 0x18019f221: shr rcx, 0x3c
    rcx = t126;

    // 0x18019f225: shr r14, cl
    r14 = t127;

    // 0x18019f228: mov rsi, rdx
    rsi = v7027;

    // 0x18019f22b: xor r14, r8
    r14 = t128;

    // 0x18019f22e: imul r14, rax
    r14 = t129;

    // 0x18019f232: xor r14, rdi
    r14 = t130;

    // 0x18019f23f: imul rax, r14
    rax = t131;

    // 0x18019f24a: neg rax
    rax = t132;

    // 0x18019f24d: mov rcx, qword ptr [rcx + rax]
    rcx = 0x0;

    // 0x18019f25b: imul rax, r14
    rax = t133;

    // 0x18019f266: neg rax
    rax = t134;

    // 0x18019f269: mov rbx, qword ptr [rdx + rax]
    rbx = 0x0;

    // 0x18019f277: imul rax, r14
    rax = t135;

    // 0x18019f282: neg rax
    rax = t136;

    // 0x18019f285: mov rdx, qword ptr [rdx + rax]
    rdx = 0x0;

    // 0x18019f293: imul rax, r14
    rax = t137;

    // 0x18019f2a1: xor r8, rdi
    r8 = t138;

    // 0x18019f2a4: xor r8, rax
    r8 = t139;

    // 0x18019f2b1: imul rax, r14
    rax = t140;

    // 0x18019f2bc: sub r9, rax
    r9 = t141;

    // 0x18019f2bf: call r9
    rsp = 0x7fff001fefa8;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t142;
    *(uint8_t*)0x7fff001fee4e = t143;
    *(uint8_t*)0x7fff001fee4d = t144;
    *(uint8_t*)0x7fff001fee4c = t145;
    *(uint8_t*)0x7fff001fee4b = t146;
    *(uint8_t*)0x7fff001fee4a = t147;
    *(uint8_t*)0x7fff001fee49 = t148;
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
    *(uint8_t*)0x7fff001fee7f = t149;
    *(uint8_t*)0x7fff001fee7e = t150;
    *(uint8_t*)0x7fff001fee7d = t151;
    *(uint8_t*)0x7fff001fee7c = t152;
    *(uint8_t*)0x7fff001fee7b = t153;
    *(uint8_t*)0x7fff001fee7a = t154;
    *(uint8_t*)0x7fff001fee79 = t155;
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
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t156;
    *(uint8_t*)0x7fff001fee26 = t157;
    *(uint8_t*)0x7fff001fee25 = t158;
    *(uint8_t*)0x7fff001fee24 = t159;
    *(uint8_t*)0x7fff001fee23 = t160;
    *(uint8_t*)0x7fff001fee22 = t161;
    *(uint8_t*)0x7fff001fee21 = t162;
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
    *(uint8_t*)0x7fff001feebf = t163;
    *(uint8_t*)0x7fff001feebe = t164;
    *(uint8_t*)0x7fff001feebd = t165;
    *(uint8_t*)0x7fff001feebc = t166;
    *(uint8_t*)0x7fff001feebb = t167;
    *(uint8_t*)0x7fff001feeba = t168;
    *(uint8_t*)0x7fff001feeb9 = t169;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t170;
    *(uint8_t*)0x7fff001feec6 = t171;
    *(uint8_t*)0x7fff001feec5 = t172;
    *(uint8_t*)0x7fff001feec4 = t173;
    *(uint8_t*)0x7fff001feec3 = t174;
    *(uint8_t*)0x7fff001feec2 = t175;
    *(uint8_t*)0x7fff001feec1 = t176;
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
    *(uint8_t*)0x7fff001feee7 = t177;
    *(uint8_t*)0x7fff001feee6 = t178;
    *(uint8_t*)0x7fff001feee5 = t179;
    *(uint8_t*)0x7fff001feee4 = t180;
    *(uint8_t*)0x7fff001feee3 = t181;
    *(uint8_t*)0x7fff001feee2 = t182;
    *(uint8_t*)0x7fff001feee1 = t183;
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
    *(uint8_t*)0x7fff001feeff = t184;
    *(uint8_t*)0x7fff001feefe = t185;
    *(uint8_t*)0x7fff001feefd = t186;
    *(uint8_t*)0x7fff001feefc = t187;
    *(uint8_t*)0x7fff001feefb = t188;
    *(uint8_t*)0x7fff001feefa = t189;
    *(uint8_t*)0x7fff001feef9 = t190;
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
    *(uint8_t*)0x7fff001fef0f = t191;
    *(uint8_t*)0x7fff001fef0e = t192;
    *(uint8_t*)0x7fff001fef0d = t193;
    *(uint8_t*)0x7fff001fef0c = t194;
    *(uint8_t*)0x7fff001fef0b = t195;
    *(uint8_t*)0x7fff001fef0a = t196;
    *(uint8_t*)0x7fff001fef09 = t197;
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
    *(uint8_t*)0x7fff001fef37 = t198;
    *(uint8_t*)0x7fff001fef36 = t199;
    *(uint8_t*)0x7fff001fef35 = t200;
    *(uint8_t*)0x7fff001fef34 = t201;
    *(uint8_t*)0x7fff001fef33 = t202;
    *(uint8_t*)0x7fff001fef32 = t203;
    *(uint8_t*)0x7fff001fef31 = t204;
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
    *(uint8_t*)0x7fff001fef67 = t205;
    *(uint8_t*)0x7fff001fef66 = t206;
    *(uint8_t*)0x7fff001fef65 = t207;
    *(uint8_t*)0x7fff001fef64 = t208;
    *(uint8_t*)0x7fff001fef63 = t209;
    *(uint8_t*)0x7fff001fef62 = t210;
    *(uint8_t*)0x7fff001fef61 = t211;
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
    *(uint8_t*)0x7fff001fef7f = t212;
    *(uint8_t*)0x7fff001fef7e = t213;
    *(uint8_t*)0x7fff001fef7d = t214;
    *(uint8_t*)0x7fff001fef7c = t215;
    *(uint8_t*)0x7fff001fef7b = t216;
    *(uint8_t*)0x7fff001fef7a = t217;
    *(uint8_t*)0x7fff001fef79 = t218;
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
    *(uint8_t*)0x7fff001fefbf = t219;
    *(uint8_t*)0x7fff001fefbe = t220;
    *(uint8_t*)0x7fff001fefbd = t221;
    *(uint8_t*)0x7fff001fefbc = t222;
    *(uint8_t*)0x7fff001fefbb = t223;
    *(uint8_t*)0x7fff001fefba = t224;
    *(uint8_t*)0x7fff001fefb9 = t225;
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

    // 0x1803d3aca: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x180024bfb: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x180024c0c: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x180d63ece: push rbp
    *(uint8_t*)0x7fff001fee37 = t219;
    *(uint8_t*)0x7fff001fee36 = t220;
    *(uint8_t*)0x7fff001fee35 = t221;
    *(uint8_t*)0x7fff001fee34 = t222;
    *(uint8_t*)0x7fff001fee33 = t223;
    *(uint8_t*)0x7fff001fee32 = t224;
    *(uint8_t*)0x7fff001fee31 = t225;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180d63ed9: mov qword ptr [rbp - 0x58], r12
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x7f;
    *(uint8_t*)0x7fff001feddc = 0xff;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x1f;
    *(uint8_t*)0x7fff001fedd9 = 0xee;
    *(uint64_t*)0x7fff001fedd8 = v2673;

    // 0x180d63ee1: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0xc4;
    *(uint8_t*)0x7fff001feda6 = 0x76;
    *(uint8_t*)0x7fff001feda5 = 0xea;
    *(uint8_t*)0x7fff001feda4 = 0x35;
    *(uint8_t*)0x7fff001feda3 = 0xc7;
    *(uint8_t*)0x7fff001feda2 = 0xb9;
    *(uint8_t*)0x7fff001feda1 = 0xbd;
    *(uint64_t*)0x7fff001feda0 = v2803;

    // 0x180d63eed: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = t226;
    *(uint8_t*)0x7fff001fed5e = t227;
    *(uint8_t*)0x7fff001fed5d = t228;
    *(uint8_t*)0x7fff001fed5c = t229;
    *(uint8_t*)0x7fff001fed5b = t230;
    *(uint8_t*)0x7fff001fed5a = t231;
    *(uint8_t*)0x7fff001fed59 = t232;
    *(uint64_t*)0x7fff001fed58 = v2816;

    // 0x180d63ef9: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t233;
    *(uint8_t*)0x7fff001fedf6 = t234;
    *(uint8_t*)0x7fff001fedf5 = t235;
    *(uint8_t*)0x7fff001fedf4 = t236;
    *(uint8_t*)0x7fff001fedf3 = t237;
    *(uint8_t*)0x7fff001fedf2 = t238;
    *(uint8_t*)0x7fff001fedf1 = t239;
    *(uint64_t*)0x7fff001fedf0 = v2829;

    // 0x180d63f02: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x1;
    *(uint8_t*)0x7fff001fed33 = 0x7f;
    *(uint8_t*)0x7fff001fed32 = 0xff;
    *(uint8_t*)0x7fff001fed31 = 0xb6;
    *(uint64_t*)0x7fff001fed30 = v2842;

    // 0x180d63f0e: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = t240;
    *(uint8_t*)0x7fff001fed56 = t241;
    *(uint8_t*)0x7fff001fed55 = t242;
    *(uint8_t*)0x7fff001fed54 = t243;
    *(uint8_t*)0x7fff001fed53 = t244;
    *(uint8_t*)0x7fff001fed52 = t245;
    *(uint8_t*)0x7fff001fed51 = t246;
    *(uint64_t*)0x7fff001fed50 = v2855;

    // 0x180d63f36: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x56c44aa89a121a14;

    // 0x180d63f39: mov qword ptr [rbp - 8], rdi
    *(uint64_t*)0x7fff001fee28 = v2868;

    // 0x180d63f41: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v2907;

    // 0x180d63f4d: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = t247;
    *(uint8_t*)0x7fff001fed46 = t248;
    *(uint8_t*)0x7fff001fed45 = t249;
    *(uint8_t*)0x7fff001fed44 = t250;
    *(uint8_t*)0x7fff001fed43 = t251;
    *(uint8_t*)0x7fff001fed42 = t252;
    *(uint8_t*)0x7fff001fed41 = t253;
    *(uint64_t*)0x7fff001fed40 = v2920;

    // 0x180d63f7e: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = t254;
    *(uint8_t*)0x7fff001fede6 = t255;
    *(uint8_t*)0x7fff001fede5 = t256;
    *(uint8_t*)0x7fff001fede4 = t257;
    *(uint8_t*)0x7fff001fede3 = t258;
    *(uint8_t*)0x7fff001fede2 = t259;
    *(uint8_t*)0x7fff001fede1 = t260;
    *(uint64_t*)0x7fff001fede0 = v2963;

    // 0x180d63f91: mov qword ptr [rbp - 0x30], rbx
    *(uint8_t*)0x7fff001fee07 = t261;
    *(uint8_t*)0x7fff001fee06 = t262;
    *(uint8_t*)0x7fff001fee05 = t263;
    *(uint8_t*)0x7fff001fee04 = t264;
    *(uint8_t*)0x7fff001fee03 = t265;
    *(uint8_t*)0x7fff001fee02 = t266;
    *(uint8_t*)0x7fff001fee01 = t267;
    *(uint64_t*)0x7fff001fee00 = v2988;

    // 0x180d63fa5: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = t268;
    *(uint8_t*)0x7fff001fed4e = t269;
    *(uint8_t*)0x7fff001fed4d = t270;
    *(uint8_t*)0x7fff001fed4c = t271;
    *(uint8_t*)0x7fff001fed4b = t272;
    *(uint8_t*)0x7fff001fed4a = t273;
    *(uint8_t*)0x7fff001fed49 = t274;
    *(uint64_t*)0x7fff001fed48 = v3003;

    // 0x180d63fb4: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t275;
    *(uint8_t*)0x7fff001fee1e = t276;
    *(uint8_t*)0x7fff001fee1d = t277;
    *(uint8_t*)0x7fff001fee1c = t278;
    *(uint8_t*)0x7fff001fee1b = t279;
    *(uint8_t*)0x7fff001fee1a = t280;
    *(uint8_t*)0x7fff001fee19 = t281;
    *(uint64_t*)0x7fff001fee18 = v3016;

    // 0x180d63fc0: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = t282;
    *(uint8_t*)0x7fff001fedae = t283;
    *(uint8_t*)0x7fff001fedad = t284;
    *(uint8_t*)0x7fff001fedac = t285;
    *(uint8_t*)0x7fff001fedab = t286;
    *(uint8_t*)0x7fff001fedaa = t287;
    *(uint8_t*)0x7fff001feda9 = t288;
    *(uint64_t*)0x7fff001feda8 = v3029;

    // 0x180d63fd7: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = t289;
    *(uint8_t*)0x7fff001fed3e = t290;
    *(uint8_t*)0x7fff001fed3d = t291;
    *(uint8_t*)0x7fff001fed3c = t292;
    *(uint8_t*)0x7fff001fed3b = t293;
    *(uint8_t*)0x7fff001fed3a = t294;
    *(uint8_t*)0x7fff001fed39 = t295;
    *(uint64_t*)0x7fff001fed38 = v3044;

    // 0x180d64106: mov qword ptr [rbp - 0x60], r10
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v3042;

    // 0x180d64114: cmp cl, r8b
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d6411f: cmp dil, r8b
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d6414e: cmp r8b, r11b
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d6415b: test dil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d6420c: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = 0xce;
    *(uint8_t*)0x7fff001fed76 = 0x3e;
    *(uint8_t*)0x7fff001fed75 = 0xb3;
    *(uint8_t*)0x7fff001fed74 = 0x77;
    *(uint8_t*)0x7fff001fed73 = 0x18;
    *(uint8_t*)0x7fff001fed72 = 0xd8;
    *(uint8_t*)0x7fff001fed71 = 0x43;
    *(uint64_t*)0x7fff001fed70 = v3725;

    // 0x180d6422a: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v3765;

    // 0x180d64247: mov qword ptr [rbp - 0xd0], r10
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v3576;

    // 0x180d6427d: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = 0x9b;
    *(uint8_t*)0x7fff001fed7e = 0xd1;
    *(uint8_t*)0x7fff001fed7d = 0xdf;
    *(uint8_t*)0x7fff001fed7c = 0x17;
    *(uint8_t*)0x7fff001fed7b = 0xde;
    *(uint8_t*)0x7fff001fed7a = 0xd5;
    *(uint8_t*)0x7fff001fed79 = 0xa5;
    *(uint64_t*)0x7fff001fed78 = v3872;

    // 0x180d642a9: mov qword ptr [rcx + rdx], rbx
    *(uint8_t*)0x7fff001fed27 = t261;
    *(uint8_t*)0x7fff001fed26 = t262;
    *(uint8_t*)0x7fff001fed25 = t263;
    *(uint8_t*)0x7fff001fed24 = t264;
    *(uint8_t*)0x7fff001fed23 = t265;
    *(uint8_t*)0x7fff001fed22 = t266;
    *(uint8_t*)0x7fff001fed21 = t267;
    *(uint64_t*)0x7fff001fed20 = v2988;

    // 0x180d64325: mov qword ptr [rbp - 0x28], rbx
    *(uint64_t*)0x7fff001fee08 = v4071;

    // 0x180d64330: mov qword ptr [rbp - 0x78], rdi
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v3905;

    // 0x180d64337: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v4107;

    // 0x180d64350: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t296;
    *(uint8_t*)0x7fff001fedb6 = t297;
    *(uint8_t*)0x7fff001fedb5 = t298;
    *(uint8_t*)0x7fff001fedb4 = t299;
    *(uint8_t*)0x7fff001fedb3 = t300;
    *(uint8_t*)0x7fff001fedb2 = t301;
    *(uint8_t*)0x7fff001fedb1 = t302;
    *(uint64_t*)0x7fff001fedb0 = v4155;

    // 0x180d6443c: mov qword ptr [rbp - 0x98], r8
    *(uint8_t*)0x7fff001fed9f = 0xff;
    *(uint8_t*)0x7fff001fed9e = 0xff;
    *(uint8_t*)0x7fff001fed9d = 0xff;
    *(uint8_t*)0x7fff001fed9c = 0xff;
    *(uint8_t*)0x7fff001fed9b = 0xff;
    *(uint8_t*)0x7fff001fed9a = 0xff;
    *(uint8_t*)0x7fff001fed99 = 0xff;
    *(uint64_t*)0x7fff001fed98 = v4430;

    // 0x180d64447: mov qword ptr [rbp - 0xa0], r12
    *(uint8_t*)0x7fff001fed97 = 0xff;
    *(uint8_t*)0x7fff001fed96 = 0xff;
    *(uint8_t*)0x7fff001fed95 = 0xff;
    *(uint8_t*)0x7fff001fed94 = 0xff;
    *(uint8_t*)0x7fff001fed93 = 0xff;
    *(uint8_t*)0x7fff001fed92 = 0xff;
    *(uint8_t*)0x7fff001fed91 = 0xff;
    *(uint64_t*)0x7fff001fed90 = v4445;

    // 0x180d64457: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0xf9;
    *(uint8_t*)0x7fff001fed86 = 0x57;
    *(uint8_t*)0x7fff001fed85 = 0x5d;
    *(uint8_t*)0x7fff001fed84 = 0xf7;
    *(uint8_t*)0x7fff001fed83 = 0xeb;
    *(uint8_t*)0x7fff001fed82 = 0xee;
    *(uint8_t*)0x7fff001fed81 = 0xff;
    *(uint64_t*)0x7fff001fed80 = v4471;

    // 0x180d6446f: mov qword ptr [rbp - 0x68], r15
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v3059;

    // 0x180d644a2: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0x6;
    *(uint8_t*)0x7fff001fed8e = 0x4c;
    *(uint8_t*)0x7fff001fed8d = 0x32;
    *(uint8_t*)0x7fff001fed8c = 0xa2;
    *(uint8_t*)0x7fff001fed8b = 0x8e;
    *(uint8_t*)0x7fff001fed8a = 0x7d;
    *(uint8_t*)0x7fff001fed89 = 0xb6;
    *(uint64_t*)0x7fff001fed88 = v4562;

    // 0x180d644b6: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v4584;

    // 0x180d644e6: mov qword ptr [rbp - 0xc8], r9
    *(uint8_t*)0x7fff001fed6f = 0x7f;
    *(uint8_t*)0x7fff001fed6e = 0x26;
    *(uint8_t*)0x7fff001fed6d = 0x9e;
    *(uint8_t*)0x7fff001fed6c = 0xdd;
    *(uint8_t*)0x7fff001fed6b = 0x80;
    *(uint8_t*)0x7fff001fed6a = 0xf5;
    *(uint8_t*)0x7fff001fed69 = 0x1a;
    *(uint64_t*)0x7fff001fed68 = v4653;

    // 0x180d645b8: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v4894;

    // 0x180d64619: cmp r8, rax
    *(bytes<0>*)<sym> = 0x65ac7271153a91b5;

    // 0x180d6462d: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5022;

    // 0x180d64684: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x1bdcdd03492215da;

    // 0x180d646c6: mov qword ptr [r10 + r8], rcx
    *(uint8_t*)0x7fff001fed27 = t303;
    *(uint8_t*)0x7fff001fed26 = t304;
    *(uint8_t*)0x7fff001fed25 = t305;
    *(uint8_t*)0x7fff001fed24 = t306;
    *(uint8_t*)0x7fff001fed23 = t307;
    *(uint8_t*)0x7fff001fed22 = t308;
    *(uint8_t*)0x7fff001fed21 = t309;
    *(uint64_t*)0x7fff001fed20 = v5193;

    // 0x180d6479d: mov qword ptr [rbp - 0x18], r10
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5450;

    // 0x180d647e1: mov qword ptr [r11 + r13], rcx
    *(uint8_t*)0x7fff001fed27 = t310;
    *(uint8_t*)0x7fff001fed26 = t311;
    *(uint8_t*)0x7fff001fed25 = t312;
    *(uint8_t*)0x7fff001fed24 = t313;
    *(uint8_t*)0x7fff001fed23 = t314;
    *(uint8_t*)0x7fff001fed22 = t315;
    *(uint8_t*)0x7fff001fed21 = t316;
    *(uint64_t*)0x7fff001fed20 = v5523;

    // 0x180d647e5: and r12d, ebx
    *(bytes<0>*)<sym> = t317;

    // 0x180d6482b: mov qword ptr [rbp - 0x28], r12
    *(uint8_t*)0x7fff001fee0f = t318;
    *(uint8_t*)0x7fff001fee0e = t319;
    *(uint8_t*)0x7fff001fee0d = t320;
    *(uint8_t*)0x7fff001fee0c = t321;
    *(uint8_t*)0x7fff001fee0b = t322;
    *(uint8_t*)0x7fff001fee0a = t323;
    *(uint8_t*)0x7fff001fee09 = t324;
    *(uint64_t*)0x7fff001fee08 = v5541;

    // 0x180d64839: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t325;
    *(uint8_t*)0x7fff001fee06 = t326;
    *(uint8_t*)0x7fff001fee05 = t327;
    *(uint8_t*)0x7fff001fee04 = t328;
    *(uint8_t*)0x7fff001fee03 = t329;
    *(uint8_t*)0x7fff001fee02 = t330;
    *(uint8_t*)0x7fff001fee01 = t331;
    *(uint64_t*)0x7fff001fee00 = v5661;

    // 0x180d6487b: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t332;
    *(uint8_t*)0x7fff001fee26 = t333;
    *(uint8_t*)0x7fff001fee25 = t334;
    *(uint8_t*)0x7fff001fee24 = t335;
    *(uint8_t*)0x7fff001fee23 = t336;
    *(uint8_t*)0x7fff001fee22 = t337;
    *(uint8_t*)0x7fff001fee21 = t338;
    *(uint64_t*)0x7fff001fee20 = v5746;

    // 0x180d648ac: mov qword ptr [r10], r8
    *(uint8_t*)0x7fff001fee47 = t339;
    *(uint8_t*)0x7fff001fee46 = t340;
    *(uint8_t*)0x7fff001fee45 = t341;
    *(uint8_t*)0x7fff001fee44 = t342;
    *(uint8_t*)0x7fff001fee43 = t343;
    *(uint8_t*)0x7fff001fee42 = t344;
    *(uint8_t*)0x7fff001fee41 = t345;
    *(uint64_t*)0x7fff001fee40 = v5669;

    // 0x180d648b9: mov qword ptr [r10 + 8], rax
    *(uint8_t*)0x7fff001fee4f = t346;
    *(uint8_t*)0x7fff001fee4e = t347;
    *(uint8_t*)0x7fff001fee4d = t348;
    *(uint8_t*)0x7fff001fee4c = t349;
    *(uint8_t*)0x7fff001fee4b = t350;
    *(uint8_t*)0x7fff001fee4a = t351;
    *(uint8_t*)0x7fff001fee49 = t352;
    *(uint64_t*)0x7fff001fee48 = v5838;

    // 0x180d648f2: mov qword ptr [r10 + 0x38], rax
    *(uint8_t*)0x7fff001fee7f = t353;
    *(uint8_t*)0x7fff001fee7e = t354;
    *(uint8_t*)0x7fff001fee7d = t355;
    *(uint8_t*)0x7fff001fee7c = t356;
    *(uint8_t*)0x7fff001fee7b = t357;
    *(uint8_t*)0x7fff001fee7a = t358;
    *(uint8_t*)0x7fff001fee79 = t359;
    *(uint64_t*)0x7fff001fee78 = v5901;

    // 0x180d64906: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x8a;
    *(uint8_t*)0x7fff001fedfe = 0x9f;
    *(uint8_t*)0x7fff001fedfd = 0x27;
    *(uint8_t*)0x7fff001fedfc = 0x88;
    *(uint8_t*)0x7fff001fedfb = 0x7a;
    *(uint8_t*)0x7fff001fedfa = 0x85;
    *(uint8_t*)0x7fff001fedf9 = 0xe9;
    *(uint64_t*)0x7fff001fedf8 = v5922;

    // 0x180d6491a: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = 0x3f;
    *(uint8_t*)0x7fff001fedf6 = 0x20;
    *(uint8_t*)0x7fff001fedf5 = 0xb1;
    *(uint8_t*)0x7fff001fedf4 = 0xd6;
    *(uint8_t*)0x7fff001fedf3 = 0xf5;
    *(uint8_t*)0x7fff001fedf2 = 0xd9;
    *(uint8_t*)0x7fff001fedf1 = 0xb7;
    *(uint64_t*)0x7fff001fedf0 = v5946;

    // 0x180d6492c: and r9d, eax
    *(bytes<0>*)<sym> = t360;

    // 0x180d6493c: mov qword ptr [rbp - 8], rbx
    *(uint8_t*)0x7fff001fee2f = 0xb9;
    *(uint8_t*)0x7fff001fee2e = 0xbc;
    *(uint8_t*)0x7fff001fee2d = 0xa9;
    *(uint8_t*)0x7fff001fee2c = 0xba;
    *(uint8_t*)0x7fff001fee2b = 0x1;
    *(uint8_t*)0x7fff001fee2a = 0xdc;
    *(uint8_t*)0x7fff001fee29 = 0xb0;
    *(uint64_t*)0x7fff001fee28 = v5991;

    // 0x180d6499e: mov edx, r9d
    *(bytes<0>*)<sym> = t361;

    // 0x180d649a1: or edx, ecx
    *(bytes<0>*)<sym> = t362;

    // 0x180d649b6: cmp rcx, r11
    *(bytes<0>*)<sym> = t363;

    // 0x180d649bc: add eax, r9d
    *(bytes<0>*)<sym> = t364;

    // 0x180d649c2: cmp rcx, r10
    *(bytes<0>*)<sym> = t365;

    // 0x180d649c5: sbb eax, edx
    *(bytes<0>*)<sym> = t366;

    // 0x180d649cb: mov qword ptr [r9 + 0x78], r8
    *(uint8_t*)0x7fff001feebf = t367;
    *(uint8_t*)0x7fff001feebe = t368;
    *(uint8_t*)0x7fff001feebd = t369;
    *(uint8_t*)0x7fff001feebc = t370;
    *(uint8_t*)0x7fff001feebb = t371;
    *(uint8_t*)0x7fff001feeba = t372;
    *(uint8_t*)0x7fff001feeb9 = t373;
    *(uint64_t*)0x7fff001feeb8 = v6125;

    // 0x180d649d4: add eax, edx
    *(bytes<0>*)<sym> = t374;

    // 0x180d64a09: mov qword ptr [r9 + 0x80], rax
    *(uint8_t*)0x7fff001feec7 = t375;
    *(uint8_t*)0x7fff001feec6 = t376;
    *(uint8_t*)0x7fff001feec5 = t377;
    *(uint8_t*)0x7fff001feec4 = t378;
    *(uint8_t*)0x7fff001feec3 = t379;
    *(uint8_t*)0x7fff001feec2 = t380;
    *(uint8_t*)0x7fff001feec1 = t381;
    *(uint64_t*)0x7fff001feec0 = v6321;

    // 0x180d64a40: mov qword ptr [r9 + 0xc8], rdx
    *(uint8_t*)0x7fff001fef0f = t382;
    *(uint8_t*)0x7fff001fef0e = t383;
    *(uint8_t*)0x7fff001fef0d = t384;
    *(uint8_t*)0x7fff001fef0c = t385;
    *(uint8_t*)0x7fff001fef0b = t386;
    *(uint8_t*)0x7fff001fef0a = t387;
    *(uint8_t*)0x7fff001fef09 = t388;
    *(uint64_t*)0x7fff001fef08 = v6401;

    // 0x180d64ac0: mov qword ptr [r14 + 0x120], rdx
    *(uint8_t*)0x7fff001fef67 = t389;
    *(uint8_t*)0x7fff001fef66 = t390;
    *(uint8_t*)0x7fff001fef65 = t391;
    *(uint8_t*)0x7fff001fef64 = t392;
    *(uint8_t*)0x7fff001fef63 = t393;
    *(uint8_t*)0x7fff001fef62 = t394;
    *(uint8_t*)0x7fff001fef61 = t395;
    *(uint64_t*)0x7fff001fef60 = v6544;

    // 0x180d64b0d: mov qword ptr [r14 + 0x170], rdi
    *(uint8_t*)0x7fff001fefb7 = t396;
    *(uint8_t*)0x7fff001fefb6 = t397;
    *(uint8_t*)0x7fff001fefb5 = t398;
    *(uint8_t*)0x7fff001fefb4 = t399;
    *(uint8_t*)0x7fff001fefb3 = t400;
    *(uint8_t*)0x7fff001fefb2 = t401;
    *(uint8_t*)0x7fff001fefb1 = t402;
    *(uint64_t*)0x7fff001fefb0 = v6671;

    // 0x180d64b30: mov qword ptr [r14 + 0x178], rdx
    *(uint8_t*)0x7fff001fefbf = t403;
    *(uint8_t*)0x7fff001fefbe = t404;
    *(uint8_t*)0x7fff001fefbd = t405;
    *(uint8_t*)0x7fff001fefbc = t406;
    *(uint8_t*)0x7fff001fefbb = t407;
    *(uint8_t*)0x7fff001fefba = t408;
    *(uint8_t*)0x7fff001fefb9 = t409;
    *(uint64_t*)0x7fff001fefb8 = v6719;

    // 0x180d64b84: mov qword ptr [r14 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t410;
    *(uint8_t*)0x7fff001fefde = t411;
    *(uint8_t*)0x7fff001fefdd = t412;
    *(uint8_t*)0x7fff001fefdc = t413;
    *(uint8_t*)0x7fff001fefdb = t414;
    *(uint8_t*)0x7fff001fefda = t415;
    *(uint8_t*)0x7fff001fefd9 = t416;
    *(uint64_t*)0x7fff001fefd8 = v6812;

    // 0x180394407: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x39;
    *(uint8_t*)0x7fff001fee39 = 0x44;
    *(uint64_t*)0x7fff001fee38 = 0x18039440c;

    // 0x180394414: call 0x18019f1f9
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x39;
    *(uint8_t*)0x7fff001feff9 = 0x44;
    *(uint64_t*)0x7fff001feff8 = 0x180394419;

    // 0x18019f1f9: push r14
    *(uint8_t*)0x7fff001feff7 = t417;
    *(uint8_t*)0x7fff001feff6 = t418;
    *(uint8_t*)0x7fff001feff5 = t419;
    *(uint8_t*)0x7fff001feff4 = t420;
    *(uint8_t*)0x7fff001feff3 = t421;
    *(uint8_t*)0x7fff001feff2 = t422;
    *(uint8_t*)0x7fff001feff1 = t423;
    *(uint64_t*)0x7fff001feff0 = v7037;

    // 0x18019f1fb: push rsi
    *(uint8_t*)0x7fff001fefef = t424;
    *(uint8_t*)0x7fff001fefee = t425;
    *(uint8_t*)0x7fff001fefed = t426;
    *(uint8_t*)0x7fff001fefec = t427;
    *(uint8_t*)0x7fff001fefeb = t428;
    *(uint8_t*)0x7fff001fefea = t429;
    *(uint8_t*)0x7fff001fefe9 = t430;
    *(uint64_t*)0x7fff001fefe8 = v7053;

    // 0x18019f1fc: push rdi
    *(uint8_t*)0x7fff001fefe7 = t431;
    *(uint8_t*)0x7fff001fefe6 = t432;
    *(uint8_t*)0x7fff001fefe5 = t433;
    *(uint8_t*)0x7fff001fefe4 = t434;
    *(uint8_t*)0x7fff001fefe3 = t435;
    *(uint8_t*)0x7fff001fefe2 = t436;
    *(uint8_t*)0x7fff001fefe1 = t437;
    *(uint64_t*)0x7fff001fefe0 = v7011;

    // 0x18019f1fd: push rbp
    *(uint8_t*)0x7fff001fefdf = t438;
    *(uint8_t*)0x7fff001fefde = t439;
    *(uint8_t*)0x7fff001fefdd = t440;
    *(uint8_t*)0x7fff001fefdc = t441;
    *(uint8_t*)0x7fff001fefdb = t442;
    *(uint8_t*)0x7fff001fefda = t443;
    *(uint8_t*)0x7fff001fefd9 = t444;
    *(uint64_t*)0x7fff001fefd8 = v7067;

    // 0x18019f1fe: push rbx
    *(uint8_t*)0x7fff001fefd7 = t445;
    *(uint8_t*)0x7fff001fefd6 = t446;
    *(uint8_t*)0x7fff001fefd5 = t447;
    *(uint8_t*)0x7fff001fefd4 = t448;
    *(uint8_t*)0x7fff001fefd3 = t449;
    *(uint8_t*)0x7fff001fefd2 = t450;
    *(uint8_t*)0x7fff001fefd1 = t451;
    *(uint64_t*)0x7fff001fefd0 = v7045;

    // 0x18019f2bf: call r9
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x80;
    *(uint8_t*)0x7fff001fefaa = 0x19;
    *(uint8_t*)0x7fff001fefa9 = 0xf2;
    *(uint64_t*)0x7fff001fefa8 = 0x18019f2c2;

    // 0x9277abb490f4af12: add byte ptr [rax], al
    *(uint8_t*)0xf01b0e754b5b3005 = t452;
    *(uint8_t*)0xf01b0e754b5b3005 = t452;

    // 0x9277abb490f4af14: add byte ptr [rax], al
    *(uint8_t*)0xf01b0e754b5b3005 = t453;
    *(uint8_t*)0xf01b0e754b5b3005 = t453;

    // 0x9277abb490f4af16: add byte ptr [rax], al
    *(uint8_t*)0xf01b0e754b5b3005 = t454;
    *(uint8_t*)0xf01b0e754b5b3005 = t454;

    // 0x9277abb490f4af18: add byte ptr [rax], al
    *(uint8_t*)0xf01b0e754b5b3005 = t455;
    *(uint8_t*)0xf01b0e754b5b3005 = t455;

    // 0x9277abb490f4af1a: add byte ptr [rax], al
    *(uint8_t*)0xf01b0e754b5b3005 = t456;
    *(uint8_t*)0xf01b0e754b5b3005 = t456;

    // 0x9277abb490f4af1c: add byte ptr [rax], al
    *(uint8_t*)0xf01b0e754b5b3005 = t457;
    *(uint8_t*)0xf01b0e754b5b3005 = t457;

    // 0x9277abb490f4af1e: add byte ptr [rax], al
    *(uint8_t*)0xf01b0e754b5b3005 = t458;
    *(uint8_t*)0xf01b0e754b5b3005 = t458;

    // 0x9277abb490f4af20: add byte ptr [rax], al
    *(uint8_t*)0xf01b0e754b5b3005 = t459;
    *(uint8_t*)0xf01b0e754b5b3005 = t459;

    // 0x9277abb490f4af22: add byte ptr [rax], al
    *(uint8_t*)0xf01b0e754b5b3005 = t460;
    *(uint8_t*)0xf01b0e754b5b3005 = t460;

    // 0x9277abb490f4af24: add byte ptr [rax], al
    *(uint8_t*)0xf01b0e754b5b3005 = t461;
    *(uint8_t*)0xf01b0e754b5b3005 = t461;

    // 0x9277abb490f4af26: add byte ptr [rax], al
    *(uint8_t*)0xf01b0e754b5b3005 = t462;
    *(uint8_t*)0xf01b0e754b5b3005 = t462;

    // 0x9277abb490f4af28: add byte ptr [rax], al
    *(uint8_t*)0xf01b0e754b5b3005 = t463;
    *(uint8_t*)0xf01b0e754b5b3005 = t463;

    // 0x9277abb490f4af2a: add byte ptr [rax], al
    *(uint8_t*)0xf01b0e754b5b3005 = t464;
    *(uint8_t*)0xf01b0e754b5b3005 = t464;

    // 0x9277abb490f4af2c: add byte ptr [rax], al
    *(uint8_t*)0xf01b0e754b5b3005 = t465;
    *(uint8_t*)0xf01b0e754b5b3005 = t465;

    // 0x9277abb490f4af2e: add byte ptr [rax], al
    *(uint8_t*)0xf01b0e754b5b3005 = t466;
    *(uint8_t*)0xf01b0e754b5b3005 = t466;

    // 0x9277abb490f4af30: add byte ptr [rax], al
    *(uint8_t*)0xf01b0e754b5b3005 = t467;
    *(uint8_t*)0xf01b0e754b5b3005 = t467;

    // 0x9277abb490f4af32: add byte ptr [rax], al
    *(uint8_t*)0xf01b0e754b5b3005 = t468;
    *(uint8_t*)0xf01b0e754b5b3005 = t468;

    // 0x9277abb490f4af34: add byte ptr [rax], al
    *(uint8_t*)0xf01b0e754b5b3005 = t469;
    *(uint8_t*)0xf01b0e754b5b3005 = t469;

    // 0x9277abb490f4af36: add byte ptr [rax], al
    *(uint8_t*)0xf01b0e754b5b3005 = t470;
    *(uint8_t*)0xf01b0e754b5b3005 = t470;

    // 0x9277abb490f4af38: add byte ptr [rax], al
    *(uint8_t*)0xf01b0e754b5b3005 = t471;
    *(uint8_t*)0xf01b0e754b5b3005 = t471;

    // 0x9277abb490f4af3a: add byte ptr [rax], al
    *(uint8_t*)0xf01b0e754b5b3005 = t472;
    *(uint8_t*)0xf01b0e754b5b3005 = t472;

    // 0x9277abb490f4af3c: add byte ptr [rax], al
    *(uint8_t*)0xf01b0e754b5b3005 = t473;
    *(uint8_t*)0xf01b0e754b5b3005 = t473;

    // 0x9277abb490f4af3e: add byte ptr [rax], al
    *(uint8_t*)0xf01b0e754b5b3005 = t474;
    *(uint8_t*)0xf01b0e754b5b3005 = t474;

    // 0x9277abb490f4af40: add byte ptr [rax], al
    *(uint8_t*)0xf01b0e754b5b3005 = t475;
    *(uint8_t*)0xf01b0e754b5b3005 = t475;

    // 0x9277abb490f4af42: add byte ptr [rax], al
    *(uint8_t*)0xf01b0e754b5b3005 = t476;
    *(uint8_t*)0xf01b0e754b5b3005 = t476;

    // 0x9277abb490f4af44: add byte ptr [rax], al
    *(uint8_t*)0xf01b0e754b5b3005 = t477;
    *(uint8_t*)0xf01b0e754b5b3005 = t477;

    // 0x9277abb490f4af46: add byte ptr [rax], al
    *(uint8_t*)0xf01b0e754b5b3005 = t478;
    *(uint8_t*)0xf01b0e754b5b3005 = t478;

    // 0x9277abb490f4af48: add byte ptr [rax], al
    *(uint8_t*)0xf01b0e754b5b3005 = t479;
    *(uint8_t*)0xf01b0e754b5b3005 = t479;

    // 0x9277abb490f4af4a: add byte ptr [rax], al
    *(uint8_t*)0xf01b0e754b5b3005 = t480;
    *(uint8_t*)0xf01b0e754b5b3005 = t480;

    // 0x9277abb490f4af4c: add byte ptr [rax], al
    *(uint8_t*)0xf01b0e754b5b3005 = t481;
    *(uint8_t*)0xf01b0e754b5b3005 = t481;

    // 0x9277abb490f4af4e: add byte ptr [rax], al
    *(uint8_t*)0xf01b0e754b5b3005 = t482;
    *(uint8_t*)0xf01b0e754b5b3005 = t482;

    // 0x9277abb490f4af50: add byte ptr [rax], al
    *(uint8_t*)0xf01b0e754b5b3005 = t483;
    *(uint8_t*)0xf01b0e754b5b3005 = t483;

    // 0x9277abb490f4af52: add byte ptr [rax], al
    *(uint8_t*)0xf01b0e754b5b3005 = t484;
    *(uint8_t*)0xf01b0e754b5b3005 = t484;

    // 0x9277abb490f4af54: add byte ptr [rax], al
    *(uint8_t*)0xf01b0e754b5b3005 = t485;
    *(uint8_t*)0xf01b0e754b5b3005 = t485;

    // 0x9277abb490f4af56: add byte ptr [rax], al
    *(uint8_t*)0xf01b0e754b5b3005 = t486;
    *(uint8_t*)0xf01b0e754b5b3005 = t486;

    // 0x9277abb490f4af58: add byte ptr [rax], al
    *(uint8_t*)0xf01b0e754b5b3005 = t487;
    *(uint8_t*)0xf01b0e754b5b3005 = t487;

    // 0x9277abb490f4af5a: add byte ptr [rax], al
    *(uint8_t*)0xf01b0e754b5b3005 = t488;
    *(uint8_t*)0xf01b0e754b5b3005 = t488;

    // 0x9277abb490f4af5c: add byte ptr [rax], al
    *(uint8_t*)0xf01b0e754b5b3005 = t489;
    *(uint8_t*)0xf01b0e754b5b3005 = t489;

    // 0x9277abb490f4af5e: add byte ptr [rax], al
    *(uint8_t*)0xf01b0e754b5b3005 = t490;
    *(uint8_t*)0xf01b0e754b5b3005 = t490;

    // 0x9277abb490f4af60: add byte ptr [rax], al
    *(uint8_t*)0xf01b0e754b5b3005 = t491;
    *(uint8_t*)0xf01b0e754b5b3005 = t491;

    // 0x9277abb490f4af62: add byte ptr [rax], al
    *(uint8_t*)0xf01b0e754b5b3005 = t492;
    *(uint8_t*)0xf01b0e754b5b3005 = t492;

    // 0x9277abb490f4af64: add byte ptr [rax], al
    *(uint8_t*)0xf01b0e754b5b3005 = t493;
    *(uint8_t*)0xf01b0e754b5b3005 = t493;

    // 0x9277abb490f4af66: add byte ptr [rax], al
    *(uint8_t*)0xf01b0e754b5b3005 = t494;
    *(uint8_t*)0xf01b0e754b5b3005 = t494;
```
