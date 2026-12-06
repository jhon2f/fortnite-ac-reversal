# Devirtualized pseudocode — chain bdll_1803e35d8

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803e35d8` |
| seed | `0xd0142819e9df4236` |
| insns_emulated | `1042` |
| expected_insns | `950` |
| halt_reason | `cpu_fault=1 (disasm='div r8' va=0x18014a1f0)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x18014a1f0` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 919 |
| raw mem_writes | 1300 |
| stmts after lifting | 2219 |
| constant-only writes before fold | 1133 |
| constant-only writes after fold  | 1133 |
| byte-stores coalesced | 129 |
| stmts killed by DCE | 552 |
| CSE duplicate RHS avoided | 7 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.06 |

## Final register state (meta.final_regs)

```
   rax = 0xffffffffffffffff
   rcx = 0x24a2e77ac7c363c1
   rdx = 0xa2b169eda944200
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefe0
   rip = 0x18014a1f0
```

## CSE common sub-expressions

```
    t1 = (v2852 - v2818)
    t2 = (v2877 + v2856)
    t3 = (v2877 + v2908)
    t4 = (v2923 - v2818)
    t5 = (v2942 - v2887)
    t6 = (v2824 + v2818)
    t7 = (v2958 + v2887)
    t8 = (v2966 + v2998)
    t9 = (v3499 - v3051)
   t10 = (v3477 + v3512)
   t11 = (v3531 - v3495)
   t12 = (v3555 + v3563)
   t13 = (v3577 - v3584)
   t14 = (v3594 + v3586)
   t15 = (v3604 + v3584)
   t16 = (v3756 + v3765)
   t17 = (v3767 - v3736)
   t18 = (v3783 + v3775)
   t19 = (v3806 + v3812)
   t20 = (v4072 + v3765)
   t21 = (v4092 - v4030)
   t22 = (v4108 + v4100)
   t23 = (v4158 - v4154)
   t24 = (v4207 + v4203)
   t25 = (v4232 - v4203)
   t26 = (v4247 + v4239)
   t27 = (v4259 ^ v4257)
   t28 = (v4261 * v4257)
   t29 = (v4272 >> 0x3c)
   t30 = (v4281 >> 0x20)
   t31 = (v4283 >> (zext<64>(extract<7:0>(v4274)) & 0x3f))
   t32 = (v4299 ^ v4297)
   t33 = (v4301 * v4297)
   t34 = (v4312 >> 0x3c)
   t35 = (v4321 >> 0x20)
   t36 = (v4323 >> (zext<64>(extract<7:0>(v4314)) & 0x3f))
   t37 = (v4290 ^ v4268)
   t38 = (v4337 * v4257)
   t39 = (v4330 ^ v4308)
   t40 = (v4348 * v4297)
   t41 = (v4344 ^ v4355)
   t42 = (v4366 + v4359)
   t43 = (v4378 ^ v4376)
   t44 = (v4380 * v4376)
   t45 = (v4391 >> 0x3c)
   t46 = (v4400 >> 0x20)
   t47 = (v4402 >> (zext<64>(extract<7:0>(v4393)) & 0x3f))
   t48 = (v4409 ^ v4387)
   t49 = (v4416 * v4376)
   t50 = (v4423 ^ v4355)
   t51 = (v4434 ^ v4427)
   t52 = (v4445 ^ v4443)
   t53 = (v4447 * v4443)
   t54 = (v4458 >> 0x3c)
   t55 = (v4467 >> 0x20)
   t56 = (v4469 >> (zext<64>(extract<7:0>(v4460)) & 0x3f))
   t57 = (v4476 ^ v4454)
   t58 = (v4483 * v4443)
   t59 = (v4490 ^ v4355)
   t60 = (v4501 ^ v4494)
   t61 = (v4209 - v4510)
   t62 = (v4503 | v4436)
   t63 = concat(0x0, ((v4573 == 1) ? 0x1 : 0x0))
   t64 = (v4579 ^ v4577)
   t65 = (v4581 * v4577)
   t66 = (v4592 >> 0x3c)
   t67 = (v4601 >> 0x20)
   t68 = (v4603 >> (zext<64>(extract<7:0>(v4594)) & 0x3f))
   t69 = (v4610 ^ v4588)
   t70 = (v4617 * v4577)
   t71 = (v4624 ^ v4355)
   t72 = concat(0x0, ((v4643 == 1) ? 0x1 : 0x0))
   t73 = zext<?>(v4649)
   t74 = (v4368 * v4657)
   t75 = (v4883 - v4857)
   t76 = (v4893 + v4857)
   t77 = (v5061 - v5068)
   t78 = (v5084 + v5076)
   t79 = (v5304 - v5138)
   t80 = (v5506 - v5138)
   t81 = (v5508 - v5327)
   t82 = (v5524 + v5516)
   t83 = (v5736 + v5138)
   t84 = (v5746 - v5738)
   t85 = (v5975 - v5138)
   t86 = (v5982 - v5327)
   t87 = (v5998 - v5769)
   t88 = (v6014 + v6006)
   t89 = (v5738 + v2792)
   t90 = (v6024 + v5769)
   t91 = (v6040 + v6032)
   t92 = (v6083 * v6085)
   t93 = (v6134 * v6085)
   t94 = (v6140 + v6136)
   t95 = (v6194 - v6091)
   t96 = (v6087 + v6204)
   t97 = (v6075 - v6219)
   t98 = (v6246 ^ v3079)
   t99 = (v6274 - v3736)
  t100 = (v6284 + v6276)
  t101 = (v6305 + v3248)
  t102 = (v6136 - v6154)
  t103 = (v6334 + v6326)
  t104 = (v6367 + v6359)
  t105 = (v6359 - v6377)
  t106 = (v6400 + v6392)
  t107 = (v6435 + v6427)
  t108 = (v6427 - v6447)
  t109 = (v6470 + v6462)
  t110 = (v6480 - v6261)
  t111 = (v6490 * v6085)
  t112 = (v6498 * v6085)
  t113 = (v6504 * v6085)
  t114 = (v6514 * v6085)
  t115 = (v6548 * v6085)
  t116 = (v6556 | v6176)
  t117 = (v6570 | v6445)
  t118 = -(v6638)
  t119 = (v6648 - v6656)
  t120 = (v6656 + v6638)
  t121 = (v6674 + v6682)
  t122 = (v6741 - v6743)
  t123 = (v6745 - v6494)
  t124 = (v6494 + v6743)
  t125 = (v6494 + v6761)
  t126 = (v6739 - v6767)
  t127 = (v6492 - v6767)
  t128 = (v6791 - v6743)
  t129 = (v6801 * v6793)
  t130 = (v6793 - v6767)
  t131 = (v6761 + v6765)
  t132 = (v6775 + v6838)
  t133 = (v6856 - v6743)
  t134 = (v6864 + v6872)
  t135 = (v6783 - v6884)
  t136 = (v6818 - v6884)
  t137 = (v6826 + v6884)
  t138 = (v6924 + v6934)
  t139 = (v6980 - v6500)
  t140 = (v6996 + v6988)
  t141 = (v6500 + v7015)
  t142 = (v7021 - v7019)
  t143 = (v7023 + v7008)
  t144 = (v7031 - v6970)
  t145 = (v7047 + v7039)
  t146 = (v7057 - v7019)
  t147 = (v7067 - v7019)
  t148 = (v6500 + v3812)
  t149 = (v7077 + v7015)
  t150 = (v7059 - v7095)
  t151 = (v7069 - v7095)
  t152 = (v7085 + v7095)
  t153 = (v7137 + v7145)
  t154 = (v7170 + v6506)
  t155 = (v6959 - v7172)
  t156 = (v7188 + v7180)
  t157 = (v7210 - v7202)
  t158 = (v7200 + v7222)
  t159 = (v7236 - v7226)
  t160 = (v7008 - v7172)
  t161 = (v7259 - v7269)
  t162 = (v7281 + v7273)
  t163 = (v7291 - v6506)
  t164 = (v6506 + v3428)
  t165 = (v7293 - v7269)
  t166 = (v7301 + v7269)
  t167 = (v7309 - v7325)
  t168 = (v7317 + v7325)
  t169 = (v7337 + v7347)
  t170 = (v7372 - v7220)
  t171 = (v7220 + v7234)
  t172 = (v7374 - v7234)
  t173 = (v7408 + v7392)
  t174 = (v7433 - v7431)
  t175 = (v6731 + v7435)
  t176 = (v7435 + v6838)
  t177 = (v7455 - v7451)
  t178 = (v7463 + v7471)
  t179 = (v7481 + v7451)
  t180 = (v7431 + v7485)
  t181 = -(v7485)
  t182 = (v7509 + v7493)
  t183 = (v7532 + v6254)
  t184 = (v6563 * v4051)
  t185 = (v7557 - v7553)
  t186 = (v7553 + v4131)
  t187 = (v7571 + v7567)
  t188 = (v6550 + v3010)
  t189 = (v7627 + v6150)
  t190 = (v7643 + v6377)
  t191 = (v7659 + v6447)
  t192 = (v7683 + v7675)
  t193 = (v7685 + v6054)
  t194 = (v7847 * v7845)
  t195 = (v7853 >> 0x20)
  t196 = (v7862 >> 0x3c)
  t197 = (v7855 >> (zext<64>(extract<7:0>(v7864)) & 0x3f))
  t198 = (v7871 ^ v7849)
  t199 = (v7878 * v7845)
  t200 = (v7885 ^ v7843)
  t201 = (v7896 * v7889)
  t202 = (v7902 ^ v7898)
  t203 = (v7889 * v7919)
  t204 = (v7925 ^ v7921)
  t205 = (v7944 * v7841)
  t206 = extract<127:64>((zext<?>(v7944) * zext<?>(v7841)))
  t207 = extract<63:0>(bvudiv(concat(v7947, v7946), zext<?>(v7733)))
  t208 = extract<63:0>(bvurem(concat(v7947, v7946), zext<?>(v7733)))
  t209 = extract<63:56>(v2059)
  t210 = extract<55:48>(v2059)
  t211 = extract<47:40>(v2059)
  t212 = extract<39:32>(v2059)
  t213 = extract<31:24>(v2059)
  t214 = extract<23:16>(v2059)
  t215 = extract<15:8>(v2059)
  t216 = extract<63:56>(v2050)
  t217 = extract<55:48>(v2050)
  t218 = extract<47:40>(v2050)
  t219 = extract<39:32>(v2050)
  t220 = extract<31:24>(v2050)
  t221 = extract<23:16>(v2050)
  t222 = extract<15:8>(v2050)
  t223 = extract<63:56>(v2056)
  t224 = extract<55:48>(v2056)
  t225 = extract<47:40>(v2056)
  t226 = extract<39:32>(v2056)
  t227 = extract<31:24>(v2056)
  t228 = extract<23:16>(v2056)
  t229 = extract<15:8>(v2056)
  t230 = extract<63:56>(v2048)
  t231 = extract<55:48>(v2048)
  t232 = extract<47:40>(v2048)
  t233 = extract<39:32>(v2048)
  t234 = extract<31:24>(v2048)
  t235 = extract<23:16>(v2048)
  t236 = extract<15:8>(v2048)
  t237 = extract<63:56>(v2049)
  t238 = extract<55:48>(v2049)
  t239 = extract<47:40>(v2049)
  t240 = extract<39:32>(v2049)
  t241 = extract<31:24>(v2049)
  t242 = extract<23:16>(v2049)
  t243 = extract<15:8>(v2049)
  t244 = extract<63:56>(v2055)
  t245 = extract<55:48>(v2055)
  t246 = extract<47:40>(v2055)
  t247 = extract<39:32>(v2055)
  t248 = extract<31:24>(v2055)
  t249 = extract<23:16>(v2055)
  t250 = extract<15:8>(v2055)
  t251 = extract<63:56>(v2054)
  t252 = extract<55:48>(v2054)
  t253 = extract<47:40>(v2054)
  t254 = extract<39:32>(v2054)
  t255 = extract<31:24>(v2054)
  t256 = extract<23:16>(v2054)
  t257 = extract<15:8>(v2054)
  t258 = extract<63:56>(v2051)
  t259 = extract<55:48>(v2051)
  t260 = extract<47:40>(v2051)
  t261 = extract<39:32>(v2051)
  t262 = extract<31:24>(v2051)
  t263 = extract<23:16>(v2051)
  t264 = extract<15:8>(v2051)
  t265 = extract<63:56>(v2247)
  t266 = extract<55:48>(v2247)
  t267 = extract<47:40>(v2247)
  t268 = extract<39:32>(v2247)
  t269 = extract<31:24>(v2247)
  t270 = extract<23:16>(v2247)
  t271 = extract<15:8>(v2247)
  t272 = extract<63:56>(v2058)
  t273 = extract<55:48>(v2058)
  t274 = extract<47:40>(v2058)
  t275 = extract<39:32>(v2058)
  t276 = extract<31:24>(v2058)
  t277 = extract<23:16>(v2058)
  t278 = extract<15:8>(v2058)
  t279 = extract<63:56>(v2053)
  t280 = extract<55:48>(v2053)
  t281 = extract<47:40>(v2053)
  t282 = extract<39:32>(v2053)
  t283 = extract<31:24>(v2053)
  t284 = extract<23:16>(v2053)
  t285 = extract<15:8>(v2053)
  t286 = extract<63:56>(v2057)
  t287 = extract<55:48>(v2057)
  t288 = extract<47:40>(v2057)
  t289 = extract<39:32>(v2057)
  t290 = extract<31:24>(v2057)
  t291 = extract<23:16>(v2057)
  t292 = extract<15:8>(v2057)
  t293 = extract<63:56>(v2805)
  t294 = extract<55:48>(v2805)
  t295 = extract<47:40>(v2805)
  t296 = extract<39:32>(v2805)
  t297 = extract<31:24>(v2805)
  t298 = extract<23:16>(v2805)
  t299 = extract<15:8>(v2805)
  t300 = extract<63:56>(v2856)
  t301 = extract<55:48>(v2856)
  t302 = extract<47:40>(v2856)
  t303 = extract<39:32>(v2856)
  t304 = extract<31:24>(v2856)
  t305 = extract<23:16>(v2856)
  t306 = extract<15:8>(v2856)
  t307 = extract<63:56>(v2908)
  t308 = extract<55:48>(v2908)
  t309 = extract<47:40>(v2908)
  t310 = extract<39:32>(v2908)
  t311 = extract<31:24>(v2908)
  t312 = extract<23:16>(v2908)
  t313 = extract<15:8>(v2908)
  t314 = extract<63:56>(v2818)
  t315 = extract<55:48>(v2818)
  t316 = extract<47:40>(v2818)
  t317 = extract<39:32>(v2818)
  t318 = extract<31:24>(v2818)
  t319 = extract<23:16>(v2818)
  t320 = extract<15:8>(v2818)
  t321 = extract<63:56>(v2985)
  t322 = extract<55:48>(v2985)
  t323 = extract<47:40>(v2985)
  t324 = extract<39:32>(v2985)
  t325 = extract<31:24>(v2985)
  t326 = extract<23:16>(v2985)
  t327 = extract<15:8>(v2985)
  t328 = extract<63:56>(v3012)
  t329 = extract<55:48>(v3012)
  t330 = extract<47:40>(v3012)
  t331 = extract<39:32>(v3012)
  t332 = extract<31:24>(v3012)
  t333 = extract<23:16>(v3012)
  t334 = extract<15:8>(v3012)
  t335 = extract<63:56>(v3025)
  t336 = extract<55:48>(v3025)
  t337 = extract<47:40>(v3025)
  t338 = extract<39:32>(v3025)
  t339 = extract<31:24>(v3025)
  t340 = extract<23:16>(v3025)
  t341 = extract<15:8>(v3025)
  t342 = extract<63:56>(v3038)
  t343 = extract<55:48>(v3038)
  t344 = extract<47:40>(v3038)
  t345 = extract<39:32>(v3038)
  t346 = extract<31:24>(v3038)
  t347 = extract<23:16>(v3038)
  t348 = extract<15:8>(v3038)
  t349 = extract<63:56>(v3053)
  t350 = extract<55:48>(v3053)
  t351 = extract<47:40>(v3053)
  t352 = extract<39:32>(v3053)
  t353 = extract<31:24>(v3053)
  t354 = extract<23:16>(v3053)
  t355 = extract<15:8>(v3053)
  t356 = extract<63:56>(v3079)
  t357 = extract<55:48>(v3079)
  t358 = extract<47:40>(v3079)
  t359 = extract<39:32>(v3079)
  t360 = extract<31:24>(v3079)
  t361 = extract<23:16>(v3079)
  t362 = extract<15:8>(v3079)
  t363 = extract<63:56>(v3092)
  t364 = extract<55:48>(v3092)
  t365 = extract<47:40>(v3092)
  t366 = extract<39:32>(v3092)
  t367 = extract<31:24>(v3092)
  t368 = extract<23:16>(v3092)
  t369 = extract<15:8>(v3092)
  t370 = extract<63:56>(v3512)
  t371 = extract<55:48>(v3512)
  t372 = extract<47:40>(v3512)
  t373 = extract<39:32>(v3512)
  t374 = extract<31:24>(v3512)
  t375 = extract<23:16>(v3512)
  t376 = extract<15:8>(v3512)
  t377 = extract<63:56>(v3608)
  t378 = extract<55:48>(v3608)
  t379 = extract<47:40>(v3608)
  t380 = extract<39:32>(v3608)
  t381 = extract<31:24>(v3608)
  t382 = extract<23:16>(v3608)
  t383 = extract<15:8>(v3608)
  t384 = extract<63:56>(v3785)
  t385 = extract<55:48>(v3785)
  t386 = extract<47:40>(v3785)
  t387 = extract<39:32>(v3785)
  t388 = extract<31:24>(v3785)
  t389 = extract<23:16>(v3785)
  t390 = extract<15:8>(v3785)
  t391 = extract<63:56>(v3831)
  t392 = extract<55:48>(v3831)
  t393 = extract<47:40>(v3831)
  t394 = extract<39:32>(v3831)
  t395 = extract<31:24>(v3831)
  t396 = extract<23:16>(v3831)
  t397 = extract<15:8>(v3831)
  t398 = extract<63:56>(v4110)
  t399 = extract<55:48>(v4110)
  t400 = extract<47:40>(v4110)
  t401 = extract<39:32>(v4110)
  t402 = extract<31:24>(v4110)
  t403 = extract<23:16>(v4110)
  t404 = extract<15:8>(v4110)
  t405 = extract<63:56>(v4180)
  t406 = extract<55:48>(v4180)
  t407 = extract<47:40>(v4180)
  t408 = extract<39:32>(v4180)
  t409 = extract<31:24>(v4180)
  t410 = extract<23:16>(v4180)
  t411 = extract<15:8>(v4180)
  t412 = extract<63:56>(v4211)
  t413 = extract<55:48>(v4211)
  t414 = extract<47:40>(v4211)
  t415 = extract<39:32>(v4211)
  t416 = extract<31:24>(v4211)
  t417 = extract<23:16>(v4211)
  t418 = extract<15:8>(v4211)
  t419 = extract<63:56>(v4531)
  t420 = extract<55:48>(v4531)
  t421 = extract<47:40>(v4531)
  t422 = extract<39:32>(v4531)
  t423 = extract<31:24>(v4531)
  t424 = extract<23:16>(v4531)
  t425 = extract<15:8>(v4531)
  t426 = extract<63:56>(v4546)
  t427 = extract<55:48>(v4546)
  t428 = extract<47:40>(v4546)
  t429 = extract<39:32>(v4546)
  t430 = extract<31:24>(v4546)
  t431 = extract<23:16>(v4546)
  t432 = extract<15:8>(v4546)
  t433 = (v4628 - v4635)
  t434 = (extract<31:0>(v4647) & extract<31:0>(v4575))
  t435 = extract<63:56>(v4650)
  t436 = extract<55:48>(v4650)
  t437 = extract<47:40>(v4650)
  t438 = extract<39:32>(v4650)
  t439 = extract<31:24>(v4649)
  t440 = extract<23:16>(v4649)
  t441 = extract<15:8>(v4649)
  t442 = extract<63:56>(v5868)
  t443 = extract<55:48>(v5868)
  t444 = extract<47:40>(v5868)
  t445 = extract<39:32>(v5868)
  t446 = extract<31:24>(v5868)
  t447 = extract<23:16>(v5868)
  t448 = extract<15:8>(v5868)
  t449 = extract<63:56>(v6054)
  t450 = extract<55:48>(v6054)
  t451 = extract<47:40>(v6054)
  t452 = extract<39:32>(v6054)
  t453 = extract<31:24>(v6054)
  t454 = extract<23:16>(v6054)
  t455 = extract<15:8>(v6054)
  t456 = extract<63:56>(v6091)
  t457 = extract<55:48>(v6091)
  t458 = extract<47:40>(v6091)
  t459 = extract<39:32>(v6091)
  t460 = extract<31:24>(v6091)
  t461 = extract<23:16>(v6091)
  t462 = extract<15:8>(v6091)
  t463 = extract<63:56>(v6150)
  t464 = extract<55:48>(v6150)
  t465 = extract<47:40>(v6150)
  t466 = extract<39:32>(v6150)
  t467 = extract<31:24>(v6150)
  t468 = extract<23:16>(v6150)
  t469 = extract<15:8>(v6150)
  t470 = extract<63:56>(v6204)
  t471 = extract<55:48>(v6204)
  t472 = extract<47:40>(v6204)
  t473 = extract<39:32>(v6204)
  t474 = extract<31:24>(v6204)
  t475 = extract<23:16>(v6204)
  t476 = extract<15:8>(v6204)
  t477 = extract<63:56>(v6254)
  t478 = extract<55:48>(v6254)
  t479 = extract<47:40>(v6254)
  t480 = extract<39:32>(v6254)
  t481 = extract<31:24>(v6254)
  t482 = extract<23:16>(v6254)
  t483 = extract<15:8>(v6254)
  t484 = extract<63:56>(v6286)
  t485 = extract<55:48>(v6286)
  t486 = extract<47:40>(v6286)
  t487 = extract<39:32>(v6286)
  t488 = extract<31:24>(v6286)
  t489 = extract<23:16>(v6286)
  t490 = extract<15:8>(v6286)
  t491 = extract<63:56>(v6307)
  t492 = extract<55:48>(v6307)
  t493 = extract<47:40>(v6307)
  t494 = extract<39:32>(v6307)
  t495 = extract<31:24>(v6307)
  t496 = extract<23:16>(v6307)
  t497 = extract<15:8>(v6307)
  t498 = extract<63:56>(v6377)
  t499 = extract<55:48>(v6377)
  t500 = extract<47:40>(v6377)
  t501 = extract<39:32>(v6377)
  t502 = extract<31:24>(v6377)
  t503 = extract<23:16>(v6377)
  t504 = extract<15:8>(v6377)
  t505 = extract<63:56>(v6447)
  t506 = extract<55:48>(v6447)
  t507 = extract<47:40>(v6447)
  t508 = extract<39:32>(v6447)
  t509 = extract<31:24>(v6447)
  t510 = extract<23:16>(v6447)
  t511 = extract<15:8>(v6447)
  t512 = extract<63:56>(v6514)
  t513 = extract<55:48>(v6514)
  t514 = extract<47:40>(v6514)
  t515 = extract<39:32>(v6514)
  t516 = extract<31:24>(v6514)
  t517 = extract<23:16>(v6514)
  t518 = extract<15:8>(v6514)
  t519 = extract<63:56>(v6533)
  t520 = extract<55:48>(v6533)
  t521 = extract<47:40>(v6533)
  t522 = extract<39:32>(v6533)
  t523 = extract<31:24>(v6533)
  t524 = extract<23:16>(v6533)
  t525 = extract<15:8>(v6533)
  t526 = extract<63:56>(v6581)
  t527 = extract<55:48>(v6581)
  t528 = extract<47:40>(v6581)
  t529 = extract<39:32>(v6581)
  t530 = extract<31:24>(v6581)
  t531 = extract<23:16>(v6581)
  t532 = extract<15:8>(v6581)
  t533 = extract<63:56>(v6696)
  t534 = extract<55:48>(v6696)
  t535 = extract<47:40>(v6696)
  t536 = extract<39:32>(v6696)
  t537 = extract<31:24>(v6696)
  t538 = extract<23:16>(v6696)
  t539 = extract<15:8>(v6696)
  t540 = extract<63:56>(v6686)
  t541 = extract<55:48>(v6686)
  t542 = extract<47:40>(v6686)
  t543 = extract<39:32>(v6686)
  t544 = extract<31:24>(v6686)
  t545 = extract<23:16>(v6686)
  t546 = extract<15:8>(v6686)
  t547 = extract<63:56>(v6803)
  t548 = extract<55:48>(v6803)
  t549 = extract<47:40>(v6803)
  t550 = extract<39:32>(v6803)
  t551 = extract<31:24>(v6803)
  t552 = extract<23:16>(v6803)
  t553 = extract<15:8>(v6803)
  t554 = extract<63:56>(v6938)
  t555 = extract<55:48>(v6938)
  t556 = extract<47:40>(v6938)
  t557 = extract<39:32>(v6938)
  t558 = extract<31:24>(v6938)
  t559 = extract<23:16>(v6938)
  t560 = extract<15:8>(v6938)
  t561 = extract<63:56>(v7149)
  t562 = extract<55:48>(v7149)
  t563 = extract<47:40>(v7149)
  t564 = extract<39:32>(v7149)
  t565 = extract<31:24>(v7149)
  t566 = extract<23:16>(v7149)
  t567 = extract<15:8>(v7149)
  t568 = extract<63:56>(v7351)
  t569 = extract<55:48>(v7351)
  t570 = extract<47:40>(v7351)
  t571 = extract<39:32>(v7351)
  t572 = extract<31:24>(v7351)
  t573 = extract<23:16>(v7351)
  t574 = extract<15:8>(v7351)
  t575 = extract<63:56>(v7412)
  t576 = extract<55:48>(v7412)
  t577 = extract<47:40>(v7412)
  t578 = extract<39:32>(v7412)
  t579 = extract<31:24>(v7412)
  t580 = extract<23:16>(v7412)
  t581 = extract<15:8>(v7412)
  t582 = extract<63:56>(v7513)
  t583 = extract<55:48>(v7513)
  t584 = extract<47:40>(v7513)
  t585 = extract<39:32>(v7513)
  t586 = extract<31:24>(v7513)
  t587 = extract<23:16>(v7513)
  t588 = extract<15:8>(v7513)
  t589 = extract<63:56>(v7534)
  t590 = extract<55:48>(v7534)
  t591 = extract<47:40>(v7534)
  t592 = extract<39:32>(v7534)
  t593 = extract<31:24>(v7534)
  t594 = extract<23:16>(v7534)
  t595 = extract<15:8>(v7534)
  t596 = extract<63:56>(v7579)
  t597 = extract<55:48>(v7579)
  t598 = extract<47:40>(v7579)
  t599 = extract<39:32>(v7579)
  t600 = extract<31:24>(v7579)
  t601 = extract<23:16>(v7579)
  t602 = extract<15:8>(v7579)
  t603 = extract<63:56>(v7769)
  t604 = extract<55:48>(v7769)
  t605 = extract<47:40>(v7769)
  t606 = extract<39:32>(v7769)
  t607 = extract<31:24>(v7769)
  t608 = extract<23:16>(v7769)
  t609 = extract<15:8>(v7769)
  t610 = extract<63:56>(v7727)
  t611 = extract<55:48>(v7727)
  t612 = extract<47:40>(v7727)
  t613 = extract<39:32>(v7727)
  t614 = extract<31:24>(v7727)
  t615 = extract<23:16>(v7727)
  t616 = extract<15:8>(v7727)
  t617 = extract<63:56>(v7761)
  t618 = extract<55:48>(v7761)
  t619 = extract<47:40>(v7761)
  t620 = extract<39:32>(v7761)
  t621 = extract<31:24>(v7761)
  t622 = extract<23:16>(v7761)
  t623 = extract<15:8>(v7761)
  t624 = (v7755 & v7904)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x18106f498: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x18149c8f4: mov rbp, rsp
    rbp = v2770;

    // 0x18149c8fe: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x18149c909: mov rax, qword ptr [r12 + 8]
    rax = v2059;

    // 0x18149c915: mov r11, qword ptr [r12 + 0x178]
    r11 = v2057;

    // 0x18149c91d: mov rcx, qword ptr [r12 + 0x198]
    rcx = v2731;

    // 0x18149c94d: mov rdx, rax
    rdx = v2850;

    // 0x18149c950: mov r10, rax
    r10 = v2850;

    // 0x18149c953: sub rdx, r11
    rdx = t1;

    // 0x18149c967: lea rdi, [rax + rdx]
    rdi = t2;

    // 0x18149c96b: imul rdi, r15
    rdi = v2885;

    // 0x18149c97f: mov r9, qword ptr [r12 + 0xf0]
    r9 = v2247;

    // 0x18149c992: add rax, r9
    rax = t3;

    // 0x18149c999: sub rax, r11
    rax = t4;

    // 0x18149c99c: sub rax, rdi
    rax = t5;

    // 0x18149c99f: add rsi, r11
    rsi = t6;

    // 0x18149c9a2: add rsi, rdi
    rsi = t7;

    // 0x18149c9ac: mov rdx, qword ptr [r12 + 0x38]
    rdx = v2050;

    // 0x18149c9b5: imul rax, r8
    rax = v2950;

    // 0x18149c9b9: add rsi, rax
    rsi = t8;

    // 0x18149c9bc: mov r13, qword ptr [r12 + 0x50]
    r13 = v2234;

    // 0x18149c9c1: mov rax, qword ptr [r12 + 0x78]
    rax = v2048;

    // 0x18149c9ca: mov rax, qword ptr [r12 + 0x80]
    rax = v2049;

    // 0x18149c9d9: mov rax, qword ptr [r12 + 0xa0]
    rax = v2055;

    // 0x18149c9e5: mov rdx, qword ptr [r12 + 0xc0]
    rdx = v2398;

    // 0x18149c9ed: mov rax, qword ptr [r12 + 0xc8]
    rax = v2051;

    // 0x18149ca08: mov rax, qword ptr [r12 + 0x120]
    rax = v2058;

    // 0x18149ca14: mov rax, qword ptr [r12 + 0x138]
    rax = v2053;

    // 0x18149ca23: mov rax, qword ptr [r12 + 0x170]
    rax = v2411;

    // 0x18149ca4a: mov rsi, r10
    rsi = v2854;

    // 0x18149ca4d: mov rbx, r10
    rbx = v2854;

    // 0x18149ca53: mov r9, rsi
    r9 = v3135;

    // 0x18149ca66: imul r10, r15
    r10 = v3155;

    // 0x18149ca88: mov r10, rax
    r10 = v3120;

    // 0x18149caa9: mov rdi, rbx
    rdi = v3133;

    // 0x18149cace: imul r9, r15
    r9 = v3267;

    // 0x18149cadc: mov r10, rbx
    r10 = v3248;

    // 0x18149caec: add r10, rax
    r10 = v3332;

    // 0x18149cb29: imul r14, r8
    r14 = v3384;

    // 0x18149cb30: imul r10, r8
    r10 = v3340;

    // 0x18149cb6f: mov rbx, r15
    rbx = v2848;

    // 0x18149cb72: imul rdi, r15
    rdi = v3485;

    // 0x18149cb76: mov r15, qword ptr [rbp - 0x28]
    r15 = v3038;

    // 0x18149cb81: sub r15, rdx
    r15 = t9;

    // 0x18149cb88: add r10, r15
    r10 = t10;

    // 0x18149cb8b: sub r10, rdi
    r10 = t11;

    // 0x18149cb94: imul r10, r8
    r10 = v3539;

    // 0x18149cb98: add r9, r10
    r9 = t12;

    // 0x18149cba8: mov r15, qword ptr [rbp - 0xb8]
    r15 = v2805;

    // 0x18149cbaf: sub rdi, r15
    rdi = t13;

    // 0x18149cbbc: add r10, rdi
    r10 = t14;

    // 0x18149cbbf: imul r10, r8
    r10 = v3596;

    // 0x18149cbc3: add r10, r15
    r10 = t15;

    // 0x18149cbf1: imul r9, rbx
    r9 = v3648;

    // 0x18149cc22: imul r10, r8
    r10 = v3687;

    // 0x18149cc4a: mov r10, rcx
    r10 = v2820;

    // 0x18149cc4d: mov rax, qword ptr [rbp - 0x10]
    rax = v3079;

    // 0x18149cc51: add rsi, rax
    rsi = t16;

    // 0x18149cc54: sub rsi, rdx
    rsi = t17;

    // 0x18149cc61: add rcx, rsi
    rcx = t18;

    // 0x18149cc6b: mov rsi, rcx
    rsi = v3785;

    // 0x18149cc6e: imul rsi, r8
    rsi = v3804;

    // 0x18149cc86: add rsi, rcx
    rsi = t19;

    // 0x18149ccb1: mov rcx, r10
    rcx = v3763;

    // 0x18149ccc4: imul rsi, rbx
    rsi = v3882;

    // 0x18149ccfe: imul r10, rdx
    r10 = v3951;

    // 0x18149cd28: imul r11, r8
    r11 = v3990;

    // 0x18149cd39: mov rdx, rcx
    rdx = v3870;

    // 0x18149cd3f: mov rdi, qword ptr [rbp - 0x80]
    rdi = v3105;

    // 0x18149cd43: mov r10, rdi
    r10 = v4037;

    // 0x18149cd6a: mov r11, rdx
    r11 = v4028;

    // 0x18149cd71: add r10, rax
    r10 = t20;

    // 0x18149cd74: sub r10, r9
    r10 = t21;

    // 0x18149cd81: add rax, r10
    rax = t22;

    // 0x18149cd9f: mov r9, rcx
    r9 = v4051;

    // 0x18149cda2: mov r13, rbx
    r13 = v3493;

    // 0x18149cda5: imul r9, rbx
    r9 = v4150;

    // 0x18149cda9: mov r10, rax
    r10 = v4110;

    // 0x18149cdac: sub r10, r9
    r10 = t23;

    // 0x18149cdaf: imul r10, r8
    r10 = v4160;

    // 0x18149cdb6: add r9, r10
    r9 = v4168;

    // 0x18149cdc7: mov rcx, qword ptr [rbp - 0x58]
    rcx = v2856;

    // 0x18149cdcb: imul rcx, rbx
    rcx = v4201;

    // 0x18149cdcf: mov rax, qword ptr [rbp - 8]
    rax = v2818;

    // 0x18149cdd3: mov r12, rax
    r12 = v4207;

    // 0x18149cdd6: add rax, rcx
    rax = t24;

    // 0x18149cdea: sub rsi, rcx
    rsi = t25;

    // 0x18149cdf7: add rax, rsi
    rax = t26;

    // 0x18149ce04: mov r11, r15
    r11 = v3584;

    // 0x18149ce07: xor r11, rsi
    r11 = t27;

    // 0x18149ce0a: imul r11, rsi
    r11 = t28;

    // 0x18149ce0e: mov rcx, r11
    rcx = v4268;

    // 0x18149ce11: shr rcx, 0x3c
    rcx = t29;

    // 0x18149ce15: mov r10, r11
    r10 = v4268;

    // 0x18149ce18: shr r10, 0x20
    r10 = t30;

    // 0x18149ce1c: shr r10, cl
    r10 = t31;

    // 0x18149ce29: mov r14, r15
    r14 = v3584;

    // 0x18149ce2c: xor r14, rbx
    r14 = t32;

    // 0x18149ce2f: imul r14, rbx
    r14 = t33;

    // 0x18149ce33: mov rcx, r14
    rcx = v4308;

    // 0x18149ce36: shr rcx, 0x3c
    rcx = t34;

    // 0x18149ce3a: mov r9, r14
    r9 = v4308;

    // 0x18149ce3d: shr r9, 0x20
    r9 = t35;

    // 0x18149ce41: shr r9, cl
    r9 = t36;

    // 0x18149ce44: xor r10, r11
    r10 = t37;

    // 0x18149ce47: imul r10, rsi
    r10 = t38;

    // 0x18149ce4b: xor r9, r14
    r9 = t39;

    // 0x18149ce4e: imul r9, rbx
    r9 = t40;

    // 0x18149ce52: xor r10, r9
    r10 = t41;

    // 0x18149ce5f: add rsi, r10
    rsi = t42;

    // 0x18149ce6c: mov r11, r15
    r11 = v3584;

    // 0x18149ce6f: xor r11, r10
    r11 = t43;

    // 0x18149ce72: imul r11, r10
    r11 = t44;

    // 0x18149ce76: mov rcx, r11
    rcx = v4387;

    // 0x18149ce79: shr rcx, 0x3c
    rcx = t45;

    // 0x18149ce7d: mov rbx, r11
    rbx = v4387;

    // 0x18149ce80: shr rbx, 0x20
    rbx = t46;

    // 0x18149ce84: shr rbx, cl
    rbx = t47;

    // 0x18149ce87: xor rbx, r11
    rbx = t48;

    // 0x18149ce8a: imul rbx, r10
    rbx = t49;

    // 0x18149ce8e: xor rbx, r9
    rbx = t50;

    // 0x18149ce9b: xor r10, rbx
    r10 = t51;

    // 0x18149cea8: mov rbx, r15
    rbx = v3584;

    // 0x18149ceab: xor rbx, r11
    rbx = t52;

    // 0x18149ceae: imul rbx, r11
    rbx = t53;

    // 0x18149ceb2: mov rcx, rbx
    rcx = v4454;

    // 0x18149ceb5: shr rcx, 0x3c
    rcx = t54;

    // 0x18149ceb9: mov r14, rbx
    r14 = v4454;

    // 0x18149cebc: shr r14, 0x20
    r14 = t55;

    // 0x18149cec0: shr r14, cl
    r14 = t56;

    // 0x18149cec3: xor r14, rbx
    r14 = t57;

    // 0x18149cec6: imul r14, r11
    r14 = t58;

    // 0x18149ceca: xor r14, r9
    r14 = t59;

    // 0x18149ced7: xor rcx, r14
    rcx = t60;

    // 0x18149cee1: sub r12, rdx
    r12 = t61;

    // 0x18149cee8: imul r12, r8
    r12 = v4512;

    // 0x18149cef0: imul rax, r8
    rax = v4249;

    // 0x18149cefa: or rcx, r10
    rcx = t62;

    // 0x18149cefd: sete bl
    rbx = t63;

    // 0x18149cf0a: mov r11, r15
    r11 = v3584;

    // 0x18149cf0d: xor r11, r10
    r11 = t64;

    // 0x18149cf10: imul r11, r10
    r11 = t65;

    // 0x18149cf14: mov rcx, r11
    rcx = v4588;

    // 0x18149cf17: shr rcx, 0x3c
    rcx = t66;

    // 0x18149cf1b: mov r14, r11
    r14 = v4588;

    // 0x18149cf1e: shr r14, 0x20
    r14 = t67;

    // 0x18149cf22: shr r14, cl
    r14 = t68;

    // 0x18149cf25: xor r14, r11
    r14 = t69;

    // 0x18149cf28: imul r14, r10
    r14 = t70;

    // 0x18149cf2c: xor r14, r9
    r14 = t71;

    // 0x18149cf41: sete cl
    rcx = t72;

    // 0x18149cf44: and ecx, ebx
    rcx = t73;

    // 0x18149cf46: mov rax, rcx
    rax = v4650;

    // 0x18149cf57: mov r11, rdi
    r11 = v4037;

    // 0x18149cf5a: xor r11, r10
    r11 = v4670;

    // 0x18149cf61: mov rcx, r11
    rcx = v4681;

    // 0x18149cf68: mov r9, r11
    r9 = v4681;

    // 0x18149cf7f: mov r14, rdi
    r14 = v4037;

    // 0x18149cf82: mov r8, rdi
    r8 = v4037;

    // 0x18149cf85: xor r14, rbx
    r14 = v4717;

    // 0x18149cf8c: mov rcx, r14
    rcx = v4730;

    // 0x18149cf93: mov r11, r14
    r11 = v4730;

    // 0x18149cfb5: mov rbx, rdi
    rbx = v4037;

    // 0x18149cfb8: xor rbx, r10
    rbx = v4781;

    // 0x18149cfbf: mov rcx, rbx
    rcx = v4792;

    // 0x18149cfc6: mov r14, rbx
    r14 = v4792;

    // 0x18149cff4: imul rsi, rax
    rsi = t74;

    // 0x18149cff8: mov r15, qword ptr [rbp - 0x60]
    r15 = v4028;

    // 0x18149d010: sub r10, rsi
    r10 = t75;

    // 0x18149d013: imul r10, rax
    r10 = v4885;

    // 0x18149d027: mov r14, rdi
    r14 = v4037;

    // 0x18149d02a: xor r14, r11
    r14 = v4906;

    // 0x18149d031: mov rcx, r14
    rcx = v4917;

    // 0x18149d038: mov r12, r14
    r12 = v4917;

    // 0x18149d06f: mov rbx, rdi
    rbx = v4037;

    // 0x18149d072: xor rbx, r11
    rbx = v4992;

    // 0x18149d079: mov rcx, rbx
    rcx = v5003;

    // 0x18149d080: mov r14, rbx
    r14 = v5003;

    // 0x18149d09a: add r10, rsi
    r10 = t76;

    // 0x18149d09d: sub r14, r10
    r14 = t77;

    // 0x18149d0aa: add r13, r14
    r13 = t78;

    // 0x18149d0b7: mov r9, rdi
    r9 = v4037;

    // 0x18149d0ba: xor r9, rsi
    r9 = v5094;

    // 0x18149d0c1: mov rcx, r9
    rcx = v5105;

    // 0x18149d0c8: mov rdx, r9
    rdx = v5105;

    // 0x18149d0d6: add r13, r10
    r13 = v5068;

    // 0x18149d0ea: mov r10, rdi
    r10 = v4037;

    // 0x18149d0ed: xor r10, r9
    r10 = v5157;

    // 0x18149d0f4: mov rcx, r10
    rcx = v5168;

    // 0x18149d0fb: mov rsi, r10
    rsi = v5168;

    // 0x18149d119: mov r10, rdi
    r10 = v4037;

    // 0x18149d11c: xor r10, r9
    r10 = v5215;

    // 0x18149d123: mov rcx, r10
    rcx = v5226;

    // 0x18149d12a: mov r11, r10
    r11 = v5226;

    // 0x18149d158: mov rdi, qword ptr [rbp - 0x18]
    rdi = v3911;

    // 0x18149d15e: mov r12, r15
    r12 = v4861;

    // 0x18149d16e: sub r15, r13
    r15 = t79;

    // 0x18149d178: imul r15, rax
    r15 = v5306;

    // 0x18149d18f: mov rdi, r8
    rdi = v4721;

    // 0x18149d192: xor rdi, rsi
    rdi = v5347;

    // 0x18149d199: mov rcx, rdi
    rcx = v5358;

    // 0x18149d1a0: mov r9, rdi
    r9 = v5358;

    // 0x18149d1dc: xor r8, rsi
    r8 = v5439;

    // 0x18149d1e3: mov rcx, r8
    rcx = v5448;

    // 0x18149d1ea: mov rdi, r8
    rdi = v5448;

    // 0x18149d202: mov rcx, rdi
    rcx = v5488;

    // 0x18149d205: sub rcx, r13
    rcx = t80;

    // 0x18149d208: sub rcx, r15
    rcx = t81;

    // 0x18149d215: add r10, rcx
    r10 = t82;

    // 0x18149d222: mov r14, qword ptr [rbp - 0x98]
    r14 = v3120;

    // 0x18149d229: mov rdx, r14
    rdx = v5536;

    // 0x18149d22c: xor rdx, rdi
    rdx = v5534;

    // 0x18149d233: mov rcx, rdx
    rcx = v5547;

    // 0x18149d23a: mov rsi, rdx
    rsi = v5547;

    // 0x18149d251: mov r11, r14
    r11 = v5536;

    // 0x18149d254: xor r11, r9
    r11 = v5583;

    // 0x18149d25b: mov rcx, r11
    rcx = v5594;

    // 0x18149d262: mov rdx, r11
    rdx = v5594;

    // 0x18149d284: mov r9, r14
    r9 = v5536;

    // 0x18149d287: xor r9, rdi
    r9 = v5645;

    // 0x18149d28e: mov rcx, r9
    rcx = v5656;

    // 0x18149d295: mov r11, r9
    r11 = v5656;

    // 0x18149d2ca: mov rax, qword ptr [rbp - 0x78]
    rax = v2921;

    // 0x18149d2d0: lea rsi, [r15 + r10]
    rsi = v5327;

    // 0x18149d2d4: add rsi, r13
    rsi = t83;

    // 0x18149d2e1: sub rdi, rsi
    rdi = t84;

    // 0x18149d2ef: imul rdi, r8
    rdi = v5748;

    // 0x18149d305: mov r9, r14
    r9 = v5536;

    // 0x18149d308: xor r9, r8
    r9 = v5789;

    // 0x18149d30f: mov rcx, r9
    rcx = v5800;

    // 0x18149d316: mov r11, r9
    r11 = v5800;

    // 0x18149d341: mov r8, qword ptr [rbp - 0x48]
    r8 = v4531;

    // 0x18149d345: mov rcx, qword ptr [r8 + rcx]
    rcx = v3608;

    // 0x18149d34d: mov rcx, qword ptr [rbp - 8]
    rcx = v4211;

    // 0x18149d351: mov r8, qword ptr [rbp - 0x50]
    r8 = v4546;

    // 0x18149d361: mov rax, r9
    rax = v5898;

    // 0x18149d36e: mov r9, r14
    r9 = v5536;

    // 0x18149d371: xor r9, r8
    r9 = v5902;

    // 0x18149d378: mov rcx, r9
    rcx = v5913;

    // 0x18149d37f: mov r11, r9
    r11 = v5913;

    // 0x18149d38c: mov rbx, rax
    rbx = v5900;

    // 0x18149d3a2: sub r11, r13
    r11 = t85;

    // 0x18149d3a5: sub r11, r15
    r11 = t86;

    // 0x18149d3a8: sub r11, r10
    r11 = v5990;

    // 0x18149d3ab: sub r11, rdi
    r11 = t87;

    // 0x18149d3b8: add rax, r11
    rax = t88;

    // 0x18149d3bb: add rsi, qword ptr [rbp - 0xc8]
    rsi = t89;

    // 0x18149d3c2: add rsi, rdi
    rsi = t90;

    // 0x18149d3cf: add rcx, rsi
    rcx = t91;

    // 0x18149d3d6: add rcx, rax
    rcx = v6042;

    // 0x18149d3dd: mov r12, qword ptr [rbp - 0x40]
    r12 = v2985;

    // 0x18149d3e1: sub r12, r14
    r12 = v6073;

    // 0x18149d3e4: mov rcx, r12
    rcx = v6075;

    // 0x18149d3e7: mov rbx, qword ptr [rbp - 0x70]
    rbx = v4650;

    // 0x18149d3eb: imul rcx, rbx
    rcx = t92;

    // 0x18149d3ef: add r14, rcx
    r14 = v6087;

    // 0x18149d3f9: mov rdx, qword ptr [rbp - 0x68]
    rdx = v5032;

    // 0x18149d3fd: mov rax, rdx
    rax = v6110;

    // 0x18149d400: mov r10, qword ptr [rbp - 0x38]
    r10 = v4865;

    // 0x18149d404: or rax, r10
    rax = v6114;

    // 0x18149d415: imul rax, rbx
    rax = t93;

    // 0x18149d423: add rdi, rax
    rdi = t94;

    // 0x18149d426: imul rdi, r10
    rdi = v6142;

    // 0x18149d42a: mov r9, rdi
    r9 = v6150;

    // 0x18149d434: mov rsi, qword ptr [rbp - 0x58]
    rsi = v5314;

    // 0x18149d438: or r10, rsi
    r10 = v6114;

    // 0x18149d43b: or r10, rdx
    r10 = v6169;

    // 0x18149d442: mov rdi, qword ptr [rbp - 0x20]
    rdi = v3066;

    // 0x18149d446: sub rdi, r14
    rdi = t95;

    // 0x18149d449: imul rdi, r10
    rdi = v6196;

    // 0x18149d451: add rcx, rdi
    rcx = t96;

    // 0x18149d454: sub r12, rcx
    r12 = t97;

    // 0x18149d472: xor r8, qword ptr [rbp - 0x10]
    r8 = t98;

    // 0x18149d476: mov r10, r8
    r10 = v6254;

    // 0x18149d47d: mov rcx, qword ptr [rbp - 0x90]
    rcx = v3025;

    // 0x18149d484: sub rcx, qword ptr [rbp - 0xc0]
    rcx = t99;

    // 0x18149d495: add rdi, rcx
    rdi = t100;

    // 0x18149d49f: mov rcx, qword ptr [rbp - 0x28]
    rcx = v3512;

    // 0x18149d4a3: add rcx, qword ptr [rbp - 0x88]
    rcx = t101;

    // 0x18149d4ae: sub rax, r9
    rax = t102;

    // 0x18149d4bb: add r8, rax
    r8 = t103;

    // 0x18149d4c9: sub rax, r8
    rax = v6326;

    // 0x18149d4d6: add rdx, rax
    rdx = t104;

    // 0x18149d4d9: imul rdx, rsi
    rdx = v6369;

    // 0x18149d4e4: sub rax, rdx
    rax = t105;

    // 0x18149d4f1: add rdx, rax
    rdx = t106;

    // 0x18149d4f4: mov r13, qword ptr [rbp - 0x18]
    r13 = v5421;

    // 0x18149d500: sub rax, rdx
    rax = v6392;

    // 0x18149d50d: add rsi, rax
    rsi = t107;

    // 0x18149d510: mov r14, qword ptr [rbp - 0x100]
    r14 = v5756;

    // 0x18149d517: imul rsi, r14
    rsi = v6437;

    // 0x18149d522: sub rax, rsi
    rax = t108;

    // 0x18149d52f: add rdx, rax
    rdx = t109;

    // 0x18149d532: mov rax, qword ptr [rbp - 0x30]
    rax = v3012;

    // 0x18149d536: sub rax, r10
    rax = t110;

    // 0x18149d539: mov r15, rax
    r15 = v6482;

    // 0x18149d53c: mov rsi, rax
    rsi = v6482;

    // 0x18149d53f: imul r15, rbx
    r15 = t111;

    // 0x18149d543: mov r8, rdi
    r8 = v6286;

    // 0x18149d546: imul r8, rbx
    r8 = t112;

    // 0x18149d54a: mov r9, rcx
    r9 = v6307;

    // 0x18149d54d: imul r9, rbx
    r9 = t113;

    // 0x18149d551: mov rax, qword ptr [rbp - 0xb0]
    rax = v3053;

    // 0x18149d558: mov rdi, qword ptr [rbp - 0x48]
    rdi = v5885;

    // 0x18149d55c: sub rax, rdi
    rax = v6510;

    // 0x18149d566: imul rax, rbx
    rax = t114;

    // 0x18149d57b: imul r10, rbx
    r10 = t115;

    // 0x18149d57f: mov rcx, r13
    rcx = v6410;

    // 0x18149d582: or rbx, r13
    rbx = v6085;

    // 0x18149d585: or rbx, qword ptr [rbp - 0x40]
    rbx = t116;

    // 0x18149d589: mov r13, rbx
    r13 = v6563;

    // 0x18149d58c: or r13, r14
    r13 = t117;

    // 0x18149d58f: mov r11, qword ptr [rbp - 0xf8]
    r11 = v5946;

    // 0x18149d596: or r13, r11
    r13 = v6572;

    // 0x18149d5a5: or r11, r14
    r11 = v6445;

    // 0x18149d5b0: mov rax, rdi
    rax = v6512;

    // 0x18149d5b3: mov rdi, qword ptr [rbp - 0x98]
    rdi = v6091;

    // 0x18149d5ba: sub rax, rdi
    rax = t118;

    // 0x18149d5bd: sub rax, r12
    rax = v6640;

    // 0x18149d5c0: mov rcx, qword ptr [rbp - 0x20]
    rcx = v6204;

    // 0x18149d5c4: sub rax, rcx
    rax = t119;

    // 0x18149d5c7: add rcx, rdi
    rcx = t120;

    // 0x18149d5ca: add rcx, r12
    rcx = v6666;

    // 0x18149d5cd: imul rax, r11
    rax = v6658;

    // 0x18149d5d1: add rcx, rax
    rcx = t121;

    // 0x18149d5d4: mov r14, qword ptr [rbp - 0xa0]
    r14 = v2673;

    // 0x18149d5db: mov rdx, qword ptr [rbp - 0x50]
    rdx = v6054;

    // 0x18149d601: mov rax, qword ptr [rbp - 0xa8]
    rax = v3051;

    // 0x18149d60c: mov r11, qword ptr [rbp - 0x38]
    r11 = v6254;

    // 0x18149d610: sub rcx, r11
    rcx = t122;

    // 0x18149d613: sub rcx, r15
    rcx = t123;

    // 0x18149d616: imul rcx, qword ptr [rbp - 8]
    rcx = v6753;

    // 0x18149d61b: lea r12, [r15 + r11]
    r12 = t124;

    // 0x18149d61f: add r15, rcx
    r15 = t125;

    // 0x18149d622: sub rax, r15
    rax = t126;

    // 0x18149d625: sub rsi, r15
    rsi = t127;

    // 0x18149d628: mov rdx, qword ptr [rbp - 0x148]
    rdx = v3092;

    // 0x18149d62f: sub rdx, r11
    rdx = t128;

    // 0x18149d632: mov rdi, qword ptr [rbp - 0x10]
    rdi = v6581;

    // 0x18149d636: imul rdi, rdx
    rdi = t129;

    // 0x18149d63e: sub rdx, r15
    rdx = t130;

    // 0x18149d641: add rcx, r12
    rcx = t131;

    // 0x18149d64e: mov r12, qword ptr [rbp - 0x60]
    r12 = v4028;

    // 0x18149d659: add rax, rdi
    rax = t132;

    // 0x18149d65c: sub rax, r11
    rax = t133;

    // 0x18149d669: add rax, rdi
    rax = t134;

    // 0x18149d66c: mov r15, qword ptr [rbp - 0x58]
    r15 = v5314;

    // 0x18149d670: imul rax, r15
    rax = v6874;

    // 0x18149d674: sub rsi, rax
    rsi = t135;

    // 0x18149d677: sub rdx, rax
    rdx = t136;

    // 0x18149d67a: add rcx, rax
    rcx = t137;

    // 0x18149d682: sub rdx, rsi
    rdx = v6896;

    // 0x18149d685: add rcx, rsi
    rcx = v6904;

    // 0x18149d688: mov r11, qword ptr [rbp - 0x30]
    r11 = v6614;

    // 0x18149d68c: imul rdx, r11
    rdx = v6916;

    // 0x18149d690: add rcx, rdx
    rcx = t138;

    // 0x18149d6a4: mov r14, qword ptr [rbp - 0xa8]
    r14 = v3051;

    // 0x18149d6ab: mov rax, r14
    rax = v6966;

    // 0x18149d6ae: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v3736;

    // 0x18149d6bb: sub rax, r8
    rax = t139;

    // 0x18149d6c8: add rdx, rax
    rdx = t140;

    // 0x18149d6d8: imul rdx, qword ptr [rbp - 8]
    rdx = v6998;

    // 0x18149d6dd: lea r12, [r8 + rdx]
    r12 = t141;

    // 0x18149d6e1: mov rax, r14
    rax = v6966;

    // 0x18149d6e4: sub rax, r12
    rax = t142;

    // 0x18149d6e7: add rax, rsi
    rax = t143;

    // 0x18149d6ea: sub rax, rcx
    rax = t144;

    // 0x18149d6f7: add rcx, rax
    rcx = t145;

    // 0x18149d6fa: mov r14, qword ptr [rbp - 0xd8]
    r14 = v6286;

    // 0x18149d701: sub r14, r12
    r14 = t146;

    // 0x18149d704: mov rax, qword ptr [rbp - 0x128]
    rax = v3785;

    // 0x18149d70b: sub rax, r12
    rax = t147;

    // 0x18149d70e: add r8, qword ptr [rbp - 0x120]
    r8 = t148;

    // 0x18149d715: add r8, rdx
    r8 = t149;

    // 0x18149d718: mov r12, r15
    r12 = v6882;

    // 0x18149d71b: imul rcx, r15
    rcx = v7049;

    // 0x18149d71f: sub r14, rcx
    r14 = t150;

    // 0x18149d722: sub rax, rcx
    rax = t151;

    // 0x18149d725: add r8, rcx
    r8 = t152;

    // 0x18149d728: mov rdx, qword ptr [rbp - 0x18]
    rdx = v5421;

    // 0x18149d730: sub rax, r14
    rax = v7107;

    // 0x18149d733: add r8, r14
    r8 = v7115;

    // 0x18149d736: imul rax, r11
    rax = v7129;

    // 0x18149d73a: add r8, rax
    r8 = t153;

    // 0x18149d73d: mov rax, qword ptr [rbp - 0xa0]
    rax = v2673;

    // 0x18149d74b: mov r11, qword ptr [rbp - 0x138]
    r11 = v3229;

    // 0x18149d752: add r11, r9
    r11 = t154;

    // 0x18149d755: sub rdi, r11
    rdi = t155;

    // 0x18149d762: add rcx, rdi
    rcx = t156;

    // 0x18149d765: mov rdi, qword ptr [rbp - 0x48]
    rdi = v5885;

    // 0x18149d769: mov r15, qword ptr [rbp - 0xe0]
    r15 = v6533;

    // 0x18149d770: add rdi, r15
    rdi = v7200;

    // 0x18149d773: mov rax, qword ptr [rbp - 0xb8]
    rax = v2805;

    // 0x18149d77a: sub rax, rdi
    rax = t157;

    // 0x18149d77d: mov r8, rdi
    r8 = v7202;

    // 0x18149d780: imul rax, qword ptr [rbp - 0x40]
    rax = v7212;

    // 0x18149d785: add r15, rax
    r15 = t158;

    // 0x18149d788: mov rdi, rax
    rdi = v7222;

    // 0x18149d78b: mov r14, qword ptr [rbp - 0xb0]
    r14 = v6514;

    // 0x18149d792: sub r14, r15
    r14 = t159;

    // 0x18149d799: mov rax, rdx
    rax = v7123;

    // 0x18149d79c: or rax, r12
    rax = v7093;

    // 0x18149d79f: sub rsi, r11
    rsi = t160;

    // 0x18149d7a2: mov r15, qword ptr [rbp - 8]
    r15 = v6116;

    // 0x18149d7a6: imul rcx, r15
    rcx = v7190;

    // 0x18149d7aa: sub rsi, rcx
    rsi = t161;

    // 0x18149d7b7: add rdx, rsi
    rdx = t162;

    // 0x18149d7ba: mov rsi, qword ptr [rbp - 0x28]
    rsi = v6307;

    // 0x18149d7be: sub rsi, r9
    rsi = t163;

    // 0x18149d7c1: add r9, qword ptr [rbp - 0x140]
    r9 = t164;

    // 0x18149d7c8: sub rsi, rcx
    rsi = t165;

    // 0x18149d7cb: add r9, rcx
    r9 = t166;

    // 0x18149d7ce: imul rdx, rax
    rdx = v7283;

    // 0x18149d7d2: sub rsi, rdx
    rsi = t167;

    // 0x18149d7d5: add r9, rdx
    r9 = t168;

    // 0x18149d7d8: mov r11, qword ptr [rbp - 0x30]
    r11 = v6614;

    // 0x18149d7dc: imul rsi, r11
    rsi = v7329;

    // 0x18149d7e0: add r9, rsi
    r9 = t169;

    // 0x18149d7e3: mov r12, qword ptr [rbp - 0xa0]
    r12 = v2673;

    // 0x18149d7f2: mov rdx, qword ptr [rbp - 0x78]
    rdx = v5868;

    // 0x18149d7f6: sub rdx, r8
    rdx = t170;

    // 0x18149d7f9: lea rcx, [r8 + rdi]
    rcx = t171;

    // 0x18149d7fd: sub rdx, rdi
    rdx = t172;

    // 0x18149d800: add rcx, r14
    rcx = v7382;

    // 0x18149d803: sub rdx, r14
    rdx = v7384;

    // 0x18149d806: imul rdx, r11
    rdx = v7400;

    // 0x18149d80a: add rdx, rcx
    rdx = t173;

    // 0x18149d815: mov rcx, qword ptr [rbp - 0x150]
    rcx = v2908;

    // 0x18149d81c: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v3051;

    // 0x18149d823: sub rdx, rcx
    rdx = t174;

    // 0x18149d826: add r13, rdx
    r13 = t175;

    // 0x18149d829: imul r13, r15
    r13 = v7443;

    // 0x18149d82d: add rdx, qword ptr [rbp - 0x20]
    rdx = t176;

    // 0x18149d831: sub rdx, r13
    rdx = t177;

    // 0x18149d83e: add rdx, rdi
    rdx = t178;

    // 0x18149d841: imul rdx, rax
    rdx = v7473;

    // 0x18149d845: add rdx, r13
    rdx = t179;

    // 0x18149d848: add rcx, rdx
    rcx = t180;

    // 0x18149d84b: neg rdx
    rdx = t181;

    // 0x18149d84e: imul rdx, r11
    rdx = v7501;

    // 0x18149d852: add rdx, rcx
    rdx = t182;

    // 0x18149d85d: mov rax, qword ptr [rbp - 0x10]
    rax = v6803;

    // 0x18149d861: add rax, qword ptr [rbp - 0x38]
    rax = t183;

    // 0x18149d86d: imul rbx, qword ptr [rbp - 0x118]
    rbx = t184;

    // 0x18149d875: mov rax, qword ptr [rbp - 0x110]
    rax = v4110;

    // 0x18149d87c: sub rax, rbx
    rax = t185;

    // 0x18149d87f: imul rax, r11
    rax = v7559;

    // 0x18149d883: add rbx, qword ptr [rbp - 0x108]
    rbx = t186;

    // 0x18149d88a: add rbx, rax
    rbx = t187;

    // 0x18149d8b2: add r10, qword ptr [rbp - 0x130]
    r10 = t188;

    // 0x18149d8b9: add r10, qword ptr [rbp - 0xf0]
    r10 = t189;

    // 0x18149d8c0: add r10, qword ptr [rbp - 0x90]
    r10 = v7635;

    // 0x18149d8c7: add r10, qword ptr [rbp - 0x88]
    r10 = t190;

    // 0x18149d8ce: add r10, qword ptr [rbp - 0x68]
    r10 = v7651;

    // 0x18149d8d2: add r10, qword ptr [rbp - 0xe8]
    r10 = t191;

    // 0x18149d8d9: add r10, qword ptr [rbp - 0x70]
    r10 = v7667;

    // 0x18149d8e7: add rax, r10
    rax = t192;

    // 0x18149d8ea: add rax, qword ptr [rbp - 0x50]
    rax = t193;

    // 0x18149d8f5: pop rbp
    rbp = v2057;

    // 0x1803fc667: mov rsp, r12
    rsp = v7359;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v6686;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v6938;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v7149;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v7351;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v7412;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v7513;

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
    r13 = v7534;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v7579;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18014a174: push rbx
    rsp = 0x7fff001fefe0;

    // 0x18014a175: mov r10, rdx
    r10 = v7743;

    // 0x18014a178: mov rax, rcx
    rax = v7741;

    // 0x18014a185: mov rsi, rcx
    rsi = v7741;

    // 0x18014a188: imul rsi, r11
    rsi = t194;

    // 0x18014a18c: mov rdx, rsi
    rdx = v7849;

    // 0x18014a18f: shr rdx, 0x20
    rdx = t195;

    // 0x18014a193: mov rcx, rsi
    rcx = v7849;

    // 0x18014a196: shr rcx, 0x3c
    rcx = t196;

    // 0x18014a19a: shr rdx, cl
    rdx = t197;

    // 0x18014a19d: xor rdx, rsi
    rdx = t198;

    // 0x18014a1a0: imul rdx, r11
    rdx = t199;

    // 0x18014a1a4: xor rdx, rax
    rdx = t200;

    // 0x18014a1b1: imul rax, rdx
    rax = t201;

    // 0x18014a1bf: xor rcx, rax
    rcx = t202;

    // 0x18014a1d1: imul rdx, rax
    rdx = t203;

    // 0x18014a1df: xor rsi, rdx
    rsi = t204;

    // 0x18014a1e2: mov r11, rcx
    r11 = v7904;

    // 0x18014a1ea: mov rax, r11
    rax = v7934;

    // 0x18014a1ed: mul r10
    rax = t205;
    rdx = t206;

    // 0x18014a1f0: div r8
    rax = t207;
    rdx = t208;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t209;
    *(uint8_t*)0x7fff001fee4e = t210;
    *(uint8_t*)0x7fff001fee4d = t211;
    *(uint8_t*)0x7fff001fee4c = t212;
    *(uint8_t*)0x7fff001fee4b = t213;
    *(uint8_t*)0x7fff001fee4a = t214;
    *(uint8_t*)0x7fff001fee49 = t215;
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
    *(uint8_t*)0x7fff001fee7f = t216;
    *(uint8_t*)0x7fff001fee7e = t217;
    *(uint8_t*)0x7fff001fee7d = t218;
    *(uint8_t*)0x7fff001fee7c = t219;
    *(uint8_t*)0x7fff001fee7b = t220;
    *(uint8_t*)0x7fff001fee7a = t221;
    *(uint8_t*)0x7fff001fee79 = t222;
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
    *(uint8_t*)0x7fff001fee27 = t223;
    *(uint8_t*)0x7fff001fee26 = t224;
    *(uint8_t*)0x7fff001fee25 = t225;
    *(uint8_t*)0x7fff001fee24 = t226;
    *(uint8_t*)0x7fff001fee23 = t227;
    *(uint8_t*)0x7fff001fee22 = t228;
    *(uint8_t*)0x7fff001fee21 = t229;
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
    *(uint8_t*)0x7fff001feebf = t230;
    *(uint8_t*)0x7fff001feebe = t231;
    *(uint8_t*)0x7fff001feebd = t232;
    *(uint8_t*)0x7fff001feebc = t233;
    *(uint8_t*)0x7fff001feebb = t234;
    *(uint8_t*)0x7fff001feeba = t235;
    *(uint8_t*)0x7fff001feeb9 = t236;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t237;
    *(uint8_t*)0x7fff001feec6 = t238;
    *(uint8_t*)0x7fff001feec5 = t239;
    *(uint8_t*)0x7fff001feec4 = t240;
    *(uint8_t*)0x7fff001feec3 = t241;
    *(uint8_t*)0x7fff001feec2 = t242;
    *(uint8_t*)0x7fff001feec1 = t243;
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
    *(uint8_t*)0x7fff001feee7 = t244;
    *(uint8_t*)0x7fff001feee6 = t245;
    *(uint8_t*)0x7fff001feee5 = t246;
    *(uint8_t*)0x7fff001feee4 = t247;
    *(uint8_t*)0x7fff001feee3 = t248;
    *(uint8_t*)0x7fff001feee2 = t249;
    *(uint8_t*)0x7fff001feee1 = t250;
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
    *(uint8_t*)0x7fff001feeff = t251;
    *(uint8_t*)0x7fff001feefe = t252;
    *(uint8_t*)0x7fff001feefd = t253;
    *(uint8_t*)0x7fff001feefc = t254;
    *(uint8_t*)0x7fff001feefb = t255;
    *(uint8_t*)0x7fff001feefa = t256;
    *(uint8_t*)0x7fff001feef9 = t257;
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
    *(uint8_t*)0x7fff001fef0f = t258;
    *(uint8_t*)0x7fff001fef0e = t259;
    *(uint8_t*)0x7fff001fef0d = t260;
    *(uint8_t*)0x7fff001fef0c = t261;
    *(uint8_t*)0x7fff001fef0b = t262;
    *(uint8_t*)0x7fff001fef0a = t263;
    *(uint8_t*)0x7fff001fef09 = t264;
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
    *(uint8_t*)0x7fff001fef37 = t265;
    *(uint8_t*)0x7fff001fef36 = t266;
    *(uint8_t*)0x7fff001fef35 = t267;
    *(uint8_t*)0x7fff001fef34 = t268;
    *(uint8_t*)0x7fff001fef33 = t269;
    *(uint8_t*)0x7fff001fef32 = t270;
    *(uint8_t*)0x7fff001fef31 = t271;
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
    *(uint8_t*)0x7fff001fef67 = t272;
    *(uint8_t*)0x7fff001fef66 = t273;
    *(uint8_t*)0x7fff001fef65 = t274;
    *(uint8_t*)0x7fff001fef64 = t275;
    *(uint8_t*)0x7fff001fef63 = t276;
    *(uint8_t*)0x7fff001fef62 = t277;
    *(uint8_t*)0x7fff001fef61 = t278;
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
    *(uint8_t*)0x7fff001fef7f = t279;
    *(uint8_t*)0x7fff001fef7e = t280;
    *(uint8_t*)0x7fff001fef7d = t281;
    *(uint8_t*)0x7fff001fef7c = t282;
    *(uint8_t*)0x7fff001fef7b = t283;
    *(uint8_t*)0x7fff001fef7a = t284;
    *(uint8_t*)0x7fff001fef79 = t285;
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
    *(uint8_t*)0x7fff001fefbf = t286;
    *(uint8_t*)0x7fff001fefbe = t287;
    *(uint8_t*)0x7fff001fefbd = t288;
    *(uint8_t*)0x7fff001fefbc = t289;
    *(uint8_t*)0x7fff001fefbb = t290;
    *(uint8_t*)0x7fff001fefba = t291;
    *(uint8_t*)0x7fff001fefb9 = t292;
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

    // 0x1803e35ef: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x18106f4a9: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x18106f4ba: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x18149c8f3: push rbp
    *(uint8_t*)0x7fff001fee37 = t286;
    *(uint8_t*)0x7fff001fee36 = t287;
    *(uint8_t*)0x7fff001fee35 = t288;
    *(uint8_t*)0x7fff001fee34 = t289;
    *(uint8_t*)0x7fff001fee33 = t290;
    *(uint8_t*)0x7fff001fee32 = t291;
    *(uint8_t*)0x7fff001fee31 = t292;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x18149c902: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = 0x3;
    *(uint8_t*)0x7fff001fed6e = 0x28;
    *(uint8_t*)0x7fff001fed6d = 0x7a;
    *(uint8_t*)0x7fff001fed6c = 0x1b;
    *(uint8_t*)0x7fff001fed6b = 0xd9;
    *(uint8_t*)0x7fff001fed6a = 0xeb;
    *(uint8_t*)0x7fff001fed69 = 0xf;
    *(uint64_t*)0x7fff001fed68 = v2792;

    // 0x18149c90e: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = t293;
    *(uint8_t*)0x7fff001fed7e = t294;
    *(uint8_t*)0x7fff001fed7d = t295;
    *(uint8_t*)0x7fff001fed7c = t296;
    *(uint8_t*)0x7fff001fed7b = t297;
    *(uint8_t*)0x7fff001fed7a = t298;
    *(uint8_t*)0x7fff001fed79 = t299;
    *(uint64_t*)0x7fff001fed78 = v2805;

    // 0x18149c93f: cmp rcx, rax
    *(bytes<0>*)<sym> = 0x441f2fb7e45506b4;

    // 0x18149c956: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = t300;
    *(uint8_t*)0x7fff001fedde = t301;
    *(uint8_t*)0x7fff001feddd = t302;
    *(uint8_t*)0x7fff001feddc = t303;
    *(uint8_t*)0x7fff001feddb = t304;
    *(uint8_t*)0x7fff001fedda = t305;
    *(uint8_t*)0x7fff001fedd9 = t306;
    *(uint64_t*)0x7fff001fedd8 = v2856;

    // 0x18149c97c: cmp rcx, r9
    *(bytes<0>*)<sym> = 0xbbacac0ae4c30c2;

    // 0x18149c987: mov qword ptr [rbp - 0x150], r9
    *(uint8_t*)0x7fff001fece7 = t307;
    *(uint8_t*)0x7fff001fece6 = t308;
    *(uint8_t*)0x7fff001fece5 = t309;
    *(uint8_t*)0x7fff001fece4 = t310;
    *(uint8_t*)0x7fff001fece3 = t311;
    *(uint8_t*)0x7fff001fece2 = t312;
    *(uint8_t*)0x7fff001fece1 = t313;
    *(uint64_t*)0x7fff001fece0 = v2908;

    // 0x18149c995: mov qword ptr [rbp - 8], r11
    *(uint8_t*)0x7fff001fee2f = t314;
    *(uint8_t*)0x7fff001fee2e = t315;
    *(uint8_t*)0x7fff001fee2d = t316;
    *(uint8_t*)0x7fff001fee2c = t317;
    *(uint8_t*)0x7fff001fee2b = t318;
    *(uint8_t*)0x7fff001fee2a = t319;
    *(uint8_t*)0x7fff001fee29 = t320;
    *(uint64_t*)0x7fff001fee28 = v2818;

    // 0x18149c9a5: mov qword ptr [rbp - 0xa0], r12
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x7f;
    *(uint8_t*)0x7fff001fed94 = 0xff;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x1f;
    *(uint8_t*)0x7fff001fed91 = 0xee;
    *(uint64_t*)0x7fff001fed90 = v2673;

    // 0x18149c9b1: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = t321;
    *(uint8_t*)0x7fff001fedf6 = t322;
    *(uint8_t*)0x7fff001fedf5 = t323;
    *(uint8_t*)0x7fff001fedf4 = t324;
    *(uint8_t*)0x7fff001fedf3 = t325;
    *(uint8_t*)0x7fff001fedf2 = t326;
    *(uint8_t*)0x7fff001fedf1 = t327;
    *(uint64_t*)0x7fff001fedf0 = v2985;

    // 0x18149c9c6: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t328;
    *(uint8_t*)0x7fff001fee06 = t329;
    *(uint8_t*)0x7fff001fee05 = t330;
    *(uint8_t*)0x7fff001fee04 = t331;
    *(uint8_t*)0x7fff001fee03 = t332;
    *(uint8_t*)0x7fff001fee02 = t333;
    *(uint8_t*)0x7fff001fee01 = t334;
    *(uint64_t*)0x7fff001fee00 = v3012;

    // 0x18149c9d2: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t335;
    *(uint8_t*)0x7fff001feda6 = t336;
    *(uint8_t*)0x7fff001feda5 = t337;
    *(uint8_t*)0x7fff001feda4 = t338;
    *(uint8_t*)0x7fff001feda3 = t339;
    *(uint8_t*)0x7fff001feda2 = t340;
    *(uint8_t*)0x7fff001feda1 = t341;
    *(uint64_t*)0x7fff001feda0 = v3025;

    // 0x18149c9e1: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t342;
    *(uint8_t*)0x7fff001fee0e = t343;
    *(uint8_t*)0x7fff001fee0d = t344;
    *(uint8_t*)0x7fff001fee0c = t345;
    *(uint8_t*)0x7fff001fee0b = t346;
    *(uint8_t*)0x7fff001fee0a = t347;
    *(uint8_t*)0x7fff001fee09 = t348;
    *(uint64_t*)0x7fff001fee08 = v3038;

    // 0x18149c9f5: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = t349;
    *(uint8_t*)0x7fff001fed86 = t350;
    *(uint8_t*)0x7fff001fed85 = t351;
    *(uint8_t*)0x7fff001fed84 = t352;
    *(uint8_t*)0x7fff001fed83 = t353;
    *(uint8_t*)0x7fff001fed82 = t354;
    *(uint8_t*)0x7fff001fed81 = t355;
    *(uint64_t*)0x7fff001fed80 = v3053;

    // 0x18149ca04: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v3066;

    // 0x18149ca10: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t356;
    *(uint8_t*)0x7fff001fee26 = t357;
    *(uint8_t*)0x7fff001fee25 = t358;
    *(uint8_t*)0x7fff001fee24 = t359;
    *(uint8_t*)0x7fff001fee23 = t360;
    *(uint8_t*)0x7fff001fee22 = t361;
    *(uint8_t*)0x7fff001fee21 = t362;
    *(uint64_t*)0x7fff001fee20 = v3079;

    // 0x18149ca1c: mov qword ptr [rbp - 0x148], rax
    *(uint8_t*)0x7fff001fecef = t363;
    *(uint8_t*)0x7fff001fecee = t364;
    *(uint8_t*)0x7fff001feced = t365;
    *(uint8_t*)0x7fff001fecec = t366;
    *(uint8_t*)0x7fff001feceb = t367;
    *(uint8_t*)0x7fff001fecea = t368;
    *(uint8_t*)0x7fff001fece9 = t369;
    *(uint64_t*)0x7fff001fece8 = v3092;

    // 0x18149ca2b: mov qword ptr [rbp - 0x80], rax
    *(uint64_t*)0x7fff001fedb0 = v3105;

    // 0x18149ca7a: mov qword ptr [r9 + rdi], rax
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v3120;

    // 0x18149ca92: mov qword ptr [rbp - 0x98], rax
    *(uint64_t*)0x7fff001fed98 = v3120;

    // 0x18149cabc: mov qword ptr [rbp - 0x138], r12
    *(uint8_t*)0x7fff001fecff = 0xc3;
    *(uint8_t*)0x7fff001fecfe = 0x82;
    *(uint8_t*)0x7fff001fecfd = 0xae;
    *(uint8_t*)0x7fff001fecfc = 0x59;
    *(uint8_t*)0x7fff001fecfb = 0x4b;
    *(uint8_t*)0x7fff001fecfa = 0xd7;
    *(uint8_t*)0x7fff001fecf9 = 0xcf;
    *(uint64_t*)0x7fff001fecf8 = v3229;

    // 0x18149cac7: mov qword ptr [rbp - 0x88], rbx
    *(uint64_t*)0x7fff001feda8 = v3248;

    // 0x18149cad6: cmp r11, r10
    *(bytes<0>*)<sym> = v3220;

    // 0x18149cb44: mov qword ptr [rbp - 0x140], r11
    *(uint8_t*)0x7fff001fecf7 = 0x53;
    *(uint8_t*)0x7fff001fecf6 = 0x4b;
    *(uint8_t*)0x7fff001fecf5 = 0xc7;
    *(uint8_t*)0x7fff001fecf4 = 0xbd;
    *(uint8_t*)0x7fff001fecf3 = 0xc5;
    *(uint8_t*)0x7fff001fecf2 = 0x8a;
    *(uint8_t*)0x7fff001fecf1 = 0x41;
    *(uint64_t*)0x7fff001fecf0 = v3428;

    // 0x18149cb4e: mov qword ptr [r10 + r9], rbx
    *(uint8_t*)0x1f = 0x0;
    *(uint8_t*)0x1e = 0x0;
    *(uint8_t*)0x1d = 0x0;
    *(uint8_t*)0x1c = 0x1;
    *(uint8_t*)0x1b = 0x80;
    *(uint8_t*)0x1a = 0x32;
    *(uint8_t*)0x19 = 0xb;
    *(uint64_t*)0x18 = v3406;

    // 0x18149cb7a: mov qword ptr [rbp - 0xa8], rdx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x7f;
    *(uint8_t*)0x7fff001fed8c = 0xff;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x1f;
    *(uint8_t*)0x7fff001fed89 = 0xf0;
    *(uint64_t*)0x7fff001fed88 = v3051;

    // 0x18149cb84: mov qword ptr [rbp - 0x28], r15
    *(uint8_t*)0x7fff001fee0f = t370;
    *(uint8_t*)0x7fff001fee0e = t371;
    *(uint8_t*)0x7fff001fee0d = t372;
    *(uint8_t*)0x7fff001fee0c = t373;
    *(uint8_t*)0x7fff001fee0b = t374;
    *(uint8_t*)0x7fff001fee0a = t375;
    *(uint8_t*)0x7fff001fee09 = t376;
    *(uint64_t*)0x7fff001fee08 = v3512;

    // 0x18149cbd0: mov qword ptr [rdi + r9], r10
    *(uint8_t*)0x7 = t377;
    *(uint8_t*)0x6 = t378;
    *(uint8_t*)0x5 = t379;
    *(uint8_t*)0x4 = t380;
    *(uint8_t*)0x3 = t381;
    *(uint8_t*)0x2 = t382;
    *(uint8_t*)0x1 = t383;
    *(uint64_t*)0x0 = v3608;

    // 0x18149cc15: mov qword ptr [rbp - 0x130], r13
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x1;
    *(uint8_t*)0x7fff001fed03 = 0x7f;
    *(uint8_t*)0x7fff001fed02 = 0xff;
    *(uint8_t*)0x7fff001fed01 = 0xb6;
    *(uint64_t*)0x7fff001fed00 = v3010;

    // 0x18149cc36: mov qword ptr [rbp - 0xc0], rdx
    *(uint8_t*)0x7fff001fed77 = 0x17;
    *(uint8_t*)0x7fff001fed76 = 0xe6;
    *(uint8_t*)0x7fff001fed75 = 0x47;
    *(uint8_t*)0x7fff001fed74 = 0x75;
    *(uint8_t*)0x7fff001fed73 = 0x52;
    *(uint8_t*)0x7fff001fed72 = 0xac;
    *(uint8_t*)0x7fff001fed71 = 0xbe;
    *(uint64_t*)0x7fff001fed70 = v3736;

    // 0x18149cc64: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = t384;
    *(uint8_t*)0x7fff001fed0e = t385;
    *(uint8_t*)0x7fff001fed0d = t386;
    *(uint8_t*)0x7fff001fed0c = t387;
    *(uint8_t*)0x7fff001fed0b = t388;
    *(uint8_t*)0x7fff001fed0a = t389;
    *(uint8_t*)0x7fff001fed09 = t390;
    *(uint64_t*)0x7fff001fed08 = v3785;

    // 0x18149cc7f: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = 0x73;
    *(uint8_t*)0x7fff001fed16 = 0x92;
    *(uint8_t*)0x7fff001fed15 = 0xb7;
    *(uint8_t*)0x7fff001fed14 = 0xbf;
    *(uint8_t*)0x7fff001fed13 = 0x76;
    *(uint8_t*)0x7fff001fed12 = 0x10;
    *(uint8_t*)0x7fff001fed11 = 0xd8;
    *(uint64_t*)0x7fff001fed10 = v3812;

    // 0x18149cc93: mov qword ptr [r9 + rdi], rsi
    *(uint8_t*)0x18031fd2f = t391;
    *(uint8_t*)0x18031fd2e = t392;
    *(uint8_t*)0x18031fd2d = t393;
    *(uint8_t*)0x18031fd2c = t394;
    *(uint8_t*)0x18031fd2b = t395;
    *(uint8_t*)0x18031fd2a = t396;
    *(uint8_t*)0x18031fd29 = t397;
    *(uint64_t*)0x18031fd28 = v3831;

    // 0x18149ccd4: cmp rcx, r10
    *(bytes<0>*)<sym> = 0x308588ad85422dd6;

    // 0x18149ccda: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v3911;

    // 0x18149cd56: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = 0x8e;
    *(uint8_t*)0x7fff001fed1e = 0x52;
    *(uint8_t*)0x7fff001fed1d = 0xc7;
    *(uint8_t*)0x7fff001fed1c = 0xbf;
    *(uint8_t*)0x7fff001fed1b = 0x3;
    *(uint8_t*)0x7fff001fed1a = 0xe3;
    *(uint8_t*)0x7fff001fed19 = 0xf;
    *(uint64_t*)0x7fff001fed18 = v4051;

    // 0x18149cd6d: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = 0xd3;
    *(uint8_t*)0x7fff001fedd6 = 0xad;
    *(uint8_t*)0x7fff001fedd5 = 0x22;
    *(uint8_t*)0x7fff001fedd4 = 0xec;
    *(uint8_t*)0x7fff001fedd3 = 0x8d;
    *(uint8_t*)0x7fff001fedd2 = 0x35;
    *(uint8_t*)0x7fff001fedd1 = 0x15;
    *(uint64_t*)0x7fff001fedd0 = v4028;

    // 0x18149cd84: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = t398;
    *(uint8_t*)0x7fff001fed26 = t399;
    *(uint8_t*)0x7fff001fed25 = t400;
    *(uint8_t*)0x7fff001fed24 = t401;
    *(uint8_t*)0x7fff001fed23 = t402;
    *(uint8_t*)0x7fff001fed22 = t403;
    *(uint8_t*)0x7fff001fed21 = t404;
    *(uint64_t*)0x7fff001fed20 = v4110;

    // 0x18149cd98: mov qword ptr [rbp - 0x108], rdx
    *(uint8_t*)0x7fff001fed2f = 0x71;
    *(uint8_t*)0x7fff001fed2e = 0xad;
    *(uint8_t*)0x7fff001fed2d = 0x38;
    *(uint8_t*)0x7fff001fed2c = 0x40;
    *(uint8_t*)0x7fff001fed2b = 0xfc;
    *(uint8_t*)0x7fff001fed2a = 0x1c;
    *(uint8_t*)0x7fff001fed29 = 0xf0;
    *(uint64_t*)0x7fff001fed28 = v4131;

    // 0x18149cdc3: mov qword ptr [r10 + rsi], r9
    *(uint8_t*)0x18031fd37 = t405;
    *(uint8_t*)0x18031fd36 = t406;
    *(uint8_t*)0x18031fd35 = t407;
    *(uint8_t*)0x18031fd34 = t408;
    *(uint8_t*)0x18031fd33 = t409;
    *(uint8_t*)0x18031fd32 = t410;
    *(uint8_t*)0x18031fd31 = t411;
    *(uint64_t*)0x18031fd30 = v4180;

    // 0x18149cdd9: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = t412;
    *(uint8_t*)0x7fff001fee2e = t413;
    *(uint8_t*)0x7fff001fee2d = t414;
    *(uint8_t*)0x7fff001fee2c = t415;
    *(uint8_t*)0x7fff001fee2b = t416;
    *(uint8_t*)0x7fff001fee2a = t417;
    *(uint8_t*)0x7fff001fee29 = t418;
    *(uint64_t*)0x7fff001fee28 = v4211;

    // 0x18149cee4: mov qword ptr [rbp - 0x78], r8
    *(uint64_t*)0x7fff001fedb8 = v2921;

    // 0x18149ceec: mov qword ptr [rbp - 0x48], r12
    *(uint8_t*)0x7fff001fedef = t419;
    *(uint8_t*)0x7fff001fedee = t420;
    *(uint8_t*)0x7fff001feded = t421;
    *(uint8_t*)0x7fff001fedec = t422;
    *(uint8_t*)0x7fff001fedeb = t423;
    *(uint8_t*)0x7fff001fedea = t424;
    *(uint8_t*)0x7fff001fede9 = t425;
    *(uint64_t*)0x7fff001fede8 = v4531;

    // 0x18149cef4: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t426;
    *(uint8_t*)0x7fff001fede6 = t427;
    *(uint8_t*)0x7fff001fede5 = t428;
    *(uint8_t*)0x7fff001fede4 = t429;
    *(uint8_t*)0x7fff001fede3 = t430;
    *(uint8_t*)0x7fff001fede2 = t431;
    *(uint8_t*)0x7fff001fede1 = t432;
    *(uint64_t*)0x7fff001fede0 = v4546;

    // 0x18149cf39: cmp r14, rcx
    *(bytes<0>*)<sym> = t433;

    // 0x18149cf44: and ecx, ebx
    *(bytes<0>*)<sym> = t434;

    // 0x18149cf49: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = t435;
    *(uint8_t*)0x7fff001fedc6 = t436;
    *(uint8_t*)0x7fff001fedc5 = t437;
    *(uint8_t*)0x7fff001fedc4 = t438;
    *(uint8_t*)0x7fff001fedc3 = t439;
    *(uint8_t*)0x7fff001fedc2 = t440;
    *(uint8_t*)0x7fff001fedc1 = t441;
    *(uint64_t*)0x7fff001fedc0 = v4650;

    // 0x18149d002: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v4865;

    // 0x18149d05b: cmp r12, rcx
    *(bytes<0>*)<sym> = 0xdde5cb5a57182277;

    // 0x18149d08c: mov qword ptr [rbp - 0x68], rax
    *(uint64_t*)0x7fff001fedc8 = v5032;

    // 0x18149d174: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v5314;

    // 0x18149d1be: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x71399c7ea8b97521;

    // 0x18149d1ce: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5421;

    // 0x18149d1fe: mov qword ptr [rbp - 0x80], rdi
    *(uint8_t*)0x7fff001fedb7 = 0x67;
    *(uint8_t*)0x7fff001fedb6 = 0x7b;
    *(uint8_t*)0x7fff001fedb5 = 0x37;
    *(uint8_t*)0x7fff001fedb4 = 0x22;
    *(uint8_t*)0x7fff001fedb3 = 0x65;
    *(uint8_t*)0x7fff001fedb2 = 0xa7;
    *(uint8_t*)0x7fff001fedb1 = 0x60;
    *(uint64_t*)0x7fff001fedb0 = v5488;

    // 0x18149d2e8: mov qword ptr [rbp - 0x100], r8
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v5756;

    // 0x18149d337: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xf03ac1aa83e498c7;

    // 0x18149d349: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = t442;
    *(uint8_t*)0x7fff001fedbe = t443;
    *(uint8_t*)0x7fff001fedbd = t444;
    *(uint8_t*)0x7fff001fedbc = t445;
    *(uint8_t*)0x7fff001fedbb = t446;
    *(uint8_t*)0x7fff001fedba = t447;
    *(uint8_t*)0x7fff001fedb9 = t448;
    *(uint64_t*)0x7fff001fedb8 = v5868;

    // 0x18149d359: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v5885;

    // 0x18149d391: mov qword ptr [rbp - 0xf8], rbx
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v5946;

    // 0x18149d3d9: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = t449;
    *(uint8_t*)0x7fff001fede6 = t450;
    *(uint8_t*)0x7fff001fede5 = t451;
    *(uint8_t*)0x7fff001fede4 = t452;
    *(uint8_t*)0x7fff001fede3 = t453;
    *(uint8_t*)0x7fff001fede2 = t454;
    *(uint8_t*)0x7fff001fede1 = t455;
    *(uint64_t*)0x7fff001fede0 = v6054;

    // 0x18149d3f2: mov qword ptr [rbp - 0x98], r14
    *(uint8_t*)0x7fff001fed9f = t456;
    *(uint8_t*)0x7fff001fed9e = t457;
    *(uint8_t*)0x7fff001fed9d = t458;
    *(uint8_t*)0x7fff001fed9c = t459;
    *(uint8_t*)0x7fff001fed9b = t460;
    *(uint8_t*)0x7fff001fed9a = t461;
    *(uint8_t*)0x7fff001fed99 = t462;
    *(uint64_t*)0x7fff001fed98 = v6091;

    // 0x18149d407: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v6116;

    // 0x18149d42d: mov qword ptr [rbp - 0xf0], rdi
    *(uint8_t*)0x7fff001fed47 = t463;
    *(uint8_t*)0x7fff001fed46 = t464;
    *(uint8_t*)0x7fff001fed45 = t465;
    *(uint8_t*)0x7fff001fed44 = t466;
    *(uint8_t*)0x7fff001fed43 = t467;
    *(uint8_t*)0x7fff001fed42 = t468;
    *(uint8_t*)0x7fff001fed41 = t469;
    *(uint64_t*)0x7fff001fed40 = v6150;

    // 0x18149d43e: mov qword ptr [rbp - 0x40], r10
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v6176;

    // 0x18149d44d: mov qword ptr [rbp - 0x20], rdi
    *(uint8_t*)0x7fff001fee17 = t470;
    *(uint8_t*)0x7fff001fee16 = t471;
    *(uint8_t*)0x7fff001fee15 = t472;
    *(uint8_t*)0x7fff001fee14 = t473;
    *(uint8_t*)0x7fff001fee13 = t474;
    *(uint8_t*)0x7fff001fee12 = t475;
    *(uint8_t*)0x7fff001fee11 = t476;
    *(uint64_t*)0x7fff001fee10 = v6204;

    // 0x18149d479: mov qword ptr [rbp - 0x38], r8
    *(uint8_t*)0x7fff001fedff = t477;
    *(uint8_t*)0x7fff001fedfe = t478;
    *(uint8_t*)0x7fff001fedfd = t479;
    *(uint8_t*)0x7fff001fedfc = t480;
    *(uint8_t*)0x7fff001fedfb = t481;
    *(uint8_t*)0x7fff001fedfa = t482;
    *(uint8_t*)0x7fff001fedf9 = t483;
    *(uint64_t*)0x7fff001fedf8 = v6254;

    // 0x18149d498: mov qword ptr [rbp - 0xd8], rdi
    *(uint8_t*)0x7fff001fed5f = t484;
    *(uint8_t*)0x7fff001fed5e = t485;
    *(uint8_t*)0x7fff001fed5d = t486;
    *(uint8_t*)0x7fff001fed5c = t487;
    *(uint8_t*)0x7fff001fed5b = t488;
    *(uint8_t*)0x7fff001fed5a = t489;
    *(uint8_t*)0x7fff001fed59 = t490;
    *(uint64_t*)0x7fff001fed58 = v6286;

    // 0x18149d4aa: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t491;
    *(uint8_t*)0x7fff001fee0e = t492;
    *(uint8_t*)0x7fff001fee0d = t493;
    *(uint8_t*)0x7fff001fee0c = t494;
    *(uint8_t*)0x7fff001fee0b = t495;
    *(uint8_t*)0x7fff001fee0a = t496;
    *(uint8_t*)0x7fff001fee09 = t497;
    *(uint64_t*)0x7fff001fee08 = v6307;

    // 0x18149d4c2: mov qword ptr [rbp - 0x90], r8
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v6344;

    // 0x18149d4dd: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fedaf = t498;
    *(uint8_t*)0x7fff001fedae = t499;
    *(uint8_t*)0x7fff001fedad = t500;
    *(uint8_t*)0x7fff001fedac = t501;
    *(uint8_t*)0x7fff001fedab = t502;
    *(uint8_t*)0x7fff001fedaa = t503;
    *(uint8_t*)0x7fff001feda9 = t504;
    *(uint64_t*)0x7fff001feda8 = v6377;

    // 0x18149d4fc: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v6412;

    // 0x18149d51b: mov qword ptr [rbp - 0xe8], rsi
    *(uint8_t*)0x7fff001fed4f = t505;
    *(uint8_t*)0x7fff001fed4e = t506;
    *(uint8_t*)0x7fff001fed4d = t507;
    *(uint8_t*)0x7fff001fed4c = t508;
    *(uint8_t*)0x7fff001fed4b = t509;
    *(uint8_t*)0x7fff001fed4a = t510;
    *(uint8_t*)0x7fff001fed49 = t511;
    *(uint64_t*)0x7fff001fed48 = v6447;

    // 0x18149d55f: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = t512;
    *(uint8_t*)0x7fff001fed86 = t513;
    *(uint8_t*)0x7fff001fed85 = t514;
    *(uint8_t*)0x7fff001fed84 = t515;
    *(uint8_t*)0x7fff001fed83 = t516;
    *(uint8_t*)0x7fff001fed82 = t517;
    *(uint8_t*)0x7fff001fed81 = t518;
    *(uint64_t*)0x7fff001fed80 = v6514;

    // 0x18149d56a: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = t519;
    *(uint8_t*)0x7fff001fed56 = t520;
    *(uint8_t*)0x7fff001fed55 = t521;
    *(uint8_t*)0x7fff001fed54 = t522;
    *(uint8_t*)0x7fff001fed53 = t523;
    *(uint8_t*)0x7fff001fed52 = t524;
    *(uint8_t*)0x7fff001fed51 = t525;
    *(uint64_t*)0x7fff001fed50 = v6533;

    // 0x18149d599: mov qword ptr [rbp - 0x10], r13
    *(uint8_t*)0x7fff001fee27 = t526;
    *(uint8_t*)0x7fff001fee26 = t527;
    *(uint8_t*)0x7fff001fee25 = t528;
    *(uint8_t*)0x7fff001fee24 = t529;
    *(uint8_t*)0x7fff001fee23 = t530;
    *(uint8_t*)0x7fff001fee22 = t531;
    *(uint8_t*)0x7fff001fee21 = t532;
    *(uint64_t*)0x7fff001fee20 = v6581;

    // 0x18149d5a1: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v6599;

    // 0x18149d5a8: mov qword ptr [rbp - 0x30], r11
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v6614;

    // 0x18149d5df: mov qword ptr [r14], rdx
    *(uint8_t*)0x7fff001fee47 = t533;
    *(uint8_t*)0x7fff001fee46 = t534;
    *(uint8_t*)0x7fff001fee45 = t535;
    *(uint8_t*)0x7fff001fee44 = t536;
    *(uint8_t*)0x7fff001fee43 = t537;
    *(uint8_t*)0x7fff001fee42 = t538;
    *(uint8_t*)0x7fff001fee41 = t539;
    *(uint64_t*)0x7fff001fee40 = v6696;

    // 0x18149d5e2: mov qword ptr [r14 + 0x38], rcx
    *(uint8_t*)0x7fff001fee7f = t540;
    *(uint8_t*)0x7fff001fee7e = t541;
    *(uint8_t*)0x7fff001fee7d = t542;
    *(uint8_t*)0x7fff001fee7c = t543;
    *(uint8_t*)0x7fff001fee7b = t544;
    *(uint8_t*)0x7fff001fee7a = t545;
    *(uint8_t*)0x7fff001fee79 = t546;
    *(uint64_t*)0x7fff001fee78 = v6686;

    // 0x18149d63a: mov qword ptr [rbp - 0x10], rdi
    *(uint8_t*)0x7fff001fee27 = t547;
    *(uint8_t*)0x7fff001fee26 = t548;
    *(uint8_t*)0x7fff001fee25 = t549;
    *(uint8_t*)0x7fff001fee24 = t550;
    *(uint8_t*)0x7fff001fee23 = t551;
    *(uint8_t*)0x7fff001fee22 = t552;
    *(uint8_t*)0x7fff001fee21 = t553;
    *(uint64_t*)0x7fff001fee20 = v6803;

    // 0x18149d655: mov qword ptr [rbp - 0x20], rdi
    *(uint8_t*)0x7fff001fee17 = 0x63;
    *(uint8_t*)0x7fff001fee16 = 0xf4;
    *(uint8_t*)0x7fff001fee15 = 0xf3;
    *(uint8_t*)0x7fff001fee14 = 0xe1;
    *(uint8_t*)0x7fff001fee13 = 0x70;
    *(uint8_t*)0x7fff001fee12 = 0xdd;
    *(uint8_t*)0x7fff001fee11 = 0x91;
    *(uint64_t*)0x7fff001fee10 = v6838;

    // 0x18149d693: mov qword ptr [r14 + 0x78], rcx
    *(uint8_t*)0x7fff001feebf = t554;
    *(uint8_t*)0x7fff001feebe = t555;
    *(uint8_t*)0x7fff001feebd = t556;
    *(uint8_t*)0x7fff001feebc = t557;
    *(uint8_t*)0x7fff001feebb = t558;
    *(uint8_t*)0x7fff001feeba = t559;
    *(uint8_t*)0x7fff001feeb9 = t560;
    *(uint64_t*)0x7fff001feeb8 = v6938;

    // 0x18149d744: mov qword ptr [rax + 0x80], r8
    *(uint8_t*)0x7fff001feec7 = t561;
    *(uint8_t*)0x7fff001feec6 = t562;
    *(uint8_t*)0x7fff001feec5 = t563;
    *(uint8_t*)0x7fff001feec4 = t564;
    *(uint8_t*)0x7fff001feec3 = t565;
    *(uint8_t*)0x7fff001feec2 = t566;
    *(uint8_t*)0x7fff001feec1 = t567;
    *(uint64_t*)0x7fff001feec0 = v7149;

    // 0x18149d7ea: mov qword ptr [r12 + 0xa0], r9
    *(uint8_t*)0x7fff001feee7 = t568;
    *(uint8_t*)0x7fff001feee6 = t569;
    *(uint8_t*)0x7fff001feee5 = t570;
    *(uint8_t*)0x7fff001feee4 = t571;
    *(uint8_t*)0x7fff001feee3 = t572;
    *(uint8_t*)0x7fff001feee2 = t573;
    *(uint8_t*)0x7fff001feee1 = t574;
    *(uint64_t*)0x7fff001feee0 = v7351;

    // 0x18149d80d: mov qword ptr [r12 + 0xc8], rdx
    *(uint8_t*)0x7fff001fef0f = t575;
    *(uint8_t*)0x7fff001fef0e = t576;
    *(uint8_t*)0x7fff001fef0d = t577;
    *(uint8_t*)0x7fff001fef0c = t578;
    *(uint8_t*)0x7fff001fef0b = t579;
    *(uint8_t*)0x7fff001fef0a = t580;
    *(uint8_t*)0x7fff001fef09 = t581;
    *(uint64_t*)0x7fff001fef08 = v7412;

    // 0x18149d855: mov qword ptr [r12 + 0xf0], rdx
    *(uint8_t*)0x7fff001fef37 = t582;
    *(uint8_t*)0x7fff001fef36 = t583;
    *(uint8_t*)0x7fff001fef35 = t584;
    *(uint8_t*)0x7fff001fef34 = t585;
    *(uint8_t*)0x7fff001fef33 = t586;
    *(uint8_t*)0x7fff001fef32 = t587;
    *(uint8_t*)0x7fff001fef31 = t588;
    *(uint64_t*)0x7fff001fef30 = v7513;

    // 0x18149d865: mov qword ptr [r12 + 0x138], rax
    *(uint8_t*)0x7fff001fef7f = t589;
    *(uint8_t*)0x7fff001fef7e = t590;
    *(uint8_t*)0x7fff001fef7d = t591;
    *(uint8_t*)0x7fff001fef7c = t592;
    *(uint8_t*)0x7fff001fef7b = t593;
    *(uint8_t*)0x7fff001fef7a = t594;
    *(uint8_t*)0x7fff001fef79 = t595;
    *(uint64_t*)0x7fff001fef78 = v7534;

    // 0x18149d88d: mov qword ptr [r12 + 0x170], rbx
    *(uint8_t*)0x7fff001fefb7 = t596;
    *(uint8_t*)0x7fff001fefb6 = t597;
    *(uint8_t*)0x7fff001fefb5 = t598;
    *(uint8_t*)0x7fff001fefb4 = t599;
    *(uint8_t*)0x7fff001fefb3 = t600;
    *(uint8_t*)0x7fff001fefb2 = t601;
    *(uint8_t*)0x7fff001fefb1 = t602;
    *(uint64_t*)0x7fff001fefb0 = v7579;

    // 0x18149d8aa: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = 0xf8;
    *(uint8_t*)0x7fff001fefde = 0xfb;
    *(uint8_t*)0x7fff001fefdd = 0x9d;
    *(uint8_t*)0x7fff001fefdc = 0x45;
    *(uint8_t*)0x7fff001fefdb = 0x33;
    *(uint8_t*)0x7fff001fefda = 0x68;
    *(uint8_t*)0x7fff001fefd9 = 0xf6;
    *(uint64_t*)0x7fff001fefd8 = v7608;

    // 0x1803fc66a: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3f;
    *(uint8_t*)0x7fff001fee39 = 0xc6;
    *(uint64_t*)0x7fff001fee38 = 0x1803fc66f;

    // 0x1803fc677: call 0x18014a172
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3f;
    *(uint8_t*)0x7fff001feff9 = 0xc6;
    *(uint64_t*)0x7fff001feff8 = 0x1803fc67c;

    // 0x18014a172: push rsi
    *(uint8_t*)0x7fff001feff7 = t603;
    *(uint8_t*)0x7fff001feff6 = t604;
    *(uint8_t*)0x7fff001feff5 = t605;
    *(uint8_t*)0x7fff001feff4 = t606;
    *(uint8_t*)0x7fff001feff3 = t607;
    *(uint8_t*)0x7fff001feff2 = t608;
    *(uint8_t*)0x7fff001feff1 = t609;
    *(uint64_t*)0x7fff001feff0 = v7769;

    // 0x18014a173: push rdi
    *(uint8_t*)0x7fff001fefef = t610;
    *(uint8_t*)0x7fff001fefee = t611;
    *(uint8_t*)0x7fff001fefed = t612;
    *(uint8_t*)0x7fff001fefec = t613;
    *(uint8_t*)0x7fff001fefeb = t614;
    *(uint8_t*)0x7fff001fefea = t615;
    *(uint8_t*)0x7fff001fefe9 = t616;
    *(uint64_t*)0x7fff001fefe8 = v7727;

    // 0x18014a174: push rbx
    *(uint8_t*)0x7fff001fefe7 = t617;
    *(uint8_t*)0x7fff001fefe6 = t618;
    *(uint8_t*)0x7fff001fefe5 = t619;
    *(uint8_t*)0x7fff001fefe4 = t620;
    *(uint8_t*)0x7fff001fefe3 = t621;
    *(uint8_t*)0x7fff001fefe2 = t622;
    *(uint8_t*)0x7fff001fefe1 = t623;
    *(uint64_t*)0x7fff001fefe0 = v7761;

    // 0x18014a1c2: test r9, r9
    *(bytes<0>*)<sym> = v7755;

    // 0x18014a1e5: test r9, rcx
    *(bytes<0>*)<sym> = t624;
```
