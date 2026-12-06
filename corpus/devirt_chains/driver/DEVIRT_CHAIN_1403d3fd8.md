# Devirtualized pseudocode — chain driver_1403d3fd8

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403d3fd8` |
| seed | `0xef1de951ef7e8e4f` |
| insns_emulated | `4000` |
| expected_insns | `1216` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x3f2f58633fec5989` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1135 |
| raw mem_writes | 6792 |
| stmts after lifting | 7927 |
| constant-only writes before fold | 6958 |
| constant-only writes after fold  | 6958 |
| byte-stores coalesced | 133 |
| stmts killed by DCE | 6291 |
| CSE duplicate RHS avoided | 15 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.17 |

## Final register state (meta.final_regs)

```
   rax = 0x3f2f58633fec4445
   rcx = 0x1
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x3f2f58633fec598b
```

## CSE common sub-expressions

```
    t1 = (v2917 - v2906)
    t2 = (v2938 - v2910)
    t3 = (v2950 * v2831)
    t4 = (v2958 ^ v2956)
    t5 = (v2960 * v2956)
    t6 = (v2971 >> 0x3c)
    t7 = (v2980 >> 0x20)
    t8 = (v2982 >> (zext<64>(extract<7:0>(v2973)) & 0x3f))
    t9 = (v2996 + v2940)
   t10 = (v2989 ^ v2967)
   t11 = (v3006 * v2956)
   t12 = (v3019 ^ v3017)
   t13 = (v3021 * v3017)
   t14 = (v3032 >> 0x3c)
   t15 = (v3041 >> 0x20)
   t16 = (v3043 >> (zext<64>(extract<7:0>(v3034)) & 0x3f))
   t17 = (v3050 ^ v3028)
   t18 = (v3057 * v3017)
   t19 = (v3013 ^ v3064)
   t20 = (v3077 ^ v3068)
   t21 = (v3088 ^ v3086)
   t22 = (v3101 * v3086)
   t23 = (v3112 >> 0x3c)
   t24 = (v3121 >> 0x20)
   t25 = (v3123 >> (zext<64>(extract<7:0>(v3114)) & 0x3f))
   t26 = (v3130 ^ v3108)
   t27 = (v3137 * v3086)
   t28 = (v3144 ^ v3075)
   t29 = (v3166 ^ v3148)
   t30 = (v3168 | v3079)
   t31 = concat(0x0, ((v3187 == 1) ? 0x1 : 0x0))
   t32 = (v2952 ^ v3191)
   t33 = (v3193 * v3191)
   t34 = (v3204 >> 0x3c)
   t35 = (v3213 >> 0x20)
   t36 = (v3215 >> (zext<64>(extract<7:0>(v3206)) & 0x3f))
   t37 = (v3222 ^ v3200)
   t38 = (v3229 * v3191)
   t39 = (v3236 ^ v3075)
   t40 = concat(0x0, ((v3255 == 1) ? 0x1 : 0x0))
   t41 = zext<?>(v3261)
   t42 = (v3273 - v3271)
   t43 = (v2910 + v3275)
   t44 = (v3291 + v3283)
   t45 = (v2998 * v3269)
   t46 = (v3293 + v3301)
   t47 = (v3353 + v2050)
   t48 = (v3548 - v3541)
   t49 = (v3558 + v3550)
   t50 = (v3541 + v3275)
   t51 = (v3576 + v3568)
   t52 = (v3560 * v3305)
   t53 = (v3578 + v3586)
   t54 = (v3621 + v3417)
   t55 = (v3609 + v3623)
   t56 = (v2919 - v3672)
   t57 = (v3687 + v3679)
   t58 = (v3672 + v3275)
   t59 = (v3705 + v3697)
   t60 = (v3689 * v3305)
   t61 = (v3707 + v3715)
   t62 = (v3796 * v3305)
   t63 = (v3822 + v3830)
   t64 = (v3851 + v2906)
   t65 = (v3853 + v3844)
   t66 = (v3905 * v3305)
   t67 = (v3923 + v3931)
   t68 = (v3949 * v3445)
   t69 = (v4003 * v3305)
   t70 = (v4021 + v4029)
   t71 = (v4151 * v3305)
   t72 = (v4159 + v4115)
   t73 = (v4174 + v3804)
   t74 = (v4321 * v3305)
   t75 = (v4370 + v4378)
   t76 = (v6342 ^ v6338)
   t77 = (v6344 * v6338)
   t78 = (v6355 >> 0x3c)
   t79 = (v6364 >> 0x20)
   t80 = (v6366 >> (zext<64>(extract<7:0>(v6357)) & 0x3f))
   t81 = (v6382 ^ v6380)
   t82 = (v6384 * v6380)
   t83 = (v6395 >> 0x3c)
   t84 = (v6404 >> 0x20)
   t85 = (v6406 >> (zext<64>(extract<7:0>(v6397)) & 0x3f))
   t86 = (v6373 ^ v6351)
   t87 = (v6420 * v6338)
   t88 = (v6413 ^ v6391)
   t89 = (v6431 * v6380)
   t90 = (v6438 ^ v6427)
   t91 = (v6449 ^ v6442)
   t92 = (v6460 ^ v6458)
   t93 = (v6462 * v6458)
   t94 = (v6473 >> 0x3c)
   t95 = (v6482 >> 0x20)
   t96 = (v6484 >> (zext<64>(extract<7:0>(v6475)) & 0x3f))
   t97 = (v6491 ^ v6469)
   t98 = (v6498 * v6458)
   t99 = (v6505 ^ v6427)
  t100 = (v6516 ^ v6509)
  t101 = (v6518 | v6451)
  t102 = concat(0x9e8726, ((v6573 == 1) ? 0x1 : 0x0))
  t103 = (v6579 ^ v6577)
  t104 = (v6583 * v6577)
  t105 = (v6594 >> 0x3c)
  t106 = (v6603 >> 0x20)
  t107 = (v6605 >> (zext<64>(extract<7:0>(v6596)) & 0x3f))
  t108 = (v6612 ^ v6590)
  t109 = (v6636 * v6577)
  t110 = (v6643 ^ v6427)
  t111 = concat(0x0, ((v6676 == 1) ? 0x1 : 0x0))
  t112 = (v6581 ^ v6682)
  t113 = (v6684 * v6682)
  t114 = (v6695 >> 0x3c)
  t115 = (v6704 >> 0x20)
  t116 = (v6706 >> (zext<64>(extract<7:0>(v6697)) & 0x3f))
  t117 = (v6713 ^ v6691)
  t118 = (v6729 * v6682)
  t119 = (v6736 ^ v6427)
  t120 = (v6760 - v6169)
  t121 = (v6792 + v6784)
  t122 = (v6813 ^ v6811)
  t123 = (v6815 * v6811)
  t124 = (v6826 >> 0x3c)
  t125 = (v6835 >> 0x20)
  t126 = (v6837 >> (zext<64>(extract<7:0>(v6828)) & 0x3f))
  t127 = (v6844 ^ v6822)
  t128 = (v6851 * v6811)
  t129 = (v6858 ^ v3075)
  t130 = (v6882 - v6169)
  t131 = (v6937 + v6929)
  t132 = (v7036 - v7029)
  t133 = (v7046 + v7038)
  t134 = (v7255 + v7231)
  t135 = (v7463 * v7465)
  t136 = (v7471 - v3417)
  t137 = (v7473 + v7467)
  t138 = (v7481 - v7491)
  t139 = (v7508 + v7506)
  t140 = (v7491 + v3623)
  t141 = (v7526 + v7518)
  t142 = (v7528 + v7538)
  t143 = (v3519 + v4105)
  t144 = (v7550 + v4115)
  t145 = (v7618 * v7465)
  t146 = (v7688 * v7690)
  t147 = (v7700 * v7696)
  t148 = (v7702 + v7692)
  t149 = (v7696 * v7686)
  t150 = (v7729 * v7690)
  t151 = (v7731 + v7714)
  t152 = (v7747 * v7690)
  t153 = (v7749 + v7714)
  t154 = (v7791 * v7789)
  t155 = (v7961 * v7963)
  t156 = (v7971 * v7969)
  t157 = (v8148 + v7973)
  t158 = (v8164 + v8157)
  t159 = (v8180 * v7963)
  t160 = (v8191 * v3432)
  t161 = (v7965 + v8197)
  t162 = (v8187 - v8197)
  t163 = (v8197 + v8217)
  t164 = (v8193 - v8221)
  t165 = (v8229 + v7973)
  t166 = (v8201 + v8251)
  t167 = (v8209 - v8251)
  t168 = -(v8297)
  t169 = (v8347 + v2906)
  t170 = (v8349 + v8340)
  t171 = (v8369 - v8365)
  t172 = (v8393 - v8385)
  t173 = (v8415 + v8407)
  t174 = -(v8407)
  t175 = (v8607 + v8456)
  t176 = (v8617 + v8609)
  t177 = (v8771 - v8745)
  t178 = (v8791 + v8789)
  t179 = extract<63:56>(v2048)
  t180 = extract<55:48>(v2048)
  t181 = extract<47:40>(v2048)
  t182 = extract<39:32>(v2048)
  t183 = extract<31:24>(v2048)
  t184 = extract<23:16>(v2048)
  t185 = extract<15:8>(v2048)
  t186 = extract<63:56>(v2050)
  t187 = extract<55:48>(v2050)
  t188 = extract<47:40>(v2050)
  t189 = extract<39:32>(v2050)
  t190 = extract<31:24>(v2050)
  t191 = extract<23:16>(v2050)
  t192 = extract<15:8>(v2050)
  t193 = extract<63:56>(v2054)
  t194 = extract<55:48>(v2054)
  t195 = extract<47:40>(v2054)
  t196 = extract<39:32>(v2054)
  t197 = extract<31:24>(v2054)
  t198 = extract<23:16>(v2054)
  t199 = extract<15:8>(v2054)
  t200 = extract<63:56>(v2058)
  t201 = extract<55:48>(v2058)
  t202 = extract<47:40>(v2058)
  t203 = extract<39:32>(v2058)
  t204 = extract<31:24>(v2058)
  t205 = extract<23:16>(v2058)
  t206 = extract<15:8>(v2058)
  t207 = extract<63:56>(v2056)
  t208 = extract<55:48>(v2056)
  t209 = extract<47:40>(v2056)
  t210 = extract<39:32>(v2056)
  t211 = extract<31:24>(v2056)
  t212 = extract<23:16>(v2056)
  t213 = extract<15:8>(v2056)
  t214 = extract<63:56>(v2051)
  t215 = extract<55:48>(v2051)
  t216 = extract<47:40>(v2051)
  t217 = extract<39:32>(v2051)
  t218 = extract<31:24>(v2051)
  t219 = extract<23:16>(v2051)
  t220 = extract<15:8>(v2051)
  t221 = extract<63:56>(v2053)
  t222 = extract<55:48>(v2053)
  t223 = extract<47:40>(v2053)
  t224 = extract<39:32>(v2053)
  t225 = extract<31:24>(v2053)
  t226 = extract<23:16>(v2053)
  t227 = extract<15:8>(v2053)
  t228 = extract<63:56>(v2055)
  t229 = extract<55:48>(v2055)
  t230 = extract<47:40>(v2055)
  t231 = extract<39:32>(v2055)
  t232 = extract<31:24>(v2055)
  t233 = extract<23:16>(v2055)
  t234 = extract<15:8>(v2055)
  t235 = extract<63:56>(v2057)
  t236 = extract<55:48>(v2057)
  t237 = extract<47:40>(v2057)
  t238 = extract<39:32>(v2057)
  t239 = extract<31:24>(v2057)
  t240 = extract<23:16>(v2057)
  t241 = extract<15:8>(v2057)
  t242 = extract<63:56>(v2403)
  t243 = extract<55:48>(v2403)
  t244 = extract<47:40>(v2403)
  t245 = extract<39:32>(v2403)
  t246 = extract<31:24>(v2403)
  t247 = extract<23:16>(v2403)
  t248 = extract<15:8>(v2403)
  t249 = extract<63:56>(v2059)
  t250 = extract<55:48>(v2059)
  t251 = extract<47:40>(v2059)
  t252 = extract<39:32>(v2059)
  t253 = extract<31:24>(v2059)
  t254 = extract<23:16>(v2059)
  t255 = extract<15:8>(v2059)
  t256 = extract<63:56>(v2049)
  t257 = extract<55:48>(v2049)
  t258 = extract<47:40>(v2049)
  t259 = extract<39:32>(v2049)
  t260 = extract<31:24>(v2049)
  t261 = extract<23:16>(v2049)
  t262 = extract<15:8>(v2049)
  t263 = extract<63:56>(v2831)
  t264 = extract<55:48>(v2831)
  t265 = extract<47:40>(v2831)
  t266 = extract<39:32>(v2831)
  t267 = extract<31:24>(v2831)
  t268 = extract<23:16>(v2831)
  t269 = extract<15:8>(v2831)
  t270 = extract<63:56>(v2906)
  t271 = extract<55:48>(v2906)
  t272 = extract<47:40>(v2906)
  t273 = extract<39:32>(v2906)
  t274 = extract<31:24>(v2906)
  t275 = extract<23:16>(v2906)
  t276 = extract<15:8>(v2906)
  t277 = extract<63:56>(v2952)
  t278 = extract<55:48>(v2952)
  t279 = extract<47:40>(v2952)
  t280 = extract<39:32>(v2952)
  t281 = extract<31:24>(v2952)
  t282 = extract<23:16>(v2952)
  t283 = extract<15:8>(v2952)
  t284 = extract<63:56>(v3075)
  t285 = extract<55:48>(v3075)
  t286 = extract<47:40>(v3075)
  t287 = extract<39:32>(v3075)
  t288 = extract<31:24>(v3075)
  t289 = extract<23:16>(v3075)
  t290 = extract<15:8>(v3075)
  t291 = (v3240 - v3247)
  t292 = (extract<31:0>(v3259) & extract<31:0>(v3189))
  t293 = extract<63:56>(v3357)
  t294 = extract<55:48>(v3357)
  t295 = extract<47:40>(v3357)
  t296 = extract<39:32>(v3357)
  t297 = extract<31:24>(v3357)
  t298 = extract<23:16>(v3357)
  t299 = extract<15:8>(v3357)
  t300 = extract<63:56>(v3389)
  t301 = extract<55:48>(v3389)
  t302 = extract<47:40>(v3389)
  t303 = extract<39:32>(v3389)
  t304 = extract<31:24>(v3389)
  t305 = extract<23:16>(v3389)
  t306 = extract<15:8>(v3389)
  t307 = extract<63:56>(v3402)
  t308 = extract<55:48>(v3402)
  t309 = extract<47:40>(v3402)
  t310 = extract<39:32>(v3402)
  t311 = extract<31:24>(v3402)
  t312 = extract<23:16>(v3402)
  t313 = extract<15:8>(v3402)
  t314 = extract<63:56>(v3432)
  t315 = extract<55:48>(v3432)
  t316 = extract<47:40>(v3432)
  t317 = extract<39:32>(v3432)
  t318 = extract<31:24>(v3432)
  t319 = extract<23:16>(v3432)
  t320 = extract<15:8>(v3432)
  t321 = extract<63:56>(v3445)
  t322 = extract<55:48>(v3445)
  t323 = extract<47:40>(v3445)
  t324 = extract<39:32>(v3445)
  t325 = extract<31:24>(v3445)
  t326 = extract<23:16>(v3445)
  t327 = extract<15:8>(v3445)
  t328 = extract<63:56>(v3458)
  t329 = extract<55:48>(v3458)
  t330 = extract<47:40>(v3458)
  t331 = extract<39:32>(v3458)
  t332 = extract<31:24>(v3458)
  t333 = extract<23:16>(v3458)
  t334 = extract<15:8>(v3458)
  t335 = extract<63:56>(v3519)
  t336 = extract<55:48>(v3519)
  t337 = extract<47:40>(v3519)
  t338 = extract<39:32>(v3519)
  t339 = extract<31:24>(v3519)
  t340 = extract<23:16>(v3519)
  t341 = extract<15:8>(v3519)
  t342 = extract<63:56>(v3623)
  t343 = extract<55:48>(v3623)
  t344 = extract<47:40>(v3623)
  t345 = extract<39:32>(v3623)
  t346 = extract<31:24>(v3623)
  t347 = extract<23:16>(v3623)
  t348 = extract<15:8>(v3623)
  t349 = extract<63:56>(v3649)
  t350 = extract<55:48>(v3649)
  t351 = extract<47:40>(v3649)
  t352 = extract<39:32>(v3649)
  t353 = extract<31:24>(v3649)
  t354 = extract<23:16>(v3649)
  t355 = extract<15:8>(v3649)
  t356 = extract<63:56>(v3861)
  t357 = extract<55:48>(v3861)
  t358 = extract<47:40>(v3861)
  t359 = extract<39:32>(v3861)
  t360 = extract<31:24>(v3861)
  t361 = extract<23:16>(v3861)
  t362 = extract<15:8>(v3861)
  t363 = extract<63:56>(v3956)
  t364 = extract<55:48>(v3956)
  t365 = extract<47:40>(v3956)
  t366 = extract<39:32>(v3956)
  t367 = extract<31:24>(v3956)
  t368 = extract<23:16>(v3956)
  t369 = extract<15:8>(v3956)
  t370 = extract<63:56>((v3519 + v4105))
  t371 = extract<55:48>((v3519 + v4105))
  t372 = extract<47:40>((v3519 + v4105))
  t373 = extract<39:32>((v3519 + v4105))
  t374 = extract<31:24>((v3519 + v4105))
  t375 = extract<23:16>((v3519 + v4105))
  t376 = extract<15:8>((v3519 + v4105))
  t377 = extract<63:56>(v3305)
  t378 = extract<55:48>(v3305)
  t379 = extract<47:40>(v3305)
  t380 = extract<39:32>(v3305)
  t381 = extract<31:24>(v3261)
  t382 = extract<23:16>(v3261)
  t383 = extract<15:8>(v3261)
  t384 = (v6654 - v6661)
  t385 = extract<63:56>(v6740)
  t386 = extract<55:48>(v6740)
  t387 = extract<47:40>(v6740)
  t388 = extract<39:32>(v6740)
  t389 = extract<31:24>(v6740)
  t390 = extract<23:16>(v6740)
  t391 = extract<15:8>(v6740)
  t392 = extract<63:56>(v6862)
  t393 = extract<55:48>(v6862)
  t394 = extract<47:40>(v6862)
  t395 = extract<39:32>(v6862)
  t396 = extract<31:24>(v6862)
  t397 = extract<23:16>(v6862)
  t398 = extract<15:8>(v6862)
  t399 = extract<63:56>(v7259)
  t400 = extract<55:48>(v7259)
  t401 = extract<47:40>(v7259)
  t402 = extract<39:32>(v7259)
  t403 = extract<31:24>(v7259)
  t404 = extract<23:16>(v7259)
  t405 = extract<15:8>(v7259)
  t406 = extract<63:56>(v7554)
  t407 = extract<55:48>(v7554)
  t408 = extract<47:40>(v7554)
  t409 = extract<39:32>(v7554)
  t410 = extract<31:24>(v7554)
  t411 = extract<23:16>(v7554)
  t412 = extract<15:8>(v7554)
  t413 = extract<63:56>(v7628)
  t414 = extract<55:48>(v7628)
  t415 = extract<47:40>(v7628)
  t416 = extract<39:32>(v7628)
  t417 = extract<31:24>(v7628)
  t418 = extract<23:16>(v7628)
  t419 = extract<15:8>(v7628)
  t420 = extract<63:56>(v7801)
  t421 = extract<55:48>(v7801)
  t422 = extract<47:40>(v7801)
  t423 = extract<39:32>(v7801)
  t424 = extract<31:24>(v7801)
  t425 = extract<23:16>(v7801)
  t426 = extract<15:8>(v7801)
  t427 = extract<63:56>(v8036)
  t428 = extract<55:48>(v8036)
  t429 = extract<47:40>(v8036)
  t430 = extract<39:32>(v8036)
  t431 = extract<31:24>(v8036)
  t432 = extract<23:16>(v8036)
  t433 = extract<15:8>(v8036)
  t434 = extract<63:56>(v7542)
  t435 = extract<55:48>(v7542)
  t436 = extract<47:40>(v7542)
  t437 = extract<39:32>(v7542)
  t438 = extract<31:24>(v7542)
  t439 = extract<23:16>(v7542)
  t440 = extract<15:8>(v7542)
  t441 = extract<63:56>(v8073)
  t442 = extract<55:48>(v8073)
  t443 = extract<47:40>(v8073)
  t444 = extract<39:32>(v8073)
  t445 = extract<31:24>(v8073)
  t446 = extract<23:16>(v8073)
  t447 = extract<15:8>(v8073)
  t448 = extract<63:56>(v8099)
  t449 = extract<55:48>(v8099)
  t450 = extract<47:40>(v8099)
  t451 = extract<39:32>(v8099)
  t452 = extract<31:24>(v8099)
  t453 = extract<23:16>(v8099)
  t454 = extract<15:8>(v8099)
  t455 = extract<63:56>(v7781)
  t456 = extract<55:48>(v7781)
  t457 = extract<47:40>(v7781)
  t458 = extract<39:32>(v7781)
  t459 = extract<31:24>(v7781)
  t460 = extract<23:16>(v7781)
  t461 = extract<15:8>(v7781)
  t462 = extract<63:56>(v8131)
  t463 = extract<55:48>(v8131)
  t464 = extract<47:40>(v8131)
  t465 = extract<39:32>(v8131)
  t466 = extract<31:24>(v8131)
  t467 = extract<23:16>(v8131)
  t468 = extract<15:8>(v8131)
  t469 = extract<63:56>(v8319)
  t470 = extract<55:48>(v8319)
  t471 = extract<47:40>(v8319)
  t472 = extract<39:32>(v8319)
  t473 = extract<31:24>(v8319)
  t474 = extract<23:16>(v8319)
  t475 = extract<15:8>(v8319)
  t476 = extract<63:56>(v8437)
  t477 = extract<55:48>(v8437)
  t478 = extract<47:40>(v8437)
  t479 = extract<39:32>(v8437)
  t480 = extract<31:24>(v8437)
  t481 = extract<23:16>(v8437)
  t482 = extract<15:8>(v8437)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x140fe3e89: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140dea424: mov rbp, rsp
    rbp = v2809;

    // 0x140dea42e: mov rdx, qword ptr [r12 + 0xf8]
    rdx = v2053;

    // 0x140dea43d: mov r15, qword ptr [r12 + 0x1b0]
    r15 = v2770;

    // 0x140dea471: mov r14, qword ptr [r12 + 0x120]
    r14 = v2057;

    // 0x140dea48d: sub rdi, r14
    rdi = t1;

    // 0x140dea497: mov r9, rdi
    r9 = v2919;

    // 0x140dea49a: sub r9, rsi
    r9 = t2;

    // 0x140dea4ab: imul rax, rdx
    rax = t3;

    // 0x140dea4b9: mov r11, rax
    r11 = v2952;

    // 0x140dea4bc: xor r11, r10
    r11 = t4;

    // 0x140dea4bf: imul r11, r10
    r11 = t5;

    // 0x140dea4c3: mov rcx, r11
    rcx = v2967;

    // 0x140dea4c6: shr rcx, 0x3c
    rcx = t6;

    // 0x140dea4ca: mov r8, r11
    r8 = v2967;

    // 0x140dea4cd: shr r8, 0x20
    r8 = t7;

    // 0x140dea4d1: shr r8, cl
    r8 = t8;

    // 0x140dea4de: add rdx, r9
    rdx = t9;

    // 0x140dea4e1: xor r8, r11
    r8 = t10;

    // 0x140dea4e4: imul r8, r10
    r8 = t11;

    // 0x140dea4f2: mov r10, rax
    r10 = v2952;

    // 0x140dea4f5: xor r10, r9
    r10 = t12;

    // 0x140dea4f8: imul r10, r9
    r10 = t13;

    // 0x140dea4fc: mov rcx, r10
    rcx = v3028;

    // 0x140dea4ff: shr rcx, 0x3c
    rcx = t14;

    // 0x140dea503: mov r11, r10
    r11 = v3028;

    // 0x140dea506: shr r11, 0x20
    r11 = t15;

    // 0x140dea50a: shr r11, cl
    r11 = t16;

    // 0x140dea50d: xor r11, r10
    r11 = t17;

    // 0x140dea510: imul r11, r9
    r11 = t18;

    // 0x140dea514: xor r8, r11
    r8 = t19;

    // 0x140dea517: mov r13, r11
    r13 = v3064;

    // 0x140dea524: xor r9, r8
    r9 = t20;

    // 0x140dea531: mov r10, rax
    r10 = v2952;

    // 0x140dea538: xor r10, r8
    r10 = t21;

    // 0x140dea53b: imul r10, r8
    r10 = t22;

    // 0x140dea53f: mov rcx, r10
    rcx = v3108;

    // 0x140dea542: shr rcx, 0x3c
    rcx = t23;

    // 0x140dea546: mov r11, r10
    r11 = v3108;

    // 0x140dea549: shr r11, 0x20
    r11 = t24;

    // 0x140dea54d: shr r11, cl
    r11 = t25;

    // 0x140dea550: xor r11, r10
    r11 = t26;

    // 0x140dea553: imul r11, r8
    r11 = t27;

    // 0x140dea557: xor r11, r13
    r11 = t28;

    // 0x140dea568: xor rcx, r11
    rcx = t29;

    // 0x140dea56d: or rcx, r9
    rcx = t30;

    // 0x140dea570: sete bl
    rbx = t31;

    // 0x140dea57d: xor rax, r8
    rax = t32;

    // 0x140dea580: imul rax, r8
    rax = t33;

    // 0x140dea584: mov rcx, rax
    rcx = v3200;

    // 0x140dea587: shr rcx, 0x3c
    rcx = t34;

    // 0x140dea58b: mov r10, rax
    r10 = v3200;

    // 0x140dea58e: shr r10, 0x20
    r10 = t35;

    // 0x140dea592: shr r10, cl
    r10 = t36;

    // 0x140dea595: xor r10, rax
    r10 = t37;

    // 0x140dea598: imul r10, r8
    r10 = t38;

    // 0x140dea59c: xor r10, r13
    r10 = t39;

    // 0x140dea5b1: sete cl
    rcx = t40;

    // 0x140dea5b4: and ecx, ebx
    rcx = t41;

    // 0x140dea5b6: mov r9, rcx
    r9 = v3262;

    // 0x140dea5c0: mov rcx, r14
    rcx = v2906;

    // 0x140dea5c3: sub rcx, r10
    rcx = t42;

    // 0x140dea5c6: add rsi, rcx
    rsi = t43;

    // 0x140dea5d3: add r8, rsi
    r8 = t44;

    // 0x140dea5d6: imul rdx, r9
    rdx = t45;

    // 0x140dea5da: mov r14, r9
    r14 = v3269;

    // 0x140dea5dd: add r8, rdx
    r8 = t46;

    // 0x140dea5e0: mov rsi, qword ptr [rbp - 0x10]
    rsi = v2893;

    // 0x140dea611: add rdx, qword ptr [r12 + 0x30]
    rdx = t47;

    // 0x140dea61a: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x140dea625: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x140dea631: mov rax, qword ptr [r12 + 0x50]
    rax = v2054;

    // 0x140dea63d: mov rax, qword ptr [r12 + 0xa8]
    rax = v2315;

    // 0x140dea645: mov r11, qword ptr [r12 + 0xc0]
    r11 = v2390;

    // 0x140dea64d: mov rdx, qword ptr [r12 + 0xf0]
    rdx = v2406;

    // 0x140dea659: mov rdx, qword ptr [r12 + 0x100]
    rdx = v2055;

    // 0x140dea668: mov r13, qword ptr [r12 + 0x150]
    r13 = v2403;

    // 0x140dea677: mov rdx, qword ptr [r12 + 0x170]
    rdx = v2049;

    // 0x140dea6a3: mov rdx, qword ptr [r12 + 0x1a0]
    rdx = v2742;

    // 0x140dea6b2: mov rdx, qword ptr [r12 + 0x1a8]
    rdx = v2755;

    // 0x140dea6be: mov r9, qword ptr [r12 + 0xe8]
    r9 = v2051;

    // 0x140dea6db: mov r9, rdi
    r9 = v2919;

    // 0x140dea6de: sub r9, r8
    r9 = t48;

    // 0x140dea6eb: add r10, r9
    r10 = t49;

    // 0x140dea6ee: add r8, rcx
    r8 = t50;

    // 0x140dea6fb: add r9, r8
    r9 = t51;

    // 0x140dea6fe: imul r10, r14
    r10 = t52;

    // 0x140dea702: add r9, r10
    r9 = t53;

    // 0x140dea723: mov rdx, qword ptr [rbp - 0x50]
    rdx = v2952;

    // 0x140dea727: lea r8, [rdx + r11]
    r8 = t54;

    // 0x140dea732: mov rbx, r11
    rbx = v3417;

    // 0x140dea73c: add r10, r8
    r10 = t55;

    // 0x140dea757: sub rdi, r8
    rdi = t56;

    // 0x140dea764: add r9, rdi
    r9 = t57;

    // 0x140dea767: add r8, rcx
    r8 = t58;

    // 0x140dea774: add rcx, r8
    rcx = t59;

    // 0x140dea777: imul r9, r14
    r9 = t60;

    // 0x140dea77b: add rcx, r9
    rcx = t61;

    // 0x140dea798: mov r11, rsi
    r11 = v3315;

    // 0x140dea7b0: mov r9, r15
    r9 = v2844;

    // 0x140dea7bd: mov rdi, r10
    rdi = v3776;

    // 0x140dea7e3: imul r8, r14
    r8 = t62;

    // 0x140dea7e7: add rdi, r8
    rdi = t63;

    // 0x140dea801: add r8, qword ptr [rbp - 0xc8]
    r8 = t64;

    // 0x140dea808: add r8, rcx
    r8 = t65;

    // 0x140dea820: mov rdi, r10
    rdi = v3776;

    // 0x140dea843: imul r8, r14
    r8 = t66;

    // 0x140dea847: add rdi, r8
    rdi = t67;

    // 0x140dea85b: imul rcx, r13
    rcx = t68;

    // 0x140dea877: mov rdi, r10
    rdi = v3776;

    // 0x140dea89a: imul r8, r14
    r8 = t69;

    // 0x140dea89e: add rdi, r8
    rdi = t70;

    // 0x140dea902: imul rdi, r14
    rdi = t71;

    // 0x140dea90a: add rdi, rsi
    rdi = t72;

    // 0x140dea90d: add rdi, rax
    rdi = t73;

    // 0x140dea914: mov rbx, r11
    rbx = v3746;

    // 0x140dea992: imul r8, rdi
    r8 = v4294;

    // 0x140dea9ad: imul r9, r14
    r9 = t74;

    // 0x140dea9b1: add rax, r9
    rax = t75;

    // 0x140dea9b4: mov rdx, rax
    rdx = v4382;

    // 0x140dea9bc: mov r11, qword ptr [rbp - 0x38]
    r11 = v3419;

    // 0x140dea9c0: mov r15, r11
    r15 = v4394;

    // 0x140dea9cd: mov r12, r11
    r12 = v4394;

    // 0x140dea9de: mov rax, r8
    rax = v4432;

    // 0x140dea9ec: mov rcx, rsi
    rcx = v4445;

    // 0x140dea9fa: add rcx, r9
    rcx = v4458;

    // 0x140dea9fd: mov r10, rcx
    r10 = v4462;

    // 0x140deaa00: add rcx, rax
    rcx = v4438;

    // 0x140deaa6c: mov rbx, r11
    rbx = v4394;

    // 0x140deaa82: mov r15, rax
    r15 = v4504;

    // 0x140deab3c: mov r13, qword ptr [rbp - 0x18]
    r13 = v3772;

    // 0x140deab68: mov rdi, qword ptr [rbp - 0x40]
    rdi = v3506;

    // 0x140deab6c: mov r9, rdi
    r9 = v5018;

    // 0x140deab76: mov rcx, r9
    rcx = v5029;

    // 0x140deab7d: mov rax, r9
    rax = v5029;

    // 0x140deab94: mov r10, rdi
    r10 = v5018;

    // 0x140deab9e: mov rcx, r10
    rcx = v5076;

    // 0x140deaba5: mov rbx, r10
    rbx = v5076;

    // 0x140deabba: mov r10, rbx
    r10 = v5116;

    // 0x140deabc7: mov r9, rdi
    r9 = v5018;

    // 0x140deabd1: mov rcx, r9
    rcx = v5133;

    // 0x140deabd8: mov rbx, r9
    rbx = v5133;

    // 0x140deabee: add r8, rdx
    r8 = v4961;

    // 0x140deac32: mov rbx, rdi
    rbx = v5018;

    // 0x140deac3c: mov rcx, rbx
    rcx = v5271;

    // 0x140deac43: mov r14, rbx
    r14 = v5271;

    // 0x140deac83: mov rdx, rdi
    rdx = v5018;

    // 0x140deac8d: mov rcx, rdx
    rcx = v5374;

    // 0x140deac94: mov rbx, rdx
    rbx = v5374;

    // 0x140deacc8: mov r12, rax
    r12 = v5455;

    // 0x140deacdc: mov rsi, r11
    rsi = v4394;

    // 0x140deacdf: xor rsi, rdx
    rsi = v5475;

    // 0x140deace6: mov rcx, rsi
    rcx = v5486;

    // 0x140deaced: mov rax, rsi
    rax = v5486;

    // 0x140dead01: mov r14, r11
    r14 = v4394;

    // 0x140dead04: xor r14, rbx
    r14 = v5515;

    // 0x140dead0b: mov rcx, r14
    rcx = v5526;

    // 0x140dead12: mov r15, r14
    r15 = v5526;

    // 0x140dead44: mov rbx, r11
    rbx = v4394;

    // 0x140dead47: xor rbx, rdx
    rbx = v5593;

    // 0x140dead4e: mov rcx, rbx
    rcx = v5604;

    // 0x140dead55: mov r14, rbx
    r14 = v5604;

    // 0x140dead8c: mov rbx, r11
    rbx = v4394;

    // 0x140dead8f: xor rbx, rsi
    rbx = v5680;

    // 0x140dead96: mov rcx, rbx
    rcx = v5691;

    // 0x140dead9d: mov r14, rbx
    r14 = v5691;

    // 0x140deadc4: mov rdi, rsi
    rdi = v5755;

    // 0x140deadd1: mov rbx, r11
    rbx = v4394;

    // 0x140deadd4: xor rbx, rsi
    rbx = v5759;

    // 0x140deaddb: mov rcx, rbx
    rcx = v5770;

    // 0x140deade2: mov r10, rbx
    r10 = v5770;

    // 0x140deae06: mov rax, r10
    rax = v5828;

    // 0x140deae09: sub rax, r9
    rax = v5846;

    // 0x140deae1d: add rdx, r9
    rdx = v5660;

    // 0x140deae2a: mov r9, r11
    r9 = v4394;

    // 0x140deae2d: xor r9, rsi
    r9 = v5878;

    // 0x140deae34: mov rcx, r9
    rcx = v5889;

    // 0x140deae3b: mov rax, r9
    rax = v5889;

    // 0x140deae52: mov r14, r11
    r14 = v4394;

    // 0x140deae55: xor r14, rbx
    r14 = v5925;

    // 0x140deae5c: mov rcx, r14
    rcx = v5936;

    // 0x140deae63: mov r9, r14
    r9 = v5936;

    // 0x140deae85: mov rbx, r11
    rbx = v4394;

    // 0x140deae88: xor rbx, rsi
    rbx = v5987;

    // 0x140deae8f: mov rcx, rbx
    rcx = v5998;

    // 0x140deae96: mov r14, rbx
    r14 = v5998;

    // 0x140deaed1: mov rbx, r11
    rbx = v4394;

    // 0x140deaed4: xor rbx, r9
    rbx = v6070;

    // 0x140deaedb: mov rcx, rbx
    rcx = v6081;

    // 0x140deaee2: mov r14, rbx
    r14 = v6081;

    // 0x140deaf06: mov r8, qword ptr [rbp - 0x28]
    r8 = v4251;

    // 0x140deaf1e: sub r9, rdx
    r9 = v6159;

    // 0x140deaf21: imul r9, rdi
    r9 = v6161;

    // 0x140deaf37: mov r8, rcx
    r8 = v6188;

    // 0x140deaf48: xor r11, rsi
    r11 = v6208;

    // 0x140deaf4f: mov rcx, r11
    rcx = v6217;

    // 0x140deaf56: mov r10, r11
    r10 = v6217;

    // 0x140deaf71: mov rax, r10
    rax = v6257;

    // 0x140deaf74: sub rax, rdx
    rax = v6275;

    // 0x140deaf8b: lea rax, [r9 + rsi]
    rax = v6169;

    // 0x140deaf96: add rax, rdx
    rax = v6307;

    // 0x140deafb0: mov r11, qword ptr [rbp - 0xe0]
    r11 = v3956;

    // 0x140deafb7: mov r14, r11
    r14 = v6340;

    // 0x140deafba: xor r14, rbx
    r14 = t76;

    // 0x140deafbd: imul r14, rbx
    r14 = t77;

    // 0x140deafc1: mov rcx, r14
    rcx = v6351;

    // 0x140deafc4: shr rcx, 0x3c
    rcx = t78;

    // 0x140deafc8: mov rax, r14
    rax = v6351;

    // 0x140deafcb: shr rax, 0x20
    rax = t79;

    // 0x140deafcf: shr rax, cl
    rax = t80;

    // 0x140deafdc: mov r12, r11
    r12 = v6340;

    // 0x140deafdf: xor r12, r15
    r12 = t81;

    // 0x140deafe2: imul r12, r15
    r12 = t82;

    // 0x140deafe6: mov rcx, r12
    rcx = v6391;

    // 0x140deafe9: shr rcx, 0x3c
    rcx = t83;

    // 0x140deafed: mov r13, r12
    r13 = v6391;

    // 0x140deaff0: shr r13, 0x20
    r13 = t84;

    // 0x140deaff4: shr r13, cl
    r13 = t85;

    // 0x140deaff7: xor rax, r14
    rax = t86;

    // 0x140deaffa: imul rax, rbx
    rax = t87;

    // 0x140deaffe: xor r13, r12
    r13 = t88;

    // 0x140deb001: imul r13, r15
    r13 = t89;

    // 0x140deb005: xor r13, rax
    r13 = t90;

    // 0x140deb012: xor rbx, r13
    rbx = t91;

    // 0x140deb01f: mov r15, r11
    r15 = v6340;

    // 0x140deb022: xor r15, r14
    r15 = t92;

    // 0x140deb025: imul r15, r14
    r15 = t93;

    // 0x140deb029: mov rcx, r15
    rcx = v6469;

    // 0x140deb02c: shr rcx, 0x3c
    rcx = t94;

    // 0x140deb030: mov r12, r15
    r12 = v6469;

    // 0x140deb033: shr r12, 0x20
    r12 = t95;

    // 0x140deb037: shr r12, cl
    r12 = t96;

    // 0x140deb03a: xor r12, r15
    r12 = t97;

    // 0x140deb03d: imul r12, r14
    r12 = t98;

    // 0x140deb041: xor r12, rax
    r12 = t99;

    // 0x140deb04e: xor rcx, r12
    rcx = t100;

    // 0x140deb051: mov r8, qword ptr [rbp - 0x18]
    r8 = v3772;

    // 0x140deb063: mov r10, qword ptr [rbp - 0x10]
    r10 = v2893;

    // 0x140deb079: or rcx, rbx
    rcx = t101;

    // 0x140deb07c: sete r15b
    r15 = t102;

    // 0x140deb08a: mov r12, r11
    r12 = v6340;

    // 0x140deb08d: mov r14, r11
    r14 = v6340;

    // 0x140deb090: xor r12, rbx
    r12 = t103;

    // 0x140deb093: imul r12, rbx
    r12 = t104;

    // 0x140deb097: mov rcx, r12
    rcx = v6590;

    // 0x140deb09a: shr rcx, 0x3c
    rcx = t105;

    // 0x140deb09e: mov r13, r12
    r13 = v6590;

    // 0x140deb0a1: shr r13, 0x20
    r13 = t106;

    // 0x140deb0a5: shr r13, cl
    r13 = t107;

    // 0x140deb0a8: mov rcx, qword ptr [rbp - 0x30]
    rcx = v4341;

    // 0x140deb0ac: mov r8, qword ptr [rbp - 0x68]
    r8 = v4480;

    // 0x140deb0b0: mov r11, qword ptr [rbp - 0xe8]
    r11 = v5177;

    // 0x140deb0bb: xor r13, r12
    r13 = t108;

    // 0x140deb0be: imul r13, rbx
    r13 = t109;

    // 0x140deb0c5: xor r13, rax
    r13 = t110;

    // 0x140deb0d8: sete r8b
    r8 = t111;

    // 0x140deb0dc: mov r12, r8
    r12 = v6678;

    // 0x140deb0e9: xor r14, r8
    r14 = t112;

    // 0x140deb0ec: imul r14, r8
    r14 = t113;

    // 0x140deb0f0: mov rcx, r14
    rcx = v6691;

    // 0x140deb0f3: shr rcx, 0x3c
    rcx = t114;

    // 0x140deb0f7: mov rbx, r14
    rbx = v6691;

    // 0x140deb0fa: shr rbx, 0x20
    rbx = t115;

    // 0x140deb0fe: shr rbx, cl
    rbx = t116;

    // 0x140deb108: xor rbx, r14
    rbx = t117;

    // 0x140deb10b: imul rbx, r8
    rbx = t118;

    // 0x140deb10f: xor rbx, rax
    rbx = t119;

    // 0x140deb116: mov rcx, rbx
    rcx = v6740;

    // 0x140deb119: sub rcx, rdx
    rcx = v6758;

    // 0x140deb11c: sub rcx, r9
    rcx = t120;

    // 0x140deb11f: sub rcx, rsi
    rcx = v6768;

    // 0x140deb122: sub rcx, rdi
    rcx = v6776;

    // 0x140deb12f: add rax, rcx
    rax = t121;

    // 0x140deb132: mov r11, qword ptr [rbp - 0x60]
    r11 = v3305;

    // 0x140deb143: mov rbx, qword ptr [rbp - 0x50]
    rbx = v2952;

    // 0x140deb147: xor rbx, r8
    rbx = t122;

    // 0x140deb14a: imul rbx, r8
    rbx = t123;

    // 0x140deb14e: mov rcx, rbx
    rcx = v6822;

    // 0x140deb151: shr rcx, 0x3c
    rcx = t124;

    // 0x140deb155: mov r10, rbx
    r10 = v6822;

    // 0x140deb158: shr r10, 0x20
    r10 = t125;

    // 0x140deb15c: shr r10, cl
    r10 = t126;

    // 0x140deb15f: xor r10, rbx
    r10 = t127;

    // 0x140deb162: imul r10, r8
    r10 = t128;

    // 0x140deb166: xor r10, qword ptr [rbp - 0x70]
    r10 = t129;

    // 0x140deb16e: mov rcx, r10
    rcx = v6862;

    // 0x140deb171: sub rcx, rdx
    rcx = v6880;

    // 0x140deb174: sub rcx, r9
    rcx = t130;

    // 0x140deb177: sub rcx, rsi
    rcx = v6890;

    // 0x140deb182: sub rcx, rdi
    rcx = v6898;

    // 0x140deb185: sub rcx, rax
    rcx = v6921;

    // 0x140deb192: add rsi, rcx
    rsi = t131;

    // 0x140deb195: add rdx, qword ptr [rbp - 0xd0]
    rdx = v3376;

    // 0x140deb1a3: add rdx, rdi
    rdx = v6955;

    // 0x140deb1a6: add rdx, rax
    rdx = v6963;

    // 0x140deb1ba: mov r9, r11
    r9 = v6804;

    // 0x140deb1c1: add rax, rsi
    rax = v6981;

    // 0x140deb1d2: mov r8, qword ptr [rbp - 0x18]
    r8 = v3772;

    // 0x140deb1d9: mov rax, qword ptr [rbp - 0x118]
    rax = v3389;

    // 0x140deb1e0: sub rax, rdx
    rax = t132;

    // 0x140deb1ed: add rcx, rax
    rcx = t133;

    // 0x140deb201: mov rbx, qword ptr [rbp - 0x28]
    rbx = v6188;

    // 0x140deb205: or rsi, rbx
    rsi = v7076;

    // 0x140deb21c: sub rdi, rsi
    rdi = v7098;

    // 0x140deb22c: sub rcx, rsi
    rcx = v7048;

    // 0x140deb22f: add rsi, rdx
    rsi = v7029;

    // 0x140deb232: mov r11, qword ptr [rbp - 0xa0]
    r11 = v6551;

    // 0x140deb23d: sub rcx, r8
    rcx = v7124;

    // 0x140deb240: add rsi, r8
    rsi = v7132;

    // 0x140deb250: mov rdx, r12
    rdx = v6722;

    // 0x140deb253: or rdx, r9
    rdx = v6993;

    // 0x140deb25a: add rdi, rcx
    rdi = v7164;

    // 0x140deb264: mov rdi, qword ptr [rbp - 0x20]
    rdi = v2863;

    // 0x140deb268: or rdi, rax
    rdi = v7211;

    // 0x140deb278: mov rsi, qword ptr [rbp - 0x128]
    rsi = v3338;

    // 0x140deb283: or rdi, rdx
    rdi = v7213;

    // 0x140deb28a: mov rcx, qword ptr [rbp - 0x80]
    rcx = v3357;

    // 0x140deb28e: imul rcx, rdi
    rcx = v7253;

    // 0x140deb292: add rcx, rax
    rcx = t134;

    // 0x140deb299: mov rdi, qword ptr [rbp - 0x138]
    rdi = v3493;

    // 0x140deb2a0: mov r9, qword ptr [rbp - 0x38]
    r9 = v3419;

    // 0x140deb2a7: mov r13, qword ptr [rbp - 0x40]
    r13 = v5438;

    // 0x140deb2af: or r13, qword ptr [rbp - 0xb8]
    r13 = v7292;

    // 0x140deb2b6: mov r10, qword ptr [rbp - 0xb0]
    r10 = v5799;

    // 0x140deb2bd: or r13, r10
    r13 = v7299;

    // 0x140deb2c0: mov rax, r13
    rax = v7308;

    // 0x140deb2c3: imul rax, r9
    rax = v7282;

    // 0x140deb2cb: mov r12, qword ptr [rbp - 0x78]
    r12 = v4961;

    // 0x140deb2cf: sub r12, r14
    r12 = v7323;

    // 0x140deb2d2: mov r8, qword ptr [rbp - 0xa8]
    r8 = v6141;

    // 0x140deb2d9: imul r12, r8
    r12 = v7325;

    // 0x140deb2e3: mov rcx, r9
    rcx = v7347;

    // 0x140deb2e6: mov r9, qword ptr [rbp - 0x108]
    r9 = v4060;

    // 0x140deb2f3: mov rax, rcx
    rax = v7355;

    // 0x140deb2fa: sub r9, rax
    r9 = v7367;

    // 0x140deb304: sub rcx, rax
    rcx = v7355;

    // 0x140deb307: sub rcx, r9
    rcx = v7401;

    // 0x140deb30a: mov r15, r9
    r15 = v7397;

    // 0x140deb311: mov r9, rcx
    r9 = v7419;

    // 0x140deb314: mov rdi, rdx
    rdi = v7174;

    // 0x140deb317: or rdi, r11
    rdi = v7140;

    // 0x140deb32c: add rdx, rsi
    rdx = v7229;

    // 0x140deb33d: mov rsi, qword ptr [rbp - 0x158]
    rsi = v2831;

    // 0x140deb344: imul rcx, rsi
    rcx = t135;

    // 0x140deb348: mov rdx, qword ptr [rbp - 0x150]
    rdx = v3402;

    // 0x140deb34f: sub rdx, qword ptr [rbp - 0x90]
    rdx = t136;

    // 0x140deb356: add rdx, rcx
    rdx = t137;

    // 0x140deb367: sub rdx, rcx
    rdx = t138;

    // 0x140deb36a: mov r11, rdx
    r11 = v7498;

    // 0x140deb377: add rdx, r11
    rdx = t139;

    // 0x140deb37a: add rcx, qword ptr [rbp - 0x148]
    rcx = t140;

    // 0x140deb38b: add r11, rcx
    r11 = t141;

    // 0x140deb38e: mov rcx, qword ptr [rbp - 0x20]
    rcx = v7235;

    // 0x140deb392: imul rdx, rcx
    rdx = v7510;

    // 0x140deb396: add r11, rdx
    r11 = t142;

    // 0x140deb399: imul rcx, qword ptr [rbp - 0x58]
    rcx = t143;

    // 0x140deb39e: add rcx, qword ptr [rbp - 0x110]
    rcx = t144;

    // 0x140deb3a9: mov rcx, r12
    rcx = v7335;

    // 0x140deb3ac: add rcx, r14
    rcx = v7573;

    // 0x140deb3af: add rcx, rax
    rcx = v7575;

    // 0x140deb3b2: add rcx, r15
    rcx = v7583;

    // 0x140deb3b5: add rcx, r9
    rcx = v7591;

    // 0x140deb3c6: imul rax, rsi
    rax = t145;

    // 0x140deb3ce: add rax, rsi
    rax = v7465;

    // 0x140deb3d5: mov rsi, qword ptr [rbp - 0x40]
    rsi = v5438;

    // 0x140deb3d9: or rsi, r10
    rsi = v7647;

    // 0x140deb3e0: mov r9, rbx
    r9 = v7076;

    // 0x140deb3e3: or r9, r8
    r9 = v7333;

    // 0x140deb3e9: or rsi, qword ptr [rbp - 0xb8]
    rsi = v7672;

    // 0x140deb3fe: mov r8, qword ptr [rbp - 0xc0]
    r8 = v3432;

    // 0x140deb405: imul rdx, r8
    rdx = t146;

    // 0x140deb409: imul rsi, r8
    rsi = v7690;

    // 0x140deb417: imul rax, rsi
    rax = t147;

    // 0x140deb41b: add rax, rdx
    rax = t148;

    // 0x140deb41e: imul rsi, rcx
    rsi = t149;

    // 0x140deb422: mov rcx, qword ptr [rbp - 0x30]
    rcx = v6722;

    // 0x140deb426: mov rbx, qword ptr [rbp - 0xa0]
    rbx = v6551;

    // 0x140deb42d: or rcx, rbx
    rcx = v7720;

    // 0x140deb43a: imul rdx, r8
    rdx = t150;

    // 0x140deb43e: add rdx, rsi
    rdx = t151;

    // 0x140deb44f: imul r14, r8
    r14 = t152;

    // 0x140deb453: add r14, rsi
    r14 = t153;

    // 0x140deb456: add rax, rdx
    rax = v7706;

    // 0x140deb459: sub r14, rdx
    r14 = v7753;

    // 0x140deb461: add r14, rax
    r14 = v7761;

    // 0x140deb464: mov rax, qword ptr [rbp - 0x140]
    rax = v3445;

    // 0x140deb475: imul rcx, rax
    rcx = t154;

    // 0x140deb47d: add rcx, rax
    rcx = v7789;

    // 0x140deb484: mov r8, qword ptr [rbp - 0x88]
    r8 = v3471;

    // 0x140deb4f0: mov r15, qword ptr [rbp - 0x160]
    r15 = v3458;

    // 0x140deb4f7: imul rdi, r15
    rdi = t155;

    // 0x140deb505: mov r8, r15
    r8 = v7963;

    // 0x140deb508: imul r8, r10
    r8 = t156;

    // 0x140deb51a: mov r12, qword ptr [rbp - 0x130]
    r12 = v2673;

    // 0x140deb521: mov rax, qword ptr [rbp - 0x10]
    rax = v7006;

    // 0x140deb529: mov rax, qword ptr [rbp - 0x70]
    rax = v7185;

    // 0x140deb532: mov rax, qword ptr [rbp - 0x80]
    rax = v7259;

    // 0x140deb53b: mov rax, qword ptr [rbp - 0x38]
    rax = v7444;

    // 0x140deb549: mov rax, qword ptr [rbp - 0x20]
    rax = v7554;

    // 0x140deb555: mov rax, qword ptr [rbp - 0x78]
    rax = v7599;

    // 0x140deb561: mov rax, qword ptr [rbp - 0x58]
    rax = v7628;

    // 0x140deb579: mov rax, qword ptr [rbp - 0x48]
    rax = v7801;

    // 0x140deb585: mov rcx, qword ptr [rbp - 0x88]
    rcx = v7906;

    // 0x140deb5a0: add rcx, r8
    rcx = t157;

    // 0x140deb5a3: add rcx, rax
    rcx = t158;

    // 0x140deb5a9: imul r10, r15
    r10 = t159;

    // 0x140deb5b7: imul rax, qword ptr [rbp - 0xc0]
    rax = t160;

    // 0x140deb5bf: imul rcx, r13
    rcx = v8172;

    // 0x140deb5c3: add rdi, rcx
    rdi = t161;

    // 0x140deb5c6: sub r10, rcx
    r10 = t162;

    // 0x140deb5c9: imul r9, r10
    r9 = v8209;

    // 0x140deb5cd: add rcx, r9
    rcx = t163;

    // 0x140deb5d0: sub rax, rcx
    rax = t164;

    // 0x140deb5d3: add rax, r8
    rax = t165;

    // 0x140deb5d6: mov r15, rbx
    r15 = v7720;

    // 0x140deb5dd: add r9, rax
    r9 = v8217;

    // 0x140deb5e0: add rdi, r9
    rdi = t166;

    // 0x140deb5e3: sub r10, r9
    r10 = t167;

    // 0x140deb5e6: add rax, rcx
    rax = v8221;

    // 0x140deb5e9: mov rbx, qword ptr [rbp - 0x30]
    rbx = v6722;

    // 0x140deb5f1: add rdi, r10
    rdi = v8259;

    // 0x140deb5f4: add rax, r10
    rax = v8275;

    // 0x140deb5f7: neg rax
    rax = t168;

    // 0x140deb5fa: mov r11, qword ptr [rbp - 0x60]
    r11 = v6804;

    // 0x140deb602: add rax, rdi
    rax = v8289;

    // 0x140deb625: add rcx, qword ptr [rbp - 0xc8]
    rcx = t169;

    // 0x140deb62c: add rcx, rax
    rcx = t170;

    // 0x140deb62f: imul rcx, r13
    rcx = v8357;

    // 0x140deb63d: sub rax, rcx
    rax = t171;

    // 0x140deb640: mov r9, qword ptr [rbp - 0x28]
    r9 = v6188;

    // 0x140deb648: add rax, rcx
    rax = v8365;

    // 0x140deb655: sub rcx, rax
    rcx = t172;

    // 0x140deb65c: add rcx, rax
    rcx = v8385;

    // 0x140deb669: add rax, rcx
    rax = t173;

    // 0x140deb66c: neg rcx
    rcx = t174;

    // 0x140deb673: add rax, rcx
    rax = v8417;

    // 0x140deb67e: mov rdi, qword ptr [rbp - 0xd0]
    rdi = v3376;

    // 0x140deb685: mov r14, qword ptr [rbp - 0x90]
    r14 = v3417;

    // 0x140deb69a: mov rdx, rax
    rdx = v8462;

    // 0x140deb6a0: mov r10, qword ptr [rbp - 0x100]
    r10 = v5455;

    // 0x140deb6ab: mov r8, qword ptr [rbp - 0xf8]
    r8 = v5828;

    // 0x140deb6b2: sub r8, rdx
    r8 = v8480;

    // 0x140deb6c2: add rdx, rcx
    rdx = v8460;

    // 0x140deb6c5: mov r13, qword ptr [rbp - 0xb0]
    r13 = v5799;

    // 0x140deb6d0: add rdx, rsi
    rdx = v8500;

    // 0x140deb6e4: add rcx, rdx
    rcx = v8514;

    // 0x140deb6f8: add rdx, rcx
    rdx = v8536;

    // 0x140deb70f: add rcx, rax
    rcx = v8576;

    // 0x140deb71a: mov rcx, qword ptr [rbp - 0x68]
    rcx = v6740;

    // 0x140deb71e: add rcx, rdi
    rcx = t175;

    // 0x140deb72b: add rax, rcx
    rax = t176;

    // 0x140deb74a: add rax, rdx
    rax = v8619;

    // 0x140deb751: sub rdx, rax
    rdx = v8635;

    // 0x140deb754: add rax, rcx
    rax = v8629;

    // 0x140deb761: add rcx, rax
    rcx = v8667;

    // 0x140deb768: add rcx, rdx
    rcx = v8669;

    // 0x140deb77c: or rax, r11
    rax = v8709;

    // 0x140deb789: imul rcx, rax
    rcx = v8718;

    // 0x140deb7a2: mov rdx, qword ptr [rbp - 0x120]
    rdx = v5196;

    // 0x140deb7a9: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v6257;

    // 0x140deb7c4: mov rcx, qword ptr [rbp - 0x50]
    rcx = v6862;

    // 0x140deb7c8: sub rcx, rdx
    rcx = t177;

    // 0x140deb7cb: sub rcx, rax
    rcx = v8773;

    // 0x140deb7ce: mov r8, rcx
    r8 = v8781;

    // 0x140deb7db: add rcx, r8
    rcx = t178;

    // 0x140deb7e1: add rdx, rax
    rdx = v8801;

    // 0x140deb7f5: add rax, rcx
    rax = v8819;

    // 0x140deb818: add rcx, rax
    rcx = v8856;

    // 0x140deb81f: sub rax, rcx
    rax = v8852;

    // 0x140deb82c: add rdx, rax
    rdx = v8878;

    // 0x140deb82f: imul rdx, qword ptr [rbp - 0xa8]
    rdx = v8880;

    // 0x140deb84b: sub rax, rsi
    rax = v8892;

    // 0x140deb85f: sub rax, rdi
    rax = v8914;

    // 0x140deb881: sub rax, r8
    rax = v8936;

    // 0x140deb88b: add r10, r14
    r10 = v8458;

    // 0x140deb88e: add r10, rcx
    r10 = v8984;

    // 0x140deb894: add r10, rsi
    r10 = v9000;

    // 0x140deb897: add r10, rdi
    r10 = v9008;

    // 0x140deb89a: add r10, r8
    r10 = v9016;

    // 0x140deb89d: add r10, rax
    r10 = v9024;

    // 0x140deb8b8: pop rbp
    rbp = v2057;

    // 0x140461359: mov rsp, r12
    rsp = v8008;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v8023;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v8036;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v8049;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v7542;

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
    r9 = v8073;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v8086;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v8099;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v7781;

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
    rbx = v8131;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v8319;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140461369: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t179;
    *(uint8_t*)0x7fff001fee4e = t180;
    *(uint8_t*)0x7fff001fee4d = t181;
    *(uint8_t*)0x7fff001fee4c = t182;
    *(uint8_t*)0x7fff001fee4b = t183;
    *(uint8_t*)0x7fff001fee4a = t184;
    *(uint8_t*)0x7fff001fee49 = t185;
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
    *(uint8_t*)0x7fff001fee77 = t186;
    *(uint8_t*)0x7fff001fee76 = t187;
    *(uint8_t*)0x7fff001fee75 = t188;
    *(uint8_t*)0x7fff001fee74 = t189;
    *(uint8_t*)0x7fff001fee73 = t190;
    *(uint8_t*)0x7fff001fee72 = t191;
    *(uint8_t*)0x7fff001fee71 = t192;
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
    *(uint8_t*)0x7fff001fee97 = t193;
    *(uint8_t*)0x7fff001fee96 = t194;
    *(uint8_t*)0x7fff001fee95 = t195;
    *(uint8_t*)0x7fff001fee94 = t196;
    *(uint8_t*)0x7fff001fee93 = t197;
    *(uint8_t*)0x7fff001fee92 = t198;
    *(uint8_t*)0x7fff001fee91 = t199;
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
    *(uint8_t*)0x7fff001feecf = t200;
    *(uint8_t*)0x7fff001feece = t201;
    *(uint8_t*)0x7fff001feecd = t202;
    *(uint8_t*)0x7fff001feecc = t203;
    *(uint8_t*)0x7fff001feecb = t204;
    *(uint8_t*)0x7fff001feeca = t205;
    *(uint8_t*)0x7fff001feec9 = t206;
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
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t207;
    *(uint8_t*)0x7fff001fee26 = t208;
    *(uint8_t*)0x7fff001fee25 = t209;
    *(uint8_t*)0x7fff001fee24 = t210;
    *(uint8_t*)0x7fff001fee23 = t211;
    *(uint8_t*)0x7fff001fee22 = t212;
    *(uint8_t*)0x7fff001fee21 = t213;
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
    *(uint8_t*)0x7fff001fef2f = t214;
    *(uint8_t*)0x7fff001fef2e = t215;
    *(uint8_t*)0x7fff001fef2d = t216;
    *(uint8_t*)0x7fff001fef2c = t217;
    *(uint8_t*)0x7fff001fef2b = t218;
    *(uint8_t*)0x7fff001fef2a = t219;
    *(uint8_t*)0x7fff001fef29 = t220;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t221;
    *(uint8_t*)0x7fff001fef3e = t222;
    *(uint8_t*)0x7fff001fef3d = t223;
    *(uint8_t*)0x7fff001fef3c = t224;
    *(uint8_t*)0x7fff001fef3b = t225;
    *(uint8_t*)0x7fff001fef3a = t226;
    *(uint8_t*)0x7fff001fef39 = t227;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t228;
    *(uint8_t*)0x7fff001fef46 = t229;
    *(uint8_t*)0x7fff001fef45 = t230;
    *(uint8_t*)0x7fff001fef44 = t231;
    *(uint8_t*)0x7fff001fef43 = t232;
    *(uint8_t*)0x7fff001fef42 = t233;
    *(uint8_t*)0x7fff001fef41 = t234;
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
    *(uint8_t*)0x7fff001fef67 = t235;
    *(uint8_t*)0x7fff001fef66 = t236;
    *(uint8_t*)0x7fff001fef65 = t237;
    *(uint8_t*)0x7fff001fef64 = t238;
    *(uint8_t*)0x7fff001fef63 = t239;
    *(uint8_t*)0x7fff001fef62 = t240;
    *(uint8_t*)0x7fff001fef61 = t241;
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
    *(uint8_t*)0x7fff001fef97 = t242;
    *(uint8_t*)0x7fff001fef96 = t243;
    *(uint8_t*)0x7fff001fef95 = t244;
    *(uint8_t*)0x7fff001fef94 = t245;
    *(uint8_t*)0x7fff001fef93 = t246;
    *(uint8_t*)0x7fff001fef92 = t247;
    *(uint8_t*)0x7fff001fef91 = t248;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t249;
    *(uint8_t*)0x7fff001fef9e = t250;
    *(uint8_t*)0x7fff001fef9d = t251;
    *(uint8_t*)0x7fff001fef9c = t252;
    *(uint8_t*)0x7fff001fef9b = t253;
    *(uint8_t*)0x7fff001fef9a = t254;
    *(uint8_t*)0x7fff001fef99 = t255;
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
    *(uint8_t*)0x7fff001fefb7 = t256;
    *(uint8_t*)0x7fff001fefb6 = t257;
    *(uint8_t*)0x7fff001fefb5 = t258;
    *(uint8_t*)0x7fff001fefb4 = t259;
    *(uint8_t*)0x7fff001fefb3 = t260;
    *(uint8_t*)0x7fff001fefb2 = t261;
    *(uint8_t*)0x7fff001fefb1 = t262;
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

    // 0x1403d3fef: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x140fe3e9a: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x140fe3ea8: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x140fe3eba: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2742;

    // 0x140fe3ecc: mov qword ptr [r12 + 0x1a8], rdx
    *(uint64_t*)0x7fff001fefe8 = v2755;

    // 0x140fe3ee1: mov qword ptr [r12 + 0x1b0], rdx
    *(uint64_t*)0x7fff001feff0 = v2770;

    // 0x140dea423: push rbp
    *(uint8_t*)0x7fff001fee37 = t235;
    *(uint8_t*)0x7fff001fee36 = t236;
    *(uint8_t*)0x7fff001fee35 = t237;
    *(uint8_t*)0x7fff001fee34 = t238;
    *(uint8_t*)0x7fff001fee33 = t239;
    *(uint8_t*)0x7fff001fee32 = t240;
    *(uint8_t*)0x7fff001fee31 = t241;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140dea436: mov qword ptr [rbp - 0x158], rdx
    *(uint8_t*)0x7fff001fecdf = t263;
    *(uint8_t*)0x7fff001fecde = t264;
    *(uint8_t*)0x7fff001fecdd = t265;
    *(uint8_t*)0x7fff001fecdc = t266;
    *(uint8_t*)0x7fff001fecdb = t267;
    *(uint8_t*)0x7fff001fecda = t268;
    *(uint8_t*)0x7fff001fecd9 = t269;
    *(uint64_t*)0x7fff001fecd8 = v2831;

    // 0x140dea451: cmp r15, rax
    *(bytes<0>*)<sym> = 0xcabbdd113571474f;

    // 0x140dea457: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v2863;

    // 0x140dea467: cmp r15, rax
    *(bytes<0>*)<sym> = 0xcabbdd1135714750;

    // 0x140dea46d: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v2893;

    // 0x140dea490: mov qword ptr [rbp - 0xc8], r14
    *(uint8_t*)0x7fff001fed6f = t270;
    *(uint8_t*)0x7fff001fed6e = t271;
    *(uint8_t*)0x7fff001fed6d = t272;
    *(uint8_t*)0x7fff001fed6c = t273;
    *(uint8_t*)0x7fff001fed6b = t274;
    *(uint8_t*)0x7fff001fed6a = t275;
    *(uint8_t*)0x7fff001fed69 = t276;
    *(uint64_t*)0x7fff001fed68 = v2906;

    // 0x140dea534: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t277;
    *(uint8_t*)0x7fff001fede6 = t278;
    *(uint8_t*)0x7fff001fede5 = t279;
    *(uint8_t*)0x7fff001fede4 = t280;
    *(uint8_t*)0x7fff001fede3 = t281;
    *(uint8_t*)0x7fff001fede2 = t282;
    *(uint8_t*)0x7fff001fede1 = t283;
    *(uint64_t*)0x7fff001fede0 = v2952;

    // 0x140dea55a: mov qword ptr [rbp - 0x70], r13
    *(uint8_t*)0x7fff001fedc7 = t284;
    *(uint8_t*)0x7fff001fedc6 = t285;
    *(uint8_t*)0x7fff001fedc5 = t286;
    *(uint8_t*)0x7fff001fedc4 = t287;
    *(uint8_t*)0x7fff001fedc3 = t288;
    *(uint8_t*)0x7fff001fedc2 = t289;
    *(uint8_t*)0x7fff001fedc1 = t290;
    *(uint64_t*)0x7fff001fedc0 = v3075;

    // 0x140dea5a9: cmp r10, rcx
    *(bytes<0>*)<sym> = t291;

    // 0x140dea5b4: and ecx, ebx
    *(bytes<0>*)<sym> = t292;

    // 0x140dea5fc: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x60;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x4;
    *(uint64_t*)0x7fff001fed08 = v3338;

    // 0x140dea616: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fedb7 = t293;
    *(uint8_t*)0x7fff001fedb6 = t294;
    *(uint8_t*)0x7fff001fedb5 = t295;
    *(uint8_t*)0x7fff001fedb4 = t296;
    *(uint8_t*)0x7fff001fedb3 = t297;
    *(uint8_t*)0x7fff001fedb2 = t298;
    *(uint8_t*)0x7fff001fedb1 = t299;
    *(uint64_t*)0x7fff001fedb0 = v3357;

    // 0x140dea61e: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = 0x59;
    *(uint8_t*)0x7fff001fed66 = 0xa;
    *(uint8_t*)0x7fff001fed65 = 0x42;
    *(uint8_t*)0x7fff001fed64 = 0x10;
    *(uint8_t*)0x7fff001fed63 = 0x3d;
    *(uint8_t*)0x7fff001fed62 = 0x8f;
    *(uint8_t*)0x7fff001fed61 = 0x4a;
    *(uint64_t*)0x7fff001fed60 = v3376;

    // 0x140dea62a: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = t300;
    *(uint8_t*)0x7fff001fed1e = t301;
    *(uint8_t*)0x7fff001fed1d = t302;
    *(uint8_t*)0x7fff001fed1c = t303;
    *(uint8_t*)0x7fff001fed1b = t304;
    *(uint8_t*)0x7fff001fed1a = t305;
    *(uint8_t*)0x7fff001fed19 = t306;
    *(uint64_t*)0x7fff001fed18 = v3389;

    // 0x140dea636: mov qword ptr [rbp - 0x150], rax
    *(uint8_t*)0x7fff001fece7 = t307;
    *(uint8_t*)0x7fff001fece6 = t308;
    *(uint8_t*)0x7fff001fece5 = t309;
    *(uint8_t*)0x7fff001fece4 = t310;
    *(uint8_t*)0x7fff001fece3 = t311;
    *(uint8_t*)0x7fff001fece2 = t312;
    *(uint8_t*)0x7fff001fece1 = t313;
    *(uint64_t*)0x7fff001fece0 = v3402;

    // 0x140dea655: mov qword ptr [rbp - 0x38], rdx
    *(uint64_t*)0x7fff001fedf8 = v3419;

    // 0x140dea661: mov qword ptr [rbp - 0xc0], rdx
    *(uint8_t*)0x7fff001fed77 = t314;
    *(uint8_t*)0x7fff001fed76 = t315;
    *(uint8_t*)0x7fff001fed75 = t316;
    *(uint8_t*)0x7fff001fed74 = t317;
    *(uint8_t*)0x7fff001fed73 = t318;
    *(uint8_t*)0x7fff001fed72 = t319;
    *(uint8_t*)0x7fff001fed71 = t320;
    *(uint64_t*)0x7fff001fed70 = v3432;

    // 0x140dea670: mov qword ptr [rbp - 0x140], r13
    *(uint8_t*)0x7fff001fecf7 = t321;
    *(uint8_t*)0x7fff001fecf6 = t322;
    *(uint8_t*)0x7fff001fecf5 = t323;
    *(uint8_t*)0x7fff001fecf4 = t324;
    *(uint8_t*)0x7fff001fecf3 = t325;
    *(uint8_t*)0x7fff001fecf2 = t326;
    *(uint8_t*)0x7fff001fecf1 = t327;
    *(uint64_t*)0x7fff001fecf0 = v3445;

    // 0x140dea67f: mov qword ptr [rbp - 0x160], rdx
    *(uint8_t*)0x7fff001fecd7 = t328;
    *(uint8_t*)0x7fff001fecd6 = t329;
    *(uint8_t*)0x7fff001fecd5 = t330;
    *(uint8_t*)0x7fff001fecd4 = t331;
    *(uint8_t*)0x7fff001fecd3 = t332;
    *(uint8_t*)0x7fff001fecd2 = t333;
    *(uint8_t*)0x7fff001fecd1 = t334;
    *(uint64_t*)0x7fff001fecd0 = v3458;

    // 0x140dea68e: mov qword ptr [rbp - 0x88], rdx
    *(uint64_t*)0x7fff001feda8 = v3471;

    // 0x140dea69d: mov dword ptr [rbp - 0x94], edx
    *(uint8_t*)0x7fff001fed9f = 0x26;
    *(uint8_t*)0x7fff001fed9e = 0x6c;
    *(uint8_t*)0x7fff001fed9d = 0xef;
    *(uint8_t*)0x7fff001fed9c = 0x78;
    *(uint32_t*)0x7fff001fed9c = 0x266cef78;

    // 0x140dea6ab: mov qword ptr [rbp - 0x138], rdx
    *(uint8_t*)0x7fff001fecff = 0xa7;
    *(uint8_t*)0x7fff001fecfe = 0x4f;
    *(uint8_t*)0x7fff001fecfd = 0xab;
    *(uint8_t*)0x7fff001fecfc = 0xde;
    *(uint8_t*)0x7fff001fecfb = 0xf;
    *(uint8_t*)0x7fff001fecfa = 0xca;
    *(uint8_t*)0x7fff001fecf9 = 0x69;
    *(uint64_t*)0x7fff001fecf8 = v3493;

    // 0x140dea6ba: mov qword ptr [rbp - 0x40], rdx
    *(uint64_t*)0x7fff001fedf0 = v3506;

    // 0x140dea6c6: mov qword ptr [rbp - 0x58], r9
    *(uint8_t*)0x7fff001feddf = t335;
    *(uint8_t*)0x7fff001fedde = t336;
    *(uint8_t*)0x7fff001feddd = t337;
    *(uint8_t*)0x7fff001feddc = t338;
    *(uint8_t*)0x7fff001feddb = t339;
    *(uint8_t*)0x7fff001fedda = t340;
    *(uint8_t*)0x7fff001fedd9 = t341;
    *(uint64_t*)0x7fff001fedd8 = v3519;

    // 0x140dea72b: mov qword ptr [rbp - 0x148], r8
    *(uint8_t*)0x7fff001fecef = t342;
    *(uint8_t*)0x7fff001fecee = t343;
    *(uint8_t*)0x7fff001feced = t344;
    *(uint8_t*)0x7fff001fecec = t345;
    *(uint8_t*)0x7fff001feceb = t346;
    *(uint8_t*)0x7fff001fecea = t347;
    *(uint8_t*)0x7fff001fece9 = t348;
    *(uint64_t*)0x7fff001fece8 = v3623;

    // 0x140dea735: mov qword ptr [rbp - 0x90], r11
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x1;
    *(uint8_t*)0x7fff001feda3 = 0x40;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x3d;
    *(uint64_t*)0x7fff001feda0 = v3417;

    // 0x140dea746: mov qword ptr [r9 + rdx], r10
    *(uint8_t*)0x7fff001fecc7 = t349;
    *(uint8_t*)0x7fff001fecc6 = t350;
    *(uint8_t*)0x7fff001fecc5 = t351;
    *(uint8_t*)0x7fff001fecc4 = t352;
    *(uint8_t*)0x7fff001fecc3 = t353;
    *(uint8_t*)0x7fff001fecc2 = t354;
    *(uint8_t*)0x7fff001fecc1 = t355;
    *(uint64_t*)0x7fff001fecc0 = v3649;

    // 0x140dea79f: mov qword ptr [rcx + rdx], r8
    *(uint64_t*)0x7fff001fecc0 = v3738;

    // 0x140dea80f: mov qword ptr [rdi + rdx], r8
    *(uint8_t*)0x7fff001fecc7 = t356;
    *(uint8_t*)0x7fff001fecc6 = t357;
    *(uint8_t*)0x7fff001fecc5 = t358;
    *(uint8_t*)0x7fff001fecc4 = t359;
    *(uint8_t*)0x7fff001fecc3 = t360;
    *(uint8_t*)0x7fff001fecc2 = t361;
    *(uint8_t*)0x7fff001fecc1 = t362;
    *(uint64_t*)0x7fff001fecc0 = v3861;

    // 0x140dea85f: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = t363;
    *(uint8_t*)0x7fff001fed56 = t364;
    *(uint8_t*)0x7fff001fed55 = t365;
    *(uint8_t*)0x7fff001fed54 = t366;
    *(uint8_t*)0x7fff001fed53 = t367;
    *(uint8_t*)0x7fff001fed52 = t368;
    *(uint8_t*)0x7fff001fed51 = t369;
    *(uint64_t*)0x7fff001fed50 = v3956;

    // 0x140dea866: mov qword ptr [rdi + rdx], rcx
    *(uint8_t*)0x7fff001fecc7 = t363;
    *(uint8_t*)0x7fff001fecc6 = t364;
    *(uint8_t*)0x7fff001fecc5 = t365;
    *(uint8_t*)0x7fff001fecc4 = t366;
    *(uint8_t*)0x7fff001fecc3 = t367;
    *(uint8_t*)0x7fff001fecc2 = t368;
    *(uint8_t*)0x7fff001fecc1 = t369;
    *(uint64_t*)0x7fff001fecc0 = v3956;

    // 0x140dea8be: mov qword ptr [rbp - 0x108], rsi
    *(uint8_t*)0x7fff001fed2f = 0x3a;
    *(uint8_t*)0x7fff001fed2e = 0xc9;
    *(uint8_t*)0x7fff001fed2d = 0x74;
    *(uint8_t*)0x7fff001fed2c = 0xad;
    *(uint8_t*)0x7fff001fed2b = 0xc8;
    *(uint8_t*)0x7fff001fed2a = 0xed;
    *(uint8_t*)0x7fff001fed29 = 0xc5;
    *(uint64_t*)0x7fff001fed28 = v4060;

    // 0x140dea8c9: mov qword ptr [rdi + rdx], rsi
    *(uint8_t*)0x7fff001fecc7 = 0x3a;
    *(uint8_t*)0x7fff001fecc6 = 0xc9;
    *(uint8_t*)0x7fff001fecc5 = 0x74;
    *(uint8_t*)0x7fff001fecc4 = 0xad;
    *(uint64_t*)0x7fff001fecc0 = v4060;

    // 0x140dea8f4: mov qword ptr [rbp - 0x110], rsi
    *(uint8_t*)0x7fff001fed27 = 0xba;
    *(uint8_t*)0x7fff001fed26 = 0xb9;
    *(uint8_t*)0x7fff001fed25 = 0x54;
    *(uint8_t*)0x7fff001fed24 = 0x4d;
    *(uint8_t*)0x7fff001fed23 = 0x69;
    *(uint8_t*)0x7fff001fed22 = 0x55;
    *(uint8_t*)0x7fff001fed21 = 0xb3;
    *(uint64_t*)0x7fff001fed20 = v4115;

    // 0x140dea8fb: add qword ptr [rbp - 0x58], rdi
    *(uint8_t*)0x7fff001feddf = t370;
    *(uint8_t*)0x7fff001fedde = t371;
    *(uint8_t*)0x7fff001feddd = t372;
    *(uint8_t*)0x7fff001feddc = t373;
    *(uint8_t*)0x7fff001feddb = t374;
    *(uint8_t*)0x7fff001fedda = t375;
    *(uint8_t*)0x7fff001fedd9 = t376;
    *(uint64_t*)0x7fff001fedd8 = t143;

    // 0x140dea906: mov qword ptr [rbp - 0x60], r14
    *(uint8_t*)0x7fff001fedd7 = t377;
    *(uint8_t*)0x7fff001fedd6 = t378;
    *(uint8_t*)0x7fff001fedd5 = t379;
    *(uint8_t*)0x7fff001fedd4 = t380;
    *(uint8_t*)0x7fff001fedd3 = t381;
    *(uint8_t*)0x7fff001fedd2 = t382;
    *(uint8_t*)0x7fff001fedd1 = t383;
    *(uint64_t*)0x7fff001fedd0 = v3305;

    // 0x140dea926: mov dword ptr [rdi + rdx], ecx
    *(uint8_t*)0x7fff001fecc3 = 0xac;
    *(uint8_t*)0x7fff001fecc2 = 0x4a;
    *(uint8_t*)0x7fff001fecc1 = 0xcc;
    *(uint32_t*)0x7fff001fecc0 = 0xac4acc10;

    // 0x140dea933: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x5c9a0ee0bb9754b1;

    // 0x140dea936: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x140dea946: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x5c9a0ee0bb9754b2;

    // 0x140dea94d: mov qword ptr [rbp - 0x28], rdi
    *(uint64_t*)0x7fff001fee08 = v4251;

    // 0x140dea95e: mov qword ptr [rbp - 0x18], r9
    *(uint8_t*)0x7fff001fee1f = 0x90;
    *(uint8_t*)0x7fff001fee1e = 0xa3;
    *(uint8_t*)0x7fff001fee1d = 0x4b;
    *(uint8_t*)0x7fff001fee1c = 0x6c;
    *(uint8_t*)0x7fff001fee1b = 0x9e;
    *(uint8_t*)0x7fff001fee1a = 0x87;
    *(uint8_t*)0x7fff001fee19 = 0x26;
    *(uint64_t*)0x7fff001fee18 = v3772;

    // 0x140dea999: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v4341;

    // 0x140dea9c6: mov qword ptr [rbp - 0x130], r12
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x7f;
    *(uint8_t*)0x7fff001fed04 = 0xff;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x1f;
    *(uint8_t*)0x7fff001fed01 = 0xee;
    *(uint64_t*)0x7fff001fed00 = v2673;

    // 0x140deaa07: mov qword ptr [rbp - 0x68], rdx
    *(uint64_t*)0x7fff001fedc8 = v4480;

    // 0x140deaa4e: cmp edx, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140deaa8c: cmp r9, r10
    *(bytes<0>*)<sym> = v4458;

    // 0x140deaa93: cmp rax, r10
    *(bytes<0>*)<sym> = v4504;

    // 0x140deaab8: cmp r14d, r13d
    *(bytes<0>*)<sym> = 0xec4445;

    // 0x140deaaef: cmp ebx, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140deaafc: test eax, 0xffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140deab0c: cmp r9d, esi
    *(bytes<0>*)<sym> = 0x58633f;

    // 0x140deab4d: mov qword ptr [rbp - 0x78], rdx
    *(uint64_t*)0x7fff001fedb8 = v4961;

    // 0x140deabf1: mov qword ptr [rbp - 0xe8], r8
    *(uint8_t*)0x7fff001fed4f = 0x3f;
    *(uint8_t*)0x7fff001fed4e = 0x2f;
    *(uint8_t*)0x7fff001fed4d = 0x58;
    *(uint8_t*)0x7fff001fed4c = 0x63;
    *(uint8_t*)0x7fff001fed4b = 0x3f;
    *(uint8_t*)0x7fff001fed4a = 0xec;
    *(uint8_t*)0x7fff001fed49 = 0x44;
    *(uint64_t*)0x7fff001fed48 = v5177;

    // 0x140deabfb: mov qword ptr [rbp - 0x120], r10
    *(uint8_t*)0x7fff001fed17 = 0xcb;
    *(uint8_t*)0x7fff001fed16 = 0xbd;
    *(uint8_t*)0x7fff001fed15 = 0xfc;
    *(uint8_t*)0x7fff001fed14 = 0x11;
    *(uint8_t*)0x7fff001fed13 = 0x7c;
    *(uint8_t*)0x7fff001fed12 = 0x83;
    *(uint8_t*)0x7fff001fed11 = 0xfe;
    *(uint64_t*)0x7fff001fed10 = v5196;

    // 0x140deac24: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v5247;

    // 0x140deac69: mov qword ptr [rbp - 0xb8], rdx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v5334;

    // 0x140deacb4: cmp rbx, rax
    *(bytes<0>*)<sym> = 0xf51540169d3c5d74;

    // 0x140deacba: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v5438;

    // 0x140deaccb: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v5455;

    // 0x140deadbd: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xb6272eb9fde0e83d;

    // 0x140deadee: mov qword ptr [rbp - 0xb0], rdi
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v5799;

    // 0x140deadff: mov qword ptr [rbp - 0xf8], r10
    *(uint8_t*)0x7fff001fed3f = 0xa0;
    *(uint8_t*)0x7fff001fed3e = 0x76;
    *(uint8_t*)0x7fff001fed3d = 0xe8;
    *(uint8_t*)0x7fff001fed3c = 0x14;
    *(uint8_t*)0x7fff001fed3b = 0x30;
    *(uint8_t*)0x7fff001fed3a = 0xb1;
    *(uint8_t*)0x7fff001fed39 = 0x9a;
    *(uint64_t*)0x7fff001fed38 = v5828;

    // 0x140deaf0d: mov qword ptr [rbp - 0xa8], rdi
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v6141;

    // 0x140deaf30: setne byte ptr [rbp - 3]
    *(uint8_t*)0x7fff001fee2d = 0x1;

    // 0x140deaf3a: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v6188;

    // 0x140deaf6a: mov qword ptr [rbp - 0xf0], r10
    *(uint8_t*)0x7fff001fed47 = 0xf7;
    *(uint8_t*)0x7fff001fed46 = 0x1d;
    *(uint8_t*)0x7fff001fed45 = 0xbb;
    *(uint8_t*)0x7fff001fed44 = 0x53;
    *(uint8_t*)0x7fff001fed43 = 0x90;
    *(uint8_t*)0x7fff001fed42 = 0xb2;
    *(uint8_t*)0x7fff001fed41 = 0x3c;
    *(uint64_t*)0x7fff001fed40 = v6257;

    // 0x140deaf8f: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = 0x59;
    *(uint8_t*)0x7fff001fed5e = 0x9;
    *(uint8_t*)0x7fff001fed5d = 0x96;
    *(uint8_t*)0x7fff001fed5c = 0xcb;
    *(uint8_t*)0x7fff001fed5b = 0x4d;
    *(uint8_t*)0x7fff001fed5a = 0x6e;
    *(uint8_t*)0x7fff001fed59 = 0xc2;
    *(uint64_t*)0x7fff001fed58 = v6307;

    // 0x140deb05c: mov byte ptr [rbp - 2], r10b
    *(uint8_t*)0x7fff001fee2e = 0x94;

    // 0x140deb06e: mov qword ptr [rbp - 0xa0], r8
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v6551;

    // 0x140deb0b7: mov qword ptr [r8 + rcx], r11
    *(uint8_t*)0x7fff001ff00f = 0x3f;
    *(uint8_t*)0x7fff001ff00e = 0x2f;
    *(uint8_t*)0x7fff001ff00d = 0x58;
    *(uint8_t*)0x7fff001ff00c = 0x63;
    *(uint8_t*)0x7fff001ff00b = 0x3f;
    *(uint8_t*)0x7fff001ff00a = 0xec;
    *(uint8_t*)0x7fff001ff009 = 0x44;
    *(uint64_t*)0x7fff001ff008 = v6623;

    // 0x140deb0d5: cmp r13, rcx
    *(bytes<0>*)<sym> = t384;

    // 0x140deb112: mov qword ptr [rbp - 0x68], rbx
    *(uint8_t*)0x7fff001fedcf = t385;
    *(uint8_t*)0x7fff001fedce = t386;
    *(uint8_t*)0x7fff001fedcd = t387;
    *(uint8_t*)0x7fff001fedcc = t388;
    *(uint8_t*)0x7fff001fedcb = t389;
    *(uint8_t*)0x7fff001fedca = t390;
    *(uint8_t*)0x7fff001fedc9 = t391;
    *(uint64_t*)0x7fff001fedc8 = v6740;

    // 0x140deb16a: mov qword ptr [rbp - 0x50], r10
    *(uint8_t*)0x7fff001fede7 = t392;
    *(uint8_t*)0x7fff001fede6 = t393;
    *(uint8_t*)0x7fff001fede5 = t394;
    *(uint8_t*)0x7fff001fede4 = t395;
    *(uint8_t*)0x7fff001fede3 = t396;
    *(uint8_t*)0x7fff001fede2 = t397;
    *(uint8_t*)0x7fff001fede1 = t398;
    *(uint64_t*)0x7fff001fede0 = v6862;

    // 0x140deb17e: mov qword ptr [rbp - 0x30], r12
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v6722;

    // 0x140deb1bd: mov qword ptr [rbp - 0x60], r11
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v6804;

    // 0x140deb1c4: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0xe0;
    *(uint8_t*)0x7fff001fee26 = 0x93;
    *(uint8_t*)0x7fff001fee25 = 0xc6;
    *(uint8_t*)0x7fff001fee24 = 0x28;
    *(uint8_t*)0x7fff001fee23 = 0xe6;
    *(uint8_t*)0x7fff001fee22 = 0xb9;
    *(uint8_t*)0x7fff001fee21 = 0x85;
    *(uint64_t*)0x7fff001fee20 = v7006;

    // 0x140deb25d: mov qword ptr [rbp - 0x70], rdi
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v7185;

    // 0x140deb286: mov qword ptr [rbp - 0x20], rdi
    *(uint64_t*)0x7fff001fee10 = v7235;

    // 0x140deb295: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t399;
    *(uint8_t*)0x7fff001fedb6 = t400;
    *(uint8_t*)0x7fff001fedb5 = t401;
    *(uint8_t*)0x7fff001fedb4 = t402;
    *(uint8_t*)0x7fff001fedb3 = t403;
    *(uint8_t*)0x7fff001fedb2 = t404;
    *(uint8_t*)0x7fff001fedb1 = t405;
    *(uint64_t*)0x7fff001fedb0 = v7259;

    // 0x140deb32f: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x60;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x4;
    *(uint64_t*)0x7fff001fedf8 = v7444;

    // 0x140deb3a5: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t406;
    *(uint8_t*)0x7fff001fee16 = t407;
    *(uint8_t*)0x7fff001fee15 = t408;
    *(uint8_t*)0x7fff001fee14 = t409;
    *(uint8_t*)0x7fff001fee13 = t410;
    *(uint8_t*)0x7fff001fee12 = t411;
    *(uint8_t*)0x7fff001fee11 = t412;
    *(uint64_t*)0x7fff001fee10 = v7554;

    // 0x140deb3b8: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = 0x3f;
    *(uint8_t*)0x7fff001fedbe = 0x2f;
    *(uint8_t*)0x7fff001fedbd = 0x58;
    *(uint8_t*)0x7fff001fedbc = 0x63;
    *(uint8_t*)0x7fff001fedbb = 0x3f;
    *(uint8_t*)0x7fff001fedba = 0xec;
    *(uint8_t*)0x7fff001fedb9 = 0x44;
    *(uint64_t*)0x7fff001fedb8 = v7599;

    // 0x140deb3d1: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t413;
    *(uint8_t*)0x7fff001fedde = t414;
    *(uint8_t*)0x7fff001feddd = t415;
    *(uint8_t*)0x7fff001feddc = t416;
    *(uint8_t*)0x7fff001feddb = t417;
    *(uint8_t*)0x7fff001fedda = t418;
    *(uint8_t*)0x7fff001fedd9 = t419;
    *(uint64_t*)0x7fff001fedd8 = v7628;

    // 0x140deb480: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t420;
    *(uint8_t*)0x7fff001fedee = t421;
    *(uint8_t*)0x7fff001feded = t422;
    *(uint8_t*)0x7fff001fedec = t423;
    *(uint8_t*)0x7fff001fedeb = t424;
    *(uint8_t*)0x7fff001fedea = t425;
    *(uint8_t*)0x7fff001fede9 = t426;
    *(uint64_t*)0x7fff001fede8 = v7801;

    // 0x140deb4c9: mov qword ptr [rbp - 0x88], r8
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x6c;
    *(uint8_t*)0x7fff001fedad = 0xef;
    *(uint8_t*)0x7fff001fedac = 0x78;
    *(uint8_t*)0x7fff001fedab = 0x48;
    *(uint8_t*)0x7fff001fedaa = 0xf6;
    *(uint8_t*)0x7fff001feda9 = 0xf6;
    *(uint64_t*)0x7fff001feda8 = v7906;

    // 0x140deb512: cmp edx, eax
    *(bytes<0>*)<sym> = 0xe00000;

    // 0x140deb517: cmp ecx, r12d
    *(bytes<0>*)<sym> = 0xef7800;

    // 0x140deb525: mov qword ptr [r12], rax
    *(uint8_t*)0x7fff001fee47 = 0xe0;
    *(uint8_t*)0x7fff001fee46 = 0x93;
    *(uint8_t*)0x7fff001fee45 = 0xc6;
    *(uint8_t*)0x7fff001fee44 = 0x28;
    *(uint8_t*)0x7fff001fee43 = 0xe6;
    *(uint8_t*)0x7fff001fee42 = 0xb9;
    *(uint8_t*)0x7fff001fee41 = 0x85;
    *(uint64_t*)0x7fff001fee40 = v8010;

    // 0x140deb52d: mov qword ptr [r12 + 8], rax
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint64_t*)0x7fff001fee48 = v8023;

    // 0x140deb536: mov qword ptr [r12 + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t427;
    *(uint8_t*)0x7fff001fee76 = t428;
    *(uint8_t*)0x7fff001fee75 = t429;
    *(uint8_t*)0x7fff001fee74 = t430;
    *(uint8_t*)0x7fff001fee73 = t431;
    *(uint8_t*)0x7fff001fee72 = t432;
    *(uint8_t*)0x7fff001fee71 = t433;
    *(uint64_t*)0x7fff001fee70 = v8036;

    // 0x140deb53f: mov qword ptr [r12 + 0x48], rax
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x60;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x4;
    *(uint64_t*)0x7fff001fee88 = v8049;

    // 0x140deb544: mov qword ptr [r12 + 0x50], r11
    *(uint8_t*)0x7fff001fee97 = t434;
    *(uint8_t*)0x7fff001fee96 = t435;
    *(uint8_t*)0x7fff001fee95 = t436;
    *(uint8_t*)0x7fff001fee94 = t437;
    *(uint8_t*)0x7fff001fee93 = t438;
    *(uint8_t*)0x7fff001fee92 = t439;
    *(uint8_t*)0x7fff001fee91 = t440;
    *(uint64_t*)0x7fff001fee90 = v7542;

    // 0x140deb54d: mov qword ptr [r12 + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t441;
    *(uint8_t*)0x7fff001fef2e = t442;
    *(uint8_t*)0x7fff001fef2d = t443;
    *(uint8_t*)0x7fff001fef2c = t444;
    *(uint8_t*)0x7fff001fef2b = t445;
    *(uint8_t*)0x7fff001fef2a = t446;
    *(uint8_t*)0x7fff001fef29 = t447;
    *(uint64_t*)0x7fff001fef28 = v8073;

    // 0x140deb559: mov qword ptr [r12 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = 0x3f;
    *(uint8_t*)0x7fff001fef36 = 0x2f;
    *(uint8_t*)0x7fff001fef35 = 0x58;
    *(uint8_t*)0x7fff001fef34 = 0x63;
    *(uint8_t*)0x7fff001fef33 = 0x3f;
    *(uint8_t*)0x7fff001fef32 = 0xec;
    *(uint8_t*)0x7fff001fef31 = 0x44;
    *(uint64_t*)0x7fff001fef30 = v8086;

    // 0x140deb565: mov qword ptr [r12 + 0xf8], rax
    *(uint8_t*)0x7fff001fef3f = t448;
    *(uint8_t*)0x7fff001fef3e = t449;
    *(uint8_t*)0x7fff001fef3d = t450;
    *(uint8_t*)0x7fff001fef3c = t451;
    *(uint8_t*)0x7fff001fef3b = t452;
    *(uint8_t*)0x7fff001fef3a = t453;
    *(uint8_t*)0x7fff001fef39 = t454;
    *(uint64_t*)0x7fff001fef38 = v8099;

    // 0x140deb56d: mov qword ptr [r12 + 0x100], r14
    *(uint8_t*)0x7fff001fef47 = t455;
    *(uint8_t*)0x7fff001fef46 = t456;
    *(uint8_t*)0x7fff001fef45 = t457;
    *(uint8_t*)0x7fff001fef44 = t458;
    *(uint8_t*)0x7fff001fef43 = t459;
    *(uint8_t*)0x7fff001fef42 = t460;
    *(uint8_t*)0x7fff001fef41 = t461;
    *(uint64_t*)0x7fff001fef40 = v7781;

    // 0x140deb57d: mov qword ptr [r12 + 0x150], rax
    *(uint8_t*)0x7fff001fef97 = t462;
    *(uint8_t*)0x7fff001fef96 = t463;
    *(uint8_t*)0x7fff001fef95 = t464;
    *(uint8_t*)0x7fff001fef94 = t465;
    *(uint8_t*)0x7fff001fef93 = t466;
    *(uint8_t*)0x7fff001fef92 = t467;
    *(uint8_t*)0x7fff001fef91 = t468;
    *(uint64_t*)0x7fff001fef90 = v8131;

    // 0x140deb605: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t469;
    *(uint8_t*)0x7fff001fefb6 = t470;
    *(uint8_t*)0x7fff001fefb5 = t471;
    *(uint8_t*)0x7fff001fefb4 = t472;
    *(uint8_t*)0x7fff001fefb3 = t473;
    *(uint8_t*)0x7fff001fefb2 = t474;
    *(uint8_t*)0x7fff001fefb1 = t475;
    *(uint64_t*)0x7fff001fefb0 = v8319;

    // 0x140deb676: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t476;
    *(uint8_t*)0x7fff001fefde = t477;
    *(uint8_t*)0x7fff001fefdd = t478;
    *(uint8_t*)0x7fff001fefdc = t479;
    *(uint8_t*)0x7fff001fefdb = t480;
    *(uint8_t*)0x7fff001fefda = t481;
    *(uint8_t*)0x7fff001fefd9 = t482;
    *(uint64_t*)0x7fff001fefd8 = v8437;

    // 0x140deb712: mov qword ptr [r12 + 0x1a0], rcx
    *(uint8_t*)0x7fff001fefe7 = 0x0;
    *(uint8_t*)0x7fff001fefe6 = 0x0;
    *(uint8_t*)0x7fff001fefe5 = 0x0;
    *(uint8_t*)0x7fff001fefe4 = 0x1;
    *(uint8_t*)0x7fff001fefe3 = 0x40;
    *(uint8_t*)0x7fff001fefe2 = 0x41;
    *(uint8_t*)0x7fff001fefe1 = 0xd5;
    *(uint64_t*)0x7fff001fefe0 = v8588;

    // 0x140deb76b: mov qword ptr [r12 + 0x1a8], rcx
    *(uint8_t*)0x7fff001fefef = 0xba;
    *(uint8_t*)0x7fff001fefee = 0x59;
    *(uint8_t*)0x7fff001fefed = 0x2a;
    *(uint8_t*)0x7fff001fefec = 0xfe;
    *(uint8_t*)0x7fff001fefeb = 0xbb;
    *(uint8_t*)0x7fff001fefea = 0xb5;
    *(uint8_t*)0x7fff001fefe9 = 0x90;
    *(uint64_t*)0x7fff001fefe8 = v8681;

    // 0x140deb79a: mov qword ptr [r12 + 0x1b0], rax
    *(uint8_t*)0x7fff001feff7 = 0xe8;
    *(uint8_t*)0x7fff001feff6 = 0xc8;
    *(uint8_t*)0x7fff001feff5 = 0xc3;
    *(uint8_t*)0x7fff001feff4 = 0x8f;
    *(uint8_t*)0x7fff001feff3 = 0x36;
    *(uint8_t*)0x7fff001feff2 = 0x9f;
    *(uint8_t*)0x7fff001feff1 = 0xeb;
    *(uint64_t*)0x7fff001feff0 = v8726;

    // 0x140deb7f8: mov qword ptr [r12 + 0x1b8], rax
    *(uint64_t*)0x7fff001feff8 = v8831;

    // 0x14046135c: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x46;
    *(uint8_t*)0x7fff001fee39 = 0x13;
    *(uint64_t*)0x7fff001fee38 = 0x140461361;

    // 0x140461369: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x46;
    *(uint8_t*)0x7fff001feff9 = 0x13;
    *(uint64_t*)0x7fff001feff8 = 0x14046136d;

    // 0x3f2f58633fec5989: add byte ptr [rax], al
    *(uint8_t*)0x3f2f58633fec4445 = 0xef;
```
