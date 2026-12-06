# Devirtualized pseudocode — chain driver_14047ee6c

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14047ee6c` |
| seed | `0x22c4696e22c713d3` |
| insns_emulated | `3841` |
| expected_insns | `1148` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x148e` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1077 |
| raw mem_writes | 6505 |
| stmts after lifting | 2404 |
| constant-only writes before fold | 1177 |
| constant-only writes after fold  | 1177 |
| byte-stores coalesced | 119 |
| stmts killed by DCE | 604 |
| CSE duplicate RHS avoided | 62 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.56 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x1490
```

## CSE common sub-expressions

```
    t1 = (v3094 * v2805)
    t2 = zext<?>(v3100)
    t3 = zext<?>(v3103)
    t4 = zext<?>(v3118)
    t5 = zext<?>(v3121)
    t6 = zext<?>(v3129)
    t7 = zext<?>(v3132)
    t8 = zext<?>(v3143)
    t9 = (v3096 >> 0x1b)
   t10 = zext<?>(v3200)
   t11 = zext<?>(v3203)
   t12 = concat(0x0, (((~(v3227) & ~(v3231)) == 1) ? 0x1 : 0x0))
   t13 = zext<?>(v3235)
   t14 = zext<?>(v3248)
   t15 = concat(0x0, ((v3265 == 1) ? 0x1 : 0x0))
   t16 = zext<?>(v3273)
   t17 = (v3282 << 0x1b)
   t18 = (v3144 | v3284)
   t19 = (v3307 >> 0x36)
   t20 = zext<?>(v3316)
   t21 = concat(0x0, (((~(v3334) & ~(v3338)) == 1) ? 0x1 : 0x0))
   t22 = concat(0x0, ((v3354 == 1) ? 0x1 : 0x0))
   t23 = zext<?>(v3358)
   t24 = zext<?>(v3366)
   t25 = concat(0x0, ((v3386 == 1) ? 0x1 : 0x0))
   t26 = zext<?>(v3390)
   t27 = zext<?>(v3398)
   t28 = zext<?>(v3407)
   t29 = (v3408 << 0x36)
   t30 = (v3291 & v3423)
   t31 = (v3425 | v3416)
   t32 = (v3439 - v3432)
   t33 = zext<?>(v3519)
   t34 = zext<?>(v3522)
   t35 = zext<?>(v3530)
   t36 = zext<?>(v3533)
   t37 = zext<?>(v3542)
   t38 = concat(0x0, (((~(v3579) & ~(v3583)) == 1) ? 0x1 : 0x0))
   t39 = zext<?>(v3587)
   t40 = zext<?>(v3596)
   t41 = zext<?>(v3605)
   t42 = concat(0x0, ((v3622 == 1) ? 0x1 : 0x0))
   t43 = zext<?>(v3630)
   t44 = (v3639 << 0x1b)
   t45 = (v3543 | v3641)
   t46 = zext<?>(v3664)
   t47 = concat(0x0, (((~(v3682) & ~(v3686)) == 1) ? 0x1 : 0x0))
   t48 = concat(0x0, ((v3702 == 1) ? 0x1 : 0x0))
   t49 = zext<?>(v3706)
   t50 = zext<?>(v3714)
   t51 = concat(0x0, ((v3734 == 1) ? 0x1 : 0x0))
   t52 = zext<?>(v3738)
   t53 = zext<?>(v3746)
   t54 = zext<?>(v3755)
   t55 = (v3648 & v3423)
   t56 = (v3756 << 0x36)
   t57 = (v3764 | v3771)
   t58 = (v3856 - v3785)
   t59 = concat(extract<63:8>(v3309), 0x0)
   t60 = (v4275 & v4288)
   t61 = (v4288 >> 0x29)
   t62 = (v4348 & v4344)
   t63 = (v4346 >> 0x22)
   t64 = (v4413 & v4344)
   t65 = (v4446 >> 0x23)
   t66 = zext<?>(v4491)
   t67 = (v4415 & v4344)
   t68 = (v4515 << 0x23)
   t69 = (v4523 | v4500)
   t70 = (v4949 ^ v4945)
   t71 = (v4951 * v4945)
   t72 = (v4962 >> 0x3c)
   t73 = (v4971 >> 0x20)
   t74 = (v4973 >> (zext<64>(extract<7:0>(v4964)) & 0x3f))
   t75 = (v4980 ^ v4958)
   t76 = (v5007 * v4945)
   t77 = (v5020 ^ v5018)
   t78 = (v5022 * v5018)
   t79 = (v5033 >> 0x3c)
   t80 = (v5042 >> 0x20)
   t81 = (v5044 >> (zext<64>(extract<7:0>(v5035)) & 0x3f))
   t82 = (v5051 ^ v5029)
   t83 = (v5058 * v5018)
   t84 = (v5065 ^ v5014)
   t85 = (v5078 ^ v5076)
   t86 = (v5080 * v5076)
   t87 = (v5091 >> 0x3c)
   t88 = (v5100 >> 0x20)
   t89 = (v5102 >> (zext<64>(extract<7:0>(v5093)) & 0x3f))
   t90 = (v5116 ^ v5069)
   t91 = (v5109 ^ v5087)
   t92 = (v5138 * v5076)
   t93 = (v5145 ^ v5014)
   t94 = (v5156 ^ v5149)
   t95 = (v5158 | v5125)
   t96 = concat(0x0, ((v5192 == 1) ? 0x1 : 0x0))
   t97 = (v5198 ^ v5196)
   t98 = (v5200 * v5196)
   t99 = (v5211 >> 0x3c)
  t100 = (v5220 >> 0x20)
  t101 = (v5222 >> (zext<64>(extract<7:0>(v5213)) & 0x3f))
  t102 = (v5229 ^ v5207)
  t103 = (v5236 * v5196)
  t104 = (v5243 ^ v5014)
  t105 = (v5254 ^ v5247)
  t106 = concat(0x0, ((v5261 == 1) ? 0x1 : 0x0))
  t107 = zext<?>(v5278)
  t108 = (v5301 ^ v5299)
  t109 = (v5303 * v5299)
  t110 = (v5314 >> 0x3c)
  t111 = (v5323 >> 0x20)
  t112 = (v5325 >> (zext<64>(extract<7:0>(v5316)) & 0x3f))
  t113 = (v5332 ^ v5310)
  t114 = (v5339 * v5299)
  t115 = (v5346 ^ v5014)
  t116 = (v5378 + v5370)
  t117 = (v5380 * v5286)
  t118 = (v5611 - v5436)
  t119 = (v5815 - v5436)
  t120 = (v5817 - v5621)
  t121 = (v5833 + v5825)
  t122 = (v6056 + v5436)
  t123 = (v5621 + v6052)
  t124 = (v6058 + v6071)
  t125 = (v6272 - v5436)
  t126 = (v6279 - v5621)
  t127 = (v6287 - v6052)
  t128 = (v6303 + v6295)
  t129 = (v6071 + v5436)
  t130 = (v6337 ^ v6333)
  t131 = (v6339 * v6333)
  t132 = (v6350 >> 0x3c)
  t133 = (v6359 >> 0x20)
  t134 = (v6361 >> (zext<64>(extract<7:0>(v6352)) & 0x3f))
  t135 = (v6375 - v6325)
  t136 = (v6368 ^ v6346)
  t137 = (v6385 * v6333)
  t138 = (v6398 ^ v6396)
  t139 = (v6400 * v6396)
  t140 = (v6411 >> 0x3c)
  t141 = (v6420 >> 0x20)
  t142 = (v6422 >> (zext<64>(extract<7:0>(v6413)) & 0x3f))
  t143 = (v6429 ^ v6407)
  t144 = (v6436 * v6396)
  t145 = (v6443 ^ v6392)
  t146 = (v6456 ^ v6454)
  t147 = (v6458 * v6454)
  t148 = (v6469 >> 0x3c)
  t149 = (v6478 >> 0x20)
  t150 = (v6480 >> (zext<64>(extract<7:0>(v6471)) & 0x3f))
  t151 = (v6494 ^ v6447)
  t152 = (v6487 ^ v6465)
  t153 = (v6503 * v6454)
  t154 = (v6510 ^ v6392)
  t155 = (v6521 ^ v6514)
  t156 = (v6523 | v6496)
  t157 = (v6539 ^ v6537)
  t158 = (v6541 * v6537)
  t159 = (v6552 >> 0x3c)
  t160 = (v6561 >> 0x20)
  t161 = (v6563 >> (zext<64>(extract<7:0>(v6554)) & 0x3f))
  t162 = (v6570 ^ v6548)
  t163 = (v6577 * v6537)
  t164 = (v6584 ^ v6392)
  t165 = (v6595 ^ v6588)
  t166 = (v6604 + v6638)
  t167 = (v6597 | v6530)
  t168 = concat(0x0, ((v6662 == 1) ? 0x1 : 0x0))
  t169 = (v6335 ^ v6666)
  t170 = (v6668 * v6666)
  t171 = (v6679 >> 0x3c)
  t172 = (v6688 >> 0x20)
  t173 = (v6692 >> (zext<64>(extract<7:0>(v6681)) & 0x3f))
  t174 = concat(extract<63:8>(v6681), 0x0)
  t175 = zext<?>(v6716)
  t176 = (v6699 ^ v6690)
  t177 = (v6724 * v6666)
  t178 = (v6731 ^ v6392)
  t179 = (v6735 - v5436)
  t180 = (v6753 - v5621)
  t181 = (v6761 - v6052)
  t182 = (v6777 - v6638)
  t183 = (v6793 + v6785)
  t184 = (v6795 * v6717)
  t185 = (v6803 + v6642)
  t186 = (v6832 ^ v6828)
  t187 = (v6834 * v6828)
  t188 = (v6845 >> 0x3c)
  t189 = (v6854 >> 0x20)
  t190 = (v6856 >> (zext<64>(extract<7:0>(v6847)) & 0x3f))
  t191 = (v6863 ^ v6841)
  t192 = (v6870 * v6828)
  t193 = (v6883 ^ v6881)
  t194 = (v6885 * v6881)
  t195 = (v6896 >> 0x3c)
  t196 = (v6892 >> 0x20)
  t197 = (v6907 >> (zext<64>(extract<7:0>(v6900)) & 0x3f))
  t198 = (v6914 ^ v6898)
  t199 = (v6921 * v6881)
  t200 = (v6928 ^ v6877)
  t201 = (v6939 ^ v6932)
  t202 = (v6950 * v6948)
  t203 = (v6956 + v6952)
  t204 = (v6958 + v6941)
  t205 = (v6966 * v6976)
  t206 = (v7000 - v6983)
  t207 = (v7010 - v6948)
  t208 = (v7012 + v3038)
  t209 = (v6983 + v6948)
  t210 = (v7020 - v7058)
  t211 = (v7002 - v7058)
  t212 = (v7028 + v7058)
  t213 = (v7070 - v7088)
  t214 = (v7078 + v7088)
  t215 = (v7108 + v7100)
  t216 = (v7092 * v6807)
  t217 = (v7110 + v7120)
  t218 = (v7180 | v5118)
  t219 = (v7182 | v5158)
  t220 = concat(0x0, ((v7201 == 0) ? 0x1 : 0x0))
  t221 = zext<?>(v7205)
  t222 = (v7235 | v7118)
  t223 = (v7239 | v7215)
  t224 = (v7259 | v7049)
  t225 = (v7266 | v7206)
  t226 = (v7280 * v7273)
  t227 = concat(extract<63:8>(v7118), 0x1)
  t228 = (v7327 + v7389)
  t229 = (v7397 * v7389)
  t230 = (v7399 + v7327)
  t231 = (v7403 - v7393)
  t232 = (v7393 + v7318)
  t233 = (v7427 + v7419)
  t234 = (v7411 * v7246)
  t235 = (v7429 + v7437)
  t236 = (v7460 * v7273)
  t237 = (v7494 + v7462)
  t238 = (v7496 * v2999)
  t239 = concat(extract<63:8>(v7927), 0x0)
  t240 = (v8063 - v8027)
  t241 = (v8109 - v8079)
  t242 = (v8117 + v8079)
  t243 = (v8125 * v8141)
  t244 = (v8133 + v8143)
  t245 = (v8186 * v7273)
  t246 = (v8241 + v8219)
  t247 = (v8259 + v8251)
  t248 = (v8261 * v5279)
  t249 = (v8277 - v8273)
  t250 = (v8279 - v8275)
  t251 = (v8295 - v8273)
  t252 = (v8297 - v8309)
  t253 = (v8323 + v8321)
  t254 = (v8333 + v8269)
  t255 = (v8287 - v8309)
  t256 = (v8341 + v8309)
  t257 = (v8349 - v8365)
  t258 = (v8357 + v8365)
  t259 = (v8385 + v8377)
  t260 = (v8369 * v8141)
  t261 = (v8387 + v8395)
  t262 = (v8418 + v6735)
  t263 = (v8420 * v8141)
  t264 = (v8434 + v8428)
  t265 = (v8461 * v8463)
  t266 = (v8469 * v8463)
  t267 = (v8471 + v8475)
  t268 = (v8471 - v8479)
  t269 = (v8491 + v8483)
  t270 = (v8483 - v8501)
  t271 = (v8513 + v8505)
  t272 = (v8505 - v8523)
  t273 = (v8527 + v8475)
  t274 = (v8535 * v8141)
  t275 = (v8465 + v8219)
  t276 = (v8547 + v8479)
  t277 = (v8555 + v8501)
  t278 = (v8563 + v8523)
  t279 = (v8571 + v8543)
  t280 = (v8587 + v8579)
  t281 = (v8589 + v7888)
  t282 = extract<63:56>(v2048)
  t283 = extract<55:48>(v2048)
  t284 = extract<47:40>(v2048)
  t285 = extract<39:32>(v2048)
  t286 = extract<31:24>(v2048)
  t287 = extract<23:16>(v2048)
  t288 = extract<15:8>(v2048)
  t289 = extract<63:56>(v2050)
  t290 = extract<55:48>(v2050)
  t291 = extract<47:40>(v2050)
  t292 = extract<39:32>(v2050)
  t293 = extract<31:24>(v2050)
  t294 = extract<23:16>(v2050)
  t295 = extract<15:8>(v2050)
  t296 = extract<63:56>(v2054)
  t297 = extract<55:48>(v2054)
  t298 = extract<47:40>(v2054)
  t299 = extract<39:32>(v2054)
  t300 = extract<31:24>(v2054)
  t301 = extract<23:16>(v2054)
  t302 = extract<15:8>(v2054)
  t303 = extract<63:56>(v2058)
  t304 = extract<55:48>(v2058)
  t305 = extract<47:40>(v2058)
  t306 = extract<39:32>(v2058)
  t307 = extract<31:24>(v2058)
  t308 = extract<23:16>(v2058)
  t309 = extract<15:8>(v2058)
  t310 = extract<63:56>(v2056)
  t311 = extract<55:48>(v2056)
  t312 = extract<47:40>(v2056)
  t313 = extract<39:32>(v2056)
  t314 = extract<31:24>(v2056)
  t315 = extract<23:16>(v2056)
  t316 = extract<15:8>(v2056)
  t317 = extract<63:56>(v2051)
  t318 = extract<55:48>(v2051)
  t319 = extract<47:40>(v2051)
  t320 = extract<39:32>(v2051)
  t321 = extract<31:24>(v2051)
  t322 = extract<23:16>(v2051)
  t323 = extract<15:8>(v2051)
  t324 = extract<63:56>(v2053)
  t325 = extract<55:48>(v2053)
  t326 = extract<47:40>(v2053)
  t327 = extract<39:32>(v2053)
  t328 = extract<31:24>(v2053)
  t329 = extract<23:16>(v2053)
  t330 = extract<15:8>(v2053)
  t331 = extract<63:56>(v2055)
  t332 = extract<55:48>(v2055)
  t333 = extract<47:40>(v2055)
  t334 = extract<39:32>(v2055)
  t335 = extract<31:24>(v2055)
  t336 = extract<23:16>(v2055)
  t337 = extract<15:8>(v2055)
  t338 = extract<63:56>(v2057)
  t339 = extract<55:48>(v2057)
  t340 = extract<47:40>(v2057)
  t341 = extract<39:32>(v2057)
  t342 = extract<31:24>(v2057)
  t343 = extract<23:16>(v2057)
  t344 = extract<15:8>(v2057)
  t345 = extract<63:56>(v2403)
  t346 = extract<55:48>(v2403)
  t347 = extract<47:40>(v2403)
  t348 = extract<39:32>(v2403)
  t349 = extract<31:24>(v2403)
  t350 = extract<23:16>(v2403)
  t351 = extract<15:8>(v2403)
  t352 = extract<63:56>(v2059)
  t353 = extract<55:48>(v2059)
  t354 = extract<47:40>(v2059)
  t355 = extract<39:32>(v2059)
  t356 = extract<31:24>(v2059)
  t357 = extract<23:16>(v2059)
  t358 = extract<15:8>(v2059)
  t359 = extract<63:56>(v2049)
  t360 = extract<55:48>(v2049)
  t361 = extract<47:40>(v2049)
  t362 = extract<39:32>(v2049)
  t363 = extract<31:24>(v2049)
  t364 = extract<23:16>(v2049)
  t365 = extract<15:8>(v2049)
  t366 = extract<63:56>(v2805)
  t367 = extract<55:48>(v2805)
  t368 = extract<47:40>(v2805)
  t369 = extract<39:32>(v2805)
  t370 = extract<31:24>(v2805)
  t371 = extract<23:16>(v2805)
  t372 = extract<15:8>(v2805)
  t373 = extract<63:56>(v2818)
  t374 = extract<55:48>(v2818)
  t375 = extract<47:40>(v2818)
  t376 = extract<39:32>(v2818)
  t377 = extract<31:24>(v2818)
  t378 = extract<23:16>(v2818)
  t379 = extract<15:8>(v2818)
  t380 = extract<63:56>(v2940)
  t381 = extract<55:48>(v2940)
  t382 = extract<47:40>(v2940)
  t383 = extract<39:32>(v2940)
  t384 = extract<31:24>(v2940)
  t385 = extract<23:16>(v2940)
  t386 = extract<15:8>(v2940)
  t387 = extract<63:56>(v2973)
  t388 = extract<55:48>(v2973)
  t389 = extract<47:40>(v2973)
  t390 = extract<39:32>(v2973)
  t391 = extract<31:24>(v2973)
  t392 = extract<23:16>(v2973)
  t393 = extract<15:8>(v2973)
  t394 = extract<63:56>(v2999)
  t395 = extract<55:48>(v2999)
  t396 = extract<47:40>(v2999)
  t397 = extract<39:32>(v2999)
  t398 = extract<31:24>(v2999)
  t399 = extract<23:16>(v2999)
  t400 = extract<15:8>(v2999)
  t401 = extract<63:56>(v3025)
  t402 = extract<55:48>(v3025)
  t403 = extract<47:40>(v3025)
  t404 = extract<39:32>(v3025)
  t405 = extract<31:24>(v3025)
  t406 = extract<23:16>(v3025)
  t407 = extract<15:8>(v3025)
  t408 = extract<63:56>(v3038)
  t409 = extract<55:48>(v3038)
  t410 = extract<47:40>(v3038)
  t411 = extract<39:32>(v3038)
  t412 = extract<31:24>(v3038)
  t413 = extract<23:16>(v3038)
  t414 = extract<15:8>(v3038)
  t415 = extract<63:56>(v3051)
  t416 = extract<55:48>(v3051)
  t417 = extract<47:40>(v3051)
  t418 = extract<39:32>(v3051)
  t419 = extract<31:24>(v3051)
  t420 = extract<23:16>(v3051)
  t421 = extract<15:8>(v3051)
  t422 = extract<63:56>(v3064)
  t423 = extract<55:48>(v3064)
  t424 = extract<47:40>(v3064)
  t425 = extract<39:32>(v3064)
  t426 = extract<31:24>(v3064)
  t427 = extract<23:16>(v3064)
  t428 = extract<15:8>(v3064)
  t429 = extract<31:0>(v3096)
  t430 = (v3100 & 0x7ffffff)
  t431 = extract<31:24>(v3103)
  t432 = extract<23:16>(v3103)
  t433 = extract<15:8>(v3103)
  t434 = (v3118 & 0x7ffffff)
  t435 = (v3129 + 0x18)
  t436 = (v3132 & 0x7ffffff)
  t437 = extract<31:0>(v3193)
  t438 = (v3200 & 0x7ffffff)
  t439 = extract<31:24>(v3203)
  t440 = extract<23:16>(v3203)
  t441 = extract<15:8>(v3203)
  t442 = -(v3121)
  t443 = extract<31:0>((v3233 + v3193))
  t444 = (v3235 & 0x7ffffff)
  t445 = (v3143 - 0x18)
  t446 = (v3235 + extract<31:0>(v3271))
  t447 = extract<31:0>(v3309)
  t448 = -(v3248)
  t449 = (extract<31:0>(v3356) & extract<31:0>(v3233))
  t450 = (v3358 | extract<31:0>(v3340))
  t451 = (v3273 & 0x7ffffff)
  t452 = (extract<31:0>(v3388) & extract<31:0>(v3271))
  t453 = (v3390 + v3316)
  t454 = (v3398 + v3366)
  t455 = extract<63:56>(v3141)
  t456 = extract<55:48>(v3141)
  t457 = extract<47:40>(v3141)
  t458 = extract<39:32>(v3141)
  t459 = extract<31:24>(v3141)
  t460 = extract<23:16>(v3141)
  t461 = extract<15:8>(v3141)
  t462 = extract<31:0>(v3141)
  t463 = (v3519 & 0x7ffffff)
  t464 = (v3530 + 0x18)
  t465 = (v3533 & 0x7ffffff)
  t466 = (v3103 - v3522)
  t467 = extract<31:0>(v3585)
  t468 = (extract<31:0>(v3193) + v3587)
  t469 = (0x7ffffff & v3596)
  t470 = (v3542 - 0x18)
  t471 = (v3596 + extract<31:0>(v3628))
  t472 = (v3203 - v3605)
  t473 = (v3587 & 0x7ffffff)
  t474 = (extract<31:0>(v3704) & extract<31:0>(v3585))
  t475 = (v3706 | extract<31:0>(v3688))
  t476 = (v3630 & 0x7ffffff)
  t477 = (extract<31:0>(v3736) & extract<31:0>(v3628))
  t478 = (v3738 + v3664)
  t479 = (v3746 + v3714)
  t480 = extract<63:56>(v3778)
  t481 = extract<55:48>(v3778)
  t482 = extract<47:40>(v3778)
  t483 = extract<39:32>(v3778)
  t484 = extract<31:24>(v3778)
  t485 = extract<23:16>(v3778)
  t486 = extract<15:8>(v3778)
  t487 = extract<63:56>(v3866)
  t488 = extract<55:48>(v3866)
  t489 = extract<47:40>(v3866)
  t490 = extract<39:32>(v3866)
  t491 = extract<31:24>(v3866)
  t492 = extract<23:16>(v3866)
  t493 = extract<15:8>(v3866)
  t494 = (v4469 - v4350)
  t495 = (extract<31:0>(v4476) + zext<?>(v4485))
  t496 = extract<63:56>(v4530)
  t497 = extract<55:48>(v4530)
  t498 = extract<47:40>(v4530)
  t499 = extract<39:32>(v4530)
  t500 = extract<31:24>(v4530)
  t501 = extract<23:16>(v4530)
  t502 = extract<15:8>(v4530)
  t503 = extract<63:56>(v5118)
  t504 = extract<55:48>(v5118)
  t505 = extract<47:40>(v5118)
  t506 = extract<39:32>(v5118)
  t507 = extract<31:24>(v5118)
  t508 = extract<23:16>(v5118)
  t509 = extract<15:8>(v5118)
  t510 = extract<63:56>(v5158)
  t511 = extract<55:48>(v5158)
  t512 = extract<47:40>(v5158)
  t513 = extract<39:32>(v5158)
  t514 = extract<31:24>(v5158)
  t515 = extract<23:16>(v5158)
  t516 = extract<15:8>(v5158)
  t517 = extract<63:56>(v5256)
  t518 = extract<55:48>(v5256)
  t519 = extract<47:40>(v5256)
  t520 = extract<39:32>(v5256)
  t521 = extract<31:24>(v5256)
  t522 = extract<23:16>(v5256)
  t523 = extract<15:8>(v5256)
  t524 = (extract<31:0>(v5276) & extract<31:0>(v5194))
  t525 = extract<63:56>(v5279)
  t526 = extract<55:48>(v5279)
  t527 = extract<47:40>(v5279)
  t528 = extract<39:32>(v5279)
  t529 = extract<31:24>(v5278)
  t530 = extract<23:16>(v5278)
  t531 = extract<15:8>(v5278)
  t532 = extract<63:56>(v5350)
  t533 = extract<55:48>(v5350)
  t534 = extract<47:40>(v5350)
  t535 = extract<39:32>(v5350)
  t536 = extract<31:24>(v5350)
  t537 = extract<23:16>(v5350)
  t538 = extract<15:8>(v5350)
  t539 = extract<63:56>(v5621)
  t540 = extract<55:48>(v5621)
  t541 = extract<47:40>(v5621)
  t542 = extract<39:32>(v5621)
  t543 = extract<31:24>(v5621)
  t544 = extract<23:16>(v5621)
  t545 = extract<15:8>(v5621)
  t546 = extract<63:56>(v6052)
  t547 = extract<55:48>(v6052)
  t548 = extract<47:40>(v6052)
  t549 = extract<39:32>(v6052)
  t550 = extract<31:24>(v6052)
  t551 = extract<23:16>(v6052)
  t552 = extract<15:8>(v6052)
  t553 = (extract<31:0>(v6664) & 0x1)
  t554 = extract<63:56>(v6735)
  t555 = extract<55:48>(v6735)
  t556 = extract<47:40>(v6735)
  t557 = extract<39:32>(v6735)
  t558 = extract<31:24>(v6735)
  t559 = extract<23:16>(v6735)
  t560 = extract<15:8>(v6735)
  t561 = extract<63:56>(v6809)
  t562 = extract<55:48>(v6809)
  t563 = extract<47:40>(v6809)
  t564 = extract<39:32>(v6809)
  t565 = extract<31:24>(v6809)
  t566 = extract<23:16>(v6809)
  t567 = extract<15:8>(v6809)
  t568 = extract<63:56>(v6976)
  t569 = extract<55:48>(v6976)
  t570 = extract<47:40>(v6976)
  t571 = extract<39:32>(v6976)
  t572 = extract<63:56>(v7124)
  t573 = extract<55:48>(v7124)
  t574 = extract<47:40>(v7124)
  t575 = extract<39:32>(v7124)
  t576 = extract<31:24>(v7124)
  t577 = extract<23:16>(v7124)
  t578 = extract<15:8>(v7124)
  t579 = (extract<31:0>(v7203) & 0x1)
  t580 = extract<63:56>(v7118)
  t581 = extract<55:48>(v7118)
  t582 = extract<47:40>(v7118)
  t583 = extract<39:32>(v7118)
  t584 = extract<31:24>(v6716)
  t585 = extract<23:16>(v6716)
  t586 = extract<15:8>(v6716)
  t587 = extract<63:56>(v7286)
  t588 = extract<55:48>(v7286)
  t589 = extract<47:40>(v7286)
  t590 = extract<39:32>(v7286)
  t591 = extract<31:24>(v7286)
  t592 = extract<23:16>(v7286)
  t593 = extract<15:8>(v7286)
  t594 = extract<63:56>(v7441)
  t595 = extract<55:48>(v7441)
  t596 = extract<47:40>(v7441)
  t597 = extract<39:32>(v7441)
  t598 = extract<31:24>(v7441)
  t599 = extract<23:16>(v7441)
  t600 = extract<15:8>(v7441)
  t601 = extract<63:56>(v7504)
  t602 = extract<55:48>(v7504)
  t603 = extract<47:40>(v7504)
  t604 = extract<39:32>(v7504)
  t605 = extract<31:24>(v7504)
  t606 = extract<23:16>(v7504)
  t607 = extract<15:8>(v7504)
  t608 = extract<63:56>(v7804)
  t609 = extract<55:48>(v7804)
  t610 = extract<47:40>(v7804)
  t611 = extract<39:32>(v7804)
  t612 = extract<31:24>(v7804)
  t613 = extract<23:16>(v7804)
  t614 = extract<15:8>(v7804)
  t615 = extract<63:56>(v7888)
  t616 = extract<55:48>(v7888)
  t617 = extract<47:40>(v7888)
  t618 = extract<39:32>(v7888)
  t619 = extract<31:24>(v7888)
  t620 = extract<23:16>(v7888)
  t621 = extract<15:8>(v7888)
  t622 = extract<63:56>(v7901)
  t623 = extract<55:48>(v7901)
  t624 = extract<47:40>(v7901)
  t625 = extract<39:32>(v7901)
  t626 = extract<31:24>(v7901)
  t627 = extract<23:16>(v7901)
  t628 = extract<15:8>(v7901)
  t629 = extract<63:56>(v7914)
  t630 = extract<55:48>(v7914)
  t631 = extract<47:40>(v7914)
  t632 = extract<39:32>(v7914)
  t633 = extract<31:24>(v7914)
  t634 = extract<23:16>(v7914)
  t635 = extract<15:8>(v7914)
  t636 = extract<63:56>(v7927)
  t637 = extract<55:48>(v7927)
  t638 = extract<47:40>(v7927)
  t639 = extract<39:32>(v7927)
  t640 = extract<31:24>(v7927)
  t641 = extract<23:16>(v7927)
  t642 = extract<15:8>(v7927)
  t643 = extract<63:56>(v7942)
  t644 = extract<55:48>(v7942)
  t645 = extract<47:40>(v7942)
  t646 = extract<39:32>(v7942)
  t647 = extract<31:24>(v7942)
  t648 = extract<23:16>(v7942)
  t649 = extract<15:8>(v7942)
  t650 = extract<63:56>(v8147)
  t651 = extract<55:48>(v8147)
  t652 = extract<47:40>(v8147)
  t653 = extract<39:32>(v8147)
  t654 = extract<31:24>(v8147)
  t655 = extract<23:16>(v8147)
  t656 = extract<15:8>(v8147)
  t657 = extract<63:56>(v8198)
  t658 = extract<55:48>(v8198)
  t659 = extract<47:40>(v8198)
  t660 = extract<39:32>(v8198)
  t661 = extract<31:24>(v8198)
  t662 = extract<23:16>(v8198)
  t663 = extract<15:8>(v8198)
  t664 = extract<63:56>(v8399)
  t665 = extract<55:48>(v8399)
  t666 = extract<47:40>(v8399)
  t667 = extract<39:32>(v8399)
  t668 = extract<31:24>(v8399)
  t669 = extract<23:16>(v8399)
  t670 = extract<15:8>(v8399)
  t671 = extract<63:56>(v8442)
  t672 = extract<55:48>(v8442)
  t673 = extract<47:40>(v8442)
  t674 = extract<39:32>(v8442)
  t675 = extract<31:24>(v8442)
  t676 = extract<23:16>(v8442)
  t677 = extract<15:8>(v8442)
  t678 = extract<7:0>(v8665)
  t679 = (0x2 * extract<7:0>(v8665))
  t680 = (0x3 * extract<7:0>(v8665))
  t681 = (0x4 * extract<7:0>(v8665))
  t682 = (0x5 * extract<7:0>(v8665))
  t683 = (0x6 * extract<7:0>(v8665))
  t684 = (0x7 * extract<7:0>(v8665))
  t685 = (0x8 * extract<7:0>(v8665))
  t686 = (0x9 * extract<7:0>(v8665))
  t687 = (0xa * extract<7:0>(v8665))
  t688 = (0xb * extract<7:0>(v8665))
  t689 = (0xc * extract<7:0>(v8665))
  t690 = (0xd * extract<7:0>(v8665))
  t691 = (0xe * extract<7:0>(v8665))
  t692 = (0xf * extract<7:0>(v8665))
  t693 = (0x10 * extract<7:0>(v8665))
  t694 = (0x11 * extract<7:0>(v8665))
  t695 = (0x12 * extract<7:0>(v8665))
  t696 = (0x13 * extract<7:0>(v8665))
  t697 = (0x14 * extract<7:0>(v8665))
  t698 = (0x15 * extract<7:0>(v8665))
  t699 = (0x16 * extract<7:0>(v8665))
  t700 = (0x17 * extract<7:0>(v8665))
  t701 = (0x18 * extract<7:0>(v8665))
  t702 = (0x19 * extract<7:0>(v8665))
  t703 = (0x1a * extract<7:0>(v8665))
  t704 = (0x1b * extract<7:0>(v8665))
  t705 = (0x1c * extract<7:0>(v8665))
  t706 = (0x1d * extract<7:0>(v8665))
  t707 = (0x1e * extract<7:0>(v8665))
  t708 = (0x1f * extract<7:0>(v8665))
  t709 = (0x20 * extract<7:0>(v8665))
  t710 = (0x21 * extract<7:0>(v8665))
  t711 = (0x22 * extract<7:0>(v8665))
  t712 = (0x23 * extract<7:0>(v8665))
  t713 = (0x24 * extract<7:0>(v8665))
  t714 = (0x25 * extract<7:0>(v8665))
  t715 = (0x26 * extract<7:0>(v8665))
  t716 = (0x27 * extract<7:0>(v8665))
  t717 = (0x28 * extract<7:0>(v8665))
  t718 = (0x29 * extract<7:0>(v8665))
  t719 = (0x2a * extract<7:0>(v8665))
  t720 = (0x2b * extract<7:0>(v8665))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x140f6f390: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x142842f73: mov rbp, rsp
    rbp = v2770;

    // 0x142842f7d: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x142842f88: mov r9, qword ptr [r12 + 8]
    r9 = v2048;

    // 0x142842f94: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x142842fa0: mov rsi, qword ptr [r12 + 0xa8]
    rsi = v2315;

    // 0x142842faf: mov rdx, qword ptr [r12 + 0x198]
    rdx = v2731;

    // 0x142842ff7: mov rcx, r8
    rcx = v2912;

    // 0x14284300a: mov rcx, qword ptr [r12 + 0x50]
    rcx = v2054;

    // 0x142843013: imul rdx, rdi
    rdx = v2932;

    // 0x14284301d: mov rcx, qword ptr [r12 + 0x88]
    rcx = v2058;

    // 0x14284302c: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2390;

    // 0x14284303b: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v2051;

    // 0x142843047: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2406;

    // 0x142843053: mov rcx, qword ptr [r12 + 0xf8]
    rcx = v2053;

    // 0x14284305f: mov rcx, qword ptr [r12 + 0x100]
    rcx = v2055;

    // 0x14284306b: mov rcx, qword ptr [r12 + 0x120]
    rcx = v2057;

    // 0x142843077: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2049;

    // 0x1428430ab: imul r10, r9
    r10 = t1;

    // 0x1428430af: mov eax, r10d
    rax = t2;

    // 0x1428430b2: and eax, edi
    rax = t3;

    // 0x1428430b7: lea edx, [rsi + r10]
    rdx = t4;

    // 0x1428430bb: and edx, edi
    rdx = t5;

    // 0x1428430bd: lea eax, [rsi + r10]
    rax = t6;

    // 0x1428430c1: add eax, 0x18
    rax = t7;

    // 0x1428430c4: mov r9, r10
    r9 = v3096;

    // 0x1428430c7: and eax, edi
    rax = t8;

    // 0x1428430c9: mov r14, rsi
    r14 = v3079;

    // 0x1428430cc: mov r11, rsi
    r11 = v3079;

    // 0x1428430e7: shr r10, 0x1b
    r10 = t9;

    // 0x1428430eb: mov esi, r10d
    rsi = t10;

    // 0x1428430ee: and esi, edi
    rsi = t11;

    // 0x1428430f8: seta r15b
    r15 = t12;

    // 0x1428430fc: lea ebx, [r15 + r10]
    rbx = t13;

    // 0x142843100: add r14d, ebx
    r14 = t13;

    // 0x142843103: mov esi, r14d
    rsi = t13;

    // 0x142843106: and esi, edi
    rsi = t14;

    // 0x14284310e: setb r13b
    r13 = t15;

    // 0x142843112: add r14d, r13d
    r14 = t16;

    // 0x142843115: mov rcx, r14
    rcx = v3274;

    // 0x142843118: shl rcx, 0x1b
    rcx = t17;

    // 0x14284311c: or rax, rcx
    rax = t18;

    // 0x14284311f: mov rcx, r11
    rcx = v3153;

    // 0x142843126: mov r11, r9
    r11 = v3141;

    // 0x142843129: shr r11, 0x36
    r11 = t19;

    // 0x14284312d: add ecx, r11d
    rcx = t20;

    // 0x142843135: seta dl
    rdx = t21;

    // 0x142843140: sete sil
    rsi = t22;

    // 0x142843144: and esi, r15d
    rsi = t23;

    // 0x142843147: or esi, edx
    rsi = t24;

    // 0x142843152: sete dl
    rdx = t25;

    // 0x142843155: and edx, r13d
    rdx = t26;

    // 0x142843158: add edx, ecx
    rdx = t27;

    // 0x14284315a: add edx, esi
    rdx = t28;

    // 0x14284315c: shl rdx, 0x36
    rdx = t29;

    // 0x14284316a: and rax, r14
    rax = t30;

    // 0x14284316d: or rax, rdx
    rax = t31;

    // 0x142843174: sub rcx, rax
    rcx = t32;

    // 0x142843177: mov r13, qword ptr [rbp - 0x10]
    r13 = v2897;

    // 0x14284317b: imul rcx, r13
    rcx = v3441;

    // 0x1428431a1: imul rdx, r13
    rdx = v3476;

    // 0x1428431c1: lea ecx, [rax + r9]
    rcx = t33;

    // 0x1428431c5: and ecx, edi
    rcx = t34;

    // 0x1428431c7: lea ebx, [rax + r9]
    rbx = t35;

    // 0x1428431cb: add ebx, 0x18
    rbx = t36;

    // 0x1428431ce: and ebx, edi
    rbx = t37;

    // 0x1428431d0: mov r15, rax
    r15 = v3506;

    // 0x1428431e1: seta r8b
    r8 = t38;

    // 0x1428431e5: add r15d, r8d
    r15 = t39;

    // 0x1428431e8: add r10d, r15d
    r10 = t40;

    // 0x1428431eb: and edi, r10d
    rdi = t41;

    // 0x1428431f4: setb r9b
    r9 = t42;

    // 0x1428431f8: add r10d, r9d
    r10 = t43;

    // 0x1428431fb: mov rcx, r10
    rcx = v3631;

    // 0x1428431fe: shl rcx, 0x1b
    rcx = t44;

    // 0x142843202: or rbx, rcx
    rbx = t45;

    // 0x142843205: mov rcx, rax
    rcx = v3506;

    // 0x14284320c: add ecx, r11d
    rcx = t46;

    // 0x142843214: seta dl
    rdx = t47;

    // 0x142843220: sete sil
    rsi = t48;

    // 0x142843224: and esi, r8d
    rsi = t49;

    // 0x142843227: or esi, edx
    rsi = t50;

    // 0x142843232: sete dl
    rdx = t51;

    // 0x142843235: and edx, r9d
    rdx = t52;

    // 0x142843238: add edx, ecx
    rdx = t53;

    // 0x14284323a: add edx, esi
    rdx = t54;

    // 0x14284323c: and rbx, r14
    rbx = t55;

    // 0x14284323f: shl rdx, 0x36
    rdx = t56;

    // 0x142843243: or rbx, rdx
    rbx = t57;

    // 0x142843246: mov rax, rbx
    rax = v3778;

    // 0x142843257: mov r15, qword ptr [rbp - 0x48]
    r15 = v3012;

    // 0x142843269: mov rdx, rcx
    rdx = v3802;

    // 0x142843286: sub rcx, rax
    rcx = t58;

    // 0x142843289: imul rcx, r13
    rcx = v3858;

    // 0x1428432ac: mov rax, rdx
    rax = v3817;

    // 0x1428432bd: seta r11b
    r11 = t59;

    // 0x14284334b: mov r11, qword ptr [rbp - 0x18]
    r11 = v2844;

    // 0x142843355: mov r9, rcx
    r9 = v4219;

    // 0x142843369: mov rcx, qword ptr [rbp - 0x88]
    rcx = v2831;

    // 0x142843387: mov r8, rax
    r8 = v4265;

    // 0x142843394: mov rbx, r15
    rbx = v3800;

    // 0x142843397: mov rcx, r15
    rcx = v3800;

    // 0x14284339d: mov rdx, qword ptr [rbp - 0x38]
    rdx = v3051;

    // 0x1428433a1: and rax, rdx
    rax = t60;

    // 0x1428433a4: mov rsi, r15
    rsi = v3800;

    // 0x1428433af: shr rdx, 0x29
    rdx = t61;

    // 0x1428433b7: add rsi, rdx
    rsi = v4317;

    // 0x1428433ba: imul r8, r9
    r8 = v4273;

    // 0x1428433cf: mov r10, qword ptr [rbp - 0x40]
    r10 = v3025;

    // 0x1428433d3: mov r8, r10
    r8 = v4346;

    // 0x1428433d6: and r8, rdi
    r8 = t62;

    // 0x1428433dc: mov rcx, rsi
    rcx = v4321;

    // 0x1428433e7: add rsi, rax
    rsi = v4357;

    // 0x1428433ec: mov r9, rsi
    r9 = v4378;

    // 0x1428433f2: add r9, r9
    r9 = v4396;

    // 0x1428433f5: lea rax, [rsi + r10]
    rax = v4346;

    // 0x1428433f9: mov rdx, rax
    rdx = v4411;

    // 0x1428433fc: sub rax, r9
    rax = v4411;

    // 0x142843402: mov r9, rsi
    r9 = v4378;

    // 0x14284340c: mov rcx, r10
    rcx = v4346;

    // 0x14284340f: shr r10, 0x22
    r10 = t63;

    // 0x14284341a: and rdx, rdi
    rdx = t64;

    // 0x14284341d: shr rcx, 0x23
    rcx = t65;

    // 0x142843424: adc r9d, ecx
    r9 = t66;

    // 0x142843427: and rax, rdi
    rax = t67;

    // 0x14284342d: sbb r9d, esi
    r9 = t66;

    // 0x142843430: shl r9, 0x23
    r9 = t68;

    // 0x142843434: or r9, rax
    r9 = t69;

    // 0x142843445: mov r13, qword ptr [rbp - 0x30]
    r13 = v3506;

    // 0x142843449: mov rdx, r13
    rdx = v4550;

    // 0x14284344c: xor rdx, rax
    rdx = v4548;

    // 0x142843453: mov rcx, rdx
    rcx = v4561;

    // 0x14284345a: mov rsi, rdx
    rsi = v4561;

    // 0x142843467: mov r8, rsi
    r8 = v4590;

    // 0x142843474: mov rdi, r13
    rdi = v4550;

    // 0x142843477: xor rdi, rsi
    rdi = v4599;

    // 0x14284347e: mov rcx, rdi
    rcx = v4610;

    // 0x142843485: mov rdx, rdi
    rdx = v4610;

    // 0x1428434a4: mov rsi, r13
    rsi = v4550;

    // 0x1428434a7: xor rsi, rax
    rsi = v4654;

    // 0x1428434ae: mov rcx, rsi
    rcx = v4665;

    // 0x1428434b5: mov rdi, rsi
    rdi = v4665;

    // 0x1428434d6: mov r9, rax
    r9 = v4714;

    // 0x1428434ea: mov rsi, r13
    rsi = v4550;

    // 0x1428434ed: xor rsi, rax
    rsi = v4734;

    // 0x1428434f4: mov rcx, rsi
    rcx = v4745;

    // 0x1428434fb: mov rdi, rsi
    rdi = v4745;

    // 0x14284354d: mov r8, r13
    r8 = v4550;

    // 0x142843550: xor r8, rdi
    r8 = v4856;

    // 0x142843557: mov rcx, r8
    rcx = v4867;

    // 0x14284355e: mov r9, r8
    r9 = v4867;

    // 0x14284358b: mov r9, rcx
    r9 = v4941;

    // 0x142843598: mov r13, qword ptr [rbp - 0x28]
    r13 = v3141;

    // 0x14284359c: mov r8, r13
    r8 = v4947;

    // 0x14284359f: xor r8, rdi
    r8 = t70;

    // 0x1428435a2: imul r8, rdi
    r8 = t71;

    // 0x1428435a6: mov rcx, r8
    rcx = v4958;

    // 0x1428435a9: shr rcx, 0x3c
    rcx = t72;

    // 0x1428435ad: mov rdx, r8
    rdx = v4958;

    // 0x1428435b0: shr rdx, 0x20
    rdx = t73;

    // 0x1428435b4: shr rdx, cl
    rdx = t74;

    // 0x1428435ba: mov r10, r9
    r10 = v4987;

    // 0x1428435c1: xor rdx, r8
    rdx = t75;

    // 0x1428435c4: imul rdx, rdi
    rdx = t76;

    // 0x1428435d2: mov r8, r13
    r8 = v4947;

    // 0x1428435d5: xor r8, rdi
    r8 = t77;

    // 0x1428435d8: imul r8, rdi
    r8 = t78;

    // 0x1428435dc: mov rcx, r8
    rcx = v5029;

    // 0x1428435df: shr rcx, 0x3c
    rcx = t79;

    // 0x1428435e3: mov rsi, r8
    rsi = v5029;

    // 0x1428435e6: shr rsi, 0x20
    rsi = t80;

    // 0x1428435ea: shr rsi, cl
    rsi = t81;

    // 0x1428435ed: xor rsi, r8
    rsi = t82;

    // 0x1428435f0: imul rsi, rdi
    rsi = t83;

    // 0x1428435f4: xor rsi, rdx
    rsi = t84;

    // 0x142843601: mov r8, r13
    r8 = v4947;

    // 0x142843604: xor r8, rdi
    r8 = t85;

    // 0x142843607: imul r8, rdi
    r8 = t86;

    // 0x14284360b: mov rcx, r8
    rcx = v5087;

    // 0x14284360e: shr rcx, 0x3c
    rcx = t87;

    // 0x142843612: mov r9, r8
    r9 = v5087;

    // 0x142843615: shr r9, 0x20
    r9 = t88;

    // 0x142843619: shr r9, cl
    r9 = t89;

    // 0x142843626: xor rcx, rsi
    rcx = t90;

    // 0x142843629: mov r14, rcx
    r14 = v5118;

    // 0x142843633: xor r9, r8
    r9 = t91;

    // 0x142843636: imul r9, rdi
    r9 = t92;

    // 0x14284363a: xor r9, rdx
    r9 = t93;

    // 0x142843647: xor rcx, r9
    rcx = t94;

    // 0x142843657: or rcx, r14
    rcx = t95;

    // 0x14284365a: sete sil
    rsi = t96;

    // 0x142843668: mov r8, r13
    r8 = v4947;

    // 0x14284366b: xor r8, rdi
    r8 = t97;

    // 0x14284366e: imul r8, rdi
    r8 = t98;

    // 0x142843672: mov rcx, r8
    rcx = v5207;

    // 0x142843675: shr rcx, 0x3c
    rcx = t99;

    // 0x142843679: mov r9, r8
    r9 = v5207;

    // 0x14284367c: shr r9, 0x20
    r9 = t100;

    // 0x142843680: shr r9, cl
    r9 = t101;

    // 0x142843683: xor r9, r8
    r9 = t102;

    // 0x142843686: imul r9, rdi
    r9 = t103;

    // 0x14284368a: xor r9, rdx
    r9 = t104;

    // 0x142843697: xor rcx, r9
    rcx = t105;

    // 0x1428436a6: sete cl
    rcx = t106;

    // 0x1428436a9: and ecx, esi
    rcx = t107;

    // 0x1428436ab: mov r8, rcx
    r8 = v5279;

    // 0x1428436bf: mov rdi, r13
    rdi = v4947;

    // 0x1428436c2: xor rdi, rsi
    rdi = t108;

    // 0x1428436c5: imul rdi, rsi
    rdi = t109;

    // 0x1428436c9: mov rcx, rdi
    rcx = v5310;

    // 0x1428436cc: shr rcx, 0x3c
    rcx = t110;

    // 0x1428436d0: mov r9, rdi
    r9 = v5310;

    // 0x1428436d3: shr r9, 0x20
    r9 = t111;

    // 0x1428436d7: shr r9, cl
    r9 = t112;

    // 0x1428436da: xor r9, rdi
    r9 = t113;

    // 0x1428436dd: imul r9, rsi
    r9 = t114;

    // 0x1428436e1: xor r9, rdx
    r9 = t115;

    // 0x1428436eb: mov rcx, r9
    rcx = v5350;

    // 0x1428436ee: sub rcx, rax
    rcx = v5368;

    // 0x1428436fb: add r13, rcx
    r13 = t116;

    // 0x1428436fe: imul r13, r8
    r13 = t117;

    // 0x14284370f: mov r8, rcx
    r8 = v5392;

    // 0x142843712: mov rdi, rcx
    rdi = v5392;

    // 0x142843715: xor r8, rsi
    r8 = v5394;

    // 0x14284371c: mov rcx, r8
    rcx = v5407;

    // 0x142843723: mov rdx, r8
    rdx = v5407;

    // 0x14284372d: add r13, rax
    r13 = v5388;

    // 0x142843741: mov rsi, rdi
    rsi = v5398;

    // 0x142843744: xor rsi, rax
    rsi = v5455;

    // 0x14284374b: mov rcx, rsi
    rcx = v5466;

    // 0x142843752: mov r8, rsi
    r8 = v5466;

    // 0x14284377d: mov r8, rdi
    r8 = v5398;

    // 0x142843780: xor r8, rsi
    r8 = v5522;

    // 0x142843787: mov rcx, r8
    rcx = v5533;

    // 0x14284378e: mov r9, r8
    r9 = v5533;

    // 0x1428437b2: mov r11, qword ptr [rbp - 0x10]
    r11 = v2897;

    // 0x1428437ca: sub r14, r13
    r14 = t118;

    // 0x1428437cd: imul r14, rsi
    r14 = v5613;

    // 0x1428437d1: or rcx, rax
    rcx = v5515;

    // 0x1428437e1: mov r8, rdi
    r8 = v5398;

    // 0x1428437eb: xor r8, rsi
    r8 = v5634;

    // 0x1428437f2: mov rcx, r8
    rcx = v5656;

    // 0x1428437f9: mov r9, r8
    r9 = v5656;

    // 0x14284382a: mov r8, rcx
    r8 = v5726;

    // 0x14284383e: mov rsi, rdi
    rsi = v5398;

    // 0x142843841: xor rsi, rax
    rsi = v5746;

    // 0x142843848: mov rcx, rsi
    rcx = v5757;

    // 0x14284384f: mov rdi, rsi
    rdi = v5757;

    // 0x14284386a: mov rax, rdi
    rax = v5797;

    // 0x14284386d: sub rax, r13
    rax = t119;

    // 0x142843870: sub rax, r14
    rax = t120;

    // 0x14284387d: add r15, rax
    r15 = t121;

    // 0x14284388a: mov rsi, rbx
    rsi = v4277;

    // 0x14284388d: xor rsi, rdx
    rsi = v5843;

    // 0x142843894: mov rcx, rsi
    rcx = v5854;

    // 0x14284389b: mov rax, rsi
    rax = v5854;

    // 0x1428438af: mov r10, rbx
    r10 = v4277;

    // 0x1428438b2: xor r10, r9
    r10 = v5883;

    // 0x1428438b9: mov rcx, r10
    rcx = v5894;

    // 0x1428438c0: mov r11, r10
    r11 = v5894;

    // 0x1428438e8: mov rdi, rcx
    rdi = v5954;

    // 0x1428438fc: mov rsi, rbx
    rsi = v4277;

    // 0x1428438ff: xor rsi, rdx
    rsi = v5974;

    // 0x142843906: mov rcx, rsi
    rcx = v5985;

    // 0x14284390d: mov r9, rsi
    r9 = v5985;

    // 0x142843935: imul r15, r8
    r15 = v5835;

    // 0x142843939: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v2792;

    // 0x142843940: lea r12, [rcx + r13]
    r12 = t122;

    // 0x14284394b: lea r9, [r14 + r15]
    r9 = t123;

    // 0x142843956: add r12, r9
    r12 = t124;

    // 0x142843959: mov rcx, rdi
    rcx = v5961;

    // 0x14284396f: mov rsi, rbx
    rsi = v4277;

    // 0x142843972: mov r11, rbx
    r11 = v4277;

    // 0x142843975: xor r11, r10
    r11 = v6110;

    // 0x14284397c: mov rcx, r11
    rcx = v6123;

    // 0x142843983: mov rbx, r11
    rbx = v6123;

    // 0x1428439b0: mov rdi, rcx
    rdi = v6197;

    // 0x1428439bd: mov r11, rsi
    r11 = v6112;

    // 0x1428439c0: xor r11, r10
    r11 = v6201;

    // 0x1428439c7: mov rcx, r11
    rcx = v6212;

    // 0x1428439ce: mov rbx, r11
    rbx = v6212;

    // 0x1428439eb: sub rbx, r13
    rbx = t125;

    // 0x1428439ee: sub rbx, r14
    rbx = t126;

    // 0x1428439f1: sub rbx, r15
    rbx = t127;

    // 0x1428439fe: add r15, rbx
    r15 = t128;

    // 0x142843a05: add r9, r13
    r9 = t129;

    // 0x142843a08: add r9, r15
    r9 = v6317;

    // 0x142843a15: mov rsi, qword ptr [rbp - 0x70]
    rsi = v2940;

    // 0x142843a19: mov r11, rsi
    r11 = v6335;

    // 0x142843a1c: xor r11, r10
    r11 = t130;

    // 0x142843a1f: imul r11, r10
    r11 = t131;

    // 0x142843a23: mov rcx, r11
    rcx = v6346;

    // 0x142843a26: shr rcx, 0x3c
    rcx = t132;

    // 0x142843a2a: mov rdx, r11
    rdx = v6346;

    // 0x142843a2d: shr rdx, 0x20
    rdx = t133;

    // 0x142843a31: shr rdx, cl
    rdx = t134;

    // 0x142843a3e: sub r14, r9
    r14 = t135;

    // 0x142843a41: xor rdx, r11
    rdx = t136;

    // 0x142843a44: imul rdx, r10
    rdx = t137;

    // 0x142843a52: mov r11, rsi
    r11 = v6335;

    // 0x142843a55: xor r11, r10
    r11 = t138;

    // 0x142843a58: imul r11, r10
    r11 = t139;

    // 0x142843a5c: mov rcx, r11
    rcx = v6407;

    // 0x142843a5f: shr rcx, 0x3c
    rcx = t140;

    // 0x142843a63: mov r9, r11
    r9 = v6407;

    // 0x142843a66: shr r9, 0x20
    r9 = t141;

    // 0x142843a6a: shr r9, cl
    r9 = t142;

    // 0x142843a6d: xor r9, r11
    r9 = t143;

    // 0x142843a70: imul r9, r10
    r9 = t144;

    // 0x142843a74: xor r9, rdx
    r9 = t145;

    // 0x142843a81: mov r11, rsi
    r11 = v6335;

    // 0x142843a84: xor r11, r10
    r11 = t146;

    // 0x142843a87: imul r11, r10
    r11 = t147;

    // 0x142843a8b: mov rcx, r11
    rcx = v6465;

    // 0x142843a8e: shr rcx, 0x3c
    rcx = t148;

    // 0x142843a92: mov rbx, r11
    rbx = v6465;

    // 0x142843a95: shr rbx, 0x20
    rbx = t149;

    // 0x142843a99: shr rbx, cl
    rbx = t150;

    // 0x142843aa6: xor rcx, r9
    rcx = t151;

    // 0x142843aa9: xor rbx, r11
    rbx = t152;

    // 0x142843aac: imul rbx, r10
    rbx = t153;

    // 0x142843ab0: xor rbx, rdx
    rbx = t154;

    // 0x142843abd: xor r9, rbx
    r9 = t155;

    // 0x142843ac0: or r9, rcx
    r9 = t156;

    // 0x142843acd: mov r11, rsi
    r11 = v6335;

    // 0x142843ad0: xor r11, r10
    r11 = t157;

    // 0x142843ad3: imul r11, r10
    r11 = t158;

    // 0x142843ad7: mov rcx, r11
    rcx = v6548;

    // 0x142843ada: shr rcx, 0x3c
    rcx = t159;

    // 0x142843ade: mov rbx, r11
    rbx = v6548;

    // 0x142843ae1: shr rbx, 0x20
    rbx = t160;

    // 0x142843ae5: shr rbx, cl
    rbx = t161;

    // 0x142843ae8: xor rbx, r11
    rbx = t162;

    // 0x142843aeb: imul rbx, r10
    rbx = t163;

    // 0x142843aef: xor rbx, rdx
    rbx = t164;

    // 0x142843afc: xor rcx, rbx
    rcx = t165;

    // 0x142843aff: add r12, r15
    r12 = v6084;

    // 0x142843b02: mov r8, qword ptr [rbp - 0x58]
    r8 = v4219;

    // 0x142843b09: mov r11, qword ptr [rbp - 0x18]
    r11 = v2844;

    // 0x142843b1a: imul r14, rax
    r14 = v6377;

    // 0x142843b1e: add r12, r14
    r12 = t166;

    // 0x142843b23: or rcx, r9
    rcx = t167;

    // 0x142843b26: sete dil
    rdi = t168;

    // 0x142843b34: xor rsi, r9
    rsi = t169;

    // 0x142843b37: imul rsi, r9
    rsi = t170;

    // 0x142843b3b: mov rcx, rsi
    rcx = v6675;

    // 0x142843b3e: shr rcx, 0x3c
    rcx = t171;

    // 0x142843b42: mov rax, rsi
    rax = v6675;

    // 0x142843b45: mov r10, rsi
    r10 = v6675;

    // 0x142843b48: shr rax, 0x20
    rax = t172;

    // 0x142843b4c: shr rax, cl
    rax = t173;

    // 0x142843b4f: mov cl, byte ptr [rbp - 8]
    rcx = t174;

    // 0x142843b52: mov rsi, qword ptr [rbp - 0x68]
    rsi = v3778;

    // 0x142843b56: mov rbx, qword ptr [rbp - 0x60]
    rbx = v3866;

    // 0x142843b5d: and edi, r8d
    rdi = t175;

    // 0x142843b60: xor rax, r10
    rax = t176;

    // 0x142843b63: imul rax, r9
    rax = t177;

    // 0x142843b67: xor rax, rdx
    rax = t178;

    // 0x142843b6e: sub rax, r13
    rax = t179;

    // 0x142843b71: sub rax, qword ptr [rbp - 0xc8]
    rax = t180;

    // 0x142843b78: sub rax, qword ptr [rbp - 0xc0]
    rax = t181;

    // 0x142843b7f: sub rax, r15
    rax = v6769;

    // 0x142843b82: sub rax, r14
    rax = t182;

    // 0x142843b8f: add rcx, rax
    rcx = t183;

    // 0x142843b92: imul rcx, rdi
    rcx = t184;

    // 0x142843b96: mov r9, rdi
    r9 = v6717;

    // 0x142843b99: add rcx, r12
    rcx = t185;

    // 0x142843baa: mov rdi, qword ptr [rbp - 0x28]
    rdi = v3141;

    // 0x142843bae: mov rdx, rdi
    rdx = v6830;

    // 0x142843bb1: xor rdx, rax
    rdx = t186;

    // 0x142843bb4: imul rdx, rax
    rdx = t187;

    // 0x142843bb8: mov rcx, rdx
    rcx = v6841;

    // 0x142843bbb: shr rcx, 0x3c
    rcx = t188;

    // 0x142843bbf: mov rsi, rdx
    rsi = v6841;

    // 0x142843bc2: shr rsi, 0x20
    rsi = t189;

    // 0x142843bc6: shr rsi, cl
    rsi = t190;

    // 0x142843bc9: xor rsi, rdx
    rsi = t191;

    // 0x142843bcc: imul rsi, rax
    rsi = t192;

    // 0x142843bda: mov rdx, rdi
    rdx = v6830;

    // 0x142843bdd: xor rdx, rax
    rdx = t193;

    // 0x142843be0: imul rdx, rax
    rdx = t194;

    // 0x142843be4: mov rcx, rdx
    rcx = v6892;

    // 0x142843be7: mov rdi, rdx
    rdi = v6892;

    // 0x142843bea: shr rcx, 0x3c
    rcx = t195;

    // 0x142843bee: shr rdx, 0x20
    rdx = t196;

    // 0x142843bf2: shr rdx, cl
    rdx = t197;

    // 0x142843bf5: xor rdx, rdi
    rdx = t198;

    // 0x142843bf8: imul rdx, rax
    rdx = t199;

    // 0x142843bfc: xor rdx, rsi
    rdx = t200;

    // 0x142843c09: xor rcx, rdx
    rcx = t201;

    // 0x142843c0c: mov rsi, qword ptr [rbp - 0x140]
    rsi = v2805;

    // 0x142843c1d: imul rdx, rsi
    rdx = t202;

    // 0x142843c2b: add rax, rdx
    rax = t203;

    // 0x142843c2e: add rax, rcx
    rax = t204;

    // 0x142843c31: mov rcx, qword ptr [rbp - 0x38]
    rcx = v4987;

    // 0x142843c35: or rcx, qword ptr [rbp - 0xb0]
    rcx = v5279;

    // 0x142843c3c: imul rax, rcx
    rax = t205;

    // 0x142843c40: mov r15, rcx
    r15 = v6976;

    // 0x142843c51: sub rcx, rax
    rcx = t206;

    // 0x142843c54: mov rdx, rcx
    rdx = v7002;

    // 0x142843c57: sub rdx, rsi
    rdx = t207;

    // 0x142843c5a: add rdx, qword ptr [rbp - 0x78]
    rdx = t208;

    // 0x142843c5e: add rax, rsi
    rax = t209;

    // 0x142843c61: mov r10, qword ptr [rbp - 0x10]
    r10 = v6243;

    // 0x142843c65: mov rsi, r10
    rsi = v7036;

    // 0x142843c68: mov rdi, qword ptr [rbp - 0xa8]
    rdi = v5593;

    // 0x142843c6f: or rsi, rdi
    rsi = v7040;

    // 0x142843c72: mov r8, qword ptr [rbp - 0xa0]
    r8 = v5726;

    // 0x142843c7c: imul rsi, rcx
    rsi = v7002;

    // 0x142843c80: sub rdx, rsi
    rdx = t210;

    // 0x142843c83: sub rcx, rsi
    rcx = t211;

    // 0x142843c86: add rax, rsi
    rax = t212;

    // 0x142843c89: mov r14, qword ptr [rbp - 0x98]
    r14 = v6625;

    // 0x142843c90: imul rdx, r14
    rdx = v7062;

    // 0x142843c94: sub rcx, rdx
    rcx = t213;

    // 0x142843c97: add rax, rdx
    rax = t214;

    // 0x142843ca4: add rdx, rax
    rdx = t215;

    // 0x142843ca7: mov rbx, r9
    rbx = v6807;

    // 0x142843caa: imul rcx, r9
    rcx = t216;

    // 0x142843cae: add rdx, rcx
    rdx = t217;

    // 0x142843cb5: mov rcx, qword ptr [rbp - 0x108]
    rcx = v4923;

    // 0x142843cc3: mov rdx, qword ptr [rbp - 0x90]
    rdx = v2818;

    // 0x142843cca: mov rsi, qword ptr [rbp - 0x30]
    rsi = v3506;

    // 0x142843cce: sub rdx, rsi
    rdx = v7152;

    // 0x142843cdd: mov r9, qword ptr [rbp - 0xf0]
    r9 = v5256;

    // 0x142843ce4: or r9, qword ptr [rbp - 0xf8]
    r9 = t218;

    // 0x142843ced: or r9, qword ptr [rbp - 0x100]
    r9 = t219;

    // 0x142843cf4: setne cl
    rcx = t220;

    // 0x142843cf7: and ecx, eax
    rcx = t221;

    // 0x142843cf9: mov rax, r10
    rax = v7036;

    // 0x142843cfc: or rax, r14
    rax = v7086;

    // 0x142843d03: mov r10, r14
    r10 = v7086;

    // 0x142843d06: mov r14, rdi
    r14 = v7040;

    // 0x142843d09: mov r12, rdi
    r12 = v7040;

    // 0x142843d0c: or r14, rbx
    r14 = t222;

    // 0x142843d0f: mov r9, rbx
    r9 = v7118;

    // 0x142843d16: or r14, rax
    r14 = t223;

    // 0x142843d19: or r14, r8
    r14 = t224;

    // 0x142843d1c: or r14, rcx
    r14 = t225;

    // 0x142843d1f: mov rax, rdx
    rax = v7156;

    // 0x142843d22: imul rax, r14
    rax = t226;

    // 0x142843d26: add rax, rsi
    rax = v7282;

    // 0x142843d30: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v6179;

    // 0x142843d48: mov rdi, r11
    rdi = v6616;

    // 0x142843d66: setne bl
    rbx = t227;

    // 0x142843d6d: or bl, sil
    rbx = t227;

    // 0x142843d81: mov r8, qword ptr [rbp - 0x148]
    r8 = v2973;

    // 0x142843d88: lea rdx, [rcx + r8]
    rdx = t228;

    // 0x142843d8c: imul rsi, rdx
    rsi = v7391;

    // 0x142843d9a: imul rdx, r8
    rdx = t229;

    // 0x142843d9e: add rdx, rcx
    rdx = t230;

    // 0x142843da1: sub rdx, rsi
    rdx = t231;

    // 0x142843da4: add rsi, rax
    rsi = t232;

    // 0x142843db1: add rax, rsi
    rax = t233;

    // 0x142843db4: imul rdx, r9
    rdx = t234;

    // 0x142843db8: add rax, rdx
    rax = t235;

    // 0x142843dc9: imul rdx, r14
    rdx = t236;

    // 0x142843dcd: mov rcx, r11
    rcx = v6616;

    // 0x142843dd6: mov r10, qword ptr [rbp - 0x20]
    r10 = v3817;

    // 0x142843de9: add rcx, rdx
    rcx = t237;

    // 0x142843dec: imul rcx, qword ptr [rbp - 0x80]
    rcx = t238;

    // 0x142843e11: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v5398;

    // 0x142843e18: mov r8, rdx
    r8 = v7538;

    // 0x142843e1b: xor r8, rdi
    r8 = v7536;

    // 0x142843e22: mov rcx, r8
    rcx = v7549;

    // 0x142843e29: mov rsi, r8
    rsi = v7549;

    // 0x142843e52: xor rdx, rax
    rdx = v7595;

    // 0x142843e59: mov rcx, rdx
    rcx = v7604;

    // 0x142843e60: mov rdi, rdx
    rdi = v7604;

    // 0x142843e8e: mov rax, r10
    rax = v7483;

    // 0x142843e91: add rax, r9
    rax = v7580;

    // 0x142843e9c: sub r9, rax
    r9 = v7580;

    // 0x142843e9f: mov rdx, qword ptr [rbp - 0x48]
    rdx = v3012;

    // 0x142843ea3: add rdx, r9
    rdx = v7695;

    // 0x142843eae: sub r9, rdx
    r9 = v7695;

    // 0x142843eb6: mov r11, qword ptr [rbp - 0x88]
    r11 = v2831;

    // 0x142843ec9: mov rax, r11
    rax = v7738;

    // 0x142843ed6: mov r8, rsi
    r8 = v7662;

    // 0x142843ee9: mov r15, qword ptr [rbp - 0x40]
    r15 = v4530;

    // 0x142843eed: mov r13, qword ptr [rbp - 0x138]
    r13 = v4329;

    // 0x142843f16: mov r10, qword ptr [rbp - 0x150]
    r10 = v2673;

    // 0x142843f1d: mov r15, qword ptr [rbp - 0x68]
    r15 = v6809;

    // 0x142843f24: mov rax, qword ptr [rbp - 0x78]
    rax = v7124;

    // 0x142843f2c: mov rax, qword ptr [rbp - 0x90]
    rax = v7286;

    // 0x142843f37: mov rax, qword ptr [rbp - 0x30]
    rax = v7441;

    // 0x142843f42: seta al
    rax = t239;

    // 0x142843f45: mov rdi, qword ptr [rbp - 0x80]
    rdi = v7504;

    // 0x142843f75: or rsi, rax
    rsi = v7988;

    // 0x142843f86: add rax, r9
    rax = v8013;

    // 0x142843f89: mov r12, qword ptr [rbp - 0xa0]
    r12 = v5726;

    // 0x142843f90: imul rax, r12
    rax = v8017;

    // 0x142843f94: mov rsi, qword ptr [rbp - 0x48]
    rsi = v7705;

    // 0x142843f98: sub rsi, rdx
    rsi = v8031;

    // 0x142843f9e: mov rcx, qword ptr [rbp - 0x10]
    rcx = v6243;

    // 0x142843fa6: sub r9, rcx
    r9 = v7728;

    // 0x142843fa9: add r9, qword ptr [rbp - 0x40]
    r9 = v4530;

    // 0x142843fad: sub r9, rax
    r9 = t240;

    // 0x142843fb0: imul r9, qword ptr [rbp - 0x98]
    r9 = v8071;

    // 0x142843fb8: add rdx, qword ptr [rbp - 0x18]
    rdx = v7521;

    // 0x142843fbc: add rdx, qword ptr [rbp - 0x20]
    rdx = v7680;

    // 0x142843fc0: add rdx, rax
    rdx = v8027;

    // 0x142843fc3: mov rax, rsi
    rax = v8041;

    // 0x142843fc6: sub rax, rcx
    rax = v8107;

    // 0x142843fc9: add rdx, rcx
    rdx = v8099;

    // 0x142843fcc: sub rax, r9
    rax = t241;

    // 0x142843fcf: add rdx, r9
    rdx = t242;

    // 0x142843fd2: mov r13, qword ptr [rbp - 0x60]
    r13 = v7118;

    // 0x142843fd6: imul rax, r13
    rax = t243;

    // 0x142843fda: add rdx, rax
    rdx = t244;

    // 0x142843fe4: mov rcx, qword ptr [rbp - 0x158]
    rcx = v3079;

    // 0x142843ff6: or rax, rcx
    rax = v8168;

    // 0x142843ff9: mov rcx, qword ptr [rbp - 0x160]
    rcx = v3064;

    // 0x142844000: sub rcx, rax
    rcx = v8184;

    // 0x142844003: imul rcx, r14
    rcx = t245;

    // 0x142844007: add rcx, rax
    rcx = v8194;

    // 0x14284401b: mov r9, qword ptr [rbp - 0x168]
    r9 = v2986;

    // 0x142844031: mov rcx, qword ptr [rbp - 0x128]
    rcx = v5350;

    // 0x142844038: add rcx, r9
    rcx = t246;

    // 0x14284403b: sub rcx, rax
    rcx = v8243;

    // 0x142844048: add rdx, rcx
    rdx = t247;

    // 0x14284404b: imul rdx, qword ptr [rbp - 0xb0]
    rdx = t248;

    // 0x142844053: lea rsi, [rax + rdx]
    rsi = v8269;

    // 0x142844057: mov r8, qword ptr [rbp - 0xb8]
    r8 = v2792;

    // 0x142844068: sub rcx, rsi
    rcx = t249;

    // 0x14284406b: sub rcx, r8
    rcx = t250;

    // 0x14284406e: mov rdi, qword ptr [rbp - 0x120]
    rdi = v5797;

    // 0x142844075: sub rdi, rsi
    rdi = t251;

    // 0x142844078: mov rsi, rcx
    rsi = v8287;

    // 0x14284407b: mov rbx, qword ptr [rbp - 0xa8]
    rbx = v5593;

    // 0x142844082: imul rsi, rbx
    rsi = v8305;

    // 0x142844086: sub rdi, rsi
    rdi = t252;

    // 0x142844089: mov r11, rdi
    r11 = v8313;

    // 0x142844096: add rdi, r11
    rdi = t253;

    // 0x142844099: add rax, r8
    rax = v8275;

    // 0x14284409c: add rax, rdx
    rax = t254;

    // 0x14284409f: sub rcx, rsi
    rcx = t255;

    // 0x1428440a2: add rax, rsi
    rax = t256;

    // 0x1428440a5: imul rdi, r12
    rdi = v8325;

    // 0x1428440a9: sub rcx, rdi
    rcx = t257;

    // 0x1428440ac: add rax, rdi
    rax = t258;

    // 0x1428440b9: add rdx, rax
    rdx = t259;

    // 0x1428440bc: imul rcx, r13
    rcx = t260;

    // 0x1428440c0: add rdx, rcx
    rdx = t261;

    // 0x1428440d4: add rax, qword ptr [rbp - 0x70]
    rax = t262;

    // 0x1428440d8: imul rax, r13
    rax = t263;

    // 0x1428440e9: add rcx, rax
    rcx = t264;

    // 0x1428440fd: mov rdx, qword ptr [rbp - 0x58]
    rdx = v6976;

    // 0x142844101: imul rax, rdx
    rax = t265;

    // 0x14284410f: imul rcx, rdx
    rcx = t266;

    // 0x14284411d: lea rsi, [rcx + rdx]
    rsi = t267;

    // 0x142844121: imul rsi, rbx
    rsi = v8477;

    // 0x142844125: sub rcx, rsi
    rcx = t268;

    // 0x142844132: add rdi, rcx
    rdi = t269;

    // 0x142844135: imul rdi, r12
    rdi = v8493;

    // 0x142844139: sub rcx, rdi
    rcx = t270;

    // 0x142844146: add r8, rcx
    r8 = t271;

    // 0x142844149: imul r8, qword ptr [rbp - 0x28]
    r8 = v8515;

    // 0x14284414e: sub rcx, r8
    rcx = t272;

    // 0x142844151: add rcx, rdx
    rcx = t273;

    // 0x142844154: imul rcx, r13
    rcx = t274;

    // 0x142844158: add rax, r9
    rax = t275;

    // 0x14284415b: add rax, rsi
    rax = t276;

    // 0x14284415e: add rax, rdi
    rax = t277;

    // 0x142844161: add rax, r8
    rax = t278;

    // 0x142844164: add rax, rcx
    rax = t279;

    // 0x142844171: add rcx, rax
    rcx = t280;

    // 0x142844174: add rcx, r15
    rcx = t281;

    // 0x142844177: mov r12, r10
    r12 = v7886;

    // 0x142844181: pop rbp
    rbp = v2057;

    // 0x14043a04c: mov rsp, r12
    rsp = v8605;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7901;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7914;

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
    rsi = v7927;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v7942;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v8147;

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
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v8198;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14043a05c: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t282;
    *(uint8_t*)0x7fff001fee4e = t283;
    *(uint8_t*)0x7fff001fee4d = t284;
    *(uint8_t*)0x7fff001fee4c = t285;
    *(uint8_t*)0x7fff001fee4b = t286;
    *(uint8_t*)0x7fff001fee4a = t287;
    *(uint8_t*)0x7fff001fee49 = t288;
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
    *(uint8_t*)0x7fff001fee77 = t289;
    *(uint8_t*)0x7fff001fee76 = t290;
    *(uint8_t*)0x7fff001fee75 = t291;
    *(uint8_t*)0x7fff001fee74 = t292;
    *(uint8_t*)0x7fff001fee73 = t293;
    *(uint8_t*)0x7fff001fee72 = t294;
    *(uint8_t*)0x7fff001fee71 = t295;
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
    *(uint8_t*)0x7fff001fee97 = t296;
    *(uint8_t*)0x7fff001fee96 = t297;
    *(uint8_t*)0x7fff001fee95 = t298;
    *(uint8_t*)0x7fff001fee94 = t299;
    *(uint8_t*)0x7fff001fee93 = t300;
    *(uint8_t*)0x7fff001fee92 = t301;
    *(uint8_t*)0x7fff001fee91 = t302;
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
    *(uint8_t*)0x7fff001feecf = t303;
    *(uint8_t*)0x7fff001feece = t304;
    *(uint8_t*)0x7fff001feecd = t305;
    *(uint8_t*)0x7fff001feecc = t306;
    *(uint8_t*)0x7fff001feecb = t307;
    *(uint8_t*)0x7fff001feeca = t308;
    *(uint8_t*)0x7fff001feec9 = t309;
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
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t310;
    *(uint8_t*)0x7fff001fee26 = t311;
    *(uint8_t*)0x7fff001fee25 = t312;
    *(uint8_t*)0x7fff001fee24 = t313;
    *(uint8_t*)0x7fff001fee23 = t314;
    *(uint8_t*)0x7fff001fee22 = t315;
    *(uint8_t*)0x7fff001fee21 = t316;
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
    *(uint8_t*)0x7fff001fef2f = t317;
    *(uint8_t*)0x7fff001fef2e = t318;
    *(uint8_t*)0x7fff001fef2d = t319;
    *(uint8_t*)0x7fff001fef2c = t320;
    *(uint8_t*)0x7fff001fef2b = t321;
    *(uint8_t*)0x7fff001fef2a = t322;
    *(uint8_t*)0x7fff001fef29 = t323;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t324;
    *(uint8_t*)0x7fff001fef3e = t325;
    *(uint8_t*)0x7fff001fef3d = t326;
    *(uint8_t*)0x7fff001fef3c = t327;
    *(uint8_t*)0x7fff001fef3b = t328;
    *(uint8_t*)0x7fff001fef3a = t329;
    *(uint8_t*)0x7fff001fef39 = t330;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t331;
    *(uint8_t*)0x7fff001fef46 = t332;
    *(uint8_t*)0x7fff001fef45 = t333;
    *(uint8_t*)0x7fff001fef44 = t334;
    *(uint8_t*)0x7fff001fef43 = t335;
    *(uint8_t*)0x7fff001fef42 = t336;
    *(uint8_t*)0x7fff001fef41 = t337;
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
    *(uint8_t*)0x7fff001fef67 = t338;
    *(uint8_t*)0x7fff001fef66 = t339;
    *(uint8_t*)0x7fff001fef65 = t340;
    *(uint8_t*)0x7fff001fef64 = t341;
    *(uint8_t*)0x7fff001fef63 = t342;
    *(uint8_t*)0x7fff001fef62 = t343;
    *(uint8_t*)0x7fff001fef61 = t344;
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
    *(uint8_t*)0x7fff001fef97 = t345;
    *(uint8_t*)0x7fff001fef96 = t346;
    *(uint8_t*)0x7fff001fef95 = t347;
    *(uint8_t*)0x7fff001fef94 = t348;
    *(uint8_t*)0x7fff001fef93 = t349;
    *(uint8_t*)0x7fff001fef92 = t350;
    *(uint8_t*)0x7fff001fef91 = t351;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t352;
    *(uint8_t*)0x7fff001fef9e = t353;
    *(uint8_t*)0x7fff001fef9d = t354;
    *(uint8_t*)0x7fff001fef9c = t355;
    *(uint8_t*)0x7fff001fef9b = t356;
    *(uint8_t*)0x7fff001fef9a = t357;
    *(uint8_t*)0x7fff001fef99 = t358;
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
    *(uint8_t*)0x7fff001fefb7 = t359;
    *(uint8_t*)0x7fff001fefb6 = t360;
    *(uint8_t*)0x7fff001fefb5 = t361;
    *(uint8_t*)0x7fff001fefb4 = t362;
    *(uint8_t*)0x7fff001fefb3 = t363;
    *(uint8_t*)0x7fff001fefb2 = t364;
    *(uint8_t*)0x7fff001fefb1 = t365;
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

    // 0x14047ee83: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x140f6f3a1: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x140f6f3b2: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x142842f72: push rbp
    *(uint8_t*)0x7fff001fee37 = t338;
    *(uint8_t*)0x7fff001fee36 = t339;
    *(uint8_t*)0x7fff001fee35 = t340;
    *(uint8_t*)0x7fff001fee34 = t341;
    *(uint8_t*)0x7fff001fee33 = t342;
    *(uint8_t*)0x7fff001fee32 = t343;
    *(uint8_t*)0x7fff001fee31 = t344;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x142842f81: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = 0x2b;
    *(uint8_t*)0x7fff001fed7e = 0x40;
    *(uint8_t*)0x7fff001fed7d = 0xed;
    *(uint8_t*)0x7fff001fed7c = 0x87;
    *(uint8_t*)0x7fff001fed7b = 0x8d;
    *(uint8_t*)0x7fff001fed7a = 0xb1;
    *(uint8_t*)0x7fff001fed79 = 0x33;
    *(uint64_t*)0x7fff001fed78 = v2792;

    // 0x142842f8d: mov qword ptr [rbp - 0x140], r9
    *(uint8_t*)0x7fff001fecf7 = t366;
    *(uint8_t*)0x7fff001fecf6 = t367;
    *(uint8_t*)0x7fff001fecf5 = t368;
    *(uint8_t*)0x7fff001fecf4 = t369;
    *(uint8_t*)0x7fff001fecf3 = t370;
    *(uint8_t*)0x7fff001fecf2 = t371;
    *(uint8_t*)0x7fff001fecf1 = t372;
    *(uint64_t*)0x7fff001fecf0 = v2805;

    // 0x142842f99: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t373;
    *(uint8_t*)0x7fff001feda6 = t374;
    *(uint8_t*)0x7fff001feda5 = t375;
    *(uint8_t*)0x7fff001feda4 = t376;
    *(uint8_t*)0x7fff001feda3 = t377;
    *(uint8_t*)0x7fff001feda2 = t378;
    *(uint8_t*)0x7fff001feda1 = t379;
    *(uint64_t*)0x7fff001feda0 = v2818;

    // 0x142842fa8: mov qword ptr [rbp - 0x88], rsi
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x7f;
    *(uint8_t*)0x7fff001fedac = 0xff;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x1f;
    *(uint8_t*)0x7fff001feda9 = 0xf0;
    *(uint64_t*)0x7fff001feda8 = v2831;

    // 0x142842fb7: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v2844;

    // 0x142842fd2: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0x7ccefb2eda441027;

    // 0x142842fd5: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x142842fe5: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0x7ccefb2eda441028;

    // 0x142842fec: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v2897;

    // 0x14284300f: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = t380;
    *(uint8_t*)0x7fff001fedc6 = t381;
    *(uint8_t*)0x7fff001fedc5 = t382;
    *(uint8_t*)0x7fff001fedc4 = t383;
    *(uint8_t*)0x7fff001fedc3 = t384;
    *(uint8_t*)0x7fff001fedc2 = t385;
    *(uint8_t*)0x7fff001fedc1 = t386;
    *(uint64_t*)0x7fff001fedc0 = v2940;

    // 0x142843025: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = t387;
    *(uint8_t*)0x7fff001fecee = t388;
    *(uint8_t*)0x7fff001feced = t389;
    *(uint8_t*)0x7fff001fecec = t390;
    *(uint8_t*)0x7fff001feceb = t391;
    *(uint8_t*)0x7fff001fecea = t392;
    *(uint8_t*)0x7fff001fece9 = t393;
    *(uint64_t*)0x7fff001fece8 = v2973;

    // 0x142843034: mov qword ptr [rbp - 0x168], rcx
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x1;
    *(uint8_t*)0x7fff001feccb = 0x40;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x3d;
    *(uint64_t*)0x7fff001fecc8 = v2986;

    // 0x142843043: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t394;
    *(uint8_t*)0x7fff001fedb6 = t395;
    *(uint8_t*)0x7fff001fedb5 = t396;
    *(uint8_t*)0x7fff001fedb4 = t397;
    *(uint8_t*)0x7fff001fedb3 = t398;
    *(uint8_t*)0x7fff001fedb2 = t399;
    *(uint8_t*)0x7fff001fedb1 = t400;
    *(uint64_t*)0x7fff001fedb0 = v2999;

    // 0x14284304f: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v3012;

    // 0x14284305b: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = t401;
    *(uint8_t*)0x7fff001fedf6 = t402;
    *(uint8_t*)0x7fff001fedf5 = t403;
    *(uint8_t*)0x7fff001fedf4 = t404;
    *(uint8_t*)0x7fff001fedf3 = t405;
    *(uint8_t*)0x7fff001fedf2 = t406;
    *(uint8_t*)0x7fff001fedf1 = t407;
    *(uint64_t*)0x7fff001fedf0 = v3025;

    // 0x142843067: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = t408;
    *(uint8_t*)0x7fff001fedbe = t409;
    *(uint8_t*)0x7fff001fedbd = t410;
    *(uint8_t*)0x7fff001fedbc = t411;
    *(uint8_t*)0x7fff001fedbb = t412;
    *(uint8_t*)0x7fff001fedba = t413;
    *(uint8_t*)0x7fff001fedb9 = t414;
    *(uint64_t*)0x7fff001fedb8 = v3038;

    // 0x142843073: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t415;
    *(uint8_t*)0x7fff001fedfe = t416;
    *(uint8_t*)0x7fff001fedfd = t417;
    *(uint8_t*)0x7fff001fedfc = t418;
    *(uint8_t*)0x7fff001fedfb = t419;
    *(uint8_t*)0x7fff001fedfa = t420;
    *(uint8_t*)0x7fff001fedf9 = t421;
    *(uint64_t*)0x7fff001fedf8 = v3051;

    // 0x14284307f: mov qword ptr [rbp - 0x160], rcx
    *(uint8_t*)0x7fff001fecd7 = t422;
    *(uint8_t*)0x7fff001fecd6 = t423;
    *(uint8_t*)0x7fff001fecd5 = t424;
    *(uint8_t*)0x7fff001fecd4 = t425;
    *(uint8_t*)0x7fff001fecd3 = t426;
    *(uint8_t*)0x7fff001fecd2 = t427;
    *(uint8_t*)0x7fff001fecd1 = t428;
    *(uint64_t*)0x7fff001fecd0 = v3064;

    // 0x1428430af: mov eax, r10d
    *(bytes<0>*)<sym> = t429;

    // 0x1428430b2: and eax, edi
    *(bytes<0>*)<sym> = t430;

    // 0x1428430b4: mov dword ptr [rbp - 8], eax
    *(uint8_t*)0x7fff001fee2b = t431;
    *(uint8_t*)0x7fff001fee2a = t432;
    *(uint8_t*)0x7fff001fee29 = t433;
    *(uint32_t*)0x7fff001fee28 = v3103;

    // 0x1428430b7: lea edx, [rsi + r10]
    *(bytes<0>*)<sym> = t429;

    // 0x1428430bb: and edx, edi
    *(bytes<0>*)<sym> = t434;

    // 0x1428430bd: lea eax, [rsi + r10]
    *(bytes<0>*)<sym> = t429;

    // 0x1428430c1: add eax, 0x18
    *(bytes<0>*)<sym> = t435;

    // 0x1428430c7: and eax, edi
    *(bytes<0>*)<sym> = t436;

    // 0x1428430cf: mov qword ptr [rbp - 0x158], rsi
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v3079;

    // 0x1428430da: mov qword ptr [rbp - 0x150], r12
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x7f;
    *(uint8_t*)0x7fff001fece4 = 0xff;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x1f;
    *(uint8_t*)0x7fff001fece1 = 0xee;
    *(uint64_t*)0x7fff001fece0 = v2673;

    // 0x1428430eb: mov esi, r10d
    *(bytes<0>*)<sym> = t437;

    // 0x1428430ee: and esi, edi
    *(bytes<0>*)<sym> = t438;

    // 0x1428430f0: mov dword ptr [rbp - 0x20], esi
    *(uint8_t*)0x7fff001fee13 = t439;
    *(uint8_t*)0x7fff001fee12 = t440;
    *(uint8_t*)0x7fff001fee11 = t441;
    *(uint32_t*)0x7fff001fee10 = v3203;

    // 0x1428430f6: cmp ecx, edx
    *(bytes<0>*)<sym> = t442;

    // 0x1428430fc: lea ebx, [r15 + r10]
    *(bytes<0>*)<sym> = t443;

    // 0x142843106: and esi, edi
    *(bytes<0>*)<sym> = t444;

    // 0x14284310b: cmp eax, 0x18
    *(bytes<0>*)<sym> = t445;

    // 0x142843112: add r14d, r13d
    *(bytes<0>*)<sym> = t446;

    // 0x14284312d: add ecx, r11d
    *(bytes<0>*)<sym> = t447;

    // 0x142843132: cmp r12d, esi
    *(bytes<0>*)<sym> = t448;

    // 0x14284313a: test ebx, 0x7ffffff
    *(bytes<0>*)<sym> = t444;

    // 0x142843144: and esi, r15d
    *(bytes<0>*)<sym> = t449;

    // 0x142843147: or esi, edx
    *(bytes<0>*)<sym> = t450;

    // 0x14284314b: test r14d, 0x7ffffff
    *(bytes<0>*)<sym> = t451;

    // 0x142843155: and edx, r13d
    *(bytes<0>*)<sym> = t452;

    // 0x142843158: add edx, ecx
    *(bytes<0>*)<sym> = t453;

    // 0x14284315a: add edx, esi
    *(bytes<0>*)<sym> = t454;

    // 0x1428431bd: mov qword ptr [rbp - 0x28], r9
    *(uint8_t*)0x7fff001fee0f = t455;
    *(uint8_t*)0x7fff001fee0e = t456;
    *(uint8_t*)0x7fff001fee0d = t457;
    *(uint8_t*)0x7fff001fee0c = t458;
    *(uint8_t*)0x7fff001fee0b = t459;
    *(uint8_t*)0x7fff001fee0a = t460;
    *(uint8_t*)0x7fff001fee09 = t461;
    *(uint64_t*)0x7fff001fee08 = v3141;

    // 0x1428431c1: lea ecx, [rax + r9]
    *(bytes<0>*)<sym> = t462;

    // 0x1428431c5: and ecx, edi
    *(bytes<0>*)<sym> = t463;

    // 0x1428431c7: lea ebx, [rax + r9]
    *(bytes<0>*)<sym> = t462;

    // 0x1428431cb: add ebx, 0x18
    *(bytes<0>*)<sym> = t464;

    // 0x1428431ce: and ebx, edi
    *(bytes<0>*)<sym> = t465;

    // 0x1428431d3: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v3506;

    // 0x1428431de: cmp dword ptr [rbp - 8], ecx
    *(bytes<0>*)<sym> = t466;

    // 0x1428431e5: add r15d, r8d
    *(bytes<0>*)<sym> = t467;

    // 0x1428431e8: add r10d, r15d
    *(bytes<0>*)<sym> = t468;

    // 0x1428431eb: and edi, r10d
    *(bytes<0>*)<sym> = t469;

    // 0x1428431f1: cmp ebx, 0x18
    *(bytes<0>*)<sym> = t470;

    // 0x1428431f8: add r10d, r9d
    *(bytes<0>*)<sym> = t471;

    // 0x14284320c: add ecx, r11d
    *(bytes<0>*)<sym> = t447;

    // 0x142843211: cmp dword ptr [rbp - 0x20], edi
    *(bytes<0>*)<sym> = t472;

    // 0x142843219: test r15d, 0x7ffffff
    *(bytes<0>*)<sym> = t473;

    // 0x142843224: and esi, r8d
    *(bytes<0>*)<sym> = t474;

    // 0x142843227: or esi, edx
    *(bytes<0>*)<sym> = t475;

    // 0x14284322b: test r10d, 0x7ffffff
    *(bytes<0>*)<sym> = t476;

    // 0x142843235: and edx, r9d
    *(bytes<0>*)<sym> = t477;

    // 0x142843238: add edx, ecx
    *(bytes<0>*)<sym> = t478;

    // 0x14284323a: add edx, esi
    *(bytes<0>*)<sym> = t479;

    // 0x142843249: mov qword ptr [rbp - 0x68], rbx
    *(uint8_t*)0x7fff001fedcf = t480;
    *(uint8_t*)0x7fff001fedce = t481;
    *(uint8_t*)0x7fff001fedcd = t482;
    *(uint8_t*)0x7fff001fedcc = t483;
    *(uint8_t*)0x7fff001fedcb = t484;
    *(uint8_t*)0x7fff001fedca = t485;
    *(uint8_t*)0x7fff001fedc9 = t486;
    *(uint64_t*)0x7fff001fedc8 = v3778;

    // 0x14284328d: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = t487;
    *(uint8_t*)0x7fff001fedd6 = t488;
    *(uint8_t*)0x7fff001fedd5 = t489;
    *(uint8_t*)0x7fff001fedd4 = t490;
    *(uint8_t*)0x7fff001fedd3 = t491;
    *(uint8_t*)0x7fff001fedd2 = t492;
    *(uint8_t*)0x7fff001fedd1 = t493;
    *(uint64_t*)0x7fff001fedd0 = v3866;

    // 0x1428432af: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v3817;

    // 0x1428432ba: cmp cl, r8b
    *(bytes<0>*)<sym> = 0x0;

    // 0x1428432c4: cmp bl, r8b
    *(bytes<0>*)<sym> = 0x0;

    // 0x1428432f7: cmp r14b, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x142843301: test r9b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x14284330f: cmp dl, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x14284331a: test dil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x14284334f: cmp r11, rax
    *(bytes<0>*)<sym> = 0x1ae337845aa1a874;

    // 0x142843358: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v4219;

    // 0x1428433be: mov qword ptr [rbp - 0x138], r8
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x2;
    *(uint64_t*)0x7fff001fecf8 = v4329;

    // 0x142843421: cmp rdx, r8
    *(bytes<0>*)<sym> = t494;

    // 0x142843424: adc r9d, ecx
    *(bytes<0>*)<sym> = t495;

    // 0x14284342a: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x142843437: mov qword ptr [rbp - 0x40], r9
    *(uint8_t*)0x7fff001fedf7 = t496;
    *(uint8_t*)0x7fff001fedf6 = t497;
    *(uint8_t*)0x7fff001fedf5 = t498;
    *(uint8_t*)0x7fff001fedf4 = t499;
    *(uint8_t*)0x7fff001fedf3 = t500;
    *(uint8_t*)0x7fff001fedf2 = t501;
    *(uint8_t*)0x7fff001fedf1 = t502;
    *(uint64_t*)0x7fff001fedf0 = v4530;

    // 0x1428434d9: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = 0x6d;
    *(uint8_t*)0x7fff001fed26 = 0x39;
    *(uint8_t*)0x7fff001fed25 = 0xd3;
    *(uint8_t*)0x7fff001fed24 = 0x72;
    *(uint8_t*)0x7fff001fed23 = 0x3c;
    *(uint8_t*)0x7fff001fed22 = 0x24;
    *(uint8_t*)0x7fff001fed21 = 0x25;
    *(uint64_t*)0x7fff001fed20 = v4714;

    // 0x14284351c: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = 0xe5;
    *(uint8_t*)0x7fff001fed1e = 0x34;
    *(uint8_t*)0x7fff001fed1d = 0xa2;
    *(uint8_t*)0x7fff001fed1c = 0x65;
    *(uint8_t*)0x7fff001fed1b = 0xcb;
    *(uint8_t*)0x7fff001fed1a = 0xb8;
    *(uint8_t*)0x7fff001fed19 = 0x34;
    *(uint64_t*)0x7fff001fed18 = v4794;

    // 0x142843526: mov qword ptr [rbp - 0x130], r8
    *(uint8_t*)0x7fff001fed07 = 0xd6;
    *(uint8_t*)0x7fff001fed06 = 0x58;
    *(uint8_t*)0x7fff001fed05 = 0xac;
    *(uint8_t*)0x7fff001fed04 = 0xbb;
    *(uint8_t*)0x7fff001fed03 = 0x15;
    *(uint8_t*)0x7fff001fed02 = 0x19;
    *(uint8_t*)0x7fff001fed01 = 0x94;
    *(uint64_t*)0x7fff001fed00 = v4812;

    // 0x142843581: mov qword ptr [rbp - 0x108], rdx
    *(uint8_t*)0x7fff001fed2f = 0x31;
    *(uint8_t*)0x7fff001fed2e = 0x8d;
    *(uint8_t*)0x7fff001fed2d = 0x3a;
    *(uint8_t*)0x7fff001fed2c = 0xc3;
    *(uint8_t*)0x7fff001fed2b = 0xc7;
    *(uint8_t*)0x7fff001fed2a = 0x9;
    *(uint8_t*)0x7fff001fed29 = 0x8c;
    *(uint64_t*)0x7fff001fed28 = v4923;

    // 0x1428435bd: mov qword ptr [rbp - 0x38], r9
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v4987;

    // 0x14284362c: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = t503;
    *(uint8_t*)0x7fff001fed3e = t504;
    *(uint8_t*)0x7fff001fed3d = t505;
    *(uint8_t*)0x7fff001fed3c = t506;
    *(uint8_t*)0x7fff001fed3b = t507;
    *(uint8_t*)0x7fff001fed3a = t508;
    *(uint8_t*)0x7fff001fed39 = t509;
    *(uint64_t*)0x7fff001fed38 = v5118;

    // 0x14284364a: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = t510;
    *(uint8_t*)0x7fff001fed36 = t511;
    *(uint8_t*)0x7fff001fed35 = t512;
    *(uint8_t*)0x7fff001fed34 = t513;
    *(uint8_t*)0x7fff001fed33 = t514;
    *(uint8_t*)0x7fff001fed32 = t515;
    *(uint8_t*)0x7fff001fed31 = t516;
    *(uint64_t*)0x7fff001fed30 = v5158;

    // 0x14284369a: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = t517;
    *(uint8_t*)0x7fff001fed46 = t518;
    *(uint8_t*)0x7fff001fed45 = t519;
    *(uint8_t*)0x7fff001fed44 = t520;
    *(uint8_t*)0x7fff001fed43 = t521;
    *(uint8_t*)0x7fff001fed42 = t522;
    *(uint8_t*)0x7fff001fed41 = t523;
    *(uint64_t*)0x7fff001fed40 = v5256;

    // 0x1428436a9: and ecx, esi
    *(bytes<0>*)<sym> = t524;

    // 0x1428436ae: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = t525;
    *(uint8_t*)0x7fff001fed86 = t526;
    *(uint8_t*)0x7fff001fed85 = t527;
    *(uint8_t*)0x7fff001fed84 = t528;
    *(uint8_t*)0x7fff001fed83 = t529;
    *(uint8_t*)0x7fff001fed82 = t530;
    *(uint8_t*)0x7fff001fed81 = t531;
    *(uint64_t*)0x7fff001fed80 = v5279;

    // 0x1428436e4: mov qword ptr [rbp - 0x128], r9
    *(uint8_t*)0x7fff001fed0f = t532;
    *(uint8_t*)0x7fff001fed0e = t533;
    *(uint8_t*)0x7fff001fed0d = t534;
    *(uint8_t*)0x7fff001fed0c = t535;
    *(uint8_t*)0x7fff001fed0b = t536;
    *(uint8_t*)0x7fff001fed0a = t537;
    *(uint8_t*)0x7fff001fed09 = t538;
    *(uint64_t*)0x7fff001fed08 = v5350;

    // 0x1428437b9: mov qword ptr [rbp - 0xa8], rsi
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v5593;

    // 0x1428437e4: mov qword ptr [rbp - 0xe8], rdi
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v5398;

    // 0x14284381a: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14284382d: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v5726;

    // 0x142843863: mov qword ptr [rbp - 0x120], rdi
    *(uint8_t*)0x7fff001fed17 = 0xb5;
    *(uint8_t*)0x7fff001fed16 = 0x9f;
    *(uint8_t*)0x7fff001fed15 = 0xa2;
    *(uint8_t*)0x7fff001fed14 = 0x81;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x44;
    *(uint8_t*)0x7fff001fed11 = 0xac;
    *(uint64_t*)0x7fff001fed10 = v5797;

    // 0x1428438eb: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = 0x7d;
    *(uint8_t*)0x7fff001fed5e = 0x9d;
    *(uint8_t*)0x7fff001fed5d = 0x27;
    *(uint8_t*)0x7fff001fed5c = 0xec;
    *(uint8_t*)0x7fff001fed5b = 0xb5;
    *(uint8_t*)0x7fff001fed5a = 0x47;
    *(uint8_t*)0x7fff001fed59 = 0xff;
    *(uint64_t*)0x7fff001fed58 = v5954;

    // 0x14284392e: mov qword ptr [rbp - 0xe0], rdx
    *(uint8_t*)0x7fff001fed57 = 0xbe;
    *(uint8_t*)0x7fff001fed56 = 0x8e;
    *(uint8_t*)0x7fff001fed55 = 0x9f;
    *(uint8_t*)0x7fff001fed54 = 0x33;
    *(uint8_t*)0x7fff001fed53 = 0xdb;
    *(uint8_t*)0x7fff001fed52 = 0x1f;
    *(uint8_t*)0x7fff001fed51 = 0x3;
    *(uint64_t*)0x7fff001fed50 = v6034;

    // 0x142843944: mov qword ptr [rbp - 0xc8], r14
    *(uint8_t*)0x7fff001fed6f = t539;
    *(uint8_t*)0x7fff001fed6e = t540;
    *(uint8_t*)0x7fff001fed6d = t541;
    *(uint8_t*)0x7fff001fed6c = t542;
    *(uint8_t*)0x7fff001fed6b = t543;
    *(uint8_t*)0x7fff001fed6a = t544;
    *(uint8_t*)0x7fff001fed69 = t545;
    *(uint64_t*)0x7fff001fed68 = v5621;

    // 0x14284394f: mov qword ptr [rbp - 0xc0], r15
    *(uint8_t*)0x7fff001fed77 = t546;
    *(uint8_t*)0x7fff001fed76 = t547;
    *(uint8_t*)0x7fff001fed75 = t548;
    *(uint8_t*)0x7fff001fed74 = t549;
    *(uint8_t*)0x7fff001fed73 = t550;
    *(uint8_t*)0x7fff001fed72 = t551;
    *(uint8_t*)0x7fff001fed71 = t552;
    *(uint64_t*)0x7fff001fed70 = v6052;

    // 0x1428439a6: mov qword ptr [rbp - 0xd0], rdi
    *(uint8_t*)0x7fff001fed67 = 0xde;
    *(uint8_t*)0x7fff001fed66 = 0xbf;
    *(uint8_t*)0x7fff001fed65 = 0x60;
    *(uint8_t*)0x7fff001fed64 = 0x97;
    *(uint8_t*)0x7fff001fed63 = 0x98;
    *(uint8_t*)0x7fff001fed62 = 0x4a;
    *(uint8_t*)0x7fff001fed61 = 0xf7;
    *(uint64_t*)0x7fff001fed60 = v6179;

    // 0x1428439dd: mov qword ptr [rbp - 0x10], rdi
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6243;

    // 0x142843b13: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v6625;

    // 0x142843b5a: mov byte ptr [rbx + rsi], cl
    *(uint8_t*)0x7fff001fede0 = 0x0;

    // 0x142843b5d: and edi, r8d
    *(bytes<0>*)<sym> = t553;

    // 0x142843b6a: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t554;
    *(uint8_t*)0x7fff001fedc6 = t555;
    *(uint8_t*)0x7fff001fedc5 = t556;
    *(uint8_t*)0x7fff001fedc4 = t557;
    *(uint8_t*)0x7fff001fedc3 = t558;
    *(uint8_t*)0x7fff001fedc2 = t559;
    *(uint8_t*)0x7fff001fedc1 = t560;
    *(uint64_t*)0x7fff001fedc0 = v6735;

    // 0x142843b9c: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = t561;
    *(uint8_t*)0x7fff001fedce = t562;
    *(uint8_t*)0x7fff001fedcd = t563;
    *(uint8_t*)0x7fff001fedcc = t564;
    *(uint8_t*)0x7fff001fedcb = t565;
    *(uint8_t*)0x7fff001fedca = t566;
    *(uint8_t*)0x7fff001fedc9 = t567;
    *(uint64_t*)0x7fff001fedc8 = v6809;

    // 0x142843c43: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = t568;
    *(uint8_t*)0x7fff001fedde = t569;
    *(uint8_t*)0x7fff001feddd = t570;
    *(uint8_t*)0x7fff001feddc = t571;
    *(uint8_t*)0x7fff001feddb = t529;
    *(uint8_t*)0x7fff001fedda = t530;
    *(uint8_t*)0x7fff001fedd9 = t531;
    *(uint64_t*)0x7fff001fedd8 = v6976;

    // 0x142843cb1: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = t572;
    *(uint8_t*)0x7fff001fedbe = t573;
    *(uint8_t*)0x7fff001fedbd = t574;
    *(uint8_t*)0x7fff001fedbc = t575;
    *(uint8_t*)0x7fff001fedbb = t576;
    *(uint8_t*)0x7fff001fedba = t577;
    *(uint8_t*)0x7fff001fedb9 = t578;
    *(uint64_t*)0x7fff001fedb8 = v7124;

    // 0x142843cf7: and ecx, eax
    *(bytes<0>*)<sym> = t579;

    // 0x142843cff: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v7215;

    // 0x142843d12: mov qword ptr [rbp - 0x60], rbx
    *(uint8_t*)0x7fff001fedd7 = t580;
    *(uint8_t*)0x7fff001fedd6 = t581;
    *(uint8_t*)0x7fff001fedd5 = t582;
    *(uint8_t*)0x7fff001fedd4 = t583;
    *(uint8_t*)0x7fff001fedd3 = t584;
    *(uint8_t*)0x7fff001fedd2 = t585;
    *(uint8_t*)0x7fff001fedd1 = t586;
    *(uint64_t*)0x7fff001fedd0 = v7118;

    // 0x142843d29: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t587;
    *(uint8_t*)0x7fff001feda6 = t588;
    *(uint8_t*)0x7fff001feda5 = t589;
    *(uint8_t*)0x7fff001feda4 = t590;
    *(uint8_t*)0x7fff001feda3 = t591;
    *(uint8_t*)0x7fff001feda2 = t592;
    *(uint8_t*)0x7fff001feda1 = t593;
    *(uint64_t*)0x7fff001feda0 = v7286;

    // 0x142843dbb: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t594;
    *(uint8_t*)0x7fff001fee06 = t595;
    *(uint8_t*)0x7fff001fee05 = t596;
    *(uint8_t*)0x7fff001fee04 = t597;
    *(uint8_t*)0x7fff001fee03 = t598;
    *(uint8_t*)0x7fff001fee02 = t599;
    *(uint8_t*)0x7fff001fee01 = t600;
    *(uint64_t*)0x7fff001fee00 = v7441;

    // 0x142843df1: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t601;
    *(uint8_t*)0x7fff001fedb6 = t602;
    *(uint8_t*)0x7fff001fedb5 = t603;
    *(uint8_t*)0x7fff001fedb4 = t604;
    *(uint8_t*)0x7fff001fedb3 = t605;
    *(uint8_t*)0x7fff001fedb2 = t606;
    *(uint8_t*)0x7fff001fedb1 = t607;
    *(uint64_t*)0x7fff001fedb0 = v7504;

    // 0x142843e03: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v7521;

    // 0x142843e98: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v7680;

    // 0x142843ea6: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v7705;

    // 0x142843edf: cmp ebx, r12d
    *(bytes<0>*)<sym> = 0xffffffb2;

    // 0x142843ef4: mov qword ptr [r13 + rbx], r15
    *(uint8_t*)0x7fff001ff00f = t608;
    *(uint8_t*)0x7fff001ff00e = t609;
    *(uint8_t*)0x7fff001ff00d = t610;
    *(uint8_t*)0x7fff001ff00c = t611;
    *(uint8_t*)0x7fff001ff00b = t612;
    *(uint8_t*)0x7fff001ff00a = t613;
    *(uint8_t*)0x7fff001ff009 = t614;
    *(uint64_t*)0x7fff001ff008 = v7804;

    // 0x142843f13: cmp r10d, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x142843f21: mov qword ptr [r10], r15
    *(uint8_t*)0x7fff001fee47 = t615;
    *(uint8_t*)0x7fff001fee46 = t616;
    *(uint8_t*)0x7fff001fee45 = t617;
    *(uint8_t*)0x7fff001fee44 = t618;
    *(uint8_t*)0x7fff001fee43 = t619;
    *(uint8_t*)0x7fff001fee42 = t620;
    *(uint8_t*)0x7fff001fee41 = t621;
    *(uint64_t*)0x7fff001fee40 = v7888;

    // 0x142843f28: mov qword ptr [r10 + 8], rax
    *(uint8_t*)0x7fff001fee4f = t622;
    *(uint8_t*)0x7fff001fee4e = t623;
    *(uint8_t*)0x7fff001fee4d = t624;
    *(uint8_t*)0x7fff001fee4c = t625;
    *(uint8_t*)0x7fff001fee4b = t626;
    *(uint8_t*)0x7fff001fee4a = t627;
    *(uint8_t*)0x7fff001fee49 = t628;
    *(uint64_t*)0x7fff001fee48 = v7901;

    // 0x142843f33: mov qword ptr [r10 + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t629;
    *(uint8_t*)0x7fff001fee76 = t630;
    *(uint8_t*)0x7fff001fee75 = t631;
    *(uint8_t*)0x7fff001fee74 = t632;
    *(uint8_t*)0x7fff001fee73 = t633;
    *(uint8_t*)0x7fff001fee72 = t634;
    *(uint8_t*)0x7fff001fee71 = t635;
    *(uint64_t*)0x7fff001fee70 = v7914;

    // 0x142843f3b: mov qword ptr [r10 + 0x88], rax
    *(uint8_t*)0x7fff001feecf = t636;
    *(uint8_t*)0x7fff001feece = t637;
    *(uint8_t*)0x7fff001feecd = t638;
    *(uint8_t*)0x7fff001feecc = t639;
    *(uint8_t*)0x7fff001feecb = t640;
    *(uint8_t*)0x7fff001feeca = t641;
    *(uint8_t*)0x7fff001feec9 = t642;
    *(uint64_t*)0x7fff001feec8 = v7927;

    // 0x142843f49: mov qword ptr [r10 + 0xe8], rdi
    *(uint8_t*)0x7fff001fef2f = t643;
    *(uint8_t*)0x7fff001fef2e = t644;
    *(uint8_t*)0x7fff001fef2d = t645;
    *(uint8_t*)0x7fff001fef2c = t646;
    *(uint8_t*)0x7fff001fef2b = t647;
    *(uint8_t*)0x7fff001fef2a = t648;
    *(uint8_t*)0x7fff001fef29 = t649;
    *(uint64_t*)0x7fff001fef28 = v7942;

    // 0x142843f50: test r8d, 0xfffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x142843fdd: mov qword ptr [r10 + 0xf0], rdx
    *(uint8_t*)0x7fff001fef37 = t650;
    *(uint8_t*)0x7fff001fef36 = t651;
    *(uint8_t*)0x7fff001fef35 = t652;
    *(uint8_t*)0x7fff001fef34 = t653;
    *(uint8_t*)0x7fff001fef33 = t654;
    *(uint8_t*)0x7fff001fef32 = t655;
    *(uint8_t*)0x7fff001fef31 = t656;
    *(uint64_t*)0x7fff001fef30 = v8147;

    // 0x14284400a: mov qword ptr [r10 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t657;
    *(uint8_t*)0x7fff001fefb6 = t658;
    *(uint8_t*)0x7fff001fefb5 = t659;
    *(uint8_t*)0x7fff001fefb4 = t660;
    *(uint8_t*)0x7fff001fefb3 = t661;
    *(uint8_t*)0x7fff001fefb2 = t662;
    *(uint8_t*)0x7fff001fefb1 = t663;
    *(uint64_t*)0x7fff001fefb0 = v8198;

    // 0x1428440c3: mov qword ptr [r10 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = t664;
    *(uint8_t*)0x7fff001fefde = t665;
    *(uint8_t*)0x7fff001fefdd = t666;
    *(uint8_t*)0x7fff001fefdc = t667;
    *(uint8_t*)0x7fff001fefdb = t668;
    *(uint8_t*)0x7fff001fefda = t669;
    *(uint8_t*)0x7fff001fefd9 = t670;
    *(uint64_t*)0x7fff001fefd8 = v8399;

    // 0x1428440ec: mov qword ptr [r10 + 0x1a0], rcx
    *(uint8_t*)0x7fff001fefe7 = t671;
    *(uint8_t*)0x7fff001fefe6 = t672;
    *(uint8_t*)0x7fff001fefe5 = t673;
    *(uint8_t*)0x7fff001fefe4 = t674;
    *(uint8_t*)0x7fff001fefe3 = t675;
    *(uint8_t*)0x7fff001fefe2 = t676;
    *(uint8_t*)0x7fff001fefe1 = t677;
    *(uint64_t*)0x7fff001fefe0 = v8442;

    // 0x14043a04f: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x43;
    *(uint8_t*)0x7fff001fee39 = 0xa0;
    *(uint64_t*)0x7fff001fee38 = 0x14043a054;

    // 0x14043a05c: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x43;
    *(uint8_t*)0x7fff001feff9 = 0xa0;
    *(uint64_t*)0x7fff001feff8 = 0x14043a060;

    // 0x0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t678;
    *(uint8_t*)0x0 = t678;

    // 0x2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t679;
    *(uint8_t*)0x0 = t679;

    // 0x4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t680;
    *(uint8_t*)0x0 = t680;

    // 0x6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t681;
    *(uint8_t*)0x0 = t681;

    // 0x8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t682;
    *(uint8_t*)0x0 = t682;

    // 0xa: add byte ptr [rax], al
    *(uint8_t*)0x0 = t683;
    *(uint8_t*)0x0 = t683;

    // 0xc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t684;
    *(uint8_t*)0x0 = t684;

    // 0xe: add byte ptr [rax], al
    *(uint8_t*)0x0 = t685;
    *(uint8_t*)0x0 = t685;

    // 0x10: add byte ptr [rax], al
    *(uint8_t*)0x0 = t686;
    *(uint8_t*)0x0 = t686;

    // 0x12: add byte ptr [rax], al
    *(uint8_t*)0x0 = t687;
    *(uint8_t*)0x0 = t687;

    // 0x14: add byte ptr [rax], al
    *(uint8_t*)0x0 = t688;
    *(uint8_t*)0x0 = t688;

    // 0x16: add byte ptr [rax], al
    *(uint8_t*)0x0 = t689;
    *(uint8_t*)0x0 = t689;

    // 0x18: add byte ptr [rax], al
    *(uint8_t*)0x0 = t690;
    *(uint8_t*)0x0 = t690;

    // 0x1a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t691;
    *(uint8_t*)0x0 = t691;

    // 0x1c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t692;
    *(uint8_t*)0x0 = t692;

    // 0x1e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t693;
    *(uint8_t*)0x0 = t693;

    // 0x20: add byte ptr [rax], al
    *(uint8_t*)0x0 = t694;
    *(uint8_t*)0x0 = t694;

    // 0x22: add byte ptr [rax], al
    *(uint8_t*)0x0 = t695;
    *(uint8_t*)0x0 = t695;

    // 0x24: add byte ptr [rax], al
    *(uint8_t*)0x0 = t696;
    *(uint8_t*)0x0 = t696;

    // 0x26: add byte ptr [rax], al
    *(uint8_t*)0x0 = t697;
    *(uint8_t*)0x0 = t697;

    // 0x28: add byte ptr [rax], al
    *(uint8_t*)0x0 = t698;
    *(uint8_t*)0x0 = t698;

    // 0x2a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t699;
    *(uint8_t*)0x0 = t699;

    // 0x2c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t700;
    *(uint8_t*)0x0 = t700;

    // 0x2e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t701;
    *(uint8_t*)0x0 = t701;

    // 0x30: add byte ptr [rax], al
    *(uint8_t*)0x0 = t702;
    *(uint8_t*)0x0 = t702;

    // 0x32: add byte ptr [rax], al
    *(uint8_t*)0x0 = t703;
    *(uint8_t*)0x0 = t703;

    // 0x34: add byte ptr [rax], al
    *(uint8_t*)0x0 = t704;
    *(uint8_t*)0x0 = t704;

    // 0x36: add byte ptr [rax], al
    *(uint8_t*)0x0 = t705;
    *(uint8_t*)0x0 = t705;

    // 0x38: add byte ptr [rax], al
    *(uint8_t*)0x0 = t706;
    *(uint8_t*)0x0 = t706;

    // 0x3a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t707;
    *(uint8_t*)0x0 = t707;

    // 0x3c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t708;
    *(uint8_t*)0x0 = t708;

    // 0x3e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t709;
    *(uint8_t*)0x0 = t709;

    // 0x40: add byte ptr [rax], al
    *(uint8_t*)0x0 = t710;
    *(uint8_t*)0x0 = t710;

    // 0x42: add byte ptr [rax], al
    *(uint8_t*)0x0 = t711;
    *(uint8_t*)0x0 = t711;

    // 0x44: add byte ptr [rax], al
    *(uint8_t*)0x0 = t712;
    *(uint8_t*)0x0 = t712;

    // 0x46: add byte ptr [rax], al
    *(uint8_t*)0x0 = t713;
    *(uint8_t*)0x0 = t713;

    // 0x48: add byte ptr [rax], al
    *(uint8_t*)0x0 = t714;
    *(uint8_t*)0x0 = t714;

    // 0x4a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t715;
    *(uint8_t*)0x0 = t715;

    // 0x4c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t716;
    *(uint8_t*)0x0 = t716;

    // 0x4e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t717;
    *(uint8_t*)0x0 = t717;

    // 0x50: add byte ptr [rax], al
    *(uint8_t*)0x0 = t718;
    *(uint8_t*)0x0 = t718;

    // 0x52: add byte ptr [rax], al
    *(uint8_t*)0x0 = t719;
    *(uint8_t*)0x0 = t719;

    // 0x54: add byte ptr [rax], al
    *(uint8_t*)0x0 = t720;
    *(uint8_t*)0x0 = t720;
```
