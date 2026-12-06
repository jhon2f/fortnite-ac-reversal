# Devirtualized pseudocode — chain driver_14048eea8

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14048eea8` |
| seed | `0xac5b8ff8873a715d` |
| insns_emulated | `4000` |
| expected_insns | `1129` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x752966d3967fd72a` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1355 |
| raw mem_writes | 8077 |
| stmts after lifting | 5052 |
| constant-only writes before fold | 3651 |
| constant-only writes after fold  | 3651 |
| byte-stores coalesced | 398 |
| stmts killed by DCE | 2817 |
| CSE duplicate RHS avoided | 58 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 2.73 |

## Final register state (meta.final_regs)

```
   rax = 0x1a46dd850f8d1574
   rcx = 0x3a3bb1add989b8cb
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fee88
   rip = 0x752966d3967fd72c
```

## CSE common sub-expressions

```
    t1 = concat(extract<63:8>(v2403), 0x0)
    t2 = (v4304 + v4285)
    t3 = (v6585 - v6558)
    t4 = (v6597 + v6558)
    t5 = (v6614 - v6601)
    t6 = (v6597 + v6624)
    t7 = (v6587 - v6639)
    t8 = (v6601 + v6624)
    t9 = (v7168 - v6601)
   t10 = (v7190 - v6624)
   t11 = (v6672 + v7224)
   t12 = (v7216 - v7224)
   t13 = (v7510 + v4390)
   t14 = (v7746 - v4367)
   t15 = (v7748 + v7756)
   t16 = (v7781 + v7768)
   t17 = (v7774 - v7783)
   t18 = (v7799 + v7791)
   t19 = (v7758 - v7768)
   t20 = (v7813 - v7809)
   t21 = (v8178 - v7809)
   t22 = (v8180 - v7768)
   t23 = (v8188 + v8171)
   t24 = (v7768 + v4390)
   t25 = (v8204 + v7809)
   t26 = (v8228 - v8246)
   t27 = (v8236 + v8246)
   t28 = zext<?>(v9460)
   t29 = zext<?>(v9537)
   t30 = zext<?>(v9614)
   t31 = zext<?>(v9767)
   t32 = zext<?>(v9996)
   t33 = zext<?>(v10035)
   t34 = zext<?>(v10112)
   t35 = zext<?>(v10227)
   t36 = zext<?>(v10266)
   t37 = zext<?>(v10305)
   t38 = (v10447 << 0x2a)
   t39 = (v10449 | v8680)
   t40 = (v10553 ^ v10456)
   t41 = zext<?>(v11515)
   t42 = zext<?>(v11592)
   t43 = zext<?>(v12011)
   t44 = zext<?>(v12088)
   t45 = zext<?>(v12203)
   t46 = (v12593 ^ v12427)
   t47 = (v12811 * v12809)
   t48 = (v12817 >> 0x20)
   t49 = (v12826 >> 0x3c)
   t50 = (v12819 >> (zext<64>(extract<7:0>(v12828)) & 0x3f))
   t51 = (v12835 ^ v12813)
   t52 = (v12842 * v12809)
   t53 = (v12849 ^ v12807)
   t54 = (v12860 * v12853)
   t55 = (v12866 ^ v12807)
   t56 = (v12868 ^ v12862)
   t57 = (v12882 * v12853)
   t58 = (v12888 ^ v12884)
   t59 = (v12897 * v12853)
   t60 = (v12903 - v12899)
   t61 = extract<63:56>(v2048)
   t62 = extract<55:48>(v2048)
   t63 = extract<47:40>(v2048)
   t64 = extract<39:32>(v2048)
   t65 = extract<31:24>(v2048)
   t66 = extract<23:16>(v2048)
   t67 = extract<15:8>(v2048)
   t68 = extract<63:56>(v2050)
   t69 = extract<55:48>(v2050)
   t70 = extract<47:40>(v2050)
   t71 = extract<39:32>(v2050)
   t72 = extract<31:24>(v2050)
   t73 = extract<23:16>(v2050)
   t74 = extract<15:8>(v2050)
   t75 = extract<63:56>(v2054)
   t76 = extract<55:48>(v2054)
   t77 = extract<47:40>(v2054)
   t78 = extract<39:32>(v2054)
   t79 = extract<31:24>(v2054)
   t80 = extract<23:16>(v2054)
   t81 = extract<15:8>(v2054)
   t82 = extract<63:56>(v2058)
   t83 = extract<55:48>(v2058)
   t84 = extract<47:40>(v2058)
   t85 = extract<39:32>(v2058)
   t86 = extract<31:24>(v2058)
   t87 = extract<23:16>(v2058)
   t88 = extract<15:8>(v2058)
   t89 = extract<63:56>(v2056)
   t90 = extract<55:48>(v2056)
   t91 = extract<47:40>(v2056)
   t92 = extract<39:32>(v2056)
   t93 = extract<31:24>(v2056)
   t94 = extract<23:16>(v2056)
   t95 = extract<15:8>(v2056)
   t96 = extract<63:56>(v2051)
   t97 = extract<55:48>(v2051)
   t98 = extract<47:40>(v2051)
   t99 = extract<39:32>(v2051)
  t100 = extract<31:24>(v2051)
  t101 = extract<23:16>(v2051)
  t102 = extract<15:8>(v2051)
  t103 = extract<63:56>(v2053)
  t104 = extract<55:48>(v2053)
  t105 = extract<47:40>(v2053)
  t106 = extract<39:32>(v2053)
  t107 = extract<31:24>(v2053)
  t108 = extract<23:16>(v2053)
  t109 = extract<15:8>(v2053)
  t110 = extract<63:56>(v2055)
  t111 = extract<55:48>(v2055)
  t112 = extract<47:40>(v2055)
  t113 = extract<39:32>(v2055)
  t114 = extract<31:24>(v2055)
  t115 = extract<23:16>(v2055)
  t116 = extract<15:8>(v2055)
  t117 = extract<63:56>(v2057)
  t118 = extract<55:48>(v2057)
  t119 = extract<47:40>(v2057)
  t120 = extract<39:32>(v2057)
  t121 = extract<31:24>(v2057)
  t122 = extract<23:16>(v2057)
  t123 = extract<15:8>(v2057)
  t124 = extract<63:56>(v2403)
  t125 = extract<55:48>(v2403)
  t126 = extract<47:40>(v2403)
  t127 = extract<39:32>(v2403)
  t128 = extract<31:24>(v2403)
  t129 = extract<23:16>(v2403)
  t130 = extract<15:8>(v2403)
  t131 = extract<63:56>(v2059)
  t132 = extract<55:48>(v2059)
  t133 = extract<47:40>(v2059)
  t134 = extract<39:32>(v2059)
  t135 = extract<31:24>(v2059)
  t136 = extract<23:16>(v2059)
  t137 = extract<15:8>(v2059)
  t138 = extract<63:56>(v2049)
  t139 = extract<55:48>(v2049)
  t140 = extract<47:40>(v2049)
  t141 = extract<39:32>(v2049)
  t142 = extract<31:24>(v2049)
  t143 = extract<23:16>(v2049)
  t144 = extract<15:8>(v2049)
  t145 = extract<63:56>(v4306)
  t146 = extract<55:48>(v4306)
  t147 = extract<47:40>(v4306)
  t148 = extract<39:32>(v4306)
  t149 = extract<31:24>(v4306)
  t150 = extract<23:16>(v4306)
  t151 = extract<15:8>(v4306)
  t152 = extract<63:56>(v4325)
  t153 = extract<55:48>(v4325)
  t154 = extract<47:40>(v4325)
  t155 = extract<39:32>(v4325)
  t156 = extract<31:24>(v4325)
  t157 = extract<23:16>(v4325)
  t158 = extract<15:8>(v4325)
  t159 = extract<63:56>(v5042)
  t160 = extract<55:48>(v5042)
  t161 = extract<47:40>(v5042)
  t162 = extract<39:32>(v5042)
  t163 = extract<31:24>(v5042)
  t164 = extract<23:16>(v5042)
  t165 = extract<15:8>(v5042)
  t166 = extract<63:56>(v5055)
  t167 = extract<55:48>(v5055)
  t168 = extract<47:40>(v5055)
  t169 = extract<39:32>(v5055)
  t170 = extract<31:24>(v5055)
  t171 = extract<23:16>(v5055)
  t172 = extract<15:8>(v5055)
  t173 = extract<63:56>(v5094)
  t174 = extract<55:48>(v5094)
  t175 = extract<47:40>(v5094)
  t176 = extract<39:32>(v5094)
  t177 = extract<31:24>(v5094)
  t178 = extract<23:16>(v5094)
  t179 = extract<15:8>(v5094)
  t180 = extract<63:56>(v6491)
  t181 = extract<55:48>(v6491)
  t182 = extract<47:40>(v6491)
  t183 = extract<39:32>(v6491)
  t184 = extract<31:24>(v6491)
  t185 = extract<23:16>(v6491)
  t186 = extract<15:8>(v6491)
  t187 = extract<63:56>(v6601)
  t188 = extract<55:48>(v6601)
  t189 = extract<47:40>(v6601)
  t190 = extract<39:32>(v6601)
  t191 = extract<31:24>(v6601)
  t192 = extract<23:16>(v6601)
  t193 = extract<15:8>(v6601)
  t194 = extract<63:56>(v6624)
  t195 = extract<55:48>(v6624)
  t196 = extract<47:40>(v6624)
  t197 = extract<39:32>(v6624)
  t198 = extract<31:24>(v6624)
  t199 = extract<23:16>(v6624)
  t200 = extract<15:8>(v6624)
  t201 = extract<63:56>(v6647)
  t202 = extract<55:48>(v6647)
  t203 = extract<47:40>(v6647)
  t204 = extract<39:32>(v6647)
  t205 = extract<31:24>(v6647)
  t206 = extract<23:16>(v6647)
  t207 = extract<15:8>(v6647)
  t208 = extract<63:56>(v7248)
  t209 = extract<55:48>(v7248)
  t210 = extract<47:40>(v7248)
  t211 = extract<39:32>(v7248)
  t212 = extract<31:24>(v7248)
  t213 = extract<23:16>(v7248)
  t214 = extract<15:8>(v7248)
  t215 = extract<63:56>(v8022)
  t216 = extract<55:48>(v8022)
  t217 = extract<47:40>(v8022)
  t218 = extract<39:32>(v8022)
  t219 = extract<31:24>(v8022)
  t220 = extract<23:16>(v8022)
  t221 = extract<15:8>(v8022)
  t222 = extract<63:56>(v7516)
  t223 = extract<55:48>(v7516)
  t224 = extract<47:40>(v7516)
  t225 = extract<39:32>(v7516)
  t226 = extract<31:24>(v7516)
  t227 = extract<23:16>(v7516)
  t228 = extract<15:8>(v7516)
  t229 = extract<63:56>(v8083)
  t230 = extract<55:48>(v8083)
  t231 = extract<47:40>(v8083)
  t232 = extract<39:32>(v8083)
  t233 = extract<31:24>(v8083)
  t234 = extract<23:16>(v8083)
  t235 = extract<15:8>(v8083)
  t236 = extract<63:56>(v8272)
  t237 = extract<55:48>(v8272)
  t238 = extract<47:40>(v8272)
  t239 = extract<39:32>(v8272)
  t240 = extract<31:24>(v8272)
  t241 = extract<23:16>(v8272)
  t242 = extract<15:8>(v8272)
  t243 = extract<63:56>(v8680)
  t244 = extract<55:48>(v8680)
  t245 = extract<47:40>(v8680)
  t246 = extract<39:32>(v8680)
  t247 = extract<31:24>(v8680)
  t248 = extract<23:16>(v8680)
  t249 = extract<15:8>(v8680)
  t250 = extract<63:56>(v8686)
  t251 = extract<55:48>(v8686)
  t252 = extract<47:40>(v8686)
  t253 = extract<39:32>(v8686)
  t254 = extract<31:24>(v8686)
  t255 = extract<23:16>(v8686)
  t256 = extract<15:8>(v8686)
  t257 = extract<63:56>(v8692)
  t258 = extract<55:48>(v8692)
  t259 = extract<47:40>(v8692)
  t260 = extract<39:32>(v8692)
  t261 = extract<31:24>(v8692)
  t262 = extract<23:16>(v8692)
  t263 = extract<15:8>(v8692)
  t264 = extract<63:56>(v8700)
  t265 = extract<55:48>(v8700)
  t266 = extract<47:40>(v8700)
  t267 = extract<39:32>(v8700)
  t268 = extract<31:24>(v8700)
  t269 = extract<23:16>(v8700)
  t270 = extract<15:8>(v8700)
  t271 = extract<63:56>(v8730)
  t272 = extract<55:48>(v8730)
  t273 = extract<47:40>(v8730)
  t274 = extract<39:32>(v8730)
  t275 = extract<31:24>(v8730)
  t276 = extract<23:16>(v8730)
  t277 = extract<15:8>(v8730)
  t278 = extract<63:56>(v8710)
  t279 = extract<55:48>(v8710)
  t280 = extract<47:40>(v8710)
  t281 = extract<39:32>(v8710)
  t282 = extract<31:24>(v8710)
  t283 = extract<23:16>(v8710)
  t284 = extract<15:8>(v8710)
  t285 = extract<63:56>(v8714)
  t286 = extract<55:48>(v8714)
  t287 = extract<47:40>(v8714)
  t288 = extract<39:32>(v8714)
  t289 = extract<31:24>(v8714)
  t290 = extract<23:16>(v8714)
  t291 = extract<15:8>(v8714)
  t292 = extract<63:56>(v8716)
  t293 = extract<55:48>(v8716)
  t294 = extract<47:40>(v8716)
  t295 = extract<39:32>(v8716)
  t296 = extract<31:24>(v8716)
  t297 = extract<23:16>(v8716)
  t298 = extract<15:8>(v8716)
  t299 = extract<63:56>(v8722)
  t300 = extract<55:48>(v8722)
  t301 = extract<47:40>(v8722)
  t302 = extract<39:32>(v8722)
  t303 = extract<31:24>(v8722)
  t304 = extract<23:16>(v8722)
  t305 = extract<15:8>(v8722)
  t306 = extract<63:56>(v9102)
  t307 = extract<55:48>(v9102)
  t308 = extract<47:40>(v9102)
  t309 = extract<39:32>(v9102)
  t310 = extract<31:24>(v9102)
  t311 = extract<23:16>(v9102)
  t312 = extract<15:8>(v9102)
  t313 = extract<63:56>(v8732)
  t314 = extract<55:48>(v8732)
  t315 = extract<47:40>(v8732)
  t316 = extract<39:32>(v8732)
  t317 = extract<31:24>(v8732)
  t318 = extract<23:16>(v8732)
  t319 = extract<15:8>(v8732)
  t320 = extract<63:56>(v8736)
  t321 = extract<55:48>(v8736)
  t322 = extract<47:40>(v8736)
  t323 = extract<39:32>(v8736)
  t324 = extract<31:24>(v8736)
  t325 = extract<23:16>(v8736)
  t326 = extract<15:8>(v8736)
  t327 = concat(v8793, v8794, v8795, v8796, v8797, v8798, v8799, v8800, v8774, v8775, v8776, v8777, v8778, v8779, v8780, v8781)
  t328 = concat(v8823, v8824, v8825, v8826, v8827, v8828, v8829, v8830, v8804, v8805, v8806, v8807, v8808, v8809, v8810, v8811)
  t329 = concat(v8864, v8865, v8866, v8867, v8868, v8869, v8870, v8871, v8853, v8854, v8855, v8856, v8857, v8858, v8859, v8860)
  t330 = concat(v8970, v8971, v8972, v8973, v8974, v8975, v8976, v8977, v8932, v8933, v8934, v8935, v8936, v8937, v8938, v8939)
  t331 = concat(v9160, v9161, v9162, v9163, v9164, v9165, v9166, v9167, v9149, v9150, v9151, v9152, v9153, v9154, v9155, v9156)
  t332 = concat(v9182, v9183, v9184, v9185, v9186, v9187, v9188, v9189, v9171, v9172, v9173, v9174, v9175, v9176, v9177, v9178)
  t333 = concat(v9223, v9224, v9225, v9226, v9227, v9228, v9229, v9230, v9204, v9205, v9206, v9207, v9208, v9209, v9210, v9211)
  t334 = concat(v9283, v9284, v9285, v9286, v9287, v9288, v9289, v9290, v9264, v9265, v9266, v9267, v9268, v9269, v9270, v9271)
  t335 = concat(v9313, v9314, v9315, v9316, v9317, v9318, v9319, v9320, v9294, v9295, v9296, v9297, v9298, v9299, v9300, v9301)
  t336 = concat(v9324, v9325, v9326, v9327, v9328, v9329, v9330, v9331, v9305, v9306, v9307, v9308, v9309, v9310, v9311, v9312)
  t337 = extract<63:56>(v10439)
  t338 = extract<55:48>(v10439)
  t339 = extract<47:40>(v10439)
  t340 = extract<39:32>(v10439)
  t341 = extract<31:24>(v10439)
  t342 = extract<23:16>(v10439)
  t343 = extract<15:8>(v10439)
  t344 = extract<63:56>(v10445)
  t345 = extract<55:48>(v10445)
  t346 = extract<47:40>(v10445)
  t347 = extract<39:32>(v10445)
  t348 = extract<31:24>(v10445)
  t349 = extract<23:16>(v10445)
  t350 = extract<15:8>(v10445)
  t351 = extract<63:56>(v10555)
  t352 = extract<55:48>(v10555)
  t353 = extract<47:40>(v10555)
  t354 = extract<39:32>(v10555)
  t355 = extract<31:24>(v10555)
  t356 = extract<23:16>(v10555)
  t357 = extract<15:8>(v10555)
  t358 = extract<63:56>(v10665)
  t359 = extract<55:48>(v10665)
  t360 = extract<47:40>(v10665)
  t361 = extract<39:32>(v10665)
  t362 = extract<31:24>(v10665)
  t363 = extract<23:16>(v10665)
  t364 = extract<15:8>(v10665)
  t365 = extract<63:56>(v10671)
  t366 = extract<55:48>(v10671)
  t367 = extract<47:40>(v10671)
  t368 = extract<39:32>(v10671)
  t369 = extract<31:24>(v10671)
  t370 = extract<23:16>(v10671)
  t371 = extract<15:8>(v10671)
  t372 = extract<63:56>(v10709)
  t373 = extract<55:48>(v10709)
  t374 = extract<47:40>(v10709)
  t375 = extract<39:32>(v10709)
  t376 = extract<31:24>(v10709)
  t377 = extract<23:16>(v10709)
  t378 = extract<15:8>(v10709)
  t379 = extract<63:56>(v10693)
  t380 = extract<55:48>(v10693)
  t381 = extract<47:40>(v10693)
  t382 = extract<39:32>(v10693)
  t383 = extract<31:24>(v10693)
  t384 = extract<23:16>(v10693)
  t385 = extract<15:8>(v10693)
  t386 = extract<63:56>(v10695)
  t387 = extract<55:48>(v10695)
  t388 = extract<47:40>(v10695)
  t389 = extract<39:32>(v10695)
  t390 = extract<31:24>(v10695)
  t391 = extract<23:16>(v10695)
  t392 = extract<15:8>(v10695)
  t393 = extract<63:56>(v10701)
  t394 = extract<55:48>(v10701)
  t395 = extract<47:40>(v10701)
  t396 = extract<39:32>(v10701)
  t397 = extract<31:24>(v10701)
  t398 = extract<23:16>(v10701)
  t399 = extract<15:8>(v10701)
  t400 = extract<63:56>(v11081)
  t401 = extract<55:48>(v11081)
  t402 = extract<47:40>(v11081)
  t403 = extract<39:32>(v11081)
  t404 = extract<31:24>(v11081)
  t405 = extract<23:16>(v11081)
  t406 = extract<15:8>(v11081)
  t407 = concat(v10802, v10803, v10804, v10805, v10806, v10807, v10808, v10809, v10783, v10784, v10785, v10786, v10787, v10788, v10789, v10790)
  t408 = concat(v10843, v10844, v10845, v10846, v10847, v10848, v10849, v10850, v10832, v10833, v10834, v10835, v10836, v10837, v10838, v10839)
  t409 = concat(v11161, v11162, v11163, v11164, v11165, v11166, v11167, v11168, v11150, v11151, v11152, v11153, v11154, v11155, v11156, v11157)
  t410 = concat(v11202, v11203, v11204, v11205, v11206, v11207, v11208, v11209, v11183, v11184, v11185, v11186, v11187, v11188, v11189, v11190)
  t411 = concat(v11262, v11263, v11264, v11265, v11266, v11267, v11268, v11269, v11243, v11244, v11245, v11246, v11247, v11248, v11249, v11250)
  t412 = extract<63:56>(v12443)
  t413 = extract<55:48>(v12443)
  t414 = extract<47:40>(v12443)
  t415 = extract<39:32>(v12443)
  t416 = extract<31:24>(v12443)
  t417 = extract<23:16>(v12443)
  t418 = extract<15:8>(v12443)
  t419 = extract<63:56>(v12431)
  t420 = extract<55:48>(v12431)
  t421 = extract<47:40>(v12431)
  t422 = extract<39:32>(v12431)
  t423 = extract<31:24>(v12431)
  t424 = extract<23:16>(v12431)
  t425 = extract<15:8>(v12431)
  t426 = extract<63:56>(v12441)
  t427 = extract<55:48>(v12441)
  t428 = extract<47:40>(v12441)
  t429 = extract<39:32>(v12441)
  t430 = extract<31:24>(v12441)
  t431 = extract<23:16>(v12441)
  t432 = extract<15:8>(v12441)
  t433 = extract<63:56>(v12445)
  t434 = extract<55:48>(v12445)
  t435 = extract<47:40>(v12445)
  t436 = extract<39:32>(v12445)
  t437 = extract<31:24>(v12445)
  t438 = extract<23:16>(v12445)
  t439 = extract<15:8>(v12445)
  t440 = extract<63:56>(v12447)
  t441 = extract<55:48>(v12447)
  t442 = extract<47:40>(v12447)
  t443 = extract<39:32>(v12447)
  t444 = extract<31:24>(v12447)
  t445 = extract<23:16>(v12447)
  t446 = extract<15:8>(v12447)
  t447 = extract<63:56>(v12595)
  t448 = extract<55:48>(v12595)
  t449 = extract<47:40>(v12595)
  t450 = extract<39:32>(v12595)
  t451 = extract<31:24>(v12595)
  t452 = extract<23:16>(v12595)
  t453 = extract<15:8>(v12595)
  t454 = extract<63:56>(v12427)
  t455 = extract<55:48>(v12427)
  t456 = extract<47:40>(v12427)
  t457 = extract<39:32>(v12427)
  t458 = extract<31:24>(v12427)
  t459 = extract<23:16>(v12427)
  t460 = extract<15:8>(v12427)
  t461 = extract<63:56>(v12703)
  t462 = extract<55:48>(v12703)
  t463 = extract<47:40>(v12703)
  t464 = extract<39:32>(v12703)
  t465 = extract<31:24>(v12703)
  t466 = extract<23:16>(v12703)
  t467 = extract<15:8>(v12703)
  t468 = extract<63:56>(v12733)
  t469 = extract<55:48>(v12733)
  t470 = extract<47:40>(v12733)
  t471 = extract<39:32>(v12733)
  t472 = extract<31:24>(v12733)
  t473 = extract<23:16>(v12733)
  t474 = extract<15:8>(v12733)
  t475 = extract<7:0>(v12899)
  t476 = (0x2 * extract<7:0>(v12899))
  t477 = (0x3 * extract<7:0>(v12899))
  t478 = (0x4 * extract<7:0>(v12899))
  t479 = (0x5 * extract<7:0>(v12899))
  t480 = (0x6 * extract<7:0>(v12899))
  t481 = (0x7 * extract<7:0>(v12899))
  t482 = (0x8 * extract<7:0>(v12899))
  t483 = (0x9 * extract<7:0>(v12899))
  t484 = (0xa * extract<7:0>(v12899))
  t485 = (0xb * extract<7:0>(v12899))
  t486 = (0xc * extract<7:0>(v12899))
  t487 = (0xd * extract<7:0>(v12899))
  t488 = (0xe * extract<7:0>(v12899))
  t489 = (0xf * extract<7:0>(v12899))
  t490 = (0x10 * extract<7:0>(v12899))
  t491 = (0x11 * extract<7:0>(v12899))
  t492 = (0x12 * extract<7:0>(v12899))
  t493 = (0x13 * extract<7:0>(v12899))
  t494 = (0x14 * extract<7:0>(v12899))
  t495 = (0x15 * extract<7:0>(v12899))
  t496 = (0x16 * extract<7:0>(v12899))
  t497 = (0x17 * extract<7:0>(v12899))
  t498 = (0x18 * extract<7:0>(v12899))
  t499 = (0x19 * extract<7:0>(v12899))
  t500 = (0x1a * extract<7:0>(v12899))
  t501 = (0x1b * extract<7:0>(v12899))
  t502 = (0x1c * extract<7:0>(v12899))
  t503 = (0x1d * extract<7:0>(v12899))
  t504 = (0x1e * extract<7:0>(v12899))
  t505 = (0x1f * extract<7:0>(v12899))
  t506 = (0x20 * extract<7:0>(v12899))
  t507 = (0x21 * extract<7:0>(v12899))
  t508 = (0x22 * extract<7:0>(v12899))
  t509 = (0x23 * extract<7:0>(v12899))
  t510 = (0x24 * extract<7:0>(v12899))
  t511 = (0x25 * extract<7:0>(v12899))
  t512 = (0x26 * extract<7:0>(v12899))
  t513 = (0x27 * extract<7:0>(v12899))
  t514 = (0x28 * extract<7:0>(v12899))
  t515 = (0x29 * extract<7:0>(v12899))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1400164db: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140c0f744: mov rbp, rsp
    rbp = v2770;

    // 0x140c0f74e: mov r15, qword ptr [r12 + 0x198]
    r15 = v2731;

    // 0x140c0f786: mov rax, rdx
    rax = v2834;

    // 0x140c0f790: mov rsi, qword ptr [r12 + 0xc0]
    rsi = v2390;

    // 0x140c0f7b9: imul rdx, rax
    rdx = v2882;

    // 0x140c0f81c: mov r14, rdx
    r14 = v3011;

    // 0x140c0f829: mov rdx, rax
    rdx = v3009;

    // 0x140c0f833: mov rcx, rdx
    rcx = v3026;

    // 0x140c0f83a: mov r11, rdx
    r11 = v3026;

    // 0x140c0f841: shr r11, cl
    r11 = v3041;

    // 0x140c0f851: mov r8, rax
    r8 = v3009;

    // 0x140c0f85b: mov rcx, r8
    rcx = v3073;

    // 0x140c0f862: mov rdx, r8
    rdx = v3073;

    // 0x140c0f881: mov r8, rax
    r8 = v3009;

    // 0x140c0f884: mov r9, rax
    r9 = v3009;

    // 0x140c0f895: mov rcx, r8
    rcx = v3141;

    // 0x140c0f89c: mov rsi, r8
    rsi = v3141;

    // 0x140c0f8ba: mov rcx, r9
    rcx = v3186;

    // 0x140c0f8c1: mov r10, r9
    r10 = v3186;

    // 0x140c0f91e: mov r11, qword ptr [r12 + 0xf0]
    r11 = v2406;

    // 0x140c0f930: mov rsi, r11
    rsi = v3323;

    // 0x140c0f933: xor rsi, rdx
    rsi = v3325;

    // 0x140c0f93a: mov rcx, rsi
    rcx = v3336;

    // 0x140c0f941: mov r8, rsi
    r8 = v3336;

    // 0x140c0f95c: mov rsi, r11
    rsi = v3323;

    // 0x140c0f95f: xor rsi, rdx
    rsi = v3376;

    // 0x140c0f966: mov rcx, rsi
    rcx = v3387;

    // 0x140c0f96d: mov rdi, rsi
    rdi = v3387;

    // 0x140c0f9b3: mov rsi, r11
    rsi = v3323;

    // 0x140c0f9b6: xor rsi, rdx
    rsi = v3482;

    // 0x140c0f9bd: mov rcx, rsi
    rcx = v3493;

    // 0x140c0f9c4: mov rdi, rsi
    rdi = v3493;

    // 0x140c0f9f9: mov rsi, r11
    rsi = v3323;

    // 0x140c0f9fc: xor rsi, rdx
    rsi = v3567;

    // 0x140c0fa03: mov rcx, rsi
    rcx = v3578;

    // 0x140c0fa0a: mov rdi, rsi
    rdi = v3578;

    // 0x140c0fa48: mov r9, r11
    r9 = v3323;

    // 0x140c0fa4b: xor r9, rdi
    r9 = v3667;

    // 0x140c0fa52: mov rcx, r9
    rcx = v3678;

    // 0x140c0fa59: mov rsi, r9
    rsi = v3678;

    // 0x140c0fa74: mov r12, r11
    r12 = v3323;

    // 0x140c0fa77: xor r12, r14
    r12 = v3707;

    // 0x140c0fa7e: mov rcx, r12
    rcx = v3729;

    // 0x140c0fa85: mov r8, r12
    r8 = v3729;

    // 0x140c0faa2: mov r12, rcx
    r12 = v3782;

    // 0x140c0faac: mov rax, qword ptr [rbp - 0xa8]
    rax = v2979;

    // 0x140c0fac6: sete bl
    rbx = t1;

    // 0x140c0fad6: mov rsi, r11
    rsi = v3323;

    // 0x140c0fad9: xor rsi, rdx
    rsi = v3836;

    // 0x140c0fae0: mov rcx, rsi
    rcx = v3847;

    // 0x140c0fae7: mov rdi, rsi
    rdi = v3847;

    // 0x140c0fb24: mov rsi, r11
    rsi = v3323;

    // 0x140c0fb27: xor rsi, rdx
    rsi = v3933;

    // 0x140c0fb2e: mov rcx, rsi
    rcx = v3944;

    // 0x140c0fb35: mov rdi, rsi
    rdi = v3944;

    // 0x140c0fb46: and bl, r9b
    rbx = t1;

    // 0x140c0fb49: and bl, al
    rbx = t1;

    // 0x140c0fb4b: mov r9, rax
    r9 = v3804;

    // 0x140c0fb86: or rcx, rsi
    rcx = v4064;

    // 0x140c0fb89: mov rax, rcx
    rax = v4077;

    // 0x140c0fb93: mov bl, byte ptr [rbp - 0x20]
    rbx = t1;

    // 0x140c0fbab: mov rsi, rax
    rsi = v4084;

    // 0x140c0fbbb: or rax, r12
    rax = v3789;

    // 0x140c0fbbe: or rax, rsi
    rax = v4144;

    // 0x140c0fbcf: imul rcx, rax
    rcx = v4189;

    // 0x140c0fbe0: mov r10, qword ptr [rbp - 0xa0]
    r10 = v2673;

    // 0x140c0fbe7: mov rdi, qword ptr [r10 + 0xa8]
    rdi = v2315;

    // 0x140c0fc05: mov rcx, rbx
    rcx = v4211;

    // 0x140c0fc18: mov rcx, qword ptr [rbp - 0x88]
    rcx = v2834;

    // 0x140c0fc1f: imul rdx, rcx
    rdx = v4240;

    // 0x140c0fc2d: mov r8, qword ptr [rbp - 0x10]
    r8 = v2943;

    // 0x140c0fc31: mov rdx, r8
    rdx = v4281;

    // 0x140c0fc3e: mov rsi, qword ptr [r10 + 0xf8]
    rsi = v2053;

    // 0x140c0fc45: add rsi, rdx
    rsi = t2;

    // 0x140c0fc4f: imul rax, qword ptr [r10 + 0x120]
    rax = v2057;

    // 0x140c0fc61: imul r8, rcx
    r8 = v4340;

    // 0x140c0fc69: mov r10, rcx
    r10 = v4248;

    // 0x140c0fc6c: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v2923;

    // 0x140c0fc76: mov r8, rdi
    r8 = v4207;

    // 0x140c0fcc1: mov rdx, rbx
    rdx = v4211;

    // 0x140c0fcd4: mov rdi, r9
    rdi = v3998;

    // 0x140c0fcdd: imul rsi, rcx
    rsi = v4466;

    // 0x140c0fcff: mov rax, rbx
    rax = v4211;

    // 0x140c0fd12: imul rsi, r10
    rsi = v4548;

    // 0x140c0fd36: mov r9, qword ptr [rbp - 0xe0]
    r9 = v3013;

    // 0x140c0fd3d: imul rcx, r9
    rcx = v4587;

    // 0x140c0fd4e: mov r13, r15
    r13 = v2792;

    // 0x140c0fd6e: imul rdx, rdi
    rdx = v4641;

    // 0x140c0fd81: mov rsi, r11
    rsi = v3323;

    // 0x140c0fd87: mov rax, r11
    rax = v3323;

    // 0x140c0fd98: mov rdi, rdx
    rdi = v4715;

    // 0x140c0fda6: add rdi, r12
    rdi = v4728;

    // 0x140c0fdb0: mov rcx, r14
    rcx = v4740;

    // 0x140c0fdb7: add rcx, rdi
    rcx = v4732;

    // 0x140c0fdd4: mov r8, rcx
    r8 = v4753;

    // 0x140c0fdda: add r8, r8
    r8 = v4781;

    // 0x140c0fddd: add rcx, r10
    rcx = v4777;

    // 0x140c0fde0: mov r15, rcx
    r15 = v4796;

    // 0x140c0fde3: sub rcx, r8
    rcx = v4796;

    // 0x140c0fe13: mov r13, r11
    r13 = v3323;

    // 0x140c0fe3b: mov rsi, rbx
    rsi = v4770;

    // 0x140c0fe76: mov rax, qword ptr [rbp - 0xa0]
    rax = v2673;

    // 0x140c0fe7d: mov rdi, qword ptr [rax]
    rdi = v2710;

    // 0x140c0fe87: mov rdi, qword ptr [rax + 8]
    rdi = v2048;

    // 0x140c0fe8f: mov rdi, qword ptr [rax + 0x100]
    rdi = v2055;

    // 0x140c0feb6: mov rax, qword ptr [rax + 0x170]
    rax = v2049;

    // 0x140c0fece: mov rdi, qword ptr [rbp - 0x38]
    rdi = v2902;

    // 0x140c0feed: mov rax, qword ptr [rbp - 0xf0]
    rax = v2849;

    // 0x140c0fef7: mov rcx, rsi
    rcx = v5136;

    // 0x140c0ff14: mov r14, qword ptr [rbp - 0x48]
    r14 = v2792;

    // 0x140c0ff1e: imul rdx, r9
    rdx = v5176;

    // 0x140c0ff42: mov r8, rax
    r8 = v5235;

    // 0x140c0ff4f: mov rdx, r11
    rdx = v3323;

    // 0x140c0ff52: xor rdx, rax
    rdx = v5245;

    // 0x140c0ff59: mov rcx, rdx
    rcx = v5256;

    // 0x140c0ff60: mov r9, rdx
    r9 = v5256;

    // 0x140c0ff6a: imul rsi, qword ptr [rbp - 0xa8]
    rsi = v5217;

    // 0x140c0ff8d: mov rsi, r11
    rsi = v3323;

    // 0x140c0ff90: xor rsi, rdx
    rsi = v5319;

    // 0x140c0ff97: mov rcx, rsi
    rcx = v5330;

    // 0x140c0ff9e: mov r10, rsi
    r10 = v5330;

    // 0x140c0ffb2: mov rdi, r11
    rdi = v3323;

    // 0x140c0ffb5: xor rdi, rax
    rdi = v5359;

    // 0x140c0ffbc: mov rcx, rdi
    rcx = v5370;

    // 0x140c0ffc3: mov r8, rdi
    r8 = v5370;

    // 0x140c0fff5: mov rsi, r11
    rsi = v3323;

    // 0x140c0fff8: xor rsi, rax
    rsi = v5437;

    // 0x140c0ffff: mov rcx, rsi
    rcx = v5448;

    // 0x140c10006: mov rdi, rsi
    rdi = v5448;

    // 0x140c10027: mov rcx, r10
    rcx = v5406;

    // 0x140c10046: mov rax, qword ptr [rbp - 0xb0]
    rax = v4390;

    // 0x140c1004d: mov rcx, qword ptr [rbp - 0x10]
    rcx = v4348;

    // 0x140c10063: mov rdx, r11
    rdx = v3323;

    // 0x140c10066: xor rdx, rax
    rdx = v5573;

    // 0x140c1006d: mov rcx, rdx
    rcx = v5584;

    // 0x140c10074: mov rsi, rdx
    rsi = v5584;

    // 0x140c10088: mov rdi, qword ptr [rbp - 0x78]
    rdi = v4262;

    // 0x140c100bb: mov r12, qword ptr [rbp - 0x98]
    r12 = v3009;

    // 0x140c100c2: mov rdx, r12
    rdx = v5665;

    // 0x140c100cc: mov rcx, rdx
    rcx = v5676;

    // 0x140c100d3: mov rsi, rdx
    rsi = v5676;

    // 0x140c100f6: mov rdx, qword ptr [rbp - 0x88]
    rdx = v2834;

    // 0x140c1010c: sub rcx, r10
    rcx = v5767;

    // 0x140c10116: imul rcx, rax
    rcx = v5769;

    // 0x140c1011a: add rcx, r10
    rcx = v5790;

    // 0x140c1011d: mov rax, rsi
    rax = v5734;

    // 0x140c10146: add rsi, rcx
    rsi = v5794;

    // 0x140c1015a: mov rdx, r11
    rdx = v3323;

    // 0x140c1015d: xor rdx, rax
    rdx = v5870;

    // 0x140c10164: mov rcx, rdx
    rcx = v5892;

    // 0x140c1016b: mov rdi, rdx
    rdi = v5892;

    // 0x140c10191: mov rax, qword ptr [rbp - 0x20]
    rax = v4129;

    // 0x140c10195: imul rdx, rax
    rdx = v5952;

    // 0x140c101a9: xor r11, rax
    r11 = v5982;

    // 0x140c101b0: mov rcx, r11
    rcx = v5991;

    // 0x140c101b7: mov r9, r11
    r9 = v5991;

    // 0x140c101dd: mov r13, qword ptr [rbp - 0x50]
    r13 = v3782;

    // 0x140c101e5: lea rax, [rdx + rcx]
    rax = v5962;

    // 0x140c101ec: mov rdi, r9
    rdi = v6041;

    // 0x140c101f5: sub rdi, rcx
    rdi = v6085;

    // 0x140c10205: imul rcx, qword ptr [rbp - 0xb8]
    rcx = v6103;

    // 0x140c10239: add rcx, rdx
    rcx = v6151;

    // 0x140c10268: mov r8, r12
    r8 = v5665;

    // 0x140c1026f: mov rsi, r12
    rsi = v5665;

    // 0x140c102af: mov r11, r12
    r11 = v5665;

    // 0x140c102b6: mov r14, r12
    r14 = v5665;

    // 0x140c10306: mov rdi, qword ptr [rbp - 0x58]
    rdi = v4508;

    // 0x140c1030a: mov r9, qword ptr [rbp - 0x28]
    r9 = v5055;

    // 0x140c10338: mov rdx, qword ptr [rbp - 0x38]
    rdx = v5840;

    // 0x140c1033c: or rdx, qword ptr [rbp - 0x40]
    rdx = v5777;

    // 0x140c10344: mov rdi, qword ptr [rbp - 0x18]
    rdi = v5042;

    // 0x140c10348: sub rdi, r8
    rdi = t3;

    // 0x140c1034b: mov rax, rdi
    rax = v6587;

    // 0x140c1034e: imul rax, rdx
    rax = v6595;

    // 0x140c10352: lea rcx, [rax + r8]
    rcx = t4;

    // 0x140c1035d: mov rdx, r9
    rdx = v6491;

    // 0x140c10360: sub rdx, rcx
    rdx = t5;

    // 0x140c10363: imul rdx, qword ptr [rbp - 0x20]
    rdx = v6616;

    // 0x140c1036c: add rax, rdx
    rax = t6;

    // 0x140c1036f: sub rdi, rax
    rdi = t7;

    // 0x140c1037a: lea r9, [rcx + rdx]
    r9 = t8;

    // 0x140c1037e: add r9, rdi
    r9 = v6670;

    // 0x140c10386: mov rcx, r12
    rcx = v5665;

    // 0x140c103ab: mov r13, r12
    r13 = v5665;

    // 0x140c103ba: mov rdx, r12
    rdx = v5665;

    // 0x140c104ba: sub r10, qword ptr [rbp - 0xf8]
    r10 = t9;

    // 0x140c104c5: add r10, r15
    r10 = v7175;

    // 0x140c104c8: sub r10, qword ptr [rbp - 0x28]
    r10 = t10;

    // 0x140c104cc: sub r10, rdi
    r10 = v7198;

    // 0x140c104cf: mov rax, qword ptr [rbp - 0x18]
    rax = v6647;

    // 0x140c104d3: sub rax, rdi
    rax = v7214;

    // 0x140c104d6: imul r10, qword ptr [rbp - 0xb8]
    r10 = v7206;

    // 0x140c104de: add r9, r10
    r9 = t11;

    // 0x140c104e1: sub rax, r10
    rax = t12;

    // 0x140c104e9: add rax, r9
    rax = v7228;

    // 0x140c104f0: mov rsi, qword ptr [rbp - 0x10]
    rsi = v6567;

    // 0x140c104f4: mov rbx, rsi
    rbx = v7267;

    // 0x140c104f7: mov r9, qword ptr [rbp - 0x50]
    r9 = v3782;

    // 0x140c104fb: or rbx, r9
    rbx = v7269;

    // 0x140c10505: mov rax, qword ptr [rbp - 0x98]
    rax = v3009;

    // 0x140c1050f: imul rax, rbx
    rax = v7289;

    // 0x140c10524: imul rax, qword ptr [rbp - 0x80]
    rax = v7320;

    // 0x140c10536: imul rcx, qword ptr [rbp - 0x138]
    rcx = v4375;

    // 0x140c1054c: mov r14, qword ptr [rbp - 0x48]
    r14 = v2792;

    // 0x140c1055d: mov rax, qword ptr [rbp - 0x110]
    rax = v3323;

    // 0x140c10579: imul r10, rsi
    r10 = v7380;

    // 0x140c10580: mov rsi, r8
    rsi = v7386;

    // 0x140c10586: mov rdi, qword ptr [rbp - 0x120]
    rdi = v5136;

    // 0x140c1058d: add rdi, rsi
    rdi = v7404;

    // 0x140c10590: add rdx, rsi
    rdx = v7396;

    // 0x140c10596: mov rax, rdi
    rax = v7406;

    // 0x140c10599: imul rax, qword ptr [rbp - 0x20]
    rax = v7430;

    // 0x140c105a8: sub r8, rdx
    r8 = v7448;

    // 0x140c105ab: imul r8, qword ptr [rbp - 0x168]
    r8 = v7456;

    // 0x140c105b9: add r10, rdx
    r10 = v7476;

    // 0x140c105cc: imul rbx, qword ptr [rbp - 0x160]
    rbx = v4306;

    // 0x140c105d9: add rbx, qword ptr [rbp - 0xb0]
    rbx = t13;

    // 0x140c105e5: mov rsi, qword ptr [rbp - 0x128]
    rsi = v5081;

    // 0x140c105ec: sub rsi, r11
    rsi = v7526;

    // 0x140c105f4: mov rdi, qword ptr [rbp - 0x90]
    rdi = v5068;

    // 0x140c105fb: sbb rdi, r10
    rdi = v7538;

    // 0x140c10607: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v3013;

    // 0x140c10628: mov r9, qword ptr [rbp - 0x88]
    r9 = v2834;

    // 0x140c10632: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v2979;

    // 0x140c10661: mov r9, r14
    r9 = v7353;

    // 0x140c1066c: mov rax, rcx
    rax = v7674;

    // 0x140c10672: mov r14, rax
    r14 = v7683;

    // 0x140c10679: add rdi, rdx
    rdi = v7684;

    // 0x140c1067c: add r14, r11
    r14 = v7524;

    // 0x140c10693: mov rcx, qword ptr [rbp - 0x158]
    rcx = v4669;

    // 0x140c1069a: mov rdx, qword ptr [rbp - 0x130]
    rdx = v5289;

    // 0x140c106a5: mov r11, qword ptr [rbp - 0x140]
    r11 = v5094;

    // 0x140c106ac: sub r11, qword ptr [rbp - 0x170]
    r11 = t14;

    // 0x140c106bd: add r11, rax
    r11 = t15;

    // 0x140c106c0: mov rdx, qword ptr [rbp - 0x10]
    rdx = v6567;

    // 0x140c106c4: imul rdx, r11
    rdx = v7758;

    // 0x140c106d5: mov rax, qword ptr [rbp - 0xe8]
    rax = v2923;

    // 0x140c106dc: add rax, rdx
    rax = t16;

    // 0x140c106df: sub rcx, rax
    rcx = t17;

    // 0x140c106ec: add rdi, rcx
    rdi = t18;

    // 0x140c106ef: imul rdi, qword ptr [rbp - 0x20]
    rdi = v7801;

    // 0x140c106f4: sub r11, rdx
    r11 = t19;

    // 0x140c106f7: sub r11, rdi
    r11 = t20;

    // 0x140c10715: mov r8, r11
    r8 = v7821;

    // 0x140c1071d: mov rax, r9
    rax = v7658;

    // 0x140c10728: mov rcx, qword ptr [rbp - 0x98]
    rcx = v3009;

    // 0x140c1072f: mov r10, rcx
    r10 = v7897;

    // 0x140c10740: mov rsi, qword ptr [rbp - 0x108]
    rsi = v6771;

    // 0x140c10751: mov r9, rsi
    r9 = v7934;

    // 0x140c1077b: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v2673;

    // 0x140c10782: mov r13, qword ptr [rbp - 0x118]
    r13 = v6163;

    // 0x140c1078c: mov rax, qword ptr [rbp - 0x18]
    rax = v7248;

    // 0x140c10794: mov rax, qword ptr [rbp - 0x28]
    rax = v7301;

    // 0x140c1079c: mov rax, qword ptr [rbp - 0x80]
    rax = v7336;

    // 0x140c107b5: mov rsi, qword ptr [rbp - 0x178]
    rsi = v4325;

    // 0x140c107ca: mov rax, qword ptr [rbp - 0x90]
    rax = v7710;

    // 0x140c107d8: mov rbx, rcx
    rbx = v8007;

    // 0x140c107fe: mov rcx, qword ptr [rbp - 0x48]
    rcx = v7878;

    // 0x140c10805: mov rcx, qword ptr [rbp - 0x180]
    rcx = v4285;

    // 0x140c1080c: sub rcx, rdi
    rcx = t21;

    // 0x140c1080f: sub rcx, rdx
    rcx = t22;

    // 0x140c10812: add rcx, r12
    rcx = t23;

    // 0x140c10815: add rdx, qword ptr [rbp - 0xb0]
    rdx = t24;

    // 0x140c1081c: add rdx, rdi
    rdx = t25;

    // 0x140c1081f: sub rcx, r8
    rcx = v8196;

    // 0x140c10822: sub r11, r8
    r11 = v7821;

    // 0x140c10825: add rdx, r8
    rdx = v8212;

    // 0x140c10828: mov r9, qword ptr [rbp - 0xb8]
    r9 = v4064;

    // 0x140c1082f: imul rcx, r9
    rcx = v8220;

    // 0x140c10833: sub r11, rcx
    r11 = t26;

    // 0x140c10836: add rdx, rcx
    rdx = t27;

    // 0x140c10839: mov r10, qword ptr [rbp - 0x30]
    r10 = v4046;

    // 0x140c10841: add rdx, r11
    rdx = v8258;

    // 0x140c10855: mov rcx, qword ptr [rbp - 0x148]
    rcx = v5506;

    // 0x140c1085f: imul rax, qword ptr [rbp - 0x40]
    rax = v8295;

    // 0x140c10867: mov rdx, qword ptr [rbp - 0x70]
    rdx = v5734;

    // 0x140c10880: mov rdx, qword ptr [rbp - 0x68]
    rdx = v5932;

    // 0x140c10887: sub rdx, rcx
    rdx = v8341;

    // 0x140c1088a: mov rsi, rdx
    rsi = v8349;

    // 0x140c1089a: mov r11, qword ptr [rbp - 0x50]
    r11 = v3782;

    // 0x140c108a2: mov rsi, qword ptr [rbp - 0x60]
    rsi = v6041;

    // 0x140c108a9: sub rsi, rcx
    rsi = v8377;

    // 0x140c108ac: sub rsi, rdx
    rsi = v8385;

    // 0x140c108af: mov r8, rsi
    r8 = v8393;

    // 0x140c108c6: add rax, rcx
    rax = v8413;

    // 0x140c108c9: add rax, rdx
    rax = v8421;

    // 0x140c108dd: add rcx, rsi
    rcx = v8439;

    // 0x140c108f1: mov rcx, qword ptr [rbp - 0x78]
    rcx = v5705;

    // 0x140c10911: add rcx, rdx
    rcx = v8484;

    // 0x140c10914: imul rcx, qword ptr [rbp - 0x10]
    rcx = v8486;

    // 0x140c10929: imul rsi, qword ptr [rbp - 0x20]
    rsi = v8508;

    // 0x140c10942: sub rdx, rdi
    rdx = v8520;

    // 0x140c10952: imul r8, r9
    r8 = v8552;

    // 0x140c1096a: add rax, qword ptr [rbp - 0xf0]
    rax = v2849;

    // 0x140c10977: add rax, rdi
    rax = v8602;

    // 0x140c1097d: add rax, r9
    rax = v8618;

    // 0x140c10990: mov r12, rbx
    r12 = v8120;

    // 0x140c1099a: pop rbp
    rbp = v2057;

    // 0x140440510: mov rsp, r12
    rsp = v8652;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v8022;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v2050;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v8035;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v2054;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v2058;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v2051;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7502;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v7516;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v8083;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v8272;

    // 0x14038d2f8: pop rax
    rax = v8712;

    // 0x14038d313: pop rax
    rax = v8980;

    // 0x14038d3d5: pop rbx
    rbx = v8730;

    // 0x14038d3d6: pop rax
    rax = v9027;

    // 0x141f44a01: mov rax, qword ptr [r12 + 0xb8]
    rax = v9089;

    // 0x14038efbe: mov rbx, qword ptr [r12 + 0x198]
    rbx = v9405;

    // 0x14038efcd: mov rsp, r12
    rsp = v9372;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    zmm0 = t28;
    zmm0 = t29;
    zmm0 = t30;
    zmm0 = t31;
    zmm0 = t32;
    zmm0 = t33;
    zmm0 = t34;
    zmm0 = t35;
    zmm0 = t36;
    zmm0 = t37;

    // 0x14038f004: mov r12, rsp
    r12 = v9445;

    // 0x140063504: mov rcx, qword ptr [r12 + 0x80]
    rcx = v8700;

    // 0x14006351c: mov rsi, qword ptr [r12 + 0x150]
    rsi = v8732;

    // 0x140063524: mov rdi, qword ptr [r12 + 0x168]
    rdi = v8736;

    // 0x14006352c: shl rdi, 0x2a
    rdi = t38;

    // 0x140063530: or rdi, qword ptr [r12]
    rdi = t39;

    // 0x140063577: xor r9, rdi
    r9 = t40;

    // 0x140394d5d: mov rsp, r12
    rsp = v10420;

    // 0x14038d3e8: mov r8, qword ptr [rsp + 0x30]
    r8 = v10555;

    // 0x14038d3f8: mov r14, qword ptr [rsp + 0x50]
    r14 = v8692;

    // 0x14038d40d: mov rsi, qword ptr [rsp + 0x88]
    rsi = v10509;

    // 0x14038d437: mov r9, qword ptr [rsp + 0xe8]
    r9 = v10511;

    // 0x14038d43f: mov rax, qword ptr [rsp + 0xf0]
    rax = v10595;

    // 0x14038d447: mov r13, qword ptr [rsp + 0xf8]
    r13 = v8714;

    // 0x14038d44f: mov r15, qword ptr [rsp + 0x100]
    r15 = v8716;

    // 0x14038d468: mov rbp, qword ptr [rsp + 0x120]
    rbp = v8722;

    // 0x14038d489: mov rbx, qword ptr [rsp + 0x150]
    rbx = v9102;

    // 0x14038d491: mov rdi, qword ptr [rsp + 0x158]
    rdi = v10485;

    // 0x14038d4a1: mov rdx, qword ptr [rsp + 0x170]
    rdx = v10509;

    // 0x14038d2f8: pop rax
    rax = v10691;

    // 0x14038d313: pop rax
    rax = v10959;

    // 0x14038d3d5: pop rbx
    rbx = v10709;

    // 0x14038d3d6: pop rax
    rax = v11006;

    // 0x1400df799: mov rax, qword ptr [r12 + 0xb8]
    rax = v11068;

    // 0x14038efbe: mov rbx, qword ptr [r12 + 0x198]
    rbx = v11384;

    // 0x14038efcd: mov rsp, r12
    rsp = v11351;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    zmm0 = t41;
    zmm0 = t42;
    zmm0 = t43;
    zmm0 = t44;
    zmm0 = t45;

    // 0x14038f004: mov r12, rsp
    r12 = v11424;

    // 0x1417c318e: mov rdx, qword ptr [r12 + 0x28]
    rdx = v10665;

    // 0x1417c3198: mov rdi, qword ptr [r12 + 0x48]
    rdi = v10671;

    // 0x1417c31bd: mov r10, qword ptr [r12 + 0xf0]
    r10 = v10693;

    // 0x1417c31c5: mov r11, qword ptr [r12 + 0xf8]
    r11 = v10695;

    // 0x1417c31cd: mov r14, qword ptr [r12 + 0x118]
    r14 = v10701;

    // 0x1417c31d5: mov r15, qword ptr [r12 + 0x148]
    r15 = v11081;

    // 0x1417c3243: xor rdi, rdx
    rdi = t46;

    // 0x1417c3275: pop rbp
    rbp = v10701;

    // 0x14044baf9: mov rsp, r12
    rsp = v12394;

    // 0x14038d3d8: mov rcx, qword ptr [rsp + 8]
    rcx = v12595;

    // 0x14038d3dd: movups xmm2, xmmword ptr [rsp + 0x10]
    zmm2 = 0x0;

    // 0x14038d3e2: movups xmm12, xmmword ptr [rsp + 0x20]
    zmm12 = 0x0;

    // 0x14038d3e8: mov r8, qword ptr [rsp + 0x30]
    r8 = v10665;

    // 0x14038d3ed: movups xmm9, xmmword ptr [rsp + 0x38]
    zmm9 = 0x0;

    // 0x14038d3f3: mov r12, qword ptr [rsp + 0x48]
    r12 = 0x600000000400;

    // 0x14038d3f8: mov r14, qword ptr [rsp + 0x50]
    r14 = v10671;

    // 0x14038d3fd: movups xmm3, xmmword ptr [rsp + 0x58]
    zmm3 = 0x0;

    // 0x14038d402: movups xmm8, xmmword ptr [rsp + 0x68]
    zmm8 = 0x0;

    // 0x14038d408: movups xmm5, xmmword ptr [rsp + 0x78]
    zmm5 = 0x0;

    // 0x14038d40d: mov rsi, qword ptr [rsp + 0x88]
    rsi = v12427;

    // 0x14038d415: movups xmm15, xmmword ptr [rsp + 0x98]
    zmm15 = 0x0;

    // 0x14038d41e: movups xmm7, xmmword ptr [rsp + 0xb0]
    zmm7 = 0x0;

    // 0x14038d426: movups xmm14, xmmword ptr [rsp + 0xc8]
    zmm14 = 0x0;

    // 0x14038d42f: movups xmm6, xmmword ptr [rsp + 0xd8]
    zmm6 = 0x0;

    // 0x14038d43f: mov rax, qword ptr [rsp + 0xf0]
    rax = v12556;

    // 0x14038d447: mov r13, qword ptr [rsp + 0xf8]
    r13 = v10693;

    // 0x14038d44f: mov r15, qword ptr [rsp + 0x100]
    r15 = v10695;

    // 0x14038d457: mov r11, qword ptr [rsp + 0x108]
    r11 = 0x0;

    // 0x14038d45f: movups xmm11, xmmword ptr [rsp + 0x110]
    zmm11 = 0x0;

    // 0x14038d468: mov rbp, qword ptr [rsp + 0x120]
    rbp = v12425;

    // 0x14038d470: mov r10, qword ptr [rsp + 0x128]
    r10 = 0x0;

    // 0x14038d478: movups xmm4, xmmword ptr [rsp + 0x130]
    zmm4 = 0x0;

    // 0x14038d480: movups xmm10, xmmword ptr [rsp + 0x140]
    zmm10 = 0x0;

    // 0x14038d489: mov rbx, qword ptr [rsp + 0x150]
    rbx = v11081;

    // 0x14038d499: movups xmm0, xmmword ptr [rsp + 0x160]
    zmm0 = 0x0;

    // 0x14038d4a9: movups xmm1, xmmword ptr [rsp + 0x178]
    zmm1 = 0x0;

    // 0x14038d4b1: movups xmm13, xmmword ptr [rsp + 0x188]
    zmm13 = 0x0;

    // 0x1401b0885: mov rsi, rdx
    rsi = v12739;

    // 0x1401b0888: mov rdi, rcx
    rdi = v12683;

    // 0x1401b0895: mov rdx, rcx
    rdx = v12683;

    // 0x1401b0898: imul rdx, rax
    rdx = t47;

    // 0x1401b089c: mov rbx, rdx
    rbx = v12813;

    // 0x1401b089f: shr rbx, 0x20
    rbx = t48;

    // 0x1401b08a3: mov rcx, rdx
    rcx = v12813;

    // 0x1401b08a6: shr rcx, 0x3c
    rcx = t49;

    // 0x1401b08aa: shr rbx, cl
    rbx = t50;

    // 0x1401b08ad: xor rbx, rdx
    rbx = t51;

    // 0x1401b08b0: imul rbx, rax
    rbx = t52;

    // 0x1401b08b4: xor rbx, rdi
    rbx = t53;

    // 0x1401b08c1: imul rax, rbx
    rax = t54;

    // 0x1401b08cf: xor rcx, rdi
    rcx = t55;

    // 0x1401b08d2: xor rcx, rax
    rcx = t56;

    // 0x1401b08df: imul rax, rbx
    rax = t57;

    // 0x1401b08ed: xor r8, rax
    r8 = t58;

    // 0x1401b08fa: imul rax, rbx
    rax = t59;

    // 0x1401b0905: sub r9, rax
    r9 = t60;

    // 0x1401b0908: xor edx, edx
    rdx = 0x0;

    // 0x1401b090a: call r9
    rsp = 0x7fff001fee88;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t61;
    *(uint8_t*)0x7fff001fee4e = t62;
    *(uint8_t*)0x7fff001fee4d = t63;
    *(uint8_t*)0x7fff001fee4c = t64;
    *(uint8_t*)0x7fff001fee4b = t65;
    *(uint8_t*)0x7fff001fee4a = t66;
    *(uint8_t*)0x7fff001fee49 = t67;
    *(uint64_t*)0x7fff001fee48 = v2048;

    // 0x14038d073: mov qword ptr [rsp + 0x38], r8
    *(uint8_t*)0x7fff001fee77 = t68;
    *(uint8_t*)0x7fff001fee76 = t69;
    *(uint8_t*)0x7fff001fee75 = t70;
    *(uint8_t*)0x7fff001fee74 = t71;
    *(uint8_t*)0x7fff001fee73 = t72;
    *(uint8_t*)0x7fff001fee72 = t73;
    *(uint8_t*)0x7fff001fee71 = t74;
    *(uint64_t*)0x7fff001fee70 = v2050;

    // 0x14038d078: movups xmmword ptr [rsp + 0x40], xmm9
    *(uint128_t*)0x7fff001fee78 = 0x0;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t75;
    *(uint8_t*)0x7fff001fee96 = t76;
    *(uint8_t*)0x7fff001fee95 = t77;
    *(uint8_t*)0x7fff001fee94 = t78;
    *(uint8_t*)0x7fff001fee93 = t79;
    *(uint8_t*)0x7fff001fee92 = t80;
    *(uint8_t*)0x7fff001fee91 = t81;
    *(uint64_t*)0x7fff001fee90 = v2054;

    // 0x14038d093: movups xmmword ptr [rsp + 0x80], xmm5
    *(uint128_t*)0x7fff001feeb8 = 0x0;

    // 0x14038d09b: mov qword ptr [rsp + 0x90], rsi
    *(uint8_t*)0x7fff001feecf = t82;
    *(uint8_t*)0x7fff001feece = t83;
    *(uint8_t*)0x7fff001feecd = t84;
    *(uint8_t*)0x7fff001feecc = t85;
    *(uint8_t*)0x7fff001feecb = t86;
    *(uint8_t*)0x7fff001feeca = t87;
    *(uint8_t*)0x7fff001feec9 = t88;
    *(uint64_t*)0x7fff001feec8 = v2058;

    // 0x14038d0a6: mov qword ptr [rsp + 0xa0], rax
    *(uint64_t*)0x7fff001feed0 = v2267;

    // 0x14038d0af: movups xmmword ptr [rsp + 0xa0], xmm15
    *(uint128_t*)0x7fff001feed8 = 0x0;

    // 0x14038d0b8: push rax
    *(uint64_t*)0x7fff001fee30 = v2281;

    // 0x14038d0c1: mov qword ptr [rsp + 0xb8], rax
    *(uint64_t*)0x7fff001feee8 = v2315;

    // 0x14038d171: push rax
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t89;
    *(uint8_t*)0x7fff001fee26 = t90;
    *(uint8_t*)0x7fff001fee25 = t91;
    *(uint8_t*)0x7fff001fee24 = t92;
    *(uint8_t*)0x7fff001fee23 = t93;
    *(uint8_t*)0x7fff001fee22 = t94;
    *(uint8_t*)0x7fff001fee21 = t95;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x14038d183: mov qword ptr [rsp + 0xe0], rbx
    *(uint64_t*)0x7fff001fef00 = v2390;

    // 0x14038d0e0: movups xmmword ptr [rsp + 0xe0], xmm6
    *(uint128_t*)0x7fff001fef18 = 0x0;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t96;
    *(uint8_t*)0x7fff001fef2e = t97;
    *(uint8_t*)0x7fff001fef2d = t98;
    *(uint8_t*)0x7fff001fef2c = t99;
    *(uint8_t*)0x7fff001fef2b = t100;
    *(uint8_t*)0x7fff001fef2a = t101;
    *(uint8_t*)0x7fff001fef29 = t102;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t103;
    *(uint8_t*)0x7fff001fef3e = t104;
    *(uint8_t*)0x7fff001fef3d = t105;
    *(uint8_t*)0x7fff001fef3c = t106;
    *(uint8_t*)0x7fff001fef3b = t107;
    *(uint8_t*)0x7fff001fef3a = t108;
    *(uint8_t*)0x7fff001fef39 = t109;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t110;
    *(uint8_t*)0x7fff001fef46 = t111;
    *(uint8_t*)0x7fff001fef45 = t112;
    *(uint8_t*)0x7fff001fef44 = t113;
    *(uint8_t*)0x7fff001fef43 = t114;
    *(uint8_t*)0x7fff001fef42 = t115;
    *(uint8_t*)0x7fff001fef41 = t116;
    *(uint64_t*)0x7fff001fef40 = v2055;

    // 0x14038d119: mov qword ptr [rsp + 0x128], rbp
    *(uint8_t*)0x7fff001fef67 = t117;
    *(uint8_t*)0x7fff001fef66 = t118;
    *(uint8_t*)0x7fff001fef65 = t119;
    *(uint8_t*)0x7fff001fef64 = t120;
    *(uint8_t*)0x7fff001fef63 = t121;
    *(uint8_t*)0x7fff001fef62 = t122;
    *(uint8_t*)0x7fff001fef61 = t123;
    *(uint64_t*)0x7fff001fef60 = v2057;

    // 0x14038d131: movups xmmword ptr [rsp + 0x148], xmm10
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t124;
    *(uint8_t*)0x7fff001fef96 = t125;
    *(uint8_t*)0x7fff001fef95 = t126;
    *(uint8_t*)0x7fff001fef94 = t127;
    *(uint8_t*)0x7fff001fef93 = t128;
    *(uint8_t*)0x7fff001fef92 = t129;
    *(uint8_t*)0x7fff001fef91 = t130;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t131;
    *(uint8_t*)0x7fff001fef9e = t132;
    *(uint8_t*)0x7fff001fef9d = t133;
    *(uint8_t*)0x7fff001fef9c = t134;
    *(uint8_t*)0x7fff001fef9b = t135;
    *(uint8_t*)0x7fff001fef9a = t136;
    *(uint8_t*)0x7fff001fef99 = t137;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t138;
    *(uint8_t*)0x7fff001fefb6 = t139;
    *(uint8_t*)0x7fff001fefb5 = t140;
    *(uint8_t*)0x7fff001fefb4 = t141;
    *(uint8_t*)0x7fff001fefb3 = t142;
    *(uint8_t*)0x7fff001fefb2 = t143;
    *(uint8_t*)0x7fff001fefb1 = t144;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14038d162: movups xmmword ptr [rsp + 0x190], xmm13
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x14048eebf: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1400164ec: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1400164fd: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x140c0f743: push rbp
    *(uint8_t*)0x7fff001fee37 = t117;
    *(uint8_t*)0x7fff001fee36 = t118;
    *(uint8_t*)0x7fff001fee35 = t119;
    *(uint8_t*)0x7fff001fee34 = t120;
    *(uint8_t*)0x7fff001fee33 = t121;
    *(uint8_t*)0x7fff001fee32 = t122;
    *(uint8_t*)0x7fff001fee31 = t123;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140c0f76d: cmp r15, rax
    *(bytes<0>*)<sym> = 0xbbef5501d831c659;

    // 0x140c0f780: cmp r15, rax
    *(bytes<0>*)<sym> = 0xbbef5501d831c65a;

    // 0x140c0f789: mov qword ptr [rbp - 0x88], rdx
    *(uint64_t*)0x7fff001feda8 = v2834;

    // 0x140c0f798: mov qword ptr [rbp - 0xf0], rsi
    *(uint64_t*)0x7fff001fed40 = v2849;

    // 0x140c0f7c3: mov qword ptr [rbp - 0x38], r8
    *(uint64_t*)0x7fff001fedf8 = v2902;

    // 0x140c0f7d4: mov qword ptr [rbp - 0xe8], rcx
    *(uint64_t*)0x7fff001fed48 = v2923;

    // 0x140c0f7e8: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v2943;

    // 0x140c0f7f8: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x433d72ea0c55c86;

    // 0x140c0f7fe: mov qword ptr [rbp - 0xa8], rax
    *(uint64_t*)0x7fff001fed88 = v2979;

    // 0x140c0f811: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x98982864d0b3baa0;

    // 0x140c0f887: mov qword ptr [rbp - 0x98], rax
    *(uint64_t*)0x7fff001fed98 = v3009;

    // 0x140c0f8d6: mov qword ptr [rbp - 0x40], r11
    *(uint64_t*)0x7fff001fedf0 = v3102;

    // 0x140c0f8f0: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v3264;

    // 0x140c0f916: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v3301;

    // 0x140c0f981: mov qword ptr [rbp - 0xe0], r14
    *(uint64_t*)0x7fff001fed50 = v3013;

    // 0x140c0f99a: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x2009b84f90cd8ea;

    // 0x140c0f9a3: mov dword ptr [rbp - 0xd0], edx
    *(uint32_t*)0x7fff001fed60 = 0x0;

    // 0x140c0f9d8: mov qword ptr [rbp - 0x68], r8
    *(uint64_t*)0x7fff001fedc8 = v3372;

    // 0x140c0f9e6: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x285b7e50ae8d1f22;

    // 0x140c0fa32: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfbd3e3d74a19c1a2;

    // 0x140c0fa38: mov dword ptr [rbp - 0xcc], eax
    *(uint32_t*)0x7fff001fed64 = 0x0;

    // 0x140c0fa6d: mov qword ptr [rbp - 0xa0], r12
    *(uint64_t*)0x7fff001fed90 = v2673;

    // 0x140c0faa5: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v3782;

    // 0x140c0fac3: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0x9e5741f061dab9de;

    // 0x140c0fafb: mov qword ptr [rbp - 0x60], r8
    *(uint64_t*)0x7fff001fedd0 = v3776;

    // 0x140c0fb0b: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x2c8f7ac850ad5f7e;

    // 0x140c0fb14: mov dword ptr [rbp - 0xc8], edx
    *(uint32_t*)0x7fff001fed68 = 0x0;

    // 0x140c0fb5d: cmp rdi, rdx
    *(bytes<0>*)<sym> = 0xd530d634b7f40c5d;

    // 0x140c0fb63: mov dword ptr [rbp - 0xc4], eax
    *(uint32_t*)0x7fff001fed6c = 0x0;

    // 0x140c0fb77: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v4046;

    // 0x140c0fb7f: mov qword ptr [rbp - 0xb8], rsi
    *(uint64_t*)0x7fff001fed78 = v4064;

    // 0x140c0fb8c: mov qword ptr [rbp - 0x168], rcx
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v4077;

    // 0x140c0fba7: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v4129;

    // 0x140c0fbb1: mov qword ptr [rbp - 0x150], rsi
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v4144;

    // 0x140c0fbc1: mov qword ptr [rbp - 0x80], rax
    *(uint64_t*)0x7fff001fedb0 = v4171;

    // 0x140c0fc29: mov qword ptr [rbp - 0x78], rsi
    *(uint64_t*)0x7fff001fedb8 = v4262;

    // 0x140c0fc37: mov qword ptr [rbp - 0x180], rdx
    *(uint8_t*)0x7fff001fecb7 = 0xbc;
    *(uint8_t*)0x7fff001fecb6 = 0xf4;
    *(uint8_t*)0x7fff001fecb5 = 0xf9;
    *(uint8_t*)0x7fff001fecb4 = 0xbb;
    *(uint8_t*)0x7fff001fecb3 = 0xa6;
    *(uint8_t*)0x7fff001fecb2 = 0xc2;
    *(uint8_t*)0x7fff001fecb1 = 0xdd;
    *(uint64_t*)0x7fff001fecb0 = v4285;

    // 0x140c0fc48: mov qword ptr [rbp - 0x160], rsi
    *(uint8_t*)0x7fff001fecd7 = t145;
    *(uint8_t*)0x7fff001fecd6 = t146;
    *(uint8_t*)0x7fff001fecd5 = t147;
    *(uint8_t*)0x7fff001fecd4 = t148;
    *(uint8_t*)0x7fff001fecd3 = t149;
    *(uint8_t*)0x7fff001fecd2 = t150;
    *(uint8_t*)0x7fff001fecd1 = t151;
    *(uint64_t*)0x7fff001fecd0 = v4306;

    // 0x140c0fc57: mov qword ptr [rbp - 0x178], rax
    *(uint8_t*)0x7fff001fecbf = t152;
    *(uint8_t*)0x7fff001fecbe = t153;
    *(uint8_t*)0x7fff001fecbd = t154;
    *(uint8_t*)0x7fff001fecbc = t155;
    *(uint8_t*)0x7fff001fecbb = t156;
    *(uint8_t*)0x7fff001fecba = t157;
    *(uint8_t*)0x7fff001fecb9 = t158;
    *(uint64_t*)0x7fff001fecb8 = v4325;

    // 0x140c0fc65: mov qword ptr [rbp - 0x10], r8
    *(uint64_t*)0x7fff001fee20 = v4348;

    // 0x140c0fc79: mov qword ptr [rbp - 0x170], rcx
    *(uint8_t*)0x7fff001fecc7 = 0x2;
    *(uint8_t*)0x7fff001fecc6 = 0xe9;
    *(uint8_t*)0x7fff001fecc5 = 0xe;
    *(uint8_t*)0x7fff001fecc4 = 0x9e;
    *(uint8_t*)0x7fff001fecc3 = 0x72;
    *(uint8_t*)0x7fff001fecc2 = 0xfc;
    *(uint8_t*)0x7fff001fecc1 = 0x45;
    *(uint64_t*)0x7fff001fecc0 = v4367;

    // 0x140c0fc8d: mov qword ptr [rbp - 0xb0], rax
    *(uint64_t*)0x7fff001fed80 = v4390;

    // 0x140c0fca1: mov dword ptr [rbp - 0x70], eax
    *(uint32_t*)0x7fff001fedc0 = 0x46acedd5;

    // 0x140c0fcbb: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x98982864d0b3ba9f;

    // 0x140c0fce4: mov qword ptr [rbp - 0x138], r8
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x7f;
    *(uint8_t*)0x7fff001fecfc = 0xff;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x1f;
    *(uint8_t*)0x7fff001fecf9 = 0xf0;
    *(uint64_t*)0x7fff001fecf8 = v4375;

    // 0x140c0fcee: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v4508;

    // 0x140c0fd51: mov qword ptr [rbp - 0x48], r15
    *(uint64_t*)0x7fff001fede8 = v2792;

    // 0x140c0fd75: mov qword ptr [rbp - 0x158], rsi
    *(uint8_t*)0x7fff001fecdf = 0x79;
    *(uint8_t*)0x7fff001fecde = 0xa4;
    *(uint8_t*)0x7fff001fecdd = 0xae;
    *(uint8_t*)0x7fff001fecdc = 0xd4;
    *(uint8_t*)0x7fff001fecdb = 0xfe;
    *(uint8_t*)0x7fff001fecda = 0x87;
    *(uint8_t*)0x7fff001fecd9 = 0x7e;
    *(uint64_t*)0x7fff001fecd8 = v4669;

    // 0x140c0fe06: cmp rcx, r15
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c0fe44: cmp r12, rdi
    *(bytes<0>*)<sym> = v4728;

    // 0x140c0fe4a: cmp rbx, rdi
    *(bytes<0>*)<sym> = v4770;

    // 0x140c0fe71: cmp r15, rdi
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c0fe80: mov qword ptr [rbp - 0xd8], rdi
    *(uint64_t*)0x7fff001fed58 = v5029;

    // 0x140c0fe8b: mov qword ptr [rbp - 0x18], rdi
    *(uint8_t*)0x7fff001fee1f = t159;
    *(uint8_t*)0x7fff001fee1e = t160;
    *(uint8_t*)0x7fff001fee1d = t161;
    *(uint8_t*)0x7fff001fee1c = t162;
    *(uint8_t*)0x7fff001fee1b = t163;
    *(uint8_t*)0x7fff001fee1a = t164;
    *(uint8_t*)0x7fff001fee19 = t165;
    *(uint64_t*)0x7fff001fee18 = v5042;

    // 0x140c0fe96: mov qword ptr [rbp - 0x28], rdi
    *(uint8_t*)0x7fff001fee0f = t166;
    *(uint8_t*)0x7fff001fee0e = t167;
    *(uint8_t*)0x7fff001fee0d = t168;
    *(uint8_t*)0x7fff001fee0c = t169;
    *(uint8_t*)0x7fff001fee0b = t170;
    *(uint8_t*)0x7fff001fee0a = t171;
    *(uint8_t*)0x7fff001fee09 = t172;
    *(uint64_t*)0x7fff001fee08 = v5055;

    // 0x140c0fea1: mov qword ptr [rbp - 0x90], rdi
    *(uint64_t*)0x7fff001feda0 = v5068;

    // 0x140c0feaf: mov qword ptr [rbp - 0x128], rdi
    *(uint64_t*)0x7fff001fed08 = v5081;

    // 0x140c0febd: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001fecf7 = t173;
    *(uint8_t*)0x7fff001fecf6 = t174;
    *(uint8_t*)0x7fff001fecf5 = t175;
    *(uint8_t*)0x7fff001fecf4 = t176;
    *(uint8_t*)0x7fff001fecf3 = t177;
    *(uint8_t*)0x7fff001fecf2 = t178;
    *(uint8_t*)0x7fff001fecf1 = t179;
    *(uint64_t*)0x7fff001fecf0 = v5094;

    // 0x140c0fee6: mov qword ptr [rbp - 0x120], rsi
    *(uint64_t*)0x7fff001fed10 = v5136;

    // 0x140c0ff75: mov qword ptr [rbp - 0x130], r8
    *(uint64_t*)0x7fff001fed00 = v5289;

    // 0x140c1002d: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = 0x13;
    *(uint8_t*)0x7fff001fecee = 0xa3;
    *(uint8_t*)0x7fff001feced = 0xf1;
    *(uint8_t*)0x7fff001fecec = 0xb4;
    *(uint8_t*)0x7fff001feceb = 0x3f;
    *(uint8_t*)0x7fff001fecea = 0x2b;
    *(uint8_t*)0x7fff001fece9 = 0xde;
    *(uint64_t*)0x7fff001fece8 = v5506;

    // 0x140c10051: movdqu xmmword ptr [rcx + rax], xmm0
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x0;
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0x0;
    *(uint8_t*)0x7fff001feca8 = 0x0;
    *(uint128_t*)0x7fff001feca0 = 0x0;

    // 0x140c10090: mov dword ptr [rcx + rdi], r15d
    *(uint32_t*)0x7fff001feca0 = 0x46acedd5;

    // 0x140c100aa: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x180ccdfc7e62a746;

    // 0x140c100df: mov qword ptr [rbp - 0x78], rdi
    *(uint64_t*)0x7fff001fedb8 = v5705;

    // 0x140c100ee: mov qword ptr [rbp - 0x70], rsi
    *(uint64_t*)0x7fff001fedc0 = v5734;

    // 0x140c10112: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v5777;

    // 0x140c1013e: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v5840;

    // 0x140c10153: mov qword ptr [rbp - 0x110], r11
    *(uint64_t*)0x7fff001fed20 = v3323;

    // 0x140c10180: mov qword ptr [rbp - 0x68], rdi
    *(uint64_t*)0x7fff001fedc8 = v5932;

    // 0x140c101d9: mov qword ptr [rbp - 0x60], r9
    *(uint64_t*)0x7fff001fedd0 = v6041;

    // 0x140c1023c: mov qword ptr [rbp - 0x118], rcx
    *(uint64_t*)0x7fff001fed18 = v6163;

    // 0x140c1027e: cmp r9d, eax
    *(bytes<0>*)<sym> = 0x400;

    // 0x140c10286: cmp edx, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c102c7: cmp r9d, eax
    *(bytes<0>*)<sym> = 0x300000;

    // 0x140c102d1: test r8d, 0x1ffffff
    *(bytes<0>*)<sym> = 0x300000;

    // 0x140c102e8: test esi, 0x1ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c102f5: cmp ecx, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c1030e: mov qword ptr [rcx + rdi], r9
    *(uint8_t*)0x7fff001feca7 = t180;
    *(uint8_t*)0x7fff001feca6 = t181;
    *(uint8_t*)0x7fff001feca5 = t182;
    *(uint8_t*)0x7fff001feca4 = t183;
    *(uint8_t*)0x7fff001feca3 = t184;
    *(uint8_t*)0x7fff001feca2 = t185;
    *(uint8_t*)0x7fff001feca1 = t186;
    *(uint64_t*)0x7fff001feca0 = v6491;

    // 0x140c10340: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v6567;

    // 0x140c10356: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = t187;
    *(uint8_t*)0x7fff001fed3e = t188;
    *(uint8_t*)0x7fff001fed3d = t189;
    *(uint8_t*)0x7fff001fed3c = t190;
    *(uint8_t*)0x7fff001fed3b = t191;
    *(uint8_t*)0x7fff001fed3a = t192;
    *(uint8_t*)0x7fff001fed39 = t193;
    *(uint64_t*)0x7fff001fed38 = v6601;

    // 0x140c10368: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = t194;
    *(uint8_t*)0x7fff001fee0e = t195;
    *(uint8_t*)0x7fff001fee0d = t196;
    *(uint8_t*)0x7fff001fee0c = t197;
    *(uint8_t*)0x7fff001fee0b = t198;
    *(uint8_t*)0x7fff001fee0a = t199;
    *(uint8_t*)0x7fff001fee09 = t200;
    *(uint64_t*)0x7fff001fee08 = v6624;

    // 0x140c10372: mov qword ptr [rbp - 0x18], rdi
    *(uint8_t*)0x7fff001fee1f = t201;
    *(uint8_t*)0x7fff001fee1e = t202;
    *(uint8_t*)0x7fff001fee1d = t203;
    *(uint8_t*)0x7fff001fee1c = t204;
    *(uint8_t*)0x7fff001fee1b = t205;
    *(uint8_t*)0x7fff001fee1a = t206;
    *(uint8_t*)0x7fff001fee19 = t207;
    *(uint64_t*)0x7fff001fee18 = v6647;

    // 0x140c103b7: mov dword ptr [rbp - 0x58], edx
    *(uint32_t*)0x7fff001fedd8 = 0xc0000;

    // 0x140c103c7: mov qword ptr [rbp - 0x108], rdx
    *(uint64_t*)0x7fff001fed28 = v6771;

    // 0x140c103d2: cmp ebx, eax
    *(bytes<0>*)<sym> = 0x66f00c5;

    // 0x140c103f4: cmp eax, ecx
    *(bytes<0>*)<sym> = 0xfe6f04c5;

    // 0x140c103fd: cmp r15d, eax
    *(bytes<0>*)<sym> = 0x1;

    // 0x140c10404: cmp r15d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c10407: mov qword ptr [rbp - 0x100], r15
    *(uint64_t*)0x7fff001fed30 = v6730;

    // 0x140c1041f: mov dword ptr [rbp - 0xbc], eax
    *(uint32_t*)0x7fff001fed74 = 0x0;

    // 0x140c10437: mov dword ptr [rbp - 0xc0], edx
    *(uint32_t*)0x7fff001fed70 = 0x6b74fb5;

    // 0x140c10475: cmp ecx, r15d
    *(bytes<0>*)<sym> = 0x6b74fb6;

    // 0x140c1047e: cmp esi, 0x144b04b
    *(bytes<0>*)<sym> = 0x6b74fb6;

    // 0x140c10490: cmp edx, ecx
    *(bytes<0>*)<sym> = 0xf9488000;

    // 0x140c1049c: test ebx, 0x7ffffff
    *(bytes<0>*)<sym> = 0x1488000;

    // 0x140c104ec: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t208;
    *(uint8_t*)0x7fff001fee1e = t209;
    *(uint8_t*)0x7fff001fee1d = t210;
    *(uint8_t*)0x7fff001fee1c = t211;
    *(uint8_t*)0x7fff001fee1b = t212;
    *(uint8_t*)0x7fff001fee1a = t213;
    *(uint8_t*)0x7fff001fee19 = t214;
    *(uint64_t*)0x7fff001fee18 = v7248;

    // 0x140c10516: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v7301;

    // 0x140c1053e: mov qword ptr [rbp - 0x80], rcx
    *(uint64_t*)0x7fff001fedb0 = v7336;

    // 0x140c10682: mov qword ptr [rbp - 0x90], rdi
    *(uint64_t*)0x7fff001feda0 = v7710;

    // 0x140c106a1: mov qword ptr [rax + rcx], rdx
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0xd;
    *(uint8_t*)0x7fff001ff009 = 0x21;
    *(uint64_t*)0x7fff001ff008 = v7733;

    // 0x140c10724: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v7878;

    // 0x140c10756: test r9d, 0x7ffffff
    *(bytes<0>*)<sym> = 0x7f00000;

    // 0x140c10766: cmp dword ptr [rbp - 0xc0], r13d
    *(bytes<0>*)<sym> = 0xfff00000;

    // 0x140c10777: cmp r13d, dword ptr [rbp - 0x58]
    *(bytes<0>*)<sym> = 0x6bb4fb5;

    // 0x140c10789: mov qword ptr [rcx], r13
    *(uint64_t*)0x7fff001fee40 = v8009;

    // 0x140c10790: mov qword ptr [rcx + 8], rax
    *(uint8_t*)0x7fff001fee4f = t215;
    *(uint8_t*)0x7fff001fee4e = t216;
    *(uint8_t*)0x7fff001fee4d = t217;
    *(uint8_t*)0x7fff001fee4c = t218;
    *(uint8_t*)0x7fff001fee4b = t219;
    *(uint8_t*)0x7fff001fee4a = t220;
    *(uint8_t*)0x7fff001fee49 = t221;
    *(uint64_t*)0x7fff001fee48 = v8022;

    // 0x140c10798: mov qword ptr [rcx + 0x48], rax
    *(uint64_t*)0x7fff001fee88 = v8035;

    // 0x140c107a0: mov qword ptr [rcx + 0xa8], rax
    *(uint64_t*)0x7fff001feee8 = v8048;

    // 0x140c107a7: mov qword ptr [rcx + 0xf0], r15
    *(uint64_t*)0x7fff001fef30 = v7502;

    // 0x140c107ae: mov qword ptr [rcx + 0xf8], rbx
    *(uint8_t*)0x7fff001fef3f = t222;
    *(uint8_t*)0x7fff001fef3e = t223;
    *(uint8_t*)0x7fff001fef3d = t224;
    *(uint8_t*)0x7fff001fef3c = t225;
    *(uint8_t*)0x7fff001fef3b = t226;
    *(uint8_t*)0x7fff001fef3a = t227;
    *(uint8_t*)0x7fff001fef39 = t228;
    *(uint64_t*)0x7fff001fef38 = v7516;

    // 0x140c107bc: mov qword ptr [rcx + 0x120], rsi
    *(uint8_t*)0x7fff001fef67 = t229;
    *(uint8_t*)0x7fff001fef66 = t230;
    *(uint8_t*)0x7fff001fef65 = t231;
    *(uint8_t*)0x7fff001fef64 = t232;
    *(uint8_t*)0x7fff001fef63 = t233;
    *(uint8_t*)0x7fff001fef62 = t234;
    *(uint8_t*)0x7fff001fef61 = t235;
    *(uint64_t*)0x7fff001fef60 = v8083;

    // 0x140c107c3: mov qword ptr [rcx + 0x160], r14
    *(uint64_t*)0x7fff001fefa0 = v7702;

    // 0x140c107d1: mov qword ptr [rcx + 0x168], rax
    *(uint64_t*)0x7fff001fefa8 = v8107;

    // 0x140c10844: mov qword ptr [rbx + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = t236;
    *(uint8_t*)0x7fff001fefb6 = t237;
    *(uint8_t*)0x7fff001fefb5 = t238;
    *(uint8_t*)0x7fff001fefb4 = t239;
    *(uint8_t*)0x7fff001fefb3 = t240;
    *(uint8_t*)0x7fff001fefb2 = t241;
    *(uint8_t*)0x7fff001fefb1 = t242;
    *(uint64_t*)0x7fff001fefb0 = v8272;

    // 0x140c108e0: mov qword ptr [rbx + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = 0x3b;
    *(uint8_t*)0x7fff001fefde = 0x80;
    *(uint8_t*)0x7fff001fefdd = 0x28;
    *(uint8_t*)0x7fff001fefdc = 0xa0;
    *(uint8_t*)0x7fff001fefdb = 0x63;
    *(uint8_t*)0x7fff001fefda = 0x82;
    *(uint8_t*)0x7fff001fefd9 = 0x3d;
    *(uint64_t*)0x7fff001fefd8 = v8451;

    // 0x140440520: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x44;
    *(uint8_t*)0x7fff001feff9 = 0x5;
    *(uint64_t*)0x7fff001feff8 = 0x140440524;

    // 0x140449044: call 0x14038d2b0
    *(uint64_t*)0x7fff001fee30 = 0x140449049;

    // 0x14038d2b0: mov qword ptr [rsp + 8], rcx
    *(uint8_t*)0x7fff001fee3f = t243;
    *(uint8_t*)0x7fff001fee3e = t244;
    *(uint8_t*)0x7fff001fee3d = t245;
    *(uint8_t*)0x7fff001fee3c = t246;
    *(uint8_t*)0x7fff001fee3b = t247;
    *(uint8_t*)0x7fff001fee3a = t248;
    *(uint8_t*)0x7fff001fee39 = t249;
    *(uint64_t*)0x7fff001fee38 = v8680;

    // 0x14038d2c0: mov qword ptr [rsp + 0x30], r8
    *(uint8_t*)0x7fff001fee67 = t250;
    *(uint8_t*)0x7fff001fee66 = t251;
    *(uint8_t*)0x7fff001fee65 = t252;
    *(uint8_t*)0x7fff001fee64 = t253;
    *(uint8_t*)0x7fff001fee63 = t254;
    *(uint8_t*)0x7fff001fee62 = t255;
    *(uint8_t*)0x7fff001fee61 = t256;
    *(uint64_t*)0x7fff001fee60 = v8686;

    // 0x14038d2c5: movups xmmword ptr [rsp + 0x38], xmm9
    *(uint128_t*)0x7fff001fee68 = 0x0;

    // 0x14038d2cb: mov qword ptr [rsp + 0x48], r12
    *(uint64_t*)0x7fff001fee78 = v8690;

    // 0x14038d2d0: mov qword ptr [rsp + 0x50], r14
    *(uint8_t*)0x7fff001fee87 = t257;
    *(uint8_t*)0x7fff001fee86 = t258;
    *(uint8_t*)0x7fff001fee85 = t259;
    *(uint8_t*)0x7fff001fee84 = t260;
    *(uint8_t*)0x7fff001fee83 = t261;
    *(uint8_t*)0x7fff001fee82 = t262;
    *(uint8_t*)0x7fff001fee81 = t263;
    *(uint64_t*)0x7fff001fee80 = v8692;

    // 0x14038d2e0: movups xmmword ptr [rsp + 0x78], xmm5
    *(uint128_t*)0x7fff001feea8 = 0x0;

    // 0x14038d2e5: mov qword ptr [rsp + 0x88], rsi
    *(uint8_t*)0x7fff001feebf = t264;
    *(uint8_t*)0x7fff001feebe = t265;
    *(uint8_t*)0x7fff001feebd = t266;
    *(uint8_t*)0x7fff001feebc = t267;
    *(uint8_t*)0x7fff001feebb = t268;
    *(uint8_t*)0x7fff001feeba = t269;
    *(uint8_t*)0x7fff001feeb9 = t270;
    *(uint64_t*)0x7fff001feeb8 = v8700;

    // 0x14038d2ed: push rax
    *(uint64_t*)0x7fff001fee28 = v8712;

    // 0x14038d2f0: mov qword ptr [rsp + 0x98], rax
    *(uint64_t*)0x7fff001feec0 = v8966;

    // 0x14038d2f9: movups xmmword ptr [rsp + 0x98], xmm15
    *(uint128_t*)0x7fff001feec8 = 0x0;

    // 0x14038d302: push rax
    *(uint64_t*)0x7fff001fee28 = v8980;

    // 0x14038d30b: mov qword ptr [rsp + 0xb0], rax
    *(uint64_t*)0x7fff001feed8 = v9014;

    // 0x14038d3bb: push rax
    *(uint64_t*)0x7fff001fee20 = v9027;

    // 0x14038d3bc: push rbx
    *(uint8_t*)0x7fff001fee1f = t271;
    *(uint8_t*)0x7fff001fee1e = t272;
    *(uint8_t*)0x7fff001fee1d = t273;
    *(uint8_t*)0x7fff001fee1c = t274;
    *(uint8_t*)0x7fff001fee1b = t275;
    *(uint8_t*)0x7fff001fee1a = t276;
    *(uint8_t*)0x7fff001fee19 = t277;
    *(uint64_t*)0x7fff001fee18 = v8730;

    // 0x14038d3cd: mov qword ptr [rsp + 0xd8], rbx
    *(uint64_t*)0x7fff001feef0 = v9089;

    // 0x14038d321: movups xmmword ptr [rsp + 0xc8], xmm14
    *(uint128_t*)0x7fff001feef8 = 0x0;

    // 0x14038d32a: movups xmmword ptr [rsp + 0xd8], xmm6
    *(uint128_t*)0x7fff001fef08 = 0x0;

    // 0x14038d332: mov qword ptr [rsp + 0xe8], r9
    *(uint8_t*)0x7fff001fef1f = t278;
    *(uint8_t*)0x7fff001fef1e = t279;
    *(uint8_t*)0x7fff001fef1d = t280;
    *(uint8_t*)0x7fff001fef1c = t281;
    *(uint8_t*)0x7fff001fef1b = t282;
    *(uint8_t*)0x7fff001fef1a = t283;
    *(uint8_t*)0x7fff001fef19 = t284;
    *(uint64_t*)0x7fff001fef18 = v8710;

    // 0x14038d33a: mov qword ptr [rsp + 0xf0], rax
    *(uint64_t*)0x7fff001fef20 = v9105;

    // 0x14038d342: mov qword ptr [rsp + 0xf8], r13
    *(uint8_t*)0x7fff001fef2f = t285;
    *(uint8_t*)0x7fff001fef2e = t286;
    *(uint8_t*)0x7fff001fef2d = t287;
    *(uint8_t*)0x7fff001fef2c = t288;
    *(uint8_t*)0x7fff001fef2b = t289;
    *(uint8_t*)0x7fff001fef2a = t290;
    *(uint8_t*)0x7fff001fef29 = t291;
    *(uint64_t*)0x7fff001fef28 = v8714;

    // 0x14038d34a: mov qword ptr [rsp + 0x100], r15
    *(uint8_t*)0x7fff001fef37 = t292;
    *(uint8_t*)0x7fff001fef36 = t293;
    *(uint8_t*)0x7fff001fef35 = t294;
    *(uint8_t*)0x7fff001fef34 = t295;
    *(uint8_t*)0x7fff001fef33 = t296;
    *(uint8_t*)0x7fff001fef32 = t297;
    *(uint8_t*)0x7fff001fef31 = t298;
    *(uint64_t*)0x7fff001fef30 = v8716;

    // 0x14038d352: mov qword ptr [rsp + 0x108], r11
    *(uint64_t*)0x7fff001fef38 = v8718;

    // 0x14038d363: mov qword ptr [rsp + 0x120], rbp
    *(uint8_t*)0x7fff001fef57 = t299;
    *(uint8_t*)0x7fff001fef56 = t300;
    *(uint8_t*)0x7fff001fef55 = t301;
    *(uint8_t*)0x7fff001fef54 = t302;
    *(uint8_t*)0x7fff001fef53 = t303;
    *(uint8_t*)0x7fff001fef52 = t304;
    *(uint8_t*)0x7fff001fef51 = t305;
    *(uint64_t*)0x7fff001fef50 = v8722;

    // 0x14038d36b: mov qword ptr [rsp + 0x128], r10
    *(uint64_t*)0x7fff001fef58 = v8724;

    // 0x14038d373: movups xmmword ptr [rsp + 0x130], xmm4
    *(uint128_t*)0x7fff001fef60 = 0x0;

    // 0x14038d37b: movups xmmword ptr [rsp + 0x140], xmm10
    *(uint128_t*)0x7fff001fef70 = 0x0;

    // 0x14038d384: mov qword ptr [rsp + 0x150], rbx
    *(uint8_t*)0x7fff001fef87 = t306;
    *(uint8_t*)0x7fff001fef86 = t307;
    *(uint8_t*)0x7fff001fef85 = t308;
    *(uint8_t*)0x7fff001fef84 = t309;
    *(uint8_t*)0x7fff001fef83 = t310;
    *(uint8_t*)0x7fff001fef82 = t311;
    *(uint8_t*)0x7fff001fef81 = t312;
    *(uint64_t*)0x7fff001fef80 = v9102;

    // 0x14038d38c: mov qword ptr [rsp + 0x158], rdi
    *(uint8_t*)0x7fff001fef8f = t313;
    *(uint8_t*)0x7fff001fef8e = t314;
    *(uint8_t*)0x7fff001fef8d = t315;
    *(uint8_t*)0x7fff001fef8c = t316;
    *(uint8_t*)0x7fff001fef8b = t317;
    *(uint8_t*)0x7fff001fef8a = t318;
    *(uint8_t*)0x7fff001fef89 = t319;
    *(uint64_t*)0x7fff001fef88 = v8732;

    // 0x14038d394: movups xmmword ptr [rsp + 0x160], xmm0
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint128_t*)0x7fff001fef90 = 0x0;

    // 0x14038d39c: mov qword ptr [rsp + 0x170], rdx
    *(uint8_t*)0x7fff001fefa7 = t320;
    *(uint8_t*)0x7fff001fefa6 = t321;
    *(uint8_t*)0x7fff001fefa5 = t322;
    *(uint8_t*)0x7fff001fefa4 = t323;
    *(uint8_t*)0x7fff001fefa3 = t324;
    *(uint8_t*)0x7fff001fefa2 = t325;
    *(uint8_t*)0x7fff001fefa1 = t326;
    *(uint64_t*)0x7fff001fefa0 = v8736;

    // 0x14038d3a4: movups xmmword ptr [rsp + 0x178], xmm1
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint128_t*)0x7fff001fefa8 = 0x0;

    // 0x14038d3ac: movups xmmword ptr [rsp + 0x188], xmm13
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint8_t*)0x7fff001fefc0 = 0x0;
    *(uint128_t*)0x7fff001fefb8 = 0x0;

    // 0x141f44a09: mov qword ptr [r12 + 0x190], 0xffffffffffffff98
    *(uint8_t*)0x7fff001fefcf = 0xff;
    *(uint8_t*)0x7fff001fefce = 0xff;
    *(uint8_t*)0x7fff001fefcd = 0xff;
    *(uint8_t*)0x7fff001fefcc = 0xff;
    *(uint8_t*)0x7fff001fefcb = 0xff;
    *(uint8_t*)0x7fff001fefca = 0xff;
    *(uint8_t*)0x7fff001fefc9 = 0xff;
    *(uint64_t*)0x7fff001fefc8 = 0xffffffffffffff98;

    // 0x141f44a1c: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefd7 = 0x0;
    *(uint8_t*)0x7fff001fefd6 = 0x0;
    *(uint8_t*)0x7fff001fefd5 = 0x0;
    *(uint8_t*)0x7fff001fefd4 = 0x1;
    *(uint8_t*)0x7fff001fefd3 = 0x40;
    *(uint8_t*)0x7fff001fefd2 = 0x39;
    *(uint8_t*)0x7fff001fefd1 = 0x89;
    *(uint64_t*)0x7fff001fefd0 = v9405;

    // 0x14038efd4: test rax, rax
    *(bytes<0>*)<sym> = v9427;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t327;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feddf = v8793;
    *(uint8_t*)0x7fff001fedde = v8794;
    *(uint8_t*)0x7fff001feddd = v8795;
    *(uint8_t*)0x7fff001feddc = v8796;
    *(uint8_t*)0x7fff001feddb = v8797;
    *(uint8_t*)0x7fff001fedda = v8798;
    *(uint8_t*)0x7fff001fedd9 = v8799;
    *(uint8_t*)0x7fff001fedd7 = v8774;
    *(uint8_t*)0x7fff001fedd6 = v8775;
    *(uint8_t*)0x7fff001fedd5 = v8776;
    *(uint8_t*)0x7fff001fedd4 = v8777;
    *(uint8_t*)0x7fff001fedd3 = v8778;
    *(uint8_t*)0x7fff001fedd2 = v8779;
    *(uint8_t*)0x7fff001fedd1 = v8780;
    *(uint128_t*)0x7fff001fedd0 = v9460;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffe80;
    *(bytes<0>*)<sym> = 0xfffffffffffffe90;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t328;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fedff = v8823;
    *(uint8_t*)0x7fff001fedfe = v8824;
    *(uint8_t*)0x7fff001fedfd = v8825;
    *(uint8_t*)0x7fff001fedfc = v8826;
    *(uint8_t*)0x7fff001fedfb = v8827;
    *(uint8_t*)0x7fff001fedfa = v8828;
    *(uint8_t*)0x7fff001fedf9 = v8829;
    *(uint8_t*)0x7fff001fedf7 = v8804;
    *(uint8_t*)0x7fff001fedf6 = v8805;
    *(uint8_t*)0x7fff001fedf5 = v8806;
    *(uint8_t*)0x7fff001fedf4 = v8807;
    *(uint8_t*)0x7fff001fedf3 = v8808;
    *(uint8_t*)0x7fff001fedf2 = v8809;
    *(uint8_t*)0x7fff001fedf1 = v8810;
    *(uint128_t*)0x7fff001fedf0 = v9537;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffea0;
    *(bytes<0>*)<sym> = 0xfffffffffffffeb0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t329;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee1f = v8864;
    *(uint8_t*)0x7fff001fee1e = v8865;
    *(uint8_t*)0x7fff001fee1d = v8866;
    *(uint8_t*)0x7fff001fee1c = v8867;
    *(uint8_t*)0x7fff001fee1b = v8868;
    *(uint8_t*)0x7fff001fee1a = v8869;
    *(uint8_t*)0x7fff001fee19 = v8870;
    *(uint8_t*)0x7fff001fee17 = v8853;
    *(uint8_t*)0x7fff001fee16 = v8854;
    *(uint8_t*)0x7fff001fee15 = v8855;
    *(uint8_t*)0x7fff001fee14 = v8856;
    *(uint8_t*)0x7fff001fee13 = v8857;
    *(uint8_t*)0x7fff001fee12 = v8858;
    *(uint8_t*)0x7fff001fee11 = v8859;
    *(uint128_t*)0x7fff001fee10 = v9614;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffec0;
    *(bytes<0>*)<sym> = 0xfffffffffffffed0;
    *(bytes<0>*)<sym> = 0xfffffffffffffee0;
    *(bytes<0>*)<sym> = 0xfffffffffffffef0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t330;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee5f = v8970;
    *(uint8_t*)0x7fff001fee5e = v8971;
    *(uint8_t*)0x7fff001fee5d = v8972;
    *(uint8_t*)0x7fff001fee5c = v8973;
    *(uint8_t*)0x7fff001fee5b = v8974;
    *(uint8_t*)0x7fff001fee5a = v8975;
    *(uint8_t*)0x7fff001fee59 = v8976;
    *(uint8_t*)0x7fff001fee57 = v8932;
    *(uint8_t*)0x7fff001fee56 = v8933;
    *(uint8_t*)0x7fff001fee55 = v8934;
    *(uint8_t*)0x7fff001fee54 = v8935;
    *(uint8_t*)0x7fff001fee53 = v8936;
    *(uint8_t*)0x7fff001fee52 = v8937;
    *(uint8_t*)0x7fff001fee51 = v8938;
    *(uint128_t*)0x7fff001fee50 = v9767;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff00;
    *(bytes<0>*)<sym> = 0xffffffffffffff10;
    *(bytes<0>*)<sym> = 0xffffffffffffff20;
    *(bytes<0>*)<sym> = 0xffffffffffffff30;
    *(bytes<0>*)<sym> = 0xffffffffffffff40;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint128_t*)0x7fff001feea0 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff50;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t331;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feebf = v9160;
    *(uint8_t*)0x7fff001feebe = v9161;
    *(uint8_t*)0x7fff001feebd = v9162;
    *(uint8_t*)0x7fff001feebc = v9163;
    *(uint8_t*)0x7fff001feebb = v9164;
    *(uint8_t*)0x7fff001feeba = v9165;
    *(uint8_t*)0x7fff001feeb9 = v9166;
    *(uint8_t*)0x7fff001feeb7 = v9149;
    *(uint8_t*)0x7fff001feeb6 = v9150;
    *(uint8_t*)0x7fff001feeb5 = v9151;
    *(uint8_t*)0x7fff001feeb4 = v9152;
    *(uint8_t*)0x7fff001feeb3 = v9153;
    *(uint8_t*)0x7fff001feeb2 = v9154;
    *(uint8_t*)0x7fff001feeb1 = v9155;
    *(uint128_t*)0x7fff001feeb0 = v9996;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff60;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t332;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feecf = v9182;
    *(uint8_t*)0x7fff001feece = v9183;
    *(uint8_t*)0x7fff001feecd = v9184;
    *(uint8_t*)0x7fff001feecc = v9185;
    *(uint8_t*)0x7fff001feecb = v9186;
    *(uint8_t*)0x7fff001feeca = v9187;
    *(uint8_t*)0x7fff001feec9 = v9188;
    *(uint8_t*)0x7fff001feec7 = v9171;
    *(uint8_t*)0x7fff001feec6 = v9172;
    *(uint8_t*)0x7fff001feec5 = v9173;
    *(uint8_t*)0x7fff001feec4 = v9174;
    *(uint8_t*)0x7fff001feec3 = v9175;
    *(uint8_t*)0x7fff001feec2 = v9176;
    *(uint8_t*)0x7fff001feec1 = v9177;
    *(uint128_t*)0x7fff001feec0 = v10035;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff70;
    *(bytes<0>*)<sym> = 0xffffffffffffff80;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t333;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feeef = v9223;
    *(uint8_t*)0x7fff001feeee = v9224;
    *(uint8_t*)0x7fff001feeed = v9225;
    *(uint8_t*)0x7fff001feeec = v9226;
    *(uint8_t*)0x7fff001feeeb = v9227;
    *(uint8_t*)0x7fff001feeea = v9228;
    *(uint8_t*)0x7fff001feee9 = v9229;
    *(uint8_t*)0x7fff001feee7 = v9204;
    *(uint8_t*)0x7fff001feee6 = v9205;
    *(uint8_t*)0x7fff001feee5 = v9206;
    *(uint8_t*)0x7fff001feee4 = v9207;
    *(uint8_t*)0x7fff001feee3 = v9208;
    *(uint8_t*)0x7fff001feee2 = v9209;
    *(uint8_t*)0x7fff001feee1 = v9210;
    *(uint128_t*)0x7fff001feee0 = v10112;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff90;
    *(bytes<0>*)<sym> = 0xffffffffffffffa0;
    *(bytes<0>*)<sym> = 0xffffffffffffffb0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t334;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fef1f = v9283;
    *(uint8_t*)0x7fff001fef1e = v9284;
    *(uint8_t*)0x7fff001fef1d = v9285;
    *(uint8_t*)0x7fff001fef1c = v9286;
    *(uint8_t*)0x7fff001fef1b = v9287;
    *(uint8_t*)0x7fff001fef1a = v9288;
    *(uint8_t*)0x7fff001fef19 = v9289;
    *(uint8_t*)0x7fff001fef17 = v9264;
    *(uint8_t*)0x7fff001fef16 = v9265;
    *(uint8_t*)0x7fff001fef15 = v9266;
    *(uint8_t*)0x7fff001fef14 = v9267;
    *(uint8_t*)0x7fff001fef13 = v9268;
    *(uint8_t*)0x7fff001fef12 = v9269;
    *(uint8_t*)0x7fff001fef11 = v9270;
    *(uint128_t*)0x7fff001fef10 = v10227;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffc0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t335;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fef2f = v9313;
    *(uint8_t*)0x7fff001fef2e = v9314;
    *(uint8_t*)0x7fff001fef2d = v9315;
    *(uint8_t*)0x7fff001fef2c = v9316;
    *(uint8_t*)0x7fff001fef2b = v9317;
    *(uint8_t*)0x7fff001fef2a = v9318;
    *(uint8_t*)0x7fff001fef29 = v9319;
    *(uint8_t*)0x7fff001fef27 = v9294;
    *(uint8_t*)0x7fff001fef26 = v9295;
    *(uint8_t*)0x7fff001fef25 = v9296;
    *(uint8_t*)0x7fff001fef24 = v9297;
    *(uint8_t*)0x7fff001fef23 = v9298;
    *(uint8_t*)0x7fff001fef22 = v9299;
    *(uint8_t*)0x7fff001fef21 = v9300;
    *(uint128_t*)0x7fff001fef20 = v10266;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffd0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t336;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fef3f = v9324;
    *(uint8_t*)0x7fff001fef3e = v9325;
    *(uint8_t*)0x7fff001fef3d = v9326;
    *(uint8_t*)0x7fff001fef3c = v9327;
    *(uint8_t*)0x7fff001fef3b = v9328;
    *(uint8_t*)0x7fff001fef3a = v9329;
    *(uint8_t*)0x7fff001fef39 = v9330;
    *(uint8_t*)0x7fff001fef37 = v9305;
    *(uint8_t*)0x7fff001fef36 = v9306;
    *(uint8_t*)0x7fff001fef35 = v9307;
    *(uint8_t*)0x7fff001fef34 = v9308;
    *(uint8_t*)0x7fff001fef33 = v9309;
    *(uint8_t*)0x7fff001fef32 = v9310;
    *(uint8_t*)0x7fff001fef31 = v9311;
    *(uint128_t*)0x7fff001fef30 = v10305;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffe0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint128_t*)0x7fff001fef40 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffff0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint128_t*)0x7fff001fef50 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140063534: mov qword ptr [rdx - 8], rcx
    *(uint8_t*)0x7fff001feff7 = t337;
    *(uint8_t*)0x7fff001feff6 = t338;
    *(uint8_t*)0x7fff001feff5 = t339;
    *(uint8_t*)0x7fff001feff4 = t340;
    *(uint8_t*)0x7fff001feff3 = t341;
    *(uint8_t*)0x7fff001feff2 = t342;
    *(uint8_t*)0x7fff001feff1 = t343;
    *(uint64_t*)0x7fff001feff0 = v10439;

    // 0x140063538: mov qword ptr [rdx - 0x10], rsi
    *(uint8_t*)0x7fff001fefef = t344;
    *(uint8_t*)0x7fff001fefee = t345;
    *(uint8_t*)0x7fff001fefed = t346;
    *(uint8_t*)0x7fff001fefec = t347;
    *(uint8_t*)0x7fff001fefeb = t348;
    *(uint8_t*)0x7fff001fefea = t349;
    *(uint8_t*)0x7fff001fefe9 = t350;
    *(uint64_t*)0x7fff001fefe8 = v10445;

    // 0x140063540: mov qword ptr [rdx - 0x18], 0xeacd857
    *(uint8_t*)0x7fff001fefe7 = 0x0;
    *(uint8_t*)0x7fff001fefe6 = 0x0;
    *(uint8_t*)0x7fff001fefe5 = 0x0;
    *(uint8_t*)0x7fff001fefe4 = 0x0;
    *(uint8_t*)0x7fff001fefe3 = 0xe;
    *(uint8_t*)0x7fff001fefe2 = 0xac;
    *(uint8_t*)0x7fff001fefe1 = 0xd8;
    *(uint64_t*)0x7fff001fefe0 = 0xeacd857;

    // 0x140063548: mov qword ptr [rax + 0x373f55], rcx
    *(uint64_t*)0x140377d18 = v10485;

    // 0x140063556: mov qword ptr [rdx - 0x40], r8
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x0;
    *(uint8_t*)0x7fff001fefbb = 0x0;
    *(uint8_t*)0x7fff001fefba = 0x0;
    *(uint8_t*)0x7fff001fefb9 = 0x0;
    *(uint64_t*)0x7fff001fefb8 = v10511;

    // 0x140063561: mov qword ptr [rdx - 0x60], r9
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x1;
    *(uint8_t*)0x7fff001fef9b = 0x40;
    *(uint8_t*)0x7fff001fef9a = 0xd;
    *(uint8_t*)0x7fff001fef99 = 0x1f;
    *(uint64_t*)0x7fff001fef98 = v10529;

    // 0x140063565: mov qword ptr [r12], 1
    *(uint64_t*)0x7fff001fedd0 = 0x1;

    // 0x14006357a: mov qword ptr [r12 + 0x28], r9
    *(uint8_t*)0x7fff001fedff = t351;
    *(uint8_t*)0x7fff001fedfe = t352;
    *(uint8_t*)0x7fff001fedfd = t353;
    *(uint8_t*)0x7fff001fedfc = t354;
    *(uint8_t*)0x7fff001fedfb = t355;
    *(uint8_t*)0x7fff001fedfa = t356;
    *(uint8_t*)0x7fff001fedf9 = t357;
    *(uint64_t*)0x7fff001fedf8 = v10555;

    // 0x14006357f: mov qword ptr [r12 + 0x80], rsi
    *(uint64_t*)0x7fff001fee50 = v10509;

    // 0x140063587: mov qword ptr [r12 + 0xe0], r8
    *(uint64_t*)0x7fff001feeb0 = v10511;

    // 0x140063593: mov qword ptr [r12 + 0xe8], rdx
    *(uint64_t*)0x7fff001feeb8 = v10595;

    // 0x14006359b: mov qword ptr [r12 + 0x150], rcx
    *(uint64_t*)0x7fff001fef20 = v10485;

    // 0x1400635a3: mov qword ptr [r12 + 0x168], rsi
    *(uint64_t*)0x7fff001fef38 = v10509;

    // 0x140394d6d: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fef8f = 0x0;
    *(uint8_t*)0x7fff001fef8e = 0x0;
    *(uint8_t*)0x7fff001fef8d = 0x0;
    *(uint8_t*)0x7fff001fef8c = 0x1;
    *(uint8_t*)0x7fff001fef8b = 0x40;
    *(uint8_t*)0x7fff001fef8a = 0x39;
    *(uint8_t*)0x7fff001fef89 = 0x4d;
    *(uint64_t*)0x7fff001fef88 = 0x140394d71;

    // 0x1403b050f: call 0x14038d2b0
    *(uint64_t*)0x7fff001fedc0 = 0x1403b0514;

    // 0x14038d2b0: mov qword ptr [rsp + 8], rcx
    *(uint64_t*)0x7fff001fedc8 = v10659;

    // 0x14038d2c0: mov qword ptr [rsp + 0x30], r8
    *(uint8_t*)0x7fff001fedf7 = t358;
    *(uint8_t*)0x7fff001fedf6 = t359;
    *(uint8_t*)0x7fff001fedf5 = t360;
    *(uint8_t*)0x7fff001fedf4 = t361;
    *(uint8_t*)0x7fff001fedf3 = t362;
    *(uint8_t*)0x7fff001fedf2 = t363;
    *(uint8_t*)0x7fff001fedf1 = t364;
    *(uint64_t*)0x7fff001fedf0 = v10665;

    // 0x14038d2c5: movups xmmword ptr [rsp + 0x38], xmm9
    *(uint128_t*)0x7fff001fedf8 = 0x0;

    // 0x14038d2cb: mov qword ptr [rsp + 0x48], r12
    *(uint64_t*)0x7fff001fee08 = v10669;

    // 0x14038d2d0: mov qword ptr [rsp + 0x50], r14
    *(uint8_t*)0x7fff001fee17 = t365;
    *(uint8_t*)0x7fff001fee16 = t366;
    *(uint8_t*)0x7fff001fee15 = t367;
    *(uint8_t*)0x7fff001fee14 = t368;
    *(uint8_t*)0x7fff001fee13 = t369;
    *(uint8_t*)0x7fff001fee12 = t370;
    *(uint8_t*)0x7fff001fee11 = t371;
    *(uint64_t*)0x7fff001fee10 = v10671;

    // 0x14038d2d5: movups xmmword ptr [rsp + 0x58], xmm3
    *(uint128_t*)0x7fff001fee18 = 0x0;

    // 0x14038d2da: movups xmmword ptr [rsp + 0x68], xmm8
    *(uint128_t*)0x7fff001fee28 = 0x0;

    // 0x14038d2e0: movups xmmword ptr [rsp + 0x78], xmm5
    *(uint128_t*)0x7fff001fee38 = 0x0;

    // 0x14038d2e5: mov qword ptr [rsp + 0x88], rsi
    *(uint64_t*)0x7fff001fee48 = v10679;

    // 0x14038d2ed: push rax
    *(uint64_t*)0x7fff001fedb8 = v10691;

    // 0x14038d2f0: mov qword ptr [rsp + 0x98], rax
    *(uint64_t*)0x7fff001fee50 = v10945;

    // 0x14038d2f9: movups xmmword ptr [rsp + 0x98], xmm15
    *(uint128_t*)0x7fff001fee58 = 0x0;

    // 0x14038d302: push rax
    *(uint64_t*)0x7fff001fedb8 = v10959;

    // 0x14038d30b: mov qword ptr [rsp + 0xb0], rax
    *(uint64_t*)0x7fff001fee68 = v10993;

    // 0x14038d31c: call 0x14038d3bb
    *(uint64_t*)0x7fff001fedb8 = 0x14038d321;

    // 0x14038d3bb: push rax
    *(uint64_t*)0x7fff001fedb0 = v11006;

    // 0x14038d3bc: push rbx
    *(uint8_t*)0x7fff001fedaf = t372;
    *(uint8_t*)0x7fff001fedae = t373;
    *(uint8_t*)0x7fff001fedad = t374;
    *(uint8_t*)0x7fff001fedac = t375;
    *(uint8_t*)0x7fff001fedab = t376;
    *(uint8_t*)0x7fff001fedaa = t377;
    *(uint8_t*)0x7fff001feda9 = t378;
    *(uint64_t*)0x7fff001feda8 = v10709;

    // 0x14038d3cd: mov qword ptr [rsp + 0xd8], rbx
    *(uint64_t*)0x7fff001fee80 = v11068;

    // 0x14038d321: movups xmmword ptr [rsp + 0xc8], xmm14
    *(uint128_t*)0x7fff001fee88 = 0x0;

    // 0x14038d32a: movups xmmword ptr [rsp + 0xd8], xmm6
    *(uint8_t*)0x7fff001feea7 = 0x0;
    *(uint8_t*)0x7fff001feea6 = 0x0;
    *(uint8_t*)0x7fff001feea5 = 0x0;
    *(uint8_t*)0x7fff001feea4 = 0x0;
    *(uint8_t*)0x7fff001feea3 = 0x0;
    *(uint8_t*)0x7fff001feea2 = 0x0;
    *(uint8_t*)0x7fff001feea1 = 0x0;
    *(uint128_t*)0x7fff001fee98 = 0x0;

    // 0x14038d332: mov qword ptr [rsp + 0xe8], r9
    *(uint8_t*)0x7fff001feeaf = 0x0;
    *(uint8_t*)0x7fff001feeae = 0x0;
    *(uint8_t*)0x7fff001feead = 0x0;
    *(uint8_t*)0x7fff001feeac = 0x0;
    *(uint8_t*)0x7fff001feeab = 0x0;
    *(uint8_t*)0x7fff001feeaa = 0x0;
    *(uint8_t*)0x7fff001feea9 = 0x0;
    *(uint64_t*)0x7fff001feea8 = v10689;

    // 0x14038d33a: mov qword ptr [rsp + 0xf0], rax
    *(uint64_t*)0x7fff001feeb0 = v11084;

    // 0x14038d342: mov qword ptr [rsp + 0xf8], r13
    *(uint8_t*)0x7fff001feebf = t379;
    *(uint8_t*)0x7fff001feebe = t380;
    *(uint8_t*)0x7fff001feebd = t381;
    *(uint8_t*)0x7fff001feebc = t382;
    *(uint8_t*)0x7fff001feebb = t383;
    *(uint8_t*)0x7fff001feeba = t384;
    *(uint8_t*)0x7fff001feeb9 = t385;
    *(uint64_t*)0x7fff001feeb8 = v10693;

    // 0x14038d34a: mov qword ptr [rsp + 0x100], r15
    *(uint8_t*)0x7fff001feec7 = t386;
    *(uint8_t*)0x7fff001feec6 = t387;
    *(uint8_t*)0x7fff001feec5 = t388;
    *(uint8_t*)0x7fff001feec4 = t389;
    *(uint8_t*)0x7fff001feec3 = t390;
    *(uint8_t*)0x7fff001feec2 = t391;
    *(uint8_t*)0x7fff001feec1 = t392;
    *(uint64_t*)0x7fff001feec0 = v10695;

    // 0x14038d352: mov qword ptr [rsp + 0x108], r11
    *(uint64_t*)0x7fff001feec8 = v10697;

    // 0x14038d35a: movups xmmword ptr [rsp + 0x110], xmm11
    *(uint8_t*)0x7fff001feed7 = 0x0;
    *(uint8_t*)0x7fff001feed6 = 0x0;
    *(uint8_t*)0x7fff001feed5 = 0x0;
    *(uint8_t*)0x7fff001feed4 = 0x0;
    *(uint8_t*)0x7fff001feed3 = 0x0;
    *(uint8_t*)0x7fff001feed2 = 0x0;
    *(uint8_t*)0x7fff001feed1 = 0x0;
    *(uint128_t*)0x7fff001feed0 = 0x0;

    // 0x14038d363: mov qword ptr [rsp + 0x120], rbp
    *(uint8_t*)0x7fff001feee7 = t393;
    *(uint8_t*)0x7fff001feee6 = t394;
    *(uint8_t*)0x7fff001feee5 = t395;
    *(uint8_t*)0x7fff001feee4 = t396;
    *(uint8_t*)0x7fff001feee3 = t397;
    *(uint8_t*)0x7fff001feee2 = t398;
    *(uint8_t*)0x7fff001feee1 = t399;
    *(uint64_t*)0x7fff001feee0 = v10701;

    // 0x14038d36b: mov qword ptr [rsp + 0x128], r10
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x0;
    *(uint8_t*)0x7fff001feeec = 0x0;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x0;
    *(uint8_t*)0x7fff001feee9 = 0x0;
    *(uint64_t*)0x7fff001feee8 = v10703;

    // 0x14038d373: movups xmmword ptr [rsp + 0x130], xmm4
    *(uint8_t*)0x7fff001feeff = 0x0;
    *(uint8_t*)0x7fff001feefe = 0x0;
    *(uint8_t*)0x7fff001feefd = 0x0;
    *(uint8_t*)0x7fff001feefc = 0x0;
    *(uint8_t*)0x7fff001feefb = 0x0;
    *(uint8_t*)0x7fff001feefa = 0x0;
    *(uint8_t*)0x7fff001feef9 = 0x0;
    *(uint8_t*)0x7fff001feef7 = 0x0;
    *(uint8_t*)0x7fff001feef6 = 0x0;
    *(uint8_t*)0x7fff001feef5 = 0x0;
    *(uint8_t*)0x7fff001feef4 = 0x0;
    *(uint8_t*)0x7fff001feef3 = 0x0;
    *(uint8_t*)0x7fff001feef2 = 0x0;
    *(uint8_t*)0x7fff001feef1 = 0x0;
    *(uint128_t*)0x7fff001feef0 = 0x0;

    // 0x14038d37b: movups xmmword ptr [rsp + 0x140], xmm10
    *(uint8_t*)0x7fff001fef0f = 0x0;
    *(uint8_t*)0x7fff001fef0e = 0x0;
    *(uint8_t*)0x7fff001fef0d = 0x0;
    *(uint8_t*)0x7fff001fef0c = 0x0;
    *(uint8_t*)0x7fff001fef0b = 0x0;
    *(uint8_t*)0x7fff001fef0a = 0x0;
    *(uint8_t*)0x7fff001fef09 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x0;
    *(uint8_t*)0x7fff001fef04 = 0x0;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x0;
    *(uint8_t*)0x7fff001fef01 = 0x0;
    *(uint128_t*)0x7fff001fef00 = 0x0;

    // 0x14038d384: mov qword ptr [rsp + 0x150], rbx
    *(uint8_t*)0x7fff001fef17 = t400;
    *(uint8_t*)0x7fff001fef16 = t401;
    *(uint8_t*)0x7fff001fef15 = t402;
    *(uint8_t*)0x7fff001fef14 = t403;
    *(uint8_t*)0x7fff001fef13 = t404;
    *(uint8_t*)0x7fff001fef12 = t405;
    *(uint8_t*)0x7fff001fef11 = t406;
    *(uint64_t*)0x7fff001fef10 = v11081;

    // 0x14038d38c: mov qword ptr [rsp + 0x158], rdi
    *(uint64_t*)0x7fff001fef18 = v10711;

    // 0x14038d394: movups xmmword ptr [rsp + 0x160], xmm0
    *(uint8_t*)0x7fff001fef2f = 0x0;
    *(uint8_t*)0x7fff001fef2e = 0x0;
    *(uint8_t*)0x7fff001fef2d = 0x0;
    *(uint8_t*)0x7fff001fef2c = 0x0;
    *(uint8_t*)0x7fff001fef2b = 0x0;
    *(uint8_t*)0x7fff001fef2a = 0x0;
    *(uint8_t*)0x7fff001fef29 = 0x0;
    *(uint8_t*)0x7fff001fef27 = 0x0;
    *(uint8_t*)0x7fff001fef26 = 0x0;
    *(uint8_t*)0x7fff001fef25 = 0x0;
    *(uint8_t*)0x7fff001fef24 = 0x0;
    *(uint8_t*)0x7fff001fef23 = 0x0;
    *(uint8_t*)0x7fff001fef22 = 0x0;
    *(uint8_t*)0x7fff001fef21 = 0x0;
    *(uint128_t*)0x7fff001fef20 = 0x0;

    // 0x14038d39c: mov qword ptr [rsp + 0x170], rdx
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x7f;
    *(uint8_t*)0x7fff001fef34 = 0xff;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x1f;
    *(uint8_t*)0x7fff001fef31 = 0xef;
    *(uint64_t*)0x7fff001fef30 = v10715;

    // 0x14038d3a4: movups xmmword ptr [rsp + 0x178], xmm1
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x0;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x0;
    *(uint128_t*)0x7fff001fef38 = 0x0;

    // 0x14038d3ac: movups xmmword ptr [rsp + 0x188], xmm13
    *(uint128_t*)0x7fff001fef48 = 0x0;

    // 0x1400df7b4: mov qword ptr [r12 + 0x198], rcx
    *(uint64_t*)0x7fff001fef60 = v11384;

    // 0x14038efd4: test rax, rax
    *(bytes<0>*)<sym> = v11406;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint128_t*)0x7fff001fed10 = 0x1;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffe80;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint128_t*)0x7fff001fed20 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffe90;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t407;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fed3f = v10802;
    *(uint8_t*)0x7fff001fed3e = v10803;
    *(uint8_t*)0x7fff001fed3d = v10804;
    *(uint8_t*)0x7fff001fed3c = v10805;
    *(uint8_t*)0x7fff001fed3b = v10806;
    *(uint8_t*)0x7fff001fed3a = v10807;
    *(uint8_t*)0x7fff001fed39 = v10808;
    *(uint8_t*)0x7fff001fed37 = v10783;
    *(uint8_t*)0x7fff001fed36 = v10784;
    *(uint8_t*)0x7fff001fed35 = v10785;
    *(uint8_t*)0x7fff001fed34 = v10786;
    *(uint8_t*)0x7fff001fed33 = v10787;
    *(uint8_t*)0x7fff001fed32 = v10788;
    *(uint8_t*)0x7fff001fed31 = v10789;
    *(uint128_t*)0x7fff001fed30 = v11515;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffea0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint128_t*)0x7fff001fed40 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffeb0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t408;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fed5f = v10843;
    *(uint8_t*)0x7fff001fed5e = v10844;
    *(uint8_t*)0x7fff001fed5d = v10845;
    *(uint8_t*)0x7fff001fed5c = v10846;
    *(uint8_t*)0x7fff001fed5b = v10847;
    *(uint8_t*)0x7fff001fed5a = v10848;
    *(uint8_t*)0x7fff001fed59 = v10849;
    *(uint8_t*)0x7fff001fed57 = v10832;
    *(uint8_t*)0x7fff001fed56 = v10833;
    *(uint8_t*)0x7fff001fed55 = v10834;
    *(uint8_t*)0x7fff001fed54 = v10835;
    *(uint8_t*)0x7fff001fed53 = v10836;
    *(uint8_t*)0x7fff001fed52 = v10837;
    *(uint8_t*)0x7fff001fed51 = v10838;
    *(uint128_t*)0x7fff001fed50 = v11592;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffec0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint8_t*)0x7fff001fed68 = 0x0;
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint128_t*)0x7fff001fed60 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffed0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint128_t*)0x7fff001fed70 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffee0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint128_t*)0x7fff001fed80 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffef0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint128_t*)0x7fff001fed90 = 0x200007fff001fefb8;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff00;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint128_t*)0x7fff001feda0 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff10;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x7f;
    *(uint8_t*)0x7fff001fedb4 = 0xff;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x1f;
    *(uint8_t*)0x7fff001fedb1 = 0xef;
    *(uint128_t*)0x7fff001fedb0 = 0x7fff001fef88;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff20;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x1;
    *(uint8_t*)0x7fff001fedcb = 0x40;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x3d;
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint128_t*)0x7fff001fedc0 = 0x140003dc30000000000000000;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff30;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint128_t*)0x7fff001fedd0 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff40;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint128_t*)0x7fff001fede0 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff50;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint128_t*)0x7fff001fedf0 = 0x7fff001fefc00000000000000000;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff60;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t409;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee0f = v11161;
    *(uint8_t*)0x7fff001fee0e = v11162;
    *(uint8_t*)0x7fff001fee0d = v11163;
    *(uint8_t*)0x7fff001fee0c = v11164;
    *(uint8_t*)0x7fff001fee0b = v11165;
    *(uint8_t*)0x7fff001fee0a = v11166;
    *(uint8_t*)0x7fff001fee09 = v11167;
    *(uint8_t*)0x7fff001fee07 = v11150;
    *(uint8_t*)0x7fff001fee06 = v11151;
    *(uint8_t*)0x7fff001fee05 = v11152;
    *(uint8_t*)0x7fff001fee04 = v11153;
    *(uint8_t*)0x7fff001fee03 = v11154;
    *(uint8_t*)0x7fff001fee02 = v11155;
    *(uint8_t*)0x7fff001fee01 = v11156;
    *(uint128_t*)0x7fff001fee00 = v12011;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff70;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint128_t*)0x7fff001fee10 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff80;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t410;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee2f = v11202;
    *(uint8_t*)0x7fff001fee2e = v11203;
    *(uint8_t*)0x7fff001fee2d = v11204;
    *(uint8_t*)0x7fff001fee2c = v11205;
    *(uint8_t*)0x7fff001fee2b = v11206;
    *(uint8_t*)0x7fff001fee2a = v11207;
    *(uint8_t*)0x7fff001fee29 = v11208;
    *(uint8_t*)0x7fff001fee27 = v11183;
    *(uint8_t*)0x7fff001fee26 = v11184;
    *(uint8_t*)0x7fff001fee25 = v11185;
    *(uint8_t*)0x7fff001fee24 = v11186;
    *(uint8_t*)0x7fff001fee23 = v11187;
    *(uint8_t*)0x7fff001fee22 = v11188;
    *(uint8_t*)0x7fff001fee21 = v11189;
    *(uint128_t*)0x7fff001fee20 = v12088;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff90;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x0;
    *(uint8_t*)0x7fff001fee3b = 0x0;
    *(uint8_t*)0x7fff001fee3a = 0x0;
    *(uint8_t*)0x7fff001fee39 = 0x0;
    *(uint8_t*)0x7fff001fee37 = 0x0;
    *(uint8_t*)0x7fff001fee36 = 0x0;
    *(uint8_t*)0x7fff001fee35 = 0x0;
    *(uint8_t*)0x7fff001fee34 = 0x0;
    *(uint8_t*)0x7fff001fee33 = 0x0;
    *(uint8_t*)0x7fff001fee32 = 0x0;
    *(uint8_t*)0x7fff001fee31 = 0x0;
    *(uint128_t*)0x7fff001fee30 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffa0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint8_t*)0x7fff001fee47 = 0x0;
    *(uint8_t*)0x7fff001fee46 = 0x0;
    *(uint8_t*)0x7fff001fee45 = 0x0;
    *(uint8_t*)0x7fff001fee44 = 0x0;
    *(uint8_t*)0x7fff001fee43 = 0x0;
    *(uint8_t*)0x7fff001fee42 = 0x0;
    *(uint8_t*)0x7fff001fee41 = 0x0;
    *(uint128_t*)0x7fff001fee40 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffb0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t411;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee5f = v11262;
    *(uint8_t*)0x7fff001fee5e = v11263;
    *(uint8_t*)0x7fff001fee5d = v11264;
    *(uint8_t*)0x7fff001fee5c = v11265;
    *(uint8_t*)0x7fff001fee5b = v11266;
    *(uint8_t*)0x7fff001fee5a = v11267;
    *(uint8_t*)0x7fff001fee59 = v11268;
    *(uint8_t*)0x7fff001fee57 = v11243;
    *(uint8_t*)0x7fff001fee56 = v11244;
    *(uint8_t*)0x7fff001fee55 = v11245;
    *(uint8_t*)0x7fff001fee54 = v11246;
    *(uint8_t*)0x7fff001fee53 = v11247;
    *(uint8_t*)0x7fff001fee52 = v11248;
    *(uint8_t*)0x7fff001fee51 = v11249;
    *(uint128_t*)0x7fff001fee50 = v12203;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffc0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee6f = 0x0;
    *(uint8_t*)0x7fff001fee6e = 0x0;
    *(uint8_t*)0x7fff001fee6d = 0x0;
    *(uint8_t*)0x7fff001fee6c = 0x0;
    *(uint8_t*)0x7fff001fee6b = 0x0;
    *(uint8_t*)0x7fff001fee6a = 0x0;
    *(uint8_t*)0x7fff001fee69 = 0x0;
    *(uint8_t*)0x7fff001fee67 = 0x0;
    *(uint8_t*)0x7fff001fee66 = 0x0;
    *(uint8_t*)0x7fff001fee65 = 0x7f;
    *(uint8_t*)0x7fff001fee64 = 0xff;
    *(uint8_t*)0x7fff001fee63 = 0x0;
    *(uint8_t*)0x7fff001fee62 = 0x1f;
    *(uint8_t*)0x7fff001fee61 = 0xef;
    *(uint128_t*)0x7fff001fee60 = 0x7fff001fefe0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffd0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x0;
    *(uint8_t*)0x7fff001fee74 = 0x0;
    *(uint8_t*)0x7fff001fee73 = 0x0;
    *(uint8_t*)0x7fff001fee72 = 0x0;
    *(uint8_t*)0x7fff001fee71 = 0x0;
    *(uint128_t*)0x7fff001fee70 = 0x7fff001fefb80000000000000000;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffe0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee87 = 0x0;
    *(uint8_t*)0x7fff001fee86 = 0x0;
    *(uint8_t*)0x7fff001fee85 = 0x0;
    *(uint8_t*)0x7fff001fee84 = 0x0;
    *(uint8_t*)0x7fff001fee83 = 0x0;
    *(uint8_t*)0x7fff001fee82 = 0x0;
    *(uint8_t*)0x7fff001fee81 = 0x0;
    *(uint128_t*)0x7fff001fee80 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffff0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee9f = 0x0;
    *(uint8_t*)0x7fff001fee9e = 0x0;
    *(uint8_t*)0x7fff001fee9d = 0x0;
    *(uint8_t*)0x7fff001fee9c = 0x0;
    *(uint8_t*)0x7fff001fee9b = 0x0;
    *(uint8_t*)0x7fff001fee9a = 0x0;
    *(uint8_t*)0x7fff001fee99 = 0x0;
    *(uint8_t*)0x7fff001fee97 = 0x0;
    *(uint8_t*)0x7fff001fee96 = 0x0;
    *(uint8_t*)0x7fff001fee95 = 0x0;
    *(uint8_t*)0x7fff001fee94 = 0x0;
    *(uint8_t*)0x7fff001fee93 = 0x0;
    *(uint8_t*)0x7fff001fee92 = 0x0;
    *(uint8_t*)0x7fff001fee91 = 0x0;
    *(uint128_t*)0x7fff001fee90 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1417c3189: push rbp
    *(uint8_t*)0x7fff001fed07 = t393;
    *(uint8_t*)0x7fff001fed06 = t394;
    *(uint8_t*)0x7fff001fed05 = t395;
    *(uint8_t*)0x7fff001fed04 = t396;
    *(uint8_t*)0x7fff001fed03 = t397;
    *(uint8_t*)0x7fff001fed02 = t398;
    *(uint8_t*)0x7fff001fed01 = t399;
    *(uint64_t*)0x7fff001fed00 = v10701;

    // 0x1417c31ed: mov qword ptr [r9 - 8], r11
    *(uint8_t*)0x7fff001fef87 = t412;
    *(uint8_t*)0x7fff001fef86 = t413;
    *(uint8_t*)0x7fff001fef85 = t414;
    *(uint8_t*)0x7fff001fef84 = t415;
    *(uint8_t*)0x7fff001fef83 = t416;
    *(uint8_t*)0x7fff001fef82 = t417;
    *(uint8_t*)0x7fff001fef81 = t418;
    *(uint64_t*)0x7fff001fef80 = v12443;

    // 0x1417c31f1: mov qword ptr [r9 - 0x10], rdi
    *(uint8_t*)0x7fff001fef7f = t419;
    *(uint8_t*)0x7fff001fef7e = t420;
    *(uint8_t*)0x7fff001fef7d = t421;
    *(uint8_t*)0x7fff001fef7c = t422;
    *(uint8_t*)0x7fff001fef7b = t423;
    *(uint8_t*)0x7fff001fef7a = t424;
    *(uint8_t*)0x7fff001fef79 = t425;
    *(uint64_t*)0x7fff001fef78 = v12431;

    // 0x1417c31f5: mov qword ptr [r9 - 0x18], r10
    *(uint8_t*)0x7fff001fef77 = t426;
    *(uint8_t*)0x7fff001fef76 = t427;
    *(uint8_t*)0x7fff001fef75 = t428;
    *(uint8_t*)0x7fff001fef74 = t429;
    *(uint8_t*)0x7fff001fef73 = t430;
    *(uint8_t*)0x7fff001fef72 = t431;
    *(uint8_t*)0x7fff001fef71 = t432;
    *(uint64_t*)0x7fff001fef70 = v12441;

    // 0x1417c31f9: mov qword ptr [r9 - 0x20], rsi
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x60;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x4;
    *(uint64_t*)0x7fff001fef68 = v12429;

    // 0x1417c31fd: mov qword ptr [r9 - 0x28], r8
    *(uint8_t*)0x7fff001fef67 = 0x0;
    *(uint8_t*)0x7fff001fef66 = 0x0;
    *(uint8_t*)0x7fff001fef65 = 0x7f;
    *(uint8_t*)0x7fff001fef64 = 0xff;
    *(uint8_t*)0x7fff001fef63 = 0x0;
    *(uint8_t*)0x7fff001fef62 = 0x1f;
    *(uint8_t*)0x7fff001fef61 = 0xef;
    *(uint64_t*)0x7fff001fef60 = v12433;

    // 0x1417c3201: mov qword ptr [r9 - 0x30], r13
    *(uint8_t*)0x7fff001fef5f = 0x0;
    *(uint8_t*)0x7fff001fef5e = 0x0;
    *(uint8_t*)0x7fff001fef5d = 0x7f;
    *(uint8_t*)0x7fff001fef5c = 0xff;
    *(uint8_t*)0x7fff001fef5b = 0x0;
    *(uint8_t*)0x7fff001fef5a = 0x1f;
    *(uint8_t*)0x7fff001fef59 = 0xef;
    *(uint64_t*)0x7fff001fef58 = v12449;

    // 0x1417c3205: mov qword ptr [r9 - 0x38], r14
    *(uint8_t*)0x7fff001fef57 = t433;
    *(uint8_t*)0x7fff001fef56 = t434;
    *(uint8_t*)0x7fff001fef55 = t435;
    *(uint8_t*)0x7fff001fef54 = t436;
    *(uint8_t*)0x7fff001fef53 = t437;
    *(uint8_t*)0x7fff001fef52 = t438;
    *(uint8_t*)0x7fff001fef51 = t439;
    *(uint64_t*)0x7fff001fef50 = v12445;

    // 0x1417c3209: mov qword ptr [r9 - 0x40], r15
    *(uint8_t*)0x7fff001fef4f = t440;
    *(uint8_t*)0x7fff001fef4e = t441;
    *(uint8_t*)0x7fff001fef4d = t442;
    *(uint8_t*)0x7fff001fef4c = t443;
    *(uint8_t*)0x7fff001fef4b = t444;
    *(uint8_t*)0x7fff001fef4a = t445;
    *(uint8_t*)0x7fff001fef49 = t446;
    *(uint64_t*)0x7fff001fef48 = v12447;

    // 0x1417c320d: mov byte ptr [r9 - 0x81], bl
    *(uint8_t*)0x7fff001fef07 = 0x0;

    // 0x1417c3214: mov qword ptr [r9 - 0x70], rbp
    *(uint8_t*)0x7fff001fef1f = 0x0;
    *(uint8_t*)0x7fff001fef1e = 0x0;
    *(uint8_t*)0x7fff001fef1d = 0x7f;
    *(uint8_t*)0x7fff001fef1c = 0xff;
    *(uint8_t*)0x7fff001fef1b = 0x0;
    *(uint8_t*)0x7fff001fef1a = 0x1f;
    *(uint8_t*)0x7fff001fef19 = 0xef;
    *(uint64_t*)0x7fff001fef18 = v12451;

    // 0x1417c321c: mov qword ptr [r9 - 0x48], 0xeacc8e7
    *(uint8_t*)0x7fff001fef47 = 0x0;
    *(uint8_t*)0x7fff001fef46 = 0x0;
    *(uint8_t*)0x7fff001fef45 = 0x0;
    *(uint8_t*)0x7fff001fef44 = 0x0;
    *(uint8_t*)0x7fff001fef43 = 0xe;
    *(uint8_t*)0x7fff001fef42 = 0xac;
    *(uint8_t*)0x7fff001fef41 = 0xc8;
    *(uint64_t*)0x7fff001fef40 = 0xeacc8e7;

    // 0x1417c3224: mov qword ptr [rcx + 0x373f55], rsi
    *(uint8_t*)0x140377d1f = 0x0;
    *(uint8_t*)0x140377d1e = 0x0;
    *(uint8_t*)0x140377d1d = 0x7f;
    *(uint8_t*)0x140377d1c = 0xff;
    *(uint8_t*)0x140377d1b = 0x0;
    *(uint8_t*)0x140377d1a = 0x1f;
    *(uint8_t*)0x140377d19 = 0xef;
    *(uint64_t*)0x140377d18 = v12556;

    // 0x1417c3232: mov qword ptr [r9 - 0xb0], rdi
    *(uint8_t*)0x7fff001feedf = 0x0;
    *(uint8_t*)0x7fff001feede = 0x0;
    *(uint8_t*)0x7fff001feedd = 0x0;
    *(uint8_t*)0x7fff001feedc = 0x1;
    *(uint8_t*)0x7fff001feedb = 0x40;
    *(uint8_t*)0x7fff001feeda = 0x1b;
    *(uint8_t*)0x7fff001feed9 = 0x8;
    *(uint64_t*)0x7fff001feed8 = v12580;

    // 0x1417c3246: mov qword ptr [r12], rdi
    *(uint8_t*)0x7fff001fed17 = t447;
    *(uint8_t*)0x7fff001fed16 = t448;
    *(uint8_t*)0x7fff001fed15 = t449;
    *(uint8_t*)0x7fff001fed14 = t450;
    *(uint8_t*)0x7fff001fed13 = t451;
    *(uint8_t*)0x7fff001fed12 = t452;
    *(uint8_t*)0x7fff001fed11 = t453;
    *(uint64_t*)0x7fff001fed10 = v12595;

    // 0x1417c324a: mov qword ptr [r12 + 0x80], rdx
    *(uint8_t*)0x7fff001fed97 = t454;
    *(uint8_t*)0x7fff001fed96 = t455;
    *(uint8_t*)0x7fff001fed95 = t456;
    *(uint8_t*)0x7fff001fed94 = t457;
    *(uint8_t*)0x7fff001fed93 = t458;
    *(uint8_t*)0x7fff001fed92 = t459;
    *(uint8_t*)0x7fff001fed91 = t460;
    *(uint64_t*)0x7fff001fed90 = v12427;

    // 0x1417c3252: mov qword ptr [r12 + 0xe8], rsi
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x7f;
    *(uint8_t*)0x7fff001fedfc = 0xff;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x1f;
    *(uint8_t*)0x7fff001fedf9 = 0xef;
    *(uint64_t*)0x7fff001fedf8 = v12556;

    // 0x1417c325a: mov qword ptr [r12 + 0x118], rax
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v12425;

    // 0x1417c3262: mov qword ptr [r12 + 0x168], 0x13880
    *(uint8_t*)0x7fff001fee7f = 0x0;
    *(uint8_t*)0x7fff001fee7e = 0x0;
    *(uint8_t*)0x7fff001fee7d = 0x0;
    *(uint8_t*)0x7fff001fee7c = 0x0;
    *(uint8_t*)0x7fff001fee7b = 0x0;
    *(uint8_t*)0x7fff001fee7a = 0x1;
    *(uint8_t*)0x7fff001fee79 = 0x38;
    *(uint64_t*)0x7fff001fee78 = 0x13880;

    // 0x14044bafc: call 0x14038d3d8
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x1;
    *(uint8_t*)0x7fff001fed0b = 0x40;
    *(uint8_t*)0x7fff001fed0a = 0x44;
    *(uint8_t*)0x7fff001fed09 = 0xbb;
    *(uint64_t*)0x7fff001fed08 = 0x14044bb01;

    // 0x14044bb09: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x1;
    *(uint8_t*)0x7fff001feecb = 0x40;
    *(uint8_t*)0x7fff001feeca = 0x44;
    *(uint8_t*)0x7fff001feec9 = 0xbb;
    *(uint64_t*)0x7fff001feec8 = 0x14044bb0d;

    // 0x1401b087e: push rsi
    *(uint8_t*)0x7fff001feec7 = t461;
    *(uint8_t*)0x7fff001feec6 = t462;
    *(uint8_t*)0x7fff001feec5 = t463;
    *(uint8_t*)0x7fff001feec4 = t464;
    *(uint8_t*)0x7fff001feec3 = t465;
    *(uint8_t*)0x7fff001feec2 = t466;
    *(uint8_t*)0x7fff001feec1 = t467;
    *(uint64_t*)0x7fff001feec0 = v12703;

    // 0x1401b087f: push rdi
    *(uint8_t*)0x7fff001feebf = 0x0;
    *(uint8_t*)0x7fff001feebe = 0x0;
    *(uint8_t*)0x7fff001feebd = 0x7f;
    *(uint8_t*)0x7fff001feebc = 0xff;
    *(uint8_t*)0x7fff001feebb = 0x0;
    *(uint8_t*)0x7fff001feeba = 0x1f;
    *(uint8_t*)0x7fff001feeb9 = 0xef;
    *(uint64_t*)0x7fff001feeb8 = v12735;

    // 0x1401b0880: push rbx
    *(uint8_t*)0x7fff001feeb7 = t468;
    *(uint8_t*)0x7fff001feeb6 = t469;
    *(uint8_t*)0x7fff001feeb5 = t470;
    *(uint8_t*)0x7fff001feeb4 = t471;
    *(uint8_t*)0x7fff001feeb3 = t472;
    *(uint8_t*)0x7fff001feeb2 = t473;
    *(uint8_t*)0x7fff001feeb1 = t474;
    *(uint64_t*)0x7fff001feeb0 = v12733;

    // 0x1401b090a: call r9
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x0;
    *(uint8_t*)0x7fff001fee8c = 0x1;
    *(uint8_t*)0x7fff001fee8b = 0x40;
    *(uint8_t*)0x7fff001fee8a = 0x1b;
    *(uint8_t*)0x7fff001fee89 = 0x9;
    *(uint64_t*)0x7fff001fee88 = 0x1401b090d;

    // 0x752966d3967fc5be: add byte ptr [rax], al
    *(uint8_t*)0x1a46dd850f8d1574 = t475;
    *(uint8_t*)0x1a46dd850f8d1574 = t475;

    // 0x752966d3967fc5c0: add byte ptr [rax], al
    *(uint8_t*)0x1a46dd850f8d1574 = t476;
    *(uint8_t*)0x1a46dd850f8d1574 = t476;

    // 0x752966d3967fc5c2: add byte ptr [rax], al
    *(uint8_t*)0x1a46dd850f8d1574 = t477;
    *(uint8_t*)0x1a46dd850f8d1574 = t477;

    // 0x752966d3967fc5c4: add byte ptr [rax], al
    *(uint8_t*)0x1a46dd850f8d1574 = t478;
    *(uint8_t*)0x1a46dd850f8d1574 = t478;

    // 0x752966d3967fc5c6: add byte ptr [rax], al
    *(uint8_t*)0x1a46dd850f8d1574 = t479;
    *(uint8_t*)0x1a46dd850f8d1574 = t479;

    // 0x752966d3967fc5c8: add byte ptr [rax], al
    *(uint8_t*)0x1a46dd850f8d1574 = t480;
    *(uint8_t*)0x1a46dd850f8d1574 = t480;

    // 0x752966d3967fc5ca: add byte ptr [rax], al
    *(uint8_t*)0x1a46dd850f8d1574 = t481;
    *(uint8_t*)0x1a46dd850f8d1574 = t481;

    // 0x752966d3967fc5cc: add byte ptr [rax], al
    *(uint8_t*)0x1a46dd850f8d1574 = t482;
    *(uint8_t*)0x1a46dd850f8d1574 = t482;

    // 0x752966d3967fc5ce: add byte ptr [rax], al
    *(uint8_t*)0x1a46dd850f8d1574 = t483;
    *(uint8_t*)0x1a46dd850f8d1574 = t483;

    // 0x752966d3967fc5d0: add byte ptr [rax], al
    *(uint8_t*)0x1a46dd850f8d1574 = t484;
    *(uint8_t*)0x1a46dd850f8d1574 = t484;

    // 0x752966d3967fc5d2: add byte ptr [rax], al
    *(uint8_t*)0x1a46dd850f8d1574 = t485;
    *(uint8_t*)0x1a46dd850f8d1574 = t485;

    // 0x752966d3967fc5d4: add byte ptr [rax], al
    *(uint8_t*)0x1a46dd850f8d1574 = t486;
    *(uint8_t*)0x1a46dd850f8d1574 = t486;

    // 0x752966d3967fc5d6: add byte ptr [rax], al
    *(uint8_t*)0x1a46dd850f8d1574 = t487;
    *(uint8_t*)0x1a46dd850f8d1574 = t487;

    // 0x752966d3967fc5d8: add byte ptr [rax], al
    *(uint8_t*)0x1a46dd850f8d1574 = t488;
    *(uint8_t*)0x1a46dd850f8d1574 = t488;

    // 0x752966d3967fc5da: add byte ptr [rax], al
    *(uint8_t*)0x1a46dd850f8d1574 = t489;
    *(uint8_t*)0x1a46dd850f8d1574 = t489;

    // 0x752966d3967fc5dc: add byte ptr [rax], al
    *(uint8_t*)0x1a46dd850f8d1574 = t490;
    *(uint8_t*)0x1a46dd850f8d1574 = t490;

    // 0x752966d3967fc5de: add byte ptr [rax], al
    *(uint8_t*)0x1a46dd850f8d1574 = t491;
    *(uint8_t*)0x1a46dd850f8d1574 = t491;

    // 0x752966d3967fc5e0: add byte ptr [rax], al
    *(uint8_t*)0x1a46dd850f8d1574 = t492;
    *(uint8_t*)0x1a46dd850f8d1574 = t492;

    // 0x752966d3967fc5e2: add byte ptr [rax], al
    *(uint8_t*)0x1a46dd850f8d1574 = t493;
    *(uint8_t*)0x1a46dd850f8d1574 = t493;

    // 0x752966d3967fc5e4: add byte ptr [rax], al
    *(uint8_t*)0x1a46dd850f8d1574 = t494;
    *(uint8_t*)0x1a46dd850f8d1574 = t494;

    // 0x752966d3967fc5e6: add byte ptr [rax], al
    *(uint8_t*)0x1a46dd850f8d1574 = t495;
    *(uint8_t*)0x1a46dd850f8d1574 = t495;

    // 0x752966d3967fc5e8: add byte ptr [rax], al
    *(uint8_t*)0x1a46dd850f8d1574 = t496;
    *(uint8_t*)0x1a46dd850f8d1574 = t496;

    // 0x752966d3967fc5ea: add byte ptr [rax], al
    *(uint8_t*)0x1a46dd850f8d1574 = t497;
    *(uint8_t*)0x1a46dd850f8d1574 = t497;

    // 0x752966d3967fc5ec: add byte ptr [rax], al
    *(uint8_t*)0x1a46dd850f8d1574 = t498;
    *(uint8_t*)0x1a46dd850f8d1574 = t498;

    // 0x752966d3967fc5ee: add byte ptr [rax], al
    *(uint8_t*)0x1a46dd850f8d1574 = t499;
    *(uint8_t*)0x1a46dd850f8d1574 = t499;

    // 0x752966d3967fc5f0: add byte ptr [rax], al
    *(uint8_t*)0x1a46dd850f8d1574 = t500;
    *(uint8_t*)0x1a46dd850f8d1574 = t500;

    // 0x752966d3967fc5f2: add byte ptr [rax], al
    *(uint8_t*)0x1a46dd850f8d1574 = t501;
    *(uint8_t*)0x1a46dd850f8d1574 = t501;

    // 0x752966d3967fc5f4: add byte ptr [rax], al
    *(uint8_t*)0x1a46dd850f8d1574 = t502;
    *(uint8_t*)0x1a46dd850f8d1574 = t502;

    // 0x752966d3967fc5f6: add byte ptr [rax], al
    *(uint8_t*)0x1a46dd850f8d1574 = t503;
    *(uint8_t*)0x1a46dd850f8d1574 = t503;

    // 0x752966d3967fc5f8: add byte ptr [rax], al
    *(uint8_t*)0x1a46dd850f8d1574 = t504;
    *(uint8_t*)0x1a46dd850f8d1574 = t504;

    // 0x752966d3967fc5fa: add byte ptr [rax], al
    *(uint8_t*)0x1a46dd850f8d1574 = t505;
    *(uint8_t*)0x1a46dd850f8d1574 = t505;

    // 0x752966d3967fc5fc: add byte ptr [rax], al
    *(uint8_t*)0x1a46dd850f8d1574 = t506;
    *(uint8_t*)0x1a46dd850f8d1574 = t506;

    // 0x752966d3967fc5fe: add byte ptr [rax], al
    *(uint8_t*)0x1a46dd850f8d1574 = t507;
    *(uint8_t*)0x1a46dd850f8d1574 = t507;

    // 0x752966d3967fc600: add byte ptr [rax], al
    *(uint8_t*)0x1a46dd850f8d1574 = t508;
    *(uint8_t*)0x1a46dd850f8d1574 = t508;

    // 0x752966d3967fc602: add byte ptr [rax], al
    *(uint8_t*)0x1a46dd850f8d1574 = t509;
    *(uint8_t*)0x1a46dd850f8d1574 = t509;

    // 0x752966d3967fc604: add byte ptr [rax], al
    *(uint8_t*)0x1a46dd850f8d1574 = t510;
    *(uint8_t*)0x1a46dd850f8d1574 = t510;

    // 0x752966d3967fc606: add byte ptr [rax], al
    *(uint8_t*)0x1a46dd850f8d1574 = t511;
    *(uint8_t*)0x1a46dd850f8d1574 = t511;

    // 0x752966d3967fc608: add byte ptr [rax], al
    *(uint8_t*)0x1a46dd850f8d1574 = t512;
    *(uint8_t*)0x1a46dd850f8d1574 = t512;

    // 0x752966d3967fc60a: add byte ptr [rax], al
    *(uint8_t*)0x1a46dd850f8d1574 = t513;
    *(uint8_t*)0x1a46dd850f8d1574 = t513;

    // 0x752966d3967fc60c: add byte ptr [rax], al
    *(uint8_t*)0x1a46dd850f8d1574 = t514;
    *(uint8_t*)0x1a46dd850f8d1574 = t514;

    // 0x752966d3967fc60e: add byte ptr [rax], al
    *(uint8_t*)0x1a46dd850f8d1574 = t515;
    *(uint8_t*)0x1a46dd850f8d1574 = t515;
```
