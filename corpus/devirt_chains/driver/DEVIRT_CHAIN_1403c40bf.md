# Devirtualized pseudocode — chain driver_1403c40bf

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403c40bf` |
| seed | `0xa7f48107593ce86c` |
| insns_emulated | `3460` |
| expected_insns | `974` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x8c0626d6462bf868` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 920 |
| raw mem_writes | 6026 |
| stmts after lifting | 2182 |
| constant-only writes before fold | 1209 |
| constant-only writes after fold  | 1209 |
| byte-stores coalesced | 113 |
| stmts killed by DCE | 616 |
| CSE duplicate RHS avoided | 87 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.93 |

## Final register state (meta.final_regs)

```
   rax = 0x8c0626d6462be578
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x8c0626d6462bf86a
```

## CSE common sub-expressions

```
    t1 = (v4626 ^ v4622)
    t2 = (v4628 * v4622)
    t3 = (v4639 >> 0x3c)
    t4 = (v4648 >> 0x20)
    t5 = (v4650 >> (zext<64>(extract<7:0>(v4641)) & 0x3f))
    t6 = (v4657 ^ v4635)
    t7 = (v4676 * v4622)
    t8 = (v4689 ^ v4687)
    t9 = (v4691 * v4687)
   t10 = (v4702 >> 0x3c)
   t11 = (v4711 >> 0x20)
   t12 = (v4713 >> (zext<64>(extract<7:0>(v4704)) & 0x3f))
   t13 = (v4720 ^ v4698)
   t14 = (v4727 * v4687)
   t15 = (v4734 ^ v4683)
   t16 = (v4747 ^ v4745)
   t17 = (v4749 * v4745)
   t18 = (v4760 >> 0x3c)
   t19 = (v4769 >> 0x20)
   t20 = (v4771 >> (zext<64>(extract<7:0>(v4762)) & 0x3f))
   t21 = (v4785 + v4738)
   t22 = (v4778 ^ v4756)
   t23 = (v4795 * v4745)
   t24 = (v4802 ^ v4683)
   t25 = (v4815 ^ v4813)
   t26 = (v4817 * v4813)
   t27 = (v4828 >> 0x3c)
   t28 = (v4837 >> 0x20)
   t29 = (v4839 >> (zext<64>(extract<7:0>(v4830)) & 0x3f))
   t30 = (v4853 ^ v4806)
   t31 = (v4846 ^ v4824)
   t32 = (v4875 * v4813)
   t33 = (v4882 ^ v4683)
   t34 = (v4893 ^ v4886)
   t35 = (v4895 | v4862)
   t36 = concat(0x0, ((v4925 == 1) ? 0x1 : 0x0))
   t37 = (v4931 ^ v4929)
   t38 = (v4933 * v4929)
   t39 = (v4944 >> 0x3c)
   t40 = (v4953 >> 0x20)
   t41 = (v4955 >> (zext<64>(extract<7:0>(v4946)) & 0x3f))
   t42 = (v4962 ^ v4940)
   t43 = (v4982 * v4929)
   t44 = (v4989 ^ v4683)
   t45 = (v5000 ^ v4993)
   t46 = concat(0x0, ((v5014 == 1) ? 0x1 : 0x0))
   t47 = zext<?>(v5073)
   t48 = (v4787 * v5081)
   t49 = (v5286 - v5245)
   t50 = (v5296 + v5245)
   t51 = (v5474 - v5481)
   t52 = (v5497 + v5489)
   t53 = (v5511 - v5481)
   t54 = (v5957 - v5481)
   t55 = (v6025 + v5975)
   t56 = (v6055 - v5481)
   t57 = (v6098 + v6090)
   t58 = (v5481 + v2792)
   t59 = (v6204 - v6195)
   t60 = (v6216 * v6206)
   t61 = (v6195 + v6218)
   t62 = (v6232 - v6222)
   t63 = (v6218 + v6242)
   t64 = (v6206 - v6257)
   t65 = (v6273 * v6202)
   t66 = (v6275 - v6222)
   t67 = (v6306 - v6222)
   t68 = (v6222 + v6242)
   t69 = (v6279 - v6242)
   t70 = (v6313 - v6242)
   t71 = (v6416 & v6412)
   t72 = (v6418 + v6418)
   t73 = (v6414 + v6412)
   t74 = (v6433 - v6425)
   t75 = (v6435 & v6445)
   t76 = (v6454 >> 0x27)
   t77 = (v6463 >> 0x26)
   t78 = zext<?>(v6472)
   t79 = (v6437 & v6445)
   t80 = concat(0x0, (((~(v6496) & ~(v6500)) == 1) ? 0x1 : 0x0))
   t81 = zext<?>(v6504)
   t82 = zext<?>(v6520)
   t83 = zext<?>(v6529)
   t84 = zext<?>(v6538)
   t85 = (v6539 << 0x27)
   t86 = (v6547 | v6480)
   t87 = (v6561 - v6554)
   t88 = (v6165 | v6214)
   t89 = (v6563 * v6598)
   t90 = (v6609 - v6554)
   t91 = (v6630 - v6605)
   t92 = (v6605 + v6554)
   t93 = (v6682 * v6230)
   t94 = (v6230 - v6688)
   t95 = (v6571 * v6690)
   t96 = (v6684 - v6688)
   t97 = (v6688 + v6698)
   t98 = (v6702 - v6698)
   t99 = (v6690 - v6698)
  t100 = (v6795 | v6797)
  t101 = (v6191 + v6797)
  t102 = (v6806 - v6799)
  t103 = (v6820 + v6797)
  t104 = (v6828 * v6598)
  t105 = (v6836 & v6834)
  t106 = (v6808 & v6834)
  t107 = (v6797 >> 0x23)
  t108 = zext<?>(v6870)
  t109 = zext<?>(v6886)
  t110 = (v6810 & v6834)
  t111 = zext<?>(v6910)
  t112 = (v6911 << 0x23)
  t113 = (v6919 | v6895)
  t114 = (v6820 + v6926)
  t115 = (v6933 - v6830)
  t116 = (v6830 + v6786)
  t117 = (v6957 + v6949)
  t118 = (v7082 - v7075)
  t119 = (v7084 * v6598)
  t120 = (v6926 - v7075)
  t121 = (v7096 - v7092)
  t122 = (v7116 + v7075)
  t123 = (v7162 * v7144)
  t124 = (v7154 - v7164)
  t125 = (v7168 + v4527)
  t126 = (v7144 - v7164)
  t127 = (v7197 - v7184)
  t128 = (v7164 + v3320)
  t129 = (v7217 + v7184)
  t130 = (v7241 - v7243)
  t131 = (v7245 * v7253)
  t132 = (v7253 * v6611)
  t133 = (v7264 + v6554)
  t134 = (v7276 | v4855)
  t135 = (v7260 + v7243)
  t136 = (v7324 - v7243)
  t137 = (v7278 | v4895)
  t138 = concat(extract<63:8>(v7334), ((v7339 == 0) ? 0x1 : 0x0))
  t139 = (0x2beac + (v7377 + v7379))
  t140 = concat(extract<63:8>(v7233), 0x1)
  t141 = concat(extract<63:8>(v7334), (((v7339 == 0) ? 0x1 : 0x0) & 0x1a))
  t142 = concat(extract<63:8>(v7334), ((((v7339 == 0) ? 0x1 : 0x0) & 0x1a) & 0x1))
  t143 = zext<?>(v7525)
  t144 = zext<?>(v7528)
  t145 = (v7538 * v7326)
  t146 = (v7545 + v3015)
  t147 = (v7613 * v7615)
  t148 = (v7621 + v7617)
  t149 = (v7617 - v7631)
  t150 = (v7643 + v7635)
  t151 = (v7377 + v7657)
  t152 = (v7615 * v7677)
  t153 = (v7683 + v7677)
  t154 = (v7679 + v3423)
  t155 = (v7703 + v7631)
  t156 = (v7743 + v7735)
  t157 = (v7745 + v7381)
  t158 = extract<63:56>(v2048)
  t159 = extract<55:48>(v2048)
  t160 = extract<47:40>(v2048)
  t161 = extract<39:32>(v2048)
  t162 = extract<31:24>(v2048)
  t163 = extract<23:16>(v2048)
  t164 = extract<15:8>(v2048)
  t165 = extract<63:56>(v2050)
  t166 = extract<55:48>(v2050)
  t167 = extract<47:40>(v2050)
  t168 = extract<39:32>(v2050)
  t169 = extract<31:24>(v2050)
  t170 = extract<23:16>(v2050)
  t171 = extract<15:8>(v2050)
  t172 = extract<63:56>(v2054)
  t173 = extract<55:48>(v2054)
  t174 = extract<47:40>(v2054)
  t175 = extract<39:32>(v2054)
  t176 = extract<31:24>(v2054)
  t177 = extract<23:16>(v2054)
  t178 = extract<15:8>(v2054)
  t179 = extract<63:56>(v2058)
  t180 = extract<55:48>(v2058)
  t181 = extract<47:40>(v2058)
  t182 = extract<39:32>(v2058)
  t183 = extract<31:24>(v2058)
  t184 = extract<23:16>(v2058)
  t185 = extract<15:8>(v2058)
  t186 = extract<63:56>(v2056)
  t187 = extract<55:48>(v2056)
  t188 = extract<47:40>(v2056)
  t189 = extract<39:32>(v2056)
  t190 = extract<31:24>(v2056)
  t191 = extract<23:16>(v2056)
  t192 = extract<15:8>(v2056)
  t193 = extract<63:56>(v2051)
  t194 = extract<55:48>(v2051)
  t195 = extract<47:40>(v2051)
  t196 = extract<39:32>(v2051)
  t197 = extract<31:24>(v2051)
  t198 = extract<23:16>(v2051)
  t199 = extract<15:8>(v2051)
  t200 = extract<63:56>(v2053)
  t201 = extract<55:48>(v2053)
  t202 = extract<47:40>(v2053)
  t203 = extract<39:32>(v2053)
  t204 = extract<31:24>(v2053)
  t205 = extract<23:16>(v2053)
  t206 = extract<15:8>(v2053)
  t207 = extract<63:56>(v2055)
  t208 = extract<55:48>(v2055)
  t209 = extract<47:40>(v2055)
  t210 = extract<39:32>(v2055)
  t211 = extract<31:24>(v2055)
  t212 = extract<23:16>(v2055)
  t213 = extract<15:8>(v2055)
  t214 = extract<63:56>(v2057)
  t215 = extract<55:48>(v2057)
  t216 = extract<47:40>(v2057)
  t217 = extract<39:32>(v2057)
  t218 = extract<31:24>(v2057)
  t219 = extract<23:16>(v2057)
  t220 = extract<15:8>(v2057)
  t221 = extract<63:56>(v2403)
  t222 = extract<55:48>(v2403)
  t223 = extract<47:40>(v2403)
  t224 = extract<39:32>(v2403)
  t225 = extract<31:24>(v2403)
  t226 = extract<23:16>(v2403)
  t227 = extract<15:8>(v2403)
  t228 = extract<63:56>(v2059)
  t229 = extract<55:48>(v2059)
  t230 = extract<47:40>(v2059)
  t231 = extract<39:32>(v2059)
  t232 = extract<31:24>(v2059)
  t233 = extract<23:16>(v2059)
  t234 = extract<15:8>(v2059)
  t235 = extract<63:56>(v2049)
  t236 = extract<55:48>(v2049)
  t237 = extract<47:40>(v2049)
  t238 = extract<39:32>(v2049)
  t239 = extract<31:24>(v2049)
  t240 = extract<23:16>(v2049)
  t241 = extract<15:8>(v2049)
  t242 = extract<63:56>(v2805)
  t243 = extract<55:48>(v2805)
  t244 = extract<47:40>(v2805)
  t245 = extract<39:32>(v2805)
  t246 = extract<31:24>(v2805)
  t247 = extract<23:16>(v2805)
  t248 = extract<15:8>(v2805)
  t249 = extract<63:56>(v2818)
  t250 = extract<55:48>(v2818)
  t251 = extract<47:40>(v2818)
  t252 = extract<39:32>(v2818)
  t253 = extract<31:24>(v2818)
  t254 = extract<23:16>(v2818)
  t255 = extract<15:8>(v2818)
  t256 = extract<63:56>(v2913)
  t257 = extract<55:48>(v2913)
  t258 = extract<47:40>(v2913)
  t259 = extract<39:32>(v2913)
  t260 = extract<31:24>(v2913)
  t261 = extract<23:16>(v2913)
  t262 = extract<15:8>(v2913)
  t263 = extract<63:56>(v2948)
  t264 = extract<55:48>(v2948)
  t265 = extract<47:40>(v2948)
  t266 = extract<39:32>(v2948)
  t267 = extract<31:24>(v2948)
  t268 = extract<23:16>(v2948)
  t269 = extract<15:8>(v2948)
  t270 = extract<63:56>(v2963)
  t271 = extract<55:48>(v2963)
  t272 = extract<47:40>(v2963)
  t273 = extract<39:32>(v2963)
  t274 = extract<31:24>(v2963)
  t275 = extract<23:16>(v2963)
  t276 = extract<15:8>(v2963)
  t277 = extract<63:56>(v2989)
  t278 = extract<55:48>(v2989)
  t279 = extract<47:40>(v2989)
  t280 = extract<39:32>(v2989)
  t281 = extract<31:24>(v2989)
  t282 = extract<23:16>(v2989)
  t283 = extract<15:8>(v2989)
  t284 = extract<63:56>(v3002)
  t285 = extract<55:48>(v3002)
  t286 = extract<47:40>(v3002)
  t287 = extract<39:32>(v3002)
  t288 = extract<31:24>(v3002)
  t289 = extract<23:16>(v3002)
  t290 = extract<15:8>(v3002)
  t291 = extract<63:56>(v3015)
  t292 = extract<55:48>(v3015)
  t293 = extract<47:40>(v3015)
  t294 = extract<39:32>(v3015)
  t295 = extract<31:24>(v3015)
  t296 = extract<23:16>(v3015)
  t297 = extract<15:8>(v3015)
  t298 = extract<63:56>(v4855)
  t299 = extract<55:48>(v4855)
  t300 = extract<47:40>(v4855)
  t301 = extract<39:32>(v4855)
  t302 = extract<31:24>(v4855)
  t303 = extract<23:16>(v4855)
  t304 = extract<15:8>(v4855)
  t305 = extract<63:56>(v4895)
  t306 = extract<55:48>(v4895)
  t307 = extract<47:40>(v4895)
  t308 = extract<39:32>(v4895)
  t309 = extract<31:24>(v4895)
  t310 = extract<23:16>(v4895)
  t311 = extract<15:8>(v4895)
  t312 = extract<63:56>(v5009)
  t313 = extract<55:48>(v5009)
  t314 = extract<47:40>(v5009)
  t315 = extract<39:32>(v5009)
  t316 = extract<31:24>(v5009)
  t317 = extract<23:16>(v5009)
  t318 = extract<15:8>(v5009)
  t319 = (extract<31:0>(v5029) & extract<31:0>(v4927))
  t320 = extract<63:56>(v5074)
  t321 = extract<55:48>(v5074)
  t322 = extract<47:40>(v5074)
  t323 = extract<39:32>(v5074)
  t324 = extract<31:24>(v5073)
  t325 = extract<23:16>(v5073)
  t326 = extract<15:8>(v5073)
  t327 = extract<63:56>(v6144)
  t328 = extract<55:48>(v6144)
  t329 = extract<47:40>(v6144)
  t330 = extract<39:32>(v6144)
  t331 = extract<31:24>(v6144)
  t332 = extract<23:16>(v6144)
  t333 = extract<15:8>(v6144)
  t334 = extract<63:56>(v6393)
  t335 = extract<55:48>(v6393)
  t336 = extract<47:40>(v6393)
  t337 = extract<39:32>(v6393)
  t338 = extract<31:24>(v6393)
  t339 = extract<23:16>(v6393)
  t340 = extract<15:8>(v6393)
  t341 = (extract<31:0>(v6465) & 0x6120c6)
  t342 = (v6480 - v6447)
  t343 = (extract<31:0>(v6502) | v6472)
  t344 = (v6447 - v6412)
  t345 = (extract<31:0>(v6456) + zext<?>(v6514))
  t346 = (v6520 - v6504)
  t347 = (v6529 + 0x1309063)
  t348 = extract<63:56>(v6611)
  t349 = extract<55:48>(v6611)
  t350 = extract<47:40>(v6611)
  t351 = extract<39:32>(v6611)
  t352 = extract<31:24>(v6611)
  t353 = extract<23:16>(v6611)
  t354 = extract<15:8>(v6611)
  t355 = extract<63:56>(v6663)
  t356 = extract<55:48>(v6663)
  t357 = extract<47:40>(v6663)
  t358 = extract<39:32>(v6663)
  t359 = extract<31:24>(v6663)
  t360 = extract<23:16>(v6663)
  t361 = extract<15:8>(v6663)
  t362 = (0x17554976 | extract<31:0>(v6861))
  t363 = (v6845 - v6838)
  t364 = ((0x17554976 + extract<31:0>(v6861)) + zext<?>(v6880))
  t365 = (v6845 - v6895)
  t366 = (v6886 - (v6870 + zext<?>(v6904)))
  t367 = extract<63:56>(v7381)
  t368 = extract<55:48>(v7381)
  t369 = extract<47:40>(v7381)
  t370 = extract<39:32>(v7381)
  t371 = extract<31:24>(v7381)
  t372 = extract<23:16>(v7381)
  t373 = extract<15:8>(v7381)
  t374 = extract<63:56>(v7407)
  t375 = extract<55:48>(v7407)
  t376 = extract<47:40>(v7407)
  t377 = extract<39:32>(v7407)
  t378 = extract<31:24>(v7407)
  t379 = extract<23:16>(v7407)
  t380 = extract<15:8>(v7407)
  t381 = extract<63:56>(v7420)
  t382 = extract<55:48>(v7420)
  t383 = extract<47:40>(v7420)
  t384 = extract<39:32>(v7420)
  t385 = extract<31:24>(v7420)
  t386 = extract<23:16>(v7420)
  t387 = extract<15:8>(v7420)
  t388 = extract<63:56>(v6776)
  t389 = extract<55:48>(v6776)
  t390 = extract<47:40>(v6776)
  t391 = extract<39:32>(v6776)
  t392 = extract<31:24>(v6776)
  t393 = extract<23:16>(v6776)
  t394 = extract<15:8>(v6776)
  t395 = extract<63:56>(v6973)
  t396 = extract<55:48>(v6973)
  t397 = extract<47:40>(v6973)
  t398 = extract<39:32>(v6973)
  t399 = extract<31:24>(v6973)
  t400 = extract<23:16>(v6973)
  t401 = extract<15:8>(v6973)
  t402 = extract<63:56>(v7124)
  t403 = extract<55:48>(v7124)
  t404 = extract<47:40>(v7124)
  t405 = extract<39:32>(v7124)
  t406 = extract<31:24>(v7124)
  t407 = extract<23:16>(v7124)
  t408 = extract<15:8>(v7124)
  t409 = extract<63:56>(v7233)
  t410 = extract<55:48>(v7233)
  t411 = extract<47:40>(v7233)
  t412 = extract<39:32>(v7233)
  t413 = extract<31:24>(v7233)
  t414 = extract<23:16>(v7233)
  t415 = extract<15:8>(v7233)
  t416 = extract<63:56>(v7316)
  t417 = extract<55:48>(v7316)
  t418 = extract<47:40>(v7316)
  t419 = extract<39:32>(v7316)
  t420 = extract<31:24>(v7316)
  t421 = extract<23:16>(v7316)
  t422 = extract<15:8>(v7316)
  t423 = extract<63:56>(v7268)
  t424 = extract<55:48>(v7268)
  t425 = extract<47:40>(v7268)
  t426 = extract<39:32>(v7268)
  t427 = extract<31:24>(v7268)
  t428 = extract<23:16>(v7268)
  t429 = extract<15:8>(v7268)
  t430 = ((((v7339 == 0) ? 0x1 : 0x0) & 0x1a) & 0x1)
  t431 = zext<?>(v7524)
  t432 = (v7525 & 0x1)
  t433 = extract<63:56>(v7549)
  t434 = extract<55:48>(v7549)
  t435 = extract<47:40>(v7549)
  t436 = extract<39:32>(v7549)
  t437 = extract<31:24>(v7549)
  t438 = extract<23:16>(v7549)
  t439 = extract<15:8>(v7549)
  t440 = extract<7:0>(v7819)
  t441 = (0x2 * extract<7:0>(v7819))
  t442 = (0x3 * extract<7:0>(v7819))
  t443 = (0x4 * extract<7:0>(v7819))
  t444 = (0x5 * extract<7:0>(v7819))
  t445 = (0x6 * extract<7:0>(v7819))
  t446 = (0x7 * extract<7:0>(v7819))
  t447 = (0x8 * extract<7:0>(v7819))
  t448 = (0x9 * extract<7:0>(v7819))
  t449 = (0xa * extract<7:0>(v7819))
  t450 = (0xb * extract<7:0>(v7819))
  t451 = (0xc * extract<7:0>(v7819))
  t452 = (0xd * extract<7:0>(v7819))
  t453 = (0xe * extract<7:0>(v7819))
  t454 = (0xf * extract<7:0>(v7819))
  t455 = (0x10 * extract<7:0>(v7819))
  t456 = (0x11 * extract<7:0>(v7819))
  t457 = (0x12 * extract<7:0>(v7819))
  t458 = (0x13 * extract<7:0>(v7819))
  t459 = (0x14 * extract<7:0>(v7819))
  t460 = (0x15 * extract<7:0>(v7819))
  t461 = (0x16 * extract<7:0>(v7819))
  t462 = (0x17 * extract<7:0>(v7819))
  t463 = (0x18 * extract<7:0>(v7819))
  t464 = (0x19 * extract<7:0>(v7819))
  t465 = (0x1a * extract<7:0>(v7819))
  t466 = (0x1b * extract<7:0>(v7819))
  t467 = (0x1c * extract<7:0>(v7819))
  t468 = (0x1d * extract<7:0>(v7819))
  t469 = (0x1e * extract<7:0>(v7819))
  t470 = (0x1f * extract<7:0>(v7819))
  t471 = (0x20 * extract<7:0>(v7819))
  t472 = (0x21 * extract<7:0>(v7819))
  t473 = (0x22 * extract<7:0>(v7819))
  t474 = (0x23 * extract<7:0>(v7819))
  t475 = (0x24 * extract<7:0>(v7819))
  t476 = (0x25 * extract<7:0>(v7819))
  t477 = (0x26 * extract<7:0>(v7819))
  t478 = (0x27 * extract<7:0>(v7819))
  t479 = (0x28 * extract<7:0>(v7819))
  t480 = (0x29 * extract<7:0>(v7819))
  t481 = (0x2a * extract<7:0>(v7819))
  t482 = (0x2b * extract<7:0>(v7819))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1426131c1: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1411e0b65: mov rbp, rsp
    rbp = v2770;

    // 0x1411e0b6f: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x1411e0b7a: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x1411e0b83: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x1411e0b8c: mov rsi, qword ptr [r12 + 0xa8]
    rsi = v2315;

    // 0x1411e0b94: mov r15, qword ptr [r12 + 0x198]
    r15 = v2731;

    // 0x1411e0bcd: mov r14, rdi
    r14 = v2875;

    // 0x1411e0bd7: mov rcx, r10
    rcx = v2879;

    // 0x1411e0bda: mov rax, rsi
    rax = v2831;

    // 0x1411e0be0: mov rsi, rcx
    rsi = v2885;

    // 0x1411e0bf3: mov r11, qword ptr [r12 + 0x50]
    r11 = v2054;

    // 0x1411e0bff: imul r8, rdi
    r8 = v2905;

    // 0x1411e0c06: mov r13, rax
    r13 = v2883;

    // 0x1411e0c0c: mov r9, qword ptr [r12 + 0x88]
    r9 = v2058;

    // 0x1411e0c1b: mov rax, qword ptr [r12 + 0xc0]
    rax = v2390;

    // 0x1411e0c23: mov rsi, qword ptr [r12 + 0xe8]
    rsi = v2051;

    // 0x1411e0c32: mov rsi, qword ptr [r12 + 0xf0]
    rsi = v2406;

    // 0x1411e0c3e: mov rdi, qword ptr [r12 + 0x150]
    rdi = v2403;

    // 0x1411e0c4d: mov rbx, qword ptr [r12 + 0x158]
    rbx = v2059;

    // 0x1411e0c59: mov rsi, qword ptr [r12 + 0x170]
    rsi = v2049;

    // 0x1411e0c80: mov rsi, rcx
    rsi = v2885;

    // 0x1411e0c93: imul r8, r14
    r8 = v3062;

    // 0x1411e0cb8: mov rsi, rcx
    rsi = v2885;

    // 0x1411e0ccb: imul r8, r14
    r8 = v3124;

    // 0x1411e0cf0: mov rsi, rcx
    rsi = v2885;

    // 0x1411e0d03: imul r8, r14
    r8 = v3186;

    // 0x1411e0d67: imul rcx, r14
    rcx = v3306;

    // 0x1411e0d97: mov rbx, r10
    rbx = v2879;

    // 0x1411e0d9d: mov rcx, rbx
    rcx = v3372;

    // 0x1411e0db0: imul rdx, r14
    rdx = v3392;

    // 0x1411e0dbb: mov r10, rax
    r10 = v2961;

    // 0x1411e0ddf: imul rax, r14
    rax = v3452;

    // 0x1411e0e26: mov rax, r10
    rax = v3423;

    // 0x1411e0e52: mov r14, rax
    r14 = v3585;

    // 0x1411e0e55: mov rdi, rax
    rdi = v3585;

    // 0x1411e0e58: xor r14, r8
    r14 = v3587;

    // 0x1411e0e5f: mov rcx, r14
    rcx = v3600;

    // 0x1411e0e66: mov r13, r14
    r13 = v3600;

    // 0x1411e0e7d: mov r14, rdi
    r14 = v3591;

    // 0x1411e0e80: mov r11, rdi
    r11 = v3591;

    // 0x1411e0e83: xor r14, rax
    r14 = v3636;

    // 0x1411e0e8a: mov rcx, r14
    rcx = v3649;

    // 0x1411e0e91: mov rdi, r14
    rdi = v3649;

    // 0x1411e0eb3: mov r8, r11
    r8 = v3640;

    // 0x1411e0eba: xor r8, rax
    r8 = v3700;

    // 0x1411e0ec1: mov rcx, r8
    rcx = v3722;

    // 0x1411e0ec8: mov r14, r8
    r14 = v3722;

    // 0x1411e0ecf: shr r14, cl
    r14 = v3737;

    // 0x1411e0efa: mov r13, rdx
    r13 = v3533;

    // 0x1411e0f03: or rax, rcx
    rax = v3753;

    // 0x1411e0f14: mov rax, r11
    rax = v3640;

    // 0x1411e0f17: xor rax, r10
    rax = v3824;

    // 0x1411e0f1e: mov rcx, rax
    rcx = v3835;

    // 0x1411e0f25: mov r14, rax
    r14 = v3835;

    // 0x1411e0f39: mov r11, qword ptr [rbp - 0x88]
    r11 = v3320;

    // 0x1411e0f66: imul r15, rax
    r15 = v3577;

    // 0x1411e0f6a: mov r8, rax
    r8 = v3911;

    // 0x1411e0f70: mov rax, qword ptr [rbp - 0x30]
    rax = v3454;

    // 0x1411e0f7a: mov r11, qword ptr [rbp - 0x80]
    r11 = v3423;

    // 0x1411e0f84: mov r14, qword ptr [rbp - 0x10]
    r14 = v3511;

    // 0x1411e0f8c: add rsi, r9
    rsi = v3960;

    // 0x1411e0f99: mov rax, qword ptr [rax + rsi]
    rax = v3866;

    // 0x1411e0fae: mov r15, qword ptr [rbp - 0x68]
    r15 = v2833;

    // 0x1411e0fe6: mov r10, qword ptr [rbp - 0x18]
    r10 = v2877;

    // 0x1411e0fea: imul rbx, r10
    rbx = v4045;

    // 0x1411e0ff2: imul rcx, r8
    rcx = v4018;

    // 0x1411e1006: mov rbx, r14
    rbx = v3968;

    // 0x1411e1009: add rax, rsi
    rax = v4106;

    // 0x1411e1016: mov rax, qword ptr [rcx + rax]
    rax = v3866;

    // 0x1411e1028: mov r13, r15
    r13 = v3999;

    // 0x1411e1058: mov rdi, qword ptr [rbp - 0x78]
    rdi = v2938;

    // 0x1411e105c: mov rsi, rdi
    rsi = v4190;

    // 0x1411e1072: imul rax, r10
    rax = v4173;

    // 0x1411e1076: mov r14, r10
    r14 = v4061;

    // 0x1411e107c: mov rsi, rdi
    rsi = v4190;

    // 0x1411e1092: imul rcx, r8
    rcx = v4212;

    // 0x1411e10a3: mov r15, rbx
    r15 = v4118;

    // 0x1411e10a6: mov r8, qword ptr [rbp - 0x70]
    r8 = v2976;

    // 0x1411e10aa: mov rcx, r8
    rcx = v4296;

    // 0x1411e10bb: mov rax, rcx
    rax = v4300;

    // 0x1411e10c1: mov rsi, rax
    rsi = v4311;

    // 0x1411e10c4: add r9, rdi
    r9 = v4282;

    // 0x1411e10dc: mov rbx, r8
    rbx = v4296;

    // 0x1411e10f9: add rax, rsi
    rax = v4316;

    // 0x1411e1108: add rsi, rax
    rsi = v4381;

    // 0x1411e1118: add r8, r8
    r8 = v4393;

    // 0x1411e111b: mov rdi, rsi
    rdi = v4383;

    // 0x1411e111e: sub rsi, r8
    rsi = v4383;

    // 0x1411e1121: mov r8, rax
    r8 = v4365;

    // 0x1411e1138: mov r8, rax
    r8 = v4365;

    // 0x1411e1190: imul rsi, r14
    rsi = v4557;

    // 0x1411e11be: mov r12, qword ptr [rbp - 0x40]
    r12 = v3015;

    // 0x1411e11c2: mov rsi, r12
    rsi = v4624;

    // 0x1411e11c5: xor rsi, rdx
    rsi = t1;

    // 0x1411e11c8: imul rsi, rdx
    rsi = t2;

    // 0x1411e11cc: mov rcx, rsi
    rcx = v4635;

    // 0x1411e11cf: shr rcx, 0x3c
    rcx = t3;

    // 0x1411e11d3: mov r11, rsi
    r11 = v4635;

    // 0x1411e11d6: shr r11, 0x20
    r11 = t4;

    // 0x1411e11da: shr r11, cl
    r11 = t5;

    // 0x1411e11e1: add rax, rdi
    rax = v4614;

    // 0x1411e11e4: xor r11, rsi
    r11 = t6;

    // 0x1411e11e7: imul r11, rdx
    r11 = t7;

    // 0x1411e11f5: mov rsi, r12
    rsi = v4624;

    // 0x1411e11f8: xor rsi, rdx
    rsi = t8;

    // 0x1411e11fb: imul rsi, rdx
    rsi = t9;

    // 0x1411e11ff: mov rcx, rsi
    rcx = v4698;

    // 0x1411e1202: shr rcx, 0x3c
    rcx = t10;

    // 0x1411e1206: mov r8, rsi
    r8 = v4698;

    // 0x1411e1209: shr r8, 0x20
    r8 = t11;

    // 0x1411e120d: shr r8, cl
    r8 = t12;

    // 0x1411e1210: xor r8, rsi
    r8 = t13;

    // 0x1411e1213: imul r8, rdx
    r8 = t14;

    // 0x1411e1217: xor r8, r11
    r8 = t15;

    // 0x1411e1224: mov r10, r12
    r10 = v4624;

    // 0x1411e1227: xor r10, rdi
    r10 = t16;

    // 0x1411e122a: imul r10, rdi
    r10 = t17;

    // 0x1411e122e: mov rcx, r10
    rcx = v4756;

    // 0x1411e1231: shr rcx, 0x3c
    rcx = t18;

    // 0x1411e1235: mov rdx, r10
    rdx = v4756;

    // 0x1411e1238: shr rdx, 0x20
    rdx = t19;

    // 0x1411e123c: shr rdx, cl
    rdx = t20;

    // 0x1411e1249: add rsi, r8
    rsi = t21;

    // 0x1411e124c: xor rdx, r10
    rdx = t22;

    // 0x1411e124f: imul rdx, rdi
    rdx = t23;

    // 0x1411e1253: xor rdx, r11
    rdx = t24;

    // 0x1411e1260: mov r8, r12
    r8 = v4624;

    // 0x1411e1263: xor r8, rdi
    r8 = t25;

    // 0x1411e1266: imul r8, rdi
    r8 = t26;

    // 0x1411e126a: mov rcx, r8
    rcx = v4824;

    // 0x1411e126d: shr rcx, 0x3c
    rcx = t27;

    // 0x1411e1271: mov r10, r8
    r10 = v4824;

    // 0x1411e1274: shr r10, 0x20
    r10 = t28;

    // 0x1411e1278: shr r10, cl
    r10 = t29;

    // 0x1411e1285: xor rcx, rdx
    rcx = t30;

    // 0x1411e1288: mov rdx, rcx
    rdx = v4855;

    // 0x1411e1292: xor r10, r8
    r10 = t31;

    // 0x1411e1295: imul r10, rdi
    r10 = t32;

    // 0x1411e1299: xor r10, r11
    r10 = t33;

    // 0x1411e12a6: xor rcx, r10
    rcx = t34;

    // 0x1411e12b3: or rcx, rdx
    rcx = t35;

    // 0x1411e12b6: sete r15b
    r15 = t36;

    // 0x1411e12c4: mov rdi, r12
    rdi = v4624;

    // 0x1411e12c7: xor rdi, rdx
    rdi = t37;

    // 0x1411e12ca: imul rdi, rdx
    rdi = t38;

    // 0x1411e12ce: mov rcx, rdi
    rcx = v4940;

    // 0x1411e12d1: shr rcx, 0x3c
    rcx = t39;

    // 0x1411e12d5: mov r8, rdi
    r8 = v4940;

    // 0x1411e12d8: shr r8, 0x20
    r8 = t40;

    // 0x1411e12dc: shr r8, cl
    r8 = t41;

    // 0x1411e12ed: xor r8, rdi
    r8 = t42;

    // 0x1411e12f0: imul r8, rdx
    r8 = t43;

    // 0x1411e12f4: xor r8, r11
    r8 = t44;

    // 0x1411e1303: xor rcx, r8
    rcx = t45;

    // 0x1411e130d: sete al
    rax = t46;

    // 0x1411e1310: mov r8, rax
    r8 = v5027;

    // 0x1411e131d: mov rdi, rbx
    rdi = v4347;

    // 0x1411e1320: mov rdx, rbx
    rdx = v4347;

    // 0x1411e1323: xor rdx, rax
    rdx = v5031;

    // 0x1411e132a: mov rcx, rdx
    rcx = v5044;

    // 0x1411e1331: mov rbx, rdx
    rbx = v5044;

    // 0x1411e133b: and r8d, r15d
    r8 = t47;

    // 0x1411e133e: mov r9, r8
    r9 = v5074;

    // 0x1411e1356: mov rdx, rdi
    rdx = v5033;

    // 0x1411e1359: mov r8, rdi
    r8 = v5033;

    // 0x1411e135c: xor rdx, rax
    rdx = v5105;

    // 0x1411e1363: mov rcx, rdx
    rcx = v5118;

    // 0x1411e136a: mov rdi, rdx
    rdi = v5118;

    // 0x1411e1395: mov rdi, r8
    rdi = v5109;

    // 0x1411e1398: mov r10, r8
    r10 = v5109;

    // 0x1411e139b: xor rdi, rdx
    rdi = v5174;

    // 0x1411e13a2: mov rcx, rdi
    rcx = v5187;

    // 0x1411e13a9: mov r8, rdi
    r8 = v5187;

    // 0x1411e13ca: mov rdx, rcx
    rdx = v5236;

    // 0x1411e13cd: imul rsi, r9
    rsi = t48;

    // 0x1411e13d1: mov rcx, r13
    rcx = v4145;

    // 0x1411e13e0: mov r12, r13
    r12 = v4145;

    // 0x1411e13f7: sub r9, rsi
    r9 = t49;

    // 0x1411e13fa: imul r9, rdi
    r9 = v5288;

    // 0x1411e1415: mov rdi, r10
    rdi = v5178;

    // 0x1411e1418: xor rdi, rdx
    rdi = v5320;

    // 0x1411e141f: mov rcx, rdi
    rcx = v5331;

    // 0x1411e1426: mov r8, rdi
    r8 = v5331;

    // 0x1411e1466: mov rdi, r10
    rdi = v5178;

    // 0x1411e1469: xor rdi, rdx
    rdi = v5416;

    // 0x1411e1470: mov rcx, rdi
    rcx = v5427;

    // 0x1411e1477: mov r8, rdi
    r8 = v5427;

    // 0x1411e148e: add r9, rsi
    r9 = t50;

    // 0x1411e1491: sub r8, r9
    r8 = t51;

    // 0x1411e149e: add r13, r8
    r13 = t52;

    // 0x1411e14af: sub rbx, r9
    rbx = t53;

    // 0x1411e14b2: sub rbx, r13
    rbx = v5513;

    // 0x1411e14bf: mov r10, qword ptr [rbp - 0x30]
    r10 = v4130;

    // 0x1411e14c3: mov rdx, r10
    rdx = v5531;

    // 0x1411e14cd: mov rcx, rdx
    rcx = v5542;

    // 0x1411e14d4: mov rsi, rdx
    rsi = v5542;

    // 0x1411e14e8: mov r8, r10
    r8 = v5531;

    // 0x1411e14eb: mov r14, r10
    r14 = v5531;

    // 0x1411e14f5: mov rcx, r8
    rcx = v5584;

    // 0x1411e14fc: mov r10, r8
    r10 = v5584;

    // 0x1411e1524: mov r15, rax
    r15 = v5644;

    // 0x1411e1538: mov rdx, r14
    rdx = v5575;

    // 0x1411e1542: mov rcx, rdx
    rcx = v5675;

    // 0x1411e1549: mov rdi, rdx
    rdi = v5675;

    // 0x1411e1571: mov r8, qword ptr [rbp - 0x10]
    r8 = v3511;

    // 0x1411e1586: mov rax, r15
    rax = v5651;

    // 0x1411e159a: mov rdx, r14
    rdx = v5575;

    // 0x1411e15a4: mov rcx, rdx
    rcx = v5792;

    // 0x1411e15ab: mov rdi, rdx
    rdi = v5792;

    // 0x1411e15db: mov rdi, rax
    rdi = v5873;

    // 0x1411e15e8: mov rdx, r14
    rdx = v5575;

    // 0x1411e15f2: mov rcx, rdx
    rcx = v5888;

    // 0x1411e15f9: mov r10, rdx
    r10 = v5888;

    // 0x1411e1609: mov r15, rdi
    r15 = v5919;

    // 0x1411e161d: mov rdx, r10
    rdx = v5939;

    // 0x1411e1620: sub rdx, r9
    rdx = t54;

    // 0x1411e1623: sub rdx, r13
    rdx = v5959;

    // 0x1411e1626: sub rdx, rbx
    rdx = v5967;

    // 0x1411e1633: mov rax, qword ptr [rbp - 0x50]
    rax = v3640;

    // 0x1411e1637: xor rax, rsi
    rax = v5983;

    // 0x1411e163e: mov rcx, rax
    rcx = v5994;

    // 0x1411e1645: mov rdi, rax
    rdi = v5994;

    // 0x1411e1648: mov r10, rax
    r10 = v5994;

    // 0x1411e165c: add rax, rdx
    rax = t55;

    // 0x1411e165f: mov r12, qword ptr [rbp - 0x48]
    r12 = v3922;

    // 0x1411e1675: sub rdi, r9
    rdi = t56;

    // 0x1411e1678: sub rdi, r13
    rdi = v6066;

    // 0x1411e167b: sub rdi, rbx
    rdi = v6074;

    // 0x1411e167e: sub rdi, rax
    rdi = v6082;

    // 0x1411e168b: add rcx, rdi
    rcx = t57;

    // 0x1411e168e: add r9, qword ptr [rbp - 0x90]
    r9 = t58;

    // 0x1411e1695: add r9, r13
    r9 = v6108;

    // 0x1411e1698: add r9, rbx
    r9 = v6116;

    // 0x1411e169b: add r9, rax
    r9 = v6124;

    // 0x1411e16a2: add r9, rcx
    r9 = v6132;

    // 0x1411e16a9: mov r9, r11
    r9 = v5456;

    // 0x1411e16ac: or r9, qword ptr [rbp - 0xa0]
    r9 = v5268;

    // 0x1411e16b3: mov rdx, qword ptr [rbp - 0x68]
    rdx = v2833;

    // 0x1411e16bf: mov r10, qword ptr [rbp - 0xe0]
    r10 = v3984;

    // 0x1411e16c6: mov r11, r10
    r11 = v6191;

    // 0x1411e16cc: mov rcx, qword ptr [rbp - 0x38]
    rcx = v2805;

    // 0x1411e16d0: mov rsi, rcx
    rsi = v6202;

    // 0x1411e16d3: sub rsi, r11
    rsi = t59;

    // 0x1411e16d6: mov r14, qword ptr [rbp - 0x20]
    r14 = v5074;

    // 0x1411e16da: mov rax, r14
    rax = v6214;

    // 0x1411e16dd: imul rax, rsi
    rax = t60;

    // 0x1411e16e1: add r11, rax
    r11 = t61;

    // 0x1411e16e4: mov r13, qword ptr [rbp - 0x100]
    r13 = v2913;

    // 0x1411e16eb: mov rbx, r13
    rbx = v6230;

    // 0x1411e16ee: sub rbx, r11
    rbx = t62;

    // 0x1411e16f1: imul rbx, r9
    rbx = v6234;

    // 0x1411e16f9: add rax, rbx
    rax = t63;

    // 0x1411e16fc: sub rsi, rax
    rsi = t64;

    // 0x1411e1709: imul rax, rcx
    rax = t65;

    // 0x1411e170d: sub rax, r11
    rax = t66;

    // 0x1411e1718: mov rdx, r10
    rdx = v6191;

    // 0x1411e171e: sub rdx, r11
    rdx = t67;

    // 0x1411e1721: lea rcx, [r11 + rbx]
    rcx = t68;

    // 0x1411e1725: sub rax, rbx
    rax = t69;

    // 0x1411e1728: sub rdx, rbx
    rdx = t70;

    // 0x1411e172b: mov rbx, qword ptr [rbp - 0x18]
    rbx = v5753;

    // 0x1411e1733: add rcx, rax
    rcx = v6321;

    // 0x1411e1736: sub rsi, rax
    rsi = v6265;

    // 0x1411e1739: sub rdx, rax
    rdx = v6331;

    // 0x1411e1740: add rcx, rsi
    rcx = v6345;

    // 0x1411e1743: sub rdx, rsi
    rdx = v6361;

    // 0x1411e174a: add rdx, rcx
    rdx = v6373;

    // 0x1411e175b: mov rdi, qword ptr [rbp - 0x40]
    rdi = v3015;

    // 0x1411e175f: mov rdx, rdi
    rdx = v6414;

    // 0x1411e1762: and rdx, r8
    rdx = t71;

    // 0x1411e1765: add rdx, rdx
    rdx = t72;

    // 0x1411e1768: lea rax, [rdi + r8]
    rax = t73;

    // 0x1411e176c: mov rsi, rax
    rsi = v6433;

    // 0x1411e176f: sub rax, rdx
    rax = t74;

    // 0x1411e177c: and rsi, rcx
    rsi = t75;

    // 0x1411e177f: mov r11, rdi
    r11 = v6414;

    // 0x1411e1782: shr r11, 0x27
    r11 = t76;

    // 0x1411e1786: mov rdx, rdi
    rdx = v6414;

    // 0x1411e1789: shr rdx, 0x26
    rdx = t77;

    // 0x1411e178d: and edx, 0x6120c6
    rdx = t78;

    // 0x1411e1793: and rax, rcx
    rax = t79;

    // 0x1411e179b: seta dil
    rdi = t80;

    // 0x1411e179f: or edi, edx
    rdi = t81;

    // 0x1411e17a4: adc r11d, 0
    r11 = t82;

    // 0x1411e17a8: sub r11d, edi
    r11 = t83;

    // 0x1411e17ab: add r11d, 0x1309063
    r11 = t84;

    // 0x1411e17b2: shl r11, 0x27
    r11 = t85;

    // 0x1411e17b6: or r11, rax
    r11 = t86;

    // 0x1411e17b9: mov rcx, qword ptr [rbp - 0x60]
    rcx = v2818;

    // 0x1411e17bd: sub rcx, r11
    rcx = t87;

    // 0x1411e17c0: or r9, r14
    r9 = t88;

    // 0x1411e17c3: mov r14, r9
    r14 = v6571;

    // 0x1411e17c6: or r14, rbx
    r14 = v6578;

    // 0x1411e17d0: or r14, r15
    r14 = v6580;

    // 0x1411e17d3: imul rcx, r14
    rcx = t89;

    // 0x1411e17d7: mov rax, qword ptr [rbp - 0x28]
    rax = v3002;

    // 0x1411e17db: sub rax, r11
    rax = t90;

    // 0x1411e17e2: mov rdi, rax
    rdi = v6611;

    // 0x1411e17e5: sub rdi, rcx
    rdi = t91;

    // 0x1411e17e8: add rcx, r11
    rcx = t92;

    // 0x1411e17f3: add rdi, rcx
    rdi = v6640;

    // 0x1411e1804: imul rax, r13
    rax = t93;

    // 0x1411e1808: mov rcx, qword ptr [rbp - 0x38]
    rcx = v2805;

    // 0x1411e180c: sub r13, rcx
    r13 = t94;

    // 0x1411e180f: imul r9, r13
    r9 = t95;

    // 0x1411e1813: sub rax, rcx
    rax = t96;

    // 0x1411e1816: add rcx, r9
    rcx = t97;

    // 0x1411e1819: sub rax, r9
    rax = t98;

    // 0x1411e181c: sub r13, r9
    r13 = t99;

    // 0x1411e1823: add rcx, rax
    rcx = v6710;

    // 0x1411e1826: sub r13, rax
    r13 = v6726;

    // 0x1411e1829: or r15, r12
    r15 = v6037;

    // 0x1411e1834: add r13, rcx
    r13 = v6738;

    // 0x1411e1845: mov rbx, r10
    rbx = v6191;

    // 0x1411e1848: mov rax, r10
    rax = v6191;

    // 0x1411e184b: mov rdx, qword ptr [rbp - 0x108]
    rdx = v2948;

    // 0x1411e1852: or rax, rdx
    rax = t100;

    // 0x1411e1855: lea rcx, [r10 + rdx]
    rcx = t101;

    // 0x1411e1859: mov r10, rcx
    r10 = v6806;

    // 0x1411e185c: sub rcx, rax
    rcx = t102;

    // 0x1411e186c: lea r8, [rax + rdx]
    r8 = t103;

    // 0x1411e1870: imul r8, r14
    r8 = t104;

    // 0x1411e187e: mov r9, rdx
    r9 = v6797;

    // 0x1411e1881: and r9, r12
    r9 = t105;

    // 0x1411e1884: and r10, r12
    r10 = t106;

    // 0x1411e1887: mov rdi, rbx
    rdi = v6793;

    // 0x1411e188e: shr rdx, 0x23
    rdx = t107;

    // 0x1411e1894: or esi, edx
    rsi = t108;

    // 0x1411e1899: adc edi, edx
    rdi = t109;

    // 0x1411e189b: and rcx, r12
    rcx = t110;

    // 0x1411e18a1: sbb edi, esi
    rdi = t111;

    // 0x1411e18a3: shl rdi, 0x23
    rdi = t112;

    // 0x1411e18a7: or rdi, rcx
    rdi = t113;

    // 0x1411e18aa: add rax, rdi
    rax = t114;

    // 0x1411e18ad: sub rax, r8
    rax = t115;

    // 0x1411e18b0: add r8, r15
    r8 = t116;

    // 0x1411e18bd: add r15, r8
    r15 = t117;

    // 0x1411e18c0: mov r10, qword ptr [rbp - 0x48]
    r10 = v6037;

    // 0x1411e18c8: add r15, rax
    r15 = v6959;

    // 0x1411e18cb: mov rax, rbx
    rax = v6793;

    // 0x1411e190c: mov rcx, qword ptr [rbp - 0x128]
    rcx = v2963;

    // 0x1411e1913: sub rcx, r8
    rcx = t118;

    // 0x1411e1916: imul rcx, r14
    rcx = t119;

    // 0x1411e191a: sub rdi, r8
    rdi = t120;

    // 0x1411e191d: sub rdi, rcx
    rdi = t121;

    // 0x1411e1924: add rdi, rcx
    rdi = v7092;

    // 0x1411e1927: add rdi, r8
    rdi = t122;

    // 0x1411e192a: mov rax, qword ptr [rbp - 0x70]
    rax = v2976;

    // 0x1411e1942: mov rcx, qword ptr [rbp - 0x118]
    rcx = v3268;

    // 0x1411e194d: mov rbx, qword ptr [rbp - 0x20]
    rbx = v5074;

    // 0x1411e1951: imul rbx, rax
    rbx = t123;

    // 0x1411e1955: sub rcx, rbx
    rcx = t124;

    // 0x1411e1958: add rcx, qword ptr [rbp - 0xf8]
    rcx = t125;

    // 0x1411e195f: imul rcx, qword ptr [rbp - 0x10]
    rcx = v7176;

    // 0x1411e1964: mov rsi, qword ptr [rbp - 0x38]
    rsi = v6754;

    // 0x1411e1968: or rsi, qword ptr [rbp - 0x18]
    rsi = v5753;

    // 0x1411e196c: sub rax, rbx
    rax = t126;

    // 0x1411e196f: sub rax, rcx
    rax = t127;

    // 0x1411e1976: add rbx, qword ptr [rbp - 0x88]
    rbx = t128;

    // 0x1411e197d: add rbx, rcx
    rbx = t129;

    // 0x1411e1980: add rbx, rax
    rbx = v7225;

    // 0x1411e1983: mov r8, qword ptr [rbp - 0x120]
    r8 = v2989;

    // 0x1411e198a: mov r12, qword ptr [rbp - 0x40]
    r12 = v3015;

    // 0x1411e198e: sub r8, r12
    r8 = t130;

    // 0x1411e1991: or r14, r10
    r14 = v6598;

    // 0x1411e1994: imul r8, r14
    r8 = t131;

    // 0x1411e1998: imul r14, qword ptr [rbp - 0x28]
    r14 = t132;

    // 0x1411e199d: add r14, r11
    r14 = t133;

    // 0x1411e19a0: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v5009;

    // 0x1411e19a7: or rcx, qword ptr [rbp - 0xe8]
    rcx = t134;

    // 0x1411e19c7: add r8, r12
    r8 = t135;

    // 0x1411e19ca: mov r11, qword ptr [rbp - 0x30]
    r11 = v4130;

    // 0x1411e19ce: sub r11, r12
    r11 = t136;

    // 0x1411e19d1: or rcx, qword ptr [rbp - 0xf0]
    rcx = t137;

    // 0x1411e19d8: setne cl
    rcx = t138;

    // 0x1411e19db: mov rax, qword ptr [rbp - 0xc8]
    rax = v5394;

    // 0x1411e19ed: mov rax, qword ptr [rbp - 0xa8]
    rax = v5855;

    // 0x1411e1a0f: mov rax, qword ptr [rbp - 0x58]
    rax = v6144;

    // 0x1411e1a13: lea rax, [rdx + rax + 0x2beac]
    rax = t139;

    // 0x1411e1a1f: mov r12, qword ptr [rbp - 0x130]
    r12 = v2673;

    // 0x1411e1a2a: mov rax, qword ptr [rbp - 0x50]
    rax = v6393;

    // 0x1411e1a33: mov rax, qword ptr [rbp - 0x60]
    rax = v6663;

    // 0x1411e1a69: setne bl
    rbx = t140;

    // 0x1411e1a6c: or bl, r9b
    rbx = t140;

    // 0x1411e1a6f: and cl, r10b
    rcx = t141;

    // 0x1411e1a72: and cl, sil
    rcx = t142;

    // 0x1411e1a78: movzx ecx, cl
    rcx = t143;

    // 0x1411e1a7b: and ecx, esi
    rcx = t144;

    // 0x1411e1a7d: mov r10, qword ptr [rbp - 0x48]
    r10 = v6037;

    // 0x1411e1a81: or ecx, r10d
    rcx = t144;

    // 0x1411e1a84: imul rcx, r11
    rcx = t145;

    // 0x1411e1a88: add rcx, qword ptr [rbp - 0x40]
    rcx = t146;

    // 0x1411e1ab6: mov rax, qword ptr [rbp - 0x98]
    rax = v5926;

    // 0x1411e1ac1: add rsi, rcx
    rsi = v7580;

    // 0x1411e1ad6: mov r9, qword ptr [rbp - 0x20]
    r9 = v5074;

    // 0x1411e1ada: imul rcx, r9
    rcx = t147;

    // 0x1411e1ae8: add rsi, rcx
    rsi = t148;

    // 0x1411e1aeb: imul rsi, qword ptr [rbp - 0x10]
    rsi = v7623;

    // 0x1411e1af0: sub rcx, rsi
    rcx = t149;

    // 0x1411e1afd: add rdi, rcx
    rdi = t150;

    // 0x1411e1b05: sub rcx, rdi
    rcx = v7635;

    // 0x1411e1b08: add rdx, rcx
    rdx = t151;

    // 0x1411e1b19: imul r9, r8
    r9 = t152;

    // 0x1411e1b1d: sub rcx, rdx
    rcx = v7657;

    // 0x1411e1b20: add rcx, r8
    rcx = t153;

    // 0x1411e1b27: add r9, qword ptr [rbp - 0x80]
    r9 = t154;

    // 0x1411e1b2b: add r9, rsi
    r9 = t155;

    // 0x1411e1b2e: add r9, rdi
    r9 = v7711;

    // 0x1411e1b31: add r9, rdx
    r9 = v7719;

    // 0x1411e1b34: add r9, rcx
    r9 = v7727;

    // 0x1411e1b41: add rcx, r9
    rcx = t156;

    // 0x1411e1b44: add rcx, qword ptr [rbp - 0x28]
    rcx = t157;

    // 0x1411e1b4f: pop rbp
    rbp = v2057;

    // 0x1403b0530: mov rsp, r12
    rsp = v7394;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7407;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7420;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v6776;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v6973;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v7124;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7233;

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
    rbx = v7316;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v7268;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7549;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1403b0540: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t158;
    *(uint8_t*)0x7fff001fee4e = t159;
    *(uint8_t*)0x7fff001fee4d = t160;
    *(uint8_t*)0x7fff001fee4c = t161;
    *(uint8_t*)0x7fff001fee4b = t162;
    *(uint8_t*)0x7fff001fee4a = t163;
    *(uint8_t*)0x7fff001fee49 = t164;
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
    *(uint8_t*)0x7fff001fee77 = t165;
    *(uint8_t*)0x7fff001fee76 = t166;
    *(uint8_t*)0x7fff001fee75 = t167;
    *(uint8_t*)0x7fff001fee74 = t168;
    *(uint8_t*)0x7fff001fee73 = t169;
    *(uint8_t*)0x7fff001fee72 = t170;
    *(uint8_t*)0x7fff001fee71 = t171;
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
    *(uint8_t*)0x7fff001fee97 = t172;
    *(uint8_t*)0x7fff001fee96 = t173;
    *(uint8_t*)0x7fff001fee95 = t174;
    *(uint8_t*)0x7fff001fee94 = t175;
    *(uint8_t*)0x7fff001fee93 = t176;
    *(uint8_t*)0x7fff001fee92 = t177;
    *(uint8_t*)0x7fff001fee91 = t178;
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
    *(uint8_t*)0x7fff001feecf = t179;
    *(uint8_t*)0x7fff001feece = t180;
    *(uint8_t*)0x7fff001feecd = t181;
    *(uint8_t*)0x7fff001feecc = t182;
    *(uint8_t*)0x7fff001feecb = t183;
    *(uint8_t*)0x7fff001feeca = t184;
    *(uint8_t*)0x7fff001feec9 = t185;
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
    *(uint8_t*)0x7fff001fee27 = t186;
    *(uint8_t*)0x7fff001fee26 = t187;
    *(uint8_t*)0x7fff001fee25 = t188;
    *(uint8_t*)0x7fff001fee24 = t189;
    *(uint8_t*)0x7fff001fee23 = t190;
    *(uint8_t*)0x7fff001fee22 = t191;
    *(uint8_t*)0x7fff001fee21 = t192;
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
    *(uint8_t*)0x7fff001fef2f = t193;
    *(uint8_t*)0x7fff001fef2e = t194;
    *(uint8_t*)0x7fff001fef2d = t195;
    *(uint8_t*)0x7fff001fef2c = t196;
    *(uint8_t*)0x7fff001fef2b = t197;
    *(uint8_t*)0x7fff001fef2a = t198;
    *(uint8_t*)0x7fff001fef29 = t199;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t200;
    *(uint8_t*)0x7fff001fef3e = t201;
    *(uint8_t*)0x7fff001fef3d = t202;
    *(uint8_t*)0x7fff001fef3c = t203;
    *(uint8_t*)0x7fff001fef3b = t204;
    *(uint8_t*)0x7fff001fef3a = t205;
    *(uint8_t*)0x7fff001fef39 = t206;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t207;
    *(uint8_t*)0x7fff001fef46 = t208;
    *(uint8_t*)0x7fff001fef45 = t209;
    *(uint8_t*)0x7fff001fef44 = t210;
    *(uint8_t*)0x7fff001fef43 = t211;
    *(uint8_t*)0x7fff001fef42 = t212;
    *(uint8_t*)0x7fff001fef41 = t213;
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
    *(uint8_t*)0x7fff001fef67 = t214;
    *(uint8_t*)0x7fff001fef66 = t215;
    *(uint8_t*)0x7fff001fef65 = t216;
    *(uint8_t*)0x7fff001fef64 = t217;
    *(uint8_t*)0x7fff001fef63 = t218;
    *(uint8_t*)0x7fff001fef62 = t219;
    *(uint8_t*)0x7fff001fef61 = t220;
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
    *(uint8_t*)0x7fff001fef97 = t221;
    *(uint8_t*)0x7fff001fef96 = t222;
    *(uint8_t*)0x7fff001fef95 = t223;
    *(uint8_t*)0x7fff001fef94 = t224;
    *(uint8_t*)0x7fff001fef93 = t225;
    *(uint8_t*)0x7fff001fef92 = t226;
    *(uint8_t*)0x7fff001fef91 = t227;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t228;
    *(uint8_t*)0x7fff001fef9e = t229;
    *(uint8_t*)0x7fff001fef9d = t230;
    *(uint8_t*)0x7fff001fef9c = t231;
    *(uint8_t*)0x7fff001fef9b = t232;
    *(uint8_t*)0x7fff001fef9a = t233;
    *(uint8_t*)0x7fff001fef99 = t234;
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
    *(uint8_t*)0x7fff001fefb7 = t235;
    *(uint8_t*)0x7fff001fefb6 = t236;
    *(uint8_t*)0x7fff001fefb5 = t237;
    *(uint8_t*)0x7fff001fefb4 = t238;
    *(uint8_t*)0x7fff001fefb3 = t239;
    *(uint8_t*)0x7fff001fefb2 = t240;
    *(uint8_t*)0x7fff001fefb1 = t241;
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

    // 0x1403c40d6: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1426131d2: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1426131e3: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1411e0b64: push rbp
    *(uint8_t*)0x7fff001fee37 = t214;
    *(uint8_t*)0x7fff001fee36 = t215;
    *(uint8_t*)0x7fff001fee35 = t216;
    *(uint8_t*)0x7fff001fee34 = t217;
    *(uint8_t*)0x7fff001fee33 = t218;
    *(uint8_t*)0x7fff001fee32 = t219;
    *(uint8_t*)0x7fff001fee31 = t220;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1411e0b73: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0x43;
    *(uint8_t*)0x7fff001feda6 = 0x6e;
    *(uint8_t*)0x7fff001feda5 = 0xea;
    *(uint8_t*)0x7fff001feda4 = 0x39;
    *(uint8_t*)0x7fff001feda3 = 0x2f;
    *(uint8_t*)0x7fff001feda2 = 0xc1;
    *(uint8_t*)0x7fff001feda1 = 0x95;
    *(uint64_t*)0x7fff001feda0 = v2792;

    // 0x1411e0b7f: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t242;
    *(uint8_t*)0x7fff001fedfe = t243;
    *(uint8_t*)0x7fff001fedfd = t244;
    *(uint8_t*)0x7fff001fedfc = t245;
    *(uint8_t*)0x7fff001fedfb = t246;
    *(uint8_t*)0x7fff001fedfa = t247;
    *(uint8_t*)0x7fff001fedf9 = t248;
    *(uint64_t*)0x7fff001fedf8 = v2805;

    // 0x1411e0b88: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t249;
    *(uint8_t*)0x7fff001fedd6 = t250;
    *(uint8_t*)0x7fff001fedd5 = t251;
    *(uint8_t*)0x7fff001fedd4 = t252;
    *(uint8_t*)0x7fff001fedd3 = t253;
    *(uint8_t*)0x7fff001fedd2 = t254;
    *(uint8_t*)0x7fff001fedd1 = t255;
    *(uint64_t*)0x7fff001fedd0 = v2818;

    // 0x1411e0bb3: cmp r15, rax
    *(bytes<0>*)<sym> = 0x1f36ffc07cd3dfc1;

    // 0x1411e0bb6: setb byte ptr [rbp - 3]
    *(uint8_t*)0x7fff001fee2d = 0x0;

    // 0x1411e0bc6: cmp r15, rax
    *(bytes<0>*)<sym> = 0x1f36ffc07cd3dfc2;

    // 0x1411e0bf8: mov qword ptr [rbp - 0x100], r11
    *(uint8_t*)0x7fff001fed37 = t256;
    *(uint8_t*)0x7fff001fed36 = t257;
    *(uint8_t*)0x7fff001fed35 = t258;
    *(uint8_t*)0x7fff001fed34 = t259;
    *(uint8_t*)0x7fff001fed33 = t260;
    *(uint8_t*)0x7fff001fed32 = t261;
    *(uint8_t*)0x7fff001fed31 = t262;
    *(uint64_t*)0x7fff001fed30 = v2913;

    // 0x1411e0c14: mov qword ptr [rbp - 0x108], r9
    *(uint8_t*)0x7fff001fed2f = t263;
    *(uint8_t*)0x7fff001fed2e = t264;
    *(uint8_t*)0x7fff001fed2d = t265;
    *(uint8_t*)0x7fff001fed2c = t266;
    *(uint8_t*)0x7fff001fed2b = t267;
    *(uint8_t*)0x7fff001fed2a = t268;
    *(uint8_t*)0x7fff001fed29 = t269;
    *(uint64_t*)0x7fff001fed28 = v2948;

    // 0x1411e0c2b: mov qword ptr [rbp - 0x128], rsi
    *(uint8_t*)0x7fff001fed0f = t270;
    *(uint8_t*)0x7fff001fed0e = t271;
    *(uint8_t*)0x7fff001fed0d = t272;
    *(uint8_t*)0x7fff001fed0c = t273;
    *(uint8_t*)0x7fff001fed0b = t274;
    *(uint8_t*)0x7fff001fed0a = t275;
    *(uint8_t*)0x7fff001fed09 = t276;
    *(uint64_t*)0x7fff001fed08 = v2963;

    // 0x1411e0c3a: mov qword ptr [rbp - 0x70], rsi
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v2976;

    // 0x1411e0c46: mov qword ptr [rbp - 0x120], rdi
    *(uint8_t*)0x7fff001fed17 = t277;
    *(uint8_t*)0x7fff001fed16 = t278;
    *(uint8_t*)0x7fff001fed15 = t279;
    *(uint8_t*)0x7fff001fed14 = t280;
    *(uint8_t*)0x7fff001fed13 = t281;
    *(uint8_t*)0x7fff001fed12 = t282;
    *(uint8_t*)0x7fff001fed11 = t283;
    *(uint64_t*)0x7fff001fed10 = v2989;

    // 0x1411e0c55: mov qword ptr [rbp - 0x28], rbx
    *(uint8_t*)0x7fff001fee0f = t284;
    *(uint8_t*)0x7fff001fee0e = t285;
    *(uint8_t*)0x7fff001fee0d = t286;
    *(uint8_t*)0x7fff001fee0c = t287;
    *(uint8_t*)0x7fff001fee0b = t288;
    *(uint8_t*)0x7fff001fee0a = t289;
    *(uint8_t*)0x7fff001fee09 = t290;
    *(uint64_t*)0x7fff001fee08 = v3002;

    // 0x1411e0c61: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001fedf7 = t291;
    *(uint8_t*)0x7fff001fedf6 = t292;
    *(uint8_t*)0x7fff001fedf5 = t293;
    *(uint8_t*)0x7fff001fedf4 = t294;
    *(uint8_t*)0x7fff001fedf3 = t295;
    *(uint8_t*)0x7fff001fedf2 = t296;
    *(uint8_t*)0x7fff001fedf1 = t297;
    *(uint64_t*)0x7fff001fedf0 = v3015;

    // 0x1411e0c6f: mov qword ptr [rsi + rdx], r11
    *(uint8_t*)0x7fff001fecf7 = t256;
    *(uint8_t*)0x7fff001fecf6 = t257;
    *(uint8_t*)0x7fff001fecf5 = t258;
    *(uint8_t*)0x7fff001fecf4 = t259;
    *(uint8_t*)0x7fff001fecf3 = t260;
    *(uint8_t*)0x7fff001fecf2 = t261;
    *(uint8_t*)0x7fff001fecf1 = t262;
    *(uint64_t*)0x7fff001fecf0 = v2913;

    // 0x1411e0ca7: mov qword ptr [rsi + rdx], r9
    *(uint8_t*)0x7fff001fecf7 = t263;
    *(uint8_t*)0x7fff001fecf6 = t264;
    *(uint8_t*)0x7fff001fecf5 = t265;
    *(uint8_t*)0x7fff001fecf4 = t266;
    *(uint8_t*)0x7fff001fecf3 = t267;
    *(uint8_t*)0x7fff001fecf2 = t268;
    *(uint8_t*)0x7fff001fecf1 = t269;
    *(uint64_t*)0x7fff001fecf0 = v2948;

    // 0x1411e0cdf: mov qword ptr [rsi + rdx], rbx
    *(uint8_t*)0x7fff001fecf7 = t284;
    *(uint8_t*)0x7fff001fecf6 = t285;
    *(uint8_t*)0x7fff001fecf5 = t286;
    *(uint8_t*)0x7fff001fecf4 = t287;
    *(uint8_t*)0x7fff001fecf3 = t288;
    *(uint8_t*)0x7fff001fecf2 = t289;
    *(uint8_t*)0x7fff001fecf1 = t290;
    *(uint64_t*)0x7fff001fecf0 = v3002;

    // 0x1411e0d0a: mov qword ptr [rbp - 0x78], r13
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x7f;
    *(uint8_t*)0x7fff001fedbc = 0xff;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x1f;
    *(uint8_t*)0x7fff001fedb9 = 0xf0;
    *(uint64_t*)0x7fff001fedb8 = v2938;

    // 0x1411e0d1b: mov qword ptr [rsi + rdx], rdi
    *(uint8_t*)0x7fff001fecf7 = t277;
    *(uint8_t*)0x7fff001fecf6 = t278;
    *(uint8_t*)0x7fff001fecf5 = t279;
    *(uint8_t*)0x7fff001fecf4 = t280;
    *(uint8_t*)0x7fff001fecf3 = t281;
    *(uint8_t*)0x7fff001fecf2 = t282;
    *(uint8_t*)0x7fff001fecf1 = t283;
    *(uint64_t*)0x7fff001fecf0 = v2989;

    // 0x1411e0d53: mov qword ptr [rbp - 0x118], rdx
    *(uint8_t*)0x7fff001fed1f = 0x45;
    *(uint8_t*)0x7fff001fed1e = 0x56;
    *(uint8_t*)0x7fff001fed1d = 0x34;
    *(uint8_t*)0x7fff001fed1c = 0x48;
    *(uint8_t*)0x7fff001fed1b = 0x6a;
    *(uint8_t*)0x7fff001fed1a = 0xf2;
    *(uint8_t*)0x7fff001fed19 = 0x43;
    *(uint64_t*)0x7fff001fed18 = v3268;

    // 0x1411e0d5d: mov qword ptr [rbp - 0x110], rdi
    *(uint8_t*)0x7fff001fed27 = 0x8d;
    *(uint8_t*)0x7fff001fed26 = 0xbd;
    *(uint8_t*)0x7fff001fed25 = 0x43;
    *(uint8_t*)0x7fff001fed24 = 0x44;
    *(uint8_t*)0x7fff001fed23 = 0x72;
    *(uint8_t*)0x7fff001fed22 = 0x26;
    *(uint8_t*)0x7fff001fed21 = 0x20;
    *(uint64_t*)0x7fff001fed20 = v3287;

    // 0x1411e0d78: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fedaf = 0xba;
    *(uint8_t*)0x7fff001fedae = 0xaa;
    *(uint8_t*)0x7fff001fedad = 0x4b;
    *(uint8_t*)0x7fff001fedac = 0xb6;
    *(uint8_t*)0x7fff001fedab = 0x95;
    *(uint8_t*)0x7fff001fedaa = 0x2d;
    *(uint8_t*)0x7fff001feda9 = 0xac;
    *(uint64_t*)0x7fff001feda8 = v3320;

    // 0x1411e0d7f: mov qword ptr [rcx + rdx], rsi
    *(uint64_t*)0x7fff001fecf0 = v3249;

    // 0x1411e0d83: mov qword ptr [rbp - 0x130], r12
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x7f;
    *(uint8_t*)0x7fff001fed04 = 0xff;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x1f;
    *(uint8_t*)0x7fff001fed01 = 0xee;
    *(uint64_t*)0x7fff001fed00 = v2673;

    // 0x1411e0db4: mov qword ptr [rbp - 0x18], r14
    *(uint64_t*)0x7fff001fee18 = v2877;

    // 0x1411e0de3: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v3454;

    // 0x1411e0df1: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xe479c401937cce57;

    // 0x1411e0df4: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x1;

    // 0x1411e0e04: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xe479c401937cce58;

    // 0x1411e0e07: mov qword ptr [rbp - 0x68], r15
    *(uint8_t*)0x7fff001fedcf = 0x76;
    *(uint8_t*)0x7fff001fedce = 0x21;
    *(uint8_t*)0x7fff001fedcd = 0x7f;
    *(uint8_t*)0x7fff001fedcc = 0x90;
    *(uint8_t*)0x7fff001fedcb = 0x90;
    *(uint8_t*)0x7fff001fedca = 0xcd;
    *(uint8_t*)0x7fff001fedc9 = 0xfe;
    *(uint64_t*)0x7fff001fedc8 = v2833;

    // 0x1411e0e0e: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v3511;

    // 0x1411e0e29: mov qword ptr [rbp - 0x80], r10
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x1;
    *(uint8_t*)0x7fff001fedb3 = 0x40;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x3d;
    *(uint64_t*)0x7fff001fedb0 = v3423;

    // 0x1411e0e30: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v3548;

    // 0x1411e0eb6: mov qword ptr [rbp - 0x50], r11
    *(uint64_t*)0x7fff001fede0 = v3640;

    // 0x1411e0ee9: mov qword ptr [rbp - 0x58], rdi
    *(uint64_t*)0x7fff001fedd8 = v3689;

    // 0x1411e0f40: mov qword ptr [rcx + r12], r11
    *(uint8_t*)0x7fff001fecf7 = 0xba;
    *(uint8_t*)0x7fff001fecf6 = 0xaa;
    *(uint8_t*)0x7fff001fecf5 = 0x4b;
    *(uint8_t*)0x7fff001fecf4 = 0xb6;
    *(uint8_t*)0x7fff001fecf3 = 0x95;
    *(uint8_t*)0x7fff001fecf2 = 0x2d;
    *(uint8_t*)0x7fff001fecf1 = 0xac;
    *(uint64_t*)0x7fff001fecf0 = v3866;

    // 0x1411e0f58: cmp r14, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1411e0f9d: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = 0xba;
    *(uint8_t*)0x7fff001fed56 = 0xaa;
    *(uint8_t*)0x7fff001fed55 = 0x4b;
    *(uint8_t*)0x7fff001fed54 = 0xb6;
    *(uint8_t*)0x7fff001fed53 = 0x95;
    *(uint8_t*)0x7fff001fed52 = 0x2d;
    *(uint8_t*)0x7fff001fed51 = 0xac;
    *(uint64_t*)0x7fff001fed50 = v3984;

    // 0x1411e0fee: mov qword ptr [rbp - 0x48], r8
    *(uint64_t*)0x7fff001fede8 = v3922;

    // 0x1411e101a: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0xba;
    *(uint8_t*)0x7fff001fee06 = 0xaa;
    *(uint8_t*)0x7fff001fee05 = 0x4b;
    *(uint8_t*)0x7fff001fee04 = 0xb6;
    *(uint8_t*)0x7fff001fee03 = 0x95;
    *(uint8_t*)0x7fff001fee02 = 0x2d;
    *(uint8_t*)0x7fff001fee01 = 0xac;
    *(uint64_t*)0x7fff001fee00 = v4130;

    // 0x1411e114a: cmp rdi, r8
    *(bytes<0>*)<sym> = v4452;

    // 0x1411e1153: cmp rdi, rsi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1411e1165: mov qword ptr [rbp - 0xf8], rdx
    *(uint8_t*)0x7fff001fed3f = 0x8c;
    *(uint8_t*)0x7fff001fed3e = 0x6;
    *(uint8_t*)0x7fff001fed3d = 0x26;
    *(uint8_t*)0x7fff001fed3c = 0xd6;
    *(uint8_t*)0x7fff001fed3b = 0x46;
    *(uint8_t*)0x7fff001fed3a = 0x2b;
    *(uint8_t*)0x7fff001fed39 = 0xe5;
    *(uint64_t*)0x7fff001fed38 = v4527;

    // 0x1411e128b: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = t298;
    *(uint8_t*)0x7fff001fed4e = t299;
    *(uint8_t*)0x7fff001fed4d = t300;
    *(uint8_t*)0x7fff001fed4c = t301;
    *(uint8_t*)0x7fff001fed4b = t302;
    *(uint8_t*)0x7fff001fed4a = t303;
    *(uint8_t*)0x7fff001fed49 = t304;
    *(uint64_t*)0x7fff001fed48 = v4855;

    // 0x1411e12a9: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = t305;
    *(uint8_t*)0x7fff001fed46 = t306;
    *(uint8_t*)0x7fff001fed45 = t307;
    *(uint8_t*)0x7fff001fed44 = t308;
    *(uint8_t*)0x7fff001fed43 = t309;
    *(uint8_t*)0x7fff001fed42 = t310;
    *(uint8_t*)0x7fff001fed41 = t311;
    *(uint64_t*)0x7fff001fed40 = v4895;

    // 0x1411e12e9: mov qword ptr [rcx + r9], rax
    *(uint8_t*)0x7fff001ff00f = 0x8c;
    *(uint8_t*)0x7fff001ff00e = 0x6;
    *(uint8_t*)0x7fff001ff00d = 0x26;
    *(uint8_t*)0x7fff001ff00c = 0xd6;
    *(uint8_t*)0x7fff001ff00b = 0x46;
    *(uint8_t*)0x7fff001ff00a = 0x2b;
    *(uint8_t*)0x7fff001ff009 = 0xe5;
    *(uint64_t*)0x7fff001ff008 = v4668;

    // 0x1411e1306: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = t312;
    *(uint8_t*)0x7fff001fed5e = t313;
    *(uint8_t*)0x7fff001fed5d = t314;
    *(uint8_t*)0x7fff001fed5c = t315;
    *(uint8_t*)0x7fff001fed5b = t316;
    *(uint8_t*)0x7fff001fed5a = t317;
    *(uint8_t*)0x7fff001fed59 = t318;
    *(uint64_t*)0x7fff001fed58 = v5009;

    // 0x1411e133b: and r8d, r15d
    *(bytes<0>*)<sym> = t319;

    // 0x1411e1341: mov qword ptr [rbp - 0x20], r8
    *(uint8_t*)0x7fff001fee17 = t320;
    *(uint8_t*)0x7fff001fee16 = t321;
    *(uint8_t*)0x7fff001fee15 = t322;
    *(uint8_t*)0x7fff001fee14 = t323;
    *(uint8_t*)0x7fff001fee13 = t324;
    *(uint8_t*)0x7fff001fee12 = t325;
    *(uint8_t*)0x7fff001fee11 = t326;
    *(uint64_t*)0x7fff001fee10 = v5074;

    // 0x1411e13da: mov byte ptr [rbp - 1], dil
    *(uint8_t*)0x7fff001fee2f = 0x1a;

    // 0x1411e13e6: mov qword ptr [rbp - 0xa0], rdi
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v5268;

    // 0x1411e1401: mov qword ptr [rbp - 0xd0], rdx
    *(uint8_t*)0x7fff001fed67 = 0xfd;
    *(uint8_t*)0x7fff001fed66 = 0xdf;
    *(uint8_t*)0x7fff001fed65 = 0x7f;
    *(uint8_t*)0x7fff001fed64 = 0x7f;
    *(uint8_t*)0x7fff001fed63 = 0xf9;
    *(uint8_t*)0x7fff001fed62 = 0xfd;
    *(uint8_t*)0x7fff001fed61 = 0xff;
    *(uint64_t*)0x7fff001fed60 = v5300;

    // 0x1411e144d: mov qword ptr [rbp - 0xc8], rdx
    *(uint8_t*)0x7fff001fed6f = 0xc8;
    *(uint8_t*)0x7fff001fed6e = 0x91;
    *(uint8_t*)0x7fff001fed6d = 0xfb;
    *(uint8_t*)0x7fff001fed6c = 0x44;
    *(uint8_t*)0x7fff001fed6b = 0x3e;
    *(uint8_t*)0x7fff001fed6a = 0xbc;
    *(uint8_t*)0x7fff001fed69 = 0xc;
    *(uint64_t*)0x7fff001fed68 = v5394;

    // 0x1411e1527: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = 0x8b;
    *(uint8_t*)0x7fff001fed7e = 0xd6;
    *(uint8_t*)0x7fff001fed7d = 0xb7;
    *(uint8_t*)0x7fff001fed7c = 0x65;
    *(uint8_t*)0x7fff001fed7b = 0xdf;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0xdd;
    *(uint64_t*)0x7fff001fed78 = v5644;

    // 0x1411e156a: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = 0xad;
    *(uint8_t*)0x7fff001fed76 = 0xbb;
    *(uint8_t*)0x7fff001fed75 = 0x37;
    *(uint8_t*)0x7fff001fed74 = 0x5a;
    *(uint8_t*)0x7fff001fed73 = 0xab;
    *(uint8_t*)0x7fff001fed72 = 0xd6;
    *(uint8_t*)0x7fff001fed71 = 0x3d;
    *(uint64_t*)0x7fff001fed70 = v5724;

    // 0x1411e157e: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5753;

    // 0x1411e15d1: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0x39;
    *(uint8_t*)0x7fff001fed8e = 0xf5;
    *(uint8_t*)0x7fff001fed8d = 0x9f;
    *(uint8_t*)0x7fff001fed8c = 0x7a;
    *(uint8_t*)0x7fff001fed8b = 0x86;
    *(uint8_t*)0x7fff001fed8a = 0x95;
    *(uint8_t*)0x7fff001fed89 = 0x53;
    *(uint64_t*)0x7fff001fed88 = v5855;

    // 0x1411e1616: mov qword ptr [rbp - 0xb0], r10
    *(uint8_t*)0x7fff001fed87 = 0x1d;
    *(uint8_t*)0x7fff001fed86 = 0x59;
    *(uint8_t*)0x7fff001fed85 = 0x7d;
    *(uint8_t*)0x7fff001fed84 = 0x1e;
    *(uint8_t*)0x7fff001fed83 = 0xfd;
    *(uint8_t*)0x7fff001fed82 = 0xf4;
    *(uint8_t*)0x7fff001fed81 = 0xf2;
    *(uint64_t*)0x7fff001fed80 = v5939;

    // 0x1411e16a5: mov qword ptr [rbp - 0x58], r9
    *(uint8_t*)0x7fff001feddf = t327;
    *(uint8_t*)0x7fff001fedde = t328;
    *(uint8_t*)0x7fff001feddd = t329;
    *(uint8_t*)0x7fff001feddc = t330;
    *(uint8_t*)0x7fff001feddb = t331;
    *(uint8_t*)0x7fff001fedda = t332;
    *(uint8_t*)0x7fff001fedd9 = t333;
    *(uint64_t*)0x7fff001fedd8 = v6144;

    // 0x1411e16f5: mov qword ptr [rbp - 0x10], r9
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6165;

    // 0x1411e174d: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = t334;
    *(uint8_t*)0x7fff001fede6 = t335;
    *(uint8_t*)0x7fff001fede5 = t336;
    *(uint8_t*)0x7fff001fede4 = t337;
    *(uint8_t*)0x7fff001fede3 = t338;
    *(uint8_t*)0x7fff001fede2 = t339;
    *(uint8_t*)0x7fff001fede1 = t340;
    *(uint64_t*)0x7fff001fede0 = v6393;

    // 0x1411e178d: and edx, 0x6120c6
    *(bytes<0>*)<sym> = t341;

    // 0x1411e1798: cmp rax, rsi
    *(bytes<0>*)<sym> = t342;

    // 0x1411e179f: or edi, edx
    *(bytes<0>*)<sym> = t343;

    // 0x1411e17a1: cmp rsi, r8
    *(bytes<0>*)<sym> = t344;

    // 0x1411e17a4: adc r11d, 0
    *(bytes<0>*)<sym> = t345;

    // 0x1411e17a8: sub r11d, edi
    *(bytes<0>*)<sym> = t346;

    // 0x1411e17ab: add r11d, 0x1309063
    *(bytes<0>*)<sym> = t347;

    // 0x1411e17c9: mov qword ptr [rbp - 0x98], r15
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v5926;

    // 0x1411e17de: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t348;
    *(uint8_t*)0x7fff001fee0e = t349;
    *(uint8_t*)0x7fff001fee0d = t350;
    *(uint8_t*)0x7fff001fee0c = t351;
    *(uint8_t*)0x7fff001fee0b = t352;
    *(uint8_t*)0x7fff001fee0a = t353;
    *(uint8_t*)0x7fff001fee09 = t354;
    *(uint64_t*)0x7fff001fee08 = v6611;

    // 0x1411e17eb: mov qword ptr [rbp - 0x48], r12
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v6037;

    // 0x1411e17f6: mov qword ptr [rbp - 0x60], rdi
    *(uint8_t*)0x7fff001fedd7 = t355;
    *(uint8_t*)0x7fff001fedd6 = t356;
    *(uint8_t*)0x7fff001fedd5 = t357;
    *(uint8_t*)0x7fff001fedd4 = t358;
    *(uint8_t*)0x7fff001fedd3 = t359;
    *(uint8_t*)0x7fff001fedd2 = t360;
    *(uint8_t*)0x7fff001fedd1 = t361;
    *(uint64_t*)0x7fff001fedd0 = v6663;

    // 0x1411e182c: mov qword ptr [rbp - 0x38], r15
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v6754;

    // 0x1411e1894: or esi, edx
    *(bytes<0>*)<sym> = t362;

    // 0x1411e1896: cmp r10, r9
    *(bytes<0>*)<sym> = t363;

    // 0x1411e1899: adc edi, edx
    *(bytes<0>*)<sym> = t364;

    // 0x1411e189e: cmp r10, rcx
    *(bytes<0>*)<sym> = t365;

    // 0x1411e18a1: sbb edi, esi
    *(bytes<0>*)<sym> = t366;

    // 0x1411e18ef: cmp rsi, r9
    *(bytes<0>*)<sym> = 0xffffffb6952dacc8;

    // 0x1411e18fc: cmp rsi, rbx
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x1411e1a1b: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t367;
    *(uint8_t*)0x7fff001fee0e = t368;
    *(uint8_t*)0x7fff001fee0d = t369;
    *(uint8_t*)0x7fff001fee0c = t370;
    *(uint8_t*)0x7fff001fee0b = t371;
    *(uint8_t*)0x7fff001fee0a = t372;
    *(uint8_t*)0x7fff001fee09 = t373;
    *(uint64_t*)0x7fff001fee08 = v7381;

    // 0x1411e1a26: mov qword ptr [r12], rax
    *(uint8_t*)0x7fff001fee47 = t367;
    *(uint8_t*)0x7fff001fee46 = t368;
    *(uint8_t*)0x7fff001fee45 = t369;
    *(uint8_t*)0x7fff001fee44 = t370;
    *(uint8_t*)0x7fff001fee43 = t371;
    *(uint8_t*)0x7fff001fee42 = t372;
    *(uint8_t*)0x7fff001fee41 = t373;
    *(uint64_t*)0x7fff001fee40 = v7381;

    // 0x1411e1a2e: mov qword ptr [r12 + 8], rax
    *(uint8_t*)0x7fff001fee4f = t374;
    *(uint8_t*)0x7fff001fee4e = t375;
    *(uint8_t*)0x7fff001fee4d = t376;
    *(uint8_t*)0x7fff001fee4c = t377;
    *(uint8_t*)0x7fff001fee4b = t378;
    *(uint8_t*)0x7fff001fee4a = t379;
    *(uint8_t*)0x7fff001fee49 = t380;
    *(uint64_t*)0x7fff001fee48 = v7407;

    // 0x1411e1a37: mov qword ptr [r12 + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t381;
    *(uint8_t*)0x7fff001fee76 = t382;
    *(uint8_t*)0x7fff001fee75 = t383;
    *(uint8_t*)0x7fff001fee74 = t384;
    *(uint8_t*)0x7fff001fee73 = t385;
    *(uint8_t*)0x7fff001fee72 = t386;
    *(uint8_t*)0x7fff001fee71 = t387;
    *(uint64_t*)0x7fff001fee70 = v7420;

    // 0x1411e1a3c: mov qword ptr [r12 + 0x50], r13
    *(uint8_t*)0x7fff001fee97 = t388;
    *(uint8_t*)0x7fff001fee96 = t389;
    *(uint8_t*)0x7fff001fee95 = t390;
    *(uint8_t*)0x7fff001fee94 = t391;
    *(uint8_t*)0x7fff001fee93 = t392;
    *(uint8_t*)0x7fff001fee92 = t393;
    *(uint8_t*)0x7fff001fee91 = t394;
    *(uint64_t*)0x7fff001fee90 = v6776;

    // 0x1411e1a41: mov qword ptr [r12 + 0x88], r15
    *(uint8_t*)0x7fff001feecf = t395;
    *(uint8_t*)0x7fff001feece = t396;
    *(uint8_t*)0x7fff001feecd = t397;
    *(uint8_t*)0x7fff001feecc = t398;
    *(uint8_t*)0x7fff001feecb = t399;
    *(uint8_t*)0x7fff001feeca = t400;
    *(uint8_t*)0x7fff001feec9 = t401;
    *(uint64_t*)0x7fff001feec8 = v6973;

    // 0x1411e1a49: mov qword ptr [r12 + 0xe8], rdi
    *(uint8_t*)0x7fff001fef2f = t402;
    *(uint8_t*)0x7fff001fef2e = t403;
    *(uint8_t*)0x7fff001fef2d = t404;
    *(uint8_t*)0x7fff001fef2c = t405;
    *(uint8_t*)0x7fff001fef2b = t406;
    *(uint8_t*)0x7fff001fef2a = t407;
    *(uint8_t*)0x7fff001fef29 = t408;
    *(uint64_t*)0x7fff001fef28 = v7124;

    // 0x1411e1a51: mov qword ptr [r12 + 0xf0], rbx
    *(uint8_t*)0x7fff001fef37 = t409;
    *(uint8_t*)0x7fff001fef36 = t410;
    *(uint8_t*)0x7fff001fef35 = t411;
    *(uint8_t*)0x7fff001fef34 = t412;
    *(uint8_t*)0x7fff001fef33 = t413;
    *(uint8_t*)0x7fff001fef32 = t414;
    *(uint8_t*)0x7fff001fef31 = t415;
    *(uint64_t*)0x7fff001fef30 = v7233;

    // 0x1411e1a59: mov qword ptr [r12 + 0x150], r8
    *(uint8_t*)0x7fff001fef97 = t416;
    *(uint8_t*)0x7fff001fef96 = t417;
    *(uint8_t*)0x7fff001fef95 = t418;
    *(uint8_t*)0x7fff001fef94 = t419;
    *(uint8_t*)0x7fff001fef93 = t420;
    *(uint8_t*)0x7fff001fef92 = t421;
    *(uint8_t*)0x7fff001fef91 = t422;
    *(uint64_t*)0x7fff001fef90 = v7316;

    // 0x1411e1a61: mov qword ptr [r12 + 0x158], r14
    *(uint8_t*)0x7fff001fef9f = t423;
    *(uint8_t*)0x7fff001fef9e = t424;
    *(uint8_t*)0x7fff001fef9d = t425;
    *(uint8_t*)0x7fff001fef9c = t426;
    *(uint8_t*)0x7fff001fef9b = t427;
    *(uint8_t*)0x7fff001fef9a = t428;
    *(uint8_t*)0x7fff001fef99 = t429;
    *(uint64_t*)0x7fff001fef98 = v7268;

    // 0x1411e1a78: movzx ecx, cl
    *(bytes<0>*)<sym> = t430;
    *(bytes<0>*)<sym> = t431;

    // 0x1411e1a7b: and ecx, esi
    *(bytes<0>*)<sym> = t432;

    // 0x1411e1a8c: mov qword ptr [r12 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t433;
    *(uint8_t*)0x7fff001fefb6 = t434;
    *(uint8_t*)0x7fff001fefb5 = t435;
    *(uint8_t*)0x7fff001fefb4 = t436;
    *(uint8_t*)0x7fff001fefb3 = t437;
    *(uint8_t*)0x7fff001fefb2 = t438;
    *(uint8_t*)0x7fff001fefb1 = t439;
    *(uint64_t*)0x7fff001fefb0 = v7549;

    // 0x1411e1ac4: mov qword ptr [r12 + 0x198], rsi
    *(uint8_t*)0x7fff001fefdf = 0xfb;
    *(uint8_t*)0x7fff001fefde = 0x57;
    *(uint8_t*)0x7fff001fefdd = 0xe5;
    *(uint8_t*)0x7fff001fefdc = 0x44;
    *(uint8_t*)0x7fff001fefdb = 0x64;
    *(uint8_t*)0x7fff001fefda = 0xc9;
    *(uint8_t*)0x7fff001fefd9 = 0xff;
    *(uint64_t*)0x7fff001fefd8 = v7594;

    // 0x1403b0533: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3b;
    *(uint8_t*)0x7fff001fee39 = 0x5;
    *(uint64_t*)0x7fff001fee38 = 0x1403b0538;

    // 0x1403b0540: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3b;
    *(uint8_t*)0x7fff001feff9 = 0x5;
    *(uint64_t*)0x7fff001feff8 = 0x1403b0544;

    // 0x8c0626d6462be578: add byte ptr [rax], al
    *(uint8_t*)0x8c0626d6462be578 = t440;
    *(uint8_t*)0x8c0626d6462be578 = t440;

    // 0x8c0626d6462be57a: add byte ptr [rax], al
    *(uint8_t*)0x8c0626d6462be578 = t441;
    *(uint8_t*)0x8c0626d6462be578 = t441;

    // 0x8c0626d6462be57c: add byte ptr [rax], al
    *(uint8_t*)0x8c0626d6462be578 = t442;
    *(uint8_t*)0x8c0626d6462be578 = t442;

    // 0x8c0626d6462be57e: add byte ptr [rax], al
    *(uint8_t*)0x8c0626d6462be578 = t443;
    *(uint8_t*)0x8c0626d6462be578 = t443;

    // 0x8c0626d6462be580: add byte ptr [rax], al
    *(uint8_t*)0x8c0626d6462be578 = t444;
    *(uint8_t*)0x8c0626d6462be578 = t444;

    // 0x8c0626d6462be582: add byte ptr [rax], al
    *(uint8_t*)0x8c0626d6462be578 = t445;
    *(uint8_t*)0x8c0626d6462be578 = t445;

    // 0x8c0626d6462be584: add byte ptr [rax], al
    *(uint8_t*)0x8c0626d6462be578 = t446;
    *(uint8_t*)0x8c0626d6462be578 = t446;

    // 0x8c0626d6462be586: add byte ptr [rax], al
    *(uint8_t*)0x8c0626d6462be578 = t447;
    *(uint8_t*)0x8c0626d6462be578 = t447;

    // 0x8c0626d6462be588: add byte ptr [rax], al
    *(uint8_t*)0x8c0626d6462be578 = t448;
    *(uint8_t*)0x8c0626d6462be578 = t448;

    // 0x8c0626d6462be58a: add byte ptr [rax], al
    *(uint8_t*)0x8c0626d6462be578 = t449;
    *(uint8_t*)0x8c0626d6462be578 = t449;

    // 0x8c0626d6462be58c: add byte ptr [rax], al
    *(uint8_t*)0x8c0626d6462be578 = t450;
    *(uint8_t*)0x8c0626d6462be578 = t450;

    // 0x8c0626d6462be58e: add byte ptr [rax], al
    *(uint8_t*)0x8c0626d6462be578 = t451;
    *(uint8_t*)0x8c0626d6462be578 = t451;

    // 0x8c0626d6462be590: add byte ptr [rax], al
    *(uint8_t*)0x8c0626d6462be578 = t452;
    *(uint8_t*)0x8c0626d6462be578 = t452;

    // 0x8c0626d6462be592: add byte ptr [rax], al
    *(uint8_t*)0x8c0626d6462be578 = t453;
    *(uint8_t*)0x8c0626d6462be578 = t453;

    // 0x8c0626d6462be594: add byte ptr [rax], al
    *(uint8_t*)0x8c0626d6462be578 = t454;
    *(uint8_t*)0x8c0626d6462be578 = t454;

    // 0x8c0626d6462be596: add byte ptr [rax], al
    *(uint8_t*)0x8c0626d6462be578 = t455;
    *(uint8_t*)0x8c0626d6462be578 = t455;

    // 0x8c0626d6462be598: add byte ptr [rax], al
    *(uint8_t*)0x8c0626d6462be578 = t456;
    *(uint8_t*)0x8c0626d6462be578 = t456;

    // 0x8c0626d6462be59a: add byte ptr [rax], al
    *(uint8_t*)0x8c0626d6462be578 = t457;
    *(uint8_t*)0x8c0626d6462be578 = t457;

    // 0x8c0626d6462be59c: add byte ptr [rax], al
    *(uint8_t*)0x8c0626d6462be578 = t458;
    *(uint8_t*)0x8c0626d6462be578 = t458;

    // 0x8c0626d6462be59e: add byte ptr [rax], al
    *(uint8_t*)0x8c0626d6462be578 = t459;
    *(uint8_t*)0x8c0626d6462be578 = t459;

    // 0x8c0626d6462be5a0: add byte ptr [rax], al
    *(uint8_t*)0x8c0626d6462be578 = t460;
    *(uint8_t*)0x8c0626d6462be578 = t460;

    // 0x8c0626d6462be5a2: add byte ptr [rax], al
    *(uint8_t*)0x8c0626d6462be578 = t461;
    *(uint8_t*)0x8c0626d6462be578 = t461;

    // 0x8c0626d6462be5a4: add byte ptr [rax], al
    *(uint8_t*)0x8c0626d6462be578 = t462;
    *(uint8_t*)0x8c0626d6462be578 = t462;

    // 0x8c0626d6462be5a6: add byte ptr [rax], al
    *(uint8_t*)0x8c0626d6462be578 = t463;
    *(uint8_t*)0x8c0626d6462be578 = t463;

    // 0x8c0626d6462be5a8: add byte ptr [rax], al
    *(uint8_t*)0x8c0626d6462be578 = t464;
    *(uint8_t*)0x8c0626d6462be578 = t464;

    // 0x8c0626d6462be5aa: add byte ptr [rax], al
    *(uint8_t*)0x8c0626d6462be578 = t465;
    *(uint8_t*)0x8c0626d6462be578 = t465;

    // 0x8c0626d6462be5ac: add byte ptr [rax], al
    *(uint8_t*)0x8c0626d6462be578 = t466;
    *(uint8_t*)0x8c0626d6462be578 = t466;

    // 0x8c0626d6462be5ae: add byte ptr [rax], al
    *(uint8_t*)0x8c0626d6462be578 = t467;
    *(uint8_t*)0x8c0626d6462be578 = t467;

    // 0x8c0626d6462be5b0: add byte ptr [rax], al
    *(uint8_t*)0x8c0626d6462be578 = t468;
    *(uint8_t*)0x8c0626d6462be578 = t468;

    // 0x8c0626d6462be5b2: add byte ptr [rax], al
    *(uint8_t*)0x8c0626d6462be578 = t469;
    *(uint8_t*)0x8c0626d6462be578 = t469;

    // 0x8c0626d6462be5b4: add byte ptr [rax], al
    *(uint8_t*)0x8c0626d6462be578 = t470;
    *(uint8_t*)0x8c0626d6462be578 = t470;

    // 0x8c0626d6462be5b6: add byte ptr [rax], al
    *(uint8_t*)0x8c0626d6462be578 = t471;
    *(uint8_t*)0x8c0626d6462be578 = t471;

    // 0x8c0626d6462be5b8: add byte ptr [rax], al
    *(uint8_t*)0x8c0626d6462be578 = t472;
    *(uint8_t*)0x8c0626d6462be578 = t472;

    // 0x8c0626d6462be5ba: add byte ptr [rax], al
    *(uint8_t*)0x8c0626d6462be578 = t473;
    *(uint8_t*)0x8c0626d6462be578 = t473;

    // 0x8c0626d6462be5bc: add byte ptr [rax], al
    *(uint8_t*)0x8c0626d6462be578 = t474;
    *(uint8_t*)0x8c0626d6462be578 = t474;

    // 0x8c0626d6462be5be: add byte ptr [rax], al
    *(uint8_t*)0x8c0626d6462be578 = t475;
    *(uint8_t*)0x8c0626d6462be578 = t475;

    // 0x8c0626d6462be5c0: add byte ptr [rax], al
    *(uint8_t*)0x8c0626d6462be578 = t476;
    *(uint8_t*)0x8c0626d6462be578 = t476;

    // 0x8c0626d6462be5c2: add byte ptr [rax], al
    *(uint8_t*)0x8c0626d6462be578 = t477;
    *(uint8_t*)0x8c0626d6462be578 = t477;

    // 0x8c0626d6462be5c4: add byte ptr [rax], al
    *(uint8_t*)0x8c0626d6462be578 = t478;
    *(uint8_t*)0x8c0626d6462be578 = t478;

    // 0x8c0626d6462be5c6: add byte ptr [rax], al
    *(uint8_t*)0x8c0626d6462be578 = t479;
    *(uint8_t*)0x8c0626d6462be578 = t479;

    // 0x8c0626d6462be5c8: add byte ptr [rax], al
    *(uint8_t*)0x8c0626d6462be578 = t480;
    *(uint8_t*)0x8c0626d6462be578 = t480;

    // 0x8c0626d6462be5ca: add byte ptr [rax], al
    *(uint8_t*)0x8c0626d6462be578 = t481;
    *(uint8_t*)0x8c0626d6462be578 = t481;

    // 0x8c0626d6462be5cc: add byte ptr [rax], al
    *(uint8_t*)0x8c0626d6462be578 = t482;
    *(uint8_t*)0x8c0626d6462be578 = t482;
```
