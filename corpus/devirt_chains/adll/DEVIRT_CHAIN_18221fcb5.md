# Devirtualized pseudocode — chain adll_18221fcb5

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x18221fcb5` |
| seed | `0x6b154f7c05a9fd38` |
| insns_emulated | `1028` |
| expected_insns | `937` |
| halt_reason | `cpu_fault=1 (disasm='div r8' va=0x18005c69d)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x18005c69d` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 924 |
| raw mem_writes | 1123 |
| stmts after lifting | 2047 |
| constant-only writes before fold | 1148 |
| constant-only writes after fold  | 1148 |
| byte-stores coalesced | 109 |
| stmts killed by DCE | 558 |
| CSE duplicate RHS avoided | 14 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.05 |

## Final register state (meta.final_regs)

```
   rax = 0xffffffffffffffff
   rcx = 0x8b49c41cd1dd4635
   rdx = 0xf86242f207abbf3f
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefe0
   rip = 0x18005c69d
```

## CSE common sub-expressions

```
    t1 = (v2805 - v2822)
    t2 = (v2932 - v2822)
    t3 = (v4035 - v2822)
    t4 = (v2822 - v4033)
    t5 = (v4071 - v4064)
    t6 = (v4087 + v4079)
    t7 = (v4110 - v4097)
    t8 = (v4126 + v4118)
    t9 = (v4064 + v4033)
   t10 = (v4136 + v4097)
   t11 = (v4144 + v4152)
   t12 = (v4542 ^ v4538)
   t13 = (v4544 * v4538)
   t14 = (v4555 >> 0x3c)
   t15 = (v4564 >> 0x20)
   t16 = (v4566 >> (zext<64>(extract<7:0>(v4557)) & 0x3f))
   t17 = (v4573 ^ v4551)
   t18 = (v4589 ^ v4587)
   t19 = (v4593 * v4587)
   t20 = (v4604 >> 0x3c)
   t21 = (v4613 >> 0x20)
   t22 = (v4615 >> (zext<64>(extract<7:0>(v4606)) & 0x3f))
   t23 = (v4580 * v4538)
   t24 = (v4622 ^ v4600)
   t25 = (v4633 * v4587)
   t26 = (v4629 ^ v4640)
   t27 = (v4653 ^ v4651)
   t28 = (v4655 * v4651)
   t29 = (v4666 >> 0x3c)
   t30 = (v4675 >> 0x20)
   t31 = (v4677 >> (zext<64>(extract<7:0>(v4668)) & 0x3f))
   t32 = (v4691 ^ v4644)
   t33 = (v4684 ^ v4662)
   t34 = (v4700 * v4651)
   t35 = (v4707 ^ v4640)
   t36 = (v4718 ^ v4711)
   t37 = (v4720 | v4693)
   t38 = concat(extract<63:8>(v4540), ((v4772 == 1) ? 0x1 : 0x0))
   t39 = concat(extract<63:8>(v4540), (((v4772 == 1) ? 0x1 : 0x0) & 0x1))
   t40 = (v4785 ^ v4783)
   t41 = (v4787 * v4783)
   t42 = (v4798 >> 0x3c)
   t43 = (v4807 >> 0x20)
   t44 = (v4809 >> (zext<64>(extract<7:0>(v4800)) & 0x3f))
   t45 = (v4816 ^ v4794)
   t46 = (v4823 * v4783)
   t47 = (v4830 ^ v4640)
   t48 = concat(0x0, ((v4856 == 1) ? 0x1 : 0x0))
   t49 = (v4864 ^ v4862)
   t50 = (v4866 * v4862)
   t51 = (v4877 >> 0x3c)
   t52 = (v4886 >> 0x20)
   t53 = (v4888 >> (zext<64>(extract<7:0>(v4879)) & 0x3f))
   t54 = zext<?>(v4903)
   t55 = zext<?>(v4906)
   t56 = (v4895 ^ v4873)
   t57 = (v4925 * v4862)
   t58 = (v4932 ^ v4640)
   t59 = (v4962 - v4954)
   t60 = (v4972 + v4964)
   t61 = (v4974 * v4907)
   t62 = (v4982 + v4954)
   t63 = (v5279 - v4986)
   t64 = (v5388 - v4986)
   t65 = (v5395 - v5302)
   t66 = (v5464 + v5403)
   t67 = (v5706 + v4986)
   t68 = (v5716 - v5708)
   t69 = (v5774 * v5776)
   t70 = (v5776 - v4996)
   t71 = (v5801 * v5793)
   t72 = (v5803 + v4996)
   t73 = (v5820 - v5807)
   t74 = (v5803 + v5830)
   t75 = (v5793 - v5834)
   t76 = -(v5834)
   t77 = (v5850 - v4996)
   t78 = (v5935 - v4986)
   t79 = (v5953 - v5302)
   t80 = (v5969 - v5739)
   t81 = (v5985 + v5977)
   t82 = (v5708 + v2792)
   t83 = (v5995 + v5739)
   t84 = (v6011 + v6003)
   t85 = (v6056 * v6058)
   t86 = (v6048 + v6058)
   t87 = (v6060 + v6048)
   t88 = (v6064 - v6078)
   t89 = (v6066 - v6078)
   t90 = (v6093 - v6214)
   t91 = (v6214 + v6119)
   t92 = (v5869 + v5778)
   t93 = (v5830 + v5807)
   t94 = (v6306 - v6322)
   t95 = (v6314 + v6322)
   t96 = (v6367 + v6375)
   t97 = (v6377 - v6134)
   t98 = (v6391 * v6375)
   t99 = (v6393 + v6367)
  t100 = (v6397 - v6134)
  t101 = (v6415 - v6387)
  t102 = (v6387 + v6423)
  t103 = -(v6470)
  t104 = (v6470 + v6486)
  t105 = (v6498 * v6500)
  t106 = (v6500 - v6490)
  t107 = (v6516 * v6506)
  t108 = (v6423 - v6490)
  t109 = (v6522 - v6518)
  t110 = (v6506 - v6518)
  t111 = (v6544 - v6540)
  t112 = (v6486 + v6518)
  t113 = (v6568 - v6560)
  t114 = (v6502 - v6490)
  t115 = (v6578 - v6518)
  t116 = (v6518 + v6490)
  t117 = (v6606 - v6540)
  t118 = (v6622 - v6540)
  t119 = (v6594 + v6540)
  t120 = (v6630 - v6656)
  t121 = (v6646 + v6656)
  t122 = (v6738 * v6740)
  t123 = (v6740 - v6730)
  t124 = (v6754 * v6514)
  t125 = (v6762 - v6756)
  t126 = (v6756 + v6780)
  t127 = (v6746 - v6784)
  t128 = (v6800 - v6756)
  t129 = (v6808 - v6780)
  t130 = (v6832 + v6824)
  t131 = (v6784 + v6770)
  t132 = (v6742 - v6770)
  t133 = (v6850 - v6756)
  t134 = (v6858 - v6780)
  t135 = (v6874 + v6890)
  t136 = (v6882 - v6890)
  t137 = (v6935 - v6933)
  t138 = (v6977 | v6984)
  t139 = (v7003 * v6984)
  t140 = (v6933 + v6947)
  t141 = (v7023 * v7025)
  t142 = (v7025 - v7015)
  t143 = (v6984 * v7031)
  t144 = (v7043 - v7015)
  t145 = (v7045 - v7039)
  t146 = (v7031 - v7039)
  t147 = (v7065 - v7061)
  t148 = (v6947 + v7039)
  t149 = (v6937 - v7081)
  t150 = (v7027 - v7015)
  t151 = (v7097 - v7039)
  t152 = (v7039 + v7015)
  t153 = (v7129 - v7061)
  t154 = (v7145 - v7061)
  t155 = (v7113 + v7061)
  t156 = (v7153 - v7179)
  t157 = (v7169 + v7179)
  t158 = (v7248 * v7238)
  t159 = (v7261 - v7255)
  t160 = (v7277 + v7269)
  t161 = (v7238 - v7255)
  t162 = (v7255 + v7226)
  t163 = (v7287 - v7303)
  t164 = (v7295 + v7303)
  t165 = (v7323 + v7315)
  t166 = (v7358 - v7356)
  t167 = (v7368 + v7360)
  t168 = (v7356 + v2792)
  t169 = (v7388 + v7386)
  t170 = (v6993 - v7011)
  t171 = (v7435 + v7427)
  t172 = (v7427 - v7445)
  t173 = (v7457 + v7449)
  t174 = (v7479 + v7471)
  t175 = (v7471 - v7489)
  t176 = (v7501 + v7493)
  t177 = (v7523 + v7011)
  t178 = (v7531 + v7445)
  t179 = (v7547 + v7489)
  t180 = (v7571 + v7563)
  t181 = (v7573 + v6025)
  t182 = (v7733 * v7731)
  t183 = (v7739 >> 0x20)
  t184 = (v7748 >> 0x3c)
  t185 = (v7741 >> (zext<64>(extract<7:0>(v7750)) & 0x3f))
  t186 = (v7757 ^ v7735)
  t187 = (v7764 * v7731)
  t188 = (v7771 ^ v7623)
  t189 = (v7782 * v7775)
  t190 = (v7788 ^ v7784)
  t191 = (v7775 * v7805)
  t192 = (v7811 ^ v7807)
  t193 = (v7830 * v7729)
  t194 = extract<127:64>((zext<?>(v7830) * zext<?>(v7729)))
  t195 = extract<63:0>(bvudiv(concat(v7833, v7832), zext<?>(v7633)))
  t196 = extract<63:0>(bvurem(concat(v7833, v7832), zext<?>(v7633)))
  t197 = extract<63:56>(v2056)
  t198 = extract<55:48>(v2056)
  t199 = extract<47:40>(v2056)
  t200 = extract<39:32>(v2056)
  t201 = extract<31:24>(v2056)
  t202 = extract<23:16>(v2056)
  t203 = extract<15:8>(v2056)
  t204 = extract<63:56>(v2055)
  t205 = extract<55:48>(v2055)
  t206 = extract<47:40>(v2055)
  t207 = extract<39:32>(v2055)
  t208 = extract<31:24>(v2055)
  t209 = extract<23:16>(v2055)
  t210 = extract<15:8>(v2055)
  t211 = extract<63:56>(v2049)
  t212 = extract<55:48>(v2049)
  t213 = extract<47:40>(v2049)
  t214 = extract<39:32>(v2049)
  t215 = extract<31:24>(v2049)
  t216 = extract<23:16>(v2049)
  t217 = extract<15:8>(v2049)
  t218 = extract<63:56>(v2053)
  t219 = extract<55:48>(v2053)
  t220 = extract<47:40>(v2053)
  t221 = extract<39:32>(v2053)
  t222 = extract<31:24>(v2053)
  t223 = extract<23:16>(v2053)
  t224 = extract<15:8>(v2053)
  t225 = extract<63:56>(v2054)
  t226 = extract<55:48>(v2054)
  t227 = extract<47:40>(v2054)
  t228 = extract<39:32>(v2054)
  t229 = extract<31:24>(v2054)
  t230 = extract<23:16>(v2054)
  t231 = extract<15:8>(v2054)
  t232 = extract<63:56>(v2050)
  t233 = extract<55:48>(v2050)
  t234 = extract<47:40>(v2050)
  t235 = extract<39:32>(v2050)
  t236 = extract<31:24>(v2050)
  t237 = extract<23:16>(v2050)
  t238 = extract<15:8>(v2050)
  t239 = extract<63:56>(v2059)
  t240 = extract<55:48>(v2059)
  t241 = extract<47:40>(v2059)
  t242 = extract<39:32>(v2059)
  t243 = extract<31:24>(v2059)
  t244 = extract<23:16>(v2059)
  t245 = extract<15:8>(v2059)
  t246 = extract<63:56>(v2058)
  t247 = extract<55:48>(v2058)
  t248 = extract<47:40>(v2058)
  t249 = extract<39:32>(v2058)
  t250 = extract<31:24>(v2058)
  t251 = extract<23:16>(v2058)
  t252 = extract<15:8>(v2058)
  t253 = extract<63:56>(v2057)
  t254 = extract<55:48>(v2057)
  t255 = extract<47:40>(v2057)
  t256 = extract<39:32>(v2057)
  t257 = extract<31:24>(v2057)
  t258 = extract<23:16>(v2057)
  t259 = extract<15:8>(v2057)
  t260 = extract<63:56>(v2048)
  t261 = extract<55:48>(v2048)
  t262 = extract<47:40>(v2048)
  t263 = extract<39:32>(v2048)
  t264 = extract<31:24>(v2048)
  t265 = extract<23:16>(v2048)
  t266 = extract<15:8>(v2048)
  t267 = extract<63:56>(v2051)
  t268 = extract<55:48>(v2051)
  t269 = extract<47:40>(v2051)
  t270 = extract<39:32>(v2051)
  t271 = extract<31:24>(v2051)
  t272 = extract<23:16>(v2051)
  t273 = extract<15:8>(v2051)
  t274 = extract<63:56>(v2805)
  t275 = extract<55:48>(v2805)
  t276 = extract<47:40>(v2805)
  t277 = extract<39:32>(v2805)
  t278 = extract<31:24>(v2805)
  t279 = extract<23:16>(v2805)
  t280 = extract<15:8>(v2805)
  t281 = extract<63:56>(v2932)
  t282 = extract<55:48>(v2932)
  t283 = extract<47:40>(v2932)
  t284 = extract<39:32>(v2932)
  t285 = extract<31:24>(v2932)
  t286 = extract<23:16>(v2932)
  t287 = extract<15:8>(v2932)
  t288 = extract<63:56>(v3021)
  t289 = extract<55:48>(v3021)
  t290 = extract<47:40>(v3021)
  t291 = extract<39:32>(v3021)
  t292 = extract<31:24>(v3021)
  t293 = extract<23:16>(v3021)
  t294 = extract<15:8>(v3021)
  t295 = extract<63:56>(v3034)
  t296 = extract<55:48>(v3034)
  t297 = extract<47:40>(v3034)
  t298 = extract<39:32>(v3034)
  t299 = extract<31:24>(v3034)
  t300 = extract<23:16>(v3034)
  t301 = extract<15:8>(v3034)
  t302 = extract<63:56>(v3047)
  t303 = extract<55:48>(v3047)
  t304 = extract<47:40>(v3047)
  t305 = extract<39:32>(v3047)
  t306 = extract<31:24>(v3047)
  t307 = extract<23:16>(v3047)
  t308 = extract<15:8>(v3047)
  t309 = extract<63:56>(v3060)
  t310 = extract<55:48>(v3060)
  t311 = extract<47:40>(v3060)
  t312 = extract<39:32>(v3060)
  t313 = extract<31:24>(v3060)
  t314 = extract<23:16>(v3060)
  t315 = extract<15:8>(v3060)
  t316 = extract<63:56>(v3073)
  t317 = extract<55:48>(v3073)
  t318 = extract<47:40>(v3073)
  t319 = extract<39:32>(v3073)
  t320 = extract<31:24>(v3073)
  t321 = extract<23:16>(v3073)
  t322 = extract<15:8>(v3073)
  t323 = extract<63:56>(v3086)
  t324 = extract<55:48>(v3086)
  t325 = extract<47:40>(v3086)
  t326 = extract<39:32>(v3086)
  t327 = extract<31:24>(v3086)
  t328 = extract<23:16>(v3086)
  t329 = extract<15:8>(v3086)
  t330 = extract<63:56>(v3099)
  t331 = extract<55:48>(v3099)
  t332 = extract<47:40>(v3099)
  t333 = extract<39:32>(v3099)
  t334 = extract<31:24>(v3099)
  t335 = extract<23:16>(v3099)
  t336 = extract<15:8>(v3099)
  t337 = extract<63:56>(v3125)
  t338 = extract<55:48>(v3125)
  t339 = extract<47:40>(v3125)
  t340 = extract<39:32>(v3125)
  t341 = extract<31:24>(v3125)
  t342 = extract<23:16>(v3125)
  t343 = extract<15:8>(v3125)
  t344 = extract<63:56>(v3138)
  t345 = extract<55:48>(v3138)
  t346 = extract<47:40>(v3138)
  t347 = extract<39:32>(v3138)
  t348 = extract<31:24>(v3138)
  t349 = extract<23:16>(v3138)
  t350 = extract<15:8>(v3138)
  t351 = (v4834 - v4841)
  t352 = (((v4772 == 1) ? 0x1 : 0x0) & 0x1)
  t353 = zext<?>(v4902)
  t354 = (extract<31:0>(v4860) & v4903)
  t355 = extract<63:56>(v4907)
  t356 = extract<55:48>(v4907)
  t357 = extract<47:40>(v4907)
  t358 = extract<39:32>(v4907)
  t359 = extract<31:24>(v4906)
  t360 = extract<23:16>(v4906)
  t361 = extract<15:8>(v4906)
  t362 = extract<63:56>(v4936)
  t363 = extract<55:48>(v4936)
  t364 = extract<47:40>(v4936)
  t365 = extract<39:32>(v4936)
  t366 = extract<31:24>(v4936)
  t367 = extract<23:16>(v4936)
  t368 = extract<15:8>(v4936)
  t369 = extract<63:56>(v5302)
  t370 = extract<55:48>(v5302)
  t371 = extract<47:40>(v5302)
  t372 = extract<39:32>(v5302)
  t373 = extract<31:24>(v5302)
  t374 = extract<23:16>(v5302)
  t375 = extract<15:8>(v5302)
  t376 = extract<63:56>(v5778)
  t377 = extract<55:48>(v5778)
  t378 = extract<47:40>(v5778)
  t379 = extract<39:32>(v5778)
  t380 = extract<31:24>(v5778)
  t381 = extract<23:16>(v5778)
  t382 = extract<15:8>(v5778)
  t383 = extract<63:56>(v5807)
  t384 = extract<55:48>(v5807)
  t385 = extract<47:40>(v5807)
  t386 = extract<39:32>(v5807)
  t387 = extract<31:24>(v5807)
  t388 = extract<23:16>(v5807)
  t389 = extract<15:8>(v5807)
  t390 = extract<63:56>(v5850)
  t391 = extract<55:48>(v5850)
  t392 = extract<47:40>(v5850)
  t393 = extract<39:32>(v5850)
  t394 = extract<31:24>(v5850)
  t395 = extract<23:16>(v5850)
  t396 = extract<15:8>(v5850)
  t397 = extract<63:56>(v6025)
  t398 = extract<55:48>(v6025)
  t399 = extract<47:40>(v6025)
  t400 = extract<39:32>(v6025)
  t401 = extract<31:24>(v6025)
  t402 = extract<23:16>(v6025)
  t403 = extract<15:8>(v6025)
  t404 = extract<63:56>(v6250)
  t405 = extract<55:48>(v6250)
  t406 = extract<47:40>(v6250)
  t407 = extract<39:32>(v6250)
  t408 = extract<31:24>(v6250)
  t409 = extract<23:16>(v6250)
  t410 = extract<15:8>(v6250)
  t411 = extract<63:56>(v6240)
  t412 = extract<55:48>(v6240)
  t413 = extract<47:40>(v6240)
  t414 = extract<39:32>(v6240)
  t415 = extract<31:24>(v6240)
  t416 = extract<23:16>(v6240)
  t417 = extract<15:8>(v6240)
  t418 = extract<63:56>(v6346)
  t419 = extract<55:48>(v6346)
  t420 = extract<47:40>(v6346)
  t421 = extract<39:32>(v6346)
  t422 = extract<31:24>(v6346)
  t423 = extract<23:16>(v6346)
  t424 = extract<15:8>(v6346)
  t425 = extract<63:56>(v6451)
  t426 = extract<55:48>(v6451)
  t427 = extract<47:40>(v6451)
  t428 = extract<39:32>(v6451)
  t429 = extract<31:24>(v6451)
  t430 = extract<23:16>(v6451)
  t431 = extract<15:8>(v6451)
  t432 = extract<63:56>(v6693)
  t433 = extract<55:48>(v6693)
  t434 = extract<47:40>(v6693)
  t435 = extract<39:32>(v6693)
  t436 = extract<31:24>(v6693)
  t437 = extract<23:16>(v6693)
  t438 = extract<15:8>(v6693)
  t439 = extract<63:56>(v6914)
  t440 = extract<55:48>(v6914)
  t441 = extract<47:40>(v6914)
  t442 = extract<39:32>(v6914)
  t443 = extract<31:24>(v6914)
  t444 = extract<23:16>(v6914)
  t445 = extract<15:8>(v6914)
  t446 = extract<63:56>(v7205)
  t447 = extract<55:48>(v7205)
  t448 = extract<47:40>(v7205)
  t449 = extract<39:32>(v7205)
  t450 = extract<31:24>(v7205)
  t451 = extract<23:16>(v7205)
  t452 = extract<15:8>(v7205)
  t453 = extract<63:56>(v7337)
  t454 = extract<55:48>(v7337)
  t455 = extract<47:40>(v7337)
  t456 = extract<39:32>(v7337)
  t457 = extract<31:24>(v7337)
  t458 = extract<23:16>(v7337)
  t459 = extract<15:8>(v7337)
  t460 = extract<63:56>(v7402)
  t461 = extract<55:48>(v7402)
  t462 = extract<47:40>(v7402)
  t463 = extract<39:32>(v7402)
  t464 = extract<31:24>(v7402)
  t465 = extract<23:16>(v7402)
  t466 = extract<15:8>(v7402)
  t467 = extract<63:56>(v7659)
  t468 = extract<55:48>(v7659)
  t469 = extract<47:40>(v7659)
  t470 = extract<39:32>(v7659)
  t471 = extract<31:24>(v7659)
  t472 = extract<23:16>(v7659)
  t473 = extract<15:8>(v7659)
  t474 = extract<63:56>(v7649)
  t475 = extract<55:48>(v7649)
  t476 = extract<47:40>(v7649)
  t477 = extract<39:32>(v7649)
  t478 = extract<31:24>(v7649)
  t479 = extract<23:16>(v7649)
  t480 = extract<15:8>(v7649)
  t481 = extract<63:56>(v7615)
  t482 = extract<55:48>(v7615)
  t483 = extract<47:40>(v7615)
  t484 = extract<39:32>(v7615)
  t485 = extract<31:24>(v7615)
  t486 = extract<23:16>(v7615)
  t487 = extract<15:8>(v7615)
  t488 = (v7671 & v7790)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18221a0f4: pop rax
    rax = v2497;

    // 0x18221a122: pop rbx
    rbx = v2056;

    // 0x18221a123: pop rax
    rax = v2598;

    // 0x1800513df: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x18227b576: mov rbp, rsp
    rbp = v2770;

    // 0x18227b580: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x18227b588: mov rdi, qword ptr [r12 + 0x50]
    rdi = v2054;

    // 0x18227b594: mov r8, r12
    r8 = v2673;

    // 0x18227b597: mov r12, qword ptr [r12 + 0x198]
    r12 = v2731;

    // 0x18227b5a6: sub rdi, rcx
    rdi = t1;

    // 0x18227b5ea: mov r9, rax
    r9 = v2898;

    // 0x18227b603: mov r13, qword ptr [r8 + 8]
    r13 = v2056;

    // 0x18227b630: imul rdi, rsi
    rdi = v2824;

    // 0x18227b643: mov rdx, qword ptr [r8 + 0x28]
    rdx = v2055;

    // 0x18227b64e: mov rax, qword ptr [r8 + 0x30]
    rax = v2049;

    // 0x18227b656: mov rax, qword ptr [r8 + 0x38]
    rax = v2053;

    // 0x18227b65e: mov r9, qword ptr [r8 + 0x68]
    r9 = v2050;

    // 0x18227b669: mov rax, qword ptr [r8 + 0xd8]
    rax = v2059;

    // 0x18227b674: mov r9, qword ptr [r8 + 0x118]
    r9 = v2058;

    // 0x18227b682: mov rax, qword ptr [r8 + 0x130]
    rax = v2057;

    // 0x18227b68d: mov rax, qword ptr [r8 + 0x148]
    rax = v2484;

    // 0x18227b69b: mov r9, qword ptr [r8 + 0x160]
    r9 = v2048;

    // 0x18227b6a9: mov r9, qword ptr [r8 + 0x168]
    r9 = v2051;

    // 0x18227b6b7: mov rax, qword ptr [r8 + 0x188]
    rax = v2598;

    // 0x18227b6c2: mov rdx, qword ptr [r8 + 0x190]
    rdx = v2652;

    // 0x18227b6cd: mov r9, r8
    r9 = v3166;

    // 0x18227b6f1: or r9, rdi
    r9 = v3181;

    // 0x18227b6fe: mov r11, r8
    r11 = v3166;

    // 0x18227b707: mov rdi, r15
    rdi = v2868;

    // 0x18227b70a: or rdi, rbx
    rdi = v2930;

    // 0x18227b70d: mov r15, rbx
    r15 = v2930;

    // 0x18227b714: mov rbx, rcx
    rbx = v2822;

    // 0x18227b71a: imul rbx, rdi
    rbx = v3260;

    // 0x18227b72d: or r8, r10
    r8 = v3229;

    // 0x18227b773: imul rbx, r14
    rbx = v3361;

    // 0x18227b77a: imul r8, r14
    r8 = v3325;

    // 0x18227b7c0: imul r10, r14
    r10 = v3453;

    // 0x18227b7c7: sub r13, rcx
    r13 = t2;

    // 0x18227b7ca: imul r13, rsi
    r13 = v3483;

    // 0x18227b7e0: mov r8, rcx
    r8 = v2822;

    // 0x18227b7e6: mov r10, r8
    r10 = v3517;

    // 0x18227b7f9: imul r11, rdi
    r11 = v3537;

    // 0x18227b823: imul rbx, r14
    rbx = v3576;

    // 0x18227b86f: imul rbx, r14
    rbx = v3651;

    // 0x18227b8ae: mov r13, qword ptr [rbp - 0x20]
    r13 = v2898;

    // 0x18227b8b2: imul r9, r13
    r9 = v3733;

    // 0x18227b8d6: imul r11, r15
    r11 = v3774;

    // 0x18227b907: imul rbx, r14
    rbx = v3813;

    // 0x18227b91b: mov r11, qword ptr [rbp - 0x60]
    r11 = v3151;

    // 0x18227b92f: imul rbx, rdi
    rbx = v3881;

    // 0x18227b967: imul r15, r14
    r15 = v3920;

    // 0x18227b96b: add r10, r15
    r10 = v3957;

    // 0x18227b999: imul r10, r13
    r10 = v4001;

    // 0x18227b9b1: mov rdx, qword ptr [rbp - 8]
    rdx = v3047;

    // 0x18227b9b5: mov r8, rdx
    r8 = v4033;

    // 0x18227b9b8: sub r8, rcx
    r8 = t3;

    // 0x18227b9bb: imul r8, rsi
    r8 = v4037;

    // 0x18227b9bf: mov rsi, qword ptr [r8 + rcx]
    rsi = v3475;

    // 0x18227b9d7: sub rcx, rdx
    rcx = t4;

    // 0x18227b9da: sub rcx, r9
    rcx = t5;

    // 0x18227b9e7: add rsi, rcx
    rsi = t6;

    // 0x18227b9ea: imul rsi, rdi
    rsi = v4089;

    // 0x18227b9fe: sub rcx, rsi
    rcx = t7;

    // 0x18227ba0b: add rdi, rcx
    rdi = t8;

    // 0x18227ba0e: add r9, rdx
    r9 = t9;

    // 0x18227ba11: add r9, rsi
    r9 = t10;

    // 0x18227ba14: imul rdi, r14
    rdi = v4128;

    // 0x18227ba18: add r9, rdi
    r9 = t11;

    // 0x18227ba25: mov rdi, r11
    rdi = v4031;

    // 0x18227ba28: xor rdi, rdx
    rdi = v4164;

    // 0x18227ba2f: mov rcx, rdi
    rcx = v4175;

    // 0x18227ba36: mov rsi, rdi
    rsi = v4175;

    // 0x18227ba4d: mov r10, r11
    r10 = v4031;

    // 0x18227ba50: xor r10, r8
    r10 = v4211;

    // 0x18227ba57: mov rcx, r10
    rcx = v4222;

    // 0x18227ba5e: mov rdi, r10
    rdi = v4222;

    // 0x18227ba80: mov r10, r11
    r10 = v4031;

    // 0x18227ba83: mov rax, r11
    rax = v4031;

    // 0x18227ba86: xor r10, r8
    r10 = v4273;

    // 0x18227ba8d: mov rcx, r10
    rcx = v4286;

    // 0x18227ba94: mov r11, r10
    r11 = v4286;

    // 0x18227ba9b: shr r11, cl
    r11 = v4301;

    // 0x18227bacc: mov r10, rax
    r10 = v4277;

    // 0x18227bad6: xor r10, rdi
    r10 = v4352;

    // 0x18227badd: mov rcx, r10
    rcx = v4374;

    // 0x18227bae4: mov r11, r10
    r11 = v4374;

    // 0x18227bb18: mov r10, rax
    r10 = v4277;

    // 0x18227bb1b: xor r10, r8
    r10 = v4446;

    // 0x18227bb22: mov rcx, r10
    rcx = v4457;

    // 0x18227bb29: mov r11, r10
    r11 = v4457;

    // 0x18227bb54: mov rax, rcx
    rax = v4518;

    // 0x18227bb68: mov rbx, qword ptr [rbp - 0x58]
    rbx = v3099;

    // 0x18227bb6c: mov rsi, rbx
    rsi = v4540;

    // 0x18227bb6f: xor rsi, r8
    rsi = t12;

    // 0x18227bb72: imul rsi, r8
    rsi = t13;

    // 0x18227bb76: mov rcx, rsi
    rcx = v4551;

    // 0x18227bb79: shr rcx, 0x3c
    rcx = t14;

    // 0x18227bb7d: mov rdi, rsi
    rdi = v4551;

    // 0x18227bb80: shr rdi, 0x20
    rdi = t15;

    // 0x18227bb84: shr rdi, cl
    rdi = t16;

    // 0x18227bb87: xor rdi, rsi
    rdi = t17;

    // 0x18227bb94: mov r11, rbx
    r11 = v4540;

    // 0x18227bb97: mov r15, rbx
    r15 = v4540;

    // 0x18227bb9a: xor r11, r10
    r11 = t18;

    // 0x18227bb9d: imul r11, r10
    r11 = t19;

    // 0x18227bba1: mov rcx, r11
    rcx = v4600;

    // 0x18227bba4: shr rcx, 0x3c
    rcx = t20;

    // 0x18227bba8: mov rsi, r11
    rsi = v4600;

    // 0x18227bbab: shr rsi, 0x20
    rsi = t21;

    // 0x18227bbaf: shr rsi, cl
    rsi = t22;

    // 0x18227bbb2: imul rdi, r8
    rdi = t23;

    // 0x18227bbb6: xor rsi, r11
    rsi = t24;

    // 0x18227bbb9: imul rsi, r10
    rsi = t25;

    // 0x18227bbbd: xor rdi, rsi
    rdi = t26;

    // 0x18227bbca: mov r10, rbx
    r10 = v4540;

    // 0x18227bbcd: xor r10, r8
    r10 = t27;

    // 0x18227bbd0: imul r10, r8
    r10 = t28;

    // 0x18227bbd4: mov rcx, r10
    rcx = v4662;

    // 0x18227bbd7: shr rcx, 0x3c
    rcx = t29;

    // 0x18227bbdb: mov r11, r10
    r11 = v4662;

    // 0x18227bbde: shr r11, 0x20
    r11 = t30;

    // 0x18227bbe2: shr r11, cl
    r11 = t31;

    // 0x18227bbef: xor rcx, rdi
    rcx = t32;

    // 0x18227bbf2: xor r11, r10
    r11 = t33;

    // 0x18227bbf5: imul r11, r8
    r11 = t34;

    // 0x18227bbf9: xor r11, rsi
    r11 = t35;

    // 0x18227bc06: xor r8, r11
    r8 = t36;

    // 0x18227bc0d: mov r10, r13
    r10 = v3741;

    // 0x18227bc27: sub rdi, rdx
    rdi = v4753;

    // 0x18227bc2a: imul rdi, rax
    rdi = v4755;

    // 0x18227bc2e: or r8, rcx
    r8 = t37;

    // 0x18227bc31: sete bl
    rbx = t38;

    // 0x18227bc34: and bl, r10b
    rbx = t39;

    // 0x18227bc41: mov r8, r15
    r8 = v4591;

    // 0x18227bc44: xor r8, rax
    r8 = t40;

    // 0x18227bc47: imul r8, rax
    r8 = t41;

    // 0x18227bc4b: mov rcx, r8
    rcx = v4794;

    // 0x18227bc4e: shr rcx, 0x3c
    rcx = t42;

    // 0x18227bc52: mov r10, r8
    r10 = v4794;

    // 0x18227bc55: shr r10, 0x20
    r10 = t43;

    // 0x18227bc59: shr r10, cl
    r10 = t44;

    // 0x18227bc5c: xor r10, r8
    r10 = t45;

    // 0x18227bc5f: imul r10, rax
    r10 = t46;

    // 0x18227bc63: xor r10, rsi
    r10 = t47;

    // 0x18227bc75: sete cl
    rcx = t48;

    // 0x18227bc78: mov r11, rcx
    r11 = v4858;

    // 0x18227bc85: mov r8, r15
    r8 = v4591;

    // 0x18227bc88: xor r8, rax
    r8 = t49;

    // 0x18227bc8b: imul r8, rax
    r8 = t50;

    // 0x18227bc8f: mov rcx, r8
    rcx = v4873;

    // 0x18227bc92: shr rcx, 0x3c
    rcx = t51;

    // 0x18227bc96: mov r10, r8
    r10 = v4873;

    // 0x18227bc99: shr r10, 0x20
    r10 = t52;

    // 0x18227bc9d: shr r10, cl
    r10 = t53;

    // 0x18227bca0: movzx ecx, bl
    rcx = t54;

    // 0x18227bca3: and r11d, ecx
    r11 = t55;

    // 0x18227bcaa: xor r10, r8
    r10 = t56;

    // 0x18227bcad: imul r10, rax
    r10 = t57;

    // 0x18227bcb1: xor r10, rsi
    r10 = t58;

    // 0x18227bcbb: add rdi, rdx
    rdi = v4763;

    // 0x18227bcbe: mov rax, r10
    rax = v4936;

    // 0x18227bcc1: sub rax, rdi
    rax = t59;

    // 0x18227bcce: add r14, rax
    r14 = t60;

    // 0x18227bcd1: imul r14, r11
    r14 = t61;

    // 0x18227bcd5: add r14, rdi
    r14 = t62;

    // 0x18227bce2: mov r13, qword ptr [rbp - 0x30]
    r13 = v3008;

    // 0x18227bce6: mov rsi, r13
    rsi = v4996;

    // 0x18227bcf0: mov rcx, rsi
    rcx = v5007;

    // 0x18227bcf7: mov rax, rsi
    rax = v5007;

    // 0x18227bd0e: mov r8, r13
    r8 = v4996;

    // 0x18227bd18: mov rcx, r8
    rcx = v5054;

    // 0x18227bd1f: mov rsi, r8
    rsi = v5054;

    // 0x18227bd41: mov rdi, r13
    rdi = v4996;

    // 0x18227bd4b: mov rcx, rdi
    rcx = v5116;

    // 0x18227bd52: mov r8, rdi
    r8 = v5116;

    // 0x18227bd8d: mov rdi, r13
    rdi = v4996;

    // 0x18227bd97: mov rcx, rdi
    rcx = v5199;

    // 0x18227bd9e: mov r8, rdi
    r8 = v5199;

    // 0x18227bdbf: mov rdi, qword ptr [rbp - 0x18]
    rdi = v2930;

    // 0x18227bdc5: mov r10, r12
    r10 = v2820;

    // 0x18227bdd9: sub r8, r14
    r8 = t63;

    // 0x18227bde4: imul r8, rsi
    r8 = v5281;

    // 0x18227bdf5: mov r15, rcx
    r15 = v5317;

    // 0x18227be06: mov rdi, r13
    rdi = v4996;

    // 0x18227be10: mov rcx, rdi
    rcx = v5348;

    // 0x18227be17: mov rsi, rdi
    rsi = v5348;

    // 0x18227be2b: sub rsi, r14
    rsi = t64;

    // 0x18227be2e: sub rsi, r8
    rsi = t65;

    // 0x18227be31: mov r12, r8
    r12 = v5302;

    // 0x18227be42: mov rdi, r13
    rdi = v4996;

    // 0x18227be4c: mov rcx, rdi
    rcx = v5435;

    // 0x18227be53: mov rdx, rdi
    rdx = v5435;

    // 0x18227be67: add rbx, rsi
    rbx = t66;

    // 0x18227be7b: mov rdi, r13
    rdi = v4996;

    // 0x18227be85: mov rcx, rdi
    rcx = v5496;

    // 0x18227be8c: mov r8, rdi
    r8 = v5496;

    // 0x18227beaa: mov rdi, r13
    rdi = v4996;

    // 0x18227beb4: mov rcx, rdi
    rcx = v5554;

    // 0x18227bebb: mov r11, rdi
    r11 = v5554;

    // 0x18227bef6: mov rsi, r13
    rsi = v4996;

    // 0x18227bf00: mov rcx, rsi
    rcx = v5637;

    // 0x18227bf07: mov r11, rsi
    r11 = v5637;

    // 0x18227bf33: lea rsi, [r12 + rbx]
    rsi = v5411;

    // 0x18227bf37: add rsi, r14
    rsi = t67;

    // 0x18227bf44: sub r10, rsi
    r10 = t68;

    // 0x18227bf4f: imul r10, rax
    r10 = v5718;

    // 0x18227bf79: mov rdi, qword ptr [rbp - 0x40]
    rdi = v3034;

    // 0x18227bf7d: imul rax, rdi
    rax = t69;

    // 0x18227bf88: sub rdi, r13
    rdi = t70;

    // 0x18227bf8b: mov r15, qword ptr [rbp - 0x20]
    r15 = v4907;

    // 0x18227bf8f: imul r15, rdi
    r15 = t71;

    // 0x18227bf93: lea rax, [r15 + r13]
    rax = t72;

    // 0x18227bf9b: mov r9, qword ptr [rbp - 0x48]
    r9 = v3073;

    // 0x18227bf9f: sub r9, rax
    r9 = t73;

    // 0x18227bfa2: imul r9, qword ptr [rbp - 8]
    r9 = v5822;

    // 0x18227bfa7: add r15, r9
    r15 = t74;

    // 0x18227bfaa: sub rdi, r15
    rdi = t75;

    // 0x18227bfad: neg r15
    r15 = t76;

    // 0x18227bfb7: sub r15, r13
    r15 = t77;

    // 0x18227bfba: mov rax, r13
    rax = v4996;

    // 0x18227bfce: mov rcx, rax
    rcx = v5888;

    // 0x18227bfd5: mov r13, rax
    r13 = v5888;

    // 0x18227bff1: sub r13, r14
    r13 = t78;

    // 0x18227bff4: sub r13, qword ptr [rbp - 0x28]
    r13 = t79;

    // 0x18227bff8: sub r13, rbx
    r13 = v5961;

    // 0x18227bffb: sub r13, r10
    r13 = t80;

    // 0x18227c008: add rcx, r13
    rcx = t81;

    // 0x18227c00b: add rsi, qword ptr [rbp - 0x68]
    rsi = t82;

    // 0x18227c00f: add rsi, r10
    rsi = t83;

    // 0x18227c01c: add rax, rsi
    rax = t84;

    // 0x18227c023: add rax, rcx
    rax = v6013;

    // 0x18227c034: mov r14, qword ptr [rbp - 0xb8]
    r14 = v3112;

    // 0x18227c048: mov rcx, qword ptr [rbp - 0x38]
    rcx = v2932;

    // 0x18227c04c: imul r13, rcx
    r13 = t85;

    // 0x18227c050: lea r8, [rax + rcx]
    r8 = t86;

    // 0x18227c054: add r13, rax
    r13 = t87;

    // 0x18227c061: mov rsi, qword ptr [rbp - 0x80]
    rsi = v2820;

    // 0x18227c068: sub r8, rax
    r8 = t88;

    // 0x18227c06b: sub r13, rax
    r13 = t89;

    // 0x18227c07e: mov rdx, rcx
    rdx = v6111;

    // 0x18227c092: mov rax, rsi
    rax = v6076;

    // 0x18227c0b0: mov r10, qword ptr [rbp - 0x50]
    r10 = v5317;

    // 0x18227c0b4: or rbx, r10
    rbx = v6176;

    // 0x18227c0bb: mov rax, qword ptr [rbp - 0xe8]
    rax = v2962;

    // 0x18227c0c2: mov rsi, qword ptr [rbp - 0x18]
    rsi = v5726;

    // 0x18227c0c6: or rax, rsi
    rax = v6198;

    // 0x18227c0c9: or rax, rbx
    rax = v6200;

    // 0x18227c0cc: imul r8, rax
    r8 = v6085;

    // 0x18227c0d0: mov rbx, rax
    rbx = v6207;

    // 0x18227c0d3: sub r13, r8
    r13 = t90;

    // 0x18227c0da: add r8, rdx
    r8 = t91;

    // 0x18227c0dd: add r8, r13
    r8 = v6232;

    // 0x18227c0e0: mov r12, qword ptr [rbp - 0xd8]
    r12 = v2818;

    // 0x18227c0e7: mov r13, qword ptr [rbp - 0x10]
    r13 = v6025;

    // 0x18227c0f4: add r15, qword ptr [rbp - 0x90]
    r15 = t92;

    // 0x18227c0fb: add r9, qword ptr [rbp - 0x40]
    r9 = t93;

    // 0x18227c103: mov r13, r10
    r13 = v6176;

    // 0x18227c106: mov r8, qword ptr [rbp - 0x88]
    r8 = v5850;

    // 0x18227c10d: sub r8, rdi
    r8 = v6296;

    // 0x18227c110: sub r15, rdi
    r15 = v6274;

    // 0x18227c113: add r9, rdi
    r9 = v6282;

    // 0x18227c116: imul r8, rsi
    r8 = v6298;

    // 0x18227c11a: sub r15, r8
    r15 = t94;

    // 0x18227c11d: add r9, r8
    r9 = t95;

    // 0x18227c124: add r9, r15
    r9 = v6334;

    // 0x18227c139: mov rax, qword ptr [rbp - 0x100]
    rax = v2805;

    // 0x18227c140: lea rdi, [rsi + rax]
    rdi = t96;

    // 0x18227c144: sub rdi, rcx
    rdi = t97;

    // 0x18227c147: imul rdi, rbx
    rdi = v6379;

    // 0x18227c155: imul r8, rax
    r8 = t98;

    // 0x18227c159: add r8, rsi
    r8 = t99;

    // 0x18227c169: sub r8, rcx
    r8 = t100;

    // 0x18227c16f: sub r8, rdi
    r8 = t101;

    // 0x18227c176: add rdi, rsi
    rdi = t102;

    // 0x18227c179: add rdi, r8
    rdi = v6443;

    // 0x18227c181: mov rax, qword ptr [rbp - 0xf0]
    rax = v3086;

    // 0x18227c188: mov rdx, qword ptr [rbp - 0x78]
    rdx = v5759;

    // 0x18227c18c: sub rdx, rax
    rdx = t103;

    // 0x18227c18f: mov rcx, rdx
    rcx = v6474;

    // 0x18227c192: mov r9, qword ptr [rbp - 0x98]
    r9 = v4735;

    // 0x18227c199: imul rcx, r9
    rcx = v6482;

    // 0x18227c19d: add rax, rcx
    rax = t104;

    // 0x18227c1aa: mov r8, qword ptr [rbp - 0xf8]
    r8 = v3060;

    // 0x18227c1b1: imul rdi, r8
    rdi = t105;

    // 0x18227c1b5: sub r8, rax
    r8 = t106;

    // 0x18227c1b8: mov r10, qword ptr [rbp - 0x20]
    r10 = v4907;

    // 0x18227c1bc: mov rbx, r10
    rbx = v6514;

    // 0x18227c1bf: imul rbx, r8
    rbx = t107;

    // 0x18227c1c3: sub rsi, rax
    rsi = t108;

    // 0x18227c1c6: sub rsi, rbx
    rsi = t109;

    // 0x18227c1c9: mov r15, qword ptr [rbp - 8]
    r15 = v5289;

    // 0x18227c1cd: imul rsi, r15
    rsi = v6530;

    // 0x18227c1d1: sub r8, rbx
    r8 = t110;

    // 0x18227c1d4: sub r8, rsi
    r8 = t111;

    // 0x18227c1d7: add rcx, rbx
    rcx = t112;

    // 0x18227c1da: mov r14, rdx
    r14 = v6474;

    // 0x18227c1dd: sub r14, rcx
    r14 = t113;

    // 0x18227c1e0: sub rdi, rax
    rdi = t114;

    // 0x18227c1e3: sub rdi, rbx
    rdi = t115;

    // 0x18227c1e6: add rbx, rax
    rbx = t116;

    // 0x18227c1ed: sub r14, r8
    r14 = v6570;

    // 0x18227c1f0: sub r14, rsi
    r14 = t117;

    // 0x18227c1f3: sub rdi, r8
    rdi = v6586;

    // 0x18227c1f6: sub rdi, rsi
    rdi = t118;

    // 0x18227c1f9: add rbx, rsi
    rbx = t119;

    // 0x18227c1fc: add rbx, r8
    rbx = v6638;

    // 0x18227c1ff: mov rdx, qword ptr [rbp - 0x18]
    rdx = v5726;

    // 0x18227c203: imul r14, rdx
    r14 = v6614;

    // 0x18227c207: sub rdi, r14
    rdi = t120;

    // 0x18227c20a: add rbx, r14
    rbx = t121;

    // 0x18227c20d: mov r14, r11
    r14 = v5917;

    // 0x18227c218: add rbx, rdi
    rbx = v6668;

    // 0x18227c220: mov rax, qword ptr [rbp - 0xc8]
    rax = v3661;

    // 0x18227c227: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v4277;

    // 0x18227c22e: sub rax, rcx
    rax = v6712;

    // 0x18227c231: imul rax, r9
    rax = v6716;

    // 0x18227c235: mov rbx, r9
    rbx = v6484;

    // 0x18227c238: add rax, rcx
    rax = v6724;

    // 0x18227c245: mov rsi, qword ptr [rbp - 0x108]
    rsi = v3125;

    // 0x18227c24c: imul rcx, rsi
    rcx = t122;

    // 0x18227c250: sub rsi, rax
    rsi = t123;

    // 0x18227c253: mov rdi, rsi
    rdi = v6746;

    // 0x18227c256: imul rdi, r10
    rdi = t124;

    // 0x18227c25a: mov r10, qword ptr [rbp - 0x28]
    r10 = v6111;

    // 0x18227c261: mov r9, rax
    r9 = v6730;

    // 0x18227c264: sub r10, rdi
    r10 = t125;

    // 0x18227c267: imul r10, r15
    r10 = v6772;

    // 0x18227c26b: lea r8, [rdi + r10]
    r8 = t126;

    // 0x18227c26f: sub rsi, r8
    rsi = t127;

    // 0x18227c276: mov rax, qword ptr [rbp - 0xd0]
    rax = v3623;

    // 0x18227c280: sub rax, rdi
    rax = t128;

    // 0x18227c283: sub rax, r10
    rax = t129;

    // 0x18227c286: sub rax, rsi
    rax = v6816;

    // 0x18227c293: add r11, rax
    r11 = t130;

    // 0x18227c296: add r8, r9
    r8 = t131;

    // 0x18227c299: sub rcx, r9
    rcx = t132;

    // 0x18227c29c: sub rcx, rdi
    rcx = t133;

    // 0x18227c29f: sub rcx, r10
    rcx = t134;

    // 0x18227c2a2: add r8, rsi
    r8 = v6842;

    // 0x18227c2a5: sub rcx, rsi
    rcx = v6866;

    // 0x18227c2a8: imul r11, rdx
    r11 = v6834;

    // 0x18227c2ac: add r8, r11
    r8 = t135;

    // 0x18227c2af: sub rcx, r11
    rcx = t136;

    // 0x18227c2b6: add rcx, r8
    rcx = v6894;

    // 0x18227c2c1: mov r13, qword ptr [rbp - 0x110]
    r13 = v3021;

    // 0x18227c2c8: mov r9, qword ptr [rbp - 0xc0]
    r9 = v4049;

    // 0x18227c2cf: sub r9, r13
    r9 = t137;

    // 0x18227c2d2: mov rdi, r9
    rdi = v6937;

    // 0x18227c2d5: imul rdi, rbx
    rdi = v6945;

    // 0x18227c2e3: mov r10, qword ptr [rbp - 0xa0]
    r10 = v4518;

    // 0x18227c2f8: add rcx, rdx
    rcx = v6959;

    // 0x18227c2fb: imul rcx, rbx
    rcx = v6961;

    // 0x18227c2ff: mov r15, qword ptr [rbp - 0x120]
    r15 = v2868;

    // 0x18227c306: mov r14, qword ptr [rbp - 8]
    r14 = v5289;

    // 0x18227c30a: or r15, r14
    r15 = v6975;

    // 0x18227c30d: mov r8, qword ptr [rbp - 0x20]
    r8 = v4907;

    // 0x18227c311: or r15, r8
    r15 = t138;

    // 0x18227c324: imul rsi, r8
    rsi = t139;

    // 0x18227c328: add r13, rdi
    r13 = t140;

    // 0x18227c335: mov rbx, qword ptr [rbp - 0x128]
    rbx = v3138;

    // 0x18227c33c: imul r11, rbx
    r11 = t141;

    // 0x18227c340: sub rbx, r13
    rbx = t142;

    // 0x18227c343: imul r8, rbx
    r8 = t143;

    // 0x18227c347: mov rax, qword ptr [rbp - 0x58]
    rax = v3099;

    // 0x18227c34b: sub rax, r13
    rax = t144;

    // 0x18227c34e: sub rax, r8
    rax = t145;

    // 0x18227c351: imul rax, r14
    rax = v7053;

    // 0x18227c355: sub rbx, r8
    rbx = t146;

    // 0x18227c358: sub rbx, rax
    rbx = t147;

    // 0x18227c35b: add rdi, r8
    rdi = t148;

    // 0x18227c35e: sub r9, rdi
    r9 = t149;

    // 0x18227c361: sub r11, r13
    r11 = t150;

    // 0x18227c364: sub r11, r8
    r11 = t151;

    // 0x18227c367: add r8, r13
    r8 = t152;

    // 0x18227c36a: mov r13, qword ptr [rbp - 0x50]
    r13 = v5317;

    // 0x18227c372: mov rdi, r9
    rdi = v7089;

    // 0x18227c375: sub rdi, rbx
    rdi = v7127;

    // 0x18227c378: sub rdi, rax
    rdi = t153;

    // 0x18227c37b: sub r11, rbx
    r11 = v7105;

    // 0x18227c37e: sub r11, rax
    r11 = t154;

    // 0x18227c381: add r8, rax
    r8 = t155;

    // 0x18227c384: add r8, rbx
    r8 = v7161;

    // 0x18227c387: mov rbx, qword ptr [rbp - 0x18]
    rbx = v5726;

    // 0x18227c38b: imul rdi, rbx
    rdi = v7137;

    // 0x18227c38f: sub r11, rdi
    r11 = t156;

    // 0x18227c392: add r8, rdi
    r8 = t157;

    // 0x18227c395: mov r14, qword ptr [rbp - 0x70]
    r14 = v5917;

    // 0x18227c39d: add r8, r11
    r8 = v7191;

    // 0x18227c3a8: mov r8, qword ptr [rbp - 0x60]
    r8 = v3151;

    // 0x18227c3ac: mov r9, qword ptr [rbp - 0x38]
    r9 = v6145;

    // 0x18227c3c0: mov r11, r15
    r11 = v6986;

    // 0x18227c3c3: or r11, qword ptr [rbp - 0x30]
    r11 = v7246;

    // 0x18227c3c7: imul r11, rdi
    r11 = t158;

    // 0x18227c3cb: mov rax, qword ptr [rbp - 0x118]
    rax = v3425;

    // 0x18227c3d5: sub rax, r11
    rax = t159;

    // 0x18227c3e2: add r8, rax
    r8 = t160;

    // 0x18227c3e5: sub rdi, r11
    rdi = t161;

    // 0x18227c3e8: add r11, r9
    r11 = t162;

    // 0x18227c3eb: imul r8, rbx
    r8 = v7279;

    // 0x18227c3ef: sub rdi, r8
    rdi = t163;

    // 0x18227c3f2: add r11, r8
    r11 = t164;

    // 0x18227c3ff: add rax, r11
    rax = t165;

    // 0x18227c406: add rax, rdi
    rax = v7325;

    // 0x18227c411: mov rdi, qword ptr [rbp - 0xa8]
    rdi = v4936;

    // 0x18227c418: mov r8, qword ptr [rbp - 0x48]
    r8 = v5935;

    // 0x18227c41c: sub r8, rdi
    r8 = t166;

    // 0x18227c429: add rax, r8
    rax = t167;

    // 0x18227c42c: add rdi, qword ptr [rbp - 0x68]
    rdi = t168;

    // 0x18227c430: mov r8, rdi
    r8 = v7378;

    // 0x18227c43d: add rdi, r8
    rdi = t169;

    // 0x18227c444: add rdi, rax
    rdi = v7390;

    // 0x18227c45d: sub rdx, rsi
    rdx = t170;

    // 0x18227c46a: add rdi, rdx
    rdi = t171;

    // 0x18227c46d: imul rdi, qword ptr [rbp - 8]
    rdi = v7437;

    // 0x18227c472: sub rdx, rdi
    rdx = t172;

    // 0x18227c47f: add r8, rdx
    r8 = t173;

    // 0x18227c486: sub rdx, r8
    rdx = v7449;

    // 0x18227c493: add r9, rdx
    r9 = t174;

    // 0x18227c496: imul r9, rbx
    r9 = v7481;

    // 0x18227c49a: sub rdx, r9
    rdx = t175;

    // 0x18227c4a7: add r10, rdx
    r10 = t176;

    // 0x18227c4ae: add rax, qword ptr [rbp - 0xe0]
    rax = v3164;

    // 0x18227c4b8: add rax, rsi
    rax = t177;

    // 0x18227c4bb: add rax, rdi
    rax = t178;

    // 0x18227c4be: add rax, r8
    rax = v7539;

    // 0x18227c4c1: add rax, r9
    rax = t179;

    // 0x18227c4c4: add rax, r10
    rax = v7555;

    // 0x18227c4d1: add rcx, rax
    rcx = t180;

    // 0x18227c4d4: add rcx, qword ptr [rbp - 0x10]
    rcx = t181;

    // 0x18227c4df: pop rbp
    rbp = v2057;

    // 0x18221fa32: mov rsp, r12
    rsp = v6248;

    // 0x18221a20d: mov rbx, qword ptr [rsp + 0x10]
    rbx = v6240;

    // 0x18221a212: mov r12, qword ptr [rsp + 0x18]
    r12 = 0x600000000400;

    // 0x18221a217: movups xmm7, xmmword ptr [rsp + 0x20]
    zmm7 = 0x0;

    // 0x18221a21c: mov r15, qword ptr [rsp + 0x30]
    r15 = v2055;

    // 0x18221a221: mov rdx, qword ptr [rsp + 0x38]
    rdx = v6346;

    // 0x18221a226: mov r13, qword ptr [rsp + 0x40]
    r13 = v2053;

    // 0x18221a22b: movups xmm0, xmmword ptr [rsp + 0x48]
    zmm0 = 0x0;

    // 0x18221a230: mov r14, qword ptr [rsp + 0x58]
    r14 = v6451;

    // 0x18221a235: movups xmm14, xmmword ptr [rsp + 0x60]
    zmm14 = 0x0;

    // 0x18221a23b: mov r8, qword ptr [rsp + 0x70]
    r8 = v6693;

    // 0x18221a240: movups xmm6, xmmword ptr [rsp + 0x78]
    zmm6 = 0x0;

    // 0x18221a245: movups xmm12, xmmword ptr [rsp + 0x88]
    zmm12 = 0x0;

    // 0x18221a256: movups xmm8, xmmword ptr [rsp + 0xa0]
    zmm8 = 0x0;

    // 0x18221a25f: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x18221a268: movups xmm9, xmmword ptr [rsp + 0xc0]
    zmm9 = 0x0;

    // 0x18221a271: movups xmm11, xmmword ptr [rsp + 0xd0]
    zmm11 = 0x0;

    // 0x18221a27a: mov rdi, qword ptr [rsp + 0xe0]
    rdi = v2059;

    // 0x18221a282: movups xmm15, xmmword ptr [rsp + 0xe8]
    zmm15 = 0x0;

    // 0x18221a28b: movups xmm5, xmmword ptr [rsp + 0xf8]
    zmm5 = 0x0;

    // 0x18221a293: movups xmm3, xmmword ptr [rsp + 0x108]
    zmm3 = 0x0;

    // 0x18221a2a3: mov rsi, qword ptr [rsp + 0x120]
    rsi = v2058;

    // 0x18221a2ab: movups xmm10, xmmword ptr [rsp + 0x128]
    zmm10 = 0x0;

    // 0x18221a2b4: mov rbp, qword ptr [rsp + 0x138]
    rbp = v2057;

    // 0x18221a2bc: movups xmm4, xmmword ptr [rsp + 0x140]
    zmm4 = 0x0;

    // 0x18221a2c4: movups xmm2, xmmword ptr [rsp + 0x158]
    zmm2 = 0x0;

    // 0x18221a2cc: mov rcx, qword ptr [rsp + 0x168]
    rcx = v6914;

    // 0x18221a2d4: mov r9, qword ptr [rsp + 0x170]
    r9 = v7205;

    // 0x18221a2dc: movups xmm1, xmmword ptr [rsp + 0x178]
    zmm1 = 0x0;

    // 0x18221a2e4: mov rax, qword ptr [rsp + 0x190]
    rax = v7337;

    // 0x18005c624: push rbx
    rsp = 0x7fff001fefe0;

    // 0x18005c625: mov r10, rcx
    r10 = v7669;

    // 0x18005c632: mov rsi, rdx
    rsi = v7623;

    // 0x18005c635: imul rsi, r11
    rsi = t182;

    // 0x18005c639: mov rax, rsi
    rax = v7735;

    // 0x18005c63c: shr rax, 0x20
    rax = t183;

    // 0x18005c640: mov rcx, rsi
    rcx = v7735;

    // 0x18005c643: shr rcx, 0x3c
    rcx = t184;

    // 0x18005c647: shr rax, cl
    rax = t185;

    // 0x18005c64a: xor rax, rsi
    rax = t186;

    // 0x18005c64d: imul rax, r11
    rax = t187;

    // 0x18005c651: xor rax, rdx
    rax = t188;

    // 0x18005c65e: imul rdx, rax
    rdx = t189;

    // 0x18005c66c: xor rcx, rdx
    rcx = t190;

    // 0x18005c67e: imul rax, rdx
    rax = t191;

    // 0x18005c68c: xor rsi, rax
    rsi = t192;

    // 0x18005c68f: mov r11, rcx
    r11 = v7790;

    // 0x18005c697: mov rax, r11
    rax = v7820;

    // 0x18005c69a: mul r10
    rax = t193;
    rdx = t194;

    // 0x18005c69d: div r8
    rax = t195;
    rdx = t196;

    // 0x18221a000: mov qword ptr [rsp + 0x10], rbx
    *(uint8_t*)0x7fff001fee4f = t197;
    *(uint8_t*)0x7fff001fee4e = t198;
    *(uint8_t*)0x7fff001fee4d = t199;
    *(uint8_t*)0x7fff001fee4c = t200;
    *(uint8_t*)0x7fff001fee4b = t201;
    *(uint8_t*)0x7fff001fee4a = t202;
    *(uint8_t*)0x7fff001fee49 = t203;
    *(uint64_t*)0x7fff001fee48 = v2056;

    // 0x18221a005: mov qword ptr [rsp + 0x18], r12
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x60;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x4;
    *(uint64_t*)0x7fff001fee50 = 0x600000000400;

    // 0x18221a00a: movups xmmword ptr [rsp + 0x20], xmm7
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

    // 0x18221a00f: mov qword ptr [rsp + 0x30], r15
    *(uint8_t*)0x7fff001fee6f = t204;
    *(uint8_t*)0x7fff001fee6e = t205;
    *(uint8_t*)0x7fff001fee6d = t206;
    *(uint8_t*)0x7fff001fee6c = t207;
    *(uint8_t*)0x7fff001fee6b = t208;
    *(uint8_t*)0x7fff001fee6a = t209;
    *(uint8_t*)0x7fff001fee69 = t210;
    *(uint64_t*)0x7fff001fee68 = v2055;

    // 0x18221a014: mov qword ptr [rsp + 0x38], rdx
    *(uint8_t*)0x7fff001fee77 = t211;
    *(uint8_t*)0x7fff001fee76 = t212;
    *(uint8_t*)0x7fff001fee75 = t213;
    *(uint8_t*)0x7fff001fee74 = t214;
    *(uint8_t*)0x7fff001fee73 = t215;
    *(uint8_t*)0x7fff001fee72 = t216;
    *(uint8_t*)0x7fff001fee71 = t217;
    *(uint64_t*)0x7fff001fee70 = v2049;

    // 0x18221a019: mov qword ptr [rsp + 0x40], r13
    *(uint8_t*)0x7fff001fee7f = t218;
    *(uint8_t*)0x7fff001fee7e = t219;
    *(uint8_t*)0x7fff001fee7d = t220;
    *(uint8_t*)0x7fff001fee7c = t221;
    *(uint8_t*)0x7fff001fee7b = t222;
    *(uint8_t*)0x7fff001fee7a = t223;
    *(uint8_t*)0x7fff001fee79 = t224;
    *(uint64_t*)0x7fff001fee78 = v2053;

    // 0x18221a01e: movups xmmword ptr [rsp + 0x48], xmm0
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

    // 0x18221a023: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t225;
    *(uint8_t*)0x7fff001fee96 = t226;
    *(uint8_t*)0x7fff001fee95 = t227;
    *(uint8_t*)0x7fff001fee94 = t228;
    *(uint8_t*)0x7fff001fee93 = t229;
    *(uint8_t*)0x7fff001fee92 = t230;
    *(uint8_t*)0x7fff001fee91 = t231;
    *(uint64_t*)0x7fff001fee90 = v2054;

    // 0x18221a028: movups xmmword ptr [rsp + 0x60], xmm14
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

    // 0x18221a02e: mov qword ptr [rsp + 0x70], r8
    *(uint8_t*)0x7fff001feeaf = t232;
    *(uint8_t*)0x7fff001feeae = t233;
    *(uint8_t*)0x7fff001feead = t234;
    *(uint8_t*)0x7fff001feeac = t235;
    *(uint8_t*)0x7fff001feeab = t236;
    *(uint8_t*)0x7fff001feeaa = t237;
    *(uint8_t*)0x7fff001feea9 = t238;
    *(uint64_t*)0x7fff001feea8 = v2050;

    // 0x18221a033: movups xmmword ptr [rsp + 0x78], xmm6
    *(uint8_t*)0x7fff001feebf = 0x0;
    *(uint8_t*)0x7fff001feebe = 0x0;
    *(uint8_t*)0x7fff001feebd = 0x0;
    *(uint8_t*)0x7fff001feebc = 0x0;
    *(uint8_t*)0x7fff001feebb = 0x0;
    *(uint8_t*)0x7fff001feeba = 0x0;
    *(uint8_t*)0x7fff001feeb9 = 0x0;
    *(uint8_t*)0x7fff001feeb8 = 0x0;
    *(uint8_t*)0x7fff001feeb7 = 0x0;
    *(uint8_t*)0x7fff001feeb6 = 0x0;
    *(uint8_t*)0x7fff001feeb5 = 0x0;
    *(uint8_t*)0x7fff001feeb4 = 0x0;
    *(uint8_t*)0x7fff001feeb3 = 0x0;
    *(uint8_t*)0x7fff001feeb2 = 0x0;
    *(uint8_t*)0x7fff001feeb1 = 0x0;
    *(uint128_t*)0x7fff001feeb0 = 0x0;

    // 0x18221a038: movups xmmword ptr [rsp + 0x88], xmm12
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint8_t*)0x7fff001feec8 = 0x0;
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0x0;
    *(uint8_t*)0x7fff001feec4 = 0x0;
    *(uint8_t*)0x7fff001feec3 = 0x0;
    *(uint8_t*)0x7fff001feec2 = 0x0;
    *(uint8_t*)0x7fff001feec1 = 0x0;
    *(uint128_t*)0x7fff001feec0 = 0x0;

    // 0x18221a041: mov qword ptr [rsp + 0x98], r10
    *(uint8_t*)0x7fff001feed7 = 0x0;
    *(uint8_t*)0x7fff001feed6 = 0x0;
    *(uint8_t*)0x7fff001feed5 = 0x0;
    *(uint8_t*)0x7fff001feed4 = 0x0;
    *(uint8_t*)0x7fff001feed3 = 0x0;
    *(uint8_t*)0x7fff001feed2 = 0x0;
    *(uint8_t*)0x7fff001feed1 = 0x0;
    *(uint64_t*)0x7fff001feed0 = 0x0;

    // 0x18221a049: movups xmmword ptr [rsp + 0xa0], xmm8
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

    // 0x18221a052: movups xmmword ptr [rsp + 0xb0], xmm13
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

    // 0x18221a05b: movups xmmword ptr [rsp + 0xc0], xmm9
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x0;
    *(uint8_t*)0x7fff001fef04 = 0x0;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x0;
    *(uint8_t*)0x7fff001fef01 = 0x0;
    *(uint8_t*)0x7fff001fef00 = 0x0;
    *(uint8_t*)0x7fff001feeff = 0x0;
    *(uint8_t*)0x7fff001feefe = 0x0;
    *(uint8_t*)0x7fff001feefd = 0x0;
    *(uint8_t*)0x7fff001feefc = 0x0;
    *(uint8_t*)0x7fff001feefb = 0x0;
    *(uint8_t*)0x7fff001feefa = 0x0;
    *(uint8_t*)0x7fff001feef9 = 0x0;
    *(uint128_t*)0x7fff001feef8 = 0x0;

    // 0x18221a064: movups xmmword ptr [rsp + 0xd0], xmm11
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

    // 0x18221a06d: mov qword ptr [rsp + 0xe0], rdi
    *(uint8_t*)0x7fff001fef1f = t239;
    *(uint8_t*)0x7fff001fef1e = t240;
    *(uint8_t*)0x7fff001fef1d = t241;
    *(uint8_t*)0x7fff001fef1c = t242;
    *(uint8_t*)0x7fff001fef1b = t243;
    *(uint8_t*)0x7fff001fef1a = t244;
    *(uint8_t*)0x7fff001fef19 = t245;
    *(uint64_t*)0x7fff001fef18 = v2059;

    // 0x18221a075: movups xmmword ptr [rsp + 0xe8], xmm15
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

    // 0x18221a07e: movups xmmword ptr [rsp + 0xf8], xmm5
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x0;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x0;
    *(uint8_t*)0x7fff001fef38 = 0x0;
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint128_t*)0x7fff001fef30 = 0x0;

    // 0x18221a086: movups xmmword ptr [rsp + 0x108], xmm3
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

    // 0x18221a08e: mov qword ptr [rsp + 0x118], r11
    *(uint8_t*)0x7fff001fef57 = 0x0;
    *(uint8_t*)0x7fff001fef56 = 0x0;
    *(uint8_t*)0x7fff001fef55 = 0x0;
    *(uint8_t*)0x7fff001fef54 = 0x0;
    *(uint8_t*)0x7fff001fef53 = 0x0;
    *(uint8_t*)0x7fff001fef52 = 0x0;
    *(uint8_t*)0x7fff001fef51 = 0x0;
    *(uint64_t*)0x7fff001fef50 = 0x0;

    // 0x18221a096: mov qword ptr [rsp + 0x120], rsi
    *(uint8_t*)0x7fff001fef5f = t246;
    *(uint8_t*)0x7fff001fef5e = t247;
    *(uint8_t*)0x7fff001fef5d = t248;
    *(uint8_t*)0x7fff001fef5c = t249;
    *(uint8_t*)0x7fff001fef5b = t250;
    *(uint8_t*)0x7fff001fef5a = t251;
    *(uint8_t*)0x7fff001fef59 = t252;
    *(uint64_t*)0x7fff001fef58 = v2058;

    // 0x18221a09e: movups xmmword ptr [rsp + 0x128], xmm10
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint8_t*)0x7fff001fef68 = 0x0;
    *(uint8_t*)0x7fff001fef67 = 0x0;
    *(uint8_t*)0x7fff001fef66 = 0x0;
    *(uint8_t*)0x7fff001fef65 = 0x0;
    *(uint8_t*)0x7fff001fef64 = 0x0;
    *(uint8_t*)0x7fff001fef63 = 0x0;
    *(uint8_t*)0x7fff001fef62 = 0x0;
    *(uint8_t*)0x7fff001fef61 = 0x0;
    *(uint128_t*)0x7fff001fef60 = 0x0;

    // 0x18221a0a7: mov qword ptr [rsp + 0x138], rbp
    *(uint8_t*)0x7fff001fef77 = t253;
    *(uint8_t*)0x7fff001fef76 = t254;
    *(uint8_t*)0x7fff001fef75 = t255;
    *(uint8_t*)0x7fff001fef74 = t256;
    *(uint8_t*)0x7fff001fef73 = t257;
    *(uint8_t*)0x7fff001fef72 = t258;
    *(uint8_t*)0x7fff001fef71 = t259;
    *(uint64_t*)0x7fff001fef70 = v2057;

    // 0x18221a0af: movups xmmword ptr [rsp + 0x140], xmm4
    *(uint8_t*)0x7fff001fef87 = 0x0;
    *(uint8_t*)0x7fff001fef86 = 0x0;
    *(uint8_t*)0x7fff001fef85 = 0x0;
    *(uint8_t*)0x7fff001fef84 = 0x0;
    *(uint8_t*)0x7fff001fef83 = 0x0;
    *(uint8_t*)0x7fff001fef82 = 0x0;
    *(uint8_t*)0x7fff001fef81 = 0x0;
    *(uint8_t*)0x7fff001fef80 = 0x0;
    *(uint8_t*)0x7fff001fef7f = 0x0;
    *(uint8_t*)0x7fff001fef7e = 0x0;
    *(uint8_t*)0x7fff001fef7d = 0x0;
    *(uint8_t*)0x7fff001fef7c = 0x0;
    *(uint8_t*)0x7fff001fef7b = 0x0;
    *(uint8_t*)0x7fff001fef7a = 0x0;
    *(uint8_t*)0x7fff001fef79 = 0x0;
    *(uint128_t*)0x7fff001fef78 = 0x0;

    // 0x18221a0c0: mov qword ptr [rsp + 0x158], rax
    *(uint8_t*)0x7fff001fef8f = 0x0;
    *(uint8_t*)0x7fff001fef8e = 0x0;
    *(uint8_t*)0x7fff001fef8d = 0x7f;
    *(uint8_t*)0x7fff001fef8c = 0xff;
    *(uint8_t*)0x7fff001fef8b = 0x0;
    *(uint8_t*)0x7fff001fef8a = 0x1f;
    *(uint8_t*)0x7fff001fef89 = 0xf0;
    *(uint64_t*)0x7fff001fef88 = v2484;

    // 0x18221a0c9: movups xmmword ptr [rsp + 0x158], xmm2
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

    // 0x18221a0d1: mov qword ptr [rsp + 0x168], rcx
    *(uint8_t*)0x7fff001fefa7 = t260;
    *(uint8_t*)0x7fff001fefa6 = t261;
    *(uint8_t*)0x7fff001fefa5 = t262;
    *(uint8_t*)0x7fff001fefa4 = t263;
    *(uint8_t*)0x7fff001fefa3 = t264;
    *(uint8_t*)0x7fff001fefa2 = t265;
    *(uint8_t*)0x7fff001fefa1 = t266;
    *(uint64_t*)0x7fff001fefa0 = v2048;

    // 0x18221a0d9: mov qword ptr [rsp + 0x170], r9
    *(uint8_t*)0x7fff001fefaf = t267;
    *(uint8_t*)0x7fff001fefae = t268;
    *(uint8_t*)0x7fff001fefad = t269;
    *(uint8_t*)0x7fff001fefac = t270;
    *(uint8_t*)0x7fff001fefab = t271;
    *(uint8_t*)0x7fff001fefaa = t272;
    *(uint8_t*)0x7fff001fefa9 = t273;
    *(uint64_t*)0x7fff001fefa8 = v2051;

    // 0x18221a0e1: movups xmmword ptr [rsp + 0x178], xmm1
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x0;
    *(uint8_t*)0x7fff001fefbb = 0x0;
    *(uint8_t*)0x7fff001fefba = 0x0;
    *(uint8_t*)0x7fff001fefb9 = 0x0;
    *(uint8_t*)0x7fff001fefb8 = 0x0;
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint128_t*)0x7fff001fefb0 = 0x0;

    // 0x18221a0e9: push rax
    *(uint64_t*)0x7fff001fee30 = v2497;

    // 0x18221a0ec: mov qword ptr [rsp + 0x190], rax
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint64_t*)0x7fff001fefc0 = v2584;

    // 0x18221a0f5: mov qword ptr [rsp + 0x190], rax
    *(uint64_t*)0x7fff001fefc8 = v2598;

    // 0x18221a108: push rax
    *(uint64_t*)0x7fff001fee28 = v2598;

    // 0x18221a109: push rbx
    *(uint8_t*)0x7fff001fee27 = t197;
    *(uint8_t*)0x7fff001fee26 = t198;
    *(uint8_t*)0x7fff001fee25 = t199;
    *(uint8_t*)0x7fff001fee24 = t200;
    *(uint8_t*)0x7fff001fee23 = t201;
    *(uint8_t*)0x7fff001fee22 = t202;
    *(uint8_t*)0x7fff001fee21 = t203;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x18221a11a: mov qword ptr [rsp + 0x1b0], rbx
    *(uint8_t*)0x7fff001fefd7 = 0x0;
    *(uint8_t*)0x7fff001fefd6 = 0x0;
    *(uint8_t*)0x7fff001fefd5 = 0x0;
    *(uint8_t*)0x7fff001fefd4 = 0x1;
    *(uint8_t*)0x7fff001fefd3 = 0x7f;
    *(uint8_t*)0x7fff001fefd2 = 0xff;
    *(uint8_t*)0x7fff001fefd1 = 0xbd;
    *(uint64_t*)0x7fff001fefd0 = v2652;

    // 0x18221fccc: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1800513f0: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x180051401: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x18227b575: push rbp
    *(uint8_t*)0x7fff001fee37 = t253;
    *(uint8_t*)0x7fff001fee36 = t254;
    *(uint8_t*)0x7fff001fee35 = t255;
    *(uint8_t*)0x7fff001fee34 = t256;
    *(uint8_t*)0x7fff001fee33 = t257;
    *(uint8_t*)0x7fff001fee32 = t258;
    *(uint8_t*)0x7fff001fee31 = t259;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x18227b584: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0xb8;
    *(uint8_t*)0x7fff001fedce = 0x2a;
    *(uint8_t*)0x7fff001fedcd = 0xe9;
    *(uint8_t*)0x7fff001fedcc = 0x3;
    *(uint8_t*)0x7fff001fedcb = 0xa0;
    *(uint8_t*)0x7fff001fedca = 0x8c;
    *(uint8_t*)0x7fff001fedc9 = 0x2b;
    *(uint64_t*)0x7fff001fedc8 = v2792;

    // 0x18227b58d: mov qword ptr [rbp - 0x100], rdi
    *(uint8_t*)0x7fff001fed37 = t274;
    *(uint8_t*)0x7fff001fed36 = t275;
    *(uint8_t*)0x7fff001fed35 = t276;
    *(uint8_t*)0x7fff001fed34 = t277;
    *(uint8_t*)0x7fff001fed33 = t278;
    *(uint8_t*)0x7fff001fed32 = t279;
    *(uint8_t*)0x7fff001fed31 = t280;
    *(uint64_t*)0x7fff001fed30 = v2805;

    // 0x18227b5b6: cmp r12, rax
    *(bytes<0>*)<sym> = 0x2a5b0c91abfb22b8;

    // 0x18227b5ca: cmp r12, rax
    *(bytes<0>*)<sym> = 0xbbf1d1f7e63b2c17;

    // 0x18227b5d1: mov qword ptr [rbp - 0x120], r15
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v2868;

    // 0x18227b5e4: cmp r12, rdx
    *(bytes<0>*)<sym> = 0xbbf1d1f7e63b2c18;

    // 0x18227b5ed: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v2898;

    // 0x18227b5fd: cmp r12, rdx
    *(bytes<0>*)<sym> = 0x75f7ece5b66fe8e8;

    // 0x18227b607: mov qword ptr [rbp - 0x38], r13
    *(uint8_t*)0x7fff001fedff = t281;
    *(uint8_t*)0x7fff001fedfe = t282;
    *(uint8_t*)0x7fff001fedfd = t283;
    *(uint8_t*)0x7fff001fedfc = t284;
    *(uint8_t*)0x7fff001fedfb = t285;
    *(uint8_t*)0x7fff001fedfa = t286;
    *(uint8_t*)0x7fff001fedf9 = t287;
    *(uint64_t*)0x7fff001fedf8 = v2932;

    // 0x18227b617: cmp r12, rdx
    *(bytes<0>*)<sym> = 0x75f7ece5b66fe8e7;

    // 0x18227b61e: mov qword ptr [rbp - 0xe8], rsi
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v2962;

    // 0x18227b634: mov qword ptr [rbp - 0xd8], r8
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x7f;
    *(uint8_t*)0x7fff001fed5c = 0xff;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x1f;
    *(uint8_t*)0x7fff001fed59 = 0xee;
    *(uint64_t*)0x7fff001fed58 = v2818;

    // 0x18227b63f: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v3008;

    // 0x18227b647: mov qword ptr [rbp - 0x110], rdx
    *(uint8_t*)0x7fff001fed27 = t288;
    *(uint8_t*)0x7fff001fed26 = t289;
    *(uint8_t*)0x7fff001fed25 = t290;
    *(uint8_t*)0x7fff001fed24 = t291;
    *(uint8_t*)0x7fff001fed23 = t292;
    *(uint8_t*)0x7fff001fed22 = t293;
    *(uint8_t*)0x7fff001fed21 = t294;
    *(uint64_t*)0x7fff001fed20 = v3021;

    // 0x18227b652: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t295;
    *(uint8_t*)0x7fff001fedf6 = t296;
    *(uint8_t*)0x7fff001fedf5 = t297;
    *(uint8_t*)0x7fff001fedf4 = t298;
    *(uint8_t*)0x7fff001fedf3 = t299;
    *(uint8_t*)0x7fff001fedf2 = t300;
    *(uint8_t*)0x7fff001fedf1 = t301;
    *(uint64_t*)0x7fff001fedf0 = v3034;

    // 0x18227b65a: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = t302;
    *(uint8_t*)0x7fff001fee2e = t303;
    *(uint8_t*)0x7fff001fee2d = t304;
    *(uint8_t*)0x7fff001fee2c = t305;
    *(uint8_t*)0x7fff001fee2b = t306;
    *(uint8_t*)0x7fff001fee2a = t307;
    *(uint8_t*)0x7fff001fee29 = t308;
    *(uint64_t*)0x7fff001fee28 = v3047;

    // 0x18227b662: mov qword ptr [rbp - 0xf8], r9
    *(uint8_t*)0x7fff001fed3f = t309;
    *(uint8_t*)0x7fff001fed3e = t310;
    *(uint8_t*)0x7fff001fed3d = t311;
    *(uint8_t*)0x7fff001fed3c = t312;
    *(uint8_t*)0x7fff001fed3b = t313;
    *(uint8_t*)0x7fff001fed3a = t314;
    *(uint8_t*)0x7fff001fed39 = t315;
    *(uint64_t*)0x7fff001fed38 = v3060;

    // 0x18227b670: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t316;
    *(uint8_t*)0x7fff001fedee = t317;
    *(uint8_t*)0x7fff001feded = t318;
    *(uint8_t*)0x7fff001fedec = t319;
    *(uint8_t*)0x7fff001fedeb = t320;
    *(uint8_t*)0x7fff001fedea = t321;
    *(uint8_t*)0x7fff001fede9 = t322;
    *(uint64_t*)0x7fff001fede8 = v3073;

    // 0x18227b67b: mov qword ptr [rbp - 0xf0], r9
    *(uint8_t*)0x7fff001fed47 = t323;
    *(uint8_t*)0x7fff001fed46 = t324;
    *(uint8_t*)0x7fff001fed45 = t325;
    *(uint8_t*)0x7fff001fed44 = t326;
    *(uint8_t*)0x7fff001fed43 = t327;
    *(uint8_t*)0x7fff001fed42 = t328;
    *(uint8_t*)0x7fff001fed41 = t329;
    *(uint64_t*)0x7fff001fed40 = v3086;

    // 0x18227b689: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t330;
    *(uint8_t*)0x7fff001fedde = t331;
    *(uint8_t*)0x7fff001feddd = t332;
    *(uint8_t*)0x7fff001feddc = t333;
    *(uint8_t*)0x7fff001feddb = t334;
    *(uint8_t*)0x7fff001fedda = t335;
    *(uint8_t*)0x7fff001fedd9 = t336;
    *(uint64_t*)0x7fff001fedd8 = v3099;

    // 0x18227b694: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x7f;
    *(uint8_t*)0x7fff001fed7c = 0xff;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x1f;
    *(uint8_t*)0x7fff001fed79 = 0xf0;
    *(uint64_t*)0x7fff001fed78 = v3112;

    // 0x18227b6a2: mov qword ptr [rbp - 0x108], r9
    *(uint8_t*)0x7fff001fed2f = t337;
    *(uint8_t*)0x7fff001fed2e = t338;
    *(uint8_t*)0x7fff001fed2d = t339;
    *(uint8_t*)0x7fff001fed2c = t340;
    *(uint8_t*)0x7fff001fed2b = t341;
    *(uint8_t*)0x7fff001fed2a = t342;
    *(uint8_t*)0x7fff001fed29 = t343;
    *(uint64_t*)0x7fff001fed28 = v3125;

    // 0x18227b6b0: mov qword ptr [rbp - 0x128], r9
    *(uint8_t*)0x7fff001fed0f = t344;
    *(uint8_t*)0x7fff001fed0e = t345;
    *(uint8_t*)0x7fff001fed0d = t346;
    *(uint8_t*)0x7fff001fed0c = t347;
    *(uint8_t*)0x7fff001fed0b = t348;
    *(uint8_t*)0x7fff001fed0a = t349;
    *(uint8_t*)0x7fff001fed09 = t350;
    *(uint64_t*)0x7fff001fed08 = v3138;

    // 0x18227b6be: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v3151;

    // 0x18227b6e5: cmp rdi, 0x18
    *(bytes<0>*)<sym> = 0x0;

    // 0x18227b710: mov qword ptr [rbp - 0x18], rbx
    *(uint64_t*)0x7fff001fee18 = v2930;

    // 0x18227b722: cmp r10, r11
    *(bytes<0>*)<sym> = v3229;

    // 0x18227b77e: mov qword ptr [r8 + r9], r11
    *(uint8_t*)0x1f = 0x0;
    *(uint8_t*)0x1e = 0x0;
    *(uint8_t*)0x1d = 0x0;
    *(uint8_t*)0x1c = 0x1;
    *(uint8_t*)0x1b = 0x82;
    *(uint8_t*)0x1a = 0x1d;
    *(uint8_t*)0x19 = 0x3c;
    *(uint64_t*)0x18 = v3391;

    // 0x18227b79c: mov qword ptr [rbp - 0x118], r9
    *(uint8_t*)0x7fff001fed1f = 0x44;
    *(uint8_t*)0x7fff001fed1e = 0xa2;
    *(uint8_t*)0x7fff001fed1d = 0x77;
    *(uint8_t*)0x7fff001fed1c = 0x50;
    *(uint8_t*)0x7fff001fed1b = 0x21;
    *(uint8_t*)0x7fff001fed1a = 0x4e;
    *(uint8_t*)0x7fff001fed19 = 0x95;
    *(uint64_t*)0x7fff001fed18 = v3425;

    // 0x18227b7ce: mov qword ptr [r13 + rcx], r9
    *(uint8_t*)0x7 = 0x77;
    *(uint8_t*)0x6 = 0xc9;
    *(uint8_t*)0x5 = 0xf1;
    *(uint8_t*)0x4 = 0x16;
    *(uint8_t*)0x3 = 0xf7;
    *(uint8_t*)0x2 = 0x20;
    *(uint8_t*)0x1 = 0xab;
    *(uint64_t*)0x0 = v3475;

    // 0x18227b844: mov qword ptr [rbp - 0xd0], r11
    *(uint8_t*)0x7fff001fed67 = 0x3d;
    *(uint8_t*)0x7fff001fed66 = 0x8e;
    *(uint8_t*)0x7fff001fed65 = 0x83;
    *(uint8_t*)0x7fff001fed64 = 0x2a;
    *(uint8_t*)0x7fff001fed63 = 0xc6;
    *(uint8_t*)0x7fff001fed62 = 0x61;
    *(uint8_t*)0x7fff001fed61 = 0x66;
    *(uint64_t*)0x7fff001fed60 = v3623;

    // 0x18227b868: mov qword ptr [rbp - 0xc8], r11
    *(uint8_t*)0x7fff001fed6f = 0x86;
    *(uint8_t*)0x7fff001fed6e = 0x45;
    *(uint8_t*)0x7fff001fed6d = 0x6d;
    *(uint8_t*)0x7fff001fed6c = 0x71;
    *(uint8_t*)0x7fff001fed6b = 0x3b;
    *(uint8_t*)0x7fff001fed6a = 0x38;
    *(uint8_t*)0x7fff001fed69 = 0xa7;
    *(uint64_t*)0x7fff001fed68 = v3661;

    // 0x18227b880: mov qword ptr [r10 + r9], rbx
    *(uint8_t*)0x1821d3c37 = 0x0;
    *(uint8_t*)0x1821d3c36 = 0x0;
    *(uint8_t*)0x1821d3c35 = 0x0;
    *(uint8_t*)0x1821d3c34 = 0x0;
    *(uint8_t*)0x1821d3c33 = 0x23;
    *(uint8_t*)0x1821d3c32 = 0xcb;
    *(uint8_t*)0x1821d3c31 = 0x4e;
    *(uint64_t*)0x1821d3c30 = v3684;

    // 0x18227b8fd: mov qword ptr [rbp - 0xe0], rdx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x1;
    *(uint8_t*)0x7fff001fed53 = 0x7f;
    *(uint8_t*)0x7fff001fed52 = 0xff;
    *(uint8_t*)0x7fff001fed51 = 0xbd;
    *(uint64_t*)0x7fff001fed50 = v3164;

    // 0x18227b963: mov qword ptr [rbp - 0x10], r14
    *(uint64_t*)0x7fff001fee20 = v2849;

    // 0x18227b978: mov qword ptr [r11 + r9], r10
    *(uint8_t*)0x1821d3c3f = 0x0;
    *(uint8_t*)0x1821d3c3e = 0x0;
    *(uint8_t*)0x1821d3c3d = 0x0;
    *(uint8_t*)0x1821d3c3c = 0x0;
    *(uint8_t*)0x1821d3c3b = 0x6;
    *(uint8_t*)0x1821d3c3a = 0x9;
    *(uint8_t*)0x1821d3c39 = 0x39;
    *(uint64_t*)0x1821d3c38 = v3961;

    // 0x18227b9c3: mov qword ptr [rbp - 0xc0], rsi
    *(uint8_t*)0x7fff001fed77 = 0x77;
    *(uint8_t*)0x7fff001fed76 = 0xc9;
    *(uint8_t*)0x7fff001fed75 = 0xf1;
    *(uint8_t*)0x7fff001fed74 = 0x16;
    *(uint8_t*)0x7fff001fed73 = 0xf7;
    *(uint8_t*)0x7fff001fed72 = 0x20;
    *(uint8_t*)0x7fff001fed71 = 0xab;
    *(uint64_t*)0x7fff001fed70 = v4049;

    // 0x18227bacf: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v4277;

    // 0x18227bb47: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x2435d6da7bf70c53;

    // 0x18227bb57: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v4518;

    // 0x18227bc16: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v4735;

    // 0x18227bc72: cmp r10, rax
    *(bytes<0>*)<sym> = t351;

    // 0x18227bca0: movzx ecx, bl
    *(bytes<0>*)<sym> = t352;
    *(bytes<0>*)<sym> = t353;

    // 0x18227bca3: and r11d, ecx
    *(bytes<0>*)<sym> = t354;

    // 0x18227bca6: mov qword ptr [rbp - 0x20], r11
    *(uint8_t*)0x7fff001fee17 = t355;
    *(uint8_t*)0x7fff001fee16 = t356;
    *(uint8_t*)0x7fff001fee15 = t357;
    *(uint8_t*)0x7fff001fee14 = t358;
    *(uint8_t*)0x7fff001fee13 = t359;
    *(uint8_t*)0x7fff001fee12 = t360;
    *(uint8_t*)0x7fff001fee11 = t361;
    *(uint64_t*)0x7fff001fee10 = v4907;

    // 0x18227bcb4: mov qword ptr [rbp - 0xa8], r10
    *(uint8_t*)0x7fff001fed8f = t362;
    *(uint8_t*)0x7fff001fed8e = t363;
    *(uint8_t*)0x7fff001fed8d = t364;
    *(uint8_t*)0x7fff001fed8c = t365;
    *(uint8_t*)0x7fff001fed8b = t366;
    *(uint8_t*)0x7fff001fed8a = t367;
    *(uint8_t*)0x7fff001fed89 = t368;
    *(uint64_t*)0x7fff001fed88 = v4936;

    // 0x18227bdc8: mov qword ptr [rbp - 0x80], r12
    *(uint8_t*)0x7fff001fedb7 = 0xf5;
    *(uint8_t*)0x7fff001fedb6 = 0xcd;
    *(uint8_t*)0x7fff001fedb5 = 0x4b;
    *(uint8_t*)0x7fff001fedb4 = 0x3d;
    *(uint8_t*)0x7fff001fedb3 = 0xeb;
    *(uint8_t*)0x7fff001fedb2 = 0x1a;
    *(uint8_t*)0x7fff001fedb1 = 0x47;
    *(uint64_t*)0x7fff001fedb0 = v2820;

    // 0x18227bde0: mov qword ptr [rbp - 8], rsi
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v5289;

    // 0x18227bdf8: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v5317;

    // 0x18227be34: mov qword ptr [rbp - 0x28], r8
    *(uint8_t*)0x7fff001fee0f = t369;
    *(uint8_t*)0x7fff001fee0e = t370;
    *(uint8_t*)0x7fff001fee0d = t371;
    *(uint8_t*)0x7fff001fee0c = t372;
    *(uint8_t*)0x7fff001fee0b = t373;
    *(uint8_t*)0x7fff001fee0a = t374;
    *(uint8_t*)0x7fff001fee09 = t375;
    *(uint64_t*)0x7fff001fee08 = v5302;

    // 0x18227bf4b: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5726;

    // 0x18227bf67: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v5759;

    // 0x18227bf81: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t376;
    *(uint8_t*)0x7fff001feda6 = t377;
    *(uint8_t*)0x7fff001feda5 = t378;
    *(uint8_t*)0x7fff001feda4 = t379;
    *(uint8_t*)0x7fff001feda3 = t380;
    *(uint8_t*)0x7fff001feda2 = t381;
    *(uint8_t*)0x7fff001feda1 = t382;
    *(uint64_t*)0x7fff001feda0 = v5778;

    // 0x18227bf97: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t383;
    *(uint8_t*)0x7fff001fedf6 = t384;
    *(uint8_t*)0x7fff001fedf5 = t385;
    *(uint8_t*)0x7fff001fedf4 = t386;
    *(uint8_t*)0x7fff001fedf3 = t387;
    *(uint8_t*)0x7fff001fedf2 = t388;
    *(uint8_t*)0x7fff001fedf1 = t389;
    *(uint64_t*)0x7fff001fedf0 = v5807;

    // 0x18227bfb0: mov qword ptr [rbp - 0x88], r15
    *(uint8_t*)0x7fff001fedaf = t390;
    *(uint8_t*)0x7fff001fedae = t391;
    *(uint8_t*)0x7fff001fedad = t392;
    *(uint8_t*)0x7fff001fedac = t393;
    *(uint8_t*)0x7fff001fedab = t394;
    *(uint8_t*)0x7fff001fedaa = t395;
    *(uint8_t*)0x7fff001feda9 = t396;
    *(uint64_t*)0x7fff001feda8 = v5850;

    // 0x18227bfed: mov qword ptr [rbp - 0x48], r13
    *(uint8_t*)0x7fff001fedef = 0x3;
    *(uint8_t*)0x7fff001fedee = 0x10;
    *(uint8_t*)0x7fff001feded = 0xe1;
    *(uint8_t*)0x7fff001fedec = 0x23;
    *(uint8_t*)0x7fff001fedeb = 0x87;
    *(uint8_t*)0x7fff001fedea = 0xa3;
    *(uint8_t*)0x7fff001fede9 = 0x34;
    *(uint64_t*)0x7fff001fede8 = v5935;

    // 0x18227c026: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t397;
    *(uint8_t*)0x7fff001fee26 = t398;
    *(uint8_t*)0x7fff001fee25 = t399;
    *(uint8_t*)0x7fff001fee24 = t400;
    *(uint8_t*)0x7fff001fee23 = t401;
    *(uint8_t*)0x7fff001fee22 = t402;
    *(uint8_t*)0x7fff001fee21 = t403;
    *(uint64_t*)0x7fff001fee20 = v6025;

    // 0x18227c081: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0xc6;
    *(uint8_t*)0x7fff001fee0e = 0xa0;
    *(uint8_t*)0x7fff001fee0d = 0x1b;
    *(uint8_t*)0x7fff001fee0c = 0xba;
    *(uint8_t*)0x7fff001fee0b = 0xb0;
    *(uint8_t*)0x7fff001fee0a = 0x5e;
    *(uint8_t*)0x7fff001fee09 = 0xe2;
    *(uint64_t*)0x7fff001fee08 = v6111;

    // 0x18227c0a2: mov qword ptr [rbp - 0x38], rsi
    *(uint8_t*)0x7fff001fedff = 0xa;
    *(uint8_t*)0x7fff001fedfe = 0xaf;
    *(uint8_t*)0x7fff001fedfd = 0x96;
    *(uint8_t*)0x7fff001fedfc = 0x74;
    *(uint8_t*)0x7fff001fedfb = 0xe2;
    *(uint8_t*)0x7fff001fedfa = 0x75;
    *(uint8_t*)0x7fff001fedf9 = 0x9b;
    *(uint64_t*)0x7fff001fedf8 = v6145;

    // 0x18227c0b7: mov qword ptr [rbp - 0x30], rbx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v6178;

    // 0x18227c0eb: mov qword ptr [r12], r13
    *(uint8_t*)0x7fff001fee47 = t404;
    *(uint8_t*)0x7fff001fee46 = t405;
    *(uint8_t*)0x7fff001fee45 = t406;
    *(uint8_t*)0x7fff001fee44 = t407;
    *(uint8_t*)0x7fff001fee43 = t408;
    *(uint8_t*)0x7fff001fee42 = t409;
    *(uint8_t*)0x7fff001fee41 = t410;
    *(uint64_t*)0x7fff001fee40 = v6250;

    // 0x18227c0ef: mov qword ptr [r12 + 8], r8
    *(uint8_t*)0x7fff001fee4f = t411;
    *(uint8_t*)0x7fff001fee4e = t412;
    *(uint8_t*)0x7fff001fee4d = t413;
    *(uint8_t*)0x7fff001fee4c = t414;
    *(uint8_t*)0x7fff001fee4b = t415;
    *(uint8_t*)0x7fff001fee4a = t416;
    *(uint8_t*)0x7fff001fee49 = t417;
    *(uint64_t*)0x7fff001fee48 = v6240;

    // 0x18227c127: mov qword ptr [r12 + 0x30], r9
    *(uint8_t*)0x7fff001fee77 = t418;
    *(uint8_t*)0x7fff001fee76 = t419;
    *(uint8_t*)0x7fff001fee75 = t420;
    *(uint8_t*)0x7fff001fee74 = t421;
    *(uint8_t*)0x7fff001fee73 = t422;
    *(uint8_t*)0x7fff001fee72 = t423;
    *(uint8_t*)0x7fff001fee71 = t424;
    *(uint64_t*)0x7fff001fee70 = v6346;

    // 0x18227c17c: mov qword ptr [r12 + 0x50], rdi
    *(uint8_t*)0x7fff001fee97 = t425;
    *(uint8_t*)0x7fff001fee96 = t426;
    *(uint8_t*)0x7fff001fee95 = t427;
    *(uint8_t*)0x7fff001fee94 = t428;
    *(uint8_t*)0x7fff001fee93 = t429;
    *(uint8_t*)0x7fff001fee92 = t430;
    *(uint8_t*)0x7fff001fee91 = t431;
    *(uint64_t*)0x7fff001fee90 = v6451;

    // 0x18227c210: mov qword ptr [rbp - 0x70], r11
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v5917;

    // 0x18227c21b: mov qword ptr [r12 + 0x68], rbx
    *(uint8_t*)0x7fff001feeaf = t432;
    *(uint8_t*)0x7fff001feeae = t433;
    *(uint8_t*)0x7fff001feead = t434;
    *(uint8_t*)0x7fff001feeac = t435;
    *(uint8_t*)0x7fff001feeab = t436;
    *(uint8_t*)0x7fff001feeaa = t437;
    *(uint8_t*)0x7fff001feea9 = t438;
    *(uint64_t*)0x7fff001feea8 = v6693;

    // 0x18227c2b9: mov qword ptr [r12 + 0x160], rcx
    *(uint8_t*)0x7fff001fefa7 = t439;
    *(uint8_t*)0x7fff001fefa6 = t440;
    *(uint8_t*)0x7fff001fefa5 = t441;
    *(uint8_t*)0x7fff001fefa4 = t442;
    *(uint8_t*)0x7fff001fefa3 = t443;
    *(uint8_t*)0x7fff001fefa2 = t444;
    *(uint8_t*)0x7fff001fefa1 = t445;
    *(uint64_t*)0x7fff001fefa0 = v6914;

    // 0x18227c3a0: mov qword ptr [r12 + 0x168], r8
    *(uint8_t*)0x7fff001fefaf = t446;
    *(uint8_t*)0x7fff001fefae = t447;
    *(uint8_t*)0x7fff001fefad = t448;
    *(uint8_t*)0x7fff001fefac = t449;
    *(uint8_t*)0x7fff001fefab = t450;
    *(uint8_t*)0x7fff001fefaa = t451;
    *(uint8_t*)0x7fff001fefa9 = t452;
    *(uint64_t*)0x7fff001fefa8 = v7205;

    // 0x18227c409: mov qword ptr [r12 + 0x188], rax
    *(uint8_t*)0x7fff001fefcf = t453;
    *(uint8_t*)0x7fff001fefce = t454;
    *(uint8_t*)0x7fff001fefcd = t455;
    *(uint8_t*)0x7fff001fefcc = t456;
    *(uint8_t*)0x7fff001fefcb = t457;
    *(uint8_t*)0x7fff001fefca = t458;
    *(uint8_t*)0x7fff001fefc9 = t459;
    *(uint64_t*)0x7fff001fefc8 = v7337;

    // 0x18227c447: mov qword ptr [r12 + 0x198], rdi
    *(uint8_t*)0x7fff001fefdf = t460;
    *(uint8_t*)0x7fff001fefde = t461;
    *(uint8_t*)0x7fff001fefdd = t462;
    *(uint8_t*)0x7fff001fefdc = t463;
    *(uint8_t*)0x7fff001fefdb = t464;
    *(uint8_t*)0x7fff001fefda = t465;
    *(uint8_t*)0x7fff001fefd9 = t466;
    *(uint64_t*)0x7fff001fefd8 = v7402;

    // 0x18221fa35: call 0x18221a20d
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x82;
    *(uint8_t*)0x7fff001fee3a = 0x21;
    *(uint8_t*)0x7fff001fee39 = 0xfa;
    *(uint64_t*)0x7fff001fee38 = 0x18221fa3a;

    // 0x18221fa42: call 0x18005c622
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x82;
    *(uint8_t*)0x7fff001feffa = 0x21;
    *(uint8_t*)0x7fff001feff9 = 0xfa;
    *(uint64_t*)0x7fff001feff8 = 0x18221fa47;

    // 0x18005c622: push rsi
    *(uint8_t*)0x7fff001feff7 = t467;
    *(uint8_t*)0x7fff001feff6 = t468;
    *(uint8_t*)0x7fff001feff5 = t469;
    *(uint8_t*)0x7fff001feff4 = t470;
    *(uint8_t*)0x7fff001feff3 = t471;
    *(uint8_t*)0x7fff001feff2 = t472;
    *(uint8_t*)0x7fff001feff1 = t473;
    *(uint64_t*)0x7fff001feff0 = v7659;

    // 0x18005c623: push rdi
    *(uint8_t*)0x7fff001fefef = t474;
    *(uint8_t*)0x7fff001fefee = t475;
    *(uint8_t*)0x7fff001fefed = t476;
    *(uint8_t*)0x7fff001fefec = t477;
    *(uint8_t*)0x7fff001fefeb = t478;
    *(uint8_t*)0x7fff001fefea = t479;
    *(uint8_t*)0x7fff001fefe9 = t480;
    *(uint64_t*)0x7fff001fefe8 = v7649;

    // 0x18005c624: push rbx
    *(uint8_t*)0x7fff001fefe7 = t481;
    *(uint8_t*)0x7fff001fefe6 = t482;
    *(uint8_t*)0x7fff001fefe5 = t483;
    *(uint8_t*)0x7fff001fefe4 = t484;
    *(uint8_t*)0x7fff001fefe3 = t485;
    *(uint8_t*)0x7fff001fefe2 = t486;
    *(uint8_t*)0x7fff001fefe1 = t487;
    *(uint64_t*)0x7fff001fefe0 = v7615;

    // 0x18005c66f: test r9, r9
    *(bytes<0>*)<sym> = v7671;

    // 0x18005c692: test r9, rcx
    *(bytes<0>*)<sym> = t488;
```
