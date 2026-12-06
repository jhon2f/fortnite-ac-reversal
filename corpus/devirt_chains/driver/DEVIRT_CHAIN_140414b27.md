# Devirtualized pseudocode — chain driver_140414b27

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140414b27` |
| seed | `0xe9b56125673149e1` |
| insns_emulated | `1636` |
| expected_insns | `1505` |
| halt_reason | `cpu_fault=1 (disasm='div r8' va=0x140097e22)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x140097e22` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1476 |
| raw mem_writes | 1526 |
| stmts after lifting | 3002 |
| constant-only writes before fold | 1674 |
| constant-only writes after fold  | 1674 |
| byte-stores coalesced | 158 |
| stmts killed by DCE | 1087 |
| CSE duplicate RHS avoided | 17 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.09 |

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
    t1 = (v2889 - v2805)
    t2 = (v2891 - v2822)
    t3 = (v2918 + v2910)
    t4 = (v2822 + v2805)
    t5 = (v2932 + v2928)
    t6 = (v3362 ^ v3360)
    t7 = (v3366 * v3360)
    t8 = (v3377 >> 0x3c)
    t9 = (v3386 >> 0x20)
   t10 = (v3388 >> (zext<64>(extract<7:0>(v3379)) & 0x3f))
   t11 = (v3404 ^ v3402)
   t12 = (v3406 * v3402)
   t13 = (v3417 >> 0x3c)
   t14 = (v3437 >> 0x20)
   t15 = (v3439 >> (zext<64>(extract<7:0>(v3419)) & 0x3f))
   t16 = (v3395 ^ v3373)
   t17 = (v3453 * v3360)
   t18 = (v3446 ^ v3413)
   t19 = (v3464 * v3402)
   t20 = (v3471 ^ v3460)
   t21 = (v3482 ^ v3475)
   t22 = (v3504 ^ v3491)
   t23 = (v3506 * v3491)
   t24 = (v3517 >> 0x3c)
   t25 = (v3526 >> 0x20)
   t26 = (v3528 >> (zext<64>(extract<7:0>(v3519)) & 0x3f))
   t27 = (v3535 ^ v3513)
   t28 = (v3542 * v3491)
   t29 = (v3549 ^ v3460)
   t30 = (v3571 ^ v3564)
   t31 = (v3573 | v3484)
   t32 = concat(extract<63:8>(v3484), ((v3605 == 1) ? 0x1 : 0x0))
   t33 = (v3611 ^ v3609)
   t34 = (v3613 * v3609)
   t35 = (v3624 >> 0x3c)
   t36 = (v3633 >> 0x20)
   t37 = (v3635 >> (zext<64>(extract<7:0>(v3626)) & 0x3f))
   t38 = (v3642 ^ v3620)
   t39 = (v3649 * v3609)
   t40 = concat(extract<63:8>(v3484), (((v3605 == 1) ? 0x1 : 0x0) & 0x1))
   t41 = (v3656 ^ v3460)
   t42 = concat(0x0, ((v3682 == 1) ? 0x1 : 0x0))
   t43 = zext<?>(v3689)
   t44 = zext<?>(v3692)
   t45 = concat(extract<63:8>(v3667), 0x1)
   t46 = (v4087 | v4094)
   t47 = (v4148 * v4130)
   t48 = (v4154 + v4150)
   t49 = (v4156 * v2050)
   t50 = (v4181 + v2058)
   t51 = concat(extract<63:8>(v4254), 0x60)
   t52 = (v4286 - v4277)
   t53 = (v4296 + v4288)
   t54 = (v4277 + v4310)
   t55 = (v4312 + v4306)
   t56 = (v4363 - v4310)
   t57 = (v4375 + v4365)
   t58 = (v4375 + v4284)
   t59 = (v4427 - v4421)
   t60 = (v4356 + v4310)
   t61 = (v4443 + v4421)
   t62 = (v4451 + v4461)
   t63 = (v4365 + v4553)
   t64 = (v4553 + v4284)
   t65 = (v4569 - v4577)
   t66 = (v4544 + v4310)
   t67 = (v4593 + v4577)
   t68 = (v4601 + v4589)
   t69 = (v5455 ^ v5453)
   t70 = (v5457 * v5453)
   t71 = (v5468 >> 0x3c)
   t72 = (v5477 >> 0x20)
   t73 = (v5479 >> (zext<64>(extract<7:0>(v5470)) & 0x3f))
   t74 = (v5486 ^ v5464)
   t75 = (v5493 * v5453)
   t76 = (v5500 ^ v3460)
   t77 = (v5525 - v5445)
   t78 = (v5527 - v5521)
   t79 = (v5585 + v5535)
   t80 = (v5587 * v3693)
   t81 = (v5521 + v5613)
   t82 = (v5617 + v5445)
   t83 = (v5635 - v5613)
   t84 = (v5651 - v5619)
   t85 = (v5643 - v5661)
   t86 = (v5673 + v5665)
   t87 = (v5619 + v5683)
   t88 = (v5685 + v5661)
   t89 = (v5701 + v5693)
   t90 = (v5749 - v4488)
   t91 = (v5759 + v5751)
   t92 = (v5794 | v4112)
   t93 = (v5761 * v5801)
   t94 = (v5808 + v4508)
   t95 = (v5831 * v5801)
   t96 = (v5837 + v5833)
   t97 = (v5858 * v2805)
   t98 = (v5874 + v5866)
   t99 = -(v5886)
  t100 = (v5904 + v5886)
  t101 = (v5916 | v4067)
  t102 = -(v5908)
  t103 = (v5933 * v5918)
  t104 = (v5941 + v5925)
  t105 = (v5975 - v5968)
  t106 = (v5985 + v5977)
  t107 = (v5987 * v5801)
  t108 = (v5997 + v6005)
  t109 = (v6037 - v6030)
  t110 = (v6047 + v6039)
  t111 = (v6049 * v5801)
  t112 = (v6063 + v6057)
  t113 = (v6090 * v4130)
  t114 = (v6096 + v6092)
  t115 = (v6098 * v3364)
  t116 = (v6201 + v5504)
  t117 = (v6209 * v6217)
  t118 = (v6217 | v6185)
  t119 = (v6271 * v6223)
  t120 = (v6253 + v6279)
  t121 = (v6291 - v6283)
  t122 = (v6317 + v6279)
  t123 = (v6333 + v6325)
  t124 = (v6335 + v6345)
  t125 = (v6219 + v6187)
  t126 = (v6376 - v6368)
  t127 = (v6386 + v6368)
  t128 = (v6388 + v6396)
  t129 = (v6561 * v6223)
  t130 = (v6551 - v6569)
  t131 = (v6581 + v6573)
  t132 = (v6573 - v6591)
  t133 = (v6603 + v6595)
  t134 = (v6633 + v6569)
  t135 = (v6641 + v6591)
  t136 = (v6665 + v6657)
  t137 = (v6667 + v5715)
  t138 = (v7017 ^ v7015)
  t139 = (v7019 * v7015)
  t140 = (v7030 >> 0x3c)
  t141 = (v7039 >> 0x20)
  t142 = (v7041 >> (zext<64>(extract<7:0>(v7032)) & 0x3f))
  t143 = (v7057 ^ v7055)
  t144 = (v7059 * v7055)
  t145 = (v7070 >> 0x3c)
  t146 = (v7079 >> 0x20)
  t147 = (v7081 >> (zext<64>(extract<7:0>(v7072)) & 0x3f))
  t148 = (v7048 ^ v7026)
  t149 = (v7095 * v7015)
  t150 = (v7088 ^ v7066)
  t151 = (v7106 * v7055)
  t152 = (v7119 ^ v7117)
  t153 = (v7121 * v7117)
  t154 = (v7132 >> 0x3c)
  t155 = (v7141 >> 0x20)
  t156 = (v7143 >> (zext<64>(extract<7:0>(v7134)) & 0x3f))
  t157 = (v7150 ^ v7128)
  t158 = (v7157 * v7117)
  t159 = (v7164 ^ v7113)
  t160 = (v7177 ^ v7175)
  t161 = (v7179 * v7175)
  t162 = (v7190 >> 0x3c)
  t163 = (v7199 >> 0x20)
  t164 = (v7201 >> (zext<64>(extract<7:0>(v7192)) & 0x3f))
  t165 = (v7215 ^ v7168)
  t166 = (v7208 ^ v7186)
  t167 = (v7224 * v7175)
  t168 = (v7231 ^ v7113)
  t169 = (v7242 ^ v7235)
  t170 = (v7266 * v7253)
  t171 = (v7268 + 0x600000000400)
  t172 = (v7293 + v5839)
  t173 = (v7316 ^ v7113)
  t174 = (v7336 + v7318)
  t175 = (v7244 | v7217)
  t176 = concat(0x0, ((v7358 == 1) ? 0x1 : 0x0))
  t177 = (v6720 ^ v7362)
  t178 = (v7364 * v7362)
  t179 = (v7375 >> 0x3c)
  t180 = (v7384 >> 0x20)
  t181 = (v7386 >> (zext<64>(extract<7:0>(v7377)) & 0x3f))
  t182 = (v7393 ^ v7371)
  t183 = (v7400 * v7362)
  t184 = (v7407 ^ v7113)
  t185 = concat(0x0, ((v7426 == 1) ? 0x1 : 0x0))
  t186 = zext<?>(v7432)
  t187 = (v7338 * v7433)
  t188 = (v7708 - v7451)
  t189 = (v7718 + v7451)
  t190 = (v8032 - v8024)
  t191 = (v8042 + v8034)
  t192 = concat(extract<63:8>(v8024), 0x1)
  t193 = (v8279 - v8096)
  t194 = (v8479 - v8096)
  t195 = (v8481 - v8302)
  t196 = (v8501 ^ v8497)
  t197 = (v8503 * v8497)
  t198 = (v8514 >> 0x3c)
  t199 = (v8523 >> 0x20)
  t200 = (v8525 >> (zext<64>(extract<7:0>(v8516)) & 0x3f))
  t201 = (v8539 + v8489)
  t202 = (v8532 ^ v8510)
  t203 = (v8549 * v8497)
  t204 = (v8562 ^ v8560)
  t205 = (v8566 * v8560)
  t206 = (v8577 >> 0x3c)
  t207 = (v8586 >> 0x20)
  t208 = (v8588 >> (zext<64>(extract<7:0>(v8579)) & 0x3f))
  t209 = (v8595 ^ v8573)
  t210 = (v8602 * v8560)
  t211 = (v8556 ^ v8609)
  t212 = (v8620 ^ v8613)
  t213 = (v8499 ^ v8629)
  t214 = (v8631 * v8629)
  t215 = (v8642 >> 0x3c)
  t216 = (v8651 >> 0x20)
  t217 = (v8653 >> (zext<64>(extract<7:0>(v8644)) & 0x3f))
  t218 = (v8660 ^ v8638)
  t219 = (v8667 * v8629)
  t220 = (v8674 ^ v8609)
  t221 = (v8687 ^ v8685)
  t222 = (v8689 * v8685)
  t223 = (v8700 >> 0x3c)
  t224 = (v8709 >> 0x20)
  t225 = (v8711 >> (zext<64>(extract<7:0>(v8702)) & 0x3f))
  t226 = (v8725 ^ v8678)
  t227 = (v8727 | v8622)
  t228 = (v8718 ^ v8696)
  t229 = (v8741 * v8685)
  t230 = (v8748 ^ v8609)
  t231 = (v8759 ^ v8752)
  t232 = (v8096 + v8302)
  t233 = (v8806 - v8798)
  t234 = zext<?>(v8837)
  t235 = (v8761 | v8734)
  t236 = concat(0x0, ((v8857 == 0) ? 0x1 : 0x0))
  t237 = (v8885 - v8877)
  t238 = (v8096 + v7731)
  t239 = (v8895 + v8302)
  t240 = (v8927 + v8919)
  t241 = concat(extract<63:8>(v8877), 0x84)
  t242 = (v9100 * v9102)
  t243 = (v9092 + v9102)
  t244 = (v9104 + v9092)
  t245 = (v9173 + v7272)
  t246 = (v9183 * v7253)
  t247 = (v9189 + v9185)
  t248 = (v9191 + v9224)
  t249 = (v9236 + v7297)
  t250 = (v9258 + v9246)
  t251 = (v9600 - v7809)
  t252 = (v9655 + v9653)
  t253 = (v9670 - v9657)
  t254 = (v9645 + v9672)
  t255 = (v9653 + v9690)
  t256 = -(v9694)
  t257 = (v9710 - v9655)
  t258 = (v9720 + v9712)
  t259 = (v9755 + v9747)
  t260 = (v9767 + v9757)
  t261 = (v9777 * v7433)
  t262 = (v9783 + v9779)
  t263 = (v9779 - v9793)
  t264 = (v9811 + v9803)
  t265 = (v9833 + v9825)
  t266 = (v9825 - v9845)
  t267 = (v9857 + v9849)
  t268 = (v9880 - v9887)
  t269 = (v9905 + v9897)
  t270 = (v9927 * v9887)
  t271 = (v9919 + v9887)
  t272 = (v9929 - v9919)
  t273 = -(v9919)
  t274 = (v10000 * v10002)
  t275 = (v10077 + v10069)
  t276 = (v10099 + v10091)
  t277 = (v9690 + v9657)
  t278 = (v10141 + v10133)
  t279 = (v10178 + v10176)
  t280 = (v10182 - v10180)
  t281 = (v10196 + v10180)
  t282 = (v10225 + v10178)
  t283 = (v10227 + v8006)
  t284 = (v10254 * v7433)
  t285 = (v10268 + v10260)
  t286 = (v10290 + v10282)
  t287 = (v10256 + v10176)
  t288 = (v10304 + v9793)
  t289 = (v10320 + v9845)
  t290 = (v10360 + v10352)
  t291 = (v10362 + v8969)
  t292 = extract<63:56>(v2048)
  t293 = extract<55:48>(v2048)
  t294 = extract<47:40>(v2048)
  t295 = extract<39:32>(v2048)
  t296 = extract<31:24>(v2048)
  t297 = extract<23:16>(v2048)
  t298 = extract<15:8>(v2048)
  t299 = extract<63:56>(v2050)
  t300 = extract<55:48>(v2050)
  t301 = extract<47:40>(v2050)
  t302 = extract<39:32>(v2050)
  t303 = extract<31:24>(v2050)
  t304 = extract<23:16>(v2050)
  t305 = extract<15:8>(v2050)
  t306 = extract<63:56>(v2054)
  t307 = extract<55:48>(v2054)
  t308 = extract<47:40>(v2054)
  t309 = extract<39:32>(v2054)
  t310 = extract<31:24>(v2054)
  t311 = extract<23:16>(v2054)
  t312 = extract<15:8>(v2054)
  t313 = extract<63:56>(v2058)
  t314 = extract<55:48>(v2058)
  t315 = extract<47:40>(v2058)
  t316 = extract<39:32>(v2058)
  t317 = extract<31:24>(v2058)
  t318 = extract<23:16>(v2058)
  t319 = extract<15:8>(v2058)
  t320 = extract<63:56>(v2056)
  t321 = extract<55:48>(v2056)
  t322 = extract<47:40>(v2056)
  t323 = extract<39:32>(v2056)
  t324 = extract<31:24>(v2056)
  t325 = extract<23:16>(v2056)
  t326 = extract<15:8>(v2056)
  t327 = extract<63:56>(v2051)
  t328 = extract<55:48>(v2051)
  t329 = extract<47:40>(v2051)
  t330 = extract<39:32>(v2051)
  t331 = extract<31:24>(v2051)
  t332 = extract<23:16>(v2051)
  t333 = extract<15:8>(v2051)
  t334 = extract<63:56>(v2053)
  t335 = extract<55:48>(v2053)
  t336 = extract<47:40>(v2053)
  t337 = extract<39:32>(v2053)
  t338 = extract<31:24>(v2053)
  t339 = extract<23:16>(v2053)
  t340 = extract<15:8>(v2053)
  t341 = extract<63:56>(v2055)
  t342 = extract<55:48>(v2055)
  t343 = extract<47:40>(v2055)
  t344 = extract<39:32>(v2055)
  t345 = extract<31:24>(v2055)
  t346 = extract<23:16>(v2055)
  t347 = extract<15:8>(v2055)
  t348 = extract<63:56>(v2057)
  t349 = extract<55:48>(v2057)
  t350 = extract<47:40>(v2057)
  t351 = extract<39:32>(v2057)
  t352 = extract<31:24>(v2057)
  t353 = extract<23:16>(v2057)
  t354 = extract<15:8>(v2057)
  t355 = extract<63:56>(v2403)
  t356 = extract<55:48>(v2403)
  t357 = extract<47:40>(v2403)
  t358 = extract<39:32>(v2403)
  t359 = extract<31:24>(v2403)
  t360 = extract<23:16>(v2403)
  t361 = extract<15:8>(v2403)
  t362 = extract<63:56>(v2059)
  t363 = extract<55:48>(v2059)
  t364 = extract<47:40>(v2059)
  t365 = extract<39:32>(v2059)
  t366 = extract<31:24>(v2059)
  t367 = extract<23:16>(v2059)
  t368 = extract<15:8>(v2059)
  t369 = extract<63:56>(v2049)
  t370 = extract<55:48>(v2049)
  t371 = extract<47:40>(v2049)
  t372 = extract<39:32>(v2049)
  t373 = extract<31:24>(v2049)
  t374 = extract<23:16>(v2049)
  t375 = extract<15:8>(v2049)
  t376 = extract<63:56>(v2805)
  t377 = extract<55:48>(v2805)
  t378 = extract<47:40>(v2805)
  t379 = extract<39:32>(v2805)
  t380 = extract<31:24>(v2805)
  t381 = extract<23:16>(v2805)
  t382 = extract<15:8>(v2805)
  t383 = extract<63:56>(v2891)
  t384 = extract<55:48>(v2891)
  t385 = extract<47:40>(v2891)
  t386 = extract<39:32>(v2891)
  t387 = extract<31:24>(v2891)
  t388 = extract<23:16>(v2891)
  t389 = extract<15:8>(v2891)
  t390 = extract<63:56>(v3364)
  t391 = extract<55:48>(v3364)
  t392 = extract<47:40>(v3364)
  t393 = extract<39:32>(v3364)
  t394 = extract<31:24>(v3364)
  t395 = extract<23:16>(v3364)
  t396 = extract<15:8>(v3364)
  t397 = extract<63:56>(v3460)
  t398 = extract<55:48>(v3460)
  t399 = extract<47:40>(v3460)
  t400 = extract<39:32>(v3460)
  t401 = extract<31:24>(v3460)
  t402 = extract<23:16>(v3460)
  t403 = extract<15:8>(v3460)
  t404 = (v3667 - v3674)
  t405 = (((v3605 == 1) ? 0x1 : 0x0) & 0x1)
  t406 = zext<?>(v3688)
  t407 = (extract<31:0>(v3686) & v3689)
  t408 = extract<63:56>(v3693)
  t409 = extract<55:48>(v3693)
  t410 = extract<47:40>(v3693)
  t411 = extract<39:32>(v3693)
  t412 = extract<31:24>(v3692)
  t413 = extract<23:16>(v3692)
  t414 = extract<15:8>(v3692)
  t415 = extract<63:56>(v4094)
  t416 = extract<55:48>(v4094)
  t417 = extract<47:40>(v4094)
  t418 = extract<39:32>(v4094)
  t419 = extract<63:56>(v4112)
  t420 = extract<55:48>(v4112)
  t421 = extract<47:40>(v4112)
  t422 = extract<39:32>(v4112)
  t423 = extract<31:24>(v4112)
  t424 = extract<23:16>(v4112)
  t425 = extract<15:8>(v4112)
  t426 = extract<63:56>(v4130)
  t427 = extract<55:48>(v4130)
  t428 = extract<47:40>(v4130)
  t429 = extract<39:32>(v4130)
  t430 = extract<31:24>(v4130)
  t431 = extract<23:16>(v4130)
  t432 = extract<15:8>(v4130)
  t433 = extract<63:56>(v4166)
  t434 = extract<55:48>(v4166)
  t435 = extract<47:40>(v4166)
  t436 = extract<39:32>(v4166)
  t437 = extract<31:24>(v4166)
  t438 = extract<23:16>(v4166)
  t439 = extract<15:8>(v4166)
  t440 = extract<63:56>(v4183)
  t441 = extract<55:48>(v4183)
  t442 = extract<47:40>(v4183)
  t443 = extract<39:32>(v4183)
  t444 = extract<31:24>(v4183)
  t445 = extract<23:16>(v4183)
  t446 = extract<15:8>(v4183)
  t447 = extract<63:56>(v4215)
  t448 = extract<55:48>(v4215)
  t449 = extract<47:40>(v4215)
  t450 = extract<39:32>(v4215)
  t451 = extract<31:24>(v4215)
  t452 = extract<23:16>(v4215)
  t453 = extract<15:8>(v4215)
  t454 = extract<63:56>(v4241)
  t455 = extract<55:48>(v4241)
  t456 = extract<47:40>(v4241)
  t457 = extract<39:32>(v4241)
  t458 = extract<31:24>(v4241)
  t459 = extract<23:16>(v4241)
  t460 = extract<15:8>(v4241)
  t461 = extract<63:56>(v4254)
  t462 = extract<55:48>(v4254)
  t463 = extract<47:40>(v4254)
  t464 = extract<39:32>(v4254)
  t465 = extract<31:24>(v4254)
  t466 = extract<23:16>(v4254)
  t467 = extract<15:8>(v4254)
  t468 = extract<63:56>(v5715)
  t469 = extract<55:48>(v5715)
  t470 = extract<47:40>(v5715)
  t471 = extract<39:32>(v5715)
  t472 = extract<31:24>(v5715)
  t473 = extract<23:16>(v5715)
  t474 = extract<15:8>(v5715)
  t475 = extract<63:56>(v5736)
  t476 = extract<55:48>(v5736)
  t477 = extract<47:40>(v5736)
  t478 = extract<39:32>(v5736)
  t479 = extract<31:24>(v5736)
  t480 = extract<23:16>(v5736)
  t481 = extract<15:8>(v5736)
  t482 = extract<63:56>(v5812)
  t483 = extract<55:48>(v5812)
  t484 = extract<47:40>(v5812)
  t485 = extract<39:32>(v5812)
  t486 = extract<31:24>(v5812)
  t487 = extract<23:16>(v5812)
  t488 = extract<15:8>(v5812)
  t489 = extract<63:56>(v5839)
  t490 = extract<55:48>(v5839)
  t491 = extract<47:40>(v5839)
  t492 = extract<39:32>(v5839)
  t493 = extract<31:24>(v5839)
  t494 = extract<23:16>(v5839)
  t495 = extract<15:8>(v5839)
  t496 = extract<63:56>(v5945)
  t497 = extract<55:48>(v5945)
  t498 = extract<47:40>(v5945)
  t499 = extract<39:32>(v5945)
  t500 = extract<31:24>(v5945)
  t501 = extract<23:16>(v5945)
  t502 = extract<15:8>(v5945)
  t503 = extract<63:56>(v6009)
  t504 = extract<55:48>(v6009)
  t505 = extract<47:40>(v6009)
  t506 = extract<39:32>(v6009)
  t507 = extract<31:24>(v6009)
  t508 = extract<23:16>(v6009)
  t509 = extract<15:8>(v6009)
  t510 = extract<63:56>(v6071)
  t511 = extract<55:48>(v6071)
  t512 = extract<47:40>(v6071)
  t513 = extract<39:32>(v6071)
  t514 = extract<31:24>(v6071)
  t515 = extract<23:16>(v6071)
  t516 = extract<15:8>(v6071)
  t517 = extract<63:56>(v6106)
  t518 = extract<55:48>(v6106)
  t519 = extract<47:40>(v6106)
  t520 = extract<39:32>(v6106)
  t521 = extract<31:24>(v6106)
  t522 = extract<23:16>(v6106)
  t523 = extract<15:8>(v6106)
  t524 = extract<63:56>(v6349)
  t525 = extract<55:48>(v6349)
  t526 = extract<47:40>(v6349)
  t527 = extract<39:32>(v6349)
  t528 = extract<31:24>(v6349)
  t529 = extract<23:16>(v6349)
  t530 = extract<15:8>(v6349)
  t531 = extract<63:56>(v6400)
  t532 = extract<55:48>(v6400)
  t533 = extract<47:40>(v6400)
  t534 = extract<39:32>(v6400)
  t535 = extract<31:24>(v6400)
  t536 = extract<23:16>(v6400)
  t537 = extract<15:8>(v6400)
  t538 = extract<63:56>(v6691)
  t539 = extract<55:48>(v6691)
  t540 = extract<47:40>(v6691)
  t541 = extract<39:32>(v6691)
  t542 = extract<31:24>(v6691)
  t543 = extract<23:16>(v6691)
  t544 = extract<15:8>(v6691)
  t545 = extract<63:56>(v7253)
  t546 = extract<55:48>(v7253)
  t547 = extract<47:40>(v7253)
  t548 = extract<39:32>(v7253)
  t549 = extract<31:24>(v7253)
  t550 = extract<23:16>(v7253)
  t551 = extract<15:8>(v7253)
  t552 = extract<63:56>(v7272)
  t553 = extract<55:48>(v7272)
  t554 = extract<47:40>(v7272)
  t555 = extract<39:32>(v7272)
  t556 = extract<31:24>(v7272)
  t557 = extract<23:16>(v7272)
  t558 = extract<15:8>(v7272)
  t559 = extract<63:56>(v7297)
  t560 = extract<55:48>(v7297)
  t561 = extract<47:40>(v7297)
  t562 = extract<39:32>(v7297)
  t563 = extract<31:24>(v7297)
  t564 = extract<23:16>(v7297)
  t565 = extract<15:8>(v7297)
  t566 = extract<63:56>(v7318)
  t567 = extract<55:48>(v7318)
  t568 = extract<47:40>(v7318)
  t569 = extract<39:32>(v7318)
  t570 = extract<31:24>(v7318)
  t571 = extract<23:16>(v7318)
  t572 = extract<15:8>(v7318)
  t573 = (v7411 - v7418)
  t574 = (extract<31:0>(v7430) & extract<31:0>(v7360))
  t575 = extract<63:56>(v7433)
  t576 = extract<55:48>(v7433)
  t577 = extract<47:40>(v7433)
  t578 = extract<39:32>(v7433)
  t579 = extract<31:24>(v7432)
  t580 = extract<23:16>(v7432)
  t581 = extract<15:8>(v7432)
  t582 = extract<63:56>(v7731)
  t583 = extract<55:48>(v7731)
  t584 = extract<47:40>(v7731)
  t585 = extract<39:32>(v7731)
  t586 = extract<31:24>(v7731)
  t587 = extract<23:16>(v7731)
  t588 = extract<15:8>(v7731)
  t589 = extract<63:56>(v7744)
  t590 = extract<55:48>(v7744)
  t591 = extract<47:40>(v7744)
  t592 = extract<39:32>(v7744)
  t593 = extract<31:24>(v7744)
  t594 = extract<23:16>(v7744)
  t595 = extract<15:8>(v7744)
  t596 = extract<63:56>(v7757)
  t597 = extract<55:48>(v7757)
  t598 = extract<47:40>(v7757)
  t599 = extract<39:32>(v7757)
  t600 = extract<31:24>(v7757)
  t601 = extract<23:16>(v7757)
  t602 = extract<15:8>(v7757)
  t603 = extract<63:56>(v7770)
  t604 = extract<55:48>(v7770)
  t605 = extract<47:40>(v7770)
  t606 = extract<39:32>(v7770)
  t607 = extract<31:24>(v7770)
  t608 = extract<23:16>(v7770)
  t609 = extract<15:8>(v7770)
  t610 = extract<63:56>(v7783)
  t611 = extract<55:48>(v7783)
  t612 = extract<47:40>(v7783)
  t613 = extract<39:32>(v7783)
  t614 = extract<31:24>(v7783)
  t615 = extract<23:16>(v7783)
  t616 = extract<15:8>(v7783)
  t617 = extract<63:56>(v7796)
  t618 = extract<55:48>(v7796)
  t619 = extract<47:40>(v7796)
  t620 = extract<39:32>(v7796)
  t621 = extract<31:24>(v7796)
  t622 = extract<23:16>(v7796)
  t623 = extract<15:8>(v7796)
  t624 = extract<63:56>(v7809)
  t625 = extract<55:48>(v7809)
  t626 = extract<47:40>(v7809)
  t627 = extract<39:32>(v7809)
  t628 = extract<31:24>(v7809)
  t629 = extract<23:16>(v7809)
  t630 = extract<15:8>(v7809)
  t631 = (extract<31:0>(v8835) >> 0xc)
  t632 = extract<63:56>(v8969)
  t633 = extract<55:48>(v8969)
  t634 = extract<47:40>(v8969)
  t635 = extract<39:32>(v8969)
  t636 = extract<31:24>(v8969)
  t637 = extract<23:16>(v8969)
  t638 = extract<15:8>(v8969)
  t639 = extract<63:56>(v9228)
  t640 = extract<55:48>(v9228)
  t641 = extract<47:40>(v9228)
  t642 = extract<39:32>(v9228)
  t643 = extract<31:24>(v9228)
  t644 = extract<23:16>(v9228)
  t645 = extract<15:8>(v9228)
  t646 = extract<63:56>(v9266)
  t647 = extract<55:48>(v9266)
  t648 = extract<47:40>(v9266)
  t649 = extract<39:32>(v9266)
  t650 = extract<31:24>(v9266)
  t651 = extract<23:16>(v9266)
  t652 = extract<15:8>(v9266)
  t653 = extract<63:56>(v9657)
  t654 = extract<55:48>(v9657)
  t655 = extract<47:40>(v9657)
  t656 = extract<39:32>(v9657)
  t657 = extract<31:24>(v9657)
  t658 = extract<23:16>(v9657)
  t659 = extract<15:8>(v9657)
  t660 = extract<63:56>(v9979)
  t661 = extract<55:48>(v9979)
  t662 = extract<47:40>(v9979)
  t663 = extract<39:32>(v9979)
  t664 = extract<31:24>(v9979)
  t665 = extract<23:16>(v9979)
  t666 = extract<15:8>(v9979)
  t667 = extract<63:56>(v10155)
  t668 = extract<55:48>(v10155)
  t669 = extract<47:40>(v10155)
  t670 = extract<39:32>(v10155)
  t671 = extract<31:24>(v10155)
  t672 = extract<23:16>(v10155)
  t673 = extract<15:8>(v10155)
  t674 = extract<63:56>(v10206)
  t675 = extract<55:48>(v10206)
  t676 = extract<47:40>(v10206)
  t677 = extract<39:32>(v10206)
  t678 = extract<31:24>(v10206)
  t679 = extract<23:16>(v10206)
  t680 = extract<15:8>(v10206)
  t681 = extract<63:56>(v10235)
  t682 = extract<55:48>(v10235)
  t683 = extract<47:40>(v10235)
  t684 = extract<39:32>(v10235)
  t685 = extract<31:24>(v10235)
  t686 = extract<23:16>(v10235)
  t687 = extract<15:8>(v10235)
  t688 = extract<63:56>(v10418)
  t689 = extract<55:48>(v10418)
  t690 = extract<47:40>(v10418)
  t691 = extract<39:32>(v10418)
  t692 = extract<31:24>(v10418)
  t693 = extract<23:16>(v10418)
  t694 = extract<15:8>(v10418)
  t695 = extract<63:56>(v10426)
  t696 = extract<55:48>(v10426)
  t697 = extract<47:40>(v10426)
  t698 = extract<39:32>(v10426)
  t699 = extract<31:24>(v10426)
  t700 = extract<23:16>(v10426)
  t701 = extract<15:8>(v10426)
  t702 = extract<63:56>(v10458)
  t703 = extract<55:48>(v10458)
  t704 = extract<47:40>(v10458)
  t705 = extract<39:32>(v10458)
  t706 = extract<31:24>(v10458)
  t707 = extract<23:16>(v10458)
  t708 = extract<15:8>(v10458)
  t709 = extract<63:56>(v10456)
  t710 = extract<55:48>(v10456)
  t711 = extract<47:40>(v10456)
  t712 = extract<39:32>(v10456)
  t713 = extract<31:24>(v10456)
  t714 = extract<23:16>(v10456)
  t715 = extract<15:8>(v10456)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141773033: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141daf25d: mov rbp, rsp
    rbp = v2770;

    // 0x141daf267: mov rdi, qword ptr [r12 + 0xf0]
    rdi = v2406;

    // 0x141daf273: mov rsi, qword ptr [r12 + 0x120]
    rsi = v2057;

    // 0x141daf27f: mov r15, qword ptr [r12 + 0x198]
    r15 = v2731;

    // 0x141daf2c7: sub rax, rsi
    rax = t1;

    // 0x141daf2ce: sub rax, r14
    rax = t2;

    // 0x141daf2db: add rcx, rax
    rcx = t3;

    // 0x141daf2de: imul rcx, rdx
    rcx = v2920;

    // 0x141daf2e2: add r14, rsi
    r14 = t4;

    // 0x141daf2e5: add r14, rcx
    r14 = t5;

    // 0x141daf2f6: mov rdx, rcx
    rdx = v2948;

    // 0x141daf2f9: mov r9, rcx
    r9 = v2948;

    // 0x141daf2fc: xor rdx, rax
    rdx = v2950;

    // 0x141daf303: mov rcx, rdx
    rcx = v2963;

    // 0x141daf30a: mov r8, rdx
    r8 = v2963;

    // 0x141daf31e: mov rdi, r9
    rdi = v2954;

    // 0x141daf321: xor rdi, rsi
    rdi = v2992;

    // 0x141daf328: mov rcx, rdi
    rcx = v3003;

    // 0x141daf32f: mov r10, rdi
    r10 = v3003;

    // 0x141daf37c: mov rdx, r9
    rdx = v2954;

    // 0x141daf37f: xor rdx, rax
    rdx = v3122;

    // 0x141daf386: mov rcx, rdx
    rcx = v3144;

    // 0x141daf38d: mov rsi, rdx
    rsi = v3144;

    // 0x141daf3cc: mov rdx, r9
    rdx = v2954;

    // 0x141daf3cf: xor rdx, rax
    rdx = v3242;

    // 0x141daf3d6: mov rcx, rdx
    rcx = v3253;

    // 0x141daf3dd: mov rdi, rdx
    rdi = v3253;

    // 0x141daf422: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2049;

    // 0x141daf434: mov rdx, rcx
    rdx = v3358;

    // 0x141daf437: mov rsi, rcx
    rsi = v3358;

    // 0x141daf43a: xor rdx, rax
    rdx = t6;

    // 0x141daf43d: imul rdx, rax
    rdx = t7;

    // 0x141daf441: mov rcx, rdx
    rcx = v3373;

    // 0x141daf444: shr rcx, 0x3c
    rcx = t8;

    // 0x141daf448: mov r8, rdx
    r8 = v3373;

    // 0x141daf44b: shr r8, 0x20
    r8 = t9;

    // 0x141daf44f: shr r8, cl
    r8 = t10;

    // 0x141daf45c: mov r10, rsi
    r10 = v3364;

    // 0x141daf45f: xor r10, rdi
    r10 = t11;

    // 0x141daf462: imul r10, rdi
    r10 = t12;

    // 0x141daf466: mov rcx, r10
    rcx = v3413;

    // 0x141daf469: shr rcx, 0x3c
    rcx = t13;

    // 0x141daf471: mov r12, r10
    r12 = v3413;

    // 0x141daf474: shr r12, 0x20
    r12 = t14;

    // 0x141daf478: shr r12, cl
    r12 = t15;

    // 0x141daf47b: xor r8, rdx
    r8 = t16;

    // 0x141daf47e: imul r8, rax
    r8 = t17;

    // 0x141daf482: xor r12, r10
    r12 = t18;

    // 0x141daf485: imul r12, rdi
    r12 = t19;

    // 0x141daf489: xor r12, r8
    r12 = t20;

    // 0x141daf496: xor rax, r12
    rax = t21;

    // 0x141daf4aa: mov rdi, rsi
    rdi = v3364;

    // 0x141daf4ad: xor rdi, rdx
    rdi = t22;

    // 0x141daf4b0: imul rdi, rdx
    rdi = t23;

    // 0x141daf4b4: mov rcx, rdi
    rcx = v3513;

    // 0x141daf4b7: shr rcx, 0x3c
    rcx = t24;

    // 0x141daf4bb: mov r10, rdi
    r10 = v3513;

    // 0x141daf4be: shr r10, 0x20
    r10 = t25;

    // 0x141daf4c2: shr r10, cl
    r10 = t26;

    // 0x141daf4c5: xor r10, rdi
    r10 = t27;

    // 0x141daf4c8: imul r10, rdx
    r10 = t28;

    // 0x141daf4d3: xor r10, r8
    r10 = t29;

    // 0x141daf4e0: xor rcx, r10
    rcx = t30;

    // 0x141daf4ed: or rcx, rax
    rcx = t31;

    // 0x141daf4f0: sete al
    rax = t32;

    // 0x141daf4fd: mov rdi, rsi
    rdi = v3364;

    // 0x141daf500: xor rdi, rdx
    rdi = t33;

    // 0x141daf503: imul rdi, rdx
    rdi = t34;

    // 0x141daf507: mov rcx, rdi
    rcx = v3620;

    // 0x141daf50a: shr rcx, 0x3c
    rcx = t35;

    // 0x141daf50e: mov r10, rdi
    r10 = v3620;

    // 0x141daf511: shr r10, 0x20
    r10 = t36;

    // 0x141daf515: shr r10, cl
    r10 = t37;

    // 0x141daf518: xor r10, rdi
    r10 = t38;

    // 0x141daf51b: imul r10, rdx
    r10 = t39;

    // 0x141daf51f: and al, r13b
    rax = t40;

    // 0x141daf522: xor r10, r8
    r10 = t41;

    // 0x141daf537: sete bl
    rbx = t42;

    // 0x141daf53a: movzx eax, al
    rax = t43;

    // 0x141daf53d: and ebx, eax
    rbx = t44;

    // 0x141daf550: seta r10b
    r10 = t45;

    // 0x141daf55e: mov r9, qword ptr [rbp - 0x48]
    r9 = v2792;

    // 0x141daf562: mov r12, r9
    r12 = v3725;

    // 0x141daf565: xor r12, r8
    r12 = v3723;

    // 0x141daf56c: mov rcx, r12
    rcx = v3736;

    // 0x141daf573: mov rax, r12
    rax = v3736;

    // 0x141daf587: mov rdx, r9
    rdx = v3725;

    // 0x141daf58a: xor rdx, rsi
    rdx = v3765;

    // 0x141daf591: mov rcx, rdx
    rcx = v3776;

    // 0x141daf598: mov rdi, rdx
    rdi = v3776;

    // 0x141daf5b3: mov r8, rdi
    r8 = v3823;

    // 0x141daf5cd: mov rsi, r9
    rsi = v3725;

    // 0x141daf5d0: xor rsi, rax
    rsi = v3845;

    // 0x141daf5d7: mov rcx, rsi
    rcx = v3856;

    // 0x141daf5de: mov rdi, rsi
    rdi = v3856;

    // 0x141daf5e5: shr rdi, cl
    rdi = v3871;

    // 0x141daf61c: xor r9, rsi
    r9 = v3941;

    // 0x141daf623: mov rcx, r9
    rcx = v3950;

    // 0x141daf62a: mov r12, r9
    r12 = v3950;

    // 0x141daf663: or r11, qword ptr [rbp - 0x20]
    r11 = v3109;

    // 0x141daf667: mov rcx, qword ptr [rbp - 0x50]
    rcx = v3229;

    // 0x141daf66b: or rcx, r11
    rcx = v4038;

    // 0x141daf675: or rax, qword ptr [rbp - 0x58]
    rax = v4054;

    // 0x141daf680: mov r12, qword ptr [rbp - 0x40]
    r12 = v2846;

    // 0x141daf684: or rax, r12
    rax = v4067;

    // 0x141daf687: or rbx, rsi
    rbx = v3693;

    // 0x141daf691: or rax, rbx
    rax = t46;

    // 0x141daf69b: or rcx, rax
    rcx = v4112;

    // 0x141daf6ac: imul rax, rcx
    rax = t47;

    // 0x141daf6ba: add rcx, rax
    rcx = t48;

    // 0x141daf6bd: mov rax, qword ptr [rbp - 0x70]
    rax = v2673;

    // 0x141daf6c1: imul rcx, qword ptr [rax + 0x30]
    rcx = t49;

    // 0x141daf6d7: add rcx, qword ptr [rax + 0x88]
    rcx = t50;

    // 0x141daf6e5: mov rcx, qword ptr [rax]
    rcx = v2710;

    // 0x141daf6ef: mov rcx, qword ptr [rax + 0x50]
    rcx = v2054;

    // 0x141daf6fa: mov rcx, qword ptr [rax + 0xc0]
    rcx = v2390;

    // 0x141daf708: mov rcx, qword ptr [rax + 0xf8]
    rcx = v2053;

    // 0x141daf716: mov rcx, qword ptr [rax + 0x100]
    rcx = v2055;

    // 0x141daf72e: mov cl, byte ptr [rbp - 1]
    rcx = t51;

    // 0x141daf742: mov r10, qword ptr [rbp - 0x18]
    r10 = v2891;

    // 0x141daf746: mov rcx, r10
    rcx = v4284;

    // 0x141daf749: sub rcx, rax
    rcx = t52;

    // 0x141daf756: add rdx, rcx
    rdx = t53;

    // 0x141daf759: imul rdx, qword ptr [rbp - 0x80]
    rdx = v4298;

    // 0x141daf75e: mov r9, qword ptr [rbp - 0x60]
    r9 = v2805;

    // 0x141daf762: add rax, r9
    rax = t54;

    // 0x141daf765: add rax, rdx
    rax = t55;

    // 0x141daf798: sub rcx, r9
    rcx = t56;

    // 0x141daf7aa: mov rdi, qword ptr [rbp - 0x30]
    rdi = v3211;

    // 0x141daf7ae: or rdi, qword ptr [rbp - 0x38]
    rdi = v3091;

    // 0x141daf7b6: mov rdi, qword ptr [rbp - 0x28]
    rdi = v3324;

    // 0x141daf7bc: mov rbx, r12
    rbx = v4085;

    // 0x141daf7c2: lea rsi, [rdx + rcx]
    rsi = t57;

    // 0x141daf7c6: imul rsi, rdi
    rsi = v4419;

    // 0x141daf7ca: mov r12, rdi
    r12 = v4403;

    // 0x141daf7cd: add rdx, r10
    rdx = t58;

    // 0x141daf7d0: sub rdx, rsi
    rdx = t59;

    // 0x141daf7d3: add rax, r9
    rax = t60;

    // 0x141daf7d6: add rax, rsi
    rax = t61;

    // 0x141daf7dc: imul rdx, rsi
    rdx = v4435;

    // 0x141daf7e0: add rax, rdx
    rax = t62;

    // 0x141daf7ed: mov r8, r15
    r8 = v2818;

    // 0x141daf816: mov r15, rdi
    r15 = v4508;

    // 0x141daf837: add rcx, rdx
    rcx = t63;

    // 0x141daf83a: add rdx, r10
    rdx = t64;

    // 0x141daf83d: imul rcx, r12
    rcx = v4561;

    // 0x141daf841: sub rdx, rcx
    rdx = t65;

    // 0x141daf844: imul rdx, rsi
    rdx = v4581;

    // 0x141daf848: add rax, r9
    rax = t66;

    // 0x141daf84b: add rax, rcx
    rax = t67;

    // 0x141daf84e: add rax, rdx
    rax = t68;

    // 0x141daf85b: mov r8, qword ptr [rbp - 0x48]
    r8 = v2792;

    // 0x141daf85f: mov rsi, r8
    rsi = v4619;

    // 0x141daf862: xor rsi, rdx
    rsi = v4617;

    // 0x141daf869: mov rcx, rsi
    rcx = v4630;

    // 0x141daf870: mov r10, rsi
    r10 = v4630;

    // 0x141daf887: mov rdi, r8
    rdi = v4619;

    // 0x141daf88a: mov r13, r8
    r13 = v4619;

    // 0x141daf88d: xor rdi, rsi
    rdi = v4666;

    // 0x141daf894: mov rcx, rdi
    rcx = v4679;

    // 0x141daf89b: mov r8, rdi
    r8 = v4679;

    // 0x141daf8ba: mov rsi, r13
    rsi = v4670;

    // 0x141daf8bd: xor rsi, rdx
    rsi = v4723;

    // 0x141daf8c4: mov rcx, rsi
    rcx = v4734;

    // 0x141daf8cb: mov rdi, rsi
    rdi = v4734;

    // 0x141daf8f6: mov rsi, r13
    rsi = v4670;

    // 0x141daf8f9: xor rsi, rdx
    rsi = v4790;

    // 0x141daf900: mov rcx, rsi
    rcx = v4801;

    // 0x141daf907: mov rdi, rsi
    rdi = v4801;

    // 0x141daf94e: mov rdi, r13
    rdi = v4670;

    // 0x141daf951: xor rdi, rsi
    rdi = v4901;

    // 0x141daf958: mov rcx, rdi
    rcx = v4912;

    // 0x141daf95f: mov r9, rdi
    r9 = v4912;

    // 0x141daf993: mov rdi, rcx
    rdi = v4989;

    // 0x141daf9a0: mov rsi, r13
    rsi = v4670;

    // 0x141daf9a3: xor rsi, rax
    rsi = v4993;

    // 0x141daf9aa: mov rcx, rsi
    rcx = v5004;

    // 0x141daf9b1: mov r10, rsi
    r10 = v5004;

    // 0x141daf9bd: mov r14, rdi
    r14 = v5033;

    // 0x141daf9d5: mov rsi, r13
    rsi = v4670;

    // 0x141daf9d8: xor rsi, rax
    rsi = v5064;

    // 0x141daf9df: mov rcx, rsi
    rcx = v5075;

    // 0x141daf9e6: mov rdi, rsi
    rdi = v5075;

    // 0x141dafa11: mov rsi, r13
    rsi = v4670;

    // 0x141dafa14: mov rdi, r13
    rdi = v4670;

    // 0x141dafa17: xor rsi, rax
    rsi = v5131;

    // 0x141dafa1e: mov rcx, rsi
    rcx = v5144;

    // 0x141dafa25: mov r15, rsi
    r15 = v5144;

    // 0x141dafa43: xor rdi, rax
    rdi = v5191;

    // 0x141dafa4a: mov rcx, rdi
    rcx = v5200;

    // 0x141dafa51: mov r9, rdi
    r9 = v5200;

    // 0x141dafa95: mov rdi, rcx
    rdi = v5299;

    // 0x141dafaa2: mov rsi, qword ptr [rbp - 0x10]
    rsi = v2954;

    // 0x141dafaa6: xor rsi, rax
    rsi = v5303;

    // 0x141dafaad: mov rcx, rsi
    rcx = v5314;

    // 0x141dafab4: mov rbx, rsi
    rbx = v5314;

    // 0x141dafabe: mov rcx, qword ptr [rbp - 0x80]
    rcx = v2876;

    // 0x141dafae7: sub rax, rdx
    rax = v5399;

    // 0x141dafaea: imul rax, rdi
    rax = v5401;

    // 0x141dafaee: add rax, rdx
    rax = v5409;

    // 0x141dafaf1: mov rcx, rbx
    rcx = v5392;

    // 0x141dafb04: imul rsi, r12
    rsi = v5433;

    // 0x141dafb15: mov rdi, qword ptr [rbp - 0x88]
    rdi = v3364;

    // 0x141dafb1c: xor rdi, rax
    rdi = t69;

    // 0x141dafb1f: imul rdi, rax
    rdi = t70;

    // 0x141dafb23: mov rcx, rdi
    rcx = v5464;

    // 0x141dafb26: shr rcx, 0x3c
    rcx = t71;

    // 0x141dafb2a: mov r9, rdi
    r9 = v5464;

    // 0x141dafb2d: shr r9, 0x20
    r9 = t72;

    // 0x141dafb31: shr r9, cl
    r9 = t73;

    // 0x141dafb34: xor r9, rdi
    r9 = t74;

    // 0x141dafb37: imul r9, rax
    r9 = t75;

    // 0x141dafb3b: xor r9, qword ptr [rbp - 0x98]
    r9 = t76;

    // 0x141dafb4f: imul r11, qword ptr [rbp - 0x58]
    r11 = v5513;

    // 0x141dafb54: mov r15, r9
    r15 = v5504;

    // 0x141dafb57: sub r15, rsi
    r15 = t77;

    // 0x141dafb5a: sub r15, r11
    r15 = t78;

    // 0x141dafb67: mov r10, qword ptr [rbp - 0x48]
    r10 = v2792;

    // 0x141dafb6b: mov rdx, r10
    rdx = v5545;

    // 0x141dafb6e: xor rdx, rdi
    rdx = v5543;

    // 0x141dafb75: mov rcx, rdx
    rcx = v5556;

    // 0x141dafb7c: mov rax, rdx
    rax = v5556;

    // 0x141dafb90: add rcx, r15
    rcx = t79;

    // 0x141dafba1: imul rcx, qword ptr [rbp - 0x78]
    rcx = t80;

    // 0x141dafba6: lea rdx, [r11 + rcx]
    rdx = t81;

    // 0x141dafbaa: add rdx, rsi
    rdx = t82;

    // 0x141dafbb3: sub rax, rcx
    rax = t83;

    // 0x141dafbc0: sub rcx, rdx
    rcx = t84;

    // 0x141dafbc3: imul rcx, qword ptr [rbp - 0x20]
    rcx = v5653;

    // 0x141dafbc8: sub rax, rcx
    rax = t85;

    // 0x141dafbd5: add rsi, rax
    rsi = t86;

    // 0x141dafbd8: mov rdi, qword ptr [rbp - 0xa0]
    rdi = v4202;

    // 0x141dafbdf: add rdx, rdi
    rdx = t87;

    // 0x141dafbe2: add rdx, rcx
    rdx = t88;

    // 0x141dafbef: add r14, rdx
    r14 = t89;

    // 0x141dafbfa: add r14, rsi
    r14 = v5703;

    // 0x141dafbfd: mov r12, qword ptr [rbp - 0x70]
    r12 = v2673;

    // 0x141dafc05: mov rax, qword ptr [rbp - 0xb0]
    rax = v4166;

    // 0x141dafc11: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v4215;

    // 0x141dafc18: sub rcx, qword ptr [rbp - 0x38]
    rcx = t90;

    // 0x141dafc26: add rax, rcx
    rax = t91;

    // 0x141dafc34: mov r8, qword ptr [rbp - 0x28]
    r8 = v5363;

    // 0x141dafc38: or r13, r8
    r13 = v5792;

    // 0x141dafc3b: or r13, qword ptr [rbp - 0xc8]
    r13 = t92;

    // 0x141dafc42: imul rax, r13
    rax = t93;

    // 0x141dafc46: add rax, qword ptr [rbp - 0x30]
    rax = t94;

    // 0x141dafc4f: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v4183;

    // 0x141dafc56: imul rcx, r13
    rcx = t95;

    // 0x141dafc64: add rax, rcx
    rax = t96;

    // 0x141dafc79: imul rax, qword ptr [rbp - 0x60]
    rax = t97;

    // 0x141dafc7e: mov rsi, r10
    rsi = v5545;

    // 0x141dafc81: sub rax, r10
    rax = v5860;

    // 0x141dafc8e: add rdx, rax
    rdx = t98;

    // 0x141dafc91: mov r10, qword ptr [rbp - 0x10]
    r10 = v5345;

    // 0x141dafc95: imul rdx, r10
    rdx = v5876;

    // 0x141dafca7: sub rax, rdx
    rax = t99;

    // 0x141dafcaa: imul rax, r8
    rax = v5896;

    // 0x141dafcae: add rax, rdx
    rax = t100;

    // 0x141dafcb1: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v4094;

    // 0x141dafcb8: or rcx, qword ptr [rbp - 0xe0]
    rcx = t101;

    // 0x141dafcbf: add rsi, rax
    rsi = v5908;

    // 0x141dafcc2: neg rax
    rax = t102;

    // 0x141dafcc5: imul rax, rcx
    rax = t103;

    // 0x141dafcc9: add rax, rsi
    rax = t104;

    // 0x141dafcde: mov rcx, qword ptr [rbp - 0x68]
    rcx = v2818;

    // 0x141dafce5: mov rsi, qword ptr [rbp - 0xd0]
    rsi = v4241;

    // 0x141dafcec: sub rsi, rax
    rsi = t105;

    // 0x141dafcf9: add rdx, rsi
    rdx = t106;

    // 0x141dafd09: imul rdx, r13
    rdx = t107;

    // 0x141dafd0d: add rsi, rdx
    rsi = t108;

    // 0x141dafd25: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v4254;

    // 0x141dafd2c: sub rcx, rax
    rcx = t109;

    // 0x141dafd39: add rdx, rcx
    rdx = t110;

    // 0x141dafd3c: imul rdx, r13
    rdx = t111;

    // 0x141dafd4d: add rsi, rdx
    rsi = t112;

    // 0x141dafd62: imul rax, qword ptr [rbp - 0x50]
    rax = t113;

    // 0x141dafd71: add rdx, rax
    rdx = t114;

    // 0x141dafd74: imul rdx, qword ptr [rbp - 0x88]
    rdx = t115;

    // 0x141dafd8e: mov rcx, rdi
    rcx = v5683;

    // 0x141dafda3: sub rdi, rax
    rdi = v6137;

    // 0x141dafda6: imul rdi, r10
    rdi = v6139;

    // 0x141dafdaa: lea r11, [rax + rdi]
    r11 = v6147;

    // 0x141dafdbe: mov r13, qword ptr [rbp - 0xf8]
    r13 = v4228;

    // 0x141dafdd6: mov rsi, qword ptr [rbp - 0x58]
    rsi = v3582;

    // 0x141dafdda: imul r15, rsi
    r15 = v6177;

    // 0x141dafdee: add rbx, r9
    rbx = t116;

    // 0x141dafdf1: mov rdx, qword ptr [rbp - 0x78]
    rdx = v3693;

    // 0x141dafdf5: imul rbx, rdx
    rbx = t117;

    // 0x141dafdf9: or rdx, rsi
    rdx = t118;

    // 0x141dafe0a: mov r10, qword ptr [rbp - 0x28]
    r10 = v5363;

    // 0x141dafe0e: imul r8, r10
    r8 = v6163;

    // 0x141dafe28: imul r9, rdx
    r9 = t119;

    // 0x141dafe2c: add r11, r9
    r11 = t120;

    // 0x141dafe39: sub rsi, r11
    rsi = t121;

    // 0x141dafe3c: add rax, rcx
    rax = v6123;

    // 0x141dafe45: add rax, r9
    rax = t122;

    // 0x141dafe52: add rdi, rax
    rdi = t123;

    // 0x141dafe55: mov r11, qword ptr [rbp - 0x20]
    r11 = v4054;

    // 0x141dafe59: imul rsi, r11
    rsi = v6293;

    // 0x141dafe5d: add rdi, rsi
    rdi = t124;

    // 0x141dafe68: add rbx, r15
    rbx = t125;

    // 0x141dafe75: sub rax, rbx
    rax = t126;

    // 0x141dafe82: add rsi, rbx
    rsi = t127;

    // 0x141dafe85: imul rax, r11
    rax = v6378;

    // 0x141dafe89: add rsi, rax
    rsi = t128;

    // 0x141dafe9e: imul rax, r11
    rax = v6419;

    // 0x141dafec1: mov rsi, qword ptr [rbp - 0x40]
    rsi = v4857;

    // 0x141dafecb: mov rcx, rsi
    rcx = v6458;

    // 0x141dafedb: imul rax, r11
    rax = v6450;

    // 0x141dafef4: mov rcx, qword ptr [rbp - 0x18]
    rcx = v5033;

    // 0x141daff14: add rsi, rdi
    rsi = v6515;

    // 0x141daff17: imul rsi, qword ptr [rbp - 0x10]
    rsi = v6517;

    // 0x141daff2c: imul r8, r10
    r8 = v6539;

    // 0x141daff40: imul r9, rdx
    r9 = t129;

    // 0x141daff44: sub rdi, r9
    rdi = t130;

    // 0x141daff51: add rdx, rdi
    rdx = t131;

    // 0x141daff54: imul rdx, r11
    rdx = v6583;

    // 0x141daff58: sub rdi, rdx
    rdi = t132;

    // 0x141daff65: add r10, rdi
    r10 = t133;

    // 0x141daff70: add rax, r13
    rax = v6171;

    // 0x141daff79: add rax, r9
    rax = t134;

    // 0x141daff7c: add rax, rdx
    rax = t135;

    // 0x141daff7f: add rax, r10
    rax = v6649;

    // 0x141daff8c: add rdx, rax
    rdx = t136;

    // 0x141daff8f: add rdx, r14
    rdx = t137;

    // 0x141daff99: pop rbp
    rbp = v2057;

    // 0x141475010: mov rbp, rsp
    rbp = v6696;

    // 0x14147501a: mov r9, qword ptr [r12 + 0xc0]
    r9 = v2390;

    // 0x141475022: mov rsi, qword ptr [r12 + 0x1a0]
    rsi = v6400;

    // 0x14147502a: mov r11, qword ptr [r12 + 0x1b0]
    r11 = v6482;

    // 0x141475032: mov r10, r12
    r10 = v5723;

    // 0x14147509d: mov rdx, rcx
    rdx = v6829;

    // 0x1414750a3: mov rdi, rdx
    rdi = v6833;

    // 0x1414750bd: mov rdi, r9
    rdi = v6718;

    // 0x1414750c0: add r12, r8
    r12 = v6865;

    // 0x1414750fb: add r9, r8
    r9 = v6931;

    // 0x141475112: add r14, rdx
    r14 = v6919;

    // 0x141475140: mov r10, rsi
    r10 = v6720;

    // 0x141475143: xor r10, rdx
    r10 = t138;

    // 0x141475146: imul r10, rdx
    r10 = t139;

    // 0x14147514a: mov rcx, r10
    rcx = v7026;

    // 0x14147514d: shr rcx, 0x3c
    rcx = t140;

    // 0x141475151: mov r13, r10
    r13 = v7026;

    // 0x141475154: shr r13, 0x20
    r13 = t141;

    // 0x141475158: shr r13, cl
    r13 = t142;

    // 0x141475165: mov r15, rsi
    r15 = v6720;

    // 0x141475168: xor r15, rbx
    r15 = t143;

    // 0x14147516b: imul r15, rbx
    r15 = t144;

    // 0x14147516f: mov rcx, r15
    rcx = v7066;

    // 0x141475172: shr rcx, 0x3c
    rcx = t145;

    // 0x141475176: mov rax, r15
    rax = v7066;

    // 0x141475179: shr rax, 0x20
    rax = t146;

    // 0x14147517d: shr rax, cl
    rax = t147;

    // 0x141475180: xor r13, r10
    r13 = t148;

    // 0x141475183: imul r13, rdx
    r13 = t149;

    // 0x141475187: xor rax, r15
    rax = t150;

    // 0x14147518a: imul rax, rbx
    rax = t151;

    // 0x141475198: mov rbx, rsi
    rbx = v6720;

    // 0x14147519b: xor rbx, r10
    rbx = t152;

    // 0x14147519e: imul rbx, r10
    rbx = t153;

    // 0x1414751a2: mov rcx, rbx
    rcx = v7128;

    // 0x1414751a5: shr rcx, 0x3c
    rcx = t154;

    // 0x1414751a9: mov rdx, rbx
    rdx = v7128;

    // 0x1414751ac: shr rdx, 0x20
    rdx = t155;

    // 0x1414751b0: shr rdx, cl
    rdx = t156;

    // 0x1414751b3: xor rdx, rbx
    rdx = t157;

    // 0x1414751b6: imul rdx, r10
    rdx = t158;

    // 0x1414751ba: xor rdx, rax
    rdx = t159;

    // 0x1414751c7: mov rbx, rsi
    rbx = v6720;

    // 0x1414751ca: xor rbx, r10
    rbx = t160;

    // 0x1414751cd: imul rbx, r10
    rbx = t161;

    // 0x1414751d1: mov rcx, rbx
    rcx = v7186;

    // 0x1414751d4: shr rcx, 0x3c
    rcx = t162;

    // 0x1414751d8: mov r15, rbx
    r15 = v7186;

    // 0x1414751db: shr r15, 0x20
    r15 = t163;

    // 0x1414751df: shr r15, cl
    r15 = t164;

    // 0x1414751ec: xor rcx, rdx
    rcx = t165;

    // 0x1414751ef: xor r15, rbx
    r15 = t166;

    // 0x1414751f2: imul r15, r10
    r15 = t167;

    // 0x1414751f6: xor r15, rax
    r15 = t168;

    // 0x141475203: xor r10, r15
    r10 = t169;

    // 0x141475206: mov r15, qword ptr [rbp - 0x20]
    r15 = v5723;

    // 0x14147520a: mov rdx, qword ptr [r15 + 0x120]
    rdx = v2057;

    // 0x14147521f: imul rbx, rdx
    rbx = t170;

    // 0x141475223: add rbx, qword ptr [r15 + 0x48]
    rbx = t171;

    // 0x14147523c: add rdx, qword ptr [r15 + 0x88]
    rdx = t172;

    // 0x14147524a: mov rdx, r13
    rdx = v7102;

    // 0x14147524d: xor rdx, rax
    rdx = t173;

    // 0x141475261: add r13, rdx
    r13 = t174;

    // 0x141475266: or r10, rcx
    r10 = t175;

    // 0x141475269: sete dl
    rdx = t176;

    // 0x141475276: xor rsi, r10
    rsi = t177;

    // 0x141475279: imul rsi, r10
    rsi = t178;

    // 0x14147527d: mov rcx, rsi
    rcx = v7371;

    // 0x141475280: shr rcx, 0x3c
    rcx = t179;

    // 0x141475284: mov rbx, rsi
    rbx = v7371;

    // 0x141475287: shr rbx, 0x20
    rbx = t180;

    // 0x14147528b: shr rbx, cl
    rbx = t181;

    // 0x14147528e: xor rbx, rsi
    rbx = t182;

    // 0x141475291: imul rbx, r10
    rbx = t183;

    // 0x141475295: xor rbx, rax
    rbx = t184;

    // 0x1414752aa: sete al
    rax = t185;

    // 0x1414752ad: and eax, edx
    rax = t186;

    // 0x1414752b3: imul r13, rax
    r13 = t187;

    // 0x1414752df: mov rdx, qword ptr [r15 + 0x1a8]
    rdx = v6427;

    // 0x1414752f0: mov rbx, rdx
    rbx = v7499;

    // 0x1414752fa: mov rcx, rbx
    rcx = v7512;

    // 0x141475301: mov rax, rbx
    rax = v7512;

    // 0x14147531c: mov rbx, rdx
    rbx = v7499;

    // 0x141475326: mov rcx, rbx
    rcx = v7563;

    // 0x14147532d: mov r15, rbx
    r15 = v7563;

    // 0x141475358: mov r10, rdx
    r10 = v7499;

    // 0x141475362: mov rcx, r10
    rcx = v7630;

    // 0x141475369: mov r15, r10
    r15 = v7630;

    // 0x1414753a4: sub r10, r13
    r10 = t188;

    // 0x1414753a7: imul r10, rsi
    r10 = v7710;

    // 0x1414753ae: mov r11, qword ptr [rbp - 0x20]
    r11 = v5723;

    // 0x1414753b2: mov rcx, qword ptr [r11]
    rcx = v5715;

    // 0x1414753b9: mov rcx, qword ptr [r11 + 8]
    rcx = v2048;

    // 0x1414753c1: mov rcx, qword ptr [r11 + 0x30]
    rcx = v5736;

    // 0x1414753c9: mov rcx, qword ptr [r11 + 0xe8]
    rcx = v2051;

    // 0x1414753d7: mov rcx, qword ptr [r11 + 0xf0]
    rcx = v5945;

    // 0x1414753e5: mov rcx, qword ptr [r11 + 0x170]
    rcx = v6106;

    // 0x1414753f3: mov rcx, qword ptr [r11 + 0x198]
    rcx = v6349;

    // 0x14147542f: mov r15, rdx
    r15 = v7499;

    // 0x141475439: mov rcx, r15
    rcx = v7854;

    // 0x141475440: mov r12, r15
    r12 = v7854;

    // 0x141475481: mov rdi, rsi
    rdi = v7937;

    // 0x141475499: mov rcx, rdx
    rcx = v7966;

    // 0x1414754a0: mov r8, rdx
    r8 = v7966;

    // 0x1414754bb: add r10, r13
    r10 = t189;

    // 0x1414754be: mov rcx, r8
    rcx = v8006;

    // 0x1414754c1: sub rcx, r10
    rcx = t190;

    // 0x1414754ce: add rax, rcx
    rax = t191;

    // 0x1414754df: mov rsi, r11
    rsi = v7824;

    // 0x1414754e2: xor rsi, rdx
    rsi = v8056;

    // 0x1414754e9: mov rcx, rsi
    rcx = v8067;

    // 0x1414754f0: mov rdi, rsi
    rdi = v8067;

    // 0x1414754fa: add rax, r10
    rax = v8024;

    // 0x14147550e: mov r8, r11
    r8 = v7824;

    // 0x141475511: xor r8, rdx
    r8 = v8115;

    // 0x141475518: mov rcx, r8
    rcx = v8126;

    // 0x14147551f: mov rsi, r8
    rsi = v8126;

    // 0x14147554a: mov r8, r11
    r8 = v7824;

    // 0x14147554d: mov r14, r11
    r14 = v7824;

    // 0x141475550: xor r8, rdi
    r8 = v8182;

    // 0x141475557: mov rcx, r8
    rcx = v8195;

    // 0x14147555e: mov r9, r8
    r9 = v8195;

    // 0x14147557f: mov r8, qword ptr [rbp - 0x50]
    r8 = v6722;

    // 0x14147558f: mov r11, r8
    r11 = v8251;

    // 0x141475592: mov r10b, byte ptr [rbp - 0x28]
    r10 = t192;

    // 0x1414755a3: sub r13, rax
    r13 = t193;

    // 0x1414755b1: imul r13, rdi
    r13 = v8281;

    // 0x1414755c6: mov r8, r14
    r8 = v8186;

    // 0x1414755c9: mov rbx, r14
    rbx = v8186;

    // 0x1414755cc: xor r8, rdx
    r8 = v8315;

    // 0x1414755d3: mov rcx, r8
    rcx = v8328;

    // 0x1414755da: mov r9, r8
    r9 = v8328;

    // 0x14147560d: mov r9, r14
    r9 = v8186;

    // 0x141475610: xor r9, r8
    r9 = v8401;

    // 0x141475617: mov rcx, r9
    rcx = v8412;

    // 0x14147561e: mov r10, r9
    r10 = v8412;

    // 0x14147563c: mov rsi, r10
    rsi = v8461;

    // 0x14147563f: sub rsi, rax
    rsi = t194;

    // 0x141475642: sub rsi, r13
    rsi = t195;

    // 0x14147564f: mov r14, qword ptr [rbp - 0x58]
    r14 = v7757;

    // 0x141475653: mov r10, r14
    r10 = v8499;

    // 0x141475656: xor r10, rdi
    r10 = t196;

    // 0x141475659: imul r10, rdi
    r10 = t197;

    // 0x14147565d: mov rcx, r10
    rcx = v8510;

    // 0x141475660: shr rcx, 0x3c
    rcx = t198;

    // 0x141475664: mov r8, r10
    r8 = v8510;

    // 0x141475667: shr r8, 0x20
    r8 = t199;

    // 0x14147566b: shr r8, cl
    r8 = t200;

    // 0x141475678: add r9, rsi
    r9 = t201;

    // 0x14147567b: xor r8, r10
    r8 = t202;

    // 0x14147567e: imul r8, rdi
    r8 = t203;

    // 0x14147568c: mov r10, r14
    r10 = v8499;

    // 0x14147568f: mov r15, r14
    r15 = v8499;

    // 0x141475692: xor r10, rdi
    r10 = t204;

    // 0x141475695: imul r10, rdi
    r10 = t205;

    // 0x141475699: mov rcx, r10
    rcx = v8573;

    // 0x14147569c: shr rcx, 0x3c
    rcx = t206;

    // 0x1414756a0: mov rsi, r10
    rsi = v8573;

    // 0x1414756a3: shr rsi, 0x20
    rsi = t207;

    // 0x1414756a7: shr rsi, cl
    rsi = t208;

    // 0x1414756aa: xor rsi, r10
    rsi = t209;

    // 0x1414756ad: imul rsi, rdi
    rsi = t210;

    // 0x1414756b1: xor r8, rsi
    r8 = t211;

    // 0x1414756be: xor rdi, r8
    rdi = t212;

    // 0x1414756cb: xor r14, r10
    r14 = t213;

    // 0x1414756ce: imul r14, r10
    r14 = t214;

    // 0x1414756d2: mov rcx, r14
    rcx = v8638;

    // 0x1414756d5: shr rcx, 0x3c
    rcx = t215;

    // 0x1414756d9: mov r8, r14
    r8 = v8638;

    // 0x1414756dc: shr r8, 0x20
    r8 = t216;

    // 0x1414756e0: shr r8, cl
    r8 = t217;

    // 0x1414756e3: xor r8, r14
    r8 = t218;

    // 0x1414756e6: imul r8, r10
    r8 = t219;

    // 0x1414756ea: xor r8, rsi
    r8 = t220;

    // 0x1414756f7: mov r14, r15
    r14 = v8564;

    // 0x1414756fa: xor r14, r10
    r14 = t221;

    // 0x1414756fd: imul r14, r10
    r14 = t222;

    // 0x141475701: mov rcx, r14
    rcx = v8696;

    // 0x141475704: shr rcx, 0x3c
    rcx = t223;

    // 0x141475708: mov r15, r14
    r15 = v8696;

    // 0x14147570b: shr r15, 0x20
    r15 = t224;

    // 0x14147570f: shr r15, cl
    r15 = t225;

    // 0x14147571c: xor r12, r8
    r12 = t226;

    // 0x14147571f: or r12, rdi
    r12 = t227;

    // 0x141475722: xor r15, r14
    r15 = t228;

    // 0x141475725: imul r15, r10
    r15 = t229;

    // 0x141475729: xor r15, rsi
    r15 = t230;

    // 0x141475736: xor rsi, r15
    rsi = t231;

    // 0x141475739: mov r14, rdx
    r14 = v8443;

    // 0x141475744: mov rdx, qword ptr [rbp - 0x40]
    rdx = v6777;

    // 0x14147574d: lea r8, [rax + r13]
    r8 = t232;

    // 0x141475751: add r8, r9
    r8 = v8796;

    // 0x14147575e: sub rcx, r8
    rcx = t233;

    // 0x141475769: mov r15, rdi
    r15 = v8816;

    // 0x141475773: mov rdi, qword ptr [rbp - 0x38]
    rdi = v7809;

    // 0x141475777: shr edi, 0xc
    rdi = t234;

    // 0x14147577d: or rsi, r12
    rsi = t235;

    // 0x141475780: setne r10b
    r10 = t236;

    // 0x141475789: mov r10, rdx
    r10 = v8868;

    // 0x14147578c: add r8, rcx
    r8 = v8798;

    // 0x141475799: sub rsi, r8
    rsi = t237;

    // 0x14147579c: add rax, qword ptr [rbp - 0x48]
    rax = t238;

    // 0x1414757a0: add rax, r13
    rax = t239;

    // 0x1414757a3: add rax, r9
    rax = v8903;

    // 0x1414757a6: add rax, rcx
    rax = v8911;

    // 0x1414757b3: add r13, rax
    r13 = t240;

    // 0x1414757bf: mov r12, rbx
    r12 = v8319;

    // 0x1414757c2: mov rax, rbx
    rax = v8319;

    // 0x1414757cc: add r13, rsi
    r13 = v8929;

    // 0x1414757d6: mov r8b, byte ptr [rbp - 1]
    r8 = t241;

    // 0x1414757e2: mov rbx, qword ptr [rbp - 0x10]
    rbx = v7744;

    // 0x1414757e6: sub rbx, rax
    rbx = v9008;

    // 0x1414757ef: or rcx, r14
    rcx = v8768;

    // 0x1414757f2: mov r14, rcx
    r14 = v9027;

    // 0x1414757f5: mov r9, rcx
    r9 = v9027;

    // 0x1414757fc: or r14, r10
    r14 = v8875;

    // 0x1414757ff: mov rcx, rbx
    rcx = v9010;

    // 0x141475806: add rcx, rax
    rcx = v8958;

    // 0x141475831: mov rdx, qword ptr [rbp - 0x58]
    rdx = v7757;

    // 0x141475835: imul rsi, rdx
    rsi = t242;

    // 0x141475839: lea rdi, [rcx + rdx]
    rdi = t243;

    // 0x14147583d: add rsi, rcx
    rsi = t244;

    // 0x141475844: sub rsi, rdi
    rsi = v9110;

    // 0x141475847: add rdi, rax
    rdi = v9083;

    // 0x141475857: mov rdx, r10
    rdx = v8875;

    // 0x141475862: add r11, rsi
    r11 = v9140;

    // 0x14147586f: add rax, qword ptr [rbp - 0xa0]
    rax = t245;

    // 0x141475880: imul rsi, qword ptr [rbp - 0x18]
    rsi = t246;

    // 0x14147588f: add r10, rsi
    r10 = t247;

    // 0x14147589e: or rsi, rdx
    rsi = v9210;

    // 0x1414758a1: imul rax, rsi
    rax = v9175;

    // 0x1414758a5: add r10, rax
    r10 = t248;

    // 0x1414758b2: add rax, qword ptr [rbp - 0xb0]
    rax = t249;

    // 0x1414758b9: imul rax, rsi
    rax = v9238;

    // 0x1414758d9: add r9, rax
    r9 = t250;

    // 0x1414758e1: mov rsi, r12
    rsi = v8954;

    // 0x1414758e8: mov r8, r12
    r8 = v8954;

    // 0x14147591d: or rsi, rax
    rsi = v9358;

    // 0x141475947: mov rdx, qword ptr [rbp - 0x20]
    rdx = v5723;

    // 0x14147594e: mov rcx, qword ptr [rbp - 0x10]
    rcx = v9062;

    // 0x141475983: or rax, r8
    rax = v9544;

    // 0x141475986: mov rcx, qword ptr [rbp - 0x90]
    rcx = v7770;

    // 0x14147598d: sub rcx, rax
    rcx = v9558;

    // 0x141475994: add rcx, rax
    rcx = v9551;

    // 0x1414759a4: mov rax, qword ptr [rbp - 0x98]
    rax = v7783;

    // 0x1414759ab: sub rax, qword ptr [rbp - 0x38]
    rax = t251;

    // 0x1414759b7: mov r9, qword ptr [rbp - 0x60]
    r9 = v7937;

    // 0x1414759bb: or r8, r9
    r8 = v9619;

    // 0x1414759cc: mov r12, qword ptr [rbp - 0x50]
    r12 = v6722;

    // 0x1414759e0: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v7318;

    // 0x1414759e7: mov rdx, qword ptr [rbp - 0x48]
    rdx = v7731;

    // 0x1414759eb: lea rdi, [rdx + rcx]
    rdi = t252;

    // 0x1414759f3: mov rax, qword ptr [rbp - 0x18]
    rax = v7253;

    // 0x1414759f7: sub rax, rdi
    rax = t253;

    // 0x1414759fa: add rsi, rax
    rsi = t254;

    // 0x1414759fd: mov rdi, qword ptr [rbp - 0xb8]
    rdi = v7695;

    // 0x141475a04: imul rsi, rdi
    rsi = v9680;

    // 0x141475a08: add rcx, rsi
    rcx = t255;

    // 0x141475a0b: neg rcx
    rcx = t256;

    // 0x141475a0e: mov rax, rcx
    rax = v9702;

    // 0x141475a11: sub rax, rdx
    rax = t257;

    // 0x141475a1e: add rdx, rax
    rdx = t258;

    // 0x141475a21: mov rax, r9
    rax = v9619;

    // 0x141475a2c: sub rcx, rdx
    rcx = v9702;

    // 0x141475a2f: mov rdx, qword ptr [rbp - 0x28]
    rdx = v8461;

    // 0x141475a33: add rdx, rcx
    rdx = t259;

    // 0x141475a36: mov r9, rcx
    r9 = v9747;

    // 0x141475a43: add r10, rdx
    r10 = t260;

    // 0x141475a50: imul rbx, qword ptr [rbp - 0x68]
    rbx = t261;

    // 0x141475a5f: add r13, rbx
    r13 = t262;

    // 0x141475a62: imul r13, rdi
    r13 = v9785;

    // 0x141475a66: mov r11, qword ptr [rbp - 0x80]
    r11 = v8443;

    // 0x141475a6e: sub rbx, r13
    rbx = t263;

    // 0x141475a7b: add r15, rbx
    r15 = t264;

    // 0x141475a82: sub rbx, r15
    rbx = v9803;

    // 0x141475a8f: add rdi, rbx
    rdi = t265;

    // 0x141475a92: mov rax, qword ptr [rbp - 0xa8]
    rax = v8289;

    // 0x141475a99: imul rdi, rax
    rdi = v9835;

    // 0x141475a9d: sub rbx, rdi
    rbx = t266;

    // 0x141475aaa: add rdx, rbx
    rdx = t267;

    // 0x141475ab1: or r11, rax
    r11 = v9843;

    // 0x141475ac1: mov rax, qword ptr [rbp - 0x38]
    rax = v7809;

    // 0x141475ac5: sub r14, rax
    r14 = t268;

    // 0x141475ac8: sub r14, r8
    r14 = v9889;

    // 0x141475ad5: add r12, r14
    r12 = t269;

    // 0x141475ad8: imul r12, r11
    r12 = v9907;

    // 0x141475adc: add r12, r8
    r12 = v9915;

    // 0x141475ae9: imul r8, rax
    r8 = t270;

    // 0x141475aed: lea r11, [r12 + rax]
    r11 = t271;

    // 0x141475af1: sub r8, r12
    r8 = t272;

    // 0x141475af4: neg r12
    r12 = t273;

    // 0x141475af7: mov rax, qword ptr [rbp - 0x88]
    rax = v8816;

    // 0x141475b02: add r11, r12
    r11 = v9933;

    // 0x141475b05: sub r8, r12
    r8 = v9935;

    // 0x141475b08: mov r12, qword ptr [rbp - 0x40]
    r12 = v8875;

    // 0x141475b10: add r8, r11
    r8 = v9957;

    // 0x141475b13: mov rcx, qword ptr [rbp - 0x20]
    rcx = v5723;

    // 0x141475b28: mov r11, qword ptr [rbp - 0xd0]
    r11 = v7796;

    // 0x141475b2f: imul r8, r11
    r8 = t274;

    // 0x141475b33: mov r14, qword ptr [rbp - 0xc8]
    r14 = v7828;

    // 0x141475b3a: sub r11, r14
    r11 = v10002;

    // 0x141475b42: sub r8, r14
    r8 = v10004;

    // 0x141475b45: add r14, r11
    r14 = v10018;

    // 0x141475b48: sub r8, r11
    r8 = v10022;

    // 0x141475b4f: add r8, r14
    r8 = v10030;

    // 0x141475b59: sub r9, r10
    r9 = v9765;

    // 0x141475b66: add r8, r9
    r8 = t275;

    // 0x141475b6d: sub r9, r8
    r9 = v10069;

    // 0x141475b7a: add r11, r9
    r11 = t276;

    // 0x141475b7d: add rsi, qword ptr [rbp - 0x10]
    rsi = t277;

    // 0x141475b81: add rsi, qword ptr [rbp - 0x18]
    rsi = v10109;

    // 0x141475b85: add rsi, r10
    rsi = v10117;

    // 0x141475b88: add rsi, r8
    rsi = v10125;

    // 0x141475b95: add r8, rsi
    r8 = t278;

    // 0x141475b9c: add r8, r11
    r8 = v10143;

    // 0x141475b9f: mov r11, rcx
    r11 = v9987;

    // 0x141475ba9: mov r10, qword ptr [rbp - 0x70]
    r10 = v6873;

    // 0x141475bad: mov rcx, qword ptr [rbp - 0x48]
    rcx = v7731;

    // 0x141475bb1: lea rsi, [rcx + r10]
    rsi = t279;

    // 0x141475bbf: sub r8, rsi
    r8 = t280;

    // 0x141475bd1: add r9, rsi
    r9 = t281;

    // 0x141475bd4: add r9, r8
    r9 = v10198;

    // 0x141475be8: add rsi, rcx
    rsi = t282;

    // 0x141475beb: add rsi, qword ptr [rbp - 0xc0]
    rsi = t283;

    // 0x141475c03: imul rsi, qword ptr [rbp - 0x68]
    rsi = t284;

    // 0x141475c08: sub rbx, rdx
    rbx = v9849;

    // 0x141475c15: add r8, rbx
    r8 = t285;

    // 0x141475c1c: sub rbx, r8
    rbx = v10260;

    // 0x141475c29: add r9, rbx
    r9 = t286;

    // 0x141475c30: add rsi, r10
    rsi = t287;

    // 0x141475c33: add rsi, r13
    rsi = t288;

    // 0x141475c36: add rsi, r15
    rsi = v10312;

    // 0x141475c39: add rsi, rdi
    rsi = t289;

    // 0x141475c3c: add rsi, rdx
    rsi = v10328;

    // 0x141475c3f: add rsi, r8
    rsi = v10336;

    // 0x141475c42: add rsi, r9
    rsi = v10344;

    // 0x141475c4f: add rax, rsi
    rax = t290;

    // 0x141475c52: add rax, qword ptr [rbp - 0x78]
    rax = t291;

    // 0x141475c56: mov r12, r11
    r12 = v10163;

    // 0x141475c60: pop rbp
    rbp = v6691;

    // 0x140489182: mov rsp, r12
    rsp = v10378;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v9470;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v9165;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v9228;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v5812;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v9266;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v9572;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v9979;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v6009;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v6071;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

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
    rdx = v10050;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v10412;

    // 0x14014ff7b: mov rax, rcx
    rax = v10406;

    // 0x14014ff88: mov r10, rsi
    r10 = v10540;

    // 0x14014ff8f: mov rbx, r10
    rbx = v10548;

    // 0x14014ff96: mov rcx, r10
    rcx = v10548;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v10462;

    // 0x14014ffaa: xor rbx, rsi
    rbx = 0x16e1723a0c476b42;

    // 0x14014ffb1: or rax, r9
    rax = v10436;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x140150006: mov rdx, rax
    rdx = v10604;

    // 0x140097d90: push rbx
    rsp = 0x7fff001fef90;

    // 0x140097d91: mov r9, rdx
    r9 = v10667;

    // 0x140097d94: mov rax, rcx
    rax = v10644;

    // 0x140097da1: mov r10, rcx
    r10 = v10644;

    // 0x140097da8: mov rsi, r10
    rsi = v10725;

    // 0x140097daf: mov rcx, r10
    rcx = v10725;

    // 0x140097db6: shr rsi, cl
    rsi = v10731;

    // 0x140097ddb: xor rcx, rax
    rcx = 0x1;

    // 0x140097df6: xor r11, rax
    r11 = 0x3;

    // 0x140097e11: xor rsi, rax
    rsi = 0x2;

    // 0x140097e14: mov r10, rcx
    r10 = v10780;

    // 0x140097e1c: mov rax, r10
    rax = v10817;

    // 0x140097e22: div r8
    rax = 0xffffffffffffffff;
    rdx = 0x0;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t292;
    *(uint8_t*)0x7fff001fee4e = t293;
    *(uint8_t*)0x7fff001fee4d = t294;
    *(uint8_t*)0x7fff001fee4c = t295;
    *(uint8_t*)0x7fff001fee4b = t296;
    *(uint8_t*)0x7fff001fee4a = t297;
    *(uint8_t*)0x7fff001fee49 = t298;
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
    *(uint8_t*)0x7fff001fee77 = t299;
    *(uint8_t*)0x7fff001fee76 = t300;
    *(uint8_t*)0x7fff001fee75 = t301;
    *(uint8_t*)0x7fff001fee74 = t302;
    *(uint8_t*)0x7fff001fee73 = t303;
    *(uint8_t*)0x7fff001fee72 = t304;
    *(uint8_t*)0x7fff001fee71 = t305;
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
    *(uint8_t*)0x7fff001fee97 = t306;
    *(uint8_t*)0x7fff001fee96 = t307;
    *(uint8_t*)0x7fff001fee95 = t308;
    *(uint8_t*)0x7fff001fee94 = t309;
    *(uint8_t*)0x7fff001fee93 = t310;
    *(uint8_t*)0x7fff001fee92 = t311;
    *(uint8_t*)0x7fff001fee91 = t312;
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
    *(uint8_t*)0x7fff001feecf = t313;
    *(uint8_t*)0x7fff001feece = t314;
    *(uint8_t*)0x7fff001feecd = t315;
    *(uint8_t*)0x7fff001feecc = t316;
    *(uint8_t*)0x7fff001feecb = t317;
    *(uint8_t*)0x7fff001feeca = t318;
    *(uint8_t*)0x7fff001feec9 = t319;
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
    *(uint8_t*)0x7fff001fee27 = t320;
    *(uint8_t*)0x7fff001fee26 = t321;
    *(uint8_t*)0x7fff001fee25 = t322;
    *(uint8_t*)0x7fff001fee24 = t323;
    *(uint8_t*)0x7fff001fee23 = t324;
    *(uint8_t*)0x7fff001fee22 = t325;
    *(uint8_t*)0x7fff001fee21 = t326;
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
    *(uint8_t*)0x7fff001fef2f = t327;
    *(uint8_t*)0x7fff001fef2e = t328;
    *(uint8_t*)0x7fff001fef2d = t329;
    *(uint8_t*)0x7fff001fef2c = t330;
    *(uint8_t*)0x7fff001fef2b = t331;
    *(uint8_t*)0x7fff001fef2a = t332;
    *(uint8_t*)0x7fff001fef29 = t333;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t334;
    *(uint8_t*)0x7fff001fef3e = t335;
    *(uint8_t*)0x7fff001fef3d = t336;
    *(uint8_t*)0x7fff001fef3c = t337;
    *(uint8_t*)0x7fff001fef3b = t338;
    *(uint8_t*)0x7fff001fef3a = t339;
    *(uint8_t*)0x7fff001fef39 = t340;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t341;
    *(uint8_t*)0x7fff001fef46 = t342;
    *(uint8_t*)0x7fff001fef45 = t343;
    *(uint8_t*)0x7fff001fef44 = t344;
    *(uint8_t*)0x7fff001fef43 = t345;
    *(uint8_t*)0x7fff001fef42 = t346;
    *(uint8_t*)0x7fff001fef41 = t347;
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
    *(uint8_t*)0x7fff001fef67 = t348;
    *(uint8_t*)0x7fff001fef66 = t349;
    *(uint8_t*)0x7fff001fef65 = t350;
    *(uint8_t*)0x7fff001fef64 = t351;
    *(uint8_t*)0x7fff001fef63 = t352;
    *(uint8_t*)0x7fff001fef62 = t353;
    *(uint8_t*)0x7fff001fef61 = t354;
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
    *(uint8_t*)0x7fff001fef97 = t355;
    *(uint8_t*)0x7fff001fef96 = t356;
    *(uint8_t*)0x7fff001fef95 = t357;
    *(uint8_t*)0x7fff001fef94 = t358;
    *(uint8_t*)0x7fff001fef93 = t359;
    *(uint8_t*)0x7fff001fef92 = t360;
    *(uint8_t*)0x7fff001fef91 = t361;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t362;
    *(uint8_t*)0x7fff001fef9e = t363;
    *(uint8_t*)0x7fff001fef9d = t364;
    *(uint8_t*)0x7fff001fef9c = t365;
    *(uint8_t*)0x7fff001fef9b = t366;
    *(uint8_t*)0x7fff001fef9a = t367;
    *(uint8_t*)0x7fff001fef99 = t368;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t369;
    *(uint8_t*)0x7fff001fefb6 = t370;
    *(uint8_t*)0x7fff001fefb5 = t371;
    *(uint8_t*)0x7fff001fefb4 = t372;
    *(uint8_t*)0x7fff001fefb3 = t373;
    *(uint8_t*)0x7fff001fefb2 = t374;
    *(uint8_t*)0x7fff001fefb1 = t375;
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

    // 0x140414b3e: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141773044: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141773055: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141daf25c: push rbp
    *(uint8_t*)0x7fff001fee37 = t348;
    *(uint8_t*)0x7fff001fee36 = t349;
    *(uint8_t*)0x7fff001fee35 = t350;
    *(uint8_t*)0x7fff001fee34 = t351;
    *(uint8_t*)0x7fff001fee33 = t352;
    *(uint8_t*)0x7fff001fee32 = t353;
    *(uint8_t*)0x7fff001fee31 = t354;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141daf26f: mov qword ptr [rbp - 0x48], rdi
    *(uint64_t*)0x7fff001fede8 = v2792;

    // 0x141daf27b: mov qword ptr [rbp - 0x60], rsi
    *(uint8_t*)0x7fff001fedd7 = t376;
    *(uint8_t*)0x7fff001fedd6 = t377;
    *(uint8_t*)0x7fff001fedd5 = t378;
    *(uint8_t*)0x7fff001fedd4 = t379;
    *(uint8_t*)0x7fff001fedd3 = t380;
    *(uint8_t*)0x7fff001fedd2 = t381;
    *(uint8_t*)0x7fff001fedd1 = t382;
    *(uint64_t*)0x7fff001fedd0 = v2805;

    // 0x141daf2a0: cmp r15, rax
    *(bytes<0>*)<sym> = 0x93573ee13309bbc5;

    // 0x141daf2a6: mov qword ptr [rbp - 0x40], rdx
    *(uint64_t*)0x7fff001fedf0 = v2846;

    // 0x141daf2b6: cmp r15, rax
    *(bytes<0>*)<sym> = 0x93573ee13309bbc6;

    // 0x141daf2bc: mov qword ptr [rbp - 0x80], rdx
    *(uint64_t*)0x7fff001fedb0 = v2876;

    // 0x141daf2ca: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t383;
    *(uint8_t*)0x7fff001fee1e = t384;
    *(uint8_t*)0x7fff001fee1d = t385;
    *(uint8_t*)0x7fff001fee1c = t386;
    *(uint8_t*)0x7fff001fee1b = t387;
    *(uint8_t*)0x7fff001fee1a = t388;
    *(uint8_t*)0x7fff001fee19 = t389;
    *(uint64_t*)0x7fff001fee18 = v2891;

    // 0x141daf363: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v3091;

    // 0x141daf36a: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v3109;

    // 0x141daf378: mov qword ptr [rbp - 0x10], r9
    *(uint64_t*)0x7fff001fee20 = v2954;

    // 0x141daf39e: mov qword ptr [rbp - 0xf0], r8
    *(uint8_t*)0x7fff001fed47 = 0x4e;
    *(uint8_t*)0x7fff001fed46 = 0x38;
    *(uint8_t*)0x7fff001fed45 = 0xa0;
    *(uint8_t*)0x7fff001fed44 = 0xa0;
    *(uint8_t*)0x7fff001fed43 = 0x36;
    *(uint8_t*)0x7fff001fed42 = 0xb3;
    *(uint8_t*)0x7fff001fed41 = 0xe5;
    *(uint64_t*)0x7fff001fed40 = v3039;

    // 0x141daf3b7: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v3211;

    // 0x141daf3be: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v3229;

    // 0x141daf400: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x141daf406: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v3324;

    // 0x141daf41b: cmp r15, rax
    *(bytes<0>*)<sym> = 0x5682da5c6736b92c;

    // 0x141daf46d: mov qword ptr [rbp - 0x70], r12
    *(uint64_t*)0x7fff001fedc0 = v2673;

    // 0x141daf4a3: mov qword ptr [rbp - 0x88], rsi
    *(uint8_t*)0x7fff001fedaf = t390;
    *(uint8_t*)0x7fff001fedae = t391;
    *(uint8_t*)0x7fff001fedad = t392;
    *(uint8_t*)0x7fff001fedac = t393;
    *(uint8_t*)0x7fff001fedab = t394;
    *(uint8_t*)0x7fff001fedaa = t395;
    *(uint8_t*)0x7fff001feda9 = t396;
    *(uint64_t*)0x7fff001feda8 = v3364;

    // 0x141daf4cc: mov qword ptr [rbp - 0x98], r8
    *(uint8_t*)0x7fff001fed9f = t397;
    *(uint8_t*)0x7fff001fed9e = t398;
    *(uint8_t*)0x7fff001fed9d = t399;
    *(uint8_t*)0x7fff001fed9c = t400;
    *(uint8_t*)0x7fff001fed9b = t401;
    *(uint8_t*)0x7fff001fed9a = t402;
    *(uint8_t*)0x7fff001fed99 = t403;
    *(uint64_t*)0x7fff001fed98 = v3460;

    // 0x141daf4e9: mov qword ptr [rbp - 0x58], rdx
    *(uint64_t*)0x7fff001fedd8 = v3582;

    // 0x141daf52f: cmp r10, rcx
    *(bytes<0>*)<sym> = t404;

    // 0x141daf53a: movzx eax, al
    *(bytes<0>*)<sym> = t405;
    *(bytes<0>*)<sym> = t406;

    // 0x141daf53d: and ebx, eax
    *(bytes<0>*)<sym> = t407;

    // 0x141daf53f: mov qword ptr [rbp - 0x78], rbx
    *(uint8_t*)0x7fff001fedbf = t408;
    *(uint8_t*)0x7fff001fedbe = t409;
    *(uint8_t*)0x7fff001fedbd = t410;
    *(uint8_t*)0x7fff001fedbc = t411;
    *(uint8_t*)0x7fff001fedbb = t412;
    *(uint8_t*)0x7fff001fedba = t413;
    *(uint8_t*)0x7fff001fedb9 = t414;
    *(uint64_t*)0x7fff001fedb8 = v3693;

    // 0x141daf54d: cmp r15, rax
    *(bytes<0>*)<sym> = 0x4c407d52a1af9f5e;

    // 0x141daf5f2: mov qword ptr [rbp - 0xb8], r8
    *(uint64_t*)0x7fff001fed78 = v3834;

    // 0x141daf64b: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x82070dbbea4a1187;

    // 0x141daf65c: mov qword ptr [rbp - 0x90], rsi
    *(uint64_t*)0x7fff001feda0 = v4020;

    // 0x141daf671: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v4054;

    // 0x141daf679: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v4067;

    // 0x141daf68a: mov qword ptr [rbp - 0xd8], rbx
    *(uint8_t*)0x7fff001fed5f = t415;
    *(uint8_t*)0x7fff001fed5e = t416;
    *(uint8_t*)0x7fff001fed5d = t417;
    *(uint8_t*)0x7fff001fed5c = t418;
    *(uint8_t*)0x7fff001fed5b = t412;
    *(uint8_t*)0x7fff001fed5a = t413;
    *(uint8_t*)0x7fff001fed59 = t414;
    *(uint64_t*)0x7fff001fed58 = v4094;

    // 0x141daf694: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = t419;
    *(uint8_t*)0x7fff001fed6e = t420;
    *(uint8_t*)0x7fff001fed6d = t421;
    *(uint8_t*)0x7fff001fed6c = t422;
    *(uint8_t*)0x7fff001fed6b = t423;
    *(uint8_t*)0x7fff001fed6a = t424;
    *(uint8_t*)0x7fff001fed69 = t425;
    *(uint64_t*)0x7fff001fed68 = v4112;

    // 0x141daf69e: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = t426;
    *(uint8_t*)0x7fff001fede6 = t427;
    *(uint8_t*)0x7fff001fede5 = t428;
    *(uint8_t*)0x7fff001fede4 = t429;
    *(uint8_t*)0x7fff001fede3 = t430;
    *(uint8_t*)0x7fff001fede2 = t431;
    *(uint8_t*)0x7fff001fede1 = t432;
    *(uint64_t*)0x7fff001fede0 = v4130;

    // 0x141daf6c6: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = t433;
    *(uint8_t*)0x7fff001fed86 = t434;
    *(uint8_t*)0x7fff001fed85 = t435;
    *(uint8_t*)0x7fff001fed84 = t436;
    *(uint8_t*)0x7fff001fed83 = t437;
    *(uint8_t*)0x7fff001fed82 = t438;
    *(uint8_t*)0x7fff001fed81 = t439;
    *(uint64_t*)0x7fff001fed80 = v4166;

    // 0x141daf6de: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = t440;
    *(uint8_t*)0x7fff001fed76 = t441;
    *(uint8_t*)0x7fff001fed75 = t442;
    *(uint8_t*)0x7fff001fed74 = t443;
    *(uint8_t*)0x7fff001fed73 = t444;
    *(uint8_t*)0x7fff001fed72 = t445;
    *(uint8_t*)0x7fff001fed71 = t446;
    *(uint64_t*)0x7fff001fed70 = v4183;

    // 0x141daf6e8: mov qword ptr [rbp - 0xa0], rcx
    *(uint64_t*)0x7fff001fed90 = v4202;

    // 0x141daf6f3: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = t447;
    *(uint8_t*)0x7fff001fed8e = t448;
    *(uint8_t*)0x7fff001fed8d = t449;
    *(uint8_t*)0x7fff001fed8c = t450;
    *(uint8_t*)0x7fff001fed8b = t451;
    *(uint8_t*)0x7fff001fed8a = t452;
    *(uint8_t*)0x7fff001fed89 = t453;
    *(uint64_t*)0x7fff001fed88 = v4215;

    // 0x141daf701: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x1;
    *(uint8_t*)0x7fff001fed3b = 0x40;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x3d;
    *(uint64_t*)0x7fff001fed38 = v4228;

    // 0x141daf70f: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = t454;
    *(uint8_t*)0x7fff001fed66 = t455;
    *(uint8_t*)0x7fff001fed65 = t456;
    *(uint8_t*)0x7fff001fed64 = t457;
    *(uint8_t*)0x7fff001fed63 = t458;
    *(uint8_t*)0x7fff001fed62 = t459;
    *(uint8_t*)0x7fff001fed61 = t460;
    *(uint64_t*)0x7fff001fed60 = v4241;

    // 0x141daf71d: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = t461;
    *(uint8_t*)0x7fff001fed4e = t462;
    *(uint8_t*)0x7fff001fed4d = t463;
    *(uint8_t*)0x7fff001fed4c = t464;
    *(uint8_t*)0x7fff001fed4b = t465;
    *(uint8_t*)0x7fff001fed4a = t466;
    *(uint8_t*)0x7fff001fed49 = t467;
    *(uint64_t*)0x7fff001fed48 = v4254;

    // 0x141daf781: mov dword ptr [rdx + rax], ecx
    *(uint32_t*)0x7fff001fed28 = 0x2bcf8621;

    // 0x141daf7f0: mov qword ptr [rbp - 0x68], r15
    *(uint64_t*)0x7fff001fedc8 = v2818;

    // 0x141daf7f7: mov qword ptr [rbp - 0x38], rdx
    *(uint64_t*)0x7fff001fedf8 = v4488;

    // 0x141daf812: mov qword ptr [rdx + rax], rdi
    *(uint64_t*)0x7fff001fed28 = v4508;

    // 0x141daf819: mov qword ptr [rbp - 0x30], rdi
    *(uint64_t*)0x7fff001fee00 = v4508;

    // 0x141daf92b: mov qword ptr [rbp - 0x40], r8
    *(uint64_t*)0x7fff001fedf0 = v4857;

    // 0x141daf973: mov qword ptr [rcx + rax], r15
    *(uint8_t*)0x7fff001fed2f = 0x86;
    *(uint8_t*)0x7fff001fed2e = 0xae;
    *(uint8_t*)0x7fff001fed2d = 0xc3;
    *(uint8_t*)0x7fff001fed2c = 0x2d;
    *(uint8_t*)0x7fff001fed2b = 0xdb;
    *(uint8_t*)0x7fff001fed2a = 0xe4;
    *(uint8_t*)0x7fff001fed29 = 0x46;
    *(uint64_t*)0x7fff001fed28 = v4529;

    // 0x141daf98d: cmp r9, rax
    *(bytes<0>*)<sym> = 0x6c1ecb3904bf1687;

    // 0x141daf9c0: mov qword ptr [rbp - 0x18], rdi
    *(uint64_t*)0x7fff001fee18 = v5033;

    // 0x141dafac4: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v5345;

    // 0x141dafacb: mov qword ptr [rbp - 0x28], r12
    *(uint64_t*)0x7fff001fee08 = v5363;

    // 0x141dafc01: mov qword ptr [r12], r14
    *(uint8_t*)0x7fff001fee47 = t468;
    *(uint8_t*)0x7fff001fee46 = t469;
    *(uint8_t*)0x7fff001fee45 = t470;
    *(uint8_t*)0x7fff001fee44 = t471;
    *(uint8_t*)0x7fff001fee43 = t472;
    *(uint8_t*)0x7fff001fee42 = t473;
    *(uint8_t*)0x7fff001fee41 = t474;
    *(uint64_t*)0x7fff001fee40 = v5715;

    // 0x141dafc0c: mov qword ptr [r12 + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t475;
    *(uint8_t*)0x7fff001fee76 = t476;
    *(uint8_t*)0x7fff001fee75 = t477;
    *(uint8_t*)0x7fff001fee74 = t478;
    *(uint8_t*)0x7fff001fee73 = t479;
    *(uint8_t*)0x7fff001fee72 = t480;
    *(uint8_t*)0x7fff001fee71 = t481;
    *(uint64_t*)0x7fff001fee70 = v5736;

    // 0x141dafc2b: test r8, r8
    *(bytes<0>*)<sym> = v5238;

    // 0x141dafc4a: mov qword ptr [r12 + 0x50], rax
    *(uint8_t*)0x7fff001fee97 = t482;
    *(uint8_t*)0x7fff001fee96 = t483;
    *(uint8_t*)0x7fff001fee95 = t484;
    *(uint8_t*)0x7fff001fee94 = t485;
    *(uint8_t*)0x7fff001fee93 = t486;
    *(uint8_t*)0x7fff001fee92 = t487;
    *(uint8_t*)0x7fff001fee91 = t488;
    *(uint64_t*)0x7fff001fee90 = v5812;

    // 0x141dafc67: mov qword ptr [r12 + 0x88], rax
    *(uint8_t*)0x7fff001feecf = t489;
    *(uint8_t*)0x7fff001feece = t490;
    *(uint8_t*)0x7fff001feecd = t491;
    *(uint8_t*)0x7fff001feecc = t492;
    *(uint8_t*)0x7fff001feecb = t493;
    *(uint8_t*)0x7fff001feeca = t494;
    *(uint8_t*)0x7fff001feec9 = t495;
    *(uint64_t*)0x7fff001feec8 = v5839;

    // 0x141dafccc: mov qword ptr [r12 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = t496;
    *(uint8_t*)0x7fff001fef36 = t497;
    *(uint8_t*)0x7fff001fef35 = t498;
    *(uint8_t*)0x7fff001fef34 = t499;
    *(uint8_t*)0x7fff001fef33 = t500;
    *(uint8_t*)0x7fff001fef32 = t501;
    *(uint8_t*)0x7fff001fef31 = t502;
    *(uint64_t*)0x7fff001fef30 = v5945;

    // 0x141dafd10: mov qword ptr [r12 + 0xf8], rsi
    *(uint8_t*)0x7fff001fef3f = t503;
    *(uint8_t*)0x7fff001fef3e = t504;
    *(uint8_t*)0x7fff001fef3d = t505;
    *(uint8_t*)0x7fff001fef3c = t506;
    *(uint8_t*)0x7fff001fef3b = t507;
    *(uint8_t*)0x7fff001fef3a = t508;
    *(uint8_t*)0x7fff001fef39 = t509;
    *(uint64_t*)0x7fff001fef38 = v6009;

    // 0x141dafd50: mov qword ptr [r12 + 0x100], rsi
    *(uint8_t*)0x7fff001fef47 = t510;
    *(uint8_t*)0x7fff001fef46 = t511;
    *(uint8_t*)0x7fff001fef45 = t512;
    *(uint8_t*)0x7fff001fef44 = t513;
    *(uint8_t*)0x7fff001fef43 = t514;
    *(uint8_t*)0x7fff001fef42 = t515;
    *(uint8_t*)0x7fff001fef41 = t516;
    *(uint64_t*)0x7fff001fef40 = v6071;

    // 0x141dafd7c: mov qword ptr [r12 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = t517;
    *(uint8_t*)0x7fff001fefb6 = t518;
    *(uint8_t*)0x7fff001fefb5 = t519;
    *(uint8_t*)0x7fff001fefb4 = t520;
    *(uint8_t*)0x7fff001fefb3 = t521;
    *(uint8_t*)0x7fff001fefb2 = t522;
    *(uint8_t*)0x7fff001fefb1 = t523;
    *(uint64_t*)0x7fff001fefb0 = v6106;

    // 0x141dafe60: mov qword ptr [r12 + 0x198], rdi
    *(uint8_t*)0x7fff001fefdf = t524;
    *(uint8_t*)0x7fff001fefde = t525;
    *(uint8_t*)0x7fff001fefdd = t526;
    *(uint8_t*)0x7fff001fefdc = t527;
    *(uint8_t*)0x7fff001fefdb = t528;
    *(uint8_t*)0x7fff001fefda = t529;
    *(uint8_t*)0x7fff001fefd9 = t530;
    *(uint64_t*)0x7fff001fefd8 = v6349;

    // 0x141dafe8c: mov qword ptr [r12 + 0x1a0], rsi
    *(uint8_t*)0x7fff001fefe7 = t531;
    *(uint8_t*)0x7fff001fefe6 = t532;
    *(uint8_t*)0x7fff001fefe5 = t533;
    *(uint8_t*)0x7fff001fefe4 = t534;
    *(uint8_t*)0x7fff001fefe3 = t535;
    *(uint8_t*)0x7fff001fefe2 = t536;
    *(uint8_t*)0x7fff001fefe1 = t537;
    *(uint64_t*)0x7fff001fefe0 = v6400;

    // 0x141dafeaf: mov qword ptr [r12 + 0x1a8], rsi
    *(uint64_t*)0x7fff001fefe8 = v6427;

    // 0x141dafee2: mov qword ptr [r12 + 0x1b0], rsi
    *(uint64_t*)0x7fff001feff0 = v6482;

    // 0x14147500f: push rbp
    *(uint8_t*)0x7fff001fee37 = t538;
    *(uint8_t*)0x7fff001fee36 = t539;
    *(uint8_t*)0x7fff001fee35 = t540;
    *(uint8_t*)0x7fff001fee34 = t541;
    *(uint8_t*)0x7fff001fee33 = t542;
    *(uint8_t*)0x7fff001fee32 = t543;
    *(uint8_t*)0x7fff001fee31 = t544;
    *(uint64_t*)0x7fff001fee30 = v6691;

    // 0x141475035: mov qword ptr [rbp - 0x20], r12
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x7f;
    *(uint8_t*)0x7fff001fee14 = 0xff;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x1f;
    *(uint8_t*)0x7fff001fee11 = 0xee;
    *(uint64_t*)0x7fff001fee10 = v5723;

    // 0x141475050: cmp r11, rax
    *(bytes<0>*)<sym> = 0xdc5257c58748e37d;

    // 0x141475053: setb byte ptr [rbp - 3]
    *(uint8_t*)0x7fff001fee2d = 0x1;

    // 0x141475063: cmp r11, rax
    *(bytes<0>*)<sym> = 0xdc5257c58748e37e;

    // 0x141475069: mov qword ptr [rbp - 0x40], rdx
    *(uint64_t*)0x7fff001fedf0 = v6777;

    // 0x141475077: cmp r11, rax
    *(bytes<0>*)<sym> = 0x12b7479c09415f00;

    // 0x141475088: cmp r11, rax
    *(bytes<0>*)<sym> = 0x12b7479c09415eff;

    // 0x14147512f: mov qword ptr [rbp - 0x70], rdi
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x1;
    *(uint8_t*)0x7fff001fedc3 = 0x40;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x3d;
    *(uint64_t*)0x7fff001fedc0 = v6873;

    // 0x141475211: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = t545;
    *(uint8_t*)0x7fff001fee1e = t546;
    *(uint8_t*)0x7fff001fee1d = t547;
    *(uint8_t*)0x7fff001fee1c = t548;
    *(uint8_t*)0x7fff001fee1b = t549;
    *(uint8_t*)0x7fff001fee1a = t550;
    *(uint8_t*)0x7fff001fee19 = t551;
    *(uint64_t*)0x7fff001fee18 = v7253;

    // 0x141475227: mov qword ptr [rbp - 0xa0], rbx
    *(uint8_t*)0x7fff001fed97 = t552;
    *(uint8_t*)0x7fff001fed96 = t553;
    *(uint8_t*)0x7fff001fed95 = t554;
    *(uint8_t*)0x7fff001fed94 = t555;
    *(uint8_t*)0x7fff001fed93 = t556;
    *(uint8_t*)0x7fff001fed92 = t557;
    *(uint8_t*)0x7fff001fed91 = t558;
    *(uint64_t*)0x7fff001fed90 = v7272;

    // 0x141475243: mov qword ptr [rbp - 0xb0], rdx
    *(uint8_t*)0x7fff001fed87 = t559;
    *(uint8_t*)0x7fff001fed86 = t560;
    *(uint8_t*)0x7fff001fed85 = t561;
    *(uint8_t*)0x7fff001fed84 = t562;
    *(uint8_t*)0x7fff001fed83 = t563;
    *(uint8_t*)0x7fff001fed82 = t564;
    *(uint8_t*)0x7fff001fed81 = t565;
    *(uint64_t*)0x7fff001fed80 = v7297;

    // 0x141475250: mov qword ptr [rbp - 0xd8], rdx
    *(uint8_t*)0x7fff001fed5f = t566;
    *(uint8_t*)0x7fff001fed5e = t567;
    *(uint8_t*)0x7fff001fed5d = t568;
    *(uint8_t*)0x7fff001fed5c = t569;
    *(uint8_t*)0x7fff001fed5b = t570;
    *(uint8_t*)0x7fff001fed5a = t571;
    *(uint8_t*)0x7fff001fed59 = t572;
    *(uint64_t*)0x7fff001fed58 = v7318;

    // 0x1414752a2: cmp rbx, rax
    *(bytes<0>*)<sym> = t573;

    // 0x1414752ad: and eax, edx
    *(bytes<0>*)<sym> = t574;

    // 0x1414752af: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t575;
    *(uint8_t*)0x7fff001fedce = t576;
    *(uint8_t*)0x7fff001fedcd = t577;
    *(uint8_t*)0x7fff001fedcc = t578;
    *(uint8_t*)0x7fff001fedcb = t579;
    *(uint8_t*)0x7fff001fedca = t580;
    *(uint8_t*)0x7fff001fedc9 = t581;
    *(uint64_t*)0x7fff001fedc8 = v7433;

    // 0x1414752c1: cmp r11, rax
    *(bytes<0>*)<sym> = 0x314b41560d0344e9;

    // 0x1414752c4: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x1414752d4: cmp r11, rax
    *(bytes<0>*)<sym> = 0x314b41560d0344ea;

    // 0x1414752d7: mov qword ptr [rbp - 0x50], r11
    *(uint8_t*)0x7fff001fede7 = 0xaa;
    *(uint8_t*)0x7fff001fede6 = 0x1;
    *(uint8_t*)0x7fff001fede5 = 0x7e;
    *(uint8_t*)0x7fff001fede4 = 0x65;
    *(uint8_t*)0x7fff001fede3 = 0x41;
    *(uint8_t*)0x7fff001fede2 = 0xfb;
    *(uint8_t*)0x7fff001fede1 = 0x45;
    *(uint64_t*)0x7fff001fede0 = v6722;

    // 0x141475393: mov qword ptr [rbp - 0xb8], rsi
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v7695;

    // 0x1414753b5: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t582;
    *(uint8_t*)0x7fff001fedee = t583;
    *(uint8_t*)0x7fff001feded = t584;
    *(uint8_t*)0x7fff001fedec = t585;
    *(uint8_t*)0x7fff001fedeb = t586;
    *(uint8_t*)0x7fff001fedea = t587;
    *(uint8_t*)0x7fff001fede9 = t588;
    *(uint64_t*)0x7fff001fede8 = v7731;

    // 0x1414753bd: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t589;
    *(uint8_t*)0x7fff001fee26 = t590;
    *(uint8_t*)0x7fff001fee25 = t591;
    *(uint8_t*)0x7fff001fee24 = t592;
    *(uint8_t*)0x7fff001fee23 = t593;
    *(uint8_t*)0x7fff001fee22 = t594;
    *(uint8_t*)0x7fff001fee21 = t595;
    *(uint64_t*)0x7fff001fee20 = v7744;

    // 0x1414753c5: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = t596;
    *(uint8_t*)0x7fff001fedde = t597;
    *(uint8_t*)0x7fff001feddd = t598;
    *(uint8_t*)0x7fff001feddc = t599;
    *(uint8_t*)0x7fff001feddb = t600;
    *(uint8_t*)0x7fff001fedda = t601;
    *(uint8_t*)0x7fff001fedd9 = t602;
    *(uint64_t*)0x7fff001fedd8 = v7757;

    // 0x1414753d0: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = t603;
    *(uint8_t*)0x7fff001feda6 = t604;
    *(uint8_t*)0x7fff001feda5 = t605;
    *(uint8_t*)0x7fff001feda4 = t606;
    *(uint8_t*)0x7fff001feda3 = t607;
    *(uint8_t*)0x7fff001feda2 = t608;
    *(uint8_t*)0x7fff001feda1 = t609;
    *(uint64_t*)0x7fff001feda0 = v7770;

    // 0x1414753de: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = t610;
    *(uint8_t*)0x7fff001fed9e = t611;
    *(uint8_t*)0x7fff001fed9d = t612;
    *(uint8_t*)0x7fff001fed9c = t613;
    *(uint8_t*)0x7fff001fed9b = t614;
    *(uint8_t*)0x7fff001fed9a = t615;
    *(uint8_t*)0x7fff001fed99 = t616;
    *(uint64_t*)0x7fff001fed98 = v7783;

    // 0x1414753ec: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = t617;
    *(uint8_t*)0x7fff001fed66 = t618;
    *(uint8_t*)0x7fff001fed65 = t619;
    *(uint8_t*)0x7fff001fed64 = t620;
    *(uint8_t*)0x7fff001fed63 = t621;
    *(uint8_t*)0x7fff001fed62 = t622;
    *(uint8_t*)0x7fff001fed61 = t623;
    *(uint64_t*)0x7fff001fed60 = v7796;

    // 0x1414753fa: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t624;
    *(uint8_t*)0x7fff001fedfe = t625;
    *(uint8_t*)0x7fff001fedfd = t626;
    *(uint8_t*)0x7fff001fedfc = t627;
    *(uint8_t*)0x7fff001fedfb = t628;
    *(uint8_t*)0x7fff001fedfa = t629;
    *(uint8_t*)0x7fff001fedf9 = t630;
    *(uint64_t*)0x7fff001fedf8 = v7809;

    // 0x14147541a: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v7828;

    // 0x141475454: mov qword ptr [rcx + r14], r8
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v7007;

    // 0x14147546f: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x5d6b4945502e6903;

    // 0x141475484: mov qword ptr [rbp - 0x60], rsi
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v7937;

    // 0x1414754b4: mov qword ptr [rbp - 0xc0], r8
    *(uint8_t*)0x7fff001fed77 = 0x9f;
    *(uint8_t*)0x7fff001fed76 = 0xff;
    *(uint8_t*)0x7fff001fed75 = 0x76;
    *(uint8_t*)0x7fff001fed74 = 0x31;
    *(uint8_t*)0x7fff001fed73 = 0xd2;
    *(uint8_t*)0x7fff001fed72 = 0x1d;
    *(uint8_t*)0x7fff001fed71 = 0x21;
    *(uint64_t*)0x7fff001fed70 = v8006;

    // 0x141475589: mov byte ptr [rbp - 1], bl
    *(uint8_t*)0x7fff001fee2f = 0x84;

    // 0x1414755aa: mov qword ptr [rbp - 0xa8], rdi
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v8289;

    // 0x1414755fd: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x4a31276f1bf43503;

    // 0x141475638: mov qword ptr [rbp - 0x28], r10
    *(uint8_t*)0x7fff001fee0f = 0xa0;
    *(uint8_t*)0x7fff001fee0e = 0x60;
    *(uint8_t*)0x7fff001fee0d = 0xb0;
    *(uint8_t*)0x7fff001fee0c = 0x4d;
    *(uint8_t*)0x7fff001fee0b = 0xc0;
    *(uint8_t*)0x7fff001fee0a = 0x52;
    *(uint8_t*)0x7fff001fee09 = 0x4e;
    *(uint64_t*)0x7fff001fee08 = v8461;

    // 0x14147573c: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v8443;

    // 0x14147576c: mov qword ptr [rbp - 0x88], rdi
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v8816;

    // 0x141475777: shr edi, 0xc
    *(bytes<0>*)<sym> = t631;

    // 0x1414757cf: mov qword ptr [rbp - 0x78], r13
    *(uint8_t*)0x7fff001fedbf = t632;
    *(uint8_t*)0x7fff001fedbe = t633;
    *(uint8_t*)0x7fff001fedbd = t634;
    *(uint8_t*)0x7fff001fedbc = t635;
    *(uint8_t*)0x7fff001fedbb = t636;
    *(uint8_t*)0x7fff001fedba = t637;
    *(uint8_t*)0x7fff001fedb9 = t638;
    *(uint64_t*)0x7fff001fedb8 = v8969;

    // 0x1414757f8: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v9027;

    // 0x141475809: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v9062;

    // 0x14147585a: mov qword ptr [rbp - 0x40], r10
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v8875;

    // 0x1414758f8: cmp r12d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141475901: cmp eax, r12d
    *(bytes<0>*)<sym> = 0xff000001;

    // 0x14147592c: cmp eax, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141475934: test r12d, 0xffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141475945: cmp edx, eax
    *(bytes<0>*)<sym> = 0xff000001;

    // 0x14147594b: mov qword ptr [rdx], r13
    *(uint8_t*)0x7fff001fee47 = t632;
    *(uint8_t*)0x7fff001fee46 = t633;
    *(uint8_t*)0x7fff001fee45 = t634;
    *(uint8_t*)0x7fff001fee44 = t635;
    *(uint8_t*)0x7fff001fee43 = t636;
    *(uint8_t*)0x7fff001fee42 = t637;
    *(uint8_t*)0x7fff001fee41 = t638;
    *(uint64_t*)0x7fff001fee40 = v8969;

    // 0x141475952: mov qword ptr [rdx + 8], rcx
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint64_t*)0x7fff001fee48 = v9470;

    // 0x141475956: mov qword ptr [rdx + 0x30], r11
    *(uint8_t*)0x7fff001fee77 = 0x6e;
    *(uint8_t*)0x7fff001fee76 = 0xe;
    *(uint8_t*)0x7fff001fee75 = 0xf6;
    *(uint8_t*)0x7fff001fee74 = 0x51;
    *(uint8_t*)0x7fff001fee73 = 0x5c;
    *(uint8_t*)0x7fff001fee72 = 0x70;
    *(uint8_t*)0x7fff001fee71 = 0x10;
    *(uint64_t*)0x7fff001fee70 = v9165;

    // 0x14147595a: mov qword ptr [rdx + 0x48], r10
    *(uint8_t*)0x7fff001fee8f = t639;
    *(uint8_t*)0x7fff001fee8e = t640;
    *(uint8_t*)0x7fff001fee8d = t641;
    *(uint8_t*)0x7fff001fee8c = t642;
    *(uint8_t*)0x7fff001fee8b = t643;
    *(uint8_t*)0x7fff001fee8a = t644;
    *(uint8_t*)0x7fff001fee89 = t645;
    *(uint64_t*)0x7fff001fee88 = v9228;

    // 0x14147595e: mov qword ptr [rdx + 0x88], r9
    *(uint8_t*)0x7fff001feecf = t646;
    *(uint8_t*)0x7fff001feece = t647;
    *(uint8_t*)0x7fff001feecd = t648;
    *(uint8_t*)0x7fff001feecc = t649;
    *(uint8_t*)0x7fff001feecb = t650;
    *(uint8_t*)0x7fff001feeca = t651;
    *(uint8_t*)0x7fff001feec9 = t652;
    *(uint64_t*)0x7fff001feec8 = v9266;

    // 0x141475997: mov qword ptr [rdx + 0xe8], rcx
    *(uint8_t*)0x7fff001fef2f = 0x0;
    *(uint8_t*)0x7fff001fef2e = 0x0;
    *(uint8_t*)0x7fff001fef2d = 0x0;
    *(uint8_t*)0x7fff001fef2c = 0x0;
    *(uint8_t*)0x7fff001fef2b = 0x0;
    *(uint8_t*)0x7fff001fef2a = 0x0;
    *(uint8_t*)0x7fff001fef29 = 0x0;
    *(uint64_t*)0x7fff001fef28 = v9572;

    // 0x1414759ef: mov qword ptr [rbp - 0x10], rdi
    *(uint8_t*)0x7fff001fee27 = t653;
    *(uint8_t*)0x7fff001fee26 = t654;
    *(uint8_t*)0x7fff001fee25 = t655;
    *(uint8_t*)0x7fff001fee24 = t656;
    *(uint8_t*)0x7fff001fee23 = t657;
    *(uint8_t*)0x7fff001fee22 = t658;
    *(uint8_t*)0x7fff001fee21 = t659;
    *(uint64_t*)0x7fff001fee20 = v9657;

    // 0x141475a28: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v9732;

    // 0x141475b17: mov qword ptr [rcx + 0xf0], r8
    *(uint8_t*)0x7fff001fef37 = t660;
    *(uint8_t*)0x7fff001fef36 = t661;
    *(uint8_t*)0x7fff001fef35 = t662;
    *(uint8_t*)0x7fff001fef34 = t663;
    *(uint8_t*)0x7fff001fef33 = t664;
    *(uint8_t*)0x7fff001fef32 = t665;
    *(uint8_t*)0x7fff001fef31 = t666;
    *(uint64_t*)0x7fff001fef30 = v9979;

    // 0x141475b52: mov qword ptr [rcx + 0x170], r8
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v10050;

    // 0x141475ba2: mov qword ptr [rcx + 0x198], r8
    *(uint8_t*)0x7fff001fefdf = t667;
    *(uint8_t*)0x7fff001fefde = t668;
    *(uint8_t*)0x7fff001fefdd = t669;
    *(uint8_t*)0x7fff001fefdc = t670;
    *(uint8_t*)0x7fff001fefdb = t671;
    *(uint8_t*)0x7fff001fefda = t672;
    *(uint8_t*)0x7fff001fefd9 = t673;
    *(uint64_t*)0x7fff001fefd8 = v10155;

    // 0x141475bd7: mov qword ptr [r11 + 0x1a0], r9
    *(uint8_t*)0x7fff001fefe7 = t674;
    *(uint8_t*)0x7fff001fefe6 = t675;
    *(uint8_t*)0x7fff001fefe5 = t676;
    *(uint8_t*)0x7fff001fefe4 = t677;
    *(uint8_t*)0x7fff001fefe3 = t678;
    *(uint8_t*)0x7fff001fefe2 = t679;
    *(uint8_t*)0x7fff001fefe1 = t680;
    *(uint64_t*)0x7fff001fefe0 = v10206;

    // 0x141475bf2: mov qword ptr [r11 + 0x1a8], rsi
    *(uint8_t*)0x7fff001fefef = t681;
    *(uint8_t*)0x7fff001fefee = t682;
    *(uint8_t*)0x7fff001fefed = t683;
    *(uint8_t*)0x7fff001fefec = t684;
    *(uint8_t*)0x7fff001fefeb = t685;
    *(uint8_t*)0x7fff001fefea = t686;
    *(uint8_t*)0x7fff001fefe9 = t687;
    *(uint64_t*)0x7fff001fefe8 = v10235;

    // 0x140489185: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x48;
    *(uint8_t*)0x7fff001fee39 = 0x91;
    *(uint64_t*)0x7fff001fee38 = 0x14048918a;

    // 0x140489192: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x48;
    *(uint8_t*)0x7fff001feff9 = 0x91;
    *(uint64_t*)0x7fff001feff8 = 0x140489196;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t688;
    *(uint8_t*)0x7fff001feff6 = t689;
    *(uint8_t*)0x7fff001feff5 = t690;
    *(uint8_t*)0x7fff001feff4 = t691;
    *(uint8_t*)0x7fff001feff3 = t692;
    *(uint8_t*)0x7fff001feff2 = t693;
    *(uint8_t*)0x7fff001feff1 = t694;
    *(uint64_t*)0x7fff001feff0 = v10418;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t695;
    *(uint8_t*)0x7fff001fefee = t696;
    *(uint8_t*)0x7fff001fefed = t697;
    *(uint8_t*)0x7fff001fefec = t698;
    *(uint8_t*)0x7fff001fefeb = t699;
    *(uint8_t*)0x7fff001fefea = t700;
    *(uint8_t*)0x7fff001fefe9 = t701;
    *(uint64_t*)0x7fff001fefe8 = v10426;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t702;
    *(uint8_t*)0x7fff001fefe6 = t703;
    *(uint8_t*)0x7fff001fefe5 = t704;
    *(uint8_t*)0x7fff001fefe4 = t705;
    *(uint8_t*)0x7fff001fefe3 = t706;
    *(uint8_t*)0x7fff001fefe2 = t707;
    *(uint8_t*)0x7fff001fefe1 = t708;
    *(uint64_t*)0x7fff001fefe0 = v10458;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t709;
    *(uint8_t*)0x7fff001fefde = t710;
    *(uint8_t*)0x7fff001fefdd = t711;
    *(uint8_t*)0x7fff001fefdc = t712;
    *(uint8_t*)0x7fff001fefdb = t713;
    *(uint8_t*)0x7fff001fefda = t714;
    *(uint8_t*)0x7fff001fefd9 = t715;
    *(uint64_t*)0x7fff001fefd8 = v10456;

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
    *(uint8_t*)0x7fff001fefa7 = 0x6e;
    *(uint8_t*)0x7fff001fefa6 = 0xe;
    *(uint8_t*)0x7fff001fefa5 = 0xf6;
    *(uint8_t*)0x7fff001fefa4 = 0x51;
    *(uint8_t*)0x7fff001fefa3 = 0x5c;
    *(uint8_t*)0x7fff001fefa2 = 0x70;
    *(uint8_t*)0x7fff001fefa1 = 0x10;
    *(uint64_t*)0x7fff001fefa0 = v10540;

    // 0x140097d8f: push rdi
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint64_t*)0x7fff001fef98 = v10577;

    // 0x140097d90: push rbx
    *(uint8_t*)0x7fff001fef97 = 0x16;
    *(uint8_t*)0x7fff001fef96 = 0xe1;
    *(uint8_t*)0x7fff001fef95 = 0x72;
    *(uint8_t*)0x7fff001fef94 = 0x3a;
    *(uint8_t*)0x7fff001fef93 = 0xc;
    *(uint8_t*)0x7fff001fef92 = 0x47;
    *(uint8_t*)0x7fff001fef91 = 0x6b;
    *(uint64_t*)0x7fff001fef90 = v10590;

    // 0x140097e17: test r11, rcx
    *(bytes<0>*)<sym> = 0x1;
```
