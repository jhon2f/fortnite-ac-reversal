# Devirtualized pseudocode — chain bdll_1803e86eb

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803e86eb` |
| seed | `0xcfc6000d006e7ead` |
| insns_emulated | `4000` |
| expected_insns | `1377` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xb0298e54db681153` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 2366 |
| raw mem_writes | 5608 |
| stmts after lifting | 5374 |
| constant-only writes before fold | 3320 |
| constant-only writes after fold  | 3320 |
| byte-stores coalesced | 302 |
| stmts killed by DCE | 2522 |
| CSE duplicate RHS avoided | 60 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 1.84 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x1076e07c237d7c81
   rdx = 0x4
   r12 = 0x0
   r13 = 0x0
   rsp = 0x7fff001fef48
   rip = 0xb0298e54db681155
```

## CSE common sub-expressions

```
    t1 = (v3968 - v3706)
    t2 = (v3959 + v3970)
    t3 = (v3997 + v3978)
    t4 = (v4049 - v4007)
    t5 = (v3706 + v4007)
    t6 = (v4041 + v4051)
    t7 = (v4059 + v4077)
    t8 = (v4075 - v4077)
    t9 = (v4381 - v4383)
   t10 = (v4393 + v4383)
   t11 = (v4418 + v3970)
   t12 = (v4475 + v4427)
   t13 = (v4522 ^ v4518)
   t14 = (v4524 * v4518)
   t15 = (v4535 >> 0x3c)
   t16 = (v4544 >> 0x20)
   t17 = (v4546 >> (zext<64>(extract<7:0>(v4537)) & 0x3f))
   t18 = (v4562 ^ v4560)
   t19 = (v4564 * v4560)
   t20 = (v4575 >> 0x3c)
   t21 = (v4584 >> 0x20)
   t22 = (v4586 >> (zext<64>(extract<7:0>(v4577)) & 0x3f))
   t23 = (v4553 ^ v4531)
   t24 = (v4600 * v4518)
   t25 = (v4593 ^ v4571)
   t26 = (v4611 * v4560)
   t27 = (v4607 ^ v4618)
   t28 = (v4702 ^ v4695)
   t29 = concat(0x0, ((v4716 == 0) ? 0x1 : 0x0))
   t30 = (v4733 ^ v4731)
   t31 = (v4735 * v4731)
   t32 = (v4746 >> 0x3c)
   t33 = (v4755 >> 0x20)
   t34 = (v4757 >> (zext<64>(extract<7:0>(v4748)) & 0x3f))
   t35 = (v4764 ^ v4742)
   t36 = (v4792 * v4731)
   t37 = (v4799 ^ v4618)
   t38 = (v4810 ^ v4803)
   t39 = concat(0x0, ((v4824 == 0) ? 0x1 : 0x0))
   t40 = (v4841 ^ v4839)
   t41 = (v4843 * v4839)
   t42 = (v4854 >> 0x3c)
   t43 = (v4863 >> 0x20)
   t44 = (v4865 >> (zext<64>(extract<7:0>(v4856)) & 0x3f))
   t45 = (v4872 ^ v4850)
   t46 = (v4894 * v4839)
   t47 = (v4901 ^ v4618)
   t48 = (v4912 ^ v4905)
   t49 = concat(0x0, ((v4926 == 0) ? 0x1 : 0x0))
   t50 = (v4819 | v4711)
   t51 = (v4941 | v4921)
   t52 = concat(0x0, ((v4960 == 1) ? 0x1 : 0x0))
   t53 = (v4520 ^ v4964)
   t54 = (v4966 * v4964)
   t55 = (v4977 >> 0x3c)
   t56 = (v4986 >> 0x20)
   t57 = (v4988 >> (zext<64>(extract<7:0>(v4979)) & 0x3f))
   t58 = (v4995 ^ v4973)
   t59 = (v5006 * v4964)
   t60 = (v5013 ^ v4618)
   t61 = (v5043 - v5035)
   t62 = (v5053 + v5045)
   t63 = zext<?>(v5063)
   t64 = (v5055 * v5064)
   t65 = (v5082 + v5035)
   t66 = (v5292 - v5086)
   t67 = (v5500 - v5086)
   t68 = (v5502 - v5319)
   t69 = (v5529 + v5521)
   t70 = (v5086 + v5319)
   t71 = (v5575 - v5567)
   t72 = (v5621 - v5613)
   t73 = concat(extract<63:8>(v5319), 0x1)
   t74 = (v5086 + v3372)
   t75 = (v7085 + v5319)
   t76 = (v7117 + v7109)
   t77 = concat(0x0, (((v4824 == 0) ? 0x1 : 0x0) | v4938))
   t78 = concat(0x0, (((v4716 == 0) ? 0x1 : 0x0) | (((v4824 == 0) ? 0x1 : 0x0) | v4938)))
   t79 = (v7217 - v7219)
   t80 = zext<?>(v7254)
   t81 = zext<?>(v7259)
   t82 = (v7260 | v7235)
   t83 = (v7221 * v7267)
   t84 = (v7285 + v7219)
   t85 = (v7394 - v7289)
   t86 = (v7385 - v7289)
   t87 = (v7474 - v7472)
   t88 = (v7476 + v7484)
   t89 = (v7472 + v7498)
   t90 = -(v7502)
   t91 = (v7512 + v7484)
   t92 = (v7498 + v7532)
   t93 = (v7486 - v7536)
   t94 = (v7552 * v7554)
   t95 = (v7522 - v7532)
   t96 = (v7560 - v7556)
   t97 = (v7544 - v7556)
   t98 = (v7589 - v7576)
   t99 = (v7622 - v7520)
  t100 = (v7635 - v7532)
  t101 = (v7643 - v7556)
  t102 = (v7651 - v7576)
  t103 = (v7675 + v7667)
  t104 = (v7536 + v3140)
  t105 = (v7685 + v7556)
  t106 = (v7693 + v7576)
  t107 = (v7767 + v7765)
  t108 = (v7777 - v7771)
  t109 = (v7757 + v7779)
  t110 = (v7795 + v7771)
  t111 = (v7816 - v7799)
  t112 = (v7818 + v7809)
  t113 = (v7834 * v7767)
  t114 = (v7765 - v7799)
  t115 = (v7836 + v7840)
  t116 = (v7848 * v7554)
  t117 = (v7826 - v7856)
  t118 = (v7868 + v7860)
  t119 = (v7840 + v7767)
  t120 = (v7878 - v7856)
  t121 = (v7892 - v7888)
  t122 = (v7615 - v7799)
  t123 = (v7912 - v7856)
  t124 = (v7920 - v7888)
  t125 = (v7944 + v7936)
  t126 = (v7856 + v7799)
  t127 = (v7954 + v7888)
  t128 = (v7978 + v7970)
  t129 = (v8011 | v4928)
  t130 = (v8013 | v4718)
  t131 = (v8027 | v7886)
  t132 = (v8174 * v8167)
  t133 = (v8180 + v8176)
  t134 = (v8182 * v3463)
  t135 = (v8205 - v8207)
  t136 = (v8209 * v7267)
  t137 = -(v8207)
  t138 = (v8217 + v8207)
  t139 = (v8223 - v8217)
  t140 = (v8340 - v8350)
  t141 = (v8360 + v8352)
  t142 = (v8461 | v5064)
  t143 = (v8463 | v8309)
  t144 = (v8470 | v8454)
  t145 = (v8484 * v8444)
  t146 = (v8611 * v8613)
  t147 = (v8613 + v8619)
  t148 = (v8621 + v8582)
  t149 = (v8615 - v8645)
  t150 = (v8657 * v8665)
  t151 = (v8629 - v8645)
  t152 = (v8671 - v8667)
  t153 = (v8645 + v8576)
  t154 = (v8702 + v8667)
  t155 = (v8718 + v8710)
  t156 = (v8720 + v8698)
  t157 = zext<?>(v9088)
  t158 = (v9335 * v8764)
  t159 = (v9343 + v9329)
  t160 = (v9355 - v9347)
  t161 = (v9365 + v9357)
  t162 = (v9367 + v5482)
  t163 = (v9396 * v8764)
  t164 = (v9408 - v9404)
  t165 = (v9404 + v9394)
  t166 = (v8814 - v9347)
  t167 = (v9452 + v9385)
  t168 = (v9488 - v9472)
  t169 = (v9510 + v9502)
  t170 = (v9528 + v9520)
  t171 = (v9563 * v8764)
  t172 = (v9569 + v9565)
  t173 = (v9565 + v9436)
  t174 = (v9599 + v9591)
  t175 = (v9609 * v8764)
  t176 = (v9623 + v9615)
  t177 = (v9656 + v9418)
  t178 = (v9428 + v5017)
  t179 = (v9738 * v8764)
  t180 = (v9728 - v9746)
  t181 = (v9758 + v9750)
  t182 = (v9750 - v9768)
  t183 = (v9780 + v9772)
  t184 = (v9802 + v9794)
  t185 = (v9824 + v9816)
  t186 = (v9838 + v9746)
  t187 = (v9846 + v9768)
  t188 = (v9878 + v7171)
  t189 = (v9894 + v9886)
  t190 = (v10122 * v10120)
  t191 = (v10128 >> 0x20)
  t192 = (v10137 >> 0x3c)
  t193 = (v10130 >> (zext<64>(extract<7:0>(v10139)) & 0x3f))
  t194 = (v11130 - v10969)
  t195 = (v11770 + v11761)
  t196 = (v11778 - v11666)
  t197 = (v11786 - v11695)
  t198 = (v11802 + v11794)
  t199 = -(v11812)
  t200 = (v11862 + v11812)
  t201 = (v11916 + v10943)
  t202 = (v12247 - v10969)
  t203 = (v12255 - v12243)
  t204 = (v14421 * v14423)
  t205 = (v14413 ^ v14423)
  t206 = (v14474 - v14470)
  t207 = (v14438 - v14470)
  t208 = (v14604 - v14602)
  t209 = (v14666 ^ v11221)
  t210 = (v14674 - v14681)
  t211 = (v14697 * v14681)
  t212 = (v14699 - v14691)
  t213 = (v14715 + v14681)
  t214 = -(v14715)
  t215 = (v14735 - v14725)
  t216 = (v14747 + v14737)
  t217 = (v14723 + v14772)
  t218 = (v14727 - v14772)
  t219 = (v14754 - v14772)
  t220 = (v14824 + v14816)
  t221 = (v14925 - v14887)
  t222 = (v14927 - v14915)
  t223 = (v15055 - v15053)
  t224 = (v15088 * v15090)
  t225 = (v15112 - v15108)
  t226 = (v15098 - v15108)
  t227 = (v15176 + v15144)
  t228 = (v15266 - v15258)
  t229 = (v15268 - v15316)
  t230 = (v14429 - v15258)
  t231 = (v15342 - v15312)
  t232 = zext<?>(v15625)
  t233 = (v15628 - v15626)
  t234 = (v15638 + v15626)
  t235 = -(v15642)
  t236 = (v15282 - v15642)
  t237 = (v15680 + v15688)
  t238 = (v15720 + v15742)
  t239 = (v15722 - v15742)
  t240 = (v15738 - v15742)
  t241 = (v16485 * v16483)
  t242 = (v16491 >> 0x20)
  t243 = (v16500 >> 0x3c)
  t244 = (v16493 >> (zext<64>(extract<7:0>(v16502)) & 0x3f))
  t245 = (v16487 ^ v16509)
  t246 = (v16547 * v16483)
  t247 = (v16554 ^ v16321)
  t248 = (v16609 * v16558)
  t249 = (v16615 ^ v16611)
  t250 = zext<?>(v16637)
  t251 = (v16647 * v16558)
  t252 = (v16653 ^ v16649)
  t253 = (((~(v16702) & ~(v16706)) == 1) ? v16655 : v16698)
  t254 = (v16710 * v16558)
  t255 = (v16716 ^ v16321)
  t256 = (v16729 ^ v16712)
  t257 = (v16743 * v16558)
  t258 = (v16749 - v16745)
  t259 = extract<63:56>(v2059)
  t260 = extract<55:48>(v2059)
  t261 = extract<47:40>(v2059)
  t262 = extract<39:32>(v2059)
  t263 = extract<31:24>(v2059)
  t264 = extract<23:16>(v2059)
  t265 = extract<15:8>(v2059)
  t266 = extract<63:56>(v2050)
  t267 = extract<55:48>(v2050)
  t268 = extract<47:40>(v2050)
  t269 = extract<39:32>(v2050)
  t270 = extract<31:24>(v2050)
  t271 = extract<23:16>(v2050)
  t272 = extract<15:8>(v2050)
  t273 = extract<63:56>(v2056)
  t274 = extract<55:48>(v2056)
  t275 = extract<47:40>(v2056)
  t276 = extract<39:32>(v2056)
  t277 = extract<31:24>(v2056)
  t278 = extract<23:16>(v2056)
  t279 = extract<15:8>(v2056)
  t280 = extract<63:56>(v2048)
  t281 = extract<55:48>(v2048)
  t282 = extract<47:40>(v2048)
  t283 = extract<39:32>(v2048)
  t284 = extract<31:24>(v2048)
  t285 = extract<23:16>(v2048)
  t286 = extract<15:8>(v2048)
  t287 = extract<63:56>(v2049)
  t288 = extract<55:48>(v2049)
  t289 = extract<47:40>(v2049)
  t290 = extract<39:32>(v2049)
  t291 = extract<31:24>(v2049)
  t292 = extract<23:16>(v2049)
  t293 = extract<15:8>(v2049)
  t294 = extract<63:56>(v2055)
  t295 = extract<55:48>(v2055)
  t296 = extract<47:40>(v2055)
  t297 = extract<39:32>(v2055)
  t298 = extract<31:24>(v2055)
  t299 = extract<23:16>(v2055)
  t300 = extract<15:8>(v2055)
  t301 = extract<63:56>(v2054)
  t302 = extract<55:48>(v2054)
  t303 = extract<47:40>(v2054)
  t304 = extract<39:32>(v2054)
  t305 = extract<31:24>(v2054)
  t306 = extract<23:16>(v2054)
  t307 = extract<15:8>(v2054)
  t308 = extract<63:56>(v2051)
  t309 = extract<55:48>(v2051)
  t310 = extract<47:40>(v2051)
  t311 = extract<39:32>(v2051)
  t312 = extract<31:24>(v2051)
  t313 = extract<23:16>(v2051)
  t314 = extract<15:8>(v2051)
  t315 = extract<63:56>(v2247)
  t316 = extract<55:48>(v2247)
  t317 = extract<47:40>(v2247)
  t318 = extract<39:32>(v2247)
  t319 = extract<31:24>(v2247)
  t320 = extract<23:16>(v2247)
  t321 = extract<15:8>(v2247)
  t322 = extract<63:56>(v2058)
  t323 = extract<55:48>(v2058)
  t324 = extract<47:40>(v2058)
  t325 = extract<39:32>(v2058)
  t326 = extract<31:24>(v2058)
  t327 = extract<23:16>(v2058)
  t328 = extract<15:8>(v2058)
  t329 = extract<63:56>(v2053)
  t330 = extract<55:48>(v2053)
  t331 = extract<47:40>(v2053)
  t332 = extract<39:32>(v2053)
  t333 = extract<31:24>(v2053)
  t334 = extract<23:16>(v2053)
  t335 = extract<15:8>(v2053)
  t336 = extract<63:56>(v2057)
  t337 = extract<55:48>(v2057)
  t338 = extract<47:40>(v2057)
  t339 = extract<39:32>(v2057)
  t340 = extract<31:24>(v2057)
  t341 = extract<23:16>(v2057)
  t342 = extract<15:8>(v2057)
  t343 = extract<63:56>(v3385)
  t344 = extract<55:48>(v3385)
  t345 = extract<47:40>(v3385)
  t346 = extract<39:32>(v3385)
  t347 = extract<31:24>(v3385)
  t348 = extract<23:16>(v3385)
  t349 = extract<15:8>(v3385)
  t350 = extract<63:56>(v3398)
  t351 = extract<55:48>(v3398)
  t352 = extract<47:40>(v3398)
  t353 = extract<39:32>(v3398)
  t354 = extract<31:24>(v3398)
  t355 = extract<23:16>(v3398)
  t356 = extract<15:8>(v3398)
  t357 = extract<63:56>(v3424)
  t358 = extract<55:48>(v3424)
  t359 = extract<47:40>(v3424)
  t360 = extract<39:32>(v3424)
  t361 = extract<31:24>(v3424)
  t362 = extract<23:16>(v3424)
  t363 = extract<15:8>(v3424)
  t364 = extract<63:56>(v3437)
  t365 = extract<55:48>(v3437)
  t366 = extract<47:40>(v3437)
  t367 = extract<39:32>(v3437)
  t368 = extract<31:24>(v3437)
  t369 = extract<23:16>(v3437)
  t370 = extract<15:8>(v3437)
  t371 = extract<63:56>(v3463)
  t372 = extract<55:48>(v3463)
  t373 = extract<47:40>(v3463)
  t374 = extract<39:32>(v3463)
  t375 = extract<31:24>(v3463)
  t376 = extract<23:16>(v3463)
  t377 = extract<15:8>(v3463)
  t378 = extract<63:56>(v3476)
  t379 = extract<55:48>(v3476)
  t380 = extract<47:40>(v3476)
  t381 = extract<39:32>(v3476)
  t382 = extract<31:24>(v3476)
  t383 = extract<23:16>(v3476)
  t384 = extract<15:8>(v3476)
  t385 = extract<63:56>(v3489)
  t386 = extract<55:48>(v3489)
  t387 = extract<47:40>(v3489)
  t388 = extract<39:32>(v3489)
  t389 = extract<31:24>(v3489)
  t390 = extract<23:16>(v3489)
  t391 = extract<15:8>(v3489)
  t392 = extract<63:56>(v3502)
  t393 = extract<55:48>(v3502)
  t394 = extract<47:40>(v3502)
  t395 = extract<39:32>(v3502)
  t396 = extract<31:24>(v3502)
  t397 = extract<23:16>(v3502)
  t398 = extract<15:8>(v3502)
  t399 = extract<63:56>(v3515)
  t400 = extract<55:48>(v3515)
  t401 = extract<47:40>(v3515)
  t402 = extract<39:32>(v3515)
  t403 = extract<31:24>(v3515)
  t404 = extract<23:16>(v3515)
  t405 = extract<15:8>(v3515)
  t406 = extract<63:56>(v4094)
  t407 = extract<55:48>(v4094)
  t408 = extract<47:40>(v4094)
  t409 = extract<39:32>(v4094)
  t410 = extract<31:24>(v4094)
  t411 = extract<23:16>(v4094)
  t412 = extract<15:8>(v4094)
  t413 = extract<63:56>(v4164)
  t414 = extract<55:48>(v4164)
  t415 = extract<47:40>(v4164)
  t416 = extract<39:32>(v4164)
  t417 = extract<31:24>(v4164)
  t418 = extract<23:16>(v4164)
  t419 = extract<15:8>(v4164)
  t420 = extract<63:56>(v4397)
  t421 = extract<55:48>(v4397)
  t422 = extract<47:40>(v4397)
  t423 = extract<39:32>(v4397)
  t424 = extract<31:24>(v4397)
  t425 = extract<23:16>(v4397)
  t426 = extract<15:8>(v4397)
  t427 = extract<63:56>(v5017)
  t428 = extract<55:48>(v5017)
  t429 = extract<47:40>(v5017)
  t430 = extract<39:32>(v5017)
  t431 = extract<31:24>(v5017)
  t432 = extract<23:16>(v5017)
  t433 = extract<15:8>(v5017)
  t434 = (extract<31:0>(v4962) & 0x1)
  t435 = extract<63:56>(v5064)
  t436 = extract<55:48>(v5064)
  t437 = extract<47:40>(v5064)
  t438 = extract<39:32>(v5064)
  t439 = extract<31:24>(v5063)
  t440 = extract<23:16>(v5063)
  t441 = extract<15:8>(v5063)
  t442 = extract<63:56>(v5319)
  t443 = extract<55:48>(v5319)
  t444 = extract<47:40>(v5319)
  t445 = extract<39:32>(v5319)
  t446 = extract<31:24>(v5319)
  t447 = extract<23:16>(v5319)
  t448 = extract<15:8>(v5319)
  t449 = extract<63:56>(v5623)
  t450 = extract<55:48>(v5623)
  t451 = extract<47:40>(v5623)
  t452 = extract<39:32>(v5623)
  t453 = extract<31:24>(v5623)
  t454 = extract<23:16>(v5623)
  t455 = extract<15:8>(v5623)
  t456 = extract<63:56>(v5885)
  t457 = extract<55:48>(v5885)
  t458 = extract<47:40>(v5885)
  t459 = extract<39:32>(v5885)
  t460 = extract<31:24>(v5885)
  t461 = extract<23:16>(v5885)
  t462 = extract<15:8>(v5885)
  t463 = extract<63:56>(v7171)
  t464 = extract<55:48>(v7171)
  t465 = extract<47:40>(v7171)
  t466 = extract<39:32>(v7171)
  t467 = extract<31:24>(v7171)
  t468 = extract<23:16>(v7171)
  t469 = extract<15:8>(v7171)
  t470 = (((v4716 == 0) ? 0x1 : 0x0) | (((v4824 == 0) ? 0x1 : 0x0) | v4938))
  t471 = zext<?>(v7253)
  t472 = (v7254 & 0x1)
  t473 = extract<63:56>(v7267)
  t474 = extract<55:48>(v7267)
  t475 = extract<47:40>(v7267)
  t476 = extract<39:32>(v7267)
  t477 = extract<31:24>(v7267)
  t478 = extract<23:16>(v7267)
  t479 = extract<15:8>(v7267)
  t480 = extract<63:56>(v7179)
  t481 = extract<55:48>(v7179)
  t482 = extract<47:40>(v7179)
  t483 = extract<39:32>(v7179)
  t484 = extract<31:24>(v7179)
  t485 = extract<23:16>(v7179)
  t486 = extract<15:8>(v7179)
  t487 = extract<63:56>(v7440)
  t488 = extract<55:48>(v7440)
  t489 = extract<47:40>(v7440)
  t490 = extract<39:32>(v7440)
  t491 = extract<31:24>(v7440)
  t492 = extract<23:16>(v7440)
  t493 = extract<15:8>(v7440)
  t494 = extract<63:56>(v7723)
  t495 = extract<55:48>(v7723)
  t496 = extract<47:40>(v7723)
  t497 = extract<39:32>(v7723)
  t498 = extract<31:24>(v7723)
  t499 = extract<23:16>(v7723)
  t500 = extract<15:8>(v7723)
  t501 = extract<63:56>(v7992)
  t502 = extract<55:48>(v7992)
  t503 = extract<47:40>(v7992)
  t504 = extract<39:32>(v7992)
  t505 = extract<31:24>(v7992)
  t506 = extract<23:16>(v7992)
  t507 = extract<15:8>(v7992)
  t508 = extract<63:56>(v8190)
  t509 = extract<55:48>(v8190)
  t510 = extract<47:40>(v8190)
  t511 = extract<39:32>(v8190)
  t512 = extract<31:24>(v8190)
  t513 = extract<23:16>(v8190)
  t514 = extract<15:8>(v8190)
  t515 = extract<63:56>(v8254)
  t516 = extract<55:48>(v8254)
  t517 = extract<47:40>(v8254)
  t518 = extract<39:32>(v8254)
  t519 = extract<31:24>(v8254)
  t520 = extract<23:16>(v8254)
  t521 = extract<15:8>(v8254)
  t522 = extract<63:56>(v8416)
  t523 = extract<55:48>(v8416)
  t524 = extract<47:40>(v8416)
  t525 = extract<39:32>(v8416)
  t526 = extract<31:24>(v8416)
  t527 = extract<23:16>(v8416)
  t528 = extract<15:8>(v8416)
  t529 = extract<63:56>(v8728)
  t530 = extract<55:48>(v8728)
  t531 = extract<47:40>(v8728)
  t532 = extract<39:32>(v8728)
  t533 = extract<31:24>(v8728)
  t534 = extract<23:16>(v8728)
  t535 = extract<15:8>(v8728)
  t536 = extract<63:56>(v8495)
  t537 = extract<55:48>(v8495)
  t538 = extract<47:40>(v8495)
  t539 = extract<39:32>(v8495)
  t540 = extract<31:24>(v8495)
  t541 = extract<23:16>(v8495)
  t542 = extract<15:8>(v8495)
  t543 = (0x1 | v5063)
  t544 = extract<63:56>(v9544)
  t545 = extract<55:48>(v9544)
  t546 = extract<47:40>(v9544)
  t547 = extract<39:32>(v9544)
  t548 = extract<31:24>(v9544)
  t549 = extract<23:16>(v9544)
  t550 = extract<15:8>(v9544)
  t551 = extract<63:56>(v9637)
  t552 = extract<55:48>(v9637)
  t553 = extract<47:40>(v9637)
  t554 = extract<39:32>(v9637)
  t555 = extract<31:24>(v9637)
  t556 = extract<23:16>(v9637)
  t557 = extract<15:8>(v9637)
  t558 = extract<63:56>(v9670)
  t559 = extract<55:48>(v9670)
  t560 = extract<47:40>(v9670)
  t561 = extract<39:32>(v9670)
  t562 = extract<31:24>(v9670)
  t563 = extract<23:16>(v9670)
  t564 = extract<15:8>(v9670)
  t565 = extract<63:56>(v9689)
  t566 = extract<55:48>(v9689)
  t567 = extract<47:40>(v9689)
  t568 = extract<39:32>(v9689)
  t569 = extract<31:24>(v9689)
  t570 = extract<23:16>(v9689)
  t571 = extract<15:8>(v9689)
  t572 = extract<63:56>(v9952)
  t573 = extract<55:48>(v9952)
  t574 = extract<47:40>(v9952)
  t575 = extract<39:32>(v9952)
  t576 = extract<31:24>(v9952)
  t577 = extract<23:16>(v9952)
  t578 = extract<15:8>(v9952)
  t579 = extract<63:56>(v9956)
  t580 = extract<55:48>(v9956)
  t581 = extract<47:40>(v9956)
  t582 = extract<39:32>(v9956)
  t583 = extract<31:24>(v9956)
  t584 = extract<23:16>(v9956)
  t585 = extract<15:8>(v9956)
  t586 = extract<63:56>(v9976)
  t587 = extract<55:48>(v9976)
  t588 = extract<47:40>(v9976)
  t589 = extract<39:32>(v9976)
  t590 = extract<31:24>(v9976)
  t591 = extract<23:16>(v9976)
  t592 = extract<15:8>(v9976)
  t593 = extract<63:56>(v9972)
  t594 = extract<55:48>(v9972)
  t595 = extract<47:40>(v9972)
  t596 = extract<39:32>(v9972)
  t597 = extract<31:24>(v9972)
  t598 = extract<23:16>(v9972)
  t599 = extract<15:8>(v9972)
  t600 = extract<63:56>(v9930)
  t601 = extract<55:48>(v9930)
  t602 = extract<47:40>(v9930)
  t603 = extract<39:32>(v9930)
  t604 = extract<31:24>(v9930)
  t605 = extract<23:16>(v9930)
  t606 = extract<15:8>(v9930)
  t607 = extract<63:56>(v9986)
  t608 = extract<55:48>(v9986)
  t609 = extract<47:40>(v9986)
  t610 = extract<39:32>(v9986)
  t611 = extract<31:24>(v9986)
  t612 = extract<23:16>(v9986)
  t613 = extract<15:8>(v9986)
  t614 = extract<63:56>(v9964)
  t615 = extract<55:48>(v9964)
  t616 = extract<47:40>(v9964)
  t617 = extract<39:32>(v9964)
  t618 = extract<31:24>(v9964)
  t619 = extract<23:16>(v9964)
  t620 = extract<15:8>(v9964)
  t621 = extract<63:56>(v10176)
  t622 = extract<55:48>(v10176)
  t623 = extract<47:40>(v10176)
  t624 = extract<39:32>(v10176)
  t625 = extract<31:24>(v10176)
  t626 = extract<23:16>(v10176)
  t627 = extract<15:8>(v10176)
  t628 = extract<63:56>(v10146)
  t629 = extract<55:48>(v10146)
  t630 = extract<47:40>(v10146)
  t631 = extract<39:32>(v10146)
  t632 = extract<31:24>(v10146)
  t633 = extract<23:16>(v10146)
  t634 = extract<15:8>(v10146)
  t635 = extract<63:56>(v10170)
  t636 = extract<55:48>(v10170)
  t637 = extract<47:40>(v10170)
  t638 = extract<39:32>(v10170)
  t639 = extract<31:24>(v10170)
  t640 = extract<23:16>(v10170)
  t641 = extract<15:8>(v10170)
  t642 = extract<63:56>(v10139)
  t643 = extract<55:48>(v10139)
  t644 = extract<47:40>(v10139)
  t645 = extract<39:32>(v10139)
  t646 = extract<31:24>(v10139)
  t647 = extract<23:16>(v10139)
  t648 = extract<15:8>(v10139)
  t649 = extract<63:56>(v10191)
  t650 = extract<55:48>(v10191)
  t651 = extract<47:40>(v10191)
  t652 = extract<39:32>(v10191)
  t653 = extract<31:24>(v10191)
  t654 = extract<23:16>(v10191)
  t655 = extract<15:8>(v10191)
  t656 = extract<63:56>(v10188)
  t657 = extract<55:48>(v10188)
  t658 = extract<47:40>(v10188)
  t659 = extract<39:32>(v10188)
  t660 = extract<31:24>(v10188)
  t661 = extract<23:16>(v10188)
  t662 = extract<15:8>(v10188)
  t663 = extract<63:56>(v9958)
  t664 = extract<55:48>(v9958)
  t665 = extract<47:40>(v9958)
  t666 = extract<39:32>(v9958)
  t667 = extract<31:24>(v9958)
  t668 = extract<23:16>(v9958)
  t669 = extract<15:8>(v9958)
  t670 = extract<63:56>(v10383)
  t671 = extract<55:48>(v10383)
  t672 = extract<47:40>(v10383)
  t673 = extract<39:32>(v10383)
  t674 = extract<31:24>(v10383)
  t675 = extract<23:16>(v10383)
  t676 = extract<15:8>(v10383)
  t677 = extract<63:56>(v10179)
  t678 = extract<55:48>(v10179)
  t679 = extract<47:40>(v10179)
  t680 = extract<39:32>(v10179)
  t681 = extract<31:24>(v10179)
  t682 = extract<23:16>(v10179)
  t683 = extract<15:8>(v10179)
  t684 = extract<63:56>(v10185)
  t685 = extract<55:48>(v10185)
  t686 = extract<47:40>(v10185)
  t687 = extract<39:32>(v10185)
  t688 = extract<31:24>(v10185)
  t689 = extract<23:16>(v10185)
  t690 = extract<15:8>(v10185)
  t691 = extract<63:56>(v10173)
  t692 = extract<55:48>(v10173)
  t693 = extract<47:40>(v10173)
  t694 = extract<39:32>(v10173)
  t695 = extract<31:24>(v10173)
  t696 = extract<23:16>(v10173)
  t697 = extract<15:8>(v10173)
  t698 = extract<63:56>(v10943)
  t699 = extract<55:48>(v10943)
  t700 = extract<47:40>(v10943)
  t701 = extract<39:32>(v10943)
  t702 = extract<31:24>(v10943)
  t703 = extract<23:16>(v10943)
  t704 = extract<15:8>(v10943)
  t705 = extract<63:56>(v10956)
  t706 = extract<55:48>(v10956)
  t707 = extract<47:40>(v10956)
  t708 = extract<39:32>(v10956)
  t709 = extract<31:24>(v10956)
  t710 = extract<23:16>(v10956)
  t711 = extract<15:8>(v10956)
  t712 = extract<63:56>(v11078)
  t713 = extract<55:48>(v11078)
  t714 = extract<47:40>(v11078)
  t715 = extract<39:32>(v11078)
  t716 = extract<31:24>(v11078)
  t717 = extract<23:16>(v11078)
  t718 = extract<15:8>(v11078)
  t719 = extract<63:56>(v11104)
  t720 = extract<55:48>(v11104)
  t721 = extract<47:40>(v11104)
  t722 = extract<39:32>(v11104)
  t723 = extract<31:24>(v11104)
  t724 = extract<23:16>(v11104)
  t725 = extract<15:8>(v11104)
  t726 = extract<63:56>(v11117)
  t727 = extract<55:48>(v11117)
  t728 = extract<47:40>(v11117)
  t729 = extract<39:32>(v11117)
  t730 = extract<31:24>(v11117)
  t731 = extract<23:16>(v11117)
  t732 = extract<15:8>(v11117)
  t733 = extract<63:56>(v11130)
  t734 = extract<55:48>(v11130)
  t735 = extract<47:40>(v11130)
  t736 = extract<39:32>(v11130)
  t737 = extract<31:24>(v11130)
  t738 = extract<23:16>(v11130)
  t739 = extract<15:8>(v11130)
  t740 = extract<63:56>(v11156)
  t741 = extract<55:48>(v11156)
  t742 = extract<47:40>(v11156)
  t743 = extract<39:32>(v11156)
  t744 = extract<31:24>(v11156)
  t745 = extract<23:16>(v11156)
  t746 = extract<15:8>(v11156)
  t747 = extract<63:56>(v11169)
  t748 = extract<55:48>(v11169)
  t749 = extract<47:40>(v11169)
  t750 = extract<39:32>(v11169)
  t751 = extract<31:24>(v11169)
  t752 = extract<23:16>(v11169)
  t753 = extract<15:8>(v11169)
  t754 = extract<63:56>(v11221)
  t755 = extract<55:48>(v11221)
  t756 = extract<47:40>(v11221)
  t757 = extract<39:32>(v11221)
  t758 = extract<31:24>(v11221)
  t759 = extract<23:16>(v11221)
  t760 = extract<15:8>(v11221)
  t761 = extract<63:56>(v14550)
  t762 = extract<55:48>(v14550)
  t763 = extract<47:40>(v14550)
  t764 = extract<39:32>(v14550)
  t765 = extract<31:24>(v14550)
  t766 = extract<23:16>(v14550)
  t767 = extract<15:8>(v14550)
  t768 = extract<63:56>(v14634)
  t769 = extract<55:48>(v14634)
  t770 = extract<47:40>(v14634)
  t771 = extract<39:32>(v14634)
  t772 = extract<31:24>(v14634)
  t773 = extract<23:16>(v14634)
  t774 = extract<15:8>(v14634)
  t775 = extract<63:56>(v14840)
  t776 = extract<55:48>(v14840)
  t777 = extract<47:40>(v14840)
  t778 = extract<39:32>(v14840)
  t779 = extract<31:24>(v14840)
  t780 = extract<23:16>(v14840)
  t781 = extract<15:8>(v14840)
  t782 = extract<63:56>(v15034)
  t783 = extract<55:48>(v15034)
  t784 = extract<47:40>(v15034)
  t785 = extract<39:32>(v15034)
  t786 = extract<31:24>(v15034)
  t787 = extract<23:16>(v15034)
  t788 = extract<15:8>(v15034)
  t789 = extract<63:56>(v15069)
  t790 = extract<55:48>(v15069)
  t791 = extract<47:40>(v15069)
  t792 = extract<39:32>(v15069)
  t793 = extract<31:24>(v15069)
  t794 = extract<23:16>(v15069)
  t795 = extract<15:8>(v15069)
  t796 = extract<63:56>(v15180)
  t797 = extract<55:48>(v15180)
  t798 = extract<47:40>(v15180)
  t799 = extract<39:32>(v15180)
  t800 = extract<31:24>(v15180)
  t801 = extract<23:16>(v15180)
  t802 = extract<15:8>(v15180)
  t803 = extract<63:56>(v15417)
  t804 = extract<55:48>(v15417)
  t805 = extract<47:40>(v15417)
  t806 = extract<39:32>(v15417)
  t807 = extract<31:24>(v15417)
  t808 = extract<23:16>(v15417)
  t809 = extract<15:8>(v15417)
  t810 = extract<31:0>(v11130)
  t811 = extract<63:56>(v15796)
  t812 = extract<55:48>(v15796)
  t813 = extract<47:40>(v15796)
  t814 = extract<39:32>(v15796)
  t815 = extract<31:24>(v15796)
  t816 = extract<23:16>(v15796)
  t817 = extract<15:8>(v15796)
  t818 = extract<63:56>(v15831)
  t819 = extract<55:48>(v15831)
  t820 = extract<47:40>(v15831)
  t821 = extract<39:32>(v15831)
  t822 = extract<31:24>(v15831)
  t823 = extract<23:16>(v15831)
  t824 = extract<15:8>(v15831)
  t825 = extract<63:56>(v16315)
  t826 = extract<55:48>(v16315)
  t827 = extract<47:40>(v16315)
  t828 = extract<39:32>(v16315)
  t829 = extract<31:24>(v16315)
  t830 = extract<23:16>(v16315)
  t831 = extract<15:8>(v16315)
  t832 = extract<63:56>(v16319)
  t833 = extract<55:48>(v16319)
  t834 = extract<47:40>(v16319)
  t835 = extract<39:32>(v16319)
  t836 = extract<31:24>(v16319)
  t837 = extract<23:16>(v16319)
  t838 = extract<15:8>(v16319)
  t839 = extract<63:56>(v16339)
  t840 = extract<55:48>(v16339)
  t841 = extract<47:40>(v16339)
  t842 = extract<39:32>(v16339)
  t843 = extract<31:24>(v16339)
  t844 = extract<23:16>(v16339)
  t845 = extract<15:8>(v16339)
  t846 = extract<63:56>(v16293)
  t847 = extract<55:48>(v16293)
  t848 = extract<47:40>(v16293)
  t849 = extract<39:32>(v16293)
  t850 = extract<31:24>(v16293)
  t851 = extract<23:16>(v16293)
  t852 = extract<15:8>(v16293)
  t853 = extract<63:56>(v16349)
  t854 = extract<55:48>(v16349)
  t855 = extract<47:40>(v16349)
  t856 = extract<39:32>(v16349)
  t857 = extract<31:24>(v16349)
  t858 = extract<23:16>(v16349)
  t859 = extract<15:8>(v16349)
  t860 = extract<63:56>(v16327)
  t861 = extract<55:48>(v16327)
  t862 = extract<47:40>(v16327)
  t863 = extract<39:32>(v16327)
  t864 = extract<31:24>(v16327)
  t865 = extract<23:16>(v16327)
  t866 = extract<15:8>(v16327)
  t867 = extract<63:56>(v16475)
  t868 = extract<55:48>(v16475)
  t869 = extract<47:40>(v16475)
  t870 = extract<39:32>(v16475)
  t871 = extract<31:24>(v16475)
  t872 = extract<23:16>(v16475)
  t873 = extract<15:8>(v16475)
  t874 = extract<31:0>(v16617)
  t875 = -(v16664)
  t876 = extract<63:56>(v16321)
  t877 = extract<55:48>(v16321)
  t878 = extract<47:40>(v16321)
  t879 = extract<39:32>(v16321)
  t880 = extract<31:24>(v16321)
  t881 = extract<23:16>(v16321)
  t882 = extract<15:8>(v16321)
  t883 = extract<7:0>(v16745)
  t884 = (0x2 * extract<7:0>(v16745))
  t885 = (0x3 * extract<7:0>(v16745))
  t886 = (0x4 * extract<7:0>(v16745))
  t887 = (0x5 * extract<7:0>(v16745))
  t888 = (0x6 * extract<7:0>(v16745))
  t889 = (0x7 * extract<7:0>(v16745))
  t890 = (0x8 * extract<7:0>(v16745))
  t891 = (0x9 * extract<7:0>(v16745))
  t892 = (0xa * extract<7:0>(v16745))
  t893 = (0xb * extract<7:0>(v16745))
  t894 = (0xc * extract<7:0>(v16745))
  t895 = (0xd * extract<7:0>(v16745))
  t896 = (0xe * extract<7:0>(v16745))
  t897 = (0xf * extract<7:0>(v16745))
  t898 = (0x10 * extract<7:0>(v16745))
  t899 = (0x11 * extract<7:0>(v16745))
  t900 = (0x12 * extract<7:0>(v16745))
  t901 = (0x13 * extract<7:0>(v16745))
  t902 = (0x14 * extract<7:0>(v16745))
  t903 = (0x15 * extract<7:0>(v16745))
  t904 = (0x16 * extract<7:0>(v16745))
  t905 = (0x17 * extract<7:0>(v16745))
  t906 = (0x18 * extract<7:0>(v16745))
  t907 = (0x19 * extract<7:0>(v16745))
  t908 = (0x1a * extract<7:0>(v16745))
  t909 = (0x1b * extract<7:0>(v16745))
  t910 = (0x1c * extract<7:0>(v16745))
  t911 = (0x1d * extract<7:0>(v16745))
  t912 = (0x1e * extract<7:0>(v16745))
  t913 = (0x1f * extract<7:0>(v16745))
  t914 = (0x20 * extract<7:0>(v16745))
  t915 = (0x21 * extract<7:0>(v16745))
  t916 = (0x22 * extract<7:0>(v16745))
  t917 = (0x23 * extract<7:0>(v16745))
  t918 = (0x24 * extract<7:0>(v16745))
  t919 = (0x25 * extract<7:0>(v16745))
  t920 = (0x26 * extract<7:0>(v16745))
  t921 = (0x27 * extract<7:0>(v16745))
  t922 = (0x28 * extract<7:0>(v16745))
  t923 = (0x29 * extract<7:0>(v16745))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x18171c827: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180512950: mov rbp, rsp
    rbp = v2770;

    // 0x180512962: mov rdx, qword ptr [r12 + 0x198]
    rdx = v2731;

    // 0x1805129a3: mov r9, rcx
    r9 = v2843;

    // 0x1805129a6: mov rbx, rcx
    rbx = v2843;

    // 0x1805129ad: imul r9, rax
    r9 = v2847;

    // 0x180512a03: mov r11, qword ptr [r12 + 0x170]
    r11 = v2411;

    // 0x180512a0b: imul rcx, rbx
    rcx = v2971;

    // 0x180512a1f: mov rsi, r11
    rsi = v2979;

    // 0x180512a22: xor rsi, rax
    rsi = v3001;

    // 0x180512a29: mov rcx, rsi
    rcx = v3012;

    // 0x180512a30: mov rdi, rsi
    rdi = v3012;

    // 0x180512a3d: mov r8, rdi
    r8 = v3041;

    // 0x180512a4a: mov rdi, r11
    rdi = v2979;

    // 0x180512a4d: mov r15, r11
    r15 = v2979;

    // 0x180512a50: xor rdi, rsi
    rdi = v3050;

    // 0x180512a57: mov rcx, rdi
    rcx = v3063;

    // 0x180512a5e: mov r14, rdi
    r14 = v3063;

    // 0x180512aac: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2398;

    // 0x180512ad2: mov rdx, r8
    rdx = v3092;

    // 0x180512afb: mov r14, r15
    r14 = v3054;

    // 0x180512afe: mov r8, r15
    r8 = v3054;

    // 0x180512b08: xor r14, rdi
    r14 = v3239;

    // 0x180512b0f: mov rcx, r14
    rcx = v3263;

    // 0x180512b16: mov r15, r14
    r15 = v3263;

    // 0x180512b2a: mov r14, rdx
    r14 = v3201;

    // 0x180512b4c: or rcx, rbx
    rcx = v3219;

    // 0x180512b62: mov rcx, qword ptr [r12]
    rcx = v2710;

    // 0x180512b6d: mov rcx, qword ptr [r12 + 8]
    rcx = v2059;

    // 0x180512b76: mov rcx, qword ptr [r12 + 0x38]
    rcx = v2050;

    // 0x180512b82: mov rcx, qword ptr [r12 + 0x50]
    rcx = v2234;

    // 0x180512b8e: mov rcx, qword ptr [r12 + 0x78]
    rcx = v2048;

    // 0x180512b9a: mov rcx, qword ptr [r12 + 0x80]
    rcx = v2049;

    // 0x180512bb8: mov rcx, qword ptr [r12 + 0xb8]
    rcx = v2054;

    // 0x180512bc7: mov rcx, qword ptr [r12 + 0xc8]
    rcx = v2051;

    // 0x180512bd6: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2247;

    // 0x180512be5: mov rcx, qword ptr [r12 + 0x120]
    rcx = v2058;

    // 0x180512bf4: mov rcx, qword ptr [r12 + 0x138]
    rcx = v2053;

    // 0x180512c30: mov rcx, qword ptr [rbp - 0x18]
    rcx = v2792;

    // 0x180512c47: xor r8, r9
    r8 = v3590;

    // 0x180512c4e: mov rcx, r8
    rcx = v3599;

    // 0x180512c55: mov r15, r8
    r15 = v3599;

    // 0x180512ca1: imul rdi, r14
    rdi = v3700;

    // 0x180512cac: mov rdx, r8
    rdx = v3706;

    // 0x180512caf: mov r13, qword ptr [rbp - 0xa8]
    r13 = v3168;

    // 0x180512cc5: mov rcx, qword ptr [rbp - 0x60]
    rcx = v2843;

    // 0x180512cc9: imul r11, rcx
    r11 = v3728;

    // 0x180512cda: mov r15, qword ptr [rbp - 0x50]
    r15 = v2794;

    // 0x180512cf2: imul r10, r14
    r10 = v3787;

    // 0x180512d02: imul rdi, rcx
    rdi = v3801;

    // 0x180512d27: imul r11, r14
    r11 = v3856;

    // 0x180512d3b: mov r11, rcx
    r11 = v3752;

    // 0x180512d3e: imul rdi, rcx
    rdi = v3881;

    // 0x180512d77: mov rcx, r15
    rcx = v3768;

    // 0x180512d7a: mov r15, qword ptr [rbp - 0xb0]
    r15 = v3489;

    // 0x180512d81: sub r15, r8
    r15 = t1;

    // 0x180512d84: add rdi, r15
    rdi = t2;

    // 0x180512d98: add r12, rdi
    r12 = t3;

    // 0x180512d9b: imul r12, r11
    r12 = v3999;

    // 0x180512dcd: mov rdi, r15
    rdi = v3970;

    // 0x180512dd0: sub rdi, r12
    rdi = t4;

    // 0x180512dd3: add r8, r12
    r8 = t5;

    // 0x180512dd6: add r13, rdi
    r13 = t6;

    // 0x180512dd9: mov r12, rdi
    r12 = v4051;

    // 0x180512ddc: imul r13, r11
    r13 = v4067;

    // 0x180512de0: mov rbx, r11
    rbx = v4028;

    // 0x180512dea: add r8, r13
    r8 = t7;

    // 0x180512e1a: sub r12, r13
    r12 = t8;

    // 0x180512e3e: imul rsi, r14
    rsi = v4202;

    // 0x180512e4f: mov rax, rcx
    rax = v3966;

    // 0x180512e66: mov r14, qword ptr [rbp - 0x60]
    r14 = v2843;

    // 0x180512e6a: imul r12, r14
    r12 = v4237;

    // 0x180512e7b: mov rdi, rax
    rdi = v4223;

    // 0x180512e94: imul rax, rbx
    rax = v4280;

    // 0x180512ebf: add r8, rdx
    r8 = v4350;

    // 0x180512ec6: mov rcx, qword ptr [rbp - 0x100]
    rcx = v3502;

    // 0x180512ecd: mov rax, qword ptr [rbp - 0x18]
    rax = v2792;

    // 0x180512ed1: sub rcx, rax
    rcx = t9;

    // 0x180512ed4: imul rcx, r14
    rcx = v4385;

    // 0x180512ed8: add rcx, rax
    rcx = t10;

    // 0x180512eec: mov r14, rdi
    r14 = v4260;

    // 0x180512eef: add rax, r15
    rax = t11;

    // 0x180512efc: mov rsi, qword ptr [rbp - 0xf0]
    rsi = v3054;

    // 0x180512f03: xor rsi, rdx
    rsi = v4435;

    // 0x180512f0a: mov rcx, rsi
    rcx = v4446;

    // 0x180512f11: mov r8, rsi
    r8 = v4446;

    // 0x180512f25: add rcx, rax
    rcx = t12;

    // 0x180512f28: mov r15, rcx
    r15 = v4477;

    // 0x180512f36: mov rdi, r8
    rdi = v4498;

    // 0x180512f4a: mov r13, qword ptr [rbp - 0x20]
    r13 = v3385;

    // 0x180512f4e: mov rdx, r13
    rdx = v4520;

    // 0x180512f51: xor rdx, rax
    rdx = t13;

    // 0x180512f54: imul rdx, rax
    rdx = t14;

    // 0x180512f58: mov rcx, rdx
    rcx = v4531;

    // 0x180512f5b: shr rcx, 0x3c
    rcx = t15;

    // 0x180512f5f: mov r12, rdx
    r12 = v4531;

    // 0x180512f62: shr r12, 0x20
    r12 = t16;

    // 0x180512f66: shr r12, cl
    r12 = t17;

    // 0x180512f73: mov r11, r13
    r11 = v4520;

    // 0x180512f76: xor r11, rsi
    r11 = t18;

    // 0x180512f79: imul r11, rsi
    r11 = t19;

    // 0x180512f7d: mov rcx, r11
    rcx = v4571;

    // 0x180512f80: shr rcx, 0x3c
    rcx = t20;

    // 0x180512f84: mov r8, r11
    r8 = v4571;

    // 0x180512f87: shr r8, 0x20
    r8 = t21;

    // 0x180512f8b: shr r8, cl
    r8 = t22;

    // 0x180512f8e: xor r12, rdx
    r12 = t23;

    // 0x180512f91: imul r12, rax
    r12 = t24;

    // 0x180512f95: xor r8, r11
    r8 = t25;

    // 0x180512f98: imul r8, rsi
    r8 = t26;

    // 0x180512f9c: mov rax, qword ptr [rbp - 0x98]
    rax = v4130;

    // 0x180512fa3: mov rbx, qword ptr [rbp - 0x40]
    rbx = v4164;

    // 0x180512fc3: imul rax, qword ptr [rbp - 0x58]
    rax = v4647;

    // 0x180512fcb: mov rdi, qword ptr [rbp - 0x60]
    rdi = v2843;

    // 0x180512fe5: imul rdx, rcx
    rdx = v4683;

    // 0x180512fe9: xor r12, r8
    r12 = t27;

    // 0x180512ff8: xor rsi, r12
    rsi = t28;

    // 0x180512ffb: setne cl
    rcx = t29;

    // 0x18051300c: mov r14, r13
    r14 = v4520;

    // 0x18051300f: xor r14, r11
    r14 = t30;

    // 0x180513012: imul r14, r11
    r14 = t31;

    // 0x180513016: mov rcx, r14
    rcx = v4742;

    // 0x180513019: shr rcx, 0x3c
    rcx = t32;

    // 0x18051301d: mov r12, r14
    r12 = v4742;

    // 0x180513020: shr r12, 0x20
    r12 = t33;

    // 0x180513024: shr r12, cl
    r12 = t34;

    // 0x180513036: xor r12, r14
    r12 = t35;

    // 0x180513039: imul r12, r11
    r12 = t36;

    // 0x18051303d: xor r12, r8
    r12 = t37;

    // 0x18051304c: xor r9, r12
    r9 = t38;

    // 0x18051304f: setne cl
    rcx = t39;

    // 0x180513060: mov r14, r13
    r14 = v4520;

    // 0x180513063: xor r14, r11
    r14 = t40;

    // 0x180513066: imul r14, r11
    r14 = t41;

    // 0x18051306a: mov rcx, r14
    rcx = v4850;

    // 0x18051306d: shr rcx, 0x3c
    rcx = t42;

    // 0x180513071: mov r12, r14
    r12 = v4850;

    // 0x180513074: shr r12, 0x20
    r12 = t43;

    // 0x180513078: shr r12, cl
    r12 = t44;

    // 0x180513085: mov r15, qword ptr [rbp - 0x10]
    r15 = v3938;

    // 0x18051308d: xor r12, r14
    r12 = t45;

    // 0x180513090: imul r12, r11
    r12 = t46;

    // 0x180513094: xor r12, r8
    r12 = t47;

    // 0x1805130a4: xor rcx, r12
    rcx = t48;

    // 0x1805130a7: setne r10b
    r10 = t49;

    // 0x1805130b2: or r9, rsi
    r9 = t50;

    // 0x1805130b8: or r9, rcx
    r9 = t51;

    // 0x1805130bb: sete r10b
    r10 = t52;

    // 0x1805130c9: xor r13, rsi
    r13 = t53;

    // 0x1805130cc: imul r13, rsi
    r13 = t54;

    // 0x1805130d0: mov rcx, r13
    rcx = v4973;

    // 0x1805130d3: shr rcx, 0x3c
    rcx = t55;

    // 0x1805130d7: mov r9, r13
    r9 = v4973;

    // 0x1805130da: shr r9, 0x20
    r9 = t56;

    // 0x1805130de: shr r9, cl
    r9 = t57;

    // 0x1805130e1: mov rcx, qword ptr [rbp - 0x38]
    rcx = v4094;

    // 0x1805130e9: xor r9, r13
    r9 = t58;

    // 0x1805130ec: imul r9, rsi
    r9 = t59;

    // 0x1805130f0: xor r9, r8
    r9 = t60;

    // 0x1805130fd: mov rax, r9
    rax = v5017;

    // 0x180513100: sub rax, rdx
    rax = t61;

    // 0x18051310d: add r14, rax
    r14 = t62;

    // 0x180513110: and r10d, edi
    r10 = t63;

    // 0x180513117: imul r14, r10
    r14 = t64;

    // 0x18051311b: add r14, rdx
    r14 = t65;

    // 0x180513128: mov r8, r11
    r8 = v5004;

    // 0x18051312b: xor r8, rsi
    r8 = v5094;

    // 0x180513132: mov rcx, r8
    rcx = v5105;

    // 0x180513139: mov rdx, r8
    rdx = v5105;

    // 0x18051314d: mov r10, r11
    r10 = v5004;

    // 0x180513150: xor r10, r9
    r10 = v5134;

    // 0x180513157: mov rcx, r10
    rcx = v5145;

    // 0x18051315e: mov rax, r10
    rax = v5145;

    // 0x180513190: mov r8, r11
    r8 = v5004;

    // 0x180513193: xor r8, rdx
    r8 = v5212;

    // 0x18051319a: mov rcx, r8
    rcx = v5223;

    // 0x1805131a1: mov r9, r8
    r9 = v5223;

    // 0x1805131c2: mov r10, qword ptr [rbp - 0x50]
    r10 = v2794;

    // 0x1805131c9: mov rdi, qword ptr [rbp - 0xe0]
    rdi = v4028;

    // 0x1805131dd: sub r8, r14
    r8 = t66;

    // 0x1805131e7: imul r8, rdx
    r8 = v5294;

    // 0x1805131eb: mov rbx, r8
    rbx = v5315;

    // 0x1805131fe: mov r8, r11
    r8 = v5004;

    // 0x180513201: xor r8, rsi
    r8 = v5330;

    // 0x180513208: mov rcx, r8
    rcx = v5341;

    // 0x18051320f: mov r9, r8
    r9 = v5341;

    // 0x180513241: mov rdi, rsi
    rdi = v5411;

    // 0x180513255: mov rsi, r11
    rsi = v5004;

    // 0x180513258: xor rsi, rdx
    rsi = v5431;

    // 0x18051325f: mov rcx, rsi
    rcx = v5442;

    // 0x180513266: mov r8, rsi
    r8 = v5442;

    // 0x180513281: mov rax, r8
    rax = v5482;

    // 0x180513284: sub rax, r14
    rax = t67;

    // 0x18051328b: sub rax, rbx
    rax = t68;

    // 0x180513298: add rdx, rax
    rdx = t69;

    // 0x1805132a6: mov rdi, qword ptr [rbp - 0x98]
    rdi = v4130;

    // 0x1805132b0: lea rcx, [r14 + rbx]
    rcx = t70;

    // 0x1805132b4: add rcx, rdx
    rcx = v5565;

    // 0x1805132c1: sub rdx, rcx
    rdx = t71;

    // 0x1805132d3: add rcx, rdx
    rcx = v5567;

    // 0x1805132e0: sub rax, rcx
    rax = t72;

    // 0x1805132f1: mov r8, r11
    r8 = v5004;

    // 0x1805132f4: xor r8, rsi
    r8 = v5642;

    // 0x1805132fb: mov rcx, r8
    rcx = v5653;

    // 0x180513302: mov rdx, r8
    rdx = v5653;

    // 0x180513316: mov r10, r11
    r10 = v5004;

    // 0x180513319: xor r10, r9
    r10 = v5682;

    // 0x180513320: mov rcx, r10
    rcx = v5693;

    // 0x180513327: mov rax, r10
    rax = v5693;

    // 0x18051334f: setne bl
    rbx = t73;

    // 0x18051335f: mov rsi, r11
    rsi = v5004;

    // 0x180513362: xor rsi, rdx
    rsi = v5767;

    // 0x180513369: mov rcx, rsi
    rcx = v5778;

    // 0x180513370: mov r8, rsi
    r8 = v5778;

    // 0x1805133a3: mov rsi, r11
    rsi = v5004;

    // 0x1805133a6: xor rsi, rdx
    rsi = v5841;

    // 0x1805133ad: mov rcx, rsi
    rcx = v5852;

    // 0x1805133b4: mov r8, rsi
    r8 = v5852;

    // 0x1805133c8: mov r10, qword ptr [rbp - 0x30]
    r10 = v4362;

    // 0x1805133cc: mov r15, qword ptr [rbp - 0x78]
    r15 = v4397;

    // 0x1805133f5: mov rcx, qword ptr [rbp - 0x88]
    rcx = v4630;

    // 0x18051342f: mov r10, r11
    r10 = v5004;

    // 0x180513463: mov r11, r8
    r11 = v6098;

    // 0x1805134fc: mov rsi, r11
    rsi = v6279;

    // 0x180513506: mov rcx, rsi
    rcx = v6369;

    // 0x18051350d: mov rdx, rsi
    rdx = v6369;

    // 0x180513528: mov rdi, r11
    rdi = v6279;

    // 0x180513532: mov rcx, rdi
    rcx = v6420;

    // 0x180513539: mov rax, rdi
    rax = v6420;

    // 0x180513557: mov rdi, r11
    rdi = v6279;

    // 0x180513565: mov rcx, rdi
    rcx = v6489;

    // 0x18051356c: mov r8, rdi
    r8 = v6489;

    // 0x1805135a7: mov rdi, r11
    rdi = v6279;

    // 0x1805135b1: mov rcx, rdi
    rcx = v6572;

    // 0x1805135b8: mov r8, rdi
    r8 = v6572;

    // 0x1805136ea: add r14, qword ptr [rbp - 0x108]
    r14 = t74;

    // 0x1805136f1: add r14, qword ptr [rbp - 0x10]
    r14 = t75;

    // 0x1805136f5: add r14, qword ptr [rbp - 0x28]
    r14 = v7093;

    // 0x1805136f9: add r14, qword ptr [rbp - 0x70]
    r14 = v7101;

    // 0x180513707: add rax, r14
    rax = t76;

    // 0x18051371a: mov rdx, qword ptr [rbp - 0x80]
    rdx = v5623;

    // 0x180513722: mov r15, rcx
    r15 = v7145;

    // 0x180513729: add rax, rdx
    rax = v7119;

    // 0x18051372c: mov r14, rax
    r14 = v7171;

    // 0x180513733: mov rax, qword ptr [rbp - 0x40]
    rax = v4826;

    // 0x180513737: or al, byte ptr [rbp - 0xd8]
    rax = t77;

    // 0x18051373d: mov rcx, qword ptr [rbp - 0x48]
    rcx = v4718;

    // 0x180513741: or cl, byte ptr [rbp - 0xe8]
    rcx = t29;

    // 0x180513747: or cl, al
    rcx = t78;

    // 0x180513749: mov rax, qword ptr [rbp - 0xb0]
    rax = v3489;

    // 0x180513750: mov rdx, qword ptr [rbp - 0x120]
    rdx = v3398;

    // 0x180513757: sub rax, rdx
    rax = t79;

    // 0x18051375a: mov r11, qword ptr [rbp - 0xc0]
    r11 = v5411;

    // 0x180513761: mov rsi, r11
    rsi = v7229;

    // 0x180513764: mov rdi, qword ptr [rbp - 0x38]
    rdi = v5302;

    // 0x180513768: or rsi, rdi
    rsi = v7233;

    // 0x18051376f: movzx ecx, cl
    rcx = t80;

    // 0x180513772: mov r12, qword ptr [rbp - 0xd0]
    r12 = v4663;

    // 0x180513779: and ecx, r12d
    rcx = t81;

    // 0x18051377c: or rcx, rsi
    rcx = t82;

    // 0x180513783: imul rax, rcx
    rax = t83;

    // 0x180513787: add rax, rdx
    rax = t84;

    // 0x180513793: mov rdx, rsi
    rdx = v7297;

    // 0x1805137c9: or rdx, rsi
    rdx = v7355;

    // 0x1805137da: sub rsi, rax
    rsi = t85;

    // 0x1805137dd: mov rbx, qword ptr [rbp - 0x20]
    rbx = v5585;

    // 0x1805137e5: sub rdx, rax
    rdx = t86;

    // 0x1805137e8: add rax, rsi
    rax = v7289;

    // 0x1805137eb: sub rdx, rsi
    rdx = v7412;

    // 0x1805137f2: add rdx, rax
    rdx = v7420;

    // 0x1805137f5: mov rax, qword ptr [rbp - 0xa0]
    rax = v2673;

    // 0x180513803: mov r8, qword ptr [rbp - 0x90]
    r8 = v3120;

    // 0x18051380a: mov r10, qword ptr [rbp - 0x128]
    r10 = v3424;

    // 0x180513811: sub r10, r8
    r10 = t87;

    // 0x18051381e: add r10, rax
    r10 = t88;

    // 0x180513821: mov r14, qword ptr [rbp - 0x58]
    r14 = v3693;

    // 0x180513825: mov rdx, r14
    rdx = v7494;

    // 0x180513828: imul rdx, r10
    rdx = v7486;

    // 0x18051382c: add r8, rdx
    r8 = t89;

    // 0x18051382f: mov rsi, qword ptr [rbp - 0xc8]
    rsi = v5004;

    // 0x180513836: sub rsi, r8
    rsi = t90;

    // 0x180513839: mov r15, r8
    r15 = v7502;

    // 0x18051383c: add rsi, rax
    rsi = t91;

    // 0x18051383f: mov r9, rsi
    r9 = v7522;

    // 0x180513842: imul r9, r12
    r9 = v7530;

    // 0x180513846: add rdx, r9
    rdx = t92;

    // 0x180513849: sub r10, rdx
    r10 = t93;

    // 0x18051384c: mov r8, r10
    r8 = v7544;

    // 0x18051384f: mov r13, qword ptr [rbp - 0x18]
    r13 = v5064;

    // 0x180513853: imul r8, r13
    r8 = t94;

    // 0x180513857: sub rsi, r9
    rsi = t95;

    // 0x18051385a: sub rsi, r8
    rsi = t96;

    // 0x18051385d: imul rsi, rdi
    rsi = v7568;

    // 0x180513861: mov rax, r11
    rax = v7229;

    // 0x180513864: or rax, rbx
    rax = v7406;

    // 0x180513867: sub r10, r8
    r10 = t97;

    // 0x18051386a: sub r10, rsi
    r10 = t98;

    // 0x180513871: mov rdi, r10
    rdi = v7605;

    // 0x18051387e: mov r11, qword ptr [rbp - 0x50]
    r11 = v2794;

    // 0x180513885: mov r10, rcx
    r10 = v7615;

    // 0x18051388f: sub r10, r15
    r10 = t99;

    // 0x180513892: sub r10, r9
    r10 = t100;

    // 0x180513895: sub r10, r8
    r10 = t101;

    // 0x180513898: sub r10, rsi
    r10 = t102;

    // 0x18051389b: sub r10, rdi
    r10 = v7659;

    // 0x1805138a8: add r9, r10
    r9 = t103;

    // 0x1805138ab: add rdx, qword ptr [rbp - 0x130]
    rdx = t104;

    // 0x1805138b2: add rdx, r8
    rdx = t105;

    // 0x1805138b5: add rdx, rsi
    rdx = t106;

    // 0x1805138b8: add rdx, rdi
    rdx = v7701;

    // 0x1805138bb: mov r15, qword ptr [rbp - 0x10]
    r15 = v7145;

    // 0x1805138c3: add rdx, r9
    rdx = v7709;

    // 0x1805138c6: mov rax, qword ptr [rbp - 0xa0]
    rax = v2673;

    // 0x1805138db: mov rdi, r11
    rdi = v7613;

    // 0x1805138f8: mov r10, qword ptr [rbp - 0x138]
    r10 = v3437;

    // 0x1805138ff: lea r8, [r10 + rdx]
    r8 = t107;

    // 0x180513903: imul r8, r14
    r8 = v7769;

    // 0x180513907: mov r11, qword ptr [rbp - 0xa8]
    r11 = v3168;

    // 0x18051390e: mov r9, r11
    r9 = v7775;

    // 0x180513911: sub r9, r8
    r9 = t108;

    // 0x180513914: add rsi, r9
    rsi = t109;

    // 0x180513917: imul rsi, r12
    rsi = v7787;

    // 0x18051391b: add rsi, r8
    rsi = t110;

    // 0x18051392b: mov rdi, r11
    rdi = v7775;

    // 0x18051392e: sub rdi, rsi
    rdi = t111;

    // 0x180513931: add rdi, r8
    rdi = t112;

    // 0x18051393e: imul r8, r10
    r8 = t113;

    // 0x180513942: sub rdx, rsi
    rdx = t114;

    // 0x180513945: add r8, rdx
    r8 = t115;

    // 0x180513948: imul r8, r13
    r8 = t116;

    // 0x18051394c: sub rdi, r8
    rdi = t117;

    // 0x180513959: add r9, rdi
    r9 = t118;

    // 0x18051395c: add rdx, r10
    rdx = t119;

    // 0x18051395f: mov r14, qword ptr [rbp - 0x28]
    r14 = v7235;

    // 0x180513963: imul r9, r14
    r9 = v7870;

    // 0x180513967: sub rdx, r8
    rdx = t120;

    // 0x18051396a: sub rdx, r9
    rdx = t121;

    // 0x180513971: sub rcx, rsi
    rcx = t122;

    // 0x180513974: sub rcx, r8
    rcx = t123;

    // 0x180513977: sub rcx, r9
    rcx = t124;

    // 0x18051397a: sub rcx, rdx
    rcx = v7928;

    // 0x180513987: add r11, rcx
    r11 = t125;

    // 0x18051398a: add r8, rsi
    r8 = t126;

    // 0x18051398d: add r8, r9
    r8 = t127;

    // 0x180513990: add r8, rdx
    r8 = v7962;

    // 0x18051399d: add rdx, r8
    rdx = t128;

    // 0x1805139a4: add rdx, r11
    rdx = v7980;

    // 0x1805139ae: mov rsi, qword ptr [rbp - 0x40]
    rsi = v4826;

    // 0x1805139b2: or rsi, qword ptr [rbp - 0xd8]
    rsi = t129;

    // 0x1805139b9: or rsi, qword ptr [rbp - 0x48]
    rsi = t130;

    // 0x1805139bd: or rsi, qword ptr [rbp - 0xe8]
    rsi = v8020;

    // 0x1805139d2: mov rdi, qword ptr [rbp - 0x148]
    rdi = v3450;

    // 0x1805139dd: or rsi, r14
    rsi = t131;

    // 0x1805139e0: mov rdx, rsi
    rdx = v8044;

    // 0x1805139e3: mov r11, rsi
    r11 = v8044;

    // 0x1805139fc: add rsi, r9
    rsi = v8040;

    // 0x180513a07: add rdx, rdi
    rdx = v8075;

    // 0x180513a14: mov r9, qword ptr [rbp - 0x30]
    r9 = v6279;

    // 0x180513a1c: add r8, rdx
    r8 = v8095;

    // 0x180513a23: add rsi, r8
    rsi = v8107;

    // 0x180513a26: add rdx, r9
    rdx = v8093;

    // 0x180513a29: sub rdx, r8
    rdx = v8119;

    // 0x180513a2c: mov r14, r15
    r14 = v7717;

    // 0x180513a33: add rdx, rsi
    rdx = v8111;

    // 0x180513a3d: or r11, rbx
    r11 = v8053;

    // 0x180513a40: or r11, r15
    r11 = v8160;

    // 0x180513a4d: imul rdx, r11
    rdx = t132;

    // 0x180513a5b: add rsi, rdx
    rsi = t133;

    // 0x180513a5e: imul rsi, qword ptr [rbp - 0x150]
    rsi = t134;

    // 0x180513a6d: mov rdx, qword ptr [rbp - 0xf8]
    rdx = v3515;

    // 0x180513a74: mov rsi, qword ptr [rbp - 0x158]
    rsi = v3476;

    // 0x180513a7b: sub rdx, rsi
    rdx = t135;

    // 0x180513a7e: imul rdx, qword ptr [rbp - 0x68]
    rdx = t136;

    // 0x180513a83: mov rdi, qword ptr [rbp - 0xc8]
    rdi = v5004;

    // 0x180513a8a: sub rdi, rsi
    rdi = t137;

    // 0x180513a8d: lea rcx, [rdx + rsi]
    rcx = t138;

    // 0x180513a91: sub rdi, rdx
    rdi = t139;

    // 0x180513a94: mov rdx, r15
    rdx = v7717;

    // 0x180513a97: or rdx, rbx
    rdx = v7406;

    // 0x180513a9e: add rdx, rcx
    rdx = v8231;

    // 0x180513aa8: mov r13, rax
    r13 = v7731;

    // 0x180513ac7: mov r15, qword ptr [rbp - 0xf0]
    r15 = v3054;

    // 0x180513adc: add r9, rcx
    r9 = v8289;

    // 0x180513adf: lea r11, [r15 + rcx]
    r11 = v8289;

    // 0x180513ae6: mov rbx, qword ptr [rbp - 0x58]
    rbx = v3693;

    // 0x180513aea: mov r10, rbx
    r10 = v8309;

    // 0x180513af0: imul r10, r11
    r10 = v8301;

    // 0x180513afa: mov rax, qword ptr [rbp - 0x90]
    rax = v7615;

    // 0x180513b04: mov r8, qword ptr [rbp - 0xb0]
    r8 = v3489;

    // 0x180513b0b: sub rax, r8
    rax = t140;

    // 0x180513b18: add rsi, rax
    rsi = t141;

    // 0x180513b1b: mov rdi, r14
    rdi = v8135;

    // 0x180513b2c: mov rax, r15
    rax = v8283;

    // 0x180513b2f: xor rax, rcx
    rax = v8376;

    // 0x180513b36: mov rcx, rax
    rcx = v8387;

    // 0x180513b3d: mov r14, rax
    r14 = v8387;

    // 0x180513b47: add rsi, r8
    rsi = v8350;

    // 0x180513b54: mov rax, qword ptr [rbp - 0xf8]
    rax = v3515;

    // 0x180513b5b: sub rax, r15
    rax = v8442;

    // 0x180513b5e: mov r13, qword ptr [rbp - 0x28]
    r13 = v7235;

    // 0x180513b62: or r13, qword ptr [rbp - 0x20]
    r13 = v8452;

    // 0x180513b66: mov rsi, r12
    rsi = v7257;

    // 0x180513b69: or rsi, qword ptr [rbp - 0x18]
    rsi = t142;

    // 0x180513b6d: or rsi, rbx
    rsi = t143;

    // 0x180513b70: or rsi, r13
    rsi = t144;

    // 0x180513b73: or rsi, rdi
    rsi = v8477;

    // 0x180513b76: imul rsi, rax
    rsi = t145;

    // 0x180513b7a: add rsi, r15
    rsi = v8491;

    // 0x180513b87: xor r15, rdi
    r15 = v8503;

    // 0x180513b8e: mov rcx, r15
    rcx = v8512;

    // 0x180513b95: mov rax, r15
    rax = v8512;

    // 0x180513be0: mov rdi, qword ptr [rbp - 0x168]
    rdi = v3676;

    // 0x180513be7: or rdi, qword ptr [rbp - 0x178]
    rdi = v3339;

    // 0x180513bee: mov rcx, qword ptr [rbp - 0x180]
    rcx = v3226;

    // 0x180513bf5: or rcx, r12
    rcx = v7257;

    // 0x180513bf8: or rdi, rcx
    rdi = v8597;

    // 0x180513c05: mov r12, qword ptr [rbp - 0x100]
    r12 = v3502;

    // 0x180513c0c: imul rcx, r12
    rcx = t146;

    // 0x180513c1a: add r12, r15
    r12 = t147;

    // 0x180513c1d: add r12, r14
    r12 = t148;

    // 0x180513c23: imul rdi, r12
    rdi = v8629;

    // 0x180513c27: sub rcx, rdi
    rcx = t149;

    // 0x180513c2a: add r14, rcx
    r14 = v8649;

    // 0x180513c2d: mov rbx, qword ptr [rbp - 0x18]
    rbx = v5064;

    // 0x180513c31: imul r14, rbx
    r14 = t150;

    // 0x180513c35: sub r12, rdi
    r12 = t151;

    // 0x180513c38: sub r12, r14
    r12 = t152;

    // 0x180513c3b: mov r15, qword ptr [rbp - 0x10]
    r15 = v7145;

    // 0x180513c3f: mov rcx, r15
    rcx = v8687;

    // 0x180513c42: or rcx, r13
    rcx = v8454;

    // 0x180513c45: imul rcx, r12
    rcx = v8679;

    // 0x180513c49: add rdi, r8
    rdi = t153;

    // 0x180513c4c: add rdi, r14
    rdi = t154;

    // 0x180513c59: add r8, rdi
    r8 = t155;

    // 0x180513c5c: add r8, rcx
    r8 = t156;

    // 0x180513c5f: mov r12, qword ptr [rbp - 0xa0]
    r12 = v2673;

    // 0x180513c7a: mov rdi, rbx
    rdi = v8665;

    // 0x180513c7d: sub r11, r9
    r11 = v8301;

    // 0x180513c87: sub rdx, r9
    rdx = v8342;

    // 0x180513c8a: sub rdx, r11
    rdx = v8786;

    // 0x180513ca4: mov rbx, qword ptr [rbp - 0xb8]
    rbx = v3411;

    // 0x180513cb2: add r10, r9
    r10 = v8820;

    // 0x180513cb5: add r10, r11
    r10 = v8828;

    // 0x180513cc9: mov r11, r15
    r11 = v8687;

    // 0x180513ccc: add rdx, rcx
    rdx = v8854;

    // 0x180513cee: mov rax, rcx
    rax = v8881;

    // 0x180513d12: mov rdx, qword ptr [rbp - 0x1a0]
    rdx = v2887;

    // 0x180513d43: mov r14, qword ptr [rbp - 0x58]
    r14 = v3693;

    // 0x180513d4b: imul rcx, r14
    rcx = v8943;

    // 0x180513d4f: mov rax, qword ptr [rbp - 0x188]
    rax = v3541;

    // 0x180513d59: mov r9, qword ptr [rbp - 0x190]
    r9 = v3528;

    // 0x180513d66: sbb r9, r8
    r9 = v8983;

    // 0x180513d79: mov rax, qword ptr [rbp - 0x60]
    rax = v2843;

    // 0x180513d7d: mov r10, qword ptr [rbp - 0x98]
    r10 = v4130;

    // 0x180513d8d: mov rsi, rax
    rsi = v9036;

    // 0x180513da9: mov r10, qword ptr [rbp - 0x50]
    r10 = v2794;

    // 0x180513db0: or esi, edi
    rsi = t157;

    // 0x180513db2: mov r15, qword ptr [rbp - 0xc0]
    r15 = v5411;

    // 0x180513db9: or esi, r15d
    rsi = t157;

    // 0x180513dbc: or eax, esi
    rax = t157;

    // 0x180513dc5: add rdx, r9
    rdx = v9112;

    // 0x180513dd6: add rcx, rax
    rcx = v9116;

    // 0x180513df9: mov rdx, qword ptr [rbp - 0x30]
    rdx = v6279;

    // 0x180513e12: lea rdx, [rcx + rax]
    rdx = v9185;

    // 0x180513e24: mov r8, qword ptr [rbp - 0x198]
    r8 = v3554;

    // 0x180513e2b: sub rsi, r8
    rsi = v9220;

    // 0x180513e3b: sub rax, r8
    rax = v9185;

    // 0x180513e3e: add rax, rcx
    rax = v9244;

    // 0x180513e41: mov r13, qword ptr [rbp - 0x20]
    r13 = v5585;

    // 0x180513e4d: sub rax, rdx
    rax = v9252;

    // 0x180513e61: add rdx, rcx
    rdx = v9266;

    // 0x180513e76: mov r9, qword ptr [rbp - 0x108]
    r9 = v3372;

    // 0x180513e87: imul rcx, r14
    rcx = v9321;

    // 0x180513e98: imul rax, rdi
    rax = t158;

    // 0x180513e9c: add rax, rcx
    rax = t159;

    // 0x180513e9f: mov rdx, r9
    rdx = v9311;

    // 0x180513ea2: sub rdx, rax
    rdx = t160;

    // 0x180513eaf: add rcx, rdx
    rcx = t161;

    // 0x180513eb2: add rcx, qword ptr [rbp - 0x140]
    rcx = t162;

    // 0x180513ed0: mov rdx, r9
    rdx = v9311;

    // 0x180513ed6: imul r8, rdi
    r8 = t163;

    // 0x180513ee4: sub r9, r8
    r9 = t164;

    // 0x180513ee7: add r8, rdx
    r8 = t165;

    // 0x180513f05: imul rdx, r14
    rdx = v9438;

    // 0x180513f0c: sub rbx, rax
    rbx = t166;

    // 0x180513f0f: add rbx, rsi
    rbx = t167;

    // 0x180513f16: add rax, rcx
    rax = v9347;

    // 0x180513f19: sub rbx, rcx
    rbx = v9460;

    // 0x180513f26: sub rcx, rax
    rcx = t168;

    // 0x180513f2d: sub rbx, rcx
    rbx = v9480;

    // 0x180513f3a: add rsi, rbx
    rsi = t169;

    // 0x180513f3d: add rcx, rax
    rcx = v9472;

    // 0x180513f4a: add rax, rcx
    rax = t170;

    // 0x180513f4d: mov rbx, qword ptr [rbp - 0x10]
    rbx = v7145;

    // 0x180513f55: add rax, rsi
    rax = v9530;

    // 0x180513f6a: imul rax, rdi
    rax = t171;

    // 0x180513f78: add rcx, rax
    rcx = t172;

    // 0x180513f7b: add rax, r11
    rax = t173;

    // 0x180513f82: sub rax, rcx
    rax = v9579;

    // 0x180513f8f: add rsi, rax
    rsi = t174;

    // 0x180513f9c: imul rax, rdi
    rax = t175;

    // 0x180513fa0: add rcx, rax
    rcx = v9611;

    // 0x180513fad: add rax, rcx
    rax = t176;

    // 0x180513fb4: add rax, rsi
    rax = v9625;

    // 0x180513fc9: add rax, r8
    rax = t177;

    // 0x180513fd0: add rax, r9
    rax = v9658;

    // 0x180513fdb: add r10, qword ptr [rbp - 0x170]
    r10 = t178;

    // 0x180513ff4: imul rax, r14
    rax = v9708;

    // 0x180514005: imul rcx, qword ptr [rbp - 0xd0]
    rcx = v9716;

    // 0x18051401d: imul rsi, rdi
    rsi = t179;

    // 0x180514021: sub rax, rsi
    rax = t180;

    // 0x18051402e: add r8, rax
    r8 = t181;

    // 0x180514031: imul r8, qword ptr [rbp - 0x38]
    r8 = v9760;

    // 0x180514036: sub rax, r8
    rax = t182;

    // 0x180514043: add r9, rax
    r9 = t183;

    // 0x18051404a: sub rax, r9
    rax = v9772;

    // 0x180514057: add r10, rax
    r10 = t184;

    // 0x18051405e: sub rax, r10
    rax = v9794;

    // 0x18051406b: add r11, rax
    r11 = t185;

    // 0x180514075: add rdx, rsi
    rdx = t186;

    // 0x180514078: add rdx, r8
    rdx = t187;

    // 0x18051407b: add rdx, r9
    rdx = v9854;

    // 0x18051407e: add rdx, r10
    rdx = v9862;

    // 0x180514081: add rdx, r11
    rdx = v9870;

    // 0x180514084: add rdx, qword ptr [rbp - 0x80]
    rdx = t188;

    // 0x180514092: add rax, rdx
    rax = t189;

    // 0x18051409c: pop rbp
    rbp = v2057;

    // 0x1803b2581: mov rsp, r12
    rsp = v8736;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v7440;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v7723;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v7992;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = v8141;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v8190;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v8254;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v8416;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v8728;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v8495;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v8860;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = v9290;

    // 0x180019c50: mov r15, r8
    r15 = v9936;

    // 0x180019c53: mov rbp, rdx
    rbp = v9946;

    // 0x180019c56: mov rsi, rcx
    rsi = v9944;

    // 0x180019c59: mov r14, qword ptr [rsp + 0xd0]
    r14 = v5885;

    // 0x180019c6b: mov rdi, r9
    rdi = v9958;

    // 0x180019c6e: imul rdi, rdx
    rdi = t190;

    // 0x180019c72: mov r8, rdi
    r8 = v10124;

    // 0x180019c75: shr r8, 0x20
    r8 = t191;

    // 0x180019c79: mov rcx, rdi
    rcx = v10124;

    // 0x180019c7c: shr rcx, 0x3c
    rcx = t192;

    // 0x180019c80: shr r8, cl
    r8 = t193;

    // 0x180019e8d: pop rbx
    rbx = v9964;

    // 0x180019e8e: pop rbp
    rbp = v9986;

    // 0x180019e8f: pop rdi
    rdi = v9930;

    // 0x180019e90: pop rsi
    rsi = v9972;

    // 0x180019e91: pop r12
    r12 = v9966;

    // 0x180019e93: pop r13
    r13 = v9976;

    // 0x180019e95: pop r14
    r14 = v9956;

    // 0x180019e97: pop r15
    r15 = v9952;

    // 0x180390143: pop rax
    rax = v9984;

    // 0x18039025e: pop rbx
    rbx = v10170;

    // 0x18039025f: pop rax
    rax = v10259;

    // 0x1803901b4: pop rax
    rax = v10386;

    // 0x1812e7b39: mov rax, qword ptr [r12]
    rax = v10813;

    // 0x180c9aab5: mov rbp, rsp
    rbp = v10906;

    // 0x180c9aabf: mov r15, r12
    r15 = v10809;

    // 0x180c9aac2: mov rax, qword ptr [r12]
    rax = v10846;

    // 0x180c9aacd: mov rax, qword ptr [r12 + 8]
    rax = v10176;

    // 0x180c9aad6: mov rax, qword ptr [r12 + 0x38]
    rax = v10146;

    // 0x180c9aae2: mov rbx, qword ptr [r12 + 0xc0]
    rbx = v10534;

    // 0x180c9aaea: mov r8, qword ptr [r12 + 0x198]
    r8 = v10867;

    // 0x180c9ab2d: mov rsi, rax
    rsi = v11015;

    // 0x180c9ab30: mov r12, rax
    r12 = v11015;

    // 0x180c9ab43: mov r14, qword ptr [r15 + 0x50]
    r14 = v10370;

    // 0x180c9ab4e: imul rdi, r9
    rdi = v11037;

    // 0x180c9ab58: mov rsi, qword ptr [r15 + 0x78]
    rsi = v10139;

    // 0x180c9ab63: mov rsi, qword ptr [r15 + 0x80]
    rsi = v10120;

    // 0x180c9ab71: mov rsi, qword ptr [r15 + 0xb8]
    rsi = v10188;

    // 0x180c9ab7f: mov rsi, qword ptr [r15 + 0xc8]
    rsi = v9958;

    // 0x180c9ab8d: mov r13, qword ptr [r15 + 0xf0]
    r13 = v10383;

    // 0x180c9ab98: mov rsi, qword ptr [r15 + 0xf8]
    rsi = v10182;

    // 0x180c9aba6: mov rsi, qword ptr [r15 + 0x120]
    rsi = v10179;

    // 0x180c9abb4: mov rsi, qword ptr [r15 + 0x138]
    rsi = v10185;

    // 0x180c9abde: mov rax, qword ptr [r15 + 0x170]
    rax = v10547;

    // 0x180c9abe9: mov rsi, qword ptr [r15 + 0x178]
    rsi = v10173;

    // 0x180c9ac13: mov rsi, r12
    rsi = v11025;

    // 0x180c9ac26: imul rdi, r9
    rdi = v11259;

    // 0x180c9ac52: mov rdx, r12
    rdx = v11025;

    // 0x180c9ac65: imul rsi, r9
    rsi = v11323;

    // 0x180c9ac80: mov rdx, r12
    rdx = v11025;

    // 0x180c9ac93: imul rsi, r9
    rsi = v11383;

    // 0x180c9acae: mov rdx, r12
    rdx = v11025;

    // 0x180c9acc1: imul rsi, r9
    rsi = v11443;

    // 0x180c9acdc: mov rdx, r12
    rdx = v11025;

    // 0x180c9acef: imul rsi, r9
    rsi = v11503;

    // 0x180c9ad0a: mov rdx, r12
    rdx = v11025;

    // 0x180c9ad1d: imul rsi, r9
    rsi = v11563;

    // 0x180c9ad35: mov rsi, r8
    rsi = v10971;

    // 0x180c9ad3b: mov rdx, r12
    rdx = v11025;

    // 0x180c9ad4e: imul r8, r9
    r8 = v11625;

    // 0x180c9ad69: mov r10, r12
    r10 = v11025;

    // 0x180c9ad7c: mov r10, rdx
    r10 = v11685;

    // 0x180c9ad7f: imul r10, r9
    r10 = v11693;

    // 0x180c9adc4: mov rax, rsi
    rax = v11604;

    // 0x180c9adc7: sub r13, rbx
    r13 = t194;

    // 0x180c9adca: add r13, r11
    r13 = t195;

    // 0x180c9adcd: sub r13, r8
    r13 = t196;

    // 0x180c9add0: sub r13, r10
    r13 = t197;

    // 0x180c9addd: add r11, r13
    r11 = t198;

    // 0x180c9ade0: imul r11, rdi
    r11 = v11804;

    // 0x180c9ae04: sub rdx, r11
    rdx = t199;

    // 0x180c9ae07: add r8, r11
    r8 = t200;

    // 0x180c9ae0e: add r8, rdx
    r8 = v11878;

    // 0x180c9ae34: imul r12, rcx
    r12 = v11924;

    // 0x180c9ae67: mov rsi, rax
    rsi = v11768;

    // 0x180c9ae84: imul rcx, r9
    rcx = v12010;

    // 0x180c9ae88: mov r11, rbx
    r11 = v10969;

    // 0x180c9ae8e: mov r9, rax
    r9 = v11990;

    // 0x180c9aebe: mov r14, rsi
    r14 = v11988;

    // 0x180c9aed2: imul rax, rdi
    rax = v12061;

    // 0x180c9aef0: mov r12, rax
    r12 = v12142;

    // 0x180c9af0a: mov rsi, rax
    rsi = v12173;

    // 0x180c9af3c: imul rcx, rdi
    rcx = v12235;

    // 0x180c9af40: add rdx, qword ptr [rbp - 0x38]
    rdx = t201;

    // 0x180c9af44: sub rdx, rbx
    rdx = t202;

    // 0x180c9af47: sub rdx, rcx
    rdx = t203;

    // 0x180c9af4a: mov rbx, qword ptr [rbp - 0x60]
    rbx = v11833;

    // 0x180c9af55: add rcx, rdx
    rcx = v12277;

    // 0x180c9af69: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v11289;

    // 0x180c9af70: mov rdx, rsi
    rdx = v12306;

    // 0x180c9af73: xor rdx, rax
    rdx = v12304;

    // 0x180c9af7a: mov rcx, rdx
    rcx = v12317;

    // 0x180c9af81: mov r10, rdx
    r10 = v12317;

    // 0x180c9af98: mov r13, rsi
    r13 = v12306;

    // 0x180c9af9b: xor r13, r11
    r13 = v12353;

    // 0x180c9afa2: mov rcx, r13
    rcx = v12364;

    // 0x180c9afa9: mov rdx, r13
    rdx = v12364;

    // 0x180c9afcb: mov rax, rsi
    rax = v12306;

    // 0x180c9afce: mov rdi, rsi
    rdi = v12306;

    // 0x180c9afd1: xor rax, r11
    rax = v12415;

    // 0x180c9afd8: mov rcx, rax
    rcx = v12428;

    // 0x180c9afdf: mov r13, rax
    r13 = v12428;

    // 0x180c9b017: mov r11, rdi
    r11 = v12419;

    // 0x180c9b01a: xor r11, r10
    r11 = v12494;

    // 0x180c9b021: mov rcx, r11
    rcx = v12505;

    // 0x180c9b028: mov r13, r11
    r13 = v12505;

    // 0x180c9b068: mov r11, rdi
    r11 = v12419;

    // 0x180c9b06b: xor r11, rax
    r11 = v12592;

    // 0x180c9b072: mov rcx, r11
    rcx = v12603;

    // 0x180c9b079: mov r13, r11
    r13 = v12603;

    // 0x180c9b0ac: mov rdi, qword ptr [rbp - 0x68]
    rdi = v11208;

    // 0x180c9b0b0: mov r10, rdi
    r10 = v12678;

    // 0x180c9b0b3: xor r10, rax
    r10 = v12676;

    // 0x180c9b0ba: mov rcx, r10
    rcx = v12689;

    // 0x180c9b0c1: mov rdx, r10
    rdx = v12689;

    // 0x180c9b0e0: mov r10, rdi
    r10 = v12678;

    // 0x180c9b0e3: mov rax, rdi
    rax = v12678;

    // 0x180c9b0e6: xor r10, rsi
    r10 = v12733;

    // 0x180c9b0ed: mov rcx, r10
    rcx = v12746;

    // 0x180c9b0f4: mov rdi, r10
    rdi = v12746;

    // 0x180c9b11f: mov rsi, rax
    rsi = v12737;

    // 0x180c9b122: mov r9, rax
    r9 = v12737;

    // 0x180c9b125: xor rsi, rdx
    rsi = v12802;

    // 0x180c9b12c: mov rcx, rsi
    rcx = v12815;

    // 0x180c9b133: mov r10, rsi
    r10 = v12815;

    // 0x180c9b157: mov r14, qword ptr [rbp - 0x98]
    r14 = v11011;

    // 0x180c9b16f: sub r12, rbx
    r12 = v12893;

    // 0x180c9b172: mov rax, qword ptr [rbp - 0xb8]
    rax = v10930;

    // 0x180c9b179: add rax, rbx
    rax = v12903;

    // 0x180c9b186: mov r11, rbx
    r11 = v12924;

    // 0x180c9b197: imul r12, rdx
    r12 = v12945;

    // 0x180c9b1ac: mov rax, r9
    rax = v12806;

    // 0x180c9b1af: xor rax, rsi
    rax = v12966;

    // 0x180c9b1b6: mov rcx, rax
    rcx = v12977;

    // 0x180c9b1bd: mov r10, rax
    r10 = v12977;

    // 0x180c9b1eb: mov rcx, qword ptr [rbp - 0x10]
    rcx = v11343;

    // 0x180c9b204: mov rcx, qword ptr [rbp - 0x30]
    rcx = v11403;

    // 0x180c9b21d: mov rcx, qword ptr [rbp - 0x28]
    rcx = v11463;

    // 0x180c9b236: mov rcx, qword ptr [rbp - 0x20]
    rcx = v11523;

    // 0x180c9b24f: mov rcx, qword ptr [rbp - 0x18]
    rcx = v11583;

    // 0x180c9b268: mov rcx, qword ptr [rbp - 0x58]
    rcx = v11645;

    // 0x180c9b293: mov r14, rcx
    r14 = v13153;

    // 0x180c9b2a4: mov rsi, r9
    rsi = v12806;

    // 0x180c9b2a7: xor rsi, rax
    rsi = v13173;

    // 0x180c9b2ae: mov rcx, rsi
    rcx = v13184;

    // 0x180c9b2b5: mov r8, rsi
    r8 = v13184;

    // 0x180c9b2c9: mov r10, r8
    r10 = v13224;

    // 0x180c9b2da: mov rax, rbx
    rax = v13145;

    // 0x180c9b2dd: xor rax, rdi
    rax = v13244;

    // 0x180c9b2e4: mov rcx, rax
    rcx = v13255;

    // 0x180c9b2eb: mov rsi, rax
    rsi = v13255;

    // 0x180c9b302: mov r9, rbx
    r9 = v13145;

    // 0x180c9b305: xor r9, r8
    r9 = v13291;

    // 0x180c9b30c: mov rcx, r9
    rcx = v13302;

    // 0x180c9b313: mov rax, r9
    rax = v13302;

    // 0x180c9b346: mov rcx, qword ptr [rbp - 0x40]
    rcx = v12078;

    // 0x180c9b34a: mov rdx, qword ptr [rbp - 0x90]
    rdx = v11757;

    // 0x180c9b353: sub r11, rdi
    r11 = v13346;

    // 0x180c9b36a: mov r14, r11
    r14 = v13398;

    // 0x180c9b374: imul rdi, rcx
    rdi = v13419;

    // 0x180c9b378: mov r11, rdi
    r11 = v13442;

    // 0x180c9b39d: mov rdi, rbx
    rdi = v13145;

    // 0x180c9b3a0: xor rdi, rsi
    rdi = v13471;

    // 0x180c9b3a7: mov rcx, rdi
    rcx = v13482;

    // 0x180c9b3ae: mov r9, rdi
    r9 = v13482;

    // 0x180c9b3e8: mov rdi, rbx
    rdi = v13145;

    // 0x180c9b3ef: xor rdi, rsi
    rdi = v13557;

    // 0x180c9b3f6: mov rcx, rdi
    rcx = v13579;

    // 0x180c9b3fd: mov r9, rdi
    r9 = v13579;

    // 0x180c9b43f: xor rbx, rdi
    rbx = v13670;

    // 0x180c9b446: mov rcx, rbx
    rcx = v13679;

    // 0x180c9b44d: mov rdx, rbx
    rdx = v13679;

    // 0x180c9b499: lea rcx, [r11 + r13]
    rcx = v13446;

    // 0x180c9b4a4: mov rax, r14
    rax = v13427;

    // 0x180c9b4c1: mov r9, qword ptr [rbp - 0x68]
    r9 = v11208;

    // 0x180c9b4c5: mov rax, r9
    rax = v13838;

    // 0x180c9b4c8: xor rax, rbx
    rax = v13836;

    // 0x180c9b4cf: mov rcx, rax
    rcx = v13849;

    // 0x180c9b4d6: mov r8, rax
    r8 = v13849;

    // 0x180c9b4ed: mov rdx, r9
    rdx = v13838;

    // 0x180c9b4f0: xor rdx, rdi
    rdx = v13885;

    // 0x180c9b4f7: mov rcx, rdx
    rcx = v13896;

    // 0x180c9b4fe: mov rax, rdx
    rax = v13896;

    // 0x180c9b505: shr rax, cl
    rax = v13911;

    // 0x180c9b513: mov rcx, qword ptr [rbp - 0x40]
    rcx = v12078;

    // 0x180c9b517: mov rbx, qword ptr [rbp - 0x60]
    rbx = v11833;

    // 0x180c9b54d: mov rdx, r9
    rdx = v13838;

    // 0x180c9b550: xor rdx, rax
    rdx = v14001;

    // 0x180c9b557: mov rcx, rdx
    rcx = v14012;

    // 0x180c9b55e: mov rdi, rdx
    rdi = v14012;

    // 0x180c9b58f: mov rdx, r9
    rdx = v13838;

    // 0x180c9b592: xor rdx, r10
    rdx = v14075;

    // 0x180c9b599: mov rcx, rdx
    rcx = v14086;

    // 0x180c9b5a0: mov rdi, rdx
    rdi = v14086;

    // 0x180c9b5aa: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v12173;

    // 0x180c9b5b1: mov rsi, qword ptr [rbp - 0x50]
    rsi = v11934;

    // 0x180c9b5b5: mov r15, qword ptr [rbp - 0x48]
    r15 = v11960;

    // 0x180c9b5f1: mov rdx, r9
    rdx = v13838;

    // 0x180c9b5f4: xor rdx, rax
    rdx = v14194;

    // 0x180c9b5fb: mov rcx, rdx
    rcx = v14205;

    // 0x180c9b602: mov rdi, rdx
    rdi = v14205;

    // 0x180c9b60c: mov rcx, qword ptr [rbp - 0x108]
    rcx = v12113;

    // 0x180c9b613: mov rsi, qword ptr [rbp - 0x100]
    rsi = v12285;

    // 0x180c9b61a: mov r9, qword ptr [rbp - 0xf0]
    r9 = v12561;

    // 0x180c9b63d: sub rdi, r13
    rdi = v14277;

    // 0x180c9b640: sub rdi, r14
    rdi = v14285;

    // 0x180c9b657: add r12, qword ptr [rbp - 0xe0]
    r12 = v14311;

    // 0x180c9b665: add r12, r14
    r12 = v14327;

    // 0x180c9b67f: mov r9, rdx
    r9 = v14355;

    // 0x180c9b686: add rcx, rax
    rcx = v14345;

    // 0x180c9b689: mov rax, rcx
    rax = v14379;

    // 0x180c9b69a: mov r12, qword ptr [rbp - 0x40]
    r12 = v12078;

    // 0x180c9b6b8: mov rsi, qword ptr [rbp - 0x38]
    rsi = v10943;

    // 0x180c9b6bc: imul rdx, rsi
    rdx = t204;

    // 0x180c9b6c0: xor rcx, rsi
    rcx = t205;

    // 0x180c9b6c3: mov r8, qword ptr [rbp - 0xf8]
    r8 = v13062;

    // 0x180c9b6ca: sub rsi, r8
    rsi = v14423;

    // 0x180c9b6cd: mov r11, qword ptr [rbp - 0x20]
    r11 = v13429;

    // 0x180c9b6d1: mov rbx, r11
    rbx = v14446;

    // 0x180c9b6d4: mov r14, qword ptr [rbp - 0x70]
    r14 = v12875;

    // 0x180c9b6db: mov r10, qword ptr [rbp - 0x10]
    r10 = v13153;

    // 0x180c9b6df: or rbx, r10
    rbx = v14452;

    // 0x180c9b6e2: mov rdi, rbx
    rdi = v14461;

    // 0x180c9b6e5: imul rdi, rsi
    rdi = v14438;

    // 0x180c9b6e9: sub rdx, r8
    rdx = v14425;

    // 0x180c9b6ec: add r8, rdi
    r8 = v14470;

    // 0x180c9b6ef: sub rdx, rdi
    rdx = t206;

    // 0x180c9b6f2: sub rsi, rdi
    rsi = t207;

    // 0x180c9b6f5: mov rdi, qword ptr [rbp - 0x18]
    rdi = v13781;

    // 0x180c9b6fd: add r8, rdx
    r8 = v14482;

    // 0x180c9b700: sub rsi, rdx
    rsi = v14498;

    // 0x180c9b703: or r9, qword ptr [rbp - 0x30]
    r9 = v13951;

    // 0x180c9b70f: add rsi, r8
    rsi = v14512;

    // 0x180c9b712: mov r13, qword ptr [rbp - 0xe8]
    r13 = v10928;

    // 0x180c9b72c: or rdx, qword ptr [rbp - 0x150]
    rdx = v11727;

    // 0x180c9b733: mov rax, qword ptr [rbp - 0x78]
    rax = v11130;

    // 0x180c9b737: mov rsi, qword ptr [rbp - 0x168]
    rsi = v10956;

    // 0x180c9b73e: sub rsi, rax
    rsi = t208;

    // 0x180c9b741: or rdx, r9
    rdx = v14528;

    // 0x180c9b744: or rdx, rdi
    rdx = v14506;

    // 0x180c9b747: mov r9, rdi
    r9 = v14506;

    // 0x180c9b74e: add rsi, rax
    rsi = v14602;

    // 0x180c9b762: mov r15, r12
    r15 = v14402;

    // 0x180c9b772: xor rdi, qword ptr [rbp - 0xc0]
    rdi = t209;

    // 0x180c9b779: mov r8, qword ptr [rbp - 0x160]
    r8 = v11078;

    // 0x180c9b780: sub rdi, r8
    rdi = t210;

    // 0x180c9b783: imul rdi, r14
    rdi = v14683;

    // 0x180c9b787: mov r12, r14
    r12 = v14450;

    // 0x180c9b794: imul rsi, r8
    rsi = t211;

    // 0x180c9b798: sub rsi, rdi
    rsi = t212;

    // 0x180c9b79f: add rsi, rdi
    rsi = v14691;

    // 0x180c9b7a2: lea rdi, [rsi + r8]
    rdi = t213;

    // 0x180c9b7a6: mov r10, r8
    r10 = v14681;

    // 0x180c9b7a9: neg rsi
    rsi = t214;

    // 0x180c9b7ac: mov r8, rsi
    r8 = v14727;

    // 0x180c9b7af: sub r8, r10
    r8 = t215;

    // 0x180c9b7bf: add r10, r8
    r10 = t216;

    // 0x180c9b7c2: mov r14, qword ptr [rbp - 0x28]
    r14 = v13145;

    // 0x180c9b7c6: add r8, r14
    r8 = v14737;

    // 0x180c9b7c9: imul r8, r11
    r8 = v14764;

    // 0x180c9b7cd: mov r14, r11
    r14 = v14446;

    // 0x180c9b7d0: add rdi, r8
    rdi = t217;

    // 0x180c9b7d3: sub rsi, r8
    rsi = t218;

    // 0x180c9b7d6: sub r10, r8
    r10 = t219;

    // 0x180c9b7dd: mov rax, r9
    rax = v14628;

    // 0x180c9b7e0: add rdi, rsi
    rdi = v14778;

    // 0x180c9b7e3: sub r10, rsi
    r10 = v14794;

    // 0x180c9b7f0: add rsi, r10
    rsi = t220;

    // 0x180c9b7f3: mov r9, qword ptr [rbp - 0x38]
    r9 = v14528;

    // 0x180c9b7fb: add rsi, rdi
    rsi = v14808;

    // 0x180c9b81c: mov r8, qword ptr [rbp - 0x148]
    r8 = v10969;

    // 0x180c9b826: mov r11, qword ptr [rbp - 0x170]
    r11 = v11091;

    // 0x180c9b840: imul rsi, r14
    rsi = v14907;

    // 0x180c9b852: mov r10, rcx
    r10 = v14429;

    // 0x180c9b855: sub r10, r11
    r10 = t221;

    // 0x180c9b85e: sub r10, rsi
    r10 = t222;

    // 0x180c9b865: add r11, r8
    r11 = v14935;

    // 0x180c9b868: sub r10, r8
    r10 = v14951;

    // 0x180c9b86f: add r10, r11
    r10 = v14963;

    // 0x180c9b879: mov rsi, qword ptr [rbp - 0x178]
    rsi = v11104;

    // 0x180c9b880: mov r8, qword ptr [rbp - 0x110]
    r8 = v13130;

    // 0x180c9b887: sub rsi, r8
    rsi = v15002;

    // 0x180c9b88a: or rbx, r9
    rbx = v14461;

    // 0x180c9b88d: mov r11, rax
    r11 = v14806;

    // 0x180c9b890: or rbx, rax
    rbx = v15014;

    // 0x180c9b893: imul rsi, rbx
    rsi = v15006;

    // 0x180c9b897: add rsi, r8
    rsi = v15030;

    // 0x180c9b8a1: mov r15, qword ptr [rbp - 0x180]
    r15 = v11169;

    // 0x180c9b8a8: mov rsi, qword ptr [rbp - 0x188]
    rsi = v11117;

    // 0x180c9b8af: sub rsi, r15
    rsi = t223;

    // 0x180c9b8b6: add rsi, r15
    rsi = v15053;

    // 0x180c9b8ca: mov rsi, qword ptr [rbp - 0x78]
    rsi = v11130;

    // 0x180c9b8ce: imul rdx, rsi
    rdx = t224;

    // 0x180c9b8d2: mov rax, qword ptr [rbp - 0xa0]
    rax = v11289;

    // 0x180c9b8d9: sub rsi, rax
    rsi = v15090;

    // 0x180c9b8dc: mov r8, rsi
    r8 = v15098;

    // 0x180c9b8df: imul r8, r12
    r8 = v15106;

    // 0x180c9b8e3: sub rdx, rax
    rdx = v15092;

    // 0x180c9b8e6: lea r10, [r8 + rax]
    r10 = v15108;

    // 0x180c9b8ea: sub rdx, r8
    rdx = t225;

    // 0x180c9b8ed: sub rsi, r8
    rsi = t226;

    // 0x180c9b8f0: mov r8, qword ptr [rbp - 0x10]
    r8 = v13153;

    // 0x180c9b8f8: add r10, rdx
    r10 = v15120;

    // 0x180c9b8fb: sub rsi, rdx
    rsi = v15130;

    // 0x180c9b8fe: mov rdx, r9
    rdx = v14834;

    // 0x180c9b901: or rdx, r14
    rdx = v14776;

    // 0x180c9b904: or rdx, r11
    rdx = v15162;

    // 0x180c9b907: imul rsi, rdx
    rsi = v15152;

    // 0x180c9b90b: add rsi, r10
    rsi = t227;

    // 0x180c9b915: mov rax, qword ptr [rbp - 0x190]
    rax = v11143;

    // 0x180c9b91c: mov rdx, qword ptr [rbp - 0x118]
    rdx = v13096;

    // 0x180c9b923: sub rax, rdx
    rax = v15199;

    // 0x180c9b926: imul rax, rbx
    rax = v15203;

    // 0x180c9b92a: add rax, rdx
    rax = v15211;

    // 0x180c9b934: mov rax, qword ptr [rbp - 0x120]
    rax = v13079;

    // 0x180c9b93b: sub rdi, rax
    rdi = v14879;

    // 0x180c9b94b: imul rdx, r12
    rdx = v15246;

    // 0x180c9b94f: add rdx, rax
    rdx = v15254;

    // 0x180c9b952: mov rax, qword ptr [rbp - 0x1a0]
    rax = v11156;

    // 0x180c9b959: sub rax, rdx
    rax = t228;

    // 0x180c9b95c: mov rdi, r8
    rdi = v15138;

    // 0x180c9b963: mov r12, qword ptr [rbp - 0x158]
    r12 = v12196;

    // 0x180c9b96a: mov r8, r12
    r8 = v15282;

    // 0x180c9b970: sub r8, rdi
    r8 = v15286;

    // 0x180c9b980: imul r8, r14
    r8 = v15304;

    // 0x180c9b984: lea r10, [rdi + r8]
    r10 = v15312;

    // 0x180c9b988: sub rax, r10
    rax = t229;

    // 0x180c9b98e: sub rcx, rdx
    rcx = t230;

    // 0x180c9b991: sub rcx, rdi
    rcx = v15334;

    // 0x180c9b994: sub rcx, r8
    rcx = t231;

    // 0x180c9b99b: add r10, rax
    r10 = v15326;

    // 0x180c9b99e: sub rcx, rax
    rcx = v15350;

    // 0x180c9b9a5: add rcx, r10
    rcx = v15362;

    // 0x180c9b9af: mov rax, r15
    rax = v15053;

    // 0x180c9b9b2: mov rcx, qword ptr [rbp - 0x128]
    rcx = v13113;

    // 0x180c9b9b9: sub rax, rcx
    rax = v15401;

    // 0x180c9b9bc: imul rax, rbx
    rax = v15405;

    // 0x180c9b9c0: add rax, rcx
    rax = v15413;

    // 0x180c9b9d4: mov r15, qword ptr [rbp - 0x1a8]
    r15 = v11195;

    // 0x180c9b9db: sub r15, rdi
    r15 = v15440;

    // 0x180c9b9e3: mov r10, qword ptr [rbp - 0x1b0]
    r10 = v11182;

    // 0x180c9b9ea: sbb r10, r8
    r10 = v15452;

    // 0x180c9b9f6: mov rdx, qword ptr [rbp - 0x98]
    rdx = v11011;

    // 0x180c9b9fd: mov rax, qword ptr [rbp - 0x90]
    rax = v11757;

    // 0x180c9ba19: mov rax, qword ptr [rbp - 0x60]
    rax = v11833;

    // 0x180c9ba2c: mov r14, qword ptr [rbp - 0x40]
    r14 = v12078;

    // 0x180c9ba33: mov r11, qword ptr [rbp - 0x10]
    r11 = v13153;

    // 0x180c9ba45: add rdx, r10
    rdx = v15570;

    // 0x180c9ba48: add rax, rdi
    rax = v15438;

    // 0x180c9ba5c: mov eax, dword ptr [rbp - 0x78]
    rax = t232;

    // 0x180c9ba5f: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v12173;

    // 0x180c9ba66: sub rcx, rax
    rcx = t233;

    // 0x180c9ba69: imul rcx, qword ptr [rbp - 0x70]
    rcx = v15630;

    // 0x180c9ba6e: add rcx, rax
    rcx = t234;

    // 0x180c9ba7b: mov rdi, qword ptr [rbp - 0x68]
    rdi = v11208;

    // 0x180c9ba83: sub rax, rcx
    rax = t235;

    // 0x180c9ba8a: mov r15, r11
    r15 = v15547;

    // 0x180c9ba8d: sub r12, rcx
    r12 = t236;

    // 0x180c9ba90: sub r12, rax
    r12 = v15672;

    // 0x180c9ba9d: add r12, rdx
    r12 = t237;

    // 0x180c9baae: sub rdx, rcx
    rdx = t235;

    // 0x180c9bab1: sub rdi, rcx
    rdi = t235;

    // 0x180c9bab4: lea rsi, [rcx + rax]
    rsi = v15642;

    // 0x180c9bab8: sub rdx, rax
    rdx = v15704;

    // 0x180c9babb: sub rdi, rax
    rdi = v15712;

    // 0x180c9babe: mov rax, rdi
    rax = v15730;

    // 0x180c9bac1: mov r11, qword ptr [rbp - 0x20]
    r11 = v13429;

    // 0x180c9bac5: imul r12, r11
    r12 = v15690;

    // 0x180c9bac9: add rsi, r12
    rsi = t238;

    // 0x180c9bacc: sub rdx, r12
    rdx = t239;

    // 0x180c9bacf: sub rax, r12
    rax = t240;

    // 0x180c9bad2: mov r8, qword ptr [rbp - 0x18]
    r8 = v13781;

    // 0x180c9bada: add rsi, rdx
    rsi = v15746;

    // 0x180c9badd: sub rax, rdx
    rax = v15762;

    // 0x180c9bae4: add rax, rsi
    rax = v15776;

    // 0x180c9baee: mov rax, qword ptr [rbp - 0xc0]
    rax = v11221;

    // 0x180c9baf5: mov rcx, qword ptr [rbp - 0x140]
    rcx = v13045;

    // 0x180c9bafc: sub rax, rcx
    rax = v15815;

    // 0x180c9baff: imul rax, rbx
    rax = v15819;

    // 0x180c9bb03: add rax, rcx
    rax = v15827;

    // 0x180c9bb0d: mov rdi, qword ptr [rbp - 0xb8]
    rdi = v10930;

    // 0x180c9bb14: mov rax, qword ptr [rbp - 0x58]
    rax = v13224;

    // 0x180c9bb1b: mov rdx, qword ptr [rbp - 0x28]
    rdx = v13145;

    // 0x180c9bb1f: sub rax, rdx
    rax = v15854;

    // 0x180c9bb22: mov rcx, rax
    rcx = v15864;

    // 0x180c9bb36: add rax, rdx
    rax = v15862;

    // 0x180c9bb43: sub rdx, rax
    rdx = v15896;

    // 0x180c9bb4a: add rdx, rax
    rdx = v15888;

    // 0x180c9bb7f: add rsi, rdx
    rsi = v15950;

    // 0x180c9bb89: mov r10, qword ptr [rbp - 0x198]
    r10 = v11045;

    // 0x180c9bb90: mov rcx, qword ptr [rbp - 0x138]
    rcx = v12924;

    // 0x180c9bbaa: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v12905;

    // 0x180c9bbc5: add rdx, rax
    rdx = v16023;

    // 0x180c9bbf4: mov rcx, qword ptr [rbp - 0x70]
    rcx = v12875;

    // 0x180c9bbf8: imul rax, rcx
    rax = v16083;

    // 0x180c9bc06: imul rcx, rdx
    rcx = v16091;

    // 0x180c9bc1b: sub rcx, rdx
    rcx = v16093;

    // 0x180c9bc2b: imul rsi, r11
    rsi = v16121;

    // 0x180c9bc43: sub rcx, rdi
    rcx = v16133;

    // 0x180c9bc58: sub rcx, r8
    rcx = v16155;

    // 0x180c9bc70: add rax, rdx
    rax = v16199;

    // 0x180c9bc76: add rax, rdi
    rax = v16215;

    // 0x180c9bc79: add rax, r8
    rax = v16223;

    // 0x180c9bc7c: add rax, r9
    rax = v16231;

    // 0x180c9bc90: mov r12, r13
    r12 = v14558;

    // 0x180c9bc9a: pop rbp
    rbp = v10173;

    // 0x1803ed9ef: mov rsp, r12
    rsp = v16265;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v14550;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v14634;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v14840;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v14983;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = v9948;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v10191;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v15034;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v15069;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v15180;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v15215;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v15382;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v15417;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v15796;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v15831;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = v9990;

    // 0x180019c50: mov r15, r8
    r15 = v16299;

    // 0x180019c53: mov rbp, rdx
    rbp = v16309;

    // 0x180019c56: mov rsi, rcx
    rsi = v16307;

    // 0x180019c59: mov r14, qword ptr [rsp + 0xd0]
    r14 = v14236;

    // 0x180019c6b: mov rdi, r9
    rdi = v16321;

    // 0x180019c6e: imul rdi, rdx
    rdi = t241;

    // 0x180019c72: mov r8, rdi
    r8 = v16487;

    // 0x180019c75: shr r8, 0x20
    r8 = t242;

    // 0x180019c79: mov rcx, rdi
    rcx = v16487;

    // 0x180019c7c: shr rcx, 0x3c
    rcx = t243;

    // 0x180019c80: shr r8, cl
    r8 = t244;

    // 0x180019c8c: mov r12, qword ptr [r15 + 8]
    r12 = 0x0;

    // 0x180019c94: mov rcx, rax
    rcx = v16526;

    // 0x180019c97: sub rcx, r12
    rcx = v16528;

    // 0x180019ca3: xor rdi, r8
    rdi = t245;

    // 0x180019ca6: imul rdi, rdx
    rdi = t246;

    // 0x180019caa: xor rdi, r9
    rdi = t247;

    // 0x180019cb2: mov r13, qword ptr [r15]
    r13 = 0x0;

    // 0x180019cb5: mov rcx, r12
    rcx = v16524;

    // 0x180019cb8: sub rcx, r13
    rcx = v16578;

    // 0x180019cc0: lea r8, [rcx + r14]
    r8 = v16481;

    // 0x180019cc4: sub rax, r13
    rax = v16526;

    // 0x180019cd1: imul rcx, rdi
    rcx = t248;

    // 0x180019cdf: xor r15, rcx
    r15 = t249;

    // 0x180019ce7: mov rbp, rax
    rbp = v16601;

    // 0x180019cea: mov ecx, r15d
    rcx = t250;

    // 0x180019cfa: imul rcx, rdi
    rcx = t251;

    // 0x180019d08: xor rdx, rcx
    rdx = t252;

    // 0x180019d0b: mov rcx, rdx
    rcx = v16655;

    // 0x180019d0e: xor rcx, rbp
    rcx = v16662;

    // 0x180019d11: add rbp, rax
    rbp = v16601;

    // 0x180019d1c: cmovbe rbp, r8
    rbp = v16599;

    // 0x180019d23: cmova rbp, rdx
    rbp = t253;

    // 0x180019d31: imul rax, rdi
    rax = t254;

    // 0x180019d44: xor rcx, r9
    rcx = t255;

    // 0x180019d47: xor rcx, rax
    rcx = t256;

    // 0x180019d54: imul rax, rdi
    rax = t257;

    // 0x180019d5f: sub r8, rax
    r8 = t258;

    // 0x180019d62: mov rdx, rbp
    rdx = v16708;

    // 0x180019d65: call r8
    rsp = 0x7fff001fef48;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t259;
    *(uint8_t*)0x7fff001fee4e = t260;
    *(uint8_t*)0x7fff001fee4d = t261;
    *(uint8_t*)0x7fff001fee4c = t262;
    *(uint8_t*)0x7fff001fee4b = t263;
    *(uint8_t*)0x7fff001fee4a = t264;
    *(uint8_t*)0x7fff001fee49 = t265;
    *(uint64_t*)0x7fff001fee48 = v2059;

    // 0x18039013e: mov qword ptr [rsp + 0x20], rax
    *(uint64_t*)0x7fff001fee50 = v2109;

    // 0x18039014e: mov qword ptr [rsp + 0x40], r8
    *(uint8_t*)0x7fff001fee7f = t266;
    *(uint8_t*)0x7fff001fee7e = t267;
    *(uint8_t*)0x7fff001fee7d = t268;
    *(uint8_t*)0x7fff001fee7c = t269;
    *(uint8_t*)0x7fff001fee7b = t270;
    *(uint8_t*)0x7fff001fee7a = t271;
    *(uint8_t*)0x7fff001fee79 = t272;
    *(uint64_t*)0x7fff001fee78 = v2050;

    // 0x180390247: push rax
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t273;
    *(uint8_t*)0x7fff001fee26 = t274;
    *(uint8_t*)0x7fff001fee25 = t275;
    *(uint8_t*)0x7fff001fee24 = t276;
    *(uint8_t*)0x7fff001fee23 = t277;
    *(uint8_t*)0x7fff001fee22 = t278;
    *(uint8_t*)0x7fff001fee21 = t279;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x180390259: mov qword ptr [rsp + 0x70], rbx
    *(uint64_t*)0x7fff001fee90 = v2234;

    // 0x180390169: mov qword ptr [rsp + 0x80], rcx
    *(uint8_t*)0x7fff001feebf = t280;
    *(uint8_t*)0x7fff001feebe = t281;
    *(uint8_t*)0x7fff001feebd = t282;
    *(uint8_t*)0x7fff001feebc = t283;
    *(uint8_t*)0x7fff001feebb = t284;
    *(uint8_t*)0x7fff001feeba = t285;
    *(uint8_t*)0x7fff001feeb9 = t286;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t287;
    *(uint8_t*)0x7fff001feec6 = t288;
    *(uint8_t*)0x7fff001feec5 = t289;
    *(uint8_t*)0x7fff001feec4 = t290;
    *(uint8_t*)0x7fff001feec3 = t291;
    *(uint8_t*)0x7fff001feec2 = t292;
    *(uint8_t*)0x7fff001feec1 = t293;
    *(uint64_t*)0x7fff001feec0 = v2049;

    // 0x18039018a: mov qword ptr [rsp + 0xa8], r15
    *(uint8_t*)0x7fff001feee7 = t294;
    *(uint8_t*)0x7fff001feee6 = t295;
    *(uint8_t*)0x7fff001feee5 = t296;
    *(uint8_t*)0x7fff001feee4 = t297;
    *(uint8_t*)0x7fff001feee3 = t298;
    *(uint8_t*)0x7fff001feee2 = t299;
    *(uint8_t*)0x7fff001feee1 = t300;
    *(uint64_t*)0x7fff001feee0 = v2055;

    // 0x18039019b: mov qword ptr [rsp + 0xc0], r14
    *(uint8_t*)0x7fff001feeff = t301;
    *(uint8_t*)0x7fff001feefe = t302;
    *(uint8_t*)0x7fff001feefd = t303;
    *(uint8_t*)0x7fff001feefc = t304;
    *(uint8_t*)0x7fff001feefb = t305;
    *(uint8_t*)0x7fff001feefa = t306;
    *(uint8_t*)0x7fff001feef9 = t307;
    *(uint64_t*)0x7fff001feef8 = v2054;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v2250;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint64_t*)0x7fff001fef00 = v2398;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t308;
    *(uint8_t*)0x7fff001fef0e = t309;
    *(uint8_t*)0x7fff001fef0d = t310;
    *(uint8_t*)0x7fff001fef0c = t311;
    *(uint8_t*)0x7fff001fef0b = t312;
    *(uint8_t*)0x7fff001fef0a = t313;
    *(uint8_t*)0x7fff001fef09 = t314;
    *(uint64_t*)0x7fff001fef08 = v2051;

    // 0x1803901ce: mov qword ptr [rsp + 0xf8], rbx
    *(uint8_t*)0x7fff001fef37 = t315;
    *(uint8_t*)0x7fff001fef36 = t316;
    *(uint8_t*)0x7fff001fef35 = t317;
    *(uint8_t*)0x7fff001fef34 = t318;
    *(uint8_t*)0x7fff001fef33 = t319;
    *(uint8_t*)0x7fff001fef32 = t320;
    *(uint8_t*)0x7fff001fef31 = t321;
    *(uint64_t*)0x7fff001fef30 = v2247;

    // 0x1803901ef: mov qword ptr [rsp + 0x128], rsi
    *(uint8_t*)0x7fff001fef67 = t322;
    *(uint8_t*)0x7fff001fef66 = t323;
    *(uint8_t*)0x7fff001fef65 = t324;
    *(uint8_t*)0x7fff001fef64 = t325;
    *(uint8_t*)0x7fff001fef63 = t326;
    *(uint8_t*)0x7fff001fef62 = t327;
    *(uint8_t*)0x7fff001fef61 = t328;
    *(uint64_t*)0x7fff001fef60 = v2058;

    // 0x180390200: mov qword ptr [rsp + 0x140], r13
    *(uint8_t*)0x7fff001fef7f = t329;
    *(uint8_t*)0x7fff001fef7e = t330;
    *(uint8_t*)0x7fff001fef7d = t331;
    *(uint8_t*)0x7fff001fef7c = t332;
    *(uint8_t*)0x7fff001fef7b = t333;
    *(uint8_t*)0x7fff001fef7a = t334;
    *(uint8_t*)0x7fff001fef79 = t335;
    *(uint64_t*)0x7fff001fef78 = v2053;

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t336;
    *(uint8_t*)0x7fff001fefbe = t337;
    *(uint8_t*)0x7fff001fefbd = t338;
    *(uint8_t*)0x7fff001fefbc = t339;
    *(uint8_t*)0x7fff001fefbb = t340;
    *(uint8_t*)0x7fff001fefba = t341;
    *(uint8_t*)0x7fff001fefb9 = t342;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x1803e8702: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x18171c838: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x18171c849: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x18051294f: push rbp
    *(uint8_t*)0x7fff001fee37 = t336;
    *(uint8_t*)0x7fff001fee36 = t337;
    *(uint8_t*)0x7fff001fee35 = t338;
    *(uint8_t*)0x7fff001fee34 = t339;
    *(uint8_t*)0x7fff001fee33 = t340;
    *(uint8_t*)0x7fff001fee32 = t341;
    *(uint8_t*)0x7fff001fee31 = t342;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180512976: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x7b27b9634f9c3611;

    // 0x18051297c: mov qword ptr [rbp - 0xe8], rcx
    *(uint64_t*)0x7fff001fed48 = v2813;

    // 0x18051298f: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x7b27b9634f9c3612;

    // 0x18051299f: mov qword ptr [rbp - 0x18], r8
    *(uint64_t*)0x7fff001fee18 = v2792;

    // 0x1805129a9: mov qword ptr [rbp - 0x60], rcx
    *(uint64_t*)0x7fff001fedd0 = v2843;

    // 0x1805129be: mov qword ptr [rbp - 0x1a0], rdi
    *(uint64_t*)0x7fff001fec90 = v2887;

    // 0x1805129d4: mov qword ptr [rbp - 0x110], rsi
    *(uint64_t*)0x7fff001fed20 = v2914;

    // 0x1805129df: mov qword ptr [rbp - 0x118], rcx
    *(uint64_t*)0x7fff001fed18 = v2933;

    // 0x180512a7d: mov qword ptr [rbp - 0x50], rdx
    *(uint64_t*)0x7fff001fede0 = v2794;

    // 0x180512a84: mov qword ptr [rbp - 0x90], rcx
    *(uint64_t*)0x7fff001feda0 = v3120;

    // 0x180512a98: mov qword ptr [rbp - 0x130], r13
    *(uint64_t*)0x7fff001fed00 = v3140;

    // 0x180512ab4: mov qword ptr [rbp - 0xa8], rcx
    *(uint64_t*)0x7fff001fed88 = v3168;

    // 0x180512aea: mov qword ptr [rbp - 0x180], rcx
    *(uint64_t*)0x7fff001fecb0 = v3226;

    // 0x180512b01: mov qword ptr [rbp - 0xf0], r15
    *(uint64_t*)0x7fff001fed40 = v3054;

    // 0x180512b2d: mov qword ptr [rbp - 0x48], rdx
    *(uint64_t*)0x7fff001fede8 = v3201;

    // 0x180512b43: mov qword ptr [rbp - 0x178], rdx
    *(uint64_t*)0x7fff001fecb8 = v3339;

    // 0x180512b66: mov qword ptr [rbp - 0x108], rcx
    *(uint64_t*)0x7fff001fed28 = v3372;

    // 0x180512b72: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t343;
    *(uint8_t*)0x7fff001fee16 = t344;
    *(uint8_t*)0x7fff001fee15 = t345;
    *(uint8_t*)0x7fff001fee14 = t346;
    *(uint8_t*)0x7fff001fee13 = t347;
    *(uint8_t*)0x7fff001fee12 = t348;
    *(uint8_t*)0x7fff001fee11 = t349;
    *(uint64_t*)0x7fff001fee10 = v3385;

    // 0x180512b7b: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = t350;
    *(uint8_t*)0x7fff001fed16 = t351;
    *(uint8_t*)0x7fff001fed15 = t352;
    *(uint8_t*)0x7fff001fed14 = t353;
    *(uint8_t*)0x7fff001fed13 = t354;
    *(uint8_t*)0x7fff001fed12 = t355;
    *(uint8_t*)0x7fff001fed11 = t356;
    *(uint64_t*)0x7fff001fed10 = v3398;

    // 0x180512b87: mov qword ptr [rbp - 0xb8], rcx
    *(uint64_t*)0x7fff001fed78 = v3411;

    // 0x180512b93: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = t357;
    *(uint8_t*)0x7fff001fed0e = t358;
    *(uint8_t*)0x7fff001fed0d = t359;
    *(uint8_t*)0x7fff001fed0c = t360;
    *(uint8_t*)0x7fff001fed0b = t361;
    *(uint8_t*)0x7fff001fed0a = t362;
    *(uint8_t*)0x7fff001fed09 = t363;
    *(uint64_t*)0x7fff001fed08 = v3424;

    // 0x180512ba2: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = t364;
    *(uint8_t*)0x7fff001fecfe = t365;
    *(uint8_t*)0x7fff001fecfd = t366;
    *(uint8_t*)0x7fff001fecfc = t367;
    *(uint8_t*)0x7fff001fecfb = t368;
    *(uint8_t*)0x7fff001fecfa = t369;
    *(uint8_t*)0x7fff001fecf9 = t370;
    *(uint64_t*)0x7fff001fecf8 = v3437;

    // 0x180512bb1: mov qword ptr [rbp - 0x148], rcx
    *(uint64_t*)0x7fff001fece8 = v3450;

    // 0x180512bc0: mov qword ptr [rbp - 0x150], rcx
    *(uint8_t*)0x7fff001fece7 = t371;
    *(uint8_t*)0x7fff001fece6 = t372;
    *(uint8_t*)0x7fff001fece5 = t373;
    *(uint8_t*)0x7fff001fece4 = t374;
    *(uint8_t*)0x7fff001fece3 = t375;
    *(uint8_t*)0x7fff001fece2 = t376;
    *(uint8_t*)0x7fff001fece1 = t377;
    *(uint64_t*)0x7fff001fece0 = v3463;

    // 0x180512bcf: mov qword ptr [rbp - 0x158], rcx
    *(uint8_t*)0x7fff001fecdf = t378;
    *(uint8_t*)0x7fff001fecde = t379;
    *(uint8_t*)0x7fff001fecdd = t380;
    *(uint8_t*)0x7fff001fecdc = t381;
    *(uint8_t*)0x7fff001fecdb = t382;
    *(uint8_t*)0x7fff001fecda = t383;
    *(uint8_t*)0x7fff001fecd9 = t384;
    *(uint64_t*)0x7fff001fecd8 = v3476;

    // 0x180512bde: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = t385;
    *(uint8_t*)0x7fff001fed86 = t386;
    *(uint8_t*)0x7fff001fed85 = t387;
    *(uint8_t*)0x7fff001fed84 = t388;
    *(uint8_t*)0x7fff001fed83 = t389;
    *(uint8_t*)0x7fff001fed82 = t390;
    *(uint8_t*)0x7fff001fed81 = t391;
    *(uint64_t*)0x7fff001fed80 = v3489;

    // 0x180512bed: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = t392;
    *(uint8_t*)0x7fff001fed36 = t393;
    *(uint8_t*)0x7fff001fed35 = t394;
    *(uint8_t*)0x7fff001fed34 = t395;
    *(uint8_t*)0x7fff001fed33 = t396;
    *(uint8_t*)0x7fff001fed32 = t397;
    *(uint8_t*)0x7fff001fed31 = t398;
    *(uint64_t*)0x7fff001fed30 = v3502;

    // 0x180512bfc: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = t399;
    *(uint8_t*)0x7fff001fed3e = t400;
    *(uint8_t*)0x7fff001fed3d = t401;
    *(uint8_t*)0x7fff001fed3c = t402;
    *(uint8_t*)0x7fff001fed3b = t403;
    *(uint8_t*)0x7fff001fed3a = t404;
    *(uint8_t*)0x7fff001fed39 = t405;
    *(uint64_t*)0x7fff001fed38 = v3515;

    // 0x180512c0b: mov qword ptr [rbp - 0x190], rcx
    *(uint64_t*)0x7fff001feca0 = v3528;

    // 0x180512c1a: mov qword ptr [rbp - 0x188], rcx
    *(uint64_t*)0x7fff001feca8 = v3541;

    // 0x180512c29: mov qword ptr [rbp - 0x198], rcx
    *(uint64_t*)0x7fff001fec98 = v3554;

    // 0x180512c69: mov qword ptr [rcx + r10], r13
    *(uint64_t*)0x7fff001fec80 = v3140;

    // 0x180512c83: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180512c89: mov qword ptr [rbp - 0x168], rdx
    *(uint64_t*)0x7fff001fecc8 = v3676;

    // 0x180512d2b: mov qword ptr [rbp - 0x58], r14
    *(uint64_t*)0x7fff001fedd8 = v3693;

    // 0x180512d66: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v3938;

    // 0x180512d87: mov qword ptr [rbp - 0xa0], r12
    *(uint64_t*)0x7fff001fed90 = v2673;

    // 0x180512dac: cmp rcx, rdi
    *(bytes<0>*)<sym> = 0x6c11e0d177679a1c;

    // 0x180512de3: mov qword ptr [rbp - 0xe0], r11
    *(uint64_t*)0x7fff001fed50 = v4028;

    // 0x180512ded: mov qword ptr [rbp - 0x38], r8
    *(uint8_t*)0x7fff001fedff = t406;
    *(uint8_t*)0x7fff001fedfe = t407;
    *(uint8_t*)0x7fff001fedfd = t408;
    *(uint8_t*)0x7fff001fedfc = t409;
    *(uint8_t*)0x7fff001fedfb = t410;
    *(uint8_t*)0x7fff001fedfa = t411;
    *(uint8_t*)0x7fff001fedf9 = t412;
    *(uint64_t*)0x7fff001fedf8 = v4094;

    // 0x180512dfe: cmp rcx, rdi
    *(bytes<0>*)<sym> = 0xd039e403378a8aa2;

    // 0x180512e05: mov qword ptr [rbp - 0x98], r11
    *(uint64_t*)0x7fff001fed98 = v4130;

    // 0x180512e1d: mov qword ptr [rbp - 0x40], r12
    *(uint8_t*)0x7fff001fedf7 = t413;
    *(uint8_t*)0x7fff001fedf6 = t414;
    *(uint8_t*)0x7fff001fedf5 = t415;
    *(uint8_t*)0x7fff001fedf4 = t416;
    *(uint8_t*)0x7fff001fedf3 = t417;
    *(uint8_t*)0x7fff001fedf2 = t418;
    *(uint8_t*)0x7fff001fedf1 = t419;
    *(uint64_t*)0x7fff001fedf0 = v4164;

    // 0x180512ec2: mov qword ptr [rbp - 0x30], r8
    *(uint64_t*)0x7fff001fee00 = v4362;

    // 0x180512edb: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = t420;
    *(uint8_t*)0x7fff001fedbe = t421;
    *(uint8_t*)0x7fff001fedbd = t422;
    *(uint8_t*)0x7fff001fedbc = t423;
    *(uint8_t*)0x7fff001fedbb = t424;
    *(uint8_t*)0x7fff001fedba = t425;
    *(uint8_t*)0x7fff001fedb9 = t426;
    *(uint64_t*)0x7fff001fedb8 = v4397;

    // 0x180512f39: mov qword ptr [rbp - 0x160], r8
    *(uint64_t*)0x7fff001fecd0 = v4498;

    // 0x180512faf: mov qword ptr [rbp - 0x88], r15
    *(uint64_t*)0x7fff001feda8 = v4630;

    // 0x180512fd1: mov qword ptr [rbp - 0xd0], rcx
    *(uint64_t*)0x7fff001fed60 = v4663;

    // 0x180512ffe: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v4718;

    // 0x180513031: movups xmmword ptr [rcx + r9], xmm0
    *(uint128_t*)0x7fff001fec80 = 0xffffffffffffffff777f5feeb040984c;

    // 0x180513052: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v4826;

    // 0x180513089: mov qword ptr [rcx + r10], r15
    *(uint64_t*)0x7fff001fec80 = v4881;

    // 0x1805130ab: mov qword ptr [rbp - 0xd8], r10
    *(uint64_t*)0x7fff001fed58 = v4928;

    // 0x1805130f3: mov qword ptr [rbp - 0x170], r9
    *(uint8_t*)0x7fff001fecc7 = t427;
    *(uint8_t*)0x7fff001fecc6 = t428;
    *(uint8_t*)0x7fff001fecc5 = t429;
    *(uint8_t*)0x7fff001fecc4 = t430;
    *(uint8_t*)0x7fff001fecc3 = t431;
    *(uint8_t*)0x7fff001fecc2 = t432;
    *(uint8_t*)0x7fff001fecc1 = t433;
    *(uint64_t*)0x7fff001fecc0 = v5017;

    // 0x180513110: and r10d, edi
    *(bytes<0>*)<sym> = t434;

    // 0x180513113: mov qword ptr [rbp - 0x18], r10
    *(uint8_t*)0x7fff001fee1f = t435;
    *(uint8_t*)0x7fff001fee1e = t436;
    *(uint8_t*)0x7fff001fee1d = t437;
    *(uint8_t*)0x7fff001fee1c = t438;
    *(uint8_t*)0x7fff001fee1b = t439;
    *(uint8_t*)0x7fff001fee1a = t440;
    *(uint8_t*)0x7fff001fee19 = t441;
    *(uint64_t*)0x7fff001fee18 = v5064;

    // 0x1805131e3: mov qword ptr [rbp - 0x38], rdx
    *(uint64_t*)0x7fff001fedf8 = v5302;

    // 0x180513230: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x577ccf93b8834a8e;

    // 0x180513244: mov qword ptr [rbp - 0xc0], rsi
    *(uint64_t*)0x7fff001fed70 = v5411;

    // 0x18051327a: mov qword ptr [rbp - 0x140], r8
    *(uint64_t*)0x7fff001fecf0 = v5482;

    // 0x180513287: mov qword ptr [rbp - 0x10], rbx
    *(uint8_t*)0x7fff001fee27 = t442;
    *(uint8_t*)0x7fff001fee26 = t443;
    *(uint8_t*)0x7fff001fee25 = t444;
    *(uint8_t*)0x7fff001fee24 = t445;
    *(uint8_t*)0x7fff001fee23 = t446;
    *(uint8_t*)0x7fff001fee22 = t447;
    *(uint8_t*)0x7fff001fee21 = t448;
    *(uint64_t*)0x7fff001fee20 = v5319;

    // 0x18051329f: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v5539;

    // 0x1805132c7: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v5585;

    // 0x1805132cf: mov qword ptr [rbp - 0x70], rdx
    *(uint64_t*)0x7fff001fedc0 = v5598;

    // 0x1805132e3: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t449;
    *(uint8_t*)0x7fff001fedb6 = t450;
    *(uint8_t*)0x7fff001fedb5 = t451;
    *(uint8_t*)0x7fff001fedb4 = t452;
    *(uint8_t*)0x7fff001fedb3 = t453;
    *(uint8_t*)0x7fff001fedb2 = t454;
    *(uint8_t*)0x7fff001fedb1 = t455;
    *(uint64_t*)0x7fff001fedb0 = v5623;

    // 0x18051334c: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0xbfc33aaae6b6028c;

    // 0x18051338e: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x681a67cc7d2b119b;

    // 0x1805133d0: mov qword ptr [rcx + r10], r15
    *(uint8_t*)0x7fff001ff027 = t456;
    *(uint8_t*)0x7fff001ff026 = t457;
    *(uint8_t*)0x7fff001ff025 = t458;
    *(uint8_t*)0x7fff001ff024 = t459;
    *(uint8_t*)0x7fff001ff023 = t460;
    *(uint8_t*)0x7fff001ff022 = t461;
    *(uint8_t*)0x7fff001ff021 = t462;
    *(uint64_t*)0x7fff001ff020 = v5885;

    // 0x1805133eb: cmp r8, rax
    *(bytes<0>*)<sym> = 0x3d59b7dd9efcd742;

    // 0x180513432: mov qword ptr [rbp - 0xc8], r11
    *(uint64_t*)0x7fff001fed68 = v5004;

    // 0x18051343e: test r8d, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180513446: cmp r8w, bx
    *(bytes<0>*)<sym> = 0xf904;

    // 0x18051347f: cmp dx, r9w
    *(bytes<0>*)<sym> = 0xfa18;

    // 0x18051348b: test esi, 0x7ff
    *(bytes<0>*)<sym> = 0x5e8;

    // 0x18051349d: test edx, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1805134db: cmp rax, rcx
    *(bytes<0>*)<sym> = 0xffffffffb010b904;

    // 0x1805134e3: test r11d, r11d
    *(bytes<0>*)<sym> = 0x4fef46fc;

    // 0x1805134ec: cmp edx, eax
    *(bytes<0>*)<sym> = 0xffffffff;

    // 0x18051355a: mov qword ptr [rbp - 0x30], r11
    *(uint64_t*)0x7fff001fee00 = v6279;

    // 0x1805135e4: mov qword ptr [rbp - 0x78], r9
    *(uint64_t*)0x7fff001fedb8 = v6644;

    // 0x18051361a: cmp r8w, cx
    *(bytes<0>*)<sym> = 0x7c0;

    // 0x18051364b: cmp r13d, 0x201
    *(bytes<0>*)<sym> = 0x0;

    // 0x180513662: cmp ecx, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180513679: cmp dx, r8w
    *(bytes<0>*)<sym> = 0xf801;

    // 0x18051368f: cmp cx, 0x1f
    *(bytes<0>*)<sym> = 0xfff0;

    // 0x1805136a0: test ecx, 0x7e1
    *(bytes<0>*)<sym> = 0x7e1;

    // 0x1805136bb: cmp di, r9w
    *(bytes<0>*)<sym> = 0xffe1;

    // 0x1805136cd: cmp r13w, 0x1f
    *(bytes<0>*)<sym> = 0xfff0;

    // 0x1805136dc: cmp r9w, r12w
    *(bytes<0>*)<sym> = 0x1f;

    // 0x180513711: mov dword ptr [rbp - 0x70], edx
    *(uint32_t*)0x7fff001fedc0 = 0x1;

    // 0x180513725: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v7145;

    // 0x18051372f: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t463;
    *(uint8_t*)0x7fff001fedb6 = t464;
    *(uint8_t*)0x7fff001fedb5 = t465;
    *(uint8_t*)0x7fff001fedb4 = t466;
    *(uint8_t*)0x7fff001fedb3 = t467;
    *(uint8_t*)0x7fff001fedb2 = t468;
    *(uint8_t*)0x7fff001fedb1 = t469;
    *(uint64_t*)0x7fff001fedb0 = v7171;

    // 0x18051376b: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v7235;

    // 0x18051376f: movzx ecx, cl
    *(bytes<0>*)<sym> = t470;
    *(bytes<0>*)<sym> = t471;

    // 0x180513779: and ecx, r12d
    *(bytes<0>*)<sym> = t472;

    // 0x18051377f: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = t473;
    *(uint8_t*)0x7fff001fedce = t474;
    *(uint8_t*)0x7fff001fedcd = t475;
    *(uint8_t*)0x7fff001fedcc = t476;
    *(uint8_t*)0x7fff001fedcb = t477;
    *(uint8_t*)0x7fff001fedca = t478;
    *(uint8_t*)0x7fff001fedc9 = t479;
    *(uint64_t*)0x7fff001fedc8 = v7267;

    // 0x1805137ac: cmp rsi, r8
    *(bytes<0>*)<sym> = 0xffffffffffff0040;

    // 0x1805137bf: cmp r8, rsi
    *(bytes<0>*)<sym> = 0xffff;

    // 0x1805137fc: mov qword ptr [rax], r14
    *(uint8_t*)0x7fff001fee47 = t480;
    *(uint8_t*)0x7fff001fee46 = t481;
    *(uint8_t*)0x7fff001fee45 = t482;
    *(uint8_t*)0x7fff001fee44 = t483;
    *(uint8_t*)0x7fff001fee43 = t484;
    *(uint8_t*)0x7fff001fee42 = t485;
    *(uint8_t*)0x7fff001fee41 = t486;
    *(uint64_t*)0x7fff001fee40 = v7179;

    // 0x1805137ff: mov qword ptr [rax + 0x38], rdx
    *(uint8_t*)0x7fff001fee7f = t487;
    *(uint8_t*)0x7fff001fee7e = t488;
    *(uint8_t*)0x7fff001fee7d = t489;
    *(uint8_t*)0x7fff001fee7c = t490;
    *(uint8_t*)0x7fff001fee7b = t491;
    *(uint8_t*)0x7fff001fee7a = t492;
    *(uint8_t*)0x7fff001fee79 = t493;
    *(uint64_t*)0x7fff001fee78 = v7440;

    // 0x180513888: mov qword ptr [rbp - 0x90], rcx
    *(uint64_t*)0x7fff001feda0 = v7615;

    // 0x1805138cd: mov qword ptr [rax + 0x78], rdx
    *(uint8_t*)0x7fff001feebf = t494;
    *(uint8_t*)0x7fff001feebe = t495;
    *(uint8_t*)0x7fff001feebd = t496;
    *(uint8_t*)0x7fff001feebc = t497;
    *(uint8_t*)0x7fff001feebb = t498;
    *(uint8_t*)0x7fff001feeba = t499;
    *(uint8_t*)0x7fff001feeb9 = t500;
    *(uint64_t*)0x7fff001feeb8 = v7723;

    // 0x1805139a7: mov qword ptr [rax + 0x80], rdx
    *(uint8_t*)0x7fff001feec7 = t501;
    *(uint8_t*)0x7fff001feec6 = t502;
    *(uint8_t*)0x7fff001feec5 = t503;
    *(uint8_t*)0x7fff001feec4 = t504;
    *(uint8_t*)0x7fff001feec3 = t505;
    *(uint8_t*)0x7fff001feec2 = t506;
    *(uint8_t*)0x7fff001feec1 = t507;
    *(uint64_t*)0x7fff001feec0 = v7992;

    // 0x180513a36: mov qword ptr [rax + 0x88], rdx
    *(uint64_t*)0x7fff001feec8 = v8141;

    // 0x180513a66: mov qword ptr [rax + 0xb8], rsi
    *(uint8_t*)0x7fff001feeff = t508;
    *(uint8_t*)0x7fff001feefe = t509;
    *(uint8_t*)0x7fff001feefd = t510;
    *(uint8_t*)0x7fff001feefc = t511;
    *(uint8_t*)0x7fff001feefb = t512;
    *(uint8_t*)0x7fff001feefa = t513;
    *(uint8_t*)0x7fff001feef9 = t514;
    *(uint64_t*)0x7fff001feef8 = v8190;

    // 0x180513aa1: mov qword ptr [rax + 0xc8], rdx
    *(uint8_t*)0x7fff001fef0f = t515;
    *(uint8_t*)0x7fff001fef0e = t516;
    *(uint8_t*)0x7fff001fef0d = t517;
    *(uint8_t*)0x7fff001fef0c = t518;
    *(uint8_t*)0x7fff001fef0b = t519;
    *(uint8_t*)0x7fff001fef0a = t520;
    *(uint8_t*)0x7fff001fef09 = t521;
    *(uint64_t*)0x7fff001fef08 = v8254;

    // 0x180513b4a: mov qword ptr [r13 + 0xf0], rsi
    *(uint8_t*)0x7fff001fef37 = t522;
    *(uint8_t*)0x7fff001fef36 = t523;
    *(uint8_t*)0x7fff001fef35 = t524;
    *(uint8_t*)0x7fff001fef34 = t525;
    *(uint8_t*)0x7fff001fef33 = t526;
    *(uint8_t*)0x7fff001fef32 = t527;
    *(uint8_t*)0x7fff001fef31 = t528;
    *(uint64_t*)0x7fff001fef30 = v8416;

    // 0x180513c66: mov qword ptr [r12 + 0x120], r8
    *(uint8_t*)0x7fff001fef67 = t529;
    *(uint8_t*)0x7fff001fef66 = t530;
    *(uint8_t*)0x7fff001fef65 = t531;
    *(uint8_t*)0x7fff001fef64 = t532;
    *(uint8_t*)0x7fff001fef63 = t533;
    *(uint8_t*)0x7fff001fef62 = t534;
    *(uint8_t*)0x7fff001fef61 = t535;
    *(uint64_t*)0x7fff001fef60 = v8728;

    // 0x180513c6e: mov qword ptr [r12 + 0x138], rsi
    *(uint8_t*)0x7fff001fef7f = t536;
    *(uint8_t*)0x7fff001fef7e = t537;
    *(uint8_t*)0x7fff001fef7d = t538;
    *(uint8_t*)0x7fff001fef7c = t539;
    *(uint8_t*)0x7fff001fef7b = t540;
    *(uint8_t*)0x7fff001fef7a = t541;
    *(uint8_t*)0x7fff001fef79 = t542;
    *(uint64_t*)0x7fff001fef78 = v8495;

    // 0x180513ccf: mov qword ptr [r12 + 0x170], rdx
    *(uint64_t*)0x7fff001fefb0 = v8860;

    // 0x180513db0: or esi, edi
    *(bytes<0>*)<sym> = t543;

    // 0x180513ddc: mov qword ptr [r12 + 0x180], rcx
    *(uint64_t*)0x7fff001fefc0 = v9145;

    // 0x180513de4: mov qword ptr [r12 + 0x188], r8
    *(uint64_t*)0x7fff001fefc8 = v9153;

    // 0x180513e64: mov qword ptr [r12 + 0x190], rdx
    *(uint64_t*)0x7fff001fefd0 = v9290;

    // 0x180513f58: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t544;
    *(uint8_t*)0x7fff001fefde = t545;
    *(uint8_t*)0x7fff001fefdd = t546;
    *(uint8_t*)0x7fff001fefdc = t547;
    *(uint8_t*)0x7fff001fefdb = t548;
    *(uint8_t*)0x7fff001fefda = t549;
    *(uint8_t*)0x7fff001fefd9 = t550;
    *(uint64_t*)0x7fff001fefd8 = v9544;

    // 0x180513fb7: mov qword ptr [r12 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = t551;
    *(uint8_t*)0x7fff001fefe6 = t552;
    *(uint8_t*)0x7fff001fefe5 = t553;
    *(uint8_t*)0x7fff001fefe4 = t554;
    *(uint8_t*)0x7fff001fefe3 = t555;
    *(uint8_t*)0x7fff001fefe2 = t556;
    *(uint8_t*)0x7fff001fefe1 = t557;
    *(uint64_t*)0x7fff001fefe0 = v9637;

    // 0x180513fd3: mov qword ptr [r12 + 0x1a8], rax
    *(uint8_t*)0x7fff001fefef = t558;
    *(uint8_t*)0x7fff001fefee = t559;
    *(uint8_t*)0x7fff001fefed = t560;
    *(uint8_t*)0x7fff001fefec = t561;
    *(uint8_t*)0x7fff001fefeb = t562;
    *(uint8_t*)0x7fff001fefea = t563;
    *(uint8_t*)0x7fff001fefe9 = t564;
    *(uint64_t*)0x7fff001fefe8 = v9670;

    // 0x180513fe2: mov qword ptr [r12 + 0x1b0], r10
    *(uint8_t*)0x7fff001feff7 = t565;
    *(uint8_t*)0x7fff001feff6 = t566;
    *(uint8_t*)0x7fff001feff5 = t567;
    *(uint8_t*)0x7fff001feff4 = t568;
    *(uint8_t*)0x7fff001feff3 = t569;
    *(uint8_t*)0x7fff001feff2 = t570;
    *(uint8_t*)0x7fff001feff1 = t571;
    *(uint64_t*)0x7fff001feff0 = v9689;

    // 0x180019c40: push r15
    *(uint8_t*)0x7fff001feff7 = t572;
    *(uint8_t*)0x7fff001feff6 = t573;
    *(uint8_t*)0x7fff001feff5 = t574;
    *(uint8_t*)0x7fff001feff4 = t575;
    *(uint8_t*)0x7fff001feff3 = t576;
    *(uint8_t*)0x7fff001feff2 = t577;
    *(uint8_t*)0x7fff001feff1 = t578;
    *(uint64_t*)0x7fff001feff0 = v9952;

    // 0x180019c42: push r14
    *(uint8_t*)0x7fff001fefef = t579;
    *(uint8_t*)0x7fff001fefee = t580;
    *(uint8_t*)0x7fff001fefed = t581;
    *(uint8_t*)0x7fff001fefec = t582;
    *(uint8_t*)0x7fff001fefeb = t583;
    *(uint8_t*)0x7fff001fefea = t584;
    *(uint8_t*)0x7fff001fefe9 = t585;
    *(uint64_t*)0x7fff001fefe8 = v9956;

    // 0x180019c44: push r13
    *(uint8_t*)0x7fff001fefe7 = t586;
    *(uint8_t*)0x7fff001fefe6 = t587;
    *(uint8_t*)0x7fff001fefe5 = t588;
    *(uint8_t*)0x7fff001fefe4 = t589;
    *(uint8_t*)0x7fff001fefe3 = t590;
    *(uint8_t*)0x7fff001fefe2 = t591;
    *(uint8_t*)0x7fff001fefe1 = t592;
    *(uint64_t*)0x7fff001fefe0 = v9976;

    // 0x180019c46: push r12
    *(uint64_t*)0x7fff001fefd8 = v9966;

    // 0x180019c48: push rsi
    *(uint8_t*)0x7fff001fefd7 = t593;
    *(uint8_t*)0x7fff001fefd6 = t594;
    *(uint8_t*)0x7fff001fefd5 = t595;
    *(uint8_t*)0x7fff001fefd4 = t596;
    *(uint8_t*)0x7fff001fefd3 = t597;
    *(uint8_t*)0x7fff001fefd2 = t598;
    *(uint8_t*)0x7fff001fefd1 = t599;
    *(uint64_t*)0x7fff001fefd0 = v9972;

    // 0x180019c49: push rdi
    *(uint8_t*)0x7fff001fefcf = t600;
    *(uint8_t*)0x7fff001fefce = t601;
    *(uint8_t*)0x7fff001fefcd = t602;
    *(uint8_t*)0x7fff001fefcc = t603;
    *(uint8_t*)0x7fff001fefcb = t604;
    *(uint8_t*)0x7fff001fefca = t605;
    *(uint8_t*)0x7fff001fefc9 = t606;
    *(uint64_t*)0x7fff001fefc8 = v9930;

    // 0x180019c4a: push rbp
    *(uint8_t*)0x7fff001fefc7 = t607;
    *(uint8_t*)0x7fff001fefc6 = t608;
    *(uint8_t*)0x7fff001fefc5 = t609;
    *(uint8_t*)0x7fff001fefc4 = t610;
    *(uint8_t*)0x7fff001fefc3 = t611;
    *(uint8_t*)0x7fff001fefc2 = t612;
    *(uint8_t*)0x7fff001fefc1 = t613;
    *(uint64_t*)0x7fff001fefc0 = v9986;

    // 0x180019c4b: push rbx
    *(uint8_t*)0x7fff001fefbf = t614;
    *(uint8_t*)0x7fff001fefbe = t615;
    *(uint8_t*)0x7fff001fefbd = t616;
    *(uint8_t*)0x7fff001fefbc = t617;
    *(uint8_t*)0x7fff001fefbb = t618;
    *(uint8_t*)0x7fff001fefba = t619;
    *(uint8_t*)0x7fff001fefb9 = t620;
    *(uint64_t*)0x7fff001fefb8 = v9964;

    // 0x180019c83: test r14, r14
    *(bytes<0>*)<sym> = v10118;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t621;
    *(uint8_t*)0x7fff001fee4e = t622;
    *(uint8_t*)0x7fff001fee4d = t623;
    *(uint8_t*)0x7fff001fee4c = t624;
    *(uint8_t*)0x7fff001fee4b = t625;
    *(uint8_t*)0x7fff001fee4a = t626;
    *(uint8_t*)0x7fff001fee49 = t627;
    *(uint64_t*)0x7fff001fee48 = v10176;

    // 0x18039013b: push rax
    *(uint64_t*)0x7fff001fee30 = v9984;

    // 0x18039013e: mov qword ptr [rsp + 0x20], rax
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x0;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x0;
    *(uint64_t*)0x7fff001fee50 = v10245;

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
    *(uint8_t*)0x7fff001fee7f = t628;
    *(uint8_t*)0x7fff001fee7e = t629;
    *(uint8_t*)0x7fff001fee7d = t630;
    *(uint8_t*)0x7fff001fee7c = t631;
    *(uint8_t*)0x7fff001fee7b = t632;
    *(uint8_t*)0x7fff001fee7a = t633;
    *(uint8_t*)0x7fff001fee79 = t634;
    *(uint64_t*)0x7fff001fee78 = v10146;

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
    *(uint64_t*)0x7fff001fee28 = v10259;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t635;
    *(uint8_t*)0x7fff001fee26 = t636;
    *(uint8_t*)0x7fff001fee25 = t637;
    *(uint8_t*)0x7fff001fee24 = t638;
    *(uint8_t*)0x7fff001fee23 = t639;
    *(uint8_t*)0x7fff001fee22 = t640;
    *(uint8_t*)0x7fff001fee21 = t641;
    *(uint64_t*)0x7fff001fee20 = v10170;

    // 0x180390259: mov qword ptr [rsp + 0x70], rbx
    *(uint8_t*)0x7fff001fee97 = 0x0;
    *(uint8_t*)0x7fff001fee96 = 0x0;
    *(uint8_t*)0x7fff001fee95 = 0x0;
    *(uint8_t*)0x7fff001fee94 = 0x1;
    *(uint8_t*)0x7fff001fee93 = 0x7f;
    *(uint8_t*)0x7fff001fee92 = 0xff;
    *(uint8_t*)0x7fff001fee91 = 0xb6;
    *(uint64_t*)0x7fff001fee90 = v10370;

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
    *(uint8_t*)0x7fff001feebf = t642;
    *(uint8_t*)0x7fff001feebe = t643;
    *(uint8_t*)0x7fff001feebd = t644;
    *(uint8_t*)0x7fff001feebc = t645;
    *(uint8_t*)0x7fff001feebb = t646;
    *(uint8_t*)0x7fff001feeba = t647;
    *(uint8_t*)0x7fff001feeb9 = t648;
    *(uint64_t*)0x7fff001feeb8 = v10139;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint64_t*)0x7fff001feec0 = v10120;

    // 0x180390179: mov qword ptr [rsp + 0x90], r11
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint64_t*)0x7fff001feec8 = v9948;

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
    *(uint8_t*)0x7fff001feee7 = t649;
    *(uint8_t*)0x7fff001feee6 = t650;
    *(uint8_t*)0x7fff001feee5 = t651;
    *(uint8_t*)0x7fff001feee4 = t652;
    *(uint8_t*)0x7fff001feee3 = t653;
    *(uint8_t*)0x7fff001feee2 = t654;
    *(uint8_t*)0x7fff001feee1 = t655;
    *(uint64_t*)0x7fff001feee0 = v10191;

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
    *(uint8_t*)0x7fff001feeff = t656;
    *(uint8_t*)0x7fff001feefe = t657;
    *(uint8_t*)0x7fff001feefd = t658;
    *(uint8_t*)0x7fff001feefc = t659;
    *(uint8_t*)0x7fff001feefb = t660;
    *(uint8_t*)0x7fff001feefa = t661;
    *(uint8_t*)0x7fff001feef9 = t662;
    *(uint64_t*)0x7fff001feef8 = v10188;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v10386;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x7f;
    *(uint8_t*)0x7fff001fef04 = 0xff;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x1f;
    *(uint8_t*)0x7fff001fef01 = 0xf0;
    *(uint64_t*)0x7fff001fef00 = v10534;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t663;
    *(uint8_t*)0x7fff001fef0e = t664;
    *(uint8_t*)0x7fff001fef0d = t665;
    *(uint8_t*)0x7fff001fef0c = t666;
    *(uint8_t*)0x7fff001fef0b = t667;
    *(uint8_t*)0x7fff001fef0a = t668;
    *(uint8_t*)0x7fff001fef09 = t669;
    *(uint64_t*)0x7fff001fef08 = v9958;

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
    *(uint8_t*)0x7fff001fef37 = t670;
    *(uint8_t*)0x7fff001fef36 = t671;
    *(uint8_t*)0x7fff001fef35 = t672;
    *(uint8_t*)0x7fff001fef34 = t673;
    *(uint8_t*)0x7fff001fef33 = t674;
    *(uint8_t*)0x7fff001fef32 = t675;
    *(uint8_t*)0x7fff001fef31 = t676;
    *(uint64_t*)0x7fff001fef30 = v10383;

    // 0x1803901d6: mov qword ptr [rsp + 0x100], r12
    *(uint64_t*)0x7fff001fef38 = v10182;

    // 0x1803901de: movups xmmword ptr [rsp + 0x108], xmm15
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
    *(uint8_t*)0x7fff001fef67 = t677;
    *(uint8_t*)0x7fff001fef66 = t678;
    *(uint8_t*)0x7fff001fef65 = t679;
    *(uint8_t*)0x7fff001fef64 = t680;
    *(uint8_t*)0x7fff001fef63 = t681;
    *(uint8_t*)0x7fff001fef62 = t682;
    *(uint8_t*)0x7fff001fef61 = t683;
    *(uint64_t*)0x7fff001fef60 = v10179;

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
    *(uint8_t*)0x7fff001fef7f = t684;
    *(uint8_t*)0x7fff001fef7e = t685;
    *(uint8_t*)0x7fff001fef7d = t686;
    *(uint8_t*)0x7fff001fef7c = t687;
    *(uint8_t*)0x7fff001fef7b = t688;
    *(uint8_t*)0x7fff001fef7a = t689;
    *(uint8_t*)0x7fff001fef79 = t690;
    *(uint64_t*)0x7fff001fef78 = v10185;

    // 0x180390208: movups xmmword ptr [rsp + 0x148], xmm1
    *(uint8_t*)0x7fff001fef8f = 0x0;
    *(uint8_t*)0x7fff001fef8e = 0x0;
    *(uint8_t*)0x7fff001fef8d = 0x0;
    *(uint8_t*)0x7fff001fef8c = 0x0;
    *(uint8_t*)0x7fff001fef8b = 0x0;
    *(uint8_t*)0x7fff001fef8a = 0x0;
    *(uint8_t*)0x7fff001fef89 = 0x0;
    *(uint8_t*)0x7fff001fef88 = 0x0;
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x180390210: movups xmmword ptr [rsp + 0x158], xmm6
    *(uint128_t*)0x7fff001fef90 = 0x0;

    // 0x180390218: movups xmmword ptr [rsp + 0x168], xmm12
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint64_t*)0x7fff001fefb0 = v10547;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t691;
    *(uint8_t*)0x7fff001fefbe = t692;
    *(uint8_t*)0x7fff001fefbd = t693;
    *(uint8_t*)0x7fff001fefbc = t694;
    *(uint8_t*)0x7fff001fefbb = t695;
    *(uint8_t*)0x7fff001fefba = t696;
    *(uint8_t*)0x7fff001fefb9 = t697;
    *(uint64_t*)0x7fff001fefb8 = v10173;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x180390239: mov qword ptr [rsp + 0x198], r10
    *(uint64_t*)0x7fff001fefd0 = v9990;

    // 0x1803b25ad: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v10813;

    // 0x1812e7b4a: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v10846;

    // 0x1812e7b5b: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v10867;

    // 0x180c9aab4: push rbp
    *(uint8_t*)0x7fff001fee37 = t691;
    *(uint8_t*)0x7fff001fee36 = t692;
    *(uint8_t*)0x7fff001fee35 = t693;
    *(uint8_t*)0x7fff001fee34 = t694;
    *(uint8_t*)0x7fff001fee33 = t695;
    *(uint8_t*)0x7fff001fee32 = t696;
    *(uint8_t*)0x7fff001fee31 = t697;
    *(uint64_t*)0x7fff001fee30 = v10173;

    // 0x180c9aac6: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = 0x1b;
    *(uint8_t*)0x7fff001fed7e = 0x98;
    *(uint8_t*)0x7fff001fed7d = 0x2;
    *(uint8_t*)0x7fff001fed7c = 0x73;
    *(uint8_t*)0x7fff001fed7b = 0xa0;
    *(uint8_t*)0x7fff001fed7a = 0x3d;
    *(uint8_t*)0x7fff001fed79 = 0x5;
    *(uint64_t*)0x7fff001fed78 = v10930;

    // 0x180c9aad2: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t698;
    *(uint8_t*)0x7fff001fedfe = t699;
    *(uint8_t*)0x7fff001fedfd = t700;
    *(uint8_t*)0x7fff001fedfc = t701;
    *(uint8_t*)0x7fff001fedfb = t702;
    *(uint8_t*)0x7fff001fedfa = t703;
    *(uint8_t*)0x7fff001fedf9 = t704;
    *(uint64_t*)0x7fff001fedf8 = v10943;

    // 0x180c9aadb: mov qword ptr [rbp - 0x168], rax
    *(uint8_t*)0x7fff001feccf = t705;
    *(uint8_t*)0x7fff001fecce = t706;
    *(uint8_t*)0x7fff001feccd = t707;
    *(uint8_t*)0x7fff001feccc = t708;
    *(uint8_t*)0x7fff001feccb = t709;
    *(uint8_t*)0x7fff001fecca = t710;
    *(uint8_t*)0x7fff001fecc9 = t711;
    *(uint64_t*)0x7fff001fecc8 = v10956;

    // 0x180c9ab09: cmp r8, rax
    *(bytes<0>*)<sym> = 0x5f355b2fbad32c8f;

    // 0x180c9ab1c: cmp r8, rax
    *(bytes<0>*)<sym> = 0x5f355b2fbad32c90;

    // 0x180c9ab47: mov qword ptr [rbp - 0x198], r14
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x1;
    *(uint8_t*)0x7fff001fec9b = 0x7f;
    *(uint8_t*)0x7fff001fec9a = 0xff;
    *(uint8_t*)0x7fff001fec99 = 0xb6;
    *(uint64_t*)0x7fff001fec98 = v11045;

    // 0x180c9ab5c: mov qword ptr [rbp - 0x160], rsi
    *(uint8_t*)0x7fff001fecd7 = t712;
    *(uint8_t*)0x7fff001fecd6 = t713;
    *(uint8_t*)0x7fff001fecd5 = t714;
    *(uint8_t*)0x7fff001fecd4 = t715;
    *(uint8_t*)0x7fff001fecd3 = t716;
    *(uint8_t*)0x7fff001fecd2 = t717;
    *(uint8_t*)0x7fff001fecd1 = t718;
    *(uint64_t*)0x7fff001fecd0 = v11078;

    // 0x180c9ab6a: mov qword ptr [rbp - 0x170], rsi
    *(uint8_t*)0x7fff001fecc7 = 0x94;
    *(uint8_t*)0x7fff001fecc6 = 0xd0;
    *(uint8_t*)0x7fff001fecc5 = 0x49;
    *(uint8_t*)0x7fff001fecc4 = 0xbb;
    *(uint8_t*)0x7fff001fecc3 = 0x13;
    *(uint8_t*)0x7fff001fecc2 = 0x31;
    *(uint8_t*)0x7fff001fecc1 = 0x11;
    *(uint64_t*)0x7fff001fecc0 = v11091;

    // 0x180c9ab78: mov qword ptr [rbp - 0x178], rsi
    *(uint8_t*)0x7fff001fecbf = t719;
    *(uint8_t*)0x7fff001fecbe = t720;
    *(uint8_t*)0x7fff001fecbd = t721;
    *(uint8_t*)0x7fff001fecbc = t722;
    *(uint8_t*)0x7fff001fecbb = t723;
    *(uint8_t*)0x7fff001fecba = t724;
    *(uint8_t*)0x7fff001fecb9 = t725;
    *(uint64_t*)0x7fff001fecb8 = v11104;

    // 0x180c9ab86: mov qword ptr [rbp - 0x188], rsi
    *(uint8_t*)0x7fff001fecaf = t726;
    *(uint8_t*)0x7fff001fecae = t727;
    *(uint8_t*)0x7fff001fecad = t728;
    *(uint8_t*)0x7fff001fecac = t729;
    *(uint8_t*)0x7fff001fecab = t730;
    *(uint8_t*)0x7fff001fecaa = t731;
    *(uint8_t*)0x7fff001feca9 = t732;
    *(uint64_t*)0x7fff001feca8 = v11117;

    // 0x180c9ab94: mov qword ptr [rbp - 0x78], r13
    *(uint8_t*)0x7fff001fedbf = t733;
    *(uint8_t*)0x7fff001fedbe = t734;
    *(uint8_t*)0x7fff001fedbd = t735;
    *(uint8_t*)0x7fff001fedbc = t736;
    *(uint8_t*)0x7fff001fedbb = t737;
    *(uint8_t*)0x7fff001fedba = t738;
    *(uint8_t*)0x7fff001fedb9 = t739;
    *(uint64_t*)0x7fff001fedb8 = v11130;

    // 0x180c9ab9f: mov qword ptr [rbp - 0x190], rsi
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x60;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x4;
    *(uint64_t*)0x7fff001feca0 = v11143;

    // 0x180c9abad: mov qword ptr [rbp - 0x1a0], rsi
    *(uint8_t*)0x7fff001fec97 = t740;
    *(uint8_t*)0x7fff001fec96 = t741;
    *(uint8_t*)0x7fff001fec95 = t742;
    *(uint8_t*)0x7fff001fec94 = t743;
    *(uint8_t*)0x7fff001fec93 = t744;
    *(uint8_t*)0x7fff001fec92 = t745;
    *(uint8_t*)0x7fff001fec91 = t746;
    *(uint64_t*)0x7fff001fec90 = v11156;

    // 0x180c9abbb: mov qword ptr [rbp - 0x180], rsi
    *(uint8_t*)0x7fff001fecb7 = t747;
    *(uint8_t*)0x7fff001fecb6 = t748;
    *(uint8_t*)0x7fff001fecb5 = t749;
    *(uint8_t*)0x7fff001fecb4 = t750;
    *(uint8_t*)0x7fff001fecb3 = t751;
    *(uint8_t*)0x7fff001fecb2 = t752;
    *(uint8_t*)0x7fff001fecb1 = t753;
    *(uint64_t*)0x7fff001fecb0 = v11169;

    // 0x180c9abc9: mov qword ptr [rbp - 0x1b0], rsi
    *(uint8_t*)0x7fff001fec87 = 0x0;
    *(uint8_t*)0x7fff001fec86 = 0x0;
    *(uint8_t*)0x7fff001fec85 = 0x0;
    *(uint8_t*)0x7fff001fec84 = 0x0;
    *(uint8_t*)0x7fff001fec83 = 0x0;
    *(uint8_t*)0x7fff001fec82 = 0x0;
    *(uint8_t*)0x7fff001fec81 = 0x0;
    *(uint64_t*)0x7fff001fec80 = v11182;

    // 0x180c9abd7: mov qword ptr [rbp - 0x1a8], rsi
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x0;
    *(uint8_t*)0x7fff001fec8c = 0x0;
    *(uint8_t*)0x7fff001fec8b = 0x0;
    *(uint8_t*)0x7fff001fec8a = 0x0;
    *(uint8_t*)0x7fff001fec89 = 0x0;
    *(uint64_t*)0x7fff001fec88 = v11195;

    // 0x180c9abe5: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v11208;

    // 0x180c9abf0: mov qword ptr [rbp - 0xc0], rsi
    *(uint8_t*)0x7fff001fed77 = t754;
    *(uint8_t*)0x7fff001fed76 = t755;
    *(uint8_t*)0x7fff001fed75 = t756;
    *(uint8_t*)0x7fff001fed74 = t757;
    *(uint8_t*)0x7fff001fed73 = t758;
    *(uint8_t*)0x7fff001fed72 = t759;
    *(uint8_t*)0x7fff001fed71 = t760;
    *(uint64_t*)0x7fff001fed70 = v11221;

    // 0x180c9ac3e: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v11289;

    // 0x180c9ac6f: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v11343;

    // 0x180c9ac9d: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v11403;

    // 0x180c9accb: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v11463;

    // 0x180c9acf9: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v11523;

    // 0x180c9ad27: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v11583;

    // 0x180c9ad58: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v11645;

    // 0x180c9ad83: mov qword ptr [rbp - 0x98], r9
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v11011;

    // 0x180c9ad96: cmp rsi, r11
    *(bytes<0>*)<sym> = 0x3c52a2f3fa989395;

    // 0x180c9ad9d: mov qword ptr [rbp - 0x150], rdi
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v11727;

    // 0x180c9adb0: cmp rsi, r11
    *(bytes<0>*)<sym> = 0x3c52a2f3fa989396;

    // 0x180c9adf0: cmp rax, r13
    *(bytes<0>*)<sym> = 0xf04232847d37c56e;

    // 0x180c9adf7: mov qword ptr [rbp - 0x60], rsi
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v11833;

    // 0x180c9ae38: mov qword ptr [rbp - 0x50], r12
    *(uint64_t*)0x7fff001fede0 = v11934;

    // 0x180c9ae56: mov qword ptr [rbp - 0x48], rsi
    *(uint64_t*)0x7fff001fede8 = v11960;

    // 0x180c9aecb: mov qword ptr [rbp - 0x90], rdi
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v11757;

    // 0x180c9aed9: mov qword ptr [rbp - 0x108], rsi
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x7f;
    *(uint8_t*)0x7fff001fed2c = 0xff;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x1f;
    *(uint8_t*)0x7fff001fed29 = 0xf0;
    *(uint64_t*)0x7fff001fed28 = v12113;

    // 0x180c9aef3: mov qword ptr [rbp - 0x148], rbx
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x7f;
    *(uint8_t*)0x7fff001fecec = 0xff;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x1f;
    *(uint8_t*)0x7fff001fece9 = 0xf0;
    *(uint64_t*)0x7fff001fece8 = v10969;

    // 0x180c9af0d: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0x67;
    *(uint8_t*)0x7fff001fed86 = 0x5e;
    *(uint8_t*)0x7fff001fed85 = 0xbb;
    *(uint8_t*)0x7fff001fed84 = 0xa7;
    *(uint8_t*)0x7fff001fed83 = 0x5d;
    *(uint8_t*)0x7fff001fed82 = 0x8a;
    *(uint8_t*)0x7fff001fed81 = 0xfb;
    *(uint64_t*)0x7fff001fed80 = v12173;

    // 0x180c9af21: mov qword ptr [rbp - 0x40], r14
    *(uint8_t*)0x7fff001fedf7 = 0x80;
    *(uint8_t*)0x7fff001fedf6 = 0x72;
    *(uint8_t*)0x7fff001fedf5 = 0x1d;
    *(uint8_t*)0x7fff001fedf4 = 0xab;
    *(uint8_t*)0x7fff001fedf3 = 0xce;
    *(uint8_t*)0x7fff001fedf2 = 0xb2;
    *(uint8_t*)0x7fff001fedf1 = 0x44;
    *(uint64_t*)0x7fff001fedf0 = v12078;

    // 0x180c9af25: mov qword ptr [rbp - 0x158], rax
    *(uint8_t*)0x7fff001fecdf = 0x9b;
    *(uint8_t*)0x7fff001fecde = 0xfa;
    *(uint8_t*)0x7fff001fecdd = 0x7e;
    *(uint8_t*)0x7fff001fecdc = 0x6f;
    *(uint8_t*)0x7fff001fecdb = 0x90;
    *(uint8_t*)0x7fff001fecda = 0x8d;
    *(uint8_t*)0x7fff001fecd9 = 0xd5;
    *(uint64_t*)0x7fff001fecd8 = v12196;

    // 0x180c9af58: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v12285;

    // 0x180c9b04d: mov qword ptr [rbp - 0xf0], r12
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v12561;

    // 0x180c9b099: cmp r13, rax
    *(bytes<0>*)<sym> = 0x14a997c11f908cc8;

    // 0x180c9b161: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v12875;

    // 0x180c9b17c: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0x1b;
    *(uint8_t*)0x7fff001fed8e = 0x98;
    *(uint8_t*)0x7fff001fed8d = 0x2;
    *(uint8_t*)0x7fff001fed8c = 0x73;
    *(uint8_t*)0x7fff001fed8b = 0xa0;
    *(uint8_t*)0x7fff001fed8a = 0x3d;
    *(uint8_t*)0x7fff001fed89 = 0x5;
    *(uint64_t*)0x7fff001fed88 = v12905;

    // 0x180c9b189: mov qword ptr [rbp - 0x138], rbx
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v12924;

    // 0x180c9b1de: cmp r10, rax
    *(bytes<0>*)<sym> = 0xc0899d629f8a4b51;

    // 0x180c9b1f3: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v13045;

    // 0x180c9b20c: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v13062;

    // 0x180c9b225: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v13079;

    // 0x180c9b23e: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v13096;

    // 0x180c9b257: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v13113;

    // 0x180c9b270: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v13130;

    // 0x180c9b296: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v13153;

    // 0x180c9b2cc: mov qword ptr [rbp - 0x58], r8
    *(uint8_t*)0x7fff001feddf = 0x5b;
    *(uint8_t*)0x7fff001fedde = 0x51;
    *(uint8_t*)0x7fff001feddd = 0x3a;
    *(uint8_t*)0x7fff001feddc = 0x25;
    *(uint8_t*)0x7fff001feddb = 0x8e;
    *(uint8_t*)0x7fff001fedda = 0xfc;
    *(uint8_t*)0x7fff001fedd9 = 0x9c;
    *(uint64_t*)0x7fff001fedd8 = v13224;

    // 0x180c9b33f: mov qword ptr [rbp - 0xe0], rdi
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v13372;

    // 0x180c9b356: mov qword ptr [rbp - 0xe8], r15
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x7f;
    *(uint8_t*)0x7fff001fed4c = 0xff;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x1f;
    *(uint8_t*)0x7fff001fed49 = 0xee;
    *(uint64_t*)0x7fff001fed48 = v10928;

    // 0x180c9b370: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v13429;

    // 0x180c9b388: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0x3194f620988b356c;

    // 0x180c9b38f: mov byte ptr [rbp - 2], r8b
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x180c9b3ce: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x91b9f5a40894395e;

    // 0x180c9b3d8: mov dword ptr [rbp - 0x88], esi
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint32_t*)0x7fff001feda8 = 0x0;

    // 0x180c9b3eb: mov qword ptr [rbp - 0x28], rbx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v13145;

    // 0x180c9b426: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xe4041972a2749de5;

    // 0x180c9b42f: mov dword ptr [rbp - 0x84], edx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint32_t*)0x7fff001fedac = 0x0;

    // 0x180c9b461: mov qword ptr [rbp - 0x130], rdx
    *(uint8_t*)0x7fff001fed07 = 0xd1;
    *(uint8_t*)0x7fff001fed06 = 0xf7;
    *(uint8_t*)0x7fff001fed05 = 0xdf;
    *(uint8_t*)0x7fff001fed04 = 0x3b;
    *(uint8_t*)0x7fff001fed03 = 0x7a;
    *(uint8_t*)0x7fff001fed02 = 0xa0;
    *(uint8_t*)0x7fff001fed01 = 0x8c;
    *(uint64_t*)0x7fff001fed00 = v13719;

    // 0x180c9b468: mov qword ptr [rbp - 0xc8], r14
    *(uint8_t*)0x7fff001fed6f = 0x20;
    *(uint8_t*)0x7fff001fed6e = 0x1c;
    *(uint8_t*)0x7fff001fed6d = 0xa9;
    *(uint8_t*)0x7fff001fed6c = 0xcd;
    *(uint8_t*)0x7fff001fed6b = 0xa3;
    *(uint8_t*)0x7fff001fed6a = 0xb6;
    *(uint8_t*)0x7fff001fed69 = 0xa;
    *(uint64_t*)0x7fff001fed68 = v13427;

    // 0x180c9b473: mov qword ptr [rbp - 0xd0], r11
    *(uint8_t*)0x7fff001fed67 = 0xb1;
    *(uint8_t*)0x7fff001fed66 = 0x2;
    *(uint8_t*)0x7fff001fed65 = 0xf6;
    *(uint8_t*)0x7fff001fed64 = 0xaf;
    *(uint8_t*)0x7fff001fed63 = 0x22;
    *(uint8_t*)0x7fff001fed62 = 0xa7;
    *(uint8_t*)0x7fff001fed61 = 0xd4;
    *(uint64_t*)0x7fff001fed60 = v13446;

    // 0x180c9b491: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v13781;

    // 0x180c9b49d: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = 0xb1;
    *(uint8_t*)0x7fff001fed5e = 0x2;
    *(uint8_t*)0x7fff001fed5d = 0xf6;
    *(uint8_t*)0x7fff001fed5c = 0xaf;
    *(uint8_t*)0x7fff001fed5b = 0x22;
    *(uint8_t*)0x7fff001fed5a = 0xa7;
    *(uint8_t*)0x7fff001fed59 = 0xd4;
    *(uint64_t*)0x7fff001fed58 = v13803;

    // 0x180c9b520: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v13951;

    // 0x180c9b538: cmp rax, rcx
    *(bytes<0>*)<sym> = 0x8be5c485eefc9442;

    // 0x180c9b53f: mov dword ptr [rbp - 0x80], r11d
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint32_t*)0x7fff001fedb0 = 0x0;

    // 0x180c9b57c: cmp rdi, rax
    *(bytes<0>*)<sym> = 0xf61495b6295e68fa;

    // 0x180c9b582: mov byte ptr [rbp - 1], al
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x180c9b5b9: mov qword ptr [rsi + rcx], r15
    *(uint8_t*)0x7fff001fec77 = 0xa8;
    *(uint8_t*)0x7fff001fec76 = 0xa6;
    *(uint8_t*)0x7fff001fec75 = 0x3b;
    *(uint8_t*)0x7fff001fec74 = 0xe8;
    *(uint8_t*)0x7fff001fec73 = 0x71;
    *(uint8_t*)0x7fff001fec72 = 0x39;
    *(uint8_t*)0x7fff001fec71 = 0x9e;
    *(uint64_t*)0x7fff001fec70 = v14119;

    // 0x180c9b5dc: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x161a1f5b55cb466d;

    // 0x180c9b5e4: mov dword ptr [rbp - 0x7c], eax
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint32_t*)0x7fff001fedb4 = 0x0;

    // 0x180c9b621: mov qword ptr [r9 + rcx], rsi
    *(uint8_t*)0x7fff001ff027 = 0x0;
    *(uint8_t*)0x7fff001ff026 = 0x0;
    *(uint8_t*)0x7fff001ff025 = 0x0;
    *(uint8_t*)0x7fff001ff024 = 0x0;
    *(uint8_t*)0x7fff001ff023 = 0x0;
    *(uint8_t*)0x7fff001ff022 = 0x0;
    *(uint8_t*)0x7fff001ff021 = 0x0;
    *(uint64_t*)0x7fff001ff020 = v14236;

    // 0x180c9b682: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v14355;

    // 0x180c9b68c: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = 0xfa;
    *(uint8_t*)0x7fff001fede6 = 0xd1;
    *(uint8_t*)0x7fff001fede5 = 0xf5;
    *(uint8_t*)0x7fff001fede4 = 0x4;
    *(uint8_t*)0x7fff001fede3 = 0xed;
    *(uint8_t*)0x7fff001fede2 = 0xa0;
    *(uint8_t*)0x7fff001fede1 = 0xbf;
    *(uint64_t*)0x7fff001fede0 = v14379;

    // 0x180c9b70b: mov qword ptr [rbp - 0x38], r9
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v14528;

    // 0x180c9b719: mov qword ptr [r13], rax
    *(uint8_t*)0x7fff001fee47 = 0xfa;
    *(uint8_t*)0x7fff001fee46 = 0xd1;
    *(uint8_t*)0x7fff001fee45 = 0xf5;
    *(uint8_t*)0x7fff001fee44 = 0x4;
    *(uint8_t*)0x7fff001fee43 = 0xed;
    *(uint8_t*)0x7fff001fee42 = 0xa0;
    *(uint8_t*)0x7fff001fee41 = 0xbf;
    *(uint64_t*)0x7fff001fee40 = v14387;

    // 0x180c9b71d: mov qword ptr [r13 + 8], rsi
    *(uint8_t*)0x7fff001fee4f = t761;
    *(uint8_t*)0x7fff001fee4e = t762;
    *(uint8_t*)0x7fff001fee4d = t763;
    *(uint8_t*)0x7fff001fee4c = t764;
    *(uint8_t*)0x7fff001fee4b = t765;
    *(uint8_t*)0x7fff001fee4a = t766;
    *(uint8_t*)0x7fff001fee49 = t767;
    *(uint64_t*)0x7fff001fee48 = v14550;

    // 0x180c9b751: mov qword ptr [r13 + 0x38], rsi
    *(uint8_t*)0x7fff001fee7f = t768;
    *(uint8_t*)0x7fff001fee7e = t769;
    *(uint8_t*)0x7fff001fee7d = t770;
    *(uint8_t*)0x7fff001fee7c = t771;
    *(uint8_t*)0x7fff001fee7b = t772;
    *(uint8_t*)0x7fff001fee7a = t773;
    *(uint8_t*)0x7fff001fee79 = t774;
    *(uint64_t*)0x7fff001fee78 = v14634;

    // 0x180c9b7fe: mov qword ptr [r13 + 0x78], rsi
    *(uint8_t*)0x7fff001feebf = t775;
    *(uint8_t*)0x7fff001feebe = t776;
    *(uint8_t*)0x7fff001feebd = t777;
    *(uint8_t*)0x7fff001feebc = t778;
    *(uint8_t*)0x7fff001feebb = t779;
    *(uint8_t*)0x7fff001feeba = t780;
    *(uint8_t*)0x7fff001feeb9 = t781;
    *(uint64_t*)0x7fff001feeb8 = v14840;

    // 0x180c9b872: mov qword ptr [r13 + 0x80], r10
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0x7f;
    *(uint8_t*)0x7fff001feec4 = 0xff;
    *(uint8_t*)0x7fff001feec3 = 0x0;
    *(uint8_t*)0x7fff001feec2 = 0x1f;
    *(uint8_t*)0x7fff001feec1 = 0xf0;
    *(uint64_t*)0x7fff001feec0 = v14983;

    // 0x180c9b89a: mov qword ptr [r13 + 0xb8], rsi
    *(uint8_t*)0x7fff001feeff = t782;
    *(uint8_t*)0x7fff001feefe = t783;
    *(uint8_t*)0x7fff001feefd = t784;
    *(uint8_t*)0x7fff001feefc = t785;
    *(uint8_t*)0x7fff001feefb = t786;
    *(uint8_t*)0x7fff001feefa = t787;
    *(uint8_t*)0x7fff001feef9 = t788;
    *(uint64_t*)0x7fff001feef8 = v15034;

    // 0x180c9b8b9: mov qword ptr [r13 + 0xc8], rsi
    *(uint8_t*)0x7fff001fef0f = t789;
    *(uint8_t*)0x7fff001fef0e = t790;
    *(uint8_t*)0x7fff001fef0d = t791;
    *(uint8_t*)0x7fff001fef0c = t792;
    *(uint8_t*)0x7fff001fef0b = t793;
    *(uint8_t*)0x7fff001fef0a = t794;
    *(uint8_t*)0x7fff001fef09 = t795;
    *(uint64_t*)0x7fff001fef08 = v15069;

    // 0x180c9b90e: mov qword ptr [r13 + 0xf0], rsi
    *(uint8_t*)0x7fff001fef37 = t796;
    *(uint8_t*)0x7fff001fef36 = t797;
    *(uint8_t*)0x7fff001fef35 = t798;
    *(uint8_t*)0x7fff001fef34 = t799;
    *(uint8_t*)0x7fff001fef33 = t800;
    *(uint8_t*)0x7fff001fef32 = t801;
    *(uint8_t*)0x7fff001fef31 = t802;
    *(uint64_t*)0x7fff001fef30 = v15180;

    // 0x180c9b92d: mov qword ptr [r13 + 0xf8], rax
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x60;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x4;
    *(uint64_t*)0x7fff001fef38 = v15215;

    // 0x180c9b9a8: mov qword ptr [r13 + 0x120], rcx
    *(uint8_t*)0x7fff001fef67 = 0x0;
    *(uint8_t*)0x7fff001fef66 = 0x0;
    *(uint8_t*)0x7fff001fef65 = 0x0;
    *(uint8_t*)0x7fff001fef64 = 0x0;
    *(uint8_t*)0x7fff001fef63 = 0x0;
    *(uint8_t*)0x7fff001fef62 = 0x0;
    *(uint8_t*)0x7fff001fef61 = 0x0;
    *(uint64_t*)0x7fff001fef60 = v15382;

    // 0x180c9b9c3: mov qword ptr [r13 + 0x138], rax
    *(uint8_t*)0x7fff001fef7f = t803;
    *(uint8_t*)0x7fff001fef7e = t804;
    *(uint8_t*)0x7fff001fef7d = t805;
    *(uint8_t*)0x7fff001fef7c = t806;
    *(uint8_t*)0x7fff001fef7b = t807;
    *(uint8_t*)0x7fff001fef7a = t808;
    *(uint8_t*)0x7fff001fef79 = t809;
    *(uint64_t*)0x7fff001fef78 = v15417;

    // 0x180c9ba4e: mov qword ptr [r13 + 0x150], rax
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint64_t*)0x7fff001fef90 = v15587;

    // 0x180c9ba55: mov qword ptr [r13 + 0x158], rdx
    *(uint64_t*)0x7fff001fef98 = v15595;

    // 0x180c9ba5c: mov eax, dword ptr [rbp - 0x78]
    *(bytes<0>*)<sym> = t810;

    // 0x180c9bae7: mov qword ptr [r13 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t811;
    *(uint8_t*)0x7fff001fefb6 = t812;
    *(uint8_t*)0x7fff001fefb5 = t813;
    *(uint8_t*)0x7fff001fefb4 = t814;
    *(uint8_t*)0x7fff001fefb3 = t815;
    *(uint8_t*)0x7fff001fefb2 = t816;
    *(uint8_t*)0x7fff001fefb1 = t817;
    *(uint64_t*)0x7fff001fefb0 = v15796;

    // 0x180c9bb06: mov qword ptr [r13 + 0x178], rax
    *(uint8_t*)0x7fff001fefbf = t818;
    *(uint8_t*)0x7fff001fefbe = t819;
    *(uint8_t*)0x7fff001fefbd = t820;
    *(uint8_t*)0x7fff001fefbc = t821;
    *(uint8_t*)0x7fff001fefbb = t822;
    *(uint8_t*)0x7fff001fefba = t823;
    *(uint8_t*)0x7fff001fefb9 = t824;
    *(uint64_t*)0x7fff001fefb8 = v15831;

    // 0x180c9bb4d: mov qword ptr [r13 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v15910;

    // 0x180c9bb82: mov qword ptr [r13 + 0x1a0], rsi
    *(uint64_t*)0x7fff001fefe0 = v15962;

    // 0x180c9bbc8: mov qword ptr [r13 + 0x1a8], rdx
    *(uint64_t*)0x7fff001fefe8 = v16035;

    // 0x180c9bbe3: mov qword ptr [r13 + 0x1b0], rax
    *(uint64_t*)0x7fff001feff0 = v16064;

    // 0x1803ed9f2: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3e;
    *(uint8_t*)0x7fff001fee39 = 0xd9;
    *(uint64_t*)0x7fff001fee38 = 0x1803ed9f7;

    // 0x1803ed9ff: call 0x180019c40
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3e;
    *(uint8_t*)0x7fff001feff9 = 0xda;
    *(uint64_t*)0x7fff001feff8 = 0x1803eda04;

    // 0x180019c40: push r15
    *(uint8_t*)0x7fff001feff7 = t825;
    *(uint8_t*)0x7fff001feff6 = t826;
    *(uint8_t*)0x7fff001feff5 = t827;
    *(uint8_t*)0x7fff001feff4 = t828;
    *(uint8_t*)0x7fff001feff3 = t829;
    *(uint8_t*)0x7fff001feff2 = t830;
    *(uint8_t*)0x7fff001feff1 = t831;
    *(uint64_t*)0x7fff001feff0 = v16315;

    // 0x180019c42: push r14
    *(uint8_t*)0x7fff001fefef = t832;
    *(uint8_t*)0x7fff001fefee = t833;
    *(uint8_t*)0x7fff001fefed = t834;
    *(uint8_t*)0x7fff001fefec = t835;
    *(uint8_t*)0x7fff001fefeb = t836;
    *(uint8_t*)0x7fff001fefea = t837;
    *(uint8_t*)0x7fff001fefe9 = t838;
    *(uint64_t*)0x7fff001fefe8 = v16319;

    // 0x180019c44: push r13
    *(uint8_t*)0x7fff001fefe7 = t839;
    *(uint8_t*)0x7fff001fefe6 = t840;
    *(uint8_t*)0x7fff001fefe5 = t841;
    *(uint8_t*)0x7fff001fefe4 = t842;
    *(uint8_t*)0x7fff001fefe3 = t843;
    *(uint8_t*)0x7fff001fefe2 = t844;
    *(uint8_t*)0x7fff001fefe1 = t845;
    *(uint64_t*)0x7fff001fefe0 = v16339;

    // 0x180019c46: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v16329;

    // 0x180019c48: push rsi
    *(uint8_t*)0x7fff001fefd7 = 0x0;
    *(uint8_t*)0x7fff001fefd6 = 0x0;
    *(uint8_t*)0x7fff001fefd5 = 0x0;
    *(uint8_t*)0x7fff001fefd4 = 0x0;
    *(uint8_t*)0x7fff001fefd3 = 0x0;
    *(uint8_t*)0x7fff001fefd2 = 0x0;
    *(uint8_t*)0x7fff001fefd1 = 0x0;
    *(uint64_t*)0x7fff001fefd0 = v16335;

    // 0x180019c49: push rdi
    *(uint8_t*)0x7fff001fefcf = t846;
    *(uint8_t*)0x7fff001fefce = t847;
    *(uint8_t*)0x7fff001fefcd = t848;
    *(uint8_t*)0x7fff001fefcc = t849;
    *(uint8_t*)0x7fff001fefcb = t850;
    *(uint8_t*)0x7fff001fefca = t851;
    *(uint8_t*)0x7fff001fefc9 = t852;
    *(uint64_t*)0x7fff001fefc8 = v16293;

    // 0x180019c4a: push rbp
    *(uint8_t*)0x7fff001fefc7 = t853;
    *(uint8_t*)0x7fff001fefc6 = t854;
    *(uint8_t*)0x7fff001fefc5 = t855;
    *(uint8_t*)0x7fff001fefc4 = t856;
    *(uint8_t*)0x7fff001fefc3 = t857;
    *(uint8_t*)0x7fff001fefc2 = t858;
    *(uint8_t*)0x7fff001fefc1 = t859;
    *(uint64_t*)0x7fff001fefc0 = v16349;

    // 0x180019c4b: push rbx
    *(uint8_t*)0x7fff001fefbf = t860;
    *(uint8_t*)0x7fff001fefbe = t861;
    *(uint8_t*)0x7fff001fefbd = t862;
    *(uint8_t*)0x7fff001fefbc = t863;
    *(uint8_t*)0x7fff001fefbb = t864;
    *(uint8_t*)0x7fff001fefba = t865;
    *(uint8_t*)0x7fff001fefb9 = t866;
    *(uint64_t*)0x7fff001fefb8 = v16327;

    // 0x180019c83: test r14, r14
    *(bytes<0>*)<sym> = v16481;

    // 0x180019c9a: cmp r14, rcx
    *(bytes<0>*)<sym> = v16481;

    // 0x180019cad: mov qword ptr [rsp + 0x60], r15
    *(uint8_t*)0x7fff001fefb7 = t867;
    *(uint8_t*)0x7fff001fefb6 = t868;
    *(uint8_t*)0x7fff001fefb5 = t869;
    *(uint8_t*)0x7fff001fefb4 = t870;
    *(uint8_t*)0x7fff001fefb3 = t871;
    *(uint8_t*)0x7fff001fefb2 = t872;
    *(uint8_t*)0x7fff001fefb1 = t873;
    *(uint64_t*)0x7fff001fefb0 = v16475;

    // 0x180019cbb: mov qword ptr [rsp + 0x48], rcx
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint64_t*)0x7fff001fef98 = v16580;

    // 0x180019ce2: mov qword ptr [rsp + 0x30], rbp
    *(uint8_t*)0x7fff001fef87 = 0x0;
    *(uint8_t*)0x7fff001fef86 = 0x0;
    *(uint8_t*)0x7fff001fef85 = 0x7f;
    *(uint8_t*)0x7fff001fef84 = 0xff;
    *(uint8_t*)0x7fff001fef83 = 0x0;
    *(uint8_t*)0x7fff001fef82 = 0x1f;
    *(uint8_t*)0x7fff001fef81 = 0xf0;
    *(uint64_t*)0x7fff001fef80 = v16477;

    // 0x180019cea: mov ecx, r15d
    *(bytes<0>*)<sym> = t874;

    // 0x180019d14: cmp rbp, r8
    *(bytes<0>*)<sym> = 0xfffffffffffffffc;

    // 0x180019d17: mov qword ptr [rsp + 0x58], r8
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = v16599;

    // 0x180019d20: cmp rax, rcx
    *(bytes<0>*)<sym> = t875;

    // 0x180019d3f: mov qword ptr [rsp + 0x50], r9
    *(uint8_t*)0x7fff001fefa7 = t876;
    *(uint8_t*)0x7fff001fefa6 = t877;
    *(uint8_t*)0x7fff001fefa5 = t878;
    *(uint8_t*)0x7fff001fefa4 = t879;
    *(uint8_t*)0x7fff001fefa3 = t880;
    *(uint8_t*)0x7fff001fefa2 = t881;
    *(uint8_t*)0x7fff001fefa1 = t882;
    *(uint64_t*)0x7fff001fefa0 = v16321;

    // 0x180019d65: call r8
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x1;
    *(uint8_t*)0x7fff001fef4b = 0x80;
    *(uint8_t*)0x7fff001fef4a = 0x1;
    *(uint8_t*)0x7fff001fef49 = 0x9d;
    *(uint64_t*)0x7fff001fef48 = 0x180019d68;

    // 0xb0298e54db6806db: add byte ptr [rax], al
    *(uint8_t*)0x0 = t883;
    *(uint8_t*)0x0 = t883;

    // 0xb0298e54db6806dd: add byte ptr [rax], al
    *(uint8_t*)0x0 = t884;
    *(uint8_t*)0x0 = t884;

    // 0xb0298e54db6806df: add byte ptr [rax], al
    *(uint8_t*)0x0 = t885;
    *(uint8_t*)0x0 = t885;

    // 0xb0298e54db6806e1: add byte ptr [rax], al
    *(uint8_t*)0x0 = t886;
    *(uint8_t*)0x0 = t886;

    // 0xb0298e54db6806e3: add byte ptr [rax], al
    *(uint8_t*)0x0 = t887;
    *(uint8_t*)0x0 = t887;

    // 0xb0298e54db6806e5: add byte ptr [rax], al
    *(uint8_t*)0x0 = t888;
    *(uint8_t*)0x0 = t888;

    // 0xb0298e54db6806e7: add byte ptr [rax], al
    *(uint8_t*)0x0 = t889;
    *(uint8_t*)0x0 = t889;

    // 0xb0298e54db6806e9: add byte ptr [rax], al
    *(uint8_t*)0x0 = t890;
    *(uint8_t*)0x0 = t890;

    // 0xb0298e54db6806eb: add byte ptr [rax], al
    *(uint8_t*)0x0 = t891;
    *(uint8_t*)0x0 = t891;

    // 0xb0298e54db6806ed: add byte ptr [rax], al
    *(uint8_t*)0x0 = t892;
    *(uint8_t*)0x0 = t892;

    // 0xb0298e54db6806ef: add byte ptr [rax], al
    *(uint8_t*)0x0 = t893;
    *(uint8_t*)0x0 = t893;

    // 0xb0298e54db6806f1: add byte ptr [rax], al
    *(uint8_t*)0x0 = t894;
    *(uint8_t*)0x0 = t894;

    // 0xb0298e54db6806f3: add byte ptr [rax], al
    *(uint8_t*)0x0 = t895;
    *(uint8_t*)0x0 = t895;

    // 0xb0298e54db6806f5: add byte ptr [rax], al
    *(uint8_t*)0x0 = t896;
    *(uint8_t*)0x0 = t896;

    // 0xb0298e54db6806f7: add byte ptr [rax], al
    *(uint8_t*)0x0 = t897;
    *(uint8_t*)0x0 = t897;

    // 0xb0298e54db6806f9: add byte ptr [rax], al
    *(uint8_t*)0x0 = t898;
    *(uint8_t*)0x0 = t898;

    // 0xb0298e54db6806fb: add byte ptr [rax], al
    *(uint8_t*)0x0 = t899;
    *(uint8_t*)0x0 = t899;

    // 0xb0298e54db6806fd: add byte ptr [rax], al
    *(uint8_t*)0x0 = t900;
    *(uint8_t*)0x0 = t900;

    // 0xb0298e54db6806ff: add byte ptr [rax], al
    *(uint8_t*)0x0 = t901;
    *(uint8_t*)0x0 = t901;

    // 0xb0298e54db680701: add byte ptr [rax], al
    *(uint8_t*)0x0 = t902;
    *(uint8_t*)0x0 = t902;

    // 0xb0298e54db680703: add byte ptr [rax], al
    *(uint8_t*)0x0 = t903;
    *(uint8_t*)0x0 = t903;

    // 0xb0298e54db680705: add byte ptr [rax], al
    *(uint8_t*)0x0 = t904;
    *(uint8_t*)0x0 = t904;

    // 0xb0298e54db680707: add byte ptr [rax], al
    *(uint8_t*)0x0 = t905;
    *(uint8_t*)0x0 = t905;

    // 0xb0298e54db680709: add byte ptr [rax], al
    *(uint8_t*)0x0 = t906;
    *(uint8_t*)0x0 = t906;

    // 0xb0298e54db68070b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t907;
    *(uint8_t*)0x0 = t907;

    // 0xb0298e54db68070d: add byte ptr [rax], al
    *(uint8_t*)0x0 = t908;
    *(uint8_t*)0x0 = t908;

    // 0xb0298e54db68070f: add byte ptr [rax], al
    *(uint8_t*)0x0 = t909;
    *(uint8_t*)0x0 = t909;

    // 0xb0298e54db680711: add byte ptr [rax], al
    *(uint8_t*)0x0 = t910;
    *(uint8_t*)0x0 = t910;

    // 0xb0298e54db680713: add byte ptr [rax], al
    *(uint8_t*)0x0 = t911;
    *(uint8_t*)0x0 = t911;

    // 0xb0298e54db680715: add byte ptr [rax], al
    *(uint8_t*)0x0 = t912;
    *(uint8_t*)0x0 = t912;

    // 0xb0298e54db680717: add byte ptr [rax], al
    *(uint8_t*)0x0 = t913;
    *(uint8_t*)0x0 = t913;

    // 0xb0298e54db680719: add byte ptr [rax], al
    *(uint8_t*)0x0 = t914;
    *(uint8_t*)0x0 = t914;

    // 0xb0298e54db68071b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t915;
    *(uint8_t*)0x0 = t915;

    // 0xb0298e54db68071d: add byte ptr [rax], al
    *(uint8_t*)0x0 = t916;
    *(uint8_t*)0x0 = t916;

    // 0xb0298e54db68071f: add byte ptr [rax], al
    *(uint8_t*)0x0 = t917;
    *(uint8_t*)0x0 = t917;

    // 0xb0298e54db680721: add byte ptr [rax], al
    *(uint8_t*)0x0 = t918;
    *(uint8_t*)0x0 = t918;

    // 0xb0298e54db680723: add byte ptr [rax], al
    *(uint8_t*)0x0 = t919;
    *(uint8_t*)0x0 = t919;

    // 0xb0298e54db680725: add byte ptr [rax], al
    *(uint8_t*)0x0 = t920;
    *(uint8_t*)0x0 = t920;

    // 0xb0298e54db680727: add byte ptr [rax], al
    *(uint8_t*)0x0 = t921;
    *(uint8_t*)0x0 = t921;

    // 0xb0298e54db680729: add byte ptr [rax], al
    *(uint8_t*)0x0 = t922;
    *(uint8_t*)0x0 = t922;

    // 0xb0298e54db68072b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t923;
    *(uint8_t*)0x0 = t923;
```
