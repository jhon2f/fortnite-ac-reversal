# Devirtualized pseudocode — chain driver_14043367e

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14043367e` |
| seed | `0x800b0b99ee5564f5` |
| insns_emulated | `4000` |
| expected_insns | `2203` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x8480d84f26ede600` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 2098 |
| raw mem_writes | 5461 |
| stmts after lifting | 7559 |
| constant-only writes before fold | 6060 |
| constant-only writes after fold  | 6060 |
| byte-stores coalesced | 210 |
| stmts killed by DCE | 5321 |
| CSE duplicate RHS avoided | 8 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.17 |

## Final register state (meta.final_regs)

```
   rax = 0x8480d84f26edd8bc
   rcx = 0x6646d255cba208ab
   rdx = 0xad70b3439e512a6f
   r12 = 0x0
   r13 = 0x0
   rsp = 0x7fff001fef98
   rip = 0x8480d84f26ede602
```

## CSE common sub-expressions

```
    t1 = (v2949 + v2059)
    t2 = (v5340 * v5342)
    t3 = (v5344 - v5348)
    t4 = (v5342 - v5348)
    t5 = (v5364 - v5360)
    t6 = (v5360 + v5348)
    t7 = (v5507 - v5505)
    t8 = (v5524 + v5505)
    t9 = (v5635 * v3577)
   t10 = (v5755 * v5348)
   t11 = (v5794 * v5348)
   t12 = (v5800 + v5796)
   t13 = (v5348 * v5774)
   t14 = (v5881 * v3603)
   t15 = (v5901 * v3616)
   t16 = (v6422 * v6424)
   t17 = (v6426 - v6430)
   t18 = (v6424 - v6430)
   t19 = (v6430 + v6442)
   t20 = (v6446 - v6442)
   t21 = (v10955 * v10957)
   t22 = (v11007 * v10957)
   t23 = (v11077 * v7491)
   t24 = zext<?>(v11101)
   t25 = zext<?>(v11104)
   t26 = (v11128 >> 0x1d)
   t27 = concat(0x0, (((~(v11146) & ~(v11150)) == 1) ? 0x1 : 0x0))
   t28 = zext<?>(v11154)
   t29 = zext<?>(v11171)
   t30 = (v11163 << 0x1d)
   t31 = (v11105 | v11179)
   t32 = (v11084 >> 0x3a)
   t33 = concat(0x0, (((~(v11219) & ~(v11223)) == 1) ? 0x1 : 0x0))
   t34 = concat(extract<63:8>(v11172), ((v11232 == 1) ? 0x1 : 0x0))
   t35 = concat(0x0, ((((~(v11146) & ~(v11150)) == 1) ? 0x1 : 0x0) & ((v11232 == 1) ? 0x1 : 0x0)))
   t36 = concat(0x0, (((((~(v11146) & ~(v11150)) == 1) ? 0x1 : 0x0) & ((v11232 == 1) ? 0x1 : 0x0)) | (((~(v11219) & ~(v11223)) == 1) ? 0x1 : 0x0)))
   t37 = concat(0x0, ((((((~(v11146) & ~(v11150)) == 1) ? 0x1 : 0x0) & ((v11232 == 1) ? 0x1 : 0x0)) | (((~(v11219) & ~(v11223)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v11209)))
   t38 = (v11258 & v11186)
   t39 = zext<?>(v11268)
   t40 = (v11269 << 0x3a)
   t41 = (v11260 | v11271)
   t42 = (v11402 * v11404)
   t43 = (v11404 & v11412)
   t44 = (v11414 | v11421)
   t45 = (v11410 - v11434)
   t46 = (v11465 - v11455)
   t47 = (v11480 + v11472)
   t48 = (v11531 * v11533)
   t49 = (v11535 - v11455)
   t50 = (v11406 - v11455)
   t51 = (v11529 * v11533)
   t52 = (v11757 * v11759)
   t53 = (v11791 * v11759)
   t54 = (v11797 * v11771)
   t55 = (v11803 * v11759)
   t56 = (v11810 + v7826)
   t57 = (v11880 + v11888)
   t58 = (v12181 * v12179)
   t59 = (v12214 * v12216)
   t60 = (v12248 * v12216)
   t61 = (v12228 * v12216)
   t62 = (v12286 * v12216)
   t63 = (v12353 * v12355)
   t64 = (v12387 * v12355)
   t65 = (v12367 * v12355)
   t66 = (v12425 * v12355)
   t67 = (v12494 * v12490)
   t68 = (v12512 * v12492)
   t69 = (v12538 * v12492)
   t70 = (v12544 * v12492)
   t71 = (v12555 * v12492)
   t72 = (v13410 * v13412)
   t73 = (v13418 & v13414)
   t74 = (v13420 + v11421)
   t75 = (v13414 - v13427)
   t76 = (v13459 - v13449)
   t77 = (v13474 + v13466)
   t78 = (v13496 * v13412)
   t79 = (v13498 - v13449)
   t80 = (v13524 * v13412)
   t81 = (v13412 - v13449)
   t82 = (v13486 - v13449)
   t83 = (v13526 - v13449)
   t84 = zext<?>(v14298)
   t85 = zext<?>(v14301)
   t86 = extract<63:56>(v2048)
   t87 = extract<55:48>(v2048)
   t88 = extract<47:40>(v2048)
   t89 = extract<39:32>(v2048)
   t90 = extract<31:24>(v2048)
   t91 = extract<23:16>(v2048)
   t92 = extract<15:8>(v2048)
   t93 = extract<63:56>(v2050)
   t94 = extract<55:48>(v2050)
   t95 = extract<47:40>(v2050)
   t96 = extract<39:32>(v2050)
   t97 = extract<31:24>(v2050)
   t98 = extract<23:16>(v2050)
   t99 = extract<15:8>(v2050)
  t100 = extract<63:56>(v2054)
  t101 = extract<55:48>(v2054)
  t102 = extract<47:40>(v2054)
  t103 = extract<39:32>(v2054)
  t104 = extract<31:24>(v2054)
  t105 = extract<23:16>(v2054)
  t106 = extract<15:8>(v2054)
  t107 = extract<63:56>(v2058)
  t108 = extract<55:48>(v2058)
  t109 = extract<47:40>(v2058)
  t110 = extract<39:32>(v2058)
  t111 = extract<31:24>(v2058)
  t112 = extract<23:16>(v2058)
  t113 = extract<15:8>(v2058)
  t114 = extract<63:56>(v2056)
  t115 = extract<55:48>(v2056)
  t116 = extract<47:40>(v2056)
  t117 = extract<39:32>(v2056)
  t118 = extract<31:24>(v2056)
  t119 = extract<23:16>(v2056)
  t120 = extract<15:8>(v2056)
  t121 = extract<63:56>(v2051)
  t122 = extract<55:48>(v2051)
  t123 = extract<47:40>(v2051)
  t124 = extract<39:32>(v2051)
  t125 = extract<31:24>(v2051)
  t126 = extract<23:16>(v2051)
  t127 = extract<15:8>(v2051)
  t128 = extract<63:56>(v2053)
  t129 = extract<55:48>(v2053)
  t130 = extract<47:40>(v2053)
  t131 = extract<39:32>(v2053)
  t132 = extract<31:24>(v2053)
  t133 = extract<23:16>(v2053)
  t134 = extract<15:8>(v2053)
  t135 = extract<63:56>(v2055)
  t136 = extract<55:48>(v2055)
  t137 = extract<47:40>(v2055)
  t138 = extract<39:32>(v2055)
  t139 = extract<31:24>(v2055)
  t140 = extract<23:16>(v2055)
  t141 = extract<15:8>(v2055)
  t142 = extract<63:56>(v2057)
  t143 = extract<55:48>(v2057)
  t144 = extract<47:40>(v2057)
  t145 = extract<39:32>(v2057)
  t146 = extract<31:24>(v2057)
  t147 = extract<23:16>(v2057)
  t148 = extract<15:8>(v2057)
  t149 = extract<63:56>(v2403)
  t150 = extract<55:48>(v2403)
  t151 = extract<47:40>(v2403)
  t152 = extract<39:32>(v2403)
  t153 = extract<31:24>(v2403)
  t154 = extract<23:16>(v2403)
  t155 = extract<15:8>(v2403)
  t156 = extract<63:56>(v2059)
  t157 = extract<55:48>(v2059)
  t158 = extract<47:40>(v2059)
  t159 = extract<39:32>(v2059)
  t160 = extract<31:24>(v2059)
  t161 = extract<23:16>(v2059)
  t162 = extract<15:8>(v2059)
  t163 = extract<63:56>(v2049)
  t164 = extract<55:48>(v2049)
  t165 = extract<47:40>(v2049)
  t166 = extract<39:32>(v2049)
  t167 = extract<31:24>(v2049)
  t168 = extract<23:16>(v2049)
  t169 = extract<15:8>(v2049)
  t170 = extract<63:56>(v2951)
  t171 = extract<55:48>(v2951)
  t172 = extract<47:40>(v2951)
  t173 = extract<39:32>(v2951)
  t174 = extract<31:24>(v2951)
  t175 = extract<23:16>(v2951)
  t176 = extract<15:8>(v2951)
  t177 = extract<63:56>(v3523)
  t178 = extract<55:48>(v3523)
  t179 = extract<47:40>(v3523)
  t180 = extract<39:32>(v3523)
  t181 = extract<31:24>(v3523)
  t182 = extract<23:16>(v3523)
  t183 = extract<15:8>(v3523)
  t184 = extract<63:56>(v3536)
  t185 = extract<55:48>(v3536)
  t186 = extract<47:40>(v3536)
  t187 = extract<39:32>(v3536)
  t188 = extract<31:24>(v3536)
  t189 = extract<23:16>(v3536)
  t190 = extract<15:8>(v3536)
  t191 = extract<63:56>(v3551)
  t192 = extract<55:48>(v3551)
  t193 = extract<47:40>(v3551)
  t194 = extract<39:32>(v3551)
  t195 = extract<31:24>(v3551)
  t196 = extract<23:16>(v3551)
  t197 = extract<15:8>(v3551)
  t198 = extract<63:56>(v3564)
  t199 = extract<55:48>(v3564)
  t200 = extract<47:40>(v3564)
  t201 = extract<39:32>(v3564)
  t202 = extract<31:24>(v3564)
  t203 = extract<23:16>(v3564)
  t204 = extract<15:8>(v3564)
  t205 = extract<63:56>(v3577)
  t206 = extract<55:48>(v3577)
  t207 = extract<47:40>(v3577)
  t208 = extract<39:32>(v3577)
  t209 = extract<31:24>(v3577)
  t210 = extract<23:16>(v3577)
  t211 = extract<15:8>(v3577)
  t212 = extract<63:56>(v3590)
  t213 = extract<55:48>(v3590)
  t214 = extract<47:40>(v3590)
  t215 = extract<39:32>(v3590)
  t216 = extract<31:24>(v3590)
  t217 = extract<23:16>(v3590)
  t218 = extract<15:8>(v3590)
  t219 = extract<63:56>(v3603)
  t220 = extract<55:48>(v3603)
  t221 = extract<47:40>(v3603)
  t222 = extract<39:32>(v3603)
  t223 = extract<31:24>(v3603)
  t224 = extract<23:16>(v3603)
  t225 = extract<15:8>(v3603)
  t226 = extract<63:56>(v3616)
  t227 = extract<55:48>(v3616)
  t228 = extract<47:40>(v3616)
  t229 = extract<39:32>(v3616)
  t230 = extract<31:24>(v3616)
  t231 = extract<23:16>(v3616)
  t232 = extract<15:8>(v3616)
  t233 = extract<63:56>(v3655)
  t234 = extract<55:48>(v3655)
  t235 = extract<47:40>(v3655)
  t236 = extract<39:32>(v3655)
  t237 = extract<31:24>(v3655)
  t238 = extract<23:16>(v3655)
  t239 = extract<15:8>(v3655)
  t240 = extract<63:56>(v5444)
  t241 = extract<55:48>(v5444)
  t242 = extract<47:40>(v5444)
  t243 = extract<39:32>(v5444)
  t244 = extract<31:24>(v5444)
  t245 = extract<23:16>(v5444)
  t246 = extract<15:8>(v5444)
  t247 = extract<63:56>(v5528)
  t248 = extract<55:48>(v5528)
  t249 = extract<47:40>(v5528)
  t250 = extract<39:32>(v5528)
  t251 = extract<31:24>(v5528)
  t252 = extract<23:16>(v5528)
  t253 = extract<15:8>(v5528)
  t254 = extract<63:56>(v5643)
  t255 = extract<55:48>(v5643)
  t256 = extract<47:40>(v5643)
  t257 = extract<39:32>(v5643)
  t258 = extract<31:24>(v5643)
  t259 = extract<23:16>(v5643)
  t260 = extract<15:8>(v5643)
  t261 = extract<63:56>(v5854)
  t262 = extract<55:48>(v5854)
  t263 = extract<47:40>(v5854)
  t264 = extract<39:32>(v5854)
  t265 = extract<31:24>(v5854)
  t266 = extract<23:16>(v5854)
  t267 = extract<15:8>(v5854)
  t268 = extract<63:56>(v5909)
  t269 = extract<55:48>(v5909)
  t270 = extract<47:40>(v5909)
  t271 = extract<39:32>(v5909)
  t272 = extract<31:24>(v5909)
  t273 = extract<23:16>(v5909)
  t274 = extract<15:8>(v5909)
  t275 = extract<63:56>(v5889)
  t276 = extract<55:48>(v5889)
  t277 = extract<47:40>(v5889)
  t278 = extract<39:32>(v5889)
  t279 = extract<31:24>(v5889)
  t280 = extract<23:16>(v5889)
  t281 = extract<15:8>(v5889)
  t282 = extract<63:56>(v6334)
  t283 = extract<55:48>(v6334)
  t284 = extract<47:40>(v6334)
  t285 = extract<39:32>(v6334)
  t286 = extract<31:24>(v6334)
  t287 = extract<23:16>(v6334)
  t288 = extract<15:8>(v6334)
  t289 = extract<63:56>(v6474)
  t290 = extract<55:48>(v6474)
  t291 = extract<47:40>(v6474)
  t292 = extract<39:32>(v6474)
  t293 = extract<31:24>(v6474)
  t294 = extract<23:16>(v6474)
  t295 = extract<15:8>(v6474)
  t296 = extract<63:56>(v6910)
  t297 = extract<55:48>(v6910)
  t298 = extract<47:40>(v6910)
  t299 = extract<39:32>(v6910)
  t300 = extract<31:24>(v6910)
  t301 = extract<23:16>(v6910)
  t302 = extract<15:8>(v6910)
  t303 = extract<63:56>(v7411)
  t304 = extract<55:48>(v7411)
  t305 = extract<47:40>(v7411)
  t306 = extract<39:32>(v7411)
  t307 = extract<31:24>(v7411)
  t308 = extract<23:16>(v7411)
  t309 = extract<15:8>(v7411)
  t310 = extract<63:56>(v7424)
  t311 = extract<55:48>(v7424)
  t312 = extract<47:40>(v7424)
  t313 = extract<39:32>(v7424)
  t314 = extract<31:24>(v7424)
  t315 = extract<23:16>(v7424)
  t316 = extract<15:8>(v7424)
  t317 = extract<63:56>(v7450)
  t318 = extract<55:48>(v7450)
  t319 = extract<47:40>(v7450)
  t320 = extract<39:32>(v7450)
  t321 = extract<31:24>(v7450)
  t322 = extract<23:16>(v7450)
  t323 = extract<15:8>(v7450)
  t324 = extract<63:56>(v7478)
  t325 = extract<55:48>(v7478)
  t326 = extract<47:40>(v7478)
  t327 = extract<39:32>(v7478)
  t328 = extract<31:24>(v7478)
  t329 = extract<23:16>(v7478)
  t330 = extract<15:8>(v7478)
  t331 = extract<63:56>(v7491)
  t332 = extract<55:48>(v7491)
  t333 = extract<47:40>(v7491)
  t334 = extract<39:32>(v7491)
  t335 = extract<31:24>(v7491)
  t336 = extract<23:16>(v7491)
  t337 = extract<15:8>(v7491)
  t338 = extract<63:56>(v7504)
  t339 = extract<55:48>(v7504)
  t340 = extract<47:40>(v7504)
  t341 = extract<39:32>(v7504)
  t342 = extract<31:24>(v7504)
  t343 = extract<23:16>(v7504)
  t344 = extract<15:8>(v7504)
  t345 = extract<63:56>(v7517)
  t346 = extract<55:48>(v7517)
  t347 = extract<47:40>(v7517)
  t348 = extract<39:32>(v7517)
  t349 = extract<31:24>(v7517)
  t350 = extract<23:16>(v7517)
  t351 = extract<15:8>(v7517)
  t352 = extract<63:56>(v7530)
  t353 = extract<55:48>(v7530)
  t354 = extract<47:40>(v7530)
  t355 = extract<39:32>(v7530)
  t356 = extract<31:24>(v7530)
  t357 = extract<23:16>(v7530)
  t358 = extract<15:8>(v7530)
  t359 = extract<63:56>(v7582)
  t360 = extract<55:48>(v7582)
  t361 = extract<47:40>(v7582)
  t362 = extract<39:32>(v7582)
  t363 = extract<31:24>(v7582)
  t364 = extract<23:16>(v7582)
  t365 = extract<15:8>(v7582)
  t366 = extract<63:56>(v11033)
  t367 = extract<55:48>(v11033)
  t368 = extract<47:40>(v11033)
  t369 = extract<39:32>(v11033)
  t370 = extract<31:24>(v11033)
  t371 = extract<23:16>(v11033)
  t372 = extract<15:8>(v11033)
  t373 = extract<31:0>(v11084)
  t374 = (v11101 & 0x1fffffff)
  t375 = -(v11104)
  t376 = (extract<31:0>(v11130) + extract<31:0>(v11152))
  t377 = (0x1fffffff & v11154)
  t378 = -(v11171)
  t379 = (v11154 & 0x1fffffff)
  t380 = ((((((~(v11146) & ~(v11150)) == 1) ? 0x1 : 0x0) & ((v11232 == 1) ? 0x1 : 0x0)) | (((~(v11219) & ~(v11223)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v11209))
  t381 = zext<?>(v11267)
  t382 = extract<63:56>(v11627)
  t383 = extract<55:48>(v11627)
  t384 = extract<47:40>(v11627)
  t385 = extract<39:32>(v11627)
  t386 = extract<31:24>(v11627)
  t387 = extract<23:16>(v11627)
  t388 = extract<15:8>(v11627)
  t389 = extract<63:56>(v11705)
  t390 = extract<55:48>(v11705)
  t391 = extract<47:40>(v11705)
  t392 = extract<39:32>(v11705)
  t393 = extract<31:24>(v11705)
  t394 = extract<23:16>(v11705)
  t395 = extract<15:8>(v11705)
  t396 = extract<63:56>(v11949)
  t397 = extract<55:48>(v11949)
  t398 = extract<47:40>(v11949)
  t399 = extract<39:32>(v11949)
  t400 = extract<31:24>(v11949)
  t401 = extract<23:16>(v11949)
  t402 = extract<15:8>(v11949)
  t403 = extract<63:56>(v12193)
  t404 = extract<55:48>(v12193)
  t405 = extract<47:40>(v12193)
  t406 = extract<39:32>(v12193)
  t407 = extract<31:24>(v12193)
  t408 = extract<23:16>(v12193)
  t409 = extract<15:8>(v12193)
  t410 = extract<63:56>(v12332)
  t411 = extract<55:48>(v12332)
  t412 = extract<47:40>(v12332)
  t413 = extract<39:32>(v12332)
  t414 = extract<31:24>(v12332)
  t415 = extract<23:16>(v12332)
  t416 = extract<15:8>(v12332)
  t417 = extract<63:56>(v12471)
  t418 = extract<55:48>(v12471)
  t419 = extract<47:40>(v12471)
  t420 = extract<39:32>(v12471)
  t421 = extract<31:24>(v12471)
  t422 = extract<23:16>(v12471)
  t423 = extract<15:8>(v12471)
  t424 = extract<63:56>(v13220)
  t425 = extract<55:48>(v13220)
  t426 = extract<47:40>(v13220)
  t427 = extract<39:32>(v13220)
  t428 = extract<31:24>(v13220)
  t429 = extract<23:16>(v13220)
  t430 = extract<15:8>(v13220)
  t431 = extract<63:56>(v13249)
  t432 = extract<55:48>(v13249)
  t433 = extract<47:40>(v13249)
  t434 = extract<39:32>(v13249)
  t435 = extract<31:24>(v13249)
  t436 = extract<23:16>(v13249)
  t437 = extract<15:8>(v13249)
  t438 = extract<63:56>(v12609)
  t439 = extract<55:48>(v12609)
  t440 = extract<47:40>(v12609)
  t441 = extract<39:32>(v12609)
  t442 = extract<31:24>(v12609)
  t443 = extract<23:16>(v12609)
  t444 = extract<15:8>(v12609)
  t445 = extract<63:56>(v13674)
  t446 = extract<55:48>(v13674)
  t447 = extract<47:40>(v13674)
  t448 = extract<39:32>(v13674)
  t449 = extract<31:24>(v13674)
  t450 = extract<23:16>(v13674)
  t451 = extract<15:8>(v13674)
  t452 = extract<63:56>(v14164)
  t453 = extract<55:48>(v14164)
  t454 = extract<47:40>(v14164)
  t455 = extract<39:32>(v14164)
  t456 = extract<31:24>(v14164)
  t457 = extract<23:16>(v14164)
  t458 = extract<15:8>(v14164)
  t459 = extract<63:56>(v14140)
  t460 = extract<55:48>(v14140)
  t461 = extract<47:40>(v14140)
  t462 = extract<39:32>(v14140)
  t463 = extract<31:24>(v14140)
  t464 = extract<23:16>(v14140)
  t465 = extract<15:8>(v14140)
  t466 = extract<63:56>(v14170)
  t467 = extract<55:48>(v14170)
  t468 = extract<47:40>(v14170)
  t469 = extract<39:32>(v14170)
  t470 = extract<31:24>(v14170)
  t471 = extract<23:16>(v14170)
  t472 = extract<15:8>(v14170)
  t473 = extract<63:56>(v14178)
  t474 = extract<55:48>(v14178)
  t475 = extract<47:40>(v14178)
  t476 = extract<39:32>(v14178)
  t477 = extract<31:24>(v14178)
  t478 = extract<23:16>(v14178)
  t479 = extract<15:8>(v14178)
  t480 = extract<31:0>(v14184)
  t481 = extract<31:0>(v14134)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14267568b: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1423b2ae6: mov rbp, rsp
    rbp = v2770;

    // 0x1423b2af0: mov rcx, qword ptr [r12 + 0xa8]
    rcx = v2315;

    // 0x1423b2af8: mov r9, qword ptr [r12 + 0xc0]
    r9 = v2390;

    // 0x1423b2b07: mov r15, qword ptr [r12 + 0x198]
    r15 = v2731;

    // 0x1423b2b2f: mov r11, rsi
    r11 = v2835;

    // 0x1423b2b59: mov rsi, rdi
    rsi = v2882;

    // 0x1423b2b6c: imul r8, rax
    r8 = v2902;

    // 0x1423b2b9a: add r9, qword ptr [r12 + 0x158]
    r9 = t1;

    // 0x1423b2c14: mov rax, r10
    rax = v3097;

    // 0x1423b2c2b: sub r9, rdi
    r9 = v3121;

    // 0x1423b2c3e: add rsi, rdi
    rsi = v3147;

    // 0x1423b2c45: add rsi, r10
    rsi = v3155;

    // 0x1423b2c48: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2406;

    // 0x1423b2c5a: mov r10, rcx
    r10 = v3175;

    // 0x1423b2c5d: mov r13, rcx
    r13 = v3175;

    // 0x1423b2c60: xor r10, rdi
    r10 = v3177;

    // 0x1423b2c67: mov rcx, r10
    rcx = v3190;

    // 0x1423b2c6e: mov r9, r10
    r9 = v3190;

    // 0x1423b2c82: mov rbx, r13
    rbx = v3181;

    // 0x1423b2c85: xor rbx, r11
    rbx = v3219;

    // 0x1423b2c8c: mov rcx, rbx
    rcx = v3230;

    // 0x1423b2c93: mov r14, rbx
    r14 = v3230;

    // 0x1423b2cb5: mov r11, r13
    r11 = v3181;

    // 0x1423b2cb8: xor r11, r10
    r11 = v3281;

    // 0x1423b2cbf: mov rcx, r11
    rcx = v3292;

    // 0x1423b2cc6: mov rdi, r11
    rdi = v3292;

    // 0x1423b2ce4: mov r11, r13
    r11 = v3181;

    // 0x1423b2ce7: xor r11, r10
    r11 = v3339;

    // 0x1423b2cee: mov rcx, r11
    rcx = v3350;

    // 0x1423b2cf5: mov rbx, r11
    rbx = v3350;

    // 0x1423b2d4c: mov r14, r13
    r14 = v3181;

    // 0x1423b2d4f: xor r14, r10
    r14 = v3459;

    // 0x1423b2d56: mov rcx, r14
    rcx = v3470;

    // 0x1423b2d5d: mov r11, r14
    r11 = v3470;

    // 0x1423b2d6e: mov rcx, qword ptr [r12]
    rcx = v2710;

    // 0x1423b2d79: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x1423b2d82: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x1423b2d93: mov rcx, qword ptr [r12 + 0x50]
    rcx = v2054;

    // 0x1423b2d9f: mov rcx, qword ptr [r12 + 0x88]
    rcx = v2058;

    // 0x1423b2dab: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v2051;

    // 0x1423b2dba: mov rcx, qword ptr [r12 + 0x100]
    rcx = v2055;

    // 0x1423b2dc9: mov rcx, qword ptr [r12 + 0x120]
    rcx = v2057;

    // 0x1423b2dd8: mov rcx, qword ptr [r12 + 0x150]
    rcx = v2403;

    // 0x1423b2e02: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2049;

    // 0x1423b2e3b: mov r10, rdx
    r10 = v3716;

    // 0x1423b2e48: mov r8, rax
    r8 = v3549;

    // 0x1423b2e52: mov rcx, r8
    rcx = v3731;

    // 0x1423b2e59: mov r9, r8
    r9 = v3731;

    // 0x1423b2e60: shr r9, cl
    r9 = v3746;

    // 0x1423b2e66: mov r14, r10
    r14 = v3760;

    // 0x1423b2e81: mov r10, rax
    r10 = v3549;

    // 0x1423b2e8b: mov rcx, r10
    rcx = v3802;

    // 0x1423b2e92: mov rdx, r10
    rdx = v3802;

    // 0x1423b2ebd: mov r11, rax
    r11 = v3549;

    // 0x1423b2ec7: mov rcx, r11
    rcx = v3869;

    // 0x1423b2ece: mov r9, r11
    r9 = v3869;

    // 0x1423b2eec: mov r11, rax
    r11 = v3549;

    // 0x1423b2eef: mov r12, rax
    r12 = v3549;

    // 0x1423b2f00: mov rcx, r11
    rcx = v3940;

    // 0x1423b2f07: mov rbx, r11
    rbx = v3940;

    // 0x1423b2f47: mov rax, r8
    rax = v4029;

    // 0x1423b2f4a: mov r10, qword ptr [rbp - 0x10]
    r10 = v2867;

    // 0x1423b2f5f: sub r8, rdi
    r8 = v4053;

    // 0x1423b2f62: imul r8, rax
    r8 = v4055;

    // 0x1423b2f74: mov r11, rcx
    r11 = v4078;

    // 0x1423b2f85: mov r9, r12
    r9 = v3920;

    // 0x1423b2f8f: mov rcx, r9
    rcx = v4109;

    // 0x1423b2f96: mov r10, r9
    r10 = v4109;

    // 0x1423b2faa: add r8, rdi
    r8 = v4063;

    // 0x1423b2fc1: add rax, r8
    rax = v4156;

    // 0x1423b2fc4: mov r11, rax
    r11 = v4186;

    // 0x1423b2fd1: mov rdi, r13
    rdi = v3181;

    // 0x1423b2fd4: xor rdi, rdx
    rdi = v4196;

    // 0x1423b2fdb: mov rcx, rdi
    rcx = v4207;

    // 0x1423b2fe2: mov rax, rdi
    rax = v4207;

    // 0x1423b2ff6: mov r9, r13
    r9 = v3181;

    // 0x1423b2ff9: xor r9, r8
    r9 = v4236;

    // 0x1423b3000: mov rcx, r9
    rcx = v4247;

    // 0x1423b3007: mov r10, r9
    r10 = v4247;

    // 0x1423b3039: mov r8, r13
    r8 = v3181;

    // 0x1423b303c: xor r8, rdi
    r8 = v4314;

    // 0x1423b3043: mov rcx, r8
    rcx = v4325;

    // 0x1423b304a: mov r9, r8
    r9 = v4325;

    // 0x1423b306b: mov r10, qword ptr [rbp - 0x80]
    r10 = v3052;

    // 0x1423b3094: mov rbx, r8
    rbx = v4426;

    // 0x1423b30ae: mov r8, r13
    r8 = v3181;

    // 0x1423b30b1: xor r8, rdi
    r8 = v4441;

    // 0x1423b30b8: mov rcx, r8
    rcx = v4463;

    // 0x1423b30bf: mov r9, r8
    r9 = v4463;

    // 0x1423b30ff: mov r8, rsi
    r8 = v4537;

    // 0x1423b310c: mov rsi, r13
    rsi = v3181;

    // 0x1423b310f: xor rsi, rdx
    rsi = v4546;

    // 0x1423b3116: mov rcx, rsi
    rcx = v4557;

    // 0x1423b311d: mov rdi, rsi
    rdi = v4557;

    // 0x1423b3138: mov rax, rdi
    rax = v4597;

    // 0x1423b313b: mov r10, r11
    r10 = v4194;

    // 0x1423b3148: mov r14, rbx
    r14 = v4430;

    // 0x1423b3152: sub rax, rbx
    rax = v4630;

    // 0x1423b316c: mov rdx, r12
    rdx = v4529;

    // 0x1423b316f: xor rdx, rax
    rdx = v4669;

    // 0x1423b3176: mov rcx, rdx
    rcx = v4680;

    // 0x1423b317d: mov r11, rdx
    r11 = v4680;

    // 0x1423b3191: mov rdi, r12
    rdi = v4529;

    // 0x1423b3194: xor rdi, rsi
    rdi = v4709;

    // 0x1423b319b: mov rcx, rdi
    rcx = v4720;

    // 0x1423b31a2: mov r9, rdi
    r9 = v4720;

    // 0x1423b31ba: mov rcx, rbx
    rcx = v4661;

    // 0x1423b31c8: mov rbx, r8
    rbx = v4544;

    // 0x1423b31d2: mov rdi, qword ptr [rbp - 0x70]
    rdi = v3097;

    // 0x1423b31dd: add r8, r10
    r8 = v4617;

    // 0x1423b31fb: mov r15, rax
    r15 = v4840;

    // 0x1423b3217: mov r9, rcx
    r9 = v4883;

    // 0x1423b322b: mov rdx, r12
    rdx = v4529;

    // 0x1423b322e: xor rdx, rax
    rdx = v4898;

    // 0x1423b3235: mov rcx, rdx
    rcx = v4909;

    // 0x1423b323c: mov rsi, rdx
    rsi = v4909;

    // 0x1423b326f: mov rdx, r12
    rdx = v4529;

    // 0x1423b3272: xor rdx, rax
    rdx = v4972;

    // 0x1423b3279: mov rcx, rdx
    rcx = v4983;

    // 0x1423b3280: mov rsi, rdx
    rsi = v4983;

    // 0x1423b32c0: or r13, rbx
    r13 = v4788;

    // 0x1423b32d1: mov r14, qword ptr [rbp - 0x38]
    r14 = v3022;

    // 0x1423b32d5: or r14, rdx
    r14 = v5114;

    // 0x1423b32d8: mov rax, qword ptr [rbp - 0x18]
    rax = v3564;

    // 0x1423b32dc: sub rax, r12
    rax = v5123;

    // 0x1423b32df: mov r9, r15
    r9 = v4846;

    // 0x1423b32e2: or r9, qword ptr [rbp - 0x10]
    r9 = v4413;

    // 0x1423b32e6: or rdx, qword ptr [rbp - 0xa8]
    rdx = v2835;

    // 0x1423b32ed: or r9, rdx
    r9 = v5142;

    // 0x1423b32f0: mov rdi, qword ptr [rbp - 0x50]
    rdi = v4078;

    // 0x1423b32f4: or rdi, r9
    rdi = v5149;

    // 0x1423b32f7: or rdi, r13
    rdi = v5087;

    // 0x1423b32fe: add rax, r12
    rax = v4529;

    // 0x1423b330f: mov rbx, r12
    rbx = v4529;

    // 0x1423b3312: xor rbx, r15
    rbx = v5195;

    // 0x1423b3319: mov rcx, rbx
    rcx = v5206;

    // 0x1423b3320: mov rax, rbx
    rax = v5206;

    // 0x1423b334d: sub rax, qword ptr [rbp - 0xc8]
    rax = v5270;

    // 0x1423b3354: sub rax, qword ptr [rbp - 0xd0]
    rax = v5278;

    // 0x1423b335b: sub rax, r10
    rax = v5286;

    // 0x1423b3372: add r8, r10
    r8 = v5312;

    // 0x1423b337a: add r8, rbx
    r8 = v5320;

    // 0x1423b3387: mov rax, qword ptr [rbp - 0x30]
    rax = v3523;

    // 0x1423b338b: imul r10, rax
    r10 = t2;

    // 0x1423b338f: mov r12, qword ptr [rbp - 0xf8]
    r12 = v3590;

    // 0x1423b3396: sub r10, r12
    r10 = t3;

    // 0x1423b3399: mov r15, qword ptr [rbp - 0x78]
    r15 = v4035;

    // 0x1423b339d: imul r10, r15
    r10 = v5350;

    // 0x1423b33a1: sub rax, r12
    rax = t4;

    // 0x1423b33a4: sub rax, r10
    rax = t5;

    // 0x1423b33a7: add r10, r12
    r10 = t6;

    // 0x1423b33aa: mov rbx, qword ptr [rbp - 0x60]
    rbx = v4840;

    // 0x1423b33ae: or r14, rbx
    r14 = v5116;

    // 0x1423b33b1: or r14, r13
    r14 = v5390;

    // 0x1423b33b4: or r13, rbx
    r13 = v5388;

    // 0x1423b33b7: mov rcx, qword ptr [rbp - 0x10]
    rcx = v4413;

    // 0x1423b33bb: mov rbx, qword ptr [rbp - 0x50]
    rbx = v4078;

    // 0x1423b33bf: or rcx, rbx
    rcx = v5413;

    // 0x1423b33c2: or rcx, r13
    rcx = v5404;

    // 0x1423b33cd: add rax, r10
    rax = v5380;

    // 0x1423b33e8: mov r11, qword ptr [rbp - 0x88]
    r11 = v2673;

    // 0x1423b33f6: mov r10, qword ptr [rbp - 0x20]
    r10 = v3616;

    // 0x1423b33fa: mov rax, qword ptr [rbp - 0x108]
    rax = v3536;

    // 0x1423b3401: sub rax, r10
    rax = t7;

    // 0x1423b3404: or rcx, r15
    rcx = v5358;

    // 0x1423b3407: imul rcx, rax
    rcx = v5509;

    // 0x1423b340b: add rcx, r10
    rcx = t8;

    // 0x1423b3412: mov r15, r11
    r15 = v5481;

    // 0x1423b3430: mov rax, qword ptr [rbp - 0xa0]
    rax = v2794;

    // 0x1423b343e: imul r14, r8
    r14 = v5567;

    // 0x1423b3464: mov rax, qword ptr [rbp - 0x18]
    rax = v5176;

    // 0x1423b3487: add r10, r8
    r10 = v5633;

    // 0x1423b348a: imul r10, qword ptr [rbp - 0x110]
    r10 = t9;

    // 0x1423b3499: mov r8, rbx
    r8 = v5413;

    // 0x1423b349c: mov rax, rbx
    rax = v5413;

    // 0x1423b349f: or r8, qword ptr [rbp - 0x68]
    r8 = v4544;

    // 0x1423b34a3: or r8, r9
    r8 = v5149;

    // 0x1423b34b4: mov r14, qword ptr [rbp - 0xd8]
    r14 = v3181;

    // 0x1423b34d5: add rbx, r10
    rbx = v5682;

    // 0x1423b34dc: add rsi, r14
    rsi = v5706;

    // 0x1423b34e3: add r8, rsi
    r8 = v5710;

    // 0x1423b34eb: add r8, rbx
    r8 = v5698;

    // 0x1423b3503: imul r8, r12
    r8 = t10;

    // 0x1423b3507: or rdx, rax
    rdx = v5660;

    // 0x1423b350a: mov r11, rax
    r11 = v5660;

    // 0x1423b351b: mov rcx, rdx
    rcx = v5770;

    // 0x1423b3522: add rcx, r8
    rcx = v5757;

    // 0x1423b352d: imul rsi, r12
    rsi = t11;

    // 0x1423b353b: add r8, rsi
    r8 = t12;

    // 0x1423b353e: imul r12, r10
    r12 = t13;

    // 0x1423b3542: add r8, rdx
    r8 = v5802;

    // 0x1423b3545: add r12, rdx
    r12 = v5810;

    // 0x1423b354d: add rcx, r8
    rcx = v5782;

    // 0x1423b3550: sub r12, r8
    r12 = v5822;

    // 0x1423b3557: add r12, rcx
    r12 = v5834;

    // 0x1423b3579: add r14, rax
    r14 = v5879;

    // 0x1423b357c: imul r14, qword ptr [rbp - 0x118]
    r14 = t14;

    // 0x1423b359c: add rcx, rax
    rcx = v5899;

    // 0x1423b359f: imul rcx, qword ptr [rbp - 0x20]
    rcx = t15;

    // 0x1423b35b7: add rax, rdi
    rax = v5928;

    // 0x1423b35c8: mov rax, qword ptr [rbp - 0x90]
    rax = v3642;

    // 0x1423b35cf: mov rcx, rax
    rcx = v5951;

    // 0x1423b35e0: mov r12, rax
    r12 = v5951;

    // 0x1423b35ea: add rdx, rcx
    rdx = v5955;

    // 0x1423b35ed: mov r9, qword ptr [rbp - 0x98]
    r9 = v3629;

    // 0x1423b35f8: add rsi, rdx
    rsi = v5979;

    // 0x1423b35fb: mov rax, qword ptr [rbp - 0xc0]
    rax = v5094;

    // 0x1423b3610: or r8, r11
    r8 = v5768;

    // 0x1423b3613: mov r13, r8
    r13 = v6019;

    // 0x1423b3624: mov rbx, r8
    rbx = v6028;

    // 0x1423b3635: mov rax, r8
    rax = v6028;

    // 0x1423b363b: mov r11, rax
    r11 = v6044;

    // 0x1423b363e: add rdx, rbx
    rdx = v6036;

    // 0x1423b3645: mov rbx, r13
    rbx = v6059;

    // 0x1423b364c: add rbx, rdx
    rbx = v6051;

    // 0x1423b364f: add r11, qword ptr [rbp - 0x40]
    r11 = v5963;

    // 0x1423b3660: mov rax, r12
    rax = v5961;

    // 0x1423b3674: mov rdi, rax
    rdi = v6103;

    // 0x1423b3677: add rdx, rcx
    rdx = v6097;

    // 0x1423b367e: add rsi, rdx
    rsi = v6110;

    // 0x1423b368f: mov rax, r8
    rax = v6028;

    // 0x1423b3695: mov r8, rax
    r8 = v6138;

    // 0x1423b3698: add rdx, r10
    rdx = v6130;

    // 0x1423b369f: add r13, rdx
    r13 = v6145;

    // 0x1423b36a2: mov rax, qword ptr [rbp - 0x80]
    rax = v3052;

    // 0x1423b36a6: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v2807;

    // 0x1423b36af: add rdi, r8
    rdi = v6143;

    // 0x1423b36bd: add r11, rdi
    r11 = v6196;

    // 0x1423b36c3: mov r12, qword ptr [rbp - 0x88]
    r12 = v2673;

    // 0x1423b36d8: mov rax, qword ptr [rbp - 0x70]
    rax = v3097;

    // 0x1423b36e3: mov r14, qword ptr [rbp - 0xe0]
    r14 = v4883;

    // 0x1423b36ed: mov rax, rcx
    rax = v6240;

    // 0x1423b36f0: mov r10, qword ptr [rbp - 0x68]
    r10 = v4544;

    // 0x1423b36fa: mov rax, qword ptr [rbp - 0x90]
    rax = v3642;

    // 0x1423b3712: add rdx, r15
    rdx = v6285;

    // 0x1423b3715: mov rcx, qword ptr [rbp - 0x98]
    rcx = v3629;

    // 0x1423b3720: add rcx, rdx
    rcx = v6296;

    // 0x1423b3723: add rax, r8
    rax = v6143;

    // 0x1423b3729: mov rdx, qword ptr [rbp - 0x18]
    rdx = v5909;

    // 0x1423b3735: sub rax, rdi
    rax = v6318;

    // 0x1423b3738: sbb rcx, rsi
    rcx = v6326;

    // 0x1423b373b: mov rdx, qword ptr [rbp - 0x20]
    rdx = v5930;

    // 0x1423b374f: add rax, r11
    rax = v6200;

    // 0x1423b376f: mov rdx, qword ptr [rbp - 0x128]
    rdx = v3655;

    // 0x1423b3776: imul rax, rdx
    rax = t16;

    // 0x1423b377a: mov rcx, qword ptr [rbp - 0x130]
    rcx = v3551;

    // 0x1423b3781: sub rax, rcx
    rax = t17;

    // 0x1423b3784: mov rdi, qword ptr [rbp - 0x78]
    rdi = v4035;

    // 0x1423b3788: imul rax, rdi
    rax = v6432;

    // 0x1423b378c: sub rdx, rcx
    rdx = t18;

    // 0x1423b378f: add rcx, rax
    rcx = t19;

    // 0x1423b3792: sub rdx, rax
    rdx = t20;

    // 0x1423b379a: add rdx, rcx
    rdx = v6454;

    // 0x1423b37af: mov rcx, qword ptr [rbp - 0x138]
    rcx = v3415;

    // 0x1423b37b9: imul rax, rdi
    rax = v6497;

    // 0x1423b37cd: mov r9, qword ptr [rbp - 0x10]
    r9 = v4413;

    // 0x1423b37d5: mov rcx, qword ptr [rbp - 0x100]
    rcx = v4597;

    // 0x1423b37df: sub rcx, rdx
    rcx = v6535;

    // 0x1423b37f7: add rcx, rax
    rcx = v6509;

    // 0x1423b37fa: mov r8, qword ptr [rbp - 0x28]
    r8 = v5252;

    // 0x1423b3801: sub r8, rdx
    r8 = v6577;

    // 0x1423b3804: sub r8, rsi
    r8 = v6585;

    // 0x1423b3814: mov rbx, qword ptr [rbp - 0x60]
    rbx = v4840;

    // 0x1423b381c: sub r8, rax
    r8 = v6593;

    // 0x1423b3833: add rcx, rax
    rcx = v6635;

    // 0x1423b3843: mov r11, qword ptr [rbp - 0x48]
    r11 = v5069;

    // 0x1423b384b: add rax, rdx
    rax = v6653;

    // 0x1423b3856: mov r8, qword ptr [rbp - 0x120]
    r8 = v3760;

    // 0x1423b385d: mov rax, r8
    rax = v6686;

    // 0x1423b3878: add rcx, r8
    rcx = v6696;

    // 0x1423b387b: imul rcx, rdi
    rcx = v6698;

    // 0x1423b3894: sub r8, rdx
    r8 = v6710;

    // 0x1423b38a8: sub r8, rsi
    r8 = v6732;

    // 0x1423b38ca: sub r8, rdi
    r8 = v6754;

    // 0x1423b38d4: sub r8, r9
    r8 = v6782;

    // 0x1423b38d7: mov r10, r9
    r10 = v6798;

    // 0x1423b38da: mov r9, r8
    r9 = v6802;

    // 0x1423b38ee: add rax, qword ptr [rbp - 0xa0]
    rax = v2794;

    // 0x1423b38f8: add rax, rdx
    rax = v6836;

    // 0x1423b38fb: add rax, rsi
    rax = v6844;

    // 0x1423b38fe: add rax, rdi
    rax = v6852;

    // 0x1423b3901: add rax, r10
    rax = v6860;

    // 0x1423b3904: add rax, r8
    rax = v6868;

    // 0x1423b391f: pop rbp
    rbp = v2057;

    // 0x141d40c41: mov rbp, rsp
    rbp = v6915;

    // 0x141d40c4b: mov r15, qword ptr [r12 + 0xc0]
    r15 = v2390;

    // 0x141d40c53: mov rbx, qword ptr [r12 + 0xf0]
    rbx = v5734;

    // 0x141d40c5b: mov r14, qword ptr [r12 + 0x198]
    r14 = v6667;

    // 0x141d40c8d: mov rcx, r11
    rcx = v6982;

    // 0x141d40cb4: mov r8, rbx
    r8 = v6939;

    // 0x141d40cb7: xor r8, rdi
    r8 = v7023;

    // 0x141d40cbe: mov rcx, r8
    rcx = v7034;

    // 0x141d40cc5: mov r13, r8
    r13 = v7034;

    // 0x141d40cd9: mov r10, rbx
    r10 = v6939;

    // 0x141d40cdc: mov rax, rbx
    rax = v6939;

    // 0x141d40cdf: xor r10, r9
    r10 = v7063;

    // 0x141d40ce6: mov rcx, r10
    rcx = v7076;

    // 0x141d40ced: mov rbx, r10
    rbx = v7076;

    // 0x141d40d1f: mov r9, rax
    r9 = v7067;

    // 0x141d40d26: xor r9, r8
    r9 = v7143;

    // 0x141d40d2d: mov rcx, r9
    rcx = v7165;

    // 0x141d40d34: mov r10, r9
    r10 = v7165;

    // 0x141d40d5b: or rcx, rdi
    rcx = v7136;

    // 0x141d40d71: xor rax, rdi
    rax = v7255;

    // 0x141d40d78: mov rcx, rax
    rcx = v7264;

    // 0x141d40d7f: mov r9, rax
    r9 = v7264;

    // 0x141d40db3: mov rcx, r15
    rcx = v6937;

    // 0x141d40dcd: imul rsi, rcx
    rsi = v7015;

    // 0x141d40dd1: mov r9, rcx
    r9 = v7369;

    // 0x141d40dd7: mov rcx, qword ptr [r12]
    rcx = v5462;

    // 0x141d40deb: mov rax, qword ptr [rbp - 0x58]
    rax = v6960;

    // 0x141d40df3: mov rcx, qword ptr [r12 + 8]
    rcx = v5444;

    // 0x141d40dfc: mov rcx, qword ptr [r12 + 0x30]
    rcx = v5528;

    // 0x141d40e08: mov rcx, qword ptr [r12 + 0x48]
    rcx = v5595;

    // 0x141d40e14: mov rcx, qword ptr [r12 + 0x50]
    rcx = v2054;

    // 0x141d40e20: mov r10, qword ptr [r12 + 0x88]
    r10 = v5614;

    // 0x141d40e28: mov rdi, qword ptr [r12 + 0xa8]
    rdi = v2315;

    // 0x141d40e34: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v5643;

    // 0x141d40e43: mov rcx, qword ptr [r12 + 0xf8]
    rcx = v2053;

    // 0x141d40e4f: mov rcx, qword ptr [r12 + 0x100]
    rcx = v5854;

    // 0x141d40e5e: mov rcx, qword ptr [r12 + 0x120]
    rcx = v5889;

    // 0x141d40e6d: mov rcx, qword ptr [r12 + 0x150]
    rcx = v6334;

    // 0x141d40e7c: mov rcx, qword ptr [r12 + 0x158]
    rcx = v6363;

    // 0x141d40e8b: mov rcx, qword ptr [r12 + 0x168]
    rcx = v6392;

    // 0x141d40e9a: mov rcx, qword ptr [r12 + 0x160]
    rcx = v6384;

    // 0x141d40ea9: mov rcx, qword ptr [r12 + 0x170]
    rcx = v6474;

    // 0x141d40ecb: mov rsi, r11
    rsi = v6982;

    // 0x141d40ed1: mov rdx, rsi
    rdx = v7608;

    // 0x141d40ed4: mov rbx, rsi
    rbx = v7608;

    // 0x141d40eeb: mov rdx, rdi
    rdx = v7465;

    // 0x141d40f01: imul rsi, r9
    rsi = v7641;

    // 0x141d40f1f: mov rsi, rbx
    rsi = v7618;

    // 0x141d40f42: imul rdi, r9
    rdi = v7733;

    // 0x141d40f72: add r11, rcx
    r11 = v6982;

    // 0x141d40f82: mov rdx, r11
    rdx = v7816;

    // 0x141d40f88: mov rdi, rsi
    rdi = v7826;

    // 0x141d40fb3: imul rsi, r9
    rsi = v7858;

    // 0x141d40fcb: mov r10, r8
    r10 = v7903;

    // 0x141d41000: imul rdi, r9
    rdi = v7961;

    // 0x141d41007: mov rdi, r9
    rdi = v7380;

    // 0x141d4100a: mov rsi, r9
    rsi = v7380;

    // 0x141d4100d: imul rdi, r11
    rdi = v7816;

    // 0x141d41011: mov r13, rdi
    r13 = v7979;

    // 0x141d41041: imul r9, rsi
    r9 = v8004;

    // 0x141d4104c: mov r8, rax
    r8 = v8045;

    // 0x141d41060: add rax, rcx
    rax = v8064;

    // 0x141d41093: imul rdi, rsi
    rdi = v8099;

    // 0x141d4109a: mov rcx, qword ptr [rbp - 0x58]
    rcx = v6960;

    // 0x141d41102: mov rbx, qword ptr [rbp - 0x10]
    rbx = v7608;

    // 0x141d41106: mov rdi, rbx
    rdi = v8270;

    // 0x141d4111d: mov r13, qword ptr [rbp - 0x30]
    r13 = v7067;

    // 0x141d41121: mov r12, r13
    r12 = v8295;

    // 0x141d41124: xor r12, r9
    r12 = v8282;

    // 0x141d4112b: mov rcx, r12
    rcx = v8306;

    // 0x141d41132: mov rax, r12
    rax = v8306;

    // 0x141d4115a: mov r12, r13
    r12 = v8295;

    // 0x141d4115d: xor r12, r9
    r12 = v8356;

    // 0x141d41164: mov rcx, r12
    rcx = v8367;

    // 0x141d4116b: mov r8, r12
    r8 = v8367;

    // 0x141d41196: mov r11, r13
    r11 = v8295;

    // 0x141d41199: xor r11, rax
    r11 = v8423;

    // 0x141d411a0: mov rcx, r11
    rcx = v8434;

    // 0x141d411a7: mov r12, r11
    r12 = v8434;

    // 0x141d411d1: or rax, r9
    rax = v8416;

    // 0x141d411e4: mov r9, r13
    r9 = v8295;

    // 0x141d411e7: xor r9, rax
    r9 = v8524;

    // 0x141d411ee: mov rcx, r9
    rcx = v8535;

    // 0x141d411f5: mov r11, r9
    r11 = v8535;

    // 0x141d41222: mov rcx, rbx
    rcx = v8270;

    // 0x141d41246: mov r13, rcx
    r13 = v8608;

    // 0x141d41266: mov r14, qword ptr [rbp - 0x18]
    r14 = v7465;

    // 0x141d4126d: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v6937;

    // 0x141d41293: imul r10, r12
    r10 = v8337;

    // 0x141d4129e: mov r8, qword ptr [rbp - 0x50]
    r8 = v7977;

    // 0x141d412a2: imul r15, r8
    r15 = v8610;

    // 0x141d412ac: mov rdi, qword ptr [rbp - 0xe8]
    rdi = v8248;

    // 0x141d412b7: sub r14, r11
    r14 = v8792;

    // 0x141d412ca: add rsi, r11
    rsi = v8824;

    // 0x141d412cd: mov r10, qword ptr [rbp - 0x58]
    r10 = v6960;

    // 0x141d412d5: add rsi, rdx
    rsi = v8832;

    // 0x141d412ed: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v7543;

    // 0x141d412f8: mov r15, rdx
    r15 = v8871;

    // 0x141d4132b: mov r14, qword ptr [rbp - 0x38]
    r14 = v7463;

    // 0x141d4132f: add rdx, r14
    rdx = v8897;

    // 0x141d41336: sub rcx, rdx
    rcx = v8914;

    // 0x141d41339: add rdx, r15
    rdx = v8875;

    // 0x141d41340: mov rsi, r10
    rsi = v8840;

    // 0x141d41343: add rcx, rdx
    rcx = v8944;

    // 0x141d41367: imul rdx, r12
    rdx = v8979;

    // 0x141d4136b: mov rbx, r12
    rbx = v8751;

    // 0x141d4137f: imul rcx, r8
    rcx = v9013;

    // 0x141d4138a: sub rax, r10
    rax = v9025;

    // 0x141d4139a: add r9, r10
    r9 = v8703;

    // 0x141d413a1: add r9, rcx
    r9 = v9055;

    // 0x141d413b5: mov r9, qword ptr [rbp - 0x20]
    r9 = v6941;

    // 0x141d413dd: mov r12, rdi
    r12 = v8800;

    // 0x141d413ed: mov rdi, r9
    rdi = v9088;

    // 0x141d413f3: sub rcx, rdx
    rcx = v9141;

    // 0x141d4140a: add rax, rdx
    rax = v9167;

    // 0x141d4141e: add rcx, r10
    rcx = v9185;

    // 0x141d4142f: mov rax, r14
    rax = v8922;

    // 0x141d41432: xor rax, rdx
    rax = v9216;

    // 0x141d41439: mov rcx, rax
    rcx = v9227;

    // 0x141d41440: mov rsi, rax
    rsi = v9227;

    // 0x141d41457: mov r11, r14
    r11 = v8922;

    // 0x141d4145a: xor r11, r10
    r11 = v9263;

    // 0x141d41461: mov rcx, r11
    rcx = v9274;

    // 0x141d41468: mov rax, r11
    rax = v9274;

    // 0x141d41487: mov r10, r14
    r10 = v8922;

    // 0x141d4148a: mov r9, r14
    r9 = v8922;

    // 0x141d4148d: xor r10, rdx
    r10 = v9318;

    // 0x141d41494: mov rcx, r10
    rcx = v9331;

    // 0x141d4149b: mov r11, r10
    r11 = v9331;

    // 0x141d414c6: mov r10, r9
    r10 = v9322;

    // 0x141d414c9: xor r10, rdx
    r10 = v9387;

    // 0x141d414d0: mov rcx, r10
    rcx = v9398;

    // 0x141d414d7: mov r11, r10
    r11 = v9398;

    // 0x141d41521: mov r14, r9
    r14 = v9322;

    // 0x141d41524: xor r14, r11
    r14 = v9498;

    // 0x141d4152b: mov rcx, r14
    rcx = v9509;

    // 0x141d41532: mov r15, r14
    r15 = v9509;

    // 0x141d4155d: mov rsi, rax
    rsi = v9570;

    // 0x141d4156e: mov r8, qword ptr [rbp - 0x30]
    r8 = v7067;

    // 0x141d41572: mov rdx, r8
    rdx = v9592;

    // 0x141d41575: xor rdx, rax
    rdx = v9590;

    // 0x141d4157c: mov rcx, rdx
    rcx = v9603;

    // 0x141d41583: mov r9, rdx
    r9 = v9603;

    // 0x141d415b9: sub rdx, r10
    rdx = v9685;

    // 0x141d415c0: add rdx, r10
    rdx = v9661;

    // 0x141d415c3: mov r10, r9
    r10 = v9643;

    // 0x141d415c6: sub r10, rdx
    r10 = v9707;

    // 0x141d415d3: mov r13, r8
    r13 = v9592;

    // 0x141d415d6: mov r14, r8
    r14 = v9592;

    // 0x141d415d9: xor r14, r11
    r14 = v9717;

    // 0x141d415e0: mov rcx, r14
    rcx = v9730;

    // 0x141d415e7: mov rdi, r14
    rdi = v9730;

    // 0x141d4160f: mov r14, r8
    r14 = v9592;

    // 0x141d41612: xor r14, r11
    r14 = v9780;

    // 0x141d41619: mov rcx, r14
    rcx = v9791;

    // 0x141d41620: mov r10, r14
    r10 = v9791;

    // 0x141d41631: mov rcx, rbx
    rcx = v9001;

    // 0x141d41661: mov r11, r8
    r11 = v9592;

    // 0x141d41664: xor r11, rdi
    r11 = v9878;

    // 0x141d4166b: mov rcx, r11
    rcx = v9889;

    // 0x141d41672: mov r14, r11
    r14 = v9889;

    // 0x141d4169a: mov rsi, qword ptr [rbp - 0x98]
    rsi = v8147;

    // 0x141d416a5: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v8162;

    // 0x141d416b0: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v8177;

    // 0x141d416bb: mov rsi, rcx
    rsi = v9946;

    // 0x141d416d0: mov r11, r8
    r11 = v9592;

    // 0x141d416d3: xor r11, rdi
    r11 = v10019;

    // 0x141d416da: mov rcx, r11
    rcx = v10030;

    // 0x141d416e1: mov r14, r11
    r14 = v10030;

    // 0x141d416eb: mov rcx, qword ptr [rbp - 0x28]
    rcx = v8192;

    // 0x141d416f3: mov rcx, qword ptr [rbp - 0x60]
    rcx = v8207;

    // 0x141d41724: mov r11, r13
    r11 = v9719;

    // 0x141d41727: xor r11, rdi
    r11 = v10135;

    // 0x141d4172e: mov rcx, r11
    rcx = v10146;

    // 0x141d41735: mov rsi, r11
    rsi = v10146;

    // 0x141d41749: mov rbx, qword ptr [rbp - 0x88]
    rbx = v8846;

    // 0x141d41750: mov r14, qword ptr [rbp - 0x110]
    r14 = v8958;

    // 0x141d4176c: add rax, rdx
    rax = v9699;

    // 0x141d4176f: mov rdi, rsi
    rdi = v10203;

    // 0x141d41772: sub rdi, rax
    rdi = v10229;

    // 0x141d4177f: mov r11, r13
    r11 = v9719;

    // 0x141d41782: xor r11, r10
    r11 = v10239;

    // 0x141d41789: mov rcx, r11
    rcx = v10250;

    // 0x141d41790: mov rsi, r11
    rsi = v10250;

    // 0x141d417b8: mov r11, r13
    r11 = v9719;

    // 0x141d417bb: xor r11, r10
    r11 = v10300;

    // 0x141d417c2: mov rcx, r11
    rcx = v10311;

    // 0x141d417c9: mov rdi, r11
    rdi = v10311;

    // 0x141d417e7: mov r11, r13
    r11 = v9719;

    // 0x141d417ea: xor r11, r10
    r11 = v10358;

    // 0x141d417f1: mov rcx, r11
    rcx = v10369;

    // 0x141d417f8: mov r14, r11
    r14 = v10369;

    // 0x141d41833: mov r11, r13
    r11 = v9719;

    // 0x141d41836: xor r11, r10
    r11 = v10441;

    // 0x141d4183d: mov rcx, r11
    rcx = v10452;

    // 0x141d41844: mov r14, r11
    r14 = v10452;

    // 0x141d4187a: mov r15, qword ptr [rbp - 0x58]
    r15 = v6960;

    // 0x141d41893: sub r10, r9
    r10 = v10559;

    // 0x141d418ac: mov r14, r8
    r14 = v10600;

    // 0x141d418c0: mov r11, r13
    r11 = v9719;

    // 0x141d418c3: xor r11, rdi
    r11 = v10615;

    // 0x141d418ca: mov rcx, r11
    rcx = v10626;

    // 0x141d418d1: mov r8, r11
    r8 = v10626;

    // 0x141d418e5: mov r12, qword ptr [rbp - 0x90]
    r12 = v9067;

    // 0x141d418ec: mov rbx, qword ptr [rbp - 0x80]
    rbx = v9197;

    // 0x141d41905: mov rcx, r8
    rcx = v10683;

    // 0x141d41908: sub rcx, rax
    rcx = v10701;

    // 0x141d4190b: sub rcx, rdx
    rcx = v10703;

    // 0x141d4190e: sub rcx, r10
    rcx = v10711;

    // 0x141d41928: mov r8, r13
    r8 = v9719;

    // 0x141d4192b: xor r8, rdi
    r8 = v10737;

    // 0x141d41932: mov rcx, r8
    rcx = v10748;

    // 0x141d41939: mov r11, r8
    r11 = v10748;

    // 0x141d41955: mov rcx, r11
    rcx = v10788;

    // 0x141d41958: sub rcx, rax
    rcx = v10806;

    // 0x141d4195b: sub rcx, rdx
    rcx = v10808;

    // 0x141d41961: mov rdx, r15
    rdx = v10546;

    // 0x141d4196a: mov r11, rax
    r11 = v10828;

    // 0x141d41974: sub rcx, r10
    rcx = v10816;

    // 0x141d41977: sub rcx, rsi
    rcx = v10852;

    // 0x141d41987: add r9, qword ptr [rbp - 0x108]
    r9 = v7390;

    // 0x141d4198e: add r9, r10
    r9 = v10878;

    // 0x141d41991: add r9, rsi
    r9 = v10886;

    // 0x141d41994: mov rcx, qword ptr [rbp - 0x50]
    rcx = v7977;

    // 0x141d419af: add r9, rax
    r9 = v10928;

    // 0x141d419c0: mov r8, qword ptr [rbp - 0x48]
    r8 = v7411;

    // 0x141d419c4: imul rcx, r8
    rcx = t21;

    // 0x141d419c8: mov rax, qword ptr [rbp - 0x38]
    rax = v7463;

    // 0x141d419cc: sub rcx, rax
    rcx = v10959;

    // 0x141d419d4: add rcx, rax
    rcx = v10963;

    // 0x141d419d7: mov rax, r13
    rax = v9719;

    // 0x141d419da: sub rax, rcx
    rax = v10985;

    // 0x141d419e2: add rax, rcx
    rax = v10977;

    // 0x141d419ef: imul rdi, r8
    rdi = t22;

    // 0x141d419f3: sub rdi, rax
    rdi = v11009;

    // 0x141d419fb: sub r8, rax
    r8 = v10957;

    // 0x141d419fe: sub r8, rdi
    r8 = v11025;

    // 0x141d41a0e: add rsi, r8
    rsi = v11052;

    // 0x141d41a11: mov rcx, r11
    rcx = v10839;

    // 0x141d41a14: or rcx, qword ptr [rbp - 0x60]
    rcx = v10569;

    // 0x141d41a25: imul rdx, qword ptr [rbp - 0x70]
    rdx = t23;

    // 0x141d41a30: mov rbx, r13
    rbx = v9719;

    // 0x141d41a39: lea r9d, [rdx + r13]
    r9 = t24;

    // 0x141d41a3d: and r9d, r14d
    r9 = t25;

    // 0x141d41a4a: mov r12, rdx
    r12 = v11084;

    // 0x141d41a4d: shr r12, 0x1d
    r12 = t26;

    // 0x141d41a57: seta r10b
    r10 = t27;

    // 0x141d41a5b: add r12d, r10d
    r12 = t28;

    // 0x141d41a5e: add r13d, r12d
    r13 = t28;

    // 0x141d41a61: and r14d, r13d
    r14 = t29;

    // 0x141d41a64: shl r13, 0x1d
    r13 = t30;

    // 0x141d41a68: or r9, r13
    r9 = t31;

    // 0x141d41a6b: mov r11, rbx
    r11 = v11090;

    // 0x141d41a72: shr rdx, 0x3a
    rdx = t32;

    // 0x141d41a76: add dl, r11b
    rdx = v11202;

    // 0x141d41a7c: seta r11b
    r11 = t33;

    // 0x141d41a87: sete r14b
    r14 = t34;

    // 0x141d41a8b: and r10b, r14b
    r10 = t35;

    // 0x141d41a8e: or r10b, r11b
    r10 = t36;

    // 0x141d41a91: add r10b, dl
    r10 = t37;

    // 0x141d41a9e: and rdx, r9
    rdx = t38;

    // 0x141d41aa1: movzx r9d, r10b
    r9 = t39;

    // 0x141d41aa5: shl r9, 0x3a
    r9 = t40;

    // 0x141d41aa9: or rdx, r9
    rdx = t41;

    // 0x141d41aac: mov r9, rdx
    r9 = v11278;

    // 0x141d41aaf: sub r9, rax
    r9 = v11285;

    // 0x141d41ab2: sub r9, rdi
    r9 = v11287;

    // 0x141d41ab5: sub r9, r8
    r9 = v11295;

    // 0x141d41ab8: mov rax, qword ptr [rbp - 0x48]
    rax = v11033;

    // 0x141d41abc: sub rax, r8
    rax = v11311;

    // 0x141d41abf: mov r13, rcx
    r13 = v11068;

    // 0x141d41ac6: add rsi, r9
    rsi = v11323;

    // 0x141d41ac9: sub rax, r9
    rax = v11313;

    // 0x141d41acc: mov r12, qword ptr [rbp - 0x50]
    r12 = v10904;

    // 0x141d41ad4: add rax, rsi
    rax = v11327;

    // 0x141d41ad7: mov rbx, qword ptr [rbp - 0xf0]
    rbx = v6216;

    // 0x141d41ade: mov rdi, qword ptr [rbp - 0x68]
    rdi = v10936;

    // 0x141d41ae9: mov r10, qword ptr [rbp - 0x20]
    r10 = v6941;

    // 0x141d41afe: mov r9, qword ptr [rbp - 0xb0]
    r9 = v7424;

    // 0x141d41b05: imul rsi, r9
    rsi = t42;

    // 0x141d41b09: mov r8, r9
    r8 = v11404;

    // 0x141d41b13: and r9, rdi
    r9 = t43;

    // 0x141d41b1d: or r9, rax
    r9 = t44;

    // 0x141d41b20: sub r8, r9
    r8 = t45;

    // 0x141d41b23: mov rax, r8
    rax = v11441;

    // 0x141d41b2b: add r9, rax
    r9 = v11434;

    // 0x141d41b3b: sub rdi, r9
    rdi = t46;

    // 0x141d41b48: add r10, rdi
    r10 = t47;

    // 0x141d41b4b: mov r14, qword ptr [rbp - 0x18]
    r14 = v9667;

    // 0x141d41b53: add rax, r10
    rax = v11492;

    // 0x141d41b56: sub r8, rax
    r8 = v11441;

    // 0x141d41b59: mov r15, qword ptr [rbp - 0x40]
    r15 = v9833;

    // 0x141d41b5d: mov rax, r15
    rax = v11512;

    // 0x141d41b60: mov rcx, qword ptr [rbp - 0x28]
    rcx = v10524;

    // 0x141d41b64: or rax, rcx
    rax = v11516;

    // 0x141d41b79: mov r11, qword ptr [rbp - 0x128]
    r11 = v7450;

    // 0x141d41b80: imul rax, r11
    rax = t48;

    // 0x141d41b84: sub rax, r9
    rax = t49;

    // 0x141d41b87: sub rsi, r9
    rsi = t50;

    // 0x141d41b8a: add r9, r10
    r9 = v11455;

    // 0x141d41b8d: sub rax, r10
    rax = v11539;

    // 0x141d41b90: sub rsi, r10
    rsi = v11547;

    // 0x141d41b93: add r9, r8
    r9 = v11555;

    // 0x141d41b96: sub rax, r8
    rax = v11563;

    // 0x141d41b99: sub rsi, r8
    rsi = v11571;

    // 0x141d41ba0: add r9, rax
    r9 = v11579;

    // 0x141d41ba3: sub rsi, rax
    rsi = v11595;

    // 0x141d41baa: add rsi, r9
    rsi = v11607;

    // 0x141d41bb1: mov rax, r13
    rax = v11321;

    // 0x141d41bb4: or rax, r12
    rax = v11343;

    // 0x141d41bbe: mov rsi, qword ptr [rbp - 0xf8]
    rsi = v7437;

    // 0x141d41bd7: add r8, rsi
    r8 = v11666;

    // 0x141d41bde: imul rdi, r11
    rdi = t51;

    // 0x141d41be6: add rdi, r11
    rdi = v11533;

    // 0x141d41bf7: mov rdi, qword ptr [rbp - 0x38]
    rdi = v7463;

    // 0x141d41c03: add rsi, rdi
    rsi = v11726;

    // 0x141d41c1b: mov r11, qword ptr [rbp - 0x130]
    r11 = v7478;

    // 0x141d41c22: imul r10, r11
    r10 = t52;

    // 0x141d41c26: mov r8, r14
    r8 = v11490;

    // 0x141d41c37: mov rsi, r8
    rsi = v11767;

    // 0x141d41c3e: add rsi, r10
    rsi = v11761;

    // 0x141d41c4f: imul r9, r11
    r9 = t53;

    // 0x141d41c53: mov r10, r11
    r10 = v11759;

    // 0x141d41c56: imul r10, rdi
    r10 = t54;

    // 0x141d41c5d: imul rdi, r11
    rdi = t55;

    // 0x141d41c61: add rdi, qword ptr [rbp - 0x120]
    rdi = t56;

    // 0x141d41c68: add r9, r8
    r9 = v11793;

    // 0x141d41c6f: add rdi, r8
    rdi = v11814;

    // 0x141d41c72: sub r8, r9
    r8 = v11787;

    // 0x141d41c75: add r8, r10
    r8 = v11799;

    // 0x141d41c78: add rsi, r9
    rsi = v11779;

    // 0x141d41c7b: sub rdi, r9
    rdi = v11834;

    // 0x141d41c7e: mov r9, r8
    r9 = v11850;

    // 0x141d41c85: sub rdi, r9
    rdi = v11866;

    // 0x141d41c92: add rdi, r10
    rdi = t57;

    // 0x141d41c95: add rsi, r9
    rsi = v11858;

    // 0x141d41c98: sub r8, r9
    r8 = v11850;

    // 0x141d41ca3: add rsi, rdi
    rsi = v11898;

    // 0x141d41ca6: sub r8, rdi
    r8 = v11906;

    // 0x141d41cad: add r8, rsi
    r8 = v11929;

    // 0x141d41cc5: mov r11, qword ptr [rbp - 0x30]
    r11 = v7067;

    // 0x141d41ccd: mov r8, r14
    r8 = v11490;

    // 0x141d41cde: mov rsi, r8
    rsi = v11980;

    // 0x141d41ce5: add rsi, r10
    rsi = v11974;

    // 0x141d41cfa: add r9, r8
    r9 = v12000;

    // 0x141d41d01: add rsi, r9
    rsi = v12018;

    // 0x141d41d04: sub r8, r9
    r8 = v12000;

    // 0x141d41d07: mov r9, r11
    r9 = v11972;

    // 0x141d41d0e: add r9, r8
    r9 = v12030;

    // 0x141d41d18: add rdi, r8
    rdi = v12030;

    // 0x141d41d1b: add rdx, rdi
    rdx = v11278;

    // 0x141d41d2c: add r8, rdi
    r8 = v12081;

    // 0x141d41d2f: mov r10, rcx
    r10 = v11516;

    // 0x141d41d36: add rsi, r9
    rsi = v12098;

    // 0x141d41d39: sub rdx, r9
    rdx = v12071;

    // 0x141d41d3c: sub r8, r9
    r8 = v12088;

    // 0x141d41d43: add rsi, rdx
    rsi = v12126;

    // 0x141d41d46: sub r8, rdx
    r8 = v12118;

    // 0x141d41d5a: add rdx, rsi
    rdx = v12130;

    // 0x141d41d64: mov rdx, qword ptr [rbp - 0x70]
    rdx = v7491;

    // 0x141d41d72: imul rcx, rdx
    rcx = t58;

    // 0x141d41d76: mov rax, qword ptr [rbp - 0xb0]
    rax = v11648;

    // 0x141d41d81: add rcx, rdx
    rcx = v12179;

    // 0x141d41d99: mov r9, qword ptr [rbp - 0x140]
    r9 = v7504;

    // 0x141d41da0: imul r8, r9
    r8 = t59;

    // 0x141d41da4: mov rsi, r14
    rsi = v11490;

    // 0x141d41db5: mov rcx, rsi
    rcx = v12224;

    // 0x141d41dbc: add rcx, r8
    rcx = v12218;

    // 0x141d41dcd: imul rdi, r9
    rdi = t60;

    // 0x141d41dd1: add rdi, rsi
    rdi = v12250;

    // 0x141d41dd8: add rcx, rdi
    rcx = v12236;

    // 0x141d41ddb: sub rsi, rdi
    rsi = v12244;

    // 0x141d41dde: imul rdx, r9
    rdx = t61;

    // 0x141d41dec: imul rdi, r9
    rdi = t62;

    // 0x141d41df0: add rdx, rsi
    rdx = v12282;

    // 0x141d41df3: add rdi, rsi
    rdi = v12288;

    // 0x141d41dfa: add rcx, rdx
    rcx = v12266;

    // 0x141d41dfd: sub rdi, rdx
    rdi = v12300;

    // 0x141d41e04: add rdi, rcx
    rdi = v12312;

    // 0x141d41e19: mov r9, qword ptr [rbp - 0x148]
    r9 = v7517;

    // 0x141d41e20: imul r8, r9
    r8 = t63;

    // 0x141d41e24: mov rsi, r14
    rsi = v11490;

    // 0x141d41e35: mov rcx, rsi
    rcx = v12363;

    // 0x141d41e3c: add rcx, r8
    rcx = v12357;

    // 0x141d41e4d: imul rdi, r9
    rdi = t64;

    // 0x141d41e51: add rdi, rsi
    rdi = v12389;

    // 0x141d41e58: add rcx, rdi
    rcx = v12375;

    // 0x141d41e5b: sub rsi, rdi
    rsi = v12383;

    // 0x141d41e5e: imul rdx, r9
    rdx = t65;

    // 0x141d41e6c: imul rdi, r9
    rdi = t66;

    // 0x141d41e70: add rdx, rsi
    rdx = v12421;

    // 0x141d41e73: add rdi, rsi
    rdi = v12427;

    // 0x141d41e7a: add rcx, rdx
    rcx = v12405;

    // 0x141d41e7d: sub rdi, rdx
    rdi = v12439;

    // 0x141d41e84: add rdi, rcx
    rdi = v12451;

    // 0x141d41e95: mov rdi, qword ptr [rbp - 0x150]
    rdi = v7530;

    // 0x141d41e9c: mov rsi, rdi
    rsi = v12492;

    // 0x141d41e9f: imul rsi, rcx
    rsi = t67;

    // 0x141d41ea3: add rsi, r11
    rsi = v12496;

    // 0x141d41eb4: imul rdx, rdi
    rdx = t68;

    // 0x141d41eb8: sub rdx, rsi
    rdx = v12514;

    // 0x141d41ebf: add rdx, rsi
    rdx = v12508;

    // 0x141d41ecc: imul rsi, rdi
    rsi = t69;

    // 0x141d41ed3: imul rcx, rdi
    rcx = t70;

    // 0x141d41ee1: imul r12, rdi
    r12 = t71;

    // 0x141d41ee5: add rsi, rdx
    rsi = v12540;

    // 0x141d41ee8: sub rcx, rdx
    rcx = v12551;

    // 0x141d41eeb: sub r12, rdx
    r12 = v12557;

    // 0x141d41ef2: add rsi, rcx
    rsi = v12561;

    // 0x141d41ef5: sub r12, rcx
    r12 = v12577;

    // 0x141d41efc: add r12, rsi
    r12 = v12589;

    // 0x141d41eff: mov rdx, r14
    rdx = v11490;

    // 0x141d41f02: mov r8, qword ptr [rbp - 0xc0]
    r8 = v7543;

    // 0x141d41f0d: mov rcx, rdx
    rcx = v12621;

    // 0x141d41f1e: add rcx, qword ptr [rbp - 0x118]
    rcx = v8871;

    // 0x141d41f41: add rsi, rdx
    rsi = v12649;

    // 0x141d41f48: add rcx, rsi
    rcx = v12633;

    // 0x141d41f4b: sub rdx, rsi
    rdx = v12643;

    // 0x141d41f4e: mov rsi, r8
    rsi = v12619;

    // 0x141d41f55: add rdi, rdx
    rdi = v12683;

    // 0x141d41f66: add r8, rdx
    r8 = v12697;

    // 0x141d41f69: mov rdx, rdi
    rdx = v12687;

    // 0x141d41f70: add rcx, rdx
    rcx = v12665;

    // 0x141d41f73: sub r8, rdx
    r8 = v12701;

    // 0x141d41f7a: add r8, rcx
    r8 = v12715;

    // 0x141d41f8b: mov r13, qword ptr [rbp - 0xd0]
    r13 = v7569;

    // 0x141d41f92: mov rcx, r13
    rcx = v12756;

    // 0x141d41fa3: mov rax, r13
    rax = v12756;

    // 0x141d41fa9: mov r9, rax
    r9 = v12768;

    // 0x141d41fac: add rdx, rcx
    rdx = v12760;

    // 0x141d41faf: mov rbx, qword ptr [rbp - 0x100]
    rbx = v7556;

    // 0x141d41fba: add r10, rdx
    r10 = v12775;

    // 0x141d41fbd: mov rdi, r14
    rdi = v11490;

    // 0x141d41fce: mov rsi, rdi
    rsi = v12799;

    // 0x141d41fdf: mov rax, rdi
    rax = v12799;

    // 0x141d41fe5: add rdx, rsi
    rdx = v12807;

    // 0x141d41fe8: mov rsi, r14
    rsi = v11490;

    // 0x141d41fef: mov r11, rsi
    r11 = v12830;

    // 0x141d41ff6: add r11, rdx
    r11 = v12820;

    // 0x141d41ff9: add rax, r9
    rax = v12773;

    // 0x141d41ffc: mov r14, rax
    r14 = v12848;

    // 0x141d4200c: mov rax, r13
    rax = v12756;

    // 0x141d42012: mov r10, rax
    r10 = v12870;

    // 0x141d42023: add rdx, rax
    rdx = v12879;

    // 0x141d4202a: add r9, rdx
    r9 = v12883;

    // 0x141d4203b: mov rax, rdi
    rax = v12799;

    // 0x141d42041: mov r15, rax
    r15 = v12911;

    // 0x141d42044: add rdx, r8
    rdx = v12903;

    // 0x141d4204b: add rsi, rdx
    rsi = v12918;

    // 0x141d4204e: add r10, rax
    r10 = v12911;

    // 0x141d42060: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v8248;

    // 0x141d42071: add r14, r10
    r14 = v12978;

    // 0x141d42074: mov rbx, r14
    rbx = v12982;

    // 0x141d4208a: mov rax, qword ptr [rbp - 0xd0]
    rax = v7569;

    // 0x141d420a2: mov rdi, rax
    rdi = v13033;

    // 0x141d420a5: add rdx, r14
    rdx = v13029;

    // 0x141d420a8: mov r13, qword ptr [rbp - 0x100]
    r13 = v7556;

    // 0x141d420b3: add rcx, rdx
    rcx = v13040;

    // 0x141d420b6: sub r15, r10
    r15 = v12916;

    // 0x141d420b9: sbb rsi, r9
    rsi = v12930;

    // 0x141d420bc: add rdi, r15
    rdi = v13062;

    // 0x141d420c2: mov r9, rcx
    r9 = v13086;

    // 0x141d420cd: add rbx, r8
    rbx = v13100;

    // 0x141d420e1: mov rax, qword ptr [rbp - 0xd0]
    rax = v7569;

    // 0x141d420eb: add rdx, r14
    rdx = v13029;

    // 0x141d420f2: add r13, rdx
    r13 = v13140;

    // 0x141d420f5: mov rdx, qword ptr [rbp - 0x88]
    rdx = v10600;

    // 0x141d420ff: mov r14, qword ptr [rbp - 0x58]
    r14 = v6960;

    // 0x141d42106: mov r10, rdx
    r10 = v13171;

    // 0x141d42109: add rax, r15
    rax = v13062;

    // 0x141d42114: add rax, rdx
    rax = v13196;

    // 0x141d42124: mov rbx, qword ptr [rbp - 0xf0]
    rbx = v6216;

    // 0x141d4212b: mov rsi, qword ptr [rbp - 0x38]
    rsi = v12332;

    // 0x141d42136: sub rax, r8
    rax = v13198;

    // 0x141d42139: sbb r13, r9
    r13 = v13210;

    // 0x141d4213c: mov rsi, qword ptr [rbp - 0x70]
    rsi = v12471;

    // 0x141d4214f: mov r10, qword ptr [rbp - 0x78]
    r10 = v13104;

    // 0x141d42153: add r10, rax
    r10 = v13266;

    // 0x141d4216b: sub rdi, r8
    rdi = v13078;

    // 0x141d4216e: sbb rcx, r9
    rcx = v13086;

    // 0x141d42178: sub rdi, rax
    rdi = v13306;

    // 0x141d4217b: sbb rcx, r13
    rcx = v13314;

    // 0x141d4217e: mov r12, rbx
    r12 = v13218;

    // 0x141d42181: mov rax, qword ptr [rbp - 0x30]
    rax = v12735;

    // 0x141d42194: add rdi, r10
    rdi = v13272;

    // 0x141d421b2: mov r8, qword ptr [rbp - 0x158]
    r8 = v7582;

    // 0x141d421b9: imul rax, r8
    rax = t72;

    // 0x141d421c4: and rcx, rax
    rcx = t73;

    // 0x141d421c7: add rcx, qword ptr [rbp - 0x48]
    rcx = t74;

    // 0x141d421cb: sub rax, rcx
    rax = t75;

    // 0x141d421ce: mov r9, qword ptr [rbp - 0x10]
    r9 = v9570;

    // 0x141d421d6: add rax, rcx
    rax = v13427;

    // 0x141d421e7: sub rdx, rax
    rdx = t76;

    // 0x141d421f4: add rcx, rdx
    rcx = t77;

    // 0x141d42209: mov r14, qword ptr [rbp - 0x18]
    r14 = v9667;

    // 0x141d4221b: imul rsi, r8
    rsi = t78;

    // 0x141d4221f: sub rsi, rax
    rsi = t79;

    // 0x141d42222: sub rsi, rcx
    rsi = v13502;

    // 0x141d42225: mov rbx, qword ptr [rbp - 0x40]
    rbx = v9833;

    // 0x141d42237: imul rdi, r8
    rdi = t80;

    // 0x141d4223b: sub r8, rax
    r8 = t81;

    // 0x141d4223e: sub r8, rcx
    r8 = v13530;

    // 0x141d42241: sub r8, rsi
    r8 = v13538;

    // 0x141d42244: mov r10, qword ptr [rbp - 0x28]
    r10 = v10524;

    // 0x141d4224c: sub rdx, rax
    rdx = t82;

    // 0x141d4224f: sub rdx, rcx
    rdx = v13560;

    // 0x141d42252: sub rdx, rsi
    rdx = v13568;

    // 0x141d42255: sub rdx, r8
    rdx = v13576;

    // 0x141d4225d: sub rdi, rax
    rdi = t83;

    // 0x141d42260: add rax, rcx
    rax = v13449;

    // 0x141d42263: sub rdi, rcx
    rdi = v13596;

    // 0x141d42266: add rax, rsi
    rax = v13604;

    // 0x141d42269: sub rdi, rsi
    rdi = v13612;

    // 0x141d4226c: add rax, r8
    rax = v13620;

    // 0x141d4226f: sub rdi, r8
    rdi = v13628;

    // 0x141d42272: add rax, rdx
    rax = v13636;

    // 0x141d42275: sub rdi, rdx
    rdi = v13644;

    // 0x141d42278: mov r11, qword ptr [rbp - 0x50]
    r11 = v10904;

    // 0x141d42280: add rdi, rax
    rdi = v13652;

    // 0x141d4228b: mov rcx, qword ptr [rbp - 0x138]
    rcx = v9454;

    // 0x141d42292: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v9643;

    // 0x141d422ad: add rax, rcx
    rax = v13693;

    // 0x141d422b0: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v10203;

    // 0x141d422cb: mov r8, r10
    r8 = v13554;

    // 0x141d422ce: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v10683;

    // 0x141d422d8: sub rdx, rcx
    rdx = v13755;

    // 0x141d422db: mov rsi, rdx
    rsi = v13763;

    // 0x141d422eb: mov r10, qword ptr [rbp - 0x90]
    r10 = v10828;

    // 0x141d422f6: mov rsi, qword ptr [rbp - 0x98]
    rsi = v10788;

    // 0x141d42300: sub rsi, rcx
    rsi = v13791;

    // 0x141d42303: sub rsi, rdx
    rsi = v13799;

    // 0x141d42306: mov rdi, rsi
    rdi = v13807;

    // 0x141d4231d: add rax, rcx
    rax = v13827;

    // 0x141d42320: add rax, rdx
    rax = v13835;

    // 0x141d42334: add rcx, rsi
    rcx = v13853;

    // 0x141d42349: mov rax, r9
    rax = v13443;

    // 0x141d4235a: add rcx, rdx
    rcx = v13892;

    // 0x141d42361: sub rdx, rcx
    rdx = v13888;

    // 0x141d4236e: add rsi, rdx
    rsi = v13914;

    // 0x141d4238a: sub rdx, rsi
    rdx = v13906;

    // 0x141d4238d: add rdi, rdx
    rdi = v13936;

    // 0x141d42394: sub rdx, rdi
    rdx = v13942;

    // 0x141d423a1: add r8, rdx
    r8 = v13970;

    // 0x141d423a9: sub rdx, r8
    rdx = v13962;

    // 0x141d423b6: add r9, rdx
    r9 = v13992;

    // 0x141d423bd: sub rdx, r9
    rdx = v13984;

    // 0x141d423ca: add r10, rdx
    r10 = v14014;

    // 0x141d423d1: add rax, qword ptr [rbp - 0xc8]
    rax = v6937;

    // 0x141d423d8: add rax, rcx
    rax = v14028;

    // 0x141d423db: add rax, rsi
    rax = v14036;

    // 0x141d423de: add rax, rdi
    rax = v14044;

    // 0x141d423e1: add rax, r8
    rax = v14052;

    // 0x141d423e4: add rax, r9
    rax = v14060;

    // 0x141d423e7: add rax, r10
    rax = v14068;

    // 0x141d42402: pop rbp
    rbp = v6910;

    // 0x14038fddd: mov rsp, r12
    rsp = v13349;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v11349;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v11627;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v11678;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v11705;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v11736;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v11949;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v12160;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v12193;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v13220;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v13249;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v12609;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v13351;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v13674;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14023c55f: mov ebp, edx
    rbp = t84;

    // 0x14023c561: mov ebx, r8d
    rbx = t85;

    // 0x14023c564: mov rsi, rcx
    rsi = v14128;

    // 0x14023c571: mov rdx, rcx
    rdx = v14128;

    // 0x14023c578: mov r15, rdx
    r15 = v14310;

    // 0x14023c57f: mov rcx, rdx
    rcx = v14310;

    // 0x14023c593: xor r15, rdx
    r15 = v14332;

    // 0x14023c59a: xor r15, rsi
    r15 = v14348;

    // 0x14023c5b5: xor r14, rsi
    r14 = v14365;

    // 0x14023c5b8: xor r14, rax
    r14 = v14367;

    // 0x14023c5d3: xor rdx, rax
    rdx = v14387;

    // 0x14023c5d6: imul r12, r15
    r12 = 0x0;

    // 0x14023c5e1: sub rax, r12
    rax = v14400;

    // 0x14023c5e4: mov rcx, r14
    rcx = v14374;

    // 0x14023c5e7: call rax
    rsp = 0x7fff001fef98;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t86;
    *(uint8_t*)0x7fff001fee4e = t87;
    *(uint8_t*)0x7fff001fee4d = t88;
    *(uint8_t*)0x7fff001fee4c = t89;
    *(uint8_t*)0x7fff001fee4b = t90;
    *(uint8_t*)0x7fff001fee4a = t91;
    *(uint8_t*)0x7fff001fee49 = t92;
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
    *(uint8_t*)0x7fff001fee77 = t93;
    *(uint8_t*)0x7fff001fee76 = t94;
    *(uint8_t*)0x7fff001fee75 = t95;
    *(uint8_t*)0x7fff001fee74 = t96;
    *(uint8_t*)0x7fff001fee73 = t97;
    *(uint8_t*)0x7fff001fee72 = t98;
    *(uint8_t*)0x7fff001fee71 = t99;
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
    *(uint8_t*)0x7fff001fee97 = t100;
    *(uint8_t*)0x7fff001fee96 = t101;
    *(uint8_t*)0x7fff001fee95 = t102;
    *(uint8_t*)0x7fff001fee94 = t103;
    *(uint8_t*)0x7fff001fee93 = t104;
    *(uint8_t*)0x7fff001fee92 = t105;
    *(uint8_t*)0x7fff001fee91 = t106;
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
    *(uint8_t*)0x7fff001feecf = t107;
    *(uint8_t*)0x7fff001feece = t108;
    *(uint8_t*)0x7fff001feecd = t109;
    *(uint8_t*)0x7fff001feecc = t110;
    *(uint8_t*)0x7fff001feecb = t111;
    *(uint8_t*)0x7fff001feeca = t112;
    *(uint8_t*)0x7fff001feec9 = t113;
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
    *(uint8_t*)0x7fff001fee27 = t114;
    *(uint8_t*)0x7fff001fee26 = t115;
    *(uint8_t*)0x7fff001fee25 = t116;
    *(uint8_t*)0x7fff001fee24 = t117;
    *(uint8_t*)0x7fff001fee23 = t118;
    *(uint8_t*)0x7fff001fee22 = t119;
    *(uint8_t*)0x7fff001fee21 = t120;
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
    *(uint8_t*)0x7fff001fef2f = t121;
    *(uint8_t*)0x7fff001fef2e = t122;
    *(uint8_t*)0x7fff001fef2d = t123;
    *(uint8_t*)0x7fff001fef2c = t124;
    *(uint8_t*)0x7fff001fef2b = t125;
    *(uint8_t*)0x7fff001fef2a = t126;
    *(uint8_t*)0x7fff001fef29 = t127;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t128;
    *(uint8_t*)0x7fff001fef3e = t129;
    *(uint8_t*)0x7fff001fef3d = t130;
    *(uint8_t*)0x7fff001fef3c = t131;
    *(uint8_t*)0x7fff001fef3b = t132;
    *(uint8_t*)0x7fff001fef3a = t133;
    *(uint8_t*)0x7fff001fef39 = t134;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t135;
    *(uint8_t*)0x7fff001fef46 = t136;
    *(uint8_t*)0x7fff001fef45 = t137;
    *(uint8_t*)0x7fff001fef44 = t138;
    *(uint8_t*)0x7fff001fef43 = t139;
    *(uint8_t*)0x7fff001fef42 = t140;
    *(uint8_t*)0x7fff001fef41 = t141;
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
    *(uint8_t*)0x7fff001fef67 = t142;
    *(uint8_t*)0x7fff001fef66 = t143;
    *(uint8_t*)0x7fff001fef65 = t144;
    *(uint8_t*)0x7fff001fef64 = t145;
    *(uint8_t*)0x7fff001fef63 = t146;
    *(uint8_t*)0x7fff001fef62 = t147;
    *(uint8_t*)0x7fff001fef61 = t148;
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
    *(uint8_t*)0x7fff001fef97 = t149;
    *(uint8_t*)0x7fff001fef96 = t150;
    *(uint8_t*)0x7fff001fef95 = t151;
    *(uint8_t*)0x7fff001fef94 = t152;
    *(uint8_t*)0x7fff001fef93 = t153;
    *(uint8_t*)0x7fff001fef92 = t154;
    *(uint8_t*)0x7fff001fef91 = t155;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t156;
    *(uint8_t*)0x7fff001fef9e = t157;
    *(uint8_t*)0x7fff001fef9d = t158;
    *(uint8_t*)0x7fff001fef9c = t159;
    *(uint8_t*)0x7fff001fef9b = t160;
    *(uint8_t*)0x7fff001fef9a = t161;
    *(uint8_t*)0x7fff001fef99 = t162;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t163;
    *(uint8_t*)0x7fff001fefb6 = t164;
    *(uint8_t*)0x7fff001fefb5 = t165;
    *(uint8_t*)0x7fff001fefb4 = t166;
    *(uint8_t*)0x7fff001fefb3 = t167;
    *(uint8_t*)0x7fff001fefb2 = t168;
    *(uint8_t*)0x7fff001fefb1 = t169;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14038d15a: movups xmmword ptr [rsp + 0x180], xmm1
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x0;
    *(uint8_t*)0x7fff001fefbb = 0x0;
    *(uint8_t*)0x7fff001fefba = 0x0;
    *(uint8_t*)0x7fff001fefb9 = 0x0;
    *(uint128_t*)0x7fff001fefb8 = 0x0;

    // 0x14038d162: movups xmmword ptr [rsp + 0x190], xmm13
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x140433695: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14267569c: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1426756ad: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1423b2ae5: push rbp
    *(uint8_t*)0x7fff001fee37 = t142;
    *(uint8_t*)0x7fff001fee36 = t143;
    *(uint8_t*)0x7fff001fee35 = t144;
    *(uint8_t*)0x7fff001fee34 = t145;
    *(uint8_t*)0x7fff001fee33 = t146;
    *(uint8_t*)0x7fff001fee32 = t147;
    *(uint8_t*)0x7fff001fee31 = t148;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1423b2b00: mov qword ptr [rbp - 0xa0], r9
    *(uint64_t*)0x7fff001fed90 = v2794;

    // 0x1423b2b28: cmp r15, rax
    *(bytes<0>*)<sym> = 0x383e24d9a652073f;

    // 0x1423b2b32: mov qword ptr [rbp - 0xa8], rsi
    *(uint64_t*)0x7fff001fed88 = v2835;

    // 0x1423b2b45: cmp r15, rsi
    *(bytes<0>*)<sym> = 0x383e24d9a6520740;

    // 0x1423b2b4b: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v2867;

    // 0x1423b2ba2: mov qword ptr [rbp - 0x40], r9
    *(uint8_t*)0x7fff001fedf7 = t170;
    *(uint8_t*)0x7fff001fedf6 = t171;
    *(uint8_t*)0x7fff001fedf5 = t172;
    *(uint8_t*)0x7fff001fedf4 = t173;
    *(uint8_t*)0x7fff001fedf3 = t174;
    *(uint8_t*)0x7fff001fedf2 = t175;
    *(uint8_t*)0x7fff001fedf1 = t176;
    *(uint64_t*)0x7fff001fedf0 = v2951;

    // 0x1423b2bd3: cmp r15, rdi
    *(bytes<0>*)<sym> = 0xdf1e5f7d92fe8dc9;

    // 0x1423b2bda: mov qword ptr [rbp - 0x38], r10
    *(uint64_t*)0x7fff001fedf8 = v3022;

    // 0x1423b2bea: cmp r15, rdi
    *(bytes<0>*)<sym> = 0xdf1e5f7d92fe8dca;

    // 0x1423b2bf0: mov qword ptr [rbp - 0x80], rax
    *(uint64_t*)0x7fff001fedb0 = v3052;

    // 0x1423b2c0d: cmp r15, r9
    *(bytes<0>*)<sym> = 0xc6fe0440c51e693e;

    // 0x1423b2c17: mov qword ptr [rbp - 0x70], r10
    *(uint64_t*)0x7fff001fedc0 = v3097;

    // 0x1423b2d26: mov qword ptr [rbp - 0x138], r14
    *(uint64_t*)0x7fff001fecf8 = v3415;

    // 0x1423b2d67: mov qword ptr [rbp - 0x88], r12
    *(uint64_t*)0x7fff001feda8 = v2673;

    // 0x1423b2d72: mov qword ptr [rbp - 0xb0], rcx
    *(uint64_t*)0x7fff001fed80 = v3510;

    // 0x1423b2d7e: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t177;
    *(uint8_t*)0x7fff001fee06 = t178;
    *(uint8_t*)0x7fff001fee05 = t179;
    *(uint8_t*)0x7fff001fee04 = t180;
    *(uint8_t*)0x7fff001fee03 = t181;
    *(uint8_t*)0x7fff001fee02 = t182;
    *(uint8_t*)0x7fff001fee01 = t183;
    *(uint64_t*)0x7fff001fee00 = v3523;

    // 0x1423b2d87: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = t184;
    *(uint8_t*)0x7fff001fed2e = t185;
    *(uint8_t*)0x7fff001fed2d = t186;
    *(uint8_t*)0x7fff001fed2c = t187;
    *(uint8_t*)0x7fff001fed2b = t188;
    *(uint8_t*)0x7fff001fed2a = t189;
    *(uint8_t*)0x7fff001fed29 = t190;
    *(uint64_t*)0x7fff001fed28 = v3536;

    // 0x1423b2d98: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = t191;
    *(uint8_t*)0x7fff001fed06 = t192;
    *(uint8_t*)0x7fff001fed05 = t193;
    *(uint8_t*)0x7fff001fed04 = t194;
    *(uint8_t*)0x7fff001fed03 = t195;
    *(uint8_t*)0x7fff001fed02 = t196;
    *(uint8_t*)0x7fff001fed01 = t197;
    *(uint64_t*)0x7fff001fed00 = v3551;

    // 0x1423b2da7: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t198;
    *(uint8_t*)0x7fff001fee1e = t199;
    *(uint8_t*)0x7fff001fee1d = t200;
    *(uint8_t*)0x7fff001fee1c = t201;
    *(uint8_t*)0x7fff001fee1b = t202;
    *(uint8_t*)0x7fff001fee1a = t203;
    *(uint8_t*)0x7fff001fee19 = t204;
    *(uint64_t*)0x7fff001fee18 = v3564;

    // 0x1423b2db3: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = t205;
    *(uint8_t*)0x7fff001fed26 = t206;
    *(uint8_t*)0x7fff001fed25 = t207;
    *(uint8_t*)0x7fff001fed24 = t208;
    *(uint8_t*)0x7fff001fed23 = t209;
    *(uint8_t*)0x7fff001fed22 = t210;
    *(uint8_t*)0x7fff001fed21 = t211;
    *(uint64_t*)0x7fff001fed20 = v3577;

    // 0x1423b2dc2: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = t212;
    *(uint8_t*)0x7fff001fed3e = t213;
    *(uint8_t*)0x7fff001fed3d = t214;
    *(uint8_t*)0x7fff001fed3c = t215;
    *(uint8_t*)0x7fff001fed3b = t216;
    *(uint8_t*)0x7fff001fed3a = t217;
    *(uint8_t*)0x7fff001fed39 = t218;
    *(uint64_t*)0x7fff001fed38 = v3590;

    // 0x1423b2dd1: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = t219;
    *(uint8_t*)0x7fff001fed1e = t220;
    *(uint8_t*)0x7fff001fed1d = t221;
    *(uint8_t*)0x7fff001fed1c = t222;
    *(uint8_t*)0x7fff001fed1b = t223;
    *(uint8_t*)0x7fff001fed1a = t224;
    *(uint8_t*)0x7fff001fed19 = t225;
    *(uint64_t*)0x7fff001fed18 = v3603;

    // 0x1423b2de0: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t226;
    *(uint8_t*)0x7fff001fee16 = t227;
    *(uint8_t*)0x7fff001fee15 = t228;
    *(uint8_t*)0x7fff001fee14 = t229;
    *(uint8_t*)0x7fff001fee13 = t230;
    *(uint8_t*)0x7fff001fee12 = t231;
    *(uint8_t*)0x7fff001fee11 = t232;
    *(uint64_t*)0x7fff001fee10 = v3616;

    // 0x1423b2dec: mov qword ptr [rbp - 0x98], rcx
    *(uint64_t*)0x7fff001fed98 = v3629;

    // 0x1423b2dfb: mov qword ptr [rbp - 0x90], rcx
    *(uint64_t*)0x7fff001feda0 = v3642;

    // 0x1423b2e0a: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = t233;
    *(uint8_t*)0x7fff001fed0e = t234;
    *(uint8_t*)0x7fff001fed0d = t235;
    *(uint8_t*)0x7fff001fed0c = t236;
    *(uint8_t*)0x7fff001fed0b = t237;
    *(uint8_t*)0x7fff001fed0a = t238;
    *(uint8_t*)0x7fff001fed09 = t239;
    *(uint64_t*)0x7fff001fed08 = v3655;

    // 0x1423b2e1b: mov qword ptr [rcx + rdx], r8
    *(uint64_t*)0x7fff001fecf0 = v2970;

    // 0x1423b2e35: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x9f3c4f4efe2c44de;

    // 0x1423b2e69: mov qword ptr [rbp - 0x120], r10
    *(uint64_t*)0x7fff001fed10 = v3760;

    // 0x1423b2ef2: mov qword ptr [rbp - 0xf0], rax
    *(uint64_t*)0x7fff001fed40 = v3549;

    // 0x1423b2f51: mov qword ptr [rbp - 0x78], rax
    *(uint64_t*)0x7fff001fedb8 = v4035;

    // 0x1423b2f77: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v4078;

    // 0x1423b3075: mov qword ptr [rbp - 0xe8], r15
    *(uint64_t*)0x7fff001fed48 = v2807;

    // 0x1423b308c: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v4413;

    // 0x1423b30a7: mov qword ptr [rbp - 0xd8], r13
    *(uint64_t*)0x7fff001fed58 = v3181;

    // 0x1423b30e0: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xb0e70558d01ed04;

    // 0x1423b3131: mov qword ptr [rbp - 0x100], rdi
    *(uint64_t*)0x7fff001fed30 = v4597;

    // 0x1423b313e: mov qword ptr [rbp - 0xb8], r11
    *(uint64_t*)0x7fff001fed78 = v4194;

    // 0x1423b314b: mov qword ptr [rbp - 0xc8], rbx
    *(uint64_t*)0x7fff001fed68 = v4430;

    // 0x1423b31c1: mov qword ptr [rbp - 0xd0], rcx
    *(uint64_t*)0x7fff001fed60 = v4773;

    // 0x1423b31cb: mov qword ptr [rbp - 0x68], r8
    *(uint64_t*)0x7fff001fedc8 = v4544;

    // 0x1423b31fe: mov qword ptr [rbp - 0x60], rax
    *(uint64_t*)0x7fff001fedd0 = v4840;

    // 0x1423b3211: cmp r9, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1423b321a: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v4883;

    // 0x1423b325a: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1423b32a7: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1423b32b2: mov dword ptr [rbp - 0x54], ecx
    *(uint32_t*)0x7fff001feddc = 0x1;

    // 0x1423b32bc: mov qword ptr [rbp - 0x48], r13
    *(uint64_t*)0x7fff001fede8 = v5069;

    // 0x1423b32c7: mov qword ptr [rbp - 0xc0], rdx
    *(uint64_t*)0x7fff001fed70 = v5094;

    // 0x1423b3301: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v5176;

    // 0x1423b3342: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v5252;

    // 0x1423b33c9: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v5422;

    // 0x1423b33e4: mov qword ptr [rbp - 0x38], r8
    *(uint64_t*)0x7fff001fedf8 = v5462;

    // 0x1423b33ef: mov qword ptr [r11], r8
    *(uint64_t*)0x7fff001fee40 = v5462;

    // 0x1423b33f2: mov qword ptr [r11 + 8], rax
    *(uint8_t*)0x7fff001fee4f = t240;
    *(uint8_t*)0x7fff001fee4e = t241;
    *(uint8_t*)0x7fff001fee4d = t242;
    *(uint8_t*)0x7fff001fee4c = t243;
    *(uint8_t*)0x7fff001fee4b = t244;
    *(uint8_t*)0x7fff001fee4a = t245;
    *(uint8_t*)0x7fff001fee49 = t246;
    *(uint64_t*)0x7fff001fee48 = v5444;

    // 0x1423b340e: mov qword ptr [r11 + 0x30], rcx
    *(uint8_t*)0x7fff001fee77 = t247;
    *(uint8_t*)0x7fff001fee76 = t248;
    *(uint8_t*)0x7fff001fee75 = t249;
    *(uint8_t*)0x7fff001fee74 = t250;
    *(uint8_t*)0x7fff001fee73 = t251;
    *(uint8_t*)0x7fff001fee72 = t252;
    *(uint8_t*)0x7fff001fee71 = t253;
    *(uint64_t*)0x7fff001fee70 = v5528;

    // 0x1423b3460: mov qword ptr [r11 + 0x48], r10
    *(uint64_t*)0x7fff001fee88 = v5595;

    // 0x1423b3468: mov qword ptr [r11 + 0x88], rax
    *(uint64_t*)0x7fff001feec8 = v5614;

    // 0x1423b3492: mov qword ptr [r11 + 0xe8], r10
    *(uint8_t*)0x7fff001fef2f = t254;
    *(uint8_t*)0x7fff001fef2e = t255;
    *(uint8_t*)0x7fff001fef2d = t256;
    *(uint8_t*)0x7fff001fef2c = t257;
    *(uint8_t*)0x7fff001fef2b = t258;
    *(uint8_t*)0x7fff001fef2a = t259;
    *(uint8_t*)0x7fff001fef29 = t260;
    *(uint64_t*)0x7fff001fef28 = v5643;

    // 0x1423b34ee: mov qword ptr [r15 + 0xf0], r8
    *(uint64_t*)0x7fff001fef30 = v5734;

    // 0x1423b355a: mov qword ptr [r15 + 0x100], r12
    *(uint8_t*)0x7fff001fef47 = t261;
    *(uint8_t*)0x7fff001fef46 = t262;
    *(uint8_t*)0x7fff001fef45 = t263;
    *(uint8_t*)0x7fff001fef44 = t264;
    *(uint8_t*)0x7fff001fef43 = t265;
    *(uint8_t*)0x7fff001fef42 = t266;
    *(uint8_t*)0x7fff001fef41 = t267;
    *(uint64_t*)0x7fff001fef40 = v5854;

    // 0x1423b35a4: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t268;
    *(uint8_t*)0x7fff001fee1e = t269;
    *(uint8_t*)0x7fff001fee1d = t270;
    *(uint8_t*)0x7fff001fee1c = t271;
    *(uint8_t*)0x7fff001fee1b = t272;
    *(uint8_t*)0x7fff001fee1a = t273;
    *(uint8_t*)0x7fff001fee19 = t274;
    *(uint64_t*)0x7fff001fee18 = v5909;

    // 0x1423b35ba: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v5930;

    // 0x1423b35e6: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v5963;

    // 0x1423b36ca: mov qword ptr [r12 + 0x120], r14
    *(uint8_t*)0x7fff001fef67 = t275;
    *(uint8_t*)0x7fff001fef66 = t276;
    *(uint8_t*)0x7fff001fef65 = t277;
    *(uint8_t*)0x7fff001fef64 = t278;
    *(uint8_t*)0x7fff001fef63 = t279;
    *(uint8_t*)0x7fff001fef62 = t280;
    *(uint8_t*)0x7fff001fef61 = t281;
    *(uint64_t*)0x7fff001fef60 = v5889;

    // 0x1423b372d: mov qword ptr [r12 + 0x150], rdx
    *(uint8_t*)0x7fff001fef97 = t282;
    *(uint8_t*)0x7fff001fef96 = t283;
    *(uint8_t*)0x7fff001fef95 = t284;
    *(uint8_t*)0x7fff001fef94 = t285;
    *(uint8_t*)0x7fff001fef93 = t286;
    *(uint8_t*)0x7fff001fef92 = t287;
    *(uint8_t*)0x7fff001fef91 = t288;
    *(uint64_t*)0x7fff001fef90 = v6334;

    // 0x1423b373f: mov qword ptr [r12 + 0x158], rdx
    *(uint64_t*)0x7fff001fef98 = v6363;

    // 0x1423b3755: mov qword ptr [r12 + 0x160], rax
    *(uint64_t*)0x7fff001fefa0 = v6384;

    // 0x1423b375d: mov qword ptr [r12 + 0x168], rcx
    *(uint64_t*)0x7fff001fefa8 = v6392;

    // 0x1423b379d: mov qword ptr [r12 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = t289;
    *(uint8_t*)0x7fff001fefb6 = t290;
    *(uint8_t*)0x7fff001fefb5 = t291;
    *(uint8_t*)0x7fff001fefb4 = t292;
    *(uint8_t*)0x7fff001fefb3 = t293;
    *(uint8_t*)0x7fff001fefb2 = t294;
    *(uint8_t*)0x7fff001fefb1 = t295;
    *(uint64_t*)0x7fff001fefb0 = v6474;

    // 0x1423b384e: mov qword ptr [r12 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v6667;

    // 0x141d40c40: push rbp
    *(uint8_t*)0x7fff001fee37 = t296;
    *(uint8_t*)0x7fff001fee36 = t297;
    *(uint8_t*)0x7fff001fee35 = t298;
    *(uint8_t*)0x7fff001fee34 = t299;
    *(uint8_t*)0x7fff001fee33 = t300;
    *(uint8_t*)0x7fff001fee32 = t301;
    *(uint8_t*)0x7fff001fee31 = t302;
    *(uint64_t*)0x7fff001fee30 = v6910;

    // 0x141d40c6f: cmp r14, rax
    *(bytes<0>*)<sym> = 0x625e01966c1503ec;

    // 0x141d40c75: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v6960;

    // 0x141d40c93: mov qword ptr [rbp - 0xc8], r15
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x1;
    *(uint8_t*)0x7fff001fed6b = 0x40;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x3d;
    *(uint64_t*)0x7fff001fed68 = v6937;

    // 0x141d40d22: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v7067;

    // 0x141d40d48: mov qword ptr [rbp - 0x68], r13
    *(uint64_t*)0x7fff001fedc8 = v7112;

    // 0x141d40d61: mov dword ptr [rbp - 0xdc], ebx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x1;
    *(uint32_t*)0x7fff001fed54 = 0x1;

    // 0x141d40d9f: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141d40da6: mov dword ptr [rbp - 0xd8], edi
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint32_t*)0x7fff001fed58 = 0x1;

    // 0x141d40ddb: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = 0x62;
    *(uint8_t*)0x7fff001fed2e = 0x2b;
    *(uint8_t*)0x7fff001fed2d = 0x69;
    *(uint8_t*)0x7fff001fed2c = 0x6c;
    *(uint8_t*)0x7fff001fed2b = 0xc3;
    *(uint8_t*)0x7fff001fed2a = 0x4;
    *(uint8_t*)0x7fff001fed29 = 0xb1;
    *(uint64_t*)0x7fff001fed28 = v7390;

    // 0x141d40df8: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t303;
    *(uint8_t*)0x7fff001fedee = t304;
    *(uint8_t*)0x7fff001feded = t305;
    *(uint8_t*)0x7fff001fedec = t306;
    *(uint8_t*)0x7fff001fedeb = t307;
    *(uint8_t*)0x7fff001fedea = t308;
    *(uint8_t*)0x7fff001fede9 = t309;
    *(uint64_t*)0x7fff001fede8 = v7411;

    // 0x141d40e01: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = t310;
    *(uint8_t*)0x7fff001fed86 = t311;
    *(uint8_t*)0x7fff001fed85 = t312;
    *(uint8_t*)0x7fff001fed84 = t313;
    *(uint8_t*)0x7fff001fed83 = t314;
    *(uint8_t*)0x7fff001fed82 = t315;
    *(uint8_t*)0x7fff001fed81 = t316;
    *(uint64_t*)0x7fff001fed80 = v7424;

    // 0x141d40e0d: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x60;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x4;
    *(uint64_t*)0x7fff001fed38 = v7437;

    // 0x141d40e19: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = t317;
    *(uint8_t*)0x7fff001fed0e = t318;
    *(uint8_t*)0x7fff001fed0d = t319;
    *(uint8_t*)0x7fff001fed0c = t320;
    *(uint8_t*)0x7fff001fed0b = t321;
    *(uint8_t*)0x7fff001fed0a = t322;
    *(uint8_t*)0x7fff001fed09 = t323;
    *(uint64_t*)0x7fff001fed08 = v7450;

    // 0x141d40e30: mov qword ptr [rbp - 0x18], rdi
    *(uint64_t*)0x7fff001fee18 = v7465;

    // 0x141d40e3c: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = t324;
    *(uint8_t*)0x7fff001fed06 = t325;
    *(uint8_t*)0x7fff001fed05 = t326;
    *(uint8_t*)0x7fff001fed04 = t327;
    *(uint8_t*)0x7fff001fed03 = t328;
    *(uint8_t*)0x7fff001fed02 = t329;
    *(uint8_t*)0x7fff001fed01 = t330;
    *(uint64_t*)0x7fff001fed00 = v7478;

    // 0x141d40e4b: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = t331;
    *(uint8_t*)0x7fff001fedc6 = t332;
    *(uint8_t*)0x7fff001fedc5 = t333;
    *(uint8_t*)0x7fff001fedc4 = t334;
    *(uint8_t*)0x7fff001fedc3 = t335;
    *(uint8_t*)0x7fff001fedc2 = t336;
    *(uint8_t*)0x7fff001fedc1 = t337;
    *(uint64_t*)0x7fff001fedc0 = v7491;

    // 0x141d40e57: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = t338;
    *(uint8_t*)0x7fff001fecf6 = t339;
    *(uint8_t*)0x7fff001fecf5 = t340;
    *(uint8_t*)0x7fff001fecf4 = t341;
    *(uint8_t*)0x7fff001fecf3 = t342;
    *(uint8_t*)0x7fff001fecf2 = t343;
    *(uint8_t*)0x7fff001fecf1 = t344;
    *(uint64_t*)0x7fff001fecf0 = v7504;

    // 0x141d40e66: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = t345;
    *(uint8_t*)0x7fff001fecee = t346;
    *(uint8_t*)0x7fff001feced = t347;
    *(uint8_t*)0x7fff001fecec = t348;
    *(uint8_t*)0x7fff001feceb = t349;
    *(uint8_t*)0x7fff001fecea = t350;
    *(uint8_t*)0x7fff001fece9 = t351;
    *(uint64_t*)0x7fff001fece8 = v7517;

    // 0x141d40e75: mov qword ptr [rbp - 0x150], rcx
    *(uint8_t*)0x7fff001fece7 = t352;
    *(uint8_t*)0x7fff001fece6 = t353;
    *(uint8_t*)0x7fff001fece5 = t354;
    *(uint8_t*)0x7fff001fece4 = t355;
    *(uint8_t*)0x7fff001fece3 = t356;
    *(uint8_t*)0x7fff001fece2 = t357;
    *(uint8_t*)0x7fff001fece1 = t358;
    *(uint64_t*)0x7fff001fece0 = v7530;

    // 0x141d40e84: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = 0x2c;
    *(uint8_t*)0x7fff001fed76 = 0x75;
    *(uint8_t*)0x7fff001fed75 = 0x2d;
    *(uint8_t*)0x7fff001fed74 = 0x12;
    *(uint8_t*)0x7fff001fed73 = 0x1d;
    *(uint8_t*)0x7fff001fed72 = 0xef;
    *(uint8_t*)0x7fff001fed71 = 0x47;
    *(uint64_t*)0x7fff001fed70 = v7543;

    // 0x141d40e93: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v7556;

    // 0x141d40ea2: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v7569;

    // 0x141d40eb1: mov qword ptr [rbp - 0x158], rcx
    *(uint8_t*)0x7fff001fecdf = t359;
    *(uint8_t*)0x7fff001fecde = t360;
    *(uint8_t*)0x7fff001fecdd = t361;
    *(uint8_t*)0x7fff001fecdc = t362;
    *(uint8_t*)0x7fff001fecdb = t363;
    *(uint8_t*)0x7fff001fecda = t364;
    *(uint8_t*)0x7fff001fecd9 = t365;
    *(uint64_t*)0x7fff001fecd8 = v7582;

    // 0x141d40ed7: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v7608;

    // 0x141d40f5c: mov dword ptr [rdx + r8], ecx
    *(uint32_t*)0x7fff001fecc0 = 0x8e2da96a;

    // 0x141d40f6a: mov qword ptr [rbp - 0x38], r10
    *(uint64_t*)0x7fff001fedf8 = v7463;

    // 0x141d40f8b: mov qword ptr [rbp - 0x120], rsi
    *(uint8_t*)0x7fff001fed17 = 0xc3;
    *(uint8_t*)0x7fff001fed16 = 0x78;
    *(uint8_t*)0x7fff001fed15 = 0x8b;
    *(uint8_t*)0x7fff001fed14 = 0xf8;
    *(uint8_t*)0x7fff001fed13 = 0x2b;
    *(uint8_t*)0x7fff001fed12 = 0x4c;
    *(uint8_t*)0x7fff001fed11 = 0x12;
    *(uint64_t*)0x7fff001fed10 = v7826;

    // 0x141d40fdb: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v7915;

    // 0x141d41045: mov qword ptr [rbp - 0x50], rsi
    *(uint64_t*)0x7fff001fede0 = v7977;

    // 0x141d410a2: mov qword ptr [rbp - 0x98], r13
    *(uint64_t*)0x7fff001fed98 = v8147;

    // 0x141d410ad: mov qword ptr [rbp - 0xa8], r10
    *(uint64_t*)0x7fff001fed88 = v8162;

    // 0x141d410b8: mov qword ptr [rbp - 0xa0], rbx
    *(uint64_t*)0x7fff001fed90 = v8177;

    // 0x141d410c3: mov qword ptr [rbp - 0x28], r8
    *(uint64_t*)0x7fff001fee08 = v8192;

    // 0x141d410cb: mov qword ptr [rbp - 0x60], rax
    *(uint64_t*)0x7fff001fedd0 = v8207;

    // 0x141d410e8: cmp r14, rax
    *(bytes<0>*)<sym> = 0xd5d24141d8ff4e4a;

    // 0x141d410ee: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v8248;

    // 0x141d41116: mov qword ptr [rbp - 0xf0], r12
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x7f;
    *(uint8_t*)0x7fff001fed44 = 0xff;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x1f;
    *(uint8_t*)0x7fff001fed41 = 0xee;
    *(uint64_t*)0x7fff001fed40 = v6216;

    // 0x141d411bb: mov qword ptr [rbp - 0xb8], r8
    *(uint64_t*)0x7fff001fed78 = v8403;

    // 0x141d411d7: mov dword ptr [rbp - 0x78], ecx
    *(uint32_t*)0x7fff001fedb8 = 0x1;

    // 0x141d41215: cmp r11, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x141d4121c: mov dword ptr [rbp - 0xd4], edi
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x1;
    *(uint32_t*)0x7fff001fed5c = 0x1;

    // 0x141d41242: mov qword ptr [rbp - 0x20], r14
    *(uint8_t*)0x7fff001fee17 = 0x23;
    *(uint8_t*)0x7fff001fee16 = 0x46;
    *(uint8_t*)0x7fff001fee15 = 0x2c;
    *(uint8_t*)0x7fff001fee14 = 0x73;
    *(uint8_t*)0x7fff001fee13 = 0x64;
    *(uint8_t*)0x7fff001fee12 = 0xd6;
    *(uint8_t*)0x7fff001fee11 = 0x2b;
    *(uint64_t*)0x7fff001fee10 = v6941;

    // 0x141d4125f: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v8674;

    // 0x141d412d8: mov qword ptr [rbp - 0x88], rsi
    *(uint64_t*)0x7fff001feda8 = v8846;

    // 0x141d412fb: mov qword ptr [rbp - 0x118], rdx
    *(uint8_t*)0x7fff001fed1f = 0x44;
    *(uint8_t*)0x7fff001fed1e = 0xa1;
    *(uint8_t*)0x7fff001fed1d = 0xbc;
    *(uint8_t*)0x7fff001fed1c = 0x93;
    *(uint8_t*)0x7fff001fed1b = 0x27;
    *(uint8_t*)0x7fff001fed1a = 0x8b;
    *(uint8_t*)0x7fff001fed19 = 0x12;
    *(uint64_t*)0x7fff001fed18 = v8871;

    // 0x141d41346: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = 0x44;
    *(uint8_t*)0x7fff001fed26 = 0xa1;
    *(uint8_t*)0x7fff001fed25 = 0xbc;
    *(uint8_t*)0x7fff001fed24 = 0x93;
    *(uint8_t*)0x7fff001fed23 = 0x27;
    *(uint8_t*)0x7fff001fed22 = 0x8b;
    *(uint8_t*)0x7fff001fed21 = 0x12;
    *(uint64_t*)0x7fff001fed20 = v8958;

    // 0x141d413a4: mov qword ptr [rbp - 0x90], r9
    *(uint64_t*)0x7fff001feda0 = v9067;

    // 0x141d41421: mov qword ptr [rbp - 0x80], rcx
    *(uint64_t*)0x7fff001fedb0 = v9197;

    // 0x141d414fb: mov qword ptr [rbp - 0x138], rsi
    *(uint8_t*)0x7fff001fecff = 0xd;
    *(uint8_t*)0x7fff001fecfe = 0xaa;
    *(uint8_t*)0x7fff001fecfd = 0xcf;
    *(uint8_t*)0x7fff001fecfc = 0xd;
    *(uint8_t*)0x7fff001fecfb = 0x7a;
    *(uint8_t*)0x7fff001fecfa = 0x53;
    *(uint8_t*)0x7fff001fecf9 = 0x4f;
    *(uint64_t*)0x7fff001fecf8 = v9454;

    // 0x141d41550: cmp r15, rax
    *(bytes<0>*)<sym> = 0x9f121713552fbce7;

    // 0x141d41560: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v9570;

    // 0x141d4159b: mov qword ptr [rbp - 0xb8], r9
    *(uint8_t*)0x7fff001fed7f = 0xbc;
    *(uint8_t*)0x7fff001fed7e = 0x59;
    *(uint8_t*)0x7fff001fed7d = 0xa;
    *(uint8_t*)0x7fff001fed7c = 0xa8;
    *(uint8_t*)0x7fff001fed7b = 0x54;
    *(uint8_t*)0x7fff001fed7a = 0xaf;
    *(uint8_t*)0x7fff001fed79 = 0x7e;
    *(uint64_t*)0x7fff001fed78 = v9643;

    // 0x141d415ab: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v9667;

    // 0x141d41637: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v9833;

    // 0x141d4164c: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x76840c51511e3be3;

    // 0x141d41653: mov byte ptr [rbp - 3], r15b
    *(uint8_t*)0x7fff001fee2d = 0x0;

    // 0x141d41690: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x7a0e147dd8cb5c2d;

    // 0x141d416c2: mov byte ptr [rbp - 2], r9b
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x141d416f7: movups xmmword ptr [rcx + rsi], xmm1
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint8_t*)0x7fff001fecc8 = 0x0;
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint128_t*)0x7fff001fecc0 = 0x0;

    // 0x141d4170f: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xb4cdb461e0344f44;

    // 0x141d41716: mov byte ptr [rbp - 1], r8b
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x141d41757: mov qword ptr [rcx + rbx], r14
    *(uint8_t*)0x140329147 = 0x44;
    *(uint8_t*)0x140329146 = 0xa1;
    *(uint8_t*)0x140329145 = 0xbc;
    *(uint8_t*)0x140329144 = 0x93;
    *(uint8_t*)0x140329143 = 0x27;
    *(uint8_t*)0x140329142 = 0x8b;
    *(uint8_t*)0x140329141 = 0x12;
    *(uint64_t*)0x140329140 = v10179;

    // 0x141d41765: mov qword ptr [rbp - 0xa8], rsi
    *(uint8_t*)0x7fff001fed8f = 0x5e;
    *(uint8_t*)0x7fff001fed8e = 0xd6;
    *(uint8_t*)0x7fff001fed8d = 0xa8;
    *(uint8_t*)0x7fff001fed8c = 0x43;
    *(uint8_t*)0x7fff001fed8b = 0x56;
    *(uint8_t*)0x7fff001fed8a = 0x77;
    *(uint8_t*)0x7fff001fed89 = 0xbb;
    *(uint64_t*)0x7fff001fed88 = v10203;

    // 0x141d41872: mov qword ptr [rbp - 0x28], r8
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v10524;

    // 0x141d4189a: mov qword ptr [rbp - 0x60], r8
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v10569;

    // 0x141d418af: mov qword ptr [rbp - 0x88], r8
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v10600;

    // 0x141d418f0: mov qword ptr [rcx + r12], rbx
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x23;
    *(uint8_t*)0x7fff001ff009 = 0xc5;
    *(uint64_t*)0x7fff001ff008 = v10659;

    // 0x141d418fe: mov qword ptr [rbp - 0xa0], r8
    *(uint8_t*)0x7fff001fed97 = 0xd0;
    *(uint8_t*)0x7fff001fed96 = 0x61;
    *(uint8_t*)0x7fff001fed95 = 0x6b;
    *(uint8_t*)0x7fff001fed94 = 0x9c;
    *(uint8_t*)0x7fff001fed93 = 0x7d;
    *(uint8_t*)0x7fff001fed92 = 0x1;
    *(uint8_t*)0x7fff001fed91 = 0x68;
    *(uint64_t*)0x7fff001fed90 = v10683;

    // 0x141d4194e: mov qword ptr [rbp - 0x98], r11
    *(uint8_t*)0x7fff001fed9f = 0xd4;
    *(uint8_t*)0x7fff001fed9e = 0x74;
    *(uint8_t*)0x7fff001fed9d = 0xc7;
    *(uint8_t*)0x7fff001fed9c = 0x87;
    *(uint8_t*)0x7fff001fed9b = 0x3a;
    *(uint8_t*)0x7fff001fed9a = 0x1c;
    *(uint8_t*)0x7fff001fed99 = 0x56;
    *(uint64_t*)0x7fff001fed98 = v10788;

    // 0x141d4196d: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v10828;

    // 0x141d4199a: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v10904;

    // 0x141d419b2: mov qword ptr [rbp - 0x68], r9
    *(uint8_t*)0x7fff001fedcf = 0xd;
    *(uint8_t*)0x7fff001fedce = 0xe0;
    *(uint8_t*)0x7fff001fedcd = 0x72;
    *(uint8_t*)0x7fff001fedcc = 0x9b;
    *(uint8_t*)0x7fff001fedcb = 0x5a;
    *(uint8_t*)0x7fff001fedca = 0xfa;
    *(uint8_t*)0x7fff001fedc9 = 0x8b;
    *(uint64_t*)0x7fff001fedc8 = v10936;

    // 0x141d41a01: mov qword ptr [rbp - 0x48], r8
    *(uint8_t*)0x7fff001fedef = t366;
    *(uint8_t*)0x7fff001fedee = t367;
    *(uint8_t*)0x7fff001feded = t368;
    *(uint8_t*)0x7fff001fedec = t369;
    *(uint8_t*)0x7fff001fedeb = t370;
    *(uint8_t*)0x7fff001fedea = t371;
    *(uint8_t*)0x7fff001fede9 = t372;
    *(uint64_t*)0x7fff001fede8 = v11033;

    // 0x141d41a39: lea r9d, [rdx + r13]
    *(bytes<0>*)<sym> = t373;

    // 0x141d41a3d: and r9d, r14d
    *(bytes<0>*)<sym> = t374;

    // 0x141d41a54: cmp r11d, r9d
    *(bytes<0>*)<sym> = t375;

    // 0x141d41a5b: add r12d, r10d
    *(bytes<0>*)<sym> = t376;

    // 0x141d41a61: and r14d, r13d
    *(bytes<0>*)<sym> = t377;

    // 0x141d41a79: cmp r15d, r14d
    *(bytes<0>*)<sym> = t378;

    // 0x141d41a80: test r12d, 0x1fffffff
    *(bytes<0>*)<sym> = t379;

    // 0x141d41aa1: movzx r9d, r10b
    *(bytes<0>*)<sym> = t380;
    *(bytes<0>*)<sym> = t381;

    // 0x141d41ae2: mov qword ptr [rbx], rdi
    *(uint8_t*)0x7fff001fee47 = 0xd;
    *(uint8_t*)0x7fff001fee46 = 0xe0;
    *(uint8_t*)0x7fff001fee45 = 0x72;
    *(uint8_t*)0x7fff001fee44 = 0x9b;
    *(uint8_t*)0x7fff001fee43 = 0x5a;
    *(uint8_t*)0x7fff001fee42 = 0xfa;
    *(uint8_t*)0x7fff001fee41 = 0x8b;
    *(uint64_t*)0x7fff001fee40 = v11359;

    // 0x141d41ae5: mov qword ptr [rbx + 8], rax
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint64_t*)0x7fff001fee48 = v11349;

    // 0x141d41b19: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v11421;

    // 0x141d41bad: mov qword ptr [rbx + 0x30], rsi
    *(uint8_t*)0x7fff001fee77 = t382;
    *(uint8_t*)0x7fff001fee76 = t383;
    *(uint8_t*)0x7fff001fee75 = t384;
    *(uint8_t*)0x7fff001fee74 = t385;
    *(uint8_t*)0x7fff001fee73 = t386;
    *(uint8_t*)0x7fff001fee72 = t387;
    *(uint8_t*)0x7fff001fee71 = t388;
    *(uint64_t*)0x7fff001fee70 = v11627;

    // 0x141d41bb7: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v11648;

    // 0x141d41bda: mov qword ptr [rbx + 0x48], r8
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x60;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x4;
    *(uint64_t*)0x7fff001fee88 = v11678;

    // 0x141d41be9: mov qword ptr [rbx + 0x50], rdi
    *(uint8_t*)0x7fff001fee97 = t389;
    *(uint8_t*)0x7fff001fee96 = t390;
    *(uint8_t*)0x7fff001fee95 = t391;
    *(uint8_t*)0x7fff001fee94 = t392;
    *(uint8_t*)0x7fff001fee93 = t393;
    *(uint8_t*)0x7fff001fee92 = t394;
    *(uint8_t*)0x7fff001fee91 = t395;
    *(uint64_t*)0x7fff001fee90 = v11705;

    // 0x141d41c06: mov qword ptr [rbx + 0x88], rsi
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint64_t*)0x7fff001feec8 = v11736;

    // 0x141d41c9f: mov qword ptr [rbp - 0x80], r13
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v11321;

    // 0x141d41cb0: mov qword ptr [rbx + 0xe8], r8
    *(uint8_t*)0x7fff001fef2f = t396;
    *(uint8_t*)0x7fff001fef2e = t397;
    *(uint8_t*)0x7fff001fef2d = t398;
    *(uint8_t*)0x7fff001fef2c = t399;
    *(uint8_t*)0x7fff001fef2b = t400;
    *(uint8_t*)0x7fff001fef2a = t401;
    *(uint8_t*)0x7fff001fef29 = t402;
    *(uint64_t*)0x7fff001fef28 = v11949;

    // 0x141d41d5d: mov qword ptr [rbx + 0xf0], rdx
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v12160;

    // 0x141d41d84: mov qword ptr [rbx + 0xf8], rcx
    *(uint8_t*)0x7fff001fef3f = t403;
    *(uint8_t*)0x7fff001fef3e = t404;
    *(uint8_t*)0x7fff001fef3d = t405;
    *(uint8_t*)0x7fff001fef3c = t406;
    *(uint8_t*)0x7fff001fef3b = t407;
    *(uint8_t*)0x7fff001fef3a = t408;
    *(uint8_t*)0x7fff001fef39 = t409;
    *(uint64_t*)0x7fff001fef38 = v12193;

    // 0x141d41e07: mov qword ptr [rbp - 0x38], rdi
    *(uint8_t*)0x7fff001fedff = t410;
    *(uint8_t*)0x7fff001fedfe = t411;
    *(uint8_t*)0x7fff001fedfd = t412;
    *(uint8_t*)0x7fff001fedfc = t413;
    *(uint8_t*)0x7fff001fedfb = t414;
    *(uint8_t*)0x7fff001fedfa = t415;
    *(uint8_t*)0x7fff001fedf9 = t416;
    *(uint64_t*)0x7fff001fedf8 = v12332;

    // 0x141d41e87: mov qword ptr [rbp - 0x70], rdi
    *(uint8_t*)0x7fff001fedc7 = t417;
    *(uint8_t*)0x7fff001fedc6 = t418;
    *(uint8_t*)0x7fff001fedc5 = t419;
    *(uint8_t*)0x7fff001fedc4 = t420;
    *(uint8_t*)0x7fff001fedc3 = t421;
    *(uint8_t*)0x7fff001fedc2 = t422;
    *(uint8_t*)0x7fff001fedc1 = t423;
    *(uint64_t*)0x7fff001fedc0 = v12471;

    // 0x141d41f7d: mov qword ptr [rbp - 0x30], r8
    *(uint8_t*)0x7fff001fee07 = 0x44;
    *(uint8_t*)0x7fff001fee06 = 0xa1;
    *(uint8_t*)0x7fff001fee05 = 0xbc;
    *(uint8_t*)0x7fff001fee04 = 0x93;
    *(uint8_t*)0x7fff001fee03 = 0x27;
    *(uint8_t*)0x7fff001fee02 = 0x8b;
    *(uint8_t*)0x7fff001fee01 = 0x12;
    *(uint64_t*)0x7fff001fee00 = v12735;

    // 0x141d420d0: mov qword ptr [rbp - 0x78], rbx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v13104;

    // 0x141d4212f: mov qword ptr [rbx + 0x100], rsi
    *(uint8_t*)0x7fff001fef47 = t424;
    *(uint8_t*)0x7fff001fef46 = t425;
    *(uint8_t*)0x7fff001fef45 = t426;
    *(uint8_t*)0x7fff001fef44 = t427;
    *(uint8_t*)0x7fff001fef43 = t428;
    *(uint8_t*)0x7fff001fef42 = t429;
    *(uint8_t*)0x7fff001fef41 = t430;
    *(uint64_t*)0x7fff001fef40 = v13220;

    // 0x141d42140: mov qword ptr [rbx + 0x120], rsi
    *(uint8_t*)0x7fff001fef67 = t431;
    *(uint8_t*)0x7fff001fef66 = t432;
    *(uint8_t*)0x7fff001fef65 = t433;
    *(uint8_t*)0x7fff001fef64 = t434;
    *(uint8_t*)0x7fff001fef63 = t435;
    *(uint8_t*)0x7fff001fef62 = t436;
    *(uint8_t*)0x7fff001fef61 = t437;
    *(uint64_t*)0x7fff001fef60 = v13249;

    // 0x141d42171: mov qword ptr [rbx + 0x150], r12
    *(uint8_t*)0x7fff001fef97 = t438;
    *(uint8_t*)0x7fff001fef96 = t439;
    *(uint8_t*)0x7fff001fef95 = t440;
    *(uint8_t*)0x7fff001fef94 = t441;
    *(uint8_t*)0x7fff001fef93 = t442;
    *(uint8_t*)0x7fff001fef92 = t443;
    *(uint8_t*)0x7fff001fef91 = t444;
    *(uint64_t*)0x7fff001fef90 = v12609;

    // 0x141d42185: mov qword ptr [rbx + 0x158], rax
    *(uint64_t*)0x7fff001fef98 = v13351;

    // 0x141d4219a: mov qword ptr [rbx + 0x168], rcx
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = v13380;

    // 0x141d421a1: mov qword ptr [rbx + 0x160], rdi
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint64_t*)0x7fff001fefa0 = v13372;

    // 0x141d42283: mov qword ptr [r12 + 0x170], rdi
    *(uint8_t*)0x7fff001fefb7 = t445;
    *(uint8_t*)0x7fff001fefb6 = t446;
    *(uint8_t*)0x7fff001fefb5 = t447;
    *(uint8_t*)0x7fff001fefb4 = t448;
    *(uint8_t*)0x7fff001fefb3 = t449;
    *(uint8_t*)0x7fff001fefb2 = t450;
    *(uint8_t*)0x7fff001fefb1 = t451;
    *(uint64_t*)0x7fff001fefb0 = v13674;

    // 0x141d42337: mov qword ptr [r12 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v13865;

    // 0x14038fde0: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x38;
    *(uint8_t*)0x7fff001fee39 = 0xfd;
    *(uint64_t*)0x7fff001fee38 = 0x14038fde5;

    // 0x14038fded: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x38;
    *(uint8_t*)0x7fff001feff9 = 0xfd;
    *(uint64_t*)0x7fff001feff8 = 0x14038fdf1;

    // 0x14023c551: push r15
    *(uint8_t*)0x7fff001feff7 = t452;
    *(uint8_t*)0x7fff001feff6 = t453;
    *(uint8_t*)0x7fff001feff5 = t454;
    *(uint8_t*)0x7fff001feff4 = t455;
    *(uint8_t*)0x7fff001feff3 = t456;
    *(uint8_t*)0x7fff001feff2 = t457;
    *(uint8_t*)0x7fff001feff1 = t458;
    *(uint64_t*)0x7fff001feff0 = v14164;

    // 0x14023c553: push r14
    *(uint8_t*)0x7fff001fefef = t459;
    *(uint8_t*)0x7fff001fefee = t460;
    *(uint8_t*)0x7fff001fefed = t461;
    *(uint8_t*)0x7fff001fefec = t462;
    *(uint8_t*)0x7fff001fefeb = t463;
    *(uint8_t*)0x7fff001fefea = t464;
    *(uint8_t*)0x7fff001fefe9 = t465;
    *(uint64_t*)0x7fff001fefe8 = v14140;

    // 0x14023c555: push r12
    *(uint8_t*)0x7fff001fefe7 = 0x0;
    *(uint8_t*)0x7fff001fefe6 = 0x0;
    *(uint8_t*)0x7fff001fefe5 = 0x60;
    *(uint8_t*)0x7fff001fefe4 = 0x0;
    *(uint8_t*)0x7fff001fefe3 = 0x0;
    *(uint8_t*)0x7fff001fefe2 = 0x0;
    *(uint8_t*)0x7fff001fefe1 = 0x4;
    *(uint64_t*)0x7fff001fefe0 = v14138;

    // 0x14023c557: push rsi
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x0;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x0;
    *(uint64_t*)0x7fff001fefd8 = v14148;

    // 0x14023c558: push rdi
    *(uint8_t*)0x7fff001fefd7 = 0x44;
    *(uint8_t*)0x7fff001fefd6 = 0xa1;
    *(uint8_t*)0x7fff001fefd5 = 0xbc;
    *(uint8_t*)0x7fff001fefd4 = 0x93;
    *(uint8_t*)0x7fff001fefd3 = 0x27;
    *(uint8_t*)0x7fff001fefd2 = 0x8b;
    *(uint8_t*)0x7fff001fefd1 = 0x12;
    *(uint64_t*)0x7fff001fefd0 = v14180;

    // 0x14023c559: push rbp
    *(uint8_t*)0x7fff001fefcf = t466;
    *(uint8_t*)0x7fff001fefce = t467;
    *(uint8_t*)0x7fff001fefcd = t468;
    *(uint8_t*)0x7fff001fefcc = t469;
    *(uint8_t*)0x7fff001fefcb = t470;
    *(uint8_t*)0x7fff001fefca = t471;
    *(uint8_t*)0x7fff001fefc9 = t472;
    *(uint64_t*)0x7fff001fefc8 = v14170;

    // 0x14023c55a: push rbx
    *(uint8_t*)0x7fff001fefc7 = t473;
    *(uint8_t*)0x7fff001fefc6 = t474;
    *(uint8_t*)0x7fff001fefc5 = t475;
    *(uint8_t*)0x7fff001fefc4 = t476;
    *(uint8_t*)0x7fff001fefc3 = t477;
    *(uint8_t*)0x7fff001fefc2 = t478;
    *(uint8_t*)0x7fff001fefc1 = t479;
    *(uint64_t*)0x7fff001fefc0 = v14178;

    // 0x14023c55f: mov ebp, edx
    *(bytes<0>*)<sym> = t480;

    // 0x14023c561: mov ebx, r8d
    *(bytes<0>*)<sym> = t481;

    // 0x14023c5e7: call rax
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x1;
    *(uint8_t*)0x7fff001fef9b = 0x40;
    *(uint8_t*)0x7fff001fef9a = 0x23;
    *(uint8_t*)0x7fff001fef99 = 0xc5;
    *(uint64_t*)0x7fff001fef98 = 0x14023c5e9;

    // 0x8480d84f26ede600: add byte ptr [rax], al
    *(uint8_t*)0x8480d84f26edd8bc = 0xb4;
```
