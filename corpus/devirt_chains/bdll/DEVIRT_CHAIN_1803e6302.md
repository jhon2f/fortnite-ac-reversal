# Devirtualized pseudocode — chain bdll_1803e6302

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803e6302` |
| seed | `0x8cb10b42153e9b7a` |
| insns_emulated | `4000` |
| expected_insns | `2366` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xc81c892fb47dcebe` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 2214 |
| raw mem_writes | 5205 |
| stmts after lifting | 4455 |
| constant-only writes before fold | 2835 |
| constant-only writes after fold  | 2835 |
| byte-stores coalesced | 314 |
| stmts killed by DCE | 2063 |
| CSE duplicate RHS avoided | 21 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 2.09 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fef98
   rip = 0xc81c892fb47dcec0
```

## CSE common sub-expressions

```
    t1 = (v3003 + v2053)
    t2 = (v3614 - v3585)
    t3 = (v3604 + v3616)
    t4 = (v3640 - v3634)
    t5 = (v3634 + v3585)
    t6 = -(v3666)
    t7 = (v3676 + v3666)
    t8 = (v3932 - v3905)
    t9 = (v3948 + v3905)
   t10 = (v3964 + v3956)
   t11 = (v3966 + v3976)
   t12 = (v3612 - v4212)
   t13 = (v4233 + v4241)
   t14 = (v4265 - v4259)
   t15 = (v4259 + v4212)
   t16 = (v4813 - v4786)
   t17 = (v4805 + v4815)
   t18 = (v4837 - v4831)
   t19 = (v4831 + v4786)
   t20 = (v5656 + v5663)
   t21 = (v5665 - v5160)
   t22 = (v5683 - v5693)
   t23 = (v5724 + v5716)
   t24 = (v5777 - v5775)
   t25 = (v5756 + v5779)
   t26 = (v5841 - v5816)
   t27 = (v5816 + v5857)
   t28 = (v5876 + v5851)
   t29 = (v5901 - v5903)
   t30 = (v5905 + v5894)
   t31 = (v5921 + v5913)
   t32 = (v7823 - v7825)
   t33 = (v7889 + v7825)
   t34 = (v7934 - v7927)
   t35 = (v7944 + v7936)
   t36 = (v7960 + v7954)
   t37 = (v8076 * v8078)
   t38 = (v8147 * v8113)
   t39 = (v8149 - v8119)
   t40 = (v8167 - v8163)
   t41 = (v8276 + v8268)
   t42 = (v8852 & v8839)
   t43 = (0x10 + v8719)
   t44 = (v8861 & v8839)
   t45 = (v8870 >> 0x23)
   t46 = zext<?>(v8887)
   t47 = (v8888 << 0x23)
   t48 = (v8896 | v8863)
   t49 = (v8972 + v8964)
   t50 = (v8964 + v2053)
   t51 = (v9046 - v9059)
   t52 = (v9170 - v9073)
   t53 = zext<?>(v9536)
   t54 = zext<?>(v9598)
   t55 = zext<?>(v9601)
   t56 = (v9944 + v9942)
   t57 = (v13081 + v11039)
   t58 = (v13104 - v13106)
   t59 = (v13139 - v13131)
   t60 = (v13189 - v13171)
   t61 = (v13310 - v13303)
   t62 = (v13312 + v13320)
   t63 = (v13344 - v13336)
   t64 = (v13346 + v13320)
   t65 = (v13397 - v13390)
   t66 = (v13530 + v13399)
   t67 = (v13409 + v13540)
   t68 = (v13565 - v13567)
   t69 = (v13588 * v13563)
   t70 = (v13590 - v13596)
   t71 = -(v13596)
   t72 = (v13706 - v10977)
   t73 = (v13716 + v13708)
   t74 = (v13726 + v10997)
   t75 = (v13762 + v11039)
   t76 = -(v13567)
   t77 = -((v13594 + zext<?>(v13778)))
   t78 = (v13794 + zext<?>(v13988))
   t79 = -(v13794)
   t80 = -(zext<?>(v14163))
   t81 = zext<?>(v14209)
   t82 = (v14236 - v14205)
   t83 = -(zext<?>(v14240))
   t84 = (v14248 - zext<?>(v14258))
   t85 = (v14215 + zext<?>(v14282))
   t86 = (v14311 - zext<?>(v14305))
   t87 = (v14313 - zext<?>(v14338))
   t88 = (v14288 + zext<?>(v14373))
   t89 = zext<?>(v14847)
   t90 = zext<?>(v14858)
   t91 = (v14965 * v14963)
   t92 = (v14971 >> 0x20)
   t93 = (v14980 >> 0x3c)
   t94 = (v14973 >> (zext<64>(extract<7:0>(v14982)) & 0x3f))
   t95 = (v14989 ^ v14967)
   t96 = (v14996 * v14963)
   t97 = (v15003 ^ v14961)
   t98 = (v15014 * v15007)
   t99 = -(v15016)
  t100 = (v15032 * v15007)
  t101 = -(v15034)
  t102 = (v15050 * v15007)
  t103 = -(v15052)
  t104 = (v15068 * v15007)
  t105 = -(v15070)
  t106 = (v15086 * v15007)
  t107 = (v15092 ^ v14961)
  t108 = (v15094 ^ v15088)
  t109 = (v15108 * v15007)
  t110 = (v15114 - v15110)
  t111 = extract<63:56>(v2059)
  t112 = extract<55:48>(v2059)
  t113 = extract<47:40>(v2059)
  t114 = extract<39:32>(v2059)
  t115 = extract<31:24>(v2059)
  t116 = extract<23:16>(v2059)
  t117 = extract<15:8>(v2059)
  t118 = extract<63:56>(v2050)
  t119 = extract<55:48>(v2050)
  t120 = extract<47:40>(v2050)
  t121 = extract<39:32>(v2050)
  t122 = extract<31:24>(v2050)
  t123 = extract<23:16>(v2050)
  t124 = extract<15:8>(v2050)
  t125 = extract<63:56>(v2056)
  t126 = extract<55:48>(v2056)
  t127 = extract<47:40>(v2056)
  t128 = extract<39:32>(v2056)
  t129 = extract<31:24>(v2056)
  t130 = extract<23:16>(v2056)
  t131 = extract<15:8>(v2056)
  t132 = extract<63:56>(v2048)
  t133 = extract<55:48>(v2048)
  t134 = extract<47:40>(v2048)
  t135 = extract<39:32>(v2048)
  t136 = extract<31:24>(v2048)
  t137 = extract<23:16>(v2048)
  t138 = extract<15:8>(v2048)
  t139 = extract<63:56>(v2049)
  t140 = extract<55:48>(v2049)
  t141 = extract<47:40>(v2049)
  t142 = extract<39:32>(v2049)
  t143 = extract<31:24>(v2049)
  t144 = extract<23:16>(v2049)
  t145 = extract<15:8>(v2049)
  t146 = extract<63:56>(v2055)
  t147 = extract<55:48>(v2055)
  t148 = extract<47:40>(v2055)
  t149 = extract<39:32>(v2055)
  t150 = extract<31:24>(v2055)
  t151 = extract<23:16>(v2055)
  t152 = extract<15:8>(v2055)
  t153 = extract<63:56>(v2054)
  t154 = extract<55:48>(v2054)
  t155 = extract<47:40>(v2054)
  t156 = extract<39:32>(v2054)
  t157 = extract<31:24>(v2054)
  t158 = extract<23:16>(v2054)
  t159 = extract<15:8>(v2054)
  t160 = extract<63:56>(v2051)
  t161 = extract<55:48>(v2051)
  t162 = extract<47:40>(v2051)
  t163 = extract<39:32>(v2051)
  t164 = extract<31:24>(v2051)
  t165 = extract<23:16>(v2051)
  t166 = extract<15:8>(v2051)
  t167 = extract<63:56>(v2247)
  t168 = extract<55:48>(v2247)
  t169 = extract<47:40>(v2247)
  t170 = extract<39:32>(v2247)
  t171 = extract<31:24>(v2247)
  t172 = extract<23:16>(v2247)
  t173 = extract<15:8>(v2247)
  t174 = extract<63:56>(v2058)
  t175 = extract<55:48>(v2058)
  t176 = extract<47:40>(v2058)
  t177 = extract<39:32>(v2058)
  t178 = extract<31:24>(v2058)
  t179 = extract<23:16>(v2058)
  t180 = extract<15:8>(v2058)
  t181 = extract<63:56>(v2053)
  t182 = extract<55:48>(v2053)
  t183 = extract<47:40>(v2053)
  t184 = extract<39:32>(v2053)
  t185 = extract<31:24>(v2053)
  t186 = extract<23:16>(v2053)
  t187 = extract<15:8>(v2053)
  t188 = extract<63:56>(v2057)
  t189 = extract<55:48>(v2057)
  t190 = extract<47:40>(v2057)
  t191 = extract<39:32>(v2057)
  t192 = extract<31:24>(v2057)
  t193 = extract<23:16>(v2057)
  t194 = extract<15:8>(v2057)
  t195 = extract<63:56>(v3032)
  t196 = extract<55:48>(v3032)
  t197 = extract<47:40>(v3032)
  t198 = extract<39:32>(v3032)
  t199 = extract<31:24>(v3032)
  t200 = extract<23:16>(v3032)
  t201 = extract<15:8>(v3032)
  t202 = extract<63:56>(v3045)
  t203 = extract<55:48>(v3045)
  t204 = extract<47:40>(v3045)
  t205 = extract<39:32>(v3045)
  t206 = extract<31:24>(v3045)
  t207 = extract<23:16>(v3045)
  t208 = extract<15:8>(v3045)
  t209 = extract<63:56>(v3058)
  t210 = extract<55:48>(v3058)
  t211 = extract<47:40>(v3058)
  t212 = extract<39:32>(v3058)
  t213 = extract<31:24>(v3058)
  t214 = extract<23:16>(v3058)
  t215 = extract<15:8>(v3058)
  t216 = extract<63:56>(v3071)
  t217 = extract<55:48>(v3071)
  t218 = extract<47:40>(v3071)
  t219 = extract<39:32>(v3071)
  t220 = extract<31:24>(v3071)
  t221 = extract<23:16>(v3071)
  t222 = extract<15:8>(v3071)
  t223 = extract<63:56>(v3084)
  t224 = extract<55:48>(v3084)
  t225 = extract<47:40>(v3084)
  t226 = extract<39:32>(v3084)
  t227 = extract<31:24>(v3084)
  t228 = extract<23:16>(v3084)
  t229 = extract<15:8>(v3084)
  t230 = extract<63:56>(v3110)
  t231 = extract<55:48>(v3110)
  t232 = extract<47:40>(v3110)
  t233 = extract<39:32>(v3110)
  t234 = extract<31:24>(v3110)
  t235 = extract<23:16>(v3110)
  t236 = extract<15:8>(v3110)
  t237 = extract<63:56>(v3680)
  t238 = extract<55:48>(v3680)
  t239 = extract<47:40>(v3680)
  t240 = extract<39:32>(v3680)
  t241 = extract<31:24>(v3680)
  t242 = extract<23:16>(v3680)
  t243 = extract<15:8>(v3680)
  t244 = extract<63:56>(v3980)
  t245 = extract<55:48>(v3980)
  t246 = extract<47:40>(v3980)
  t247 = extract<39:32>(v3980)
  t248 = extract<31:24>(v3980)
  t249 = extract<23:16>(v3980)
  t250 = extract<15:8>(v3980)
  t251 = extract<63:56>(v5726)
  t252 = extract<55:48>(v5726)
  t253 = extract<47:40>(v5726)
  t254 = extract<39:32>(v5726)
  t255 = extract<31:24>(v5726)
  t256 = extract<23:16>(v5726)
  t257 = extract<15:8>(v5726)
  t258 = extract<63:56>(v6202)
  t259 = extract<55:48>(v6202)
  t260 = extract<47:40>(v6202)
  t261 = extract<39:32>(v6202)
  t262 = extract<31:24>(v6202)
  t263 = extract<23:16>(v6202)
  t264 = extract<15:8>(v6202)
  t265 = extract<63:56>(v6217)
  t266 = extract<55:48>(v6217)
  t267 = extract<47:40>(v6217)
  t268 = extract<39:32>(v6217)
  t269 = extract<31:24>(v6217)
  t270 = extract<23:16>(v6217)
  t271 = extract<15:8>(v6217)
  t272 = extract<63:56>(v5884)
  t273 = extract<55:48>(v5884)
  t274 = extract<47:40>(v5884)
  t275 = extract<39:32>(v5884)
  t276 = extract<31:24>(v5884)
  t277 = extract<23:16>(v5884)
  t278 = extract<15:8>(v5884)
  t279 = extract<63:56>(v7893)
  t280 = extract<55:48>(v7893)
  t281 = extract<47:40>(v7893)
  t282 = extract<39:32>(v7893)
  t283 = extract<31:24>(v7893)
  t284 = extract<23:16>(v7893)
  t285 = extract<15:8>(v7893)
  t286 = extract<63:56>(v7968)
  t287 = extract<55:48>(v7968)
  t288 = extract<47:40>(v7968)
  t289 = extract<39:32>(v7968)
  t290 = extract<31:24>(v7968)
  t291 = extract<23:16>(v7968)
  t292 = extract<15:8>(v7968)
  t293 = extract<63:56>(v8057)
  t294 = extract<55:48>(v8057)
  t295 = extract<47:40>(v8057)
  t296 = extract<39:32>(v8057)
  t297 = extract<31:24>(v8057)
  t298 = extract<23:16>(v8057)
  t299 = extract<15:8>(v8057)
  t300 = extract<63:56>(v8088)
  t301 = extract<55:48>(v8088)
  t302 = extract<47:40>(v8088)
  t303 = extract<39:32>(v8088)
  t304 = extract<31:24>(v8088)
  t305 = extract<23:16>(v8088)
  t306 = extract<15:8>(v8088)
  t307 = extract<63:56>(v8692)
  t308 = extract<55:48>(v8692)
  t309 = extract<47:40>(v8692)
  t310 = extract<39:32>(v8692)
  t311 = extract<31:24>(v8692)
  t312 = extract<23:16>(v8692)
  t313 = extract<15:8>(v8692)
  t314 = extract<63:56>(v8719)
  t315 = extract<55:48>(v8719)
  t316 = extract<47:40>(v8719)
  t317 = extract<39:32>(v8719)
  t318 = extract<31:24>(v8719)
  t319 = extract<23:16>(v8719)
  t320 = extract<15:8>(v8719)
  t321 = (v8863 - v8854)
  t322 = (extract<31:0>(v8872) + zext<?>(v8881))
  t323 = extract<63:56>(v8903)
  t324 = extract<55:48>(v8903)
  t325 = extract<47:40>(v8903)
  t326 = extract<39:32>(v8903)
  t327 = extract<31:24>(v8903)
  t328 = extract<23:16>(v8903)
  t329 = extract<15:8>(v8903)
  t330 = extract<63:56>(v8974)
  t331 = extract<55:48>(v8974)
  t332 = extract<47:40>(v8974)
  t333 = extract<39:32>(v8974)
  t334 = extract<31:24>(v8974)
  t335 = extract<23:16>(v8974)
  t336 = extract<15:8>(v8974)
  t337 = extract<63:56>(v8993)
  t338 = extract<55:48>(v8993)
  t339 = extract<47:40>(v8993)
  t340 = extract<39:32>(v8993)
  t341 = extract<31:24>(v8993)
  t342 = extract<23:16>(v8993)
  t343 = extract<15:8>(v8993)
  t344 = extract<63:56>(v9046)
  t345 = extract<55:48>(v9046)
  t346 = extract<47:40>(v9046)
  t347 = extract<39:32>(v9046)
  t348 = extract<31:24>(v9046)
  t349 = extract<23:16>(v9046)
  t350 = extract<15:8>(v9046)
  t351 = extract<63:56>(v9069)
  t352 = extract<55:48>(v9069)
  t353 = extract<47:40>(v9069)
  t354 = extract<39:32>(v9069)
  t355 = extract<31:24>(v9069)
  t356 = extract<23:16>(v9069)
  t357 = extract<15:8>(v9069)
  t358 = concat(0x0, v8903)
  t359 = concat(0x0, v8719)
  t360 = concat(v8719, v8903)
  t361 = extract<63:56>(v9619)
  t362 = extract<55:48>(v9619)
  t363 = extract<47:40>(v9619)
  t364 = extract<39:32>(v9619)
  t365 = extract<31:24>(v9619)
  t366 = extract<23:16>(v9619)
  t367 = extract<15:8>(v9619)
  t368 = extract<63:56>(v9645)
  t369 = extract<55:48>(v9645)
  t370 = extract<47:40>(v9645)
  t371 = extract<39:32>(v9645)
  t372 = extract<31:24>(v9645)
  t373 = extract<23:16>(v9645)
  t374 = extract<15:8>(v9645)
  t375 = extract<63:56>(v9658)
  t376 = extract<55:48>(v9658)
  t377 = extract<47:40>(v9658)
  t378 = extract<39:32>(v9658)
  t379 = extract<31:24>(v9658)
  t380 = extract<23:16>(v9658)
  t381 = extract<15:8>(v9658)
  t382 = extract<63:56>(v9671)
  t383 = extract<55:48>(v9671)
  t384 = extract<47:40>(v9671)
  t385 = extract<39:32>(v9671)
  t386 = extract<31:24>(v9671)
  t387 = extract<23:16>(v9671)
  t388 = extract<15:8>(v9671)
  t389 = extract<63:56>(v9684)
  t390 = extract<55:48>(v9684)
  t391 = extract<47:40>(v9684)
  t392 = extract<39:32>(v9684)
  t393 = extract<31:24>(v9684)
  t394 = extract<23:16>(v9684)
  t395 = extract<15:8>(v9684)
  t396 = extract<63:56>(v9710)
  t397 = extract<55:48>(v9710)
  t398 = extract<47:40>(v9710)
  t399 = extract<39:32>(v9710)
  t400 = extract<31:24>(v9710)
  t401 = extract<23:16>(v9710)
  t402 = extract<15:8>(v9710)
  t403 = extract<63:56>(v9749)
  t404 = extract<55:48>(v9749)
  t405 = extract<47:40>(v9749)
  t406 = extract<39:32>(v9749)
  t407 = extract<31:24>(v9749)
  t408 = extract<23:16>(v9749)
  t409 = extract<15:8>(v9749)
  t410 = extract<7:0>(v8719)
  t411 = extract<63:56>(v9948)
  t412 = extract<55:48>(v9948)
  t413 = extract<47:40>(v9948)
  t414 = extract<39:32>(v9948)
  t415 = extract<31:24>(v9948)
  t416 = extract<23:16>(v9948)
  t417 = extract<15:8>(v9948)
  t418 = extract<63:56>(v10011)
  t419 = extract<55:48>(v10011)
  t420 = extract<47:40>(v10011)
  t421 = extract<39:32>(v10011)
  t422 = extract<31:24>(v10011)
  t423 = extract<23:16>(v10011)
  t424 = extract<15:8>(v10011)
  t425 = extract<63:56>(v13085)
  t426 = extract<55:48>(v13085)
  t427 = extract<47:40>(v13085)
  t428 = extract<39:32>(v13085)
  t429 = extract<31:24>(v13085)
  t430 = extract<23:16>(v13085)
  t431 = extract<15:8>(v13085)
  t432 = extract<63:56>(v13280)
  t433 = extract<55:48>(v13280)
  t434 = extract<47:40>(v13280)
  t435 = extract<39:32>(v13280)
  t436 = extract<31:24>(v13280)
  t437 = extract<23:16>(v13280)
  t438 = extract<15:8>(v13280)
  t439 = extract<63:56>(v13544)
  t440 = extract<55:48>(v13544)
  t441 = extract<47:40>(v13544)
  t442 = extract<39:32>(v13544)
  t443 = extract<31:24>(v13544)
  t444 = extract<23:16>(v13544)
  t445 = extract<15:8>(v13544)
  t446 = extract<63:56>(v13687)
  t447 = extract<55:48>(v13687)
  t448 = extract<47:40>(v13687)
  t449 = extract<39:32>(v13687)
  t450 = extract<31:24>(v13687)
  t451 = extract<23:16>(v13687)
  t452 = extract<15:8>(v13687)
  t453 = extract<63:56>(v13730)
  t454 = extract<55:48>(v13730)
  t455 = extract<47:40>(v13730)
  t456 = extract<39:32>(v13730)
  t457 = extract<31:24>(v13730)
  t458 = extract<23:16>(v13730)
  t459 = extract<15:8>(v13730)
  t460 = extract<63:56>(v13766)
  t461 = extract<55:48>(v13766)
  t462 = extract<47:40>(v13766)
  t463 = extract<39:32>(v13766)
  t464 = extract<31:24>(v13766)
  t465 = extract<23:16>(v13766)
  t466 = extract<15:8>(v13766)
  t467 = extract<63:56>(v13986)
  t468 = extract<55:48>(v13986)
  t469 = extract<47:40>(v13986)
  t470 = extract<39:32>(v13986)
  t471 = extract<31:24>(v13986)
  t472 = extract<23:16>(v13986)
  t473 = extract<15:8>(v13986)
  t474 = extract<63:56>(v14005)
  t475 = extract<55:48>(v14005)
  t476 = extract<47:40>(v14005)
  t477 = extract<39:32>(v14005)
  t478 = extract<31:24>(v14005)
  t479 = extract<23:16>(v14005)
  t480 = extract<15:8>(v14005)
  t481 = extract<63:56>(v14323)
  t482 = extract<55:48>(v14323)
  t483 = extract<47:40>(v14323)
  t484 = extract<39:32>(v14323)
  t485 = extract<31:24>(v14323)
  t486 = extract<23:16>(v14323)
  t487 = extract<15:8>(v14323)
  t488 = extract<63:56>(v14379)
  t489 = extract<55:48>(v14379)
  t490 = extract<47:40>(v14379)
  t491 = extract<39:32>(v14379)
  t492 = extract<31:24>(v14379)
  t493 = extract<23:16>(v14379)
  t494 = extract<15:8>(v14379)
  t495 = extract<63:56>(v14371)
  t496 = extract<55:48>(v14371)
  t497 = extract<47:40>(v14371)
  t498 = extract<39:32>(v14371)
  t499 = extract<31:24>(v14371)
  t500 = extract<23:16>(v14371)
  t501 = extract<15:8>(v14371)
  t502 = concat(v14226, v14227, v14228, v14229, v14230, v14231, v14232, v14233, v14326, v14327, v14328, v14329, v14330, v14331, v14332, v14333)
  t503 = concat(v14388, v14389, v14390, v14391, v14392, v14393, v14394, v14395, v14399, v14400, v14401, v14402, v14403, v14404, v14405, v14406)
  t504 = extract<63:56>(v14821)
  t505 = extract<55:48>(v14821)
  t506 = extract<47:40>(v14821)
  t507 = extract<39:32>(v14821)
  t508 = extract<31:24>(v14821)
  t509 = extract<23:16>(v14821)
  t510 = extract<15:8>(v14821)
  t511 = extract<63:56>(v14825)
  t512 = extract<55:48>(v14825)
  t513 = extract<47:40>(v14825)
  t514 = extract<39:32>(v14825)
  t515 = extract<31:24>(v14825)
  t516 = extract<23:16>(v14825)
  t517 = extract<15:8>(v14825)
  t518 = extract<63:56>(v14841)
  t519 = extract<55:48>(v14841)
  t520 = extract<47:40>(v14841)
  t521 = extract<39:32>(v14841)
  t522 = extract<31:24>(v14841)
  t523 = extract<23:16>(v14841)
  t524 = extract<15:8>(v14841)
  t525 = extract<63:56>(v14799)
  t526 = extract<55:48>(v14799)
  t527 = extract<47:40>(v14799)
  t528 = extract<39:32>(v14799)
  t529 = extract<31:24>(v14799)
  t530 = extract<23:16>(v14799)
  t531 = extract<15:8>(v14799)
  t532 = extract<63:56>(v14833)
  t533 = extract<55:48>(v14833)
  t534 = extract<47:40>(v14833)
  t535 = extract<39:32>(v14833)
  t536 = extract<31:24>(v14833)
  t537 = extract<23:16>(v14833)
  t538 = extract<15:8>(v14833)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x1809c9d10: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1810151e8: mov rbp, rsp
    rbp = v2770;

    // 0x1810151f2: mov r10, qword ptr [r12 + 0x170]
    r10 = v2411;

    // 0x1810151fe: mov rcx, r10
    rcx = v2792;

    // 0x18101520f: mov rdx, rax
    rdx = v2794;

    // 0x18101521c: mov r8, qword ptr [r12 + 0x198]
    r8 = v2731;

    // 0x181015228: or rcx, rdx
    rcx = v2809;

    // 0x18101523e: mov r9, rdi
    r9 = v2865;

    // 0x181015280: imul rdx, rdi
    rdx = v2944;

    // 0x181015291: mov r14, r8
    r14 = v2832;

    // 0x1810152a5: mov rsi, qword ptr [r12 + 0x50]
    rsi = v2234;

    // 0x1810152ae: mov r8, r15
    r8 = v2980;

    // 0x1810152b4: add r8, qword ptr [r12 + 0x138]
    r8 = t1;

    // 0x1810152bc: mov rsi, qword ptr [r12]
    rsi = v2710;

    // 0x1810152c7: mov rsi, qword ptr [r12 + 0x78]
    rsi = v2048;

    // 0x1810152d3: mov rsi, qword ptr [r12 + 0xa0]
    rsi = v2055;

    // 0x1810152e2: mov rsi, qword ptr [r12 + 0xb8]
    rsi = v2054;

    // 0x1810152ee: mov rsi, qword ptr [r12 + 0xc8]
    rsi = v2051;

    // 0x1810152fd: mov rsi, qword ptr [r12 + 0xf0]
    rsi = v2247;

    // 0x181015318: mov rdi, qword ptr [r12 + 0x178]
    rdi = v2057;

    // 0x181015339: mov rcx, r10
    rcx = v2792;

    // 0x181015343: mov rbx, r10
    rbx = v2792;

    // 0x181015346: mov r13, r10
    r13 = v2792;

    // 0x18101535f: or rbx, rax
    rbx = v3189;

    // 0x18101536c: mov r11, r10
    r11 = v2792;

    // 0x18101536f: xor r11, rdi
    r11 = v3226;

    // 0x181015376: mov rax, r11
    rax = v3237;

    // 0x181015388: mov rdx, r11
    rdx = v3237;

    // 0x1810153a7: mov r11, r10
    r11 = v2792;

    // 0x1810153aa: xor r11, rdi
    r11 = v3298;

    // 0x1810153b1: mov rax, r11
    rax = v3309;

    // 0x1810153b8: mov rsi, r11
    rsi = v3309;

    // 0x1810153d0: mov r10, rsi
    r10 = v3349;

    // 0x1810153ea: mov rax, r13
    rax = v3169;

    // 0x1810153ed: xor rax, rsi
    rax = v3371;

    // 0x1810153f4: mov rdx, rax
    rdx = v3382;

    // 0x1810153fb: mov r11, rax
    r11 = v3382;

    // 0x181015435: mov r14, r13
    r14 = v3169;

    // 0x181015438: xor r14, rsi
    r14 = v3457;

    // 0x18101543f: mov rax, r14
    rax = v3468;

    // 0x181015446: mov r11, r14
    r11 = v3468;

    // 0x18101549a: add rcx, rbx
    rcx = v3219;

    // 0x1810154b8: mov rbx, qword ptr [rbp - 0x78]
    rbx = v3058;

    // 0x1810154bc: mov rdx, rbx
    rdx = v3612;

    // 0x1810154bf: sub rdx, rcx
    rdx = t2;

    // 0x1810154c2: add rsi, rdx
    rsi = t3;

    // 0x1810154c5: mov r10, qword ptr [rbp - 0x30]
    r10 = v2897;

    // 0x1810154c9: imul rsi, r10
    rsi = v3624;

    // 0x1810154cd: mov rdx, r13
    rdx = v3169;

    // 0x1810154d3: sub rdx, rsi
    rdx = t4;

    // 0x1810154d6: add rsi, rcx
    rsi = t5;

    // 0x1810154d9: mov rcx, r13
    rcx = v3169;

    // 0x1810154dc: mov r14, qword ptr [rbp - 0x28]
    r14 = v3110;

    // 0x1810154e0: sub rcx, r14
    rcx = t6;

    // 0x1810154e3: imul rcx, r10
    rcx = v3668;

    // 0x1810154e7: add rcx, r14
    rcx = t7;

    // 0x1810154ea: mov r12, qword ptr [rbp - 0x48]
    r12 = v2865;

    // 0x1810154ee: imul rdx, r12
    rdx = v3648;

    // 0x1810154fd: mov rax, r13
    rax = v3169;

    // 0x181015510: imul rcx, rax
    rcx = v3722;

    // 0x181015524: mov r11, r13
    r11 = v3169;

    // 0x181015543: or rax, rdx
    rax = v3756;

    // 0x181015549: mov rdx, r13
    rdx = v3169;

    // 0x18101556e: mov rdi, r14
    rdi = v3720;

    // 0x181015574: add rax, rdx
    rax = v3889;

    // 0x181015577: imul r8, r10
    r8 = v3011;

    // 0x18101557b: mov rsi, r13
    rsi = v3169;

    // 0x18101557e: mov rdx, qword ptr [rbp - 0x80]
    rdx = v2988;

    // 0x18101558c: sub r15, r8
    r15 = t8;

    // 0x181015592: add r9, r8
    r9 = t9;

    // 0x18101559f: add rdx, r9
    rdx = t10;

    // 0x1810155a2: mov r14, r12
    r14 = v3688;

    // 0x1810155a5: imul r15, r12
    r15 = v3940;

    // 0x1810155a9: add rdx, r15
    rdx = t11;

    // 0x1810155b2: imul rax, r12
    rax = v3988;

    // 0x1810155ba: mov r15, r13
    r15 = v3169;

    // 0x1810155ce: mov r12, qword ptr [rbp - 0x38]
    r12 = v3171;

    // 0x1810155e1: or r8, rsi
    r8 = v4014;

    // 0x1810155e4: mov rax, rdi
    rax = v3887;

    // 0x1810155ea: mov rsi, qword ptr [rbp - 0x68]
    rsi = v3563;

    // 0x1810155f6: mov rcx, r11
    rcx = v4082;

    // 0x1810155fc: add r8, rax
    r8 = v4059;

    // 0x1810155ff: sub rcx, rax
    rcx = v4086;

    // 0x181015602: imul rcx, r10
    rcx = v4102;

    // 0x181015606: mov r13, qword ptr [rbp - 0x20]
    r13 = v2832;

    // 0x181015637: or r9, rax
    r9 = v4138;

    // 0x18101563a: mov rcx, rdi
    rcx = v3887;

    // 0x181015644: mov rdx, rsi
    rdx = v4076;

    // 0x181015647: add rcx, r9
    rcx = v4189;

    // 0x181015654: mov rsi, r13
    rsi = v4114;

    // 0x181015667: sub rbx, rcx
    rbx = t12;

    // 0x18101566a: add rax, rbx
    rax = t13;

    // 0x18101566d: mov r13, r10
    r13 = v3632;

    // 0x181015670: imul rax, r10
    rax = v4249;

    // 0x181015674: mov r8, r11
    r8 = v4082;

    // 0x18101567a: sub r8, rax
    r8 = t14;

    // 0x18101567d: add rax, rcx
    rax = t15;

    // 0x181015688: mov r9, qword ptr [rbp - 0x40]
    r9 = v3097;

    // 0x1810156a3: imul r8, r14
    r8 = v4273;

    // 0x1810156ab: mov rsi, r15
    rsi = v4010;

    // 0x1810156cd: or rcx, rax
    rcx = v4353;

    // 0x1810156d0: mov r15, rdi
    r15 = v3887;

    // 0x1810156da: add r15, rcx
    r15 = v4385;

    // 0x1810156dd: mov rax, r11
    rax = v4082;

    // 0x1810156e3: imul rax, r10
    rax = v4416;

    // 0x1810156fb: mov rdx, qword ptr [rbp - 0x60]
    rdx = v3765;

    // 0x181015703: mov r11, r9
    r11 = v4458;

    // 0x18101570a: or rcx, r11
    rcx = v4432;

    // 0x181015737: add rcx, r8
    rcx = v4502;

    // 0x18101574a: mov r10, qword ptr [rbp - 0x20]
    r10 = v2832;

    // 0x181015751: mov r9, qword ptr [rbp - 0x28]
    r9 = v3913;

    // 0x181015765: mov rbx, qword ptr [rbp - 0x80]
    rbx = v2988;

    // 0x181015779: imul r11, r14
    r11 = v4573;

    // 0x181015780: imul rcx, r14
    rcx = v4534;

    // 0x181015784: mov r15, r14
    r15 = v3974;

    // 0x1810157a0: mov r9, r12
    r9 = v4029;

    // 0x1810157ad: or rcx, rax
    rcx = v4634;

    // 0x1810157b7: mov rax, rdi
    rax = v4675;

    // 0x1810157bd: mov r12, qword ptr [rbp - 0x68]
    r12 = v3563;

    // 0x1810157c9: mov r8, r14
    r8 = v4693;

    // 0x1810157cf: add rcx, rax
    rcx = v4668;

    // 0x1810157d2: sub r8, rax
    r8 = v4697;

    // 0x1810157d5: imul r8, r13
    r8 = v4713;

    // 0x1810157f5: or rcx, rax
    rcx = v4733;

    // 0x1810157f8: mov rax, rdi
    rax = v4675;

    // 0x181015802: add rax, rcx
    rax = v4765;

    // 0x18101581f: mov r8, qword ptr [rbp - 0x78]
    r8 = v3058;

    // 0x181015823: sub r8, rax
    r8 = t16;

    // 0x181015826: add rcx, r8
    rcx = t17;

    // 0x181015829: imul rcx, r13
    rcx = v4823;

    // 0x18101582d: mov r8, r14
    r8 = v4693;

    // 0x181015833: sub r8, rcx
    r8 = t18;

    // 0x181015836: add rcx, rax
    rcx = t19;

    // 0x181015839: mov r11, qword ptr [rbp - 0x40]
    r11 = v3097;

    // 0x18101584d: imul r8, r15
    r8 = v4845;

    // 0x181015862: mov rdx, r14
    rdx = v4693;

    // 0x181015878: imul rdi, qword ptr [rbp - 0xb0]
    rdi = v4930;

    // 0x181015890: mov rax, rsi
    rax = v4347;

    // 0x1810158af: mov rbx, qword ptr [rbp - 0x60]
    rbx = v3765;

    // 0x1810158b5: mov rsi, rbx
    rsi = v5003;

    // 0x1810158bc: or r8, rsi
    r8 = v4977;

    // 0x1810158e4: add r8, rcx
    r8 = v5069;

    // 0x1810158f8: imul r8, r15
    r8 = v5077;

    // 0x181015919: mov rbx, qword ptr [rbp - 0x38]
    rbx = v3171;

    // 0x181015924: or rbx, rcx
    rbx = v5089;

    // 0x181015934: mov r13, r10
    r13 = v4552;

    // 0x18101594c: mov rax, rdi
    rax = v5192;

    // 0x181015977: mov r10, r12
    r10 = v4687;

    // 0x18101597e: sub r14, r10
    r14 = v5235;

    // 0x181015981: mov rsi, rdi
    rsi = v5192;

    // 0x1810159a3: mov r11, r9
    r11 = v5296;

    // 0x1810159ad: mov rsi, r11
    rsi = v5314;

    // 0x1810159bf: mov rdi, r11
    rdi = v5314;

    // 0x1810159de: mov r15, r9
    r15 = v5296;

    // 0x1810159e8: mov rsi, r15
    rsi = v5386;

    // 0x1810159ef: mov rax, r15
    rax = v5386;

    // 0x181015a1e: mov r12, r9
    r12 = v5296;

    // 0x181015a28: mov rsi, r12
    rsi = v5457;

    // 0x181015a2f: mov r11, r12
    r11 = v5457;

    // 0x181015a72: mov r15, r9
    r15 = v5296;

    // 0x181015a7c: mov rsi, r15
    rsi = v5559;

    // 0x181015a83: mov r12, r15
    r12 = v5559;

    // 0x181015aba: add rdx, r14
    rdx = v5249;

    // 0x181015aca: mov r11, qword ptr [rbp - 0x78]
    r11 = v3058;

    // 0x181015ace: add rcx, r11
    rcx = t20;

    // 0x181015ad1: sub rcx, rbx
    rcx = t21;

    // 0x181015ad4: lea rsi, [r10 + rbx]
    rsi = v5160;

    // 0x181015ad8: sub rcx, r10
    rcx = v5673;

    // 0x181015adb: mov r8, qword ptr [rbp - 0x30]
    r8 = v2897;

    // 0x181015adf: imul rdx, r8
    rdx = v5646;

    // 0x181015aed: sub rcx, rdx
    rcx = t22;

    // 0x181015afa: add rdx, rcx
    rdx = t23;

    // 0x181015b28: mov rax, qword ptr [rbp - 0x80]
    rax = v2988;

    // 0x181015b30: mov rdx, r11
    rdx = v5663;

    // 0x181015b33: sub rdx, rsi
    rdx = t24;

    // 0x181015b3d: add r10, rdx
    r10 = t25;

    // 0x181015b40: mov rdx, qword ptr [rbp - 0x28]
    rdx = v3913;

    // 0x181015b47: imul r10, r8
    r10 = v5798;

    // 0x181015b5c: mov rcx, rdx
    rcx = v5822;

    // 0x181015b5f: sub rcx, r10
    rcx = t26;

    // 0x181015b62: imul rcx, qword ptr [rbp - 0x48]
    rcx = v5843;

    // 0x181015b7b: add r10, rdx
    r10 = t27;

    // 0x181015b7e: add r10, rcx
    r10 = t28;

    // 0x181015b8e: mov rdx, r11
    rdx = v5663;

    // 0x181015b95: sub rdx, rax
    rdx = t29;

    // 0x181015b98: add rdx, rcx
    rdx = t30;

    // 0x181015ba5: add r12, rdx
    r12 = t31;

    // 0x181015bb2: mov r8, qword ptr [rbp - 0xc0]
    r8 = v4347;

    // 0x181015bb9: mov rdi, r8
    rdi = v5933;

    // 0x181015bbc: xor rdi, rdx
    rdi = v5931;

    // 0x181015bc3: mov rsi, rdi
    rsi = v5944;

    // 0x181015bca: mov rax, rdi
    rax = v5944;

    // 0x181015bf2: mov r11, r8
    r11 = v5933;

    // 0x181015bf5: xor r11, rdi
    r11 = v6001;

    // 0x181015bfc: mov rsi, r11
    rsi = v6012;

    // 0x181015c03: mov rdx, r11
    rdx = v6012;

    // 0x181015c1d: mov r15, r8
    r15 = v5933;

    // 0x181015c20: xor r15, r14
    r15 = v6052;

    // 0x181015c27: mov rsi, r15
    rsi = v6063;

    // 0x181015c2e: mov r11, r15
    r11 = v6063;

    // 0x181015c53: mov r14, r8
    r14 = v5933;

    // 0x181015c56: xor r14, rdi
    r14 = v6118;

    // 0x181015c5d: mov rsi, r14
    rsi = v6129;

    // 0x181015c64: mov r15, r14
    r15 = v6129;

    // 0x181015c95: mov rax, qword ptr [rbp - 0x48]
    rax = v2865;

    // 0x181015c99: mov rdi, qword ptr [rbp - 0x10]
    rdi = v5726;

    // 0x181015c9d: imul rdi, rax
    rdi = v6200;

    // 0x181015ca5: imul r12, rax
    r12 = v5923;

    // 0x181015cc3: mov r12, qword ptr [rbp - 0x18]
    r12 = v5986;

    // 0x181015cee: mov rsi, r8
    rsi = v5933;

    // 0x181015cf1: xor rsi, r14
    rsi = v6302;

    // 0x181015cf8: mov rax, rsi
    rax = v6313;

    // 0x181015cff: mov r12, rsi
    r12 = v6313;

    // 0x181015d2d: mov rdi, rax
    rdi = v6378;

    // 0x181015d3e: xor r8, rax
    r8 = v6398;

    // 0x181015d45: mov rsi, r8
    rsi = v6407;

    // 0x181015d4c: mov r11, r8
    r11 = v6407;

    // 0x181015d6c: mov rax, r11
    rax = v6451;

    // 0x181015d6f: sub rax, r15
    rax = v6473;

    // 0x181015d84: add rcx, r15
    rcx = v6469;

    // 0x181015d87: mov r8, rcx
    r8 = v6497;

    // 0x181015d9b: mov r14, qword ptr [rbp - 0x90]
    r14 = v5192;

    // 0x181015da2: mov rax, r14
    rax = v6520;

    // 0x181015dac: mov rdx, rax
    rdx = v6531;

    // 0x181015db3: mov r15, rax
    r15 = v6531;

    // 0x181015dd2: mov rdx, r14
    rdx = v6520;

    // 0x181015ddc: mov rdi, rdx
    rdi = v6584;

    // 0x181015de3: mov r12, rdx
    r12 = v6584;

    // 0x181015dfc: mov rax, qword ptr [rbp - 0x20]
    rax = v2832;

    // 0x181015e00: mov rsi, qword ptr [rbp - 0x30]
    rsi = v2897;

    // 0x181015e14: sub r11, r8
    r11 = v6654;

    // 0x181015e17: imul r11, rax
    r11 = v6656;

    // 0x181015e3a: mov rdi, r14
    rdi = v6520;

    // 0x181015e44: mov rdx, rdi
    rdx = v6705;

    // 0x181015e4b: mov r12, rdi
    r12 = v6705;

    // 0x181015e60: mov rdx, qword ptr [rbp - 0x88]
    rdx = v5096;

    // 0x181015e96: mov rdi, r14
    rdi = v6520;

    // 0x181015ea0: mov rdx, rdi
    rdx = v6804;

    // 0x181015ea7: mov r12, rdi
    r12 = v6804;

    // 0x181015eb5: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v5697;

    // 0x181015ebc: mov rdx, qword ptr [rbp - 0x10]
    rdx = v6202;

    // 0x181015ec4: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v6217;

    // 0x181015efb: mov r10, rax
    r10 = v6895;

    // 0x181015f0f: mov rdx, r14
    rdx = v6913;

    // 0x181015f16: mov rdi, r14
    rdi = v6913;

    // 0x181015f27: mov r12, r10
    r12 = v6946;

    // 0x181015f38: mov r8, qword ptr [rbp - 0xd8]
    r8 = v6497;

    // 0x181015f3f: lea r14, [r8 + r11]
    r14 = v6664;

    // 0x181015f57: mov rsi, qword ptr [rbp - 0x38]
    rsi = v5624;

    // 0x181015f73: mov rdx, r9
    rdx = v7046;

    // 0x181015f7a: mov rdi, r9
    rdi = v7046;

    // 0x181015f85: shr rdi, cl
    rdi = v7063;

    // 0x181015fa1: mov rax, rdi
    rax = v7090;

    // 0x181015fa7: sub rax, r10
    rax = v7114;

    // 0x181015fc2: add r11, r10
    r11 = v6664;

    // 0x181015fcc: lea rax, [r11 + r8]
    rax = v7155;

    // 0x181015fd0: mov r13, r8
    r13 = v6984;

    // 0x181015fd3: add rax, r12
    rax = v7174;

    // 0x181015fed: mov r10, qword ptr [rbp - 0xc0]
    r10 = v4347;

    // 0x181015ff4: mov rdi, r10
    rdi = v7198;

    // 0x181015ff7: xor rdi, rsi
    rdi = v7196;

    // 0x181015ffe: mov rdx, rdi
    rdx = v7209;

    // 0x181016005: mov r15, qword ptr [rbp - 0x20]
    r15 = v2832;

    // 0x181016010: mov r9, rdi
    r9 = v7209;

    // 0x18101602a: mov r11, r10
    r11 = v7198;

    // 0x18101602d: xor r11, rdi
    r11 = v7268;

    // 0x181016034: mov rdx, r11
    rdx = v7279;

    // 0x18101603b: mov r8, r11
    r8 = v7279;

    // 0x181016060: mov rdi, r10
    rdi = v7198;

    // 0x181016063: xor rdi, rsi
    rdi = v7334;

    // 0x18101606a: mov rdx, rdi
    rdx = v7345;

    // 0x181016071: mov r11, rdi
    r11 = v7345;

    // 0x18101607b: shr r11, cl
    r11 = v7362;

    // 0x1810160a2: mov rdi, qword ptr [rbp - 0x48]
    rdi = v2865;

    // 0x1810160b2: imul r14, rsi
    r14 = v7188;

    // 0x1810160c9: mov rdi, r10
    rdi = v7198;

    // 0x1810160cc: xor rdi, rsi
    rdi = v7458;

    // 0x1810160d3: mov rdx, rdi
    rdx = v7469;

    // 0x1810160da: mov r8, rdi
    r8 = v7469;

    // 0x18101610b: mov r8, rdx
    r8 = v7536;

    // 0x181016118: xor r10, rsi
    r10 = v7545;

    // 0x18101611f: mov rdx, r10
    rdx = v7554;

    // 0x181016126: mov r11, r10
    r11 = v7554;

    // 0x181016147: mov rdi, qword ptr [rbp - 0xb8]
    rdi = v3019;

    // 0x181016155: add r13, rdi
    r13 = v7607;

    // 0x181016158: mov r10, qword ptr [rbp - 0x68]
    r10 = v3563;

    // 0x18101616a: mov rax, qword ptr [rbp - 0x18]
    rax = v6258;

    // 0x18101617c: sub rdi, r15
    rdi = v7607;

    // 0x181016197: sub r11, qword ptr [rbp - 0x90]
    r11 = v7718;

    // 0x18101619e: sub r11, r12
    r11 = v7726;

    // 0x1810161b1: mov rdx, r13
    rdx = v7625;

    // 0x1810161bb: add rdx, r12
    rdx = v7762;

    // 0x1810161ce: mov rsi, r8
    rsi = v7543;

    // 0x1810161d5: add r9, rax
    r9 = v7788;

    // 0x1810161d8: mov r14, r9
    r14 = v7802;

    // 0x1810161e2: mov r8, qword ptr [rbp - 0xf8]
    r8 = v3032;

    // 0x1810161e9: mov r11, qword ptr [rbp - 0xf0]
    r11 = v3084;

    // 0x1810161f0: sub r8, r11
    r8 = t32;

    // 0x1810161f3: mov rax, qword ptr [rbp - 0x60]
    rax = v6636;

    // 0x1810161fb: mov rdx, qword ptr [rbp - 0x40]
    rdx = v6378;

    // 0x1810161ff: or r10, rdx
    r10 = v7844;

    // 0x181016202: mov rcx, r10
    rcx = v7846;

    // 0x181016205: or rcx, rax
    rcx = v7837;

    // 0x181016208: or rcx, rsi
    rcx = v7855;

    // 0x18101620b: mov r13, rsi
    r13 = v7796;

    // 0x18101620e: mov rsi, qword ptr [rbp - 0x10]
    rsi = v6946;

    // 0x181016212: or rcx, rsi
    rcx = v7862;

    // 0x181016215: mov r9, qword ptr [rbp - 0x38]
    r9 = v7019;

    // 0x181016219: or rcx, r9
    rcx = v7873;

    // 0x18101621c: imul r8, rcx
    r8 = v7827;

    // 0x181016220: add r8, r11
    r8 = t33;

    // 0x181016223: mov r11, qword ptr [rbp - 0x100]
    r11 = v2673;

    // 0x18101623f: mov r12, qword ptr [rbp - 0x108]
    r12 = v3045;

    // 0x181016246: sub r12, r8
    r12 = t34;

    // 0x181016253: add r14, r12
    r14 = t35;

    // 0x181016256: imul r14, rcx
    r14 = v7946;

    // 0x181016267: add rcx, r14
    rcx = t36;

    // 0x181016277: mov rdx, r13
    rdx = v7869;

    // 0x181016281: or rax, r13
    rax = v7837;

    // 0x181016284: or rax, rcx
    rax = v8009;

    // 0x181016287: mov r8, qword ptr [rbp - 0x78]
    r8 = v3058;

    // 0x18101628b: mov rcx, r8
    rcx = v8023;

    // 0x18101628e: mov r13, qword ptr [rbp - 0xc0]
    r13 = v4347;

    // 0x181016295: sub rcx, r13
    rcx = v8025;

    // 0x181016298: or rax, rsi
    rax = v8016;

    // 0x18101629b: or rax, r9
    rax = v8037;

    // 0x18101629e: mov rsi, r9
    rsi = v7880;

    // 0x1810162a1: imul rax, rcx
    rax = v8029;

    // 0x1810162a5: add rax, r13
    rax = v8053;

    // 0x1810162b9: mov rcx, qword ptr [rbp - 0x110]
    rcx = v3071;

    // 0x1810162c0: imul rax, rcx
    rax = t37;

    // 0x1810162c8: add rax, rcx
    rax = v8078;

    // 0x1810162d2: mov r14, qword ptr [rbp - 0x28]
    r14 = v5822;

    // 0x1810162e8: mov r12, qword ptr [rbp - 0xa8]
    r12 = v5775;

    // 0x1810162f2: sub r13, r10
    r13 = v8121;

    // 0x181016302: mov rcx, r8
    rcx = v8023;

    // 0x181016305: imul rcx, rax
    rcx = t38;

    // 0x181016309: sub rcx, r12
    rcx = t39;

    // 0x18101630c: mov rdx, qword ptr [rbp - 0x60]
    rdx = v6636;

    // 0x181016310: imul r13, rdx
    r13 = v8139;

    // 0x181016314: sub rcx, r10
    rcx = v8153;

    // 0x181016317: lea r9, [r10 + r13]
    r9 = v8163;

    // 0x18101631f: sub rcx, r13
    rcx = t40;

    // 0x181016322: mov rax, qword ptr [rbp - 0x68]
    rax = v3563;

    // 0x181016326: or rax, rdx
    rax = v8161;

    // 0x181016342: lea r10, [r12 + r8]
    r10 = v8211;

    // 0x181016346: imul r10, rax
    r10 = v8213;

    // 0x18101634a: mov rax, r14
    rax = v8107;

    // 0x181016364: mov r13, qword ptr [rbp - 0x10]
    r13 = v6946;

    // 0x181016370: sub rcx, r13
    rcx = v8188;

    // 0x18101637d: add rax, rcx
    rax = t41;

    // 0x181016380: imul rbx, rdx
    rbx = v7691;

    // 0x181016384: mov rdx, qword ptr [rbp - 0x58]
    rdx = v7681;

    // 0x18101639f: add r15, rbx
    r15 = v8286;

    // 0x1810163a9: add r15, rcx
    r15 = v8318;

    // 0x1810163ac: sub rdi, rcx
    rdi = v8326;

    // 0x1810163bc: mov rbx, r15
    rbx = v8338;

    // 0x1810163bf: mov rdx, qword ptr [rbp - 0x30]
    rdx = v7425;

    // 0x1810163c3: imul r9, rdx
    r9 = v8356;

    // 0x1810163db: sub r12, r14
    r12 = v8240;

    // 0x1810163e5: sub r12, r8
    r12 = v8394;

    // 0x1810163f5: imul rsi, rdx
    rsi = v8424;

    // 0x181016409: mov r15, qword ptr [rbp - 0x88]
    r15 = v7869;

    // 0x181016418: or r15, rdx
    r15 = v8366;

    // 0x18101641b: mov r12, qword ptr [rbp - 0x28]
    r12 = v8221;

    // 0x18101641f: sub r12, r13
    r12 = v8471;

    // 0x181016422: sub r12, rax
    r12 = v8473;

    // 0x181016429: mov r15, qword ptr [rbp - 0xb0]
    r15 = v5857;

    // 0x181016434: add r15, r13
    r15 = v8264;

    // 0x181016437: add r15, rax
    r15 = v8390;

    // 0x18101643a: add r15, r12
    r15 = v8489;

    // 0x181016454: add rax, rcx
    rax = v8548;

    // 0x18101645e: mov rcx, qword ptr [rbp - 0x48]
    rcx = v7643;

    // 0x181016462: imul rcx, rdx
    rcx = v8575;

    // 0x18101648d: add rax, qword ptr [rbp - 0x80]
    rax = v2988;

    // 0x181016494: add rax, r14
    rax = v8624;

    // 0x181016497: add rax, r8
    rax = v8632;

    // 0x18101649d: add rax, rdi
    rax = v8648;

    // 0x1810164b4: mov r12, r11
    r12 = v7901;

    // 0x1810164be: pop rbp
    rbp = v2057;

    // 0x18050a5ed: mov rbp, rsp
    rbp = v8697;

    // 0x18050a5f7: mov r8, qword ptr [r12 + 0xb8]
    r8 = v8057;

    // 0x18050a5ff: mov r9, qword ptr [r12 + 0xc0]
    r9 = v2398;

    // 0x18050a607: mov r10, qword ptr [r12 + 0x1a0]
    r10 = v8591;

    // 0x18050a64d: mov rdx, rsi
    rdx = v8776;

    // 0x18050a650: mov r11, rsi
    r11 = v8776;

    // 0x18050a671: add rax, rsi
    rax = v8812;

    // 0x18050a685: mov rsi, r8
    rsi = v8719;

    // 0x18050a688: and rsi, rdx
    rsi = t42;

    // 0x18050a68b: lea rdi, [r8 + 0x10]
    rdi = t43;

    // 0x18050a68f: and rdi, rdx
    rdi = t44;

    // 0x18050a692: mov rdx, r8
    rdx = v8719;

    // 0x18050a695: shr rdx, 0x23
    rdx = t45;

    // 0x18050a69c: adc edx, 0
    rdx = t46;

    // 0x18050a69f: shl rdx, 0x23
    rdx = t47;

    // 0x18050a6a3: or rdx, rdi
    rdx = t48;

    // 0x18050a6cf: mov rdx, rsi
    rdx = v8943;

    // 0x18050a6d5: mov rsi, qword ptr [r12 + 0x38]
    rsi = v2050;

    // 0x18050a6da: add rsi, rdx
    rsi = t49;

    // 0x18050a6e4: add rdx, qword ptr [r12 + 0x138]
    rdx = t50;

    // 0x18050a6f3: mov rdx, qword ptr [r12 + 0x198]
    rdx = v8556;

    // 0x18050a708: mov rsi, qword ptr [r12 + 0xf0]
    rsi = v2247;

    // 0x18050a71e: sub rsi, r8
    rsi = t51;

    // 0x18050a721: imul rsi, rdx
    rsi = v9061;

    // 0x18050a725: mov rbx, rsi
    rbx = v9069;

    // 0x18050a755: mov r9, r10
    r9 = v8723;

    // 0x18050a76d: mov rdi, r11
    rdi = v8780;

    // 0x18050a770: mov r15, r11
    r15 = v8780;

    // 0x18050a776: sub rdi, rbx
    rdi = t52;

    // 0x18050a77c: imul rdi, rcx
    rdi = v9178;

    // 0x18050a780: mov r13, qword ptr [r12 + 0x170]
    r13 = v8519;

    // 0x18050a79c: mov r11, r13
    r11 = v9192;

    // 0x18050a7b8: mov rsi, rdx
    rsi = v9263;

    // 0x18050a7bf: or r10, rsi
    r10 = v9214;

    // 0x18050a7c2: mov rsi, r13
    rsi = v9192;

    // 0x18050a7f2: mov r12, r13
    r12 = v9192;

    // 0x18050a7f5: xor r12, rsi
    r12 = v9339;

    // 0x18050a7fc: mov rdx, r12
    rdx = v9361;

    // 0x18050a80b: mov r14, r12
    r14 = v9361;

    // 0x18050a826: or r10, r8
    r10 = v9411;

    // 0x18050a83a: mov r8, r13
    r8 = v9192;

    // 0x18050a83d: xor r8, rsi
    r8 = v9436;

    // 0x18050a844: mov rdx, r8
    rdx = v9447;

    // 0x18050a84b: mov rbx, r8
    rbx = v9447;

    // 0x18050a864: mov r8, r10
    r8 = v9418;

    // 0x18050a87d: movsd xmm0, qword ptr [rbp - 0xd0]
    zmm0 = t53;

    // 0x18050a89a: mov r14, r13
    r14 = v9192;

    // 0x18050a89d: xor r14, rsi
    r14 = v9548;

    // 0x18050a8a4: mov r12, r14
    r12 = v9559;

    // 0x18050a8ab: mov rdx, r14
    rdx = v9559;

    // 0x18050a8c1: shr rdx, cl
    rdx = v9582;

    // 0x18050a8c4: movsd xmm1, qword ptr [rbp - 0xe0]
    zmm1 = t54;

    // 0x18050a8cc: movlhps xmm0, xmm1
    zmm0 = t55;

    // 0x18050a8cf: mov rcx, qword ptr [rbp - 0x70]
    rcx = v8682;

    // 0x18050a8d3: mov r12, qword ptr [rcx]
    r12 = v7810;

    // 0x18050a8dd: mov r12, qword ptr [rcx + 8]
    r12 = v2059;

    // 0x18050a8e8: mov r9, qword ptr [rcx + 0x50]
    r9 = v2234;

    // 0x18050a8f0: mov r12, qword ptr [rcx + 0x78]
    r12 = v7893;

    // 0x18050a8fb: mov r12, qword ptr [rcx + 0x80]
    r12 = v2049;

    // 0x18050a909: mov r12, qword ptr [rcx + 0xa0]
    r12 = v7968;

    // 0x18050a917: mov r12, qword ptr [rcx + 0xc8]
    r12 = v8088;

    // 0x18050a930: mov r12, qword ptr [rcx + 0x120]
    r12 = v2058;

    // 0x18050a95a: mov r9, qword ptr [rcx + 0x178]
    r9 = v2057;

    // 0x18050a999: mov r9, qword ptr [rbp - 0x20]
    r9 = v9487;

    // 0x18050a9b2: mov r12, rcx
    r12 = v9846;

    // 0x18050a9c6: mov rsi, r13
    rsi = v9192;

    // 0x18050a9c9: xor rsi, rax
    rsi = v9861;

    // 0x18050a9d0: mov rdx, rsi
    rdx = v9872;

    // 0x18050a9d7: mov r14, rsi
    r14 = v9872;

    // 0x18050aa08: mov rcx, qword ptr [rbp - 0x10]
    rcx = v9069;

    // 0x18050aa0c: lea rcx, [rcx + r14]
    rcx = t56;

    // 0x18050aa10: mov rcx, qword ptr [rdi + rcx]
    rcx = v3084;

    // 0x18050aa29: mov rcx, r14
    rcx = v9942;

    // 0x18050aa3a: add rcx, r8
    rcx = v9504;

    // 0x18050aa3d: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v9146;

    // 0x18050aa4f: mov rax, qword ptr [rbp - 0x90]
    rax = v9749;

    // 0x18050aa5a: mov rax, r13
    rax = v9192;

    // 0x18050aa60: mov rcx, r14
    rcx = v9942;

    // 0x18050aa63: sub rcx, r13
    rcx = v10034;

    // 0x18050aa66: mov r8, r13
    r8 = v9192;

    // 0x18050aa6d: add rcx, rax
    rcx = v10026;

    // 0x18050aa7a: mov r15, qword ptr [rbp - 0x98]
    r15 = v8723;

    // 0x18050aa99: mov r13, rsi
    r13 = v10003;

    // 0x18050aaa4: mov r10, r8
    r10 = v10044;

    // 0x18050aaba: mov rsi, rdx
    rsi = v10134;

    // 0x18050aac1: or rax, rsi
    rax = v10110;

    // 0x18050aad2: mov rbx, qword ptr [rbp - 0x18]
    rbx = v9283;

    // 0x18050aae9: or rax, rsi
    rax = v10194;

    // 0x18050aaec: mov rcx, r14
    rcx = v9942;

    // 0x18050aaf9: add rcx, rax
    rcx = v10218;

    // 0x18050ab03: mov r8, r15
    r8 = v10060;

    // 0x18050ab28: or rax, rsi
    rax = v10265;

    // 0x18050ab37: mov r15, rbx
    r15 = v10175;

    // 0x18050ab58: or rax, rsi
    rax = v10350;

    // 0x18050ab5b: mov rcx, r14
    rcx = v9942;

    // 0x18050ab61: mov rdx, rbx
    rdx = v10335;

    // 0x18050ab6b: add rcx, rax
    rcx = v10376;

    // 0x18050ab72: mov rbx, r8
    rbx = v10244;

    // 0x18050ab84: mov r8, rdx
    r8 = v10374;

    // 0x18050aba2: mov rsi, rdx
    rsi = v10467;

    // 0x18050aba9: or rax, rsi
    rax = v10443;

    // 0x18050abc4: or rax, rsi
    rax = v10523;

    // 0x18050abc7: mov rcx, r14
    rcx = v9942;

    // 0x18050abd4: add rcx, rax
    rcx = v10547;

    // 0x18050ac19: or rdi, rax
    rdi = v10602;

    // 0x18050ac44: or rdi, rax
    rdi = v10692;

    // 0x18050ac4e: mov rcx, rdi
    rcx = v10699;

    // 0x18050ac54: mov rax, r14
    rax = v9942;

    // 0x18050ac5e: mov r15, r9
    r15 = v9984;

    // 0x18050ac61: add rax, rcx
    rax = v10719;

    // 0x18050ac68: mov r9, r13
    r9 = v10091;

    // 0x18050ac78: mov r13, rbx
    r13 = v10400;

    // 0x18050ac9c: mov rcx, qword ptr [rbp - 0x48]
    rcx = v10106;

    // 0x18050acb8: or rcx, r11
    rcx = v10827;

    // 0x18050accc: mov rdx, qword ptr [rbp - 0x18]
    rdx = v9283;

    // 0x18050acea: or rcx, rdx
    rcx = v10916;

    // 0x18050aced: mov rax, r14
    rax = v9942;

    // 0x18050acf6: mov rbx, r15
    rbx = v10741;

    // 0x18050acfd: add rax, rcx
    rax = v10947;

    // 0x18050ad00: mov r15, r9
    r15 = v10755;

    // 0x18050ad3d: mov rdx, qword ptr [rbp - 0x60]
    rdx = v8721;

    // 0x18050ad4f: mov rcx, qword ptr [rbp - 0x38]
    rcx = v8943;

    // 0x18050ad61: add rax, rcx
    rax = v11091;

    // 0x18050adaf: add rax, rcx
    rax = v11180;

    // 0x18050adb2: mov rbx, rax
    rbx = v11192;

    // 0x18050adbf: mov r12, r13
    r12 = v10766;

    // 0x18050ade4: mov r13, qword ptr [rbp - 0x48]
    r13 = v10106;

    // 0x18050ade8: mov rdi, r13
    rdi = v11244;

    // 0x18050adeb: xor rdi, rax
    rdi = v11242;

    // 0x18050adf2: mov rsi, rdi
    rsi = v11255;

    // 0x18050ae02: mov r8, rdi
    r8 = v11255;

    // 0x18050ae20: mov r9, r13
    r9 = v11244;

    // 0x18050ae23: xor r9, rdi
    r9 = v11316;

    // 0x18050ae2a: mov rsi, r9
    rsi = v11327;

    // 0x18050ae31: mov rax, r9
    rax = v11327;

    // 0x18050ae5f: mov r9, r13
    r9 = v11244;

    // 0x18050ae62: xor r9, r8
    r9 = v11388;

    // 0x18050ae69: mov rsi, r9
    rsi = v11399;

    // 0x18050ae70: mov r10, r9
    r10 = v11399;

    // 0x18050ae9e: mov r10, r13
    r10 = v11244;

    // 0x18050aea1: xor r10, r9
    r10 = v11459;

    // 0x18050aea8: mov rsi, r10
    rsi = v11470;

    // 0x18050aeaf: mov r11, r10
    r11 = v11470;

    // 0x18050aeed: mov r9, r13
    r9 = v11244;

    // 0x18050aef0: xor r9, r8
    r9 = v11561;

    // 0x18050aef7: mov rsi, r9
    rsi = v11572;

    // 0x18050aefe: mov r10, r9
    r10 = v11572;

    // 0x18050af34: mov r14, qword ptr [rbp - 0xc8]
    r14 = v8763;

    // 0x18050af4b: sub r13, rdi
    r13 = v11670;

    // 0x18050af58: mov r11, qword ptr [rbp - 0x30]
    r11 = v9012;

    // 0x18050af5c: mov r10, r11
    r10 = v11682;

    // 0x18050af66: mov rsi, r10
    rsi = v11693;

    // 0x18050af76: mov r8, r10
    r8 = v11693;

    // 0x18050af8e: add r13, rdi
    r13 = v11655;

    // 0x18050afa2: mov r9, r11
    r9 = v11682;

    // 0x18050afac: mov rsi, r9
    rsi = v11790;

    // 0x18050afb3: mov r10, r9
    r10 = v11790;

    // 0x18050afc7: mov rax, r14
    rax = v11659;

    // 0x18050afd9: sub r15, r13
    r15 = v11845;

    // 0x18050affd: mov rbx, rsi
    rbx = v11896;

    // 0x18050b011: mov r9, r11
    r9 = v11682;

    // 0x18050b01b: mov rsi, r9
    rsi = v11922;

    // 0x18050b022: mov r10, r9
    r10 = v11922;

    // 0x18050b058: mov r9, r11
    r9 = v11682;

    // 0x18050b062: mov rsi, r9
    rsi = v12000;

    // 0x18050b069: mov r10, r9
    r10 = v12000;

    // 0x18050b0ac: mov rax, r11
    rax = v11682;

    // 0x18050b0b6: mov rsi, rax
    rsi = v12106;

    // 0x18050b0bd: mov r10, rax
    r10 = v12106;

    // 0x18050b0db: mov rcx, r10
    rcx = v12150;

    // 0x18050b0de: sub rcx, r13
    rcx = v12168;

    // 0x18050b0e1: sub rcx, r15
    rcx = v12170;

    // 0x18050b0f1: mov r10, rax
    r10 = v12188;

    // 0x18050b0fe: mov r12, qword ptr [rbp - 0x48]
    r12 = v10106;

    // 0x18050b102: mov r8, r12
    r8 = v12200;

    // 0x18050b105: xor r8, rsi
    r8 = v12198;

    // 0x18050b10c: mov rdx, r8
    rdx = v12211;

    // 0x18050b113: mov rax, r8
    rax = v12211;

    // 0x18050b133: mov rdx, rax
    rdx = v12257;

    // 0x18050b14b: mov rax, qword ptr [rbp - 0x98]
    rax = v8723;

    // 0x18050b154: mov r8, qword ptr [rbp - 0xa0]
    r8 = v9146;

    // 0x18050b169: mov rsi, r10
    rsi = v12297;

    // 0x18050b17a: add rdi, r13
    rdi = v11760;

    // 0x18050b187: sub r10, rdi
    r10 = v12359;

    // 0x18050b195: mov rcx, rdx
    rcx = v12264;

    // 0x18050b198: sub rcx, r13
    rcx = v12386;

    // 0x18050b19b: sub rcx, r15
    rcx = v12388;

    // 0x18050b19e: sub rcx, rsi
    rcx = v12396;

    // 0x18050b1a1: sub rcx, r10
    rcx = v12404;

    // 0x18050b1bb: mov rbx, r12
    rbx = v12200;

    // 0x18050b1be: mov rsi, r12
    rsi = v12200;

    // 0x18050b1c1: xor rbx, rax
    rbx = v12430;

    // 0x18050b1c8: mov rdx, rbx
    rdx = v12443;

    // 0x18050b1cf: mov r11, rbx
    r11 = v12443;

    // 0x18050b1f1: mov rbx, r12
    rbx = v12200;

    // 0x18050b1f4: xor rbx, rax
    rbx = v12489;

    // 0x18050b1fb: mov rdx, rbx
    rdx = v12500;

    // 0x18050b202: mov r12, rbx
    r12 = v12500;

    // 0x18050b217: mov rax, qword ptr [rbp - 0x10]
    rax = v10955;

    // 0x18050b222: mov r9, r8
    r9 = v12305;

    // 0x18050b251: mov rbx, rsi
    rbx = v12434;

    // 0x18050b254: xor rbx, rax
    rbx = v12605;

    // 0x18050b25b: mov rdx, rbx
    rdx = v12616;

    // 0x18050b262: mov r12, rbx
    r12 = v12616;

    // 0x18050b2a5: mov rax, rsi
    rax = v12434;

    // 0x18050b2a8: mov r8, rsi
    r8 = v12434;

    // 0x18050b2ab: xor rax, r12
    rax = v12704;

    // 0x18050b2b2: mov rsi, rax
    rsi = v12717;

    // 0x18050b2b9: mov rdx, rax
    rdx = v12717;

    // 0x18050b2c7: mov rcx, qword ptr [rbp - 0x68]
    rcx = v11223;

    // 0x18050b2d2: mov r15, qword ptr [rbp - 0x80]
    r15 = v11530;

    // 0x18050b2f6: mov r12, rcx
    r12 = v12802;

    // 0x18050b30a: mov rsi, r8
    rsi = v12708;

    // 0x18050b30d: xor rsi, rax
    rsi = v12817;

    // 0x18050b314: mov rdx, rsi
    rdx = v12828;

    // 0x18050b31b: mov r15, rsi
    r15 = v12828;

    // 0x18050b331: mov rdx, rcx
    rdx = v12870;

    // 0x18050b342: mov rax, r15
    rax = v12890;

    // 0x18050b345: sub rax, qword ptr [rbp - 0x108]
    rax = v12908;

    // 0x18050b34c: sub rax, qword ptr [rbp - 0x100]
    rax = v12910;

    // 0x18050b353: sub rax, qword ptr [rbp - 0xf8]
    rax = v12918;

    // 0x18050b35a: sub rax, r10
    rax = v12926;

    // 0x18050b35d: sub rax, r14
    rax = v12934;

    // 0x18050b36d: add rdi, qword ptr [rbp - 0xd8]
    rdi = v9606;

    // 0x18050b374: add rdi, r10
    rdi = v12960;

    // 0x18050b377: add rdi, r14
    rdi = v12968;

    // 0x18050b38f: add rax, rcx
    rax = v12986;

    // 0x18050b392: mov rcx, rax
    rcx = v13009;

    // 0x18050b39c: mov r10, qword ptr [rbp - 0x98]
    r10 = v8723;

    // 0x18050b3b0: or r15, qword ptr [rbp - 0x160]
    r15 = v9103;

    // 0x18050b3b7: mov r11, qword ptr [rbp - 0x70]
    r11 = v8682;

    // 0x18050b3be: or rdx, qword ptr [rbp - 0x10]
    rdx = v12546;

    // 0x18050b3c2: or r15, rdx
    r15 = v13045;

    // 0x18050b3c5: mov rcx, qword ptr [rbp - 0x170]
    rcx = v8974;

    // 0x18050b3cc: imul rcx, r15
    rcx = v13079;

    // 0x18050b3d0: add rcx, qword ptr [rbp - 0x58]
    rcx = t57;

    // 0x18050b3d8: mov r9, qword ptr [rbp - 0x150]
    r9 = v9645;

    // 0x18050b3df: mov rdi, qword ptr [rbp - 0x148]
    rdi = v9710;

    // 0x18050b3e6: sub r9, rdi
    r9 = t58;

    // 0x18050b3e9: mov r13, qword ptr [rbp - 0x28]
    r13 = v11637;

    // 0x18050b3ed: or r13, qword ptr [rbp - 0x60]
    r13 = v11743;

    // 0x18050b3f1: mov rsi, r13
    rsi = v13118;

    // 0x18050b3f8: add rdi, rsi
    rdi = v13106;

    // 0x18050b3fb: mov r8, qword ptr [rbp - 0x168]
    r8 = v9046;

    // 0x18050b402: sub r8, rdi
    r8 = t59;

    // 0x18050b405: mov rcx, qword ptr [rbp - 0x38]
    rcx = v11855;

    // 0x18050b40d: add rsi, r8
    rsi = v13151;

    // 0x18050b410: sub r9, rsi
    r9 = v13108;

    // 0x18050b413: add r8, rdi
    r8 = v13131;

    // 0x18050b416: mov rdi, r9
    rdi = v13163;

    // 0x18050b419: mov r12, qword ptr [rbp - 0x30]
    r12 = v12279;

    // 0x18050b421: mov rax, qword ptr [rbp - 0x40]
    rax = v9697;

    // 0x18050b425: mov rsi, qword ptr [rbp - 0x130]
    rsi = v10699;

    // 0x18050b42f: imul rax, r15
    rax = v13191;

    // 0x18050b43a: sub rsi, r8
    rsi = t60;

    // 0x18050b43d: sub rsi, rdi
    rsi = v13222;

    // 0x18050b440: sub r9, rdi
    r9 = v13163;

    // 0x18050b443: add r8, rdi
    r8 = v13171;

    // 0x18050b446: mov rax, qword ptr [rbp - 0x18]
    rax = v12369;

    // 0x18050b44e: sub r9, rsi
    r9 = v13238;

    // 0x18050b451: add r8, rsi
    r8 = v13246;

    // 0x18050b458: add r8, r9
    r8 = v13268;

    // 0x18050b469: mov r11, r10
    r11 = v13030;

    // 0x18050b46f: mov r14, qword ptr [rbp - 0x178]
    r14 = v9658;

    // 0x18050b476: sub r14, rdi
    r14 = t61;

    // 0x18050b483: add r14, rsi
    r14 = t62;

    // 0x18050b486: mov r8, r13
    r8 = v13118;

    // 0x18050b48d: add rdi, r8
    rdi = v13303;

    // 0x18050b490: mov rbx, qword ptr [rbp - 0x180]
    rbx = v9619;

    // 0x18050b497: sub rbx, rdi
    rbx = t63;

    // 0x18050b49a: add rbx, rsi
    rbx = t64;

    // 0x18050b4a1: add r8, rbx
    r8 = v13362;

    // 0x18050b4a4: sub r14, r8
    r14 = v13322;

    // 0x18050b4a7: mov rsi, r14
    rsi = v13374;

    // 0x18050b4bb: mov r12, qword ptr [rbp - 0x188]
    r12 = v9671;

    // 0x18050b4c2: sub r12, r8
    r12 = t65;

    // 0x18050b4d5: sub r8, rbx
    r8 = v13417;

    // 0x18050b4d8: sub r8, rsi
    r8 = v13425;

    // 0x18050b4ec: sub r14, rsi
    r14 = v13374;

    // 0x18050b4ef: sub r14, r10
    r14 = v13455;

    // 0x18050b4f6: add rbx, rdi
    rbx = v13336;

    // 0x18050b4f9: add rbx, rsi
    rbx = v13475;

    // 0x18050b4fc: add rbx, r10
    rbx = v13483;

    // 0x18050b50c: add rdx, r14
    rdx = v13501;

    // 0x18050b50f: mov r14, qword ptr [rbp - 0x70]
    r14 = v8682;

    // 0x18050b524: add rdx, r12
    rdx = t66;

    // 0x18050b527: imul rdx, r15
    rdx = v13532;

    // 0x18050b52b: add r9, rdx
    r9 = t67;

    // 0x18050b535: mov rdi, qword ptr [rbp - 0xe0]
    rdi = v8719;

    // 0x18050b53c: mov rdx, rdi
    rdx = v13563;

    // 0x18050b53f: mov r12, qword ptr [rbp - 0xd0]
    r12 = v8903;

    // 0x18050b546: sub rdx, r12
    rdx = t68;

    // 0x18050b549: or r13, rcx
    r13 = v13149;

    // 0x18050b55a: imul rsi, rdi
    rsi = t69;

    // 0x18050b55e: mov rbx, rdi
    rbx = v13563;

    // 0x18050b561: lea rdi, [r12 + r13]
    rdi = v13567;

    // 0x18050b565: sub rsi, rdi
    rsi = t70;

    // 0x18050b568: mov r10, qword ptr [rbp - 0x30]
    r10 = v12279;

    // 0x18050b570: mov r8, qword ptr [rbp - 0x10]
    r8 = v12546;

    // 0x18050b574: or r8, rax
    r8 = v13254;

    // 0x18050b577: mov r9, qword ptr [rbp - 0x48]
    r9 = v10106;

    // 0x18050b57b: sub r9, rdi
    r9 = t71;

    // 0x18050b57e: sub r9, rsi
    r9 = v13623;

    // 0x18050b585: add rdi, rsi
    rdi = v13596;

    // 0x18050b588: add rsi, r13
    rsi = v13584;

    // 0x18050b58b: sub rdx, rsi
    rdx = v13569;

    // 0x18050b58e: add rdi, r9
    rdi = v13643;

    // 0x18050b591: sub rdx, r9
    rdx = v13659;

    // 0x18050b599: add rdx, rdi
    rdx = v13667;

    // 0x18050b5a3: mov rdx, qword ptr [rbp - 0x190]
    rdx = v9684;

    // 0x18050b5aa: sub rdx, qword ptr [rbp - 0x138]
    rdx = t72;

    // 0x18050b5bb: add rcx, rdx
    rcx = t73;

    // 0x18050b5be: imul rcx, r15
    rcx = v13718;

    // 0x18050b5c2: add rcx, qword ptr [rbp - 0x140]
    rcx = t74;

    // 0x18050b5d0: mov rax, qword ptr [rbp - 0x40]
    rax = v13203;

    // 0x18050b5db: imul r15, qword ptr [rbp - 0x1c0]
    r15 = v8993;

    // 0x18050b5e3: add r15, qword ptr [rbp - 0x58]
    r15 = t75;

    // 0x18050b5e7: mov r9, qword ptr [rbp - 0x198]
    r9 = v9736;

    // 0x18050b5ee: sub r9, r12
    r9 = t76;

    // 0x18050b5f1: mov rdi, qword ptr [rbp - 0x1a0]
    rdi = v9723;

    // 0x18050b5f8: sbb rdi, rbx
    rdi = t77;

    // 0x18050b5fb: mov r13, rbx
    r13 = v13594;

    // 0x18050b616: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v8763;

    // 0x18050b620: mov rcx, r11
    rcx = v13827;

    // 0x18050b62a: mov r11, qword ptr [rbp - 0x118]
    r11 = v11896;

    // 0x18050b634: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v9846;

    // 0x18050b641: mov rax, qword ptr [rbp - 0xa0]
    rax = v9146;

    // 0x18050b652: mov r14, rdx
    r14 = v13874;

    // 0x18050b667: mov rbx, qword ptr [rbp - 0x110]
    rbx = v12802;

    // 0x18050b679: or rsi, qword ptr [rbp - 0x28]
    rsi = v11637;

    // 0x18050b67d: or rsi, r11
    rsi = v13847;

    // 0x18050b680: mov rax, r8
    rax = v13894;

    // 0x18050b683: or rax, r14
    rax = v13881;

    // 0x18050b686: or rax, rbx
    rax = v13919;

    // 0x18050b689: or rax, rsi
    rax = v13935;

    // 0x18050b690: mov rcx, rdi
    rcx = v13965;

    // 0x18050b696: mov rdi, rdx
    rdi = v13972;

    // 0x18050b699: add rdi, rcx
    rdi = v13969;

    // 0x18050b69c: add rax, r12
    rax = v13567;

    // 0x18050b6a3: adc rdi, r13
    rdi = t78;

    // 0x18050b6a6: mov r11, qword ptr [rbp - 0x48]
    r11 = v10106;

    // 0x18050b6aa: mov rcx, qword ptr [rbp - 0x1a8]
    rcx = v9948;

    // 0x18050b6b1: sub rcx, r11
    rcx = v14015;

    // 0x18050b6c7: sub r9, rcx
    r9 = v14031;

    // 0x18050b6d2: add rcx, r9
    rcx = v14043;

    // 0x18050b6d8: mov rdx, rcx
    rdx = v14057;

    // 0x18050b6db: sub rdx, r11
    rdx = v14065;

    // 0x18050b6de: add rdx, qword ptr [rbp - 0x68]
    rdx = v11223;

    // 0x18050b6f0: add r9, rax
    r9 = v14047;

    // 0x18050b6f8: sub rcx, rdx
    rcx = v14057;

    // 0x18050b6fb: add r9, rdx
    r9 = v14097;

    // 0x18050b6fe: add r10, rcx
    r10 = v14101;

    // 0x18050b701: mov r15, qword ptr [rbp - 0x10]
    r15 = v12546;

    // 0x18050b709: sub rcx, r10
    rcx = v14101;

    // 0x18050b70c: add r9, r10
    r9 = v14127;

    // 0x18050b714: add r9, rcx
    r9 = v14147;

    // 0x18050b717: mov r14, qword ptr [rbp - 0x1b0]
    r14 = v9775;

    // 0x18050b71e: sub r14, r13
    r14 = t79;

    // 0x18050b721: mov r12, qword ptr [rbp - 0x1b8]
    r12 = v9762;

    // 0x18050b728: sbb r12, 0
    r12 = t80;

    // 0x18050b72c: mov r10, rsi
    r10 = v13935;

    // 0x18050b733: mov rax, rsi
    rax = v13935;

    // 0x18050b739: mov rcx, rax
    rcx = v14187;

    // 0x18050b73c: mov r11, rdx
    r11 = v14188;

    // 0x18050b73f: or r11, r10
    r11 = v14181;

    // 0x18050b742: mov rsi, rax
    rsi = v14187;

    // 0x18050b745: mov rax, r13
    rax = v13794;

    // 0x18050b748: add rsi, r13
    rsi = v13794;

    // 0x18050b74b: adc r10, rdx
    r10 = t81;

    // 0x18050b74e: mov r13, qword ptr [rbp - 0x70]
    r13 = v8682;

    // 0x18050b759: mov rdi, qword ptr [rbp - 0x158]
    rdi = v10777;

    // 0x18050b760: sub rdi, rax
    rdi = t82;

    // 0x18050b763: mov rdx, qword ptr [rbp - 0x90]
    rdx = v10796;

    // 0x18050b76a: sbb rdx, 0
    rdx = t83;

    // 0x18050b76e: sub rdi, rcx
    rdi = v14238;

    // 0x18050b771: sbb rdx, r11
    rdx = t84;

    // 0x18050b77c: add rsi, rdi
    rsi = v14207;

    // 0x18050b77f: adc r10, rdx
    r10 = t85;

    // 0x18050b782: or rbx, qword ptr [rbp - 0xa8]
    rbx = v13874;

    // 0x18050b789: sub r14, rcx
    r14 = v14161;

    // 0x18050b78c: mov rax, r12
    rax = v14171;

    // 0x18050b78f: sbb rax, r11
    rax = t86;

    // 0x18050b792: mov r12, r13
    r12 = v14223;

    // 0x18050b795: mov rcx, qword ptr [rbp - 0x40]
    rcx = v13986;

    // 0x18050b7a0: sub r14, rdi
    r14 = v14303;

    // 0x18050b7a3: sbb rax, rdx
    rax = t87;

    // 0x18050b7b5: add r14, rsi
    r14 = v14280;

    // 0x18050b7b8: adc rax, r10
    rax = t88;

    // 0x18050b7d3: mov rsi, qword ptr [rbp - 0xd8]
    rsi = v9606;

    // 0x18050b7dd: mov r8, qword ptr [rbp - 0x30]
    r8 = v12279;

    // 0x18050b7e5: mov rdx, qword ptr [rbp - 0x120]
    rdx = v12257;

    // 0x18050b7ec: sub rdx, rax
    rdx = v14427;

    // 0x18050b800: mov rdx, qword ptr [rbp - 0x80]
    rdx = v12890;

    // 0x18050b804: sub rdx, rax
    rdx = v14451;

    // 0x18050b807: sub rdx, rcx
    rdx = v14453;

    // 0x18050b80a: mov rdi, rdx
    rdi = v14461;

    // 0x18050b81a: add rax, rsi
    rax = v14411;

    // 0x18050b81d: add rax, rcx
    rax = v14481;

    // 0x18050b82d: mov r11, qword ptr [rbp - 0x20]
    r11 = v12877;

    // 0x18050b835: add rcx, rdx
    rcx = v14499;

    // 0x18050b864: mov rcx, qword ptr [rbp - 0x28]
    rcx = v11637;

    // 0x18050b884: add rcx, rdx
    rcx = v14575;

    // 0x18050b88c: sub rdx, rcx
    rdx = v14571;

    // 0x18050b899: add rsi, rdx
    rsi = v14597;

    // 0x18050b8a1: sub rdx, rsi
    rdx = v14589;

    // 0x18050b8ae: add rdi, rdx
    rdi = v14619;

    // 0x18050b8b5: sub rdx, rdi
    rdx = v14611;

    // 0x18050b8c2: add r8, rdx
    r8 = v14641;

    // 0x18050b8ca: sub rdx, r8
    rdx = v14633;

    // 0x18050b8d7: add r9, rdx
    r9 = v14663;

    // 0x18050b8de: sub rdx, r9
    rdx = v14655;

    // 0x18050b8eb: add r10, rdx
    r10 = v14685;

    // 0x18050b8f2: add rax, qword ptr [rbp - 0x78]
    rax = v9632;

    // 0x18050b8f6: add rax, rcx
    rax = v14699;

    // 0x18050b8f9: add rax, rsi
    rax = v14707;

    // 0x18050b8fc: add rax, rdi
    rax = v14715;

    // 0x18050b8ff: add rax, r8
    rax = v14723;

    // 0x18050b902: add rax, r9
    rax = v14731;

    // 0x18050b905: add rax, r10
    rax = v14739;

    // 0x18050b923: pop rbp
    rbp = v8692;

    // 0x1803eb6e4: mov rsp, r12
    rsp = v14321;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v13085;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v13280;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v13509;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v13544;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v13687;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v13730;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v2247;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v13749;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v2058;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v13766;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = t89;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v14151;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = t90;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x180185a9d: mov rsi, rdx
    rsi = v14815;

    // 0x180185aa0: mov rbx, rcx
    rbx = v14813;

    // 0x180185aad: mov rdx, rcx
    rdx = v14813;

    // 0x180185ab0: imul rdx, rax
    rdx = t91;

    // 0x180185ab4: mov r15, rdx
    r15 = v14967;

    // 0x180185ab7: shr r15, 0x20
    r15 = t92;

    // 0x180185abb: mov rcx, rdx
    rcx = v14967;

    // 0x180185abe: shr rcx, 0x3c
    rcx = t93;

    // 0x180185ac2: shr r15, cl
    r15 = t94;

    // 0x180185ac5: xor r15, rdx
    r15 = t95;

    // 0x180185ac8: imul r15, rax
    r15 = t96;

    // 0x180185acc: xor r15, rbx
    r15 = t97;

    // 0x180185ad9: imul rax, r15
    rax = t98;

    // 0x180185ae4: neg rax
    rax = t99;

    // 0x180185ae7: mov rdi, qword ptr [rcx + rax]
    rdi = 0x0;

    // 0x180185af5: imul rax, r15
    rax = t100;

    // 0x180185b00: neg rax
    rax = t101;

    // 0x180185b03: mov rcx, qword ptr [rcx + rax]
    rcx = 0x0;

    // 0x180185b11: imul rax, r15
    rax = t102;

    // 0x180185b1c: neg rax
    rax = t103;

    // 0x180185b1f: mov r14, qword ptr [rdx + rax]
    r14 = 0x0;

    // 0x180185b2d: imul rax, r15
    rax = t104;

    // 0x180185b38: neg rax
    rax = t105;

    // 0x180185b3b: mov rdx, qword ptr [rdx + rax]
    rdx = 0x0;

    // 0x180185b49: imul rax, r15
    rax = t106;

    // 0x180185b57: xor r8, rbx
    r8 = t107;

    // 0x180185b5a: xor r8, rax
    r8 = t108;

    // 0x180185b67: imul rax, r15
    rax = t109;

    // 0x180185b72: sub r9, rax
    r9 = t110;

    // 0x180185b75: call r9
    rsp = 0x7fff001fef98;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t111;
    *(uint8_t*)0x7fff001fee4e = t112;
    *(uint8_t*)0x7fff001fee4d = t113;
    *(uint8_t*)0x7fff001fee4c = t114;
    *(uint8_t*)0x7fff001fee4b = t115;
    *(uint8_t*)0x7fff001fee4a = t116;
    *(uint8_t*)0x7fff001fee49 = t117;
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
    *(uint8_t*)0x7fff001fee7f = t118;
    *(uint8_t*)0x7fff001fee7e = t119;
    *(uint8_t*)0x7fff001fee7d = t120;
    *(uint8_t*)0x7fff001fee7c = t121;
    *(uint8_t*)0x7fff001fee7b = t122;
    *(uint8_t*)0x7fff001fee7a = t123;
    *(uint8_t*)0x7fff001fee79 = t124;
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
    *(uint8_t*)0x7fff001fee27 = t125;
    *(uint8_t*)0x7fff001fee26 = t126;
    *(uint8_t*)0x7fff001fee25 = t127;
    *(uint8_t*)0x7fff001fee24 = t128;
    *(uint8_t*)0x7fff001fee23 = t129;
    *(uint8_t*)0x7fff001fee22 = t130;
    *(uint8_t*)0x7fff001fee21 = t131;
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
    *(uint8_t*)0x7fff001feebf = t132;
    *(uint8_t*)0x7fff001feebe = t133;
    *(uint8_t*)0x7fff001feebd = t134;
    *(uint8_t*)0x7fff001feebc = t135;
    *(uint8_t*)0x7fff001feebb = t136;
    *(uint8_t*)0x7fff001feeba = t137;
    *(uint8_t*)0x7fff001feeb9 = t138;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t139;
    *(uint8_t*)0x7fff001feec6 = t140;
    *(uint8_t*)0x7fff001feec5 = t141;
    *(uint8_t*)0x7fff001feec4 = t142;
    *(uint8_t*)0x7fff001feec3 = t143;
    *(uint8_t*)0x7fff001feec2 = t144;
    *(uint8_t*)0x7fff001feec1 = t145;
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
    *(uint8_t*)0x7fff001feee7 = t146;
    *(uint8_t*)0x7fff001feee6 = t147;
    *(uint8_t*)0x7fff001feee5 = t148;
    *(uint8_t*)0x7fff001feee4 = t149;
    *(uint8_t*)0x7fff001feee3 = t150;
    *(uint8_t*)0x7fff001feee2 = t151;
    *(uint8_t*)0x7fff001feee1 = t152;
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
    *(uint8_t*)0x7fff001feeff = t153;
    *(uint8_t*)0x7fff001feefe = t154;
    *(uint8_t*)0x7fff001feefd = t155;
    *(uint8_t*)0x7fff001feefc = t156;
    *(uint8_t*)0x7fff001feefb = t157;
    *(uint8_t*)0x7fff001feefa = t158;
    *(uint8_t*)0x7fff001feef9 = t159;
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
    *(uint8_t*)0x7fff001fef0f = t160;
    *(uint8_t*)0x7fff001fef0e = t161;
    *(uint8_t*)0x7fff001fef0d = t162;
    *(uint8_t*)0x7fff001fef0c = t163;
    *(uint8_t*)0x7fff001fef0b = t164;
    *(uint8_t*)0x7fff001fef0a = t165;
    *(uint8_t*)0x7fff001fef09 = t166;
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
    *(uint8_t*)0x7fff001fef37 = t167;
    *(uint8_t*)0x7fff001fef36 = t168;
    *(uint8_t*)0x7fff001fef35 = t169;
    *(uint8_t*)0x7fff001fef34 = t170;
    *(uint8_t*)0x7fff001fef33 = t171;
    *(uint8_t*)0x7fff001fef32 = t172;
    *(uint8_t*)0x7fff001fef31 = t173;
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
    *(uint8_t*)0x7fff001fef67 = t174;
    *(uint8_t*)0x7fff001fef66 = t175;
    *(uint8_t*)0x7fff001fef65 = t176;
    *(uint8_t*)0x7fff001fef64 = t177;
    *(uint8_t*)0x7fff001fef63 = t178;
    *(uint8_t*)0x7fff001fef62 = t179;
    *(uint8_t*)0x7fff001fef61 = t180;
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
    *(uint8_t*)0x7fff001fef7f = t181;
    *(uint8_t*)0x7fff001fef7e = t182;
    *(uint8_t*)0x7fff001fef7d = t183;
    *(uint8_t*)0x7fff001fef7c = t184;
    *(uint8_t*)0x7fff001fef7b = t185;
    *(uint8_t*)0x7fff001fef7a = t186;
    *(uint8_t*)0x7fff001fef79 = t187;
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
    *(uint8_t*)0x7fff001fefbf = t188;
    *(uint8_t*)0x7fff001fefbe = t189;
    *(uint8_t*)0x7fff001fefbd = t190;
    *(uint8_t*)0x7fff001fefbc = t191;
    *(uint8_t*)0x7fff001fefbb = t192;
    *(uint8_t*)0x7fff001fefba = t193;
    *(uint8_t*)0x7fff001fefb9 = t194;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803e6319: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1809c9d21: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1809c9d32: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1810151e7: push rbp
    *(uint8_t*)0x7fff001fee37 = t188;
    *(uint8_t*)0x7fff001fee36 = t189;
    *(uint8_t*)0x7fff001fee35 = t190;
    *(uint8_t*)0x7fff001fee34 = t191;
    *(uint8_t*)0x7fff001fee33 = t192;
    *(uint8_t*)0x7fff001fee32 = t193;
    *(uint8_t*)0x7fff001fee31 = t194;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x181015215: cmp rdx, 8
    *(bytes<0>*)<sym> = 0x0;

    // 0x181015237: cmp r8, rdx
    *(bytes<0>*)<sym> = 0x5cc29ddeebf5cf56;

    // 0x181015241: mov qword ptr [rbp - 0x48], rdi
    *(uint64_t*)0x7fff001fede8 = v2865;

    // 0x181015251: cmp r8, rdx
    *(bytes<0>*)<sym> = 0xc734e721b8621ffc;

    // 0x181015258: mov qword ptr [rbp - 0x30], rdi
    *(uint64_t*)0x7fff001fee00 = v2897;

    // 0x181015266: cmp r8, rdx
    *(bytes<0>*)<sym> = 0xc734e721b8621ffb;

    // 0x181015272: mov qword ptr [rbp - 0xb0], rdi
    *(uint64_t*)0x7fff001fed80 = v2929;

    // 0x181015294: mov qword ptr [rbp - 0x20], r8
    *(uint64_t*)0x7fff001fee10 = v2832;

    // 0x1810152aa: mov qword ptr [rbp - 0x80], rsi
    *(uint64_t*)0x7fff001fedb0 = v2988;

    // 0x1810152c0: mov qword ptr [rbp - 0xb8], rsi
    *(uint64_t*)0x7fff001fed78 = v3019;

    // 0x1810152cc: mov qword ptr [rbp - 0xf8], rsi
    *(uint8_t*)0x7fff001fed3f = t195;
    *(uint8_t*)0x7fff001fed3e = t196;
    *(uint8_t*)0x7fff001fed3d = t197;
    *(uint8_t*)0x7fff001fed3c = t198;
    *(uint8_t*)0x7fff001fed3b = t199;
    *(uint8_t*)0x7fff001fed3a = t200;
    *(uint8_t*)0x7fff001fed39 = t201;
    *(uint64_t*)0x7fff001fed38 = v3032;

    // 0x1810152db: mov qword ptr [rbp - 0x108], rsi
    *(uint8_t*)0x7fff001fed2f = t202;
    *(uint8_t*)0x7fff001fed2e = t203;
    *(uint8_t*)0x7fff001fed2d = t204;
    *(uint8_t*)0x7fff001fed2c = t205;
    *(uint8_t*)0x7fff001fed2b = t206;
    *(uint8_t*)0x7fff001fed2a = t207;
    *(uint8_t*)0x7fff001fed29 = t208;
    *(uint64_t*)0x7fff001fed28 = v3045;

    // 0x1810152ea: mov qword ptr [rbp - 0x78], rsi
    *(uint8_t*)0x7fff001fedbf = t209;
    *(uint8_t*)0x7fff001fedbe = t210;
    *(uint8_t*)0x7fff001fedbd = t211;
    *(uint8_t*)0x7fff001fedbc = t212;
    *(uint8_t*)0x7fff001fedbb = t213;
    *(uint8_t*)0x7fff001fedba = t214;
    *(uint8_t*)0x7fff001fedb9 = t215;
    *(uint64_t*)0x7fff001fedb8 = v3058;

    // 0x1810152f6: mov qword ptr [rbp - 0x110], rsi
    *(uint8_t*)0x7fff001fed27 = t216;
    *(uint8_t*)0x7fff001fed26 = t217;
    *(uint8_t*)0x7fff001fed25 = t218;
    *(uint8_t*)0x7fff001fed24 = t219;
    *(uint8_t*)0x7fff001fed23 = t220;
    *(uint8_t*)0x7fff001fed22 = t221;
    *(uint8_t*)0x7fff001fed21 = t222;
    *(uint64_t*)0x7fff001fed20 = v3071;

    // 0x181015305: mov qword ptr [rbp - 0xf0], rsi
    *(uint8_t*)0x7fff001fed47 = t223;
    *(uint8_t*)0x7fff001fed46 = t224;
    *(uint8_t*)0x7fff001fed45 = t225;
    *(uint8_t*)0x7fff001fed44 = t226;
    *(uint8_t*)0x7fff001fed43 = t227;
    *(uint8_t*)0x7fff001fed42 = t228;
    *(uint8_t*)0x7fff001fed41 = t229;
    *(uint64_t*)0x7fff001fed40 = v3084;

    // 0x181015314: mov qword ptr [rbp - 0x40], rsi
    *(uint64_t*)0x7fff001fedf0 = v3097;

    // 0x181015320: mov qword ptr [rbp - 0x28], rdi
    *(uint8_t*)0x7fff001fee0f = t230;
    *(uint8_t*)0x7fff001fee0e = t231;
    *(uint8_t*)0x7fff001fee0d = t232;
    *(uint8_t*)0x7fff001fee0c = t233;
    *(uint8_t*)0x7fff001fee0b = t234;
    *(uint8_t*)0x7fff001fee0a = t235;
    *(uint8_t*)0x7fff001fee09 = t236;
    *(uint64_t*)0x7fff001fee08 = v3110;

    // 0x181015324: mov qword ptr [rdx + rcx], rsi
    *(uint64_t*)0x7fff001fedc0 = v3097;

    // 0x181015332: mov qword ptr [rbp - 0x100], r12
    *(uint64_t*)0x7fff001fed30 = v2673;

    // 0x18101533f: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v3149;

    // 0x18101534d: mov qword ptr [rbp - 0x38], rbx
    *(uint64_t*)0x7fff001fedf8 = v3171;

    // 0x181015354: cmp rax, 8
    *(bytes<0>*)<sym> = 0x0;

    // 0x18101541a: mov qword ptr [rbp - 0x58], r10
    *(uint64_t*)0x7fff001fedd8 = v3360;

    // 0x181015472: cmp r11, rax
    *(bytes<0>*)<sym> = 0xf3c968435ae58c53;

    // 0x181015492: mov qword ptr [rbp - 0x68], r10
    *(uint64_t*)0x7fff001fedc8 = v3563;

    // 0x1810154f2: mov qword ptr [rdx + rsi], rcx
    *(uint8_t*)0x7 = t237;
    *(uint8_t*)0x6 = t238;
    *(uint8_t*)0x5 = t239;
    *(uint8_t*)0x4 = t240;
    *(uint8_t*)0x3 = t241;
    *(uint8_t*)0x2 = t242;
    *(uint8_t*)0x1 = t243;
    *(uint64_t*)0x0 = v3680;

    // 0x1810154fa: mov byte ptr [rbp - 2], cl
    *(uint8_t*)0x7fff001fee2e = 0x1;

    // 0x18101552b: mov qword ptr [rbp - 0x60], r11
    *(uint64_t*)0x7fff001fedd0 = v3765;

    // 0x181015534: cmp eax, edx
    *(bytes<0>*)<sym> = 0x8;

    // 0x181015550: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v3835;

    // 0x181015554: cmp r11d, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x181015585: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v3913;

    // 0x1810155ca: cmp rsi, 0x18
    *(bytes<0>*)<sym> = 0x0;

    // 0x1810155d9: mov qword ptr [rax + rcx], rdx
    *(uint8_t*)0xf = t244;
    *(uint8_t*)0xe = t245;
    *(uint8_t*)0xd = t246;
    *(uint8_t*)0xc = t247;
    *(uint8_t*)0xb = t248;
    *(uint8_t*)0xa = t249;
    *(uint8_t*)0x9 = t250;
    *(uint64_t*)0x8 = v3980;

    // 0x181015610: mov qword ptr [rbp - 0xa8], rdx
    *(uint64_t*)0x7fff001fed88 = v4118;

    // 0x18101561e: cmp rax, qword ptr [rbp - 0x18]
    *(bytes<0>*)<sym> = v4138;

    // 0x1810156a7: mov dword ptr [r8 + rax], ecx
    *(uint32_t*)0x7fff001fedc0 = 0x400;

    // 0x1810156bf: cmp rax, 0x10
    *(bytes<0>*)<sym> = 0x0;

    // 0x1810156f4: cmp ecx, 0x10
    *(bytes<0>*)<sym> = 0x0;

    // 0x18101570d: test r9d, 0xfffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x181015787: mov qword ptr [rcx + rax], r9
    *(uint8_t*)0x17 = 0x0;
    *(uint8_t*)0x16 = 0x0;
    *(uint8_t*)0x15 = 0x0;
    *(uint8_t*)0x14 = 0x0;
    *(uint8_t*)0x13 = 0x0;
    *(uint8_t*)0x12 = 0x0;
    *(uint8_t*)0x11 = 0x0;
    *(uint64_t*)0x10 = v4605;

    // 0x18101579c: cmp rax, qword ptr [rbp - 0x18]
    *(bytes<0>*)<sym> = v4634;

    // 0x1810157e7: cmp rax, 0x28
    *(bytes<0>*)<sym> = 0x0;

    // 0x181015893: mov qword ptr [rbp - 0xc0], rsi
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v4347;

    // 0x1810158a8: cmp r8d, 0x18
    *(bytes<0>*)<sym> = 0x0;

    // 0x1810158bf: test ebx, 0xfffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1810158fc: mov qword ptr [rbp - 0x88], r8
    *(uint64_t*)0x7fff001feda8 = v5096;

    // 0x181015912: mov dword ptr [rbp - 0x50], esi
    *(uint32_t*)0x7fff001fede0 = 0x8c4d0101;

    // 0x181015915: cmp rcx, qword ptr [rbp - 0x18]
    *(bytes<0>*)<sym> = v5089;

    // 0x181015960: mov qword ptr [rbp - 0x90], rdi
    *(uint64_t*)0x7fff001feda0 = v5192;

    // 0x18101598c: cmp rcx, rax
    *(bytes<0>*)<sym> = 0x1285a1400;

    // 0x181015a4b: mov qword ptr [rbp - 0x98], rax
    *(uint64_t*)0x7fff001fed98 = v5426;

    // 0x181015aa5: cmp r12, rcx
    *(bytes<0>*)<sym> = 0xd198ab615e28452b;

    // 0x181015ab2: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v5624;

    // 0x181015ae6: mov qword ptr [rbp - 0xe8], rsi
    *(uint64_t*)0x7fff001fed48 = v5697;

    // 0x181015afd: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = t251;
    *(uint8_t*)0x7fff001fee26 = t252;
    *(uint8_t*)0x7fff001fee25 = t253;
    *(uint8_t*)0x7fff001fee24 = t254;
    *(uint8_t*)0x7fff001fee23 = t255;
    *(uint8_t*)0x7fff001fee22 = t256;
    *(uint8_t*)0x7fff001fee21 = t257;
    *(uint64_t*)0x7fff001fee20 = v5726;

    // 0x181015b36: mov qword ptr [rbp - 0xa8], rsi
    *(uint64_t*)0x7fff001fed88 = v5775;

    // 0x181015b58: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v5822;

    // 0x181015b74: mov qword ptr [rbp - 0xb0], rdx
    *(uint64_t*)0x7fff001fed80 = v5857;

    // 0x181015be4: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v5986;

    // 0x181015ca1: mov qword ptr [rbp - 0x10], rdi
    *(uint8_t*)0x7fff001fee27 = t258;
    *(uint8_t*)0x7fff001fee26 = t259;
    *(uint8_t*)0x7fff001fee25 = t260;
    *(uint8_t*)0x7fff001fee24 = t261;
    *(uint8_t*)0x7fff001fee23 = t262;
    *(uint8_t*)0x7fff001fee22 = t263;
    *(uint8_t*)0x7fff001fee21 = t264;
    *(uint64_t*)0x7fff001fee20 = v6202;

    // 0x181015ca9: mov qword ptr [rbp - 0xe0], r12
    *(uint8_t*)0x7fff001fed57 = t265;
    *(uint8_t*)0x7fff001fed56 = t266;
    *(uint8_t*)0x7fff001fed55 = t267;
    *(uint8_t*)0x7fff001fed54 = t268;
    *(uint8_t*)0x7fff001fed53 = t269;
    *(uint8_t*)0x7fff001fed52 = t270;
    *(uint8_t*)0x7fff001fed51 = t271;
    *(uint64_t*)0x7fff001fed50 = v6217;

    // 0x181015cbd: mov dword ptr [rbp - 0xcc], eax
    *(uint32_t*)0x7fff001fed64 = 0x73b30000;

    // 0x181015cca: mov qword ptr [rbp - 0x18], r12
    *(uint64_t*)0x7fff001fee18 = v6258;

    // 0x181015d20: cmp r12, rax
    *(bytes<0>*)<sym> = 0x366f16a3899bcc0;

    // 0x181015d30: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v6378;

    // 0x181015d64: mov qword ptr [rbp - 0x58], r11
    *(uint64_t*)0x7fff001fedd8 = v6451;

    // 0x181015d8a: mov qword ptr [rbp - 0xd8], rcx
    *(uint64_t*)0x7fff001fed58 = v6497;

    // 0x181015e06: mov qword ptr [rbp - 0x60], rax
    *(uint64_t*)0x7fff001fedd0 = v6636;

    // 0x181015e2a: cmp r12, rax
    *(bytes<0>*)<sym> = 0xc1f63789f04a96dd;

    // 0x181015e67: mov word ptr [rdx + r8], cx
    *(uint8_t*)0x19 = 0x1;
    *(uint8_t*)0x18 = 0x1;
    *(uint16_t*)0x18 = 0x101;

    // 0x181015e85: cmp r12, rax
    *(bytes<0>*)<sym> = 0xb4f650a7a01fe96d;

    // 0x181015ec0: mov qword ptr [rdx + rcx], r10
    *(uint8_t*)0x47 = t272;
    *(uint8_t*)0x46 = t273;
    *(uint8_t*)0x45 = t274;
    *(uint8_t*)0x44 = t275;
    *(uint8_t*)0x43 = t276;
    *(uint8_t*)0x42 = t277;
    *(uint8_t*)0x41 = t278;
    *(uint64_t*)0x40 = v5884;

    // 0x181015ed5: mov word ptr [rcx + rsi], dx
    *(uint8_t*)0x51 = 0x0;
    *(uint8_t*)0x50 = 0x0;
    *(uint16_t*)0x50 = 0x0;

    // 0x181015eed: cmp r12, rax
    *(bytes<0>*)<sym> = 0xd30cbd5c46fbec0b;

    // 0x181015f2a: mov qword ptr [rbp - 0x10], r10
    *(uint64_t*)0x7fff001fee20 = v6946;

    // 0x181015f46: mov qword ptr [rbp - 0x50], r14
    *(uint8_t*)0x7fff001fede3 = 0xe1;
    *(uint8_t*)0x7fff001fede2 = 0xce;
    *(uint8_t*)0x7fff001fede1 = 0x7e;
    *(uint64_t*)0x7fff001fede0 = v6986;

    // 0x181015f5e: mov qword ptr [rbp - 0x38], rsi
    *(uint64_t*)0x7fff001fedf8 = v7019;

    // 0x181015f96: mov qword ptr [rbp - 0xa0], rdi
    *(uint64_t*)0x7fff001fed90 = v7090;

    // 0x181015faa: mov qword ptr [rbp - 0x90], r10
    *(uint64_t*)0x7fff001feda0 = v7108;

    // 0x181015fc5: mov qword ptr [rbp - 0x98], r11
    *(uint64_t*)0x7fff001fed98 = v7155;

    // 0x1810160ae: mov qword ptr [rbp - 0x30], rsi
    *(uint64_t*)0x7fff001fee00 = v7425;

    // 0x1810160fb: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x87dea83d3dd7ac7e;

    // 0x181016171: mov qword ptr [rbp - 0x48], rdx
    *(uint64_t*)0x7fff001fede8 = v7643;

    // 0x181016178: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v7662;

    // 0x18101618c: mov qword ptr [rbp - 0x58], rdi
    *(uint64_t*)0x7fff001fedd8 = v7681;

    // 0x1810161db: mov qword ptr [rbp - 0xb8], r9
    *(uint64_t*)0x7fff001fed78 = v7802;

    // 0x18101622a: mov qword ptr [r11], r14
    *(uint64_t*)0x7fff001fee40 = v7810;

    // 0x18101622d: mov qword ptr [r11 + 0x78], r8
    *(uint8_t*)0x7fff001feebf = t279;
    *(uint8_t*)0x7fff001feebe = t280;
    *(uint8_t*)0x7fff001feebd = t281;
    *(uint8_t*)0x7fff001feebc = t282;
    *(uint8_t*)0x7fff001feebb = t283;
    *(uint8_t*)0x7fff001feeba = t284;
    *(uint8_t*)0x7fff001feeb9 = t285;
    *(uint64_t*)0x7fff001feeb8 = v7893;

    // 0x18101626a: mov qword ptr [r11 + 0xa0], rcx
    *(uint8_t*)0x7fff001feee7 = t286;
    *(uint8_t*)0x7fff001feee6 = t287;
    *(uint8_t*)0x7fff001feee5 = t288;
    *(uint8_t*)0x7fff001feee4 = t289;
    *(uint8_t*)0x7fff001feee3 = t290;
    *(uint8_t*)0x7fff001feee2 = t291;
    *(uint8_t*)0x7fff001feee1 = t292;
    *(uint64_t*)0x7fff001feee0 = v7968;

    // 0x18101627a: mov qword ptr [rbp - 0x88], r13
    *(uint64_t*)0x7fff001feda8 = v7869;

    // 0x1810162a8: mov qword ptr [r11 + 0xb8], rax
    *(uint8_t*)0x7fff001feeff = t293;
    *(uint8_t*)0x7fff001feefe = t294;
    *(uint8_t*)0x7fff001feefd = t295;
    *(uint8_t*)0x7fff001feefc = t296;
    *(uint8_t*)0x7fff001feefb = t297;
    *(uint8_t*)0x7fff001feefa = t298;
    *(uint8_t*)0x7fff001feef9 = t299;
    *(uint64_t*)0x7fff001feef8 = v8057;

    // 0x1810162cb: mov qword ptr [r11 + 0xc8], rax
    *(uint8_t*)0x7fff001fef0f = t300;
    *(uint8_t*)0x7fff001fef0e = t301;
    *(uint8_t*)0x7fff001fef0d = t302;
    *(uint8_t*)0x7fff001fef0c = t303;
    *(uint8_t*)0x7fff001fef0b = t304;
    *(uint8_t*)0x7fff001fef0a = t305;
    *(uint8_t*)0x7fff001fef09 = t306;
    *(uint64_t*)0x7fff001fef08 = v8088;

    // 0x18101631b: mov qword ptr [rbp - 0x20], r9
    *(uint64_t*)0x7fff001fee10 = v8175;

    // 0x181016350: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v8221;

    // 0x18101643d: mov qword ptr [r11 + 0x170], r15
    *(uint64_t*)0x7fff001fefb0 = v8519;

    // 0x181016457: mov qword ptr [r11 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v8556;

    // 0x181016477: mov qword ptr [r11 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v8591;

    // 0x18050a5ec: push rbp
    *(uint8_t*)0x7fff001fee37 = t307;
    *(uint8_t*)0x7fff001fee36 = t308;
    *(uint8_t*)0x7fff001fee35 = t309;
    *(uint8_t*)0x7fff001fee34 = t310;
    *(uint8_t*)0x7fff001fee33 = t311;
    *(uint8_t*)0x7fff001fee32 = t312;
    *(uint8_t*)0x7fff001fee31 = t313;
    *(uint64_t*)0x7fff001fee30 = v8692;

    // 0x18050a626: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xeaf60b3331dfb247;

    // 0x18050a638: cmp r10, rdx
    *(bytes<0>*)<sym> = 0xeaf60b3331dfb248;

    // 0x18050a63f: mov qword ptr [rbp - 0xc8], rdi
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v8763;

    // 0x18050a66d: mov qword ptr [rbp - 0x60], r9
    *(uint64_t*)0x7fff001fedd0 = v8721;

    // 0x18050a67e: mov qword ptr [rbp - 0xe0], r8
    *(uint8_t*)0x7fff001fed57 = t314;
    *(uint8_t*)0x7fff001fed56 = t315;
    *(uint8_t*)0x7fff001fed55 = t316;
    *(uint8_t*)0x7fff001fed54 = t317;
    *(uint8_t*)0x7fff001fed53 = t318;
    *(uint8_t*)0x7fff001fed52 = t319;
    *(uint8_t*)0x7fff001fed51 = t320;
    *(uint64_t*)0x7fff001fed50 = v8719;

    // 0x18050a699: cmp rdi, rsi
    *(bytes<0>*)<sym> = t321;

    // 0x18050a69c: adc edx, 0
    *(bytes<0>*)<sym> = t322;

    // 0x18050a6a6: mov qword ptr [rbp - 0xd0], rdx
    *(uint8_t*)0x7fff001fed67 = t323;
    *(uint8_t*)0x7fff001fed66 = t324;
    *(uint8_t*)0x7fff001fed65 = t325;
    *(uint8_t*)0x7fff001fed64 = t326;
    *(uint8_t*)0x7fff001fed63 = t327;
    *(uint8_t*)0x7fff001fed62 = t328;
    *(uint8_t*)0x7fff001fed61 = t329;
    *(uint64_t*)0x7fff001fed60 = v8903;

    // 0x18050a6ba: mov qword ptr [rbp - 0x68], rdx
    *(uint64_t*)0x7fff001fedc8 = v8923;

    // 0x18050a6cb: mov qword ptr [rbp - 0x38], rsi
    *(uint64_t*)0x7fff001fedf8 = v8943;

    // 0x18050a6dd: mov qword ptr [rbp - 0x170], rsi
    *(uint8_t*)0x7fff001fecc7 = t330;
    *(uint8_t*)0x7fff001fecc6 = t331;
    *(uint8_t*)0x7fff001fecc5 = t332;
    *(uint8_t*)0x7fff001fecc4 = t333;
    *(uint8_t*)0x7fff001fecc3 = t334;
    *(uint8_t*)0x7fff001fecc2 = t335;
    *(uint8_t*)0x7fff001fecc1 = t336;
    *(uint64_t*)0x7fff001fecc0 = v8974;

    // 0x18050a6ec: mov qword ptr [rbp - 0x1c0], rdx
    *(uint8_t*)0x7fff001fec77 = t337;
    *(uint8_t*)0x7fff001fec76 = t338;
    *(uint8_t*)0x7fff001fec75 = t339;
    *(uint8_t*)0x7fff001fec74 = t340;
    *(uint8_t*)0x7fff001fec73 = t341;
    *(uint8_t*)0x7fff001fec72 = t342;
    *(uint8_t*)0x7fff001fec71 = t343;
    *(uint64_t*)0x7fff001fec70 = v8993;

    // 0x18050a6fb: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v9012;

    // 0x18050a702: mov dword ptr [rbp - 0x4c], edx
    *(uint8_t*)0x7fff001fede7 = 0x3;
    *(uint8_t*)0x7fff001fede6 = 0xd1;
    *(uint8_t*)0x7fff001fede5 = 0x90;
    *(uint8_t*)0x7fff001fede4 = 0xbb;
    *(uint32_t*)0x7fff001fede4 = 0x3d190bb;

    // 0x18050a710: mov qword ptr [rbp - 0x168], rsi
    *(uint8_t*)0x7fff001feccf = t344;
    *(uint8_t*)0x7fff001fecce = t345;
    *(uint8_t*)0x7fff001feccd = t346;
    *(uint8_t*)0x7fff001feccc = t347;
    *(uint8_t*)0x7fff001feccb = t348;
    *(uint8_t*)0x7fff001fecca = t349;
    *(uint8_t*)0x7fff001fecc9 = t350;
    *(uint64_t*)0x7fff001fecc8 = v9046;

    // 0x18050a728: mov qword ptr [rbp - 0x10], rsi
    *(uint8_t*)0x7fff001fee27 = t351;
    *(uint8_t*)0x7fff001fee26 = t352;
    *(uint8_t*)0x7fff001fee25 = t353;
    *(uint8_t*)0x7fff001fee24 = t354;
    *(uint8_t*)0x7fff001fee23 = t355;
    *(uint8_t*)0x7fff001fee22 = t356;
    *(uint8_t*)0x7fff001fee21 = t357;
    *(uint64_t*)0x7fff001fee20 = v9069;

    // 0x18050a738: cmp r10, rdx
    *(bytes<0>*)<sym> = 0x8d14bf11d0b8ea73;

    // 0x18050a73f: mov qword ptr [rbp - 0x160], rsi
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v9103;

    // 0x18050a752: cmp r10, rdx
    *(bytes<0>*)<sym> = 0x8d14bf11d0b8ea74;

    // 0x18050a758: mov qword ptr [rbp - 0x98], r10
    *(uint8_t*)0x7fff001fed9f = 0x62;
    *(uint8_t*)0x7fff001fed9e = 0xb0;
    *(uint8_t*)0x7fff001fed9d = 0x4a;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x88;
    *(uint8_t*)0x7fff001fed9a = 0x1e;
    *(uint8_t*)0x7fff001fed99 = 0xb2;
    *(uint64_t*)0x7fff001fed98 = v8723;

    // 0x18050a763: mov qword ptr [rbp - 0xa0], rsi
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v9146;

    // 0x18050a792: mov dword ptr [rbp - 0x28], esi
    *(uint32_t*)0x7fff001fee08 = 0x0;

    // 0x18050a7a8: mov dword ptr [rbp - 0x58], ecx
    *(uint32_t*)0x7fff001fedd8 = 0x0;

    // 0x18050a7ad: cmp r10d, 8
    *(bytes<0>*)<sym> = 0x0;

    // 0x18050a7c9: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v9283;

    // 0x18050a7d0: test edx, 0x7fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18050a7ee: mov qword ptr [rbp - 0x70], r12
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x7f;
    *(uint8_t*)0x7fff001fedc4 = 0xff;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x1f;
    *(uint8_t*)0x7fff001fedc1 = 0xee;
    *(uint64_t*)0x7fff001fedc0 = v8682;

    // 0x18050a860: mov qword ptr [rbp - 0x20], rbx
    *(uint64_t*)0x7fff001fee10 = v9487;

    // 0x18050a87a: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x6035887978d84d59;

    // 0x18050a87d: movsd xmm0, qword ptr [rbp - 0xd0]
    *(bytes<0>*)<sym> = t358;

    // 0x18050a889: mov dword ptr [rbp - 0xbc], r15d
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint32_t*)0x7fff001fed74 = 0x0;

    // 0x18050a8c4: movsd xmm1, qword ptr [rbp - 0xe0]
    *(bytes<0>*)<sym> = t359;

    // 0x18050a8cc: movlhps xmm0, xmm1
    *(bytes<0>*)<sym> = t360;

    // 0x18050a8d6: mov qword ptr [rbp - 0xd8], r12
    *(uint8_t*)0x7fff001fed5f = 0x12;
    *(uint8_t*)0x7fff001fed5e = 0x75;
    *(uint8_t*)0x7fff001fed5d = 0xdd;
    *(uint8_t*)0x7fff001fed5c = 0x12;
    *(uint8_t*)0x7fff001fed5b = 0x64;
    *(uint8_t*)0x7fff001fed5a = 0xc6;
    *(uint8_t*)0x7fff001fed59 = 0x3a;
    *(uint64_t*)0x7fff001fed58 = v9606;

    // 0x18050a8e1: mov qword ptr [rbp - 0x180], r12
    *(uint8_t*)0x7fff001fecb7 = t361;
    *(uint8_t*)0x7fff001fecb6 = t362;
    *(uint8_t*)0x7fff001fecb5 = t363;
    *(uint8_t*)0x7fff001fecb4 = t364;
    *(uint8_t*)0x7fff001fecb3 = t365;
    *(uint8_t*)0x7fff001fecb2 = t366;
    *(uint8_t*)0x7fff001fecb1 = t367;
    *(uint64_t*)0x7fff001fecb0 = v9619;

    // 0x18050a8ec: mov qword ptr [rbp - 0x78], r9
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x1;
    *(uint8_t*)0x7fff001fedbb = 0x7f;
    *(uint8_t*)0x7fff001fedba = 0xff;
    *(uint8_t*)0x7fff001fedb9 = 0xb6;
    *(uint64_t*)0x7fff001fedb8 = v9632;

    // 0x18050a8f4: mov qword ptr [rbp - 0x150], r12
    *(uint8_t*)0x7fff001fece7 = t368;
    *(uint8_t*)0x7fff001fece6 = t369;
    *(uint8_t*)0x7fff001fece5 = t370;
    *(uint8_t*)0x7fff001fece4 = t371;
    *(uint8_t*)0x7fff001fece3 = t372;
    *(uint8_t*)0x7fff001fece2 = t373;
    *(uint8_t*)0x7fff001fece1 = t374;
    *(uint64_t*)0x7fff001fece0 = v9645;

    // 0x18050a902: mov qword ptr [rbp - 0x178], r12
    *(uint8_t*)0x7fff001fecbf = t375;
    *(uint8_t*)0x7fff001fecbe = t376;
    *(uint8_t*)0x7fff001fecbd = t377;
    *(uint8_t*)0x7fff001fecbc = t378;
    *(uint8_t*)0x7fff001fecbb = t379;
    *(uint8_t*)0x7fff001fecba = t380;
    *(uint8_t*)0x7fff001fecb9 = t381;
    *(uint64_t*)0x7fff001fecb8 = v9658;

    // 0x18050a910: mov qword ptr [rbp - 0x188], r12
    *(uint8_t*)0x7fff001fecaf = t382;
    *(uint8_t*)0x7fff001fecae = t383;
    *(uint8_t*)0x7fff001fecad = t384;
    *(uint8_t*)0x7fff001fecac = t385;
    *(uint8_t*)0x7fff001fecab = t386;
    *(uint8_t*)0x7fff001fecaa = t387;
    *(uint8_t*)0x7fff001feca9 = t388;
    *(uint64_t*)0x7fff001feca8 = v9671;

    // 0x18050a91e: mov qword ptr [rbp - 0x190], r12
    *(uint8_t*)0x7fff001feca7 = t389;
    *(uint8_t*)0x7fff001feca6 = t390;
    *(uint8_t*)0x7fff001feca5 = t391;
    *(uint8_t*)0x7fff001feca4 = t392;
    *(uint8_t*)0x7fff001feca3 = t393;
    *(uint8_t*)0x7fff001feca2 = t394;
    *(uint8_t*)0x7fff001feca1 = t395;
    *(uint64_t*)0x7fff001feca0 = v9684;

    // 0x18050a92c: mov qword ptr [rbp - 0x40], r12
    *(uint64_t*)0x7fff001fedf0 = v9697;

    // 0x18050a937: mov qword ptr [rbp - 0x148], r12
    *(uint8_t*)0x7fff001fecef = t396;
    *(uint8_t*)0x7fff001fecee = t397;
    *(uint8_t*)0x7fff001feced = t398;
    *(uint8_t*)0x7fff001fecec = t399;
    *(uint8_t*)0x7fff001feceb = t400;
    *(uint8_t*)0x7fff001fecea = t401;
    *(uint8_t*)0x7fff001fece9 = t402;
    *(uint64_t*)0x7fff001fece8 = v9710;

    // 0x18050a945: mov qword ptr [rbp - 0x1a0], r12
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x0;
    *(uint8_t*)0x7fff001fec94 = 0x0;
    *(uint8_t*)0x7fff001fec93 = 0x0;
    *(uint8_t*)0x7fff001fec92 = 0x0;
    *(uint8_t*)0x7fff001fec91 = 0x0;
    *(uint64_t*)0x7fff001fec90 = v9723;

    // 0x18050a953: mov qword ptr [rbp - 0x198], r12
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x0;
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x0;
    *(uint64_t*)0x7fff001fec98 = v9736;

    // 0x18050a961: mov qword ptr [rbp - 0x90], r9
    *(uint8_t*)0x7fff001feda7 = t403;
    *(uint8_t*)0x7fff001feda6 = t404;
    *(uint8_t*)0x7fff001feda5 = t405;
    *(uint8_t*)0x7fff001feda4 = t406;
    *(uint8_t*)0x7fff001feda3 = t407;
    *(uint8_t*)0x7fff001feda2 = t408;
    *(uint8_t*)0x7fff001feda1 = t409;
    *(uint64_t*)0x7fff001feda0 = v9749;

    // 0x18050a96f: mov qword ptr [rbp - 0x1b8], r12
    *(uint8_t*)0x7fff001fec7f = 0x0;
    *(uint8_t*)0x7fff001fec7e = 0x0;
    *(uint8_t*)0x7fff001fec7d = 0x0;
    *(uint8_t*)0x7fff001fec7c = 0x0;
    *(uint8_t*)0x7fff001fec7b = 0x0;
    *(uint8_t*)0x7fff001fec7a = 0x0;
    *(uint8_t*)0x7fff001fec79 = 0x0;
    *(uint64_t*)0x7fff001fec78 = v9762;

    // 0x18050a97d: mov qword ptr [rbp - 0x1b0], r12
    *(uint8_t*)0x7fff001fec87 = 0x0;
    *(uint8_t*)0x7fff001fec86 = 0x0;
    *(uint8_t*)0x7fff001fec85 = 0x0;
    *(uint8_t*)0x7fff001fec84 = 0x0;
    *(uint8_t*)0x7fff001fec83 = 0x0;
    *(uint8_t*)0x7fff001fec82 = 0x0;
    *(uint8_t*)0x7fff001fec81 = 0x0;
    *(uint64_t*)0x7fff001fec80 = v9775;

    // 0x18050a98e: movups xmmword ptr [rcx + rax], xmm0
    *(uint8_t*)0x7fff001ff0bf = t314;
    *(uint8_t*)0x7fff001ff0be = t315;
    *(uint8_t*)0x7fff001ff0bd = t316;
    *(uint8_t*)0x7fff001ff0bc = t317;
    *(uint8_t*)0x7fff001ff0bb = t318;
    *(uint8_t*)0x7fff001ff0ba = t319;
    *(uint8_t*)0x7fff001ff0b9 = t320;
    *(uint8_t*)0x7fff001ff0b8 = t410;
    *(uint8_t*)0x7fff001ff0b7 = t323;
    *(uint8_t*)0x7fff001ff0b6 = t324;
    *(uint8_t*)0x7fff001ff0b5 = t325;
    *(uint8_t*)0x7fff001ff0b4 = t326;
    *(uint8_t*)0x7fff001ff0b3 = t327;
    *(uint8_t*)0x7fff001ff0b2 = t328;
    *(uint8_t*)0x7fff001ff0b1 = t329;
    *(uint128_t*)0x7fff001ff0b0 = v9601;

    // 0x18050a9ac: cmp rdx, rax
    *(bytes<0>*)<sym> = 0xac5579b61fe87f03;

    // 0x18050a9b5: mov qword ptr [rbp - 0xa8], rcx
    *(uint64_t*)0x7fff001fed88 = v9846;

    // 0x18050a9fe: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x24438299d2025626;

    // 0x18050aa14: mov qword ptr [rbp - 0x1a8], rcx
    *(uint8_t*)0x7fff001fec8f = t411;
    *(uint8_t*)0x7fff001fec8e = t412;
    *(uint8_t*)0x7fff001fec8d = t413;
    *(uint8_t*)0x7fff001fec8c = t414;
    *(uint8_t*)0x7fff001fec8b = t415;
    *(uint8_t*)0x7fff001fec8a = t416;
    *(uint8_t*)0x7fff001fec89 = t417;
    *(uint64_t*)0x7fff001fec88 = v9948;

    // 0x18050aa23: mov dword ptr [rbp - 0xb8], edx
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint32_t*)0x7fff001fed78 = 0x0;

    // 0x18050aa56: mov qword ptr [rcx + rdi], rax
    *(uint8_t*)0x7fff001fed47 = t418;
    *(uint8_t*)0x7fff001fed46 = t419;
    *(uint8_t*)0x7fff001fed45 = t420;
    *(uint8_t*)0x7fff001fed44 = t421;
    *(uint8_t*)0x7fff001fed43 = t422;
    *(uint8_t*)0x7fff001fed42 = t423;
    *(uint8_t*)0x7fff001fed41 = t424;
    *(uint64_t*)0x7fff001fed40 = v10011;

    // 0x18050aa9c: mov qword ptr [rcx + rdi], rdx
    *(uint64_t*)0x7fff001fed40 = v10079;

    // 0x18050aab0: cmp eax, 0x18
    *(bytes<0>*)<sym> = 0x0;

    // 0x18050aac6: test edx, 0x7fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18050ab19: cmp eax, dword ptr [rbp - 0x28]
    *(bytes<0>*)<sym> = 0x1c;

    // 0x18050ab32: cmp edi, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x18050ab87: mov qword ptr [rbp - 0x48], r10
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v10106;

    // 0x18050ab98: cmp eax, 0x10
    *(bytes<0>*)<sym> = 0x0;

    // 0x18050abae: test edx, 0x7fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18050ac0a: cmp edi, r8d
    *(bytes<0>*)<sym> = 0x20;

    // 0x18050ac1f: cmp esi, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x18050ac2f: mov qword ptr [rcx + r10], rdx
    *(uint64_t*)0x7fff001fed40 = v10586;

    // 0x18050ac47: mov qword ptr [rbp - 0x130], rdi
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v10699;

    // 0x18050ac8a: mov qword ptr [rbp - 0x158], rsi
    *(uint8_t*)0x7fff001fecdf = 0x87;
    *(uint8_t*)0x7fff001fecde = 0xdf;
    *(uint8_t*)0x7fff001fecdd = 0xf7;
    *(uint8_t*)0x7fff001fecdc = 0xbb;
    *(uint8_t*)0x7fff001fecdb = 0x3f;
    *(uint8_t*)0x7fff001fecda = 0xa0;
    *(uint8_t*)0x7fff001fecd9 = 0x83;
    *(uint64_t*)0x7fff001fecd8 = v10777;

    // 0x18050ac95: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v10796;

    // 0x18050acaa: cmp ecx, r8d
    *(bytes<0>*)<sym> = 0x30;

    // 0x18050acbb: cmp edi, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x18050acd3: movdqu xmmword ptr [rax + r10], xmm0
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint128_t*)0x7fff001fed40 = 0x87dff7bb3fa08388;

    // 0x18050ad14: mov qword ptr [rbp - 0x138], rdx
    *(uint8_t*)0x7fff001fecff = 0x58;
    *(uint8_t*)0x7fff001fecfe = 0xe;
    *(uint8_t*)0x7fff001fecfd = 0x5e;
    *(uint8_t*)0x7fff001fecfc = 0x24;
    *(uint8_t*)0x7fff001fecfb = 0x3e;
    *(uint8_t*)0x7fff001fecfa = 0x9;
    *(uint8_t*)0x7fff001fecf9 = 0x57;
    *(uint64_t*)0x7fff001fecf8 = v10977;

    // 0x18050ad28: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = 0x87;
    *(uint8_t*)0x7fff001fecf6 = 0xe0;
    *(uint8_t*)0x7fff001fecf5 = 0x7;
    *(uint8_t*)0x7fff001fecf4 = 0xbb;
    *(uint8_t*)0x7fff001fecf3 = 0x3f;
    *(uint8_t*)0x7fff001fecf2 = 0x9f;
    *(uint8_t*)0x7fff001fecf1 = 0x8c;
    *(uint64_t*)0x7fff001fecf0 = v10997;

    // 0x18050ad2f: mov qword ptr [rax + r10], rcx
    *(uint64_t*)0x7fff001fed40 = v10997;

    // 0x18050ad48: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x87;
    *(uint8_t*)0x7fff001fedde = 0xe0;
    *(uint8_t*)0x7fff001feddd = 0x87;
    *(uint8_t*)0x7fff001feddc = 0xc3;
    *(uint8_t*)0x7fff001feddb = 0xc0;
    *(uint8_t*)0x7fff001fedda = 0x80;
    *(uint8_t*)0x7fff001fedd9 = 0x73;
    *(uint64_t*)0x7fff001fedd8 = v11039;

    // 0x18050ad5a: mov qword ptr [rbp - 0x10], rbx
    *(uint64_t*)0x7fff001fee20 = v10955;

    // 0x18050ad77: mov dword ptr [rax + r10], ecx
    *(uint32_t*)0x7fff001fed40 = 0x40609c78;

    // 0x18050add6: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fedcf = 0x77;
    *(uint8_t*)0x7fff001fedce = 0xdf;
    *(uint8_t*)0x7fff001fedcd = 0xf8;
    *(uint8_t*)0x7fff001fedcc = 0x35;
    *(uint8_t*)0x7fff001fedcb = 0xc0;
    *(uint8_t*)0x7fff001fedca = 0x82;
    *(uint8_t*)0x7fff001fedc9 = 0x2e;
    *(uint64_t*)0x7fff001fedc8 = v11223;

    // 0x18050aed7: mov qword ptr [rbp - 0x80], rbx
    *(uint64_t*)0x7fff001fedb0 = v11530;

    // 0x18050af1f: cmp r10, rax
    *(bytes<0>*)<sym> = 0xbe634f1fef4a5993;

    // 0x18050af2c: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v11637;

    // 0x18050af86: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v11743;

    // 0x18050afdf: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v11855;

    // 0x18050aff6: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xf5187e0098ec6aa7;

    // 0x18050b000: mov qword ptr [rbp - 0x118], rsi
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v11896;

    // 0x18050b043: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x207335b7d02d3758;

    // 0x18050b04a: mov byte ptr [rbp - 1], r14b
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x18050b094: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xd083fe8c63855717;

    // 0x18050b09c: mov dword ptr [rbp - 0xb4], eax
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint32_t*)0x7fff001fed7c = 0x0;

    // 0x18050b0d4: mov qword ptr [rbp - 0x128], r10
    *(uint8_t*)0x7fff001fed0f = 0x3c;
    *(uint8_t*)0x7fff001fed0e = 0x89;
    *(uint8_t*)0x7fff001fed0d = 0xcf;
    *(uint8_t*)0x7fff001fed0c = 0x70;
    *(uint8_t*)0x7fff001fed0b = 0x2d;
    *(uint8_t*)0x7fff001fed0a = 0x61;
    *(uint8_t*)0x7fff001fed09 = 0x57;
    *(uint64_t*)0x7fff001fed08 = v12150;

    // 0x18050b136: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = 0x15;
    *(uint8_t*)0x7fff001fed16 = 0x7a;
    *(uint8_t*)0x7fff001fed15 = 0x57;
    *(uint8_t*)0x7fff001fed14 = 0x2a;
    *(uint8_t*)0x7fff001fed13 = 0x68;
    *(uint8_t*)0x7fff001fed12 = 0x75;
    *(uint8_t*)0x7fff001fed11 = 0xc6;
    *(uint64_t*)0x7fff001fed10 = v12257;

    // 0x18050b143: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v12279;

    // 0x18050b15e: mov qword ptr [rbp - 0x100], r15
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v11868;

    // 0x18050b16c: mov qword ptr [rbp - 0xf8], r10
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v12297;

    // 0x18050b173: mov qword ptr [rbp - 0x108], r13
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v11760;

    // 0x18050b18d: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v12369;

    // 0x18050b21e: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v12546;

    // 0x18050b238: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x82959f01567eb423;

    // 0x18050b241: mov dword ptr [rbp - 0xb0], eax
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint32_t*)0x7fff001fed80 = 0x0;

    // 0x18050b28c: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x6b09b2af2b7220bd;

    // 0x18050b295: mov dword ptr [rbp - 0xac], eax
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint32_t*)0x7fff001fed84 = 0x0;

    // 0x18050b2d6: mov qword ptr [r15 + rsi], rcx
    *(uint8_t*)0x7fff001fed47 = 0x77;
    *(uint8_t*)0x7fff001fed46 = 0xdf;
    *(uint8_t*)0x7fff001fed45 = 0xf8;
    *(uint8_t*)0x7fff001fed44 = 0x35;
    *(uint8_t*)0x7fff001fed43 = 0xc0;
    *(uint8_t*)0x7fff001fed42 = 0x82;
    *(uint8_t*)0x7fff001fed41 = 0x2e;
    *(uint64_t*)0x7fff001fed40 = v12750;

    // 0x18050b2f0: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x63d2b20a0e9f8b45;

    // 0x18050b2f9: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v12802;

    // 0x18050b33e: mov qword ptr [rbp - 0x80], r15
    *(uint8_t*)0x7fff001fedb7 = 0x9e;
    *(uint8_t*)0x7fff001fedb6 = 0x37;
    *(uint8_t*)0x7fff001fedb5 = 0xf0;
    *(uint8_t*)0x7fff001fedb4 = 0x6d;
    *(uint8_t*)0x7fff001fedb3 = 0xb6;
    *(uint8_t*)0x7fff001fedb2 = 0xc3;
    *(uint8_t*)0x7fff001fedb1 = 0xf5;
    *(uint64_t*)0x7fff001fedb0 = v12890;

    // 0x18050b387: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v12877;

    // 0x18050b395: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0x2f;
    *(uint8_t*)0x7fff001fedae = 0xdd;
    *(uint8_t*)0x7fff001fedad = 0x5d;
    *(uint8_t*)0x7fff001fedac = 0xb9;
    *(uint8_t*)0x7fff001fedab = 0xd;
    *(uint8_t*)0x7fff001fedaa = 0x9;
    *(uint8_t*)0x7fff001feda9 = 0x28;
    *(uint64_t*)0x7fff001feda8 = v13009;

    // 0x18050b3bb: mov qword ptr [r11], rcx
    *(uint8_t*)0x7fff001fee47 = 0x2f;
    *(uint8_t*)0x7fff001fee46 = 0xdd;
    *(uint8_t*)0x7fff001fee45 = 0x5d;
    *(uint8_t*)0x7fff001fee44 = 0xb9;
    *(uint8_t*)0x7fff001fee43 = 0xd;
    *(uint8_t*)0x7fff001fee42 = 0x9;
    *(uint8_t*)0x7fff001fee41 = 0x28;
    *(uint64_t*)0x7fff001fee40 = v13017;

    // 0x18050b3d4: mov qword ptr [r11 + 0x38], rcx
    *(uint8_t*)0x7fff001fee7f = t425;
    *(uint8_t*)0x7fff001fee7e = t426;
    *(uint8_t*)0x7fff001fee7d = t427;
    *(uint8_t*)0x7fff001fee7c = t428;
    *(uint8_t*)0x7fff001fee7b = t429;
    *(uint8_t*)0x7fff001fee7a = t430;
    *(uint8_t*)0x7fff001fee79 = t431;
    *(uint64_t*)0x7fff001fee78 = v13085;

    // 0x18050b436: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v13203;

    // 0x18050b45b: mov qword ptr [r11 + 0x78], r8
    *(uint8_t*)0x7fff001feebf = t432;
    *(uint8_t*)0x7fff001feebe = t433;
    *(uint8_t*)0x7fff001feebd = t434;
    *(uint8_t*)0x7fff001feebc = t435;
    *(uint8_t*)0x7fff001feebb = t436;
    *(uint8_t*)0x7fff001feeba = t437;
    *(uint8_t*)0x7fff001feeb9 = t438;
    *(uint64_t*)0x7fff001feeb8 = v13280;

    // 0x18050b513: mov qword ptr [r14 + 0x80], rdx
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0x0;
    *(uint8_t*)0x7fff001feec4 = 0x0;
    *(uint8_t*)0x7fff001feec3 = 0x0;
    *(uint8_t*)0x7fff001feec2 = 0x0;
    *(uint8_t*)0x7fff001feec1 = 0x0;
    *(uint64_t*)0x7fff001feec0 = v13509;

    // 0x18050b52e: mov qword ptr [r14 + 0xa0], r9
    *(uint8_t*)0x7fff001feee7 = t439;
    *(uint8_t*)0x7fff001feee6 = t440;
    *(uint8_t*)0x7fff001feee5 = t441;
    *(uint8_t*)0x7fff001feee4 = t442;
    *(uint8_t*)0x7fff001feee3 = t443;
    *(uint8_t*)0x7fff001feee2 = t444;
    *(uint8_t*)0x7fff001feee1 = t445;
    *(uint64_t*)0x7fff001feee0 = v13544;

    // 0x18050b59c: mov qword ptr [r14 + 0xb8], rdx
    *(uint8_t*)0x7fff001feeff = t446;
    *(uint8_t*)0x7fff001feefe = t447;
    *(uint8_t*)0x7fff001feefd = t448;
    *(uint8_t*)0x7fff001feefc = t449;
    *(uint8_t*)0x7fff001feefb = t450;
    *(uint8_t*)0x7fff001feefa = t451;
    *(uint8_t*)0x7fff001feef9 = t452;
    *(uint64_t*)0x7fff001feef8 = v13687;

    // 0x18050b5c9: mov qword ptr [r14 + 0xc8], rcx
    *(uint8_t*)0x7fff001fef0f = t453;
    *(uint8_t*)0x7fff001fef0e = t454;
    *(uint8_t*)0x7fff001fef0d = t455;
    *(uint8_t*)0x7fff001fef0c = t456;
    *(uint8_t*)0x7fff001fef0b = t457;
    *(uint8_t*)0x7fff001fef0a = t458;
    *(uint8_t*)0x7fff001fef09 = t459;
    *(uint64_t*)0x7fff001fef08 = v13730;

    // 0x18050b5d4: mov qword ptr [r14 + 0xf8], rax
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x60;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x4;
    *(uint64_t*)0x7fff001fef38 = v13749;

    // 0x18050b5fe: mov qword ptr [r14 + 0x138], r15
    *(uint8_t*)0x7fff001fef7f = t460;
    *(uint8_t*)0x7fff001fef7e = t461;
    *(uint8_t*)0x7fff001fef7d = t462;
    *(uint8_t*)0x7fff001fef7c = t463;
    *(uint8_t*)0x7fff001fef7b = t464;
    *(uint8_t*)0x7fff001fef7a = t465;
    *(uint8_t*)0x7fff001fef79 = t466;
    *(uint64_t*)0x7fff001fef78 = v13766;

    // 0x18050b655: mov qword ptr [rbp - 0xa8], rdx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v13874;

    // 0x18050b69f: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t467;
    *(uint8_t*)0x7fff001fedf6 = t468;
    *(uint8_t*)0x7fff001fedf5 = t469;
    *(uint8_t*)0x7fff001fedf4 = t470;
    *(uint8_t*)0x7fff001fedf3 = t471;
    *(uint8_t*)0x7fff001fedf2 = t472;
    *(uint8_t*)0x7fff001fedf1 = t473;
    *(uint64_t*)0x7fff001fedf0 = v13986;

    // 0x18050b752: mov qword ptr [r13 + 0x148], rdi
    *(uint8_t*)0x7fff001fef8f = t474;
    *(uint8_t*)0x7fff001fef8e = t475;
    *(uint8_t*)0x7fff001fef8d = t476;
    *(uint8_t*)0x7fff001fef8c = t477;
    *(uint8_t*)0x7fff001fef8b = t478;
    *(uint8_t*)0x7fff001fef8a = t479;
    *(uint8_t*)0x7fff001fef89 = t480;
    *(uint64_t*)0x7fff001fef88 = v14005;

    // 0x18050b799: mov qword ptr [r13 + 0x140], rcx
    *(uint8_t*)0x7fff001fef87 = t481;
    *(uint8_t*)0x7fff001fef86 = t482;
    *(uint8_t*)0x7fff001fef85 = t483;
    *(uint8_t*)0x7fff001fef84 = t484;
    *(uint8_t*)0x7fff001fef83 = t485;
    *(uint8_t*)0x7fff001fef82 = t486;
    *(uint8_t*)0x7fff001fef81 = t487;
    *(uint64_t*)0x7fff001fef80 = v14323;

    // 0x18050b7a6: mov qword ptr [r13 + 0x170], r9
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v14151;

    // 0x18050b7bb: mov qword ptr [r13 + 0x188], rax
    *(uint8_t*)0x7fff001fefcf = t488;
    *(uint8_t*)0x7fff001fefce = t489;
    *(uint8_t*)0x7fff001fefcd = t490;
    *(uint8_t*)0x7fff001fefcc = t491;
    *(uint8_t*)0x7fff001fefcb = t492;
    *(uint8_t*)0x7fff001fefca = t493;
    *(uint8_t*)0x7fff001fefc9 = t494;
    *(uint64_t*)0x7fff001fefc8 = v14379;

    // 0x18050b7c2: mov qword ptr [r13 + 0x180], r14
    *(uint8_t*)0x7fff001fefc7 = t495;
    *(uint8_t*)0x7fff001fefc6 = t496;
    *(uint8_t*)0x7fff001fefc5 = t497;
    *(uint8_t*)0x7fff001fefc4 = t498;
    *(uint8_t*)0x7fff001fefc3 = t499;
    *(uint8_t*)0x7fff001fefc2 = t500;
    *(uint8_t*)0x7fff001fefc1 = t501;
    *(uint64_t*)0x7fff001fefc0 = v14371;

    // 0x18050b838: mov qword ptr [r13 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v14513;

    // 0x18050b853: mov qword ptr [r13 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v14542;

    // 0x1803eb6e7: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3e;
    *(uint8_t*)0x7fff001fee39 = 0xb6;
    *(uint64_t*)0x7fff001fee38 = 0x1803eb6ec;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    *(bytes<0>*)<sym> = t502;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    *(bytes<0>*)<sym> = t503;

    // 0x1803eb6f4: call 0x180185a90
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3e;
    *(uint8_t*)0x7fff001feff9 = 0xb6;
    *(uint64_t*)0x7fff001feff8 = 0x1803eb6f9;

    // 0x180185a90: push r15
    *(uint8_t*)0x7fff001feff7 = t504;
    *(uint8_t*)0x7fff001feff6 = t505;
    *(uint8_t*)0x7fff001feff5 = t506;
    *(uint8_t*)0x7fff001feff4 = t507;
    *(uint8_t*)0x7fff001feff3 = t508;
    *(uint8_t*)0x7fff001feff2 = t509;
    *(uint8_t*)0x7fff001feff1 = t510;
    *(uint64_t*)0x7fff001feff0 = v14821;

    // 0x180185a92: push r14
    *(uint8_t*)0x7fff001fefef = t511;
    *(uint8_t*)0x7fff001fefee = t512;
    *(uint8_t*)0x7fff001fefed = t513;
    *(uint8_t*)0x7fff001fefec = t514;
    *(uint8_t*)0x7fff001fefeb = t515;
    *(uint8_t*)0x7fff001fefea = t516;
    *(uint8_t*)0x7fff001fefe9 = t517;
    *(uint64_t*)0x7fff001fefe8 = v14825;

    // 0x180185a94: push r12
    *(uint8_t*)0x7fff001fefe7 = 0x0;
    *(uint8_t*)0x7fff001fefe6 = 0x0;
    *(uint8_t*)0x7fff001fefe5 = 0x60;
    *(uint8_t*)0x7fff001fefe4 = 0x0;
    *(uint8_t*)0x7fff001fefe3 = 0x0;
    *(uint8_t*)0x7fff001fefe2 = 0x0;
    *(uint8_t*)0x7fff001fefe1 = 0x4;
    *(uint64_t*)0x7fff001fefe0 = v14835;

    // 0x180185a96: push rsi
    *(uint8_t*)0x7fff001fefdf = t518;
    *(uint8_t*)0x7fff001fefde = t519;
    *(uint8_t*)0x7fff001fefdd = t520;
    *(uint8_t*)0x7fff001fefdc = t521;
    *(uint8_t*)0x7fff001fefdb = t522;
    *(uint8_t*)0x7fff001fefda = t523;
    *(uint8_t*)0x7fff001fefd9 = t524;
    *(uint64_t*)0x7fff001fefd8 = v14841;

    // 0x180185a97: push rdi
    *(uint8_t*)0x7fff001fefd7 = t525;
    *(uint8_t*)0x7fff001fefd6 = t526;
    *(uint8_t*)0x7fff001fefd5 = t527;
    *(uint8_t*)0x7fff001fefd4 = t528;
    *(uint8_t*)0x7fff001fefd3 = t529;
    *(uint8_t*)0x7fff001fefd2 = t530;
    *(uint8_t*)0x7fff001fefd1 = t531;
    *(uint64_t*)0x7fff001fefd0 = v14799;

    // 0x180185a98: push rbx
    *(uint8_t*)0x7fff001fefcf = t532;
    *(uint8_t*)0x7fff001fefce = t533;
    *(uint8_t*)0x7fff001fefcd = t534;
    *(uint8_t*)0x7fff001fefcc = t535;
    *(uint8_t*)0x7fff001fefcb = t536;
    *(uint8_t*)0x7fff001fefca = t537;
    *(uint8_t*)0x7fff001fefc9 = t538;
    *(uint64_t*)0x7fff001fefc8 = v14833;

    // 0x180185b75: call r9
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x1;
    *(uint8_t*)0x7fff001fef9b = 0x80;
    *(uint8_t*)0x7fff001fef9a = 0x18;
    *(uint8_t*)0x7fff001fef99 = 0x5b;
    *(uint64_t*)0x7fff001fef98 = 0x180185b78;
```
