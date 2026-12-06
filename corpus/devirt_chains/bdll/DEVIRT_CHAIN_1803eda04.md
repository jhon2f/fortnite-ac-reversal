# Devirtualized pseudocode — chain bdll_1803eda04

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803eda04` |
| seed | `0xfad1f504eda0bf6e` |
| insns_emulated | `4000` |
| expected_insns | `1377` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x180c4856b` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 3544 |
| raw mem_writes | 4754 |
| stmts after lifting | 8298 |
| constant-only writes before fold | 5358 |
| constant-only writes after fold  | 5358 |
| byte-stores coalesced | 479 |
| stmts killed by DCE | 4515 |
| CSE duplicate RHS avoided | 56 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.18 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x27d7c1a8079c35e9
   r12 = 0x7fff001fee40
   r13 = 0x0
   rsp = 0x7fff001fece0
   rip = 0x180c48572
```

## CSE common sub-expressions

```
    t1 = (v3968 - v3706)
    t2 = (v3959 + v3970)
    t3 = (v3997 + v3978)
    t4 = (v4049 - v4007)
    t5 = (v3706 + v4007)
    t6 = (v4041 + v4051)
    t7 = (v4381 - v4383)
    t8 = (v4393 + v4383)
    t9 = (v4418 + v3970)
   t10 = (v4475 + v4427)
   t11 = (v4522 ^ v4518)
   t12 = (v4524 * v4518)
   t13 = (v4535 >> 0x3c)
   t14 = (v4544 >> 0x20)
   t15 = (v4546 >> (zext<64>(extract<7:0>(v4537)) & 0x3f))
   t16 = (v4562 ^ v4560)
   t17 = (v4564 * v4560)
   t18 = (v4575 >> 0x3c)
   t19 = (v4584 >> 0x20)
   t20 = (v4586 >> (zext<64>(extract<7:0>(v4577)) & 0x3f))
   t21 = (v4553 ^ v4531)
   t22 = (v4600 * v4518)
   t23 = (v4593 ^ v4571)
   t24 = (v4611 * v4560)
   t25 = (v4607 ^ v4618)
   t26 = (v4702 ^ v4695)
   t27 = concat(0x0, ((v4716 == 0) ? 0x1 : 0x0))
   t28 = (v4733 ^ v4731)
   t29 = (v4735 * v4731)
   t30 = (v4746 >> 0x3c)
   t31 = (v4755 >> 0x20)
   t32 = (v4757 >> (zext<64>(extract<7:0>(v4748)) & 0x3f))
   t33 = (v4764 ^ v4742)
   t34 = (v4792 * v4731)
   t35 = (v4799 ^ v4618)
   t36 = (v4810 ^ v4803)
   t37 = concat(0x0, ((v4824 == 0) ? 0x1 : 0x0))
   t38 = (v4841 ^ v4839)
   t39 = (v4843 * v4839)
   t40 = (v4854 >> 0x3c)
   t41 = (v4863 >> 0x20)
   t42 = (v4865 >> (zext<64>(extract<7:0>(v4856)) & 0x3f))
   t43 = (v4872 ^ v4850)
   t44 = (v4894 * v4839)
   t45 = (v4901 ^ v4618)
   t46 = (v4912 ^ v4905)
   t47 = concat(0x0, ((v4926 == 0) ? 0x1 : 0x0))
   t48 = (v4819 | v4711)
   t49 = (v4941 | v4921)
   t50 = concat(0x0, ((v4960 == 1) ? 0x1 : 0x0))
   t51 = (v4520 ^ v4964)
   t52 = (v4966 * v4964)
   t53 = (v4977 >> 0x3c)
   t54 = (v4986 >> 0x20)
   t55 = (v4988 >> (zext<64>(extract<7:0>(v4979)) & 0x3f))
   t56 = (v4995 ^ v4973)
   t57 = (v5006 * v4964)
   t58 = (v5013 ^ v4618)
   t59 = (v5043 - v5035)
   t60 = (v5053 + v5045)
   t61 = zext<?>(v5063)
   t62 = (v5055 * v5064)
   t63 = (v5082 + v5035)
   t64 = (v5292 - v5086)
   t65 = (v5500 - v5086)
   t66 = (v5529 + v5521)
   t67 = (v5575 - v5567)
   t68 = (v5621 - v5613)
   t69 = (v5086 + v3372)
   t70 = (v7117 + v7109)
   t71 = concat(0x0, (((v4824 == 0) ? 0x1 : 0x0) | v4938))
   t72 = concat(0x0, (((v4716 == 0) ? 0x1 : 0x0) | (((v4824 == 0) ? 0x1 : 0x0) | v4938)))
   t73 = (v7217 - v7219)
   t74 = zext<?>(v7254)
   t75 = zext<?>(v7259)
   t76 = (v7221 * v7267)
   t77 = (v7285 + v7219)
   t78 = (v7394 - v7289)
   t79 = (v7385 - v7289)
   t80 = (v7474 - v7472)
   t81 = (v7476 + v7484)
   t82 = (v7472 + v7498)
   t83 = -(v7502)
   t84 = (v7512 + v7484)
   t85 = (v7498 + v7532)
   t86 = (v7486 - v7536)
   t87 = (v7552 * v7554)
   t88 = (v7522 - v7532)
   t89 = (v7560 - v7556)
   t90 = (v7544 - v7556)
   t91 = (v7622 - v7520)
   t92 = (v7635 - v7532)
   t93 = (v7643 - v7556)
   t94 = (v7675 + v7667)
   t95 = (v7536 + v3140)
   t96 = (v7685 + v7556)
   t97 = (v7767 + v7765)
   t98 = (v7777 - v7771)
   t99 = (v7757 + v7779)
  t100 = (v7795 + v7771)
  t101 = (v7816 - v7799)
  t102 = (v7818 + v7809)
  t103 = (v7834 * v7767)
  t104 = (v7765 - v7799)
  t105 = (v7836 + v7840)
  t106 = (v7848 * v7554)
  t107 = (v7826 - v7856)
  t108 = (v7868 + v7860)
  t109 = (v7840 + v7767)
  t110 = (v7878 - v7856)
  t111 = (v7615 - v7799)
  t112 = (v7912 - v7856)
  t113 = (v7944 + v7936)
  t114 = (v7856 + v7799)
  t115 = (v7978 + v7970)
  t116 = (v8011 | v4928)
  t117 = (v8013 | v4718)
  t118 = (v8174 * v8167)
  t119 = (v8180 + v8176)
  t120 = (v8182 * v3463)
  t121 = (v8205 - v8207)
  t122 = (v8209 * v7267)
  t123 = -(v8207)
  t124 = (v8217 + v8207)
  t125 = (v8223 - v8217)
  t126 = (v8340 - v8350)
  t127 = (v8360 + v8352)
  t128 = (v8461 | v5064)
  t129 = (v8463 | v8309)
  t130 = (v8484 * v8444)
  t131 = (v8611 * v8613)
  t132 = (v8613 + v8619)
  t133 = (v8621 + v8582)
  t134 = (v8615 - v8645)
  t135 = (v8657 * v8665)
  t136 = (v8629 - v8645)
  t137 = (v8671 - v8667)
  t138 = (v8645 + v8576)
  t139 = (v8702 + v8667)
  t140 = (v8718 + v8710)
  t141 = zext<?>(v9088)
  t142 = (v9335 * v8764)
  t143 = (v9343 + v9329)
  t144 = (v9355 - v9347)
  t145 = (v9365 + v9357)
  t146 = (v9367 + v5482)
  t147 = (v9396 * v8764)
  t148 = (v9408 - v9404)
  t149 = (v9404 + v9394)
  t150 = (v8814 - v9347)
  t151 = (v9452 + v9385)
  t152 = (v9488 - v9472)
  t153 = (v9510 + v9502)
  t154 = (v9528 + v9520)
  t155 = (v9563 * v8764)
  t156 = (v9569 + v9565)
  t157 = (v9565 + v9436)
  t158 = (v9599 + v9591)
  t159 = (v9609 * v8764)
  t160 = (v9623 + v9615)
  t161 = (v9656 + v9418)
  t162 = (v9428 + v5017)
  t163 = (v9738 * v8764)
  t164 = (v9728 - v9746)
  t165 = (v9758 + v9750)
  t166 = (v9780 + v9772)
  t167 = (v9802 + v9794)
  t168 = (v9824 + v9816)
  t169 = (v9838 + v9746)
  t170 = (v9878 + v7171)
  t171 = (v9894 + v9886)
  t172 = (v10122 * v10120)
  t173 = (v10128 >> 0x20)
  t174 = (v10137 >> 0x3c)
  t175 = (v10130 >> (zext<64>(extract<7:0>(v10139)) & 0x3f))
  t176 = concat(extract<63:8>(v10383), 0x0)
  t177 = (v10987 - v10930)
  t178 = (v11045 - v11038)
  t179 = (v11074 + v11066)
  t180 = (v11148 + v11129)
  t181 = (v11169 + v11038)
  t182 = (v11361 - v11351)
  t183 = (v11376 + v11368)
  t184 = (v11425 - v11351)
  t185 = (v11432 - v11386)
  t186 = (v11448 + v11440)
  t187 = (v11351 + v11053)
  t188 = (v11458 + v11386)
  t189 = concat(extract<63:8>(v10383), 0x1)
  t190 = (v11980 + v11982)
  t191 = (v11990 - v11986)
  t192 = (v11986 + v12006)
  t193 = -(v14127)
  t194 = (v14154 - v14137)
  t195 = (v14396 + v11329)
  t196 = (v14398 - v14392)
  t197 = (v14392 + v14414)
  t198 = (v14392 + v11109)
  t199 = (v14432 - v14422)
  t200 = (v14439 - v14420)
  t201 = (v14390 - v14418)
  t202 = (v14479 + v14471)
  t203 = (v14489 + v14418)
  t204 = concat(extract<63:8>(v14539), 0x1)
  t205 = concat(extract<63:8>(v14539), 0x97)
  t206 = (v14631 - v14127)
  t207 = (v14713 - v14695)
  t208 = (v14715 - v14735)
  t209 = (v15080 - v15082)
  t210 = (v15283 + v15115)
  t211 = -(v15115)
  t212 = (v15308 + v15285)
  t213 = (v15465 - v15463)
  t214 = (v15467 - v15456)
  t215 = (v15485 + v15483)
  t216 = (v15906 * v15904)
  t217 = (v15912 >> 0x20)
  t218 = (v15921 >> 0x3c)
  t219 = (v15914 >> (zext<64>(extract<7:0>(v15923)) & 0x3f))
  t220 = concat(extract<63:8>(v16167), 0x1)
  t221 = concat(extract<63:8>(v16167), 0x9)
  t222 = (v19092 - v19094)
  t223 = (v19096 - v19085)
  t224 = (v19073 + v19104)
  t225 = (v19122 + v19104)
  t226 = (v19129 - v19139)
  t227 = (v19151 + v19143)
  t228 = (v19139 + v19085)
  t229 = (v19175 - v19161)
  t230 = (v19177 - v19094)
  t231 = (v19187 - v19171)
  t232 = (v19205 + v19203)
  t233 = (v19161 + v19185)
  t234 = (v19215 + v19171)
  t235 = (v19516 ^ v19512)
  t236 = (v19518 * v19512)
  t237 = (v19529 >> 0x3c)
  t238 = (v19538 >> 0x20)
  t239 = (v19540 >> (zext<64>(extract<7:0>(v19531)) & 0x3f))
  t240 = (v19547 ^ v19525)
  t241 = (v19562 * v19512)
  t242 = (v19575 ^ v19573)
  t243 = (v19577 * v19573)
  t244 = (v19588 >> 0x3c)
  t245 = (v19597 >> 0x20)
  t246 = (v19599 >> (zext<64>(extract<7:0>(v19590)) & 0x3f))
  t247 = (v19606 ^ v19584)
  t248 = (v19613 * v19573)
  t249 = (v19569 ^ v19620)
  t250 = (v19631 + v19624)
  t251 = (v19643 ^ v19641)
  t252 = (v19645 * v19641)
  t253 = (v19656 >> 0x3c)
  t254 = (v19665 >> 0x20)
  t255 = (v19667 >> (zext<64>(extract<7:0>(v19658)) & 0x3f))
  t256 = (v19674 ^ v19652)
  t257 = (v19681 * v19641)
  t258 = (v19688 ^ v19620)
  t259 = (v19701 ^ v19699)
  t260 = (v19703 * v19699)
  t261 = (v19714 >> 0x3c)
  t262 = (v19723 >> 0x20)
  t263 = (v19725 >> (zext<64>(extract<7:0>(v19716)) & 0x3f))
  t264 = (v19739 ^ v19692)
  t265 = (v19732 ^ v19710)
  t266 = (v19748 * v19699)
  t267 = (v19755 ^ v19620)
  t268 = (v19766 ^ v19759)
  t269 = (v19768 | v19741)
  t270 = concat(0x0, ((v19804 == 1) ? 0x1 : 0x0))
  t271 = (v19810 ^ v19808)
  t272 = (v19812 * v19808)
  t273 = (v19823 >> 0x3c)
  t274 = (v19832 >> 0x20)
  t275 = (v19834 >> (zext<64>(extract<7:0>(v19825)) & 0x3f))
  t276 = (v19841 ^ v19819)
  t277 = (v19848 * v19808)
  t278 = (v19855 ^ v19620)
  t279 = concat(0x0, ((v19881 == 1) ? 0x1 : 0x0))
  t280 = zext<?>(v19935)
  t281 = (v19633 * v19936)
  t282 = (v20112 - v20099)
  t283 = (v20124 + v20099)
  t284 = (v20315 - v20307)
  t285 = (v20325 + v20317)
  t286 = (v20547 - v20381)
  t287 = (v20744 - v20381)
  t288 = (v20746 - v20570)
  t289 = (v20762 + v20754)
  t290 = (v20883 + v20381)
  t291 = (v20859 - v20381)
  t292 = (v20893 - v20570)
  t293 = (v20917 - v20885)
  t294 = (v20954 + v20946)
  t295 = (v20885 + v17207)
  t296 = (v20980 + v20972)
  t297 = (v21024 * v21026)
  t298 = zext<?>(v21032)
  t299 = (v21026 - v21033)
  t300 = (v21028 - v21033)
  t301 = (v21051 - v21047)
  t302 = (v21035 - v21047)
  t303 = (v21047 + v21033)
  t304 = (v21163 + v21100)
  t305 = (v21358 - v21351)
  t306 = (v21376 - v21351)
  t307 = (v21378 - v21372)
  t308 = (v21360 - v21372)
  t309 = (v21372 + v21351)
  t310 = (v21416 + v21440)
  t311 = (v21432 - v21440)
  t312 = (v21924 - v21351)
  t313 = (v21926 - v21920)
  t314 = (v21998 + v17298)
  t315 = (v22016 - v22024)
  t316 = (v22081 - v22083)
  t317 = (v22142 * v19936)
  t318 = (v22148 + v22144)
  t319 = (v22166 - v22083)
  t320 = (v22162 + v22083)
  t321 = (v22168 - v22162)
  t322 = (v22085 - v22162)
  t323 = (v22144 - v22158)
  t324 = (v22226 + v22218)
  t325 = (v22246 + v22272)
  t326 = (v22262 - v22272)
  t327 = concat(extract<63:8>(v22178), 0x0)
  t328 = concat(extract<63:8>(v22178), 0x8)
  t329 = (v22333 * v22335)
  t330 = (v22335 - v22317)
  t331 = (v22341 + v22349)
  t332 = (v22381 - v22317)
  t333 = (v22389 + v22349)
  t334 = (v22765 * v19936)
  t335 = (v22779 + v22771)
  t336 = (v22771 - v22789)
  t337 = (v22801 + v22793)
  t338 = (v22823 + v22815)
  t339 = (v22767 + v17246)
  t340 = (v22837 + v22158)
  t341 = (v22853 + v22789)
  t342 = (v22885 + v22877)
  t343 = (v22887 + v21005)
  t344 = (v23121 * v23119)
  t345 = (v23127 >> 0x20)
  t346 = (v23136 >> 0x3c)
  t347 = (v23129 >> (zext<64>(extract<7:0>(v23138)) & 0x3f))
  t348 = concat(extract<63:8>(v23382), 0x1)
  t349 = extract<63:56>(v2059)
  t350 = extract<55:48>(v2059)
  t351 = extract<47:40>(v2059)
  t352 = extract<39:32>(v2059)
  t353 = extract<31:24>(v2059)
  t354 = extract<23:16>(v2059)
  t355 = extract<15:8>(v2059)
  t356 = extract<63:56>(v2050)
  t357 = extract<55:48>(v2050)
  t358 = extract<47:40>(v2050)
  t359 = extract<39:32>(v2050)
  t360 = extract<31:24>(v2050)
  t361 = extract<23:16>(v2050)
  t362 = extract<15:8>(v2050)
  t363 = extract<63:56>(v2056)
  t364 = extract<55:48>(v2056)
  t365 = extract<47:40>(v2056)
  t366 = extract<39:32>(v2056)
  t367 = extract<31:24>(v2056)
  t368 = extract<23:16>(v2056)
  t369 = extract<15:8>(v2056)
  t370 = extract<63:56>(v2048)
  t371 = extract<55:48>(v2048)
  t372 = extract<47:40>(v2048)
  t373 = extract<39:32>(v2048)
  t374 = extract<31:24>(v2048)
  t375 = extract<23:16>(v2048)
  t376 = extract<15:8>(v2048)
  t377 = extract<63:56>(v2049)
  t378 = extract<55:48>(v2049)
  t379 = extract<47:40>(v2049)
  t380 = extract<39:32>(v2049)
  t381 = extract<31:24>(v2049)
  t382 = extract<23:16>(v2049)
  t383 = extract<15:8>(v2049)
  t384 = extract<63:56>(v2055)
  t385 = extract<55:48>(v2055)
  t386 = extract<47:40>(v2055)
  t387 = extract<39:32>(v2055)
  t388 = extract<31:24>(v2055)
  t389 = extract<23:16>(v2055)
  t390 = extract<15:8>(v2055)
  t391 = extract<63:56>(v2054)
  t392 = extract<55:48>(v2054)
  t393 = extract<47:40>(v2054)
  t394 = extract<39:32>(v2054)
  t395 = extract<31:24>(v2054)
  t396 = extract<23:16>(v2054)
  t397 = extract<15:8>(v2054)
  t398 = extract<63:56>(v2051)
  t399 = extract<55:48>(v2051)
  t400 = extract<47:40>(v2051)
  t401 = extract<39:32>(v2051)
  t402 = extract<31:24>(v2051)
  t403 = extract<23:16>(v2051)
  t404 = extract<15:8>(v2051)
  t405 = extract<63:56>(v2247)
  t406 = extract<55:48>(v2247)
  t407 = extract<47:40>(v2247)
  t408 = extract<39:32>(v2247)
  t409 = extract<31:24>(v2247)
  t410 = extract<23:16>(v2247)
  t411 = extract<15:8>(v2247)
  t412 = extract<63:56>(v2058)
  t413 = extract<55:48>(v2058)
  t414 = extract<47:40>(v2058)
  t415 = extract<39:32>(v2058)
  t416 = extract<31:24>(v2058)
  t417 = extract<23:16>(v2058)
  t418 = extract<15:8>(v2058)
  t419 = extract<63:56>(v2053)
  t420 = extract<55:48>(v2053)
  t421 = extract<47:40>(v2053)
  t422 = extract<39:32>(v2053)
  t423 = extract<31:24>(v2053)
  t424 = extract<23:16>(v2053)
  t425 = extract<15:8>(v2053)
  t426 = extract<63:56>(v2057)
  t427 = extract<55:48>(v2057)
  t428 = extract<47:40>(v2057)
  t429 = extract<39:32>(v2057)
  t430 = extract<31:24>(v2057)
  t431 = extract<23:16>(v2057)
  t432 = extract<15:8>(v2057)
  t433 = extract<63:56>(v3385)
  t434 = extract<55:48>(v3385)
  t435 = extract<47:40>(v3385)
  t436 = extract<39:32>(v3385)
  t437 = extract<31:24>(v3385)
  t438 = extract<23:16>(v3385)
  t439 = extract<15:8>(v3385)
  t440 = extract<63:56>(v3398)
  t441 = extract<55:48>(v3398)
  t442 = extract<47:40>(v3398)
  t443 = extract<39:32>(v3398)
  t444 = extract<31:24>(v3398)
  t445 = extract<23:16>(v3398)
  t446 = extract<15:8>(v3398)
  t447 = extract<63:56>(v3424)
  t448 = extract<55:48>(v3424)
  t449 = extract<47:40>(v3424)
  t450 = extract<39:32>(v3424)
  t451 = extract<31:24>(v3424)
  t452 = extract<23:16>(v3424)
  t453 = extract<15:8>(v3424)
  t454 = extract<63:56>(v3437)
  t455 = extract<55:48>(v3437)
  t456 = extract<47:40>(v3437)
  t457 = extract<39:32>(v3437)
  t458 = extract<31:24>(v3437)
  t459 = extract<23:16>(v3437)
  t460 = extract<15:8>(v3437)
  t461 = extract<63:56>(v3463)
  t462 = extract<55:48>(v3463)
  t463 = extract<47:40>(v3463)
  t464 = extract<39:32>(v3463)
  t465 = extract<31:24>(v3463)
  t466 = extract<23:16>(v3463)
  t467 = extract<15:8>(v3463)
  t468 = extract<63:56>(v3476)
  t469 = extract<55:48>(v3476)
  t470 = extract<47:40>(v3476)
  t471 = extract<39:32>(v3476)
  t472 = extract<31:24>(v3476)
  t473 = extract<23:16>(v3476)
  t474 = extract<15:8>(v3476)
  t475 = extract<63:56>(v3489)
  t476 = extract<55:48>(v3489)
  t477 = extract<47:40>(v3489)
  t478 = extract<39:32>(v3489)
  t479 = extract<31:24>(v3489)
  t480 = extract<23:16>(v3489)
  t481 = extract<15:8>(v3489)
  t482 = extract<63:56>(v3502)
  t483 = extract<55:48>(v3502)
  t484 = extract<47:40>(v3502)
  t485 = extract<39:32>(v3502)
  t486 = extract<31:24>(v3502)
  t487 = extract<23:16>(v3502)
  t488 = extract<15:8>(v3502)
  t489 = extract<63:56>(v3515)
  t490 = extract<55:48>(v3515)
  t491 = extract<47:40>(v3515)
  t492 = extract<39:32>(v3515)
  t493 = extract<31:24>(v3515)
  t494 = extract<23:16>(v3515)
  t495 = extract<15:8>(v3515)
  t496 = extract<63:56>(v4094)
  t497 = extract<55:48>(v4094)
  t498 = extract<47:40>(v4094)
  t499 = extract<39:32>(v4094)
  t500 = extract<31:24>(v4094)
  t501 = extract<23:16>(v4094)
  t502 = extract<15:8>(v4094)
  t503 = extract<63:56>(v4164)
  t504 = extract<55:48>(v4164)
  t505 = extract<47:40>(v4164)
  t506 = extract<39:32>(v4164)
  t507 = extract<31:24>(v4164)
  t508 = extract<23:16>(v4164)
  t509 = extract<15:8>(v4164)
  t510 = extract<63:56>(v4397)
  t511 = extract<55:48>(v4397)
  t512 = extract<47:40>(v4397)
  t513 = extract<39:32>(v4397)
  t514 = extract<31:24>(v4397)
  t515 = extract<23:16>(v4397)
  t516 = extract<15:8>(v4397)
  t517 = extract<63:56>(v5017)
  t518 = extract<55:48>(v5017)
  t519 = extract<47:40>(v5017)
  t520 = extract<39:32>(v5017)
  t521 = extract<31:24>(v5017)
  t522 = extract<23:16>(v5017)
  t523 = extract<15:8>(v5017)
  t524 = (extract<31:0>(v4962) & 0x1)
  t525 = extract<63:56>(v5064)
  t526 = extract<55:48>(v5064)
  t527 = extract<47:40>(v5064)
  t528 = extract<39:32>(v5064)
  t529 = extract<31:24>(v5063)
  t530 = extract<23:16>(v5063)
  t531 = extract<15:8>(v5063)
  t532 = extract<63:56>(v5623)
  t533 = extract<55:48>(v5623)
  t534 = extract<47:40>(v5623)
  t535 = extract<39:32>(v5623)
  t536 = extract<31:24>(v5623)
  t537 = extract<23:16>(v5623)
  t538 = extract<15:8>(v5623)
  t539 = extract<63:56>(v5885)
  t540 = extract<55:48>(v5885)
  t541 = extract<47:40>(v5885)
  t542 = extract<39:32>(v5885)
  t543 = extract<31:24>(v5885)
  t544 = extract<23:16>(v5885)
  t545 = extract<15:8>(v5885)
  t546 = extract<63:56>(v7171)
  t547 = extract<55:48>(v7171)
  t548 = extract<47:40>(v7171)
  t549 = extract<39:32>(v7171)
  t550 = extract<31:24>(v7171)
  t551 = extract<23:16>(v7171)
  t552 = extract<15:8>(v7171)
  t553 = (((v4716 == 0) ? 0x1 : 0x0) | (((v4824 == 0) ? 0x1 : 0x0) | v4938))
  t554 = zext<?>(v7253)
  t555 = (v7254 & 0x1)
  t556 = extract<63:56>(v7267)
  t557 = extract<55:48>(v7267)
  t558 = extract<47:40>(v7267)
  t559 = extract<39:32>(v7267)
  t560 = extract<31:24>(v7259)
  t561 = extract<23:16>(v7259)
  t562 = extract<15:8>(v7259)
  t563 = extract<63:56>(v7179)
  t564 = extract<55:48>(v7179)
  t565 = extract<47:40>(v7179)
  t566 = extract<39:32>(v7179)
  t567 = extract<31:24>(v7179)
  t568 = extract<23:16>(v7179)
  t569 = extract<15:8>(v7179)
  t570 = extract<63:56>(v7440)
  t571 = extract<55:48>(v7440)
  t572 = extract<47:40>(v7440)
  t573 = extract<39:32>(v7440)
  t574 = extract<31:24>(v7440)
  t575 = extract<23:16>(v7440)
  t576 = extract<15:8>(v7440)
  t577 = extract<63:56>(v7723)
  t578 = extract<55:48>(v7723)
  t579 = extract<47:40>(v7723)
  t580 = extract<39:32>(v7723)
  t581 = extract<31:24>(v7723)
  t582 = extract<23:16>(v7723)
  t583 = extract<15:8>(v7723)
  t584 = extract<63:56>(v7992)
  t585 = extract<55:48>(v7992)
  t586 = extract<47:40>(v7992)
  t587 = extract<39:32>(v7992)
  t588 = extract<31:24>(v7992)
  t589 = extract<23:16>(v7992)
  t590 = extract<15:8>(v7992)
  t591 = extract<63:56>(v8190)
  t592 = extract<55:48>(v8190)
  t593 = extract<47:40>(v8190)
  t594 = extract<39:32>(v8190)
  t595 = extract<31:24>(v8190)
  t596 = extract<23:16>(v8190)
  t597 = extract<15:8>(v8190)
  t598 = extract<63:56>(v8254)
  t599 = extract<55:48>(v8254)
  t600 = extract<47:40>(v8254)
  t601 = extract<39:32>(v8254)
  t602 = extract<31:24>(v8254)
  t603 = extract<23:16>(v8254)
  t604 = extract<15:8>(v8254)
  t605 = extract<63:56>(v8416)
  t606 = extract<55:48>(v8416)
  t607 = extract<47:40>(v8416)
  t608 = extract<39:32>(v8416)
  t609 = extract<31:24>(v8416)
  t610 = extract<23:16>(v8416)
  t611 = extract<15:8>(v8416)
  t612 = extract<63:56>(v8728)
  t613 = extract<55:48>(v8728)
  t614 = extract<47:40>(v8728)
  t615 = extract<39:32>(v8728)
  t616 = extract<31:24>(v8728)
  t617 = extract<23:16>(v8728)
  t618 = extract<15:8>(v8728)
  t619 = extract<63:56>(v8495)
  t620 = extract<55:48>(v8495)
  t621 = extract<47:40>(v8495)
  t622 = extract<39:32>(v8495)
  t623 = extract<31:24>(v8495)
  t624 = extract<23:16>(v8495)
  t625 = extract<15:8>(v8495)
  t626 = (0x1 | v5063)
  t627 = extract<63:56>(v9544)
  t628 = extract<55:48>(v9544)
  t629 = extract<47:40>(v9544)
  t630 = extract<39:32>(v9544)
  t631 = extract<31:24>(v9544)
  t632 = extract<23:16>(v9544)
  t633 = extract<15:8>(v9544)
  t634 = extract<63:56>(v9637)
  t635 = extract<55:48>(v9637)
  t636 = extract<47:40>(v9637)
  t637 = extract<39:32>(v9637)
  t638 = extract<31:24>(v9637)
  t639 = extract<23:16>(v9637)
  t640 = extract<15:8>(v9637)
  t641 = extract<63:56>(v9670)
  t642 = extract<55:48>(v9670)
  t643 = extract<47:40>(v9670)
  t644 = extract<39:32>(v9670)
  t645 = extract<31:24>(v9670)
  t646 = extract<23:16>(v9670)
  t647 = extract<15:8>(v9670)
  t648 = extract<63:56>(v9689)
  t649 = extract<55:48>(v9689)
  t650 = extract<47:40>(v9689)
  t651 = extract<39:32>(v9689)
  t652 = extract<31:24>(v9689)
  t653 = extract<23:16>(v9689)
  t654 = extract<15:8>(v9689)
  t655 = extract<63:56>(v9952)
  t656 = extract<55:48>(v9952)
  t657 = extract<47:40>(v9952)
  t658 = extract<39:32>(v9952)
  t659 = extract<31:24>(v9952)
  t660 = extract<23:16>(v9952)
  t661 = extract<15:8>(v9952)
  t662 = extract<63:56>(v9956)
  t663 = extract<55:48>(v9956)
  t664 = extract<47:40>(v9956)
  t665 = extract<39:32>(v9956)
  t666 = extract<31:24>(v9956)
  t667 = extract<23:16>(v9956)
  t668 = extract<15:8>(v9956)
  t669 = extract<63:56>(v9976)
  t670 = extract<55:48>(v9976)
  t671 = extract<47:40>(v9976)
  t672 = extract<39:32>(v9976)
  t673 = extract<31:24>(v9976)
  t674 = extract<23:16>(v9976)
  t675 = extract<15:8>(v9976)
  t676 = extract<63:56>(v9972)
  t677 = extract<55:48>(v9972)
  t678 = extract<47:40>(v9972)
  t679 = extract<39:32>(v9972)
  t680 = extract<31:24>(v9972)
  t681 = extract<23:16>(v9972)
  t682 = extract<15:8>(v9972)
  t683 = extract<63:56>(v9930)
  t684 = extract<55:48>(v9930)
  t685 = extract<47:40>(v9930)
  t686 = extract<39:32>(v9930)
  t687 = extract<31:24>(v9930)
  t688 = extract<23:16>(v9930)
  t689 = extract<15:8>(v9930)
  t690 = extract<63:56>(v9986)
  t691 = extract<55:48>(v9986)
  t692 = extract<47:40>(v9986)
  t693 = extract<39:32>(v9986)
  t694 = extract<31:24>(v9986)
  t695 = extract<23:16>(v9986)
  t696 = extract<15:8>(v9986)
  t697 = extract<63:56>(v9964)
  t698 = extract<55:48>(v9964)
  t699 = extract<47:40>(v9964)
  t700 = extract<39:32>(v9964)
  t701 = extract<31:24>(v9964)
  t702 = extract<23:16>(v9964)
  t703 = extract<15:8>(v9964)
  t704 = extract<63:56>(v10176)
  t705 = extract<55:48>(v10176)
  t706 = extract<47:40>(v10176)
  t707 = extract<39:32>(v10176)
  t708 = extract<31:24>(v10176)
  t709 = extract<23:16>(v10176)
  t710 = extract<15:8>(v10176)
  t711 = extract<63:56>(v10146)
  t712 = extract<55:48>(v10146)
  t713 = extract<47:40>(v10146)
  t714 = extract<39:32>(v10146)
  t715 = extract<31:24>(v10146)
  t716 = extract<23:16>(v10146)
  t717 = extract<15:8>(v10146)
  t718 = extract<63:56>(v10170)
  t719 = extract<55:48>(v10170)
  t720 = extract<47:40>(v10170)
  t721 = extract<39:32>(v10170)
  t722 = extract<31:24>(v10170)
  t723 = extract<23:16>(v10170)
  t724 = extract<15:8>(v10170)
  t725 = extract<63:56>(v10139)
  t726 = extract<55:48>(v10139)
  t727 = extract<47:40>(v10139)
  t728 = extract<39:32>(v10139)
  t729 = extract<31:24>(v10139)
  t730 = extract<23:16>(v10139)
  t731 = extract<15:8>(v10139)
  t732 = extract<63:56>(v10191)
  t733 = extract<55:48>(v10191)
  t734 = extract<47:40>(v10191)
  t735 = extract<39:32>(v10191)
  t736 = extract<31:24>(v10191)
  t737 = extract<23:16>(v10191)
  t738 = extract<15:8>(v10191)
  t739 = extract<63:56>(v10188)
  t740 = extract<55:48>(v10188)
  t741 = extract<47:40>(v10188)
  t742 = extract<39:32>(v10188)
  t743 = extract<31:24>(v10188)
  t744 = extract<23:16>(v10188)
  t745 = extract<15:8>(v10188)
  t746 = extract<63:56>(v9958)
  t747 = extract<55:48>(v9958)
  t748 = extract<47:40>(v9958)
  t749 = extract<39:32>(v9958)
  t750 = extract<31:24>(v9958)
  t751 = extract<23:16>(v9958)
  t752 = extract<15:8>(v9958)
  t753 = extract<63:56>(v10383)
  t754 = extract<55:48>(v10383)
  t755 = extract<47:40>(v10383)
  t756 = extract<39:32>(v10383)
  t757 = extract<31:24>(v10383)
  t758 = extract<23:16>(v10383)
  t759 = extract<15:8>(v10383)
  t760 = extract<63:56>(v10179)
  t761 = extract<55:48>(v10179)
  t762 = extract<47:40>(v10179)
  t763 = extract<39:32>(v10179)
  t764 = extract<31:24>(v10179)
  t765 = extract<23:16>(v10179)
  t766 = extract<15:8>(v10179)
  t767 = extract<63:56>(v10185)
  t768 = extract<55:48>(v10185)
  t769 = extract<47:40>(v10185)
  t770 = extract<39:32>(v10185)
  t771 = extract<31:24>(v10185)
  t772 = extract<23:16>(v10185)
  t773 = extract<15:8>(v10185)
  t774 = extract<63:56>(v10173)
  t775 = extract<55:48>(v10173)
  t776 = extract<47:40>(v10173)
  t777 = extract<39:32>(v10173)
  t778 = extract<31:24>(v10173)
  t779 = extract<23:16>(v10173)
  t780 = extract<15:8>(v10173)
  t781 = extract<63:56>(v10930)
  t782 = extract<55:48>(v10930)
  t783 = extract<47:40>(v10930)
  t784 = extract<39:32>(v10930)
  t785 = extract<31:24>(v10930)
  t786 = extract<23:16>(v10930)
  t787 = extract<15:8>(v10930)
  t788 = extract<63:56>(v11150)
  t789 = extract<55:48>(v11150)
  t790 = extract<47:40>(v11150)
  t791 = extract<39:32>(v11150)
  t792 = extract<31:24>(v11150)
  t793 = extract<23:16>(v11150)
  t794 = extract<15:8>(v11150)
  t795 = extract<63:56>(v11236)
  t796 = extract<55:48>(v11236)
  t797 = extract<47:40>(v11236)
  t798 = extract<39:32>(v11236)
  t799 = extract<31:24>(v11236)
  t800 = extract<23:16>(v11236)
  t801 = extract<15:8>(v11236)
  t802 = extract<63:56>(v11262)
  t803 = extract<55:48>(v11262)
  t804 = extract<47:40>(v11262)
  t805 = extract<39:32>(v11262)
  t806 = extract<31:24>(v11262)
  t807 = extract<23:16>(v11262)
  t808 = extract<15:8>(v11262)
  t809 = extract<63:56>(v11288)
  t810 = extract<55:48>(v11288)
  t811 = extract<47:40>(v11288)
  t812 = extract<39:32>(v11288)
  t813 = extract<31:24>(v11288)
  t814 = extract<23:16>(v11288)
  t815 = extract<15:8>(v11288)
  t816 = extract<63:56>(v11301)
  t817 = extract<55:48>(v11301)
  t818 = extract<47:40>(v11301)
  t819 = extract<39:32>(v11301)
  t820 = extract<31:24>(v11301)
  t821 = extract<23:16>(v11301)
  t822 = extract<15:8>(v11301)
  t823 = extract<63:56>(v11314)
  t824 = extract<55:48>(v11314)
  t825 = extract<47:40>(v11314)
  t826 = extract<39:32>(v11314)
  t827 = extract<31:24>(v11314)
  t828 = extract<23:16>(v11314)
  t829 = extract<15:8>(v11314)
  t830 = extract<63:56>(v11329)
  t831 = extract<55:48>(v11329)
  t832 = extract<47:40>(v11329)
  t833 = extract<39:32>(v11329)
  t834 = extract<31:24>(v11329)
  t835 = extract<23:16>(v11329)
  t836 = extract<15:8>(v11329)
  t837 = extract<63:56>(v12033)
  t838 = extract<55:48>(v12033)
  t839 = extract<47:40>(v12033)
  t840 = extract<39:32>(v12033)
  t841 = extract<31:24>(v12033)
  t842 = extract<23:16>(v12033)
  t843 = extract<15:8>(v12033)
  t844 = extract<63:56>(v14137)
  t845 = extract<55:48>(v14137)
  t846 = extract<47:40>(v14137)
  t847 = extract<39:32>(v14137)
  t848 = extract<31:24>(v14137)
  t849 = extract<23:16>(v14137)
  t850 = extract<15:8>(v14137)
  t851 = extract<63:56>(v14285)
  t852 = extract<55:48>(v14285)
  t853 = extract<47:40>(v14285)
  t854 = extract<39:32>(v14285)
  t855 = extract<31:24>(v14285)
  t856 = extract<23:16>(v14285)
  t857 = extract<15:8>(v14285)
  t858 = extract<63:56>(v14539)
  t859 = extract<55:48>(v14539)
  t860 = extract<47:40>(v14539)
  t861 = extract<39:32>(v14539)
  t862 = extract<31:24>(v14539)
  t863 = extract<23:16>(v14539)
  t864 = extract<15:8>(v14539)
  t865 = extract<63:56>(v14672)
  t866 = extract<55:48>(v14672)
  t867 = extract<47:40>(v14672)
  t868 = extract<39:32>(v14672)
  t869 = extract<31:24>(v14672)
  t870 = extract<23:16>(v14672)
  t871 = extract<15:8>(v14672)
  t872 = extract<63:56>(v15096)
  t873 = extract<55:48>(v15096)
  t874 = extract<47:40>(v15096)
  t875 = extract<39:32>(v15096)
  t876 = extract<31:24>(v15096)
  t877 = extract<23:16>(v15096)
  t878 = extract<15:8>(v15096)
  t879 = extract<63:56>(v15312)
  t880 = extract<55:48>(v15312)
  t881 = extract<47:40>(v15312)
  t882 = extract<39:32>(v15312)
  t883 = extract<31:24>(v15312)
  t884 = extract<23:16>(v15312)
  t885 = extract<15:8>(v15312)
  t886 = extract<63:56>(v15356)
  t887 = extract<55:48>(v15356)
  t888 = extract<47:40>(v15356)
  t889 = extract<39:32>(v15356)
  t890 = extract<31:24>(v15356)
  t891 = extract<23:16>(v15356)
  t892 = extract<15:8>(v15356)
  t893 = extract<63:56>(v15736)
  t894 = extract<55:48>(v15736)
  t895 = extract<47:40>(v15736)
  t896 = extract<39:32>(v15736)
  t897 = extract<31:24>(v15736)
  t898 = extract<23:16>(v15736)
  t899 = extract<15:8>(v15736)
  t900 = extract<63:56>(v15740)
  t901 = extract<55:48>(v15740)
  t902 = extract<47:40>(v15740)
  t903 = extract<39:32>(v15740)
  t904 = extract<31:24>(v15740)
  t905 = extract<23:16>(v15740)
  t906 = extract<15:8>(v15740)
  t907 = extract<63:56>(v15760)
  t908 = extract<55:48>(v15760)
  t909 = extract<47:40>(v15760)
  t910 = extract<39:32>(v15760)
  t911 = extract<31:24>(v15760)
  t912 = extract<23:16>(v15760)
  t913 = extract<15:8>(v15760)
  t914 = extract<63:56>(v15756)
  t915 = extract<55:48>(v15756)
  t916 = extract<47:40>(v15756)
  t917 = extract<39:32>(v15756)
  t918 = extract<31:24>(v15756)
  t919 = extract<23:16>(v15756)
  t920 = extract<15:8>(v15756)
  t921 = extract<63:56>(v15714)
  t922 = extract<55:48>(v15714)
  t923 = extract<47:40>(v15714)
  t924 = extract<39:32>(v15714)
  t925 = extract<31:24>(v15714)
  t926 = extract<23:16>(v15714)
  t927 = extract<15:8>(v15714)
  t928 = extract<63:56>(v15748)
  t929 = extract<55:48>(v15748)
  t930 = extract<47:40>(v15748)
  t931 = extract<39:32>(v15748)
  t932 = extract<31:24>(v15748)
  t933 = extract<23:16>(v15748)
  t934 = extract<15:8>(v15748)
  t935 = extract<63:56>(v15960)
  t936 = extract<55:48>(v15960)
  t937 = extract<47:40>(v15960)
  t938 = extract<39:32>(v15960)
  t939 = extract<31:24>(v15960)
  t940 = extract<23:16>(v15960)
  t941 = extract<15:8>(v15960)
  t942 = extract<63:56>(v15930)
  t943 = extract<55:48>(v15930)
  t944 = extract<47:40>(v15930)
  t945 = extract<39:32>(v15930)
  t946 = extract<31:24>(v15930)
  t947 = extract<23:16>(v15930)
  t948 = extract<15:8>(v15930)
  t949 = extract<63:56>(v15954)
  t950 = extract<55:48>(v15954)
  t951 = extract<47:40>(v15954)
  t952 = extract<39:32>(v15954)
  t953 = extract<31:24>(v15954)
  t954 = extract<23:16>(v15954)
  t955 = extract<15:8>(v15954)
  t956 = extract<63:56>(v15923)
  t957 = extract<55:48>(v15923)
  t958 = extract<47:40>(v15923)
  t959 = extract<39:32>(v15923)
  t960 = extract<31:24>(v15923)
  t961 = extract<23:16>(v15923)
  t962 = extract<15:8>(v15923)
  t963 = extract<63:56>(v15975)
  t964 = extract<55:48>(v15975)
  t965 = extract<47:40>(v15975)
  t966 = extract<39:32>(v15975)
  t967 = extract<31:24>(v15975)
  t968 = extract<23:16>(v15975)
  t969 = extract<15:8>(v15975)
  t970 = extract<63:56>(v15972)
  t971 = extract<55:48>(v15972)
  t972 = extract<47:40>(v15972)
  t973 = extract<39:32>(v15972)
  t974 = extract<31:24>(v15972)
  t975 = extract<23:16>(v15972)
  t976 = extract<15:8>(v15972)
  t977 = extract<63:56>(v15742)
  t978 = extract<55:48>(v15742)
  t979 = extract<47:40>(v15742)
  t980 = extract<39:32>(v15742)
  t981 = extract<31:24>(v15742)
  t982 = extract<23:16>(v15742)
  t983 = extract<15:8>(v15742)
  t984 = extract<63:56>(v16167)
  t985 = extract<55:48>(v16167)
  t986 = extract<47:40>(v16167)
  t987 = extract<39:32>(v16167)
  t988 = extract<31:24>(v16167)
  t989 = extract<23:16>(v16167)
  t990 = extract<15:8>(v16167)
  t991 = extract<63:56>(v15963)
  t992 = extract<55:48>(v15963)
  t993 = extract<47:40>(v15963)
  t994 = extract<39:32>(v15963)
  t995 = extract<31:24>(v15963)
  t996 = extract<23:16>(v15963)
  t997 = extract<15:8>(v15963)
  t998 = extract<63:56>(v15969)
  t999 = extract<55:48>(v15969)
  t1000 = extract<47:40>(v15969)
  t1001 = extract<39:32>(v15969)
  t1002 = extract<31:24>(v15969)
  t1003 = extract<23:16>(v15969)
  t1004 = extract<15:8>(v15969)
  t1005 = extract<63:56>(v17220)
  t1006 = extract<55:48>(v17220)
  t1007 = extract<47:40>(v17220)
  t1008 = extract<39:32>(v17220)
  t1009 = extract<31:24>(v17220)
  t1010 = extract<23:16>(v17220)
  t1011 = extract<15:8>(v17220)
  t1012 = extract<63:56>(v17233)
  t1013 = extract<55:48>(v17233)
  t1014 = extract<47:40>(v17233)
  t1015 = extract<39:32>(v17233)
  t1016 = extract<31:24>(v17233)
  t1017 = extract<23:16>(v17233)
  t1018 = extract<15:8>(v17233)
  t1019 = extract<63:56>(v17259)
  t1020 = extract<55:48>(v17259)
  t1021 = extract<47:40>(v17259)
  t1022 = extract<39:32>(v17259)
  t1023 = extract<31:24>(v17259)
  t1024 = extract<23:16>(v17259)
  t1025 = extract<15:8>(v17259)
  t1026 = extract<63:56>(v17285)
  t1027 = extract<55:48>(v17285)
  t1028 = extract<47:40>(v17285)
  t1029 = extract<39:32>(v17285)
  t1030 = extract<31:24>(v17285)
  t1031 = extract<23:16>(v17285)
  t1032 = extract<15:8>(v17285)
  t1033 = extract<63:56>(v17298)
  t1034 = extract<55:48>(v17298)
  t1035 = extract<47:40>(v17298)
  t1036 = extract<39:32>(v17298)
  t1037 = extract<31:24>(v17298)
  t1038 = extract<23:16>(v17298)
  t1039 = extract<15:8>(v17298)
  t1040 = extract<63:56>(v17311)
  t1041 = extract<55:48>(v17311)
  t1042 = extract<47:40>(v17311)
  t1043 = extract<39:32>(v17311)
  t1044 = extract<31:24>(v17311)
  t1045 = extract<23:16>(v17311)
  t1046 = extract<15:8>(v17311)
  t1047 = extract<63:56>(v17324)
  t1048 = extract<55:48>(v17324)
  t1049 = extract<47:40>(v17324)
  t1050 = extract<39:32>(v17324)
  t1051 = extract<31:24>(v17324)
  t1052 = extract<23:16>(v17324)
  t1053 = extract<15:8>(v17324)
  t1054 = extract<63:56>(v17350)
  t1055 = extract<55:48>(v17350)
  t1056 = extract<47:40>(v17350)
  t1057 = extract<39:32>(v17350)
  t1058 = extract<31:24>(v17350)
  t1059 = extract<23:16>(v17350)
  t1060 = extract<15:8>(v17350)
  t1061 = extract<63:56>(v17363)
  t1062 = extract<55:48>(v17363)
  t1063 = extract<47:40>(v17363)
  t1064 = extract<39:32>(v17363)
  t1065 = extract<31:24>(v17363)
  t1066 = extract<23:16>(v17363)
  t1067 = extract<15:8>(v17363)
  t1068 = extract<63:56>(v17843)
  t1069 = extract<55:48>(v17843)
  t1070 = extract<47:40>(v17843)
  t1071 = extract<39:32>(v17843)
  t1072 = extract<31:24>(v17843)
  t1073 = extract<23:16>(v17843)
  t1074 = extract<15:8>(v17843)
  t1075 = extract<63:56>(v17971)
  t1076 = extract<55:48>(v17971)
  t1077 = extract<47:40>(v17971)
  t1078 = extract<39:32>(v17971)
  t1079 = extract<31:24>(v17971)
  t1080 = extract<23:16>(v17971)
  t1081 = extract<15:8>(v17971)
  t1082 = extract<63:56>(v19450)
  t1083 = extract<55:48>(v19450)
  t1084 = extract<47:40>(v19450)
  t1085 = extract<39:32>(v19450)
  t1086 = extract<31:24>(v19450)
  t1087 = extract<23:16>(v19450)
  t1088 = extract<15:8>(v19450)
  t1089 = (v19859 - v19866)
  t1090 = (extract<31:0>(v19885) & extract<31:0>(v19806))
  t1091 = extract<63:56>(v19936)
  t1092 = extract<55:48>(v19936)
  t1093 = extract<47:40>(v19936)
  t1094 = extract<39:32>(v19936)
  t1095 = extract<31:24>(v19935)
  t1096 = extract<23:16>(v19935)
  t1097 = extract<15:8>(v19935)
  t1098 = extract<63:56>(v21005)
  t1099 = extract<55:48>(v21005)
  t1100 = extract<47:40>(v21005)
  t1101 = extract<39:32>(v21005)
  t1102 = extract<31:24>(v21005)
  t1103 = extract<23:16>(v21005)
  t1104 = extract<15:8>(v21005)
  t1105 = extract<31:0>(v17259)
  t1106 = extract<63:56>(v21033)
  t1107 = extract<55:48>(v21033)
  t1108 = extract<47:40>(v21033)
  t1109 = extract<39:32>(v21033)
  t1110 = extract<63:56>(v21167)
  t1111 = extract<55:48>(v21167)
  t1112 = extract<47:40>(v21167)
  t1113 = extract<39:32>(v21167)
  t1114 = extract<31:24>(v21167)
  t1115 = extract<23:16>(v21167)
  t1116 = extract<15:8>(v21167)
  t1117 = extract<63:56>(v21466)
  t1118 = extract<55:48>(v21466)
  t1119 = extract<47:40>(v21466)
  t1120 = extract<39:32>(v21466)
  t1121 = extract<31:24>(v21466)
  t1122 = extract<23:16>(v21466)
  t1123 = extract<15:8>(v21466)
  t1124 = extract<63:56>(v21968)
  t1125 = extract<55:48>(v21968)
  t1126 = extract<47:40>(v21968)
  t1127 = extract<39:32>(v21968)
  t1128 = extract<31:24>(v21968)
  t1129 = extract<23:16>(v21968)
  t1130 = extract<15:8>(v21968)
  t1131 = extract<63:56>(v22060)
  t1132 = extract<55:48>(v22060)
  t1133 = extract<47:40>(v22060)
  t1134 = extract<39:32>(v22060)
  t1135 = extract<31:24>(v22060)
  t1136 = extract<23:16>(v22060)
  t1137 = extract<15:8>(v22060)
  t1138 = extract<63:56>(v22296)
  t1139 = extract<55:48>(v22296)
  t1140 = extract<47:40>(v22296)
  t1141 = extract<39:32>(v22296)
  t1142 = extract<31:24>(v22296)
  t1143 = extract<23:16>(v22296)
  t1144 = extract<15:8>(v22296)
  t1145 = extract<63:56>(v22951)
  t1146 = extract<55:48>(v22951)
  t1147 = extract<47:40>(v22951)
  t1148 = extract<39:32>(v22951)
  t1149 = extract<31:24>(v22951)
  t1150 = extract<23:16>(v22951)
  t1151 = extract<15:8>(v22951)
  t1152 = extract<63:56>(v22955)
  t1153 = extract<55:48>(v22955)
  t1154 = extract<47:40>(v22955)
  t1155 = extract<39:32>(v22955)
  t1156 = extract<31:24>(v22955)
  t1157 = extract<23:16>(v22955)
  t1158 = extract<15:8>(v22955)
  t1159 = extract<63:56>(v22975)
  t1160 = extract<55:48>(v22975)
  t1161 = extract<47:40>(v22975)
  t1162 = extract<39:32>(v22975)
  t1163 = extract<31:24>(v22975)
  t1164 = extract<23:16>(v22975)
  t1165 = extract<15:8>(v22975)
  t1166 = extract<63:56>(v22929)
  t1167 = extract<55:48>(v22929)
  t1168 = extract<47:40>(v22929)
  t1169 = extract<39:32>(v22929)
  t1170 = extract<31:24>(v22929)
  t1171 = extract<23:16>(v22929)
  t1172 = extract<15:8>(v22929)
  t1173 = extract<63:56>(v22963)
  t1174 = extract<55:48>(v22963)
  t1175 = extract<47:40>(v22963)
  t1176 = extract<39:32>(v22963)
  t1177 = extract<31:24>(v22963)
  t1178 = extract<23:16>(v22963)
  t1179 = extract<15:8>(v22963)
  t1180 = extract<63:56>(v23175)
  t1181 = extract<55:48>(v23175)
  t1182 = extract<47:40>(v23175)
  t1183 = extract<39:32>(v23175)
  t1184 = extract<31:24>(v23175)
  t1185 = extract<23:16>(v23175)
  t1186 = extract<15:8>(v23175)
  t1187 = extract<63:56>(v23145)
  t1188 = extract<55:48>(v23145)
  t1189 = extract<47:40>(v23145)
  t1190 = extract<39:32>(v23145)
  t1191 = extract<31:24>(v23145)
  t1192 = extract<23:16>(v23145)
  t1193 = extract<15:8>(v23145)
  t1194 = extract<63:56>(v23169)
  t1195 = extract<55:48>(v23169)
  t1196 = extract<47:40>(v23169)
  t1197 = extract<39:32>(v23169)
  t1198 = extract<31:24>(v23169)
  t1199 = extract<23:16>(v23169)
  t1200 = extract<15:8>(v23169)
  t1201 = extract<63:56>(v23138)
  t1202 = extract<55:48>(v23138)
  t1203 = extract<47:40>(v23138)
  t1204 = extract<39:32>(v23138)
  t1205 = extract<31:24>(v23138)
  t1206 = extract<23:16>(v23138)
  t1207 = extract<15:8>(v23138)
  t1208 = extract<63:56>(v23190)
  t1209 = extract<55:48>(v23190)
  t1210 = extract<47:40>(v23190)
  t1211 = extract<39:32>(v23190)
  t1212 = extract<31:24>(v23190)
  t1213 = extract<23:16>(v23190)
  t1214 = extract<15:8>(v23190)
  t1215 = extract<63:56>(v23187)
  t1216 = extract<55:48>(v23187)
  t1217 = extract<47:40>(v23187)
  t1218 = extract<39:32>(v23187)
  t1219 = extract<31:24>(v23187)
  t1220 = extract<23:16>(v23187)
  t1221 = extract<15:8>(v23187)
  t1222 = extract<63:56>(v22957)
  t1223 = extract<55:48>(v22957)
  t1224 = extract<47:40>(v22957)
  t1225 = extract<39:32>(v22957)
  t1226 = extract<31:24>(v22957)
  t1227 = extract<23:16>(v22957)
  t1228 = extract<15:8>(v22957)
  t1229 = extract<63:56>(v23382)
  t1230 = extract<55:48>(v23382)
  t1231 = extract<47:40>(v23382)
  t1232 = extract<39:32>(v23382)
  t1233 = extract<31:24>(v23382)
  t1234 = extract<23:16>(v23382)
  t1235 = extract<15:8>(v23382)
  t1236 = extract<63:56>(v23184)
  t1237 = extract<55:48>(v23184)
  t1238 = extract<47:40>(v23184)
  t1239 = extract<39:32>(v23184)
  t1240 = extract<31:24>(v23184)
  t1241 = extract<23:16>(v23184)
  t1242 = extract<15:8>(v23184)
  t1243 = extract<63:56>(v24435)
  t1244 = extract<55:48>(v24435)
  t1245 = extract<47:40>(v24435)
  t1246 = extract<39:32>(v24435)
  t1247 = extract<31:24>(v24435)
  t1248 = extract<23:16>(v24435)
  t1249 = extract<15:8>(v24435)
  t1250 = extract<63:56>(v24448)
  t1251 = extract<55:48>(v24448)
  t1252 = extract<47:40>(v24448)
  t1253 = extract<39:32>(v24448)
  t1254 = extract<31:24>(v24448)
  t1255 = extract<23:16>(v24448)
  t1256 = extract<15:8>(v24448)
  t1257 = extract<63:56>(v24474)
  t1258 = extract<55:48>(v24474)
  t1259 = extract<47:40>(v24474)
  t1260 = extract<39:32>(v24474)
  t1261 = extract<31:24>(v24474)
  t1262 = extract<23:16>(v24474)
  t1263 = extract<15:8>(v24474)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x180fed1b8: mov rax, qword ptr [r12]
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

    // 0x180512de0: mov rbx, r11
    rbx = v4028;

    // 0x180512dea: add r8, r13
    r8 = v4059;

    // 0x180512e1a: sub r12, r13
    r12 = v4075;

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

    // 0x180512e9b: sub rdx, rax
    rdx = v4300;

    // 0x180512eb8: add r8, rax
    r8 = v4342;

    // 0x180512ebf: add r8, rdx
    r8 = v4350;

    // 0x180512ec6: mov rcx, qword ptr [rbp - 0x100]
    rcx = v3502;

    // 0x180512ecd: mov rax, qword ptr [rbp - 0x18]
    rax = v2792;

    // 0x180512ed1: sub rcx, rax
    rcx = t7;

    // 0x180512ed4: imul rcx, r14
    rcx = v4385;

    // 0x180512ed8: add rcx, rax
    rcx = t8;

    // 0x180512eec: mov r14, rdi
    r14 = v4260;

    // 0x180512eef: add rax, r15
    rax = t9;

    // 0x180512efc: mov rsi, qword ptr [rbp - 0xf0]
    rsi = v3054;

    // 0x180512f03: xor rsi, rdx
    rsi = v4435;

    // 0x180512f0a: mov rcx, rsi
    rcx = v4446;

    // 0x180512f11: mov r8, rsi
    r8 = v4446;

    // 0x180512f25: add rcx, rax
    rcx = t10;

    // 0x180512f28: mov r15, rcx
    r15 = v4477;

    // 0x180512f36: mov rdi, r8
    rdi = v4498;

    // 0x180512f4a: mov r13, qword ptr [rbp - 0x20]
    r13 = v3385;

    // 0x180512f4e: mov rdx, r13
    rdx = v4520;

    // 0x180512f51: xor rdx, rax
    rdx = t11;

    // 0x180512f54: imul rdx, rax
    rdx = t12;

    // 0x180512f58: mov rcx, rdx
    rcx = v4531;

    // 0x180512f5b: shr rcx, 0x3c
    rcx = t13;

    // 0x180512f5f: mov r12, rdx
    r12 = v4531;

    // 0x180512f62: shr r12, 0x20
    r12 = t14;

    // 0x180512f66: shr r12, cl
    r12 = t15;

    // 0x180512f73: mov r11, r13
    r11 = v4520;

    // 0x180512f76: xor r11, rsi
    r11 = t16;

    // 0x180512f79: imul r11, rsi
    r11 = t17;

    // 0x180512f7d: mov rcx, r11
    rcx = v4571;

    // 0x180512f80: shr rcx, 0x3c
    rcx = t18;

    // 0x180512f84: mov r8, r11
    r8 = v4571;

    // 0x180512f87: shr r8, 0x20
    r8 = t19;

    // 0x180512f8b: shr r8, cl
    r8 = t20;

    // 0x180512f8e: xor r12, rdx
    r12 = t21;

    // 0x180512f91: imul r12, rax
    r12 = t22;

    // 0x180512f95: xor r8, r11
    r8 = t23;

    // 0x180512f98: imul r8, rsi
    r8 = t24;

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
    r12 = t25;

    // 0x180512ff8: xor rsi, r12
    rsi = t26;

    // 0x180512ffb: setne cl
    rcx = t27;

    // 0x18051300c: mov r14, r13
    r14 = v4520;

    // 0x18051300f: xor r14, r11
    r14 = t28;

    // 0x180513012: imul r14, r11
    r14 = t29;

    // 0x180513016: mov rcx, r14
    rcx = v4742;

    // 0x180513019: shr rcx, 0x3c
    rcx = t30;

    // 0x18051301d: mov r12, r14
    r12 = v4742;

    // 0x180513020: shr r12, 0x20
    r12 = t31;

    // 0x180513024: shr r12, cl
    r12 = t32;

    // 0x180513036: xor r12, r14
    r12 = t33;

    // 0x180513039: imul r12, r11
    r12 = t34;

    // 0x18051303d: xor r12, r8
    r12 = t35;

    // 0x18051304c: xor r9, r12
    r9 = t36;

    // 0x18051304f: setne cl
    rcx = t37;

    // 0x180513060: mov r14, r13
    r14 = v4520;

    // 0x180513063: xor r14, r11
    r14 = t38;

    // 0x180513066: imul r14, r11
    r14 = t39;

    // 0x18051306a: mov rcx, r14
    rcx = v4850;

    // 0x18051306d: shr rcx, 0x3c
    rcx = t40;

    // 0x180513071: mov r12, r14
    r12 = v4850;

    // 0x180513074: shr r12, 0x20
    r12 = t41;

    // 0x180513078: shr r12, cl
    r12 = t42;

    // 0x180513085: mov r15, qword ptr [rbp - 0x10]
    r15 = v3938;

    // 0x18051308d: xor r12, r14
    r12 = t43;

    // 0x180513090: imul r12, r11
    r12 = t44;

    // 0x180513094: xor r12, r8
    r12 = t45;

    // 0x1805130a4: xor rcx, r12
    rcx = t46;

    // 0x1805130a7: setne r10b
    r10 = t47;

    // 0x1805130b2: or r9, rsi
    r9 = t48;

    // 0x1805130b8: or r9, rcx
    r9 = t49;

    // 0x1805130bb: sete r10b
    r10 = t50;

    // 0x1805130c9: xor r13, rsi
    r13 = t51;

    // 0x1805130cc: imul r13, rsi
    r13 = t52;

    // 0x1805130d0: mov rcx, r13
    rcx = v4973;

    // 0x1805130d3: shr rcx, 0x3c
    rcx = t53;

    // 0x1805130d7: mov r9, r13
    r9 = v4973;

    // 0x1805130da: shr r9, 0x20
    r9 = t54;

    // 0x1805130de: shr r9, cl
    r9 = t55;

    // 0x1805130e1: mov rcx, qword ptr [rbp - 0x38]
    rcx = v4094;

    // 0x1805130e9: xor r9, r13
    r9 = t56;

    // 0x1805130ec: imul r9, rsi
    r9 = t57;

    // 0x1805130f0: xor r9, r8
    r9 = t58;

    // 0x1805130fd: mov rax, r9
    rax = v5017;

    // 0x180513100: sub rax, rdx
    rax = t59;

    // 0x18051310d: add r14, rax
    r14 = t60;

    // 0x180513110: and r10d, edi
    r10 = t61;

    // 0x180513117: imul r14, r10
    r14 = t62;

    // 0x18051311b: add r14, rdx
    r14 = t63;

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
    r8 = t64;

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
    rax = t65;

    // 0x18051328b: sub rax, rbx
    rax = v5502;

    // 0x180513298: add rdx, rax
    rdx = t66;

    // 0x1805132a6: mov rdi, qword ptr [rbp - 0x98]
    rdi = v4130;

    // 0x1805132b0: lea rcx, [r14 + rbx]
    rcx = v5086;

    // 0x1805132b4: add rcx, rdx
    rcx = v5565;

    // 0x1805132c1: sub rdx, rcx
    rdx = t67;

    // 0x1805132d3: add rcx, rdx
    rcx = v5567;

    // 0x1805132e0: sub rax, rcx
    rax = t68;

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
    r14 = t69;

    // 0x1805136f1: add r14, qword ptr [rbp - 0x10]
    r14 = v7085;

    // 0x1805136f5: add r14, qword ptr [rbp - 0x28]
    r14 = v7093;

    // 0x1805136f9: add r14, qword ptr [rbp - 0x70]
    r14 = v7101;

    // 0x180513707: add rax, r14
    rax = t70;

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
    rax = t71;

    // 0x18051373d: mov rcx, qword ptr [rbp - 0x48]
    rcx = v4718;

    // 0x180513741: or cl, byte ptr [rbp - 0xe8]
    rcx = t27;

    // 0x180513747: or cl, al
    rcx = t72;

    // 0x180513749: mov rax, qword ptr [rbp - 0xb0]
    rax = v3489;

    // 0x180513750: mov rdx, qword ptr [rbp - 0x120]
    rdx = v3398;

    // 0x180513757: sub rax, rdx
    rax = t73;

    // 0x18051375a: mov r11, qword ptr [rbp - 0xc0]
    r11 = v5411;

    // 0x180513761: mov rsi, r11
    rsi = v7229;

    // 0x180513764: mov rdi, qword ptr [rbp - 0x38]
    rdi = v5302;

    // 0x180513768: or rsi, rdi
    rsi = v7233;

    // 0x18051376f: movzx ecx, cl
    rcx = t74;

    // 0x180513772: mov r12, qword ptr [rbp - 0xd0]
    r12 = v4663;

    // 0x180513779: and ecx, r12d
    rcx = t75;

    // 0x18051377c: or rcx, rsi
    rcx = v7260;

    // 0x180513783: imul rax, rcx
    rax = t76;

    // 0x180513787: add rax, rdx
    rax = t77;

    // 0x180513793: mov rdx, rsi
    rdx = v7297;

    // 0x1805137c9: or rdx, rsi
    rdx = v7355;

    // 0x1805137da: sub rsi, rax
    rsi = t78;

    // 0x1805137dd: mov rbx, qword ptr [rbp - 0x20]
    rbx = v5585;

    // 0x1805137e5: sub rdx, rax
    rdx = t79;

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
    r10 = t80;

    // 0x18051381e: add r10, rax
    r10 = t81;

    // 0x180513821: mov r14, qword ptr [rbp - 0x58]
    r14 = v3693;

    // 0x180513825: mov rdx, r14
    rdx = v7494;

    // 0x180513828: imul rdx, r10
    rdx = v7486;

    // 0x18051382c: add r8, rdx
    r8 = t82;

    // 0x18051382f: mov rsi, qword ptr [rbp - 0xc8]
    rsi = v5004;

    // 0x180513836: sub rsi, r8
    rsi = t83;

    // 0x180513839: mov r15, r8
    r15 = v7502;

    // 0x18051383c: add rsi, rax
    rsi = t84;

    // 0x18051383f: mov r9, rsi
    r9 = v7522;

    // 0x180513842: imul r9, r12
    r9 = v7530;

    // 0x180513846: add rdx, r9
    rdx = t85;

    // 0x180513849: sub r10, rdx
    r10 = t86;

    // 0x18051384c: mov r8, r10
    r8 = v7544;

    // 0x18051384f: mov r13, qword ptr [rbp - 0x18]
    r13 = v5064;

    // 0x180513853: imul r8, r13
    r8 = t87;

    // 0x180513857: sub rsi, r9
    rsi = t88;

    // 0x18051385a: sub rsi, r8
    rsi = t89;

    // 0x180513861: mov rax, r11
    rax = v7229;

    // 0x180513864: or rax, rbx
    rax = v7406;

    // 0x180513867: sub r10, r8
    r10 = t90;

    // 0x18051386a: sub r10, rsi
    r10 = v7589;

    // 0x180513871: mov rdi, r10
    rdi = v7605;

    // 0x18051387e: mov r11, qword ptr [rbp - 0x50]
    r11 = v2794;

    // 0x180513885: mov r10, rcx
    r10 = v7615;

    // 0x18051388f: sub r10, r15
    r10 = t91;

    // 0x180513892: sub r10, r9
    r10 = t92;

    // 0x180513895: sub r10, r8
    r10 = t93;

    // 0x180513898: sub r10, rsi
    r10 = v7651;

    // 0x18051389b: sub r10, rdi
    r10 = v7659;

    // 0x1805138a8: add r9, r10
    r9 = t94;

    // 0x1805138ab: add rdx, qword ptr [rbp - 0x130]
    rdx = t95;

    // 0x1805138b2: add rdx, r8
    rdx = t96;

    // 0x1805138b5: add rdx, rsi
    rdx = v7693;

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
    r8 = t97;

    // 0x180513903: imul r8, r14
    r8 = v7769;

    // 0x180513907: mov r11, qword ptr [rbp - 0xa8]
    r11 = v3168;

    // 0x18051390e: mov r9, r11
    r9 = v7775;

    // 0x180513911: sub r9, r8
    r9 = t98;

    // 0x180513914: add rsi, r9
    rsi = t99;

    // 0x180513917: imul rsi, r12
    rsi = v7787;

    // 0x18051391b: add rsi, r8
    rsi = t100;

    // 0x18051392b: mov rdi, r11
    rdi = v7775;

    // 0x18051392e: sub rdi, rsi
    rdi = t101;

    // 0x180513931: add rdi, r8
    rdi = t102;

    // 0x18051393e: imul r8, r10
    r8 = t103;

    // 0x180513942: sub rdx, rsi
    rdx = t104;

    // 0x180513945: add r8, rdx
    r8 = t105;

    // 0x180513948: imul r8, r13
    r8 = t106;

    // 0x18051394c: sub rdi, r8
    rdi = t107;

    // 0x180513959: add r9, rdi
    r9 = t108;

    // 0x18051395c: add rdx, r10
    rdx = t109;

    // 0x18051395f: mov r14, qword ptr [rbp - 0x28]
    r14 = v7235;

    // 0x180513967: sub rdx, r8
    rdx = t110;

    // 0x18051396a: sub rdx, r9
    rdx = v7892;

    // 0x180513971: sub rcx, rsi
    rcx = t111;

    // 0x180513974: sub rcx, r8
    rcx = t112;

    // 0x180513977: sub rcx, r9
    rcx = v7920;

    // 0x18051397a: sub rcx, rdx
    rcx = v7928;

    // 0x180513987: add r11, rcx
    r11 = t113;

    // 0x18051398a: add r8, rsi
    r8 = t114;

    // 0x18051398d: add r8, r9
    r8 = v7954;

    // 0x180513990: add r8, rdx
    r8 = v7962;

    // 0x18051399d: add rdx, r8
    rdx = t115;

    // 0x1805139a4: add rdx, r11
    rdx = v7980;

    // 0x1805139ae: mov rsi, qword ptr [rbp - 0x40]
    rsi = v4826;

    // 0x1805139b2: or rsi, qword ptr [rbp - 0xd8]
    rsi = t116;

    // 0x1805139b9: or rsi, qword ptr [rbp - 0x48]
    rsi = t117;

    // 0x1805139bd: or rsi, qword ptr [rbp - 0xe8]
    rsi = v8020;

    // 0x1805139d2: mov rdi, qword ptr [rbp - 0x148]
    rdi = v3450;

    // 0x1805139dd: or rsi, r14
    rsi = v8027;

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
    rdx = t118;

    // 0x180513a5b: add rsi, rdx
    rsi = t119;

    // 0x180513a5e: imul rsi, qword ptr [rbp - 0x150]
    rsi = t120;

    // 0x180513a6d: mov rdx, qword ptr [rbp - 0xf8]
    rdx = v3515;

    // 0x180513a74: mov rsi, qword ptr [rbp - 0x158]
    rsi = v3476;

    // 0x180513a7b: sub rdx, rsi
    rdx = t121;

    // 0x180513a7e: imul rdx, qword ptr [rbp - 0x68]
    rdx = t122;

    // 0x180513a83: mov rdi, qword ptr [rbp - 0xc8]
    rdi = v5004;

    // 0x180513a8a: sub rdi, rsi
    rdi = t123;

    // 0x180513a8d: lea rcx, [rdx + rsi]
    rcx = t124;

    // 0x180513a91: sub rdi, rdx
    rdi = t125;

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
    rax = t126;

    // 0x180513b18: add rsi, rax
    rsi = t127;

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
    r13 = v5585;

    // 0x180513b66: mov rsi, r12
    rsi = v7257;

    // 0x180513b69: or rsi, qword ptr [rbp - 0x18]
    rsi = t128;

    // 0x180513b6d: or rsi, rbx
    rsi = t129;

    // 0x180513b70: or rsi, r13
    rsi = v8470;

    // 0x180513b73: or rsi, rdi
    rsi = v8477;

    // 0x180513b76: imul rsi, rax
    rsi = t130;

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
    rcx = t131;

    // 0x180513c1a: add r12, r15
    r12 = t132;

    // 0x180513c1d: add r12, r14
    r12 = t133;

    // 0x180513c23: imul rdi, r12
    rdi = v8629;

    // 0x180513c27: sub rcx, rdi
    rcx = t134;

    // 0x180513c2a: add r14, rcx
    r14 = v8649;

    // 0x180513c2d: mov rbx, qword ptr [rbp - 0x18]
    rbx = v5064;

    // 0x180513c31: imul r14, rbx
    r14 = t135;

    // 0x180513c35: sub r12, rdi
    r12 = t136;

    // 0x180513c38: sub r12, r14
    r12 = t137;

    // 0x180513c3b: mov r15, qword ptr [rbp - 0x10]
    r15 = v7145;

    // 0x180513c3f: mov rcx, r15
    rcx = v8687;

    // 0x180513c42: or rcx, r13
    rcx = v8454;

    // 0x180513c49: add rdi, r8
    rdi = t138;

    // 0x180513c4c: add rdi, r14
    rdi = t139;

    // 0x180513c59: add r8, rdi
    r8 = t140;

    // 0x180513c5c: add r8, rcx
    r8 = v8720;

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

    // 0x180513d47: imul r8, r14
    r8 = v8953;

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
    rsi = t141;

    // 0x180513db2: mov r15, qword ptr [rbp - 0xc0]
    r15 = v5411;

    // 0x180513db9: or esi, r15d
    rsi = t141;

    // 0x180513dbc: or eax, esi
    rax = t141;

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
    rax = t142;

    // 0x180513e9c: add rax, rcx
    rax = t143;

    // 0x180513e9f: mov rdx, r9
    rdx = v9311;

    // 0x180513ea2: sub rdx, rax
    rdx = t144;

    // 0x180513eaf: add rcx, rdx
    rcx = t145;

    // 0x180513eb2: add rcx, qword ptr [rbp - 0x140]
    rcx = t146;

    // 0x180513ed0: mov rdx, r9
    rdx = v9311;

    // 0x180513ed6: imul r8, rdi
    r8 = t147;

    // 0x180513ee4: sub r9, r8
    r9 = t148;

    // 0x180513ee7: add r8, rdx
    r8 = t149;

    // 0x180513f05: imul rdx, r14
    rdx = v9438;

    // 0x180513f0c: sub rbx, rax
    rbx = t150;

    // 0x180513f0f: add rbx, rsi
    rbx = t151;

    // 0x180513f16: add rax, rcx
    rax = v9347;

    // 0x180513f19: sub rbx, rcx
    rbx = v9460;

    // 0x180513f26: sub rcx, rax
    rcx = t152;

    // 0x180513f2d: sub rbx, rcx
    rbx = v9480;

    // 0x180513f3a: add rsi, rbx
    rsi = t153;

    // 0x180513f3d: add rcx, rax
    rcx = v9472;

    // 0x180513f4a: add rax, rcx
    rax = t154;

    // 0x180513f4d: mov rbx, qword ptr [rbp - 0x10]
    rbx = v7145;

    // 0x180513f55: add rax, rsi
    rax = v9530;

    // 0x180513f6a: imul rax, rdi
    rax = t155;

    // 0x180513f78: add rcx, rax
    rcx = t156;

    // 0x180513f7b: add rax, r11
    rax = t157;

    // 0x180513f82: sub rax, rcx
    rax = v9579;

    // 0x180513f8f: add rsi, rax
    rsi = t158;

    // 0x180513f9c: imul rax, rdi
    rax = t159;

    // 0x180513fa0: add rcx, rax
    rcx = v9611;

    // 0x180513fad: add rax, rcx
    rax = t160;

    // 0x180513fb4: add rax, rsi
    rax = v9625;

    // 0x180513fc9: add rax, r8
    rax = t161;

    // 0x180513fd0: add rax, r9
    rax = v9658;

    // 0x180513fdb: add r10, qword ptr [rbp - 0x170]
    r10 = t162;

    // 0x180513ff4: imul rax, r14
    rax = v9708;

    // 0x180514005: imul rcx, qword ptr [rbp - 0xd0]
    rcx = v9716;

    // 0x18051401d: imul rsi, rdi
    rsi = t163;

    // 0x180514021: sub rax, rsi
    rax = t164;

    // 0x18051402e: add r8, rax
    r8 = t165;

    // 0x180514036: sub rax, r8
    rax = v9750;

    // 0x180514043: add r9, rax
    r9 = t166;

    // 0x18051404a: sub rax, r9
    rax = v9772;

    // 0x180514057: add r10, rax
    r10 = t167;

    // 0x18051405e: sub rax, r10
    rax = v9794;

    // 0x18051406b: add r11, rax
    r11 = t168;

    // 0x180514075: add rdx, rsi
    rdx = t169;

    // 0x180514078: add rdx, r8
    rdx = v9846;

    // 0x18051407b: add rdx, r9
    rdx = v9854;

    // 0x18051407e: add rdx, r10
    rdx = v9862;

    // 0x180514081: add rdx, r11
    rdx = v9870;

    // 0x180514084: add rdx, qword ptr [rbp - 0x80]
    rdx = t170;

    // 0x180514092: add rax, rdx
    rax = t171;

    // 0x18051409c: pop rbp
    rbp = v2057;

    // 0x1803c0839: mov rsp, r12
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
    rdi = t172;

    // 0x180019c72: mov r8, rdi
    r8 = v10124;

    // 0x180019c75: shr r8, 0x20
    r8 = t173;

    // 0x180019c79: mov rcx, rdi
    rcx = v10124;

    // 0x180019c7c: shr rcx, 0x3c
    rcx = t174;

    // 0x180019c80: shr r8, cl
    r8 = t175;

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

    // 0x18152f3d8: mov rax, qword ptr [r12]
    rax = v10813;

    // 0x1805ba1ed: mov rbp, rsp
    rbp = v10906;

    // 0x1805ba1f7: mov r10, qword ptr [r12 + 0xc0]
    r10 = v10534;

    // 0x1805ba1ff: mov r9, qword ptr [r12 + 0xf0]
    r9 = v10383;

    // 0x1805ba207: mov r13, qword ptr [r12 + 0x198]
    r13 = v10867;

    // 0x1805ba231: setb bl
    rbx = t176;

    // 0x1805ba24d: mov rcx, rax
    rcx = v10987;

    // 0x1805ba253: mov rdi, rcx
    rdi = v10991;

    // 0x1805ba266: imul rdi, rdx
    rdi = v11011;

    // 0x1805ba26a: mov r14, rdx
    r14 = v10985;

    // 0x1805ba27e: sub rax, r9
    rax = t177;

    // 0x1805ba281: mov rdx, r9
    rdx = v10930;

    // 0x1805ba28b: sub rax, r8
    rax = t178;

    // 0x1805ba298: add rsi, rax
    rsi = t179;

    // 0x1805ba2a8: mov r11, rax
    r11 = v11086;

    // 0x1805ba2d7: mov rax, qword ptr [r12 + 8]
    rax = v10176;

    // 0x1805ba2dc: add rax, r9
    rax = t180;

    // 0x1805ba2e6: imul rsi, r14
    rsi = v11076;

    // 0x1805ba30a: mov r15, r12
    r15 = v10809;

    // 0x1805ba320: mov r12, rax
    r12 = v11219;

    // 0x1805ba323: mov r9, qword ptr [r15]
    r9 = v10846;

    // 0x1805ba32d: mov r9, qword ptr [r15 + 0x38]
    r9 = v10146;

    // 0x1805ba338: mov r14, qword ptr [r15 + 0x50]
    r14 = v10370;

    // 0x1805ba340: mov r9, qword ptr [r15 + 0x78]
    r9 = v10139;

    // 0x1805ba348: mov r9, qword ptr [r15 + 0x80]
    r9 = v10120;

    // 0x1805ba356: mov r9, qword ptr [r15 + 0xc8]
    r9 = v9958;

    // 0x1805ba364: mov rax, qword ptr [r15 + 0x120]
    rax = v10179;

    // 0x1805ba372: mov r9, qword ptr [r15 + 0x138]
    r9 = v10185;

    // 0x1805ba380: mov rax, qword ptr [r15 + 0x170]
    rax = v10547;

    // 0x1805ba387: mov r9, qword ptr [r15 + 0x178]
    r9 = v10173;

    // 0x1805ba399: mov r15, rax
    r15 = v11327;

    // 0x1805ba39c: add rsi, r8
    rsi = t181;

    // 0x1805ba3ac: sub r8, rsi
    r8 = t182;

    // 0x1805ba3b9: add rdi, r8
    rdi = t183;

    // 0x1805ba3bc: imul rdi, r12
    rdi = v11378;

    // 0x1805ba3f2: sub r8, rsi
    r8 = t184;

    // 0x1805ba3f5: sub r8, rdi
    r8 = t185;

    // 0x1805ba402: add r9, r8
    r9 = t186;

    // 0x1805ba405: add rsi, rdx
    rsi = t187;

    // 0x1805ba408: add rsi, rdi
    rsi = t188;

    // 0x1805ba40f: add rsi, r9
    rsi = v11466;

    // 0x1805ba431: mov rsi, rcx
    rsi = v10991;

    // 0x1805ba444: or bl, r12b
    rbx = t189;

    // 0x1805ba44a: imul r8, rsi
    r8 = v11522;

    // 0x1805ba46f: mov r8, rcx
    r8 = v10991;

    // 0x1805ba482: imul r9, rsi
    r9 = v11586;

    // 0x1805ba4a8: mov r8, rcx
    r8 = v10991;

    // 0x1805ba4bb: imul r9, rsi
    r9 = v11656;

    // 0x1805ba50e: imul r8, rsi
    r8 = v11746;

    // 0x1805ba571: mov r14, qword ptr [rbp - 0x10]
    r14 = v10985;

    // 0x1805ba575: imul rdi, r14
    rdi = v11853;

    // 0x1805ba599: imul rsi, r12
    rsi = v11894;

    // 0x1805ba5cb: add rdi, r8
    rdi = v11949;

    // 0x1805ba5ce: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v11129;

    // 0x1805ba5d5: mov rdx, qword ptr [rbp - 0x90]
    rdx = v11301;

    // 0x1805ba5dc: lea r8, [rcx + rdx]
    r8 = t190;

    // 0x1805ba5e0: imul r8, r14
    r8 = v11984;

    // 0x1805ba5e4: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v11150;

    // 0x1805ba5eb: sub rcx, r8
    rcx = t191;

    // 0x1805ba607: add r8, rdx
    r8 = t192;

    // 0x1805ba60a: add r8, rcx
    r8 = v12025;

    // 0x1805ba617: mov rax, r15
    rax = v11349;

    // 0x1805ba61a: mov r10, r15
    r10 = v11349;

    // 0x1805ba61d: xor r10, rsi
    r10 = v12041;

    // 0x1805ba624: mov rcx, r10
    rcx = v12054;

    // 0x1805ba62b: mov r9, r10
    r9 = v12054;

    // 0x1805ba63f: mov rbx, r15
    rbx = v11349;

    // 0x1805ba642: xor rbx, r11
    rbx = v12083;

    // 0x1805ba649: mov rcx, rbx
    rcx = v12094;

    // 0x1805ba650: mov rdx, rbx
    rdx = v12094;

    // 0x1805ba672: mov r11, r15
    r11 = v11349;

    // 0x1805ba675: xor r11, r10
    r11 = v12145;

    // 0x1805ba67c: mov rcx, r11
    rcx = v12156;

    // 0x1805ba683: mov rsi, r11
    rsi = v12156;

    // 0x1805ba6a1: mov r11, r15
    r11 = v11349;

    // 0x1805ba6a4: xor r11, r10
    r11 = v12203;

    // 0x1805ba6ab: mov rcx, r11
    rcx = v12214;

    // 0x1805ba6b2: mov rbx, r11
    rbx = v12214;

    // 0x1805ba706: mov r11, r15
    r11 = v11349;

    // 0x1805ba709: xor r11, r10
    r11 = v12323;

    // 0x1805ba710: mov rcx, r11
    rcx = v12334;

    // 0x1805ba717: mov r15, r11
    r15 = v12334;

    // 0x1805ba747: mov r11, rax
    r11 = v12043;

    // 0x1805ba74a: xor r11, r10
    r11 = v12400;

    // 0x1805ba751: mov rcx, r11
    rcx = v12411;

    // 0x1805ba758: mov r9, r11
    r9 = v12411;

    // 0x1805ba78a: mov r10, rax
    r10 = v12043;

    // 0x1805ba78d: xor r10, r8
    r10 = v12482;

    // 0x1805ba794: mov rcx, r10
    rcx = v12493;

    // 0x1805ba79b: mov rdi, r10
    rdi = v12493;

    // 0x1805ba7b9: mov r10, rax
    r10 = v12043;

    // 0x1805ba7bc: xor r10, r8
    r10 = v12540;

    // 0x1805ba7c3: mov rcx, r10
    rcx = v12551;

    // 0x1805ba7ca: mov r11, r10
    r11 = v12551;

    // 0x1805ba7fc: mov r10, r14
    r10 = v11861;

    // 0x1805ba80f: sub r8, rsi
    r8 = v12631;

    // 0x1805ba81c: imul r8, rdx
    r8 = v12633;

    // 0x1805ba833: mov r9, rax
    r9 = v12043;

    // 0x1805ba83a: xor r9, rdx
    r9 = v12674;

    // 0x1805ba841: mov rcx, r9
    rcx = v12696;

    // 0x1805ba848: mov r10, r9
    r10 = v12696;

    // 0x1805ba84f: shr r10, cl
    r10 = v12711;

    // 0x1805ba86e: mov r11, rdx
    r11 = v12760;

    // 0x1805ba87b: xor rax, rdx
    rax = v12764;

    // 0x1805ba882: mov rcx, rax
    rcx = v12773;

    // 0x1805ba889: mov r15, rax
    r15 = v12773;

    // 0x1805ba8aa: add r8, rsi
    r8 = v12654;

    // 0x1805ba8ad: mov rcx, r15
    rcx = v12833;

    // 0x1805ba8c4: add r14, r8
    r14 = v12840;

    // 0x1805ba8d1: mov rax, qword ptr [rbp - 0x58]
    rax = v11488;

    // 0x1805ba8d5: mov rdi, rax
    rdi = v12882;

    // 0x1805ba8d8: xor rdi, rsi
    rdi = v12880;

    // 0x1805ba8df: mov rcx, rdi
    rcx = v12893;

    // 0x1805ba8e6: mov rdx, rdi
    rdx = v12893;

    // 0x1805ba8fd: mov r10, rax
    r10 = v12882;

    // 0x1805ba900: mov r11, rax
    r11 = v12882;

    // 0x1805ba903: xor r10, r8
    r10 = v12929;

    // 0x1805ba90a: mov rcx, r10
    rcx = v12942;

    // 0x1805ba911: mov rdi, r10
    rdi = v12942;

    // 0x1805ba918: shr rdi, cl
    rdi = v12957;

    // 0x1805ba933: mov r8, rax
    r8 = v12882;

    // 0x1805ba936: xor r8, rsi
    r8 = v12993;

    // 0x1805ba93d: mov rcx, r8
    rcx = v13004;

    // 0x1805ba944: mov r10, r8
    r10 = v13004;

    // 0x1805ba98c: imul rdi, rax
    rdi = v13080;

    // 0x1805ba990: mov r9, rdi
    r9 = v13101;

    // 0x1805ba9a6: mov rsi, r11
    rsi = v12933;

    // 0x1805ba9a9: xor rsi, rax
    rsi = v13123;

    // 0x1805ba9b0: mov rcx, rsi
    rcx = v13134;

    // 0x1805ba9b7: mov rdi, rsi
    rdi = v13134;

    // 0x1805ba9dd: mov rdi, rcx
    rdi = v13198;

    // 0x1805ba9ea: mov rsi, r11
    rsi = v12933;

    // 0x1805ba9ed: xor rsi, rax
    rsi = v13202;

    // 0x1805ba9f4: mov rcx, rsi
    rcx = v13213;

    // 0x1805ba9fb: mov r8, rsi
    r8 = v13213;

    // 0x1805baa0a: mov r10, rdi
    r10 = v13244;

    // 0x1805baa1f: mov rax, r8
    rax = v13275;

    // 0x1805baa22: mov r12, r14
    r12 = v12872;

    // 0x1805baa35: mov r14, qword ptr [rbp - 0x40]
    r14 = v12043;

    // 0x1805baa39: mov rdi, r14
    rdi = v13315;

    // 0x1805baa3c: xor rdi, rdx
    rdi = v13313;

    // 0x1805baa43: mov rcx, rdi
    rcx = v13326;

    // 0x1805baa4a: mov rsi, rdi
    rsi = v13326;

    // 0x1805baa72: mov rdi, r14
    rdi = v13315;

    // 0x1805baa75: mov r11, r14
    r11 = v13315;

    // 0x1805baa78: xor rdi, rax
    rdi = v13376;

    // 0x1805baa7f: mov rcx, rdi
    rcx = v13389;

    // 0x1805baa86: mov rdx, rdi
    rdx = v13389;

    // 0x1805baab1: mov rdi, r14
    rdi = v13315;

    // 0x1805baab4: xor rdi, rsi
    rdi = v13445;

    // 0x1805baabb: mov rcx, rdi
    rcx = v13456;

    // 0x1805baac2: mov r8, rdi
    r8 = v13456;

    // 0x1805baae3: mov rdi, rbx
    rdi = v13357;

    // 0x1805baafa: mov r8, qword ptr [rbp - 0x38]
    r8 = v11421;

    // 0x1805bab01: lea rsi, [r9 + rdi]
    rsi = v13105;

    // 0x1805bab05: mov r13, rdi
    r13 = v13514;

    // 0x1805bab23: mov rbx, r10
    rbx = v13588;

    // 0x1805bab39: mov r8, r14
    r8 = v13315;

    // 0x1805bab3c: xor r8, rdi
    r8 = v13610;

    // 0x1805bab43: mov rcx, r8
    rcx = v13621;

    // 0x1805bab4a: mov r10, r8
    r10 = v13621;

    // 0x1805bab85: mov r8, r11
    r8 = v13380;

    // 0x1805bab88: xor r8, rdi
    r8 = v13691;

    // 0x1805bab8f: mov rcx, r8
    rcx = v13702;

    // 0x1805bab96: mov rax, r8
    rax = v13702;

    // 0x1805babb4: mov rcx, qword ptr [rbp - 0x18]
    rcx = v12279;

    // 0x1805babbb: mov r8, qword ptr [rbp - 0x108]
    r8 = v12641;

    // 0x1805babc2: imul rdx, r8
    rdx = v13753;

    // 0x1805babc9: mov r10, rdx
    r10 = v13767;

    // 0x1805babdd: mov rdx, qword ptr [rbp - 0x110]
    rdx = v12453;

    // 0x1805babe8: mov rdi, rcx
    rdi = v13792;

    // 0x1805babeb: mov rcx, qword ptr [rbp - 0x28]
    rcx = v11249;

    // 0x1805babef: add rdi, rcx
    rdi = v13798;

    // 0x1805bac0d: sub rax, r13
    rax = v13871;

    // 0x1805bac10: sub rax, rbx
    rax = v13879;

    // 0x1805bac27: add rsi, rbx
    rsi = v13905;

    // 0x1805bac3b: add rax, rcx
    rax = v13923;

    // 0x1805bac42: mov rsi, r11
    rsi = v13380;

    // 0x1805bac48: mov rcx, qword ptr [rbp - 0x20]
    rcx = v10943;

    // 0x1805bac60: mov r11, rdx
    r11 = v13790;

    // 0x1805bac7b: sub rsi, r11
    rsi = v14008;

    // 0x1805bac88: mov rdi, qword ptr [rbp - 0x48]
    rdi = v10932;

    // 0x1805bac92: mov rcx, r8
    rcx = v13761;

    // 0x1805bac95: imul rsi, r8
    rsi = v14016;

    // 0x1805baca0: sub rax, r11
    rax = v14035;

    // 0x1805bacb3: mov rbx, rsi
    rbx = v14078;

    // 0x1805bacc6: mov r8, rax
    r8 = v14098;

    // 0x1805bacd3: mov r11, r9
    r11 = v13956;

    // 0x1805bace1: mov r13, qword ptr [rbp - 0x88]
    r13 = v10930;

    // 0x1805bace8: sub r10, r13
    r10 = t193;

    // 0x1805baceb: imul r10, rcx
    r10 = v14129;

    // 0x1805bacf6: mov rsi, rcx
    rsi = v14043;

    // 0x1805bacf9: sub r11, r13
    r11 = t193;

    // 0x1805bacfc: sub r11, r10
    r11 = t194;

    // 0x1805bacff: mov rax, qword ptr [rbp - 0x118]
    rax = v12804;

    // 0x1805bad27: mov rcx, rdx
    rcx = v13790;

    // 0x1805bad38: add rdx, r9
    rdx = v14214;

    // 0x1805bad3b: imul rdx, rsi
    rdx = v14216;

    // 0x1805bad5e: mov rdx, rax
    rdx = v14170;

    // 0x1805bad61: or rdx, rsi
    rdx = v14152;

    // 0x1805bad64: mov rsi, qword ptr [rbp - 0x68]
    rsi = v11262;

    // 0x1805bad68: mov rax, qword ptr [rbp - 0x58]
    rax = v11488;

    // 0x1805bad6c: sub rsi, rax
    rsi = v14281;

    // 0x1805bad73: mov r12, rcx
    r12 = v14208;

    // 0x1805bad7a: mov rsi, qword ptr [rbp - 0x60]
    rsi = v11695;

    // 0x1805bad7e: sub rsi, rax
    rsi = v14310;

    // 0x1805bad81: sub rsi, r12
    rsi = v14312;

    // 0x1805bad84: imul rsi, rdx
    rsi = v14320;

    // 0x1805bad8c: mov r8, qword ptr [rbp - 0x10]
    r8 = v13088;

    // 0x1805bad90: mov r10, r8
    r10 = v14343;

    // 0x1805bad93: mov rbx, qword ptr [rbp - 0x50]
    rbx = v13575;

    // 0x1805bad97: or r10, rbx
    r10 = v14345;

    // 0x1805bad9a: or r10, rcx
    r10 = v14349;

    // 0x1805bad9d: mov r15, r14
    r15 = v13684;

    // 0x1805bada0: or r10, r14
    r10 = v14356;

    // 0x1805bada6: mov r14, rdx
    r14 = v14274;

    // 0x1805bada9: or r14, rcx
    r14 = v14379;

    // 0x1805badac: mov rdx, r14
    rdx = v14381;

    // 0x1805badaf: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v11150;

    // 0x1805badb6: imul rdx, rsi
    rdx = v14390;

    // 0x1805badba: mov rax, qword ptr [rbp - 0xa8]
    rax = v11129;

    // 0x1805badc1: add rax, qword ptr [rbp - 0xb0]
    rax = t195;

    // 0x1805badc8: sub rax, rdx
    rax = t196;

    // 0x1805badcb: imul rax, r8
    rax = v14406;

    // 0x1805badcf: lea r8, [rdx + rax]
    r8 = t197;

    // 0x1805badd3: mov rcx, rax
    rcx = v14414;

    // 0x1805badd6: add rdx, qword ptr [rbp - 0x30]
    rdx = t198;

    // 0x1805bade7: sub rax, rdx
    rax = t199;

    // 0x1805badea: sub rax, rcx
    rax = t200;

    // 0x1805baded: sub rsi, r8
    rsi = t201;

    // 0x1805badf0: mov rdx, rsi
    rdx = v14455;

    // 0x1805badf3: mov rdi, qword ptr [rbp - 0x70]
    rdi = v13244;

    // 0x1805badfb: sub rax, rdx
    rax = v14447;

    // 0x1805bae08: add rcx, rax
    rcx = t202;

    // 0x1805bae0b: mov rax, qword ptr [rbp - 0x120]
    rax = v12006;

    // 0x1805bae12: add rax, r8
    rax = t203;

    // 0x1805bae15: sub rsi, rdx
    rsi = v14455;

    // 0x1805bae18: add rax, rdx
    rax = v14491;

    // 0x1805bae1f: sub rsi, rcx
    rsi = v14499;

    // 0x1805bae22: add rax, rcx
    rax = v14507;

    // 0x1805bae29: add rax, rsi
    rax = v14527;

    // 0x1805bae2c: mov rcx, qword ptr [rbp - 0x28]
    rcx = v13935;

    // 0x1805bae30: mov r8, qword ptr [rbp - 0x98]
    r8 = v10809;

    // 0x1805bae3e: mov al, byte ptr [rbp - 2]
    rax = t204;

    // 0x1805bae44: or al, cl
    rax = t205;

    // 0x1805bae57: mov rbx, rdi
    rbx = v14465;

    // 0x1805bae5f: mov rax, qword ptr [rbp - 0x128]
    rax = v11236;

    // 0x1805bae66: sub rax, r13
    rax = t206;

    // 0x1805bae6f: mov rdi, r15
    rdi = v14363;

    // 0x1805bae7d: add rax, r13
    rax = v14127;

    // 0x1805bae84: mov r15, r8
    r15 = v14549;

    // 0x1805bae87: mov r8, qword ptr [rbp - 0x60]
    r8 = v14328;

    // 0x1805bae8b: add r8, r12
    r8 = v14693;

    // 0x1805bae8e: mov rdx, qword ptr [rbp - 0x58]
    rdx = v11488;

    // 0x1805bae92: add rdx, r8
    rdx = v14695;

    // 0x1805bae95: mov rax, qword ptr [rbp - 0x68]
    rax = v14285;

    // 0x1805bae99: sub rax, r8
    rax = t207;

    // 0x1805bae9f: mov rcx, r8
    rcx = v14723;

    // 0x1805baea2: mov r13, qword ptr [rbp - 0x10]
    r13 = v13088;

    // 0x1805baea6: imul rcx, r13
    rcx = v14731;

    // 0x1805baead: sub rax, rcx
    rax = t208;

    // 0x1805baeb3: mov rcx, rax
    rcx = v14747;

    // 0x1805baeba: add rdx, rcx
    rdx = v14765;

    // 0x1805baebd: sub r8, rcx
    r8 = v14755;

    // 0x1805baec0: sub rax, rcx
    rax = v14747;

    // 0x1805baec8: add rdx, r8
    rdx = v14793;

    // 0x1805baecb: sub rax, r8
    rax = v14785;

    // 0x1805baed2: add rax, rdx
    rax = v14797;

    // 0x1805baee3: mov r12, qword ptr [rbp - 0x48]
    r12 = v10932;

    // 0x1805baeea: mov rax, qword ptr [rbp - 0x130]
    rax = v11275;

    // 0x1805baef1: mov r15, qword ptr [rbp - 0x80]
    r15 = v10928;

    // 0x1805baf08: imul r14, r8
    r14 = v14869;

    // 0x1805baf2d: imul rdx, r13
    rdx = v14902;

    // 0x1805baf47: mov rbx, r8
    rbx = v14922;

    // 0x1805baf4a: mov r12, qword ptr [rbp - 0x70]
    r12 = v13244;

    // 0x1805baf55: sub rcx, rbx
    rcx = v14955;

    // 0x1805baf6e: sub r8, rbx
    r8 = v14922;

    // 0x1805baf71: add rdi, rbx
    rdi = v14997;

    // 0x1805baf74: mov rbx, qword ptr [rbp - 0x50]
    rbx = v13575;

    // 0x1805baf7c: sub r8, rax
    r8 = v15005;

    // 0x1805baf7f: add rdi, rax
    rdi = v15013;

    // 0x1805baf8f: mov r13, qword ptr [rbp - 0xc0]
    r13 = v14363;

    // 0x1805baf9a: add rax, r8
    rax = v15045;

    // 0x1805baf9d: mov r15, qword ptr [rbp - 0x98]
    r15 = v10809;

    // 0x1805bafab: mov rax, qword ptr [rbp - 0x140]
    rax = v11288;

    // 0x1805bafb2: mov rcx, qword ptr [rbp - 0x138]
    rcx = v11314;

    // 0x1805bafb9: sub rax, rcx
    rax = t209;

    // 0x1805bafc0: add rax, rcx
    rax = v15082;

    // 0x1805bafca: add r11, qword ptr [rbp - 0xd0]
    r11 = v14137;

    // 0x1805bafd5: mov rcx, qword ptr [rbp - 0x18]
    rcx = v14191;

    // 0x1805bafd9: sub rax, rcx
    rax = v15123;

    // 0x1805bafe9: mov r14, r12
    r14 = v14949;

    // 0x1805baff0: mov rax, qword ptr [rbp - 0xe8]
    rax = v13844;

    // 0x1805baff7: sub rax, rcx
    rax = v15151;

    // 0x1805baffa: sub rax, rsi
    rax = v15153;

    // 0x1805bb00a: sub r9, qword ptr [rbp - 0x20]
    r9 = v14239;

    // 0x1805bb01b: mov rcx, qword ptr [rbp - 0x10]
    rcx = v13088;

    // 0x1805bb01f: imul rdi, rcx
    rdi = v15189;

    // 0x1805bb038: sub r9, r12
    r9 = v15203;

    // 0x1805bb04c: sub r9, rdx
    r9 = v15219;

    // 0x1805bb05a: mov rax, r13
    rax = v15053;

    // 0x1805bb05d: or rax, rbx
    rax = v15021;

    // 0x1805bb060: mov rbx, rax
    rbx = v15267;

    // 0x1805bb063: or rbx, rcx
    rbx = v15197;

    // 0x1805bb066: mov rcx, qword ptr [rbp - 0x88]
    rcx = v10930;

    // 0x1805bb06d: add rcx, r11
    rcx = t210;

    // 0x1805bb070: or rbx, r14
    rbx = v15276;

    // 0x1805bb073: neg r11
    r11 = t211;

    // 0x1805bb076: imul r11, rbx
    r11 = v15300;

    // 0x1805bb07a: add r11, rcx
    r11 = t212;

    // 0x1805bb084: mov r11, qword ptr [rbp - 0x90]
    r11 = v11301;

    // 0x1805bb08b: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v13956;

    // 0x1805bb092: sub r11, rcx
    r11 = v15331;

    // 0x1805bb095: or r10, r14
    r10 = v14372;

    // 0x1805bb098: mov r13, r14
    r13 = v15145;

    // 0x1805bb09b: imul r10, r11
    r10 = v15335;

    // 0x1805bb09f: add r10, rcx
    r10 = v15352;

    // 0x1805bb0a9: mov r10, qword ptr [rbp - 0x40]
    r10 = v13970;

    // 0x1805bb0ad: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v13991;

    // 0x1805bb0b4: sub r10, rcx
    r10 = v15375;

    // 0x1805bb0b7: mov r11, qword ptr [rbp - 0xf0]
    r11 = v14045;

    // 0x1805bb0c1: mov r14, qword ptr [rbp - 0xe0]
    r14 = v14176;

    // 0x1805bb0c8: sub r10, r14
    r10 = v15389;

    // 0x1805bb0cb: imul r10, rbx
    r10 = v15399;

    // 0x1805bb0cf: add rcx, qword ptr [rbp - 0x148]
    rcx = v11086;

    // 0x1805bb0d9: add rcx, r14
    rcx = v15419;

    // 0x1805bb0f4: mov rbx, qword ptr [rbp - 0x80]
    rbx = v10928;

    // 0x1805bb0f8: mov r11, qword ptr [rbp - 0xb0]
    r11 = v11329;

    // 0x1805bb0ff: sub r11, rbx
    r11 = t213;

    // 0x1805bb102: sub r11, r10
    r11 = t214;

    // 0x1805bb105: mov r14, r11
    r14 = v15475;

    // 0x1805bb112: add r11, r14
    r11 = t215;

    // 0x1805bb115: mov rcx, qword ptr [rbp - 0x30]
    rcx = v14593;

    // 0x1805bb11c: or rax, rcx
    rax = v15497;

    // 0x1805bb11f: or rax, r13
    rax = v15350;

    // 0x1805bb136: add r11, rax
    r11 = v15532;

    // 0x1805bb140: mov rax, qword ptr [rbp - 0x100]
    rax = v13767;

    // 0x1805bb14e: add rax, qword ptr [rbp - 0x18]
    rax = v15561;

    // 0x1805bb152: add rax, rsi
    rax = v15569;

    // 0x1805bb155: mov rcx, rax
    rcx = v15577;

    // 0x1805bb165: add rax, r8
    rax = v15589;

    // 0x1805bb16f: mov rax, qword ptr [rbp - 0x38]
    rax = v13800;

    // 0x1805bb17a: add rax, qword ptr [rbp - 0x20]
    rax = v15618;

    // 0x1805bb181: add rax, r12
    rax = v15634;

    // 0x1805bb184: add rax, rdx
    rax = v15642;

    // 0x1805bb187: add rax, r9
    rax = v15650;

    // 0x1805bb18a: mov rcx, rax
    rcx = v15658;

    // 0x1805bb19e: mov r12, r15
    r12 = v15067;

    // 0x1805bb1a8: pop rbp
    rbp = v10173;

    // 0x1803f1fde: mov rsp, r12
    rsp = v15686;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v14539;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v14672;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v14817;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v15059;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = v9948;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v10191;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v10188;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v15096;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v15312;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v10182;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v15356;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v10185;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v15435;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v15540;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = v9990;

    // 0x180019c50: mov r15, r8
    r15 = v15720;

    // 0x180019c53: mov rbp, rdx
    rbp = v15730;

    // 0x180019c56: mov rsi, rcx
    rsi = v15728;

    // 0x180019c59: mov r14, qword ptr [rsp + 0xd0]
    r14 = v12033;

    // 0x180019c6b: mov rdi, r9
    rdi = v15742;

    // 0x180019c6e: imul rdi, rdx
    rdi = t216;

    // 0x180019c72: mov r8, rdi
    r8 = v15908;

    // 0x180019c75: shr r8, 0x20
    r8 = t217;

    // 0x180019c79: mov rcx, rdi
    rcx = v15908;

    // 0x180019c7c: shr rcx, 0x3c
    rcx = t218;

    // 0x180019c80: shr r8, cl
    r8 = t219;

    // 0x180019e8d: pop rbx
    rbx = v15748;

    // 0x180019e8e: pop rbp
    rbp = v15770;

    // 0x180019e8f: pop rdi
    rdi = v15714;

    // 0x180019e90: pop rsi
    rsi = v15756;

    // 0x180019e91: pop r12
    r12 = v15750;

    // 0x180019e93: pop r13
    r13 = v15760;

    // 0x180019e95: pop r14
    r14 = v15740;

    // 0x180019e97: pop r15
    r15 = v15736;

    // 0x180390143: pop rax
    rax = v15768;

    // 0x18039025e: pop rbx
    rbx = v15954;

    // 0x18039025f: pop rax
    rax = v16043;

    // 0x1803901b4: pop rax
    rax = v16170;

    // 0x180036afa: mov rax, qword ptr [r12]
    rax = v16597;

    // 0x180c48373: mov rbp, rsp
    rbp = v16690;

    // 0x180c4837d: mov r9, qword ptr [r12 + 0x198]
    r9 = v16651;

    // 0x180c483b5: mov rsi, rcx
    rsi = v16754;

    // 0x180c483bc: mov rdx, qword ptr [r12 + 0xc0]
    rdx = v16318;

    // 0x180c483e6: imul rcx, rsi
    rcx = v16813;

    // 0x180c48406: mov rcx, qword ptr [r12 + 0x170]
    rcx = v16331;

    // 0x180c4841b: setb bl
    rbx = t220;

    // 0x180c48428: mov rdi, rcx
    rdi = v16871;

    // 0x180c4842b: mov rdx, rcx
    rdx = v16871;

    // 0x180c4842e: xor rdi, rsi
    rdi = v16885;

    // 0x180c48435: mov rcx, rdi
    rcx = v16898;

    // 0x180c4843c: mov rax, rdi
    rax = v16898;

    // 0x180c48457: mov rdi, rdx
    rdi = v16889;

    // 0x180c4845a: mov r10, rdx
    r10 = v16889;

    // 0x180c4845d: xor rdi, rsi
    rdi = v16938;

    // 0x180c48464: mov rcx, rdi
    rcx = v16951;

    // 0x180c4846b: mov rdx, rdi
    rdx = v16951;

    // 0x180c484ad: mov rsi, r10
    rsi = v16942;

    // 0x180c484b0: mov r15, r10
    r15 = v16942;

    // 0x180c484ba: xor rsi, rax
    rsi = v17039;

    // 0x180c484c1: mov rcx, rsi
    rcx = v17063;

    // 0x180c484c8: mov rdi, rsi
    rdi = v17063;

    // 0x180c484ff: mov rsi, r15
    rsi = v17043;

    // 0x180c48502: xor rsi, rax
    rsi = v17137;

    // 0x180c48509: mov rcx, rsi
    rcx = v17148;

    // 0x180c48510: mov rdi, rsi
    rdi = v17148;

    // 0x180c48517: shr rdi, cl
    rdi = v17163;

    // 0x180c4853a: mov rax, qword ptr [r12]
    rax = v16630;

    // 0x180c48545: mov rax, qword ptr [r12 + 8]
    rax = v15960;

    // 0x180c4854e: mov rax, qword ptr [r12 + 0x38]
    rax = v15930;

    // 0x180c4855a: mov rax, qword ptr [r12 + 0x50]
    rax = v16154;

    // 0x180c48566: mov rax, qword ptr [r12 + 0x78]
    rax = v15923;

    // 0x180c48572: mov rax, qword ptr [r12 + 0x80]
    rax = v15904;

    // 0x180c48581: mov rsi, qword ptr [r12 + 0xa0]
    rsi = v15975;

    // 0x180c48590: mov rcx, qword ptr [r12 + 0xb8]
    rcx = v15972;

    // 0x180c4859f: mov rax, qword ptr [r12 + 0xc8]
    rax = v15742;

    // 0x180c485ae: mov rax, qword ptr [r12 + 0xf0]
    rax = v16167;

    // 0x180c485ba: mov rax, qword ptr [r12 + 0xf8]
    rax = v15966;

    // 0x180c485c6: mov r13, qword ptr [r12 + 0x120]
    r13 = v15963;

    // 0x180c485d5: mov rdx, qword ptr [r12 + 0x138]
    rdx = v15969;

    // 0x180c485e4: mov rax, qword ptr [r12 + 0x178]
    rax = v15957;

    // 0x180c48625: or bl, r11b
    rbx = t221;

    // 0x180c4863c: or rsi, rax
    rsi = v17441;

    // 0x180c48649: imul rax, rsi
    rax = v17480;

    // 0x180c48657: imul rdi, rsi
    rdi = v17486;

    // 0x180c48668: mov r8, rsi
    r8 = v17494;

    // 0x180c48693: mov r11, qword ptr [rbp - 0x20]
    r11 = v16784;

    // 0x180c48697: mov rsi, r11
    rsi = v17545;

    // 0x180c486aa: mov r10, qword ptr [rbp - 0x30]
    r10 = v16754;

    // 0x180c486ae: imul rdi, r10
    rdi = v17559;

    // 0x180c486b2: mov rbx, qword ptr [rbp - 0x10]
    rbx = v16769;

    // 0x180c486d7: mov rsi, r11
    rsi = v17545;

    // 0x180c486ea: imul rdi, r10
    rdi = v17625;

    // 0x180c4870f: mov rsi, r11
    rsi = v17545;

    // 0x180c48722: imul rdi, r10
    rdi = v17687;

    // 0x180c48736: mov rcx, qword ptr [rbp - 0x18]
    rcx = v17337;

    // 0x180c4874b: mov rcx, r11
    rcx = v17545;

    // 0x180c4875e: imul rsi, r10
    rsi = v17751;

    // 0x180c48783: mov rcx, r11
    rcx = v17545;

    // 0x180c48796: imul rsi, r10
    rsi = v17813;

    // 0x180c487aa: mov rdx, qword ptr [rbp - 0x48]
    rdx = v17220;

    // 0x180c487bf: mov rcx, r11
    rcx = v17545;

    // 0x180c487d2: imul rsi, r10
    rsi = v17877;

    // 0x180c487e6: mov r14, qword ptr [rbp - 0x58]
    r14 = v17376;

    // 0x180c487fb: mov rcx, r11
    rcx = v17545;

    // 0x180c4880e: imul rsi, r10
    rsi = v17941;

    // 0x180c48822: mov rdx, qword ptr [rbp - 0x40]
    rdx = v17324;

    // 0x180c48837: mov rcx, r11
    rcx = v17545;

    // 0x180c4884a: imul rsi, r10
    rsi = v18005;

    // 0x180c48851: mov r10, rbx
    r10 = v17573;

    // 0x180c4889d: mov r8, r9
    r8 = v16712;

    // 0x180c488a3: mov rdx, rcx
    rdx = v18113;

    // 0x180c488b4: mov rcx, rax
    rcx = v18130;

    // 0x180c488d0: imul rdi, r9
    rdi = v18150;

    // 0x180c488f4: mov rdx, rax
    rdx = v18130;

    // 0x180c48907: imul rsi, r9
    rsi = v18214;

    // 0x180c4893a: mov r15, r9
    r15 = v18167;

    // 0x180c4893d: imul r15, rax
    r15 = v18130;

    // 0x180c48951: imul rcx, r9
    rcx = v18304;

    // 0x180c48976: mov rax, r11
    rax = v17545;

    // 0x180c48993: imul rcx, r9
    rcx = v18357;

    // 0x180c489a9: mov r8, rdi
    r8 = v18191;

    // 0x180c48a49: mov rax, qword ptr [rbp - 0x58]
    rax = v17376;

    // 0x180c48a6d: mov rcx, qword ptr [rbp - 0x20]
    rcx = v16784;

    // 0x180c48a81: imul r15, r9
    r15 = v18736;

    // 0x180c48b41: mov r15, qword ptr [rbp - 0x50]
    r15 = v18111;

    // 0x180c48b48: mov rdx, qword ptr [rbp - 0x40]
    rdx = v17324;

    // 0x180c48b4c: mov rdi, qword ptr [rbp - 0xb0]
    rdi = v17246;

    // 0x180c48b53: sub rdx, rdi
    rdx = t222;

    // 0x180c48b56: sub rdx, rcx
    rdx = t223;

    // 0x180c48b59: add rax, rdx
    rax = t224;

    // 0x180c48b69: add rsi, rdx
    rsi = t225;

    // 0x180c48b6c: mov r12, qword ptr [rbp - 0x30]
    r12 = v16754;

    // 0x180c48b70: imul rax, r12
    rax = v19112;

    // 0x180c48b74: sub rsi, rax
    rsi = t226;

    // 0x180c48b81: add rdx, rsi
    rdx = t227;

    // 0x180c48b84: add rax, rcx
    rax = t228;

    // 0x180c48b87: mov r8, qword ptr [rbp - 0x18]
    r8 = v18113;

    // 0x180c48b8b: imul rdx, r8
    rdx = v19153;

    // 0x180c48b96: sub rcx, rax
    rcx = t229;

    // 0x180c48b99: mov rsi, rdi
    rsi = v19094;

    // 0x180c48b9c: sub rcx, rdi
    rcx = t230;

    // 0x180c48b9f: sub rcx, rdx
    rcx = t231;

    // 0x180c48ba2: mov rdi, rcx
    rdi = v19195;

    // 0x180c48baf: add rcx, rdi
    rcx = t232;

    // 0x180c48bb2: add rax, rsi
    rax = t233;

    // 0x180c48bb5: add rax, rdx
    rax = t234;

    // 0x180c48bb8: mov rdi, qword ptr [rbp - 0x28]
    rdi = v16858;

    // 0x180c48bc0: add rax, rcx
    rax = v19223;

    // 0x180c48c02: imul rax, r12
    rax = v19288;

    // 0x180c48c26: imul rdx, r8
    rdx = v19327;

    // 0x180c48c2a: mov r10, qword ptr [rbp - 0x20]
    r10 = v16784;

    // 0x180c48c2e: mov rcx, r10
    rcx = v19339;

    // 0x180c48c44: mov r14, qword ptr [rbp - 0x10]
    r14 = v16769;

    // 0x180c48c52: add rax, r8
    rax = v19379;

    // 0x180c48c5e: mov rdx, r9
    rdx = v19247;

    // 0x180c48c68: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v17350;

    // 0x180c48c6f: sub rcx, rdx
    rcx = v19436;

    // 0x180c48c72: imul rcx, r12
    rcx = v19438;

    // 0x180c48c76: add rcx, rdx
    rcx = v19446;

    // 0x180c48c94: mov rcx, r10
    rcx = v19339;

    // 0x180c48caa: imul rax, r12
    rax = v19492;

    // 0x180c48cb8: mov rsi, qword ptr [rbp - 0x98]
    rsi = v17311;

    // 0x180c48cbf: mov r9, rsi
    r9 = v19514;

    // 0x180c48cc2: xor r9, r8
    r9 = t235;

    // 0x180c48cc5: imul r9, r8
    r9 = t236;

    // 0x180c48cc9: mov rcx, r9
    rcx = v19525;

    // 0x180c48ccc: shr rcx, 0x3c
    rcx = t237;

    // 0x180c48cd0: mov rdx, r9
    rdx = v19525;

    // 0x180c48cd3: shr rdx, 0x20
    rdx = t238;

    // 0x180c48cd7: shr rdx, cl
    rdx = t239;

    // 0x180c48cdd: xor rdx, r9
    rdx = t240;

    // 0x180c48ce0: imul rdx, r8
    rdx = t241;

    // 0x180c48cee: mov r9, rsi
    r9 = v19514;

    // 0x180c48cf1: xor r9, r8
    r9 = t242;

    // 0x180c48cf4: imul r9, r8
    r9 = t243;

    // 0x180c48cf8: mov rcx, r9
    rcx = v19584;

    // 0x180c48cfb: shr rcx, 0x3c
    rcx = t244;

    // 0x180c48cff: mov rax, r9
    rax = v19584;

    // 0x180c48d02: shr rax, 0x20
    rax = t245;

    // 0x180c48d06: shr rax, cl
    rax = t246;

    // 0x180c48d09: xor rax, r9
    rax = t247;

    // 0x180c48d0c: imul rax, r8
    rax = t248;

    // 0x180c48d10: xor rdx, rax
    rdx = t249;

    // 0x180c48d1d: add r14, rdx
    r14 = t250;

    // 0x180c48d2a: mov r8, rsi
    r8 = v19514;

    // 0x180c48d2d: xor r8, rdx
    r8 = t251;

    // 0x180c48d30: imul r8, rdx
    r8 = t252;

    // 0x180c48d34: mov rcx, r8
    rcx = v19652;

    // 0x180c48d37: shr rcx, 0x3c
    rcx = t253;

    // 0x180c48d3b: mov r9, r8
    r9 = v19652;

    // 0x180c48d3e: shr r9, 0x20
    r9 = t254;

    // 0x180c48d42: shr r9, cl
    r9 = t255;

    // 0x180c48d45: xor r9, r8
    r9 = t256;

    // 0x180c48d48: imul r9, rdx
    r9 = t257;

    // 0x180c48d4c: xor r9, rax
    r9 = t258;

    // 0x180c48d59: mov r8, rsi
    r8 = v19514;

    // 0x180c48d5c: xor r8, rdx
    r8 = t259;

    // 0x180c48d5f: imul r8, rdx
    r8 = t260;

    // 0x180c48d63: mov rcx, r8
    rcx = v19710;

    // 0x180c48d66: shr rcx, 0x3c
    rcx = t261;

    // 0x180c48d6a: mov r10, r8
    r10 = v19710;

    // 0x180c48d6d: shr r10, 0x20
    r10 = t262;

    // 0x180c48d71: shr r10, cl
    r10 = t263;

    // 0x180c48d7e: xor rcx, r9
    rcx = t264;

    // 0x180c48d81: xor r10, r8
    r10 = t265;

    // 0x180c48d84: imul r10, rdx
    r10 = t266;

    // 0x180c48d88: xor r10, rax
    r10 = t267;

    // 0x180c48d95: xor r8, r10
    r8 = t268;

    // 0x180c48da5: or r8, rcx
    r8 = t269;

    // 0x180c48da8: sete dl
    rdx = t270;

    // 0x180c48db5: mov r9, rsi
    r9 = v19514;

    // 0x180c48db8: xor r9, r8
    r9 = t271;

    // 0x180c48dbb: imul r9, r8
    r9 = t272;

    // 0x180c48dbf: mov rcx, r9
    rcx = v19819;

    // 0x180c48dc2: shr rcx, 0x3c
    rcx = t273;

    // 0x180c48dc6: mov rbx, r9
    rbx = v19819;

    // 0x180c48dc9: shr rbx, 0x20
    rbx = t274;

    // 0x180c48dcd: shr rbx, cl
    rbx = t275;

    // 0x180c48dd0: xor rbx, r9
    rbx = t276;

    // 0x180c48dd3: imul rbx, r8
    rbx = t277;

    // 0x180c48dd7: xor rbx, rax
    rbx = t278;

    // 0x180c48de9: sete cl
    rcx = t279;

    // 0x180c48dec: mov rsi, rcx
    rsi = v19883;

    // 0x180c48df9: mov rdi, qword ptr [rbp - 0x60]
    rdi = v18191;

    // 0x180c48dfd: mov r8, rdi
    r8 = v19889;

    // 0x180c48e00: xor r8, rax
    r8 = v19887;

    // 0x180c48e07: mov rcx, r8
    rcx = v19900;

    // 0x180c48e0e: mov r9, r8
    r9 = v19900;

    // 0x180c48e26: and esi, edx
    rsi = t280;

    // 0x180c48e3d: mov rdx, rdi
    rdx = v19889;

    // 0x180c48e40: xor rdx, rax
    rdx = v19965;

    // 0x180c48e47: mov rcx, rdx
    rcx = v19976;

    // 0x180c48e4e: mov r8, rdx
    r8 = v19976;

    // 0x180c48e6c: mov rdx, rdi
    rdx = v19889;

    // 0x180c48e6f: xor rdx, rax
    rdx = v20023;

    // 0x180c48e76: mov rcx, rdx
    rcx = v20034;

    // 0x180c48e7d: mov r10, rdx
    r10 = v20034;

    // 0x180c48eab: imul r14, rsi
    r14 = t281;

    // 0x180c48ebf: sub rax, r14
    rax = t282;

    // 0x180c48ec5: imul rax, rsi
    rax = v20114;

    // 0x180c48ec9: mov r11, rsi
    r11 = v20122;

    // 0x180c48edf: mov r10, rdi
    r10 = v19889;

    // 0x180c48ee2: xor r10, r8
    r10 = v20146;

    // 0x180c48ee9: mov rcx, r10
    rcx = v20157;

    // 0x180c48ef0: mov rbx, r10
    rbx = v20157;

    // 0x180c48f1f: mov r10, rsi
    r10 = v20220;

    // 0x180c48f30: xor rdi, rdx
    rdi = v20240;

    // 0x180c48f37: mov rcx, rdi
    rcx = v20249;

    // 0x180c48f3e: mov rsi, rdi
    rsi = v20249;

    // 0x180c48f56: add rax, r14
    rax = t283;

    // 0x180c48f59: mov rcx, rsi
    rcx = v20289;

    // 0x180c48f5c: sub rcx, rax
    rcx = t284;

    // 0x180c48f69: add rbx, rcx
    rbx = t285;

    // 0x180c48f76: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v16942;

    // 0x180c48f7d: mov r9, rsi
    r9 = v20337;

    // 0x180c48f80: xor r9, r8
    r9 = v20335;

    // 0x180c48f87: mov rcx, r9
    rcx = v20348;

    // 0x180c48f8e: mov rdx, r9
    rdx = v20348;

    // 0x180c48f9c: add rbx, rax
    rbx = v20307;

    // 0x180c48fb0: mov r8, rsi
    r8 = v20337;

    // 0x180c48fb3: xor r8, rax
    r8 = v20400;

    // 0x180c48fba: mov rcx, r8
    rcx = v20411;

    // 0x180c48fc1: mov r10, r8
    r10 = v20411;

    // 0x180c48fdf: mov r8, rsi
    r8 = v20337;

    // 0x180c48fe2: mov rdi, rsi
    rdi = v20337;

    // 0x180c48fe5: xor r8, rax
    r8 = v20458;

    // 0x180c48fec: mov rcx, r8
    rcx = v20471;

    // 0x180c48ff3: mov r9, r8
    r9 = v20471;

    // 0x180c49024: mov rsi, qword ptr [rbp - 0x18]
    rsi = v18113;

    // 0x180c49035: sub rax, rbx
    rax = t286;

    // 0x180c49040: imul rax, r8
    rax = v20549;

    // 0x180c49057: mov r9, rdi
    r9 = v20462;

    // 0x180c4905a: mov r12, rdi
    r12 = v20462;

    // 0x180c4905d: xor r9, r8
    r9 = v20590;

    // 0x180c49064: mov rcx, r9
    rcx = v20603;

    // 0x180c4906b: mov r14, r9
    r14 = v20603;

    // 0x180c4909a: mov rdi, rsi
    rdi = v20666;

    // 0x180c490a7: mov r8, r12
    r8 = v20594;

    // 0x180c490aa: xor r8, rdx
    r8 = v20675;

    // 0x180c490b1: mov rcx, r8
    rcx = v20686;

    // 0x180c490b8: mov rsi, r8
    rsi = v20686;

    // 0x180c490d0: mov rcx, rsi
    rcx = v20726;

    // 0x180c490d3: sub rcx, rbx
    rcx = t287;

    // 0x180c490d6: sub rcx, rax
    rcx = t288;

    // 0x180c490e3: add rdx, rcx
    rdx = t289;

    // 0x180c490f0: mov rcx, qword ptr [rbp - 0x28]
    rcx = v16858;

    // 0x180c49104: xor r12, r14
    r12 = v20799;

    // 0x180c4910b: mov rcx, r12
    rcx = v20808;

    // 0x180c49112: mov r10, r12
    r10 = v20808;

    // 0x180c49120: mov rsi, qword ptr [rbp - 0x88]
    rsi = v17419;

    // 0x180c49134: mov r14, rdi
    r14 = v20673;

    // 0x180c49142: lea rcx, [rax + rdx]
    rcx = v20570;

    // 0x180c49146: add rcx, rbx
    rcx = t290;

    // 0x180c49149: sub r10, rbx
    r10 = t291;

    // 0x180c4914c: sub r10, rax
    r10 = t292;

    // 0x180c4914f: sub r10, rdx
    r10 = v20901;

    // 0x180c4915c: sub rax, rcx
    rax = t293;

    // 0x180c49167: mov r8, rdx
    r8 = v20927;

    // 0x180c4916e: sub r10, rax
    r10 = v20909;

    // 0x180c4917b: add rdx, r10
    rdx = t294;

    // 0x180c4917e: add rcx, qword ptr [rbp - 0xc0]
    rcx = t295;

    // 0x180c49185: add rcx, rax
    rcx = v20964;

    // 0x180c49192: add rbx, rcx
    rbx = t296;

    // 0x180c491a0: add rbx, rdx
    rbx = v20982;

    // 0x180c491b1: mov r10, qword ptr [rbp - 0x48]
    r10 = v17220;

    // 0x180c491b5: imul rax, r10
    rax = t297;

    // 0x180c491b9: mov edx, dword ptr [rbp - 0xa8]
    rdx = t298;

    // 0x180c491bf: sub r10, rdx
    r10 = t299;

    // 0x180c491c2: mov r9, r11
    r9 = v20128;

    // 0x180c491c5: mov rcx, r11
    rcx = v20128;

    // 0x180c491c8: imul rcx, r10
    rcx = v21035;

    // 0x180c491cc: sub rax, rdx
    rax = t300;

    // 0x180c491d3: sub rax, rcx
    rax = t301;

    // 0x180c491d6: sub r10, rcx
    r10 = t302;

    // 0x180c491d9: add rcx, rdx
    rcx = t303;

    // 0x180c491dc: mov r11, qword ptr [rbp - 0x30]
    r11 = v20220;

    // 0x180c491e4: add rcx, rax
    rcx = v21086;

    // 0x180c491e7: sub r10, rax
    r10 = v21078;

    // 0x180c491ea: or r14, r8
    r14 = v20933;

    // 0x180c491f1: or r14, rsi
    r14 = v20841;

    // 0x180c491f4: mov rax, r14
    rax = v21134;

    // 0x180c491f7: mov r15, qword ptr [rbp - 0x10]
    r15 = v20557;

    // 0x180c491fb: or rax, r15
    rax = v21143;

    // 0x180c49202: imul r10, rax
    r10 = v21108;

    // 0x180c49206: add r10, rcx
    r10 = t304;

    // 0x180c49213: mov rcx, qword ptr [rbp - 0x90]
    rcx = v17272;

    // 0x180c4921a: mov rax, rcx
    rax = v21177;

    // 0x180c49226: mov r8, rdx
    r8 = v21196;

    // 0x180c49236: mov r12, rcx
    r12 = v21177;

    // 0x180c4923f: mov rdi, rcx
    rdi = v21177;

    // 0x180c49246: mov rax, rcx
    rax = v21177;

    // 0x180c49262: mov r13, qword ptr [rbp - 0xe8]
    r13 = v16593;

    // 0x180c49283: mov r8, qword ptr [rbp - 0x40]
    r8 = v17324;

    // 0x180c49287: sub r8, rdi
    r8 = t305;

    // 0x180c4928a: mov r12, r9
    r12 = v21043;

    // 0x180c4928d: mov rax, r9
    rax = v21043;

    // 0x180c49290: imul rax, r8
    rax = v21360;

    // 0x180c49294: mov rdx, qword ptr [rbp - 0x100]
    rdx = v17233;

    // 0x180c4929b: sub rdx, rdi
    rdx = t306;

    // 0x180c4929e: sub rdx, rax
    rdx = t307;

    // 0x180c492a1: sub r8, rax
    r8 = t308;

    // 0x180c492a4: add rax, rdi
    rax = t309;

    // 0x180c492a7: mov rcx, r11
    rcx = v21094;

    // 0x180c492ae: add rax, rcx
    rax = v21402;

    // 0x180c492b1: sub r8, rcx
    r8 = v21394;

    // 0x180c492b4: sub rdx, rcx
    rdx = v21386;

    // 0x180c492b7: imul r8, r15
    r8 = v21424;

    // 0x180c492bb: add rax, r8
    rax = t310;

    // 0x180c492be: sub rdx, r8
    rdx = t311;

    // 0x180c492c1: mov rbx, r14
    rbx = v21134;

    // 0x180c492c8: add rdx, rax
    rdx = v21444;

    // 0x180c492cf: mov r9, qword ptr [rbp - 0xe0]
    r9 = v19247;

    // 0x180c492d6: mov rax, r9
    rax = v21485;

    // 0x180c492ea: and r8, rsi
    r8 = v21214;

    // 0x180c4930a: or r10, rsi
    r10 = v21541;

    // 0x180c4930d: mov rsi, r9
    rsi = v21485;

    // 0x180c49310: sub rsi, r10
    rsi = v21586;

    // 0x180c49313: mov rax, rsi
    rax = v21588;

    // 0x180c4931a: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v17259;

    // 0x180c49321: sub rdx, r10
    rdx = v21602;

    // 0x180c49328: sub rdx, rax
    rdx = v21604;

    // 0x180c4932b: sub rsi, rax
    rsi = v21588;

    // 0x180c4932e: mov rax, rdx
    rax = v21614;

    // 0x180c49331: mov r14, r11
    r14 = v21094;

    // 0x180c49338: add rcx, rax
    rcx = v21634;

    // 0x180c4933b: sub rsi, rax
    rsi = v21622;

    // 0x180c4933e: sub rdx, rax
    rdx = v21614;

    // 0x180c49341: mov r10, r15
    r10 = v21143;

    // 0x180c49348: add rcx, rsi
    rcx = v21664;

    // 0x180c4934b: sub rdx, rsi
    rdx = v21654;

    // 0x180c49359: add rdx, rcx
    rdx = v21668;

    // 0x180c4936a: mov r9, qword ptr [rbp - 0x50]
    r9 = v18111;

    // 0x180c49371: mov rax, qword ptr [rbp - 0xf8]
    rax = v18365;

    // 0x180c49388: imul rcx, r12
    rcx = v21741;

    // 0x180c49396: mov r15, qword ptr [rbp - 0x90]
    r15 = v17272;

    // 0x180c493b4: mov rax, qword ptr [rbp - 0x58]
    rax = v17376;

    // 0x180c493cb: sub rax, r8
    rax = v21797;

    // 0x180c493ce: sub rdx, r8
    rdx = v21813;

    // 0x180c493d1: add rcx, r8
    rcx = v21821;

    // 0x180c493d4: imul rax, r10
    rax = v21833;

    // 0x180c493ef: add rax, rdx
    rax = v21879;

    // 0x180c493f9: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v18684;

    // 0x180c49403: imul rdx, r12
    rdx = v21912;

    // 0x180c49407: mov rcx, qword ptr [rbp - 0x118]
    rcx = v17285;

    // 0x180c4940e: sub rcx, rdi
    rcx = t312;

    // 0x180c49415: sub rcx, rdx
    rcx = t313;

    // 0x180c49418: mov rdx, r14
    rdx = v21632;

    // 0x180c4941b: or rdx, qword ptr [rbp - 0x28]
    rdx = v21145;

    // 0x180c4941f: imul rcx, rdx
    rcx = v21936;

    // 0x180c49427: add rcx, rax
    rcx = v21953;

    // 0x180c4944b: mov r8, qword ptr [rbp - 0xc8]
    r8 = v19046;

    // 0x180c49452: add r8, rcx
    r8 = v21998;

    // 0x180c49455: add rcx, qword ptr [rbp - 0x110]
    rcx = t314;

    // 0x180c4945c: imul r8, r12
    r8 = v22008;

    // 0x180c49460: mov rdi, r12
    rdi = v21368;

    // 0x180c49463: sub rcx, r8
    rcx = t315;

    // 0x180c49476: imul rcx, rdx
    rcx = v22030;

    // 0x180c4947a: add rax, rcx
    rax = v22056;

    // 0x180c49484: mov rsi, r13
    rsi = v21296;

    // 0x180c49487: mov r13, qword ptr [rbp - 0x108]
    r13 = v17363;

    // 0x180c4948e: mov r9, qword ptr [rbp - 0x70]
    r9 = v21033;

    // 0x180c49492: sub r13, r9
    r13 = t316;

    // 0x180c4949f: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v16942;

    // 0x180c494aa: mov rbx, qword ptr [rbp - 0x68]
    rbx = v19418;

    // 0x180c494ae: sub rdx, rbx
    rdx = v22095;

    // 0x180c494b1: mov r8, rdx
    r8 = v22103;

    // 0x180c494b8: mov rcx, qword ptr [rbp - 0x38]
    rcx = v18758;

    // 0x180c494bf: imul rcx, r12
    rcx = v22119;

    // 0x180c494d1: imul rcx, qword ptr [rbp - 0x20]
    rcx = t317;

    // 0x180c494e0: add r10, rcx
    r10 = t318;

    // 0x180c494e3: imul r10, r12
    r10 = v22150;

    // 0x180c494e7: imul rdi, r13
    rdi = v22085;

    // 0x180c494eb: mov r12, qword ptr [rbp - 0x98]
    r12 = v17311;

    // 0x180c494f2: sub r12, r9
    r12 = t319;

    // 0x180c494f5: lea r15, [rdi + r9]
    r15 = t320;

    // 0x180c494f9: sub r12, rdi
    r12 = t321;

    // 0x180c494fc: sub r13, rdi
    r13 = t322;

    // 0x180c494ff: sub rax, rbx
    rax = v22097;

    // 0x180c49502: mov r9, rbx
    r9 = v22101;

    // 0x180c49505: sub rax, r8
    rax = v22194;

    // 0x180c49508: mov r11, qword ptr [rbp - 0x30]
    r11 = v20220;

    // 0x180c49510: sub rcx, r10
    rcx = t323;

    // 0x180c4951d: add r14, rcx
    r14 = t324;

    // 0x180c49524: mov rdi, r12
    rdi = v22178;

    // 0x180c4952b: add r15, r11
    r15 = v22176;

    // 0x180c4952e: sub r13, r11
    r13 = v22186;

    // 0x180c49531: sub rdi, r11
    rdi = v22240;

    // 0x180c49534: mov r11, r13
    r11 = v22254;

    // 0x180c49537: imul r11, qword ptr [rbp - 0x10]
    r11 = v22270;

    // 0x180c4953c: add r15, r11
    r15 = t325;

    // 0x180c4953f: sub rdi, r11
    rdi = t326;

    // 0x180c4954a: add rdi, r15
    rdi = v22276;

    // 0x180c49562: mov r12b, byte ptr [rbp - 1]
    r12 = t327;

    // 0x180c49566: or r12b, byte ptr [rbp - 2]
    r12 = t328;

    // 0x180c49574: mov rbx, qword ptr [rbp - 0xb8]
    rbx = v17350;

    // 0x180c4957b: imul r11, rbx
    r11 = t329;

    // 0x180c4957f: sub rbx, rdi
    rbx = t330;

    // 0x180c4958c: add rbx, r15
    rbx = t331;

    // 0x180c49597: mov r13, qword ptr [rbp - 0xd8]
    r13 = v20673;

    // 0x180c4959e: or r12, r13
    r12 = v22368;

    // 0x180c495a5: sub r11, r12
    r11 = v22337;

    // 0x180c495a8: sub r11, rdi
    r11 = t332;

    // 0x180c495ab: add r11, r15
    r11 = t333;

    // 0x180c495ae: mov r15, qword ptr [rbp - 0x78]
    r15 = v20927;

    // 0x180c495b6: sub rbx, r11
    rbx = v22351;

    // 0x180c495b9: sub rbx, r12
    rbx = v22411;

    // 0x180c495bc: add r12, rdi
    r12 = v22317;

    // 0x180c495bf: add r12, r11
    r12 = v22427;

    // 0x180c495cf: mov r11, qword ptr [rbp - 0x88]
    r11 = v20841;

    // 0x180c495da: add rdi, rbx
    rdi = v22445;

    // 0x180c495dd: mov r12, rsi
    r12 = v22079;

    // 0x180c495eb: sub rdx, r8
    rdx = v22103;

    // 0x180c495ee: add rdi, rax
    rdi = v22214;

    // 0x180c495f1: sub rdx, rax
    rdx = v22482;

    // 0x180c495f9: add rdx, rdi
    rdx = v22490;

    // 0x180c49603: mov rdx, qword ptr [rbp - 0x58]
    rdx = v17376;

    // 0x180c49607: mov rax, qword ptr [rbp - 0x90]
    rax = v17272;

    // 0x180c49611: mov rsi, qword ptr [rbp - 0x38]
    rsi = v22127;

    // 0x180c4961b: imul rdx, qword ptr [rbp - 0x40]
    rdx = v22551;

    // 0x180c4962b: mov rax, qword ptr [rbp - 0x120]
    rax = v17494;

    // 0x180c49632: mov rdi, qword ptr [rbp - 0x138]
    rdi = v17389;

    // 0x180c4963c: mov r8, qword ptr [rbp - 0x130]
    r8 = v17517;

    // 0x180c49647: add rdx, r8
    rdx = v22593;

    // 0x180c4964a: add rdx, qword ptr [rbp - 0x128]
    rdx = v18056;

    // 0x180c4966b: mov rdi, qword ptr [rbp - 0xc0]
    rdi = v17207;

    // 0x180c4968a: sub rdi, rax
    rdi = v22637;

    // 0x180c496a8: add rdi, rax
    rdi = v22691;

    // 0x180c496ab: add rdi, r8
    rdi = v22693;

    // 0x180c496f0: imul rax, qword ptr [rbp - 0x20]
    rax = t334;

    // 0x180c496f5: sub rcx, r14
    rcx = v22218;

    // 0x180c49702: add rdx, rcx
    rdx = t335;

    // 0x180c49705: imul rdx, qword ptr [rbp - 0x10]
    rdx = v22781;

    // 0x180c4970a: sub rcx, rdx
    rcx = t336;

    // 0x180c49717: add rdi, rcx
    rdi = t337;

    // 0x180c4971f: sub rcx, rdi
    rcx = v22793;

    // 0x180c4972c: add r8, rcx
    r8 = t338;

    // 0x180c49733: add rax, qword ptr [rbp - 0xb0]
    rax = t339;

    // 0x180c4973a: add rax, r10
    rax = t340;

    // 0x180c4973d: add rax, r14
    rax = v22845;

    // 0x180c49740: add rax, rdx
    rax = t341;

    // 0x180c49743: add rax, rdi
    rax = v22861;

    // 0x180c49746: add rax, r8
    rax = v22869;

    // 0x180c49753: add rcx, rax
    rcx = t342;

    // 0x180c49756: add rcx, qword ptr [rbp - 0x80]
    rcx = t343;

    // 0x180c49761: pop rbp
    rbp = v15957;

    // 0x1803a6e59: mov rsp, r12
    rsp = v22467;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v21167;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v21466;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v21699;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v21891;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = v15732;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v21968;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v22060;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v22296;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v16167;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v15966;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v22459;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v15969;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v22510;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v22563;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = v15774;

    // 0x180019c50: mov r15, r8
    r15 = v22935;

    // 0x180019c53: mov rbp, rdx
    rbp = v22945;

    // 0x180019c56: mov rsi, rcx
    rsi = v22943;

    // 0x180019c59: mov r14, qword ptr [rsp + 0xd0]
    r14 = v19450;

    // 0x180019c6b: mov rdi, r9
    rdi = v22957;

    // 0x180019c6e: imul rdi, rdx
    rdi = t344;

    // 0x180019c72: mov r8, rdi
    r8 = v23123;

    // 0x180019c75: shr r8, 0x20
    r8 = t345;

    // 0x180019c79: mov rcx, rdi
    rcx = v23123;

    // 0x180019c7c: shr rcx, 0x3c
    rcx = t346;

    // 0x180019c80: shr r8, cl
    r8 = t347;

    // 0x180019e8d: pop rbx
    rbx = v22963;

    // 0x180019e8e: pop rbp
    rbp = v22985;

    // 0x180019e8f: pop rdi
    rdi = v22929;

    // 0x180019e90: pop rsi
    rsi = v22971;

    // 0x180019e91: pop r12
    r12 = v22965;

    // 0x180019e93: pop r13
    r13 = v22975;

    // 0x180019e95: pop r14
    r14 = v22955;

    // 0x180019e97: pop r15
    r15 = v22951;

    // 0x180390143: pop rax
    rax = v22983;

    // 0x18039025e: pop rbx
    rbx = v23169;

    // 0x18039025f: pop rax
    rax = v23258;

    // 0x1803901b4: pop rax
    rax = v23385;

    // 0x180390241: lea r12, [rsp + 8]
    r12 = 0x7fff001fee40;

    // 0x180cf55a2: mov rax, qword ptr [r12]
    rax = v23812;

    // 0x180c48373: mov rbp, rsp
    rbp = v23905;

    // 0x180c48376: sub rsp, 0x150
    rsp = 0x7fff001fece0;

    // 0x180c4837d: mov r9, qword ptr [r12 + 0x198]
    r9 = v23866;

    // 0x180c483b5: mov rsi, rcx
    rsi = v23969;

    // 0x180c483bc: mov rdx, qword ptr [r12 + 0xc0]
    rdx = v23533;

    // 0x180c483e6: imul rcx, rsi
    rcx = v24028;

    // 0x180c483ed: add r8, rcx
    r8 = 0xcac518cc1407254f;

    // 0x180c48406: mov rcx, qword ptr [r12 + 0x170]
    rcx = v23546;

    // 0x180c4841b: setb bl
    rbx = t348;

    // 0x180c48428: mov rdi, rcx
    rdi = v24086;

    // 0x180c4842b: mov rdx, rcx
    rdx = v24086;

    // 0x180c4842e: xor rdi, rsi
    rdi = v24100;

    // 0x180c48435: mov rcx, rdi
    rcx = v24113;

    // 0x180c4843c: mov rax, rdi
    rax = v24113;

    // 0x180c48457: mov rdi, rdx
    rdi = v24104;

    // 0x180c4845a: mov r10, rdx
    r10 = v24104;

    // 0x180c4845d: xor rdi, rsi
    rdi = v24153;

    // 0x180c48464: mov rcx, rdi
    rcx = v24166;

    // 0x180c4846b: mov rdx, rdi
    rdx = v24166;

    // 0x180c48478: imul rdx, rsi
    rdx = 0x27d7c1a8079c35e9;

    // 0x180c48482: mov r11d, ecx
    r11 = 0xf9c2556a;

    // 0x180c4849b: sete r14b
    r14 = 0x0;

    // 0x180c484ad: mov rsi, r10
    rsi = v24157;

    // 0x180c484b0: mov r15, r10
    r15 = v24157;

    // 0x180c484ba: xor rsi, rax
    rsi = v24254;

    // 0x180c484c1: mov rcx, rsi
    rcx = v24278;

    // 0x180c484c8: mov rdi, rsi
    rdi = v24278;

    // 0x180c484ed: sete r10b
    r10 = 0x0;

    // 0x180c484ff: mov rsi, r15
    rsi = v24258;

    // 0x180c48502: xor rsi, rax
    rsi = v24352;

    // 0x180c48505: imul rsi, rax
    rsi = 0x904b06b81088421;

    // 0x180c48509: mov rcx, rsi
    rcx = v24363;

    // 0x180c4850c: shr rcx, 0x3c
    rcx = 0x0;

    // 0x180c48510: mov rdi, rsi
    rdi = v24363;

    // 0x180c48517: shr rdi, cl
    rdi = v24378;

    // 0x180c48521: xor rdi, rdx
    rdi = 0x7bdb03a608ad0203;

    // 0x180c48531: movups xmm0, xmmword ptr [r12 + 0x150]
    zmm0 = 0x0;

    // 0x180c4853a: mov rax, qword ptr [r12]
    rax = v23845;

    // 0x180c48545: mov rax, qword ptr [r12 + 8]
    rax = v23175;

    // 0x180c4854e: mov rax, qword ptr [r12 + 0x38]
    rax = v23145;

    // 0x180c4855a: mov rax, qword ptr [r12 + 0x50]
    rax = v23369;

    // 0x180c48566: mov rax, qword ptr [r12 + 0x78]
    rax = v23138;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t349;
    *(uint8_t*)0x7fff001fee4e = t350;
    *(uint8_t*)0x7fff001fee4d = t351;
    *(uint8_t*)0x7fff001fee4c = t352;
    *(uint8_t*)0x7fff001fee4b = t353;
    *(uint8_t*)0x7fff001fee4a = t354;
    *(uint8_t*)0x7fff001fee49 = t355;
    *(uint64_t*)0x7fff001fee48 = v2059;

    // 0x18039013e: mov qword ptr [rsp + 0x20], rax
    *(uint64_t*)0x7fff001fee50 = v2109;

    // 0x18039014e: mov qword ptr [rsp + 0x40], r8
    *(uint8_t*)0x7fff001fee7f = t356;
    *(uint8_t*)0x7fff001fee7e = t357;
    *(uint8_t*)0x7fff001fee7d = t358;
    *(uint8_t*)0x7fff001fee7c = t359;
    *(uint8_t*)0x7fff001fee7b = t360;
    *(uint8_t*)0x7fff001fee7a = t361;
    *(uint8_t*)0x7fff001fee79 = t362;
    *(uint64_t*)0x7fff001fee78 = v2050;

    // 0x180390247: push rax
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t363;
    *(uint8_t*)0x7fff001fee26 = t364;
    *(uint8_t*)0x7fff001fee25 = t365;
    *(uint8_t*)0x7fff001fee24 = t366;
    *(uint8_t*)0x7fff001fee23 = t367;
    *(uint8_t*)0x7fff001fee22 = t368;
    *(uint8_t*)0x7fff001fee21 = t369;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x180390259: mov qword ptr [rsp + 0x70], rbx
    *(uint64_t*)0x7fff001fee90 = v2234;

    // 0x180390169: mov qword ptr [rsp + 0x80], rcx
    *(uint8_t*)0x7fff001feebf = t370;
    *(uint8_t*)0x7fff001feebe = t371;
    *(uint8_t*)0x7fff001feebd = t372;
    *(uint8_t*)0x7fff001feebc = t373;
    *(uint8_t*)0x7fff001feebb = t374;
    *(uint8_t*)0x7fff001feeba = t375;
    *(uint8_t*)0x7fff001feeb9 = t376;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t377;
    *(uint8_t*)0x7fff001feec6 = t378;
    *(uint8_t*)0x7fff001feec5 = t379;
    *(uint8_t*)0x7fff001feec4 = t380;
    *(uint8_t*)0x7fff001feec3 = t381;
    *(uint8_t*)0x7fff001feec2 = t382;
    *(uint8_t*)0x7fff001feec1 = t383;
    *(uint64_t*)0x7fff001feec0 = v2049;

    // 0x18039018a: mov qword ptr [rsp + 0xa8], r15
    *(uint8_t*)0x7fff001feee7 = t384;
    *(uint8_t*)0x7fff001feee6 = t385;
    *(uint8_t*)0x7fff001feee5 = t386;
    *(uint8_t*)0x7fff001feee4 = t387;
    *(uint8_t*)0x7fff001feee3 = t388;
    *(uint8_t*)0x7fff001feee2 = t389;
    *(uint8_t*)0x7fff001feee1 = t390;
    *(uint64_t*)0x7fff001feee0 = v2055;

    // 0x18039019b: mov qword ptr [rsp + 0xc0], r14
    *(uint8_t*)0x7fff001feeff = t391;
    *(uint8_t*)0x7fff001feefe = t392;
    *(uint8_t*)0x7fff001feefd = t393;
    *(uint8_t*)0x7fff001feefc = t394;
    *(uint8_t*)0x7fff001feefb = t395;
    *(uint8_t*)0x7fff001feefa = t396;
    *(uint8_t*)0x7fff001feef9 = t397;
    *(uint64_t*)0x7fff001feef8 = v2054;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v2250;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint64_t*)0x7fff001fef00 = v2398;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t398;
    *(uint8_t*)0x7fff001fef0e = t399;
    *(uint8_t*)0x7fff001fef0d = t400;
    *(uint8_t*)0x7fff001fef0c = t401;
    *(uint8_t*)0x7fff001fef0b = t402;
    *(uint8_t*)0x7fff001fef0a = t403;
    *(uint8_t*)0x7fff001fef09 = t404;
    *(uint64_t*)0x7fff001fef08 = v2051;

    // 0x1803901ce: mov qword ptr [rsp + 0xf8], rbx
    *(uint8_t*)0x7fff001fef37 = t405;
    *(uint8_t*)0x7fff001fef36 = t406;
    *(uint8_t*)0x7fff001fef35 = t407;
    *(uint8_t*)0x7fff001fef34 = t408;
    *(uint8_t*)0x7fff001fef33 = t409;
    *(uint8_t*)0x7fff001fef32 = t410;
    *(uint8_t*)0x7fff001fef31 = t411;
    *(uint64_t*)0x7fff001fef30 = v2247;

    // 0x1803901ef: mov qword ptr [rsp + 0x128], rsi
    *(uint8_t*)0x7fff001fef67 = t412;
    *(uint8_t*)0x7fff001fef66 = t413;
    *(uint8_t*)0x7fff001fef65 = t414;
    *(uint8_t*)0x7fff001fef64 = t415;
    *(uint8_t*)0x7fff001fef63 = t416;
    *(uint8_t*)0x7fff001fef62 = t417;
    *(uint8_t*)0x7fff001fef61 = t418;
    *(uint64_t*)0x7fff001fef60 = v2058;

    // 0x180390200: mov qword ptr [rsp + 0x140], r13
    *(uint8_t*)0x7fff001fef7f = t419;
    *(uint8_t*)0x7fff001fef7e = t420;
    *(uint8_t*)0x7fff001fef7d = t421;
    *(uint8_t*)0x7fff001fef7c = t422;
    *(uint8_t*)0x7fff001fef7b = t423;
    *(uint8_t*)0x7fff001fef7a = t424;
    *(uint8_t*)0x7fff001fef79 = t425;
    *(uint64_t*)0x7fff001fef78 = v2053;

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t426;
    *(uint8_t*)0x7fff001fefbe = t427;
    *(uint8_t*)0x7fff001fefbd = t428;
    *(uint8_t*)0x7fff001fefbc = t429;
    *(uint8_t*)0x7fff001fefbb = t430;
    *(uint8_t*)0x7fff001fefba = t431;
    *(uint8_t*)0x7fff001fefb9 = t432;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x1803eda1b: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x180fed1c9: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x180fed1da: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x18051294f: push rbp
    *(uint8_t*)0x7fff001fee37 = t426;
    *(uint8_t*)0x7fff001fee36 = t427;
    *(uint8_t*)0x7fff001fee35 = t428;
    *(uint8_t*)0x7fff001fee34 = t429;
    *(uint8_t*)0x7fff001fee33 = t430;
    *(uint8_t*)0x7fff001fee32 = t431;
    *(uint8_t*)0x7fff001fee31 = t432;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180512976: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x9220d1cc2b7180f;

    // 0x18051297c: mov qword ptr [rbp - 0xe8], rcx
    *(uint64_t*)0x7fff001fed48 = v2813;

    // 0x18051298f: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x9220d1cc2b71810;

    // 0x18051299f: mov qword ptr [rbp - 0x18], r8
    *(uint64_t*)0x7fff001fee18 = v2792;

    // 0x1805129a9: mov qword ptr [rbp - 0x60], rcx
    *(uint64_t*)0x7fff001fedd0 = v2843;

    // 0x1805129be: mov qword ptr [rbp - 0x1a0], rdi
    *(uint8_t*)0x7fff001fec97 = 0xd3;
    *(uint8_t*)0x7fff001fec96 = 0xdf;
    *(uint8_t*)0x7fff001fec95 = 0x5c;
    *(uint8_t*)0x7fff001fec94 = 0x98;
    *(uint8_t*)0x7fff001fec93 = 0x41;
    *(uint8_t*)0x7fff001fec92 = 0x77;
    *(uint8_t*)0x7fff001fec91 = 0x89;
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
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint64_t*)0x7fff001fecb0 = v3226;

    // 0x180512b01: mov qword ptr [rbp - 0xf0], r15
    *(uint64_t*)0x7fff001fed40 = v3054;

    // 0x180512b2d: mov qword ptr [rbp - 0x48], rdx
    *(uint64_t*)0x7fff001fede8 = v3201;

    // 0x180512b43: mov qword ptr [rbp - 0x178], rdx
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint64_t*)0x7fff001fecb8 = v3339;

    // 0x180512b66: mov qword ptr [rbp - 0x108], rcx
    *(uint64_t*)0x7fff001fed28 = v3372;

    // 0x180512b72: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t433;
    *(uint8_t*)0x7fff001fee16 = t434;
    *(uint8_t*)0x7fff001fee15 = t435;
    *(uint8_t*)0x7fff001fee14 = t436;
    *(uint8_t*)0x7fff001fee13 = t437;
    *(uint8_t*)0x7fff001fee12 = t438;
    *(uint8_t*)0x7fff001fee11 = t439;
    *(uint64_t*)0x7fff001fee10 = v3385;

    // 0x180512b7b: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = t440;
    *(uint8_t*)0x7fff001fed16 = t441;
    *(uint8_t*)0x7fff001fed15 = t442;
    *(uint8_t*)0x7fff001fed14 = t443;
    *(uint8_t*)0x7fff001fed13 = t444;
    *(uint8_t*)0x7fff001fed12 = t445;
    *(uint8_t*)0x7fff001fed11 = t446;
    *(uint64_t*)0x7fff001fed10 = v3398;

    // 0x180512b87: mov qword ptr [rbp - 0xb8], rcx
    *(uint64_t*)0x7fff001fed78 = v3411;

    // 0x180512b93: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = t447;
    *(uint8_t*)0x7fff001fed0e = t448;
    *(uint8_t*)0x7fff001fed0d = t449;
    *(uint8_t*)0x7fff001fed0c = t450;
    *(uint8_t*)0x7fff001fed0b = t451;
    *(uint8_t*)0x7fff001fed0a = t452;
    *(uint8_t*)0x7fff001fed09 = t453;
    *(uint64_t*)0x7fff001fed08 = v3424;

    // 0x180512ba2: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = t454;
    *(uint8_t*)0x7fff001fecfe = t455;
    *(uint8_t*)0x7fff001fecfd = t456;
    *(uint8_t*)0x7fff001fecfc = t457;
    *(uint8_t*)0x7fff001fecfb = t458;
    *(uint8_t*)0x7fff001fecfa = t459;
    *(uint8_t*)0x7fff001fecf9 = t460;
    *(uint64_t*)0x7fff001fecf8 = v3437;

    // 0x180512bb1: mov qword ptr [rbp - 0x148], rcx
    *(uint64_t*)0x7fff001fece8 = v3450;

    // 0x180512bc0: mov qword ptr [rbp - 0x150], rcx
    *(uint8_t*)0x7fff001fece7 = t461;
    *(uint8_t*)0x7fff001fece6 = t462;
    *(uint8_t*)0x7fff001fece5 = t463;
    *(uint8_t*)0x7fff001fece4 = t464;
    *(uint8_t*)0x7fff001fece3 = t465;
    *(uint8_t*)0x7fff001fece2 = t466;
    *(uint8_t*)0x7fff001fece1 = t467;
    *(uint64_t*)0x7fff001fece0 = v3463;

    // 0x180512bcf: mov qword ptr [rbp - 0x158], rcx
    *(uint8_t*)0x7fff001fecdf = t468;
    *(uint8_t*)0x7fff001fecde = t469;
    *(uint8_t*)0x7fff001fecdd = t470;
    *(uint8_t*)0x7fff001fecdc = t471;
    *(uint8_t*)0x7fff001fecdb = t472;
    *(uint8_t*)0x7fff001fecda = t473;
    *(uint8_t*)0x7fff001fecd9 = t474;
    *(uint64_t*)0x7fff001fecd8 = v3476;

    // 0x180512bde: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = t475;
    *(uint8_t*)0x7fff001fed86 = t476;
    *(uint8_t*)0x7fff001fed85 = t477;
    *(uint8_t*)0x7fff001fed84 = t478;
    *(uint8_t*)0x7fff001fed83 = t479;
    *(uint8_t*)0x7fff001fed82 = t480;
    *(uint8_t*)0x7fff001fed81 = t481;
    *(uint64_t*)0x7fff001fed80 = v3489;

    // 0x180512bed: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = t482;
    *(uint8_t*)0x7fff001fed36 = t483;
    *(uint8_t*)0x7fff001fed35 = t484;
    *(uint8_t*)0x7fff001fed34 = t485;
    *(uint8_t*)0x7fff001fed33 = t486;
    *(uint8_t*)0x7fff001fed32 = t487;
    *(uint8_t*)0x7fff001fed31 = t488;
    *(uint64_t*)0x7fff001fed30 = v3502;

    // 0x180512bfc: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = t489;
    *(uint8_t*)0x7fff001fed3e = t490;
    *(uint8_t*)0x7fff001fed3d = t491;
    *(uint8_t*)0x7fff001fed3c = t492;
    *(uint8_t*)0x7fff001fed3b = t493;
    *(uint8_t*)0x7fff001fed3a = t494;
    *(uint8_t*)0x7fff001fed39 = t495;
    *(uint64_t*)0x7fff001fed38 = v3515;

    // 0x180512c0b: mov qword ptr [rbp - 0x190], rcx
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint64_t*)0x7fff001feca0 = v3528;

    // 0x180512c1a: mov qword ptr [rbp - 0x188], rcx
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x0;
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0x0;
    *(uint64_t*)0x7fff001feca8 = v3541;

    // 0x180512c29: mov qword ptr [rbp - 0x198], rcx
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x0;
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x0;
    *(uint64_t*)0x7fff001fec98 = v3554;

    // 0x180512c69: mov qword ptr [rcx + r10], r13
    *(uint64_t*)0x7fff001fec80 = v3140;

    // 0x180512c83: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180512c89: mov qword ptr [rbp - 0x168], rdx
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v3676;

    // 0x180512d2b: mov qword ptr [rbp - 0x58], r14
    *(uint64_t*)0x7fff001fedd8 = v3693;

    // 0x180512d66: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v3938;

    // 0x180512d87: mov qword ptr [rbp - 0xa0], r12
    *(uint64_t*)0x7fff001fed90 = v2673;

    // 0x180512dac: cmp rcx, rdi
    *(bytes<0>*)<sym> = 0xfa0c348aea827c1a;

    // 0x180512de3: mov qword ptr [rbp - 0xe0], r11
    *(uint64_t*)0x7fff001fed50 = v4028;

    // 0x180512ded: mov qword ptr [rbp - 0x38], r8
    *(uint8_t*)0x7fff001fedff = t496;
    *(uint8_t*)0x7fff001fedfe = t497;
    *(uint8_t*)0x7fff001fedfd = t498;
    *(uint8_t*)0x7fff001fedfc = t499;
    *(uint8_t*)0x7fff001fedfb = t500;
    *(uint8_t*)0x7fff001fedfa = t501;
    *(uint8_t*)0x7fff001fedf9 = t502;
    *(uint64_t*)0x7fff001fedf8 = v4094;

    // 0x180512dfe: cmp rcx, rdi
    *(bytes<0>*)<sym> = 0x5e3437bcaaa56ca0;

    // 0x180512e05: mov qword ptr [rbp - 0x98], r11
    *(uint64_t*)0x7fff001fed98 = v4130;

    // 0x180512e1d: mov qword ptr [rbp - 0x40], r12
    *(uint8_t*)0x7fff001fedf7 = t503;
    *(uint8_t*)0x7fff001fedf6 = t504;
    *(uint8_t*)0x7fff001fedf5 = t505;
    *(uint8_t*)0x7fff001fedf4 = t506;
    *(uint8_t*)0x7fff001fedf3 = t507;
    *(uint8_t*)0x7fff001fedf2 = t508;
    *(uint8_t*)0x7fff001fedf1 = t509;
    *(uint64_t*)0x7fff001fedf0 = v4164;

    // 0x180512ec2: mov qword ptr [rbp - 0x30], r8
    *(uint64_t*)0x7fff001fee00 = v4362;

    // 0x180512edb: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = t510;
    *(uint8_t*)0x7fff001fedbe = t511;
    *(uint8_t*)0x7fff001fedbd = t512;
    *(uint8_t*)0x7fff001fedbc = t513;
    *(uint8_t*)0x7fff001fedbb = t514;
    *(uint8_t*)0x7fff001fedba = t515;
    *(uint8_t*)0x7fff001fedb9 = t516;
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
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x0;
    *(uint8_t*)0x7fff001fec8c = 0x0;
    *(uint8_t*)0x7fff001fec8b = 0x0;
    *(uint8_t*)0x7fff001fec8a = 0x0;
    *(uint8_t*)0x7fff001fec89 = 0x0;
    *(uint8_t*)0x7fff001fec88 = 0x0;
    *(uint128_t*)0x7fff001fec80 = 0x9890c60234f724e;

    // 0x180513052: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v4826;

    // 0x180513089: mov qword ptr [rcx + r10], r15
    *(uint8_t*)0x7fff001fec87 = 0x9;
    *(uint8_t*)0x7fff001fec86 = 0x79;
    *(uint8_t*)0x7fff001fec85 = 0xc;
    *(uint8_t*)0x7fff001fec84 = 0xa1;
    *(uint8_t*)0x7fff001fec83 = 0xd2;
    *(uint8_t*)0x7fff001fec82 = 0xf0;
    *(uint8_t*)0x7fff001fec81 = 0x6c;
    *(uint64_t*)0x7fff001fec80 = v4881;

    // 0x1805130ab: mov qword ptr [rbp - 0xd8], r10
    *(uint64_t*)0x7fff001fed58 = v4928;

    // 0x1805130f3: mov qword ptr [rbp - 0x170], r9
    *(uint8_t*)0x7fff001fecc7 = t517;
    *(uint8_t*)0x7fff001fecc6 = t518;
    *(uint8_t*)0x7fff001fecc5 = t519;
    *(uint8_t*)0x7fff001fecc4 = t520;
    *(uint8_t*)0x7fff001fecc3 = t521;
    *(uint8_t*)0x7fff001fecc2 = t522;
    *(uint8_t*)0x7fff001fecc1 = t523;
    *(uint64_t*)0x7fff001fecc0 = v5017;

    // 0x180513110: and r10d, edi
    *(bytes<0>*)<sym> = t524;

    // 0x180513113: mov qword ptr [rbp - 0x18], r10
    *(uint8_t*)0x7fff001fee1f = t525;
    *(uint8_t*)0x7fff001fee1e = t526;
    *(uint8_t*)0x7fff001fee1d = t527;
    *(uint8_t*)0x7fff001fee1c = t528;
    *(uint8_t*)0x7fff001fee1b = t529;
    *(uint8_t*)0x7fff001fee1a = t530;
    *(uint8_t*)0x7fff001fee19 = t531;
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
    *(uint64_t*)0x7fff001fee20 = v5319;

    // 0x18051329f: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v5539;

    // 0x1805132c7: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v5585;

    // 0x1805132cf: mov qword ptr [rbp - 0x70], rdx
    *(uint64_t*)0x7fff001fedc0 = v5598;

    // 0x1805132e3: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t532;
    *(uint8_t*)0x7fff001fedb6 = t533;
    *(uint8_t*)0x7fff001fedb5 = t534;
    *(uint8_t*)0x7fff001fedb4 = t535;
    *(uint8_t*)0x7fff001fedb3 = t536;
    *(uint8_t*)0x7fff001fedb2 = t537;
    *(uint8_t*)0x7fff001fedb1 = t538;
    *(uint64_t*)0x7fff001fedb0 = v5623;

    // 0x18051334c: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0xbfc33aaae6b6028c;

    // 0x18051338e: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x681a67cc7d2b119b;

    // 0x1805133d0: mov qword ptr [rcx + r10], r15
    *(uint8_t*)0x7fff001ff027 = t539;
    *(uint8_t*)0x7fff001ff026 = t540;
    *(uint8_t*)0x7fff001ff025 = t541;
    *(uint8_t*)0x7fff001ff024 = t542;
    *(uint8_t*)0x7fff001ff023 = t543;
    *(uint8_t*)0x7fff001ff022 = t544;
    *(uint8_t*)0x7fff001ff021 = t545;
    *(uint64_t*)0x7fff001ff020 = v5885;

    // 0x1805133eb: cmp r8, rax
    *(bytes<0>*)<sym> = 0x3d59b7dd9efcd742;

    // 0x180513432: mov qword ptr [rbp - 0xc8], r11
    *(uint64_t*)0x7fff001fed68 = v5004;

    // 0x18051343e: test r8d, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180513446: cmp r8w, bx
    *(bytes<0>*)<sym> = 0xfb06;

    // 0x18051347f: cmp dx, r9w
    *(bytes<0>*)<sym> = 0xf9f3;

    // 0x18051348b: test esi, 0x7ff
    *(bytes<0>*)<sym> = 0x60d;

    // 0x18051349d: test edx, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1805134db: cmp rax, rcx
    *(bytes<0>*)<sym> = 0xffffffff2d0f9306;

    // 0x1805134e3: test r11d, r11d
    *(bytes<0>*)<sym> = 0xd2f06cfa;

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

    // 0x180513725: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v7145;

    // 0x18051372f: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t546;
    *(uint8_t*)0x7fff001fedb6 = t547;
    *(uint8_t*)0x7fff001fedb5 = t548;
    *(uint8_t*)0x7fff001fedb4 = t549;
    *(uint8_t*)0x7fff001fedb3 = t550;
    *(uint8_t*)0x7fff001fedb2 = t551;
    *(uint8_t*)0x7fff001fedb1 = t552;
    *(uint64_t*)0x7fff001fedb0 = v7171;

    // 0x18051376b: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v7235;

    // 0x18051376f: movzx ecx, cl
    *(bytes<0>*)<sym> = t553;
    *(bytes<0>*)<sym> = t554;

    // 0x180513779: and ecx, r12d
    *(bytes<0>*)<sym> = t555;

    // 0x18051377f: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = t556;
    *(uint8_t*)0x7fff001fedce = t557;
    *(uint8_t*)0x7fff001fedcd = t558;
    *(uint8_t*)0x7fff001fedcc = t559;
    *(uint8_t*)0x7fff001fedcb = t560;
    *(uint8_t*)0x7fff001fedca = t561;
    *(uint8_t*)0x7fff001fedc9 = t562;
    *(uint64_t*)0x7fff001fedc8 = v7267;

    // 0x1805137ac: cmp rsi, r8
    *(bytes<0>*)<sym> = 0xffffffffffff0040;

    // 0x1805137bf: cmp r8, rsi
    *(bytes<0>*)<sym> = 0xffff;

    // 0x1805137fc: mov qword ptr [rax], r14
    *(uint8_t*)0x7fff001fee47 = t563;
    *(uint8_t*)0x7fff001fee46 = t564;
    *(uint8_t*)0x7fff001fee45 = t565;
    *(uint8_t*)0x7fff001fee44 = t566;
    *(uint8_t*)0x7fff001fee43 = t567;
    *(uint8_t*)0x7fff001fee42 = t568;
    *(uint8_t*)0x7fff001fee41 = t569;
    *(uint64_t*)0x7fff001fee40 = v7179;

    // 0x1805137ff: mov qword ptr [rax + 0x38], rdx
    *(uint8_t*)0x7fff001fee7f = t570;
    *(uint8_t*)0x7fff001fee7e = t571;
    *(uint8_t*)0x7fff001fee7d = t572;
    *(uint8_t*)0x7fff001fee7c = t573;
    *(uint8_t*)0x7fff001fee7b = t574;
    *(uint8_t*)0x7fff001fee7a = t575;
    *(uint8_t*)0x7fff001fee79 = t576;
    *(uint64_t*)0x7fff001fee78 = v7440;

    // 0x180513888: mov qword ptr [rbp - 0x90], rcx
    *(uint64_t*)0x7fff001feda0 = v7615;

    // 0x1805138cd: mov qword ptr [rax + 0x78], rdx
    *(uint8_t*)0x7fff001feebf = t577;
    *(uint8_t*)0x7fff001feebe = t578;
    *(uint8_t*)0x7fff001feebd = t579;
    *(uint8_t*)0x7fff001feebc = t580;
    *(uint8_t*)0x7fff001feebb = t581;
    *(uint8_t*)0x7fff001feeba = t582;
    *(uint8_t*)0x7fff001feeb9 = t583;
    *(uint64_t*)0x7fff001feeb8 = v7723;

    // 0x1805139a7: mov qword ptr [rax + 0x80], rdx
    *(uint8_t*)0x7fff001feec7 = t584;
    *(uint8_t*)0x7fff001feec6 = t585;
    *(uint8_t*)0x7fff001feec5 = t586;
    *(uint8_t*)0x7fff001feec4 = t587;
    *(uint8_t*)0x7fff001feec3 = t588;
    *(uint8_t*)0x7fff001feec2 = t589;
    *(uint8_t*)0x7fff001feec1 = t590;
    *(uint64_t*)0x7fff001feec0 = v7992;

    // 0x180513a36: mov qword ptr [rax + 0x88], rdx
    *(uint64_t*)0x7fff001feec8 = v8141;

    // 0x180513a66: mov qword ptr [rax + 0xb8], rsi
    *(uint8_t*)0x7fff001feeff = t591;
    *(uint8_t*)0x7fff001feefe = t592;
    *(uint8_t*)0x7fff001feefd = t593;
    *(uint8_t*)0x7fff001feefc = t594;
    *(uint8_t*)0x7fff001feefb = t595;
    *(uint8_t*)0x7fff001feefa = t596;
    *(uint8_t*)0x7fff001feef9 = t597;
    *(uint64_t*)0x7fff001feef8 = v8190;

    // 0x180513aa1: mov qword ptr [rax + 0xc8], rdx
    *(uint8_t*)0x7fff001fef0f = t598;
    *(uint8_t*)0x7fff001fef0e = t599;
    *(uint8_t*)0x7fff001fef0d = t600;
    *(uint8_t*)0x7fff001fef0c = t601;
    *(uint8_t*)0x7fff001fef0b = t602;
    *(uint8_t*)0x7fff001fef0a = t603;
    *(uint8_t*)0x7fff001fef09 = t604;
    *(uint64_t*)0x7fff001fef08 = v8254;

    // 0x180513b4a: mov qword ptr [r13 + 0xf0], rsi
    *(uint8_t*)0x7fff001fef37 = t605;
    *(uint8_t*)0x7fff001fef36 = t606;
    *(uint8_t*)0x7fff001fef35 = t607;
    *(uint8_t*)0x7fff001fef34 = t608;
    *(uint8_t*)0x7fff001fef33 = t609;
    *(uint8_t*)0x7fff001fef32 = t610;
    *(uint8_t*)0x7fff001fef31 = t611;
    *(uint64_t*)0x7fff001fef30 = v8416;

    // 0x180513c66: mov qword ptr [r12 + 0x120], r8
    *(uint8_t*)0x7fff001fef67 = t612;
    *(uint8_t*)0x7fff001fef66 = t613;
    *(uint8_t*)0x7fff001fef65 = t614;
    *(uint8_t*)0x7fff001fef64 = t615;
    *(uint8_t*)0x7fff001fef63 = t616;
    *(uint8_t*)0x7fff001fef62 = t617;
    *(uint8_t*)0x7fff001fef61 = t618;
    *(uint64_t*)0x7fff001fef60 = v8728;

    // 0x180513c6e: mov qword ptr [r12 + 0x138], rsi
    *(uint8_t*)0x7fff001fef7f = t619;
    *(uint8_t*)0x7fff001fef7e = t620;
    *(uint8_t*)0x7fff001fef7d = t621;
    *(uint8_t*)0x7fff001fef7c = t622;
    *(uint8_t*)0x7fff001fef7b = t623;
    *(uint8_t*)0x7fff001fef7a = t624;
    *(uint8_t*)0x7fff001fef79 = t625;
    *(uint64_t*)0x7fff001fef78 = v8495;

    // 0x180513ccf: mov qword ptr [r12 + 0x170], rdx
    *(uint64_t*)0x7fff001fefb0 = v8860;

    // 0x180513db0: or esi, edi
    *(bytes<0>*)<sym> = t626;

    // 0x180513ddc: mov qword ptr [r12 + 0x180], rcx
    *(uint64_t*)0x7fff001fefc0 = v9145;

    // 0x180513de4: mov qword ptr [r12 + 0x188], r8
    *(uint64_t*)0x7fff001fefc8 = v9153;

    // 0x180513e64: mov qword ptr [r12 + 0x190], rdx
    *(uint64_t*)0x7fff001fefd0 = v9290;

    // 0x180513f58: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t627;
    *(uint8_t*)0x7fff001fefde = t628;
    *(uint8_t*)0x7fff001fefdd = t629;
    *(uint8_t*)0x7fff001fefdc = t630;
    *(uint8_t*)0x7fff001fefdb = t631;
    *(uint8_t*)0x7fff001fefda = t632;
    *(uint8_t*)0x7fff001fefd9 = t633;
    *(uint64_t*)0x7fff001fefd8 = v9544;

    // 0x180513fb7: mov qword ptr [r12 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = t634;
    *(uint8_t*)0x7fff001fefe6 = t635;
    *(uint8_t*)0x7fff001fefe5 = t636;
    *(uint8_t*)0x7fff001fefe4 = t637;
    *(uint8_t*)0x7fff001fefe3 = t638;
    *(uint8_t*)0x7fff001fefe2 = t639;
    *(uint8_t*)0x7fff001fefe1 = t640;
    *(uint64_t*)0x7fff001fefe0 = v9637;

    // 0x180513fd3: mov qword ptr [r12 + 0x1a8], rax
    *(uint8_t*)0x7fff001fefef = t641;
    *(uint8_t*)0x7fff001fefee = t642;
    *(uint8_t*)0x7fff001fefed = t643;
    *(uint8_t*)0x7fff001fefec = t644;
    *(uint8_t*)0x7fff001fefeb = t645;
    *(uint8_t*)0x7fff001fefea = t646;
    *(uint8_t*)0x7fff001fefe9 = t647;
    *(uint64_t*)0x7fff001fefe8 = v9670;

    // 0x180513fe2: mov qword ptr [r12 + 0x1b0], r10
    *(uint8_t*)0x7fff001feff7 = t648;
    *(uint8_t*)0x7fff001feff6 = t649;
    *(uint8_t*)0x7fff001feff5 = t650;
    *(uint8_t*)0x7fff001feff4 = t651;
    *(uint8_t*)0x7fff001feff3 = t652;
    *(uint8_t*)0x7fff001feff2 = t653;
    *(uint8_t*)0x7fff001feff1 = t654;
    *(uint64_t*)0x7fff001feff0 = v9689;

    // 0x180019c40: push r15
    *(uint8_t*)0x7fff001feff7 = t655;
    *(uint8_t*)0x7fff001feff6 = t656;
    *(uint8_t*)0x7fff001feff5 = t657;
    *(uint8_t*)0x7fff001feff4 = t658;
    *(uint8_t*)0x7fff001feff3 = t659;
    *(uint8_t*)0x7fff001feff2 = t660;
    *(uint8_t*)0x7fff001feff1 = t661;
    *(uint64_t*)0x7fff001feff0 = v9952;

    // 0x180019c42: push r14
    *(uint8_t*)0x7fff001fefef = t662;
    *(uint8_t*)0x7fff001fefee = t663;
    *(uint8_t*)0x7fff001fefed = t664;
    *(uint8_t*)0x7fff001fefec = t665;
    *(uint8_t*)0x7fff001fefeb = t666;
    *(uint8_t*)0x7fff001fefea = t667;
    *(uint8_t*)0x7fff001fefe9 = t668;
    *(uint64_t*)0x7fff001fefe8 = v9956;

    // 0x180019c44: push r13
    *(uint8_t*)0x7fff001fefe7 = t669;
    *(uint8_t*)0x7fff001fefe6 = t670;
    *(uint8_t*)0x7fff001fefe5 = t671;
    *(uint8_t*)0x7fff001fefe4 = t672;
    *(uint8_t*)0x7fff001fefe3 = t673;
    *(uint8_t*)0x7fff001fefe2 = t674;
    *(uint8_t*)0x7fff001fefe1 = t675;
    *(uint64_t*)0x7fff001fefe0 = v9976;

    // 0x180019c46: push r12
    *(uint64_t*)0x7fff001fefd8 = v9966;

    // 0x180019c48: push rsi
    *(uint8_t*)0x7fff001fefd7 = t676;
    *(uint8_t*)0x7fff001fefd6 = t677;
    *(uint8_t*)0x7fff001fefd5 = t678;
    *(uint8_t*)0x7fff001fefd4 = t679;
    *(uint8_t*)0x7fff001fefd3 = t680;
    *(uint8_t*)0x7fff001fefd2 = t681;
    *(uint8_t*)0x7fff001fefd1 = t682;
    *(uint64_t*)0x7fff001fefd0 = v9972;

    // 0x180019c49: push rdi
    *(uint8_t*)0x7fff001fefcf = t683;
    *(uint8_t*)0x7fff001fefce = t684;
    *(uint8_t*)0x7fff001fefcd = t685;
    *(uint8_t*)0x7fff001fefcc = t686;
    *(uint8_t*)0x7fff001fefcb = t687;
    *(uint8_t*)0x7fff001fefca = t688;
    *(uint8_t*)0x7fff001fefc9 = t689;
    *(uint64_t*)0x7fff001fefc8 = v9930;

    // 0x180019c4a: push rbp
    *(uint8_t*)0x7fff001fefc7 = t690;
    *(uint8_t*)0x7fff001fefc6 = t691;
    *(uint8_t*)0x7fff001fefc5 = t692;
    *(uint8_t*)0x7fff001fefc4 = t693;
    *(uint8_t*)0x7fff001fefc3 = t694;
    *(uint8_t*)0x7fff001fefc2 = t695;
    *(uint8_t*)0x7fff001fefc1 = t696;
    *(uint64_t*)0x7fff001fefc0 = v9986;

    // 0x180019c4b: push rbx
    *(uint8_t*)0x7fff001fefbf = t697;
    *(uint8_t*)0x7fff001fefbe = t698;
    *(uint8_t*)0x7fff001fefbd = t699;
    *(uint8_t*)0x7fff001fefbc = t700;
    *(uint8_t*)0x7fff001fefbb = t701;
    *(uint8_t*)0x7fff001fefba = t702;
    *(uint8_t*)0x7fff001fefb9 = t703;
    *(uint64_t*)0x7fff001fefb8 = v9964;

    // 0x180019c83: test r14, r14
    *(bytes<0>*)<sym> = v10118;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t704;
    *(uint8_t*)0x7fff001fee4e = t705;
    *(uint8_t*)0x7fff001fee4d = t706;
    *(uint8_t*)0x7fff001fee4c = t707;
    *(uint8_t*)0x7fff001fee4b = t708;
    *(uint8_t*)0x7fff001fee4a = t709;
    *(uint8_t*)0x7fff001fee49 = t710;
    *(uint64_t*)0x7fff001fee48 = v10176;

    // 0x18039013b: push rax
    *(uint64_t*)0x7fff001fee30 = v9984;

    // 0x18039013e: mov qword ptr [rsp + 0x20], rax
    *(uint64_t*)0x7fff001fee50 = v10245;

    // 0x18039014e: mov qword ptr [rsp + 0x40], r8
    *(uint8_t*)0x7fff001fee7f = t711;
    *(uint8_t*)0x7fff001fee7e = t712;
    *(uint8_t*)0x7fff001fee7d = t713;
    *(uint8_t*)0x7fff001fee7c = t714;
    *(uint8_t*)0x7fff001fee7b = t715;
    *(uint8_t*)0x7fff001fee7a = t716;
    *(uint8_t*)0x7fff001fee79 = t717;
    *(uint64_t*)0x7fff001fee78 = v10146;

    // 0x180390247: push rax
    *(uint64_t*)0x7fff001fee28 = v10259;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t718;
    *(uint8_t*)0x7fff001fee26 = t719;
    *(uint8_t*)0x7fff001fee25 = t720;
    *(uint8_t*)0x7fff001fee24 = t721;
    *(uint8_t*)0x7fff001fee23 = t722;
    *(uint8_t*)0x7fff001fee22 = t723;
    *(uint8_t*)0x7fff001fee21 = t724;
    *(uint64_t*)0x7fff001fee20 = v10170;

    // 0x180390259: mov qword ptr [rsp + 0x70], rbx
    *(uint64_t*)0x7fff001fee90 = v10370;

    // 0x180390169: mov qword ptr [rsp + 0x80], rcx
    *(uint8_t*)0x7fff001feebf = t725;
    *(uint8_t*)0x7fff001feebe = t726;
    *(uint8_t*)0x7fff001feebd = t727;
    *(uint8_t*)0x7fff001feebc = t728;
    *(uint8_t*)0x7fff001feebb = t729;
    *(uint8_t*)0x7fff001feeba = t730;
    *(uint8_t*)0x7fff001feeb9 = t731;
    *(uint64_t*)0x7fff001feeb8 = v10139;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint64_t*)0x7fff001feec0 = v10120;

    // 0x180390179: mov qword ptr [rsp + 0x90], r11
    *(uint64_t*)0x7fff001feec8 = v9948;

    // 0x18039018a: mov qword ptr [rsp + 0xa8], r15
    *(uint8_t*)0x7fff001feee7 = t732;
    *(uint8_t*)0x7fff001feee6 = t733;
    *(uint8_t*)0x7fff001feee5 = t734;
    *(uint8_t*)0x7fff001feee4 = t735;
    *(uint8_t*)0x7fff001feee3 = t736;
    *(uint8_t*)0x7fff001feee2 = t737;
    *(uint8_t*)0x7fff001feee1 = t738;
    *(uint64_t*)0x7fff001feee0 = v10191;

    // 0x18039019b: mov qword ptr [rsp + 0xc0], r14
    *(uint8_t*)0x7fff001feeff = t739;
    *(uint8_t*)0x7fff001feefe = t740;
    *(uint8_t*)0x7fff001feefd = t741;
    *(uint8_t*)0x7fff001feefc = t742;
    *(uint8_t*)0x7fff001feefb = t743;
    *(uint8_t*)0x7fff001feefa = t744;
    *(uint8_t*)0x7fff001feef9 = t745;
    *(uint64_t*)0x7fff001feef8 = v10188;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v10386;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint64_t*)0x7fff001fef00 = v10534;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t746;
    *(uint8_t*)0x7fff001fef0e = t747;
    *(uint8_t*)0x7fff001fef0d = t748;
    *(uint8_t*)0x7fff001fef0c = t749;
    *(uint8_t*)0x7fff001fef0b = t750;
    *(uint8_t*)0x7fff001fef0a = t751;
    *(uint8_t*)0x7fff001fef09 = t752;
    *(uint64_t*)0x7fff001fef08 = v9958;

    // 0x1803901ce: mov qword ptr [rsp + 0xf8], rbx
    *(uint8_t*)0x7fff001fef37 = t753;
    *(uint8_t*)0x7fff001fef36 = t754;
    *(uint8_t*)0x7fff001fef35 = t755;
    *(uint8_t*)0x7fff001fef34 = t756;
    *(uint8_t*)0x7fff001fef33 = t757;
    *(uint8_t*)0x7fff001fef32 = t758;
    *(uint8_t*)0x7fff001fef31 = t759;
    *(uint64_t*)0x7fff001fef30 = v10383;

    // 0x1803901d6: mov qword ptr [rsp + 0x100], r12
    *(uint64_t*)0x7fff001fef38 = v10182;

    // 0x1803901ef: mov qword ptr [rsp + 0x128], rsi
    *(uint8_t*)0x7fff001fef67 = t760;
    *(uint8_t*)0x7fff001fef66 = t761;
    *(uint8_t*)0x7fff001fef65 = t762;
    *(uint8_t*)0x7fff001fef64 = t763;
    *(uint8_t*)0x7fff001fef63 = t764;
    *(uint8_t*)0x7fff001fef62 = t765;
    *(uint8_t*)0x7fff001fef61 = t766;
    *(uint64_t*)0x7fff001fef60 = v10179;

    // 0x180390200: mov qword ptr [rsp + 0x140], r13
    *(uint8_t*)0x7fff001fef7f = t767;
    *(uint8_t*)0x7fff001fef7e = t768;
    *(uint8_t*)0x7fff001fef7d = t769;
    *(uint8_t*)0x7fff001fef7c = t770;
    *(uint8_t*)0x7fff001fef7b = t771;
    *(uint8_t*)0x7fff001fef7a = t772;
    *(uint8_t*)0x7fff001fef79 = t773;
    *(uint64_t*)0x7fff001fef78 = v10185;

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint64_t*)0x7fff001fefb0 = v10547;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t774;
    *(uint8_t*)0x7fff001fefbe = t775;
    *(uint8_t*)0x7fff001fefbd = t776;
    *(uint8_t*)0x7fff001fefbc = t777;
    *(uint8_t*)0x7fff001fefbb = t778;
    *(uint8_t*)0x7fff001fefba = t779;
    *(uint8_t*)0x7fff001fefb9 = t780;
    *(uint64_t*)0x7fff001fefb8 = v10173;

    // 0x180390239: mov qword ptr [rsp + 0x198], r10
    *(uint64_t*)0x7fff001fefd0 = v9990;

    // 0x1803c0865: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v10813;

    // 0x18152f3e9: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v10846;

    // 0x18152f3fa: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v10867;

    // 0x1805ba1ec: push rbp
    *(uint8_t*)0x7fff001fee37 = t774;
    *(uint8_t*)0x7fff001fee36 = t775;
    *(uint8_t*)0x7fff001fee35 = t776;
    *(uint8_t*)0x7fff001fee34 = t777;
    *(uint8_t*)0x7fff001fee33 = t778;
    *(uint8_t*)0x7fff001fee32 = t779;
    *(uint8_t*)0x7fff001fee31 = t780;
    *(uint64_t*)0x7fff001fee30 = v10173;

    // 0x1805ba220: mov qword ptr [rbp - 0x20], r11
    *(uint64_t*)0x7fff001fee10 = v10943;

    // 0x1805ba22e: cmp r13, rax
    *(bytes<0>*)<sym> = 0x66670eed4ba3d279;

    // 0x1805ba240: cmp r13, rax
    *(bytes<0>*)<sym> = 0x66670eed4ba3d27a;

    // 0x1805ba26d: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v10985;

    // 0x1805ba284: mov qword ptr [rbp - 0x88], r9
    *(uint8_t*)0x7fff001fedaf = t781;
    *(uint8_t*)0x7fff001fedae = t782;
    *(uint8_t*)0x7fff001fedad = t783;
    *(uint8_t*)0x7fff001fedac = t784;
    *(uint8_t*)0x7fff001fedab = t785;
    *(uint8_t*)0x7fff001fedaa = t786;
    *(uint8_t*)0x7fff001feda9 = t787;
    *(uint64_t*)0x7fff001feda8 = v10930;

    // 0x1805ba2ab: mov qword ptr [rbp - 0x148], rax
    *(uint64_t*)0x7fff001fece8 = v11086;

    // 0x1805ba2bf: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v11109;

    // 0x1805ba2d0: mov qword ptr [rbp - 0xa8], r9
    *(uint64_t*)0x7fff001fed88 = v11129;

    // 0x1805ba2df: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = t788;
    *(uint8_t*)0x7fff001fed96 = t789;
    *(uint8_t*)0x7fff001fed95 = t790;
    *(uint8_t*)0x7fff001fed94 = t791;
    *(uint8_t*)0x7fff001fed93 = t792;
    *(uint8_t*)0x7fff001fed92 = t793;
    *(uint8_t*)0x7fff001fed91 = t794;
    *(uint64_t*)0x7fff001fed90 = v11150;

    // 0x1805ba2f4: cmp r13, rax
    *(bytes<0>*)<sym> = 0x411e09b393db29a7;

    // 0x1805ba307: cmp r13, r9
    *(bytes<0>*)<sym> = 0x411e09b393db29a8;

    // 0x1805ba30d: mov qword ptr [rbp - 0x98], r12
    *(uint64_t*)0x7fff001fed98 = v10809;

    // 0x1805ba326: mov qword ptr [rbp - 0xb8], r9
    *(uint64_t*)0x7fff001fed78 = v11223;

    // 0x1805ba331: mov qword ptr [rbp - 0x128], r9
    *(uint8_t*)0x7fff001fed0f = t795;
    *(uint8_t*)0x7fff001fed0e = t796;
    *(uint8_t*)0x7fff001fed0d = t797;
    *(uint8_t*)0x7fff001fed0c = t798;
    *(uint8_t*)0x7fff001fed0b = t799;
    *(uint8_t*)0x7fff001fed0a = t800;
    *(uint8_t*)0x7fff001fed09 = t801;
    *(uint64_t*)0x7fff001fed08 = v11236;

    // 0x1805ba33c: mov qword ptr [rbp - 0x28], r14
    *(uint64_t*)0x7fff001fee08 = v11249;

    // 0x1805ba344: mov qword ptr [rbp - 0x68], r9
    *(uint8_t*)0x7fff001fedcf = t802;
    *(uint8_t*)0x7fff001fedce = t803;
    *(uint8_t*)0x7fff001fedcd = t804;
    *(uint8_t*)0x7fff001fedcc = t805;
    *(uint8_t*)0x7fff001fedcb = t806;
    *(uint8_t*)0x7fff001fedca = t807;
    *(uint8_t*)0x7fff001fedc9 = t808;
    *(uint64_t*)0x7fff001fedc8 = v11262;

    // 0x1805ba34f: mov qword ptr [rbp - 0x130], r9
    *(uint64_t*)0x7fff001fed00 = v11275;

    // 0x1805ba35d: mov qword ptr [rbp - 0x140], r9
    *(uint8_t*)0x7fff001fecf7 = t809;
    *(uint8_t*)0x7fff001fecf6 = t810;
    *(uint8_t*)0x7fff001fecf5 = t811;
    *(uint8_t*)0x7fff001fecf4 = t812;
    *(uint8_t*)0x7fff001fecf3 = t813;
    *(uint8_t*)0x7fff001fecf2 = t814;
    *(uint8_t*)0x7fff001fecf1 = t815;
    *(uint64_t*)0x7fff001fecf0 = v11288;

    // 0x1805ba36b: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t816;
    *(uint8_t*)0x7fff001feda6 = t817;
    *(uint8_t*)0x7fff001feda5 = t818;
    *(uint8_t*)0x7fff001feda4 = t819;
    *(uint8_t*)0x7fff001feda3 = t820;
    *(uint8_t*)0x7fff001feda2 = t821;
    *(uint8_t*)0x7fff001feda1 = t822;
    *(uint64_t*)0x7fff001feda0 = v11301;

    // 0x1805ba379: mov qword ptr [rbp - 0x138], r9
    *(uint8_t*)0x7fff001fecff = t823;
    *(uint8_t*)0x7fff001fecfe = t824;
    *(uint8_t*)0x7fff001fecfd = t825;
    *(uint8_t*)0x7fff001fecfc = t826;
    *(uint8_t*)0x7fff001fecfb = t827;
    *(uint8_t*)0x7fff001fecfa = t828;
    *(uint8_t*)0x7fff001fecf9 = t829;
    *(uint64_t*)0x7fff001fecf8 = v11314;

    // 0x1805ba38e: mov qword ptr [rbp - 0xb0], r9
    *(uint8_t*)0x7fff001fed87 = t830;
    *(uint8_t*)0x7fff001fed86 = t831;
    *(uint8_t*)0x7fff001fed85 = t832;
    *(uint8_t*)0x7fff001fed84 = t833;
    *(uint8_t*)0x7fff001fed83 = t834;
    *(uint8_t*)0x7fff001fed82 = t835;
    *(uint8_t*)0x7fff001fed81 = t836;
    *(uint64_t*)0x7fff001fed80 = v11329;

    // 0x1805ba395: mov dword ptr [rdi + r11], eax
    *(uint32_t*)0x7fff001fecd0 = 0x0;

    // 0x1805ba3ca: cmp r13, r8
    *(bytes<0>*)<sym> = 0xfc572057a00f08b7;

    // 0x1805ba3de: cmp r13, r8
    *(bytes<0>*)<sym> = 0xfc572057a00f08b8;

    // 0x1805ba420: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v11488;

    // 0x1805ba496: movups xmmword ptr [r8 + rdi], xmm0
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint128_t*)0x7fff001fecd0 = 0x0;

    // 0x1805ba4df: mov qword ptr [rbp - 0x60], rdx
    *(uint64_t*)0x7fff001fedd0 = v11695;

    // 0x1805ba4ed: mov qword ptr [r8 + rdi], rdx
    *(uint64_t*)0x7fff001fecd0 = v11695;

    // 0x1805ba515: mov qword ptr [rbp - 0x80], r10
    *(uint64_t*)0x7fff001fedb0 = v10928;

    // 0x1805ba543: mov qword ptr [rcx + rdi], rsi
    *(uint8_t*)0x7fff001fecd7 = 0x9f;
    *(uint8_t*)0x7fff001fecd6 = 0x6f;
    *(uint8_t*)0x7fff001fecd5 = 0x79;
    *(uint8_t*)0x7fff001fecd4 = 0xd3;
    *(uint8_t*)0x7fff001fecd3 = 0x6c;
    *(uint8_t*)0x7fff001fecd2 = 0xc7;
    *(uint8_t*)0x7fff001fecd1 = 0x4;
    *(uint64_t*)0x7fff001fecd0 = v11804;

    // 0x1805ba5c3: mov qword ptr [rbp - 0x38], r11
    *(uint64_t*)0x7fff001fedf8 = v11421;

    // 0x1805ba600: mov qword ptr [rbp - 0x120], rdx
    *(uint64_t*)0x7fff001fed10 = v12006;

    // 0x1805ba6e3: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v12279;

    // 0x1805ba737: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x561cb0187a925610;

    // 0x1805ba76c: mov qword ptr [rcx + rdi], r8
    *(uint8_t*)0x7fff001ff027 = t837;
    *(uint8_t*)0x7fff001ff026 = t838;
    *(uint8_t*)0x7fff001ff025 = t839;
    *(uint8_t*)0x7fff001ff024 = t840;
    *(uint8_t*)0x7fff001ff023 = t841;
    *(uint8_t*)0x7fff001ff022 = t842;
    *(uint8_t*)0x7fff001ff021 = t843;
    *(uint64_t*)0x7fff001ff020 = v12033;

    // 0x1805ba772: mov qword ptr [rbp - 0x110], rdx
    *(uint64_t*)0x7fff001fed20 = v12453;

    // 0x1805ba815: mov qword ptr [rbp - 0x108], rdx
    *(uint64_t*)0x7fff001fed28 = v12641;

    // 0x1805ba836: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v12043;

    // 0x1805ba868: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x38b1c7bd1a48fe45;

    // 0x1805ba899: mov qword ptr [rbp - 0x118], r11
    *(uint64_t*)0x7fff001fed18 = v12804;

    // 0x1805ba988: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v13088;

    // 0x1805ba9d7: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x17861009639ad39c;

    // 0x1805baa0d: mov qword ptr [rbp - 0x70], rdi
    *(uint64_t*)0x7fff001fedc0 = v13244;

    // 0x1805baa1b: mov qword ptr [rbp - 0x78], r8
    *(uint64_t*)0x7fff001fedb8 = v13275;

    // 0x1805baaea: mov qword ptr [rbp - 0x48], r13
    *(uint64_t*)0x7fff001fede8 = v10932;

    // 0x1805bab1b: mov qword ptr [rbp - 0x50], rdi
    *(uint64_t*)0x7fff001fede0 = v13575;

    // 0x1805bab68: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xffe5edea973ed8c5;

    // 0x1805babcc: mov qword ptr [rbp - 0x100], rdx
    *(uint64_t*)0x7fff001fed30 = v13767;

    // 0x1805babf2: mov qword ptr [rbp - 0x38], rdi
    *(uint64_t*)0x7fff001fedf8 = v13800;

    // 0x1805bac00: mov qword ptr [rbp - 0xe8], rcx
    *(uint64_t*)0x7fff001fed48 = v13844;

    // 0x1805bac3e: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v13935;

    // 0x1805bac5c: mov qword ptr [rbp - 0x40], rsi
    *(uint64_t*)0x7fff001fedf0 = v13970;

    // 0x1805bac67: mov qword ptr [rbp - 0xc8], r11
    *(uint64_t*)0x7fff001fed68 = v13991;

    // 0x1805bac99: mov qword ptr [rbp - 0xf0], rsi
    *(uint64_t*)0x7fff001fed40 = v14045;

    // 0x1805bacd6: mov qword ptr [rbp - 0xd8], r9
    *(uint64_t*)0x7fff001fed58 = v13956;

    // 0x1805bacef: mov qword ptr [rbp - 0xd0], r10
    *(uint8_t*)0x7fff001fed67 = t844;
    *(uint8_t*)0x7fff001fed66 = t845;
    *(uint8_t*)0x7fff001fed65 = t846;
    *(uint8_t*)0x7fff001fed64 = t847;
    *(uint8_t*)0x7fff001fed63 = t848;
    *(uint8_t*)0x7fff001fed62 = t849;
    *(uint8_t*)0x7fff001fed61 = t850;
    *(uint64_t*)0x7fff001fed60 = v14137;

    // 0x1805bad0e: mov qword ptr [rbp - 0xe0], rbx
    *(uint64_t*)0x7fff001fed50 = v14176;

    // 0x1805bad19: mov qword ptr [rbp - 0x18], r8
    *(uint64_t*)0x7fff001fee18 = v14191;

    // 0x1805bad3f: mov qword ptr [rbp - 0xf8], rdx
    *(uint64_t*)0x7fff001fed38 = v14224;

    // 0x1805bad5a: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v14257;

    // 0x1805bad6f: mov qword ptr [rbp - 0x68], rsi
    *(uint8_t*)0x7fff001fedcf = t851;
    *(uint8_t*)0x7fff001fedce = t852;
    *(uint8_t*)0x7fff001fedcd = t853;
    *(uint8_t*)0x7fff001fedcc = t854;
    *(uint8_t*)0x7fff001fedcb = t855;
    *(uint8_t*)0x7fff001fedca = t856;
    *(uint8_t*)0x7fff001fedc9 = t857;
    *(uint64_t*)0x7fff001fedc8 = v14285;

    // 0x1805bad88: mov qword ptr [rbp - 0x60], rsi
    *(uint64_t*)0x7fff001fedd0 = v14328;

    // 0x1805bae37: mov qword ptr [r8], rcx
    *(uint64_t*)0x7fff001fee40 = v14547;

    // 0x1805bae3a: mov qword ptr [r8 + 8], rax
    *(uint8_t*)0x7fff001fee4f = t858;
    *(uint8_t*)0x7fff001fee4e = t859;
    *(uint8_t*)0x7fff001fee4d = t860;
    *(uint8_t*)0x7fff001fee4c = t861;
    *(uint8_t*)0x7fff001fee4b = t862;
    *(uint8_t*)0x7fff001fee4a = t863;
    *(uint8_t*)0x7fff001fee49 = t864;
    *(uint64_t*)0x7fff001fee48 = v14539;

    // 0x1805bae4e: mov qword ptr [rbp - 0x30], rsi
    *(uint64_t*)0x7fff001fee00 = v14593;

    // 0x1805bae72: mov qword ptr [rbp - 0xc0], r15
    *(uint64_t*)0x7fff001fed70 = v14363;

    // 0x1805bae80: mov qword ptr [r8 + 0x38], rax
    *(uint8_t*)0x7fff001fee7f = t865;
    *(uint8_t*)0x7fff001fee7e = t866;
    *(uint8_t*)0x7fff001fee7d = t867;
    *(uint8_t*)0x7fff001fee7c = t868;
    *(uint8_t*)0x7fff001fee7b = t869;
    *(uint8_t*)0x7fff001fee7a = t870;
    *(uint8_t*)0x7fff001fee79 = t871;
    *(uint64_t*)0x7fff001fee78 = v14672;

    // 0x1805baed5: mov qword ptr [r15 + 0x78], rax
    *(uint64_t*)0x7fff001feeb8 = v14817;

    // 0x1805bafa4: mov qword ptr [r15 + 0x80], rax
    *(uint64_t*)0x7fff001feec0 = v15059;

    // 0x1805bafc3: mov qword ptr [r15 + 0xc8], rax
    *(uint8_t*)0x7fff001fef0f = t872;
    *(uint8_t*)0x7fff001fef0e = t873;
    *(uint8_t*)0x7fff001fef0d = t874;
    *(uint8_t*)0x7fff001fef0c = t875;
    *(uint8_t*)0x7fff001fef0b = t876;
    *(uint8_t*)0x7fff001fef0a = t877;
    *(uint8_t*)0x7fff001fef09 = t878;
    *(uint64_t*)0x7fff001fef08 = v15096;

    // 0x1805bb07d: mov qword ptr [r15 + 0xf0], r11
    *(uint8_t*)0x7fff001fef37 = t879;
    *(uint8_t*)0x7fff001fef36 = t880;
    *(uint8_t*)0x7fff001fef35 = t881;
    *(uint8_t*)0x7fff001fef34 = t882;
    *(uint8_t*)0x7fff001fef33 = t883;
    *(uint8_t*)0x7fff001fef32 = t884;
    *(uint8_t*)0x7fff001fef31 = t885;
    *(uint64_t*)0x7fff001fef30 = v15312;

    // 0x1805bb0a2: mov qword ptr [r15 + 0x120], r10
    *(uint8_t*)0x7fff001fef67 = t886;
    *(uint8_t*)0x7fff001fef66 = t887;
    *(uint8_t*)0x7fff001fef65 = t888;
    *(uint8_t*)0x7fff001fef64 = t889;
    *(uint8_t*)0x7fff001fef63 = t890;
    *(uint8_t*)0x7fff001fef62 = t891;
    *(uint8_t*)0x7fff001fef61 = t892;
    *(uint64_t*)0x7fff001fef60 = v15356;

    // 0x1805bb0df: mov qword ptr [r15 + 0x170], rcx
    *(uint64_t*)0x7fff001fefb0 = v15435;

    // 0x1805bb139: mov qword ptr [r15 + 0x178], r11
    *(uint64_t*)0x7fff001fefb8 = v15540;

    // 0x1805bb168: mov qword ptr [r15 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v15597;

    // 0x180019c40: push r15
    *(uint8_t*)0x7fff001feff7 = t893;
    *(uint8_t*)0x7fff001feff6 = t894;
    *(uint8_t*)0x7fff001feff5 = t895;
    *(uint8_t*)0x7fff001feff4 = t896;
    *(uint8_t*)0x7fff001feff3 = t897;
    *(uint8_t*)0x7fff001feff2 = t898;
    *(uint8_t*)0x7fff001feff1 = t899;
    *(uint64_t*)0x7fff001feff0 = v15736;

    // 0x180019c42: push r14
    *(uint8_t*)0x7fff001fefef = t900;
    *(uint8_t*)0x7fff001fefee = t901;
    *(uint8_t*)0x7fff001fefed = t902;
    *(uint8_t*)0x7fff001fefec = t903;
    *(uint8_t*)0x7fff001fefeb = t904;
    *(uint8_t*)0x7fff001fefea = t905;
    *(uint8_t*)0x7fff001fefe9 = t906;
    *(uint64_t*)0x7fff001fefe8 = v15740;

    // 0x180019c44: push r13
    *(uint8_t*)0x7fff001fefe7 = t907;
    *(uint8_t*)0x7fff001fefe6 = t908;
    *(uint8_t*)0x7fff001fefe5 = t909;
    *(uint8_t*)0x7fff001fefe4 = t910;
    *(uint8_t*)0x7fff001fefe3 = t911;
    *(uint8_t*)0x7fff001fefe2 = t912;
    *(uint8_t*)0x7fff001fefe1 = t913;
    *(uint64_t*)0x7fff001fefe0 = v15760;

    // 0x180019c46: push r12
    *(uint64_t*)0x7fff001fefd8 = v15750;

    // 0x180019c48: push rsi
    *(uint8_t*)0x7fff001fefd7 = t914;
    *(uint8_t*)0x7fff001fefd6 = t915;
    *(uint8_t*)0x7fff001fefd5 = t916;
    *(uint8_t*)0x7fff001fefd4 = t917;
    *(uint8_t*)0x7fff001fefd3 = t918;
    *(uint8_t*)0x7fff001fefd2 = t919;
    *(uint8_t*)0x7fff001fefd1 = t920;
    *(uint64_t*)0x7fff001fefd0 = v15756;

    // 0x180019c49: push rdi
    *(uint8_t*)0x7fff001fefcf = t921;
    *(uint8_t*)0x7fff001fefce = t922;
    *(uint8_t*)0x7fff001fefcd = t923;
    *(uint8_t*)0x7fff001fefcc = t924;
    *(uint8_t*)0x7fff001fefcb = t925;
    *(uint8_t*)0x7fff001fefca = t926;
    *(uint8_t*)0x7fff001fefc9 = t927;
    *(uint64_t*)0x7fff001fefc8 = v15714;

    // 0x180019c4a: push rbp
    *(uint64_t*)0x7fff001fefc0 = v15770;

    // 0x180019c4b: push rbx
    *(uint8_t*)0x7fff001fefbf = t928;
    *(uint8_t*)0x7fff001fefbe = t929;
    *(uint8_t*)0x7fff001fefbd = t930;
    *(uint8_t*)0x7fff001fefbc = t931;
    *(uint8_t*)0x7fff001fefbb = t932;
    *(uint8_t*)0x7fff001fefba = t933;
    *(uint8_t*)0x7fff001fefb9 = t934;
    *(uint64_t*)0x7fff001fefb8 = v15748;

    // 0x180019c83: test r14, r14
    *(bytes<0>*)<sym> = v15902;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t935;
    *(uint8_t*)0x7fff001fee4e = t936;
    *(uint8_t*)0x7fff001fee4d = t937;
    *(uint8_t*)0x7fff001fee4c = t938;
    *(uint8_t*)0x7fff001fee4b = t939;
    *(uint8_t*)0x7fff001fee4a = t940;
    *(uint8_t*)0x7fff001fee49 = t941;
    *(uint64_t*)0x7fff001fee48 = v15960;

    // 0x18039013b: push rax
    *(uint64_t*)0x7fff001fee30 = v15768;

    // 0x18039013e: mov qword ptr [rsp + 0x20], rax
    *(uint64_t*)0x7fff001fee50 = v16029;

    // 0x18039014e: mov qword ptr [rsp + 0x40], r8
    *(uint8_t*)0x7fff001fee7f = t942;
    *(uint8_t*)0x7fff001fee7e = t943;
    *(uint8_t*)0x7fff001fee7d = t944;
    *(uint8_t*)0x7fff001fee7c = t945;
    *(uint8_t*)0x7fff001fee7b = t946;
    *(uint8_t*)0x7fff001fee7a = t947;
    *(uint8_t*)0x7fff001fee79 = t948;
    *(uint64_t*)0x7fff001fee78 = v15930;

    // 0x180390247: push rax
    *(uint64_t*)0x7fff001fee28 = v16043;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t949;
    *(uint8_t*)0x7fff001fee26 = t950;
    *(uint8_t*)0x7fff001fee25 = t951;
    *(uint8_t*)0x7fff001fee24 = t952;
    *(uint8_t*)0x7fff001fee23 = t953;
    *(uint8_t*)0x7fff001fee22 = t954;
    *(uint8_t*)0x7fff001fee21 = t955;
    *(uint64_t*)0x7fff001fee20 = v15954;

    // 0x180390259: mov qword ptr [rsp + 0x70], rbx
    *(uint64_t*)0x7fff001fee90 = v16154;

    // 0x180390169: mov qword ptr [rsp + 0x80], rcx
    *(uint8_t*)0x7fff001feebf = t956;
    *(uint8_t*)0x7fff001feebe = t957;
    *(uint8_t*)0x7fff001feebd = t958;
    *(uint8_t*)0x7fff001feebc = t959;
    *(uint8_t*)0x7fff001feebb = t960;
    *(uint8_t*)0x7fff001feeba = t961;
    *(uint8_t*)0x7fff001feeb9 = t962;
    *(uint64_t*)0x7fff001feeb8 = v15923;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint64_t*)0x7fff001feec0 = v15904;

    // 0x180390179: mov qword ptr [rsp + 0x90], r11
    *(uint64_t*)0x7fff001feec8 = v15732;

    // 0x18039018a: mov qword ptr [rsp + 0xa8], r15
    *(uint8_t*)0x7fff001feee7 = t963;
    *(uint8_t*)0x7fff001feee6 = t964;
    *(uint8_t*)0x7fff001feee5 = t965;
    *(uint8_t*)0x7fff001feee4 = t966;
    *(uint8_t*)0x7fff001feee3 = t967;
    *(uint8_t*)0x7fff001feee2 = t968;
    *(uint8_t*)0x7fff001feee1 = t969;
    *(uint64_t*)0x7fff001feee0 = v15975;

    // 0x18039019b: mov qword ptr [rsp + 0xc0], r14
    *(uint8_t*)0x7fff001feeff = t970;
    *(uint8_t*)0x7fff001feefe = t971;
    *(uint8_t*)0x7fff001feefd = t972;
    *(uint8_t*)0x7fff001feefc = t973;
    *(uint8_t*)0x7fff001feefb = t974;
    *(uint8_t*)0x7fff001feefa = t975;
    *(uint8_t*)0x7fff001feef9 = t976;
    *(uint64_t*)0x7fff001feef8 = v15972;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v16170;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint64_t*)0x7fff001fef00 = v16318;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t977;
    *(uint8_t*)0x7fff001fef0e = t978;
    *(uint8_t*)0x7fff001fef0d = t979;
    *(uint8_t*)0x7fff001fef0c = t980;
    *(uint8_t*)0x7fff001fef0b = t981;
    *(uint8_t*)0x7fff001fef0a = t982;
    *(uint8_t*)0x7fff001fef09 = t983;
    *(uint64_t*)0x7fff001fef08 = v15742;

    // 0x1803901ce: mov qword ptr [rsp + 0xf8], rbx
    *(uint8_t*)0x7fff001fef37 = t984;
    *(uint8_t*)0x7fff001fef36 = t985;
    *(uint8_t*)0x7fff001fef35 = t986;
    *(uint8_t*)0x7fff001fef34 = t987;
    *(uint8_t*)0x7fff001fef33 = t988;
    *(uint8_t*)0x7fff001fef32 = t989;
    *(uint8_t*)0x7fff001fef31 = t990;
    *(uint64_t*)0x7fff001fef30 = v16167;

    // 0x1803901d6: mov qword ptr [rsp + 0x100], r12
    *(uint64_t*)0x7fff001fef38 = v15966;

    // 0x1803901ef: mov qword ptr [rsp + 0x128], rsi
    *(uint8_t*)0x7fff001fef67 = t991;
    *(uint8_t*)0x7fff001fef66 = t992;
    *(uint8_t*)0x7fff001fef65 = t993;
    *(uint8_t*)0x7fff001fef64 = t994;
    *(uint8_t*)0x7fff001fef63 = t995;
    *(uint8_t*)0x7fff001fef62 = t996;
    *(uint8_t*)0x7fff001fef61 = t997;
    *(uint64_t*)0x7fff001fef60 = v15963;

    // 0x180390200: mov qword ptr [rsp + 0x140], r13
    *(uint8_t*)0x7fff001fef7f = t998;
    *(uint8_t*)0x7fff001fef7e = t999;
    *(uint8_t*)0x7fff001fef7d = t1000;
    *(uint8_t*)0x7fff001fef7c = t1001;
    *(uint8_t*)0x7fff001fef7b = t1002;
    *(uint8_t*)0x7fff001fef7a = t1003;
    *(uint8_t*)0x7fff001fef79 = t1004;
    *(uint64_t*)0x7fff001fef78 = v15969;

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint64_t*)0x7fff001fefb0 = v16331;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint64_t*)0x7fff001fefb8 = v15957;

    // 0x180390239: mov qword ptr [rsp + 0x198], r10
    *(uint64_t*)0x7fff001fefd0 = v15774;

    // 0x1803f200a: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v16597;

    // 0x180036b0b: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v16630;

    // 0x180036b1c: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v16651;

    // 0x180c48372: push rbp
    *(uint64_t*)0x7fff001fee30 = v15957;

    // 0x180c4839c: cmp r9, rax
    *(bytes<0>*)<sym> = 0x310955b15b6c5817;

    // 0x180c483af: cmp r9, rax
    *(bytes<0>*)<sym> = 0x310955b15b6c5818;

    // 0x180c483b8: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v16754;

    // 0x180c483c4: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v16769;

    // 0x180c483d2: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v16784;

    // 0x180c483fc: cmp r9, rax
    *(bytes<0>*)<sym> = 0xac8564b7313161da;

    // 0x180c48402: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v16858;

    // 0x180c48418: cmp r9, rax
    *(bytes<0>*)<sym> = 0xac8564b7313161d9;

    // 0x180c48498: cmp rax, rcx
    *(bytes<0>*)<sym> = 0xd33c5630dccea843;

    // 0x180c484b3: mov qword ptr [rbp - 0xa0], r10
    *(uint64_t*)0x7fff001fed90 = v16942;

    // 0x180c484dc: mov qword ptr [rbp - 0x80], rdx
    *(uint64_t*)0x7fff001fedb0 = v16987;

    // 0x180c484ea: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x1ba4366a3a30c697;

    // 0x180c4852e: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x116a7988db3ebb6a;

    // 0x180c4853e: mov qword ptr [rbp - 0xc0], rax
    *(uint64_t*)0x7fff001fed70 = v17207;

    // 0x180c4854a: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t1005;
    *(uint8_t*)0x7fff001fedee = t1006;
    *(uint8_t*)0x7fff001feded = t1007;
    *(uint8_t*)0x7fff001fedec = t1008;
    *(uint8_t*)0x7fff001fedeb = t1009;
    *(uint8_t*)0x7fff001fedea = t1010;
    *(uint8_t*)0x7fff001fede9 = t1011;
    *(uint64_t*)0x7fff001fede8 = v17220;

    // 0x180c48553: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = t1012;
    *(uint8_t*)0x7fff001fed36 = t1013;
    *(uint8_t*)0x7fff001fed35 = t1014;
    *(uint8_t*)0x7fff001fed34 = t1015;
    *(uint8_t*)0x7fff001fed33 = t1016;
    *(uint8_t*)0x7fff001fed32 = t1017;
    *(uint8_t*)0x7fff001fed31 = t1018;
    *(uint64_t*)0x7fff001fed30 = v17233;

    // 0x180c4855f: mov qword ptr [rbp - 0xb0], rax
    *(uint64_t*)0x7fff001fed80 = v17246;

    // 0x180c4856b: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = t1019;
    *(uint8_t*)0x7fff001fed8e = t1020;
    *(uint8_t*)0x7fff001fed8d = t1021;
    *(uint8_t*)0x7fff001fed8c = t1022;
    *(uint8_t*)0x7fff001fed8b = t1023;
    *(uint8_t*)0x7fff001fed8a = t1024;
    *(uint8_t*)0x7fff001fed89 = t1025;
    *(uint64_t*)0x7fff001fed88 = v17259;

    // 0x180c4857a: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0x94;
    *(uint8_t*)0x7fff001feda6 = 0xd0;
    *(uint8_t*)0x7fff001feda5 = 0x49;
    *(uint8_t*)0x7fff001feda4 = 0xbb;
    *(uint8_t*)0x7fff001feda3 = 0x13;
    *(uint8_t*)0x7fff001feda2 = 0x31;
    *(uint8_t*)0x7fff001feda1 = 0x11;
    *(uint64_t*)0x7fff001feda0 = v17272;

    // 0x180c48589: mov qword ptr [rbp - 0x118], rsi
    *(uint8_t*)0x7fff001fed1f = t1026;
    *(uint8_t*)0x7fff001fed1e = t1027;
    *(uint8_t*)0x7fff001fed1d = t1028;
    *(uint8_t*)0x7fff001fed1c = t1029;
    *(uint8_t*)0x7fff001fed1b = t1030;
    *(uint8_t*)0x7fff001fed1a = t1031;
    *(uint8_t*)0x7fff001fed19 = t1032;
    *(uint64_t*)0x7fff001fed18 = v17285;

    // 0x180c48598: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = t1033;
    *(uint8_t*)0x7fff001fed26 = t1034;
    *(uint8_t*)0x7fff001fed25 = t1035;
    *(uint8_t*)0x7fff001fed24 = t1036;
    *(uint8_t*)0x7fff001fed23 = t1037;
    *(uint8_t*)0x7fff001fed22 = t1038;
    *(uint8_t*)0x7fff001fed21 = t1039;
    *(uint64_t*)0x7fff001fed20 = v17298;

    // 0x180c485a7: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = t1040;
    *(uint8_t*)0x7fff001fed9e = t1041;
    *(uint8_t*)0x7fff001fed9d = t1042;
    *(uint8_t*)0x7fff001fed9c = t1043;
    *(uint8_t*)0x7fff001fed9b = t1044;
    *(uint8_t*)0x7fff001fed9a = t1045;
    *(uint8_t*)0x7fff001fed99 = t1046;
    *(uint64_t*)0x7fff001fed98 = v17311;

    // 0x180c485b6: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t1047;
    *(uint8_t*)0x7fff001fedf6 = t1048;
    *(uint8_t*)0x7fff001fedf5 = t1049;
    *(uint8_t*)0x7fff001fedf4 = t1050;
    *(uint8_t*)0x7fff001fedf3 = t1051;
    *(uint8_t*)0x7fff001fedf2 = t1052;
    *(uint8_t*)0x7fff001fedf1 = t1053;
    *(uint64_t*)0x7fff001fedf0 = v17324;

    // 0x180c485c2: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v17337;

    // 0x180c485ce: mov qword ptr [rbp - 0xb8], r13
    *(uint8_t*)0x7fff001fed7f = t1054;
    *(uint8_t*)0x7fff001fed7e = t1055;
    *(uint8_t*)0x7fff001fed7d = t1056;
    *(uint8_t*)0x7fff001fed7c = t1057;
    *(uint8_t*)0x7fff001fed7b = t1058;
    *(uint8_t*)0x7fff001fed7a = t1059;
    *(uint8_t*)0x7fff001fed79 = t1060;
    *(uint64_t*)0x7fff001fed78 = v17350;

    // 0x180c485dd: mov qword ptr [rbp - 0x108], rdx
    *(uint8_t*)0x7fff001fed2f = t1061;
    *(uint8_t*)0x7fff001fed2e = t1062;
    *(uint8_t*)0x7fff001fed2d = t1063;
    *(uint8_t*)0x7fff001fed2c = t1064;
    *(uint8_t*)0x7fff001fed2b = t1065;
    *(uint8_t*)0x7fff001fed2a = t1066;
    *(uint8_t*)0x7fff001fed29 = t1067;
    *(uint64_t*)0x7fff001fed28 = v17363;

    // 0x180c485ec: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x7f;
    *(uint8_t*)0x7fff001feddc = 0xff;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x1f;
    *(uint8_t*)0x7fff001fedd9 = 0xf0;
    *(uint64_t*)0x7fff001fedd8 = v17376;

    // 0x180c485f8: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v17389;

    // 0x180c48611: mov qword ptr [rax + r8], rsi
    *(uint8_t*)0x7fff001fece7 = t1026;
    *(uint8_t*)0x7fff001fece6 = t1027;
    *(uint8_t*)0x7fff001fece5 = t1028;
    *(uint8_t*)0x7fff001fece4 = t1029;
    *(uint8_t*)0x7fff001fece3 = t1030;
    *(uint8_t*)0x7fff001fece2 = t1031;
    *(uint8_t*)0x7fff001fece1 = t1032;
    *(uint64_t*)0x7fff001fece0 = v17285;

    // 0x180c4861e: mov qword ptr [rbp - 0x88], rsi
    *(uint64_t*)0x7fff001feda8 = v17419;

    // 0x180c4866b: mov qword ptr [rbp - 0x120], rsi
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v17494;

    // 0x180c4867f: mov qword ptr [rbp - 0x130], rsi
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v17517;

    // 0x180c486c6: mov qword ptr [rsi + rax], rcx
    *(uint8_t*)0x7fff001fece7 = t1033;
    *(uint8_t*)0x7fff001fece6 = t1034;
    *(uint8_t*)0x7fff001fece5 = t1035;
    *(uint8_t*)0x7fff001fece4 = t1036;
    *(uint8_t*)0x7fff001fece3 = t1037;
    *(uint8_t*)0x7fff001fece2 = t1038;
    *(uint8_t*)0x7fff001fece1 = t1039;
    *(uint64_t*)0x7fff001fece0 = v17298;

    // 0x180c486fe: mov qword ptr [rsi + rax], rdx
    *(uint8_t*)0x7fff001fece7 = t1061;
    *(uint8_t*)0x7fff001fece6 = t1062;
    *(uint8_t*)0x7fff001fece5 = t1063;
    *(uint8_t*)0x7fff001fece4 = t1064;
    *(uint8_t*)0x7fff001fece3 = t1065;
    *(uint8_t*)0x7fff001fece2 = t1066;
    *(uint8_t*)0x7fff001fece1 = t1067;
    *(uint64_t*)0x7fff001fece0 = v17363;

    // 0x180c4873a: mov qword ptr [rsi + rax], rcx
    *(uint64_t*)0x7fff001fece0 = v17717;

    // 0x180c48772: mov qword ptr [rcx + rax], r13
    *(uint8_t*)0x7fff001fece7 = t1054;
    *(uint8_t*)0x7fff001fece6 = t1055;
    *(uint8_t*)0x7fff001fece5 = t1056;
    *(uint8_t*)0x7fff001fece4 = t1057;
    *(uint8_t*)0x7fff001fece3 = t1058;
    *(uint8_t*)0x7fff001fece2 = t1059;
    *(uint8_t*)0x7fff001fece1 = t1060;
    *(uint64_t*)0x7fff001fece0 = v17350;

    // 0x180c487ae: mov qword ptr [rcx + rax], rdx
    *(uint8_t*)0x7fff001fece7 = t1068;
    *(uint8_t*)0x7fff001fece6 = t1069;
    *(uint8_t*)0x7fff001fece5 = t1070;
    *(uint8_t*)0x7fff001fece4 = t1071;
    *(uint8_t*)0x7fff001fece3 = t1072;
    *(uint8_t*)0x7fff001fece2 = t1073;
    *(uint8_t*)0x7fff001fece1 = t1074;
    *(uint64_t*)0x7fff001fece0 = v17843;

    // 0x180c487ea: mov qword ptr [rcx + rax], r14
    *(uint64_t*)0x7fff001fece0 = v17907;

    // 0x180c48826: mov qword ptr [rcx + rax], rdx
    *(uint8_t*)0x7fff001fece7 = t1075;
    *(uint8_t*)0x7fff001fece6 = t1076;
    *(uint8_t*)0x7fff001fece5 = t1077;
    *(uint8_t*)0x7fff001fece4 = t1078;
    *(uint8_t*)0x7fff001fece3 = t1079;
    *(uint8_t*)0x7fff001fece2 = t1080;
    *(uint8_t*)0x7fff001fece1 = t1081;
    *(uint64_t*)0x7fff001fece0 = v17971;

    // 0x180c48861: movups xmmword ptr [rcx + rax], xmm0
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint128_t*)0x7fff001fece0 = 0x0;

    // 0x180c48869: mov qword ptr [rbp - 0x128], r15
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v18056;

    // 0x180c48887: cmp r9, rax
    *(bytes<0>*)<sym> = 0xcb0e333847ddf45;

    // 0x180c4889a: cmp r9, rax
    *(bytes<0>*)<sym> = 0xcb0e333847ddf46;

    // 0x180c488a6: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v18113;

    // 0x180c4891e: mov qword ptr [rbp - 0xe8], r12
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x7f;
    *(uint8_t*)0x7fff001fed4c = 0xff;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x1f;
    *(uint8_t*)0x7fff001fed49 = 0xee;
    *(uint64_t*)0x7fff001fed48 = v16593;

    // 0x180c4892f: mov qword ptr [rbp - 0x50], r8
    *(uint8_t*)0x7fff001fede7 = 0x60;
    *(uint8_t*)0x7fff001fede6 = 0x93;
    *(uint8_t*)0x7fff001fede5 = 0x12;
    *(uint8_t*)0x7fff001fede4 = 0xde;
    *(uint8_t*)0x7fff001fede3 = 0xf9;
    *(uint8_t*)0x7fff001fede2 = 0xc3;
    *(uint8_t*)0x7fff001fede1 = 0x2a;
    *(uint64_t*)0x7fff001fede0 = v18111;

    // 0x180c48936: mov qword ptr [rbp - 0x68], rdx
    *(uint64_t*)0x7fff001fedc8 = v18270;

    // 0x180c4898c: mov qword ptr [rbp - 0xf8], rdx
    *(uint8_t*)0x7fff001fed3f = 0x9c;
    *(uint8_t*)0x7fff001fed3e = 0x4f;
    *(uint8_t*)0x7fff001fed3d = 0x7;
    *(uint8_t*)0x7fff001fed3c = 0x72;
    *(uint8_t*)0x7fff001fed3b = 0xb6;
    *(uint8_t*)0x7fff001fed3a = 0x4;
    *(uint8_t*)0x7fff001fed39 = 0x73;
    *(uint64_t*)0x7fff001fed38 = v18365;

    // 0x180c489b7: mov qword ptr [rbp - 0x60], rdi
    *(uint64_t*)0x7fff001fedd0 = v18191;

    // 0x180c489c6: cmp r13w, ax
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c489cf: test r13d, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c489ff: cmp si, r13w
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c48a07: test r11d, 0xfff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c48a18: test esi, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c48a42: mov qword ptr [rbp - 0xf0], r10
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v18684;

    // 0x180c48a96: mov qword ptr [rbp - 0x38], r10
    *(uint64_t*)0x7fff001fedf8 = v18758;

    // 0x180c48ab8: test edi, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c48abf: cmp di, r8w
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c48ae9: cmp dx, bx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c48aef: test r11d, 0xfff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c48aff: test edx, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c48b1e: mov qword ptr [rbp - 0xc8], rdi
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v19046;

    // 0x180c48b25: mov dword ptr [r15 + r10], edi
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint32_t*)0x7fff001fece0 = 0x0;

    // 0x180c48bd1: mov qword ptr [rbp - 0xe0], r9
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v19247;

    // 0x180c48c64: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v19418;

    // 0x180c48c83: mov qword ptr [rdx + rax], rcx
    *(uint8_t*)0x7fff001ff027 = t1082;
    *(uint8_t*)0x7fff001ff026 = t1083;
    *(uint8_t*)0x7fff001ff025 = t1084;
    *(uint8_t*)0x7fff001ff024 = t1085;
    *(uint8_t*)0x7fff001ff023 = t1086;
    *(uint8_t*)0x7fff001ff022 = t1087;
    *(uint8_t*)0x7fff001ff021 = t1088;
    *(uint64_t*)0x7fff001ff020 = v19450;

    // 0x180c48de6: cmp rbx, rax
    *(bytes<0>*)<sym> = t1089;

    // 0x180c48e26: and esi, edx
    *(bytes<0>*)<sym> = t1090;

    // 0x180c48e28: mov qword ptr [rbp - 0x20], rsi
    *(uint8_t*)0x7fff001fee17 = t1091;
    *(uint8_t*)0x7fff001fee16 = t1092;
    *(uint8_t*)0x7fff001fee15 = t1093;
    *(uint8_t*)0x7fff001fee14 = t1094;
    *(uint8_t*)0x7fff001fee13 = t1095;
    *(uint8_t*)0x7fff001fee12 = t1096;
    *(uint8_t*)0x7fff001fee11 = t1097;
    *(uint64_t*)0x7fff001fee10 = v19936;

    // 0x180c48f0e: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0xc8b86eacb0ee0c6e;

    // 0x180c48f22: mov qword ptr [rbp - 0x30], rsi
    *(uint64_t*)0x7fff001fee00 = v20220;

    // 0x180c48f52: mov qword ptr [rbp - 0x60], rsi
    *(uint8_t*)0x7fff001fedd7 = 0x6f;
    *(uint8_t*)0x7fff001fedd6 = 0x84;
    *(uint8_t*)0x7fff001fedd5 = 0x83;
    *(uint8_t*)0x7fff001fedd4 = 0x3b;
    *(uint8_t*)0x7fff001fedd3 = 0x64;
    *(uint8_t*)0x7fff001fedd2 = 0x7d;
    *(uint8_t*)0x7fff001fedd1 = 0xc6;
    *(uint64_t*)0x7fff001fedd0 = v20289;

    // 0x180c4903c: mov qword ptr [rbp - 0x10], r8
    *(uint64_t*)0x7fff001fee20 = v20557;

    // 0x180c49089: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xaf0618daab23551a;

    // 0x180c490cc: mov qword ptr [rbp - 0x18], rsi
    *(uint8_t*)0x7fff001fee1f = 0x91;
    *(uint8_t*)0x7fff001fee1e = 0xc;
    *(uint8_t*)0x7fff001fee1d = 0x54;
    *(uint8_t*)0x7fff001fee1c = 0x50;
    *(uint8_t*)0x7fff001fee1b = 0x5a;
    *(uint8_t*)0x7fff001fee1a = 0x4e;
    *(uint8_t*)0x7fff001fee19 = 0x2e;
    *(uint64_t*)0x7fff001fee18 = v20726;

    // 0x180c49137: mov qword ptr [rbp - 0xd8], rdi
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v20673;

    // 0x180c4916a: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v20927;

    // 0x180c49199: mov qword ptr [rbp - 0x88], rsi
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v20841;

    // 0x180c491a3: mov qword ptr [rbp - 0x80], rbx
    *(uint8_t*)0x7fff001fedb7 = t1098;
    *(uint8_t*)0x7fff001fedb6 = t1099;
    *(uint8_t*)0x7fff001fedb5 = t1100;
    *(uint8_t*)0x7fff001fedb4 = t1101;
    *(uint8_t*)0x7fff001fedb3 = t1102;
    *(uint8_t*)0x7fff001fedb2 = t1103;
    *(uint8_t*)0x7fff001fedb1 = t1104;
    *(uint64_t*)0x7fff001fedb0 = v21005;

    // 0x180c491b9: mov edx, dword ptr [rbp - 0xa8]
    *(bytes<0>*)<sym> = t1105;

    // 0x180c491cf: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fedc7 = t1106;
    *(uint8_t*)0x7fff001fedc6 = t1107;
    *(uint8_t*)0x7fff001fedc5 = t1108;
    *(uint8_t*)0x7fff001fedc4 = t1109;
    *(uint8_t*)0x7fff001fedc3 = t1023;
    *(uint8_t*)0x7fff001fedc2 = t1024;
    *(uint8_t*)0x7fff001fedc1 = t1025;
    *(uint64_t*)0x7fff001fedc0 = v21033;

    // 0x180c491ed: mov qword ptr [rbp - 0x48], r14
    *(uint64_t*)0x7fff001fede8 = v21116;

    // 0x180c491fe: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v21145;

    // 0x180c49257: cmp rdx, r8
    *(bytes<0>*)<sym> = 0x3dfd9ddfac;

    // 0x180c4925f: cmp r8, r12
    *(bytes<0>*)<sym> = 0xffffffc5e9f79a2e;

    // 0x180c49269: mov qword ptr [r13], rbx
    *(uint8_t*)0x7fff001fee47 = t1098;
    *(uint8_t*)0x7fff001fee46 = t1099;
    *(uint8_t*)0x7fff001fee45 = t1100;
    *(uint8_t*)0x7fff001fee44 = t1101;
    *(uint8_t*)0x7fff001fee43 = t1102;
    *(uint8_t*)0x7fff001fee42 = t1103;
    *(uint8_t*)0x7fff001fee41 = t1104;
    *(uint64_t*)0x7fff001fee40 = v21005;

    // 0x180c49270: mov qword ptr [r13 + 8], r10
    *(uint8_t*)0x7fff001fee4f = t1110;
    *(uint8_t*)0x7fff001fee4e = t1111;
    *(uint8_t*)0x7fff001fee4d = t1112;
    *(uint8_t*)0x7fff001fee4c = t1113;
    *(uint8_t*)0x7fff001fee4b = t1114;
    *(uint8_t*)0x7fff001fee4a = t1115;
    *(uint8_t*)0x7fff001fee49 = t1116;
    *(uint64_t*)0x7fff001fee48 = v21167;

    // 0x180c492cb: mov qword ptr [r13 + 0x38], rdx
    *(uint8_t*)0x7fff001fee7f = t1117;
    *(uint8_t*)0x7fff001fee7e = t1118;
    *(uint8_t*)0x7fff001fee7d = t1119;
    *(uint8_t*)0x7fff001fee7c = t1120;
    *(uint8_t*)0x7fff001fee7b = t1121;
    *(uint8_t*)0x7fff001fee7a = t1122;
    *(uint8_t*)0x7fff001fee79 = t1123;
    *(uint64_t*)0x7fff001fee78 = v21466;

    // 0x180c492f0: cmp r8, rsi
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c492fd: cmp r8, rsi
    *(bytes<0>*)<sym> = v21509;

    // 0x180c49352: mov qword ptr [rbp - 0xd0], rbx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v21460;

    // 0x180c4935c: mov qword ptr [r13 + 0x78], rdx
    *(uint64_t*)0x7fff001feeb8 = v21699;

    // 0x180c493f2: mov qword ptr [r13 + 0x80], rax
    *(uint64_t*)0x7fff001feec0 = v21891;

    // 0x180c49423: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v21946;

    // 0x180c4942a: mov qword ptr [r13 + 0xa0], rcx
    *(uint8_t*)0x7fff001feee7 = t1124;
    *(uint8_t*)0x7fff001feee6 = t1125;
    *(uint8_t*)0x7fff001feee5 = t1126;
    *(uint8_t*)0x7fff001feee4 = t1127;
    *(uint8_t*)0x7fff001feee3 = t1128;
    *(uint8_t*)0x7fff001feee2 = t1129;
    *(uint8_t*)0x7fff001feee1 = t1130;
    *(uint64_t*)0x7fff001feee0 = v21968;

    // 0x180c4947d: mov qword ptr [r13 + 0xb8], rax
    *(uint8_t*)0x7fff001feeff = t1131;
    *(uint8_t*)0x7fff001feefe = t1132;
    *(uint8_t*)0x7fff001feefd = t1133;
    *(uint8_t*)0x7fff001feefc = t1134;
    *(uint8_t*)0x7fff001feefb = t1135;
    *(uint8_t*)0x7fff001feefa = t1136;
    *(uint8_t*)0x7fff001feef9 = t1137;
    *(uint64_t*)0x7fff001feef8 = v22060;

    // 0x180c494c3: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0x46;
    *(uint8_t*)0x7fff001fedfe = 0x80;
    *(uint8_t*)0x7fff001fedfd = 0x7d;
    *(uint8_t*)0x7fff001fedfc = 0x7c;
    *(uint8_t*)0x7fff001fedfb = 0xec;
    *(uint8_t*)0x7fff001fedfa = 0xef;
    *(uint8_t*)0x7fff001fedf9 = 0x6d;
    *(uint64_t*)0x7fff001fedf8 = v22127;

    // 0x180c4954d: mov qword ptr [rsi + 0xc8], rdi
    *(uint8_t*)0x7fff001fef0f = t1138;
    *(uint8_t*)0x7fff001fef0e = t1139;
    *(uint8_t*)0x7fff001fef0d = t1140;
    *(uint8_t*)0x7fff001fef0c = t1141;
    *(uint8_t*)0x7fff001fef0b = t1142;
    *(uint8_t*)0x7fff001fef0a = t1143;
    *(uint8_t*)0x7fff001fef09 = t1144;
    *(uint64_t*)0x7fff001fef08 = v22296;

    // 0x180c495e0: mov qword ptr [rsi + 0x120], rdi
    *(uint64_t*)0x7fff001fef60 = v22459;

    // 0x180c495fc: mov qword ptr [rsi + 0x170], rdx
    *(uint64_t*)0x7fff001fefb0 = v22510;

    // 0x180c49623: mov qword ptr [r12 + 0x178], rdx
    *(uint64_t*)0x7fff001fefb8 = v22563;

    // 0x180c49651: mov qword ptr [r12 + 0x188], rdx
    *(uint64_t*)0x7fff001fefc8 = v22605;

    // 0x180c49659: mov qword ptr [r12 + 0x180], rax
    *(uint64_t*)0x7fff001fefc0 = v22586;

    // 0x180c496ae: mov qword ptr [r12 + 0x198], rdi
    *(uint64_t*)0x7fff001fefd8 = v22701;

    // 0x180c496c0: mov qword ptr [r12 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v22720;

    // 0x180c496d2: mov qword ptr [r12 + 0x1a8], rax
    *(uint64_t*)0x7fff001fefe8 = v22733;

    // 0x180c496de: mov qword ptr [r12 + 0x1b0], rdx
    *(uint64_t*)0x7fff001feff0 = v22746;

    // 0x1803a6e69: call 0x180019c40
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3a;
    *(uint8_t*)0x7fff001feff9 = 0x6e;
    *(uint64_t*)0x7fff001feff8 = 0x1803a6e6e;

    // 0x180019c40: push r15
    *(uint8_t*)0x7fff001feff7 = t1145;
    *(uint8_t*)0x7fff001feff6 = t1146;
    *(uint8_t*)0x7fff001feff5 = t1147;
    *(uint8_t*)0x7fff001feff4 = t1148;
    *(uint8_t*)0x7fff001feff3 = t1149;
    *(uint8_t*)0x7fff001feff2 = t1150;
    *(uint8_t*)0x7fff001feff1 = t1151;
    *(uint64_t*)0x7fff001feff0 = v22951;

    // 0x180019c42: push r14
    *(uint8_t*)0x7fff001fefef = t1152;
    *(uint8_t*)0x7fff001fefee = t1153;
    *(uint8_t*)0x7fff001fefed = t1154;
    *(uint8_t*)0x7fff001fefec = t1155;
    *(uint8_t*)0x7fff001fefeb = t1156;
    *(uint8_t*)0x7fff001fefea = t1157;
    *(uint8_t*)0x7fff001fefe9 = t1158;
    *(uint64_t*)0x7fff001fefe8 = v22955;

    // 0x180019c44: push r13
    *(uint8_t*)0x7fff001fefe7 = t1159;
    *(uint8_t*)0x7fff001fefe6 = t1160;
    *(uint8_t*)0x7fff001fefe5 = t1161;
    *(uint8_t*)0x7fff001fefe4 = t1162;
    *(uint8_t*)0x7fff001fefe3 = t1163;
    *(uint8_t*)0x7fff001fefe2 = t1164;
    *(uint8_t*)0x7fff001fefe1 = t1165;
    *(uint64_t*)0x7fff001fefe0 = v22975;

    // 0x180019c46: push r12
    *(uint64_t*)0x7fff001fefd8 = v22965;

    // 0x180019c48: push rsi
    *(uint64_t*)0x7fff001fefd0 = v22971;

    // 0x180019c49: push rdi
    *(uint8_t*)0x7fff001fefcf = t1166;
    *(uint8_t*)0x7fff001fefce = t1167;
    *(uint8_t*)0x7fff001fefcd = t1168;
    *(uint8_t*)0x7fff001fefcc = t1169;
    *(uint8_t*)0x7fff001fefcb = t1170;
    *(uint8_t*)0x7fff001fefca = t1171;
    *(uint8_t*)0x7fff001fefc9 = t1172;
    *(uint64_t*)0x7fff001fefc8 = v22929;

    // 0x180019c4a: push rbp
    *(uint64_t*)0x7fff001fefc0 = v22985;

    // 0x180019c4b: push rbx
    *(uint8_t*)0x7fff001fefbf = t1173;
    *(uint8_t*)0x7fff001fefbe = t1174;
    *(uint8_t*)0x7fff001fefbd = t1175;
    *(uint8_t*)0x7fff001fefbc = t1176;
    *(uint8_t*)0x7fff001fefbb = t1177;
    *(uint8_t*)0x7fff001fefba = t1178;
    *(uint8_t*)0x7fff001fefb9 = t1179;
    *(uint64_t*)0x7fff001fefb8 = v22963;

    // 0x180019c83: test r14, r14
    *(bytes<0>*)<sym> = v23117;

    // 0x1803a6e76: call 0x180390136
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3a;
    *(uint8_t*)0x7fff001fee39 = 0x6e;
    *(uint64_t*)0x7fff001fee38 = 0x1803a6e7b;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t1180;
    *(uint8_t*)0x7fff001fee4e = t1181;
    *(uint8_t*)0x7fff001fee4d = t1182;
    *(uint8_t*)0x7fff001fee4c = t1183;
    *(uint8_t*)0x7fff001fee4b = t1184;
    *(uint8_t*)0x7fff001fee4a = t1185;
    *(uint8_t*)0x7fff001fee49 = t1186;
    *(uint64_t*)0x7fff001fee48 = v23175;

    // 0x18039013b: push rax
    *(uint64_t*)0x7fff001fee30 = v22983;

    // 0x18039013e: mov qword ptr [rsp + 0x20], rax
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x0;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x0;
    *(uint64_t*)0x7fff001fee50 = v23244;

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
    *(uint8_t*)0x7fff001fee7f = t1187;
    *(uint8_t*)0x7fff001fee7e = t1188;
    *(uint8_t*)0x7fff001fee7d = t1189;
    *(uint8_t*)0x7fff001fee7c = t1190;
    *(uint8_t*)0x7fff001fee7b = t1191;
    *(uint8_t*)0x7fff001fee7a = t1192;
    *(uint8_t*)0x7fff001fee79 = t1193;
    *(uint64_t*)0x7fff001fee78 = v23145;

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
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v23258;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t1194;
    *(uint8_t*)0x7fff001fee26 = t1195;
    *(uint8_t*)0x7fff001fee25 = t1196;
    *(uint8_t*)0x7fff001fee24 = t1197;
    *(uint8_t*)0x7fff001fee23 = t1198;
    *(uint8_t*)0x7fff001fee22 = t1199;
    *(uint8_t*)0x7fff001fee21 = t1200;
    *(uint64_t*)0x7fff001fee20 = v23169;

    // 0x180390259: mov qword ptr [rsp + 0x70], rbx
    *(uint8_t*)0x7fff001fee97 = 0x0;
    *(uint8_t*)0x7fff001fee96 = 0x0;
    *(uint8_t*)0x7fff001fee95 = 0x0;
    *(uint8_t*)0x7fff001fee94 = 0x1;
    *(uint8_t*)0x7fff001fee93 = 0x7f;
    *(uint8_t*)0x7fff001fee92 = 0xff;
    *(uint8_t*)0x7fff001fee91 = 0xb6;
    *(uint64_t*)0x7fff001fee90 = v23369;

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
    *(uint8_t*)0x7fff001feebf = t1201;
    *(uint8_t*)0x7fff001feebe = t1202;
    *(uint8_t*)0x7fff001feebd = t1203;
    *(uint8_t*)0x7fff001feebc = t1204;
    *(uint8_t*)0x7fff001feebb = t1205;
    *(uint8_t*)0x7fff001feeba = t1206;
    *(uint8_t*)0x7fff001feeb9 = t1207;
    *(uint64_t*)0x7fff001feeb8 = v23138;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = 0x94;
    *(uint8_t*)0x7fff001feec6 = 0xd0;
    *(uint8_t*)0x7fff001feec5 = 0x49;
    *(uint8_t*)0x7fff001feec4 = 0xbb;
    *(uint8_t*)0x7fff001feec3 = 0x13;
    *(uint8_t*)0x7fff001feec2 = 0x31;
    *(uint8_t*)0x7fff001feec1 = 0x11;
    *(uint64_t*)0x7fff001feec0 = v23119;

    // 0x180390179: mov qword ptr [rsp + 0x90], r11
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint64_t*)0x7fff001feec8 = v22947;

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
    *(uint8_t*)0x7fff001feee7 = t1208;
    *(uint8_t*)0x7fff001feee6 = t1209;
    *(uint8_t*)0x7fff001feee5 = t1210;
    *(uint8_t*)0x7fff001feee4 = t1211;
    *(uint8_t*)0x7fff001feee3 = t1212;
    *(uint8_t*)0x7fff001feee2 = t1213;
    *(uint8_t*)0x7fff001feee1 = t1214;
    *(uint64_t*)0x7fff001feee0 = v23190;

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
    *(uint8_t*)0x7fff001feeff = t1215;
    *(uint8_t*)0x7fff001feefe = t1216;
    *(uint8_t*)0x7fff001feefd = t1217;
    *(uint8_t*)0x7fff001feefc = t1218;
    *(uint8_t*)0x7fff001feefb = t1219;
    *(uint8_t*)0x7fff001feefa = t1220;
    *(uint8_t*)0x7fff001feef9 = t1221;
    *(uint64_t*)0x7fff001feef8 = v23187;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v23385;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x7f;
    *(uint8_t*)0x7fff001fef04 = 0xff;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x1f;
    *(uint8_t*)0x7fff001fef01 = 0xf0;
    *(uint64_t*)0x7fff001fef00 = v23533;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t1222;
    *(uint8_t*)0x7fff001fef0e = t1223;
    *(uint8_t*)0x7fff001fef0d = t1224;
    *(uint8_t*)0x7fff001fef0c = t1225;
    *(uint8_t*)0x7fff001fef0b = t1226;
    *(uint8_t*)0x7fff001fef0a = t1227;
    *(uint8_t*)0x7fff001fef09 = t1228;
    *(uint64_t*)0x7fff001fef08 = v22957;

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
    *(uint8_t*)0x7fff001fef37 = t1229;
    *(uint8_t*)0x7fff001fef36 = t1230;
    *(uint8_t*)0x7fff001fef35 = t1231;
    *(uint8_t*)0x7fff001fef34 = t1232;
    *(uint8_t*)0x7fff001fef33 = t1233;
    *(uint8_t*)0x7fff001fef32 = t1234;
    *(uint8_t*)0x7fff001fef31 = t1235;
    *(uint64_t*)0x7fff001fef30 = v23382;

    // 0x1803901d6: mov qword ptr [rsp + 0x100], r12
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x60;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x4;
    *(uint64_t*)0x7fff001fef38 = v23181;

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
    *(uint8_t*)0x7fff001fef67 = 0x0;
    *(uint8_t*)0x7fff001fef66 = 0x0;
    *(uint8_t*)0x7fff001fef65 = 0x0;
    *(uint8_t*)0x7fff001fef64 = 0x0;
    *(uint8_t*)0x7fff001fef63 = 0x0;
    *(uint8_t*)0x7fff001fef62 = 0x0;
    *(uint8_t*)0x7fff001fef61 = 0x0;
    *(uint64_t*)0x7fff001fef60 = v23178;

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
    *(uint8_t*)0x7fff001fef7f = t1236;
    *(uint8_t*)0x7fff001fef7e = t1237;
    *(uint8_t*)0x7fff001fef7d = t1238;
    *(uint8_t*)0x7fff001fef7c = t1239;
    *(uint8_t*)0x7fff001fef7b = t1240;
    *(uint8_t*)0x7fff001fef7a = t1241;
    *(uint8_t*)0x7fff001fef79 = t1242;
    *(uint64_t*)0x7fff001fef78 = v23184;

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
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v23546;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x7f;
    *(uint8_t*)0x7fff001fefbc = 0xff;
    *(uint8_t*)0x7fff001fefbb = 0x0;
    *(uint8_t*)0x7fff001fefba = 0x1f;
    *(uint8_t*)0x7fff001fefb9 = 0xf0;
    *(uint64_t*)0x7fff001fefb8 = v23172;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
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
    *(uint64_t*)0x7fff001fefd0 = v22989;

    // 0x1803a6e85: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v23812;

    // 0x180cf55b3: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001fee47 = 0x90;
    *(uint8_t*)0x7fff001fee46 = 0xc8;
    *(uint8_t*)0x7fff001fee45 = 0xd3;
    *(uint8_t*)0x7fff001fee44 = 0x44;
    *(uint8_t*)0x7fff001fee43 = 0xc7;
    *(uint8_t*)0x7fff001fee42 = 0x7a;
    *(uint8_t*)0x7fff001fee41 = 0x8b;
    *(uint64_t*)0x7fff001fee40 = v23845;

    // 0x180cf55c4: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = 0x4b;
    *(uint8_t*)0x7fff001fefde = 0x42;
    *(uint8_t*)0x7fff001fefdd = 0xdd;
    *(uint8_t*)0x7fff001fefdc = 0xe5;
    *(uint8_t*)0x7fff001fefdb = 0xf9;
    *(uint8_t*)0x7fff001fefda = 0xc2;
    *(uint8_t*)0x7fff001fefd9 = 0x55;
    *(uint64_t*)0x7fff001fefd8 = v23866;

    // 0x180c48372: push rbp
    *(uint8_t*)0x7fff001fee37 = 0x0;
    *(uint8_t*)0x7fff001fee36 = 0x0;
    *(uint8_t*)0x7fff001fee35 = 0x7f;
    *(uint8_t*)0x7fff001fee34 = 0xff;
    *(uint8_t*)0x7fff001fee33 = 0x0;
    *(uint8_t*)0x7fff001fee32 = 0x1f;
    *(uint8_t*)0x7fff001fee31 = 0xf0;
    *(uint64_t*)0x7fff001fee30 = v23172;

    // 0x180c4839c: cmp r9, rax
    *(bytes<0>*)<sym> = 0x1bb920b85b6b8379;

    // 0x180c483af: cmp r9, rax
    *(bytes<0>*)<sym> = 0x1bb920b85b6b837a;

    // 0x180c483b8: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v23969;

    // 0x180c483c4: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x7f;
    *(uint8_t*)0x7fff001fee24 = 0xff;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x1f;
    *(uint8_t*)0x7fff001fee21 = 0xf0;
    *(uint64_t*)0x7fff001fee20 = v23984;

    // 0x180c483d2: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0xff;
    *(uint8_t*)0x7fff001fee16 = 0xff;
    *(uint8_t*)0x7fff001fee15 = 0xff;
    *(uint8_t*)0x7fff001fee14 = 0xff;
    *(uint8_t*)0x7fff001fee13 = 0xff;
    *(uint8_t*)0x7fff001fee12 = 0xff;
    *(uint8_t*)0x7fff001fee11 = 0xfc;
    *(uint64_t*)0x7fff001fee10 = v23999;

    // 0x180c483fc: cmp r9, rax
    *(bytes<0>*)<sym> = 0x97352fbe31308d3c;

    // 0x180c48402: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v24073;

    // 0x180c48418: cmp r9, rax
    *(bytes<0>*)<sym> = 0x97352fbe31308d3b;

    // 0x180c48485: mov byte ptr [rbp - 2], cl
    *(uint8_t*)0x7fff001fee2e = 0x6a;

    // 0x180c48498: cmp rax, rcx
    *(bytes<0>*)<sym> = 0xd33c5630dccea843;

    // 0x180c4849f: mov dword ptr [rbp - 0x70], r14d
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint32_t*)0x7fff001fedc0 = 0x0;

    // 0x180c484b3: mov qword ptr [rbp - 0xa0], r10
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v24157;

    // 0x180c484dc: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fedb7 = 0x27;
    *(uint8_t*)0x7fff001fedb6 = 0xd7;
    *(uint8_t*)0x7fff001fedb5 = 0xc1;
    *(uint8_t*)0x7fff001fedb4 = 0xa8;
    *(uint8_t*)0x7fff001fedb3 = 0x7;
    *(uint8_t*)0x7fff001fedb2 = 0x9c;
    *(uint8_t*)0x7fff001fedb1 = 0x35;
    *(uint64_t*)0x7fff001fedb0 = v24202;

    // 0x180c484ea: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x1ba4366a3a30c697;

    // 0x180c4852e: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x116a7988db3ebb6a;

    // 0x180c4853e: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = 0x90;
    *(uint8_t*)0x7fff001fed76 = 0xc8;
    *(uint8_t*)0x7fff001fed75 = 0xd3;
    *(uint8_t*)0x7fff001fed74 = 0x44;
    *(uint8_t*)0x7fff001fed73 = 0xc7;
    *(uint8_t*)0x7fff001fed72 = 0x7a;
    *(uint8_t*)0x7fff001fed71 = 0x8b;
    *(uint64_t*)0x7fff001fed70 = v24422;

    // 0x180c4854a: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t1243;
    *(uint8_t*)0x7fff001fedee = t1244;
    *(uint8_t*)0x7fff001feded = t1245;
    *(uint8_t*)0x7fff001fedec = t1246;
    *(uint8_t*)0x7fff001fedeb = t1247;
    *(uint8_t*)0x7fff001fedea = t1248;
    *(uint8_t*)0x7fff001fede9 = t1249;
    *(uint64_t*)0x7fff001fede8 = v24435;

    // 0x180c48553: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = t1250;
    *(uint8_t*)0x7fff001fed36 = t1251;
    *(uint8_t*)0x7fff001fed35 = t1252;
    *(uint8_t*)0x7fff001fed34 = t1253;
    *(uint8_t*)0x7fff001fed33 = t1254;
    *(uint8_t*)0x7fff001fed32 = t1255;
    *(uint8_t*)0x7fff001fed31 = t1256;
    *(uint64_t*)0x7fff001fed30 = v24448;

    // 0x180c4855f: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x1;
    *(uint8_t*)0x7fff001fed83 = 0x7f;
    *(uint8_t*)0x7fff001fed82 = 0xff;
    *(uint8_t*)0x7fff001fed81 = 0xb6;
    *(uint64_t*)0x7fff001fed80 = v24461;

    // 0x180c4856b: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = t1257;
    *(uint8_t*)0x7fff001fed8e = t1258;
    *(uint8_t*)0x7fff001fed8d = t1259;
    *(uint8_t*)0x7fff001fed8c = t1260;
    *(uint8_t*)0x7fff001fed8b = t1261;
    *(uint8_t*)0x7fff001fed8a = t1262;
    *(uint8_t*)0x7fff001fed89 = t1263;
    *(uint64_t*)0x7fff001fed88 = v24474;
```
