# Devirtualized pseudocode — chain bdll_1803f53b0

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803f53b0` |
| seed | `0x7959c20b1497bc30` |
| insns_emulated | `3781` |
| expected_insns | `1059` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x53a4eff2cd5b2296` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1026 |
| raw mem_writes | 6527 |
| stmts after lifting | 2405 |
| constant-only writes before fold | 1405 |
| constant-only writes after fold  | 1405 |
| byte-stores coalesced | 123 |
| stmts killed by DCE | 786 |
| CSE duplicate RHS avoided | 52 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.47 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x53a4eff2cd5b2298
```

## CSE common sub-expressions

```
    t1 = (v2875 + v2794)
    t2 = (v2991 ^ v2989)
    t3 = (v2993 * v2989)
    t4 = (v3004 >> 0x3c)
    t5 = (v3013 >> 0x20)
    t6 = (v3015 >> (zext<64>(extract<7:0>(v3006)) & 0x3f))
    t7 = (v3022 ^ v3000)
    t8 = (v3037 * v2989)
    t9 = (v3050 ^ v3048)
   t10 = (v3052 * v3048)
   t11 = (v3063 >> 0x3c)
   t12 = (v3072 >> 0x20)
   t13 = (v3074 >> (zext<64>(extract<7:0>(v3065)) & 0x3f))
   t14 = (v3081 ^ v3059)
   t15 = (v3088 * v3048)
   t16 = (v3189 ^ v3176)
   t17 = (v3229 - v2794)
   t18 = (v3095 ^ v3044)
   t19 = concat(0x7fff001ff0, ((v3286 == 1) ? 0x1 : 0x0))
   t20 = (v3296 ^ v3294)
   t21 = (v3298 * v3294)
   t22 = (v3309 >> 0x3c)
   t23 = (v3318 >> 0x20)
   t24 = (v3320 >> (zext<64>(extract<7:0>(v3311)) & 0x3f))
   t25 = (v3327 ^ v3305)
   t26 = (v3334 * v3294)
   t27 = (v3341 ^ v3044)
   t28 = concat(0x0, ((v3367 == 1) ? 0x1 : 0x0))
   t29 = (v2970 ^ v3384)
   t30 = (v3386 * v3384)
   t31 = (v3397 >> 0x3c)
   t32 = (v3406 >> 0x20)
   t33 = (v3408 >> (zext<64>(extract<7:0>(v3399)) & 0x3f))
   t34 = (v3415 ^ v3393)
   t35 = (v3422 * v3384)
   t36 = (v3429 ^ v3044)
   t37 = zext<?>(v3440)
   t38 = concat(extract<63:8>(v3441), (((v3367 == 1) ? 0x1 : 0x0) & ((v3286 == 1) ? 0x1 : 0x0)))
   t39 = concat(0x0, ((v3458 == 1) ? 0x1 : 0x0))
   t40 = zext<?>(v3645)
   t41 = zext<?>(v3648)
   t42 = zext<?>(v4468)
   t43 = (v4478 + v4476)
   t44 = (v4480 * v4469)
   t45 = (v4490 - v4488)
   t46 = (v4478 + v4492)
   t47 = (v4500 - v4482)
   t48 = (v4516 + v4488)
   t49 = (v4518 + v4482)
   t50 = (v4576 + v4476)
   t51 = (v4584 * v4486)
   t52 = (v4576 + v4492)
   t53 = (v4590 - v4586)
   t54 = (v4567 + v4488)
   t55 = (v4606 + v4586)
   t56 = (v4677 * v4486)
   t57 = (v4689 - v4685)
   t58 = (v4685 + v3155)
   t59 = (v4749 + v4741)
   t60 = (v4741 + v4492)
   t61 = (v4751 * v4486)
   t62 = (v4759 - v4767)
   t63 = (v4732 + v4488)
   t64 = (v4779 + v4767)
   t65 = (v4838 * v4486)
   t66 = (v4828 + v4846)
   t67 = (v4873 - v4846)
   t68 = (v4820 + v3549)
   t69 = (v4942 - v4836)
   t70 = (v4950 - v4846)
   t71 = (v4966 + v4863)
   t72 = (v4976 - v4863)
   t73 = (v4978 + v4988)
   t74 = (v5088 + v5030)
   t75 = (v5331 | v4850)
   t76 = (v5514 | v5507)
   t77 = (v5279 * v5521)
   t78 = (v5539 + v5270)
   t79 = (v5694 - v5585)
   t80 = (v6015 - v5585)
   t81 = (v6040 + v6032)
   t82 = (v6098 - v6096)
   t83 = (v6133 - v6125)
   t84 = (v6555 - v5585)
   t85 = (v6597 + v6589)
   t86 = (v5585 + v3471)
   t87 = (v6639 + v6631)
   t88 = (v6702 - v6694)
   t89 = (v6712 + v6704)
   t90 = (v6724 + v6799)
   t91 = (v6846 ^ v6889)
   t92 = (v6865 ^ v6889)
   t93 = (v6889 - v6905)
   t94 = (v6924 + v6905)
   t95 = (v6905 - v6947)
   t96 = (v6959 * v6949)
   t97 = (v6947 + v6961)
   t98 = (v6967 - v6974)
   t99 = (v6984 + v6976)
  t100 = -(v7008)
  t101 = (v7010 - v6947)
  t102 = (v7020 + v6891)
  t103 = (v6949 - v7000)
  t104 = -(v7118)
  t105 = (v7167 - v7165)
  t106 = (v7169 * v6957)
  t107 = (v7165 + v7177)
  t108 = (v7183 - v7181)
  t109 = -(v7199)
  t110 = (v7233 - v7181)
  t111 = (v7271 + v7201)
  t112 = (v7373 - v7366)
  t113 = (v7383 + v7375)
  t114 = (v7441 + v7435)
  t115 = (v7468 - v6898)
  t116 = (v7478 + v6898)
  t117 = zext<?>(v7832)
  t118 = concat(extract<63:8>(v7833), (((v3458 == 1) ? 0x1 : 0x0) & ((v3286 == 1) ? 0x1 : 0x0)))
  t119 = zext<?>(v7843)
  t120 = zext<?>(v7848)
  t121 = (v7877 | v7870)
  t122 = (v7983 * v7985)
  t123 = (v7991 * v7985)
  t124 = (v7997 + v7993)
  t125 = (v8019 + v8011)
  t126 = (v8041 + v8033)
  t127 = (v8063 + v8055)
  t128 = (v8085 + v8077)
  t129 = (v7987 + v3497)
  t130 = (v8147 + v8139)
  t131 = (v8149 + v6664)
  t132 = (v8341 * v8339)
  t133 = (v8347 >> 0x20)
  t134 = (v8356 >> 0x3c)
  t135 = (v8349 >> (zext<64>(extract<7:0>(v8358)) & 0x3f))
  t136 = (v8365 ^ v8343)
  t137 = (v8374 * v8339)
  t138 = (v8381 ^ v8337)
  t139 = (v8392 * v8385)
  t140 = -(v8394)
  t141 = (v8410 * v8385)
  t142 = -(v8412)
  t143 = (v8428 * v8385)
  t144 = -(v8430)
  t145 = (v8446 * v8385)
  t146 = (v8452 ^ v8337)
  t147 = (v8454 ^ v8448)
  t148 = (v8468 * v8385)
  t149 = (v8474 - v8470)
  t150 = extract<63:56>(v2059)
  t151 = extract<55:48>(v2059)
  t152 = extract<47:40>(v2059)
  t153 = extract<39:32>(v2059)
  t154 = extract<31:24>(v2059)
  t155 = extract<23:16>(v2059)
  t156 = extract<15:8>(v2059)
  t157 = extract<63:56>(v2050)
  t158 = extract<55:48>(v2050)
  t159 = extract<47:40>(v2050)
  t160 = extract<39:32>(v2050)
  t161 = extract<31:24>(v2050)
  t162 = extract<23:16>(v2050)
  t163 = extract<15:8>(v2050)
  t164 = extract<63:56>(v2056)
  t165 = extract<55:48>(v2056)
  t166 = extract<47:40>(v2056)
  t167 = extract<39:32>(v2056)
  t168 = extract<31:24>(v2056)
  t169 = extract<23:16>(v2056)
  t170 = extract<15:8>(v2056)
  t171 = extract<63:56>(v2048)
  t172 = extract<55:48>(v2048)
  t173 = extract<47:40>(v2048)
  t174 = extract<39:32>(v2048)
  t175 = extract<31:24>(v2048)
  t176 = extract<23:16>(v2048)
  t177 = extract<15:8>(v2048)
  t178 = extract<63:56>(v2049)
  t179 = extract<55:48>(v2049)
  t180 = extract<47:40>(v2049)
  t181 = extract<39:32>(v2049)
  t182 = extract<31:24>(v2049)
  t183 = extract<23:16>(v2049)
  t184 = extract<15:8>(v2049)
  t185 = extract<63:56>(v2055)
  t186 = extract<55:48>(v2055)
  t187 = extract<47:40>(v2055)
  t188 = extract<39:32>(v2055)
  t189 = extract<31:24>(v2055)
  t190 = extract<23:16>(v2055)
  t191 = extract<15:8>(v2055)
  t192 = extract<63:56>(v2054)
  t193 = extract<55:48>(v2054)
  t194 = extract<47:40>(v2054)
  t195 = extract<39:32>(v2054)
  t196 = extract<31:24>(v2054)
  t197 = extract<23:16>(v2054)
  t198 = extract<15:8>(v2054)
  t199 = extract<63:56>(v2051)
  t200 = extract<55:48>(v2051)
  t201 = extract<47:40>(v2051)
  t202 = extract<39:32>(v2051)
  t203 = extract<31:24>(v2051)
  t204 = extract<23:16>(v2051)
  t205 = extract<15:8>(v2051)
  t206 = extract<63:56>(v2247)
  t207 = extract<55:48>(v2247)
  t208 = extract<47:40>(v2247)
  t209 = extract<39:32>(v2247)
  t210 = extract<31:24>(v2247)
  t211 = extract<23:16>(v2247)
  t212 = extract<15:8>(v2247)
  t213 = extract<63:56>(v2058)
  t214 = extract<55:48>(v2058)
  t215 = extract<47:40>(v2058)
  t216 = extract<39:32>(v2058)
  t217 = extract<31:24>(v2058)
  t218 = extract<23:16>(v2058)
  t219 = extract<15:8>(v2058)
  t220 = extract<63:56>(v2053)
  t221 = extract<55:48>(v2053)
  t222 = extract<47:40>(v2053)
  t223 = extract<39:32>(v2053)
  t224 = extract<31:24>(v2053)
  t225 = extract<23:16>(v2053)
  t226 = extract<15:8>(v2053)
  t227 = extract<63:56>(v2057)
  t228 = extract<55:48>(v2057)
  t229 = extract<47:40>(v2057)
  t230 = extract<39:32>(v2057)
  t231 = extract<31:24>(v2057)
  t232 = extract<23:16>(v2057)
  t233 = extract<15:8>(v2057)
  t234 = extract<63:56>(v2794)
  t235 = extract<55:48>(v2794)
  t236 = extract<47:40>(v2794)
  t237 = extract<39:32>(v2794)
  t238 = extract<31:24>(v2794)
  t239 = extract<23:16>(v2794)
  t240 = extract<15:8>(v2794)
  t241 = extract<63:56>(v3176)
  t242 = extract<55:48>(v3176)
  t243 = extract<47:40>(v3176)
  t244 = extract<39:32>(v3176)
  t245 = extract<31:24>(v3176)
  t246 = extract<23:16>(v3176)
  t247 = extract<15:8>(v3176)
  t248 = extract<63:56>(v3191)
  t249 = extract<55:48>(v3191)
  t250 = extract<47:40>(v3191)
  t251 = extract<39:32>(v3191)
  t252 = extract<31:24>(v3191)
  t253 = extract<23:16>(v3191)
  t254 = extract<15:8>(v3191)
  t255 = extract<63:56>(v3231)
  t256 = extract<55:48>(v3231)
  t257 = extract<47:40>(v3231)
  t258 = extract<39:32>(v3231)
  t259 = extract<31:24>(v3231)
  t260 = extract<23:16>(v3231)
  t261 = extract<15:8>(v3231)
  t262 = (v3271 - v3278)
  t263 = ((v3286 == 1) ? 0x1 : 0x0)
  t264 = (v3345 - v3352)
  t265 = extract<31:0>(v3371)
  t266 = (v3433 - v3450)
  t267 = extract<63:56>(v3484)
  t268 = extract<55:48>(v3484)
  t269 = extract<47:40>(v3484)
  t270 = extract<39:32>(v3484)
  t271 = extract<31:24>(v3484)
  t272 = extract<23:16>(v3484)
  t273 = extract<15:8>(v3484)
  t274 = extract<63:56>(v3510)
  t275 = extract<55:48>(v3510)
  t276 = extract<47:40>(v3510)
  t277 = extract<39:32>(v3510)
  t278 = extract<31:24>(v3510)
  t279 = extract<23:16>(v3510)
  t280 = extract<15:8>(v3510)
  t281 = extract<63:56>(v3523)
  t282 = extract<55:48>(v3523)
  t283 = extract<47:40>(v3523)
  t284 = extract<39:32>(v3523)
  t285 = extract<31:24>(v3523)
  t286 = extract<23:16>(v3523)
  t287 = extract<15:8>(v3523)
  t288 = extract<63:56>(v3536)
  t289 = extract<55:48>(v3536)
  t290 = extract<47:40>(v3536)
  t291 = extract<39:32>(v3536)
  t292 = extract<31:24>(v3536)
  t293 = extract<23:16>(v3536)
  t294 = extract<15:8>(v3536)
  t295 = extract<63:56>(v3549)
  t296 = extract<55:48>(v3549)
  t297 = extract<47:40>(v3549)
  t298 = extract<39:32>(v3549)
  t299 = extract<31:24>(v3549)
  t300 = extract<23:16>(v3549)
  t301 = extract<15:8>(v3549)
  t302 = extract<63:56>(v3562)
  t303 = extract<55:48>(v3562)
  t304 = extract<47:40>(v3562)
  t305 = extract<39:32>(v3562)
  t306 = extract<31:24>(v3562)
  t307 = extract<23:16>(v3562)
  t308 = extract<15:8>(v3562)
  t309 = extract<63:56>(v3575)
  t310 = extract<55:48>(v3575)
  t311 = extract<47:40>(v3575)
  t312 = extract<39:32>(v3575)
  t313 = extract<31:24>(v3575)
  t314 = extract<23:16>(v3575)
  t315 = extract<15:8>(v3575)
  t316 = ((v3458 == 1) ? 0x1 : 0x0)
  t317 = extract<31:0>(v3635)
  t318 = (((v3367 == 1) ? 0x1 : 0x0) & ((v3286 == 1) ? 0x1 : 0x0))
  t319 = zext<?>(v3644)
  t320 = (v3645 & extract<31:0>(v3635))
  t321 = extract<63:56>(v3649)
  t322 = extract<55:48>(v3649)
  t323 = extract<47:40>(v3649)
  t324 = extract<39:32>(v3649)
  t325 = extract<31:24>(v3648)
  t326 = extract<23:16>(v3648)
  t327 = extract<15:8>(v3648)
  t328 = (v3648 | 0x1)
  t329 = extract<63:56>(v4486)
  t330 = extract<55:48>(v4486)
  t331 = extract<47:40>(v4486)
  t332 = extract<39:32>(v4486)
  t333 = extract<31:24>(v4468)
  t334 = extract<23:16>(v4468)
  t335 = extract<15:8>(v4468)
  t336 = extract<63:56>(v5011)
  t337 = extract<55:48>(v5011)
  t338 = extract<47:40>(v5011)
  t339 = extract<39:32>(v5011)
  t340 = extract<31:24>(v5011)
  t341 = extract<23:16>(v5011)
  t342 = extract<15:8>(v5011)
  t343 = extract<63:56>(v5521)
  t344 = extract<55:48>(v5521)
  t345 = extract<47:40>(v5521)
  t346 = extract<39:32>(v5521)
  t347 = extract<31:24>(v5521)
  t348 = extract<23:16>(v5521)
  t349 = extract<15:8>(v5521)
  t350 = extract<63:56>(v6664)
  t351 = extract<55:48>(v6664)
  t352 = extract<47:40>(v6664)
  t353 = extract<39:32>(v6664)
  t354 = extract<31:24>(v6664)
  t355 = extract<23:16>(v6664)
  t356 = extract<15:8>(v6664)
  t357 = extract<63:56>(v6672)
  t358 = extract<55:48>(v6672)
  t359 = extract<47:40>(v6672)
  t360 = extract<39:32>(v6672)
  t361 = extract<31:24>(v6672)
  t362 = extract<23:16>(v6672)
  t363 = extract<15:8>(v6672)
  t364 = extract<63:56>(v6803)
  t365 = extract<55:48>(v6803)
  t366 = extract<47:40>(v6803)
  t367 = extract<39:32>(v6803)
  t368 = extract<31:24>(v6803)
  t369 = extract<23:16>(v6803)
  t370 = extract<15:8>(v6803)
  t371 = extract<63:56>(v6928)
  t372 = extract<55:48>(v6928)
  t373 = extract<47:40>(v6928)
  t374 = extract<39:32>(v6928)
  t375 = extract<31:24>(v6928)
  t376 = extract<23:16>(v6928)
  t377 = extract<15:8>(v6928)
  t378 = extract<63:56>(v7146)
  t379 = extract<55:48>(v7146)
  t380 = extract<47:40>(v7146)
  t381 = extract<39:32>(v7146)
  t382 = extract<31:24>(v7146)
  t383 = extract<23:16>(v7146)
  t384 = extract<15:8>(v7146)
  t385 = extract<63:56>(v7345)
  t386 = extract<55:48>(v7345)
  t387 = extract<47:40>(v7345)
  t388 = extract<39:32>(v7345)
  t389 = extract<31:24>(v7345)
  t390 = extract<23:16>(v7345)
  t391 = extract<15:8>(v7345)
  t392 = extract<63:56>(v7449)
  t393 = extract<55:48>(v7449)
  t394 = extract<47:40>(v7449)
  t395 = extract<39:32>(v7449)
  t396 = extract<31:24>(v7449)
  t397 = extract<23:16>(v7449)
  t398 = extract<15:8>(v7449)
  t399 = extract<63:56>(v7482)
  t400 = extract<55:48>(v7482)
  t401 = extract<47:40>(v7482)
  t402 = extract<39:32>(v7482)
  t403 = extract<31:24>(v7482)
  t404 = extract<23:16>(v7482)
  t405 = extract<15:8>(v7482)
  t406 = extract<63:56>(v7501)
  t407 = extract<55:48>(v7501)
  t408 = extract<47:40>(v7501)
  t409 = extract<39:32>(v7501)
  t410 = extract<31:24>(v7501)
  t411 = extract<23:16>(v7501)
  t412 = extract<15:8>(v7501)
  t413 = (((v3458 == 1) ? 0x1 : 0x0) & ((v3286 == 1) ? 0x1 : 0x0))
  t414 = zext<?>(v7842)
  t415 = (extract<31:0>(v7846) & v7843)
  t416 = extract<63:56>(v8213)
  t417 = extract<55:48>(v8213)
  t418 = extract<47:40>(v8213)
  t419 = extract<39:32>(v8213)
  t420 = extract<31:24>(v8213)
  t421 = extract<23:16>(v8213)
  t422 = extract<15:8>(v8213)
  t423 = extract<63:56>(v8217)
  t424 = extract<55:48>(v8217)
  t425 = extract<47:40>(v8217)
  t426 = extract<39:32>(v8217)
  t427 = extract<31:24>(v8217)
  t428 = extract<23:16>(v8217)
  t429 = extract<15:8>(v8217)
  t430 = extract<63:56>(v8233)
  t431 = extract<55:48>(v8233)
  t432 = extract<47:40>(v8233)
  t433 = extract<39:32>(v8233)
  t434 = extract<31:24>(v8233)
  t435 = extract<23:16>(v8233)
  t436 = extract<15:8>(v8233)
  t437 = extract<63:56>(v8191)
  t438 = extract<55:48>(v8191)
  t439 = extract<47:40>(v8191)
  t440 = extract<39:32>(v8191)
  t441 = extract<31:24>(v8191)
  t442 = extract<23:16>(v8191)
  t443 = extract<15:8>(v8191)
  t444 = extract<63:56>(v8225)
  t445 = extract<55:48>(v8225)
  t446 = extract<47:40>(v8225)
  t447 = extract<39:32>(v8225)
  t448 = extract<31:24>(v8225)
  t449 = extract<23:16>(v8225)
  t450 = extract<15:8>(v8225)
  t451 = extract<7:0>(v8470)
  t452 = (0x2 * extract<7:0>(v8470))
  t453 = (0x3 * extract<7:0>(v8470))
  t454 = (0x4 * extract<7:0>(v8470))
  t455 = (0x5 * extract<7:0>(v8470))
  t456 = (0x6 * extract<7:0>(v8470))
  t457 = (0x7 * extract<7:0>(v8470))
  t458 = (0x8 * extract<7:0>(v8470))
  t459 = (0x9 * extract<7:0>(v8470))
  t460 = (0xa * extract<7:0>(v8470))
  t461 = (0xb * extract<7:0>(v8470))
  t462 = (0xc * extract<7:0>(v8470))
  t463 = (0xd * extract<7:0>(v8470))
  t464 = (0xe * extract<7:0>(v8470))
  t465 = (0xf * extract<7:0>(v8470))
  t466 = (0x10 * extract<7:0>(v8470))
  t467 = (0x11 * extract<7:0>(v8470))
  t468 = (0x12 * extract<7:0>(v8470))
  t469 = (0x13 * extract<7:0>(v8470))
  t470 = (0x14 * extract<7:0>(v8470))
  t471 = (0x15 * extract<7:0>(v8470))
  t472 = (0x16 * extract<7:0>(v8470))
  t473 = (0x17 * extract<7:0>(v8470))
  t474 = (0x18 * extract<7:0>(v8470))
  t475 = (0x19 * extract<7:0>(v8470))
  t476 = (0x1a * extract<7:0>(v8470))
  t477 = (0x1b * extract<7:0>(v8470))
  t478 = (0x1c * extract<7:0>(v8470))
  t479 = (0x1d * extract<7:0>(v8470))
  t480 = (0x1e * extract<7:0>(v8470))
  t481 = (0x1f * extract<7:0>(v8470))
  t482 = (0x20 * extract<7:0>(v8470))
  t483 = (0x21 * extract<7:0>(v8470))
  t484 = (0x22 * extract<7:0>(v8470))
  t485 = (0x23 * extract<7:0>(v8470))
  t486 = (0x24 * extract<7:0>(v8470))
  t487 = (0x25 * extract<7:0>(v8470))
  t488 = (0x26 * extract<7:0>(v8470))
  t489 = (0x27 * extract<7:0>(v8470))
  t490 = (0x28 * extract<7:0>(v8470))
  t491 = (0x29 * extract<7:0>(v8470))
  t492 = (0x2a * extract<7:0>(v8470))
  t493 = (0x2b * extract<7:0>(v8470))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x181301bfe: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1817404f0: mov rbp, rsp
    rbp = v2770;

    // 0x1817404fa: mov rsi, qword ptr [r12 + 0xc0]
    rsi = v2398;

    // 0x181740502: mov r13, qword ptr [r12 + 0xf0]
    r13 = v2247;

    // 0x18174050a: mov r14, qword ptr [r12 + 0x198]
    r14 = v2731;

    // 0x181740542: mov rbx, rcx
    rbx = v2838;

    // 0x18174054c: mov rcx, rsi
    rcx = v2792;

    // 0x181740552: mov rdi, rax
    rdi = v2846;

    // 0x181740589: mov rax, rdi
    rax = v2854;

    // 0x18174058c: mov r10, rdi
    r10 = v2854;

    // 0x1817405a7: mov r15, rbx
    r15 = v2840;

    // 0x1817405b1: mov rbx, rcx
    rbx = v2844;

    // 0x1817405b8: add r8, r13
    r8 = t1;

    // 0x1817405cc: mov r9, r8
    r9 = v2970;

    // 0x1817405cf: xor r9, rdi
    r9 = t2;

    // 0x1817405d2: imul r9, rdi
    r9 = t3;

    // 0x1817405d6: mov rcx, r9
    rcx = v3000;

    // 0x1817405d9: shr rcx, 0x3c
    rcx = t4;

    // 0x1817405dd: mov rax, r9
    rax = v3000;

    // 0x1817405e0: shr rax, 0x20
    rax = t5;

    // 0x1817405e4: shr rax, cl
    rax = t6;

    // 0x1817405e7: add rsi, rdx
    rsi = v2949;

    // 0x1817405ea: xor rax, r9
    rax = t7;

    // 0x1817405ed: imul rax, rdi
    rax = t8;

    // 0x1817405fb: mov r9, r8
    r9 = v2970;

    // 0x1817405fe: xor r9, rdx
    r9 = t9;

    // 0x181740601: imul r9, rdx
    r9 = t10;

    // 0x181740605: mov rcx, r9
    rcx = v3059;

    // 0x181740608: shr rcx, 0x3c
    rcx = t11;

    // 0x18174060c: mov rdi, r9
    rdi = v3059;

    // 0x18174060f: shr rdi, 0x20
    rdi = t12;

    // 0x181740613: shr rdi, cl
    rdi = t13;

    // 0x181740616: xor rdi, r9
    rdi = t14;

    // 0x181740619: imul rdi, rdx
    rdi = t15;

    // 0x18174061d: mov rdx, r10
    rdx = v2901;

    // 0x18174064c: mov r15, rcx
    r15 = v3155;

    // 0x181740653: mov r9, qword ptr [r12 + 0x120]
    r9 = v2058;

    // 0x181740662: mov rcx, qword ptr [r12 + 8]
    rcx = v2059;

    // 0x181740667: xor rcx, r9
    rcx = t16;

    // 0x181740689: sub rcx, r13
    rcx = t17;

    // 0x1817406a1: xor rdi, rax
    rdi = t18;

    // 0x1817406b1: sete bl
    rbx = t19;

    // 0x1817406c1: mov r9, r8
    r9 = v2970;

    // 0x1817406c4: xor r9, rdi
    r9 = t20;

    // 0x1817406c7: imul r9, rdi
    r9 = t21;

    // 0x1817406cb: mov rcx, r9
    rcx = v3305;

    // 0x1817406ce: shr rcx, 0x3c
    rcx = t22;

    // 0x1817406d2: mov r10, r9
    r10 = v3305;

    // 0x1817406d5: shr r10, 0x20
    r10 = t23;

    // 0x1817406d9: shr r10, cl
    r10 = t24;

    // 0x1817406dc: xor r10, r9
    r10 = t25;

    // 0x1817406df: imul r10, rdi
    r10 = t26;

    // 0x1817406e3: xor r10, rax
    r10 = t27;

    // 0x1817406f5: sete dil
    rdi = t28;

    // 0x1817406f9: mov r10, rdi
    r10 = v3369;

    // 0x18174070d: xor r8, rdi
    r8 = t29;

    // 0x181740710: imul r8, rdi
    r8 = t30;

    // 0x181740714: mov rcx, r8
    rcx = v3393;

    // 0x181740717: shr rcx, 0x3c
    rcx = t31;

    // 0x18174071b: mov r9, r8
    r9 = v3393;

    // 0x18174071e: shr r9, 0x20
    r9 = t32;

    // 0x181740722: shr r9, cl
    r9 = t33;

    // 0x181740725: xor r9, r8
    r9 = t34;

    // 0x181740728: imul r9, rdi
    r9 = t35;

    // 0x18174072c: xor r9, rax
    r9 = t36;

    // 0x18174072f: mov eax, r10d
    rax = t37;

    // 0x181740732: and al, bl
    rax = t38;

    // 0x181740748: mov rcx, qword ptr [r12]
    rcx = v2710;

    // 0x181740753: mov rcx, qword ptr [r12 + 0x38]
    rcx = v2050;

    // 0x18174075c: mov rcx, qword ptr [r12 + 0x50]
    rcx = v2234;

    // 0x181740768: mov rcx, qword ptr [r12 + 0x78]
    rcx = v2048;

    // 0x181740774: mov rcx, qword ptr [r12 + 0x80]
    rcx = v2049;

    // 0x181740783: mov rcx, qword ptr [r12 + 0xa0]
    rcx = v2055;

    // 0x181740792: mov rcx, qword ptr [r12 + 0xb8]
    rcx = v2054;

    // 0x1817407a1: mov rcx, qword ptr [r12 + 0xc8]
    rcx = v2051;

    // 0x1817407b0: mov rcx, qword ptr [r12 + 0x138]
    rcx = v2053;

    // 0x1817407bf: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2411;

    // 0x181740803: sete cl
    rcx = t39;

    // 0x18174080c: movzx eax, al
    rax = t40;

    // 0x18174080f: and eax, ecx
    rax = t41;

    // 0x18174082c: mov rax, r12
    rax = v3627;

    // 0x181740833: mov r8, r9
    r8 = v3631;

    // 0x181740862: or r13, rcx
    r13 = v3793;

    // 0x181740868: mov r15, r12
    r15 = v3627;

    // 0x1817408d0: or r8, r9
    r8 = v4000;

    // 0x1817408d3: mov r9, r12
    r9 = v3627;

    // 0x1817408e1: mov r13, qword ptr [rbp - 0x20]
    r13 = v3631;

    // 0x18174092a: btr r8, 0x3f
    r8 = v4007;

    // 0x18174092f: or r8, rax
    r8 = v4160;

    // 0x18174093c: mov rdi, r8
    rdi = v4170;

    // 0x18174093f: xor rdi, rdx
    rdi = v4177;

    // 0x181740946: mov rcx, rdi
    rcx = v4188;

    // 0x18174094d: mov rsi, rdi
    rsi = v4188;

    // 0x181740961: mov r10, r8
    r10 = v4170;

    // 0x181740964: xor r10, r9
    r10 = v4217;

    // 0x18174096b: mov rcx, r10
    rcx = v4228;

    // 0x181740972: mov rax, r10
    rax = v4228;

    // 0x1817409a4: mov rdi, r8
    rdi = v4170;

    // 0x1817409a7: xor rdi, rsi
    rdi = v4295;

    // 0x1817409ae: mov rcx, rdi
    rcx = v4306;

    // 0x1817409b5: mov r9, rdi
    r9 = v4306;

    // 0x1817409e0: xor r8, rdi
    r8 = v4362;

    // 0x1817409e7: mov rcx, r8
    rcx = v4371;

    // 0x1817409ee: mov r9, r8
    r9 = v4371;

    // 0x181740a1a: or rsi, rdx
    rsi = v4288;

    // 0x181740a29: mov rcx, qword ptr [rbp - 0x78]
    rcx = v3649;

    // 0x181740a2d: or ecx, edi
    rcx = t42;

    // 0x181740a2f: mov r11, qword ptr [rbp - 0x40]
    r11 = v3231;

    // 0x181740a33: mov r9, qword ptr [rbp - 0x18]
    r9 = v3252;

    // 0x181740a37: lea rax, [r9 + r11]
    rax = t43;

    // 0x181740a3b: imul rax, rcx
    rax = t44;

    // 0x181740a3f: mov rsi, rcx
    rsi = v4469;

    // 0x181740a42: mov rdi, qword ptr [rbp - 0x98]
    rdi = v2794;

    // 0x181740a50: sub r8, rdi
    r8 = t45;

    // 0x181740a53: add r9, r8
    r9 = t46;

    // 0x181740a56: sub r9, rax
    r9 = t47;

    // 0x181740a59: mov rdx, qword ptr [rbp - 0x48]
    rdx = v3211;

    // 0x181740a5d: add rdx, rdi
    rdx = t48;

    // 0x181740a60: add rdx, rax
    rdx = t49;

    // 0x181740a63: mov r10, qword ptr [rbp - 0x70]
    r10 = v2840;

    // 0x181740a6b: add rdx, r9
    rdx = v4526;

    // 0x181740a8b: mov r14, qword ptr [rbp - 0x38]
    r14 = v2796;

    // 0x181740a9f: lea rdx, [rcx + r11]
    rdx = t50;

    // 0x181740aa3: imul rdx, rsi
    rdx = t51;

    // 0x181740aa7: add rcx, r8
    rcx = t52;

    // 0x181740aaa: sub rcx, rdx
    rcx = t53;

    // 0x181740aad: add rax, rdi
    rax = t54;

    // 0x181740ab0: add rax, rdx
    rax = t55;

    // 0x181740ab3: mov rdx, r10
    rdx = v4534;

    // 0x181740aba: add rax, rcx
    rax = v4614;

    // 0x181740ac7: mov r10, qword ptr [rbp - 0x20]
    r10 = v3631;

    // 0x181740acf: mov r10, qword ptr [rbp - 0x50]
    r10 = v2844;

    // 0x181740add: mov rax, rcx
    rax = v4655;

    // 0x181740ae0: mov rbx, rcx
    rbx = v4655;

    // 0x181740af4: imul rax, rsi
    rax = t56;

    // 0x181740af8: mov rcx, qword ptr [rbp - 0x30]
    rcx = v3122;

    // 0x181740afc: sub rcx, rax
    rcx = t57;

    // 0x181740aff: add rax, qword ptr [rbp - 0x60]
    rax = t58;

    // 0x181740b26: mov rcx, r11
    rcx = v4476;

    // 0x181740b29: add rcx, rax
    rcx = t59;

    // 0x181740b2c: add rax, r8
    rax = t60;

    // 0x181740b2f: imul rcx, rsi
    rcx = t61;

    // 0x181740b33: sub rax, rcx
    rax = t62;

    // 0x181740b36: add r15, rdi
    r15 = t63;

    // 0x181740b39: mov r8, rdi
    r8 = v4488;

    // 0x181740b3c: add r15, rcx
    r15 = t64;

    // 0x181740b43: add r15, rax
    r15 = v4789;

    // 0x181740b63: mov r11, r10
    r11 = v4651;

    // 0x181740b69: imul rbx, rsi
    rbx = t65;

    // 0x181740b6d: mov rdi, rsi
    rdi = v4486;

    // 0x181740b74: add rcx, rbx
    rcx = t66;

    // 0x181740b77: mov r10, qword ptr [rbp - 0x10]
    r10 = v2854;

    // 0x181740b7e: sub r10, rbx
    r10 = t67;

    // 0x181740baf: add rax, qword ptr [rbp - 0xa8]
    rax = t68;

    // 0x181740bb6: sub rax, r11
    rax = t69;

    // 0x181740bb9: sub rax, rbx
    rax = t70;

    // 0x181740bc6: add rdx, rcx
    rdx = t71;

    // 0x181740bc9: mov r9, r8
    r9 = v4787;

    // 0x181740bcc: sub r9, rcx
    r9 = t72;

    // 0x181740bdc: add r9, rcx
    r9 = t73;

    // 0x181740bdf: sub rax, r10
    rax = v4958;

    // 0x181740be2: add rdx, r10
    rdx = v4968;

    // 0x181740be9: sub r9, r10
    r9 = v4995;

    // 0x181740c0c: mov r10, r14
    r10 = v5046;

    // 0x181740c0f: xor r10, rax
    r10 = v5048;

    // 0x181740c16: mov rcx, r10
    rcx = v5059;

    // 0x181740c1d: mov rdx, r10
    rdx = v5059;

    // 0x181740c31: add rbx, r9
    rbx = t74;

    // 0x181740c45: mov r9, r14
    r9 = v5046;

    // 0x181740c48: xor r9, rax
    r9 = v5109;

    // 0x181740c4f: mov rcx, r9
    rcx = v5120;

    // 0x181740c56: mov r10, r9
    r10 = v5120;

    // 0x181740c6d: mov r11, r14
    r11 = v5046;

    // 0x181740c70: xor r11, r9
    r11 = v5156;

    // 0x181740c77: mov rcx, r11
    rcx = v5167;

    // 0x181740c7e: mov r12, r11
    r12 = v5167;

    // 0x181740c9b: mov r9, r14
    r9 = v5046;

    // 0x181740ca5: sub r9, r8
    r9 = v5226;

    // 0x181740cb0: add r9, r8
    r9 = v5044;

    // 0x181740cef: mov r12, r14
    r12 = v5046;

    // 0x181740cf2: xor r12, r11
    r12 = v5333;

    // 0x181740cf9: mov rcx, r12
    rcx = v5344;

    // 0x181740d00: mov r13, r12
    r13 = v5344;

    // 0x181740d3e: mov rsi, r14
    rsi = v5046;

    // 0x181740d41: xor rsi, r12
    rsi = v5426;

    // 0x181740d48: mov rcx, rsi
    rcx = v5437;

    // 0x181740d4f: mov r13, rsi
    r13 = v5437;

    // 0x181740d7a: or rsi, r11
    rsi = v5501;

    // 0x181740d7d: or rax, rdi
    rax = t75;

    // 0x181740d80: or rax, rsi
    rax = t76;

    // 0x181740d87: imul r8, rax
    r8 = t77;

    // 0x181740d95: mov rax, qword ptr [rbp - 0x90]
    rax = v3588;

    // 0x181740d9c: mov r10, rax
    r10 = v5545;

    // 0x181740d9f: xor r10, rsi
    r10 = v5543;

    // 0x181740da6: mov rcx, r10
    rcx = v5556;

    // 0x181740dad: mov r11, r10
    r11 = v5556;

    // 0x181740db7: add r8, rdx
    r8 = t78;

    // 0x181740dcb: mov rsi, rax
    rsi = v5545;

    // 0x181740dce: mov rdi, rax
    rdi = v5545;

    // 0x181740dd1: xor rsi, rdx
    rsi = v5604;

    // 0x181740dd8: mov rcx, rsi
    rcx = v5617;

    // 0x181740ddf: mov r12, rsi
    r12 = v5617;

    // 0x181740df0: mov rax, qword ptr [rbp - 0x38]
    rax = v2796;

    // 0x181740dfe: mov r13, qword ptr [rbp - 0x70]
    r13 = v2840;

    // 0x181740e13: sub rax, r8
    rax = t79;

    // 0x181740e3e: mov rsi, rdi
    rsi = v5608;

    // 0x181740e41: xor rsi, rdx
    rsi = v5742;

    // 0x181740e48: mov rcx, rsi
    rcx = v5753;

    // 0x181740e4f: mov r12, rsi
    r12 = v5753;

    // 0x181740e83: mov r10, rdx
    r10 = v5830;

    // 0x181740e97: mov r15, rdi
    r15 = v5608;

    // 0x181740e9a: mov rsi, rdi
    rsi = v5608;

    // 0x181740e9d: xor rsi, rdx
    rsi = v5845;

    // 0x181740ea4: mov rcx, rsi
    rcx = v5858;

    // 0x181740eab: mov rdi, rsi
    rdi = v5858;

    // 0x181740eb5: mov rcx, qword ptr [rbp - 0x10]
    rcx = v5011;

    // 0x181740ec9: mov rax, r13
    rax = v5674;

    // 0x181740ef3: mov rdi, r15
    rdi = v5847;

    // 0x181740ef6: xor rdi, rsi
    rdi = v5964;

    // 0x181740efd: mov rcx, rdi
    rcx = v5975;

    // 0x181740f04: mov r9, rdi
    r9 = v5975;

    // 0x181740f18: sub r9, r8
    r9 = t80;

    // 0x181740f1b: mov rsi, qword ptr [rbp - 0x18]
    rsi = v5704;

    // 0x181740f1f: sub r9, rsi
    r9 = v6022;

    // 0x181740f2c: add r10, r9
    r10 = t81;

    // 0x181740f49: lea rsi, [r8 + rax]
    rsi = v5585;

    // 0x181740f57: sub rdx, rsi
    rdx = t82;

    // 0x181740f65: add rsi, rdx
    rsi = v6096;

    // 0x181740f72: sub r9, rsi
    r9 = t83;

    // 0x181740f7f: mov r13, r14
    r13 = v5046;

    // 0x181740f82: xor r13, rbx
    r13 = v6143;

    // 0x181740f89: mov rcx, r13
    rcx = v6154;

    // 0x181740f90: mov r11, r13
    r11 = v6154;

    // 0x181740fa4: mov r12, r14
    r12 = v5046;

    // 0x181740fa7: xor r12, rsi
    r12 = v6183;

    // 0x181740fae: mov rcx, r12
    rcx = v6194;

    // 0x181740fb5: mov rax, r12
    rax = v6194;

    // 0x181740fcd: mov r15, qword ptr [rbp - 0x38]
    r15 = v2796;

    // 0x181740fd4: mov rdi, qword ptr [rbp - 0x40]
    rdi = v4940;

    // 0x181741008: mov r11, r14
    r11 = v5046;

    // 0x18174100b: xor r11, rsi
    r11 = v6298;

    // 0x181741012: mov rcx, r11
    rcx = v6309;

    // 0x181741019: mov rbx, r11
    rbx = v6309;

    // 0x181741040: mov rbx, rsi
    rbx = v6373;

    // 0x181741054: mov r11, r14
    r11 = v5046;

    // 0x181741057: xor r11, rsi
    r11 = v6388;

    // 0x18174105e: mov rcx, r11
    rcx = v6399;

    // 0x181741065: mov r12, r11
    r12 = v6399;

    // 0x1817410a1: xor r14, rsi
    r14 = v6488;

    // 0x1817410a8: mov rcx, r14
    rcx = v6497;

    // 0x1817410af: mov rdi, r14
    rdi = v6497;

    // 0x1817410ca: mov rax, rdi
    rax = v6537;

    // 0x1817410cd: sub rax, r8
    rax = t84;

    // 0x1817410d0: sub rax, qword ptr [rbp - 0x18]
    rax = v6557;

    // 0x1817410d4: sub rax, r10
    rax = v6565;

    // 0x1817410d7: sub rax, rdx
    rax = v6573;

    // 0x1817410da: sub rax, r9
    rax = v6581;

    // 0x1817410e7: add rsi, rax
    rsi = t85;

    // 0x1817410ea: add r8, qword ptr [rbp - 0xb0]
    r8 = t86;

    // 0x1817410f1: add r8, qword ptr [rbp - 0x58]
    r8 = v6607;

    // 0x1817410f5: add r8, rdx
    r8 = v6615;

    // 0x1817410f8: add r8, r9
    r8 = v6623;

    // 0x181741105: add rax, r8
    rax = t87;

    // 0x181741112: mov r10, rcx
    r10 = v6651;

    // 0x181741115: add rax, rsi
    rax = v6641;

    // 0x181741118: mov r9, rax
    r9 = v6664;

    // 0x181741133: mov rcx, qword ptr [rbp - 0x68]
    rcx = v3484;

    // 0x181741137: sub rcx, rax
    rcx = t88;

    // 0x181741144: add rdi, rcx
    rdi = t89;

    // 0x181741154: mov rax, qword ptr [rbp - 0x30]
    rax = v6258;

    // 0x181741171: or rax, qword ptr [rbp - 0x28]
    rax = v6767;

    // 0x181741175: or rax, r10
    rax = v6774;

    // 0x18174117c: imul rdi, rax
    rdi = v6714;

    // 0x181741180: add r8, rdi
    r8 = t90;

    // 0x181741183: mov rbx, qword ptr [rbp - 0xa0]
    rbx = v2673;

    // 0x1817411c8: mov rax, qword ptr [rbp - 0x20]
    rax = v4910;

    // 0x1817411cc: or rax, rdx
    rax = v6880;

    // 0x1817411cf: mov rdx, qword ptr [rbp - 0x110]
    rdx = v3176;

    // 0x1817411d6: xor rcx, rdx
    rcx = t91;

    // 0x1817411d9: xor r11, rdx
    r11 = t92;

    // 0x1817411dc: mov r8, qword ptr [rbp - 0x118]
    r8 = v3191;

    // 0x1817411e3: sub rdx, r8
    rdx = t93;

    // 0x1817411e6: mov rdi, r10
    rdi = v6662;

    // 0x1817411e9: or rax, r10
    rax = v6882;

    // 0x1817411ec: imul rax, rdx
    rax = v6907;

    // 0x1817411f0: add rax, r8
    rax = t94;

    // 0x1817411f7: mov rsi, qword ptr [rbp - 0xf8]
    rsi = v3510;

    // 0x1817411fe: sub r8, rsi
    r8 = t95;

    // 0x181741201: mov r9, qword ptr [rbp - 0x50]
    r9 = v5521;

    // 0x181741205: mov rdx, r9
    rdx = v6957;

    // 0x181741208: imul rdx, r8
    rdx = t96;

    // 0x181741219: lea r14, [rsi + rdx]
    r14 = t97;

    // 0x18174121d: sub r10, r14
    r10 = t98;

    // 0x18174122a: add r12, r10
    r12 = t99;

    // 0x18174122d: mov rax, qword ptr [rbp - 0x48]
    rax = v5676;

    // 0x181741235: add rdx, r12
    rdx = v6961;

    // 0x181741238: mov r10, rdx
    r10 = v7000;

    // 0x18174123b: neg r10
    r10 = t100;

    // 0x18174123e: mov r13, r10
    r13 = v7010;

    // 0x181741241: sub r10, rsi
    r10 = t101;

    // 0x181741244: add r10, rcx
    r10 = t102;

    // 0x181741247: mov rsi, qword ptr [rbp - 0x28]
    rsi = v6052;

    // 0x18174124f: sub r10, r13
    r10 = v7028;

    // 0x181741252: mov rcx, qword ptr [rbp - 0x10]
    rcx = v6108;

    // 0x18174125a: sub r8, rdx
    r8 = t103;

    // 0x18174125d: sub r8, r13
    r8 = v7056;

    // 0x181741260: sub r8, r10
    r8 = v7064;

    // 0x181741263: add r10, r13
    r10 = v7038;

    // 0x181741266: add r12, r14
    r12 = v6974;

    // 0x181741269: add rdx, r10
    rdx = v7000;

    // 0x18174126c: add r12, r10
    r12 = v7088;

    // 0x18174126f: mov r13, qword ptr [rbp - 0x30]
    r13 = v6258;

    // 0x181741277: add rdx, r8
    rdx = v7096;

    // 0x18174127a: add r12, r8
    r12 = v7104;

    // 0x18174127d: neg rdx
    rdx = t104;

    // 0x181741284: add r12, rdx
    r12 = v7126;

    // 0x18174128b: mov r15, qword ptr [rbp - 0x100]
    r15 = v3523;

    // 0x181741292: mov r10, qword ptr [rbp - 0xa8]
    r10 = v3549;

    // 0x181741299: sub r10, r15
    r10 = t105;

    // 0x18174129c: imul r10, r9
    r10 = t106;

    // 0x1817412a0: lea rdx, [r15 + r10]
    rdx = t107;

    // 0x1817412a4: mov r12, qword ptr [rbp - 0x98]
    r12 = v2794;

    // 0x1817412ab: sub r12, rdx
    r12 = t108;

    // 0x1817412ae: mov r8, rax
    r8 = v6994;

    // 0x1817412b5: lea r9, [r10 + r8]
    r9 = v7177;

    // 0x1817412b9: mov rax, r10
    rax = v7177;

    // 0x1817412bc: neg r9
    r9 = t109;

    // 0x1817412bf: mov r10, r9
    r10 = v7203;

    // 0x1817412c6: sub r12, r8
    r12 = v7185;

    // 0x1817412c9: sub r12, r10
    r12 = v7217;

    // 0x1817412cc: mov r14, qword ptr [rbp - 0x108]
    r14 = v3575;

    // 0x1817412d3: sub r14, rdx
    r14 = t110;

    // 0x1817412da: sub r9, r10
    r9 = v7203;

    // 0x1817412dd: sub r9, r12
    r9 = v7247;

    // 0x1817412e0: sub r14, r8
    r14 = v7235;

    // 0x1817412e3: add r8, r15
    r8 = v7165;

    // 0x1817412e6: add r8, rax
    r8 = t111;

    // 0x1817412e9: sub r14, r12
    r14 = v7263;

    // 0x1817412ec: sub r14, r10
    r14 = v7287;

    // 0x1817412ef: add r8, r10
    r8 = v7279;

    // 0x1817412f2: add r8, r12
    r8 = v7303;

    // 0x1817412f9: mov r10, r13
    r10 = v7112;

    // 0x1817412fc: sub r9, r14
    r9 = v7255;

    // 0x1817412ff: add r8, r14
    r8 = v7311;

    // 0x181741306: add r8, r9
    r8 = v7333;

    // 0x18174131e: mov r9, qword ptr [rbp - 0x120]
    r9 = v3536;

    // 0x181741325: sub r9, rdx
    r9 = t112;

    // 0x181741332: add r8, r9
    r8 = t113;

    // 0x181741335: mov rax, qword ptr [rbp - 0x90]
    rax = v3588;

    // 0x18174134d: or rsi, rdi
    rsi = v7408;

    // 0x181741350: mov r9, rdi
    r9 = v6915;

    // 0x181741357: imul rsi, r8
    rsi = v7385;

    // 0x181741368: add r8, rsi
    r8 = t114;

    // 0x181741372: mov rdx, qword ptr [rbp - 0x128]
    rdx = v3562;

    // 0x181741379: sub rdx, r11
    rdx = t115;

    // 0x18174137c: imul rdx, qword ptr [rbp - 0x68]
    rdx = v7470;

    // 0x181741381: add rdx, r11
    rdx = t116;

    // 0x18174138b: mov rdx, qword ptr [rbp - 0x20]
    rdx = v6928;

    // 0x181741396: mov rsi, rax
    rsi = v7393;

    // 0x181741399: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v5044;

    // 0x1817413a0: sub rsi, rdx
    rsi = v7514;

    // 0x1817413a3: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v5318;

    // 0x1817413c4: mov r8, qword ptr [rbp - 0xe8]
    r8 = v3627;

    // 0x1817413cb: sub r8, rdx
    r8 = v7554;

    // 0x1817413ce: sub r8, rax
    r8 = v7556;

    // 0x1817413d6: add rdx, rax
    rdx = v7550;

    // 0x1817413d9: add rax, r8
    rax = v7572;

    // 0x1817413dc: sub rsi, rax
    rsi = v7518;

    // 0x1817413df: mov rdi, qword ptr [rbp - 0x60]
    rdi = v5239;

    // 0x1817413e3: sub rdi, rax
    rdi = v7600;

    // 0x1817413e6: add r8, rdx
    r8 = v7576;

    // 0x1817413e9: mov r15, qword ptr [rbp - 0x10]
    r15 = v6108;

    // 0x1817413ed: mov rax, r15
    rax = v7618;

    // 0x1817413f0: mov r14, qword ptr [rbp - 0x48]
    r14 = v5676;

    // 0x1817413f4: or rax, r14
    rax = v7622;

    // 0x1817413f7: mov r13, qword ptr [rbp - 0x28]
    r13 = v6052;

    // 0x1817413fb: or rax, r13
    rax = v7631;

    // 0x181741402: sub rdi, rax
    rdi = v7602;

    // 0x181741405: sub rsi, rax
    rsi = v7592;

    // 0x181741408: add r8, rax
    r8 = v7640;

    // 0x18174140f: mov rax, rsi
    rax = v7652;

    // 0x181741412: sub rax, rdi
    rax = v7672;

    // 0x181741415: add r8, rdi
    r8 = v7668;

    // 0x18174141c: add r8, rax
    r8 = v7690;

    // 0x181741429: mov r10, qword ptr [rbp - 0x130]
    r10 = v3614;

    // 0x181741430: sub r10, rsi
    r10 = v7706;

    // 0x181741438: mov r9, qword ptr [rbp - 0x138]
    r9 = v3601;

    // 0x18174143f: sbb r9, rdi
    r9 = v7718;

    // 0x181741448: mov rax, qword ptr [rbp - 0x40]
    rax = v4940;

    // 0x181741461: mov rbx, qword ptr [rbp - 0xc0]
    rbx = v6373;

    // 0x181741476: mov r11, qword ptr [rbp - 0xd0]
    r11 = v5830;

    // 0x181741480: or rax, r15
    rax = v7618;

    // 0x181741483: or rax, r14
    rax = v7622;

    // 0x181741486: or r11, rax
    r11 = v7818;

    // 0x181741489: mov eax, dword ptr [rbp - 0x88]
    rax = t117;

    // 0x18174148f: and al, byte ptr [rbp - 6]
    rax = t118;

    // 0x181741492: movzx eax, al
    rax = t119;

    // 0x181741495: mov rdx, qword ptr [rbp - 0x140]
    rdx = v3369;

    // 0x18174149c: and edx, eax
    rdx = t120;

    // 0x18174149e: or rdx, r11
    rdx = v7849;

    // 0x1817414a1: or rdx, rcx
    rdx = v7856;

    // 0x1817414a4: or rdx, rbx
    rdx = v7863;

    // 0x1817414a7: mov rax, qword ptr [rbp - 0xf0]
    rax = v4448;

    // 0x1817414ae: or rax, rdx
    rax = t121;

    // 0x1817414b8: add rdx, r9
    rdx = v7886;

    // 0x1817414bb: add rax, rsi
    rax = v7704;

    // 0x1817414c1: mov r12, qword ptr [rbp - 0xa0]
    r12 = v2673;

    // 0x18174150a: mov rcx, qword ptr [rbp - 0x50]
    rcx = v5521;

    // 0x18174150e: imul rax, rcx
    rax = t122;

    // 0x18174151c: imul rsi, rcx
    rsi = t123;

    // 0x18174152a: add rdx, rsi
    rdx = t124;

    // 0x181741531: sub rsi, rdx
    rsi = v7993;

    // 0x18174153e: add rdi, rsi
    rdi = t125;

    // 0x181741545: sub rsi, rdi
    rsi = v8011;

    // 0x181741552: add r8, rsi
    r8 = t126;

    // 0x181741559: sub rsi, r8
    rsi = v8033;

    // 0x181741566: add r9, rsi
    r9 = t127;

    // 0x18174156e: sub rsi, r9
    rsi = v8055;

    // 0x18174157b: add r10, rsi
    r10 = t128;

    // 0x181741583: add rax, qword ptr [rbp - 0xb8]
    rax = t129;

    // 0x18174158a: add rax, rdx
    rax = v8099;

    // 0x18174158d: add rax, rdi
    rax = v8107;

    // 0x181741590: add rax, r8
    rax = v8115;

    // 0x181741593: add rax, r9
    rax = v8123;

    // 0x181741596: add rax, r10
    rax = v8131;

    // 0x1817415a3: add rcx, rax
    rcx = t130;

    // 0x1817415a6: add rcx, qword ptr [rbp - 0x18]
    rcx = t131;

    // 0x1817415b1: pop rbp
    rbp = v2057;

    // 0x180401deb: mov rsp, r12
    rsp = v7919;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v6803;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v7146;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v7345;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v7449;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v7482;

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
    rsi = v7501;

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
    rax = v7694;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x180198963: mov rdi, rcx
    rdi = v8205;

    // 0x180198970: mov r8, rcx
    r8 = v8205;

    // 0x180198973: imul r8, rax
    r8 = t132;

    // 0x180198977: mov r14, r8
    r14 = v8343;

    // 0x18019897a: shr r14, 0x20
    r14 = t133;

    // 0x18019897e: mov rcx, r8
    rcx = v8343;

    // 0x180198981: shr rcx, 0x3c
    rcx = t134;

    // 0x180198985: shr r14, cl
    r14 = t135;

    // 0x180198988: mov rsi, rdx
    rsi = v8207;

    // 0x18019898b: xor r14, r8
    r14 = t136;

    // 0x18019898e: imul r14, rax
    r14 = t137;

    // 0x180198992: xor r14, rdi
    r14 = t138;

    // 0x18019899f: imul rax, r14
    rax = t139;

    // 0x1801989aa: neg rax
    rax = t140;

    // 0x1801989ad: mov rcx, qword ptr [rcx + rax]
    rcx = 0x0;

    // 0x1801989bb: imul rax, r14
    rax = t141;

    // 0x1801989c6: neg rax
    rax = t142;

    // 0x1801989c9: mov rbx, qword ptr [rdx + rax]
    rbx = 0x0;

    // 0x1801989d7: imul rax, r14
    rax = t143;

    // 0x1801989e2: neg rax
    rax = t144;

    // 0x1801989e5: mov rdx, qword ptr [rdx + rax]
    rdx = 0x0;

    // 0x1801989f3: imul rax, r14
    rax = t145;

    // 0x180198a01: xor r8, rdi
    r8 = t146;

    // 0x180198a04: xor r8, rax
    r8 = t147;

    // 0x180198a11: imul rax, r14
    rax = t148;

    // 0x180198a1c: sub r9, rax
    r9 = t149;

    // 0x180198a1f: call r9
    rsp = 0x7fff001fefa8;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t150;
    *(uint8_t*)0x7fff001fee4e = t151;
    *(uint8_t*)0x7fff001fee4d = t152;
    *(uint8_t*)0x7fff001fee4c = t153;
    *(uint8_t*)0x7fff001fee4b = t154;
    *(uint8_t*)0x7fff001fee4a = t155;
    *(uint8_t*)0x7fff001fee49 = t156;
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
    *(uint8_t*)0x7fff001fee7f = t157;
    *(uint8_t*)0x7fff001fee7e = t158;
    *(uint8_t*)0x7fff001fee7d = t159;
    *(uint8_t*)0x7fff001fee7c = t160;
    *(uint8_t*)0x7fff001fee7b = t161;
    *(uint8_t*)0x7fff001fee7a = t162;
    *(uint8_t*)0x7fff001fee79 = t163;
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
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t164;
    *(uint8_t*)0x7fff001fee26 = t165;
    *(uint8_t*)0x7fff001fee25 = t166;
    *(uint8_t*)0x7fff001fee24 = t167;
    *(uint8_t*)0x7fff001fee23 = t168;
    *(uint8_t*)0x7fff001fee22 = t169;
    *(uint8_t*)0x7fff001fee21 = t170;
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
    *(uint8_t*)0x7fff001feebf = t171;
    *(uint8_t*)0x7fff001feebe = t172;
    *(uint8_t*)0x7fff001feebd = t173;
    *(uint8_t*)0x7fff001feebc = t174;
    *(uint8_t*)0x7fff001feebb = t175;
    *(uint8_t*)0x7fff001feeba = t176;
    *(uint8_t*)0x7fff001feeb9 = t177;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t178;
    *(uint8_t*)0x7fff001feec6 = t179;
    *(uint8_t*)0x7fff001feec5 = t180;
    *(uint8_t*)0x7fff001feec4 = t181;
    *(uint8_t*)0x7fff001feec3 = t182;
    *(uint8_t*)0x7fff001feec2 = t183;
    *(uint8_t*)0x7fff001feec1 = t184;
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
    *(uint8_t*)0x7fff001feee7 = t185;
    *(uint8_t*)0x7fff001feee6 = t186;
    *(uint8_t*)0x7fff001feee5 = t187;
    *(uint8_t*)0x7fff001feee4 = t188;
    *(uint8_t*)0x7fff001feee3 = t189;
    *(uint8_t*)0x7fff001feee2 = t190;
    *(uint8_t*)0x7fff001feee1 = t191;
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
    *(uint8_t*)0x7fff001feeff = t192;
    *(uint8_t*)0x7fff001feefe = t193;
    *(uint8_t*)0x7fff001feefd = t194;
    *(uint8_t*)0x7fff001feefc = t195;
    *(uint8_t*)0x7fff001feefb = t196;
    *(uint8_t*)0x7fff001feefa = t197;
    *(uint8_t*)0x7fff001feef9 = t198;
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
    *(uint8_t*)0x7fff001fef0f = t199;
    *(uint8_t*)0x7fff001fef0e = t200;
    *(uint8_t*)0x7fff001fef0d = t201;
    *(uint8_t*)0x7fff001fef0c = t202;
    *(uint8_t*)0x7fff001fef0b = t203;
    *(uint8_t*)0x7fff001fef0a = t204;
    *(uint8_t*)0x7fff001fef09 = t205;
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
    *(uint8_t*)0x7fff001fef37 = t206;
    *(uint8_t*)0x7fff001fef36 = t207;
    *(uint8_t*)0x7fff001fef35 = t208;
    *(uint8_t*)0x7fff001fef34 = t209;
    *(uint8_t*)0x7fff001fef33 = t210;
    *(uint8_t*)0x7fff001fef32 = t211;
    *(uint8_t*)0x7fff001fef31 = t212;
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
    *(uint8_t*)0x7fff001fef67 = t213;
    *(uint8_t*)0x7fff001fef66 = t214;
    *(uint8_t*)0x7fff001fef65 = t215;
    *(uint8_t*)0x7fff001fef64 = t216;
    *(uint8_t*)0x7fff001fef63 = t217;
    *(uint8_t*)0x7fff001fef62 = t218;
    *(uint8_t*)0x7fff001fef61 = t219;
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
    *(uint8_t*)0x7fff001fef7f = t220;
    *(uint8_t*)0x7fff001fef7e = t221;
    *(uint8_t*)0x7fff001fef7d = t222;
    *(uint8_t*)0x7fff001fef7c = t223;
    *(uint8_t*)0x7fff001fef7b = t224;
    *(uint8_t*)0x7fff001fef7a = t225;
    *(uint8_t*)0x7fff001fef79 = t226;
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
    *(uint8_t*)0x7fff001fefbf = t227;
    *(uint8_t*)0x7fff001fefbe = t228;
    *(uint8_t*)0x7fff001fefbd = t229;
    *(uint8_t*)0x7fff001fefbc = t230;
    *(uint8_t*)0x7fff001fefbb = t231;
    *(uint8_t*)0x7fff001fefba = t232;
    *(uint8_t*)0x7fff001fefb9 = t233;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803f53c7: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x181301c0f: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x181301c20: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1817404ef: push rbp
    *(uint8_t*)0x7fff001fee37 = t227;
    *(uint8_t*)0x7fff001fee36 = t228;
    *(uint8_t*)0x7fff001fee35 = t229;
    *(uint8_t*)0x7fff001fee34 = t230;
    *(uint8_t*)0x7fff001fee33 = t231;
    *(uint8_t*)0x7fff001fee32 = t232;
    *(uint8_t*)0x7fff001fee31 = t233;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x181740529: cmp r14, rax
    *(bytes<0>*)<sym> = 0xc1a1cb83358d8207;

    // 0x18174053c: cmp r14, rax
    *(bytes<0>*)<sym> = 0xc1a1cb83358d8208;

    // 0x181740585: mov qword ptr [rbp - 0x38], r14
    *(uint8_t*)0x7fff001fedff = 0x2e;
    *(uint8_t*)0x7fff001fedfe = 0x11;
    *(uint8_t*)0x7fff001fedfd = 0xad;
    *(uint8_t*)0x7fff001fedfc = 0x3d;
    *(uint8_t*)0x7fff001fedfb = 0x59;
    *(uint8_t*)0x7fff001fedfa = 0x5a;
    *(uint8_t*)0x7fff001fedf9 = 0x78;
    *(uint64_t*)0x7fff001fedf8 = v2796;

    // 0x18174058f: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v2854;

    // 0x1817405aa: mov qword ptr [rbp - 0x70], rbx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v2840;

    // 0x1817405b4: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v2844;

    // 0x1817405bb: mov qword ptr [rbp - 0x98], r13
    *(uint8_t*)0x7fff001fed9f = t234;
    *(uint8_t*)0x7fff001fed9e = t235;
    *(uint8_t*)0x7fff001fed9d = t236;
    *(uint8_t*)0x7fff001fed9c = t237;
    *(uint8_t*)0x7fff001fed9b = t238;
    *(uint8_t*)0x7fff001fed9a = t239;
    *(uint8_t*)0x7fff001fed99 = t240;
    *(uint64_t*)0x7fff001fed98 = v2794;

    // 0x181740620: mov qword ptr [rbp - 0x28], r11
    *(uint64_t*)0x7fff001fee08 = v2800;

    // 0x181740634: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v3122;

    // 0x18174064f: mov qword ptr [rbp - 0x60], rcx
    *(uint64_t*)0x7fff001fedd0 = v3155;

    // 0x18174065b: mov qword ptr [rbp - 0x110], r9
    *(uint8_t*)0x7fff001fed27 = t241;
    *(uint8_t*)0x7fff001fed26 = t242;
    *(uint8_t*)0x7fff001fed25 = t243;
    *(uint8_t*)0x7fff001fed24 = t244;
    *(uint8_t*)0x7fff001fed23 = t245;
    *(uint8_t*)0x7fff001fed22 = t246;
    *(uint8_t*)0x7fff001fed21 = t247;
    *(uint64_t*)0x7fff001fed20 = v3176;

    // 0x18174066a: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = t248;
    *(uint8_t*)0x7fff001fed1e = t249;
    *(uint8_t*)0x7fff001fed1d = t250;
    *(uint8_t*)0x7fff001fed1c = t251;
    *(uint8_t*)0x7fff001fed1b = t252;
    *(uint8_t*)0x7fff001fed1a = t253;
    *(uint8_t*)0x7fff001fed19 = t254;
    *(uint64_t*)0x7fff001fed18 = v3191;

    // 0x18174067e: mov qword ptr [rbp - 0x48], r9
    *(uint64_t*)0x7fff001fede8 = v3211;

    // 0x18174068c: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = t255;
    *(uint8_t*)0x7fff001fedf6 = t256;
    *(uint8_t*)0x7fff001fedf5 = t257;
    *(uint8_t*)0x7fff001fedf4 = t258;
    *(uint8_t*)0x7fff001fedf3 = t259;
    *(uint8_t*)0x7fff001fedf2 = t260;
    *(uint8_t*)0x7fff001fedf1 = t261;
    *(uint64_t*)0x7fff001fedf0 = v3231;

    // 0x18174069d: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v3252;

    // 0x1817406ae: cmp rdi, rcx
    *(bytes<0>*)<sym> = t262;

    // 0x1817406b4: mov byte ptr [rbp - 6], bl
    *(uint8_t*)0x7fff001fee2a = t263;
    *(uint8_t*)0x7fff001fee2a = t263;

    // 0x1817406f2: cmp r10, rcx
    *(bytes<0>*)<sym> = t264;

    // 0x1817406fc: mov qword ptr [rbp - 0x140], rdi
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v3369;

    // 0x18174072f: mov eax, r10d
    *(bytes<0>*)<sym> = t265;

    // 0x18174073e: cmp r9, rcx
    *(bytes<0>*)<sym> = t266;

    // 0x181740741: mov qword ptr [rbp - 0xa0], r12
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x7f;
    *(uint8_t*)0x7fff001fed94 = 0xff;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x1f;
    *(uint8_t*)0x7fff001fed91 = 0xee;
    *(uint64_t*)0x7fff001fed90 = v2673;

    // 0x18174074c: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = 0xe1;
    *(uint8_t*)0x7fff001fed86 = 0x83;
    *(uint8_t*)0x7fff001fed85 = 0xd9;
    *(uint8_t*)0x7fff001fed84 = 0xd1;
    *(uint8_t*)0x7fff001fed83 = 0x89;
    *(uint8_t*)0x7fff001fed82 = 0x86;
    *(uint8_t*)0x7fff001fed81 = 0x8f;
    *(uint64_t*)0x7fff001fed80 = v3471;

    // 0x181740758: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = t267;
    *(uint8_t*)0x7fff001fedce = t268;
    *(uint8_t*)0x7fff001fedcd = t269;
    *(uint8_t*)0x7fff001fedcc = t270;
    *(uint8_t*)0x7fff001fedcb = t271;
    *(uint8_t*)0x7fff001fedca = t272;
    *(uint8_t*)0x7fff001fedc9 = t273;
    *(uint64_t*)0x7fff001fedc8 = v3484;

    // 0x181740761: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x1;
    *(uint8_t*)0x7fff001fed7b = 0x7f;
    *(uint8_t*)0x7fff001fed7a = 0xff;
    *(uint8_t*)0x7fff001fed79 = 0xb6;
    *(uint64_t*)0x7fff001fed78 = v3497;

    // 0x18174076d: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = t274;
    *(uint8_t*)0x7fff001fed3e = t275;
    *(uint8_t*)0x7fff001fed3d = t276;
    *(uint8_t*)0x7fff001fed3c = t277;
    *(uint8_t*)0x7fff001fed3b = t278;
    *(uint8_t*)0x7fff001fed3a = t279;
    *(uint8_t*)0x7fff001fed39 = t280;
    *(uint64_t*)0x7fff001fed38 = v3510;

    // 0x18174077c: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = t281;
    *(uint8_t*)0x7fff001fed36 = t282;
    *(uint8_t*)0x7fff001fed35 = t283;
    *(uint8_t*)0x7fff001fed34 = t284;
    *(uint8_t*)0x7fff001fed33 = t285;
    *(uint8_t*)0x7fff001fed32 = t286;
    *(uint8_t*)0x7fff001fed31 = t287;
    *(uint64_t*)0x7fff001fed30 = v3523;

    // 0x18174078b: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = t288;
    *(uint8_t*)0x7fff001fed16 = t289;
    *(uint8_t*)0x7fff001fed15 = t290;
    *(uint8_t*)0x7fff001fed14 = t291;
    *(uint8_t*)0x7fff001fed13 = t292;
    *(uint8_t*)0x7fff001fed12 = t293;
    *(uint8_t*)0x7fff001fed11 = t294;
    *(uint64_t*)0x7fff001fed10 = v3536;

    // 0x18174079a: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = t295;
    *(uint8_t*)0x7fff001fed8e = t296;
    *(uint8_t*)0x7fff001fed8d = t297;
    *(uint8_t*)0x7fff001fed8c = t298;
    *(uint8_t*)0x7fff001fed8b = t299;
    *(uint8_t*)0x7fff001fed8a = t300;
    *(uint8_t*)0x7fff001fed89 = t301;
    *(uint64_t*)0x7fff001fed88 = v3549;

    // 0x1817407a9: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = t302;
    *(uint8_t*)0x7fff001fed0e = t303;
    *(uint8_t*)0x7fff001fed0d = t304;
    *(uint8_t*)0x7fff001fed0c = t305;
    *(uint8_t*)0x7fff001fed0b = t306;
    *(uint8_t*)0x7fff001fed0a = t307;
    *(uint8_t*)0x7fff001fed09 = t308;
    *(uint64_t*)0x7fff001fed08 = v3562;

    // 0x1817407b8: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = t309;
    *(uint8_t*)0x7fff001fed2e = t310;
    *(uint8_t*)0x7fff001fed2d = t311;
    *(uint8_t*)0x7fff001fed2c = t312;
    *(uint8_t*)0x7fff001fed2b = t313;
    *(uint8_t*)0x7fff001fed2a = t314;
    *(uint8_t*)0x7fff001fed29 = t315;
    *(uint64_t*)0x7fff001fed28 = v3575;

    // 0x1817407c7: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v3588;

    // 0x1817407d6: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v3601;

    // 0x1817407e5: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v3614;

    // 0x181740806: mov dword ptr [rbp - 0x88], ecx
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint8_t*)0x7fff001feda8 = t316;
    *(uint32_t*)0x7fff001feda8 = t317;

    // 0x18174080c: movzx eax, al
    *(bytes<0>*)<sym> = t318;
    *(bytes<0>*)<sym> = t319;

    // 0x18174080f: and eax, ecx
    *(bytes<0>*)<sym> = t320;

    // 0x181740811: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t321;
    *(uint8_t*)0x7fff001fedbe = t322;
    *(uint8_t*)0x7fff001fedbd = t323;
    *(uint8_t*)0x7fff001fedbc = t324;
    *(uint8_t*)0x7fff001fedbb = t325;
    *(uint8_t*)0x7fff001fedba = t326;
    *(uint8_t*)0x7fff001fedb9 = t327;
    *(uint64_t*)0x7fff001fedb8 = v3649;

    // 0x181740836: mov qword ptr [rbp - 0x20], r9
    *(uint64_t*)0x7fff001fee10 = v3631;

    // 0x181740841: test ecx, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18174084a: cmp ecx, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x18174087e: cmp r8d, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x181740886: test eax, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18174089a: test r8d, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1817408d6: mov qword ptr [rbp - 0xe8], r12
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v3627;

    // 0x1817408f2: test eax, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x181740904: cmp eax, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x181740913: test edx, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x181740a0c: cmp r9, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x181740a22: mov qword ptr [rbp - 0xf0], rdi
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v4448;

    // 0x181740a2d: or ecx, edi
    *(bytes<0>*)<sym> = t328;

    // 0x181740a7d: mov qword ptr [rax + rdx], r12
    *(uint64_t*)0x7fff001fece0 = v3627;

    // 0x181740acb: mov qword ptr [rcx + rax], r10
    *(uint64_t*)0x7fff001fece0 = v4638;

    // 0x181740b07: movdqu xmmword ptr [rcx + rax], xmm0
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint8_t*)0x7fff001fece8 = 0x0;
    *(uint128_t*)0x7fff001fece0 = 0x0;

    // 0x181740b70: mov qword ptr [rbp - 0x78], rsi
    *(uint8_t*)0x7fff001fedbf = t329;
    *(uint8_t*)0x7fff001fedbe = t330;
    *(uint8_t*)0x7fff001fedbd = t331;
    *(uint8_t*)0x7fff001fedbc = t332;
    *(uint8_t*)0x7fff001fedbb = t333;
    *(uint8_t*)0x7fff001fedba = t334;
    *(uint8_t*)0x7fff001fedb9 = t335;
    *(uint64_t*)0x7fff001fedb8 = v4486;

    // 0x181740b91: cmp r14, rdx
    *(bytes<0>*)<sym> = 0x8dbaa1a839ea8877;

    // 0x181740b98: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v4910;

    // 0x181740ba8: cmp r14, rdx
    *(bytes<0>*)<sym> = 0x8dbaa1a839ea8878;

    // 0x181740be5: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = t336;
    *(uint8_t*)0x7fff001fee26 = t337;
    *(uint8_t*)0x7fff001fee25 = t338;
    *(uint8_t*)0x7fff001fee24 = t339;
    *(uint8_t*)0x7fff001fee23 = t340;
    *(uint8_t*)0x7fff001fee22 = t341;
    *(uint8_t*)0x7fff001fee21 = t342;
    *(uint64_t*)0x7fff001fee20 = v5011;

    // 0x181740c93: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v4940;

    // 0x181740c9e: mov qword ptr [rbp - 0xe0], r8
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v5044;

    // 0x181740ca8: mov qword ptr [rbp - 0x60], r9
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v5239;

    // 0x181740cd4: cmp r12, rcx
    *(bytes<0>*)<sym> = 0xb806d7576d7cedda;

    // 0x181740cdb: mov qword ptr [rbp - 0xd8], rsi
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v5318;

    // 0x181740d23: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x661601036b89634d;

    // 0x181740d2a: mov dword ptr [rbp - 0x84], esi
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint32_t*)0x7fff001fedac = 0x0;

    // 0x181740d6f: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x80122de779f8911;

    // 0x181740d76: sete byte ptr [rbp - 5]
    *(uint8_t*)0x7fff001fee2b = 0x0;

    // 0x181740d83: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t343;
    *(uint8_t*)0x7fff001fede6 = t344;
    *(uint8_t*)0x7fff001fede5 = t345;
    *(uint8_t*)0x7fff001fede4 = t346;
    *(uint8_t*)0x7fff001fede3 = t347;
    *(uint8_t*)0x7fff001fede2 = t348;
    *(uint8_t*)0x7fff001fede1 = t349;
    *(uint64_t*)0x7fff001fede0 = v5521;

    // 0x181740df9: mov byte ptr [rbp - 2], cl
    *(uint8_t*)0x7fff001fee2e = 0xe4;

    // 0x181740e05: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v5676;

    // 0x181740e1a: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v5704;

    // 0x181740e2b: cmp r12, rcx
    *(bytes<0>*)<sym> = 0xfc69fc94de8774d2;

    // 0x181740e31: mov byte ptr [rbp - 4], al
    *(uint8_t*)0x7fff001fee2c = 0x0;

    // 0x181740e63: mov qword ptr [rcx + r15], r14
    *(uint64_t*)0x7fff001fece0 = v5046;

    // 0x181740e7d: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x41d1931899c9ace;

    // 0x181740e86: mov qword ptr [rbp - 0xd0], rdx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v5830;

    // 0x181740eb9: mov qword ptr [rbx + rcx], r9
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v5262;

    // 0x181740edd: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x34fcaa21f2a86cd7;

    // 0x181740ee6: mov dword ptr [rbp - 0x80], esi
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint8_t*)0x7fff001fedb0 = 0x0;
    *(uint32_t*)0x7fff001fedb0 = 0x0;

    // 0x181740f34: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v6052;

    // 0x181740f45: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v6083;

    // 0x181740f5d: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6108;

    // 0x181740fde: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v6258;

    // 0x181740ff3: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xe6b7d6c76c799f88;

    // 0x181740ffa: mov byte ptr [rbp - 3], r13b
    *(uint8_t*)0x7fff001fee2d = 0x0;

    // 0x181741039: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x43e5898ba0ca7938;

    // 0x181741043: mov qword ptr [rbp - 0xc0], rsi
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v6373;

    // 0x18174108b: cmp r12, rcx
    *(bytes<0>*)<sym> = 0xb77e1dde4851150c;

    // 0x181741094: mov dword ptr [rbp - 0x7c], esi
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint32_t*)0x7fff001fedb4 = 0x0;

    // 0x1817410c3: mov qword ptr [rbp - 0xc8], rdi
    *(uint8_t*)0x7fff001fed6f = 0xc9;
    *(uint8_t*)0x7fff001fed6e = 0xb6;
    *(uint8_t*)0x7fff001fed6d = 0x55;
    *(uint8_t*)0x7fff001fed6c = 0x2e;
    *(uint8_t*)0x7fff001fed6b = 0x68;
    *(uint8_t*)0x7fff001fed6a = 0xb2;
    *(uint8_t*)0x7fff001fed69 = 0x9a;
    *(uint64_t*)0x7fff001fed68 = v6537;

    // 0x18174111b: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t350;
    *(uint8_t*)0x7fff001fee1e = t351;
    *(uint8_t*)0x7fff001fee1d = t352;
    *(uint8_t*)0x7fff001fee1c = t353;
    *(uint8_t*)0x7fff001fee1b = t354;
    *(uint8_t*)0x7fff001fee1a = t355;
    *(uint8_t*)0x7fff001fee19 = t356;
    *(uint64_t*)0x7fff001fee18 = v6664;

    // 0x18174115d: mov byte ptr [rbp - 1], cl
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x181741178: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v6781;

    // 0x18174118a: mov qword ptr [rbx], r9
    *(uint8_t*)0x7fff001fee47 = t357;
    *(uint8_t*)0x7fff001fee46 = t358;
    *(uint8_t*)0x7fff001fee45 = t359;
    *(uint8_t*)0x7fff001fee44 = t360;
    *(uint8_t*)0x7fff001fee43 = t361;
    *(uint8_t*)0x7fff001fee42 = t362;
    *(uint8_t*)0x7fff001fee41 = t363;
    *(uint64_t*)0x7fff001fee40 = v6672;

    // 0x18174118d: mov qword ptr [rbx + 0x38], r8
    *(uint8_t*)0x7fff001fee7f = t364;
    *(uint8_t*)0x7fff001fee7e = t365;
    *(uint8_t*)0x7fff001fee7d = t366;
    *(uint8_t*)0x7fff001fee7c = t367;
    *(uint8_t*)0x7fff001fee7b = t368;
    *(uint8_t*)0x7fff001fee7a = t369;
    *(uint8_t*)0x7fff001fee79 = t370;
    *(uint64_t*)0x7fff001fee78 = v6803;

    // 0x1817411f3: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t371;
    *(uint8_t*)0x7fff001fee16 = t372;
    *(uint8_t*)0x7fff001fee15 = t373;
    *(uint8_t*)0x7fff001fee14 = t374;
    *(uint8_t*)0x7fff001fee13 = t375;
    *(uint8_t*)0x7fff001fee12 = t376;
    *(uint8_t*)0x7fff001fee11 = t377;
    *(uint64_t*)0x7fff001fee10 = v6928;

    // 0x181741287: mov qword ptr [rbx + 0x78], r12
    *(uint8_t*)0x7fff001feebf = t378;
    *(uint8_t*)0x7fff001feebe = t379;
    *(uint8_t*)0x7fff001feebd = t380;
    *(uint8_t*)0x7fff001feebc = t381;
    *(uint8_t*)0x7fff001feebb = t382;
    *(uint8_t*)0x7fff001feeba = t383;
    *(uint8_t*)0x7fff001feeb9 = t384;
    *(uint64_t*)0x7fff001feeb8 = v7146;

    // 0x181741309: mov qword ptr [rbx + 0x80], r8
    *(uint8_t*)0x7fff001feec7 = t385;
    *(uint8_t*)0x7fff001feec6 = t386;
    *(uint8_t*)0x7fff001feec5 = t387;
    *(uint8_t*)0x7fff001feec4 = t388;
    *(uint8_t*)0x7fff001feec3 = t389;
    *(uint8_t*)0x7fff001feec2 = t390;
    *(uint8_t*)0x7fff001feec1 = t391;
    *(uint64_t*)0x7fff001feec0 = v7345;

    // 0x181741353: mov qword ptr [rbp - 0x58], rdi
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v6915;

    // 0x18174136b: mov qword ptr [rbx + 0xa0], r8
    *(uint8_t*)0x7fff001feee7 = t392;
    *(uint8_t*)0x7fff001feee6 = t393;
    *(uint8_t*)0x7fff001feee5 = t394;
    *(uint8_t*)0x7fff001feee4 = t395;
    *(uint8_t*)0x7fff001feee3 = t396;
    *(uint8_t*)0x7fff001feee2 = t397;
    *(uint8_t*)0x7fff001feee1 = t398;
    *(uint64_t*)0x7fff001feee0 = v7449;

    // 0x181741384: mov qword ptr [rbx + 0xc8], rdx
    *(uint8_t*)0x7fff001fef0f = t399;
    *(uint8_t*)0x7fff001fef0e = t400;
    *(uint8_t*)0x7fff001fef0d = t401;
    *(uint8_t*)0x7fff001fef0c = t402;
    *(uint8_t*)0x7fff001fef0b = t403;
    *(uint8_t*)0x7fff001fef0a = t404;
    *(uint8_t*)0x7fff001fef09 = t405;
    *(uint64_t*)0x7fff001fef08 = v7482;

    // 0x18174138f: mov qword ptr [rbx + 0x120], rdx
    *(uint8_t*)0x7fff001fef67 = t406;
    *(uint8_t*)0x7fff001fef66 = t407;
    *(uint8_t*)0x7fff001fef65 = t408;
    *(uint8_t*)0x7fff001fef64 = t409;
    *(uint8_t*)0x7fff001fef63 = t410;
    *(uint8_t*)0x7fff001fef62 = t411;
    *(uint8_t*)0x7fff001fef61 = t412;
    *(uint64_t*)0x7fff001fef60 = v7501;

    // 0x181741489: mov eax, dword ptr [rbp - 0x88]
    *(bytes<0>*)<sym> = t317;

    // 0x181741492: movzx eax, al
    *(bytes<0>*)<sym> = t413;
    *(bytes<0>*)<sym> = t414;

    // 0x18174149c: and edx, eax
    *(bytes<0>*)<sym> = t415;

    // 0x1817414c8: mov qword ptr [r12 + 0x170], r8
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v7694;

    // 0x1817414d0: mov qword ptr [r12 + 0x180], rax
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint64_t*)0x7fff001fefc0 = v7903;

    // 0x1817414d8: mov qword ptr [r12 + 0x188], rdx
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint64_t*)0x7fff001fefc8 = v7911;

    // 0x1817414f8: mov qword ptr [r12 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v7964;

    // 0x180401dee: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x40;
    *(uint8_t*)0x7fff001fee39 = 0x1d;
    *(uint64_t*)0x7fff001fee38 = 0x180401df3;

    // 0x180401dfb: call 0x180198958
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x40;
    *(uint8_t*)0x7fff001feff9 = 0x1e;
    *(uint64_t*)0x7fff001feff8 = 0x180401e00;

    // 0x180198958: push r15
    *(uint8_t*)0x7fff001feff7 = t416;
    *(uint8_t*)0x7fff001feff6 = t417;
    *(uint8_t*)0x7fff001feff5 = t418;
    *(uint8_t*)0x7fff001feff4 = t419;
    *(uint8_t*)0x7fff001feff3 = t420;
    *(uint8_t*)0x7fff001feff2 = t421;
    *(uint8_t*)0x7fff001feff1 = t422;
    *(uint64_t*)0x7fff001feff0 = v8213;

    // 0x18019895a: push r14
    *(uint8_t*)0x7fff001fefef = t423;
    *(uint8_t*)0x7fff001fefee = t424;
    *(uint8_t*)0x7fff001fefed = t425;
    *(uint8_t*)0x7fff001fefec = t426;
    *(uint8_t*)0x7fff001fefeb = t427;
    *(uint8_t*)0x7fff001fefea = t428;
    *(uint8_t*)0x7fff001fefe9 = t429;
    *(uint64_t*)0x7fff001fefe8 = v8217;

    // 0x18019895c: push rsi
    *(uint8_t*)0x7fff001fefe7 = t430;
    *(uint8_t*)0x7fff001fefe6 = t431;
    *(uint8_t*)0x7fff001fefe5 = t432;
    *(uint8_t*)0x7fff001fefe4 = t433;
    *(uint8_t*)0x7fff001fefe3 = t434;
    *(uint8_t*)0x7fff001fefe2 = t435;
    *(uint8_t*)0x7fff001fefe1 = t436;
    *(uint64_t*)0x7fff001fefe0 = v8233;

    // 0x18019895d: push rdi
    *(uint8_t*)0x7fff001fefdf = t437;
    *(uint8_t*)0x7fff001fefde = t438;
    *(uint8_t*)0x7fff001fefdd = t439;
    *(uint8_t*)0x7fff001fefdc = t440;
    *(uint8_t*)0x7fff001fefdb = t441;
    *(uint8_t*)0x7fff001fefda = t442;
    *(uint8_t*)0x7fff001fefd9 = t443;
    *(uint64_t*)0x7fff001fefd8 = v8191;

    // 0x18019895e: push rbx
    *(uint8_t*)0x7fff001fefd7 = t444;
    *(uint8_t*)0x7fff001fefd6 = t445;
    *(uint8_t*)0x7fff001fefd5 = t446;
    *(uint8_t*)0x7fff001fefd4 = t447;
    *(uint8_t*)0x7fff001fefd3 = t448;
    *(uint8_t*)0x7fff001fefd2 = t449;
    *(uint8_t*)0x7fff001fefd1 = t450;
    *(uint64_t*)0x7fff001fefd0 = v8225;

    // 0x180198a1f: call r9
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x80;
    *(uint8_t*)0x7fff001fefaa = 0x19;
    *(uint8_t*)0x7fff001fefa9 = 0x8a;
    *(uint64_t*)0x7fff001fefa8 = 0x180198a22;

    // 0x53a4eff2cd5b0e26: add byte ptr [rax], al
    *(uint8_t*)0x0 = t451;
    *(uint8_t*)0x0 = t451;

    // 0x53a4eff2cd5b0e28: add byte ptr [rax], al
    *(uint8_t*)0x0 = t452;
    *(uint8_t*)0x0 = t452;

    // 0x53a4eff2cd5b0e2a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t453;
    *(uint8_t*)0x0 = t453;

    // 0x53a4eff2cd5b0e2c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t454;
    *(uint8_t*)0x0 = t454;

    // 0x53a4eff2cd5b0e2e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t455;
    *(uint8_t*)0x0 = t455;

    // 0x53a4eff2cd5b0e30: add byte ptr [rax], al
    *(uint8_t*)0x0 = t456;
    *(uint8_t*)0x0 = t456;

    // 0x53a4eff2cd5b0e32: add byte ptr [rax], al
    *(uint8_t*)0x0 = t457;
    *(uint8_t*)0x0 = t457;

    // 0x53a4eff2cd5b0e34: add byte ptr [rax], al
    *(uint8_t*)0x0 = t458;
    *(uint8_t*)0x0 = t458;

    // 0x53a4eff2cd5b0e36: add byte ptr [rax], al
    *(uint8_t*)0x0 = t459;
    *(uint8_t*)0x0 = t459;

    // 0x53a4eff2cd5b0e38: add byte ptr [rax], al
    *(uint8_t*)0x0 = t460;
    *(uint8_t*)0x0 = t460;

    // 0x53a4eff2cd5b0e3a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t461;
    *(uint8_t*)0x0 = t461;

    // 0x53a4eff2cd5b0e3c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t462;
    *(uint8_t*)0x0 = t462;

    // 0x53a4eff2cd5b0e3e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t463;
    *(uint8_t*)0x0 = t463;

    // 0x53a4eff2cd5b0e40: add byte ptr [rax], al
    *(uint8_t*)0x0 = t464;
    *(uint8_t*)0x0 = t464;

    // 0x53a4eff2cd5b0e42: add byte ptr [rax], al
    *(uint8_t*)0x0 = t465;
    *(uint8_t*)0x0 = t465;

    // 0x53a4eff2cd5b0e44: add byte ptr [rax], al
    *(uint8_t*)0x0 = t466;
    *(uint8_t*)0x0 = t466;

    // 0x53a4eff2cd5b0e46: add byte ptr [rax], al
    *(uint8_t*)0x0 = t467;
    *(uint8_t*)0x0 = t467;

    // 0x53a4eff2cd5b0e48: add byte ptr [rax], al
    *(uint8_t*)0x0 = t468;
    *(uint8_t*)0x0 = t468;

    // 0x53a4eff2cd5b0e4a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t469;
    *(uint8_t*)0x0 = t469;

    // 0x53a4eff2cd5b0e4c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t470;
    *(uint8_t*)0x0 = t470;

    // 0x53a4eff2cd5b0e4e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t471;
    *(uint8_t*)0x0 = t471;

    // 0x53a4eff2cd5b0e50: add byte ptr [rax], al
    *(uint8_t*)0x0 = t472;
    *(uint8_t*)0x0 = t472;

    // 0x53a4eff2cd5b0e52: add byte ptr [rax], al
    *(uint8_t*)0x0 = t473;
    *(uint8_t*)0x0 = t473;

    // 0x53a4eff2cd5b0e54: add byte ptr [rax], al
    *(uint8_t*)0x0 = t474;
    *(uint8_t*)0x0 = t474;

    // 0x53a4eff2cd5b0e56: add byte ptr [rax], al
    *(uint8_t*)0x0 = t475;
    *(uint8_t*)0x0 = t475;

    // 0x53a4eff2cd5b0e58: add byte ptr [rax], al
    *(uint8_t*)0x0 = t476;
    *(uint8_t*)0x0 = t476;

    // 0x53a4eff2cd5b0e5a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t477;
    *(uint8_t*)0x0 = t477;

    // 0x53a4eff2cd5b0e5c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t478;
    *(uint8_t*)0x0 = t478;

    // 0x53a4eff2cd5b0e5e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t479;
    *(uint8_t*)0x0 = t479;

    // 0x53a4eff2cd5b0e60: add byte ptr [rax], al
    *(uint8_t*)0x0 = t480;
    *(uint8_t*)0x0 = t480;

    // 0x53a4eff2cd5b0e62: add byte ptr [rax], al
    *(uint8_t*)0x0 = t481;
    *(uint8_t*)0x0 = t481;

    // 0x53a4eff2cd5b0e64: add byte ptr [rax], al
    *(uint8_t*)0x0 = t482;
    *(uint8_t*)0x0 = t482;

    // 0x53a4eff2cd5b0e66: add byte ptr [rax], al
    *(uint8_t*)0x0 = t483;
    *(uint8_t*)0x0 = t483;

    // 0x53a4eff2cd5b0e68: add byte ptr [rax], al
    *(uint8_t*)0x0 = t484;
    *(uint8_t*)0x0 = t484;

    // 0x53a4eff2cd5b0e6a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t485;
    *(uint8_t*)0x0 = t485;

    // 0x53a4eff2cd5b0e6c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t486;
    *(uint8_t*)0x0 = t486;

    // 0x53a4eff2cd5b0e6e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t487;
    *(uint8_t*)0x0 = t487;

    // 0x53a4eff2cd5b0e70: add byte ptr [rax], al
    *(uint8_t*)0x0 = t488;
    *(uint8_t*)0x0 = t488;

    // 0x53a4eff2cd5b0e72: add byte ptr [rax], al
    *(uint8_t*)0x0 = t489;
    *(uint8_t*)0x0 = t489;

    // 0x53a4eff2cd5b0e74: add byte ptr [rax], al
    *(uint8_t*)0x0 = t490;
    *(uint8_t*)0x0 = t490;

    // 0x53a4eff2cd5b0e76: add byte ptr [rax], al
    *(uint8_t*)0x0 = t491;
    *(uint8_t*)0x0 = t491;

    // 0x53a4eff2cd5b0e78: add byte ptr [rax], al
    *(uint8_t*)0x0 = t492;
    *(uint8_t*)0x0 = t492;

    // 0x53a4eff2cd5b0e7a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t493;
    *(uint8_t*)0x0 = t493;
```
