# Devirtualized pseudocode — chain driver_140422de6

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140422de6` |
| seed | `0xe0541a2ba29cc9c5` |
| insns_emulated | `1561` |
| expected_insns | `1374` |
| halt_reason | `cpu_fault=1 (disasm='div r8' va=0x140097e22)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x140097e22` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1391 |
| raw mem_writes | 1816 |
| stmts after lifting | 3207 |
| constant-only writes before fold | 1936 |
| constant-only writes after fold  | 1936 |
| byte-stores coalesced | 192 |
| stmts killed by DCE | 1167 |
| CSE duplicate RHS avoided | 9 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.08 |

## Final register state (meta.final_regs)

```
   rax = 0xffffffffffffffff
   rcx = 0x1
   rdx = 0x0
   r12 = 0xc7ac1462e6ef78ba
   r13 = 0x8681c1b2370bded3
   rsp = 0x7fff001fee70
   rip = 0x140097e22
```

## CSE common sub-expressions

```
    t1 = (v3421 ^ v3419)
    t2 = (v3423 * v3419)
    t3 = (v3434 >> 0x3c)
    t4 = (v3443 >> 0x20)
    t5 = (v3445 >> (zext<64>(extract<7:0>(v3436)) & 0x3f))
    t6 = (v3452 ^ v3430)
    t7 = (v3466 * v3419)
    t8 = (v3479 ^ v3477)
    t9 = (v3481 * v3477)
   t10 = (v3492 >> 0x3c)
   t11 = (v3501 >> 0x20)
   t12 = (v3503 >> (zext<64>(extract<7:0>(v3494)) & 0x3f))
   t13 = (v3510 ^ v3488)
   t14 = (v3517 * v3477)
   t15 = (v3524 ^ v3473)
   t16 = (v3535 ^ v3528)
   t17 = (v3546 ^ v3544)
   t18 = (v3548 * v3544)
   t19 = (v3559 >> 0x3c)
   t20 = (v3568 >> 0x20)
   t21 = (v3570 >> (zext<64>(extract<7:0>(v3561)) & 0x3f))
   t22 = (v3577 ^ v3555)
   t23 = (v3584 * v3544)
   t24 = (v3591 ^ v3473)
   t25 = (v3602 ^ v3595)
   t26 = (v3604 | v3537)
   t27 = concat(0x0, ((v3651 == 1) ? 0x1 : 0x0))
   t28 = (v3657 ^ v3655)
   t29 = (v3659 * v3655)
   t30 = (v3670 >> 0x3c)
   t31 = (v3679 >> 0x20)
   t32 = (v3681 >> (zext<64>(extract<7:0>(v3672)) & 0x3f))
   t33 = (v3688 ^ v3666)
   t34 = (v3695 * v3655)
   t35 = (v3702 ^ v3473)
   t36 = concat(0x0, ((v3735 == 1) ? 0x1 : 0x0))
   t37 = (v3275 ^ v3748)
   t38 = (v3750 * v3748)
   t39 = (v3761 >> 0x3c)
   t40 = (v3770 >> 0x20)
   t41 = (v3772 >> (zext<64>(extract<7:0>(v3763)) & 0x3f))
   t42 = (v3779 ^ v3757)
   t43 = (v3786 * v3748)
   t44 = (v3793 ^ v3473)
   t45 = (v3822 + v3814)
   t46 = (v3964 & 0xffffffffffffff00)
   t47 = (v3973 | v3966)
   t48 = (v3260 - v3975)
   t49 = (v3990 + v3975)
   t50 = (v4025 * v4027)
   t51 = (v4055 * v4027)
   t52 = (v4140 - v4138)
   t53 = (v4150 + v4138)
   t54 = (v4181 + v4173)
   t55 = (v4539 ^ v4537)
   t56 = (v4541 * v4537)
   t57 = (v4552 >> 0x3c)
   t58 = (v4561 >> 0x20)
   t59 = (v4563 >> (zext<64>(extract<7:0>(v4554)) & 0x3f))
   t60 = (v4570 ^ v4548)
   t61 = (v4588 ^ v4586)
   t62 = (v4590 * v4586)
   t63 = (v4601 >> 0x3c)
   t64 = (v4610 >> 0x20)
   t65 = (v4612 >> (zext<64>(extract<7:0>(v4603)) & 0x3f))
   t66 = (v4584 * v4537)
   t67 = (v4619 ^ v4597)
   t68 = (v4630 * v4586)
   t69 = (v4637 ^ v4626)
   t70 = (v4648 ^ v4641)
   t71 = concat(0x0, ((v4662 == 0) ? 0x1 : 0x0))
   t72 = (v4690 ^ v4677)
   t73 = (v4692 * v4677)
   t74 = (v4703 >> 0x3c)
   t75 = (v4712 >> 0x20)
   t76 = (v4714 >> (zext<64>(extract<7:0>(v4705)) & 0x3f))
   t77 = (v4721 ^ v4699)
   t78 = (v4728 * v4677)
   t79 = (v4735 ^ v4626)
   t80 = (v4757 ^ v4739)
   t81 = concat(0x0, ((v4771 == 0) ? 0x1 : 0x0))
   t82 = (v4788 ^ v4786)
   t83 = (v4790 * v4786)
   t84 = (v4801 >> 0x3c)
   t85 = (v4810 >> 0x20)
   t86 = (v4812 >> (zext<64>(extract<7:0>(v4803)) & 0x3f))
   t87 = (v4819 ^ v4797)
   t88 = (v4826 * v4786)
   t89 = (v4833 ^ v4626)
   t90 = concat(0x0, ((v4866 == 1) ? 0x1 : 0x0))
   t91 = concat(0x0, ((v4866 == 0) ? 0x1 : 0x0))
   t92 = (v4898 ^ v4885)
   t93 = (v4900 * v4885)
   t94 = (v4911 >> 0x3c)
   t95 = (v4920 >> 0x20)
   t96 = (v4922 >> (zext<64>(extract<7:0>(v4913)) & 0x3f))
   t97 = (v4929 ^ v4907)
   t98 = (v4936 * v4885)
   t99 = (v4949 ^ v4947)
  t100 = (v4951 * v4947)
  t101 = (v4962 >> 0x3c)
  t102 = (v4971 >> 0x20)
  t103 = (v4973 >> (zext<64>(extract<7:0>(v4964)) & 0x3f))
  t104 = (v4980 ^ v4958)
  t105 = (v4987 * v4947)
  t106 = (v4943 ^ v4994)
  t107 = (v5005 ^ v4998)
  t108 = (v5016 ^ v5014)
  t109 = (v5029 * v5014)
  t110 = (v5040 >> 0x3c)
  t111 = (v5049 >> 0x20)
  t112 = (v5051 >> (zext<64>(extract<7:0>(v5042)) & 0x3f))
  t113 = (v5058 ^ v5036)
  t114 = (v5065 * v5014)
  t115 = (v5072 ^ v4994)
  t116 = (v4883 ^ v5094)
  t117 = (v5096 * v5094)
  t118 = (v5107 >> 0x3c)
  t119 = (v5116 >> 0x20)
  t120 = (v5118 >> (zext<64>(extract<7:0>(v5109)) & 0x3f))
  t121 = (v5132 ^ v5076)
  t122 = (v5134 | v5007)
  t123 = (v5125 ^ v5103)
  t124 = (v5148 * v5094)
  t125 = (v5155 ^ v4994)
  t126 = (v5166 ^ v5159)
  t127 = (v5168 | v5141)
  t128 = concat(0x0, ((v5198 == 1) ? 0x1 : 0x0))
  t129 = (v4675 | v4494)
  t130 = (v4784 | v5202)
  t131 = (v4881 | v5209)
  t132 = (v5279 * v5272)
  t133 = (v5285 + v5281)
  t134 = (v5287 * v2055)
  t135 = (v6026 * v5431)
  t136 = (v7800 | v4657)
  t137 = concat(0x0, ((v7807 == 1) ? 0x1 : 0x0))
  t138 = (v7820 ^ v7818)
  t139 = (v7822 * v7818)
  t140 = (v7833 >> 0x3c)
  t141 = (v7842 >> 0x20)
  t142 = (v7844 >> (zext<64>(extract<7:0>(v7835)) & 0x3f))
  t143 = (v7851 ^ v7829)
  t144 = (v7880 * v7818)
  t145 = (v7887 ^ v4626)
  t146 = (v7909 - v7756)
  t147 = (v7929 ^ v7927)
  t148 = (v7931 * v7927)
  t149 = (v7942 >> 0x3c)
  t150 = (v7951 >> 0x20)
  t151 = (v7953 >> (zext<64>(extract<7:0>(v7944)) & 0x3f))
  t152 = (v7967 + v7919)
  t153 = (v7960 ^ v7938)
  t154 = (v7977 * v7927)
  t155 = (v7984 ^ v4994)
  t156 = (v8106 + v7988)
  t157 = (v7988 - v7756)
  t158 = (v8190 + v8182)
  t159 = (v8471 - v8452)
  t160 = (v8473 + v8481)
  t161 = (v8532 - v8270)
  t162 = (v8553 + v8545)
  t163 = (v8672 - v8639)
  t164 = (v8674 + v8649)
  t165 = (v7891 + v8019)
  t166 = (v8764 + v8756)
  t167 = (v8785 - v5527)
  t168 = (v8916 * v8918)
  t169 = (v8918 - v8924)
  t170 = (v8920 - v8924)
  t171 = (v8938 - v8934)
  t172 = (v9232 - v9234)
  t173 = (v9244 + v9234)
  t174 = (v9267 - v9269)
  t175 = (v9279 + v9269)
  t176 = (v9434 - v9436)
  t177 = (v9446 + v9436)
  t178 = (v9482 + v8934)
  t179 = (v8926 - v8934)
  t180 = (v9541 - v9543)
  t181 = (v9543 + v9553)
  t182 = (v9545 - v9553)
  t183 = (v9603 - v9605)
  t184 = (v9615 + v9605)
  t185 = (v9778 + v9770)
  t186 = extract<63:56>(v2048)
  t187 = extract<55:48>(v2048)
  t188 = extract<47:40>(v2048)
  t189 = extract<39:32>(v2048)
  t190 = extract<31:24>(v2048)
  t191 = extract<23:16>(v2048)
  t192 = extract<15:8>(v2048)
  t193 = extract<63:56>(v2050)
  t194 = extract<55:48>(v2050)
  t195 = extract<47:40>(v2050)
  t196 = extract<39:32>(v2050)
  t197 = extract<31:24>(v2050)
  t198 = extract<23:16>(v2050)
  t199 = extract<15:8>(v2050)
  t200 = extract<63:56>(v2054)
  t201 = extract<55:48>(v2054)
  t202 = extract<47:40>(v2054)
  t203 = extract<39:32>(v2054)
  t204 = extract<31:24>(v2054)
  t205 = extract<23:16>(v2054)
  t206 = extract<15:8>(v2054)
  t207 = extract<63:56>(v2058)
  t208 = extract<55:48>(v2058)
  t209 = extract<47:40>(v2058)
  t210 = extract<39:32>(v2058)
  t211 = extract<31:24>(v2058)
  t212 = extract<23:16>(v2058)
  t213 = extract<15:8>(v2058)
  t214 = extract<63:56>(v2056)
  t215 = extract<55:48>(v2056)
  t216 = extract<47:40>(v2056)
  t217 = extract<39:32>(v2056)
  t218 = extract<31:24>(v2056)
  t219 = extract<23:16>(v2056)
  t220 = extract<15:8>(v2056)
  t221 = extract<63:56>(v2051)
  t222 = extract<55:48>(v2051)
  t223 = extract<47:40>(v2051)
  t224 = extract<39:32>(v2051)
  t225 = extract<31:24>(v2051)
  t226 = extract<23:16>(v2051)
  t227 = extract<15:8>(v2051)
  t228 = extract<63:56>(v2053)
  t229 = extract<55:48>(v2053)
  t230 = extract<47:40>(v2053)
  t231 = extract<39:32>(v2053)
  t232 = extract<31:24>(v2053)
  t233 = extract<23:16>(v2053)
  t234 = extract<15:8>(v2053)
  t235 = extract<63:56>(v2055)
  t236 = extract<55:48>(v2055)
  t237 = extract<47:40>(v2055)
  t238 = extract<39:32>(v2055)
  t239 = extract<31:24>(v2055)
  t240 = extract<23:16>(v2055)
  t241 = extract<15:8>(v2055)
  t242 = extract<63:56>(v2057)
  t243 = extract<55:48>(v2057)
  t244 = extract<47:40>(v2057)
  t245 = extract<39:32>(v2057)
  t246 = extract<31:24>(v2057)
  t247 = extract<23:16>(v2057)
  t248 = extract<15:8>(v2057)
  t249 = extract<63:56>(v2403)
  t250 = extract<55:48>(v2403)
  t251 = extract<47:40>(v2403)
  t252 = extract<39:32>(v2403)
  t253 = extract<31:24>(v2403)
  t254 = extract<23:16>(v2403)
  t255 = extract<15:8>(v2403)
  t256 = extract<63:56>(v2059)
  t257 = extract<55:48>(v2059)
  t258 = extract<47:40>(v2059)
  t259 = extract<39:32>(v2059)
  t260 = extract<31:24>(v2059)
  t261 = extract<23:16>(v2059)
  t262 = extract<15:8>(v2059)
  t263 = extract<63:56>(v2049)
  t264 = extract<55:48>(v2049)
  t265 = extract<47:40>(v2049)
  t266 = extract<39:32>(v2049)
  t267 = extract<31:24>(v2049)
  t268 = extract<23:16>(v2049)
  t269 = extract<15:8>(v2049)
  t270 = extract<63:56>(v3247)
  t271 = extract<55:48>(v3247)
  t272 = extract<47:40>(v3247)
  t273 = extract<39:32>(v3247)
  t274 = extract<31:24>(v3247)
  t275 = extract<23:16>(v3247)
  t276 = extract<15:8>(v3247)
  t277 = extract<63:56>(v3262)
  t278 = extract<55:48>(v3262)
  t279 = extract<47:40>(v3262)
  t280 = extract<39:32>(v3262)
  t281 = extract<31:24>(v3262)
  t282 = extract<23:16>(v3262)
  t283 = extract<15:8>(v3262)
  t284 = extract<63:56>(v3277)
  t285 = extract<55:48>(v3277)
  t286 = extract<47:40>(v3277)
  t287 = extract<39:32>(v3277)
  t288 = extract<31:24>(v3277)
  t289 = extract<23:16>(v3277)
  t290 = extract<15:8>(v3277)
  t291 = extract<63:56>(v3290)
  t292 = extract<55:48>(v3290)
  t293 = extract<47:40>(v3290)
  t294 = extract<39:32>(v3290)
  t295 = extract<31:24>(v3290)
  t296 = extract<23:16>(v3290)
  t297 = extract<15:8>(v3290)
  t298 = extract<63:56>(v3303)
  t299 = extract<55:48>(v3303)
  t300 = extract<47:40>(v3303)
  t301 = extract<39:32>(v3303)
  t302 = extract<31:24>(v3303)
  t303 = extract<23:16>(v3303)
  t304 = extract<15:8>(v3303)
  t305 = (v3713 - v3720)
  t306 = extract<63:56>(v3928)
  t307 = extract<55:48>(v3928)
  t308 = extract<47:40>(v3928)
  t309 = extract<39:32>(v3928)
  t310 = extract<31:24>(v3928)
  t311 = extract<23:16>(v3928)
  t312 = extract<15:8>(v3928)
  t313 = extract<63:56>(v3994)
  t314 = extract<55:48>(v3994)
  t315 = extract<47:40>(v3994)
  t316 = extract<39:32>(v3994)
  t317 = extract<31:24>(v3994)
  t318 = extract<23:16>(v3994)
  t319 = extract<15:8>(v3994)
  t320 = extract<63:56>(v4086)
  t321 = extract<55:48>(v4086)
  t322 = extract<47:40>(v4086)
  t323 = extract<39:32>(v4086)
  t324 = extract<31:24>(v4086)
  t325 = extract<23:16>(v4086)
  t326 = extract<15:8>(v4086)
  t327 = extract<63:56>(v4119)
  t328 = extract<55:48>(v4119)
  t329 = extract<47:40>(v4119)
  t330 = extract<39:32>(v4119)
  t331 = extract<31:24>(v4119)
  t332 = extract<23:16>(v4119)
  t333 = extract<15:8>(v4119)
  t334 = extract<63:56>(v4154)
  t335 = extract<55:48>(v4154)
  t336 = extract<47:40>(v4154)
  t337 = extract<39:32>(v4154)
  t338 = extract<31:24>(v4154)
  t339 = extract<23:16>(v4154)
  t340 = extract<15:8>(v4154)
  t341 = extract<63:56>(v4300)
  t342 = extract<55:48>(v4300)
  t343 = extract<47:40>(v4300)
  t344 = extract<39:32>(v4300)
  t345 = extract<31:24>(v4300)
  t346 = extract<23:16>(v4300)
  t347 = extract<15:8>(v4300)
  t348 = extract<63:56>(v4657)
  t349 = extract<55:48>(v4657)
  t350 = extract<47:40>(v4657)
  t351 = extract<39:32>(v4657)
  t352 = extract<31:24>(v4657)
  t353 = extract<23:16>(v4657)
  t354 = extract<15:8>(v4657)
  t355 = extract<63:56>(v4329)
  t356 = extract<55:48>(v4329)
  t357 = extract<47:40>(v4329)
  t358 = extract<39:32>(v4329)
  t359 = extract<31:24>(v4329)
  t360 = extract<23:16>(v4329)
  t361 = extract<15:8>(v4329)
  t362 = extract<63:56>(v4626)
  t363 = extract<55:48>(v4626)
  t364 = extract<47:40>(v4626)
  t365 = extract<39:32>(v4626)
  t366 = extract<31:24>(v4626)
  t367 = extract<23:16>(v4626)
  t368 = extract<15:8>(v4626)
  t369 = extract<63:56>(v4766)
  t370 = extract<55:48>(v4766)
  t371 = extract<47:40>(v4766)
  t372 = extract<39:32>(v4766)
  t373 = extract<31:24>(v4766)
  t374 = extract<23:16>(v4766)
  t375 = extract<15:8>(v4766)
  t376 = (v4837 - v4844)
  t377 = extract<63:56>(v4883)
  t378 = extract<55:48>(v4883)
  t379 = extract<47:40>(v4883)
  t380 = extract<39:32>(v4883)
  t381 = extract<31:24>(v4883)
  t382 = extract<23:16>(v4883)
  t383 = extract<15:8>(v4883)
  t384 = extract<63:56>(v4994)
  t385 = extract<55:48>(v4994)
  t386 = extract<47:40>(v4994)
  t387 = extract<39:32>(v4994)
  t388 = extract<31:24>(v4994)
  t389 = extract<23:16>(v4994)
  t390 = extract<15:8>(v4994)
  t391 = extract<63:56>(v5297)
  t392 = extract<55:48>(v5297)
  t393 = extract<47:40>(v5297)
  t394 = extract<39:32>(v5297)
  t395 = extract<31:24>(v5297)
  t396 = extract<23:16>(v5297)
  t397 = extract<15:8>(v5297)
  t398 = extract<63:56>(v5325)
  t399 = extract<55:48>(v5325)
  t400 = extract<47:40>(v5325)
  t401 = extract<39:32>(v5325)
  t402 = extract<31:24>(v5325)
  t403 = extract<23:16>(v5325)
  t404 = extract<15:8>(v5325)
  t405 = extract<63:56>(v5351)
  t406 = extract<55:48>(v5351)
  t407 = extract<47:40>(v5351)
  t408 = extract<39:32>(v5351)
  t409 = extract<31:24>(v5351)
  t410 = extract<23:16>(v5351)
  t411 = extract<15:8>(v5351)
  t412 = extract<63:56>(v5364)
  t413 = extract<55:48>(v5364)
  t414 = extract<47:40>(v5364)
  t415 = extract<39:32>(v5364)
  t416 = extract<31:24>(v5364)
  t417 = extract<23:16>(v5364)
  t418 = extract<15:8>(v5364)
  t419 = extract<63:56>(v5379)
  t420 = extract<55:48>(v5379)
  t421 = extract<47:40>(v5379)
  t422 = extract<39:32>(v5379)
  t423 = extract<31:24>(v5379)
  t424 = extract<23:16>(v5379)
  t425 = extract<15:8>(v5379)
  t426 = extract<63:56>(v5405)
  t427 = extract<55:48>(v5405)
  t428 = extract<47:40>(v5405)
  t429 = extract<39:32>(v5405)
  t430 = extract<31:24>(v5405)
  t431 = extract<23:16>(v5405)
  t432 = extract<15:8>(v5405)
  t433 = extract<63:56>(v5418)
  t434 = extract<55:48>(v5418)
  t435 = extract<47:40>(v5418)
  t436 = extract<39:32>(v5418)
  t437 = extract<31:24>(v5418)
  t438 = extract<23:16>(v5418)
  t439 = extract<15:8>(v5418)
  t440 = extract<63:56>(v5431)
  t441 = extract<55:48>(v5431)
  t442 = extract<47:40>(v5431)
  t443 = extract<39:32>(v5431)
  t444 = extract<31:24>(v5431)
  t445 = extract<23:16>(v5431)
  t446 = extract<15:8>(v5431)
  t447 = extract<63:56>(v5444)
  t448 = extract<55:48>(v5444)
  t449 = extract<47:40>(v5444)
  t450 = extract<39:32>(v5444)
  t451 = extract<31:24>(v5444)
  t452 = extract<23:16>(v5444)
  t453 = extract<15:8>(v5444)
  t454 = extract<63:56>(v6028)
  t455 = extract<55:48>(v6028)
  t456 = extract<47:40>(v6028)
  t457 = extract<39:32>(v6028)
  t458 = extract<31:24>(v6028)
  t459 = extract<23:16>(v6028)
  t460 = extract<15:8>(v6028)
  t461 = extract<7:0>(v6028)
  t462 = extract<63:56>(v7891)
  t463 = extract<55:48>(v7891)
  t464 = extract<47:40>(v7891)
  t465 = extract<39:32>(v7891)
  t466 = extract<31:24>(v7891)
  t467 = extract<23:16>(v7891)
  t468 = extract<15:8>(v7891)
  t469 = extract<63:56>((v7891 + v8019))
  t470 = extract<55:48>((v7891 + v8019))
  t471 = extract<47:40>((v7891 + v8019))
  t472 = extract<39:32>((v7891 + v8019))
  t473 = extract<31:24>((v7891 + v8019))
  t474 = extract<23:16>((v7891 + v8019))
  t475 = extract<15:8>((v7891 + v8019))
  t476 = extract<63:56>(v8135)
  t477 = extract<55:48>(v8135)
  t478 = extract<47:40>(v8135)
  t479 = extract<39:32>(v8135)
  t480 = extract<31:24>(v8135)
  t481 = extract<23:16>(v8135)
  t482 = extract<15:8>(v8135)
  t483 = extract<63:56>(v8414)
  t484 = extract<55:48>(v8414)
  t485 = extract<47:40>(v8414)
  t486 = extract<39:32>(v8414)
  t487 = extract<31:24>(v8414)
  t488 = extract<23:16>(v8414)
  t489 = extract<15:8>(v8414)
  t490 = extract<63:56>(v8483)
  t491 = extract<55:48>(v8483)
  t492 = extract<47:40>(v8483)
  t493 = extract<39:32>(v8483)
  t494 = extract<31:24>(v8483)
  t495 = extract<23:16>(v8483)
  t496 = extract<15:8>(v8483)
  t497 = extract<63:56>(v8682)
  t498 = extract<55:48>(v8682)
  t499 = extract<47:40>(v8682)
  t500 = extract<39:32>(v8682)
  t501 = extract<31:24>(v8682)
  t502 = extract<23:16>(v8682)
  t503 = extract<15:8>(v8682)
  t504 = extract<63:56>(v8766)
  t505 = extract<55:48>(v8766)
  t506 = extract<47:40>(v8766)
  t507 = extract<39:32>(v8766)
  t508 = extract<31:24>(v8766)
  t509 = extract<23:16>(v8766)
  t510 = extract<15:8>(v8766)
  t511 = extract<63:56>(v8795)
  t512 = extract<55:48>(v8795)
  t513 = extract<47:40>(v8795)
  t514 = extract<39:32>(v8795)
  t515 = extract<31:24>(v8795)
  t516 = extract<23:16>(v8795)
  t517 = extract<15:8>(v8795)
  t518 = extract<63:56>(v9248)
  t519 = extract<55:48>(v9248)
  t520 = extract<47:40>(v9248)
  t521 = extract<39:32>(v9248)
  t522 = extract<31:24>(v9248)
  t523 = extract<23:16>(v9248)
  t524 = extract<15:8>(v9248)
  t525 = extract<63:56>(v9283)
  t526 = extract<55:48>(v9283)
  t527 = extract<47:40>(v9283)
  t528 = extract<39:32>(v9283)
  t529 = extract<31:24>(v9283)
  t530 = extract<23:16>(v9283)
  t531 = extract<15:8>(v9283)
  t532 = extract<63:56>(v9450)
  t533 = extract<55:48>(v9450)
  t534 = extract<47:40>(v9450)
  t535 = extract<39:32>(v9450)
  t536 = extract<31:24>(v9450)
  t537 = extract<23:16>(v9450)
  t538 = extract<15:8>(v9450)
  t539 = extract<63:56>(v9469)
  t540 = extract<55:48>(v9469)
  t541 = extract<47:40>(v9469)
  t542 = extract<39:32>(v9469)
  t543 = extract<31:24>(v9469)
  t544 = extract<23:16>(v9469)
  t545 = extract<15:8>(v9469)
  t546 = extract<63:56>(v9522)
  t547 = extract<55:48>(v9522)
  t548 = extract<47:40>(v9522)
  t549 = extract<39:32>(v9522)
  t550 = extract<31:24>(v9522)
  t551 = extract<23:16>(v9522)
  t552 = extract<15:8>(v9522)
  t553 = extract<63:56>(v9584)
  t554 = extract<55:48>(v9584)
  t555 = extract<47:40>(v9584)
  t556 = extract<39:32>(v9584)
  t557 = extract<31:24>(v9584)
  t558 = extract<23:16>(v9584)
  t559 = extract<15:8>(v9584)
  t560 = extract<63:56>(v9619)
  t561 = extract<55:48>(v9619)
  t562 = extract<47:40>(v9619)
  t563 = extract<39:32>(v9619)
  t564 = extract<31:24>(v9619)
  t565 = extract<23:16>(v9619)
  t566 = extract<15:8>(v9619)
  t567 = extract<63:56>(v9992)
  t568 = extract<55:48>(v9992)
  t569 = extract<47:40>(v9992)
  t570 = extract<39:32>(v9992)
  t571 = extract<31:24>(v9992)
  t572 = extract<23:16>(v9992)
  t573 = extract<15:8>(v9992)
  t574 = extract<63:56>(v9968)
  t575 = extract<55:48>(v9968)
  t576 = extract<47:40>(v9968)
  t577 = extract<39:32>(v9968)
  t578 = extract<31:24>(v9968)
  t579 = extract<23:16>(v9968)
  t580 = extract<15:8>(v9968)
  t581 = extract<63:56>(v9990)
  t582 = extract<55:48>(v9990)
  t583 = extract<47:40>(v9990)
  t584 = extract<39:32>(v9990)
  t585 = extract<31:24>(v9990)
  t586 = extract<23:16>(v9990)
  t587 = extract<15:8>(v9990)
  t588 = extract<63:56>(v9976)
  t589 = extract<55:48>(v9976)
  t590 = extract<47:40>(v9976)
  t591 = extract<39:32>(v9976)
  t592 = extract<31:24>(v9976)
  t593 = extract<23:16>(v9976)
  t594 = extract<15:8>(v9976)
  t595 = extract<63:56>(v10008)
  t596 = extract<55:48>(v10008)
  t597 = extract<47:40>(v10008)
  t598 = extract<39:32>(v10008)
  t599 = extract<31:24>(v10008)
  t600 = extract<23:16>(v10008)
  t601 = extract<15:8>(v10008)
  t602 = extract<63:56>(v9998)
  t603 = extract<55:48>(v9998)
  t604 = extract<47:40>(v9998)
  t605 = extract<39:32>(v9998)
  t606 = extract<31:24>(v9998)
  t607 = extract<23:16>(v9998)
  t608 = extract<15:8>(v9998)
  t609 = extract<63:56>(v10006)
  t610 = extract<55:48>(v10006)
  t611 = extract<47:40>(v10006)
  t612 = extract<39:32>(v10006)
  t613 = extract<31:24>(v10006)
  t614 = extract<23:16>(v10006)
  t615 = extract<15:8>(v10006)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x140022631: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141b24569: mov rbp, rsp
    rbp = v2770;

    // 0x141b24570: mov rax, qword ptr [r12 + 0xa8]
    rax = v2315;

    // 0x141b24578: mov rdi, qword ptr [r12 + 0xf0]
    rdi = v2406;

    // 0x141b24580: mov rdx, qword ptr [r12 + 0x198]
    rdx = v2731;

    // 0x141b24609: mov r8, rdi
    r8 = v2794;

    // 0x141b2460c: xor r8, rdx
    r8 = v2915;

    // 0x141b24613: mov rcx, r8
    rcx = v2926;

    // 0x141b2461a: mov r9, r8
    r9 = v2926;

    // 0x141b24621: mov rsi, qword ptr [r12 + 0xc0]
    rsi = v2390;

    // 0x141b24647: mov r15, r9
    r15 = v2993;

    // 0x141b24654: mov r8, rdi
    r8 = v2794;

    // 0x141b24657: xor r8, rdx
    r8 = v2999;

    // 0x141b2465e: mov rcx, r8
    rcx = v3010;

    // 0x141b24665: mov rax, r8
    rax = v3010;

    // 0x141b24679: mov rsi, rdi
    rsi = v2794;

    // 0x141b2467c: xor rsi, r9
    rsi = v3039;

    // 0x141b24683: mov rcx, rsi
    rcx = v3050;

    // 0x141b2468a: mov rbx, rsi
    rbx = v3050;

    // 0x141b246bc: mov r8, rdi
    r8 = v2794;

    // 0x141b246bf: xor r8, rsi
    r8 = v3117;

    // 0x141b246c6: mov rcx, r8
    rcx = v3128;

    // 0x141b246cd: mov r9, r8
    r9 = v3128;

    // 0x141b2470f: mov rcx, qword ptr [r12]
    rcx = v2710;

    // 0x141b24717: mov rcx, qword ptr [r12 + 8]
    rcx = v2048;

    // 0x141b24720: mov r15, qword ptr [r12 + 0x30]
    r15 = v2050;

    // 0x141b24725: mov rcx, qword ptr [r12 + 0x88]
    rcx = v2058;

    // 0x141b24731: mov r8, qword ptr [r12 + 0x100]
    r8 = v2055;

    // 0x141b24739: mov rcx, qword ptr [r12 + 0x150]
    rcx = v2403;

    // 0x141b24745: mov rcx, qword ptr [r12 + 0x158]
    rcx = v2059;

    // 0x141b24751: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2049;

    // 0x141b24776: xor rdi, rsi
    rdi = v3333;

    // 0x141b2477d: mov rcx, rdi
    rcx = v3342;

    // 0x141b24784: mov r11, rdi
    r11 = v3342;

    // 0x141b247bb: mov rsi, r8
    rsi = v3275;

    // 0x141b247be: xor rsi, rax
    rsi = t1;

    // 0x141b247c1: imul rsi, rax
    rsi = t2;

    // 0x141b247c5: mov rcx, rsi
    rcx = v3430;

    // 0x141b247c8: shr rcx, 0x3c
    rcx = t3;

    // 0x141b247cc: mov rdi, rsi
    rdi = v3430;

    // 0x141b247cf: shr rdi, 0x20
    rdi = t4;

    // 0x141b247d3: shr rdi, cl
    rdi = t5;

    // 0x141b247d9: xor rdi, rsi
    rdi = t6;

    // 0x141b247dc: imul rdi, rax
    rdi = t7;

    // 0x141b247ea: mov rsi, r8
    rsi = v3275;

    // 0x141b247ed: xor rsi, rax
    rsi = t8;

    // 0x141b247f0: imul rsi, rax
    rsi = t9;

    // 0x141b247f4: mov rcx, rsi
    rcx = v3488;

    // 0x141b247f7: shr rcx, 0x3c
    rcx = t10;

    // 0x141b247fb: mov r10, rsi
    r10 = v3488;

    // 0x141b247fe: shr r10, 0x20
    r10 = t11;

    // 0x141b24802: shr r10, cl
    r10 = t12;

    // 0x141b24805: xor r10, rsi
    r10 = t13;

    // 0x141b24808: imul r10, rax
    r10 = t14;

    // 0x141b2480c: xor r10, rdi
    r10 = t15;

    // 0x141b24819: xor rsi, r10
    rsi = t16;

    // 0x141b24826: mov r10, r8
    r10 = v3275;

    // 0x141b24829: xor r10, rax
    r10 = t17;

    // 0x141b2482c: imul r10, rax
    r10 = t18;

    // 0x141b24830: mov rcx, r10
    rcx = v3555;

    // 0x141b24833: shr rcx, 0x3c
    rcx = t19;

    // 0x141b24837: mov r11, r10
    r11 = v3555;

    // 0x141b2483a: shr r11, 0x20
    r11 = t20;

    // 0x141b2483e: shr r11, cl
    r11 = t21;

    // 0x141b24841: xor r11, r10
    r11 = t22;

    // 0x141b24844: imul r11, rax
    r11 = t23;

    // 0x141b24848: xor r11, rdi
    r11 = t24;

    // 0x141b24855: xor rcx, r11
    rcx = t25;

    // 0x141b2485c: mov r10, qword ptr [rbp - 0x10]
    r10 = v2796;

    // 0x141b2486d: sub rax, r9
    rax = v3624;

    // 0x141b2487a: or rcx, rsi
    rcx = t26;

    // 0x141b2487d: sete bl
    rbx = t27;

    // 0x141b2488a: mov rdx, r8
    rdx = v3275;

    // 0x141b2488d: xor rdx, rsi
    rdx = t28;

    // 0x141b24890: imul rdx, rsi
    rdx = t29;

    // 0x141b24894: mov rcx, rdx
    rcx = v3666;

    // 0x141b24897: shr rcx, 0x3c
    rcx = t30;

    // 0x141b2489b: mov r11, rdx
    r11 = v3666;

    // 0x141b2489e: shr r11, 0x20
    r11 = t31;

    // 0x141b248a2: shr r11, cl
    r11 = t32;

    // 0x141b248a5: xor r11, rdx
    r11 = t33;

    // 0x141b248a8: imul r11, rsi
    r11 = t34;

    // 0x141b248af: xor r11, rdi
    r11 = t35;

    // 0x141b248c1: sete sil
    rsi = t36;

    // 0x141b248d5: xor r8, rdx
    r8 = t37;

    // 0x141b248d8: imul r8, rdx
    r8 = t38;

    // 0x141b248dc: mov rcx, r8
    rcx = v3757;

    // 0x141b248df: shr rcx, 0x3c
    rcx = t39;

    // 0x141b248e3: mov r14, r8
    r14 = v3757;

    // 0x141b248e6: shr r14, 0x20
    r14 = t40;

    // 0x141b248ea: shr r14, cl
    r14 = t41;

    // 0x141b248ed: xor r14, r8
    r14 = t42;

    // 0x141b248f0: imul r14, rdx
    r14 = t43;

    // 0x141b248f4: xor r14, rdi
    r14 = t44;

    // 0x141b248f7: mov rcx, r14
    rcx = v3797;

    // 0x141b248fa: sub rcx, r9
    rcx = v3804;

    // 0x141b248fd: sub rcx, rax
    rcx = v3806;

    // 0x141b2490a: add rdx, rcx
    rdx = t45;

    // 0x141b2490d: mov r11, qword ptr [rbp - 0x18]
    r11 = v3234;

    // 0x141b24911: add r9, r11
    r9 = v3832;

    // 0x141b24914: add r9, rax
    r9 = v3834;

    // 0x141b24928: add rax, rdx
    rax = v3852;

    // 0x141b2492b: mov rdx, qword ptr [rbp - 0x10]
    rdx = v2796;

    // 0x141b2493a: mov rbx, qword ptr [rbp - 0x20]
    rbx = v3318;

    // 0x141b2493e: mov rdi, qword ptr [rbp - 0x28]
    rdi = v3247;

    // 0x141b24942: sub rdi, rbx
    rdi = v3898;

    // 0x141b2494b: or rcx, rsi
    rcx = v3910;

    // 0x141b2494e: imul rdi, rcx
    rdi = v3900;

    // 0x141b24952: add rdi, rbx
    rdi = v3924;

    // 0x141b24960: mov rdi, rdx
    rdi = v3954;

    // 0x141b24963: mov rdx, r15
    rdx = v3260;

    // 0x141b24966: and rdx, 0xffffffffffffff00
    rdx = t46;

    // 0x141b24971: or rdi, rdx
    rdi = t47;

    // 0x141b24974: sub r15, rdi
    r15 = t48;

    // 0x141b24977: imul r15, rcx
    r15 = v3982;

    // 0x141b2497b: add r15, rdi
    r15 = t49;

    // 0x141b2499f: mov r15, qword ptr [rbp - 0x30]
    r15 = v3277;

    // 0x141b249a3: imul r8, r15
    r8 = t50;

    // 0x141b249bd: add r9, r8
    r9 = v4029;

    // 0x141b249ca: imul r8, r15
    r8 = t51;

    // 0x141b249d2: add r13, r8
    r13 = v4057;

    // 0x141b249d5: mov rdi, rsi
    rdi = v3741;

    // 0x141b249d8: or rdi, r10
    rdi = v3617;

    // 0x141b249df: add r13, r9
    r13 = v4047;

    // 0x141b249ea: mov rdi, qword ptr [rbp - 0x40]
    rdi = v3290;

    // 0x141b249ee: sub rdi, rbx
    rdi = v4105;

    // 0x141b249f1: imul rdi, rcx
    rdi = v4107;

    // 0x141b249f5: add rdi, rbx
    rdi = v4115;

    // 0x141b24a00: mov rdi, qword ptr [rbp - 0x50]
    rdi = v3262;

    // 0x141b24a04: mov r8, qword ptr [rbp - 0x48]
    r8 = v3303;

    // 0x141b24a08: sub r8, rdi
    r8 = t52;

    // 0x141b24a0b: imul r8, rcx
    r8 = v4142;

    // 0x141b24a0f: add r8, rdi
    r8 = t53;

    // 0x141b24a1a: sub r14, rdx
    r14 = v3797;

    // 0x141b24a27: add rcx, r14
    rcx = t54;

    // 0x141b24a2a: add rdx, r11
    rdx = v3832;

    // 0x141b24a3e: add rdi, rcx
    rdi = v4201;

    // 0x141b24a6f: add rdx, r10
    rdx = v4244;

    // 0x141b24a76: add rcx, qword ptr [rbp - 0x58]
    rcx = v2948;

    // 0x141b24a7a: add rcx, rdx
    rcx = v4258;

    // 0x141b24a91: pop rbp
    rbp = v2057;

    // 0x1420e05ed: mov rbp, rsp
    rbp = v4305;

    // 0x1420e05f7: mov r14, qword ptr [r12 + 0xa8]
    r14 = v2315;

    // 0x1420e05ff: mov rsi, qword ptr [r12 + 0x158]
    rsi = v4119;

    // 0x1420e0607: mov r15, qword ptr [r12 + 0x198]
    r15 = v4213;

    // 0x1420e063f: mov rdx, rcx
    rdx = v4373;

    // 0x1420e0661: imul rcx, rdx
    rcx = v4419;

    // 0x1420e06bf: mov rdx, rsi
    rdx = v4329;

    // 0x1420e06c2: xor rdx, rax
    rdx = t55;

    // 0x1420e06c5: imul rdx, rax
    rdx = t56;

    // 0x1420e06c9: mov rcx, rdx
    rcx = v4548;

    // 0x1420e06cc: shr rcx, 0x3c
    rcx = t57;

    // 0x1420e06d0: mov rdi, rdx
    rdi = v4548;

    // 0x1420e06d3: shr rdi, 0x20
    rdi = t58;

    // 0x1420e06d7: shr rdi, cl
    rdi = t59;

    // 0x1420e06da: xor rdi, rdx
    rdi = t60;

    // 0x1420e06dd: mov r8, rdi
    r8 = v4577;

    // 0x1420e06ea: mov rdi, rsi
    rdi = v4329;

    // 0x1420e06ed: xor rdi, rdx
    rdi = t61;

    // 0x1420e06f0: imul rdi, rdx
    rdi = t62;

    // 0x1420e06f4: mov rcx, rdi
    rcx = v4597;

    // 0x1420e06f7: shr rcx, 0x3c
    rcx = t63;

    // 0x1420e06fb: mov r10, rdi
    r10 = v4597;

    // 0x1420e06fe: shr r10, 0x20
    r10 = t64;

    // 0x1420e0702: shr r10, cl
    r10 = t65;

    // 0x1420e0705: imul r8, rax
    r8 = t66;

    // 0x1420e0709: xor r10, rdi
    r10 = t67;

    // 0x1420e070c: imul r10, rdx
    r10 = t68;

    // 0x1420e0710: xor r10, r8
    r10 = t69;

    // 0x1420e0720: xor rax, r10
    rax = t70;

    // 0x1420e0727: setne r11b
    r11 = t71;

    // 0x1420e073c: mov rdx, rsi
    rdx = v4329;

    // 0x1420e073f: xor rdx, rax
    rdx = t72;

    // 0x1420e0742: imul rdx, rax
    rdx = t73;

    // 0x1420e0746: mov rcx, rdx
    rcx = v4699;

    // 0x1420e0749: shr rcx, 0x3c
    rcx = t74;

    // 0x1420e074d: mov r10, rdx
    r10 = v4699;

    // 0x1420e0750: shr r10, 0x20
    r10 = t75;

    // 0x1420e0754: shr r10, cl
    r10 = t76;

    // 0x1420e0757: xor r10, rdx
    r10 = t77;

    // 0x1420e075a: imul r10, rax
    r10 = t78;

    // 0x1420e075e: xor r10, r8
    r10 = t79;

    // 0x1420e0772: xor rax, r10
    rax = t80;

    // 0x1420e0779: setne r13b
    r13 = t81;

    // 0x1420e0787: mov rdx, rsi
    rdx = v4329;

    // 0x1420e078a: xor rdx, rax
    rdx = t82;

    // 0x1420e078d: imul rdx, rax
    rdx = t83;

    // 0x1420e0791: mov rcx, rdx
    rcx = v4797;

    // 0x1420e0794: shr rcx, 0x3c
    rcx = t84;

    // 0x1420e0798: mov r10, rdx
    r10 = v4797;

    // 0x1420e079b: shr r10, 0x20
    r10 = t85;

    // 0x1420e079f: shr r10, cl
    r10 = t86;

    // 0x1420e07a2: xor r10, rdx
    r10 = t87;

    // 0x1420e07a5: imul r10, rax
    r10 = t88;

    // 0x1420e07a9: xor r10, r8
    r10 = t89;

    // 0x1420e07bd: sete cl
    rcx = t90;

    // 0x1420e07c7: setne sil
    rsi = t91;

    // 0x1420e07cb: mov rdi, qword ptr [r12 + 8]
    rdi = v3928;

    // 0x1420e07e1: mov r12, rdi
    r12 = v4883;

    // 0x1420e07e4: xor r12, r10
    r12 = t92;

    // 0x1420e07e7: imul r12, r10
    r12 = t93;

    // 0x1420e07eb: mov rcx, r12
    rcx = v4907;

    // 0x1420e07ee: shr rcx, 0x3c
    rcx = t94;

    // 0x1420e07f2: mov rax, r12
    rax = v4907;

    // 0x1420e07f5: shr rax, 0x20
    rax = t95;

    // 0x1420e07f9: shr rax, cl
    rax = t96;

    // 0x1420e07fc: xor rax, r12
    rax = t97;

    // 0x1420e07ff: imul rax, r10
    rax = t98;

    // 0x1420e080d: mov r10, rdi
    r10 = v4883;

    // 0x1420e0810: xor r10, r12
    r10 = t99;

    // 0x1420e0813: imul r10, r12
    r10 = t100;

    // 0x1420e0817: mov rcx, r10
    rcx = v4958;

    // 0x1420e081a: shr rcx, 0x3c
    rcx = t101;

    // 0x1420e081e: mov r8, r10
    r8 = v4958;

    // 0x1420e0821: shr r8, 0x20
    r8 = t102;

    // 0x1420e0825: shr r8, cl
    r8 = t103;

    // 0x1420e0828: xor r8, r10
    r8 = t104;

    // 0x1420e082b: imul r8, r12
    r8 = t105;

    // 0x1420e082f: xor rax, r8
    rax = t106;

    // 0x1420e083c: xor r12, rax
    r12 = t107;

    // 0x1420e0849: mov rdx, rdi
    rdx = v4883;

    // 0x1420e0850: xor rdx, r10
    rdx = t108;

    // 0x1420e0853: imul rdx, r10
    rdx = t109;

    // 0x1420e0857: mov rcx, rdx
    rcx = v5036;

    // 0x1420e085a: shr rcx, 0x3c
    rcx = t110;

    // 0x1420e085e: mov rax, rdx
    rax = v5036;

    // 0x1420e0861: shr rax, 0x20
    rax = t111;

    // 0x1420e0865: shr rax, cl
    rax = t112;

    // 0x1420e0868: xor rax, rdx
    rax = t113;

    // 0x1420e086b: imul rax, r10
    rax = t114;

    // 0x1420e086f: xor rax, r8
    rax = t115;

    // 0x1420e0880: xor rdi, r9
    rdi = t116;

    // 0x1420e0883: imul rdi, r9
    rdi = t117;

    // 0x1420e0887: mov rcx, rdi
    rcx = v5103;

    // 0x1420e088a: shr rcx, 0x3c
    rcx = t118;

    // 0x1420e088e: mov r10, rdi
    r10 = v5103;

    // 0x1420e0891: shr r10, 0x20
    r10 = t119;

    // 0x1420e0895: shr r10, cl
    r10 = t120;

    // 0x1420e08a2: xor rcx, rax
    rcx = t121;

    // 0x1420e08a5: or rcx, r12
    rcx = t122;

    // 0x1420e08a8: xor r10, rdi
    r10 = t123;

    // 0x1420e08ab: imul r10, r9
    r10 = t124;

    // 0x1420e08af: xor r10, r8
    r10 = t125;

    // 0x1420e08bc: xor rdx, r10
    rdx = t126;

    // 0x1420e08bf: mov r8, qword ptr [rbp - 8]
    r8 = v4524;

    // 0x1420e08cb: or rdx, rcx
    rdx = t127;

    // 0x1420e08ce: sete dil
    rdi = t128;

    // 0x1420e08d2: or r11, qword ptr [rbp - 0x30]
    r11 = t129;

    // 0x1420e08d6: or r13, r11
    r13 = t130;

    // 0x1420e08d9: or rsi, r13
    rsi = t131;

    // 0x1420e08f0: or rdi, rcx
    rdi = v5241;

    // 0x1420e08fa: or rsi, rdi
    rsi = v5216;

    // 0x1420e0907: imul rax, rsi
    rax = t132;

    // 0x1420e0915: add rcx, rax
    rcx = t133;

    // 0x1420e0918: mov rax, qword ptr [rbp - 0xe8]
    rax = v2673;

    // 0x1420e091f: imul rcx, qword ptr [rax + 0x100]
    rcx = t134;

    // 0x1420e092e: mov rcx, qword ptr [rax]
    rcx = v3864;

    // 0x1420e0935: mov rcx, qword ptr [rax + 0x30]
    rcx = v3994;

    // 0x1420e094b: mov rcx, qword ptr [rax + 0x50]
    rcx = v2054;

    // 0x1420e0956: mov rcx, qword ptr [rax + 0x88]
    rcx = v2058;

    // 0x1420e0964: mov r13, qword ptr [rax + 0xc0]
    r13 = v2390;

    // 0x1420e096b: mov rcx, qword ptr [rax + 0xe8]
    rcx = v2051;

    // 0x1420e0979: mov rcx, qword ptr [rax + 0xf0]
    rcx = v2406;

    // 0x1420e0984: mov rcx, qword ptr [rax + 0xf8]
    rcx = v2053;

    // 0x1420e0992: mov rcx, qword ptr [rax + 0x120]
    rcx = v2057;

    // 0x1420e09a0: mov r9, qword ptr [rax + 0x150]
    r9 = v4086;

    // 0x1420e09ae: mov rax, qword ptr [rax + 0x170]
    rax = v4154;

    // 0x1420e09c6: mov rcx, qword ptr [rbp - 0x28]
    rcx = v4458;

    // 0x1420e09db: mov rbx, qword ptr [rbp - 0x58]
    rbx = v4390;

    // 0x1420e09df: mov rcx, rbx
    rcx = v5481;

    // 0x1420e09f2: mov r10, qword ptr [rbp - 0x18]
    r10 = v4373;

    // 0x1420e09f6: imul rdx, r10
    rdx = v5495;

    // 0x1420e0a0a: mov rax, qword ptr [rcx + rax]
    rax = v5459;

    // 0x1420e0a22: mov rcx, rbx
    rcx = v5481;

    // 0x1420e0a35: imul rdx, r10
    rdx = v5561;

    // 0x1420e0a49: mov rax, qword ptr [rcx + rax]
    rax = v5459;

    // 0x1420e0a61: mov rcx, rbx
    rcx = v5481;

    // 0x1420e0a74: imul rdx, r10
    rdx = v5625;

    // 0x1420e0a88: mov rax, qword ptr [rcx + rax]
    rax = v5459;

    // 0x1420e0aa0: mov rcx, rbx
    rcx = v5481;

    // 0x1420e0ab3: imul rdx, r10
    rdx = v5689;

    // 0x1420e0ac7: mov rax, qword ptr [rcx + rax]
    rax = v5459;

    // 0x1420e0adf: mov rcx, rbx
    rcx = v5481;

    // 0x1420e0af2: imul rdx, r10
    rdx = v5753;

    // 0x1420e0b06: mov rax, qword ptr [rcx + rax]
    rax = v5459;

    // 0x1420e0b1e: mov rcx, rbx
    rcx = v5481;

    // 0x1420e0b31: imul rdx, r10
    rdx = v5817;

    // 0x1420e0b45: mov rax, qword ptr [rcx + rax]
    rax = v5459;

    // 0x1420e0b5d: mov rax, rbx
    rax = v5481;

    // 0x1420e0b70: imul rdx, r10
    rdx = v5881;

    // 0x1420e0b8b: mov rdx, r11
    rdx = v5918;

    // 0x1420e0bbf: mov rcx, qword ptr [rdi + rcx]
    rcx = v5459;

    // 0x1420e0bd7: mov rdi, rcx
    rdi = v5991;

    // 0x1420e0be1: add rax, rsi
    rax = v6010;

    // 0x1420e0bee: imul rsi, r9
    rsi = t135;

    // 0x1420e0c11: mov rcx, r13
    rcx = v5377;

    // 0x1420e0c37: mov rdx, r10
    rdx = v5503;

    // 0x1420e0c3a: imul rsi, r10
    rsi = v6095;

    // 0x1420e0c3e: mov rcx, rbx
    rcx = v5481;

    // 0x1420e0c5e: add rax, r8
    rax = v6145;

    // 0x1420e0c83: mov rcx, rbx
    rcx = v5481;

    // 0x1420e0c9d: add rax, rsi
    rax = v6213;

    // 0x1420e0cc8: mov r9, r14
    r9 = v4327;

    // 0x1420e0ccb: mov r10, r14
    r10 = v4327;

    // 0x1420e0cf5: imul rcx, rdx
    rcx = v6303;

    // 0x1420e0d25: add rax, rcx
    rax = v6311;

    // 0x1420e0d45: mov r11, rsi
    r11 = v6369;

    // 0x1420e0d60: mov rdi, qword ptr [rbp - 8]
    rdi = v4524;

    // 0x1420e0d79: mov r14, r11
    r14 = v6393;

    // 0x1420e0d80: add rsi, r8
    rsi = v6435;

    // 0x1420e0dab: imul rcx, rdx
    rcx = v6505;

    // 0x1420e0dd3: add rax, rcx
    rax = v6513;

    // 0x1420e0e2d: add r11, r8
    r11 = v6435;

    // 0x1420e0e41: mov rdx, rbx
    rdx = v5481;

    // 0x1420e0e5c: add rax, rcx
    rax = v6733;

    // 0x1420e0ea8: mov r14, qword ptr [rbp - 0x18]
    r14 = v4373;

    // 0x1420e0eac: imul rcx, r14
    rcx = v6794;

    // 0x1420e0ec4: add rax, rcx
    rax = v6821;

    // 0x1420e0f14: add rdi, r8
    rdi = v6923;

    // 0x1420e0f25: mov r8, qword ptr [rbp - 0xd0]
    r8 = v5655;

    // 0x1420e0f2c: mov rsi, r8
    rsi = v6956;

    // 0x1420e0f36: mov rcx, rsi
    rcx = v6967;

    // 0x1420e0f3d: mov rax, rsi
    rax = v6967;

    // 0x1420e0f54: mov r9, r8
    r9 = v6956;

    // 0x1420e0f57: mov r10, r8
    r10 = v6956;

    // 0x1420e0f61: mov rcx, r9
    rcx = v7016;

    // 0x1420e0f68: mov r8, r9
    r8 = v7016;

    // 0x1420e0f8a: mov r9, r10
    r9 = v7007;

    // 0x1420e0f8d: mov r11, r10
    r11 = v7007;

    // 0x1420e0f97: mov rcx, r9
    rcx = v7080;

    // 0x1420e0f9e: mov r10, r9
    r10 = v7080;

    // 0x1420e0fd6: mov r9, r11
    r9 = v7071;

    // 0x1420e0fe0: mov rcx, r9
    rcx = v7157;

    // 0x1420e0fe7: mov r10, r9
    r10 = v7157;

    // 0x1420e101a: mov r8, r11
    r8 = v7071;

    // 0x1420e1024: mov rcx, r8
    rcx = v7240;

    // 0x1420e102b: mov r9, r8
    r9 = v7240;

    // 0x1420e105a: mov rdx, rax
    rdx = v7308;

    // 0x1420e1067: mov rax, qword ptr [rbp - 0xc8]
    rax = v5338;

    // 0x1420e106e: mov r9, rax
    r9 = v7316;

    // 0x1420e1078: mov rcx, r9
    rcx = v7327;

    // 0x1420e107f: mov r8, r9
    r8 = v7327;

    // 0x1420e1093: mov r10, rax
    r10 = v7316;

    // 0x1420e1096: mov r11, rax
    r11 = v7316;

    // 0x1420e10a0: mov rcx, r10
    rcx = v7369;

    // 0x1420e10a7: mov rax, r10
    rax = v7369;

    // 0x1420e10d9: mov r8, r11
    r8 = v7360;

    // 0x1420e10e3: mov rcx, r8
    rcx = v7447;

    // 0x1420e10ea: mov r9, r8
    r9 = v7447;

    // 0x1420e1115: mov r9, r11
    r9 = v7360;

    // 0x1420e111f: mov rcx, r9
    rcx = v7514;

    // 0x1420e1126: mov r10, r9
    r10 = v7514;

    // 0x1420e114d: mov r10, r14
    r10 = v6819;

    // 0x1420e1165: sub rdi, rdx
    rdi = v7599;

    // 0x1420e116f: imul rdi, rsi
    rdi = v7620;

    // 0x1420e117c: mov rbx, rsi
    rbx = v7646;

    // 0x1420e1189: mov r8, r11
    r8 = v7360;

    // 0x1420e1193: mov rcx, r8
    rcx = v7661;

    // 0x1420e119a: mov r9, r8
    r9 = v7661;

    // 0x1420e11b5: add rdi, rdx
    rdi = v7628;

    // 0x1420e11cc: add rax, rdi
    rax = v7726;

    // 0x1420e11f0: mov rcx, qword ptr [rbp - 0x80]
    rcx = v4766;

    // 0x1420e11f4: or rcx, qword ptr [rbp - 0x38]
    rcx = t136;

    // 0x1420e11f8: sete bl
    rbx = t137;

    // 0x1420e1208: mov rdi, qword ptr [rbp - 0x108]
    rdi = v4329;

    // 0x1420e120f: xor rdi, rsi
    rdi = t138;

    // 0x1420e1212: imul rdi, rsi
    rdi = t139;

    // 0x1420e1216: mov rcx, rdi
    rcx = v7829;

    // 0x1420e1219: shr rcx, 0x3c
    rcx = t140;

    // 0x1420e121d: mov rdx, rdi
    rdx = v7829;

    // 0x1420e1220: shr rdx, 0x20
    rdx = t141;

    // 0x1420e1224: shr rdx, cl
    rdx = t142;

    // 0x1420e122a: mov r10, qword ptr [rbp - 0xa0]
    r10 = v4868;

    // 0x1420e123b: xor rdx, rdi
    rdx = t143;

    // 0x1420e123e: imul rdx, rsi
    rdx = t144;

    // 0x1420e1242: xor rdx, qword ptr [rbp - 0x10]
    rdx = t145;

    // 0x1420e124a: mov rdi, rdx
    rdi = v7891;

    // 0x1420e124d: sub rdi, rax
    rdi = t146;

    // 0x1420e1250: sub rdi, r9
    rdi = v7911;

    // 0x1420e125d: mov r8, qword ptr [rbp - 0x40]
    r8 = v4883;

    // 0x1420e1261: xor r8, rsi
    r8 = t147;

    // 0x1420e1264: imul r8, rsi
    r8 = t148;

    // 0x1420e1268: mov rcx, r8
    rcx = v7938;

    // 0x1420e126b: shr rcx, 0x3c
    rcx = t149;

    // 0x1420e126f: mov r14, r8
    r14 = v7938;

    // 0x1420e1272: shr r14, 0x20
    r14 = t150;

    // 0x1420e1276: shr r14, cl
    r14 = t151;

    // 0x1420e1283: add rdx, rdi
    rdx = t152;

    // 0x1420e1286: xor r14, r8
    r14 = t153;

    // 0x1420e1289: imul r14, rsi
    r14 = t154;

    // 0x1420e128d: xor r14, qword ptr [rbp - 0x68]
    r14 = t155;

    // 0x1420e1299: add r10, rax
    r10 = v7756;

    // 0x1420e12a9: mov rsi, qword ptr [rbp - 0x60]
    rsi = v5312;

    // 0x1420e12f7: add rsi, r14
    rsi = t156;

    // 0x1420e12fe: sub r14, rax
    r14 = t157;

    // 0x1420e1301: sub r14, r9
    r14 = v8154;

    // 0x1420e1304: sub r14, rdx
    r14 = v8162;

    // 0x1420e130f: sub r14, rcx
    r14 = v8170;

    // 0x1420e131c: add rax, r14
    rax = t158;

    // 0x1420e131f: add r10, rcx
    r10 = v8021;

    // 0x1420e1337: add rcx, rax
    rcx = v8210;

    // 0x1420e139b: mov r10, qword ptr [rbp - 0x40]
    r10 = v4883;

    // 0x1420e139f: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v6167;

    // 0x1420e13a6: sub r10, rdx
    r10 = v8317;

    // 0x1420e13b1: mov rbx, qword ptr [rbp - 8]
    rbx = v7690;

    // 0x1420e13b5: or r14, rbx
    r14 = v8338;

    // 0x1420e13b8: mov r8, r10
    r8 = v8321;

    // 0x1420e13bf: sub rax, rdx
    rax = v8243;

    // 0x1420e13c2: sub rax, r8
    rax = v8353;

    // 0x1420e13d2: sub r10, r8
    r10 = v8321;

    // 0x1420e13d9: mov rsi, qword ptr [rbp - 0x140]
    rsi = v7783;

    // 0x1420e13e4: add rax, r9
    rax = v8391;

    // 0x1420e13ee: sub r10, r9
    r10 = v8379;

    // 0x1420e1406: mov rax, r11
    rax = v8252;

    // 0x1420e1413: mov r8, qword ptr [rbp - 0xb8]
    r8 = v5325;

    // 0x1420e141a: sub r8, rax
    r8 = t159;

    // 0x1420e1427: add r8, rdi
    r8 = t160;

    // 0x1420e1431: mov r11, r14
    r11 = v8340;

    // 0x1420e143b: sub rdx, r11
    rdx = v8508;

    // 0x1420e1441: mov rax, qword ptr [rbp - 0x90]
    rax = v5379;

    // 0x1420e144f: sub rax, r12
    rax = t161;

    // 0x1420e145c: add r15, rax
    r15 = t162;

    // 0x1420e145f: mov rax, r14
    rax = v8340;

    // 0x1420e146d: sub rcx, rax
    rcx = v8580;

    // 0x1420e147d: mov r13, rsi
    r13 = v8389;

    // 0x1420e1480: mov r9, rsi
    r9 = v8389;

    // 0x1420e1483: mov rcx, qword ptr [rbp - 0x50]
    rcx = v7581;

    // 0x1420e1487: or r13, rcx
    r13 = v8610;

    // 0x1420e148a: mov rax, rbx
    rax = v8338;

    // 0x1420e148d: or r13, rbx
    r13 = v8612;

    // 0x1420e1490: or rax, rcx
    rax = v8610;

    // 0x1420e1493: mov rbx, rax
    rbx = v8628;

    // 0x1420e1496: mov rcx, qword ptr [rbp - 0x30]
    rcx = v5392;

    // 0x1420e149a: mov rsi, qword ptr [rbp - 0x78]
    rsi = v6393;

    // 0x1420e14ae: mov r10, rcx
    r10 = v8651;

    // 0x1420e14b5: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v5444;

    // 0x1420e14bc: sub rcx, rsi
    rcx = t163;

    // 0x1420e14bf: add rcx, rdi
    rcx = t164;

    // 0x1420e14c9: mov rax, qword ptr [rbp - 0x88]
    rax = v6317;

    // 0x1420e14da: mov rdi, r14
    rdi = v8340;

    // 0x1420e14e1: sub rax, r14
    rax = v8711;

    // 0x1420e14f5: mov rax, qword ptr [rbp - 0x10]
    rax = t165;

    // 0x1420e14f9: sub rax, qword ptr [rbp - 0xb0]
    rax = v8754;

    // 0x1420e150a: add rcx, rax
    rcx = t166;

    // 0x1420e1511: mov rax, qword ptr [rbp - 0x28]
    rax = v6028;

    // 0x1420e1515: sub rax, qword ptr [rbp - 0xf0]
    rax = t167;

    // 0x1420e151c: imul rax, rbx
    rax = v8787;

    // 0x1420e152e: imul rax, rbx
    rax = v8810;

    // 0x1420e1540: imul rbx, rax
    rbx = v8827;

    // 0x1420e1548: mov rcx, r9
    rcx = v8608;

    // 0x1420e154f: mov r12, qword ptr [rbp - 0xe0]
    r12 = v5254;

    // 0x1420e1556: mov rbx, r12
    rbx = v8850;

    // 0x1420e1559: or rbx, r13
    rbx = v8621;

    // 0x1420e155c: mov r9, qword ptr [rbp - 0xa0]
    r9 = v7862;

    // 0x1420e1563: or rbx, r9
    rbx = v8854;

    // 0x1420e1572: mov rax, qword ptr [rbp - 0xa8]
    rax = v6658;

    // 0x1420e1579: sub rax, rdi
    rax = v8889;

    // 0x1420e1587: mov r10, rcx
    r10 = v8844;

    // 0x1420e1594: mov rsi, qword ptr [rbp - 0x98]
    rsi = v5418;

    // 0x1420e159b: imul r8, rsi
    r8 = t168;

    // 0x1420e159f: mov rax, qword ptr [rbp - 0xd8]
    rax = v5591;

    // 0x1420e15a6: sub rsi, rax
    rsi = t169;

    // 0x1420e15a9: imul r13, rsi
    r13 = v8926;

    // 0x1420e15ad: sub r8, rax
    r8 = t170;

    // 0x1420e15b0: sub r8, r13
    r8 = t171;

    // 0x1420e15b7: mov rax, qword ptr [rbp - 0x18]
    rax = v8735;

    // 0x1420e15cd: mov rcx, qword ptr [rbp - 8]
    rcx = v8829;

    // 0x1420e15df: or r10, r9
    r10 = v8861;

    // 0x1420e15e9: mov r10, qword ptr [rbp - 0x20]
    r10 = v8766;

    // 0x1420e15f5: sub rcx, rax
    rcx = v8977;

    // 0x1420e1614: or r9, r12
    r9 = v8850;

    // 0x1420e1617: mov rax, qword ptr [rbp - 0x40]
    rax = v8414;

    // 0x1420e161f: add rax, qword ptr [rbp - 0x118]
    rax = v8395;

    // 0x1420e1626: mov rcx, rax
    rcx = v9094;

    // 0x1420e1629: mov r12, qword ptr [rbp - 0xe8]
    r12 = v2673;

    // 0x1420e1630: mov rax, qword ptr [rbp - 0x38]
    rax = v8222;

    // 0x1420e163d: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v8483;

    // 0x1420e1644: sub rcx, r11
    rcx = v9130;

    // 0x1420e1647: add r11, qword ptr [rbp - 0x110]
    r11 = v8452;

    // 0x1420e164e: sub rcx, rdx
    rcx = v9132;

    // 0x1420e1651: add r11, rdx
    r11 = v9140;

    // 0x1420e1665: add rax, rcx
    rax = v9166;

    // 0x1420e166d: mov rax, qword ptr [rbp - 0xc8]
    rax = v5338;

    // 0x1420e1674: mov rdx, qword ptr [rbp - 0x168]
    rdx = v5783;

    // 0x1420e167e: imul rax, rbx
    rax = v9201;

    // 0x1420e168a: mov rax, qword ptr [rbp - 0x180]
    rax = v5351;

    // 0x1420e1691: mov rdx, qword ptr [rbp - 0x158]
    rdx = v5969;

    // 0x1420e1698: sub rax, rdx
    rax = t172;

    // 0x1420e169b: imul rax, rbx
    rax = v9236;

    // 0x1420e169f: add rax, rdx
    rax = t173;

    // 0x1420e16a7: mov rax, qword ptr [rbp - 0x188]
    rax = v5364;

    // 0x1420e16ae: mov rdx, qword ptr [rbp - 0x178]
    rdx = v5719;

    // 0x1420e16b5: sub rax, rdx
    rax = t174;

    // 0x1420e16b8: imul rax, rbx
    rax = v9271;

    // 0x1420e16bc: add rax, rdx
    rax = t175;

    // 0x1420e16c7: mov rax, qword ptr [rbp - 0x70]
    rax = v8565;

    // 0x1420e16cb: sub r15, rax
    r15 = v8555;

    // 0x1420e16ce: add rax, qword ptr [rbp - 0x120]
    rax = v8270;

    // 0x1420e16d5: mov rcx, qword ptr [rbp - 0x78]
    rcx = v8870;

    // 0x1420e16d9: sub r15, rcx
    r15 = v9304;

    // 0x1420e16dc: add rax, rcx
    rax = v9312;

    // 0x1420e16df: mov rcx, rax
    rcx = v9330;

    // 0x1420e16f3: add rax, r15
    rax = v9342;

    // 0x1420e16fe: mov rax, qword ptr [rbp - 0x30]
    rax = v8651;

    // 0x1420e1702: sub rax, rdi
    rax = v9373;

    // 0x1420e1705: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v8899;

    // 0x1420e170c: sub rax, rcx
    rax = v9375;

    // 0x1420e170f: mov r10, qword ptr [rbp - 0x150]
    r10 = v6435;

    // 0x1420e1716: add rdi, r10
    rdi = v9393;

    // 0x1420e1719: add rdi, rcx
    rdi = v9383;

    // 0x1420e1720: add rdi, rax
    rdi = v9411;

    // 0x1420e172b: mov rdi, qword ptr [rbp - 0x190]
    rdi = v5405;

    // 0x1420e1732: mov rdx, qword ptr [rbp - 0x170]
    rdx = v5847;

    // 0x1420e1739: sub rdi, rdx
    rdi = t176;

    // 0x1420e173c: imul rdi, rbx
    rdi = v9438;

    // 0x1420e1740: add rdi, rdx
    rdi = t177;

    // 0x1420e174b: mov rdi, qword ptr [rbp - 0x198]
    rdi = v5297;

    // 0x1420e175a: mov rax, qword ptr [rbp - 0xd8]
    rax = v5591;

    // 0x1420e1761: add rax, r13
    rax = t178;

    // 0x1420e1764: sub rsi, r13
    rsi = t179;

    // 0x1420e1767: add rax, r8
    rax = v9484;

    // 0x1420e176a: sub rsi, r8
    rsi = v9492;

    // 0x1420e176d: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v5254;

    // 0x1420e1778: add rsi, rax
    rsi = v9500;

    // 0x1420e1783: mov rcx, qword ptr [rbp - 0x160]
    rcx = v5431;

    // 0x1420e178a: mov rax, qword ptr [rbp - 0xf0]
    rax = v5527;

    // 0x1420e1791: sub rcx, rax
    rcx = t180;

    // 0x1420e1794: mov rsi, qword ptr [rbp - 0x28]
    rsi = v8795;

    // 0x1420e1798: add rax, rsi
    rax = t181;

    // 0x1420e179b: sub rcx, rsi
    rcx = t182;

    // 0x1420e179e: mov rsi, qword ptr [rbp - 0x88]
    rsi = v9002;

    // 0x1420e17a5: or rsi, rdx
    rsi = v9516;

    // 0x1420e17ac: add rcx, rax
    rcx = v9555;

    // 0x1420e17b7: mov rax, qword ptr [rbp - 0x108]
    rax = v4329;

    // 0x1420e17be: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v5655;

    // 0x1420e17c5: sub rax, rcx
    rax = t183;

    // 0x1420e17c8: imul rax, rbx
    rax = v9607;

    // 0x1420e17cc: add rax, rcx
    rax = t184;

    // 0x1420e17d7: mov rax, qword ptr [rbp - 0xc0]
    rax = v8682;

    // 0x1420e17de: sub rax, r14
    rax = v9638;

    // 0x1420e17e1: mov rcx, qword ptr [rbp - 0x18]
    rcx = v8960;

    // 0x1420e17e5: sub rax, rcx
    rax = v9640;

    // 0x1420e17ec: add r14, r10
    r14 = v9393;

    // 0x1420e17ef: add r14, rcx
    r14 = v9648;

    // 0x1420e17f2: add r14, rax
    r14 = v9658;

    // 0x1420e17fd: mov rcx, qword ptr [rbp - 0x128]
    rcx = v8288;

    // 0x1420e1804: mov rax, qword ptr [rbp - 0xb0]
    rax = v6167;

    // 0x1420e180b: sub rcx, rax
    rcx = v9697;

    // 0x1420e180e: mov rsi, qword ptr [rbp - 0x20]
    rsi = v9022;

    // 0x1420e1812: add rax, rsi
    rax = v9709;

    // 0x1420e1815: sub rcx, rsi
    rcx = v9701;

    // 0x1420e1818: mov rsi, rcx
    rsi = v9719;

    // 0x1420e182c: add rcx, rax
    rcx = v9711;

    // 0x1420e1837: mov rcx, qword ptr [rbp - 0x138]
    rcx = v8116;

    // 0x1420e1846: mov rsi, qword ptr [rbp - 0x60]
    rsi = v8135;

    // 0x1420e184a: sub rsi, rcx
    rsi = v9768;

    // 0x1420e1857: add rax, rsi
    rax = t185;

    // 0x1420e1862: add rcx, qword ptr [rbp - 0x68]
    rcx = v8048;

    // 0x1420e1866: mov rsi, rcx
    rsi = v9792;

    // 0x1420e1876: add rcx, rax
    rcx = v9804;

    // 0x1420e1881: mov rax, qword ptr [rbp - 0x80]
    rax = v8087;

    // 0x1420e1885: add rax, qword ptr [rbp - 0x58]
    rax = v9831;

    // 0x1420e1891: mov rsi, qword ptr [rbp - 0x90]
    rsi = v9066;

    // 0x1420e1898: mov rcx, qword ptr [rbp - 8]
    rcx = v9037;

    // 0x1420e189c: sub rcx, rsi
    rcx = v9854;

    // 0x1420e18b0: mov rcx, qword ptr [rbp - 0x10]
    rcx = v8812;

    // 0x1420e18bb: add rcx, qword ptr [rbp - 0x98]
    rcx = v9880;

    // 0x1420e18c2: add rcx, rsi
    rcx = v9888;

    // 0x1420e18c5: add rcx, rax
    rcx = v9896;

    // 0x1420e18e0: pop rbp
    rbp = v4300;

    // 0x140417956: mov rsp, r12
    rsp = v9104;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v9102;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v9178;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v9213;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v9248;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v9283;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v9354;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v9415;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v9450;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v9469;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v9522;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v9584;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v9619;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v9678;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1401c07e9: mov rdi, r9
    rdi = v9986;

    // 0x1401c07ec: mov rsi, r8
    rsi = v9962;

    // 0x1401c07f4: mov r15, rcx
    r15 = v9956;

    // 0x1401c07fe: mov rbx, qword ptr [rsp + 0x158]
    rbx = v6240;

    // 0x1401c0824: mov r8, rbx
    r8 = v10157;

    // 0x1401c082b: mov r13, r8
    r13 = v10167;

    // 0x1401c0832: mov rcx, r8
    rcx = v10167;

    // 0x1401c0843: xor r13, rbx
    r13 = 0x8681c1b2370bded3;

    // 0x1401c0861: imul r14, rax
    r14 = 0x0;

    // 0x1401c08b8: xor rbp, rax
    rbp = 0x6e0ef6515c7010d0;

    // 0x1401c08bb: mov r9, rcx
    r9 = v10249;

    // 0x1401c08c5: imul r12, r13
    r12 = 0xc7ac1462e6ef78ba;

    // 0x1401c08d3: mov r8, rbp
    r8 = v10284;

    // 0x14014ff78: mov rsi, r8
    rsi = v10321;

    // 0x14014ff7b: mov rax, rcx
    rax = v10300;

    // 0x14014ff88: mov r10, rsi
    r10 = v10391;

    // 0x14014ff8f: mov rbx, r10
    rbx = v10399;

    // 0x14014ff96: mov rcx, r10
    rcx = v10399;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v10267;

    // 0x14014ffaa: xor rbx, rsi
    rbx = 0x16e1723a0c476b42;

    // 0x14014ffb1: or rax, r9
    rax = v10293;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x140150006: mov rdx, rax
    rdx = v10455;

    // 0x140097d90: push rbx
    rsp = 0x7fff001fee70;

    // 0x140097d91: mov r9, rdx
    r9 = v10518;

    // 0x140097d94: mov rax, rcx
    rax = v10495;

    // 0x140097da1: mov r10, rcx
    r10 = v10495;

    // 0x140097da8: mov rsi, r10
    rsi = v10576;

    // 0x140097daf: mov rcx, r10
    rcx = v10576;

    // 0x140097db6: shr rsi, cl
    rsi = v10582;

    // 0x140097ddb: xor rcx, rax
    rcx = 0x1;

    // 0x140097df6: xor r11, rax
    r11 = 0x3;

    // 0x140097e11: xor rsi, rax
    rsi = 0x2;

    // 0x140097e14: mov r10, rcx
    r10 = v10631;

    // 0x140097e1c: mov rax, r10
    rax = v10668;

    // 0x140097e22: div r8
    rax = 0xffffffffffffffff;
    rdx = 0x0;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t186;
    *(uint8_t*)0x7fff001fee4e = t187;
    *(uint8_t*)0x7fff001fee4d = t188;
    *(uint8_t*)0x7fff001fee4c = t189;
    *(uint8_t*)0x7fff001fee4b = t190;
    *(uint8_t*)0x7fff001fee4a = t191;
    *(uint8_t*)0x7fff001fee49 = t192;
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
    *(uint8_t*)0x7fff001fee77 = t193;
    *(uint8_t*)0x7fff001fee76 = t194;
    *(uint8_t*)0x7fff001fee75 = t195;
    *(uint8_t*)0x7fff001fee74 = t196;
    *(uint8_t*)0x7fff001fee73 = t197;
    *(uint8_t*)0x7fff001fee72 = t198;
    *(uint8_t*)0x7fff001fee71 = t199;
    *(uint64_t*)0x7fff001fee70 = v2050;

    // 0x14038d078: movups xmmword ptr [rsp + 0x40], xmm9
    *(uint128_t*)0x7fff001fee78 = 0x0;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t200;
    *(uint8_t*)0x7fff001fee96 = t201;
    *(uint8_t*)0x7fff001fee95 = t202;
    *(uint8_t*)0x7fff001fee94 = t203;
    *(uint8_t*)0x7fff001fee93 = t204;
    *(uint8_t*)0x7fff001fee92 = t205;
    *(uint8_t*)0x7fff001fee91 = t206;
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
    *(uint128_t*)0x7fff001feeb8 = 0x0;

    // 0x14038d09b: mov qword ptr [rsp + 0x90], rsi
    *(uint8_t*)0x7fff001feecf = t207;
    *(uint8_t*)0x7fff001feece = t208;
    *(uint8_t*)0x7fff001feecd = t209;
    *(uint8_t*)0x7fff001feecc = t210;
    *(uint8_t*)0x7fff001feecb = t211;
    *(uint8_t*)0x7fff001feeca = t212;
    *(uint8_t*)0x7fff001feec9 = t213;
    *(uint64_t*)0x7fff001feec8 = v2058;

    // 0x14038d0a6: mov qword ptr [rsp + 0xa0], rax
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
    *(uint8_t*)0x7fff001fee27 = t214;
    *(uint8_t*)0x7fff001fee26 = t215;
    *(uint8_t*)0x7fff001fee25 = t216;
    *(uint8_t*)0x7fff001fee24 = t217;
    *(uint8_t*)0x7fff001fee23 = t218;
    *(uint8_t*)0x7fff001fee22 = t219;
    *(uint8_t*)0x7fff001fee21 = t220;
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
    *(uint8_t*)0x7fff001fef2f = t221;
    *(uint8_t*)0x7fff001fef2e = t222;
    *(uint8_t*)0x7fff001fef2d = t223;
    *(uint8_t*)0x7fff001fef2c = t224;
    *(uint8_t*)0x7fff001fef2b = t225;
    *(uint8_t*)0x7fff001fef2a = t226;
    *(uint8_t*)0x7fff001fef29 = t227;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t228;
    *(uint8_t*)0x7fff001fef3e = t229;
    *(uint8_t*)0x7fff001fef3d = t230;
    *(uint8_t*)0x7fff001fef3c = t231;
    *(uint8_t*)0x7fff001fef3b = t232;
    *(uint8_t*)0x7fff001fef3a = t233;
    *(uint8_t*)0x7fff001fef39 = t234;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t235;
    *(uint8_t*)0x7fff001fef46 = t236;
    *(uint8_t*)0x7fff001fef45 = t237;
    *(uint8_t*)0x7fff001fef44 = t238;
    *(uint8_t*)0x7fff001fef43 = t239;
    *(uint8_t*)0x7fff001fef42 = t240;
    *(uint8_t*)0x7fff001fef41 = t241;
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
    *(uint8_t*)0x7fff001fef67 = t242;
    *(uint8_t*)0x7fff001fef66 = t243;
    *(uint8_t*)0x7fff001fef65 = t244;
    *(uint8_t*)0x7fff001fef64 = t245;
    *(uint8_t*)0x7fff001fef63 = t246;
    *(uint8_t*)0x7fff001fef62 = t247;
    *(uint8_t*)0x7fff001fef61 = t248;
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
    *(uint8_t*)0x7fff001fef97 = t249;
    *(uint8_t*)0x7fff001fef96 = t250;
    *(uint8_t*)0x7fff001fef95 = t251;
    *(uint8_t*)0x7fff001fef94 = t252;
    *(uint8_t*)0x7fff001fef93 = t253;
    *(uint8_t*)0x7fff001fef92 = t254;
    *(uint8_t*)0x7fff001fef91 = t255;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t256;
    *(uint8_t*)0x7fff001fef9e = t257;
    *(uint8_t*)0x7fff001fef9d = t258;
    *(uint8_t*)0x7fff001fef9c = t259;
    *(uint8_t*)0x7fff001fef9b = t260;
    *(uint8_t*)0x7fff001fef9a = t261;
    *(uint8_t*)0x7fff001fef99 = t262;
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
    *(uint8_t*)0x7fff001fefb7 = t263;
    *(uint8_t*)0x7fff001fefb6 = t264;
    *(uint8_t*)0x7fff001fefb5 = t265;
    *(uint8_t*)0x7fff001fefb4 = t266;
    *(uint8_t*)0x7fff001fefb3 = t267;
    *(uint8_t*)0x7fff001fefb2 = t268;
    *(uint8_t*)0x7fff001fefb1 = t269;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14038d15a: movups xmmword ptr [rsp + 0x180], xmm1
    *(uint128_t*)0x7fff001fefb8 = 0x0;

    // 0x14038d162: movups xmmword ptr [rsp + 0x190], xmm13
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x140422dfd: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x140022642: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x140022653: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141b24568: push rbp
    *(uint8_t*)0x7fff001fee37 = t242;
    *(uint8_t*)0x7fff001fee36 = t243;
    *(uint8_t*)0x7fff001fee35 = t244;
    *(uint8_t*)0x7fff001fee34 = t245;
    *(uint8_t*)0x7fff001fee33 = t246;
    *(uint8_t*)0x7fff001fee32 = t247;
    *(uint8_t*)0x7fff001fee31 = t248;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141b24592: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0xb2e6ba1f2e3736fd;

    // 0x141b245a6: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0xb2e6ba1f2e3736fe;

    // 0x141b245ba: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v2796;

    // 0x141b24629: mov qword ptr [rbp - 0x58], rsi
    *(uint64_t*)0x7fff001fedd8 = v2948;

    // 0x141b246f9: mov qword ptr [rbp - 0x38], r15
    *(uint64_t*)0x7fff001fedf8 = v3192;

    // 0x141b24713: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v3234;

    // 0x141b2471c: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t270;
    *(uint8_t*)0x7fff001fee0e = t271;
    *(uint8_t*)0x7fff001fee0d = t272;
    *(uint8_t*)0x7fff001fee0c = t273;
    *(uint8_t*)0x7fff001fee0b = t274;
    *(uint8_t*)0x7fff001fee0a = t275;
    *(uint8_t*)0x7fff001fee09 = t276;
    *(uint64_t*)0x7fff001fee08 = v3247;

    // 0x141b2472d: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = t277;
    *(uint8_t*)0x7fff001fede6 = t278;
    *(uint8_t*)0x7fff001fede5 = t279;
    *(uint8_t*)0x7fff001fede4 = t280;
    *(uint8_t*)0x7fff001fede3 = t281;
    *(uint8_t*)0x7fff001fede2 = t282;
    *(uint8_t*)0x7fff001fede1 = t283;
    *(uint64_t*)0x7fff001fede0 = v3262;

    // 0x141b24741: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t284;
    *(uint8_t*)0x7fff001fee06 = t285;
    *(uint8_t*)0x7fff001fee05 = t286;
    *(uint8_t*)0x7fff001fee04 = t287;
    *(uint8_t*)0x7fff001fee03 = t288;
    *(uint8_t*)0x7fff001fee02 = t289;
    *(uint8_t*)0x7fff001fee01 = t290;
    *(uint64_t*)0x7fff001fee00 = v3277;

    // 0x141b2474d: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = t291;
    *(uint8_t*)0x7fff001fedf6 = t292;
    *(uint8_t*)0x7fff001fedf5 = t293;
    *(uint8_t*)0x7fff001fedf4 = t294;
    *(uint8_t*)0x7fff001fedf3 = t295;
    *(uint8_t*)0x7fff001fedf2 = t296;
    *(uint8_t*)0x7fff001fedf1 = t297;
    *(uint64_t*)0x7fff001fedf0 = v3290;

    // 0x141b24759: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t298;
    *(uint8_t*)0x7fff001fedee = t299;
    *(uint8_t*)0x7fff001feded = t300;
    *(uint8_t*)0x7fff001fedec = t301;
    *(uint8_t*)0x7fff001fedeb = t302;
    *(uint8_t*)0x7fff001fedea = t303;
    *(uint8_t*)0x7fff001fede9 = t304;
    *(uint64_t*)0x7fff001fede8 = v3303;

    // 0x141b24765: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v3318;

    // 0x141b2478e: mov qword ptr [r13 + rdx], r10
    *(uint64_t*)0x7fff001fedd0 = v2978;

    // 0x141b247aa: cmp r11, rax
    *(bytes<0>*)<sym> = 0xfe10f3fbe42d31ec;

    // 0x141b248be: cmp r11, rcx
    *(bytes<0>*)<sym> = t305;

    // 0x141b24936: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v3864;

    // 0x141b24955: mov qword ptr [r12 + 8], rdi
    *(uint8_t*)0x7fff001fee4f = t306;
    *(uint8_t*)0x7fff001fee4e = t307;
    *(uint8_t*)0x7fff001fee4d = t308;
    *(uint8_t*)0x7fff001fee4c = t309;
    *(uint8_t*)0x7fff001fee4b = t310;
    *(uint8_t*)0x7fff001fee4a = t311;
    *(uint8_t*)0x7fff001fee49 = t312;
    *(uint64_t*)0x7fff001fee48 = v3928;

    // 0x141b2497e: mov qword ptr [r12 + 0x30], r15
    *(uint8_t*)0x7fff001fee77 = t313;
    *(uint8_t*)0x7fff001fee76 = t314;
    *(uint8_t*)0x7fff001fee75 = t315;
    *(uint8_t*)0x7fff001fee74 = t316;
    *(uint8_t*)0x7fff001fee73 = t317;
    *(uint8_t*)0x7fff001fee72 = t318;
    *(uint8_t*)0x7fff001fee71 = t319;
    *(uint64_t*)0x7fff001fee70 = v3994;

    // 0x141b249e2: mov qword ptr [r12 + 0x150], r13
    *(uint8_t*)0x7fff001fef97 = t320;
    *(uint8_t*)0x7fff001fef96 = t321;
    *(uint8_t*)0x7fff001fef95 = t322;
    *(uint8_t*)0x7fff001fef94 = t323;
    *(uint8_t*)0x7fff001fef93 = t324;
    *(uint8_t*)0x7fff001fef92 = t325;
    *(uint8_t*)0x7fff001fef91 = t326;
    *(uint64_t*)0x7fff001fef90 = v4086;

    // 0x141b249f8: mov qword ptr [r12 + 0x158], rdi
    *(uint8_t*)0x7fff001fef9f = t327;
    *(uint8_t*)0x7fff001fef9e = t328;
    *(uint8_t*)0x7fff001fef9d = t329;
    *(uint8_t*)0x7fff001fef9c = t330;
    *(uint8_t*)0x7fff001fef9b = t331;
    *(uint8_t*)0x7fff001fef9a = t332;
    *(uint8_t*)0x7fff001fef99 = t333;
    *(uint64_t*)0x7fff001fef98 = v4119;

    // 0x141b24a12: mov qword ptr [r12 + 0x170], r8
    *(uint8_t*)0x7fff001fefb7 = t334;
    *(uint8_t*)0x7fff001fefb6 = t335;
    *(uint8_t*)0x7fff001fefb5 = t336;
    *(uint8_t*)0x7fff001fefb4 = t337;
    *(uint8_t*)0x7fff001fefb3 = t338;
    *(uint8_t*)0x7fff001fefb2 = t339;
    *(uint8_t*)0x7fff001fefb1 = t340;
    *(uint64_t*)0x7fff001fefb0 = v4154;

    // 0x141b24a41: mov qword ptr [r12 + 0x198], rdi
    *(uint64_t*)0x7fff001fefd8 = v4213;

    // 0x1420e05ec: push rbp
    *(uint8_t*)0x7fff001fee37 = t341;
    *(uint8_t*)0x7fff001fee36 = t342;
    *(uint8_t*)0x7fff001fee35 = t343;
    *(uint8_t*)0x7fff001fee34 = t344;
    *(uint8_t*)0x7fff001fee33 = t345;
    *(uint8_t*)0x7fff001fee32 = t346;
    *(uint8_t*)0x7fff001fee31 = t347;
    *(uint64_t*)0x7fff001fee30 = v4300;

    // 0x1420e0626: cmp r15, rax
    *(bytes<0>*)<sym> = 0x1d04b022066913bb;

    // 0x1420e0639: cmp r15, rax
    *(bytes<0>*)<sym> = 0x1d04b022066913bc;

    // 0x1420e0642: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v4373;

    // 0x1420e064d: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v4390;

    // 0x1420e0685: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v4458;

    // 0x1420e0695: cmp r15, rax
    *(bytes<0>*)<sym> = 0xf5df649dc5ee6ae9;

    // 0x1420e069b: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v4494;

    // 0x1420e06ab: cmp r15, rax
    *(bytes<0>*)<sym> = 0xd33817f90f449f86;

    // 0x1420e06b1: mov qword ptr [rbp - 8], rcx
    *(uint64_t*)0x7fff001fee28 = v4524;

    // 0x1420e0723: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t348;
    *(uint8_t*)0x7fff001fedfe = t349;
    *(uint8_t*)0x7fff001fedfd = t350;
    *(uint8_t*)0x7fff001fedfc = t351;
    *(uint8_t*)0x7fff001fedfb = t352;
    *(uint8_t*)0x7fff001fedfa = t353;
    *(uint8_t*)0x7fff001fedf9 = t354;
    *(uint64_t*)0x7fff001fedf8 = v4657;

    // 0x1420e0735: mov qword ptr [rbp - 0x108], rsi
    *(uint8_t*)0x7fff001fed2f = t355;
    *(uint8_t*)0x7fff001fed2e = t356;
    *(uint8_t*)0x7fff001fed2d = t357;
    *(uint8_t*)0x7fff001fed2c = t358;
    *(uint8_t*)0x7fff001fed2b = t359;
    *(uint8_t*)0x7fff001fed2a = t360;
    *(uint8_t*)0x7fff001fed29 = t361;
    *(uint64_t*)0x7fff001fed28 = v4329;

    // 0x1420e0761: mov qword ptr [rbp - 0x10], r8
    *(uint8_t*)0x7fff001fee27 = t362;
    *(uint8_t*)0x7fff001fee26 = t363;
    *(uint8_t*)0x7fff001fee25 = t364;
    *(uint8_t*)0x7fff001fee24 = t365;
    *(uint8_t*)0x7fff001fee23 = t366;
    *(uint8_t*)0x7fff001fee22 = t367;
    *(uint8_t*)0x7fff001fee21 = t368;
    *(uint64_t*)0x7fff001fee20 = v4626;

    // 0x1420e0775: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t369;
    *(uint8_t*)0x7fff001fedb6 = t370;
    *(uint8_t*)0x7fff001fedb5 = t371;
    *(uint8_t*)0x7fff001fedb4 = t372;
    *(uint8_t*)0x7fff001fedb3 = t373;
    *(uint8_t*)0x7fff001fedb2 = t374;
    *(uint8_t*)0x7fff001fedb1 = t375;
    *(uint64_t*)0x7fff001fedb0 = v4766;

    // 0x1420e07ba: cmp r10, rax
    *(bytes<0>*)<sym> = t376;

    // 0x1420e07c0: mov qword ptr [rbp - 0xa0], rcx
    *(uint64_t*)0x7fff001fed90 = v4868;

    // 0x1420e07da: mov qword ptr [rbp - 0xe8], r12
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x7f;
    *(uint8_t*)0x7fff001fed4c = 0xff;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x1f;
    *(uint8_t*)0x7fff001fed49 = 0xee;
    *(uint64_t*)0x7fff001fed48 = v2673;

    // 0x1420e084c: mov qword ptr [rbp - 0x40], rdi
    *(uint8_t*)0x7fff001fedf7 = t377;
    *(uint8_t*)0x7fff001fedf6 = t378;
    *(uint8_t*)0x7fff001fedf5 = t379;
    *(uint8_t*)0x7fff001fedf4 = t380;
    *(uint8_t*)0x7fff001fedf3 = t381;
    *(uint8_t*)0x7fff001fedf2 = t382;
    *(uint8_t*)0x7fff001fedf1 = t383;
    *(uint64_t*)0x7fff001fedf0 = v4883;

    // 0x1420e0872: mov qword ptr [rbp - 0x68], r8
    *(uint8_t*)0x7fff001fedcf = t384;
    *(uint8_t*)0x7fff001fedce = t385;
    *(uint8_t*)0x7fff001fedcd = t386;
    *(uint8_t*)0x7fff001fedcc = t387;
    *(uint8_t*)0x7fff001fedcb = t388;
    *(uint8_t*)0x7fff001fedca = t389;
    *(uint8_t*)0x7fff001fedc9 = t390;
    *(uint64_t*)0x7fff001fedc8 = v4994;

    // 0x1420e08df: mov qword ptr [rbp - 0x100], rdi
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v5223;

    // 0x1420e08e9: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v5241;

    // 0x1420e08f3: mov qword ptr [rbp - 0xe0], rdi
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v5254;

    // 0x1420e0927: mov qword ptr [rbp - 0x198], rcx
    *(uint8_t*)0x7fff001fec9f = t391;
    *(uint8_t*)0x7fff001fec9e = t392;
    *(uint8_t*)0x7fff001fec9d = t393;
    *(uint8_t*)0x7fff001fec9c = t394;
    *(uint8_t*)0x7fff001fec9b = t395;
    *(uint8_t*)0x7fff001fec9a = t396;
    *(uint8_t*)0x7fff001fec99 = t397;
    *(uint64_t*)0x7fff001fec98 = v5297;

    // 0x1420e0931: mov qword ptr [rbp - 0x60], rcx
    *(uint64_t*)0x7fff001fedd0 = v5312;

    // 0x1420e0939: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = t398;
    *(uint8_t*)0x7fff001fed7e = t399;
    *(uint8_t*)0x7fff001fed7d = t400;
    *(uint8_t*)0x7fff001fed7c = t401;
    *(uint8_t*)0x7fff001fed7b = t402;
    *(uint8_t*)0x7fff001fed7a = t403;
    *(uint8_t*)0x7fff001fed79 = t404;
    *(uint64_t*)0x7fff001fed78 = v5325;

    // 0x1420e0944: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x60;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x4;
    *(uint64_t*)0x7fff001fed68 = v5338;

    // 0x1420e094f: mov qword ptr [rbp - 0x180], rcx
    *(uint8_t*)0x7fff001fecb7 = t405;
    *(uint8_t*)0x7fff001fecb6 = t406;
    *(uint8_t*)0x7fff001fecb5 = t407;
    *(uint8_t*)0x7fff001fecb4 = t408;
    *(uint8_t*)0x7fff001fecb3 = t409;
    *(uint8_t*)0x7fff001fecb2 = t410;
    *(uint8_t*)0x7fff001fecb1 = t411;
    *(uint64_t*)0x7fff001fecb0 = v5351;

    // 0x1420e095d: mov qword ptr [rbp - 0x188], rcx
    *(uint8_t*)0x7fff001fecaf = t412;
    *(uint8_t*)0x7fff001fecae = t413;
    *(uint8_t*)0x7fff001fecad = t414;
    *(uint8_t*)0x7fff001fecac = t415;
    *(uint8_t*)0x7fff001fecab = t416;
    *(uint8_t*)0x7fff001fecaa = t417;
    *(uint8_t*)0x7fff001feca9 = t418;
    *(uint64_t*)0x7fff001feca8 = v5364;

    // 0x1420e0972: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = t419;
    *(uint8_t*)0x7fff001feda6 = t420;
    *(uint8_t*)0x7fff001feda5 = t421;
    *(uint8_t*)0x7fff001feda4 = t422;
    *(uint8_t*)0x7fff001feda3 = t423;
    *(uint8_t*)0x7fff001feda2 = t424;
    *(uint8_t*)0x7fff001feda1 = t425;
    *(uint64_t*)0x7fff001feda0 = v5379;

    // 0x1420e0980: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v5392;

    // 0x1420e098b: mov qword ptr [rbp - 0x190], rcx
    *(uint8_t*)0x7fff001feca7 = t426;
    *(uint8_t*)0x7fff001feca6 = t427;
    *(uint8_t*)0x7fff001feca5 = t428;
    *(uint8_t*)0x7fff001feca4 = t429;
    *(uint8_t*)0x7fff001feca3 = t430;
    *(uint8_t*)0x7fff001feca2 = t431;
    *(uint8_t*)0x7fff001feca1 = t432;
    *(uint64_t*)0x7fff001feca0 = v5405;

    // 0x1420e0999: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = t433;
    *(uint8_t*)0x7fff001fed9e = t434;
    *(uint8_t*)0x7fff001fed9d = t435;
    *(uint8_t*)0x7fff001fed9c = t436;
    *(uint8_t*)0x7fff001fed9b = t437;
    *(uint8_t*)0x7fff001fed9a = t438;
    *(uint8_t*)0x7fff001fed99 = t439;
    *(uint64_t*)0x7fff001fed98 = v5418;

    // 0x1420e09a7: mov qword ptr [rbp - 0x160], r9
    *(uint8_t*)0x7fff001fecd7 = t440;
    *(uint8_t*)0x7fff001fecd6 = t441;
    *(uint8_t*)0x7fff001fecd5 = t442;
    *(uint8_t*)0x7fff001fecd4 = t443;
    *(uint8_t*)0x7fff001fecd3 = t444;
    *(uint8_t*)0x7fff001fecd2 = t445;
    *(uint8_t*)0x7fff001fecd1 = t446;
    *(uint64_t*)0x7fff001fecd0 = v5431;

    // 0x1420e09b5: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = t447;
    *(uint8_t*)0x7fff001fed76 = t448;
    *(uint8_t*)0x7fff001fed75 = t449;
    *(uint8_t*)0x7fff001fed74 = t450;
    *(uint8_t*)0x7fff001fed73 = t451;
    *(uint8_t*)0x7fff001fed72 = t452;
    *(uint8_t*)0x7fff001fed71 = t453;
    *(uint64_t*)0x7fff001fed70 = v5444;

    // 0x1420e09ca: mov qword ptr [rax + rbx], rcx
    *(uint8_t*)0x7fff001fedef = 0x12;
    *(uint8_t*)0x7fff001fedee = 0x2c;
    *(uint8_t*)0x7fff001feded = 0x72;
    *(uint8_t*)0x7fff001fedec = 0xb6;
    *(uint8_t*)0x7fff001fedeb = 0x2f;
    *(uint8_t*)0x7fff001fedea = 0xa7;
    *(uint8_t*)0x7fff001fede9 = 0x2a;
    *(uint64_t*)0x7fff001fede8 = v5459;

    // 0x1420e0a0e: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = 0x12;
    *(uint8_t*)0x7fff001fed46 = 0x2c;
    *(uint8_t*)0x7fff001fed45 = 0x72;
    *(uint8_t*)0x7fff001fed44 = 0xb6;
    *(uint8_t*)0x7fff001fed43 = 0x2f;
    *(uint8_t*)0x7fff001fed42 = 0xa7;
    *(uint8_t*)0x7fff001fed41 = 0x2a;
    *(uint64_t*)0x7fff001fed40 = v5527;

    // 0x1420e0a4d: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = 0x12;
    *(uint8_t*)0x7fff001fed5e = 0x2c;
    *(uint8_t*)0x7fff001fed5d = 0x72;
    *(uint8_t*)0x7fff001fed5c = 0xb6;
    *(uint8_t*)0x7fff001fed5b = 0x2f;
    *(uint8_t*)0x7fff001fed5a = 0xa7;
    *(uint8_t*)0x7fff001fed59 = 0x2a;
    *(uint64_t*)0x7fff001fed58 = v5591;

    // 0x1420e0a8c: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = 0x12;
    *(uint8_t*)0x7fff001fed66 = 0x2c;
    *(uint8_t*)0x7fff001fed65 = 0x72;
    *(uint8_t*)0x7fff001fed64 = 0xb6;
    *(uint8_t*)0x7fff001fed63 = 0x2f;
    *(uint8_t*)0x7fff001fed62 = 0xa7;
    *(uint8_t*)0x7fff001fed61 = 0x2a;
    *(uint64_t*)0x7fff001fed60 = v5655;

    // 0x1420e0acb: mov qword ptr [rbp - 0x178], rax
    *(uint8_t*)0x7fff001fecbf = 0x12;
    *(uint8_t*)0x7fff001fecbe = 0x2c;
    *(uint8_t*)0x7fff001fecbd = 0x72;
    *(uint8_t*)0x7fff001fecbc = 0xb6;
    *(uint8_t*)0x7fff001fecbb = 0x2f;
    *(uint8_t*)0x7fff001fecba = 0xa7;
    *(uint8_t*)0x7fff001fecb9 = 0x2a;
    *(uint64_t*)0x7fff001fecb8 = v5719;

    // 0x1420e0b0a: mov qword ptr [rbp - 0x168], rax
    *(uint8_t*)0x7fff001feccf = 0x12;
    *(uint8_t*)0x7fff001fecce = 0x2c;
    *(uint8_t*)0x7fff001feccd = 0x72;
    *(uint8_t*)0x7fff001feccc = 0xb6;
    *(uint8_t*)0x7fff001feccb = 0x2f;
    *(uint8_t*)0x7fff001fecca = 0xa7;
    *(uint8_t*)0x7fff001fecc9 = 0x2a;
    *(uint64_t*)0x7fff001fecc8 = v5783;

    // 0x1420e0b49: mov qword ptr [rbp - 0x170], rax
    *(uint8_t*)0x7fff001fecc7 = 0x12;
    *(uint8_t*)0x7fff001fecc6 = 0x2c;
    *(uint8_t*)0x7fff001fecc5 = 0x72;
    *(uint8_t*)0x7fff001fecc4 = 0xb6;
    *(uint8_t*)0x7fff001fecc3 = 0x2f;
    *(uint8_t*)0x7fff001fecc2 = 0xa7;
    *(uint8_t*)0x7fff001fecc1 = 0x2a;
    *(uint64_t*)0x7fff001fecc0 = v5847;

    // 0x1420e0bae: cmp r15, rdi
    *(bytes<0>*)<sym> = 0xf5df649dc5ee6aea;

    // 0x1420e0bc3: mov qword ptr [rbp - 0x158], rcx
    *(uint8_t*)0x7fff001fecdf = 0x12;
    *(uint8_t*)0x7fff001fecde = 0x2c;
    *(uint8_t*)0x7fff001fecdd = 0x72;
    *(uint8_t*)0x7fff001fecdc = 0xb6;
    *(uint8_t*)0x7fff001fecdb = 0x2f;
    *(uint8_t*)0x7fff001fecda = 0xa7;
    *(uint8_t*)0x7fff001fecd9 = 0x2a;
    *(uint64_t*)0x7fff001fecd8 = v5969;

    // 0x1420e0bda: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v5991;

    // 0x1420e0bf2: mov qword ptr [rbp - 0x28], rsi
    *(uint8_t*)0x7fff001fee0f = t454;
    *(uint8_t*)0x7fff001fee0e = t455;
    *(uint8_t*)0x7fff001fee0d = t456;
    *(uint8_t*)0x7fff001fee0c = t457;
    *(uint8_t*)0x7fff001fee0b = t458;
    *(uint8_t*)0x7fff001fee0a = t459;
    *(uint8_t*)0x7fff001fee09 = t460;
    *(uint64_t*)0x7fff001fee08 = v6028;

    // 0x1420e0c00: mov byte ptr [rcx + rax], sil
    *(uint8_t*)0x140328ea0 = t461;
    *(uint8_t*)0x140328ea0 = t461;

    // 0x1420e0c6f: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v6167;

    // 0x1420e0cc4: mov qword ptr [rcx + rax], rsi
    *(uint8_t*)0x7fff001ff03f = 0xc;
    *(uint8_t*)0x7fff001ff03e = 0x3c;
    *(uint8_t*)0x7fff001ff03d = 0xf7;
    *(uint8_t*)0x7fff001ff03c = 0xb1;
    *(uint8_t*)0x7fff001ff03b = 0x36;
    *(uint8_t*)0x7fff001ff03a = 0x9b;
    *(uint8_t*)0x7fff001ff039 = 0xd7;
    *(uint64_t*)0x7fff001ff038 = v6240;

    // 0x1420e0cce: mov qword ptr [rbp - 0x148], r14
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x7f;
    *(uint8_t*)0x7fff001fecec = 0xff;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x1f;
    *(uint8_t*)0x7fff001fece9 = 0xf0;
    *(uint64_t*)0x7fff001fece8 = v4327;

    // 0x1420e0d06: mov qword ptr [rbp - 0x88], rax
    *(uint64_t*)0x7fff001feda8 = v6317;

    // 0x1420e0d7c: mov qword ptr [rbp - 0x78], r11
    *(uint64_t*)0x7fff001fedb8 = v6393;

    // 0x1420e0d83: mov qword ptr [rbp - 0x150], r8
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v6435;

    // 0x1420e0d8a: mov qword ptr [rax + rcx], rsi
    *(uint8_t*)0x7fff001ff02f = 0x0;
    *(uint8_t*)0x7fff001ff02e = 0x0;
    *(uint8_t*)0x7fff001ff02d = 0x0;
    *(uint8_t*)0x7fff001ff02c = 0x0;
    *(uint8_t*)0x7fff001ff02b = 0x0;
    *(uint8_t*)0x7fff001ff02a = 0x0;
    *(uint8_t*)0x7fff001ff029 = 0x0;
    *(uint64_t*)0x7fff001ff028 = v6456;

    // 0x1420e0df3: mov qword ptr [rbp - 0x70], r11
    *(uint64_t*)0x7fff001fedc0 = v6583;

    // 0x1420e0e22: mov qword ptr [rbp - 0xa8], r11
    *(uint64_t*)0x7fff001fed88 = v6658;

    // 0x1420e0e30: mov qword ptr [rax + rdx], r11
    *(uint8_t*)0x7fff001ff037 = 0x0;
    *(uint8_t*)0x7fff001ff036 = 0x0;
    *(uint8_t*)0x7fff001ff035 = 0x0;
    *(uint8_t*)0x7fff001ff034 = 0x0;
    *(uint8_t*)0x7fff001ff033 = 0x0;
    *(uint8_t*)0x7fff001ff032 = 0x0;
    *(uint8_t*)0x7fff001ff031 = 0x0;
    *(uint64_t*)0x7fff001ff030 = v6681;

    // 0x1420e0e78: mov dword ptr [rsi + rax], ecx
    *(uint8_t*)0x7fff001ff023 = 0x0;
    *(uint8_t*)0x7fff001ff022 = 0x0;
    *(uint8_t*)0x7fff001ff021 = 0x0;
    *(uint8_t*)0x7fff001ff020 = 0x0;
    *(uint32_t*)0x7fff001ff020 = 0x0;

    // 0x1420e0f17: mov qword ptr [rax + rcx], rdi
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x1c;
    *(uint8_t*)0x7fff001ff009 = 0x7;
    *(uint64_t*)0x7fff001ff008 = v6935;

    // 0x1420e1049: cmp r9, rax
    *(bytes<0>*)<sym> = 0x1461e430b03b460a;

    // 0x1420e1153: mov qword ptr [rbp - 0x50], rsi
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v7581;

    // 0x1420e1161: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v7312;

    // 0x1420e11a7: mov qword ptr [rbp - 8], rbx
    *(uint64_t*)0x7fff001fee28 = v7690;

    // 0x1420e11e5: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v7783;

    // 0x1420e1234: mov qword ptr [rbp - 0xa0], r10
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v7862;

    // 0x1420e1246: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = t462;
    *(uint8_t*)0x7fff001fee26 = t463;
    *(uint8_t*)0x7fff001fee25 = t464;
    *(uint8_t*)0x7fff001fee24 = t465;
    *(uint8_t*)0x7fff001fee23 = t466;
    *(uint8_t*)0x7fff001fee22 = t467;
    *(uint8_t*)0x7fff001fee21 = t468;
    *(uint64_t*)0x7fff001fee20 = v7891;

    // 0x1420e12b0: add qword ptr [rbp - 0x10], rsi
    *(uint8_t*)0x7fff001fee27 = t469;
    *(uint8_t*)0x7fff001fee26 = t470;
    *(uint8_t*)0x7fff001fee25 = t471;
    *(uint8_t*)0x7fff001fee24 = t472;
    *(uint8_t*)0x7fff001fee23 = t473;
    *(uint8_t*)0x7fff001fee22 = t474;
    *(uint8_t*)0x7fff001fee21 = t475;
    *(uint64_t*)0x7fff001fee20 = t165;

    // 0x1420e12c1: mov qword ptr [rbp - 0x68], rdi
    *(uint8_t*)0x7fff001fedcf = 0x25;
    *(uint8_t*)0x7fff001fedce = 0x43;
    *(uint8_t*)0x7fff001fedcd = 0xe7;
    *(uint8_t*)0x7fff001fedcc = 0xb3;
    *(uint8_t*)0x7fff001fedcb = 0xd5;
    *(uint8_t*)0x7fff001fedca = 0xd1;
    *(uint8_t*)0x7fff001fedc9 = 0xf9;
    *(uint64_t*)0x7fff001fedc8 = v8048;

    // 0x1420e12c5: mov qword ptr [rbp - 0x130], r13
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x1;
    *(uint8_t*)0x7fff001fed03 = 0x40;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x3d;
    *(uint64_t*)0x7fff001fed00 = v5377;

    // 0x1420e12dc: mov qword ptr [rbp - 0x80], r8
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x1;
    *(uint8_t*)0x7fff001fedb3 = 0x40;
    *(uint8_t*)0x7fff001fedb2 = 0x40;
    *(uint8_t*)0x7fff001fedb1 = 0xbd;
    *(uint64_t*)0x7fff001fedb0 = v8087;

    // 0x1420e12f0: mov qword ptr [rbp - 0x138], rdi
    *(uint8_t*)0x7fff001fecff = 0x26;
    *(uint8_t*)0x7fff001fecfe = 0x2c;
    *(uint8_t*)0x7fff001fecfd = 0x80;
    *(uint8_t*)0x7fff001fecfc = 0x56;
    *(uint8_t*)0x7fff001fecfb = 0xee;
    *(uint8_t*)0x7fff001fecfa = 0xe2;
    *(uint8_t*)0x7fff001fecf9 = 0xa6;
    *(uint64_t*)0x7fff001fecf8 = v8116;

    // 0x1420e12fa: mov qword ptr [rbp - 0x60], rsi
    *(uint8_t*)0x7fff001fedd7 = t476;
    *(uint8_t*)0x7fff001fedd6 = t477;
    *(uint8_t*)0x7fff001fedd5 = t478;
    *(uint8_t*)0x7fff001fedd4 = t479;
    *(uint8_t*)0x7fff001fedd3 = t480;
    *(uint8_t*)0x7fff001fedd2 = t481;
    *(uint8_t*)0x7fff001fedd1 = t482;
    *(uint64_t*)0x7fff001fedd0 = v8135;

    // 0x1420e133a: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0x3e;
    *(uint8_t*)0x7fff001fedfe = 0x25;
    *(uint8_t*)0x7fff001fedfd = 0x4d;
    *(uint8_t*)0x7fff001fedfc = 0xde;
    *(uint8_t*)0x7fff001fedfb = 0x73;
    *(uint8_t*)0x7fff001fedfa = 0xb9;
    *(uint8_t*)0x7fff001fedf9 = 0x42;
    *(uint64_t*)0x7fff001fedf8 = v8222;

    // 0x1420e138c: mov qword ptr [rbp - 0x128], rdx
    *(uint8_t*)0x7fff001fed0f = 0xb;
    *(uint8_t*)0x7fff001fed0e = 0xa5;
    *(uint8_t*)0x7fff001fed0d = 0xed;
    *(uint8_t*)0x7fff001fed0c = 0xef;
    *(uint8_t*)0x7fff001fed0b = 0xa3;
    *(uint8_t*)0x7fff001fed0a = 0x57;
    *(uint8_t*)0x7fff001fed09 = 0x9c;
    *(uint64_t*)0x7fff001fed08 = v8288;

    // 0x1420e13e7: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v8395;

    // 0x1420e13f1: mov qword ptr [rbp - 0x40], r10
    *(uint8_t*)0x7fff001fedf7 = t483;
    *(uint8_t*)0x7fff001fedf6 = t484;
    *(uint8_t*)0x7fff001fedf5 = t485;
    *(uint8_t*)0x7fff001fedf4 = t486;
    *(uint8_t*)0x7fff001fedf3 = t487;
    *(uint8_t*)0x7fff001fedf2 = t488;
    *(uint8_t*)0x7fff001fedf1 = t489;
    *(uint64_t*)0x7fff001fedf0 = v8414;

    // 0x1420e140c: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = 0x2;
    *(uint8_t*)0x7fff001fed26 = 0xdd;
    *(uint8_t*)0x7fff001fed25 = 0xf0;
    *(uint8_t*)0x7fff001fed24 = 0xf7;
    *(uint8_t*)0x7fff001fed23 = 0xaa;
    *(uint8_t*)0x7fff001fed22 = 0x3;
    *(uint8_t*)0x7fff001fed21 = 0xfc;
    *(uint64_t*)0x7fff001fed20 = v8452;

    // 0x1420e142a: mov qword ptr [rbp - 0xb8], r8
    *(uint8_t*)0x7fff001fed7f = t490;
    *(uint8_t*)0x7fff001fed7e = t491;
    *(uint8_t*)0x7fff001fed7d = t492;
    *(uint8_t*)0x7fff001fed7c = t493;
    *(uint8_t*)0x7fff001fed7b = t494;
    *(uint8_t*)0x7fff001fed7a = t495;
    *(uint8_t*)0x7fff001fed79 = t496;
    *(uint64_t*)0x7fff001fed78 = v8483;

    // 0x1420e1448: mov qword ptr [rbp - 0x120], r12
    *(uint8_t*)0x7fff001fed17 = 0xe8;
    *(uint8_t*)0x7fff001fed16 = 0x19;
    *(uint8_t*)0x7fff001fed15 = 0x4a;
    *(uint8_t*)0x7fff001fed14 = 0x16;
    *(uint8_t*)0x7fff001fed13 = 0x1b;
    *(uint8_t*)0x7fff001fed12 = 0xfb;
    *(uint8_t*)0x7fff001fed11 = 0xa6;
    *(uint64_t*)0x7fff001fed10 = v8270;

    // 0x1420e1466: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v8565;

    // 0x1420e14b1: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v8651;

    // 0x1420e14c2: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = t497;
    *(uint8_t*)0x7fff001fed76 = t498;
    *(uint8_t*)0x7fff001fed75 = t499;
    *(uint8_t*)0x7fff001fed74 = t500;
    *(uint8_t*)0x7fff001fed73 = t501;
    *(uint8_t*)0x7fff001fed72 = t502;
    *(uint8_t*)0x7fff001fed71 = t503;
    *(uint64_t*)0x7fff001fed70 = v8682;

    // 0x1420e14f1: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v8735;

    // 0x1420e150d: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t504;
    *(uint8_t*)0x7fff001fee16 = t505;
    *(uint8_t*)0x7fff001fee15 = t506;
    *(uint8_t*)0x7fff001fee14 = t507;
    *(uint8_t*)0x7fff001fee13 = t508;
    *(uint8_t*)0x7fff001fee12 = t509;
    *(uint8_t*)0x7fff001fee11 = t510;
    *(uint64_t*)0x7fff001fee10 = v8766;

    // 0x1420e1520: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t511;
    *(uint8_t*)0x7fff001fee0e = t512;
    *(uint8_t*)0x7fff001fee0d = t513;
    *(uint8_t*)0x7fff001fee0c = t514;
    *(uint8_t*)0x7fff001fee0b = t515;
    *(uint8_t*)0x7fff001fee0a = t516;
    *(uint8_t*)0x7fff001fee09 = t517;
    *(uint64_t*)0x7fff001fee08 = v8795;

    // 0x1420e1532: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0xf9;
    *(uint8_t*)0x7fff001fee26 = 0xaa;
    *(uint8_t*)0x7fff001fee25 = 0x96;
    *(uint8_t*)0x7fff001fee24 = 0xe9;
    *(uint8_t*)0x7fff001fee23 = 0x6e;
    *(uint8_t*)0x7fff001fee22 = 0x37;
    *(uint8_t*)0x7fff001fee21 = 0x92;
    *(uint64_t*)0x7fff001fee20 = v8812;

    // 0x1420e1544: mov qword ptr [rbp - 8], rbx
    *(uint64_t*)0x7fff001fee28 = v8829;

    // 0x1420e156a: mov qword ptr [rbp - 0x78], r8
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v8870;

    // 0x1420e1580: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v8899;

    // 0x1420e15bf: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v8960;

    // 0x1420e15d8: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v8987;

    // 0x1420e15e2: mov qword ptr [rbp - 0x88], r10
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v9002;

    // 0x1420e15f1: mov qword ptr [rbp - 0x20], r10
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v9022;

    // 0x1420e15f8: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2f = 0x6;
    *(uint8_t*)0x7fff001fee2e = 0x55;
    *(uint8_t*)0x7fff001fee2d = 0x69;
    *(uint8_t*)0x7fff001fee2c = 0x16;
    *(uint8_t*)0x7fff001fee2b = 0x91;
    *(uint8_t*)0x7fff001fee2a = 0xc8;
    *(uint8_t*)0x7fff001fee29 = 0x6d;
    *(uint64_t*)0x7fff001fee28 = v9037;

    // 0x1420e160d: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v9066;

    // 0x1420e1634: mov qword ptr [r12], rax
    *(uint8_t*)0x7fff001fee47 = 0x3e;
    *(uint8_t*)0x7fff001fee46 = 0x25;
    *(uint8_t*)0x7fff001fee45 = 0x4d;
    *(uint8_t*)0x7fff001fee44 = 0xde;
    *(uint8_t*)0x7fff001fee43 = 0x73;
    *(uint8_t*)0x7fff001fee42 = 0xb9;
    *(uint8_t*)0x7fff001fee41 = 0x42;
    *(uint64_t*)0x7fff001fee40 = v9106;

    // 0x1420e1638: mov qword ptr [r12 + 8], rcx
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint64_t*)0x7fff001fee48 = v9102;

    // 0x1420e1668: mov qword ptr [r12 + 0x30], rax
    *(uint64_t*)0x7fff001fee70 = v9178;

    // 0x1420e1685: mov qword ptr [r12 + 0x48], rax
    *(uint64_t*)0x7fff001fee88 = v9213;

    // 0x1420e16a2: mov qword ptr [r12 + 0x50], rax
    *(uint8_t*)0x7fff001fee97 = t518;
    *(uint8_t*)0x7fff001fee96 = t519;
    *(uint8_t*)0x7fff001fee95 = t520;
    *(uint8_t*)0x7fff001fee94 = t521;
    *(uint8_t*)0x7fff001fee93 = t522;
    *(uint8_t*)0x7fff001fee92 = t523;
    *(uint8_t*)0x7fff001fee91 = t524;
    *(uint64_t*)0x7fff001fee90 = v9248;

    // 0x1420e16bf: mov qword ptr [r12 + 0x88], rax
    *(uint8_t*)0x7fff001feecf = t525;
    *(uint8_t*)0x7fff001feece = t526;
    *(uint8_t*)0x7fff001feecd = t527;
    *(uint8_t*)0x7fff001feecc = t528;
    *(uint8_t*)0x7fff001feecb = t529;
    *(uint8_t*)0x7fff001feeca = t530;
    *(uint8_t*)0x7fff001feec9 = t531;
    *(uint64_t*)0x7fff001feec8 = v9283;

    // 0x1420e16f6: mov qword ptr [r12 + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = 0xd2;
    *(uint8_t*)0x7fff001fef2e = 0x90;
    *(uint8_t*)0x7fff001fef2d = 0x8e;
    *(uint8_t*)0x7fff001fef2c = 0x65;
    *(uint8_t*)0x7fff001fef2b = 0x7a;
    *(uint8_t*)0x7fff001fef2a = 0x73;
    *(uint8_t*)0x7fff001fef29 = 0xeb;
    *(uint64_t*)0x7fff001fef28 = v9354;

    // 0x1420e1723: mov qword ptr [r12 + 0xf0], rdi
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v9415;

    // 0x1420e1743: mov qword ptr [r12 + 0xf8], rdi
    *(uint8_t*)0x7fff001fef3f = t532;
    *(uint8_t*)0x7fff001fef3e = t533;
    *(uint8_t*)0x7fff001fef3d = t534;
    *(uint8_t*)0x7fff001fef3c = t535;
    *(uint8_t*)0x7fff001fef3b = t536;
    *(uint8_t*)0x7fff001fef3a = t537;
    *(uint8_t*)0x7fff001fef39 = t538;
    *(uint64_t*)0x7fff001fef38 = v9450;

    // 0x1420e1752: mov qword ptr [r12 + 0x100], rdi
    *(uint8_t*)0x7fff001fef47 = t539;
    *(uint8_t*)0x7fff001fef46 = t540;
    *(uint8_t*)0x7fff001fef45 = t541;
    *(uint8_t*)0x7fff001fef44 = t542;
    *(uint8_t*)0x7fff001fef43 = t543;
    *(uint8_t*)0x7fff001fef42 = t544;
    *(uint8_t*)0x7fff001fef41 = t545;
    *(uint64_t*)0x7fff001fef40 = v9469;

    // 0x1420e177b: mov qword ptr [r12 + 0x120], rsi
    *(uint8_t*)0x7fff001fef67 = t546;
    *(uint8_t*)0x7fff001fef66 = t547;
    *(uint8_t*)0x7fff001fef65 = t548;
    *(uint8_t*)0x7fff001fef64 = t549;
    *(uint8_t*)0x7fff001fef63 = t550;
    *(uint8_t*)0x7fff001fef62 = t551;
    *(uint8_t*)0x7fff001fef61 = t552;
    *(uint64_t*)0x7fff001fef60 = v9522;

    // 0x1420e17af: mov qword ptr [r12 + 0x150], rcx
    *(uint8_t*)0x7fff001fef97 = t553;
    *(uint8_t*)0x7fff001fef96 = t554;
    *(uint8_t*)0x7fff001fef95 = t555;
    *(uint8_t*)0x7fff001fef94 = t556;
    *(uint8_t*)0x7fff001fef93 = t557;
    *(uint8_t*)0x7fff001fef92 = t558;
    *(uint8_t*)0x7fff001fef91 = t559;
    *(uint64_t*)0x7fff001fef90 = v9584;

    // 0x1420e17cf: mov qword ptr [r12 + 0x158], rax
    *(uint8_t*)0x7fff001fef9f = t560;
    *(uint8_t*)0x7fff001fef9e = t561;
    *(uint8_t*)0x7fff001fef9d = t562;
    *(uint8_t*)0x7fff001fef9c = t563;
    *(uint8_t*)0x7fff001fef9b = t564;
    *(uint8_t*)0x7fff001fef9a = t565;
    *(uint8_t*)0x7fff001fef99 = t566;
    *(uint64_t*)0x7fff001fef98 = v9619;

    // 0x1420e17f5: mov qword ptr [r12 + 0x170], r14
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v9678;

    // 0x1420e182f: mov qword ptr [r12 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v9743;

    // 0x1420e1879: mov qword ptr [r12 + 0x1a0], rcx
    *(uint64_t*)0x7fff001fefe0 = v9812;

    // 0x1420e1889: mov qword ptr [r12 + 0x1a8], rax
    *(uint64_t*)0x7fff001fefe8 = v9833;

    // 0x140417959: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x41;
    *(uint8_t*)0x7fff001fee39 = 0x79;
    *(uint64_t*)0x7fff001fee38 = 0x14041795e;

    // 0x140417966: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x41;
    *(uint8_t*)0x7fff001feff9 = 0x79;
    *(uint64_t*)0x7fff001feff8 = 0x14041796a;

    // 0x1401c07d6: push r15
    *(uint8_t*)0x7fff001feff7 = t567;
    *(uint8_t*)0x7fff001feff6 = t568;
    *(uint8_t*)0x7fff001feff5 = t569;
    *(uint8_t*)0x7fff001feff4 = t570;
    *(uint8_t*)0x7fff001feff3 = t571;
    *(uint8_t*)0x7fff001feff2 = t572;
    *(uint8_t*)0x7fff001feff1 = t573;
    *(uint64_t*)0x7fff001feff0 = v9992;

    // 0x1401c07d8: push r14
    *(uint8_t*)0x7fff001fefef = t574;
    *(uint8_t*)0x7fff001fefee = t575;
    *(uint8_t*)0x7fff001fefed = t576;
    *(uint8_t*)0x7fff001fefec = t577;
    *(uint8_t*)0x7fff001fefeb = t578;
    *(uint8_t*)0x7fff001fefea = t579;
    *(uint8_t*)0x7fff001fefe9 = t580;
    *(uint64_t*)0x7fff001fefe8 = v9968;

    // 0x1401c07da: push r13
    *(uint8_t*)0x7fff001fefe7 = t581;
    *(uint8_t*)0x7fff001fefe6 = t582;
    *(uint8_t*)0x7fff001fefe5 = t583;
    *(uint8_t*)0x7fff001fefe4 = t584;
    *(uint8_t*)0x7fff001fefe3 = t585;
    *(uint8_t*)0x7fff001fefe2 = t586;
    *(uint8_t*)0x7fff001fefe1 = t587;
    *(uint64_t*)0x7fff001fefe0 = v9990;

    // 0x1401c07dc: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v9966;

    // 0x1401c07de: push rsi
    *(uint8_t*)0x7fff001fefd7 = t588;
    *(uint8_t*)0x7fff001fefd6 = t589;
    *(uint8_t*)0x7fff001fefd5 = t590;
    *(uint8_t*)0x7fff001fefd4 = t591;
    *(uint8_t*)0x7fff001fefd3 = t592;
    *(uint8_t*)0x7fff001fefd2 = t593;
    *(uint8_t*)0x7fff001fefd1 = t594;
    *(uint64_t*)0x7fff001fefd0 = v9976;

    // 0x1401c07df: push rdi
    *(uint8_t*)0x7fff001fefcf = t595;
    *(uint8_t*)0x7fff001fefce = t596;
    *(uint8_t*)0x7fff001fefcd = t597;
    *(uint8_t*)0x7fff001fefcc = t598;
    *(uint8_t*)0x7fff001fefcb = t599;
    *(uint8_t*)0x7fff001fefca = t600;
    *(uint8_t*)0x7fff001fefc9 = t601;
    *(uint64_t*)0x7fff001fefc8 = v10008;

    // 0x1401c07e0: push rbp
    *(uint8_t*)0x7fff001fefc7 = t602;
    *(uint8_t*)0x7fff001fefc6 = t603;
    *(uint8_t*)0x7fff001fefc5 = t604;
    *(uint8_t*)0x7fff001fefc4 = t605;
    *(uint8_t*)0x7fff001fefc3 = t606;
    *(uint8_t*)0x7fff001fefc2 = t607;
    *(uint8_t*)0x7fff001fefc1 = t608;
    *(uint64_t*)0x7fff001fefc0 = v9998;

    // 0x1401c07e1: push rbx
    *(uint8_t*)0x7fff001fefbf = t609;
    *(uint8_t*)0x7fff001fefbe = t610;
    *(uint8_t*)0x7fff001fefbd = t611;
    *(uint8_t*)0x7fff001fefbc = t612;
    *(uint8_t*)0x7fff001fefbb = t613;
    *(uint8_t*)0x7fff001fefba = t614;
    *(uint8_t*)0x7fff001fefb9 = t615;
    *(uint64_t*)0x7fff001fefb8 = v10006;

    // 0x1401c07ef: mov qword ptr [rsp + 0x30], rdx
    *(uint8_t*)0x7fff001fef17 = 0x0;
    *(uint8_t*)0x7fff001fef16 = 0x0;
    *(uint8_t*)0x7fff001fef15 = 0x0;
    *(uint8_t*)0x7fff001fef14 = 0x0;
    *(uint8_t*)0x7fff001fef13 = 0x0;
    *(uint8_t*)0x7fff001fef12 = 0x0;
    *(uint8_t*)0x7fff001fef11 = 0x0;
    *(uint64_t*)0x7fff001fef10 = v10012;

    // 0x1401c08d6: call rax
    *(uint8_t*)0x7fff001feedf = 0x0;
    *(uint8_t*)0x7fff001feede = 0x0;
    *(uint8_t*)0x7fff001feedd = 0x0;
    *(uint8_t*)0x7fff001feedc = 0x1;
    *(uint8_t*)0x7fff001feedb = 0x40;
    *(uint8_t*)0x7fff001feeda = 0x1c;
    *(uint8_t*)0x7fff001feed9 = 0x8;
    *(uint64_t*)0x7fff001feed8 = 0x1401c08d8;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feed7 = 0x0;
    *(uint8_t*)0x7fff001feed6 = 0x0;
    *(uint8_t*)0x7fff001feed5 = 0x0;
    *(uint8_t*)0x7fff001feed4 = 0x0;
    *(uint8_t*)0x7fff001feed3 = 0x0;
    *(uint8_t*)0x7fff001feed2 = 0x0;
    *(uint8_t*)0x7fff001feed1 = 0x0;
    *(uint64_t*)0x7fff001feed0 = v10229;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x1;
    *(uint8_t*)0x7fff001feecb = 0x40;
    *(uint8_t*)0x7fff001feeca = 0x16;
    *(uint8_t*)0x7fff001feec9 = 0x3e;
    *(uint64_t*)0x7fff001feec8 = v10140;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001feec7 = 0xd2;
    *(uint8_t*)0x7fff001feec6 = 0x90;
    *(uint8_t*)0x7fff001feec5 = 0x8e;
    *(uint8_t*)0x7fff001feec4 = 0x65;
    *(uint8_t*)0x7fff001feec3 = 0x7a;
    *(uint8_t*)0x7fff001feec2 = 0x73;
    *(uint8_t*)0x7fff001feec1 = 0xeb;
    *(uint64_t*)0x7fff001feec0 = v10138;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001feebf = 0xc;
    *(uint8_t*)0x7fff001feebe = 0x3c;
    *(uint8_t*)0x7fff001feebd = 0xf7;
    *(uint8_t*)0x7fff001feebc = 0xb1;
    *(uint8_t*)0x7fff001feebb = 0x36;
    *(uint8_t*)0x7fff001feeba = 0x9b;
    *(uint8_t*)0x7fff001feeb9 = 0xd7;
    *(uint64_t*)0x7fff001feeb8 = v10157;

    // 0x140150009: call r9
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x0;
    *(uint8_t*)0x7fff001fee8c = 0x1;
    *(uint8_t*)0x7fff001fee8b = 0x40;
    *(uint8_t*)0x7fff001fee8a = 0x15;
    *(uint8_t*)0x7fff001fee89 = 0x0;
    *(uint64_t*)0x7fff001fee88 = 0x14015000c;

    // 0x140097d8e: push rsi
    *(uint8_t*)0x7fff001fee87 = 0x6e;
    *(uint8_t*)0x7fff001fee86 = 0xe;
    *(uint8_t*)0x7fff001fee85 = 0xf6;
    *(uint8_t*)0x7fff001fee84 = 0x51;
    *(uint8_t*)0x7fff001fee83 = 0x5c;
    *(uint8_t*)0x7fff001fee82 = 0x70;
    *(uint8_t*)0x7fff001fee81 = 0x10;
    *(uint64_t*)0x7fff001fee80 = v10391;

    // 0x140097d8f: push rdi
    *(uint8_t*)0x7fff001fee7f = 0x0;
    *(uint8_t*)0x7fff001fee7e = 0x0;
    *(uint8_t*)0x7fff001fee7d = 0x0;
    *(uint8_t*)0x7fff001fee7c = 0x0;
    *(uint8_t*)0x7fff001fee7b = 0x0;
    *(uint8_t*)0x7fff001fee7a = 0x0;
    *(uint8_t*)0x7fff001fee79 = 0x0;
    *(uint64_t*)0x7fff001fee78 = v10428;

    // 0x140097d90: push rbx
    *(uint8_t*)0x7fff001fee77 = 0x16;
    *(uint8_t*)0x7fff001fee76 = 0xe1;
    *(uint8_t*)0x7fff001fee75 = 0x72;
    *(uint8_t*)0x7fff001fee74 = 0x3a;
    *(uint8_t*)0x7fff001fee73 = 0xc;
    *(uint8_t*)0x7fff001fee72 = 0x47;
    *(uint8_t*)0x7fff001fee71 = 0x6b;
    *(uint64_t*)0x7fff001fee70 = v10441;

    // 0x140097e17: test r11, rcx
    *(bytes<0>*)<sym> = 0x1;
```
