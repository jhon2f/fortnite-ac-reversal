# Devirtualized pseudocode — chain bdll_18039a1eb

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x18039a1eb` |
| seed | `0xac66d66e3dffda9b` |
| insns_emulated | `5113` |
| expected_insns | `7057` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xae0cea6c12c987d1` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 2542 |
| raw mem_writes | 6831 |
| stmts after lifting | 4797 |
| constant-only writes before fold | 3179 |
| constant-only writes after fold  | 3179 |
| byte-stores coalesced | 237 |
| stmts killed by DCE | 2378 |
| CSE duplicate RHS avoided | 51 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.76 |

## Final register state (meta.final_regs)

```
   rax = 0xae0cea6c12c975a1
   rcx = 0x8dfb0b41af9b2578
   rdx = 0xc17352012139089e
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0xae0cea6c12c987d3
```

## CSE common sub-expressions

```
    t1 = (v3118 + v2805)
    t2 = -(v3125)
    t3 = (v3143 + v3135)
    t4 = (v4560 - v2909)
    t5 = (v4546 + v2909)
    t6 = (v4853 - v4861)
    t7 = (v4863 - v4556)
    t8 = (v7697 * v7699)
    t9 = (v7718 * v7716)
   t10 = (v7722 + v7701)
   t11 = (v7720 * v7695)
   t12 = (v7738 * v7699)
   t13 = (v7699 * v7716)
   t14 = (v7740 + v5739)
   t15 = (v7748 + v7734)
   t16 = (v7744 + v7734)
   t17 = (v7840 * v7842)
   t18 = (v7844 - v7848)
   t19 = (v7842 - v7848)
   t20 = (v7910 + v7914)
   t21 = (v7932 - v7939)
   t22 = (v7949 + v7941)
   t23 = concat(extract<63:8>(v7670), 0x1)
   t24 = concat(extract<63:8>(v7939), 0x0)
   t25 = (v8428 * v8430)
   t26 = (v8432 - v8436)
   t27 = (v8430 - v8436)
   t28 = (v8436 + v8446)
   t29 = (v8450 - v8446)
   t30 = (v12774 ^ v12770)
   t31 = (v12776 * v12770)
   t32 = (v12787 >> 0xe)
   t33 = (v12810 >> 0x20)
   t34 = zext<?>(v12819)
   t35 = (v12812 >> (zext<64>(extract<7:0>(v12793)) & 0x3f))
   t36 = (v12831 ^ v12829)
   t37 = (v12833 * v12829)
   t38 = (v12844 >> 0xe)
   t39 = (v12869 >> 0x20)
   t40 = zext<?>(v12878)
   t41 = (v12871 >> (zext<64>(extract<7:0>(v12850)) & 0x3f))
   t42 = (v12822 ^ v12783)
   t43 = (v12888 * v12770)
   t44 = (v12881 ^ v12840)
   t45 = (v12899 * v12829)
   t46 = (v12906 ^ v12895)
   t47 = concat(0x0, ((v12968 == 1) ? 0x1 : 0x0))
   t48 = (v12974 ^ v12972)
   t49 = (v12976 * v12972)
   t50 = (v12987 >> 0xe)
   t51 = (v12998 >> 0x20)
   t52 = zext<?>(v13007)
   t53 = (v13000 >> (zext<64>(extract<7:0>(v12991)) & 0x3f))
   t54 = (v13010 ^ v12983)
   t55 = (v13017 * v12972)
   t56 = (v13024 ^ v12895)
   t57 = concat(0x0, ((v13050 == 1) ? 0x1 : 0x0))
   t58 = (v13056 ^ v13054)
   t59 = (v13058 * v13054)
   t60 = (v13069 >> 0xe)
   t61 = (v13080 >> 0x20)
   t62 = zext<?>(v13089)
   t63 = (v13082 >> (zext<64>(extract<7:0>(v13073)) & 0x3f))
   t64 = (v13092 ^ v13065)
   t65 = (v13099 * v13054)
   t66 = zext<?>(v13110)
   t67 = concat(extract<63:8>(v13111), (((v12968 == 1) ? 0x1 : 0x0) & ((v13050 == 1) ? 0x1 : 0x0)))
   t68 = concat(extract<63:8>(v13111), 0x0)
   t69 = (v13106 ^ v12895)
   t70 = concat(0x0, ((v13149 == 1) ? 0x1 : 0x0))
   t71 = (v13161 ^ v13159)
   t72 = (v13163 * v13159)
   t73 = (v13174 >> 0xe)
   t74 = (v13200 >> 0x20)
   t75 = zext<?>(v13209)
   t76 = (v13202 >> (zext<64>(extract<7:0>(v13178)) & 0x3f))
   t77 = (v13212 ^ v13170)
   t78 = (v13219 * v13159)
   t79 = (v13226 ^ v12895)
   t80 = (v13248 - v12861)
   t81 = (v13310 + v13284)
   t82 = zext<?>(v13593)
   t83 = (v14063 * v14065)
   t84 = (v14085 - v14081)
   t85 = (v14071 - v14081)
   t86 = (v14245 ^ v14319)
   t87 = (v14343 - v14321)
   t88 = (v14387 + v14380)
   t89 = (v14409 - v14321)
   t90 = (v14411 - v14405)
   t91 = (v14431 + v14321)
   t92 = (v14546 & v14319)
   t93 = (v14550 * 0x2)
   t94 = (v14538 + v14319)
   t95 = (v14561 - v14559)
   t96 = (v14548 >> 0x22)
   t97 = zext<?>(v14591)
   t98 = (v14319 & v14330)
   t99 = (v14563 & v14330)
  t100 = (v14573 >> 0x23)
  t101 = zext<?>(v14649)
  t102 = (v14565 & v14330)
  t103 = zext<?>(v14673)
  t104 = (v14674 << 0x23)
  t105 = (v14697 + v14690)
  t106 = (v14717 * v14719)
  t107 = (v14725 - v14713)
  t108 = (v14741 - v14713)
  t109 = (v14973 * v14975)
  t110 = (v14975 + v14981)
  t111 = (v14977 + v14981)
  t112 = (v14991 - v14999)
  t113 = (v14983 - v14999)
  t114 = (v14999 + v9280)
  t115 = (v15538 * v15540)
  t116 = (v15575 * v15559)
  t117 = (v16021 + v13230)
  t118 = (v16410 * v16408)
  t119 = (v16416 >> 0x20)
  t120 = (v16425 >> 0x3c)
  t121 = (v16418 >> (zext<64>(extract<7:0>(v16427)) & 0x3f))
  t122 = (v16434 ^ v16412)
  t123 = (v16441 * v16408)
  t124 = (v16448 ^ v16250)
  t125 = (v16476 * v16452)
  t126 = (v16482 ^ v16250)
  t127 = (v16484 ^ v16478)
  t128 = (v16498 * v16452)
  t129 = (v16504 ^ v16500)
  t130 = (v16452 * v16406)
  t131 = (v16543 - v16539)
  t132 = extract<63:56>(v2059)
  t133 = extract<55:48>(v2059)
  t134 = extract<47:40>(v2059)
  t135 = extract<39:32>(v2059)
  t136 = extract<31:24>(v2059)
  t137 = extract<23:16>(v2059)
  t138 = extract<15:8>(v2059)
  t139 = extract<63:56>(v2050)
  t140 = extract<55:48>(v2050)
  t141 = extract<47:40>(v2050)
  t142 = extract<39:32>(v2050)
  t143 = extract<31:24>(v2050)
  t144 = extract<23:16>(v2050)
  t145 = extract<15:8>(v2050)
  t146 = extract<63:56>(v2056)
  t147 = extract<55:48>(v2056)
  t148 = extract<47:40>(v2056)
  t149 = extract<39:32>(v2056)
  t150 = extract<31:24>(v2056)
  t151 = extract<23:16>(v2056)
  t152 = extract<15:8>(v2056)
  t153 = extract<63:56>(v2048)
  t154 = extract<55:48>(v2048)
  t155 = extract<47:40>(v2048)
  t156 = extract<39:32>(v2048)
  t157 = extract<31:24>(v2048)
  t158 = extract<23:16>(v2048)
  t159 = extract<15:8>(v2048)
  t160 = extract<63:56>(v2049)
  t161 = extract<55:48>(v2049)
  t162 = extract<47:40>(v2049)
  t163 = extract<39:32>(v2049)
  t164 = extract<31:24>(v2049)
  t165 = extract<23:16>(v2049)
  t166 = extract<15:8>(v2049)
  t167 = extract<63:56>(v2055)
  t168 = extract<55:48>(v2055)
  t169 = extract<47:40>(v2055)
  t170 = extract<39:32>(v2055)
  t171 = extract<31:24>(v2055)
  t172 = extract<23:16>(v2055)
  t173 = extract<15:8>(v2055)
  t174 = extract<63:56>(v2054)
  t175 = extract<55:48>(v2054)
  t176 = extract<47:40>(v2054)
  t177 = extract<39:32>(v2054)
  t178 = extract<31:24>(v2054)
  t179 = extract<23:16>(v2054)
  t180 = extract<15:8>(v2054)
  t181 = extract<63:56>(v2051)
  t182 = extract<55:48>(v2051)
  t183 = extract<47:40>(v2051)
  t184 = extract<39:32>(v2051)
  t185 = extract<31:24>(v2051)
  t186 = extract<23:16>(v2051)
  t187 = extract<15:8>(v2051)
  t188 = extract<63:56>(v2247)
  t189 = extract<55:48>(v2247)
  t190 = extract<47:40>(v2247)
  t191 = extract<39:32>(v2247)
  t192 = extract<31:24>(v2247)
  t193 = extract<23:16>(v2247)
  t194 = extract<15:8>(v2247)
  t195 = extract<63:56>(v2058)
  t196 = extract<55:48>(v2058)
  t197 = extract<47:40>(v2058)
  t198 = extract<39:32>(v2058)
  t199 = extract<31:24>(v2058)
  t200 = extract<23:16>(v2058)
  t201 = extract<15:8>(v2058)
  t202 = extract<63:56>(v2053)
  t203 = extract<55:48>(v2053)
  t204 = extract<47:40>(v2053)
  t205 = extract<39:32>(v2053)
  t206 = extract<31:24>(v2053)
  t207 = extract<23:16>(v2053)
  t208 = extract<15:8>(v2053)
  t209 = extract<63:56>(v2057)
  t210 = extract<55:48>(v2057)
  t211 = extract<47:40>(v2057)
  t212 = extract<39:32>(v2057)
  t213 = extract<31:24>(v2057)
  t214 = extract<23:16>(v2057)
  t215 = extract<15:8>(v2057)
  t216 = extract<63:56>(v2805)
  t217 = extract<55:48>(v2805)
  t218 = extract<47:40>(v2805)
  t219 = extract<39:32>(v2805)
  t220 = extract<31:24>(v2805)
  t221 = extract<23:16>(v2805)
  t222 = extract<15:8>(v2805)
  t223 = extract<63:56>(v2909)
  t224 = extract<55:48>(v2909)
  t225 = extract<47:40>(v2909)
  t226 = extract<39:32>(v2909)
  t227 = extract<31:24>(v2909)
  t228 = extract<23:16>(v2909)
  t229 = extract<15:8>(v2909)
  t230 = extract<63:56>(v2964)
  t231 = extract<55:48>(v2964)
  t232 = extract<47:40>(v2964)
  t233 = extract<39:32>(v2964)
  t234 = extract<31:24>(v2964)
  t235 = extract<23:16>(v2964)
  t236 = extract<15:8>(v2964)
  t237 = extract<63:56>(v2977)
  t238 = extract<55:48>(v2977)
  t239 = extract<47:40>(v2977)
  t240 = extract<39:32>(v2977)
  t241 = extract<31:24>(v2977)
  t242 = extract<23:16>(v2977)
  t243 = extract<15:8>(v2977)
  t244 = extract<63:56>(v2990)
  t245 = extract<55:48>(v2990)
  t246 = extract<47:40>(v2990)
  t247 = extract<39:32>(v2990)
  t248 = extract<31:24>(v2990)
  t249 = extract<23:16>(v2990)
  t250 = extract<15:8>(v2990)
  t251 = extract<63:56>(v3003)
  t252 = extract<55:48>(v3003)
  t253 = extract<47:40>(v3003)
  t254 = extract<39:32>(v3003)
  t255 = extract<31:24>(v3003)
  t256 = extract<23:16>(v3003)
  t257 = extract<15:8>(v3003)
  t258 = extract<63:56>(v3068)
  t259 = extract<55:48>(v3068)
  t260 = extract<47:40>(v3068)
  t261 = extract<39:32>(v3068)
  t262 = extract<31:24>(v3068)
  t263 = extract<23:16>(v3068)
  t264 = extract<15:8>(v3068)
  t265 = extract<31:24>(v3613)
  t266 = extract<23:16>(v3613)
  t267 = extract<15:8>(v3613)
  t268 = extract<31:0>(v3613)
  t269 = extract<63:56>(v3693)
  t270 = extract<55:48>(v3693)
  t271 = extract<47:40>(v3693)
  t272 = extract<39:32>(v3693)
  t273 = extract<31:24>(v3693)
  t274 = extract<23:16>(v3693)
  t275 = extract<15:8>(v3693)
  t276 = extract<63:56>(v7650)
  t277 = extract<55:48>(v7650)
  t278 = extract<47:40>(v7650)
  t279 = extract<39:32>(v7650)
  t280 = extract<31:24>(v7650)
  t281 = extract<23:16>(v7650)
  t282 = extract<15:8>(v7650)
  t283 = extract<63:56>(v7670)
  t284 = extract<55:48>(v7670)
  t285 = extract<47:40>(v7670)
  t286 = extract<39:32>(v7670)
  t287 = extract<31:24>(v7670)
  t288 = extract<23:16>(v7670)
  t289 = extract<15:8>(v7670)
  t290 = extract<63:56>(v7832)
  t291 = extract<55:48>(v7832)
  t292 = extract<47:40>(v7832)
  t293 = extract<39:32>(v7832)
  t294 = extract<31:24>(v7832)
  t295 = extract<23:16>(v7832)
  t296 = extract<15:8>(v7832)
  t297 = extract<63:56>(v7922)
  t298 = extract<55:48>(v7922)
  t299 = extract<47:40>(v7922)
  t300 = extract<39:32>(v7922)
  t301 = extract<31:24>(v7922)
  t302 = extract<23:16>(v7922)
  t303 = extract<15:8>(v7922)
  t304 = extract<63:56>(v8067)
  t305 = extract<55:48>(v8067)
  t306 = extract<47:40>(v8067)
  t307 = extract<39:32>(v8067)
  t308 = extract<31:24>(v8067)
  t309 = extract<23:16>(v8067)
  t310 = extract<15:8>(v8067)
  t311 = extract<63:56>(v8478)
  t312 = extract<55:48>(v8478)
  t313 = extract<47:40>(v8478)
  t314 = extract<39:32>(v8478)
  t315 = extract<31:24>(v8478)
  t316 = extract<23:16>(v8478)
  t317 = extract<15:8>(v8478)
  t318 = extract<63:56>(v9107)
  t319 = extract<55:48>(v9107)
  t320 = extract<47:40>(v9107)
  t321 = extract<39:32>(v9107)
  t322 = extract<31:24>(v9107)
  t323 = extract<23:16>(v9107)
  t324 = extract<15:8>(v9107)
  t325 = extract<63:56>(v9442)
  t326 = extract<55:48>(v9442)
  t327 = extract<47:40>(v9442)
  t328 = extract<39:32>(v9442)
  t329 = extract<31:24>(v9442)
  t330 = extract<23:16>(v9442)
  t331 = extract<15:8>(v9442)
  t332 = extract<63:56>(v9481)
  t333 = extract<55:48>(v9481)
  t334 = extract<47:40>(v9481)
  t335 = extract<39:32>(v9481)
  t336 = extract<31:24>(v9481)
  t337 = extract<23:16>(v9481)
  t338 = extract<15:8>(v9481)
  t339 = extract<63:56>(v9507)
  t340 = extract<55:48>(v9507)
  t341 = extract<47:40>(v9507)
  t342 = extract<39:32>(v9507)
  t343 = extract<31:24>(v9507)
  t344 = extract<23:16>(v9507)
  t345 = extract<15:8>(v9507)
  t346 = extract<63:56>(v9520)
  t347 = extract<55:48>(v9520)
  t348 = extract<47:40>(v9520)
  t349 = extract<39:32>(v9520)
  t350 = extract<31:24>(v9520)
  t351 = extract<23:16>(v9520)
  t352 = extract<15:8>(v9520)
  t353 = extract<63:56>(v9533)
  t354 = extract<55:48>(v9533)
  t355 = extract<47:40>(v9533)
  t356 = extract<39:32>(v9533)
  t357 = extract<31:24>(v9533)
  t358 = extract<23:16>(v9533)
  t359 = extract<15:8>(v9533)
  t360 = extract<63:56>(v9546)
  t361 = extract<55:48>(v9546)
  t362 = extract<47:40>(v9546)
  t363 = extract<39:32>(v9546)
  t364 = extract<31:24>(v9546)
  t365 = extract<23:16>(v9546)
  t366 = extract<15:8>(v9546)
  t367 = extract<63:56>(v9559)
  t368 = extract<55:48>(v9559)
  t369 = extract<47:40>(v9559)
  t370 = extract<39:32>(v9559)
  t371 = extract<31:24>(v9559)
  t372 = extract<23:16>(v9559)
  t373 = extract<15:8>(v9559)
  t374 = extract<63:56>(v9600)
  t375 = extract<55:48>(v9600)
  t376 = extract<47:40>(v9600)
  t377 = extract<39:32>(v9600)
  t378 = extract<31:24>(v9600)
  t379 = extract<23:16>(v9600)
  t380 = extract<15:8>(v9600)
  t381 = extract<31:0>(v12793)
  t382 = extract<31:0>(v12850)
  t383 = (v12946 - v12953)
  t384 = extract<31:0>(v12991)
  t385 = (v13028 - v13035)
  t386 = extract<31:0>(v13073)
  t387 = extract<31:0>(v12970)
  t388 = (v13127 - v13134)
  t389 = extract<31:0>(v13178)
  t390 = extract<63:56>(v13230)
  t391 = extract<55:48>(v13230)
  t392 = extract<47:40>(v13230)
  t393 = extract<39:32>(v13230)
  t394 = extract<31:24>(v13230)
  t395 = extract<23:16>(v13230)
  t396 = extract<15:8>(v13230)
  t397 = (extract<31:0>(v13052) & extract<31:0>(v12970))
  t398 = extract<63:56>(v14171)
  t399 = extract<55:48>(v14171)
  t400 = extract<47:40>(v14171)
  t401 = extract<39:32>(v14171)
  t402 = extract<31:24>(v14171)
  t403 = extract<23:16>(v14171)
  t404 = extract<15:8>(v14171)
  t405 = extract<63:56>(v14439)
  t406 = extract<55:48>(v14439)
  t407 = extract<47:40>(v14439)
  t408 = extract<39:32>(v14439)
  t409 = extract<31:24>(v14439)
  t410 = extract<23:16>(v14439)
  t411 = extract<15:8>(v14439)
  t412 = (extract<31:0>(v14575) & 0xc0eee0b)
  t413 = (v14620 - v14613)
  t414 = ((0x6077705 + extract<31:0>(v14627)) + zext<?>(v14643))
  t415 = (v14620 - v14658)
  t416 = (v14649 - (v14591 + zext<?>(v14667)))
  t417 = extract<63:56>(v14823)
  t418 = extract<55:48>(v14823)
  t419 = extract<47:40>(v14823)
  t420 = extract<39:32>(v14823)
  t421 = extract<31:24>(v14823)
  t422 = extract<23:16>(v14823)
  t423 = extract<15:8>(v14823)
  t424 = extract<63:56>(v15053)
  t425 = extract<55:48>(v15053)
  t426 = extract<47:40>(v15053)
  t427 = extract<39:32>(v15053)
  t428 = extract<31:24>(v15053)
  t429 = extract<23:16>(v15053)
  t430 = extract<15:8>(v15053)
  t431 = extract<63:56>(v15597)
  t432 = extract<55:48>(v15597)
  t433 = extract<47:40>(v15597)
  t434 = extract<39:32>(v15597)
  t435 = extract<31:24>(v15597)
  t436 = extract<23:16>(v15597)
  t437 = extract<15:8>(v15597)
  t438 = extract<63:56>(v16029)
  t439 = extract<55:48>(v16029)
  t440 = extract<47:40>(v16029)
  t441 = extract<39:32>(v16029)
  t442 = extract<31:24>(v16029)
  t443 = extract<23:16>(v16029)
  t444 = extract<15:8>(v16029)
  t445 = extract<63:56>(v16256)
  t446 = extract<55:48>(v16256)
  t447 = extract<47:40>(v16256)
  t448 = extract<39:32>(v16256)
  t449 = extract<31:24>(v16256)
  t450 = extract<23:16>(v16256)
  t451 = extract<15:8>(v16256)
  t452 = extract<63:56>(v16260)
  t453 = extract<55:48>(v16260)
  t454 = extract<47:40>(v16260)
  t455 = extract<39:32>(v16260)
  t456 = extract<31:24>(v16260)
  t457 = extract<23:16>(v16260)
  t458 = extract<15:8>(v16260)
  t459 = extract<63:56>(v16280)
  t460 = extract<55:48>(v16280)
  t461 = extract<47:40>(v16280)
  t462 = extract<39:32>(v16280)
  t463 = extract<31:24>(v16280)
  t464 = extract<23:16>(v16280)
  t465 = extract<15:8>(v16280)
  t466 = extract<63:56>(v16276)
  t467 = extract<55:48>(v16276)
  t468 = extract<47:40>(v16276)
  t469 = extract<39:32>(v16276)
  t470 = extract<31:24>(v16276)
  t471 = extract<23:16>(v16276)
  t472 = extract<15:8>(v16276)
  t473 = extract<63:56>(v16268)
  t474 = extract<55:48>(v16268)
  t475 = extract<47:40>(v16268)
  t476 = extract<39:32>(v16268)
  t477 = extract<31:24>(v16268)
  t478 = extract<23:16>(v16268)
  t479 = extract<15:8>(v16268)
  t480 = extract<7:0>(v16545)
  t481 = (0x2 * extract<7:0>(v16545))
  t482 = (0x3 * extract<7:0>(v16545))
  t483 = (0x4 * extract<7:0>(v16545))
  t484 = (0x5 * extract<7:0>(v16545))
  t485 = (0x6 * extract<7:0>(v16545))
  t486 = (0x7 * extract<7:0>(v16545))
  t487 = (0x8 * extract<7:0>(v16545))
  t488 = (0x9 * extract<7:0>(v16545))
  t489 = (0xa * extract<7:0>(v16545))
  t490 = (0xb * extract<7:0>(v16545))
  t491 = (0xc * extract<7:0>(v16545))
  t492 = (0xd * extract<7:0>(v16545))
  t493 = (0xe * extract<7:0>(v16545))
  t494 = (0xf * extract<7:0>(v16545))
  t495 = (0x10 * extract<7:0>(v16545))
  t496 = (0x11 * extract<7:0>(v16545))
  t497 = (0x12 * extract<7:0>(v16545))
  t498 = (0x13 * extract<7:0>(v16545))
  t499 = (0x14 * extract<7:0>(v16545))
  t500 = (0x15 * extract<7:0>(v16545))
  t501 = (0x16 * extract<7:0>(v16545))
  t502 = (0x17 * extract<7:0>(v16545))
  t503 = (0x18 * extract<7:0>(v16545))
  t504 = (0x19 * extract<7:0>(v16545))
  t505 = (0x1a * extract<7:0>(v16545))
  t506 = (0x1b * extract<7:0>(v16545))
  t507 = (0x1c * extract<7:0>(v16545))
  t508 = (0x1d * extract<7:0>(v16545))
  t509 = (0x1e * extract<7:0>(v16545))
  t510 = (0x1f * extract<7:0>(v16545))
  t511 = (0x20 * extract<7:0>(v16545))
  t512 = (0x21 * extract<7:0>(v16545))
  t513 = (0x22 * extract<7:0>(v16545))
  t514 = (0x23 * extract<7:0>(v16545))
  t515 = (0x24 * extract<7:0>(v16545))
  t516 = (0x25 * extract<7:0>(v16545))
  t517 = (0x26 * extract<7:0>(v16545))
  t518 = (0x27 * extract<7:0>(v16545))
  t519 = (0x28 * extract<7:0>(v16545))
  t520 = (0x29 * extract<7:0>(v16545))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x180ccd0a7: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x18107b10a: mov rbp, rsp
    rbp = v2770;

    // 0x18107b114: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x18107b11f: mov rdi, qword ptr [r12 + 8]
    rdi = v2059;

    // 0x18107b12b: mov rax, qword ptr [r12 + 0x50]
    rax = v2234;

    // 0x18107b137: mov rsi, qword ptr [r12 + 0x198]
    rsi = v2731;

    // 0x18107b16f: mov r10, rdx
    r10 = v2873;

    // 0x18107b172: mov r14, qword ptr [r12 + 0xc0]
    r14 = v2398;

    // 0x18107b184: mov rcx, r8
    rcx = v2881;

    // 0x18107b197: mov rcx, qword ptr [r12 + 0x78]
    rcx = v2048;

    // 0x18107b1af: add rax, rdx
    rax = v2937;

    // 0x18107b1b2: mov rcx, qword ptr [r12 + 0x80]
    rcx = v2049;

    // 0x18107b1c1: mov rcx, qword ptr [r12 + 0xa0]
    rcx = v2055;

    // 0x18107b1cd: mov rcx, qword ptr [r12 + 0xb8]
    rcx = v2054;

    // 0x18107b1dc: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2247;

    // 0x18107b218: mov rdx, qword ptr [r12 + 0x170]
    rdx = v2411;

    // 0x18107b227: mov rcx, qword ptr [r12 + 0x178]
    rcx = v2057;

    // 0x18107b26e: add rax, rdi
    rax = t1;

    // 0x18107b271: mov rcx, rdx
    rcx = v3055;

    // 0x18107b274: sub rcx, rax
    rcx = t2;

    // 0x18107b281: add rdx, rcx
    rdx = t3;

    // 0x18107b288: add rdx, rax
    rdx = v3125;

    // 0x18107b2a3: mov r10, rcx
    r10 = v3167;

    // 0x18107b2a6: mov r13, rcx
    r13 = v3167;

    // 0x18107b2a9: xor r10, rax
    r10 = v3169;

    // 0x18107b2bb: mov rdx, r10
    rdx = v3182;

    // 0x18107b2c4: mov rdi, r10
    rdi = v3182;

    // 0x18107b2da: mov rbx, r13
    rbx = v3173;

    // 0x18107b2dd: xor rbx, r11
    rbx = v3232;

    // 0x18107b2e4: mov rdx, rbx
    rdx = v3243;

    // 0x18107b2f4: mov r12, rbx
    r12 = v3243;

    // 0x18107b325: mov r11, rax
    r11 = v3320;

    // 0x18107b353: mov rbx, r13
    rbx = v3173;

    // 0x18107b356: mov r12, r13
    r12 = v3173;

    // 0x18107b359: xor r12, rax
    r12 = v3360;

    // 0x18107b360: mov rdx, r12
    rdx = v3373;

    // 0x18107b36d: mov r13, r12
    r13 = v3373;

    // 0x18107b39a: or rcx, r15
    rcx = v3349;

    // 0x18107b3aa: mov r12, rbx
    r12 = v3362;

    // 0x18107b3ad: xor r12, r15
    r12 = v3468;

    // 0x18107b3b4: mov rdx, r12
    rdx = v3479;

    // 0x18107b3bd: mov r13, r12
    r13 = v3479;

    // 0x18107b3f2: imul rax, rcx
    rax = v3555;

    // 0x18107b3f6: mov r15, rcx
    r15 = v3548;

    // 0x18107b3ff: mov r9, qword ptr [rbp - 0x10]
    r9 = v2877;

    // 0x18107b409: mov rdi, qword ptr [rbp - 0x38]
    rdi = v2875;

    // 0x18107b411: add r10, r14
    r10 = v3589;

    // 0x18107b41e: mov rcx, qword ptr [rbp - 0x90]
    rcx = v3068;

    // 0x18107b447: imul rdx, r15
    rdx = v3641;

    // 0x18107b45b: add rax, rcx
    rax = v3671;

    // 0x18107b468: mov rdx, qword ptr [rbp - 0x18]
    rdx = v2977;

    // 0x18107b48e: imul rdx, r15
    rdx = v3725;

    // 0x18107b4a2: add rax, rcx
    rax = v3755;

    // 0x18107b4eb: imul rdx, r15
    rdx = v3826;

    // 0x18107b4ff: add rax, rcx
    rax = v3856;

    // 0x18107b548: imul rdx, r15
    rdx = v3927;

    // 0x18107b55c: add rax, rcx
    rax = v3957;

    // 0x18107b5a5: imul rdx, r15
    rdx = v4028;

    // 0x18107b5b2: mov r10, r9
    r10 = v3579;

    // 0x18107b5bc: add rax, rcx
    rax = v4060;

    // 0x18107b605: mov r13, r11
    r13 = v3328;

    // 0x18107b60f: imul rdx, r15
    rdx = v4131;

    // 0x18107b613: mov r9, r15
    r9 = v3561;

    // 0x18107b627: add rax, rcx
    rax = v4187;

    // 0x18107b637: mov r11, rsi
    r11 = v2831;

    // 0x18107b65f: mov rcx, rbx
    rcx = v3362;

    // 0x18107b674: mov r8, rcx
    r8 = v4289;

    // 0x18107b67b: or rax, r8
    rax = v4245;

    // 0x18107b67e: mov r8, rbx
    r8 = v3362;

    // 0x18107b6b3: add rax, r10
    rax = v4371;

    // 0x18107b6c8: mov r8, rcx
    r8 = v4391;

    // 0x18107b6cb: mov rdx, rcx
    rdx = v4391;

    // 0x18107b6ce: xor r8, rax
    r8 = v4393;

    // 0x18107b6e2: mov rsi, r8
    rsi = v4406;

    // 0x18107b6ea: mov r10, r8
    r10 = v4406;

    // 0x18107b700: mov r15, rdx
    r15 = v4397;

    // 0x18107b703: mov r12, rdx
    r12 = v4397;

    // 0x18107b706: xor r15, r14
    r15 = v4467;

    // 0x18107b70d: mov rsi, r15
    rsi = v4480;

    // 0x18107b715: xor r10, r8
    r10 = v4406;

    // 0x18107b71c: mov rax, r15
    rax = v4480;

    // 0x18107b74d: imul r11, r9
    r11 = v4554;

    // 0x18107b758: sub r13, qword ptr [rbp - 0x30]
    r13 = t4;

    // 0x18107b782: mov rsi, r12
    rsi = v4471;

    // 0x18107b785: mov r10, r12
    r10 = v4471;

    // 0x18107b78f: xor rsi, rdi
    rsi = v4606;

    // 0x18107b796: mov r12, rsi
    r12 = v4630;

    // 0x18107b7a1: mov r15, rsi
    r15 = v4630;

    // 0x18107b7ae: xor r15, rsi
    r15 = v4630;

    // 0x18107b7b8: mov rdi, rax
    rdi = v4531;

    // 0x18107b7e5: xor r10, r9
    r10 = v4729;

    // 0x18107b7ec: mov rsi, r10
    rsi = v4738;

    // 0x18107b7fb: mov rax, r10
    rax = v4738;

    // 0x18107b807: xor rax, r10
    rax = v4738;

    // 0x18107b83d: mov r10, rcx
    r10 = v4840;

    // 0x18107b840: add r14, qword ptr [rbp - 0x30]
    r14 = t5;

    // 0x18107b844: mov rbx, qword ptr [rbp - 0x10]
    rbx = v2877;

    // 0x18107b848: sub r14, rbx
    r14 = t6;

    // 0x18107b84b: sub r14, r11
    r14 = t7;

    // 0x18107b84e: add r14, r13
    r14 = v4871;

    // 0x18107b857: mov r12, qword ptr [rbp - 0x38]
    r12 = v2875;

    // 0x18107b85f: add r8, r14
    r8 = v4895;

    // 0x18107b86c: mov r11, qword ptr [rbp - 0x68]
    r11 = v2831;

    // 0x18107b873: mov rcx, qword ptr [rbp - 0x98]
    rcx = v3055;

    // 0x18107b89b: add rcx, rdx
    rcx = v4950;

    // 0x18107b8b9: mov rsi, qword ptr [rbp - 0x28]
    rsi = v3328;

    // 0x18107b8bd: mov rdx, rsi
    rdx = v4992;

    // 0x18107b8e0: mov rdi, rsi
    rdi = v5023;

    // 0x18107b8f0: mov rdi, qword ptr [rbp - 0x40]
    rdi = v3561;

    // 0x18107b8f4: imul rcx, rdi
    rcx = v5006;

    // 0x18107b90b: mov r15, r10
    r15 = v4851;

    // 0x18107b916: add r8, rsi
    r8 = v5067;

    // 0x18107b923: add rax, r8
    rax = v5108;

    // 0x18107b930: mov rcx, qword ptr [rcx + rax]
    rcx = v4962;

    // 0x18107b945: mov r9, r8
    r9 = v5143;

    // 0x18107b94b: imul r9, rdi
    r9 = v5147;

    // 0x18107b952: mov rax, rcx
    rax = v5130;

    // 0x18107b955: mov rbx, rcx
    rbx = v5130;

    // 0x18107b966: mov rdx, rax
    rdx = v5195;

    // 0x18107b970: mov rdx, rbx
    rdx = v5169;

    // 0x18107b9a4: mov r11, qword ptr [rbp - 0x60]
    r11 = v3362;

    // 0x18107b9a8: mov rax, r11
    rax = v5284;

    // 0x18107b9ab: xor rax, r10
    rax = v5282;

    // 0x18107b9b2: mov rdi, rax
    rdi = v5295;

    // 0x18107b9bf: mov rcx, r8
    rcx = v5143;

    // 0x18107b9c9: mov r8, rcx
    r8 = v5322;

    // 0x18107b9cc: mov rdx, rax
    rdx = v5295;

    // 0x18107b9db: add rsi, r8
    rsi = v5346;

    // 0x18107b9eb: mov r8, r11
    r8 = v5284;

    // 0x18107b9ee: mov r15, r11
    r15 = v5284;

    // 0x18107b9f1: xor r8, rax
    r8 = v5369;

    // 0x18107b9f8: mov rdi, r8
    rdi = v5382;

    // 0x18107ba05: mov r14, r8
    r14 = v5382;

    // 0x18107ba1b: xor r11, r10
    r11 = v5419;

    // 0x18107ba22: mov rdi, r11
    rdi = v5428;

    // 0x18107ba32: mov rax, r11
    rax = v5428;

    // 0x18107ba60: mov r14, rcx
    r14 = v5507;

    // 0x18107ba89: mov r10, r15
    r10 = v5373;

    // 0x18107ba8c: xor r10, rax
    r10 = v5553;

    // 0x18107ba93: mov rdi, r10
    rdi = v5564;

    // 0x18107ba9c: mov r11, r10
    r11 = v5564;

    // 0x18107badd: mov r10, r15
    r10 = v5373;

    // 0x18107bae0: xor r10, r8
    r10 = v5660;

    // 0x18107bae7: mov rdi, r10
    rdi = v5671;

    // 0x18107baf0: mov r11, r10
    r11 = v5671;

    // 0x18107bb15: mov rdx, qword ptr [rsi + r9]
    rdx = v4962;

    // 0x18107bb43: mov rcx, rdx
    rcx = v5739;

    // 0x18107bb58: mov rax, rdx
    rax = v5739;

    // 0x18107bb5b: mov r11, rdx
    r11 = v5739;

    // 0x18107bb6b: mov rdx, rbx
    rdx = v5169;

    // 0x18107bb9e: or r8, rax
    r8 = v5943;

    // 0x18107bba6: mov rax, r11
    rax = v5833;

    // 0x18107bbb3: mov rdi, rbx
    rdi = v5169;

    // 0x18107bc0f: or rdx, rax
    rdx = v6129;

    // 0x18107bc12: mov rax, qword ptr [rbp - 0x28]
    rax = v5739;

    // 0x18107bc1a: mov rdi, qword ptr [rbp - 0x80]
    rdi = v5169;

    // 0x18107bc68: btr rdx, 0x3f
    rdx = v6136;

    // 0x18107bc6d: or rdx, rax
    rdx = v6278;

    // 0x18107bc7a: mov r8, rdx
    r8 = v6288;

    // 0x18107bc7d: xor r8, rax
    r8 = v6295;

    // 0x18107bc84: mov rdi, r8
    rdi = v6306;

    // 0x18107bc8f: mov rsi, r8
    rsi = v6306;

    // 0x18107bca5: mov r10, rdx
    r10 = v6288;

    // 0x18107bca8: xor r10, r9
    r10 = v6341;

    // 0x18107bcaf: mov rdi, r10
    rdi = v6352;

    // 0x18107bcb7: mov r11, r10
    r11 = v6352;

    // 0x18107bcdb: mov rax, r11
    rax = v6407;

    // 0x18107bcde: mov r11, qword ptr [rbp - 0x10]
    r11 = v5776;

    // 0x18107bce2: sub rax, r11
    rax = v6425;

    // 0x18107bcef: mov r9, rdx
    r9 = v6288;

    // 0x18107bcf2: xor r9, r8
    r9 = v6437;

    // 0x18107bcf9: mov rdi, r9
    rdi = v6448;

    // 0x18107bd0e: mov rax, r9
    rax = v6448;

    // 0x18107bd2e: mov r9, rdx
    r9 = v6288;

    // 0x18107bd31: xor r9, r8
    r9 = v6509;

    // 0x18107bd38: mov rdi, r9
    rdi = v6520;

    // 0x18107bd4d: mov rax, r9
    rax = v6520;

    // 0x18107bd72: or rcx, r10
    rcx = v6537;

    // 0x18107bd82: xor rdx, r8
    rdx = v6605;

    // 0x18107bd89: mov rdi, rdx
    rdi = v6614;

    // 0x18107bd91: mov r9, rdx
    r9 = v6614;

    // 0x18107bdb9: mov r9, rdx
    r9 = v6682;

    // 0x18107bdc6: mov rsi, qword ptr [rbp - 0x60]
    rsi = v3362;

    // 0x18107bdca: xor rsi, rdx
    rsi = v6686;

    // 0x18107bdd1: mov rdi, rsi
    rdi = v6697;

    // 0x18107bdd9: mov r8, rsi
    r8 = v6697;

    // 0x18107be00: mov rbx, qword ptr [rbp - 0xf0]
    rbx = v4471;

    // 0x18107be07: mov rsi, rbx
    rsi = v6761;

    // 0x18107be0a: xor rsi, rdx
    rsi = v6759;

    // 0x18107be11: mov rax, rsi
    rax = v6772;

    // 0x18107be1e: mov rdi, r8
    rdi = v6755;

    // 0x18107be29: imul r14, r9
    r14 = v6465;

    // 0x18107be34: lea r9, [r11 + r14]
    r9 = v6809;

    // 0x18107be3b: mov r11, rsi
    r11 = v6772;

    // 0x18107be54: imul r8, qword ptr [rbp - 0x40]
    r8 = v6854;

    // 0x18107be5d: mov rcx, r9
    rcx = v6824;

    // 0x18107be74: xor r11, rsi
    r11 = v6772;

    // 0x18107be83: mov r12, qword ptr [rbp - 0x38]
    r12 = v2875;

    // 0x18107be9b: mov rsi, r11
    rsi = v6902;

    // 0x18107beae: mov r14, rbx
    r14 = v6761;

    // 0x18107beb1: xor r14, r11
    r14 = v6966;

    // 0x18107beb8: mov rax, r14
    rax = v6977;

    // 0x18107bec4: sub rsi, r9
    rsi = v6958;

    // 0x18107bec7: mov rdx, r14
    rdx = v6977;

    // 0x18107bedd: mov r13, rbx
    r13 = v6761;

    // 0x18107bee0: mov r10, rbx
    r10 = v6761;

    // 0x18107bee3: xor r13, r15
    r13 = v7020;

    // 0x18107beea: mov rax, r13
    rax = v7033;

    // 0x18107bf01: mov rsi, r13
    rsi = v7033;

    // 0x18107bf14: xor rsi, r13
    rsi = v7033;

    // 0x18107bf1b: mov rax, qword ptr [rbp - 0x18]
    rax = v4851;

    // 0x18107bf3f: mov r11, rcx
    r11 = v7148;

    // 0x18107bf53: mov r14, r10
    r14 = v7024;

    // 0x18107bf56: xor r14, rsi
    r14 = v7163;

    // 0x18107bf5d: mov rax, r14
    rax = v7174;

    // 0x18107bf65: mov r15, r14
    r15 = v7174;

    // 0x18107bf71: xor r15, r14
    r15 = v7174;

    // 0x18107bfa3: mov r15, r10
    r15 = v7024;

    // 0x18107bfa6: xor r15, r14
    r15 = v7262;

    // 0x18107bfad: mov rax, r15
    rax = v7273;

    // 0x18107bfb5: mov r13, r15
    r13 = v7273;

    // 0x18107bfc1: xor r13, r15
    r13 = v7273;

    // 0x18107bfed: xor r10, r14
    r10 = v7352;

    // 0x18107bff4: mov rax, r10
    rax = v7361;

    // 0x18107bffc: mov r13, r10
    r13 = v7361;

    // 0x18107c010: mov r15, rax
    r15 = v7403;

    // 0x18107c021: mov rax, r10
    rax = v7423;

    // 0x18107c02e: sub rax, r9
    rax = v7451;

    // 0x18107c031: sub rax, rdi
    rax = v7459;

    // 0x18107c041: mov rax, qword ptr [rbp - 0x10]
    rax = v5776;

    // 0x18107c045: add rax, qword ptr [rbp - 0xa0]
    rax = v2792;

    // 0x18107c056: add rax, r9
    rax = v7503;

    // 0x18107c059: add rax, rdi
    rax = v7511;

    // 0x18107c071: add rax, rdx
    rax = v7544;

    // 0x18107c078: mov r14, qword ptr [rbp - 0xb8]
    r14 = v6931;

    // 0x18107c07f: or r15, r14
    r15 = v7571;

    // 0x18107c082: mov r10, qword ptr [rbp - 0xd8]
    r10 = v5741;

    // 0x18107c089: mov rdx, r10
    rdx = v7580;

    // 0x18107c08c: mov r8, qword ptr [rbp - 0xe0]
    r8 = v5631;

    // 0x18107c096: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v5540;

    // 0x18107c0a0: mov r13, qword ptr [rbp - 0x40]
    r13 = v3561;

    // 0x18107c0a7: or rdx, r15
    rdx = v7604;

    // 0x18107c0aa: or rdx, qword ptr [rbp - 0x18]
    rdx = v7611;

    // 0x18107c0ae: mov r12, qword ptr [rbp - 0xc8]
    r12 = v6730;

    // 0x18107c0c2: imul rdi, rdx
    rdi = v7634;

    // 0x18107c0d3: imul r11, qword ptr [rbp - 0x128]
    r11 = v2805;

    // 0x18107c0e5: imul rdi, rdx
    rdi = v7654;

    // 0x18107c0f6: imul rax, qword ptr [rbp - 0x30]
    rax = v2909;

    // 0x18107c112: mov rcx, qword ptr [rbp - 0x130]
    rcx = v2964;

    // 0x18107c119: imul r9, rcx
    r9 = t8;

    // 0x18107c120: imul r10, rcx
    r10 = v7699;

    // 0x18107c12e: mov r8, r10
    r8 = v7712;

    // 0x18107c131: mov rsi, r10
    rsi = v7712;

    // 0x18107c134: imul r8, rbx
    r8 = t9;

    // 0x18107c138: add r8, r9
    r8 = t10;

    // 0x18107c13b: imul rsi, rdi
    rsi = t11;

    // 0x18107c143: imul rdi, rcx
    rdi = t12;

    // 0x18107c147: imul rcx, rbx
    rcx = t13;

    // 0x18107c14b: add rdi, qword ptr [rbp - 0x28]
    rdi = t14;

    // 0x18107c14f: add rdi, rsi
    rdi = t15;

    // 0x18107c152: add rcx, rsi
    rcx = t16;

    // 0x18107c155: mov r9, rdi
    r9 = v7756;

    // 0x18107c15c: mov r10, r14
    r10 = v7571;

    // 0x18107c15f: add r8, r9
    r8 = v7726;

    // 0x18107c162: sub rcx, r9
    rcx = v7764;

    // 0x18107c165: sub rdi, r9
    rdi = v7756;

    // 0x18107c168: mov r9, qword ptr [rbp - 0x18]
    r9 = v7102;

    // 0x18107c170: add r8, rcx
    r8 = v7780;

    // 0x18107c173: sub rdi, rcx
    rdi = v7796;

    // 0x18107c176: mov rdx, qword ptr [rbp - 0x20]
    rdx = v7410;

    // 0x18107c17e: add rdi, r8
    rdi = v7810;

    // 0x18107c18b: mov rcx, qword ptr [rbp - 0x140]
    rcx = v2990;

    // 0x18107c192: imul r8, rcx
    r8 = t17;

    // 0x18107c196: mov rsi, qword ptr [rbp - 0x80]
    rsi = v5169;

    // 0x18107c19a: sub r8, rsi
    r8 = t18;

    // 0x18107c1a5: sub rcx, rsi
    rcx = t19;

    // 0x18107c1a8: sub rcx, r8
    rcx = v7862;

    // 0x18107c1ab: or r15, r9
    r15 = v7804;

    // 0x18107c1b2: or r15, r13
    r15 = v7602;

    // 0x18107c1b8: imul r15, rcx
    r15 = v7870;

    // 0x18107c1bc: add r8, rsi
    r8 = v7848;

    // 0x18107c1bf: add r15, r8
    r15 = t20;

    // 0x18107c1d0: mov rcx, qword ptr [rbp - 0x148]
    rcx = v3003;

    // 0x18107c1d7: sub r8, rcx
    r8 = t21;

    // 0x18107c1e4: add rbx, r8
    rbx = t22;

    // 0x18107c1e7: mov r8, qword ptr [rbp - 0x110]
    r8 = v4707;

    // 0x18107c1fc: mov r14, qword ptr [rbp - 0x138]
    r14 = v2673;

    // 0x18107c203: mov r8, qword ptr [rbp - 0x10]
    r8 = v7552;

    // 0x18107c220: setne al
    rax = t23;

    // 0x18107c223: or al, byte ptr [rbp - 4]
    rax = t23;

    // 0x18107c229: mov r8, r10
    r8 = v7778;

    // 0x18107c231: mov r10, rdx
    r10 = v7826;

    // 0x18107c238: add rbx, rcx
    rbx = v7939;

    // 0x18107c24c: mov rdx, qword ptr [rbp - 0x150]
    rdx = v3016;

    // 0x18107c25b: add rdi, rdx
    rdi = v8088;

    // 0x18107c25e: mov r9, qword ptr [rbp - 0xd0]
    r9 = v7148;

    // 0x18107c269: mov rdx, qword ptr [rbp - 0x38]
    rdx = v2875;

    // 0x18107c278: mov rbx, r8
    rbx = v8045;

    // 0x18107c27e: mov cl, byte ptr [rbp - 1]
    rcx = t24;

    // 0x18107c281: or cl, byte ptr [rbp - 3]
    rcx = t24;

    // 0x18107c284: or cl, al
    rcx = t24;

    // 0x18107c289: or r9, rax
    r9 = v8160;

    // 0x18107c28c: mov rax, qword ptr [rbp - 0x118]
    rax = v4825;

    // 0x18107c298: or rax, r9
    rax = v8162;

    // 0x18107c2b3: mov r9, rax
    r9 = v8185;

    // 0x18107c2b9: add rdx, r8
    rdx = v8194;

    // 0x18107c2c6: add rax, r8
    rax = v8215;

    // 0x18107c2d3: adc r8, rdx
    r8 = v8225;

    // 0x18107c2dd: mov rdx, qword ptr [rbp - 0x158]
    rdx = v3042;

    // 0x18107c2e8: mov rdi, qword ptr [rbp - 0x160]
    rdi = v3029;

    // 0x18107c2f6: add rdx, rdi
    rdx = v8254;

    // 0x18107c2f9: add rdx, r8
    rdx = v8248;

    // 0x18107c30a: mov rdx, r13
    rdx = v7602;

    // 0x18107c30d: mov r8, qword ptr [rbp - 0x98]
    r8 = v3055;

    // 0x18107c334: add rax, r8
    rax = v8303;

    // 0x18107c337: sub rdi, r8
    rdi = v8317;

    // 0x18107c33a: add rsi, rdi
    rsi = v7848;

    // 0x18107c33d: add rdi, qword ptr [rbp - 0x60]
    rdi = v3362;

    // 0x18107c341: mov rdx, rsi
    rdx = v8337;

    // 0x18107c348: add rax, rdx
    rax = v8355;

    // 0x18107c34b: sub rdi, rdx
    rdi = v8345;

    // 0x18107c34e: sub rsi, rdx
    rsi = v8337;

    // 0x18107c351: mov rcx, qword ptr [rbp - 0x18]
    rcx = v7102;

    // 0x18107c359: add rax, rdi
    rax = v8385;

    // 0x18107c35c: sub rsi, rdi
    rsi = v8375;

    // 0x18107c363: add rsi, rax
    rsi = v8389;

    // 0x18107c377: mov rdi, qword ptr [rbp - 0x90]
    rdi = v3068;

    // 0x18107c37e: imul rax, rdi
    rax = t25;

    // 0x18107c382: mov rdx, qword ptr [rbp - 0x28]
    rdx = v5739;

    // 0x18107c386: sub rax, rdx
    rax = t26;

    // 0x18107c389: imul rax, r13
    rax = v8438;

    // 0x18107c38d: sub rdi, rdx
    rdi = t27;

    // 0x18107c390: add rdx, rax
    rdx = t28;

    // 0x18107c393: sub rdi, rax
    rdi = t29;

    // 0x18107c39b: add rdi, rdx
    rdi = v8458;

    // 0x18107c3b6: mov rax, r9
    rax = v8200;

    // 0x18107c3bc: add rdx, rsi
    rdx = v8488;

    // 0x18107c3c9: add rax, rsi
    rax = v8509;

    // 0x18107c3d6: adc rsi, rdx
    rsi = v8519;

    // 0x18107c3e0: mov rdx, qword ptr [rbp - 0x168]
    rdx = v3094;

    // 0x18107c3eb: mov rdi, qword ptr [rbp - 0x170]
    rdi = v3081;

    // 0x18107c3f9: add rdx, rdi
    rdx = v8548;

    // 0x18107c3fc: add rdx, rsi
    rdx = v8542;

    // 0x18107c41e: mov r15, qword ptr [rbp - 0x88]
    r15 = v5758;

    // 0x18107c429: mov rsi, qword ptr [rbp - 0xf8]
    rsi = v6407;

    // 0x18107c430: sub rsi, rax
    rsi = v8611;

    // 0x18107c440: imul rdx, r12
    rdx = v8623;

    // 0x18107c444: lea r9, [rax + rdx]
    r9 = v8631;

    // 0x18107c448: mov r10, qword ptr [rbp - 0x50]
    r10 = v6902;

    // 0x18107c452: mov r8, r9
    r8 = v8647;

    // 0x18107c455: mov r11, qword ptr [rbp - 0xa0]
    r11 = v2792;

    // 0x18107c46c: imul rsi, r13
    rsi = v8669;

    // 0x18107c484: mov r9, r10
    r9 = v8639;

    // 0x18107c48a: sub r9, rdi
    r9 = v8705;

    // 0x18107c48d: mov r10, r9
    r10 = v8713;

    // 0x18107c4a0: sub r8, rdi
    r8 = v8733;

    // 0x18107c4a7: mov r13, rcx
    r13 = v8383;

    // 0x18107c4aa: sub r8, r9
    r8 = v8741;

    // 0x18107c4ba: add rax, r11
    rax = v8657;

    // 0x18107c4c3: add rax, rdi
    rax = v8789;

    // 0x18107c4c6: add rax, r9
    rax = v8797;

    // 0x18107c4d6: mov rdi, qword ptr [rbp - 0x20]
    rdi = v7410;

    // 0x18107c4de: add rdx, r10
    rdx = v8815;

    // 0x18107c4e8: mov rdx, qword ptr [rbp - 0x58]
    rdx = v6791;

    // 0x18107c4ec: mov rcx, qword ptr [rbp - 0x48]
    rcx = v7423;

    // 0x18107c503: mov rsi, rdx
    rsi = v8870;

    // 0x18107c517: mov r11, rdi
    r11 = v8823;

    // 0x18107c51a: add rdx, rax
    rdx = v8882;

    // 0x18107c532: add rdx, qword ptr [rbp - 0x178]
    rdx = v2818;

    // 0x18107c551: add rax, rsi
    rax = v8935;

    // 0x18107c554: imul rax, r12
    rax = v8937;

    // 0x18107c568: imul rdi, qword ptr [rbp - 0x40]
    rdi = v8959;

    // 0x18107c581: sub rsi, r8
    rsi = v8971;

    // 0x18107c59d: sub rsi, r9
    rsi = v8993;

    // 0x18107c5b7: add rax, r8
    rax = v9047;

    // 0x18107c5ba: add rax, r9
    rax = v9055;

    // 0x18107c5bd: add rax, r10
    rax = v9063;

    // 0x18107c5d1: mov r12, r14
    r12 = v7975;

    // 0x18107c5db: pop rbp
    rbp = v2057;

    // 0x180c43ecf: mov rbp, rsp
    rbp = v9112;

    // 0x180c43ed9: mov rdi, qword ptr [r12 + 0xc0]
    rdi = v2398;

    // 0x180c43ee1: mov r8, qword ptr [r12 + 0x198]
    r8 = v8829;

    // 0x180c43ee9: mov r13, qword ptr [r12 + 0x1a0]
    r13 = v8896;

    // 0x180c43f2b: mov r9, rsi
    r9 = v9196;

    // 0x180c43f2e: mov rdx, rdi
    rdx = v9134;

    // 0x180c43f34: mov rax, rdx
    rax = v9202;

    // 0x180c43f5c: mov r10, r9
    r10 = v9198;

    // 0x180c43f70: mov r15, rdi
    r15 = v9134;

    // 0x180c43f76: mov r9, rsi
    r9 = v9280;

    // 0x180c43f8d: mov rdi, r8
    rdi = v9136;

    // 0x180c43fd4: mov rdx, qword ptr [r12]
    rdx = v7977;

    // 0x180c43fe6: add rcx, rsi
    rcx = v9426;

    // 0x180c43fe9: mov rdx, qword ptr [r12 + 8]
    rdx = v7650;

    // 0x180c4400d: mov rdx, qword ptr [r12 + 0x38]
    rdx = v2050;

    // 0x180c44019: mov rdx, qword ptr [r12 + 0x50]
    rdx = v2234;

    // 0x180c44025: mov rsi, qword ptr [r12 + 0x78]
    rsi = v7670;

    // 0x180c44031: mov rsi, qword ptr [r12 + 0x80]
    rsi = v7832;

    // 0x180c44040: mov rsi, qword ptr [r12 + 0xb8]
    rsi = v7922;

    // 0x180c4404f: mov rsi, qword ptr [r12 + 0xc8]
    rsi = v2051;

    // 0x180c4405e: mov rsi, qword ptr [r12 + 0x120]
    rsi = v2058;

    // 0x180c4406d: mov rsi, qword ptr [r12 + 0x148]
    rsi = v8271;

    // 0x180c4407c: mov rsi, qword ptr [r12 + 0x140]
    rsi = v8258;

    // 0x180c4408b: mov rdi, qword ptr [r12 + 0x170]
    rdi = v8409;

    // 0x180c44093: mov rsi, qword ptr [r12 + 0x178]
    rsi = v8478;

    // 0x180c440a2: mov rsi, qword ptr [r12 + 0x188]
    rsi = v8565;

    // 0x180c440b1: mov rsi, qword ptr [r12 + 0x180]
    rsi = v8552;

    // 0x180c440ea: mov rcx, rdx
    rcx = v9494;

    // 0x180c44113: mov rsi, rdi
    rsi = v9598;

    // 0x180c4415d: mov r10, rsi
    r10 = v9846;

    // 0x180c44160: mov rbx, rsi
    rbx = v9846;

    // 0x180c44163: xor r10, rdx
    r10 = v9853;

    // 0x180c44171: mov r8, r10
    r8 = v9866;

    // 0x180c44179: mov rdi, r10
    rdi = v9866;

    // 0x180c44193: mov r11, rsi
    r11 = v9846;

    // 0x180c44196: xor r11, r10
    r11 = v9923;

    // 0x180c4419d: mov r8, r11
    r8 = v9934;

    // 0x180c441a9: mov rdx, r11
    rdx = v9934;

    // 0x180c441b6: xor rdx, r11
    rdx = v9934;

    // 0x180c441c0: mov rsi, rdx
    rsi = v9978;

    // 0x180c441e3: mov r10, rbx
    r10 = v9857;

    // 0x180c441ed: xor r10, rdi
    r10 = v10014;

    // 0x180c441f4: mov r8, r10
    r8 = v10036;

    // 0x180c441ff: mov r11, r10
    r11 = v10036;

    // 0x180c4420c: xor r11, r10
    r11 = v10036;

    // 0x180c44216: mov rdi, rsi
    rdi = v9989;

    // 0x180c44244: xor rbx, r9
    rbx = v10127;

    // 0x180c4424b: mov r8, rbx
    r8 = v10136;

    // 0x180c4425e: mov rdx, rbx
    rdx = v10136;

    // 0x180c44288: mov rax, rsi
    rax = v10220;

    // 0x180c442a4: mov rsi, r15
    rsi = v9278;

    // 0x180c442ef: mov rax, qword ptr [rbp - 0x10]
    rax = v9687;

    // 0x180c442f7: add rax, r14
    rax = v9708;

    // 0x180c44302: add rdi, r14
    rdi = v9708;

    // 0x180c44309: add rbx, r14
    rbx = v9708;

    // 0x180c4431d: mov rax, rdx
    rax = v10261;

    // 0x180c44323: mov r15, rax
    r15 = v10429;

    // 0x180c44337: mov r12, qword ptr [rbp - 0x70]
    r12 = v9639;

    // 0x180c4433b: mov r11, r12
    r11 = v10452;

    // 0x180c4433e: xor r11, rax
    r11 = v10450;

    // 0x180c4434d: mov r10, r11
    r10 = v10463;

    // 0x180c44359: mov rdx, r11
    rdx = v10463;

    // 0x180c44380: mov r15, r12
    r15 = v10452;

    // 0x180c44383: xor r15, r11
    r15 = v10536;

    // 0x180c4438a: mov r10, r15
    r10 = v10547;

    // 0x180c4439a: mov rax, r15
    rax = v10547;

    // 0x180c443b1: mov r13, rdx
    r13 = v10564;

    // 0x180c443be: mov r15, r12
    r15 = v10452;

    // 0x180c443c1: xor r15, r11
    r15 = v10606;

    // 0x180c443c8: mov r10, r15
    r10 = v10617;

    // 0x180c443e2: mov rax, r15
    rax = v10617;

    // 0x180c443f6: mov r15, r13
    r15 = v10604;

    // 0x180c44410: mov r13, qword ptr [rbp - 0x20]
    r13 = v9198;

    // 0x180c44414: mov r10, qword ptr [rbp - 0x10]
    r10 = v10364;

    // 0x180c44424: mov rsi, qword ptr [rbp - 0x58]
    rsi = v9138;

    // 0x180c4443b: or rcx, rdx
    rcx = v10638;

    // 0x180c4445b: mov rdi, r12
    rdi = v10452;

    // 0x180c4445e: xor rdi, rdx
    rdi = v10777;

    // 0x180c44465: mov r10, rdi
    r10 = v10788;

    // 0x180c44479: mov r9, rdi
    r9 = v10788;

    // 0x180c444a7: mov rdx, rcx
    rdx = v10862;

    // 0x180c444cc: mov rax, rdx
    rax = v10869;

    // 0x180c444cf: imul rax, r14
    rax = v10521;

    // 0x180c444db: add r14, rcx
    r14 = v10915;

    // 0x180c444e9: add r8, r14
    r8 = v10943;

    // 0x180c444fa: mov rax, r12
    rax = v10452;

    // 0x180c44514: add rdx, r12
    rdx = v10978;

    // 0x180c4451a: mov rcx, r12
    rcx = v10452;

    // 0x180c44538: mov rbx, r9
    rbx = v10965;

    // 0x180c4453f: mov rdx, r9
    rdx = v10965;

    // 0x180c44548: mov r8, rdx
    r8 = v11083;

    // 0x180c44552: mov rdx, r12
    rdx = v10452;

    // 0x180c44555: sub rdx, r9
    rdx = v11103;

    // 0x180c44558: mov rdi, rdx
    rdi = v11105;

    // 0x180c4457d: add rdx, rax
    rdx = v11167;

    // 0x180c44595: mov rdx, r12
    rdx = v10452;

    // 0x180c4459e: mov rsi, r9
    rsi = v10965;

    // 0x180c445a1: sub rsi, r12
    rsi = v11233;

    // 0x180c445d8: or r11, rdi
    r11 = v11115;

    // 0x180c445f7: mov rdx, r11
    rdx = v11342;

    // 0x180c445fa: xor rdx, rax
    rdx = v11378;

    // 0x180c44601: mov r10, rdx
    r10 = v11389;

    // 0x180c44613: mov r14, rdx
    r14 = v11389;

    // 0x180c4462a: mov rax, r11
    rax = v11342;

    // 0x180c4462d: xor rax, rsi
    rax = v11433;

    // 0x180c44634: mov r10, rax
    r10 = v11444;

    // 0x180c44643: mov r8, rax
    r8 = v11444;

    // 0x180c4466f: mov r12, r11
    r12 = v11342;

    // 0x180c44672: xor r12, rax
    r12 = v11508;

    // 0x180c44679: mov r10, r12
    r10 = v11519;

    // 0x180c44685: mov rsi, r12
    rsi = v11519;

    // 0x180c446b3: xor r11, rax
    r11 = v11586;

    // 0x180c446ba: mov r10, r11
    r10 = v11595;

    // 0x180c446d0: mov rsi, r11
    rsi = v11595;

    // 0x180c44701: mov rdx, qword ptr [rbp - 0x58]
    rdx = v9138;

    // 0x180c4471b: or rax, qword ptr [rbp - 0x10]
    rax = v11725;

    // 0x180c44735: mov rax, qword ptr [rbp - 0x88]
    rax = v10429;

    // 0x180c44751: sub rax, r9
    rax = v11789;

    // 0x180c44781: mov r11, r9
    r11 = v10965;

    // 0x180c44784: xor r11, rsi
    r11 = v11846;

    // 0x180c4478b: mov r10, r11
    r10 = v11857;

    // 0x180c44798: mov rax, r9
    rax = v10965;

    // 0x180c4479f: mov rdi, r11
    rdi = v11857;

    // 0x180c447b4: xor rdi, r11
    rdi = v11857;

    // 0x180c447c1: mov r14, r9
    r14 = v10965;

    // 0x180c447c4: xor r14, r11
    r14 = v11924;

    // 0x180c447cb: mov r10, r14
    r10 = v11935;

    // 0x180c447d8: mov rsi, r14
    rsi = v11935;

    // 0x180c447f9: mov r15, r9
    r15 = v10965;

    // 0x180c447fc: xor r15, r14
    r15 = v11990;

    // 0x180c44803: mov r10, r15
    r10 = v12001;

    // 0x180c44819: mov rdi, r15
    rdi = v12001;

    // 0x180c44826: xor rdi, r15
    rdi = v12001;

    // 0x180c4483a: mov r15, r9
    r15 = v10965;

    // 0x180c4483d: xor r15, r14
    r15 = v12061;

    // 0x180c44844: mov r10, r15
    r10 = v12072;

    // 0x180c4485d: mov rdi, r15
    rdi = v12072;

    // 0x180c44867: shr rdi, cl
    rdi = v12105;

    // 0x180c448af: imul rbx, rdx
    rbx = v11781;

    // 0x180c448bd: mov rdi, qword ptr [rbp - 0x70]
    rdi = v9639;

    // 0x180c448c1: xor rdi, rdx
    rdi = v12234;

    // 0x180c448c8: mov r10, rdi
    r10 = v12245;

    // 0x180c448dd: mov rax, rdi
    rax = v12245;

    // 0x180c448fb: mov r14, r9
    r14 = v10965;

    // 0x180c448fe: xor r14, rbx
    r14 = v12312;

    // 0x180c44905: mov r10, r14
    r10 = v12323;

    // 0x180c4491b: mov r12, rcx
    r12 = v12340;

    // 0x180c44921: mov rdi, r14
    rdi = v12323;

    // 0x180c44943: mov r11, r9
    r11 = v10965;

    // 0x180c44946: xor r11, r8
    r11 = v12386;

    // 0x180c4494d: mov r10, r11
    r10 = v12397;

    // 0x180c44966: mov rax, r11
    rax = v12397;

    // 0x180c44988: mov r11, r9
    r11 = v10965;

    // 0x180c4498b: xor r11, r8
    r11 = v12462;

    // 0x180c44992: mov r10, r11
    r10 = v12473;

    // 0x180c4499e: mov rbx, r11
    rbx = v12473;

    // 0x180c449cf: mov r13, qword ptr [rbp - 0x20]
    r13 = v9198;

    // 0x180c449db: imul rsi, qword ptr [rbp - 0x10]
    rsi = v12414;

    // 0x180c449f3: mov r11, r9
    r11 = v10965;

    // 0x180c449f6: xor r11, r8
    r11 = v12586;

    // 0x180c449fd: mov r10, r11
    r10 = v12597;

    // 0x180c44a06: mov rbx, r11
    rbx = v12597;

    // 0x180c44a31: mov r11, r8
    r11 = v12665;

    // 0x180c44a3e: xor r9, r8
    r9 = v12669;

    // 0x180c44a45: mov r10, r9
    r10 = v12678;

    // 0x180c44a4e: mov rdx, r9
    rdx = v12678;

    // 0x180c44a5e: mov r14, r11
    r14 = v12711;

    // 0x180c44a76: mov rax, rdx
    rax = v12742;

    // 0x180c44a86: mov r15, qword ptr [rbp - 0x98]
    r15 = v9442;

    // 0x180c44a8d: mov r9, r15
    r9 = v12772;

    // 0x180c44a90: xor r9, rdi
    r9 = t30;

    // 0x180c44a93: imul r9, rdi
    r9 = t31;

    // 0x180c44a97: mov r10, r9
    r10 = v12783;

    // 0x180c44aa1: shr r10, cl
    r10 = t32;

    // 0x180c44ab1: mov rax, r9
    rax = v12783;

    // 0x180c44ab4: shr rax, 0x20
    rax = t33;

    // 0x180c44ab8: mov ecx, r10d
    rcx = t34;

    // 0x180c44abb: shr rax, cl
    rax = t35;

    // 0x180c44ac8: mov rbx, r15
    rbx = v12772;

    // 0x180c44acb: xor rbx, r11
    rbx = t36;

    // 0x180c44ace: imul rbx, r11
    rbx = t37;

    // 0x180c44ad2: mov r10, rbx
    r10 = v12840;

    // 0x180c44adb: shr r10, cl
    r10 = t38;

    // 0x180c44ae2: add rdx, rsi
    rdx = v12566;

    // 0x180c44ae5: mov r14, rbx
    r14 = v12840;

    // 0x180c44ae8: shr r14, 0x20
    r14 = t39;

    // 0x180c44aec: mov ecx, r10d
    rcx = t40;

    // 0x180c44aef: shr r14, cl
    r14 = t41;

    // 0x180c44af2: xor rax, r9
    rax = t42;

    // 0x180c44af5: imul rax, rdi
    rax = t43;

    // 0x180c44af9: xor r14, rbx
    r14 = t44;

    // 0x180c44afc: imul r14, r11
    r14 = t45;

    // 0x180c44b1e: xor r14, rax
    r14 = t46;

    // 0x180c44b30: sete sil
    rsi = t47;

    // 0x180c44b3e: mov r11, r15
    r11 = v12772;

    // 0x180c44b41: xor r11, r9
    r11 = t48;

    // 0x180c44b44: imul r11, r9
    r11 = t49;

    // 0x180c44b48: mov r10, r11
    r10 = v12983;

    // 0x180c44b4e: shr r10, cl
    r10 = t50;

    // 0x180c44b51: mov rbx, r11
    rbx = v12983;

    // 0x180c44b54: shr rbx, 0x20
    rbx = t51;

    // 0x180c44b58: mov ecx, r10d
    rcx = t52;

    // 0x180c44b5b: shr rbx, cl
    rbx = t53;

    // 0x180c44b5e: xor rbx, r11
    rbx = t54;

    // 0x180c44b61: imul rbx, r9
    rbx = t55;

    // 0x180c44b65: xor rbx, rax
    rbx = t56;

    // 0x180c44b78: sete r9b
    r9 = t57;

    // 0x180c44b86: mov rbx, r15
    rbx = v12772;

    // 0x180c44b89: xor rbx, r11
    rbx = t58;

    // 0x180c44b8c: imul rbx, r11
    rbx = t59;

    // 0x180c44b90: mov r10, rbx
    r10 = v13065;

    // 0x180c44b96: shr r10, cl
    r10 = t60;

    // 0x180c44b99: mov r12, rbx
    r12 = v13065;

    // 0x180c44b9c: shr r12, 0x20
    r12 = t61;

    // 0x180c44ba0: mov ecx, r10d
    rcx = t62;

    // 0x180c44ba3: shr r12, cl
    r12 = t63;

    // 0x180c44ba6: xor r12, rbx
    r12 = t64;

    // 0x180c44ba9: imul r12, r11
    r12 = t65;

    // 0x180c44bad: mov ebx, esi
    rbx = t66;

    // 0x180c44baf: and bl, r9b
    rbx = t67;

    // 0x180c44bb2: and bl, r13b
    rbx = t68;

    // 0x180c44bb5: xor r12, rax
    r12 = t69;

    // 0x180c44bc8: mov rcx, qword ptr [rbp - 0x40]
    rcx = v11029;

    // 0x180c44bcc: mov r10, qword ptr [rbp - 0x38]
    r10 = v11745;

    // 0x180c44bd4: sete r14b
    r14 = t70;

    // 0x180c44be2: mov r13, r15
    r13 = v12772;

    // 0x180c44be5: xor r13, r12
    r13 = t71;

    // 0x180c44be8: imul r13, r12
    r13 = t72;

    // 0x180c44bec: mov r10, r13
    r10 = v13170;

    // 0x180c44bf2: shr r10, cl
    r10 = t73;

    // 0x180c44bf5: mov rcx, qword ptr [rbp - 0x28]
    rcx = v12551;

    // 0x180c44c01: mov r11, r13
    r11 = v13170;

    // 0x180c44c04: shr r11, 0x20
    r11 = t74;

    // 0x180c44c08: mov ecx, r10d
    rcx = t75;

    // 0x180c44c0b: shr r11, cl
    r11 = t76;

    // 0x180c44c0e: xor r11, r13
    r11 = t77;

    // 0x180c44c11: imul r11, r12
    r11 = t78;

    // 0x180c44c15: xor r11, rax
    r11 = t79;

    // 0x180c44c1c: mov rax, r11
    rax = v13230;

    // 0x180c44c1f: sub rax, rdx
    rax = t80;

    // 0x180c44c2c: mov r12, qword ptr [rbp - 0x90]
    r12 = v9857;

    // 0x180c44c33: xor r12, r11
    r12 = v13258;

    // 0x180c44c3a: mov r10, r12
    r10 = v13269;

    // 0x180c44c43: sub rax, rdi
    rax = v13250;

    // 0x180c44c46: mov r8, r12
    r8 = v13269;

    // 0x180c44c5d: add rcx, rax
    rcx = t81;

    // 0x180c44c7f: mov r11, rax
    r11 = v13351;

    // 0x180c44c86: mov rax, r8
    rax = v13331;

    // 0x180c44c8c: sub rax, rdi
    rax = v13377;

    // 0x180c44c8f: sub rax, rcx
    rax = v13385;

    // 0x180c44ca6: add rdx, rdi
    rdx = v13411;

    // 0x180c44ca9: add rdx, rcx
    rdx = v13419;

    // 0x180c44cac: mov rax, qword ptr [rbp - 0x78]
    rax = v10340;

    // 0x180c44cb0: mov rdi, qword ptr [rbp - 0x20]
    rdi = v9198;

    // 0x180c44cba: mov r8, rax
    r8 = v13439;

    // 0x180c44cca: add rdx, r10
    rdx = v13454;

    // 0x180c44cd4: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v9654;

    // 0x180c44cdb: sub r15, rcx
    r15 = v12772;

    // 0x180c44cde: mov rbx, r8
    rbx = v13450;

    // 0x180c44ce1: mov r10, r8
    r10 = v13450;

    // 0x180c44ce8: or rbx, r11
    rbx = v13362;

    // 0x180c44ceb: mov r11, rbx
    r11 = v13506;

    // 0x180c44cee: mov r12, rbx
    r12 = v13506;

    // 0x180c44cf8: mov rbx, qword ptr [rbp - 0x48]
    rbx = v12929;

    // 0x180c44cfc: or r11, rbx
    r11 = v13528;

    // 0x180c44cff: mov r8, qword ptr [rbp - 0x18]
    r8 = v12711;

    // 0x180c44d03: or r11, r8
    r11 = v13537;

    // 0x180c44d0e: add r15, rcx
    r15 = v13481;

    // 0x180c44d11: mov r11, qword ptr [rbp - 0xe8]
    r11 = v9097;

    // 0x180c44d1f: and r9d, esi
    r9 = t82;

    // 0x180c44d22: mov rcx, rdi
    rcx = v13437;

    // 0x180c44d2b: mov rax, qword ptr [rbp - 0x50]
    rax = v10220;

    // 0x180c44d65: mov rcx, qword ptr [rbp - 0x128]
    rcx = v9166;

    // 0x180c44d6c: or rcx, rsi
    rcx = v13711;

    // 0x180c44d6f: or rcx, rax
    rcx = v13713;

    // 0x180c44d72: or rcx, rdx
    rcx = v13720;

    // 0x180c44d7f: imul rsi, rcx
    rsi = v13734;

    // 0x180c44d83: mov rax, rcx
    rax = v13727;

    // 0x180c44d90: mul rcx
    rax = v13742;

    // 0x180c44d93: mov rcx, rax
    rcx = v13744;

    // 0x180c44d96: add rdx, rsi
    rdx = v13736;

    // 0x180c44db3: mov rdx, qword ptr [rbp - 0x118]
    rdx = v9468;

    // 0x180c44dbe: mov rax, rcx
    rax = v13761;

    // 0x180c44dc4: mov rdi, qword ptr [rbp - 0x120]
    rdi = v9455;

    // 0x180c44dcf: add rdx, rdi
    rdx = v13794;

    // 0x180c44dd2: add rdx, rsi
    rdx = v13781;

    // 0x180c44dd5: mov r10, r11
    r10 = v13569;

    // 0x180c44de4: mov rdx, rcx
    rdx = v13827;

    // 0x180c44de7: or rdx, rsi
    rdx = v13829;

    // 0x180c44ded: add rdx, rcx
    rdx = v13840;

    // 0x180c44df7: lea rdi, [rcx + rsi]
    rdi = v13829;

    // 0x180c44e1d: or rdx, r9
    rdx = v13899;

    // 0x180c44e20: mov r11, qword ptr [rbp - 0x70]
    r11 = v9639;

    // 0x180c44e27: mov rcx, rdi
    rcx = v13924;

    // 0x180c44e2a: or rcx, rsi
    rcx = v13829;

    // 0x180c44e2d: add rsi, rdi
    rsi = v13829;

    // 0x180c44e33: add rcx, rdi
    rcx = v13943;

    // 0x180c44e59: or rcx, r9
    rcx = v14011;

    // 0x180c44e5c: sub rcx, rdx
    rcx = v14025;

    // 0x180c44e64: add rcx, rdx
    rcx = v13915;

    // 0x180c44e67: mov rdx, r8
    rdx = v13537;

    // 0x180c44e6a: mov r15, qword ptr [rbp - 0x10]
    r15 = v10862;

    // 0x180c44e6e: or rdx, r15
    rdx = v14054;

    // 0x180c44e7b: mov rsi, qword ptr [rbp - 0x130]
    rsi = v9481;

    // 0x180c44e82: imul rax, rsi
    rax = t83;

    // 0x180c44e86: sub rsi, rcx
    rsi = v14065;

    // 0x180c44e89: mov r9, rsi
    r9 = v14071;

    // 0x180c44e8c: imul r9, rdx
    r9 = v14079;

    // 0x180c44e90: sub rax, rcx
    rax = v14067;

    // 0x180c44e93: sub rax, r9
    rax = t84;

    // 0x180c44e96: sub rsi, r9
    rsi = t85;

    // 0x180c44e99: add r9, rcx
    r9 = v14081;

    // 0x180c44ea0: sub rsi, rax
    rsi = v14101;

    // 0x180c44ea3: add r9, rax
    r9 = v14109;

    // 0x180c44eb4: mov rdi, r11
    rdi = v13922;

    // 0x180c44eb7: mov rax, r11
    rax = v13922;

    // 0x180c44eba: xor rax, r8
    rax = v14141;

    // 0x180c44ec1: mov rbx, rax
    rbx = v14154;

    // 0x180c44ece: add r9, rsi
    r9 = v14129;

    // 0x180c44ed5: mov r14, rax
    r14 = v14154;

    // 0x180c44ef9: mov rbx, rdi
    rbx = v14143;

    // 0x180c44efc: xor rbx, r12
    rbx = v14217;

    // 0x180c44f03: mov rdi, rbx
    rdi = v14228;

    // 0x180c44f1c: mov r9, rbx
    r9 = v14228;

    // 0x180c44f50: mov r11, qword ptr [rbp - 0x138]
    r11 = v9533;

    // 0x180c44f57: xor rsi, r11
    rsi = t86;

    // 0x180c44f5a: mov rax, rcx
    rax = v14311;

    // 0x180c44f5d: mov r12, r13
    r12 = v13906;

    // 0x180c44f63: mov r8, qword ptr [rbp - 0x80]
    r8 = v9278;

    // 0x180c44f80: sub rdi, rsi
    rdi = t87;

    // 0x180c44f83: add rdi, rcx
    rdi = t88;

    // 0x180c44f86: mov rbx, r15
    rbx = v14054;

    // 0x180c44f89: imul rdi, r15
    rdi = v14395;

    // 0x180c44f8d: mov rcx, qword ptr [rbp - 0x140]
    rcx = v9507;

    // 0x180c44f94: sub rcx, rsi
    rcx = t89;

    // 0x180c44f97: sub rcx, rdi
    rcx = t90;

    // 0x180c44f9f: add rcx, rdi
    rcx = v14405;

    // 0x180c44fa2: add rcx, rsi
    rcx = t91;

    // 0x180c44fa9: mov r14, r10
    r14 = v13814;

    // 0x180c44fac: mov rax, qword ptr [rbp - 0x108]
    rax = v11235;

    // 0x180c44fba: mov rcx, qword ptr [rbp - 0x110]
    rcx = v11254;

    // 0x180c44fc4: mov r10, qword ptr [rbp - 0xf0]
    r10 = v11316;

    // 0x180c44fd6: or r10, rax
    r10 = v14470;

    // 0x180c44fd9: mov r13, qword ptr [rbp - 0x100]
    r13 = v11349;

    // 0x180c44fe4: or r13, rcx
    r13 = v14477;

    // 0x180c45001: mov rax, rdi
    rax = v14538;

    // 0x180c45004: mov r8, r11
    r8 = v14319;

    // 0x180c45007: and rax, r11
    rax = t92;

    // 0x180c4500a: mov rcx, qword ptr [rbp - 0x60]
    rcx = v13693;

    // 0x180c4500e: lea rsi, [rcx + rax*2]
    rsi = t93;

    // 0x180c45012: lea rax, [rdi + r11]
    rax = t94;

    // 0x180c45016: mov rcx, rax
    rcx = v14561;

    // 0x180c45019: sub rax, rsi
    rax = t95;

    // 0x180c4501c: mov r9, r11
    r9 = v14319;

    // 0x180c4501f: shr r8, 0x22
    r8 = t96;

    // 0x180c45023: mov rsi, rdi
    rsi = v14538;

    // 0x180c4502a: and r8d, edi
    r8 = t97;

    // 0x180c45030: mov r15, qword ptr [rbp - 0x68]
    r15 = v11725;

    // 0x180c45034: imul r13, r15
    r13 = v14599;

    // 0x180c45038: and r11, r12
    r11 = t98;

    // 0x180c4503b: and rcx, r12
    rcx = t99;

    // 0x180c4503e: shr r9, 0x23
    r9 = t100;

    // 0x180c45049: adc esi, r9d
    rsi = t101;

    // 0x180c4504c: and rax, r12
    rax = t102;

    // 0x180c45052: sbb esi, r8d
    rsi = t103;

    // 0x180c45058: shl rsi, 0x23
    rsi = t104;

    // 0x180c4505c: sub rax, r13
    rax = v14658;

    // 0x180c4505f: add rax, rsi
    rax = t105;

    // 0x180c45062: imul rax, rbx
    rax = v14705;

    // 0x180c45070: mov rcx, qword ptr [rbp - 0x148]
    rcx = v9520;

    // 0x180c45077: imul rsi, rcx
    rsi = t106;

    // 0x180c4507b: sub rcx, r13
    rcx = v14719;

    // 0x180c4507e: sub rcx, rax
    rcx = t107;

    // 0x180c45081: sub rsi, r13
    rsi = v14721;

    // 0x180c45084: sub rsi, rax
    rsi = t108;

    // 0x180c45087: add rax, r13
    rax = v14713;

    // 0x180c4508a: mov rdi, rcx
    rdi = v14733;

    // 0x180c45092: sub rsi, rdi
    rsi = v14749;

    // 0x180c45095: sub rcx, rdi
    rcx = v14733;

    // 0x180c45098: add rax, rdi
    rax = v14757;

    // 0x180c4509b: mov r9, qword ptr [rbp - 0x48]
    r9 = v12929;

    // 0x180c450a3: sub rcx, rsi
    rcx = v14779;

    // 0x180c450a6: add rax, rsi
    rax = v14787;

    // 0x180c450a9: mov r11, qword ptr [rbp - 0x98]
    r11 = v13506;

    // 0x180c450b4: add rax, rcx
    rax = v14809;

    // 0x180c450b7: mov rcx, qword ptr [rbp - 0x58]
    rcx = v9138;

    // 0x180c450bb: mov r10, qword ptr [rbp - 0x20]
    r10 = v9198;

    // 0x180c450c8: mov r13, qword ptr [rbp - 0x38]
    r13 = v13187;

    // 0x180c450cc: mov rsi, r13
    rsi = v14857;

    // 0x180c450d2: mov r8, qword ptr [rbp - 0x70]
    r8 = v9639;

    // 0x180c450d6: mov rdi, r8
    rdi = v14868;

    // 0x180c450e3: sub rdi, rsi
    rdi = v14872;

    // 0x180c450ea: add rdi, rsi
    rdi = v14861;

    // 0x180c450ed: mov rcx, r8
    rcx = v14868;

    // 0x180c450f0: sub rcx, rdi
    rcx = v14910;

    // 0x180c450f7: mov rax, qword ptr [rbp - 0x150]
    rax = v9546;

    // 0x180c450fe: sub rax, rdi
    rax = v14924;

    // 0x180c45101: sub rax, rcx
    rax = v14926;

    // 0x180c45109: add rcx, rdi
    rcx = v14902;

    // 0x180c4510c: add rcx, rax
    rcx = v14942;

    // 0x180c45120: mov rcx, qword ptr [rbp - 0x158]
    rcx = v9559;

    // 0x180c45127: imul rax, rcx
    rax = t109;

    // 0x180c4512b: mov rsi, qword ptr [rbp - 0x178]
    rsi = v9222;

    // 0x180c45132: add rcx, rsi
    rcx = t110;

    // 0x180c45135: add rax, rsi
    rax = t111;

    // 0x180c45138: imul rdx, rcx
    rdx = v14983;

    // 0x180c4513c: sub rax, rdx
    rax = t112;

    // 0x180c45143: mov r15, r9
    r15 = v14795;

    // 0x180c45146: sub rcx, rdx
    rcx = t113;

    // 0x180c45149: sub rcx, rax
    rcx = v15017;

    // 0x180c45150: add rdx, qword ptr [rbp - 0x160]
    rdx = t114;

    // 0x180c45157: add rdx, rax
    rdx = v15037;

    // 0x180c4515a: add rdx, rcx
    rdx = v15045;

    // 0x180c4516e: mov r12, qword ptr [rbp - 0x168]
    r12 = v9585;

    // 0x180c45183: mov rax, r12
    rax = v15074;

    // 0x180c45189: mov r11, rax
    r11 = v15084;

    // 0x180c4518c: add rdx, rcx
    rdx = v15076;

    // 0x180c4518f: mov rbx, qword ptr [rbp - 0x170]
    rbx = v9572;

    // 0x180c4519a: add r9, rdx
    r9 = v15091;

    // 0x180c4519d: mov rsi, r10
    rsi = v14835;

    // 0x180c451b2: mov rax, r10
    rax = v15126;

    // 0x180c451b8: mov rcx, rax
    rcx = v15134;

    // 0x180c451c9: add rdx, rax
    rdx = v15143;

    // 0x180c451d4: add rdi, rdx
    rdi = v15147;

    // 0x180c451d7: add rcx, r11
    rcx = v15089;

    // 0x180c451e7: mov rax, r12
    rax = v15074;

    // 0x180c451ed: mov r11, rax
    r11 = v15191;

    // 0x180c451fe: add rdx, rax
    rdx = v15200;

    // 0x180c45201: mov rax, rbx
    rax = v15099;

    // 0x180c45208: add rax, rdx
    rax = v15204;

    // 0x180c4520b: mov r12, rax
    r12 = v15218;

    // 0x180c45226: mov rax, r10
    rax = v15126;

    // 0x180c4522c: mov r9, rax
    r9 = v15238;

    // 0x180c4522f: add rdx, r8
    rdx = v15230;

    // 0x180c45236: add rsi, rdx
    rsi = v15245;

    // 0x180c45239: add r9, r11
    r9 = v15196;

    // 0x180c4523f: mov r8, qword ptr [rbp - 0x50]
    r8 = v13673;

    // 0x180c45243: or r8, qword ptr [rbp - 0xa8]
    r8 = v13655;

    // 0x180c4524e: mov rax, r8
    rax = v15283;

    // 0x180c45258: or rdx, rsi
    rdx = v15308;

    // 0x180c4525b: add rax, rcx
    rax = v15171;

    // 0x180c4526f: mov r12, r14
    r12 = v14458;

    // 0x180c4527c: mov rdi, qword ptr [rbp - 0x180]
    rdi = v9598;

    // 0x180c45287: mov rdx, r15
    rdx = v15015;

    // 0x180c4529c: add rax, rcx
    rax = v15363;

    // 0x180c452c3: add rcx, rsi
    rcx = v15389;

    // 0x180c452c6: add rdi, rsi
    rdi = v15389;

    // 0x180c452d3: mov r9, r13
    r9 = v14857;

    // 0x180c452da: mov rsi, qword ptr [rbp - 0x80]
    rsi = v9278;

    // 0x180c452e2: add r9, rdi
    r9 = v15413;

    // 0x180c452e5: add rsi, rdi
    rsi = v15431;

    // 0x180c452e8: mov rdi, qword ptr [rbp - 0x40]
    rdi = v13351;

    // 0x180c452f0: add rax, rcx
    rax = v15453;

    // 0x180c452f3: sub r9, rcx
    r9 = v15435;

    // 0x180c452f6: sub rsi, rcx
    rsi = v15443;

    // 0x180c452f9: mov r13, qword ptr [rbp - 0x78]
    r13 = v13450;

    // 0x180c45301: add rax, r9
    rax = v15483;

    // 0x180c45304: sub rsi, r9
    rsi = v15473;

    // 0x180c4531c: add rcx, rax
    rcx = v15487;

    // 0x180c45334: mov rdx, qword ptr [rbp - 0x188]
    rdx = v9600;

    // 0x180c4533b: imul rcx, rdx
    rcx = t115;

    // 0x180c4533f: mov rsi, rdi
    rsi = v15451;

    // 0x180c45342: or rsi, r15
    rsi = v15015;

    // 0x180c45349: mov rdi, rdx
    rdi = v15540;

    // 0x180c4535a: add rdx, rcx
    rdx = v15542;

    // 0x180c45367: imul rcx, rdi
    rcx = t116;

    // 0x180c4536f: add rsi, rcx
    rsi = v15577;

    // 0x180c45376: add rsi, rdx
    rsi = v15567;

    // 0x180c45383: mov r14, qword ptr [rbp - 0x190]
    r14 = v9626;

    // 0x180c45398: mov rax, r14
    rax = v15607;

    // 0x180c4539e: mov r9, rax
    r9 = v15617;

    // 0x180c453a1: add rdx, rcx
    rdx = v15609;

    // 0x180c453a4: mov rbx, qword ptr [rbp - 0x198]
    rbx = v9613;

    // 0x180c453af: add rdi, rdx
    rdi = v15624;

    // 0x180c453b2: mov r15, qword ptr [rbp - 0x20]
    r15 = v14835;

    // 0x180c453b6: mov r10, r15
    r10 = v15646;

    // 0x180c453d5: mov rax, r15
    rax = v15650;

    // 0x180c453db: mov rcx, rax
    rcx = v15664;

    // 0x180c453de: add rdx, r8
    rdx = v15656;

    // 0x180c453e9: add r11, rdx
    r11 = v15671;

    // 0x180c453ec: add rcx, r9
    rcx = v15622;

    // 0x180c45412: mov rax, r14
    rax = v15607;

    // 0x180c45418: mov rdi, rax
    rdi = v15732;

    // 0x180c4541b: add rdx, rsi
    rdx = v15724;

    // 0x180c4541e: mov rax, rbx
    rax = v15632;

    // 0x180c45425: add rax, rdx
    rax = v15739;

    // 0x180c45428: mov rbx, rax
    rbx = v15753;

    // 0x180c45443: mov rax, r15
    rax = v15650;

    // 0x180c45449: mov rsi, rax
    rsi = v15773;

    // 0x180c4544c: add rdx, r8
    rdx = v15765;

    // 0x180c45453: add r10, rdx
    r10 = v15780;

    // 0x180c45456: add rsi, rdi
    rsi = v15737;

    // 0x180c4545c: mov rax, qword ptr [rbp - 0x50]
    rax = v15283;

    // 0x180c45467: or rdx, r10
    rdx = v15818;

    // 0x180c4546a: add rax, rcx
    rax = v15695;

    // 0x180c4548a: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v12742;

    // 0x180c45494: mov r9, qword ptr [rbp - 0x48]
    r9 = v12929;

    // 0x180c4549c: add rax, rcx
    rax = v15874;

    // 0x180c454b0: mov rdx, rax
    rdx = v15890;

    // 0x180c454b6: mov rsi, rdx
    rsi = v15910;

    // 0x180c454b9: mov rdi, qword ptr [rbp - 0xc0]
    rdi = v9409;

    // 0x180c454d7: mov r8, qword ptr [rbp - 0x40]
    r8 = v13351;

    // 0x180c454df: sub rdx, rcx
    rdx = v15910;

    // 0x180c454e8: add rax, rcx
    rax = v15970;

    // 0x180c454fc: add rcx, rsi
    rcx = v15988;

    // 0x180c45514: add rax, qword ptr [rbp - 0x28]
    rax = t117;

    // 0x180c4552a: mov rdx, qword ptr [rbp - 0x10]
    rdx = v10862;

    // 0x180c4552e: imul rax, rdx
    rax = v16048;

    // 0x180c4553c: imul rcx, rdx
    rcx = v16056;

    // 0x180c45552: sub rcx, rdx
    rcx = v16058;

    // 0x180c45566: sub rcx, rsi
    rcx = v16076;

    // 0x180c45581: sub rcx, rdi
    rcx = v16098;

    // 0x180c4559c: add rax, rdx
    rax = v16150;

    // 0x180c4559f: add rax, rsi
    rax = v16158;

    // 0x180c455a2: add rax, rdi
    rax = v16166;

    // 0x180c455a5: add rax, r8
    rax = v16174;

    // 0x180c455c3: pop rbp
    rbp = v9107;

    // 0x180400018: mov rsp, r12
    rsp = v15357;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v13561;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v14171;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v14439;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v14823;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v7922;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v14954;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v8067;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v8098;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v15053;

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
    rax = v15517;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v15597;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x18006d77f: mov rsi, rcx
    rsi = v16248;

    // 0x18006d796: mov r8, rdx
    r8 = v16250;

    // 0x18006d799: imul r8, rax
    r8 = t118;

    // 0x18006d79d: mov r15, r8
    r15 = v16412;

    // 0x18006d7a0: shr r15, 0x20
    r15 = t119;

    // 0x18006d7a4: mov rcx, r8
    rcx = v16412;

    // 0x18006d7a7: shr rcx, 0x3c
    rcx = t120;

    // 0x18006d7ab: shr r15, cl
    r15 = t121;

    // 0x18006d7ae: xor r15, r8
    r15 = t122;

    // 0x18006d7b1: imul r15, rax
    r15 = t123;

    // 0x18006d7b5: xor r15, rdx
    r15 = t124;

    // 0x18006d7d3: imul rax, r15
    rax = t125;

    // 0x18006d7e1: xor rdi, rdx
    rdi = t126;

    // 0x18006d7e4: xor rdi, rax
    rdi = t127;

    // 0x18006d7f1: imul rax, r15
    rax = t128;

    // 0x18006d7ff: xor rbx, rax
    rbx = t129;

    // 0x18006d83f: and r8d, 0x1ff
    r8 = 0x0;

    // 0x18006d846: shr r9, 9
    r9 = 0x0;

    // 0x18006d84a: imul r15, r14
    r15 = t130;

    // 0x18006d855: sub rax, r15
    rax = t131;

    // 0x18006d858: mov rcx, rdi
    rcx = v16491;

    // 0x18006d85b: mov rdx, rbx
    rdx = v16506;

    // 0x18006d862: pop rbx
    rbx = v16268;

    // 0x18006d863: pop rdi
    rdi = v16234;

    // 0x18006d864: pop rsi
    rsi = v16276;

    // 0x18006d865: pop r12
    r12 = v16270;

    // 0x18006d867: pop r13
    r13 = v16280;

    // 0x18006d869: pop r14
    r14 = v16260;

    // 0x18006d86b: pop r15
    r15 = v16256;
    rsp = 0x7fff001feff8;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t132;
    *(uint8_t*)0x7fff001fee4e = t133;
    *(uint8_t*)0x7fff001fee4d = t134;
    *(uint8_t*)0x7fff001fee4c = t135;
    *(uint8_t*)0x7fff001fee4b = t136;
    *(uint8_t*)0x7fff001fee4a = t137;
    *(uint8_t*)0x7fff001fee49 = t138;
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
    *(uint8_t*)0x7fff001fee7f = t139;
    *(uint8_t*)0x7fff001fee7e = t140;
    *(uint8_t*)0x7fff001fee7d = t141;
    *(uint8_t*)0x7fff001fee7c = t142;
    *(uint8_t*)0x7fff001fee7b = t143;
    *(uint8_t*)0x7fff001fee7a = t144;
    *(uint8_t*)0x7fff001fee79 = t145;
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
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t146;
    *(uint8_t*)0x7fff001fee26 = t147;
    *(uint8_t*)0x7fff001fee25 = t148;
    *(uint8_t*)0x7fff001fee24 = t149;
    *(uint8_t*)0x7fff001fee23 = t150;
    *(uint8_t*)0x7fff001fee22 = t151;
    *(uint8_t*)0x7fff001fee21 = t152;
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
    *(uint8_t*)0x7fff001feebf = t153;
    *(uint8_t*)0x7fff001feebe = t154;
    *(uint8_t*)0x7fff001feebd = t155;
    *(uint8_t*)0x7fff001feebc = t156;
    *(uint8_t*)0x7fff001feebb = t157;
    *(uint8_t*)0x7fff001feeba = t158;
    *(uint8_t*)0x7fff001feeb9 = t159;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t160;
    *(uint8_t*)0x7fff001feec6 = t161;
    *(uint8_t*)0x7fff001feec5 = t162;
    *(uint8_t*)0x7fff001feec4 = t163;
    *(uint8_t*)0x7fff001feec3 = t164;
    *(uint8_t*)0x7fff001feec2 = t165;
    *(uint8_t*)0x7fff001feec1 = t166;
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
    *(uint8_t*)0x7fff001feee7 = t167;
    *(uint8_t*)0x7fff001feee6 = t168;
    *(uint8_t*)0x7fff001feee5 = t169;
    *(uint8_t*)0x7fff001feee4 = t170;
    *(uint8_t*)0x7fff001feee3 = t171;
    *(uint8_t*)0x7fff001feee2 = t172;
    *(uint8_t*)0x7fff001feee1 = t173;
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
    *(uint8_t*)0x7fff001feeff = t174;
    *(uint8_t*)0x7fff001feefe = t175;
    *(uint8_t*)0x7fff001feefd = t176;
    *(uint8_t*)0x7fff001feefc = t177;
    *(uint8_t*)0x7fff001feefb = t178;
    *(uint8_t*)0x7fff001feefa = t179;
    *(uint8_t*)0x7fff001feef9 = t180;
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
    *(uint8_t*)0x7fff001fef0f = t181;
    *(uint8_t*)0x7fff001fef0e = t182;
    *(uint8_t*)0x7fff001fef0d = t183;
    *(uint8_t*)0x7fff001fef0c = t184;
    *(uint8_t*)0x7fff001fef0b = t185;
    *(uint8_t*)0x7fff001fef0a = t186;
    *(uint8_t*)0x7fff001fef09 = t187;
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
    *(uint8_t*)0x7fff001fef37 = t188;
    *(uint8_t*)0x7fff001fef36 = t189;
    *(uint8_t*)0x7fff001fef35 = t190;
    *(uint8_t*)0x7fff001fef34 = t191;
    *(uint8_t*)0x7fff001fef33 = t192;
    *(uint8_t*)0x7fff001fef32 = t193;
    *(uint8_t*)0x7fff001fef31 = t194;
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
    *(uint8_t*)0x7fff001fef67 = t195;
    *(uint8_t*)0x7fff001fef66 = t196;
    *(uint8_t*)0x7fff001fef65 = t197;
    *(uint8_t*)0x7fff001fef64 = t198;
    *(uint8_t*)0x7fff001fef63 = t199;
    *(uint8_t*)0x7fff001fef62 = t200;
    *(uint8_t*)0x7fff001fef61 = t201;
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
    *(uint8_t*)0x7fff001fef7f = t202;
    *(uint8_t*)0x7fff001fef7e = t203;
    *(uint8_t*)0x7fff001fef7d = t204;
    *(uint8_t*)0x7fff001fef7c = t205;
    *(uint8_t*)0x7fff001fef7b = t206;
    *(uint8_t*)0x7fff001fef7a = t207;
    *(uint8_t*)0x7fff001fef79 = t208;
    *(uint64_t*)0x7fff001fef78 = v2053;

    // 0x180390208: movups xmmword ptr [rsp + 0x148], xmm1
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
    *(uint8_t*)0x7fff001fefbf = t209;
    *(uint8_t*)0x7fff001fefbe = t210;
    *(uint8_t*)0x7fff001fefbd = t211;
    *(uint8_t*)0x7fff001fefbc = t212;
    *(uint8_t*)0x7fff001fefbb = t213;
    *(uint8_t*)0x7fff001fefba = t214;
    *(uint8_t*)0x7fff001fefb9 = t215;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x18039a202: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x180ccd0b8: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x180ccd0c9: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x18107b109: push rbp
    *(uint8_t*)0x7fff001fee37 = t209;
    *(uint8_t*)0x7fff001fee36 = t210;
    *(uint8_t*)0x7fff001fee35 = t211;
    *(uint8_t*)0x7fff001fee34 = t212;
    *(uint8_t*)0x7fff001fee33 = t213;
    *(uint8_t*)0x7fff001fee32 = t214;
    *(uint8_t*)0x7fff001fee31 = t215;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x18107b118: mov qword ptr [rbp - 0xa0], rax
    *(uint64_t*)0x7fff001fed90 = v2792;

    // 0x18107b124: mov qword ptr [rbp - 0x128], rdi
    *(uint8_t*)0x7fff001fed0f = t216;
    *(uint8_t*)0x7fff001fed0e = t217;
    *(uint8_t*)0x7fff001fed0d = t218;
    *(uint8_t*)0x7fff001fed0c = t219;
    *(uint8_t*)0x7fff001fed0b = t220;
    *(uint8_t*)0x7fff001fed0a = t221;
    *(uint8_t*)0x7fff001fed09 = t222;
    *(uint64_t*)0x7fff001fed08 = v2805;

    // 0x18107b130: mov qword ptr [rbp - 0x178], rax
    *(uint64_t*)0x7fff001fecb8 = v2818;

    // 0x18107b156: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0xd4320d1b3b67641d;

    // 0x18107b159: setb byte ptr [rbp - 4]
    *(uint8_t*)0x7fff001fee2c = 0x1;

    // 0x18107b169: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0xd4320d1b3b67641e;

    // 0x18107b19c: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t223;
    *(uint8_t*)0x7fff001fee06 = t224;
    *(uint8_t*)0x7fff001fee05 = t225;
    *(uint8_t*)0x7fff001fee04 = t226;
    *(uint8_t*)0x7fff001fee03 = t227;
    *(uint8_t*)0x7fff001fee02 = t228;
    *(uint8_t*)0x7fff001fee01 = t229;
    *(uint64_t*)0x7fff001fee00 = v2909;

    // 0x18107b1a4: mov qword ptr [rbp - 0x38], r10
    *(uint64_t*)0x7fff001fedf8 = v2875;

    // 0x18107b1ab: mov qword ptr [rbp - 0x10], r14
    *(uint64_t*)0x7fff001fee20 = v2877;

    // 0x18107b1ba: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = t230;
    *(uint8_t*)0x7fff001fed06 = t231;
    *(uint8_t*)0x7fff001fed05 = t232;
    *(uint8_t*)0x7fff001fed04 = t233;
    *(uint8_t*)0x7fff001fed03 = t234;
    *(uint8_t*)0x7fff001fed02 = t235;
    *(uint8_t*)0x7fff001fed01 = t236;
    *(uint64_t*)0x7fff001fed00 = v2964;

    // 0x18107b1c9: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t237;
    *(uint8_t*)0x7fff001fee1e = t238;
    *(uint8_t*)0x7fff001fee1d = t239;
    *(uint8_t*)0x7fff001fee1c = t240;
    *(uint8_t*)0x7fff001fee1b = t241;
    *(uint8_t*)0x7fff001fee1a = t242;
    *(uint8_t*)0x7fff001fee19 = t243;
    *(uint64_t*)0x7fff001fee18 = v2977;

    // 0x18107b1d5: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = t244;
    *(uint8_t*)0x7fff001fecf6 = t245;
    *(uint8_t*)0x7fff001fecf5 = t246;
    *(uint8_t*)0x7fff001fecf4 = t247;
    *(uint8_t*)0x7fff001fecf3 = t248;
    *(uint8_t*)0x7fff001fecf2 = t249;
    *(uint8_t*)0x7fff001fecf1 = t250;
    *(uint64_t*)0x7fff001fecf0 = v2990;

    // 0x18107b1e4: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = t251;
    *(uint8_t*)0x7fff001fecee = t252;
    *(uint8_t*)0x7fff001feced = t253;
    *(uint8_t*)0x7fff001fecec = t254;
    *(uint8_t*)0x7fff001feceb = t255;
    *(uint8_t*)0x7fff001fecea = t256;
    *(uint8_t*)0x7fff001fece9 = t257;
    *(uint64_t*)0x7fff001fece8 = v3003;

    // 0x18107b1f3: mov qword ptr [rbp - 0x150], rcx
    *(uint64_t*)0x7fff001fece0 = v3016;

    // 0x18107b202: mov qword ptr [rbp - 0x160], rcx
    *(uint64_t*)0x7fff001fecd0 = v3029;

    // 0x18107b211: mov qword ptr [rbp - 0x158], rcx
    *(uint64_t*)0x7fff001fecd8 = v3042;

    // 0x18107b220: mov qword ptr [rbp - 0x98], rdx
    *(uint64_t*)0x7fff001fed98 = v3055;

    // 0x18107b22f: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = t258;
    *(uint8_t*)0x7fff001feda6 = t259;
    *(uint8_t*)0x7fff001feda5 = t260;
    *(uint8_t*)0x7fff001feda4 = t261;
    *(uint8_t*)0x7fff001feda3 = t262;
    *(uint8_t*)0x7fff001feda2 = t263;
    *(uint8_t*)0x7fff001feda1 = t264;
    *(uint64_t*)0x7fff001feda0 = v3068;

    // 0x18107b23e: mov qword ptr [rbp - 0x170], rcx
    *(uint64_t*)0x7fff001fecc0 = v3081;

    // 0x18107b24d: mov qword ptr [rbp - 0x168], rcx
    *(uint64_t*)0x7fff001fecc8 = v3094;

    // 0x18107b25e: mov dword ptr [rcx + rax], edx
    *(uint8_t*)0x7fff001ff2c3 = 0x0;
    *(uint8_t*)0x7fff001ff2c2 = 0x0;
    *(uint8_t*)0x7fff001ff2c1 = 0x0;
    *(uint8_t*)0x7fff001ff2c0 = 0x0;
    *(uint32_t*)0x7fff001ff2c0 = 0x0;

    // 0x18107b2ed: mov qword ptr [rbp - 0x138], r12
    *(uint64_t*)0x7fff001fecf8 = v2673;

    // 0x18107b345: setne byte ptr [rbp - 3]
    *(uint8_t*)0x7fff001fee2d = 0x0;

    // 0x18107b383: mov qword ptr [rbp - 0x58], rdi
    *(uint64_t*)0x7fff001fedd8 = v3294;

    // 0x18107b394: setne byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x18107b3dd: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18107b425: mov dword ptr [rax + r10], ecx
    *(uint8_t*)0x7fff001fed8b = t265;
    *(uint8_t*)0x7fff001fed8a = t266;
    *(uint8_t*)0x7fff001fed89 = t267;
    *(uint32_t*)0x7fff001fed88 = t268;

    // 0x18107b46c: mov qword ptr [rcx + rax], rdx
    *(uint8_t*)0x7fff001fed8f = t269;
    *(uint8_t*)0x7fff001fed8e = t270;
    *(uint8_t*)0x7fff001fed8d = t271;
    *(uint8_t*)0x7fff001fed8c = t272;
    *(uint8_t*)0x7fff001fed8b = t273;
    *(uint8_t*)0x7fff001fed8a = t274;
    *(uint8_t*)0x7fff001fed89 = t275;
    *(uint64_t*)0x7fff001fed88 = v3693;

    // 0x18107b4c9: mov qword ptr [rcx + rax], rdx
    *(uint64_t*)0x7fff001fed88 = v3786;

    // 0x18107b526: mov qword ptr [rcx + rax], rdx
    *(uint64_t*)0x7fff001fed88 = v3887;

    // 0x18107b583: mov qword ptr [rcx + rax], rdx
    *(uint64_t*)0x7fff001fed88 = v3988;

    // 0x18107b5e3: mov qword ptr [rcx + rax], rdx
    *(uint64_t*)0x7fff001fed88 = v4091;

    // 0x18107b608: mov qword ptr [rbp - 0x28], r11
    *(uint64_t*)0x7fff001fee08 = v3328;

    // 0x18107b616: mov qword ptr [rbp - 0x40], r15
    *(uint64_t*)0x7fff001fedf0 = v3561;

    // 0x18107b651: mov qword ptr [rcx + rax], rdx
    *(uint64_t*)0x7fff001fed88 = v4220;

    // 0x18107b662: mov qword ptr [rbp - 0x60], rbx
    *(uint64_t*)0x7fff001fedd0 = v3362;

    // 0x18107b66c: cmp eax, 0x19
    *(bytes<0>*)<sym> = 0x0;

    // 0x18107b688: test ecx, 0x3ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18107b6d8: mov qword ptr [rbp - 0x68], rsi
    *(uint64_t*)0x7fff001fedc8 = v2831;

    // 0x18107b76e: mov qword ptr [rbp - 0x120], rcx
    *(uint64_t*)0x7fff001fed10 = v4586;

    // 0x18107b788: mov qword ptr [rbp - 0xf0], r12
    *(uint64_t*)0x7fff001fed40 = v4471;

    // 0x18107b7bb: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v4531;

    // 0x18107b7ce: mov qword ptr [rbp - 0x110], rsi
    *(uint64_t*)0x7fff001fed20 = v4707;

    // 0x18107b7f7: mov dword ptr [rbp - 0x74], r12d
    *(uint32_t*)0x7fff001fedbc = 0x0;

    // 0x18107b81e: mov qword ptr [rbp - 0x108], rcx
    *(uint64_t*)0x7fff001fed28 = v4805;

    // 0x18107b82d: mov qword ptr [rbp - 0x118], rax
    *(uint64_t*)0x7fff001fed18 = v4825;

    // 0x18107b8a8: mov qword ptr [rax + r8], rcx
    *(uint64_t*)0x7fff001fed88 = v4962;

    // 0x18107b90e: mov qword ptr [rbp - 0x18], r10
    *(uint64_t*)0x7fff001fee18 = v4851;

    // 0x18107b95e: cmp esi, 8
    *(bytes<0>*)<sym> = 0x3e3c14f;

    // 0x18107b979: test eax, 0x3ffffff
    *(bytes<0>*)<sym> = 0x30e8b6c;

    // 0x18107ba4c: mov qword ptr [rbp - 0x100], r14
    *(uint64_t*)0x7fff001fed30 = v5487;

    // 0x18107ba78: mov qword ptr [rbp - 0xe8], rcx
    *(uint64_t*)0x7fff001fed48 = v5540;

    // 0x18107bac4: mov qword ptr [rbp - 0xe0], rax
    *(uint64_t*)0x7fff001fed50 = v5631;

    // 0x18107bb12: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x5190f074f2e42fa;

    // 0x18107bb1d: mov qword ptr [rbp - 0xd8], rdi
    *(uint64_t*)0x7fff001fed58 = v5741;

    // 0x18107bb2e: mov qword ptr [rbp - 0x88], rcx
    *(uint64_t*)0x7fff001feda8 = v5758;

    // 0x18107bb39: mov qword ptr [rbp - 0x10], r14
    *(uint64_t*)0x7fff001fee20 = v5776;

    // 0x18107bb5e: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v5739;

    // 0x18107bb6e: mov qword ptr [rbp - 0x80], rbx
    *(uint64_t*)0x7fff001fedb0 = v5169;

    // 0x18107bb79: test edi, 0x1fffff
    *(bytes<0>*)<sym> = 0x1c3eb1;

    // 0x18107bb86: cmp esi, r8d
    *(bytes<0>*)<sym> = 0x3c14f;

    // 0x18107bbbc: cmp ecx, r10d
    *(bytes<0>*)<sym> = 0x116d9f;

    // 0x18107bbc5: test esi, 0x1fffff
    *(bytes<0>*)<sym> = 0xe9261;

    // 0x18107bbdd: test edx, 0x1fffff
    *(bytes<0>*)<sym> = 0xe9260;

    // 0x18107bc2c: test ecx, 0x1fffff
    *(bytes<0>*)<sym> = 0x1248f1;

    // 0x18107bc40: cmp r13d, r9d
    *(bytes<0>*)<sym> = 0xdb70e;

    // 0x18107bc4c: test r12d, 0x1fffff
    *(bytes<0>*)<sym> = 0x1248f2;

    // 0x18107bcd4: mov qword ptr [rbp - 0xf8], r11
    *(uint64_t*)0x7fff001fed38 = v6407;

    // 0x18107bdb3: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18107bde8: mov qword ptr [rbp - 0xc8], r9
    *(uint64_t*)0x7fff001fed68 = v6730;

    // 0x18107be25: mov qword ptr [rbp - 0x58], rdi
    *(uint64_t*)0x7fff001fedd8 = v6791;

    // 0x18107be2d: mov qword ptr [rbp - 0xc0], r14
    *(uint64_t*)0x7fff001fed70 = v6809;

    // 0x18107be60: mov qword ptr [rbp - 0xb0], r9
    *(uint64_t*)0x7fff001fed80 = v6824;

    // 0x18107be7f: mov qword ptr [rbp - 0x50], r11
    *(uint64_t*)0x7fff001fede0 = v6902;

    // 0x18107be90: mov qword ptr [rbp - 0xb8], rax
    *(uint64_t*)0x7fff001fed78 = v6931;

    // 0x18107bf22: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v7102;

    // 0x18107bf39: cmp rsi, rax
    *(bytes<0>*)<sym> = 0xf4d6721ed38365bd;

    // 0x18107bf42: mov qword ptr [rbp - 0xd0], rcx
    *(uint64_t*)0x7fff001fed60 = v7148;

    // 0x18107bf8d: cmp r15, rax
    *(bytes<0>*)<sym> = 0x198fbb1eb2fe58c4;

    // 0x18107bf96: mov dword ptr [rbp - 0x70], ecx
    *(uint32_t*)0x7fff001fedc0 = 0x0;

    // 0x18107bfd7: cmp r13, rax
    *(bytes<0>*)<sym> = 0x59b03dc5118a768a;

    // 0x18107bfe0: mov dword ptr [rbp - 0x6c], ecx
    *(uint32_t*)0x7fff001fedc4 = 0x0;

    // 0x18107c01d: mov qword ptr [rbp - 0x48], r10
    *(uint64_t*)0x7fff001fede8 = v7423;

    // 0x18107c05c: mov qword ptr [rbp - 0x20], r15
    *(uint64_t*)0x7fff001fee10 = v7410;

    // 0x18107c074: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v7552;

    // 0x18107c1ae: mov qword ptr [rbp - 0x30], r15
    *(uint64_t*)0x7fff001fee00 = v7878;

    // 0x18107c207: mov qword ptr [r14], r8
    *(uint64_t*)0x7fff001fee40 = v7977;

    // 0x18107c20a: mov qword ptr [r14 + 8], r11
    *(uint8_t*)0x7fff001fee4f = t276;
    *(uint8_t*)0x7fff001fee4e = t277;
    *(uint8_t*)0x7fff001fee4d = t278;
    *(uint8_t*)0x7fff001fee4c = t279;
    *(uint8_t*)0x7fff001fee4b = t280;
    *(uint8_t*)0x7fff001fee4a = t281;
    *(uint8_t*)0x7fff001fee49 = t282;
    *(uint64_t*)0x7fff001fee48 = v7650;

    // 0x18107c20e: mov qword ptr [r14 + 0x78], rax
    *(uint8_t*)0x7fff001feebf = t283;
    *(uint8_t*)0x7fff001feebe = t284;
    *(uint8_t*)0x7fff001feebd = t285;
    *(uint8_t*)0x7fff001feebc = t286;
    *(uint8_t*)0x7fff001feebb = t287;
    *(uint8_t*)0x7fff001feeba = t288;
    *(uint8_t*)0x7fff001feeb9 = t289;
    *(uint64_t*)0x7fff001feeb8 = v7670;

    // 0x18107c212: mov qword ptr [r14 + 0x80], rdi
    *(uint8_t*)0x7fff001feec7 = t290;
    *(uint8_t*)0x7fff001feec6 = t291;
    *(uint8_t*)0x7fff001feec5 = t292;
    *(uint8_t*)0x7fff001feec4 = t293;
    *(uint8_t*)0x7fff001feec3 = t294;
    *(uint8_t*)0x7fff001feec2 = t295;
    *(uint8_t*)0x7fff001feec1 = t296;
    *(uint64_t*)0x7fff001feec0 = v7832;

    // 0x18107c219: mov qword ptr [r14 + 0xb8], r15
    *(uint8_t*)0x7fff001feeff = t297;
    *(uint8_t*)0x7fff001feefe = t298;
    *(uint8_t*)0x7fff001feefd = t299;
    *(uint8_t*)0x7fff001feefc = t300;
    *(uint8_t*)0x7fff001feefb = t301;
    *(uint8_t*)0x7fff001feefa = t302;
    *(uint8_t*)0x7fff001feef9 = t303;
    *(uint64_t*)0x7fff001feef8 = v7922;

    // 0x18107c23b: mov qword ptr [r14 + 0xf0], rbx
    *(uint8_t*)0x7fff001fef37 = t304;
    *(uint8_t*)0x7fff001fef36 = t305;
    *(uint8_t*)0x7fff001fef35 = t306;
    *(uint8_t*)0x7fff001fef34 = t307;
    *(uint8_t*)0x7fff001fef33 = t308;
    *(uint8_t*)0x7fff001fef32 = t309;
    *(uint8_t*)0x7fff001fef31 = t310;
    *(uint64_t*)0x7fff001fef30 = v8067;

    // 0x18107c2d6: mov qword ptr [r14 + 0xf8], rdi
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x60;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x4;
    *(uint64_t*)0x7fff001fef38 = v8098;

    // 0x18107c2fc: mov qword ptr [r14 + 0x148], rdx
    *(uint64_t*)0x7fff001fef88 = v8271;

    // 0x18107c303: mov qword ptr [r14 + 0x140], rax
    *(uint64_t*)0x7fff001fef80 = v8258;

    // 0x18107c366: mov qword ptr [r14 + 0x170], rsi
    *(uint64_t*)0x7fff001fefb0 = v8409;

    // 0x18107c3d9: mov qword ptr [r14 + 0x178], rdi
    *(uint8_t*)0x7fff001fefbf = t311;
    *(uint8_t*)0x7fff001fefbe = t312;
    *(uint8_t*)0x7fff001fefbd = t313;
    *(uint8_t*)0x7fff001fefbc = t314;
    *(uint8_t*)0x7fff001fefbb = t315;
    *(uint8_t*)0x7fff001fefba = t316;
    *(uint8_t*)0x7fff001fefb9 = t317;
    *(uint64_t*)0x7fff001fefb8 = v8478;

    // 0x18107c3ff: mov qword ptr [r14 + 0x188], rdx
    *(uint64_t*)0x7fff001fefc8 = v8565;

    // 0x18107c406: mov qword ptr [r14 + 0x180], rax
    *(uint64_t*)0x7fff001fefc0 = v8552;

    // 0x18107c4e1: mov qword ptr [r14 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v8829;

    // 0x18107c51d: mov qword ptr [r14 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v8896;

    // 0x180c43ece: push rbp
    *(uint8_t*)0x7fff001fee37 = t318;
    *(uint8_t*)0x7fff001fee36 = t319;
    *(uint8_t*)0x7fff001fee35 = t320;
    *(uint8_t*)0x7fff001fee34 = t321;
    *(uint8_t*)0x7fff001fee33 = t322;
    *(uint8_t*)0x7fff001fee32 = t323;
    *(uint8_t*)0x7fff001fee31 = t324;
    *(uint64_t*)0x7fff001fee30 = v9107;

    // 0x180c43f0a: cmp r13, rax
    *(bytes<0>*)<sym> = 0xe7ccda74090d899d;

    // 0x180c43f11: mov qword ptr [rbp - 0x128], rsi
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v9166;

    // 0x180c43f24: cmp r13, rax
    *(bytes<0>*)<sym> = 0xe7ccda74090d899e;

    // 0x180c43f47: mov qword ptr [rbp - 0x178], rsi
    *(uint8_t*)0x7fff001fecbf = 0xff;
    *(uint8_t*)0x7fff001fecbe = 0xff;
    *(uint8_t*)0x7fff001fecbd = 0x80;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0xff;
    *(uint8_t*)0x7fff001fecba = 0xe0;
    *(uint8_t*)0x7fff001fecb9 = 0xc;
    *(uint64_t*)0x7fff001fecb8 = v9222;

    // 0x180c43f5f: mov qword ptr [rbp - 0x20], r9
    *(uint64_t*)0x7fff001fee10 = v9198;

    // 0x180c43f79: mov qword ptr [rbp - 0x160], rsi
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x7f;
    *(uint8_t*)0x7fff001fecd4 = 0xff;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x1f;
    *(uint8_t*)0x7fff001fecd1 = 0xf3;
    *(uint64_t*)0x7fff001fecd0 = v9280;

    // 0x180c43f90: mov qword ptr [rbp - 0x1a0], r8
    *(uint8_t*)0x7fff001fec97 = 0xa2;
    *(uint8_t*)0x7fff001fec96 = 0x74;
    *(uint8_t*)0x7fff001fec95 = 0xe9;
    *(uint8_t*)0x7fff001fec94 = 0xde;
    *(uint8_t*)0x7fff001fec93 = 0xba;
    *(uint8_t*)0x7fff001fec92 = 0x95;
    *(uint8_t*)0x7fff001fec91 = 0x55;
    *(uint64_t*)0x7fff001fec90 = v9136;

    // 0x180c43fac: cmp rsi, 0x40
    *(bytes<0>*)<sym> = 0x6ba9555b6;

    // 0x180c43fcd: mov qword ptr [rbp - 0xe8], r12
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x7f;
    *(uint8_t*)0x7fff001fed4c = 0xff;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x1f;
    *(uint8_t*)0x7fff001fed49 = 0xee;
    *(uint64_t*)0x7fff001fed48 = v9097;

    // 0x180c43fd8: mov qword ptr [rbp - 0xc0], rdx
    *(uint8_t*)0x7fff001fed77 = 0xbb;
    *(uint8_t*)0x7fff001fed76 = 0x92;
    *(uint8_t*)0x7fff001fed75 = 0x20;
    *(uint8_t*)0x7fff001fed74 = 0x97;
    *(uint8_t*)0x7fff001fed73 = 0x4d;
    *(uint8_t*)0x7fff001fed72 = 0x30;
    *(uint8_t*)0x7fff001fed71 = 0x10;
    *(uint64_t*)0x7fff001fed70 = v9409;

    // 0x180c43fee: mov qword ptr [rbp - 0x98], rdx
    *(uint8_t*)0x7fff001fed9f = t325;
    *(uint8_t*)0x7fff001fed9e = t326;
    *(uint8_t*)0x7fff001fed9d = t327;
    *(uint8_t*)0x7fff001fed9c = t328;
    *(uint8_t*)0x7fff001fed9b = t329;
    *(uint8_t*)0x7fff001fed9a = t330;
    *(uint8_t*)0x7fff001fed99 = t331;
    *(uint64_t*)0x7fff001fed98 = v9442;

    // 0x180c43ffa: mov qword ptr [rbp - 0x120], rdx
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v9455;

    // 0x180c44006: mov qword ptr [rbp - 0x118], rdx
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v9468;

    // 0x180c44012: mov qword ptr [rbp - 0x130], rdx
    *(uint8_t*)0x7fff001fed07 = t332;
    *(uint8_t*)0x7fff001fed06 = t333;
    *(uint8_t*)0x7fff001fed05 = t334;
    *(uint8_t*)0x7fff001fed04 = t335;
    *(uint8_t*)0x7fff001fed03 = t336;
    *(uint8_t*)0x7fff001fed02 = t337;
    *(uint8_t*)0x7fff001fed01 = t338;
    *(uint64_t*)0x7fff001fed00 = v9481;

    // 0x180c4401e: mov qword ptr [rbp - 0x1a8], rdx
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x0;
    *(uint8_t*)0x7fff001fec8c = 0x1;
    *(uint8_t*)0x7fff001fec8b = 0x7f;
    *(uint8_t*)0x7fff001fec8a = 0xff;
    *(uint8_t*)0x7fff001fec89 = 0xb6;
    *(uint64_t*)0x7fff001fec88 = v9494;

    // 0x180c4402a: mov qword ptr [rbp - 0x140], rsi
    *(uint8_t*)0x7fff001fecf7 = t339;
    *(uint8_t*)0x7fff001fecf6 = t340;
    *(uint8_t*)0x7fff001fecf5 = t341;
    *(uint8_t*)0x7fff001fecf4 = t342;
    *(uint8_t*)0x7fff001fecf3 = t343;
    *(uint8_t*)0x7fff001fecf2 = t344;
    *(uint8_t*)0x7fff001fecf1 = t345;
    *(uint64_t*)0x7fff001fecf0 = v9507;

    // 0x180c44039: mov qword ptr [rbp - 0x148], rsi
    *(uint8_t*)0x7fff001fecef = t346;
    *(uint8_t*)0x7fff001fecee = t347;
    *(uint8_t*)0x7fff001feced = t348;
    *(uint8_t*)0x7fff001fecec = t349;
    *(uint8_t*)0x7fff001feceb = t350;
    *(uint8_t*)0x7fff001fecea = t351;
    *(uint8_t*)0x7fff001fece9 = t352;
    *(uint64_t*)0x7fff001fece8 = v9520;

    // 0x180c44048: mov qword ptr [rbp - 0x138], rsi
    *(uint8_t*)0x7fff001fecff = t353;
    *(uint8_t*)0x7fff001fecfe = t354;
    *(uint8_t*)0x7fff001fecfd = t355;
    *(uint8_t*)0x7fff001fecfc = t356;
    *(uint8_t*)0x7fff001fecfb = t357;
    *(uint8_t*)0x7fff001fecfa = t358;
    *(uint8_t*)0x7fff001fecf9 = t359;
    *(uint64_t*)0x7fff001fecf8 = v9533;

    // 0x180c44057: mov qword ptr [rbp - 0x150], rsi
    *(uint8_t*)0x7fff001fece7 = t360;
    *(uint8_t*)0x7fff001fece6 = t361;
    *(uint8_t*)0x7fff001fece5 = t362;
    *(uint8_t*)0x7fff001fece4 = t363;
    *(uint8_t*)0x7fff001fece3 = t364;
    *(uint8_t*)0x7fff001fece2 = t365;
    *(uint8_t*)0x7fff001fece1 = t366;
    *(uint64_t*)0x7fff001fece0 = v9546;

    // 0x180c44066: mov qword ptr [rbp - 0x158], rsi
    *(uint8_t*)0x7fff001fecdf = t367;
    *(uint8_t*)0x7fff001fecde = t368;
    *(uint8_t*)0x7fff001fecdd = t369;
    *(uint8_t*)0x7fff001fecdc = t370;
    *(uint8_t*)0x7fff001fecdb = t371;
    *(uint8_t*)0x7fff001fecda = t372;
    *(uint8_t*)0x7fff001fecd9 = t373;
    *(uint64_t*)0x7fff001fecd8 = v9559;

    // 0x180c44075: mov qword ptr [rbp - 0x170], rsi
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v9572;

    // 0x180c44084: mov qword ptr [rbp - 0x168], rsi
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v9585;

    // 0x180c4409b: mov qword ptr [rbp - 0x188], rsi
    *(uint8_t*)0x7fff001fecaf = t374;
    *(uint8_t*)0x7fff001fecae = t375;
    *(uint8_t*)0x7fff001fecad = t376;
    *(uint8_t*)0x7fff001fecac = t377;
    *(uint8_t*)0x7fff001fecab = t378;
    *(uint8_t*)0x7fff001fecaa = t379;
    *(uint8_t*)0x7fff001feca9 = t380;
    *(uint64_t*)0x7fff001feca8 = v9600;

    // 0x180c440aa: mov qword ptr [rbp - 0x198], rsi
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x0;
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x0;
    *(uint64_t*)0x7fff001fec98 = v9613;

    // 0x180c440b9: mov qword ptr [rbp - 0x190], rsi
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint64_t*)0x7fff001feca0 = v9626;

    // 0x180c440c4: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v9639;

    // 0x180c44100: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v9687;

    // 0x180c44116: mov qword ptr [rbp - 0x180], rdi
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint64_t*)0x7fff001fecb0 = v9598;

    // 0x180c44121: mov qword ptr [rbp - 0xb8], r8
    *(uint64_t*)0x7fff001fed78 = v9654;

    // 0x180c4413b: cmp edi, 1
    *(bytes<0>*)<sym> = 0xffffffff;

    // 0x180c44145: cmp ebx, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c441cf: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x8d01edd8b3a52265;

    // 0x180c441e6: mov qword ptr [rbp - 0x90], rbx
    *(uint64_t*)0x7fff001feda0 = v9857;

    // 0x180c44219: mov qword ptr [rbp - 0xa0], rsi
    *(uint64_t*)0x7fff001fed90 = v9989;

    // 0x180c4422c: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x2f6b530506601611;

    // 0x180c44258: mov dword ptr [rbp - 0xa8], esi
    *(uint32_t*)0x7fff001fed88 = 0x0;

    // 0x180c44281: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0xd9f3dad7a00d92be;

    // 0x180c4428b: mov qword ptr [rbp - 0x50], rsi
    *(uint64_t*)0x7fff001fede0 = v10220;

    // 0x180c442a0: mov qword ptr [rbp - 0x80], r15
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x7f;
    *(uint8_t*)0x7fff001fedb4 = 0xff;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x1f;
    *(uint8_t*)0x7fff001fedb1 = 0xf0;
    *(uint64_t*)0x7fff001fedb0 = v9278;

    // 0x180c442ae: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v10261;

    // 0x180c442b8: mov qword ptr [rbp - 0x68], rsi
    *(uint64_t*)0x7fff001fedc8 = v10274;

    // 0x180c442eb: mov qword ptr [rbp - 0x78], rcx
    *(uint64_t*)0x7fff001fedb8 = v10340;

    // 0x180c442fa: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v10364;

    // 0x180c44316: mov qword ptr [rbp - 0x58], r13
    *(uint8_t*)0x7fff001feddf = 0xc9;
    *(uint8_t*)0x7fff001fedde = 0xc4;
    *(uint8_t*)0x7fff001feddd = 0xd;
    *(uint8_t*)0x7fff001feddc = 0xa;
    *(uint8_t*)0x7fff001feddb = 0x42;
    *(uint8_t*)0x7fff001fedda = 0x5c;
    *(uint8_t*)0x7fff001fedd9 = 0xf0;
    *(uint64_t*)0x7fff001fedd8 = v9138;

    // 0x180c44326: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0xff;
    *(uint8_t*)0x7fff001fedae = 0xff;
    *(uint8_t*)0x7fff001fedad = 0xff;
    *(uint8_t*)0x7fff001fedac = 0xff;
    *(uint8_t*)0x7fff001fedab = 0xff;
    *(uint8_t*)0x7fff001fedaa = 0xff;
    *(uint8_t*)0x7fff001feda9 = 0xfc;
    *(uint64_t*)0x7fff001feda8 = v10429;

    // 0x180c443ce: mov byte ptr [rbp - 1], r9b
    *(uint8_t*)0x7fff001fee2f = 0x3c;

    // 0x180c443f9: mov qword ptr [rbp - 0xe0], r13
    *(uint8_t*)0x7fff001fed57 = 0xfc;
    *(uint8_t*)0x7fff001fed56 = 0xb;
    *(uint8_t*)0x7fff001fed55 = 0x51;
    *(uint8_t*)0x7fff001fed54 = 0xee;
    *(uint8_t*)0x7fff001fed53 = 0x5c;
    *(uint8_t*)0x7fff001fed52 = 0x8a;
    *(uint8_t*)0x7fff001fed51 = 0x69;
    *(uint64_t*)0x7fff001fed50 = v10604;

    // 0x180c4444a: movups xmmword ptr [rdi + rcx], xmm0
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint128_t*)0x7fff001fed60 = 0x10000000000000000;

    // 0x180c44475: mov dword ptr [rbx + rcx], r11d
    *(uint8_t*)0x7fff001fed63 = 0x1a;
    *(uint8_t*)0x7fff001fed62 = 0x76;
    *(uint8_t*)0x7fff001fed61 = 0xb9;
    *(uint32_t*)0x7fff001fed60 = 0x1a76b983;

    // 0x180c4449a: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c444aa: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v10862;

    // 0x180c44521: cmp rdx, rax
    *(bytes<0>*)<sym> = v10988;

    // 0x180c44530: mov qword ptr [rbp - 0x40], rsi
    *(uint64_t*)0x7fff001fedf0 = v11029;

    // 0x180c4454b: mov qword ptr [rbp - 0xd8], rdx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v11083;

    // 0x180c44560: cmp rax, rdi
    *(bytes<0>*)<sym> = v10971;

    // 0x180c44567: cmp r8, 1
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x180c44583: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c445a4: mov qword ptr [rbp - 0x108], rsi
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v11235;

    // 0x180c445ae: mov qword ptr [rbp - 0x110], rsi
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v11254;

    // 0x180c445b7: cmp rdx, rsi
    *(bytes<0>*)<sym> = v11226;

    // 0x180c445bd: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v11287;

    // 0x180c445c4: cmp rdx, 1
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x180c445cd: mov qword ptr [rbp - 0xf0], rbx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v11316;

    // 0x180c445de: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v11349;

    // 0x180c44717: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v11725;

    // 0x180c44724: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v11745;

    // 0x180c44761: cmp rax, qword ptr [rbp - 0xd8]
    *(bytes<0>*)<sym> = v11801;

    // 0x180c449d7: mov qword ptr [rbp - 0x28], r12
    *(uint64_t*)0x7fff001fee08 = v12551;

    // 0x180c44a2a: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0xd430d15dff628f08;

    // 0x180c44a61: mov qword ptr [rbp - 0x18], r11
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v12711;

    // 0x180c44a6f: mov qword ptr [rbp - 0xb0], rdx
    *(uint8_t*)0x7fff001fed87 = 0x3;
    *(uint8_t*)0x7fff001fed86 = 0x6;
    *(uint8_t*)0x7fff001fed85 = 0xe4;
    *(uint8_t*)0x7fff001fed84 = 0x68;
    *(uint8_t*)0x7fff001fed83 = 0x29;
    *(uint8_t*)0x7fff001fed82 = 0xc8;
    *(uint8_t*)0x7fff001fed81 = 0x79;
    *(uint64_t*)0x7fff001fed80 = v12742;

    // 0x180c44ab8: mov ecx, r10d
    *(bytes<0>*)<sym> = t381;

    // 0x180c44aec: mov ecx, r10d
    *(bytes<0>*)<sym> = t382;

    // 0x180c44b16: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v12929;

    // 0x180c44b2d: cmp r14, rcx
    *(bytes<0>*)<sym> = t383;

    // 0x180c44b58: mov ecx, r10d
    *(bytes<0>*)<sym> = t384;

    // 0x180c44b75: cmp rbx, rcx
    *(bytes<0>*)<sym> = t385;

    // 0x180c44ba0: mov ecx, r10d
    *(bytes<0>*)<sym> = t386;

    // 0x180c44bad: mov ebx, esi
    *(bytes<0>*)<sym> = t387;

    // 0x180c44bc5: cmp r12, rcx
    *(bytes<0>*)<sym> = t388;

    // 0x180c44bfd: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v13187;

    // 0x180c44c08: mov ecx, r10d
    *(bytes<0>*)<sym> = t389;

    // 0x180c44c18: mov qword ptr [rbp - 0x28], r11
    *(uint8_t*)0x7fff001fee0f = t390;
    *(uint8_t*)0x7fff001fee0e = t391;
    *(uint8_t*)0x7fff001fee0d = t392;
    *(uint8_t*)0x7fff001fee0c = t393;
    *(uint8_t*)0x7fff001fee0b = t394;
    *(uint8_t*)0x7fff001fee0a = t395;
    *(uint8_t*)0x7fff001fee09 = t396;
    *(uint64_t*)0x7fff001fee08 = v13230;

    // 0x180c44c6e: mov qword ptr [rbp - 0x90], r8
    *(uint8_t*)0x7fff001feda7 = 0x19;
    *(uint8_t*)0x7fff001feda6 = 0x86;
    *(uint8_t*)0x7fff001feda5 = 0x71;
    *(uint8_t*)0x7fff001feda4 = 0x66;
    *(uint8_t*)0x7fff001feda3 = 0x2f;
    *(uint8_t*)0x7fff001feda2 = 0x97;
    *(uint8_t*)0x7fff001feda1 = 0xde;
    *(uint64_t*)0x7fff001feda0 = v13331;

    // 0x180c44c82: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v13351;

    // 0x180c44ccd: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed97 = 0x8e;
    *(uint8_t*)0x7fff001fed96 = 0x50;
    *(uint8_t*)0x7fff001fed95 = 0x63;
    *(uint8_t*)0x7fff001fed94 = 0xfb;
    *(uint8_t*)0x7fff001fed93 = 0x26;
    *(uint8_t*)0x7fff001fed92 = 0xe1;
    *(uint8_t*)0x7fff001fed91 = 0x94;
    *(uint64_t*)0x7fff001fed90 = v13462;

    // 0x180c44ce4: mov qword ptr [rbp - 0x78], r8
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v13450;

    // 0x180c44cf1: mov qword ptr [rbp - 0x98], rbx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v13506;

    // 0x180c44d06: mov qword ptr [rbp - 0x30], r11
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v13539;

    // 0x180c44d18: mov qword ptr [r11], rdx
    *(uint8_t*)0x7fff001fee47 = 0x8e;
    *(uint8_t*)0x7fff001fee46 = 0x50;
    *(uint8_t*)0x7fff001fee45 = 0x63;
    *(uint8_t*)0x7fff001fee44 = 0xfb;
    *(uint8_t*)0x7fff001fee43 = 0x26;
    *(uint8_t*)0x7fff001fee42 = 0xe1;
    *(uint8_t*)0x7fff001fee41 = 0x94;
    *(uint64_t*)0x7fff001fee40 = v13462;

    // 0x180c44d1b: mov qword ptr [r11 + 8], r15
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint64_t*)0x7fff001fee48 = v13561;

    // 0x180c44d1f: and r9d, esi
    *(bytes<0>*)<sym> = t397;

    // 0x180c44d43: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v13637;

    // 0x180c44d4c: mov qword ptr [rbp - 0xa8], rdx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v13655;

    // 0x180c44d56: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v13673;

    // 0x180c44d61: mov qword ptr [rbp - 0x60], rsi
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v13693;

    // 0x180c44dd8: mov qword ptr [r11 + 0x20], rdx
    *(uint8_t*)0x7fff001fee67 = 0x0;
    *(uint8_t*)0x7fff001fee66 = 0x0;
    *(uint8_t*)0x7fff001fee65 = 0x0;
    *(uint8_t*)0x7fff001fee64 = 0x0;
    *(uint8_t*)0x7fff001fee63 = 0x0;
    *(uint8_t*)0x7fff001fee62 = 0x0;
    *(uint8_t*)0x7fff001fee61 = 0x0;
    *(uint64_t*)0x7fff001fee60 = v13806;

    // 0x180c44dfe: cmp rcx, rdi
    *(bytes<0>*)<sym> = 0xfffffffffffffe01;

    // 0x180c44e05: cmp rdi, rdx
    *(bytes<0>*)<sym> = v13864;

    // 0x180c44e40: cmp rdi, rsi
    *(bytes<0>*)<sym> = 0xfffffffffffffe01;

    // 0x180c44e47: cmp rsi, rcx
    *(bytes<0>*)<sym> = v13935;

    // 0x180c44e4e: mov qword ptr [r10 + 0x18], rax
    *(uint8_t*)0x7fff001fee5f = 0x0;
    *(uint8_t*)0x7fff001fee5e = 0x0;
    *(uint8_t*)0x7fff001fee5d = 0x0;
    *(uint8_t*)0x7fff001fee5c = 0x0;
    *(uint8_t*)0x7fff001fee5b = 0x0;
    *(uint8_t*)0x7fff001fee5a = 0x0;
    *(uint8_t*)0x7fff001fee59 = 0x0;
    *(uint64_t*)0x7fff001fee58 = v13787;

    // 0x180c44ed1: mov qword ptr [r10 + 0x38], r9
    *(uint8_t*)0x7fff001fee7f = t398;
    *(uint8_t*)0x7fff001fee7e = t399;
    *(uint8_t*)0x7fff001fee7d = t400;
    *(uint8_t*)0x7fff001fee7c = t401;
    *(uint8_t*)0x7fff001fee7b = t402;
    *(uint8_t*)0x7fff001fee7a = t403;
    *(uint8_t*)0x7fff001fee79 = t404;
    *(uint64_t*)0x7fff001fee78 = v14171;

    // 0x180c44f76: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x7001ff000;

    // 0x180c44fa5: mov qword ptr [r10 + 0x78], rcx
    *(uint8_t*)0x7fff001feebf = t405;
    *(uint8_t*)0x7fff001feebe = t406;
    *(uint8_t*)0x7fff001feebd = t407;
    *(uint8_t*)0x7fff001feebc = t408;
    *(uint8_t*)0x7fff001feebb = t409;
    *(uint8_t*)0x7fff001feeba = t410;
    *(uint8_t*)0x7fff001feeb9 = t411;
    *(uint64_t*)0x7fff001feeb8 = v14439;

    // 0x180c44fc1: cmp rax, rcx
    *(bytes<0>*)<sym> = v14470;

    // 0x180c4502a: and r8d, edi
    *(bytes<0>*)<sym> = t412;

    // 0x180c45046: cmp rcx, r11
    *(bytes<0>*)<sym> = t413;

    // 0x180c45049: adc esi, r9d
    *(bytes<0>*)<sym> = t414;

    // 0x180c4504f: cmp rcx, rax
    *(bytes<0>*)<sym> = t415;

    // 0x180c45052: sbb esi, r8d
    *(bytes<0>*)<sym> = t416;

    // 0x180c450dc: mov qword ptr [r14 + 0x80], rax
    *(uint8_t*)0x7fff001feec7 = t417;
    *(uint8_t*)0x7fff001feec6 = t418;
    *(uint8_t*)0x7fff001feec5 = t419;
    *(uint8_t*)0x7fff001feec4 = t420;
    *(uint8_t*)0x7fff001feec3 = t421;
    *(uint8_t*)0x7fff001feec2 = t422;
    *(uint8_t*)0x7fff001feec1 = t423;
    *(uint64_t*)0x7fff001feec0 = v14823;

    // 0x180c4510f: mov qword ptr [r14 + 0xc8], rcx
    *(uint8_t*)0x7fff001fef0f = 0x0;
    *(uint8_t*)0x7fff001fef0e = 0x0;
    *(uint8_t*)0x7fff001fef0d = 0x0;
    *(uint8_t*)0x7fff001fef0c = 0x0;
    *(uint8_t*)0x7fff001fef0b = 0x0;
    *(uint8_t*)0x7fff001fef0a = 0x0;
    *(uint8_t*)0x7fff001fef09 = 0x0;
    *(uint64_t*)0x7fff001fef08 = v14954;

    // 0x180c4515d: mov qword ptr [r14 + 0x120], rdx
    *(uint8_t*)0x7fff001fef67 = t424;
    *(uint8_t*)0x7fff001fef66 = t425;
    *(uint8_t*)0x7fff001fef65 = t426;
    *(uint8_t*)0x7fff001fef64 = t427;
    *(uint8_t*)0x7fff001fef63 = t428;
    *(uint8_t*)0x7fff001fef62 = t429;
    *(uint8_t*)0x7fff001fef61 = t430;
    *(uint64_t*)0x7fff001fef60 = v15053;

    // 0x180c451a0: mov qword ptr [rbp - 0x20], r10
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v14835;

    // 0x180c4524a: mov qword ptr [rbp - 0x50], r8
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v15283;

    // 0x180c45261: mov qword ptr [r14 + 0x148], rdx
    *(uint8_t*)0x7fff001fef8f = 0x0;
    *(uint8_t*)0x7fff001fef8e = 0x0;
    *(uint8_t*)0x7fff001fef8d = 0x0;
    *(uint8_t*)0x7fff001fef8c = 0x0;
    *(uint8_t*)0x7fff001fef8b = 0x0;
    *(uint8_t*)0x7fff001fef8a = 0x0;
    *(uint8_t*)0x7fff001fef89 = 0x0;
    *(uint64_t*)0x7fff001fef88 = v15327;

    // 0x180c45268: mov qword ptr [r14 + 0x140], rax
    *(uint8_t*)0x7fff001fef87 = 0x0;
    *(uint8_t*)0x7fff001fef86 = 0x0;
    *(uint8_t*)0x7fff001fef85 = 0x0;
    *(uint8_t*)0x7fff001fef84 = 0x0;
    *(uint8_t*)0x7fff001fef83 = 0x0;
    *(uint8_t*)0x7fff001fef82 = 0x0;
    *(uint8_t*)0x7fff001fef81 = 0x0;
    *(uint64_t*)0x7fff001fef80 = v15319;

    // 0x180c4531f: mov qword ptr [r14 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v15517;

    // 0x180c453f2: mov qword ptr [r12 + 0x178], rsi
    *(uint8_t*)0x7fff001fefbf = t431;
    *(uint8_t*)0x7fff001fefbe = t432;
    *(uint8_t*)0x7fff001fefbd = t433;
    *(uint8_t*)0x7fff001fefbc = t434;
    *(uint8_t*)0x7fff001fefbb = t435;
    *(uint8_t*)0x7fff001fefba = t436;
    *(uint8_t*)0x7fff001fefb9 = t437;
    *(uint64_t*)0x7fff001fefb8 = v15597;

    // 0x180c45470: mov qword ptr [r12 + 0x188], rdx
    *(uint64_t*)0x7fff001fefc8 = v15842;

    // 0x180c45478: mov qword ptr [r12 + 0x180], rax
    *(uint64_t*)0x7fff001fefc0 = v15834;

    // 0x180c454ff: mov qword ptr [r12 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v16000;

    // 0x180c45518: mov qword ptr [r12 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = t438;
    *(uint8_t*)0x7fff001fefe6 = t439;
    *(uint8_t*)0x7fff001fefe5 = t440;
    *(uint8_t*)0x7fff001fefe4 = t441;
    *(uint8_t*)0x7fff001fefe3 = t442;
    *(uint8_t*)0x7fff001fefe2 = t443;
    *(uint8_t*)0x7fff001fefe1 = t444;
    *(uint64_t*)0x7fff001fefe0 = v16029;

    // 0x18040001b: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x40;
    *(uint8_t*)0x7fff001fee39 = 0x0;
    *(uint64_t*)0x7fff001fee38 = 0x180400020;

    // 0x180400028: call 0x18006d770
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x40;
    *(uint8_t*)0x7fff001feff9 = 0x0;
    *(uint64_t*)0x7fff001feff8 = 0x18040002d;

    // 0x18006d770: push r15
    *(uint8_t*)0x7fff001feff7 = t445;
    *(uint8_t*)0x7fff001feff6 = t446;
    *(uint8_t*)0x7fff001feff5 = t447;
    *(uint8_t*)0x7fff001feff4 = t448;
    *(uint8_t*)0x7fff001feff3 = t449;
    *(uint8_t*)0x7fff001feff2 = t450;
    *(uint8_t*)0x7fff001feff1 = t451;
    *(uint64_t*)0x7fff001feff0 = v16256;

    // 0x18006d772: push r14
    *(uint8_t*)0x7fff001fefef = t452;
    *(uint8_t*)0x7fff001fefee = t453;
    *(uint8_t*)0x7fff001fefed = t454;
    *(uint8_t*)0x7fff001fefec = t455;
    *(uint8_t*)0x7fff001fefeb = t456;
    *(uint8_t*)0x7fff001fefea = t457;
    *(uint8_t*)0x7fff001fefe9 = t458;
    *(uint64_t*)0x7fff001fefe8 = v16260;

    // 0x18006d774: push r13
    *(uint8_t*)0x7fff001fefe7 = t459;
    *(uint8_t*)0x7fff001fefe6 = t460;
    *(uint8_t*)0x7fff001fefe5 = t461;
    *(uint8_t*)0x7fff001fefe4 = t462;
    *(uint8_t*)0x7fff001fefe3 = t463;
    *(uint8_t*)0x7fff001fefe2 = t464;
    *(uint8_t*)0x7fff001fefe1 = t465;
    *(uint64_t*)0x7fff001fefe0 = v16280;

    // 0x18006d776: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v16270;

    // 0x18006d778: push rsi
    *(uint8_t*)0x7fff001fefd7 = t466;
    *(uint8_t*)0x7fff001fefd6 = t467;
    *(uint8_t*)0x7fff001fefd5 = t468;
    *(uint8_t*)0x7fff001fefd4 = t469;
    *(uint8_t*)0x7fff001fefd3 = t470;
    *(uint8_t*)0x7fff001fefd2 = t471;
    *(uint8_t*)0x7fff001fefd1 = t472;
    *(uint64_t*)0x7fff001fefd0 = v16276;

    // 0x18006d779: push rdi
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint64_t*)0x7fff001fefc8 = v16234;

    // 0x18006d77a: push rbx
    *(uint8_t*)0x7fff001fefc7 = t473;
    *(uint8_t*)0x7fff001fefc6 = t474;
    *(uint8_t*)0x7fff001fefc5 = t475;
    *(uint8_t*)0x7fff001fefc4 = t476;
    *(uint8_t*)0x7fff001fefc3 = t477;
    *(uint8_t*)0x7fff001fefc2 = t478;
    *(uint8_t*)0x7fff001fefc1 = t479;
    *(uint64_t*)0x7fff001fefc0 = v16268;

    // 0x18006d7bf: mov qword ptr [rcx], 0
    *(uint8_t*)0x7 = 0x0;
    *(uint8_t*)0x6 = 0x0;
    *(uint8_t*)0x5 = 0x0;
    *(uint8_t*)0x4 = 0x0;
    *(uint8_t*)0x3 = 0x0;
    *(uint8_t*)0x2 = 0x0;
    *(uint8_t*)0x1 = 0x0;
    *(uint64_t*)0x0 = 0x0;

    // 0x18006d802: test r9, r9
    *(bytes<0>*)<sym> = 0x0;

    // 0xae0cea6c12c975a1: add byte ptr [rax], al
    *(uint8_t*)0xae0cea6c12c975a1 = t480;
    *(uint8_t*)0xae0cea6c12c975a1 = t480;

    // 0xae0cea6c12c975a3: add byte ptr [rax], al
    *(uint8_t*)0xae0cea6c12c975a1 = t481;
    *(uint8_t*)0xae0cea6c12c975a1 = t481;

    // 0xae0cea6c12c975a5: add byte ptr [rax], al
    *(uint8_t*)0xae0cea6c12c975a1 = t482;
    *(uint8_t*)0xae0cea6c12c975a1 = t482;

    // 0xae0cea6c12c975a7: add byte ptr [rax], al
    *(uint8_t*)0xae0cea6c12c975a1 = t483;
    *(uint8_t*)0xae0cea6c12c975a1 = t483;

    // 0xae0cea6c12c975a9: add byte ptr [rax], al
    *(uint8_t*)0xae0cea6c12c975a1 = t484;
    *(uint8_t*)0xae0cea6c12c975a1 = t484;

    // 0xae0cea6c12c975ab: add byte ptr [rax], al
    *(uint8_t*)0xae0cea6c12c975a1 = t485;
    *(uint8_t*)0xae0cea6c12c975a1 = t485;

    // 0xae0cea6c12c975ad: add byte ptr [rax], al
    *(uint8_t*)0xae0cea6c12c975a1 = t486;
    *(uint8_t*)0xae0cea6c12c975a1 = t486;

    // 0xae0cea6c12c975af: add byte ptr [rax], al
    *(uint8_t*)0xae0cea6c12c975a1 = t487;
    *(uint8_t*)0xae0cea6c12c975a1 = t487;

    // 0xae0cea6c12c975b1: add byte ptr [rax], al
    *(uint8_t*)0xae0cea6c12c975a1 = t488;
    *(uint8_t*)0xae0cea6c12c975a1 = t488;

    // 0xae0cea6c12c975b3: add byte ptr [rax], al
    *(uint8_t*)0xae0cea6c12c975a1 = t489;
    *(uint8_t*)0xae0cea6c12c975a1 = t489;

    // 0xae0cea6c12c975b5: add byte ptr [rax], al
    *(uint8_t*)0xae0cea6c12c975a1 = t490;
    *(uint8_t*)0xae0cea6c12c975a1 = t490;

    // 0xae0cea6c12c975b7: add byte ptr [rax], al
    *(uint8_t*)0xae0cea6c12c975a1 = t491;
    *(uint8_t*)0xae0cea6c12c975a1 = t491;

    // 0xae0cea6c12c975b9: add byte ptr [rax], al
    *(uint8_t*)0xae0cea6c12c975a1 = t492;
    *(uint8_t*)0xae0cea6c12c975a1 = t492;

    // 0xae0cea6c12c975bb: add byte ptr [rax], al
    *(uint8_t*)0xae0cea6c12c975a1 = t493;
    *(uint8_t*)0xae0cea6c12c975a1 = t493;

    // 0xae0cea6c12c975bd: add byte ptr [rax], al
    *(uint8_t*)0xae0cea6c12c975a1 = t494;
    *(uint8_t*)0xae0cea6c12c975a1 = t494;

    // 0xae0cea6c12c975bf: add byte ptr [rax], al
    *(uint8_t*)0xae0cea6c12c975a1 = t495;
    *(uint8_t*)0xae0cea6c12c975a1 = t495;

    // 0xae0cea6c12c975c1: add byte ptr [rax], al
    *(uint8_t*)0xae0cea6c12c975a1 = t496;
    *(uint8_t*)0xae0cea6c12c975a1 = t496;

    // 0xae0cea6c12c975c3: add byte ptr [rax], al
    *(uint8_t*)0xae0cea6c12c975a1 = t497;
    *(uint8_t*)0xae0cea6c12c975a1 = t497;

    // 0xae0cea6c12c975c5: add byte ptr [rax], al
    *(uint8_t*)0xae0cea6c12c975a1 = t498;
    *(uint8_t*)0xae0cea6c12c975a1 = t498;

    // 0xae0cea6c12c975c7: add byte ptr [rax], al
    *(uint8_t*)0xae0cea6c12c975a1 = t499;
    *(uint8_t*)0xae0cea6c12c975a1 = t499;

    // 0xae0cea6c12c975c9: add byte ptr [rax], al
    *(uint8_t*)0xae0cea6c12c975a1 = t500;
    *(uint8_t*)0xae0cea6c12c975a1 = t500;

    // 0xae0cea6c12c975cb: add byte ptr [rax], al
    *(uint8_t*)0xae0cea6c12c975a1 = t501;
    *(uint8_t*)0xae0cea6c12c975a1 = t501;

    // 0xae0cea6c12c975cd: add byte ptr [rax], al
    *(uint8_t*)0xae0cea6c12c975a1 = t502;
    *(uint8_t*)0xae0cea6c12c975a1 = t502;

    // 0xae0cea6c12c975cf: add byte ptr [rax], al
    *(uint8_t*)0xae0cea6c12c975a1 = t503;
    *(uint8_t*)0xae0cea6c12c975a1 = t503;

    // 0xae0cea6c12c975d1: add byte ptr [rax], al
    *(uint8_t*)0xae0cea6c12c975a1 = t504;
    *(uint8_t*)0xae0cea6c12c975a1 = t504;

    // 0xae0cea6c12c975d3: add byte ptr [rax], al
    *(uint8_t*)0xae0cea6c12c975a1 = t505;
    *(uint8_t*)0xae0cea6c12c975a1 = t505;

    // 0xae0cea6c12c975d5: add byte ptr [rax], al
    *(uint8_t*)0xae0cea6c12c975a1 = t506;
    *(uint8_t*)0xae0cea6c12c975a1 = t506;

    // 0xae0cea6c12c975d7: add byte ptr [rax], al
    *(uint8_t*)0xae0cea6c12c975a1 = t507;
    *(uint8_t*)0xae0cea6c12c975a1 = t507;

    // 0xae0cea6c12c975d9: add byte ptr [rax], al
    *(uint8_t*)0xae0cea6c12c975a1 = t508;
    *(uint8_t*)0xae0cea6c12c975a1 = t508;

    // 0xae0cea6c12c975db: add byte ptr [rax], al
    *(uint8_t*)0xae0cea6c12c975a1 = t509;
    *(uint8_t*)0xae0cea6c12c975a1 = t509;

    // 0xae0cea6c12c975dd: add byte ptr [rax], al
    *(uint8_t*)0xae0cea6c12c975a1 = t510;
    *(uint8_t*)0xae0cea6c12c975a1 = t510;

    // 0xae0cea6c12c975df: add byte ptr [rax], al
    *(uint8_t*)0xae0cea6c12c975a1 = t511;
    *(uint8_t*)0xae0cea6c12c975a1 = t511;

    // 0xae0cea6c12c975e1: add byte ptr [rax], al
    *(uint8_t*)0xae0cea6c12c975a1 = t512;
    *(uint8_t*)0xae0cea6c12c975a1 = t512;

    // 0xae0cea6c12c975e3: add byte ptr [rax], al
    *(uint8_t*)0xae0cea6c12c975a1 = t513;
    *(uint8_t*)0xae0cea6c12c975a1 = t513;

    // 0xae0cea6c12c975e5: add byte ptr [rax], al
    *(uint8_t*)0xae0cea6c12c975a1 = t514;
    *(uint8_t*)0xae0cea6c12c975a1 = t514;

    // 0xae0cea6c12c975e7: add byte ptr [rax], al
    *(uint8_t*)0xae0cea6c12c975a1 = t515;
    *(uint8_t*)0xae0cea6c12c975a1 = t515;

    // 0xae0cea6c12c975e9: add byte ptr [rax], al
    *(uint8_t*)0xae0cea6c12c975a1 = t516;
    *(uint8_t*)0xae0cea6c12c975a1 = t516;

    // 0xae0cea6c12c975eb: add byte ptr [rax], al
    *(uint8_t*)0xae0cea6c12c975a1 = t517;
    *(uint8_t*)0xae0cea6c12c975a1 = t517;

    // 0xae0cea6c12c975ed: add byte ptr [rax], al
    *(uint8_t*)0xae0cea6c12c975a1 = t518;
    *(uint8_t*)0xae0cea6c12c975a1 = t518;

    // 0xae0cea6c12c975ef: add byte ptr [rax], al
    *(uint8_t*)0xae0cea6c12c975a1 = t519;
    *(uint8_t*)0xae0cea6c12c975a1 = t519;

    // 0xae0cea6c12c975f1: add byte ptr [rax], al
    *(uint8_t*)0xae0cea6c12c975a1 = t520;
    *(uint8_t*)0xae0cea6c12c975a1 = t520;
```
