# Devirtualized pseudocode — chain driver_1404297b0

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1404297b0` |
| seed | `0x15adc1ea3a6c085e` |
| insns_emulated | `1483` |
| expected_insns | `1352` |
| halt_reason | `cpu_fault=1 (disasm='div r8' va=0x140097e22)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x140097e22` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1328 |
| raw mem_writes | 1609 |
| stmts after lifting | 2937 |
| constant-only writes before fold | 1856 |
| constant-only writes after fold  | 1856 |
| byte-stores coalesced | 157 |
| stmts killed by DCE | 1010 |
| CSE duplicate RHS avoided | 14 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.07 |

## Final register state (meta.final_regs)

```
   rax = 0xffffffffffffffff
   rcx = 0x1
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fef90
   rip = 0x140097e22
```

## CSE common sub-expressions

```
    t1 = (v3181 + v2055)
    t2 = (v4377 - v4379)
    t3 = (v5561 ^ v5557)
    t4 = (v5563 * v5557)
    t5 = (v5574 >> 0x3c)
    t6 = (v5600 >> 0x20)
    t7 = zext<?>(v5611)
    t8 = (v5604 >> (zext<64>(extract<7:0>(v5576)) & 0x3f))
    t9 = (v5642 ^ v5640)
   t10 = (v5644 * v5640)
   t11 = (v5655 >> 0x3c)
   t12 = (v5664 >> 0x20)
   t13 = zext<?>(v5675)
   t14 = (v5668 >> (zext<64>(extract<7:0>(v5657)) & 0x3f))
   t15 = (v5614 ^ v5570)
   t16 = (v5685 * v5557)
   t17 = (v5678 ^ v5651)
   t18 = (v5696 * v5640)
   t19 = (v5709 ^ v5707)
   t20 = (v5711 * v5707)
   t21 = (v5722 >> 0x3c)
   t22 = (v5731 >> 0x20)
   t23 = zext<?>(v5742)
   t24 = (v5735 >> (zext<64>(extract<7:0>(v5724)) & 0x3f))
   t25 = (v5745 ^ v5718)
   t26 = (v5752 * v5707)
   t27 = (v5759 ^ v5703)
   t28 = (v5770 ^ v5763)
   t29 = (v5781 ^ v5779)
   t30 = (v5785 * v5779)
   t31 = (v5796 >> 0x3c)
   t32 = (v5805 >> 0x20)
   t33 = zext<?>(v5816)
   t34 = (v5809 >> (zext<64>(extract<7:0>(v5798)) & 0x3f))
   t35 = (v5819 ^ v5792)
   t36 = (v5826 * v5779)
   t37 = (v5833 ^ v5703)
   t38 = (v5844 ^ v5837)
   t39 = (v5692 ^ v5703)
   t40 = (v5918 + v5900)
   t41 = (v5846 | v5772)
   t42 = concat(0x0, ((v5940 == 1) ? 0x1 : 0x0))
   t43 = (v5946 ^ v5944)
   t44 = (v5948 * v5944)
   t45 = (v5959 >> 0x3c)
   t46 = (v5968 >> 0x20)
   t47 = zext<?>(v5979)
   t48 = (v5972 >> (zext<64>(extract<7:0>(v5961)) & 0x3f))
   t49 = (v5982 ^ v5955)
   t50 = (v5989 * v5944)
   t51 = (v5996 ^ v5703)
   t52 = concat(0x0, ((v6022 == 1) ? 0x1 : 0x0))
   t53 = zext<?>(v6072)
   t54 = (v5920 * v6073)
   t55 = (v6161 - v6157)
   t56 = (v6540 - v6532)
   t57 = (v6594 + v6542)
   t58 = (v6608 - v6532)
   t59 = (v6637 - v6532)
   t60 = (v6751 + v6686)
   t61 = (v6772 - v6532)
   t62 = (v6905 + v6849)
   t63 = (v7355 - v6532)
   t64 = (v7401 + v7393)
   t65 = (v6532 + v3219)
   t66 = (v7451 + v7443)
   t67 = (v7717 * v7727)
   t68 = (v7874 - v7786)
   t69 = -(v7786)
   t70 = (v7867 - v7786)
   t71 = (v7948 + v7940)
   t72 = (v8030 - v7609)
   t73 = (v8040 + v8032)
   t74 = (v8059 * v8042)
   t75 = (v8065 - v8061)
   t76 = (v8081 + v8073)
   t77 = (v8042 - v8061)
   t78 = (v8061 + v7609)
   t79 = (v8190 + v8182)
   t80 = (v8225 - v8227)
   t81 = (v8237 + v8229)
   t82 = (v8239 * v8125)
   t83 = (v8249 + v8257)
   t84 = (v8294 * v7727)
   t85 = (v8312 + v3284)
   t86 = (v8320 - v8302)
   t87 = (v8328 + v8336)
   t88 = (v8310 + v8302)
   t89 = (v8356 - v8354)
   t90 = (v8380 + v8372)
   t91 = (v8302 + v2967)
   t92 = (v8052 * v8518)
   t93 = (v8538 - v8526)
   t94 = (v8554 + v8546)
   t95 = (v8518 - v8526)
   t96 = (v8125 * v3200)
   t97 = (v8706 + v4356)
   t98 = (v8805 + v8803)
   t99 = (v8807 + v8795)
  t100 = (v8823 * v8803)
  t101 = (v8831 + v8825)
  t102 = (v8849 * v8815)
  t103 = (v8839 - v8851)
  t104 = (v8815 - v8851)
  t105 = (v8851 + v3972)
  t106 = (v9142 - v9144)
  t107 = (v9166 * v8982)
  t108 = (v9168 + v9174)
  t109 = (v9158 + v9194)
  t110 = (v9198 - v9196)
  t111 = (v9222 + v9214)
  t112 = (v9331 - v9158)
  t113 = (v9351 + v9349)
  t114 = (v9361 - v9158)
  t115 = (v9393 + v9385)
  t116 = (v9419 + v9411)
  t117 = (v9483 * v9172)
  t118 = (v9497 + v9489)
  t119 = (v9519 + v9511)
  t120 = (v9533 + v9541)
  t121 = (v9485 + v3297)
  t122 = (v9603 + v9595)
  t123 = (v9605 + v7476)
  t124 = (v9787 * v9785)
  t125 = (v9793 >> 0x20)
  t126 = (v9802 >> 0x3c)
  t127 = (v9795 >> (zext<64>(extract<7:0>(v9804)) & 0x3f))
  t128 = (v9811 ^ v9789)
  t129 = (v9820 * v9785)
  t130 = (v9827 ^ v9781)
  t131 = (v9783 << 0x30)
  t132 = (v9838 | v9677)
  t133 = (v9852 * v9831)
  t134 = -(v9854)
  t135 = (v9870 * v9831)
  t136 = (v9876 ^ v9781)
  t137 = (v9878 ^ v9872)
  t138 = (v9892 * v9831)
  t139 = (v9898 - v9894)
  t140 = (v9964 * v9962)
  t141 = (v9970 >> 0x20)
  t142 = (v9979 >> 0x3c)
  t143 = (v9972 >> (zext<64>(extract<7:0>(v9981)) & 0x3f))
  t144 = (v9988 ^ v9966)
  t145 = (v9995 * v9962)
  t146 = (v10002 ^ v9960)
  t147 = (v10013 * v10006)
  t148 = (v10019 ^ v10015)
  t149 = (v10028 * v10006)
  t150 = (v10034 ^ v10030)
  t151 = (v10043 * v10006)
  t152 = (v10049 ^ v10045)
  t153 = (v10068 * v9958)
  t154 = extract<127:64>((zext<?>(v10068) * zext<?>(v9958)))
  t155 = extract<63:0>(bvudiv(concat(v10071, v10070), 0x0))
  t156 = extract<63:0>(bvurem(concat(v10071, v10070), 0x0))
  t157 = extract<63:56>(v2048)
  t158 = extract<55:48>(v2048)
  t159 = extract<47:40>(v2048)
  t160 = extract<39:32>(v2048)
  t161 = extract<31:24>(v2048)
  t162 = extract<23:16>(v2048)
  t163 = extract<15:8>(v2048)
  t164 = extract<63:56>(v2050)
  t165 = extract<55:48>(v2050)
  t166 = extract<47:40>(v2050)
  t167 = extract<39:32>(v2050)
  t168 = extract<31:24>(v2050)
  t169 = extract<23:16>(v2050)
  t170 = extract<15:8>(v2050)
  t171 = extract<63:56>(v2054)
  t172 = extract<55:48>(v2054)
  t173 = extract<47:40>(v2054)
  t174 = extract<39:32>(v2054)
  t175 = extract<31:24>(v2054)
  t176 = extract<23:16>(v2054)
  t177 = extract<15:8>(v2054)
  t178 = extract<63:56>(v2058)
  t179 = extract<55:48>(v2058)
  t180 = extract<47:40>(v2058)
  t181 = extract<39:32>(v2058)
  t182 = extract<31:24>(v2058)
  t183 = extract<23:16>(v2058)
  t184 = extract<15:8>(v2058)
  t185 = extract<63:56>(v2056)
  t186 = extract<55:48>(v2056)
  t187 = extract<47:40>(v2056)
  t188 = extract<39:32>(v2056)
  t189 = extract<31:24>(v2056)
  t190 = extract<23:16>(v2056)
  t191 = extract<15:8>(v2056)
  t192 = extract<63:56>(v2051)
  t193 = extract<55:48>(v2051)
  t194 = extract<47:40>(v2051)
  t195 = extract<39:32>(v2051)
  t196 = extract<31:24>(v2051)
  t197 = extract<23:16>(v2051)
  t198 = extract<15:8>(v2051)
  t199 = extract<63:56>(v2053)
  t200 = extract<55:48>(v2053)
  t201 = extract<47:40>(v2053)
  t202 = extract<39:32>(v2053)
  t203 = extract<31:24>(v2053)
  t204 = extract<23:16>(v2053)
  t205 = extract<15:8>(v2053)
  t206 = extract<63:56>(v2055)
  t207 = extract<55:48>(v2055)
  t208 = extract<47:40>(v2055)
  t209 = extract<39:32>(v2055)
  t210 = extract<31:24>(v2055)
  t211 = extract<23:16>(v2055)
  t212 = extract<15:8>(v2055)
  t213 = extract<63:56>(v2057)
  t214 = extract<55:48>(v2057)
  t215 = extract<47:40>(v2057)
  t216 = extract<39:32>(v2057)
  t217 = extract<31:24>(v2057)
  t218 = extract<23:16>(v2057)
  t219 = extract<15:8>(v2057)
  t220 = extract<63:56>(v2403)
  t221 = extract<55:48>(v2403)
  t222 = extract<47:40>(v2403)
  t223 = extract<39:32>(v2403)
  t224 = extract<31:24>(v2403)
  t225 = extract<23:16>(v2403)
  t226 = extract<15:8>(v2403)
  t227 = extract<63:56>(v2059)
  t228 = extract<55:48>(v2059)
  t229 = extract<47:40>(v2059)
  t230 = extract<39:32>(v2059)
  t231 = extract<31:24>(v2059)
  t232 = extract<23:16>(v2059)
  t233 = extract<15:8>(v2059)
  t234 = extract<63:56>(v2049)
  t235 = extract<55:48>(v2049)
  t236 = extract<47:40>(v2049)
  t237 = extract<39:32>(v2049)
  t238 = extract<31:24>(v2049)
  t239 = extract<23:16>(v2049)
  t240 = extract<15:8>(v2049)
  t241 = extract<63:56>(v3200)
  t242 = extract<55:48>(v3200)
  t243 = extract<47:40>(v3200)
  t244 = extract<39:32>(v3200)
  t245 = extract<31:24>(v3200)
  t246 = extract<23:16>(v3200)
  t247 = extract<15:8>(v3200)
  t248 = extract<63:56>(v3232)
  t249 = extract<55:48>(v3232)
  t250 = extract<47:40>(v3232)
  t251 = extract<39:32>(v3232)
  t252 = extract<31:24>(v3232)
  t253 = extract<23:16>(v3232)
  t254 = extract<15:8>(v3232)
  t255 = extract<63:56>(v3245)
  t256 = extract<55:48>(v3245)
  t257 = extract<47:40>(v3245)
  t258 = extract<39:32>(v3245)
  t259 = extract<31:24>(v3245)
  t260 = extract<23:16>(v3245)
  t261 = extract<15:8>(v3245)
  t262 = extract<63:56>(v3271)
  t263 = extract<55:48>(v3271)
  t264 = extract<47:40>(v3271)
  t265 = extract<39:32>(v3271)
  t266 = extract<31:24>(v3271)
  t267 = extract<23:16>(v3271)
  t268 = extract<15:8>(v3271)
  t269 = extract<63:56>(v3284)
  t270 = extract<55:48>(v3284)
  t271 = extract<47:40>(v3284)
  t272 = extract<39:32>(v3284)
  t273 = extract<31:24>(v3284)
  t274 = extract<23:16>(v3284)
  t275 = extract<15:8>(v3284)
  t276 = extract<63:56>(v3310)
  t277 = extract<55:48>(v3310)
  t278 = extract<47:40>(v3310)
  t279 = extract<39:32>(v3310)
  t280 = extract<31:24>(v3310)
  t281 = extract<23:16>(v3310)
  t282 = extract<15:8>(v3310)
  t283 = extract<63:56>(v3336)
  t284 = extract<55:48>(v3336)
  t285 = extract<47:40>(v3336)
  t286 = extract<39:32>(v3336)
  t287 = extract<31:24>(v3336)
  t288 = extract<23:16>(v3336)
  t289 = extract<15:8>(v3336)
  t290 = extract<63:56>(v3362)
  t291 = extract<55:48>(v3362)
  t292 = extract<47:40>(v3362)
  t293 = extract<39:32>(v3362)
  t294 = extract<31:24>(v3362)
  t295 = extract<23:16>(v3362)
  t296 = extract<15:8>(v3362)
  t297 = extract<63:56>(v3401)
  t298 = extract<55:48>(v3401)
  t299 = extract<47:40>(v3401)
  t300 = extract<39:32>(v3401)
  t301 = extract<31:24>(v3401)
  t302 = extract<23:16>(v3401)
  t303 = extract<15:8>(v3401)
  t304 = extract<31:0>(v5576)
  t305 = extract<31:0>(v5657)
  t306 = extract<31:0>(v5724)
  t307 = extract<31:0>(v5798)
  t308 = extract<63:56>(v5900)
  t309 = extract<55:48>(v5900)
  t310 = extract<47:40>(v5900)
  t311 = extract<39:32>(v5900)
  t312 = extract<31:24>(v5900)
  t313 = extract<23:16>(v5900)
  t314 = extract<15:8>(v5900)
  t315 = extract<31:0>(v5961)
  t316 = (v6000 - v6007)
  t317 = (extract<31:0>(v6024) & extract<31:0>(v5942))
  t318 = extract<63:56>(v6073)
  t319 = extract<55:48>(v6073)
  t320 = extract<47:40>(v6073)
  t321 = extract<39:32>(v6073)
  t322 = extract<31:24>(v6072)
  t323 = extract<23:16>(v6072)
  t324 = extract<15:8>(v6072)
  t325 = extract<63:56>(v7048)
  t326 = extract<55:48>(v7048)
  t327 = extract<47:40>(v7048)
  t328 = extract<39:32>(v7048)
  t329 = extract<31:24>(v7048)
  t330 = extract<23:16>(v7048)
  t331 = extract<15:8>(v7048)
  t332 = extract<63:56>(v7476)
  t333 = extract<55:48>(v7476)
  t334 = extract<47:40>(v7476)
  t335 = extract<39:32>(v7476)
  t336 = extract<31:24>(v7476)
  t337 = extract<23:16>(v7476)
  t338 = extract<15:8>(v7476)
  t339 = extract<63:56>(v7702)
  t340 = extract<55:48>(v7702)
  t341 = extract<47:40>(v7702)
  t342 = extract<39:32>(v7702)
  t343 = extract<31:24>(v7702)
  t344 = extract<23:16>(v7702)
  t345 = extract<15:8>(v7702)
  t346 = extract<63:56>(v8006)
  t347 = extract<55:48>(v8006)
  t348 = extract<47:40>(v8006)
  t349 = extract<39:32>(v8006)
  t350 = extract<31:24>(v8006)
  t351 = extract<23:16>(v8006)
  t352 = extract<15:8>(v8006)
  t353 = extract<63:56>(v7996)
  t354 = extract<55:48>(v7996)
  t355 = extract<47:40>(v7996)
  t356 = extract<39:32>(v7996)
  t357 = extract<31:24>(v7996)
  t358 = extract<23:16>(v7996)
  t359 = extract<15:8>(v7996)
  t360 = extract<63:56>(v8206)
  t361 = extract<55:48>(v8206)
  t362 = extract<47:40>(v8206)
  t363 = extract<39:32>(v8206)
  t364 = extract<31:24>(v8206)
  t365 = extract<23:16>(v8206)
  t366 = extract<15:8>(v8206)
  t367 = extract<63:56>(v8261)
  t368 = extract<55:48>(v8261)
  t369 = extract<47:40>(v8261)
  t370 = extract<39:32>(v8261)
  t371 = extract<31:24>(v8261)
  t372 = extract<23:16>(v8261)
  t373 = extract<15:8>(v8261)
  t374 = extract<63:56>(v8438)
  t375 = extract<55:48>(v8438)
  t376 = extract<47:40>(v8438)
  t377 = extract<39:32>(v8438)
  t378 = extract<31:24>(v8438)
  t379 = extract<23:16>(v8438)
  t380 = extract<15:8>(v8438)
  t381 = extract<63:56>(v8604)
  t382 = extract<55:48>(v8604)
  t383 = extract<47:40>(v8604)
  t384 = extract<39:32>(v8604)
  t385 = extract<31:24>(v8604)
  t386 = extract<23:16>(v8604)
  t387 = extract<15:8>(v8604)
  t388 = extract<63:56>(v8710)
  t389 = extract<55:48>(v8710)
  t390 = extract<47:40>(v8710)
  t391 = extract<39:32>(v8710)
  t392 = extract<31:24>(v8710)
  t393 = extract<23:16>(v8710)
  t394 = extract<15:8>(v8710)
  t395 = extract<63:56>(v8760)
  t396 = extract<55:48>(v8760)
  t397 = extract<47:40>(v8760)
  t398 = extract<39:32>(v8760)
  t399 = extract<31:24>(v8760)
  t400 = extract<23:16>(v8760)
  t401 = extract<15:8>(v8760)
  t402 = extract<63:56>(v8905)
  t403 = extract<55:48>(v8905)
  t404 = extract<47:40>(v8905)
  t405 = extract<39:32>(v8905)
  t406 = extract<31:24>(v8905)
  t407 = extract<23:16>(v8905)
  t408 = extract<15:8>(v8905)
  t409 = extract<63:56>(v9435)
  t410 = extract<55:48>(v9435)
  t411 = extract<47:40>(v9435)
  t412 = extract<39:32>(v9435)
  t413 = extract<31:24>(v9435)
  t414 = extract<23:16>(v9435)
  t415 = extract<15:8>(v9435)
  t416 = extract<63:56>(v9659)
  t417 = extract<55:48>(v9659)
  t418 = extract<47:40>(v9659)
  t419 = extract<39:32>(v9659)
  t420 = extract<31:24>(v9659)
  t421 = extract<23:16>(v9659)
  t422 = extract<15:8>(v9659)
  t423 = extract<63:56>(v9667)
  t424 = extract<55:48>(v9667)
  t425 = extract<47:40>(v9667)
  t426 = extract<39:32>(v9667)
  t427 = extract<31:24>(v9667)
  t428 = extract<23:16>(v9667)
  t429 = extract<15:8>(v9667)
  t430 = extract<63:56>(v9699)
  t431 = extract<55:48>(v9699)
  t432 = extract<47:40>(v9699)
  t433 = extract<39:32>(v9699)
  t434 = extract<31:24>(v9699)
  t435 = extract<23:16>(v9699)
  t436 = extract<15:8>(v9699)
  t437 = extract<63:56>(v9697)
  t438 = extract<55:48>(v9697)
  t439 = extract<47:40>(v9697)
  t440 = extract<39:32>(v9697)
  t441 = extract<31:24>(v9697)
  t442 = extract<23:16>(v9697)
  t443 = extract<15:8>(v9697)
  t444 = extract<63:56>(v9781)
  t445 = extract<55:48>(v9781)
  t446 = extract<47:40>(v9781)
  t447 = extract<39:32>(v9781)
  t448 = extract<31:24>(v9781)
  t449 = extract<23:16>(v9781)
  t450 = extract<15:8>(v9781)
  t451 = extract<63:56>(v9831)
  t452 = extract<55:48>(v9831)
  t453 = extract<47:40>(v9831)
  t454 = extract<39:32>(v9831)
  t455 = extract<31:24>(v9831)
  t456 = extract<23:16>(v9831)
  t457 = extract<15:8>(v9831)
  t458 = (v10036 & v10021)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1426e7217: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140a7f5ea: mov rbp, rsp
    rbp = v2770;

    // 0x140a7f5f4: mov rbx, r12
    rbx = v2673;

    // 0x140a7f5f7: mov rdx, qword ptr [r12 + 0xa8]
    rdx = v2315;

    // 0x140a7f5ff: mov rsi, qword ptr [r12 + 0xf0]
    rsi = v2406;

    // 0x140a7f60e: mov r14, qword ptr [r12 + 0x198]
    r14 = v2731;

    // 0x140a7f623: mov rcx, rax
    rcx = v2813;

    // 0x140a7f62b: mov r9, rax
    r9 = v2824;

    // 0x140a7f62e: mov rax, rdx
    rax = v2794;

    // 0x140a7f652: mov rdi, rcx
    rdi = v2820;

    // 0x140a7f660: mov r8, rsi
    r8 = v2866;

    // 0x140a7f66e: mov r12, r9
    r12 = v2831;

    // 0x140a7f684: mov r9, rsi
    r9 = v2925;

    // 0x140a7f695: sub rcx, rax
    rcx = v2939;

    // 0x140a7f69c: mov r15, r9
    r15 = v2927;

    // 0x140a7f6ac: mov r13, rdx
    r13 = v2794;

    // 0x140a7f6b9: add rax, r8
    rax = v2967;

    // 0x140a7f6df: mov r9, rdi
    r9 = v3023;

    // 0x140a7f6ed: mov r10, rdx
    r10 = v3044;

    // 0x140a7f71c: sub rdi, r8
    rdi = v3090;

    // 0x140a7f722: add rdx, r8
    rdx = v3106;

    // 0x140a7f729: add rdx, rdi
    rdx = v3114;

    // 0x140a7f766: add r8, qword ptr [rbx + 0x100]
    r8 = t1;

    // 0x140a7f774: mov r8, qword ptr [rbx]
    r8 = v2710;

    // 0x140a7f77e: mov r8, qword ptr [rbx + 8]
    r8 = v2048;

    // 0x140a7f789: mov r8, qword ptr [rbx + 0x30]
    r8 = v2050;

    // 0x140a7f79c: mov r8, qword ptr [rbx + 0x50]
    r8 = v2054;

    // 0x140a7f7a7: mov rdi, qword ptr [rbx + 0x88]
    rdi = v2058;

    // 0x140a7f7b2: mov rdi, qword ptr [rbx + 0xc0]
    rdi = v2390;

    // 0x140a7f7bd: mov r8, qword ptr [rbx + 0xe8]
    r8 = v2051;

    // 0x140a7f7d9: mov r8, qword ptr [rbx + 0x120]
    r8 = v2057;

    // 0x140a7f7f5: mov r10, qword ptr [rbx + 0x150]
    r10 = v2403;

    // 0x140a7f81f: mov r8, qword ptr [rbx + 0x170]
    r8 = v2049;

    // 0x140a7f880: sub rcx, r8
    rcx = v3514;

    // 0x140a7f88a: add rax, r8
    rax = v3541;

    // 0x140a7f895: add rax, rcx
    rax = v3549;

    // 0x140a7f8e2: sub rcx, rdx
    rcx = v3653;

    // 0x140a7f8e8: add rax, rdx
    rax = v3669;

    // 0x140a7f8ef: add rax, rcx
    rax = v3677;

    // 0x140a7f90e: mov r8, r11
    r8 = v2856;

    // 0x140a7f926: mov r10, r11
    r10 = v3737;

    // 0x140a7f929: xor r10, rbx
    r10 = v3739;

    // 0x140a7f930: mov rax, r10
    rax = v3750;

    // 0x140a7f946: mov r15, r10
    r15 = v3750;

    // 0x140a7f96e: mov rax, r11
    rax = v3737;

    // 0x140a7f971: xor rax, r9
    rax = v3825;

    // 0x140a7f978: mov r13, rax
    r13 = v3836;

    // 0x140a7f97f: mov r8, rax
    r8 = v3836;

    // 0x140a7f9c3: mov rdi, qword ptr [rbp - 0x28]
    rdi = v2856;

    // 0x140a7f9cb: mov r9, qword ptr [rbp - 0x40]
    r9 = v2906;

    // 0x140a7f9d6: sub rsi, r10
    rsi = v3942;

    // 0x140a7f9f6: add r10, rax
    r10 = v3972;

    // 0x140a7f9f9: mov r14, qword ptr [rbp - 0x10]
    r14 = v3162;

    // 0x140a7fa07: mov rdi, r8
    rdi = v3887;

    // 0x140a7fa2e: mov r13, r11
    r13 = v3737;

    // 0x140a7fa35: xor r11, r8
    r11 = v4050;

    // 0x140a7fa3c: mov rax, r11
    rax = v4072;

    // 0x140a7fa43: mov r15, r11
    r15 = v4072;

    // 0x140a7fa7b: mov r11, rcx
    r11 = v4172;

    // 0x140a7fa8f: mov r8, r13
    r8 = v4052;

    // 0x140a7fa92: xor r8, rax
    r8 = v4187;

    // 0x140a7fa99: mov rsi, r8
    rsi = v4198;

    // 0x140a7faa0: mov r10, r8
    r10 = v4198;

    // 0x140a7fad6: mov rdi, qword ptr [rbp - 0x30]
    rdi = v3142;

    // 0x140a7fadd: sub rdx, r14
    rdx = v4286;

    // 0x140a7fafc: add rcx, r12
    rcx = v4304;

    // 0x140a7fb09: mov r8, qword ptr [rbp - 0x78]
    r8 = v2965;

    // 0x140a7fb13: mov rdx, rax
    rdx = v4356;

    // 0x140a7fb1d: mov rax, qword ptr [rbp - 0x70]
    rax = v3284;

    // 0x140a7fb21: mov rdi, qword ptr [rbp - 0x38]
    rdi = v3258;

    // 0x140a7fb25: sub rax, rdi
    rax = t2;

    // 0x140a7fb28: mov rsi, qword ptr [rbp - 0x20]
    rsi = v2953;

    // 0x140a7fb30: add rax, rdi
    rax = v4379;

    // 0x140a7fb37: add r14, rdx
    r14 = v4364;

    // 0x140a7fb48: mov r14, qword ptr [rbp - 0x48]
    r14 = v2809;

    // 0x140a7fb59: mov r9, qword ptr [rbp - 0x80]
    r9 = v3297;

    // 0x140a7fb6e: mov r11, qword ptr [rbp - 0x40]
    r11 = v2906;

    // 0x140a7fb83: sub rcx, rdx
    rcx = v4477;

    // 0x140a7fb89: add rax, rdx
    rax = v4493;

    // 0x140a7fb90: mov r15, rsi
    r15 = v4389;

    // 0x140a7fb93: add rax, rcx
    rax = v4501;

    // 0x140a7fbb8: mov rdx, r8
    rdx = v4346;

    // 0x140a7fbeb: mov r12, qword ptr [rbp - 0x28]
    r12 = v2856;

    // 0x140a7fbef: mov rdi, r12
    rdi = v4601;

    // 0x140a7fc0c: sub rsi, rcx
    rsi = v4635;

    // 0x140a7fc20: add rdx, r8
    rdx = v4653;

    // 0x140a7fc26: add rax, rcx
    rax = v4673;

    // 0x140a7fc2d: add rax, rdx
    rax = v4681;

    // 0x140a7fc48: mov rcx, rdi
    rcx = v4703;

    // 0x140a7fc55: mov rdx, rdi
    rdx = v4703;

    // 0x140a7fc66: or rdx, rsi
    rdx = v4718;

    // 0x140a7fc73: mov r8, rdi
    r8 = v4703;

    // 0x140a7fc76: mov r11, rdi
    r11 = v4703;

    // 0x140a7fc79: xor r8, rax
    r8 = v4764;

    // 0x140a7fc80: mov rsi, r8
    rsi = v4777;

    // 0x140a7fc87: mov rdi, r8
    rdi = v4777;

    // 0x140a7fcaa: mov r9, r11
    r9 = v4768;

    // 0x140a7fcad: mov r13, r11
    r13 = v4768;

    // 0x140a7fcb0: xor r9, r8
    r9 = v4823;

    // 0x140a7fcb7: mov rsi, r9
    rsi = v4836;

    // 0x140a7fcbe: mov rax, r9
    rax = v4836;

    // 0x140a7fcdc: mov r11, rax
    r11 = v4876;

    // 0x140a7fd01: mov r8, r13
    r8 = v4827;

    // 0x140a7fd08: xor r8, rdi
    r8 = v4931;

    // 0x140a7fd0f: mov rsi, r8
    rsi = v4953;

    // 0x140a7fd16: mov r9, r8
    r9 = v4953;

    // 0x140a7fd5e: mov r8, r13
    r8 = v4827;

    // 0x140a7fd61: xor r8, rdi
    r8 = v5045;

    // 0x140a7fd68: mov rsi, r8
    rsi = v5056;

    // 0x140a7fd6f: mov r9, r8
    r9 = v5056;

    // 0x140a7fda7: mov rcx, rsi
    rcx = v5102;

    // 0x140a7fdb3: mov rax, qword ptr [rbp - 0x10]
    rax = v4314;

    // 0x140a7fdbe: add r13, rdx
    r13 = v4888;

    // 0x140a7fdce: mov r8, r12
    r8 = v4601;

    // 0x140a7fdd1: mov rdx, r12
    rdx = v4601;

    // 0x140a7fde4: mov rbx, qword ptr [rbp - 0x78]
    rbx = v2965;

    // 0x140a7fde8: mov rdx, rbx
    rdx = v5215;

    // 0x140a7fe09: mov r9, rax
    r9 = v5163;

    // 0x140a7fe0c: add rdi, rsi
    rdi = v5239;

    // 0x140a7fe0f: mov r12, rdi
    r12 = v5253;

    // 0x140a7fe1f: mov rsi, r8
    rsi = v5193;

    // 0x140a7fe22: mov rdi, r8
    rdi = v5193;

    // 0x140a7fe49: add r11, r8
    r11 = v5304;

    // 0x140a7fe77: mov rsi, rdi
    rsi = v5274;

    // 0x140a7fe7a: mov rdx, rdi
    rdx = v5274;

    // 0x140a7fe9d: mov rdi, rsi
    rdi = v5394;

    // 0x140a7feb5: sub rdx, rcx
    rdx = v5418;

    // 0x140a7fec9: add r8, rsi
    r8 = v5436;

    // 0x140a7fecf: add rax, rcx
    rax = v5456;

    // 0x140a7fed2: mov rsi, qword ptr [rbp - 0x20]
    rsi = v2953;

    // 0x140a7feda: add rax, r8
    rax = v5464;

    // 0x140a7ff1f: mov r10, rax
    r10 = v5543;

    // 0x140a7ff30: mov rax, qword ptr [rbp - 0x70]
    rax = v3284;

    // 0x140a7ff34: mov r9, rax
    r9 = v5559;

    // 0x140a7ff37: xor r9, rdx
    r9 = t3;

    // 0x140a7ff3a: imul r9, rdx
    r9 = t4;

    // 0x140a7ff3e: mov rsi, r9
    rsi = v5570;

    // 0x140a7ff41: shr rsi, 0x3c
    rsi = t5;

    // 0x140a7ff4e: mov rdi, r9
    rdi = v5570;

    // 0x140a7ff53: shr rdi, cl
    rdi = t6;

    // 0x140a7ff56: mov ecx, esi
    rcx = t7;

    // 0x140a7ff58: shr rdi, cl
    rdi = t8;

    // 0x140a7ff5b: add r10, r8
    r10 = v5551;

    // 0x140a7ff6f: mov r14, rax
    r14 = v5559;

    // 0x140a7ff72: xor r14, r10
    r14 = t9;

    // 0x140a7ff75: imul r14, r10
    r14 = t10;

    // 0x140a7ff79: mov rsi, r14
    rsi = v5651;

    // 0x140a7ff7c: shr rsi, 0x3c
    rsi = t11;

    // 0x140a7ff80: mov r8, r14
    r8 = v5651;

    // 0x140a7ff85: shr r8, cl
    r8 = t12;

    // 0x140a7ff88: mov ecx, esi
    rcx = t13;

    // 0x140a7ff8a: shr r8, cl
    r8 = t14;

    // 0x140a7ff8d: xor rdi, r9
    rdi = t15;

    // 0x140a7ff90: imul rdi, rdx
    rdi = t16;

    // 0x140a7ff94: xor r8, r14
    r8 = t17;

    // 0x140a7ff97: imul r8, r10
    r8 = t18;

    // 0x140a7ffa5: mov r9, rax
    r9 = v5559;

    // 0x140a7ffa8: xor r9, rdx
    r9 = t19;

    // 0x140a7ffab: imul r9, rdx
    r9 = t20;

    // 0x140a7ffaf: mov rsi, r9
    rsi = v5718;

    // 0x140a7ffb2: shr rsi, 0x3c
    rsi = t21;

    // 0x140a7ffb6: mov r14, r9
    r14 = v5718;

    // 0x140a7ffbb: shr r14, cl
    r14 = t22;

    // 0x140a7ffbe: mov ecx, esi
    rcx = t23;

    // 0x140a7ffc0: shr r14, cl
    r14 = t24;

    // 0x140a7ffc3: xor r14, r9
    r14 = t25;

    // 0x140a7ffc6: imul r14, rdx
    r14 = t26;

    // 0x140a7ffca: xor r14, r8
    r14 = t27;

    // 0x140a7ffd7: xor r10, r14
    r10 = t28;

    // 0x140a7ffe4: mov r9, rax
    r9 = v5559;

    // 0x140a7ffe7: mov r15, rax
    r15 = v5559;

    // 0x140a7ffea: xor r9, rdx
    r9 = t29;

    // 0x140a7ffed: imul r9, rdx
    r9 = t30;

    // 0x140a7fff1: mov rsi, r9
    rsi = v5792;

    // 0x140a7fff4: shr rsi, 0x3c
    rsi = t31;

    // 0x140a7fff8: mov r14, r9
    r14 = v5792;

    // 0x140a7fffd: shr r14, cl
    r14 = t32;

    // 0x140a80000: mov ecx, esi
    rcx = t33;

    // 0x140a80002: shr r14, cl
    r14 = t34;

    // 0x140a80005: xor r14, r9
    r14 = t35;

    // 0x140a80008: imul r14, rdx
    r14 = t36;

    // 0x140a8000c: xor r14, r8
    r14 = t37;

    // 0x140a80019: xor rcx, r14
    rcx = t38;

    // 0x140a8001c: mov rax, qword ptr [rbp - 0x20]
    rax = v2953;

    // 0x140a80041: xor rdi, r8
    rdi = t39;

    // 0x140a80055: add rdx, rdi
    rdx = t40;

    // 0x140a8005b: or rcx, r10
    rcx = t41;

    // 0x140a8005e: sete r9b
    r9 = t42;

    // 0x140a8006c: mov r14, r15
    r14 = v5783;

    // 0x140a8006f: xor r14, r10
    r14 = t43;

    // 0x140a80072: imul r14, r10
    r14 = t44;

    // 0x140a80076: mov rsi, r14
    rsi = v5955;

    // 0x140a80079: shr rsi, 0x3c
    rsi = t45;

    // 0x140a8007d: mov r15, r14
    r15 = v5955;

    // 0x140a80082: shr r15, cl
    r15 = t46;

    // 0x140a80085: mov ecx, esi
    rcx = t47;

    // 0x140a80087: shr r15, cl
    r15 = t48;

    // 0x140a8008a: xor r15, r14
    r15 = t49;

    // 0x140a8008d: imul r15, r10
    r15 = t50;

    // 0x140a80091: xor r15, r8
    r15 = t51;

    // 0x140a800a3: sete al
    rax = t52;

    // 0x140a800b0: mov r11, qword ptr [rbp - 0x38]
    r11 = v4827;

    // 0x140a800b4: mov r14, r11
    r14 = v6028;

    // 0x140a800b7: xor r14, r10
    r14 = v6026;

    // 0x140a800be: mov rsi, r14
    rsi = v6039;

    // 0x140a800c5: mov r8, r14
    r8 = v6039;

    // 0x140a800d2: and eax, r9d
    rax = t53;

    // 0x140a800ed: mov r10, r11
    r10 = v6028;

    // 0x140a800f0: xor r10, r9
    r10 = v6102;

    // 0x140a800f7: mov rsi, r10
    rsi = v6113;

    // 0x140a800fe: mov r15, r10
    r15 = v6113;

    // 0x140a80108: shr r15, cl
    r15 = v6130;

    // 0x140a80112: imul rdx, rax
    rdx = t54;

    // 0x140a80120: sub r14, rdx
    r14 = t55;

    // 0x140a80123: mov rax, qword ptr [rbp - 0x40]
    rax = v2906;

    // 0x140a80156: mov r15, r11
    r15 = v6028;

    // 0x140a80159: xor r15, r10
    r15 = v6223;

    // 0x140a80160: mov rsi, r15
    rsi = v6234;

    // 0x140a80167: mov r13, r15
    r13 = v6234;

    // 0x140a801a8: mov rsi, r11
    rsi = v6028;

    // 0x140a801ab: xor rsi, r10
    rsi = v6331;

    // 0x140a801b2: mov rax, rsi
    rax = v6342;

    // 0x140a801b9: mov r13, rsi
    r13 = v6342;

    // 0x140a801f9: mov r10, r11
    r10 = v6028;

    // 0x140a801fc: xor r10, r13
    r10 = v6432;

    // 0x140a80203: mov rsi, r10
    rsi = v6443;

    // 0x140a8020a: mov rdi, r10
    rdi = v6443;

    // 0x140a8021d: mov r12, rax
    r12 = v6483;

    // 0x140a80238: add r14, rdx
    r14 = v6157;

    // 0x140a8023b: mov rdx, rdi
    rdx = v6514;

    // 0x140a8023e: sub rdx, r14
    rdx = t56;

    // 0x140a8024b: xor r11, rax
    r11 = v6550;

    // 0x140a80252: mov rsi, r11
    rsi = v6559;

    // 0x140a80259: mov r8, r11
    r8 = v6559;

    // 0x140a80273: add r15, rdx
    r15 = t57;

    // 0x140a80284: sub rdx, r14
    rdx = t58;

    // 0x140a80287: sub rdx, r15
    rdx = v6610;

    // 0x140a80298: mov rax, qword ptr [rbp - 0x48]
    rax = v2809;

    // 0x140a8029c: mov rdi, qword ptr [rbp - 0x20]
    rdi = v2953;

    // 0x140a802aa: sub r8, r14
    r8 = t59;

    // 0x140a802ad: sub r8, r15
    r8 = v6670;

    // 0x140a802b0: sub r8, rdx
    r8 = v6678;

    // 0x140a802c4: mov rax, qword ptr [rbp - 0x18]
    rax = v3737;

    // 0x140a802c8: xor rax, r9
    rax = v6705;

    // 0x140a802cf: mov rsi, rax
    rsi = v6716;

    // 0x140a802d6: mov r10, rax
    r10 = v6716;

    // 0x140a802f0: add rcx, r8
    rcx = t60;

    // 0x140a80305: mov rax, qword ptr [rbp - 0x30]
    rax = v5143;

    // 0x140a80317: sub r10, r14
    r10 = t61;

    // 0x140a8031a: sub r10, r15
    r10 = v6825;

    // 0x140a8031d: sub r10, rdx
    r10 = v6833;

    // 0x140a80320: sub r10, rcx
    r10 = v6841;

    // 0x140a8032d: mov rbx, qword ptr [rbp - 0xa8]
    rbx = v2796;

    // 0x140a80334: mov r13, rbx
    r13 = v6859;

    // 0x140a80337: xor r13, rdx
    r13 = v6857;

    // 0x140a8033e: mov rsi, r13
    rsi = v6870;

    // 0x140a80345: mov r8, r13
    r8 = v6870;

    // 0x140a80360: add r9, r10
    r9 = t62;

    // 0x140a8036d: mov rsi, rbx
    rsi = v6859;

    // 0x140a80370: mov r12, rbx
    r12 = v6859;

    // 0x140a80373: xor rsi, r11
    rsi = v6915;

    // 0x140a8037a: mov rbx, rsi
    rbx = v6928;

    // 0x140a80381: mov r10, rsi
    r10 = v6928;

    // 0x140a8039c: mov rcx, qword ptr [rbp - 0x10]
    rcx = v4314;

    // 0x140a803c4: mov rdx, qword ptr [rbp - 0x88]
    rdx = v5855;

    // 0x140a803d5: mov rsi, qword ptr [rbp - 0x70]
    rsi = v3284;

    // 0x140a803d9: mov rdx, qword ptr [rbp - 0x100]
    rdx = v5870;

    // 0x140a803f2: mov rdx, r12
    rdx = v6919;

    // 0x140a803f5: mov r8, r12
    r8 = v6919;

    // 0x140a803f8: xor r8, rdi
    r8 = v7065;

    // 0x140a803ff: mov rsi, r8
    rsi = v7078;

    // 0x140a80406: mov r11, r8
    r11 = v7078;

    // 0x140a80413: mov rax, qword ptr [rbp - 0x58]
    rax = v5335;

    // 0x140a80417: mov rcx, qword ptr [rbp - 0x108]
    rcx = v5885;

    // 0x140a80449: mov r11, r12
    r11 = v6919;

    // 0x140a8044c: xor r11, r8
    r11 = v7163;

    // 0x140a80453: mov rsi, r11
    rsi = v7174;

    // 0x140a8045a: mov rbx, r11
    rbx = v7174;

    // 0x140a80467: shr rbx, cl
    rbx = v7193;

    // 0x140a80474: mov rsi, qword ptr [rbp - 0x98]
    rsi = v5478;

    // 0x140a8047b: mov r12, qword ptr [rbp - 0x110]
    r12 = v5621;

    // 0x140a804b2: xor rdx, r8
    rdx = v7270;

    // 0x140a804b9: mov rsi, rdx
    rsi = v7279;

    // 0x140a804c0: mov rbx, rdx
    rbx = v7279;

    // 0x140a804e4: mov rcx, rbx
    rcx = v7337;

    // 0x140a804e7: sub rcx, r14
    rcx = t63;

    // 0x140a804ea: sub rcx, r15
    rcx = v7357;

    // 0x140a804ed: mov rax, qword ptr [rbp - 0xf8]
    rax = v6666;

    // 0x140a804f4: sub rcx, rax
    rcx = v7365;

    // 0x140a804f7: mov rdx, qword ptr [rbp - 0x18]
    rdx = v6810;

    // 0x140a804fb: sub rcx, rdx
    rcx = v7375;

    // 0x140a804fe: sub rcx, r9
    rcx = v7385;

    // 0x140a8050b: add rsi, rcx
    rsi = t64;

    // 0x140a8050e: add r14, qword ptr [rbp - 0xe0]
    r14 = t65;

    // 0x140a80515: add r14, r15
    r14 = v7411;

    // 0x140a80518: add r14, rax
    r14 = v7419;

    // 0x140a8051b: add r14, rdx
    r14 = v7427;

    // 0x140a8051e: add r14, r9
    r14 = v7435;

    // 0x140a8052b: add rax, r14
    rax = t66;

    // 0x140a80536: add rax, rsi
    rax = v7453;

    // 0x140a8053d: mov rcx, qword ptr [rbp - 0x60]
    rcx = v6208;

    // 0x140a80541: or rcx, qword ptr [rbp - 0x50]
    rcx = v6316;

    // 0x140a80545: mov rax, qword ptr [rbp - 0x10]
    rax = v6985;

    // 0x140a80549: or rax, r12
    rax = v7319;

    // 0x140a8054c: mov rdx, rax
    rdx = v7506;

    // 0x140a8054f: mov r15, rax
    r15 = v7506;

    // 0x140a80556: or rdx, qword ptr [rbp - 0x28]
    rdx = v6648;

    // 0x140a8055e: mov rsi, qword ptr [rbp - 0x40]
    rsi = v2906;

    // 0x140a80569: or rax, rdx
    rax = v7557;

    // 0x140a8056c: or rax, qword ptr [rbp - 0x90]
    rax = v7559;

    // 0x140a80573: or rax, rcx
    rax = v7566;

    // 0x140a80576: or rax, qword ptr [rbp - 0x30]
    rax = v7573;

    // 0x140a80584: imul rcx, rax
    rcx = v7587;

    // 0x140a80595: mov rdi, rax
    rdi = v7595;

    // 0x140a805a2: mov rax, qword ptr [rbp - 0x48]
    rax = v2809;

    // 0x140a805f0: mov rax, qword ptr [rbp - 0xd8]
    rax = v4525;

    // 0x140a805fa: mov rdx, qword ptr [rbp - 0x138]
    rdx = v3336;

    // 0x140a80601: imul rdi, rdx
    rdi = v7700;

    // 0x140a80609: sub rdx, rax
    rdx = v7700;

    // 0x140a8060c: mov r14, qword ptr [rbp - 0xc8]
    r14 = v6073;

    // 0x140a80613: or r14, rsi
    r14 = v7725;

    // 0x140a80620: mov rdi, qword ptr [rbp - 0x38]
    rdi = v4827;

    // 0x140a80624: mov rsi, rdi
    rsi = v7736;

    // 0x140a80627: xor rsi, r9
    rsi = v7734;

    // 0x140a8062e: mov r12, rsi
    r12 = v7747;

    // 0x140a80635: mov r8, rsi
    r8 = v7747;

    // 0x140a80646: imul rdx, r14
    rdx = t67;

    // 0x140a8064a: add rdx, rax
    rdx = v7782;

    // 0x140a8065e: xor rdi, rax
    rdi = v7805;

    // 0x140a80665: mov rsi, rdi
    rsi = v7814;

    // 0x140a8066c: mov r12, rdi
    r12 = v7814;

    // 0x140a80690: mov r8, qword ptr [rbp - 0x150]
    r8 = v3232;

    // 0x140a80697: sub r8, rdx
    r8 = t68;

    // 0x140a8069a: mov rdi, qword ptr [rbp - 0xc0]
    rdi = v6483;

    // 0x140a806a1: mov rcx, rdi
    rcx = v7884;

    // 0x140a806a8: mov rsi, qword ptr [rbp - 0x88]
    rsi = v7035;

    // 0x140a806af: sub rsi, rdx
    rsi = t69;

    // 0x140a806b2: sub rsi, rcx
    rsi = v7894;

    // 0x140a806b5: mov rbx, qword ptr [rbp - 0x28]
    rbx = v6648;

    // 0x140a806bd: sub rax, rdx
    rax = t70;

    // 0x140a806c0: sub rax, rcx
    rax = v7916;

    // 0x140a806c3: add rcx, rsi
    rcx = v7912;

    // 0x140a806c6: sub rax, rsi
    rax = v7924;

    // 0x140a806d3: add rsi, rax
    rsi = t71;

    // 0x140a806d6: lea rax, [rcx + rdx]
    rax = v7786;

    // 0x140a806da: mov rdx, r8
    rdx = v7876;

    // 0x140a806dd: sub rdx, rcx
    rdx = v7960;

    // 0x140a806e0: mov r8, qword ptr [rbp - 0x30]
    r8 = v6792;

    // 0x140a806e8: add rax, rsi
    rax = v7958;

    // 0x140a806eb: sub rdx, rsi
    rdx = v7962;

    // 0x140a806f2: add rdx, rax
    rdx = v7976;

    // 0x140a806f5: mov r15, qword ptr [rbp - 0xd0]
    r15 = v2792;

    // 0x140a806fc: mov rax, qword ptr [rbp - 0x68]
    rax = v7476;

    // 0x140a80707: mov rax, qword ptr [rbp - 0x168]
    rax = v3245;

    // 0x140a8070e: sub rax, r13
    rax = t72;

    // 0x140a8071b: add rcx, rax
    rcx = t73;

    // 0x140a8071e: mov rdx, rdi
    rdx = v7884;

    // 0x140a80721: or rdx, r14
    rdx = v7727;

    // 0x140a80724: mov r12, rdx
    r12 = v8052;

    // 0x140a80727: imul r12, rcx
    r12 = t74;

    // 0x140a8072e: sub r10, r12
    r10 = t75;

    // 0x140a8073b: add rax, r10
    rax = t76;

    // 0x140a8073e: sub rcx, r12
    rcx = t77;

    // 0x140a80741: add r12, r13
    r12 = t78;

    // 0x140a80744: mov r9, qword ptr [rbp - 0x18]
    r9 = v7528;

    // 0x140a80748: mov rsi, r9
    rsi = v8107;

    // 0x140a8074b: or rsi, r14
    rsi = v7727;

    // 0x140a8074e: or rsi, rdi
    rsi = v8111;

    // 0x140a80751: or rsi, r8
    rsi = v8118;

    // 0x140a80754: mov r13, r8
    r13 = v7970;

    // 0x140a80757: mov r8, rdi
    r8 = v7884;

    // 0x140a8075a: mov rdi, r9
    rdi = v8107;

    // 0x140a8075d: or rdi, r8
    rdi = v8134;

    // 0x140a80760: or rdi, r13
    rdi = v8132;

    // 0x140a80767: or r13, rbx
    r13 = v7910;

    // 0x140a8076e: sub rcx, rax
    rcx = v8091;

    // 0x140a80771: add r12, rax
    r12 = v8099;

    // 0x140a8077e: add rax, r12
    rax = t79;

    // 0x140a80781: mov r9, qword ptr [rbp - 0x50]
    r9 = v7506;

    // 0x140a80789: add rax, rcx
    rax = v8192;

    // 0x140a80790: mov rcx, qword ptr [rbp - 0x170]
    rcx = v3271;

    // 0x140a80797: mov rdi, qword ptr [rbp - 0x90]
    rdi = v7627;

    // 0x140a8079e: sub rcx, rdi
    rcx = t80;

    // 0x140a807ab: add rax, rcx
    rax = t81;

    // 0x140a807bb: imul rax, rsi
    rax = t82;

    // 0x140a807bf: add rcx, rax
    rcx = t83;

    // 0x140a807c6: mov rbx, qword ptr [rbp - 0x1a8]
    rbx = v2866;

    // 0x140a807cd: mov r12, qword ptr [rbp - 0x78]
    r12 = v2965;

    // 0x140a807d4: mov r10, qword ptr [rbp - 0x38]
    r10 = v4827;

    // 0x140a807d8: add rbx, r10
    rbx = v8284;

    // 0x140a807db: imul rbx, r14
    rbx = t84;

    // 0x140a807df: mov r14, qword ptr [rbp - 0x1c0]
    r14 = v2835;

    // 0x140a807e6: mov rax, r14
    rax = v8306;

    // 0x140a807e9: mov rcx, qword ptr [rbp - 0x190]
    rcx = v2820;

    // 0x140a807f3: add rax, qword ptr [rbp - 0x70]
    rax = t85;

    // 0x140a807f7: sub rax, rbx
    rax = t86;

    // 0x140a80804: add rax, rdi
    rax = t87;

    // 0x140a80807: add rcx, rbx
    rcx = t88;

    // 0x140a8080a: mov rdi, rcx
    rdi = v8346;

    // 0x140a8080d: mov rcx, qword ptr [rbp - 0x60]
    rcx = v7647;

    // 0x140a80811: sub rcx, rdi
    rcx = t89;

    // 0x140a80814: mov rdi, r8
    rdi = v8134;

    // 0x140a8081b: sub rcx, rdi
    rcx = v8358;

    // 0x140a80828: add r8, rcx
    r8 = t90;

    // 0x140a8082b: add rbx, qword ptr [rbp - 0x1b0]
    rbx = t91;

    // 0x140a80832: sub rax, rdi
    rax = v8338;

    // 0x140a80835: add rbx, rdi
    rbx = v8390;

    // 0x140a8083c: sub rax, r8
    rax = v8398;

    // 0x140a8083f: add rbx, r8
    rbx = v8406;

    // 0x140a80846: add rbx, rax
    rbx = v8426;

    // 0x140a8085a: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v4525;

    // 0x140a80879: or rax, rcx
    rax = v8502;

    // 0x140a8087c: mov rdi, qword ptr [rbp - 0x180]
    rdi = v3310;

    // 0x140a80883: sub rdi, rax
    rdi = v8516;

    // 0x140a80886: imul rdx, rdi
    rdx = t92;

    // 0x140a8088e: sub r11, rax
    r11 = v8530;

    // 0x140a80891: sub r11, rdx
    r11 = t93;

    // 0x140a8089e: add rcx, r11
    rcx = t94;

    // 0x140a808a1: add rax, rdx
    rax = v8526;

    // 0x140a808a4: sub rdi, rdx
    rdi = t95;

    // 0x140a808ab: add rax, rcx
    rax = v8564;

    // 0x140a808ae: sub rdi, rcx
    rdi = v8572;

    // 0x140a808b5: add rdi, rax
    rdi = v8584;

    // 0x140a808bf: mov rax, r10
    rax = v8292;

    // 0x140a808c2: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v2796;

    // 0x140a808c9: sub rax, rdx
    rax = v8623;

    // 0x140a808de: sub rcx, rax
    rcx = v8641;

    // 0x140a808e6: add rcx, rax
    rcx = v8635;

    // 0x140a808e9: add rdx, rcx
    rdx = v8657;

    // 0x140a808ef: mov r11, qword ptr [rbp - 0x58]
    r11 = v7319;

    // 0x140a808f7: add rcx, rdx
    rcx = v8665;

    // 0x140a80901: imul rsi, qword ptr [rbp - 0x1a0]
    rsi = t96;

    // 0x140a80909: add rsi, qword ptr [rbp - 0x130]
    rsi = t97;

    // 0x140a80921: mov rcx, qword ptr [rbp - 0x188]
    rcx = v3323;

    // 0x140a80930: add rax, rcx
    rax = v8731;

    // 0x140a8093a: mov rax, qword ptr [rbp - 0x48]
    rax = v7702;

    // 0x140a80945: mov r10, r15
    r10 = v8004;

    // 0x140a80952: mov rcx, qword ptr [rbp - 0x198]
    rcx = v3349;

    // 0x140a80961: add rax, rcx
    rax = v8777;

    // 0x140a8096b: mov rdx, qword ptr [rbp - 0x178]
    rdx = v3362;

    // 0x140a8097c: add rdi, rdx
    rdi = t98;

    // 0x140a8097f: add rdi, r14
    rdi = t99;

    // 0x140a8098c: imul rcx, rdx
    rcx = t100;

    // 0x140a80990: mov rdx, qword ptr [rbp - 0x158]
    rdx = v3913;

    // 0x140a8099a: add rdx, rcx
    rdx = t101;

    // 0x140a8099d: mov rbx, qword ptr [rbp - 0xc8]
    rbx = v6073;

    // 0x140a809a4: mov rsi, rbx
    rsi = v8847;

    // 0x140a809a7: imul rsi, rdi
    rsi = t102;

    // 0x140a809ab: sub rdx, rsi
    rdx = t103;

    // 0x140a809ae: mov r9, qword ptr [rbp - 0x40]
    r9 = v2906;

    // 0x140a809b6: sub rdi, rsi
    rdi = t104;

    // 0x140a809b9: sub rdi, rdx
    rdi = v8869;

    // 0x140a809c1: add rsi, qword ptr [rbp - 0x160]
    rsi = t105;

    // 0x140a809c8: add rsi, rdx
    rsi = v8889;

    // 0x140a809cb: add rsi, rdi
    rsi = v8897;

    // 0x140a809ce: mov r8, qword ptr [rbp - 0x1b8]
    r8 = v3388;

    // 0x140a809e6: mov rdi, qword ptr [rbp - 0x1c8]
    rdi = v3375;

    // 0x140a80a07: mov rax, qword ptr [rbp - 0x28]
    rax = v6648;

    // 0x140a80a0b: or rax, r9
    rax = v8863;

    // 0x140a80a0e: mov r8, r9
    r8 = v8863;

    // 0x140a80a11: or rax, rbx
    rax = v8847;

    // 0x140a80a14: mov r15, rbx
    r15 = v8847;

    // 0x140a80a17: or r11, rax
    r11 = v8975;

    // 0x140a80a1a: mov r9, qword ptr [rbp - 0x128]
    r9 = v5128;

    // 0x140a80a2e: mov r14, qword ptr [rbp - 0x20]
    r14 = v2953;

    // 0x140a80a41: mov rax, qword ptr [rbp - 0x140]
    rax = v4172;

    // 0x140a80a50: or rax, r11
    rax = v8984;

    // 0x140a80a53: mov rbx, qword ptr [rbp - 0xc0]
    rbx = v6483;

    // 0x140a80a5a: or rax, rbx
    rax = v9043;

    // 0x140a80a5d: or rax, r9
    rax = v9052;

    // 0x140a80a67: add rdx, rdi
    rdx = v9066;

    // 0x140a80a6a: add rax, qword ptr [rbp - 0x1d8]
    rax = v3023;

    // 0x140a80a8d: mov r14, qword ptr [rbp - 0x60]
    r14 = v7647;

    // 0x140a80a9e: mov rcx, qword ptr [rbp - 0x120]
    rcx = v5900;

    // 0x140a80aa5: sub rax, rcx
    rax = t106;

    // 0x140a80aac: add rax, rcx
    rax = v9144;

    // 0x140a80ab9: imul rdx, r15
    rdx = t107;

    // 0x140a80abd: mov rdi, r15
    rdi = v8982;

    // 0x140a80aca: lea rsi, [rdx + rcx]
    rsi = t108;

    // 0x140a80ad2: mov r12, qword ptr [rbp - 0x1e8]
    r12 = v3401;

    // 0x140a80ad9: mov r11, qword ptr [rbp - 0x38]
    r11 = v4827;

    // 0x140a80add: sub r12, r11
    r12 = v9182;

    // 0x140a80ae0: mov r15, qword ptr [rbp - 0xe0]
    r15 = v3219;

    // 0x140a80ae7: lea r8, [rax + r15]
    r8 = t109;

    // 0x140a80af5: sub rcx, r8
    rcx = t110;

    // 0x140a80af8: mov r10, rbx
    r10 = v9050;

    // 0x140a80aff: sub rdx, rsi
    rdx = v9168;

    // 0x140a80b0c: add r9, rdx
    r9 = t111;

    // 0x140a80b17: sub r14, r11
    r14 = v9134;

    // 0x140a80b1a: mov rbx, r11
    rbx = v9184;

    // 0x140a80b1d: sub r14, r10
    r14 = v9240;

    // 0x140a80b2d: add rbx, r10
    rbx = v9236;

    // 0x140a80b30: sub r12, r10
    r12 = v9186;

    // 0x140a80b33: mov r10, r12
    r10 = v9276;

    // 0x140a80b3a: add rbx, r11
    rbx = v9286;

    // 0x140a80b3d: sub r10, r11
    r10 = v9284;

    // 0x140a80b45: add r10, rbx
    r10 = v9290;

    // 0x140a80b48: mov r12, qword ptr [rbp - 0xd0]
    r12 = v2792;

    // 0x140a80b57: mov r10, qword ptr [rbp - 0xa0]
    r10 = v6772;

    // 0x140a80b5e: sub r10, rax
    r10 = t112;

    // 0x140a80b61: sub r10, rcx
    r10 = v9333;

    // 0x140a80b64: mov r11, r10
    r11 = v9341;

    // 0x140a80b71: add r10, r11
    r10 = t113;

    // 0x140a80b74: mov rbx, qword ptr [rbp - 0x98]
    rbx = v7337;

    // 0x140a80b7b: sub rbx, rax
    rbx = t114;

    // 0x140a80b7e: mov r11, qword ptr [rbp - 0x10]
    r11 = v6985;

    // 0x140a80b86: sub rbx, rcx
    rbx = v9363;

    // 0x140a80b89: sub rbx, r10
    rbx = v9377;

    // 0x140a80b96: add rax, rbx
    rax = t115;

    // 0x140a80b99: add rcx, r8
    rcx = v9196;

    // 0x140a80b9c: add rcx, r10
    rcx = v9403;

    // 0x140a80ba9: add r8, rcx
    r8 = t116;

    // 0x140a80bac: mov r10, qword ptr [rbp - 0x58]
    r10 = v7319;

    // 0x140a80bb4: add r8, rax
    r8 = v9421;

    // 0x140a80be5: imul rax, rdi
    rax = t117;

    // 0x140a80be9: sub rdx, r9
    rdx = v9214;

    // 0x140a80bf6: add rcx, rdx
    rcx = t118;

    // 0x140a80bfd: sub rdx, rcx
    rdx = v9489;

    // 0x140a80c0a: add r8, rdx
    r8 = t119;

    // 0x140a80c11: sub rdx, r8
    rdx = v9511;

    // 0x140a80c1e: add rdx, rdi
    rdx = t120;

    // 0x140a80c25: add rax, qword ptr [rbp - 0x80]
    rax = t121;

    // 0x140a80c29: add rax, rsi
    rax = v9555;

    // 0x140a80c2c: add rax, r9
    rax = v9563;

    // 0x140a80c2f: add rax, rcx
    rax = v9571;

    // 0x140a80c32: add rax, r8
    rax = v9579;

    // 0x140a80c35: add rax, rdx
    rax = v9587;

    // 0x140a80c42: add rcx, rax
    rcx = t122;

    // 0x140a80c45: add rcx, qword ptr [rbp - 0x68]
    rcx = t123;

    // 0x140a80c50: pop rbp
    rbp = v2057;

    // 0x140407077: mov rsp, r12
    rsp = v9318;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7996;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v8206;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v8261;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v8438;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v8604;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v8687;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v8710;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = v8741;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v8760;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = v8787;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v8905;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v9310;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v9653;

    // 0x14014ff7b: mov rax, rcx
    rax = v9647;

    // 0x14014ff88: mov r10, rsi
    r10 = v9781;

    // 0x14014ff8b: imul r10, r8
    r10 = t124;

    // 0x14014ff8f: mov rbx, r10
    rbx = v9789;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t125;

    // 0x14014ff96: mov rcx, r10
    rcx = v9789;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t126;

    // 0x14014ff9d: shr rbx, cl
    rbx = t127;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v9703;

    // 0x14014ffa3: xor rbx, r10
    rbx = t128;

    // 0x14014ffa6: imul rbx, r8
    rbx = t129;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t130;

    // 0x14014ffad: shl rax, 0x30
    rax = t131;

    // 0x14014ffb1: or rax, r9
    rax = t132;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t133;

    // 0x14014ffc9: neg rcx
    rcx = t134;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t135;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t136;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t137;

    // 0x14014fff8: imul rdx, rbx
    rdx = t138;

    // 0x140150003: sub r9, rdx
    r9 = t139;

    // 0x140150006: mov rdx, rax
    rdx = v9845;

    // 0x140097d90: push rbx
    rsp = 0x7fff001fef90;

    // 0x140097d91: mov r9, rdx
    r9 = v9908;

    // 0x140097d94: mov rax, rcx
    rax = v9885;

    // 0x140097da1: mov r10, rcx
    r10 = v9885;

    // 0x140097da4: imul r10, rdx
    r10 = t140;

    // 0x140097da8: mov rsi, r10
    rsi = v9966;

    // 0x140097dab: shr rsi, 0x20
    rsi = t141;

    // 0x140097daf: mov rcx, r10
    rcx = v9966;

    // 0x140097db2: shr rcx, 0x3c
    rcx = t142;

    // 0x140097db6: shr rsi, cl
    rsi = t143;

    // 0x140097db9: xor rsi, r10
    rsi = t144;

    // 0x140097dbc: imul rsi, rdx
    rsi = t145;

    // 0x140097dc0: xor rsi, rax
    rsi = t146;

    // 0x140097dcd: imul rax, rsi
    rax = t147;

    // 0x140097ddb: xor rcx, rax
    rcx = t148;

    // 0x140097de8: imul rax, rsi
    rax = t149;

    // 0x140097df6: xor r11, rax
    r11 = t150;

    // 0x140097e03: imul rax, rsi
    rax = t151;

    // 0x140097e11: xor rsi, rax
    rsi = t152;

    // 0x140097e14: mov r10, rcx
    r10 = v10021;

    // 0x140097e1c: mov rax, r10
    rax = v10058;

    // 0x140097e1f: mul r9
    rax = t153;
    rdx = t154;

    // 0x140097e22: div r8
    rax = t155;
    rdx = t156;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t157;
    *(uint8_t*)0x7fff001fee4e = t158;
    *(uint8_t*)0x7fff001fee4d = t159;
    *(uint8_t*)0x7fff001fee4c = t160;
    *(uint8_t*)0x7fff001fee4b = t161;
    *(uint8_t*)0x7fff001fee4a = t162;
    *(uint8_t*)0x7fff001fee49 = t163;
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
    *(uint8_t*)0x7fff001fee77 = t164;
    *(uint8_t*)0x7fff001fee76 = t165;
    *(uint8_t*)0x7fff001fee75 = t166;
    *(uint8_t*)0x7fff001fee74 = t167;
    *(uint8_t*)0x7fff001fee73 = t168;
    *(uint8_t*)0x7fff001fee72 = t169;
    *(uint8_t*)0x7fff001fee71 = t170;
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
    *(uint8_t*)0x7fff001fee97 = t171;
    *(uint8_t*)0x7fff001fee96 = t172;
    *(uint8_t*)0x7fff001fee95 = t173;
    *(uint8_t*)0x7fff001fee94 = t174;
    *(uint8_t*)0x7fff001fee93 = t175;
    *(uint8_t*)0x7fff001fee92 = t176;
    *(uint8_t*)0x7fff001fee91 = t177;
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
    *(uint8_t*)0x7fff001feecf = t178;
    *(uint8_t*)0x7fff001feece = t179;
    *(uint8_t*)0x7fff001feecd = t180;
    *(uint8_t*)0x7fff001feecc = t181;
    *(uint8_t*)0x7fff001feecb = t182;
    *(uint8_t*)0x7fff001feeca = t183;
    *(uint8_t*)0x7fff001feec9 = t184;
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
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t185;
    *(uint8_t*)0x7fff001fee26 = t186;
    *(uint8_t*)0x7fff001fee25 = t187;
    *(uint8_t*)0x7fff001fee24 = t188;
    *(uint8_t*)0x7fff001fee23 = t189;
    *(uint8_t*)0x7fff001fee22 = t190;
    *(uint8_t*)0x7fff001fee21 = t191;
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
    *(uint8_t*)0x7fff001fef2f = t192;
    *(uint8_t*)0x7fff001fef2e = t193;
    *(uint8_t*)0x7fff001fef2d = t194;
    *(uint8_t*)0x7fff001fef2c = t195;
    *(uint8_t*)0x7fff001fef2b = t196;
    *(uint8_t*)0x7fff001fef2a = t197;
    *(uint8_t*)0x7fff001fef29 = t198;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t199;
    *(uint8_t*)0x7fff001fef3e = t200;
    *(uint8_t*)0x7fff001fef3d = t201;
    *(uint8_t*)0x7fff001fef3c = t202;
    *(uint8_t*)0x7fff001fef3b = t203;
    *(uint8_t*)0x7fff001fef3a = t204;
    *(uint8_t*)0x7fff001fef39 = t205;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t206;
    *(uint8_t*)0x7fff001fef46 = t207;
    *(uint8_t*)0x7fff001fef45 = t208;
    *(uint8_t*)0x7fff001fef44 = t209;
    *(uint8_t*)0x7fff001fef43 = t210;
    *(uint8_t*)0x7fff001fef42 = t211;
    *(uint8_t*)0x7fff001fef41 = t212;
    *(uint64_t*)0x7fff001fef40 = v2055;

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
    *(uint8_t*)0x7fff001fef67 = t213;
    *(uint8_t*)0x7fff001fef66 = t214;
    *(uint8_t*)0x7fff001fef65 = t215;
    *(uint8_t*)0x7fff001fef64 = t216;
    *(uint8_t*)0x7fff001fef63 = t217;
    *(uint8_t*)0x7fff001fef62 = t218;
    *(uint8_t*)0x7fff001fef61 = t219;
    *(uint64_t*)0x7fff001fef60 = v2057;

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
    *(uint8_t*)0x7fff001fef97 = t220;
    *(uint8_t*)0x7fff001fef96 = t221;
    *(uint8_t*)0x7fff001fef95 = t222;
    *(uint8_t*)0x7fff001fef94 = t223;
    *(uint8_t*)0x7fff001fef93 = t224;
    *(uint8_t*)0x7fff001fef92 = t225;
    *(uint8_t*)0x7fff001fef91 = t226;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t227;
    *(uint8_t*)0x7fff001fef9e = t228;
    *(uint8_t*)0x7fff001fef9d = t229;
    *(uint8_t*)0x7fff001fef9c = t230;
    *(uint8_t*)0x7fff001fef9b = t231;
    *(uint8_t*)0x7fff001fef9a = t232;
    *(uint8_t*)0x7fff001fef99 = t233;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t234;
    *(uint8_t*)0x7fff001fefb6 = t235;
    *(uint8_t*)0x7fff001fefb5 = t236;
    *(uint8_t*)0x7fff001fefb4 = t237;
    *(uint8_t*)0x7fff001fefb3 = t238;
    *(uint8_t*)0x7fff001fefb2 = t239;
    *(uint8_t*)0x7fff001fefb1 = t240;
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

    // 0x1404297c7: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1426e7228: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1426e7239: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x140a7f5e9: push rbp
    *(uint8_t*)0x7fff001fee37 = t213;
    *(uint8_t*)0x7fff001fee36 = t214;
    *(uint8_t*)0x7fff001fee35 = t215;
    *(uint8_t*)0x7fff001fee34 = t216;
    *(uint8_t*)0x7fff001fee33 = t217;
    *(uint8_t*)0x7fff001fee32 = t218;
    *(uint8_t*)0x7fff001fee31 = t219;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140a7f607: mov qword ptr [rbp - 0xa8], rsi
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v2796;

    // 0x140a7f634: mov qword ptr [rbp - 0x1c0], rax
    *(uint8_t*)0x7fff001fec77 = 0xff;
    *(uint8_t*)0x7fff001fec76 = 0xff;
    *(uint8_t*)0x7fff001fec75 = 0x80;
    *(uint8_t*)0x7fff001fec74 = 0x0;
    *(uint8_t*)0x7fff001fec73 = 0xff;
    *(uint8_t*)0x7fff001fec72 = 0xe0;
    *(uint8_t*)0x7fff001fec71 = 0x10;
    *(uint64_t*)0x7fff001fec70 = v2835;

    // 0x140a7f655: mov qword ptr [rbp - 0x190], rcx
    *(uint8_t*)0x7fff001feca7 = 0x97;
    *(uint8_t*)0x7fff001feca6 = 0x8f;
    *(uint8_t*)0x7fff001feca5 = 0xb5;
    *(uint8_t*)0x7fff001feca4 = 0x40;
    *(uint8_t*)0x7fff001feca3 = 0x8f;
    *(uint8_t*)0x7fff001feca2 = 0xf0;
    *(uint8_t*)0x7fff001feca1 = 0xac;
    *(uint64_t*)0x7fff001feca0 = v2820;

    // 0x140a7f663: mov qword ptr [rbp - 0x1a8], rsi
    *(uint8_t*)0x7fff001fec8f = 0xff;
    *(uint8_t*)0x7fff001fec8e = 0xff;
    *(uint8_t*)0x7fff001fec8d = 0xff;
    *(uint8_t*)0x7fff001fec8c = 0xff;
    *(uint8_t*)0x7fff001fec8b = 0xff;
    *(uint8_t*)0x7fff001fec8a = 0xff;
    *(uint8_t*)0x7fff001fec89 = 0xff;
    *(uint64_t*)0x7fff001fec88 = v2866;

    // 0x140a7f67d: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xd834729046cb5af8;

    // 0x140a7f6b2: mov qword ptr [rbp - 0x1b0], r8
    *(uint8_t*)0x7fff001fec87 = 0x0;
    *(uint8_t*)0x7fff001fec86 = 0x0;
    *(uint8_t*)0x7fff001fec85 = 0x7f;
    *(uint8_t*)0x7fff001fec84 = 0xff;
    *(uint8_t*)0x7fff001fec83 = 0x0;
    *(uint8_t*)0x7fff001fec82 = 0x1f;
    *(uint8_t*)0x7fff001fec81 = 0xf0;
    *(uint64_t*)0x7fff001fec80 = v2967;

    // 0x140a7f6c9: mov qword ptr [rbp - 0x1d0], r8
    *(uint8_t*)0x7fff001fec67 = 0xb5;
    *(uint8_t*)0x7fff001fec66 = 0x11;
    *(uint8_t*)0x7fff001fec65 = 0x8a;
    *(uint8_t*)0x7fff001fec64 = 0x6d;
    *(uint8_t*)0x7fff001fec63 = 0xf1;
    *(uint8_t*)0x7fff001fec62 = 0xa4;
    *(uint8_t*)0x7fff001fec61 = 0x47;
    *(uint64_t*)0x7fff001fec60 = v2996;

    // 0x140a7f6e2: mov qword ptr [rbp - 0x1d8], rdi
    *(uint8_t*)0x7fff001fec5f = 0x0;
    *(uint8_t*)0x7fff001fec5e = 0x0;
    *(uint8_t*)0x7fff001fec5d = 0x0;
    *(uint8_t*)0x7fff001fec5c = 0x0;
    *(uint8_t*)0x7fff001fec5b = 0x0;
    *(uint8_t*)0x7fff001fec5a = 0x0;
    *(uint8_t*)0x7fff001fec59 = 0x0;
    *(uint64_t*)0x7fff001fec58 = v3023;

    // 0x140a7f6f0: mov qword ptr [rbp - 0x1e0], rdx
    *(uint8_t*)0x7fff001fec57 = 0x0;
    *(uint8_t*)0x7fff001fec56 = 0x0;
    *(uint8_t*)0x7fff001fec55 = 0x0;
    *(uint8_t*)0x7fff001fec54 = 0x0;
    *(uint8_t*)0x7fff001fec53 = 0x0;
    *(uint8_t*)0x7fff001fec52 = 0x0;
    *(uint8_t*)0x7fff001fec51 = 0x0;
    *(uint64_t*)0x7fff001fec50 = v3044;

    // 0x140a7f747: mov qword ptr [rbp - 0x30], rdi
    *(uint64_t*)0x7fff001fee00 = v3142;

    // 0x140a7f758: mov qword ptr [rbp - 0x10], r8
    *(uint64_t*)0x7fff001fee20 = v3162;

    // 0x140a7f75f: mov qword ptr [rbp - 0xd0], rbx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x7f;
    *(uint8_t*)0x7fff001fed64 = 0xff;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x1f;
    *(uint8_t*)0x7fff001fed61 = 0xee;
    *(uint64_t*)0x7fff001fed60 = v2792;

    // 0x140a7f76d: mov qword ptr [rbp - 0x1a0], r8
    *(uint8_t*)0x7fff001fec97 = t241;
    *(uint8_t*)0x7fff001fec96 = t242;
    *(uint8_t*)0x7fff001fec95 = t243;
    *(uint8_t*)0x7fff001fec94 = t244;
    *(uint8_t*)0x7fff001fec93 = t245;
    *(uint8_t*)0x7fff001fec92 = t246;
    *(uint8_t*)0x7fff001fec91 = t247;
    *(uint64_t*)0x7fff001fec90 = v3200;

    // 0x140a7f777: mov qword ptr [rbp - 0xe0], r8
    *(uint8_t*)0x7fff001fed57 = 0x84;
    *(uint8_t*)0x7fff001fed56 = 0x5e;
    *(uint8_t*)0x7fff001fed55 = 0xed;
    *(uint8_t*)0x7fff001fed54 = 0xd5;
    *(uint8_t*)0x7fff001fed53 = 0xd8;
    *(uint8_t*)0x7fff001fed52 = 0x21;
    *(uint8_t*)0x7fff001fed51 = 0xc7;
    *(uint64_t*)0x7fff001fed50 = v3219;

    // 0x140a7f782: mov qword ptr [rbp - 0x150], r8
    *(uint8_t*)0x7fff001fece7 = t248;
    *(uint8_t*)0x7fff001fece6 = t249;
    *(uint8_t*)0x7fff001fece5 = t250;
    *(uint8_t*)0x7fff001fece4 = t251;
    *(uint8_t*)0x7fff001fece3 = t252;
    *(uint8_t*)0x7fff001fece2 = t253;
    *(uint8_t*)0x7fff001fece1 = t254;
    *(uint64_t*)0x7fff001fece0 = v3232;

    // 0x140a7f78d: mov qword ptr [rbp - 0x168], r8
    *(uint8_t*)0x7fff001feccf = t255;
    *(uint8_t*)0x7fff001fecce = t256;
    *(uint8_t*)0x7fff001feccd = t257;
    *(uint8_t*)0x7fff001feccc = t258;
    *(uint8_t*)0x7fff001feccb = t259;
    *(uint8_t*)0x7fff001fecca = t260;
    *(uint8_t*)0x7fff001fecc9 = t261;
    *(uint64_t*)0x7fff001fecc8 = v3245;

    // 0x140a7f798: mov qword ptr [rbp - 0x38], rdi
    *(uint64_t*)0x7fff001fedf8 = v3258;

    // 0x140a7f7a0: mov qword ptr [rbp - 0x170], r8
    *(uint8_t*)0x7fff001fecc7 = t262;
    *(uint8_t*)0x7fff001fecc6 = t263;
    *(uint8_t*)0x7fff001fecc5 = t264;
    *(uint8_t*)0x7fff001fecc4 = t265;
    *(uint8_t*)0x7fff001fecc3 = t266;
    *(uint8_t*)0x7fff001fecc2 = t267;
    *(uint8_t*)0x7fff001fecc1 = t268;
    *(uint64_t*)0x7fff001fecc0 = v3271;

    // 0x140a7f7ae: mov qword ptr [rbp - 0x70], rdi
    *(uint8_t*)0x7fff001fedc7 = t269;
    *(uint8_t*)0x7fff001fedc6 = t270;
    *(uint8_t*)0x7fff001fedc5 = t271;
    *(uint8_t*)0x7fff001fedc4 = t272;
    *(uint8_t*)0x7fff001fedc3 = t273;
    *(uint8_t*)0x7fff001fedc2 = t274;
    *(uint8_t*)0x7fff001fedc1 = t275;
    *(uint64_t*)0x7fff001fedc0 = v3284;

    // 0x140a7f7b9: mov qword ptr [rbp - 0x80], rdi
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x1;
    *(uint8_t*)0x7fff001fedb3 = 0x40;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x3d;
    *(uint64_t*)0x7fff001fedb0 = v3297;

    // 0x140a7f7c4: mov qword ptr [rbp - 0x180], r8
    *(uint8_t*)0x7fff001fecb7 = t276;
    *(uint8_t*)0x7fff001fecb6 = t277;
    *(uint8_t*)0x7fff001fecb5 = t278;
    *(uint8_t*)0x7fff001fecb4 = t279;
    *(uint8_t*)0x7fff001fecb3 = t280;
    *(uint8_t*)0x7fff001fecb2 = t281;
    *(uint8_t*)0x7fff001fecb1 = t282;
    *(uint64_t*)0x7fff001fecb0 = v3310;

    // 0x140a7f7d2: mov qword ptr [rbp - 0x188], r8
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x0;
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0x0;
    *(uint64_t*)0x7fff001feca8 = v3323;

    // 0x140a7f7e0: mov qword ptr [rbp - 0x138], r8
    *(uint8_t*)0x7fff001fecff = t283;
    *(uint8_t*)0x7fff001fecfe = t284;
    *(uint8_t*)0x7fff001fecfd = t285;
    *(uint8_t*)0x7fff001fecfc = t286;
    *(uint8_t*)0x7fff001fecfb = t287;
    *(uint8_t*)0x7fff001fecfa = t288;
    *(uint8_t*)0x7fff001fecf9 = t289;
    *(uint64_t*)0x7fff001fecf8 = v3336;

    // 0x140a7f7ee: mov qword ptr [rbp - 0x198], r8
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x0;
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x0;
    *(uint64_t*)0x7fff001fec98 = v3349;

    // 0x140a7f7fc: mov qword ptr [rbp - 0x178], r10
    *(uint8_t*)0x7fff001fecbf = t290;
    *(uint8_t*)0x7fff001fecbe = t291;
    *(uint8_t*)0x7fff001fecbd = t292;
    *(uint8_t*)0x7fff001fecbc = t293;
    *(uint8_t*)0x7fff001fecbb = t294;
    *(uint8_t*)0x7fff001fecba = t295;
    *(uint8_t*)0x7fff001fecb9 = t296;
    *(uint64_t*)0x7fff001fecb8 = v3362;

    // 0x140a7f80a: mov qword ptr [rbp - 0x1c8], r8
    *(uint8_t*)0x7fff001fec6f = 0x0;
    *(uint8_t*)0x7fff001fec6e = 0x0;
    *(uint8_t*)0x7fff001fec6d = 0x0;
    *(uint8_t*)0x7fff001fec6c = 0x0;
    *(uint8_t*)0x7fff001fec6b = 0x0;
    *(uint8_t*)0x7fff001fec6a = 0x0;
    *(uint8_t*)0x7fff001fec69 = 0x0;
    *(uint64_t*)0x7fff001fec68 = v3375;

    // 0x140a7f818: mov qword ptr [rbp - 0x1b8], r8
    *(uint8_t*)0x7fff001fec7f = 0x0;
    *(uint8_t*)0x7fff001fec7e = 0x0;
    *(uint8_t*)0x7fff001fec7d = 0x0;
    *(uint8_t*)0x7fff001fec7c = 0x0;
    *(uint8_t*)0x7fff001fec7b = 0x0;
    *(uint8_t*)0x7fff001fec7a = 0x0;
    *(uint8_t*)0x7fff001fec79 = 0x0;
    *(uint64_t*)0x7fff001fec78 = v3388;

    // 0x140a7f826: mov qword ptr [rbp - 0x1e8], r8
    *(uint8_t*)0x7fff001fec4f = t297;
    *(uint8_t*)0x7fff001fec4e = t298;
    *(uint8_t*)0x7fff001fec4d = t299;
    *(uint8_t*)0x7fff001fec4c = t300;
    *(uint8_t*)0x7fff001fec4b = t301;
    *(uint8_t*)0x7fff001fec4a = t302;
    *(uint8_t*)0x7fff001fec49 = t303;
    *(uint64_t*)0x7fff001fec48 = v3401;

    // 0x140a7f82d: movdqu xmmword ptr [rcx + rax], xmm0
    *(uint8_t*)0x7fff001ff06f = 0x0;
    *(uint8_t*)0x7fff001ff06e = 0x0;
    *(uint8_t*)0x7fff001ff06d = 0x0;
    *(uint8_t*)0x7fff001ff06c = 0x0;
    *(uint8_t*)0x7fff001ff06b = 0x0;
    *(uint8_t*)0x7fff001ff06a = 0x0;
    *(uint8_t*)0x7fff001ff069 = 0x0;
    *(uint8_t*)0x7fff001ff068 = 0x0;
    *(uint8_t*)0x7fff001ff067 = 0x0;
    *(uint8_t*)0x7fff001ff066 = 0x0;
    *(uint8_t*)0x7fff001ff065 = 0x0;
    *(uint8_t*)0x7fff001ff064 = 0x0;
    *(uint128_t*)0x7fff001ff060 = 0x0;

    // 0x140a7f83c: movdqu xmmword ptr [r9 + rdx], xmm0
    *(uint8_t*)0x7fff001ff07f = 0x0;
    *(uint8_t*)0x7fff001ff07e = 0x0;
    *(uint8_t*)0x7fff001ff07d = 0x0;
    *(uint8_t*)0x7fff001ff07c = 0x0;
    *(uint128_t*)0x7fff001ff070 = 0x0;

    // 0x140a7f853: mov dword ptr [rcx + rax], r8d
    *(uint8_t*)0x7fff001ff063 = 0x0;
    *(uint8_t*)0x7fff001ff062 = 0x0;
    *(uint8_t*)0x7fff001ff061 = 0x0;
    *(uint32_t*)0x7fff001ff060 = 0x30;

    // 0x140a7f875: mov qword ptr [rbp - 0x40], r12
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v2906;

    // 0x140a7f883: mov qword ptr [rbp - 0x78], r13
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x7f;
    *(uint8_t*)0x7fff001fedbc = 0xff;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x1f;
    *(uint8_t*)0x7fff001fedb9 = 0xf0;
    *(uint64_t*)0x7fff001fedb8 = v2965;

    // 0x140a7f88d: mov qword ptr [rbp - 0x20], r15
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v2953;

    // 0x140a7f8b1: mov dword ptr [r8 + rax], ecx
    *(uint8_t*)0x7fff001ff07b = 0x0;
    *(uint8_t*)0x7fff001ff07a = 0x0;
    *(uint8_t*)0x7fff001ff079 = 0x2;
    *(uint8_t*)0x7fff001ff078 = 0x40;
    *(uint32_t*)0x7fff001ff078 = 0x240;

    // 0x140a7f8b5: mov qword ptr [r9 + rdx], r10
    *(uint8_t*)0x7fff001ff077 = t290;
    *(uint8_t*)0x7fff001ff076 = t291;
    *(uint8_t*)0x7fff001ff075 = t292;
    *(uint8_t*)0x7fff001ff074 = t293;
    *(uint8_t*)0x7fff001ff073 = t294;
    *(uint8_t*)0x7fff001ff072 = t295;
    *(uint8_t*)0x7fff001ff071 = t296;
    *(uint64_t*)0x7fff001ff070 = v3362;

    // 0x140a7f8d7: mov qword ptr [rbp - 0x28], r11
    *(uint64_t*)0x7fff001fee08 = v2856;

    // 0x140a7f8fc: movdqu xmmword ptr [rcx + rax], xmm0
    *(uint8_t*)0x7fff001ff08f = 0x0;
    *(uint8_t*)0x7fff001ff08e = 0x0;
    *(uint8_t*)0x7fff001ff08d = 0x0;
    *(uint8_t*)0x7fff001ff08c = 0x0;
    *(uint8_t*)0x7fff001ff08b = 0x0;
    *(uint8_t*)0x7fff001ff08a = 0x0;
    *(uint8_t*)0x7fff001ff089 = 0x0;
    *(uint8_t*)0x7fff001ff088 = 0x0;
    *(uint8_t*)0x7fff001ff087 = 0x0;
    *(uint8_t*)0x7fff001ff086 = 0x0;
    *(uint8_t*)0x7fff001ff085 = 0x0;
    *(uint8_t*)0x7fff001ff084 = 0x0;
    *(uint8_t*)0x7fff001ff083 = 0x0;
    *(uint8_t*)0x7fff001ff082 = 0x0;
    *(uint8_t*)0x7fff001ff081 = 0x0;
    *(uint128_t*)0x7fff001ff080 = 0x0;

    // 0x140a7f93a: mov qword ptr [rbp - 0x48], r14
    *(uint64_t*)0x7fff001fede8 = v2809;

    // 0x140a7f94b: mov byte ptr [rbp - 1], dil
    *(uint8_t*)0x7fff001fee2f = 0x44;

    // 0x140a7f9a8: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = 0xd;
    *(uint8_t*)0x7fff001fecee = 0xc6;
    *(uint8_t*)0x7fff001feced = 0x1b;
    *(uint8_t*)0x7fff001fecec = 0x58;
    *(uint8_t*)0x7fff001feceb = 0xbb;
    *(uint8_t*)0x7fff001fecea = 0xcd;
    *(uint8_t*)0x7fff001fece9 = 0x44;
    *(uint64_t*)0x7fff001fece8 = v3893;

    // 0x140a7f9bc: mov qword ptr [rbp - 0x158], rax
    *(uint8_t*)0x7fff001fecdf = 0xff;
    *(uint8_t*)0x7fff001fecde = 0xff;
    *(uint8_t*)0x7fff001fecdd = 0xff;
    *(uint8_t*)0x7fff001fecdc = 0xff;
    *(uint8_t*)0x7fff001fecdb = 0xff;
    *(uint8_t*)0x7fff001fecda = 0xff;
    *(uint8_t*)0x7fff001fecd9 = 0xff;
    *(uint64_t*)0x7fff001fecd8 = v3913;

    // 0x140a7f9ef: mov qword ptr [rbp - 0x160], rax
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x7f;
    *(uint8_t*)0x7fff001fecd4 = 0xff;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x1f;
    *(uint8_t*)0x7fff001fecd1 = 0xf0;
    *(uint64_t*)0x7fff001fecd0 = v3972;

    // 0x140a7fa16: cmp r15, rax
    *(bytes<0>*)<sym> = 0x7e24b956bec88a6b;

    // 0x140a7fa1e: mov dword ptr [rbp - 0xb8], ecx
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint8_t*)0x7fff001fed78 = 0x0;
    *(uint32_t*)0x7fff001fed78 = 0x0;

    // 0x140a7fa31: mov qword ptr [rbp - 0x18], r11
    *(uint64_t*)0x7fff001fee18 = v3737;

    // 0x140a7fa55: movdqu xmmword ptr [rsi + r10], xmm0
    *(uint8_t*)0x7fff001ff0ff = 0x0;
    *(uint8_t*)0x7fff001ff0fe = 0x0;
    *(uint8_t*)0x7fff001ff0fd = 0x0;
    *(uint8_t*)0x7fff001ff0fc = 0x0;
    *(uint8_t*)0x7fff001ff0fb = 0x0;
    *(uint8_t*)0x7fff001ff0fa = 0x0;
    *(uint8_t*)0x7fff001ff0f9 = 0x0;
    *(uint8_t*)0x7fff001ff0f8 = 0x0;
    *(uint8_t*)0x7fff001ff0f7 = 0x0;
    *(uint8_t*)0x7fff001ff0f6 = 0x0;
    *(uint8_t*)0x7fff001ff0f5 = 0x0;
    *(uint8_t*)0x7fff001ff0f4 = 0x0;
    *(uint8_t*)0x7fff001ff0f3 = 0x0;
    *(uint8_t*)0x7fff001ff0f2 = 0x0;
    *(uint8_t*)0x7fff001ff0f1 = 0x0;
    *(uint128_t*)0x7fff001ff0f0 = 0x0;

    // 0x140a7fa65: mov qword ptr [rbp - 0x68], rdi
    *(uint64_t*)0x7fff001fedc8 = v4020;

    // 0x140a7fa75: cmp r15, rax
    *(bytes<0>*)<sym> = 0x40dfcfde5a305e11;

    // 0x140a7fa7e: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v4172;

    // 0x140a7fac9: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xaa232470fa2c0491;

    // 0x140a7fad0: mov dword ptr [rbp - 0xb4], esi
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint32_t*)0x7fff001fed7c = 0x0;

    // 0x140a7faf8: mov qword ptr [rbp - 0x10], r13
    *(uint64_t*)0x7fff001fee20 = v4314;

    // 0x140a7fb16: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x7f;
    *(uint8_t*)0x7fff001fed04 = 0xff;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x1f;
    *(uint8_t*)0x7fff001fed01 = 0xf0;
    *(uint64_t*)0x7fff001fed00 = v4356;

    // 0x140a7fb3a: mov qword ptr [rcx + r14], rax
    *(uint8_t*)0x7fff001ff0ef = 0x0;
    *(uint8_t*)0x7fff001ff0ee = 0x0;
    *(uint8_t*)0x7fff001ff0ed = 0x60;
    *(uint8_t*)0x7fff001ff0ec = 0x0;
    *(uint8_t*)0x7fff001ff0eb = 0x0;
    *(uint8_t*)0x7fff001ff0ea = 0x0;
    *(uint8_t*)0x7fff001ff0e9 = 0x4;
    *(uint64_t*)0x7fff001ff0e8 = v4395;

    // 0x140a7fba4: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v4525;

    // 0x140a7fc5c: cmp rsi, rcx
    *(bytes<0>*)<sym> = v4718;

    // 0x140a7fceb: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xedf1cd6ec3d0042a;

    // 0x140a7fcf1: mov dword ptr [rbp - 0xac], eax
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint32_t*)0x7fff001fed84 = 0x0;

    // 0x140a7fd04: mov qword ptr [rbp - 0x38], r13
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v4827;

    // 0x140a7fd31: mov qword ptr [rbp - 0xa0], r11
    *(uint64_t*)0x7fff001fed90 = v4903;

    // 0x140a7fd44: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x7f4e765596838112;

    // 0x140a7fd4e: mov dword ptr [rbp - 0xb0], esi
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint8_t*)0x7fff001fed80 = 0x0;
    *(uint32_t*)0x7fff001fed80 = 0x0;

    // 0x140a7fd95: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x5faf0da1d279a9e6;

    // 0x140a7fda0: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v5128;

    // 0x140a7fdac: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v5143;

    // 0x140a7fe66: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v5335;

    // 0x140a7fedd: mov qword ptr [rbp - 0x98], rax
    *(uint64_t*)0x7fff001fed98 = v5478;

    // 0x140a7ff56: mov ecx, esi
    *(bytes<0>*)<sym> = t304;

    // 0x140a7ff5e: mov qword ptr [rbp - 0x110], r10
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x1;
    *(uint8_t*)0x7fff001fed23 = 0x40;
    *(uint8_t*)0x7fff001fed22 = 0x14;
    *(uint8_t*)0x7fff001fed21 = 0xff;
    *(uint64_t*)0x7fff001fed20 = v5621;

    // 0x140a7ff88: mov ecx, esi
    *(bytes<0>*)<sym> = t305;

    // 0x140a7ffbe: mov ecx, esi
    *(bytes<0>*)<sym> = t306;

    // 0x140a80000: mov ecx, esi
    *(bytes<0>*)<sym> = t307;

    // 0x140a80024: mov qword ptr [rbp - 0x88], r13
    *(uint64_t*)0x7fff001feda8 = v5855;

    // 0x140a8002f: mov qword ptr [rbp - 0x100], r12
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v5870;

    // 0x140a8003a: mov qword ptr [rbp - 0x108], r11
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v5885;

    // 0x140a80044: mov qword ptr [rbp - 0x120], rdi
    *(uint8_t*)0x7fff001fed17 = t308;
    *(uint8_t*)0x7fff001fed16 = t309;
    *(uint8_t*)0x7fff001fed15 = t310;
    *(uint8_t*)0x7fff001fed14 = t311;
    *(uint8_t*)0x7fff001fed13 = t312;
    *(uint8_t*)0x7fff001fed12 = t313;
    *(uint8_t*)0x7fff001fed11 = t314;
    *(uint64_t*)0x7fff001fed10 = v5900;

    // 0x140a80085: mov ecx, esi
    *(bytes<0>*)<sym> = t315;

    // 0x140a800a0: cmp r15, rcx
    *(bytes<0>*)<sym> = t316;

    // 0x140a800d2: and eax, r9d
    *(bytes<0>*)<sym> = t317;

    // 0x140a800d5: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = t318;
    *(uint8_t*)0x7fff001fed6e = t319;
    *(uint8_t*)0x7fff001fed6d = t320;
    *(uint8_t*)0x7fff001fed6c = t321;
    *(uint8_t*)0x7fff001fed6b = t322;
    *(uint8_t*)0x7fff001fed6a = t323;
    *(uint8_t*)0x7fff001fed69 = t324;
    *(uint64_t*)0x7fff001fed68 = v6073;

    // 0x140a8013d: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a80144: mov qword ptr [rbp - 0x60], rsi
    *(uint64_t*)0x7fff001fedd0 = v6208;

    // 0x140a80190: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a80196: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v6316;

    // 0x140a801de: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a801e5: mov qword ptr [rbp - 0x90], rsi
    *(uint64_t*)0x7fff001feda0 = v6417;

    // 0x140a80220: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v6483;

    // 0x140a80231: mov qword ptr [rbp - 0x118], rdi
    *(uint8_t*)0x7fff001fed1f = 0xa4;
    *(uint8_t*)0x7fff001fed1e = 0xce;
    *(uint8_t*)0x7fff001fed1d = 0xdb;
    *(uint8_t*)0x7fff001fed1c = 0x1b;
    *(uint8_t*)0x7fff001fed1b = 0xc5;
    *(uint8_t*)0x7fff001fed1a = 0x62;
    *(uint8_t*)0x7fff001fed19 = 0xc7;
    *(uint64_t*)0x7fff001fed18 = v6514;

    // 0x140a802a2: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v6648;

    // 0x140a802b3: mov qword ptr [rbp - 0xf8], rdx
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v6666;

    // 0x140a802fe: mov qword ptr [rbp - 0xa0], r10
    *(uint8_t*)0x7fff001fed97 = 0xa4;
    *(uint8_t*)0x7fff001fed96 = 0x3f;
    *(uint8_t*)0x7fff001fed95 = 0x8c;
    *(uint8_t*)0x7fff001fed94 = 0x81;
    *(uint8_t*)0x7fff001fed93 = 0x15;
    *(uint8_t*)0x7fff001fed92 = 0xc5;
    *(uint8_t*)0x7fff001fed91 = 0xf7;
    *(uint64_t*)0x7fff001fed90 = v6772;

    // 0x140a8030b: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v6792;

    // 0x140a80313: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v6810;

    // 0x140a803a2: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6985;

    // 0x140a803ba: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x11b3438bc63a8482;

    // 0x140a803ce: mov qword ptr [rbp - 0x88], rsi
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v7035;

    // 0x140a803e0: mov qword ptr [rdx + rbx], rsi
    *(uint8_t*)0x7fff001fed47 = t325;
    *(uint8_t*)0x7fff001fed46 = t326;
    *(uint8_t*)0x7fff001fed45 = t327;
    *(uint8_t*)0x7fff001fed44 = t328;
    *(uint8_t*)0x7fff001fed43 = t329;
    *(uint8_t*)0x7fff001fed42 = t330;
    *(uint8_t*)0x7fff001fed41 = t331;
    *(uint64_t*)0x7fff001fed40 = v7048;

    // 0x140a8041e: mov qword ptr [rcx + rbx], rax
    *(uint8_t*)0x7fff001fed47 = 0x68;
    *(uint8_t*)0x7fff001fed46 = 0x79;
    *(uint8_t*)0x7fff001fed45 = 0x37;
    *(uint8_t*)0x7fff001fed44 = 0x4d;
    *(uint8_t*)0x7fff001fed43 = 0xaf;
    *(uint8_t*)0x7fff001fed42 = 0x56;
    *(uint8_t*)0x7fff001fed41 = 0x81;
    *(uint64_t*)0x7fff001fed40 = v7111;

    // 0x140a80438: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xaf7802ee1496a0e9;

    // 0x140a80482: mov qword ptr [rcx + rsi], r12
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v7213;

    // 0x140a804a1: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x12c20c3a19c95217;

    // 0x140a804dd: mov qword ptr [rbp - 0x98], rbx
    *(uint8_t*)0x7fff001fed9f = 0xf9;
    *(uint8_t*)0x7fff001fed9e = 0x98;
    *(uint8_t*)0x7fff001fed9d = 0xdb;
    *(uint8_t*)0x7fff001fed9c = 0x3d;
    *(uint8_t*)0x7fff001fed9b = 0x76;
    *(uint8_t*)0x7fff001fed9a = 0x60;
    *(uint8_t*)0x7fff001fed99 = 0xa0;
    *(uint64_t*)0x7fff001fed98 = v7337;

    // 0x140a80532: mov qword ptr [rbp - 0x58], r12
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v7319;

    // 0x140a80539: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t332;
    *(uint8_t*)0x7fff001fedce = t333;
    *(uint8_t*)0x7fff001fedcd = t334;
    *(uint8_t*)0x7fff001fedcc = t335;
    *(uint8_t*)0x7fff001fedcb = t336;
    *(uint8_t*)0x7fff001fedca = t337;
    *(uint8_t*)0x7fff001fedc9 = t338;
    *(uint64_t*)0x7fff001fedc8 = v7476;

    // 0x140a80552: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v7506;

    // 0x140a8055a: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v7528;

    // 0x140a805c3: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = 0xbf;
    *(uint8_t*)0x7fff001feda6 = 0x57;
    *(uint8_t*)0x7fff001feda5 = 0xd;
    *(uint8_t*)0x7fff001feda4 = 0x72;
    *(uint8_t*)0x7fff001feda3 = 0xe6;
    *(uint8_t*)0x7fff001feda2 = 0xce;
    *(uint8_t*)0x7fff001feda1 = 0xea;
    *(uint64_t*)0x7fff001feda0 = v7627;

    // 0x140a805d7: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0x49;
    *(uint8_t*)0x7fff001fedd6 = 0x42;
    *(uint8_t*)0x7fff001fedd5 = 0x54;
    *(uint8_t*)0x7fff001fedd4 = 0xf9;
    *(uint8_t*)0x7fff001fedd3 = 0x3f;
    *(uint8_t*)0x7fff001fedd2 = 0x9f;
    *(uint8_t*)0x7fff001fedd1 = 0x83;
    *(uint64_t*)0x7fff001fedd0 = v7647;

    // 0x140a80605: mov qword ptr [rbp - 0x48], rdi
    *(uint8_t*)0x7fff001fedef = t339;
    *(uint8_t*)0x7fff001fedee = t340;
    *(uint8_t*)0x7fff001feded = t341;
    *(uint8_t*)0x7fff001fedec = t342;
    *(uint8_t*)0x7fff001fedeb = t343;
    *(uint8_t*)0x7fff001fedea = t344;
    *(uint8_t*)0x7fff001fede9 = t345;
    *(uint64_t*)0x7fff001fede8 = v7702;

    // 0x140a80700: mov qword ptr [r15], rax
    *(uint8_t*)0x7fff001fee47 = t346;
    *(uint8_t*)0x7fff001fee46 = t347;
    *(uint8_t*)0x7fff001fee45 = t348;
    *(uint8_t*)0x7fff001fee44 = t349;
    *(uint8_t*)0x7fff001fee43 = t350;
    *(uint8_t*)0x7fff001fee42 = t351;
    *(uint8_t*)0x7fff001fee41 = t352;
    *(uint64_t*)0x7fff001fee40 = v8006;

    // 0x140a80703: mov qword ptr [r15 + 8], rdx
    *(uint8_t*)0x7fff001fee4f = t353;
    *(uint8_t*)0x7fff001fee4e = t354;
    *(uint8_t*)0x7fff001fee4d = t355;
    *(uint8_t*)0x7fff001fee4c = t356;
    *(uint8_t*)0x7fff001fee4b = t357;
    *(uint8_t*)0x7fff001fee4a = t358;
    *(uint8_t*)0x7fff001fee49 = t359;
    *(uint64_t*)0x7fff001fee48 = v7996;

    // 0x140a80763: mov qword ptr [rbp - 0x18], rdi
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v8145;

    // 0x140a8078c: mov qword ptr [r15 + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t360;
    *(uint8_t*)0x7fff001fee76 = t361;
    *(uint8_t*)0x7fff001fee75 = t362;
    *(uint8_t*)0x7fff001fee74 = t363;
    *(uint8_t*)0x7fff001fee73 = t364;
    *(uint8_t*)0x7fff001fee72 = t365;
    *(uint8_t*)0x7fff001fee71 = t366;
    *(uint64_t*)0x7fff001fee70 = v8206;

    // 0x140a807c2: mov qword ptr [r15 + 0x50], rcx
    *(uint8_t*)0x7fff001fee97 = t367;
    *(uint8_t*)0x7fff001fee96 = t368;
    *(uint8_t*)0x7fff001fee95 = t369;
    *(uint8_t*)0x7fff001fee94 = t370;
    *(uint8_t*)0x7fff001fee93 = t371;
    *(uint8_t*)0x7fff001fee92 = t372;
    *(uint8_t*)0x7fff001fee91 = t373;
    *(uint64_t*)0x7fff001fee90 = v8261;

    // 0x140a80849: mov qword ptr [r15 + 0x88], rbx
    *(uint8_t*)0x7fff001feecf = t374;
    *(uint8_t*)0x7fff001feece = t375;
    *(uint8_t*)0x7fff001feecd = t376;
    *(uint8_t*)0x7fff001feecc = t377;
    *(uint8_t*)0x7fff001feecb = t378;
    *(uint8_t*)0x7fff001feeca = t379;
    *(uint8_t*)0x7fff001feec9 = t380;
    *(uint64_t*)0x7fff001feec8 = v8438;

    // 0x140a808b8: mov qword ptr [r15 + 0xe8], rdi
    *(uint8_t*)0x7fff001fef2f = t381;
    *(uint8_t*)0x7fff001fef2e = t382;
    *(uint8_t*)0x7fff001fef2d = t383;
    *(uint8_t*)0x7fff001fef2c = t384;
    *(uint8_t*)0x7fff001fef2b = t385;
    *(uint8_t*)0x7fff001fef2a = t386;
    *(uint8_t*)0x7fff001fef29 = t387;
    *(uint64_t*)0x7fff001fef28 = v8604;

    // 0x140a808fa: mov qword ptr [r15 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v8687;

    // 0x140a80910: mov qword ptr [r15 + 0x100], rsi
    *(uint8_t*)0x7fff001fef47 = t388;
    *(uint8_t*)0x7fff001fef46 = t389;
    *(uint8_t*)0x7fff001fef45 = t390;
    *(uint8_t*)0x7fff001fef44 = t391;
    *(uint8_t*)0x7fff001fef43 = t392;
    *(uint8_t*)0x7fff001fef42 = t393;
    *(uint8_t*)0x7fff001fef41 = t394;
    *(uint64_t*)0x7fff001fef40 = v8710;

    // 0x140a80933: mov qword ptr [r15 + 0x108], rax
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint64_t*)0x7fff001fef48 = v8741;

    // 0x140a8093e: mov qword ptr [r15 + 0x120], rax
    *(uint8_t*)0x7fff001fef67 = t395;
    *(uint8_t*)0x7fff001fef66 = t396;
    *(uint8_t*)0x7fff001fef65 = t397;
    *(uint8_t*)0x7fff001fef64 = t398;
    *(uint8_t*)0x7fff001fef63 = t399;
    *(uint8_t*)0x7fff001fef62 = t400;
    *(uint8_t*)0x7fff001fef61 = t401;
    *(uint64_t*)0x7fff001fef60 = v8760;

    // 0x140a80a00: mov qword ptr [r15 + 0x128], rax
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = v8787;

    // 0x140a80a78: mov qword ptr [r10 + 0x150], rsi
    *(uint8_t*)0x7fff001fef97 = t402;
    *(uint8_t*)0x7fff001fef96 = t403;
    *(uint8_t*)0x7fff001fef95 = t404;
    *(uint8_t*)0x7fff001fef94 = t405;
    *(uint8_t*)0x7fff001fef93 = t406;
    *(uint8_t*)0x7fff001fef92 = t407;
    *(uint8_t*)0x7fff001fef91 = t408;
    *(uint64_t*)0x7fff001fef90 = v8905;

    // 0x140a80a7f: mov qword ptr [r10 + 0x168], rdx
    *(uint64_t*)0x7fff001fefa8 = v9091;

    // 0x140a80a86: mov qword ptr [r10 + 0x160], rax
    *(uint64_t*)0x7fff001fefa0 = v9083;

    // 0x140a80b4f: mov qword ptr [r12 + 0x170], r10
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v9310;

    // 0x140a80bb7: mov qword ptr [r12 + 0x198], r8
    *(uint8_t*)0x7fff001fefdf = t409;
    *(uint8_t*)0x7fff001fefde = t410;
    *(uint8_t*)0x7fff001fefdd = t411;
    *(uint8_t*)0x7fff001fefdc = t412;
    *(uint8_t*)0x7fff001fefdb = t413;
    *(uint8_t*)0x7fff001fefda = t414;
    *(uint8_t*)0x7fff001fefd9 = t415;
    *(uint64_t*)0x7fff001fefd8 = v9435;

    // 0x140a80bd3: mov qword ptr [r12 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v9464;

    // 0x14040707a: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x40;
    *(uint8_t*)0x7fff001fee39 = 0x70;
    *(uint64_t*)0x7fff001fee38 = 0x14040707f;

    // 0x140407087: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x40;
    *(uint8_t*)0x7fff001feff9 = 0x70;
    *(uint64_t*)0x7fff001feff8 = 0x14040708b;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t416;
    *(uint8_t*)0x7fff001feff6 = t417;
    *(uint8_t*)0x7fff001feff5 = t418;
    *(uint8_t*)0x7fff001feff4 = t419;
    *(uint8_t*)0x7fff001feff3 = t420;
    *(uint8_t*)0x7fff001feff2 = t421;
    *(uint8_t*)0x7fff001feff1 = t422;
    *(uint64_t*)0x7fff001feff0 = v9659;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t423;
    *(uint8_t*)0x7fff001fefee = t424;
    *(uint8_t*)0x7fff001fefed = t425;
    *(uint8_t*)0x7fff001fefec = t426;
    *(uint8_t*)0x7fff001fefeb = t427;
    *(uint8_t*)0x7fff001fefea = t428;
    *(uint8_t*)0x7fff001fefe9 = t429;
    *(uint64_t*)0x7fff001fefe8 = v9667;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t430;
    *(uint8_t*)0x7fff001fefe6 = t431;
    *(uint8_t*)0x7fff001fefe5 = t432;
    *(uint8_t*)0x7fff001fefe4 = t433;
    *(uint8_t*)0x7fff001fefe3 = t434;
    *(uint8_t*)0x7fff001fefe2 = t435;
    *(uint8_t*)0x7fff001fefe1 = t436;
    *(uint64_t*)0x7fff001fefe0 = v9699;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t437;
    *(uint8_t*)0x7fff001fefde = t438;
    *(uint8_t*)0x7fff001fefdd = t439;
    *(uint8_t*)0x7fff001fefdc = t440;
    *(uint8_t*)0x7fff001fefdb = t441;
    *(uint8_t*)0x7fff001fefda = t442;
    *(uint8_t*)0x7fff001fefd9 = t443;
    *(uint64_t*)0x7fff001fefd8 = v9697;

    // 0x140150009: call r9
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x15;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = 0x14015000c;

    // 0x140097d8e: push rsi
    *(uint8_t*)0x7fff001fefa7 = t444;
    *(uint8_t*)0x7fff001fefa6 = t445;
    *(uint8_t*)0x7fff001fefa5 = t446;
    *(uint8_t*)0x7fff001fefa4 = t447;
    *(uint8_t*)0x7fff001fefa3 = t448;
    *(uint8_t*)0x7fff001fefa2 = t449;
    *(uint8_t*)0x7fff001fefa1 = t450;
    *(uint64_t*)0x7fff001fefa0 = v9781;

    // 0x140097d8f: push rdi
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint64_t*)0x7fff001fef98 = v9818;

    // 0x140097d90: push rbx
    *(uint8_t*)0x7fff001fef97 = t451;
    *(uint8_t*)0x7fff001fef96 = t452;
    *(uint8_t*)0x7fff001fef95 = t453;
    *(uint8_t*)0x7fff001fef94 = t454;
    *(uint8_t*)0x7fff001fef93 = t455;
    *(uint8_t*)0x7fff001fef92 = t456;
    *(uint8_t*)0x7fff001fef91 = t457;
    *(uint64_t*)0x7fff001fef90 = v9831;

    // 0x140097e17: test r11, rcx
    *(bytes<0>*)<sym> = t458;
```
