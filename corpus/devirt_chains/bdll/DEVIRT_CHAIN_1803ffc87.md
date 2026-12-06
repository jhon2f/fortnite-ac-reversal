# Devirtualized pseudocode — chain bdll_1803ffc87

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803ffc87` |
| seed | `0x4f1b97d5a7788aae` |
| insns_emulated | `971` |
| expected_insns | `879` |
| halt_reason | `cpu_fault=1 (disasm='div r8' va=0x18014a1f0)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x18014a1f0` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 863 |
| raw mem_writes | 1157 |
| stmts after lifting | 2020 |
| constant-only writes before fold | 1124 |
| constant-only writes after fold  | 1124 |
| byte-stores coalesced | 113 |
| stmts killed by DCE | 581 |
| CSE duplicate RHS avoided | 8 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.04 |

## Final register state (meta.final_regs)

```
   rax = 0xffffffffffffffff
   rcx = 0x24a2e77ac7c363c1
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefe0
   rip = 0x18014a1f0
```

## CSE common sub-expressions

```
    t1 = (v2914 - v2910)
    t2 = (v3179 - v2939)
    t3 = (v2912 - v3649)
    t4 = (v3651 - v3667)
    t5 = (v3682 + v3674)
    t6 = (v3667 + v3649)
    t7 = (v3705 + v3713)
    t8 = (v4594 ^ v4590)
    t9 = (v4596 * v4590)
   t10 = (v4607 >> 0x3c)
   t11 = (v4616 >> 0x20)
   t12 = (v4618 >> (zext<64>(extract<7:0>(v4609)) & 0x3f))
   t13 = (v4634 ^ v4632)
   t14 = (v4638 * v4632)
   t15 = (v4649 >> 0x3c)
   t16 = (v4658 >> 0x20)
   t17 = (v4660 >> (zext<64>(extract<7:0>(v4651)) & 0x3f))
   t18 = (v4625 ^ v4603)
   t19 = (v4674 * v4590)
   t20 = (v4667 ^ v4645)
   t21 = (v4685 * v4632)
   t22 = (v4681 ^ v4692)
   t23 = (v4703 ^ v4696)
   t24 = (v4714 ^ v4712)
   t25 = (v4716 * v4712)
   t26 = (v4727 >> 0x3c)
   t27 = (v4736 >> 0x20)
   t28 = (v4738 >> (zext<64>(extract<7:0>(v4729)) & 0x3f))
   t29 = (v4745 ^ v4723)
   t30 = (v4752 * v4712)
   t31 = (v4759 ^ v4692)
   t32 = (v4770 ^ v4763)
   t33 = (v4781 ^ v4779)
   t34 = (v4785 * v4779)
   t35 = (v4796 >> 0x3c)
   t36 = (v4805 >> 0x20)
   t37 = (v4807 >> (zext<64>(extract<7:0>(v4798)) & 0x3f))
   t38 = (v4772 | v4705)
   t39 = (v4814 ^ v4792)
   t40 = (v4828 * v4779)
   t41 = (v4835 ^ v4692)
   t42 = (v4846 ^ v4839)
   t43 = (v4848 | v4821)
   t44 = concat(0x0, ((v4911 == 1) ? 0x1 : 0x0))
   t45 = zext<?>(v4917)
   t46 = (v4938 ^ v4936)
   t47 = (v4940 * v4936)
   t48 = (v4951 >> 0x3c)
   t49 = (v4960 >> 0x20)
   t50 = (v4962 >> (zext<64>(extract<7:0>(v4953)) & 0x3f))
   t51 = (v4969 ^ v4947)
   t52 = (v4976 * v4936)
   t53 = (v4983 ^ v4692)
   t54 = (v5005 - v4582)
   t55 = (v5007 - v4902)
   t56 = (v5023 + v5015)
   t57 = (v5025 * v4918)
   t58 = (v4902 + v5218)
   t59 = (v5233 + v4582)
   t60 = (v5243 - v5235)
   t61 = (v5455 - v5218)
   t62 = (v5479 + v5471)
   t63 = (v5235 + v2792)
   t64 = (v5505 + v5497)
   t65 = (v5553 - v3727)
   t66 = (v3727 + v5569)
   t67 = (v5581 - v5573)
   t68 = (v5599 - v5573)
   t69 = (v5573 + v5623)
   t70 = (v5583 - v5623)
   t71 = (v5649 - v5641)
   t72 = (v5651 - v5619)
   t73 = (v5667 * v5669)
   t74 = (v5625 + v5671)
   t75 = (v5659 - v5671)
   t76 = (v5633 - v5671)
   t77 = (v5812 - v5814)
   t78 = (v5814 + v5824)
   t79 = (v5836 - v5828)
   t80 = -(v5856)
   t81 = (v5838 - v5876)
   t82 = (v5876 + v5846)
   t83 = (v5894 - v5846)
   t84 = (v5896 + v5906)
   t85 = (v5932 - v5872)
   t86 = (v5948 * v5669)
   t87 = (v5940 - v5950)
   t88 = (v5962 + v5954)
   t89 = (v5886 + v5950)
   t90 = (v5980 - v5950)
   t91 = (v6108 - v6100)
   t92 = (v6110 + v6118)
   t93 = (v6160 - v5783)
   t94 = (v6120 - v6226)
   t95 = (v6244 * v6246)
   t96 = (v6228 - v6248)
   t97 = (v6260 + v6252)
   t98 = (v6236 - v6248)
   t99 = (v6347 - v6349)
  t100 = (v6359 + v6351)
  t101 = (v6389 - v6391)
  t102 = (v6391 + v6420)
  t103 = (v6543 - v6524)
  t104 = (v6557 - v6524)
  t105 = (v6545 - v6592)
  t106 = (v6630 * v6246)
  t107 = (v6668 * v6246)
  t108 = (v6246 | v6575)
  t109 = (v6702 * v6361)
  t110 = (v6687 - v6704)
  t111 = (v6716 + v6708)
  t112 = (v6361 - v6704)
  t113 = (v6704 + v6057)
  t114 = (v6764 + v6756)
  t115 = (v6801 + v6592)
  t116 = (v6819 - v6811)
  t117 = (v6821 - v6577)
  t118 = (v6803 + v6632)
  t119 = (v6829 - v6632)
  t120 = (v6855 - v6632)
  t121 = (v2910 - v5783)
  t122 = (v6910 - v6912)
  t123 = (v6922 + v6914)
  t124 = (v6695 * v6924)
  t125 = (v6934 - v6942)
  t126 = (v6956 + v6954)
  t127 = (v6924 - v6942)
  t128 = (v6942 + v5793)
  t129 = (v6482 | v6680)
  t130 = (v7032 * v3582)
  t131 = (v7039 + v3603)
  t132 = (v7066 + v4987)
  t133 = (v6658 - v6676)
  t134 = (v7107 + v7099)
  t135 = (v7129 + v7121)
  t136 = (v7167 + v6676)
  t137 = (v7199 + v7191)
  t138 = (v7201 + v5532)
  t139 = (v7363 * v7361)
  t140 = (v7369 >> 0x20)
  t141 = (v7378 >> 0x3c)
  t142 = (v7371 >> (zext<64>(extract<7:0>(v7380)) & 0x3f))
  t143 = (v7387 ^ v7365)
  t144 = (v7394 * v7361)
  t145 = (v7401 ^ v7359)
  t146 = (v7412 * v7405)
  t147 = (v7418 ^ v7414)
  t148 = (v7405 * v7435)
  t149 = (v7441 ^ v7437)
  t150 = (v7460 * v7357)
  t151 = extract<127:64>((zext<?>(v7460) * zext<?>(v7357)))
  t152 = extract<63:0>(bvudiv(concat(v7463, v7462), zext<?>(v7249)))
  t153 = extract<63:0>(bvurem(concat(v7463, v7462), zext<?>(v7249)))
  t154 = extract<63:56>(v2059)
  t155 = extract<55:48>(v2059)
  t156 = extract<47:40>(v2059)
  t157 = extract<39:32>(v2059)
  t158 = extract<31:24>(v2059)
  t159 = extract<23:16>(v2059)
  t160 = extract<15:8>(v2059)
  t161 = extract<63:56>(v2050)
  t162 = extract<55:48>(v2050)
  t163 = extract<47:40>(v2050)
  t164 = extract<39:32>(v2050)
  t165 = extract<31:24>(v2050)
  t166 = extract<23:16>(v2050)
  t167 = extract<15:8>(v2050)
  t168 = extract<63:56>(v2056)
  t169 = extract<55:48>(v2056)
  t170 = extract<47:40>(v2056)
  t171 = extract<39:32>(v2056)
  t172 = extract<31:24>(v2056)
  t173 = extract<23:16>(v2056)
  t174 = extract<15:8>(v2056)
  t175 = extract<63:56>(v2048)
  t176 = extract<55:48>(v2048)
  t177 = extract<47:40>(v2048)
  t178 = extract<39:32>(v2048)
  t179 = extract<31:24>(v2048)
  t180 = extract<23:16>(v2048)
  t181 = extract<15:8>(v2048)
  t182 = extract<63:56>(v2049)
  t183 = extract<55:48>(v2049)
  t184 = extract<47:40>(v2049)
  t185 = extract<39:32>(v2049)
  t186 = extract<31:24>(v2049)
  t187 = extract<23:16>(v2049)
  t188 = extract<15:8>(v2049)
  t189 = extract<63:56>(v2055)
  t190 = extract<55:48>(v2055)
  t191 = extract<47:40>(v2055)
  t192 = extract<39:32>(v2055)
  t193 = extract<31:24>(v2055)
  t194 = extract<23:16>(v2055)
  t195 = extract<15:8>(v2055)
  t196 = extract<63:56>(v2054)
  t197 = extract<55:48>(v2054)
  t198 = extract<47:40>(v2054)
  t199 = extract<39:32>(v2054)
  t200 = extract<31:24>(v2054)
  t201 = extract<23:16>(v2054)
  t202 = extract<15:8>(v2054)
  t203 = extract<63:56>(v2051)
  t204 = extract<55:48>(v2051)
  t205 = extract<47:40>(v2051)
  t206 = extract<39:32>(v2051)
  t207 = extract<31:24>(v2051)
  t208 = extract<23:16>(v2051)
  t209 = extract<15:8>(v2051)
  t210 = extract<63:56>(v2247)
  t211 = extract<55:48>(v2247)
  t212 = extract<47:40>(v2247)
  t213 = extract<39:32>(v2247)
  t214 = extract<31:24>(v2247)
  t215 = extract<23:16>(v2247)
  t216 = extract<15:8>(v2247)
  t217 = extract<63:56>(v2058)
  t218 = extract<55:48>(v2058)
  t219 = extract<47:40>(v2058)
  t220 = extract<39:32>(v2058)
  t221 = extract<31:24>(v2058)
  t222 = extract<23:16>(v2058)
  t223 = extract<15:8>(v2058)
  t224 = extract<63:56>(v2053)
  t225 = extract<55:48>(v2053)
  t226 = extract<47:40>(v2053)
  t227 = extract<39:32>(v2053)
  t228 = extract<31:24>(v2053)
  t229 = extract<23:16>(v2053)
  t230 = extract<15:8>(v2053)
  t231 = extract<63:56>(v2057)
  t232 = extract<55:48>(v2057)
  t233 = extract<47:40>(v2057)
  t234 = extract<39:32>(v2057)
  t235 = extract<31:24>(v2057)
  t236 = extract<23:16>(v2057)
  t237 = extract<15:8>(v2057)
  t238 = extract<63:56>(v2805)
  t239 = extract<55:48>(v2805)
  t240 = extract<47:40>(v2805)
  t241 = extract<39:32>(v2805)
  t242 = extract<31:24>(v2805)
  t243 = extract<23:16>(v2805)
  t244 = extract<15:8>(v2805)
  t245 = extract<63:56>(v2818)
  t246 = extract<55:48>(v2818)
  t247 = extract<47:40>(v2818)
  t248 = extract<39:32>(v2818)
  t249 = extract<31:24>(v2818)
  t250 = extract<23:16>(v2818)
  t251 = extract<15:8>(v2818)
  t252 = extract<63:56>(v2833)
  t253 = extract<55:48>(v2833)
  t254 = extract<47:40>(v2833)
  t255 = extract<39:32>(v2833)
  t256 = extract<31:24>(v2833)
  t257 = extract<23:16>(v2833)
  t258 = extract<15:8>(v2833)
  t259 = extract<63:56>(v2846)
  t260 = extract<55:48>(v2846)
  t261 = extract<47:40>(v2846)
  t262 = extract<39:32>(v2846)
  t263 = extract<31:24>(v2846)
  t264 = extract<23:16>(v2846)
  t265 = extract<15:8>(v2846)
  t266 = extract<63:56>(v2910)
  t267 = extract<55:48>(v2910)
  t268 = extract<47:40>(v2910)
  t269 = extract<39:32>(v2910)
  t270 = extract<31:24>(v2910)
  t271 = extract<23:16>(v2910)
  t272 = extract<15:8>(v2910)
  t273 = extract<63:56>(v2941)
  t274 = extract<55:48>(v2941)
  t275 = extract<47:40>(v2941)
  t276 = extract<39:32>(v2941)
  t277 = extract<31:24>(v2941)
  t278 = extract<23:16>(v2941)
  t279 = extract<15:8>(v2941)
  t280 = extract<63:56>(v2967)
  t281 = extract<55:48>(v2967)
  t282 = extract<47:40>(v2967)
  t283 = extract<39:32>(v2967)
  t284 = extract<31:24>(v2967)
  t285 = extract<23:16>(v2967)
  t286 = extract<15:8>(v2967)
  t287 = extract<63:56>(v2993)
  t288 = extract<55:48>(v2993)
  t289 = extract<47:40>(v2993)
  t290 = extract<39:32>(v2993)
  t291 = extract<31:24>(v2993)
  t292 = extract<23:16>(v2993)
  t293 = extract<15:8>(v2993)
  t294 = extract<63:56>(v3006)
  t295 = extract<55:48>(v3006)
  t296 = extract<47:40>(v3006)
  t297 = extract<39:32>(v3006)
  t298 = extract<31:24>(v3006)
  t299 = extract<23:16>(v3006)
  t300 = extract<15:8>(v3006)
  t301 = extract<63:56>(v3034)
  t302 = extract<55:48>(v3034)
  t303 = extract<47:40>(v3034)
  t304 = extract<39:32>(v3034)
  t305 = extract<31:24>(v3034)
  t306 = extract<23:16>(v3034)
  t307 = extract<15:8>(v3034)
  t308 = extract<63:56>(v2939)
  t309 = extract<55:48>(v2939)
  t310 = extract<47:40>(v2939)
  t311 = extract<39:32>(v2939)
  t312 = extract<31:24>(v2939)
  t313 = extract<23:16>(v2939)
  t314 = extract<15:8>(v2939)
  t315 = (extract<31:0>(v4915) & 0x1)
  t316 = extract<63:56>(v4918)
  t317 = extract<55:48>(v4918)
  t318 = extract<47:40>(v4918)
  t319 = extract<39:32>(v4918)
  t320 = extract<31:24>(v4917)
  t321 = extract<23:16>(v4917)
  t322 = extract<15:8>(v4917)
  t323 = extract<63:56>(v4987)
  t324 = extract<55:48>(v4987)
  t325 = extract<47:40>(v4987)
  t326 = extract<39:32>(v4987)
  t327 = extract<31:24>(v4987)
  t328 = extract<23:16>(v4987)
  t329 = extract<15:8>(v4987)
  t330 = extract<63:56>(v5532)
  t331 = extract<55:48>(v5532)
  t332 = extract<47:40>(v5532)
  t333 = extract<39:32>(v5532)
  t334 = extract<31:24>(v5532)
  t335 = extract<23:16>(v5532)
  t336 = extract<15:8>(v5532)
  t337 = extract<63:56>(v5540)
  t338 = extract<55:48>(v5540)
  t339 = extract<47:40>(v5540)
  t340 = extract<39:32>(v5540)
  t341 = extract<31:24>(v5540)
  t342 = extract<23:16>(v5540)
  t343 = extract<15:8>(v5540)
  t344 = extract<63:56>(v5727)
  t345 = extract<55:48>(v5727)
  t346 = extract<47:40>(v5727)
  t347 = extract<39:32>(v5727)
  t348 = extract<31:24>(v5727)
  t349 = extract<23:16>(v5727)
  t350 = extract<15:8>(v5727)
  t351 = extract<63:56>(v6016)
  t352 = extract<55:48>(v6016)
  t353 = extract<47:40>(v6016)
  t354 = extract<39:32>(v6016)
  t355 = extract<31:24>(v6016)
  t356 = extract<23:16>(v6016)
  t357 = extract<15:8>(v6016)
  t358 = extract<63:56>((v2910 - v5783))
  t359 = extract<55:48>((v2910 - v5783))
  t360 = extract<47:40>((v2910 - v5783))
  t361 = extract<39:32>((v2910 - v5783))
  t362 = extract<31:24>((v2910 - v5783))
  t363 = extract<23:16>((v2910 - v5783))
  t364 = extract<15:8>((v2910 - v5783))
  t365 = extract<63:56>(v6328)
  t366 = extract<55:48>(v6328)
  t367 = extract<47:40>(v6328)
  t368 = extract<39:32>(v6328)
  t369 = extract<31:24>(v6328)
  t370 = extract<23:16>(v6328)
  t371 = extract<15:8>(v6328)
  t372 = extract<63:56>(v6393)
  t373 = extract<55:48>(v6393)
  t374 = extract<47:40>(v6393)
  t375 = extract<39:32>(v6393)
  t376 = extract<31:24>(v6393)
  t377 = extract<23:16>(v6393)
  t378 = extract<15:8>(v6393)
  t379 = extract<63:56>(v6416)
  t380 = extract<55:48>(v6416)
  t381 = extract<47:40>(v6416)
  t382 = extract<39:32>(v6416)
  t383 = extract<31:24>(v6416)
  t384 = extract<23:16>(v6416)
  t385 = extract<15:8>(v6416)
  t386 = extract<63:56>(v6524)
  t387 = extract<55:48>(v6524)
  t388 = extract<47:40>(v6524)
  t389 = extract<39:32>(v6524)
  t390 = extract<31:24>(v6524)
  t391 = extract<23:16>(v6524)
  t392 = extract<15:8>(v6524)
  t393 = extract<63:56>(v6577)
  t394 = extract<55:48>(v6577)
  t395 = extract<47:40>(v6577)
  t396 = extract<39:32>(v6577)
  t397 = extract<31:24>(v6577)
  t398 = extract<23:16>(v6577)
  t399 = extract<15:8>(v6577)
  t400 = extract<63:56>(v6592)
  t401 = extract<55:48>(v6592)
  t402 = extract<47:40>(v6592)
  t403 = extract<39:32>(v6592)
  t404 = extract<31:24>(v6592)
  t405 = extract<23:16>(v6592)
  t406 = extract<15:8>(v6592)
  t407 = extract<63:56>(v6611)
  t408 = extract<55:48>(v6611)
  t409 = extract<47:40>(v6611)
  t410 = extract<39:32>(v6611)
  t411 = extract<31:24>(v6611)
  t412 = extract<23:16>(v6611)
  t413 = extract<15:8>(v6611)
  t414 = extract<63:56>(v6780)
  t415 = extract<55:48>(v6780)
  t416 = extract<47:40>(v6780)
  t417 = extract<39:32>(v6780)
  t418 = extract<31:24>(v6780)
  t419 = extract<23:16>(v6780)
  t420 = extract<15:8>(v6780)
  t421 = extract<63:56>(v6889)
  t422 = extract<55:48>(v6889)
  t423 = extract<47:40>(v6889)
  t424 = extract<39:32>(v6889)
  t425 = extract<31:24>(v6889)
  t426 = extract<23:16>(v6889)
  t427 = extract<15:8>(v6889)
  t428 = extract<63:56>(v7006)
  t429 = extract<55:48>(v7006)
  t430 = extract<47:40>(v7006)
  t431 = extract<39:32>(v7006)
  t432 = extract<31:24>(v7006)
  t433 = extract<23:16>(v7006)
  t434 = extract<15:8>(v7006)
  t435 = extract<63:56>(v7043)
  t436 = extract<55:48>(v7043)
  t437 = extract<47:40>(v7043)
  t438 = extract<39:32>(v7043)
  t439 = extract<31:24>(v7043)
  t440 = extract<23:16>(v7043)
  t441 = extract<15:8>(v7043)
  t442 = extract<63:56>(v7074)
  t443 = extract<55:48>(v7074)
  t444 = extract<47:40>(v7074)
  t445 = extract<39:32>(v7074)
  t446 = extract<31:24>(v7074)
  t447 = extract<23:16>(v7074)
  t448 = extract<15:8>(v7074)
  t449 = extract<63:56>(v7285)
  t450 = extract<55:48>(v7285)
  t451 = extract<47:40>(v7285)
  t452 = extract<39:32>(v7285)
  t453 = extract<31:24>(v7285)
  t454 = extract<23:16>(v7285)
  t455 = extract<15:8>(v7285)
  t456 = extract<63:56>(v7243)
  t457 = extract<55:48>(v7243)
  t458 = extract<47:40>(v7243)
  t459 = extract<39:32>(v7243)
  t460 = extract<31:24>(v7243)
  t461 = extract<23:16>(v7243)
  t462 = extract<15:8>(v7243)
  t463 = extract<63:56>(v7277)
  t464 = extract<55:48>(v7277)
  t465 = extract<47:40>(v7277)
  t466 = extract<39:32>(v7277)
  t467 = extract<31:24>(v7277)
  t468 = extract<23:16>(v7277)
  t469 = extract<15:8>(v7277)
  t470 = (v7271 & v7420)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x18109870a: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x181570082: mov rbp, rsp
    rbp = v2770;

    // 0x18157008c: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x181570097: mov rax, qword ptr [r12 + 8]
    rax = v2059;

    // 0x1815700a0: mov rax, qword ptr [r12 + 0x38]
    rax = v2050;

    // 0x1815700a9: mov r10, qword ptr [r12 + 0x50]
    r10 = v2234;

    // 0x1815700ae: mov rax, qword ptr [r12 + 0x78]
    rax = v2048;

    // 0x1815700b7: mov rax, qword ptr [r12 + 0x80]
    rax = v2049;

    // 0x1815700c6: mov r14, qword ptr [r12 + 0x198]
    r14 = v2731;

    // 0x1815700f6: mov rsi, qword ptr [r12 + 0xf0]
    rsi = v2247;

    // 0x181570105: mov rdx, rdi
    rdx = v2912;

    // 0x181570108: sub rdx, rsi
    rdx = t1;

    // 0x181570112: imul rdx, rbx
    rdx = v2916;

    // 0x181570116: mov r11, qword ptr [r12 + 0xa0]
    r11 = v2055;

    // 0x18157011e: mov rax, qword ptr [r12 + 0xb8]
    rax = v2054;

    // 0x18157012a: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2398;

    // 0x181570139: mov rcx, qword ptr [r12 + 0xc8]
    rcx = v2051;

    // 0x181570154: mov rcx, qword ptr [r12 + 0x120]
    rcx = v2058;

    // 0x181570160: mov rcx, qword ptr [r12 + 0x138]
    rcx = v2053;

    // 0x18157016c: mov rcx, r12
    rcx = v2673;

    // 0x181570176: mov r12, qword ptr [r12 + 0x170]
    r12 = v2411;

    // 0x18157017e: mov rax, qword ptr [rcx + 0x178]
    rax = v2057;

    // 0x181570197: mov r8, rdx
    r8 = v3047;

    // 0x1815701b2: or rdx, r9
    rdx = v3062;

    // 0x1815701cc: mov rcx, r10
    rcx = v2831;

    // 0x1815701d5: mov rsi, rdi
    rsi = v2912;

    // 0x1815701db: imul rsi, rbx
    rsi = v3137;

    // 0x1815701fd: mov rdx, rdi
    rdx = v2912;

    // 0x181570207: sub rdx, r11
    rdx = t2;

    // 0x18157020a: imul rdx, rbx
    rdx = v3192;

    // 0x18157021f: mov rdx, rdi
    rdx = v2912;

    // 0x181570225: mov r8, rdx
    r8 = v3226;

    // 0x181570238: imul r9, rbx
    r9 = v3246;

    // 0x18157028d: mov r13, r9
    r13 = v3332;

    // 0x181570294: imul r8, rbx
    r8 = v3302;

    // 0x1815702df: imul r11, rax
    r11 = v3426;

    // 0x181570326: mov r10, rcx
    r10 = v3117;

    // 0x181570337: mov r13, rax
    r13 = v3455;

    // 0x18157033e: add r8, r15
    r8 = v3526;

    // 0x18157034b: mov r15, r14
    r15 = v2859;

    // 0x181570351: mov r11, r12
    r11 = v3032;

    // 0x18157037f: mov rsi, r14
    rsi = v3582;

    // 0x181570382: imul rsi, rbx
    rsi = v3622;

    // 0x181570397: mov rcx, qword ptr [rbp - 8]
    rcx = v3034;

    // 0x18157039b: sub rdi, rcx
    rdi = t3;

    // 0x18157039e: mov rsi, rbx
    rsi = v2908;

    // 0x1815703a1: imul rsi, rdi
    rsi = v3651;

    // 0x1815703b2: sub rdi, r8
    rdi = t4;

    // 0x1815703bf: add r11, rdi
    r11 = t5;

    // 0x1815703c2: mov rax, qword ptr [rsi + rcx]
    rax = v3340;

    // 0x1815703ca: add r8, rcx
    r8 = t6;

    // 0x1815703cd: imul r11, rbx
    r11 = v3684;

    // 0x1815703d1: add r8, r11
    r8 = t7;

    // 0x1815703de: mov r14, qword ptr [rax + r8]
    r14 = v3340;

    // 0x1815703ef: mov rdi, r15
    rdi = v3561;

    // 0x181570410: add rsi, rcx
    rsi = v3771;

    // 0x181570421: mov rsi, r14
    rsi = v3727;

    // 0x18157042b: mov rcx, rsi
    rcx = v3809;

    // 0x181570432: mov rdx, rsi
    rdx = v3809;

    // 0x181570446: mov r9, r14
    r9 = v3727;

    // 0x181570450: mov rcx, r9
    rcx = v3849;

    // 0x181570457: mov r15, r9
    r15 = v3849;

    // 0x181570489: mov r8, r14
    r8 = v3727;

    // 0x181570493: mov rcx, r8
    rcx = v3928;

    // 0x18157049a: mov r9, r8
    r9 = v3928;

    // 0x1815704c5: mov r9, r14
    r9 = v3727;

    // 0x1815704cf: mov rcx, r9
    rcx = v3995;

    // 0x1815704d6: mov r15, r9
    r15 = v3995;

    // 0x18157050a: mov r9, r14
    r9 = v3727;

    // 0x181570514: mov rcx, r9
    rcx = v4078;

    // 0x18157051b: mov r15, r9
    r15 = v4078;

    // 0x181570546: mov r11, rcx
    r11 = v4139;

    // 0x18157055a: mov r9, r12
    r9 = v3032;

    // 0x18157055d: xor r9, r8
    r9 = v4159;

    // 0x181570564: mov rcx, r9
    rcx = v4170;

    // 0x18157056b: mov rsi, r9
    rsi = v4170;

    // 0x18157057f: mov r13, r12
    r13 = v3032;

    // 0x181570582: xor r13, r15
    r13 = v4199;

    // 0x181570589: mov rcx, r13
    rcx = v4210;

    // 0x181570590: mov rdx, r13
    rdx = v4210;

    // 0x1815705c2: mov r8, r12
    r8 = v3032;

    // 0x1815705c5: xor r8, rsi
    r8 = v4277;

    // 0x1815705cc: mov rcx, r8
    rcx = v4288;

    // 0x1815705d3: mov r15, r8
    r15 = v4288;

    // 0x1815705f8: mov r10, rdi
    r10 = v3738;

    // 0x18157060e: sub r8, rax
    r8 = v4370;

    // 0x181570611: imul r8, rsi
    r8 = v4372;

    // 0x181570626: mov r15, r12
    r15 = v3032;

    // 0x181570629: xor r15, r9
    r15 = v4393;

    // 0x181570630: mov rcx, r15
    rcx = v4404;

    // 0x181570637: mov r13, r15
    r13 = v4404;

    // 0x181570669: mov r11, rsi
    r11 = v4474;

    // 0x18157067a: mov rdi, r12
    rdi = v3032;

    // 0x18157067d: xor rdi, rsi
    rdi = v4494;

    // 0x181570684: mov rcx, rdi
    rcx = v4505;

    // 0x18157068b: mov r9, rdi
    r9 = v4505;

    // 0x18157069f: add r8, rax
    r8 = v4380;

    // 0x1815706b6: add rsi, r8
    rsi = v4552;

    // 0x1815706c3: mov rdi, qword ptr [rbp - 0x28]
    rdi = v2941;

    // 0x1815706c7: mov r8, rdi
    r8 = v4592;

    // 0x1815706ca: xor r8, rax
    r8 = t8;

    // 0x1815706cd: imul r8, rax
    r8 = t9;

    // 0x1815706d1: mov rcx, r8
    rcx = v4603;

    // 0x1815706d4: shr rcx, 0x3c
    rcx = t10;

    // 0x1815706d8: mov rdx, r8
    rdx = v4603;

    // 0x1815706db: shr rdx, 0x20
    rdx = t11;

    // 0x1815706df: shr rdx, cl
    rdx = t12;

    // 0x1815706ec: mov r15, rdi
    r15 = v4592;

    // 0x1815706ef: mov r11, rdi
    r11 = v4592;

    // 0x1815706f2: xor r15, r9
    r15 = t13;

    // 0x1815706f5: imul r15, r9
    r15 = t14;

    // 0x1815706f9: mov rcx, r15
    rcx = v4645;

    // 0x1815706fc: shr rcx, 0x3c
    rcx = t15;

    // 0x181570700: mov rdi, r15
    rdi = v4645;

    // 0x181570703: shr rdi, 0x20
    rdi = t16;

    // 0x181570707: shr rdi, cl
    rdi = t17;

    // 0x18157070a: xor rdx, r8
    rdx = t18;

    // 0x18157070d: imul rdx, rax
    rdx = t19;

    // 0x181570711: xor rdi, r15
    rdi = t20;

    // 0x181570714: imul rdi, r9
    rdi = t21;

    // 0x181570718: xor rdx, rdi
    rdx = t22;

    // 0x181570725: xor rax, rdx
    rax = t23;

    // 0x181570732: mov r8, r11
    r8 = v4636;

    // 0x181570735: xor r8, rdx
    r8 = t24;

    // 0x181570738: imul r8, rdx
    r8 = t25;

    // 0x18157073c: mov rcx, r8
    rcx = v4723;

    // 0x18157073f: shr rcx, 0x3c
    rcx = t26;

    // 0x181570743: mov r9, r8
    r9 = v4723;

    // 0x181570746: shr r9, 0x20
    r9 = t27;

    // 0x18157074a: shr r9, cl
    r9 = t28;

    // 0x18157074d: xor r9, r8
    r9 = t29;

    // 0x181570750: imul r9, rdx
    r9 = t30;

    // 0x181570754: xor r9, rdi
    r9 = t31;

    // 0x181570761: xor r8, r9
    r8 = t32;

    // 0x18157076e: mov r9, r11
    r9 = v4636;

    // 0x181570771: mov rbx, r11
    rbx = v4636;

    // 0x181570774: xor r9, rdx
    r9 = t33;

    // 0x181570777: imul r9, rdx
    r9 = t34;

    // 0x18157077b: mov rcx, r9
    rcx = v4792;

    // 0x18157077e: shr rcx, 0x3c
    rcx = t35;

    // 0x181570782: mov r15, r9
    r15 = v4792;

    // 0x181570785: shr r15, 0x20
    r15 = t36;

    // 0x181570789: shr r15, cl
    r15 = t37;

    // 0x18157078c: or r8, rax
    r8 = t38;

    // 0x18157078f: xor r15, r9
    r15 = t39;

    // 0x181570792: imul r15, rdx
    r15 = t40;

    // 0x181570796: xor r15, rdi
    r15 = t41;

    // 0x1815707a3: xor rax, r15
    rax = t42;

    // 0x1815707a6: mov r9, qword ptr [rbp - 0x10]
    r9 = v3386;

    // 0x1815707ad: mov r11, r10
    r11 = v4348;

    // 0x1815707d1: imul rdx, rcx
    rdx = v4881;

    // 0x1815707d5: or rax, r8
    rax = t43;

    // 0x1815707dd: sete al
    rax = t44;

    // 0x1815707e0: and eax, r9d
    rax = t45;

    // 0x1815707f1: mov r8, rbx
    r8 = v4783;

    // 0x1815707f4: xor r8, rax
    r8 = t46;

    // 0x1815707f7: imul r8, rax
    r8 = t47;

    // 0x1815707fb: mov rcx, r8
    rcx = v4947;

    // 0x1815707fe: shr rcx, 0x3c
    rcx = t48;

    // 0x181570802: mov r9, r8
    r9 = v4947;

    // 0x181570805: shr r9, 0x20
    r9 = t49;

    // 0x181570809: shr r9, cl
    r9 = t50;

    // 0x18157080c: xor r9, r8
    r9 = t51;

    // 0x18157080f: imul r9, rax
    r9 = t52;

    // 0x181570813: xor r9, rdi
    r9 = t53;

    // 0x18157081d: mov rax, r9
    rax = v4987;

    // 0x181570820: sub rax, rsi
    rax = t54;

    // 0x181570823: sub rax, rdx
    rax = t55;

    // 0x181570830: add r15, rax
    r15 = t56;

    // 0x18157083d: mov r9, r12
    r9 = v3032;

    // 0x181570840: xor r9, r8
    r9 = v5033;

    // 0x181570847: mov rcx, r9
    rcx = v5044;

    // 0x18157084e: mov rax, r9
    rax = v5044;

    // 0x181570855: shr rax, cl
    rax = v5059;

    // 0x181570862: mov r13, r12
    r13 = v3032;

    // 0x181570865: xor r13, r10
    r13 = v5073;

    // 0x18157086c: mov rcx, r13
    rcx = v5084;

    // 0x181570873: mov rdi, r13
    rdi = v5084;

    // 0x1815708a5: mov r9, r12
    r9 = v3032;

    // 0x1815708a8: xor r9, rax
    r9 = v5151;

    // 0x1815708af: mov rcx, r9
    rcx = v5162;

    // 0x1815708b6: mov r10, r9
    r10 = v5162;

    // 0x1815708d7: imul r15, qword ptr [rbp - 0x10]
    r15 = t57;

    // 0x1815708df: mov r11, qword ptr [rbp - 0x30]
    r11 = v3455;

    // 0x1815708e6: lea r9, [rdx + r15]
    r9 = t58;

    // 0x1815708ea: add r9, rsi
    r9 = t59;

    // 0x1815708f7: sub rax, r9
    rax = t60;

    // 0x18157091a: mov rbx, r12
    rbx = v3032;

    // 0x18157091d: xor rbx, r8
    rbx = v5286;

    // 0x181570924: mov rcx, rbx
    rcx = v5297;

    // 0x18157092b: mov r10, rbx
    r10 = v5297;

    // 0x181570958: mov r8, qword ptr [rbp - 0x18]
    r8 = v3779;

    // 0x18157096a: mov r10, rbx
    r10 = v5378;

    // 0x181570977: xor r12, r8
    r12 = v5382;

    // 0x18157097e: mov rcx, r12
    rcx = v5391;

    // 0x181570985: mov rbx, r12
    rbx = v5391;

    // 0x1815709a6: sub rbx, r15
    rbx = t61;

    // 0x1815709a9: sub rbx, rax
    rbx = v5463;

    // 0x1815709b6: add rcx, rbx
    rcx = t62;

    // 0x1815709b9: add r9, qword ptr [rbp - 0xb0]
    r9 = t63;

    // 0x1815709c0: add r9, rax
    r9 = v5489;

    // 0x1815709cd: add rax, r9
    rax = t64;

    // 0x1815709d4: mov rbx, r10
    rbx = v5422;

    // 0x1815709db: add rax, rcx
    rax = v5507;

    // 0x1815709de: mov r9, rax
    r9 = v5532;

    // 0x1815709e5: mov rcx, qword ptr [rbp - 0x38]
    rcx = v2993;

    // 0x1815709e9: sub rcx, r14
    rcx = t65;

    // 0x1815709ec: mov rax, rcx
    rax = v5555;

    // 0x1815709ef: mov r8, rcx
    r8 = v5555;

    // 0x1815709f2: mov r12, qword ptr [rbp - 8]
    r12 = v4352;

    // 0x1815709f6: imul rax, r12
    rax = v5563;

    // 0x1815709fa: add r14, rax
    r14 = t66;

    // 0x1815709fd: mov rsi, qword ptr [rbp - 0x40]
    rsi = v2818;

    // 0x181570a01: sub rsi, r14
    rsi = t67;

    // 0x181570a04: mov r13, qword ptr [rbp - 0x20]
    r13 = v4474;

    // 0x181570a08: mov rcx, r13
    rcx = v5591;

    // 0x181570a0f: mov rdi, qword ptr [rbp - 0x28]
    rdi = v2941;

    // 0x181570a13: sub rdi, r14
    rdi = t68;

    // 0x181570a16: sub rdi, rcx
    rdi = v5601;

    // 0x181570a19: mov r10, qword ptr [rbp - 0x90]
    r10 = v4889;

    // 0x181570a20: imul rdi, r10
    rdi = v5609;

    // 0x181570a24: lea rdx, [rcx + rdi]
    rdx = v5619;

    // 0x181570a28: add r14, rdx
    r14 = t69;

    // 0x181570a2b: sub rsi, rdx
    rsi = t70;

    // 0x181570a2e: add rcx, rax
    rcx = v5569;

    // 0x181570a31: mov rdx, r8
    rdx = v5565;

    // 0x181570a34: sub rdx, rcx
    rdx = t71;

    // 0x181570a37: sub rdx, rdi
    rdx = t72;

    // 0x181570a3a: mov rax, rsi
    rax = v5633;

    // 0x181570a3d: mov r15, qword ptr [rbp - 0x10]
    r15 = v4918;

    // 0x181570a41: imul rax, r15
    rax = t73;

    // 0x181570a45: add r14, rax
    r14 = t74;

    // 0x181570a48: sub rdx, rax
    rdx = t75;

    // 0x181570a4b: sub rsi, rax
    rsi = t76;

    // 0x181570a4e: mov r11, qword ptr [rbp - 0x68]
    r11 = v5253;

    // 0x181570a56: add r14, rdx
    r14 = v5675;

    // 0x181570a59: mov rax, rsi
    rax = v5691;

    // 0x181570a5c: sub rax, rdx
    rax = v5713;

    // 0x181570a63: add rax, r14
    rax = v5705;

    // 0x181570a66: mov r14, qword ptr [rbp - 0x98]
    r14 = v2673;

    // 0x181570a7e: mov rbx, qword ptr [rbp - 0xb8]
    rbx = v4348;

    // 0x181570a96: mov r8, qword ptr [rbp - 0xd8]
    r8 = v2954;

    // 0x181570aa7: mov rcx, rax
    rcx = v5793;

    // 0x181570aaa: mov rax, qword ptr [rbp - 0x48]
    rax = v3006;

    // 0x181570aae: sub rcx, rax
    rcx = t77;

    // 0x181570ab1: imul rcx, r12
    rcx = v5816;

    // 0x181570ab5: add rax, rcx
    rax = t78;

    // 0x181570ab8: mov rdi, qword ptr [rbp - 0x50]
    rdi = v2833;

    // 0x181570abc: sub rdi, rax
    rdi = t79;

    // 0x181570abf: mov r9, rax
    r9 = v5828;

    // 0x181570ac2: mov rdx, r13
    rdx = v5591;

    // 0x181570ac5: mov r12, r13
    r12 = v5591;

    // 0x181570acc: add rcx, rdx
    rcx = v5824;

    // 0x181570acf: neg rcx
    rcx = t80;

    // 0x181570ad2: imul rcx, r10
    rcx = v5864;

    // 0x181570ad6: lea rax, [rdx + rcx]
    rax = v5872;

    // 0x181570ada: sub rdi, rax
    rdi = t81;

    // 0x181570add: add rax, r9
    rax = t82;

    // 0x181570ae0: mov rsi, r8
    rsi = v5783;

    // 0x181570ae3: sub rsi, r9
    rsi = t83;

    // 0x181570af7: add rsi, r9
    rsi = t84;

    // 0x181570afa: sub rsi, rdx
    rsi = v5924;

    // 0x181570afd: sub rsi, rcx
    rsi = t85;

    // 0x181570b00: mov rcx, rdi
    rcx = v5878;

    // 0x181570b03: imul rcx, r15
    rcx = t86;

    // 0x181570b07: sub rsi, rcx
    rsi = t87;

    // 0x181570b14: add rdx, rsi
    rdx = t88;

    // 0x181570b17: add rax, rcx
    rax = t89;

    // 0x181570b1a: mov rsi, rdi
    rsi = v5878;

    // 0x181570b1d: sub rsi, rcx
    rsi = t90;

    // 0x181570b24: add rax, rdx
    rax = v5972;

    // 0x181570b27: sub rsi, rdx
    rsi = v5982;

    // 0x181570b2a: mov r11, qword ptr [rbp - 0x18]
    r11 = v5422;

    // 0x181570b32: add rsi, rax
    rsi = v5994;

    // 0x181570b39: mov r13, r14
    r13 = v5735;

    // 0x181570b54: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v3312;

    // 0x181570b6b: imul r14, qword ptr [rbp - 8]
    r14 = v6088;

    // 0x181570b73: mov rdi, qword ptr [rbp - 0xe8]
    rdi = v2846;

    // 0x181570b7a: sub rdi, rcx
    rdi = t91;

    // 0x181570b87: add rdi, rax
    rdi = t92;

    // 0x181570b8a: mov r15, r12
    r15 = v5850;

    // 0x181570b91: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v5365;

    // 0x181570b9b: sub rdx, r15
    rdx = v6136;

    // 0x181570ba1: mov r9, qword ptr [rbp - 0xe0]
    r9 = v2939;

    // 0x181570ba8: sub r9, r8
    r9 = t93;

    // 0x181570bab: mov rax, r8
    rax = v5783;

    // 0x181570bb8: imul rdx, r10
    rdx = v6152;

    // 0x181570bcc: sub rax, r15
    rax = v6210;

    // 0x181570bcf: lea rcx, [r15 + rdx]
    rcx = v6197;

    // 0x181570bd6: sub rdi, rcx
    rdi = t94;

    // 0x181570bd9: mov rdx, rdi
    rdx = v6236;

    // 0x181570bdc: mov r12, qword ptr [rbp - 0x10]
    r12 = v4918;

    // 0x181570be0: imul rdx, r12
    rdx = t95;

    // 0x181570be4: sub rax, rdx
    rax = t96;

    // 0x181570bf1: add rsi, rax
    rsi = t97;

    // 0x181570bfb: sub rdi, rdx
    rdi = t98;

    // 0x181570bfe: add r14, rdx
    r14 = v6248;

    // 0x181570c01: mov rdx, qword ptr [rbp - 0x68]
    rdx = v5253;

    // 0x181570c09: sub rdi, rsi
    rdi = v6286;

    // 0x181570c0c: add r14, rsi
    r14 = v6294;

    // 0x181570c13: add r14, rdi
    r14 = v6316;

    // 0x181570c1d: mov rax, r9
    rax = v6162;

    // 0x181570c20: mov r14, qword ptr [rbp - 0x38]
    r14 = v6039;

    // 0x181570c24: sub rax, r14
    rax = t99;

    // 0x181570c31: add r8, rax
    r8 = t100;

    // 0x181570c3e: or rcx, qword ptr [rbp - 0x60]
    rcx = v2878;

    // 0x181570c42: mov rax, qword ptr [rbp - 0x78]
    rax = v2805;

    // 0x181570c46: mov rdi, qword ptr [rbp - 0x70]
    rdi = v3692;

    // 0x181570c4a: sub rax, rdi
    rax = t101;

    // 0x181570c51: mov rsi, rax
    rsi = v6393;

    // 0x181570c54: mov rax, qword ptr [rbp - 8]
    rax = v4352;

    // 0x181570c58: imul rsi, rax
    rsi = v6412;

    // 0x181570c5c: mov r9, rsi
    r9 = v6416;

    // 0x181570c63: mov rbx, rdx
    rbx = v6302;

    // 0x181570c66: or rbx, rax
    rbx = v6414;

    // 0x181570c85: add rsi, rdx
    rsi = v6448;

    // 0x181570c88: imul rsi, rax
    rsi = v6450;

    // 0x181570c90: mov r13, qword ptr [rbp - 0x20]
    r13 = v4474;

    // 0x181570c94: or rcx, r13
    rcx = v6473;

    // 0x181570c97: or rbx, r13
    rbx = v6435;

    // 0x181570cae: mov r11, rax
    r11 = v6507;

    // 0x181570cb5: add rdi, r9
    rdi = t102;

    // 0x181570cbc: mov rax, qword ptr [rbp - 0x80]
    rax = v2967;

    // 0x181570cc0: sub rax, rdi
    rax = t103;

    // 0x181570cc7: mov rsi, qword ptr [rbp - 0x88]
    rsi = v2980;

    // 0x181570cce: sub rsi, rdi
    rsi = t104;

    // 0x181570cd1: sub rsi, r13
    rsi = v6559;

    // 0x181570cd4: mov r9, qword ptr [rbp - 0x90]
    r9 = v4889;

    // 0x181570cdb: imul rsi, r9
    rsi = v6567;

    // 0x181570ce6: add rsi, r13
    rsi = v6577;

    // 0x181570ced: sub rax, rsi
    rax = t105;

    // 0x181570cf4: mov rdi, rax
    rdi = v6611;

    // 0x181570cf7: imul rdi, r12
    rdi = t106;

    // 0x181570cfb: sub rdx, r11
    rdx = v6489;

    // 0x181570d0b: imul r15, r9
    r15 = v6646;

    // 0x181570d1f: imul r11, r12
    r11 = t107;

    // 0x181570d23: or r12, r9
    r12 = t108;

    // 0x181570d29: or rcx, r12
    rcx = v6680;

    // 0x181570d2c: mov rsi, rcx
    rsi = v6695;

    // 0x181570d2f: imul rsi, r8
    rsi = t109;

    // 0x181570d33: sub r10, rsi
    r10 = t110;

    // 0x181570d40: add rax, r10
    rax = t111;

    // 0x181570d43: sub r8, rsi
    r8 = t112;

    // 0x181570d46: add rsi, qword ptr [rbp - 0x48]
    rsi = t113;

    // 0x181570d4a: mov r9, qword ptr [rbp - 0x68]
    r9 = v5253;

    // 0x181570d52: sub r8, rax
    r8 = v6726;

    // 0x181570d55: add rsi, rax
    rsi = v6734;

    // 0x181570d62: add rax, rsi
    rax = t114;

    // 0x181570d65: mov r14, qword ptr [rbp - 0x18]
    r14 = v5422;

    // 0x181570d6d: add rax, r8
    rax = v6766;

    // 0x181570d70: mov r8, qword ptr [rbp - 0x98]
    r8 = v2673;

    // 0x181570d7e: mov rsi, qword ptr [rbp - 0x70]
    rsi = v6524;

    // 0x181570d82: add rsi, qword ptr [rbp - 0x20]
    rsi = t115;

    // 0x181570d86: add r13, qword ptr [rbp - 0x58]
    r13 = v6416;

    // 0x181570d8a: mov rax, qword ptr [rbp - 0x78]
    rax = v6393;

    // 0x181570d8e: sub rax, r13
    rax = t116;

    // 0x181570d91: sub rax, qword ptr [rbp - 0x88]
    rax = t117;

    // 0x181570d98: add rsi, rdi
    rsi = t118;

    // 0x181570d9b: mov r10, rsi
    r10 = v6837;

    // 0x181570d9e: sub rax, rdi
    rax = t119;

    // 0x181570da1: mov rsi, qword ptr [rbp - 0x80]
    rsi = v6611;

    // 0x181570da5: sub rsi, rdi
    rsi = t120;

    // 0x181570dac: add r10, rax
    r10 = v6845;

    // 0x181570daf: sub rsi, rax
    rsi = v6857;

    // 0x181570db6: add rsi, r10
    rsi = v6869;

    // 0x181570db9: mov r10, r8
    r10 = v6788;

    // 0x181570dc3: mov rsi, qword ptr [rbp - 0xa8]
    rsi = t121;

    // 0x181570dca: mov r8, qword ptr [rbp - 0x40]
    r8 = v5763;

    // 0x181570dce: sub rsi, r8
    rsi = t122;

    // 0x181570ddb: add rax, rsi
    rax = t123;

    // 0x181570dde: mov rsi, qword ptr [rbp - 0x50]
    rsi = v5906;

    // 0x181570de5: imul rcx, rax
    rcx = t124;

    // 0x181570de9: sub rsi, rcx
    rsi = t125;

    // 0x181570dec: mov r8, rsi
    r8 = v6946;

    // 0x181570df9: add rsi, r8
    rsi = t126;

    // 0x181570dfc: sub rax, rcx
    rax = t127;

    // 0x181570dff: add rcx, qword ptr [rbp - 0x28]
    rcx = t128;

    // 0x181570e07: sub rax, rsi
    rax = v6966;

    // 0x181570e0a: add rcx, rsi
    rcx = v6974;

    // 0x181570e11: add rcx, rax
    rcx = v6994;

    // 0x181570e1b: or rbx, r12
    rbx = t129;

    // 0x181570e1e: or rbx, r14
    rbx = v7025;

    // 0x181570e21: imul rbx, qword ptr [rbp - 0x100]
    rbx = t130;

    // 0x181570e29: add rbx, qword ptr [rbp - 0xf8]
    rbx = t131;

    // 0x181570e30: mov r12, r10
    r12 = v6897;

    // 0x181570e4b: add rax, qword ptr [rbp - 0xc8]
    rax = t132;

    // 0x181570e6b: sub rdx, r11
    rdx = t133;

    // 0x181570e78: add rax, rdx
    rax = t134;

    // 0x181570e7f: sub rdx, rax
    rdx = v7099;

    // 0x181570e8c: add rsi, rdx
    rsi = t135;

    // 0x181570e93: add rcx, qword ptr [rbp - 0xf0]
    rcx = v3117;

    // 0x181570e9e: add rcx, qword ptr [rbp - 0x60]
    rcx = v7151;

    // 0x181570ea5: add rcx, r11
    rcx = t136;

    // 0x181570ea8: add rcx, rax
    rcx = v7175;

    // 0x181570eab: add rcx, rsi
    rcx = v7183;

    // 0x181570eb8: add rax, rcx
    rax = t137;

    // 0x181570ebb: add rax, qword ptr [rbp - 0x30]
    rax = t138;

    // 0x181570ec6: pop rbp
    rbp = v2057;

    // 0x1803ca9db: mov rsp, r12
    rsp = v7051;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v5727;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v6016;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v6328;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v6780;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v6889;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v7006;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = 0x600000000400;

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
    rax = v7043;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18014a174: push rbx
    rsp = 0x7fff001fefe0;

    // 0x18014a175: mov r10, rdx
    r10 = v7259;

    // 0x18014a178: mov rax, rcx
    rax = v7257;

    // 0x18014a185: mov rsi, rcx
    rsi = v7257;

    // 0x18014a188: imul rsi, r11
    rsi = t139;

    // 0x18014a18c: mov rdx, rsi
    rdx = v7365;

    // 0x18014a18f: shr rdx, 0x20
    rdx = t140;

    // 0x18014a193: mov rcx, rsi
    rcx = v7365;

    // 0x18014a196: shr rcx, 0x3c
    rcx = t141;

    // 0x18014a19a: shr rdx, cl
    rdx = t142;

    // 0x18014a19d: xor rdx, rsi
    rdx = t143;

    // 0x18014a1a0: imul rdx, r11
    rdx = t144;

    // 0x18014a1a4: xor rdx, rax
    rdx = t145;

    // 0x18014a1b1: imul rax, rdx
    rax = t146;

    // 0x18014a1bf: xor rcx, rax
    rcx = t147;

    // 0x18014a1d1: imul rdx, rax
    rdx = t148;

    // 0x18014a1df: xor rsi, rdx
    rsi = t149;

    // 0x18014a1e2: mov r11, rcx
    r11 = v7420;

    // 0x18014a1ea: mov rax, r11
    rax = v7450;

    // 0x18014a1ed: mul r10
    rax = t150;
    rdx = t151;

    // 0x18014a1f0: div r8
    rax = t152;
    rdx = t153;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t154;
    *(uint8_t*)0x7fff001fee4e = t155;
    *(uint8_t*)0x7fff001fee4d = t156;
    *(uint8_t*)0x7fff001fee4c = t157;
    *(uint8_t*)0x7fff001fee4b = t158;
    *(uint8_t*)0x7fff001fee4a = t159;
    *(uint8_t*)0x7fff001fee49 = t160;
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
    *(uint8_t*)0x7fff001fee7f = t161;
    *(uint8_t*)0x7fff001fee7e = t162;
    *(uint8_t*)0x7fff001fee7d = t163;
    *(uint8_t*)0x7fff001fee7c = t164;
    *(uint8_t*)0x7fff001fee7b = t165;
    *(uint8_t*)0x7fff001fee7a = t166;
    *(uint8_t*)0x7fff001fee79 = t167;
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
    *(uint8_t*)0x7fff001fee27 = t168;
    *(uint8_t*)0x7fff001fee26 = t169;
    *(uint8_t*)0x7fff001fee25 = t170;
    *(uint8_t*)0x7fff001fee24 = t171;
    *(uint8_t*)0x7fff001fee23 = t172;
    *(uint8_t*)0x7fff001fee22 = t173;
    *(uint8_t*)0x7fff001fee21 = t174;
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
    *(uint8_t*)0x7fff001feebf = t175;
    *(uint8_t*)0x7fff001feebe = t176;
    *(uint8_t*)0x7fff001feebd = t177;
    *(uint8_t*)0x7fff001feebc = t178;
    *(uint8_t*)0x7fff001feebb = t179;
    *(uint8_t*)0x7fff001feeba = t180;
    *(uint8_t*)0x7fff001feeb9 = t181;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t182;
    *(uint8_t*)0x7fff001feec6 = t183;
    *(uint8_t*)0x7fff001feec5 = t184;
    *(uint8_t*)0x7fff001feec4 = t185;
    *(uint8_t*)0x7fff001feec3 = t186;
    *(uint8_t*)0x7fff001feec2 = t187;
    *(uint8_t*)0x7fff001feec1 = t188;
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
    *(uint8_t*)0x7fff001feee7 = t189;
    *(uint8_t*)0x7fff001feee6 = t190;
    *(uint8_t*)0x7fff001feee5 = t191;
    *(uint8_t*)0x7fff001feee4 = t192;
    *(uint8_t*)0x7fff001feee3 = t193;
    *(uint8_t*)0x7fff001feee2 = t194;
    *(uint8_t*)0x7fff001feee1 = t195;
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
    *(uint8_t*)0x7fff001feeff = t196;
    *(uint8_t*)0x7fff001feefe = t197;
    *(uint8_t*)0x7fff001feefd = t198;
    *(uint8_t*)0x7fff001feefc = t199;
    *(uint8_t*)0x7fff001feefb = t200;
    *(uint8_t*)0x7fff001feefa = t201;
    *(uint8_t*)0x7fff001feef9 = t202;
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
    *(uint8_t*)0x7fff001fef0f = t203;
    *(uint8_t*)0x7fff001fef0e = t204;
    *(uint8_t*)0x7fff001fef0d = t205;
    *(uint8_t*)0x7fff001fef0c = t206;
    *(uint8_t*)0x7fff001fef0b = t207;
    *(uint8_t*)0x7fff001fef0a = t208;
    *(uint8_t*)0x7fff001fef09 = t209;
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
    *(uint8_t*)0x7fff001fef37 = t210;
    *(uint8_t*)0x7fff001fef36 = t211;
    *(uint8_t*)0x7fff001fef35 = t212;
    *(uint8_t*)0x7fff001fef34 = t213;
    *(uint8_t*)0x7fff001fef33 = t214;
    *(uint8_t*)0x7fff001fef32 = t215;
    *(uint8_t*)0x7fff001fef31 = t216;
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
    *(uint8_t*)0x7fff001fef67 = t217;
    *(uint8_t*)0x7fff001fef66 = t218;
    *(uint8_t*)0x7fff001fef65 = t219;
    *(uint8_t*)0x7fff001fef64 = t220;
    *(uint8_t*)0x7fff001fef63 = t221;
    *(uint8_t*)0x7fff001fef62 = t222;
    *(uint8_t*)0x7fff001fef61 = t223;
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
    *(uint8_t*)0x7fff001fef7f = t224;
    *(uint8_t*)0x7fff001fef7e = t225;
    *(uint8_t*)0x7fff001fef7d = t226;
    *(uint8_t*)0x7fff001fef7c = t227;
    *(uint8_t*)0x7fff001fef7b = t228;
    *(uint8_t*)0x7fff001fef7a = t229;
    *(uint8_t*)0x7fff001fef79 = t230;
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
    *(uint8_t*)0x7fff001fefbf = t231;
    *(uint8_t*)0x7fff001fefbe = t232;
    *(uint8_t*)0x7fff001fefbd = t233;
    *(uint8_t*)0x7fff001fefbc = t234;
    *(uint8_t*)0x7fff001fefbb = t235;
    *(uint8_t*)0x7fff001fefba = t236;
    *(uint8_t*)0x7fff001fefb9 = t237;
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

    // 0x180390239: mov qword ptr [rsp + 0x198], r10
    *(uint8_t*)0x7fff001fefd7 = 0x0;
    *(uint8_t*)0x7fff001fefd6 = 0x0;
    *(uint8_t*)0x7fff001fefd5 = 0x0;
    *(uint8_t*)0x7fff001fefd4 = 0x0;
    *(uint8_t*)0x7fff001fefd3 = 0x0;
    *(uint8_t*)0x7fff001fefd2 = 0x0;
    *(uint8_t*)0x7fff001fefd1 = 0x0;
    *(uint64_t*)0x7fff001fefd0 = 0x0;

    // 0x1803ffc9e: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x18109871b: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x18109872c: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x181570081: push rbp
    *(uint8_t*)0x7fff001fee37 = t231;
    *(uint8_t*)0x7fff001fee36 = t232;
    *(uint8_t*)0x7fff001fee35 = t233;
    *(uint8_t*)0x7fff001fee34 = t234;
    *(uint8_t*)0x7fff001fee33 = t235;
    *(uint8_t*)0x7fff001fee32 = t236;
    *(uint8_t*)0x7fff001fee31 = t237;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x181570090: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0xd6;
    *(uint8_t*)0x7fff001fed86 = 0x9f;
    *(uint8_t*)0x7fff001fed85 = 0x67;
    *(uint8_t*)0x7fff001fed84 = 0xde;
    *(uint8_t*)0x7fff001fed83 = 0x93;
    *(uint8_t*)0x7fff001fed82 = 0x85;
    *(uint8_t*)0x7fff001fed81 = 0x96;
    *(uint64_t*)0x7fff001fed80 = v2792;

    // 0x18157009c: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t238;
    *(uint8_t*)0x7fff001fedbe = t239;
    *(uint8_t*)0x7fff001fedbd = t240;
    *(uint8_t*)0x7fff001fedbc = t241;
    *(uint8_t*)0x7fff001fedbb = t242;
    *(uint8_t*)0x7fff001fedba = t243;
    *(uint8_t*)0x7fff001fedb9 = t244;
    *(uint64_t*)0x7fff001fedb8 = v2805;

    // 0x1815700a5: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t245;
    *(uint8_t*)0x7fff001fedf6 = t246;
    *(uint8_t*)0x7fff001fedf5 = t247;
    *(uint8_t*)0x7fff001fedf4 = t248;
    *(uint8_t*)0x7fff001fedf3 = t249;
    *(uint8_t*)0x7fff001fedf2 = t250;
    *(uint8_t*)0x7fff001fedf1 = t251;
    *(uint64_t*)0x7fff001fedf0 = v2818;

    // 0x1815700b3: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t252;
    *(uint8_t*)0x7fff001fede6 = t253;
    *(uint8_t*)0x7fff001fede5 = t254;
    *(uint8_t*)0x7fff001fede4 = t255;
    *(uint8_t*)0x7fff001fede3 = t256;
    *(uint8_t*)0x7fff001fede2 = t257;
    *(uint8_t*)0x7fff001fede1 = t258;
    *(uint64_t*)0x7fff001fede0 = v2833;

    // 0x1815700bf: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = t259;
    *(uint8_t*)0x7fff001fed4e = t260;
    *(uint8_t*)0x7fff001fed4d = t261;
    *(uint8_t*)0x7fff001fed4c = t262;
    *(uint8_t*)0x7fff001fed4b = t263;
    *(uint8_t*)0x7fff001fed4a = t264;
    *(uint8_t*)0x7fff001fed49 = t265;
    *(uint64_t*)0x7fff001fed48 = v2846;

    // 0x1815700da: cmp r14, rax
    *(bytes<0>*)<sym> = 0x3d82493ae8a9eac7;

    // 0x1815700e0: mov qword ptr [rbp - 0x60], rcx
    *(uint64_t*)0x7fff001fedd0 = v2878;

    // 0x1815700f0: cmp r14, rax
    *(bytes<0>*)<sym> = 0x3d82493ae8a9eac8;

    // 0x18157010b: mov qword ptr [rbp - 0xa8], rsi
    *(uint8_t*)0x7fff001fed8f = t266;
    *(uint8_t*)0x7fff001fed8e = t267;
    *(uint8_t*)0x7fff001fed8d = t268;
    *(uint8_t*)0x7fff001fed8c = t269;
    *(uint8_t*)0x7fff001fed8b = t270;
    *(uint8_t*)0x7fff001fed8a = t271;
    *(uint8_t*)0x7fff001fed89 = t272;
    *(uint64_t*)0x7fff001fed88 = v2910;

    // 0x181570126: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t273;
    *(uint8_t*)0x7fff001fee0e = t274;
    *(uint8_t*)0x7fff001fee0d = t275;
    *(uint8_t*)0x7fff001fee0c = t276;
    *(uint8_t*)0x7fff001fee0b = t277;
    *(uint8_t*)0x7fff001fee0a = t278;
    *(uint8_t*)0x7fff001fee09 = t279;
    *(uint64_t*)0x7fff001fee08 = v2941;

    // 0x181570132: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x7f;
    *(uint8_t*)0x7fff001fed5c = 0xff;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x1f;
    *(uint8_t*)0x7fff001fed59 = 0xf0;
    *(uint64_t*)0x7fff001fed58 = v2954;

    // 0x181570141: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t280;
    *(uint8_t*)0x7fff001fedb6 = t281;
    *(uint8_t*)0x7fff001fedb5 = t282;
    *(uint8_t*)0x7fff001fedb4 = t283;
    *(uint8_t*)0x7fff001fedb3 = t284;
    *(uint8_t*)0x7fff001fedb2 = t285;
    *(uint8_t*)0x7fff001fedb1 = t286;
    *(uint64_t*)0x7fff001fedb0 = v2967;

    // 0x18157014d: mov qword ptr [rbp - 0x88], rcx
    *(uint64_t*)0x7fff001feda8 = v2980;

    // 0x18157015c: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t287;
    *(uint8_t*)0x7fff001fedfe = t288;
    *(uint8_t*)0x7fff001fedfd = t289;
    *(uint8_t*)0x7fff001fedfc = t290;
    *(uint8_t*)0x7fff001fedfb = t291;
    *(uint8_t*)0x7fff001fedfa = t292;
    *(uint8_t*)0x7fff001fedf9 = t293;
    *(uint64_t*)0x7fff001fedf8 = v2993;

    // 0x181570168: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t294;
    *(uint8_t*)0x7fff001fedee = t295;
    *(uint8_t*)0x7fff001feded = t296;
    *(uint8_t*)0x7fff001fedec = t297;
    *(uint8_t*)0x7fff001fedeb = t298;
    *(uint8_t*)0x7fff001fedea = t299;
    *(uint8_t*)0x7fff001fede9 = t300;
    *(uint64_t*)0x7fff001fede8 = v3006;

    // 0x18157016f: mov qword ptr [rbp - 0x98], r12
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x7f;
    *(uint8_t*)0x7fff001fed9c = 0xff;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x1f;
    *(uint8_t*)0x7fff001fed99 = 0xee;
    *(uint64_t*)0x7fff001fed98 = v2673;

    // 0x181570185: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = t301;
    *(uint8_t*)0x7fff001fee2e = t302;
    *(uint8_t*)0x7fff001fee2d = t303;
    *(uint8_t*)0x7fff001fee2c = t304;
    *(uint8_t*)0x7fff001fee2b = t305;
    *(uint8_t*)0x7fff001fee2a = t306;
    *(uint8_t*)0x7fff001fee29 = t307;
    *(uint64_t*)0x7fff001fee28 = v3034;

    // 0x1815701a8: cmp r9, r8
    *(bytes<0>*)<sym> = v3062;

    // 0x1815701df: mov qword ptr [rsi + rdx], r8
    *(uint64_t*)0x7fff001fed28 = v3127;

    // 0x181570200: mov qword ptr [rbp - 0xe0], r11
    *(uint8_t*)0x7fff001fed57 = t308;
    *(uint8_t*)0x7fff001fed56 = t309;
    *(uint8_t*)0x7fff001fed55 = t310;
    *(uint8_t*)0x7fff001fed54 = t311;
    *(uint8_t*)0x7fff001fed53 = t312;
    *(uint8_t*)0x7fff001fed52 = t313;
    *(uint8_t*)0x7fff001fed51 = t314;
    *(uint64_t*)0x7fff001fed50 = v2939;

    // 0x18157020e: mov qword ptr [rdx + r11], rsi
    *(uint64_t*)0x7fff001fed28 = v3171;

    // 0x181570279: mov qword ptr [rbp - 0xd0], r10
    *(uint8_t*)0x7fff001fed67 = 0x9a;
    *(uint8_t*)0x7fff001fed66 = 0x3b;
    *(uint8_t*)0x7fff001fed65 = 0xbb;
    *(uint8_t*)0x7fff001fed64 = 0x3b;
    *(uint8_t*)0x7fff001fed63 = 0x9c;
    *(uint8_t*)0x7fff001fed62 = 0x2a;
    *(uint8_t*)0x7fff001fed61 = 0x30;
    *(uint64_t*)0x7fff001fed60 = v3312;

    // 0x181570290: mov qword ptr [rbp - 0x58], r9
    *(uint64_t*)0x7fff001fedd8 = v3332;

    // 0x1815702a2: cmp r14, r9
    *(bytes<0>*)<sym> = 0x19fb32fa71859107;

    // 0x1815702b5: cmp r14, r15
    *(bytes<0>*)<sym> = 0x19fb32fa71859108;

    // 0x1815702bb: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v3386;

    // 0x1815702ef: cmp r14, r15
    *(bytes<0>*)<sym> = 0x716c076a71c0ee58;

    // 0x1815702ff: mov qword ptr [r15 + rsi], r13
    *(uint8_t*)0x7fff001fed2f = 0xc1;
    *(uint8_t*)0x7fff001fed2e = 0xf5;
    *(uint8_t*)0x7fff001fed2d = 0x8c;
    *(uint8_t*)0x7fff001fed2c = 0x7c;
    *(uint8_t*)0x7fff001fed2b = 0x24;
    *(uint8_t*)0x7fff001fed2a = 0xbf;
    *(uint8_t*)0x7fff001fed29 = 0xd2;
    *(uint64_t*)0x7fff001fed28 = v3340;

    // 0x181570329: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x1;
    *(uint8_t*)0x7fff001fed43 = 0x7f;
    *(uint8_t*)0x7fff001fed42 = 0xff;
    *(uint8_t*)0x7fff001fed41 = 0xb6;
    *(uint64_t*)0x7fff001fed40 = v3117;

    // 0x18157033a: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v3455;

    // 0x181570364: mov qword ptr [rbp - 0x100], r14
    *(uint8_t*)0x7fff001fed37 = 0xc1;
    *(uint8_t*)0x7fff001fed36 = 0x9b;
    *(uint8_t*)0x7fff001fed35 = 0x6d;
    *(uint8_t*)0x7fff001fed34 = 0x83;
    *(uint8_t*)0x7fff001fed33 = 0x6e;
    *(uint8_t*)0x7fff001fed32 = 0xa9;
    *(uint8_t*)0x7fff001fed31 = 0x9;
    *(uint64_t*)0x7fff001fed30 = v3582;

    // 0x181570378: mov qword ptr [rbp - 0xf8], r11
    *(uint8_t*)0x7fff001fed3f = 0x3e;
    *(uint8_t*)0x7fff001fed3e = 0x64;
    *(uint8_t*)0x7fff001fed3d = 0x92;
    *(uint8_t*)0x7fff001fed3c = 0x7c;
    *(uint8_t*)0x7fff001fed3b = 0x91;
    *(uint8_t*)0x7fff001fed3a = 0x56;
    *(uint8_t*)0x7fff001fed39 = 0xf6;
    *(uint64_t*)0x7fff001fed38 = v3603;

    // 0x181570393: mov qword ptr [r11 + r8], rsi
    *(uint8_t*)0x180320c5f = 0x0;
    *(uint8_t*)0x180320c5e = 0x0;
    *(uint8_t*)0x180320c5d = 0x0;
    *(uint8_t*)0x180320c5c = 0x0;
    *(uint8_t*)0x180320c5b = 0x0;
    *(uint8_t*)0x180320c5a = 0x0;
    *(uint8_t*)0x180320c59 = 0x0;
    *(uint64_t*)0x180320c58 = v3628;

    // 0x1815703c6: mov qword ptr [rbp - 0x70], rax
    *(uint64_t*)0x7fff001fedc0 = v3692;

    // 0x181570413: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v3779;

    // 0x181570539: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xf49ccaf6ea26a0d4;

    // 0x181570549: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v4139;

    // 0x181570600: mov qword ptr [rbp - 8], rsi
    *(uint64_t*)0x7fff001fee28 = v4352;

    // 0x181570658: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x275ad5b72c337717;

    // 0x18157066c: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v4474;

    // 0x1815707b0: mov qword ptr [rbp - 0xb8], r10
    *(uint8_t*)0x7fff001fed7f = 0x69;
    *(uint8_t*)0x7fff001fed7e = 0x38;
    *(uint8_t*)0x7fff001fed7d = 0xaf;
    *(uint8_t*)0x7fff001fed7c = 0xde;
    *(uint8_t*)0x7fff001fed7b = 0x6c;
    *(uint8_t*)0x7fff001fed7a = 0xab;
    *(uint8_t*)0x7fff001fed79 = 0xc2;
    *(uint64_t*)0x7fff001fed78 = v4348;

    // 0x1815707ca: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v4889;

    // 0x1815707e0: and eax, r9d
    *(bytes<0>*)<sym> = t315;

    // 0x1815707e3: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t316;
    *(uint8_t*)0x7fff001fee26 = t317;
    *(uint8_t*)0x7fff001fee25 = t318;
    *(uint8_t*)0x7fff001fee24 = t319;
    *(uint8_t*)0x7fff001fee23 = t320;
    *(uint8_t*)0x7fff001fee22 = t321;
    *(uint8_t*)0x7fff001fee21 = t322;
    *(uint64_t*)0x7fff001fee20 = v4918;

    // 0x181570816: mov qword ptr [rbp - 0xc8], r9
    *(uint8_t*)0x7fff001fed6f = t323;
    *(uint8_t*)0x7fff001fed6e = t324;
    *(uint8_t*)0x7fff001fed6d = t325;
    *(uint8_t*)0x7fff001fed6c = t326;
    *(uint8_t*)0x7fff001fed6b = t327;
    *(uint8_t*)0x7fff001fed6a = t328;
    *(uint8_t*)0x7fff001fed69 = t329;
    *(uint64_t*)0x7fff001fed68 = v4987;

    // 0x1815708fe: mov qword ptr [rbp - 0x68], r10
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v5253;

    // 0x18157094b: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x20df18277f3c2a2a;

    // 0x181570960: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v5365;

    // 0x1815709d7: mov qword ptr [rbp - 0x18], r10
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5422;

    // 0x1815709e1: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t330;
    *(uint8_t*)0x7fff001fee06 = t331;
    *(uint8_t*)0x7fff001fee05 = t332;
    *(uint8_t*)0x7fff001fee04 = t333;
    *(uint8_t*)0x7fff001fee03 = t334;
    *(uint8_t*)0x7fff001fee02 = t335;
    *(uint8_t*)0x7fff001fee01 = t336;
    *(uint64_t*)0x7fff001fee00 = v5532;

    // 0x181570a6d: mov qword ptr [r14], r9
    *(uint8_t*)0x7fff001fee47 = t337;
    *(uint8_t*)0x7fff001fee46 = t338;
    *(uint8_t*)0x7fff001fee45 = t339;
    *(uint8_t*)0x7fff001fee44 = t340;
    *(uint8_t*)0x7fff001fee43 = t341;
    *(uint8_t*)0x7fff001fee42 = t342;
    *(uint8_t*)0x7fff001fee41 = t343;
    *(uint64_t*)0x7fff001fee40 = v5540;

    // 0x181570a70: mov qword ptr [r14 + 0x38], rax
    *(uint8_t*)0x7fff001fee7f = t344;
    *(uint8_t*)0x7fff001fee7e = t345;
    *(uint8_t*)0x7fff001fee7d = t346;
    *(uint8_t*)0x7fff001fee7c = t347;
    *(uint8_t*)0x7fff001fee7b = t348;
    *(uint8_t*)0x7fff001fee7a = t349;
    *(uint8_t*)0x7fff001fee79 = t350;
    *(uint64_t*)0x7fff001fee78 = v5727;

    // 0x181570a88: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x37;
    *(uint8_t*)0x7fff001fedf6 = 0x78;
    *(uint8_t*)0x7fff001fedf5 = 0xf5;
    *(uint8_t*)0x7fff001fedf4 = 0x59;
    *(uint8_t*)0x7fff001fedf3 = 0x12;
    *(uint8_t*)0x7fff001fedf2 = 0xf1;
    *(uint8_t*)0x7fff001fedf1 = 0xf5;
    *(uint64_t*)0x7fff001fedf0 = v5763;

    // 0x181570aa3: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0xd1;
    *(uint8_t*)0x7fff001fee0e = 0x43;
    *(uint8_t*)0x7fff001fee0d = 0x59;
    *(uint8_t*)0x7fff001fee0c = 0x8a;
    *(uint8_t*)0x7fff001fee0b = 0x32;
    *(uint8_t*)0x7fff001fee0a = 0x6a;
    *(uint8_t*)0x7fff001fee09 = 0x48;
    *(uint64_t*)0x7fff001fee08 = v5793;

    // 0x181570af3: mov qword ptr [rbp - 0x50], r9
    *(uint8_t*)0x7fff001fede7 = 0x74;
    *(uint8_t*)0x7fff001fede6 = 0x38;
    *(uint8_t*)0x7fff001fede5 = 0x90;
    *(uint8_t*)0x7fff001fede4 = 0x67;
    *(uint8_t*)0x7fff001fede3 = 0x3e;
    *(uint8_t*)0x7fff001fede2 = 0xeb;
    *(uint8_t*)0x7fff001fede1 = 0xe1;
    *(uint64_t*)0x7fff001fede0 = v5906;

    // 0x181570b35: mov qword ptr [r14 + 0x78], rsi
    *(uint8_t*)0x7fff001feebf = t351;
    *(uint8_t*)0x7fff001feebe = t352;
    *(uint8_t*)0x7fff001feebd = t353;
    *(uint8_t*)0x7fff001feebc = t354;
    *(uint8_t*)0x7fff001feebb = t355;
    *(uint8_t*)0x7fff001feeba = t356;
    *(uint8_t*)0x7fff001feeb9 = t357;
    *(uint64_t*)0x7fff001feeb8 = v6016;

    // 0x181570b49: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x3e;
    *(uint8_t*)0x7fff001fedfe = 0x4;
    *(uint8_t*)0x7fff001fedfd = 0x59;
    *(uint8_t*)0x7fff001fedfc = 0x3f;
    *(uint8_t*)0x7fff001fedfb = 0x44;
    *(uint8_t*)0x7fff001fedfa = 0x7e;
    *(uint8_t*)0x7fff001fedf9 = 0x36;
    *(uint64_t*)0x7fff001fedf8 = v6039;

    // 0x181570b50: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0x3e;
    *(uint8_t*)0x7fff001fedee = 0x4;
    *(uint8_t*)0x7fff001feded = 0xd9;
    *(uint8_t*)0x7fff001fedec = 0x3e;
    *(uint8_t*)0x7fff001fedeb = 0x44;
    *(uint8_t*)0x7fff001fedea = 0x9e;
    *(uint8_t*)0x7fff001fede9 = 0x26;
    *(uint64_t*)0x7fff001fede8 = v6057;

    // 0x181570bae: sub qword ptr [rbp - 0xa8], r8
    *(uint8_t*)0x7fff001fed8f = t358;
    *(uint8_t*)0x7fff001fed8e = t359;
    *(uint8_t*)0x7fff001fed8d = t360;
    *(uint8_t*)0x7fff001fed8c = t361;
    *(uint8_t*)0x7fff001fed8b = t362;
    *(uint8_t*)0x7fff001fed8a = t363;
    *(uint8_t*)0x7fff001fed89 = t364;
    *(uint64_t*)0x7fff001fed88 = t121;

    // 0x181570c16: mov qword ptr [r13 + 0x80], r14
    *(uint8_t*)0x7fff001feec7 = t365;
    *(uint8_t*)0x7fff001feec6 = t366;
    *(uint8_t*)0x7fff001feec5 = t367;
    *(uint8_t*)0x7fff001feec4 = t368;
    *(uint8_t*)0x7fff001feec3 = t369;
    *(uint8_t*)0x7fff001feec2 = t370;
    *(uint8_t*)0x7fff001feec1 = t371;
    *(uint64_t*)0x7fff001feec0 = v6328;

    // 0x181570c4d: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t372;
    *(uint8_t*)0x7fff001fedbe = t373;
    *(uint8_t*)0x7fff001fedbd = t374;
    *(uint8_t*)0x7fff001fedbc = t375;
    *(uint8_t*)0x7fff001fedbb = t376;
    *(uint8_t*)0x7fff001fedba = t377;
    *(uint8_t*)0x7fff001fedb9 = t378;
    *(uint64_t*)0x7fff001fedb8 = v6393;

    // 0x181570c5f: mov qword ptr [rbp - 0x58], rsi
    *(uint8_t*)0x7fff001feddf = t379;
    *(uint8_t*)0x7fff001fedde = t380;
    *(uint8_t*)0x7fff001feddd = t381;
    *(uint8_t*)0x7fff001feddc = t382;
    *(uint8_t*)0x7fff001feddb = t383;
    *(uint8_t*)0x7fff001fedda = t384;
    *(uint8_t*)0x7fff001fedd9 = t385;
    *(uint64_t*)0x7fff001fedd8 = v6416;

    // 0x181570c8c: mov qword ptr [rbp - 8], rsi
    *(uint8_t*)0x7fff001fee2f = 0xfd;
    *(uint8_t*)0x7fff001fee2e = 0x93;
    *(uint8_t*)0x7fff001fee2d = 0x93;
    *(uint8_t*)0x7fff001fee2c = 0x5;
    *(uint8_t*)0x7fff001fee2b = 0xd7;
    *(uint8_t*)0x7fff001fee2a = 0xde;
    *(uint8_t*)0x7fff001fee29 = 0xab;
    *(uint64_t*)0x7fff001fee28 = v6458;

    // 0x181570cb1: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v6507;

    // 0x181570cb8: mov qword ptr [rbp - 0x70], rdi
    *(uint8_t*)0x7fff001fedc7 = t386;
    *(uint8_t*)0x7fff001fedc6 = t387;
    *(uint8_t*)0x7fff001fedc5 = t388;
    *(uint8_t*)0x7fff001fedc4 = t389;
    *(uint8_t*)0x7fff001fedc3 = t390;
    *(uint8_t*)0x7fff001fedc2 = t391;
    *(uint8_t*)0x7fff001fedc1 = t392;
    *(uint64_t*)0x7fff001fedc0 = v6524;

    // 0x181570cdf: mov qword ptr [rbp - 0x88], rsi
    *(uint8_t*)0x7fff001fedaf = t393;
    *(uint8_t*)0x7fff001fedae = t394;
    *(uint8_t*)0x7fff001fedad = t395;
    *(uint8_t*)0x7fff001fedac = t396;
    *(uint8_t*)0x7fff001fedab = t397;
    *(uint8_t*)0x7fff001fedaa = t398;
    *(uint8_t*)0x7fff001feda9 = t399;
    *(uint64_t*)0x7fff001feda8 = v6577;

    // 0x181570ce9: mov qword ptr [rbp - 0x20], rsi
    *(uint8_t*)0x7fff001fee17 = t400;
    *(uint8_t*)0x7fff001fee16 = t401;
    *(uint8_t*)0x7fff001fee15 = t402;
    *(uint8_t*)0x7fff001fee14 = t403;
    *(uint8_t*)0x7fff001fee13 = t404;
    *(uint8_t*)0x7fff001fee12 = t405;
    *(uint8_t*)0x7fff001fee11 = t406;
    *(uint64_t*)0x7fff001fee10 = v6592;

    // 0x181570cf0: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t407;
    *(uint8_t*)0x7fff001fedb6 = t408;
    *(uint8_t*)0x7fff001fedb5 = t409;
    *(uint8_t*)0x7fff001fedb4 = t410;
    *(uint8_t*)0x7fff001fedb3 = t411;
    *(uint8_t*)0x7fff001fedb2 = t412;
    *(uint8_t*)0x7fff001fedb1 = t413;
    *(uint64_t*)0x7fff001fedb0 = v6611;

    // 0x181570d77: mov qword ptr [r8 + 0xa0], rax
    *(uint8_t*)0x7fff001feee7 = t414;
    *(uint8_t*)0x7fff001feee6 = t415;
    *(uint8_t*)0x7fff001feee5 = t416;
    *(uint8_t*)0x7fff001feee4 = t417;
    *(uint8_t*)0x7fff001feee3 = t418;
    *(uint8_t*)0x7fff001feee2 = t419;
    *(uint8_t*)0x7fff001feee1 = t420;
    *(uint64_t*)0x7fff001feee0 = v6780;

    // 0x181570dbc: mov qword ptr [r8 + 0xc8], rsi
    *(uint8_t*)0x7fff001fef0f = t421;
    *(uint8_t*)0x7fff001fef0e = t422;
    *(uint8_t*)0x7fff001fef0d = t423;
    *(uint8_t*)0x7fff001fef0c = t424;
    *(uint8_t*)0x7fff001fef0b = t425;
    *(uint8_t*)0x7fff001fef0a = t426;
    *(uint8_t*)0x7fff001fef09 = t427;
    *(uint64_t*)0x7fff001fef08 = v6889;

    // 0x181570e14: mov qword ptr [r10 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = t428;
    *(uint8_t*)0x7fff001fef36 = t429;
    *(uint8_t*)0x7fff001fef35 = t430;
    *(uint8_t*)0x7fff001fef34 = t431;
    *(uint8_t*)0x7fff001fef33 = t432;
    *(uint8_t*)0x7fff001fef32 = t433;
    *(uint8_t*)0x7fff001fef31 = t434;
    *(uint64_t*)0x7fff001fef30 = v7006;

    // 0x181570e33: mov qword ptr [r10 + 0x170], rbx
    *(uint8_t*)0x7fff001fefb7 = t435;
    *(uint8_t*)0x7fff001fefb6 = t436;
    *(uint8_t*)0x7fff001fefb5 = t437;
    *(uint8_t*)0x7fff001fefb4 = t438;
    *(uint8_t*)0x7fff001fefb3 = t439;
    *(uint8_t*)0x7fff001fefb2 = t440;
    *(uint8_t*)0x7fff001fefb1 = t441;
    *(uint64_t*)0x7fff001fefb0 = v7043;

    // 0x181570e52: mov qword ptr [r10 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t442;
    *(uint8_t*)0x7fff001fefde = t443;
    *(uint8_t*)0x7fff001fefdd = t444;
    *(uint8_t*)0x7fff001fefdc = t445;
    *(uint8_t*)0x7fff001fefdb = t446;
    *(uint8_t*)0x7fff001fefda = t447;
    *(uint8_t*)0x7fff001fefd9 = t448;
    *(uint64_t*)0x7fff001fefd8 = v7074;

    // 0x1803ca9de: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3c;
    *(uint8_t*)0x7fff001fee39 = 0xa9;
    *(uint64_t*)0x7fff001fee38 = 0x1803ca9e3;

    // 0x1803ca9eb: call 0x18014a172
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3c;
    *(uint8_t*)0x7fff001feff9 = 0xa9;
    *(uint64_t*)0x7fff001feff8 = 0x1803ca9f0;

    // 0x18014a172: push rsi
    *(uint8_t*)0x7fff001feff7 = t449;
    *(uint8_t*)0x7fff001feff6 = t450;
    *(uint8_t*)0x7fff001feff5 = t451;
    *(uint8_t*)0x7fff001feff4 = t452;
    *(uint8_t*)0x7fff001feff3 = t453;
    *(uint8_t*)0x7fff001feff2 = t454;
    *(uint8_t*)0x7fff001feff1 = t455;
    *(uint64_t*)0x7fff001feff0 = v7285;

    // 0x18014a173: push rdi
    *(uint8_t*)0x7fff001fefef = t456;
    *(uint8_t*)0x7fff001fefee = t457;
    *(uint8_t*)0x7fff001fefed = t458;
    *(uint8_t*)0x7fff001fefec = t459;
    *(uint8_t*)0x7fff001fefeb = t460;
    *(uint8_t*)0x7fff001fefea = t461;
    *(uint8_t*)0x7fff001fefe9 = t462;
    *(uint64_t*)0x7fff001fefe8 = v7243;

    // 0x18014a174: push rbx
    *(uint8_t*)0x7fff001fefe7 = t463;
    *(uint8_t*)0x7fff001fefe6 = t464;
    *(uint8_t*)0x7fff001fefe5 = t465;
    *(uint8_t*)0x7fff001fefe4 = t466;
    *(uint8_t*)0x7fff001fefe3 = t467;
    *(uint8_t*)0x7fff001fefe2 = t468;
    *(uint8_t*)0x7fff001fefe1 = t469;
    *(uint64_t*)0x7fff001fefe0 = v7277;

    // 0x18014a1c2: test r9, r9
    *(bytes<0>*)<sym> = v7271;

    // 0x18014a1e5: test r9, rcx
    *(bytes<0>*)<sym> = t470;
```
