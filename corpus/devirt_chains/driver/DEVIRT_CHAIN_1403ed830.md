# Devirtualized pseudocode — chain driver_1403ed830

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403ed830` |
| seed | `0x8d69f2f700174edd` |
| insns_emulated | `4000` |
| expected_insns | `1133` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x15ea` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1067 |
| raw mem_writes | 6830 |
| stmts after lifting | 7897 |
| constant-only writes before fold | 6951 |
| constant-only writes after fold  | 6951 |
| byte-stores coalesced | 118 |
| stmts killed by DCE | 6324 |
| CSE duplicate RHS avoided | 9 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.20 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0xa8
   rdx = 0x1f0003
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x15ec
```

## CSE common sub-expressions

```
    t1 = zext<?>(v3189)
    t2 = zext<?>(v3192)
    t3 = (v3202 - v3094)
    t4 = (v3214 + v3204)
    t5 = (v3222 * v3193)
    t6 = (v3258 - v3094)
    t7 = (v3277 - v3224)
    t8 = (v3169 + v3094)
    t9 = (v3293 + v3224)
   t10 = (v3301 + v3316)
   t11 = (v3473 * v3193)
   t12 = (v3464 + v3481)
   t13 = (v3498 - v3481)
   t14 = (v3950 * v3939)
   t15 = (v3658 + v3958)
   t16 = (v3964 - v3958)
   t17 = (v3204 - v4009)
   t18 = (v4024 + v4016)
   t19 = (v4034 - v4036)
   t20 = (v4038 + v4009)
   t21 = (v4054 + v4046)
   t22 = (v4026 * v3939)
   t23 = (v4056 + v4064)
   t24 = (v2945 - v4036)
   t25 = (v4139 * v3939)
   t26 = (v4170 + v4147)
   t27 = (v4297 ^ v4293)
   t28 = (v4299 * v4293)
   t29 = (v4310 >> 0x3c)
   t30 = (v4319 >> 0x20)
   t31 = (v4321 >> (zext<64>(extract<7:0>(v4312)) & 0x3f))
   t32 = (v4328 ^ v4306)
   t33 = (v4345 * v4293)
   t34 = (v4358 ^ v4356)
   t35 = (v4360 * v4356)
   t36 = (v4371 >> 0x3c)
   t37 = (v4380 >> 0x20)
   t38 = (v4382 >> (zext<64>(extract<7:0>(v4373)) & 0x3f))
   t39 = (v4389 ^ v4367)
   t40 = (v4407 ^ v4405)
   t41 = (v4409 * v4405)
   t42 = (v4420 >> 0x3c)
   t43 = (v4429 >> 0x20)
   t44 = (v4431 >> (zext<64>(extract<7:0>(v4422)) & 0x3f))
   t45 = (v4403 * v4356)
   t46 = (v4438 ^ v4416)
   t47 = (v4449 * v4405)
   t48 = (v4456 ^ v4352)
   t49 = (v4469 ^ v4467)
   t50 = (v4471 * v4467)
   t51 = (v4482 >> 0x3c)
   t52 = (v4491 >> 0x20)
   t53 = (v4493 >> (zext<64>(extract<7:0>(v4484)) & 0x3f))
   t54 = (v4507 ^ v4460)
   t55 = (v4500 ^ v4478)
   t56 = (v4516 * v4467)
   t57 = (v4523 ^ v4352)
   t58 = (v4534 ^ v4527)
   t59 = (v4445 ^ v4352)
   t60 = (v4584 + v4566)
   t61 = (v4536 | v4509)
   t62 = concat(0x0, ((v4606 == 1) ? 0x1 : 0x0))
   t63 = (v4612 ^ v4610)
   t64 = (v4614 * v4610)
   t65 = (v4625 >> 0x3c)
   t66 = (v4634 >> 0x20)
   t67 = (v4636 >> (zext<64>(extract<7:0>(v4627)) & 0x3f))
   t68 = (v4643 ^ v4621)
   t69 = (v4650 * v4610)
   t70 = (v4657 ^ v4352)
   t71 = concat(0x0, ((v4676 == 1) ? 0x1 : 0x0))
   t72 = zext<?>(v4682)
   t73 = (v4586 * v4690)
   t74 = (v4798 - v4772)
   t75 = (v4820 - v4812)
   t76 = (v4830 + v4822)
   t77 = (v4892 - v4862)
   t78 = (v4906 - v4862)
   t79 = (v5320 - v4862)
   t80 = (v5346 + v5338)
   t81 = (v5720 - v4862)
   t82 = (v5754 + v5746)
   t83 = (v4862 + v2818)
   t84 = (v5796 + v5788)
   t85 = (v5872 + v5874)
   t86 = (v5876 + v5865)
   t87 = (v5894 + v5874)
   t88 = (v5909 * v5911)
   t89 = (v5911 - v5901)
   t90 = (v5917 + v5925)
   t91 = (v5937 * v5927)
   t92 = (v5925 - v5901)
   t93 = (v5943 - v5939)
   t94 = (v5855 & v5884)
   t95 = (v5959 + v5951)
   t96 = (v5913 + v5951)
   t97 = (v5927 - v5988)
   t98 = (v5988 + v5901)
   t99 = (v6074 + v6066)
  t100 = (v6153 * v6155)
  t101 = (v5884 >> 0x3f)
  t102 = (v6203 * v5935)
  t103 = (v6187 - v6205)
  t104 = (v6195 - v6205)
  t105 = (v6161 - v6229)
  t106 = (v6136 + v6229)
  t107 = (v6313 + v6305)
  t108 = concat(extract<63:8>(v6720), (extract<7:0>(v3192) ^ 0x1))
  t109 = zext<?>(v6730)
  t110 = (v6733 | v6702)
  t111 = (v6758 * v6740)
  t112 = (v6764 + v6760)
  t113 = (v6766 * v2932)
  t114 = (v6798 - v6791)
  t115 = (v6800 + v6808)
  t116 = (v6818 * v4683)
  t117 = (v6791 + v6820)
  t118 = (v7180 - v7172)
  t119 = (v7165 + v7182)
  t120 = (v7190 + v7156)
  t121 = (v6810 - v7210)
  t122 = (v7226 * v3068)
  t123 = (v7228 + v7182)
  t124 = (v7314 + v7306)
  t125 = (v7343 - v7336)
  t126 = (v7353 + v7345)
  t127 = (v7386 + v7401)
  t128 = (v7413 * v7415)
  t129 = (v7421 + v7417)
  t130 = (v7423 * v3094)
  t131 = (v7479 - v7472)
  t132 = (v7489 + v7481)
  t133 = (v7491 * v7415)
  t134 = (v7505 + v7499)
  t135 = (v7530 - v7523)
  t136 = (v7532 + v7540)
  t137 = (v7550 * v4683)
  t138 = concat(extract<63:8>(v7760), 0x0)
  t139 = concat(extract<63:8>(v7714), 0x1)
  t140 = (v7523 + v7554)
  t141 = (v7819 - v7826)
  t142 = (v7834 + v7842)
  t143 = (v7844 + v7861)
  t144 = (v7552 - v7554)
  t145 = (v7921 + v7913)
  t146 = (v7952 + v7950)
  t147 = (v7962 - v7954)
  t148 = (v7976 - v7954)
  t149 = (v8002 - v7986)
  t150 = (v8034 - v8018)
  t151 = (v8060 + v8058)
  t152 = (v8078 + v8070)
  t153 = (v8358 * v8360)
  t154 = (v8366 * v8360)
  t155 = (v8372 + v8368)
  t156 = (v8394 + v8386)
  t157 = (v8416 + v8408)
  t158 = (v8438 + v8430)
  t159 = (v8460 + v8452)
  t160 = (v8482 + v8474)
  t161 = (v8362 + v8228)
  t162 = (v8544 + v7649)
  t163 = (v8560 + v8552)
  t164 = extract<63:56>(v2048)
  t165 = extract<55:48>(v2048)
  t166 = extract<47:40>(v2048)
  t167 = extract<39:32>(v2048)
  t168 = extract<31:24>(v2048)
  t169 = extract<23:16>(v2048)
  t170 = extract<15:8>(v2048)
  t171 = extract<63:56>(v2050)
  t172 = extract<55:48>(v2050)
  t173 = extract<47:40>(v2050)
  t174 = extract<39:32>(v2050)
  t175 = extract<31:24>(v2050)
  t176 = extract<23:16>(v2050)
  t177 = extract<15:8>(v2050)
  t178 = extract<63:56>(v2054)
  t179 = extract<55:48>(v2054)
  t180 = extract<47:40>(v2054)
  t181 = extract<39:32>(v2054)
  t182 = extract<31:24>(v2054)
  t183 = extract<23:16>(v2054)
  t184 = extract<15:8>(v2054)
  t185 = extract<63:56>(v2058)
  t186 = extract<55:48>(v2058)
  t187 = extract<47:40>(v2058)
  t188 = extract<39:32>(v2058)
  t189 = extract<31:24>(v2058)
  t190 = extract<23:16>(v2058)
  t191 = extract<15:8>(v2058)
  t192 = extract<63:56>(v2056)
  t193 = extract<55:48>(v2056)
  t194 = extract<47:40>(v2056)
  t195 = extract<39:32>(v2056)
  t196 = extract<31:24>(v2056)
  t197 = extract<23:16>(v2056)
  t198 = extract<15:8>(v2056)
  t199 = extract<63:56>(v2051)
  t200 = extract<55:48>(v2051)
  t201 = extract<47:40>(v2051)
  t202 = extract<39:32>(v2051)
  t203 = extract<31:24>(v2051)
  t204 = extract<23:16>(v2051)
  t205 = extract<15:8>(v2051)
  t206 = extract<63:56>(v2053)
  t207 = extract<55:48>(v2053)
  t208 = extract<47:40>(v2053)
  t209 = extract<39:32>(v2053)
  t210 = extract<31:24>(v2053)
  t211 = extract<23:16>(v2053)
  t212 = extract<15:8>(v2053)
  t213 = extract<63:56>(v2055)
  t214 = extract<55:48>(v2055)
  t215 = extract<47:40>(v2055)
  t216 = extract<39:32>(v2055)
  t217 = extract<31:24>(v2055)
  t218 = extract<23:16>(v2055)
  t219 = extract<15:8>(v2055)
  t220 = extract<63:56>(v2057)
  t221 = extract<55:48>(v2057)
  t222 = extract<47:40>(v2057)
  t223 = extract<39:32>(v2057)
  t224 = extract<31:24>(v2057)
  t225 = extract<23:16>(v2057)
  t226 = extract<15:8>(v2057)
  t227 = extract<63:56>(v2403)
  t228 = extract<55:48>(v2403)
  t229 = extract<47:40>(v2403)
  t230 = extract<39:32>(v2403)
  t231 = extract<31:24>(v2403)
  t232 = extract<23:16>(v2403)
  t233 = extract<15:8>(v2403)
  t234 = extract<63:56>(v2059)
  t235 = extract<55:48>(v2059)
  t236 = extract<47:40>(v2059)
  t237 = extract<39:32>(v2059)
  t238 = extract<31:24>(v2059)
  t239 = extract<23:16>(v2059)
  t240 = extract<15:8>(v2059)
  t241 = extract<63:56>(v2049)
  t242 = extract<55:48>(v2049)
  t243 = extract<47:40>(v2049)
  t244 = extract<39:32>(v2049)
  t245 = extract<31:24>(v2049)
  t246 = extract<23:16>(v2049)
  t247 = extract<15:8>(v2049)
  t248 = extract<63:56>(v2831)
  t249 = extract<55:48>(v2831)
  t250 = extract<47:40>(v2831)
  t251 = extract<39:32>(v2831)
  t252 = extract<31:24>(v2831)
  t253 = extract<23:16>(v2831)
  t254 = extract<15:8>(v2831)
  t255 = extract<63:56>(v2844)
  t256 = extract<55:48>(v2844)
  t257 = extract<47:40>(v2844)
  t258 = extract<39:32>(v2844)
  t259 = extract<31:24>(v2844)
  t260 = extract<23:16>(v2844)
  t261 = extract<15:8>(v2844)
  t262 = extract<63:56>(v3029)
  t263 = extract<55:48>(v3029)
  t264 = extract<47:40>(v3029)
  t265 = extract<39:32>(v3029)
  t266 = extract<31:24>(v3029)
  t267 = extract<23:16>(v3029)
  t268 = extract<15:8>(v3029)
  t269 = extract<63:56>(v3042)
  t270 = extract<55:48>(v3042)
  t271 = extract<47:40>(v3042)
  t272 = extract<39:32>(v3042)
  t273 = extract<31:24>(v3042)
  t274 = extract<23:16>(v3042)
  t275 = extract<15:8>(v3042)
  t276 = extract<63:56>(v3068)
  t277 = extract<55:48>(v3068)
  t278 = extract<47:40>(v3068)
  t279 = extract<39:32>(v3068)
  t280 = extract<31:24>(v3068)
  t281 = extract<23:16>(v3068)
  t282 = extract<15:8>(v3068)
  t283 = extract<63:56>(v3081)
  t284 = extract<55:48>(v3081)
  t285 = extract<47:40>(v3081)
  t286 = extract<39:32>(v3081)
  t287 = extract<31:24>(v3081)
  t288 = extract<23:16>(v3081)
  t289 = extract<15:8>(v3081)
  t290 = extract<63:56>(v3096)
  t291 = extract<55:48>(v3096)
  t292 = extract<47:40>(v3096)
  t293 = extract<39:32>(v3096)
  t294 = extract<31:24>(v3096)
  t295 = extract<23:16>(v3096)
  t296 = extract<15:8>(v3096)
  t297 = extract<63:56>(v3109)
  t298 = extract<55:48>(v3109)
  t299 = extract<47:40>(v3109)
  t300 = extract<39:32>(v3109)
  t301 = extract<31:24>(v3109)
  t302 = extract<23:16>(v3109)
  t303 = extract<15:8>(v3109)
  t304 = extract<63:56>(v3122)
  t305 = extract<55:48>(v3122)
  t306 = extract<47:40>(v3122)
  t307 = extract<39:32>(v3122)
  t308 = extract<31:24>(v3122)
  t309 = extract<23:16>(v3122)
  t310 = extract<15:8>(v3122)
  t311 = extract<31:0>(v3109)
  t312 = (v3189 >> 0x1f)
  t313 = extract<63:56>(v3094)
  t314 = extract<55:48>(v3094)
  t315 = extract<47:40>(v3094)
  t316 = extract<39:32>(v3094)
  t317 = extract<31:24>(v3094)
  t318 = extract<23:16>(v3094)
  t319 = extract<15:8>(v3094)
  t320 = extract<63:56>(v3193)
  t321 = extract<55:48>(v3193)
  t322 = extract<47:40>(v3193)
  t323 = extract<39:32>(v3193)
  t324 = extract<31:24>(v3192)
  t325 = extract<23:16>(v3192)
  t326 = extract<15:8>(v3192)
  t327 = extract<63:56>(v4566)
  t328 = extract<55:48>(v4566)
  t329 = extract<47:40>(v4566)
  t330 = extract<39:32>(v4566)
  t331 = extract<31:24>(v4566)
  t332 = extract<23:16>(v4566)
  t333 = extract<15:8>(v4566)
  t334 = (v4661 - v4668)
  t335 = (extract<31:0>(v4680) & extract<31:0>(v4608))
  t336 = extract<63:56>(v4683)
  t337 = extract<55:48>(v4683)
  t338 = extract<47:40>(v4683)
  t339 = extract<39:32>(v4683)
  t340 = extract<31:24>(v4682)
  t341 = extract<23:16>(v4682)
  t342 = extract<15:8>(v4682)
  t343 = extract<63:56>(v5823)
  t344 = extract<55:48>(v5823)
  t345 = extract<47:40>(v5823)
  t346 = extract<39:32>(v5823)
  t347 = extract<31:24>(v5823)
  t348 = extract<23:16>(v5823)
  t349 = extract<15:8>(v5823)
  t350 = extract<63:56>(v6115)
  t351 = extract<55:48>(v6115)
  t352 = extract<47:40>(v6115)
  t353 = extract<39:32>(v6115)
  t354 = extract<31:24>(v6115)
  t355 = extract<23:16>(v6115)
  t356 = extract<15:8>(v6115)
  t357 = extract<63:56>(v6338)
  t358 = extract<55:48>(v6338)
  t359 = extract<47:40>(v6338)
  t360 = extract<39:32>(v6338)
  t361 = extract<31:24>(v6338)
  t362 = extract<23:16>(v6338)
  t363 = extract<15:8>(v6338)
  t364 = extract<63:56>(v6683)
  t365 = extract<55:48>(v6683)
  t366 = extract<47:40>(v6683)
  t367 = extract<39:32>(v6683)
  t368 = extract<31:24>(v6683)
  t369 = extract<23:16>(v6683)
  t370 = extract<15:8>(v6683)
  t371 = (extract<7:0>(v3192) ^ 0x1)
  t372 = zext<?>(v6729)
  t373 = extract<63:56>(v6740)
  t374 = extract<55:48>(v6740)
  t375 = extract<47:40>(v6740)
  t376 = extract<39:32>(v6740)
  t377 = extract<31:24>(v6740)
  t378 = extract<23:16>(v6740)
  t379 = extract<15:8>(v6740)
  t380 = extract<63:56>(v6774)
  t381 = extract<55:48>(v6774)
  t382 = extract<47:40>(v6774)
  t383 = extract<39:32>(v6774)
  t384 = extract<31:24>(v6774)
  t385 = extract<23:16>(v6774)
  t386 = extract<15:8>(v6774)
  t387 = extract<63:56>(v7451)
  t388 = extract<55:48>(v7451)
  t389 = extract<47:40>(v7451)
  t390 = extract<39:32>(v7451)
  t391 = extract<31:24>(v7451)
  t392 = extract<23:16>(v7451)
  t393 = extract<15:8>(v7451)
  t394 = extract<63:56>(v7649)
  t395 = extract<55:48>(v7649)
  t396 = extract<47:40>(v7649)
  t397 = extract<39:32>(v7649)
  t398 = extract<31:24>(v7649)
  t399 = extract<23:16>(v7649)
  t400 = extract<15:8>(v7649)
  t401 = extract<63:56>(v7662)
  t402 = extract<55:48>(v7662)
  t403 = extract<47:40>(v7662)
  t404 = extract<39:32>(v7662)
  t405 = extract<31:24>(v7662)
  t406 = extract<23:16>(v7662)
  t407 = extract<15:8>(v7662)
  t408 = extract<63:56>(v7675)
  t409 = extract<55:48>(v7675)
  t410 = extract<47:40>(v7675)
  t411 = extract<39:32>(v7675)
  t412 = extract<31:24>(v7675)
  t413 = extract<23:16>(v7675)
  t414 = extract<15:8>(v7675)
  t415 = extract<63:56>(v7701)
  t416 = extract<55:48>(v7701)
  t417 = extract<47:40>(v7701)
  t418 = extract<39:32>(v7701)
  t419 = extract<31:24>(v7701)
  t420 = extract<23:16>(v7701)
  t421 = extract<15:8>(v7701)
  t422 = extract<63:56>(v7714)
  t423 = extract<55:48>(v7714)
  t424 = extract<47:40>(v7714)
  t425 = extract<39:32>(v7714)
  t426 = extract<31:24>(v7714)
  t427 = extract<23:16>(v7714)
  t428 = extract<15:8>(v7714)
  t429 = extract<63:56>(v7324)
  t430 = extract<55:48>(v7324)
  t431 = extract<47:40>(v7324)
  t432 = extract<39:32>(v7324)
  t433 = extract<31:24>(v7324)
  t434 = extract<23:16>(v7324)
  t435 = extract<15:8>(v7324)
  t436 = extract<63:56>(v7405)
  t437 = extract<55:48>(v7405)
  t438 = extract<47:40>(v7405)
  t439 = extract<39:32>(v7405)
  t440 = extract<31:24>(v7405)
  t441 = extract<23:16>(v7405)
  t442 = extract<15:8>(v7405)
  t443 = extract<63:56>(v7431)
  t444 = extract<55:48>(v7431)
  t445 = extract<47:40>(v7431)
  t446 = extract<39:32>(v7431)
  t447 = extract<31:24>(v7431)
  t448 = extract<23:16>(v7431)
  t449 = extract<15:8>(v7431)
  t450 = extract<63:56>(v7760)
  t451 = extract<55:48>(v7760)
  t452 = extract<47:40>(v7760)
  t453 = extract<39:32>(v7760)
  t454 = extract<31:24>(v7760)
  t455 = extract<23:16>(v7760)
  t456 = extract<15:8>(v7760)
  t457 = extract<63:56>(v7513)
  t458 = extract<55:48>(v7513)
  t459 = extract<47:40>(v7513)
  t460 = extract<39:32>(v7513)
  t461 = extract<31:24>(v7513)
  t462 = extract<23:16>(v7513)
  t463 = extract<15:8>(v7513)
  t464 = extract<63:56>(v7931)
  t465 = extract<55:48>(v7931)
  t466 = extract<47:40>(v7931)
  t467 = extract<39:32>(v7931)
  t468 = extract<31:24>(v7931)
  t469 = extract<23:16>(v7931)
  t470 = extract<15:8>(v7931)
  t471 = extract<63:56>(v8094)
  t472 = extract<55:48>(v8094)
  t473 = extract<47:40>(v8094)
  t474 = extract<39:32>(v8094)
  t475 = extract<31:24>(v8094)
  t476 = extract<23:16>(v8094)
  t477 = extract<15:8>(v8094)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1413b2e03: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141040c71: mov rbp, rsp
    rbp = v2796;

    // 0x141040c7b: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x141040c86: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x141040c8f: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x141040c98: mov r10, qword ptr [r12 + 0x1a8]
    r10 = v2757;

    // 0x141040cc0: mov r15, rsi
    r15 = v2885;

    // 0x141040cda: mov rdx, rsi
    rdx = v2917;

    // 0x141040ce1: mov r9, qword ptr [r12 + 0xa8]
    r9 = v2315;

    // 0x141040cf7: mov rsi, rdi
    rsi = v2945;

    // 0x141040cfd: mov rcx, rsi
    rcx = v2949;

    // 0x141040d20: add rax, r8
    rax = v2994;

    // 0x141040d23: mov r9, r10
    r9 = v2857;

    // 0x141040d2f: mov rdx, qword ptr [r12 + 0x50]
    rdx = v2054;

    // 0x141040d38: mov rdx, qword ptr [r12 + 0x88]
    rdx = v2058;

    // 0x141040d44: mov r8, qword ptr [r12 + 0xc0]
    r8 = v2390;

    // 0x141040d53: mov r8, qword ptr [r12 + 0xe8]
    r8 = v2051;

    // 0x141040d62: mov r8, qword ptr [r12 + 0xf8]
    r8 = v2053;

    // 0x141040d71: mov rdx, qword ptr [r12 + 0x120]
    rdx = v2057;

    // 0x141040d79: mov r8, qword ptr [r12 + 0x150]
    r8 = v2403;

    // 0x141040d88: mov r10, qword ptr [r12 + 0x158]
    r10 = v2059;

    // 0x141040d97: mov r8, qword ptr [r12 + 0x170]
    r8 = v2049;

    // 0x141040da6: mov r8, qword ptr [r12 + 0x198]
    r8 = v2729;

    // 0x141040db5: mov r8, qword ptr [r12 + 0x1a0]
    r8 = v2742;

    // 0x141040ddf: mov r13, r9
    r13 = v3010;

    // 0x141040de6: mov r9d, r10d
    r9 = t1;

    // 0x141040de9: shr r9d, 0x1f
    r9 = t2;

    // 0x141040df4: mov r14, rbx
    r14 = v3200;

    // 0x141040df7: sub r14, rdx
    r14 = t3;

    // 0x141040e07: lea r10, [r8 + r14]
    r10 = t4;

    // 0x141040e0b: imul r10, r9
    r10 = t5;

    // 0x141040e2c: sub r8, rdx
    r8 = t6;

    // 0x141040e2f: sub r8, r10
    r8 = t7;

    // 0x141040e32: add rcx, rdx
    rcx = t8;

    // 0x141040e35: add rcx, r10
    rcx = t9;

    // 0x141040e38: or r15, rax
    r15 = v2887;

    // 0x141040e3b: imul r8, r15
    r8 = v3285;

    // 0x141040e3f: add rcx, r8
    rcx = t10;

    // 0x141040e68: mov rcx, rdx
    rcx = v3330;

    // 0x141040e84: mov r11, r10
    r11 = v3384;

    // 0x141040e8b: or r8, r11
    r8 = v3338;

    // 0x141040e8e: mov r11, rdx
    r11 = v3330;

    // 0x141040ebf: or r8, r10
    r8 = v3457;

    // 0x141040ec2: mov r10, rbx
    r10 = v3200;

    // 0x141040ec8: imul r10, r9
    r10 = t11;

    // 0x141040ed0: mov r12, rdi
    r12 = v2945;

    // 0x141040ed6: add r8, r10
    r8 = t12;

    // 0x141040ed9: sub r12, r10
    r12 = t13;

    // 0x141040edc: imul r12, r15
    r12 = v3514;

    // 0x141040ef9: mov r13, rcx
    r13 = v3554;

    // 0x141040f00: or r10, r13
    r10 = v3530;

    // 0x141040f27: mov rax, r8
    rax = v3526;

    // 0x141040f2a: xor r8, r13
    r8 = v3618;

    // 0x141040f31: mov rcx, r8
    rcx = v3629;

    // 0x141040f38: mov r12, r8
    r12 = v3629;

    // 0x141040f42: or r10, r11
    r10 = v3611;

    // 0x141040f56: mov r13, rax
    r13 = v3620;

    // 0x141040f59: mov rdx, rax
    rdx = v3620;

    // 0x141040f5c: xor r13, r8
    r13 = v3676;

    // 0x141040f63: mov rcx, r13
    rcx = v3689;

    // 0x141040f6a: mov r11, r13
    r11 = v3689;

    // 0x141040f99: xor rax, r12
    rax = v3745;

    // 0x141040fa0: mov rcx, rax
    rcx = v3765;

    // 0x141040fa7: mov r13, rax
    r13 = v3765;

    // 0x141040fe3: mov r8, rdx
    r8 = v3680;

    // 0x141040fe6: xor r8, rax
    r8 = v3848;

    // 0x141040fed: mov rcx, r8
    rcx = v3859;

    // 0x141040ff4: mov r13, r8
    r13 = v3859;

    // 0x141041027: mov ecx, r9d
    rcx = t2;

    // 0x14104102a: or ecx, eax
    rcx = t2;

    // 0x14104102c: mov r12, rax
    r12 = v3930;

    // 0x14104102f: mov rax, rbx
    rax = v3200;

    // 0x141041035: imul rax, rcx
    rax = t14;

    // 0x141041039: mov r8, rdi
    r8 = v2945;

    // 0x14104103f: add r10, rax
    r10 = t15;

    // 0x141041042: sub r8, rax
    r8 = t16;

    // 0x141041045: imul r8, r15
    r8 = v3980;

    // 0x14104105e: mov r9, qword ptr [rbp - 0x40]
    r9 = v3010;

    // 0x141041065: sub r14, rax
    r14 = t17;

    // 0x141041072: add r8, r14
    r8 = t18;

    // 0x141041075: mov r10, qword ptr [rbp - 0x80]
    r10 = v3094;

    // 0x141041079: mov rdx, qword ptr [rbp - 0x10]
    rdx = v3029;

    // 0x14104107d: sub r10, rdx
    r10 = t19;

    // 0x141041080: add r10, rax
    r10 = t20;

    // 0x14104108d: add rax, r10
    rax = t21;

    // 0x141041090: imul r8, rcx
    r8 = t22;

    // 0x141041094: add rax, r8
    rax = t23;

    // 0x141041097: mov r15, qword ptr [rbp - 0x18]
    r15 = v2917;

    // 0x14104109f: sub rdi, rdx
    rdi = t24;

    // 0x1410410a2: lea r8, [rax + rdx]
    r8 = v4036;

    // 0x1410410a6: sub rdi, rax
    rdi = v4082;

    // 0x1410410a9: mov r10, qword ptr [rbp - 0x20]
    r10 = v3245;

    // 0x1410410bf: mov r14, r9
    r14 = v4007;

    // 0x1410410c5: mov r9, qword ptr [rbp - 0xa8]
    r9 = v2932;

    // 0x1410410df: imul rdi, rcx
    rdi = t25;

    // 0x141041100: add rcx, rdi
    rcx = t26;

    // 0x14104110a: sub rsi, rcx
    rsi = v4190;

    // 0x14104111d: add rdx, rcx
    rdx = v4216;

    // 0x141041124: add rdx, rax
    rdx = v4224;

    // 0x141041142: sub rdi, r8
    rdi = v4264;

    // 0x141041145: mov rbx, r8
    rbx = v4106;

    // 0x141041159: mov r13, qword ptr [rbp - 0x28]
    r13 = v3042;

    // 0x14104115d: mov r8, r13
    r8 = v4295;

    // 0x141041160: xor r8, rax
    r8 = t27;

    // 0x141041163: imul r8, rax
    r8 = t28;

    // 0x141041167: mov rcx, r8
    rcx = v4306;

    // 0x14104116a: shr rcx, 0x3c
    rcx = t29;

    // 0x14104116e: mov rdx, r8
    rdx = v4306;

    // 0x141041171: shr rdx, 0x20
    rdx = t30;

    // 0x141041175: shr rdx, cl
    rdx = t31;

    // 0x141041185: xor rdx, r8
    rdx = t32;

    // 0x141041188: imul rdx, rax
    rdx = t33;

    // 0x141041196: mov rax, r13
    rax = v4295;

    // 0x141041199: xor rax, rdi
    rax = t34;

    // 0x14104119c: imul rax, rdi
    rax = t35;

    // 0x1410411a0: mov rcx, rax
    rcx = v4367;

    // 0x1410411a3: shr rcx, 0x3c
    rcx = t36;

    // 0x1410411a7: mov r8, rax
    r8 = v4367;

    // 0x1410411aa: shr r8, 0x20
    r8 = t37;

    // 0x1410411ae: shr r8, cl
    r8 = t38;

    // 0x1410411b1: xor r8, rax
    r8 = t39;

    // 0x1410411b4: mov r10, r8
    r10 = v4396;

    // 0x1410411c1: mov r8, r13
    r8 = v4295;

    // 0x1410411c4: xor r8, rax
    r8 = t40;

    // 0x1410411c7: imul r8, rax
    r8 = t41;

    // 0x1410411cb: mov rcx, r8
    rcx = v4416;

    // 0x1410411ce: shr rcx, 0x3c
    rcx = t42;

    // 0x1410411d2: mov r9, r8
    r9 = v4416;

    // 0x1410411d5: shr r9, 0x20
    r9 = t43;

    // 0x1410411d9: shr r9, cl
    r9 = t44;

    // 0x1410411dc: imul r10, rdi
    r10 = t45;

    // 0x1410411e0: xor r9, r8
    r9 = t46;

    // 0x1410411e3: imul r9, rax
    r9 = t47;

    // 0x1410411e7: xor r9, rdx
    r9 = t48;

    // 0x1410411f4: mov rdi, r13
    rdi = v4295;

    // 0x1410411f7: xor rdi, rax
    rdi = t49;

    // 0x1410411fa: imul rdi, rax
    rdi = t50;

    // 0x1410411fe: mov rcx, rdi
    rcx = v4478;

    // 0x141041201: shr rcx, 0x3c
    rcx = t51;

    // 0x141041205: mov r8, rdi
    r8 = v4478;

    // 0x141041208: shr r8, 0x20
    r8 = t52;

    // 0x14104120c: shr r8, cl
    r8 = t53;

    // 0x141041219: xor rcx, r9
    rcx = t54;

    // 0x14104121c: xor r8, rdi
    r8 = t55;

    // 0x14104121f: imul r8, rax
    r8 = t56;

    // 0x141041223: xor r8, rdx
    r8 = t57;

    // 0x141041230: xor rax, r8
    rax = t58;

    // 0x141041237: add rsi, rbx
    rsi = v4280;

    // 0x141041241: xor r10, rdx
    r10 = t59;

    // 0x141041255: add rdi, r10
    rdi = t60;

    // 0x14104125a: or rax, rcx
    rax = t61;

    // 0x14104125d: sete bl
    rbx = t62;

    // 0x14104126a: mov r8, r13
    r8 = v4295;

    // 0x14104126d: xor r8, rax
    r8 = t63;

    // 0x141041270: imul r8, rax
    r8 = t64;

    // 0x141041274: mov rcx, r8
    rcx = v4621;

    // 0x141041277: shr rcx, 0x3c
    rcx = t65;

    // 0x14104127b: mov r9, r8
    r9 = v4621;

    // 0x14104127e: shr r9, 0x20
    r9 = t66;

    // 0x141041282: shr r9, cl
    r9 = t67;

    // 0x141041285: xor r9, r8
    r9 = t68;

    // 0x141041288: imul r9, rax
    r9 = t69;

    // 0x14104128c: xor r9, rdx
    r9 = t70;

    // 0x1410412a1: sete al
    rax = t71;

    // 0x1410412a4: and eax, ebx
    rax = t72;

    // 0x1410412a6: mov r8, rax
    r8 = v4683;

    // 0x1410412b7: mov rdx, qword ptr [rbp - 0x30]
    rdx = v3620;

    // 0x1410412bb: xor rdx, rax
    rdx = v4703;

    // 0x1410412c2: mov rcx, rdx
    rcx = v4714;

    // 0x1410412c9: mov rsi, rdx
    rsi = v4714;

    // 0x1410412e4: imul rdi, r8
    rdi = t73;

    // 0x1410412eb: mov rdx, r15
    rdx = v4076;

    // 0x1410412fe: sub rax, rdi
    rax = t74;

    // 0x141041305: add rax, rdi
    rax = v4772;

    // 0x141041308: mov rcx, rsi
    rcx = v4754;

    // 0x14104130b: sub rcx, rax
    rcx = t75;

    // 0x141041318: add r11, rcx
    r11 = t76;

    // 0x141041326: add r11, rax
    r11 = v4812;

    // 0x141041329: mov rax, r15
    rax = v4076;

    // 0x141041340: sub rbx, r11
    rbx = t77;

    // 0x141041351: sub r15, r11
    r15 = t78;

    // 0x141041354: sub r15, rbx
    r15 = v4908;

    // 0x141041361: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v3148;

    // 0x141041368: mov r9, rdx
    r9 = v4926;

    // 0x141041372: mov rcx, r9
    rcx = v4937;

    // 0x141041379: mov rsi, r9
    rsi = v4937;

    // 0x14104138d: mov r8, rdx
    r8 = v4926;

    // 0x141041397: mov rcx, r8
    rcx = v4977;

    // 0x14104139e: mov r10, r8
    r10 = v4977;

    // 0x1410413d0: mov r8, rdx
    r8 = v4926;

    // 0x1410413da: mov rcx, r8
    rcx = v5055;

    // 0x1410413e1: mov r9, r8
    r9 = v5055;

    // 0x141041402: mov r8, r14
    r8 = v4110;

    // 0x141041411: mov r13, qword ptr [rbp - 0x20]
    r13 = v3245;

    // 0x141041436: mov r8, rdx
    r8 = v4926;

    // 0x141041440: mov rcx, r8
    rcx = v5174;

    // 0x141041447: mov r9, r8
    r9 = v5174;

    // 0x141041485: mov rdi, rdx
    rdi = v4926;

    // 0x14104148f: mov rcx, rdi
    rcx = v5262;

    // 0x141041496: mov r8, rdi
    r8 = v5262;

    // 0x1410414b1: mov rax, r8
    rax = v5302;

    // 0x1410414b4: sub rax, r11
    rax = t79;

    // 0x1410414b7: sub rax, rbx
    rax = v5322;

    // 0x1410414ba: sub rax, r15
    rax = v5330;

    // 0x1410414c7: add rsi, rax
    rsi = t80;

    // 0x1410414d4: mov r10, rdx
    r10 = v4926;

    // 0x1410414de: mov rcx, r10
    rcx = v5367;

    // 0x1410414e5: mov rdi, r10
    rdi = v5367;

    // 0x1410414f9: mov r8, rdx
    r8 = v4926;

    // 0x141041503: mov rcx, r8
    rcx = v5407;

    // 0x14104150a: mov r14, r8
    r14 = v5407;

    // 0x14104153c: mov r9, rdx
    r9 = v4926;

    // 0x141041546: mov rcx, r9
    rcx = v5485;

    // 0x14104154d: mov r10, r9
    r10 = v5485;

    // 0x141041586: mov r8, rdx
    r8 = v4926;

    // 0x141041589: mov r14, rdx
    r14 = v4926;

    // 0x141041593: mov rcx, r8
    rcx = v5574;

    // 0x14104159a: mov r10, r8
    r10 = v5574;

    // 0x1410415c0: mov rdx, rcx
    rdx = v5638;

    // 0x1410415cd: mov r8, r14
    r8 = v5565;

    // 0x1410415d7: mov rcx, r8
    rcx = v5653;

    // 0x1410415de: mov r10, r8
    r10 = v5653;

    // 0x1410415fc: mov rax, r10
    rax = v5702;

    // 0x1410415ff: sub rax, r11
    rax = t81;

    // 0x141041602: sub rax, rbx
    rax = v5722;

    // 0x141041605: sub rax, r15
    rax = v5730;

    // 0x141041608: sub rax, rsi
    rax = v5738;

    // 0x141041615: add rcx, rax
    rcx = t82;

    // 0x141041618: add r11, qword ptr [rbp - 0xc0]
    r11 = t83;

    // 0x14104161f: add r11, rbx
    r11 = v5764;

    // 0x141041622: add r11, r15
    r11 = v5772;

    // 0x141041625: add r11, rsi
    r11 = v5780;

    // 0x141041632: add rax, r11
    rax = t84;

    // 0x141041639: mov rbx, rdx
    rbx = v5684;

    // 0x141041643: add rax, rcx
    rax = v5798;

    // 0x141041657: mov r14, qword ptr [rbp - 0x40]
    r14 = v3010;

    // 0x141041682: mov rdx, qword ptr [rbp - 0x80]
    rdx = v3094;

    // 0x141041686: add rax, rdx
    rax = t85;

    // 0x141041689: add rax, rcx
    rax = t86;

    // 0x141041699: add rcx, rdx
    rcx = t87;

    // 0x1410416a6: mov rdx, qword ptr [rbp - 0x48]
    rdx = v2831;

    // 0x1410416aa: imul rdi, rdx
    rdi = t88;

    // 0x1410416ae: sub rdx, rcx
    rdx = t89;

    // 0x1410416bb: add rdx, r8
    rdx = t90;

    // 0x1410416be: mov r11, qword ptr [rbp - 0x10]
    r11 = v4683;

    // 0x1410416c2: mov r9, r11
    r9 = v5935;

    // 0x1410416c5: imul r9, rdx
    r9 = t91;

    // 0x1410416c9: sub r8, rcx
    r8 = t92;

    // 0x1410416cc: sub r8, r9
    r8 = t93;

    // 0x1410416cf: and rsi, rax
    rsi = t94;

    // 0x1410416d2: add rsi, r8
    rsi = t95;

    // 0x1410416d5: add rdi, r8
    rdi = t96;

    // 0x1410416d8: mov r15, qword ptr [rbp - 0x70]
    r15 = v4780;

    // 0x1410416e0: add r9, rsi
    r9 = v5939;

    // 0x1410416e3: sub rdi, rsi
    rdi = v5974;

    // 0x1410416e6: sub rdx, r9
    rdx = t97;

    // 0x1410416e9: add r9, rcx
    r9 = t98;

    // 0x1410416ec: mov r10, qword ptr [rbp - 0x78]
    r10 = v4840;

    // 0x1410416f0: mov rcx, r10
    rcx = v6020;

    // 0x1410416f7: sub rdi, rcx
    rdi = v5996;

    // 0x1410416fa: sub rdx, rcx
    rdx = v6004;

    // 0x1410416fd: add r9, rcx
    r9 = v6012;

    // 0x141041700: mov r8, qword ptr [rbp - 0x18]
    r8 = v4879;

    // 0x141041708: sub rdx, rdi
    rdx = v6036;

    // 0x14104170b: add r9, rdi
    r9 = v6044;

    // 0x141041718: add rcx, r9
    rcx = t99;

    // 0x14104171b: or rbx, qword ptr [rbp - 0xb0]
    rbx = v5137;

    // 0x141041722: mov r13, rbx
    r13 = v6084;

    // 0x141041725: or rbx, r12
    rbx = v5244;

    // 0x141041733: add rcx, rdx
    rcx = v6076;

    // 0x14104175e: mov rcx, qword ptr [rbp - 0x58]
    rcx = v2844;

    // 0x141041762: imul rdi, rcx
    rdi = t100;

    // 0x141041766: lea rsi, [r9 + rcx]
    rsi = v6155;

    // 0x141041773: shr rax, cl
    rax = t101;

    // 0x141041776: add rax, r9
    rax = v6180;

    // 0x141041779: add rdi, r9
    rdi = v6157;

    // 0x14104177c: mov rcx, rsi
    rcx = v6161;

    // 0x14104177f: imul rcx, r11
    rcx = t102;

    // 0x141041783: sub rax, rcx
    rax = t103;

    // 0x14104178a: sub rdi, rcx
    rdi = t104;

    // 0x14104178d: add rcx, rax
    rcx = v6205;

    // 0x141041790: sub rdi, rax
    rdi = v6221;

    // 0x141041793: sub rsi, rcx
    rsi = t105;

    // 0x141041796: add rdx, rcx
    rdx = t106;

    // 0x141041799: mov rax, r10
    rax = v6020;

    // 0x1410417a0: sub rdi, rax
    rdi = v6237;

    // 0x1410417a3: sub rsi, rax
    rsi = v6245;

    // 0x1410417a6: add rdx, rax
    rdx = v6253;

    // 0x1410417a9: mov r11, r8
    r11 = v6052;

    // 0x1410417b0: sub rsi, rdi
    rsi = v6275;

    // 0x1410417b3: add rdx, rdi
    rdx = v6283;

    // 0x1410417c0: add rax, rdx
    rax = t107;

    // 0x1410417ce: add rax, rsi
    rax = v6315;

    // 0x1410417e2: mov r8, qword ptr [rbp - 0x60]
    r8 = v2977;

    // 0x141041800: mov r9, qword ptr [rbp - 0x30]
    r9 = v3620;

    // 0x141041804: mov rsi, r9
    rsi = v6388;

    // 0x141041807: xor rsi, rdx
    rsi = v6386;

    // 0x14104180e: mov rcx, rsi
    rcx = v6399;

    // 0x141041815: mov rdi, rsi
    rdi = v6399;

    // 0x141041830: mov rsi, r9
    rsi = v6388;

    // 0x141041833: xor rsi, rdx
    rsi = v6439;

    // 0x14104183a: mov rcx, rsi
    rcx = v6450;

    // 0x14104183d: mov r9, rsi
    r9 = v6450;

    // 0x141041874: mov rcx, r8
    rcx = v6366;

    // 0x141041877: add rcx, rax
    rcx = v6516;

    // 0x14104188e: add rcx, rsi
    rcx = v6518;

    // 0x141041891: add rsi, rax
    rsi = v6512;

    // 0x141041894: or rbx, r11
    rbx = v6291;

    // 0x1410418a2: add rsi, rcx
    rsi = v6548;

    // 0x1410418a9: mov rsi, qword ptr [rbp - 0x50]
    rsi = v3330;

    // 0x1410418ad: mov rdi, qword ptr [rbp - 0x28]
    rdi = v3042;

    // 0x1410418b1: sub rdi, rsi
    rdi = v6615;

    // 0x1410418bf: mov rdx, qword ptr [rbp - 0x68]
    rdx = v2885;

    // 0x1410418c5: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v3908;

    // 0x1410418dd: or rax, rbx
    rax = v6670;

    // 0x1410418e0: imul rax, rdi
    rax = v6617;

    // 0x1410418e4: add rax, rsi
    rax = v6679;

    // 0x1410418eb: or r13, rdx
    r13 = v6636;

    // 0x1410418f2: mov rax, qword ptr [rbp - 0x38]
    rax = v3193;

    // 0x1410418f6: xor al, 1
    rax = t108;

    // 0x1410418f8: movzx ecx, al
    rcx = t109;

    // 0x1410418fb: or rcx, r12
    rcx = v6731;

    // 0x1410418fe: or rcx, r13
    rcx = t110;

    // 0x14104190f: imul rax, rcx
    rax = t111;

    // 0x14104191d: add rcx, rax
    rcx = t112;

    // 0x141041920: imul rcx, qword ptr [rbp - 0xa8]
    rcx = t113;

    // 0x14104193a: mov r9, qword ptr [rbp - 0xb8]
    r9 = v3068;

    // 0x141041941: sub r9, r12
    r9 = t114;

    // 0x14104194e: add r9, rax
    r9 = t115;

    // 0x141041951: mov r11, r9
    r11 = v6810;

    // 0x141041954: imul r11, qword ptr [rbp - 0x10]
    r11 = t116;

    // 0x141041959: mov r8, qword ptr [rbp - 0x98]
    r8 = v4106;

    // 0x141041988: mov rdi, r8
    rdi = v6824;

    // 0x14104198f: mov r15, r8
    r15 = v6824;

    // 0x1410419d3: mov rdx, r8
    rdx = v6824;

    // 0x141041a1c: mov r10, qword ptr [rbp - 0x108]
    r10 = v4236;

    // 0x141041a23: mov r15, qword ptr [rbp - 0xe8]
    r15 = v4547;

    // 0x141041a4e: add r12, r11
    r12 = t117;

    // 0x141041a5b: sub rdx, r12
    rdx = t118;

    // 0x141041a5e: add rcx, rdx
    rcx = t119;

    // 0x141041a61: add rcx, rax
    rcx = t120;

    // 0x141041a69: add r11, rcx
    r11 = v6820;

    // 0x141041a6c: sub r9, r11
    r9 = t121;

    // 0x141041a79: imul rax, qword ptr [rbp - 0xb8]
    rax = t122;

    // 0x141041a81: add rax, rdx
    rax = t123;

    // 0x141041a84: mov rdi, qword ptr [rbp - 0x78]
    rdi = v4840;

    // 0x141041a88: mov rdx, rdi
    rdx = v7240;

    // 0x141041a8f: sub rax, rdx
    rax = v7232;

    // 0x141041a92: sub rax, rcx
    rax = v7248;

    // 0x141041a95: mov rsi, qword ptr [rbp - 0x18]
    rsi = v4879;

    // 0x141041a9d: sub r9, rdx
    r9 = v7218;

    // 0x141041aa0: sub r9, rax
    r9 = v7270;

    // 0x141041aab: add rcx, r12
    rcx = v7172;

    // 0x141041aae: add rcx, rdx
    rcx = v7290;

    // 0x141041ab1: add rcx, rax
    rcx = v7298;

    // 0x141041abe: add r15, rcx
    r15 = t124;

    // 0x141041ac1: add r15, r9
    r15 = v7316;

    // 0x141041ace: mov r9, qword ptr [rbp - 0x40]
    r9 = v3010;

    // 0x141041ad5: mov rcx, qword ptr [rbp - 0x128]
    rcx = v3081;

    // 0x141041adc: sub rcx, rax
    rcx = t125;

    // 0x141041ae9: add rdx, rcx
    rdx = t126;

    // 0x141041aec: or r14, rsi
    r14 = v7264;

    // 0x141041aef: or r14, qword ptr [rbp - 0x90]
    r14 = v5244;

    // 0x141041af6: or r14, qword ptr [rbp - 0x50]
    r14 = v6702;

    // 0x141041b07: or r14, rdi
    r14 = v7377;

    // 0x141041b0a: imul rdx, r14
    rdx = v7355;

    // 0x141041b0e: add rcx, rdx
    rcx = t127;

    // 0x141041b1b: mov r8, qword ptr [rbp - 0x68]
    r8 = v6740;

    // 0x141041b1f: imul rax, r8
    rax = t128;

    // 0x141041b2d: add rdi, rax
    rdi = t129;

    // 0x141041b30: imul rdi, qword ptr [rbp - 0x80]
    rdi = t130;

    // 0x141041b35: mov rax, qword ptr [rbp - 0x88]
    rax = v3096;

    // 0x141041b3c: mov rdx, qword ptr [rbp - 0x98]
    rdx = v4106;

    // 0x141041b43: sub rax, rdx
    rax = v7435;

    // 0x141041b46: imul rax, r14
    rax = v7439;

    // 0x141041b4a: add rax, rdx
    rax = v7447;

    // 0x141041b61: mov rsi, qword ptr [rbp - 0x130]
    rsi = v3109;

    // 0x141041b68: sub rsi, rax
    rsi = t131;

    // 0x141041b75: add rdx, rsi
    rdx = t132;

    // 0x141041b78: imul rdx, r8
    rdx = t133;

    // 0x141041b89: add r8, rdx
    r8 = t134;

    // 0x141041b99: mov rsi, qword ptr [rbp - 0x140]
    rsi = v3122;

    // 0x141041ba0: sub rsi, rax
    rsi = t135;

    // 0x141041bad: add rsi, rdx
    rsi = t136;

    // 0x141041bb0: mov r9, rsi
    r9 = v7542;

    // 0x141041bb3: mov r13, rsi
    r13 = v7542;

    // 0x141041bb6: imul r9, qword ptr [rbp - 0x10]
    r9 = t137;

    // 0x141041bc0: mov rdx, qword ptr [rbp - 0x120]
    rdx = v3992;

    // 0x141041bd3: mov r10, rdx
    r10 = v7560;

    // 0x141041c00: mov r12, qword ptr [rbp - 0x138]
    r12 = v2673;

    // 0x141041c07: mov r14, qword ptr [rbp - 0xd8]
    r14 = v5823;

    // 0x141041c12: mov rbx, qword ptr [rbp - 0x48]
    rbx = v6115;

    // 0x141041c1b: mov rbx, qword ptr [rbp - 0x58]
    rbx = v6338;

    // 0x141041c24: mov rbx, qword ptr [rbp - 0x60]
    rbx = v6594;

    // 0x141041c2d: mov rbx, qword ptr [rbp - 0x28]
    rbx = v6683;

    // 0x141041c39: mov rbx, qword ptr [rbp - 0x38]
    rbx = v6774;

    // 0x141041c5d: mov rcx, qword ptr [rbp - 0x88]
    rcx = v7451;

    // 0x141041c74: setb cl
    rcx = t138;

    // 0x141041c7e: sete bl
    rbx = t139;

    // 0x141041c97: add rax, r9
    rax = t140;

    // 0x141041c9a: sub rsi, rax
    rsi = t141;

    // 0x141041ca7: add rsi, rcx
    rsi = t142;

    // 0x141041cb5: add rsi, rcx
    rsi = t143;

    // 0x141041cb8: sub r13, r9
    r13 = t144;

    // 0x141041cbb: mov r15, qword ptr [rbp - 0x70]
    r15 = v4780;

    // 0x141041cc3: mov r8, qword ptr [rbp - 0x78]
    r8 = v4840;

    // 0x141041cc7: mov rcx, qword ptr [rbp - 0x30]
    rcx = v6564;

    // 0x141041ccb: or rcx, r8
    rcx = v7890;

    // 0x141041cce: sub r13, rsi
    r13 = v7876;

    // 0x141041cd5: add rsi, rax
    rsi = v7826;

    // 0x141041ce2: add rax, rsi
    rax = t145;

    // 0x141041ce5: add rax, r13
    rax = v7923;

    // 0x141041cf0: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v2818;

    // 0x141041cf7: mov rcx, qword ptr [rbp - 0x110]
    rcx = v4566;

    // 0x141041cfe: add rcx, rsi
    rcx = t146;

    // 0x141041d0b: sub rax, rcx
    rax = t147;

    // 0x141041d12: mov rdx, qword ptr [rbp - 0x148]
    rdx = v3135;

    // 0x141041d19: sub rdx, rcx
    rdx = t148;

    // 0x141041d1c: add rcx, rax
    rcx = v7954;

    // 0x141041d1f: sub rdx, rax
    rdx = v7978;

    // 0x141041d2c: sub rax, rcx
    rax = t149;

    // 0x141041d2f: mov r9, qword ptr [rbp - 0x18]
    r9 = v4879;

    // 0x141041d37: add rcx, rax
    rcx = v7986;

    // 0x141041d3a: sub rdx, rax
    rdx = v7994;

    // 0x141041d47: sub rax, rcx
    rax = t150;

    // 0x141041d4a: mov r10, qword ptr [rbp - 0x90]
    r10 = v5244;

    // 0x141041d55: sub rdx, rax
    rdx = v8026;

    // 0x141041d58: mov rdi, rdx
    rdi = v8050;

    // 0x141041d65: add rdx, rdi
    rdx = t151;

    // 0x141041d68: add rax, rcx
    rax = v8018;

    // 0x141041d75: add rcx, rax
    rcx = t152;

    // 0x141041d78: mov rbx, qword ptr [rbp - 0xe0]
    rbx = v5684;

    // 0x141041d83: add rcx, rdx
    rcx = v8080;

    // 0x141041da9: add rdx, rax
    rdx = v8121;

    // 0x141041db3: add rax, qword ptr [rbp - 0xa0]
    rax = v3148;

    // 0x141041dbe: sub rax, rdx
    rax = v8145;

    // 0x141041ddc: add rdx, rax
    rdx = v8177;

    // 0x141041de9: add rax, rdx
    rax = v8189;

    // 0x141041df0: add rax, rcx
    rax = v8191;

    // 0x141041e09: mov r11, qword ptr [rbp - 0xc8]
    r11 = v3055;

    // 0x141041e10: add rax, rsi
    rax = v7950;

    // 0x141041e3f: add rdx, rax
    rdx = v8270;

    // 0x141041e46: add rdx, rcx
    rdx = v8272;

    // 0x141041e5b: mov rcx, qword ptr [rbp - 0x118]
    rcx = v4754;

    // 0x141041e68: mov rdx, rcx
    rdx = v8315;

    // 0x141041e7c: add rcx, rax
    rcx = v8327;

    // 0x141041e91: mov rcx, qword ptr [rbp - 0x10]
    rcx = v4683;

    // 0x141041e95: imul rax, rcx
    rax = t153;

    // 0x141041ea3: imul rdx, rcx
    rdx = t154;

    // 0x141041eb1: add rcx, rdx
    rcx = t155;

    // 0x141041eb8: sub rdx, rcx
    rdx = v8368;

    // 0x141041ec5: add rsi, rdx
    rsi = t156;

    // 0x141041ecc: sub rdx, rsi
    rdx = v8386;

    // 0x141041ed9: add rdi, rdx
    rdi = t157;

    // 0x141041ee0: sub rdx, rdi
    rdx = v8408;

    // 0x141041eed: add r8, rdx
    r8 = t158;

    // 0x141041ef8: sub rdx, r8
    rdx = v8430;

    // 0x141041f05: add r9, rdx
    r9 = t159;

    // 0x141041f0c: sub rdx, r9
    rdx = v8452;

    // 0x141041f19: add r10, rdx
    r10 = t160;

    // 0x141041f20: add rax, r11
    rax = t161;

    // 0x141041f23: add rax, rcx
    rax = v8496;

    // 0x141041f26: add rax, rsi
    rax = v8504;

    // 0x141041f29: add rax, rdi
    rax = v8512;

    // 0x141041f2c: add rax, r8
    rax = v8520;

    // 0x141041f2f: add rax, r9
    rax = v8528;

    // 0x141041f32: add rax, r10
    rax = v8536;

    // 0x141041f35: add rax, r14
    rax = t162;

    // 0x141041f42: add rcx, rax
    rcx = t163;

    // 0x141041f4c: pop rbp
    rbp = v2057;

    // 0x140443c69: mov rsp, r12
    rsp = v7647;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7662;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7675;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v7688;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v2054;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v7701;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v7324;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v2406;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v7405;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v7431;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v7760;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v7513;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7931;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140443c79: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t164;
    *(uint8_t*)0x7fff001fee4e = t165;
    *(uint8_t*)0x7fff001fee4d = t166;
    *(uint8_t*)0x7fff001fee4c = t167;
    *(uint8_t*)0x7fff001fee4b = t168;
    *(uint8_t*)0x7fff001fee4a = t169;
    *(uint8_t*)0x7fff001fee49 = t170;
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
    *(uint8_t*)0x7fff001fee77 = t171;
    *(uint8_t*)0x7fff001fee76 = t172;
    *(uint8_t*)0x7fff001fee75 = t173;
    *(uint8_t*)0x7fff001fee74 = t174;
    *(uint8_t*)0x7fff001fee73 = t175;
    *(uint8_t*)0x7fff001fee72 = t176;
    *(uint8_t*)0x7fff001fee71 = t177;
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
    *(uint8_t*)0x7fff001fee97 = t178;
    *(uint8_t*)0x7fff001fee96 = t179;
    *(uint8_t*)0x7fff001fee95 = t180;
    *(uint8_t*)0x7fff001fee94 = t181;
    *(uint8_t*)0x7fff001fee93 = t182;
    *(uint8_t*)0x7fff001fee92 = t183;
    *(uint8_t*)0x7fff001fee91 = t184;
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
    *(uint8_t*)0x7fff001feecf = t185;
    *(uint8_t*)0x7fff001feece = t186;
    *(uint8_t*)0x7fff001feecd = t187;
    *(uint8_t*)0x7fff001feecc = t188;
    *(uint8_t*)0x7fff001feecb = t189;
    *(uint8_t*)0x7fff001feeca = t190;
    *(uint8_t*)0x7fff001feec9 = t191;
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
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t192;
    *(uint8_t*)0x7fff001fee26 = t193;
    *(uint8_t*)0x7fff001fee25 = t194;
    *(uint8_t*)0x7fff001fee24 = t195;
    *(uint8_t*)0x7fff001fee23 = t196;
    *(uint8_t*)0x7fff001fee22 = t197;
    *(uint8_t*)0x7fff001fee21 = t198;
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
    *(uint8_t*)0x7fff001fef2f = t199;
    *(uint8_t*)0x7fff001fef2e = t200;
    *(uint8_t*)0x7fff001fef2d = t201;
    *(uint8_t*)0x7fff001fef2c = t202;
    *(uint8_t*)0x7fff001fef2b = t203;
    *(uint8_t*)0x7fff001fef2a = t204;
    *(uint8_t*)0x7fff001fef29 = t205;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t206;
    *(uint8_t*)0x7fff001fef3e = t207;
    *(uint8_t*)0x7fff001fef3d = t208;
    *(uint8_t*)0x7fff001fef3c = t209;
    *(uint8_t*)0x7fff001fef3b = t210;
    *(uint8_t*)0x7fff001fef3a = t211;
    *(uint8_t*)0x7fff001fef39 = t212;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t213;
    *(uint8_t*)0x7fff001fef46 = t214;
    *(uint8_t*)0x7fff001fef45 = t215;
    *(uint8_t*)0x7fff001fef44 = t216;
    *(uint8_t*)0x7fff001fef43 = t217;
    *(uint8_t*)0x7fff001fef42 = t218;
    *(uint8_t*)0x7fff001fef41 = t219;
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
    *(uint8_t*)0x7fff001fef67 = t220;
    *(uint8_t*)0x7fff001fef66 = t221;
    *(uint8_t*)0x7fff001fef65 = t222;
    *(uint8_t*)0x7fff001fef64 = t223;
    *(uint8_t*)0x7fff001fef63 = t224;
    *(uint8_t*)0x7fff001fef62 = t225;
    *(uint8_t*)0x7fff001fef61 = t226;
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
    *(uint8_t*)0x7fff001fef97 = t227;
    *(uint8_t*)0x7fff001fef96 = t228;
    *(uint8_t*)0x7fff001fef95 = t229;
    *(uint8_t*)0x7fff001fef94 = t230;
    *(uint8_t*)0x7fff001fef93 = t231;
    *(uint8_t*)0x7fff001fef92 = t232;
    *(uint8_t*)0x7fff001fef91 = t233;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t234;
    *(uint8_t*)0x7fff001fef9e = t235;
    *(uint8_t*)0x7fff001fef9d = t236;
    *(uint8_t*)0x7fff001fef9c = t237;
    *(uint8_t*)0x7fff001fef9b = t238;
    *(uint8_t*)0x7fff001fef9a = t239;
    *(uint8_t*)0x7fff001fef99 = t240;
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
    *(uint8_t*)0x7fff001fefb7 = t241;
    *(uint8_t*)0x7fff001fefb6 = t242;
    *(uint8_t*)0x7fff001fefb5 = t243;
    *(uint8_t*)0x7fff001fefb4 = t244;
    *(uint8_t*)0x7fff001fefb3 = t245;
    *(uint8_t*)0x7fff001fefb2 = t246;
    *(uint8_t*)0x7fff001fefb1 = t247;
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

    // 0x1403ed847: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1413b2e14: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1413b2e22: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x1413b2e34: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2742;

    // 0x1413b2e49: mov qword ptr [r12 + 0x1a8], rdx
    *(uint64_t*)0x7fff001fefe8 = v2757;

    // 0x141040c70: push rbp
    *(uint8_t*)0x7fff001fee37 = t220;
    *(uint8_t*)0x7fff001fee36 = t221;
    *(uint8_t*)0x7fff001fee35 = t222;
    *(uint8_t*)0x7fff001fee34 = t223;
    *(uint8_t*)0x7fff001fee33 = t224;
    *(uint8_t*)0x7fff001fee32 = t225;
    *(uint8_t*)0x7fff001fee31 = t226;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141040c7f: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = 0xe8;
    *(uint8_t*)0x7fff001fed76 = 0x58;
    *(uint8_t*)0x7fff001fed75 = 0x9a;
    *(uint8_t*)0x7fff001fed74 = 0x91;
    *(uint8_t*)0x7fff001fed73 = 0xe2;
    *(uint8_t*)0x7fff001fed72 = 0x61;
    *(uint8_t*)0x7fff001fed71 = 0x85;
    *(uint64_t*)0x7fff001fed70 = v2818;

    // 0x141040c8b: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t248;
    *(uint8_t*)0x7fff001fedee = t249;
    *(uint8_t*)0x7fff001feded = t250;
    *(uint8_t*)0x7fff001fedec = t251;
    *(uint8_t*)0x7fff001fedeb = t252;
    *(uint8_t*)0x7fff001fedea = t253;
    *(uint8_t*)0x7fff001fede9 = t254;
    *(uint64_t*)0x7fff001fede8 = v2831;

    // 0x141040c94: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t255;
    *(uint8_t*)0x7fff001fedde = t256;
    *(uint8_t*)0x7fff001feddd = t257;
    *(uint8_t*)0x7fff001feddc = t258;
    *(uint8_t*)0x7fff001feddb = t259;
    *(uint8_t*)0x7fff001fedda = t260;
    *(uint8_t*)0x7fff001fedd9 = t261;
    *(uint64_t*)0x7fff001fedd8 = v2844;

    // 0x141040cb9: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xfbc417f8569428c7;

    // 0x141040cc3: mov qword ptr [rbp - 0x68], rsi
    *(uint64_t*)0x7fff001fedc8 = v2885;

    // 0x141040cd3: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xfbc417f8569428c8;

    // 0x141040cdd: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v2917;

    // 0x141040ce9: mov qword ptr [rbp - 0xa8], r9
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x7f;
    *(uint8_t*)0x7fff001fed8c = 0xff;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x1f;
    *(uint8_t*)0x7fff001fed89 = 0xf0;
    *(uint64_t*)0x7fff001fed88 = v2932;

    // 0x141040d15: mov qword ptr [rbp - 0x60], rcx
    *(uint64_t*)0x7fff001fedd0 = v2977;

    // 0x141040d34: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = t262;
    *(uint8_t*)0x7fff001fee26 = t263;
    *(uint8_t*)0x7fff001fee25 = t264;
    *(uint8_t*)0x7fff001fee24 = t265;
    *(uint8_t*)0x7fff001fee23 = t266;
    *(uint8_t*)0x7fff001fee22 = t267;
    *(uint8_t*)0x7fff001fee21 = t268;
    *(uint64_t*)0x7fff001fee20 = v3029;

    // 0x141040d40: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = t269;
    *(uint8_t*)0x7fff001fee0e = t270;
    *(uint8_t*)0x7fff001fee0d = t271;
    *(uint8_t*)0x7fff001fee0c = t272;
    *(uint8_t*)0x7fff001fee0b = t273;
    *(uint8_t*)0x7fff001fee0a = t274;
    *(uint8_t*)0x7fff001fee09 = t275;
    *(uint64_t*)0x7fff001fee08 = v3042;

    // 0x141040d4c: mov qword ptr [rbp - 0xc8], r8
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x1;
    *(uint8_t*)0x7fff001fed6b = 0x40;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x3d;
    *(uint64_t*)0x7fff001fed68 = v3055;

    // 0x141040d5b: mov qword ptr [rbp - 0xb8], r8
    *(uint8_t*)0x7fff001fed7f = t276;
    *(uint8_t*)0x7fff001fed7e = t277;
    *(uint8_t*)0x7fff001fed7d = t278;
    *(uint8_t*)0x7fff001fed7c = t279;
    *(uint8_t*)0x7fff001fed7b = t280;
    *(uint8_t*)0x7fff001fed7a = t281;
    *(uint8_t*)0x7fff001fed79 = t282;
    *(uint64_t*)0x7fff001fed78 = v3068;

    // 0x141040d6a: mov qword ptr [rbp - 0x128], r8
    *(uint8_t*)0x7fff001fed0f = t283;
    *(uint8_t*)0x7fff001fed0e = t284;
    *(uint8_t*)0x7fff001fed0d = t285;
    *(uint8_t*)0x7fff001fed0c = t286;
    *(uint8_t*)0x7fff001fed0b = t287;
    *(uint8_t*)0x7fff001fed0a = t288;
    *(uint8_t*)0x7fff001fed09 = t289;
    *(uint64_t*)0x7fff001fed08 = v3081;

    // 0x141040d81: mov qword ptr [rbp - 0x88], r8
    *(uint8_t*)0x7fff001fedaf = t290;
    *(uint8_t*)0x7fff001fedae = t291;
    *(uint8_t*)0x7fff001fedad = t292;
    *(uint8_t*)0x7fff001fedac = t293;
    *(uint8_t*)0x7fff001fedab = t294;
    *(uint8_t*)0x7fff001fedaa = t295;
    *(uint8_t*)0x7fff001feda9 = t296;
    *(uint64_t*)0x7fff001feda8 = v3096;

    // 0x141040d90: mov qword ptr [rbp - 0x130], r10
    *(uint8_t*)0x7fff001fed07 = t297;
    *(uint8_t*)0x7fff001fed06 = t298;
    *(uint8_t*)0x7fff001fed05 = t299;
    *(uint8_t*)0x7fff001fed04 = t300;
    *(uint8_t*)0x7fff001fed03 = t301;
    *(uint8_t*)0x7fff001fed02 = t302;
    *(uint8_t*)0x7fff001fed01 = t303;
    *(uint64_t*)0x7fff001fed00 = v3109;

    // 0x141040d9f: mov qword ptr [rbp - 0x140], r8
    *(uint8_t*)0x7fff001fecf7 = t304;
    *(uint8_t*)0x7fff001fecf6 = t305;
    *(uint8_t*)0x7fff001fecf5 = t306;
    *(uint8_t*)0x7fff001fecf4 = t307;
    *(uint8_t*)0x7fff001fecf3 = t308;
    *(uint8_t*)0x7fff001fecf2 = t309;
    *(uint8_t*)0x7fff001fecf1 = t310;
    *(uint64_t*)0x7fff001fecf0 = v3122;

    // 0x141040dae: mov qword ptr [rbp - 0x148], r8
    *(uint8_t*)0x7fff001fecef = 0x93;
    *(uint8_t*)0x7fff001fecee = 0x89;
    *(uint8_t*)0x7fff001feced = 0xf7;
    *(uint8_t*)0x7fff001fecec = 0x48;
    *(uint8_t*)0x7fff001feceb = 0xf7;
    *(uint8_t*)0x7fff001fecea = 0x37;
    *(uint8_t*)0x7fff001fece9 = 0xd0;
    *(uint64_t*)0x7fff001fece8 = v3135;

    // 0x141040dbd: mov qword ptr [rbp - 0xa0], r8
    *(uint8_t*)0x7fff001fed97 = 0xd1;
    *(uint8_t*)0x7fff001fed96 = 0x7e;
    *(uint8_t*)0x7fff001fed95 = 0xc8;
    *(uint8_t*)0x7fff001fed94 = 0x2d;
    *(uint8_t*)0x7fff001fed93 = 0x9a;
    *(uint8_t*)0x7fff001fed92 = 0x51;
    *(uint8_t*)0x7fff001fed91 = 0x26;
    *(uint64_t*)0x7fff001fed90 = v3148;

    // 0x141040dce: mov byte ptr [r8 + rax], cl
    *(uint8_t*)0x7fff001ff020 = 0x0;

    // 0x141040de2: mov qword ptr [rbp - 0x40], r9
    *(uint8_t*)0x7fff001fedf7 = 0x19;
    *(uint8_t*)0x7fff001fedf6 = 0x80;
    *(uint8_t*)0x7fff001fedf5 = 0x9a;
    *(uint8_t*)0x7fff001fedf4 = 0x37;
    *(uint8_t*)0x7fff001fedf3 = 0xc9;
    *(uint8_t*)0x7fff001fedf2 = 0x51;
    *(uint8_t*)0x7fff001fedf1 = 0xcb;
    *(uint64_t*)0x7fff001fedf0 = v3010;

    // 0x141040de6: mov r9d, r10d
    *(bytes<0>*)<sym> = t311;

    // 0x141040de9: shr r9d, 0x1f
    *(bytes<0>*)<sym> = t312;

    // 0x141040e1b: cmp r13, r11
    *(bytes<0>*)<sym> = 0xbe682e0aba4ae194;

    // 0x141040e21: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v3245;

    // 0x141040e28: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fedb7 = t313;
    *(uint8_t*)0x7fff001fedb6 = t314;
    *(uint8_t*)0x7fff001fedb5 = t315;
    *(uint8_t*)0x7fff001fedb4 = t316;
    *(uint8_t*)0x7fff001fedb3 = t317;
    *(uint8_t*)0x7fff001fedb2 = t318;
    *(uint8_t*)0x7fff001fedb1 = t319;
    *(uint64_t*)0x7fff001fedb0 = v3094;

    // 0x141040e6f: mov qword ptr [rbp - 0x138], r12
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x7f;
    *(uint8_t*)0x7fff001fecfc = 0xff;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x1f;
    *(uint8_t*)0x7fff001fecf9 = 0xee;
    *(uint64_t*)0x7fff001fecf8 = v2673;

    // 0x141040e79: cmp r8d, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141040e91: mov qword ptr [rbp - 0x50], rdx
    *(uint64_t*)0x7fff001fede0 = v3330;

    // 0x141040e99: test r10d, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141040ecc: mov qword ptr [rbp - 0x38], r9
    *(uint8_t*)0x7fff001fedff = t320;
    *(uint8_t*)0x7fff001fedfe = t321;
    *(uint8_t*)0x7fff001fedfd = t322;
    *(uint8_t*)0x7fff001fedfc = t323;
    *(uint8_t*)0x7fff001fedfb = t324;
    *(uint8_t*)0x7fff001fedfa = t325;
    *(uint8_t*)0x7fff001fedf9 = t326;
    *(uint64_t*)0x7fff001fedf8 = v3193;

    // 0x141040eee: cmp r10d, 0x30
    *(bytes<0>*)<sym> = 0x0;

    // 0x141040f03: test ecx, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141040f95: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v3620;

    // 0x141040fce: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = 0x97;
    *(uint8_t*)0x7fff001fed36 = 0xf6;
    *(uint8_t*)0x7fff001fed35 = 0xf5;
    *(uint8_t*)0x7fff001fed34 = 0x6f;
    *(uint8_t*)0x7fff001fed33 = 0xbf;
    *(uint8_t*)0x7fff001fed32 = 0xad;
    *(uint8_t*)0x7fff001fed31 = 0xef;
    *(uint64_t*)0x7fff001fed30 = v3828;

    // 0x141041015: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = 0xc9;
    *(uint8_t*)0x7fff001fed3e = 0xc0;
    *(uint8_t*)0x7fff001fed3d = 0xac;
    *(uint8_t*)0x7fff001fed3c = 0x97;
    *(uint8_t*)0x7fff001fed3b = 0xb7;
    *(uint8_t*)0x7fff001fed3a = 0xd7;
    *(uint8_t*)0x7fff001fed39 = 0xa0;
    *(uint64_t*)0x7fff001fed38 = v3908;

    // 0x14104104d: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v3992;

    // 0x141041127: mov qword ptr [rbp - 0x108], rdx
    *(uint8_t*)0x7fff001fed2f = 0x8a;
    *(uint8_t*)0x7fff001fed2e = 0x10;
    *(uint8_t*)0x7fff001fed2d = 0x94;
    *(uint8_t*)0x7fff001fed2c = 0xe1;
    *(uint8_t*)0x7fff001fed2b = 0x56;
    *(uint8_t*)0x7fff001fed2a = 0xe5;
    *(uint8_t*)0x7fff001fed29 = 0x73;
    *(uint64_t*)0x7fff001fed28 = v4236;

    // 0x141041148: mov qword ptr [rbp - 0x98], r8
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v4106;

    // 0x14104123a: mov qword ptr [rbp - 0xe8], rsi
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v4547;

    // 0x141041244: mov qword ptr [rbp - 0x110], r10
    *(uint8_t*)0x7fff001fed27 = t327;
    *(uint8_t*)0x7fff001fed26 = t328;
    *(uint8_t*)0x7fff001fed25 = t329;
    *(uint8_t*)0x7fff001fed24 = t330;
    *(uint8_t*)0x7fff001fed23 = t331;
    *(uint8_t*)0x7fff001fed22 = t332;
    *(uint8_t*)0x7fff001fed21 = t333;
    *(uint64_t*)0x7fff001fed20 = v4566;

    // 0x141041299: cmp r9, rax
    *(bytes<0>*)<sym> = t334;

    // 0x1410412a4: and eax, ebx
    *(bytes<0>*)<sym> = t335;

    // 0x1410412a9: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t336;
    *(uint8_t*)0x7fff001fee26 = t337;
    *(uint8_t*)0x7fff001fee25 = t338;
    *(uint8_t*)0x7fff001fee24 = t339;
    *(uint8_t*)0x7fff001fee23 = t340;
    *(uint8_t*)0x7fff001fee22 = t341;
    *(uint8_t*)0x7fff001fee21 = t342;
    *(uint64_t*)0x7fff001fee20 = v4683;

    // 0x1410412dd: mov qword ptr [rbp - 0x118], rsi
    *(uint8_t*)0x7fff001fed1f = 0xa6;
    *(uint8_t*)0x7fff001fed1e = 0xd0;
    *(uint8_t*)0x7fff001fed1d = 0xdd;
    *(uint8_t*)0x7fff001fed1c = 0xe;
    *(uint8_t*)0x7fff001fed1b = 0x63;
    *(uint8_t*)0x7fff001fed1a = 0x63;
    *(uint8_t*)0x7fff001fed19 = 0xe4;
    *(uint64_t*)0x7fff001fed18 = v4754;

    // 0x1410412f0: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v4780;

    // 0x14104131e: mov qword ptr [rbp - 0x78], r12
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v4840;

    // 0x141041332: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v4879;

    // 0x14104140b: mov byte ptr [rbp - 1], cl
    *(uint8_t*)0x7fff001fee2f = 0x62;

    // 0x14104141b: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v5137;

    // 0x141041468: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xc32ebeb769975392;

    // 0x1410414aa: mov qword ptr [rbp - 0xf0], r8
    *(uint8_t*)0x7fff001fed47 = 0x95;
    *(uint8_t*)0x7fff001fed46 = 0x83;
    *(uint8_t*)0x7fff001fed45 = 0xd8;
    *(uint8_t*)0x7fff001fed44 = 0xdc;
    *(uint8_t*)0x7fff001fed43 = 0x6a;
    *(uint8_t*)0x7fff001fed42 = 0x8f;
    *(uint8_t*)0x7fff001fed41 = 0xc9;
    *(uint64_t*)0x7fff001fed40 = v5302;

    // 0x1410415ba: cmp r10, rax
    *(bytes<0>*)<sym> = 0x9f572d21530f994b;

    // 0x1410415f8: mov qword ptr [rbp - 0x20], r10
    *(uint8_t*)0x7fff001fee17 = 0x6c;
    *(uint8_t*)0x7fff001fee16 = 0x3f;
    *(uint8_t*)0x7fff001fee15 = 0xba;
    *(uint8_t*)0x7fff001fee14 = 0x25;
    *(uint8_t*)0x7fff001fee13 = 0xe3;
    *(uint8_t*)0x7fff001fee12 = 0x42;
    *(uint8_t*)0x7fff001fee11 = 0x60;
    *(uint64_t*)0x7fff001fee10 = v5702;

    // 0x14104163c: mov qword ptr [rbp - 0xe0], rdx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v5684;

    // 0x141041646: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = t343;
    *(uint8_t*)0x7fff001fed5e = t344;
    *(uint8_t*)0x7fff001fed5d = t345;
    *(uint8_t*)0x7fff001fed5c = t346;
    *(uint8_t*)0x7fff001fed5b = t347;
    *(uint8_t*)0x7fff001fed5a = t348;
    *(uint8_t*)0x7fff001fed59 = t349;
    *(uint64_t*)0x7fff001fed58 = v5823;

    // 0x141041728: mov qword ptr [rbp - 0x90], r12
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v5244;

    // 0x141041736: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t350;
    *(uint8_t*)0x7fff001fedee = t351;
    *(uint8_t*)0x7fff001feded = t352;
    *(uint8_t*)0x7fff001fedec = t353;
    *(uint8_t*)0x7fff001fedeb = t354;
    *(uint8_t*)0x7fff001fedea = t355;
    *(uint8_t*)0x7fff001fede9 = t356;
    *(uint64_t*)0x7fff001fede8 = v6115;

    // 0x1410417c3: mov qword ptr [rbp - 0xd0], rbx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v6093;

    // 0x1410417d1: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t357;
    *(uint8_t*)0x7fff001fedde = t358;
    *(uint8_t*)0x7fff001feddd = t359;
    *(uint8_t*)0x7fff001feddc = t360;
    *(uint8_t*)0x7fff001feddb = t361;
    *(uint8_t*)0x7fff001fedda = t362;
    *(uint8_t*)0x7fff001fedd9 = t363;
    *(uint64_t*)0x7fff001fedd8 = v6338;

    // 0x14104189e: mov qword ptr [rbp - 0x30], rbx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v6564;

    // 0x1410418a5: mov qword ptr [rbp - 0x60], rsi
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x60;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x4;
    *(uint64_t*)0x7fff001fedd0 = v6594;

    // 0x1410418e7: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t364;
    *(uint8_t*)0x7fff001fee0e = t365;
    *(uint8_t*)0x7fff001fee0d = t366;
    *(uint8_t*)0x7fff001fee0c = t367;
    *(uint8_t*)0x7fff001fee0b = t368;
    *(uint8_t*)0x7fff001fee0a = t369;
    *(uint8_t*)0x7fff001fee09 = t370;
    *(uint64_t*)0x7fff001fee08 = v6683;

    // 0x1410418ee: mov qword ptr [rbp - 0x50], r13
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v6702;

    // 0x1410418f8: movzx ecx, al
    *(bytes<0>*)<sym> = t371;
    *(bytes<0>*)<sym> = t372;

    // 0x141041901: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = t373;
    *(uint8_t*)0x7fff001fedce = t374;
    *(uint8_t*)0x7fff001fedcd = t375;
    *(uint8_t*)0x7fff001fedcc = t376;
    *(uint8_t*)0x7fff001fedcb = t377;
    *(uint8_t*)0x7fff001fedca = t378;
    *(uint8_t*)0x7fff001fedc9 = t379;
    *(uint64_t*)0x7fff001fedc8 = v6740;

    // 0x141041928: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t380;
    *(uint8_t*)0x7fff001fedfe = t381;
    *(uint8_t*)0x7fff001fedfd = t382;
    *(uint8_t*)0x7fff001fedfc = t383;
    *(uint8_t*)0x7fff001fedfb = t384;
    *(uint8_t*)0x7fff001fedfa = t385;
    *(uint8_t*)0x7fff001fedf9 = t386;
    *(uint64_t*)0x7fff001fedf8 = v6774;

    // 0x14104199f: cmp ebx, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1410419a6: cmp ecx, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1410419e1: cmp r13d, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1410419e8: test edi, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1410419fe: test r15d, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141041a0c: cmp ebx, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141041a2a: mov qword ptr [rdi + r10], r15
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x0;
    *(uint8_t*)0x7fff001ff00b = 0x0;
    *(uint8_t*)0x7fff001ff00a = 0x0;
    *(uint8_t*)0x7fff001ff009 = 0x0;
    *(uint64_t*)0x7fff001ff008 = v7104;

    // 0x141041b4d: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = t387;
    *(uint8_t*)0x7fff001fedae = t388;
    *(uint8_t*)0x7fff001fedad = t389;
    *(uint8_t*)0x7fff001fedac = t390;
    *(uint8_t*)0x7fff001fedab = t391;
    *(uint8_t*)0x7fff001fedaa = t392;
    *(uint8_t*)0x7fff001feda9 = t393;
    *(uint64_t*)0x7fff001feda8 = v7451;

    // 0x141041bdd: cmp esi, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141041bfd: cmp r12d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141041c0e: mov qword ptr [r12], r14
    *(uint8_t*)0x7fff001fee47 = t394;
    *(uint8_t*)0x7fff001fee46 = t395;
    *(uint8_t*)0x7fff001fee45 = t396;
    *(uint8_t*)0x7fff001fee44 = t397;
    *(uint8_t*)0x7fff001fee43 = t398;
    *(uint8_t*)0x7fff001fee42 = t399;
    *(uint8_t*)0x7fff001fee41 = t400;
    *(uint64_t*)0x7fff001fee40 = v7649;

    // 0x141041c16: mov qword ptr [r12 + 8], rbx
    *(uint8_t*)0x7fff001fee4f = t401;
    *(uint8_t*)0x7fff001fee4e = t402;
    *(uint8_t*)0x7fff001fee4d = t403;
    *(uint8_t*)0x7fff001fee4c = t404;
    *(uint8_t*)0x7fff001fee4b = t405;
    *(uint8_t*)0x7fff001fee4a = t406;
    *(uint8_t*)0x7fff001fee49 = t407;
    *(uint64_t*)0x7fff001fee48 = v7662;

    // 0x141041c1f: mov qword ptr [r12 + 0x30], rbx
    *(uint8_t*)0x7fff001fee77 = t408;
    *(uint8_t*)0x7fff001fee76 = t409;
    *(uint8_t*)0x7fff001fee75 = t410;
    *(uint8_t*)0x7fff001fee74 = t411;
    *(uint8_t*)0x7fff001fee73 = t412;
    *(uint8_t*)0x7fff001fee72 = t413;
    *(uint8_t*)0x7fff001fee71 = t414;
    *(uint64_t*)0x7fff001fee70 = v7675;

    // 0x141041c28: mov qword ptr [r12 + 0x48], rbx
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x60;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x4;
    *(uint64_t*)0x7fff001fee88 = v7688;

    // 0x141041c31: mov qword ptr [r12 + 0x88], rbx
    *(uint8_t*)0x7fff001feecf = t415;
    *(uint8_t*)0x7fff001feece = t416;
    *(uint8_t*)0x7fff001feecd = t417;
    *(uint8_t*)0x7fff001feecc = t418;
    *(uint8_t*)0x7fff001feecb = t419;
    *(uint8_t*)0x7fff001feeca = t420;
    *(uint8_t*)0x7fff001feec9 = t421;
    *(uint64_t*)0x7fff001feec8 = v7701;

    // 0x141041c3d: mov qword ptr [r12 + 0xa8], rbx
    *(uint8_t*)0x7fff001feeef = t422;
    *(uint8_t*)0x7fff001feeee = t423;
    *(uint8_t*)0x7fff001feeed = t424;
    *(uint8_t*)0x7fff001feeec = t425;
    *(uint8_t*)0x7fff001feeeb = t426;
    *(uint8_t*)0x7fff001feeea = t427;
    *(uint8_t*)0x7fff001feee9 = t428;
    *(uint64_t*)0x7fff001feee8 = v7714;

    // 0x141041c45: mov qword ptr [r12 + 0xe8], r15
    *(uint8_t*)0x7fff001fef2f = t429;
    *(uint8_t*)0x7fff001fef2e = t430;
    *(uint8_t*)0x7fff001fef2d = t431;
    *(uint8_t*)0x7fff001fef2c = t432;
    *(uint8_t*)0x7fff001fef2b = t433;
    *(uint8_t*)0x7fff001fef2a = t434;
    *(uint8_t*)0x7fff001fef29 = t435;
    *(uint64_t*)0x7fff001fef28 = v7324;

    // 0x141041c4d: mov qword ptr [r12 + 0xf8], rcx
    *(uint8_t*)0x7fff001fef3f = t436;
    *(uint8_t*)0x7fff001fef3e = t437;
    *(uint8_t*)0x7fff001fef3d = t438;
    *(uint8_t*)0x7fff001fef3c = t439;
    *(uint8_t*)0x7fff001fef3b = t440;
    *(uint8_t*)0x7fff001fef3a = t441;
    *(uint8_t*)0x7fff001fef39 = t442;
    *(uint64_t*)0x7fff001fef38 = v7405;

    // 0x141041c55: mov qword ptr [r12 + 0x120], rdi
    *(uint8_t*)0x7fff001fef67 = t443;
    *(uint8_t*)0x7fff001fef66 = t444;
    *(uint8_t*)0x7fff001fef65 = t445;
    *(uint8_t*)0x7fff001fef64 = t446;
    *(uint8_t*)0x7fff001fef63 = t447;
    *(uint8_t*)0x7fff001fef62 = t448;
    *(uint8_t*)0x7fff001fef61 = t449;
    *(uint64_t*)0x7fff001fef60 = v7431;

    // 0x141041c64: mov qword ptr [r12 + 0x150], rcx
    *(uint8_t*)0x7fff001fef97 = t450;
    *(uint8_t*)0x7fff001fef96 = t451;
    *(uint8_t*)0x7fff001fef95 = t452;
    *(uint8_t*)0x7fff001fef94 = t453;
    *(uint8_t*)0x7fff001fef93 = t454;
    *(uint8_t*)0x7fff001fef92 = t455;
    *(uint8_t*)0x7fff001fef91 = t456;
    *(uint64_t*)0x7fff001fef90 = v7760;

    // 0x141041c6c: mov qword ptr [r12 + 0x158], r8
    *(uint8_t*)0x7fff001fef9f = t457;
    *(uint8_t*)0x7fff001fef9e = t458;
    *(uint8_t*)0x7fff001fef9d = t459;
    *(uint8_t*)0x7fff001fef9c = t460;
    *(uint8_t*)0x7fff001fef9b = t461;
    *(uint8_t*)0x7fff001fef9a = t462;
    *(uint8_t*)0x7fff001fef99 = t463;
    *(uint64_t*)0x7fff001fef98 = v7513;

    // 0x141041c77: test r10d, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141041ce8: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t464;
    *(uint8_t*)0x7fff001fefb6 = t465;
    *(uint8_t*)0x7fff001fefb5 = t466;
    *(uint8_t*)0x7fff001fefb4 = t467;
    *(uint8_t*)0x7fff001fefb3 = t468;
    *(uint8_t*)0x7fff001fefb2 = t469;
    *(uint8_t*)0x7fff001fefb1 = t470;
    *(uint64_t*)0x7fff001fefb0 = v7931;

    // 0x141041d86: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t471;
    *(uint8_t*)0x7fff001fefde = t472;
    *(uint8_t*)0x7fff001fefdd = t473;
    *(uint8_t*)0x7fff001fefdc = t474;
    *(uint8_t*)0x7fff001fefdb = t475;
    *(uint8_t*)0x7fff001fefda = t476;
    *(uint8_t*)0x7fff001fefd9 = t477;
    *(uint64_t*)0x7fff001fefd8 = v8094;

    // 0x141041df3: mov qword ptr [r12 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = 0xb5;
    *(uint8_t*)0x7fff001fefe6 = 0x97;
    *(uint8_t*)0x7fff001fefe5 = 0x69;
    *(uint8_t*)0x7fff001fefe4 = 0x81;
    *(uint8_t*)0x7fff001fefe3 = 0x1a;
    *(uint8_t*)0x7fff001fefe2 = 0xf8;
    *(uint8_t*)0x7fff001fefe1 = 0xd7;
    *(uint64_t*)0x7fff001fefe0 = v8203;

    // 0x141041e49: mov qword ptr [r12 + 0x1a8], rdx
    *(uint8_t*)0x7fff001fefef = 0x48;
    *(uint8_t*)0x7fff001fefee = 0x93;
    *(uint8_t*)0x7fff001fefed = 0xc;
    *(uint8_t*)0x7fff001fefec = 0xe2;
    *(uint8_t*)0x7fff001fefeb = 0x85;
    *(uint8_t*)0x7fff001fefea = 0xa2;
    *(uint8_t*)0x7fff001fefe9 = 0xc;
    *(uint64_t*)0x7fff001fefe8 = v8284;

    // 0x141041e7f: mov qword ptr [r12 + 0x1b0], rcx
    *(uint8_t*)0x7fff001feff7 = 0x57;
    *(uint8_t*)0x7fff001feff6 = 0x3c;
    *(uint8_t*)0x7fff001feff5 = 0x32;
    *(uint8_t*)0x7fff001feff4 = 0x60;
    *(uint8_t*)0x7fff001feff3 = 0x55;
    *(uint8_t*)0x7fff001feff2 = 0xf3;
    *(uint8_t*)0x7fff001feff1 = 0xf9;
    *(uint64_t*)0x7fff001feff0 = v8339;

    // 0x140443c6c: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x44;
    *(uint8_t*)0x7fff001fee39 = 0x3c;
    *(uint64_t*)0x7fff001fee38 = 0x140443c71;

    // 0x140443c79: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x44;
    *(uint8_t*)0x7fff001feff9 = 0x3c;
    *(uint64_t*)0x7fff001feff8 = 0x140443c7d;

    // 0x15ea: add byte ptr [rax], al
    *(uint8_t*)0x0 = 0x0;
```
