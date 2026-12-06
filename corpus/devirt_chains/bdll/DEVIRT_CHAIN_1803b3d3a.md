# Devirtualized pseudocode — chain bdll_1803b3d3a

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803b3d3a` |
| seed | `0x44d8399eb019c4b4` |
| insns_emulated | `1533` |
| expected_insns | `1389` |
| halt_reason | `cpu_fault=1 (disasm='div r11' va=0x18000fc0a)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x18000fc0a` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1393 |
| raw mem_writes | 1469 |
| stmts after lifting | 2862 |
| constant-only writes before fold | 1485 |
| constant-only writes after fold  | 1485 |
| byte-stores coalesced | 147 |
| stmts killed by DCE | 942 |
| CSE duplicate RHS avoided | 36 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.08 |

## Final register state (meta.final_regs)

```
   rax = 0xffffffffffffffff
   rcx = 0x1
   rdx = 0x0
   r12 = 0xb136be8887cf9bc6
   r13 = 0x276253ba043cb028
   rsp = 0x7fff001fef60
   rip = 0x18000fc0a
```

## CSE common sub-expressions

```
    t1 = (v3183 * v3170)
    t2 = (v3301 ^ v3299)
    t3 = (v3305 * v3299)
    t4 = (v3316 >> 0x3c)
    t5 = (v3325 >> 0x20)
    t6 = (v3327 >> (zext<64>(extract<7:0>(v3318)) & 0x3f))
    t7 = (v3343 ^ v3341)
    t8 = (v3345 * v3341)
    t9 = (v3356 >> 0x3c)
   t10 = (v3365 >> 0x20)
   t11 = (v3367 >> (zext<64>(extract<7:0>(v3358)) & 0x3f))
   t12 = (v3334 ^ v3312)
   t13 = (v3381 * v3299)
   t14 = (v3374 ^ v3352)
   t15 = (v3392 * v3341)
   t16 = (v3399 ^ v3388)
   t17 = (v3410 ^ v3403)
   t18 = (v3432 ^ v3419)
   t19 = (v3434 * v3419)
   t20 = (v3445 >> 0x3c)
   t21 = (v3454 >> 0x20)
   t22 = (v3456 >> (zext<64>(extract<7:0>(v3447)) & 0x3f))
   t23 = (v3463 ^ v3441)
   t24 = (v3470 * v3419)
   t25 = (v3477 ^ v3388)
   t26 = (v3499 ^ v3492)
   t27 = (v3501 | v3412)
   t28 = concat(0x0, ((v3520 == 1) ? 0x1 : 0x0))
   t29 = (v3526 ^ v3524)
   t30 = (v3528 * v3524)
   t31 = (v3539 >> 0x3c)
   t32 = (v3548 >> 0x20)
   t33 = (v3550 >> (zext<64>(extract<7:0>(v3541)) & 0x3f))
   t34 = (v3557 ^ v3535)
   t35 = (v3564 * v3524)
   t36 = (v3571 ^ v3388)
   t37 = concat(0x0, ((v3590 == 1) ? 0x1 : 0x0))
   t38 = zext<?>(v3596)
   t39 = zext<?>(v3643)
   t40 = zext<?>(v3648)
   t41 = zext<?>(v3651)
   t42 = (v3830 * v3652)
   t43 = (v3836 + v3832)
   t44 = (v3838 * v3604)
   t45 = (v3832 - v3846)
   t46 = (v3690 + v3861)
   t47 = (v3824 + v3892)
   t48 = (v4051 - v4014)
   t49 = zext<?>(v4221)
   t50 = zext<?>(v4264)
   t51 = zext<?>(v4272)
   t52 = zext<?>(v4303)
   t53 = concat(extract<63:16>(v4304), (extract<15:0>(v4303) + zext<?>(v4336)))
   t54 = zext<?>(v4350)
   t55 = zext<?>(v4359)
   t56 = zext<?>(v4367)
   t57 = (v4615 >> 0x22)
   t58 = zext<?>(v4624)
   t59 = (v4635 & v4633)
   t60 = (v4644 & v4633)
   t61 = (v4720 + 0x20)
   t62 = (v4722 & v4633)
   t63 = zext<?>(v4747)
   t64 = (v4748 << 0x22)
   t65 = (v4756 | v4730)
   t66 = (v5480 + 0x10)
   t67 = (v5488 & v5496)
   t68 = zext<?>(v5528)
   t69 = (v5529 << 0x22)
   t70 = (v5537 | v5498)
   t71 = (v5551 - v5544)
   t72 = (v5565 - v5544)
   t73 = (v5561 + v5544)
   t74 = (v5567 - v5561)
   t75 = (v5515 << 0x22)
   t76 = (v5610 + v4657)
   t77 = (v4794 - v5617)
   t78 = (v5659 - v5617)
   t79 = (v5661 - v5644)
   t80 = (v5644 + v5617)
   t81 = (v6427 ^ v6425)
   t82 = (v6429 * v6425)
   t83 = (v6440 >> 0x3c)
   t84 = (v6449 >> 0x20)
   t85 = (v6451 >> (zext<64>(extract<7:0>(v6442)) & 0x3f))
   t86 = (v6458 ^ v6436)
   t87 = (v6465 * v6425)
   t88 = (v6472 ^ v3388)
   t89 = (v6563 + v6516)
   t90 = (v6565 * v3597)
   t91 = (v6577 - v6573)
   t92 = (v6587 + v6579)
   t93 = (v7093 - v6641)
   t94 = (v7107 - v6641)
   t95 = (v7109 - v7103)
   t96 = (v7125 + v7117)
   t97 = (v6641 + v7139)
   t98 = (v7103 + v7135)
   t99 = (v7141 + v7143)
  t100 = (v7143 + v6641)
  t101 = (v7165 ^ v7161)
  t102 = (v7167 * v7161)
  t103 = (v7178 >> 0x3c)
  t104 = (v7187 >> 0x20)
  t105 = (v7189 >> (zext<64>(extract<7:0>(v7180)) & 0x3f))
  t106 = (v7203 - v7153)
  t107 = (v7196 ^ v7174)
  t108 = (v7213 * v7161)
  t109 = (v7226 ^ v7224)
  t110 = (v7228 * v7224)
  t111 = (v7239 >> 0x3c)
  t112 = (v7248 >> 0x20)
  t113 = (v7250 >> (zext<64>(extract<7:0>(v7241)) & 0x3f))
  t114 = (v7257 ^ v7235)
  t115 = (v7264 * v7224)
  t116 = (v7220 ^ v7271)
  t117 = (v7282 ^ v7275)
  t118 = (v7293 ^ v7291)
  t119 = (v7295 * v7291)
  t120 = (v7306 >> 0x3c)
  t121 = (v7315 >> 0x20)
  t122 = (v7317 >> (zext<64>(extract<7:0>(v7308)) & 0x3f))
  t123 = (v7324 ^ v7302)
  t124 = (v7331 * v7291)
  t125 = (v7338 ^ v7271)
  t126 = (v7351 ^ v7349)
  t127 = (v7353 * v7349)
  t128 = (v7364 >> 0x3c)
  t129 = (v7373 >> 0x20)
  t130 = (v7375 >> (zext<64>(extract<7:0>(v7366)) & 0x3f))
  t131 = (v7389 ^ v7342)
  t132 = (v7391 | v7284)
  t133 = (v7382 ^ v7360)
  t134 = (v7405 * v7349)
  t135 = (v7412 ^ v7271)
  t136 = (v7423 ^ v7416)
  t137 = (v7145 + v7471)
  t138 = (v7425 | v7398)
  t139 = concat(0x0, ((v7488 == 1) ? 0x1 : 0x0))
  t140 = zext<?>(v7511)
  t141 = (v7521 ^ v7519)
  t142 = (v7523 * v7519)
  t143 = (v7534 >> 0x3c)
  t144 = (v7543 >> 0x20)
  t145 = (v7545 >> (zext<64>(extract<7:0>(v7536)) & 0x3f))
  t146 = (v7552 ^ v7530)
  t147 = (v7559 * v7519)
  t148 = (v7566 ^ v7271)
  t149 = (v7588 - v6641)
  t150 = (v7590 - v7103)
  t151 = (v7598 - v7135)
  t152 = (v7606 - v7471)
  t153 = (v7622 + v7614)
  t154 = (v7624 * v7512)
  t155 = (v7643 + v7475)
  t156 = (v7163 - v7689)
  t157 = (v7512 | v7458)
  t158 = (v7708 | v7699)
  t159 = concat(extract<63:8>(v7271), 0x0)
  t160 = concat(extract<63:8>(v6641), 0x0)
  t161 = (v7780 * v7691)
  t162 = (v7797 - v7804)
  t163 = (v7814 + v7806)
  t164 = -(v7804)
  t165 = (v7834 - v7826)
  t166 = (v7850 + v7826)
  t167 = (v7804 + v7856)
  t168 = -(v7856)
  t169 = (v7872 * v7699)
  t170 = (v7880 + v7864)
  t171 = (v7791 + v7689)
  t172 = (v7920 * v7689)
  t173 = (v7689 - v7926)
  t174 = (v7926 + v7936)
  t175 = (v7922 - v7942)
  t176 = (v7894 - v7942)
  t177 = (v7962 - v7958)
  t178 = (v7978 + v7970)
  t179 = (v7936 + v7958)
  t180 = (v7958 + v7942)
  t181 = (v7988 + v8006)
  t182 = (v7996 + v8006)
  t183 = -(v8010)
  t184 = (v8026 * v8034)
  t185 = (v8018 + v8036)
  t186 = (v8048 * v3652)
  t187 = (v8050 + v3846)
  t188 = (v8070 + v3170)
  t189 = (v8062 + v8080)
  t190 = (v8072 - v8080)
  t191 = (v8100 - v8080)
  t192 = (v8084 + v8112)
  t193 = (v8102 - v8112)
  t194 = (v8092 - v8112)
  t195 = (v8116 + v8140)
  t196 = (v8132 - v8140)
  t197 = (v8152 * v8034)
  t198 = (v8160 + v8144)
  t199 = -(v8183)
  t200 = (v8199 - v8183)
  t201 = (v8201 - v8195)
  t202 = (v8217 + v8195)
  t203 = (v8183 + v8221)
  t204 = -(v8221)
  t205 = (v8237 * v7710)
  t206 = (v8245 + v8229)
  t207 = (v8396 + v8388)
  t208 = (v8398 & v8406)
  t209 = (v8417 - v8415)
  t210 = zext<?>(v8446)
  t211 = (v8447 << 0x22)
  t212 = (v8455 | v8408)
  t213 = (v8469 * v8462)
  t214 = (v8471 - v8415)
  t215 = (v8477 - v8427)
  t216 = (v8493 + v8427)
  t217 = (v8475 + v8497)
  t218 = -(v8497)
  t219 = (v8513 * v7699)
  t220 = (v8521 + v8505)
  t221 = (v8541 * v3597)
  t222 = (v8557 - v8553)
  t223 = (v8571 - v8553)
  t224 = (v8589 + v8581)
  t225 = (v8549 + v8603)
  t226 = (v8661 - v8611)
  t227 = -(v8603)
  t228 = (v8921 - v8553)
  t229 = (v8929 + v8908)
  t230 = (v8937 - v8890)
  t231 = (v8945 + v8953)
  t232 = (v8603 + v8553)
  t233 = (v8663 - v8890)
  t234 = (v8963 + v8890)
  t235 = (v8971 - v8987)
  t236 = (v8979 + v8987)
  t237 = (v9007 + v8999)
  t238 = (v8991 * v7512)
  t239 = (v9009 + v9017)
  t240 = (v8910 & v9465)
  t241 = concat(extract<63:8>(v9467), 0x8e)
  t242 = (v9465 - v9476)
  t243 = (v9510 * v9503)
  t244 = (v9518 + v9476)
  t245 = (v9541 + v6516)
  t246 = (v9543 * v9551)
  t247 = (v9557 - v9553)
  t248 = (v9567 + v9559)
  t249 = (v9591 - v9583)
  t250 = (v9601 + v9593)
  t251 = (v9617 - v9583)
  t252 = (v9619 - v9613)
  t253 = (v9637 + v9635)
  t254 = (v9583 + v3694)
  t255 = (v9647 + v9613)
  t256 = (v9663 + v9655)
  t257 = (v9639 * v9501)
  t258 = (v9665 + v9673)
  t259 = (v9696 * v9551)
  t260 = (v9702 * v9551)
  t261 = (v9708 + v9704)
  t262 = (v9730 + v9722)
  t263 = (v9722 - v9740)
  t264 = (v9752 + v9744)
  t265 = (v9744 - v9762)
  t266 = (v9774 + v9766)
  t267 = (v9766 - v9784)
  t268 = (v9796 + v9788)
  t269 = (v9798 * v9501)
  t270 = (v9698 + v3733)
  t271 = (v9818 + v9740)
  t272 = (v9826 + v9762)
  t273 = (v9834 + v9784)
  t274 = (v9842 + v9806)
  t275 = (v9858 + v9850)
  t276 = (v9860 + v9299)
  t277 = (v10105 * v10103)
  t278 = (v10111 >> 0x20)
  t279 = (v10120 >> 0x3c)
  t280 = (v10113 >> (zext<64>(extract<7:0>(v10122)) & 0x3f))
  t281 = (v10129 ^ v10107)
  t282 = (v10136 * v10103)
  t283 = (v10143 ^ v10095)
  t284 = (v10154 * v10147)
  t285 = -(v10156)
  t286 = (v10172 * v10147)
  t287 = -(v10174)
  t288 = (v10101 * v10147)
  t289 = -(v10190)
  t290 = (v10206 * v10147)
  t291 = (v10212 ^ v10095)
  t292 = (v10214 ^ v10208)
  t293 = (v10099 * v10147)
  t294 = (v10232 - v10228)
  t295 = (v10309 * v10307)
  t296 = (v10315 >> 0x20)
  t297 = (v10324 >> 0x3c)
  t298 = (v10317 >> (zext<64>(extract<7:0>(v10326)) & 0x3f))
  t299 = (v10333 ^ v10311)
  t300 = (v10340 * v10307)
  t301 = (v10347 ^ v10253)
  t302 = (v10358 * v10351)
  t303 = (v10364 ^ v10360)
  t304 = (v10373 * v10351)
  t305 = (v10379 ^ v10375)
  t306 = (v10388 * v10351)
  t307 = (v10394 ^ v10390)
  t308 = extract<63:56>(v2059)
  t309 = extract<55:48>(v2059)
  t310 = extract<47:40>(v2059)
  t311 = extract<39:32>(v2059)
  t312 = extract<31:24>(v2059)
  t313 = extract<23:16>(v2059)
  t314 = extract<15:8>(v2059)
  t315 = extract<63:56>(v2050)
  t316 = extract<55:48>(v2050)
  t317 = extract<47:40>(v2050)
  t318 = extract<39:32>(v2050)
  t319 = extract<31:24>(v2050)
  t320 = extract<23:16>(v2050)
  t321 = extract<15:8>(v2050)
  t322 = extract<63:56>(v2056)
  t323 = extract<55:48>(v2056)
  t324 = extract<47:40>(v2056)
  t325 = extract<39:32>(v2056)
  t326 = extract<31:24>(v2056)
  t327 = extract<23:16>(v2056)
  t328 = extract<15:8>(v2056)
  t329 = extract<63:56>(v2048)
  t330 = extract<55:48>(v2048)
  t331 = extract<47:40>(v2048)
  t332 = extract<39:32>(v2048)
  t333 = extract<31:24>(v2048)
  t334 = extract<23:16>(v2048)
  t335 = extract<15:8>(v2048)
  t336 = extract<63:56>(v2049)
  t337 = extract<55:48>(v2049)
  t338 = extract<47:40>(v2049)
  t339 = extract<39:32>(v2049)
  t340 = extract<31:24>(v2049)
  t341 = extract<23:16>(v2049)
  t342 = extract<15:8>(v2049)
  t343 = extract<63:56>(v2055)
  t344 = extract<55:48>(v2055)
  t345 = extract<47:40>(v2055)
  t346 = extract<39:32>(v2055)
  t347 = extract<31:24>(v2055)
  t348 = extract<23:16>(v2055)
  t349 = extract<15:8>(v2055)
  t350 = extract<63:56>(v2054)
  t351 = extract<55:48>(v2054)
  t352 = extract<47:40>(v2054)
  t353 = extract<39:32>(v2054)
  t354 = extract<31:24>(v2054)
  t355 = extract<23:16>(v2054)
  t356 = extract<15:8>(v2054)
  t357 = extract<63:56>(v2051)
  t358 = extract<55:48>(v2051)
  t359 = extract<47:40>(v2051)
  t360 = extract<39:32>(v2051)
  t361 = extract<31:24>(v2051)
  t362 = extract<23:16>(v2051)
  t363 = extract<15:8>(v2051)
  t364 = extract<63:56>(v2247)
  t365 = extract<55:48>(v2247)
  t366 = extract<47:40>(v2247)
  t367 = extract<39:32>(v2247)
  t368 = extract<31:24>(v2247)
  t369 = extract<23:16>(v2247)
  t370 = extract<15:8>(v2247)
  t371 = extract<63:56>(v2058)
  t372 = extract<55:48>(v2058)
  t373 = extract<47:40>(v2058)
  t374 = extract<39:32>(v2058)
  t375 = extract<31:24>(v2058)
  t376 = extract<23:16>(v2058)
  t377 = extract<15:8>(v2058)
  t378 = extract<63:56>(v2053)
  t379 = extract<55:48>(v2053)
  t380 = extract<47:40>(v2053)
  t381 = extract<39:32>(v2053)
  t382 = extract<31:24>(v2053)
  t383 = extract<23:16>(v2053)
  t384 = extract<15:8>(v2053)
  t385 = extract<63:56>(v2057)
  t386 = extract<55:48>(v2057)
  t387 = extract<47:40>(v2057)
  t388 = extract<39:32>(v2057)
  t389 = extract<31:24>(v2057)
  t390 = extract<23:16>(v2057)
  t391 = extract<15:8>(v2057)
  t392 = extract<63:56>(v3170)
  t393 = extract<55:48>(v3170)
  t394 = extract<47:40>(v3170)
  t395 = extract<39:32>(v3170)
  t396 = extract<31:24>(v3170)
  t397 = extract<23:16>(v3170)
  t398 = extract<15:8>(v3170)
  t399 = extract<63:56>(v3303)
  t400 = extract<55:48>(v3303)
  t401 = extract<47:40>(v3303)
  t402 = extract<39:32>(v3303)
  t403 = extract<31:24>(v3303)
  t404 = extract<23:16>(v3303)
  t405 = extract<15:8>(v3303)
  t406 = extract<63:56>(v3388)
  t407 = extract<55:48>(v3388)
  t408 = extract<47:40>(v3388)
  t409 = extract<39:32>(v3388)
  t410 = extract<31:24>(v3388)
  t411 = extract<23:16>(v3388)
  t412 = extract<15:8>(v3388)
  t413 = (v3575 - v3582)
  t414 = (extract<31:0>(v3594) & extract<31:0>(v3522))
  t415 = extract<63:56>(v3597)
  t416 = extract<55:48>(v3597)
  t417 = extract<47:40>(v3597)
  t418 = extract<39:32>(v3597)
  t419 = extract<31:24>(v3596)
  t420 = extract<23:16>(v3596)
  t421 = extract<15:8>(v3596)
  t422 = (0x9eded39d * extract<31:0>(v3185))
  t423 = extract<31:0>((v3619 + v3644))
  t424 = (v3648 + 0xed837772)
  t425 = extract<63:56>(v3652)
  t426 = extract<55:48>(v3652)
  t427 = extract<47:40>(v3652)
  t428 = extract<39:32>(v3652)
  t429 = extract<31:24>(v3651)
  t430 = extract<23:16>(v3651)
  t431 = extract<15:8>(v3651)
  t432 = extract<63:56>(v3707)
  t433 = extract<55:48>(v3707)
  t434 = extract<47:40>(v3707)
  t435 = extract<39:32>(v3707)
  t436 = extract<31:24>(v3707)
  t437 = extract<23:16>(v3707)
  t438 = extract<15:8>(v3707)
  t439 = extract<63:56>(v3720)
  t440 = extract<55:48>(v3720)
  t441 = extract<47:40>(v3720)
  t442 = extract<39:32>(v3720)
  t443 = extract<31:24>(v3720)
  t444 = extract<23:16>(v3720)
  t445 = extract<15:8>(v3720)
  t446 = extract<63:56>(v3748)
  t447 = extract<55:48>(v3748)
  t448 = extract<47:40>(v3748)
  t449 = extract<39:32>(v3748)
  t450 = extract<31:24>(v3748)
  t451 = extract<23:16>(v3748)
  t452 = extract<15:8>(v3748)
  t453 = extract<63:56>(v3774)
  t454 = extract<55:48>(v3774)
  t455 = extract<47:40>(v3774)
  t456 = extract<39:32>(v3774)
  t457 = extract<31:24>(v3774)
  t458 = extract<23:16>(v3774)
  t459 = extract<15:8>(v3774)
  t460 = extract<63:56>(v3787)
  t461 = extract<55:48>(v3787)
  t462 = extract<47:40>(v3787)
  t463 = extract<39:32>(v3787)
  t464 = extract<31:24>(v3787)
  t465 = extract<23:16>(v3787)
  t466 = extract<15:8>(v3787)
  t467 = extract<63:56>(v3846)
  t468 = extract<55:48>(v3846)
  t469 = extract<47:40>(v3846)
  t470 = extract<39:32>(v3846)
  t471 = extract<31:24>(v3846)
  t472 = extract<23:16>(v3846)
  t473 = extract<15:8>(v3846)
  t474 = extract<63:56>(v3892)
  t475 = extract<55:48>(v3892)
  t476 = extract<47:40>(v3892)
  t477 = extract<39:32>(v3892)
  t478 = extract<31:24>(v3892)
  t479 = extract<23:16>(v3892)
  t480 = extract<15:8>(v3892)
  t481 = extract<63:56>(v3911)
  t482 = extract<55:48>(v3911)
  t483 = extract<47:40>(v3911)
  t484 = extract<39:32>(v3911)
  t485 = extract<31:24>(v3911)
  t486 = extract<23:16>(v3911)
  t487 = extract<15:8>(v3911)
  t488 = extract<31:0>(v3185)
  t489 = (v4221 & 0x3ffff)
  t490 = (extract<31:0>(v3185) >> 0x12)
  t491 = extract<31:0>(v4342)
  t492 = (v4350 << 0x12)
  t493 = (v4359 | v4272)
  t494 = extract<31:24>(v4367)
  t495 = extract<23:16>(v4367)
  t496 = extract<15:8>(v4367)
  t497 = extract<31:0>(v4617)
  t498 = extract<63:56>(v4644)
  t499 = extract<55:48>(v4644)
  t500 = extract<47:40>(v4644)
  t501 = extract<39:32>(v4644)
  t502 = extract<31:24>(v4644)
  t503 = extract<23:16>(v4644)
  t504 = extract<15:8>(v4644)
  t505 = extract<63:56>(v4657)
  t506 = extract<55:48>(v4657)
  t507 = extract<47:40>(v4657)
  t508 = extract<39:32>(v4657)
  t509 = extract<31:24>(v4657)
  t510 = extract<23:16>(v4657)
  t511 = extract<15:8>(v4657)
  t512 = extract<63:56>(v4707)
  t513 = extract<55:48>(v4707)
  t514 = extract<47:40>(v4707)
  t515 = extract<39:32>(v4707)
  t516 = extract<31:24>(v4707)
  t517 = extract<23:16>(v4707)
  t518 = extract<15:8>(v4707)
  t519 = (v4730 - 0x20)
  t520 = (v4624 + zext<?>(v4739))
  t521 = extract<63:56>(v4763)
  t522 = extract<55:48>(v4763)
  t523 = extract<47:40>(v4763)
  t524 = extract<39:32>(v4763)
  t525 = extract<31:24>(v4763)
  t526 = extract<23:16>(v4763)
  t527 = extract<15:8>(v4763)
  t528 = extract<63:56>(v5282)
  t529 = extract<55:48>(v5282)
  t530 = extract<47:40>(v5282)
  t531 = extract<39:32>(v5282)
  t532 = extract<31:24>(v5282)
  t533 = extract<23:16>(v5282)
  t534 = extract<15:8>(v5282)
  t535 = (v5498 - 0x10)
  t536 = extract<63:56>(v5515)
  t537 = extract<55:48>(v5515)
  t538 = extract<47:40>(v5515)
  t539 = extract<39:32>(v5515)
  t540 = extract<31:24>(v4617)
  t541 = extract<23:16>(v4617)
  t542 = extract<15:8>(v4617)
  t543 = (v4624 + zext<?>(v5507))
  t544 = extract<63:56>(v5617)
  t545 = extract<55:48>(v5617)
  t546 = extract<47:40>(v5617)
  t547 = extract<39:32>(v5617)
  t548 = extract<31:24>(v5617)
  t549 = extract<23:16>(v5617)
  t550 = extract<15:8>(v5617)
  t551 = extract<63:56>(v6516)
  t552 = extract<55:48>(v6516)
  t553 = extract<47:40>(v6516)
  t554 = extract<39:32>(v6516)
  t555 = extract<31:24>(v6516)
  t556 = extract<23:16>(v6516)
  t557 = extract<15:8>(v6516)
  t558 = (extract<31:0>(v7509) & 0x1)
  t559 = extract<63:56>(v7570)
  t560 = extract<55:48>(v7570)
  t561 = extract<47:40>(v7570)
  t562 = extract<39:32>(v7570)
  t563 = extract<31:24>(v7570)
  t564 = extract<23:16>(v7570)
  t565 = extract<15:8>(v7570)
  t566 = extract<63:56>(v7512)
  t567 = extract<55:48>(v7512)
  t568 = extract<47:40>(v7512)
  t569 = extract<39:32>(v7512)
  t570 = extract<31:24>(v7511)
  t571 = extract<23:16>(v7511)
  t572 = extract<15:8>(v7511)
  t573 = extract<63:56>(v7647)
  t574 = extract<55:48>(v7647)
  t575 = extract<47:40>(v7647)
  t576 = extract<39:32>(v7647)
  t577 = extract<31:24>(v7647)
  t578 = extract<23:16>(v7647)
  t579 = extract<15:8>(v7647)
  t580 = extract<63:56>(v7699)
  t581 = extract<55:48>(v7699)
  t582 = extract<47:40>(v7699)
  t583 = extract<39:32>(v7699)
  t584 = extract<31:24>(v7699)
  t585 = extract<23:16>(v7699)
  t586 = extract<15:8>(v7699)
  t587 = extract<63:56>(v7901)
  t588 = extract<55:48>(v7901)
  t589 = extract<47:40>(v7901)
  t590 = extract<39:32>(v7901)
  t591 = extract<31:24>(v7901)
  t592 = extract<23:16>(v7901)
  t593 = extract<15:8>(v7901)
  t594 = extract<63:56>(v8164)
  t595 = extract<55:48>(v8164)
  t596 = extract<47:40>(v8164)
  t597 = extract<39:32>(v8164)
  t598 = extract<31:24>(v8164)
  t599 = extract<23:16>(v8164)
  t600 = extract<15:8>(v8164)
  t601 = extract<63:56>(v8249)
  t602 = extract<55:48>(v8249)
  t603 = extract<47:40>(v8249)
  t604 = extract<39:32>(v8249)
  t605 = extract<31:24>(v8249)
  t606 = extract<23:16>(v8249)
  t607 = extract<15:8>(v8249)
  t608 = (v8408 - v4657)
  t609 = (extract<31:0>(v4617) + zext<?>(v8440))
  t610 = extract<63:56>(v9299)
  t611 = extract<55:48>(v9299)
  t612 = extract<47:40>(v9299)
  t613 = extract<39:32>(v9299)
  t614 = extract<31:24>(v9299)
  t615 = extract<23:16>(v9299)
  t616 = extract<15:8>(v9299)
  t617 = extract<63:56>(v9312)
  t618 = extract<55:48>(v9312)
  t619 = extract<47:40>(v9312)
  t620 = extract<39:32>(v9312)
  t621 = extract<31:24>(v9312)
  t622 = extract<23:16>(v9312)
  t623 = extract<15:8>(v9312)
  t624 = extract<63:56>(v7884)
  t625 = extract<55:48>(v7884)
  t626 = extract<47:40>(v7884)
  t627 = extract<39:32>(v7884)
  t628 = extract<31:24>(v7884)
  t629 = extract<23:16>(v7884)
  t630 = extract<15:8>(v7884)
  t631 = extract<63:56>(v8040)
  t632 = extract<55:48>(v8040)
  t633 = extract<47:40>(v8040)
  t634 = extract<39:32>(v8040)
  t635 = extract<31:24>(v8040)
  t636 = extract<23:16>(v8040)
  t637 = extract<15:8>(v8040)
  t638 = extract<63:56>(v9347)
  t639 = extract<55:48>(v9347)
  t640 = extract<47:40>(v9347)
  t641 = extract<39:32>(v9347)
  t642 = extract<31:24>(v9347)
  t643 = extract<23:16>(v9347)
  t644 = extract<15:8>(v9347)
  t645 = extract<63:56>(v9360)
  t646 = extract<55:48>(v9360)
  t647 = extract<47:40>(v9360)
  t648 = extract<39:32>(v9360)
  t649 = extract<31:24>(v9360)
  t650 = extract<23:16>(v9360)
  t651 = extract<15:8>(v9360)
  t652 = extract<63:56>(v8525)
  t653 = extract<55:48>(v8525)
  t654 = extract<47:40>(v8525)
  t655 = extract<39:32>(v8525)
  t656 = extract<31:24>(v8525)
  t657 = extract<23:16>(v8525)
  t658 = extract<15:8>(v8525)
  t659 = extract<63:56>(v9063)
  t660 = extract<55:48>(v9063)
  t661 = extract<47:40>(v9063)
  t662 = extract<39:32>(v9063)
  t663 = extract<31:24>(v9063)
  t664 = extract<23:16>(v9063)
  t665 = extract<15:8>(v9063)
  t666 = extract<63:56>(v9522)
  t667 = extract<55:48>(v9522)
  t668 = extract<47:40>(v9522)
  t669 = extract<39:32>(v9522)
  t670 = extract<31:24>(v9522)
  t671 = extract<23:16>(v9522)
  t672 = extract<15:8>(v9522)
  t673 = extract<63:56>(v9677)
  t674 = extract<55:48>(v9677)
  t675 = extract<47:40>(v9677)
  t676 = extract<39:32>(v9677)
  t677 = extract<31:24>(v9677)
  t678 = extract<23:16>(v9677)
  t679 = extract<15:8>(v9677)
  t680 = extract<63:56>(v9924)
  t681 = extract<55:48>(v9924)
  t682 = extract<47:40>(v9924)
  t683 = extract<39:32>(v9924)
  t684 = extract<31:24>(v9924)
  t685 = extract<23:16>(v9924)
  t686 = extract<15:8>(v9924)
  t687 = extract<63:56>(v9928)
  t688 = extract<55:48>(v9928)
  t689 = extract<47:40>(v9928)
  t690 = extract<39:32>(v9928)
  t691 = extract<31:24>(v9928)
  t692 = extract<23:16>(v9928)
  t693 = extract<15:8>(v9928)
  t694 = extract<63:56>(v9948)
  t695 = extract<55:48>(v9948)
  t696 = extract<47:40>(v9948)
  t697 = extract<39:32>(v9948)
  t698 = extract<31:24>(v9948)
  t699 = extract<23:16>(v9948)
  t700 = extract<15:8>(v9948)
  t701 = extract<63:56>(v9944)
  t702 = extract<55:48>(v9944)
  t703 = extract<47:40>(v9944)
  t704 = extract<39:32>(v9944)
  t705 = extract<31:24>(v9944)
  t706 = extract<23:16>(v9944)
  t707 = extract<15:8>(v9944)
  t708 = extract<63:56>(v9902)
  t709 = extract<55:48>(v9902)
  t710 = extract<47:40>(v9902)
  t711 = extract<39:32>(v9902)
  t712 = extract<31:24>(v9902)
  t713 = extract<23:16>(v9902)
  t714 = extract<15:8>(v9902)
  t715 = extract<63:56>(v9958)
  t716 = extract<55:48>(v9958)
  t717 = extract<47:40>(v9958)
  t718 = extract<39:32>(v9958)
  t719 = extract<31:24>(v9958)
  t720 = extract<23:16>(v9958)
  t721 = extract<15:8>(v9958)
  t722 = extract<63:56>(v9936)
  t723 = extract<55:48>(v9936)
  t724 = extract<47:40>(v9936)
  t725 = extract<39:32>(v9936)
  t726 = extract<31:24>(v9936)
  t727 = extract<23:16>(v9936)
  t728 = extract<15:8>(v9936)
  t729 = extract<63:56>(v9918)
  t730 = extract<55:48>(v9918)
  t731 = extract<47:40>(v9918)
  t732 = extract<39:32>(v9918)
  t733 = extract<31:24>(v9918)
  t734 = extract<23:16>(v9918)
  t735 = extract<15:8>(v9918)
  t736 = extract<63:56>(v10228)
  t737 = extract<55:48>(v10228)
  t738 = extract<47:40>(v10228)
  t739 = extract<39:32>(v10228)
  t740 = extract<31:24>(v10228)
  t741 = extract<23:16>(v10228)
  t742 = extract<15:8>(v10228)
  t743 = extract<63:56>(v10221)
  t744 = extract<55:48>(v10221)
  t745 = extract<47:40>(v10221)
  t746 = extract<39:32>(v10221)
  t747 = extract<31:24>(v10221)
  t748 = extract<23:16>(v10221)
  t749 = extract<15:8>(v10221)
  t750 = (v10381 & v10366)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x1800c7f83: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180572f3e: mov rbp, rsp
    rbp = v2770;

    // 0x180572f48: mov rbx, r12
    rbx = v2673;

    // 0x180572f4b: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2398;

    // 0x180572f53: mov r9, qword ptr [r12 + 0x170]
    r9 = v2411;

    // 0x180572f5f: mov r15, qword ptr [r12 + 0x198]
    r15 = v2731;

    // 0x180572f98: mov r8, rdi
    r8 = v2851;

    // 0x180572fa6: mov rdi, rax
    rdi = v2866;

    // 0x180572fa9: mov r13, rax
    r13 = v2866;

    // 0x180572fb7: mov rax, rdi
    rax = v2883;

    // 0x180572fca: imul rsi, r8
    rsi = v2914;

    // 0x180572fec: mov r9, rax
    r9 = v2943;

    // 0x180572fef: mov r8, rax
    r8 = v2943;

    // 0x180572ff2: xor r9, rdi
    r9 = v2947;

    // 0x180572ff9: mov rcx, r9
    rcx = v2960;

    // 0x180573000: mov rax, r9
    rax = v2960;

    // 0x18057301e: mov rdi, r8
    rdi = v2951;

    // 0x180573021: xor rdi, rsi
    rdi = v3008;

    // 0x180573028: mov rcx, rdi
    rcx = v3019;

    // 0x18057302f: mov r9, rdi
    r9 = v3019;

    // 0x180573043: mov r10, r9
    r10 = v3055;

    // 0x18057305d: mov rsi, r8
    rsi = v2951;

    // 0x180573060: mov r11, r8
    r11 = v2951;

    // 0x18057306a: xor rsi, rax
    rsi = v3077;

    // 0x180573071: mov rcx, rsi
    rcx = v3101;

    // 0x180573078: mov r9, rsi
    r9 = v3101;

    // 0x180573089: mov r8, r10
    r8 = v3066;

    // 0x1805730a0: mov rsi, qword ptr [r12 + 0x80]
    rsi = v2049;

    // 0x1805730b9: imul r12, rsi
    r12 = t1;

    // 0x1805730d0: mov r9, r11
    r9 = v3081;

    // 0x1805730d3: xor r9, rdi
    r9 = v3205;

    // 0x1805730da: mov rcx, r9
    rcx = v3216;

    // 0x1805730e1: mov r10, r9
    r10 = v3216;

    // 0x18057310c: mov rax, rcx
    rax = v3277;

    // 0x180573113: mov rcx, qword ptr [rbx + 0x78]
    rcx = v2048;

    // 0x180573121: mov rdi, rcx
    rdi = v3297;

    // 0x180573124: mov r8, rcx
    r8 = v3297;

    // 0x180573127: xor rdi, rsi
    rdi = t2;

    // 0x18057312a: imul rdi, rsi
    rdi = t3;

    // 0x18057312e: mov rcx, rdi
    rcx = v3312;

    // 0x180573131: shr rcx, 0x3c
    rcx = t4;

    // 0x180573135: mov r14, rdi
    r14 = v3312;

    // 0x180573138: shr r14, 0x20
    r14 = t5;

    // 0x18057313c: shr r14, cl
    r14 = t6;

    // 0x180573149: mov r10, r8
    r10 = v3303;

    // 0x18057314c: xor r10, r9
    r10 = t7;

    // 0x18057314f: imul r10, r9
    r10 = t8;

    // 0x180573153: mov rcx, r10
    rcx = v3352;

    // 0x180573156: shr rcx, 0x3c
    rcx = t9;

    // 0x18057315a: mov r11, r10
    r11 = v3352;

    // 0x18057315d: shr r11, 0x20
    r11 = t10;

    // 0x180573161: shr r11, cl
    r11 = t11;

    // 0x180573164: xor r14, rdi
    r14 = t12;

    // 0x180573167: imul r14, rsi
    r14 = t13;

    // 0x18057316b: xor r11, r10
    r11 = t14;

    // 0x18057316e: imul r11, r9
    r11 = t15;

    // 0x180573172: xor r11, r14
    r11 = t16;

    // 0x18057317f: xor rdi, r11
    rdi = t17;

    // 0x180573193: mov r9, r8
    r9 = v3303;

    // 0x180573196: xor r9, rsi
    r9 = t18;

    // 0x180573199: imul r9, rsi
    r9 = t19;

    // 0x18057319d: mov rcx, r9
    rcx = v3441;

    // 0x1805731a0: shr rcx, 0x3c
    rcx = t20;

    // 0x1805731a4: mov r10, r9
    r10 = v3441;

    // 0x1805731a7: shr r10, 0x20
    r10 = t21;

    // 0x1805731ab: shr r10, cl
    r10 = t22;

    // 0x1805731ae: xor r10, r9
    r10 = t23;

    // 0x1805731b1: imul r10, rsi
    r10 = t24;

    // 0x1805731bc: xor r10, r14
    r10 = t25;

    // 0x1805731c9: xor rcx, r10
    rcx = t26;

    // 0x1805731ce: or rcx, rdi
    rcx = t27;

    // 0x1805731d1: sete sil
    rsi = t28;

    // 0x1805731df: mov r9, r8
    r9 = v3303;

    // 0x1805731e2: xor r9, rdi
    r9 = t29;

    // 0x1805731e5: imul r9, rdi
    r9 = t30;

    // 0x1805731e9: mov rcx, r9
    rcx = v3535;

    // 0x1805731ec: shr rcx, 0x3c
    rcx = t31;

    // 0x1805731f0: mov r10, r9
    r10 = v3535;

    // 0x1805731f3: shr r10, 0x20
    r10 = t32;

    // 0x1805731f7: shr r10, cl
    r10 = t33;

    // 0x1805731fa: xor r10, r9
    r10 = t34;

    // 0x1805731fd: imul r10, rdi
    r10 = t35;

    // 0x180573201: xor r10, r14
    r10 = t36;

    // 0x180573216: sete cl
    rcx = t37;

    // 0x180573219: and ecx, esi
    rcx = t38;

    // 0x18057321b: mov rdi, rcx
    rdi = v3597;

    // 0x18057323d: imul esi, r12d
    rsi = t39;

    // 0x180573241: lea r9d, [rcx + rsi]
    r9 = t40;

    // 0x180573245: add r9d, 0xed837772
    r9 = t41;

    // 0x18057326d: mov r10, rsi
    r10 = v3682;

    // 0x180573277: mov rcx, qword ptr [rbx]
    rcx = v2710;

    // 0x180573281: mov rcx, qword ptr [rbx + 8]
    rcx = v2059;

    // 0x180573289: mov rcx, qword ptr [rbx + 0x38]
    rcx = v2050;

    // 0x180573294: mov rcx, qword ptr [rbx + 0x50]
    rcx = v2234;

    // 0x18057329f: mov rsi, qword ptr [rbx + 0xa0]
    rsi = v2055;

    // 0x1805732a6: mov rcx, qword ptr [rbx + 0xc8]
    rcx = v2051;

    // 0x1805732bf: mov rcx, qword ptr [rbx + 0x120]
    rcx = v2058;

    // 0x1805732cd: mov rcx, qword ptr [rbx + 0x178]
    rcx = v2057;

    // 0x1805732f0: mov r11, qword ptr [rbx + 0xf0]
    r11 = v2247;

    // 0x18057330f: imul rcx, r9
    rcx = t42;

    // 0x180573313: mov r9, r12
    r9 = v3185;

    // 0x180573316: add r9, rcx
    r9 = t43;

    // 0x180573319: imul r9, rdi
    r9 = t44;

    // 0x180573324: sub rcx, r9
    rcx = t45;

    // 0x180573327: add r10, rcx
    r10 = t46;

    // 0x180573335: sub rcx, r10
    rcx = v3861;

    // 0x18057333c: add r11, rcx
    r11 = t47;

    // 0x180573377: mov r9, rcx
    r9 = v3932;

    // 0x180573388: or rdx, r11
    rdx = v3949;

    // 0x18057338b: mov r10, r13
    r10 = v2870;

    // 0x18057338e: sub r10, rdx
    r10 = v4002;

    // 0x180573391: mov rax, qword ptr [rbp - 0x10]
    rax = v2851;

    // 0x180573395: imul r10, rax
    r10 = v4004;

    // 0x1805733be: sub rsi, rdx
    rsi = v3746;

    // 0x1805733c1: add rdx, r10
    rdx = v4014;

    // 0x1805733c4: sub rsi, r10
    rsi = t48;

    // 0x1805733c7: imul rsi, r13
    rsi = v4067;

    // 0x1805733e0: mov r8, qword ptr [rbp - 0x68]
    r8 = v2883;

    // 0x1805733e4: mov rsi, r8
    rsi = v4101;

    // 0x1805733f7: imul r10, rax
    r10 = v4115;

    // 0x1805733fb: mov r14, qword ptr [rbp - 0x30]
    r14 = v2794;

    // 0x180573413: mov rsi, rdx
    rsi = v4147;

    // 0x180573419: add rcx, rdx
    rcx = v4147;

    // 0x18057342d: or rdx, rcx
    rdx = v4166;

    // 0x180573430: mov r10, r11
    r10 = v4090;

    // 0x180573439: lea ecx, [r11 + r12]
    rcx = t49;

    // 0x18057343d: mov edi, ecx
    rdi = t49;

    // 0x18057343f: sub ecx, esi
    rcx = t49;

    // 0x180573441: sub ecx, esi
    rcx = t49;

    // 0x180573455: and edi, ebx
    rdi = t50;

    // 0x180573457: and ecx, ebx
    rcx = t51;

    // 0x180573460: sub r10, rdx
    r10 = v4280;

    // 0x180573463: imul r10, rax
    r10 = v4282;

    // 0x18057346d: shr r12d, 0x12
    r12 = t52;

    // 0x18057347d: adc r12w, bx
    r12 = t53;

    // 0x180573481: sub r12d, esi
    r12 = t54;

    // 0x180573484: shl r12d, 0x12
    r12 = t55;

    // 0x180573488: or r12d, ecx
    r12 = t56;

    // 0x18057349c: mov rcx, r8
    rcx = v4101;

    // 0x1805734b8: imul rdx, rcx
    rdx = v4403;

    // 0x1805734bc: mov rdi, rcx
    rdi = v4420;

    // 0x18057350c: mov rax, r8
    rax = v4101;

    // 0x18057351f: imul rcx, rdi
    rcx = v4527;

    // 0x180573546: imul rsi, rdi
    rsi = v4574;

    // 0x180573550: mov r11, qword ptr [rbp - 0x20]
    r11 = v2796;

    // 0x180573554: mov rsi, r11
    rsi = v4602;

    // 0x18057355b: mov rax, qword ptr [rbp - 0xb0]
    rax = v3774;

    // 0x180573562: mov rdi, rax
    rdi = v4613;

    // 0x180573565: shr rdi, 0x22
    rdi = t57;

    // 0x180573569: add edi, esi
    rdi = t58;

    // 0x180573575: mov rsi, rax
    rsi = v4613;

    // 0x180573578: and rsi, r10
    rsi = t59;

    // 0x18057357b: lea r9, [r11 + rax]
    r9 = v4613;

    // 0x180573586: and r9, r10
    r9 = t60;

    // 0x18057359a: mov r9, r8
    r9 = v4690;

    // 0x1805735ae: mov r8, qword ptr [rbp - 0xd0]
    r8 = v3787;

    // 0x1805735b9: lea rdx, [r11 + rax]
    rdx = v4613;

    // 0x1805735bd: add rdx, 0x20
    rdx = t61;

    // 0x1805735c1: and rdx, r10
    rdx = t62;

    // 0x1805735c8: mov eax, edi
    rax = t58;

    // 0x1805735ca: adc eax, r9d
    rax = t63;

    // 0x1805735cd: shl rax, 0x22
    rax = t64;

    // 0x1805735d1: or rax, rdx
    rax = t65;

    // 0x1805735f0: mov rdx, r14
    rdx = v4127;

    // 0x1805735f3: mov r10, r14
    r10 = v4127;

    // 0x180573623: mov r14, r15
    r14 = v2809;

    // 0x180573626: mov rcx, r9
    rcx = v4794;

    // 0x18057364a: mov r13, r11
    r13 = v4602;

    // 0x18057364d: xor r13, r15
    r13 = v4885;

    // 0x180573654: mov rcx, r13
    rcx = v4896;

    // 0x18057365b: mov r8, r13
    r8 = v4896;

    // 0x180573672: mov rax, r11
    rax = v4602;

    // 0x180573675: xor rax, rdx
    rax = v4932;

    // 0x18057367c: mov rcx, rax
    rcx = v4943;

    // 0x180573683: mov r13, rax
    r13 = v4943;

    // 0x1805736a5: mov rdx, r11
    rdx = v4602;

    // 0x1805736a8: xor rdx, rax
    rdx = v4994;

    // 0x1805736af: mov rcx, rdx
    rcx = v5005;

    // 0x1805736b6: mov r15, rdx
    r15 = v5005;

    // 0x1805736bd: shr r15, cl
    r15 = v5020;

    // 0x1805736f3: or rax, rcx
    rax = v5036;

    // 0x180573704: mov rdx, r11
    rdx = v4602;

    // 0x180573707: xor rdx, rax
    rdx = v5101;

    // 0x18057370e: mov rcx, rdx
    rcx = v5112;

    // 0x180573715: mov r13, rdx
    r13 = v5112;

    // 0x180573741: imul rsi, rax
    rsi = v4877;

    // 0x180573745: mov r15, rax
    r15 = v5173;

    // 0x18057374e: sub r12, rbx
    r12 = v5194;

    // 0x180573765: mov rcx, r13
    rcx = v5220;

    // 0x18057376b: mov rdx, rcx
    rdx = v5224;

    // 0x18057376e: sub rdx, rbx
    rdx = v5232;

    // 0x180573771: lea rsi, [rbx + r9]
    rsi = v4794;

    // 0x180573775: mov r8, qword ptr [rbp - 0x10]
    r8 = v2851;

    // 0x18057377d: add rsi, rax
    rsi = v5242;

    // 0x180573780: sub rdx, rax
    rdx = v5234;

    // 0x180573783: mov rax, qword ptr [rbp - 0x70]
    rax = v3707;

    // 0x180573787: mov r12, qword ptr [rbp - 0xa0]
    r12 = v3800;

    // 0x18057378e: sub rax, r12
    rax = v5266;

    // 0x180573791: imul rax, r8
    rax = v5270;

    // 0x180573795: add rax, r12
    rax = v5278;

    // 0x180573798: mov r12, qword ptr [rbp - 0x18]
    r12 = v4049;

    // 0x18057379c: imul rdx, r12
    rdx = v5258;

    // 0x1805737ce: mov r11, qword ptr [rbp - 0x58]
    r11 = v4848;

    // 0x1805737d2: mov rsi, r11
    rsi = v5343;

    // 0x1805737e8: imul rbx, r15
    rbx = v5357;

    // 0x1805737f4: sub rax, rdx
    rax = v5377;

    // 0x180573804: sub rcx, rdx
    rcx = v5224;

    // 0x180573807: lea rax, [rdx + r9]
    rax = v4794;

    // 0x18057380f: add rax, rsi
    rax = v5415;

    // 0x180573812: sub rcx, rsi
    rcx = v5407;

    // 0x180573815: mov rsi, qword ptr [rbp - 0x20]
    rsi = v2796;

    // 0x180573819: mov rdx, rsi
    rdx = v5437;

    // 0x18057381c: mov r10, qword ptr [rbp - 0x40]
    r10 = v3761;

    // 0x180573823: imul rdx, r8
    rdx = v5443;

    // 0x18057382a: imul rcx, r12
    rcx = v5429;

    // 0x180573832: mov rax, qword ptr [rbp - 0xb0]
    rax = v3774;

    // 0x180573839: add rax, rsi
    rax = v5478;

    // 0x18057383c: add rax, 0x10
    rax = t66;

    // 0x18057384a: and rax, r10
    rax = t67;

    // 0x180573851: mov rcx, qword ptr [rbp - 0x90]
    rcx = v4690;

    // 0x180573858: lea esi, [rdi + rcx]
    rsi = t58;

    // 0x180573862: adc edi, ecx
    rdi = t68;

    // 0x180573864: shl rdi, 0x22
    rdi = t69;

    // 0x180573868: or rdi, rax
    rdi = t70;

    // 0x18057386b: mov rax, r9
    rax = v4794;

    // 0x18057386e: sub rax, rdi
    rax = t71;

    // 0x180573871: imul rax, r15
    rax = v5553;

    // 0x180573875: mov rcx, r13
    rcx = v5220;

    // 0x180573878: sub rcx, rdi
    rcx = t72;

    // 0x18057387b: lea rdx, [rax + rdi]
    rdx = t73;

    // 0x18057387f: sub rcx, rax
    rcx = t74;

    // 0x180573882: mov rbx, qword ptr [rbp - 0x60]
    rbx = v4420;

    // 0x180573886: imul rcx, rbx
    rcx = v5577;

    // 0x18057388e: shl rsi, 0x22
    rsi = t75;

    // 0x180573892: add rsi, qword ptr [rbp - 0xc0]
    rsi = t76;

    // 0x1805738a0: sub r9, rsi
    r9 = t77;

    // 0x1805738a3: imul r9, r15
    r9 = v5636;

    // 0x1805738ab: mov rax, r13
    rax = v5220;

    // 0x1805738ae: sub rax, rsi
    rax = t78;

    // 0x1805738b1: sub rax, r9
    rax = t79;

    // 0x1805738b4: add r9, rsi
    r9 = t80;

    // 0x1805738b7: imul rax, rbx
    rax = v5669;

    // 0x1805738bb: mov rsi, rbx
    rsi = v5585;

    // 0x1805738e5: imul rdx, r15
    rdx = v5740;

    // 0x1805738e9: mov r13, qword ptr [rbp - 0x68]
    r13 = v2883;

    // 0x1805738f3: mov rbx, qword ptr [rbp - 0x30]
    rbx = v2794;

    // 0x1805738fd: imul rcx, rsi
    rcx = v5756;

    // 0x18057392c: mov rcx, rax
    rcx = v5796;

    // 0x180573933: mov rsi, rax
    rsi = v5796;

    // 0x180573941: sub rdi, rax
    rdi = v5843;

    // 0x18057395d: mov r8, rax
    r8 = v5796;

    // 0x180573977: mov r14, rax
    r14 = v5796;

    // 0x18057397a: xor r14, r11
    r14 = v5939;

    // 0x180573981: mov rcx, r14
    rcx = v5950;

    // 0x180573988: mov r10, r14
    r10 = v5950;

    // 0x18057399c: mov rdi, rax
    rdi = v5796;

    // 0x18057399f: xor rdi, rsi
    rdi = v5979;

    // 0x1805739a6: mov rcx, rdi
    rcx = v5990;

    // 0x1805739ad: mov r15, rdi
    r15 = v5990;

    // 0x1805739df: mov rdi, rax
    rdi = v5796;

    // 0x1805739e2: xor rdi, rsi
    rdi = v6057;

    // 0x1805739e9: mov rcx, rdi
    rcx = v6068;

    // 0x1805739f0: mov r15, rdi
    r15 = v6068;

    // 0x180573a1b: mov rdi, rax
    rdi = v5796;

    // 0x180573a1e: xor rdi, rsi
    rdi = v6124;

    // 0x180573a25: mov rcx, rdi
    rcx = v6135;

    // 0x180573a2c: mov r15, rdi
    r15 = v6135;

    // 0x180573a67: mov rdi, rcx
    rdi = v6235;

    // 0x180573a6a: mov r11, rcx
    r11 = v6235;

    // 0x180573a74: mov r14, qword ptr [rbp - 0x48]
    r14 = v5184;

    // 0x180573a7b: mov rsi, qword ptr [rbp - 0x58]
    rsi = v4848;

    // 0x180573a83: imul rdi, rcx
    rdi = v6263;

    // 0x180573a87: mov r15, rdi
    r15 = v6265;

    // 0x180573a9a: mov r9, rcx
    r9 = v6281;

    // 0x180573aae: mov r10, qword ptr [rbp - 0x38]
    r10 = v4844;

    // 0x180573acb: mov rdx, qword ptr [rbp - 0x60]
    rdx = v4420;

    // 0x180573acf: imul r12, rdx
    r12 = v6347;

    // 0x180573ad7: imul rsi, r14
    rsi = v6331;

    // 0x180573adb: mov r12, r14
    r12 = v6252;

    // 0x180573ae1: imul rcx, rdx
    rcx = v6378;

    // 0x180573aff: mov rsi, qword ptr [rbp - 0xc8]
    rsi = v3303;

    // 0x180573b06: xor rsi, rdx
    rsi = t81;

    // 0x180573b09: imul rsi, rdx
    rsi = t82;

    // 0x180573b0d: mov rcx, rsi
    rcx = v6436;

    // 0x180573b10: shr rcx, 0x3c
    rcx = t83;

    // 0x180573b14: mov rdi, rsi
    rdi = v6436;

    // 0x180573b17: shr rdi, 0x20
    rdi = t84;

    // 0x180573b1b: shr rdi, cl
    rdi = t85;

    // 0x180573b1e: xor rdi, rsi
    rdi = t86;

    // 0x180573b21: imul rdi, rdx
    rdi = t87;

    // 0x180573b2f: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v2951;

    // 0x180573b36: xor rsi, rdx
    rsi = v6476;

    // 0x180573b3d: mov rcx, rsi
    rcx = v6487;

    // 0x180573b44: mov r8, rsi
    r8 = v6487;

    // 0x180573b4e: xor rdi, qword ptr [rbp - 0x98]
    rdi = t88;

    // 0x180573b72: add rsi, rdi
    rsi = t89;

    // 0x180573b75: imul rsi, qword ptr [rbp - 0xb8]
    rsi = t90;

    // 0x180573b7d: mov rcx, r8
    rcx = v6545;

    // 0x180573b80: sub rcx, rsi
    rcx = t91;

    // 0x180573b8d: add rbx, rcx
    rbx = t92;

    // 0x180573b9f: mov r8, rax
    r8 = v5796;

    // 0x180573ba2: xor r8, rdi
    r8 = v6601;

    // 0x180573ba9: mov rcx, r8
    rcx = v6612;

    // 0x180573bb0: mov rdx, r8
    rdx = v6612;

    // 0x180573bba: add rbx, rsi
    rbx = v6573;

    // 0x180573bce: mov rdi, rax
    rdi = v5796;

    // 0x180573bd1: xor rdi, rsi
    rdi = v6660;

    // 0x180573bd8: mov rcx, rdi
    rcx = v6671;

    // 0x180573bdf: mov r8, rdi
    r8 = v6671;

    // 0x180573c00: mov r14, rcx
    r14 = v6720;

    // 0x180573c14: mov rdi, rax
    rdi = v5796;

    // 0x180573c17: xor rdi, rsi
    rdi = v6740;

    // 0x180573c1e: mov rcx, rdi
    rcx = v6751;

    // 0x180573c25: mov r8, rdi
    r8 = v6751;

    // 0x180573c46: mov r13, rcx
    r13 = v6800;

    // 0x180573c5a: xor rax, rsi
    rax = v6820;

    // 0x180573c61: mov rcx, rax
    rcx = v6829;

    // 0x180573c68: mov rdi, rax
    rdi = v6829;

    // 0x180573c9a: mov r8, qword ptr [rbp - 0x10]
    r8 = v2851;

    // 0x180573ca1: mov r9, rax
    r9 = v6919;

    // 0x180573cab: mov rax, r13
    rax = v6807;

    // 0x180573cc1: mov rsi, qword ptr [rbp - 0x20]
    rsi = v2796;

    // 0x180573cc5: xor rsi, rdx
    rsi = v6957;

    // 0x180573ccc: mov rcx, rsi
    rcx = v6968;

    // 0x180573cd3: mov rdi, rsi
    rdi = v6968;

    // 0x180573cda: shr rdi, cl
    rdi = v6983;

    // 0x180573cef: mov rdx, r12
    rdx = v6376;

    // 0x180573cf2: mov rcx, r8
    rcx = v6917;

    // 0x180573d1b: sub r10, rbx
    r10 = t93;

    // 0x180573d1e: imul r10, rax
    r10 = v7095;

    // 0x180573d22: mov rax, rdi
    rax = v7008;

    // 0x180573d25: sub rax, rbx
    rax = t94;

    // 0x180573d28: sub rax, r10
    rax = t95;

    // 0x180573d35: add r11, rax
    r11 = t96;

    // 0x180573d38: imul r11, rdx
    r11 = v7127;

    // 0x180573d3c: mov rax, qword ptr [rbp - 0xe0]
    rax = v3694;

    // 0x180573d43: lea r15, [rbx + rax]
    r15 = t97;

    // 0x180573d47: lea rsi, [r10 + r11]
    rsi = t98;

    // 0x180573d4b: add r15, rsi
    r15 = t99;

    // 0x180573d4e: add rsi, rbx
    rsi = t100;

    // 0x180573d5b: mov r14, qword ptr [rbp - 0x70]
    r14 = v3707;

    // 0x180573d5f: mov rdx, r14
    rdx = v7163;

    // 0x180573d62: xor rdx, r12
    rdx = t101;

    // 0x180573d65: imul rdx, r12
    rdx = t102;

    // 0x180573d69: mov rcx, rdx
    rcx = v7174;

    // 0x180573d6c: shr rcx, 0x3c
    rcx = t103;

    // 0x180573d70: mov rax, rdx
    rax = v7174;

    // 0x180573d73: shr rax, 0x20
    rax = t104;

    // 0x180573d77: shr rax, cl
    rax = t105;

    // 0x180573d84: sub r8, rsi
    r8 = t106;

    // 0x180573d87: xor rax, rdx
    rax = t107;

    // 0x180573d8a: imul rax, r12
    rax = t108;

    // 0x180573d98: mov r12, r14
    r12 = v7163;

    // 0x180573d9b: xor r12, rdx
    r12 = t109;

    // 0x180573d9e: imul r12, rdx
    r12 = t110;

    // 0x180573da2: mov rcx, r12
    rcx = v7235;

    // 0x180573da5: shr rcx, 0x3c
    rcx = t111;

    // 0x180573da9: mov rsi, r12
    rsi = v7235;

    // 0x180573dac: shr rsi, 0x20
    rsi = t112;

    // 0x180573db0: shr rsi, cl
    rsi = t113;

    // 0x180573db3: xor rsi, r12
    rsi = t114;

    // 0x180573db6: imul rsi, rdx
    rsi = t115;

    // 0x180573dba: xor rax, rsi
    rax = t116;

    // 0x180573dc7: xor r12, rax
    r12 = t117;

    // 0x180573dd4: mov rdx, r14
    rdx = v7163;

    // 0x180573dd7: xor rdx, rdi
    rdx = t118;

    // 0x180573dda: imul rdx, rdi
    rdx = t119;

    // 0x180573dde: mov rcx, rdx
    rcx = v7302;

    // 0x180573de1: shr rcx, 0x3c
    rcx = t120;

    // 0x180573de5: mov rax, rdx
    rax = v7302;

    // 0x180573de8: shr rax, 0x20
    rax = t121;

    // 0x180573dec: shr rax, cl
    rax = t122;

    // 0x180573def: xor rax, rdx
    rax = t123;

    // 0x180573df2: imul rax, rdi
    rax = t124;

    // 0x180573df6: xor rax, rsi
    rax = t125;

    // 0x180573e03: mov rdx, r14
    rdx = v7163;

    // 0x180573e06: xor rdx, r9
    rdx = t126;

    // 0x180573e09: imul rdx, r9
    rdx = t127;

    // 0x180573e0d: mov rcx, rdx
    rcx = v7360;

    // 0x180573e10: shr rcx, 0x3c
    rcx = t128;

    // 0x180573e14: mov rdi, rdx
    rdi = v7360;

    // 0x180573e17: shr rdi, 0x20
    rdi = t129;

    // 0x180573e1b: shr rdi, cl
    rdi = t130;

    // 0x180573e28: xor rcx, rax
    rcx = t131;

    // 0x180573e2b: or rcx, r12
    rcx = t132;

    // 0x180573e2e: xor rdi, rdx
    rdi = t133;

    // 0x180573e31: imul rdi, r9
    rdi = t134;

    // 0x180573e35: xor rdi, rsi
    rdi = t135;

    // 0x180573e42: xor rax, rdi
    rax = t136;

    // 0x180573e45: mov rdi, qword ptr [rbp - 0x38]
    rdi = v4844;

    // 0x180573e59: mov r9, qword ptr [rbp - 0x18]
    r9 = v4049;

    // 0x180573e67: imul r8, rdx
    r8 = v7205;

    // 0x180573e6b: add r15, r8
    r15 = t137;

    // 0x180573e6e: or rax, rcx
    rax = t138;

    // 0x180573e71: mov rax, qword ptr [rbp - 0x80]
    rax = v6357;

    // 0x180573e75: mov rcx, qword ptr [rbp - 0x28]
    rcx = v6896;

    // 0x180573e86: sete dil
    rdi = t139;

    // 0x180573e8a: and edi, r9d
    rdi = t140;

    // 0x180573e97: mov rdx, r14
    rdx = v7163;

    // 0x180573e9a: xor rdx, rax
    rdx = t141;

    // 0x180573e9d: imul rdx, rax
    rdx = t142;

    // 0x180573ea1: mov rcx, rdx
    rcx = v7530;

    // 0x180573ea4: shr rcx, 0x3c
    rcx = t143;

    // 0x180573ea8: mov r12, rdx
    r12 = v7530;

    // 0x180573eab: shr r12, 0x20
    r12 = t144;

    // 0x180573eaf: shr r12, cl
    r12 = t145;

    // 0x180573eb2: xor r12, rdx
    r12 = t146;

    // 0x180573eb5: imul r12, rax
    r12 = t147;

    // 0x180573eb9: xor r12, rsi
    r12 = t148;

    // 0x180573ec0: mov rax, r12
    rax = v7570;

    // 0x180573ec3: sub rax, rbx
    rax = t149;

    // 0x180573ec6: sub rax, r10
    rax = t150;

    // 0x180573ec9: sub rax, r11
    rax = t151;

    // 0x180573ecc: sub rax, r8
    rax = t152;

    // 0x180573ed9: add rcx, rax
    rcx = t153;

    // 0x180573ee0: imul rcx, rdi
    rcx = t154;

    // 0x180573ee4: add rcx, r15
    rcx = t155;

    // 0x180573ef8: mov rcx, qword ptr [rbp - 0x110]
    rcx = v6406;

    // 0x180573f03: mov r10, qword ptr [rbp - 0xf0]
    r10 = v6878;

    // 0x180573f11: add rax, qword ptr [rbp - 0x78]
    rax = v3892;

    // 0x180573f15: mov r8, qword ptr [rbp - 0x90]
    r8 = v5617;

    // 0x180573f1c: sub r14, r8
    r14 = t156;

    // 0x180573f1f: or rdi, qword ptr [rbp - 0x10]
    rdi = t157;

    // 0x180573f23: mov r12, qword ptr [rbp - 0x48]
    r12 = v7030;

    // 0x180573f27: mov r11, r12
    r11 = v7706;

    // 0x180573f2a: or r11, rdi
    r11 = t158;

    // 0x180573f31: mov sil, byte ptr [rbp - 1]
    rsi = t159;

    // 0x180573f3f: sete bl
    rbx = t160;

    // 0x180573f42: or bl, sil
    rbx = t160;

    // 0x180573f45: mov rsi, qword ptr [rbp - 0xe8]
    rsi = v6235;

    // 0x180573f5c: or rdx, r11
    rdx = v7710;

    // 0x180573f5f: imul rdx, r14
    rdx = t161;

    // 0x180573f63: mov r13, rdx
    r13 = v7787;

    // 0x180573f70: mov rcx, qword ptr [rbp - 0x38]
    rcx = v4844;

    // 0x180573f77: mov rdx, qword ptr [rbp - 0x128]
    rdx = v3720;

    // 0x180573f7e: sub rsi, rdx
    rsi = t162;

    // 0x180573f8b: add r9, rsi
    r9 = t163;

    // 0x180573f8e: mov r10, qword ptr [rbp - 0x30]
    r10 = v7075;

    // 0x180573f92: imul r9, r10
    r9 = v7816;

    // 0x180573f96: mov rbx, qword ptr [rbp - 0x20]
    rbx = v2796;

    // 0x180573f9a: mov r15, rbx
    r15 = v7830;

    // 0x180573f9d: sub r15, rdx
    r15 = t164;

    // 0x180573fa0: sub r15, r9
    r15 = t165;

    // 0x180573fa3: imul r15, r12
    r15 = v7842;

    // 0x180573fa7: mov r14, r12
    r14 = v7706;

    // 0x180573faa: add r15, r9
    r15 = t166;

    // 0x180573fad: add rdx, r15
    rdx = t167;

    // 0x180573fb0: neg r15
    r15 = t168;

    // 0x180573fb3: imul r15, rdi
    r15 = t169;

    // 0x180573fb7: add r15, rdx
    r15 = t170;

    // 0x180573fc7: add r13, r8
    r13 = t171;

    // 0x180573fd8: imul r12, r8
    r12 = t172;

    // 0x180573fdc: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v3303;

    // 0x180573fe3: sub r8, rdx
    r8 = t173;

    // 0x180573fe6: imul r8, r10
    r8 = v7928;

    // 0x180573fea: mov r13, r10
    r13 = v7824;

    // 0x180573fed: add rdx, r8
    rdx = t174;

    // 0x180573ff0: sub r12, rdx
    r12 = t175;

    // 0x180573ff3: imul r12, r14
    r12 = v7950;

    // 0x180573ff7: sub r9, rdx
    r9 = t176;

    // 0x180573ffa: sub r9, r12
    r9 = t177;

    // 0x180574007: add r10, r9
    r10 = t178;

    // 0x18057400a: add r8, r12
    r8 = t179;

    // 0x18057400d: add r12, rdx
    r12 = t180;

    // 0x180574010: mov r9, qword ptr [rbp - 0x10]
    r9 = v7458;

    // 0x180574014: imul r10, r9
    r10 = v7980;

    // 0x180574018: add r8, r10
    r8 = t181;

    // 0x18057401b: add r12, r10
    r12 = t182;

    // 0x18057401e: neg r8
    r8 = t183;

    // 0x180574021: mov rcx, qword ptr [rbp - 0x18]
    rcx = v7512;

    // 0x180574025: imul r8, rcx
    r8 = t184;

    // 0x180574029: add r12, r8
    r12 = t185;

    // 0x180574036: imul rsi, qword ptr [rbp - 0x148]
    rsi = t186;

    // 0x18057403e: add rsi, qword ptr [rbp - 0x140]
    rsi = t187;

    // 0x180574045: add rsi, qword ptr [rbp - 0x138]
    rsi = v8054;

    // 0x18057404c: mov rdx, qword ptr [rbp - 0x78]
    rdx = v3892;

    // 0x180574050: add rdx, qword ptr [rbp - 0x170]
    rdx = t188;

    // 0x180574057: imul rax, r13
    rax = v7681;

    // 0x18057405b: add rsi, rax
    rsi = t189;

    // 0x18057405e: sub rdx, rax
    rdx = t190;

    // 0x180574061: mov rdi, qword ptr [rbp - 0x150]
    rdi = v3911;

    // 0x180574068: sub rdi, rax
    rdi = t191;

    // 0x18057406b: mov rax, rdx
    rax = v8092;

    // 0x18057406e: imul rax, r14
    rax = v8110;

    // 0x180574072: add rsi, rax
    rsi = t192;

    // 0x180574075: sub rdi, rax
    rdi = t193;

    // 0x180574078: sub rdx, rax
    rdx = t194;

    // 0x18057407b: imul rdi, r9
    rdi = v8124;

    // 0x18057407f: add rsi, rdi
    rsi = t195;

    // 0x180574082: sub rdx, rdi
    rdx = t196;

    // 0x180574085: imul rdx, rcx
    rdx = t197;

    // 0x180574089: add rdx, rsi
    rdx = t198;

    // 0x180574090: mov rax, qword ptr [rbp - 0x158]
    rax = v3748;

    // 0x180574097: mov rdx, qword ptr [rbp - 0x80]
    rdx = v7494;

    // 0x18057409b: sub rdx, rax
    rdx = t199;

    // 0x18057409e: imul rdx, qword ptr [rbp - 0x108]
    rdx = v8187;

    // 0x1805740a6: mov rcx, qword ptr [rbp - 0x40]
    rcx = v6281;

    // 0x1805740aa: sub rcx, rax
    rcx = t200;

    // 0x1805740ad: sub rcx, rdx
    rcx = t201;

    // 0x1805740b0: imul rcx, qword ptr [rbp - 0x88]
    rcx = v8209;

    // 0x1805740b8: add rcx, rdx
    rcx = t202;

    // 0x1805740bb: add rax, rcx
    rax = t203;

    // 0x1805740be: neg rcx
    rcx = t204;

    // 0x1805740c1: imul rcx, r11
    rcx = t205;

    // 0x1805740c5: add rcx, rax
    rcx = t206;

    // 0x1805740d6: mov r9, rbx
    r9 = v7830;

    // 0x1805740d9: xor r9, rax
    r9 = v8268;

    // 0x1805740e0: mov rcx, r9
    rcx = v8279;

    // 0x1805740e7: mov rsi, r9
    rsi = v8279;

    // 0x1805740fe: mov r10, rbx
    r10 = v7830;

    // 0x180574101: xor r10, r9
    r10 = v8315;

    // 0x180574108: mov rcx, r10
    rcx = v8326;

    // 0x18057410f: mov r11, r10
    r11 = v8326;

    // 0x180574141: mov rax, qword ptr [rbp - 0x120]
    rax = v4644;

    // 0x180574148: add rax, rcx
    rax = t207;

    // 0x180574155: and rax, rdx
    rax = t208;

    // 0x180574158: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v3774;

    // 0x18057415f: mov rsi, qword ptr [rbp - 0x118]
    rsi = v4763;

    // 0x180574166: sub rsi, rdx
    rsi = t209;

    // 0x180574169: imul rsi, r13
    rsi = v8419;

    // 0x180574178: adc ecx, dword ptr [rbp - 0xa0]
    rcx = t210;

    // 0x18057417e: shl rcx, 0x22
    rcx = t211;

    // 0x180574182: or rcx, rax
    rcx = t212;

    // 0x18057418f: imul rdi, rcx
    rdi = t213;

    // 0x180574193: mov rax, rdx
    rax = v8415;

    // 0x180574196: sub rdi, rdx
    rdi = t214;

    // 0x180574199: sub rdi, rsi
    rdi = t215;

    // 0x18057419c: imul rdi, r14
    rdi = v8485;

    // 0x1805741a0: add rdi, rsi
    rdi = t216;

    // 0x1805741a3: add rax, rdi
    rax = t217;

    // 0x1805741a6: neg rdi
    rdi = t218;

    // 0x1805741a9: imul rdi, qword ptr [rbp - 0x70]
    rdi = t219;

    // 0x1805741ae: add rdi, rax
    rdi = t220;

    // 0x1805741c9: add rsi, rcx
    rsi = v8539;

    // 0x1805741cc: imul rsi, qword ptr [rbp - 0xb8]
    rsi = t221;

    // 0x1805741d4: lea r10, [rbx + rsi]
    r10 = v8549;

    // 0x1805741d8: mov rdx, rbx
    rdx = v7830;

    // 0x1805741e5: sub rax, r10
    rax = t222;

    // 0x1805741ed: mov rcx, qword ptr [rbp - 0x130]
    rcx = v4464;

    // 0x1805741f4: sub rcx, r10
    rcx = t223;

    // 0x1805741f7: sub rcx, rax
    rcx = v8573;

    // 0x180574204: add rbx, rcx
    rbx = t224;

    // 0x180574207: imul rbx, r13
    rbx = v8591;

    // 0x18057420b: add rbx, rax
    rbx = v8599;

    // 0x18057420e: add rsi, rbx
    rsi = t225;

    // 0x18057421d: mov r11, rdx
    r11 = v8619;

    // 0x180574220: xor r11, r9
    r11 = v8621;

    // 0x180574227: mov rcx, r11
    rcx = v8632;

    // 0x18057422e: mov r8, r11
    r8 = v8632;

    // 0x180574242: sub r14, rsi
    r14 = t226;

    // 0x180574256: mov r13, rdx
    r13 = v8619;

    // 0x180574259: xor r13, r9
    r13 = v8682;

    // 0x180574260: mov rcx, r13
    rcx = v8693;

    // 0x180574267: mov r11, r13
    r11 = v8693;

    // 0x180574285: mov rax, rdx
    rax = v8619;

    // 0x180574288: xor rax, r13
    rax = v8740;

    // 0x18057428f: mov rcx, rax
    rcx = v8751;

    // 0x180574296: mov r9, rax
    r9 = v8751;

    // 0x1805742c1: xor rdx, rax
    rdx = v8807;

    // 0x1805742c8: mov rcx, rdx
    rcx = v8816;

    // 0x1805742cf: mov r11, rdx
    r11 = v8816;

    // 0x1805742e6: or r13, rsi
    r13 = v8782;

    // 0x180574300: mov rcx, r14
    rcx = v8663;

    // 0x180574303: imul rcx, qword ptr [rbp - 0x48]
    rcx = v8888;

    // 0x18057430b: or rax, r13
    rax = v8854;

    // 0x180574319: mov rdx, qword ptr [rbp - 0x20]
    rdx = v2796;

    // 0x180574320: sub rdx, rbx
    rdx = t227;

    // 0x180574323: sub rdx, r10
    rdx = t228;

    // 0x180574326: add rdx, r8
    rdx = t229;

    // 0x180574329: sub rdx, rcx
    rdx = t230;

    // 0x180574336: add rdx, rsi
    rdx = t231;

    // 0x180574339: add rbx, r10
    rbx = t232;

    // 0x18057433c: sub r14, rcx
    r14 = t233;

    // 0x18057433f: add rbx, rcx
    rbx = t234;

    // 0x180574342: imul rdx, qword ptr [rbp - 0x10]
    rdx = v8955;

    // 0x180574347: sub r14, rdx
    r14 = t235;

    // 0x18057434a: add rbx, rdx
    rbx = t236;

    // 0x180574357: add r9, rbx
    r9 = t237;

    // 0x18057435a: imul r14, qword ptr [rbp - 0x18]
    r14 = t238;

    // 0x180574369: mov r13, qword ptr [rbp - 0x168]
    r13 = v4090;

    // 0x180574370: mov rsi, r13
    rsi = v9023;

    // 0x180574373: xor rsi, rdx
    rsi = v9021;

    // 0x18057437a: mov rcx, rsi
    rcx = v9034;

    // 0x180574381: mov rbx, rsi
    rbx = v9034;

    // 0x18057438b: add r9, r14
    r9 = t239;

    // 0x18057439f: mov rsi, r13
    rsi = v9023;

    // 0x1805743a2: xor rsi, rdx
    rsi = v9082;

    // 0x1805743a9: mov rcx, rsi
    rcx = v9093;

    // 0x1805743b0: mov r10, rsi
    r10 = v9093;

    // 0x1805743db: mov rsi, r13
    rsi = v9023;

    // 0x1805743de: xor rsi, rdx
    rsi = v9149;

    // 0x1805743e5: mov rcx, rsi
    rcx = v9160;

    // 0x1805743ec: mov r14, rsi
    r14 = v9160;

    // 0x180574417: mov r14, r13
    r14 = v9023;

    // 0x18057441a: xor r14, rdx
    r14 = v9216;

    // 0x180574421: mov rcx, r14
    rcx = v9227;

    // 0x180574428: mov rsi, r14
    rsi = v9227;

    // 0x18057442f: shr rsi, cl
    rsi = v9242;

    // 0x180574432: or rbx, r11
    rbx = v9142;

    // 0x18057444c: or rcx, rbx
    rcx = v9256;

    // 0x18057444f: mov rcx, qword ptr [rbp - 0x160]
    rcx = v2792;

    // 0x180574456: mov r10, qword ptr [rbp - 0x98]
    r10 = v7647;

    // 0x180574460: mov rdx, qword ptr [rbp - 0x38]
    rdx = v7901;

    // 0x180574470: mov rdx, qword ptr [rbp - 0x78]
    rdx = v8164;

    // 0x18057447b: mov rdx, qword ptr [rbp - 0x40]
    rdx = v8249;

    // 0x180574494: mov r12, rcx
    r12 = v9297;

    // 0x1805744b8: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v3787;

    // 0x1805744bf: and rax, rdx
    rax = t240;

    // 0x1805744c5: or rcx, rax
    rcx = v9467;

    // 0x1805744c8: mov al, byte ptr [rbp - 0xa8]
    rax = t241;

    // 0x1805744ce: or al, byte ptr [rbp - 2]
    rax = t241;

    // 0x1805744d7: mov r11, qword ptr [rbp - 0x18]
    r11 = v7512;

    // 0x1805744db: or rax, r11
    rax = v9501;

    // 0x1805744de: sub rdx, rcx
    rdx = t242;

    // 0x1805744e1: imul rdx, rax
    rdx = t243;

    // 0x1805744e5: add rdx, rcx
    rdx = t244;

    // 0x1805744fa: add rcx, qword ptr [rbp - 0x60]
    rcx = t245;

    // 0x1805744fe: mov rdi, qword ptr [rbp - 0xb8]
    rdi = v3597;

    // 0x180574505: imul rcx, rdi
    rcx = t246;

    // 0x180574509: mov rdx, qword ptr [rbp - 0x68]
    rdx = v6545;

    // 0x18057450d: sub rdx, rcx
    rdx = t247;

    // 0x18057451a: add rax, rdx
    rax = t248;

    // 0x18057451d: mov rsi, qword ptr [rbp - 0x50]
    rsi = v3277;

    // 0x180574525: add rax, rcx
    rax = v9553;

    // 0x180574528: mov rdx, qword ptr [rbp - 0x58]
    rdx = v7008;

    // 0x18057452c: sub rdx, rax
    rdx = t249;

    // 0x180574539: add rcx, rdx
    rcx = t250;

    // 0x18057453c: mov r9, qword ptr [rbp - 0x48]
    r9 = v7030;

    // 0x180574540: imul rcx, r9
    rcx = v9603;

    // 0x180574544: mov rdx, qword ptr [rbp - 0x28]
    rdx = v7570;

    // 0x180574548: sub rdx, rax
    rdx = t251;

    // 0x18057454b: sub rdx, rcx
    rdx = t252;

    // 0x18057454e: mov r8, rdx
    r8 = v9627;

    // 0x18057455b: add rdx, r8
    rdx = t253;

    // 0x18057455e: add rax, qword ptr [rbp - 0xe0]
    rax = t254;

    // 0x180574565: add rax, rcx
    rax = t255;

    // 0x180574572: add rcx, rax
    rcx = t256;

    // 0x180574575: imul rdx, r11
    rdx = t257;

    // 0x180574579: add rcx, rdx
    rcx = t258;

    // 0x18057458e: imul rax, rdi
    rax = t259;

    // 0x18057459c: imul rdx, rdi
    rdx = t260;

    // 0x1805745aa: add rcx, rdx
    rcx = t261;

    // 0x1805745b1: sub rdx, rcx
    rdx = v9704;

    // 0x1805745be: add rsi, rdx
    rsi = t262;

    // 0x1805745c1: imul rsi, qword ptr [rbp - 0x30]
    rsi = v9732;

    // 0x1805745c6: sub rdx, rsi
    rdx = t263;

    // 0x1805745d3: add rdi, rdx
    rdi = t264;

    // 0x1805745d6: imul rdi, r9
    rdi = v9754;

    // 0x1805745da: sub rdx, rdi
    rdx = t265;

    // 0x1805745e7: add r8, rdx
    r8 = t266;

    // 0x1805745ea: imul r8, qword ptr [rbp - 0x10]
    r8 = v9776;

    // 0x1805745ef: sub rdx, r8
    rdx = t267;

    // 0x1805745fc: add r9, rdx
    r9 = t268;

    // 0x1805745ff: imul r9, r11
    r9 = t269;

    // 0x180574603: add rax, qword ptr [rbp - 0xd8]
    rax = t270;

    // 0x18057460a: add rax, rcx
    rax = v9810;

    // 0x18057460d: add rax, rsi
    rax = t271;

    // 0x180574610: add rax, rdi
    rax = t272;

    // 0x180574613: add rax, r8
    rax = t273;

    // 0x180574616: add rax, r9
    rax = t274;

    // 0x180574623: add rcx, rax
    rcx = t275;

    // 0x180574626: add rcx, r10
    rcx = t276;

    // 0x180574630: pop rbp
    rbp = v2057;

    // 0x18039c11a: mov rsp, r12
    rsp = v9395;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v9312;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v7884;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v8040;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v9347;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v9360;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v2247;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v8525;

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
    rax = v9063;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v9522;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18019956d: mov r14, rcx
    r14 = v9916;

    // 0x180199570: movabs rbp, 0xf57e61d515101e84
    rbp = 0xf57e61d515101e84;

    // 0x180199598: mov rdx, rcx
    rdx = v9916;

    // 0x18019959b: imul rdx, rax
    rdx = t277;

    // 0x18019959f: mov r12, rdx
    r12 = v10107;

    // 0x1801995a2: shr r12, 0x20
    r12 = t278;

    // 0x1801995a6: mov rcx, rdx
    rcx = v10107;

    // 0x1801995a9: shr rcx, 0x3c
    rcx = t279;

    // 0x1801995ad: shr r12, cl
    r12 = t280;

    // 0x1801995b0: xor r12, rdx
    r12 = t281;

    // 0x1801995b3: imul r12, rax
    r12 = t282;

    // 0x1801995b7: xor r12, r14
    r12 = t283;

    // 0x1801995c4: imul rax, r12
    rax = t284;

    // 0x1801995cf: neg rax
    rax = t285;

    // 0x1801995e0: imul rax, r12
    rax = t286;

    // 0x1801995eb: neg rax
    rax = t287;

    // 0x1801995ee: mov r15, qword ptr [rdx + rax]
    r15 = 0x0;

    // 0x1801995f2: imul r13, r12
    r13 = t288;

    // 0x1801995fd: neg r13
    r13 = t289;

    // 0x18019960e: imul rax, r12
    rax = t290;

    // 0x18019961c: xor rdi, r14
    rdi = t291;

    // 0x18019961f: xor rdi, rax
    rdi = t292;

    // 0x180199622: imul r8, r12
    r8 = t293;

    // 0x180199632: sub rax, r8
    rax = t294;

    // 0x180199635: mov r8, rdi
    r8 = v10221;

    // 0x18000fb78: push rbx
    rsp = 0x7fff001fef60;

    // 0x18000fb79: mov r11, rdx
    r11 = v10204;

    // 0x18000fb7c: mov r9, rcx
    r9 = v10170;

    // 0x18000fb89: mov rdx, r8
    rdx = v10253;

    // 0x18000fb8c: imul rdx, rax
    rdx = t295;

    // 0x18000fb90: mov r10, rdx
    r10 = v10311;

    // 0x18000fb93: shr r10, 0x20
    r10 = t296;

    // 0x18000fb97: mov rcx, rdx
    rcx = v10311;

    // 0x18000fb9a: shr rcx, 0x3c
    rcx = t297;

    // 0x18000fb9e: shr r10, cl
    r10 = t298;

    // 0x18000fba1: xor r10, rdx
    r10 = t299;

    // 0x18000fba4: imul r10, rax
    r10 = t300;

    // 0x18000fba8: xor r10, r8
    r10 = t301;

    // 0x18000fbb5: imul rax, r10
    rax = t302;

    // 0x18000fbc3: xor rcx, rax
    rcx = t303;

    // 0x18000fbd0: imul rax, r10
    rax = t304;

    // 0x18000fbde: xor r8, rax
    r8 = t305;

    // 0x18000fbeb: imul rax, r10
    rax = t306;

    // 0x18000fbf9: xor rsi, rax
    rsi = t307;

    // 0x18000fbfc: mov r10, rcx
    r10 = v10366;

    // 0x18000fc04: mov rax, r10
    rax = v10403;

    // 0x18000fc0a: div r11
    rax = 0xffffffffffffffff;
    rdx = 0x0;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t308;
    *(uint8_t*)0x7fff001fee4e = t309;
    *(uint8_t*)0x7fff001fee4d = t310;
    *(uint8_t*)0x7fff001fee4c = t311;
    *(uint8_t*)0x7fff001fee4b = t312;
    *(uint8_t*)0x7fff001fee4a = t313;
    *(uint8_t*)0x7fff001fee49 = t314;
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
    *(uint8_t*)0x7fff001fee7f = t315;
    *(uint8_t*)0x7fff001fee7e = t316;
    *(uint8_t*)0x7fff001fee7d = t317;
    *(uint8_t*)0x7fff001fee7c = t318;
    *(uint8_t*)0x7fff001fee7b = t319;
    *(uint8_t*)0x7fff001fee7a = t320;
    *(uint8_t*)0x7fff001fee79 = t321;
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
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t322;
    *(uint8_t*)0x7fff001fee26 = t323;
    *(uint8_t*)0x7fff001fee25 = t324;
    *(uint8_t*)0x7fff001fee24 = t325;
    *(uint8_t*)0x7fff001fee23 = t326;
    *(uint8_t*)0x7fff001fee22 = t327;
    *(uint8_t*)0x7fff001fee21 = t328;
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
    *(uint8_t*)0x7fff001feebf = t329;
    *(uint8_t*)0x7fff001feebe = t330;
    *(uint8_t*)0x7fff001feebd = t331;
    *(uint8_t*)0x7fff001feebc = t332;
    *(uint8_t*)0x7fff001feebb = t333;
    *(uint8_t*)0x7fff001feeba = t334;
    *(uint8_t*)0x7fff001feeb9 = t335;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t336;
    *(uint8_t*)0x7fff001feec6 = t337;
    *(uint8_t*)0x7fff001feec5 = t338;
    *(uint8_t*)0x7fff001feec4 = t339;
    *(uint8_t*)0x7fff001feec3 = t340;
    *(uint8_t*)0x7fff001feec2 = t341;
    *(uint8_t*)0x7fff001feec1 = t342;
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
    *(uint8_t*)0x7fff001feee7 = t343;
    *(uint8_t*)0x7fff001feee6 = t344;
    *(uint8_t*)0x7fff001feee5 = t345;
    *(uint8_t*)0x7fff001feee4 = t346;
    *(uint8_t*)0x7fff001feee3 = t347;
    *(uint8_t*)0x7fff001feee2 = t348;
    *(uint8_t*)0x7fff001feee1 = t349;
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
    *(uint8_t*)0x7fff001feeff = t350;
    *(uint8_t*)0x7fff001feefe = t351;
    *(uint8_t*)0x7fff001feefd = t352;
    *(uint8_t*)0x7fff001feefc = t353;
    *(uint8_t*)0x7fff001feefb = t354;
    *(uint8_t*)0x7fff001feefa = t355;
    *(uint8_t*)0x7fff001feef9 = t356;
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
    *(uint8_t*)0x7fff001fef0f = t357;
    *(uint8_t*)0x7fff001fef0e = t358;
    *(uint8_t*)0x7fff001fef0d = t359;
    *(uint8_t*)0x7fff001fef0c = t360;
    *(uint8_t*)0x7fff001fef0b = t361;
    *(uint8_t*)0x7fff001fef0a = t362;
    *(uint8_t*)0x7fff001fef09 = t363;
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
    *(uint8_t*)0x7fff001fef37 = t364;
    *(uint8_t*)0x7fff001fef36 = t365;
    *(uint8_t*)0x7fff001fef35 = t366;
    *(uint8_t*)0x7fff001fef34 = t367;
    *(uint8_t*)0x7fff001fef33 = t368;
    *(uint8_t*)0x7fff001fef32 = t369;
    *(uint8_t*)0x7fff001fef31 = t370;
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
    *(uint8_t*)0x7fff001fef67 = t371;
    *(uint8_t*)0x7fff001fef66 = t372;
    *(uint8_t*)0x7fff001fef65 = t373;
    *(uint8_t*)0x7fff001fef64 = t374;
    *(uint8_t*)0x7fff001fef63 = t375;
    *(uint8_t*)0x7fff001fef62 = t376;
    *(uint8_t*)0x7fff001fef61 = t377;
    *(uint64_t*)0x7fff001fef60 = v2058;

    // 0x1803901f7: movups xmmword ptr [rsp + 0x130], xmm9
    *(uint128_t*)0x7fff001fef68 = 0x0;

    // 0x180390200: mov qword ptr [rsp + 0x140], r13
    *(uint8_t*)0x7fff001fef7f = t378;
    *(uint8_t*)0x7fff001fef7e = t379;
    *(uint8_t*)0x7fff001fef7d = t380;
    *(uint8_t*)0x7fff001fef7c = t381;
    *(uint8_t*)0x7fff001fef7b = t382;
    *(uint8_t*)0x7fff001fef7a = t383;
    *(uint8_t*)0x7fff001fef79 = t384;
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
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t385;
    *(uint8_t*)0x7fff001fefbe = t386;
    *(uint8_t*)0x7fff001fefbd = t387;
    *(uint8_t*)0x7fff001fefbc = t388;
    *(uint8_t*)0x7fff001fefbb = t389;
    *(uint8_t*)0x7fff001fefba = t390;
    *(uint8_t*)0x7fff001fefb9 = t391;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803b3d51: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1800c7f94: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1800c7fa5: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x180572f3d: push rbp
    *(uint8_t*)0x7fff001fee37 = t385;
    *(uint8_t*)0x7fff001fee36 = t386;
    *(uint8_t*)0x7fff001fee35 = t387;
    *(uint8_t*)0x7fff001fee34 = t388;
    *(uint8_t*)0x7fff001fee33 = t389;
    *(uint8_t*)0x7fff001fee32 = t390;
    *(uint8_t*)0x7fff001fee31 = t391;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180572f5b: mov qword ptr [rbp - 0x20], r9
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v2796;

    // 0x180572f7e: cmp r15, rax
    *(bytes<0>*)<sym> = 0xa1a5556d57500431;

    // 0x180572f81: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x180572f91: cmp r15, rax
    *(bytes<0>*)<sym> = 0xa1a5556d57500432;

    // 0x180572f9b: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v2851;

    // 0x180572fac: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v2794;

    // 0x180572fb3: mov qword ptr [rbp - 0x68], rdi
    *(uint64_t*)0x7fff001fedc8 = v2883;

    // 0x180573063: mov qword ptr [rbp - 0xa8], r8
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v2951;

    // 0x18057308c: mov qword ptr [rbp - 0x28], r10
    *(uint64_t*)0x7fff001fee08 = v3066;

    // 0x1805730a8: mov qword ptr [rbp - 0x170], rsi
    *(uint8_t*)0x7fff001fecc7 = t392;
    *(uint8_t*)0x7fff001fecc6 = t393;
    *(uint8_t*)0x7fff001fecc5 = t394;
    *(uint8_t*)0x7fff001fecc4 = t395;
    *(uint8_t*)0x7fff001fecc3 = t396;
    *(uint8_t*)0x7fff001fecc2 = t397;
    *(uint8_t*)0x7fff001fecc1 = t398;
    *(uint64_t*)0x7fff001fecc0 = v3170;

    // 0x1805730ff: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x528c9e1b93d154db;

    // 0x18057310f: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v3277;

    // 0x18057318c: mov qword ptr [rbp - 0xc8], r8
    *(uint8_t*)0x7fff001fed6f = t399;
    *(uint8_t*)0x7fff001fed6e = t400;
    *(uint8_t*)0x7fff001fed6d = t401;
    *(uint8_t*)0x7fff001fed6c = t402;
    *(uint8_t*)0x7fff001fed6b = t403;
    *(uint8_t*)0x7fff001fed6a = t404;
    *(uint8_t*)0x7fff001fed69 = t405;
    *(uint64_t*)0x7fff001fed68 = v3303;

    // 0x1805731b5: mov qword ptr [rbp - 0x98], r14
    *(uint8_t*)0x7fff001fed9f = t406;
    *(uint8_t*)0x7fff001fed9e = t407;
    *(uint8_t*)0x7fff001fed9d = t408;
    *(uint8_t*)0x7fff001fed9c = t409;
    *(uint8_t*)0x7fff001fed9b = t410;
    *(uint8_t*)0x7fff001fed9a = t411;
    *(uint8_t*)0x7fff001fed99 = t412;
    *(uint64_t*)0x7fff001fed98 = v3388;

    // 0x18057320e: cmp r10, rcx
    *(bytes<0>*)<sym> = t413;

    // 0x180573219: and ecx, esi
    *(bytes<0>*)<sym> = t414;

    // 0x18057321e: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = t415;
    *(uint8_t*)0x7fff001fed7e = t416;
    *(uint8_t*)0x7fff001fed7d = t417;
    *(uint8_t*)0x7fff001fed7c = t418;
    *(uint8_t*)0x7fff001fed7b = t419;
    *(uint8_t*)0x7fff001fed7a = t420;
    *(uint8_t*)0x7fff001fed79 = t421;
    *(uint64_t*)0x7fff001fed78 = v3597;

    // 0x18057323d: imul esi, r12d
    *(bytes<0>*)<sym> = t422;

    // 0x180573241: lea r9d, [rcx + rsi]
    *(bytes<0>*)<sym> = t423;

    // 0x180573245: add r9d, 0xed837772
    *(bytes<0>*)<sym> = t424;

    // 0x18057324c: mov qword ptr [rbp - 0x148], r9
    *(uint8_t*)0x7fff001fecef = t425;
    *(uint8_t*)0x7fff001fecee = t426;
    *(uint8_t*)0x7fff001feced = t427;
    *(uint8_t*)0x7fff001fecec = t428;
    *(uint8_t*)0x7fff001feceb = t429;
    *(uint8_t*)0x7fff001fecea = t430;
    *(uint8_t*)0x7fff001fece9 = t431;
    *(uint64_t*)0x7fff001fece8 = v3652;

    // 0x18057327a: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = 0xbb;
    *(uint8_t*)0x7fff001fed56 = 0x4e;
    *(uint8_t*)0x7fff001fed55 = 0x70;
    *(uint8_t*)0x7fff001fed54 = 0xb;
    *(uint8_t*)0x7fff001fed53 = 0x6f;
    *(uint8_t*)0x7fff001fed52 = 0xf5;
    *(uint8_t*)0x7fff001fed51 = 0xc7;
    *(uint64_t*)0x7fff001fed50 = v3694;

    // 0x180573285: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = t432;
    *(uint8_t*)0x7fff001fedc6 = t433;
    *(uint8_t*)0x7fff001fedc5 = t434;
    *(uint8_t*)0x7fff001fedc4 = t435;
    *(uint8_t*)0x7fff001fedc3 = t436;
    *(uint8_t*)0x7fff001fedc2 = t437;
    *(uint8_t*)0x7fff001fedc1 = t438;
    *(uint64_t*)0x7fff001fedc0 = v3707;

    // 0x18057328d: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = t439;
    *(uint8_t*)0x7fff001fed0e = t440;
    *(uint8_t*)0x7fff001fed0d = t441;
    *(uint8_t*)0x7fff001fed0c = t442;
    *(uint8_t*)0x7fff001fed0b = t443;
    *(uint8_t*)0x7fff001fed0a = t444;
    *(uint8_t*)0x7fff001fed09 = t445;
    *(uint64_t*)0x7fff001fed08 = v3720;

    // 0x180573298: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x1;
    *(uint8_t*)0x7fff001fed5b = 0x7f;
    *(uint8_t*)0x7fff001fed5a = 0xff;
    *(uint8_t*)0x7fff001fed59 = 0xb6;
    *(uint64_t*)0x7fff001fed58 = v3733;

    // 0x1805732ad: mov qword ptr [rbp - 0x158], rcx
    *(uint8_t*)0x7fff001fecdf = t446;
    *(uint8_t*)0x7fff001fecde = t447;
    *(uint8_t*)0x7fff001fecdd = t448;
    *(uint8_t*)0x7fff001fecdc = t449;
    *(uint8_t*)0x7fff001fecdb = t450;
    *(uint8_t*)0x7fff001fecda = t451;
    *(uint8_t*)0x7fff001fecd9 = t452;
    *(uint64_t*)0x7fff001fecd8 = v3748;

    // 0x1805732bb: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v3761;

    // 0x1805732c6: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = t453;
    *(uint8_t*)0x7fff001fed86 = t454;
    *(uint8_t*)0x7fff001fed85 = t455;
    *(uint8_t*)0x7fff001fed84 = t456;
    *(uint8_t*)0x7fff001fed83 = t457;
    *(uint8_t*)0x7fff001fed82 = t458;
    *(uint8_t*)0x7fff001fed81 = t459;
    *(uint64_t*)0x7fff001fed80 = v3774;

    // 0x1805732d4: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = t460;
    *(uint8_t*)0x7fff001fed66 = t461;
    *(uint8_t*)0x7fff001fed65 = t462;
    *(uint8_t*)0x7fff001fed64 = t463;
    *(uint8_t*)0x7fff001fed63 = t464;
    *(uint8_t*)0x7fff001fed62 = t465;
    *(uint8_t*)0x7fff001fed61 = t466;
    *(uint64_t*)0x7fff001fed60 = v3787;

    // 0x1805732e2: mov qword ptr [rbp - 0xa0], rcx
    *(uint64_t*)0x7fff001fed90 = v3800;

    // 0x1805732e9: mov qword ptr [rbp - 0x160], rbx
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x7f;
    *(uint8_t*)0x7fff001fecd4 = 0xff;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x1f;
    *(uint8_t*)0x7fff001fecd1 = 0xee;
    *(uint64_t*)0x7fff001fecd0 = v2792;

    // 0x18057331d: mov qword ptr [rbp - 0x140], r9
    *(uint8_t*)0x7fff001fecf7 = t467;
    *(uint8_t*)0x7fff001fecf6 = t468;
    *(uint8_t*)0x7fff001fecf5 = t469;
    *(uint8_t*)0x7fff001fecf4 = t470;
    *(uint8_t*)0x7fff001fecf3 = t471;
    *(uint8_t*)0x7fff001fecf2 = t472;
    *(uint8_t*)0x7fff001fecf1 = t473;
    *(uint64_t*)0x7fff001fecf0 = v3846;

    // 0x18057332e: mov qword ptr [rbp - 0x138], r10
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v3877;

    // 0x180573338: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = t474;
    *(uint8_t*)0x7fff001fedbe = t475;
    *(uint8_t*)0x7fff001fedbd = t476;
    *(uint8_t*)0x7fff001fedbc = t477;
    *(uint8_t*)0x7fff001fedbb = t478;
    *(uint8_t*)0x7fff001fedba = t479;
    *(uint8_t*)0x7fff001fedb9 = t480;
    *(uint64_t*)0x7fff001fedb8 = v3892;

    // 0x18057333f: mov qword ptr [rbp - 0x150], r11
    *(uint8_t*)0x7fff001fece7 = t481;
    *(uint8_t*)0x7fff001fece6 = t482;
    *(uint8_t*)0x7fff001fece5 = t483;
    *(uint8_t*)0x7fff001fece4 = t484;
    *(uint8_t*)0x7fff001fece3 = t485;
    *(uint8_t*)0x7fff001fece2 = t486;
    *(uint8_t*)0x7fff001fece1 = t487;
    *(uint64_t*)0x7fff001fece0 = v3911;

    // 0x18057337e: cmp r11, r10
    *(bytes<0>*)<sym> = v3949;

    // 0x1805733a3: cmp r15, r11
    *(bytes<0>*)<sym> = 0x304dbce4aa6d4f63;

    // 0x1805733a6: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x1805733b7: cmp r15, r11
    *(bytes<0>*)<sym> = 0x304dbce4aa6d4f64;

    // 0x1805733cb: mov qword ptr [rbp - 0x18], r13
    *(uint64_t*)0x7fff001fee18 = v4049;

    // 0x180573423: cmp rcx, rsi
    *(bytes<0>*)<sym> = v4166;

    // 0x180573439: lea ecx, [r11 + r12]
    *(bytes<0>*)<sym> = t488;

    // 0x18057344b: mov qword ptr [rbp - 0x168], r11
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v4090;

    // 0x180573455: and edi, ebx
    *(bytes<0>*)<sym> = t489;

    // 0x180573457: and ecx, ebx
    *(bytes<0>*)<sym> = t489;

    // 0x18057346d: shr r12d, 0x12
    *(bytes<0>*)<sym> = t490;

    // 0x180573474: cmp edi, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18057347a: cmp edi, r9d
    *(bytes<0>*)<sym> = v4264;

    // 0x180573481: sub r12d, esi
    *(bytes<0>*)<sym> = t491;

    // 0x180573484: shl r12d, 0x12
    *(bytes<0>*)<sym> = t492;

    // 0x180573488: or r12d, ecx
    *(bytes<0>*)<sym> = t493;

    // 0x18057348b: mov dword ptr [r10 + rdx], r12d
    *(uint8_t*)0x7fff001fecb3 = t494;
    *(uint8_t*)0x7fff001fecb2 = t495;
    *(uint8_t*)0x7fff001fecb1 = t496;
    *(uint32_t*)0x7fff001fecb0 = v4367;

    // 0x1805734bf: mov qword ptr [rbp - 0x60], rcx
    *(uint64_t*)0x7fff001fedd0 = v4420;

    // 0x1805734dd: mov qword ptr [rbp - 0x130], rdx
    *(uint8_t*)0x7fff001fed07 = 0x6e;
    *(uint8_t*)0x7fff001fed06 = 0x99;
    *(uint8_t*)0x7fff001fed05 = 0xbe;
    *(uint8_t*)0x7fff001fed04 = 0x96;
    *(uint8_t*)0x7fff001fed03 = 0x35;
    *(uint8_t*)0x7fff001fed02 = 0xc7;
    *(uint8_t*)0x7fff001fed01 = 0x1f;
    *(uint64_t*)0x7fff001fed00 = v4464;

    // 0x1805734fb: mov qword ptr [rdx + rax], rcx
    *(uint64_t*)0x7fff001fecb0 = v4485;

    // 0x180573569: add edi, esi
    *(bytes<0>*)<sym> = t497;

    // 0x18057357f: mov qword ptr [rbp - 0x120], r9
    *(uint8_t*)0x7fff001fed17 = t498;
    *(uint8_t*)0x7fff001fed16 = t499;
    *(uint8_t*)0x7fff001fed15 = t500;
    *(uint8_t*)0x7fff001fed14 = t501;
    *(uint8_t*)0x7fff001fed13 = t502;
    *(uint8_t*)0x7fff001fed12 = t503;
    *(uint8_t*)0x7fff001fed11 = t504;
    *(uint64_t*)0x7fff001fed10 = v4644;

    // 0x180573589: mov qword ptr [rbp - 0xc0], r9
    *(uint8_t*)0x7fff001fed77 = t505;
    *(uint8_t*)0x7fff001fed76 = t506;
    *(uint8_t*)0x7fff001fed75 = t507;
    *(uint8_t*)0x7fff001fed74 = t508;
    *(uint8_t*)0x7fff001fed73 = t509;
    *(uint8_t*)0x7fff001fed72 = t510;
    *(uint8_t*)0x7fff001fed71 = t511;
    *(uint64_t*)0x7fff001fed70 = v4657;

    // 0x180573593: cmp rsi, r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x18057359d: mov qword ptr [rbp - 0x90], r8
    *(uint64_t*)0x7fff001feda0 = v4690;

    // 0x1805735b5: mov qword ptr [rsi + rdx], r8
    *(uint8_t*)0x7fff001fecb7 = t512;
    *(uint8_t*)0x7fff001fecb6 = t513;
    *(uint8_t*)0x7fff001fecb5 = t514;
    *(uint8_t*)0x7fff001fecb4 = t515;
    *(uint8_t*)0x7fff001fecb3 = t516;
    *(uint8_t*)0x7fff001fecb2 = t517;
    *(uint8_t*)0x7fff001fecb1 = t518;
    *(uint64_t*)0x7fff001fecb0 = v4707;

    // 0x1805735c4: cmp rdx, 0x20
    *(bytes<0>*)<sym> = t519;

    // 0x1805735ca: adc eax, r9d
    *(bytes<0>*)<sym> = t520;

    // 0x1805735d4: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = t521;
    *(uint8_t*)0x7fff001fed1e = t522;
    *(uint8_t*)0x7fff001fed1d = t523;
    *(uint8_t*)0x7fff001fed1c = t524;
    *(uint8_t*)0x7fff001fed1b = t525;
    *(uint8_t*)0x7fff001fed1a = t526;
    *(uint8_t*)0x7fff001fed19 = t527;
    *(uint64_t*)0x7fff001fed18 = v4763;

    // 0x1805735e5: mov qword ptr [rdx + rcx], rax
    *(uint8_t*)0x7fff001fecb7 = t521;
    *(uint8_t*)0x7fff001fecb6 = t522;
    *(uint8_t*)0x7fff001fecb5 = t523;
    *(uint8_t*)0x7fff001fecb4 = t524;
    *(uint8_t*)0x7fff001fecb3 = t525;
    *(uint8_t*)0x7fff001fecb2 = t526;
    *(uint8_t*)0x7fff001fecb1 = t527;
    *(uint64_t*)0x7fff001fecb0 = v4763;

    // 0x18057362c: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v4848;

    // 0x1805736d7: mov qword ptr [rbp - 0x88], r8
    *(uint64_t*)0x7fff001feda8 = v4972;

    // 0x180573733: cmp r13, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1805737a0: mov qword ptr [rdx + rsi], rax
    *(uint8_t*)0x7fff001fecb7 = t528;
    *(uint8_t*)0x7fff001fecb6 = t529;
    *(uint8_t*)0x7fff001fecb5 = t530;
    *(uint8_t*)0x7fff001fecb4 = t531;
    *(uint8_t*)0x7fff001fecb3 = t532;
    *(uint8_t*)0x7fff001fecb2 = t533;
    *(uint8_t*)0x7fff001fecb1 = t534;
    *(uint64_t*)0x7fff001fecb0 = v5282;

    // 0x18057382e: mov qword ptr [rcx + rax], rdx
    *(uint64_t*)0x7fff001fecb0 = v5455;

    // 0x18057384d: cmp rax, 0x10
    *(bytes<0>*)<sym> = t535;

    // 0x18057385b: mov qword ptr [rbp - 0xa0], rsi
    *(uint8_t*)0x7fff001fed97 = t536;
    *(uint8_t*)0x7fff001fed96 = t537;
    *(uint8_t*)0x7fff001fed95 = t538;
    *(uint8_t*)0x7fff001fed94 = t539;
    *(uint8_t*)0x7fff001fed93 = t540;
    *(uint8_t*)0x7fff001fed92 = t541;
    *(uint8_t*)0x7fff001fed91 = t542;
    *(uint64_t*)0x7fff001fed90 = v5515;

    // 0x180573862: adc edi, ecx
    *(bytes<0>*)<sym> = t543;

    // 0x180573899: mov qword ptr [rbp - 0x90], rsi
    *(uint8_t*)0x7fff001feda7 = t544;
    *(uint8_t*)0x7fff001feda6 = t545;
    *(uint8_t*)0x7fff001feda5 = t546;
    *(uint8_t*)0x7fff001feda4 = t547;
    *(uint8_t*)0x7fff001feda3 = t548;
    *(uint8_t*)0x7fff001feda2 = t549;
    *(uint8_t*)0x7fff001feda1 = t550;
    *(uint64_t*)0x7fff001feda0 = v5617;

    // 0x1805738a7: mov qword ptr [rbp - 0x48], r15
    *(uint64_t*)0x7fff001fede8 = v5184;

    // 0x1805738be: movups xmmword ptr [rax + r9], xmm0
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint8_t*)0x7fff001fecb8 = 0x0;
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint128_t*)0x7fff001fecb0 = 0x0;

    // 0x1805738cd: mov qword ptr [rbp - 0x38], r14
    *(uint64_t*)0x7fff001fedf8 = v4844;

    // 0x180573947: cmp rsi, 1
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x18057394e: cmp rdi, 8
    *(bytes<0>*)<sym> = 0x0;

    // 0x180573a6d: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v6235;

    // 0x180573a9d: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v6281;

    // 0x180573ad3: mov qword ptr [rbp - 0x80], r12
    *(uint64_t*)0x7fff001fedb0 = v6357;

    // 0x180573aee: mov qword ptr [rbp - 0x110], r8
    *(uint8_t*)0x7fff001fed27 = 0x6;
    *(uint8_t*)0x7fff001fed26 = 0x7f;
    *(uint8_t*)0x7fff001fed25 = 0x52;
    *(uint8_t*)0x7fff001fed24 = 0x59;
    *(uint8_t*)0x7fff001fed23 = 0xf2;
    *(uint8_t*)0x7fff001fed22 = 0xef;
    *(uint8_t*)0x7fff001fed21 = 0x5f;
    *(uint64_t*)0x7fff001fed20 = v6406;

    // 0x180573b55: mov qword ptr [rbp - 0x60], rdi
    *(uint8_t*)0x7fff001fedd7 = t551;
    *(uint8_t*)0x7fff001fedd6 = t552;
    *(uint8_t*)0x7fff001fedd5 = t553;
    *(uint8_t*)0x7fff001fedd4 = t554;
    *(uint8_t*)0x7fff001fedd3 = t555;
    *(uint8_t*)0x7fff001fedd2 = t556;
    *(uint8_t*)0x7fff001fedd1 = t557;
    *(uint64_t*)0x7fff001fedd0 = v6516;

    // 0x180573b64: mov qword ptr [rbp - 0x68], r8
    *(uint8_t*)0x7fff001fedcf = 0xe8;
    *(uint8_t*)0x7fff001fedce = 0xfc;
    *(uint8_t*)0x7fff001fedcd = 0xd;
    *(uint8_t*)0x7fff001fedcc = 0x8a;
    *(uint8_t*)0x7fff001fedcb = 0x14;
    *(uint8_t*)0x7fff001fedca = 0xc4;
    *(uint8_t*)0x7fff001fedc9 = 0x9c;
    *(uint64_t*)0x7fff001fedc8 = v6545;

    // 0x180573c03: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = 0x5b;
    *(uint8_t*)0x7fff001fed3e = 0xca;
    *(uint8_t*)0x7fff001fed3d = 0xc8;
    *(uint8_t*)0x7fff001fed3c = 0x4f;
    *(uint8_t*)0x7fff001fed3b = 0xa;
    *(uint8_t*)0x7fff001fed3a = 0xe6;
    *(uint8_t*)0x7fff001fed39 = 0xa8;
    *(uint64_t*)0x7fff001fed38 = v6720;

    // 0x180573c49: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = 0xc8;
    *(uint8_t*)0x7fff001fed36 = 0x23;
    *(uint8_t*)0x7fff001fed35 = 0x1d;
    *(uint8_t*)0x7fff001fed34 = 0x2d;
    *(uint8_t*)0x7fff001fed33 = 0xfd;
    *(uint8_t*)0x7fff001fed32 = 0x8;
    *(uint8_t*)0x7fff001fed31 = 0x64;
    *(uint64_t*)0x7fff001fed30 = v6800;

    // 0x180573c89: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = 0xe;
    *(uint8_t*)0x7fff001fed46 = 0xbd;
    *(uint8_t*)0x7fff001fed45 = 0x7a;
    *(uint8_t*)0x7fff001fed44 = 0x4;
    *(uint8_t*)0x7fff001fed43 = 0x11;
    *(uint8_t*)0x7fff001fed42 = 0x64;
    *(uint8_t*)0x7fff001fed41 = 0x2f;
    *(uint64_t*)0x7fff001fed40 = v6878;

    // 0x180573c93: mov qword ptr [rbp - 0x28], r15
    *(uint64_t*)0x7fff001fee08 = v6896;

    // 0x180573ca4: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v6919;

    // 0x180573ceb: mov qword ptr [rbp - 0x58], rdi
    *(uint8_t*)0x7fff001feddf = 0x3c;
    *(uint8_t*)0x7fff001fedde = 0xb3;
    *(uint8_t*)0x7fff001feddd = 0xec;
    *(uint8_t*)0x7fff001feddc = 0x85;
    *(uint8_t*)0x7fff001feddb = 0xfb;
    *(uint8_t*)0x7fff001fedda = 0x8;
    *(uint8_t*)0x7fff001fedd9 = 0x24;
    *(uint64_t*)0x7fff001fedd8 = v7008;

    // 0x180573cf7: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v7030;

    // 0x180573d03: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v7057;

    // 0x180573d0d: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v7075;

    // 0x180573e63: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v7458;

    // 0x180573e7d: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v7494;

    // 0x180573e8a: and edi, r9d
    *(bytes<0>*)<sym> = t558;

    // 0x180573ebc: mov qword ptr [rbp - 0x28], r12
    *(uint8_t*)0x7fff001fee0f = t559;
    *(uint8_t*)0x7fff001fee0e = t560;
    *(uint8_t*)0x7fff001fee0d = t561;
    *(uint8_t*)0x7fff001fee0c = t562;
    *(uint8_t*)0x7fff001fee0b = t563;
    *(uint8_t*)0x7fff001fee0a = t564;
    *(uint8_t*)0x7fff001fee09 = t565;
    *(uint64_t*)0x7fff001fee08 = v7570;

    // 0x180573edc: mov qword ptr [rbp - 0x18], rdi
    *(uint8_t*)0x7fff001fee1f = t566;
    *(uint8_t*)0x7fff001fee1e = t567;
    *(uint8_t*)0x7fff001fee1d = t568;
    *(uint8_t*)0x7fff001fee1c = t569;
    *(uint8_t*)0x7fff001fee1b = t570;
    *(uint8_t*)0x7fff001fee1a = t571;
    *(uint8_t*)0x7fff001fee19 = t572;
    *(uint64_t*)0x7fff001fee18 = v7512;

    // 0x180573ee7: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = t573;
    *(uint8_t*)0x7fff001fed9e = t574;
    *(uint8_t*)0x7fff001fed9d = t575;
    *(uint8_t*)0x7fff001fed9c = t576;
    *(uint8_t*)0x7fff001fed9b = t577;
    *(uint8_t*)0x7fff001fed9a = t578;
    *(uint8_t*)0x7fff001fed99 = t579;
    *(uint64_t*)0x7fff001fed98 = v7647;

    // 0x180573f2d: mov qword ptr [rbp - 0x70], rdi
    *(uint8_t*)0x7fff001fedc7 = t580;
    *(uint8_t*)0x7fff001fedc6 = t581;
    *(uint8_t*)0x7fff001fedc5 = t582;
    *(uint8_t*)0x7fff001fedc4 = t583;
    *(uint8_t*)0x7fff001fedc3 = t584;
    *(uint8_t*)0x7fff001fedc2 = t585;
    *(uint8_t*)0x7fff001fedc1 = t586;
    *(uint64_t*)0x7fff001fedc0 = v7699;

    // 0x180573fca: mov qword ptr [rbp - 0x38], r13
    *(uint8_t*)0x7fff001fedff = t587;
    *(uint8_t*)0x7fff001fedfe = t588;
    *(uint8_t*)0x7fff001fedfd = t589;
    *(uint8_t*)0x7fff001fedfc = t590;
    *(uint8_t*)0x7fff001fedfb = t591;
    *(uint8_t*)0x7fff001fedfa = t592;
    *(uint8_t*)0x7fff001fedf9 = t593;
    *(uint64_t*)0x7fff001fedf8 = v7901;

    // 0x18057408c: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = t594;
    *(uint8_t*)0x7fff001fedbe = t595;
    *(uint8_t*)0x7fff001fedbd = t596;
    *(uint8_t*)0x7fff001fedbc = t597;
    *(uint8_t*)0x7fff001fedbb = t598;
    *(uint8_t*)0x7fff001fedba = t599;
    *(uint8_t*)0x7fff001fedb9 = t600;
    *(uint64_t*)0x7fff001fedb8 = v8164;

    // 0x1805740c8: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = t601;
    *(uint8_t*)0x7fff001fedf6 = t602;
    *(uint8_t*)0x7fff001fedf5 = t603;
    *(uint8_t*)0x7fff001fedf4 = t604;
    *(uint8_t*)0x7fff001fedf3 = t605;
    *(uint8_t*)0x7fff001fedf2 = t606;
    *(uint8_t*)0x7fff001fedf1 = t607;
    *(uint64_t*)0x7fff001fedf0 = v8249;

    // 0x180574171: cmp rax, qword ptr [rbp - 0xc0]
    *(bytes<0>*)<sym> = t608;

    // 0x180574178: adc ecx, dword ptr [rbp - 0xa0]
    *(bytes<0>*)<sym> = t609;

    // 0x18057445d: mov qword ptr [rcx], r10
    *(uint8_t*)0x7fff001fee47 = t610;
    *(uint8_t*)0x7fff001fee46 = t611;
    *(uint8_t*)0x7fff001fee45 = t612;
    *(uint8_t*)0x7fff001fee44 = t613;
    *(uint8_t*)0x7fff001fee43 = t614;
    *(uint8_t*)0x7fff001fee42 = t615;
    *(uint8_t*)0x7fff001fee41 = t616;
    *(uint64_t*)0x7fff001fee40 = v9299;

    // 0x180574464: mov qword ptr [rcx + 8], rdx
    *(uint8_t*)0x7fff001fee4f = t617;
    *(uint8_t*)0x7fff001fee4e = t618;
    *(uint8_t*)0x7fff001fee4d = t619;
    *(uint8_t*)0x7fff001fee4c = t620;
    *(uint8_t*)0x7fff001fee4b = t621;
    *(uint8_t*)0x7fff001fee4a = t622;
    *(uint8_t*)0x7fff001fee49 = t623;
    *(uint64_t*)0x7fff001fee48 = v9312;

    // 0x180574468: mov qword ptr [rcx + 0x38], r15
    *(uint8_t*)0x7fff001fee7f = t624;
    *(uint8_t*)0x7fff001fee7e = t625;
    *(uint8_t*)0x7fff001fee7d = t626;
    *(uint8_t*)0x7fff001fee7c = t627;
    *(uint8_t*)0x7fff001fee7b = t628;
    *(uint8_t*)0x7fff001fee7a = t629;
    *(uint8_t*)0x7fff001fee79 = t630;
    *(uint64_t*)0x7fff001fee78 = v7884;

    // 0x18057446c: mov qword ptr [rcx + 0x78], r12
    *(uint8_t*)0x7fff001feebf = t631;
    *(uint8_t*)0x7fff001feebe = t632;
    *(uint8_t*)0x7fff001feebd = t633;
    *(uint8_t*)0x7fff001feebc = t634;
    *(uint8_t*)0x7fff001feebb = t635;
    *(uint8_t*)0x7fff001feeba = t636;
    *(uint8_t*)0x7fff001feeb9 = t637;
    *(uint64_t*)0x7fff001feeb8 = v8040;

    // 0x180574474: mov qword ptr [rcx + 0x80], rdx
    *(uint8_t*)0x7fff001feec7 = t638;
    *(uint8_t*)0x7fff001feec6 = t639;
    *(uint8_t*)0x7fff001feec5 = t640;
    *(uint8_t*)0x7fff001feec4 = t641;
    *(uint8_t*)0x7fff001feec3 = t642;
    *(uint8_t*)0x7fff001feec2 = t643;
    *(uint8_t*)0x7fff001feec1 = t644;
    *(uint64_t*)0x7fff001feec0 = v9347;

    // 0x18057447f: mov qword ptr [rcx + 0xc8], rdx
    *(uint8_t*)0x7fff001fef0f = t645;
    *(uint8_t*)0x7fff001fef0e = t646;
    *(uint8_t*)0x7fff001fef0d = t647;
    *(uint8_t*)0x7fff001fef0c = t648;
    *(uint8_t*)0x7fff001fef0b = t649;
    *(uint8_t*)0x7fff001fef0a = t650;
    *(uint8_t*)0x7fff001fef09 = t651;
    *(uint64_t*)0x7fff001fef08 = v9360;

    // 0x180574486: mov qword ptr [rcx + 0x120], rdi
    *(uint8_t*)0x7fff001fef67 = t652;
    *(uint8_t*)0x7fff001fef66 = t653;
    *(uint8_t*)0x7fff001fef65 = t654;
    *(uint8_t*)0x7fff001fef64 = t655;
    *(uint8_t*)0x7fff001fef63 = t656;
    *(uint8_t*)0x7fff001fef62 = t657;
    *(uint8_t*)0x7fff001fef61 = t658;
    *(uint64_t*)0x7fff001fef60 = v8525;

    // 0x18057448d: mov qword ptr [rcx + 0x170], r9
    *(uint8_t*)0x7fff001fefb7 = t659;
    *(uint8_t*)0x7fff001fefb6 = t660;
    *(uint8_t*)0x7fff001fefb5 = t661;
    *(uint8_t*)0x7fff001fefb4 = t662;
    *(uint8_t*)0x7fff001fefb3 = t663;
    *(uint8_t*)0x7fff001fefb2 = t664;
    *(uint8_t*)0x7fff001fefb1 = t665;
    *(uint64_t*)0x7fff001fefb0 = v9063;

    // 0x1805744a5: cmp r8b, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1805744ab: cmp dl, bl
    *(bytes<0>*)<sym> = 0x1;

    // 0x1805744e8: mov qword ptr [r12 + 0x178], rdx
    *(uint8_t*)0x7fff001fefbf = t666;
    *(uint8_t*)0x7fff001fefbe = t667;
    *(uint8_t*)0x7fff001fefbd = t668;
    *(uint8_t*)0x7fff001fefbc = t669;
    *(uint8_t*)0x7fff001fefbb = t670;
    *(uint8_t*)0x7fff001fefba = t671;
    *(uint8_t*)0x7fff001fefb9 = t672;
    *(uint64_t*)0x7fff001fefb8 = v9522;

    // 0x18057457c: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t673;
    *(uint8_t*)0x7fff001fefde = t674;
    *(uint8_t*)0x7fff001fefdd = t675;
    *(uint8_t*)0x7fff001fefdc = t676;
    *(uint8_t*)0x7fff001fefdb = t677;
    *(uint8_t*)0x7fff001fefda = t678;
    *(uint8_t*)0x7fff001fefd9 = t679;
    *(uint64_t*)0x7fff001fefd8 = v9677;

    // 0x18039c11d: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x39;
    *(uint8_t*)0x7fff001fee39 = 0xc1;
    *(uint64_t*)0x7fff001fee38 = 0x18039c122;

    // 0x18039c12a: call 0x180199558
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x39;
    *(uint8_t*)0x7fff001feff9 = 0xc1;
    *(uint64_t*)0x7fff001feff8 = 0x18039c12f;

    // 0x180199558: push r15
    *(uint8_t*)0x7fff001feff7 = t680;
    *(uint8_t*)0x7fff001feff6 = t681;
    *(uint8_t*)0x7fff001feff5 = t682;
    *(uint8_t*)0x7fff001feff4 = t683;
    *(uint8_t*)0x7fff001feff3 = t684;
    *(uint8_t*)0x7fff001feff2 = t685;
    *(uint8_t*)0x7fff001feff1 = t686;
    *(uint64_t*)0x7fff001feff0 = v9924;

    // 0x18019955a: push r14
    *(uint8_t*)0x7fff001fefef = t687;
    *(uint8_t*)0x7fff001fefee = t688;
    *(uint8_t*)0x7fff001fefed = t689;
    *(uint8_t*)0x7fff001fefec = t690;
    *(uint8_t*)0x7fff001fefeb = t691;
    *(uint8_t*)0x7fff001fefea = t692;
    *(uint8_t*)0x7fff001fefe9 = t693;
    *(uint64_t*)0x7fff001fefe8 = v9928;

    // 0x18019955c: push r13
    *(uint8_t*)0x7fff001fefe7 = t694;
    *(uint8_t*)0x7fff001fefe6 = t695;
    *(uint8_t*)0x7fff001fefe5 = t696;
    *(uint8_t*)0x7fff001fefe4 = t697;
    *(uint8_t*)0x7fff001fefe3 = t698;
    *(uint8_t*)0x7fff001fefe2 = t699;
    *(uint8_t*)0x7fff001fefe1 = t700;
    *(uint64_t*)0x7fff001fefe0 = v9948;

    // 0x18019955e: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v9938;

    // 0x180199560: push rsi
    *(uint8_t*)0x7fff001fefd7 = t701;
    *(uint8_t*)0x7fff001fefd6 = t702;
    *(uint8_t*)0x7fff001fefd5 = t703;
    *(uint8_t*)0x7fff001fefd4 = t704;
    *(uint8_t*)0x7fff001fefd3 = t705;
    *(uint8_t*)0x7fff001fefd2 = t706;
    *(uint8_t*)0x7fff001fefd1 = t707;
    *(uint64_t*)0x7fff001fefd0 = v9944;

    // 0x180199561: push rdi
    *(uint8_t*)0x7fff001fefcf = t708;
    *(uint8_t*)0x7fff001fefce = t709;
    *(uint8_t*)0x7fff001fefcd = t710;
    *(uint8_t*)0x7fff001fefcc = t711;
    *(uint8_t*)0x7fff001fefcb = t712;
    *(uint8_t*)0x7fff001fefca = t713;
    *(uint8_t*)0x7fff001fefc9 = t714;
    *(uint64_t*)0x7fff001fefc8 = v9902;

    // 0x180199562: push rbp
    *(uint8_t*)0x7fff001fefc7 = t715;
    *(uint8_t*)0x7fff001fefc6 = t716;
    *(uint8_t*)0x7fff001fefc5 = t717;
    *(uint8_t*)0x7fff001fefc4 = t718;
    *(uint8_t*)0x7fff001fefc3 = t719;
    *(uint8_t*)0x7fff001fefc2 = t720;
    *(uint8_t*)0x7fff001fefc1 = t721;
    *(uint64_t*)0x7fff001fefc0 = v9958;

    // 0x180199563: push rbx
    *(uint8_t*)0x7fff001fefbf = t722;
    *(uint8_t*)0x7fff001fefbe = t723;
    *(uint8_t*)0x7fff001fefbd = t724;
    *(uint8_t*)0x7fff001fefbc = t725;
    *(uint8_t*)0x7fff001fefbb = t726;
    *(uint8_t*)0x7fff001fefba = t727;
    *(uint8_t*)0x7fff001fefb9 = t728;
    *(uint64_t*)0x7fff001fefb8 = v9936;

    // 0x180199568: mov qword ptr [rsp + 0x30], rdx
    *(uint8_t*)0x7fff001fefb7 = t729;
    *(uint8_t*)0x7fff001fefb6 = t730;
    *(uint8_t*)0x7fff001fefb5 = t731;
    *(uint8_t*)0x7fff001fefb4 = t732;
    *(uint8_t*)0x7fff001fefb3 = t733;
    *(uint8_t*)0x7fff001fefb2 = t734;
    *(uint8_t*)0x7fff001fefb1 = t735;
    *(uint64_t*)0x7fff001fefb0 = v9918;

    // 0x18019962d: mov qword ptr [rsp + 0x20], r8
    *(uint8_t*)0x7fff001fefa7 = t736;
    *(uint8_t*)0x7fff001fefa6 = t737;
    *(uint8_t*)0x7fff001fefa5 = t738;
    *(uint8_t*)0x7fff001fefa4 = t739;
    *(uint8_t*)0x7fff001fefa3 = t740;
    *(uint8_t*)0x7fff001fefa2 = t741;
    *(uint8_t*)0x7fff001fefa1 = t742;
    *(uint64_t*)0x7fff001fefa0 = v10228;

    // 0x180199638: call rax
    *(uint8_t*)0x7fff001fef7f = 0x0;
    *(uint8_t*)0x7fff001fef7e = 0x0;
    *(uint8_t*)0x7fff001fef7d = 0x0;
    *(uint8_t*)0x7fff001fef7c = 0x1;
    *(uint8_t*)0x7fff001fef7b = 0x80;
    *(uint8_t*)0x7fff001fef7a = 0x19;
    *(uint8_t*)0x7fff001fef79 = 0x96;
    *(uint64_t*)0x7fff001fef78 = 0x18019963a;

    // 0x18000fb76: push rsi
    *(uint8_t*)0x7fff001fef77 = t701;
    *(uint8_t*)0x7fff001fef76 = t702;
    *(uint8_t*)0x7fff001fef75 = t703;
    *(uint8_t*)0x7fff001fef74 = t704;
    *(uint8_t*)0x7fff001fef73 = t705;
    *(uint8_t*)0x7fff001fef72 = t706;
    *(uint8_t*)0x7fff001fef71 = t707;
    *(uint64_t*)0x7fff001fef70 = v9944;

    // 0x18000fb77: push rdi
    *(uint8_t*)0x7fff001fef6f = t743;
    *(uint8_t*)0x7fff001fef6e = t744;
    *(uint8_t*)0x7fff001fef6d = t745;
    *(uint8_t*)0x7fff001fef6c = t746;
    *(uint8_t*)0x7fff001fef6b = t747;
    *(uint8_t*)0x7fff001fef6a = t748;
    *(uint8_t*)0x7fff001fef69 = t749;
    *(uint64_t*)0x7fff001fef68 = v10221;

    // 0x18000fb78: push rbx
    *(uint8_t*)0x7fff001fef67 = t722;
    *(uint8_t*)0x7fff001fef66 = t723;
    *(uint8_t*)0x7fff001fef65 = t724;
    *(uint8_t*)0x7fff001fef64 = t725;
    *(uint8_t*)0x7fff001fef63 = t726;
    *(uint8_t*)0x7fff001fef62 = t727;
    *(uint8_t*)0x7fff001fef61 = t728;
    *(uint64_t*)0x7fff001fef60 = v9936;

    // 0x18000fbff: test r8, rcx
    *(bytes<0>*)<sym> = t750;
```
