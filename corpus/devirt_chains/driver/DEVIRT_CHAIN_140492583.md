# Devirtualized pseudocode — chain driver_140492583

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140492583` |
| seed | `0x93c6fafbfc5a81e6` |
| insns_emulated | `4000` |
| expected_insns | `14273` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x141457145` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 3692 |
| raw mem_writes | 2393 |
| stmts after lifting | 6085 |
| constant-only writes before fold | 4265 |
| constant-only writes after fold  | 4265 |
| byte-stores coalesced | 244 |
| stmts killed by DCE | 3011 |
| CSE duplicate RHS avoided | 19 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.10 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0xffffffffffffffff
   rdx = 0xfef1da35dcb378d4
   r12 = 0xffffffffffffffff
   r13 = 0x1fffffffe0000000
   rsp = 0x7fff001fea70
   rip = 0x14145714f
```

## CSE common sub-expressions

```
    t1 = (v2946 + v2059)
    t2 = -(v3370)
    t3 = (v3372 & v2997)
    t4 = -(v3309)
    t5 = (v3309 >> 0x25)
    t6 = zext<?>(v3421)
    t7 = zext<?>(v3430)
    t8 = (v3391 & v3387)
    t9 = zext<?>(v3454)
   t10 = (v3455 << 0x25)
   t11 = (v3463 | v3439)
   t12 = (v3481 ^ v3479)
   t13 = (v3483 * v3479)
   t14 = (v3494 >> 0x3c)
   t15 = (v3503 >> 0x20)
   t16 = (v3505 >> (zext<64>(extract<7:0>(v3496)) & 0x3f))
   t17 = (v3512 ^ v3490)
   t18 = (v3470 ^ v3526)
   t19 = (v3528 * v3526)
   t20 = (v3539 >> 0x3c)
   t21 = (v3548 >> 0x20)
   t22 = (v3550 >> (zext<64>(extract<7:0>(v3541)) & 0x3f))
   t23 = (v3519 * v3479)
   t24 = (v3557 ^ v3535)
   t25 = (v3568 * v3526)
   t26 = (v3564 ^ v3575)
   t27 = concat(0x0, ((v3601 == 1) ? 0x1 : 0x0))
   t28 = (v3625 ^ v3612)
   t29 = (v3627 * v3612)
   t30 = (v3638 >> 0x3c)
   t31 = (v3647 >> 0x20)
   t32 = (v3649 >> (zext<64>(extract<7:0>(v3640)) & 0x3f))
   t33 = (v3656 ^ v3634)
   t34 = (v3663 * v3612)
   t35 = (v3670 ^ v3575)
   t36 = concat(0x0, ((v3709 == 1) ? 0x1 : 0x0))
   t37 = zext<?>(v3713)
   t38 = (v3477 ^ v3723)
   t39 = (v3725 * v3723)
   t40 = (v3736 >> 0x3c)
   t41 = (v3745 >> 0x20)
   t42 = (v3747 >> (zext<64>(extract<7:0>(v3738)) & 0x3f))
   t43 = (v3754 ^ v3732)
   t44 = (v3761 * v3723)
   t45 = zext<?>(v3774)
   t46 = (v3768 ^ v3681)
   t47 = concat(0x0, ((v3797 == 1) ? 0x1 : 0x0))
   t48 = zext<?>(v3814)
   t49 = (v3345 * v3815)
   t50 = (v3822 + v3353)
   t51 = zext<?>(v4300)
   t52 = (v3917 * v4301)
   t53 = (v4308 + v2913)
   t54 = (v4352 * v4301)
   t55 = (v4372 + v4380)
   t56 = (v4392 & v4394)
   t57 = (v4396 + v4396)
   t58 = (v4411 + v4394)
   t59 = (v4413 - v4403)
   t60 = (v4450 & v4452)
   t61 = (v4421 & v4452)
   t62 = (v4468 >> 0x25)
   t63 = (v4477 >> 0x24)
   t64 = zext<?>(v4486)
   t65 = zext<?>(v4489)
   t66 = zext<?>(v4505)
   t67 = zext<?>(v4508)
   t68 = (v4423 & v4452)
   t69 = zext<?>(v4532)
   t70 = zext<?>(v4556)
   t71 = (v4557 << 0x25)
   t72 = (v4565 | v4517)
   t73 = (v4600 * v4301)
   t74 = (v4618 + v4626)
   t75 = (v4638 & v4640)
   t76 = (v4642 + v4642)
   t77 = (v4657 + v4640)
   t78 = (v4659 - v4649)
   t79 = (v4667 & v4683)
   t80 = zext<?>(v4692)
   t81 = zext<?>(v4708)
   t82 = (v4669 & v4683)
   t83 = zext<?>(v4732)
   t84 = zext<?>(v4754)
   t85 = (v4755 << 0x25)
   t86 = (v4763 | v4717)
   t87 = (v4838 * v4301)
   t88 = (v4868 + v4876)
   t89 = zext<?>(v4892)
   t90 = (v4916 * v4301)
   t91 = (v4963 + v4971)
   t92 = (v5173 * v4301)
   t93 = (v5212 + v5181)
   t94 = (v4812 - v3270)
   t95 = (v10201 + v10199)
   t96 = (v10211 - v10209)
   t97 = (v10201 + v10213)
   t98 = (v10232 - v10205)
   t99 = (v10248 + v10209)
  t100 = (v10250 + v10205)
  t101 = (v10199 + v10601)
  t102 = (v10601 + v10213)
  t103 = (v10846 - v10842)
  t104 = (v10609 + v3270)
  t105 = (v10862 + v10842)
  t106 = (v11787 ^ v11783)
  t107 = (v11789 * v11783)
  t108 = (v11800 >> 0x3c)
  t109 = (v11809 >> 0x20)
  t110 = (v11811 >> (zext<64>(extract<7:0>(v11802)) & 0x3f))
  t111 = (v11818 ^ v11796)
  t112 = (v11835 * v11783)
  t113 = (v11848 ^ v11846)
  t114 = (v11850 * v11846)
  t115 = (v11861 >> 0x3c)
  t116 = (v11870 >> 0x20)
  t117 = (v11872 >> (zext<64>(extract<7:0>(v11863)) & 0x3f))
  t118 = (v11879 ^ v11857)
  t119 = (v11886 * v11846)
  t120 = (v11842 ^ v11893)
  t121 = (v11944 ^ v11942)
  t122 = (v11946 * v11942)
  t123 = (v11957 >> 0x3c)
  t124 = (v11966 >> 0x20)
  t125 = (v11968 >> (zext<64>(extract<7:0>(v11959)) & 0x3f))
  t126 = (v11975 ^ v11953)
  t127 = (v12005 * v11942)
  t128 = (v12012 ^ v11893)
  t129 = concat(0x0, ((v12031 == 1) ? 0x1 : 0x0))
  t130 = (v12041 ^ v12039)
  t131 = (v12043 * v12039)
  t132 = (v12054 >> 0x3c)
  t133 = (v12063 >> 0x20)
  t134 = (v12065 >> (zext<64>(extract<7:0>(v12056)) & 0x3f))
  t135 = (v12072 ^ v12050)
  t136 = (v12092 * v12039)
  t137 = (v12099 ^ v11893)
  t138 = concat(0xfba0823c1e8507, ((v12118 == 1) ? 0x1 : 0x0))
  t139 = (v11785 ^ v12126)
  t140 = (v12128 * v12126)
  t141 = (v12139 >> 0x3c)
  t142 = (v12148 >> 0x20)
  t143 = (v12150 >> (zext<64>(extract<7:0>(v12141)) & 0x3f))
  t144 = (v12157 ^ v12135)
  t145 = (v12168 * v12126)
  t146 = (v12175 ^ v11893)
  t147 = (v12179 - v11432)
  t148 = (v12186 - v11638)
  t149 = (v12220 ^ v12218)
  t150 = (v12222 * v12218)
  t151 = (v12233 >> 0x3c)
  t152 = (v12242 >> 0x20)
  t153 = (v12244 >> (zext<64>(extract<7:0>(v12235)) & 0x3f))
  t154 = (v12258 + v12210)
  t155 = (v12251 ^ v12229)
  t156 = (v12268 * v12218)
  t157 = (v12275 ^ v3575)
  t158 = concat(0x0, (((v12031 == 1) ? 0x1 : 0x0) & ((v11936 == 1) ? 0x1 : 0x0)))
  t159 = concat(0x0, ((((v12031 == 1) ? 0x1 : 0x0) & ((v11936 == 1) ? 0x1 : 0x0)) & ((v12118 == 1) ? 0x1 : 0x0)))
  t160 = zext<?>(v12312)
  t161 = (v12341 - v11432)
  t162 = (v12343 - v11638)
  t163 = (v12383 + v12375)
  t164 = (v12496 + v3062)
  t165 = (v12588 + v12490)
  t166 = concat(0x0, ((v11936 == 1) ? 0x1 : 0x0))
  t167 = concat(0x0, (((v11936 == 1) ? 0x1 : 0x0) & ((v12118 == 1) ? 0x1 : 0x0)))
  t168 = concat(0x0, ((((v11936 == 1) ? 0x1 : 0x0) & ((v12118 == 1) ? 0x1 : 0x0)) & ((v12031 == 1) ? 0x1 : 0x0)))
  t169 = zext<?>(v14486)
  t170 = zext<?>(v14503)
  t171 = zext<?>(v14515)
  t172 = (v14780 * v3101)
  t173 = zext<?>(v15139)
  t174 = extract<63:0>(v4892)
  t175 = -(v15142)
  t176 = extract<63:0>(v15139)
  t177 = -((v15154 + zext<?>(v15148)))
  t178 = extract<127:64>(zext<?>(v15146))
  t179 = (v15166 + v15173)
  t180 = (v15172 + v15142)
  t181 = ((v15177 + v15154) + zext<?>(v15187))
  t182 = (v15451 * v3244)
  t183 = (v20758 * v4770)
  t184 = (v20760 + v20888)
  t185 = (v20902 - v20898)
  t186 = (v21060 * v3257)
  t187 = (v21104 + v3270)
  t188 = (v21106 + v21100)
  t189 = (v21155 ^ v21151)
  t190 = (v21157 * v21151)
  t191 = (v21168 >> 0x3c)
  t192 = (v21177 >> 0x20)
  t193 = (v21179 >> (zext<64>(extract<7:0>(v21170)) & 0x3f))
  t194 = (v21186 ^ v21164)
  t195 = (v21193 * v21151)
  t196 = (v21206 ^ v21204)
  t197 = (v21208 * v21204)
  t198 = (v21219 >> 0x3c)
  t199 = (v21215 >> 0x20)
  t200 = (v21230 >> (zext<64>(extract<7:0>(v21223)) & 0x3f))
  t201 = (v21237 ^ v21221)
  t202 = (v21244 * v21204)
  t203 = (v21251 ^ v21200)
  t204 = (v21262 ^ v21255)
  t205 = (v21271 * v21264)
  t206 = (v21277 + v21273)
  t207 = (v21100 - v21147)
  t208 = (v21279 + v21287)
  t209 = (v21147 + v21094)
  t210 = (v21311 + v21303)
  t211 = (v21350 + v2950)
  t212 = (v21366 + v21360)
  t213 = extract<63:56>(v2048)
  t214 = extract<55:48>(v2048)
  t215 = extract<47:40>(v2048)
  t216 = extract<39:32>(v2048)
  t217 = extract<31:24>(v2048)
  t218 = extract<23:16>(v2048)
  t219 = extract<15:8>(v2048)
  t220 = extract<63:56>(v2050)
  t221 = extract<55:48>(v2050)
  t222 = extract<47:40>(v2050)
  t223 = extract<39:32>(v2050)
  t224 = extract<31:24>(v2050)
  t225 = extract<23:16>(v2050)
  t226 = extract<15:8>(v2050)
  t227 = extract<63:56>(v2054)
  t228 = extract<55:48>(v2054)
  t229 = extract<47:40>(v2054)
  t230 = extract<39:32>(v2054)
  t231 = extract<31:24>(v2054)
  t232 = extract<23:16>(v2054)
  t233 = extract<15:8>(v2054)
  t234 = extract<63:56>(v2058)
  t235 = extract<55:48>(v2058)
  t236 = extract<47:40>(v2058)
  t237 = extract<39:32>(v2058)
  t238 = extract<31:24>(v2058)
  t239 = extract<23:16>(v2058)
  t240 = extract<15:8>(v2058)
  t241 = extract<63:56>(v2056)
  t242 = extract<55:48>(v2056)
  t243 = extract<47:40>(v2056)
  t244 = extract<39:32>(v2056)
  t245 = extract<31:24>(v2056)
  t246 = extract<23:16>(v2056)
  t247 = extract<15:8>(v2056)
  t248 = extract<63:56>(v2051)
  t249 = extract<55:48>(v2051)
  t250 = extract<47:40>(v2051)
  t251 = extract<39:32>(v2051)
  t252 = extract<31:24>(v2051)
  t253 = extract<23:16>(v2051)
  t254 = extract<15:8>(v2051)
  t255 = extract<63:56>(v2053)
  t256 = extract<55:48>(v2053)
  t257 = extract<47:40>(v2053)
  t258 = extract<39:32>(v2053)
  t259 = extract<31:24>(v2053)
  t260 = extract<23:16>(v2053)
  t261 = extract<15:8>(v2053)
  t262 = extract<63:56>(v2055)
  t263 = extract<55:48>(v2055)
  t264 = extract<47:40>(v2055)
  t265 = extract<39:32>(v2055)
  t266 = extract<31:24>(v2055)
  t267 = extract<23:16>(v2055)
  t268 = extract<15:8>(v2055)
  t269 = extract<63:56>(v2057)
  t270 = extract<55:48>(v2057)
  t271 = extract<47:40>(v2057)
  t272 = extract<39:32>(v2057)
  t273 = extract<31:24>(v2057)
  t274 = extract<23:16>(v2057)
  t275 = extract<15:8>(v2057)
  t276 = extract<63:56>(v2403)
  t277 = extract<55:48>(v2403)
  t278 = extract<47:40>(v2403)
  t279 = extract<39:32>(v2403)
  t280 = extract<31:24>(v2403)
  t281 = extract<23:16>(v2403)
  t282 = extract<15:8>(v2403)
  t283 = extract<63:56>(v2059)
  t284 = extract<55:48>(v2059)
  t285 = extract<47:40>(v2059)
  t286 = extract<39:32>(v2059)
  t287 = extract<31:24>(v2059)
  t288 = extract<23:16>(v2059)
  t289 = extract<15:8>(v2059)
  t290 = extract<63:56>(v2049)
  t291 = extract<55:48>(v2049)
  t292 = extract<47:40>(v2049)
  t293 = extract<39:32>(v2049)
  t294 = extract<31:24>(v2049)
  t295 = extract<23:16>(v2049)
  t296 = extract<15:8>(v2049)
  t297 = extract<63:56>(v2950)
  t298 = extract<55:48>(v2950)
  t299 = extract<47:40>(v2950)
  t300 = extract<39:32>(v2950)
  t301 = extract<31:24>(v2950)
  t302 = extract<23:16>(v2950)
  t303 = extract<15:8>(v2950)
  t304 = extract<63:56>(v3062)
  t305 = extract<55:48>(v3062)
  t306 = extract<47:40>(v3062)
  t307 = extract<39:32>(v3062)
  t308 = extract<31:24>(v3062)
  t309 = extract<23:16>(v3062)
  t310 = extract<15:8>(v3062)
  t311 = extract<63:56>(v3101)
  t312 = extract<55:48>(v3101)
  t313 = extract<47:40>(v3101)
  t314 = extract<39:32>(v3101)
  t315 = extract<31:24>(v3101)
  t316 = extract<23:16>(v3101)
  t317 = extract<15:8>(v3101)
  t318 = extract<63:56>(v3166)
  t319 = extract<55:48>(v3166)
  t320 = extract<47:40>(v3166)
  t321 = extract<39:32>(v3166)
  t322 = extract<31:24>(v3166)
  t323 = extract<23:16>(v3166)
  t324 = extract<15:8>(v3166)
  t325 = extract<63:56>(v3244)
  t326 = extract<55:48>(v3244)
  t327 = extract<47:40>(v3244)
  t328 = extract<39:32>(v3244)
  t329 = extract<31:24>(v3244)
  t330 = extract<23:16>(v3244)
  t331 = extract<15:8>(v3244)
  t332 = extract<63:56>(v3257)
  t333 = extract<55:48>(v3257)
  t334 = extract<47:40>(v3257)
  t335 = extract<39:32>(v3257)
  t336 = extract<31:24>(v3257)
  t337 = extract<23:16>(v3257)
  t338 = extract<15:8>(v3257)
  t339 = extract<63:56>(v3270)
  t340 = extract<55:48>(v3270)
  t341 = extract<47:40>(v3270)
  t342 = extract<39:32>(v3270)
  t343 = extract<31:24>(v3270)
  t344 = extract<23:16>(v3270)
  t345 = extract<15:8>(v3270)
  t346 = (v3380 - 0x1)
  t347 = (0xffffffff + zext<?>(v3415))
  t348 = (v3421 - extract<31:0>(v3406))
  t349 = (v3430 + zext<?>(v3448))
  t350 = (v3579 - v3586)
  t351 = ((v3601 == 1) ? 0x1 : 0x0)
  t352 = extract<31:0>(v3603)
  t353 = extract<63:56>(v3477)
  t354 = extract<55:48>(v3477)
  t355 = extract<47:40>(v3477)
  t356 = extract<39:32>(v3477)
  t357 = extract<31:24>(v3477)
  t358 = extract<23:16>(v3477)
  t359 = extract<15:8>(v3477)
  t360 = extract<63:56>(v3575)
  t361 = extract<55:48>(v3575)
  t362 = extract<47:40>(v3575)
  t363 = extract<39:32>(v3575)
  t364 = extract<31:24>(v3575)
  t365 = extract<23:16>(v3575)
  t366 = extract<15:8>(v3575)
  t367 = (v3674 - v3694)
  t368 = extract<31:0>(v3711)
  t369 = ((v3709 == 1) ? 0x1 : 0x0)
  t370 = (v3713 & extract<31:0>(v3603))
  t371 = (v3782 - v3789)
  t372 = (v3774 & extract<31:0>(v3801))
  t373 = extract<63:56>(v3815)
  t374 = extract<55:48>(v3815)
  t375 = extract<47:40>(v3815)
  t376 = extract<39:32>(v3815)
  t377 = extract<31:24>(v3814)
  t378 = extract<23:16>(v3814)
  t379 = extract<15:8>(v3814)
  t380 = (v3814 | 0x1)
  t381 = extract<31:0>(v4479)
  t382 = (v4486 & 0x1443b63)
  t383 = (v4461 - v4454)
  t384 = extract<31:0>(v4470)
  t385 = (v4505 + zext<?>(v4499))
  t386 = (v4461 - v4517)
  t387 = (v4508 - (v4489 + zext<?>(v4526)))
  t388 = extract<63:56>(v4541)
  t389 = extract<55:48>(v4541)
  t390 = extract<47:40>(v4541)
  t391 = extract<39:32>(v4541)
  t392 = extract<31:24>(v4541)
  t393 = extract<23:16>(v4541)
  t394 = extract<15:8>(v4541)
  t395 = (v4532 + 0x4a21db1)
  t396 = (extract<31:0>(v4479) & 0x70115f)
  t397 = (v4685 - v4454)
  t398 = (extract<31:0>(v4470) + zext<?>(v4702))
  t399 = (v4685 - v4717)
  t400 = (v4708 - (v4692 + zext<?>(v4726)))
  t401 = extract<63:56>(v4572)
  t402 = extract<55:48>(v4572)
  t403 = extract<47:40>(v4572)
  t404 = extract<39:32>(v4572)
  t405 = extract<31:24>(v4572)
  t406 = extract<23:16>(v4572)
  t407 = extract<15:8>(v4572)
  t408 = (v4732 + 0x3808af)
  t409 = extract<63:56>(v4770)
  t410 = extract<55:48>(v4770)
  t411 = extract<47:40>(v4770)
  t412 = extract<39:32>(v4770)
  t413 = extract<31:24>(v4770)
  t414 = extract<23:16>(v4770)
  t415 = extract<15:8>(v4770)
  t416 = concat(0x0, 0x0, 0x0, 0x0, 0x0, 0x0, 0x0, 0x0, v4789, v4790, v4791, v4792, v4793, v4794, v4795, v4796)
  t417 = extract<63:56>(v5276)
  t418 = extract<55:48>(v5276)
  t419 = extract<47:40>(v5276)
  t420 = extract<39:32>(v5276)
  t421 = extract<31:24>(v5276)
  t422 = extract<23:16>(v5276)
  t423 = extract<15:8>(v5276)
  t424 = extract<63:56>(v10213)
  t425 = extract<55:48>(v10213)
  t426 = extract<47:40>(v10213)
  t427 = extract<39:32>(v10213)
  t428 = extract<31:24>(v10213)
  t429 = extract<23:16>(v10213)
  t430 = extract<15:8>(v10213)
  t431 = (v11921 - v11928)
  t432 = (v12016 - v12023)
  t433 = (v12103 - v12110)
  t434 = ((v12118 == 1) ? 0x1 : 0x0)
  t435 = extract<63:56>(v12279)
  t436 = extract<55:48>(v12279)
  t437 = extract<47:40>(v12279)
  t438 = extract<39:32>(v12279)
  t439 = extract<31:24>(v12279)
  t440 = extract<23:16>(v12279)
  t441 = extract<15:8>(v12279)
  t442 = ((((v12031 == 1) ? 0x1 : 0x0) & ((v11936 == 1) ? 0x1 : 0x0)) & ((v12118 == 1) ? 0x1 : 0x0))
  t443 = zext<?>(v12311)
  t444 = extract<63:56>(v12592)
  t445 = extract<55:48>(v12592)
  t446 = extract<47:40>(v12592)
  t447 = extract<39:32>(v12592)
  t448 = extract<31:24>(v12592)
  t449 = extract<23:16>(v12592)
  t450 = extract<15:8>(v12592)
  t451 = ((((v11936 == 1) ? 0x1 : 0x0) & ((v12118 == 1) ? 0x1 : 0x0)) & ((v12031 == 1) ? 0x1 : 0x0))
  t452 = zext<?>(v14485)
  t453 = (extract<31:0>(v14513) & extract<31:0>(v3603))
  t454 = extract<63:56>(v14788)
  t455 = extract<55:48>(v14788)
  t456 = extract<47:40>(v14788)
  t457 = extract<39:32>(v14788)
  t458 = extract<31:24>(v14788)
  t459 = extract<23:16>(v14788)
  t460 = extract<15:8>(v14788)
  t461 = concat(extract<31:0>((v4892 >> 0x60)), extract<31:0>((v4892 >> 0x40)), extract<31:0>((v4892 >> 0x60)), extract<31:0>((v4892 >> 0x40)))
  t462 = extract<63:56>(v15185)
  t463 = extract<55:48>(v15185)
  t464 = extract<47:40>(v15185)
  t465 = extract<39:32>(v15185)
  t466 = extract<31:24>(v15185)
  t467 = extract<23:16>(v15185)
  t468 = extract<15:8>(v15185)
  t469 = extract<63:56>(v15204)
  t470 = extract<55:48>(v15204)
  t471 = extract<47:40>(v15204)
  t472 = extract<39:32>(v15204)
  t473 = extract<31:24>(v15204)
  t474 = extract<23:16>(v15204)
  t475 = extract<15:8>(v15204)
  t476 = extract<63:56>(v15459)
  t477 = extract<55:48>(v15459)
  t478 = extract<47:40>(v15459)
  t479 = extract<39:32>(v15459)
  t480 = extract<31:24>(v15459)
  t481 = extract<23:16>(v15459)
  t482 = extract<15:8>(v15459)
  t483 = extract<63:56>(v21068)
  t484 = extract<55:48>(v21068)
  t485 = extract<47:40>(v21068)
  t486 = extract<39:32>(v21068)
  t487 = extract<31:24>(v21068)
  t488 = extract<23:16>(v21068)
  t489 = extract<15:8>(v21068)
  t490 = extract<63:56>(v21325)
  t491 = extract<55:48>(v21325)
  t492 = extract<47:40>(v21325)
  t493 = extract<39:32>(v21325)
  t494 = extract<31:24>(v21325)
  t495 = extract<23:16>(v21325)
  t496 = extract<15:8>(v21325)
  t497 = extract<63:56>(v21374)
  t498 = extract<55:48>(v21374)
  t499 = extract<47:40>(v21374)
  t500 = extract<39:32>(v21374)
  t501 = extract<31:24>(v21374)
  t502 = extract<23:16>(v21374)
  t503 = extract<15:8>(v21374)
  t504 = extract<63:56>(v22589)
  t505 = extract<55:48>(v22589)
  t506 = extract<47:40>(v22589)
  t507 = extract<39:32>(v22589)
  t508 = extract<31:24>(v22589)
  t509 = extract<23:16>(v22589)
  t510 = extract<15:8>(v22589)
  t511 = extract<63:56>(v22628)
  t512 = extract<55:48>(v22628)
  t513 = extract<47:40>(v22628)
  t514 = extract<39:32>(v22628)
  t515 = extract<31:24>(v22628)
  t516 = extract<23:16>(v22628)
  t517 = extract<15:8>(v22628)
  t518 = extract<63:56>(v22706)
  t519 = extract<55:48>(v22706)
  t520 = extract<47:40>(v22706)
  t521 = extract<39:32>(v22706)
  t522 = extract<31:24>(v22706)
  t523 = extract<23:16>(v22706)
  t524 = extract<15:8>(v22706)
  t525 = extract<63:56>(v22719)
  t526 = extract<55:48>(v22719)
  t527 = extract<47:40>(v22719)
  t528 = extract<39:32>(v22719)
  t529 = extract<31:24>(v22719)
  t530 = extract<23:16>(v22719)
  t531 = extract<15:8>(v22719)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x140fb7e78: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1414530ab: mov rbp, rsp
    rbp = v2770;

    // 0x1414530ae: sub rsp, 0x3c0
    rsp = 0x7fff001fea70;

    // 0x1414530ba: mov rdi, qword ptr [r12 + 0xa8]
    rdi = v2315;

    // 0x1414530c2: mov rdx, qword ptr [r12 + 0x198]
    rdx = v2731;

    // 0x14145310f: mov rax, rdi
    rax = v2794;

    // 0x141453119: mov rcx, rdi
    rcx = v2794;

    // 0x141453133: mov rcx, rdx
    rcx = v2913;

    // 0x141453162: add rdi, qword ptr [r12 + 0x158]
    rdi = t1;

    // 0x141453178: mov rdi, r8
    rdi = v2792;

    // 0x1414531ae: mov r8, qword ptr [r12]
    r8 = v2710;

    // 0x1414531b9: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x1414531dd: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x141453219: mov rax, qword ptr [r12 + 0x88]
    rax = v2058;

    // 0x141453246: mov rax, qword ptr [r12 + 0xc0]
    rax = v2390;

    // 0x141453270: mov rax, qword ptr [r12 + 0xe8]
    rax = v2051;

    // 0x14145327f: mov rax, qword ptr [r12 + 0xf8]
    rax = v2053;

    // 0x14145328e: mov rax, qword ptr [r12 + 0x120]
    rax = v2057;

    // 0x1414532bb: mov r9, qword ptr [r12 + 0x170]
    r9 = v2049;

    // 0x1414532ec: mov r8, rax
    r8 = v3339;

    // 0x1414532ef: mov r12, rax
    r12 = v3339;

    // 0x1414532f8: mov rcx, rbx
    rcx = v3337;

    // 0x1414532fe: mov r10, r9
    r10 = v3309;

    // 0x141453301: neg r10
    r10 = t2;

    // 0x141453304: and r10, r11
    r10 = t3;

    // 0x141453307: mov rax, r11
    rax = v2997;

    // 0x14145330a: mov r11, rbx
    r11 = v3337;

    // 0x14145330d: sub r11, r9
    r11 = t4;

    // 0x141453314: shr r9, 0x25
    r9 = t5;

    // 0x14145331c: adc ebx, -1
    rbx = t6;

    // 0x14145331f: sub ebx, r9d
    rbx = t7;

    // 0x141453322: and r11, rax
    r11 = t8;

    // 0x141453328: adc ebx, 0
    rbx = t9;

    // 0x14145332b: shl rbx, 0x25
    rbx = t10;

    // 0x14145332f: or rbx, r11
    rbx = t11;

    // 0x141453332: mov rax, rbx
    rax = v3470;

    // 0x14145333f: mov r11, rbx
    r11 = v3470;

    // 0x141453342: xor r11, r10
    r11 = t12;

    // 0x141453345: imul r11, r10
    r11 = t13;

    // 0x141453349: mov rcx, r11
    rcx = v3490;

    // 0x14145334c: shr rcx, 0x3c
    rcx = t14;

    // 0x141453350: mov r9, r11
    r9 = v3490;

    // 0x141453353: shr r9, 0x20
    r9 = t15;

    // 0x141453357: shr r9, cl
    r9 = t16;

    // 0x14145335a: xor r9, r11
    r9 = t17;

    // 0x141453367: xor rbx, r11
    rbx = t18;

    // 0x14145336a: imul rbx, r11
    rbx = t19;

    // 0x14145336e: mov rcx, rbx
    rcx = v3535;

    // 0x141453371: shr rcx, 0x3c
    rcx = t20;

    // 0x141453375: mov r14, rbx
    r14 = v3535;

    // 0x141453378: shr r14, 0x20
    r14 = t21;

    // 0x14145337c: shr r14, cl
    r14 = t22;

    // 0x14145337f: imul r9, r10
    r9 = t23;

    // 0x141453383: xor r14, rbx
    r14 = t24;

    // 0x141453386: imul r14, r11
    r14 = t25;

    // 0x14145338a: xor r9, r14
    r9 = t26;

    // 0x14145339c: sete bl
    rbx = t27;

    // 0x1414533b6: mov r10, rax
    r10 = v3477;

    // 0x1414533b9: xor r10, r9
    r10 = t28;

    // 0x1414533bc: imul r10, r9
    r10 = t29;

    // 0x1414533c0: mov rcx, r10
    rcx = v3634;

    // 0x1414533c3: shr rcx, 0x3c
    rcx = t30;

    // 0x1414533c7: mov r11, r10
    r11 = v3634;

    // 0x1414533ca: shr r11, 0x20
    r11 = t31;

    // 0x1414533ce: shr r11, cl
    r11 = t32;

    // 0x1414533d1: xor r11, r10
    r11 = t33;

    // 0x1414533d4: imul r11, r9
    r11 = t34;

    // 0x1414533d8: xor r11, r14
    r11 = t35;

    // 0x1414533db: mov r13, r14
    r13 = v3575;

    // 0x1414533f5: sete r9b
    r9 = t36;

    // 0x1414533f9: mov r14d, r9d
    r14 = t37;

    // 0x14145340d: xor rax, r9
    rax = t38;

    // 0x141453410: imul rax, r9
    rax = t39;

    // 0x141453414: mov rcx, rax
    rcx = v3732;

    // 0x141453417: shr rcx, 0x3c
    rcx = t40;

    // 0x14145341b: mov r11, rax
    r11 = v3732;

    // 0x14145341e: shr r11, 0x20
    r11 = t41;

    // 0x141453422: shr r11, cl
    r11 = t42;

    // 0x141453425: xor r11, rax
    r11 = t43;

    // 0x141453428: imul r11, r9
    r11 = t44;

    // 0x14145342c: mov r9d, r14d
    r9 = t37;

    // 0x14145342f: and r9d, ebx
    r9 = t45;

    // 0x141453432: xor r11, r13
    r11 = t46;

    // 0x141453447: sete al
    rax = t47;

    // 0x141453451: and r9d, eax
    r9 = t48;

    // 0x141453454: imul r8, r9
    r8 = t49;

    // 0x141453458: mov r14, r9
    r14 = v3815;

    // 0x141453462: add r8, rdi
    r8 = t50;

    // 0x141453465: mov r13, r12
    r13 = v3343;

    // 0x14145346f: mov r9, r13
    r9 = v3849;

    // 0x14145348e: mov r10, rax
    r10 = v3873;

    // 0x141453491: xor r10, r8
    r10 = v3875;

    // 0x141453498: mov rcx, r10
    rcx = v3886;

    // 0x14145349f: mov rdi, r10
    rdi = v3886;

    // 0x1414534c7: mov r10, rax
    r10 = v3873;

    // 0x1414534ca: mov r9, rax
    r9 = v3873;

    // 0x1414534cd: xor r9, r8
    r9 = v3936;

    // 0x1414534d4: mov rcx, r9
    rcx = v3949;

    // 0x1414534db: mov rax, r9
    rax = v3949;

    // 0x1414534ef: mov r11, rax
    r11 = v3985;

    // 0x141453520: mov r8, r10
    r8 = v3938;

    // 0x14145352a: xor r8, rdi
    r8 = v4044;

    // 0x141453531: mov rcx, r8
    rcx = v4066;

    // 0x141453538: mov r9, r8
    r9 = v4066;

    // 0x141453581: mov r8, r10
    r8 = v3938;

    // 0x141453584: xor r8, rdi
    r8 = v4172;

    // 0x14145358b: mov rcx, r8
    rcx = v4183;

    // 0x141453592: mov r9, r8
    r9 = v4183;

    // 0x1414535da: mov r12d, r14d
    r12 = t48;

    // 0x1414535dd: or r12d, edi
    r12 = t51;

    // 0x1414535e0: imul rsi, r12
    rsi = t52;

    // 0x1414535e4: add rsi, rdx
    rsi = t53;

    // 0x1414535fc: mov rdx, r13
    rdx = v3849;

    // 0x14145360f: mov r14, qword ptr [rbp - 0x18]
    r14 = v2884;

    // 0x141453623: imul r8, r12
    r8 = t54;

    // 0x141453627: add rdx, r8
    rdx = t55;

    // 0x141453634: mov rax, qword ptr [rbp - 0xc8]
    rax = v3101;

    // 0x14145363b: and rdi, rax
    rdi = t56;

    // 0x14145363e: add rdi, rdi
    rdi = t57;

    // 0x14145364b: add r10, rax
    r10 = t58;

    // 0x14145364e: mov r11, r10
    r11 = v4413;

    // 0x141453651: sub r10, rdi
    r10 = t59;

    // 0x141453660: mov r8, rax
    r8 = v4394;

    // 0x14145366d: and r8, r15
    r8 = t60;

    // 0x141453670: and r11, r15
    r11 = t61;

    // 0x141453673: mov rcx, rax
    rcx = v4394;

    // 0x141453676: shr rcx, 0x25
    rcx = t62;

    // 0x14145367a: mov rdi, rax
    rdi = v4394;

    // 0x14145367d: shr rdi, 0x24
    rdi = t63;

    // 0x141453681: mov ebx, edi
    rbx = t64;

    // 0x141453683: and ebx, 0x1443b63
    rbx = t65;

    // 0x14145368c: mov r9d, ecx
    r9 = t66;

    // 0x14145368f: adc r9d, 0
    r9 = t67;

    // 0x141453693: and r10, r15
    r10 = t68;

    // 0x141453699: sbb r9d, ebx
    r9 = t69;

    // 0x14145369c: mov rax, qword ptr [rbp - 0x260]
    rax = v3257;

    // 0x1414536ae: add r9d, 0x4a21db1
    r9 = t70;

    // 0x1414536b5: shl r9, 0x25
    r9 = t71;

    // 0x1414536b9: or r9, r10
    r9 = t72;

    // 0x1414536c6: mov rbx, qword ptr [rbp - 0x10]
    rbx = v2796;

    // 0x1414536ed: imul r11, r12
    r11 = t73;

    // 0x1414536f1: add rax, r11
    rax = t74;

    // 0x1414536fe: mov r15, qword ptr [rbp - 0xc8]
    r15 = v3101;

    // 0x141453705: and rsi, r15
    rsi = t75;

    // 0x141453708: add rsi, rsi
    rsi = t76;

    // 0x141453715: add r10, r15
    r10 = t77;

    // 0x141453718: mov r11, r10
    r11 = v4659;

    // 0x14145371b: sub r10, rsi
    r10 = t78;

    // 0x14145371e: mov r14, qword ptr [rbp - 0x20]
    r14 = v2856;

    // 0x141453730: and r11, r15
    r11 = t79;

    // 0x141453733: and edi, 0x70115f
    rdi = t80;

    // 0x14145373c: adc ecx, 0
    rcx = t81;

    // 0x14145373f: and r10, r15
    r10 = t82;

    // 0x141453745: sbb ecx, edi
    rcx = t83;

    // 0x141453752: add ecx, 0x3808af
    rcx = t84;

    // 0x141453758: shl rcx, 0x25
    rcx = t85;

    // 0x14145375c: or rcx, r10
    rcx = t86;

    // 0x14145376a: mov rcx, rsi
    rcx = v4741;

    // 0x141453777: mov r11, rbx
    r11 = v4581;

    // 0x141453784: mov rax, r10
    rax = v4812;

    // 0x141453787: mov r8, qword ptr [rbp - 0x268]
    r8 = v3205;

    // 0x141453791: mov rsi, rax
    rsi = v4818;

    // 0x1414537a4: mov rsi, r8
    rsi = v4816;

    // 0x1414537a7: mov r9, r8
    r9 = v4816;

    // 0x1414537bd: imul rdi, r12
    rdi = t87;

    // 0x1414537c1: add rdx, rdi
    rdx = t88;

    // 0x1414537c8: movdqu xmm0, xmmword ptr [rdx + rcx]
    zmm0 = t89;

    // 0x1414537da: mov rdx, rax
    rdx = v4818;

    // 0x1414537fa: mov rdx, r9
    rdx = v4848;

    // 0x1414537fd: mov r13, qword ptr [rbp - 0xa0]
    r13 = v2794;

    // 0x14145381a: imul rdi, r12
    rdi = t90;

    // 0x14145381e: add r9, rdi
    r9 = t91;

    // 0x141453828: add r8, r9
    r8 = v4987;

    // 0x141453835: movdqu xmm2, xmmword ptr [rsi + r8]
    zmm2 = 0x0;

    // 0x14145384b: mov rdi, rcx
    rdi = v5016;

    // 0x14145386c: add rsi, r8
    rsi = v5059;

    // 0x141453890: mov rdi, rcx
    rdi = v5016;

    // 0x1414538aa: add rsi, r8
    rsi = v5123;

    // 0x1414538db: imul rdi, r12
    rdi = t92;

    // 0x1414538ff: add rcx, rdi
    rcx = t93;

    // 0x141453909: add rax, rcx
    rax = v5232;

    // 0x141453916: movdqu xmm3, xmmword ptr [rcx + rax]
    zmm3 = 0x0;

    // 0x14145391b: pshufd xmm4, xmm2, 0xee
    zmm4 = 0x0;

    // 0x141453920: pshufd xmm5, xmm3, 0xee
    zmm5 = 0x0;

    // 0x141453936: sub r10, qword ptr [rbp - 0x98]
    r10 = t94;

    // 0x141453957: mov rcx, r8
    rcx = v5316;

    // 0x141453968: mov rsi, r9
    rsi = v5336;

    // 0x141453979: mov rax, r8
    rax = v5316;

    // 0x141453980: mov rdi, r9
    rdi = v5336;

    // 0x14145399c: mov rcx, r8
    rcx = v5316;

    // 0x1414539ac: mov rdx, rcx
    rdx = v5469;

    // 0x1414539af: mov r11, rcx
    r11 = v5469;

    // 0x1414539b6: mov rcx, r9
    rcx = v5336;

    // 0x1414539c9: mov rcx, r14
    rcx = v5502;

    // 0x1414539ee: mov rax, r8
    rax = v5316;

    // 0x1414539f9: mov rax, r11
    rax = v5473;

    // 0x141453a00: mov rdx, r9
    rdx = v5336;

    // 0x141453a0e: mov rdx, r14
    rdx = v5502;

    // 0x141453a42: mov rdx, r14
    rdx = v5502;

    // 0x141453a49: mov rcx, r11
    rcx = v5473;

    // 0x141453a6d: mov rdx, r9
    rdx = v5336;

    // 0x141453a7d: mov rdx, r8
    rdx = v5316;

    // 0x141453a90: mov rdx, r9
    rdx = v5336;

    // 0x141453a93: mov r10, r9
    r10 = v5336;

    // 0x141453aa1: mov rdx, r14
    rdx = v5502;

    // 0x141453aa8: mov rsi, r8
    rsi = v5316;

    // 0x141453aab: mov r9, r8
    r9 = v5316;

    // 0x141453ab9: mov rsi, r11
    rsi = v5473;

    // 0x141453afb: mov rdi, rcx
    rdi = v5988;

    // 0x141453b68: mov rsi, r12
    rsi = v6021;

    // 0x141453b79: mov rdx, rsi
    rdx = v6184;

    // 0x141453b7c: mov r8, rsi
    r8 = v6184;

    // 0x141453b7f: xor rdx, rax
    rdx = v6191;

    // 0x141453b86: mov rcx, rdx
    rcx = v6204;

    // 0x141453b8d: mov rsi, rdx
    rsi = v6204;

    // 0x141453b9e: mov rdi, rsi
    rdi = v6240;

    // 0x141453bab: mov rdx, r8
    rdx = v6195;

    // 0x141453bae: mov rbx, r8
    rbx = v6195;

    // 0x141453bb1: xor rdx, rax
    rdx = v6246;

    // 0x141453bb8: mov rcx, rdx
    rcx = v6259;

    // 0x141453bbf: mov rsi, rdx
    rsi = v6259;

    // 0x141453bd3: mov r8, rdi
    r8 = v6244;

    // 0x141453bf9: mov rsi, rbx
    rsi = v6250;

    // 0x141453c03: xor rsi, rax
    rsi = v6337;

    // 0x141453c0a: mov rcx, rsi
    rcx = v6359;

    // 0x141453c11: mov rdi, rsi
    rdi = v6359;

    // 0x141453c45: or rax, rdx
    rax = v6317;

    // 0x141453c52: mov rsi, rbx
    rsi = v6250;

    // 0x141453c55: xor rsi, rdx
    rsi = v6453;

    // 0x141453c5c: mov rcx, rsi
    rcx = v6464;

    // 0x141453c63: mov rdi, rsi
    rdi = v6464;

    // 0x141453c92: or rcx, rax
    rcx = v6446;

    // 0x141453c9b: mov r12, r9
    r12 = v5863;

    // 0x141453cb0: mov rdi, r10
    rdi = v5832;

    // 0x141453cba: mov r9, r14
    r9 = v5502;

    // 0x141453cd4: mov r14, r11
    r14 = v5473;

    // 0x141453d44: mov rax, rdi
    rax = v6590;

    // 0x141453d52: mov rax, r9
    rax = v6601;

    // 0x141453d59: mov rdx, r12
    rdx = v6563;

    // 0x141453d67: mov rdx, r14
    rdx = v6646;

    // 0x141453dfd: mov rcx, r9
    rcx = v6601;

    // 0x141453e0b: mov rdx, r14
    rdx = v6646;

    // 0x141453e2e: mov r13, rdi
    r13 = v6590;

    // 0x141453e35: mov r8, r12
    r8 = v6563;

    // 0x141453e8b: mov rdx, qword ptr [rbp - 0x28]
    rdx = v5451;

    // 0x141453e8f: mov rax, qword ptr [rbp - 0xb8]
    rax = v5484;

    // 0x141453e9b: mov rax, rcx
    rax = v7437;

    // 0x141453ea2: or r11, rax
    r11 = v7441;

    // 0x141453ea5: mov rax, rdx
    rax = v7425;

    // 0x141453eae: mov rdx, qword ptr [rbp - 0x1d8]
    rdx = v5598;

    // 0x141453ee5: or r11, rax
    r11 = v7545;

    // 0x141453ef4: mov rax, rdx
    rax = v7578;

    // 0x141453f08: or r11, rax
    r11 = v7582;

    // 0x141453f4e: or r11, rax
    r11 = v7691;

    // 0x141453f51: mov rbx, qword ptr [rbp - 0x18]
    rbx = v5141;

    // 0x141453f57: mov r9, qword ptr [rbp - 0x248]
    r9 = v5077;

    // 0x141453f64: mov rax, rsi
    rax = v7728;

    // 0x141453f78: or r11, rax
    r11 = v7732;

    // 0x141453f8a: mov r10, r9
    r10 = v7718;

    // 0x141453fc3: or r11, rax
    r11 = v7863;

    // 0x141453fcd: mov rax, rdx
    rax = v7894;

    // 0x141453fe1: or r11, rax
    r11 = v7898;

    // 0x141454023: or r11, rax
    r11 = v8007;

    // 0x141454030: mov rdi, r11
    rdi = v8023;

    // 0x141454033: xor rdi, rdx
    rdi = v8030;

    // 0x14145403a: mov rcx, rdi
    rcx = v8041;

    // 0x141454041: mov rax, rdi
    rax = v8041;

    // 0x141454055: mov r8, r11
    r8 = v8023;

    // 0x141454058: xor r8, rsi
    r8 = v8070;

    // 0x14145405f: mov rcx, r8
    rcx = v8081;

    // 0x141454066: mov r9, r8
    r9 = v8081;

    // 0x1414540a7: mov rdi, qword ptr [rbp - 0x100]
    rdi = v6601;

    // 0x1414540ae: mov rax, rdi
    rax = v8196;

    // 0x1414540ba: mov r8, qword ptr [rbp - 0x110]
    r8 = v6646;

    // 0x1414540c1: mov rsi, r8
    rsi = v8216;

    // 0x1414540d2: mov rcx, rdi
    rcx = v8196;

    // 0x1414540d5: mov r14, rdi
    r14 = v8196;

    // 0x1414540dc: mov rdi, r8
    rdi = v8216;

    // 0x14145412e: mov rax, qword ptr [rbp - 0xb0]
    rax = v6885;

    // 0x1414541c3: mov rdx, qword ptr [rbp - 0x108]
    rdx = v6590;

    // 0x1414541cc: mov rdi, qword ptr [rbp - 0x118]
    rdi = v6563;

    // 0x14145423b: mov rdx, rax
    rdx = v8854;

    // 0x141454249: or r9, rdx
    r9 = v8869;

    // 0x14145428c: or r9, rcx
    r9 = v8987;

    // 0x14145428f: mov rdi, r8
    rdi = v8216;

    // 0x1414542a4: mov rdx, rax
    rdx = v9040;

    // 0x1414542a7: mov r8, rax
    r8 = v9040;

    // 0x1414542c2: or r9, rdx
    r9 = v9057;

    // 0x14145430b: or r9, rcx
    r9 = v9186;

    // 0x14145430e: mov rdx, qword ptr [rbp - 0x88]
    rdx = v5797;

    // 0x141454315: mov rax, qword ptr [rbp - 0xc0]
    rax = v5770;

    // 0x141454321: mov rcx, rax
    rcx = v9221;

    // 0x141454335: or r9, rcx
    r9 = v9225;

    // 0x141454338: mov rcx, rdx
    rcx = v9209;

    // 0x141454343: mov rdx, rcx
    rdx = v9258;

    // 0x141454346: mov rcx, qword ptr [rbp - 0x90]
    rcx = v5834;

    // 0x14145437f: or r9, rcx
    r9 = v9349;

    // 0x141454392: mov rdx, rax
    rdx = v9389;

    // 0x141454395: mov rdi, rax
    rdi = v9389;

    // 0x1414543b0: or r9, rdx
    r9 = v9406;

    // 0x1414543e9: or r9, rcx
    r9 = v9535;

    // 0x1414543f6: mov rsi, r9
    rsi = v9542;

    // 0x1414543f9: xor rsi, rdx
    rsi = v9549;

    // 0x141454400: mov rcx, rsi
    rcx = v9560;

    // 0x141454407: mov rax, rsi
    rax = v9560;

    // 0x14145441b: mov r8, r9
    r8 = v9542;

    // 0x14145441e: xor r8, rdi
    r8 = v9589;

    // 0x141454425: mov rcx, r8
    rcx = v9600;

    // 0x14145442c: mov r10, r8
    r10 = v9600;

    // 0x141454433: shr r10, cl
    r10 = v9615;

    // 0x141454447: mov r14, rax
    r14 = v9636;

    // 0x141454482: mov rsi, r11
    rsi = v8023;

    // 0x141454485: xor rsi, rdx
    rsi = v9717;

    // 0x14145448c: mov rcx, rsi
    rcx = v9728;

    // 0x141454493: mov rdi, rsi
    rdi = v9728;

    // 0x1414544a4: mov r8, qword ptr [rbp - 0x28]
    r8 = v8128;

    // 0x1414544da: mov rsi, r9
    rsi = v9542;

    // 0x1414544dd: xor rsi, rdx
    rsi = v9827;

    // 0x1414544e4: mov rcx, rsi
    rcx = v9838;

    // 0x1414544eb: mov rdi, rsi
    rdi = v9838;

    // 0x141454530: mov rsi, r9
    rsi = v9542;

    // 0x141454533: xor rsi, rdx
    rsi = v9933;

    // 0x14145453a: mov rcx, rsi
    rcx = v9944;

    // 0x141454541: mov rdi, rsi
    rdi = v9944;

    // 0x141454586: mov rsi, r11
    rsi = v8023;

    // 0x141454589: xor rsi, rdx
    rsi = v10039;

    // 0x141454590: mov rcx, rsi
    rcx = v10050;

    // 0x141454597: mov rdi, rsi
    rdi = v10050;

    // 0x14145459e: shr rdi, cl
    rdi = v10065;

    // 0x1414545f1: mov r15, qword ptr [rbp - 0x68]
    r15 = v5276;

    // 0x1414545f5: mov r8, qword ptr [rbp - 0x60]
    r8 = v5297;

    // 0x1414545f9: lea rcx, [r8 + r15]
    rcx = t95;

    // 0x1414545fd: imul rcx, r13
    rcx = v10203;

    // 0x141454601: mov rax, qword ptr [rbp - 0x98]
    rax = v3270;

    // 0x14145460f: sub rdx, rax
    rdx = t96;

    // 0x141454619: add r8, rdx
    r8 = t97;

    // 0x14145461c: sub r8, rcx
    r8 = t98;

    // 0x14145461f: mov rdx, qword ptr [rbp - 0x70]
    rdx = v5258;

    // 0x141454623: add rdx, rax
    rdx = t99;

    // 0x141454626: add rdx, rcx
    rdx = t100;

    // 0x141454629: mov rdi, qword ptr [rbp - 0x20]
    rdi = v2856;

    // 0x141454631: add rdx, r8
    rdx = v10258;

    // 0x14145464c: mov r14, qword ptr [rbp - 0x10]
    r14 = v2796;

    // 0x141454660: mov r10, qword ptr [rbp - 0xe8]
    r10 = v3849;

    // 0x14145466b: imul rdx, r13
    rdx = v10307;

    // 0x14145466f: mov rbx, qword ptr [rbp - 0x140]
    rbx = v5016;

    // 0x14145467c: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v2794;

    // 0x14145468d: add rax, rcx
    rax = v10341;

    // 0x1414546b1: mov rdx, r10
    rdx = v10305;

    // 0x1414546ba: imul rdx, r13
    rdx = v10393;

    // 0x1414546cb: add rax, rcx
    rax = v10429;

    // 0x1414546df: mov rsi, r12
    rsi = v10282;

    // 0x1414546e2: xor rsi, rdi
    rsi = v10460;

    // 0x1414546e9: mov rcx, rsi
    rcx = v10471;

    // 0x1414546f0: mov rdx, rsi
    rdx = v10471;

    // 0x141454707: mov r10, r12
    r10 = v10282;

    // 0x14145470a: mov rbx, r12
    rbx = v10282;

    // 0x14145470d: xor r10, r8
    r10 = v10507;

    // 0x141454714: mov rcx, r10
    rcx = v10520;

    // 0x14145471b: mov rsi, r10
    rsi = v10520;

    // 0x141454730: mov rax, r14
    rax = v10286;

    // 0x14145475e: mov r12, rcx
    r12 = v10592;

    // 0x141454761: add r15, r8
    r15 = t101;

    // 0x141454764: mov r14, r15
    r14 = v10611;

    // 0x141454785: mov r10, rbx
    r10 = v10511;

    // 0x141454788: xor r10, rdx
    r10 = v10641;

    // 0x14145478f: mov rcx, r10
    rcx = v10652;

    // 0x141454796: mov r15, r10
    r15 = v10652;

    // 0x1414547bd: or rcx, rdi
    rcx = v10630;

    // 0x1414547cd: mov r10, rbx
    r10 = v10511;

    // 0x1414547d7: xor r10, rdi
    r10 = v10728;

    // 0x1414547de: mov rcx, r10
    rcx = v10750;

    // 0x1414547e5: mov r15, r10
    r15 = v10750;

    // 0x141454814: mov rcx, r13
    rcx = v10192;

    // 0x141454821: imul rcx, r14
    rcx = v10619;

    // 0x141454825: add r8, qword ptr [rbp - 0xb8]
    r8 = t102;

    // 0x14145482c: sub r8, rcx
    r8 = t103;

    // 0x14145482f: add r12, qword ptr [rbp - 0x98]
    r12 = t104;

    // 0x141454836: add r12, rcx
    r12 = t105;

    // 0x141454839: mov r14, r12
    r14 = v10870;

    // 0x141454846: xor rbx, rdx
    rbx = v10880;

    // 0x14145484d: mov rcx, rbx
    rcx = v10889;

    // 0x141454854: mov r10, rbx
    r10 = v10889;

    // 0x141454863: add r14, r8
    r14 = v10878;

    // 0x141454877: mov r8, qword ptr [rbp - 0x18]
    r8 = v5141;

    // 0x14145487b: mov rdi, r8
    rdi = v10943;

    // 0x14145487e: xor rdi, rdx
    rdi = v10941;

    // 0x141454885: mov rcx, rdi
    rcx = v10954;

    // 0x14145488c: mov r15, rdi
    r15 = v10954;

    // 0x1414548b1: mov rsi, r8
    rsi = v10943;

    // 0x1414548b4: xor rsi, rdx
    rsi = v11012;

    // 0x1414548bb: mov rcx, rsi
    rcx = v11023;

    // 0x1414548c2: mov rdi, rsi
    rdi = v11023;

    // 0x1414548e3: mov rbx, rcx
    rbx = v11072;

    // 0x1414548f7: mov rsi, r8
    rsi = v10943;

    // 0x1414548fa: xor rsi, rdx
    rsi = v11092;

    // 0x141454901: mov rcx, rsi
    rcx = v11103;

    // 0x141454908: mov rdi, rsi
    rdi = v11103;

    // 0x14145493d: imul rdx, rax
    rdx = v11172;

    // 0x141454954: mov rax, r8
    rax = v10943;

    // 0x141454957: xor rax, rsi
    rax = v11200;

    // 0x14145495e: mov rcx, rax
    rcx = v11211;

    // 0x141454965: mov r10, rax
    r10 = v11211;

    // 0x14145499d: xor r8, rax
    r8 = v11287;

    // 0x1414549a4: mov rcx, r8
    rcx = v11296;

    // 0x1414549ab: mov r10, r8
    r10 = v11296;

    // 0x1414549ed: xor r11, r10
    r11 = v11394;

    // 0x1414549f4: mov rcx, r11
    rcx = v11403;

    // 0x1414549fb: mov rdi, r11
    rdi = v11403;

    // 0x141454a05: add r15, rdx
    r15 = v11180;

    // 0x141454a12: mov rsi, qword ptr [rbp - 0x1c8]
    rsi = v6250;

    // 0x141454a19: xor rsi, rax
    rsi = v11440;

    // 0x141454a20: mov rcx, rsi
    rcx = v11451;

    // 0x141454a27: mov rdx, rsi
    rdx = v11451;

    // 0x141454a50: xor r9, rax
    r9 = v11509;

    // 0x141454a57: mov rcx, r9
    rcx = v11518;

    // 0x141454a5e: mov rsi, r9
    rsi = v11518;

    // 0x141454a8d: mov rcx, rsi
    rcx = v11588;

    // 0x141454aa7: imul r8, r13
    r8 = v11619;

    // 0x141454ab5: mov r9, qword ptr [rbp - 0xd0]
    r9 = v3938;

    // 0x141454abc: xor r9, rdi
    r9 = v11642;

    // 0x141454ac3: mov rcx, r9
    rcx = v11653;

    // 0x141454aca: mov rsi, r9
    rsi = v11653;

    // 0x141454af6: mov rcx, qword ptr [rbp - 0x10]
    rcx = v2796;

    // 0x141454afc: mov rbx, qword ptr [rbp - 0x20]
    rbx = v2856;

    // 0x141454b0a: mov r9, rsi
    r9 = v11711;

    // 0x141454b13: sub r9, rdx
    r9 = v11767;

    // 0x141454b20: mov rax, qword ptr [rbp - 0x1c0]
    rax = v3166;

    // 0x141454b27: mov r12, rax
    r12 = v11785;

    // 0x141454b2a: xor r12, r11
    r12 = t106;

    // 0x141454b2d: imul r12, r11
    r12 = t107;

    // 0x141454b31: mov rcx, r12
    rcx = v11796;

    // 0x141454b34: shr rcx, 0x3c
    rcx = t108;

    // 0x141454b38: mov rdi, r12
    rdi = v11796;

    // 0x141454b3b: shr rdi, 0x20
    rdi = t109;

    // 0x141454b3f: shr rdi, cl
    rdi = t110;

    // 0x141454b4f: xor rdi, r12
    rdi = t111;

    // 0x141454b52: imul rdi, r11
    rdi = t112;

    // 0x141454b60: mov r11, rax
    r11 = v11785;

    // 0x141454b63: xor r11, r9
    r11 = t113;

    // 0x141454b66: imul r11, r9
    r11 = t114;

    // 0x141454b6a: mov rcx, r11
    rcx = v11857;

    // 0x141454b6d: shr rcx, 0x3c
    rcx = t115;

    // 0x141454b71: mov r12, r11
    r12 = v11857;

    // 0x141454b74: shr r12, 0x20
    r12 = t116;

    // 0x141454b78: shr r12, cl
    r12 = t117;

    // 0x141454b7b: xor r12, r11
    r12 = t118;

    // 0x141454b7e: imul r12, r9
    r12 = t119;

    // 0x141454b82: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v4280;

    // 0x141454b96: xor rdi, r12
    rdi = t120;

    // 0x141454bb4: mov r9, rax
    r9 = v11785;

    // 0x141454bb7: xor r9, rdi
    r9 = t121;

    // 0x141454bba: imul r9, rdi
    r9 = t122;

    // 0x141454bbe: mov rcx, r9
    rcx = v11953;

    // 0x141454bc1: shr rcx, 0x3c
    rcx = t123;

    // 0x141454bc5: mov r11, r9
    r11 = v11953;

    // 0x141454bc8: shr r11, 0x20
    r11 = t124;

    // 0x141454bcc: shr r11, cl
    r11 = t125;

    // 0x141454bd9: mov rsi, qword ptr [rbp - 0x150]
    rsi = v10353;

    // 0x141454be4: xor r11, r9
    r11 = t126;

    // 0x141454be7: imul r11, rdi
    r11 = t127;

    // 0x141454beb: xor r11, r12
    r11 = t128;

    // 0x141454bfb: sete r13b
    r13 = t129;

    // 0x141454c10: mov r9, rax
    r9 = v11785;

    // 0x141454c13: xor r9, rdi
    r9 = t130;

    // 0x141454c16: imul r9, rdi
    r9 = t131;

    // 0x141454c1a: mov rcx, r9
    rcx = v12050;

    // 0x141454c1d: shr rcx, 0x3c
    rcx = t132;

    // 0x141454c21: mov r11, r9
    r11 = v12050;

    // 0x141454c24: shr r11, 0x20
    r11 = t133;

    // 0x141454c28: shr r11, cl
    r11 = t134;

    // 0x141454c35: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v10441;

    // 0x141454c42: xor r11, r9
    r11 = t135;

    // 0x141454c45: imul r11, rdi
    r11 = t136;

    // 0x141454c49: xor r11, r12
    r11 = t137;

    // 0x141454c59: sete sil
    rsi = t138;

    // 0x141454c6b: xor rax, r11
    rax = t139;

    // 0x141454c6e: imul rax, r11
    rax = t140;

    // 0x141454c72: mov rcx, rax
    rcx = v12135;

    // 0x141454c75: shr rcx, 0x3c
    rcx = t141;

    // 0x141454c79: mov r9, rax
    r9 = v12135;

    // 0x141454c7c: shr r9, 0x20
    r9 = t142;

    // 0x141454c80: shr r9, cl
    r9 = t143;

    // 0x141454c92: xor r9, rax
    r9 = t144;

    // 0x141454c95: imul r9, r11
    r9 = t145;

    // 0x141454c99: xor r9, r12
    r9 = t146;

    // 0x141454c9c: sub r9, r15
    r9 = t147;

    // 0x141454c9f: sub r9, r8
    r9 = t148;

    // 0x141454ca2: sub r9, rdx
    r9 = v12194;

    // 0x141454ca5: sub r9, r10
    r9 = v12202;

    // 0x141454cb2: mov rbx, qword ptr [rbp - 0x258]
    rbx = v3477;

    // 0x141454cb9: xor rbx, r11
    rbx = t149;

    // 0x141454cbc: imul rbx, r11
    rbx = t150;

    // 0x141454cc0: mov rcx, rbx
    rcx = v12229;

    // 0x141454cc3: shr rcx, 0x3c
    rcx = t151;

    // 0x141454cc7: mov r14, rbx
    r14 = v12229;

    // 0x141454cca: shr r14, 0x20
    r14 = t152;

    // 0x141454cce: shr r14, cl
    r14 = t153;

    // 0x141454cdb: add rcx, r9
    rcx = t154;

    // 0x141454cde: xor r14, rbx
    r14 = t155;

    // 0x141454ce1: imul r14, r11
    r14 = t156;

    // 0x141454ce5: xor r14, qword ptr [rbp - 0x130]
    r14 = t157;

    // 0x141454cf3: and r13b, byte ptr [rbp - 0x50]
    r13 = t158;

    // 0x141454cf7: and r13b, sil
    r13 = t159;

    // 0x141454cfa: movzx r9d, r13b
    r9 = t160;

    // 0x141454cfe: mov rsi, qword ptr [rbp - 0x20]
    rsi = v2856;

    // 0x141454d09: mov rbx, r9
    rbx = v12317;

    // 0x141454d10: mov r9, r14
    r9 = v12279;

    // 0x141454d13: sub r9, r15
    r9 = t161;

    // 0x141454d16: sub r9, r8
    r9 = t162;

    // 0x141454d19: sub r9, rdx
    r9 = v12351;

    // 0x141454d1c: sub r9, r10
    r9 = v12359;

    // 0x141454d1f: sub r9, rcx
    r9 = v12367;

    // 0x141454d2c: add r11, r9
    r11 = t163;

    // 0x141454d39: add r15, rdx
    r15 = v12401;

    // 0x141454d3c: add r15, r10
    r15 = v12409;

    // 0x141454d3f: add r15, rcx
    r15 = v12417;

    // 0x141454d4f: mov rax, qword ptr [rbp - 0xf0]
    rax = v3815;

    // 0x141454d5c: mov r9, rax
    r9 = v12445;

    // 0x141454d66: add rcx, r11
    rcx = v12435;

    // 0x141454d8c: add rcx, qword ptr [rbp - 0x120]
    rcx = t164;

    // 0x141454d93: mov rsi, qword ptr [rbp - 0x298]
    rsi = v11267;

    // 0x141454da1: or rbx, qword ptr [rbp - 0x18]
    rbx = v11735;

    // 0x141454db7: or rbx, r9
    rbx = v12456;

    // 0x141454dba: or rbx, qword ptr [rbp - 0xa8]
    rbx = v11899;

    // 0x141454dc8: mov rsi, rbx
    rsi = v12554;

    // 0x141454dcb: or rsi, qword ptr [rbp - 0xe0]
    rsi = v10192;

    // 0x141454dd5: imul rsi, rcx
    rsi = v12500;

    // 0x141454dd9: add rsi, rax
    rsi = t165;

    // 0x141454de3: mov rax, qword ptr [rbp - 0x160]
    rax = v7850;

    // 0x141454e00: mov rsi, rax
    rsi = v12628;

    // 0x141454e03: mov r9, rax
    r9 = v12628;

    // 0x141454e06: xor rsi, rdx
    rsi = v12630;

    // 0x141454e0d: mov rcx, rsi
    rcx = v12643;

    // 0x141454e14: mov rax, rsi
    rax = v12643;

    // 0x141454e2b: mov r8, r9
    r8 = v12634;

    // 0x141454e2e: xor r8, rdi
    r8 = v12679;

    // 0x141454e35: mov rcx, r8
    rcx = v12690;

    // 0x141454e3c: mov rsi, r8
    rsi = v12690;

    // 0x141454e5e: mov rdi, r9
    rdi = v12634;

    // 0x141454e68: xor rdi, rdx
    rdi = v12741;

    // 0x141454e6f: mov rcx, rdi
    rcx = v12763;

    // 0x141454e76: mov r8, rdi
    r8 = v12763;

    // 0x141454ea4: or rdx, rcx
    rdx = v12794;

    // 0x141454eb1: mov rdi, r9
    rdi = v12634;

    // 0x141454eb4: xor rdi, rsi
    rdi = v12835;

    // 0x141454ebb: mov rcx, rdi
    rcx = v12846;

    // 0x141454ec2: mov r8, rdi
    r8 = v12846;

    // 0x141454ee3: or rax, rdx
    rax = v12828;

    // 0x141454ee9: mov rcx, qword ptr [rbp - 0x78]
    rcx = v8974;

    // 0x141454f00: mov r8, rdx
    r8 = v12928;

    // 0x141454f03: xor r8, rdi
    r8 = v12930;

    // 0x141454f0a: mov rcx, r8
    rcx = v12941;

    // 0x141454f11: mov rsi, r8
    rsi = v12941;

    // 0x141454f28: mov r9, rdx
    r9 = v12928;

    // 0x141454f2b: xor r9, r10
    r9 = v12977;

    // 0x141454f32: mov rcx, r9
    rcx = v12988;

    // 0x141454f39: mov r8, r9
    r8 = v12988;

    // 0x141454f5b: mov r9, rdx
    r9 = v12928;

    // 0x141454f5e: xor r9, rdi
    r9 = v13039;

    // 0x141454f65: mov rcx, r9
    rcx = v13050;

    // 0x141454f6c: mov r10, r9
    r10 = v13050;

    // 0x141454f9a: or rdi, rcx
    rdi = v13081;

    // 0x141454fa7: xor rdx, r8
    rdx = v13122;

    // 0x141454fae: mov rcx, rdx
    rcx = v13131;

    // 0x141454fb5: mov r9, rdx
    r9 = v13131;

    // 0x141454fda: or rcx, rdi
    rcx = v13115;

    // 0x141455000: mov r8, rcx
    r8 = v13235;

    // 0x141455003: mov r9, rcx
    r9 = v13235;

    // 0x141455006: xor r8, rdi
    r8 = v13237;

    // 0x14145500d: mov rcx, r8
    rcx = v13250;

    // 0x141455014: mov rdx, r8
    rdx = v13250;

    // 0x141455036: mov rdi, r9
    rdi = v13241;

    // 0x141455039: xor rdi, rsi
    rdi = v13300;

    // 0x141455040: mov rcx, rdi
    rcx = v13311;

    // 0x141455047: mov rax, rdi
    rax = v13311;

    // 0x141455065: mov rdi, r9
    rdi = v13241;

    // 0x14145506f: xor rdi, rsi
    rdi = v13358;

    // 0x141455076: mov rcx, rdi
    rcx = v13380;

    // 0x14145507d: mov r8, rdi
    r8 = v13380;

    // 0x1414550ab: or rsi, rcx
    rsi = v13411;

    // 0x1414550b8: mov rdi, r9
    rdi = v13241;

    // 0x1414550bb: xor rdi, rdx
    rdi = v13452;

    // 0x1414550c2: mov rcx, rdi
    rcx = v13463;

    // 0x1414550c9: mov r8, rdi
    r8 = v13463;

    // 0x1414550d0: shr r8, cl
    r8 = v13478;

    // 0x1414550ec: or rax, rsi
    rax = v13445;

    // 0x1414550f2: mov rax, qword ptr [rbp - 0x88]
    rax = v9522;

    // 0x141455114: mov r8, rax
    r8 = v13561;

    // 0x141455117: xor r8, rdi
    r8 = v13563;

    // 0x14145511e: mov rcx, r8
    rcx = v13574;

    // 0x141455125: mov rsi, r8
    rsi = v13574;

    // 0x141455146: mov r8, rax
    r8 = v13561;

    // 0x141455149: xor r8, rdi
    r8 = v13629;

    // 0x141455150: mov rcx, r8
    rcx = v13640;

    // 0x141455157: mov rdx, r8
    rdx = v13640;

    // 0x141455175: mov r9, rax
    r9 = v13561;

    // 0x141455178: xor r9, r8
    r9 = v13687;

    // 0x14145517f: mov rcx, r9
    rcx = v13698;

    // 0x141455186: mov rdi, r9
    rdi = v13698;

    // 0x1414551b1: xor rax, rsi
    rax = v13754;

    // 0x1414551b8: mov rcx, rax
    rcx = v13763;

    // 0x1414551bf: mov r8, rax
    r8 = v13763;

    // 0x1414551d6: or rcx, r10
    rcx = v13729;

    // 0x1414551f2: or rax, rcx
    rax = v13801;

    // 0x141455245: mov rax, r14
    rax = v13934;

    // 0x14145524b: mov rsi, rax
    rsi = v13945;

    // 0x141455272: or rcx, qword ptr [rbp - 0xe8]
    rcx = v11325;

    // 0x141455280: mov rax, r14
    rax = v13934;

    // 0x141455286: mov r9, rax
    r9 = v14016;

    // 0x141455289: mov r13, rdx
    r13 = v14017;

    // 0x14145528c: mov rax, r8
    rax = v13920;

    // 0x141455293: or r13, rax
    r13 = v14027;

    // 0x1414552a0: mov r10, r13
    r10 = v14031;

    // 0x1414552b5: mov rax, r9
    rax = v14021;

    // 0x1414552bb: mov rbx, rdx
    rbx = v14055;

    // 0x1414552be: add rbx, r11
    rbx = v14048;

    // 0x1414552c1: add rbx, r10
    rbx = v14042;

    // 0x1414552c4: add rax, rsi
    rax = v13950;

    // 0x1414552c7: mov rcx, rax
    rcx = v14077;

    // 0x1414552ca: adc rbx, rdi
    rbx = v13970;

    // 0x1414552d7: mov rax, r14
    rax = v13934;

    // 0x1414552dd: mov r15, rax
    r15 = v14099;

    // 0x141455306: mov rax, r9
    rax = v14021;

    // 0x141455313: mov rsi, rdx
    rsi = v14141;

    // 0x141455324: add rsi, rdx
    rsi = v14160;

    // 0x141455327: add rsi, r13
    rsi = v14134;

    // 0x14145532a: add r15, rax
    r15 = v14104;

    // 0x14145532d: adc r10, rsi
    r10 = v14124;

    // 0x141455349: mov rax, qword ptr [rbp - 0x90]
    rax = v9814;

    // 0x141455362: imul r10, rax
    r10 = v14188;

    // 0x141455366: imul r15, rax
    r15 = v14180;

    // 0x14145537a: mov r12, qword ptr [rbp - 0x180]
    r12 = v3088;

    // 0x141455381: mov rax, r12
    rax = v14283;

    // 0x141455387: mov r13, rax
    r13 = v14287;

    // 0x141455398: add rdx, rax
    rdx = v14296;

    // 0x1414553a3: add r9, rdx
    r9 = v14300;

    // 0x1414553be: mov rax, r14
    rax = v13934;

    // 0x1414553c4: mov r14, rax
    r14 = v14330;

    // 0x1414553d1: add r14, qword ptr [rbp - 0x168]
    r14 = v14335;

    // 0x1414553d8: adc r8, rsi
    r8 = v14349;

    // 0x1414553db: add r13, r14
    r13 = v14357;

    // 0x1414553de: adc r9, r8
    r9 = v14365;

    // 0x1414553e7: mov rax, qword ptr [rbp - 0x18]
    rax = v11735;

    // 0x1414553f3: add rcx, r13
    rcx = v14265;

    // 0x1414553fa: adc rbx, r9
    rbx = v14273;

    // 0x14145540f: mov rdi, qword ptr [rbp - 0x20]
    rdi = v2856;

    // 0x141455417: mov al, byte ptr [rbp - 0x50]
    rax = t166;

    // 0x14145541a: and al, byte ptr [rbp - 0x34]
    rax = t167;

    // 0x14145541d: and al, byte ptr [rbp - 0x150]
    rax = t168;

    // 0x141455423: movzx esi, al
    rsi = t169;

    // 0x14145542a: mov edx, dword ptr [rbp - 0x220]
    rdx = t170;

    // 0x141455432: mov rcx, qword ptr [rbp - 0x320]
    rcx = v3801;

    // 0x141455439: and ecx, dword ptr [rbp - 0x224]
    rcx = t171;

    // 0x141455459: mov rax, r12
    rax = v14283;

    // 0x14145545f: add rdx, rdi
    rdx = v14532;

    // 0x141455462: mov rdi, qword ptr [rbp - 0x128]
    rdi = v3075;

    // 0x14145546d: add rdi, rdx
    rdi = v14545;

    // 0x141455470: mov rdx, rsi
    rdx = v14496;

    // 0x141455473: or rdx, rcx
    rdx = v14523;

    // 0x141455476: mov r12, rcx
    r12 = v14523;

    // 0x141455479: add rax, r14
    rax = v14357;

    // 0x14145547c: adc rdi, r8
    rdi = v14365;

    // 0x141455485: sub rax, r13
    rax = v14594;

    // 0x141455488: sbb rdi, r9
    rdi = v14602;

    // 0x14145548b: mov r8, rdx
    r8 = v14569;

    // 0x141455495: mov r11, r8
    r11 = v14626;

    // 0x141455498: or rdx, rdi
    rdx = v14628;

    // 0x14145549b: add rax, qword ptr [rbp - 0x80]
    rax = v14415;

    // 0x1414554a3: adc rdx, rbx
    rdx = v14434;

    // 0x1414554aa: mov rcx, qword ptr [rbp - 0x2f8]
    rcx = v6527;

    // 0x1414554b1: or rcx, qword ptr [rbp - 0x158]
    rcx = v12554;

    // 0x1414554b8: mov rax, qword ptr [rbp - 0x300]
    rax = v6433;

    // 0x1414554bf: or rax, qword ptr [rbp - 0x308]
    rax = v6324;

    // 0x1414554c6: or rax, rcx
    rax = v14686;

    // 0x1414554c9: mov rdx, qword ptr [rbp - 0x2d0]
    rdx = v9695;

    // 0x1414554d0: or rdx, rax
    rdx = v14702;

    // 0x1414554d3: mov rax, qword ptr [rbp - 0x2c8]
    rax = v9801;

    // 0x1414554da: or rax, qword ptr [rbp - 0x2d8]
    rax = v8174;

    // 0x1414554e1: mov rdi, qword ptr [rbp - 0x2b8]
    rdi = v10121;

    // 0x1414554e8: or rdi, rax
    rdi = v14720;

    // 0x1414554eb: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v10015;

    // 0x1414554f2: or rcx, qword ptr [rbp - 0x2c0]
    rcx = v9909;

    // 0x1414554f9: or rcx, rdx
    rcx = v14711;

    // 0x1414554fc: or rcx, rdi
    rcx = v14729;

    // 0x14145550d: mov r15, rcx
    r15 = v14752;

    // 0x141455521: add rcx, rax
    rcx = v14778;

    // 0x141455524: imul rcx, qword ptr [rbp - 0xc8]
    rcx = t172;

    // 0x141455533: mov r14, qword ptr [rbp - 0x10]
    r14 = v2796;

    // 0x14145553c: mov rdx, qword ptr [rbp - 0x188]
    rdx = v3127;

    // 0x141455543: mov rbx, qword ptr [rbp - 0x100]
    rbx = v6601;

    // 0x14145554a: sub rdx, rbx
    rdx = v14809;

    // 0x14145554d: mov rdi, qword ptr [rbp - 0x1e0]
    rdi = v3114;

    // 0x141455554: mov r10, qword ptr [rbp - 0x108]
    r10 = v6590;

    // 0x14145555b: sbb rdi, r10
    rdi = v14821;

    // 0x141455566: mov r8, qword ptr [rbp - 0x1e8]
    r8 = v2826;

    // 0x14145556d: mov rcx, r8
    rcx = v14842;

    // 0x141455570: or rcx, r9
    rcx = v14844;

    // 0x141455573: or rcx, r12
    rcx = v14846;

    // 0x141455576: or rcx, rsi
    rcx = v14853;

    // 0x141455579: mov rax, rcx
    rax = v14860;

    // 0x14145557f: mov rsi, rdi
    rsi = v14825;

    // 0x141455586: add rsi, rdx
    rsi = v14870;

    // 0x141455589: add rax, rbx
    rax = v14811;

    // 0x1414555aa: mov rax, qword ptr [rbp - 0x1f0]
    rax = v2792;

    // 0x1414555b1: mov rdi, qword ptr [rbp - 0xd0]
    rdi = v3938;

    // 0x1414555b8: sub rax, rdi
    rax = v14935;

    // 0x1414555bb: mov rdx, r8
    rdx = v14842;

    // 0x1414555be: or rdx, qword ptr [rbp - 0x28]
    rdx = v14947;

    // 0x1414555c9: or r9, rdx
    r9 = v14949;

    // 0x1414555cc: or r9, qword ptr [rbp - 0xf0]
    r9 = v14967;

    // 0x1414555d3: or r9, qword ptr [rbp - 0xa8]
    r9 = v14974;

    // 0x1414555e1: imul rax, r9
    rax = v14939;

    // 0x1414555e5: add rax, rdi
    rax = v14999;

    // 0x1414555ef: mov rax, qword ptr [rbp - 0x338]
    rax = v3153;

    // 0x141455603: mov r8, qword ptr [rbp - 0x190]
    r8 = v3140;

    // 0x14145561d: mov rax, rcx
    rax = v14860;

    // 0x141455620: mul rdx
    rax = v15046;

    // 0x141455623: imul r8, rcx
    r8 = v15054;

    // 0x141455627: add rdx, r8
    rdx = v15069;

    // 0x141455658: pshufd xmm1, xmm0, 0xee
    zmm1 = t173;

    // 0x14145565d: movq rsi, xmm0
    rsi = t174;

    // 0x141455662: mov rdx, qword ptr [rbp - 0x198]
    rdx = v3192;

    // 0x141455669: sub rdx, rsi
    rdx = t175;

    // 0x14145566c: movq rdi, xmm1
    rdi = t176;

    // 0x141455671: mov r8, qword ptr [rbp - 0xd8]
    r8 = v3179;

    // 0x141455678: sbb r8, rdi
    r8 = t177;

    // 0x14145567b: imul r8, rcx
    r8 = v15158;

    // 0x14145567f: mov rax, rcx
    rax = v14860;

    // 0x141455682: mul rdx
    rax = v15146;
    rdx = t178;

    // 0x141455685: add r8, rdx
    r8 = t179;

    // 0x141455688: add rax, rsi
    rax = t180;

    // 0x141455692: adc r8, rdi
    r8 = t181;

    // 0x14145569c: mov rax, qword ptr [rbp - 0x350]
    rax = v3218;

    // 0x1414556a3: mov rdx, qword ptr [rbp - 0x110]
    rdx = v6646;

    // 0x1414556aa: sub rdx, rax
    rdx = v15225;

    // 0x1414556ad: mov r10, qword ptr [rbp - 0x30]
    r10 = v3231;

    // 0x1414556b1: mov rcx, qword ptr [rbp - 0x118]
    rcx = v6563;

    // 0x1414556b8: sbb rcx, r10
    rcx = v15237;

    // 0x1414556bb: mov rsi, qword ptr [rbp - 0x18]
    rsi = v11735;

    // 0x1414556c7: mov rsi, rdx
    rsi = v15253;

    // 0x1414556ca: mov r14, rdx
    r14 = v15253;

    // 0x1414556cd: add rsi, rax
    rsi = v15223;

    // 0x1414556d0: mov rdi, rcx
    rdi = v15249;

    // 0x1414556d3: mov rbx, rcx
    rbx = v15249;

    // 0x1414556f4: mov rcx, rax
    rcx = v15289;

    // 0x1414556f7: add rdx, r8
    rdx = v15283;

    // 0x1414556fa: mov r8, r10
    r8 = v15235;

    // 0x141455701: add r8, rdx
    r8 = v15296;

    // 0x141455704: sub rcx, r14
    rcx = v15294;

    // 0x141455707: sbb r8, rbx
    r8 = v15310;

    // 0x14145570e: mov rax, r11
    rax = v14637;

    // 0x141455718: or r8, rdx
    r8 = v15348;

    // 0x14145571b: add rax, rsi
    rax = v15261;

    // 0x141455744: mov r8, qword ptr [rbp - 0x2b0]
    r8 = v10511;

    // 0x14145574b: mov rsi, r8
    rsi = v15409;

    // 0x14145574e: xor rsi, rax
    rsi = v15407;

    // 0x141455755: mov rcx, rsi
    rcx = v15420;

    // 0x14145575c: mov rdi, rsi
    rdi = v15420;

    // 0x141455770: add rcx, rdx
    rcx = v15449;

    // 0x141455773: imul rcx, qword ptr [rbp - 0x1a8]
    rcx = t182;

    // 0x14145578e: mov rsi, r8
    rsi = v15409;

    // 0x141455791: xor rsi, rdx
    rsi = v15485;

    // 0x141455798: mov rcx, rsi
    rcx = v15496;

    // 0x14145579f: mov rdi, rsi
    rdi = v15496;

    // 0x1414557b6: mov rax, r8
    rax = v15409;

    // 0x1414557c2: or rcx, rax
    rcx = v15567;

    // 0x1414557cf: imul r15, rcx
    r15 = v15576;

    // 0x1414557dd: imul rax, rcx
    rax = v15582;

    // 0x1414557ec: mov rdx, r8
    rdx = v15409;

    // 0x1414557ef: add rdx, rax
    rdx = v15584;

    // 0x1414557f2: mov rcx, rax
    rcx = v15584;

    // 0x1414557f8: or rax, qword ptr [rbp - 0xe8]
    rax = v11325;

    // 0x14145580a: add r15, rdx
    r15 = v15578;

    // 0x14145580d: sub rcx, rdx
    rcx = v15616;

    // 0x141455814: mov r10, qword ptr [rbp - 0x310]
    r10 = v5988;

    // 0x141455843: mov rdx, r10
    rdx = v15713;

    // 0x141455850: xor rdx, r9
    rdx = v15722;

    // 0x141455857: mov rcx, rdx
    rcx = v15731;

    // 0x14145585e: mov rax, rdx
    rax = v15731;

    // 0x141455875: mov rdi, r10
    rdi = v15713;

    // 0x141455878: xor rdi, rsi
    rdi = v15767;

    // 0x14145587f: mov rcx, rdi
    rcx = v15778;

    // 0x141455886: mov rdx, rdi
    rdx = v15778;

    // 0x1414558a8: mov rdi, r10
    rdi = v15713;

    // 0x1414558ab: xor rdi, rsi
    rdi = v15829;

    // 0x1414558b2: mov rcx, rdi
    rcx = v15840;

    // 0x1414558b9: mov r9, rdi
    r9 = v15840;

    // 0x1414558e7: or rdx, rcx
    rdx = v15871;

    // 0x1414558f4: xor r10, rsi
    r10 = v15912;

    // 0x1414558fb: mov rcx, r10
    rcx = v15921;

    // 0x141455902: mov rdi, r10
    rdi = v15921;

    // 0x141455923: or rax, rdx
    rax = v15905;

    // 0x141455929: mov rcx, qword ptr [rbp - 0x2e0]
    rcx = v8854;

    // 0x141455939: mov rax, qword ptr [rbp - 0x78]
    rax = v8974;

    // 0x141455957: mov rdi, rcx
    rdi = v16026;

    // 0x14145595a: mov r8, rcx
    r8 = v16026;

    // 0x14145595d: xor rdi, rax
    rdi = v16035;

    // 0x141455964: mov rcx, rdi
    rcx = v16048;

    // 0x14145596b: mov rsi, rdi
    rsi = v16048;

    // 0x141455986: mov r9, r8
    r9 = v16039;

    // 0x141455989: xor r9, rdi
    r9 = v16088;

    // 0x141455990: mov rcx, r9
    rcx = v16099;

    // 0x141455997: mov rax, r9
    rax = v16099;

    // 0x1414559b5: mov r10, r8
    r10 = v16039;

    // 0x1414559b8: xor r10, r9
    r10 = v16146;

    // 0x1414559bf: mov rcx, r10
    rcx = v16157;

    // 0x1414559c6: mov rdi, r10
    rdi = v16157;

    // 0x1414559f1: xor r8, rsi
    r8 = v16213;

    // 0x1414559f8: mov rcx, r8
    rcx = v16222;

    // 0x1414559ff: mov r9, r8
    r9 = v16222;

    // 0x141455a16: or rcx, r11
    rcx = v16188;

    // 0x141455a30: or rax, rcx
    rax = v16260;

    // 0x141455a36: mov r8, qword ptr [rbp - 0x2e8]
    r8 = v9040;

    // 0x141455a48: mov rcx, qword ptr [rbp - 0x138]
    rcx = v9173;

    // 0x141455a65: mov rdi, r8
    rdi = v16343;

    // 0x141455a68: xor rdi, rsi
    rdi = v16350;

    // 0x141455a6f: mov rcx, rdi
    rcx = v16361;

    // 0x141455a76: mov r9, rdi
    r9 = v16361;

    // 0x141455a91: mov r10, r8
    r10 = v16343;

    // 0x141455a94: xor r10, rdi
    r10 = v16401;

    // 0x141455a9b: mov rcx, r10
    rcx = v16412;

    // 0x141455aa2: mov rsi, r10
    rsi = v16412;

    // 0x141455acd: mov r10, r8
    r10 = v16343;

    // 0x141455ad0: xor r10, r9
    r10 = v16468;

    // 0x141455ad7: mov rcx, r10
    rcx = v16479;

    // 0x141455ade: mov r11, r10
    r11 = v16479;

    // 0x141455b09: xor r8, r10
    r8 = v16535;

    // 0x141455b10: mov rcx, r8
    rcx = v16544;

    // 0x141455b17: mov r11, r8
    r11 = v16544;

    // 0x141455b21: or r9, rdi
    r9 = v16461;

    // 0x141455b3f: or rcx, r9
    rcx = v16573;

    // 0x141455b54: mov r8, qword ptr [rbp - 0x2f0]
    r8 = v9389;

    // 0x141455b66: mov rcx, qword ptr [rbp - 0x88]
    rcx = v9522;

    // 0x141455b83: mov rsi, r8
    rsi = v16689;

    // 0x141455b86: xor rsi, r9
    rsi = v16696;

    // 0x141455b8d: mov rcx, rsi
    rcx = v16707;

    // 0x141455b94: mov rdi, rsi
    rdi = v16707;

    // 0x141455bab: mov r11, r8
    r11 = v16689;

    // 0x141455bae: xor r11, r10
    r11 = v16743;

    // 0x141455bb5: mov rcx, r11
    rcx = v16754;

    // 0x141455bbc: mov rsi, r11
    rsi = v16754;

    // 0x141455bde: mov r10, r8
    r10 = v16689;

    // 0x141455be1: xor r10, r9
    r10 = v16805;

    // 0x141455be8: mov rcx, r10
    rcx = v16816;

    // 0x141455bef: mov r11, r10
    r11 = v16816;

    // 0x141455c1d: or rdi, rcx
    rdi = v16847;

    // 0x141455c2a: xor r8, r9
    r8 = v16888;

    // 0x141455c31: mov rcx, r8
    rcx = v16897;

    // 0x141455c38: mov r10, r8
    r10 = v16897;

    // 0x141455c5e: or rcx, rdi
    rcx = v16881;

    // 0x141455c80: mov r10, rdi
    r10 = v16993;

    // 0x141455c83: xor r10, r9
    r10 = v16995;

    // 0x141455c8a: mov rcx, r10
    rcx = v17006;

    // 0x141455c91: mov rsi, r10
    rsi = v17006;

    // 0x141455ca8: mov rbx, rdi
    rbx = v16993;

    // 0x141455cab: xor rbx, r11
    rbx = v17042;

    // 0x141455cb2: mov rcx, rbx
    rcx = v17053;

    // 0x141455cb9: mov r10, rbx
    r10 = v17053;

    // 0x141455cdb: mov r11, rdi
    r11 = v16993;

    // 0x141455cde: xor r11, r9
    r11 = v17104;

    // 0x141455ce5: mov rcx, r11
    rcx = v17115;

    // 0x141455cec: mov rbx, r11
    rbx = v17115;

    // 0x141455d1a: or r9, rcx
    r9 = v17146;

    // 0x141455d27: xor rdi, r10
    rdi = v17187;

    // 0x141455d2e: mov rcx, rdi
    rcx = v17196;

    // 0x141455d35: mov r11, rdi
    r11 = v17196;

    // 0x141455d3c: shr r11, cl
    r11 = v17211;

    // 0x141455d5d: or rcx, r9
    rcx = v17180;

    // 0x141455d63: mov r8, rdx
    r8 = v17280;

    // 0x141455d89: mov r9, rdx
    r9 = v17312;

    // 0x141455d8c: xor r9, rdi
    r9 = v17314;

    // 0x141455d93: mov rcx, r9
    rcx = v17325;

    // 0x141455d9a: mov rsi, r9
    rsi = v17325;

    // 0x141455db5: mov r9, rdx
    r9 = v17312;

    // 0x141455db8: xor r9, rdi
    r9 = v17365;

    // 0x141455dbf: mov rcx, r9
    rcx = v17376;

    // 0x141455dc6: mov r10, r9
    r10 = v17376;

    // 0x141455df1: mov r10, rdx
    r10 = v17312;

    // 0x141455df4: xor r10, r9
    r10 = v17432;

    // 0x141455dfb: mov rcx, r10
    rcx = v17443;

    // 0x141455e02: mov r11, r10
    r11 = v17443;

    // 0x141455e09: shr r11, cl
    r11 = v17458;

    // 0x141455e2d: xor rdx, r10
    rdx = v17499;

    // 0x141455e34: mov rcx, rdx
    rcx = v17508;

    // 0x141455e3b: mov r11, rdx
    r11 = v17508;

    // 0x141455e45: or r9, rdi
    r9 = v17425;

    // 0x141455e69: or rcx, r9
    rcx = v17537;

    // 0x141455e6f: mov r11, rax
    r11 = v17601;

    // 0x141455e80: mov r8, qword ptr [rbp - 0x318]
    r8 = v8382;

    // 0x141455e87: mov rsi, r8
    rsi = v17618;

    // 0x141455e8a: xor rsi, rax
    rsi = v17616;

    // 0x141455e91: mov rcx, rsi
    rcx = v17629;

    // 0x141455e98: mov rdi, rsi
    rdi = v17629;

    // 0x141455e9f: shr rdi, cl
    rdi = v17644;

    // 0x141455eb3: mov r9, r8
    r9 = v17618;

    // 0x141455eb6: xor r9, rsi
    r9 = v17669;

    // 0x141455ebd: mov rcx, r9
    rcx = v17680;

    // 0x141455ec4: mov rax, r9
    rax = v17680;

    // 0x141455eef: mov r9, r8
    r9 = v17618;

    // 0x141455ef2: xor r9, rdi
    r9 = v17736;

    // 0x141455ef9: mov rcx, r9
    rcx = v17747;

    // 0x141455f00: mov r10, r9
    r10 = v17747;

    // 0x141455f07: shr r10, cl
    r10 = v17762;

    // 0x141455f2b: xor r8, r9
    r8 = v17803;

    // 0x141455f32: mov rcx, r8
    rcx = v17812;

    // 0x141455f39: mov r10, r8
    r10 = v17812;

    // 0x141455f43: or rdi, rsi
    rdi = v17729;

    // 0x141455f67: or rcx, rdi
    rcx = v17841;

    // 0x141455f6d: mov r8, rdx
    r8 = v17905;

    // 0x141455f93: mov rsi, rdx
    rsi = v17937;

    // 0x141455f96: xor rsi, r9
    rsi = v17939;

    // 0x141455f9d: mov rcx, rsi
    rcx = v17950;

    // 0x141455fa4: mov rdi, rsi
    rdi = v17950;

    // 0x141455fbb: mov r11, rdx
    r11 = v17937;

    // 0x141455fbe: xor r11, r10
    r11 = v17986;

    // 0x141455fc5: mov rcx, r11
    rcx = v17997;

    // 0x141455fcc: mov rsi, r11
    rsi = v17997;

    // 0x141455fee: mov r10, rdx
    r10 = v17937;

    // 0x141455ff1: xor r10, r9
    r10 = v18048;

    // 0x141455ff8: mov rcx, r10
    rcx = v18059;

    // 0x141455fff: mov r11, r10
    r11 = v18059;

    // 0x14145602d: or rdi, rcx
    rdi = v18090;

    // 0x14145603a: xor rdx, r9
    rdx = v18131;

    // 0x141456041: mov rcx, rdx
    rcx = v18140;

    // 0x141456048: mov r10, rdx
    r10 = v18140;

    // 0x141456071: or rcx, rdi
    rcx = v18124;

    // 0x141456078: mov r8, rsi
    r8 = v18219;

    // 0x14145609e: mov r10, rdi
    r10 = v18251;

    // 0x1414560a1: xor r10, r9
    r10 = v18253;

    // 0x1414560a8: mov rcx, r10
    rcx = v18264;

    // 0x1414560af: mov rsi, r10
    rsi = v18264;

    // 0x1414560ca: mov r11, rdi
    r11 = v18251;

    // 0x1414560cd: xor r11, r9
    r11 = v18304;

    // 0x1414560d4: mov rcx, r11
    rcx = v18315;

    // 0x1414560db: mov r10, r11
    r10 = v18315;

    // 0x1414560f9: mov rbx, rdi
    rbx = v18251;

    // 0x1414560fc: xor rbx, r11
    rbx = v18362;

    // 0x141456103: mov rcx, rbx
    rcx = v18373;

    // 0x14145610a: mov r9, rbx
    r9 = v18373;

    // 0x141456135: xor rdi, r10
    rdi = v18429;

    // 0x14145613c: mov rcx, rdi
    rcx = v18438;

    // 0x141456143: mov r11, rdi
    r11 = v18438;

    // 0x14145615a: or rcx, r14
    rcx = v18404;

    // 0x141456180: or rsi, rcx
    rsi = v18476;

    // 0x14145618b: mov rax, qword ptr [rbp - 0x340]
    rax = v7678;

    // 0x1414561ab: mov r9, rax
    r9 = v18582;

    // 0x1414561ae: xor r9, rdi
    r9 = v18584;

    // 0x1414561b5: mov rcx, r9
    rcx = v18595;

    // 0x1414561bc: mov rdx, r9
    rdx = v18595;

    // 0x1414561e2: mov rdi, rax
    rdi = v18582;

    // 0x1414561e5: xor rdi, rsi
    rdi = v18651;

    // 0x1414561ec: mov rcx, rdi
    rcx = v18662;

    // 0x1414561f3: mov r9, rdi
    r9 = v18662;

    // 0x14145621e: mov r9, rax
    r9 = v18582;

    // 0x141456221: xor r9, rdi
    r9 = v18718;

    // 0x141456228: mov rcx, r9
    rcx = v18729;

    // 0x14145622f: mov r10, r9
    r10 = v18729;

    // 0x14145625a: xor rax, r9
    rax = v18785;

    // 0x141456261: mov rcx, rax
    rcx = v18794;

    // 0x141456268: mov r10, rax
    r10 = v18794;

    // 0x141456272: or rdi, rsi
    rdi = v18711;

    // 0x14145628e: or rax, rdi
    rax = v18823;

    // 0x1414562af: mov rdi, rax
    rdi = v18899;

    // 0x1414562b2: xor rdi, rsi
    rdi = v18901;

    // 0x1414562b9: mov rcx, rdi
    rcx = v18912;

    // 0x1414562c0: mov rdx, rdi
    rdx = v18912;

    // 0x1414562db: mov rdi, rax
    rdi = v18899;

    // 0x1414562de: xor rdi, rsi
    rdi = v18952;

    // 0x1414562e5: mov rcx, rdi
    rcx = v18963;

    // 0x1414562ec: mov r9, rdi
    r9 = v18963;

    // 0x141456317: mov r9, rax
    r9 = v18899;

    // 0x14145631a: xor r9, rdi
    r9 = v19019;

    // 0x141456321: mov rcx, r9
    rcx = v19030;

    // 0x141456328: mov r10, r9
    r10 = v19030;

    // 0x141456353: xor rax, r9
    rax = v19086;

    // 0x14145635a: mov rcx, rax
    rcx = v19095;

    // 0x141456361: mov r10, rax
    r10 = v19095;

    // 0x14145636b: or rdi, rsi
    rdi = v19012;

    // 0x14145638c: or rax, rdi
    rax = v19124;

    // 0x1414563b3: mov r10, rax
    r10 = v19216;

    // 0x1414563b6: xor r10, rsi
    r10 = v19218;

    // 0x1414563bd: mov rcx, r10
    rcx = v19229;

    // 0x1414563c4: mov r9, r10
    r9 = v19229;

    // 0x1414563e1: mov r10, rax
    r10 = v19216;

    // 0x1414563e4: xor r10, rsi
    r10 = v19276;

    // 0x1414563eb: mov rcx, r10
    rcx = v19287;

    // 0x1414563f2: mov rdx, r10
    rdx = v19287;

    // 0x14145641d: mov r10, rax
    r10 = v19216;

    // 0x141456420: xor r10, r9
    r10 = v19343;

    // 0x141456427: mov rcx, r10
    rcx = v19354;

    // 0x14145642e: mov r11, r10
    r11 = v19354;

    // 0x141456459: xor rax, r10
    rax = v19410;

    // 0x141456460: mov rcx, rax
    rcx = v19419;

    // 0x141456467: mov r11, rax
    r11 = v19419;

    // 0x141456471: or r9, rsi
    r9 = v19336;

    // 0x14145648b: or rax, r9
    rax = v19448;

    // 0x14145649e: mov rax, qword ptr [rbp - 0x328]
    rax = v9336;

    // 0x1414564bb: mov r9, rax
    r9 = v19531;

    // 0x1414564be: xor r9, rdi
    r9 = v19533;

    // 0x1414564c5: mov rcx, r9
    rcx = v19544;

    // 0x1414564cc: mov rsi, r9
    rsi = v19544;

    // 0x1414564e3: mov r11, rax
    r11 = v19531;

    // 0x1414564e6: xor r11, r10
    r11 = v19580;

    // 0x1414564ed: mov rcx, r11
    rcx = v19591;

    // 0x1414564f4: mov r9, r11
    r9 = v19591;

    // 0x141456516: mov r10, rax
    r10 = v19531;

    // 0x141456519: xor r10, rdi
    r10 = v19642;

    // 0x141456520: mov rcx, r10
    rcx = v19653;

    // 0x141456527: mov r11, r10
    r11 = v19653;

    // 0x141456555: or rdi, rcx
    rdi = v19684;

    // 0x141456562: xor rax, r9
    rax = v19725;

    // 0x141456569: mov rcx, rax
    rcx = v19734;

    // 0x141456570: mov r10, rax
    r10 = v19734;

    // 0x141456577: shr r10, cl
    r10 = v19749;

    // 0x141456593: or rax, rdi
    rax = v19718;

    // 0x14145659f: mov rax, qword ptr [rbp - 0x358]
    rax = v7532;

    // 0x1414565c0: mov r10, rax
    r10 = v19839;

    // 0x1414565c3: xor r10, rdi
    r10 = v19841;

    // 0x1414565ca: mov rcx, r10
    rcx = v19852;

    // 0x1414565d1: mov rsi, r10
    rsi = v19852;

    // 0x1414565ef: mov rdi, rax
    rdi = v19839;

    // 0x1414565f2: xor rdi, rdx
    rdi = v19899;

    // 0x1414565f9: mov rcx, rdi
    rcx = v19910;

    // 0x141456600: mov r10, rdi
    r10 = v19910;

    // 0x14145662b: mov r10, rax
    r10 = v19839;

    // 0x14145662e: xor r10, rdi
    r10 = v19966;

    // 0x141456635: mov rcx, r10
    rcx = v19977;

    // 0x14145663c: mov r11, r10
    r11 = v19977;

    // 0x141456667: xor rax, r10
    rax = v20033;

    // 0x14145666e: mov rcx, rax
    rcx = v20042;

    // 0x141456675: mov r11, rax
    r11 = v20042;

    // 0x14145667f: or rdi, rdx
    rdi = v19959;

    // 0x14145669c: or rax, rdi
    rax = v20071;

    // 0x1414566b6: mov r8, qword ptr [rbp - 0x368]
    r8 = v5547;

    // 0x1414566bd: mov r9, r8
    r9 = v20139;

    // 0x1414566c0: xor r9, rdi
    r9 = v20137;

    // 0x1414566c7: mov rcx, r9
    rcx = v20150;

    // 0x1414566ce: mov rdx, r9
    rdx = v20150;

    // 0x1414566e2: mov r14, r8
    r14 = v20139;

    // 0x1414566e5: xor r14, r10
    r14 = v20179;

    // 0x1414566ec: mov rcx, r14
    rcx = v20190;

    // 0x1414566f3: mov rax, r14
    rax = v20190;

    // 0x141456725: mov r9, r8
    r9 = v20139;

    // 0x141456728: xor r9, rdx
    r9 = v20257;

    // 0x14145672f: mov rcx, r9
    rcx = v20268;

    // 0x141456736: mov r10, r9
    r10 = v20268;

    // 0x141456757: or rdx, rdi
    rdx = v20250;

    // 0x141456764: xor r8, rdi
    r8 = v20331;

    // 0x14145676b: mov rcx, r8
    rcx = v20340;

    // 0x141456772: mov r9, r8
    r9 = v20340;

    // 0x141456796: or rax, rdx
    rax = v20324;

    // 0x14145679d: mov rax, qword ptr [rbp - 0x1b0]
    rax = v7994;

    // 0x1414567bb: mov r10, r8
    r10 = v20429;

    // 0x1414567be: xor r10, rdi
    r10 = v20431;

    // 0x1414567c5: mov rcx, r10
    rcx = v20442;

    // 0x1414567cc: mov rax, r10
    rax = v20442;

    // 0x1414567ef: mov r10, r8
    r10 = v20429;

    // 0x1414567f2: xor r10, rsi
    r10 = v20498;

    // 0x1414567f9: mov rcx, r10
    rcx = v20509;

    // 0x141456800: mov rdi, r10
    rdi = v20509;

    // 0x14145681e: mov rdx, r8
    rdx = v20429;

    // 0x141456821: xor rdx, r10
    rdx = v20556;

    // 0x141456828: mov rcx, rdx
    rcx = v20567;

    // 0x14145682f: mov rsi, rdx
    rsi = v20567;

    // 0x14145685a: xor r8, rdx
    r8 = v20623;

    // 0x141456861: mov rcx, r8
    rcx = v20632;

    // 0x141456868: mov rdi, r8
    rdi = v20632;

    // 0x14145687f: or rcx, r9
    rcx = v20598;

    // 0x14145689b: or rax, rcx
    rax = v20670;

    // 0x1414568ce: imul rsi, qword ptr [rbp - 0x370]
    rsi = t183;

    // 0x1414568e0: mov r10, qword ptr [rbp - 0xd0]
    r10 = v3938;

    // 0x1414568e7: mov r8, r10
    r8 = v20766;

    // 0x1414568ea: xor r8, rdx
    r8 = v20764;

    // 0x1414568f1: mov rcx, r8
    rcx = v20777;

    // 0x1414568f8: mov r9, r8
    r9 = v20777;

    // 0x141456913: xor r10, r8
    r10 = v20817;

    // 0x14145691a: mov rcx, r10
    rcx = v20826;

    // 0x141456921: mov rdx, r10
    rdx = v20826;

    // 0x141456950: mov r9, qword ptr [rbp - 0x10]
    r9 = v15650;

    // 0x141456957: imul rax, qword ptr [rbp - 0xe0]
    rax = v20890;

    // 0x14145695f: add rsi, r9
    rsi = t184;

    // 0x141456962: sub rsi, rax
    rsi = t185;

    // 0x141456970: sub r8, rsi
    r8 = v20930;

    // 0x141456980: mov r8, r9
    r8 = v20888;

    // 0x141456983: add r8, qword ptr [rbp - 0x390]
    r8 = v20956;

    // 0x141456990: add r15, rsi
    r15 = v20966;

    // 0x141456993: sub r8, rsi
    r8 = v20974;

    // 0x14145699e: add r15, rcx
    r15 = v20982;

    // 0x1414569a1: sub r8, rcx
    r8 = v20990;

    // 0x1414569a4: mov r11, qword ptr [rbp - 0xf0]
    r11 = v12445;

    // 0x1414569ab: mov rax, r11
    rax = v21018;

    // 0x1414569ae: or rax, qword ptr [rbp - 0x28]
    rax = v12317;

    // 0x1414569b6: add r8, r15
    r8 = v21002;

    // 0x1414569d9: add rcx, rax
    rcx = v21058;

    // 0x1414569dc: imul rcx, qword ptr [rbp - 0x260]
    rcx = t186;

    // 0x141456a1e: add rcx, qword ptr [rbp - 0x98]
    rcx = t187;

    // 0x141456a25: mov rdx, qword ptr [rbp - 0x380]
    rdx = v4148;

    // 0x141456a2c: or rdx, qword ptr [rbp - 0x378]
    rdx = v4256;

    // 0x141456a33: mov rbx, qword ptr [rbp - 0x388]
    rbx = v4022;

    // 0x141456a3a: or rbx, qword ptr [rbp - 0x1e8]
    rbx = v14949;

    // 0x141456a41: or rbx, rdx
    rbx = v21125;

    // 0x141456a44: add rcx, rsi
    rcx = t188;

    // 0x141456a47: imul rbx, rcx
    rbx = v21139;

    // 0x141456a55: mov r10, qword ptr [rbp - 0x258]
    r10 = v3477;

    // 0x141456a5c: mov r8, r10
    r8 = v21153;

    // 0x141456a5f: xor r8, rdx
    r8 = t189;

    // 0x141456a62: imul r8, rdx
    r8 = t190;

    // 0x141456a66: mov rcx, r8
    rcx = v21164;

    // 0x141456a69: shr rcx, 0x3c
    rcx = t191;

    // 0x141456a6d: mov r9, r8
    r9 = v21164;

    // 0x141456a70: shr r9, 0x20
    r9 = t192;

    // 0x141456a74: shr r9, cl
    r9 = t193;

    // 0x141456a77: xor r9, r8
    r9 = t194;

    // 0x141456a7a: imul r9, rdx
    r9 = t195;

    // 0x141456a88: mov r8, r10
    r8 = v21153;

    // 0x141456a8b: xor r8, rdx
    r8 = t196;

    // 0x141456a8e: imul r8, rdx
    r8 = t197;

    // 0x141456a92: mov rcx, r8
    rcx = v21215;

    // 0x141456a95: mov r10, r8
    r10 = v21215;

    // 0x141456a98: shr rcx, 0x3c
    rcx = t198;

    // 0x141456a9c: shr r8, 0x20
    r8 = t199;

    // 0x141456aa0: shr r8, cl
    r8 = t200;

    // 0x141456aa3: xor r8, r10
    r8 = t201;

    // 0x141456aa6: imul r8, rdx
    r8 = t202;

    // 0x141456aaa: xor r8, r9
    r8 = t203;

    // 0x141456ab7: xor rcx, r8
    rcx = t204;

    // 0x141456ac4: imul rdx, rcx
    rdx = t205;

    // 0x141456ad2: add rcx, rdx
    rcx = t206;

    // 0x141456ad5: sub rsi, rbx
    rsi = t207;

    // 0x141456ad8: add rcx, rsi
    rcx = t208;

    // 0x141456adb: add rbx, rax
    rbx = t209;

    // 0x141456ae8: add rax, rbx
    rax = t210;

    // 0x141456aef: add rax, rcx
    rax = v21313;

    // 0x141456b15: add rcx, qword ptr [rbp - 0x398]
    rcx = t211;

    // 0x141456b1c: imul rcx, qword ptr [rbp - 0x188]
    rcx = v21352;

    // 0x141456b31: add rdx, rcx
    rdx = t212;

    // 0x141456b54: mov r8, rax
    r8 = v21410;

    // 0x141456b57: xor r8, rdx
    r8 = v21412;

    // 0x141456b5e: mov rcx, r8
    rcx = v21423;

    // 0x141456b65: mov r9, r8
    r9 = v21423;

    // 0x141456b91: mov r10, rax
    r10 = v21410;

    // 0x141456b94: xor r10, r8
    r10 = v21472;

    // 0x141456b9b: mov rcx, r10
    rcx = v21483;

    // 0x141456ba2: mov rdx, r10
    rdx = v21483;

    // 0x141456bcd: mov r10, rax
    r10 = v21410;

    // 0x141456bd0: xor r10, r9
    r10 = v21539;

    // 0x141456bd7: mov rcx, r10
    rcx = v21550;

    // 0x141456bde: mov rbx, r10
    rbx = v21550;

    // 0x141456c09: xor rax, r10
    rax = v21606;

    // 0x141456c10: mov rcx, rax
    rcx = v21615;

    // 0x141456c17: mov rbx, rax
    rbx = v21615;

    // 0x141456c21: or r9, r8
    r9 = v21532;

    // 0x141456c3b: or rax, r9
    rax = v21644;

    // 0x141456c4c: mov rsi, qword ptr [rbp - 0x250]
    rsi = v6834;

    // 0x141456c53: mov rdx, rsi
    rdx = v21689;

    // 0x141456c56: xor rdx, rax
    rdx = v21687;

    // 0x141456c5d: mov rcx, rdx
    rcx = v21700;

    // 0x141456c64: mov r8, rdx
    r8 = v21700;

    // 0x141456c7f: mov r9, rsi
    r9 = v21689;

    // 0x141456c82: xor r9, rax
    r9 = v21740;

    // 0x141456c89: mov rcx, r9
    rcx = v21751;

    // 0x141456c90: mov rdx, r9
    rdx = v21751;

    // 0x141456cae: mov rbx, rsi
    rbx = v21689;

    // 0x141456cb1: xor rbx, rax
    rbx = v21798;

    // 0x141456cb8: mov rcx, rbx
    rcx = v21809;

    // 0x141456cbf: mov r9, rbx
    r9 = v21809;

    // 0x141456cea: xor rsi, rax
    rsi = v21865;

    // 0x141456cf1: mov rcx, rsi
    rcx = v21874;

    // 0x141456cf8: mov r8, rsi
    r8 = v21874;

    // 0x141456d0f: or rcx, r15
    rcx = v21840;

    // 0x141456d2e: or rax, rcx
    rax = v21912;

    // 0x141456d34: mov rax, qword ptr [rbp - 0x138]
    rax = v9173;

    // 0x141456d52: mov rbx, r8
    rbx = v21994;

    // 0x141456d55: xor rbx, r9
    rbx = v21996;

    // 0x141456d5c: mov rcx, rbx
    rcx = v22007;

    // 0x141456d63: mov rax, rbx
    rax = v22007;

    // 0x141456d85: mov rbx, r8
    rbx = v21994;

    // 0x141456d88: xor rbx, r9
    rbx = v22057;

    // 0x141456d8f: mov rcx, rbx
    rcx = v22068;

    // 0x141456d96: mov rdx, rbx
    rdx = v22068;

    // 0x141456dc1: mov rbx, r8
    rbx = v21994;

    // 0x141456dc4: xor rbx, rax
    rbx = v22124;

    // 0x141456dcb: mov rcx, rbx
    rcx = v22135;

    // 0x141456dd2: mov r15, rbx
    r15 = v22135;

    // 0x141456dfd: xor r8, rbx
    r8 = v22191;

    // 0x141456e04: mov rcx, r8
    rcx = v22200;

    // 0x141456e0b: mov r15, r8
    r15 = v22200;

    // 0x141456e15: or rax, r9
    rax = v22117;

    // 0x141456e31: or rcx, rax
    rcx = v22229;

    // 0x141456e4f: mov r9, r12
    r9 = v16657;

    // 0x141456e52: xor r9, r8
    r9 = v22303;

    // 0x141456e59: mov rcx, r9
    rcx = v22314;

    // 0x141456e60: mov rax, r9
    rax = v22314;

    // 0x141456e74: mov r15, r12
    r15 = v16657;

    // 0x141456e77: xor r15, rbx
    r15 = v22343;

    // 0x141456e7e: mov rcx, r15
    rcx = v22354;

    // 0x141456e85: mov rdx, r15
    rdx = v22354;

    // 0x141456eb7: mov r9, r12
    r9 = v16657;

    // 0x141456eba: xor r9, rax
    r9 = v22421;

    // 0x141456ec1: mov rcx, r9
    rcx = v22432;

    // 0x141456ec8: mov rbx, r9
    rbx = v22432;

    // 0x141456ee9: or rax, r8
    rax = v22414;

    // 0x141456ef6: xor r12, r8
    r12 = v22495;

    // 0x141456efd: mov rcx, r12
    rcx = v22504;

    // 0x141456f04: mov r9, r12
    r9 = v22504;

    // 0x141456f27: or rcx, rax
    rcx = v22488;

    // 0x141456f2a: mov r15, qword ptr [rbp - 0x148]
    r15 = v2673;

    // 0x141456f31: mov rcx, qword ptr [rbp - 0x130]
    rcx = v12469;

    // 0x141456f3b: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v12592;

    // 0x141456f46: mov rcx, qword ptr [rbp - 0x58]
    rcx = v14646;

    // 0x141456f4e: mov rcx, qword ptr [rbp - 0x50]
    rcx = v14665;

    // 0x141456f56: mov rcx, qword ptr [rbp - 0x180]
    rcx = v14788;

    // 0x141456f61: mov rcx, qword ptr [rbp - 0x1e0]
    rcx = v14907;

    // 0x141456f6c: mov rcx, qword ptr [rbp - 0x100]
    rcx = v14888;

    // 0x141456f77: mov rcx, qword ptr [rbp - 0x1f0]
    rcx = v15003;

    // 0x141456f82: mov rcx, qword ptr [rbp - 0x190]
    rcx = v15120;

    // 0x141456f8d: mov rcx, qword ptr [rbp - 0x108]
    rcx = v15099;

    // 0x141456f98: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v15204;

    // 0x141456fa6: mov rcx, qword ptr [rbp - 0x198]
    rcx = v15185;

    // 0x141456fc5: mov rax, qword ptr [rbp - 0x88]
    rax = v17280;

    // 0x141456fdf: and r10, rax
    r10 = v22782;

    // 0x141456fe2: mov rax, qword ptr [rbp - 0x78]
    rax = v17601;

    // 0x141456ff9: and r10, rax
    r10 = v22815;

    // 0x141456ffc: mov rax, qword ptr [rbp - 0x118]
    rax = v17905;

    // 0x141457016: and r10, rax
    r10 = v22848;

    // 0x141457019: mov rax, qword ptr [rbp - 0x110]
    rax = v18219;

    // 0x14145703d: mov rax, r10
    rax = v22874;

    // 0x14145704c: mov r12, r8
    r12 = v22922;

    // 0x14145704f: and r12, rdx
    r12 = v22930;

    // 0x141457055: mov r9, rax
    r9 = v22914;

    // 0x141457058: sub r9, r10
    r9 = 0xffffffffffffffff;

    // 0x14145705b: sbb r8, -1
    r8 = v22922;

    // 0x14145708d: mov ebx, 0x1fffffff
    rbx = 0x1fffffff;

    // 0x141457097: shl r13, 0x1d
    r13 = 0x1fffffffe0000000;

    // 0x1414570ae: shl r14, 0x25
    r14 = 0xffffffe000000000;

    // 0x1414570bf: and rcx, r10
    rcx = v23114;

    // 0x1414570ce: mov rsi, r12
    rsi = v22934;

    // 0x1414570d8: and r8, rdx
    r8 = v22930;

    // 0x1414570de: sbb r12, r8
    r12 = 0xffffffffffffffff;

    // 0x1414570e1: mov rax, qword ptr [rbp - 0x30]
    rax = v15382;

    // 0x1414570f4: or rcx, r8
    rcx = 0xffffffffffffffff;

    // 0x141457101: mov rsi, rcx
    rsi = v23222;

    // 0x141457108: mov rax, r9
    rax = v22950;

    // 0x14145710e: mov r10, rax
    r10 = v23239;

    // 0x141457111: mov r8, rdx
    r8 = v23240;

    // 0x141457125: add r8, rsi
    r8 = 0x5d651ad4b38325bb;

    // 0x141457128: mov r11, rcx
    r11 = v23222;

    // 0x14145712b: mov rdx, qword ptr [rbp - 0x120]
    rdx = v13996;

    // 0x141457132: imul r11, rdx
    r11 = 0x0;

    // 0x141457136: mov rax, r9
    rax = v22950;

    // 0x141457139: mul rdx
    rax = 0x0;

    // 0x14145713c: mov rdi, rax
    rdi = v23280;

    // 0x14145713f: mov rsi, rdx
    rsi = v23281;

    // 0x141457142: or rsi, r11
    rsi = v23274;

    // 0x141457145: movabs rdx, 0xfef1da35dcb378d4
    rdx = 0xfef1da35dcb378d4;

    // 0x14049258b: call 0x14038d063
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x49;
    *(uint8_t*)0x7fff001fee39 = 0x25;
    *(uint64_t*)0x7fff001fee38 = 0x140492590;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t213;
    *(uint8_t*)0x7fff001fee4e = t214;
    *(uint8_t*)0x7fff001fee4d = t215;
    *(uint8_t*)0x7fff001fee4c = t216;
    *(uint8_t*)0x7fff001fee4b = t217;
    *(uint8_t*)0x7fff001fee4a = t218;
    *(uint8_t*)0x7fff001fee49 = t219;
    *(uint64_t*)0x7fff001fee48 = v2048;

    // 0x14038d068: movups xmmword ptr [rsp + 0x18], xmm2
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
    *(uint8_t*)0x7fff001fee77 = t220;
    *(uint8_t*)0x7fff001fee76 = t221;
    *(uint8_t*)0x7fff001fee75 = t222;
    *(uint8_t*)0x7fff001fee74 = t223;
    *(uint8_t*)0x7fff001fee73 = t224;
    *(uint8_t*)0x7fff001fee72 = t225;
    *(uint8_t*)0x7fff001fee71 = t226;
    *(uint64_t*)0x7fff001fee70 = v2050;

    // 0x14038d078: movups xmmword ptr [rsp + 0x40], xmm9
    *(uint128_t*)0x7fff001fee78 = 0x0;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t227;
    *(uint8_t*)0x7fff001fee96 = t228;
    *(uint8_t*)0x7fff001fee95 = t229;
    *(uint8_t*)0x7fff001fee94 = t230;
    *(uint8_t*)0x7fff001fee93 = t231;
    *(uint8_t*)0x7fff001fee92 = t232;
    *(uint8_t*)0x7fff001fee91 = t233;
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
    *(uint8_t*)0x7fff001feecf = t234;
    *(uint8_t*)0x7fff001feece = t235;
    *(uint8_t*)0x7fff001feecd = t236;
    *(uint8_t*)0x7fff001feecc = t237;
    *(uint8_t*)0x7fff001feecb = t238;
    *(uint8_t*)0x7fff001feeca = t239;
    *(uint8_t*)0x7fff001feec9 = t240;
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
    *(uint128_t*)0x7fff001feef0 = 0x0;

    // 0x14038d171: push rax
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t241;
    *(uint8_t*)0x7fff001fee26 = t242;
    *(uint8_t*)0x7fff001fee25 = t243;
    *(uint8_t*)0x7fff001fee24 = t244;
    *(uint8_t*)0x7fff001fee23 = t245;
    *(uint8_t*)0x7fff001fee22 = t246;
    *(uint8_t*)0x7fff001fee21 = t247;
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
    *(uint8_t*)0x7fff001fef1f = 0x0;
    *(uint8_t*)0x7fff001fef1e = 0x0;
    *(uint8_t*)0x7fff001fef1d = 0x0;
    *(uint8_t*)0x7fff001fef1c = 0x0;
    *(uint8_t*)0x7fff001fef1b = 0x0;
    *(uint8_t*)0x7fff001fef1a = 0x0;
    *(uint8_t*)0x7fff001fef19 = 0x0;
    *(uint128_t*)0x7fff001fef18 = 0x0;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t248;
    *(uint8_t*)0x7fff001fef2e = t249;
    *(uint8_t*)0x7fff001fef2d = t250;
    *(uint8_t*)0x7fff001fef2c = t251;
    *(uint8_t*)0x7fff001fef2b = t252;
    *(uint8_t*)0x7fff001fef2a = t253;
    *(uint8_t*)0x7fff001fef29 = t254;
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
    *(uint8_t*)0x7fff001fef3f = t255;
    *(uint8_t*)0x7fff001fef3e = t256;
    *(uint8_t*)0x7fff001fef3d = t257;
    *(uint8_t*)0x7fff001fef3c = t258;
    *(uint8_t*)0x7fff001fef3b = t259;
    *(uint8_t*)0x7fff001fef3a = t260;
    *(uint8_t*)0x7fff001fef39 = t261;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t262;
    *(uint8_t*)0x7fff001fef46 = t263;
    *(uint8_t*)0x7fff001fef45 = t264;
    *(uint8_t*)0x7fff001fef44 = t265;
    *(uint8_t*)0x7fff001fef43 = t266;
    *(uint8_t*)0x7fff001fef42 = t267;
    *(uint8_t*)0x7fff001fef41 = t268;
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
    *(uint8_t*)0x7fff001fef67 = t269;
    *(uint8_t*)0x7fff001fef66 = t270;
    *(uint8_t*)0x7fff001fef65 = t271;
    *(uint8_t*)0x7fff001fef64 = t272;
    *(uint8_t*)0x7fff001fef63 = t273;
    *(uint8_t*)0x7fff001fef62 = t274;
    *(uint8_t*)0x7fff001fef61 = t275;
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
    *(uint8_t*)0x7fff001fef97 = t276;
    *(uint8_t*)0x7fff001fef96 = t277;
    *(uint8_t*)0x7fff001fef95 = t278;
    *(uint8_t*)0x7fff001fef94 = t279;
    *(uint8_t*)0x7fff001fef93 = t280;
    *(uint8_t*)0x7fff001fef92 = t281;
    *(uint8_t*)0x7fff001fef91 = t282;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t283;
    *(uint8_t*)0x7fff001fef9e = t284;
    *(uint8_t*)0x7fff001fef9d = t285;
    *(uint8_t*)0x7fff001fef9c = t286;
    *(uint8_t*)0x7fff001fef9b = t287;
    *(uint8_t*)0x7fff001fef9a = t288;
    *(uint8_t*)0x7fff001fef99 = t289;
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
    *(uint8_t*)0x7fff001fefb7 = t290;
    *(uint8_t*)0x7fff001fefb6 = t291;
    *(uint8_t*)0x7fff001fefb5 = t292;
    *(uint8_t*)0x7fff001fefb4 = t293;
    *(uint8_t*)0x7fff001fefb3 = t294;
    *(uint8_t*)0x7fff001fefb2 = t295;
    *(uint8_t*)0x7fff001fefb1 = t296;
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

    // 0x14049259a: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x140fb7e89: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x140fb7e9a: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = 0x2a;
    *(uint8_t*)0x7fff001fefde = 0x5a;
    *(uint8_t*)0x7fff001fefdd = 0xc5;
    *(uint8_t*)0x7fff001fefdc = 0x6e;
    *(uint8_t*)0x7fff001fefdb = 0x90;
    *(uint8_t*)0x7fff001fefda = 0xd2;
    *(uint8_t*)0x7fff001fefd9 = 0xe6;
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1414530aa: push rbp
    *(uint8_t*)0x7fff001fee37 = t269;
    *(uint8_t*)0x7fff001fee36 = t270;
    *(uint8_t*)0x7fff001fee35 = t271;
    *(uint8_t*)0x7fff001fee34 = t272;
    *(uint8_t*)0x7fff001fee33 = t273;
    *(uint8_t*)0x7fff001fee32 = t274;
    *(uint8_t*)0x7fff001fee31 = t275;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1414530ca: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v2796;

    // 0x1414530da: cmp rdx, rax
    *(bytes<0>*)<sym> = 0xf9876589ded69097;

    // 0x1414530e0: mov qword ptr [rbp - 0x1e8], rcx
    *(uint64_t*)0x7fff001fec48 = v2826;

    // 0x1414530f4: cmp rdx, rax
    *(bytes<0>*)<sym> = 0xf9876589ded69098;

    // 0x141453112: mov qword ptr [rbp - 0xa0], rdi
    *(uint64_t*)0x7fff001fed90 = v2794;

    // 0x14145311f: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v2884;

    // 0x14145314d: mov qword ptr [rbp - 0x390], rdi
    *(uint8_t*)0x7fff001feaa7 = 0x0;
    *(uint8_t*)0x7fff001feaa6 = 0x0;
    *(uint8_t*)0x7fff001feaa5 = 0x0;
    *(uint8_t*)0x7fff001feaa4 = 0x0;
    *(uint8_t*)0x7fff001feaa3 = 0x0;
    *(uint8_t*)0x7fff001feaa2 = 0x0;
    *(uint8_t*)0x7fff001feaa1 = 0x0;
    *(uint64_t*)0x7fff001feaa0 = v2929;

    // 0x14145316a: mov qword ptr [rbp - 0x398], rdi
    *(uint8_t*)0x7fff001fea9f = t297;
    *(uint8_t*)0x7fff001fea9e = t298;
    *(uint8_t*)0x7fff001fea9d = t299;
    *(uint8_t*)0x7fff001fea9c = t300;
    *(uint8_t*)0x7fff001fea9b = t301;
    *(uint8_t*)0x7fff001fea9a = t302;
    *(uint8_t*)0x7fff001fea99 = t303;
    *(uint64_t*)0x7fff001fea98 = v2950;

    // 0x141453171: mov qword ptr [rbp - 0x1f0], r8
    *(uint64_t*)0x7fff001fec40 = v2792;

    // 0x141453190: cmp r8, 0x18
    *(bytes<0>*)<sym> = 0x400;

    // 0x14145319e: mov qword ptr [rbp - 0x148], r12
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x7f;
    *(uint8_t*)0x7fff001fecec = 0xff;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x1f;
    *(uint8_t*)0x7fff001fece9 = 0xee;
    *(uint64_t*)0x7fff001fece8 = v2673;

    // 0x1414531b2: mov qword ptr [rbp - 0x280], r8
    *(uint8_t*)0x7fff001febb7 = 0xb3;
    *(uint8_t*)0x7fff001febb6 = 0x60;
    *(uint8_t*)0x7fff001febb5 = 0x76;
    *(uint8_t*)0x7fff001febb4 = 0x79;
    *(uint8_t*)0x7fff001febb3 = 0x7c;
    *(uint8_t*)0x7fff001febb2 = 0xea;
    *(uint8_t*)0x7fff001febb1 = 0x7e;
    *(uint64_t*)0x7fff001febb0 = v3049;

    // 0x1414531be: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = t304;
    *(uint8_t*)0x7fff001fed16 = t305;
    *(uint8_t*)0x7fff001fed15 = t306;
    *(uint8_t*)0x7fff001fed14 = t307;
    *(uint8_t*)0x7fff001fed13 = t308;
    *(uint8_t*)0x7fff001fed12 = t309;
    *(uint8_t*)0x7fff001fed11 = t310;
    *(uint64_t*)0x7fff001fed10 = v3062;

    // 0x1414531ca: mov qword ptr [rbp - 0x128], rax
    *(uint64_t*)0x7fff001fed08 = v3075;

    // 0x1414531d6: mov qword ptr [rbp - 0x180], rax
    *(uint64_t*)0x7fff001fecb0 = v3088;

    // 0x1414531e2: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = t311;
    *(uint8_t*)0x7fff001fed6e = t312;
    *(uint8_t*)0x7fff001fed6d = t313;
    *(uint8_t*)0x7fff001fed6c = t314;
    *(uint8_t*)0x7fff001fed6b = t315;
    *(uint8_t*)0x7fff001fed6a = t316;
    *(uint8_t*)0x7fff001fed69 = t317;
    *(uint64_t*)0x7fff001fed68 = v3101;

    // 0x1414531ee: mov qword ptr [rbp - 0x1e0], rax
    *(uint64_t*)0x7fff001fec50 = v3114;

    // 0x1414531fa: mov qword ptr [rbp - 0x188], rax
    *(uint64_t*)0x7fff001feca8 = v3127;

    // 0x141453206: mov qword ptr [rbp - 0x190], rax
    *(uint64_t*)0x7fff001feca0 = v3140;

    // 0x141453212: mov qword ptr [rbp - 0x338], rax
    *(uint8_t*)0x7fff001feaff = 0x0;
    *(uint8_t*)0x7fff001feafe = 0x0;
    *(uint8_t*)0x7fff001feafd = 0x0;
    *(uint8_t*)0x7fff001feafc = 0x0;
    *(uint8_t*)0x7fff001feafb = 0x0;
    *(uint8_t*)0x7fff001feafa = 0x0;
    *(uint8_t*)0x7fff001feaf9 = 0x0;
    *(uint64_t*)0x7fff001feaf8 = v3153;

    // 0x141453221: mov qword ptr [rbp - 0x1c0], rax
    *(uint8_t*)0x7fff001fec77 = t318;
    *(uint8_t*)0x7fff001fec76 = t319;
    *(uint8_t*)0x7fff001fec75 = t320;
    *(uint8_t*)0x7fff001fec74 = t321;
    *(uint8_t*)0x7fff001fec73 = t322;
    *(uint8_t*)0x7fff001fec72 = t323;
    *(uint8_t*)0x7fff001fec71 = t324;
    *(uint64_t*)0x7fff001fec70 = v3166;

    // 0x141453230: mov qword ptr [rbp - 0xd8], rax
    *(uint64_t*)0x7fff001fed58 = v3179;

    // 0x14145323f: mov qword ptr [rbp - 0x198], rax
    *(uint64_t*)0x7fff001fec98 = v3192;

    // 0x14145324e: mov qword ptr [rbp - 0x268], rax
    *(uint8_t*)0x7fff001febcf = 0x0;
    *(uint8_t*)0x7fff001febce = 0x0;
    *(uint8_t*)0x7fff001febcd = 0x0;
    *(uint8_t*)0x7fff001febcc = 0x1;
    *(uint8_t*)0x7fff001febcb = 0x40;
    *(uint8_t*)0x7fff001febca = 0x0;
    *(uint8_t*)0x7fff001febc9 = 0x3d;
    *(uint64_t*)0x7fff001febc8 = v3205;

    // 0x14145325d: mov qword ptr [rbp - 0x350], rax
    *(uint8_t*)0x7fff001feae7 = 0x0;
    *(uint8_t*)0x7fff001feae6 = 0x0;
    *(uint8_t*)0x7fff001feae5 = 0x0;
    *(uint8_t*)0x7fff001feae4 = 0x0;
    *(uint8_t*)0x7fff001feae3 = 0x0;
    *(uint8_t*)0x7fff001feae2 = 0x0;
    *(uint8_t*)0x7fff001feae1 = 0x0;
    *(uint64_t*)0x7fff001feae0 = v3218;

    // 0x14145326c: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v3231;

    // 0x141453278: mov qword ptr [rbp - 0x1a8], rax
    *(uint8_t*)0x7fff001fec8f = t325;
    *(uint8_t*)0x7fff001fec8e = t326;
    *(uint8_t*)0x7fff001fec8d = t327;
    *(uint8_t*)0x7fff001fec8c = t328;
    *(uint8_t*)0x7fff001fec8b = t329;
    *(uint8_t*)0x7fff001fec8a = t330;
    *(uint8_t*)0x7fff001fec89 = t331;
    *(uint64_t*)0x7fff001fec88 = v3244;

    // 0x141453287: mov qword ptr [rbp - 0x260], rax
    *(uint8_t*)0x7fff001febd7 = t332;
    *(uint8_t*)0x7fff001febd6 = t333;
    *(uint8_t*)0x7fff001febd5 = t334;
    *(uint8_t*)0x7fff001febd4 = t335;
    *(uint8_t*)0x7fff001febd3 = t336;
    *(uint8_t*)0x7fff001febd2 = t337;
    *(uint8_t*)0x7fff001febd1 = t338;
    *(uint64_t*)0x7fff001febd0 = v3257;

    // 0x141453296: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = t339;
    *(uint8_t*)0x7fff001fed9e = t340;
    *(uint8_t*)0x7fff001fed9d = t341;
    *(uint8_t*)0x7fff001fed9c = t342;
    *(uint8_t*)0x7fff001fed9b = t343;
    *(uint8_t*)0x7fff001fed9a = t344;
    *(uint8_t*)0x7fff001fed99 = t345;
    *(uint64_t*)0x7fff001fed98 = v3270;

    // 0x1414532a5: mov qword ptr [rbp - 0x270], r8
    *(uint8_t*)0x7fff001febc7 = 0x0;
    *(uint8_t*)0x7fff001febc6 = 0x0;
    *(uint8_t*)0x7fff001febc5 = 0x0;
    *(uint8_t*)0x7fff001febc4 = 0x0;
    *(uint8_t*)0x7fff001febc3 = 0x0;
    *(uint8_t*)0x7fff001febc2 = 0x0;
    *(uint8_t*)0x7fff001febc1 = 0x0;
    *(uint64_t*)0x7fff001febc0 = v3283;

    // 0x1414532b4: mov qword ptr [rbp - 0x3a0], r8
    *(uint8_t*)0x7fff001fea97 = 0x0;
    *(uint8_t*)0x7fff001fea96 = 0x0;
    *(uint8_t*)0x7fff001fea95 = 0x0;
    *(uint8_t*)0x7fff001fea94 = 0x0;
    *(uint8_t*)0x7fff001fea93 = 0x0;
    *(uint8_t*)0x7fff001fea92 = 0x0;
    *(uint8_t*)0x7fff001fea91 = 0x0;
    *(uint64_t*)0x7fff001fea90 = v3296;

    // 0x1414532cb: mov qword ptr [rbp - 0x278], r8
    *(uint8_t*)0x7fff001febbf = 0x0;
    *(uint8_t*)0x7fff001febbe = 0x0;
    *(uint8_t*)0x7fff001febbd = 0x0;
    *(uint8_t*)0x7fff001febbc = 0x0;
    *(uint8_t*)0x7fff001febbb = 0x0;
    *(uint8_t*)0x7fff001febba = 0x0;
    *(uint8_t*)0x7fff001febb9 = 0x0;
    *(uint64_t*)0x7fff001febb8 = v3311;

    // 0x1414532da: mov qword ptr [rbp - 0x3a8], r8
    *(uint8_t*)0x7fff001fea8f = 0x0;
    *(uint8_t*)0x7fff001fea8e = 0x0;
    *(uint8_t*)0x7fff001fea8d = 0x0;
    *(uint8_t*)0x7fff001fea8c = 0x0;
    *(uint8_t*)0x7fff001fea8b = 0x0;
    *(uint8_t*)0x7fff001fea8a = 0x0;
    *(uint8_t*)0x7fff001fea89 = 0x0;
    *(uint64_t*)0x7fff001fea88 = v3324;

    // 0x141453318: cmp r10, 1
    *(bytes<0>*)<sym> = t346;

    // 0x14145331c: adc ebx, -1
    *(bytes<0>*)<sym> = t347;

    // 0x14145331f: sub ebx, r9d
    *(bytes<0>*)<sym> = t348;

    // 0x141453325: cmp r11, rcx
    *(bytes<0>*)<sym> = v3439;

    // 0x141453328: adc ebx, 0
    *(bytes<0>*)<sym> = t349;

    // 0x141453399: cmp r9, rcx
    *(bytes<0>*)<sym> = t350;

    // 0x14145339f: mov dword ptr [rbp - 0x224], ebx
    *(uint8_t*)0x7fff001fec0f = 0x0;
    *(uint8_t*)0x7fff001fec0e = 0x0;
    *(uint8_t*)0x7fff001fec0d = 0x0;
    *(uint8_t*)0x7fff001fec0c = t351;
    *(uint32_t*)0x7fff001fec0c = t352;

    // 0x1414533af: mov qword ptr [rbp - 0x258], rax
    *(uint8_t*)0x7fff001febdf = t353;
    *(uint8_t*)0x7fff001febde = t354;
    *(uint8_t*)0x7fff001febdd = t355;
    *(uint8_t*)0x7fff001febdc = t356;
    *(uint8_t*)0x7fff001febdb = t357;
    *(uint8_t*)0x7fff001febda = t358;
    *(uint8_t*)0x7fff001febd9 = t359;
    *(uint64_t*)0x7fff001febd8 = v3477;

    // 0x1414533de: mov qword ptr [rbp - 0x130], r14
    *(uint8_t*)0x7fff001fed07 = t360;
    *(uint8_t*)0x7fff001fed06 = t361;
    *(uint8_t*)0x7fff001fed05 = t362;
    *(uint8_t*)0x7fff001fed04 = t363;
    *(uint8_t*)0x7fff001fed03 = t364;
    *(uint8_t*)0x7fff001fed02 = t365;
    *(uint8_t*)0x7fff001fed01 = t366;
    *(uint64_t*)0x7fff001fed00 = v3575;

    // 0x1414533f2: cmp r11, rcx
    *(bytes<0>*)<sym> = t367;

    // 0x1414533f9: mov r14d, r9d
    *(bytes<0>*)<sym> = t368;

    // 0x1414533fc: mov dword ptr [rbp - 0x220], r9d
    *(uint8_t*)0x7fff001fec13 = 0x0;
    *(uint8_t*)0x7fff001fec12 = 0x0;
    *(uint8_t*)0x7fff001fec11 = 0x0;
    *(uint8_t*)0x7fff001fec10 = t369;
    *(uint32_t*)0x7fff001fec10 = t368;

    // 0x14145342f: and r9d, ebx
    *(bytes<0>*)<sym> = t370;

    // 0x14145343f: cmp r11, rcx
    *(bytes<0>*)<sym> = t371;

    // 0x14145344a: mov qword ptr [rbp - 0x320], rax
    *(uint8_t*)0x7fff001feb17 = 0x0;
    *(uint8_t*)0x7fff001feb16 = 0x0;
    *(uint8_t*)0x7fff001feb15 = 0x0;
    *(uint8_t*)0x7fff001feb14 = 0x0;
    *(uint8_t*)0x7fff001feb13 = 0x0;
    *(uint8_t*)0x7fff001feb12 = 0x0;
    *(uint8_t*)0x7fff001feb11 = 0x0;
    *(uint64_t*)0x7fff001feb10 = v3801;

    // 0x141453451: and r9d, eax
    *(bytes<0>*)<sym> = t372;

    // 0x14145345b: mov qword ptr [rbp - 0xf0], r9
    *(uint8_t*)0x7fff001fed47 = t373;
    *(uint8_t*)0x7fff001fed46 = t374;
    *(uint8_t*)0x7fff001fed45 = t375;
    *(uint8_t*)0x7fff001fed44 = t376;
    *(uint8_t*)0x7fff001fed43 = t377;
    *(uint8_t*)0x7fff001fed42 = t378;
    *(uint8_t*)0x7fff001fed41 = t379;
    *(uint64_t*)0x7fff001fed40 = v3815;

    // 0x141453500: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141453506: mov qword ptr [rbp - 0x388], rax
    *(uint8_t*)0x7fff001feaaf = 0x0;
    *(uint8_t*)0x7fff001feaae = 0x0;
    *(uint8_t*)0x7fff001feaad = 0x0;
    *(uint8_t*)0x7fff001feaac = 0x0;
    *(uint8_t*)0x7fff001feaab = 0x0;
    *(uint8_t*)0x7fff001feaaa = 0x0;
    *(uint8_t*)0x7fff001feaa9 = 0x0;
    *(uint64_t*)0x7fff001feaa8 = v4022;

    // 0x141453510: mov dword ptr [rbp - 0x208], ebx
    *(uint8_t*)0x7fff001fec2b = 0x0;
    *(uint8_t*)0x7fff001fec2a = 0x0;
    *(uint8_t*)0x7fff001fec29 = 0x0;
    *(uint8_t*)0x7fff001fec28 = 0x1;
    *(uint32_t*)0x7fff001fec28 = 0x1;

    // 0x141453523: mov qword ptr [rbp - 0xd0], r10
    *(uint64_t*)0x7fff001fed60 = v3938;

    // 0x14145354c: mov qword ptr [rbp - 0x50], r11
    *(uint64_t*)0x7fff001fede0 = v3996;

    // 0x14145355e: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141453564: mov qword ptr [rbp - 0x380], rax
    *(uint8_t*)0x7fff001feab7 = 0x0;
    *(uint8_t*)0x7fff001feab6 = 0x0;
    *(uint8_t*)0x7fff001feab5 = 0x0;
    *(uint8_t*)0x7fff001feab4 = 0x0;
    *(uint8_t*)0x7fff001feab3 = 0x0;
    *(uint8_t*)0x7fff001feab2 = 0x0;
    *(uint8_t*)0x7fff001feab1 = 0x0;
    *(uint64_t*)0x7fff001feab0 = v4148;

    // 0x141453571: mov dword ptr [rbp - 0x20c], edi
    *(uint8_t*)0x7fff001fec27 = 0x0;
    *(uint8_t*)0x7fff001fec26 = 0x0;
    *(uint8_t*)0x7fff001fec25 = 0x0;
    *(uint8_t*)0x7fff001fec24 = 0x1;
    *(uint32_t*)0x7fff001fec24 = 0x1;

    // 0x1414535b6: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1414535bc: mov qword ptr [rbp - 0x378], rax
    *(uint8_t*)0x7fff001feabf = 0x0;
    *(uint8_t*)0x7fff001feabe = 0x0;
    *(uint8_t*)0x7fff001feabd = 0x0;
    *(uint8_t*)0x7fff001feabc = 0x0;
    *(uint8_t*)0x7fff001feabb = 0x0;
    *(uint8_t*)0x7fff001feaba = 0x0;
    *(uint8_t*)0x7fff001feab9 = 0x0;
    *(uint64_t*)0x7fff001feab8 = v4256;

    // 0x1414535cb: mov dword ptr [rbp - 0x204], eax
    *(uint8_t*)0x7fff001fec2f = 0x0;
    *(uint8_t*)0x7fff001fec2e = 0x0;
    *(uint8_t*)0x7fff001fec2d = 0x0;
    *(uint8_t*)0x7fff001fec2c = 0x1;
    *(uint32_t*)0x7fff001fec2c = 0x1;

    // 0x1414535d3: mov qword ptr [rbp - 0xa8], rdi
    *(uint64_t*)0x7fff001fed88 = v4280;

    // 0x1414535dd: or r12d, edi
    *(bytes<0>*)<sym> = t380;

    // 0x1414535f5: mov qword ptr [rbp - 0xe8], r13
    *(uint64_t*)0x7fff001fed48 = v3849;

    // 0x141453654: mov qword ptr [rbp - 0x20], r15
    *(uint64_t*)0x7fff001fee10 = v2856;

    // 0x141453681: mov ebx, edi
    *(bytes<0>*)<sym> = t381;

    // 0x141453683: and ebx, 0x1443b63
    *(bytes<0>*)<sym> = t382;

    // 0x141453689: cmp r11, r8
    *(bytes<0>*)<sym> = t383;

    // 0x14145368c: mov r9d, ecx
    *(bytes<0>*)<sym> = t384;

    // 0x14145368f: adc r9d, 0
    *(bytes<0>*)<sym> = t385;

    // 0x141453696: cmp r11, r10
    *(bytes<0>*)<sym> = t386;

    // 0x141453699: sbb r9d, ebx
    *(bytes<0>*)<sym> = t387;

    // 0x1414536aa: mov qword ptr [rsi + r11], rax
    *(uint8_t*)0x7fff001feba7 = t388;
    *(uint8_t*)0x7fff001feba6 = t389;
    *(uint8_t*)0x7fff001feba5 = t390;
    *(uint8_t*)0x7fff001feba4 = t391;
    *(uint8_t*)0x7fff001feba3 = t392;
    *(uint8_t*)0x7fff001feba2 = t393;
    *(uint8_t*)0x7fff001feba1 = t394;
    *(uint64_t*)0x7fff001feba0 = v4541;

    // 0x1414536ae: add r9d, 0x4a21db1
    *(bytes<0>*)<sym> = t395;

    // 0x141453733: and edi, 0x70115f
    *(bytes<0>*)<sym> = t396;

    // 0x141453739: cmp r11, r8
    *(bytes<0>*)<sym> = t397;

    // 0x14145373c: adc ecx, 0
    *(bytes<0>*)<sym> = t398;

    // 0x141453742: cmp r11, r10
    *(bytes<0>*)<sym> = t399;

    // 0x141453745: sbb ecx, edi
    *(bytes<0>*)<sym> = t400;

    // 0x14145374e: mov qword ptr [rdx + rsi], r9
    *(uint8_t*)0x7fff001feba7 = t401;
    *(uint8_t*)0x7fff001feba6 = t402;
    *(uint8_t*)0x7fff001feba5 = t403;
    *(uint8_t*)0x7fff001feba4 = t404;
    *(uint8_t*)0x7fff001feba3 = t405;
    *(uint8_t*)0x7fff001feba2 = t406;
    *(uint8_t*)0x7fff001feba1 = t407;
    *(uint64_t*)0x7fff001feba0 = v4572;

    // 0x141453752: add ecx, 0x3808af
    *(bytes<0>*)<sym> = t408;

    // 0x14145375f: mov qword ptr [rbp - 0x370], rcx
    *(uint8_t*)0x7fff001feac7 = t409;
    *(uint8_t*)0x7fff001feac6 = t410;
    *(uint8_t*)0x7fff001feac5 = t411;
    *(uint8_t*)0x7fff001feac4 = t412;
    *(uint8_t*)0x7fff001feac3 = t413;
    *(uint8_t*)0x7fff001feac2 = t414;
    *(uint8_t*)0x7fff001feac1 = t415;
    *(uint64_t*)0x7fff001feac0 = v4770;

    // 0x141453766: mov qword ptr [rax + rsi], rcx
    *(uint8_t*)0x7fff001feba7 = t409;
    *(uint8_t*)0x7fff001feba6 = t410;
    *(uint8_t*)0x7fff001feba5 = t411;
    *(uint8_t*)0x7fff001feba4 = t412;
    *(uint8_t*)0x7fff001feba3 = t413;
    *(uint8_t*)0x7fff001feba2 = t414;
    *(uint8_t*)0x7fff001feba1 = t415;
    *(uint64_t*)0x7fff001feba0 = v4770;

    // 0x1414537c8: movdqu xmm0, xmmword ptr [rdx + rcx]
    *(bytes<0>*)<sym> = t416;

    // 0x14145384e: mov qword ptr [rbp - 0x140], rcx
    *(uint64_t*)0x7fff001fecf0 = v5016;

    // 0x14145387c: mov qword ptr [rbp - 0x248], rsi
    *(uint8_t*)0x7fff001febef = 0x0;
    *(uint8_t*)0x7fff001febee = 0x0;
    *(uint8_t*)0x7fff001febed = 0x0;
    *(uint8_t*)0x7fff001febec = 0x0;
    *(uint8_t*)0x7fff001febeb = 0x0;
    *(uint8_t*)0x7fff001febea = 0x0;
    *(uint8_t*)0x7fff001febe9 = 0x0;
    *(uint64_t*)0x7fff001febe8 = v5077;

    // 0x1414538ba: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v5141;

    // 0x141453932: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0x68;
    *(uint8_t*)0x7fff001fedc6 = 0xa6;
    *(uint8_t*)0x7fff001fedc5 = 0x51;
    *(uint8_t*)0x7fff001fedc4 = 0x47;
    *(uint64_t*)0x7fff001fedc0 = v5258;

    // 0x14145393d: mov qword ptr [rbp - 0x68], r10
    *(uint8_t*)0x7fff001fedcf = t417;
    *(uint8_t*)0x7fff001fedce = t418;
    *(uint8_t*)0x7fff001fedcd = t419;
    *(uint8_t*)0x7fff001fedcc = t420;
    *(uint8_t*)0x7fff001fedcb = t421;
    *(uint8_t*)0x7fff001fedca = t422;
    *(uint8_t*)0x7fff001fedc9 = t423;
    *(uint64_t*)0x7fff001fedc8 = v5276;

    // 0x14145394e: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0xff;
    *(uint8_t*)0x7fff001fedd6 = 0xff;
    *(uint8_t*)0x7fff001fedd5 = 0xff;
    *(uint8_t*)0x7fff001fedd4 = 0xff;
    *(uint64_t*)0x7fff001fedd0 = v5297;

    // 0x14145398a: cmp cl, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x14145398e: cmp sil, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x1414539a3: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v5451;

    // 0x1414539bd: mov qword ptr [rbp - 0xb8], rcx
    *(uint64_t*)0x7fff001fed78 = v5484;

    // 0x1414539e4: mov qword ptr [rbp - 0x368], rax
    *(uint8_t*)0x7fff001feacf = 0x0;
    *(uint8_t*)0x7fff001feace = 0x0;
    *(uint8_t*)0x7fff001feacd = 0x0;
    *(uint8_t*)0x7fff001feacc = 0x0;
    *(uint8_t*)0x7fff001feacb = 0x0;
    *(uint8_t*)0x7fff001feaca = 0x0;
    *(uint8_t*)0x7fff001feac9 = 0x0;
    *(uint64_t*)0x7fff001feac8 = v5547;

    // 0x1414539f5: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v5569;

    // 0x141453a07: mov qword ptr [rbp - 0x1d8], rdx
    *(uint64_t*)0x7fff001fec58 = v5598;

    // 0x141453a19: mov dword ptr [rbp - 0x23c], esi
    *(uint8_t*)0x7fff001febf7 = 0x0;
    *(uint8_t*)0x7fff001febf6 = 0x0;
    *(uint8_t*)0x7fff001febf5 = 0x0;
    *(uint8_t*)0x7fff001febf4 = 0x0;
    *(uint32_t*)0x7fff001febf4 = 0x0;

    // 0x141453a1f: cmp sil, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x141453a24: cmp cl, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x141453a2e: mov dword ptr [rbp - 0x238], eax
    *(uint8_t*)0x7fff001febfb = 0x0;
    *(uint8_t*)0x7fff001febfa = 0x0;
    *(uint8_t*)0x7fff001febf9 = 0x0;
    *(uint8_t*)0x7fff001febf8 = 0x0;
    *(uint32_t*)0x7fff001febf8 = 0x0;

    // 0x141453a74: mov qword ptr [rbp - 0xc0], rdx
    *(uint64_t*)0x7fff001fed70 = v5770;

    // 0x141453a84: mov qword ptr [rbp - 0x88], rdx
    *(uint64_t*)0x7fff001feda8 = v5797;

    // 0x141453a9a: mov qword ptr [rbp - 0x90], rdx
    *(uint64_t*)0x7fff001feda0 = v5834;

    // 0x141453ab2: mov qword ptr [rbp - 0xe0], rsi
    *(uint64_t*)0x7fff001fed50 = v5865;

    // 0x141453ac0: cmp cl, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x141453acd: mov dword ptr [rbp - 0x234], edi
    *(uint8_t*)0x7fff001febff = 0x0;
    *(uint8_t*)0x7fff001febfe = 0x0;
    *(uint8_t*)0x7fff001febfd = 0x0;
    *(uint8_t*)0x7fff001febfc = 0x0;
    *(uint32_t*)0x7fff001febfc = 0x0;

    // 0x141453ad3: cmp dil, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x141453adc: mov dword ptr [rbp - 0x230], eax
    *(uint8_t*)0x7fff001fec03 = 0x0;
    *(uint8_t*)0x7fff001fec02 = 0x0;
    *(uint8_t*)0x7fff001fec01 = 0x0;
    *(uint8_t*)0x7fff001fec00 = 0x0;
    *(uint32_t*)0x7fff001fec00 = 0x0;

    // 0x141453afe: mov qword ptr [rbp - 0x310], rcx
    *(uint8_t*)0x7fff001feb27 = 0x0;
    *(uint8_t*)0x7fff001feb26 = 0x0;
    *(uint8_t*)0x7fff001feb25 = 0x0;
    *(uint8_t*)0x7fff001feb24 = 0x0;
    *(uint8_t*)0x7fff001feb23 = 0x0;
    *(uint8_t*)0x7fff001feb22 = 0x0;
    *(uint8_t*)0x7fff001feb21 = 0x0;
    *(uint64_t*)0x7fff001feb20 = v5988;

    // 0x141453b26: mov dword ptr [rbp - 0x138], edx
    *(uint32_t*)0x7fff001fecf8 = 0x0;

    // 0x141453b38: mov dword ptr [rbp - 0x78], esi
    *(uint32_t*)0x7fff001fedb8 = 0x0;

    // 0x141453b46: mov byte ptr [rbp - 3], bl
    *(uint8_t*)0x7fff001fee2d = 0x0;

    // 0x141453b49: cmp bl, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x141453b4e: cmp cl, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x141453b5a: mov dword ptr [rbp - 0xf4], eax
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint32_t*)0x7fff001fed3c = 0x0;

    // 0x141453be8: mov qword ptr [rbp - 0x308], rax
    *(uint8_t*)0x7fff001feb2f = 0x0;
    *(uint8_t*)0x7fff001feb2e = 0x0;
    *(uint8_t*)0x7fff001feb2d = 0x0;
    *(uint8_t*)0x7fff001feb2c = 0x0;
    *(uint8_t*)0x7fff001feb2b = 0x0;
    *(uint8_t*)0x7fff001feb2a = 0x0;
    *(uint8_t*)0x7fff001feb29 = 0x0;
    *(uint64_t*)0x7fff001feb28 = v6324;

    // 0x141453bfc: mov qword ptr [rbp - 0x1c8], rbx
    *(uint64_t*)0x7fff001fec68 = v6250;

    // 0x141453c25: mov qword ptr [rbp - 0x1d0], r8
    *(uint64_t*)0x7fff001fec60 = v6306;

    // 0x141453c3e: mov qword ptr [rbp - 0x300], rcx
    *(uint8_t*)0x7fff001feb37 = 0x0;
    *(uint8_t*)0x7fff001feb36 = 0x0;
    *(uint8_t*)0x7fff001feb35 = 0x0;
    *(uint8_t*)0x7fff001feb34 = 0x0;
    *(uint8_t*)0x7fff001feb33 = 0x0;
    *(uint8_t*)0x7fff001feb32 = 0x0;
    *(uint8_t*)0x7fff001feb31 = 0x0;
    *(uint64_t*)0x7fff001feb30 = v6433;

    // 0x141453c89: mov qword ptr [rbp - 0x2f8], rdx
    *(uint8_t*)0x7fff001feb3f = 0x0;
    *(uint8_t*)0x7fff001feb3e = 0x0;
    *(uint8_t*)0x7fff001feb3d = 0x0;
    *(uint8_t*)0x7fff001feb3c = 0x0;
    *(uint8_t*)0x7fff001feb3b = 0x0;
    *(uint8_t*)0x7fff001feb3a = 0x0;
    *(uint8_t*)0x7fff001feb39 = 0x0;
    *(uint64_t*)0x7fff001feb38 = v6527;

    // 0x141453c98: mov dword ptr [rbp - 0x80], edx
    *(uint32_t*)0x7fff001fedb0 = 0x1;

    // 0x141453ca4: mov dword ptr [rbp - 0x1b0], ecx
    *(uint32_t*)0x7fff001fec80 = 0x0;

    // 0x141453cdf: mov dword ptr [rbp - 0x1b8], ebx
    *(uint32_t*)0x7fff001fec78 = 0x0;

    // 0x141453cef: cmp cl, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x141453cf3: cmp dl, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x141453d05: mov dword ptr [rbp - 0x44], ecx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint32_t*)0x7fff001fedec = 0x0;

    // 0x141453d3a: mov qword ptr [rbp - 0x250], rax
    *(uint8_t*)0x7fff001febe7 = 0x0;
    *(uint8_t*)0x7fff001febe6 = 0x0;
    *(uint8_t*)0x7fff001febe5 = 0x0;
    *(uint8_t*)0x7fff001febe4 = 0x0;
    *(uint8_t*)0x7fff001febe3 = 0x0;
    *(uint8_t*)0x7fff001febe2 = 0x0;
    *(uint8_t*)0x7fff001febe1 = 0x0;
    *(uint64_t*)0x7fff001febe0 = v6834;

    // 0x141453d4b: mov qword ptr [rbp - 0x1a0], rax
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x0;
    *(uint8_t*)0x7fff001fec94 = 0x0;
    *(uint64_t*)0x7fff001fec90 = v6856;

    // 0x141453d60: mov qword ptr [rbp - 0xb0], rdx
    *(uint64_t*)0x7fff001fed80 = v6885;

    // 0x141453d6e: cmp r8b, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x141453d7a: mov dword ptr [rbp - 0x214], esi
    *(uint8_t*)0x7fff001fec1f = 0x0;
    *(uint8_t*)0x7fff001fec1e = 0x0;
    *(uint8_t*)0x7fff001fec1d = 0x0;
    *(uint8_t*)0x7fff001fec1c = 0x0;
    *(uint32_t*)0x7fff001fec1c = 0x0;

    // 0x141453d80: cmp sil, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x141453d88: mov dword ptr [rbp - 0x210], eax
    *(uint8_t*)0x7fff001fec23 = 0x0;
    *(uint8_t*)0x7fff001fec22 = 0x0;
    *(uint8_t*)0x7fff001fec21 = 0x0;
    *(uint8_t*)0x7fff001fec20 = 0x0;
    *(uint32_t*)0x7fff001fec20 = 0x0;

    // 0x141453dcc: cmp dl, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x141453ddc: cmp sil, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x141453df6: mov qword ptr [rbp - 0x100], r9
    *(uint64_t*)0x7fff001fed30 = v6601;

    // 0x141453e04: mov qword ptr [rbp - 0x110], r14
    *(uint64_t*)0x7fff001fed20 = v6646;

    // 0x141453e27: mov qword ptr [rbp - 0x108], rdi
    *(uint64_t*)0x7fff001fed28 = v6590;

    // 0x141453e51: mov qword ptr [rbp - 0x118], r12
    *(uint64_t*)0x7fff001fed18 = v6563;

    // 0x141453e60: cmp dl, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x141453e6a: mov dword ptr [rbp - 0x22c], ebx
    *(uint8_t*)0x7fff001fec07 = 0x0;
    *(uint8_t*)0x7fff001fec06 = 0x0;
    *(uint8_t*)0x7fff001fec05 = 0x0;
    *(uint8_t*)0x7fff001fec04 = 0x0;
    *(uint32_t*)0x7fff001fec04 = 0x0;

    // 0x141453e70: cmp bl, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x141453e77: mov dword ptr [rbp - 0x228], eax
    *(uint8_t*)0x7fff001fec0b = 0x0;
    *(uint8_t*)0x7fff001fec0a = 0x0;
    *(uint8_t*)0x7fff001fec09 = 0x0;
    *(uint8_t*)0x7fff001fec08 = 0x0;
    *(uint32_t*)0x7fff001fec08 = 0x0;

    // 0x141453eac: cmp al, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x141453ebe: mov qword ptr [rbp - 0x360], rcx
    *(uint8_t*)0x7fff001fead7 = 0x0;
    *(uint8_t*)0x7fff001fead6 = 0x0;
    *(uint8_t*)0x7fff001fead5 = 0x0;
    *(uint8_t*)0x7fff001fead4 = 0x0;
    *(uint8_t*)0x7fff001fead3 = 0x0;
    *(uint8_t*)0x7fff001fead2 = 0x0;
    *(uint8_t*)0x7fff001fead1 = 0x0;
    *(uint64_t*)0x7fff001fead0 = v7498;

    // 0x141453ec5: cmp cl, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x141453ecd: mov qword ptr [rbp - 0x358], rax
    *(uint8_t*)0x7fff001feadf = 0x0;
    *(uint8_t*)0x7fff001feade = 0x0;
    *(uint8_t*)0x7fff001feadd = 0x0;
    *(uint8_t*)0x7fff001feadc = 0x0;
    *(uint8_t*)0x7fff001feadb = 0x0;
    *(uint8_t*)0x7fff001feada = 0x0;
    *(uint8_t*)0x7fff001fead9 = 0x0;
    *(uint64_t*)0x7fff001fead8 = v7532;

    // 0x141453f15: mov qword ptr [rbp - 0x348], rdx
    *(uint8_t*)0x7fff001feaef = 0x0;
    *(uint8_t*)0x7fff001feaee = 0x0;
    *(uint8_t*)0x7fff001feaed = 0x0;
    *(uint8_t*)0x7fff001feaec = 0x0;
    *(uint8_t*)0x7fff001feaeb = 0x0;
    *(uint8_t*)0x7fff001feaea = 0x0;
    *(uint8_t*)0x7fff001feae9 = 0x0;
    *(uint64_t*)0x7fff001feae8 = v7620;

    // 0x141453f1c: cmp dl, r15b
    *(bytes<0>*)<sym> = 0x0;

    // 0x141453f23: cmp r15b, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x141453f36: mov qword ptr [rbp - 0x340], rax
    *(uint8_t*)0x7fff001feaf7 = 0x0;
    *(uint8_t*)0x7fff001feaf6 = 0x0;
    *(uint8_t*)0x7fff001feaf5 = 0x0;
    *(uint8_t*)0x7fff001feaf4 = 0x0;
    *(uint8_t*)0x7fff001feaf3 = 0x0;
    *(uint8_t*)0x7fff001feaf2 = 0x0;
    *(uint8_t*)0x7fff001feaf1 = 0x0;
    *(uint64_t*)0x7fff001feaf0 = v7678;

    // 0x141453f94: mov qword ptr [rbp - 0x170], rsi
    *(uint64_t*)0x7fff001fecc0 = v7792;

    // 0x141453f9b: cmp sil, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x141453fa1: cmp al, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x141453fab: mov qword ptr [rbp - 0x160], rax
    *(uint64_t*)0x7fff001fecd0 = v7850;

    // 0x141453feb: cmp r8b, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x141453ff9: mov qword ptr [rbp - 0x1b8], rdx
    *(uint8_t*)0x7fff001fec7f = 0x0;
    *(uint8_t*)0x7fff001fec7e = 0x0;
    *(uint8_t*)0x7fff001fec7d = 0x0;
    *(uint8_t*)0x7fff001fec7c = 0x0;
    *(uint8_t*)0x7fff001fec7b = 0x0;
    *(uint8_t*)0x7fff001fec7a = 0x0;
    *(uint8_t*)0x7fff001fec79 = 0x0;
    *(uint64_t*)0x7fff001fec78 = v7960;

    // 0x141454000: cmp dl, r8b
    *(bytes<0>*)<sym> = 0x0;

    // 0x14145400b: mov qword ptr [rbp - 0x1b0], rax
    *(uint8_t*)0x7fff001fec87 = 0x0;
    *(uint8_t*)0x7fff001fec86 = 0x0;
    *(uint8_t*)0x7fff001fec85 = 0x0;
    *(uint8_t*)0x7fff001fec84 = 0x0;
    *(uint8_t*)0x7fff001fec83 = 0x0;
    *(uint8_t*)0x7fff001fec82 = 0x0;
    *(uint8_t*)0x7fff001fec81 = 0x0;
    *(uint64_t*)0x7fff001fec80 = v7994;

    // 0x14145407e: mov qword ptr [rbp - 0x28], r9
    *(uint64_t*)0x7fff001fee08 = v8128;

    // 0x141454093: cmp rax, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141454099: mov qword ptr [rbp - 0x2d8], rdx
    *(uint8_t*)0x7fff001feb5f = 0x0;
    *(uint8_t*)0x7fff001feb5e = 0x0;
    *(uint8_t*)0x7fff001feb5d = 0x0;
    *(uint8_t*)0x7fff001feb5c = 0x0;
    *(uint8_t*)0x7fff001feb5b = 0x0;
    *(uint8_t*)0x7fff001feb5a = 0x0;
    *(uint8_t*)0x7fff001feb59 = 0x0;
    *(uint64_t*)0x7fff001feb58 = v8174;

    // 0x1414540a4: mov dword ptr [rbp - 0x58], esi
    *(uint32_t*)0x7fff001fedd8 = 0x1;

    // 0x1414540e3: cmp sil, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x1414540ef: cmp al, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x14145411d: mov qword ptr [rbp - 0x318], rcx
    *(uint8_t*)0x7fff001feb1f = 0x0;
    *(uint8_t*)0x7fff001feb1e = 0x0;
    *(uint8_t*)0x7fff001feb1d = 0x0;
    *(uint8_t*)0x7fff001feb1c = 0x0;
    *(uint8_t*)0x7fff001feb1b = 0x0;
    *(uint8_t*)0x7fff001feb1a = 0x0;
    *(uint8_t*)0x7fff001feb19 = 0x0;
    *(uint64_t*)0x7fff001feb18 = v8382;

    // 0x141454129: mov dword ptr [rbp - 0x38], eax
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint8_t*)0x7fff001fedf8 = 0x0;
    *(uint32_t*)0x7fff001fedf8 = 0x0;

    // 0x14145412c: cmp al, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x141454137: cmp sil, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x141454146: mov dword ptr [rbp - 0x1a0], ecx
    *(uint8_t*)0x7fff001fec93 = 0x0;
    *(uint8_t*)0x7fff001fec92 = 0x0;
    *(uint8_t*)0x7fff001fec91 = 0x0;
    *(uint32_t*)0x7fff001fec90 = 0x0;

    // 0x141454196: mov dword ptr [rbp - 0x178], r12d
    *(uint32_t*)0x7fff001fecb8 = 0x0;

    // 0x14145419d: cmp r12b, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x1414541a3: cmp cl, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x1414541af: mov dword ptr [rbp - 0x168], ecx
    *(uint32_t*)0x7fff001fecc8 = 0x0;

    // 0x1414541f5: cmp dl, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x141454207: mov dword ptr [rbp - 0x21c], esi
    *(uint8_t*)0x7fff001fec17 = 0x0;
    *(uint8_t*)0x7fff001fec16 = 0x0;
    *(uint8_t*)0x7fff001fec15 = 0x0;
    *(uint8_t*)0x7fff001fec14 = 0x0;
    *(uint32_t*)0x7fff001fec14 = 0x0;

    // 0x14145420d: cmp sil, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x141454215: mov dword ptr [rbp - 0x218], ecx
    *(uint8_t*)0x7fff001fec1b = 0x0;
    *(uint8_t*)0x7fff001fec1a = 0x0;
    *(uint8_t*)0x7fff001fec19 = 0x0;
    *(uint8_t*)0x7fff001fec18 = 0x0;
    *(uint32_t*)0x7fff001fec18 = 0x0;

    // 0x14145423e: mov qword ptr [rbp - 0x2e0], rax
    *(uint8_t*)0x7fff001feb57 = 0x0;
    *(uint8_t*)0x7fff001feb56 = 0x0;
    *(uint8_t*)0x7fff001feb55 = 0x0;
    *(uint8_t*)0x7fff001feb54 = 0x0;
    *(uint8_t*)0x7fff001feb53 = 0x0;
    *(uint8_t*)0x7fff001feb52 = 0x0;
    *(uint8_t*)0x7fff001feb51 = 0x0;
    *(uint64_t*)0x7fff001feb50 = v8854;

    // 0x141454262: mov byte ptr [rbp - 1], al
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x141454265: cmp al, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x14145426b: cmp cl, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x141454277: mov qword ptr [rbp - 0x78], rcx
    *(uint64_t*)0x7fff001fedb8 = v8974;

    // 0x1414542aa: mov qword ptr [rbp - 0x2e8], rax
    *(uint8_t*)0x7fff001feb4f = 0x0;
    *(uint8_t*)0x7fff001feb4e = 0x0;
    *(uint8_t*)0x7fff001feb4d = 0x0;
    *(uint8_t*)0x7fff001feb4c = 0x0;
    *(uint8_t*)0x7fff001feb4b = 0x0;
    *(uint8_t*)0x7fff001feb4a = 0x0;
    *(uint8_t*)0x7fff001feb49 = 0x0;
    *(uint64_t*)0x7fff001feb48 = v9040;

    // 0x1414542de: mov byte ptr [rbp - 0x44], al
    *(uint8_t*)0x7fff001fedec = 0x0;

    // 0x1414542e1: cmp al, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x1414542e7: cmp cl, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x1414542f3: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v9173;

    // 0x141454340: cmp cl, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x141454358: mov qword ptr [rbp - 0x330], rax
    *(uint8_t*)0x7fff001feb07 = 0x0;
    *(uint8_t*)0x7fff001feb06 = 0x0;
    *(uint8_t*)0x7fff001feb05 = 0x0;
    *(uint8_t*)0x7fff001feb04 = 0x0;
    *(uint8_t*)0x7fff001feb03 = 0x0;
    *(uint8_t*)0x7fff001feb02 = 0x0;
    *(uint8_t*)0x7fff001feb01 = 0x0;
    *(uint64_t*)0x7fff001feb00 = v9293;

    // 0x14145435f: cmp al, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x141454374: mov qword ptr [rbp - 0x328], rcx
    *(uint8_t*)0x7fff001feb0f = 0x0;
    *(uint8_t*)0x7fff001feb0e = 0x0;
    *(uint8_t*)0x7fff001feb0d = 0x0;
    *(uint8_t*)0x7fff001feb0c = 0x0;
    *(uint8_t*)0x7fff001feb0b = 0x0;
    *(uint8_t*)0x7fff001feb0a = 0x0;
    *(uint8_t*)0x7fff001feb09 = 0x0;
    *(uint64_t*)0x7fff001feb08 = v9336;

    // 0x141454398: mov qword ptr [rbp - 0x2f0], rax
    *(uint8_t*)0x7fff001feb47 = 0x0;
    *(uint8_t*)0x7fff001feb46 = 0x0;
    *(uint8_t*)0x7fff001feb45 = 0x0;
    *(uint8_t*)0x7fff001feb44 = 0x0;
    *(uint8_t*)0x7fff001feb43 = 0x0;
    *(uint8_t*)0x7fff001feb42 = 0x0;
    *(uint8_t*)0x7fff001feb41 = 0x0;
    *(uint64_t*)0x7fff001feb40 = v9389;

    // 0x1414543c7: mov byte ptr [rbp - 2], al
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x1414543ca: cmp al, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1414543cf: cmp cl, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x1414543de: mov qword ptr [rbp - 0x88], rcx
    *(uint64_t*)0x7fff001feda8 = v9522;

    // 0x14145444a: mov qword ptr [rbp - 0x158], rax
    *(uint64_t*)0x7fff001fecd8 = v9636;

    // 0x141454460: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141454466: mov qword ptr [rbp - 0x2d0], rax
    *(uint8_t*)0x7fff001feb67 = 0x0;
    *(uint8_t*)0x7fff001feb66 = 0x0;
    *(uint8_t*)0x7fff001feb65 = 0x0;
    *(uint8_t*)0x7fff001feb64 = 0x0;
    *(uint8_t*)0x7fff001feb63 = 0x0;
    *(uint8_t*)0x7fff001feb62 = 0x0;
    *(uint8_t*)0x7fff001feb61 = 0x0;
    *(uint64_t*)0x7fff001feb60 = v9695;

    // 0x141454471: mov dword ptr [rbp - 0x200], r15d
    *(uint8_t*)0x7fff001fec33 = 0x0;
    *(uint8_t*)0x7fff001fec32 = 0x0;
    *(uint8_t*)0x7fff001fec31 = 0x0;
    *(uint8_t*)0x7fff001fec30 = 0x1;
    *(uint32_t*)0x7fff001fec30 = 0x1;

    // 0x1414544b9: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1414544bf: mov qword ptr [rbp - 0x2c8], rax
    *(uint8_t*)0x7fff001feb6f = 0x0;
    *(uint8_t*)0x7fff001feb6e = 0x0;
    *(uint8_t*)0x7fff001feb6d = 0x0;
    *(uint8_t*)0x7fff001feb6c = 0x0;
    *(uint8_t*)0x7fff001feb6b = 0x0;
    *(uint8_t*)0x7fff001feb6a = 0x0;
    *(uint8_t*)0x7fff001feb69 = 0x0;
    *(uint64_t*)0x7fff001feb68 = v9801;

    // 0x1414544c9: mov qword ptr [rbp - 0x90], rbx
    *(uint64_t*)0x7fff001feda0 = v9814;

    // 0x14145450d: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141454513: mov qword ptr [rbp - 0x2c0], rax
    *(uint8_t*)0x7fff001feb77 = 0x0;
    *(uint8_t*)0x7fff001feb76 = 0x0;
    *(uint8_t*)0x7fff001feb75 = 0x0;
    *(uint8_t*)0x7fff001feb74 = 0x0;
    *(uint8_t*)0x7fff001feb73 = 0x0;
    *(uint8_t*)0x7fff001feb72 = 0x0;
    *(uint8_t*)0x7fff001feb71 = 0x0;
    *(uint64_t*)0x7fff001feb70 = v9909;

    // 0x141454520: mov dword ptr [rbp - 0x1fc], edx
    *(uint8_t*)0x7fff001fec37 = 0x0;
    *(uint8_t*)0x7fff001fec36 = 0x0;
    *(uint8_t*)0x7fff001fec35 = 0x0;
    *(uint8_t*)0x7fff001fec34 = 0x1;
    *(uint32_t*)0x7fff001fec34 = 0x1;

    // 0x141454563: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141454569: mov qword ptr [rbp - 0xc0], rax
    *(uint64_t*)0x7fff001fed70 = v10015;

    // 0x141454576: mov dword ptr [rbp - 0x1f4], edx
    *(uint8_t*)0x7fff001fec3f = 0x0;
    *(uint8_t*)0x7fff001fec3e = 0x0;
    *(uint8_t*)0x7fff001fec3d = 0x0;
    *(uint8_t*)0x7fff001fec3c = 0x1;
    *(uint32_t*)0x7fff001fec3c = 0x1;

    // 0x1414545b9: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1414545bf: mov qword ptr [rbp - 0x2b8], rax
    *(uint8_t*)0x7fff001feb7f = 0x0;
    *(uint8_t*)0x7fff001feb7e = 0x0;
    *(uint8_t*)0x7fff001feb7d = 0x0;
    *(uint8_t*)0x7fff001feb7c = 0x0;
    *(uint8_t*)0x7fff001feb7b = 0x0;
    *(uint8_t*)0x7fff001feb7a = 0x0;
    *(uint8_t*)0x7fff001feb79 = 0x0;
    *(uint64_t*)0x7fff001feb78 = v10121;

    // 0x1414545cb: mov dword ptr [rbp - 0x1f8], edx
    *(uint8_t*)0x7fff001fec3b = 0x0;
    *(uint8_t*)0x7fff001fec3a = 0x0;
    *(uint8_t*)0x7fff001fec39 = 0x0;
    *(uint8_t*)0x7fff001fec38 = 0x1;
    *(uint32_t*)0x7fff001fec38 = 0x1;

    // 0x141454612: mov qword ptr [rbp - 0xb8], rdx
    *(uint8_t*)0x7fff001fed7f = t424;
    *(uint8_t*)0x7fff001fed7e = t425;
    *(uint8_t*)0x7fff001fed7d = t426;
    *(uint8_t*)0x7fff001fed7c = t427;
    *(uint8_t*)0x7fff001fed7b = t428;
    *(uint8_t*)0x7fff001fed7a = t429;
    *(uint8_t*)0x7fff001fed79 = t430;
    *(uint64_t*)0x7fff001fed78 = v10213;

    // 0x141454690: mov qword ptr [rbp - 0x150], rax
    *(uint8_t*)0x7fff001fece7 = 0xbf;
    *(uint8_t*)0x7fff001fece6 = 0xe0;
    *(uint8_t*)0x7fff001fece5 = 0x74;
    *(uint8_t*)0x7fff001fece4 = 0xf2;
    *(uint8_t*)0x7fff001fece3 = 0x7f;
    *(uint8_t*)0x7fff001fece2 = 0x16;
    *(uint8_t*)0x7fff001fece1 = 0xc3;
    *(uint64_t*)0x7fff001fece0 = v10353;

    // 0x1414546ce: mov qword ptr [rbp - 0xb0], rax
    *(uint64_t*)0x7fff001fed80 = v10441;

    // 0x141454741: mov dword ptr [rbp - 0x34], ecx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x69;
    *(uint8_t*)0x7fff001fedfd = 0x40;
    *(uint32_t*)0x7fff001fedfc = 0x6940c1;

    // 0x1414547d0: mov qword ptr [rbp - 0x2b0], rbx
    *(uint8_t*)0x7fff001feb87 = 0x0;
    *(uint8_t*)0x7fff001feb86 = 0x0;
    *(uint8_t*)0x7fff001feb85 = 0x0;
    *(uint8_t*)0x7fff001feb84 = 0x0;
    *(uint8_t*)0x7fff001feb83 = 0x0;
    *(uint8_t*)0x7fff001feb82 = 0x0;
    *(uint8_t*)0x7fff001feb81 = 0x0;
    *(uint64_t*)0x7fff001feb80 = v10511;

    // 0x141454803: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14145481a: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v10815;

    // 0x141454899: mov qword ptr [rbp - 0xb8], r10
    *(uint8_t*)0x7fff001fed7f = 0x9c;
    *(uint8_t*)0x7fff001fed7e = 0xf7;
    *(uint8_t*)0x7fff001fed7d = 0x30;
    *(uint8_t*)0x7fff001fed7c = 0xb0;
    *(uint8_t*)0x7fff001fed7b = 0x53;
    *(uint8_t*)0x7fff001fed7a = 0xc2;
    *(uint8_t*)0x7fff001fed79 = 0x5d;
    *(uint64_t*)0x7fff001fed78 = v10983;

    // 0x1414548e6: mov qword ptr [rbp - 0x2a0], rcx
    *(uint8_t*)0x7fff001feb97 = 0xf1;
    *(uint8_t*)0x7fff001feb96 = 0xbf;
    *(uint8_t*)0x7fff001feb95 = 0xdd;
    *(uint8_t*)0x7fff001feb94 = 0x87;
    *(uint8_t*)0x7fff001feb93 = 0xc7;
    *(uint8_t*)0x7fff001feb92 = 0x4e;
    *(uint8_t*)0x7fff001feb91 = 0x90;
    *(uint64_t*)0x7fff001feb90 = v11072;

    // 0x141454929: mov qword ptr [rbp - 0x2a8], rcx
    *(uint8_t*)0x7fff001feb8f = 0x5c;
    *(uint8_t*)0x7fff001feb8e = 0x9;
    *(uint8_t*)0x7fff001feb8d = 0x70;
    *(uint8_t*)0x7fff001feb8c = 0x7f;
    *(uint8_t*)0x7fff001feb8b = 0x64;
    *(uint8_t*)0x7fff001feb8a = 0x99;
    *(uint8_t*)0x7fff001feb89 = 0xa4;
    *(uint64_t*)0x7fff001feb88 = v11152;

    // 0x141454988: mov qword ptr [rbp - 0x298], rcx
    *(uint8_t*)0x7fff001feb9f = 0xab;
    *(uint8_t*)0x7fff001feb9e = 0x8f;
    *(uint8_t*)0x7fff001feb9d = 0x11;
    *(uint8_t*)0x7fff001feb9c = 0x4;
    *(uint8_t*)0x7fff001feb9b = 0x7c;
    *(uint8_t*)0x7fff001feb9a = 0x92;
    *(uint8_t*)0x7fff001feb99 = 0xf7;
    *(uint64_t*)0x7fff001feb98 = v11267;

    // 0x1414549b7: mov qword ptr [rbp - 0xe8], rsi
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v11325;

    // 0x1414549d5: mov qword ptr [rbp - 0x1d8], r15
    *(uint8_t*)0x7fff001fec5f = 0x6;
    *(uint8_t*)0x7fff001fec5e = 0xef;
    *(uint8_t*)0x7fff001fec5d = 0xe2;
    *(uint8_t*)0x7fff001fec5c = 0x4f;
    *(uint8_t*)0x7fff001fec5b = 0x28;
    *(uint8_t*)0x7fff001fec5a = 0x45;
    *(uint8_t*)0x7fff001fec59 = 0x1a;
    *(uint64_t*)0x7fff001fec58 = v11363;

    // 0x141454a86: mov qword ptr [rbp - 0x1c8], rsi
    *(uint8_t*)0x7fff001fec6f = 0x79;
    *(uint8_t*)0x7fff001fec6e = 0xb4;
    *(uint8_t*)0x7fff001fec6d = 0xf7;
    *(uint8_t*)0x7fff001fec6c = 0x5c;
    *(uint8_t*)0x7fff001fec6b = 0xb;
    *(uint8_t*)0x7fff001fec6a = 0x70;
    *(uint8_t*)0x7fff001fec69 = 0x1b;
    *(uint64_t*)0x7fff001fec68 = v11588;

    // 0x141454aa0: mov qword ptr [rbp - 0xe0], r13
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v10192;

    // 0x141454aef: mov qword ptr [rbp - 0x1d0], rsi
    *(uint8_t*)0x7fff001fec67 = 0x8d;
    *(uint8_t*)0x7fff001fec66 = 0xf1;
    *(uint8_t*)0x7fff001fec65 = 0xdb;
    *(uint8_t*)0x7fff001fec64 = 0x2;
    *(uint8_t*)0x7fff001fec63 = 0xb5;
    *(uint8_t*)0x7fff001fec62 = 0x33;
    *(uint8_t*)0x7fff001fec61 = 0x17;
    *(uint64_t*)0x7fff001fec60 = v11711;

    // 0x141454b02: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v11735;

    // 0x141454b8b: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v11899;

    // 0x141454ba3: cmp rdi, rcx
    *(bytes<0>*)<sym> = t431;

    // 0x141454be0: movups xmmword ptr [rcx + rsi], xmm1
    *(uint8_t*)0x7fff001fea7f = 0x0;
    *(uint8_t*)0x7fff001fea7e = 0x0;
    *(uint8_t*)0x7fff001fea7d = 0x0;
    *(uint8_t*)0x7fff001fea7c = 0x0;
    *(uint8_t*)0x7fff001fea7b = 0x0;
    *(uint8_t*)0x7fff001fea7a = 0x0;
    *(uint8_t*)0x7fff001fea79 = 0x0;
    *(uint8_t*)0x7fff001fea78 = 0x0;
    *(uint8_t*)0x7fff001fea77 = 0x0;
    *(uint8_t*)0x7fff001fea76 = 0x0;
    *(uint8_t*)0x7fff001fea75 = 0x0;
    *(uint8_t*)0x7fff001fea74 = 0x0;
    *(uint128_t*)0x7fff001fea70 = 0x0;

    // 0x141454bf8: cmp r11, rcx
    *(bytes<0>*)<sym> = t432;

    // 0x141454c3f: mov dword ptr [rcx + rsi], ebx
    *(uint8_t*)0x7fff001fea73 = 0x0;
    *(uint8_t*)0x7fff001fea72 = 0x69;
    *(uint8_t*)0x7fff001fea71 = 0x40;
    *(uint32_t*)0x7fff001fea70 = 0x6940c1;

    // 0x141454c56: cmp r11, rcx
    *(bytes<0>*)<sym> = t433;

    // 0x141454c5d: mov byte ptr [rbp - 0x34], sil
    *(uint8_t*)0x7fff001fedfc = t434;
    *(uint8_t*)0x7fff001fedfc = t434;

    // 0x141454cec: mov qword ptr [rbp - 0x1c0], r14
    *(uint8_t*)0x7fff001fec77 = t435;
    *(uint8_t*)0x7fff001fec76 = t436;
    *(uint8_t*)0x7fff001fec75 = t437;
    *(uint8_t*)0x7fff001fec74 = t438;
    *(uint8_t*)0x7fff001fec73 = t439;
    *(uint8_t*)0x7fff001fec72 = t440;
    *(uint8_t*)0x7fff001fec71 = t441;
    *(uint64_t*)0x7fff001fec70 = v12279;

    // 0x141454cfa: movzx r9d, r13b
    *(bytes<0>*)<sym> = t442;
    *(bytes<0>*)<sym> = t443;

    // 0x141454d0c: mov qword ptr [rbp - 0x28], r9
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v12317;

    // 0x141454d5f: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v12445;

    // 0x141454d69: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = 0x9;
    *(uint8_t*)0x7fff001fed06 = 0x93;
    *(uint8_t*)0x7fff001fed05 = 0x32;
    *(uint8_t*)0x7fff001fed04 = 0x78;
    *(uint8_t*)0x7fff001fed03 = 0xf4;
    *(uint8_t*)0x7fff001fed02 = 0x99;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v12469;

    // 0x141454dc1: mov qword ptr [rbp - 0x158], rbx
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v12554;

    // 0x141454ddc: mov qword ptr [rbp - 0xb0], rsi
    *(uint8_t*)0x7fff001fed87 = t444;
    *(uint8_t*)0x7fff001fed86 = t445;
    *(uint8_t*)0x7fff001fed85 = t446;
    *(uint8_t*)0x7fff001fed84 = t447;
    *(uint8_t*)0x7fff001fed83 = t448;
    *(uint8_t*)0x7fff001fed82 = t449;
    *(uint8_t*)0x7fff001fed81 = t450;
    *(uint64_t*)0x7fff001fed80 = v12592;

    // 0x141454e61: mov qword ptr [rbp - 0x160], r9
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v12634;

    // 0x141455068: mov qword ptr [rbp - 0x170], r9
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v13241;

    // 0x141455206: mov qword ptr [rbp - 0x178], r11
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0xff;
    *(uint8_t*)0x7fff001fecba = 0xff;
    *(uint8_t*)0x7fff001fecb9 = 0xff;
    *(uint64_t*)0x7fff001fecb8 = v13867;

    // 0x141455279: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v13996;

    // 0x14145530c: mov qword ptr [rbp - 0x168], rax
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v14140;

    // 0x14145535b: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v14239;

    // 0x1414553f6: mov qword ptr [rbp - 0x80], rcx
    *(uint64_t*)0x7fff001fedb0 = v14415;

    // 0x141455423: movzx esi, al
    *(bytes<0>*)<sym> = t451;
    *(bytes<0>*)<sym> = t452;

    // 0x14145542a: mov edx, dword ptr [rbp - 0x220]
    *(bytes<0>*)<sym> = t368;

    // 0x141455439: and ecx, dword ptr [rbp - 0x224]
    *(bytes<0>*)<sym> = t453;

    // 0x14145549f: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0xd2;
    *(uint8_t*)0x7fff001fedde = 0xb;
    *(uint8_t*)0x7fff001feddd = 0x30;
    *(uint8_t*)0x7fff001feddc = 0x19;
    *(uint8_t*)0x7fff001feddb = 0x3c;
    *(uint8_t*)0x7fff001fedda = 0x8d;
    *(uint8_t*)0x7fff001fedd9 = 0xd1;
    *(uint64_t*)0x7fff001fedd8 = v14646;

    // 0x1414554a6: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = 0xcc;
    *(uint8_t*)0x7fff001fede6 = 0x33;
    *(uint8_t*)0x7fff001fede5 = 0x10;
    *(uint8_t*)0x7fff001fede4 = 0xcf;
    *(uint8_t*)0x7fff001fede3 = 0xd9;
    *(uint8_t*)0x7fff001fede2 = 0x64;
    *(uint8_t*)0x7fff001fede1 = 0x58;
    *(uint64_t*)0x7fff001fede0 = v14665;

    // 0x141455510: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v14752;

    // 0x14145552c: mov qword ptr [rbp - 0x180], rcx
    *(uint8_t*)0x7fff001fecb7 = t454;
    *(uint8_t*)0x7fff001fecb6 = t455;
    *(uint8_t*)0x7fff001fecb5 = t456;
    *(uint8_t*)0x7fff001fecb4 = t457;
    *(uint8_t*)0x7fff001fecb3 = t458;
    *(uint8_t*)0x7fff001fecb2 = t459;
    *(uint8_t*)0x7fff001fecb1 = t460;
    *(uint64_t*)0x7fff001fecb0 = v14788;

    // 0x14145558c: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v14888;

    // 0x141455596: mov qword ptr [rbp - 0x1e0], rsi
    *(uint8_t*)0x7fff001fec57 = 0x0;
    *(uint8_t*)0x7fff001fec56 = 0x0;
    *(uint8_t*)0x7fff001fec55 = 0x0;
    *(uint8_t*)0x7fff001fec54 = 0x0;
    *(uint8_t*)0x7fff001fec53 = 0x0;
    *(uint8_t*)0x7fff001fec52 = 0x0;
    *(uint8_t*)0x7fff001fec51 = 0x0;
    *(uint64_t*)0x7fff001fec50 = v14907;

    // 0x1414555c2: mov qword ptr [rbp - 0x1e8], rdx
    *(uint8_t*)0x7fff001fec4f = 0x0;
    *(uint8_t*)0x7fff001fec4e = 0x0;
    *(uint8_t*)0x7fff001fec4d = 0x0;
    *(uint8_t*)0x7fff001fec4c = 0x0;
    *(uint8_t*)0x7fff001fec4b = 0x0;
    *(uint8_t*)0x7fff001fec4a = 0x0;
    *(uint8_t*)0x7fff001fec49 = 0x0;
    *(uint64_t*)0x7fff001fec48 = v14949;

    // 0x1414555da: mov qword ptr [rbp - 0x188], r9
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x0;
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0x0;
    *(uint64_t*)0x7fff001feca8 = v14981;

    // 0x1414555e8: mov qword ptr [rbp - 0x1f0], rax
    *(uint8_t*)0x7fff001fec47 = 0x0;
    *(uint8_t*)0x7fff001fec46 = 0x0;
    *(uint8_t*)0x7fff001fec45 = 0x60;
    *(uint8_t*)0x7fff001fec44 = 0x0;
    *(uint8_t*)0x7fff001fec43 = 0x0;
    *(uint8_t*)0x7fff001fec42 = 0x0;
    *(uint8_t*)0x7fff001fec41 = 0x4;
    *(uint64_t*)0x7fff001fec40 = v15003;

    // 0x14145563d: mov qword ptr [rbp - 0x108], rsi
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v15099;

    // 0x141455651: mov qword ptr [rbp - 0x190], rax
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint64_t*)0x7fff001feca0 = v15120;

    // 0x141455658: pshufd xmm1, xmm0, 0xee
    *(bytes<0>*)<sym> = t461;

    // 0x14145568b: mov qword ptr [rbp - 0x198], rax
    *(uint8_t*)0x7fff001fec9f = t462;
    *(uint8_t*)0x7fff001fec9e = t463;
    *(uint8_t*)0x7fff001fec9d = t464;
    *(uint8_t*)0x7fff001fec9c = t465;
    *(uint8_t*)0x7fff001fec9b = t466;
    *(uint8_t*)0x7fff001fec9a = t467;
    *(uint8_t*)0x7fff001fec99 = t468;
    *(uint64_t*)0x7fff001fec98 = v15185;

    // 0x141455695: mov qword ptr [rbp - 0xd8], r8
    *(uint8_t*)0x7fff001fed5f = t469;
    *(uint8_t*)0x7fff001fed5e = t470;
    *(uint8_t*)0x7fff001fed5d = t471;
    *(uint8_t*)0x7fff001fed5c = t472;
    *(uint8_t*)0x7fff001fed5b = t473;
    *(uint8_t*)0x7fff001fed5a = t474;
    *(uint8_t*)0x7fff001fed59 = t475;
    *(uint64_t*)0x7fff001fed58 = v15204;

    // 0x14145570a: mov qword ptr [rbp - 0x20], r11
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v14637;

    // 0x14145571e: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v15363;

    // 0x141455728: mov qword ptr [rbp - 0x30], r8
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v15382;

    // 0x14145577b: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t476;
    *(uint8_t*)0x7fff001fedb6 = t477;
    *(uint8_t*)0x7fff001fedb5 = t478;
    *(uint8_t*)0x7fff001fedb4 = t479;
    *(uint8_t*)0x7fff001fedb3 = t480;
    *(uint8_t*)0x7fff001fedb2 = t481;
    *(uint8_t*)0x7fff001fedb1 = t482;
    *(uint64_t*)0x7fff001fedb0 = v15459;

    // 0x1414557ff: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v15620;

    // 0x141455810: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v15650;

    // 0x141455d66: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v17280;

    // 0x141455e72: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v17601;

    // 0x141455f70: mov qword ptr [rbp - 0x118], rdx
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v17905;

    // 0x14145607b: mov qword ptr [rbp - 0x110], rsi
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v18219;

    // 0x141456188: mov dword ptr [rbp - 0x70], eax
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint32_t*)0x7fff001fedc0 = 0x1;

    // 0x1414561cb: mov dword ptr [rbp - 0x1a8], ecx
    *(uint8_t*)0x7fff001fec8b = 0x0;
    *(uint8_t*)0x7fff001fec8a = 0x0;
    *(uint8_t*)0x7fff001fec89 = 0x1;
    *(uint32_t*)0x7fff001fec88 = 0x1ff;

    // 0x141456296: mov dword ptr [rbp - 0x60], ecx
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint32_t*)0x7fff001fedd0 = 0x1;

    // 0x141456394: mov dword ptr [rbp - 0x68], ecx
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint32_t*)0x7fff001fedc8 = 0x1;

    // 0x141456496: mov dword ptr [rbp - 0x40], edx
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint8_t*)0x7fff001fedf0 = 0x1;
    *(uint32_t*)0x7fff001fedf0 = 0x1;

    // 0x14145659c: mov dword ptr [rbp - 0x3c], ecx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x1;
    *(uint32_t*)0x7fff001fedf4 = 0x1;

    // 0x1414569b9: mov qword ptr [rbp - 0x10], r8
    *(uint8_t*)0x7fff001fee27 = 0xa2;
    *(uint8_t*)0x7fff001fee26 = 0x8a;
    *(uint8_t*)0x7fff001fee25 = 0x8d;
    *(uint8_t*)0x7fff001fee24 = 0xaf;
    *(uint8_t*)0x7fff001fee23 = 0x7b;
    *(uint8_t*)0x7fff001fee22 = 0xb6;
    *(uint8_t*)0x7fff001fee21 = 0x94;
    *(uint64_t*)0x7fff001fee20 = v21033;

    // 0x1414569e4: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = t483;
    *(uint8_t*)0x7fff001fed66 = t484;
    *(uint8_t*)0x7fff001fed65 = t485;
    *(uint8_t*)0x7fff001fed64 = t486;
    *(uint8_t*)0x7fff001fed63 = t487;
    *(uint8_t*)0x7fff001fed62 = t488;
    *(uint8_t*)0x7fff001fed61 = t489;
    *(uint64_t*)0x7fff001fed60 = v21068;

    // 0x141456af2: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = t490;
    *(uint8_t*)0x7fff001fed9e = t491;
    *(uint8_t*)0x7fff001fed9d = t492;
    *(uint8_t*)0x7fff001fed9c = t493;
    *(uint8_t*)0x7fff001fed9b = t494;
    *(uint8_t*)0x7fff001fed9a = t495;
    *(uint8_t*)0x7fff001fed99 = t496;
    *(uint64_t*)0x7fff001fed98 = v21325;

    // 0x141456b34: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed97 = t497;
    *(uint8_t*)0x7fff001fed96 = t498;
    *(uint8_t*)0x7fff001fed95 = t499;
    *(uint8_t*)0x7fff001fed94 = t500;
    *(uint8_t*)0x7fff001fed93 = t501;
    *(uint8_t*)0x7fff001fed92 = t502;
    *(uint8_t*)0x7fff001fed91 = t503;
    *(uint64_t*)0x7fff001fed90 = v21374;

    // 0x141456f38: mov qword ptr [r15], rcx
    *(uint8_t*)0x7fff001fee47 = 0x9;
    *(uint8_t*)0x7fff001fee46 = 0x93;
    *(uint8_t*)0x7fff001fee45 = 0x32;
    *(uint8_t*)0x7fff001fee44 = 0x78;
    *(uint8_t*)0x7fff001fee43 = 0xf4;
    *(uint8_t*)0x7fff001fee42 = 0x99;
    *(uint8_t*)0x7fff001fee41 = 0x0;
    *(uint64_t*)0x7fff001fee40 = v22576;

    // 0x141456f42: mov qword ptr [r15 + 8], rcx
    *(uint8_t*)0x7fff001fee4f = t504;
    *(uint8_t*)0x7fff001fee4e = t505;
    *(uint8_t*)0x7fff001fee4d = t506;
    *(uint8_t*)0x7fff001fee4c = t507;
    *(uint8_t*)0x7fff001fee4b = t508;
    *(uint8_t*)0x7fff001fee4a = t509;
    *(uint8_t*)0x7fff001fee49 = t510;
    *(uint64_t*)0x7fff001fee48 = v22589;

    // 0x141456f4a: mov qword ptr [r15 + 0x10], rcx
    *(uint8_t*)0x7fff001fee57 = 0xd2;
    *(uint8_t*)0x7fff001fee56 = 0xb;
    *(uint8_t*)0x7fff001fee55 = 0x30;
    *(uint8_t*)0x7fff001fee54 = 0x19;
    *(uint8_t*)0x7fff001fee53 = 0x3c;
    *(uint8_t*)0x7fff001fee52 = 0x8d;
    *(uint8_t*)0x7fff001fee51 = 0xd1;
    *(uint64_t*)0x7fff001fee50 = v22602;

    // 0x141456f52: mov qword ptr [r15 + 0x18], rcx
    *(uint8_t*)0x7fff001fee5f = 0xcc;
    *(uint8_t*)0x7fff001fee5e = 0x33;
    *(uint8_t*)0x7fff001fee5d = 0x10;
    *(uint8_t*)0x7fff001fee5c = 0xcf;
    *(uint8_t*)0x7fff001fee5b = 0xd9;
    *(uint8_t*)0x7fff001fee5a = 0x64;
    *(uint8_t*)0x7fff001fee59 = 0x58;
    *(uint64_t*)0x7fff001fee58 = v22615;

    // 0x141456f5d: mov qword ptr [r15 + 0x30], rcx
    *(uint8_t*)0x7fff001fee77 = t511;
    *(uint8_t*)0x7fff001fee76 = t512;
    *(uint8_t*)0x7fff001fee75 = t513;
    *(uint8_t*)0x7fff001fee74 = t514;
    *(uint8_t*)0x7fff001fee73 = t515;
    *(uint8_t*)0x7fff001fee72 = t516;
    *(uint8_t*)0x7fff001fee71 = t517;
    *(uint64_t*)0x7fff001fee70 = v22628;

    // 0x141456f68: mov qword ptr [r15 + 0x40], rcx
    *(uint8_t*)0x7fff001fee87 = 0x0;
    *(uint8_t*)0x7fff001fee86 = 0x0;
    *(uint8_t*)0x7fff001fee85 = 0x0;
    *(uint8_t*)0x7fff001fee84 = 0x0;
    *(uint8_t*)0x7fff001fee83 = 0x0;
    *(uint8_t*)0x7fff001fee82 = 0x0;
    *(uint8_t*)0x7fff001fee81 = 0x0;
    *(uint64_t*)0x7fff001fee80 = v22641;

    // 0x141456f73: mov qword ptr [r15 + 0x38], rcx
    *(uint8_t*)0x7fff001fee7f = 0x0;
    *(uint8_t*)0x7fff001fee7e = 0x0;
    *(uint8_t*)0x7fff001fee7d = 0x0;
    *(uint8_t*)0x7fff001fee7c = 0x0;
    *(uint8_t*)0x7fff001fee7b = 0x0;
    *(uint8_t*)0x7fff001fee7a = 0x0;
    *(uint8_t*)0x7fff001fee79 = 0x0;
    *(uint64_t*)0x7fff001fee78 = v22654;

    // 0x141456f7e: mov qword ptr [r15 + 0x48], rcx
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x60;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x4;
    *(uint64_t*)0x7fff001fee88 = v22667;

    // 0x141456f89: mov qword ptr [r15 + 0x70], rcx
    *(uint8_t*)0x7fff001feeb7 = 0x0;
    *(uint8_t*)0x7fff001feeb6 = 0x0;
    *(uint8_t*)0x7fff001feeb5 = 0x0;
    *(uint8_t*)0x7fff001feeb4 = 0x0;
    *(uint8_t*)0x7fff001feeb3 = 0x0;
    *(uint8_t*)0x7fff001feeb2 = 0x0;
    *(uint8_t*)0x7fff001feeb1 = 0x0;
    *(uint64_t*)0x7fff001feeb0 = v22680;

    // 0x141456f94: mov qword ptr [r15 + 0x68], rcx
    *(uint8_t*)0x7fff001feeaf = 0x0;
    *(uint8_t*)0x7fff001feeae = 0x0;
    *(uint8_t*)0x7fff001feead = 0x0;
    *(uint8_t*)0x7fff001feeac = 0x0;
    *(uint8_t*)0x7fff001feeab = 0x0;
    *(uint8_t*)0x7fff001feeaa = 0x0;
    *(uint8_t*)0x7fff001feea9 = 0x0;
    *(uint64_t*)0x7fff001feea8 = v22693;

    // 0x141456f9f: mov qword ptr [r15 + 0xb8], rcx
    *(uint8_t*)0x7fff001feeff = t518;
    *(uint8_t*)0x7fff001feefe = t519;
    *(uint8_t*)0x7fff001feefd = t520;
    *(uint8_t*)0x7fff001feefc = t521;
    *(uint8_t*)0x7fff001feefb = t522;
    *(uint8_t*)0x7fff001feefa = t523;
    *(uint8_t*)0x7fff001feef9 = t524;
    *(uint64_t*)0x7fff001feef8 = v22706;

    // 0x141456fad: mov qword ptr [r15 + 0xb0], rcx
    *(uint8_t*)0x7fff001feef7 = t525;
    *(uint8_t*)0x7fff001feef6 = t526;
    *(uint8_t*)0x7fff001feef5 = t527;
    *(uint8_t*)0x7fff001feef4 = t528;
    *(uint8_t*)0x7fff001feef3 = t529;
    *(uint8_t*)0x7fff001feef2 = t530;
    *(uint8_t*)0x7fff001feef1 = t531;
    *(uint64_t*)0x7fff001feef0 = v22719;

    // 0x1414570cb: cmp rax, r11
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x1414570db: cmp rax, r9
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x1414570e5: mov qword ptr [r15 + 0xe0], rax
    *(uint8_t*)0x7fff001fef27 = 0x0;
    *(uint8_t*)0x7fff001fef26 = 0x0;
    *(uint8_t*)0x7fff001fef25 = 0x0;
    *(uint8_t*)0x7fff001fef24 = 0x0;
    *(uint8_t*)0x7fff001fef23 = 0x0;
    *(uint8_t*)0x7fff001fef22 = 0x0;
    *(uint8_t*)0x7fff001fef21 = 0x0;
    *(uint64_t*)0x7fff001fef20 = v23194;
```
