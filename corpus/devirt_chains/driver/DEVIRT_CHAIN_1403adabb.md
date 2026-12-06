# Devirtualized pseudocode — chain driver_1403adabb

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403adabb` |
| seed | `0x12fa1a14b9cbdad6` |
| insns_emulated | `4000` |
| expected_insns | `1564` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x646302e3161e6ece` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1454 |
| raw mem_writes | 6172 |
| stmts after lifting | 7626 |
| constant-only writes before fold | 6513 |
| constant-only writes after fold  | 6513 |
| byte-stores coalesced | 139 |
| stmts killed by DCE | 5820 |
| CSE duplicate RHS avoided | 23 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.18 |

## Final register state (meta.final_regs)

```
   rax = 0x646302e3161e5c42
   rcx = 0x0
   rdx = 0x1d0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x646302e3161e6ed0
```

## CSE common sub-expressions

```
    t1 = (v2939 * v2049)
    t2 = (v3200 * v2995)
    t3 = zext<?>(v3222)
    t4 = zext<?>(v3225)
    t5 = zext<?>(v3233)
    t6 = zext<?>(v3236)
    t7 = (v3244 >> 0x1b)
    t8 = zext<?>(v3253)
    t9 = zext<?>(v3256)
   t10 = zext<?>(v3283)
   t11 = (v3284 << 0x1b)
   t12 = (v3237 | v3305)
   t13 = zext<?>(v3319)
   t14 = (v3218 >> 0x36)
   t15 = zext<?>(v3334)
   t16 = (v3390 << 0x36)
   t17 = (v3312 & v3173)
   t18 = (v3405 | v3398)
   t19 = (v3421 ^ v3419)
   t20 = (v3425 * v3419)
   t21 = (v3436 >> 0x3c)
   t22 = (v3445 >> 0x20)
   t23 = (v3447 >> (zext<64>(extract<7:0>(v3438)) & 0x3f))
   t24 = (v3454 ^ v3432)
   t25 = (v3461 * v3419)
   t26 = (v3474 ^ v3472)
   t27 = (v3476 * v3472)
   t28 = (v3487 >> 0x3c)
   t29 = (v3496 >> 0x20)
   t30 = (v3498 >> (zext<64>(extract<7:0>(v3489)) & 0x3f))
   t31 = (v3505 ^ v3483)
   t32 = (v3512 * v3472)
   t33 = (v3468 ^ v3519)
   t34 = (v3532 ^ v3530)
   t35 = (v3545 * v3530)
   t36 = (v3556 >> 0x3c)
   t37 = (v3565 >> 0x20)
   t38 = (v3567 >> (zext<64>(extract<7:0>(v3558)) & 0x3f))
   t39 = (v3581 ^ v3523)
   t40 = (v3574 ^ v3552)
   t41 = (v3590 * v3530)
   t42 = (v3597 ^ v3519)
   t43 = (v3423 ^ v3619)
   t44 = (v3621 * v3619)
   t45 = (v3632 >> 0x3c)
   t46 = (v3641 >> 0x20)
   t47 = (v3643 >> (zext<64>(extract<7:0>(v3634)) & 0x3f))
   t48 = (v3657 ^ v3601)
   t49 = (v3650 ^ v3628)
   t50 = (v3668 * v3619)
   t51 = (v3675 ^ v3519)
   t52 = (v3686 ^ v3679)
   t53 = concat(0x0, ((v3693 == 1) ? 0x1 : 0x0))
   t54 = (v3666 | v3583)
   t55 = concat(0x0, ((v3722 == 1) ? 0x1 : 0x0))
   t56 = zext<?>(v3737)
   t57 = (v3769 - v3771)
   t58 = (v3794 + v3773)
   t59 = (v3802 * v3745)
   t60 = (v3810 - v3771)
   t61 = (v3794 + v3812)
   t62 = (v3831 - v3804)
   t63 = (v3760 + v3771)
   t64 = (v3847 + v3804)
   t65 = (v3855 + v3865)
   t66 = (v3210 * v3745)
   t67 = (v3883 - v3877)
   t68 = (v3877 + v3182)
   t69 = (v5167 * v4071)
   t70 = (v5180 - v5174)
   t71 = (v5220 - v5202)
   t72 = (v5222 + v5230)
   t73 = (v5174 + v5847)
   t74 = concat(extract<63:8>(v5849), 0x0)
   t75 = (v6708 * v3738)
   t76 = (v6722 - v6730)
   t77 = (v6740 - v6716)
   t78 = (v6748 + v6756)
   t79 = (v6730 + v3008)
   t80 = (v6782 + v6716)
   t81 = (v6790 + v6798)
   t82 = (v7253 ^ v7249)
   t83 = (v7255 * v7249)
   t84 = (v7266 >> 0x3c)
   t85 = (v7275 >> 0x20)
   t86 = (v7277 >> (zext<64>(extract<7:0>(v7268)) & 0x3f))
   t87 = (v7284 ^ v7262)
   t88 = (v7316 * v7249)
   t89 = (v7329 ^ v7327)
   t90 = (v7331 * v7327)
   t91 = (v7342 >> 0x3c)
   t92 = (v7351 >> 0x20)
   t93 = (v7353 >> (zext<64>(extract<7:0>(v7344)) & 0x3f))
   t94 = (v7360 ^ v7338)
   t95 = (v7367 * v7327)
   t96 = (v7323 ^ v7374)
   t97 = (v7387 ^ v7385)
   t98 = (v7389 * v7385)
   t99 = (v7400 >> 0x3c)
  t100 = (v7409 >> 0x20)
  t101 = (v7411 >> (zext<64>(extract<7:0>(v7402)) & 0x3f))
  t102 = (v7425 ^ v7378)
  t103 = (v7418 ^ v7396)
  t104 = (v7434 * v7385)
  t105 = (v7441 ^ v7374)
  t106 = (v7454 ^ v7452)
  t107 = (v7456 * v7452)
  t108 = (v7467 >> 0x3c)
  t109 = (v7476 >> 0x20)
  t110 = (v7478 >> (zext<64>(extract<7:0>(v7469)) & 0x3f))
  t111 = (v7492 ^ v7445)
  t112 = (v7485 ^ v7463)
  t113 = (v7512 * v7452)
  t114 = (v7519 ^ v7374)
  t115 = (v7561 ^ v7523)
  t116 = concat(0x0, ((v7575 == 1) ? 0x1 : 0x0))
  t117 = concat(0x0, ((v8394 == 1) ? 0x1 : 0x0))
  t118 = zext<?>(v8398)
  t119 = zext<?>(v8428)
  t120 = zext<?>(v8436)
  t121 = (v8466 ^ v8464)
  t122 = (v8468 * v8464)
  t123 = (v8479 >> 0x3c)
  t124 = (v8488 >> 0x20)
  t125 = (v8490 >> (zext<64>(extract<7:0>(v8481)) & 0x3f))
  t126 = zext<?>(v8511)
  t127 = (v8497 ^ v8475)
  t128 = (v8519 * v8464)
  t129 = (v8526 ^ v3519)
  t130 = (v8676 * v8674)
  t131 = (v8656 * v8693)
  t132 = (v8699 + v8579)
  t133 = (v8701 + v8695)
  t134 = (v8709 * v3738)
  t135 = (v8695 - v8717)
  t136 = (v8740 + v8732)
  t137 = (v8732 + v9058)
  t138 = (v9076 - v8763)
  t139 = (v9092 + v9084)
  t140 = (v9102 + v2792)
  t141 = (v9104 + v8717)
  t142 = (v9112 + v8763)
  t143 = (v9120 + v9145)
  t144 = concat(extract<63:8>(v8717), ((v9222 == 0) ? 0x1 : 0x0))
  t145 = concat(extract<63:8>(v8717), 0x0)
  t146 = (v9311 * v9178)
  t147 = (v9324 - v9318)
  t148 = (v9347 + v9318)
  t149 = (v9473 * v9463)
  t150 = (v9515 * v9463)
  t151 = (v9559 * v9309)
  t152 = (v9575 - v9593)
  t153 = (v9605 + v9613)
  t154 = (v9632 | v3688)
  t155 = concat(0x0, ((v9639 == 0) ? 0x1 : 0x0))
  t156 = zext<?>(v9680)
  t157 = (v9681 | v9340)
  t158 = (v9695 * v9688)
  t159 = (v9701 + v9697)
  t160 = (v9703 * v2831)
  t161 = (v9728 * v9730)
  t162 = (v9736 * v9730)
  t163 = (v9744 * v9742)
  t164 = (v9746 + v9732)
  t165 = (v9738 * v9726)
  t166 = (v9762 * v9730)
  t167 = (v9730 * v9742)
  t168 = (v9764 + v9758)
  t169 = (v9768 + v9758)
  t170 = (v9772 * v9309)
  t171 = (v9750 + v9788)
  t172 = (v9780 - v9788)
  t173 = (v9808 + v9792)
  t174 = (v9831 | v9309)
  t175 = (v9846 | v9678)
  t176 = zext<?>(v9874)
  t177 = zext<?>(v9896)
  t178 = (v9903 * v9678)
  t179 = (v9928 * v9678)
  t180 = (v10064 * v9853)
  t181 = (v10070 + v10066)
  t182 = (v10072 * v3021)
  t183 = (v10343 + v2995)
  t184 = (v10430 * v10019)
  t185 = (v10438 - v10446)
  t186 = (v10466 + v10458)
  t187 = (v10476 + v10450)
  t188 = (v10503 + v8572)
  t189 = zext<?>(v10519)
  t190 = zext<?>(v10522)
  t191 = zext<?>(v10533)
  t192 = zext<?>(v10567)
  t193 = zext<?>(v10572)
  t194 = zext<?>(v10583)
  t195 = zext<?>(v10604)
  t196 = (v10511 >> 0x20)
  t197 = zext<?>(v10627)
  t198 = zext<?>(v10638)
  t199 = zext<?>(v10647)
  t200 = zext<?>(v10652)
  t201 = zext<?>(v10663)
  t202 = zext<?>(v10684)
  t203 = (v10791 + v2969)
  t204 = (v10801 + v10803)
  t205 = (v10805 * v10019)
  t206 = (v10803 - v10813)
  t207 = (v10825 + v10817)
  t208 = (v10817 - v10835)
  t209 = (v10849 + v10847)
  t210 = (v10813 + v10793)
  t211 = (v10863 + v10835)
  t212 = (v10879 + v9155)
  t213 = (v10895 + v10887)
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
  t298 = extract<63:56>(v2805)
  t299 = extract<55:48>(v2805)
  t300 = extract<47:40>(v2805)
  t301 = extract<39:32>(v2805)
  t302 = extract<31:24>(v2805)
  t303 = extract<23:16>(v2805)
  t304 = extract<15:8>(v2805)
  t305 = extract<63:56>(v2818)
  t306 = extract<55:48>(v2818)
  t307 = extract<47:40>(v2818)
  t308 = extract<39:32>(v2818)
  t309 = extract<31:24>(v2818)
  t310 = extract<23:16>(v2818)
  t311 = extract<15:8>(v2818)
  t312 = extract<63:56>(v2844)
  t313 = extract<55:48>(v2844)
  t314 = extract<47:40>(v2844)
  t315 = extract<39:32>(v2844)
  t316 = extract<31:24>(v2844)
  t317 = extract<23:16>(v2844)
  t318 = extract<15:8>(v2844)
  t319 = extract<63:56>(v2941)
  t320 = extract<55:48>(v2941)
  t321 = extract<47:40>(v2941)
  t322 = extract<39:32>(v2941)
  t323 = extract<31:24>(v2941)
  t324 = extract<23:16>(v2941)
  t325 = extract<15:8>(v2941)
  t326 = extract<63:56>(v2982)
  t327 = extract<55:48>(v2982)
  t328 = extract<47:40>(v2982)
  t329 = extract<39:32>(v2982)
  t330 = extract<31:24>(v2982)
  t331 = extract<23:16>(v2982)
  t332 = extract<15:8>(v2982)
  t333 = extract<63:56>(v2995)
  t334 = extract<55:48>(v2995)
  t335 = extract<47:40>(v2995)
  t336 = extract<39:32>(v2995)
  t337 = extract<31:24>(v2995)
  t338 = extract<23:16>(v2995)
  t339 = extract<15:8>(v2995)
  t340 = extract<63:56>(v3008)
  t341 = extract<55:48>(v3008)
  t342 = extract<47:40>(v3008)
  t343 = extract<39:32>(v3008)
  t344 = extract<31:24>(v3008)
  t345 = extract<23:16>(v3008)
  t346 = extract<15:8>(v3008)
  t347 = extract<63:56>(v3021)
  t348 = extract<55:48>(v3021)
  t349 = extract<47:40>(v3021)
  t350 = extract<39:32>(v3021)
  t351 = extract<31:24>(v3021)
  t352 = extract<23:16>(v3021)
  t353 = extract<15:8>(v3021)
  t354 = extract<31:0>(v3218)
  t355 = (v3222 & 0x7ffffff)
  t356 = (v3233 & 0x7ffffff)
  t357 = extract<31:0>(v3246)
  t358 = (v3253 & 0x7ffffff)
  t359 = (v3283 & 0x7ffffff)
  t360 = extract<31:0>(v3327)
  t361 = extract<63:56>(v3423)
  t362 = extract<55:48>(v3423)
  t363 = extract<47:40>(v3423)
  t364 = extract<39:32>(v3423)
  t365 = extract<31:24>(v3423)
  t366 = extract<23:16>(v3423)
  t367 = extract<15:8>(v3423)
  t368 = extract<63:56>(v3519)
  t369 = extract<55:48>(v3519)
  t370 = extract<47:40>(v3519)
  t371 = extract<39:32>(v3519)
  t372 = extract<31:24>(v3519)
  t373 = extract<23:16>(v3519)
  t374 = extract<15:8>(v3519)
  t375 = extract<63:56>(v3688)
  t376 = extract<55:48>(v3688)
  t377 = extract<47:40>(v3688)
  t378 = extract<39:32>(v3688)
  t379 = extract<31:24>(v3688)
  t380 = extract<23:16>(v3688)
  t381 = extract<15:8>(v3688)
  t382 = extract<63:56>(v3717)
  t383 = extract<55:48>(v3717)
  t384 = extract<47:40>(v3717)
  t385 = extract<39:32>(v3717)
  t386 = extract<31:24>(v3717)
  t387 = extract<23:16>(v3717)
  t388 = extract<15:8>(v3717)
  t389 = (extract<31:0>(v3708) & extract<31:0>(v3735))
  t390 = extract<63:56>(v3738)
  t391 = extract<55:48>(v3738)
  t392 = extract<47:40>(v3738)
  t393 = extract<39:32>(v3738)
  t394 = extract<31:24>(v3737)
  t395 = extract<23:16>(v3737)
  t396 = extract<15:8>(v3737)
  t397 = extract<63:56>(v3773)
  t398 = extract<55:48>(v3773)
  t399 = extract<47:40>(v3773)
  t400 = extract<39:32>(v3773)
  t401 = extract<31:24>(v3773)
  t402 = extract<23:16>(v3773)
  t403 = extract<15:8>(v3773)
  t404 = extract<63:56>(v3812)
  t405 = extract<55:48>(v3812)
  t406 = extract<47:40>(v3812)
  t407 = extract<39:32>(v3812)
  t408 = extract<31:24>(v3812)
  t409 = extract<23:16>(v3812)
  t410 = extract<15:8>(v3812)
  t411 = extract<63:56>(v5232)
  t412 = extract<55:48>(v5232)
  t413 = extract<47:40>(v5232)
  t414 = extract<39:32>(v5232)
  t415 = extract<31:24>(v5232)
  t416 = extract<23:16>(v5232)
  t417 = extract<15:8>(v5232)
  t418 = extract<63:56>(v6802)
  t419 = extract<55:48>(v6802)
  t420 = extract<47:40>(v6802)
  t421 = extract<39:32>(v6802)
  t422 = extract<31:24>(v6802)
  t423 = extract<23:16>(v6802)
  t424 = extract<15:8>(v6802)
  t425 = extract<63:56>(v7494)
  t426 = extract<55:48>(v7494)
  t427 = extract<47:40>(v7494)
  t428 = extract<39:32>(v7494)
  t429 = extract<31:24>(v7494)
  t430 = extract<23:16>(v7494)
  t431 = extract<15:8>(v7494)
  t432 = extract<63:56>(v7570)
  t433 = extract<55:48>(v7570)
  t434 = extract<47:40>(v7570)
  t435 = extract<39:32>(v7570)
  t436 = extract<31:24>(v7570)
  t437 = extract<23:16>(v7570)
  t438 = extract<15:8>(v7570)
  t439 = extract<63:56>((v7494 | v7427))
  t440 = extract<55:48>((v7494 | v7427))
  t441 = extract<47:40>((v7494 | v7427))
  t442 = extract<39:32>((v7494 | v7427))
  t443 = extract<31:24>((v7494 | v7427))
  t444 = extract<23:16>((v7494 | v7427))
  t445 = extract<15:8>((v7494 | v7427))
  t446 = (v7494 | v7427)
  t447 = (extract<31:0>(v7588) & extract<31:0>(v8396))
  t448 = (v8398 | 0x1)
  t449 = (v8428 | 0x1)
  t450 = (0x1 & v8436)
  t451 = extract<63:56>(v8572)
  t452 = extract<55:48>(v8572)
  t453 = extract<47:40>(v8572)
  t454 = extract<39:32>(v8572)
  t455 = extract<31:24>(v8572)
  t456 = extract<23:16>(v8572)
  t457 = extract<15:8>(v8572)
  t458 = extract<63:56>(v8656)
  t459 = extract<55:48>(v8656)
  t460 = extract<47:40>(v8656)
  t461 = extract<39:32>(v8656)
  t462 = extract<31:24>(v8511)
  t463 = extract<23:16>(v8511)
  t464 = extract<15:8>(v8511)
  t465 = extract<63:56>(v8678)
  t466 = extract<55:48>(v8678)
  t467 = extract<47:40>(v8678)
  t468 = extract<39:32>(v8678)
  t469 = extract<31:24>(v8678)
  t470 = extract<23:16>(v8678)
  t471 = extract<15:8>(v8678)
  t472 = extract<63:56>(v9155)
  t473 = extract<55:48>(v9155)
  t474 = extract<47:40>(v9155)
  t475 = extract<39:32>(v9155)
  t476 = extract<31:24>(v9155)
  t477 = extract<23:16>(v9155)
  t478 = extract<15:8>(v9155)
  t479 = extract<63:56>(((v7494 | v7427) | v9206))
  t480 = extract<55:48>(((v7494 | v7427) | v9206))
  t481 = extract<47:40>(((v7494 | v7427) | v9206))
  t482 = extract<39:32>(((v7494 | v7427) | v9206))
  t483 = extract<31:24>(((v7494 | v7427) | v9206))
  t484 = extract<23:16>(((v7494 | v7427) | v9206))
  t485 = extract<15:8>(((v7494 | v7427) | v9206))
  t486 = ((v7494 | v7427) | v9206)
  t487 = extract<63:56>(v9359)
  t488 = extract<55:48>(v9359)
  t489 = extract<47:40>(v9359)
  t490 = extract<39:32>(v9359)
  t491 = extract<31:24>(v9359)
  t492 = extract<23:16>(v9359)
  t493 = extract<15:8>(v9359)
  t494 = extract<63:56>(v9617)
  t495 = extract<55:48>(v9617)
  t496 = extract<47:40>(v9617)
  t497 = extract<39:32>(v9617)
  t498 = extract<31:24>(v9617)
  t499 = extract<23:16>(v9617)
  t500 = extract<15:8>(v9617)
  t501 = (extract<31:0>(v9676) & v8511)
  t502 = extract<63:56>(v9711)
  t503 = extract<55:48>(v9711)
  t504 = extract<47:40>(v9711)
  t505 = extract<39:32>(v9711)
  t506 = extract<31:24>(v9711)
  t507 = extract<23:16>(v9711)
  t508 = extract<15:8>(v9711)
  t509 = extract<63:56>(v9812)
  t510 = extract<55:48>(v9812)
  t511 = extract<47:40>(v9812)
  t512 = extract<39:32>(v9812)
  t513 = extract<31:24>(v9812)
  t514 = extract<23:16>(v9812)
  t515 = extract<15:8>(v9812)
  t516 = (0x6ffe5f75 * v8511)
  t517 = (0x432988c4 * v8511)
  t518 = extract<63:56>(v9911)
  t519 = extract<55:48>(v9911)
  t520 = extract<47:40>(v9911)
  t521 = extract<39:32>(v9911)
  t522 = extract<31:24>(v9911)
  t523 = extract<23:16>(v9911)
  t524 = extract<15:8>(v9911)
  t525 = extract<63:56>(v9936)
  t526 = extract<55:48>(v9936)
  t527 = extract<47:40>(v9936)
  t528 = extract<39:32>(v9936)
  t529 = extract<31:24>(v9936)
  t530 = extract<23:16>(v9936)
  t531 = extract<15:8>(v9936)
  t532 = extract<63:56>(v10080)
  t533 = extract<55:48>(v10080)
  t534 = extract<47:40>(v10080)
  t535 = extract<39:32>(v10080)
  t536 = extract<31:24>(v10080)
  t537 = extract<23:16>(v10080)
  t538 = extract<15:8>(v10080)
  t539 = extract<63:56>(v10480)
  t540 = extract<55:48>(v10480)
  t541 = extract<47:40>(v10480)
  t542 = extract<39:32>(v10480)
  t543 = extract<31:24>(v10480)
  t544 = extract<23:16>(v10480)
  t545 = extract<15:8>(v10480)
  t546 = extract<31:0>(v10511)
  t547 = (v10519 - v9874)
  t548 = (v10522 + 0x51e37332)
  t549 = (v10533 * v3737)
  t550 = (v10567 + v9874)
  t551 = (0x5ad97e72 - v10572)
  t552 = (v10572 + 0xae1c8cce)
  t553 = extract<31:24>(v10604)
  t554 = extract<23:16>(v10604)
  t555 = extract<15:8>(v10604)
  t556 = (extract<31:0>(v10620) - v9896)
  t557 = (v10627 + 0x1c62d4e1)
  t558 = (v10638 * v3737)
  t559 = (v10647 + v9896)
  t560 = (0x235c8921 - v10652)
  t561 = (v10652 + 0xe39d2b1f)
  t562 = extract<31:24>(v10684)
  t563 = extract<23:16>(v10684)
  t564 = extract<15:8>(v10684)
  t565 = extract<7:0>(v10684)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x142638a99: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x142063381: mov rbp, rsp
    rbp = v2770;

    // 0x14206338b: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x142063396: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x1420633a2: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x1420633ba: mov rax, qword ptr [r12 + 0x88]
    rax = v2058;

    // 0x1420633c9: mov rdx, qword ptr [r12 + 0xf0]
    rdx = v2406;

    // 0x1420633d5: mov r8, qword ptr [r12 + 0x198]
    r8 = v2731;

    // 0x142063400: add rcx, rdx
    rcx = v2884;

    // 0x14206341e: imul rcx, rsi
    rcx = v2886;

    // 0x14206342c: imul rdx, qword ptr [r12 + 0x170]
    rdx = t1;

    // 0x14206343c: mov rdx, qword ptr [r12 + 0xa8]
    rdx = v2315;

    // 0x142063448: mov rdx, qword ptr [r12 + 0xc0]
    rdx = v2390;

    // 0x142063457: mov rdx, qword ptr [r12 + 0x100]
    rdx = v2055;

    // 0x142063466: mov rdx, qword ptr [r12 + 0x120]
    rdx = v2057;

    // 0x142063475: mov rsi, qword ptr [r12 + 0x150]
    rsi = v2403;

    // 0x142063481: mov rsi, qword ptr [r12 + 0x158]
    rsi = v2059;

    // 0x1420634a5: mov r9, rax
    r9 = v3034;

    // 0x1420634a8: mov r10, rax
    r10 = v3034;

    // 0x1420634c8: or rdi, rax
    rdi = v3049;

    // 0x1420634ce: mov r15, r10
    r15 = v3058;

    // 0x1420634f9: or rdi, rax
    rdi = v3175;

    // 0x142063520: imul rcx, rdx
    rcx = t2;

    // 0x142063524: mov r8d, ecx
    r8 = t3;

    // 0x142063527: and r8d, r13d
    r8 = t4;

    // 0x14206352a: lea eax, [rcx + r10]
    rax = t5;

    // 0x14206352e: and eax, r13d
    rax = t6;

    // 0x142063531: mov r10, rcx
    r10 = v3218;

    // 0x142063534: shr r10, 0x1b
    r10 = t7;

    // 0x142063538: mov r11d, r10d
    r11 = t8;

    // 0x14206353b: and r11d, r13d
    r11 = t9;

    // 0x14206354a: add r10d, r8d
    r10 = t10;

    // 0x142063554: mov r12d, r10d
    r12 = t10;

    // 0x142063557: shl r10, 0x1b
    r10 = t11;

    // 0x14206355b: or rax, r10
    rax = t12;

    // 0x14206355e: and r12d, r13d
    r12 = t13;

    // 0x142063561: shr rcx, 0x36
    rcx = t14;

    // 0x142063565: add ecx, r15d
    rcx = t15;

    // 0x142063586: add r11d, ecx
    r11 = t15;

    // 0x142063589: shl r11, 0x36
    r11 = t16;

    // 0x14206358d: and rax, rsi
    rax = t17;

    // 0x142063590: or rax, r11
    rax = t18;

    // 0x14206359d: mov r10, rax
    r10 = v3412;

    // 0x1420635a0: mov rsi, rax
    rsi = v3412;

    // 0x1420635a3: xor r10, r8
    r10 = t19;

    // 0x1420635a6: imul r10, r8
    r10 = t20;

    // 0x1420635aa: mov rcx, r10
    rcx = v3432;

    // 0x1420635ad: shr rcx, 0x3c
    rcx = t21;

    // 0x1420635b1: mov rdx, r10
    rdx = v3432;

    // 0x1420635b4: shr rdx, 0x20
    rdx = t22;

    // 0x1420635b8: shr rdx, cl
    rdx = t23;

    // 0x1420635bb: xor rdx, r10
    rdx = t24;

    // 0x1420635be: imul rdx, r8
    rdx = t25;

    // 0x1420635cc: mov r10, rax
    r10 = v3412;

    // 0x1420635cf: xor r10, r8
    r10 = t26;

    // 0x1420635d2: imul r10, r8
    r10 = t27;

    // 0x1420635d6: mov rcx, r10
    rcx = v3483;

    // 0x1420635d9: shr rcx, 0x3c
    rcx = t28;

    // 0x1420635dd: mov rax, r10
    rax = v3483;

    // 0x1420635e0: shr rax, 0x20
    rax = t29;

    // 0x1420635e4: shr rax, cl
    rax = t30;

    // 0x1420635e7: xor rax, r10
    rax = t31;

    // 0x1420635ea: imul rax, r8
    rax = t32;

    // 0x1420635ee: xor rdx, rax
    rdx = t33;

    // 0x1420635fb: mov r12, rsi
    r12 = v3423;

    // 0x142063605: xor r12, r8
    r12 = t34;

    // 0x142063608: imul r12, r8
    r12 = t35;

    // 0x14206360c: mov rcx, r12
    rcx = v3552;

    // 0x14206360f: shr rcx, 0x3c
    rcx = t36;

    // 0x142063613: mov r11, r12
    r11 = v3552;

    // 0x142063616: shr r11, 0x20
    r11 = t37;

    // 0x14206361a: shr r11, cl
    r11 = t38;

    // 0x142063627: xor r10, rdx
    r10 = t39;

    // 0x14206362a: xor r11, r12
    r11 = t40;

    // 0x14206362d: imul r11, r8
    r11 = t41;

    // 0x142063631: xor r11, rax
    r11 = t42;

    // 0x142063645: xor rsi, rdx
    rsi = t43;

    // 0x142063648: imul rsi, rdx
    rsi = t44;

    // 0x14206364c: mov rcx, rsi
    rcx = v3628;

    // 0x14206364f: shr rcx, 0x3c
    rcx = t45;

    // 0x142063653: mov r12, rsi
    r12 = v3628;

    // 0x142063656: shr r12, 0x20
    r12 = t46;

    // 0x14206365a: shr r12, cl
    r12 = t47;

    // 0x142063667: xor rcx, r11
    rcx = t48;

    // 0x14206366a: mov r11, rcx
    r11 = v3659;

    // 0x14206366d: xor r12, rsi
    r12 = t49;

    // 0x142063670: imul r12, rdx
    r12 = t50;

    // 0x142063674: xor r12, rax
    r12 = t51;

    // 0x142063681: xor rcx, r12
    rcx = t52;

    // 0x142063690: sete dl
    rdx = t53;

    // 0x142063695: or r11, r10
    r11 = t54;

    // 0x14206369f: sete cl
    rcx = t55;

    // 0x1420636a2: and edx, ecx
    rdx = t56;

    // 0x1420636a4: mov rsi, rdx
    rsi = v3738;

    // 0x1420636c0: mov rax, r12
    rax = v3767;

    // 0x1420636c3: mov r10, qword ptr [rbp - 0x50]
    r10 = v3008;

    // 0x1420636c7: sub rax, r10
    rax = t57;

    // 0x1420636db: lea r8, [rdx + rax]
    r8 = t58;

    // 0x1420636df: imul r8, rsi
    r8 = t59;

    // 0x1420636ea: mov r11, rax
    r11 = v3808;

    // 0x1420636ed: sub r11, r10
    r11 = t60;

    // 0x1420636f7: add rdx, r11
    rdx = t61;

    // 0x1420636fa: sub rdx, r8
    rdx = t62;

    // 0x1420636fd: add rcx, r10
    rcx = t63;

    // 0x142063700: add rcx, r8
    rcx = t64;

    // 0x142063703: mov r8, qword ptr [rbp - 0x38]
    r8 = v2922;

    // 0x142063707: imul rdx, r8
    rdx = v3839;

    // 0x14206370b: add rcx, rdx
    rcx = t65;

    // 0x14206370e: imul r14, rsi
    r14 = t66;

    // 0x142063712: mov rdx, rax
    rdx = v3808;

    // 0x142063718: sub rdx, r14
    rdx = t67;

    // 0x14206371b: imul rdx, r8
    rdx = v3891;

    // 0x14206371f: mov rax, qword ptr [rbp - 0x110]
    rax = v3058;

    // 0x142063739: or rax, r9
    rax = v3913;

    // 0x142063743: lea rsi, [r14 + rdi]
    rsi = t68;

    // 0x142063773: or rax, rcx
    rax = v3994;

    // 0x142063776: mov rdi, rax
    rdi = v4001;

    // 0x14206377d: mov rcx, r11
    rcx = v3973;

    // 0x142063790: mov rdx, r11
    rdx = v3973;

    // 0x1420637a3: mov r15, r13
    r15 = v3969;

    // 0x1420637d4: mov r8, rax
    r8 = v4173;

    // 0x1420637dc: mov r12, r11
    r12 = v3973;

    // 0x1420637fd: mov rsi, rcx
    rsi = v4232;

    // 0x142063836: mov r11, rdi
    r11 = v4313;

    // 0x142063854: mov r14, rax
    r14 = v4388;

    // 0x14206385b: mov rdx, r13
    rdx = v3969;

    // 0x142063865: mov r9, rdx
    r9 = v4410;

    // 0x142063919: or rdi, rcx
    rdi = v4723;

    // 0x14206392f: or rdi, rdx
    rdi = v4739;

    // 0x142063943: mov rax, r13
    rax = v3969;

    // 0x142063967: mov r11, rdi
    r11 = v4755;

    // 0x14206396a: xor r11, r8
    r11 = v4834;

    // 0x142063971: mov rcx, r11
    rcx = v4845;

    // 0x142063978: mov r9, r11
    r9 = v4845;

    // 0x14206399b: mov r11, rdi
    r11 = v4755;

    // 0x14206399e: xor r11, r8
    r11 = v4901;

    // 0x1420639a5: mov rcx, r11
    rcx = v4912;

    // 0x1420639ac: mov rsi, r11
    rsi = v4912;

    // 0x1420639ca: mov r11, rdi
    r11 = v4755;

    // 0x1420639cd: xor r11, r8
    r11 = v4959;

    // 0x1420639d4: mov rcx, r11
    rcx = v4970;

    // 0x1420639db: mov rbx, r11
    rbx = v4970;

    // 0x142063a06: xor rdi, r8
    rdi = v5026;

    // 0x142063a0d: mov rcx, rdi
    rcx = v5035;

    // 0x142063a14: mov r9, rdi
    r9 = v5035;

    // 0x142063a2b: or rcx, r15
    rcx = v5001;

    // 0x142063a45: or rsi, rcx
    rsi = v5073;

    // 0x142063a6a: or r14, qword ptr [rbp - 0x80]
    r14 = v3738;

    // 0x142063a6e: imul r14, qword ptr [rbp - 8]
    r14 = t69;

    // 0x142063a7e: sub r10, r14
    r10 = t70;

    // 0x142063a81: imul r10, qword ptr [rbp - 0x38]
    r10 = v5188;

    // 0x142063a98: mov rcx, qword ptr [rbp - 0x20]
    rcx = v3773;

    // 0x142063a9c: sub rcx, rax
    rcx = t71;

    // 0x142063aa9: add rcx, rax
    rcx = t72;

    // 0x142063ab0: mov rax, qword ptr [rbp - 0x30]
    rax = v4410;

    // 0x142063adc: mov r9, rdi
    r9 = v5302;

    // 0x142063af3: mov rax, qword ptr [rbp - 0x78]
    rax = v4388;

    // 0x142063af9: mov rdi, rax
    rdi = v5372;

    // 0x142063b03: mov r15, qword ptr [rbp - 0x70]
    r15 = v4313;

    // 0x142063b50: mov r13, qword ptr [rbp - 0x118]
    r13 = v4776;

    // 0x142063b65: or r8, rcx
    r8 = v5546;

    // 0x142063b79: or r8, rdx
    r8 = v5560;

    // 0x142063b86: mov rax, r8
    rax = v5576;

    // 0x142063b89: xor rax, r11
    rax = v5583;

    // 0x142063b90: mov rcx, rax
    rcx = v5594;

    // 0x142063b97: mov rdx, rax
    rdx = v5594;

    // 0x142063bab: mov rdi, r8
    rdi = v5576;

    // 0x142063bae: xor rdi, r9
    rdi = v5623;

    // 0x142063bb5: mov rcx, rdi
    rcx = v5634;

    // 0x142063bbc: mov rsi, rdi
    rsi = v5634;

    // 0x142063bee: mov rdi, r8
    rdi = v5576;

    // 0x142063bf1: xor rdi, rsi
    rdi = v5701;

    // 0x142063bf8: mov rcx, rdi
    rcx = v5712;

    // 0x142063bff: mov r9, rdi
    r9 = v5712;

    // 0x142063c20: or rsi, rax
    rsi = v5694;

    // 0x142063c2d: xor r8, rax
    r8 = v5775;

    // 0x142063c34: mov rcx, r8
    rcx = v5784;

    // 0x142063c3b: mov rdi, r8
    rdi = v5784;

    // 0x142063c5c: or rax, rsi
    rax = v5768;

    // 0x142063c5f: mov rax, qword ptr [rbp - 0x18]
    rax = v4001;

    // 0x142063c63: lea rax, [r14 + rax]
    rax = t73;

    // 0x142063c6b: setne al
    rax = t74;

    // 0x142063c6e: mov rcx, r10
    rcx = v5851;

    // 0x142063c7a: and al, bl
    rax = t74;

    // 0x142063c95: mov rax, r10
    rax = v5851;

    // 0x142063cc9: mov rdi, qword ptr [rbp - 0x30]
    rdi = v4410;

    // 0x142063cd3: mov r9, rdi
    r9 = v6002;

    // 0x142063cfd: mov r9, rsi
    r9 = v6081;

    // 0x142063d5b: or r10, rcx
    r10 = v6250;

    // 0x142063d71: or r10, rax
    r10 = v6266;

    // 0x142063d95: mov r9, r10
    r9 = v6282;

    // 0x142063d98: xor r9, r8
    r9 = v6335;

    // 0x142063d9f: mov rcx, r9
    rcx = v6346;

    // 0x142063da6: mov rsi, r9
    rsi = v6346;

    // 0x142063dc7: mov r9, r10
    r9 = v6282;

    // 0x142063dca: xor r9, rdi
    r9 = v6400;

    // 0x142063dd1: mov rcx, r9
    rcx = v6411;

    // 0x142063dd8: mov r8, r9
    r8 = v6411;

    // 0x142063df6: mov r11, r10
    r11 = v6282;

    // 0x142063df9: xor r11, r9
    r11 = v6458;

    // 0x142063e00: mov rcx, r11
    rcx = v6469;

    // 0x142063e07: mov rdi, r11
    rdi = v6469;

    // 0x142063e32: xor r10, r8
    r10 = v6525;

    // 0x142063e39: mov rcx, r10
    rcx = v6534;

    // 0x142063e40: mov r9, r10
    r9 = v6534;

    // 0x142063e57: or rcx, rbx
    rcx = v6500;

    // 0x142063e71: or rsi, rcx
    rsi = v6572;

    // 0x142063e89: mov rcx, r14
    rcx = v5917;

    // 0x142063e93: or rax, r14
    rax = v5917;

    // 0x142063e96: mov rdx, qword ptr [rbp - 0x20]
    rdx = v5232;

    // 0x142063ea2: sub rcx, rax
    rcx = v6684;

    // 0x142063eaa: sub rdx, rax
    rdx = v6678;

    // 0x142063ead: sub rdx, rcx
    rdx = v6700;

    // 0x142063eb0: imul rdx, qword ptr [rbp - 0x80]
    rdx = t75;

    // 0x142063eb5: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v3812;

    // 0x142063ebc: sub rsi, rax
    rsi = v6720;

    // 0x142063ebf: mov r8, qword ptr [rbp - 8]
    r8 = v5202;

    // 0x142063ec3: sub rsi, r8
    rsi = t76;

    // 0x142063ec6: sub rsi, rcx
    rsi = v6732;

    // 0x142063ec9: sub rsi, rdx
    rsi = t77;

    // 0x142063ed6: add rsi, rdi
    rsi = t78;

    // 0x142063ed9: add r8, qword ptr [rbp - 0x50]
    r8 = t79;

    // 0x142063edd: add r8, rax
    r8 = v6766;

    // 0x142063ee0: add r8, rcx
    r8 = v6774;

    // 0x142063ee3: add r8, rdx
    r8 = t80;

    // 0x142063ee6: imul rsi, qword ptr [rbp - 0x38]
    rsi = v6758;

    // 0x142063eeb: add r8, rsi
    r8 = t81;

    // 0x142063f07: mov rdx, qword ptr [rbp - 0x40]
    rdx = v2956;

    // 0x142063f23: mov r14, qword ptr [rbp - 0x68]
    r14 = v2857;

    // 0x142063f27: mov r12, r14
    r12 = v6862;

    // 0x142063f2d: mov rbx, r14
    rbx = v6862;

    // 0x142063f3e: mov rcx, r11
    rcx = v6889;

    // 0x142063f4c: mov rax, rsi
    rax = v6902;

    // 0x142063f5a: add rax, r13
    rax = v6915;

    // 0x142063f5d: mov r10, rax
    r10 = v6919;

    // 0x142063f60: add rax, rcx
    rax = v6895;

    // 0x142063f7d: mov r8, rax
    r8 = v6929;

    // 0x142063f83: mov r15, rax
    r15 = v6929;

    // 0x142063f86: add rax, rdi
    rax = v6953;

    // 0x142063f89: add r8, r8
    r8 = v6957;

    // 0x142063f8c: mov rdi, rax
    rdi = v6966;

    // 0x142063f8f: sub rax, r8
    rax = v6966;

    // 0x142063fc1: imul r9, qword ptr [rbp - 0x38]
    r9 = v6852;

    // 0x142063fda: mov r9, rcx
    r9 = v6946;

    // 0x14206401f: mov rdi, qword ptr [rbp - 8]
    rdi = v6802;

    // 0x14206403e: mov r10, qword ptr [rbp - 0xc8]
    r10 = v2982;

    // 0x142064045: mov rdi, r10
    rdi = v7251;

    // 0x142064048: xor rdi, rdx
    rdi = t82;

    // 0x14206404b: imul rdi, rdx
    rdi = t83;

    // 0x14206404f: mov rcx, rdi
    rcx = v7262;

    // 0x142064052: shr rcx, 0x3c
    rcx = t84;

    // 0x142064056: mov rsi, rdi
    rsi = v7262;

    // 0x142064059: shr rsi, 0x20
    rsi = t85;

    // 0x14206405d: shr rsi, cl
    rsi = t86;

    // 0x14206406b: xor rsi, rdi
    rsi = t87;

    // 0x14206406e: imul rsi, rdx
    rsi = t88;

    // 0x14206407c: mov rdi, r10
    rdi = v7251;

    // 0x14206407f: xor rdi, rax
    rdi = t89;

    // 0x142064082: imul rdi, rax
    rdi = t90;

    // 0x142064086: mov rcx, rdi
    rcx = v7338;

    // 0x142064089: shr rcx, 0x3c
    rcx = t91;

    // 0x14206408d: mov rdx, rdi
    rdx = v7338;

    // 0x142064090: shr rdx, 0x20
    rdx = t92;

    // 0x142064094: shr rdx, cl
    rdx = t93;

    // 0x142064097: xor rdx, rdi
    rdx = t94;

    // 0x14206409a: imul rdx, rax
    rdx = t95;

    // 0x14206409e: xor rsi, rdx
    rsi = t96;

    // 0x1420640ab: mov r9, r10
    r9 = v7251;

    // 0x1420640ae: xor r9, r8
    r9 = t97;

    // 0x1420640b1: imul r9, r8
    r9 = t98;

    // 0x1420640b5: mov rcx, r9
    rcx = v7396;

    // 0x1420640b8: shr rcx, 0x3c
    rcx = t99;

    // 0x1420640bc: mov rdi, r9
    rdi = v7396;

    // 0x1420640bf: shr rdi, 0x20
    rdi = t100;

    // 0x1420640c3: shr rdi, cl
    rdi = t101;

    // 0x1420640d0: xor r13, rsi
    r13 = t102;

    // 0x1420640d3: xor rdi, r9
    rdi = t103;

    // 0x1420640d6: imul rdi, r8
    rdi = t104;

    // 0x1420640da: xor rdi, rdx
    rdi = t105;

    // 0x1420640e7: mov r9, r10
    r9 = v7251;

    // 0x1420640ea: xor r9, rsi
    r9 = t106;

    // 0x1420640ed: imul r9, rsi
    r9 = t107;

    // 0x1420640f1: mov rcx, r9
    rcx = v7463;

    // 0x1420640f4: shr rcx, 0x3c
    rcx = t108;

    // 0x1420640f8: mov r8, r9
    r8 = v7463;

    // 0x1420640fb: shr r8, 0x20
    r8 = t109;

    // 0x1420640ff: shr r8, cl
    r8 = t110;

    // 0x14206410c: xor rax, rdi
    rax = t111;

    // 0x142064113: xor r8, r9
    r8 = t112;

    // 0x142064116: imul r8, rsi
    r8 = t113;

    // 0x14206411a: xor r8, rdx
    r8 = t114;

    // 0x14206411d: mov rcx, qword ptr [rbp - 0x18]
    rcx = v5904;

    // 0x142064126: mov rax, qword ptr [rbp - 0x28]
    rax = v5154;

    // 0x14206413c: xor rax, r8
    rax = t115;

    // 0x142064146: sete bl
    rbx = t116;

    // 0x142064149: mov rdi, r11
    rdi = v7223;

    // 0x14206414c: mov rcx, r11
    rcx = v7223;

    // 0x142064165: mov rdx, qword ptr [rbp - 0x70]
    rdx = v4313;

    // 0x142064171: mov r8, r11
    r8 = v7223;

    // 0x142064182: mov r14, rdx
    r14 = v7649;

    // 0x14206418d: mov rax, qword ptr [rbp - 0x98]
    rax = v5302;

    // 0x1420641a7: mov rdx, r8
    rdx = v7647;

    // 0x1420641b1: mov r15, rdx
    r15 = v7717;

    // 0x1420641c7: mov r11, qword ptr [rbp - 0x48]
    r11 = v4514;

    // 0x1420641d7: mov r14, r11
    r14 = v7776;

    // 0x142064214: mov rdi, qword ptr [rbp - 0xa0]
    rdi = v5372;

    // 0x142064223: mov rdx, qword ptr [rbp - 0x78]
    rdx = v4388;

    // 0x142064243: mov r12, qword ptr [rbp - 0xb0]
    r12 = v4796;

    // 0x14206425b: or r9, rax
    r9 = v8029;

    // 0x14206426f: or r9, rdi
    r9 = v8043;

    // 0x14206427c: mov r10, r9
    r10 = v8059;

    // 0x14206427f: xor r10, r8
    r10 = v8066;

    // 0x142064286: mov rcx, r10
    rcx = v8077;

    // 0x14206428d: mov rdi, r10
    rdi = v8077;

    // 0x1420642a4: mov r14, r9
    r14 = v8059;

    // 0x1420642a7: xor r14, r11
    r14 = v8113;

    // 0x1420642ae: mov rcx, r14
    rcx = v8124;

    // 0x1420642b5: mov r10, r14
    r10 = v8124;

    // 0x1420642d7: mov r11, r9
    r11 = v8059;

    // 0x1420642da: xor r11, r8
    r11 = v8175;

    // 0x1420642e1: mov rcx, r11
    rcx = v8186;

    // 0x1420642e8: mov r14, r11
    r14 = v8186;

    // 0x142064316: or r8, rcx
    r8 = v8217;

    // 0x142064323: xor r9, r10
    r9 = v8258;

    // 0x14206432a: mov rcx, r9
    rcx = v8267;

    // 0x142064331: mov r11, r9
    r11 = v8267;

    // 0x142064352: or rcx, r8
    rcx = v8251;

    // 0x142064365: mov rdi, qword ptr [rbp - 0x28]
    rdi = v5154;

    // 0x142064374: sete dl
    rdx = t117;

    // 0x142064377: and ebx, edx
    rbx = t118;

    // 0x14206438d: or ebx, ecx
    rbx = t119;

    // 0x14206438f: or ebx, eax
    rbx = t120;

    // 0x142064393: mov rcx, qword ptr [rbp - 0x30]
    rcx = v6645;

    // 0x1420643aa: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v3423;

    // 0x1420643b1: xor rdx, rax
    rdx = t121;

    // 0x1420643b4: imul rdx, rax
    rdx = t122;

    // 0x1420643b8: mov rcx, rdx
    rcx = v8475;

    // 0x1420643bb: shr rcx, 0x3c
    rcx = t123;

    // 0x1420643bf: mov rsi, rdx
    rsi = v8475;

    // 0x1420643c2: shr rsi, 0x20
    rsi = t124;

    // 0x1420643c6: shr rsi, cl
    rsi = t125;

    // 0x1420643cc: and r9d, ebx
    r9 = t126;

    // 0x1420643cf: xor rsi, rdx
    rsi = t127;

    // 0x1420643d2: imul rsi, rax
    rsi = t128;

    // 0x1420643e0: mov r11, qword ptr [rbp - 0x68]
    r11 = v2857;

    // 0x1420643e4: mov rdx, r11
    rdx = v8532;

    // 0x1420643e7: xor rdx, rax
    rdx = v8530;

    // 0x1420643ee: mov rcx, rdx
    rcx = v8543;

    // 0x1420643f5: mov r10, rdx
    r10 = v8543;

    // 0x1420643ff: xor rsi, qword ptr [rbp - 0xe0]
    rsi = t129;

    // 0x142064406: mov rdi, rsi
    rdi = v8572;

    // 0x142064421: mov rdx, r11
    rdx = v8532;

    // 0x142064424: xor rdx, rax
    rdx = v8603;

    // 0x14206442b: mov rcx, rdx
    rcx = v8614;

    // 0x142064432: mov r8, rdx
    r8 = v8614;

    // 0x142064443: mov rdx, r9
    rdx = v8512;

    // 0x142064446: or edx, dword ptr [rbp - 8]
    rdx = t126;

    // 0x14206445a: mov rax, rdx
    rax = v8656;

    // 0x14206445d: imul rax, rcx
    rax = t130;

    // 0x14206446f: imul rdx, rcx
    rdx = t131;

    // 0x14206447d: add rsi, rdi
    rsi = t132;

    // 0x142064480: add rsi, rdx
    rsi = t133;

    // 0x142064483: imul rsi, qword ptr [rbp - 0x80]
    rsi = t134;

    // 0x142064488: mov r9, qword ptr [rbp - 0x38]
    r9 = v2922;

    // 0x142064492: sub rdx, rsi
    rdx = t135;

    // 0x14206449f: add r14, rdx
    r14 = t136;

    // 0x1420644a9: imul r14, rax
    r14 = v8742;

    // 0x1420644d3: mov rax, r11
    rax = v8532;

    // 0x1420644d6: xor rax, r10
    rax = v8800;

    // 0x1420644dd: mov rcx, rax
    rcx = v8811;

    // 0x1420644e4: mov r13, rax
    r13 = v8811;

    // 0x1420644f5: mov rbx, qword ptr [rbp - 0x50]
    rbx = v7298;

    // 0x1420644f9: mov r12, qword ptr [rbp - 0x40]
    r12 = v7070;

    // 0x142064535: mov rax, r11
    rax = v8532;

    // 0x142064538: xor rax, r9
    rax = v8912;

    // 0x14206453f: mov rcx, rax
    rcx = v8923;

    // 0x142064546: mov r13, rax
    r13 = v8923;

    // 0x142064579: mov rdi, rax
    rdi = v9000;

    // 0x142064586: xor r11, rax
    r11 = v9009;

    // 0x14206458d: mov rcx, r11
    rcx = v9018;

    // 0x142064594: mov r10, r11
    r10 = v9018;

    // 0x1420645ac: add rdx, r10
    rdx = t137;

    // 0x1420645af: sub rdx, r14
    rdx = t138;

    // 0x1420645bc: add rax, rdx
    rax = t139;

    // 0x1420645bf: mov r11, qword ptr [rbp - 0x20]
    r11 = v8678;

    // 0x1420645c3: add r11, qword ptr [rbp - 0xf0]
    r11 = t140;

    // 0x1420645ca: add r11, rsi
    r11 = t141;

    // 0x1420645cd: add r11, r14
    r11 = t142;

    // 0x1420645d4: mov rbx, rdi
    rbx = v9007;

    // 0x1420645e8: add r11, rcx
    r11 = t143;

    // 0x1420645eb: add r11, rax
    r11 = v9147;

    // 0x1420645f2: mov r8, qword ptr [rbp - 0xe8]
    r8 = v2805;

    // 0x1420645f9: mov r9, qword ptr [rbp - 0x58]
    r9 = v3969;

    // 0x1420645fd: sub r8, r9
    r8 = v9174;

    // 0x142064600: mov rcx, qword ptr [rbp - 0x18]
    rcx = v5904;

    // 0x142064613: mov rdx, qword ptr [rbp - 0x90]
    rdx = v7570;

    // 0x142064622: setne sil
    rsi = t144;

    // 0x142064634: and sil, r14b
    rsi = t145;

    // 0x14206463b: mov r10, qword ptr [rbp - 0x28]
    r10 = v5154;

    // 0x142064648: mov r13, rcx
    r13 = v9264;

    // 0x142064657: mov rcx, qword ptr [rbp - 0x80]
    rcx = v3738;

    // 0x14206465b: or edi, ecx
    rdi = t56;

    // 0x14206465d: imul rdi, r8
    rdi = t146;

    // 0x142064661: mov rax, qword ptr [rbp - 0x108]
    rax = v3021;

    // 0x142064668: sub rax, r9
    rax = v9322;

    // 0x14206466b: sub rax, rdi
    rax = t147;

    // 0x14206466e: or rbx, qword ptr [rbp - 0x48]
    rbx = v8750;

    // 0x142064672: imul rax, rbx
    rax = v9332;

    // 0x142064676: add rax, rdi
    rax = t148;

    // 0x142064679: add rax, r9
    rax = v9351;

    // 0x14206467c: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v6010;

    // 0x142064687: mov rdi, qword ptr [rbp - 0xc0]
    rdi = v5963;

    // 0x14206468e: or rdi, rsi
    rdi = v9369;

    // 0x142064691: mov rsi, qword ptr [rbp - 0x120]
    rsi = v6089;

    // 0x1420646a9: or rdi, rsi
    rdi = v9387;

    // 0x1420646c1: mov r9, rdi
    r9 = v9403;

    // 0x1420646d2: add rdi, rsi
    rdi = v9419;

    // 0x1420646f1: add r9, rsi
    r9 = v9445;

    // 0x1420646f4: mov r12, qword ptr [rbp - 0x148]
    r12 = v2818;

    // 0x1420646fb: lea rsi, [r9 + r12]
    rsi = v9463;

    // 0x1420646ff: mov rdx, r10
    rdx = v9262;

    // 0x142064710: imul r15, r12
    r15 = t149;

    // 0x142064714: add r15, r9
    r15 = v9475;

    // 0x142064717: sub r15, rdx
    r15 = v9479;

    // 0x14206471e: sub rsi, rdx
    rsi = v9465;

    // 0x142064721: sub rsi, r15
    rsi = v9499;

    // 0x14206472e: imul r13, r12
    r13 = t150;

    // 0x142064732: add r13, r9
    r13 = v9517;

    // 0x142064735: sub r13, rdx
    r13 = v9521;

    // 0x142064738: add rdx, rdi
    rdx = v9435;

    // 0x14206473b: mov rdi, rsi
    rdi = v9507;

    // 0x142064743: sub r13, rdi
    r13 = v9529;

    // 0x142064746: sub r13, r15
    r13 = v9551;

    // 0x142064749: add rdx, r15
    rdx = v9495;

    // 0x14206474c: sub rsi, rdi
    rsi = v9507;

    // 0x14206474f: add rdx, rdi
    rdx = v9547;

    // 0x142064752: mov r8, rcx
    r8 = v9309;

    // 0x142064755: imul r13, rcx
    r13 = t151;

    // 0x142064759: sub rsi, r13
    rsi = t152;

    // 0x14206475c: add rdx, r13
    rdx = v9593;

    // 0x14206475f: imul rsi, rbx
    rsi = v9597;

    // 0x142064763: add rdx, rsi
    rdx = t153;

    // 0x142064768: mov rdi, qword ptr [rbp - 0x128]
    rdi = v3717;

    // 0x14206476f: or rdi, qword ptr [rbp - 0x130]
    rdi = t154;

    // 0x142064776: mov r12, qword ptr [rbp - 0x138]
    r12 = v2673;

    // 0x14206478b: setne sil
    rsi = t155;

    // 0x14206478f: mov r11, qword ptr [rbp - 0xa0]
    r11 = v8656;

    // 0x142064796: and esi, r11d
    rsi = t156;

    // 0x142064799: or rsi, rbx
    rsi = t157;

    // 0x1420647a6: imul rax, rsi
    rax = t158;

    // 0x1420647b4: add rdx, rax
    rdx = t159;

    // 0x1420647b7: imul rdx, qword ptr [rbp - 0x160]
    rdx = t160;

    // 0x1420647d2: mov r15, qword ptr [rbp - 0x168]
    r15 = v2844;

    // 0x1420647d9: imul rsi, r15
    rsi = t161;

    // 0x1420647dd: mov rdi, r11
    rdi = v9678;

    // 0x1420647e0: imul rdi, r15
    rdi = t162;

    // 0x1420647ee: mov rax, rdi
    rax = v9738;

    // 0x1420647f1: imul rax, r9
    rax = t163;

    // 0x1420647f5: add rax, rsi
    rax = t164;

    // 0x1420647f8: imul rdi, rdx
    rdi = t165;

    // 0x142064806: imul rdx, r15
    rdx = t166;

    // 0x14206480a: imul r15, r9
    r15 = t167;

    // 0x14206480e: add rdx, rdi
    rdx = t168;

    // 0x142064811: add r15, rdi
    r15 = t169;

    // 0x142064814: imul rdx, rcx
    rdx = t170;

    // 0x142064818: add rax, rdx
    rax = t171;

    // 0x14206481b: sub r15, rdx
    r15 = t172;

    // 0x14206481e: imul r15, rbx
    r15 = v9800;

    // 0x142064822: add r15, rax
    r15 = t173;

    // 0x14206482d: mov rdi, rbx
    rdi = v9340;

    // 0x142064830: mov r10, rbx
    r10 = v9340;

    // 0x14206483a: or rdi, rcx
    rdi = t174;

    // 0x14206483d: or rdi, r11
    rdi = t175;

    // 0x14206485a: imul r13d, r11d
    r13 = t176;

    // 0x14206486a: imul r15d, r11d
    r15 = t177;

    // 0x14206487e: imul rax, r11
    rax = t178;

    // 0x142064896: imul rax, r11
    rax = t179;

    // 0x1420648a8: mov rcx, qword ptr [rbp - 0x110]
    rcx = v3058;

    // 0x1420648c5: add rdx, rax
    rdx = v9955;

    // 0x1420648ec: add rcx, qword ptr [rbp - 0x50]
    rcx = v7298;

    // 0x1420648f0: add r9, rax
    r9 = v9979;

    // 0x1420648f3: add rcx, rax
    rcx = v9995;

    // 0x1420648f6: mov rbx, r8
    rbx = v9591;

    // 0x1420648fd: add rdx, r9
    rdx = v10021;

    // 0x142064900: sub rcx, r9
    rcx = v10011;

    // 0x142064903: imul rcx, r10
    rcx = v10033;

    // 0x142064907: add rcx, rdx
    rcx = v10041;

    // 0x14206491c: imul rax, rdi
    rax = t180;

    // 0x14206492a: add rdx, rax
    rdx = t181;

    // 0x14206492d: imul rdx, qword ptr [rbp - 0x108]
    rdx = t182;

    // 0x14206493d: mov rax, qword ptr [rbp - 0xc8]
    rax = v7805;

    // 0x142064948: mov rsi, qword ptr [rbp - 0x70]
    rsi = v7649;

    // 0x14206494c: or rsi, rax
    rsi = v10097;

    // 0x14206495c: mov rax, qword ptr [rbp - 0x78]
    rax = v7946;

    // 0x142064964: or rsi, rax
    rsi = v10124;

    // 0x142064967: mov rcx, qword ptr [rbp - 0x158]
    rcx = v4260;

    // 0x142064972: mov rax, qword ptr [rbp - 0x150]
    rax = v4232;

    // 0x142064979: or rax, rcx
    rax = v10140;

    // 0x142064989: mov rax, qword ptr [rbp - 0x140]
    rax = v4296;

    // 0x142064994: or rdx, rax
    rdx = v10167;

    // 0x1420649a5: mov rax, rsi
    rax = v10131;

    // 0x1420649ba: mov rcx, qword ptr [rbp - 0x178]
    rcx = v2941;

    // 0x1420649c1: add rcx, r8
    rcx = v10199;

    // 0x1420649c8: add rdx, r8
    rdx = v10183;

    // 0x1420649cb: sub rdx, r14
    rdx = v10213;

    // 0x1420649ce: mov r10, qword ptr [rbp - 0xd0]
    r10 = v5917;

    // 0x1420649dd: sub rcx, rdi
    rcx = v10201;

    // 0x1420649e0: mov r9, rcx
    r9 = v10237;

    // 0x1420649e8: add rax, rdi
    rax = v10235;

    // 0x1420649eb: add rdi, r9
    rdi = v10247;

    // 0x1420649fa: add rax, r11
    rax = v10279;

    // 0x1420649fd: sub rcx, r11
    rcx = v10237;

    // 0x142064a00: mov r11, rcx
    r11 = v10289;

    // 0x142064a03: mov rsi, rcx
    rsi = v10289;

    // 0x142064a0b: sub rdx, r10
    rdx = v10221;

    // 0x142064a0e: sub rdx, r9
    rdx = v10305;

    // 0x142064a11: sub rdx, rdi
    rdx = v10313;

    // 0x142064a14: sub rdx, r11
    rdx = v10321;

    // 0x142064a2a: add rcx, qword ptr [rbp - 0x170]
    rcx = t183;

    // 0x142064a31: add rcx, r8
    rcx = v10350;

    // 0x142064a34: sub rcx, r14
    rcx = v10358;

    // 0x142064a37: sub rcx, r10
    rcx = v10366;

    // 0x142064a3a: sub rcx, r9
    rcx = v10374;

    // 0x142064a3d: sub rcx, rdi
    rcx = v10382;

    // 0x142064a40: add rax, r11
    rax = v10301;

    // 0x142064a43: sub rsi, r11
    rsi = v10299;

    // 0x142064a46: sub rcx, r11
    rcx = v10390;

    // 0x142064a49: add rax, rdx
    rax = v10337;

    // 0x142064a4c: sub rsi, rdx
    rsi = v10406;

    // 0x142064a4f: sub rcx, rdx
    rcx = v10414;

    // 0x142064a52: imul rsi, rbx
    rsi = t184;

    // 0x142064a56: add rax, rsi
    rax = v10446;

    // 0x142064a59: sub rcx, rsi
    rcx = t185;

    // 0x142064a66: add rdx, rcx
    rdx = t186;

    // 0x142064a69: imul rdx, qword ptr [rbp - 0xe8]
    rdx = v10468;

    // 0x142064a71: add rdx, rax
    rdx = t187;

    // 0x142064a86: mov rsi, qword ptr [rbp - 0xf0]
    rsi = v2792;

    // 0x142064a90: add rax, qword ptr [rbp - 0xe0]
    rax = t188;

    // 0x142064a97: mov ecx, eax
    rcx = t189;

    // 0x142064a99: sub ecx, r13d
    rcx = t190;

    // 0x142064aa1: add ecx, edx
    rcx = t191;

    // 0x142064aba: imul ecx, ebx
    rcx = t192;

    // 0x142064abd: add ecx, r13d
    rcx = t193;

    // 0x142064ac5: sub edx, ecx
    rdx = t194;

    // 0x142064acb: add ecx, edx
    rcx = t193;

    // 0x142064acd: add ecx, 0xae1c8cce
    rcx = t195;

    // 0x142064adb: shr rax, 0x20
    rax = t196;

    // 0x142064adf: sub eax, r15d
    rax = t197;

    // 0x142064ae7: add eax, ecx
    rax = t198;

    // 0x142064ae9: imul eax, ebx
    rax = t199;

    // 0x142064aec: add eax, r15d
    rax = t200;

    // 0x142064af4: sub ecx, eax
    rcx = t201;

    // 0x142064afa: add eax, ecx
    rax = t200;

    // 0x142064afc: add eax, 0xe39d2b1f
    rax = t202;

    // 0x142064b27: mov r8, qword ptr [rbp - 0xa8]
    r8 = v9007;

    // 0x142064b3c: add rcx, rax
    rcx = v10727;

    // 0x142064b66: add rcx, rax
    rcx = v10760;

    // 0x142064b71: mov r9, qword ptr [rbp - 0x58]
    r9 = v9911;

    // 0x142064b75: add r9, qword ptr [rbp - 0x180]
    r9 = t203;

    // 0x142064b86: mov rdx, qword ptr [rbp - 0x10]
    rdx = v9936;

    // 0x142064b8a: add rax, rdx
    rax = t204;

    // 0x142064b8d: imul rax, rbx
    rax = t205;

    // 0x142064b91: sub rdx, rax
    rdx = t206;

    // 0x142064b9e: add rcx, rdx
    rcx = t207;

    // 0x142064ba1: imul rcx, qword ptr [rbp - 0x48]
    rcx = v10827;

    // 0x142064ba6: sub rdx, rcx
    rdx = t208;

    // 0x142064ba9: mov rsi, rdx
    rsi = v10839;

    // 0x142064bb6: add rdx, rsi
    rdx = t209;

    // 0x142064bbd: add rax, r9
    rax = t210;

    // 0x142064bc0: add rax, rcx
    rax = t211;

    // 0x142064bc3: add rax, rdx
    rax = v10871;

    // 0x142064bc6: add rax, qword ptr [rbp - 0x20]
    rax = t212;

    // 0x142064bd4: add rcx, rax
    rcx = t213;

    // 0x142064bde: pop rbp
    rbp = v2057;

    // 0x140435830: mov rsp, r12
    rsp = v9641;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v9359;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v9617;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v9711;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v2054;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v9812;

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
    rax = v10045;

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
    rdi = v10080;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v10480;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140435840: call qword ptr [rsp + 8]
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

    // 0x1403adad2: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x142638aaa: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x142638abb: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x142063380: push rbp
    *(uint8_t*)0x7fff001fee37 = t270;
    *(uint8_t*)0x7fff001fee36 = t271;
    *(uint8_t*)0x7fff001fee35 = t272;
    *(uint8_t*)0x7fff001fee34 = t273;
    *(uint8_t*)0x7fff001fee33 = t274;
    *(uint8_t*)0x7fff001fee32 = t275;
    *(uint8_t*)0x7fff001fee31 = t276;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14206338f: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = 0xd3;
    *(uint8_t*)0x7fff001fed46 = 0x10;
    *(uint8_t*)0x7fff001fed45 = 0x6f;
    *(uint8_t*)0x7fff001fed44 = 0x4f;
    *(uint8_t*)0x7fff001fed43 = 0x67;
    *(uint8_t*)0x7fff001fed42 = 0x6d;
    *(uint8_t*)0x7fff001fed41 = 0xc3;
    *(uint64_t*)0x7fff001fed40 = v2792;

    // 0x14206339b: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = t298;
    *(uint8_t*)0x7fff001fed4e = t299;
    *(uint8_t*)0x7fff001fed4d = t300;
    *(uint8_t*)0x7fff001fed4c = t301;
    *(uint8_t*)0x7fff001fed4b = t302;
    *(uint8_t*)0x7fff001fed4a = t303;
    *(uint8_t*)0x7fff001fed49 = t304;
    *(uint64_t*)0x7fff001fed48 = v2805;

    // 0x1420633a7: mov qword ptr [rbp - 0x148], rax
    *(uint8_t*)0x7fff001fecef = t305;
    *(uint8_t*)0x7fff001fecee = t306;
    *(uint8_t*)0x7fff001feced = t307;
    *(uint8_t*)0x7fff001fecec = t308;
    *(uint8_t*)0x7fff001feceb = t309;
    *(uint8_t*)0x7fff001fecea = t310;
    *(uint8_t*)0x7fff001fece9 = t311;
    *(uint64_t*)0x7fff001fece8 = v2818;

    // 0x1420633b3: mov qword ptr [rbp - 0x160], rax
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x60;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x4;
    *(uint64_t*)0x7fff001fecd0 = v2831;

    // 0x1420633c2: mov qword ptr [rbp - 0x168], rax
    *(uint8_t*)0x7fff001feccf = t312;
    *(uint8_t*)0x7fff001fecce = t313;
    *(uint8_t*)0x7fff001feccd = t314;
    *(uint8_t*)0x7fff001feccc = t315;
    *(uint8_t*)0x7fff001feccb = t316;
    *(uint8_t*)0x7fff001fecca = t317;
    *(uint8_t*)0x7fff001fecc9 = t318;
    *(uint64_t*)0x7fff001fecc8 = v2844;

    // 0x1420633d1: mov qword ptr [rbp - 0x68], rdx
    *(uint64_t*)0x7fff001fedc8 = v2857;

    // 0x14206340f: cmp r8, rdx
    *(bytes<0>*)<sym> = 0x354d91f8b5ae8808;

    // 0x142063412: mov qword ptr [rbp - 0x60], r8
    *(uint8_t*)0x7fff001fedd7 = 0xa8;
    *(uint8_t*)0x7fff001fedd6 = 0xfa;
    *(uint8_t*)0x7fff001fedd5 = 0xf8;
    *(uint8_t*)0x7fff001fedd4 = 0x4a;
    *(uint8_t*)0x7fff001fedd3 = 0x68;
    *(uint8_t*)0x7fff001fedd2 = 0x31;
    *(uint8_t*)0x7fff001fedd1 = 0xb0;
    *(uint64_t*)0x7fff001fedd0 = v2870;

    // 0x14206341a: mov qword ptr [rbp - 0x38], rsi
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v2922;

    // 0x142063435: mov qword ptr [rbp - 0x178], rdx
    *(uint8_t*)0x7fff001fecbf = t319;
    *(uint8_t*)0x7fff001fecbe = t320;
    *(uint8_t*)0x7fff001fecbd = t321;
    *(uint8_t*)0x7fff001fecbc = t322;
    *(uint8_t*)0x7fff001fecbb = t323;
    *(uint8_t*)0x7fff001fecba = t324;
    *(uint8_t*)0x7fff001fecb9 = t325;
    *(uint64_t*)0x7fff001fecb8 = v2941;

    // 0x142063444: mov qword ptr [rbp - 0x40], rdx
    *(uint64_t*)0x7fff001fedf0 = v2956;

    // 0x142063450: mov qword ptr [rbp - 0x180], rdx
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x1;
    *(uint8_t*)0x7fff001fecb3 = 0x40;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x3d;
    *(uint64_t*)0x7fff001fecb0 = v2969;

    // 0x14206345f: mov qword ptr [rbp - 0xc8], rdx
    *(uint8_t*)0x7fff001fed6f = t326;
    *(uint8_t*)0x7fff001fed6e = t327;
    *(uint8_t*)0x7fff001fed6d = t328;
    *(uint8_t*)0x7fff001fed6c = t329;
    *(uint8_t*)0x7fff001fed6b = t330;
    *(uint8_t*)0x7fff001fed6a = t331;
    *(uint8_t*)0x7fff001fed69 = t332;
    *(uint64_t*)0x7fff001fed68 = v2982;

    // 0x14206346e: mov qword ptr [rbp - 0x170], rdx
    *(uint8_t*)0x7fff001fecc7 = t333;
    *(uint8_t*)0x7fff001fecc6 = t334;
    *(uint8_t*)0x7fff001fecc5 = t335;
    *(uint8_t*)0x7fff001fecc4 = t336;
    *(uint8_t*)0x7fff001fecc3 = t337;
    *(uint8_t*)0x7fff001fecc2 = t338;
    *(uint8_t*)0x7fff001fecc1 = t339;
    *(uint64_t*)0x7fff001fecc0 = v2995;

    // 0x14206347d: mov qword ptr [rbp - 0x50], rsi
    *(uint8_t*)0x7fff001fede7 = t340;
    *(uint8_t*)0x7fff001fede6 = t341;
    *(uint8_t*)0x7fff001fede5 = t342;
    *(uint8_t*)0x7fff001fede4 = t343;
    *(uint8_t*)0x7fff001fede3 = t344;
    *(uint8_t*)0x7fff001fede2 = t345;
    *(uint8_t*)0x7fff001fede1 = t346;
    *(uint64_t*)0x7fff001fede0 = v3008;

    // 0x142063489: mov qword ptr [rbp - 0x108], rsi
    *(uint8_t*)0x7fff001fed2f = t347;
    *(uint8_t*)0x7fff001fed2e = t348;
    *(uint8_t*)0x7fff001fed2d = t349;
    *(uint8_t*)0x7fff001fed2c = t350;
    *(uint8_t*)0x7fff001fed2b = t351;
    *(uint8_t*)0x7fff001fed2a = t352;
    *(uint8_t*)0x7fff001fed29 = t353;
    *(uint64_t*)0x7fff001fed28 = v3021;

    // 0x1420634b7: mov dword ptr [rbp - 0x28], eax
    *(uint32_t*)0x7fff001fee08 = 0x0;

    // 0x1420634ba: cmp edi, ebx
    *(bytes<0>*)<sym> = 0x10;

    // 0x1420634d1: mov qword ptr [rbp - 0x110], r10
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v3058;

    // 0x1420634dc: cmp ecx, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x142063524: mov r8d, ecx
    *(bytes<0>*)<sym> = t354;

    // 0x142063527: and r8d, r13d
    *(bytes<0>*)<sym> = t355;

    // 0x14206352a: lea eax, [rcx + r10]
    *(bytes<0>*)<sym> = t354;

    // 0x14206352e: and eax, r13d
    *(bytes<0>*)<sym> = t356;

    // 0x142063538: mov r11d, r10d
    *(bytes<0>*)<sym> = t357;

    // 0x14206353b: and r11d, r13d
    *(bytes<0>*)<sym> = t358;

    // 0x142063540: cmp r8d, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x14206354a: add r10d, r8d
    *(bytes<0>*)<sym> = t357;

    // 0x14206354d: mov qword ptr [rbp - 0x138], r12
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x7f;
    *(uint8_t*)0x7fff001fecfc = 0xff;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x1f;
    *(uint8_t*)0x7fff001fecf9 = 0xee;
    *(uint64_t*)0x7fff001fecf8 = v2673;

    // 0x14206355e: and r12d, r13d
    *(bytes<0>*)<sym> = t359;

    // 0x142063565: add ecx, r15d
    *(bytes<0>*)<sym> = t360;

    // 0x14206356b: cmp r11d, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x142063575: test r8d, 0x7ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1420635fe: mov qword ptr [rbp - 0xd8], rsi
    *(uint8_t*)0x7fff001fed5f = t361;
    *(uint8_t*)0x7fff001fed5e = t362;
    *(uint8_t*)0x7fff001fed5d = t363;
    *(uint8_t*)0x7fff001fed5c = t364;
    *(uint8_t*)0x7fff001fed5b = t365;
    *(uint8_t*)0x7fff001fed5a = t366;
    *(uint8_t*)0x7fff001fed59 = t367;
    *(uint64_t*)0x7fff001fed58 = v3423;

    // 0x142063634: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = t368;
    *(uint8_t*)0x7fff001fed56 = t369;
    *(uint8_t*)0x7fff001fed55 = t370;
    *(uint8_t*)0x7fff001fed54 = t371;
    *(uint8_t*)0x7fff001fed53 = t372;
    *(uint8_t*)0x7fff001fed52 = t373;
    *(uint8_t*)0x7fff001fed51 = t374;
    *(uint64_t*)0x7fff001fed50 = v3519;

    // 0x142063684: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = t375;
    *(uint8_t*)0x7fff001fed06 = t376;
    *(uint8_t*)0x7fff001fed05 = t377;
    *(uint8_t*)0x7fff001fed04 = t378;
    *(uint8_t*)0x7fff001fed03 = t379;
    *(uint8_t*)0x7fff001fed02 = t380;
    *(uint8_t*)0x7fff001fed01 = t381;
    *(uint64_t*)0x7fff001fed00 = v3688;

    // 0x142063698: mov qword ptr [rbp - 0x128], r11
    *(uint8_t*)0x7fff001fed0f = t382;
    *(uint8_t*)0x7fff001fed0e = t383;
    *(uint8_t*)0x7fff001fed0d = t384;
    *(uint8_t*)0x7fff001fed0c = t385;
    *(uint8_t*)0x7fff001fed0b = t386;
    *(uint8_t*)0x7fff001fed0a = t387;
    *(uint8_t*)0x7fff001fed09 = t388;
    *(uint64_t*)0x7fff001fed08 = v3717;

    // 0x1420636a2: and edx, ecx
    *(bytes<0>*)<sym> = t389;

    // 0x1420636a7: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fedb7 = t390;
    *(uint8_t*)0x7fff001fedb6 = t391;
    *(uint8_t*)0x7fff001fedb5 = t392;
    *(uint8_t*)0x7fff001fedb4 = t393;
    *(uint8_t*)0x7fff001fedb3 = t394;
    *(uint8_t*)0x7fff001fedb2 = t395;
    *(uint8_t*)0x7fff001fedb1 = t396;
    *(uint64_t*)0x7fff001fedb0 = v3738;

    // 0x1420636ca: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t397;
    *(uint8_t*)0x7fff001fee16 = t398;
    *(uint8_t*)0x7fff001fee15 = t399;
    *(uint8_t*)0x7fff001fee14 = t400;
    *(uint8_t*)0x7fff001fee13 = t401;
    *(uint8_t*)0x7fff001fee12 = t402;
    *(uint8_t*)0x7fff001fee11 = t403;
    *(uint64_t*)0x7fff001fee10 = v3773;

    // 0x1420636f0: mov qword ptr [rbp - 0xa8], r11
    *(uint8_t*)0x7fff001fed8f = t404;
    *(uint8_t*)0x7fff001fed8e = t405;
    *(uint8_t*)0x7fff001fed8d = t406;
    *(uint8_t*)0x7fff001fed8c = t407;
    *(uint8_t*)0x7fff001fed8b = t408;
    *(uint8_t*)0x7fff001fed8a = t409;
    *(uint8_t*)0x7fff001fed89 = t410;
    *(uint64_t*)0x7fff001fed88 = v3812;

    // 0x14206372c: cmp eax, ebx
    *(bytes<0>*)<sym> = 0x18;

    // 0x14206373f: cmp r8d, dword ptr [rbp - 0x28]
    *(bytes<0>*)<sym> = 0x0;

    // 0x142063779: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v4001;

    // 0x14206379f: mov qword ptr [rbp - 8], r12
    *(uint64_t*)0x7fff001fee28 = v4071;

    // 0x1420637aa: mov qword ptr [rbp - 0x10], r15
    *(uint64_t*)0x7fff001fee20 = v4092;

    // 0x1420637cf: cmp ebx, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1420637fb: cmp ecx, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x142063800: mov qword ptr [rbp - 0x150], rcx
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v4232;

    // 0x14206380c: mov qword ptr [rbp - 0x158], rax
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v4260;

    // 0x142063819: cmp ecx, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x14206382e: mov dword ptr [rbp - 0xd0], eax
    *(uint32_t*)0x7fff001fed60 = 0x0;

    // 0x142063839: mov qword ptr [rbp - 0x70], rdi
    *(uint64_t*)0x7fff001fedc0 = v4313;

    // 0x142063841: mov dword ptr [rbp - 0x90], ebx
    *(uint32_t*)0x7fff001feda0 = 0x0;

    // 0x14206384a: mov qword ptr [rbp - 0x140], r8
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v4296;

    // 0x142063857: mov qword ptr [rbp - 0x78], rax
    *(uint64_t*)0x7fff001fedb8 = v4388;

    // 0x142063868: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v4410;

    // 0x142063883: cmp edx, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x14206388b: test ebx, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142063899: mov qword ptr [rbp - 0x48], r8
    *(uint64_t*)0x7fff001fede8 = v4514;

    // 0x1420638a7: mov dword ptr [rbp - 0xc0], eax
    *(uint32_t*)0x7fff001fed70 = 0x0;

    // 0x1420638b1: mov dword ptr [rbp - 0xfc], ecx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint32_t*)0x7fff001fed34 = 0x0;

    // 0x1420638bd: mov dword ptr [rbp - 0xf4], eax
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint32_t*)0x7fff001fed3c = 0x0;

    // 0x1420638d6: cmp r10d, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1420638df: test r8d, 0x7ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1420638f3: test eax, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x142063906: mov dword ptr [rbp - 0xf8], r8d
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint8_t*)0x7fff001fed38 = 0x0;
    *(uint32_t*)0x7fff001fed38 = 0x0;

    // 0x14206393c: mov qword ptr [rbp - 0x118], r12
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v4776;

    // 0x142063953: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v4796;

    // 0x142063a66: mov qword ptr [rbp - 0x28], r14
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5154;

    // 0x142063a94: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v5202;

    // 0x142063aac: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t411;
    *(uint8_t*)0x7fff001fee16 = t412;
    *(uint8_t*)0x7fff001fee15 = t413;
    *(uint8_t*)0x7fff001fee14 = t414;
    *(uint8_t*)0x7fff001fee13 = t415;
    *(uint8_t*)0x7fff001fee12 = t416;
    *(uint8_t*)0x7fff001fee11 = t417;
    *(uint64_t*)0x7fff001fee10 = v5232;

    // 0x142063aba: mov qword ptr [rbp - 0x58], r13
    *(uint64_t*)0x7fff001fedd8 = v3969;

    // 0x142063ac5: test eax, 0x7ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x142063ad6: test edi, 0x7ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x142063adf: mov qword ptr [rbp - 0x98], rdi
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint64_t*)0x7fff001fed98 = v5302;

    // 0x142063afc: mov qword ptr [rbp - 0xa0], rax
    *(uint64_t*)0x7fff001fed90 = v5372;

    // 0x142063b17: cmp dword ptr [rbp - 0xd0], r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x142063b27: test ecx, 0x7ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x142063b3b: cmp dword ptr [rbp - 0xc0], eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x142063c8d: mov qword ptr [rbp - 0x18], r14
    *(uint64_t*)0x7fff001fee18 = v5904;

    // 0x142063cba: mov qword ptr [rbp - 0xc0], r8
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v5963;

    // 0x142063cc3: cmp edi, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x142063cd9: mov qword ptr [rbp - 0xb8], r8
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v6010;

    // 0x142063ce5: cmp esi, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x142063cec: test r9d, 0x7ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x142063d08: cmp dword ptr [rbp - 0x90], r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x142063d25: cmp dword ptr [rbp - 0xf4], edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x142063d37: test r12d, 0x7ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x142063d45: mov qword ptr [rbp - 0x120], r9
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v6089;

    // 0x142063e85: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v6645;

    // 0x142063e8c: mov qword ptr [rbp - 0xd0], r14
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v5917;

    // 0x142063eee: mov qword ptr [rbp - 8], r8
    *(uint8_t*)0x7fff001fee2f = t418;
    *(uint8_t*)0x7fff001fee2e = t419;
    *(uint8_t*)0x7fff001fee2d = t420;
    *(uint8_t*)0x7fff001fee2c = t421;
    *(uint8_t*)0x7fff001fee2b = t422;
    *(uint8_t*)0x7fff001fee2a = t423;
    *(uint8_t*)0x7fff001fee29 = t424;
    *(uint64_t*)0x7fff001fee28 = v6802;

    // 0x142063fc6: mov qword ptr [rbp - 0x40], r9
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v7070;

    // 0x142063fe3: cmp r13, r10
    *(bytes<0>*)<sym> = v6915;

    // 0x142063fe9: cmp rcx, r10
    *(bytes<0>*)<sym> = v6946;

    // 0x142063ff9: cmp rax, rdi
    *(bytes<0>*)<sym> = 0x0;

    // 0x142064012: cmp rdi, r15
    *(bytes<0>*)<sym> = v7094;

    // 0x142064067: mov qword ptr [rbp - 0x50], r9
    *(uint8_t*)0x7fff001fede7 = 0x64;
    *(uint8_t*)0x7fff001fede6 = 0x63;
    *(uint8_t*)0x7fff001fede5 = 0x2;
    *(uint8_t*)0x7fff001fede4 = 0xe3;
    *(uint8_t*)0x7fff001fede3 = 0x16;
    *(uint8_t*)0x7fff001fede2 = 0x1e;
    *(uint8_t*)0x7fff001fede1 = 0x5c;
    *(uint64_t*)0x7fff001fede0 = v7298;

    // 0x14206410f: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t425;
    *(uint8_t*)0x7fff001fee26 = t426;
    *(uint8_t*)0x7fff001fee25 = t427;
    *(uint8_t*)0x7fff001fee24 = t428;
    *(uint8_t*)0x7fff001fee23 = t429;
    *(uint8_t*)0x7fff001fee22 = t430;
    *(uint8_t*)0x7fff001fee21 = t431;
    *(uint64_t*)0x7fff001fee20 = v7494;

    // 0x14206412c: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v7543;

    // 0x14206413f: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t432;
    *(uint8_t*)0x7fff001feda6 = t433;
    *(uint8_t*)0x7fff001feda5 = t434;
    *(uint8_t*)0x7fff001feda4 = t435;
    *(uint8_t*)0x7fff001feda3 = t436;
    *(uint8_t*)0x7fff001feda2 = t437;
    *(uint8_t*)0x7fff001feda1 = t438;
    *(uint64_t*)0x7fff001feda0 = v7570;

    // 0x14206417f: cmp edx, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x142064185: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v7649;

    // 0x14206419a: test edx, 0x7ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1420641b9: cmp r10d, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1420641dd: mov qword ptr [rbp - 0xc8], r15
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v7805;

    // 0x1420641ea: cmp r12d, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1420641f6: cmp r8d, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x142064203: test r14d, 0x7ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14206422c: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v7946;

    // 0x142064370: or qword ptr [rbp - 0x10], r13
    *(uint8_t*)0x7fff001fee27 = t439;
    *(uint8_t*)0x7fff001fee26 = t440;
    *(uint8_t*)0x7fff001fee25 = t441;
    *(uint8_t*)0x7fff001fee24 = t442;
    *(uint8_t*)0x7fff001fee23 = t443;
    *(uint8_t*)0x7fff001fee22 = t444;
    *(uint8_t*)0x7fff001fee21 = t445;
    *(uint64_t*)0x7fff001fee20 = t446;

    // 0x142064377: and ebx, edx
    *(bytes<0>*)<sym> = t447;

    // 0x142064387: mov dword ptr [rbp - 0x98], ecx
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint32_t*)0x7fff001fed98 = 0x1;

    // 0x14206438d: or ebx, ecx
    *(bytes<0>*)<sym> = t448;

    // 0x14206438f: or ebx, eax
    *(bytes<0>*)<sym> = t449;

    // 0x1420643cc: and r9d, ebx
    *(bytes<0>*)<sym> = t450;

    // 0x142064409: mov qword ptr [rbp - 0xe0], rsi
    *(uint8_t*)0x7fff001fed57 = t451;
    *(uint8_t*)0x7fff001fed56 = t452;
    *(uint8_t*)0x7fff001fed55 = t453;
    *(uint8_t*)0x7fff001fed54 = t454;
    *(uint8_t*)0x7fff001fed53 = t455;
    *(uint8_t*)0x7fff001fed52 = t456;
    *(uint8_t*)0x7fff001fed51 = t457;
    *(uint64_t*)0x7fff001fed50 = v8572;

    // 0x142064449: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed97 = t458;
    *(uint8_t*)0x7fff001fed96 = t459;
    *(uint8_t*)0x7fff001fed95 = t460;
    *(uint8_t*)0x7fff001fed94 = t461;
    *(uint8_t*)0x7fff001fed93 = t462;
    *(uint8_t*)0x7fff001fed92 = t463;
    *(uint8_t*)0x7fff001fed91 = t464;
    *(uint64_t*)0x7fff001fed90 = v8656;

    // 0x142064461: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t465;
    *(uint8_t*)0x7fff001fee16 = t466;
    *(uint8_t*)0x7fff001fee15 = t467;
    *(uint8_t*)0x7fff001fee14 = t468;
    *(uint8_t*)0x7fff001fee13 = t469;
    *(uint8_t*)0x7fff001fee12 = t470;
    *(uint8_t*)0x7fff001fee11 = t471;
    *(uint64_t*)0x7fff001fee10 = v8678;

    // 0x1420644a5: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v8750;

    // 0x1420644bc: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x4657d721340c5951;

    // 0x1420644c3: mov dword ptr [rbp - 0xd8], edi
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint32_t*)0x7fff001fed58 = 0x0;

    // 0x1420644fd: mov qword ptr [r12 + rcx], rbx
    *(uint8_t*)0x7fff001ff00f = 0x64;
    *(uint8_t*)0x7fff001ff00e = 0x63;
    *(uint8_t*)0x7fff001ff00d = 0x2;
    *(uint8_t*)0x7fff001ff00c = 0xe3;
    *(uint8_t*)0x7fff001ff00b = 0x16;
    *(uint8_t*)0x7fff001ff00a = 0x1e;
    *(uint8_t*)0x7fff001ff009 = 0x5c;
    *(uint64_t*)0x7fff001ff008 = v8842;

    // 0x14206451d: cmp r13, rax
    *(bytes<0>*)<sym> = 0x6a7c6ab31096a2b1;

    // 0x142064525: mov dword ptr [rbp - 0xb0], ecx
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint32_t*)0x7fff001fed80 = 0x0;

    // 0x142064564: cmp r13, rax
    *(bytes<0>*)<sym> = 0x820a09f1a5ec54c0;

    // 0x14206456f: mov dword ptr [rbp - 0x40], ecx
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint32_t*)0x7fff001fedf0 = 0x0;

    // 0x1420645a8: mov qword ptr [rbp - 0x68], r10
    *(uint8_t*)0x7fff001fedcf = 0x53;
    *(uint8_t*)0x7fff001fedce = 0xc8;
    *(uint8_t*)0x7fff001fedcd = 0x8a;
    *(uint8_t*)0x7fff001fedcc = 0x80;
    *(uint8_t*)0x7fff001fedcb = 0xd0;
    *(uint8_t*)0x7fff001fedca = 0xcd;
    *(uint8_t*)0x7fff001fedc9 = 0x6d;
    *(uint64_t*)0x7fff001fedc8 = v9058;

    // 0x1420645d7: mov qword ptr [rbp - 0xa8], rdi
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v9007;

    // 0x1420645ee: mov qword ptr [rbp - 0x20], r11
    *(uint8_t*)0x7fff001fee17 = t472;
    *(uint8_t*)0x7fff001fee16 = t473;
    *(uint8_t*)0x7fff001fee15 = t474;
    *(uint8_t*)0x7fff001fee14 = t475;
    *(uint8_t*)0x7fff001fee13 = t476;
    *(uint8_t*)0x7fff001fee12 = t477;
    *(uint8_t*)0x7fff001fee11 = t478;
    *(uint64_t*)0x7fff001fee10 = v9155;

    // 0x14206461a: or qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = t479;
    *(uint8_t*)0x7fff001fee26 = t480;
    *(uint8_t*)0x7fff001fee25 = t481;
    *(uint8_t*)0x7fff001fee24 = t482;
    *(uint8_t*)0x7fff001fee23 = t483;
    *(uint8_t*)0x7fff001fee22 = t484;
    *(uint8_t*)0x7fff001fee21 = t485;
    *(uint64_t*)0x7fff001fee20 = t486;

    // 0x14206464b: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v9264;

    // 0x14206477d: mov qword ptr [r12], r11
    *(uint8_t*)0x7fff001fee47 = t472;
    *(uint8_t*)0x7fff001fee46 = t473;
    *(uint8_t*)0x7fff001fee45 = t474;
    *(uint8_t*)0x7fff001fee44 = t475;
    *(uint8_t*)0x7fff001fee43 = t476;
    *(uint8_t*)0x7fff001fee42 = t477;
    *(uint8_t*)0x7fff001fee41 = t478;
    *(uint64_t*)0x7fff001fee40 = v9155;

    // 0x142064781: mov qword ptr [r12 + 8], rax
    *(uint8_t*)0x7fff001fee4f = t487;
    *(uint8_t*)0x7fff001fee4e = t488;
    *(uint8_t*)0x7fff001fee4d = t489;
    *(uint8_t*)0x7fff001fee4c = t490;
    *(uint8_t*)0x7fff001fee4b = t491;
    *(uint8_t*)0x7fff001fee4a = t492;
    *(uint8_t*)0x7fff001fee49 = t493;
    *(uint64_t*)0x7fff001fee48 = v9359;

    // 0x142064786: mov qword ptr [r12 + 0x30], rdx
    *(uint8_t*)0x7fff001fee77 = t494;
    *(uint8_t*)0x7fff001fee76 = t495;
    *(uint8_t*)0x7fff001fee75 = t496;
    *(uint8_t*)0x7fff001fee74 = t497;
    *(uint8_t*)0x7fff001fee73 = t498;
    *(uint8_t*)0x7fff001fee72 = t499;
    *(uint8_t*)0x7fff001fee71 = t500;
    *(uint64_t*)0x7fff001fee70 = v9617;

    // 0x142064796: and esi, r11d
    *(bytes<0>*)<sym> = t501;

    // 0x1420647bf: mov qword ptr [r12 + 0x48], rdx
    *(uint8_t*)0x7fff001fee8f = t502;
    *(uint8_t*)0x7fff001fee8e = t503;
    *(uint8_t*)0x7fff001fee8d = t504;
    *(uint8_t*)0x7fff001fee8c = t505;
    *(uint8_t*)0x7fff001fee8b = t506;
    *(uint8_t*)0x7fff001fee8a = t507;
    *(uint8_t*)0x7fff001fee89 = t508;
    *(uint64_t*)0x7fff001fee88 = v9711;

    // 0x142064825: mov qword ptr [r12 + 0x88], r15
    *(uint8_t*)0x7fff001feecf = t509;
    *(uint8_t*)0x7fff001feece = t510;
    *(uint8_t*)0x7fff001feecd = t511;
    *(uint8_t*)0x7fff001feecc = t512;
    *(uint8_t*)0x7fff001feecb = t513;
    *(uint8_t*)0x7fff001feeca = t514;
    *(uint8_t*)0x7fff001feec9 = t515;
    *(uint64_t*)0x7fff001feec8 = v9812;

    // 0x142064833: mov qword ptr [rbp - 0xe8], rbx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v9340;

    // 0x14206485a: imul r13d, r11d
    *(bytes<0>*)<sym> = t516;

    // 0x14206486a: imul r15d, r11d
    *(bytes<0>*)<sym> = t517;

    // 0x142064882: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t518;
    *(uint8_t*)0x7fff001fedde = t519;
    *(uint8_t*)0x7fff001feddd = t520;
    *(uint8_t*)0x7fff001feddc = t521;
    *(uint8_t*)0x7fff001feddb = t522;
    *(uint8_t*)0x7fff001fedda = t523;
    *(uint8_t*)0x7fff001fedd9 = t524;
    *(uint64_t*)0x7fff001fedd8 = v9911;

    // 0x14206489a: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t525;
    *(uint8_t*)0x7fff001fee26 = t526;
    *(uint8_t*)0x7fff001fee25 = t527;
    *(uint8_t*)0x7fff001fee24 = t528;
    *(uint8_t*)0x7fff001fee23 = t529;
    *(uint8_t*)0x7fff001fee22 = t530;
    *(uint8_t*)0x7fff001fee21 = t531;
    *(uint64_t*)0x7fff001fee20 = v9936;

    // 0x14206490a: mov qword ptr [r12 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = 0x64;
    *(uint8_t*)0x7fff001fef36 = 0x63;
    *(uint8_t*)0x7fff001fef35 = 0x2;
    *(uint8_t*)0x7fff001fef34 = 0xe3;
    *(uint8_t*)0x7fff001fef33 = 0x16;
    *(uint8_t*)0x7fff001fef32 = 0x1e;
    *(uint8_t*)0x7fff001fef31 = 0x5c;
    *(uint64_t*)0x7fff001fef30 = v10045;

    // 0x142064935: mov qword ptr [r12 + 0x158], rdx
    *(uint8_t*)0x7fff001fef9f = t532;
    *(uint8_t*)0x7fff001fef9e = t533;
    *(uint8_t*)0x7fff001fef9d = t534;
    *(uint8_t*)0x7fff001fef9c = t535;
    *(uint8_t*)0x7fff001fef9b = t536;
    *(uint8_t*)0x7fff001fef9a = t537;
    *(uint8_t*)0x7fff001fef99 = t538;
    *(uint64_t*)0x7fff001fef98 = v10080;

    // 0x142064a74: mov qword ptr [r12 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = t539;
    *(uint8_t*)0x7fff001fefb6 = t540;
    *(uint8_t*)0x7fff001fefb5 = t541;
    *(uint8_t*)0x7fff001fefb4 = t542;
    *(uint8_t*)0x7fff001fefb3 = t543;
    *(uint8_t*)0x7fff001fefb2 = t544;
    *(uint8_t*)0x7fff001fefb1 = t545;
    *(uint64_t*)0x7fff001fefb0 = v10480;

    // 0x142064a97: mov ecx, eax
    *(bytes<0>*)<sym> = t546;

    // 0x142064a99: sub ecx, r13d
    *(bytes<0>*)<sym> = t547;

    // 0x142064aa1: add ecx, edx
    *(bytes<0>*)<sym> = t548;

    // 0x142064aba: imul ecx, ebx
    *(bytes<0>*)<sym> = t549;

    // 0x142064abd: add ecx, r13d
    *(bytes<0>*)<sym> = t550;

    // 0x142064ac5: sub edx, ecx
    *(bytes<0>*)<sym> = t551;

    // 0x142064acd: add ecx, 0xae1c8cce
    *(bytes<0>*)<sym> = t552;

    // 0x142064ad3: mov dword ptr [r12 + 0x198], ecx
    *(uint8_t*)0x7fff001fefdb = t553;
    *(uint8_t*)0x7fff001fefda = t554;
    *(uint8_t*)0x7fff001fefd9 = t555;
    *(uint32_t*)0x7fff001fefd8 = v10604;

    // 0x142064adf: sub eax, r15d
    *(bytes<0>*)<sym> = t556;

    // 0x142064ae7: add eax, ecx
    *(bytes<0>*)<sym> = t557;

    // 0x142064ae9: imul eax, ebx
    *(bytes<0>*)<sym> = t558;

    // 0x142064aec: add eax, r15d
    *(bytes<0>*)<sym> = t559;

    // 0x142064af4: sub ecx, eax
    *(bytes<0>*)<sym> = t560;

    // 0x142064afc: add eax, 0xe39d2b1f
    *(bytes<0>*)<sym> = t561;

    // 0x142064b01: mov dword ptr [r12 + 0x19c], eax
    *(uint8_t*)0x7fff001fefdf = t562;
    *(uint8_t*)0x7fff001fefde = t563;
    *(uint8_t*)0x7fff001fefdd = t564;
    *(uint8_t*)0x7fff001fefdc = t565;
    *(uint32_t*)0x7fff001fefdc = v10684;

    // 0x142064b15: mov dword ptr [r12 + 0x1a0], eax
    *(uint8_t*)0x7fff001fefe3 = 0x32;
    *(uint8_t*)0x7fff001fefe2 = 0x77;
    *(uint8_t*)0x7fff001fefe1 = 0xf2;
    *(uint8_t*)0x7fff001fefe0 = 0x49;
    *(uint32_t*)0x7fff001fefe0 = 0x3277f249;

    // 0x142064b3f: mov qword ptr [r12 + 0x1a4], rcx
    *(uint8_t*)0x7fff001fefeb = 0xe2;
    *(uint8_t*)0x7fff001fefea = 0xeb;
    *(uint8_t*)0x7fff001fefe9 = 0xaa;
    *(uint8_t*)0x7fff001fefe8 = 0x22;
    *(uint8_t*)0x7fff001fefe7 = 0x98;
    *(uint8_t*)0x7fff001fefe6 = 0xf6;
    *(uint8_t*)0x7fff001fefe5 = 0x65;
    *(uint64_t*)0x7fff001fefe4 = v10729;

    // 0x142064b69: mov qword ptr [r12 + 0x1ac], rcx
    *(uint8_t*)0x7fff001feff3 = 0xe4;
    *(uint8_t*)0x7fff001feff2 = 0x8e;
    *(uint8_t*)0x7fff001feff1 = 0x6d;
    *(uint8_t*)0x7fff001feff0 = 0xa2;
    *(uint8_t*)0x7fff001fefef = 0xe0;
    *(uint8_t*)0x7fff001fefee = 0xab;
    *(uint8_t*)0x7fff001fefed = 0x60;
    *(uint64_t*)0x7fff001fefec = v10772;

    // 0x140435833: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x43;
    *(uint8_t*)0x7fff001fee39 = 0x58;
    *(uint64_t*)0x7fff001fee38 = 0x140435838;

    // 0x140435840: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x43;
    *(uint8_t*)0x7fff001feff9 = 0x58;
    *(uint64_t*)0x7fff001feff8 = 0x140435844;

    // 0x646302e3161e6ece: add byte ptr [rax], al
    *(uint8_t*)0x646302e3161e5c42 = 0x4e;
```
