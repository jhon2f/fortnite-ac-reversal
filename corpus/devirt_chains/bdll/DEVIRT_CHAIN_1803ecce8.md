# Devirtualized pseudocode — chain bdll_1803ecce8

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803ecce8` |
| seed | `0x8b2dd23a1d776cbf` |
| insns_emulated | `3646` |
| expected_insns | `944` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x570831f3d3a7adc8` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 911 |
| raw mem_writes | 6628 |
| stmts after lifting | 2431 |
| constant-only writes before fold | 1287 |
| constant-only writes after fold  | 1287 |
| byte-stores coalesced | 148 |
| stmts killed by DCE | 631 |
| CSE duplicate RHS avoided | 62 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.51 |

## Final register state (meta.final_regs)

```
   rax = 0x2e1e710f0b00aed9
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x570831f3d3a7adca
```

## CSE common sub-expressions

```
    t1 = (v2809 * v2792)
    t2 = (v2831 * v2792)
    t3 = (v2833 + v2837)
    t4 = concat(extract<63:8>(v2247), 0x0)
    t5 = (v3430 ^ v3428)
    t6 = (v3434 * v3428)
    t7 = (v3445 >> 0x3c)
    t8 = (v3454 >> 0x20)
    t9 = (v3456 >> (zext<64>(extract<7:0>(v3447)) & 0x3f))
   t10 = (v3463 ^ v3441)
   t11 = (v3479 ^ v3477)
   t12 = (v3481 * v3477)
   t13 = (v3492 >> 0x3c)
   t14 = (v3501 >> 0x20)
   t15 = (v3503 >> (zext<64>(extract<7:0>(v3494)) & 0x3f))
   t16 = (v3470 * v3428)
   t17 = (v3510 ^ v3488)
   t18 = (v3521 * v3477)
   t19 = (v3534 ^ v3532)
   t20 = (v3536 * v3532)
   t21 = (v3547 >> 0x3c)
   t22 = (v3556 >> 0x20)
   t23 = (v3558 >> (zext<64>(extract<7:0>(v3549)) & 0x3f))
   t24 = (v3565 ^ v3543)
   t25 = (v3572 * v3532)
   t26 = (v3528 ^ v3517)
   t27 = (v3791 + v3773)
   t28 = (v3579 ^ v3517)
   t29 = (v3808 ^ v3801)
   t30 = concat(0x0, ((v3822 == 0) ? 0x1 : 0x0))
   t31 = (v3852 ^ v3837)
   t32 = (v3854 * v3837)
   t33 = (v3865 >> 0x3c)
   t34 = (v3876 >> 0x20)
   t35 = (v3878 >> (zext<64>(extract<7:0>(v3867)) & 0x3f))
   t36 = (v3885 ^ v3861)
   t37 = (v3892 * v3837)
   t38 = (v3899 ^ v3517)
   t39 = (v3910 ^ v3903)
   t40 = concat(0x0, ((v3924 == 0) ? 0x1 : 0x0))
   t41 = (v3919 | v3817)
   t42 = concat(0x0, ((v3951 == 1) ? 0x1 : 0x0))
   t43 = (v3957 ^ v3955)
   t44 = (v3959 * v3955)
   t45 = (v3970 >> 0x3c)
   t46 = (v3979 >> 0x20)
   t47 = (v3981 >> (zext<64>(extract<7:0>(v3972)) & 0x3f))
   t48 = (v3988 ^ v3966)
   t49 = (v3995 * v3955)
   t50 = (v4002 ^ v3517)
   t51 = concat(0x0, ((v4035 == 0) ? 0x1 : 0x0))
   t52 = concat(0x0, ((v4035 == 1) ? 0x1 : 0x0))
   t53 = zext<?>(v4275)
   t54 = (v3793 * v4276)
   t55 = (v4489 - v4439)
   t56 = (v4715 - v4733)
   t57 = (v4749 + v4741)
   t58 = (v4969 - v4803)
   t59 = (v5235 - v4803)
   t60 = (v5253 + v5245)
   t61 = (v5267 ^ v5263)
   t62 = (v5269 * v5263)
   t63 = (v5280 >> 0x3c)
   t64 = (v5289 >> 0x20)
   t65 = (v5291 >> (zext<64>(extract<7:0>(v5282)) & 0x3f))
   t66 = (v5307 ^ v5305)
   t67 = (v5309 * v5305)
   t68 = (v5320 >> 0x3c)
   t69 = (v5329 >> 0x20)
   t70 = (v5331 >> (zext<64>(extract<7:0>(v5322)) & 0x3f))
   t71 = (v5298 ^ v5276)
   t72 = (v5345 * v5263)
   t73 = (v5338 ^ v5316)
   t74 = (v5356 * v5305)
   t75 = (v5363 ^ v5352)
   t76 = (v5374 ^ v5367)
   t77 = (v5385 ^ v5383)
   t78 = (v5387 * v5383)
   t79 = (v5398 >> 0x3c)
   t80 = (v5407 >> 0x20)
   t81 = (v5409 >> (zext<64>(extract<7:0>(v5400)) & 0x3f))
   t82 = (v5416 ^ v5394)
   t83 = (v5423 * v5383)
   t84 = (v5430 ^ v5352)
   t85 = (v5441 ^ v5434)
   t86 = (v5452 ^ v5450)
   t87 = (v5454 * v5450)
   t88 = (v5465 >> 0x3c)
   t89 = (v5474 >> 0x20)
   t90 = (v5476 >> (zext<64>(extract<7:0>(v5467)) & 0x3f))
   t91 = (v5443 | v5376)
   t92 = (v5483 ^ v5461)
   t93 = (v5497 * v5450)
   t94 = (v5504 ^ v5352)
   t95 = (v5515 ^ v5508)
   t96 = (v5564 - v5556)
   t97 = (v5517 | v5490)
   t98 = concat(0x0, ((v5596 == 1) ? 0x1 : 0x0))
   t99 = (v5265 ^ v5611)
  t100 = (v5613 * v5611)
  t101 = (v5624 >> 0x3c)
  t102 = (v5633 >> 0x20)
  t103 = (v5635 >> (zext<64>(extract<7:0>(v5626)) & 0x3f))
  t104 = (v5642 ^ v5620)
  t105 = (v5649 * v5611)
  t106 = (v5656 ^ v5352)
  t107 = (v5678 - v4803)
  t108 = (v5712 + v5704)
  t109 = (v5556 + v4050)
  t110 = (v5738 + v5730)
  t111 = (v5786 + v4141)
  t112 = (v5803 - v5793)
  t113 = (v5805 + v5813)
  t114 = (v5823 * v4276)
  t115 = (v5793 + v5825)
  t116 = (v5813 - v5868)
  t117 = (v5876 + v5853)
  t118 = (v5815 - v5890)
  t119 = (v5906 - v5801)
  t120 = concat(extract<63:8>(v5801), 0x1)
  t121 = concat(extract<63:8>(v5801), 0x57)
  t122 = (v5954 + v5916)
  t123 = zext<?>(v6012)
  t124 = zext<?>(v6015)
  t125 = zext<?>(v6023)
  t126 = zext<?>(v6026)
  t127 = zext<?>(v6034)
  t128 = zext<?>(v6043)
  t129 = zext<?>(v6046)
  t130 = zext<?>(v6054)
  t131 = zext<?>(v6063)
  t132 = zext<?>(v6066)
  t133 = zext<?>(v6075)
  t134 = (v6083 >> 0x16)
  t135 = zext<?>(v6092)
  t136 = zext<?>(v6095)
  t137 = (v6103 >> 0x15)
  t138 = zext<?>(v6112)
  t139 = concat(0x0, (((~(v6129) & ~(v6133)) == 1) ? 0x1 : 0x0))
  t140 = zext<?>(v6183)
  t141 = zext<?>(v6209)
  t142 = zext<?>(v6218)
  t143 = (v6219 << 0x16)
  t144 = (v6076 | v6229)
  t145 = zext<?>(v6243)
  t146 = zext<?>(v6251)
  t147 = (v6259 >> 0x2c)
  t148 = (v5916 >> 0x2b)
  t149 = zext<?>(v6275)
  t150 = zext<?>(v6283)
  t151 = zext<?>(v6292)
  t152 = concat(0x0, ((v6313 == 1) ? 0x1 : 0x0))
  t153 = zext<?>(v6317)
  t154 = concat(0x0, (((~(v6334) & ~(v6338)) == 1) ? 0x1 : 0x0))
  t155 = zext<?>(v6342)
  t156 = zext<?>(v6350)
  t157 = zext<?>(v6367)
  t158 = zext<?>(v6393)
  t159 = (v6402 & v6236)
  t160 = zext<?>(v6411)
  t161 = (v6412 << 0x2c)
  t162 = (v6404 | v6420)
  t163 = (v5876 + v6427)
  t164 = (v6506 + v6498)
  t165 = (v6528 - v6530)
  t166 = (v6542 + v6530)
  t167 = (v6530 - v6554)
  t168 = (v6566 * v6556)
  t169 = (v6568 + v6554)
  t170 = -(v6572)
  t171 = (v6556 - v6590)
  t172 = (v6608 - v6572)
  t173 = (v6655 + v6647)
  t174 = (v6715 * v6717)
  t175 = (v6723 * v6719)
  t176 = (v6729 * v6719)
  t177 = (v6735 * v6717)
  t178 = (v6737 + v6731)
  t179 = (v6725 + v6717)
  t180 = (v6777 - v6717)
  t181 = (v6779 + v6427)
  t182 = (v6857 - v6859)
  t183 = (v6869 + v6859)
  t184 = concat(extract<63:8>(v6707), 0x1)
  t185 = (v6986 | v3824)
  t186 = (v6995 | v6988)
  t187 = (v7031 * v6564)
  t188 = (v7037 + v7033)
  t189 = (v7103 + v7095)
  t190 = (v7125 + v7117)
  t191 = (v7149 + v7141)
  t192 = (v7317 - v7315)
  t193 = (v7327 + v7319)
  t194 = (v7349 - v7341)
  t195 = (v7363 - v7341)
  t196 = (v7383 + v7381)
  t197 = (v7397 - v7341)
  t198 = (v7425 + v7423)
  t199 = (v7341 + v4050)
  t200 = (v7459 + v7451)
  t201 = (v7492 * v4276)
  t202 = (v7506 + v7498)
  t203 = (v7494 + v3356)
  t204 = (v7568 + v7560)
  t205 = (v7570 + v5765)
  t206 = (v7630 * v7764)
  t207 = (v7770 >> 0x20)
  t208 = (v7779 >> 0x3c)
  t209 = (v7772 >> (zext<64>(extract<7:0>(v7781)) & 0x3f))
  t210 = (v7788 ^ v7766)
  t211 = (v7795 * v7764)
  t212 = (v7802 ^ v7760)
  t213 = (v7824 * v7806)
  t214 = -(v7826)
  t215 = (v7842 * v7806)
  t216 = -(v7844)
  t217 = (v7860 * v7806)
  t218 = -(v7862)
  t219 = (v7878 * v7806)
  t220 = (v7884 ^ v7760)
  t221 = (v7886 ^ v7880)
  t222 = (v7900 * v7806)
  t223 = (v7906 - v7902)
  t224 = extract<63:56>(v2059)
  t225 = extract<55:48>(v2059)
  t226 = extract<47:40>(v2059)
  t227 = extract<39:32>(v2059)
  t228 = extract<31:24>(v2059)
  t229 = extract<23:16>(v2059)
  t230 = extract<15:8>(v2059)
  t231 = extract<63:56>(v2050)
  t232 = extract<55:48>(v2050)
  t233 = extract<47:40>(v2050)
  t234 = extract<39:32>(v2050)
  t235 = extract<31:24>(v2050)
  t236 = extract<23:16>(v2050)
  t237 = extract<15:8>(v2050)
  t238 = extract<63:56>(v2056)
  t239 = extract<55:48>(v2056)
  t240 = extract<47:40>(v2056)
  t241 = extract<39:32>(v2056)
  t242 = extract<31:24>(v2056)
  t243 = extract<23:16>(v2056)
  t244 = extract<15:8>(v2056)
  t245 = extract<63:56>(v2048)
  t246 = extract<55:48>(v2048)
  t247 = extract<47:40>(v2048)
  t248 = extract<39:32>(v2048)
  t249 = extract<31:24>(v2048)
  t250 = extract<23:16>(v2048)
  t251 = extract<15:8>(v2048)
  t252 = extract<63:56>(v2049)
  t253 = extract<55:48>(v2049)
  t254 = extract<47:40>(v2049)
  t255 = extract<39:32>(v2049)
  t256 = extract<31:24>(v2049)
  t257 = extract<23:16>(v2049)
  t258 = extract<15:8>(v2049)
  t259 = extract<63:56>(v2055)
  t260 = extract<55:48>(v2055)
  t261 = extract<47:40>(v2055)
  t262 = extract<39:32>(v2055)
  t263 = extract<31:24>(v2055)
  t264 = extract<23:16>(v2055)
  t265 = extract<15:8>(v2055)
  t266 = extract<63:56>(v2054)
  t267 = extract<55:48>(v2054)
  t268 = extract<47:40>(v2054)
  t269 = extract<39:32>(v2054)
  t270 = extract<31:24>(v2054)
  t271 = extract<23:16>(v2054)
  t272 = extract<15:8>(v2054)
  t273 = extract<63:56>(v2051)
  t274 = extract<55:48>(v2051)
  t275 = extract<47:40>(v2051)
  t276 = extract<39:32>(v2051)
  t277 = extract<31:24>(v2051)
  t278 = extract<23:16>(v2051)
  t279 = extract<15:8>(v2051)
  t280 = extract<63:56>(v2247)
  t281 = extract<55:48>(v2247)
  t282 = extract<47:40>(v2247)
  t283 = extract<39:32>(v2247)
  t284 = extract<31:24>(v2247)
  t285 = extract<23:16>(v2247)
  t286 = extract<15:8>(v2247)
  t287 = extract<63:56>(v2058)
  t288 = extract<55:48>(v2058)
  t289 = extract<47:40>(v2058)
  t290 = extract<39:32>(v2058)
  t291 = extract<31:24>(v2058)
  t292 = extract<23:16>(v2058)
  t293 = extract<15:8>(v2058)
  t294 = extract<63:56>(v2053)
  t295 = extract<55:48>(v2053)
  t296 = extract<47:40>(v2053)
  t297 = extract<39:32>(v2053)
  t298 = extract<31:24>(v2053)
  t299 = extract<23:16>(v2053)
  t300 = extract<15:8>(v2053)
  t301 = extract<63:56>(v2057)
  t302 = extract<55:48>(v2057)
  t303 = extract<47:40>(v2057)
  t304 = extract<39:32>(v2057)
  t305 = extract<31:24>(v2057)
  t306 = extract<23:16>(v2057)
  t307 = extract<15:8>(v2057)
  t308 = extract<63:56>(v2792)
  t309 = extract<55:48>(v2792)
  t310 = extract<47:40>(v2792)
  t311 = extract<39:32>(v2792)
  t312 = extract<31:24>(v2792)
  t313 = extract<23:16>(v2792)
  t314 = extract<15:8>(v2792)
  t315 = extract<63:56>(v2816)
  t316 = extract<55:48>(v2816)
  t317 = extract<47:40>(v2816)
  t318 = extract<39:32>(v2816)
  t319 = extract<31:24>(v2816)
  t320 = extract<23:16>(v2816)
  t321 = extract<15:8>(v2816)
  t322 = extract<63:56>(v2914)
  t323 = extract<55:48>(v2914)
  t324 = extract<47:40>(v2914)
  t325 = extract<39:32>(v2914)
  t326 = extract<31:24>(v2914)
  t327 = extract<23:16>(v2914)
  t328 = extract<15:8>(v2914)
  t329 = extract<63:56>(v3773)
  t330 = extract<55:48>(v3773)
  t331 = extract<47:40>(v3773)
  t332 = extract<39:32>(v3773)
  t333 = extract<31:24>(v3773)
  t334 = extract<23:16>(v3773)
  t335 = extract<15:8>(v3773)
  t336 = extract<63:56>(v3432)
  t337 = extract<55:48>(v3432)
  t338 = extract<47:40>(v3432)
  t339 = extract<39:32>(v3432)
  t340 = extract<31:24>(v3432)
  t341 = extract<23:16>(v3432)
  t342 = extract<15:8>(v3432)
  t343 = (v4006 - v4013)
  t344 = extract<63:56>(v4063)
  t345 = extract<55:48>(v4063)
  t346 = extract<47:40>(v4063)
  t347 = extract<39:32>(v4063)
  t348 = extract<31:24>(v4063)
  t349 = extract<23:16>(v4063)
  t350 = extract<15:8>(v4063)
  t351 = extract<63:56>(v4076)
  t352 = extract<55:48>(v4076)
  t353 = extract<47:40>(v4076)
  t354 = extract<39:32>(v4076)
  t355 = extract<31:24>(v4076)
  t356 = extract<23:16>(v4076)
  t357 = extract<15:8>(v4076)
  t358 = extract<63:56>(v4089)
  t359 = extract<55:48>(v4089)
  t360 = extract<47:40>(v4089)
  t361 = extract<39:32>(v4089)
  t362 = extract<31:24>(v4089)
  t363 = extract<23:16>(v4089)
  t364 = extract<15:8>(v4089)
  t365 = extract<63:56>(v4102)
  t366 = extract<55:48>(v4102)
  t367 = extract<47:40>(v4102)
  t368 = extract<39:32>(v4102)
  t369 = extract<31:24>(v4102)
  t370 = extract<23:16>(v4102)
  t371 = extract<15:8>(v4102)
  t372 = extract<63:56>(v4115)
  t373 = extract<55:48>(v4115)
  t374 = extract<47:40>(v4115)
  t375 = extract<39:32>(v4115)
  t376 = extract<31:24>(v4115)
  t377 = extract<23:16>(v4115)
  t378 = extract<15:8>(v4115)
  t379 = extract<63:56>(v4141)
  t380 = extract<55:48>(v4141)
  t381 = extract<47:40>(v4141)
  t382 = extract<39:32>(v4141)
  t383 = extract<31:24>(v4141)
  t384 = extract<23:16>(v4141)
  t385 = extract<15:8>(v4141)
  t386 = extract<63:56>(v4154)
  t387 = extract<55:48>(v4154)
  t388 = extract<47:40>(v4154)
  t389 = extract<39:32>(v4154)
  t390 = extract<31:24>(v4154)
  t391 = extract<23:16>(v4154)
  t392 = extract<15:8>(v4154)
  t393 = extract<63:56>(v4169)
  t394 = extract<55:48>(v4169)
  t395 = extract<47:40>(v4169)
  t396 = extract<39:32>(v4169)
  t397 = extract<31:24>(v4169)
  t398 = extract<23:16>(v4169)
  t399 = extract<15:8>(v4169)
  t400 = extract<63:56>(v4256)
  t401 = extract<55:48>(v4256)
  t402 = extract<47:40>(v4256)
  t403 = extract<39:32>(v4256)
  t404 = extract<31:24>(v4256)
  t405 = extract<23:16>(v4256)
  t406 = extract<15:8>(v4256)
  t407 = (extract<31:0>(v4273) & extract<31:0>(v3953))
  t408 = extract<63:56>(v4276)
  t409 = extract<55:48>(v4276)
  t410 = extract<47:40>(v4276)
  t411 = extract<39:32>(v4276)
  t412 = extract<31:24>(v4275)
  t413 = extract<23:16>(v4275)
  t414 = extract<15:8>(v4275)
  t415 = extract<63:56>(v4578)
  t416 = extract<55:48>(v4578)
  t417 = extract<47:40>(v4578)
  t418 = extract<39:32>(v4578)
  t419 = extract<31:24>(v4578)
  t420 = extract<23:16>(v4578)
  t421 = extract<15:8>(v4578)
  t422 = extract<63:56>(v5020)
  t423 = extract<55:48>(v5020)
  t424 = extract<47:40>(v5020)
  t425 = extract<39:32>(v5020)
  t426 = extract<31:24>(v5020)
  t427 = extract<23:16>(v5020)
  t428 = extract<15:8>(v5020)
  t429 = extract<63:56>(v5088)
  t430 = extract<55:48>(v5088)
  t431 = extract<47:40>(v5088)
  t432 = extract<39:32>(v5088)
  t433 = extract<31:24>(v5088)
  t434 = extract<23:16>(v5088)
  t435 = extract<15:8>(v5088)
  t436 = extract<63:56>(v5105)
  t437 = extract<55:48>(v5105)
  t438 = extract<47:40>(v5105)
  t439 = extract<39:32>(v5105)
  t440 = extract<31:24>(v5105)
  t441 = extract<23:16>(v5105)
  t442 = extract<15:8>(v5105)
  t443 = extract<63:56>(v5660)
  t444 = extract<55:48>(v5660)
  t445 = extract<47:40>(v5660)
  t446 = extract<39:32>(v5660)
  t447 = extract<31:24>(v5660)
  t448 = extract<23:16>(v5660)
  t449 = extract<15:8>(v5660)
  t450 = extract<63:56>(v5765)
  t451 = extract<55:48>(v5765)
  t452 = extract<47:40>(v5765)
  t453 = extract<39:32>(v5765)
  t454 = extract<31:24>(v5765)
  t455 = extract<23:16>(v5765)
  t456 = extract<15:8>(v5765)
  t457 = extract<63:56>(v5958)
  t458 = extract<55:48>(v5958)
  t459 = extract<47:40>(v5958)
  t460 = extract<39:32>(v5958)
  t461 = extract<31:24>(v5958)
  t462 = extract<23:16>(v5958)
  t463 = extract<15:8>(v5958)
  t464 = extract<31:0>(v5916)
  t465 = (v6012 & 0x3fffff)
  t466 = (v6023 & 0xb38e)
  t467 = (v6026 + v6026)
  t468 = extract<31:0>((0x20b38e + v5916))
  t469 = (v6043 & 0x3fffff)
  t470 = -(v6034)
  t471 = extract<31:0>((v5916 + v6055))
  t472 = (v6063 + 0x20b38e)
  t473 = (v6066 & 0x3fffff)
  t474 = extract<31:0>(v6085)
  t475 = (v6092 & 0x3fffff)
  t476 = (extract<31:0>(v6105) & 0x3c394f)
  t477 = (v6075 - v6046)
  t478 = (v6046 - v6015)
  t479 = extract<63:56>(v6147)
  t480 = extract<55:48>(v6147)
  t481 = extract<47:40>(v6147)
  t482 = extract<39:32>(v6147)
  t483 = extract<31:24>(v6147)
  t484 = extract<23:16>(v6147)
  t485 = extract<15:8>(v6147)
  t486 = ((extract<31:0>(v6085) + 0x3e1ca7) + zext<?>(v6139))
  t487 = (v6183 - v6112)
  t488 = (v6209 - extract<31:0>(v6135))
  t489 = (v6218 & 0x3fffff)
  t490 = (v6183 & 0x3fffff)
  t491 = (extract<31:0>(v6268) & 0x2873f)
  t492 = (v6112 + extract<31:0>(v6135))
  t493 = -(v6283)
  t494 = (v6292 & 0x3fffff)
  t495 = (extract<31:0>(v6315) & extract<31:0>(v6135))
  t496 = (v6243 - v6251)
  t497 = (extract<31:0>(v6340) | v6317)
  t498 = (v6342 + v6275)
  t499 = (v6251 - v6095)
  t500 = (extract<31:0>(v6261) + zext<?>(v6361))
  t501 = (v6367 - v6350)
  t502 = (v6393 + 0x9439f)
  t503 = extract<63:56>(v6903)
  t504 = extract<55:48>(v6903)
  t505 = extract<47:40>(v6903)
  t506 = extract<39:32>(v6903)
  t507 = extract<31:24>(v6903)
  t508 = extract<23:16>(v6903)
  t509 = extract<15:8>(v6903)
  t510 = extract<63:56>(v6916)
  t511 = extract<55:48>(v6916)
  t512 = extract<47:40>(v6916)
  t513 = extract<39:32>(v6916)
  t514 = extract<31:24>(v6916)
  t515 = extract<23:16>(v6916)
  t516 = extract<15:8>(v6916)
  t517 = extract<63:56>(v6520)
  t518 = extract<55:48>(v6520)
  t519 = extract<47:40>(v6520)
  t520 = extract<39:32>(v6520)
  t521 = extract<31:24>(v6520)
  t522 = extract<23:16>(v6520)
  t523 = extract<15:8>(v6520)
  t524 = extract<63:56>(v6707)
  t525 = extract<55:48>(v6707)
  t526 = extract<47:40>(v6707)
  t527 = extract<39:32>(v6707)
  t528 = extract<31:24>(v6707)
  t529 = extract<23:16>(v6707)
  t530 = extract<15:8>(v6707)
  t531 = extract<63:56>(v6849)
  t532 = extract<55:48>(v6849)
  t533 = extract<47:40>(v6849)
  t534 = extract<39:32>(v6849)
  t535 = extract<31:24>(v6849)
  t536 = extract<23:16>(v6849)
  t537 = extract<15:8>(v6849)
  t538 = extract<63:56>(v6546)
  t539 = extract<55:48>(v6546)
  t540 = extract<47:40>(v6546)
  t541 = extract<39:32>(v6546)
  t542 = extract<31:24>(v6546)
  t543 = extract<23:16>(v6546)
  t544 = extract<15:8>(v6546)
  t545 = extract<63:56>(v6873)
  t546 = extract<55:48>(v6873)
  t547 = extract<47:40>(v6873)
  t548 = extract<39:32>(v6873)
  t549 = extract<31:24>(v6873)
  t550 = extract<23:16>(v6873)
  t551 = extract<15:8>(v6873)
  t552 = extract<63:56>(v7473)
  t553 = extract<55:48>(v7473)
  t554 = extract<47:40>(v7473)
  t555 = extract<39:32>(v7473)
  t556 = extract<31:24>(v7473)
  t557 = extract<23:16>(v7473)
  t558 = extract<15:8>(v7473)
  t559 = extract<63:56>(v7636)
  t560 = extract<55:48>(v7636)
  t561 = extract<47:40>(v7636)
  t562 = extract<39:32>(v7636)
  t563 = extract<31:24>(v7636)
  t564 = extract<23:16>(v7636)
  t565 = extract<15:8>(v7636)
  t566 = extract<63:56>(v7640)
  t567 = extract<55:48>(v7640)
  t568 = extract<47:40>(v7640)
  t569 = extract<39:32>(v7640)
  t570 = extract<31:24>(v7640)
  t571 = extract<23:16>(v7640)
  t572 = extract<15:8>(v7640)
  t573 = extract<63:56>(v7656)
  t574 = extract<55:48>(v7656)
  t575 = extract<47:40>(v7656)
  t576 = extract<39:32>(v7656)
  t577 = extract<31:24>(v7656)
  t578 = extract<23:16>(v7656)
  t579 = extract<15:8>(v7656)
  t580 = extract<63:56>(v7614)
  t581 = extract<55:48>(v7614)
  t582 = extract<47:40>(v7614)
  t583 = extract<39:32>(v7614)
  t584 = extract<31:24>(v7614)
  t585 = extract<23:16>(v7614)
  t586 = extract<15:8>(v7614)
  t587 = extract<63:56>(v7648)
  t588 = extract<55:48>(v7648)
  t589 = extract<47:40>(v7648)
  t590 = extract<39:32>(v7648)
  t591 = extract<31:24>(v7648)
  t592 = extract<23:16>(v7648)
  t593 = extract<15:8>(v7648)
  t594 = extract<7:0>(v7902)
  t595 = (0x2 * extract<7:0>(v7902))
  t596 = (0x3 * extract<7:0>(v7902))
  t597 = (0x4 * extract<7:0>(v7902))
  t598 = (0x5 * extract<7:0>(v7902))
  t599 = (0x6 * extract<7:0>(v7902))
  t600 = (0x7 * extract<7:0>(v7902))
  t601 = (0x8 * extract<7:0>(v7902))
  t602 = (0x9 * extract<7:0>(v7902))
  t603 = (0xa * extract<7:0>(v7902))
  t604 = (0xb * extract<7:0>(v7902))
  t605 = (0xc * extract<7:0>(v7902))
  t606 = (0xd * extract<7:0>(v7902))
  t607 = (0xe * extract<7:0>(v7902))
  t608 = (0xf * extract<7:0>(v7902))
  t609 = (0x10 * extract<7:0>(v7902))
  t610 = (0x11 * extract<7:0>(v7902))
  t611 = (0x12 * extract<7:0>(v7902))
  t612 = (0x13 * extract<7:0>(v7902))
  t613 = (0x14 * extract<7:0>(v7902))
  t614 = (0x15 * extract<7:0>(v7902))
  t615 = (0x16 * extract<7:0>(v7902))
  t616 = (0x17 * extract<7:0>(v7902))
  t617 = (0x18 * extract<7:0>(v7902))
  t618 = (0x19 * extract<7:0>(v7902))
  t619 = (0x1a * extract<7:0>(v7902))
  t620 = (0x1b * extract<7:0>(v7902))
  t621 = (0x1c * extract<7:0>(v7902))
  t622 = (0x1d * extract<7:0>(v7902))
  t623 = (0x1e * extract<7:0>(v7902))
  t624 = (0x1f * extract<7:0>(v7902))
  t625 = (0x20 * extract<7:0>(v7902))
  t626 = (0x21 * extract<7:0>(v7902))
  t627 = (0x22 * extract<7:0>(v7902))
  t628 = (0x23 * extract<7:0>(v7902))
  t629 = (0x24 * extract<7:0>(v7902))
  t630 = (0x25 * extract<7:0>(v7902))
  t631 = (0x26 * extract<7:0>(v7902))
  t632 = (0x27 * extract<7:0>(v7902))
  t633 = (0x28 * extract<7:0>(v7902))
  t634 = (0x29 * extract<7:0>(v7902))
  t635 = (0x2a * extract<7:0>(v7902))
  t636 = (0x2b * extract<7:0>(v7902))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x180151dc2: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180902179: mov rbp, rsp
    rbp = v2770;

    // 0x180902183: mov rcx, qword ptr [r12 + 0xa0]
    rcx = v2055;

    // 0x180902192: mov rdx, qword ptr [r12 + 0x198]
    rdx = v2731;

    // 0x1809021a7: imul rax, rcx
    rax = t1;

    // 0x1809021b9: imul rax, rcx
    rax = t2;

    // 0x1809021c4: add rax, r9
    rax = t3;

    // 0x1809021d4: seta bl
    rbx = t4;

    // 0x18090220b: imul rcx, rax
    rcx = v2839;

    // 0x180902239: mov rax, qword ptr [r12 + 0xc0]
    rax = v2398;

    // 0x180902241: mov rsi, rax
    rsi = v2962;

    // 0x18090234b: mov r13, rdi
    r13 = v3259;

    // 0x18090235e: mov r8, rsi
    r8 = v2966;

    // 0x1809023b6: mov rdi, qword ptr [r12 + 0x50]
    rdi = v2234;

    // 0x1809023d5: mov r10, rcx
    r10 = v3387;

    // 0x1809023db: mov r9, r8
    r9 = v3397;

    // 0x1809023e8: mov rcx, qword ptr [r12 + 8]
    rcx = v2059;

    // 0x1809023f7: mov r8, rcx
    r8 = v3426;

    // 0x1809023fa: mov rsi, rcx
    rsi = v3426;

    // 0x1809023fd: xor r8, rax
    r8 = t5;

    // 0x180902400: imul r8, rax
    r8 = t6;

    // 0x180902404: mov rcx, r8
    rcx = v3441;

    // 0x180902407: shr rcx, 0x3c
    rcx = t7;

    // 0x18090240b: mov rdi, r8
    rdi = v3441;

    // 0x18090240e: shr rdi, 0x20
    rdi = t8;

    // 0x180902412: shr rdi, cl
    rdi = t9;

    // 0x180902415: xor rdi, r8
    rdi = t10;

    // 0x180902422: mov r14, rsi
    r14 = v3432;

    // 0x180902425: xor r14, r8
    r14 = t11;

    // 0x180902428: imul r14, r8
    r14 = t12;

    // 0x18090242c: mov rcx, r14
    rcx = v3488;

    // 0x18090242f: shr rcx, 0x3c
    rcx = t13;

    // 0x180902433: mov r15, r14
    r15 = v3488;

    // 0x180902436: shr r15, 0x20
    r15 = t14;

    // 0x18090243a: shr r15, cl
    r15 = t15;

    // 0x18090243d: imul rdi, rax
    rdi = t16;

    // 0x180902441: xor r15, r14
    r15 = t17;

    // 0x180902444: imul r15, r8
    r15 = t18;

    // 0x180902452: mov r8, rsi
    r8 = v3432;

    // 0x180902455: xor r8, rax
    r8 = t19;

    // 0x180902458: imul r8, rax
    r8 = t20;

    // 0x18090245c: mov rcx, r8
    rcx = v3543;

    // 0x18090245f: shr rcx, 0x3c
    rcx = t21;

    // 0x180902463: mov r14, r8
    r14 = v3543;

    // 0x180902466: shr r14, 0x20
    r14 = t22;

    // 0x18090246a: shr r14, cl
    r14 = t23;

    // 0x18090246d: xor r14, r8
    r14 = t24;

    // 0x180902470: imul r14, rax
    r14 = t25;

    // 0x180902478: mov rax, qword ptr [rbp - 0x18]
    rax = v2993;

    // 0x180902484: mov rax, qword ptr [rbp - 0x28]
    rax = v3031;

    // 0x180902490: mov rax, qword ptr [rbp - 0x20]
    rax = v3069;

    // 0x18090249c: mov rax, qword ptr [rbp - 0x10]
    rax = v3107;

    // 0x1809024a8: mov rax, qword ptr [rbp - 0x40]
    rax = v3145;

    // 0x1809024b4: mov rax, qword ptr [rbp - 0x30]
    rax = v3183;

    // 0x1809024c0: mov rax, qword ptr [rbp - 0x38]
    rax = v3221;

    // 0x1809024f8: xor r15, rdi
    r15 = t26;

    // 0x18090250c: add r10, r15
    r10 = t27;

    // 0x18090250f: xor r14, rdi
    r14 = t28;

    // 0x18090251e: xor r8, r14
    r8 = t29;

    // 0x180902521: setne al
    rax = t30;

    // 0x180902535: mov r9, rsi
    r9 = v3432;

    // 0x18090253c: mov r15, rsi
    r15 = v3432;

    // 0x18090253f: xor r15, r14
    r15 = t31;

    // 0x180902542: imul r15, r14
    r15 = t32;

    // 0x180902546: mov rcx, r15
    rcx = v3861;

    // 0x180902549: shr rcx, 0x3c
    rcx = t33;

    // 0x18090254d: mov rax, r12
    rax = v2673;

    // 0x180902550: mov r12, r15
    r12 = v3861;

    // 0x180902553: shr r12, 0x20
    r12 = t34;

    // 0x180902557: shr r12, cl
    r12 = t35;

    // 0x18090255a: xor r12, r15
    r12 = t36;

    // 0x18090255d: imul r12, r14
    r12 = t37;

    // 0x180902561: xor r12, rdi
    r12 = t38;

    // 0x180902570: xor rcx, r12
    rcx = t39;

    // 0x180902573: setne sil
    rsi = t40;

    // 0x180902581: or rcx, r8
    rcx = t41;

    // 0x180902584: sete r13b
    r13 = t42;

    // 0x180902592: mov r14, r9
    r14 = v3839;

    // 0x180902595: xor r14, r8
    r14 = t43;

    // 0x180902598: imul r14, r8
    r14 = t44;

    // 0x18090259c: mov rcx, r14
    rcx = v3966;

    // 0x18090259f: shr rcx, 0x3c
    rcx = t45;

    // 0x1809025a3: mov r15, r14
    r15 = v3966;

    // 0x1809025a6: shr r15, 0x20
    r15 = t46;

    // 0x1809025aa: shr r15, cl
    r15 = t47;

    // 0x1809025ad: xor r15, r14
    r15 = t48;

    // 0x1809025b0: imul r15, r8
    r15 = t49;

    // 0x1809025b4: xor r15, rdi
    r15 = t50;

    // 0x1809025d8: mov rcx, qword ptr [rax]
    rcx = v2710;

    // 0x1809025e2: mov rcx, qword ptr [rax + 0x38]
    rcx = v2050;

    // 0x1809025ed: mov rcx, qword ptr [rax + 0x78]
    rcx = v2048;

    // 0x1809025f8: mov rcx, qword ptr [rax + 0x80]
    rcx = v2049;

    // 0x180902606: mov rdi, qword ptr [rax + 0xb8]
    rdi = v2054;

    // 0x180902614: mov rcx, qword ptr [rax + 0xf0]
    rcx = v2247;

    // 0x18090262d: mov rcx, qword ptr [rax + 0x120]
    rcx = v2058;

    // 0x180902638: mov rcx, qword ptr [rax + 0x138]
    rcx = v2053;

    // 0x180902646: mov rsi, qword ptr [rax + 0x170]
    rsi = v2411;

    // 0x18090264d: mov rax, qword ptr [rax + 0x178]
    rax = v2057;

    // 0x180902658: mov rax, qword ptr [rbp - 0x48]
    rax = v2816;

    // 0x18090265c: mov rcx, qword ptr [rbp - 0x58]
    rcx = v2914;

    // 0x18090266b: setne r8b
    r8 = t51;

    // 0x180902676: sete r14b
    r14 = t52;

    // 0x18090267a: mov r15, r14
    r15 = v4212;

    // 0x180902687: mov r14, rsi
    r14 = v4167;

    // 0x18090268a: xor r14, r8
    r14 = v4216;

    // 0x180902691: mov rcx, r14
    rcx = v4227;

    // 0x180902698: mov r11, r14
    r11 = v4227;

    // 0x1809026a2: mov rax, qword ptr [rbp - 0xd0]
    rax = v2792;

    // 0x1809026b0: mov rcx, qword ptr [rbp - 0x18]
    rcx = v3596;

    // 0x1809026b8: mov rax, r15
    rax = v4214;

    // 0x1809026bb: and eax, r13d
    rax = t53;

    // 0x1809026d3: mov r14, rsi
    r14 = v4167;

    // 0x1809026d6: xor r14, r9
    r14 = v4305;

    // 0x1809026dd: mov rcx, r14
    rcx = v4316;

    // 0x1809026e4: mov r8, r14
    r8 = v4316;

    // 0x1809026eb: shr r8, cl
    r8 = v4331;

    // 0x180902702: mov r14, rsi
    r14 = v4167;

    // 0x180902705: xor r14, r9
    r14 = v4363;

    // 0x18090270c: mov rcx, r14
    rcx = v4374;

    // 0x180902713: mov r15, r14
    r15 = v4374;

    // 0x180902741: imul r10, rax
    r10 = t54;

    // 0x18090276b: sub r9, r10
    r9 = t55;

    // 0x18090278a: mov r15, rsi
    r15 = v4167;

    // 0x18090278d: xor r15, r14
    r15 = v4523;

    // 0x180902794: mov rcx, r15
    rcx = v4534;

    // 0x18090279b: mov r12, r15
    r12 = v4534;

    // 0x1809027a5: mov rcx, qword ptr [rbp - 0x28]
    rcx = v3613;

    // 0x1809027ad: mov rcx, qword ptr [rbp - 0x20]
    rcx = v3630;

    // 0x1809027b1: mov rdi, qword ptr [rbp - 0x88]
    rdi = v4154;

    // 0x1809027ec: mov r8, rax
    r8 = v4644;

    // 0x1809027fd: mov rdi, rsi
    rdi = v4167;

    // 0x180902800: xor rdi, rdx
    rdi = v4664;

    // 0x180902807: mov rcx, rdi
    rcx = v4675;

    // 0x18090280e: mov rax, rdi
    rax = v4675;

    // 0x180902829: add r9, r10
    r9 = v4439;

    // 0x18090282c: sub rax, r9
    rax = t56;

    // 0x180902839: add r13, rax
    r13 = t57;

    // 0x180902846: mov rdi, rsi
    rdi = v4167;

    // 0x180902849: xor rdi, rdx
    rdi = v4759;

    // 0x180902850: mov rcx, rdi
    rcx = v4770;

    // 0x180902857: mov rax, rdi
    rax = v4770;

    // 0x180902865: add r13, r9
    r13 = v4733;

    // 0x180902879: mov r8, rsi
    r8 = v4167;

    // 0x18090287c: xor r8, rdi
    r8 = v4822;

    // 0x180902883: mov rcx, r8
    rcx = v4833;

    // 0x18090288a: mov rdx, r8
    rdx = v4833;

    // 0x1809028a8: mov r8, rsi
    r8 = v4167;

    // 0x1809028ab: xor r8, rdi
    r8 = v4880;

    // 0x1809028b2: mov rcx, r8
    rcx = v4891;

    // 0x1809028b9: mov r9, r8
    r9 = v4891;

    // 0x1809028e7: mov rdi, qword ptr [rbp - 0xa0]
    rdi = v2805;

    // 0x180902901: sub r12, r13
    r12 = t58;

    // 0x180902912: mov rcx, qword ptr [rbp - 0x10]
    rcx = v3647;

    // 0x18090291d: mov rdx, qword ptr [rbp - 0x60]
    rdx = v4128;

    // 0x180902925: mov rcx, qword ptr [rbp - 0x50]
    rcx = v4141;

    // 0x180902929: mov rdx, qword ptr [rbp - 0x40]
    rdx = v3664;

    // 0x180902945: mov r8, rsi
    r8 = v4167;

    // 0x180902948: xor r8, rdi
    r8 = v5037;

    // 0x18090294f: mov rcx, r8
    rcx = v5059;

    // 0x180902956: mov r9, r8
    r9 = v5059;

    // 0x180902960: mov rcx, qword ptr [rbp - 0x68]
    rcx = v3432;

    // 0x180902964: mov rbx, qword ptr [rbp - 0x30]
    rbx = v3681;

    // 0x18090296c: mov rcx, qword ptr [rbp - 0x38]
    rcx = v3698;

    // 0x180902970: mov rbx, qword ptr [rbp - 0x70]
    rbx = v4169;

    // 0x1809029ac: mov rdi, rsi
    rdi = v4167;

    // 0x1809029af: xor rdi, rdx
    rdi = v5166;

    // 0x1809029b6: mov rcx, rdi
    rcx = v5177;

    // 0x1809029bd: mov rsi, rdi
    rsi = v5177;

    // 0x1809029d5: mov rcx, rsi
    rcx = v5217;

    // 0x1809029d8: sub rcx, r13
    rcx = t59;

    // 0x1809029db: sub rcx, r12
    rcx = v5237;

    // 0x1809029e8: add r10, rcx
    r10 = t60;

    // 0x1809029f5: mov rax, qword ptr [rbp - 0xa8]
    rax = v4089;

    // 0x1809029fc: mov r8, rax
    r8 = v5265;

    // 0x1809029ff: xor r8, rdi
    r8 = t61;

    // 0x180902a02: imul r8, rdi
    r8 = t62;

    // 0x180902a06: mov rcx, r8
    rcx = v5276;

    // 0x180902a09: shr rcx, 0x3c
    rcx = t63;

    // 0x180902a0d: mov rdx, r8
    rdx = v5276;

    // 0x180902a10: shr rdx, 0x20
    rdx = t64;

    // 0x180902a14: shr rdx, cl
    rdx = t65;

    // 0x180902a21: mov r11, rax
    r11 = v5265;

    // 0x180902a24: xor r11, r9
    r11 = t66;

    // 0x180902a27: imul r11, r9
    r11 = t67;

    // 0x180902a2b: mov rcx, r11
    rcx = v5316;

    // 0x180902a2e: shr rcx, 0x3c
    rcx = t68;

    // 0x180902a32: mov rbx, r11
    rbx = v5316;

    // 0x180902a35: shr rbx, 0x20
    rbx = t69;

    // 0x180902a39: shr rbx, cl
    rbx = t70;

    // 0x180902a3c: xor rdx, r8
    rdx = t71;

    // 0x180902a3f: imul rdx, rdi
    rdx = t72;

    // 0x180902a43: xor rbx, r11
    rbx = t73;

    // 0x180902a46: imul rbx, r9
    rbx = t74;

    // 0x180902a4a: xor rbx, rdx
    rbx = t75;

    // 0x180902a57: xor rdi, rbx
    rdi = t76;

    // 0x180902a64: mov r9, rax
    r9 = v5265;

    // 0x180902a67: xor r9, r8
    r9 = t77;

    // 0x180902a6a: imul r9, r8
    r9 = t78;

    // 0x180902a6e: mov rcx, r9
    rcx = v5394;

    // 0x180902a71: shr rcx, 0x3c
    rcx = t79;

    // 0x180902a75: mov r11, r9
    r11 = v5394;

    // 0x180902a78: shr r11, 0x20
    r11 = t80;

    // 0x180902a7c: shr r11, cl
    r11 = t81;

    // 0x180902a7f: xor r11, r9
    r11 = t82;

    // 0x180902a82: imul r11, r8
    r11 = t83;

    // 0x180902a86: xor r11, rdx
    r11 = t84;

    // 0x180902a93: xor r9, r11
    r9 = t85;

    // 0x180902aa0: mov r11, rax
    r11 = v5265;

    // 0x180902aa3: xor r11, r8
    r11 = t86;

    // 0x180902aa6: imul r11, r8
    r11 = t87;

    // 0x180902aaa: mov rcx, r11
    rcx = v5461;

    // 0x180902aad: shr rcx, 0x3c
    rcx = t88;

    // 0x180902ab1: mov rbx, r11
    rbx = v5461;

    // 0x180902ab4: shr rbx, 0x20
    rbx = t89;

    // 0x180902ab8: shr rbx, cl
    rbx = t90;

    // 0x180902abb: or r9, rdi
    r9 = t91;

    // 0x180902abe: xor rbx, r11
    rbx = t92;

    // 0x180902ac1: imul rbx, r8
    rbx = t93;

    // 0x180902ac5: xor rbx, rdx
    rbx = t94;

    // 0x180902ad2: xor rcx, rbx
    rcx = t95;

    // 0x180902ad9: mov r11, r14
    r11 = v5159;

    // 0x180902ae0: mov r15, qword ptr [rbp - 0x78]
    r15 = v2960;

    // 0x180902ae7: mov r14, qword ptr [rbp - 0xa0]
    r14 = v2805;

    // 0x180902af5: add rdi, r13
    rdi = v4803;

    // 0x180902b02: sub r8, rdi
    r8 = t96;

    // 0x180902b10: or rcx, r9
    rcx = t97;

    // 0x180902b18: sete cl
    rcx = t98;

    // 0x180902b1e: mov r15, rcx
    r15 = v5602;

    // 0x180902b2b: xor rax, rsi
    rax = t99;

    // 0x180902b2e: imul rax, rsi
    rax = t100;

    // 0x180902b32: mov rcx, rax
    rcx = v5620;

    // 0x180902b35: shr rcx, 0x3c
    rcx = t101;

    // 0x180902b39: mov rbx, rax
    rbx = v5620;

    // 0x180902b3c: shr rbx, 0x20
    rbx = t102;

    // 0x180902b40: shr rbx, cl
    rbx = t103;

    // 0x180902b43: xor rbx, rax
    rbx = t104;

    // 0x180902b46: imul rbx, rsi
    rbx = t105;

    // 0x180902b4a: xor rbx, rdx
    rbx = t106;

    // 0x180902b51: mov rcx, rbx
    rcx = v5660;

    // 0x180902b54: sub rcx, r13
    rcx = t107;

    // 0x180902b57: sub rcx, r12
    rcx = v5680;

    // 0x180902b5a: sub rcx, r10
    rcx = v5688;

    // 0x180902b5d: sub rcx, r8
    rcx = v5696;

    // 0x180902b6a: add rax, rcx
    rax = t108;

    // 0x180902b6d: add rdi, qword ptr [rbp - 0xc8]
    rdi = t109;

    // 0x180902b74: add rdi, r8
    rdi = v5722;

    // 0x180902b81: add rcx, rdi
    rcx = t110;

    // 0x180902b84: mov r8, r15
    r8 = v5609;

    // 0x180902b8f: add rcx, rax
    rcx = v5740;

    // 0x180902ba3: add r15, qword ptr [rbp - 0x50]
    r15 = t111;

    // 0x180902ba7: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v4076;

    // 0x180902bae: mov rbx, rcx
    rbx = v5801;

    // 0x180902bb1: sub rbx, r15
    rbx = t112;

    // 0x180902bbe: add rbx, rdx
    rbx = t113;

    // 0x180902bc1: mov rax, rbx
    rax = v5815;

    // 0x180902bc4: imul rax, qword ptr [rbp - 0x48]
    rax = t114;

    // 0x180902bc9: mov rsi, qword ptr [rbp - 0x28]
    rsi = v4644;

    // 0x180902bcd: or rsi, qword ptr [rbp - 0x58]
    rsi = v4471;

    // 0x180902bd1: mov rdi, rsi
    rdi = v5831;

    // 0x180902beb: add r15, rax
    r15 = t115;

    // 0x180902bee: sub rdx, r15
    rdx = t116;

    // 0x180902bf1: lea r9, [rdx + rsi]
    r9 = t117;

    // 0x180902bf9: add rax, r9
    rax = v5825;

    // 0x180902bfc: sub rbx, rax
    rbx = t118;

    // 0x180902bff: mov rax, qword ptr [rbp - 0x68]
    rax = v3432;

    // 0x180902c03: sub rax, rcx
    rax = t119;

    // 0x180902c06: mov rdi, rcx
    rdi = v5801;

    // 0x180902c09: mov cl, byte ptr [rbp - 0x90]
    rcx = t120;

    // 0x180902c0f: or cl, byte ptr [rbp - 0x18]
    rcx = t121;

    // 0x180902c18: or rcx, r8
    rcx = v5929;

    // 0x180902c22: imul rax, rcx
    rax = v5908;

    // 0x180902c26: add rax, rdi
    rax = t122;

    // 0x180902c2d: or r11, qword ptr [rbp - 0x20]
    r11 = v4979;

    // 0x180902c49: mov esi, edi
    rsi = t123;

    // 0x180902c4b: and esi, r10d
    rsi = t124;

    // 0x180902c4e: mov eax, edi
    rax = t125;

    // 0x180902c50: and eax, 0xb38e
    rax = t126;

    // 0x180902c55: add eax, eax
    rax = t127;

    // 0x180902c57: lea ecx, [rdi + 0x20b38e]
    rcx = t128;

    // 0x180902c5d: and ecx, r10d
    rcx = t129;

    // 0x180902c60: neg eax
    rax = t130;

    // 0x180902c62: lea r11d, [rdi + rax]
    r11 = t131;

    // 0x180902c66: add r11d, 0x20b38e
    r11 = t132;

    // 0x180902c6d: and r11d, r10d
    r11 = t133;

    // 0x180902c70: mov r8, rdi
    r8 = v5916;

    // 0x180902c73: shr r8, 0x16
    r8 = t134;

    // 0x180902c77: mov r12d, r8d
    r12 = t135;

    // 0x180902c7a: and r12d, r10d
    r12 = t136;

    // 0x180902c7d: mov r14, rdi
    r14 = v5916;

    // 0x180902c80: shr r14, 0x15
    r14 = t137;

    // 0x180902c84: and r14d, 0x3c394f
    r14 = t138;

    // 0x180902c90: seta al
    rax = t139;

    // 0x180902c9c: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v4115;

    // 0x180902ca3: mov r13, qword ptr [rbp - 0x118]
    r13 = v3713;

    // 0x180902caf: mov rsi, qword ptr [rbp - 0x110]
    rsi = v3728;

    // 0x180902cba: adc r8d, 0x3e1ca7
    r8 = t140;

    // 0x180902cc1: mov rsi, qword ptr [rbp - 0x138]
    rsi = v3328;

    // 0x180902cc8: mov r13, qword ptr [rbp - 0x120]
    r13 = v3743;

    // 0x180902cd4: mov ecx, r8d
    rcx = t140;

    // 0x180902cd7: sub ecx, r14d
    rcx = t141;

    // 0x180902cda: sub ecx, eax
    rcx = t142;

    // 0x180902cdc: mov esi, ecx
    rsi = t142;

    // 0x180902cde: shl rcx, 0x16
    rcx = t143;

    // 0x180902ce2: or r11, rcx
    r11 = t144;

    // 0x180902ce5: and esi, r10d
    rsi = t145;

    // 0x180902ce8: and r8d, r10d
    r8 = t146;

    // 0x180902ceb: mov r10, rdi
    r10 = v5916;

    // 0x180902cee: shr r10, 0x2c
    r10 = t147;

    // 0x180902cf2: shr rdi, 0x2b
    rdi = t148;

    // 0x180902cf6: and edi, 0x2873f
    rdi = t149;

    // 0x180902cfc: add r14d, eax
    r14 = t150;

    // 0x180902cff: neg r14d
    r14 = t151;

    // 0x180902d0b: sete cl
    rcx = t152;

    // 0x180902d0e: and ecx, eax
    rcx = t153;

    // 0x180902d15: seta al
    rax = t154;

    // 0x180902d18: or eax, ecx
    rax = t155;

    // 0x180902d1a: add eax, edi
    rax = t156;

    // 0x180902d1f: adc r10d, 0
    r10 = t157;

    // 0x180902d23: mov rcx, qword ptr [rbp - 0x128]
    rcx = v3758;

    // 0x180902d2a: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v3407;

    // 0x180902d3c: sub r10d, eax
    r10 = t158;

    // 0x180902d49: and r8, r11
    r8 = t159;

    // 0x180902d4c: add r10d, 0x9439f
    r10 = t160;

    // 0x180902d53: shl r10, 0x2c
    r10 = t161;

    // 0x180902d57: or r8, r10
    r8 = t162;

    // 0x180902d5a: add rdx, r8
    rdx = t163;

    // 0x180902d5d: sub rdx, r9
    rdx = v6434;

    // 0x180902d60: add r9, r15
    r9 = v5868;

    // 0x180902d63: mov rax, qword ptr [rbp - 0xe8]
    rax = v5995;

    // 0x180902d6a: sub rdx, rax
    rdx = v6442;

    // 0x180902d6d: sub rbx, rax
    rbx = v5898;

    // 0x180902d70: add r9, rax
    r9 = v6450;

    // 0x180902d73: mov r14, qword ptr [rbp - 0x70]
    r14 = v5574;

    // 0x180902d7b: sub rbx, rdx
    rbx = v6468;

    // 0x180902d7e: add r9, rdx
    r9 = v6476;

    // 0x180902d8b: add r13, r9
    r13 = t164;

    // 0x180902d93: add r13, rbx
    r13 = v6508;

    // 0x180902d96: mov r11, qword ptr [rbp - 0x108]
    r11 = v4102;

    // 0x180902d9d: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v4089;

    // 0x180902da4: sub r11, rcx
    r11 = t165;

    // 0x180902da7: mov r12, qword ptr [rbp - 0xf0]
    r12 = v5936;

    // 0x180902dae: imul r11, r12
    r11 = v6532;

    // 0x180902db2: add r11, rcx
    r11 = t166;

    // 0x180902db5: mov rax, qword ptr [rbp - 0x60]
    rax = v4128;

    // 0x180902db9: sub rcx, rax
    rcx = t167;

    // 0x180902dbc: mov r10, qword ptr [rbp - 0x48]
    r10 = v4276;

    // 0x180902dc0: mov rdx, r10
    rdx = v6564;

    // 0x180902dc3: imul rdx, rcx
    rdx = t168;

    // 0x180902dc7: lea rsi, [rdx + rax]
    rsi = t169;

    // 0x180902dcb: mov rdi, qword ptr [rbp - 0x140]
    rdi = v4186;

    // 0x180902dd2: sub rdi, rsi
    rdi = t170;

    // 0x180902dd5: mov rax, qword ptr [rbp - 0x78]
    rax = v5831;

    // 0x180902ddd: add rdx, rdi
    rdx = v6568;

    // 0x180902de0: sub rcx, rdx
    rcx = t171;

    // 0x180902df4: sub rdx, rsi
    rdx = t172;

    // 0x180902df7: add rsi, rdi
    rsi = v6572;

    // 0x180902dfa: sub rdx, rdi
    rdx = v6615;

    // 0x180902dfd: mov r15, qword ptr [rbp - 0x90]
    r15 = v5977;

    // 0x180902e04: mov rdi, r15
    rdi = v6639;

    // 0x180902e0b: sub rdx, rdi
    rdx = v6631;

    // 0x180902e18: add r9, rdx
    r9 = t173;

    // 0x180902e1b: add rsi, rdi
    rsi = v6623;

    // 0x180902e1e: sub rcx, rdi
    rcx = v6598;

    // 0x180902e25: add rsi, r9
    rsi = v6665;

    // 0x180902e28: sub rcx, r9
    rcx = v6673;

    // 0x180902e2b: mov rbx, qword ptr [rbp - 0x10]
    rbx = v5609;

    // 0x180902e33: add rcx, rsi
    rcx = v6685;

    // 0x180902e36: mov rsi, r10
    rsi = v6564;

    // 0x180902e39: mov r9, qword ptr [rbp - 0xd0]
    r9 = v2792;

    // 0x180902e40: imul rsi, r9
    rsi = t174;

    // 0x180902e4e: imul rdi, rsi
    rdi = t175;

    // 0x180902e5c: imul rdx, rsi
    rdx = t176;

    // 0x180902e6a: imul rsi, r9
    rsi = t177;

    // 0x180902e6e: add rsi, rdx
    rsi = t178;

    // 0x180902e75: add rdi, r9
    rdi = t179;

    // 0x180902e78: add rdi, rsi
    rdi = v6753;

    // 0x180902e7b: sub rdx, rsi
    rdx = v6731;

    // 0x180902e7e: mov rsi, rdx
    rsi = v6769;

    // 0x180902e81: sub rsi, r9
    rsi = t180;

    // 0x180902e84: add rsi, r8
    rsi = t181;

    // 0x180902e87: mov r8, rdx
    r8 = v6769;

    // 0x180902e8e: add rdi, r8
    rdi = v6761;

    // 0x180902e91: sub rsi, r8
    rsi = v6787;

    // 0x180902e94: sub rdx, r8
    rdx = v6769;

    // 0x180902e9b: add rdi, rsi
    rdi = v6801;

    // 0x180902e9e: sub rdx, rsi
    rdx = v6817;

    // 0x180902ea5: add rdx, rdi
    rdx = v6829;

    // 0x180902ea8: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v4115;

    // 0x180902eaf: mov rdi, qword ptr [rbp - 0x148]
    rdi = v4063;

    // 0x180902eb6: sub rsi, rdi
    rsi = t182;

    // 0x180902eb9: imul rsi, r12
    rsi = v6861;

    // 0x180902ebd: add rsi, rdi
    rsi = t183;

    // 0x180902ec6: mov rdi, qword ptr [rbp - 0x88]
    rdi = v4620;

    // 0x180902ed4: mov rax, qword ptr [rbp - 0xc0]
    rax = v3874;

    // 0x180902edb: mov rdi, qword ptr [rbp - 0x30]
    rdi = v5765;

    // 0x180902ee2: mov rdi, qword ptr [rbp - 0x68]
    rdi = v5958;

    // 0x180902f0a: setne cl
    rcx = t184;

    // 0x180902f0d: mov rax, qword ptr [rbp - 0x158]
    rax = v3926;

    // 0x180902f14: or rax, qword ptr [rbp - 0x160]
    rax = t185;

    // 0x180902f1b: mov r8, qword ptr [rbp - 0x150]
    r8 = v4199;

    // 0x180902f22: or r8, rax
    r8 = t186;

    // 0x180902f33: mov r11, qword ptr [rbp - 0x100]
    r11 = v4167;

    // 0x180902f3e: add rsi, qword ptr [rbp - 0xb0]
    rsi = v3407;

    // 0x180902f45: mov r9, qword ptr [rbp - 0x58]
    r9 = v4471;

    // 0x180902f49: or r8, r9
    r8 = v6997;

    // 0x180902f56: imul rdi, r10
    rdi = t187;

    // 0x180902f64: add r12, rdi
    r12 = t188;

    // 0x180902f6b: mov rbx, r15
    rbx = v6639;

    // 0x180902f6e: or r8, r15
    r8 = v7024;

    // 0x180902f71: mov r15, qword ptr [rbp - 0x28]
    r15 = v4644;

    // 0x180902f75: or r8, r15
    r8 = v7053;

    // 0x180902f86: mov r9, r8
    r9 = v7069;

    // 0x180902f8d: add rsi, r8
    rsi = v7014;

    // 0x180902f90: mov r13, r8
    r13 = v7077;

    // 0x180902f97: sub rdi, r12
    rdi = v7033;

    // 0x180902fa4: add r8, rdi
    r8 = t189;

    // 0x180902fab: sub rdi, r8
    rdi = v7095;

    // 0x180902fb8: add r10, rdi
    r10 = t190;

    // 0x180902fbf: mov rax, rbx
    rax = v7051;

    // 0x180902fc2: sub rdi, r10
    rdi = v7117;

    // 0x180902fcf: add rbx, rdi
    rbx = t191;

    // 0x180902fd6: mov rdx, qword ptr [rbp - 0x10]
    rdx = v5609;

    // 0x180902fda: or r14, rdx
    r14 = v7163;

    // 0x180902fdd: or r14, rax
    r14 = v7139;

    // 0x180902fe0: or cl, byte ptr [rbp - 1]
    rcx = t184;

    // 0x180902fe3: and cl, byte ptr [rbp - 0x18]
    rcx = t184;

    // 0x180902fe9: or r14, rcx
    r14 = v7193;

    // 0x180902ffb: imul rcx, r14
    rcx = v7204;

    // 0x180903003: mov rax, qword ptr [rbp - 0xc0]
    rax = v3874;

    // 0x180903030: add r9, rcx
    r9 = v7242;

    // 0x180903037: add r11, r13
    r11 = v7089;

    // 0x18090303a: add r9, rsi
    r9 = v7091;

    // 0x18090303d: sub r11, rsi
    r11 = v7264;

    // 0x180903044: mov r14, rdx
    r14 = v7163;

    // 0x180903047: add r11, r9
    r11 = v7272;

    // 0x180903051: mov rsi, rax
    rsi = v7220;

    // 0x180903054: mov rcx, qword ptr [rbp - 0x168]
    rcx = v3773;

    // 0x18090305b: mov rdx, qword ptr [rbp - 0x98]
    rdx = v4715;

    // 0x180903062: sub rdx, rcx
    rdx = t192;

    // 0x18090306f: add rax, rdx
    rax = t193;

    // 0x180903076: add rax, rcx
    rax = v7315;

    // 0x180903083: sub rcx, rax
    rcx = t194;

    // 0x18090308b: mov rdx, qword ptr [rbp - 0x40]
    rdx = v5217;

    // 0x18090308f: sub rdx, rax
    rdx = t195;

    // 0x180903092: sub rdx, rcx
    rdx = v7365;

    // 0x180903095: mov r9, rdx
    r9 = v7373;

    // 0x1809030a2: add rdx, r9
    rdx = t196;

    // 0x1809030aa: mov r9, qword ptr [rbp - 0x38]
    r9 = v5660;

    // 0x1809030ae: sub r9, rax
    r9 = t197;

    // 0x1809030b1: sub r9, rcx
    r9 = v7399;

    // 0x1809030b4: sub r9, rdx
    r9 = v7407;

    // 0x1809030b7: mov r11, r9
    r11 = v7415;

    // 0x1809030c4: add r9, r11
    r9 = t198;

    // 0x1809030c7: add rax, qword ptr [rbp - 0xc8]
    rax = t199;

    // 0x1809030ce: add rax, rcx
    rax = v7435;

    // 0x1809030d1: add rax, rdx
    rax = v7443;

    // 0x1809030de: add rcx, rax
    rcx = t200;

    // 0x1809030e5: add rcx, r9
    rcx = v7461;

    // 0x1809030f9: imul rax, qword ptr [rbp - 0x48]
    rax = t201;

    // 0x1809030fe: sub rdi, rbx
    rdi = v7141;

    // 0x18090310b: add rcx, rdi
    rcx = t202;

    // 0x180903112: add rax, qword ptr [rbp - 0x170]
    rax = t203;

    // 0x180903119: add rax, r12
    rax = v7520;

    // 0x18090311c: add rax, r8
    rax = v7528;

    // 0x18090311f: add rax, r10
    rax = v7536;

    // 0x180903122: add rax, rbx
    rax = v7544;

    // 0x180903125: add rax, rcx
    rax = v7552;

    // 0x180903132: add rcx, rax
    rcx = t204;

    // 0x180903135: add rcx, qword ptr [rbp - 0x30]
    rcx = t205;

    // 0x180903139: mov r12, rsi
    r12 = v7313;

    // 0x180903143: pop rbp
    rbp = v2057;

    // 0x1803cbc16: mov rsp, r12
    rsp = v7586;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v6916;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v2050;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v6520;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v6707;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v6849;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v6546;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v2051;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v6873;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v7212;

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
    rax = v7294;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x1800e5fd9: mov rdi, rdx
    rdi = v7630;

    // 0x1800e5fdc: mov rsi, rcx
    rsi = v7628;

    // 0x1800e5fe9: imul rdx, rax
    rdx = t206;

    // 0x1800e5fed: mov r14, rdx
    r14 = v7766;

    // 0x1800e5ff0: shr r14, 0x20
    r14 = t207;

    // 0x1800e5ff4: mov rcx, rdx
    rcx = v7766;

    // 0x1800e5ff7: shr rcx, 0x3c
    rcx = t208;

    // 0x1800e5ffb: shr r14, cl
    r14 = t209;

    // 0x1800e5ffe: xor r14, rdx
    r14 = t210;

    // 0x1800e6001: imul r14, rax
    r14 = t211;

    // 0x1800e6005: xor r14, rdi
    r14 = t212;

    // 0x1800e6019: imul rax, r14
    rax = t213;

    // 0x1800e6024: neg rax
    rax = t214;

    // 0x1800e6027: mov rcx, qword ptr [rcx + rax]
    rcx = 0x0;

    // 0x1800e6035: imul rax, r14
    rax = t215;

    // 0x1800e6040: neg rax
    rax = t216;

    // 0x1800e6043: mov rbx, qword ptr [rdx + rax]
    rbx = 0x0;

    // 0x1800e6051: imul rax, r14
    rax = t217;

    // 0x1800e605c: neg rax
    rax = t218;

    // 0x1800e605f: mov rdx, qword ptr [rdx + rax]
    rdx = 0x0;

    // 0x1800e606d: imul rax, r14
    rax = t219;

    // 0x1800e607b: xor r8, rdi
    r8 = t220;

    // 0x1800e607e: xor r8, rax
    r8 = t221;

    // 0x1800e608b: imul rax, r14
    rax = t222;

    // 0x1800e6096: sub r9, rax
    r9 = t223;

    // 0x1800e6099: call r9
    rsp = 0x7fff001fefa8;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t224;
    *(uint8_t*)0x7fff001fee4e = t225;
    *(uint8_t*)0x7fff001fee4d = t226;
    *(uint8_t*)0x7fff001fee4c = t227;
    *(uint8_t*)0x7fff001fee4b = t228;
    *(uint8_t*)0x7fff001fee4a = t229;
    *(uint8_t*)0x7fff001fee49 = t230;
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
    *(uint8_t*)0x7fff001fee7f = t231;
    *(uint8_t*)0x7fff001fee7e = t232;
    *(uint8_t*)0x7fff001fee7d = t233;
    *(uint8_t*)0x7fff001fee7c = t234;
    *(uint8_t*)0x7fff001fee7b = t235;
    *(uint8_t*)0x7fff001fee7a = t236;
    *(uint8_t*)0x7fff001fee79 = t237;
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
    *(uint8_t*)0x7fff001fee27 = t238;
    *(uint8_t*)0x7fff001fee26 = t239;
    *(uint8_t*)0x7fff001fee25 = t240;
    *(uint8_t*)0x7fff001fee24 = t241;
    *(uint8_t*)0x7fff001fee23 = t242;
    *(uint8_t*)0x7fff001fee22 = t243;
    *(uint8_t*)0x7fff001fee21 = t244;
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
    *(uint8_t*)0x7fff001feebf = t245;
    *(uint8_t*)0x7fff001feebe = t246;
    *(uint8_t*)0x7fff001feebd = t247;
    *(uint8_t*)0x7fff001feebc = t248;
    *(uint8_t*)0x7fff001feebb = t249;
    *(uint8_t*)0x7fff001feeba = t250;
    *(uint8_t*)0x7fff001feeb9 = t251;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t252;
    *(uint8_t*)0x7fff001feec6 = t253;
    *(uint8_t*)0x7fff001feec5 = t254;
    *(uint8_t*)0x7fff001feec4 = t255;
    *(uint8_t*)0x7fff001feec3 = t256;
    *(uint8_t*)0x7fff001feec2 = t257;
    *(uint8_t*)0x7fff001feec1 = t258;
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
    *(uint8_t*)0x7fff001feee7 = t259;
    *(uint8_t*)0x7fff001feee6 = t260;
    *(uint8_t*)0x7fff001feee5 = t261;
    *(uint8_t*)0x7fff001feee4 = t262;
    *(uint8_t*)0x7fff001feee3 = t263;
    *(uint8_t*)0x7fff001feee2 = t264;
    *(uint8_t*)0x7fff001feee1 = t265;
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
    *(uint8_t*)0x7fff001feeff = t266;
    *(uint8_t*)0x7fff001feefe = t267;
    *(uint8_t*)0x7fff001feefd = t268;
    *(uint8_t*)0x7fff001feefc = t269;
    *(uint8_t*)0x7fff001feefb = t270;
    *(uint8_t*)0x7fff001feefa = t271;
    *(uint8_t*)0x7fff001feef9 = t272;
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
    *(uint8_t*)0x7fff001fef0f = t273;
    *(uint8_t*)0x7fff001fef0e = t274;
    *(uint8_t*)0x7fff001fef0d = t275;
    *(uint8_t*)0x7fff001fef0c = t276;
    *(uint8_t*)0x7fff001fef0b = t277;
    *(uint8_t*)0x7fff001fef0a = t278;
    *(uint8_t*)0x7fff001fef09 = t279;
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
    *(uint8_t*)0x7fff001fef37 = t280;
    *(uint8_t*)0x7fff001fef36 = t281;
    *(uint8_t*)0x7fff001fef35 = t282;
    *(uint8_t*)0x7fff001fef34 = t283;
    *(uint8_t*)0x7fff001fef33 = t284;
    *(uint8_t*)0x7fff001fef32 = t285;
    *(uint8_t*)0x7fff001fef31 = t286;
    *(uint64_t*)0x7fff001fef30 = v2247;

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
    *(uint8_t*)0x7fff001fef67 = t287;
    *(uint8_t*)0x7fff001fef66 = t288;
    *(uint8_t*)0x7fff001fef65 = t289;
    *(uint8_t*)0x7fff001fef64 = t290;
    *(uint8_t*)0x7fff001fef63 = t291;
    *(uint8_t*)0x7fff001fef62 = t292;
    *(uint8_t*)0x7fff001fef61 = t293;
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
    *(uint8_t*)0x7fff001fef7f = t294;
    *(uint8_t*)0x7fff001fef7e = t295;
    *(uint8_t*)0x7fff001fef7d = t296;
    *(uint8_t*)0x7fff001fef7c = t297;
    *(uint8_t*)0x7fff001fef7b = t298;
    *(uint8_t*)0x7fff001fef7a = t299;
    *(uint8_t*)0x7fff001fef79 = t300;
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
    *(uint8_t*)0x7fff001fefbf = t301;
    *(uint8_t*)0x7fff001fefbe = t302;
    *(uint8_t*)0x7fff001fefbd = t303;
    *(uint8_t*)0x7fff001fefbc = t304;
    *(uint8_t*)0x7fff001fefbb = t305;
    *(uint8_t*)0x7fff001fefba = t306;
    *(uint8_t*)0x7fff001fefb9 = t307;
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

    // 0x1803eccff: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x180151dd3: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x180151de4: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x180902178: push rbp
    *(uint8_t*)0x7fff001fee37 = t301;
    *(uint8_t*)0x7fff001fee36 = t302;
    *(uint8_t*)0x7fff001fee35 = t303;
    *(uint8_t*)0x7fff001fee34 = t304;
    *(uint8_t*)0x7fff001fee33 = t305;
    *(uint8_t*)0x7fff001fee32 = t306;
    *(uint8_t*)0x7fff001fee31 = t307;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x18090218b: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = t308;
    *(uint8_t*)0x7fff001fed66 = t309;
    *(uint8_t*)0x7fff001fed65 = t310;
    *(uint8_t*)0x7fff001fed64 = t311;
    *(uint8_t*)0x7fff001fed63 = t312;
    *(uint8_t*)0x7fff001fed62 = t313;
    *(uint8_t*)0x7fff001fed61 = t314;
    *(uint64_t*)0x7fff001fed60 = v2792;

    // 0x1809021ab: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t315;
    *(uint8_t*)0x7fff001fedee = t316;
    *(uint8_t*)0x7fff001feded = t317;
    *(uint8_t*)0x7fff001fedec = t318;
    *(uint8_t*)0x7fff001fedeb = t319;
    *(uint8_t*)0x7fff001fedea = t320;
    *(uint8_t*)0x7fff001fede9 = t321;
    *(uint64_t*)0x7fff001fede8 = v2816;

    // 0x1809021d1: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0xc9e07714b36ee7b4;

    // 0x1809021e6: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0xd8dd3136506928c6;

    // 0x1809021ed: mov dword ptr [rbp - 0x98], esi
    *(uint32_t*)0x7fff001fed98 = 0x0;

    // 0x1809021fd: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0xd8dd3136506928c5;

    // 0x180902203: mov byte ptr [rbp - 1], cl
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x18090220f: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = t322;
    *(uint8_t*)0x7fff001fedde = t323;
    *(uint8_t*)0x7fff001feddd = t324;
    *(uint8_t*)0x7fff001feddc = t325;
    *(uint8_t*)0x7fff001feddb = t326;
    *(uint8_t*)0x7fff001fedda = t327;
    *(uint8_t*)0x7fff001fedd9 = t328;
    *(uint64_t*)0x7fff001fedd8 = v2914;

    // 0x18090221d: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x6b9bc78bbfde452b;

    // 0x180902233: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x6b9bc78bbfde452c;

    // 0x180902264: mov qword ptr [rbp - 0x18], rdi
    *(uint64_t*)0x7fff001fee18 = v2993;

    // 0x180902285: mov qword ptr [rbp - 0x28], rdi
    *(uint64_t*)0x7fff001fee08 = v3031;

    // 0x1809022a6: mov qword ptr [rbp - 0x20], rdi
    *(uint64_t*)0x7fff001fee10 = v3069;

    // 0x1809022c7: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v3107;

    // 0x1809022e8: mov qword ptr [rbp - 0x40], rdi
    *(uint64_t*)0x7fff001fedf0 = v3145;

    // 0x180902309: mov qword ptr [rbp - 0x30], rdi
    *(uint64_t*)0x7fff001fee00 = v3183;

    // 0x18090232a: mov qword ptr [rbp - 0x38], rdi
    *(uint64_t*)0x7fff001fedf8 = v3221;

    // 0x1809023a2: mov qword ptr [rbp - 0x138], rdi
    *(uint8_t*)0x7fff001fecff = 0xdf;
    *(uint8_t*)0x7fff001fecfe = 0xd7;
    *(uint8_t*)0x7fff001fecfd = 0xa2;
    *(uint8_t*)0x7fff001fecfc = 0xbf;
    *(uint8_t*)0x7fff001fecfb = 0x3c;
    *(uint8_t*)0x7fff001fecfa = 0xb5;
    *(uint8_t*)0x7fff001fecf9 = 0xba;
    *(uint64_t*)0x7fff001fecf8 = v3328;

    // 0x1809023bb: mov qword ptr [rbp - 0x170], rdi
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x1;
    *(uint8_t*)0x7fff001fecc3 = 0x7f;
    *(uint8_t*)0x7fff001fecc2 = 0xff;
    *(uint8_t*)0x7fff001fecc1 = 0xb6;
    *(uint64_t*)0x7fff001fecc0 = v3356;

    // 0x1809023e1: mov qword ptr [rbp - 0xb0], rsi
    *(uint8_t*)0x7fff001fed87 = 0x60;
    *(uint8_t*)0x7fff001fed86 = 0x29;
    *(uint8_t*)0x7fff001fed85 = 0xdd;
    *(uint8_t*)0x7fff001fed84 = 0x56;
    *(uint8_t*)0x7fff001fed83 = 0x72;
    *(uint8_t*)0x7fff001fed82 = 0x19;
    *(uint8_t*)0x7fff001fed81 = 0xa0;
    *(uint64_t*)0x7fff001fed80 = v3407;

    // 0x180902474: mov qword ptr [rbp - 0x78], rbx
    *(uint64_t*)0x7fff001fedb8 = v2960;

    // 0x180902480: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v3596;

    // 0x18090248c: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v3613;

    // 0x180902498: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v3630;

    // 0x1809024a4: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v3647;

    // 0x1809024b0: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v3664;

    // 0x1809024bc: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v3681;

    // 0x1809024c8: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v3698;

    // 0x1809024d0: mov qword ptr [rbp - 0x118], r13
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v3713;

    // 0x1809024db: mov qword ptr [rbp - 0x110], r11
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v3728;

    // 0x1809024e6: mov qword ptr [rbp - 0x120], r9
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v3743;

    // 0x1809024f1: mov qword ptr [rbp - 0x128], r10
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v3758;

    // 0x1809024fb: mov qword ptr [rbp - 0x168], r15
    *(uint8_t*)0x7fff001feccf = t329;
    *(uint8_t*)0x7fff001fecce = t330;
    *(uint8_t*)0x7fff001feccd = t331;
    *(uint8_t*)0x7fff001feccc = t332;
    *(uint8_t*)0x7fff001feccb = t333;
    *(uint8_t*)0x7fff001fecca = t334;
    *(uint8_t*)0x7fff001fecc9 = t335;
    *(uint64_t*)0x7fff001fecc8 = v3773;

    // 0x180902524: mov qword ptr [rbp - 0x160], rax
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v3824;

    // 0x180902538: mov qword ptr [rbp - 0x68], rsi
    *(uint8_t*)0x7fff001fedcf = t336;
    *(uint8_t*)0x7fff001fedce = t337;
    *(uint8_t*)0x7fff001fedcd = t338;
    *(uint8_t*)0x7fff001fedcc = t339;
    *(uint8_t*)0x7fff001fedcb = t340;
    *(uint8_t*)0x7fff001fedca = t341;
    *(uint8_t*)0x7fff001fedc9 = t342;
    *(uint64_t*)0x7fff001fedc8 = v3432;

    // 0x180902577: mov qword ptr [rbp - 0x158], rsi
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v3926;

    // 0x1809025c7: cmp r15, rcx
    *(bytes<0>*)<sym> = t343;

    // 0x1809025ca: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x7f;
    *(uint8_t*)0x7fff001fed74 = 0xff;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x1f;
    *(uint8_t*)0x7fff001fed71 = 0xee;
    *(uint64_t*)0x7fff001fed70 = v3874;

    // 0x1809025db: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = 0x61;
    *(uint8_t*)0x7fff001fed6e = 0xcc;
    *(uint8_t*)0x7fff001fed6d = 0x47;
    *(uint8_t*)0x7fff001fed6c = 0x99;
    *(uint8_t*)0x7fff001fed6b = 0x62;
    *(uint8_t*)0x7fff001fed6a = 0x3a;
    *(uint8_t*)0x7fff001fed69 = 0xf4;
    *(uint64_t*)0x7fff001fed68 = v4050;

    // 0x1809025e6: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = t344;
    *(uint8_t*)0x7fff001fecee = t345;
    *(uint8_t*)0x7fff001feced = t346;
    *(uint8_t*)0x7fff001fecec = t347;
    *(uint8_t*)0x7fff001feceb = t348;
    *(uint8_t*)0x7fff001fecea = t349;
    *(uint8_t*)0x7fff001fece9 = t350;
    *(uint64_t*)0x7fff001fece8 = v4063;

    // 0x1809025f1: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = t351;
    *(uint8_t*)0x7fff001fed3e = t352;
    *(uint8_t*)0x7fff001fed3d = t353;
    *(uint8_t*)0x7fff001fed3c = t354;
    *(uint8_t*)0x7fff001fed3b = t355;
    *(uint8_t*)0x7fff001fed3a = t356;
    *(uint8_t*)0x7fff001fed39 = t357;
    *(uint64_t*)0x7fff001fed38 = v4076;

    // 0x1809025ff: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = t358;
    *(uint8_t*)0x7fff001fed8e = t359;
    *(uint8_t*)0x7fff001fed8d = t360;
    *(uint8_t*)0x7fff001fed8c = t361;
    *(uint8_t*)0x7fff001fed8b = t362;
    *(uint8_t*)0x7fff001fed8a = t363;
    *(uint8_t*)0x7fff001fed89 = t364;
    *(uint64_t*)0x7fff001fed88 = v4089;

    // 0x18090260d: mov qword ptr [rbp - 0x108], rdi
    *(uint8_t*)0x7fff001fed2f = t365;
    *(uint8_t*)0x7fff001fed2e = t366;
    *(uint8_t*)0x7fff001fed2d = t367;
    *(uint8_t*)0x7fff001fed2c = t368;
    *(uint8_t*)0x7fff001fed2b = t369;
    *(uint8_t*)0x7fff001fed2a = t370;
    *(uint8_t*)0x7fff001fed29 = t371;
    *(uint64_t*)0x7fff001fed28 = v4102;

    // 0x18090261b: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = t372;
    *(uint8_t*)0x7fff001fed7e = t373;
    *(uint8_t*)0x7fff001fed7d = t374;
    *(uint8_t*)0x7fff001fed7c = t375;
    *(uint8_t*)0x7fff001fed7b = t376;
    *(uint8_t*)0x7fff001fed7a = t377;
    *(uint8_t*)0x7fff001fed79 = t378;
    *(uint64_t*)0x7fff001fed78 = v4115;

    // 0x180902629: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x60;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x4;
    *(uint64_t*)0x7fff001fedd0 = v4128;

    // 0x180902634: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = t379;
    *(uint8_t*)0x7fff001fede6 = t380;
    *(uint8_t*)0x7fff001fede5 = t381;
    *(uint8_t*)0x7fff001fede4 = t382;
    *(uint8_t*)0x7fff001fede3 = t383;
    *(uint8_t*)0x7fff001fede2 = t384;
    *(uint8_t*)0x7fff001fede1 = t385;
    *(uint64_t*)0x7fff001fede0 = v4141;

    // 0x18090263f: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = t386;
    *(uint8_t*)0x7fff001fedae = t387;
    *(uint8_t*)0x7fff001fedad = t388;
    *(uint8_t*)0x7fff001fedac = t389;
    *(uint8_t*)0x7fff001fedab = t390;
    *(uint8_t*)0x7fff001fedaa = t391;
    *(uint8_t*)0x7fff001feda9 = t392;
    *(uint64_t*)0x7fff001feda8 = v4154;

    // 0x180902654: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t393;
    *(uint8_t*)0x7fff001fedc6 = t394;
    *(uint8_t*)0x7fff001fedc5 = t395;
    *(uint8_t*)0x7fff001fedc4 = t396;
    *(uint8_t*)0x7fff001fedc3 = t397;
    *(uint8_t*)0x7fff001fedc2 = t398;
    *(uint8_t*)0x7fff001fedc1 = t399;
    *(uint64_t*)0x7fff001fedc0 = v4169;

    // 0x180902664: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v4186;

    // 0x18090266f: mov qword ptr [rbp - 0x150], r8
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v4199;

    // 0x1809026b4: mov qword ptr [rcx + rbx], rax
    *(uint8_t*)0x7fff001fed57 = t400;
    *(uint8_t*)0x7fff001fed56 = t401;
    *(uint8_t*)0x7fff001fed55 = t402;
    *(uint8_t*)0x7fff001fed54 = t403;
    *(uint8_t*)0x7fff001fed53 = t404;
    *(uint8_t*)0x7fff001fed52 = t405;
    *(uint8_t*)0x7fff001fed51 = t406;
    *(uint64_t*)0x7fff001fed50 = v4256;

    // 0x1809026bb: and eax, r13d
    *(bytes<0>*)<sym> = t407;

    // 0x1809026be: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t408;
    *(uint8_t*)0x7fff001fedee = t409;
    *(uint8_t*)0x7fff001feded = t410;
    *(uint8_t*)0x7fff001fedec = t411;
    *(uint8_t*)0x7fff001fedeb = t412;
    *(uint8_t*)0x7fff001fedea = t413;
    *(uint8_t*)0x7fff001fede9 = t414;
    *(uint64_t*)0x7fff001fede8 = v4276;

    // 0x180902745: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed97 = 0x28;
    *(uint8_t*)0x7fff001fed96 = 0xbd;
    *(uint8_t*)0x7fff001fed95 = 0x6d;
    *(uint8_t*)0x7fff001fed94 = 0x64;
    *(uint8_t*)0x7fff001fed93 = 0x30;
    *(uint8_t*)0x7fff001fed92 = 0x2b;
    *(uint8_t*)0x7fff001fed91 = 0xae;
    *(uint64_t*)0x7fff001fed90 = v2805;

    // 0x18090275d: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v4471;

    // 0x180902775: mov qword ptr [rbp - 0x130], r8
    *(uint8_t*)0x7fff001fed07 = 0xe8;
    *(uint8_t*)0x7fff001fed06 = 0xbf;
    *(uint8_t*)0x7fff001fed05 = 0xfa;
    *(uint8_t*)0x7fff001fed04 = 0xb7;
    *(uint8_t*)0x7fff001fed03 = 0xfc;
    *(uint8_t*)0x7fff001fed02 = 0xfd;
    *(uint8_t*)0x7fff001fed01 = 0xbf;
    *(uint64_t*)0x7fff001fed00 = v4503;

    // 0x1809027a9: mov qword ptr [rcx + rbx], rdi
    *(uint8_t*)0x7fff001fed57 = t365;
    *(uint8_t*)0x7fff001fed56 = t366;
    *(uint8_t*)0x7fff001fed55 = t367;
    *(uint8_t*)0x7fff001fed54 = t368;
    *(uint8_t*)0x7fff001fed53 = t369;
    *(uint8_t*)0x7fff001fed52 = t370;
    *(uint8_t*)0x7fff001fed51 = t371;
    *(uint64_t*)0x7fff001fed50 = v4102;

    // 0x1809027b8: mov qword ptr [rcx + rbx], rdi
    *(uint8_t*)0x7fff001fed57 = t415;
    *(uint8_t*)0x7fff001fed56 = t416;
    *(uint8_t*)0x7fff001fed55 = t417;
    *(uint8_t*)0x7fff001fed54 = t418;
    *(uint8_t*)0x7fff001fed53 = t419;
    *(uint8_t*)0x7fff001fed52 = t420;
    *(uint8_t*)0x7fff001fed51 = t421;
    *(uint64_t*)0x7fff001fed50 = v4578;

    // 0x1809027d8: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0x1a;
    *(uint8_t*)0x7fff001fedae = 0xa6;
    *(uint8_t*)0x7fff001fedad = 0x83;
    *(uint8_t*)0x7fff001fedac = 0xbe;
    *(uint8_t*)0x7fff001fedab = 0x56;
    *(uint8_t*)0x7fff001fedaa = 0xb7;
    *(uint8_t*)0x7fff001feda9 = 0x9a;
    *(uint64_t*)0x7fff001feda8 = v4620;

    // 0x1809027ef: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v4644;

    // 0x180902822: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0x69;
    *(uint8_t*)0x7fff001fed9e = 0x82;
    *(uint8_t*)0x7fff001fed9d = 0x53;
    *(uint8_t*)0x7fff001fed9c = 0xe8;
    *(uint8_t*)0x7fff001fed9b = 0x60;
    *(uint8_t*)0x7fff001fed9a = 0xef;
    *(uint8_t*)0x7fff001fed99 = 0x3;
    *(uint64_t*)0x7fff001fed98 = v4715;

    // 0x180902907: mov qword ptr [rbp - 0x20], rdi
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v4979;

    // 0x180902921: mov qword ptr [rcx + r10], rdx
    *(uint64_t*)0x7fff001fed50 = v5007;

    // 0x18090292d: mov qword ptr [rdx + r10], rcx
    *(uint8_t*)0x7fff001fed57 = t422;
    *(uint8_t*)0x7fff001fed56 = t423;
    *(uint8_t*)0x7fff001fed55 = t424;
    *(uint8_t*)0x7fff001fed54 = t425;
    *(uint8_t*)0x7fff001fed53 = t426;
    *(uint8_t*)0x7fff001fed52 = t427;
    *(uint8_t*)0x7fff001fed51 = t428;
    *(uint64_t*)0x7fff001fed50 = v5020;

    // 0x18090293e: mov qword ptr [rbp - 0x100], rsi
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v4167;

    // 0x180902968: mov qword ptr [rbx + r10], rcx
    *(uint8_t*)0x7fff001fed57 = t429;
    *(uint8_t*)0x7fff001fed56 = t430;
    *(uint8_t*)0x7fff001fed55 = t431;
    *(uint8_t*)0x7fff001fed54 = t432;
    *(uint8_t*)0x7fff001fed53 = t433;
    *(uint8_t*)0x7fff001fed52 = t434;
    *(uint8_t*)0x7fff001fed51 = t435;
    *(uint64_t*)0x7fff001fed50 = v5088;

    // 0x180902974: mov qword ptr [rcx + r10], rbx
    *(uint8_t*)0x7fff001fed57 = t436;
    *(uint8_t*)0x7fff001fed56 = t437;
    *(uint8_t*)0x7fff001fed55 = t438;
    *(uint8_t*)0x7fff001fed54 = t439;
    *(uint8_t*)0x7fff001fed53 = t440;
    *(uint8_t*)0x7fff001fed52 = t441;
    *(uint8_t*)0x7fff001fed51 = t442;
    *(uint64_t*)0x7fff001fed50 = v5105;

    // 0x18090298f: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xd1792927e1ab8a38;

    // 0x1809029d1: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001fedf7 = 0x32;
    *(uint8_t*)0x7fff001fedf6 = 0x6;
    *(uint8_t*)0x7fff001fedf5 = 0x90;
    *(uint8_t*)0x7fff001fedf4 = 0x43;
    *(uint8_t*)0x7fff001fedf3 = 0x7a;
    *(uint8_t*)0x7fff001fedf2 = 0x5c;
    *(uint8_t*)0x7fff001fedf1 = 0x15;
    *(uint64_t*)0x7fff001fedf0 = v5217;

    // 0x180902adc: mov qword ptr [rbp - 0x80], r14
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v5159;

    // 0x180902b08: mov qword ptr [rbp - 0x70], rsi
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v5574;

    // 0x180902b4d: mov qword ptr [rbp - 0x38], rbx
    *(uint8_t*)0x7fff001fedff = t443;
    *(uint8_t*)0x7fff001fedfe = t444;
    *(uint8_t*)0x7fff001fedfd = t445;
    *(uint8_t*)0x7fff001fedfc = t446;
    *(uint8_t*)0x7fff001fedfb = t447;
    *(uint8_t*)0x7fff001fedfa = t448;
    *(uint8_t*)0x7fff001fedf9 = t449;
    *(uint64_t*)0x7fff001fedf8 = v5660;

    // 0x180902b87: mov qword ptr [rbp - 0x10], r15
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5609;

    // 0x180902b92: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t450;
    *(uint8_t*)0x7fff001fee06 = t451;
    *(uint8_t*)0x7fff001fee05 = t452;
    *(uint8_t*)0x7fff001fee04 = t453;
    *(uint8_t*)0x7fff001fee03 = t454;
    *(uint8_t*)0x7fff001fee02 = t455;
    *(uint8_t*)0x7fff001fee01 = t456;
    *(uint64_t*)0x7fff001fee00 = v5765;

    // 0x180902bd4: mov qword ptr [rbp - 0x78], rsi
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v5831;

    // 0x180902be7: mov qword ptr [rbp - 0x50], rsi
    *(uint8_t*)0x7fff001fede7 = 0x33;
    *(uint8_t*)0x7fff001fede6 = 0x13;
    *(uint8_t*)0x7fff001fede5 = 0x9f;
    *(uint8_t*)0x7fff001fede4 = 0xeb;
    *(uint8_t*)0x7fff001fede3 = 0x6b;
    *(uint8_t*)0x7fff001fede2 = 0x9a;
    *(uint8_t*)0x7fff001fede1 = 0x1c;
    *(uint64_t*)0x7fff001fede0 = v5853;

    // 0x180902c1b: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v5936;

    // 0x180902c29: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t457;
    *(uint8_t*)0x7fff001fedce = t458;
    *(uint8_t*)0x7fff001fedcd = t459;
    *(uint8_t*)0x7fff001fedcc = t460;
    *(uint8_t*)0x7fff001fedcb = t461;
    *(uint8_t*)0x7fff001fedca = t462;
    *(uint8_t*)0x7fff001fedc9 = t463;
    *(uint64_t*)0x7fff001fedc8 = v5958;

    // 0x180902c31: mov qword ptr [rbp - 0x90], r11
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v5977;

    // 0x180902c3c: mov qword ptr [rbp - 0xe8], r11
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v5995;

    // 0x180902c49: mov esi, edi
    *(bytes<0>*)<sym> = t464;

    // 0x180902c4b: and esi, r10d
    *(bytes<0>*)<sym> = t465;

    // 0x180902c4e: mov eax, edi
    *(bytes<0>*)<sym> = t464;

    // 0x180902c50: and eax, 0xb38e
    *(bytes<0>*)<sym> = t466;

    // 0x180902c55: add eax, eax
    *(bytes<0>*)<sym> = t467;

    // 0x180902c57: lea ecx, [rdi + 0x20b38e]
    *(bytes<0>*)<sym> = t468;

    // 0x180902c5d: and ecx, r10d
    *(bytes<0>*)<sym> = t469;

    // 0x180902c60: neg eax
    *(bytes<0>*)<sym> = t470;

    // 0x180902c62: lea r11d, [rdi + rax]
    *(bytes<0>*)<sym> = t471;

    // 0x180902c66: add r11d, 0x20b38e
    *(bytes<0>*)<sym> = t472;

    // 0x180902c6d: and r11d, r10d
    *(bytes<0>*)<sym> = t473;

    // 0x180902c77: mov r12d, r8d
    *(bytes<0>*)<sym> = t474;

    // 0x180902c7a: and r12d, r10d
    *(bytes<0>*)<sym> = t475;

    // 0x180902c84: and r14d, 0x3c394f
    *(bytes<0>*)<sym> = t476;

    // 0x180902c8d: cmp r11d, ecx
    *(bytes<0>*)<sym> = t477;

    // 0x180902c93: cmp ecx, esi
    *(bytes<0>*)<sym> = t478;

    // 0x180902caa: mov qword ptr [r13 + rcx], rsi
    *(uint8_t*)0x7fff001fed57 = t479;
    *(uint8_t*)0x7fff001fed56 = t480;
    *(uint8_t*)0x7fff001fed55 = t481;
    *(uint8_t*)0x7fff001fed54 = t482;
    *(uint8_t*)0x7fff001fed53 = t483;
    *(uint8_t*)0x7fff001fed52 = t484;
    *(uint8_t*)0x7fff001fed51 = t485;
    *(uint64_t*)0x7fff001fed50 = v6147;

    // 0x180902cb6: movups xmmword ptr [rsi + rcx], xmm0
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint8_t*)0x7fff001fed58 = 0x0;
    *(uint128_t*)0x7fff001fed50 = 0x0;

    // 0x180902cba: adc r8d, 0x3e1ca7
    *(bytes<0>*)<sym> = t486;

    // 0x180902ccf: mov qword ptr [r13 + rcx], rsi
    *(uint64_t*)0x7fff001fed50 = v6192;

    // 0x180902cd7: sub ecx, r14d
    *(bytes<0>*)<sym> = t487;

    // 0x180902cda: sub ecx, eax
    *(bytes<0>*)<sym> = t488;

    // 0x180902ce5: and esi, r10d
    *(bytes<0>*)<sym> = t489;

    // 0x180902ce8: and r8d, r10d
    *(bytes<0>*)<sym> = t490;

    // 0x180902cf6: and edi, 0x2873f
    *(bytes<0>*)<sym> = t491;

    // 0x180902cfc: add r14d, eax
    *(bytes<0>*)<sym> = t492;

    // 0x180902cff: neg r14d
    *(bytes<0>*)<sym> = t493;

    // 0x180902d04: test r14d, 0x3fffff
    *(bytes<0>*)<sym> = t494;

    // 0x180902d0e: and ecx, eax
    *(bytes<0>*)<sym> = t495;

    // 0x180902d12: cmp esi, r8d
    *(bytes<0>*)<sym> = t496;

    // 0x180902d18: or eax, ecx
    *(bytes<0>*)<sym> = t497;

    // 0x180902d1a: add eax, edi
    *(bytes<0>*)<sym> = t498;

    // 0x180902d1c: cmp r8d, r12d
    *(bytes<0>*)<sym> = t499;

    // 0x180902d1f: adc r10d, 0
    *(bytes<0>*)<sym> = t500;

    // 0x180902d38: mov qword ptr [rcx + rdi], rsi
    *(uint8_t*)0x7fff001fed57 = 0x60;
    *(uint8_t*)0x7fff001fed56 = 0x29;
    *(uint8_t*)0x7fff001fed55 = 0xdd;
    *(uint8_t*)0x7fff001fed54 = 0x56;
    *(uint8_t*)0x7fff001fed53 = 0x72;
    *(uint8_t*)0x7fff001fed52 = 0x19;
    *(uint8_t*)0x7fff001fed51 = 0xa0;
    *(uint64_t*)0x7fff001fed50 = v6378;

    // 0x180902d3c: sub r10d, eax
    *(bytes<0>*)<sym> = t501;

    // 0x180902d4c: add r10d, 0x9439f
    *(bytes<0>*)<sym> = t502;

    // 0x180902edf: mov qword ptr [rax], rdi
    *(uint8_t*)0x7fff001fee47 = t503;
    *(uint8_t*)0x7fff001fee46 = t504;
    *(uint8_t*)0x7fff001fee45 = t505;
    *(uint8_t*)0x7fff001fee44 = t506;
    *(uint8_t*)0x7fff001fee43 = t507;
    *(uint8_t*)0x7fff001fee42 = t508;
    *(uint8_t*)0x7fff001fee41 = t509;
    *(uint64_t*)0x7fff001fee40 = v6903;

    // 0x180902ee6: mov qword ptr [rax + 8], rdi
    *(uint8_t*)0x7fff001fee4f = t510;
    *(uint8_t*)0x7fff001fee4e = t511;
    *(uint8_t*)0x7fff001fee4d = t512;
    *(uint8_t*)0x7fff001fee4c = t513;
    *(uint8_t*)0x7fff001fee4b = t514;
    *(uint8_t*)0x7fff001fee4a = t515;
    *(uint8_t*)0x7fff001fee49 = t516;
    *(uint64_t*)0x7fff001fee48 = v6916;

    // 0x180902eea: mov qword ptr [rax + 0x78], r13
    *(uint8_t*)0x7fff001feebf = t517;
    *(uint8_t*)0x7fff001feebe = t518;
    *(uint8_t*)0x7fff001feebd = t519;
    *(uint8_t*)0x7fff001feebc = t520;
    *(uint8_t*)0x7fff001feebb = t521;
    *(uint8_t*)0x7fff001feeba = t522;
    *(uint8_t*)0x7fff001feeb9 = t523;
    *(uint64_t*)0x7fff001feeb8 = v6520;

    // 0x180902eee: mov qword ptr [rax + 0x80], rcx
    *(uint8_t*)0x7fff001feec7 = t524;
    *(uint8_t*)0x7fff001feec6 = t525;
    *(uint8_t*)0x7fff001feec5 = t526;
    *(uint8_t*)0x7fff001feec4 = t527;
    *(uint8_t*)0x7fff001feec3 = t528;
    *(uint8_t*)0x7fff001feec2 = t529;
    *(uint8_t*)0x7fff001feec1 = t530;
    *(uint64_t*)0x7fff001feec0 = v6707;

    // 0x180902ef5: mov qword ptr [rax + 0xa0], rdx
    *(uint8_t*)0x7fff001feee7 = t531;
    *(uint8_t*)0x7fff001feee6 = t532;
    *(uint8_t*)0x7fff001feee5 = t533;
    *(uint8_t*)0x7fff001feee4 = t534;
    *(uint8_t*)0x7fff001feee3 = t535;
    *(uint8_t*)0x7fff001feee2 = t536;
    *(uint8_t*)0x7fff001feee1 = t537;
    *(uint64_t*)0x7fff001feee0 = v6849;

    // 0x180902efc: mov qword ptr [rax + 0xb8], r11
    *(uint8_t*)0x7fff001feeff = t538;
    *(uint8_t*)0x7fff001feefe = t539;
    *(uint8_t*)0x7fff001feefd = t540;
    *(uint8_t*)0x7fff001feefc = t541;
    *(uint8_t*)0x7fff001feefb = t542;
    *(uint8_t*)0x7fff001feefa = t543;
    *(uint8_t*)0x7fff001feef9 = t544;
    *(uint64_t*)0x7fff001feef8 = v6546;

    // 0x180902f03: mov qword ptr [rax + 0xf0], rsi
    *(uint8_t*)0x7fff001fef37 = t545;
    *(uint8_t*)0x7fff001fef36 = t546;
    *(uint8_t*)0x7fff001fef35 = t547;
    *(uint8_t*)0x7fff001fef34 = t548;
    *(uint8_t*)0x7fff001fef33 = t549;
    *(uint8_t*)0x7fff001fef32 = t550;
    *(uint8_t*)0x7fff001fef31 = t551;
    *(uint64_t*)0x7fff001fef30 = v6873;

    // 0x18090300a: mov qword ptr [rax + 0xf8], rcx
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x60;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x4;
    *(uint64_t*)0x7fff001fef38 = v7212;

    // 0x18090304a: mov qword ptr [rax + 0x170], r11
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v7294;

    // 0x1809030e8: mov qword ptr [rsi + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t552;
    *(uint8_t*)0x7fff001fefde = t553;
    *(uint8_t*)0x7fff001fefdd = t554;
    *(uint8_t*)0x7fff001fefdc = t555;
    *(uint8_t*)0x7fff001fefdb = t556;
    *(uint8_t*)0x7fff001fefda = t557;
    *(uint8_t*)0x7fff001fefd9 = t558;
    *(uint64_t*)0x7fff001fefd8 = v7473;

    // 0x1803cbc19: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3c;
    *(uint8_t*)0x7fff001fee39 = 0xbc;
    *(uint64_t*)0x7fff001fee38 = 0x1803cbc1e;

    // 0x1803cbc26: call 0x1800e5fce
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3c;
    *(uint8_t*)0x7fff001feff9 = 0xbc;
    *(uint64_t*)0x7fff001feff8 = 0x1803cbc2b;

    // 0x1800e5fce: push r15
    *(uint8_t*)0x7fff001feff7 = t559;
    *(uint8_t*)0x7fff001feff6 = t560;
    *(uint8_t*)0x7fff001feff5 = t561;
    *(uint8_t*)0x7fff001feff4 = t562;
    *(uint8_t*)0x7fff001feff3 = t563;
    *(uint8_t*)0x7fff001feff2 = t564;
    *(uint8_t*)0x7fff001feff1 = t565;
    *(uint64_t*)0x7fff001feff0 = v7636;

    // 0x1800e5fd0: push r14
    *(uint8_t*)0x7fff001fefef = t566;
    *(uint8_t*)0x7fff001fefee = t567;
    *(uint8_t*)0x7fff001fefed = t568;
    *(uint8_t*)0x7fff001fefec = t569;
    *(uint8_t*)0x7fff001fefeb = t570;
    *(uint8_t*)0x7fff001fefea = t571;
    *(uint8_t*)0x7fff001fefe9 = t572;
    *(uint64_t*)0x7fff001fefe8 = v7640;

    // 0x1800e5fd2: push rsi
    *(uint8_t*)0x7fff001fefe7 = t573;
    *(uint8_t*)0x7fff001fefe6 = t574;
    *(uint8_t*)0x7fff001fefe5 = t575;
    *(uint8_t*)0x7fff001fefe4 = t576;
    *(uint8_t*)0x7fff001fefe3 = t577;
    *(uint8_t*)0x7fff001fefe2 = t578;
    *(uint8_t*)0x7fff001fefe1 = t579;
    *(uint64_t*)0x7fff001fefe0 = v7656;

    // 0x1800e5fd3: push rdi
    *(uint8_t*)0x7fff001fefdf = t580;
    *(uint8_t*)0x7fff001fefde = t581;
    *(uint8_t*)0x7fff001fefdd = t582;
    *(uint8_t*)0x7fff001fefdc = t583;
    *(uint8_t*)0x7fff001fefdb = t584;
    *(uint8_t*)0x7fff001fefda = t585;
    *(uint8_t*)0x7fff001fefd9 = t586;
    *(uint64_t*)0x7fff001fefd8 = v7614;

    // 0x1800e5fd4: push rbx
    *(uint8_t*)0x7fff001fefd7 = t587;
    *(uint8_t*)0x7fff001fefd6 = t588;
    *(uint8_t*)0x7fff001fefd5 = t589;
    *(uint8_t*)0x7fff001fefd4 = t590;
    *(uint8_t*)0x7fff001fefd3 = t591;
    *(uint8_t*)0x7fff001fefd2 = t592;
    *(uint8_t*)0x7fff001fefd1 = t593;
    *(uint64_t*)0x7fff001fefd0 = v7648;

    // 0x1800e6008: mov qword ptr [rsi], 0
    *(uint8_t*)0x8f = 0x0;
    *(uint8_t*)0x8e = 0x0;
    *(uint8_t*)0x8d = 0x0;
    *(uint8_t*)0x8c = 0x0;
    *(uint8_t*)0x8b = 0x0;
    *(uint8_t*)0x8a = 0x0;
    *(uint8_t*)0x89 = 0x0;
    *(uint64_t*)0x88 = 0x0;

    // 0x1800e6099: call r9
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x80;
    *(uint8_t*)0x7fff001fefaa = 0xe;
    *(uint8_t*)0x7fff001fefa9 = 0x60;
    *(uint64_t*)0x7fff001fefa8 = 0x1800e609c;

    // 0x570831f3d3a79980: add byte ptr [rax], al
    *(uint8_t*)0x2e1e710f0b00aed9 = t594;
    *(uint8_t*)0x2e1e710f0b00aed9 = t594;

    // 0x570831f3d3a79982: add byte ptr [rax], al
    *(uint8_t*)0x2e1e710f0b00aed9 = t595;
    *(uint8_t*)0x2e1e710f0b00aed9 = t595;

    // 0x570831f3d3a79984: add byte ptr [rax], al
    *(uint8_t*)0x2e1e710f0b00aed9 = t596;
    *(uint8_t*)0x2e1e710f0b00aed9 = t596;

    // 0x570831f3d3a79986: add byte ptr [rax], al
    *(uint8_t*)0x2e1e710f0b00aed9 = t597;
    *(uint8_t*)0x2e1e710f0b00aed9 = t597;

    // 0x570831f3d3a79988: add byte ptr [rax], al
    *(uint8_t*)0x2e1e710f0b00aed9 = t598;
    *(uint8_t*)0x2e1e710f0b00aed9 = t598;

    // 0x570831f3d3a7998a: add byte ptr [rax], al
    *(uint8_t*)0x2e1e710f0b00aed9 = t599;
    *(uint8_t*)0x2e1e710f0b00aed9 = t599;

    // 0x570831f3d3a7998c: add byte ptr [rax], al
    *(uint8_t*)0x2e1e710f0b00aed9 = t600;
    *(uint8_t*)0x2e1e710f0b00aed9 = t600;

    // 0x570831f3d3a7998e: add byte ptr [rax], al
    *(uint8_t*)0x2e1e710f0b00aed9 = t601;
    *(uint8_t*)0x2e1e710f0b00aed9 = t601;

    // 0x570831f3d3a79990: add byte ptr [rax], al
    *(uint8_t*)0x2e1e710f0b00aed9 = t602;
    *(uint8_t*)0x2e1e710f0b00aed9 = t602;

    // 0x570831f3d3a79992: add byte ptr [rax], al
    *(uint8_t*)0x2e1e710f0b00aed9 = t603;
    *(uint8_t*)0x2e1e710f0b00aed9 = t603;

    // 0x570831f3d3a79994: add byte ptr [rax], al
    *(uint8_t*)0x2e1e710f0b00aed9 = t604;
    *(uint8_t*)0x2e1e710f0b00aed9 = t604;

    // 0x570831f3d3a79996: add byte ptr [rax], al
    *(uint8_t*)0x2e1e710f0b00aed9 = t605;
    *(uint8_t*)0x2e1e710f0b00aed9 = t605;

    // 0x570831f3d3a79998: add byte ptr [rax], al
    *(uint8_t*)0x2e1e710f0b00aed9 = t606;
    *(uint8_t*)0x2e1e710f0b00aed9 = t606;

    // 0x570831f3d3a7999a: add byte ptr [rax], al
    *(uint8_t*)0x2e1e710f0b00aed9 = t607;
    *(uint8_t*)0x2e1e710f0b00aed9 = t607;

    // 0x570831f3d3a7999c: add byte ptr [rax], al
    *(uint8_t*)0x2e1e710f0b00aed9 = t608;
    *(uint8_t*)0x2e1e710f0b00aed9 = t608;

    // 0x570831f3d3a7999e: add byte ptr [rax], al
    *(uint8_t*)0x2e1e710f0b00aed9 = t609;
    *(uint8_t*)0x2e1e710f0b00aed9 = t609;

    // 0x570831f3d3a799a0: add byte ptr [rax], al
    *(uint8_t*)0x2e1e710f0b00aed9 = t610;
    *(uint8_t*)0x2e1e710f0b00aed9 = t610;

    // 0x570831f3d3a799a2: add byte ptr [rax], al
    *(uint8_t*)0x2e1e710f0b00aed9 = t611;
    *(uint8_t*)0x2e1e710f0b00aed9 = t611;

    // 0x570831f3d3a799a4: add byte ptr [rax], al
    *(uint8_t*)0x2e1e710f0b00aed9 = t612;
    *(uint8_t*)0x2e1e710f0b00aed9 = t612;

    // 0x570831f3d3a799a6: add byte ptr [rax], al
    *(uint8_t*)0x2e1e710f0b00aed9 = t613;
    *(uint8_t*)0x2e1e710f0b00aed9 = t613;

    // 0x570831f3d3a799a8: add byte ptr [rax], al
    *(uint8_t*)0x2e1e710f0b00aed9 = t614;
    *(uint8_t*)0x2e1e710f0b00aed9 = t614;

    // 0x570831f3d3a799aa: add byte ptr [rax], al
    *(uint8_t*)0x2e1e710f0b00aed9 = t615;
    *(uint8_t*)0x2e1e710f0b00aed9 = t615;

    // 0x570831f3d3a799ac: add byte ptr [rax], al
    *(uint8_t*)0x2e1e710f0b00aed9 = t616;
    *(uint8_t*)0x2e1e710f0b00aed9 = t616;

    // 0x570831f3d3a799ae: add byte ptr [rax], al
    *(uint8_t*)0x2e1e710f0b00aed9 = t617;
    *(uint8_t*)0x2e1e710f0b00aed9 = t617;

    // 0x570831f3d3a799b0: add byte ptr [rax], al
    *(uint8_t*)0x2e1e710f0b00aed9 = t618;
    *(uint8_t*)0x2e1e710f0b00aed9 = t618;

    // 0x570831f3d3a799b2: add byte ptr [rax], al
    *(uint8_t*)0x2e1e710f0b00aed9 = t619;
    *(uint8_t*)0x2e1e710f0b00aed9 = t619;

    // 0x570831f3d3a799b4: add byte ptr [rax], al
    *(uint8_t*)0x2e1e710f0b00aed9 = t620;
    *(uint8_t*)0x2e1e710f0b00aed9 = t620;

    // 0x570831f3d3a799b6: add byte ptr [rax], al
    *(uint8_t*)0x2e1e710f0b00aed9 = t621;
    *(uint8_t*)0x2e1e710f0b00aed9 = t621;

    // 0x570831f3d3a799b8: add byte ptr [rax], al
    *(uint8_t*)0x2e1e710f0b00aed9 = t622;
    *(uint8_t*)0x2e1e710f0b00aed9 = t622;

    // 0x570831f3d3a799ba: add byte ptr [rax], al
    *(uint8_t*)0x2e1e710f0b00aed9 = t623;
    *(uint8_t*)0x2e1e710f0b00aed9 = t623;

    // 0x570831f3d3a799bc: add byte ptr [rax], al
    *(uint8_t*)0x2e1e710f0b00aed9 = t624;
    *(uint8_t*)0x2e1e710f0b00aed9 = t624;

    // 0x570831f3d3a799be: add byte ptr [rax], al
    *(uint8_t*)0x2e1e710f0b00aed9 = t625;
    *(uint8_t*)0x2e1e710f0b00aed9 = t625;

    // 0x570831f3d3a799c0: add byte ptr [rax], al
    *(uint8_t*)0x2e1e710f0b00aed9 = t626;
    *(uint8_t*)0x2e1e710f0b00aed9 = t626;

    // 0x570831f3d3a799c2: add byte ptr [rax], al
    *(uint8_t*)0x2e1e710f0b00aed9 = t627;
    *(uint8_t*)0x2e1e710f0b00aed9 = t627;

    // 0x570831f3d3a799c4: add byte ptr [rax], al
    *(uint8_t*)0x2e1e710f0b00aed9 = t628;
    *(uint8_t*)0x2e1e710f0b00aed9 = t628;

    // 0x570831f3d3a799c6: add byte ptr [rax], al
    *(uint8_t*)0x2e1e710f0b00aed9 = t629;
    *(uint8_t*)0x2e1e710f0b00aed9 = t629;

    // 0x570831f3d3a799c8: add byte ptr [rax], al
    *(uint8_t*)0x2e1e710f0b00aed9 = t630;
    *(uint8_t*)0x2e1e710f0b00aed9 = t630;

    // 0x570831f3d3a799ca: add byte ptr [rax], al
    *(uint8_t*)0x2e1e710f0b00aed9 = t631;
    *(uint8_t*)0x2e1e710f0b00aed9 = t631;

    // 0x570831f3d3a799cc: add byte ptr [rax], al
    *(uint8_t*)0x2e1e710f0b00aed9 = t632;
    *(uint8_t*)0x2e1e710f0b00aed9 = t632;

    // 0x570831f3d3a799ce: add byte ptr [rax], al
    *(uint8_t*)0x2e1e710f0b00aed9 = t633;
    *(uint8_t*)0x2e1e710f0b00aed9 = t633;

    // 0x570831f3d3a799d0: add byte ptr [rax], al
    *(uint8_t*)0x2e1e710f0b00aed9 = t634;
    *(uint8_t*)0x2e1e710f0b00aed9 = t634;

    // 0x570831f3d3a799d2: add byte ptr [rax], al
    *(uint8_t*)0x2e1e710f0b00aed9 = t635;
    *(uint8_t*)0x2e1e710f0b00aed9 = t635;

    // 0x570831f3d3a799d4: add byte ptr [rax], al
    *(uint8_t*)0x2e1e710f0b00aed9 = t636;
    *(uint8_t*)0x2e1e710f0b00aed9 = t636;
```
