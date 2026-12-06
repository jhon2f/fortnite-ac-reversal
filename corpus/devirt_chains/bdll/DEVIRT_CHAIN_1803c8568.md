# Devirtualized pseudocode — chain bdll_1803c8568

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803c8568` |
| seed | `0xff24816cb517e455` |
| insns_emulated | `4000` |
| expected_insns | `1806` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xc81c892fb47dd31e` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1704 |
| raw mem_writes | 5973 |
| stmts after lifting | 3593 |
| constant-only writes before fold | 2262 |
| constant-only writes after fold  | 2262 |
| byte-stores coalesced | 195 |
| stmts killed by DCE | 1436 |
| CSE duplicate RHS avoided | 71 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 2.81 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fef98
   rip = 0xc81c892fb47dd320
```

## CSE common sub-expressions

```
    t1 = (v7339 & v7341)
    t2 = (0x10 + v7337)
    t3 = (v7350 & v7341)
    t4 = (v7359 >> 0x2a)
    t5 = zext<?>(v7387)
    t6 = (v7388 << 0x2a)
    t7 = (v7396 | v7352)
    t8 = (v7421 - v7261)
    t9 = (v7442 - zext<?>(v7425))
   t10 = (v7444 - zext<?>(v7465))
   t11 = (v7317 + v7483)
   t12 = (v7479 + zext<?>(v7489))
   t13 = -(v7483)
   t14 = -((v7479 + zext<?>(v7563)))
   t15 = (v7581 + v7487)
   t16 = ((v7577 + v7495) + zext<?>(v7587))
   t17 = concat(extract<63:8>(v7604), 0x4e)
   t18 = zext<?>(v7772)
   t19 = zext<?>(v7855)
   t20 = zext<?>(v7913)
   t21 = zext<?>(v8058)
   t22 = zext<?>(v8164)
   t23 = concat(extract<63:8>(v7604), 0xd2)
   t24 = zext<?>(v8286)
   t25 = zext<?>(v8342)
   t26 = zext<?>(v8518)
   t27 = zext<?>(v8628)
   t28 = zext<?>(v8738)
   t29 = (v8847 ^ v8843)
   t30 = (v8849 * v8843)
   t31 = (v8860 >> 0x3c)
   t32 = zext<?>(v8899)
   t33 = (v8892 >> (zext<64>(extract<7:0>(v8862)) & 0x3f))
   t34 = (v8902 ^ v8856)
   t35 = (v8921 * v8843)
   t36 = (v8934 ^ v8932)
   t37 = (v8936 * v8932)
   t38 = (v8947 >> 0x3c)
   t39 = zext<?>(v8967)
   t40 = (v8960 >> (zext<64>(extract<7:0>(v8949)) & 0x3f))
   t41 = (v8970 ^ v8943)
   t42 = (v8977 * v8932)
   t43 = (v8984 ^ v8928)
   t44 = (v8995 ^ v8988)
   t45 = (v9019 ^ v9017)
   t46 = (v9021 * v9017)
   t47 = (v9032 >> 0x3c)
   t48 = zext<?>(v9052)
   t49 = (v9045 >> (zext<64>(extract<7:0>(v9034)) & 0x3f))
   t50 = (v9055 ^ v9028)
   t51 = (v9062 * v9017)
   t52 = (v9069 ^ v8928)
   t53 = (v9080 ^ v9073)
   t54 = (v9138 | v9082)
   t55 = concat(0x0, ((v9145 == 1) ? 0x1 : 0x0))
   t56 = (v9151 ^ v9149)
   t57 = (v9155 * v9149)
   t58 = (v9166 >> 0x3c)
   t59 = zext<?>(v9186)
   t60 = (v9179 >> (zext<64>(extract<7:0>(v9168)) & 0x3f))
   t61 = (v9189 ^ v9162)
   t62 = (v9213 * v9149)
   t63 = concat(0x0, (((v9145 == 1) ? 0x1 : 0x0) & 0x1))
   t64 = (v9220 ^ v8928)
   t65 = (v9238 ^ v9231)
   t66 = concat(0x0, ((v9252 == 1) ? 0x1 : 0x0))
   t67 = (v9271 ^ v9269)
   t68 = (v9273 * v9269)
   t69 = (v9284 >> 0x3c)
   t70 = zext<?>(v9304)
   t71 = (v9297 >> (zext<64>(extract<7:0>(v9286)) & 0x3f))
   t72 = zext<?>(v9315)
   t73 = zext<?>(v9318)
   t74 = (v9307 ^ v9280)
   t75 = (v9337 * v9269)
   t76 = (v9344 ^ v8928)
   t77 = (v9348 - v8913)
   t78 = (v9355 - v9134)
   t79 = (v9395 + v9387)
   t80 = (v9397 * v9319)
   t81 = (v9374 + v9519)
   t82 = (v9534 + v8913)
   t83 = (v9544 - v9536)
   t84 = (v9896 - v9519)
   t85 = (v9904 - v9567)
   t86 = (v9920 + v9912)
   t87 = (v9536 + v7623)
   t88 = (v9930 + v9567)
   t89 = (v9946 + v9938)
   t90 = (v9990 | v8997)
   t91 = (v10001 - v9999)
   t92 = (v9992 | v9082)
   t93 = concat(extract<63:8>(v10020), ((v10025 == 0) ? 0x1 : 0x0))
   t94 = concat(0x0, ((v10025 == 0) ? 0x1 : 0x0))
   t95 = zext<?>(v10132)
   t96 = zext<?>(v10135)
   t97 = (v10136 | v10018)
   t98 = (v10143 * v10003)
   t99 = (v10150 + v9999)
  t100 = (v10173 - v10166)
  t101 = (v10183 + v10175)
  t102 = (v10185 - v10238)
  t103 = (v10307 - v10303)
  t104 = (v10315 * v10323)
  t105 = (v10362 - v10325)
  t106 = (v10378 + v10370)
  t107 = (v10404 + v10325)
  t108 = (v10420 + v10412)
  t109 = (v10422 + v10441)
  t110 = (v10491 - v10493)
  t111 = (v10503 | v10323)
  t112 = (v10510 * v10495)
  t113 = (v10517 + v10493)
  t114 = zext<?>(v10750)
  t115 = zext<?>(v10795)
  t116 = zext<?>(v10835)
  t117 = (v10900 + zext<?>(v10894))
  t118 = (v10902 - zext<?>(v10912))
  t119 = (v10819 + v10952)
  t120 = (v10937 + zext<?>(v10958))
  t121 = -(v10952)
  t122 = -((v10937 + zext<?>(v10989)))
  t123 = (v10987 + v10755)
  t124 = ((v10995 + v10776) + zext<?>(v11016))
  t125 = (v11022 * v11043)
  t126 = (v11014 * v11043)
  t127 = (v10956 + v11049)
  t128 = ((v10964 + v11045) + zext<?>(v11055))
  t129 = -((v10937 + zext<?>(v11157)))
  t130 = (v11155 - v11049)
  t131 = (v11163 - (v11045 + zext<?>(v11173)))
  t132 = (v11191 + v11053)
  t133 = ((v11187 + v11061) + zext<?>(v11197))
  t134 = (v11295 | v11302)
  t135 = (v11285 * v11304)
  t136 = -(v11311)
  t137 = (v11345 + v11311)
  t138 = (v11353 + v11341)
  t139 = -(zext<?>(v11454))
  t140 = (v11462 - zext<?>(v11490))
  t141 = (v11506 + zext<?>(v11516))
  t142 = -(v11510)
  t143 = -((v11506 + zext<?>(v11543)))
  t144 = (v11551 + zext<?>(v11563))
  t145 = (v11571 * v11302)
  t146 = (v11561 * v11302)
  t147 = (v11514 + v11583)
  t148 = ((v11522 + v11579) + zext<?>(v11589))
  t149 = (v11541 - v11583)
  t150 = (v11551 - (v11579 + zext<?>(v11605)))
  t151 = (v11623 + v11587)
  t152 = ((v11619 + v11595) + zext<?>(v11629))
  t153 = (v11835 * v11302)
  t154 = (v11825 - v11843)
  t155 = (v11855 + v11847)
  t156 = (v11847 - v11865)
  t157 = (v11877 + v11869)
  t158 = (v11915 + v11843)
  t159 = (v11923 + v11865)
  t160 = (v11947 + v11939)
  t161 = (v11949 + v9971)
  t162 = zext<?>(v12039)
  t163 = zext<?>(v12050)
  t164 = (v12157 * v12155)
  t165 = (v12163 >> 0x20)
  t166 = (v12172 >> 0x3c)
  t167 = (v12165 >> (zext<64>(extract<7:0>(v12174)) & 0x3f))
  t168 = (v12181 ^ v12159)
  t169 = (v12188 * v12155)
  t170 = (v12195 ^ v12153)
  t171 = (v12206 * v12199)
  t172 = -(v12208)
  t173 = (v12224 * v12199)
  t174 = -(v12226)
  t175 = (v12242 * v12199)
  t176 = -(v12244)
  t177 = (v12260 * v12199)
  t178 = -(v12262)
  t179 = (v12278 * v12199)
  t180 = (v12284 ^ v12153)
  t181 = (v12286 ^ v12280)
  t182 = (v12300 * v12199)
  t183 = (v12306 - v12302)
  t184 = extract<63:56>(v2059)
  t185 = extract<55:48>(v2059)
  t186 = extract<47:40>(v2059)
  t187 = extract<39:32>(v2059)
  t188 = extract<31:24>(v2059)
  t189 = extract<23:16>(v2059)
  t190 = extract<15:8>(v2059)
  t191 = extract<63:56>(v2050)
  t192 = extract<55:48>(v2050)
  t193 = extract<47:40>(v2050)
  t194 = extract<39:32>(v2050)
  t195 = extract<31:24>(v2050)
  t196 = extract<23:16>(v2050)
  t197 = extract<15:8>(v2050)
  t198 = extract<63:56>(v2056)
  t199 = extract<55:48>(v2056)
  t200 = extract<47:40>(v2056)
  t201 = extract<39:32>(v2056)
  t202 = extract<31:24>(v2056)
  t203 = extract<23:16>(v2056)
  t204 = extract<15:8>(v2056)
  t205 = extract<63:56>(v2048)
  t206 = extract<55:48>(v2048)
  t207 = extract<47:40>(v2048)
  t208 = extract<39:32>(v2048)
  t209 = extract<31:24>(v2048)
  t210 = extract<23:16>(v2048)
  t211 = extract<15:8>(v2048)
  t212 = extract<63:56>(v2049)
  t213 = extract<55:48>(v2049)
  t214 = extract<47:40>(v2049)
  t215 = extract<39:32>(v2049)
  t216 = extract<31:24>(v2049)
  t217 = extract<23:16>(v2049)
  t218 = extract<15:8>(v2049)
  t219 = extract<63:56>(v2055)
  t220 = extract<55:48>(v2055)
  t221 = extract<47:40>(v2055)
  t222 = extract<39:32>(v2055)
  t223 = extract<31:24>(v2055)
  t224 = extract<23:16>(v2055)
  t225 = extract<15:8>(v2055)
  t226 = extract<63:56>(v2054)
  t227 = extract<55:48>(v2054)
  t228 = extract<47:40>(v2054)
  t229 = extract<39:32>(v2054)
  t230 = extract<31:24>(v2054)
  t231 = extract<23:16>(v2054)
  t232 = extract<15:8>(v2054)
  t233 = extract<63:56>(v2051)
  t234 = extract<55:48>(v2051)
  t235 = extract<47:40>(v2051)
  t236 = extract<39:32>(v2051)
  t237 = extract<31:24>(v2051)
  t238 = extract<23:16>(v2051)
  t239 = extract<15:8>(v2051)
  t240 = extract<63:56>(v2247)
  t241 = extract<55:48>(v2247)
  t242 = extract<47:40>(v2247)
  t243 = extract<39:32>(v2247)
  t244 = extract<31:24>(v2247)
  t245 = extract<23:16>(v2247)
  t246 = extract<15:8>(v2247)
  t247 = extract<63:56>(v2058)
  t248 = extract<55:48>(v2058)
  t249 = extract<47:40>(v2058)
  t250 = extract<39:32>(v2058)
  t251 = extract<31:24>(v2058)
  t252 = extract<23:16>(v2058)
  t253 = extract<15:8>(v2058)
  t254 = extract<63:56>(v2053)
  t255 = extract<55:48>(v2053)
  t256 = extract<47:40>(v2053)
  t257 = extract<39:32>(v2053)
  t258 = extract<31:24>(v2053)
  t259 = extract<23:16>(v2053)
  t260 = extract<15:8>(v2053)
  t261 = extract<63:56>(v2057)
  t262 = extract<55:48>(v2057)
  t263 = extract<47:40>(v2057)
  t264 = extract<39:32>(v2057)
  t265 = extract<31:24>(v2057)
  t266 = extract<23:16>(v2057)
  t267 = extract<15:8>(v2057)
  t268 = extract<63:56>(v7337)
  t269 = extract<55:48>(v7337)
  t270 = extract<47:40>(v7337)
  t271 = extract<39:32>(v7337)
  t272 = extract<31:24>(v7337)
  t273 = extract<23:16>(v7337)
  t274 = extract<15:8>(v7337)
  t275 = (v7352 - v7343)
  t276 = (extract<31:0>(v7372) + zext<?>(v7381))
  t277 = extract<63:56>(v7403)
  t278 = extract<55:48>(v7403)
  t279 = extract<47:40>(v7403)
  t280 = extract<39:32>(v7403)
  t281 = extract<31:24>(v7403)
  t282 = extract<23:16>(v7403)
  t283 = extract<15:8>(v7403)
  t284 = extract<63:56>(v7423)
  t285 = extract<55:48>(v7423)
  t286 = extract<47:40>(v7423)
  t287 = extract<39:32>(v7423)
  t288 = extract<31:24>(v7423)
  t289 = extract<23:16>(v7423)
  t290 = extract<15:8>(v7423)
  t291 = extract<63:56>(v7444)
  t292 = extract<55:48>(v7444)
  t293 = extract<47:40>(v7444)
  t294 = extract<39:32>(v7444)
  t295 = extract<31:24>(v7444)
  t296 = extract<23:16>(v7444)
  t297 = extract<15:8>(v7444)
  t298 = extract<63:56>(v7585)
  t299 = extract<55:48>(v7585)
  t300 = extract<47:40>(v7585)
  t301 = extract<39:32>(v7585)
  t302 = extract<31:24>(v7585)
  t303 = extract<23:16>(v7585)
  t304 = extract<15:8>(v7585)
  t305 = extract<63:56>(v7604)
  t306 = extract<55:48>(v7604)
  t307 = extract<47:40>(v7604)
  t308 = extract<39:32>(v7604)
  t309 = extract<31:24>(v7604)
  t310 = extract<23:16>(v7604)
  t311 = extract<15:8>(v7604)
  t312 = extract<63:56>(v7636)
  t313 = extract<55:48>(v7636)
  t314 = extract<47:40>(v7636)
  t315 = extract<39:32>(v7636)
  t316 = extract<31:24>(v7636)
  t317 = extract<23:16>(v7636)
  t318 = extract<15:8>(v7636)
  t319 = extract<63:56>(v7649)
  t320 = extract<55:48>(v7649)
  t321 = extract<47:40>(v7649)
  t322 = extract<39:32>(v7649)
  t323 = extract<31:24>(v7649)
  t324 = extract<23:16>(v7649)
  t325 = extract<15:8>(v7649)
  t326 = extract<63:56>(v7662)
  t327 = extract<55:48>(v7662)
  t328 = extract<47:40>(v7662)
  t329 = extract<39:32>(v7662)
  t330 = extract<31:24>(v7662)
  t331 = extract<23:16>(v7662)
  t332 = extract<15:8>(v7662)
  t333 = extract<63:56>(v7701)
  t334 = extract<55:48>(v7701)
  t335 = extract<47:40>(v7701)
  t336 = extract<39:32>(v7701)
  t337 = extract<31:24>(v7701)
  t338 = extract<23:16>(v7701)
  t339 = extract<15:8>(v7701)
  t340 = extract<31:0>(v7770)
  t341 = extract<31:0>(v8284)
  t342 = extract<31:0>(v8862)
  t343 = extract<31:0>(v8949)
  t344 = extract<63:56>(v8997)
  t345 = extract<55:48>(v8997)
  t346 = extract<47:40>(v8997)
  t347 = extract<39:32>(v8997)
  t348 = extract<31:24>(v8997)
  t349 = extract<23:16>(v8997)
  t350 = extract<15:8>(v8997)
  t351 = extract<31:0>(v9034)
  t352 = extract<63:56>(v9082)
  t353 = extract<55:48>(v9082)
  t354 = extract<47:40>(v9082)
  t355 = extract<39:32>(v9082)
  t356 = extract<31:24>(v9082)
  t357 = extract<23:16>(v9082)
  t358 = extract<15:8>(v9082)
  t359 = extract<31:0>(v9168)
  t360 = extract<63:56>(v9247)
  t361 = extract<55:48>(v9247)
  t362 = extract<47:40>(v9247)
  t363 = extract<39:32>(v9247)
  t364 = extract<31:24>(v9247)
  t365 = extract<23:16>(v9247)
  t366 = extract<15:8>(v9247)
  t367 = extract<31:0>(v9286)
  t368 = (((v9145 == 1) ? 0x1 : 0x0) & 0x1)
  t369 = zext<?>(v9314)
  t370 = (extract<31:0>(v9267) & v9315)
  t371 = extract<63:56>(v9319)
  t372 = extract<55:48>(v9319)
  t373 = extract<47:40>(v9319)
  t374 = extract<39:32>(v9319)
  t375 = extract<31:24>(v9318)
  t376 = extract<23:16>(v9318)
  t377 = extract<15:8>(v9318)
  t378 = extract<63:56>(v9971)
  t379 = extract<55:48>(v9971)
  t380 = extract<47:40>(v9971)
  t381 = extract<39:32>(v9971)
  t382 = extract<31:24>(v9971)
  t383 = extract<23:16>(v9971)
  t384 = extract<15:8>(v9971)
  t385 = ((v10025 == 0) ? 0x1 : 0x0)
  t386 = zext<?>(v10131)
  t387 = (v10132 & 0x1)
  t388 = extract<63:56>(v10445)
  t389 = extract<55:48>(v10445)
  t390 = extract<47:40>(v10445)
  t391 = extract<39:32>(v10445)
  t392 = extract<31:24>(v10445)
  t393 = extract<23:16>(v10445)
  t394 = extract<15:8>(v10445)
  t395 = concat(0x0, v7604)
  t396 = concat(0x0, v7585)
  t397 = concat(v7604, v7585)
  t398 = extract<7:0>(v7604)
  t399 = extract<63:56>(v10937)
  t400 = extract<55:48>(v10937)
  t401 = extract<47:40>(v10937)
  t402 = extract<39:32>(v10937)
  t403 = extract<31:24>(v10937)
  t404 = extract<23:16>(v10937)
  t405 = extract<15:8>(v10937)
  t406 = extract<63:56>(v10974)
  t407 = extract<55:48>(v10974)
  t408 = extract<47:40>(v10974)
  t409 = extract<39:32>(v10974)
  t410 = extract<31:24>(v10974)
  t411 = extract<23:16>(v10974)
  t412 = extract<15:8>(v10974)
  t413 = extract<63:56>(v10154)
  t414 = extract<55:48>(v10154)
  t415 = extract<47:40>(v10154)
  t416 = extract<39:32>(v10154)
  t417 = extract<31:24>(v10154)
  t418 = extract<23:16>(v10154)
  t419 = extract<15:8>(v10154)
  t420 = extract<63:56>(v11030)
  t421 = extract<55:48>(v11030)
  t422 = extract<47:40>(v11030)
  t423 = extract<39:32>(v11030)
  t424 = extract<31:24>(v11030)
  t425 = extract<23:16>(v11030)
  t426 = extract<15:8>(v11030)
  t427 = extract<63:56>(v10521)
  t428 = extract<55:48>(v10521)
  t429 = extract<47:40>(v10521)
  t430 = extract<39:32>(v10521)
  t431 = extract<31:24>(v10521)
  t432 = extract<23:16>(v10521)
  t433 = extract<15:8>(v10521)
  t434 = extract<63:56>(v11203)
  t435 = extract<55:48>(v11203)
  t436 = extract<47:40>(v11203)
  t437 = extract<39:32>(v11203)
  t438 = extract<31:24>(v11203)
  t439 = extract<23:16>(v11203)
  t440 = extract<15:8>(v11203)
  t441 = extract<63:56>(v11195)
  t442 = extract<55:48>(v11195)
  t443 = extract<47:40>(v11195)
  t444 = extract<39:32>(v11195)
  t445 = extract<31:24>(v11195)
  t446 = extract<23:16>(v11195)
  t447 = extract<15:8>(v11195)
  t448 = extract<63:56>(v11361)
  t449 = extract<55:48>(v11361)
  t450 = extract<47:40>(v11361)
  t451 = extract<39:32>(v11361)
  t452 = extract<31:24>(v11361)
  t453 = extract<23:16>(v11361)
  t454 = extract<15:8>(v11361)
  t455 = extract<63:56>(v11635)
  t456 = extract<55:48>(v11635)
  t457 = extract<47:40>(v11635)
  t458 = extract<39:32>(v11635)
  t459 = extract<31:24>(v11635)
  t460 = extract<23:16>(v11635)
  t461 = extract<15:8>(v11635)
  t462 = extract<63:56>(v11627)
  t463 = extract<55:48>(v11627)
  t464 = extract<47:40>(v11627)
  t465 = extract<39:32>(v11627)
  t466 = extract<31:24>(v11627)
  t467 = extract<23:16>(v11627)
  t468 = extract<15:8>(v11627)
  t469 = concat(v11212, v11213, v11214, v11215, v11216, v11217, v11218, v11219, v11223, v11224, v11225, v11226, v11227, v11228, v11229, v11230)
  t470 = concat(v11644, v11645, v11646, v11647, v11648, v11649, v11650, v11651, v11655, v11656, v11657, v11658, v11659, v11660, v11661, v11662)
  t471 = extract<63:56>(v12013)
  t472 = extract<55:48>(v12013)
  t473 = extract<47:40>(v12013)
  t474 = extract<39:32>(v12013)
  t475 = extract<31:24>(v12013)
  t476 = extract<23:16>(v12013)
  t477 = extract<15:8>(v12013)
  t478 = extract<63:56>(v12017)
  t479 = extract<55:48>(v12017)
  t480 = extract<47:40>(v12017)
  t481 = extract<39:32>(v12017)
  t482 = extract<31:24>(v12017)
  t483 = extract<23:16>(v12017)
  t484 = extract<15:8>(v12017)
  t485 = extract<63:56>(v12033)
  t486 = extract<55:48>(v12033)
  t487 = extract<47:40>(v12033)
  t488 = extract<39:32>(v12033)
  t489 = extract<31:24>(v12033)
  t490 = extract<23:16>(v12033)
  t491 = extract<15:8>(v12033)
  t492 = extract<63:56>(v11991)
  t493 = extract<55:48>(v11991)
  t494 = extract<47:40>(v11991)
  t495 = extract<39:32>(v11991)
  t496 = extract<31:24>(v11991)
  t497 = extract<23:16>(v11991)
  t498 = extract<15:8>(v11991)
  t499 = extract<63:56>(v12025)
  t500 = extract<55:48>(v12025)
  t501 = extract<47:40>(v12025)
  t502 = extract<39:32>(v12025)
  t503 = extract<31:24>(v12025)
  t504 = extract<23:16>(v12025)
  t505 = extract<15:8>(v12025)
  t506 = extract<7:0>(v12302)
  t507 = (0x2 * extract<7:0>(v12302))
  t508 = (0x3 * extract<7:0>(v12302))
  t509 = (0x4 * extract<7:0>(v12302))
  t510 = (0x5 * extract<7:0>(v12302))
  t511 = (0x6 * extract<7:0>(v12302))
  t512 = (0x7 * extract<7:0>(v12302))
  t513 = (0x8 * extract<7:0>(v12302))
  t514 = (0x9 * extract<7:0>(v12302))
  t515 = (0xa * extract<7:0>(v12302))
  t516 = (0xb * extract<7:0>(v12302))
  t517 = (0xc * extract<7:0>(v12302))
  t518 = (0xd * extract<7:0>(v12302))
  t519 = (0xe * extract<7:0>(v12302))
  t520 = (0xf * extract<7:0>(v12302))
  t521 = (0x10 * extract<7:0>(v12302))
  t522 = (0x11 * extract<7:0>(v12302))
  t523 = (0x12 * extract<7:0>(v12302))
  t524 = (0x13 * extract<7:0>(v12302))
  t525 = (0x14 * extract<7:0>(v12302))
  t526 = (0x15 * extract<7:0>(v12302))
  t527 = (0x16 * extract<7:0>(v12302))
  t528 = (0x17 * extract<7:0>(v12302))
  t529 = (0x18 * extract<7:0>(v12302))
  t530 = (0x19 * extract<7:0>(v12302))
  t531 = (0x1a * extract<7:0>(v12302))
  t532 = (0x1b * extract<7:0>(v12302))
  t533 = (0x1c * extract<7:0>(v12302))
  t534 = (0x1d * extract<7:0>(v12302))
  t535 = (0x1e * extract<7:0>(v12302))
  t536 = (0x1f * extract<7:0>(v12302))
  t537 = (0x20 * extract<7:0>(v12302))
  t538 = (0x21 * extract<7:0>(v12302))
  t539 = (0x22 * extract<7:0>(v12302))
  t540 = (0x23 * extract<7:0>(v12302))
  t541 = (0x24 * extract<7:0>(v12302))
  t542 = (0x25 * extract<7:0>(v12302))
  t543 = (0x26 * extract<7:0>(v12302))
  t544 = (0x27 * extract<7:0>(v12302))
  t545 = (0x28 * extract<7:0>(v12302))
  t546 = (0x29 * extract<7:0>(v12302))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x180046318: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180b8fdfd: mov rbp, rsp
    rbp = v2770;

    // 0x180b8fe07: mov rsi, qword ptr [r12 + 0x170]
    rsi = v2411;

    // 0x180b8fe2e: mov rcx, rsi
    rcx = v2792;

    // 0x180b8fe55: or rdx, rax
    rdx = v2829;

    // 0x180b8fe58: mov rax, rsi
    rax = v2792;

    // 0x180b8fe88: mov r10, rsi
    r10 = v2792;

    // 0x180b8fe8b: xor r10, r9
    r10 = v2969;

    // 0x180b8fe92: mov rax, r10
    rax = v2980;

    // 0x180b8fe99: mov r12, qword ptr [r12 + 0x198]
    r12 = v2731;

    // 0x180b8feac: mov r8, r10
    r8 = v2980;

    // 0x180b8feb9: or rdx, r11
    rdx = v2962;

    // 0x180b8fec6: mov r14, rsi
    r14 = v2792;

    // 0x180b8fec9: xor r14, rbx
    r14 = v3039;

    // 0x180b8fed0: mov rax, r14
    rax = v3050;

    // 0x180b8fed7: mov r11, r14
    r11 = v3050;

    // 0x180b8feff: mov r10, rsi
    r10 = v2792;

    // 0x180b8ff02: xor r10, r9
    r10 = v3112;

    // 0x180b8ff09: mov rax, r10
    rax = v3123;

    // 0x180b8ff10: mov rbx, r10
    rbx = v3123;

    // 0x180b8ff64: mov r11, rsi
    r11 = v2792;

    // 0x180b8ff67: xor r11, r10
    r11 = v3222;

    // 0x180b8ff6e: mov rax, r11
    rax = v3233;

    // 0x180b8ff75: mov r14, r11
    r14 = v3233;

    // 0x180b8ffab: add r13, rdx
    r13 = v3032;

    // 0x180b8ffcf: mov r9, r12
    r9 = v2993;

    // 0x180b8ffec: mov rax, rsi
    rax = v2792;

    // 0x180b8fff5: mov rdx, rax
    rdx = v3401;

    // 0x180b90010: mov r10, rcx
    r10 = v3454;

    // 0x180b90017: or r15, r10
    r15 = v3392;

    // 0x180b9001a: mov rdx, rsi
    rdx = v2792;

    // 0x180b90046: or r15, rax
    r15 = v3527;

    // 0x180b90053: mov r10, rsi
    r10 = v2792;

    // 0x180b90056: xor r10, rbx
    r10 = v3541;

    // 0x180b9005d: mov rax, r10
    rax = v3552;

    // 0x180b9006d: mov r11, r10
    r11 = v3552;

    // 0x180b90087: mov r12, rsi
    r12 = v2792;

    // 0x180b9008a: xor r12, r14
    r12 = v3609;

    // 0x180b90091: mov rax, r12
    rax = v3620;

    // 0x180b90098: mov r10, r12
    r10 = v3620;

    // 0x180b900bd: mov r14, rsi
    r14 = v2792;

    // 0x180b900c0: xor r14, rbx
    r14 = v3675;

    // 0x180b900c7: mov rax, r14
    rax = v3686;

    // 0x180b900ce: mov r12, r14
    r12 = v3686;

    // 0x180b90114: mov r14, rsi
    r14 = v2792;

    // 0x180b90117: xor r14, r11
    r14 = v3775;

    // 0x180b9011e: mov rax, r14
    rax = v3786;

    // 0x180b90125: mov r12, r14
    r12 = v3786;

    // 0x180b90168: add r15, rax
    r15 = v3879;

    // 0x180b901a8: sub r11, r15
    r11 = v3965;

    // 0x180b901ab: imul r11, rcx
    r11 = v3973;

    // 0x180b901af: lea rax, [r15 + r13]
    rax = v3320;

    // 0x180b901cc: mov rdx, r9
    rdx = v3359;

    // 0x180b901e4: mov r9, rsi
    r9 = v2792;

    // 0x180b901e7: mov rcx, rsi
    rcx = v2792;

    // 0x180b901fb: mov rdi, rsi
    rdi = v2792;

    // 0x180b90216: mov r12, rsi
    r12 = v2792;

    // 0x180b90219: xor r12, r14
    r12 = v4118;

    // 0x180b90220: mov rax, r12
    rax = v4129;

    // 0x180b90231: mov rbx, r12
    rbx = v4129;

    // 0x180b90242: or rdi, r10
    rdi = v4075;

    // 0x180b90256: mov r12, r9
    r12 = v4051;

    // 0x180b90259: xor r12, r10
    r12 = v4204;

    // 0x180b90260: mov rax, r12
    rax = v4215;

    // 0x180b90267: mov r14, r12
    r14 = v4215;

    // 0x180b90295: mov rax, r9
    rax = v4051;

    // 0x180b90298: xor rax, r10
    rax = v4275;

    // 0x180b9029f: mov rdx, rax
    rdx = v4286;

    // 0x180b902a6: mov r14, rax
    r14 = v4286;

    // 0x180b902de: or rax, r12
    rax = v4268;

    // 0x180b902ef: mov rax, r9
    rax = v4051;

    // 0x180b902f2: xor rax, r8
    rax = v4376;

    // 0x180b902f9: mov rdx, rax
    rdx = v4387;

    // 0x180b90300: mov r12, rax
    r12 = v4387;

    // 0x180b90332: imul r10, rax
    r10 = v4352;

    // 0x180b90336: mov r8, rax
    r8 = v4452;

    // 0x180b9033d: add rdi, r10
    rdi = v4467;

    // 0x180b90340: sub rdi, r15
    rdi = v4484;

    // 0x180b90346: mov r10, rdi
    r10 = v4500;

    // 0x180b90353: mov r13, qword ptr [rbp - 0x40]
    r13 = v3359;

    // 0x180b90377: mov rdx, qword ptr [rbp - 0x68]
    rdx = v3361;

    // 0x180b9037b: imul rsi, rdx
    rsi = v4540;

    // 0x180b90382: mov r14, rsi
    r14 = v4554;

    // 0x180b90393: sub rdi, r9
    rdi = v4575;

    // 0x180b90396: mov r15, qword ptr [rbp - 0x20]
    r15 = v3298;

    // 0x180b9039a: mov rax, r15
    rax = v4585;

    // 0x180b903a1: mov r12, qword ptr [rbp - 0x10]
    r12 = v3851;

    // 0x180b903a5: mov rcx, r12
    rcx = v4593;

    // 0x180b903ac: sub rcx, rax
    rcx = v4597;

    // 0x180b903b3: mov rsi, rdx
    rsi = v4548;

    // 0x180b903b6: add rcx, rax
    rcx = v4589;

    // 0x180b903c0: sub rax, rcx
    rax = v4623;

    // 0x180b903c3: imul rdi, r8
    rdi = v4577;

    // 0x180b903c7: sub rdi, rcx
    rdi = v4633;

    // 0x180b903ca: mov r8, r9
    r8 = v4051;

    // 0x180b903cd: add rcx, r9
    rcx = v4051;

    // 0x180b903d0: sub rax, r9
    rax = v4625;

    // 0x180b903d3: mov r11, qword ptr [rbp - 0x48]
    r11 = v3950;

    // 0x180b903d7: imul rax, r11
    rax = v4655;

    // 0x180b903db: add rcx, rax
    rcx = v4665;

    // 0x180b903e8: mov rbx, rdi
    rbx = v4688;

    // 0x180b90415: imul rdx, rsi
    rdx = v4726;

    // 0x180b90439: mov r9, qword ptr [rbp - 0x188]
    r9 = v2673;

    // 0x180b90440: mov rcx, qword ptr [r9 + 0x50]
    rcx = v2234;

    // 0x180b9045e: mov rdx, qword ptr [rbp - 0x70]
    rdx = v4036;

    // 0x180b90462: imul rdi, rdx
    rdi = v4765;

    // 0x180b90470: imul r10, rdx
    r10 = v4508;

    // 0x180b9047b: mov rax, qword ptr [r9 + 0xc0]
    rax = v2398;

    // 0x180b9048c: imul rbx, rdx
    rbx = v4696;

    // 0x180b904af: mov rdx, qword ptr [rbp - 0x38]
    rdx = v2838;

    // 0x180b904b5: mov rdi, rdx
    rdi = v4922;

    // 0x180b904bc: or r9, rdi
    r9 = v4896;

    // 0x180b904cd: mov r14, qword ptr [rbp - 0x58]
    r14 = v2917;

    // 0x180b904e5: or r9, rdi
    r9 = v4988;

    // 0x180b904ef: mov rcx, r10
    rcx = v5002;

    // 0x180b904f9: add rcx, r9
    rcx = v4995;

    // 0x180b9050b: mov rdi, qword ptr [rbp - 0x30]
    rdi = v3401;

    // 0x180b90511: mov r9, rdi
    r9 = v5054;

    // 0x180b90518: or rax, r9
    rax = v5028;

    // 0x180b9053d: or rax, rdx
    rax = v5113;

    // 0x180b90540: mov rdi, r10
    rdi = v5002;

    // 0x180b90543: mov rdx, r10
    rdx = v5002;

    // 0x180b90550: add rax, rdx
    rax = v5139;

    // 0x180b90553: mov rbx, rsi
    rbx = v4613;

    // 0x180b90564: sub r10, rax
    r10 = v5167;

    // 0x180b90567: imul r10, r11
    r10 = v5175;

    // 0x180b9056b: lea rdx, [rcx + rax]
    rdx = v5018;

    // 0x180b9058e: mov r9, qword ptr [rbp - 0x78]
    r9 = v4084;

    // 0x180b9059a: or r9, rdx
    r9 = v5212;

    // 0x180b9059d: mov rdx, rdi
    rdx = v5127;

    // 0x180b905a0: mov r11, rdi
    r11 = v5127;

    // 0x180b905a9: imul rdx, qword ptr [rbp - 0x18]
    rdx = v5255;

    // 0x180b905ae: add r9, rdx
    r9 = v5271;

    // 0x180b905b1: sub r9, rax
    r9 = v5275;

    // 0x180b905b7: mov rsi, r9
    rsi = v5291;

    // 0x180b905ba: mov r12, r13
    r12 = v4512;

    // 0x180b905d6: mov r9, rbx
    r9 = v5159;

    // 0x180b905e2: mov rcx, qword ptr [rbp - 0x70]
    rcx = v4036;

    // 0x180b905ea: imul rsi, rcx
    rsi = v5299;

    // 0x180b905ff: mov r13, r8
    r13 = v4645;

    // 0x180b90613: mov rdi, qword ptr [rbp - 0x38]
    rdi = v2838;

    // 0x180b90622: or r10, rcx
    r10 = v5435;

    // 0x180b90631: mov r8, r14
    r8 = v4969;

    // 0x180b9064f: or r10, rcx
    r10 = v5520;

    // 0x180b90659: mov rdx, r11
    rdx = v5253;

    // 0x180b9065f: mov r11, qword ptr [rbp - 0x20]
    r11 = v3298;

    // 0x180b90678: sub rcx, rdx
    rcx = v5574;

    // 0x180b9067b: imul rcx, r9
    rcx = v5582;

    // 0x180b906b2: or r10, rcx
    r10 = v5633;

    // 0x180b906cb: or r10, rcx
    r10 = v5708;

    // 0x180b906d5: mov rcx, r14
    rcx = v5722;

    // 0x180b906df: add rcx, r10
    rcx = v5715;

    // 0x180b906ef: mov rdx, qword ptr [rbp - 0x30]
    rdx = v3401;

    // 0x180b906fc: or rax, rdx
    rax = v5748;

    // 0x180b90707: mov rdx, qword ptr [rbp - 0x28]
    rdx = v3474;

    // 0x180b90722: or rax, rdx
    rax = v5825;

    // 0x180b90725: mov rdx, r14
    rdx = v5722;

    // 0x180b90733: add rax, rdx
    rax = v5853;

    // 0x180b90736: imul rax, r9
    rax = v5861;

    // 0x180b90741: mov rdx, r8
    rdx = v5873;

    // 0x180b9074a: imul rdx, qword ptr [rbp - 0x48]
    rdx = v5885;

    // 0x180b90772: mov r10, qword ptr [rbp - 0x78]
    r10 = v4084;

    // 0x180b9077e: or r10, rdi
    r10 = v5922;

    // 0x180b90781: mov rdi, r14
    rdi = v5722;

    // 0x180b9078a: imul rdi, qword ptr [rbp - 0x18]
    rdi = v5963;

    // 0x180b907b5: mov r11, r9
    r11 = v5358;

    // 0x180b907ce: mov rax, qword ptr [rbp - 0x70]
    rax = v4036;

    // 0x180b907d2: imul r10, rax
    r10 = v5999;

    // 0x180b907ed: mov rdi, r13
    rdi = v5429;

    // 0x180b90800: mov r9, qword ptr [rbp - 0x38]
    r9 = v2838;

    // 0x180b90810: or rdx, rax
    rdx = v6139;

    // 0x180b90818: mov r14, qword ptr [rbp - 0x58]
    r14 = v2917;

    // 0x180b90837: or rdx, rax
    rdx = v6220;

    // 0x180b90851: mov r13, qword ptr [rbp - 0x1b8]
    r13 = v4775;

    // 0x180b9086c: mov rax, r10
    rax = v6274;

    // 0x180b90876: mov rsi, qword ptr [rbp - 0x20]
    rsi = v3298;

    // 0x180b90881: sub r8, rax
    r8 = v6303;

    // 0x180b90884: add rax, rdx
    rax = v6227;

    // 0x180b9088e: imul r8, r11
    r8 = v6311;

    // 0x180b90892: mov r12, r11
    r12 = v6045;

    // 0x180b908a0: mov r15, rdi
    r15 = v6131;

    // 0x180b908bd: mov rcx, r9
    rcx = v6396;

    // 0x180b908c4: or rdx, rcx
    rdx = v6372;

    // 0x180b908e9: or rdx, rcx
    rdx = v6453;

    // 0x180b908ec: mov rax, r10
    rax = v6274;

    // 0x180b908f6: add rax, rdx
    rax = v6467;

    // 0x180b90908: mov r11, qword ptr [rbp - 0x30]
    r11 = v3401;

    // 0x180b90910: mov rdi, rdx
    rdi = v6524;

    // 0x180b90917: or rbx, rdi
    rbx = v6498;

    // 0x180b90925: mov r14, qword ptr [rbp - 0x28]
    r14 = v3474;

    // 0x180b90940: or rbx, rcx
    rbx = v6579;

    // 0x180b9094a: mov rdx, r10
    rdx = v6274;

    // 0x180b90955: mov rcx, rbx
    rcx = v6586;

    // 0x180b9095b: add rcx, rdx
    rcx = v6620;

    // 0x180b9095e: imul rcx, r12
    rcx = v6628;

    // 0x180b9096f: mov r9, qword ptr [rbp - 0x48]
    r9 = v3950;

    // 0x180b90973: imul rdx, r9
    rdx = v6650;

    // 0x180b9099d: mov rbx, qword ptr [rbp - 0x78]
    rbx = v4084;

    // 0x180b909a8: or rbx, rdi
    rbx = v6689;

    // 0x180b909af: mov rdi, r10
    rdi = v6274;

    // 0x180b909b5: imul rdi, qword ptr [rbp - 0x18]
    rdi = v6741;

    // 0x180b909d0: mov r15, qword ptr [rbp - 0x40]
    r15 = v3359;

    // 0x180b909f4: imul rdx, r12
    rdx = v6815;

    // 0x180b90a2b: mov r13, qword ptr [rbp - 0x70]
    r13 = v4036;

    // 0x180b90a2f: imul rdi, r13
    rdi = v6854;

    // 0x180b90a45: imul rbx, r13
    rbx = v6777;

    // 0x180b90a5c: mov rcx, r11
    rcx = v6954;

    // 0x180b90a63: or r8, rcx
    r8 = v6915;

    // 0x180b90a89: or r8, rax
    r8 = v7004;

    // 0x180b90ab2: sub rcx, r10
    rcx = v7072;

    // 0x180b90ab8: imul rcx, rax
    rcx = v7080;

    // 0x180b90b01: mov rcx, qword ptr [rbp - 0x168]
    rcx = v4554;

    // 0x180b90b28: imul rdx, r9
    rdx = v7177;

    // 0x180b90b2c: mov r14, r9
    r14 = v6658;

    // 0x180b90b46: imul rcx, r13
    rcx = v7218;

    // 0x180b90b4a: mov r9, r13
    r9 = v6888;

    // 0x180b90b57: mov rdi, qword ptr [rbp - 0xb0]
    rdi = v6586;

    // 0x180b90b5e: mov r11, qword ptr [rbp - 0x60]
    r11 = v6227;

    // 0x180b90b6c: mov r10, qword ptr [rbp - 0xb8]
    r10 = v6131;

    // 0x180b90b73: mov rdx, r10
    rdx = v7282;

    // 0x180b90b76: sbb rdx, r10
    rdx = v7284;

    // 0x180b90b80: mov rax, qword ptr [rbp - 0x68]
    rax = v3361;

    // 0x180b90b8c: mov rax, rdi
    rax = v7311;

    // 0x180b90b8f: add rax, r11
    rax = v7261;

    // 0x180b90b92: mov rcx, rdx
    rcx = v7307;

    // 0x180b90b98: mov r8, qword ptr [rbp - 0x188]
    r8 = v2673;

    // 0x180b90b9f: mov r15, qword ptr [r8 + 0xb8]
    r15 = v2054;

    // 0x180b90ba6: mov rbx, r15
    rbx = v7337;

    // 0x180b90bb3: and rbx, rsi
    rbx = t1;

    // 0x180b90bb6: lea r13, [r15 + 0x10]
    r13 = t2;

    // 0x180b90bba: and r13, rsi
    r13 = t3;

    // 0x180b90bbd: mov rsi, r15
    rsi = v7337;

    // 0x180b90bc7: shr rsi, 0x2a
    rsi = t4;

    // 0x180b90bce: adc esi, 0
    rsi = t5;

    // 0x180b90bd1: shl rsi, 0x2a
    rsi = t6;

    // 0x180b90bd5: or rsi, r13
    rsi = t7;

    // 0x180b90bdf: mov rbx, rsi
    rbx = v7403;

    // 0x180b90be2: sub rbx, r11
    rbx = t8;

    // 0x180b90bec: mov r13, r15
    r13 = v7337;

    // 0x180b90bef: sbb r13, r10
    r13 = t9;

    // 0x180b90bf6: sub rbx, rdi
    rbx = v7423;

    // 0x180b90bf9: sbb r13, rdx
    r13 = t10;

    // 0x180b90bfc: imul r13, r14
    r13 = v7471;

    // 0x180b90c00: imul rbx, r14
    rbx = v7463;

    // 0x180b90c04: add rax, rbx
    rax = t11;

    // 0x180b90c07: adc rcx, r13
    rcx = t12;

    // 0x180b90c0a: mov rsi, qword ptr [rbp - 0x78]
    rsi = v6721;

    // 0x180b90c18: mov r15, r10
    r15 = v7282;

    // 0x180b90c1b: sbb r15, r10
    r15 = v7524;

    // 0x180b90c25: sub rsi, rdi
    rsi = v7505;

    // 0x180b90c28: sbb r15, rdx
    r15 = v7526;

    // 0x180b90c2b: sub rsi, rbx
    rsi = t13;

    // 0x180b90c2e: sbb r15, r13
    r15 = t14;

    // 0x180b90c31: imul r15, r9
    r15 = v7569;

    // 0x180b90c35: imul rsi, r9
    rsi = v7561;

    // 0x180b90c39: add rsi, rax
    rsi = t15;

    // 0x180b90c43: adc r15, rcx
    r15 = t16;

    // 0x180b90c4d: mov rax, qword ptr [r8]
    rax = v2710;

    // 0x180b90c57: mov rax, qword ptr [r8 + 0x78]
    rax = v2048;

    // 0x180b90c62: mov rax, qword ptr [r8 + 0x80]
    rax = v2049;

    // 0x180b90c70: mov rax, qword ptr [r8 + 0x120]
    rax = v2058;

    // 0x180b90c94: mov rax, qword ptr [r8 + 0x178]
    rax = v2057;

    // 0x180b90cb7: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v3987;

    // 0x180b90cbe: mov rdx, qword ptr [rbp - 0x108]
    rdx = v4839;

    // 0x180b90cd3: mov rbx, r10
    rbx = v7282;

    // 0x180b90cd6: xor rbx, rdx
    rbx = v7744;

    // 0x180b90cdd: mov rax, rbx
    rax = v7755;

    // 0x180b90ce4: mov rdi, rbx
    rdi = v7755;

    // 0x180b90ce7: mov r15b, byte ptr [rbp - 0x88]
    r15 = t17;

    // 0x180b90cee: mov ecx, r15d
    rcx = t18;

    // 0x180b90cf9: mov rax, qword ptr [rbp - 0x170]
    rax = v4669;

    // 0x180b90d00: mov rcx, qword ptr [rbp - 0x140]
    rcx = v4820;

    // 0x180b90d07: mov rsi, qword ptr [rbp - 0x110]
    rsi = v4875;

    // 0x180b90d12: mov rax, qword ptr [rbp - 0xf0]
    rax = v5189;

    // 0x180b90d1c: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v5400;

    // 0x180b90d37: mov rsi, r10
    rsi = v7282;

    // 0x180b90d3a: xor rsi, rdx
    rsi = v7829;

    // 0x180b90d41: mov rax, rsi
    rax = v7840;

    // 0x180b90d48: mov r9, rsi
    r9 = v7840;

    // 0x180b90d4b: mov ecx, r15d
    rcx = t19;

    // 0x180b90d5d: mov r11, r9
    r11 = v7881;

    // 0x180b90d6a: mov rsi, r10
    rsi = v7282;

    // 0x180b90d6d: xor rsi, rdx
    rsi = v7887;

    // 0x180b90d74: mov rax, rsi
    rax = v7898;

    // 0x180b90d7b: mov r9, rsi
    r9 = v7898;

    // 0x180b90d7e: mov ecx, r15d
    rcx = t20;

    // 0x180b90d86: shr r9, cl
    r9 = v7916;

    // 0x180b90dbb: mov rax, qword ptr [rbp - 0xe0]
    rax = v5557;

    // 0x180b90dc2: mov rsi, qword ptr [rbp - 0xd8]
    rsi = v5527;

    // 0x180b90dc9: lea rsi, [rax + rsi]
    rsi = v8004;

    // 0x180b90dd9: mov r8, rcx
    r8 = v8017;

    // 0x180b90dea: mov r11, r10
    r11 = v7282;

    // 0x180b90ded: xor r11, r9
    r11 = v8032;

    // 0x180b90df4: mov rax, r11
    rax = v8043;

    // 0x180b90dfb: mov rbx, r11
    rbx = v8043;

    // 0x180b90dfe: mov ecx, r15d
    rcx = t21;

    // 0x180b90e09: mov rax, qword ptr [rbp - 0xe8]
    rax = v5590;

    // 0x180b90e48: mov r9, r10
    r9 = v7282;

    // 0x180b90e4b: xor r9, rsi
    r9 = v8138;

    // 0x180b90e52: mov rax, r9
    rax = v8149;

    // 0x180b90e59: mov r11, r9
    r11 = v8149;

    // 0x180b90e5c: mov ecx, r15d
    rcx = t22;

    // 0x180b90e85: mov rax, qword ptr [rbp - 0xd0]
    rax = v6116;

    // 0x180b90e8c: mov rdi, qword ptr [rbp - 0xc8]
    rdi = v6072;

    // 0x180b90eba: mov r13, r10
    r13 = v7282;

    // 0x180b90ebd: xor r10, r9
    r10 = v8258;

    // 0x180b90ec4: mov rax, r10
    rax = v8269;

    // 0x180b90ecb: mov rsi, r10
    rsi = v8269;

    // 0x180b90ece: mov r15b, byte ptr [rbp - 0x80]
    r15 = t23;

    // 0x180b90ed2: mov ecx, r15d
    rcx = t24;

    // 0x180b90eee: mov r10, r13
    r10 = v8260;

    // 0x180b90ef1: xor r10, r9
    r10 = v8316;

    // 0x180b90ef8: mov rax, r10
    rax = v8327;

    // 0x180b90eff: mov r11, r10
    r11 = v8327;

    // 0x180b90f02: mov ecx, r15d
    rcx = t25;

    // 0x180b90f22: mov rax, qword ptr [rbp - 0x40]
    rax = v3359;

    // 0x180b90f3b: sub r9, rdx
    r9 = v8411;

    // 0x180b90f40: mov rbx, qword ptr [rbp - 0x68]
    rbx = v3361;

    // 0x180b90f4a: imul r9, rcx
    r9 = v8413;

    // 0x180b90f7d: mov r11, r13
    r11 = v8260;

    // 0x180b90f80: xor r11, r10
    r11 = v8492;

    // 0x180b90f87: mov rax, r11
    rax = v8503;

    // 0x180b90f8e: mov r14, r11
    r14 = v8503;

    // 0x180b90f91: mov ecx, r15d
    rcx = t26;

    // 0x180b90fd2: mov r11, r13
    r11 = v8260;

    // 0x180b90fd5: mov r8, r13
    r8 = v8260;

    // 0x180b90fd8: xor r11, r10
    r11 = v8600;

    // 0x180b90fdf: mov rax, r11
    rax = v8613;

    // 0x180b90fe6: mov r14, r11
    r14 = v8613;

    // 0x180b90fe9: mov ecx, r15d
    rcx = t27;

    // 0x180b90ff4: mov rax, qword ptr [rbp - 0x100]
    rax = v5899;

    // 0x180b90ffb: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v6093;

    // 0x180b9103b: xor r8, rdi
    r8 = v8714;

    // 0x180b91042: mov rax, r8
    rax = v8723;

    // 0x180b91049: mov r10, r8
    r10 = v8723;

    // 0x180b9104c: mov ecx, r15d
    rcx = t28;

    // 0x180b9105f: mov rbx, rax
    rbx = v8766;

    // 0x180b91077: add r9, rdx
    r9 = v8443;

    // 0x180b9107a: mov rax, r10
    rax = v8797;

    // 0x180b91097: mov r11, qword ptr [rbp - 0x90]
    r11 = v7337;

    // 0x180b9109e: mov r10, r11
    r10 = v8845;

    // 0x180b910a1: xor r10, r8
    r10 = t29;

    // 0x180b910a4: imul r10, r8
    r10 = t30;

    // 0x180b910a8: mov rsi, r10
    rsi = v8856;

    // 0x180b910ab: shr rsi, 0x3c
    rsi = t31;

    // 0x180b910af: mov r14, qword ptr [rbp - 0x40]
    r14 = v3359;

    // 0x180b910ba: mov rdx, r10
    rdx = v8856;

    // 0x180b910bf: shr rdx, cl
    rdx = v8888;

    // 0x180b910c2: mov ecx, esi
    rcx = t32;

    // 0x180b910c4: shr rdx, cl
    rdx = t33;

    // 0x180b910cb: add r13, r9
    r13 = v8815;

    // 0x180b910ce: xor rdx, r10
    rdx = t34;

    // 0x180b910d1: imul rdx, r8
    rdx = t35;

    // 0x180b910df: mov r9, r11
    r9 = v8845;

    // 0x180b910e2: xor r9, r8
    r9 = t36;

    // 0x180b910e5: imul r9, r8
    r9 = t37;

    // 0x180b910e9: mov rsi, r9
    rsi = v8943;

    // 0x180b910ec: shr rsi, 0x3c
    rsi = t38;

    // 0x180b910f0: mov r10, r9
    r10 = v8943;

    // 0x180b910f5: shr r10, cl
    r10 = v8956;

    // 0x180b910f8: mov ecx, esi
    rcx = t39;

    // 0x180b910fa: shr r10, cl
    r10 = t40;

    // 0x180b910fd: xor r10, r9
    r10 = t41;

    // 0x180b91100: imul r10, r8
    r10 = t42;

    // 0x180b91104: xor r10, rdx
    r10 = t43;

    // 0x180b91111: xor rcx, r10
    rcx = t44;

    // 0x180b91114: mov rdi, rcx
    rdi = v8997;

    // 0x180b91128: mov r9, r11
    r9 = v8845;

    // 0x180b9112b: xor r9, r8
    r9 = t45;

    // 0x180b9112e: imul r9, r8
    r9 = t46;

    // 0x180b91132: mov rsi, r9
    rsi = v9028;

    // 0x180b91135: shr rsi, 0x3c
    rsi = t47;

    // 0x180b91139: mov r10, r9
    r10 = v9028;

    // 0x180b9113e: shr r10, cl
    r10 = v9041;

    // 0x180b91141: mov ecx, esi
    rcx = t48;

    // 0x180b91143: shr r10, cl
    r10 = t49;

    // 0x180b91146: xor r10, r9
    r10 = t50;

    // 0x180b91149: imul r10, r8
    r10 = t51;

    // 0x180b9114d: xor r10, rdx
    r10 = t52;

    // 0x180b9115a: xor rsi, r10
    rsi = t53;

    // 0x180b91167: mov r14, qword ptr [rbp - 0x48]
    r14 = v3950;

    // 0x180b91185: imul r8, rcx
    r8 = v9113;

    // 0x180b91189: mov rcx, rdi
    rcx = v9004;

    // 0x180b9118c: or rcx, rsi
    rcx = t54;

    // 0x180b9118f: sete bl
    rbx = t55;

    // 0x180b9119c: mov r10, r11
    r10 = v8845;

    // 0x180b9119f: mov r12, r11
    r12 = v8845;

    // 0x180b911a2: xor r10, r9
    r10 = t56;

    // 0x180b911a5: imul r10, r9
    r10 = t57;

    // 0x180b911a9: mov rsi, r10
    rsi = v9162;

    // 0x180b911ac: shr rsi, 0x3c
    rsi = t58;

    // 0x180b911b0: mov r11, r10
    r11 = v9162;

    // 0x180b911b5: shr r11, cl
    r11 = v9175;

    // 0x180b911b8: mov ecx, esi
    rcx = t59;

    // 0x180b911ba: shr r11, cl
    r11 = t60;

    // 0x180b911bd: mov rcx, qword ptr [rbp - 0x128]
    rcx = v6255;

    // 0x180b911c4: mov rsi, qword ptr [rbp - 0x120]
    rsi = v6319;

    // 0x180b911cb: mov r15, qword ptr [rbp - 0x118]
    r15 = v6338;

    // 0x180b911d6: xor r11, r10
    r11 = t61;

    // 0x180b911d9: imul r11, r9
    r11 = t62;

    // 0x180b911dd: and bl, r14b
    rbx = t63;

    // 0x180b911e0: xor r11, rdx
    r11 = t64;

    // 0x180b911ef: xor rsi, r11
    rsi = t65;

    // 0x180b911f9: sete cl
    rcx = t66;

    // 0x180b911fc: mov r9, rcx
    r9 = v9265;

    // 0x180b91209: mov r11, r12
    r11 = v9153;

    // 0x180b9120c: xor r11, r10
    r11 = t67;

    // 0x180b9120f: imul r11, r10
    r11 = t68;

    // 0x180b91213: mov rsi, r11
    rsi = v9280;

    // 0x180b91216: shr rsi, 0x3c
    rsi = t69;

    // 0x180b9121a: mov r12, r11
    r12 = v9280;

    // 0x180b9121f: shr r12, cl
    r12 = v9293;

    // 0x180b91222: mov ecx, esi
    rcx = t70;

    // 0x180b91224: shr r12, cl
    r12 = t71;

    // 0x180b91227: movzx eax, bl
    rax = t72;

    // 0x180b9122a: and r9d, eax
    r9 = t73;

    // 0x180b91231: xor r12, r11
    r12 = t74;

    // 0x180b91234: imul r12, r10
    r12 = t75;

    // 0x180b91238: xor r12, rdx
    r12 = t76;

    // 0x180b9123b: sub r12, r13
    r12 = t77;

    // 0x180b91245: mov r15, r8
    r15 = v9134;

    // 0x180b9124f: sub r12, r8
    r12 = t78;

    // 0x180b9125c: add r8, r12
    r8 = t79;

    // 0x180b91269: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v6131;

    // 0x180b91270: mov r11, rsi
    r11 = v9407;

    // 0x180b91273: xor r11, r10
    r11 = v9405;

    // 0x180b9127a: mov rax, r11
    rax = v9418;

    // 0x180b91281: mov rdx, r11
    rdx = v9418;

    // 0x180b912a3: mov rbx, rsi
    rbx = v9407;

    // 0x180b912a6: xor rbx, r11
    rbx = v9460;

    // 0x180b912ad: mov rax, rbx
    rax = v9471;

    // 0x180b912b4: mov r12, rbx
    r12 = v9471;

    // 0x180b912cd: imul r8, r9
    r8 = t80;

    // 0x180b912d1: mov rax, qword ptr [rbp - 0x40]
    rax = v3359;

    // 0x180b912d5: mov r9, qword ptr [rbp - 0x70]
    r9 = v4036;

    // 0x180b912dc: lea r11, [r15 + r8]
    r11 = t81;

    // 0x180b912e0: add r11, r13
    r11 = t82;

    // 0x180b912ed: sub r13, r11
    r13 = t83;

    // 0x180b912fa: imul r13, rax
    r13 = v9546;

    // 0x180b91326: mov rbx, rsi
    rbx = v9407;

    // 0x180b91329: xor rbx, r10
    rbx = v9606;

    // 0x180b91330: mov rax, rbx
    rax = v9617;

    // 0x180b91337: mov r12, rbx
    r12 = v9617;

    // 0x180b91378: mov rax, rsi
    rax = v9407;

    // 0x180b9137b: xor rax, r10
    rax = v9703;

    // 0x180b91382: mov r9, rax
    r9 = v9714;

    // 0x180b91389: mov r12, rax
    r12 = v9714;

    // 0x180b91398: mov rcx, qword ptr [rbp - 0x160]
    rcx = v6666;

    // 0x180b9139f: mov r9, qword ptr [rbp - 0x138]
    r9 = v6894;

    // 0x180b913a6: mov r15, qword ptr [rbp - 0x130]
    r15 = v6922;

    // 0x180b913e0: xor rsi, r9
    rsi = v9810;

    // 0x180b913e7: mov rax, rsi
    rax = v9819;

    // 0x180b913ee: mov r12, rsi
    r12 = v9819;

    // 0x180b91403: mov rcx, rax
    rcx = v9861;

    // 0x180b9141e: sub r12, r8
    r12 = t84;

    // 0x180b91421: sub r12, r13
    r12 = t85;

    // 0x180b9142e: add rax, r12
    rax = t86;

    // 0x180b91431: add r11, qword ptr [rbp - 0xa8]
    r11 = t87;

    // 0x180b91438: add r11, r13
    r11 = t88;

    // 0x180b91445: add rdx, r11
    rdx = t89;

    // 0x180b91453: add rdx, rax
    rdx = v9948;

    // 0x180b9145d: mov rax, qword ptr [rbp - 0x118]
    rax = v9247;

    // 0x180b91464: or rax, qword ptr [rbp - 0x1d0]
    rax = t90;

    // 0x180b9146b: mov rsi, qword ptr [rbp - 0x1e0]
    rsi = v7636;

    // 0x180b91472: mov rdi, qword ptr [rbp - 0x1d8]
    rdi = v7662;

    // 0x180b91479: sub rdi, rsi
    rdi = t91;

    // 0x180b9147c: or rcx, qword ptr [rbp - 0xa0]
    rcx = v9554;

    // 0x180b91483: mov r15, rcx
    r15 = v10011;

    // 0x180b91486: or rax, qword ptr [rbp - 0xc0]
    rax = t92;

    // 0x180b9148d: setne al
    rax = t93;

    // 0x180b91499: mov r9, qword ptr [rbp - 0x10]
    r9 = v8425;

    // 0x180b914aa: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v8571;

    // 0x180b914b8: mov r14, qword ptr [rbp - 0x240]
    r14 = v3920;

    // 0x180b914c2: or cl, al
    rcx = t94;

    // 0x180b914cb: mov rax, qword ptr [rbp - 0x158]
    rax = v7020;

    // 0x180b914d2: mov rdx, qword ptr [rbp - 0x150]
    rdx = v7046;

    // 0x180b914d9: lea rax, [rdx + rax]
    rax = v10085;

    // 0x180b914f7: mov r10, qword ptr [rbp - 0x88]
    r10 = v9121;

    // 0x180b91501: movzx r11d, cl
    r11 = t95;

    // 0x180b91505: and r11d, eax
    r11 = t96;

    // 0x180b91508: or r11, r15
    r11 = t97;

    // 0x180b9150b: imul r11, rdi
    r11 = t98;

    // 0x180b9150f: add r11, rsi
    r11 = t99;

    // 0x180b9151c: mov r12, qword ptr [rbp - 0x40]
    r12 = v3359;

    // 0x180b91523: mov rsi, qword ptr [rbp - 0x1e8]
    rsi = v7649;

    // 0x180b9152a: sub rsi, rcx
    rsi = t100;

    // 0x180b91537: add rax, rsi
    rax = t101;

    // 0x180b9153a: mov rdi, qword ptr [rbp - 0x20]
    rdi = v8374;

    // 0x180b9154f: add rcx, rdi
    rcx = v10166;

    // 0x180b91562: imul rsi, r9
    rsi = v10226;

    // 0x180b91566: add rdi, rsi
    rdi = v10234;

    // 0x180b91569: sub rax, rdi
    rax = t102;

    // 0x180b9156c: mov rdi, rax
    rdi = v10246;

    // 0x180b91587: sub r9, rdi
    r9 = v10277;

    // 0x180b91597: imul r8, r10
    r8 = v10295;

    // 0x180b9159b: sub rax, rdi
    rax = v10246;

    // 0x180b9159e: sub rax, r8
    rax = t103;

    // 0x180b915a1: mov rdx, qword ptr [rbp - 0x80]
    rdx = v9319;

    // 0x180b915a5: imul rax, rdx
    rax = t104;

    // 0x180b915bc: sub r9, rdi
    r9 = v10346;

    // 0x180b915c2: sub r9, rax
    r9 = t105;

    // 0x180b915cf: add rbx, r9
    rbx = t106;

    // 0x180b915d5: add rsi, rdi
    rsi = v10388;

    // 0x180b915db: add rsi, rax
    rsi = t107;

    // 0x180b915e8: add rax, rsi
    rax = t108;

    // 0x180b915f2: imul rbx, r15
    rbx = v10380;

    // 0x180b915f6: add rax, rbx
    rax = t109;

    // 0x180b91613: or r9, r14
    r9 = v10067;

    // 0x180b91616: mov rax, qword ptr [rbp - 0x90]
    rax = v7337;

    // 0x180b9161d: mov rcx, qword ptr [rbp - 0x1f0]
    rcx = v7403;

    // 0x180b91624: sub rax, rcx
    rax = t110;

    // 0x180b91627: or r9, r15
    r9 = v10018;

    // 0x180b9162a: or r9, rdx
    r9 = t111;

    // 0x180b9162d: imul r9, rax
    r9 = t112;

    // 0x180b91631: add r9, rcx
    r9 = t113;

    // 0x180b91643: mov rdi, qword ptr [rbp - 0x18]
    rdi = v8017;

    // 0x180b9164d: mov rax, qword ptr [rbp - 0x60]
    rax = v6227;

    // 0x180b91651: mov r10, qword ptr [rbp - 0x28]
    r10 = v7688;

    // 0x180b91658: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v6131;

    // 0x180b9165f: mov r8, qword ptr [rbp - 0x30]
    r8 = v7675;

    // 0x180b9166e: mov rsi, rdi
    rsi = v10542;

    // 0x180b91679: mov r14, rdi
    r14 = v10592;

    // 0x180b9167c: add r14, rax
    r14 = v10560;

    // 0x180b9167f: mov r13, rsi
    r13 = v10588;

    // 0x180b91685: mov rdx, rdi
    rdx = v10592;

    // 0x180b91690: sbb rcx, rsi
    rcx = v10626;

    // 0x180b91693: mov rax, qword ptr [rbp - 0x208]
    rax = v7263;

    // 0x180b9169a: sub rax, rdi
    rax = v10636;

    // 0x180b9169d: mov rdi, qword ptr [rbp - 0x210]
    rdi = v7286;

    // 0x180b916a4: sbb rdi, rsi
    rdi = v10646;

    // 0x180b916aa: mov rsi, qword ptr [rbp - 0x10]
    rsi = v8425;

    // 0x180b916b6: add r14, rax
    r14 = v10598;

    // 0x180b916b9: mov rsi, rax
    rsi = v10664;

    // 0x180b916bf: mov rax, qword ptr [rbp - 0x238]
    rax = v7090;

    // 0x180b916c6: mov rbx, qword ptr [rbp - 0x150]
    rbx = v10089;

    // 0x180b916e6: sub rdx, rsi
    rdx = v10618;

    // 0x180b916e9: sbb rcx, rdi
    rcx = v10628;

    // 0x180b916ec: movsd xmm0, qword ptr [rbp - 0x1f8]
    zmm0 = t114;

    // 0x180b916f4: mov rax, r10
    rax = v10564;

    // 0x180b916f7: add rax, rdx
    rax = v10753;

    // 0x180b916fe: mov r10, r8
    r10 = v10576;

    // 0x180b91701: adc r10, rcx
    r10 = v10774;

    // 0x180b91708: movsd xmm1, qword ptr [rbp - 0x200]
    zmm1 = t115;

    // 0x180b91718: mov r8, rax
    r8 = v10755;

    // 0x180b9171f: add r14, r8
    r14 = v10668;

    // 0x180b91725: movlhps xmm1, xmm0
    zmm1 = t116;

    // 0x180b91728: mov rbx, qword ptr [rbp - 0x48]
    rbx = v3950;

    // 0x180b9172f: mov rdi, r8
    rdi = v10815;

    // 0x180b9173a: sbb rsi, r10
    rsi = v10857;

    // 0x180b91747: mov rax, qword ptr [rbp - 0x228]
    rax = v7240;

    // 0x180b91753: mov r12, qword ptr [rbp - 0x218]
    r12 = v7423;

    // 0x180b9175a: add r12, rdx
    r12 = v10890;

    // 0x180b9175d: mov r15, qword ptr [rbp - 0x38]
    r15 = v7444;

    // 0x180b91761: adc r15, rcx
    r15 = t117;

    // 0x180b91764: sub r12, r8
    r12 = v10892;

    // 0x180b91767: sbb r15, r10
    r15 = t118;

    // 0x180b9176e: imul r15, rbx
    r15 = v10918;

    // 0x180b91776: imul r12, rbx
    r12 = v10910;

    // 0x180b9177a: add r14, r12
    r14 = t119;

    // 0x180b9177d: adc r13, r15
    r13 = t120;

    // 0x180b91780: mov rax, qword ptr [rbp - 0x188]
    rax = v2673;

    // 0x180b91787: mov rbx, qword ptr [rbp - 0x98]
    rbx = v9971;

    // 0x180b91791: sub rdi, r12
    rdi = t121;

    // 0x180b91794: sbb rsi, r15
    rsi = t122;

    // 0x180b9179b: add rdi, qword ptr [rbp - 0x28]
    rdi = t123;

    // 0x180b9179f: adc rsi, qword ptr [rbp - 0x30]
    rsi = t124;

    // 0x180b917a3: mov r11, qword ptr [rbp - 0x148]
    r11 = v10445;

    // 0x180b917b1: mov r11, qword ptr [rbp - 0x80]
    r11 = v9319;

    // 0x180b917b5: imul rsi, r11
    rsi = t125;

    // 0x180b917b9: imul rdi, r11
    rdi = t126;

    // 0x180b917bd: add r14, rdi
    r14 = t127;

    // 0x180b917c0: adc r13, rsi
    r13 = t128;

    // 0x180b917c3: mov r11, qword ptr [rbp - 0x70]
    r11 = v4036;

    // 0x180b917ec: add rdx, qword ptr [rbp - 0x168]
    rdx = v7505;

    // 0x180b91801: sub rdx, r8
    rdx = v11112;

    // 0x180b91804: sbb rcx, r10
    rcx = v11120;

    // 0x180b91807: sub rdx, r12
    rdx = t121;

    // 0x180b9180a: sbb rcx, qword ptr [rbp - 0x38]
    rcx = t129;

    // 0x180b9180e: sub rdx, rdi
    rdx = t130;

    // 0x180b91811: sbb rcx, rsi
    rcx = t131;

    // 0x180b91814: imul rcx, r15
    rcx = v11179;

    // 0x180b91818: imul rdx, r15
    rdx = v11171;

    // 0x180b9181c: add rdx, r14
    rdx = t132;

    // 0x180b9181f: adc rcx, r13
    rcx = t133;

    // 0x180b91830: mov r12, rax
    r12 = v10972;

    // 0x180b91833: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v6131;

    // 0x180b9183a: mov rax, rsi
    rax = v11235;

    // 0x180b9183d: mov rdx, qword ptr [rbp - 0x60]
    rdx = v6227;

    // 0x180b91844: mov rcx, qword ptr [rbp - 0x20]
    rcx = v8374;

    // 0x180b9184c: add rdx, rcx
    rdx = v11239;

    // 0x180b9184f: mov r14, qword ptr [rbp - 0xb0]
    r14 = v6586;

    // 0x180b9185e: add rcx, r14
    rcx = v11273;

    // 0x180b91861: sub rax, rcx
    rax = v11241;

    // 0x180b91864: mov rcx, qword ptr [rbp - 0x58]
    rcx = v8766;

    // 0x180b91868: or rcx, qword ptr [rbp - 0x88]
    rcx = v9121;

    // 0x180b9186f: mov r10, qword ptr [rbp - 0x80]
    r10 = v9319;

    // 0x180b91873: or rcx, r10
    rcx = t134;

    // 0x180b91876: imul rax, rcx
    rax = t135;

    // 0x180b9187a: mov rcx, qword ptr [rbp - 0x78]
    rcx = v6721;

    // 0x180b91881: sub rcx, r14
    rcx = v11317;

    // 0x180b91884: sub rcx, rax
    rcx = t136;

    // 0x180b91887: imul rcx, qword ptr [rbp - 0x130]
    rcx = v11333;

    // 0x180b9188f: add r14, rdx
    r14 = v11255;

    // 0x180b91892: add r14, rax
    r14 = t137;

    // 0x180b91895: add r14, rcx
    r14 = t138;

    // 0x180b91898: mov r9, qword ptr [rbp - 0x178]
    r9 = v7716;

    // 0x180b9189f: mov rcx, rsi
    rcx = v11235;

    // 0x180b918a2: sub r9, rsi
    r9 = v11369;

    // 0x180b918ab: mov r13, qword ptr [rbp - 0x180]
    r13 = v7703;

    // 0x180b918b2: sbb r13, r11
    r13 = v11383;

    // 0x180b918b5: mov rax, qword ptr [rbp - 0x158]
    rax = v10464;

    // 0x180b918c8: mov rdi, rsi
    rdi = v11411;

    // 0x180b918d3: mov rax, rsi
    rax = v11424;

    // 0x180b918d6: add rax, rcx
    rax = v11371;

    // 0x180b918d9: mov rdx, rcx
    rdx = v11371;

    // 0x180b918dc: mov rcx, rdi
    rcx = v11420;

    // 0x180b918e2: mov rbx, qword ptr [rbp - 0x90]
    rbx = v7337;

    // 0x180b918e9: sub rbx, rdx
    rbx = v11450;

    // 0x180b918f2: sbb r8, r8
    r8 = t139;

    // 0x180b918f5: mov rdx, rsi
    rdx = v11424;

    // 0x180b918fb: sbb r11, rdi
    r11 = v11381;

    // 0x180b918fe: sub rbx, rsi
    rbx = v11452;

    // 0x180b91901: sbb r8, rdi
    r8 = t140;

    // 0x180b91904: mov rsi, qword ptr [rbp - 0x48]
    rsi = v10840;

    // 0x180b91908: imul r8, rsi
    r8 = v11496;

    // 0x180b9190c: imul rbx, rsi
    rbx = v11488;

    // 0x180b91910: add rax, rbx
    rax = v11510;

    // 0x180b91913: adc rcx, r8
    rcx = t141;

    // 0x180b9191e: sub rdx, rbx
    rdx = t142;

    // 0x180b91921: mov rsi, r11
    rsi = v11480;

    // 0x180b91924: sbb rsi, r8
    rsi = t143;

    // 0x180b91927: mov r8, r9
    r8 = v11373;

    // 0x180b9192a: add r8, rdx
    r8 = v11541;

    // 0x180b9192d: mov rdi, r13
    rdi = v11385;

    // 0x180b91930: adc rdi, rsi
    rdi = t144;

    // 0x180b91933: imul rdi, r10
    rdi = t145;

    // 0x180b91937: imul r8, r10
    r8 = t146;

    // 0x180b9193b: add rax, r8
    rax = t147;

    // 0x180b9193e: adc rcx, rdi
    rcx = t148;

    // 0x180b91941: sub rdx, r8
    rdx = t149;

    // 0x180b91944: sbb rsi, rdi
    rsi = t150;

    // 0x180b91947: imul rsi, r15
    rsi = v11611;

    // 0x180b9194b: imul rdx, r15
    rdx = v11603;

    // 0x180b9194f: add rdx, rax
    rdx = t151;

    // 0x180b91952: adc rsi, rcx
    rsi = t152;

    // 0x180b91965: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v7623;

    // 0x180b9196c: mov rcx, qword ptr [rbp - 0x170]
    rcx = v7943;

    // 0x180b91983: mov rsi, rcx
    rsi = v11669;

    // 0x180b91993: mov rdi, qword ptr [rbp - 0x58]
    rdi = v8766;

    // 0x180b9199b: add rcx, rax
    rcx = v11691;

    // 0x180b919cc: mov rcx, qword ptr [rbp - 0x20]
    rcx = v8374;

    // 0x180b919ec: add rcx, rdx
    rcx = v11767;

    // 0x180b919ef: imul rcx, qword ptr [rbp - 0x10]
    rcx = v11769;

    // 0x180b91a08: sub rdx, rsi
    rdx = v11781;

    // 0x180b91a18: imul rdi, qword ptr [rbp - 0x88]
    rdi = v11813;

    // 0x180b91a30: imul r8, r10
    r8 = t153;

    // 0x180b91a34: sub rdx, r8
    rdx = t154;

    // 0x180b91a41: add r9, rdx
    r9 = t155;

    // 0x180b91a44: imul r9, qword ptr [rbp - 0xa0]
    r9 = v11857;

    // 0x180b91a4c: sub rdx, r9
    rdx = t156;

    // 0x180b91a59: add r10, rdx
    r10 = t157;

    // 0x180b91a64: add rax, qword ptr [rbp - 0x1b8]
    rax = v4775;

    // 0x180b91a6e: add rax, rsi
    rax = v11899;

    // 0x180b91a74: add rax, r8
    rax = t158;

    // 0x180b91a77: add rax, r9
    rax = t159;

    // 0x180b91a7a: add rax, r10
    rax = v11931;

    // 0x180b91a87: add rcx, rax
    rcx = t160;

    // 0x180b91a8a: add rcx, qword ptr [rbp - 0x98]
    rcx = t161;

    // 0x180b91a98: pop rbp
    rbp = v2057;

    // 0x1803a2f7e: mov rsp, r12
    rsp = v11233;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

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
    rcx = v10154;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v11030;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v10521;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v2051;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v2247;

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
    zmm1 = t162;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v11361;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = t163;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x180185a9d: mov rsi, rdx
    rsi = v12007;

    // 0x180185aa0: mov rbx, rcx
    rbx = v12005;

    // 0x180185aad: mov rdx, rcx
    rdx = v12005;

    // 0x180185ab0: imul rdx, rax
    rdx = t164;

    // 0x180185ab4: mov r15, rdx
    r15 = v12159;

    // 0x180185ab7: shr r15, 0x20
    r15 = t165;

    // 0x180185abb: mov rcx, rdx
    rcx = v12159;

    // 0x180185abe: shr rcx, 0x3c
    rcx = t166;

    // 0x180185ac2: shr r15, cl
    r15 = t167;

    // 0x180185ac5: xor r15, rdx
    r15 = t168;

    // 0x180185ac8: imul r15, rax
    r15 = t169;

    // 0x180185acc: xor r15, rbx
    r15 = t170;

    // 0x180185ad9: imul rax, r15
    rax = t171;

    // 0x180185ae4: neg rax
    rax = t172;

    // 0x180185ae7: mov rdi, qword ptr [rcx + rax]
    rdi = 0x0;

    // 0x180185af5: imul rax, r15
    rax = t173;

    // 0x180185b00: neg rax
    rax = t174;

    // 0x180185b03: mov rcx, qword ptr [rcx + rax]
    rcx = 0x0;

    // 0x180185b11: imul rax, r15
    rax = t175;

    // 0x180185b1c: neg rax
    rax = t176;

    // 0x180185b1f: mov r14, qword ptr [rdx + rax]
    r14 = 0x0;

    // 0x180185b2d: imul rax, r15
    rax = t177;

    // 0x180185b38: neg rax
    rax = t178;

    // 0x180185b3b: mov rdx, qword ptr [rdx + rax]
    rdx = 0x0;

    // 0x180185b49: imul rax, r15
    rax = t179;

    // 0x180185b57: xor r8, rbx
    r8 = t180;

    // 0x180185b5a: xor r8, rax
    r8 = t181;

    // 0x180185b67: imul rax, r15
    rax = t182;

    // 0x180185b72: sub r9, rax
    r9 = t183;

    // 0x180185b75: call r9
    rsp = 0x7fff001fef98;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t184;
    *(uint8_t*)0x7fff001fee4e = t185;
    *(uint8_t*)0x7fff001fee4d = t186;
    *(uint8_t*)0x7fff001fee4c = t187;
    *(uint8_t*)0x7fff001fee4b = t188;
    *(uint8_t*)0x7fff001fee4a = t189;
    *(uint8_t*)0x7fff001fee49 = t190;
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
    *(uint8_t*)0x7fff001fee7f = t191;
    *(uint8_t*)0x7fff001fee7e = t192;
    *(uint8_t*)0x7fff001fee7d = t193;
    *(uint8_t*)0x7fff001fee7c = t194;
    *(uint8_t*)0x7fff001fee7b = t195;
    *(uint8_t*)0x7fff001fee7a = t196;
    *(uint8_t*)0x7fff001fee79 = t197;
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
    *(uint8_t*)0x7fff001fee27 = t198;
    *(uint8_t*)0x7fff001fee26 = t199;
    *(uint8_t*)0x7fff001fee25 = t200;
    *(uint8_t*)0x7fff001fee24 = t201;
    *(uint8_t*)0x7fff001fee23 = t202;
    *(uint8_t*)0x7fff001fee22 = t203;
    *(uint8_t*)0x7fff001fee21 = t204;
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
    *(uint8_t*)0x7fff001feebf = t205;
    *(uint8_t*)0x7fff001feebe = t206;
    *(uint8_t*)0x7fff001feebd = t207;
    *(uint8_t*)0x7fff001feebc = t208;
    *(uint8_t*)0x7fff001feebb = t209;
    *(uint8_t*)0x7fff001feeba = t210;
    *(uint8_t*)0x7fff001feeb9 = t211;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t212;
    *(uint8_t*)0x7fff001feec6 = t213;
    *(uint8_t*)0x7fff001feec5 = t214;
    *(uint8_t*)0x7fff001feec4 = t215;
    *(uint8_t*)0x7fff001feec3 = t216;
    *(uint8_t*)0x7fff001feec2 = t217;
    *(uint8_t*)0x7fff001feec1 = t218;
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
    *(uint8_t*)0x7fff001feee7 = t219;
    *(uint8_t*)0x7fff001feee6 = t220;
    *(uint8_t*)0x7fff001feee5 = t221;
    *(uint8_t*)0x7fff001feee4 = t222;
    *(uint8_t*)0x7fff001feee3 = t223;
    *(uint8_t*)0x7fff001feee2 = t224;
    *(uint8_t*)0x7fff001feee1 = t225;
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
    *(uint8_t*)0x7fff001feeff = t226;
    *(uint8_t*)0x7fff001feefe = t227;
    *(uint8_t*)0x7fff001feefd = t228;
    *(uint8_t*)0x7fff001feefc = t229;
    *(uint8_t*)0x7fff001feefb = t230;
    *(uint8_t*)0x7fff001feefa = t231;
    *(uint8_t*)0x7fff001feef9 = t232;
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
    *(uint8_t*)0x7fff001fef0f = t233;
    *(uint8_t*)0x7fff001fef0e = t234;
    *(uint8_t*)0x7fff001fef0d = t235;
    *(uint8_t*)0x7fff001fef0c = t236;
    *(uint8_t*)0x7fff001fef0b = t237;
    *(uint8_t*)0x7fff001fef0a = t238;
    *(uint8_t*)0x7fff001fef09 = t239;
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
    *(uint8_t*)0x7fff001fef37 = t240;
    *(uint8_t*)0x7fff001fef36 = t241;
    *(uint8_t*)0x7fff001fef35 = t242;
    *(uint8_t*)0x7fff001fef34 = t243;
    *(uint8_t*)0x7fff001fef33 = t244;
    *(uint8_t*)0x7fff001fef32 = t245;
    *(uint8_t*)0x7fff001fef31 = t246;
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
    *(uint8_t*)0x7fff001fef67 = t247;
    *(uint8_t*)0x7fff001fef66 = t248;
    *(uint8_t*)0x7fff001fef65 = t249;
    *(uint8_t*)0x7fff001fef64 = t250;
    *(uint8_t*)0x7fff001fef63 = t251;
    *(uint8_t*)0x7fff001fef62 = t252;
    *(uint8_t*)0x7fff001fef61 = t253;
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
    *(uint8_t*)0x7fff001fef7f = t254;
    *(uint8_t*)0x7fff001fef7e = t255;
    *(uint8_t*)0x7fff001fef7d = t256;
    *(uint8_t*)0x7fff001fef7c = t257;
    *(uint8_t*)0x7fff001fef7b = t258;
    *(uint8_t*)0x7fff001fef7a = t259;
    *(uint8_t*)0x7fff001fef79 = t260;
    *(uint64_t*)0x7fff001fef78 = v2053;

    // 0x180390208: movups xmmword ptr [rsp + 0x148], xmm1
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
    *(uint8_t*)0x7fff001fefbf = t261;
    *(uint8_t*)0x7fff001fefbe = t262;
    *(uint8_t*)0x7fff001fefbd = t263;
    *(uint8_t*)0x7fff001fefbc = t264;
    *(uint8_t*)0x7fff001fefbb = t265;
    *(uint8_t*)0x7fff001fefba = t266;
    *(uint8_t*)0x7fff001fefb9 = t267;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803c857f: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x180046329: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x18004633a: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x180b8fdfc: push rbp
    *(uint8_t*)0x7fff001fee37 = t261;
    *(uint8_t*)0x7fff001fee36 = t262;
    *(uint8_t*)0x7fff001fee35 = t263;
    *(uint8_t*)0x7fff001fee34 = t264;
    *(uint8_t*)0x7fff001fee33 = t265;
    *(uint8_t*)0x7fff001fee32 = t266;
    *(uint8_t*)0x7fff001fee31 = t267;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180b8fe0f: mov qword ptr [rbp - 0x188], r12
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x7f;
    *(uint8_t*)0x7fff001fecac = 0xff;
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x1f;
    *(uint8_t*)0x7fff001feca9 = 0xee;
    *(uint64_t*)0x7fff001feca8 = v2673;

    // 0x180b8fe22: mov dword ptr [rbp - 0x60], eax
    *(uint32_t*)0x7fff001fedd0 = 0x0;

    // 0x180b8fe35: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v2838;

    // 0x180b8fe3f: mov dword ptr [rbp - 0x90], eax
    *(uint32_t*)0x7fff001feda0 = 0x0;

    // 0x180b8fe45: cmp edx, r8d
    *(bytes<0>*)<sym> = 0x8;

    // 0x180b8fe5f: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v2917;

    // 0x180b8fe63: cmp ecx, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180b8ff96: cmp r14, rax
    *(bytes<0>*)<sym> = 0x4c6c58cbbc543c2;

    // 0x180b8ffa3: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v3298;

    // 0x180b8ffb8: cmp r12, rax
    *(bytes<0>*)<sym> = 0xa2afdfc80f94d4f9;

    // 0x180b8ffbb: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x180b8ffcc: cmp r12, rax
    *(bytes<0>*)<sym> = 0xa2afdfc80f94d4fa;

    // 0x180b8ffd6: mov qword ptr [rbp - 0x68], r8
    *(uint64_t*)0x7fff001fedc8 = v3361;

    // 0x180b8ffe3: mov dword ptr [rbp - 0x180], eax
    *(uint32_t*)0x7fff001fecb0 = 0x0;

    // 0x180b8fff8: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v3401;

    // 0x180b8fffe: mov dword ptr [rbp - 0xb0], edi
    *(uint32_t*)0x7fff001fed80 = 0x0;

    // 0x180b90006: cmp r15d, 8
    *(bytes<0>*)<sym> = 0x0;

    // 0x180b90021: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v3474;

    // 0x180b90025: test ecx, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180b90146: cmp r12, rax
    *(bytes<0>*)<sym> = 0xc3c6b7618dfa07d0;

    // 0x180b90153: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v3851;

    // 0x180b9017b: cmp r9, rax
    *(bytes<0>*)<sym> = 0x62a70643883e99f7;

    // 0x180b90181: mov qword ptr [rbp - 0x240], rcx
    *(uint8_t*)0x7fff001febf7 = 0x0;
    *(uint8_t*)0x7fff001febf6 = 0x0;
    *(uint8_t*)0x7fff001febf5 = 0x0;
    *(uint8_t*)0x7fff001febf4 = 0x0;
    *(uint8_t*)0x7fff001febf3 = 0x0;
    *(uint8_t*)0x7fff001febf2 = 0x0;
    *(uint8_t*)0x7fff001febf1 = 0x0;
    *(uint64_t*)0x7fff001febf0 = v3920;

    // 0x180b90194: cmp r9, rax
    *(bytes<0>*)<sym> = 0x62a70643883e99f8;

    // 0x180b9019a: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v3950;

    // 0x180b901b6: mov qword ptr [rbp - 0xa0], rax
    *(uint64_t*)0x7fff001fed90 = v3987;

    // 0x180b901c9: cmp r9, rax
    *(bytes<0>*)<sym> = 0x19ebfc2b202f9454;

    // 0x180b901cf: mov qword ptr [rbp - 0x40], r9
    *(uint8_t*)0x7fff001fedf7 = 0xec;
    *(uint8_t*)0x7fff001fedf6 = 0x97;
    *(uint8_t*)0x7fff001fedf5 = 0x66;
    *(uint8_t*)0x7fff001fedf4 = 0xe9;
    *(uint8_t*)0x7fff001fedf3 = 0x8d;
    *(uint8_t*)0x7fff001fedf2 = 0x8f;
    *(uint8_t*)0x7fff001fedf1 = 0x5;
    *(uint64_t*)0x7fff001fedf0 = v3359;

    // 0x180b901d6: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v4036;

    // 0x180b901ed: mov qword ptr [rbp - 0xa8], rcx
    *(uint64_t*)0x7fff001fed88 = v4055;

    // 0x180b90202: mov qword ptr [rbp - 0x78], rdi
    *(uint64_t*)0x7fff001fedb8 = v4084;

    // 0x180b90206: cmp r10, rcx
    *(bytes<0>*)<sym> = v4075;

    // 0x180b90321: cmp r12, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x180b90339: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v4452;

    // 0x180b90385: mov qword ptr [rbp - 0x168], rsi
    *(uint64_t*)0x7fff001fecc8 = v4554;

    // 0x180b903de: mov qword ptr [rbp - 0x170], rcx
    *(uint64_t*)0x7fff001fecc0 = v4669;

    // 0x180b90444: mov qword ptr [rbp - 0x1b8], rcx
    *(uint8_t*)0x7fff001fec7f = 0x0;
    *(uint8_t*)0x7fff001fec7e = 0x0;
    *(uint8_t*)0x7fff001fec7d = 0x0;
    *(uint8_t*)0x7fff001fec7c = 0x1;
    *(uint8_t*)0x7fff001fec7b = 0x7f;
    *(uint8_t*)0x7fff001fec7a = 0xff;
    *(uint8_t*)0x7fff001fec79 = 0xb6;
    *(uint64_t*)0x7fff001fec78 = v4775;

    // 0x180b90469: mov qword ptr [rbp - 0x140], rcx
    *(uint64_t*)0x7fff001fecf0 = v4820;

    // 0x180b90474: mov qword ptr [rbp - 0x108], r10
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint64_t*)0x7fff001fed28 = v4839;

    // 0x180b90485: mov qword ptr [rbp - 0x178], rax
    *(uint64_t*)0x7fff001fecb8 = v4856;

    // 0x180b90490: mov qword ptr [rbp - 0x110], rbx
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v4875;

    // 0x180b904a8: cmp r9d, 0x18
    *(bytes<0>*)<sym> = 0x0;

    // 0x180b904c1: test edx, 0x7ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180b90505: cmp eax, 0x18
    *(bytes<0>*)<sym> = 0x0;

    // 0x180b9051b: test edi, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180b90572: mov qword ptr [rbp - 0xf0], rdx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x7f;
    *(uint8_t*)0x7fff001fed44 = 0xff;
    *(uint64_t*)0x7fff001fed40 = v5189;

    // 0x180b9058a: cmp rdx, 0x18
    *(bytes<0>*)<sym> = 0x0;

    // 0x180b905ee: mov qword ptr [rbp - 0xc0], rsi
    *(uint64_t*)0x7fff001fed70 = v5400;

    // 0x180b90610: cmp r10d, ebx
    *(bytes<0>*)<sym> = 0x1c;

    // 0x180b9062e: cmp edx, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180b90652: mov qword ptr [rbp - 0xd8], r10
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint64_t*)0x7fff001fed58 = v5527;

    // 0x180b90667: mov qword ptr [rbp - 0xe0], rdx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v5557;

    // 0x180b9067f: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x7f;
    *(uint8_t*)0x7fff001fed4c = 0xff;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x1f;
    *(uint8_t*)0x7fff001fed49 = 0xec;
    *(uint64_t*)0x7fff001fed48 = v5590;

    // 0x180b906a4: cmp r10d, ebx
    *(bytes<0>*)<sym> = 0x28;

    // 0x180b906b7: cmp edx, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180b906e9: cmp eax, dword ptr [rbp - 0x180]
    *(bytes<0>*)<sym> = 0x1c;

    // 0x180b90701: cmp edi, dword ptr [rbp - 0xb0]
    *(bytes<0>*)<sym> = 0x0;

    // 0x180b90756: mov qword ptr [rbp - 0x100], rdi
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x7f;
    *(uint8_t*)0x7fff001fed34 = 0xff;
    *(uint64_t*)0x7fff001fed30 = v5899;

    // 0x180b9076e: cmp rdi, 0x1c
    *(bytes<0>*)<sym> = 0x0;

    // 0x180b907c7: mov qword ptr [rbp - 0xc8], rdx
    *(uint64_t*)0x7fff001fed68 = v6072;

    // 0x180b907d6: mov qword ptr [rbp - 0xf8], r10
    *(uint64_t*)0x7fff001fed38 = v6093;

    // 0x180b907e6: mov qword ptr [rbp - 0xd0], rcx
    *(uint64_t*)0x7fff001fed60 = v6116;

    // 0x180b907fd: cmp edx, dword ptr [rbp - 0x60]
    *(bytes<0>*)<sym> = 0x10;

    // 0x180b90815: cmp ecx, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180b9085e: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = 0xc2;
    *(uint8_t*)0x7fff001fed0e = 0x9d;
    *(uint8_t*)0x7fff001fed0d = 0xb2;
    *(uint8_t*)0x7fff001fed0c = 0x93;
    *(uint64_t*)0x7fff001fed08 = v6255;

    // 0x180b9086f: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v6227;

    // 0x180b90887: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v6319;

    // 0x180b90895: mov qword ptr [rbp - 0x118], r8
    *(uint64_t*)0x7fff001fed18 = v6338;

    // 0x180b908a3: mov qword ptr [rbp - 0xb8], rdi
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v6131;

    // 0x180b908b4: cmp edx, 0x20
    *(bytes<0>*)<sym> = 0x0;

    // 0x180b908c9: test r9d, 0x7ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180b90902: cmp ebx, 0x10
    *(bytes<0>*)<sym> = 0x0;

    // 0x180b9091a: test edx, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180b90943: mov qword ptr [rbp - 0xb0], rbx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v6586;

    // 0x180b9097e: mov qword ptr [rbp - 0x160], rdi
    *(uint64_t*)0x7fff001fecd0 = v6666;

    // 0x180b90996: cmp rdi, qword ptr [rbp - 0xa8]
    *(bytes<0>*)<sym> = v6689;

    // 0x180b909ab: mov qword ptr [rbp - 0x78], rbx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v6721;

    // 0x180b90a36: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x1;
    *(uint64_t*)0x7fff001fecf8 = v6894;

    // 0x180b90a49: mov qword ptr [rbp - 0x130], rbx
    *(uint64_t*)0x7fff001fed00 = v6922;

    // 0x180b90a52: cmp r8d, 0x20
    *(bytes<0>*)<sym> = 0x0;

    // 0x180b90a66: test r11d, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180b90a8f: mov qword ptr [rbp - 0x158], r8
    *(uint64_t*)0x7fff001fecd8 = v7020;

    // 0x180b90a9b: mov qword ptr [rbp - 0x150], r10
    *(uint64_t*)0x7fff001fece0 = v7046;

    // 0x180b90abc: mov qword ptr [rbp - 0x238], rcx
    *(uint8_t*)0x7fff001febff = 0x0;
    *(uint8_t*)0x7fff001febfe = 0x0;
    *(uint8_t*)0x7fff001febfd = 0x7f;
    *(uint8_t*)0x7fff001febfc = 0xff;
    *(uint8_t*)0x7fff001febfb = 0x0;
    *(uint8_t*)0x7fff001febfa = 0x1f;
    *(uint8_t*)0x7fff001febf9 = 0xec;
    *(uint64_t*)0x7fff001febf8 = v7090;

    // 0x180b90add: mov qword ptr [rbp - 0x148], rcx
    *(uint64_t*)0x7fff001fece8 = v7116;

    // 0x180b90aed: mov qword ptr [rbp - 0x220], rax
    *(uint8_t*)0x7fff001fec17 = 0x0;
    *(uint8_t*)0x7fff001fec16 = 0x0;
    *(uint8_t*)0x7fff001fec15 = 0x0;
    *(uint8_t*)0x7fff001fec14 = 0x0;
    *(uint8_t*)0x7fff001fec13 = 0x0;
    *(uint8_t*)0x7fff001fec12 = 0x0;
    *(uint8_t*)0x7fff001fec11 = 0x0;
    *(uint64_t*)0x7fff001fec10 = v7137;

    // 0x180b90b50: mov qword ptr [rbp - 0x228], rdx
    *(uint8_t*)0x7fff001fec0f = 0x69;
    *(uint8_t*)0x7fff001fec0e = 0xce;
    *(uint8_t*)0x7fff001fec0d = 0x3;
    *(uint8_t*)0x7fff001fec0c = 0xe4;
    *(uint8_t*)0x7fff001fec0b = 0xdc;
    *(uint8_t*)0x7fff001fec0a = 0x6e;
    *(uint8_t*)0x7fff001fec09 = 0x48;
    *(uint64_t*)0x7fff001fec08 = v7240;

    // 0x180b90b65: mov qword ptr [rbp - 0x208], rdi
    *(uint8_t*)0x7fff001fec2f = 0x0;
    *(uint8_t*)0x7fff001fec2e = 0x0;
    *(uint8_t*)0x7fff001fec2d = 0x0;
    *(uint8_t*)0x7fff001fec2c = 0x0;
    *(uint8_t*)0x7fff001fec2b = 0x0;
    *(uint8_t*)0x7fff001fec2a = 0x0;
    *(uint8_t*)0x7fff001fec29 = 0x0;
    *(uint64_t*)0x7fff001fec28 = v7263;

    // 0x180b90b79: mov qword ptr [rbp - 0x210], rdx
    *(uint8_t*)0x7fff001fec27 = 0x0;
    *(uint8_t*)0x7fff001fec26 = 0x0;
    *(uint8_t*)0x7fff001fec25 = 0x0;
    *(uint8_t*)0x7fff001fec24 = 0x0;
    *(uint8_t*)0x7fff001fec23 = 0x0;
    *(uint8_t*)0x7fff001fec22 = 0x0;
    *(uint8_t*)0x7fff001fec21 = 0x0;
    *(uint64_t*)0x7fff001fec20 = v7286;

    // 0x180b90bc0: mov qword ptr [rbp - 0x90], r15
    *(uint8_t*)0x7fff001feda7 = t268;
    *(uint8_t*)0x7fff001feda6 = t269;
    *(uint8_t*)0x7fff001feda5 = t270;
    *(uint8_t*)0x7fff001feda4 = t271;
    *(uint8_t*)0x7fff001feda3 = t272;
    *(uint8_t*)0x7fff001feda2 = t273;
    *(uint8_t*)0x7fff001feda1 = t274;
    *(uint64_t*)0x7fff001feda0 = v7337;

    // 0x180b90bcb: cmp r13, rbx
    *(bytes<0>*)<sym> = t275;

    // 0x180b90bce: adc esi, 0
    *(bytes<0>*)<sym> = t276;

    // 0x180b90bd8: mov qword ptr [rbp - 0x1f0], rsi
    *(uint8_t*)0x7fff001fec47 = t277;
    *(uint8_t*)0x7fff001fec46 = t278;
    *(uint8_t*)0x7fff001fec45 = t279;
    *(uint8_t*)0x7fff001fec44 = t280;
    *(uint8_t*)0x7fff001fec43 = t281;
    *(uint8_t*)0x7fff001fec42 = t282;
    *(uint8_t*)0x7fff001fec41 = t283;
    *(uint64_t*)0x7fff001fec40 = v7403;

    // 0x180b90be5: mov qword ptr [rbp - 0x218], rbx
    *(uint8_t*)0x7fff001fec1f = t284;
    *(uint8_t*)0x7fff001fec1e = t285;
    *(uint8_t*)0x7fff001fec1d = t286;
    *(uint8_t*)0x7fff001fec1c = t287;
    *(uint8_t*)0x7fff001fec1b = t288;
    *(uint8_t*)0x7fff001fec1a = t289;
    *(uint8_t*)0x7fff001fec19 = t290;
    *(uint64_t*)0x7fff001fec18 = v7423;

    // 0x180b90bf2: mov qword ptr [rbp - 0x38], r13
    *(uint8_t*)0x7fff001fedff = t291;
    *(uint8_t*)0x7fff001fedfe = t292;
    *(uint8_t*)0x7fff001fedfd = t293;
    *(uint8_t*)0x7fff001fedfc = t294;
    *(uint8_t*)0x7fff001fedfb = t295;
    *(uint8_t*)0x7fff001fedfa = t296;
    *(uint8_t*)0x7fff001fedf9 = t297;
    *(uint64_t*)0x7fff001fedf8 = v7444;

    // 0x180b90c11: mov qword ptr [rbp - 0x168], rsi
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v7505;

    // 0x180b90c1e: mov qword ptr [rbp - 0x230], r15
    *(uint8_t*)0x7fff001fec07 = 0x0;
    *(uint8_t*)0x7fff001fec06 = 0x0;
    *(uint8_t*)0x7fff001fec05 = 0x0;
    *(uint8_t*)0x7fff001fec04 = 0x0;
    *(uint8_t*)0x7fff001fec03 = 0x0;
    *(uint8_t*)0x7fff001fec02 = 0x0;
    *(uint8_t*)0x7fff001fec01 = 0x0;
    *(uint64_t*)0x7fff001fec00 = v7526;

    // 0x180b90c3c: mov qword ptr [rbp - 0x200], rsi
    *(uint8_t*)0x7fff001fec37 = t298;
    *(uint8_t*)0x7fff001fec36 = t299;
    *(uint8_t*)0x7fff001fec35 = t300;
    *(uint8_t*)0x7fff001fec34 = t301;
    *(uint8_t*)0x7fff001fec33 = t302;
    *(uint8_t*)0x7fff001fec32 = t303;
    *(uint8_t*)0x7fff001fec31 = t304;
    *(uint64_t*)0x7fff001fec30 = v7585;

    // 0x180b90c46: mov qword ptr [rbp - 0x1f8], r15
    *(uint8_t*)0x7fff001fec3f = t305;
    *(uint8_t*)0x7fff001fec3e = t306;
    *(uint8_t*)0x7fff001fec3d = t307;
    *(uint8_t*)0x7fff001fec3c = t308;
    *(uint8_t*)0x7fff001fec3b = t309;
    *(uint8_t*)0x7fff001fec3a = t310;
    *(uint8_t*)0x7fff001fec39 = t311;
    *(uint64_t*)0x7fff001fec38 = v7604;

    // 0x180b90c50: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0x55;
    *(uint8_t*)0x7fff001fed8e = 0xba;
    *(uint8_t*)0x7fff001fed8d = 0xd9;
    *(uint8_t*)0x7fff001fed8c = 0x3e;
    *(uint8_t*)0x7fff001fed8b = 0xbb;
    *(uint8_t*)0x7fff001fed8a = 0x61;
    *(uint8_t*)0x7fff001fed89 = 0x7a;
    *(uint64_t*)0x7fff001fed88 = v7623;

    // 0x180b90c5b: mov qword ptr [rbp - 0x1e0], rax
    *(uint8_t*)0x7fff001fec57 = t312;
    *(uint8_t*)0x7fff001fec56 = t313;
    *(uint8_t*)0x7fff001fec55 = t314;
    *(uint8_t*)0x7fff001fec54 = t315;
    *(uint8_t*)0x7fff001fec53 = t316;
    *(uint8_t*)0x7fff001fec52 = t317;
    *(uint8_t*)0x7fff001fec51 = t318;
    *(uint64_t*)0x7fff001fec50 = v7636;

    // 0x180b90c69: mov qword ptr [rbp - 0x1e8], rax
    *(uint8_t*)0x7fff001fec4f = t319;
    *(uint8_t*)0x7fff001fec4e = t320;
    *(uint8_t*)0x7fff001fec4d = t321;
    *(uint8_t*)0x7fff001fec4c = t322;
    *(uint8_t*)0x7fff001fec4b = t323;
    *(uint8_t*)0x7fff001fec4a = t324;
    *(uint8_t*)0x7fff001fec49 = t325;
    *(uint64_t*)0x7fff001fec48 = v7649;

    // 0x180b90c77: mov qword ptr [rbp - 0x1d8], rax
    *(uint8_t*)0x7fff001fec5f = t326;
    *(uint8_t*)0x7fff001fec5e = t327;
    *(uint8_t*)0x7fff001fec5d = t328;
    *(uint8_t*)0x7fff001fec5c = t329;
    *(uint8_t*)0x7fff001fec5b = t330;
    *(uint8_t*)0x7fff001fec5a = t331;
    *(uint8_t*)0x7fff001fec59 = t332;
    *(uint64_t*)0x7fff001fec58 = v7662;

    // 0x180b90c85: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v7675;

    // 0x180b90c90: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v7688;

    // 0x180b90ca2: mov qword ptr [rbp - 0x180], rdx
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint64_t*)0x7fff001fecb0 = v7703;

    // 0x180b90cb0: mov qword ptr [rbp - 0x178], rdx
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint64_t*)0x7fff001fecb8 = v7716;

    // 0x180b90cc5: mov qword ptr [rdx + rcx], rax
    *(uint8_t*)0x7fff001fec97 = t333;
    *(uint8_t*)0x7fff001fec96 = t334;
    *(uint8_t*)0x7fff001fec95 = t335;
    *(uint8_t*)0x7fff001fec94 = t336;
    *(uint8_t*)0x7fff001fec93 = t337;
    *(uint8_t*)0x7fff001fec92 = t338;
    *(uint8_t*)0x7fff001fec91 = t339;
    *(uint64_t*)0x7fff001fec90 = v7701;

    // 0x180b90cee: mov ecx, r15d
    *(bytes<0>*)<sym> = t340;

    // 0x180b90d0e: mov qword ptr [rsi + rax], rcx
    *(uint64_t*)0x7fff001fec90 = v7793;

    // 0x180b90d4b: mov ecx, r15d
    *(bytes<0>*)<sym> = t340;

    // 0x180b90d7e: mov ecx, r15d
    *(bytes<0>*)<sym> = t340;

    // 0x180b90d93: mov qword ptr [rbp - 0x170], r11
    *(uint8_t*)0x7fff001fecc7 = 0x33;
    *(uint8_t*)0x7fff001fecc6 = 0xff;
    *(uint8_t*)0x7fff001fecc5 = 0xe3;
    *(uint8_t*)0x7fff001fecc4 = 0x1b;
    *(uint8_t*)0x7fff001fecc3 = 0xc;
    *(uint8_t*)0x7fff001fecc2 = 0x90;
    *(uint8_t*)0x7fff001fecc1 = 0xe9;
    *(uint64_t*)0x7fff001fecc0 = v7943;

    // 0x180b90db8: cmp r9, rax
    *(bytes<0>*)<sym> = 0xef280298c6ce0b4c;

    // 0x180b90dd0: mov dword ptr [rbp - 0xe0], ebx
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint32_t*)0x7fff001fed50 = 0x1;

    // 0x180b90ddc: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v8017;

    // 0x180b90dfe: mov ecx, r15d
    *(bytes<0>*)<sym> = t340;

    // 0x180b90e13: mov dword ptr [rax + rsi], ecx
    *(uint32_t*)0x7fff001fec80 = 0xf2d5cfd0;

    // 0x180b90e2c: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x60a5e6c09e986042;

    // 0x180b90e32: mov dword ptr [rbp - 0x50], ecx
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint8_t*)0x7fff001fede0 = 0x1;
    *(uint32_t*)0x7fff001fede0 = 0x1;

    // 0x180b90e5c: mov ecx, r15d
    *(bytes<0>*)<sym> = t340;

    // 0x180b90e82: cmp r11, rax
    *(bytes<0>*)<sym> = 0x7beff998f11e7de1;

    // 0x180b90e9e: mov dword ptr [rbp - 0xd8], esi
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint32_t*)0x7fff001fed58 = 0x1;

    // 0x180b90eaa: mov dword ptr [rbp - 0xf0], ecx
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint32_t*)0x7fff001fed40 = 0x0;

    // 0x180b90ed2: mov ecx, r15d
    *(bytes<0>*)<sym> = t341;

    // 0x180b90f02: mov ecx, r15d
    *(bytes<0>*)<sym> = t341;

    // 0x180b90f1a: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v8374;

    // 0x180b90f46: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v8425;

    // 0x180b90f60: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = 0x79;
    *(uint8_t*)0x7fff001fed66 = 0x7d;
    *(uint8_t*)0x7fff001fed65 = 0xc;
    *(uint8_t*)0x7fff001fed64 = 0x8f;
    *(uint8_t*)0x7fff001fed63 = 0x31;
    *(uint8_t*)0x7fff001fed62 = 0xd5;
    *(uint8_t*)0x7fff001fed61 = 0x32;
    *(uint64_t*)0x7fff001fed60 = v8463;

    // 0x180b90f6d: mov dword ptr [rbp - 0x108], eax
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint32_t*)0x7fff001fed28 = 0x0;

    // 0x180b90f91: mov ecx, r15d
    *(bytes<0>*)<sym> = t341;

    // 0x180b90fb8: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = 0x14;
    *(uint8_t*)0x7fff001fed6e = 0x14;
    *(uint8_t*)0x7fff001fed6d = 0x7c;
    *(uint8_t*)0x7fff001fed6c = 0x1;
    *(uint8_t*)0x7fff001fed6b = 0x58;
    *(uint8_t*)0x7fff001fed6a = 0x75;
    *(uint8_t*)0x7fff001fed69 = 0xdb;
    *(uint64_t*)0x7fff001fed68 = v8571;

    // 0x180b90fc5: mov dword ptr [rbp - 0x4c], eax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint32_t*)0x7fff001fede4 = 0x0;

    // 0x180b90fe9: mov ecx, r15d
    *(bytes<0>*)<sym> = t341;

    // 0x180b91002: mov dword ptr [rcx + rax], edi
    *(uint32_t*)0x7fff001fec90 = 0xf;

    // 0x180b9101e: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = 0xc3;
    *(uint8_t*)0x7fff001fed3e = 0x51;
    *(uint8_t*)0x7fff001fed3d = 0x33;
    *(uint8_t*)0x7fff001fed3c = 0x4b;
    *(uint8_t*)0x7fff001fed3b = 0xd0;
    *(uint8_t*)0x7fff001fed3a = 0xba;
    *(uint8_t*)0x7fff001fed39 = 0xf;
    *(uint64_t*)0x7fff001fed38 = v8685;

    // 0x180b9102b: mov dword ptr [rbp - 0x100], eax
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint32_t*)0x7fff001fed30 = 0x0;

    // 0x180b9104c: mov ecx, r15d
    *(bytes<0>*)<sym> = t341;

    // 0x180b91062: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v8766;

    // 0x180b91070: mov qword ptr [rbp - 0x140], r10
    *(uint8_t*)0x7fff001fecf7 = 0xbf;
    *(uint8_t*)0x7fff001fecf6 = 0xc3;
    *(uint8_t*)0x7fff001fecf5 = 0xa7;
    *(uint8_t*)0x7fff001fecf4 = 0xc0;
    *(uint8_t*)0x7fff001fecf3 = 0x47;
    *(uint8_t*)0x7fff001fecf2 = 0xca;
    *(uint8_t*)0x7fff001fecf1 = 0x3e;
    *(uint64_t*)0x7fff001fecf0 = v8797;

    // 0x180b910c2: mov ecx, esi
    *(bytes<0>*)<sym> = t342;

    // 0x180b910f8: mov ecx, esi
    *(bytes<0>*)<sym> = t343;

    // 0x180b91117: mov qword ptr [rbp - 0x1d0], rcx
    *(uint8_t*)0x7fff001fec67 = t344;
    *(uint8_t*)0x7fff001fec66 = t345;
    *(uint8_t*)0x7fff001fec65 = t346;
    *(uint8_t*)0x7fff001fec64 = t347;
    *(uint8_t*)0x7fff001fec63 = t348;
    *(uint8_t*)0x7fff001fec62 = t349;
    *(uint8_t*)0x7fff001fec61 = t350;
    *(uint64_t*)0x7fff001fec60 = v8997;

    // 0x180b91141: mov ecx, esi
    *(bytes<0>*)<sym> = t351;

    // 0x180b9115d: mov qword ptr [rbp - 0xc0], rsi
    *(uint8_t*)0x7fff001fed77 = t352;
    *(uint8_t*)0x7fff001fed76 = t353;
    *(uint8_t*)0x7fff001fed75 = t354;
    *(uint8_t*)0x7fff001fed74 = t355;
    *(uint8_t*)0x7fff001fed73 = t356;
    *(uint8_t*)0x7fff001fed72 = t357;
    *(uint8_t*)0x7fff001fed71 = t358;
    *(uint64_t*)0x7fff001fed70 = v9082;

    // 0x180b9117e: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v9121;

    // 0x180b911b8: mov ecx, esi
    *(bytes<0>*)<sym> = t359;

    // 0x180b911d2: mov qword ptr [r15 + rsi], rcx
    *(uint64_t*)0x7fff001fec80 = v9196;

    // 0x180b911f2: mov qword ptr [rbp - 0x118], rsi
    *(uint8_t*)0x7fff001fed1f = t360;
    *(uint8_t*)0x7fff001fed1e = t361;
    *(uint8_t*)0x7fff001fed1d = t362;
    *(uint8_t*)0x7fff001fed1c = t363;
    *(uint8_t*)0x7fff001fed1b = t364;
    *(uint8_t*)0x7fff001fed1a = t365;
    *(uint8_t*)0x7fff001fed19 = t366;
    *(uint64_t*)0x7fff001fed18 = v9247;

    // 0x180b91222: mov ecx, esi
    *(bytes<0>*)<sym> = t367;

    // 0x180b91227: movzx eax, bl
    *(bytes<0>*)<sym> = t368;
    *(bytes<0>*)<sym> = t369;

    // 0x180b9122a: and r9d, eax
    *(bytes<0>*)<sym> = t370;

    // 0x180b9122d: mov qword ptr [rbp - 0x80], r9
    *(uint8_t*)0x7fff001fedb7 = t371;
    *(uint8_t*)0x7fff001fedb6 = t372;
    *(uint8_t*)0x7fff001fedb5 = t373;
    *(uint8_t*)0x7fff001fedb4 = t374;
    *(uint8_t*)0x7fff001fedb3 = t375;
    *(uint8_t*)0x7fff001fedb2 = t376;
    *(uint8_t*)0x7fff001fedb1 = t377;
    *(uint64_t*)0x7fff001fedb0 = v9319;

    // 0x180b9123e: mov qword ptr [rbp - 0x1c0], r13
    *(uint8_t*)0x7fff001fec77 = 0x84;
    *(uint8_t*)0x7fff001fec76 = 0xef;
    *(uint8_t*)0x7fff001fec75 = 0xca;
    *(uint8_t*)0x7fff001fec74 = 0xa3;
    *(uint8_t*)0x7fff001fec73 = 0x8c;
    *(uint8_t*)0x7fff001fec72 = 0x4;
    *(uint8_t*)0x7fff001fec71 = 0x5e;
    *(uint64_t*)0x7fff001fec70 = v8913;

    // 0x180b91248: mov qword ptr [rbp - 0x1c8], r8
    *(uint8_t*)0x7fff001fec6f = 0xd5;
    *(uint8_t*)0x7fff001fec6e = 0x1d;
    *(uint8_t*)0x7fff001fec6d = 0xb7;
    *(uint8_t*)0x7fff001fec6c = 0xc4;
    *(uint8_t*)0x7fff001fec6b = 0x7e;
    *(uint8_t*)0x7fff001fec6a = 0x65;
    *(uint8_t*)0x7fff001fec69 = 0x9c;
    *(uint64_t*)0x7fff001fec68 = v9134;

    // 0x180b912f3: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v9554;

    // 0x180b9130d: cmp r12, rax
    *(bytes<0>*)<sym> = 0x71c9d4f7bfeba2bd;

    // 0x180b91316: mov dword ptr [rbp - 0x128], ecx
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint32_t*)0x7fff001fed08 = 0x0;

    // 0x180b91361: cmp r12, rax
    *(bytes<0>*)<sym> = 0x16f225b95d80b53b;

    // 0x180b91368: mov dword ptr [rbp - 0x120], edi
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint32_t*)0x7fff001fed10 = 0x0;

    // 0x180b913ad: mov qword ptr [r15 + rcx], r9
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x0;
    *(uint8_t*)0x7fff001fec94 = 0x1;
    *(uint8_t*)0x7fff001fec93 = 0x80;
    *(uint8_t*)0x7fff001fec92 = 0x2f;
    *(uint8_t*)0x7fff001fec91 = 0x32;
    *(uint64_t*)0x7fff001fec90 = v9749;

    // 0x180b913c7: cmp r12, rax
    *(bytes<0>*)<sym> = 0xa9ac7e23d17f87db;

    // 0x180b913d0: mov dword ptr [rbp - 0x138], ecx
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint32_t*)0x7fff001fecf8 = 0x0;

    // 0x180b91448: mov qword ptr [rbp - 0x160], rcx
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v9868;

    // 0x180b91456: mov qword ptr [rbp - 0x98], rdx
    *(uint8_t*)0x7fff001fed9f = t378;
    *(uint8_t*)0x7fff001fed9e = t379;
    *(uint8_t*)0x7fff001fed9d = t380;
    *(uint8_t*)0x7fff001fed9c = t381;
    *(uint8_t*)0x7fff001fed9b = t382;
    *(uint8_t*)0x7fff001fed9a = t383;
    *(uint8_t*)0x7fff001fed99 = t384;
    *(uint64_t*)0x7fff001fed98 = v9971;

    // 0x180b914dd: mov qword ptr [rbp - 0x150], rax
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v10089;

    // 0x180b91501: movzx r11d, cl
    *(bytes<0>*)<sym> = t385;
    *(bytes<0>*)<sym> = t386;

    // 0x180b91505: and r11d, eax
    *(bytes<0>*)<sym> = t387;

    // 0x180b915eb: mov qword ptr [rbp - 0x130], r15
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v10018;

    // 0x180b915f9: mov qword ptr [rbp - 0x148], rax
    *(uint8_t*)0x7fff001fecef = t388;
    *(uint8_t*)0x7fff001fecee = t389;
    *(uint8_t*)0x7fff001feced = t390;
    *(uint8_t*)0x7fff001fecec = t391;
    *(uint8_t*)0x7fff001feceb = t392;
    *(uint8_t*)0x7fff001fecea = t393;
    *(uint8_t*)0x7fff001fece9 = t394;
    *(uint64_t*)0x7fff001fece8 = v10445;

    // 0x180b91608: mov qword ptr [rbp - 0x158], r9
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v10464;

    // 0x180b91649: mov qword ptr [rbp - 0x18], rdi
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v10542;

    // 0x180b916cd: movups xmmword ptr [rax + rbx], xmm0
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x0;
    *(uint8_t*)0x7fff001fec8c = 0x0;
    *(uint8_t*)0x7fff001fec8b = 0x0;
    *(uint8_t*)0x7fff001fec8a = 0x0;
    *(uint8_t*)0x7fff001fec89 = 0x0;
    *(uint8_t*)0x7fff001fec88 = 0x0;
    *(uint8_t*)0x7fff001fec87 = 0x59;
    *(uint8_t*)0x7fff001fec86 = 0xbf;
    *(uint8_t*)0x7fff001fec85 = 0x9b;
    *(uint8_t*)0x7fff001fec84 = 0x40;
    *(uint8_t*)0x7fff001fec83 = 0x57;
    *(uint8_t*)0x7fff001fec82 = 0x80;
    *(uint8_t*)0x7fff001fec81 = 0xe;
    *(uint128_t*)0x7fff001fec80 = 0x59bf9b4057800eae;

    // 0x180b916ec: movsd xmm0, qword ptr [rbp - 0x1f8]
    *(bytes<0>*)<sym> = t395;

    // 0x180b916fa: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0xff;
    *(uint8_t*)0x7fff001fee0e = 0xff;
    *(uint8_t*)0x7fff001fee0d = 0xff;
    *(uint8_t*)0x7fff001fee0c = 0xff;
    *(uint8_t*)0x7fff001fee0b = 0xff;
    *(uint8_t*)0x7fff001fee0a = 0xff;
    *(uint8_t*)0x7fff001fee09 = 0xff;
    *(uint64_t*)0x7fff001fee08 = v10755;

    // 0x180b91704: mov qword ptr [rbp - 0x30], r10
    *(uint8_t*)0x7fff001fee07 = 0xff;
    *(uint8_t*)0x7fff001fee06 = 0xff;
    *(uint8_t*)0x7fff001fee05 = 0xff;
    *(uint8_t*)0x7fff001fee04 = 0xff;
    *(uint8_t*)0x7fff001fee03 = 0xff;
    *(uint8_t*)0x7fff001fee02 = 0xff;
    *(uint8_t*)0x7fff001fee01 = 0xff;
    *(uint64_t*)0x7fff001fee00 = v10776;

    // 0x180b91708: movsd xmm1, qword ptr [rbp - 0x200]
    *(bytes<0>*)<sym> = t396;

    // 0x180b91710: mov qword ptr [rbp - 0x68], rbx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v10727;

    // 0x180b91725: movlhps xmm1, xmm0
    *(bytes<0>*)<sym> = t397;

    // 0x180b9174e: movups xmmword ptr [r12 + rax], xmm1
    *(uint8_t*)0x7fff001ff2cf = t305;
    *(uint8_t*)0x7fff001ff2ce = t306;
    *(uint8_t*)0x7fff001ff2cd = t307;
    *(uint8_t*)0x7fff001ff2cc = t308;
    *(uint8_t*)0x7fff001ff2cb = t309;
    *(uint8_t*)0x7fff001ff2ca = t310;
    *(uint8_t*)0x7fff001ff2c9 = t311;
    *(uint8_t*)0x7fff001ff2c8 = t398;
    *(uint8_t*)0x7fff001ff2c7 = t298;
    *(uint8_t*)0x7fff001ff2c6 = t299;
    *(uint8_t*)0x7fff001ff2c5 = t300;
    *(uint8_t*)0x7fff001ff2c4 = t301;
    *(uint8_t*)0x7fff001ff2c3 = t302;
    *(uint8_t*)0x7fff001ff2c2 = t303;
    *(uint8_t*)0x7fff001ff2c1 = t304;
    *(uint128_t*)0x7fff001ff2c0 = v10835;

    // 0x180b9176a: mov qword ptr [rbp - 0x48], rbx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v10840;

    // 0x180b91772: mov qword ptr [rbp - 0x38], r15
    *(uint8_t*)0x7fff001fedff = t399;
    *(uint8_t*)0x7fff001fedfe = t400;
    *(uint8_t*)0x7fff001fedfd = t401;
    *(uint8_t*)0x7fff001fedfc = t402;
    *(uint8_t*)0x7fff001fedfb = t403;
    *(uint8_t*)0x7fff001fedfa = t404;
    *(uint8_t*)0x7fff001fedf9 = t405;
    *(uint64_t*)0x7fff001fedf8 = v10937;

    // 0x180b9178e: mov qword ptr [rax], rbx
    *(uint8_t*)0x7fff001fee47 = t406;
    *(uint8_t*)0x7fff001fee46 = t407;
    *(uint8_t*)0x7fff001fee45 = t408;
    *(uint8_t*)0x7fff001fee44 = t409;
    *(uint8_t*)0x7fff001fee43 = t410;
    *(uint8_t*)0x7fff001fee42 = t411;
    *(uint8_t*)0x7fff001fee41 = t412;
    *(uint64_t*)0x7fff001fee40 = v10974;

    // 0x180b91797: mov qword ptr [rax + 0x78], r11
    *(uint8_t*)0x7fff001feebf = t413;
    *(uint8_t*)0x7fff001feebe = t414;
    *(uint8_t*)0x7fff001feebd = t415;
    *(uint8_t*)0x7fff001feebc = t416;
    *(uint8_t*)0x7fff001feebb = t417;
    *(uint8_t*)0x7fff001feeba = t418;
    *(uint8_t*)0x7fff001feeb9 = t419;
    *(uint64_t*)0x7fff001feeb8 = v10154;

    // 0x180b917aa: mov qword ptr [rax + 0x80], r11
    *(uint8_t*)0x7fff001feec7 = t420;
    *(uint8_t*)0x7fff001feec6 = t421;
    *(uint8_t*)0x7fff001feec5 = t422;
    *(uint8_t*)0x7fff001feec4 = t423;
    *(uint8_t*)0x7fff001feec3 = t424;
    *(uint8_t*)0x7fff001feec2 = t425;
    *(uint8_t*)0x7fff001feec1 = t426;
    *(uint64_t*)0x7fff001feec0 = v11030;

    // 0x180b917fa: mov qword ptr [rax + 0xb8], r9
    *(uint8_t*)0x7fff001feeff = t427;
    *(uint8_t*)0x7fff001feefe = t428;
    *(uint8_t*)0x7fff001feefd = t429;
    *(uint8_t*)0x7fff001feefc = t430;
    *(uint8_t*)0x7fff001feefb = t431;
    *(uint8_t*)0x7fff001feefa = t432;
    *(uint8_t*)0x7fff001feef9 = t433;
    *(uint64_t*)0x7fff001feef8 = v10521;

    // 0x180b91822: mov qword ptr [rax + 0x148], rcx
    *(uint8_t*)0x7fff001fef8f = t434;
    *(uint8_t*)0x7fff001fef8e = t435;
    *(uint8_t*)0x7fff001fef8d = t436;
    *(uint8_t*)0x7fff001fef8c = t437;
    *(uint8_t*)0x7fff001fef8b = t438;
    *(uint8_t*)0x7fff001fef8a = t439;
    *(uint8_t*)0x7fff001fef89 = t440;
    *(uint64_t*)0x7fff001fef88 = v11203;

    // 0x180b91829: mov qword ptr [rax + 0x140], rdx
    *(uint8_t*)0x7fff001fef87 = t441;
    *(uint8_t*)0x7fff001fef86 = t442;
    *(uint8_t*)0x7fff001fef85 = t443;
    *(uint8_t*)0x7fff001fef84 = t444;
    *(uint8_t*)0x7fff001fef83 = t445;
    *(uint8_t*)0x7fff001fef82 = t446;
    *(uint8_t*)0x7fff001fef81 = t447;
    *(uint64_t*)0x7fff001fef80 = v11195;

    // 0x180b91916: mov qword ptr [r12 + 0x170], r14
    *(uint8_t*)0x7fff001fefb7 = t448;
    *(uint8_t*)0x7fff001fefb6 = t449;
    *(uint8_t*)0x7fff001fefb5 = t450;
    *(uint8_t*)0x7fff001fefb4 = t451;
    *(uint8_t*)0x7fff001fefb3 = t452;
    *(uint8_t*)0x7fff001fefb2 = t453;
    *(uint8_t*)0x7fff001fefb1 = t454;
    *(uint64_t*)0x7fff001fefb0 = v11361;

    // 0x180b91955: mov qword ptr [r12 + 0x188], rsi
    *(uint8_t*)0x7fff001fefcf = t455;
    *(uint8_t*)0x7fff001fefce = t456;
    *(uint8_t*)0x7fff001fefcd = t457;
    *(uint8_t*)0x7fff001fefcc = t458;
    *(uint8_t*)0x7fff001fefcb = t459;
    *(uint8_t*)0x7fff001fefca = t460;
    *(uint8_t*)0x7fff001fefc9 = t461;
    *(uint64_t*)0x7fff001fefc8 = v11635;

    // 0x180b9195d: mov qword ptr [r12 + 0x180], rdx
    *(uint8_t*)0x7fff001fefc7 = t462;
    *(uint8_t*)0x7fff001fefc6 = t463;
    *(uint8_t*)0x7fff001fefc5 = t464;
    *(uint8_t*)0x7fff001fefc4 = t465;
    *(uint8_t*)0x7fff001fefc3 = t466;
    *(uint8_t*)0x7fff001fefc2 = t467;
    *(uint8_t*)0x7fff001fefc1 = t468;
    *(uint64_t*)0x7fff001fefc0 = v11627;

    // 0x180b9199e: mov qword ptr [r12 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v11705;

    // 0x180b919ba: mov qword ptr [r12 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v11734;

    // 0x1803a2f81: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3a;
    *(uint8_t*)0x7fff001fee39 = 0x2f;
    *(uint64_t*)0x7fff001fee38 = 0x1803a2f86;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    *(bytes<0>*)<sym> = t469;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    *(bytes<0>*)<sym> = t470;

    // 0x1803a2f8e: call 0x180185a90
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3a;
    *(uint8_t*)0x7fff001feff9 = 0x2f;
    *(uint64_t*)0x7fff001feff8 = 0x1803a2f93;

    // 0x180185a90: push r15
    *(uint8_t*)0x7fff001feff7 = t471;
    *(uint8_t*)0x7fff001feff6 = t472;
    *(uint8_t*)0x7fff001feff5 = t473;
    *(uint8_t*)0x7fff001feff4 = t474;
    *(uint8_t*)0x7fff001feff3 = t475;
    *(uint8_t*)0x7fff001feff2 = t476;
    *(uint8_t*)0x7fff001feff1 = t477;
    *(uint64_t*)0x7fff001feff0 = v12013;

    // 0x180185a92: push r14
    *(uint8_t*)0x7fff001fefef = t478;
    *(uint8_t*)0x7fff001fefee = t479;
    *(uint8_t*)0x7fff001fefed = t480;
    *(uint8_t*)0x7fff001fefec = t481;
    *(uint8_t*)0x7fff001fefeb = t482;
    *(uint8_t*)0x7fff001fefea = t483;
    *(uint8_t*)0x7fff001fefe9 = t484;
    *(uint64_t*)0x7fff001fefe8 = v12017;

    // 0x180185a94: push r12
    *(uint8_t*)0x7fff001fefe7 = 0x0;
    *(uint8_t*)0x7fff001fefe6 = 0x0;
    *(uint8_t*)0x7fff001fefe5 = 0x60;
    *(uint8_t*)0x7fff001fefe4 = 0x0;
    *(uint8_t*)0x7fff001fefe3 = 0x0;
    *(uint8_t*)0x7fff001fefe2 = 0x0;
    *(uint8_t*)0x7fff001fefe1 = 0x4;
    *(uint64_t*)0x7fff001fefe0 = v12027;

    // 0x180185a96: push rsi
    *(uint8_t*)0x7fff001fefdf = t485;
    *(uint8_t*)0x7fff001fefde = t486;
    *(uint8_t*)0x7fff001fefdd = t487;
    *(uint8_t*)0x7fff001fefdc = t488;
    *(uint8_t*)0x7fff001fefdb = t489;
    *(uint8_t*)0x7fff001fefda = t490;
    *(uint8_t*)0x7fff001fefd9 = t491;
    *(uint64_t*)0x7fff001fefd8 = v12033;

    // 0x180185a97: push rdi
    *(uint8_t*)0x7fff001fefd7 = t492;
    *(uint8_t*)0x7fff001fefd6 = t493;
    *(uint8_t*)0x7fff001fefd5 = t494;
    *(uint8_t*)0x7fff001fefd4 = t495;
    *(uint8_t*)0x7fff001fefd3 = t496;
    *(uint8_t*)0x7fff001fefd2 = t497;
    *(uint8_t*)0x7fff001fefd1 = t498;
    *(uint64_t*)0x7fff001fefd0 = v11991;

    // 0x180185a98: push rbx
    *(uint8_t*)0x7fff001fefcf = t499;
    *(uint8_t*)0x7fff001fefce = t500;
    *(uint8_t*)0x7fff001fefcd = t501;
    *(uint8_t*)0x7fff001fefcc = t502;
    *(uint8_t*)0x7fff001fefcb = t503;
    *(uint8_t*)0x7fff001fefca = t504;
    *(uint8_t*)0x7fff001fefc9 = t505;
    *(uint64_t*)0x7fff001fefc8 = v12025;

    // 0x180185b75: call r9
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x1;
    *(uint8_t*)0x7fff001fef9b = 0x80;
    *(uint8_t*)0x7fff001fef9a = 0x18;
    *(uint8_t*)0x7fff001fef99 = 0x5b;
    *(uint64_t*)0x7fff001fef98 = 0x180185b78;

    // 0xc81c892fb47dc2da: add byte ptr [rax], al
    *(uint8_t*)0x0 = t506;
    *(uint8_t*)0x0 = t506;

    // 0xc81c892fb47dc2dc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t507;
    *(uint8_t*)0x0 = t507;

    // 0xc81c892fb47dc2de: add byte ptr [rax], al
    *(uint8_t*)0x0 = t508;
    *(uint8_t*)0x0 = t508;

    // 0xc81c892fb47dc2e0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t509;
    *(uint8_t*)0x0 = t509;

    // 0xc81c892fb47dc2e2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t510;
    *(uint8_t*)0x0 = t510;

    // 0xc81c892fb47dc2e4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t511;
    *(uint8_t*)0x0 = t511;

    // 0xc81c892fb47dc2e6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t512;
    *(uint8_t*)0x0 = t512;

    // 0xc81c892fb47dc2e8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t513;
    *(uint8_t*)0x0 = t513;

    // 0xc81c892fb47dc2ea: add byte ptr [rax], al
    *(uint8_t*)0x0 = t514;
    *(uint8_t*)0x0 = t514;

    // 0xc81c892fb47dc2ec: add byte ptr [rax], al
    *(uint8_t*)0x0 = t515;
    *(uint8_t*)0x0 = t515;

    // 0xc81c892fb47dc2ee: add byte ptr [rax], al
    *(uint8_t*)0x0 = t516;
    *(uint8_t*)0x0 = t516;

    // 0xc81c892fb47dc2f0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t517;
    *(uint8_t*)0x0 = t517;

    // 0xc81c892fb47dc2f2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t518;
    *(uint8_t*)0x0 = t518;

    // 0xc81c892fb47dc2f4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t519;
    *(uint8_t*)0x0 = t519;

    // 0xc81c892fb47dc2f6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t520;
    *(uint8_t*)0x0 = t520;

    // 0xc81c892fb47dc2f8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t521;
    *(uint8_t*)0x0 = t521;

    // 0xc81c892fb47dc2fa: add byte ptr [rax], al
    *(uint8_t*)0x0 = t522;
    *(uint8_t*)0x0 = t522;

    // 0xc81c892fb47dc2fc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t523;
    *(uint8_t*)0x0 = t523;

    // 0xc81c892fb47dc2fe: add byte ptr [rax], al
    *(uint8_t*)0x0 = t524;
    *(uint8_t*)0x0 = t524;

    // 0xc81c892fb47dc300: add byte ptr [rax], al
    *(uint8_t*)0x0 = t525;
    *(uint8_t*)0x0 = t525;

    // 0xc81c892fb47dc302: add byte ptr [rax], al
    *(uint8_t*)0x0 = t526;
    *(uint8_t*)0x0 = t526;

    // 0xc81c892fb47dc304: add byte ptr [rax], al
    *(uint8_t*)0x0 = t527;
    *(uint8_t*)0x0 = t527;

    // 0xc81c892fb47dc306: add byte ptr [rax], al
    *(uint8_t*)0x0 = t528;
    *(uint8_t*)0x0 = t528;

    // 0xc81c892fb47dc308: add byte ptr [rax], al
    *(uint8_t*)0x0 = t529;
    *(uint8_t*)0x0 = t529;

    // 0xc81c892fb47dc30a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t530;
    *(uint8_t*)0x0 = t530;

    // 0xc81c892fb47dc30c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t531;
    *(uint8_t*)0x0 = t531;

    // 0xc81c892fb47dc30e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t532;
    *(uint8_t*)0x0 = t532;

    // 0xc81c892fb47dc310: add byte ptr [rax], al
    *(uint8_t*)0x0 = t533;
    *(uint8_t*)0x0 = t533;

    // 0xc81c892fb47dc312: add byte ptr [rax], al
    *(uint8_t*)0x0 = t534;
    *(uint8_t*)0x0 = t534;

    // 0xc81c892fb47dc314: add byte ptr [rax], al
    *(uint8_t*)0x0 = t535;
    *(uint8_t*)0x0 = t535;

    // 0xc81c892fb47dc316: add byte ptr [rax], al
    *(uint8_t*)0x0 = t536;
    *(uint8_t*)0x0 = t536;

    // 0xc81c892fb47dc318: add byte ptr [rax], al
    *(uint8_t*)0x0 = t537;
    *(uint8_t*)0x0 = t537;

    // 0xc81c892fb47dc31a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t538;
    *(uint8_t*)0x0 = t538;

    // 0xc81c892fb47dc31c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t539;
    *(uint8_t*)0x0 = t539;

    // 0xc81c892fb47dc31e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t540;
    *(uint8_t*)0x0 = t540;

    // 0xc81c892fb47dc320: add byte ptr [rax], al
    *(uint8_t*)0x0 = t541;
    *(uint8_t*)0x0 = t541;

    // 0xc81c892fb47dc322: add byte ptr [rax], al
    *(uint8_t*)0x0 = t542;
    *(uint8_t*)0x0 = t542;

    // 0xc81c892fb47dc324: add byte ptr [rax], al
    *(uint8_t*)0x0 = t543;
    *(uint8_t*)0x0 = t543;

    // 0xc81c892fb47dc326: add byte ptr [rax], al
    *(uint8_t*)0x0 = t544;
    *(uint8_t*)0x0 = t544;

    // 0xc81c892fb47dc328: add byte ptr [rax], al
    *(uint8_t*)0x0 = t545;
    *(uint8_t*)0x0 = t545;

    // 0xc81c892fb47dc32a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t546;
    *(uint8_t*)0x0 = t546;
```
