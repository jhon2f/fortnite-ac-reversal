# Devirtualized pseudocode — chain bdll_1803dc458

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803dc458` |
| seed | `0x672ff2a2bd8165e8` |
| insns_emulated | `3845` |
| expected_insns | `1125` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xd019f262c5cd9eaf` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1131 |
| raw mem_writes | 6454 |
| stmts after lifting | 2483 |
| constant-only writes before fold | 1456 |
| constant-only writes after fold  | 1456 |
| byte-stores coalesced | 128 |
| stmts killed by DCE | 865 |
| CSE duplicate RHS avoided | 54 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.61 |

## Final register state (meta.final_regs)

```
   rax = 0xd019f262c5cd8a6d
   rcx = 0x0
   rdx = 0x0
   r12 = 0x0
   r13 = 0xd34dfc384ff81fc3
   rsp = 0x7fff001fef68
   rip = 0xd019f262c5cd9eb1
```

## CSE common sub-expressions

```
    t1 = zext<?>(v4037)
    t2 = (v6326 ^ v6322)
    t3 = (v6328 * v6322)
    t4 = (v6339 >> 0x3c)
    t5 = (v6348 >> 0x20)
    t6 = (v6350 >> (zext<64>(extract<7:0>(v6341)) & 0x3f))
    t7 = (v6357 ^ v6335)
    t8 = (v6373 ^ v6371)
    t9 = (v6375 * v6371)
   t10 = (v6386 >> 0x3c)
   t11 = (v6395 >> 0x20)
   t12 = (v6397 >> (zext<64>(extract<7:0>(v6388)) & 0x3f))
   t13 = (v6364 * v6322)
   t14 = (v6404 ^ v6382)
   t15 = (v6415 * v6371)
   t16 = (v6422 ^ v6411)
   t17 = (v6435 ^ v6433)
   t18 = (v6437 * v6433)
   t19 = (v6448 >> 0x3c)
   t20 = (v6457 >> 0x20)
   t21 = (v6459 >> (zext<64>(extract<7:0>(v6450)) & 0x3f))
   t22 = (v6473 ^ v6426)
   t23 = (v6466 ^ v6444)
   t24 = (v6482 * v6433)
   t25 = (v6489 ^ v6411)
   t26 = (v6500 ^ v6493)
   t27 = (v6502 | v6475)
   t28 = (v6518 ^ v6516)
   t29 = (v6520 * v6516)
   t30 = (v6531 >> 0x3c)
   t31 = (v6540 >> 0x20)
   t32 = (v6542 >> (zext<64>(extract<7:0>(v6533)) & 0x3f))
   t33 = (v6549 ^ v6527)
   t34 = (v6556 * v6516)
   t35 = (v6563 ^ v6411)
   t36 = (v6574 ^ v6567)
   t37 = (v6576 | v6509)
   t38 = concat(0x0, ((v6614 == 1) ? 0x1 : 0x0))
   t39 = (v6324 ^ v6618)
   t40 = (v6620 * v6618)
   t41 = (v6631 >> 0x3c)
   t42 = (v6640 >> 0x20)
   t43 = (v6642 >> (zext<64>(extract<7:0>(v6633)) & 0x3f))
   t44 = zext<?>(v6656)
   t45 = (v6649 ^ v6627)
   t46 = (v6664 * v6618)
   t47 = (v6671 ^ v6411)
   t48 = (v6675 - v5707)
   t49 = (v6682 - v5776)
   t50 = (v6690 - v6039)
   t51 = (v6706 - v6598)
   t52 = (v6722 + v6714)
   t53 = (v6724 * v6657)
   t54 = (v6770 + v6764)
   t55 = (v6810 - v6812)
   t56 = (v6814 + v6801)
   t57 = (v6830 + v6822)
   t58 = (v6891 - v6812)
   t59 = (v6893 + v6882)
   t60 = (v6921 + v6913)
   t61 = (v6657 | v6596)
   t62 = (v6952 + v6937)
   t63 = (v6962 | v6964)
   t64 = -(v6937)
   t65 = (v6993 * v6975)
   t66 = (v7001 + v6954)
   t67 = (v7095 - v7088)
   t68 = (v7088 + v7109)
   t69 = (v7115 - v7113)
   t70 = (v7125 - v7113)
   t71 = (v7153 - v7149)
   t72 = (v7097 - v7109)
   t73 = (v7185 + v7109)
   t74 = (v7177 - v7210)
   t75 = (v7225 - v7149)
   t76 = (v7193 + v7149)
   t77 = (v7241 + v7210)
   t78 = (v7233 * v6945)
   t79 = (v7249 + v7257)
   t80 = (v7271 ^ v4090)
   t81 = (v7273 - v7291)
   t82 = (v7291 + v7303)
   t83 = (v7309 - v7307)
   t84 = (v7323 - v7307)
   t85 = (v7352 + v7344)
   t86 = (v7368 - v7364)
   t87 = (v7293 - v7303)
   t88 = (v7400 + v7303)
   t89 = (v7392 - v7418)
   t90 = (v7422 - v7364)
   t91 = (v7408 + v7364)
   t92 = (v7438 + v7418)
   t93 = (v7430 * v6945)
   t94 = (v7446 + v7454)
   t95 = (v7479 ^ v7269)
   t96 = (v7487 - v7494)
   t97 = -(v7494)
   t98 = (v7494 + v7532)
   t99 = -(v7532)
  t100 = (v7548 * v6975)
  t101 = (v7556 + v7540)
  t102 = -(v7694)
  t103 = (v7694 + v7704)
  t104 = (v7688 - v7708)
  t105 = (v7726 + v7716)
  t106 = (v7724 + v7736)
  t107 = (v7736 + v7704)
  t108 = -(v7748)
  t109 = (v7776 * v7769)
  t110 = (v7784 + v7740)
  t111 = (v7854 | v7201)
  t112 = (v7861 * v7819)
  t113 = (v7874 + v7868)
  t114 = (v7899 - v7901)
  t115 = concat(extract<63:8>(v7788), 0x1)
  t116 = (v8103 * v7903)
  t117 = (v8110 + v7901)
  t118 = (v8145 | v8147)
  t119 = (v8408 * v8101)
  t120 = (v8444 + v8416)
  t121 = (v8460 + v8452)
  t122 = (v8462 + v6778)
  t123 = (v8704 * v8702)
  t124 = (v8710 >> 0x20)
  t125 = (v8719 >> 0x3c)
  t126 = (v8712 >> (zext<64>(extract<7:0>(v8721)) & 0x3f))
  t127 = (v8728 ^ v8706)
  t128 = (v8739 * v8702)
  t129 = (v8748 ^ v8686)
  t130 = (v8746 * v8752)
  t131 = (v8737 ^ v8686)
  t132 = (v8782 ^ v8778)
  t133 = (v8735 * v8752)
  t134 = (v8694 ^ v8686)
  t135 = (v8800 ^ v8796)
  t136 = (v8692 * v8752)
  t137 = (v8814 ^ v8690)
  t138 = (v8700 * v8752)
  t139 = -(v8825)
  t140 = (v8841 * v8752)
  t141 = -(v8843)
  t142 = (v8859 * v8752)
  t143 = -(v8861)
  t144 = (v8698 * v8752)
  t145 = -(v8877)
  t146 = (v8696 * v8752)
  t147 = (v8897 - v8893)
  t148 = extract<63:56>(v2059)
  t149 = extract<55:48>(v2059)
  t150 = extract<47:40>(v2059)
  t151 = extract<39:32>(v2059)
  t152 = extract<31:24>(v2059)
  t153 = extract<23:16>(v2059)
  t154 = extract<15:8>(v2059)
  t155 = extract<63:56>(v2050)
  t156 = extract<55:48>(v2050)
  t157 = extract<47:40>(v2050)
  t158 = extract<39:32>(v2050)
  t159 = extract<31:24>(v2050)
  t160 = extract<23:16>(v2050)
  t161 = extract<15:8>(v2050)
  t162 = extract<63:56>(v2056)
  t163 = extract<55:48>(v2056)
  t164 = extract<47:40>(v2056)
  t165 = extract<39:32>(v2056)
  t166 = extract<31:24>(v2056)
  t167 = extract<23:16>(v2056)
  t168 = extract<15:8>(v2056)
  t169 = extract<63:56>(v2048)
  t170 = extract<55:48>(v2048)
  t171 = extract<47:40>(v2048)
  t172 = extract<39:32>(v2048)
  t173 = extract<31:24>(v2048)
  t174 = extract<23:16>(v2048)
  t175 = extract<15:8>(v2048)
  t176 = extract<63:56>(v2049)
  t177 = extract<55:48>(v2049)
  t178 = extract<47:40>(v2049)
  t179 = extract<39:32>(v2049)
  t180 = extract<31:24>(v2049)
  t181 = extract<23:16>(v2049)
  t182 = extract<15:8>(v2049)
  t183 = extract<63:56>(v2055)
  t184 = extract<55:48>(v2055)
  t185 = extract<47:40>(v2055)
  t186 = extract<39:32>(v2055)
  t187 = extract<31:24>(v2055)
  t188 = extract<23:16>(v2055)
  t189 = extract<15:8>(v2055)
  t190 = extract<63:56>(v2054)
  t191 = extract<55:48>(v2054)
  t192 = extract<47:40>(v2054)
  t193 = extract<39:32>(v2054)
  t194 = extract<31:24>(v2054)
  t195 = extract<23:16>(v2054)
  t196 = extract<15:8>(v2054)
  t197 = extract<63:56>(v2051)
  t198 = extract<55:48>(v2051)
  t199 = extract<47:40>(v2051)
  t200 = extract<39:32>(v2051)
  t201 = extract<31:24>(v2051)
  t202 = extract<23:16>(v2051)
  t203 = extract<15:8>(v2051)
  t204 = extract<63:56>(v2247)
  t205 = extract<55:48>(v2247)
  t206 = extract<47:40>(v2247)
  t207 = extract<39:32>(v2247)
  t208 = extract<31:24>(v2247)
  t209 = extract<23:16>(v2247)
  t210 = extract<15:8>(v2247)
  t211 = extract<63:56>(v2058)
  t212 = extract<55:48>(v2058)
  t213 = extract<47:40>(v2058)
  t214 = extract<39:32>(v2058)
  t215 = extract<31:24>(v2058)
  t216 = extract<23:16>(v2058)
  t217 = extract<15:8>(v2058)
  t218 = extract<63:56>(v2053)
  t219 = extract<55:48>(v2053)
  t220 = extract<47:40>(v2053)
  t221 = extract<39:32>(v2053)
  t222 = extract<31:24>(v2053)
  t223 = extract<23:16>(v2053)
  t224 = extract<15:8>(v2053)
  t225 = extract<63:56>(v2057)
  t226 = extract<55:48>(v2057)
  t227 = extract<47:40>(v2057)
  t228 = extract<39:32>(v2057)
  t229 = extract<31:24>(v2057)
  t230 = extract<23:16>(v2057)
  t231 = extract<15:8>(v2057)
  t232 = extract<63:56>(v3972)
  t233 = extract<55:48>(v3972)
  t234 = extract<47:40>(v3972)
  t235 = extract<39:32>(v3972)
  t236 = extract<31:24>(v3972)
  t237 = extract<23:16>(v3972)
  t238 = extract<15:8>(v3972)
  t239 = extract<63:56>(v3985)
  t240 = extract<55:48>(v3985)
  t241 = extract<47:40>(v3985)
  t242 = extract<39:32>(v3985)
  t243 = extract<31:24>(v3985)
  t244 = extract<23:16>(v3985)
  t245 = extract<15:8>(v3985)
  t246 = extract<63:56>(v4011)
  t247 = extract<55:48>(v4011)
  t248 = extract<47:40>(v4011)
  t249 = extract<39:32>(v4011)
  t250 = extract<31:24>(v4011)
  t251 = extract<23:16>(v4011)
  t252 = extract<15:8>(v4011)
  t253 = extract<63:56>(v4024)
  t254 = extract<55:48>(v4024)
  t255 = extract<47:40>(v4024)
  t256 = extract<39:32>(v4024)
  t257 = extract<31:24>(v4024)
  t258 = extract<23:16>(v4024)
  t259 = extract<15:8>(v4024)
  t260 = extract<31:0>(v2055)
  t261 = extract<63:56>(v4038)
  t262 = extract<55:48>(v4038)
  t263 = extract<47:40>(v4038)
  t264 = extract<39:32>(v4038)
  t265 = extract<63:56>(v4051)
  t266 = extract<55:48>(v4051)
  t267 = extract<47:40>(v4051)
  t268 = extract<39:32>(v4051)
  t269 = extract<31:24>(v4051)
  t270 = extract<23:16>(v4051)
  t271 = extract<15:8>(v4051)
  t272 = extract<63:56>(v4064)
  t273 = extract<55:48>(v4064)
  t274 = extract<47:40>(v4064)
  t275 = extract<39:32>(v4064)
  t276 = extract<31:24>(v4064)
  t277 = extract<23:16>(v4064)
  t278 = extract<15:8>(v4064)
  t279 = extract<63:56>(v4077)
  t280 = extract<55:48>(v4077)
  t281 = extract<47:40>(v4077)
  t282 = extract<39:32>(v4077)
  t283 = extract<31:24>(v4077)
  t284 = extract<23:16>(v4077)
  t285 = extract<15:8>(v4077)
  t286 = extract<63:56>(v4103)
  t287 = extract<55:48>(v4103)
  t288 = extract<47:40>(v4103)
  t289 = extract<39:32>(v4103)
  t290 = extract<31:24>(v4103)
  t291 = extract<23:16>(v4103)
  t292 = extract<15:8>(v4103)
  t293 = extract<63:56>(v4116)
  t294 = extract<55:48>(v4116)
  t295 = extract<47:40>(v4116)
  t296 = extract<39:32>(v4116)
  t297 = extract<31:24>(v4116)
  t298 = extract<23:16>(v4116)
  t299 = extract<15:8>(v4116)
  t300 = extract<63:56>(v5097)
  t301 = extract<55:48>(v5097)
  t302 = extract<47:40>(v5097)
  t303 = extract<39:32>(v5097)
  t304 = extract<31:24>(v5097)
  t305 = extract<23:16>(v5097)
  t306 = extract<15:8>(v5097)
  t307 = extract<63:56>(v5234)
  t308 = extract<55:48>(v5234)
  t309 = extract<47:40>(v5234)
  t310 = extract<39:32>(v5234)
  t311 = extract<31:24>(v5234)
  t312 = extract<23:16>(v5234)
  t313 = extract<15:8>(v5234)
  t314 = (0x1 & extract<31:0>(v6616))
  t315 = extract<63:56>(v6778)
  t316 = extract<55:48>(v6778)
  t317 = extract<47:40>(v6778)
  t318 = extract<39:32>(v6778)
  t319 = extract<31:24>(v6778)
  t320 = extract<23:16>(v6778)
  t321 = extract<15:8>(v6778)
  t322 = extract<63:56>(v6975)
  t323 = extract<55:48>(v6975)
  t324 = extract<47:40>(v6975)
  t325 = extract<39:32>(v6975)
  t326 = extract<31:24>(v6975)
  t327 = extract<23:16>(v6975)
  t328 = extract<15:8>(v6975)
  t329 = extract<63:56>(v7273)
  t330 = extract<55:48>(v7273)
  t331 = extract<47:40>(v7273)
  t332 = extract<39:32>(v7273)
  t333 = extract<31:24>(v7273)
  t334 = extract<23:16>(v7273)
  t335 = extract<15:8>(v7273)
  t336 = extract<63:56>(v7458)
  t337 = extract<55:48>(v7458)
  t338 = extract<47:40>(v7458)
  t339 = extract<39:32>(v7458)
  t340 = extract<31:24>(v7458)
  t341 = extract<23:16>(v7458)
  t342 = extract<15:8>(v7458)
  t343 = extract<63:56>(v7972)
  t344 = extract<55:48>(v7972)
  t345 = extract<47:40>(v7972)
  t346 = extract<39:32>(v7972)
  t347 = extract<31:24>(v7972)
  t348 = extract<23:16>(v7972)
  t349 = extract<15:8>(v7972)
  t350 = extract<63:56>(v7005)
  t351 = extract<55:48>(v7005)
  t352 = extract<47:40>(v7005)
  t353 = extract<39:32>(v7005)
  t354 = extract<31:24>(v7005)
  t355 = extract<23:16>(v7005)
  t356 = extract<15:8>(v7005)
  t357 = extract<63:56>(v7261)
  t358 = extract<55:48>(v7261)
  t359 = extract<47:40>(v7261)
  t360 = extract<39:32>(v7261)
  t361 = extract<31:24>(v7261)
  t362 = extract<23:16>(v7261)
  t363 = extract<15:8>(v7261)
  t364 = extract<63:56>(v7460)
  t365 = extract<55:48>(v7460)
  t366 = extract<47:40>(v7460)
  t367 = extract<39:32>(v7460)
  t368 = extract<31:24>(v7460)
  t369 = extract<23:16>(v7460)
  t370 = extract<15:8>(v7460)
  t371 = extract<63:56>(v7560)
  t372 = extract<55:48>(v7560)
  t373 = extract<47:40>(v7560)
  t374 = extract<39:32>(v7560)
  t375 = extract<31:24>(v7560)
  t376 = extract<23:16>(v7560)
  t377 = extract<15:8>(v7560)
  t378 = extract<63:56>(v7788)
  t379 = extract<55:48>(v7788)
  t380 = extract<47:40>(v7788)
  t381 = extract<39:32>(v7788)
  t382 = extract<31:24>(v7788)
  t383 = extract<23:16>(v7788)
  t384 = extract<15:8>(v7788)
  t385 = extract<63:56>(v7882)
  t386 = extract<55:48>(v7882)
  t387 = extract<47:40>(v7882)
  t388 = extract<39:32>(v7882)
  t389 = extract<31:24>(v7882)
  t390 = extract<23:16>(v7882)
  t391 = extract<15:8>(v7882)
  t392 = extract<63:56>(v8114)
  t393 = extract<55:48>(v8114)
  t394 = extract<47:40>(v8114)
  t395 = extract<39:32>(v8114)
  t396 = extract<31:24>(v8114)
  t397 = extract<23:16>(v8114)
  t398 = extract<15:8>(v8114)
  t399 = extract<63:56>(v8526)
  t400 = extract<55:48>(v8526)
  t401 = extract<47:40>(v8526)
  t402 = extract<39:32>(v8526)
  t403 = extract<31:24>(v8526)
  t404 = extract<23:16>(v8526)
  t405 = extract<15:8>(v8526)
  t406 = extract<63:56>(v8530)
  t407 = extract<55:48>(v8530)
  t408 = extract<47:40>(v8530)
  t409 = extract<39:32>(v8530)
  t410 = extract<31:24>(v8530)
  t411 = extract<23:16>(v8530)
  t412 = extract<15:8>(v8530)
  t413 = extract<63:56>(v8550)
  t414 = extract<55:48>(v8550)
  t415 = extract<47:40>(v8550)
  t416 = extract<39:32>(v8550)
  t417 = extract<31:24>(v8550)
  t418 = extract<23:16>(v8550)
  t419 = extract<15:8>(v8550)
  t420 = extract<63:56>(v8540)
  t421 = extract<55:48>(v8540)
  t422 = extract<47:40>(v8540)
  t423 = extract<39:32>(v8540)
  t424 = extract<31:24>(v8540)
  t425 = extract<23:16>(v8540)
  t426 = extract<15:8>(v8540)
  t427 = extract<63:56>(v8546)
  t428 = extract<55:48>(v8546)
  t429 = extract<47:40>(v8546)
  t430 = extract<39:32>(v8546)
  t431 = extract<31:24>(v8546)
  t432 = extract<23:16>(v8546)
  t433 = extract<15:8>(v8546)
  t434 = extract<63:56>(v8504)
  t435 = extract<55:48>(v8504)
  t436 = extract<47:40>(v8504)
  t437 = extract<39:32>(v8504)
  t438 = extract<31:24>(v8504)
  t439 = extract<23:16>(v8504)
  t440 = extract<15:8>(v8504)
  t441 = extract<63:56>(v8560)
  t442 = extract<55:48>(v8560)
  t443 = extract<47:40>(v8560)
  t444 = extract<39:32>(v8560)
  t445 = extract<31:24>(v8560)
  t446 = extract<23:16>(v8560)
  t447 = extract<15:8>(v8560)
  t448 = extract<63:56>(v8538)
  t449 = extract<55:48>(v8538)
  t450 = extract<47:40>(v8538)
  t451 = extract<39:32>(v8538)
  t452 = extract<31:24>(v8538)
  t453 = extract<23:16>(v8538)
  t454 = extract<15:8>(v8538)
  t455 = extract<63:56>(v8688)
  t456 = extract<55:48>(v8688)
  t457 = extract<47:40>(v8688)
  t458 = extract<39:32>(v8688)
  t459 = extract<31:24>(v8688)
  t460 = extract<23:16>(v8688)
  t461 = extract<15:8>(v8688)
  t462 = extract<7:0>(v8899)
  t463 = (0x2 * extract<7:0>(v8899))
  t464 = (0x3 * extract<7:0>(v8899))
  t465 = (0x4 * extract<7:0>(v8899))
  t466 = (0x5 * extract<7:0>(v8899))
  t467 = (0x6 * extract<7:0>(v8899))
  t468 = (0x7 * extract<7:0>(v8899))
  t469 = (0x8 * extract<7:0>(v8899))
  t470 = (0x9 * extract<7:0>(v8899))
  t471 = (0xa * extract<7:0>(v8899))
  t472 = (0xb * extract<7:0>(v8899))
  t473 = (0xc * extract<7:0>(v8899))
  t474 = (0xd * extract<7:0>(v8899))
  t475 = (0xe * extract<7:0>(v8899))
  t476 = (0xf * extract<7:0>(v8899))
  t477 = (0x10 * extract<7:0>(v8899))
  t478 = (0x11 * extract<7:0>(v8899))
  t479 = (0x12 * extract<7:0>(v8899))
  t480 = (0x13 * extract<7:0>(v8899))
  t481 = (0x14 * extract<7:0>(v8899))
  t482 = (0x15 * extract<7:0>(v8899))
  t483 = (0x16 * extract<7:0>(v8899))
  t484 = (0x17 * extract<7:0>(v8899))
  t485 = (0x18 * extract<7:0>(v8899))
  t486 = (0x19 * extract<7:0>(v8899))
  t487 = (0x1a * extract<7:0>(v8899))
  t488 = (0x1b * extract<7:0>(v8899))
  t489 = (0x1c * extract<7:0>(v8899))
  t490 = (0x1d * extract<7:0>(v8899))
  t491 = (0x1e * extract<7:0>(v8899))
  t492 = (0x1f * extract<7:0>(v8899))
  t493 = (0x20 * extract<7:0>(v8899))
  t494 = (0x21 * extract<7:0>(v8899))
  t495 = (0x22 * extract<7:0>(v8899))
  t496 = (0x23 * extract<7:0>(v8899))
  t497 = (0x24 * extract<7:0>(v8899))
  t498 = (0x25 * extract<7:0>(v8899))
  t499 = (0x26 * extract<7:0>(v8899))
  t500 = (0x27 * extract<7:0>(v8899))
  t501 = (0x28 * extract<7:0>(v8899))
  t502 = (0x29 * extract<7:0>(v8899))
  t503 = (0x2a * extract<7:0>(v8899))
  t504 = (0x2b * extract<7:0>(v8899))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x181193cf1: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180f08e30: mov rbp, rsp
    rbp = v2770;

    // 0x180f08e3a: mov r13, qword ptr [r12 + 0xc0]
    r13 = v2398;

    // 0x180f08e42: mov r15, qword ptr [r12 + 0x198]
    r15 = v2731;

    // 0x180f08e86: mov rdi, qword ptr [r12 + 0x170]
    rdi = v2411;

    // 0x180f08e98: mov rax, r14
    rax = v2869;

    // 0x180f08eab: imul rdx, rcx
    rdx = v2889;

    // 0x180f08eb9: mov r8, rdi
    r8 = v2865;

    // 0x180f08ebc: xor r8, rsi
    r8 = v2901;

    // 0x180f08ec3: mov rcx, r8
    rcx = v2912;

    // 0x180f08eca: mov rax, r8
    rax = v2912;

    // 0x180f08eef: mov rsi, rdi
    rsi = v2865;

    // 0x180f08ef2: xor rsi, rdx
    rsi = v2979;

    // 0x180f08ef9: mov rcx, rsi
    rcx = v2990;

    // 0x180f08f00: mov rbx, rsi
    rbx = v2990;

    // 0x180f08f1e: mov rdx, rdi
    rdx = v2865;

    // 0x180f08f21: mov r10, rdi
    r10 = v2865;

    // 0x180f08f28: xor rdx, rsi
    rdx = v3037;

    // 0x180f08f2f: mov rcx, rdx
    rcx = v3061;

    // 0x180f08f36: mov r8, rdx
    r8 = v3061;

    // 0x180f08f8e: or rdx, rcx
    rdx = v3092;

    // 0x180f08fa6: xor r10, r8
    r10 = v3193;

    // 0x180f08fad: mov rcx, r10
    rcx = v3202;

    // 0x180f08fb4: mov r11, r10
    r11 = v3202;

    // 0x180f08fea: imul rcx, rdx
    rcx = v3280;

    // 0x180f08fee: mov r10, rdx
    r10 = v3273;

    // 0x180f09013: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v2822;

    // 0x180f0901f: imul rax, rcx
    rax = v3326;

    // 0x180f09048: imul r8, r10
    r8 = v3403;

    // 0x180f09058: imul rax, rcx
    rax = v3417;

    // 0x180f0907d: imul r8, r10
    r8 = v3472;

    // 0x180f09095: imul rax, rcx
    rax = v3497;

    // 0x180f090c0: imul r9, r10
    r9 = v3574;

    // 0x180f090c7: imul rax, rcx
    rax = v3594;

    // 0x180f090e5: mov r11, rdi
    r11 = v3641;

    // 0x180f090e8: xor r11, r10
    r11 = v3643;

    // 0x180f090ef: mov rcx, r11
    rcx = v3654;

    // 0x180f090f6: mov r8, r11
    r8 = v3654;

    // 0x180f0910a: mov r14, rdi
    r14 = v3641;

    // 0x180f0910d: xor r14, rax
    r14 = v3683;

    // 0x180f09114: mov rcx, r14
    rcx = v3694;

    // 0x180f0911b: mov r9, r14
    r9 = v3694;

    // 0x180f0914d: mov r10, rdi
    r10 = v3641;

    // 0x180f09150: xor r10, r8
    r10 = v3761;

    // 0x180f09157: mov rcx, r10
    rcx = v3772;

    // 0x180f0915e: mov r11, r10
    r11 = v3772;

    // 0x180f0917f: or r8, rax
    r8 = v3754;

    // 0x180f0918c: xor rdi, rax
    rdi = v3835;

    // 0x180f09193: mov rcx, rdi
    rcx = v3844;

    // 0x180f0919a: mov r10, rdi
    r10 = v3844;

    // 0x180f091e2: or rax, r8
    rax = v3828;

    // 0x180f091e5: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x180f091f0: mov rax, qword ptr [r12 + 8]
    rax = v2059;

    // 0x180f091fc: mov rax, qword ptr [r12 + 0x38]
    rax = v2050;

    // 0x180f09208: mov rax, qword ptr [r12 + 0x50]
    rax = v2234;

    // 0x180f09214: mov rax, qword ptr [r12 + 0x78]
    rax = v2048;

    // 0x180f0921d: mov rax, qword ptr [r12 + 0x80]
    rax = v2049;

    // 0x180f0922c: mov eax, dword ptr [r12 + 0xa0]
    rax = t1;

    // 0x180f09238: mov rax, qword ptr [r12 + 0xb8]
    rax = v2054;

    // 0x180f09244: mov rax, qword ptr [r12 + 0xc8]
    rax = v2051;

    // 0x180f09253: mov rax, qword ptr [r12 + 0xf0]
    rax = v2247;

    // 0x180f09271: mov rax, qword ptr [r12 + 0x120]
    rax = v2058;

    // 0x180f09280: mov rax, qword ptr [r12 + 0x138]
    rax = v2053;

    // 0x180f09296: mov rcx, qword ptr [rbp - 0x18]
    rcx = v2949;

    // 0x180f092ac: mov r14, r10
    r14 = v4133;

    // 0x180f092af: xor r14, r8
    r14 = v4137;

    // 0x180f092b6: mov rcx, r14
    rcx = v4148;

    // 0x180f092bd: mov rbx, r14
    rbx = v4148;

    // 0x180f092d1: mov rax, r10
    rax = v4133;

    // 0x180f092d4: xor rax, rdi
    rax = v4177;

    // 0x180f092db: mov rcx, rax
    rcx = v4188;

    // 0x180f092e9: mov r12, rax
    r12 = v4188;

    // 0x180f092f0: shr r12, cl
    r12 = v4214;

    // 0x180f0931b: mov r14, r10
    r14 = v4133;

    // 0x180f0931e: xor r14, rax
    r14 = v4266;

    // 0x180f09325: mov rcx, r14
    rcx = v4277;

    // 0x180f0932c: mov r12, r14
    r12 = v4277;

    // 0x180f09357: mov rax, r10
    rax = v4133;

    // 0x180f0935a: xor rax, rdx
    rax = v4333;

    // 0x180f09361: mov rcx, rax
    rcx = v4344;

    // 0x180f09368: mov r12, rax
    r12 = v4344;

    // 0x180f093a3: mov r15, r10
    r15 = v4133;

    // 0x180f09440: mov rax, rbx
    rax = v4738;

    // 0x180f0944a: mov rcx, rax
    rcx = v4751;

    // 0x180f09451: mov r8, rax
    r8 = v4751;

    // 0x180f09468: mov rdx, rbx
    rdx = v4738;

    // 0x180f09472: mov rcx, rdx
    rcx = v4798;

    // 0x180f09479: mov r14, rdx
    r14 = v4798;

    // 0x180f0949b: mov rdx, rbx
    rdx = v4738;

    // 0x180f094a5: mov rcx, rdx
    rcx = v4860;

    // 0x180f094ac: mov r10, rdx
    r10 = v4860;

    // 0x180f094f4: mov rdx, rbx
    rdx = v4738;

    // 0x180f094fe: mov rcx, rdx
    rcx = v4967;

    // 0x180f09505: mov r10, rdx
    r10 = v4967;

    // 0x180f0954b: mov rcx, rbx
    rcx = v5064;

    // 0x180f09552: mov rdx, rbx
    rdx = v5064;

    // 0x180f09566: mov r15, qword ptr [rbp - 0x40]
    r15 = v3365;

    // 0x180f0956a: mov r12, qword ptr [rbp - 0x68]
    r12 = v4051;

    // 0x180f095b6: mov rbx, qword ptr [rbp - 0x48]
    rbx = v2865;

    // 0x180f095ba: mov r8, rbx
    r8 = v5192;

    // 0x180f095bd: xor r8, rax
    r8 = v5190;

    // 0x180f095c4: mov rcx, r8
    rcx = v5203;

    // 0x180f095cb: mov rdx, r8
    rdx = v5203;

    // 0x180f095df: mov r15, qword ptr [rbp - 0x60]
    r15 = v4116;

    // 0x180f095f8: mov rsi, rbx
    rsi = v5192;

    // 0x180f095fb: xor rsi, rax
    rsi = v5258;

    // 0x180f09602: mov rcx, rsi
    rcx = v5269;

    // 0x180f09609: mov r8, rsi
    r8 = v5269;

    // 0x180f0962a: mov r15, rax
    r15 = v5318;

    // 0x180f0963e: mov rsi, rbx
    rsi = v5192;

    // 0x180f09641: xor rsi, rax
    rsi = v5338;

    // 0x180f09648: mov rcx, rsi
    rcx = v5349;

    // 0x180f0964f: mov r8, rsi
    r8 = v5349;

    // 0x180f0967e: imul r11, rax
    r11 = v4891;

    // 0x180f09684: mov rax, rcx
    rax = v5398;

    // 0x180f09698: mov r8, rbx
    r8 = v5192;

    // 0x180f0969b: xor r8, rax
    r8 = v5458;

    // 0x180f096a2: mov rcx, r8
    rcx = v5469;

    // 0x180f096a9: mov r10, r8
    r10 = v5469;

    // 0x180f096d6: mov r10, rax
    r10 = v5543;

    // 0x180f096e3: mov r8, rbx
    r8 = v5192;

    // 0x180f096e6: xor r8, rax
    r8 = v5547;

    // 0x180f096ed: mov rcx, r8
    rcx = v5558;

    // 0x180f096f4: mov r14, r8
    r14 = v5558;

    // 0x180f09708: mov r15, qword ptr [rbp - 0x30]
    r15 = v3536;

    // 0x180f09728: mov rax, r14
    rax = v5627;

    // 0x180f0973b: mov rax, rbx
    rax = v5192;

    // 0x180f0973e: xor rax, rdi
    rax = v4177;

    // 0x180f09745: mov rcx, rax
    rcx = v5674;

    // 0x180f0974c: mov rdx, rax
    rdx = v5674;

    // 0x180f09753: shr rdx, cl
    rdx = v5689;

    // 0x180f0975a: add r14, r11
    r14 = v5436;

    // 0x180f0976f: mov rax, qword ptr [rbp - 0x50]
    rax = v2794;

    // 0x180f09773: mov r11, qword ptr [rbp - 8]
    r11 = v2852;

    // 0x180f0978b: imul r12, rax
    r12 = v5768;

    // 0x180f0978f: mov rcx, rdx
    rcx = v5726;

    // 0x180f097a5: mov rdi, rax
    rdi = v5800;

    // 0x180f097b2: mov r8, rbx
    r8 = v5192;

    // 0x180f097b5: xor r8, rsi
    r8 = v5810;

    // 0x180f097bc: mov rcx, r8
    rcx = v5821;

    // 0x180f097c3: mov rdx, r8
    rdx = v5821;

    // 0x180f097da: mov r10, rbx
    r10 = v5192;

    // 0x180f097dd: xor r10, r9
    r10 = v5857;

    // 0x180f097e4: mov rcx, r10
    rcx = v5868;

    // 0x180f097eb: mov r8, r10
    r8 = v5868;

    // 0x180f0980d: mov r9, rbx
    r9 = v5192;

    // 0x180f09810: xor r9, rsi
    r9 = v5919;

    // 0x180f09817: mov rcx, r9
    rcx = v5930;

    // 0x180f0981e: mov r10, r9
    r10 = v5930;

    // 0x180f09835: mov rcx, rax
    rcx = v5961;

    // 0x180f0985d: mov rax, qword ptr [rbp - 0x20]
    rax = v3286;

    // 0x180f09868: imul rdi, rax
    rdi = v5808;

    // 0x180f0987d: mov r9, rbx
    r9 = v5192;

    // 0x180f09880: mov r15, rbx
    r15 = v5192;

    // 0x180f09883: xor r9, r8
    r9 = v6052;

    // 0x180f0988a: mov rcx, r9
    rcx = v6065;

    // 0x180f09891: mov r10, r9
    r10 = v6065;

    // 0x180f098a5: mov rax, qword ptr [rbp - 0x38]
    rax = v3622;

    // 0x180f098b6: mov rax, r11
    rax = v5746;

    // 0x180f098e1: mov rax, rsi
    rax = v6160;

    // 0x180f098f2: mov r8, r15
    r8 = v6056;

    // 0x180f098f5: xor r8, rsi
    r8 = v6180;

    // 0x180f098fc: mov rcx, r8
    rcx = v6191;

    // 0x180f09903: mov r9, r8
    r9 = v6191;

    // 0x180f0990a: shr r9, cl
    r9 = v6206;

    // 0x180f0991b: mov rcx, r9
    rcx = v6231;

    // 0x180f09947: add rcx, rsi
    rcx = v6302;

    // 0x180f09961: mov rax, qword ptr [rbp - 0x90]
    rax = v3972;

    // 0x180f09968: mov r9, rax
    r9 = v6324;

    // 0x180f0996b: xor r9, r8
    r9 = t2;

    // 0x180f0996e: imul r9, r8
    r9 = t3;

    // 0x180f09972: mov rcx, r9
    rcx = v6335;

    // 0x180f09975: shr rcx, 0x3c
    rcx = t4;

    // 0x180f09979: mov r15, r9
    r15 = v6335;

    // 0x180f0997c: shr r15, 0x20
    r15 = t5;

    // 0x180f09980: shr r15, cl
    r15 = t6;

    // 0x180f09983: xor r15, r9
    r15 = t7;

    // 0x180f09990: mov r13, rax
    r13 = v6324;

    // 0x180f09993: xor r13, r9
    r13 = t8;

    // 0x180f09996: imul r13, r9
    r13 = t9;

    // 0x180f0999a: mov rcx, r13
    rcx = v6382;

    // 0x180f0999d: shr rcx, 0x3c
    rcx = t10;

    // 0x180f099a1: mov r10, r13
    r10 = v6382;

    // 0x180f099a4: shr r10, 0x20
    r10 = t11;

    // 0x180f099a8: shr r10, cl
    r10 = t12;

    // 0x180f099ab: imul r15, r8
    r15 = t13;

    // 0x180f099af: xor r10, r13
    r10 = t14;

    // 0x180f099b2: imul r10, r9
    r10 = t15;

    // 0x180f099b6: xor r10, r15
    r10 = t16;

    // 0x180f099c3: mov r9, rax
    r9 = v6324;

    // 0x180f099c6: xor r9, r8
    r9 = t17;

    // 0x180f099c9: imul r9, r8
    r9 = t18;

    // 0x180f099cd: mov rcx, r9
    rcx = v6444;

    // 0x180f099d0: shr rcx, 0x3c
    rcx = t19;

    // 0x180f099d4: mov r13, r9
    r13 = v6444;

    // 0x180f099d7: shr r13, 0x20
    r13 = t20;

    // 0x180f099db: shr r13, cl
    r13 = t21;

    // 0x180f099e8: xor rcx, r10
    rcx = t22;

    // 0x180f099eb: xor r13, r9
    r13 = t23;

    // 0x180f099ee: imul r13, r8
    r13 = t24;

    // 0x180f099f2: xor r13, r15
    r13 = t25;

    // 0x180f099ff: xor r10, r13
    r10 = t26;

    // 0x180f09a02: or r10, rcx
    r10 = t27;

    // 0x180f09a0f: mov r9, rax
    r9 = v6324;

    // 0x180f09a12: xor r9, r8
    r9 = t28;

    // 0x180f09a15: imul r9, r8
    r9 = t29;

    // 0x180f09a19: mov rcx, r9
    rcx = v6527;

    // 0x180f09a1c: shr rcx, 0x3c
    rcx = t30;

    // 0x180f09a20: mov r13, r9
    r13 = v6527;

    // 0x180f09a23: shr r13, 0x20
    r13 = t31;

    // 0x180f09a27: shr r13, cl
    r13 = t32;

    // 0x180f09a2a: xor r13, r9
    r13 = t33;

    // 0x180f09a2d: imul r13, r8
    r13 = t34;

    // 0x180f09a31: xor r13, r15
    r13 = t35;

    // 0x180f09a3e: xor rcx, r13
    rcx = t36;

    // 0x180f09a41: mov rdi, qword ptr [rbp - 0x50]
    rdi = v2794;

    // 0x180f09a48: mov rbx, qword ptr [rbp - 0x80]
    rbx = v3305;

    // 0x180f09a53: imul r11, r13
    r11 = v6314;

    // 0x180f09a5a: or rcx, r10
    rcx = t37;

    // 0x180f09a5d: sete r8b
    r8 = t38;

    // 0x180f09a6b: xor rax, r9
    rax = t39;

    // 0x180f09a6e: imul rax, r9
    rax = t40;

    // 0x180f09a72: mov rcx, rax
    rcx = v6627;

    // 0x180f09a75: shr rcx, 0x3c
    rcx = t41;

    // 0x180f09a79: mov r10, rax
    r10 = v6627;

    // 0x180f09a7c: shr r10, 0x20
    r10 = t42;

    // 0x180f09a80: shr r10, cl
    r10 = t43;

    // 0x180f09a83: and ebx, r8d
    rbx = t44;

    // 0x180f09a86: xor r10, rax
    r10 = t45;

    // 0x180f09a89: imul r10, r9
    r10 = t46;

    // 0x180f09a8d: xor r10, r15
    r10 = t47;

    // 0x180f09a90: sub r10, r14
    r10 = t48;

    // 0x180f09a93: sub r10, r12
    r10 = t49;

    // 0x180f09a96: sub r10, qword ptr [rbp - 0xc8]
    r10 = t50;

    // 0x180f09a9d: sub r10, rsi
    r10 = v6698;

    // 0x180f09aa0: sub r10, r11
    r10 = t51;

    // 0x180f09aad: add rax, r10
    rax = t52;

    // 0x180f09aba: add r14, rsi
    r14 = v6740;

    // 0x180f09ac0: imul rax, rbx
    rax = t53;

    // 0x180f09ad1: add r14, rax
    r14 = t54;

    // 0x180f09ae2: mov rdx, rdi
    rdx = v6583;

    // 0x180f09ae8: mov rdi, qword ptr [rbp - 0x98]
    rdi = v4077;

    // 0x180f09aef: mov rcx, rdi
    rcx = v6808;

    // 0x180f09af2: mov rsi, qword ptr [rbp - 0x118]
    rsi = v3985;

    // 0x180f09af9: sub rcx, rsi
    rcx = t55;

    // 0x180f09afc: add rcx, rax
    rcx = t56;

    // 0x180f09b09: add rax, rcx
    rax = t57;

    // 0x180f09b0c: mov rcx, qword ptr [rbp - 0x18]
    rcx = v4941;

    // 0x180f09b10: or rcx, qword ptr [rbp - 0xd8]
    rcx = v5038;

    // 0x180f09b17: mov r14, qword ptr [rbp - 0x30]
    r14 = v5598;

    // 0x180f09b1b: mov r9, qword ptr [rbp - 0xd0]
    r9 = v5166;

    // 0x180f09b22: or r9, r14
    r9 = v6849;

    // 0x180f09b25: or rcx, r9
    rcx = v6853;

    // 0x180f09b28: mov r9, rcx
    r9 = v6860;

    // 0x180f09b3c: mov r10, rdx
    r10 = v6799;

    // 0x180f09b3f: mov rdx, qword ptr [rbp - 0x28]
    rdx = v2792;

    // 0x180f09b43: sub rdx, rsi
    rdx = t58;

    // 0x180f09b46: add rdx, rcx
    rdx = t59;

    // 0x180f09b4d: sub rdx, rax
    rdx = v6901;

    // 0x180f09b5a: add r15, rdx
    r15 = t60;

    // 0x180f09b5d: mov r12, qword ptr [rbp - 0x10]
    r12 = v5748;

    // 0x180f09b61: imul r15, r12
    r15 = v6923;

    // 0x180f09b65: add r15, rax
    r15 = v6933;

    // 0x180f09b68: or rbx, r13
    rbx = t61;

    // 0x180f09b6b: mov rcx, rsi
    rcx = v6812;

    // 0x180f09b6e: add rcx, r15
    rcx = t62;

    // 0x180f09b71: mov rdx, rbx
    rdx = v6945;

    // 0x180f09b74: mov r13, qword ptr [rbp - 0x20]
    r13 = v6021;

    // 0x180f09b78: or rdx, r13
    rdx = t63;

    // 0x180f09b7b: mov r11, qword ptr [rbp - 8]
    r11 = v6160;

    // 0x180f09b7f: or rdx, r11
    rdx = v6966;

    // 0x180f09b86: neg r15
    r15 = t64;

    // 0x180f09b89: imul r15, rdx
    r15 = t65;

    // 0x180f09b8d: add r15, rcx
    r15 = t66;

    // 0x180f09b9a: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v4436;

    // 0x180f09ba1: add rcx, rax
    rcx = v7013;

    // 0x180f09bcc: mov rax, rdi
    rax = v6808;

    // 0x180f09bcf: sub rax, rdx
    rax = t67;

    // 0x180f09bd2: mov r9, qword ptr [rbp - 0x40]
    r9 = v5418;

    // 0x180f09bd6: mov rcx, r9
    rcx = v7105;

    // 0x180f09bd9: imul rcx, rax
    rcx = v7097;

    // 0x180f09bdd: lea rsi, [rdx + rcx]
    rsi = t68;

    // 0x180f09be1: mov r8, qword ptr [rbp - 0x70]
    r8 = v4011;

    // 0x180f09be5: sub r8, rsi
    r8 = t69;

    // 0x180f09be8: mov rdi, qword ptr [rbp - 0x78]
    rdi = v4038;

    // 0x180f09bec: sub rdi, rsi
    rdi = t70;

    // 0x180f09bef: mov r10, r8
    r10 = v7117;

    // 0x180f09bf6: sub rdi, r10
    rdi = v7127;

    // 0x180f09bf9: imul rdi, r12
    rdi = v7141;

    // 0x180f09bfd: sub r8, r10
    r8 = v7117;

    // 0x180f09c00: sub r8, rdi
    r8 = t71;

    // 0x180f09c03: sub rax, rcx
    rax = t72;

    // 0x180f09c06: sub rax, r10
    rax = v7169;

    // 0x180f09c09: add r10, rdx
    r10 = v7088;

    // 0x180f09c0c: add r10, rcx
    r10 = t73;

    // 0x180f09c0f: or r11, r13
    r11 = v6964;

    // 0x180f09c12: mov rcx, r8
    rcx = v7161;

    // 0x180f09c15: imul rcx, r11
    rcx = v7208;

    // 0x180f09c1d: sub rax, rcx
    rax = t74;

    // 0x180f09c20: sub rax, rdi
    rax = t75;

    // 0x180f09c23: add r10, rdi
    r10 = t76;

    // 0x180f09c26: add r10, rcx
    r10 = t77;

    // 0x180f09c29: imul rax, rbx
    rax = t78;

    // 0x180f09c2d: add r10, rax
    r10 = t79;

    // 0x180f09c30: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v4103;

    // 0x180f09c37: mov rcx, rsi
    rcx = v7269;

    // 0x180f09c3a: xor rcx, qword ptr [rbp - 0xb0]
    rcx = t80;

    // 0x180f09c45: mov rdi, qword ptr [rbp - 0x90]
    rdi = v3972;

    // 0x180f09c4c: sub rcx, rdi
    rcx = t81;

    // 0x180f09c4f: mov rdx, r9
    rdx = v7105;

    // 0x180f09c52: imul rdx, rcx
    rdx = v7293;

    // 0x180f09c56: lea rax, [rdi + rdx]
    rax = t82;

    // 0x180f09c5a: mov r12, qword ptr [rbp - 0x120]
    r12 = v4024;

    // 0x180f09c61: sub r12, rax
    r12 = t83;

    // 0x180f09c6e: mov r13, qword ptr [rbp - 0x50]
    r13 = v2794;

    // 0x180f09c75: sub r9, rax
    r9 = t84;

    // 0x180f09c78: mov r8, r14
    r8 = v6849;

    // 0x180f09c7f: sub r9, r8
    r9 = v7330;

    // 0x180f09c8c: add rax, r9
    rax = t85;

    // 0x180f09c8f: mov r14, qword ptr [rbp - 0x10]
    r14 = v5748;

    // 0x180f09c93: imul rax, r14
    rax = v7354;

    // 0x180f09c97: sub r12, r8
    r12 = v7311;

    // 0x180f09c9a: sub r12, rax
    r12 = t86;

    // 0x180f09c9d: sub rcx, rdx
    rcx = t87;

    // 0x180f09ca0: sub rcx, r8
    rcx = v7384;

    // 0x180f09ca3: add r8, rdi
    r8 = v7291;

    // 0x180f09ca6: add r8, rdx
    r8 = t88;

    // 0x180f09ca9: mov rdx, r12
    rdx = v7376;

    // 0x180f09cac: imul rdx, r11
    rdx = v7416;

    // 0x180f09cb0: sub rcx, rdx
    rcx = t89;

    // 0x180f09cb3: sub rcx, rax
    rcx = t90;

    // 0x180f09cb6: add r8, rax
    r8 = t91;

    // 0x180f09cb9: add r8, rdx
    r8 = t92;

    // 0x180f09cbc: imul rcx, rbx
    rcx = t93;

    // 0x180f09cc0: mov r11, rbx
    r11 = v6945;

    // 0x180f09cc3: add r8, rcx
    r8 = t94;

    // 0x180f09ce0: xor rcx, rsi
    rcx = t95;

    // 0x180f09ce3: mov rax, qword ptr [rbp - 0x128]
    rax = v4064;

    // 0x180f09cea: sub rcx, rax
    rcx = t96;

    // 0x180f09cf2: mov rdx, qword ptr [rbp - 0x48]
    rdx = v2865;

    // 0x180f09cf6: mov r13, rdx
    r13 = v7508;

    // 0x180f09cf9: sub r13, rax
    r13 = t97;

    // 0x180f09cfc: sub r13, rcx
    r13 = v7512;

    // 0x180f09cff: imul r13, r14
    r13 = v7520;

    // 0x180f09d03: add r13, rcx
    r13 = v7528;

    // 0x180f09d06: add rax, r13
    rax = t98;

    // 0x180f09d09: neg r13
    r13 = t99;

    // 0x180f09d0c: imul r13, qword ptr [rbp - 0x28]
    r13 = t100;

    // 0x180f09d11: add r13, rax
    r13 = t101;

    // 0x180f09d1e: mov rdi, rdx
    rdi = v7508;

    // 0x180f09d21: xor rdi, r9
    rdi = v7568;

    // 0x180f09d28: mov rcx, rdi
    rcx = v7579;

    // 0x180f09d2f: mov rsi, rdi
    rsi = v7579;

    // 0x180f09d43: mov rbx, rdx
    rbx = v7508;

    // 0x180f09d46: xor rdx, r12
    rdx = v7608;

    // 0x180f09d4d: mov rcx, rdx
    rcx = v7619;

    // 0x180f09d54: mov rax, rdx
    rax = v7619;

    // 0x180f09d8a: mov rdx, rbx
    rdx = v7610;

    // 0x180f09d8d: mov rcx, qword ptr [rbp - 0x98]
    rcx = v4077;

    // 0x180f09d94: sub rdx, rcx
    rdx = t102;

    // 0x180f09d97: imul rdx, r14
    rdx = v7696;

    // 0x180f09d9b: add rcx, rdx
    rcx = t103;

    // 0x180f09d9e: sub rax, rcx
    rax = t104;

    // 0x180f09da1: mov rsi, rcx
    rsi = v7708;

    // 0x180f09dae: add rcx, rax
    rcx = t105;

    // 0x180f09db1: imul rcx, qword ptr [rbp - 0x20]
    rcx = v7728;

    // 0x180f09db6: add rsi, rcx
    rsi = t106;

    // 0x180f09db9: add rcx, rdx
    rcx = t107;

    // 0x180f09dbc: mov rax, qword ptr [rbp - 8]
    rax = v6160;

    // 0x180f09dc4: or rax, r11
    rax = v7458;

    // 0x180f09dc7: neg rcx
    rcx = t108;

    // 0x180f09dca: imul rcx, rax
    rcx = t109;

    // 0x180f09dce: add rcx, rsi
    rcx = t110;

    // 0x180f09ddb: mov rdx, qword ptr [rbp - 0x50]
    rdx = v2794;

    // 0x180f09de2: mov rdi, qword ptr [rbp - 0xb0]
    rdi = v4090;

    // 0x180f09e04: mov r9, qword ptr [rbp - 0xc0]
    r9 = v2822;

    // 0x180f09e0b: or rdi, r9
    rdi = v7845;

    // 0x180f09e0e: or rdi, r11
    rdi = v7458;

    // 0x180f09e11: or rdi, qword ptr [rbp - 0x70]
    rdi = t111;

    // 0x180f09e15: imul rdi, rsi
    rdi = t112;

    // 0x180f09e26: add r11, rdi
    r11 = t113;

    // 0x180f09e29: mov rsi, qword ptr [rbp - 0x100]
    rsi = v5525;

    // 0x180f09e37: mov rbx, qword ptr [rbp - 0x78]
    rbx = v7273;

    // 0x180f09e3b: mov r14, qword ptr [rbp - 0xa0]
    r14 = v4103;

    // 0x180f09e42: sub rbx, r14
    rbx = t114;

    // 0x180f09e45: mov rdi, r9
    rdi = v7845;

    // 0x180f09e54: mov rsi, qword ptr [rbp - 0x140]
    rsi = v3251;

    // 0x180f09e5b: or rsi, qword ptr [rbp - 0x148]
    rsi = v3173;

    // 0x180f09e66: mov r9, qword ptr [rbp - 0xe0]
    r9 = v6136;

    // 0x180f09e7e: mov r12, qword ptr [rbp - 0x130]
    r12 = v2673;

    // 0x180f09e85: mov r9, qword ptr [rbp - 0x38]
    r9 = v6778;

    // 0x180f09eb7: setne cl
    rcx = t115;

    // 0x180f09eba: or cl, dil
    rcx = t115;

    // 0x180f09ed6: mov r10, qword ptr [rbp - 0x80]
    r10 = v7458;

    // 0x180f09eda: or rax, r10
    rax = v8101;

    // 0x180f09edd: imul rax, rbx
    rax = t116;

    // 0x180f09ee1: add rax, r14
    rax = t117;

    // 0x180f09eec: mov rax, qword ptr [rbp - 0x48]
    rax = v2865;

    // 0x180f09ef0: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v4436;

    // 0x180f09ef7: sub rax, rcx
    rax = v8133;

    // 0x180f09efa: mov rdx, qword ptr [rbp - 0x28]
    rdx = v6975;

    // 0x180f09efe: mov rdi, qword ptr [rbp - 0x10]
    rdi = v5748;

    // 0x180f09f02: or rdx, rdi
    rdx = t118;

    // 0x180f09f09: add rdx, rcx
    rdx = v8135;

    // 0x180f09f14: mov rdx, qword ptr [rbp - 0x110]
    rdx = v5627;

    // 0x180f09f1b: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v5726;

    // 0x180f09f32: mov r8, qword ptr [rbp - 0x20]
    r8 = v6021;

    // 0x180f09f36: imul rax, r8
    rax = v8193;

    // 0x180f09f3a: mov rcx, qword ptr [rbp - 0x58]
    rcx = v6231;

    // 0x180f09f44: mov rsi, rcx
    rsi = v8217;

    // 0x180f09f6b: mov r9, qword ptr [rbp - 8]
    r9 = v6160;

    // 0x180f09f73: add rax, rcx
    rax = v8255;

    // 0x180f09f88: mov rax, qword ptr [rbp - 0x40]
    rax = v5418;

    // 0x180f09f8c: imul rcx, rax
    rcx = v8288;

    // 0x180f09fa1: imul rdx, rax
    rdx = v8304;

    // 0x180f09fbd: sub rdx, rax
    rdx = v8306;

    // 0x180f09fcd: imul rsi, rdi
    rsi = v8342;

    // 0x180f09fe1: imul rdi, r8
    rdi = v8364;

    // 0x180f09ff9: sub rdx, r8
    rdx = v8376;

    // 0x180f0a009: imul r9, r10
    r9 = t119;

    // 0x180f0a00d: add rax, rcx
    rax = v8296;

    // 0x180f0a016: add rax, r8
    rax = v8436;

    // 0x180f0a019: add rax, r9
    rax = t120;

    // 0x180f0a026: add rcx, rax
    rcx = t121;

    // 0x180f0a029: add rcx, qword ptr [rbp - 0x38]
    rcx = t122;

    // 0x180f0a034: pop rbp
    rbp = v2057;

    // 0x1803bc935: mov rsp, r12
    rsp = v7970;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v7005;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v7261;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v7460;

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
    r9 = v7560;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v7788;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v7882;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v8114;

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
    rax = v8160;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x180185c29: mov r15, rdx
    r15 = v8520;

    // 0x180185c2c: mov r8, rcx
    r8 = v8518;

    // 0x180185c2f: movabs r10, 0xf384325fc887ed70
    r10 = 0xf384325fc887ed70;

    // 0x180185c75: mov rax, r15
    rax = v8686;

    // 0x180185c78: imul rax, rdx
    rax = t123;

    // 0x180185c7c: mov rbp, rax
    rbp = v8706;

    // 0x180185c7f: shr rbp, 0x20
    rbp = t124;

    // 0x180185c83: mov rcx, rax
    rcx = v8706;

    // 0x180185c86: shr rcx, 0x3c
    rcx = t125;

    // 0x180185c8a: shr rbp, cl
    rbp = t126;

    // 0x180185ca1: xor rbp, rax
    rbp = t127;

    // 0x180185cae: imul rbp, rdx
    rbp = t128;

    // 0x180185cb2: xor rbp, r15
    rbp = t129;

    // 0x180185e2a: imul rax, rbp
    rax = t130;

    // 0x180185e2e: xor r14, r15
    r14 = t131;

    // 0x180185e31: xor r14, rax
    r14 = t132;

    // 0x180185e34: imul rsi, rbp
    rsi = t133;

    // 0x180185e38: xor rbx, r15
    rbx = t134;

    // 0x180185e3b: xor rbx, rsi
    rbx = t135;

    // 0x180185e3e: imul rdi, rbp
    rdi = t136;

    // 0x180185e42: xor rdi, r10
    rdi = t137;

    // 0x180185e45: imul r12, rbp
    r12 = t138;

    // 0x180185e50: neg r12
    r12 = t139;

    // 0x180185e53: mov r15, qword ptr [rax + r12]
    r15 = 0x0;

    // 0x180185e61: imul rax, rbp
    rax = t140;

    // 0x180185e6c: neg rax
    rax = t141;

    // 0x180185e6f: mov rcx, qword ptr [rcx + rax]
    rcx = 0x0;

    // 0x180185e7d: imul rax, rbp
    rax = t142;

    // 0x180185e88: neg rax
    rax = t143;

    // 0x180185e8b: mov r12, qword ptr [rdx + rax]
    r12 = 0x0;

    // 0x180185e8f: imul r13, rbp
    r13 = t144;

    // 0x180185e9a: neg r13
    r13 = t145;

    // 0x180185e9d: mov rdx, qword ptr [rax + r13]
    rdx = 0x0;

    // 0x180185ea1: imul r9, rbp
    r9 = t146;

    // 0x180185eac: sub rax, r9
    rax = t147;

    // 0x180185eaf: mov r8, r14
    r8 = v8789;

    // 0x180185eb2: call rax
    rsp = 0x7fff001fef68;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t148;
    *(uint8_t*)0x7fff001fee4e = t149;
    *(uint8_t*)0x7fff001fee4d = t150;
    *(uint8_t*)0x7fff001fee4c = t151;
    *(uint8_t*)0x7fff001fee4b = t152;
    *(uint8_t*)0x7fff001fee4a = t153;
    *(uint8_t*)0x7fff001fee49 = t154;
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
    *(uint8_t*)0x7fff001fee7f = t155;
    *(uint8_t*)0x7fff001fee7e = t156;
    *(uint8_t*)0x7fff001fee7d = t157;
    *(uint8_t*)0x7fff001fee7c = t158;
    *(uint8_t*)0x7fff001fee7b = t159;
    *(uint8_t*)0x7fff001fee7a = t160;
    *(uint8_t*)0x7fff001fee79 = t161;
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
    *(uint8_t*)0x7fff001fee27 = t162;
    *(uint8_t*)0x7fff001fee26 = t163;
    *(uint8_t*)0x7fff001fee25 = t164;
    *(uint8_t*)0x7fff001fee24 = t165;
    *(uint8_t*)0x7fff001fee23 = t166;
    *(uint8_t*)0x7fff001fee22 = t167;
    *(uint8_t*)0x7fff001fee21 = t168;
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
    *(uint8_t*)0x7fff001feebf = t169;
    *(uint8_t*)0x7fff001feebe = t170;
    *(uint8_t*)0x7fff001feebd = t171;
    *(uint8_t*)0x7fff001feebc = t172;
    *(uint8_t*)0x7fff001feebb = t173;
    *(uint8_t*)0x7fff001feeba = t174;
    *(uint8_t*)0x7fff001feeb9 = t175;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t176;
    *(uint8_t*)0x7fff001feec6 = t177;
    *(uint8_t*)0x7fff001feec5 = t178;
    *(uint8_t*)0x7fff001feec4 = t179;
    *(uint8_t*)0x7fff001feec3 = t180;
    *(uint8_t*)0x7fff001feec2 = t181;
    *(uint8_t*)0x7fff001feec1 = t182;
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
    *(uint8_t*)0x7fff001feee7 = t183;
    *(uint8_t*)0x7fff001feee6 = t184;
    *(uint8_t*)0x7fff001feee5 = t185;
    *(uint8_t*)0x7fff001feee4 = t186;
    *(uint8_t*)0x7fff001feee3 = t187;
    *(uint8_t*)0x7fff001feee2 = t188;
    *(uint8_t*)0x7fff001feee1 = t189;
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
    *(uint8_t*)0x7fff001feeff = t190;
    *(uint8_t*)0x7fff001feefe = t191;
    *(uint8_t*)0x7fff001feefd = t192;
    *(uint8_t*)0x7fff001feefc = t193;
    *(uint8_t*)0x7fff001feefb = t194;
    *(uint8_t*)0x7fff001feefa = t195;
    *(uint8_t*)0x7fff001feef9 = t196;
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
    *(uint8_t*)0x7fff001fef0f = t197;
    *(uint8_t*)0x7fff001fef0e = t198;
    *(uint8_t*)0x7fff001fef0d = t199;
    *(uint8_t*)0x7fff001fef0c = t200;
    *(uint8_t*)0x7fff001fef0b = t201;
    *(uint8_t*)0x7fff001fef0a = t202;
    *(uint8_t*)0x7fff001fef09 = t203;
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
    *(uint8_t*)0x7fff001fef37 = t204;
    *(uint8_t*)0x7fff001fef36 = t205;
    *(uint8_t*)0x7fff001fef35 = t206;
    *(uint8_t*)0x7fff001fef34 = t207;
    *(uint8_t*)0x7fff001fef33 = t208;
    *(uint8_t*)0x7fff001fef32 = t209;
    *(uint8_t*)0x7fff001fef31 = t210;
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
    *(uint8_t*)0x7fff001fef67 = t211;
    *(uint8_t*)0x7fff001fef66 = t212;
    *(uint8_t*)0x7fff001fef65 = t213;
    *(uint8_t*)0x7fff001fef64 = t214;
    *(uint8_t*)0x7fff001fef63 = t215;
    *(uint8_t*)0x7fff001fef62 = t216;
    *(uint8_t*)0x7fff001fef61 = t217;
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
    *(uint128_t*)0x7fff001fef68 = 0x0;

    // 0x180390200: mov qword ptr [rsp + 0x140], r13
    *(uint8_t*)0x7fff001fef7f = t218;
    *(uint8_t*)0x7fff001fef7e = t219;
    *(uint8_t*)0x7fff001fef7d = t220;
    *(uint8_t*)0x7fff001fef7c = t221;
    *(uint8_t*)0x7fff001fef7b = t222;
    *(uint8_t*)0x7fff001fef7a = t223;
    *(uint8_t*)0x7fff001fef79 = t224;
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
    *(uint8_t*)0x7fff001fefbf = t225;
    *(uint8_t*)0x7fff001fefbe = t226;
    *(uint8_t*)0x7fff001fefbd = t227;
    *(uint8_t*)0x7fff001fefbc = t228;
    *(uint8_t*)0x7fff001fefbb = t229;
    *(uint8_t*)0x7fff001fefba = t230;
    *(uint8_t*)0x7fff001fefb9 = t231;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803dc46f: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x181193d02: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x181193d13: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x180f08e2f: push rbp
    *(uint8_t*)0x7fff001fee37 = t225;
    *(uint8_t*)0x7fff001fee36 = t226;
    *(uint8_t*)0x7fff001fee35 = t227;
    *(uint8_t*)0x7fff001fee34 = t228;
    *(uint8_t*)0x7fff001fee33 = t229;
    *(uint8_t*)0x7fff001fee32 = t230;
    *(uint8_t*)0x7fff001fee31 = t231;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180f08e63: cmp r15, rax
    *(bytes<0>*)<sym> = 0xc1915d465bd5fbb7;

    // 0x180f08e69: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v2822;

    // 0x180f08e7c: cmp r15, rax
    *(bytes<0>*)<sym> = 0xc1915d465bd5fbb8;

    // 0x180f08e82: mov qword ptr [rbp - 8], rcx
    *(uint64_t*)0x7fff001fee28 = v2852;

    // 0x180f08eda: mov qword ptr [rbp - 0x18], r9
    *(uint64_t*)0x7fff001fee18 = v2949;

    // 0x180f08f24: mov qword ptr [rbp - 0x48], rdi
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v2865;

    // 0x180f08f64: mov qword ptr [rbp - 0x10], rbx
    *(uint64_t*)0x7fff001fee20 = v3026;

    // 0x180f08f91: mov qword ptr [rbp - 0x148], rdx
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v3173;

    // 0x180f08fd5: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v3251;

    // 0x180f08ffd: cmp r15, rsi
    *(bytes<0>*)<sym> = 0x495ab218acb853f2;

    // 0x180f09003: mov qword ptr [rbp - 0x80], rdx
    *(uint64_t*)0x7fff001fedb0 = v3305;

    // 0x180f09026: mov qword ptr [rbp - 0x40], rdi
    *(uint64_t*)0x7fff001fedf0 = v3365;

    // 0x180f09081: mov qword ptr [rbp - 0x20], r10
    *(uint64_t*)0x7fff001fee10 = v3286;

    // 0x180f0908e: mov qword ptr [rbp - 0x28], r13
    *(uint64_t*)0x7fff001fee08 = v2792;

    // 0x180f0909c: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v3536;

    // 0x180f090d4: mov qword ptr [rbp - 0x38], rdx
    *(uint64_t*)0x7fff001fedf8 = v3622;

    // 0x180f091bb: mov qword ptr [rbp - 0x50], r15
    *(uint8_t*)0x7fff001fede7 = 0xf3;
    *(uint8_t*)0x7fff001fede6 = 0x49;
    *(uint8_t*)0x7fff001fede5 = 0x4b;
    *(uint8_t*)0x7fff001fede4 = 0x50;
    *(uint8_t*)0x7fff001fede3 = 0xf6;
    *(uint8_t*)0x7fff001fede2 = 0x30;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v2794;

    // 0x180f091df: mov dword ptr [rbp - 0x58], ecx
    *(uint32_t*)0x7fff001fedd8 = 0x60de5340;

    // 0x180f091e9: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = 0x9b;
    *(uint8_t*)0x7fff001fed7e = 0x5b;
    *(uint8_t*)0x7fff001fed7d = 0x85;
    *(uint8_t*)0x7fff001fed7c = 0xe1;
    *(uint8_t*)0x7fff001fed7b = 0xfc;
    *(uint8_t*)0x7fff001fed7a = 0x30;
    *(uint8_t*)0x7fff001fed79 = 0x7b;
    *(uint64_t*)0x7fff001fed78 = v3959;

    // 0x180f091f5: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t232;
    *(uint8_t*)0x7fff001feda6 = t233;
    *(uint8_t*)0x7fff001feda5 = t234;
    *(uint8_t*)0x7fff001feda4 = t235;
    *(uint8_t*)0x7fff001feda3 = t236;
    *(uint8_t*)0x7fff001feda2 = t237;
    *(uint8_t*)0x7fff001feda1 = t238;
    *(uint64_t*)0x7fff001feda0 = v3972;

    // 0x180f09201: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = t239;
    *(uint8_t*)0x7fff001fed1e = t240;
    *(uint8_t*)0x7fff001fed1d = t241;
    *(uint8_t*)0x7fff001fed1c = t242;
    *(uint8_t*)0x7fff001fed1b = t243;
    *(uint8_t*)0x7fff001fed1a = t244;
    *(uint8_t*)0x7fff001fed19 = t245;
    *(uint64_t*)0x7fff001fed18 = v3985;

    // 0x180f0920d: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x1;
    *(uint8_t*)0x7fff001fecfb = 0x7f;
    *(uint8_t*)0x7fff001fecfa = 0xff;
    *(uint8_t*)0x7fff001fecf9 = 0xb6;
    *(uint64_t*)0x7fff001fecf8 = v3998;

    // 0x180f09219: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t246;
    *(uint8_t*)0x7fff001fedc6 = t247;
    *(uint8_t*)0x7fff001fedc5 = t248;
    *(uint8_t*)0x7fff001fedc4 = t249;
    *(uint8_t*)0x7fff001fedc3 = t250;
    *(uint8_t*)0x7fff001fedc2 = t251;
    *(uint8_t*)0x7fff001fedc1 = t252;
    *(uint64_t*)0x7fff001fedc0 = v4011;

    // 0x180f09225: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = t253;
    *(uint8_t*)0x7fff001fed16 = t254;
    *(uint8_t*)0x7fff001fed15 = t255;
    *(uint8_t*)0x7fff001fed14 = t256;
    *(uint8_t*)0x7fff001fed13 = t257;
    *(uint8_t*)0x7fff001fed12 = t258;
    *(uint8_t*)0x7fff001fed11 = t259;
    *(uint64_t*)0x7fff001fed10 = v4024;

    // 0x180f0922c: mov eax, dword ptr [r12 + 0xa0]
    *(bytes<0>*)<sym> = t260;

    // 0x180f09234: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t261;
    *(uint8_t*)0x7fff001fedbe = t262;
    *(uint8_t*)0x7fff001fedbd = t263;
    *(uint8_t*)0x7fff001fedbc = t264;
    *(uint8_t*)0x7fff001fedbb = t187;
    *(uint8_t*)0x7fff001fedba = t188;
    *(uint8_t*)0x7fff001fedb9 = t189;
    *(uint64_t*)0x7fff001fedb8 = v4038;

    // 0x180f09240: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t265;
    *(uint8_t*)0x7fff001fedce = t266;
    *(uint8_t*)0x7fff001fedcd = t267;
    *(uint8_t*)0x7fff001fedcc = t268;
    *(uint8_t*)0x7fff001fedcb = t269;
    *(uint8_t*)0x7fff001fedca = t270;
    *(uint8_t*)0x7fff001fedc9 = t271;
    *(uint64_t*)0x7fff001fedc8 = v4051;

    // 0x180f0924c: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = t272;
    *(uint8_t*)0x7fff001fed0e = t273;
    *(uint8_t*)0x7fff001fed0d = t274;
    *(uint8_t*)0x7fff001fed0c = t275;
    *(uint8_t*)0x7fff001fed0b = t276;
    *(uint8_t*)0x7fff001fed0a = t277;
    *(uint8_t*)0x7fff001fed09 = t278;
    *(uint64_t*)0x7fff001fed08 = v4064;

    // 0x180f0925b: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = t279;
    *(uint8_t*)0x7fff001fed9e = t280;
    *(uint8_t*)0x7fff001fed9d = t281;
    *(uint8_t*)0x7fff001fed9c = t282;
    *(uint8_t*)0x7fff001fed9b = t283;
    *(uint8_t*)0x7fff001fed9a = t284;
    *(uint8_t*)0x7fff001fed99 = t285;
    *(uint64_t*)0x7fff001fed98 = v4077;

    // 0x180f0926a: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x60;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x4;
    *(uint64_t*)0x7fff001fed80 = v4090;

    // 0x180f09279: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = t286;
    *(uint8_t*)0x7fff001fed96 = t287;
    *(uint8_t*)0x7fff001fed95 = t288;
    *(uint8_t*)0x7fff001fed94 = t289;
    *(uint8_t*)0x7fff001fed93 = t290;
    *(uint8_t*)0x7fff001fed92 = t291;
    *(uint8_t*)0x7fff001fed91 = t292;
    *(uint64_t*)0x7fff001fed90 = v4103;

    // 0x180f09288: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t293;
    *(uint8_t*)0x7fff001fedd6 = t294;
    *(uint8_t*)0x7fff001fedd5 = t295;
    *(uint8_t*)0x7fff001fedd4 = t296;
    *(uint8_t*)0x7fff001fedd3 = t297;
    *(uint8_t*)0x7fff001fedd2 = t298;
    *(uint8_t*)0x7fff001fedd1 = t299;
    *(uint64_t*)0x7fff001fedd0 = v4116;

    // 0x180f092e2: mov qword ptr [rbp - 0x130], r12
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x7f;
    *(uint8_t*)0x7fff001fed04 = 0xff;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x1f;
    *(uint8_t*)0x7fff001fed01 = 0xee;
    *(uint64_t*)0x7fff001fed00 = v2673;

    // 0x180f093c9: mov qword ptr [rbp - 0xa8], r15
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v4436;

    // 0x180f093d3: cmp r10w, dx
    *(bytes<0>*)<sym> = 0x5;

    // 0x180f093e2: test r12d, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180f093f2: cmp r14w, r12w
    *(bytes<0>*)<sym> = 0x0;

    // 0x180f09421: cmp r11b, cl
    *(bytes<0>*)<sym> = 0xff;

    // 0x180f09427: cmp cl, dl
    *(bytes<0>*)<sym> = 0x1;

    // 0x180f094dc: cmp r10, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x180f094e2: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v4941;

    // 0x180f09527: cmp r10, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x180f0952d: mov qword ptr [rbp - 0xd8], rdx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v5038;

    // 0x180f0956e: mov qword ptr [rcx + r15], r12
    *(uint8_t*)0x7fff001fecdf = t300;
    *(uint8_t*)0x7fff001fecde = t301;
    *(uint8_t*)0x7fff001fecdd = t302;
    *(uint8_t*)0x7fff001fecdc = t303;
    *(uint8_t*)0x7fff001fecdb = t304;
    *(uint8_t*)0x7fff001fecda = t305;
    *(uint8_t*)0x7fff001fecd9 = t306;
    *(uint64_t*)0x7fff001fecd8 = v5097;

    // 0x180f09575: mov dword ptr [rbp - 0x68], r10d
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint32_t*)0x7fff001fedc8 = 0x1;

    // 0x180f09592: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x180f09599: mov qword ptr [rbp - 0xd0], r8
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v5166;

    // 0x180f095a6: mov dword ptr [rbp - 0x84], ecx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x1;
    *(uint32_t*)0x7fff001fedac = 0x1;

    // 0x180f095e3: mov qword ptr [rcx + rsi], r15
    *(uint8_t*)0x7fff001fecdf = t307;
    *(uint8_t*)0x7fff001fecde = t308;
    *(uint8_t*)0x7fff001fecdd = t309;
    *(uint8_t*)0x7fff001fecdc = t310;
    *(uint8_t*)0x7fff001fecdb = t311;
    *(uint8_t*)0x7fff001fecda = t312;
    *(uint8_t*)0x7fff001fecd9 = t313;
    *(uint64_t*)0x7fff001fecd8 = v5234;

    // 0x180f0962d: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = 0xec;
    *(uint8_t*)0x7fff001fed2e = 0x4f;
    *(uint8_t*)0x7fff001fed2d = 0xb4;
    *(uint8_t*)0x7fff001fed2c = 0x97;
    *(uint8_t*)0x7fff001fed2b = 0x66;
    *(uint8_t*)0x7fff001fed2a = 0xb6;
    *(uint8_t*)0x7fff001fed29 = 0xae;
    *(uint64_t*)0x7fff001fed28 = v5318;

    // 0x180f09670: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0x15;
    *(uint8_t*)0x7fff001fedd6 = 0xe6;
    *(uint8_t*)0x7fff001fedd5 = 0x85;
    *(uint8_t*)0x7fff001fedd4 = 0x15;
    *(uint8_t*)0x7fff001fedd3 = 0x65;
    *(uint8_t*)0x7fff001fedd2 = 0x71;
    *(uint8_t*)0x7fff001fedd1 = 0xa6;
    *(uint64_t*)0x7fff001fedd0 = v5398;

    // 0x180f0967a: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v5418;

    // 0x180f096cc: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = 0x25;
    *(uint8_t*)0x7fff001fed36 = 0x62;
    *(uint8_t*)0x7fff001fed35 = 0x44;
    *(uint8_t*)0x7fff001fed34 = 0xe;
    *(uint8_t*)0x7fff001fed33 = 0x96;
    *(uint8_t*)0x7fff001fed32 = 0x3d;
    *(uint8_t*)0x7fff001fed31 = 0x26;
    *(uint64_t*)0x7fff001fed30 = v5525;

    // 0x180f09713: mov qword ptr [rbp - 0x30], r10
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v5598;

    // 0x180f09721: mov qword ptr [rbp - 0x110], r14
    *(uint8_t*)0x7fff001fed27 = 0x97;
    *(uint8_t*)0x7fff001fed26 = 0x46;
    *(uint8_t*)0x7fff001fed25 = 0xb7;
    *(uint8_t*)0x7fff001fed24 = 0xd8;
    *(uint8_t*)0x7fff001fed23 = 0x69;
    *(uint8_t*)0x7fff001fed22 = 0xa6;
    *(uint8_t*)0x7fff001fed21 = 0x9a;
    *(uint64_t*)0x7fff001fed20 = v5627;

    // 0x180f09768: mov qword ptr [rbp - 0xf8], rdx
    *(uint8_t*)0x7fff001fed3f = 0x9c;
    *(uint8_t*)0x7fff001fed3e = 0x68;
    *(uint8_t*)0x7fff001fed3d = 0xe7;
    *(uint8_t*)0x7fff001fed3c = 0xa3;
    *(uint8_t*)0x7fff001fed3b = 0x4d;
    *(uint8_t*)0x7fff001fed3a = 0x1;
    *(uint8_t*)0x7fff001fed39 = 0xd5;
    *(uint64_t*)0x7fff001fed38 = v5726;

    // 0x180f0977a: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5748;

    // 0x180f09838: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = 0xd9;
    *(uint8_t*)0x7fff001fed4e = 0x7;
    *(uint8_t*)0x7fff001fed4d = 0x14;
    *(uint8_t*)0x7fff001fed4c = 0x84;
    *(uint8_t*)0x7fff001fed4b = 0x34;
    *(uint8_t*)0x7fff001fed4a = 0xa8;
    *(uint8_t*)0x7fff001fed49 = 0x9f;
    *(uint64_t*)0x7fff001fed48 = v5961;

    // 0x180f09856: mov qword ptr [rbp - 0xf0], rsi
    *(uint8_t*)0x7fff001fed47 = 0x41;
    *(uint8_t*)0x7fff001fed46 = 0x75;
    *(uint8_t*)0x7fff001fed45 = 0x49;
    *(uint8_t*)0x7fff001fed44 = 0x57;
    *(uint8_t*)0x7fff001fed43 = 0x7;
    *(uint8_t*)0x7fff001fed42 = 0xd;
    *(uint8_t*)0x7fff001fed41 = 0x99;
    *(uint64_t*)0x7fff001fed40 = v6001;

    // 0x180f09864: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v6021;

    // 0x180f098ac: mov dword ptr [rcx + rax], ebx
    *(uint8_t*)0x7fff001fecdb = 0x60;
    *(uint8_t*)0x7fff001fecda = 0xde;
    *(uint8_t*)0x7fff001fecd9 = 0x53;
    *(uint32_t*)0x7fff001fecd8 = 0x60de5340;

    // 0x180f098cc: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = 0x3f;
    *(uint8_t*)0x7fff001fed56 = 0xe4;
    *(uint8_t*)0x7fff001fed55 = 0x39;
    *(uint8_t*)0x7fff001fed54 = 0x3b;
    *(uint8_t*)0x7fff001fed53 = 0x15;
    *(uint8_t*)0x7fff001fed52 = 0x14;
    *(uint8_t*)0x7fff001fed51 = 0x75;
    *(uint64_t*)0x7fff001fed50 = v6136;

    // 0x180f098e4: mov qword ptr [rbp - 8], rsi
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v6160;

    // 0x180f09917: mov qword ptr [rbp - 0x58], r9
    *(uint8_t*)0x7fff001feddf = 0x37;
    *(uint8_t*)0x7fff001fedde = 0x9f;
    *(uint8_t*)0x7fff001feddd = 0xe1;
    *(uint8_t*)0x7fff001feddc = 0x54;
    *(uint8_t*)0x7fff001feddb = 0xee;
    *(uint8_t*)0x7fff001fedda = 0xc9;
    *(uint8_t*)0x7fff001fedd9 = 0xbe;
    *(uint64_t*)0x7fff001fedd8 = v6231;

    // 0x180f09924: mov qword ptr [rbp - 0xc8], rdi
    *(uint8_t*)0x7fff001fed6f = 0xee;
    *(uint8_t*)0x7fff001fed6e = 0x6e;
    *(uint8_t*)0x7fff001fed6d = 0xca;
    *(uint8_t*)0x7fff001fed6c = 0x24;
    *(uint8_t*)0x7fff001fed6b = 0x56;
    *(uint8_t*)0x7fff001fed6a = 0xcb;
    *(uint8_t*)0x7fff001fed69 = 0x26;
    *(uint64_t*)0x7fff001fed68 = v6039;

    // 0x180f09a83: and ebx, r8d
    *(bytes<0>*)<sym> = t314;

    // 0x180f09ad4: mov qword ptr [rbp - 0x38], r14
    *(uint8_t*)0x7fff001fedff = t315;
    *(uint8_t*)0x7fff001fedfe = t316;
    *(uint8_t*)0x7fff001fedfd = t317;
    *(uint8_t*)0x7fff001fedfc = t318;
    *(uint8_t*)0x7fff001fedfb = t319;
    *(uint8_t*)0x7fff001fedfa = t320;
    *(uint8_t*)0x7fff001fedf9 = t321;
    *(uint64_t*)0x7fff001fedf8 = v6778;

    // 0x180f09b2b: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v6860;

    // 0x180f09b82: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = t322;
    *(uint8_t*)0x7fff001fee0e = t323;
    *(uint8_t*)0x7fff001fee0d = t324;
    *(uint8_t*)0x7fff001fee0c = t325;
    *(uint8_t*)0x7fff001fee0b = t326;
    *(uint8_t*)0x7fff001fee0a = t327;
    *(uint8_t*)0x7fff001fee09 = t328;
    *(uint64_t*)0x7fff001fee08 = v6975;

    // 0x180f09bbc: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x180f09c19: mov qword ptr [rbp - 0x70], r11
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v7201;

    // 0x180f09c41: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = t329;
    *(uint8_t*)0x7fff001fedbe = t330;
    *(uint8_t*)0x7fff001fedbd = t331;
    *(uint8_t*)0x7fff001fedbc = t332;
    *(uint8_t*)0x7fff001fedbb = t333;
    *(uint8_t*)0x7fff001fedba = t334;
    *(uint8_t*)0x7fff001fedb9 = t335;
    *(uint64_t*)0x7fff001fedb8 = v7273;

    // 0x180f09dc0: mov qword ptr [rbp - 0x80], r11
    *(uint8_t*)0x7fff001fedb7 = t336;
    *(uint8_t*)0x7fff001fedb6 = t337;
    *(uint8_t*)0x7fff001fedb5 = t338;
    *(uint8_t*)0x7fff001fedb4 = t339;
    *(uint8_t*)0x7fff001fedb3 = t340;
    *(uint8_t*)0x7fff001fedb2 = t341;
    *(uint8_t*)0x7fff001fedb1 = t342;
    *(uint64_t*)0x7fff001fedb0 = v7458;

    // 0x180f09e89: mov qword ptr [r12], r9
    *(uint8_t*)0x7fff001fee47 = t343;
    *(uint8_t*)0x7fff001fee46 = t344;
    *(uint8_t*)0x7fff001fee45 = t345;
    *(uint8_t*)0x7fff001fee44 = t346;
    *(uint8_t*)0x7fff001fee43 = t347;
    *(uint8_t*)0x7fff001fee42 = t348;
    *(uint8_t*)0x7fff001fee41 = t349;
    *(uint64_t*)0x7fff001fee40 = v7972;

    // 0x180f09e8d: mov qword ptr [r12 + 0x38], r15
    *(uint8_t*)0x7fff001fee7f = t350;
    *(uint8_t*)0x7fff001fee7e = t351;
    *(uint8_t*)0x7fff001fee7d = t352;
    *(uint8_t*)0x7fff001fee7c = t353;
    *(uint8_t*)0x7fff001fee7b = t354;
    *(uint8_t*)0x7fff001fee7a = t355;
    *(uint8_t*)0x7fff001fee79 = t356;
    *(uint64_t*)0x7fff001fee78 = v7005;

    // 0x180f09e92: mov qword ptr [r12 + 0x78], r10
    *(uint8_t*)0x7fff001feebf = t357;
    *(uint8_t*)0x7fff001feebe = t358;
    *(uint8_t*)0x7fff001feebd = t359;
    *(uint8_t*)0x7fff001feebc = t360;
    *(uint8_t*)0x7fff001feebb = t361;
    *(uint8_t*)0x7fff001feeba = t362;
    *(uint8_t*)0x7fff001feeb9 = t363;
    *(uint64_t*)0x7fff001feeb8 = v7261;

    // 0x180f09e97: mov qword ptr [r12 + 0x80], r8
    *(uint8_t*)0x7fff001feec7 = t364;
    *(uint8_t*)0x7fff001feec6 = t365;
    *(uint8_t*)0x7fff001feec5 = t366;
    *(uint8_t*)0x7fff001feec4 = t367;
    *(uint8_t*)0x7fff001feec3 = t368;
    *(uint8_t*)0x7fff001feec2 = t369;
    *(uint8_t*)0x7fff001feec1 = t370;
    *(uint64_t*)0x7fff001feec0 = v7460;

    // 0x180f09e9f: mov qword ptr [r12 + 0xc8], r13
    *(uint8_t*)0x7fff001fef0f = t371;
    *(uint8_t*)0x7fff001fef0e = t372;
    *(uint8_t*)0x7fff001fef0d = t373;
    *(uint8_t*)0x7fff001fef0c = t374;
    *(uint8_t*)0x7fff001fef0b = t375;
    *(uint8_t*)0x7fff001fef0a = t376;
    *(uint8_t*)0x7fff001fef09 = t377;
    *(uint64_t*)0x7fff001fef08 = v7560;

    // 0x180f09ea7: mov qword ptr [r12 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = t378;
    *(uint8_t*)0x7fff001fef36 = t379;
    *(uint8_t*)0x7fff001fef35 = t380;
    *(uint8_t*)0x7fff001fef34 = t381;
    *(uint8_t*)0x7fff001fef33 = t382;
    *(uint8_t*)0x7fff001fef32 = t383;
    *(uint8_t*)0x7fff001fef31 = t384;
    *(uint64_t*)0x7fff001fef30 = v7788;

    // 0x180f09eaf: mov qword ptr [r12 + 0xf8], r11
    *(uint8_t*)0x7fff001fef3f = t385;
    *(uint8_t*)0x7fff001fef3e = t386;
    *(uint8_t*)0x7fff001fef3d = t387;
    *(uint8_t*)0x7fff001fef3c = t388;
    *(uint8_t*)0x7fff001fef3b = t389;
    *(uint8_t*)0x7fff001fef3a = t390;
    *(uint8_t*)0x7fff001fef39 = t391;
    *(uint64_t*)0x7fff001fef38 = v7882;

    // 0x180f09ee4: mov qword ptr [r12 + 0x120], rax
    *(uint8_t*)0x7fff001fef67 = t392;
    *(uint8_t*)0x7fff001fef66 = t393;
    *(uint8_t*)0x7fff001fef65 = t394;
    *(uint8_t*)0x7fff001fef64 = t395;
    *(uint8_t*)0x7fff001fef63 = t396;
    *(uint8_t*)0x7fff001fef62 = t397;
    *(uint8_t*)0x7fff001fef61 = t398;
    *(uint64_t*)0x7fff001fef60 = v8114;

    // 0x180f09f0c: mov qword ptr [r12 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v8160;

    // 0x180f09f76: mov qword ptr [r12 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v8269;

    // 0x1803bc938: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3b;
    *(uint8_t*)0x7fff001fee39 = 0xc9;
    *(uint64_t*)0x7fff001fee38 = 0x1803bc93d;

    // 0x1803bc945: call 0x180185c19
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3b;
    *(uint8_t*)0x7fff001feff9 = 0xc9;
    *(uint64_t*)0x7fff001feff8 = 0x1803bc94a;

    // 0x180185c19: push r15
    *(uint8_t*)0x7fff001feff7 = t399;
    *(uint8_t*)0x7fff001feff6 = t400;
    *(uint8_t*)0x7fff001feff5 = t401;
    *(uint8_t*)0x7fff001feff4 = t402;
    *(uint8_t*)0x7fff001feff3 = t403;
    *(uint8_t*)0x7fff001feff2 = t404;
    *(uint8_t*)0x7fff001feff1 = t405;
    *(uint64_t*)0x7fff001feff0 = v8526;

    // 0x180185c1b: push r14
    *(uint8_t*)0x7fff001fefef = t406;
    *(uint8_t*)0x7fff001fefee = t407;
    *(uint8_t*)0x7fff001fefed = t408;
    *(uint8_t*)0x7fff001fefec = t409;
    *(uint8_t*)0x7fff001fefeb = t410;
    *(uint8_t*)0x7fff001fefea = t411;
    *(uint8_t*)0x7fff001fefe9 = t412;
    *(uint64_t*)0x7fff001fefe8 = v8530;

    // 0x180185c1d: push r13
    *(uint8_t*)0x7fff001fefe7 = t413;
    *(uint8_t*)0x7fff001fefe6 = t414;
    *(uint8_t*)0x7fff001fefe5 = t415;
    *(uint8_t*)0x7fff001fefe4 = t416;
    *(uint8_t*)0x7fff001fefe3 = t417;
    *(uint8_t*)0x7fff001fefe2 = t418;
    *(uint8_t*)0x7fff001fefe1 = t419;
    *(uint64_t*)0x7fff001fefe0 = v8550;

    // 0x180185c1f: push r12
    *(uint8_t*)0x7fff001fefdf = t420;
    *(uint8_t*)0x7fff001fefde = t421;
    *(uint8_t*)0x7fff001fefdd = t422;
    *(uint8_t*)0x7fff001fefdc = t423;
    *(uint8_t*)0x7fff001fefdb = t424;
    *(uint8_t*)0x7fff001fefda = t425;
    *(uint8_t*)0x7fff001fefd9 = t426;
    *(uint64_t*)0x7fff001fefd8 = v8540;

    // 0x180185c21: push rsi
    *(uint8_t*)0x7fff001fefd7 = t427;
    *(uint8_t*)0x7fff001fefd6 = t428;
    *(uint8_t*)0x7fff001fefd5 = t429;
    *(uint8_t*)0x7fff001fefd4 = t430;
    *(uint8_t*)0x7fff001fefd3 = t431;
    *(uint8_t*)0x7fff001fefd2 = t432;
    *(uint8_t*)0x7fff001fefd1 = t433;
    *(uint64_t*)0x7fff001fefd0 = v8546;

    // 0x180185c22: push rdi
    *(uint8_t*)0x7fff001fefcf = t434;
    *(uint8_t*)0x7fff001fefce = t435;
    *(uint8_t*)0x7fff001fefcd = t436;
    *(uint8_t*)0x7fff001fefcc = t437;
    *(uint8_t*)0x7fff001fefcb = t438;
    *(uint8_t*)0x7fff001fefca = t439;
    *(uint8_t*)0x7fff001fefc9 = t440;
    *(uint64_t*)0x7fff001fefc8 = v8504;

    // 0x180185c23: push rbp
    *(uint8_t*)0x7fff001fefc7 = t441;
    *(uint8_t*)0x7fff001fefc6 = t442;
    *(uint8_t*)0x7fff001fefc5 = t443;
    *(uint8_t*)0x7fff001fefc4 = t444;
    *(uint8_t*)0x7fff001fefc3 = t445;
    *(uint8_t*)0x7fff001fefc2 = t446;
    *(uint8_t*)0x7fff001fefc1 = t447;
    *(uint64_t*)0x7fff001fefc0 = v8560;

    // 0x180185c24: push rbx
    *(uint8_t*)0x7fff001fefbf = t448;
    *(uint8_t*)0x7fff001fefbe = t449;
    *(uint8_t*)0x7fff001fefbd = t450;
    *(uint8_t*)0x7fff001fefbc = t451;
    *(uint8_t*)0x7fff001fefbb = t452;
    *(uint8_t*)0x7fff001fefba = t453;
    *(uint8_t*)0x7fff001fefb9 = t454;
    *(uint64_t*)0x7fff001fefb8 = v8538;

    // 0x180185cb5: test r8, r8
    *(bytes<0>*)<sym> = v8688;

    // 0x180185cb8: mov qword ptr [rsp + 0x28], r8
    *(uint8_t*)0x7fff001fef9f = t455;
    *(uint8_t*)0x7fff001fef9e = t456;
    *(uint8_t*)0x7fff001fef9d = t457;
    *(uint8_t*)0x7fff001fef9c = t458;
    *(uint8_t*)0x7fff001fef9b = t459;
    *(uint8_t*)0x7fff001fef9a = t460;
    *(uint8_t*)0x7fff001fef99 = t461;
    *(uint64_t*)0x7fff001fef98 = v8688;

    // 0x180185eb2: call rax
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x1;
    *(uint8_t*)0x7fff001fef6b = 0x80;
    *(uint8_t*)0x7fff001fef6a = 0x18;
    *(uint8_t*)0x7fff001fef69 = 0x5e;
    *(uint64_t*)0x7fff001fef68 = 0x180185eb4;

    // 0xd019f262c5cd8a6d: add byte ptr [rax], al
    *(uint8_t*)0xd019f262c5cd8a6d = t462;
    *(uint8_t*)0xd019f262c5cd8a6d = t462;

    // 0xd019f262c5cd8a6f: add byte ptr [rax], al
    *(uint8_t*)0xd019f262c5cd8a6d = t463;
    *(uint8_t*)0xd019f262c5cd8a6d = t463;

    // 0xd019f262c5cd8a71: add byte ptr [rax], al
    *(uint8_t*)0xd019f262c5cd8a6d = t464;
    *(uint8_t*)0xd019f262c5cd8a6d = t464;

    // 0xd019f262c5cd8a73: add byte ptr [rax], al
    *(uint8_t*)0xd019f262c5cd8a6d = t465;
    *(uint8_t*)0xd019f262c5cd8a6d = t465;

    // 0xd019f262c5cd8a75: add byte ptr [rax], al
    *(uint8_t*)0xd019f262c5cd8a6d = t466;
    *(uint8_t*)0xd019f262c5cd8a6d = t466;

    // 0xd019f262c5cd8a77: add byte ptr [rax], al
    *(uint8_t*)0xd019f262c5cd8a6d = t467;
    *(uint8_t*)0xd019f262c5cd8a6d = t467;

    // 0xd019f262c5cd8a79: add byte ptr [rax], al
    *(uint8_t*)0xd019f262c5cd8a6d = t468;
    *(uint8_t*)0xd019f262c5cd8a6d = t468;

    // 0xd019f262c5cd8a7b: add byte ptr [rax], al
    *(uint8_t*)0xd019f262c5cd8a6d = t469;
    *(uint8_t*)0xd019f262c5cd8a6d = t469;

    // 0xd019f262c5cd8a7d: add byte ptr [rax], al
    *(uint8_t*)0xd019f262c5cd8a6d = t470;
    *(uint8_t*)0xd019f262c5cd8a6d = t470;

    // 0xd019f262c5cd8a7f: add byte ptr [rax], al
    *(uint8_t*)0xd019f262c5cd8a6d = t471;
    *(uint8_t*)0xd019f262c5cd8a6d = t471;

    // 0xd019f262c5cd8a81: add byte ptr [rax], al
    *(uint8_t*)0xd019f262c5cd8a6d = t472;
    *(uint8_t*)0xd019f262c5cd8a6d = t472;

    // 0xd019f262c5cd8a83: add byte ptr [rax], al
    *(uint8_t*)0xd019f262c5cd8a6d = t473;
    *(uint8_t*)0xd019f262c5cd8a6d = t473;

    // 0xd019f262c5cd8a85: add byte ptr [rax], al
    *(uint8_t*)0xd019f262c5cd8a6d = t474;
    *(uint8_t*)0xd019f262c5cd8a6d = t474;

    // 0xd019f262c5cd8a87: add byte ptr [rax], al
    *(uint8_t*)0xd019f262c5cd8a6d = t475;
    *(uint8_t*)0xd019f262c5cd8a6d = t475;

    // 0xd019f262c5cd8a89: add byte ptr [rax], al
    *(uint8_t*)0xd019f262c5cd8a6d = t476;
    *(uint8_t*)0xd019f262c5cd8a6d = t476;

    // 0xd019f262c5cd8a8b: add byte ptr [rax], al
    *(uint8_t*)0xd019f262c5cd8a6d = t477;
    *(uint8_t*)0xd019f262c5cd8a6d = t477;

    // 0xd019f262c5cd8a8d: add byte ptr [rax], al
    *(uint8_t*)0xd019f262c5cd8a6d = t478;
    *(uint8_t*)0xd019f262c5cd8a6d = t478;

    // 0xd019f262c5cd8a8f: add byte ptr [rax], al
    *(uint8_t*)0xd019f262c5cd8a6d = t479;
    *(uint8_t*)0xd019f262c5cd8a6d = t479;

    // 0xd019f262c5cd8a91: add byte ptr [rax], al
    *(uint8_t*)0xd019f262c5cd8a6d = t480;
    *(uint8_t*)0xd019f262c5cd8a6d = t480;

    // 0xd019f262c5cd8a93: add byte ptr [rax], al
    *(uint8_t*)0xd019f262c5cd8a6d = t481;
    *(uint8_t*)0xd019f262c5cd8a6d = t481;

    // 0xd019f262c5cd8a95: add byte ptr [rax], al
    *(uint8_t*)0xd019f262c5cd8a6d = t482;
    *(uint8_t*)0xd019f262c5cd8a6d = t482;

    // 0xd019f262c5cd8a97: add byte ptr [rax], al
    *(uint8_t*)0xd019f262c5cd8a6d = t483;
    *(uint8_t*)0xd019f262c5cd8a6d = t483;

    // 0xd019f262c5cd8a99: add byte ptr [rax], al
    *(uint8_t*)0xd019f262c5cd8a6d = t484;
    *(uint8_t*)0xd019f262c5cd8a6d = t484;

    // 0xd019f262c5cd8a9b: add byte ptr [rax], al
    *(uint8_t*)0xd019f262c5cd8a6d = t485;
    *(uint8_t*)0xd019f262c5cd8a6d = t485;

    // 0xd019f262c5cd8a9d: add byte ptr [rax], al
    *(uint8_t*)0xd019f262c5cd8a6d = t486;
    *(uint8_t*)0xd019f262c5cd8a6d = t486;

    // 0xd019f262c5cd8a9f: add byte ptr [rax], al
    *(uint8_t*)0xd019f262c5cd8a6d = t487;
    *(uint8_t*)0xd019f262c5cd8a6d = t487;

    // 0xd019f262c5cd8aa1: add byte ptr [rax], al
    *(uint8_t*)0xd019f262c5cd8a6d = t488;
    *(uint8_t*)0xd019f262c5cd8a6d = t488;

    // 0xd019f262c5cd8aa3: add byte ptr [rax], al
    *(uint8_t*)0xd019f262c5cd8a6d = t489;
    *(uint8_t*)0xd019f262c5cd8a6d = t489;

    // 0xd019f262c5cd8aa5: add byte ptr [rax], al
    *(uint8_t*)0xd019f262c5cd8a6d = t490;
    *(uint8_t*)0xd019f262c5cd8a6d = t490;

    // 0xd019f262c5cd8aa7: add byte ptr [rax], al
    *(uint8_t*)0xd019f262c5cd8a6d = t491;
    *(uint8_t*)0xd019f262c5cd8a6d = t491;

    // 0xd019f262c5cd8aa9: add byte ptr [rax], al
    *(uint8_t*)0xd019f262c5cd8a6d = t492;
    *(uint8_t*)0xd019f262c5cd8a6d = t492;

    // 0xd019f262c5cd8aab: add byte ptr [rax], al
    *(uint8_t*)0xd019f262c5cd8a6d = t493;
    *(uint8_t*)0xd019f262c5cd8a6d = t493;

    // 0xd019f262c5cd8aad: add byte ptr [rax], al
    *(uint8_t*)0xd019f262c5cd8a6d = t494;
    *(uint8_t*)0xd019f262c5cd8a6d = t494;

    // 0xd019f262c5cd8aaf: add byte ptr [rax], al
    *(uint8_t*)0xd019f262c5cd8a6d = t495;
    *(uint8_t*)0xd019f262c5cd8a6d = t495;

    // 0xd019f262c5cd8ab1: add byte ptr [rax], al
    *(uint8_t*)0xd019f262c5cd8a6d = t496;
    *(uint8_t*)0xd019f262c5cd8a6d = t496;

    // 0xd019f262c5cd8ab3: add byte ptr [rax], al
    *(uint8_t*)0xd019f262c5cd8a6d = t497;
    *(uint8_t*)0xd019f262c5cd8a6d = t497;

    // 0xd019f262c5cd8ab5: add byte ptr [rax], al
    *(uint8_t*)0xd019f262c5cd8a6d = t498;
    *(uint8_t*)0xd019f262c5cd8a6d = t498;

    // 0xd019f262c5cd8ab7: add byte ptr [rax], al
    *(uint8_t*)0xd019f262c5cd8a6d = t499;
    *(uint8_t*)0xd019f262c5cd8a6d = t499;

    // 0xd019f262c5cd8ab9: add byte ptr [rax], al
    *(uint8_t*)0xd019f262c5cd8a6d = t500;
    *(uint8_t*)0xd019f262c5cd8a6d = t500;

    // 0xd019f262c5cd8abb: add byte ptr [rax], al
    *(uint8_t*)0xd019f262c5cd8a6d = t501;
    *(uint8_t*)0xd019f262c5cd8a6d = t501;

    // 0xd019f262c5cd8abd: add byte ptr [rax], al
    *(uint8_t*)0xd019f262c5cd8a6d = t502;
    *(uint8_t*)0xd019f262c5cd8a6d = t502;

    // 0xd019f262c5cd8abf: add byte ptr [rax], al
    *(uint8_t*)0xd019f262c5cd8a6d = t503;
    *(uint8_t*)0xd019f262c5cd8a6d = t503;

    // 0xd019f262c5cd8ac1: add byte ptr [rax], al
    *(uint8_t*)0xd019f262c5cd8a6d = t504;
    *(uint8_t*)0xd019f262c5cd8a6d = t504;
```
