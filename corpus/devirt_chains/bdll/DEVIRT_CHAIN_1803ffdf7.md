# Devirtualized pseudocode — chain bdll_1803ffdf7

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803ffdf7` |
| seed | `0xf44a8e141c9194b6` |
| insns_emulated | `3778` |
| expected_insns | `1042` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xf8d9d311a5808b30` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1053 |
| raw mem_writes | 6388 |
| stmts after lifting | 2299 |
| constant-only writes before fold | 1314 |
| constant-only writes after fold  | 1314 |
| byte-stores coalesced | 116 |
| stmts killed by DCE | 688 |
| CSE duplicate RHS avoided | 51 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.55 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x0
   r13 = 0x0
   rsp = 0x7fff001fef98
   rip = 0xf8d9d311a5808b32
```

## CSE common sub-expressions

```
    t1 = (v3271 + v3224)
    t2 = (v2805 - v3278)
    t3 = (v3294 + v3286)
    t4 = (v5405 + v5420)
    t5 = (v5422 & v5409)
    t6 = (v5420 >> 0x27)
    t7 = zext<?>(v5453)
    t8 = (v5454 << 0x27)
    t9 = (v5462 | v5424)
   t10 = (v5478 ^ v5476)
   t11 = (v5480 * v5476)
   t12 = (v5491 >> 0x3c)
   t13 = (v5500 >> 0x20)
   t14 = (v5502 >> (zext<64>(extract<7:0>(v5493)) & 0x3f))
   t15 = (v5509 ^ v5487)
   t16 = (v5516 * v5476)
   t17 = (v5529 ^ v5527)
   t18 = (v5531 * v5527)
   t19 = (v5542 >> 0x3c)
   t20 = (v5551 >> 0x20)
   t21 = (v5553 >> (zext<64>(extract<7:0>(v5544)) & 0x3f))
   t22 = (v5560 ^ v5538)
   t23 = (v5567 * v5527)
   t24 = (v5574 ^ v5523)
   t25 = (v5585 ^ v5578)
   t26 = (v5596 ^ v5594)
   t27 = (v5598 * v5594)
   t28 = (v5609 >> 0x3c)
   t29 = (v5618 >> 0x20)
   t30 = (v5620 >> (zext<64>(extract<7:0>(v5611)) & 0x3f))
   t31 = (v5627 ^ v5605)
   t32 = (v5634 * v5594)
   t33 = (v5641 ^ v5523)
   t34 = (v5652 ^ v5645)
   t35 = (v5654 | v5587)
   t36 = concat(extract<63:8>(v5587), ((v5666 == 1) ? 0x1 : 0x0))
   t37 = (v5672 ^ v5670)
   t38 = (v5685 * v5670)
   t39 = (v5696 >> 0x3c)
   t40 = (v5705 >> 0x20)
   t41 = (v5707 >> (zext<64>(extract<7:0>(v5698)) & 0x3f))
   t42 = (v5714 ^ v5692)
   t43 = (v5738 * v5670)
   t44 = concat(extract<63:8>(v5587), 0x0)
   t45 = (v5745 ^ v5523)
   t46 = concat(0x0, ((v5771 == 1) ? 0x1 : 0x0))
   t47 = (v5469 ^ v5788)
   t48 = (v5790 * v5788)
   t49 = (v5801 >> 0x3c)
   t50 = (v5810 >> 0x20)
   t51 = (v5812 >> (zext<64>(extract<7:0>(v5803)) & 0x3f))
   t52 = (v5819 ^ v5797)
   t53 = (v5826 * v5788)
   t54 = (v5833 ^ v5523)
   t55 = (v5855 - v5857)
   t56 = (v5859 - v5867)
   t57 = (v5869 - v5100)
   t58 = (v5901 + v5893)
   t59 = zext<?>(v5982)
   t60 = (v5990 - v5983)
   t61 = (v6105 ^ v6144)
   t62 = (v6153 - v6146)
   t63 = (v6144 ^ v3185)
   t64 = (v6146 + v6232)
   t65 = (v6236 - v6243)
   t66 = -(v6255)
   t67 = (v6296 - v6146)
   t68 = (v6298 - v6255)
   t69 = (v6306 - v6259)
   t70 = (v6255 + v6243)
   t71 = (v6495 * v6491)
   t72 = (v6288 + v6497)
   t73 = (v6509 + v6497)
   t74 = (v6525 * v6493)
   t75 = (v6532 - v6521)
   t76 = (v6521 + v6550)
   t77 = (v6497 - v6554)
   t78 = (v6414 + v6556)
   t79 = (v6538 - v6550)
   t80 = (v6576 - v6572)
   t81 = (v6592 * v6536)
   t82 = (v6594 + v6521)
   t83 = (v6501 - v6521)
   t84 = (v6614 * v6536)
   t85 = (v6616 - v6554)
   t86 = (v6606 - v6572)
   t87 = (v6628 - v6550)
   t88 = (v6550 + v6598)
   t89 = (v6620 - v6572)
   t90 = (v6644 + v6572)
   t91 = (v6783 * v6785)
   t92 = (v6799 * v6797)
   t93 = (v6805 * v6785)
   t94 = (v6797 * v6785)
   t95 = (v6815 * v6785)
   t96 = (v6785 >> 0x9)
   t97 = (v6807 + v6821)
   t98 = (v6840 - v6828)
   t99 = (v6745 - v6828)
  t100 = (v6848 + v6868)
  t101 = (v6880 - v6868)
  t102 = (v6935 - v6937)
  t103 = (v6954 + v6937)
  t104 = (v6801 + v6787)
  t105 = (v6793 * v6985)
  t106 = (v6832 + v6987)
  t107 = (v6977 + v6999)
  t108 = (v6987 - v6999)
  t109 = (v6811 + v7013)
  t110 = (v6817 + v7013)
  t111 = (v7179 ^ v7175)
  t112 = (v7181 * v7175)
  t113 = (v7192 >> 0x3c)
  t114 = (v7201 >> 0x20)
  t115 = (v7203 >> (zext<64>(extract<7:0>(v7194)) & 0x3f))
  t116 = (v7210 ^ v7188)
  t117 = (v7217 * v7175)
  t118 = (v7230 ^ v7228)
  t119 = (v7232 * v7228)
  t120 = (v7243 >> 0x3c)
  t121 = (v7239 >> 0x20)
  t122 = (v7254 >> (zext<64>(extract<7:0>(v7247)) & 0x3f))
  t123 = (v7261 ^ v7245)
  t124 = (v7268 * v7228)
  t125 = (v7275 ^ v7224)
  t126 = (v7286 ^ v7279)
  t127 = (v7295 + v7288)
  t128 = (v7305 & v7307)
  t129 = (v7297 + v7316)
  t130 = (v7318 & v7307)
  t131 = (v7297 >> 0x27)
  t132 = zext<?>(v7379)
  t133 = (v7380 << 0x27)
  t134 = (v7388 | v7320)
  t135 = (v7402 * v7395)
  t136 = (v7582 - v7574)
  t137 = (v7606 + v7598)
  t138 = (v8152 * v8150)
  t139 = (v8158 >> 0x20)
  t140 = (v8167 >> 0x3c)
  t141 = zext<?>(v8178)
  t142 = (v8176 >> (zext<64>(extract<7:0>(v8169)) & 0x3f))
  t143 = (v8181 ^ v8154)
  t144 = (v8188 * v8150)
  t145 = (v8195 ^ v8148)
  t146 = (v8146 << 0x9)
  t147 = (v8206 | v7982)
  t148 = zext<?>(v8221)
  t149 = (v8160 >> (zext<64>(extract<7:0>(v8169)) & 0x3f))
  t150 = (v8154 ^ v8224)
  t151 = (v8231 * v8150)
  t152 = (v8238 ^ v8148)
  t153 = (v8249 * v8199)
  t154 = -(v8251)
  t155 = (v8267 * v8199)
  t156 = -(v8269)
  t157 = (v8285 * v8199)
  t158 = -(v8287)
  t159 = (v8303 * v8199)
  t160 = -(v8305)
  t161 = (v8321 * v8242)
  t162 = (v8327 ^ v8148)
  t163 = (v8329 ^ v8323)
  t164 = (v8343 * v8199)
  t165 = (v8349 - v8345)
  t166 = extract<63:56>(v2059)
  t167 = extract<55:48>(v2059)
  t168 = extract<47:40>(v2059)
  t169 = extract<39:32>(v2059)
  t170 = extract<31:24>(v2059)
  t171 = extract<23:16>(v2059)
  t172 = extract<15:8>(v2059)
  t173 = extract<63:56>(v2050)
  t174 = extract<55:48>(v2050)
  t175 = extract<47:40>(v2050)
  t176 = extract<39:32>(v2050)
  t177 = extract<31:24>(v2050)
  t178 = extract<23:16>(v2050)
  t179 = extract<15:8>(v2050)
  t180 = extract<63:56>(v2056)
  t181 = extract<55:48>(v2056)
  t182 = extract<47:40>(v2056)
  t183 = extract<39:32>(v2056)
  t184 = extract<31:24>(v2056)
  t185 = extract<23:16>(v2056)
  t186 = extract<15:8>(v2056)
  t187 = extract<63:56>(v2048)
  t188 = extract<55:48>(v2048)
  t189 = extract<47:40>(v2048)
  t190 = extract<39:32>(v2048)
  t191 = extract<31:24>(v2048)
  t192 = extract<23:16>(v2048)
  t193 = extract<15:8>(v2048)
  t194 = extract<63:56>(v2049)
  t195 = extract<55:48>(v2049)
  t196 = extract<47:40>(v2049)
  t197 = extract<39:32>(v2049)
  t198 = extract<31:24>(v2049)
  t199 = extract<23:16>(v2049)
  t200 = extract<15:8>(v2049)
  t201 = extract<63:56>(v2055)
  t202 = extract<55:48>(v2055)
  t203 = extract<47:40>(v2055)
  t204 = extract<39:32>(v2055)
  t205 = extract<31:24>(v2055)
  t206 = extract<23:16>(v2055)
  t207 = extract<15:8>(v2055)
  t208 = extract<63:56>(v2054)
  t209 = extract<55:48>(v2054)
  t210 = extract<47:40>(v2054)
  t211 = extract<39:32>(v2054)
  t212 = extract<31:24>(v2054)
  t213 = extract<23:16>(v2054)
  t214 = extract<15:8>(v2054)
  t215 = extract<63:56>(v2051)
  t216 = extract<55:48>(v2051)
  t217 = extract<47:40>(v2051)
  t218 = extract<39:32>(v2051)
  t219 = extract<31:24>(v2051)
  t220 = extract<23:16>(v2051)
  t221 = extract<15:8>(v2051)
  t222 = extract<63:56>(v2247)
  t223 = extract<55:48>(v2247)
  t224 = extract<47:40>(v2247)
  t225 = extract<39:32>(v2247)
  t226 = extract<31:24>(v2247)
  t227 = extract<23:16>(v2247)
  t228 = extract<15:8>(v2247)
  t229 = extract<63:56>(v2058)
  t230 = extract<55:48>(v2058)
  t231 = extract<47:40>(v2058)
  t232 = extract<39:32>(v2058)
  t233 = extract<31:24>(v2058)
  t234 = extract<23:16>(v2058)
  t235 = extract<15:8>(v2058)
  t236 = extract<63:56>(v2053)
  t237 = extract<55:48>(v2053)
  t238 = extract<47:40>(v2053)
  t239 = extract<39:32>(v2053)
  t240 = extract<31:24>(v2053)
  t241 = extract<23:16>(v2053)
  t242 = extract<15:8>(v2053)
  t243 = extract<63:56>(v2057)
  t244 = extract<55:48>(v2057)
  t245 = extract<47:40>(v2057)
  t246 = extract<39:32>(v2057)
  t247 = extract<31:24>(v2057)
  t248 = extract<23:16>(v2057)
  t249 = extract<15:8>(v2057)
  t250 = extract<63:56>(v3107)
  t251 = extract<55:48>(v3107)
  t252 = extract<47:40>(v3107)
  t253 = extract<39:32>(v3107)
  t254 = extract<31:24>(v3107)
  t255 = extract<23:16>(v3107)
  t256 = extract<15:8>(v3107)
  t257 = extract<63:56>(v3120)
  t258 = extract<55:48>(v3120)
  t259 = extract<47:40>(v3120)
  t260 = extract<39:32>(v3120)
  t261 = extract<31:24>(v3120)
  t262 = extract<23:16>(v3120)
  t263 = extract<15:8>(v3120)
  t264 = extract<63:56>(v3146)
  t265 = extract<55:48>(v3146)
  t266 = extract<47:40>(v3146)
  t267 = extract<39:32>(v3146)
  t268 = extract<31:24>(v3146)
  t269 = extract<23:16>(v3146)
  t270 = extract<15:8>(v3146)
  t271 = extract<63:56>(v3159)
  t272 = extract<55:48>(v3159)
  t273 = extract<47:40>(v3159)
  t274 = extract<39:32>(v3159)
  t275 = extract<31:24>(v3159)
  t276 = extract<23:16>(v3159)
  t277 = extract<15:8>(v3159)
  t278 = extract<63:56>(v3172)
  t279 = extract<55:48>(v3172)
  t280 = extract<47:40>(v3172)
  t281 = extract<39:32>(v3172)
  t282 = extract<31:24>(v3172)
  t283 = extract<23:16>(v3172)
  t284 = extract<15:8>(v3172)
  t285 = extract<63:56>(v3185)
  t286 = extract<55:48>(v3185)
  t287 = extract<47:40>(v3185)
  t288 = extract<39:32>(v3185)
  t289 = extract<31:24>(v3185)
  t290 = extract<23:16>(v3185)
  t291 = extract<15:8>(v3185)
  t292 = extract<63:56>(v3198)
  t293 = extract<55:48>(v3198)
  t294 = extract<47:40>(v3198)
  t295 = extract<39:32>(v3198)
  t296 = extract<31:24>(v3198)
  t297 = extract<23:16>(v3198)
  t298 = extract<15:8>(v3198)
  t299 = extract<63:56>(v3211)
  t300 = extract<55:48>(v3211)
  t301 = extract<47:40>(v3211)
  t302 = extract<39:32>(v3211)
  t303 = extract<31:24>(v3211)
  t304 = extract<23:16>(v3211)
  t305 = extract<15:8>(v3211)
  t306 = extract<63:56>(v3224)
  t307 = extract<55:48>(v3224)
  t308 = extract<47:40>(v3224)
  t309 = extract<39:32>(v3224)
  t310 = extract<31:24>(v3224)
  t311 = extract<23:16>(v3224)
  t312 = extract<15:8>(v3224)
  t313 = extract<63:56>(v3365)
  t314 = extract<55:48>(v3365)
  t315 = extract<47:40>(v3365)
  t316 = extract<39:32>(v3365)
  t317 = extract<31:24>(v3365)
  t318 = extract<23:16>(v3365)
  t319 = extract<15:8>(v3365)
  t320 = (v5424 - v5413)
  t321 = ((0x13c38a9 + extract<31:0>(v5431)) + zext<?>(v5447))
  t322 = extract<63:56>(v5469)
  t323 = extract<55:48>(v5469)
  t324 = extract<47:40>(v5469)
  t325 = extract<39:32>(v5469)
  t326 = extract<31:24>(v5469)
  t327 = extract<23:16>(v5469)
  t328 = extract<15:8>(v5469)
  t329 = extract<63:56>(v5723)
  t330 = extract<55:48>(v5723)
  t331 = extract<47:40>(v5723)
  t332 = extract<39:32>(v5723)
  t333 = extract<31:24>(v5723)
  t334 = extract<23:16>(v5723)
  t335 = extract<15:8>(v5723)
  t336 = (v5756 - v5763)
  t337 = extract<63:56>(v5837)
  t338 = extract<55:48>(v5837)
  t339 = extract<47:40>(v5837)
  t340 = extract<39:32>(v5837)
  t341 = extract<31:24>(v5837)
  t342 = extract<23:16>(v5837)
  t343 = extract<15:8>(v5837)
  t344 = (0x1ff & extract<31:0>(v3224))
  t345 = extract<63:56>(v6084)
  t346 = extract<55:48>(v6084)
  t347 = extract<47:40>(v6084)
  t348 = extract<39:32>(v6084)
  t349 = extract<31:24>(v5982)
  t350 = extract<23:16>(v5982)
  t351 = extract<15:8>(v5982)
  t352 = extract<63:56>(v6384)
  t353 = extract<55:48>(v6384)
  t354 = extract<47:40>(v6384)
  t355 = extract<39:32>(v6384)
  t356 = extract<31:24>(v6384)
  t357 = extract<23:16>(v6384)
  t358 = extract<15:8>(v6384)
  t359 = extract<63:56>(v6720)
  t360 = extract<55:48>(v6720)
  t361 = extract<47:40>(v6720)
  t362 = extract<39:32>(v6720)
  t363 = extract<31:24>(v6720)
  t364 = extract<23:16>(v6720)
  t365 = extract<15:8>(v6720)
  t366 = extract<63:56>(v6907)
  t367 = extract<55:48>(v6907)
  t368 = extract<47:40>(v6907)
  t369 = extract<39:32>(v6907)
  t370 = extract<31:24>(v6907)
  t371 = extract<23:16>(v6907)
  t372 = extract<15:8>(v6907)
  t373 = extract<63:56>(v6958)
  t374 = extract<55:48>(v6958)
  t375 = extract<47:40>(v6958)
  t376 = extract<39:32>(v6958)
  t377 = extract<31:24>(v6958)
  t378 = extract<23:16>(v6958)
  t379 = extract<15:8>(v6958)
  t380 = extract<63:56>(v7061)
  t381 = extract<55:48>(v7061)
  t382 = extract<47:40>(v7061)
  t383 = extract<39:32>(v7061)
  t384 = extract<31:24>(v7061)
  t385 = extract<23:16>(v7061)
  t386 = extract<15:8>(v7061)
  t387 = (v7320 - v7309)
  t388 = ((extract<31:0>(v7364) + 0xff) + zext<?>(v7373))
  t389 = extract<63:56>(v7998)
  t390 = extract<55:48>(v7998)
  t391 = extract<47:40>(v7998)
  t392 = extract<39:32>(v7998)
  t393 = extract<31:24>(v7998)
  t394 = extract<23:16>(v7998)
  t395 = extract<15:8>(v7998)
  t396 = extract<63:56>(v8002)
  t397 = extract<55:48>(v8002)
  t398 = extract<47:40>(v8002)
  t399 = extract<39:32>(v8002)
  t400 = extract<31:24>(v8002)
  t401 = extract<23:16>(v8002)
  t402 = extract<15:8>(v8002)
  t403 = extract<63:56>(v8022)
  t404 = extract<55:48>(v8022)
  t405 = extract<47:40>(v8022)
  t406 = extract<39:32>(v8022)
  t407 = extract<31:24>(v8022)
  t408 = extract<23:16>(v8022)
  t409 = extract<15:8>(v8022)
  t410 = extract<63:56>(v8018)
  t411 = extract<55:48>(v8018)
  t412 = extract<47:40>(v8018)
  t413 = extract<39:32>(v8018)
  t414 = extract<31:24>(v8018)
  t415 = extract<23:16>(v8018)
  t416 = extract<15:8>(v8018)
  t417 = extract<63:56>(v7976)
  t418 = extract<55:48>(v7976)
  t419 = extract<47:40>(v7976)
  t420 = extract<39:32>(v7976)
  t421 = extract<31:24>(v7976)
  t422 = extract<23:16>(v7976)
  t423 = extract<15:8>(v7976)
  t424 = extract<63:56>(v8010)
  t425 = extract<55:48>(v8010)
  t426 = extract<47:40>(v8010)
  t427 = extract<39:32>(v8010)
  t428 = extract<31:24>(v8010)
  t429 = extract<23:16>(v8010)
  t430 = extract<15:8>(v8010)
  t431 = extract<31:0>(v8169)
  t432 = extract<7:0>(v8345)
  t433 = (0x2 * extract<7:0>(v8345))
  t434 = (0x3 * extract<7:0>(v8345))
  t435 = (0x4 * extract<7:0>(v8345))
  t436 = (0x5 * extract<7:0>(v8345))
  t437 = (0x6 * extract<7:0>(v8345))
  t438 = (0x7 * extract<7:0>(v8345))
  t439 = (0x8 * extract<7:0>(v8345))
  t440 = (0x9 * extract<7:0>(v8345))
  t441 = (0xa * extract<7:0>(v8345))
  t442 = (0xb * extract<7:0>(v8345))
  t443 = (0xc * extract<7:0>(v8345))
  t444 = (0xd * extract<7:0>(v8345))
  t445 = (0xe * extract<7:0>(v8345))
  t446 = (0xf * extract<7:0>(v8345))
  t447 = (0x10 * extract<7:0>(v8345))
  t448 = (0x11 * extract<7:0>(v8345))
  t449 = (0x12 * extract<7:0>(v8345))
  t450 = (0x13 * extract<7:0>(v8345))
  t451 = (0x14 * extract<7:0>(v8345))
  t452 = (0x15 * extract<7:0>(v8345))
  t453 = (0x16 * extract<7:0>(v8345))
  t454 = (0x17 * extract<7:0>(v8345))
  t455 = (0x18 * extract<7:0>(v8345))
  t456 = (0x19 * extract<7:0>(v8345))
  t457 = (0x1a * extract<7:0>(v8345))
  t458 = (0x1b * extract<7:0>(v8345))
  t459 = (0x1c * extract<7:0>(v8345))
  t460 = (0x1d * extract<7:0>(v8345))
  t461 = (0x1e * extract<7:0>(v8345))
  t462 = (0x1f * extract<7:0>(v8345))
  t463 = (0x20 * extract<7:0>(v8345))
  t464 = (0x21 * extract<7:0>(v8345))
  t465 = (0x22 * extract<7:0>(v8345))
  t466 = (0x23 * extract<7:0>(v8345))
  t467 = (0x24 * extract<7:0>(v8345))
  t468 = (0x25 * extract<7:0>(v8345))
  t469 = (0x26 * extract<7:0>(v8345))
  t470 = (0x27 * extract<7:0>(v8345))
  t471 = (0x28 * extract<7:0>(v8345))
  t472 = (0x29 * extract<7:0>(v8345))
  t473 = (0x2a * extract<7:0>(v8345))
  t474 = (0x2b * extract<7:0>(v8345))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x18106f45a: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180ab3823: mov rbp, rsp
    rbp = v2770;

    // 0x180ab382d: mov r10, qword ptr [r12 + 0xc0]
    r10 = v2398;

    // 0x180ab3835: mov r9, qword ptr [r12 + 0x198]
    r9 = v2731;

    // 0x180ab3851: mov rsi, rbx
    rsi = v2805;

    // 0x180ab3857: mov rdx, rsi
    rdx = v2809;

    // 0x180ab3897: mov r11, rcx
    r11 = v2884;

    // 0x180ab38b9: mov rcx, r9
    rcx = v2794;

    // 0x180ab38c9: or rdi, r11
    rdi = v2886;

    // 0x180ab38cc: mov r15, r11
    r15 = v2886;

    // 0x180ab38d3: imul rdi, r8
    rdi = v2829;

    // 0x180ab38ee: mov r11, r8
    r11 = v2979;

    // 0x180ab3922: imul r9, rdx
    r9 = v3028;

    // 0x180ab393f: mov rsi, qword ptr [r12]
    rsi = v2710;

    // 0x180ab394a: imul rax, r15
    rax = v3058;

    // 0x180ab3951: mov rax, qword ptr [r12 + 8]
    rax = v2059;

    // 0x180ab395a: mov rax, qword ptr [r12 + 0x38]
    rax = v2050;

    // 0x180ab3963: mov rax, qword ptr [r12 + 0x50]
    rax = v2234;

    // 0x180ab396f: mov rax, qword ptr [r12 + 0x78]
    rax = v2048;

    // 0x180ab3978: mov rax, qword ptr [r12 + 0x80]
    rax = v2049;

    // 0x180ab3987: mov rax, qword ptr [r12 + 0xa0]
    rax = v2055;

    // 0x180ab3993: mov rax, qword ptr [r12 + 0xb8]
    rax = v2054;

    // 0x180ab399f: mov rax, qword ptr [r12 + 0xc8]
    rax = v2051;

    // 0x180ab39ae: mov rsi, qword ptr [r12 + 0xf0]
    rsi = v2247;

    // 0x180ab39bd: mov rax, qword ptr [r12 + 0x120]
    rax = v2058;

    // 0x180ab39cc: mov rsi, qword ptr [r12 + 0x170]
    rsi = v2411;

    // 0x180ab39f4: mov r8, rcx
    r8 = v2917;

    // 0x180ab39fe: add rsi, rax
    rsi = t1;

    // 0x180ab3a01: sub rbx, rsi
    rbx = t2;

    // 0x180ab3a0e: add rdi, rbx
    rdi = t3;

    // 0x180ab3a49: add rax, rsi
    rax = v3278;

    // 0x180ab3a5a: mov r9, r13
    r9 = v3254;

    // 0x180ab3a5d: xor r9, rsi
    r9 = v3384;

    // 0x180ab3a64: mov rcx, r9
    rcx = v3395;

    // 0x180ab3a6b: mov r8, r9
    r8 = v3395;

    // 0x180ab3a72: shr r8, cl
    r8 = v3410;

    // 0x180ab3a7f: mov r11, r13
    r11 = v3254;

    // 0x180ab3a82: xor r11, r10
    r11 = v3424;

    // 0x180ab3a89: mov rcx, r11
    rcx = v3435;

    // 0x180ab3a90: mov rdi, r11
    rdi = v3435;

    // 0x180ab3ac2: mov r9, r13
    r9 = v3254;

    // 0x180ab3ac5: xor r9, r8
    r9 = v3503;

    // 0x180ab3acc: mov rcx, r9
    rcx = v3514;

    // 0x180ab3ad3: mov r10, r9
    r10 = v3514;

    // 0x180ab3afe: mov r10, r13
    r10 = v3254;

    // 0x180ab3b01: xor r10, r9
    r10 = v3570;

    // 0x180ab3b08: mov rcx, r10
    rcx = v3581;

    // 0x180ab3b0f: mov r11, r10
    r11 = v3581;

    // 0x180ab3b42: mov r9, r13
    r9 = v3254;

    // 0x180ab3b45: xor r9, r8
    r9 = v3653;

    // 0x180ab3b4c: mov rcx, r9
    rcx = v3664;

    // 0x180ab3b53: mov r10, r9
    r10 = v3664;

    // 0x180ab3b7a: mov r10, rdi
    r10 = v3728;

    // 0x180ab3b87: mov r9, r15
    r9 = v3250;

    // 0x180ab3b8a: xor r9, r8
    r9 = v3732;

    // 0x180ab3b91: mov rcx, r9
    rcx = v3743;

    // 0x180ab3b98: mov rdi, r9
    rdi = v3743;

    // 0x180ab3ba5: mov r11, r10
    r11 = v3772;

    // 0x180ab3bc0: mov r9, r15
    r9 = v3250;

    // 0x180ab3bc3: xor r9, r8
    r9 = v3803;

    // 0x180ab3bca: mov rcx, r9
    rcx = v3814;

    // 0x180ab3bd1: mov r10, r9
    r10 = v3814;

    // 0x180ab3c03: mov r9, r15
    r9 = v3250;

    // 0x180ab3c06: xor r9, r8
    r9 = v3881;

    // 0x180ab3c0d: mov rcx, r9
    rcx = v3892;

    // 0x180ab3c14: mov r10, r9
    r10 = v3892;

    // 0x180ab3c4f: mov r10, r15
    r10 = v3250;

    // 0x180ab3c52: xor r10, r9
    r10 = v3972;

    // 0x180ab3c59: mov rcx, r10
    rcx = v3983;

    // 0x180ab3c60: mov r11, r10
    r11 = v3983;

    // 0x180ab3ca6: sub rcx, rsi
    rcx = v4086;

    // 0x180ab3ca9: imul rcx, rax
    rcx = v4088;

    // 0x180ab3cad: add rcx, rsi
    rcx = v4096;

    // 0x180ab3cb0: mov rbx, rcx
    rbx = v4100;

    // 0x180ab3cb9: mov rax, r15
    rax = v3250;

    // 0x180ab3ccd: mov r11, rax
    r11 = v4112;

    // 0x180ab3ce1: mov rdi, r13
    rdi = v3254;

    // 0x180ab3d1f: or rcx, r11
    rcx = v4274;

    // 0x180ab3d28: mov r15, r13
    r15 = v3254;

    // 0x180ab3d81: or rsi, r8
    rsi = v4431;

    // 0x180ab3d8e: mov r9, rsi
    r9 = v4438;

    // 0x180ab3d91: xor r9, r8
    r9 = v4445;

    // 0x180ab3d98: mov rcx, r9
    rcx = v4456;

    // 0x180ab3d9f: mov r15, r9
    r15 = v4456;

    // 0x180ab3db3: mov r11, rsi
    r11 = v4438;

    // 0x180ab3db6: xor r11, r10
    r11 = v4485;

    // 0x180ab3dbd: mov rcx, r11
    rcx = v4496;

    // 0x180ab3dc4: mov rdi, r11
    rdi = v4496;

    // 0x180ab3de6: mov r10, r15
    r10 = v4547;

    // 0x180ab3dec: mov r12, rbx
    r12 = v4108;

    // 0x180ab3df9: mov r15, rsi
    r15 = v4438;

    // 0x180ab3dfc: xor r15, r11
    r15 = v4577;

    // 0x180ab3e03: mov rcx, r15
    rcx = v4588;

    // 0x180ab3e0a: mov r9, r15
    r9 = v4588;

    // 0x180ab3e35: mov r11, rsi
    r11 = v4438;

    // 0x180ab3e38: xor r11, r10
    r11 = v4645;

    // 0x180ab3e3f: mov rcx, r11
    rcx = v4656;

    // 0x180ab3e46: mov r15, r11
    r15 = v4656;

    // 0x180ab3e74: or r9, rcx
    r9 = v4687;

    // 0x180ab3e85: xor rsi, r10
    rsi = v4730;

    // 0x180ab3e8c: mov rcx, rsi
    rcx = v4739;

    // 0x180ab3e93: mov r11, rsi
    r11 = v4739;

    // 0x180ab3ec5: mov rax, rsi
    rax = v4809;

    // 0x180ab3ed6: mov rdx, qword ptr [rbp - 0x58]
    rdx = v3237;

    // 0x180ab3eda: mov r9, rdx
    r9 = v4831;

    // 0x180ab3edd: xor r9, rsi
    r9 = v4829;

    // 0x180ab3ee4: mov rcx, r9
    rcx = v4842;

    // 0x180ab3eeb: mov rdi, r9
    rdi = v4842;

    // 0x180ab3eff: mov r11, rdx
    r11 = v4831;

    // 0x180ab3f02: mov rbx, rdx
    rbx = v4831;

    // 0x180ab3f05: xor r11, r10
    r11 = v4871;

    // 0x180ab3f0c: mov rcx, r11
    rcx = v4884;

    // 0x180ab3f13: mov rdx, r11
    rdx = v4884;

    // 0x180ab3f45: mov r9, rbx
    r9 = v4875;

    // 0x180ab3f48: mov r15, rbx
    r15 = v4875;

    // 0x180ab3f4b: xor r9, rdi
    r9 = v4951;

    // 0x180ab3f52: mov rcx, r9
    rcx = v4964;

    // 0x180ab3f59: mov r10, r9
    r10 = v4964;

    // 0x180ab3f7a: imul r8, rax
    r8 = v4619;

    // 0x180ab3f7e: mov r14, qword ptr [rbp - 0x60]
    r14 = v2917;

    // 0x180ab3f85: mov rbx, qword ptr [rbp - 0x10]
    rbx = v2886;

    // 0x180ab3f97: mov r13, r8
    r13 = v5020;

    // 0x180ab3fb8: imul rdi, rax
    rdi = v5092;

    // 0x180ab3fcd: mov r11, r15
    r11 = v4955;

    // 0x180ab3fd0: mov r8, r15
    r8 = v4955;

    // 0x180ab3fd3: xor r11, r10
    r11 = v5113;

    // 0x180ab3fda: mov rcx, r11
    rcx = v5126;

    // 0x180ab3fe1: mov r15, r11
    r15 = v5126;

    // 0x180ab3ff2: mov r10, rbx
    r10 = v5028;

    // 0x180ab4024: mov r10, r8
    r10 = v5117;

    // 0x180ab4027: xor r10, rsi
    r10 = v5216;

    // 0x180ab402e: mov rcx, r10
    rcx = v5227;

    // 0x180ab4035: mov r11, r10
    r11 = v5227;

    // 0x180ab4050: mov rcx, r11
    rcx = v5267;

    // 0x180ab406d: lea rax, [rdi + rsi]
    rax = v5100;

    // 0x180ab4092: mov r12, r14
    r12 = v5024;

    // 0x180ab40ca: mov rcx, rdx
    rcx = v5405;

    // 0x180ab40d0: mov r11, qword ptr [rbp - 0x70]
    r11 = v3185;

    // 0x180ab40d4: lea r9, [rdx + r11]
    r9 = t4;

    // 0x180ab40d8: and r9, rax
    r9 = t5;

    // 0x180ab40db: shr r11, 0x27
    r11 = t6;

    // 0x180ab40e6: adc edx, r11d
    rdx = t7;

    // 0x180ab40e9: shl rdx, 0x27
    rdx = t8;

    // 0x180ab40ed: or rdx, r9
    rdx = t9;

    // 0x180ab40fa: mov r11, rdx
    r11 = v5469;

    // 0x180ab40fd: xor r11, r9
    r11 = t10;

    // 0x180ab4100: imul r11, r9
    r11 = t11;

    // 0x180ab4104: mov rcx, r11
    rcx = v5487;

    // 0x180ab4107: shr rcx, 0x3c
    rcx = t12;

    // 0x180ab410b: mov r13, r11
    r13 = v5487;

    // 0x180ab410e: shr r13, 0x20
    r13 = t13;

    // 0x180ab4112: shr r13, cl
    r13 = t14;

    // 0x180ab4115: xor r13, r11
    r13 = t15;

    // 0x180ab4118: imul r13, r9
    r13 = t16;

    // 0x180ab4126: mov r11, rdx
    r11 = v5469;

    // 0x180ab4129: xor r11, r9
    r11 = t17;

    // 0x180ab412c: imul r11, r9
    r11 = t18;

    // 0x180ab4130: mov rcx, r11
    rcx = v5538;

    // 0x180ab4133: shr rcx, 0x3c
    rcx = t19;

    // 0x180ab4137: mov r14, r11
    r14 = v5538;

    // 0x180ab413a: shr r14, 0x20
    r14 = t20;

    // 0x180ab413e: shr r14, cl
    r14 = t21;

    // 0x180ab4141: xor r14, r11
    r14 = t22;

    // 0x180ab4144: imul r14, r9
    r14 = t23;

    // 0x180ab4148: xor r14, r13
    r14 = t24;

    // 0x180ab4155: xor r9, r14
    r9 = t25;

    // 0x180ab4162: mov r14, rdx
    r14 = v5469;

    // 0x180ab4165: xor r14, r11
    r14 = t26;

    // 0x180ab4168: imul r14, r11
    r14 = t27;

    // 0x180ab416c: mov rcx, r14
    rcx = v5605;

    // 0x180ab416f: shr rcx, 0x3c
    rcx = t28;

    // 0x180ab4173: mov r15, r14
    r15 = v5605;

    // 0x180ab4176: shr r15, 0x20
    r15 = t29;

    // 0x180ab417a: shr r15, cl
    r15 = t30;

    // 0x180ab417d: xor r15, r14
    r15 = t31;

    // 0x180ab4180: imul r15, r11
    r15 = t32;

    // 0x180ab4184: xor r15, r13
    r15 = t33;

    // 0x180ab4191: xor rcx, r15
    rcx = t34;

    // 0x180ab4194: or rcx, r9
    rcx = t35;

    // 0x180ab4197: sete r9b
    r9 = t36;

    // 0x180ab41a5: mov r14, rdx
    r14 = v5469;

    // 0x180ab41af: xor r14, r11
    r14 = t37;

    // 0x180ab41b2: imul r14, r11
    r14 = t38;

    // 0x180ab41b6: mov rcx, r14
    rcx = v5692;

    // 0x180ab41b9: shr rcx, 0x3c
    rcx = t39;

    // 0x180ab41bd: mov r15, r14
    r15 = v5692;

    // 0x180ab41c0: shr r15, 0x20
    r15 = t40;

    // 0x180ab41c4: shr r15, cl
    r15 = t41;

    // 0x180ab41d1: mov rax, qword ptr [rbp - 8]
    rax = v3107;

    // 0x180ab41d5: mov r10, qword ptr [rbp - 0x20]
    r10 = v3365;

    // 0x180ab41dd: xor r15, r14
    r15 = t42;

    // 0x180ab41e0: imul r15, r11
    r15 = t43;

    // 0x180ab41e4: and r9b, bl
    r9 = t44;

    // 0x180ab41e7: xor r15, r13
    r15 = t45;

    // 0x180ab41fc: sete al
    rax = t46;

    // 0x180ab4205: mov r10, rax
    r10 = v5779;

    // 0x180ab4212: xor rdx, r9
    rdx = t47;

    // 0x180ab4215: imul rdx, r9
    rdx = t48;

    // 0x180ab4219: mov rcx, rdx
    rcx = v5797;

    // 0x180ab421c: shr rcx, 0x3c
    rcx = t49;

    // 0x180ab4220: mov rax, rdx
    rax = v5797;

    // 0x180ab4223: shr rax, 0x20
    rax = t50;

    // 0x180ab4227: shr rax, cl
    rax = t51;

    // 0x180ab422a: xor rax, rdx
    rax = t52;

    // 0x180ab422d: imul rax, r9
    rax = t53;

    // 0x180ab4231: xor rax, r13
    rax = t54;

    // 0x180ab4238: mov rcx, rax
    rcx = v5837;

    // 0x180ab423b: mov rax, qword ptr [rbp - 0x68]
    rax = v4575;

    // 0x180ab423f: sub rcx, rax
    rcx = t55;

    // 0x180ab4242: mov r9, qword ptr [rbp - 0xb0]
    r9 = v5020;

    // 0x180ab4249: sub rcx, r9
    rcx = t56;

    // 0x180ab424c: sub rcx, rdi
    rcx = t57;

    // 0x180ab424f: sub rcx, rsi
    rcx = v5877;

    // 0x180ab4252: sub rcx, r8
    rcx = v5885;

    // 0x180ab425f: add rdx, rcx
    rdx = t58;

    // 0x180ab4273: add rax, r8
    rax = v5927;

    // 0x180ab4276: mov r9, r10
    r9 = v5786;

    // 0x180ab427d: add rax, rdx
    rax = v5935;

    // 0x180ab4280: mov rdi, rax
    rdi = v5949;

    // 0x180ab428b: mov r8, r12
    r8 = v5358;

    // 0x180ab429a: and edx, dword ptr [rbp - 0x90]
    rdx = t59;

    // 0x180ab42a0: mov rsi, qword ptr [rbp - 0x28]
    rsi = v3120;

    // 0x180ab42a4: sub rsi, rdx
    rsi = t60;

    // 0x180ab42b3: mov r12, qword ptr [rbp - 0x48]
    r12 = v5198;

    // 0x180ab42b7: mov rcx, r12
    rcx = v6020;

    // 0x180ab42ba: mov r10, qword ptr [rbp - 0x10]
    r10 = v5388;

    // 0x180ab42be: or rcx, r10
    rcx = v6024;

    // 0x180ab42c5: mov rax, qword ptr [rbp - 0xe0]
    rax = v2854;

    // 0x180ab42cc: or rax, r11
    rax = v6002;

    // 0x180ab42cf: or rax, rcx
    rax = v6026;

    // 0x180ab42d2: or rax, r9
    rax = v5943;

    // 0x180ab42d5: mov rbx, r9
    rbx = v5943;

    // 0x180ab42e0: add rax, rdx
    rax = v5983;

    // 0x180ab42f0: mov r11, r8
    r11 = v5965;

    // 0x180ab431c: mov r8, qword ptr [rbp - 0x30]
    r8 = v3172;

    // 0x180ab4320: xor rdx, r8
    rdx = t61;

    // 0x180ab4323: mov r9, qword ptr [rbp - 0x38]
    r9 = v3146;

    // 0x180ab4327: sub r9, rdx
    r9 = t62;

    // 0x180ab432c: mov rdi, qword ptr [rbp - 0xc8]
    rdi = v4032;

    // 0x180ab433a: mov r15, qword ptr [rbp - 0x88]
    r15 = v2673;

    // 0x180ab434c: mov rdi, qword ptr [rbp - 0xd8]
    rdi = v3959;

    // 0x180ab4355: or rdi, qword ptr [rbp - 0x40]
    rdi = v2921;

    // 0x180ab4359: mov r13, qword ptr [rbp - 0x80]
    r13 = v4809;

    // 0x180ab435d: or rdi, r13
    rdi = v6221;

    // 0x180ab4360: mov rax, r9
    rax = v6155;

    // 0x180ab4363: imul rdi, r9
    rdi = v6155;

    // 0x180ab4367: xor r8, qword ptr [rbp - 0x70]
    r8 = t63;

    // 0x180ab436b: lea rsi, [rdx + rdi]
    rsi = t64;

    // 0x180ab436f: sub r8, rsi
    r8 = t65;

    // 0x180ab4372: mov r14, qword ptr [rbp - 0x50]
    r14 = v5030;

    // 0x180ab4376: imul r8, r14
    r8 = v6245;

    // 0x180ab437a: mov r9, rdi
    r9 = v6232;

    // 0x180ab4380: sub rax, r8
    rax = t66;

    // 0x180ab439d: mov rdi, rcx
    rdi = v6288;

    // 0x180ab43a0: sub rdi, rdx
    rdi = t67;

    // 0x180ab43a3: sub rdi, r8
    rdi = t68;

    // 0x180ab43a6: sub rdi, r9
    rdi = t69;

    // 0x180ab43a9: add r8, rsi
    r8 = t70;

    // 0x180ab43ac: mov rdx, rax
    rdx = v6269;

    // 0x180ab43b3: sub rdi, rdx
    rdi = v6314;

    // 0x180ab43b6: sub rax, rdx
    rax = v6269;

    // 0x180ab43b9: add r8, rdx
    r8 = v6322;

    // 0x180ab43c0: sub rax, rdi
    rax = v6344;

    // 0x180ab43c3: add r8, rdi
    r8 = v6352;

    // 0x180ab43ca: add r8, rax
    r8 = v6372;

    // 0x180ab43eb: mov rdx, qword ptr [rbp - 0x98]
    rdx = v3772;

    // 0x180ab43f2: mov r12, qword ptr [rbp - 0x58]
    r12 = v3237;

    // 0x180ab441e: add rax, r12
    rax = v6443;

    // 0x180ab4425: add r12, rcx
    r12 = v6288;

    // 0x180ab4432: mov rdx, qword ptr [rbp - 0x110]
    rdx = v3159;

    // 0x180ab4439: mov rsi, rdx
    rsi = v6493;

    // 0x180ab443c: imul rsi, rax
    rsi = t71;

    // 0x180ab4440: add rcx, rsi
    rcx = t72;

    // 0x180ab4443: mov r9, qword ptr [rbp - 0x108]
    r9 = v2979;

    // 0x180ab444a: add r9, rsi
    r9 = t73;

    // 0x180ab444d: mov r11, qword ptr [rbp - 0x78]
    r11 = v4068;

    // 0x180ab4451: imul r9, r11
    r9 = v6511;

    // 0x180ab4458: imul rax, rdx
    rax = t74;

    // 0x180ab445c: mov r10, rdx
    r10 = v6493;

    // 0x180ab445f: sub rax, r9
    rax = t75;

    // 0x180ab4462: mov r8, r13
    r8 = v6221;

    // 0x180ab4465: mov rdx, r13
    rdx = v6221;

    // 0x180ab4468: imul rdx, rax
    rdx = v6538;

    // 0x180ab446c: lea rdi, [r9 + rdx]
    rdi = t76;

    // 0x180ab4470: sub rsi, rdi
    rsi = t77;

    // 0x180ab4473: add rbx, rsi
    rbx = t78;

    // 0x180ab4476: imul rbx, r14
    rbx = v6564;

    // 0x180ab447a: sub rax, rdx
    rax = t79;

    // 0x180ab447d: sub rax, rbx
    rax = t80;

    // 0x180ab448a: imul rsi, r10
    rsi = t81;

    // 0x180ab448e: add rsi, r9
    rsi = t82;

    // 0x180ab4491: sub rcx, r9
    rcx = t83;

    // 0x180ab449e: imul r13, r10
    r13 = t84;

    // 0x180ab44a2: sub r13, rdi
    r13 = t85;

    // 0x180ab44a5: sub rcx, rbx
    rcx = t86;

    // 0x180ab44a8: sub rcx, rdx
    rcx = t87;

    // 0x180ab44ab: add rdx, rsi
    rdx = t88;

    // 0x180ab44ae: sub r13, rbx
    r13 = t89;

    // 0x180ab44b1: add rdx, rbx
    rdx = t90;

    // 0x180ab44b9: sub rcx, rax
    rcx = v6636;

    // 0x180ab44bc: sub r13, rax
    r13 = v6652;

    // 0x180ab44bf: add rdx, rax
    rdx = v6660;

    // 0x180ab44c7: sub r13, rcx
    r13 = v6680;

    // 0x180ab44ca: add rdx, rcx
    rdx = v6688;

    // 0x180ab44d2: add rdx, r13
    rdx = v6708;

    // 0x180ab44d5: mov r10, r15
    r10 = v6179;

    // 0x180ab44df: mov r9, qword ptr [rbp - 0x118]
    r9 = v3198;

    // 0x180ab44e6: mov r14, qword ptr [rbp - 0xf0]
    r14 = v3254;

    // 0x180ab44ed: sub r9, r14
    r9 = v6741;

    // 0x180ab44f0: mov rbx, r8
    rbx = v6546;

    // 0x180ab44f6: mov rax, qword ptr [rbp - 0x60]
    rax = v2917;

    // 0x180ab4510: mov rsi, qword ptr [rbp - 0x90]
    rsi = v3224;

    // 0x180ab4517: imul r15, rsi
    r15 = t91;

    // 0x180ab451b: mov r8, rbx
    r8 = v6755;

    // 0x180ab451e: imul rbx, rsi
    rbx = v6785;

    // 0x180ab452c: mov r13, rbx
    r13 = v6793;

    // 0x180ab452f: imul r13, rdi
    r13 = t92;

    // 0x180ab4537: imul rdx, rsi
    rdx = t93;

    // 0x180ab453b: imul rdi, rsi
    rdi = t94;

    // 0x180ab4549: imul rax, rsi
    rax = t95;

    // 0x180ab454d: shr rsi, cl
    rsi = t96;

    // 0x180ab4550: imul r8, r9
    r8 = v6745;

    // 0x180ab4554: add rdx, rsi
    rdx = t97;

    // 0x180ab4557: sub rsi, r14
    rsi = v6821;

    // 0x180ab455a: lea rcx, [r8 + r14]
    rcx = v6828;

    // 0x180ab455e: sub rsi, r8
    rsi = t98;

    // 0x180ab4561: sub r9, r8
    r9 = t99;

    // 0x180ab4564: mov r11, qword ptr [rbp - 0x50]
    r11 = v5030;

    // 0x180ab4568: imul rsi, r11
    rsi = v6850;

    // 0x180ab456c: add rcx, rsi
    rcx = t100;

    // 0x180ab456f: mov r8, r9
    r8 = v6858;

    // 0x180ab4572: sub r8, rsi
    r8 = t101;

    // 0x180ab4575: mov r9, qword ptr [rbp - 8]
    r9 = v5943;

    // 0x180ab4579: mov rsi, r9
    rsi = v6890;

    // 0x180ab457c: mov r14, qword ptr [rbp - 0x18]
    r14 = v6026;

    // 0x180ab4580: or rsi, r14
    rsi = v6894;

    // 0x180ab4587: add r8, rcx
    r8 = v6872;

    // 0x180ab4591: mov rsi, qword ptr [rbp - 0x120]
    rsi = v3321;

    // 0x180ab4598: or rsi, qword ptr [rbp - 0x28]
    rsi = v6926;

    // 0x180ab459c: mov rcx, qword ptr [rbp - 0x128]
    rcx = v3211;

    // 0x180ab45a3: mov r8, qword ptr [rbp - 0x70]
    r8 = v3185;

    // 0x180ab45a7: sub rcx, r8
    rcx = t102;

    // 0x180ab45aa: or rsi, r9
    rsi = v6928;

    // 0x180ab45ad: imul rsi, rcx
    rsi = v6939;

    // 0x180ab45b1: add rsi, r8
    rsi = t103;

    // 0x180ab45bb: add r13, r15
    r13 = t104;

    // 0x180ab45c8: imul rbx, rsi
    rbx = t105;

    // 0x180ab45cc: add rdx, rbx
    rdx = t106;

    // 0x180ab45cf: imul rdx, r11
    rdx = v6991;

    // 0x180ab45d3: mov rsi, r11
    rsi = v6866;

    // 0x180ab45d6: add r13, rdx
    r13 = t107;

    // 0x180ab45d9: sub rbx, rdx
    rbx = t108;

    // 0x180ab45dc: add rdi, rbx
    rdi = t109;

    // 0x180ab45e3: add rax, rbx
    rax = t110;

    // 0x180ab45e6: add r13, rdi
    r13 = v7005;

    // 0x180ab45e9: sub rax, rdi
    rax = v7033;

    // 0x180ab45f0: add rax, r13
    rax = v7041;

    // 0x180ab4613: mov rcx, qword ptr [rbp - 0x58]
    rcx = v3237;

    // 0x180ab462c: mov rcx, rax
    rcx = v7103;

    // 0x180ab462f: mov r9, qword ptr [rbp - 0xf8]
    r9 = v4112;

    // 0x180ab4636: mov rax, qword ptr [rbp - 0x38]
    rax = v6464;

    // 0x180ab463a: add r9, rax
    r9 = v7111;

    // 0x180ab4642: mov r14, qword ptr [rbp - 0x40]
    r14 = v6449;

    // 0x180ab4646: add r12, r14
    r12 = v6483;

    // 0x180ab4649: sub r14, r9
    r14 = v7125;

    // 0x180ab464c: add r14, rcx
    r14 = v7107;

    // 0x180ab464f: mov r15, qword ptr [rbp - 0x48]
    r15 = v5198;

    // 0x180ab4653: mov rdx, r15
    rdx = v7151;

    // 0x180ab4656: or rdx, rsi
    rdx = v7003;

    // 0x180ab4659: mov r13, qword ptr [rbp - 0x80]
    r13 = v4809;

    // 0x180ab466e: mov r10, qword ptr [rbp - 0xc0]
    r10 = v5469;

    // 0x180ab4675: mov rdi, r10
    rdi = v7177;

    // 0x180ab4678: xor rdi, rsi
    rdi = t111;

    // 0x180ab467b: imul rdi, rsi
    rdi = t112;

    // 0x180ab467f: mov rcx, rdi
    rcx = v7188;

    // 0x180ab4682: shr rcx, 0x3c
    rcx = t113;

    // 0x180ab4686: mov r8, rdi
    r8 = v7188;

    // 0x180ab4689: shr r8, 0x20
    r8 = t114;

    // 0x180ab468d: shr r8, cl
    r8 = t115;

    // 0x180ab4690: xor r8, rdi
    r8 = t116;

    // 0x180ab4693: imul r8, rsi
    r8 = t117;

    // 0x180ab46a1: mov rdi, r10
    rdi = v7177;

    // 0x180ab46a4: xor rdi, rsi
    rdi = t118;

    // 0x180ab46a7: imul rdi, rsi
    rdi = t119;

    // 0x180ab46ab: mov rcx, rdi
    rcx = v7239;

    // 0x180ab46ae: mov r10, rdi
    r10 = v7239;

    // 0x180ab46b1: shr rcx, 0x3c
    rcx = t120;

    // 0x180ab46b5: shr rdi, 0x20
    rdi = t121;

    // 0x180ab46b9: shr rdi, cl
    rdi = t122;

    // 0x180ab46bc: xor rdi, r10
    rdi = t123;

    // 0x180ab46bf: imul rdi, rsi
    rdi = t124;

    // 0x180ab46c3: xor rdi, r8
    rdi = t125;

    // 0x180ab46d0: xor rcx, rdi
    rcx = t126;

    // 0x180ab46dd: add rsi, rcx
    rsi = t127;

    // 0x180ab46e0: mov rcx, rsi
    rcx = v7297;

    // 0x180ab46ed: and rcx, r10
    rcx = t128;

    // 0x180ab46f0: mov r8, qword ptr [rbp - 0xa0]
    r8 = v2792;

    // 0x180ab46f7: lea rdi, [rsi + r8]
    rdi = t129;

    // 0x180ab46fb: and rdi, r10
    rdi = t130;

    // 0x180ab46fe: sub r12, r9
    r12 = v7127;

    // 0x180ab4701: sub r12, rdx
    r12 = v7327;

    // 0x180ab4704: mov r10, qword ptr [rbp - 0x10]
    r10 = v5388;

    // 0x180ab470c: sub rax, r9
    rax = v7111;

    // 0x180ab4713: shr rsi, 0x27
    rsi = t131;

    // 0x180ab471a: adc esi, r8d
    rsi = t132;

    // 0x180ab471d: shl rsi, 0x27
    rsi = t133;

    // 0x180ab4721: or rsi, rdi
    rsi = t134;

    // 0x180ab472e: imul rcx, rsi
    rcx = t135;

    // 0x180ab4732: add rcx, rax
    rcx = v7404;

    // 0x180ab4735: add rbx, r11
    rbx = v7090;

    // 0x180ab4738: add rbx, r9
    rbx = v7121;

    // 0x180ab473b: sub rcx, rdx
    rcx = v7408;

    // 0x180ab473e: add rbx, rdx
    rbx = v7171;

    // 0x180ab4741: sub rcx, r12
    rcx = v7432;

    // 0x180ab4744: add rbx, r12
    rbx = v7345;

    // 0x180ab4747: mov r11, qword ptr [rbp - 8]
    r11 = v5943;

    // 0x180ab474f: add rbx, rcx
    rbx = v7466;

    // 0x180ab4752: mov r12, qword ptr [rbp - 0x88]
    r12 = v2673;

    // 0x180ab4780: mov r14, r13
    r14 = v7162;

    // 0x180ab4783: imul rax, r13
    rax = v7493;

    // 0x180ab4787: mov r8, qword ptr [rbp - 0xa8]
    r8 = v3082;

    // 0x180ab4792: mov r9, qword ptr [rbp - 0x130]
    r9 = v3133;

    // 0x180ab4799: mov rsi, r9
    rsi = v7520;

    // 0x180ab47b3: mov r13, r15
    r13 = v7151;

    // 0x180ab47b6: sub rsi, rcx
    rsi = v7532;

    // 0x180ab47c6: add rax, rcx
    rax = v7512;

    // 0x180ab47c9: mov rsi, qword ptr [rbp - 0x20]
    rsi = v5837;

    // 0x180ab47cd: sub rsi, rax
    rsi = t136;

    // 0x180ab47d4: mov rbx, r10
    rbx = v7343;

    // 0x180ab47d7: sub rsi, rdi
    rsi = v7584;

    // 0x180ab47e4: add rax, rsi
    rax = t137;

    // 0x180ab47e7: add rcx, rdx
    rcx = v7518;

    // 0x180ab47ea: add rcx, rdi
    rcx = v7616;

    // 0x180ab47fe: mov r15, r11
    r15 = v7464;

    // 0x180ab4801: add rdx, rax
    rdx = v7634;

    // 0x180ab480c: mov rcx, r9
    rcx = v7520;

    // 0x180ab480f: mov rax, qword ptr [rbp - 0x68]
    rax = v6125;

    // 0x180ab481c: mov rsi, qword ptr [rbp - 0xe8]
    rsi = v5267;

    // 0x180ab4847: add rcx, rdx
    rcx = v7717;

    // 0x180ab4852: mov rdi, qword ptr [rbp - 0x98]
    rdi = v3772;

    // 0x180ab4871: add rcx, r10
    rcx = v7756;

    // 0x180ab4874: imul rcx, qword ptr [rbp - 0x78]
    rcx = v7758;

    // 0x180ab4889: imul rdx, r14
    rdx = v7780;

    // 0x180ab48a1: imul rsi, qword ptr [rbp - 0x50]
    rsi = v7806;

    // 0x180ab48ba: sub r10, r8
    r10 = v7818;

    // 0x180ab48ce: sub r10, r9
    r10 = v7840;

    // 0x180ab48e2: add rcx, rdi
    rcx = v7766;

    // 0x180ab48eb: add rcx, r8
    rcx = v7900;

    // 0x180ab48ee: add rcx, r9
    rcx = v7908;

    // 0x180ab48f1: add rcx, r10
    rcx = v7916;

    // 0x180ab490b: pop rbp
    rbp = v2057;

    // 0x1803eda7d: mov rsp, r12
    rsp = v7478;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v6084;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v6384;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v6720;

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
    r9 = v6907;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v6958;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v7061;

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
    rax = v7470;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x180185f47: mov rsi, r9
    rsi = v8004;

    // 0x180185f4a: mov rdi, rcx
    rdi = v7990;

    // 0x180185f57: mov r15, rcx
    r15 = v7990;

    // 0x180185f5a: imul r15, r14
    r15 = t138;

    // 0x180185f5e: mov r13, r15
    r13 = v8154;

    // 0x180185f61: shr r13, 0x20
    r13 = t139;

    // 0x180185f65: mov rbx, r15
    rbx = v8154;

    // 0x180185f68: shr rbx, 0x3c
    rbx = t140;

    // 0x180185f6c: mov r12, r13
    r12 = v8160;

    // 0x180185f6f: mov ecx, ebx
    rcx = t141;

    // 0x180185f71: shr r12, cl
    r12 = t142;

    // 0x180185f74: xor r12, r15
    r12 = t143;

    // 0x180185f77: imul r12, r14
    r12 = t144;

    // 0x180185f7b: xor r12, rdi
    r12 = t145;

    // 0x180185f7e: shl rsi, 9
    rsi = t146;

    // 0x180185f82: or rsi, r8
    rsi = t147;

    // 0x180185f97: mov ecx, ebx
    rcx = t148;

    // 0x180185f99: shr r13, cl
    r13 = t149;

    // 0x180185f9c: xor r15, r13
    r15 = t150;

    // 0x180185f9f: imul r15, r14
    r15 = t151;

    // 0x180185fa3: xor r15, rdi
    r15 = t152;

    // 0x180185fb0: imul rax, r12
    rax = t153;

    // 0x180185fbb: neg rax
    rax = t154;

    // 0x180185fbe: mov rbx, qword ptr [rcx + rax]
    rbx = 0x0;

    // 0x180185fcc: imul rax, r12
    rax = t155;

    // 0x180185fd7: neg rax
    rax = t156;

    // 0x180185fda: mov rcx, qword ptr [rcx + rax]
    rcx = 0x0;

    // 0x180185fe8: imul rax, r12
    rax = t157;

    // 0x180185ff3: neg rax
    rax = t158;

    // 0x180185ff6: mov r14, qword ptr [rdx + rax]
    r14 = 0x0;

    // 0x180186004: imul rax, r12
    rax = t159;

    // 0x18018600f: neg rax
    rax = t160;

    // 0x180186012: mov rdx, qword ptr [rdx + rax]
    rdx = 0x0;

    // 0x180186020: imul rax, r15
    rax = t161;

    // 0x18018602e: xor r8, rdi
    r8 = t162;

    // 0x180186031: xor r8, rax
    r8 = t163;

    // 0x18018603e: imul rax, r12
    rax = t164;

    // 0x180186049: sub r9, rax
    r9 = t165;

    // 0x18018604c: call r9
    rsp = 0x7fff001fef98;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t166;
    *(uint8_t*)0x7fff001fee4e = t167;
    *(uint8_t*)0x7fff001fee4d = t168;
    *(uint8_t*)0x7fff001fee4c = t169;
    *(uint8_t*)0x7fff001fee4b = t170;
    *(uint8_t*)0x7fff001fee4a = t171;
    *(uint8_t*)0x7fff001fee49 = t172;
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
    *(uint8_t*)0x7fff001fee7f = t173;
    *(uint8_t*)0x7fff001fee7e = t174;
    *(uint8_t*)0x7fff001fee7d = t175;
    *(uint8_t*)0x7fff001fee7c = t176;
    *(uint8_t*)0x7fff001fee7b = t177;
    *(uint8_t*)0x7fff001fee7a = t178;
    *(uint8_t*)0x7fff001fee79 = t179;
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
    *(uint8_t*)0x7fff001fee27 = t180;
    *(uint8_t*)0x7fff001fee26 = t181;
    *(uint8_t*)0x7fff001fee25 = t182;
    *(uint8_t*)0x7fff001fee24 = t183;
    *(uint8_t*)0x7fff001fee23 = t184;
    *(uint8_t*)0x7fff001fee22 = t185;
    *(uint8_t*)0x7fff001fee21 = t186;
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
    *(uint8_t*)0x7fff001feebf = t187;
    *(uint8_t*)0x7fff001feebe = t188;
    *(uint8_t*)0x7fff001feebd = t189;
    *(uint8_t*)0x7fff001feebc = t190;
    *(uint8_t*)0x7fff001feebb = t191;
    *(uint8_t*)0x7fff001feeba = t192;
    *(uint8_t*)0x7fff001feeb9 = t193;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t194;
    *(uint8_t*)0x7fff001feec6 = t195;
    *(uint8_t*)0x7fff001feec5 = t196;
    *(uint8_t*)0x7fff001feec4 = t197;
    *(uint8_t*)0x7fff001feec3 = t198;
    *(uint8_t*)0x7fff001feec2 = t199;
    *(uint8_t*)0x7fff001feec1 = t200;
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
    *(uint8_t*)0x7fff001feee7 = t201;
    *(uint8_t*)0x7fff001feee6 = t202;
    *(uint8_t*)0x7fff001feee5 = t203;
    *(uint8_t*)0x7fff001feee4 = t204;
    *(uint8_t*)0x7fff001feee3 = t205;
    *(uint8_t*)0x7fff001feee2 = t206;
    *(uint8_t*)0x7fff001feee1 = t207;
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
    *(uint8_t*)0x7fff001feeff = t208;
    *(uint8_t*)0x7fff001feefe = t209;
    *(uint8_t*)0x7fff001feefd = t210;
    *(uint8_t*)0x7fff001feefc = t211;
    *(uint8_t*)0x7fff001feefb = t212;
    *(uint8_t*)0x7fff001feefa = t213;
    *(uint8_t*)0x7fff001feef9 = t214;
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
    *(uint8_t*)0x7fff001fef0f = t215;
    *(uint8_t*)0x7fff001fef0e = t216;
    *(uint8_t*)0x7fff001fef0d = t217;
    *(uint8_t*)0x7fff001fef0c = t218;
    *(uint8_t*)0x7fff001fef0b = t219;
    *(uint8_t*)0x7fff001fef0a = t220;
    *(uint8_t*)0x7fff001fef09 = t221;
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
    *(uint8_t*)0x7fff001fef37 = t222;
    *(uint8_t*)0x7fff001fef36 = t223;
    *(uint8_t*)0x7fff001fef35 = t224;
    *(uint8_t*)0x7fff001fef34 = t225;
    *(uint8_t*)0x7fff001fef33 = t226;
    *(uint8_t*)0x7fff001fef32 = t227;
    *(uint8_t*)0x7fff001fef31 = t228;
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
    *(uint8_t*)0x7fff001fef67 = t229;
    *(uint8_t*)0x7fff001fef66 = t230;
    *(uint8_t*)0x7fff001fef65 = t231;
    *(uint8_t*)0x7fff001fef64 = t232;
    *(uint8_t*)0x7fff001fef63 = t233;
    *(uint8_t*)0x7fff001fef62 = t234;
    *(uint8_t*)0x7fff001fef61 = t235;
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
    *(uint8_t*)0x7fff001fef7f = t236;
    *(uint8_t*)0x7fff001fef7e = t237;
    *(uint8_t*)0x7fff001fef7d = t238;
    *(uint8_t*)0x7fff001fef7c = t239;
    *(uint8_t*)0x7fff001fef7b = t240;
    *(uint8_t*)0x7fff001fef7a = t241;
    *(uint8_t*)0x7fff001fef79 = t242;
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
    *(uint8_t*)0x7fff001fefbf = t243;
    *(uint8_t*)0x7fff001fefbe = t244;
    *(uint8_t*)0x7fff001fefbd = t245;
    *(uint8_t*)0x7fff001fefbc = t246;
    *(uint8_t*)0x7fff001fefbb = t247;
    *(uint8_t*)0x7fff001fefba = t248;
    *(uint8_t*)0x7fff001fefb9 = t249;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803ffe0e: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x18106f46b: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x18106f47c: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x180ab3822: push rbp
    *(uint8_t*)0x7fff001fee37 = t243;
    *(uint8_t*)0x7fff001fee36 = t244;
    *(uint8_t*)0x7fff001fee35 = t245;
    *(uint8_t*)0x7fff001fee34 = t246;
    *(uint8_t*)0x7fff001fee33 = t247;
    *(uint8_t*)0x7fff001fee32 = t248;
    *(uint8_t*)0x7fff001fee31 = t249;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180ab3877: cmp r9, rdx
    *(bytes<0>*)<sym> = 0xa4835f0097370fd;

    // 0x180ab387e: mov qword ptr [rbp - 0xe0], r14
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v2854;

    // 0x180ab3891: cmp r9, rdx
    *(bytes<0>*)<sym> = 0xa4835f0097370fe;

    // 0x180ab38a6: cmp r9, rdi
    *(bytes<0>*)<sym> = 0x684ce260027b3c92;

    // 0x180ab38b6: cmp r9, rdi
    *(bytes<0>*)<sym> = 0x684ce260027b3c91;

    // 0x180ab38c5: mov qword ptr [rbp - 0x40], rdi
    *(uint64_t*)0x7fff001fedf0 = v2921;

    // 0x180ab38cf: mov qword ptr [rbp - 0x10], r11
    *(uint64_t*)0x7fff001fee20 = v2886;

    // 0x180ab38e1: mov qword ptr [rbp - 0xa0], r10
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x7f;
    *(uint8_t*)0x7fff001fed94 = 0xff;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x1f;
    *(uint8_t*)0x7fff001fed91 = 0xf0;
    *(uint64_t*)0x7fff001fed90 = v2792;

    // 0x180ab38f1: mov qword ptr [rbp - 0x108], r8
    *(uint8_t*)0x7fff001fed2f = 0x2b;
    *(uint8_t*)0x7fff001fed2e = 0xc3;
    *(uint8_t*)0x7fff001fed2d = 0xec;
    *(uint8_t*)0x7fff001fed2c = 0x56;
    *(uint8_t*)0x7fff001fed2b = 0x26;
    *(uint8_t*)0x7fff001fed2a = 0x9c;
    *(uint8_t*)0x7fff001fed29 = 0x3a;
    *(uint64_t*)0x7fff001fed28 = v2979;

    // 0x180ab3943: mov qword ptr [rbp - 0xa8], rsi
    *(uint8_t*)0x7fff001fed8f = 0x71;
    *(uint8_t*)0x7fff001fed8e = 0x3;
    *(uint8_t*)0x7fff001fed8d = 0x94;
    *(uint8_t*)0x7fff001fed8c = 0xa7;
    *(uint8_t*)0x7fff001fed8b = 0x34;
    *(uint8_t*)0x7fff001fed8a = 0xbc;
    *(uint8_t*)0x7fff001fed89 = 0xc2;
    *(uint64_t*)0x7fff001fed88 = v3082;

    // 0x180ab3956: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = t250;
    *(uint8_t*)0x7fff001fee2e = t251;
    *(uint8_t*)0x7fff001fee2d = t252;
    *(uint8_t*)0x7fff001fee2c = t253;
    *(uint8_t*)0x7fff001fee2b = t254;
    *(uint8_t*)0x7fff001fee2a = t255;
    *(uint8_t*)0x7fff001fee29 = t256;
    *(uint64_t*)0x7fff001fee28 = v3107;

    // 0x180ab395f: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t257;
    *(uint8_t*)0x7fff001fee0e = t258;
    *(uint8_t*)0x7fff001fee0d = t259;
    *(uint8_t*)0x7fff001fee0c = t260;
    *(uint8_t*)0x7fff001fee0b = t261;
    *(uint8_t*)0x7fff001fee0a = t262;
    *(uint8_t*)0x7fff001fee09 = t263;
    *(uint64_t*)0x7fff001fee08 = v3120;

    // 0x180ab3968: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x1;
    *(uint8_t*)0x7fff001fed03 = 0x7f;
    *(uint8_t*)0x7fff001fed02 = 0xff;
    *(uint8_t*)0x7fff001fed01 = 0xb6;
    *(uint64_t*)0x7fff001fed00 = v3133;

    // 0x180ab3974: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t264;
    *(uint8_t*)0x7fff001fedfe = t265;
    *(uint8_t*)0x7fff001fedfd = t266;
    *(uint8_t*)0x7fff001fedfc = t267;
    *(uint8_t*)0x7fff001fedfb = t268;
    *(uint8_t*)0x7fff001fedfa = t269;
    *(uint8_t*)0x7fff001fedf9 = t270;
    *(uint64_t*)0x7fff001fedf8 = v3146;

    // 0x180ab3980: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = t271;
    *(uint8_t*)0x7fff001fed26 = t272;
    *(uint8_t*)0x7fff001fed25 = t273;
    *(uint8_t*)0x7fff001fed24 = t274;
    *(uint8_t*)0x7fff001fed23 = t275;
    *(uint8_t*)0x7fff001fed22 = t276;
    *(uint8_t*)0x7fff001fed21 = t277;
    *(uint64_t*)0x7fff001fed20 = v3159;

    // 0x180ab398f: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t278;
    *(uint8_t*)0x7fff001fee06 = t279;
    *(uint8_t*)0x7fff001fee05 = t280;
    *(uint8_t*)0x7fff001fee04 = t281;
    *(uint8_t*)0x7fff001fee03 = t282;
    *(uint8_t*)0x7fff001fee02 = t283;
    *(uint8_t*)0x7fff001fee01 = t284;
    *(uint64_t*)0x7fff001fee00 = v3172;

    // 0x180ab399b: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t285;
    *(uint8_t*)0x7fff001fedc6 = t286;
    *(uint8_t*)0x7fff001fedc5 = t287;
    *(uint8_t*)0x7fff001fedc4 = t288;
    *(uint8_t*)0x7fff001fedc3 = t289;
    *(uint8_t*)0x7fff001fedc2 = t290;
    *(uint8_t*)0x7fff001fedc1 = t291;
    *(uint64_t*)0x7fff001fedc0 = v3185;

    // 0x180ab39a7: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = t292;
    *(uint8_t*)0x7fff001fed1e = t293;
    *(uint8_t*)0x7fff001fed1d = t294;
    *(uint8_t*)0x7fff001fed1c = t295;
    *(uint8_t*)0x7fff001fed1b = t296;
    *(uint8_t*)0x7fff001fed1a = t297;
    *(uint8_t*)0x7fff001fed19 = t298;
    *(uint64_t*)0x7fff001fed18 = v3198;

    // 0x180ab39b6: mov qword ptr [rbp - 0x128], rsi
    *(uint8_t*)0x7fff001fed0f = t299;
    *(uint8_t*)0x7fff001fed0e = t300;
    *(uint8_t*)0x7fff001fed0d = t301;
    *(uint8_t*)0x7fff001fed0c = t302;
    *(uint8_t*)0x7fff001fed0b = t303;
    *(uint8_t*)0x7fff001fed0a = t304;
    *(uint8_t*)0x7fff001fed09 = t305;
    *(uint64_t*)0x7fff001fed08 = v3211;

    // 0x180ab39c5: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t306;
    *(uint8_t*)0x7fff001feda6 = t307;
    *(uint8_t*)0x7fff001feda5 = t308;
    *(uint8_t*)0x7fff001feda4 = t309;
    *(uint8_t*)0x7fff001feda3 = t310;
    *(uint8_t*)0x7fff001feda2 = t311;
    *(uint8_t*)0x7fff001feda1 = t312;
    *(uint64_t*)0x7fff001feda0 = v3224;

    // 0x180ab39d4: mov qword ptr [rbp - 0x58], rsi
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v3237;

    // 0x180ab39f7: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0xef;
    *(uint8_t*)0x7fff001fedd6 = 0xeb;
    *(uint8_t*)0x7fff001fedd5 = 0xde;
    *(uint8_t*)0x7fff001fedd4 = 0xbf;
    *(uint8_t*)0x7fff001fedd3 = 0x2f;
    *(uint8_t*)0x7fff001fedd2 = 0x2d;
    *(uint8_t*)0x7fff001fedd1 = 0x41;
    *(uint64_t*)0x7fff001fedd0 = v2917;

    // 0x180ab3a1d: cmp r8, rcx
    *(bytes<0>*)<sym> = 0xff21da775b8e7217;

    // 0x180ab3a23: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v3321;

    // 0x180ab3a34: cmp r8, rcx
    *(bytes<0>*)<sym> = 0xff21da775b8e7218;

    // 0x180ab3a4c: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t313;
    *(uint8_t*)0x7fff001fee16 = t314;
    *(uint8_t*)0x7fff001fee15 = t315;
    *(uint8_t*)0x7fff001fee14 = t316;
    *(uint8_t*)0x7fff001fee13 = t317;
    *(uint8_t*)0x7fff001fee12 = t318;
    *(uint8_t*)0x7fff001fee11 = t319;
    *(uint64_t*)0x7fff001fee10 = v3365;

    // 0x180ab3b73: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x65e879f483e43ccb;

    // 0x180ab3ba8: mov qword ptr [rbp - 0x98], r10
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v3772;

    // 0x180ab3bf2: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = 0x70;
    *(uint8_t*)0x7fff001fed66 = 0x80;
    *(uint8_t*)0x7fff001fed65 = 0xba;
    *(uint8_t*)0x7fff001fed64 = 0x69;
    *(uint8_t*)0x7fff001fed63 = 0x99;
    *(uint8_t*)0x7fff001fed62 = 0xbd;
    *(uint8_t*)0x7fff001fed61 = 0x28;
    *(uint64_t*)0x7fff001fed60 = v3863;

    // 0x180ab3c3e: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v3959;

    // 0x180ab3c81: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = 0x9;
    *(uint8_t*)0x7fff001fed6e = 0x31;
    *(uint8_t*)0x7fff001fed6d = 0xa;
    *(uint8_t*)0x7fff001fed6c = 0x36;
    *(uint8_t*)0x7fff001fed6b = 0x45;
    *(uint8_t*)0x7fff001fed6a = 0x2e;
    *(uint8_t*)0x7fff001fed69 = 0x7;
    *(uint64_t*)0x7fff001fed68 = v4032;

    // 0x180ab3c98: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v4068;

    // 0x180ab3cd0: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v4112;

    // 0x180ab3ce4: mov qword ptr [rbp - 0xf0], r13
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v3254;

    // 0x180ab3cf1: test r10d, 0x1ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ab3cff: cmp r15d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ab3d08: mov qword ptr [rbp - 0x88], r12
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x7f;
    *(uint8_t*)0x7fff001fedac = 0xff;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x1f;
    *(uint8_t*)0x7fff001feda9 = 0xee;
    *(uint64_t*)0x7fff001feda8 = v2673;

    // 0x180ab3d32: cmp r9d, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ab3d3c: test r12d, 0x1ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ab3d53: test edi, 0x1ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ab3ddf: mov qword ptr [rbp - 0x100], r15
    *(uint8_t*)0x7fff001fed37 = 0x31;
    *(uint8_t*)0x7fff001fed36 = 0x8c;
    *(uint8_t*)0x7fff001fed35 = 0x17;
    *(uint8_t*)0x7fff001fed34 = 0xfd;
    *(uint8_t*)0x7fff001fed33 = 0x51;
    *(uint8_t*)0x7fff001fed32 = 0xc7;
    *(uint8_t*)0x7fff001fed31 = 0x27;
    *(uint64_t*)0x7fff001fed30 = v4547;

    // 0x180ab3eb4: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ab3ec8: mov qword ptr [rbp - 0x80], rsi
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v4809;

    // 0x180ab3f8b: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v5030;

    // 0x180ab3f8f: mov qword ptr [rbp - 0x68], r12
    *(uint64_t*)0x7fff001fedc8 = v4575;

    // 0x180ab3f9a: mov qword ptr [rbp - 0xb0], r8
    *(uint8_t*)0x7fff001fed87 = 0xd1;
    *(uint8_t*)0x7fff001fed86 = 0xc0;
    *(uint8_t*)0x7fff001fed85 = 0x90;
    *(uint8_t*)0x7fff001fed84 = 0x2e;
    *(uint8_t*)0x7fff001fed83 = 0x5a;
    *(uint8_t*)0x7fff001fed82 = 0xb8;
    *(uint8_t*)0x7fff001fed81 = 0xe6;
    *(uint64_t*)0x7fff001fed80 = v5020;

    // 0x180ab4005: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x67b6877b04fcd7ff;

    // 0x180ab4016: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v5198;

    // 0x180ab4049: mov qword ptr [rbp - 0xe8], r11
    *(uint8_t*)0x7fff001fed4f = 0x14;
    *(uint8_t*)0x7fff001fed4e = 0xba;
    *(uint8_t*)0x7fff001fed4d = 0x84;
    *(uint8_t*)0x7fff001fed4c = 0x75;
    *(uint8_t*)0x7fff001fed4b = 0x5b;
    *(uint8_t*)0x7fff001fed4a = 0xbf;
    *(uint8_t*)0x7fff001fed49 = 0x27;
    *(uint64_t*)0x7fff001fed48 = v5267;

    // 0x180ab4071: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = 0x13;
    *(uint8_t*)0x7fff001fed7e = 0x84;
    *(uint8_t*)0x7fff001fed7d = 0xbf;
    *(uint8_t*)0x7fff001fed7c = 0xd;
    *(uint8_t*)0x7fff001fed7b = 0x35;
    *(uint8_t*)0x7fff001fed7a = 0x9f;
    *(uint8_t*)0x7fff001fed79 = 0x78;
    *(uint64_t*)0x7fff001fed78 = v5325;

    // 0x180ab40b0: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5388;

    // 0x180ab40e3: cmp r9, rcx
    *(bytes<0>*)<sym> = t320;

    // 0x180ab40e6: adc edx, r11d
    *(bytes<0>*)<sym> = t321;

    // 0x180ab41a8: mov qword ptr [rbp - 0xc0], rdx
    *(uint8_t*)0x7fff001fed77 = t322;
    *(uint8_t*)0x7fff001fed76 = t323;
    *(uint8_t*)0x7fff001fed75 = t324;
    *(uint8_t*)0x7fff001fed74 = t325;
    *(uint8_t*)0x7fff001fed73 = t326;
    *(uint8_t*)0x7fff001fed72 = t327;
    *(uint8_t*)0x7fff001fed71 = t328;
    *(uint64_t*)0x7fff001fed70 = v5469;

    // 0x180ab41d9: mov qword ptr [rcx + r10], rax
    *(uint8_t*)0x5f = t329;
    *(uint8_t*)0x5e = t330;
    *(uint8_t*)0x5d = t331;
    *(uint8_t*)0x5c = t332;
    *(uint8_t*)0x5b = t333;
    *(uint8_t*)0x5a = t334;
    *(uint8_t*)0x59 = t335;
    *(uint64_t*)0x58 = v5723;

    // 0x180ab41f4: cmp r15, rcx
    *(bytes<0>*)<sym> = t336;

    // 0x180ab4234: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t337;
    *(uint8_t*)0x7fff001fee16 = t338;
    *(uint8_t*)0x7fff001fee15 = t339;
    *(uint8_t*)0x7fff001fee14 = t340;
    *(uint8_t*)0x7fff001fee13 = t341;
    *(uint8_t*)0x7fff001fee12 = t342;
    *(uint8_t*)0x7fff001fee11 = t343;
    *(uint64_t*)0x7fff001fee10 = v5837;

    // 0x180ab429a: and edx, dword ptr [rbp - 0x90]
    *(bytes<0>*)<sym> = t344;

    // 0x180ab42af: mov qword ptr [rbp - 0x28], r11
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v6002;

    // 0x180ab42c1: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v6026;

    // 0x180ab42d8: mov qword ptr [rbp - 8], r9
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v5943;

    // 0x180ab4318: mov qword ptr [rbp - 0x68], rdi
    *(uint8_t*)0x7fff001fedcf = 0x9d;
    *(uint8_t*)0x7fff001fedce = 0x3d;
    *(uint8_t*)0x7fff001fedcd = 0x76;
    *(uint8_t*)0x7fff001fedcc = 0x1c;
    *(uint8_t*)0x7fff001fedcb = 0xc9;
    *(uint8_t*)0x7fff001fedca = 0x94;
    *(uint8_t*)0x7fff001fedc9 = 0x1c;
    *(uint64_t*)0x7fff001fedc8 = v6125;

    // 0x180ab4341: mov qword ptr [r15], rcx
    *(uint8_t*)0x7fff001fee47 = 0x9d;
    *(uint8_t*)0x7fff001fee46 = 0x3d;
    *(uint8_t*)0x7fff001fee45 = 0x76;
    *(uint8_t*)0x7fff001fee44 = 0x1c;
    *(uint8_t*)0x7fff001fee43 = 0xc9;
    *(uint8_t*)0x7fff001fee42 = 0x96;
    *(uint8_t*)0x7fff001fee41 = 0xad;
    *(uint64_t*)0x7fff001fee40 = v6117;

    // 0x180ab4344: mov qword ptr [r15 + 0x38], rax
    *(uint8_t*)0x7fff001fee7f = t345;
    *(uint8_t*)0x7fff001fee7e = t346;
    *(uint8_t*)0x7fff001fee7d = t347;
    *(uint8_t*)0x7fff001fee7c = t348;
    *(uint8_t*)0x7fff001fee7b = t349;
    *(uint8_t*)0x7fff001fee7a = t350;
    *(uint8_t*)0x7fff001fee79 = t351;
    *(uint64_t*)0x7fff001fee78 = v6084;

    // 0x180ab43cd: mov qword ptr [r15 + 0x78], r8
    *(uint8_t*)0x7fff001feebf = t352;
    *(uint8_t*)0x7fff001feebe = t353;
    *(uint8_t*)0x7fff001feebd = t354;
    *(uint8_t*)0x7fff001feebc = t355;
    *(uint8_t*)0x7fff001feebb = t356;
    *(uint8_t*)0x7fff001feeba = t357;
    *(uint8_t*)0x7fff001feeb9 = t358;
    *(uint64_t*)0x7fff001feeb8 = v6384;

    // 0x180ab43fa: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v6426;

    // 0x180ab441a: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v6449;

    // 0x180ab4421: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v6464;

    // 0x180ab44d8: mov qword ptr [r15 + 0x80], rdx
    *(uint8_t*)0x7fff001feec7 = t359;
    *(uint8_t*)0x7fff001feec6 = t360;
    *(uint8_t*)0x7fff001feec5 = t361;
    *(uint8_t*)0x7fff001feec4 = t362;
    *(uint8_t*)0x7fff001feec3 = t363;
    *(uint8_t*)0x7fff001feec2 = t364;
    *(uint8_t*)0x7fff001feec1 = t365;
    *(uint64_t*)0x7fff001feec0 = v6720;

    // 0x180ab458a: mov qword ptr [r10 + 0xc8], r8
    *(uint8_t*)0x7fff001fef0f = t366;
    *(uint8_t*)0x7fff001fef0e = t367;
    *(uint8_t*)0x7fff001fef0d = t368;
    *(uint8_t*)0x7fff001fef0c = t369;
    *(uint8_t*)0x7fff001fef0b = t370;
    *(uint8_t*)0x7fff001fef0a = t371;
    *(uint8_t*)0x7fff001fef09 = t372;
    *(uint64_t*)0x7fff001fef08 = v6907;

    // 0x180ab45b4: mov qword ptr [r10 + 0xf0], rsi
    *(uint8_t*)0x7fff001fef37 = t373;
    *(uint8_t*)0x7fff001fef36 = t374;
    *(uint8_t*)0x7fff001fef35 = t375;
    *(uint8_t*)0x7fff001fef34 = t376;
    *(uint8_t*)0x7fff001fef33 = t377;
    *(uint8_t*)0x7fff001fef32 = t378;
    *(uint8_t*)0x7fff001fef31 = t379;
    *(uint64_t*)0x7fff001fef30 = v6958;

    // 0x180ab45f3: mov qword ptr [r10 + 0x120], rax
    *(uint8_t*)0x7fff001fef67 = t380;
    *(uint8_t*)0x7fff001fef66 = t381;
    *(uint8_t*)0x7fff001fef65 = t382;
    *(uint8_t*)0x7fff001fef64 = t383;
    *(uint8_t*)0x7fff001fef63 = t384;
    *(uint8_t*)0x7fff001fef62 = t385;
    *(uint8_t*)0x7fff001fef61 = t386;
    *(uint64_t*)0x7fff001fef60 = v7061;

    // 0x180ab4717: cmp rdi, rcx
    *(bytes<0>*)<sym> = t387;

    // 0x180ab471a: adc esi, r8d
    *(bytes<0>*)<sym> = t388;

    // 0x180ab4759: mov qword ptr [r12 + 0x170], rbx
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v7470;

    // 0x180ab4804: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v7648;

    // 0x180ab484a: mov qword ptr [r12 + 0x1a0], rcx
    *(uint64_t*)0x7fff001fefe0 = v7729;

    // 0x1803eda80: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3e;
    *(uint8_t*)0x7fff001fee39 = 0xda;
    *(uint64_t*)0x7fff001fee38 = 0x1803eda85;

    // 0x1803eda8d: call 0x180185f38
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3e;
    *(uint8_t*)0x7fff001feff9 = 0xda;
    *(uint64_t*)0x7fff001feff8 = 0x1803eda92;

    // 0x180185f38: push r15
    *(uint8_t*)0x7fff001feff7 = t389;
    *(uint8_t*)0x7fff001feff6 = t390;
    *(uint8_t*)0x7fff001feff5 = t391;
    *(uint8_t*)0x7fff001feff4 = t392;
    *(uint8_t*)0x7fff001feff3 = t393;
    *(uint8_t*)0x7fff001feff2 = t394;
    *(uint8_t*)0x7fff001feff1 = t395;
    *(uint64_t*)0x7fff001feff0 = v7998;

    // 0x180185f3a: push r14
    *(uint8_t*)0x7fff001fefef = t396;
    *(uint8_t*)0x7fff001fefee = t397;
    *(uint8_t*)0x7fff001fefed = t398;
    *(uint8_t*)0x7fff001fefec = t399;
    *(uint8_t*)0x7fff001fefeb = t400;
    *(uint8_t*)0x7fff001fefea = t401;
    *(uint8_t*)0x7fff001fefe9 = t402;
    *(uint64_t*)0x7fff001fefe8 = v8002;

    // 0x180185f3c: push r13
    *(uint8_t*)0x7fff001fefe7 = t403;
    *(uint8_t*)0x7fff001fefe6 = t404;
    *(uint8_t*)0x7fff001fefe5 = t405;
    *(uint8_t*)0x7fff001fefe4 = t406;
    *(uint8_t*)0x7fff001fefe3 = t407;
    *(uint8_t*)0x7fff001fefe2 = t408;
    *(uint8_t*)0x7fff001fefe1 = t409;
    *(uint64_t*)0x7fff001fefe0 = v8022;

    // 0x180185f3e: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v8012;

    // 0x180185f40: push rsi
    *(uint8_t*)0x7fff001fefd7 = t410;
    *(uint8_t*)0x7fff001fefd6 = t411;
    *(uint8_t*)0x7fff001fefd5 = t412;
    *(uint8_t*)0x7fff001fefd4 = t413;
    *(uint8_t*)0x7fff001fefd3 = t414;
    *(uint8_t*)0x7fff001fefd2 = t415;
    *(uint8_t*)0x7fff001fefd1 = t416;
    *(uint64_t*)0x7fff001fefd0 = v8018;

    // 0x180185f41: push rdi
    *(uint8_t*)0x7fff001fefcf = t417;
    *(uint8_t*)0x7fff001fefce = t418;
    *(uint8_t*)0x7fff001fefcd = t419;
    *(uint8_t*)0x7fff001fefcc = t420;
    *(uint8_t*)0x7fff001fefcb = t421;
    *(uint8_t*)0x7fff001fefca = t422;
    *(uint8_t*)0x7fff001fefc9 = t423;
    *(uint64_t*)0x7fff001fefc8 = v7976;

    // 0x180185f42: push rbx
    *(uint8_t*)0x7fff001fefc7 = t424;
    *(uint8_t*)0x7fff001fefc6 = t425;
    *(uint8_t*)0x7fff001fefc5 = t426;
    *(uint8_t*)0x7fff001fefc4 = t427;
    *(uint8_t*)0x7fff001fefc3 = t428;
    *(uint8_t*)0x7fff001fefc2 = t429;
    *(uint8_t*)0x7fff001fefc1 = t430;
    *(uint64_t*)0x7fff001fefc0 = v8010;

    // 0x180185f6f: mov ecx, ebx
    *(bytes<0>*)<sym> = t431;

    // 0x180185f97: mov ecx, ebx
    *(bytes<0>*)<sym> = t431;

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
    *(uint8_t*)0x0 = t432;
    *(uint8_t*)0x0 = t432;

    // 0xf8d9d311a58076c8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t433;
    *(uint8_t*)0x0 = t433;

    // 0xf8d9d311a58076ca: add byte ptr [rax], al
    *(uint8_t*)0x0 = t434;
    *(uint8_t*)0x0 = t434;

    // 0xf8d9d311a58076cc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t435;
    *(uint8_t*)0x0 = t435;

    // 0xf8d9d311a58076ce: add byte ptr [rax], al
    *(uint8_t*)0x0 = t436;
    *(uint8_t*)0x0 = t436;

    // 0xf8d9d311a58076d0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t437;
    *(uint8_t*)0x0 = t437;

    // 0xf8d9d311a58076d2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t438;
    *(uint8_t*)0x0 = t438;

    // 0xf8d9d311a58076d4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t439;
    *(uint8_t*)0x0 = t439;

    // 0xf8d9d311a58076d6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t440;
    *(uint8_t*)0x0 = t440;

    // 0xf8d9d311a58076d8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t441;
    *(uint8_t*)0x0 = t441;

    // 0xf8d9d311a58076da: add byte ptr [rax], al
    *(uint8_t*)0x0 = t442;
    *(uint8_t*)0x0 = t442;

    // 0xf8d9d311a58076dc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t443;
    *(uint8_t*)0x0 = t443;

    // 0xf8d9d311a58076de: add byte ptr [rax], al
    *(uint8_t*)0x0 = t444;
    *(uint8_t*)0x0 = t444;

    // 0xf8d9d311a58076e0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t445;
    *(uint8_t*)0x0 = t445;

    // 0xf8d9d311a58076e2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t446;
    *(uint8_t*)0x0 = t446;

    // 0xf8d9d311a58076e4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t447;
    *(uint8_t*)0x0 = t447;

    // 0xf8d9d311a58076e6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t448;
    *(uint8_t*)0x0 = t448;

    // 0xf8d9d311a58076e8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t449;
    *(uint8_t*)0x0 = t449;

    // 0xf8d9d311a58076ea: add byte ptr [rax], al
    *(uint8_t*)0x0 = t450;
    *(uint8_t*)0x0 = t450;

    // 0xf8d9d311a58076ec: add byte ptr [rax], al
    *(uint8_t*)0x0 = t451;
    *(uint8_t*)0x0 = t451;

    // 0xf8d9d311a58076ee: add byte ptr [rax], al
    *(uint8_t*)0x0 = t452;
    *(uint8_t*)0x0 = t452;

    // 0xf8d9d311a58076f0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t453;
    *(uint8_t*)0x0 = t453;

    // 0xf8d9d311a58076f2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t454;
    *(uint8_t*)0x0 = t454;

    // 0xf8d9d311a58076f4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t455;
    *(uint8_t*)0x0 = t455;

    // 0xf8d9d311a58076f6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t456;
    *(uint8_t*)0x0 = t456;

    // 0xf8d9d311a58076f8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t457;
    *(uint8_t*)0x0 = t457;

    // 0xf8d9d311a58076fa: add byte ptr [rax], al
    *(uint8_t*)0x0 = t458;
    *(uint8_t*)0x0 = t458;

    // 0xf8d9d311a58076fc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t459;
    *(uint8_t*)0x0 = t459;

    // 0xf8d9d311a58076fe: add byte ptr [rax], al
    *(uint8_t*)0x0 = t460;
    *(uint8_t*)0x0 = t460;

    // 0xf8d9d311a5807700: add byte ptr [rax], al
    *(uint8_t*)0x0 = t461;
    *(uint8_t*)0x0 = t461;

    // 0xf8d9d311a5807702: add byte ptr [rax], al
    *(uint8_t*)0x0 = t462;
    *(uint8_t*)0x0 = t462;

    // 0xf8d9d311a5807704: add byte ptr [rax], al
    *(uint8_t*)0x0 = t463;
    *(uint8_t*)0x0 = t463;

    // 0xf8d9d311a5807706: add byte ptr [rax], al
    *(uint8_t*)0x0 = t464;
    *(uint8_t*)0x0 = t464;

    // 0xf8d9d311a5807708: add byte ptr [rax], al
    *(uint8_t*)0x0 = t465;
    *(uint8_t*)0x0 = t465;

    // 0xf8d9d311a580770a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t466;
    *(uint8_t*)0x0 = t466;

    // 0xf8d9d311a580770c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t467;
    *(uint8_t*)0x0 = t467;

    // 0xf8d9d311a580770e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t468;
    *(uint8_t*)0x0 = t468;

    // 0xf8d9d311a5807710: add byte ptr [rax], al
    *(uint8_t*)0x0 = t469;
    *(uint8_t*)0x0 = t469;

    // 0xf8d9d311a5807712: add byte ptr [rax], al
    *(uint8_t*)0x0 = t470;
    *(uint8_t*)0x0 = t470;

    // 0xf8d9d311a5807714: add byte ptr [rax], al
    *(uint8_t*)0x0 = t471;
    *(uint8_t*)0x0 = t471;

    // 0xf8d9d311a5807716: add byte ptr [rax], al
    *(uint8_t*)0x0 = t472;
    *(uint8_t*)0x0 = t472;

    // 0xf8d9d311a5807718: add byte ptr [rax], al
    *(uint8_t*)0x0 = t473;
    *(uint8_t*)0x0 = t473;

    // 0xf8d9d311a580771a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t474;
    *(uint8_t*)0x0 = t474;
```
