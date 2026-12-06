# Devirtualized pseudocode — chain driver_140477cc9

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140477cc9` |
| seed | `0x506687a53cac62d6` |
| insns_emulated | `4000` |
| expected_insns | `2566` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xa802b86bb1669249` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 2421 |
| raw mem_writes | 4964 |
| stmts after lifting | 4823 |
| constant-only writes before fold | 2863 |
| constant-only writes after fold  | 2863 |
| byte-stores coalesced | 251 |
| stmts killed by DCE | 2221 |
| CSE duplicate RHS avoided | 53 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 1.89 |

## Final register state (meta.final_regs)

```
   rax = 0x9f99cafc
   rcx = 0x970f
   rdx = 0x0
   r12 = 0x0
   r13 = 0x4
   rsp = 0x7fff001fef68
   rip = 0xa802b86bb166924b
```

## CSE common sub-expressions

```
    t1 = (v3521 - v3291)
    t2 = (v3745 - v3291)
    t3 = (v3291 + v3741)
    t4 = (v3747 - v3741)
    t5 = (v3347 - v4162)
    t6 = (v4309 + v4260)
    t7 = (v4364 + v4260)
    t8 = (v4383 + v4260)
    t9 = (v4402 + v4260)
   t10 = (v4443 - v4445)
   t11 = (v4447 + v4436)
   t12 = (v4463 + v4455)
   t13 = (v4982 + v4964)
   t14 = (v5003 - v4984)
   t15 = (v5078 + v5005)
   t16 = (v5892 - v3334)
   t17 = (v5894 - v4964)
   t18 = (v5902 - v5475)
   t19 = (v5936 + v5944)
   t20 = (v5475 + v4984)
   t21 = concat(v5259, v5260, v5261, v5262, v5270, v5271, v5272, v7051)
   t22 = (v7285 ^ v7281)
   t23 = (v7287 * v7281)
   t24 = (v7298 >> 0x3c)
   t25 = (v7307 >> 0x20)
   t26 = (v7309 >> (zext<64>(extract<7:0>(v7300)) & 0x3f))
   t27 = (v7325 ^ v7323)
   t28 = (v7327 * v7323)
   t29 = (v7338 >> 0x3c)
   t30 = (v7347 >> 0x20)
   t31 = (v7349 >> (zext<64>(extract<7:0>(v7340)) & 0x3f))
   t32 = (v7316 ^ v7294)
   t33 = (v7363 * v7281)
   t34 = (v7356 ^ v7334)
   t35 = (v7374 * v7323)
   t36 = (v7381 ^ v7370)
   t37 = (v7392 ^ v7385)
   t38 = (v7403 ^ v7401)
   t39 = (v7405 * v7401)
   t40 = (v7416 >> 0x3c)
   t41 = (v7425 >> 0x20)
   t42 = (v7427 >> (zext<64>(extract<7:0>(v7418)) & 0x3f))
   t43 = (v7434 ^ v7412)
   t44 = (v7441 * v7401)
   t45 = (v7448 ^ v7370)
   t46 = (v7459 ^ v7452)
   t47 = (v7461 | v7394)
   t48 = (v7477 ^ v7475)
   t49 = (v7479 * v7475)
   t50 = (v7490 >> 0x3c)
   t51 = (v7499 >> 0x20)
   t52 = (v7501 >> (zext<64>(extract<7:0>(v7492)) & 0x3f))
   t53 = (v7508 ^ v7486)
   t54 = (v7515 * v7475)
   t55 = (v7522 ^ v7370)
   t56 = (v7533 ^ v7526)
   t57 = (v7535 | v7468)
   t58 = concat(0x0, ((v7562 == 0) ? 0x1 : 0x0))
   t59 = zext<?>(v7570)
   t60 = (v8698 | v8680)
   t61 = (v8669 | v8700)
   t62 = (v8714 - v8332)
   t63 = (v8716 + v8724)
   t64 = (v8754 * v8726)
   t65 = (v8332 + v8756)
   t66 = (v8768 - v8760)
   t67 = (v8770 + v8724)
   t68 = (v8790 - v8756)
   t69 = (v8825 + v8817)
   t70 = (v9668 * v9648)
   t71 = (v9769 * v9749)
   t72 = (v10114 * v10107)
   t73 = (v10120 + v10116)
   t74 = (v10173 * v10153)
   t75 = (v10505 + v10488)
   t76 = (v10520 - v10512)
   t77 = (v10530 + v10522)
   t78 = (v10682 + v10512)
   t79 = (v11088 ^ v11086)
   t80 = (v11092 * v11086)
   t81 = (v11103 >> 0x3c)
   t82 = (v11112 >> 0x20)
   t83 = (v11114 >> (zext<64>(extract<7:0>(v11105)) & 0x3f))
   t84 = (v11130 ^ v11128)
   t85 = (v11132 * v11128)
   t86 = (v11143 >> 0x3c)
   t87 = (v11152 >> 0x20)
   t88 = (v11154 >> (zext<64>(extract<7:0>(v11145)) & 0x3f))
   t89 = (v11121 ^ v11099)
   t90 = (v11168 * v11086)
   t91 = (v11161 ^ v11139)
   t92 = (v11179 * v11128)
   t93 = (v11186 ^ v11175)
   t94 = (v11197 ^ v11190)
   t95 = (v11219 ^ v11206)
   t96 = (v11221 * v11206)
   t97 = (v11232 >> 0x3c)
   t98 = (v11241 >> 0x20)
   t99 = (v11243 >> (zext<64>(extract<7:0>(v11234)) & 0x3f))
  t100 = (v11250 ^ v11228)
  t101 = (v11257 * v11206)
  t102 = (v11264 ^ v11175)
  t103 = (v11286 ^ v11268)
  t104 = (v11297 ^ v11295)
  t105 = (v11299 * v11295)
  t106 = (v11310 >> 0x3c)
  t107 = (v11319 >> 0x20)
  t108 = (v11321 >> (zext<64>(extract<7:0>(v11312)) & 0x3f))
  t109 = (v11288 | v11199)
  t110 = (v11328 ^ v11306)
  t111 = (v11342 * v11295)
  t112 = (v11349 ^ v11175)
  t113 = (v11360 ^ v11353)
  t114 = (v11362 | v11335)
  t115 = concat(0x0, ((v11392 == 1) ? 0x1 : 0x0))
  t116 = zext<?>(v11683)
  t117 = (v11821 | v11684)
  t118 = (v11835 * v11828)
  t119 = (v11841 + v11837)
  t120 = (v11843 * v2059)
  t121 = (v12015 - v11957)
  t122 = (v12025 - v12006)
  t123 = (v12035 + v12027)
  t124 = (v12006 + v11957)
  t125 = (v12051 + v12047)
  t126 = (v12017 - v12270)
  t127 = (v12285 + v12277)
  t128 = (v12270 + v11957)
  t129 = (v12299 + v12295)
  t130 = (v13147 - v13140)
  t131 = (v13149 + v13246)
  t132 = (v13246 - v13250)
  t133 = (v13505 - v13168)
  t134 = (v13890 * v13892)
  t135 = (v13898 * v13892)
  t136 = (v13888 + v13892)
  t137 = (v13894 + v13888)
  t138 = (v13900 + v13888)
  t139 = (v13888 + v13922)
  t140 = (v13888 + v13926)
  t141 = (v13926 ^ v13947)
  t142 = (v13949 * v13947)
  t143 = (v13960 >> 0x3c)
  t144 = (v13969 >> 0x20)
  t145 = (v13971 >> (zext<64>(extract<7:0>(v13962)) & 0x3f))
  t146 = (v13978 ^ v13956)
  t147 = (v13985 * v13947)
  t148 = (v13992 ^ v11175)
  t149 = (v14028 - v13859)
  t150 = (v14030 - v14024)
  t151 = (v14086 + v14038)
  t152 = (v14088 * v14114)
  t153 = (v14024 + v14116)
  t154 = (v14120 + v13859)
  t155 = (v14138 - v14116)
  t156 = (v14154 - v14122)
  t157 = (v14146 - v14166)
  t158 = (v14178 + v14170)
  t159 = (v14122 + v11877)
  t160 = (v14188 + v14166)
  t161 = (v14204 + v14196)
  t162 = (v14247 - v13869)
  t163 = (v14276 + v14257)
  t164 = (v14298 - v14294)
  t165 = (v14306 - v14294)
  t166 = (v14314 - v14294)
  t167 = (v13904 - v14322)
  t168 = (v14322 + v14350)
  t169 = (v14382 - v14424)
  t170 = (v14390 - v14424)
  t171 = (v14398 - v14424)
  t172 = (v14414 + v14424)
  t173 = (v14428 * v14114)
  t174 = (v14436 - v14460)
  t175 = (v14444 - v14460)
  t176 = (v14452 + v14460)
  t177 = (v14474 - v14492)
  t178 = (v14482 + v14492)
  t179 = (v14526 * v11903)
  t180 = (v14528 + v13524)
  t181 = (v14540 + v13149)
  t182 = (v14550 + v13140)
  t183 = (v14532 * v14464)
  t184 = (v14566 - v14562)
  t185 = (v14542 - v14562)
  t186 = (v14552 + v14562)
  t187 = (v14576 - v14592)
  t188 = (v14584 + v14592)
  t189 = (v14612 + v14604)
  t190 = (v14647 | v14560)
  t191 = (v14656 | v11776)
  t192 = (v14670 * v13928)
  t193 = (v14677 + v14350)
  t194 = (v14654 * v14689)
  t195 = (v14695 * v14691)
  t196 = (v14701 * v14691)
  t197 = (v14697 + v14689)
  t198 = (v14715 & 0xffffffffffff0000)
  t199 = (v14717 - v14689)
  t200 = (v14724 + v14749)
  t201 = (v14751 + v14703)
  t202 = (v14707 + v14767)
  t203 = (v14703 - v14767)
  t204 = (v15242 | v15249)
  t205 = (v15260 * v15258)
  t206 = (v15266 + v15262)
  t207 = (v15268 * v10488)
  t208 = (v15351 * v15158)
  t209 = (v15359 + v15321)
  t210 = -(v15363)
  t211 = (v15387 + v15371)
  t212 = (v15412 | v15158)
  t213 = (v15419 | v15249)
  t214 = (v15445 * v15437)
  t215 = (v15515 * v15517)
  t216 = (v15517 + v15507)
  t217 = (v15531 + v15507)
  t218 = (v15519 + v15507)
  t219 = (v15579 - v15575)
  t220 = (v15597 - v15575)
  t221 = (v15523 - v15605)
  t222 = (v15613 - v15639)
  t223 = (v15643 * v15158)
  t224 = (v15621 - v15639)
  t225 = (v15655 - v15651)
  t226 = (v15671 + v15663)
  t227 = (v15497 + v15605)
  t228 = (v15629 - v15639)
  t229 = (v15681 + v15639)
  t230 = (v15689 - v15651)
  t231 = (v15697 + v15651)
  t232 = (v15705 - v15721)
  t233 = (v15713 + v15721)
  t234 = (v15741 + v15733)
  t235 = (v15814 - v15780)
  t236 = (v15832 - v15852)
  t237 = (v15866 + v15864)
  t238 = (v15868 * v15158)
  t239 = (v15894 + v15902)
  t240 = (v15993 * v15158)
  t241 = (v15983 - v16001)
  t242 = (v16013 + v16005)
  t243 = (v16005 - v16023)
  t244 = (v16035 + v16027)
  t245 = (v16073 + v16001)
  t246 = (v16081 + v16023)
  t247 = (v16105 + v16097)
  t248 = (v16107 + v14220)
  t249 = zext<?>(v16333)
  t250 = (v16336 << 0x2e)
  t251 = (v16360 * v16358)
  t252 = (v16366 >> 0x20)
  t253 = (v16375 >> 0x3c)
  t254 = (v16368 >> (zext<64>(extract<7:0>(v16377)) & 0x3f))
  t255 = (v16384 ^ v16362)
  t256 = (v16391 * v16358)
  t257 = (v16398 ^ v16349)
  t258 = concat(extract<63:8>(v16362), 0x0)
  t259 = (v16411 * v16402)
  t260 = (v16417 ^ v16349)
  t261 = (v16419 ^ v16413)
  t262 = zext<?>(v16433)
  t263 = zext<?>(v16438)
  t264 = zext<?>(v16446)
  t265 = zext<?>(v16451)
  t266 = (v16459 & v16426)
  t267 = (v16426 >> 0x21)
  t268 = (v16475 * v16402)
  t269 = (v16481 - v16477)
  t270 = extract<63:56>(v2048)
  t271 = extract<55:48>(v2048)
  t272 = extract<47:40>(v2048)
  t273 = extract<39:32>(v2048)
  t274 = extract<31:24>(v2048)
  t275 = extract<23:16>(v2048)
  t276 = extract<15:8>(v2048)
  t277 = extract<63:56>(v2050)
  t278 = extract<55:48>(v2050)
  t279 = extract<47:40>(v2050)
  t280 = extract<39:32>(v2050)
  t281 = extract<31:24>(v2050)
  t282 = extract<23:16>(v2050)
  t283 = extract<15:8>(v2050)
  t284 = extract<63:56>(v2054)
  t285 = extract<55:48>(v2054)
  t286 = extract<47:40>(v2054)
  t287 = extract<39:32>(v2054)
  t288 = extract<31:24>(v2054)
  t289 = extract<23:16>(v2054)
  t290 = extract<15:8>(v2054)
  t291 = extract<63:56>(v2058)
  t292 = extract<55:48>(v2058)
  t293 = extract<47:40>(v2058)
  t294 = extract<39:32>(v2058)
  t295 = extract<31:24>(v2058)
  t296 = extract<23:16>(v2058)
  t297 = extract<15:8>(v2058)
  t298 = extract<63:56>(v2056)
  t299 = extract<55:48>(v2056)
  t300 = extract<47:40>(v2056)
  t301 = extract<39:32>(v2056)
  t302 = extract<31:24>(v2056)
  t303 = extract<23:16>(v2056)
  t304 = extract<15:8>(v2056)
  t305 = extract<63:56>(v2051)
  t306 = extract<55:48>(v2051)
  t307 = extract<47:40>(v2051)
  t308 = extract<39:32>(v2051)
  t309 = extract<31:24>(v2051)
  t310 = extract<23:16>(v2051)
  t311 = extract<15:8>(v2051)
  t312 = extract<63:56>(v2053)
  t313 = extract<55:48>(v2053)
  t314 = extract<47:40>(v2053)
  t315 = extract<39:32>(v2053)
  t316 = extract<31:24>(v2053)
  t317 = extract<23:16>(v2053)
  t318 = extract<15:8>(v2053)
  t319 = extract<63:56>(v2055)
  t320 = extract<55:48>(v2055)
  t321 = extract<47:40>(v2055)
  t322 = extract<39:32>(v2055)
  t323 = extract<31:24>(v2055)
  t324 = extract<23:16>(v2055)
  t325 = extract<15:8>(v2055)
  t326 = extract<63:56>(v2057)
  t327 = extract<55:48>(v2057)
  t328 = extract<47:40>(v2057)
  t329 = extract<39:32>(v2057)
  t330 = extract<31:24>(v2057)
  t331 = extract<23:16>(v2057)
  t332 = extract<15:8>(v2057)
  t333 = extract<63:56>(v2403)
  t334 = extract<55:48>(v2403)
  t335 = extract<47:40>(v2403)
  t336 = extract<39:32>(v2403)
  t337 = extract<31:24>(v2403)
  t338 = extract<23:16>(v2403)
  t339 = extract<15:8>(v2403)
  t340 = extract<63:56>(v2059)
  t341 = extract<55:48>(v2059)
  t342 = extract<47:40>(v2059)
  t343 = extract<39:32>(v2059)
  t344 = extract<31:24>(v2059)
  t345 = extract<23:16>(v2059)
  t346 = extract<15:8>(v2059)
  t347 = extract<63:56>(v2049)
  t348 = extract<55:48>(v2049)
  t349 = extract<47:40>(v2049)
  t350 = extract<39:32>(v2049)
  t351 = extract<31:24>(v2049)
  t352 = extract<23:16>(v2049)
  t353 = extract<15:8>(v2049)
  t354 = extract<63:56>(v2805)
  t355 = extract<55:48>(v2805)
  t356 = extract<47:40>(v2805)
  t357 = extract<39:32>(v2805)
  t358 = extract<31:24>(v2805)
  t359 = extract<23:16>(v2805)
  t360 = extract<15:8>(v2805)
  t361 = extract<63:56>(v3274)
  t362 = extract<55:48>(v3274)
  t363 = extract<47:40>(v3274)
  t364 = extract<39:32>(v3274)
  t365 = extract<31:24>(v3274)
  t366 = extract<23:16>(v3274)
  t367 = extract<15:8>(v3274)
  t368 = extract<63:56>(v3293)
  t369 = extract<55:48>(v3293)
  t370 = extract<47:40>(v3293)
  t371 = extract<39:32>(v3293)
  t372 = extract<31:24>(v3293)
  t373 = extract<23:16>(v3293)
  t374 = extract<15:8>(v3293)
  t375 = extract<63:56>(v3321)
  t376 = extract<55:48>(v3321)
  t377 = extract<47:40>(v3321)
  t378 = extract<39:32>(v3321)
  t379 = extract<31:24>(v3321)
  t380 = extract<23:16>(v3321)
  t381 = extract<15:8>(v3321)
  t382 = extract<63:56>(v3334)
  t383 = extract<55:48>(v3334)
  t384 = extract<47:40>(v3334)
  t385 = extract<39:32>(v3334)
  t386 = extract<31:24>(v3334)
  t387 = extract<23:16>(v3334)
  t388 = extract<15:8>(v3334)
  t389 = extract<63:56>(v3362)
  t390 = extract<55:48>(v3362)
  t391 = extract<47:40>(v3362)
  t392 = extract<39:32>(v3362)
  t393 = extract<31:24>(v3362)
  t394 = extract<23:16>(v3362)
  t395 = extract<15:8>(v3362)
  t396 = extract<63:56>(v3375)
  t397 = extract<55:48>(v3375)
  t398 = extract<47:40>(v3375)
  t399 = extract<39:32>(v3375)
  t400 = extract<31:24>(v3375)
  t401 = extract<23:16>(v3375)
  t402 = extract<15:8>(v3375)
  t403 = extract<63:56>(v4274)
  t404 = extract<55:48>(v4274)
  t405 = extract<47:40>(v4274)
  t406 = extract<39:32>(v4274)
  t407 = extract<31:24>(v4274)
  t408 = extract<23:16>(v4274)
  t409 = extract<15:8>(v4274)
  t410 = extract<63:56>(v4465)
  t411 = extract<55:48>(v4465)
  t412 = extract<47:40>(v4465)
  t413 = extract<39:32>(v4465)
  t414 = extract<31:24>(v4465)
  t415 = extract<23:16>(v4465)
  t416 = extract<15:8>(v4465)
  t417 = extract<63:56>(v4984)
  t418 = extract<55:48>(v4984)
  t419 = extract<47:40>(v4984)
  t420 = extract<39:32>(v4984)
  t421 = extract<31:24>(v4984)
  t422 = extract<23:16>(v4984)
  t423 = extract<15:8>(v4984)
  t424 = extract<63:56>(v5252)
  t425 = extract<55:48>(v5252)
  t426 = extract<47:40>(v5252)
  t427 = extract<39:32>(v5252)
  t428 = extract<31:24>(v5252)
  t429 = extract<23:16>(v5252)
  t430 = extract<15:8>(v5252)
  t431 = (extract<31:0>(v7568) & 0x1)
  t432 = extract<63:56>(v7571)
  t433 = extract<55:48>(v7571)
  t434 = extract<47:40>(v7571)
  t435 = extract<39:32>(v7571)
  t436 = extract<31:24>(v7570)
  t437 = extract<23:16>(v7570)
  t438 = extract<15:8>(v7570)
  t439 = extract<63:56>(v8680)
  t440 = extract<55:48>(v8680)
  t441 = extract<47:40>(v8680)
  t442 = extract<39:32>(v8680)
  t443 = extract<63:56>(v8736)
  t444 = extract<55:48>(v8736)
  t445 = extract<47:40>(v8736)
  t446 = extract<39:32>(v8736)
  t447 = extract<31:24>(v8736)
  t448 = extract<23:16>(v8736)
  t449 = extract<15:8>(v8736)
  t450 = extract<63:56>(v8798)
  t451 = extract<55:48>(v8798)
  t452 = extract<47:40>(v8798)
  t453 = extract<39:32>(v8798)
  t454 = extract<31:24>(v8798)
  t455 = extract<23:16>(v8798)
  t456 = extract<15:8>(v8798)
  t457 = extract<63:56>(v8827)
  t458 = extract<55:48>(v8827)
  t459 = extract<47:40>(v8827)
  t460 = extract<39:32>(v8827)
  t461 = extract<31:24>(v8827)
  t462 = extract<23:16>(v8827)
  t463 = extract<15:8>(v8827)
  t464 = extract<63:56>(v9610)
  t465 = extract<55:48>(v9610)
  t466 = extract<47:40>(v9610)
  t467 = extract<39:32>(v9610)
  t468 = extract<31:24>(v9610)
  t469 = extract<23:16>(v9610)
  t470 = extract<15:8>(v9610)
  t471 = extract<63:56>(v9730)
  t472 = extract<55:48>(v9730)
  t473 = extract<47:40>(v9730)
  t474 = extract<39:32>(v9730)
  t475 = extract<31:24>(v9730)
  t476 = extract<23:16>(v9730)
  t477 = extract<15:8>(v9730)
  t478 = extract<63:56>(v9813)
  t479 = extract<55:48>(v9813)
  t480 = extract<47:40>(v9813)
  t481 = extract<39:32>(v9813)
  t482 = extract<31:24>(v9813)
  t483 = extract<23:16>(v9813)
  t484 = extract<15:8>(v9813)
  t485 = extract<63:56>(v10217)
  t486 = extract<55:48>(v10217)
  t487 = extract<47:40>(v10217)
  t488 = extract<39:32>(v10217)
  t489 = extract<31:24>(v10217)
  t490 = extract<23:16>(v10217)
  t491 = extract<15:8>(v10217)
  t492 = extract<63:56>(v10461)
  t493 = extract<55:48>(v10461)
  t494 = extract<47:40>(v10461)
  t495 = extract<39:32>(v10461)
  t496 = extract<31:24>(v10461)
  t497 = extract<23:16>(v10461)
  t498 = extract<15:8>(v10461)
  t499 = extract<63:56>(v10488)
  t500 = extract<55:48>(v10488)
  t501 = extract<47:40>(v10488)
  t502 = extract<39:32>(v10488)
  t503 = extract<31:24>(v10488)
  t504 = extract<23:16>(v10488)
  t505 = extract<15:8>(v10488)
  t506 = extract<63:56>(v10686)
  t507 = extract<55:48>(v10686)
  t508 = extract<47:40>(v10686)
  t509 = extract<39:32>(v10686)
  t510 = extract<31:24>(v10686)
  t511 = extract<23:16>(v10686)
  t512 = extract<15:8>(v10686)
  t513 = extract<63:56>(v11090)
  t514 = extract<55:48>(v11090)
  t515 = extract<47:40>(v11090)
  t516 = extract<39:32>(v11090)
  t517 = extract<31:24>(v11090)
  t518 = extract<23:16>(v11090)
  t519 = extract<15:8>(v11090)
  t520 = extract<63:56>(v11175)
  t521 = extract<55:48>(v11175)
  t522 = extract<47:40>(v11175)
  t523 = extract<39:32>(v11175)
  t524 = extract<31:24>(v11175)
  t525 = extract<23:16>(v11175)
  t526 = extract<15:8>(v11175)
  t527 = (extract<31:0>(v11681) & 0x1)
  t528 = extract<63:56>(v11684)
  t529 = extract<55:48>(v11684)
  t530 = extract<47:40>(v11684)
  t531 = extract<39:32>(v11684)
  t532 = extract<31:24>(v11683)
  t533 = extract<23:16>(v11683)
  t534 = extract<15:8>(v11683)
  t535 = extract<63:56>(v11862)
  t536 = extract<55:48>(v11862)
  t537 = extract<47:40>(v11862)
  t538 = extract<39:32>(v11862)
  t539 = extract<31:24>(v11862)
  t540 = extract<23:16>(v11862)
  t541 = extract<15:8>(v11862)
  t542 = extract<63:56>(v11890)
  t543 = extract<55:48>(v11890)
  t544 = extract<47:40>(v11890)
  t545 = extract<39:32>(v11890)
  t546 = extract<31:24>(v11890)
  t547 = extract<23:16>(v11890)
  t548 = extract<15:8>(v11890)
  t549 = extract<63:56>(v11903)
  t550 = extract<55:48>(v11903)
  t551 = extract<47:40>(v11903)
  t552 = extract<39:32>(v11903)
  t553 = extract<31:24>(v11903)
  t554 = extract<23:16>(v11903)
  t555 = extract<15:8>(v11903)
  t556 = extract<63:56>(v11931)
  t557 = extract<55:48>(v11931)
  t558 = extract<47:40>(v11931)
  t559 = extract<39:32>(v11931)
  t560 = extract<31:24>(v11931)
  t561 = extract<23:16>(v11931)
  t562 = extract<15:8>(v11931)
  t563 = extract<63:56>(v11944)
  t564 = extract<55:48>(v11944)
  t565 = extract<47:40>(v11944)
  t566 = extract<39:32>(v11944)
  t567 = extract<31:24>(v11944)
  t568 = extract<23:16>(v11944)
  t569 = extract<15:8>(v11944)
  t570 = extract<63:56>(v11972)
  t571 = extract<55:48>(v11972)
  t572 = extract<47:40>(v11972)
  t573 = extract<39:32>(v11972)
  t574 = extract<31:24>(v11972)
  t575 = extract<23:16>(v11972)
  t576 = extract<15:8>(v11972)
  t577 = extract<63:56>(v11985)
  t578 = extract<55:48>(v11985)
  t579 = extract<47:40>(v11985)
  t580 = extract<39:32>(v11985)
  t581 = extract<31:24>(v11985)
  t582 = extract<23:16>(v11985)
  t583 = extract<15:8>(v11985)
  t584 = extract<63:56>(v11957)
  t585 = extract<55:48>(v11957)
  t586 = extract<47:40>(v11957)
  t587 = extract<39:32>(v11957)
  t588 = extract<31:24>(v11957)
  t589 = extract<23:16>(v11957)
  t590 = extract<15:8>(v11957)
  t591 = extract<63:56>(v13149)
  t592 = extract<55:48>(v13149)
  t593 = extract<47:40>(v13149)
  t594 = extract<39:32>(v13149)
  t595 = extract<31:24>(v13149)
  t596 = extract<23:16>(v13149)
  t597 = extract<15:8>(v13149)
  t598 = extract<63:56>(v13250)
  t599 = extract<55:48>(v13250)
  t600 = extract<47:40>(v13250)
  t601 = extract<39:32>(v13250)
  t602 = extract<31:24>(v13250)
  t603 = extract<23:16>(v13250)
  t604 = extract<15:8>(v13250)
  t605 = extract<63:56>(v13505)
  t606 = extract<55:48>(v13505)
  t607 = extract<47:40>(v13505)
  t608 = extract<39:32>(v13505)
  t609 = extract<31:24>(v13505)
  t610 = extract<23:16>(v13505)
  t611 = extract<15:8>(v13505)
  t612 = extract<63:56>(v13524)
  t613 = extract<55:48>(v13524)
  t614 = extract<47:40>(v13524)
  t615 = extract<39:32>(v13524)
  t616 = extract<31:24>(v13524)
  t617 = extract<23:16>(v13524)
  t618 = extract<15:8>(v13524)
  t619 = extract<63:56>(v13543)
  t620 = extract<55:48>(v13543)
  t621 = extract<47:40>(v13543)
  t622 = extract<39:32>(v13543)
  t623 = extract<31:24>(v13543)
  t624 = extract<23:16>(v13543)
  t625 = extract<15:8>(v13543)
  t626 = extract<63:56>(v13928)
  t627 = extract<55:48>(v13928)
  t628 = extract<47:40>(v13928)
  t629 = extract<39:32>(v13928)
  t630 = extract<31:24>(v13928)
  t631 = extract<23:16>(v13928)
  t632 = extract<15:8>(v13928)
  t633 = extract<63:56>(v13996)
  t634 = extract<55:48>(v13996)
  t635 = extract<47:40>(v13996)
  t636 = extract<39:32>(v13996)
  t637 = extract<31:24>(v13996)
  t638 = extract<23:16>(v13996)
  t639 = extract<15:8>(v13996)
  t640 = extract<63:56>(v14220)
  t641 = extract<55:48>(v14220)
  t642 = extract<47:40>(v14220)
  t643 = extract<39:32>(v14220)
  t644 = extract<31:24>(v14220)
  t645 = extract<23:16>(v14220)
  t646 = extract<15:8>(v14220)
  t647 = extract<63:56>(v14856)
  t648 = extract<55:48>(v14856)
  t649 = extract<47:40>(v14856)
  t650 = extract<39:32>(v14856)
  t651 = extract<31:24>(v14856)
  t652 = extract<23:16>(v14856)
  t653 = extract<15:8>(v14856)
  t654 = extract<63:56>(v14518)
  t655 = extract<55:48>(v14518)
  t656 = extract<47:40>(v14518)
  t657 = extract<39:32>(v14518)
  t658 = extract<31:24>(v14518)
  t659 = extract<23:16>(v14518)
  t660 = extract<15:8>(v14518)
  t661 = extract<63:56>(v14626)
  t662 = extract<55:48>(v14626)
  t663 = extract<47:40>(v14626)
  t664 = extract<39:32>(v14626)
  t665 = extract<31:24>(v14626)
  t666 = extract<23:16>(v14626)
  t667 = extract<15:8>(v14626)
  t668 = extract<63:56>(v14681)
  t669 = extract<55:48>(v14681)
  t670 = extract<47:40>(v14681)
  t671 = extract<39:32>(v14681)
  t672 = extract<31:24>(v14681)
  t673 = extract<23:16>(v14681)
  t674 = extract<15:8>(v14681)
  t675 = extract<63:56>(v14791)
  t676 = extract<55:48>(v14791)
  t677 = extract<47:40>(v14791)
  t678 = extract<39:32>(v14791)
  t679 = extract<31:24>(v14791)
  t680 = extract<23:16>(v14791)
  t681 = extract<15:8>(v14791)
  t682 = extract<63:56>(v15276)
  t683 = extract<55:48>(v15276)
  t684 = extract<47:40>(v15276)
  t685 = extract<39:32>(v15276)
  t686 = extract<31:24>(v15276)
  t687 = extract<23:16>(v15276)
  t688 = extract<15:8>(v15276)
  t689 = extract<63:56>(v15391)
  t690 = extract<55:48>(v15391)
  t691 = extract<47:40>(v15391)
  t692 = extract<39:32>(v15391)
  t693 = extract<31:24>(v15391)
  t694 = extract<23:16>(v15391)
  t695 = extract<15:8>(v15391)
  t696 = extract<63:56>(v15456)
  t697 = extract<55:48>(v15456)
  t698 = extract<47:40>(v15456)
  t699 = extract<39:32>(v15456)
  t700 = extract<31:24>(v15456)
  t701 = extract<23:16>(v15456)
  t702 = extract<15:8>(v15456)
  t703 = extract<63:56>(v15475)
  t704 = extract<55:48>(v15475)
  t705 = extract<47:40>(v15475)
  t706 = extract<39:32>(v15475)
  t707 = extract<31:24>(v15475)
  t708 = extract<23:16>(v15475)
  t709 = extract<15:8>(v15475)
  t710 = extract<63:56>(v15757)
  t711 = extract<55:48>(v15757)
  t712 = extract<47:40>(v15757)
  t713 = extract<39:32>(v15757)
  t714 = extract<31:24>(v15757)
  t715 = extract<23:16>(v15757)
  t716 = extract<15:8>(v15757)
  t717 = extract<63:56>(v15906)
  t718 = extract<55:48>(v15906)
  t719 = extract<47:40>(v15906)
  t720 = extract<39:32>(v15906)
  t721 = extract<31:24>(v15906)
  t722 = extract<23:16>(v15906)
  t723 = extract<15:8>(v15906)
  t724 = extract<63:56>(v16187)
  t725 = extract<55:48>(v16187)
  t726 = extract<47:40>(v16187)
  t727 = extract<39:32>(v16187)
  t728 = extract<31:24>(v16187)
  t729 = extract<23:16>(v16187)
  t730 = extract<15:8>(v16187)
  t731 = extract<63:56>(v16163)
  t732 = extract<55:48>(v16163)
  t733 = extract<47:40>(v16163)
  t734 = extract<39:32>(v16163)
  t735 = extract<31:24>(v16163)
  t736 = extract<23:16>(v16163)
  t737 = extract<15:8>(v16163)
  t738 = extract<63:56>(v16185)
  t739 = extract<55:48>(v16185)
  t740 = extract<47:40>(v16185)
  t741 = extract<39:32>(v16185)
  t742 = extract<31:24>(v16185)
  t743 = extract<23:16>(v16185)
  t744 = extract<15:8>(v16185)
  t745 = extract<63:56>(v16171)
  t746 = extract<55:48>(v16171)
  t747 = extract<47:40>(v16171)
  t748 = extract<39:32>(v16171)
  t749 = extract<31:24>(v16171)
  t750 = extract<23:16>(v16171)
  t751 = extract<15:8>(v16171)
  t752 = extract<63:56>(v16203)
  t753 = extract<55:48>(v16203)
  t754 = extract<47:40>(v16203)
  t755 = extract<39:32>(v16203)
  t756 = extract<31:24>(v16203)
  t757 = extract<23:16>(v16203)
  t758 = extract<15:8>(v16203)
  t759 = extract<63:56>(v16193)
  t760 = extract<55:48>(v16193)
  t761 = extract<47:40>(v16193)
  t762 = extract<39:32>(v16193)
  t763 = extract<31:24>(v16193)
  t764 = extract<23:16>(v16193)
  t765 = extract<15:8>(v16193)
  t766 = extract<63:56>(v16201)
  t767 = extract<55:48>(v16201)
  t768 = extract<47:40>(v16201)
  t769 = extract<39:32>(v16201)
  t770 = extract<31:24>(v16201)
  t771 = extract<23:16>(v16201)
  t772 = extract<15:8>(v16201)
  t773 = extract<31:0>(v16181)
  t774 = extract<7:0>(v16207)
  t775 = (extract<31:0>(v16402) * 0x3ac6)
  t776 = (v16433 ^ 0x5c32)
  t777 = (extract<31:0>(v16402) * 0x3d85)
  t778 = (v16446 ^ 0x970f)
  t779 = extract<63:56>(v16468)
  t780 = extract<55:48>(v16468)
  t781 = extract<47:40>(v16468)
  t782 = extract<39:32>(v16468)
  t783 = extract<31:24>(v16468)
  t784 = extract<23:16>(v16468)
  t785 = extract<15:8>(v16468)
  t786 = extract<15:8>(v16438)
  t787 = extract<15:0>(v16438)
  t788 = extract<63:56>(v16461)
  t789 = extract<55:48>(v16461)
  t790 = extract<47:40>(v16461)
  t791 = extract<39:32>(v16461)
  t792 = extract<31:24>(v16461)
  t793 = extract<23:16>(v16461)
  t794 = extract<15:8>(v16461)
  t795 = extract<7:0>(v16461)
  t796 = (0x2 * extract<7:0>(v16461))
  t797 = (0x3 * extract<7:0>(v16461))
  t798 = (0x4 * extract<7:0>(v16461))
  t799 = (0x5 * extract<7:0>(v16461))
  t800 = (0x6 * extract<7:0>(v16461))
  t801 = (0x7 * extract<7:0>(v16461))
  t802 = (0x8 * extract<7:0>(v16461))
  t803 = (0x9 * extract<7:0>(v16461))
  t804 = (0xa * extract<7:0>(v16461))
  t805 = (0xb * extract<7:0>(v16461))
  t806 = (0xc * extract<7:0>(v16461))
  t807 = (0xd * extract<7:0>(v16461))
  t808 = (0xe * extract<7:0>(v16461))
  t809 = (0xf * extract<7:0>(v16461))
  t810 = (0x10 * extract<7:0>(v16461))
  t811 = (0x11 * extract<7:0>(v16461))
  t812 = (0x12 * extract<7:0>(v16461))
  t813 = (0x13 * extract<7:0>(v16461))
  t814 = (0x14 * extract<7:0>(v16461))
  t815 = (0x15 * extract<7:0>(v16461))
  t816 = (0x16 * extract<7:0>(v16461))
  t817 = (0x17 * extract<7:0>(v16461))
  t818 = (0x18 * extract<7:0>(v16461))
  t819 = (0x19 * extract<7:0>(v16461))
  t820 = (0x1a * extract<7:0>(v16461))
  t821 = (0x1b * extract<7:0>(v16461))
  t822 = (0x1c * extract<7:0>(v16461))
  t823 = (0x1d * extract<7:0>(v16461))
  t824 = (0x1e * extract<7:0>(v16461))
  t825 = (0x1f * extract<7:0>(v16461))
  t826 = (0x20 * extract<7:0>(v16461))
  t827 = (0x21 * extract<7:0>(v16461))
  t828 = (0x22 * extract<7:0>(v16461))
  t829 = (0x23 * extract<7:0>(v16461))
  t830 = (0x24 * extract<7:0>(v16461))
  t831 = (0x25 * extract<7:0>(v16461))
  t832 = (0x26 * extract<7:0>(v16461))
  t833 = (0x27 * extract<7:0>(v16461))
  t834 = (0x28 * extract<7:0>(v16461))
  t835 = (0x29 * extract<7:0>(v16461))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1400ff9b2: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1412b377b: mov rbp, rsp
    rbp = v2770;

    // 0x1412b3785: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x1412b3790: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x1412b379c: mov rsi, qword ptr [r12 + 0xf0]
    rsi = v2406;

    // 0x1412b37ae: mov rcx, rsi
    rcx = v2818;

    // 0x1412b37bb: mov rax, rsi
    rax = v2818;

    // 0x1412b37be: mov r8, rsi
    r8 = v2818;

    // 0x1412b37cf: or rax, rdx
    rax = v2833;

    // 0x1412b37d9: mov rdx, rcx
    rdx = v2881;

    // 0x1412b37dc: mov rbx, rcx
    rbx = v2881;

    // 0x1412b37e9: mov rdi, r8
    rdi = v2842;

    // 0x1412b37ec: xor rdi, rsi
    rdi = v2887;

    // 0x1412b37f3: mov rcx, rdi
    rcx = v2898;

    // 0x1412b37fa: mov r9, rdi
    r9 = v2898;

    // 0x1412b380e: mov r10, r9
    r10 = v2942;

    // 0x1412b381b: mov rdi, r8
    rdi = v2842;

    // 0x1412b381e: mov r9, r8
    r9 = v2842;

    // 0x1412b3821: xor rdi, rsi
    rdi = v2948;

    // 0x1412b3828: mov rcx, rdi
    rcx = v2961;

    // 0x1412b382f: mov r8, rdi
    r8 = v2961;

    // 0x1412b3843: mov r11, r10
    r11 = v2946;

    // 0x1412b385d: mov r8, r9
    r8 = v2952;

    // 0x1412b3860: mov r10, r9
    r10 = v2952;

    // 0x1412b386a: xor r8, rsi
    r8 = v3019;

    // 0x1412b3871: mov rcx, r8
    rcx = v3043;

    // 0x1412b3878: mov r9, r8
    r9 = v3043;

    // 0x1412b389f: or rcx, rdi
    rcx = v3012;

    // 0x1412b38b0: mov r8, r10
    r8 = v3023;

    // 0x1412b38b3: xor r8, rdi
    r8 = v3126;

    // 0x1412b38ba: mov rcx, r8
    rcx = v3137;

    // 0x1412b38c1: mov r9, r8
    r9 = v3137;

    // 0x1412b38cb: mov r13, qword ptr [r12 + 0x198]
    r13 = v2731;

    // 0x1412b38f7: imul rdx, r14
    rdx = v2927;

    // 0x1412b390e: mov rdi, rsi
    rdi = v3228;

    // 0x1412b392a: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x1412b393a: mov rax, qword ptr [r12 + 0x50]
    rax = v2054;

    // 0x1412b393f: mov rdx, qword ptr [r12 + 0x88]
    rdx = v2058;

    // 0x1412b394b: mov rdx, qword ptr [r12 + 0xa8]
    rdx = v2315;

    // 0x1412b3957: mov rdx, qword ptr [r12 + 0xc0]
    rdx = v2390;

    // 0x1412b395f: mov rdi, qword ptr [r12 + 0xe8]
    rdi = v2051;

    // 0x1412b396e: mov rdi, qword ptr [r12 + 0x100]
    rdi = v2055;

    // 0x1412b397a: mov r15, qword ptr [r12 + 0x120]
    r15 = v2057;

    // 0x1412b3991: mov rdi, qword ptr [r12 + 0x158]
    rdi = v2059;

    // 0x1412b39a0: mov rdi, qword ptr [r12 + 0x170]
    rdi = v2049;

    // 0x1412b39b8: mov r12, rcx
    r12 = v3390;

    // 0x1412b39cc: mov r9, rsi
    r9 = v3412;

    // 0x1412b39cf: xor r9, rdi
    r9 = v3419;

    // 0x1412b39d6: mov rcx, r9
    rcx = v3430;

    // 0x1412b39dd: mov r8, r9
    r8 = v3430;

    // 0x1412b39f8: mov r9, rsi
    r9 = v3412;

    // 0x1412b39fb: xor r9, rdi
    r9 = v3470;

    // 0x1412b3a02: mov rcx, r9
    rcx = v3481;

    // 0x1412b3a09: mov r11, r9
    r11 = v3481;

    // 0x1412b3a1a: mov r9, rbx
    r9 = v2885;

    // 0x1412b3a1d: sub r9, rax
    r9 = t1;

    // 0x1412b3a41: mov r11, rsi
    r11 = v3412;

    // 0x1412b3a44: xor r11, rdi
    r11 = v3557;

    // 0x1412b3a4b: mov rcx, r11
    rcx = v3568;

    // 0x1412b3a52: mov rbx, r11
    rbx = v3568;

    // 0x1412b3a67: or r10, r14
    r10 = v3555;

    // 0x1412b3a8a: xor rsi, r11
    rsi = v3652;

    // 0x1412b3a91: mov rcx, rsi
    rcx = v3661;

    // 0x1412b3a98: mov rbx, rsi
    rbx = v3661;

    // 0x1412b3abf: or rsi, rdi
    rsi = v3725;

    // 0x1412b3ac2: or rsi, r10
    rsi = v3727;

    // 0x1412b3ac5: imul rsi, r9
    rsi = v3523;

    // 0x1412b3acd: sub rcx, rax
    rcx = t2;

    // 0x1412b3ad0: add rax, rsi
    rax = t3;

    // 0x1412b3ad3: sub rcx, rsi
    rcx = t4;

    // 0x1412b3afe: mov rdi, rsi
    rdi = v3806;

    // 0x1412b3b01: xor rdi, rax
    rdi = v3813;

    // 0x1412b3b08: mov rcx, rdi
    rcx = v3824;

    // 0x1412b3b0f: mov r11, rdi
    r11 = v3824;

    // 0x1412b3b2a: mov rdi, rsi
    rdi = v3806;

    // 0x1412b3b2d: xor rdi, rax
    rdi = v3864;

    // 0x1412b3b34: mov rcx, rdi
    rcx = v3875;

    // 0x1412b3b3b: mov r9, rdi
    r9 = v3875;

    // 0x1412b3b63: mov r12, rcx
    r12 = v3926;

    // 0x1412b3b98: mov r11, rsi
    r11 = v3806;

    // 0x1412b3b9b: xor r11, rdi
    r11 = v3983;

    // 0x1412b3ba2: mov rcx, r11
    rcx = v3994;

    // 0x1412b3ba9: mov rbx, r11
    rbx = v3994;

    // 0x1412b3bba: or r10, r14
    r10 = v3981;

    // 0x1412b3bdd: xor rsi, r11
    rsi = v4067;

    // 0x1412b3be4: mov rcx, rsi
    rcx = v4076;

    // 0x1412b3beb: mov rbx, rsi
    rbx = v4076;

    // 0x1412b3c12: or rsi, rdi
    rsi = v4140;

    // 0x1412b3c15: or rsi, r10
    rsi = v4142;

    // 0x1412b3c1c: imul rsi, rcx
    rsi = v4156;

    // 0x1412b3c3a: mov rbx, qword ptr [rbp - 0x10]
    rbx = v3228;

    // 0x1412b3c42: add rax, r8
    rax = v4207;

    // 0x1412b3c59: sub r15, rdi
    r15 = t5;

    // 0x1412b3c72: add r15, r9
    r15 = v4244;

    // 0x1412b3c75: mov rax, rbx
    rax = v4215;

    // 0x1412b3c7c: mov rdx, qword ptr [rbp - 0x28]
    rdx = v3293;

    // 0x1412b3ca2: add rax, r15
    rax = t6;

    // 0x1412b3d09: add rdx, r15
    rdx = t7;

    // 0x1412b3d0c: add rsi, r15
    rsi = t8;

    // 0x1412b3d0f: add r12, r15
    r12 = t9;

    // 0x1412b3d1f: mov rcx, qword ptr [rbp - 8]
    rcx = v3334;

    // 0x1412b3d2a: sub rcx, r14
    rcx = t10;

    // 0x1412b3d2d: add rcx, rax
    rcx = t11;

    // 0x1412b3d3a: add rax, rcx
    rax = t12;

    // 0x1412b3d4b: mov r10, r9
    r10 = v4256;

    // 0x1412b3d4e: xor r10, rdi
    r10 = v4484;

    // 0x1412b3d55: mov rcx, r10
    rcx = v4495;

    // 0x1412b3d5c: mov r8, r10
    r8 = v4495;

    // 0x1412b3d70: mov rax, r9
    rax = v4256;

    // 0x1412b3d73: xor rax, r11
    rax = v4524;

    // 0x1412b3d7a: mov rcx, rax
    rcx = v4535;

    // 0x1412b3d81: mov r15, rax
    r15 = v4535;

    // 0x1412b3db7: mov rbx, r13
    rbx = v3166;

    // 0x1412b3dc8: mov rsi, r14
    rsi = v4445;

    // 0x1412b3dd5: mov r14, r15
    r14 = v4582;

    // 0x1412b3e0b: mov rax, r9
    rax = v4256;

    // 0x1412b3e0e: xor rax, r8
    rax = v4704;

    // 0x1412b3e15: mov rcx, rax
    rcx = v4726;

    // 0x1412b3e1c: mov r15, rax
    r15 = v4726;

    // 0x1412b3e58: xor r9, rax
    r9 = v4817;

    // 0x1412b3e5f: mov rcx, r9
    rcx = v4826;

    // 0x1412b3e66: mov r8, r9
    r8 = v4826;

    // 0x1412b3ea2: add r9, rsi
    r9 = v4649;

    // 0x1412b3ead: add rax, qword ptr [rbp - 0x88]
    rax = v4231;

    // 0x1412b3eb4: mov rcx, rax
    rcx = v4930;

    // 0x1412b3ed3: mov rax, qword ptr [rbp - 8]
    rax = v3334;

    // 0x1412b3ed7: add rax, rdx
    rax = t13;

    // 0x1412b3ee5: sub r8, rax
    r8 = t14;

    // 0x1412b3ee8: mov rax, qword ptr [rbp - 0x40]
    rax = v3390;

    // 0x1412b3ef5: or rdx, rcx
    rdx = v4938;

    // 0x1412b3f02: mov r14, rdx
    r14 = v5031;

    // 0x1412b3f05: xor r14, rsi
    r14 = v5038;

    // 0x1412b3f0c: mov rcx, r14
    rcx = v5049;

    // 0x1412b3f13: mov rax, r14
    rax = v5049;

    // 0x1412b3f27: add rbx, r8
    rbx = t15;

    // 0x1412b3f3b: mov r14, rdx
    r14 = v5031;

    // 0x1412b3f3e: xor r14, rsi
    r14 = v5099;

    // 0x1412b3f45: mov rcx, r14
    rcx = v5110;

    // 0x1412b3f4c: mov r8, r14
    r8 = v5110;

    // 0x1412b3f91: mov rsi, rdx
    rsi = v5031;

    // 0x1412b3f9b: xor rsi, rdi
    rsi = v5201;

    // 0x1412b3fa2: mov rcx, rsi
    rcx = v5223;

    // 0x1412b3fa9: mov r14, rsi
    r14 = v5223;

    // 0x1412b3fb3: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v2805;

    // 0x1412b3fbe: mov r13, qword ptr [rbp - 0x28]
    r13 = v4607;

    // 0x1412b3fcb: mov r12, rax
    r12 = v5254;

    // 0x1412b3ffb: mov rdi, rsi
    rdi = v5344;

    // 0x1412b400f: xor rdx, rax
    rdx = v5359;

    // 0x1412b4016: mov rcx, rdx
    rcx = v5368;

    // 0x1412b401d: mov r11, rdx
    r11 = v5368;

    // 0x1412b4055: mov rcx, rdi
    rcx = v5346;

    // 0x1412b405b: mov rax, qword ptr [rbp - 0x48]
    rax = v3200;

    // 0x1412b4062: or rax, rcx
    rax = v5461;

    // 0x1412b4065: imul rax, rbx
    rax = v5080;

    // 0x1412b4077: mov rcx, qword ptr [rbp - 0x80]
    rcx = v3926;

    // 0x1412b40a0: mov r13, rdx
    r13 = v5531;

    // 0x1412b40b4: mov r9, rcx
    r9 = v5529;

    // 0x1412b40b7: mov r15, rcx
    r15 = v5529;

    // 0x1412b40c1: mov rcx, r9
    rcx = v5559;

    // 0x1412b40c8: mov rdx, r9
    rdx = v5559;

    // 0x1412b40df: mov rbx, r15
    rbx = v5550;

    // 0x1412b40e9: mov rcx, rbx
    rcx = v5606;

    // 0x1412b40f0: mov rdi, rbx
    rdi = v5606;

    // 0x1412b4108: mov r8, rdi
    r8 = v5646;

    // 0x1412b4132: mov r9, r15
    r9 = v5550;

    // 0x1412b413c: mov rcx, r9
    rcx = v5707;

    // 0x1412b4143: mov r10, r9
    r10 = v5707;

    // 0x1412b4170: mov rbx, rdx
    rbx = v5782;

    // 0x1412b4181: mov r9, r15
    r9 = v5550;

    // 0x1412b418b: mov rcx, r9
    rcx = v5808;

    // 0x1412b4192: mov r10, r9
    r10 = v5808;

    // 0x1412b41c4: mov r9, qword ptr [rbp - 0x118]
    r9 = v3319;

    // 0x1412b41cf: sub rdx, qword ptr [rbp - 8]
    rdx = t16;

    // 0x1412b41d3: sub rdx, qword ptr [rbp - 0x60]
    rdx = t17;

    // 0x1412b41de: mov r15, r13
    r15 = v5533;

    // 0x1412b41e1: or r15, r14
    r15 = v5919;

    // 0x1412b41e4: mov rcx, r15
    rcx = v5921;

    // 0x1412b41e7: imul rcx, rsi
    rcx = v5500;

    // 0x1412b41f8: sub rdx, rax
    rdx = t18;

    // 0x1412b41fb: add r10, rdx
    r10 = t19;

    // 0x1412b41fe: add rax, qword ptr [rbp - 0x18]
    rax = t20;

    // 0x1412b4207: add rax, r10
    rax = v5960;

    // 0x1412b4222: mov r10, rax
    r10 = v5982;

    // 0x1412b4225: mov rdi, rax
    rdi = v5982;

    // 0x1412b4228: xor r10, rdx
    r10 = v5984;

    // 0x1412b422f: mov rcx, r10
    rcx = v5997;

    // 0x1412b4236: mov rax, r10
    rax = v5997;

    // 0x1412b424d: mov rbx, rdi
    rbx = v5988;

    // 0x1412b4250: mov r8, rdi
    r8 = v5988;

    // 0x1412b4253: xor rbx, r10
    rbx = v6033;

    // 0x1412b425a: mov rcx, rbx
    rcx = v6046;

    // 0x1412b4261: mov rdi, rbx
    rdi = v6046;

    // 0x1412b42a2: mov r10, r8
    r10 = v6037;

    // 0x1412b42a9: xor r10, rax
    r10 = v6135;

    // 0x1412b42b0: mov rcx, r10
    rcx = v6157;

    // 0x1412b42b7: mov r12, r10
    r12 = v6157;

    // 0x1412b42f6: mov r12, r8
    r12 = v6037;

    // 0x1412b42f9: xor r12, r10
    r12 = v6245;

    // 0x1412b4300: mov rcx, r12
    rcx = v6256;

    // 0x1412b4307: mov r13, r12
    r13 = v6256;

    // 0x1412b4346: or r10, r15
    r10 = v5921;

    // 0x1412b4359: imul rsi, r10
    rsi = v5500;

    // 0x1412b436a: mov rax, qword ptr [rbp - 0x30]
    rax = v4628;

    // 0x1412b4378: mov r8, qword ptr [rbp - 0x20]
    r8 = v3306;

    // 0x1412b437f: mov rsi, rdi
    rsi = v6396;

    // 0x1412b43a9: imul r12, r10
    r12 = v6416;

    // 0x1412b43b0: mov r12, qword ptr [rbp - 0x78]
    r12 = v4289;

    // 0x1412b43c4: imul r11, r10
    r11 = v6476;

    // 0x1412b43c8: mov rdi, r8
    rdi = v6426;

    // 0x1412b43de: mov r13, rdi
    r13 = v6508;

    // 0x1412b440f: mov r8, rax
    r8 = v6383;

    // 0x1412b4412: mov rdi, qword ptr [rbp - 0x80]
    rdi = v3926;

    // 0x1412b4426: mov rax, qword ptr [rbp - 0xb8]
    rax = v5531;

    // 0x1412b4437: or rcx, r14
    rcx = v6599;

    // 0x1412b443a: imul rcx, r12
    rcx = v6568;

    // 0x1412b445b: mov r9, qword ptr [rbp - 0xc8]
    r9 = v5031;

    // 0x1412b4462: xor r9, rdx
    r9 = v6638;

    // 0x1412b4469: mov rcx, r9
    rcx = v6649;

    // 0x1412b4470: mov rdi, r9
    rdi = v6649;

    // 0x1412b448c: mov rcx, qword ptr [rbp - 0x10]
    rcx = v3228;

    // 0x1412b44bc: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v5417;

    // 0x1412b44cd: mov r13, qword ptr [rbp - 0x28]
    r13 = v5331;

    // 0x1412b44d8: mov rcx, qword ptr [rbp - 0x18]
    rcx = v6037;

    // 0x1412b44e0: add rcx, qword ptr [rbp - 0xe0]
    rcx = v4930;

    // 0x1412b44e7: mov rdx, qword ptr [rbp - 0x40]
    rdx = v3390;

    // 0x1412b44ef: or rdx, rcx
    rdx = v6810;

    // 0x1412b44f2: mov rcx, rdx
    rcx = v6827;

    // 0x1412b450c: mov rdi, rdx
    rdi = v6838;

    // 0x1412b450f: xor rdi, r9
    rdi = v6845;

    // 0x1412b4516: mov rcx, rdi
    rcx = v6856;

    // 0x1412b451d: mov r8, rdi
    r8 = v6856;

    // 0x1412b4534: mov r14, rdx
    r14 = v6838;

    // 0x1412b4537: xor r14, r11
    r14 = v6892;

    // 0x1412b453e: mov rcx, r14
    rcx = v6903;

    // 0x1412b4545: mov rdi, r14
    rdi = v6903;

    // 0x1412b4567: mov r11, rdx
    r11 = v6838;

    // 0x1412b456a: xor r11, r9
    r11 = v6954;

    // 0x1412b4571: mov rcx, r11
    rcx = v6965;

    // 0x1412b4578: mov r14, r11
    r14 = v6965;

    // 0x1412b45c6: mov r11, rdx
    r11 = v6838;

    // 0x1412b45c9: xor r11, r9
    r11 = v7056;

    // 0x1412b45d0: mov rcx, r11
    rcx = v7067;

    // 0x1412b45d7: mov r14, r11
    r14 = v7067;

    // 0x1412b45e1: mov rcx, qword ptr [rsi + r13]
    rcx = t21;

    // 0x1412b45ec: mov rcx, qword ptr [rbp - 0x20]
    rcx = v6734;

    // 0x1412b4611: mov r10, rsi
    r10 = v7157;

    // 0x1412b461e: xor rdx, rsi
    rdx = v7161;

    // 0x1412b4625: mov rcx, rdx
    rcx = v7170;

    // 0x1412b462c: mov r9, rdx
    r9 = v7170;

    // 0x1412b4639: mov r14, r10
    r14 = v7199;

    // 0x1412b4651: mov rcx, r9
    rcx = v7230;

    // 0x1412b4658: sub rcx, r12
    rcx = v7248;

    // 0x1412b4668: mov r15, rdx
    r15 = v7271;

    // 0x1412b4675: mov r11, qword ptr [rbp - 0x98]
    r11 = v3362;

    // 0x1412b467c: mov rdi, r11
    rdi = v7283;

    // 0x1412b467f: xor rdi, rsi
    rdi = t22;

    // 0x1412b4682: imul rdi, rsi
    rdi = t23;

    // 0x1412b4686: mov rcx, rdi
    rcx = v7294;

    // 0x1412b4689: shr rcx, 0x3c
    rcx = t24;

    // 0x1412b468d: mov rdx, rdi
    rdx = v7294;

    // 0x1412b4690: shr rdx, 0x20
    rdx = t25;

    // 0x1412b4694: shr rdx, cl
    rdx = t26;

    // 0x1412b46a1: mov r9, r11
    r9 = v7283;

    // 0x1412b46a4: xor r9, r8
    r9 = t27;

    // 0x1412b46a7: imul r9, r8
    r9 = t28;

    // 0x1412b46ab: mov rcx, r9
    rcx = v7334;

    // 0x1412b46ae: shr rcx, 0x3c
    rcx = t29;

    // 0x1412b46b2: mov r10, r9
    r10 = v7334;

    // 0x1412b46b5: shr r10, 0x20
    r10 = t30;

    // 0x1412b46b9: shr r10, cl
    r10 = t31;

    // 0x1412b46bc: xor rdx, rdi
    rdx = t32;

    // 0x1412b46bf: imul rdx, rsi
    rdx = t33;

    // 0x1412b46c3: xor r10, r9
    r10 = t34;

    // 0x1412b46c6: imul r10, r8
    r10 = t35;

    // 0x1412b46ca: xor r10, rdx
    r10 = t36;

    // 0x1412b46d7: xor rdi, r10
    rdi = t37;

    // 0x1412b46e4: mov r8, r11
    r8 = v7283;

    // 0x1412b46e7: xor r8, rsi
    r8 = t38;

    // 0x1412b46ea: imul r8, rsi
    r8 = t39;

    // 0x1412b46ee: mov rcx, r8
    rcx = v7412;

    // 0x1412b46f1: shr rcx, 0x3c
    rcx = t40;

    // 0x1412b46f5: mov r9, r8
    r9 = v7412;

    // 0x1412b46f8: shr r9, 0x20
    r9 = t41;

    // 0x1412b46fc: shr r9, cl
    r9 = t42;

    // 0x1412b46ff: xor r9, r8
    r9 = t43;

    // 0x1412b4702: imul r9, rsi
    r9 = t44;

    // 0x1412b4706: xor r9, rdx
    r9 = t45;

    // 0x1412b4713: xor rsi, r9
    rsi = t46;

    // 0x1412b4716: or rsi, rdi
    rsi = t47;

    // 0x1412b4723: mov r9, r11
    r9 = v7283;

    // 0x1412b4726: xor r9, rdi
    r9 = t48;

    // 0x1412b4729: imul r9, rdi
    r9 = t49;

    // 0x1412b472d: mov rcx, r9
    rcx = v7486;

    // 0x1412b4730: shr rcx, 0x3c
    rcx = t50;

    // 0x1412b4734: mov r8, r9
    r8 = v7486;

    // 0x1412b4737: shr r8, 0x20
    r8 = t51;

    // 0x1412b473b: shr r8, cl
    r8 = t52;

    // 0x1412b473e: xor r8, r9
    r8 = t53;

    // 0x1412b4741: imul r8, rdi
    r8 = t54;

    // 0x1412b4745: xor r8, rdx
    r8 = t55;

    // 0x1412b4752: xor rcx, r8
    rcx = t56;

    // 0x1412b4760: or rcx, rsi
    rcx = t57;

    // 0x1412b476c: setne al
    rax = t58;

    // 0x1412b476f: and eax, dword ptr [rbp - 0x48]
    rax = t59;

    // 0x1412b4772: mov rsi, rax
    rsi = v7571;

    // 0x1412b4783: mov rdx, qword ptr [rbp - 0x90]
    rdx = v2952;

    // 0x1412b478a: xor rdx, rax
    rdx = v7591;

    // 0x1412b4791: mov rcx, rdx
    rcx = v7602;

    // 0x1412b4798: mov r13, rdx
    r13 = v7602;

    // 0x1412b47b5: mov r15, r13
    r15 = v7642;

    // 0x1412b47b8: sub r15, rdi
    r15 = v7662;

    // 0x1412b47dd: sub rdx, rdi
    rdx = v7697;

    // 0x1412b47e0: sub rdx, r15
    rdx = v7699;

    // 0x1412b47ed: mov rsi, qword ptr [rbp - 0x120]
    rsi = v4256;

    // 0x1412b47f4: xor rsi, rax
    rsi = v7715;

    // 0x1412b47fb: mov rcx, rsi
    rcx = v7726;

    // 0x1412b4802: mov r10, rsi
    r10 = v7726;

    // 0x1412b4817: mov rbx, qword ptr [rbp - 0x30]
    rbx = v4628;

    // 0x1412b481d: mov rsi, qword ptr [rbp - 0x10]
    rsi = v3228;

    // 0x1412b482f: mov rax, r10
    rax = v7766;

    // 0x1412b4832: mov r13, r10
    r13 = v7766;

    // 0x1412b483c: sub rax, rdi
    rax = v7812;

    // 0x1412b483f: sub rax, r15
    rax = v7827;

    // 0x1412b4842: sub rax, rdx
    rax = v7835;

    // 0x1412b485c: mov rdx, r9
    rdx = v7564;

    // 0x1412b4866: mov rcx, r9
    rcx = v7872;

    // 0x1412b486d: mov rax, r9
    rax = v7872;

    // 0x1412b4884: mov r11, rdx
    r11 = v7863;

    // 0x1412b488e: mov rcx, r11
    rcx = v7919;

    // 0x1412b4895: mov r9, r11
    r9 = v7919;

    // 0x1412b48b7: mov r10, rdx
    r10 = v7863;

    // 0x1412b48c8: mov rcx, r10
    rcx = v7992;

    // 0x1412b48cf: mov r11, r10
    r11 = v7992;

    // 0x1412b490a: mov r10, rdx
    r10 = v7863;

    // 0x1412b4914: mov rcx, r10
    rcx = v8075;

    // 0x1412b491b: mov r11, r10
    r11 = v8075;

    // 0x1412b4944: mov rdi, rsi
    rdi = v7777;

    // 0x1412b4970: mov rax, rdi
    rax = v8135;

    // 0x1412b4977: mov rcx, rax
    rcx = v8206;

    // 0x1412b49a0: mov rax, qword ptr [rbp - 0x18]
    rax = v6037;

    // 0x1412b49c0: xor rax, r8
    rax = v8272;

    // 0x1412b49c7: mov rcx, rax
    rcx = v8281;

    // 0x1412b49ce: mov r12, rax
    r12 = v8281;

    // 0x1412b49ed: mov rax, rbx
    rax = v7773;

    // 0x1412b4a05: mov rcx, r12
    rcx = v8360;

    // 0x1412b4a08: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v7660;

    // 0x1412b4a0f: sub rcx, rsi
    rcx = v8368;

    // 0x1412b4a12: sub rcx, r15
    rcx = v8372;

    // 0x1412b4a15: mov rbx, qword ptr [rbp - 0x68]
    rbx = v7797;

    // 0x1412b4a19: sub rcx, rbx
    rcx = v8380;

    // 0x1412b4a1c: sub rcx, r14
    rcx = v8390;

    // 0x1412b4a2c: mov rdx, qword ptr [rbp - 0x50]
    rdx = v5782;

    // 0x1412b4a40: mov r8, qword ptr [rbp - 0xa0]
    r8 = v5550;

    // 0x1412b4a4e: mov rcx, r8
    rcx = v8436;

    // 0x1412b4a55: mov r13, r8
    r13 = v8436;

    // 0x1412b4a71: mov rdi, qword ptr [rbp - 0x98]
    rdi = v8148;

    // 0x1412b4a8e: mov rax, r13
    rax = v8518;

    // 0x1412b4a91: sub rax, rsi
    rax = v8526;

    // 0x1412b4a99: sub rax, r15
    rax = v8528;

    // 0x1412b4a9c: sub rax, rbx
    rax = v8540;

    // 0x1412b4a9f: mov r8, qword ptr [rbp - 0xb8]
    r8 = v8166;

    // 0x1412b4aa6: sub rax, r8
    rax = v8548;

    // 0x1412b4aa9: sub rax, r14
    rax = v8558;

    // 0x1412b4ab9: mov rax, qword ptr [rbp - 8]
    rax = v7030;

    // 0x1412b4abd: add rax, qword ptr [rbp - 0x138]
    rax = v2792;

    // 0x1412b4ac4: add rax, qword ptr [rbp - 0xc8]
    rax = v8586;

    // 0x1412b4acb: add rax, r15
    rax = v8594;

    // 0x1412b4ace: add rax, rbx
    rax = v8602;

    // 0x1412b4ad1: add rax, r8
    rax = v8610;

    // 0x1412b4ad4: add rax, r14
    rax = v8618;

    // 0x1412b4ae8: add rax, rcx
    rax = v8640;

    // 0x1412b4aef: mov rsi, qword ptr [rbp - 0x88]
    rsi = v5344;

    // 0x1412b4afd: mov r14, qword ptr [rbp - 0x40]
    r14 = v7571;

    // 0x1412b4b01: mov rcx, r14
    rcx = v8676;

    // 0x1412b4b04: or rcx, qword ptr [rbp - 0x38]
    rcx = v8678;

    // 0x1412b4b0f: mov rax, qword ptr [rbp - 0x110]
    rax = v5188;

    // 0x1412b4b16: or rax, rcx
    rax = t60;

    // 0x1412b4b19: or rsi, rax
    rsi = t61;

    // 0x1412b4b1c: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v2805;

    // 0x1412b4b23: sub rdx, r11
    rdx = t62;

    // 0x1412b4b30: add rdx, rax
    rdx = t63;

    // 0x1412b4b33: mov r8, qword ptr [rbp - 0x20]
    r8 = v7199;

    // 0x1412b4b37: or rsi, r8
    rsi = v8707;

    // 0x1412b4b41: mov rcx, rsi
    rcx = v8736;

    // 0x1412b4b44: imul rcx, rdx
    rcx = t64;

    // 0x1412b4b48: add r11, rcx
    r11 = t65;

    // 0x1412b4b4b: mov rsi, qword ptr [rbp - 0xd8]
    rsi = v7096;

    // 0x1412b4b52: sub rsi, r11
    rsi = t66;

    // 0x1412b4b55: add rsi, rax
    rsi = t67;

    // 0x1412b4b5c: sub rdx, rsi
    rdx = v8726;

    // 0x1412b4b5f: sub rdx, rcx
    rdx = t68;

    // 0x1412b4b69: add rsi, r11
    rsi = v8760;

    // 0x1412b4b76: add rax, rsi
    rax = t69;

    // 0x1412b4b7d: mov rdi, qword ptr [rbp - 0x90]
    rdi = v2952;

    // 0x1412b4b84: sub r10, rdi
    r10 = v8262;

    // 0x1412b4b87: mov r15, qword ptr [rbp - 0x28]
    r15 = v6783;

    // 0x1412b4b93: sub r9, rax
    r9 = v8268;

    // 0x1412b4b9a: add rax, r9
    rax = v8872;

    // 0x1412b4ba4: add r9, r10
    r9 = v8858;

    // 0x1412b4bb5: sub rax, r9
    rax = v8905;

    // 0x1412b4bbf: mov rcx, r9
    rcx = v8928;

    // 0x1412b4bca: mov rax, r9
    rax = v8928;

    // 0x1412b4bcd: mov r11, r9
    r11 = v8928;

    // 0x1412b4bd0: sub rax, rcx
    rax = v8953;

    // 0x1412b4bdd: mov r9, qword ptr [rbp - 0x120]
    r9 = v4256;

    // 0x1412b4be4: mov rsi, r9
    rsi = v8967;

    // 0x1412b4be7: xor rsi, rdx
    rsi = v8965;

    // 0x1412b4bee: mov rcx, rsi
    rcx = v8978;

    // 0x1412b4bf5: mov r8, rsi
    r8 = v8978;

    // 0x1412b4c09: add rcx, rax
    rcx = v9007;

    // 0x1412b4c21: mov rdx, r9
    rdx = v8967;

    // 0x1412b4c24: xor rdx, rax
    rdx = v9039;

    // 0x1412b4c2b: mov rcx, rdx
    rcx = v9050;

    // 0x1412b4c32: mov rsi, rdx
    rsi = v9050;

    // 0x1412b4c69: sub r11, rdi
    r11 = v8955;

    // 0x1412b4c6c: mov r9, r11
    r9 = v9123;

    // 0x1412b4c81: mov r8, r15
    r8 = v8856;

    // 0x1412b4c88: mov rax, qword ptr [rbp - 0xe0]
    rax = v7230;

    // 0x1412b4c8f: sub rax, r11
    rax = v9160;

    // 0x1412b4c9f: mov rdx, qword ptr [rbp - 0x20]
    rdx = v7199;

    // 0x1412b4cb6: mov rcx, qword ptr [rbp - 0x48]
    rcx = v7642;

    // 0x1412b4cba: sub rcx, rdi
    rcx = v9210;

    // 0x1412b4cce: mov r15, rcx
    r15 = v9230;

    // 0x1412b4cdf: sub rsi, rdi
    rsi = v9247;

    // 0x1412b4ce2: sub rsi, rcx
    rsi = v9249;

    // 0x1412b4ce5: mov rcx, qword ptr [rbp - 0x38]
    rcx = v7779;

    // 0x1412b4cf4: sub r12, rdi
    r12 = v8360;

    // 0x1412b4cf7: sub r12, r15
    r12 = v9282;

    // 0x1412b4cfa: sub r12, rsi
    r12 = v9290;

    // 0x1412b4d0a: mov r15, rax
    r15 = v9308;

    // 0x1412b4d0d: mov rsi, qword ptr [rbp - 0x30]
    rsi = v9009;

    // 0x1412b4d31: add rax, rdi
    rax = v9341;

    // 0x1412b4d3f: sub rdi, rax
    rdi = v9337;

    // 0x1412b4d4a: sub rdi, r14
    rdi = v9366;

    // 0x1412b4d57: add rax, rdi
    rax = v9397;

    // 0x1412b4d64: mov rdx, rax
    rdx = v9415;

    // 0x1412b4d6b: mov rax, qword ptr [rbp - 0x10]
    rax = v8909;

    // 0x1412b4d6f: add rax, r10
    rax = v9099;

    // 0x1412b4d72: mov r10, qword ptr [rbp - 0x18]
    r10 = v8938;

    // 0x1412b4d76: sub rax, r10
    rax = v9434;

    // 0x1412b4d79: sub rax, rsi
    rax = v9444;

    // 0x1412b4d89: mov r14, qword ptr [rbp - 0x98]
    r14 = v8148;

    // 0x1412b4d98: add rbx, r9
    rbx = v9119;

    // 0x1412b4d9b: sub rbx, r10
    rbx = v9487;

    // 0x1412b4d9e: sub rbx, rsi
    rbx = v9495;

    // 0x1412b4da1: sub rbx, rax
    rbx = v9503;

    // 0x1412b4da4: mov r10, qword ptr [rbp - 0x80]
    r10 = v8240;

    // 0x1412b4db7: sub rdi, rdx
    rdi = v9389;

    // 0x1412b4dc4: add rax, rdi
    rax = v9548;

    // 0x1412b4dd2: sub rdi, rax
    rdi = v9540;

    // 0x1412b4ddf: add r15, rdi
    r15 = v9581;

    // 0x1412b4de6: or r10, qword ptr [rbp - 0x50]
    r10 = v8500;

    // 0x1412b4dea: mov rax, qword ptr [rbp - 0xa8]
    rax = v8798;

    // 0x1412b4df5: mov rcx, qword ptr [rbp - 0x70]
    rcx = v8827;

    // 0x1412b4df9: add rcx, rax
    rcx = v9608;

    // 0x1412b4dfc: mov r12, qword ptr [rbp - 0x148]
    r12 = v2673;

    // 0x1412b4e03: mov rax, qword ptr [rbp - 8]
    rax = v8648;

    // 0x1412b4e10: mov r9, r8
    r9 = v9154;

    // 0x1412b4e13: mov rsi, r8
    rsi = v9154;

    // 0x1412b4e16: mov rax, qword ptr [rbp - 0x150]
    rax = v3274;

    // 0x1412b4e2f: add rdx, rax
    rdx = v9648;

    // 0x1412b4e3c: imul rcx, rax
    rcx = t70;

    // 0x1412b4e4e: or r10, r14
    r10 = v9470;

    // 0x1412b4e51: add rcx, rax
    rcx = v9670;

    // 0x1412b4e54: mov r8, qword ptr [rbp - 0x20]
    r8 = v7199;

    // 0x1412b4e5c: add rdx, rcx
    rdx = v9660;

    // 0x1412b4e5f: sub rax, rcx
    rax = v9676;

    // 0x1412b4e62: mov r14, qword ptr [rbp - 0x108]
    r14 = v8680;

    // 0x1412b4e69: or r14, r10
    r14 = v9717;

    // 0x1412b4e70: add rax, rdx
    rax = v9701;

    // 0x1412b4e78: mov rsi, qword ptr [rbp - 0x158]
    rsi = v3321;

    // 0x1412b4e91: add rcx, rsi
    rcx = v9749;

    // 0x1412b4e9e: imul rdx, rsi
    rdx = t71;

    // 0x1412b4eb0: add rdx, rsi
    rdx = v9771;

    // 0x1412b4eb7: add rcx, rdx
    rcx = v9761;

    // 0x1412b4eba: sub rsi, rdx
    rsi = v9777;

    // 0x1412b4ec1: add rsi, rcx
    rsi = v9793;

    // 0x1412b4ed6: mov r8, qword ptr [rbp - 0xa0]
    r8 = v5550;

    // 0x1412b4edd: mov rdx, r8
    rdx = v9834;

    // 0x1412b4ee7: mov rcx, rdx
    rcx = v9845;

    // 0x1412b4eee: mov rsi, rdx
    rsi = v9845;

    // 0x1412b4ef5: shr rsi, cl
    rsi = v9860;

    // 0x1412b4f07: mov rsi, r8
    rsi = v9834;

    // 0x1412b4f11: mov rcx, rsi
    rcx = v9896;

    // 0x1412b4f14: mov r8, rsi
    r8 = v9896;

    // 0x1412b4f2b: mov rax, qword ptr [rbp - 0x120]
    rax = v4256;

    // 0x1412b4f3c: add rax, rcx
    rax = v9945;

    // 0x1412b4f4f: mov rcx, rax
    rcx = v9978;

    // 0x1412b4f66: add rcx, qword ptr [rbp - 0x68]
    rcx = v9998;

    // 0x1412b4f6a: mov rax, qword ptr [rbp - 0x110]
    rax = v8876;

    // 0x1412b4f71: mov rdx, qword ptr [rbp - 0x18]
    rdx = v8938;

    // 0x1412b4f75: add rax, rdx
    rax = v10012;

    // 0x1412b4f78: sub rcx, rdx
    rcx = v10002;

    // 0x1412b4f7b: mov rdx, qword ptr [rbp - 0x30]
    rdx = v9320;

    // 0x1412b4f7f: add rax, rdx
    rax = v10030;

    // 0x1412b4f82: sub rcx, rdx
    rcx = v10022;

    // 0x1412b4f85: mov rdx, qword ptr [rbp - 0x10]
    rdx = v9472;

    // 0x1412b4f89: add rax, rdx
    rax = v10048;

    // 0x1412b4f8c: sub rcx, rdx
    rcx = v10040;

    // 0x1412b4f8f: add rax, rbx
    rax = v9521;

    // 0x1412b4f92: sub rcx, rbx
    rcx = v10058;

    // 0x1412b4f95: mov r9, qword ptr [rbp - 0x50]
    r9 = v8500;

    // 0x1412b4f9d: add rcx, rax
    rcx = v10066;

    // 0x1412b4fa8: or r10, qword ptr [rbp - 0x88]
    r10 = v8736;

    // 0x1412b4fb9: imul rax, r10
    rax = t72;

    // 0x1412b4fc7: add rcx, rax
    rcx = t73;

    // 0x1412b4fe4: mov rax, qword ptr [rbp - 0x28]
    rax = v6783;

    // 0x1412b4fec: mov r8, qword ptr [rbp - 0x168]
    r8 = v3375;

    // 0x1412b5005: add rdx, r8
    rdx = v10153;

    // 0x1412b5012: imul rsi, r8
    rsi = t74;

    // 0x1412b5024: add rsi, r8
    rsi = v10175;

    // 0x1412b502c: add rdx, rsi
    rdx = v10165;

    // 0x1412b502f: sub r8, rsi
    r8 = v10181;

    // 0x1412b5036: add r8, rdx
    r8 = v10197;

    // 0x1412b5041: sub r13, qword ptr [rbp - 0x78]
    r13 = v8518;

    // 0x1412b5045: mov rdx, qword ptr [rbp - 0x48]
    rdx = v9230;

    // 0x1412b5049: sub r13, rdx
    r13 = v10236;

    // 0x1412b504c: mov rsi, qword ptr [rbp - 0x100]
    rsi = v9267;

    // 0x1412b5053: sub r13, rsi
    r13 = v10246;

    // 0x1412b5056: mov r8, qword ptr [rbp - 0xe8]
    r8 = v9525;

    // 0x1412b505d: sub r13, r8
    r13 = v10256;

    // 0x1412b506d: add r11, qword ptr [rbp - 0x138]
    r11 = v2792;

    // 0x1412b5074: add r11, qword ptr [rbp - 0x90]
    r11 = v10284;

    // 0x1412b507b: add r11, rdx
    r11 = v10292;

    // 0x1412b507e: add r11, rsi
    r11 = v10300;

    // 0x1412b5081: add r11, r8
    r11 = v10308;

    // 0x1412b5095: add rdx, rax
    rdx = v10326;

    // 0x1412b50a0: sub rdi, r15
    rdi = v9573;

    // 0x1412b50ad: add rax, rdi
    rax = v10365;

    // 0x1412b50b4: add rcx, qword ptr [rbp - 0x118]
    rcx = v3319;

    // 0x1412b50bb: add rcx, qword ptr [rbp - 0xf8]
    rcx = v10379;

    // 0x1412b50c2: add rcx, qword ptr [rbp - 0x40]
    rcx = v10387;

    // 0x1412b50c6: add rcx, qword ptr [rbp - 0x38]
    rcx = v10395;

    // 0x1412b50ca: add rcx, qword ptr [rbp - 0xf0]
    rcx = v10403;

    // 0x1412b50d1: add rcx, r15
    rcx = v10411;

    // 0x1412b50d4: add rcx, rax
    rcx = v10419;

    // 0x1412b50ef: pop rbp
    rbp = v2057;

    // 0x1401c2ae2: mov rbp, rsp
    rbp = v10466;

    // 0x1401c2aec: mov rax, qword ptr [r12 + 0x100]
    rax = v2055;

    // 0x1401c2afb: mov r13, qword ptr [r12 + 0x198]
    r13 = v10338;

    // 0x1401c2b10: add rcx, rax
    rcx = t75;

    // 0x1401c2b1a: sub rax, rcx
    rax = t76;

    // 0x1401c2b27: add rsi, rax
    rsi = t77;

    // 0x1401c2b55: mov rdi, rax
    rdi = v10587;

    // 0x1401c2b5c: mov r8, qword ptr [r12 + 0xf0]
    r8 = v10088;

    // 0x1401c2b90: or rax, rdi
    rax = v10589;

    // 0x1401c2b97: imul rsi, rax
    rsi = v10532;

    // 0x1401c2b9b: add rsi, rcx
    rsi = t78;

    // 0x1401c2bc2: mov rax, r8
    rax = v10602;

    // 0x1401c2bc5: mov r9, r8
    r9 = v10602;

    // 0x1401c2bc8: xor r9, rdi
    r9 = v10735;

    // 0x1401c2bcf: mov rcx, r9
    rcx = v10748;

    // 0x1401c2bd6: mov r8, r9
    r8 = v10748;

    // 0x1401c2bed: mov r10, rax
    r10 = v10737;

    // 0x1401c2bf0: mov rdx, rax
    rdx = v10737;

    // 0x1401c2bf3: xor r10, r9
    r10 = v10784;

    // 0x1401c2bfa: mov rcx, r10
    rcx = v10797;

    // 0x1401c2c01: mov rax, r10
    rax = v10797;

    // 0x1401c2c3e: mov r9, rdx
    r9 = v10788;

    // 0x1401c2c45: xor r9, r8
    r9 = v10888;

    // 0x1401c2c4c: mov rcx, r9
    rcx = v10910;

    // 0x1401c2c53: mov r10, r9
    r10 = v10910;

    // 0x1401c2c8d: mov r10, rdx
    r10 = v10788;

    // 0x1401c2c90: xor r10, r9
    r10 = v10997;

    // 0x1401c2c97: mov rcx, r10
    rcx = v11008;

    // 0x1401c2c9e: mov r11, r10
    r11 = v11008;

    // 0x1401c2cca: mov rax, qword ptr [r12 + 0x88]
    rax = v2058;

    // 0x1401c2cdc: mov r11, rax
    r11 = v11084;

    // 0x1401c2cdf: mov rdx, rax
    rdx = v11084;

    // 0x1401c2ce2: xor r11, r10
    r11 = t79;

    // 0x1401c2ce5: imul r11, r10
    r11 = t80;

    // 0x1401c2ce9: mov rcx, r11
    rcx = v11099;

    // 0x1401c2cec: shr rcx, 0x3c
    rcx = t81;

    // 0x1401c2cf0: mov rax, r11
    rax = v11099;

    // 0x1401c2cf3: shr rax, 0x20
    rax = t82;

    // 0x1401c2cf7: shr rax, cl
    rax = t83;

    // 0x1401c2d04: mov r14, rdx
    r14 = v11090;

    // 0x1401c2d07: xor r14, rbx
    r14 = t84;

    // 0x1401c2d0a: imul r14, rbx
    r14 = t85;

    // 0x1401c2d0e: mov rcx, r14
    rcx = v11139;

    // 0x1401c2d11: shr rcx, 0x3c
    rcx = t86;

    // 0x1401c2d15: mov r15, r14
    r15 = v11139;

    // 0x1401c2d18: shr r15, 0x20
    r15 = t87;

    // 0x1401c2d1c: shr r15, cl
    r15 = t88;

    // 0x1401c2d1f: xor rax, r11
    rax = t89;

    // 0x1401c2d22: imul rax, r10
    rax = t90;

    // 0x1401c2d26: xor r15, r14
    r15 = t91;

    // 0x1401c2d29: imul r15, rbx
    r15 = t92;

    // 0x1401c2d2d: xor r15, rax
    r15 = t93;

    // 0x1401c2d3a: xor r10, r15
    r10 = t94;

    // 0x1401c2d4b: mov rbx, rdx
    rbx = v11090;

    // 0x1401c2d4e: xor rbx, r11
    rbx = t95;

    // 0x1401c2d51: imul rbx, r11
    rbx = t96;

    // 0x1401c2d55: mov rcx, rbx
    rcx = v11228;

    // 0x1401c2d58: shr rcx, 0x3c
    rcx = t97;

    // 0x1401c2d5c: mov r14, rbx
    r14 = v11228;

    // 0x1401c2d5f: shr r14, 0x20
    r14 = t98;

    // 0x1401c2d63: shr r14, cl
    r14 = t99;

    // 0x1401c2d66: xor r14, rbx
    r14 = t100;

    // 0x1401c2d69: imul r14, r11
    r14 = t101;

    // 0x1401c2d6d: xor r14, rax
    r14 = t102;

    // 0x1401c2d81: xor r11, r14
    r11 = t103;

    // 0x1401c2d8e: mov r14, rdx
    r14 = v11090;

    // 0x1401c2d91: xor r14, rbx
    r14 = t104;

    // 0x1401c2d94: imul r14, rbx
    r14 = t105;

    // 0x1401c2d98: mov rcx, r14
    rcx = v11306;

    // 0x1401c2d9b: shr rcx, 0x3c
    rcx = t106;

    // 0x1401c2d9f: mov r15, r14
    r15 = v11306;

    // 0x1401c2da2: shr r15, 0x20
    r15 = t107;

    // 0x1401c2da6: shr r15, cl
    r15 = t108;

    // 0x1401c2da9: or r11, r10
    r11 = t109;

    // 0x1401c2dac: xor r15, r14
    r15 = t110;

    // 0x1401c2daf: imul r15, rbx
    r15 = t111;

    // 0x1401c2db3: xor r15, rax
    r15 = t112;

    // 0x1401c2dc0: xor rcx, r15
    rcx = t113;

    // 0x1401c2dc3: mov rsi, qword ptr [rbp - 0x30]
    rsi = v10587;

    // 0x1401c2dce: or rcx, r11
    rcx = t114;

    // 0x1401c2dd1: sete dil
    rdi = t115;

    // 0x1401c2de4: mov r11, rax
    r11 = v11396;

    // 0x1401c2dee: mov rcx, r11
    rcx = v11409;

    // 0x1401c2df5: mov rdx, r11
    rdx = v11409;

    // 0x1401c2e10: mov r11, rax
    r11 = v11396;

    // 0x1401c2e1a: mov rcx, r11
    rcx = v11460;

    // 0x1401c2e21: mov r14, r11
    r14 = v11460;

    // 0x1401c2e4c: mov r15, rax
    r15 = v11396;

    // 0x1401c2e5d: mov rcx, r15
    rcx = v11538;

    // 0x1401c2e64: mov r11, r15
    r11 = v11538;

    // 0x1401c2e89: mov r15, rax
    r15 = v11396;

    // 0x1401c2e93: mov rcx, r15
    rcx = v11607;

    // 0x1401c2e9a: mov rax, r12
    rax = v9618;

    // 0x1401c2e9d: mov r12, r15
    r12 = v11607;

    // 0x1401c2ece: mov rdx, rdi
    rdx = v11394;

    // 0x1401c2ed1: and edx, esi
    rdx = t116;

    // 0x1401c2eda: mov rsi, qword ptr [rbp - 0x20]
    rsi = v10722;

    // 0x1401c2eee: or r9, qword ptr [rbp - 0x18]
    r9 = v11082;

    // 0x1401c2f0a: mov rdi, r14
    rdi = v11743;

    // 0x1401c2f0d: or rdi, rcx
    rdi = v11761;

    // 0x1401c2f17: or r8, qword ptr [rbp - 0x38]
    r8 = v11736;

    // 0x1401c2f28: or r8, rdx
    r8 = t117;

    // 0x1401c2f35: imul rcx, r8
    rcx = t118;

    // 0x1401c2f43: add rdi, rcx
    rdi = t119;

    // 0x1401c2f4d: imul rdi, qword ptr [rax + 0x158]
    rdi = t120;

    // 0x1401c2f5c: mov rcx, qword ptr [rax]
    rcx = v9620;

    // 0x1401c2f66: mov rcx, qword ptr [rax + 8]
    rcx = v9610;

    // 0x1401c2f6e: mov rcx, qword ptr [rax + 0x30]
    rcx = v9730;

    // 0x1401c2f79: mov r15, qword ptr [rax + 0xa8]
    r15 = v2315;

    // 0x1401c2f80: mov rcx, qword ptr [rax + 0xc0]
    rcx = v2390;

    // 0x1401c2f8e: mov rcx, qword ptr [rax + 0xe8]
    rcx = v9813;

    // 0x1401c2f9c: mov rcx, qword ptr [rax + 0xf8]
    rcx = v2053;

    // 0x1401c2faa: mov r11, qword ptr [rax + 0x120]
    r11 = v2057;

    // 0x1401c2fb1: mov rcx, qword ptr [rax + 0x128]
    rcx = v10130;

    // 0x1401c2fbf: mov rcx, qword ptr [rax + 0x150]
    rcx = v2403;

    // 0x1401c2fcd: mov rcx, qword ptr [rax + 0x170]
    rcx = v10217;

    // 0x1401c2fe5: mov rax, qword ptr [rbp - 0x68]
    rax = v10686;

    // 0x1401c3001: mov rcx, r12
    rcx = v12013;

    // 0x1401c3004: sub rcx, r11
    rcx = t121;

    // 0x1401c3007: mov rdi, rcx
    rdi = v12017;

    // 0x1401c300a: sub rdi, rsi
    rdi = t122;

    // 0x1401c3017: add r8, rdi
    r8 = t123;

    // 0x1401c301a: mov r10, qword ptr [rbp - 0x10]
    r10 = v10664;

    // 0x1401c301e: imul r8, r10
    r8 = v12037;

    // 0x1401c3022: add rsi, r11
    rsi = t124;

    // 0x1401c302c: add rsi, r8
    rsi = t125;

    // 0x1401c303e: mov r9, rax
    r9 = v12087;

    // 0x1401c30b5: sub rcx, r14
    rcx = t126;

    // 0x1401c30c2: add rsi, rcx
    rsi = t127;

    // 0x1401c30c5: imul rsi, r10
    rsi = v12287;

    // 0x1401c30c9: add r14, r11
    r14 = t128;

    // 0x1401c30cc: add r14, rsi
    r14 = t129;

    // 0x1401c30cf: mov r10, r15
    r10 = v11916;

    // 0x1401c30d9: mov rcx, r15
    rcx = v11916;

    // 0x1401c30dc: mov rax, r12
    rax = v12013;

    // 0x1401c3184: imul r12, qword ptr [rbp - 0x28]
    r12 = v12487;

    // 0x1401c318c: mov rcx, rax
    rcx = v12330;

    // 0x1401c31a2: imul rdx, qword ptr [rbp - 0x30]
    rdx = v12527;

    // 0x1401c31cd: mov r10, qword ptr [rbp - 0x20]
    r10 = v10722;

    // 0x1401c31d1: imul rcx, r10
    rcx = v12566;

    // 0x1401c31e2: mov rsi, qword ptr [rbp - 0x80]
    rsi = v10788;

    // 0x1401c31e9: mov rcx, rsi
    rcx = v12606;

    // 0x1401c31fa: mov rax, rcx
    rax = v12617;

    // 0x1401c3200: mov r9, rax
    r9 = v12628;

    // 0x1401c3203: mov r8, rdx
    r8 = v12629;

    // 0x1401c3210: mov rax, rdi
    rax = v12608;

    // 0x1401c322f: mov rdi, r10
    rdi = v12590;

    // 0x1401c3232: imul rbx, r10
    rbx = v12359;

    // 0x1401c3236: imul r15, r10
    r15 = v12386;

    // 0x1401c323a: imul r11, r10
    r11 = v12413;

    // 0x1401c325c: mov r10, qword ptr [rbp - 0x10]
    r10 = v12440;

    // 0x1401c3260: imul r10, rdi
    r10 = v12725;

    // 0x1401c3268: add rax, r9
    rax = v12633;

    // 0x1401c3285: mov r10, rax
    r10 = v12742;

    // 0x1401c328b: add r10, r10
    r10 = v12771;

    // 0x1401c328e: lea rcx, [rax + r8]
    rcx = v12767;

    // 0x1401c3292: mov r9, rcx
    r9 = v12786;

    // 0x1401c3295: sub rcx, r10
    rcx = v12786;

    // 0x1401c329e: mov r10, rax
    r10 = v12742;

    // 0x1401c32ec: mov r11, rax
    r11 = v12890;

    // 0x1401c331a: mov rax, qword ptr [rbp - 0x98]
    rax = v11918;

    // 0x1401c333e: mov r9, qword ptr [rbp - 0x28]
    r9 = v10621;

    // 0x1401c3342: imul rcx, r9
    rcx = v13007;

    // 0x1401c3356: imul rax, rdi
    rax = v13048;

    // 0x1401c3360: mov rcx, qword ptr [rbp - 0x50]
    rcx = v10977;

    // 0x1401c336f: mov rcx, qword ptr [rbp - 0x10]
    rcx = v12727;

    // 0x1401c3398: mov r8, qword ptr [rbp - 0xb0]
    r8 = v11903;

    // 0x1401c339f: sub r8, rdi
    r8 = t130;

    // 0x1401c33a9: mov r13, rdi
    r13 = v13140;

    // 0x1401c33bd: mov rcx, qword ptr [rbp - 0x38]
    rcx = v10651;

    // 0x1401c33c1: or rcx, rdi
    rcx = v13183;

    // 0x1401c33c8: or r10, qword ptr [rbp - 0x18]
    r10 = v11801;

    // 0x1401c33d0: or r10, rcx
    r10 = v13221;

    // 0x1401c33dd: lea rcx, [r8 + r14]
    rcx = t131;

    // 0x1401c33e1: imul r10, rcx
    r10 = v13248;

    // 0x1401c33f6: mov rbx, qword ptr [rbp - 0x80]
    rbx = v10788;

    // 0x1401c33fa: mov r8, rbx
    r8 = v13267;

    // 0x1401c33fd: xor r8, rdi
    r8 = v13265;

    // 0x1401c3404: mov rcx, r8
    rcx = v13278;

    // 0x1401c340b: mov rdx, r8
    rdx = v13278;

    // 0x1401c341f: mov r11, rbx
    r11 = v13267;

    // 0x1401c3422: mov r15, rbx
    r15 = v13267;

    // 0x1401c3425: xor r11, r9
    r11 = v13307;

    // 0x1401c342c: mov rcx, r11
    rcx = v13320;

    // 0x1401c3433: mov rbx, r11
    rbx = v13320;

    // 0x1401c3455: mov r9, r15
    r9 = v13311;

    // 0x1401c3458: xor r9, r8
    r9 = v13371;

    // 0x1401c345f: mov rcx, r9
    rcx = v13382;

    // 0x1401c3466: mov rdi, r9
    rdi = v13382;

    // 0x1401c3484: mov r9, r15
    r9 = v13311;

    // 0x1401c3487: xor r9, r8
    r9 = v13429;

    // 0x1401c348e: mov rcx, r9
    rcx = v13440;

    // 0x1401c3495: mov r11, r9
    r11 = v13440;

    // 0x1401c34c3: sub r14, r10
    r14 = t132;

    // 0x1401c34cd: sub r14, r13
    r14 = t133;

    // 0x1401c34d7: add rsi, r14
    rsi = v13524;

    // 0x1401c3509: mov r11, r15
    r11 = v13311;

    // 0x1401c350c: mov r10, r15
    r10 = v13311;

    // 0x1401c350f: xor r11, r9
    r11 = v13606;

    // 0x1401c3516: mov rcx, r11
    rcx = v13619;

    // 0x1401c351d: mov r15, r11
    r15 = v13619;

    // 0x1401c354d: mov r9, r10
    r9 = v13610;

    // 0x1401c3550: xor r9, rdx
    r9 = v13685;

    // 0x1401c3557: mov rcx, r9
    rcx = v13696;

    // 0x1401c355e: mov r11, r9
    r11 = v13696;

    // 0x1401c3590: mov rax, qword ptr [rbp - 0x28]
    rax = v10621;

    // 0x1401c3594: mov r13, qword ptr [rbp - 0x78]
    r13 = v10501;

    // 0x1401c35af: sub rax, rdi
    rax = v13813;

    // 0x1401c35b2: imul rax, rcx
    rax = v13815;

    // 0x1401c35b6: add rax, rdi
    rax = v13823;

    // 0x1401c35b9: mov rcx, r11
    rcx = v13767;

    // 0x1401c35d1: add rbx, rax
    rbx = v13827;

    // 0x1401c35e1: mov r14, r13
    r14 = v13791;

    // 0x1401c35f1: mov rcx, rax
    rcx = v13880;

    // 0x1401c35fe: mov rax, qword ptr [rbp - 0x40]
    rax = v11890;

    // 0x1401c3602: imul r13, rax
    r13 = t134;

    // 0x1401c3610: imul rsi, rax
    rsi = t135;

    // 0x1401c3614: lea r10, [rcx + rax]
    r10 = t136;

    // 0x1401c3618: add r13, rcx
    r13 = t137;

    // 0x1401c361b: add rsi, rcx
    rsi = t138;

    // 0x1401c361e: mov rax, qword ptr [rbp - 0xc0]
    rax = v11944;

    // 0x1401c3625: lea r8, [rcx + rax]
    r8 = t139;

    // 0x1401c3629: mov r9, qword ptr [rbp - 0x70]
    r9 = v11090;

    // 0x1401c362d: add rcx, r9
    rcx = t140;

    // 0x1401c363e: xor r9, rdi
    r9 = t141;

    // 0x1401c3641: imul r9, rdi
    r9 = t142;

    // 0x1401c3645: mov rcx, r9
    rcx = v13956;

    // 0x1401c3648: shr rcx, 0x3c
    rcx = t143;

    // 0x1401c364c: mov rax, r9
    rax = v13956;

    // 0x1401c364f: shr rax, 0x20
    rax = t144;

    // 0x1401c3653: shr rax, cl
    rax = t145;

    // 0x1401c3656: xor rax, r9
    rax = t146;

    // 0x1401c3659: imul rax, rdi
    rax = t147;

    // 0x1401c365d: xor rax, qword ptr [rbp - 0x150]
    rax = t148;

    // 0x1401c3675: imul rdi, qword ptr [rbp - 0x18]
    rdi = v14016;

    // 0x1401c367a: mov r9, rax
    r9 = v13996;

    // 0x1401c367d: sub r9, rbx
    r9 = t149;

    // 0x1401c3680: sub r9, rdi
    r9 = t150;

    // 0x1401c368d: mov rdx, qword ptr [rbp - 0x130]
    rdx = v11396;

    // 0x1401c369b: mov rcx, rdx
    rcx = v14057;

    // 0x1401c36a2: mov rax, rdx
    rax = v14057;

    // 0x1401c36b6: add rcx, r9
    rcx = t151;

    // 0x1401c36c7: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v11684;

    // 0x1401c36ce: imul rcx, rdx
    rcx = t152;

    // 0x1401c36d2: lea r9, [rdi + rcx]
    r9 = t153;

    // 0x1401c36d6: add r9, rbx
    r9 = t154;

    // 0x1401c36df: sub rax, rcx
    rax = t155;

    // 0x1401c36ec: sub rcx, r9
    rcx = t156;

    // 0x1401c36ef: mov r15, qword ptr [rbp - 0x88]
    r15 = v11761;

    // 0x1401c36f6: imul rcx, r15
    rcx = v14156;

    // 0x1401c36fa: sub rax, rcx
    rax = t157;

    // 0x1401c3707: add rdi, rax
    rdi = t158;

    // 0x1401c370a: add r9, qword ptr [rbp - 0xc8]
    r9 = t159;

    // 0x1401c3711: add r9, rcx
    r9 = t160;

    // 0x1401c371e: add rax, r9
    rax = t161;

    // 0x1401c3721: mov r11, qword ptr [rbp - 0x90]
    r11 = v11743;

    // 0x1401c372c: add rax, rdi
    rax = v14206;

    // 0x1401c3733: mov rax, r10
    rax = v13904;

    // 0x1401c373b: mov rbx, r12
    rbx = v13869;

    // 0x1401c373e: mov rdi, qword ptr [rbp - 0x120]
    rdi = v11957;

    // 0x1401c3745: sub rdi, r12
    rdi = t162;

    // 0x1401c3748: sub rdi, rax
    rdi = v14249;

    // 0x1401c3765: add r9, rdi
    r9 = t163;

    // 0x1401c3768: mov r12, qword ptr [rbp - 0xd8]
    r12 = v13800;

    // 0x1401c376f: imul r9, r12
    r9 = v14284;

    // 0x1401c3773: sub r13, rax
    r13 = v13906;

    // 0x1401c3776: sub rsi, rax
    rsi = v13914;

    // 0x1401c3779: sub r8, rax
    r8 = v13924;

    // 0x1401c377c: lea rdi, [rax + r9]
    rdi = v14294;

    // 0x1401c3780: sub r13, r9
    r13 = t164;

    // 0x1401c3783: sub rsi, r9
    rsi = t165;

    // 0x1401c3786: sub r8, r9
    r8 = t166;

    // 0x1401c3796: sub r10, rdi
    r10 = t167;

    // 0x1401c3799: mov rax, r10
    rax = v14358;

    // 0x1401c379c: mov r14, qword ptr [rbp - 0x10]
    r14 = v13105;

    // 0x1401c37a4: sub r13, rax
    r13 = v14324;

    // 0x1401c37a7: sub rsi, rax
    rsi = v14332;

    // 0x1401c37aa: sub r8, rax
    r8 = v14340;

    // 0x1401c37ad: sub r10, rax
    r10 = v14358;

    // 0x1401c37b0: add rdi, rcx
    rdi = t168;

    // 0x1401c37b3: add rdi, rax
    rdi = v14406;

    // 0x1401c37b6: mov r9, qword ptr [rbp - 0x18]
    r9 = v11801;

    // 0x1401c37ba: imul r13, r9
    r13 = v14374;

    // 0x1401c37be: sub rsi, r13
    rsi = t169;

    // 0x1401c37c1: sub r8, r13
    r8 = t170;

    // 0x1401c37c4: sub r10, r13
    r10 = t171;

    // 0x1401c37c7: add rdi, r13
    rdi = t172;

    // 0x1401c37ca: imul rsi, rdx
    rsi = t173;

    // 0x1401c37ce: mov rbx, rdx
    rbx = v14114;

    // 0x1401c37d1: sub r8, rsi
    r8 = t174;

    // 0x1401c37d4: sub r10, rsi
    r10 = t175;

    // 0x1401c37d7: add rdi, rsi
    rdi = t176;

    // 0x1401c37da: mov rdx, r15
    rdx = v14164;

    // 0x1401c37dd: imul r8, r15
    r8 = v14466;

    // 0x1401c37e1: sub r10, r8
    r10 = t177;

    // 0x1401c37e4: add rdi, r8
    rdi = t178;

    // 0x1401c37e7: mov r13, r11
    r13 = v14214;

    // 0x1401c37ee: add rdi, r10
    rdi = v14504;

    // 0x1401c37fb: imul rax, qword ptr [rbp - 0xb0]
    rax = t179;

    // 0x1401c3803: add rax, qword ptr [rbp - 0xe0]
    rax = t180;

    // 0x1401c380a: mov r15, qword ptr [rbp - 0xe8]
    r15 = v13505;

    // 0x1401c3811: add r15, qword ptr [rbp - 0x108]
    r15 = t181;

    // 0x1401c3818: mov r10, qword ptr [rbp - 0x100]
    r10 = v13250;

    // 0x1401c381f: add r10, qword ptr [rbp - 0xf0]
    r10 = t182;

    // 0x1401c3826: mov rsi, rbx
    rsi = v14464;

    // 0x1401c3829: imul rax, rbx
    rax = t183;

    // 0x1401c382d: mov r8, qword ptr [rbp - 0xf8]
    r8 = v13543;

    // 0x1401c3834: sub r8, rax
    r8 = t184;

    // 0x1401c3837: sub r15, rax
    r15 = t185;

    // 0x1401c383a: add r10, rax
    r10 = t186;

    // 0x1401c383d: imul r8, rdx
    r8 = v14568;

    // 0x1401c3841: sub r15, r8
    r15 = t187;

    // 0x1401c3844: add r10, r8
    r10 = t188;

    // 0x1401c3851: add r11, r10
    r11 = t189;

    // 0x1401c3858: add r11, r15
    r11 = v14614;

    // 0x1401c385b: mov r10, r12
    r10 = v14292;

    // 0x1401c385e: mov rbx, r12
    rbx = v14292;

    // 0x1401c3864: mov r8, qword ptr [rbp - 0x20]
    r8 = v13738;

    // 0x1401c3868: or rbx, r8
    rbx = v14638;

    // 0x1401c386b: mov rdx, rsi
    rdx = v14560;

    // 0x1401c386e: or rbx, rsi
    rbx = t190;

    // 0x1401c3871: or rbx, qword ptr [rbp - 0xb8]
    rbx = t191;

    // 0x1401c3878: or rbx, r14
    rbx = v14663;

    // 0x1401c387b: imul rbx, qword ptr [rbp - 0x40]
    rbx = t192;

    // 0x1401c3880: add rbx, rcx
    rbx = t193;

    // 0x1401c3883: mov rsi, qword ptr [rbp - 0x140]
    rsi = v11931;

    // 0x1401c388a: imul rdx, rsi
    rdx = t194;

    // 0x1401c3898: imul rax, rdx
    rax = t195;

    // 0x1401c38a6: imul rcx, rdx
    rcx = t196;

    // 0x1401c38aa: add rax, rsi
    rax = t197;

    // 0x1401c38ad: mov rdx, rsi
    rdx = v14689;

    // 0x1401c38b0: and rdx, 0xffffffffffff0000
    rdx = t198;

    // 0x1401c38b7: sub rdx, rsi
    rdx = t199;

    // 0x1401c38ba: mov rsi, qword ptr [rbp - 0x78]
    rsi = v10501;

    // 0x1401c38cd: add rdx, rsi
    rdx = t200;

    // 0x1401c38d0: add rdx, rcx
    rdx = t201;

    // 0x1401c38d3: imul rdx, qword ptr [rbp - 0x88]
    rdx = v14759;

    // 0x1401c38db: add rax, rdx
    rax = t202;

    // 0x1401c38de: sub rcx, rdx
    rcx = t203;

    // 0x1401c38e5: add rcx, rax
    rcx = v14771;

    // 0x1401c38e8: mov rdx, qword ptr [rbp - 0x80]
    rdx = v10788;

    // 0x1401c38ec: mov rax, rdx
    rax = v14799;

    // 0x1401c38ef: mov r12, qword ptr [rbp - 0x110]
    r12 = v12960;

    // 0x1401c38f9: mov r14, rax
    r14 = v14805;

    // 0x1401c3900: add r12, r14
    r12 = v14803;

    // 0x1401c3917: mov r15, qword ptr [rbp - 0x148]
    r15 = v11620;

    // 0x1401c391e: mov r9, qword ptr [rbp - 0x28]
    r9 = v14220;

    // 0x1401c3954: imul rsi, r10
    rsi = v14954;

    // 0x1401c3958: mov r11, r10
    r11 = v14634;

    // 0x1401c397a: mov r9, rdx
    r9 = v14799;

    // 0x1401c3991: mov rbx, qword ptr [rbp - 0x118]
    rbx = v12892;

    // 0x1401c39ab: add rsi, r14
    rsi = v14962;

    // 0x1401c39b1: mov r12, qword ptr [rbp - 0x10]
    r12 = v13105;

    // 0x1401c39b9: add r10, rdi
    r10 = v15022;

    // 0x1401c39bc: sub r8, rdi
    r8 = v15032;

    // 0x1401c39bf: sub rcx, rdi
    rcx = v15040;

    // 0x1401c39c2: sub rbx, rdi
    rbx = v15048;

    // 0x1401c39c5: sub rax, rdi
    rax = v15064;

    // 0x1401c39c8: mov rdi, qword ptr [rbp - 0x18]
    rdi = v11801;

    // 0x1401c39cc: imul r8, rdi
    r8 = v15086;

    // 0x1401c39d6: mov rdx, rbx
    rdx = v15102;

    // 0x1401c39df: mov r13, qword ptr [rbp - 0xa8]
    r13 = v11684;

    // 0x1401c39ea: add r10, rcx
    r10 = v15160;

    // 0x1401c39ed: sub rdx, rcx
    rdx = v15142;

    // 0x1401c39f0: sub rax, rcx
    rax = v15150;

    // 0x1401c39f3: mov rbx, qword ptr [rbp - 0x88]
    rbx = v11761;

    // 0x1401c39fe: add r10, rdx
    r10 = v15190;

    // 0x1401c3a01: sub rax, rdx
    rax = v15180;

    // 0x1401c3a0c: add rax, r10
    rax = v15194;

    // 0x1401c3a16: mov rax, qword ptr [rbp - 0x180]
    rax = v10557;

    // 0x1401c3a1d: or rax, qword ptr [rbp - 0x48]
    rax = v13183;

    // 0x1401c3a21: or rax, r13
    rax = v15158;

    // 0x1401c3a24: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v11776;

    // 0x1401c3a2b: or rax, rsi
    rax = t204;

    // 0x1401c3a2e: mov rcx, rax
    rcx = v15251;

    // 0x1401c3a3b: imul rax, rcx
    rax = t205;

    // 0x1401c3a49: add rcx, rax
    rcx = t206;

    // 0x1401c3a4c: imul rcx, qword ptr [rbp - 0x188]
    rcx = t207;

    // 0x1401c3a65: mov r8, qword ptr [rbp - 0x98]
    r8 = v11918;

    // 0x1401c3a70: mov rdx, qword ptr [rbp - 0x160]
    rdx = v11959;

    // 0x1401c3a77: sub rax, rdx
    rax = v15295;

    // 0x1401c3a87: mov r10, rdi
    r10 = v15118;

    // 0x1401c3a8a: imul rcx, rdi
    rcx = v15311;

    // 0x1401c3a9c: sub rax, rdx
    rax = v15327;

    // 0x1401c3a9f: mov rdi, rdx
    rdi = v15299;

    // 0x1401c3ab2: imul rdx, r13
    rdx = t208;

    // 0x1401c3ab6: add rdx, rcx
    rdx = t209;

    // 0x1401c3ab9: add rdi, rdx
    rdi = v15363;

    // 0x1401c3abc: neg rdx
    rdx = t210;

    // 0x1401c3abf: imul rdx, rsi
    rdx = v15379;

    // 0x1401c3ac3: add rdx, rdi
    rdx = t211;

    // 0x1401c3acd: mov rcx, qword ptr [rbp - 0x38]
    rcx = v13203;

    // 0x1401c3ad1: or rcx, r10
    rcx = v15319;

    // 0x1401c3ad4: or rcx, r13
    rcx = t212;

    // 0x1401c3ad7: or rcx, rsi
    rcx = t213;

    // 0x1401c3add: mov rdx, qword ptr [rbp - 0x168]
    rdx = v11972;

    // 0x1401c3ae4: sub rdx, rax
    rdx = v15435;

    // 0x1401c3ae7: or rcx, r12
    rcx = v15426;

    // 0x1401c3aea: imul rcx, rdx
    rcx = t214;

    // 0x1401c3aee: add rcx, rax
    rcx = v15452;

    // 0x1401c3af8: mov rax, qword ptr [rbp - 0x170]
    rax = v11862;

    // 0x1401c3b32: mov rdx, qword ptr [rbp - 0x178]
    rdx = v11985;

    // 0x1401c3b39: imul rsi, rdx
    rsi = t215;

    // 0x1401c3b3d: add rdx, rcx
    rdx = t216;

    // 0x1401c3b40: mov r9, qword ptr [rbp - 0xc0]
    r9 = v11944;

    // 0x1401c3b47: add r9, rcx
    r9 = t217;

    // 0x1401c3b4a: add rsi, rcx
    rsi = t218;

    // 0x1401c3b57: mov rcx, qword ptr [rbp - 0x20]
    rcx = v13738;

    // 0x1401c3b71: sub r9, rcx
    r9 = v15533;

    // 0x1401c3b74: imul r9, r11
    r9 = v15567;

    // 0x1401c3b78: sub rsi, rcx
    rsi = v15541;

    // 0x1401c3b7b: mov r12, qword ptr [rbp - 0x30]
    r12 = v12697;

    // 0x1401c3b82: sub r12, rcx
    r12 = v15589;

    // 0x1401c3b85: add rcx, r9
    rcx = v15575;

    // 0x1401c3b88: sub rsi, r9
    rsi = t219;

    // 0x1401c3b8b: sub r12, r9
    r12 = t220;

    // 0x1401c3b8e: sub rdx, rcx
    rdx = t221;

    // 0x1401c3b91: mov rax, qword ptr [rbp - 0x60]
    rax = v13221;

    // 0x1401c3b95: imul rax, rdx
    rax = v15629;

    // 0x1401c3b99: sub rsi, rax
    rsi = t222;

    // 0x1401c3b9c: imul rsi, r13
    rsi = t223;

    // 0x1401c3ba0: sub r12, rax
    r12 = t224;

    // 0x1401c3ba3: sub r12, rsi
    r12 = t225;

    // 0x1401c3bb0: add r9, r12
    r9 = t226;

    // 0x1401c3bb3: add r10, rcx
    r10 = t227;

    // 0x1401c3bb6: sub rdx, rax
    rdx = t228;

    // 0x1401c3bb9: add r10, rax
    r10 = t229;

    // 0x1401c3bbc: sub rdx, rsi
    rdx = t230;

    // 0x1401c3bbf: add r10, rsi
    r10 = t231;

    // 0x1401c3bc2: imul r9, rbx
    r9 = v15673;

    // 0x1401c3bc6: sub rdx, r9
    rdx = t232;

    // 0x1401c3bc9: add r10, r9
    r10 = t233;

    // 0x1401c3bd6: add rcx, r10
    rcx = t234;

    // 0x1401c3bd9: mov r12, qword ptr [rbp - 0x90]
    r12 = v11743;

    // 0x1401c3be4: add rcx, rdx
    rcx = v15743;

    // 0x1401c3bee: mov rcx, qword ptr [rbp - 0x50]
    rcx = v13562;

    // 0x1401c3bf2: mov r14, qword ptr [rbp - 0x98]
    r14 = v11918;

    // 0x1401c3bfc: mov rdx, qword ptr [rbp - 0x58]
    rdx = v13767;

    // 0x1401c3c10: mov rsi, qword ptr [rbp - 0x10]
    rsi = v13105;

    // 0x1401c3c18: mov rdx, qword ptr [rbp - 0x70]
    rdx = v13996;

    // 0x1401c3c1c: sub rdx, rcx
    rdx = t235;

    // 0x1401c3c1f: add rcx, rax
    rcx = v15780;

    // 0x1401c3c22: sub rdx, rax
    rdx = v15816;

    // 0x1401c3c32: mov r10, qword ptr [rbp - 0x18]
    r10 = v11801;

    // 0x1401c3c36: imul rax, r10
    rax = v15842;

    // 0x1401c3c3a: sub rdx, rax
    rdx = t236;

    // 0x1401c3c3d: mov r9, rdx
    r9 = v15856;

    // 0x1401c3c4a: add rdx, r9
    rdx = t237;

    // 0x1401c3c64: imul rdx, r13
    rdx = t238;

    // 0x1401c3c68: add rax, rdx
    rax = t239;

    // 0x1401c3c7c: add rax, r8
    rax = v15925;

    // 0x1401c3c7f: imul rax, r11
    rax = v15927;

    // 0x1401c3c97: sub r8, rcx
    r8 = v15939;

    // 0x1401c3ca7: imul rdx, r10
    rdx = v15971;

    // 0x1401c3cbb: imul rsi, r13
    rsi = t240;

    // 0x1401c3cbf: sub r8, rsi
    r8 = t241;

    // 0x1401c3ccc: add r9, r8
    r9 = t242;

    // 0x1401c3ccf: imul r9, rbx
    r9 = v16015;

    // 0x1401c3cd3: sub r8, r9
    r8 = t243;

    // 0x1401c3ce0: add r10, r8
    r10 = t244;

    // 0x1401c3ce7: add rdi, r14
    rdi = v15778;

    // 0x1401c3ced: add rdi, rcx
    rdi = v16057;

    // 0x1401c3cf3: add rdi, rsi
    rdi = t245;

    // 0x1401c3cf6: add rdi, r9
    rdi = t246;

    // 0x1401c3cf9: add rdi, r10
    rdi = v16089;

    // 0x1401c3d06: add rax, rdi
    rax = t247;

    // 0x1401c3d09: add rax, qword ptr [rbp - 0x28]
    rax = t248;

    // 0x1401c3d0d: mov r12, r15
    r12 = v14854;

    // 0x1401c3d17: pop rbp
    rbp = v10461;

    // 0x1403bacd8: mov rsp, r12
    rsp = v16123;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v14518;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v14626;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v2054;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v14681;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v14791;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v15214;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v15276;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = v15391;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v15456;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v15475;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v15757;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1400828e6: mov r13d, r9d
    r13 = t249;

    // 0x1400828e9: mov rsi, r8
    rsi = v16157;

    // 0x1400828f0: shl rsi, 0x2e
    rsi = t250;

    // 0x1400828f4: or rsi, qword ptr [rsp + 0xb0]
    rsi = v16342;

    // 0x1400828fc: mov r15, rcx
    r15 = v16151;

    // 0x140082909: mov rdx, rsi
    rdx = v16349;

    // 0x14008290c: imul rdx, rax
    rdx = t251;

    // 0x140082910: mov r12, rdx
    r12 = v16362;

    // 0x140082913: shr r12, 0x20
    r12 = t252;

    // 0x140082917: mov rcx, rdx
    rcx = v16362;

    // 0x14008291a: shr rcx, 0x3c
    rcx = t253;

    // 0x14008291e: shr r12, cl
    r12 = t254;

    // 0x140082921: xor r12, rdx
    r12 = t255;

    // 0x140082924: imul r12, rax
    r12 = t256;

    // 0x140082928: xor r12, rsi
    r12 = t257;

    // 0x14008292b: mov dl, byte ptr [r15 + 0x1004]
    rdx = t258;

    // 0x14008293c: imul rax, r12
    rax = t259;

    // 0x14008294a: xor rcx, rsi
    rcx = t260;

    // 0x14008294d: xor rcx, rax
    rcx = t261;

    // 0x140082950: imul ebx, r12d, 0x3ac6
    rbx = t262;

    // 0x140082957: xor ebx, 0x5c32
    rbx = t263;

    // 0x14008295d: imul r14d, r12d, 0x3d85
    r14 = t264;

    // 0x140082964: xor r14d, 0x970f
    r14 = t265;

    // 0x140082975: and rax, rcx
    rax = t266;

    // 0x140082978: shr rcx, 0x21
    rcx = t267;

    // 0x140082986: imul r8, r12
    r8 = t268;

    // 0x140082991: sub r10, r8
    r10 = t269;

    // 0x1400829a3: lea r9, [rsp + 0x42]
    r9 = 0x7fff001fefb2;

    // 0x1400829a8: mov ecx, r14d
    rcx = t265;

    // 0x1400829af: mov r8, r15
    r8 = v16356;

    // 0x1400829b2: call r10
    rsp = 0x7fff001fef68;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t270;
    *(uint8_t*)0x7fff001fee4e = t271;
    *(uint8_t*)0x7fff001fee4d = t272;
    *(uint8_t*)0x7fff001fee4c = t273;
    *(uint8_t*)0x7fff001fee4b = t274;
    *(uint8_t*)0x7fff001fee4a = t275;
    *(uint8_t*)0x7fff001fee49 = t276;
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
    *(uint8_t*)0x7fff001fee77 = t277;
    *(uint8_t*)0x7fff001fee76 = t278;
    *(uint8_t*)0x7fff001fee75 = t279;
    *(uint8_t*)0x7fff001fee74 = t280;
    *(uint8_t*)0x7fff001fee73 = t281;
    *(uint8_t*)0x7fff001fee72 = t282;
    *(uint8_t*)0x7fff001fee71 = t283;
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
    *(uint8_t*)0x7fff001fee97 = t284;
    *(uint8_t*)0x7fff001fee96 = t285;
    *(uint8_t*)0x7fff001fee95 = t286;
    *(uint8_t*)0x7fff001fee94 = t287;
    *(uint8_t*)0x7fff001fee93 = t288;
    *(uint8_t*)0x7fff001fee92 = t289;
    *(uint8_t*)0x7fff001fee91 = t290;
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
    *(uint8_t*)0x7fff001feecf = t291;
    *(uint8_t*)0x7fff001feece = t292;
    *(uint8_t*)0x7fff001feecd = t293;
    *(uint8_t*)0x7fff001feecc = t294;
    *(uint8_t*)0x7fff001feecb = t295;
    *(uint8_t*)0x7fff001feeca = t296;
    *(uint8_t*)0x7fff001feec9 = t297;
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
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t298;
    *(uint8_t*)0x7fff001fee26 = t299;
    *(uint8_t*)0x7fff001fee25 = t300;
    *(uint8_t*)0x7fff001fee24 = t301;
    *(uint8_t*)0x7fff001fee23 = t302;
    *(uint8_t*)0x7fff001fee22 = t303;
    *(uint8_t*)0x7fff001fee21 = t304;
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
    *(uint8_t*)0x7fff001fef2f = t305;
    *(uint8_t*)0x7fff001fef2e = t306;
    *(uint8_t*)0x7fff001fef2d = t307;
    *(uint8_t*)0x7fff001fef2c = t308;
    *(uint8_t*)0x7fff001fef2b = t309;
    *(uint8_t*)0x7fff001fef2a = t310;
    *(uint8_t*)0x7fff001fef29 = t311;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t312;
    *(uint8_t*)0x7fff001fef3e = t313;
    *(uint8_t*)0x7fff001fef3d = t314;
    *(uint8_t*)0x7fff001fef3c = t315;
    *(uint8_t*)0x7fff001fef3b = t316;
    *(uint8_t*)0x7fff001fef3a = t317;
    *(uint8_t*)0x7fff001fef39 = t318;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t319;
    *(uint8_t*)0x7fff001fef46 = t320;
    *(uint8_t*)0x7fff001fef45 = t321;
    *(uint8_t*)0x7fff001fef44 = t322;
    *(uint8_t*)0x7fff001fef43 = t323;
    *(uint8_t*)0x7fff001fef42 = t324;
    *(uint8_t*)0x7fff001fef41 = t325;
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
    *(uint8_t*)0x7fff001fef67 = t326;
    *(uint8_t*)0x7fff001fef66 = t327;
    *(uint8_t*)0x7fff001fef65 = t328;
    *(uint8_t*)0x7fff001fef64 = t329;
    *(uint8_t*)0x7fff001fef63 = t330;
    *(uint8_t*)0x7fff001fef62 = t331;
    *(uint8_t*)0x7fff001fef61 = t332;
    *(uint64_t*)0x7fff001fef60 = v2057;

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
    *(uint8_t*)0x7fff001fef97 = t333;
    *(uint8_t*)0x7fff001fef96 = t334;
    *(uint8_t*)0x7fff001fef95 = t335;
    *(uint8_t*)0x7fff001fef94 = t336;
    *(uint8_t*)0x7fff001fef93 = t337;
    *(uint8_t*)0x7fff001fef92 = t338;
    *(uint8_t*)0x7fff001fef91 = t339;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t340;
    *(uint8_t*)0x7fff001fef9e = t341;
    *(uint8_t*)0x7fff001fef9d = t342;
    *(uint8_t*)0x7fff001fef9c = t343;
    *(uint8_t*)0x7fff001fef9b = t344;
    *(uint8_t*)0x7fff001fef9a = t345;
    *(uint8_t*)0x7fff001fef99 = t346;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint8_t*)0x7fff001fefa8 = 0x0;
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t347;
    *(uint8_t*)0x7fff001fefb6 = t348;
    *(uint8_t*)0x7fff001fefb5 = t349;
    *(uint8_t*)0x7fff001fefb4 = t350;
    *(uint8_t*)0x7fff001fefb3 = t351;
    *(uint8_t*)0x7fff001fefb2 = t352;
    *(uint8_t*)0x7fff001fefb1 = t353;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14038d15a: movups xmmword ptr [rsp + 0x180], xmm1
    *(uint128_t*)0x7fff001fefb8 = 0x0;

    // 0x14038d162: movups xmmword ptr [rsp + 0x190], xmm13
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x140477ce0: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1400ff9c3: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1400ff9d4: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1412b377a: push rbp
    *(uint8_t*)0x7fff001fee37 = t326;
    *(uint8_t*)0x7fff001fee36 = t327;
    *(uint8_t*)0x7fff001fee35 = t328;
    *(uint8_t*)0x7fff001fee34 = t329;
    *(uint8_t*)0x7fff001fee33 = t330;
    *(uint8_t*)0x7fff001fee32 = t331;
    *(uint8_t*)0x7fff001fee31 = t332;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1412b3789: mov qword ptr [rbp - 0x138], rax
    *(uint64_t*)0x7fff001fecf8 = v2792;

    // 0x1412b3795: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = t354;
    *(uint8_t*)0x7fff001fed8e = t355;
    *(uint8_t*)0x7fff001fed8d = t356;
    *(uint8_t*)0x7fff001fed8c = t357;
    *(uint8_t*)0x7fff001fed8b = t358;
    *(uint8_t*)0x7fff001fed8a = t359;
    *(uint8_t*)0x7fff001fed89 = t360;
    *(uint64_t*)0x7fff001fed88 = v2805;

    // 0x1412b37c5: cmp rdx, rcx
    *(bytes<0>*)<sym> = v2833;

    // 0x1412b3863: mov qword ptr [rbp - 0x90], r9
    *(uint64_t*)0x7fff001feda0 = v2952;

    // 0x1412b388c: mov qword ptr [rbp - 0x38], r11
    *(uint64_t*)0x7fff001fedf8 = v3008;

    // 0x1412b38e7: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1412b3907: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xfa42724b50f8a0ec;

    // 0x1412b3911: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v3228;

    // 0x1412b3923: mov qword ptr [rbp - 0x148], r12
    *(uint64_t*)0x7fff001fece8 = v2673;

    // 0x1412b392f: mov qword ptr [rbp - 0x150], rax
    *(uint8_t*)0x7fff001fece7 = t361;
    *(uint8_t*)0x7fff001fece6 = t362;
    *(uint8_t*)0x7fff001fece5 = t363;
    *(uint8_t*)0x7fff001fece4 = t364;
    *(uint8_t*)0x7fff001fece3 = t365;
    *(uint8_t*)0x7fff001fece2 = t366;
    *(uint8_t*)0x7fff001fece1 = t367;
    *(uint64_t*)0x7fff001fece0 = v3274;

    // 0x1412b3947: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = t368;
    *(uint8_t*)0x7fff001fee0e = t369;
    *(uint8_t*)0x7fff001fee0d = t370;
    *(uint8_t*)0x7fff001fee0c = t371;
    *(uint8_t*)0x7fff001fee0b = t372;
    *(uint8_t*)0x7fff001fee0a = t373;
    *(uint8_t*)0x7fff001fee09 = t374;
    *(uint64_t*)0x7fff001fee08 = v3293;

    // 0x1412b3953: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v3306;

    // 0x1412b3967: mov qword ptr [rbp - 0x158], rdi
    *(uint8_t*)0x7fff001fecdf = t375;
    *(uint8_t*)0x7fff001fecde = t376;
    *(uint8_t*)0x7fff001fecdd = t377;
    *(uint8_t*)0x7fff001fecdc = t378;
    *(uint8_t*)0x7fff001fecdb = t379;
    *(uint8_t*)0x7fff001fecda = t380;
    *(uint8_t*)0x7fff001fecd9 = t381;
    *(uint64_t*)0x7fff001fecd8 = v3321;

    // 0x1412b3976: mov qword ptr [rbp - 8], rdi
    *(uint8_t*)0x7fff001fee2f = t382;
    *(uint8_t*)0x7fff001fee2e = t383;
    *(uint8_t*)0x7fff001fee2d = t384;
    *(uint8_t*)0x7fff001fee2c = t385;
    *(uint8_t*)0x7fff001fee2b = t386;
    *(uint8_t*)0x7fff001fee2a = t387;
    *(uint8_t*)0x7fff001fee29 = t388;
    *(uint64_t*)0x7fff001fee28 = v3334;

    // 0x1412b398a: mov qword ptr [rbp - 0x160], rdi
    *(uint64_t*)0x7fff001fecd0 = v3349;

    // 0x1412b3999: mov qword ptr [rbp - 0x98], rdi
    *(uint8_t*)0x7fff001fed9f = t389;
    *(uint8_t*)0x7fff001fed9e = t390;
    *(uint8_t*)0x7fff001fed9d = t391;
    *(uint8_t*)0x7fff001fed9c = t392;
    *(uint8_t*)0x7fff001fed9b = t393;
    *(uint8_t*)0x7fff001fed9a = t394;
    *(uint8_t*)0x7fff001fed99 = t395;
    *(uint64_t*)0x7fff001fed98 = v3362;

    // 0x1412b39a8: mov qword ptr [rbp - 0x168], rdi
    *(uint8_t*)0x7fff001feccf = t396;
    *(uint8_t*)0x7fff001fecce = t397;
    *(uint8_t*)0x7fff001feccd = t398;
    *(uint8_t*)0x7fff001feccc = t399;
    *(uint8_t*)0x7fff001feccb = t400;
    *(uint8_t*)0x7fff001fecca = t401;
    *(uint8_t*)0x7fff001fecc9 = t402;
    *(uint64_t*)0x7fff001fecc8 = v3375;

    // 0x1412b39bb: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v3390;

    // 0x1412b3a30: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x13325e00a14c7404;

    // 0x1412b3a63: mov qword ptr [rbp - 0x48], r14
    *(uint64_t*)0x7fff001fede8 = v3200;

    // 0x1412b3a79: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0xf139e9a1f3d00d4f;

    // 0x1412b3ab8: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x415696f9427cbe08;

    // 0x1412b3adf: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v3775;

    // 0x1412b3b66: mov qword ptr [rbp - 0x80], rcx
    *(uint64_t*)0x7fff001fedb0 = v3926;

    // 0x1412b3b87: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xb48acec84d807b4d;

    // 0x1412b3bcc: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x5c406d71abe90e82;

    // 0x1412b3c0b: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0xb447e035d300ed43;

    // 0x1412b3c27: mov qword ptr [rbp - 0x118], rdx
    *(uint64_t*)0x7fff001fed18 = v3319;

    // 0x1412b3c52: mov qword ptr [rbp - 0x88], rax
    *(uint64_t*)0x7fff001feda8 = v4231;

    // 0x1412b3c80: mov qword ptr [rax + rdi], rdx
    *(uint8_t*)0x7fff001feddf = t403;
    *(uint8_t*)0x7fff001fedde = t404;
    *(uint8_t*)0x7fff001feddd = t405;
    *(uint8_t*)0x7fff001feddc = t406;
    *(uint8_t*)0x7fff001feddb = t407;
    *(uint8_t*)0x7fff001fedda = t408;
    *(uint8_t*)0x7fff001fedd9 = t409;
    *(uint64_t*)0x7fff001fedd8 = v4274;

    // 0x1412b3c91: mov qword ptr [rbp - 0x78], rcx
    *(uint64_t*)0x7fff001fedb8 = v4289;

    // 0x1412b3d3d: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t410;
    *(uint8_t*)0x7fff001fee1e = t411;
    *(uint8_t*)0x7fff001fee1d = t412;
    *(uint8_t*)0x7fff001fee1c = t413;
    *(uint8_t*)0x7fff001fee1b = t414;
    *(uint8_t*)0x7fff001fee1a = t415;
    *(uint8_t*)0x7fff001fee19 = t416;
    *(uint64_t*)0x7fff001fee18 = v4465;

    // 0x1412b3dac: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v4607;

    // 0x1412b3de7: mov qword ptr [rbp - 0xa0], rax
    *(uint64_t*)0x7fff001fed90 = v4675;

    // 0x1412b3df4: mov dword ptr [rbp - 0xe8], ecx
    *(uint32_t*)0x7fff001fed48 = 0x0;

    // 0x1412b3e04: mov qword ptr [rbp - 0x120], r9
    *(uint64_t*)0x7fff001fed10 = v4256;

    // 0x1412b3e34: mov qword ptr [rbp - 0x68], r14
    *(uint64_t*)0x7fff001fedc8 = v4664;

    // 0x1412b3e47: mov qword ptr [rbp - 0x70], rax
    *(uint64_t*)0x7fff001fedc0 = v4797;

    // 0x1412b3e91: mov dword ptr [rbp - 0xf8], eax
    *(uint32_t*)0x7fff001fed38 = 0x0;

    // 0x1412b3eb7: mov qword ptr [rbp - 0xe0], rax
    *(uint64_t*)0x7fff001fed50 = v4930;

    // 0x1412b3ec8: mov qword ptr [rbp - 0x30], rbx
    *(uint64_t*)0x7fff001fee00 = v4628;

    // 0x1412b3ecf: mov qword ptr [rbp - 0x60], rdx
    *(uint64_t*)0x7fff001fedd0 = v4964;

    // 0x1412b3eda: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t417;
    *(uint8_t*)0x7fff001fee1e = t418;
    *(uint8_t*)0x7fff001fee1d = t419;
    *(uint8_t*)0x7fff001fee1c = t420;
    *(uint8_t*)0x7fff001fee1b = t421;
    *(uint8_t*)0x7fff001fee1a = t422;
    *(uint8_t*)0x7fff001fee19 = t423;
    *(uint64_t*)0x7fff001fee18 = v4984;

    // 0x1412b3f75: mov qword ptr [rbp - 0xd8], rsi
    *(uint64_t*)0x7fff001fed58 = v5170;

    // 0x1412b3f80: mov qword ptr [rbp - 0x110], r10
    *(uint64_t*)0x7fff001fed20 = v5188;

    // 0x1412b3f94: mov qword ptr [rbp - 0xc8], rdx
    *(uint64_t*)0x7fff001fed68 = v5031;

    // 0x1412b3fc2: mov qword ptr [r13 + rax], rcx
    *(uint8_t*)0x7fff001feddf = t424;
    *(uint8_t*)0x7fff001fedde = t425;
    *(uint8_t*)0x7fff001feddd = t426;
    *(uint8_t*)0x7fff001feddc = t427;
    *(uint8_t*)0x7fff001feddb = t428;
    *(uint8_t*)0x7fff001fedda = t429;
    *(uint8_t*)0x7fff001fedd9 = t430;
    *(uint64_t*)0x7fff001fedd8 = v5252;

    // 0x1412b3fc7: mov dword ptr [r12 + rax], r11d
    *(uint32_t*)0x7fff001fedd8 = 0x995e26c8;

    // 0x1412b3fd5: mov qword ptr [rbp - 0xc0], r8
    *(uint64_t*)0x7fff001fed70 = v5146;

    // 0x1412b3fed: cmp r14, rax
    *(bytes<0>*)<sym> = 0xe041b58c532adb3;

    // 0x1412b3ff3: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v5331;

    // 0x1412b3ffe: mov qword ptr [rbp - 0x88], rsi
    *(uint64_t*)0x7fff001feda8 = v5344;

    // 0x1412b403e: mov qword ptr [rbp - 0xd0], rax
    *(uint64_t*)0x7fff001fed60 = v5417;

    // 0x1412b404e: mov qword ptr [rbp - 0x108], rsi
    *(uint64_t*)0x7fff001fed28 = v5437;

    // 0x1412b40a3: mov qword ptr [rbp - 0xb8], rdx
    *(uint64_t*)0x7fff001fed78 = v5531;

    // 0x1412b4117: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0x52647aa3ab3f5c68;

    // 0x1412b411e: mov dword ptr [rbp - 0x70], edi
    *(uint32_t*)0x7fff001fedc0 = 0x0;

    // 0x1412b412b: mov qword ptr [rbp - 0xa0], r15
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v5550;

    // 0x1412b4154: mov qword ptr [rbp - 0x100], r8
    *(uint64_t*)0x7fff001fed30 = v5657;

    // 0x1412b416a: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x39fe0e8a35873825;

    // 0x1412b4173: mov qword ptr [rbp - 0x50], rdx
    *(uint64_t*)0x7fff001fede0 = v5782;

    // 0x1412b41b7: cmp r10, rdx
    *(bytes<0>*)<sym> = 0xf204610f0f764038;

    // 0x1412b41be: mov dword ptr [rbp - 0xf0], edi
    *(uint32_t*)0x7fff001fed40 = 0x0;

    // 0x1412b4288: cmp rax, rcx
    *(bytes<0>*)<sym> = 0x5cd594f0ed071bba;

    // 0x1412b428e: mov dword ptr [rbp - 0x128], edx
    *(uint32_t*)0x7fff001fed08 = 0x0;

    // 0x1412b42a5: mov qword ptr [rbp - 0x18], r8
    *(uint64_t*)0x7fff001fee18 = v6037;

    // 0x1412b42cb: mov qword ptr [rbp - 0x60], rdi
    *(uint64_t*)0x7fff001fedd0 = v6086;

    // 0x1412b42db: cmp r12, rax
    *(bytes<0>*)<sym> = 0x96e0ea8c57078f2c;

    // 0x1412b42e3: mov dword ptr [rbp - 0x12c], ecx
    *(uint32_t*)0x7fff001fed04 = 0x0;

    // 0x1412b432b: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xd20ae8c1691f80cf;

    // 0x1412b4336: mov dword ptr [rbp - 0x124], eax
    *(uint32_t*)0x7fff001fed0c = 0x0;

    // 0x1412b4488: mov qword ptr [rbp - 0x78], rdi
    *(uint64_t*)0x7fff001fedb8 = v6689;

    // 0x1412b44a5: mov qword ptr [rbp - 0x20], r13
    *(uint64_t*)0x7fff001fee10 = v6734;

    // 0x1412b44d4: mov qword ptr [rbp - 0x28], r13
    *(uint64_t*)0x7fff001fee08 = v6783;

    // 0x1412b45e5: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = v5259;
    *(uint8_t*)0x7fff001fed5e = v5260;
    *(uint8_t*)0x7fff001fed5d = v5261;
    *(uint8_t*)0x7fff001fed5c = v5262;
    *(uint8_t*)0x7fff001fed5b = v5270;
    *(uint8_t*)0x7fff001fed5a = v5271;
    *(uint8_t*)0x7fff001fed59 = v5272;
    *(uint64_t*)0x7fff001fed58 = v7096;

    // 0x1412b45f0: mov qword ptr [rcx + r13], r10
    *(uint64_t*)0x7fff001fedd8 = v6537;

    // 0x1412b460a: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xff1ee300aff3462b;

    // 0x1412b463c: mov qword ptr [rbp - 0x20], r10
    *(uint64_t*)0x7fff001fee10 = v7199;

    // 0x1412b464a: mov qword ptr [rbp - 0xe0], r9
    *(uint64_t*)0x7fff001fed50 = v7230;

    // 0x1412b4654: mov qword ptr [rbp - 8], r12
    *(uint64_t*)0x7fff001fee28 = v7030;

    // 0x1412b4759: mov qword ptr [rbp - 0xc8], r15
    *(uint64_t*)0x7fff001fed68 = v7542;

    // 0x1412b476f: and eax, dword ptr [rbp - 0x48]
    *(bytes<0>*)<sym> = t431;

    // 0x1412b4775: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t432;
    *(uint8_t*)0x7fff001fedf6 = t433;
    *(uint8_t*)0x7fff001fedf5 = t434;
    *(uint8_t*)0x7fff001fedf4 = t435;
    *(uint8_t*)0x7fff001fedf3 = t436;
    *(uint8_t*)0x7fff001fedf2 = t437;
    *(uint8_t*)0x7fff001fedf1 = t438;
    *(uint64_t*)0x7fff001fedf0 = v7571;

    // 0x1412b47ad: mov qword ptr [rbp - 0x48], r13
    *(uint64_t*)0x7fff001fede8 = v7642;

    // 0x1412b47cc: mov qword ptr [rbp - 0xc0], rdi
    *(uint64_t*)0x7fff001fed70 = v7660;

    // 0x1412b4823: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v7779;

    // 0x1412b482b: mov qword ptr [rbp - 0x68], rdx
    *(uint64_t*)0x7fff001fedc8 = v7797;

    // 0x1412b4835: mov qword ptr [rbp - 0x140], r10
    *(uint64_t*)0x7fff001fecf0 = v7766;

    // 0x1412b48ba: mov qword ptr [rbp - 0xd0], rdx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v7863;

    // 0x1412b4955: mov qword ptr [rbp - 0x98], rsi
    *(uint64_t*)0x7fff001fed98 = v8148;

    // 0x1412b4960: mov qword ptr [rbp - 0xb8], r14
    *(uint64_t*)0x7fff001fed78 = v8166;

    // 0x1412b4992: mov qword ptr [rbp - 0x80], rsi
    *(uint64_t*)0x7fff001fedb0 = v8240;

    // 0x1412b4a83: mov qword ptr [rbp - 0x50], rdx
    *(uint64_t*)0x7fff001fede0 = v8500;

    // 0x1412b4aeb: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2e = 0x65;
    *(uint8_t*)0x7fff001fee2d = 0xd8;
    *(uint8_t*)0x7fff001fee2c = 0x17;
    *(uint8_t*)0x7fff001fee2b = 0x81;
    *(uint8_t*)0x7fff001fee2a = 0xd8;
    *(uint8_t*)0x7fff001fee29 = 0x37;
    *(uint64_t*)0x7fff001fee28 = v8648;

    // 0x1412b4b08: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = t439;
    *(uint8_t*)0x7fff001fed2e = t440;
    *(uint8_t*)0x7fff001fed2d = t441;
    *(uint8_t*)0x7fff001fed2c = t442;
    *(uint8_t*)0x7fff001fed2b = t436;
    *(uint8_t*)0x7fff001fed2a = t437;
    *(uint8_t*)0x7fff001fed29 = t438;
    *(uint64_t*)0x7fff001fed28 = v8680;

    // 0x1412b4b3a: mov qword ptr [rbp - 0x88], rsi
    *(uint8_t*)0x7fff001fedaf = t443;
    *(uint8_t*)0x7fff001fedae = t444;
    *(uint8_t*)0x7fff001fedad = t445;
    *(uint8_t*)0x7fff001fedac = t446;
    *(uint8_t*)0x7fff001fedab = t447;
    *(uint8_t*)0x7fff001fedaa = t448;
    *(uint8_t*)0x7fff001feda9 = t449;
    *(uint64_t*)0x7fff001feda8 = v8736;

    // 0x1412b4b62: mov qword ptr [rbp - 0xa8], rdx
    *(uint8_t*)0x7fff001fed8f = t450;
    *(uint8_t*)0x7fff001fed8e = t451;
    *(uint8_t*)0x7fff001fed8d = t452;
    *(uint8_t*)0x7fff001fed8c = t453;
    *(uint8_t*)0x7fff001fed8b = t454;
    *(uint8_t*)0x7fff001fed8a = t455;
    *(uint8_t*)0x7fff001fed89 = t456;
    *(uint64_t*)0x7fff001fed88 = v8798;

    // 0x1412b4b79: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t457;
    *(uint8_t*)0x7fff001fedc6 = t458;
    *(uint8_t*)0x7fff001fedc5 = t459;
    *(uint8_t*)0x7fff001fedc4 = t460;
    *(uint8_t*)0x7fff001fedc3 = t461;
    *(uint8_t*)0x7fff001fedc2 = t462;
    *(uint8_t*)0x7fff001fedc1 = t463;
    *(uint64_t*)0x7fff001fedc0 = v8827;

    // 0x1412b4b9d: mov qword ptr [rbp - 0x110], rax
    *(uint64_t*)0x7fff001fed20 = v8876;

    // 0x1412b4bb8: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v8909;

    // 0x1412b4bc6: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v8938;

    // 0x1412b4c0c: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v9009;

    // 0x1412b4c53: mov qword ptr [rbp - 0x60], r10
    *(uint64_t*)0x7fff001fedd0 = v9099;

    // 0x1412b4c6f: mov qword ptr [rbp - 0x68], r11
    *(uint64_t*)0x7fff001fedc8 = v9123;

    // 0x1412b4ca7: mov qword ptr [rbp - 0x90], rcx
    *(uint64_t*)0x7fff001feda0 = v9182;

    // 0x1412b4cb2: mov qword ptr [rbp - 0x78], rdi
    *(uint64_t*)0x7fff001fedb8 = v9197;

    // 0x1412b4cd1: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v9230;

    // 0x1412b4ced: mov qword ptr [rbp - 0x100], rsi
    *(uint64_t*)0x7fff001fed30 = v9267;

    // 0x1412b4d15: mov qword ptr [rbp - 0x30], rsi
    *(uint64_t*)0x7fff001fee00 = v9320;

    // 0x1412b4d38: mov qword ptr [rbp - 0xf8], rax
    *(uint64_t*)0x7fff001fed38 = v9351;

    // 0x1412b4d46: mov qword ptr [rbp - 0x40], r14
    *(uint64_t*)0x7fff001fedf0 = v9374;

    // 0x1412b4d67: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v9415;

    // 0x1412b4d94: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v9472;

    // 0x1412b4db0: mov qword ptr [rbp - 0xe8], r15
    *(uint64_t*)0x7fff001fed48 = v9525;

    // 0x1412b4dcb: mov qword ptr [rbp - 0xf0], rax
    *(uint64_t*)0x7fff001fed40 = v9558;

    // 0x1412b4e07: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v9620;

    // 0x1412b4e0b: mov qword ptr [r12 + 8], rcx
    *(uint8_t*)0x7fff001fee4f = t464;
    *(uint8_t*)0x7fff001fee4e = t465;
    *(uint8_t*)0x7fff001fee4d = t466;
    *(uint8_t*)0x7fff001fee4c = t467;
    *(uint8_t*)0x7fff001fee4b = t468;
    *(uint8_t*)0x7fff001fee4a = t469;
    *(uint8_t*)0x7fff001fee49 = t470;
    *(uint64_t*)0x7fff001fee48 = v9610;

    // 0x1412b4e73: mov qword ptr [r12 + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t471;
    *(uint8_t*)0x7fff001fee76 = t472;
    *(uint8_t*)0x7fff001fee75 = t473;
    *(uint8_t*)0x7fff001fee74 = t474;
    *(uint8_t*)0x7fff001fee73 = t475;
    *(uint8_t*)0x7fff001fee72 = t476;
    *(uint8_t*)0x7fff001fee71 = t477;
    *(uint64_t*)0x7fff001fee70 = v9730;

    // 0x1412b4ec4: mov qword ptr [r12 + 0xe8], rsi
    *(uint8_t*)0x7fff001fef2f = t478;
    *(uint8_t*)0x7fff001fef2e = t479;
    *(uint8_t*)0x7fff001fef2d = t480;
    *(uint8_t*)0x7fff001fef2c = t481;
    *(uint8_t*)0x7fff001fef2b = t482;
    *(uint8_t*)0x7fff001fef2a = t483;
    *(uint8_t*)0x7fff001fef29 = t484;
    *(uint64_t*)0x7fff001fef28 = v9813;

    // 0x1412b4fa0: mov qword ptr [r12 + 0xf0], rcx
    *(uint64_t*)0x7fff001fef30 = v10088;

    // 0x1412b4fd2: mov qword ptr [r12 + 0x128], rcx
    *(uint64_t*)0x7fff001fef68 = v10130;

    // 0x1412b5039: mov qword ptr [r12 + 0x170], r8
    *(uint8_t*)0x7fff001fefb7 = t485;
    *(uint8_t*)0x7fff001fefb6 = t486;
    *(uint8_t*)0x7fff001fefb5 = t487;
    *(uint8_t*)0x7fff001fefb4 = t488;
    *(uint8_t*)0x7fff001fefb3 = t489;
    *(uint8_t*)0x7fff001fefb2 = t490;
    *(uint8_t*)0x7fff001fefb1 = t491;
    *(uint64_t*)0x7fff001fefb0 = v10217;

    // 0x1412b5098: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v10338;

    // 0x1401c2ae1: push rbp
    *(uint8_t*)0x7fff001fee37 = t492;
    *(uint8_t*)0x7fff001fee36 = t493;
    *(uint8_t*)0x7fff001fee35 = t494;
    *(uint8_t*)0x7fff001fee34 = t495;
    *(uint8_t*)0x7fff001fee33 = t496;
    *(uint8_t*)0x7fff001fee32 = t497;
    *(uint8_t*)0x7fff001fee31 = t498;
    *(uint64_t*)0x7fff001fee30 = v10461;

    // 0x1401c2af4: mov qword ptr [rbp - 0x188], rax
    *(uint8_t*)0x7fff001fecaf = t499;
    *(uint8_t*)0x7fff001fecae = t500;
    *(uint8_t*)0x7fff001fecad = t501;
    *(uint8_t*)0x7fff001fecac = t502;
    *(uint8_t*)0x7fff001fecab = t503;
    *(uint8_t*)0x7fff001fecaa = t504;
    *(uint8_t*)0x7fff001feca9 = t505;
    *(uint64_t*)0x7fff001feca8 = v10488;

    // 0x1401c2b36: cmp r13, rax
    *(bytes<0>*)<sym> = 0x7951bc6466c60923;

    // 0x1401c2b3c: mov qword ptr [rbp - 0x180], rdx
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint64_t*)0x7fff001fecb0 = v10557;

    // 0x1401c2b4f: cmp r13, rdx
    *(bytes<0>*)<sym> = 0x7951bc6466c60924;

    // 0x1401c2b58: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v10587;

    // 0x1401c2b70: cmp r13, rdx
    *(bytes<0>*)<sym> = 0xa51eae669591c9bc;

    // 0x1401c2b76: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v10621;

    // 0x1401c2b86: cmp r13, rdx
    *(bytes<0>*)<sym> = 0xa51eae669591c9bb;

    // 0x1401c2b8c: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v10651;

    // 0x1401c2b93: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v10664;

    // 0x1401c2b9e: mov qword ptr [rbp - 0x68], rsi
    *(uint8_t*)0x7fff001fedcf = t506;
    *(uint8_t*)0x7fff001fedce = t507;
    *(uint8_t*)0x7fff001fedcd = t508;
    *(uint8_t*)0x7fff001fedcc = t509;
    *(uint8_t*)0x7fff001fedcb = t510;
    *(uint8_t*)0x7fff001fedca = t511;
    *(uint8_t*)0x7fff001fedc9 = t512;
    *(uint64_t*)0x7fff001fedc8 = v10686;

    // 0x1401c2bae: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xcfb39a8e999bbda;

    // 0x1401c2bb4: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v10722;

    // 0x1401c2c28: mov qword ptr [rbp - 0x60], rcx
    *(uint64_t*)0x7fff001fedd0 = v10857;

    // 0x1401c2c30: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v10875;

    // 0x1401c2c41: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v10788;

    // 0x1401c2c67: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v10837;

    // 0x1401c2c7b: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v10977;

    // 0x1401c2cc2: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v11064;

    // 0x1401c2d47: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fedc7 = t513;
    *(uint8_t*)0x7fff001fedc6 = t514;
    *(uint8_t*)0x7fff001fedc5 = t515;
    *(uint8_t*)0x7fff001fedc4 = t516;
    *(uint8_t*)0x7fff001fedc3 = t517;
    *(uint8_t*)0x7fff001fedc2 = t518;
    *(uint8_t*)0x7fff001fedc1 = t519;
    *(uint64_t*)0x7fff001fedc0 = v11090;

    // 0x1401c2d70: mov qword ptr [rbp - 0x150], rax
    *(uint8_t*)0x7fff001fece7 = t520;
    *(uint8_t*)0x7fff001fece6 = t521;
    *(uint8_t*)0x7fff001fece5 = t522;
    *(uint8_t*)0x7fff001fece4 = t523;
    *(uint8_t*)0x7fff001fece3 = t524;
    *(uint8_t*)0x7fff001fece2 = t525;
    *(uint8_t*)0x7fff001fece1 = t526;
    *(uint64_t*)0x7fff001fece0 = v11175;

    // 0x1401c2e4f: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x60;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x4;
    *(uint64_t*)0x7fff001fed00 = v11396;

    // 0x1401c2e75: mov qword ptr [rbp - 0x128], rdx
    *(uint8_t*)0x7fff001fed0f = 0xb8;
    *(uint8_t*)0x7fff001fed0e = 0x8e;
    *(uint8_t*)0x7fff001fed0d = 0xf4;
    *(uint8_t*)0x7fff001fed0c = 0xf8;
    *(uint8_t*)0x7fff001fed0b = 0x57;
    *(uint8_t*)0x7fff001fed0a = 0x82;
    *(uint8_t*)0x7fff001fed09 = 0xf8;
    *(uint64_t*)0x7fff001fed08 = v11445;

    // 0x1401c2ed1: and edx, esi
    *(bytes<0>*)<sym> = t527;

    // 0x1401c2ed3: mov qword ptr [rbp - 0xa8], rdx
    *(uint8_t*)0x7fff001fed8f = t528;
    *(uint8_t*)0x7fff001fed8e = t529;
    *(uint8_t*)0x7fff001fed8d = t530;
    *(uint8_t*)0x7fff001fed8c = t531;
    *(uint8_t*)0x7fff001fed8b = t532;
    *(uint8_t*)0x7fff001fed8a = t533;
    *(uint8_t*)0x7fff001fed89 = t534;
    *(uint64_t*)0x7fff001fed88 = v11684;

    // 0x1401c2ef8: mov qword ptr [rbp - 0x90], r14
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v11743;

    // 0x1401c2f03: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v11761;

    // 0x1401c2f10: mov qword ptr [rbp - 0xb8], rdi
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v11776;

    // 0x1401c2f1e: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v11801;

    // 0x1401c2f46: mov qword ptr [rbp - 0x148], rax
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x7f;
    *(uint8_t*)0x7fff001fecec = 0xff;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x1f;
    *(uint8_t*)0x7fff001fece9 = 0xee;
    *(uint64_t*)0x7fff001fece8 = v11620;

    // 0x1401c2f55: mov qword ptr [rbp - 0x170], rdi
    *(uint8_t*)0x7fff001fecc7 = t535;
    *(uint8_t*)0x7fff001fecc6 = t536;
    *(uint8_t*)0x7fff001fecc5 = t537;
    *(uint8_t*)0x7fff001fecc4 = t538;
    *(uint8_t*)0x7fff001fecc3 = t539;
    *(uint8_t*)0x7fff001fecc2 = t540;
    *(uint8_t*)0x7fff001fecc1 = t541;
    *(uint64_t*)0x7fff001fecc0 = v11862;

    // 0x1401c2f5f: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = 0x3;
    *(uint8_t*)0x7fff001fed6e = 0x65;
    *(uint8_t*)0x7fff001fed6d = 0xd8;
    *(uint8_t*)0x7fff001fed6c = 0x17;
    *(uint8_t*)0x7fff001fed6b = 0x81;
    *(uint8_t*)0x7fff001fed6a = 0xd8;
    *(uint8_t*)0x7fff001fed69 = 0x37;
    *(uint64_t*)0x7fff001fed68 = v11877;

    // 0x1401c2f6a: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = t542;
    *(uint8_t*)0x7fff001fedf6 = t543;
    *(uint8_t*)0x7fff001fedf5 = t544;
    *(uint8_t*)0x7fff001fedf4 = t545;
    *(uint8_t*)0x7fff001fedf3 = t546;
    *(uint8_t*)0x7fff001fedf2 = t547;
    *(uint8_t*)0x7fff001fedf1 = t548;
    *(uint64_t*)0x7fff001fedf0 = v11890;

    // 0x1401c2f72: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = t549;
    *(uint8_t*)0x7fff001fed86 = t550;
    *(uint8_t*)0x7fff001fed85 = t551;
    *(uint8_t*)0x7fff001fed84 = t552;
    *(uint8_t*)0x7fff001fed83 = t553;
    *(uint8_t*)0x7fff001fed82 = t554;
    *(uint8_t*)0x7fff001fed81 = t555;
    *(uint64_t*)0x7fff001fed80 = v11903;

    // 0x1401c2f87: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x1;
    *(uint8_t*)0x7fff001fed9b = 0x40;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x3d;
    *(uint64_t*)0x7fff001fed98 = v11918;

    // 0x1401c2f95: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = t556;
    *(uint8_t*)0x7fff001fecf6 = t557;
    *(uint8_t*)0x7fff001fecf5 = t558;
    *(uint8_t*)0x7fff001fecf4 = t559;
    *(uint8_t*)0x7fff001fecf3 = t560;
    *(uint8_t*)0x7fff001fecf2 = t561;
    *(uint8_t*)0x7fff001fecf1 = t562;
    *(uint64_t*)0x7fff001fecf0 = v11931;

    // 0x1401c2fa3: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = t563;
    *(uint8_t*)0x7fff001fed76 = t564;
    *(uint8_t*)0x7fff001fed75 = t565;
    *(uint8_t*)0x7fff001fed74 = t566;
    *(uint8_t*)0x7fff001fed73 = t567;
    *(uint8_t*)0x7fff001fed72 = t568;
    *(uint8_t*)0x7fff001fed71 = t569;
    *(uint64_t*)0x7fff001fed70 = v11944;

    // 0x1401c2fb8: mov qword ptr [rbp - 0x160], rcx
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v11959;

    // 0x1401c2fc6: mov qword ptr [rbp - 0x168], rcx
    *(uint8_t*)0x7fff001feccf = t570;
    *(uint8_t*)0x7fff001fecce = t571;
    *(uint8_t*)0x7fff001feccd = t572;
    *(uint8_t*)0x7fff001feccc = t573;
    *(uint8_t*)0x7fff001feccb = t574;
    *(uint8_t*)0x7fff001fecca = t575;
    *(uint8_t*)0x7fff001fecc9 = t576;
    *(uint64_t*)0x7fff001fecc8 = v11972;

    // 0x1401c2fd4: mov qword ptr [rbp - 0x178], rcx
    *(uint8_t*)0x7fff001fecbf = t577;
    *(uint8_t*)0x7fff001fecbe = t578;
    *(uint8_t*)0x7fff001fecbd = t579;
    *(uint8_t*)0x7fff001fecbc = t580;
    *(uint8_t*)0x7fff001fecbb = t581;
    *(uint8_t*)0x7fff001fecba = t582;
    *(uint8_t*)0x7fff001fecb9 = t583;
    *(uint64_t*)0x7fff001fecb8 = v11985;

    // 0x1401c3025: mov qword ptr [rbp - 0x120], r11
    *(uint8_t*)0x7fff001fed17 = t584;
    *(uint8_t*)0x7fff001fed16 = t585;
    *(uint8_t*)0x7fff001fed15 = t586;
    *(uint8_t*)0x7fff001fed14 = t587;
    *(uint8_t*)0x7fff001fed13 = t588;
    *(uint8_t*)0x7fff001fed12 = t589;
    *(uint8_t*)0x7fff001fed11 = t590;
    *(uint64_t*)0x7fff001fed10 = v11957;

    // 0x1401c3036: mov dword ptr [rbp - 0x68], edx
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x7;
    *(uint32_t*)0x7fff001fedc8 = 0x7c0;

    // 0x1401c3041: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0xff;
    *(uint8_t*)0x7fff001fecfa = 0xff;
    *(uint8_t*)0x7fff001fecf9 = 0xf9;
    *(uint64_t*)0x7fff001fecf8 = v12087;

    // 0x1401c3062: mov dword ptr [rbp - 0x9c], edx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x1f;
    *(uint8_t*)0x7fff001fed95 = 0xf9;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint32_t*)0x7fff001fed94 = 0x1ff900;

    // 0x1401c3074: cmp al, 0x11
    *(bytes<0>*)<sym> = 0xf8;

    // 0x1401c3081: cmp r8b, dil
    *(bytes<0>*)<sym> = 0xe2;

    // 0x1401c3086: cmp r8b, 0x17
    *(bytes<0>*)<sym> = 0xe9;

    // 0x1401c3098: mov byte ptr [rbp - 1], al
    *(uint8_t*)0x7fff001fee2f = 0x3e;

    // 0x1401c30d2: mov qword ptr [rbp - 0x158], r15
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x7f;
    *(uint8_t*)0x7fff001fecdc = 0xff;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x1f;
    *(uint8_t*)0x7fff001fecd9 = 0xf0;
    *(uint64_t*)0x7fff001fecd8 = v11916;

    // 0x1401c3156: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v12440;

    // 0x1401c324b: mov qword ptr [rbp - 0x30], r10
    *(uint8_t*)0x7fff001fee07 = 0x37;
    *(uint8_t*)0x7fff001fee06 = 0x9a;
    *(uint8_t*)0x7fff001fee05 = 0x18;
    *(uint8_t*)0x7fff001fee04 = 0xda;
    *(uint8_t*)0x7fff001fee03 = 0xbe;
    *(uint8_t*)0x7fff001fee02 = 0x25;
    *(uint8_t*)0x7fff001fee01 = 0x36;
    *(uint64_t*)0x7fff001fee00 = v12697;

    // 0x1401c3264: mov qword ptr [rbp - 0x10], r10
    *(uint64_t*)0x7fff001fee20 = v12727;

    // 0x1401c3277: mov dword ptr [rcx + r14], r8d
    *(uint8_t*)0x7fff001fed63 = 0xda;
    *(uint8_t*)0x7fff001fed62 = 0xd8;
    *(uint8_t*)0x7fff001fed61 = 0xb2;
    *(uint32_t*)0x7fff001fed60 = 0xdad8b2b6;

    // 0x1401c32c3: cmp rcx, r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1401c32cb: cmp r9, r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1401c32d9: mov qword ptr [rbp - 0x118], r8
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v12892;

    // 0x1401c32e0: mov qword ptr [r15 + rax], r8
    *(uint8_t*)0x7fff001ff027 = 0x0;
    *(uint8_t*)0x7fff001ff026 = 0x0;
    *(uint8_t*)0x7fff001ff025 = 0x0;
    *(uint8_t*)0x7fff001ff024 = 0x0;
    *(uint8_t*)0x7fff001ff023 = 0x0;
    *(uint8_t*)0x7fff001ff022 = 0x0;
    *(uint8_t*)0x7fff001ff021 = 0x0;
    *(uint64_t*)0x7fff001ff020 = v12892;

    // 0x1401c32e8: mov qword ptr [r11 + rax], rsi
    *(uint8_t*)0x7fff001ff067 = 0x0;
    *(uint8_t*)0x7fff001ff066 = 0x0;
    *(uint8_t*)0x7fff001ff065 = 0x0;
    *(uint8_t*)0x7fff001ff064 = 0x0;
    *(uint8_t*)0x7fff001ff063 = 0x0;
    *(uint8_t*)0x7fff001ff062 = 0x0;
    *(uint8_t*)0x7fff001ff061 = 0x0;
    *(uint64_t*)0x7fff001ff060 = v12717;

    // 0x1401c3324: mov qword ptr [rbp - 0x110], r10
    *(uint8_t*)0x7fff001fed27 = 0x15;
    *(uint8_t*)0x7fff001fed26 = 0xd8;
    *(uint8_t*)0x7fff001fed25 = 0xb7;
    *(uint8_t*)0x7fff001fed24 = 0x1a;
    *(uint8_t*)0x7fff001fed23 = 0x5f;
    *(uint8_t*)0x7fff001fed22 = 0x8b;
    *(uint8_t*)0x7fff001fed21 = 0x18;
    *(uint64_t*)0x7fff001fed20 = v12960;

    // 0x1401c337e: mov qword ptr [rbp - 0x10], r10
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v13105;

    // 0x1401c3382: mov qword ptr [rbp - 0x78], r13
    *(uint8_t*)0x7fff001fedbf = 0xfe;
    *(uint8_t*)0x7fff001fedbe = 0xf2;
    *(uint8_t*)0x7fff001fedbd = 0x41;
    *(uint8_t*)0x7fff001fedbc = 0x35;
    *(uint8_t*)0x7fff001fedbb = 0x11;
    *(uint8_t*)0x7fff001fedba = 0xcb;
    *(uint8_t*)0x7fff001fedb9 = 0xe6;
    *(uint64_t*)0x7fff001fedb8 = v10501;

    // 0x1401c33a2: mov qword ptr [rbp - 0x108], r8
    *(uint8_t*)0x7fff001fed2f = t591;
    *(uint8_t*)0x7fff001fed2e = t592;
    *(uint8_t*)0x7fff001fed2d = t593;
    *(uint8_t*)0x7fff001fed2c = t594;
    *(uint8_t*)0x7fff001fed2b = t595;
    *(uint8_t*)0x7fff001fed2a = t596;
    *(uint8_t*)0x7fff001fed29 = t597;
    *(uint64_t*)0x7fff001fed28 = v13149;

    // 0x1401c33ac: mov qword ptr [rbp - 0xf0], rdi
    *(uint8_t*)0x7fff001fed47 = 0x4a;
    *(uint8_t*)0x7fff001fed46 = 0x17;
    *(uint8_t*)0x7fff001fed45 = 0xc7;
    *(uint8_t*)0x7fff001fed44 = 0xe3;
    *(uint8_t*)0x7fff001fed43 = 0x54;
    *(uint8_t*)0x7fff001fed42 = 0x90;
    *(uint8_t*)0x7fff001fed41 = 0x91;
    *(uint64_t*)0x7fff001fed40 = v13140;

    // 0x1401c33b9: mov qword ptr [rbp - 0x48], rdi
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v13183;

    // 0x1401c33c4: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v13203;

    // 0x1401c33cc: mov qword ptr [rbp - 0x60], r10
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v13221;

    // 0x1401c33e5: mov qword ptr [rbp - 0x100], r10
    *(uint8_t*)0x7fff001fed37 = t598;
    *(uint8_t*)0x7fff001fed36 = t599;
    *(uint8_t*)0x7fff001fed35 = t600;
    *(uint8_t*)0x7fff001fed34 = t601;
    *(uint8_t*)0x7fff001fed33 = t602;
    *(uint8_t*)0x7fff001fed32 = t603;
    *(uint8_t*)0x7fff001fed31 = t604;
    *(uint64_t*)0x7fff001fed30 = v13250;

    // 0x1401c34c6: mov qword ptr [rbp - 0xe8], r14
    *(uint8_t*)0x7fff001fed4f = t605;
    *(uint8_t*)0x7fff001fed4e = t606;
    *(uint8_t*)0x7fff001fed4d = t607;
    *(uint8_t*)0x7fff001fed4c = t608;
    *(uint8_t*)0x7fff001fed4b = t609;
    *(uint8_t*)0x7fff001fed4a = t610;
    *(uint8_t*)0x7fff001fed49 = t611;
    *(uint64_t*)0x7fff001fed48 = v13505;

    // 0x1401c34d0: mov qword ptr [rbp - 0xe0], r14
    *(uint8_t*)0x7fff001fed57 = t612;
    *(uint8_t*)0x7fff001fed56 = t613;
    *(uint8_t*)0x7fff001fed55 = t614;
    *(uint8_t*)0x7fff001fed54 = t615;
    *(uint8_t*)0x7fff001fed53 = t616;
    *(uint8_t*)0x7fff001fed52 = t617;
    *(uint8_t*)0x7fff001fed51 = t618;
    *(uint64_t*)0x7fff001fed50 = v13524;

    // 0x1401c34da: mov qword ptr [rbp - 0xf8], rsi
    *(uint8_t*)0x7fff001fed3f = t619;
    *(uint8_t*)0x7fff001fed3e = t620;
    *(uint8_t*)0x7fff001fed3d = t621;
    *(uint8_t*)0x7fff001fed3c = t622;
    *(uint8_t*)0x7fff001fed3b = t623;
    *(uint8_t*)0x7fff001fed3a = t624;
    *(uint8_t*)0x7fff001fed39 = t625;
    *(uint64_t*)0x7fff001fed38 = v13543;

    // 0x1401c34e4: mov qword ptr [rbp - 0x50], rbx
    *(uint8_t*)0x7fff001fede7 = 0xf0;
    *(uint8_t*)0x7fff001fede6 = 0xc4;
    *(uint8_t*)0x7fff001fede5 = 0xa9;
    *(uint8_t*)0x7fff001fede4 = 0x37;
    *(uint8_t*)0x7fff001fede3 = 0xd8;
    *(uint8_t*)0x7fff001fede2 = 0xb;
    *(uint8_t*)0x7fff001fede1 = 0x8d;
    *(uint64_t*)0x7fff001fede0 = v13562;

    // 0x1401c353d: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x3a6374a93b9771e;

    // 0x1401c3572: mov qword ptr [rcx + r12], rax
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x8;
    *(uint8_t*)0x7fff001ff009 = 0x28;
    *(uint64_t*)0x7fff001ff008 = v13068;

    // 0x1401c3579: mov qword ptr [rbp - 0x20], rbx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v13738;

    // 0x1401c3588: mov qword ptr [rbp - 0x58], r11
    *(uint8_t*)0x7fff001feddf = 0xe5;
    *(uint8_t*)0x7fff001fedde = 0x36;
    *(uint8_t*)0x7fff001feddd = 0x55;
    *(uint8_t*)0x7fff001feddc = 0x97;
    *(uint8_t*)0x7fff001feddb = 0xc;
    *(uint8_t*)0x7fff001fedda = 0x2b;
    *(uint8_t*)0x7fff001fedd9 = 0x41;
    *(uint64_t*)0x7fff001fedd8 = v13767;

    // 0x1401c359e: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v13800;

    // 0x1401c3630: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = t626;
    *(uint8_t*)0x7fff001fedf6 = t627;
    *(uint8_t*)0x7fff001fedf5 = t628;
    *(uint8_t*)0x7fff001fedf4 = t629;
    *(uint8_t*)0x7fff001fedf3 = t630;
    *(uint8_t*)0x7fff001fedf2 = t631;
    *(uint8_t*)0x7fff001fedf1 = t632;
    *(uint64_t*)0x7fff001fedf0 = v13928;

    // 0x1401c3664: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t633;
    *(uint8_t*)0x7fff001fedc6 = t634;
    *(uint8_t*)0x7fff001fedc5 = t635;
    *(uint8_t*)0x7fff001fedc4 = t636;
    *(uint8_t*)0x7fff001fedc3 = t637;
    *(uint8_t*)0x7fff001fedc2 = t638;
    *(uint8_t*)0x7fff001fedc1 = t639;
    *(uint64_t*)0x7fff001fedc0 = v13996;

    // 0x1401c372f: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t640;
    *(uint8_t*)0x7fff001fee0e = t641;
    *(uint8_t*)0x7fff001fee0d = t642;
    *(uint8_t*)0x7fff001fee0c = t643;
    *(uint8_t*)0x7fff001fee0b = t644;
    *(uint8_t*)0x7fff001fee0a = t645;
    *(uint8_t*)0x7fff001fee09 = t646;
    *(uint64_t*)0x7fff001fee08 = v14220;

    // 0x1401c3910: cmp dword ptr [rbp - 0x138], r8d
    *(bytes<0>*)<sym> = 0xf8;

    // 0x1401c3922: mov qword ptr [r15], r9
    *(uint8_t*)0x7fff001fee47 = t647;
    *(uint8_t*)0x7fff001fee46 = t648;
    *(uint8_t*)0x7fff001fee45 = t649;
    *(uint8_t*)0x7fff001fee44 = t650;
    *(uint8_t*)0x7fff001fee43 = t651;
    *(uint8_t*)0x7fff001fee42 = t652;
    *(uint8_t*)0x7fff001fee41 = t653;
    *(uint64_t*)0x7fff001fee40 = v14856;

    // 0x1401c3925: mov qword ptr [r15 + 8], rdi
    *(uint8_t*)0x7fff001fee4f = t654;
    *(uint8_t*)0x7fff001fee4e = t655;
    *(uint8_t*)0x7fff001fee4d = t656;
    *(uint8_t*)0x7fff001fee4c = t657;
    *(uint8_t*)0x7fff001fee4b = t658;
    *(uint8_t*)0x7fff001fee4a = t659;
    *(uint8_t*)0x7fff001fee49 = t660;
    *(uint64_t*)0x7fff001fee48 = v14518;

    // 0x1401c3929: mov qword ptr [r15 + 0x30], r11
    *(uint8_t*)0x7fff001fee77 = t661;
    *(uint8_t*)0x7fff001fee76 = t662;
    *(uint8_t*)0x7fff001fee75 = t663;
    *(uint8_t*)0x7fff001fee74 = t664;
    *(uint8_t*)0x7fff001fee73 = t665;
    *(uint8_t*)0x7fff001fee72 = t666;
    *(uint8_t*)0x7fff001fee71 = t667;
    *(uint64_t*)0x7fff001fee70 = v14626;

    // 0x1401c392d: mov qword ptr [r15 + 0x88], rbx
    *(uint8_t*)0x7fff001feecf = t668;
    *(uint8_t*)0x7fff001feece = t669;
    *(uint8_t*)0x7fff001feecd = t670;
    *(uint8_t*)0x7fff001feecc = t671;
    *(uint8_t*)0x7fff001feecb = t672;
    *(uint8_t*)0x7fff001feeca = t673;
    *(uint8_t*)0x7fff001feec9 = t674;
    *(uint64_t*)0x7fff001feec8 = v14681;

    // 0x1401c3938: mov qword ptr [r15 + 0xe8], rcx
    *(uint8_t*)0x7fff001fef2f = t675;
    *(uint8_t*)0x7fff001fef2e = t676;
    *(uint8_t*)0x7fff001fef2d = t677;
    *(uint8_t*)0x7fff001fef2c = t678;
    *(uint8_t*)0x7fff001fef2b = t679;
    *(uint8_t*)0x7fff001fef2a = t680;
    *(uint8_t*)0x7fff001fef29 = t681;
    *(uint64_t*)0x7fff001fef28 = v14791;

    // 0x1401c3a0f: mov qword ptr [r15 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v15214;

    // 0x1401c3a54: mov qword ptr [r15 + 0x100], rcx
    *(uint8_t*)0x7fff001fef47 = t682;
    *(uint8_t*)0x7fff001fef46 = t683;
    *(uint8_t*)0x7fff001fef45 = t684;
    *(uint8_t*)0x7fff001fef44 = t685;
    *(uint8_t*)0x7fff001fef43 = t686;
    *(uint8_t*)0x7fff001fef42 = t687;
    *(uint8_t*)0x7fff001fef41 = t688;
    *(uint64_t*)0x7fff001fef40 = v15276;

    // 0x1401c3ac6: mov qword ptr [r15 + 0x128], rdx
    *(uint8_t*)0x7fff001fef6f = t689;
    *(uint8_t*)0x7fff001fef6e = t690;
    *(uint8_t*)0x7fff001fef6d = t691;
    *(uint8_t*)0x7fff001fef6c = t692;
    *(uint8_t*)0x7fff001fef6b = t693;
    *(uint8_t*)0x7fff001fef6a = t694;
    *(uint8_t*)0x7fff001fef69 = t695;
    *(uint64_t*)0x7fff001fef68 = v15391;

    // 0x1401c3af1: mov qword ptr [r15 + 0x150], rcx
    *(uint8_t*)0x7fff001fef97 = t696;
    *(uint8_t*)0x7fff001fef96 = t697;
    *(uint8_t*)0x7fff001fef95 = t698;
    *(uint8_t*)0x7fff001fef94 = t699;
    *(uint8_t*)0x7fff001fef93 = t700;
    *(uint8_t*)0x7fff001fef92 = t701;
    *(uint8_t*)0x7fff001fef91 = t702;
    *(uint64_t*)0x7fff001fef90 = v15456;

    // 0x1401c3aff: mov qword ptr [r15 + 0x158], rax
    *(uint8_t*)0x7fff001fef9f = t703;
    *(uint8_t*)0x7fff001fef9e = t704;
    *(uint8_t*)0x7fff001fef9d = t705;
    *(uint8_t*)0x7fff001fef9c = t706;
    *(uint8_t*)0x7fff001fef9b = t707;
    *(uint8_t*)0x7fff001fef9a = t708;
    *(uint8_t*)0x7fff001fef99 = t709;
    *(uint64_t*)0x7fff001fef98 = v15475;

    // 0x1401c3be7: mov qword ptr [r15 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t710;
    *(uint8_t*)0x7fff001fefb6 = t711;
    *(uint8_t*)0x7fff001fefb5 = t712;
    *(uint8_t*)0x7fff001fefb4 = t713;
    *(uint8_t*)0x7fff001fefb3 = t714;
    *(uint8_t*)0x7fff001fefb2 = t715;
    *(uint8_t*)0x7fff001fefb1 = t716;
    *(uint64_t*)0x7fff001fefb0 = v15757;

    // 0x1401c3c6b: mov qword ptr [r15 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t717;
    *(uint8_t*)0x7fff001fefde = t718;
    *(uint8_t*)0x7fff001fefdd = t719;
    *(uint8_t*)0x7fff001fefdc = t720;
    *(uint8_t*)0x7fff001fefdb = t721;
    *(uint8_t*)0x7fff001fefda = t722;
    *(uint8_t*)0x7fff001fefd9 = t723;
    *(uint64_t*)0x7fff001fefd8 = v15906;

    // 0x1403bacdb: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3b;
    *(uint8_t*)0x7fff001fee39 = 0xac;
    *(uint64_t*)0x7fff001fee38 = 0x1403bace0;

    // 0x1403bace8: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3b;
    *(uint8_t*)0x7fff001feff9 = 0xac;
    *(uint64_t*)0x7fff001feff8 = 0x1403bacec;

    // 0x1400828d6: push r15
    *(uint8_t*)0x7fff001feff7 = t724;
    *(uint8_t*)0x7fff001feff6 = t725;
    *(uint8_t*)0x7fff001feff5 = t726;
    *(uint8_t*)0x7fff001feff4 = t727;
    *(uint8_t*)0x7fff001feff3 = t728;
    *(uint8_t*)0x7fff001feff2 = t729;
    *(uint8_t*)0x7fff001feff1 = t730;
    *(uint64_t*)0x7fff001feff0 = v16187;

    // 0x1400828d8: push r14
    *(uint8_t*)0x7fff001fefef = t731;
    *(uint8_t*)0x7fff001fefee = t732;
    *(uint8_t*)0x7fff001fefed = t733;
    *(uint8_t*)0x7fff001fefec = t734;
    *(uint8_t*)0x7fff001fefeb = t735;
    *(uint8_t*)0x7fff001fefea = t736;
    *(uint8_t*)0x7fff001fefe9 = t737;
    *(uint64_t*)0x7fff001fefe8 = v16163;

    // 0x1400828da: push r13
    *(uint8_t*)0x7fff001fefe7 = t738;
    *(uint8_t*)0x7fff001fefe6 = t739;
    *(uint8_t*)0x7fff001fefe5 = t740;
    *(uint8_t*)0x7fff001fefe4 = t741;
    *(uint8_t*)0x7fff001fefe3 = t742;
    *(uint8_t*)0x7fff001fefe2 = t743;
    *(uint8_t*)0x7fff001fefe1 = t744;
    *(uint64_t*)0x7fff001fefe0 = v16185;

    // 0x1400828dc: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v16161;

    // 0x1400828de: push rsi
    *(uint8_t*)0x7fff001fefd7 = t745;
    *(uint8_t*)0x7fff001fefd6 = t746;
    *(uint8_t*)0x7fff001fefd5 = t747;
    *(uint8_t*)0x7fff001fefd4 = t748;
    *(uint8_t*)0x7fff001fefd3 = t749;
    *(uint8_t*)0x7fff001fefd2 = t750;
    *(uint8_t*)0x7fff001fefd1 = t751;
    *(uint64_t*)0x7fff001fefd0 = v16171;

    // 0x1400828df: push rdi
    *(uint8_t*)0x7fff001fefcf = t752;
    *(uint8_t*)0x7fff001fefce = t753;
    *(uint8_t*)0x7fff001fefcd = t754;
    *(uint8_t*)0x7fff001fefcc = t755;
    *(uint8_t*)0x7fff001fefcb = t756;
    *(uint8_t*)0x7fff001fefca = t757;
    *(uint8_t*)0x7fff001fefc9 = t758;
    *(uint64_t*)0x7fff001fefc8 = v16203;

    // 0x1400828e0: push rbp
    *(uint8_t*)0x7fff001fefc7 = t759;
    *(uint8_t*)0x7fff001fefc6 = t760;
    *(uint8_t*)0x7fff001fefc5 = t761;
    *(uint8_t*)0x7fff001fefc4 = t762;
    *(uint8_t*)0x7fff001fefc3 = t763;
    *(uint8_t*)0x7fff001fefc2 = t764;
    *(uint8_t*)0x7fff001fefc1 = t765;
    *(uint64_t*)0x7fff001fefc0 = v16193;

    // 0x1400828e1: push rbx
    *(uint8_t*)0x7fff001fefbf = t766;
    *(uint8_t*)0x7fff001fefbe = t767;
    *(uint8_t*)0x7fff001fefbd = t768;
    *(uint8_t*)0x7fff001fefbc = t769;
    *(uint8_t*)0x7fff001fefbb = t770;
    *(uint8_t*)0x7fff001fefba = t771;
    *(uint8_t*)0x7fff001fefb9 = t772;
    *(uint64_t*)0x7fff001fefb8 = v16201;

    // 0x1400828e6: mov r13d, r9d
    *(bytes<0>*)<sym> = t773;

    // 0x1400828ec: mov byte ptr [rsp + 0x3e], dl
    *(uint8_t*)0x7fff001fefae = t774;
    *(uint8_t*)0x7fff001fefae = t774;

    // 0x140082950: imul ebx, r12d, 0x3ac6
    *(bytes<0>*)<sym> = t775;

    // 0x140082957: xor ebx, 0x5c32
    *(bytes<0>*)<sym> = t776;

    // 0x14008295d: imul r14d, r12d, 0x3d85
    *(bytes<0>*)<sym> = t777;

    // 0x140082964: xor r14d, 0x970f
    *(bytes<0>*)<sym> = t778;

    // 0x140082994: mov qword ptr [rsp + 0x30], rcx
    *(uint8_t*)0x7fff001fefa7 = t779;
    *(uint8_t*)0x7fff001fefa6 = t780;
    *(uint8_t*)0x7fff001fefa5 = t781;
    *(uint8_t*)0x7fff001fefa4 = t782;
    *(uint8_t*)0x7fff001fefa3 = t783;
    *(uint8_t*)0x7fff001fefa2 = t784;
    *(uint8_t*)0x7fff001fefa1 = t785;
    *(uint64_t*)0x7fff001fefa0 = v16468;

    // 0x140082999: mov word ptr [rsp + 0x28], bx
    *(uint8_t*)0x7fff001fef99 = t786;
    *(uint16_t*)0x7fff001fef98 = t787;

    // 0x14008299e: mov qword ptr [rsp + 0x20], rax
    *(uint8_t*)0x7fff001fef97 = t788;
    *(uint8_t*)0x7fff001fef96 = t789;
    *(uint8_t*)0x7fff001fef95 = t790;
    *(uint8_t*)0x7fff001fef94 = t791;
    *(uint8_t*)0x7fff001fef93 = t792;
    *(uint8_t*)0x7fff001fef92 = t793;
    *(uint8_t*)0x7fff001fef91 = t794;
    *(uint64_t*)0x7fff001fef90 = v16461;

    // 0x1400829ab: mov byte ptr [rsp + 0x3f], dl
    *(uint8_t*)0x7fff001fefaf = 0x0;

    // 0x1400829b2: call r10
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x1;
    *(uint8_t*)0x7fff001fef6b = 0x40;
    *(uint8_t*)0x7fff001fef6a = 0x8;
    *(uint8_t*)0x7fff001fef69 = 0x29;
    *(uint64_t*)0x7fff001fef68 = 0x1400829b5;

    // 0xa802b86bb16687f7: add byte ptr [rax], al
    *(uint8_t*)0x9f99cafc = t795;
    *(uint8_t*)0x9f99cafc = t795;

    // 0xa802b86bb16687f9: add byte ptr [rax], al
    *(uint8_t*)0x9f99cafc = t796;
    *(uint8_t*)0x9f99cafc = t796;

    // 0xa802b86bb16687fb: add byte ptr [rax], al
    *(uint8_t*)0x9f99cafc = t797;
    *(uint8_t*)0x9f99cafc = t797;

    // 0xa802b86bb16687fd: add byte ptr [rax], al
    *(uint8_t*)0x9f99cafc = t798;
    *(uint8_t*)0x9f99cafc = t798;

    // 0xa802b86bb16687ff: add byte ptr [rax], al
    *(uint8_t*)0x9f99cafc = t799;
    *(uint8_t*)0x9f99cafc = t799;

    // 0xa802b86bb1668801: add byte ptr [rax], al
    *(uint8_t*)0x9f99cafc = t800;
    *(uint8_t*)0x9f99cafc = t800;

    // 0xa802b86bb1668803: add byte ptr [rax], al
    *(uint8_t*)0x9f99cafc = t801;
    *(uint8_t*)0x9f99cafc = t801;

    // 0xa802b86bb1668805: add byte ptr [rax], al
    *(uint8_t*)0x9f99cafc = t802;
    *(uint8_t*)0x9f99cafc = t802;

    // 0xa802b86bb1668807: add byte ptr [rax], al
    *(uint8_t*)0x9f99cafc = t803;
    *(uint8_t*)0x9f99cafc = t803;

    // 0xa802b86bb1668809: add byte ptr [rax], al
    *(uint8_t*)0x9f99cafc = t804;
    *(uint8_t*)0x9f99cafc = t804;

    // 0xa802b86bb166880b: add byte ptr [rax], al
    *(uint8_t*)0x9f99cafc = t805;
    *(uint8_t*)0x9f99cafc = t805;

    // 0xa802b86bb166880d: add byte ptr [rax], al
    *(uint8_t*)0x9f99cafc = t806;
    *(uint8_t*)0x9f99cafc = t806;

    // 0xa802b86bb166880f: add byte ptr [rax], al
    *(uint8_t*)0x9f99cafc = t807;
    *(uint8_t*)0x9f99cafc = t807;

    // 0xa802b86bb1668811: add byte ptr [rax], al
    *(uint8_t*)0x9f99cafc = t808;
    *(uint8_t*)0x9f99cafc = t808;

    // 0xa802b86bb1668813: add byte ptr [rax], al
    *(uint8_t*)0x9f99cafc = t809;
    *(uint8_t*)0x9f99cafc = t809;

    // 0xa802b86bb1668815: add byte ptr [rax], al
    *(uint8_t*)0x9f99cafc = t810;
    *(uint8_t*)0x9f99cafc = t810;

    // 0xa802b86bb1668817: add byte ptr [rax], al
    *(uint8_t*)0x9f99cafc = t811;
    *(uint8_t*)0x9f99cafc = t811;

    // 0xa802b86bb1668819: add byte ptr [rax], al
    *(uint8_t*)0x9f99cafc = t812;
    *(uint8_t*)0x9f99cafc = t812;

    // 0xa802b86bb166881b: add byte ptr [rax], al
    *(uint8_t*)0x9f99cafc = t813;
    *(uint8_t*)0x9f99cafc = t813;

    // 0xa802b86bb166881d: add byte ptr [rax], al
    *(uint8_t*)0x9f99cafc = t814;
    *(uint8_t*)0x9f99cafc = t814;

    // 0xa802b86bb166881f: add byte ptr [rax], al
    *(uint8_t*)0x9f99cafc = t815;
    *(uint8_t*)0x9f99cafc = t815;

    // 0xa802b86bb1668821: add byte ptr [rax], al
    *(uint8_t*)0x9f99cafc = t816;
    *(uint8_t*)0x9f99cafc = t816;

    // 0xa802b86bb1668823: add byte ptr [rax], al
    *(uint8_t*)0x9f99cafc = t817;
    *(uint8_t*)0x9f99cafc = t817;

    // 0xa802b86bb1668825: add byte ptr [rax], al
    *(uint8_t*)0x9f99cafc = t818;
    *(uint8_t*)0x9f99cafc = t818;

    // 0xa802b86bb1668827: add byte ptr [rax], al
    *(uint8_t*)0x9f99cafc = t819;
    *(uint8_t*)0x9f99cafc = t819;

    // 0xa802b86bb1668829: add byte ptr [rax], al
    *(uint8_t*)0x9f99cafc = t820;
    *(uint8_t*)0x9f99cafc = t820;

    // 0xa802b86bb166882b: add byte ptr [rax], al
    *(uint8_t*)0x9f99cafc = t821;
    *(uint8_t*)0x9f99cafc = t821;

    // 0xa802b86bb166882d: add byte ptr [rax], al
    *(uint8_t*)0x9f99cafc = t822;
    *(uint8_t*)0x9f99cafc = t822;

    // 0xa802b86bb166882f: add byte ptr [rax], al
    *(uint8_t*)0x9f99cafc = t823;
    *(uint8_t*)0x9f99cafc = t823;

    // 0xa802b86bb1668831: add byte ptr [rax], al
    *(uint8_t*)0x9f99cafc = t824;
    *(uint8_t*)0x9f99cafc = t824;

    // 0xa802b86bb1668833: add byte ptr [rax], al
    *(uint8_t*)0x9f99cafc = t825;
    *(uint8_t*)0x9f99cafc = t825;

    // 0xa802b86bb1668835: add byte ptr [rax], al
    *(uint8_t*)0x9f99cafc = t826;
    *(uint8_t*)0x9f99cafc = t826;

    // 0xa802b86bb1668837: add byte ptr [rax], al
    *(uint8_t*)0x9f99cafc = t827;
    *(uint8_t*)0x9f99cafc = t827;

    // 0xa802b86bb1668839: add byte ptr [rax], al
    *(uint8_t*)0x9f99cafc = t828;
    *(uint8_t*)0x9f99cafc = t828;

    // 0xa802b86bb166883b: add byte ptr [rax], al
    *(uint8_t*)0x9f99cafc = t829;
    *(uint8_t*)0x9f99cafc = t829;

    // 0xa802b86bb166883d: add byte ptr [rax], al
    *(uint8_t*)0x9f99cafc = t830;
    *(uint8_t*)0x9f99cafc = t830;

    // 0xa802b86bb166883f: add byte ptr [rax], al
    *(uint8_t*)0x9f99cafc = t831;
    *(uint8_t*)0x9f99cafc = t831;

    // 0xa802b86bb1668841: add byte ptr [rax], al
    *(uint8_t*)0x9f99cafc = t832;
    *(uint8_t*)0x9f99cafc = t832;

    // 0xa802b86bb1668843: add byte ptr [rax], al
    *(uint8_t*)0x9f99cafc = t833;
    *(uint8_t*)0x9f99cafc = t833;

    // 0xa802b86bb1668845: add byte ptr [rax], al
    *(uint8_t*)0x9f99cafc = t834;
    *(uint8_t*)0x9f99cafc = t834;

    // 0xa802b86bb1668847: add byte ptr [rax], al
    *(uint8_t*)0x9f99cafc = t835;
    *(uint8_t*)0x9f99cafc = t835;
```
