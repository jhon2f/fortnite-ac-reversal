# Devirtualized pseudocode — chain bdll_1803f92e4

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803f92e4` |
| seed | `0x17992a3631309ad3` |
| insns_emulated | `3761` |
| expected_insns | `1059` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1c3158d33c0b66d` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1018 |
| raw mem_writes | 6541 |
| stmts after lifting | 2439 |
| constant-only writes before fold | 1387 |
| constant-only writes after fold  | 1387 |
| byte-stores coalesced | 127 |
| stmts killed by DCE | 782 |
| CSE duplicate RHS avoided | 53 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.49 |

## Final register state (meta.final_regs)

```
   rax = 0x1c3158d33c0a219
   rcx = 0x44db670f0f18c2cb
   rdx = 0x13f8
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fedc8
   rip = 0x1c3158d33c0b66f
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
   t50 = (v4526 + v4536)
   t51 = (v4576 + v4476)
   t52 = (v4584 * v4486)
   t53 = (v4576 + v4492)
   t54 = (v4590 - v4586)
   t55 = (v4567 + v4488)
   t56 = (v4606 + v4586)
   t57 = (v4614 + v4624)
   t58 = (v4677 * v4486)
   t59 = (v4689 - v4685)
   t60 = (v4685 + v3155)
   t61 = (v4749 + v4741)
   t62 = (v4741 + v4492)
   t63 = (v4751 * v4486)
   t64 = (v4759 - v4767)
   t65 = (v4732 + v4488)
   t66 = (v4779 + v4767)
   t67 = (v4789 + v4797)
   t68 = (v4838 * v4486)
   t69 = (v4828 + v4846)
   t70 = (v4873 - v4846)
   t71 = (v4820 + v3549)
   t72 = (v4942 - v4836)
   t73 = (v4950 - v4846)
   t74 = (v4966 + v4863)
   t75 = (v4976 - v4863)
   t76 = (v4978 + v4988)
   t77 = (v4958 - v4889)
   t78 = (v4968 + v4889)
   t79 = (v4995 - v4889)
   t80 = (v5088 + v5030)
   t81 = (v5331 | v4850)
   t82 = (v5514 | v5507)
   t83 = (v5279 * v5521)
   t84 = (v5539 + v5270)
   t85 = (v5694 - v5585)
   t86 = concat(extract<63:8>(v5704), 0x0)
   t87 = zext<?>(v5911)
   t88 = concat(extract<63:8>(v5912), 0x0)
   t89 = (v6016 - v5585)
   t90 = (v6023 - v6031)
   t91 = (v6041 + v6033)
   t92 = (v5585 + v6084)
   t93 = (v6099 - v6097)
   t94 = (v6134 - v6126)
   t95 = (v6556 - v5585)
   t96 = (v6558 - v5704)
   t97 = (v6598 + v6590)
   t98 = (v5585 + v3471)
   t99 = (v6608 + v6084)
  t100 = (v6640 + v6632)
  t101 = (v6703 - v6695)
  t102 = (v6713 + v6705)
  t103 = (v6847 ^ v6890)
  t104 = (v6866 ^ v6890)
  t105 = (v6890 - v6906)
  t106 = (v6925 + v6906)
  t107 = (v6906 - v6948)
  t108 = (v6960 * v6950)
  t109 = (v6948 + v6962)
  t110 = (v6968 - v6975)
  t111 = (v6985 + v6977)
  t112 = (v6962 + v6997)
  t113 = -(v7009)
  t114 = (v7011 - v6948)
  t115 = (v7021 + v6892)
  t116 = (v6950 - v7001)
  t117 = (v6997 + v6975)
  t118 = -(v7119)
  t119 = (v7168 - v7166)
  t120 = (v7170 * v6958)
  t121 = (v7166 + v7178)
  t122 = (v7184 - v7182)
  t123 = (v7178 + v7196)
  t124 = -(v7200)
  t125 = (v7186 - v7196)
  t126 = (v7234 - v7182)
  t127 = (v7236 - v7196)
  t128 = (v7196 + v7166)
  t129 = (v7272 + v7202)
  t130 = (v7374 - v7367)
  t131 = (v7384 + v7376)
  t132 = (v7442 + v7436)
  t133 = (v7469 - v6899)
  t134 = zext<?>(v7833)
  t135 = concat(extract<63:8>(v7834), (((v3458 == 1) ? 0x1 : 0x0) & ((v3286 == 1) ? 0x1 : 0x0)))
  t136 = zext<?>(v7844)
  t137 = zext<?>(v7849)
  t138 = (v7850 | v7826)
  t139 = (v7878 | v7871)
  t140 = (v7984 * v7986)
  t141 = (v7992 * v7986)
  t142 = (v7998 + v7994)
  t143 = (v7994 - v8008)
  t144 = (v8020 + v8012)
  t145 = (v8042 + v8034)
  t146 = (v8064 + v8056)
  t147 = (v8086 + v8078)
  t148 = (v7988 + v3497)
  t149 = (v8100 + v8008)
  t150 = (v8148 + v8140)
  t151 = (v8150 + v6665)
  t152 = (v8393 * v8391)
  t153 = (v8399 >> 0x20)
  t154 = (v8408 >> 0x3c)
  t155 = (v8401 >> (zext<64>(extract<7:0>(v8410)) & 0x3f))
  t156 = (v8417 ^ v8395)
  t157 = (v8424 * v8391)
  t158 = (v8431 ^ v8220)
  t159 = (0x13f8 + v8378)
  t160 = (v8455 * v8435)
  t161 = (v8461 ^ v8220)
  t162 = (v8463 ^ v8457)
  t163 = (v8387 * v8435)
  t164 = (v8481 - v8477)
  t165 = extract<63:56>(v2059)
  t166 = extract<55:48>(v2059)
  t167 = extract<47:40>(v2059)
  t168 = extract<39:32>(v2059)
  t169 = extract<31:24>(v2059)
  t170 = extract<23:16>(v2059)
  t171 = extract<15:8>(v2059)
  t172 = extract<63:56>(v2050)
  t173 = extract<55:48>(v2050)
  t174 = extract<47:40>(v2050)
  t175 = extract<39:32>(v2050)
  t176 = extract<31:24>(v2050)
  t177 = extract<23:16>(v2050)
  t178 = extract<15:8>(v2050)
  t179 = extract<63:56>(v2056)
  t180 = extract<55:48>(v2056)
  t181 = extract<47:40>(v2056)
  t182 = extract<39:32>(v2056)
  t183 = extract<31:24>(v2056)
  t184 = extract<23:16>(v2056)
  t185 = extract<15:8>(v2056)
  t186 = extract<63:56>(v2048)
  t187 = extract<55:48>(v2048)
  t188 = extract<47:40>(v2048)
  t189 = extract<39:32>(v2048)
  t190 = extract<31:24>(v2048)
  t191 = extract<23:16>(v2048)
  t192 = extract<15:8>(v2048)
  t193 = extract<63:56>(v2049)
  t194 = extract<55:48>(v2049)
  t195 = extract<47:40>(v2049)
  t196 = extract<39:32>(v2049)
  t197 = extract<31:24>(v2049)
  t198 = extract<23:16>(v2049)
  t199 = extract<15:8>(v2049)
  t200 = extract<63:56>(v2055)
  t201 = extract<55:48>(v2055)
  t202 = extract<47:40>(v2055)
  t203 = extract<39:32>(v2055)
  t204 = extract<31:24>(v2055)
  t205 = extract<23:16>(v2055)
  t206 = extract<15:8>(v2055)
  t207 = extract<63:56>(v2054)
  t208 = extract<55:48>(v2054)
  t209 = extract<47:40>(v2054)
  t210 = extract<39:32>(v2054)
  t211 = extract<31:24>(v2054)
  t212 = extract<23:16>(v2054)
  t213 = extract<15:8>(v2054)
  t214 = extract<63:56>(v2051)
  t215 = extract<55:48>(v2051)
  t216 = extract<47:40>(v2051)
  t217 = extract<39:32>(v2051)
  t218 = extract<31:24>(v2051)
  t219 = extract<23:16>(v2051)
  t220 = extract<15:8>(v2051)
  t221 = extract<63:56>(v2247)
  t222 = extract<55:48>(v2247)
  t223 = extract<47:40>(v2247)
  t224 = extract<39:32>(v2247)
  t225 = extract<31:24>(v2247)
  t226 = extract<23:16>(v2247)
  t227 = extract<15:8>(v2247)
  t228 = extract<63:56>(v2058)
  t229 = extract<55:48>(v2058)
  t230 = extract<47:40>(v2058)
  t231 = extract<39:32>(v2058)
  t232 = extract<31:24>(v2058)
  t233 = extract<23:16>(v2058)
  t234 = extract<15:8>(v2058)
  t235 = extract<63:56>(v2053)
  t236 = extract<55:48>(v2053)
  t237 = extract<47:40>(v2053)
  t238 = extract<39:32>(v2053)
  t239 = extract<31:24>(v2053)
  t240 = extract<23:16>(v2053)
  t241 = extract<15:8>(v2053)
  t242 = extract<63:56>(v2057)
  t243 = extract<55:48>(v2057)
  t244 = extract<47:40>(v2057)
  t245 = extract<39:32>(v2057)
  t246 = extract<31:24>(v2057)
  t247 = extract<23:16>(v2057)
  t248 = extract<15:8>(v2057)
  t249 = extract<63:56>(v2794)
  t250 = extract<55:48>(v2794)
  t251 = extract<47:40>(v2794)
  t252 = extract<39:32>(v2794)
  t253 = extract<31:24>(v2794)
  t254 = extract<23:16>(v2794)
  t255 = extract<15:8>(v2794)
  t256 = extract<63:56>(v3176)
  t257 = extract<55:48>(v3176)
  t258 = extract<47:40>(v3176)
  t259 = extract<39:32>(v3176)
  t260 = extract<31:24>(v3176)
  t261 = extract<23:16>(v3176)
  t262 = extract<15:8>(v3176)
  t263 = extract<63:56>(v3191)
  t264 = extract<55:48>(v3191)
  t265 = extract<47:40>(v3191)
  t266 = extract<39:32>(v3191)
  t267 = extract<31:24>(v3191)
  t268 = extract<23:16>(v3191)
  t269 = extract<15:8>(v3191)
  t270 = extract<63:56>(v3231)
  t271 = extract<55:48>(v3231)
  t272 = extract<47:40>(v3231)
  t273 = extract<39:32>(v3231)
  t274 = extract<31:24>(v3231)
  t275 = extract<23:16>(v3231)
  t276 = extract<15:8>(v3231)
  t277 = (v3271 - v3278)
  t278 = ((v3286 == 1) ? 0x1 : 0x0)
  t279 = (v3345 - v3352)
  t280 = extract<31:0>(v3371)
  t281 = (v3433 - v3450)
  t282 = extract<63:56>(v3484)
  t283 = extract<55:48>(v3484)
  t284 = extract<47:40>(v3484)
  t285 = extract<39:32>(v3484)
  t286 = extract<31:24>(v3484)
  t287 = extract<23:16>(v3484)
  t288 = extract<15:8>(v3484)
  t289 = extract<63:56>(v3510)
  t290 = extract<55:48>(v3510)
  t291 = extract<47:40>(v3510)
  t292 = extract<39:32>(v3510)
  t293 = extract<31:24>(v3510)
  t294 = extract<23:16>(v3510)
  t295 = extract<15:8>(v3510)
  t296 = extract<63:56>(v3523)
  t297 = extract<55:48>(v3523)
  t298 = extract<47:40>(v3523)
  t299 = extract<39:32>(v3523)
  t300 = extract<31:24>(v3523)
  t301 = extract<23:16>(v3523)
  t302 = extract<15:8>(v3523)
  t303 = extract<63:56>(v3536)
  t304 = extract<55:48>(v3536)
  t305 = extract<47:40>(v3536)
  t306 = extract<39:32>(v3536)
  t307 = extract<31:24>(v3536)
  t308 = extract<23:16>(v3536)
  t309 = extract<15:8>(v3536)
  t310 = extract<63:56>(v3549)
  t311 = extract<55:48>(v3549)
  t312 = extract<47:40>(v3549)
  t313 = extract<39:32>(v3549)
  t314 = extract<31:24>(v3549)
  t315 = extract<23:16>(v3549)
  t316 = extract<15:8>(v3549)
  t317 = extract<63:56>(v3562)
  t318 = extract<55:48>(v3562)
  t319 = extract<47:40>(v3562)
  t320 = extract<39:32>(v3562)
  t321 = extract<31:24>(v3562)
  t322 = extract<23:16>(v3562)
  t323 = extract<15:8>(v3562)
  t324 = extract<63:56>(v3575)
  t325 = extract<55:48>(v3575)
  t326 = extract<47:40>(v3575)
  t327 = extract<39:32>(v3575)
  t328 = extract<31:24>(v3575)
  t329 = extract<23:16>(v3575)
  t330 = extract<15:8>(v3575)
  t331 = ((v3458 == 1) ? 0x1 : 0x0)
  t332 = extract<31:0>(v3635)
  t333 = (((v3367 == 1) ? 0x1 : 0x0) & ((v3286 == 1) ? 0x1 : 0x0))
  t334 = zext<?>(v3644)
  t335 = (v3645 & extract<31:0>(v3635))
  t336 = extract<63:56>(v3649)
  t337 = extract<55:48>(v3649)
  t338 = extract<47:40>(v3649)
  t339 = extract<39:32>(v3649)
  t340 = extract<31:24>(v3648)
  t341 = extract<23:16>(v3648)
  t342 = extract<15:8>(v3648)
  t343 = (v3648 | 0x1)
  t344 = extract<63:56>(v4486)
  t345 = extract<55:48>(v4486)
  t346 = extract<47:40>(v4486)
  t347 = extract<39:32>(v4486)
  t348 = extract<31:24>(v4468)
  t349 = extract<23:16>(v4468)
  t350 = extract<15:8>(v4468)
  t351 = extract<63:56>(v5011)
  t352 = extract<55:48>(v5011)
  t353 = extract<47:40>(v5011)
  t354 = extract<39:32>(v5011)
  t355 = extract<31:24>(v5011)
  t356 = extract<23:16>(v5011)
  t357 = extract<15:8>(v5011)
  t358 = extract<63:56>(v5521)
  t359 = extract<55:48>(v5521)
  t360 = extract<47:40>(v5521)
  t361 = extract<39:32>(v5521)
  t362 = extract<31:24>(v5521)
  t363 = extract<23:16>(v5521)
  t364 = extract<15:8>(v5521)
  t365 = extract<63:56>(v5704)
  t366 = extract<55:48>(v5704)
  t367 = extract<47:40>(v5704)
  t368 = extract<39:32>(v5704)
  t369 = extract<31:24>(v5704)
  t370 = extract<23:16>(v5704)
  t371 = extract<15:8>(v5704)
  t372 = extract<31:0>(v5736)
  t373 = extract<63:56>(v6084)
  t374 = extract<55:48>(v6084)
  t375 = extract<47:40>(v6084)
  t376 = extract<39:32>(v6084)
  t377 = extract<31:24>(v6084)
  t378 = extract<23:16>(v6084)
  t379 = extract<15:8>(v6084)
  t380 = extract<63:56>(v6665)
  t381 = extract<55:48>(v6665)
  t382 = extract<47:40>(v6665)
  t383 = extract<39:32>(v6665)
  t384 = extract<31:24>(v6665)
  t385 = extract<23:16>(v6665)
  t386 = extract<15:8>(v6665)
  t387 = extract<63:56>(v6673)
  t388 = extract<55:48>(v6673)
  t389 = extract<47:40>(v6673)
  t390 = extract<39:32>(v6673)
  t391 = extract<31:24>(v6673)
  t392 = extract<23:16>(v6673)
  t393 = extract<15:8>(v6673)
  t394 = extract<63:56>(v6929)
  t395 = extract<55:48>(v6929)
  t396 = extract<47:40>(v6929)
  t397 = extract<39:32>(v6929)
  t398 = extract<31:24>(v6929)
  t399 = extract<23:16>(v6929)
  t400 = extract<15:8>(v6929)
  t401 = extract<63:56>(v7147)
  t402 = extract<55:48>(v7147)
  t403 = extract<47:40>(v7147)
  t404 = extract<39:32>(v7147)
  t405 = extract<31:24>(v7147)
  t406 = extract<23:16>(v7147)
  t407 = extract<15:8>(v7147)
  t408 = extract<63:56>(v7346)
  t409 = extract<55:48>(v7346)
  t410 = extract<47:40>(v7346)
  t411 = extract<39:32>(v7346)
  t412 = extract<31:24>(v7346)
  t413 = extract<23:16>(v7346)
  t414 = extract<15:8>(v7346)
  t415 = extract<63:56>(v7450)
  t416 = extract<55:48>(v7450)
  t417 = extract<47:40>(v7450)
  t418 = extract<39:32>(v7450)
  t419 = extract<31:24>(v7450)
  t420 = extract<23:16>(v7450)
  t421 = extract<15:8>(v7450)
  t422 = extract<63:56>(v7483)
  t423 = extract<55:48>(v7483)
  t424 = extract<47:40>(v7483)
  t425 = extract<39:32>(v7483)
  t426 = extract<31:24>(v7483)
  t427 = extract<23:16>(v7483)
  t428 = extract<15:8>(v7483)
  t429 = extract<63:56>(v7502)
  t430 = extract<55:48>(v7502)
  t431 = extract<47:40>(v7502)
  t432 = extract<39:32>(v7502)
  t433 = extract<31:24>(v7502)
  t434 = extract<23:16>(v7502)
  t435 = extract<15:8>(v7502)
  t436 = (((v3458 == 1) ? 0x1 : 0x0) & ((v3286 == 1) ? 0x1 : 0x0))
  t437 = zext<?>(v7843)
  t438 = (extract<31:0>(v7847) & v7844)
  t439 = extract<63:56>(v8214)
  t440 = extract<55:48>(v8214)
  t441 = extract<47:40>(v8214)
  t442 = extract<39:32>(v8214)
  t443 = extract<31:24>(v8214)
  t444 = extract<23:16>(v8214)
  t445 = extract<15:8>(v8214)
  t446 = extract<63:56>(v8218)
  t447 = extract<55:48>(v8218)
  t448 = extract<47:40>(v8218)
  t449 = extract<39:32>(v8218)
  t450 = extract<31:24>(v8218)
  t451 = extract<23:16>(v8218)
  t452 = extract<15:8>(v8218)
  t453 = extract<63:56>(v8238)
  t454 = extract<55:48>(v8238)
  t455 = extract<47:40>(v8238)
  t456 = extract<39:32>(v8238)
  t457 = extract<31:24>(v8238)
  t458 = extract<23:16>(v8238)
  t459 = extract<15:8>(v8238)
  t460 = extract<63:56>(v8234)
  t461 = extract<55:48>(v8234)
  t462 = extract<47:40>(v8234)
  t463 = extract<39:32>(v8234)
  t464 = extract<31:24>(v8234)
  t465 = extract<23:16>(v8234)
  t466 = extract<15:8>(v8234)
  t467 = extract<63:56>(v8192)
  t468 = extract<55:48>(v8192)
  t469 = extract<47:40>(v8192)
  t470 = extract<39:32>(v8192)
  t471 = extract<31:24>(v8192)
  t472 = extract<23:16>(v8192)
  t473 = extract<15:8>(v8192)
  t474 = extract<63:56>(v8248)
  t475 = extract<55:48>(v8248)
  t476 = extract<47:40>(v8248)
  t477 = extract<39:32>(v8248)
  t478 = extract<31:24>(v8248)
  t479 = extract<23:16>(v8248)
  t480 = extract<15:8>(v8248)
  t481 = extract<63:56>(v8226)
  t482 = extract<55:48>(v8226)
  t483 = extract<47:40>(v8226)
  t484 = extract<39:32>(v8226)
  t485 = extract<31:24>(v8226)
  t486 = extract<23:16>(v8226)
  t487 = extract<15:8>(v8226)
  t488 = extract<31:24>(v8206)
  t489 = extract<23:16>(v8206)
  t490 = extract<15:8>(v8206)
  t491 = extract<31:0>(v8206)
  t492 = extract<63:56>(v8442)
  t493 = extract<55:48>(v8442)
  t494 = extract<47:40>(v8442)
  t495 = extract<39:32>(v8442)
  t496 = extract<31:24>(v8442)
  t497 = extract<23:16>(v8442)
  t498 = extract<15:8>(v8442)
  t499 = extract<7:0>(v8483)
  t500 = (0x2 * extract<7:0>(v8483))
  t501 = (0x3 * extract<7:0>(v8483))
  t502 = (0x4 * extract<7:0>(v8483))
  t503 = (0x5 * extract<7:0>(v8483))
  t504 = (0x6 * extract<7:0>(v8483))
  t505 = (0x7 * extract<7:0>(v8483))
  t506 = (0x8 * extract<7:0>(v8483))
  t507 = (0x9 * extract<7:0>(v8483))
  t508 = (0xa * extract<7:0>(v8483))
  t509 = (0xb * extract<7:0>(v8483))
  t510 = (0xc * extract<7:0>(v8483))
  t511 = (0xd * extract<7:0>(v8483))
  t512 = (0xe * extract<7:0>(v8483))
  t513 = (0xf * extract<7:0>(v8483))
  t514 = (0x10 * extract<7:0>(v8483))
  t515 = (0x11 * extract<7:0>(v8483))
  t516 = (0x12 * extract<7:0>(v8483))
  t517 = (0x13 * extract<7:0>(v8483))
  t518 = (0x14 * extract<7:0>(v8483))
  t519 = (0x15 * extract<7:0>(v8483))
  t520 = (0x16 * extract<7:0>(v8483))
  t521 = (0x17 * extract<7:0>(v8483))
  t522 = (0x18 * extract<7:0>(v8483))
  t523 = (0x19 * extract<7:0>(v8483))
  t524 = (0x1a * extract<7:0>(v8483))
  t525 = (0x1b * extract<7:0>(v8483))
  t526 = (0x1c * extract<7:0>(v8483))
  t527 = (0x1d * extract<7:0>(v8483))
  t528 = (0x1e * extract<7:0>(v8483))
  t529 = (0x1f * extract<7:0>(v8483))
  t530 = (0x20 * extract<7:0>(v8483))
  t531 = (0x21 * extract<7:0>(v8483))
  t532 = (0x22 * extract<7:0>(v8483))
  t533 = (0x23 * extract<7:0>(v8483))
  t534 = (0x24 * extract<7:0>(v8483))
  t535 = (0x25 * extract<7:0>(v8483))
  t536 = (0x26 * extract<7:0>(v8483))
  t537 = (0x27 * extract<7:0>(v8483))
  t538 = (0x28 * extract<7:0>(v8483))
  t539 = (0x29 * extract<7:0>(v8483))
  t540 = (0x2a * extract<7:0>(v8483))
  t541 = (0x2b * extract<7:0>(v8483))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x180a8eab1: mov rax, qword ptr [r12]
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

    // 0x1817405a3: imul rdx, rbx
    rdx = v2924;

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

    // 0x181740638: imul rdx, r15
    rdx = v3122;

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

    // 0x181740a67: imul r9, r10
    r9 = v4508;

    // 0x181740a6b: add rdx, r9
    rdx = t50;

    // 0x181740a8b: mov r14, qword ptr [rbp - 0x38]
    r14 = v2796;

    // 0x181740a9f: lea rdx, [rcx + r11]
    rdx = t51;

    // 0x181740aa3: imul rdx, rsi
    rdx = t52;

    // 0x181740aa7: add rcx, r8
    rcx = t53;

    // 0x181740aaa: sub rcx, rdx
    rcx = t54;

    // 0x181740aad: add rax, rdi
    rax = t55;

    // 0x181740ab0: add rax, rdx
    rax = t56;

    // 0x181740ab3: mov rdx, r10
    rdx = v4534;

    // 0x181740ab6: imul rcx, r10
    rcx = v4598;

    // 0x181740aba: add rax, rcx
    rax = t57;

    // 0x181740ac7: mov r10, qword ptr [rbp - 0x20]
    r10 = v3631;

    // 0x181740acf: mov r10, qword ptr [rbp - 0x50]
    r10 = v2844;

    // 0x181740add: mov rax, rcx
    rax = v4655;

    // 0x181740ae0: mov rbx, rcx
    rbx = v4655;

    // 0x181740af4: imul rax, rsi
    rax = t58;

    // 0x181740af8: mov rcx, qword ptr [rbp - 0x30]
    rcx = v3122;

    // 0x181740afc: sub rcx, rax
    rcx = t59;

    // 0x181740aff: add rax, qword ptr [rbp - 0x60]
    rax = t60;

    // 0x181740b03: imul rcx, rdx
    rcx = v4691;

    // 0x181740b26: mov rcx, r11
    rcx = v4476;

    // 0x181740b29: add rcx, rax
    rcx = t61;

    // 0x181740b2c: add rax, r8
    rax = t62;

    // 0x181740b2f: imul rcx, rsi
    rcx = t63;

    // 0x181740b33: sub rax, rcx
    rax = t64;

    // 0x181740b36: add r15, rdi
    r15 = t65;

    // 0x181740b39: mov r8, rdi
    r8 = v4488;

    // 0x181740b3c: add r15, rcx
    r15 = t66;

    // 0x181740b3f: imul rax, rdx
    rax = v4771;

    // 0x181740b43: add r15, rax
    r15 = t67;

    // 0x181740b63: mov r11, r10
    r11 = v4651;

    // 0x181740b69: imul rbx, rsi
    rbx = t68;

    // 0x181740b6d: mov rdi, rsi
    rdi = v4486;

    // 0x181740b74: add rcx, rbx
    rcx = t69;

    // 0x181740b77: mov r10, qword ptr [rbp - 0x10]
    r10 = v2854;

    // 0x181740b7e: sub r10, rbx
    r10 = t70;

    // 0x181740b81: imul r10, rdx
    r10 = v4881;

    // 0x181740baf: add rax, qword ptr [rbp - 0xa8]
    rax = t71;

    // 0x181740bb6: sub rax, r11
    rax = t72;

    // 0x181740bb9: sub rax, rbx
    rax = t73;

    // 0x181740bc6: add rdx, rcx
    rdx = t74;

    // 0x181740bc9: mov r9, r8
    r9 = v4787;

    // 0x181740bcc: sub r9, rcx
    r9 = t75;

    // 0x181740bdc: add r9, rcx
    r9 = t76;

    // 0x181740bdf: sub rax, r10
    rax = t77;

    // 0x181740be2: add rdx, r10
    rdx = t78;

    // 0x181740be9: sub r9, r10
    r9 = t79;

    // 0x181740c0c: mov r10, r14
    r10 = v5046;

    // 0x181740c0f: xor r10, rax
    r10 = v5048;

    // 0x181740c16: mov rcx, r10
    rcx = v5059;

    // 0x181740c1d: mov rdx, r10
    rdx = v5059;

    // 0x181740c31: add rbx, r9
    rbx = t80;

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
    rax = t81;

    // 0x181740d80: or rax, rsi
    rax = t82;

    // 0x181740d87: imul r8, rax
    r8 = t83;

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
    r8 = t84;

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
    rax = t85;

    // 0x181740e16: imul rax, rcx
    rax = v5696;

    // 0x181740e2e: sete al
    rax = t86;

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

    // 0x181740ec4: mov edx, eax
    rdx = t87;

    // 0x181740ec6: and dl, r10b
    rdx = t88;

    // 0x181740ec9: mov rax, r13
    rax = v5674;

    // 0x181740ecc: and dl, al
    rdx = t88;

    // 0x181740ef3: mov rdi, r15
    rdi = v5847;

    // 0x181740ef6: xor rdi, rsi
    rdi = v5965;

    // 0x181740efd: mov rcx, rdi
    rcx = v5976;

    // 0x181740f04: mov r9, rdi
    r9 = v5976;

    // 0x181740f18: sub r9, r8
    r9 = t89;

    // 0x181740f1b: mov rsi, qword ptr [rbp - 0x18]
    rsi = v5704;

    // 0x181740f1f: sub r9, rsi
    r9 = t90;

    // 0x181740f2c: add r10, r9
    r10 = t91;

    // 0x181740f41: lea rax, [rsi + r10]
    rax = v6031;

    // 0x181740f49: lea rsi, [r8 + rax]
    rsi = t92;

    // 0x181740f57: sub rdx, rsi
    rdx = t93;

    // 0x181740f65: add rsi, rdx
    rsi = v6097;

    // 0x181740f72: sub r9, rsi
    r9 = t94;

    // 0x181740f7f: mov r13, r14
    r13 = v5046;

    // 0x181740f82: xor r13, rbx
    r13 = v6144;

    // 0x181740f89: mov rcx, r13
    rcx = v6155;

    // 0x181740f90: mov r11, r13
    r11 = v6155;

    // 0x181740fa4: mov r12, r14
    r12 = v5046;

    // 0x181740fa7: xor r12, rsi
    r12 = v6184;

    // 0x181740fae: mov rcx, r12
    rcx = v6195;

    // 0x181740fb5: mov rax, r12
    rax = v6195;

    // 0x181740fcd: mov r15, qword ptr [rbp - 0x38]
    r15 = v2796;

    // 0x181740fd4: mov rdi, qword ptr [rbp - 0x40]
    rdi = v4940;

    // 0x181741008: mov r11, r14
    r11 = v5046;

    // 0x18174100b: xor r11, rsi
    r11 = v6299;

    // 0x181741012: mov rcx, r11
    rcx = v6310;

    // 0x181741019: mov rbx, r11
    rbx = v6310;

    // 0x181741040: mov rbx, rsi
    rbx = v6374;

    // 0x181741054: mov r11, r14
    r11 = v5046;

    // 0x181741057: xor r11, rsi
    r11 = v6389;

    // 0x18174105e: mov rcx, r11
    rcx = v6400;

    // 0x181741065: mov r12, r11
    r12 = v6400;

    // 0x1817410a1: xor r14, rsi
    r14 = v6489;

    // 0x1817410a8: mov rcx, r14
    rcx = v6498;

    // 0x1817410af: mov rdi, r14
    rdi = v6498;

    // 0x1817410ca: mov rax, rdi
    rax = v6538;

    // 0x1817410cd: sub rax, r8
    rax = t95;

    // 0x1817410d0: sub rax, qword ptr [rbp - 0x18]
    rax = t96;

    // 0x1817410d4: sub rax, r10
    rax = v6566;

    // 0x1817410d7: sub rax, rdx
    rax = v6574;

    // 0x1817410da: sub rax, r9
    rax = v6582;

    // 0x1817410e7: add rsi, rax
    rsi = t97;

    // 0x1817410ea: add r8, qword ptr [rbp - 0xb0]
    r8 = t98;

    // 0x1817410f1: add r8, qword ptr [rbp - 0x58]
    r8 = t99;

    // 0x1817410f5: add r8, rdx
    r8 = v6616;

    // 0x1817410f8: add r8, r9
    r8 = v6624;

    // 0x181741105: add rax, r8
    rax = t100;

    // 0x181741112: mov r10, rcx
    r10 = v6652;

    // 0x181741115: add rax, rsi
    rax = v6642;

    // 0x181741118: mov r9, rax
    r9 = v6665;

    // 0x181741133: mov rcx, qword ptr [rbp - 0x68]
    rcx = v3484;

    // 0x181741137: sub rcx, rax
    rcx = t101;

    // 0x181741144: add rdi, rcx
    rdi = t102;

    // 0x181741154: mov rax, qword ptr [rbp - 0x30]
    rax = v6259;

    // 0x181741171: or rax, qword ptr [rbp - 0x28]
    rax = v6053;

    // 0x181741175: or rax, r10
    rax = v6663;

    // 0x181741180: add r8, rdi
    r8 = v6725;

    // 0x181741183: mov rbx, qword ptr [rbp - 0xa0]
    rbx = v2673;

    // 0x1817411c8: mov rax, qword ptr [rbp - 0x20]
    rax = v4910;

    // 0x1817411cc: or rax, rdx
    rax = v6881;

    // 0x1817411cf: mov rdx, qword ptr [rbp - 0x110]
    rdx = v3176;

    // 0x1817411d6: xor rcx, rdx
    rcx = t103;

    // 0x1817411d9: xor r11, rdx
    r11 = t104;

    // 0x1817411dc: mov r8, qword ptr [rbp - 0x118]
    r8 = v3191;

    // 0x1817411e3: sub rdx, r8
    rdx = t105;

    // 0x1817411e6: mov rdi, r10
    rdi = v6663;

    // 0x1817411e9: or rax, r10
    rax = v6883;

    // 0x1817411ec: imul rax, rdx
    rax = v6908;

    // 0x1817411f0: add rax, r8
    rax = t106;

    // 0x1817411f7: mov rsi, qword ptr [rbp - 0xf8]
    rsi = v3510;

    // 0x1817411fe: sub r8, rsi
    r8 = t107;

    // 0x181741201: mov r9, qword ptr [rbp - 0x50]
    r9 = v5521;

    // 0x181741205: mov rdx, r9
    rdx = v6958;

    // 0x181741208: imul rdx, r8
    rdx = t108;

    // 0x181741219: lea r14, [rsi + rdx]
    r14 = t109;

    // 0x18174121d: sub r10, r14
    r10 = t110;

    // 0x18174122a: add r12, r10
    r12 = t111;

    // 0x18174122d: mov rax, qword ptr [rbp - 0x48]
    rax = v5676;

    // 0x181741231: imul r12, rax
    r12 = v6987;

    // 0x181741235: add rdx, r12
    rdx = t112;

    // 0x181741238: mov r10, rdx
    r10 = v7001;

    // 0x18174123b: neg r10
    r10 = t113;

    // 0x18174123e: mov r13, r10
    r13 = v7011;

    // 0x181741241: sub r10, rsi
    r10 = t114;

    // 0x181741244: add r10, rcx
    r10 = t115;

    // 0x181741247: mov rsi, qword ptr [rbp - 0x28]
    rsi = v6053;

    // 0x18174124f: sub r10, r13
    r10 = v7029;

    // 0x181741252: mov rcx, qword ptr [rbp - 0x10]
    rcx = v6109;

    // 0x18174125a: sub r8, rdx
    r8 = t116;

    // 0x18174125d: sub r8, r13
    r8 = v7057;

    // 0x181741260: sub r8, r10
    r8 = v7065;

    // 0x181741263: add r10, r13
    r10 = v7039;

    // 0x181741266: add r12, r14
    r12 = t117;

    // 0x181741269: add rdx, r10
    rdx = v7001;

    // 0x18174126c: add r12, r10
    r12 = v7089;

    // 0x18174126f: mov r13, qword ptr [rbp - 0x30]
    r13 = v6259;

    // 0x181741277: add rdx, r8
    rdx = v7097;

    // 0x18174127a: add r12, r8
    r12 = v7105;

    // 0x18174127d: neg rdx
    rdx = t118;

    // 0x181741284: add r12, rdx
    r12 = v7127;

    // 0x18174128b: mov r15, qword ptr [rbp - 0x100]
    r15 = v3523;

    // 0x181741292: mov r10, qword ptr [rbp - 0xa8]
    r10 = v3549;

    // 0x181741299: sub r10, r15
    r10 = t119;

    // 0x18174129c: imul r10, r9
    r10 = t120;

    // 0x1817412a0: lea rdx, [r15 + r10]
    rdx = t121;

    // 0x1817412a4: mov r12, qword ptr [rbp - 0x98]
    r12 = v2794;

    // 0x1817412ab: sub r12, rdx
    r12 = t122;

    // 0x1817412ae: mov r8, rax
    r8 = v6995;

    // 0x1817412b1: imul r8, r12
    r8 = v7186;

    // 0x1817412b5: lea r9, [r10 + r8]
    r9 = t123;

    // 0x1817412b9: mov rax, r10
    rax = v7178;

    // 0x1817412bc: neg r9
    r9 = t124;

    // 0x1817412bf: mov r10, r9
    r10 = v7204;

    // 0x1817412c6: sub r12, r8
    r12 = t125;

    // 0x1817412c9: sub r12, r10
    r12 = v7218;

    // 0x1817412cc: mov r14, qword ptr [rbp - 0x108]
    r14 = v3575;

    // 0x1817412d3: sub r14, rdx
    r14 = t126;

    // 0x1817412da: sub r9, r10
    r9 = v7204;

    // 0x1817412dd: sub r9, r12
    r9 = v7248;

    // 0x1817412e0: sub r14, r8
    r14 = t127;

    // 0x1817412e3: add r8, r15
    r8 = t128;

    // 0x1817412e6: add r8, rax
    r8 = t129;

    // 0x1817412e9: sub r14, r12
    r14 = v7264;

    // 0x1817412ec: sub r14, r10
    r14 = v7288;

    // 0x1817412ef: add r8, r10
    r8 = v7280;

    // 0x1817412f2: add r8, r12
    r8 = v7304;

    // 0x1817412f9: mov r10, r13
    r10 = v7113;

    // 0x1817412fc: sub r9, r14
    r9 = v7256;

    // 0x1817412ff: add r8, r14
    r8 = v7312;

    // 0x181741306: add r8, r9
    r8 = v7334;

    // 0x18174131e: mov r9, qword ptr [rbp - 0x120]
    r9 = v3536;

    // 0x181741325: sub r9, rdx
    r9 = t130;

    // 0x181741332: add r8, r9
    r8 = t131;

    // 0x181741335: mov rax, qword ptr [rbp - 0x90]
    rax = v3588;

    // 0x18174134d: or rsi, rdi
    rsi = v7409;

    // 0x181741350: mov r9, rdi
    r9 = v6916;

    // 0x181741357: imul rsi, r8
    rsi = v7386;

    // 0x181741368: add r8, rsi
    r8 = t132;

    // 0x181741372: mov rdx, qword ptr [rbp - 0x128]
    rdx = v3562;

    // 0x181741379: sub rdx, r11
    rdx = t133;

    // 0x181741381: add rdx, r11
    rdx = v6899;

    // 0x18174138b: mov rdx, qword ptr [rbp - 0x20]
    rdx = v6929;

    // 0x181741396: mov rsi, rax
    rsi = v7394;

    // 0x181741399: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v5044;

    // 0x1817413a0: sub rsi, rdx
    rsi = v7515;

    // 0x1817413a3: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v5318;

    // 0x1817413c4: mov r8, qword ptr [rbp - 0xe8]
    r8 = v3627;

    // 0x1817413cb: sub r8, rdx
    r8 = v7555;

    // 0x1817413ce: sub r8, rax
    r8 = v7557;

    // 0x1817413d6: add rdx, rax
    rdx = v7551;

    // 0x1817413d9: add rax, r8
    rax = v7573;

    // 0x1817413dc: sub rsi, rax
    rsi = v7519;

    // 0x1817413df: mov rdi, qword ptr [rbp - 0x60]
    rdi = v5239;

    // 0x1817413e3: sub rdi, rax
    rdi = v7601;

    // 0x1817413e6: add r8, rdx
    r8 = v7577;

    // 0x1817413e9: mov r15, qword ptr [rbp - 0x10]
    r15 = v6109;

    // 0x1817413ed: mov rax, r15
    rax = v7619;

    // 0x1817413f0: mov r14, qword ptr [rbp - 0x48]
    r14 = v5676;

    // 0x1817413f4: or rax, r14
    rax = v7623;

    // 0x1817413f7: mov r13, qword ptr [rbp - 0x28]
    r13 = v6053;

    // 0x1817413fb: or rax, r13
    rax = v7625;

    // 0x181741402: sub rdi, rax
    rdi = v7603;

    // 0x181741405: sub rsi, rax
    rsi = v7593;

    // 0x181741408: add r8, rax
    r8 = v7641;

    // 0x18174140f: mov rax, rsi
    rax = v7653;

    // 0x181741412: sub rax, rdi
    rax = v7673;

    // 0x181741415: add r8, rdi
    r8 = v7669;

    // 0x18174141c: add r8, rax
    r8 = v7691;

    // 0x181741429: mov r10, qword ptr [rbp - 0x130]
    r10 = v3614;

    // 0x181741430: sub r10, rsi
    r10 = v7707;

    // 0x181741438: mov r9, qword ptr [rbp - 0x138]
    r9 = v3601;

    // 0x18174143f: sbb r9, rdi
    r9 = v7719;

    // 0x181741448: mov rax, qword ptr [rbp - 0x40]
    rax = v4940;

    // 0x181741461: mov rbx, qword ptr [rbp - 0xc0]
    rbx = v6374;

    // 0x181741476: mov r11, qword ptr [rbp - 0xd0]
    r11 = v5830;

    // 0x181741480: or rax, r15
    rax = v7619;

    // 0x181741483: or rax, r14
    rax = v7623;

    // 0x181741486: or r11, rax
    r11 = v7819;

    // 0x181741489: mov eax, dword ptr [rbp - 0x88]
    rax = t134;

    // 0x18174148f: and al, byte ptr [rbp - 6]
    rax = t135;

    // 0x181741492: movzx eax, al
    rax = t136;

    // 0x181741495: mov rdx, qword ptr [rbp - 0x140]
    rdx = v3369;

    // 0x18174149c: and edx, eax
    rdx = t137;

    // 0x18174149e: or rdx, r11
    rdx = t138;

    // 0x1817414a1: or rdx, rcx
    rdx = v7857;

    // 0x1817414a4: or rdx, rbx
    rdx = v7864;

    // 0x1817414a7: mov rax, qword ptr [rbp - 0xf0]
    rax = v4448;

    // 0x1817414ae: or rax, rdx
    rax = t139;

    // 0x1817414b8: add rdx, r9
    rdx = v7887;

    // 0x1817414bb: add rax, rsi
    rax = v7705;

    // 0x1817414c1: mov r12, qword ptr [rbp - 0xa0]
    r12 = v2673;

    // 0x18174150a: mov rcx, qword ptr [rbp - 0x50]
    rcx = v5521;

    // 0x18174150e: imul rax, rcx
    rax = t140;

    // 0x18174151c: imul rsi, rcx
    rsi = t141;

    // 0x18174152a: add rdx, rsi
    rdx = t142;

    // 0x18174152d: imul rdx, r14
    rdx = v8000;

    // 0x181741531: sub rsi, rdx
    rsi = t143;

    // 0x18174153e: add rdi, rsi
    rdi = t144;

    // 0x181741545: sub rsi, rdi
    rsi = v8012;

    // 0x181741552: add r8, rsi
    r8 = t145;

    // 0x181741559: sub rsi, r8
    rsi = v8034;

    // 0x181741566: add r9, rsi
    r9 = t146;

    // 0x18174156e: sub rsi, r9
    rsi = v8056;

    // 0x18174157b: add r10, rsi
    r10 = t147;

    // 0x181741583: add rax, qword ptr [rbp - 0xb8]
    rax = t148;

    // 0x18174158a: add rax, rdx
    rax = t149;

    // 0x18174158d: add rax, rdi
    rax = v8108;

    // 0x181741590: add rax, r8
    rax = v8116;

    // 0x181741593: add rax, r9
    rax = v8124;

    // 0x181741596: add rax, r10
    rax = v8132;

    // 0x1817415a3: add rcx, rax
    rcx = t150;

    // 0x1817415a6: add rcx, qword ptr [rbp - 0x18]
    rcx = t151;

    // 0x1817415b1: pop rbp
    rbp = v2057;

    // 0x1803eff40: mov rsp, r12
    rsp = v7920;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v6804;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v7147;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v7346;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v7450;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v7483;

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
    rsi = v7502;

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
    rax = v7695;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x18018a079: mov rsi, r9
    rsi = v8220;

    // 0x18018a07c: mov rbp, r8
    rbp = v8198;

    // 0x18018a07f: mov r13, rdx
    r13 = v8208;

    // 0x18018a090: movabs r14, 0x7793d9114e601a9a
    r14 = 0x7793d9114e601a9a;

    // 0x18018a0a4: mov rdx, r9
    rdx = v8220;

    // 0x18018a0a7: imul rdx, rax
    rdx = t152;

    // 0x18018a0ab: mov rbx, rdx
    rbx = v8395;

    // 0x18018a0ae: shr rbx, 0x20
    rbx = t153;

    // 0x18018a0b2: mov rcx, rdx
    rcx = v8395;

    // 0x18018a0b5: shr rcx, 0x3c
    rcx = t154;

    // 0x18018a0b9: shr rbx, cl
    rbx = t155;

    // 0x18018a0bc: xor rbx, rdx
    rbx = t156;

    // 0x18018a0bf: imul rbx, rax
    rbx = t157;

    // 0x18018a0c3: xor rbx, r9
    rbx = t158;

    // 0x18018a0c6: lea rdx, [r13 + 0x13f8]
    rdx = t159;

    // 0x18018a0dc: imul rax, rbx
    rax = t160;

    // 0x18018a0ea: xor r15, r9
    r15 = t161;

    // 0x18018a0ed: xor r15, rax
    r15 = t162;

    // 0x18018a0f0: imul rdi, rbx
    rdi = t163;

    // 0x18018a0fb: sub rax, rdi
    rax = t164;

    // 0x18018a0fe: mov rcx, r15
    rcx = v8470;

    // 0x18018a101: call rax
    rsp = 0x7fff001fedc8;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t165;
    *(uint8_t*)0x7fff001fee4e = t166;
    *(uint8_t*)0x7fff001fee4d = t167;
    *(uint8_t*)0x7fff001fee4c = t168;
    *(uint8_t*)0x7fff001fee4b = t169;
    *(uint8_t*)0x7fff001fee4a = t170;
    *(uint8_t*)0x7fff001fee49 = t171;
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
    *(uint8_t*)0x7fff001fee7f = t172;
    *(uint8_t*)0x7fff001fee7e = t173;
    *(uint8_t*)0x7fff001fee7d = t174;
    *(uint8_t*)0x7fff001fee7c = t175;
    *(uint8_t*)0x7fff001fee7b = t176;
    *(uint8_t*)0x7fff001fee7a = t177;
    *(uint8_t*)0x7fff001fee79 = t178;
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
    *(uint8_t*)0x7fff001fee27 = t179;
    *(uint8_t*)0x7fff001fee26 = t180;
    *(uint8_t*)0x7fff001fee25 = t181;
    *(uint8_t*)0x7fff001fee24 = t182;
    *(uint8_t*)0x7fff001fee23 = t183;
    *(uint8_t*)0x7fff001fee22 = t184;
    *(uint8_t*)0x7fff001fee21 = t185;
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
    *(uint8_t*)0x7fff001feebf = t186;
    *(uint8_t*)0x7fff001feebe = t187;
    *(uint8_t*)0x7fff001feebd = t188;
    *(uint8_t*)0x7fff001feebc = t189;
    *(uint8_t*)0x7fff001feebb = t190;
    *(uint8_t*)0x7fff001feeba = t191;
    *(uint8_t*)0x7fff001feeb9 = t192;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t193;
    *(uint8_t*)0x7fff001feec6 = t194;
    *(uint8_t*)0x7fff001feec5 = t195;
    *(uint8_t*)0x7fff001feec4 = t196;
    *(uint8_t*)0x7fff001feec3 = t197;
    *(uint8_t*)0x7fff001feec2 = t198;
    *(uint8_t*)0x7fff001feec1 = t199;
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
    *(uint8_t*)0x7fff001feee7 = t200;
    *(uint8_t*)0x7fff001feee6 = t201;
    *(uint8_t*)0x7fff001feee5 = t202;
    *(uint8_t*)0x7fff001feee4 = t203;
    *(uint8_t*)0x7fff001feee3 = t204;
    *(uint8_t*)0x7fff001feee2 = t205;
    *(uint8_t*)0x7fff001feee1 = t206;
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
    *(uint8_t*)0x7fff001feeff = t207;
    *(uint8_t*)0x7fff001feefe = t208;
    *(uint8_t*)0x7fff001feefd = t209;
    *(uint8_t*)0x7fff001feefc = t210;
    *(uint8_t*)0x7fff001feefb = t211;
    *(uint8_t*)0x7fff001feefa = t212;
    *(uint8_t*)0x7fff001feef9 = t213;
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
    *(uint8_t*)0x7fff001fef0f = t214;
    *(uint8_t*)0x7fff001fef0e = t215;
    *(uint8_t*)0x7fff001fef0d = t216;
    *(uint8_t*)0x7fff001fef0c = t217;
    *(uint8_t*)0x7fff001fef0b = t218;
    *(uint8_t*)0x7fff001fef0a = t219;
    *(uint8_t*)0x7fff001fef09 = t220;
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
    *(uint8_t*)0x7fff001fef37 = t221;
    *(uint8_t*)0x7fff001fef36 = t222;
    *(uint8_t*)0x7fff001fef35 = t223;
    *(uint8_t*)0x7fff001fef34 = t224;
    *(uint8_t*)0x7fff001fef33 = t225;
    *(uint8_t*)0x7fff001fef32 = t226;
    *(uint8_t*)0x7fff001fef31 = t227;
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
    *(uint8_t*)0x7fff001fef67 = t228;
    *(uint8_t*)0x7fff001fef66 = t229;
    *(uint8_t*)0x7fff001fef65 = t230;
    *(uint8_t*)0x7fff001fef64 = t231;
    *(uint8_t*)0x7fff001fef63 = t232;
    *(uint8_t*)0x7fff001fef62 = t233;
    *(uint8_t*)0x7fff001fef61 = t234;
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
    *(uint8_t*)0x7fff001fef7f = t235;
    *(uint8_t*)0x7fff001fef7e = t236;
    *(uint8_t*)0x7fff001fef7d = t237;
    *(uint8_t*)0x7fff001fef7c = t238;
    *(uint8_t*)0x7fff001fef7b = t239;
    *(uint8_t*)0x7fff001fef7a = t240;
    *(uint8_t*)0x7fff001fef79 = t241;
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
    *(uint8_t*)0x7fff001fefbf = t242;
    *(uint8_t*)0x7fff001fefbe = t243;
    *(uint8_t*)0x7fff001fefbd = t244;
    *(uint8_t*)0x7fff001fefbc = t245;
    *(uint8_t*)0x7fff001fefbb = t246;
    *(uint8_t*)0x7fff001fefba = t247;
    *(uint8_t*)0x7fff001fefb9 = t248;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803f92fb: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x180a8eac2: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x180a8ead3: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1817404ef: push rbp
    *(uint8_t*)0x7fff001fee37 = t242;
    *(uint8_t*)0x7fff001fee36 = t243;
    *(uint8_t*)0x7fff001fee35 = t244;
    *(uint8_t*)0x7fff001fee34 = t245;
    *(uint8_t*)0x7fff001fee33 = t246;
    *(uint8_t*)0x7fff001fee32 = t247;
    *(uint8_t*)0x7fff001fee31 = t248;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x181740529: cmp r14, rax
    *(bytes<0>*)<sym> = 0x1a1fa7603be5d67;

    // 0x18174053c: cmp r14, rax
    *(bytes<0>*)<sym> = 0x1a1fa7603be5d68;

    // 0x181740585: mov qword ptr [rbp - 0x38], r14
    *(uint8_t*)0x7fff001fedff = 0x6e;
    *(uint8_t*)0x7fff001fedfe = 0x11;
    *(uint8_t*)0x7fff001fedfd = 0xdc;
    *(uint8_t*)0x7fff001fedfc = 0x30;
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
    *(uint8_t*)0x7fff001fed9f = t249;
    *(uint8_t*)0x7fff001fed9e = t250;
    *(uint8_t*)0x7fff001fed9d = t251;
    *(uint8_t*)0x7fff001fed9c = t252;
    *(uint8_t*)0x7fff001fed9b = t253;
    *(uint8_t*)0x7fff001fed9a = t254;
    *(uint8_t*)0x7fff001fed99 = t255;
    *(uint64_t*)0x7fff001fed98 = v2794;

    // 0x181740620: mov qword ptr [rbp - 0x28], r11
    *(uint64_t*)0x7fff001fee08 = v2800;

    // 0x181740634: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v3122;

    // 0x18174064f: mov qword ptr [rbp - 0x60], rcx
    *(uint64_t*)0x7fff001fedd0 = v3155;

    // 0x18174065b: mov qword ptr [rbp - 0x110], r9
    *(uint8_t*)0x7fff001fed27 = t256;
    *(uint8_t*)0x7fff001fed26 = t257;
    *(uint8_t*)0x7fff001fed25 = t258;
    *(uint8_t*)0x7fff001fed24 = t259;
    *(uint8_t*)0x7fff001fed23 = t260;
    *(uint8_t*)0x7fff001fed22 = t261;
    *(uint8_t*)0x7fff001fed21 = t262;
    *(uint64_t*)0x7fff001fed20 = v3176;

    // 0x18174066a: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = t263;
    *(uint8_t*)0x7fff001fed1e = t264;
    *(uint8_t*)0x7fff001fed1d = t265;
    *(uint8_t*)0x7fff001fed1c = t266;
    *(uint8_t*)0x7fff001fed1b = t267;
    *(uint8_t*)0x7fff001fed1a = t268;
    *(uint8_t*)0x7fff001fed19 = t269;
    *(uint64_t*)0x7fff001fed18 = v3191;

    // 0x18174067e: mov qword ptr [rbp - 0x48], r9
    *(uint64_t*)0x7fff001fede8 = v3211;

    // 0x18174068c: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = t270;
    *(uint8_t*)0x7fff001fedf6 = t271;
    *(uint8_t*)0x7fff001fedf5 = t272;
    *(uint8_t*)0x7fff001fedf4 = t273;
    *(uint8_t*)0x7fff001fedf3 = t274;
    *(uint8_t*)0x7fff001fedf2 = t275;
    *(uint8_t*)0x7fff001fedf1 = t276;
    *(uint64_t*)0x7fff001fedf0 = v3231;

    // 0x18174069d: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v3252;

    // 0x1817406ae: cmp rdi, rcx
    *(bytes<0>*)<sym> = t277;

    // 0x1817406b4: mov byte ptr [rbp - 6], bl
    *(uint8_t*)0x7fff001fee2a = t278;
    *(uint8_t*)0x7fff001fee2a = t278;

    // 0x1817406f2: cmp r10, rcx
    *(bytes<0>*)<sym> = t279;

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
    *(bytes<0>*)<sym> = t280;

    // 0x18174073e: cmp r9, rcx
    *(bytes<0>*)<sym> = t281;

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
    *(uint8_t*)0x7fff001fedcf = t282;
    *(uint8_t*)0x7fff001fedce = t283;
    *(uint8_t*)0x7fff001fedcd = t284;
    *(uint8_t*)0x7fff001fedcc = t285;
    *(uint8_t*)0x7fff001fedcb = t286;
    *(uint8_t*)0x7fff001fedca = t287;
    *(uint8_t*)0x7fff001fedc9 = t288;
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
    *(uint8_t*)0x7fff001fed3f = t289;
    *(uint8_t*)0x7fff001fed3e = t290;
    *(uint8_t*)0x7fff001fed3d = t291;
    *(uint8_t*)0x7fff001fed3c = t292;
    *(uint8_t*)0x7fff001fed3b = t293;
    *(uint8_t*)0x7fff001fed3a = t294;
    *(uint8_t*)0x7fff001fed39 = t295;
    *(uint64_t*)0x7fff001fed38 = v3510;

    // 0x18174077c: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = t296;
    *(uint8_t*)0x7fff001fed36 = t297;
    *(uint8_t*)0x7fff001fed35 = t298;
    *(uint8_t*)0x7fff001fed34 = t299;
    *(uint8_t*)0x7fff001fed33 = t300;
    *(uint8_t*)0x7fff001fed32 = t301;
    *(uint8_t*)0x7fff001fed31 = t302;
    *(uint64_t*)0x7fff001fed30 = v3523;

    // 0x18174078b: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = t303;
    *(uint8_t*)0x7fff001fed16 = t304;
    *(uint8_t*)0x7fff001fed15 = t305;
    *(uint8_t*)0x7fff001fed14 = t306;
    *(uint8_t*)0x7fff001fed13 = t307;
    *(uint8_t*)0x7fff001fed12 = t308;
    *(uint8_t*)0x7fff001fed11 = t309;
    *(uint64_t*)0x7fff001fed10 = v3536;

    // 0x18174079a: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = t310;
    *(uint8_t*)0x7fff001fed8e = t311;
    *(uint8_t*)0x7fff001fed8d = t312;
    *(uint8_t*)0x7fff001fed8c = t313;
    *(uint8_t*)0x7fff001fed8b = t314;
    *(uint8_t*)0x7fff001fed8a = t315;
    *(uint8_t*)0x7fff001fed89 = t316;
    *(uint64_t*)0x7fff001fed88 = v3549;

    // 0x1817407a9: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = t317;
    *(uint8_t*)0x7fff001fed0e = t318;
    *(uint8_t*)0x7fff001fed0d = t319;
    *(uint8_t*)0x7fff001fed0c = t320;
    *(uint8_t*)0x7fff001fed0b = t321;
    *(uint8_t*)0x7fff001fed0a = t322;
    *(uint8_t*)0x7fff001fed09 = t323;
    *(uint64_t*)0x7fff001fed08 = v3562;

    // 0x1817407b8: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = t324;
    *(uint8_t*)0x7fff001fed2e = t325;
    *(uint8_t*)0x7fff001fed2d = t326;
    *(uint8_t*)0x7fff001fed2c = t327;
    *(uint8_t*)0x7fff001fed2b = t328;
    *(uint8_t*)0x7fff001fed2a = t329;
    *(uint8_t*)0x7fff001fed29 = t330;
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
    *(uint8_t*)0x7fff001feda8 = t331;
    *(uint32_t*)0x7fff001feda8 = t332;

    // 0x18174080c: movzx eax, al
    *(bytes<0>*)<sym> = t333;
    *(bytes<0>*)<sym> = t334;

    // 0x18174080f: and eax, ecx
    *(bytes<0>*)<sym> = t335;

    // 0x181740811: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t336;
    *(uint8_t*)0x7fff001fedbe = t337;
    *(uint8_t*)0x7fff001fedbd = t338;
    *(uint8_t*)0x7fff001fedbc = t339;
    *(uint8_t*)0x7fff001fedbb = t340;
    *(uint8_t*)0x7fff001fedba = t341;
    *(uint8_t*)0x7fff001fedb9 = t342;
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
    *(bytes<0>*)<sym> = t343;

    // 0x181740a7d: mov qword ptr [rax + rdx], r12
    *(uint64_t*)0x7fff001fecd0 = v3627;

    // 0x181740acb: mov qword ptr [rcx + rax], r10
    *(uint64_t*)0x7fff001fecd0 = v4638;

    // 0x181740b07: movdqu xmmword ptr [rcx + rax], xmm0
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint8_t*)0x7fff001fecd8 = 0x0;
    *(uint128_t*)0x7fff001fecd0 = 0x0;

    // 0x181740b70: mov qword ptr [rbp - 0x78], rsi
    *(uint8_t*)0x7fff001fedbf = t344;
    *(uint8_t*)0x7fff001fedbe = t345;
    *(uint8_t*)0x7fff001fedbd = t346;
    *(uint8_t*)0x7fff001fedbc = t347;
    *(uint8_t*)0x7fff001fedbb = t348;
    *(uint8_t*)0x7fff001fedba = t349;
    *(uint8_t*)0x7fff001fedb9 = t350;
    *(uint64_t*)0x7fff001fedb8 = v4486;

    // 0x181740b91: cmp r14, rdx
    *(bytes<0>*)<sym> = 0xcdbad09b081b63d7;

    // 0x181740b98: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v4910;

    // 0x181740ba8: cmp r14, rdx
    *(bytes<0>*)<sym> = 0xcdbad09b081b63d8;

    // 0x181740be5: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = t351;
    *(uint8_t*)0x7fff001fee26 = t352;
    *(uint8_t*)0x7fff001fee25 = t353;
    *(uint8_t*)0x7fff001fee24 = t354;
    *(uint8_t*)0x7fff001fee23 = t355;
    *(uint8_t*)0x7fff001fee22 = t356;
    *(uint8_t*)0x7fff001fee21 = t357;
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
    *(uint8_t*)0x7fff001fede7 = t358;
    *(uint8_t*)0x7fff001fede6 = t359;
    *(uint8_t*)0x7fff001fede5 = t360;
    *(uint8_t*)0x7fff001fede4 = t361;
    *(uint8_t*)0x7fff001fede3 = t362;
    *(uint8_t*)0x7fff001fede2 = t363;
    *(uint8_t*)0x7fff001fede1 = t364;
    *(uint64_t*)0x7fff001fede0 = v5521;

    // 0x181740df9: mov byte ptr [rbp - 2], cl
    *(uint8_t*)0x7fff001fee2e = 0x44;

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
    *(uint8_t*)0x7fff001fee1f = t365;
    *(uint8_t*)0x7fff001fee1e = t366;
    *(uint8_t*)0x7fff001fee1d = t367;
    *(uint8_t*)0x7fff001fee1c = t368;
    *(uint8_t*)0x7fff001fee1b = t369;
    *(uint8_t*)0x7fff001fee1a = t370;
    *(uint8_t*)0x7fff001fee19 = t371;
    *(uint64_t*)0x7fff001fee18 = v5704;

    // 0x181740e2b: cmp r12, rcx
    *(bytes<0>*)<sym> = 0xfc69fc94de8774d2;

    // 0x181740e31: mov byte ptr [rbp - 4], al
    *(uint8_t*)0x7fff001fee2c = 0x0;

    // 0x181740e63: mov qword ptr [rcx + r15], r14
    *(uint64_t*)0x7fff001fecd0 = v5046;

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
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v5262;

    // 0x181740ec4: mov edx, eax
    *(bytes<0>*)<sym> = t372;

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
    *(uint64_t*)0x7fff001fee08 = v6053;

    // 0x181740f45: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t373;
    *(uint8_t*)0x7fff001fedde = t374;
    *(uint8_t*)0x7fff001feddd = t375;
    *(uint8_t*)0x7fff001feddc = t376;
    *(uint8_t*)0x7fff001feddb = t377;
    *(uint8_t*)0x7fff001fedda = t378;
    *(uint8_t*)0x7fff001fedd9 = t379;
    *(uint64_t*)0x7fff001fedd8 = v6084;

    // 0x181740f5d: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6109;

    // 0x181740fde: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v6259;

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
    *(uint64_t*)0x7fff001fed70 = v6374;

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
    *(uint64_t*)0x7fff001fed68 = v6538;

    // 0x18174111b: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t380;
    *(uint8_t*)0x7fff001fee1e = t381;
    *(uint8_t*)0x7fff001fee1d = t382;
    *(uint8_t*)0x7fff001fee1c = t383;
    *(uint8_t*)0x7fff001fee1b = t384;
    *(uint8_t*)0x7fff001fee1a = t385;
    *(uint8_t*)0x7fff001fee19 = t386;
    *(uint64_t*)0x7fff001fee18 = v6665;

    // 0x18174115d: mov byte ptr [rbp - 1], cl
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x181741178: mov qword ptr [rbp - 0x68], rax
    *(uint64_t*)0x7fff001fedc8 = v6782;

    // 0x18174118a: mov qword ptr [rbx], r9
    *(uint8_t*)0x7fff001fee47 = t387;
    *(uint8_t*)0x7fff001fee46 = t388;
    *(uint8_t*)0x7fff001fee45 = t389;
    *(uint8_t*)0x7fff001fee44 = t390;
    *(uint8_t*)0x7fff001fee43 = t391;
    *(uint8_t*)0x7fff001fee42 = t392;
    *(uint8_t*)0x7fff001fee41 = t393;
    *(uint64_t*)0x7fff001fee40 = v6673;

    // 0x18174118d: mov qword ptr [rbx + 0x38], r8
    *(uint8_t*)0x7fff001fee7f = 0x0;
    *(uint8_t*)0x7fff001fee7e = 0x0;
    *(uint8_t*)0x7fff001fee7d = 0x0;
    *(uint8_t*)0x7fff001fee7c = 0x1;
    *(uint8_t*)0x7fff001fee7b = 0x80;
    *(uint8_t*)0x7fff001fee7a = 0x30;
    *(uint8_t*)0x7fff001fee79 = 0x3c;
    *(uint64_t*)0x7fff001fee78 = v6804;

    // 0x1817411f3: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t394;
    *(uint8_t*)0x7fff001fee16 = t395;
    *(uint8_t*)0x7fff001fee15 = t396;
    *(uint8_t*)0x7fff001fee14 = t397;
    *(uint8_t*)0x7fff001fee13 = t398;
    *(uint8_t*)0x7fff001fee12 = t399;
    *(uint8_t*)0x7fff001fee11 = t400;
    *(uint64_t*)0x7fff001fee10 = v6929;

    // 0x181741287: mov qword ptr [rbx + 0x78], r12
    *(uint8_t*)0x7fff001feebf = t401;
    *(uint8_t*)0x7fff001feebe = t402;
    *(uint8_t*)0x7fff001feebd = t403;
    *(uint8_t*)0x7fff001feebc = t404;
    *(uint8_t*)0x7fff001feebb = t405;
    *(uint8_t*)0x7fff001feeba = t406;
    *(uint8_t*)0x7fff001feeb9 = t407;
    *(uint64_t*)0x7fff001feeb8 = v7147;

    // 0x181741309: mov qword ptr [rbx + 0x80], r8
    *(uint8_t*)0x7fff001feec7 = t408;
    *(uint8_t*)0x7fff001feec6 = t409;
    *(uint8_t*)0x7fff001feec5 = t410;
    *(uint8_t*)0x7fff001feec4 = t411;
    *(uint8_t*)0x7fff001feec3 = t412;
    *(uint8_t*)0x7fff001feec2 = t413;
    *(uint8_t*)0x7fff001feec1 = t414;
    *(uint64_t*)0x7fff001feec0 = v7346;

    // 0x181741353: mov qword ptr [rbp - 0x58], rdi
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v6916;

    // 0x18174136b: mov qword ptr [rbx + 0xa0], r8
    *(uint8_t*)0x7fff001feee7 = t415;
    *(uint8_t*)0x7fff001feee6 = t416;
    *(uint8_t*)0x7fff001feee5 = t417;
    *(uint8_t*)0x7fff001feee4 = t418;
    *(uint8_t*)0x7fff001feee3 = t419;
    *(uint8_t*)0x7fff001feee2 = t420;
    *(uint8_t*)0x7fff001feee1 = t421;
    *(uint64_t*)0x7fff001feee0 = v7450;

    // 0x181741384: mov qword ptr [rbx + 0xc8], rdx
    *(uint8_t*)0x7fff001fef0f = t422;
    *(uint8_t*)0x7fff001fef0e = t423;
    *(uint8_t*)0x7fff001fef0d = t424;
    *(uint8_t*)0x7fff001fef0c = t425;
    *(uint8_t*)0x7fff001fef0b = t426;
    *(uint8_t*)0x7fff001fef0a = t427;
    *(uint8_t*)0x7fff001fef09 = t428;
    *(uint64_t*)0x7fff001fef08 = v7483;

    // 0x18174138f: mov qword ptr [rbx + 0x120], rdx
    *(uint8_t*)0x7fff001fef67 = t429;
    *(uint8_t*)0x7fff001fef66 = t430;
    *(uint8_t*)0x7fff001fef65 = t431;
    *(uint8_t*)0x7fff001fef64 = t432;
    *(uint8_t*)0x7fff001fef63 = t433;
    *(uint8_t*)0x7fff001fef62 = t434;
    *(uint8_t*)0x7fff001fef61 = t435;
    *(uint64_t*)0x7fff001fef60 = v7502;

    // 0x181741489: mov eax, dword ptr [rbp - 0x88]
    *(bytes<0>*)<sym> = t332;

    // 0x181741492: movzx eax, al
    *(bytes<0>*)<sym> = t436;
    *(bytes<0>*)<sym> = t437;

    // 0x18174149c: and edx, eax
    *(bytes<0>*)<sym> = t438;

    // 0x1817414c8: mov qword ptr [r12 + 0x170], r8
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v7695;

    // 0x1817414d0: mov qword ptr [r12 + 0x180], rax
    *(uint64_t*)0x7fff001fefc0 = v7904;

    // 0x1817414d8: mov qword ptr [r12 + 0x188], rdx
    *(uint64_t*)0x7fff001fefc8 = v7912;

    // 0x1817414f8: mov qword ptr [r12 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v7965;

    // 0x1803eff43: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3e;
    *(uint8_t*)0x7fff001fee39 = 0xff;
    *(uint64_t*)0x7fff001fee38 = 0x1803eff48;

    // 0x1803eff50: call 0x18018a066
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3e;
    *(uint8_t*)0x7fff001feff9 = 0xff;
    *(uint64_t*)0x7fff001feff8 = 0x1803eff55;

    // 0x18018a066: push r15
    *(uint8_t*)0x7fff001feff7 = t439;
    *(uint8_t*)0x7fff001feff6 = t440;
    *(uint8_t*)0x7fff001feff5 = t441;
    *(uint8_t*)0x7fff001feff4 = t442;
    *(uint8_t*)0x7fff001feff3 = t443;
    *(uint8_t*)0x7fff001feff2 = t444;
    *(uint8_t*)0x7fff001feff1 = t445;
    *(uint64_t*)0x7fff001feff0 = v8214;

    // 0x18018a068: push r14
    *(uint8_t*)0x7fff001fefef = t446;
    *(uint8_t*)0x7fff001fefee = t447;
    *(uint8_t*)0x7fff001fefed = t448;
    *(uint8_t*)0x7fff001fefec = t449;
    *(uint8_t*)0x7fff001fefeb = t450;
    *(uint8_t*)0x7fff001fefea = t451;
    *(uint8_t*)0x7fff001fefe9 = t452;
    *(uint64_t*)0x7fff001fefe8 = v8218;

    // 0x18018a06a: push r13
    *(uint8_t*)0x7fff001fefe7 = t453;
    *(uint8_t*)0x7fff001fefe6 = t454;
    *(uint8_t*)0x7fff001fefe5 = t455;
    *(uint8_t*)0x7fff001fefe4 = t456;
    *(uint8_t*)0x7fff001fefe3 = t457;
    *(uint8_t*)0x7fff001fefe2 = t458;
    *(uint8_t*)0x7fff001fefe1 = t459;
    *(uint64_t*)0x7fff001fefe0 = v8238;

    // 0x18018a06c: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v8228;

    // 0x18018a06e: push rsi
    *(uint8_t*)0x7fff001fefd7 = t460;
    *(uint8_t*)0x7fff001fefd6 = t461;
    *(uint8_t*)0x7fff001fefd5 = t462;
    *(uint8_t*)0x7fff001fefd4 = t463;
    *(uint8_t*)0x7fff001fefd3 = t464;
    *(uint8_t*)0x7fff001fefd2 = t465;
    *(uint8_t*)0x7fff001fefd1 = t466;
    *(uint64_t*)0x7fff001fefd0 = v8234;

    // 0x18018a06f: push rdi
    *(uint8_t*)0x7fff001fefcf = t467;
    *(uint8_t*)0x7fff001fefce = t468;
    *(uint8_t*)0x7fff001fefcd = t469;
    *(uint8_t*)0x7fff001fefcc = t470;
    *(uint8_t*)0x7fff001fefcb = t471;
    *(uint8_t*)0x7fff001fefca = t472;
    *(uint8_t*)0x7fff001fefc9 = t473;
    *(uint64_t*)0x7fff001fefc8 = v8192;

    // 0x18018a070: push rbp
    *(uint8_t*)0x7fff001fefc7 = t474;
    *(uint8_t*)0x7fff001fefc6 = t475;
    *(uint8_t*)0x7fff001fefc5 = t476;
    *(uint8_t*)0x7fff001fefc4 = t477;
    *(uint8_t*)0x7fff001fefc3 = t478;
    *(uint8_t*)0x7fff001fefc2 = t479;
    *(uint8_t*)0x7fff001fefc1 = t480;
    *(uint64_t*)0x7fff001fefc0 = v8248;

    // 0x18018a071: push rbx
    *(uint8_t*)0x7fff001fefbf = t481;
    *(uint8_t*)0x7fff001fefbe = t482;
    *(uint8_t*)0x7fff001fefbd = t483;
    *(uint8_t*)0x7fff001fefbc = t484;
    *(uint8_t*)0x7fff001fefbb = t485;
    *(uint8_t*)0x7fff001fefba = t486;
    *(uint8_t*)0x7fff001fefb9 = t487;
    *(uint64_t*)0x7fff001fefb8 = v8226;

    // 0x18018a082: mov dword ptr [rsp + 0x28], ecx
    *(uint8_t*)0x7fff001fedfb = t488;
    *(uint8_t*)0x7fff001fedfa = t489;
    *(uint8_t*)0x7fff001fedf9 = t490;
    *(uint32_t*)0x7fff001fedf8 = t491;

    // 0x18018a0cd: mov qword ptr [rsp + 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = t492;
    *(uint8_t*)0x7fff001fee06 = t493;
    *(uint8_t*)0x7fff001fee05 = t494;
    *(uint8_t*)0x7fff001fee04 = t495;
    *(uint8_t*)0x7fff001fee03 = t496;
    *(uint8_t*)0x7fff001fee02 = t497;
    *(uint8_t*)0x7fff001fee01 = t498;
    *(uint64_t*)0x7fff001fee00 = v8442;

    // 0x18018a101: call rax
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x1;
    *(uint8_t*)0x7fff001fedcb = 0x80;
    *(uint8_t*)0x7fff001fedca = 0x18;
    *(uint8_t*)0x7fff001fedc9 = 0xa1;
    *(uint64_t*)0x7fff001fedc8 = 0x18018a103;

    // 0x1c3158d33c0a219: add byte ptr [rax], al
    *(uint8_t*)0x1c3158d33c0a219 = t499;
    *(uint8_t*)0x1c3158d33c0a219 = t499;

    // 0x1c3158d33c0a21b: add byte ptr [rax], al
    *(uint8_t*)0x1c3158d33c0a219 = t500;
    *(uint8_t*)0x1c3158d33c0a219 = t500;

    // 0x1c3158d33c0a21d: add byte ptr [rax], al
    *(uint8_t*)0x1c3158d33c0a219 = t501;
    *(uint8_t*)0x1c3158d33c0a219 = t501;

    // 0x1c3158d33c0a21f: add byte ptr [rax], al
    *(uint8_t*)0x1c3158d33c0a219 = t502;
    *(uint8_t*)0x1c3158d33c0a219 = t502;

    // 0x1c3158d33c0a221: add byte ptr [rax], al
    *(uint8_t*)0x1c3158d33c0a219 = t503;
    *(uint8_t*)0x1c3158d33c0a219 = t503;

    // 0x1c3158d33c0a223: add byte ptr [rax], al
    *(uint8_t*)0x1c3158d33c0a219 = t504;
    *(uint8_t*)0x1c3158d33c0a219 = t504;

    // 0x1c3158d33c0a225: add byte ptr [rax], al
    *(uint8_t*)0x1c3158d33c0a219 = t505;
    *(uint8_t*)0x1c3158d33c0a219 = t505;

    // 0x1c3158d33c0a227: add byte ptr [rax], al
    *(uint8_t*)0x1c3158d33c0a219 = t506;
    *(uint8_t*)0x1c3158d33c0a219 = t506;

    // 0x1c3158d33c0a229: add byte ptr [rax], al
    *(uint8_t*)0x1c3158d33c0a219 = t507;
    *(uint8_t*)0x1c3158d33c0a219 = t507;

    // 0x1c3158d33c0a22b: add byte ptr [rax], al
    *(uint8_t*)0x1c3158d33c0a219 = t508;
    *(uint8_t*)0x1c3158d33c0a219 = t508;

    // 0x1c3158d33c0a22d: add byte ptr [rax], al
    *(uint8_t*)0x1c3158d33c0a219 = t509;
    *(uint8_t*)0x1c3158d33c0a219 = t509;

    // 0x1c3158d33c0a22f: add byte ptr [rax], al
    *(uint8_t*)0x1c3158d33c0a219 = t510;
    *(uint8_t*)0x1c3158d33c0a219 = t510;

    // 0x1c3158d33c0a231: add byte ptr [rax], al
    *(uint8_t*)0x1c3158d33c0a219 = t511;
    *(uint8_t*)0x1c3158d33c0a219 = t511;

    // 0x1c3158d33c0a233: add byte ptr [rax], al
    *(uint8_t*)0x1c3158d33c0a219 = t512;
    *(uint8_t*)0x1c3158d33c0a219 = t512;

    // 0x1c3158d33c0a235: add byte ptr [rax], al
    *(uint8_t*)0x1c3158d33c0a219 = t513;
    *(uint8_t*)0x1c3158d33c0a219 = t513;

    // 0x1c3158d33c0a237: add byte ptr [rax], al
    *(uint8_t*)0x1c3158d33c0a219 = t514;
    *(uint8_t*)0x1c3158d33c0a219 = t514;

    // 0x1c3158d33c0a239: add byte ptr [rax], al
    *(uint8_t*)0x1c3158d33c0a219 = t515;
    *(uint8_t*)0x1c3158d33c0a219 = t515;

    // 0x1c3158d33c0a23b: add byte ptr [rax], al
    *(uint8_t*)0x1c3158d33c0a219 = t516;
    *(uint8_t*)0x1c3158d33c0a219 = t516;

    // 0x1c3158d33c0a23d: add byte ptr [rax], al
    *(uint8_t*)0x1c3158d33c0a219 = t517;
    *(uint8_t*)0x1c3158d33c0a219 = t517;

    // 0x1c3158d33c0a23f: add byte ptr [rax], al
    *(uint8_t*)0x1c3158d33c0a219 = t518;
    *(uint8_t*)0x1c3158d33c0a219 = t518;

    // 0x1c3158d33c0a241: add byte ptr [rax], al
    *(uint8_t*)0x1c3158d33c0a219 = t519;
    *(uint8_t*)0x1c3158d33c0a219 = t519;

    // 0x1c3158d33c0a243: add byte ptr [rax], al
    *(uint8_t*)0x1c3158d33c0a219 = t520;
    *(uint8_t*)0x1c3158d33c0a219 = t520;

    // 0x1c3158d33c0a245: add byte ptr [rax], al
    *(uint8_t*)0x1c3158d33c0a219 = t521;
    *(uint8_t*)0x1c3158d33c0a219 = t521;

    // 0x1c3158d33c0a247: add byte ptr [rax], al
    *(uint8_t*)0x1c3158d33c0a219 = t522;
    *(uint8_t*)0x1c3158d33c0a219 = t522;

    // 0x1c3158d33c0a249: add byte ptr [rax], al
    *(uint8_t*)0x1c3158d33c0a219 = t523;
    *(uint8_t*)0x1c3158d33c0a219 = t523;

    // 0x1c3158d33c0a24b: add byte ptr [rax], al
    *(uint8_t*)0x1c3158d33c0a219 = t524;
    *(uint8_t*)0x1c3158d33c0a219 = t524;

    // 0x1c3158d33c0a24d: add byte ptr [rax], al
    *(uint8_t*)0x1c3158d33c0a219 = t525;
    *(uint8_t*)0x1c3158d33c0a219 = t525;

    // 0x1c3158d33c0a24f: add byte ptr [rax], al
    *(uint8_t*)0x1c3158d33c0a219 = t526;
    *(uint8_t*)0x1c3158d33c0a219 = t526;

    // 0x1c3158d33c0a251: add byte ptr [rax], al
    *(uint8_t*)0x1c3158d33c0a219 = t527;
    *(uint8_t*)0x1c3158d33c0a219 = t527;

    // 0x1c3158d33c0a253: add byte ptr [rax], al
    *(uint8_t*)0x1c3158d33c0a219 = t528;
    *(uint8_t*)0x1c3158d33c0a219 = t528;

    // 0x1c3158d33c0a255: add byte ptr [rax], al
    *(uint8_t*)0x1c3158d33c0a219 = t529;
    *(uint8_t*)0x1c3158d33c0a219 = t529;

    // 0x1c3158d33c0a257: add byte ptr [rax], al
    *(uint8_t*)0x1c3158d33c0a219 = t530;
    *(uint8_t*)0x1c3158d33c0a219 = t530;

    // 0x1c3158d33c0a259: add byte ptr [rax], al
    *(uint8_t*)0x1c3158d33c0a219 = t531;
    *(uint8_t*)0x1c3158d33c0a219 = t531;

    // 0x1c3158d33c0a25b: add byte ptr [rax], al
    *(uint8_t*)0x1c3158d33c0a219 = t532;
    *(uint8_t*)0x1c3158d33c0a219 = t532;

    // 0x1c3158d33c0a25d: add byte ptr [rax], al
    *(uint8_t*)0x1c3158d33c0a219 = t533;
    *(uint8_t*)0x1c3158d33c0a219 = t533;

    // 0x1c3158d33c0a25f: add byte ptr [rax], al
    *(uint8_t*)0x1c3158d33c0a219 = t534;
    *(uint8_t*)0x1c3158d33c0a219 = t534;

    // 0x1c3158d33c0a261: add byte ptr [rax], al
    *(uint8_t*)0x1c3158d33c0a219 = t535;
    *(uint8_t*)0x1c3158d33c0a219 = t535;

    // 0x1c3158d33c0a263: add byte ptr [rax], al
    *(uint8_t*)0x1c3158d33c0a219 = t536;
    *(uint8_t*)0x1c3158d33c0a219 = t536;

    // 0x1c3158d33c0a265: add byte ptr [rax], al
    *(uint8_t*)0x1c3158d33c0a219 = t537;
    *(uint8_t*)0x1c3158d33c0a219 = t537;

    // 0x1c3158d33c0a267: add byte ptr [rax], al
    *(uint8_t*)0x1c3158d33c0a219 = t538;
    *(uint8_t*)0x1c3158d33c0a219 = t538;

    // 0x1c3158d33c0a269: add byte ptr [rax], al
    *(uint8_t*)0x1c3158d33c0a219 = t539;
    *(uint8_t*)0x1c3158d33c0a219 = t539;

    // 0x1c3158d33c0a26b: add byte ptr [rax], al
    *(uint8_t*)0x1c3158d33c0a219 = t540;
    *(uint8_t*)0x1c3158d33c0a219 = t540;

    // 0x1c3158d33c0a26d: add byte ptr [rax], al
    *(uint8_t*)0x1c3158d33c0a219 = t541;
    *(uint8_t*)0x1c3158d33c0a219 = t541;
```
