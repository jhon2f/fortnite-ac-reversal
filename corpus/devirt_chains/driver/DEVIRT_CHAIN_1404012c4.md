# Devirtualized pseudocode — chain driver_1404012c4

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1404012c4` |
| seed | `0x862edbe20e4c3225` |
| insns_emulated | `3517` |
| expected_insns | `851` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x773a0937462da288` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 845 |
| raw mem_writes | 6195 |
| stmts after lifting | 1976 |
| constant-only writes before fold | 1116 |
| constant-only writes after fold  | 1116 |
| byte-stores coalesced | 103 |
| stmts killed by DCE | 589 |
| CSE duplicate RHS avoided | 50 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.43 |

## Final register state (meta.final_regs)

```
   rax = 0x773a0937462d8e6c
   rcx = 0x2d4e287266b445b6
   rdx = 0x995ec93be2f725e9
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x773a0937462da28a
```

## CSE common sub-expressions

```
    t1 = (v2792 - v2840)
    t2 = (v2865 ^ v2403)
    t3 = (v2921 + v2913)
    t4 = (v2913 + v2055)
    t5 = concat(extract<63:8>(v2403), 0x0)
    t6 = (v3674 ^ v3672)
    t7 = (v3676 * v3672)
    t8 = (v3687 >> 0x3c)
    t9 = (v3696 >> 0x20)
   t10 = (v3698 >> (zext<64>(extract<7:0>(v3689)) & 0x3f))
   t11 = (v3705 ^ v3683)
   t12 = (v3730 * v3672)
   t13 = (v3743 ^ v3741)
   t14 = (v3745 * v3741)
   t15 = (v3756 >> 0x3c)
   t16 = (v3765 >> 0x20)
   t17 = (v3767 >> (zext<64>(extract<7:0>(v3758)) & 0x3f))
   t18 = (v3774 ^ v3752)
   t19 = (v3781 * v3741)
   t20 = (v3788 ^ v3737)
   t21 = (v3799 ^ v3792)
   t22 = (v3810 ^ v3808)
   t23 = (v3812 * v3808)
   t24 = (v3823 >> 0x3c)
   t25 = (v3832 >> 0x20)
   t26 = (v3834 >> (zext<64>(extract<7:0>(v3825)) & 0x3f))
   t27 = (v3841 ^ v3819)
   t28 = (v3848 * v3808)
   t29 = (v3855 ^ v3737)
   t30 = (v3866 ^ v3859)
   t31 = (v3868 | v3801)
   t32 = concat(extract<63:8>(v3801), ((v3935 == 1) ? 0x1 : 0x0))
   t33 = (v3941 ^ v3939)
   t34 = (v3943 * v3939)
   t35 = (v3954 >> 0x3c)
   t36 = (v3963 >> 0x20)
   t37 = (v3965 >> (zext<64>(extract<7:0>(v3956)) & 0x3f))
   t38 = (v3972 ^ v3950)
   t39 = (v3992 * v3939)
   t40 = concat(0x0, (0x1 & ((v3935 == 1) ? 0x1 : 0x0)))
   t41 = (v3999 ^ v3737)
   t42 = concat(0x0, ((v4032 == 1) ? 0x1 : 0x0))
   t43 = (v3087 ^ v4038)
   t44 = (v4040 * v4038)
   t45 = (v4051 >> 0x3c)
   t46 = (v4060 >> 0x20)
   t47 = (v4062 >> (zext<64>(extract<7:0>(v4053)) & 0x3f))
   t48 = zext<?>(v4077)
   t49 = zext<?>(v4080)
   t50 = (v4069 ^ v4047)
   t51 = (v4099 * v4038)
   t52 = (v4106 ^ v3737)
   t53 = (v4110 - v4117)
   t54 = (v4133 + v4125)
   t55 = (v4135 * v4081)
   t56 = (v4143 + v4117)
   t57 = (v4353 - v4147)
   t58 = (v4564 - v4147)
   t59 = (v4622 + v4574)
   t60 = (v4804 - v4796)
   t61 = (v5002 - v4147)
   t62 = (v5036 + v5028)
   t63 = (v4796 + v3018)
   t64 = (v5062 + v5054)
   t65 = (v5112 - v5104)
   t66 = (v5122 + v5114)
   t67 = (v5175 * v5124)
   t68 = (v5203 - v5177)
   t69 = (v5219 + v5211)
   t70 = (v5124 - v5177)
   t71 = (v5177 + v5231)
   t72 = (v5302 - v5300)
   t73 = (v5168 * v5304)
   t74 = (v5318 - v5300)
   t75 = (v5325 - v5312)
   t76 = (v5341 + v5333)
   t77 = (v5312 + v5300)
   t78 = (v5304 - v5312)
   t79 = (v5432 | v5152)
   t80 = (v5453 * v5446)
   t81 = (v5459 + v5455)
   t82 = (v5461 * v3315)
   t83 = (v5486 * v5488)
   t84 = (v5518 * v5488)
   t85 = (v5520 + v5231)
   t86 = (v5488 * v5498)
   t87 = (v5506 + v5566)
   t88 = (v5578 - v5566)
   t89 = (v5580 * v5539)
   t90 = (v5588 + v5570)
   t91 = (v5423 | v4081)
   t92 = (v5812 + v5613)
   t93 = (v5816 + v5613)
   t94 = (v5849 * v5851)
   t95 = (v5973 * v5851)
   t96 = (v6420 + v6442)
   t97 = (v6450 + v6435)
   t98 = (v6466 * v6468)
   t99 = -(v6476)
  t100 = (v6480 + v6470)
  t101 = (v6507 + v6442)
  t102 = (v6555 * v6563)
  t103 = (v6571 * v6488)
  t104 = (v6515 - v6578)
  t105 = (v6582 - v6476)
  t106 = (v6598 + v6590)
  t107 = (v6476 + v5871)
  t108 = (v6488 - v6578)
  t109 = (v6608 + v6578)
  t110 = (v6545 - v6565)
  t111 = (v6876 + v6868)
  t112 = (v6898 + v6890)
  t113 = (v6920 + v6912)
  t114 = (v6942 + v6565)
  t115 = (v6982 + v6974)
  t116 = (v6984 + v5076)
  t117 = (v7168 * v7166)
  t118 = (v7174 >> 0x20)
  t119 = (v7183 >> 0x3c)
  t120 = (v7176 >> (zext<64>(extract<7:0>(v7185)) & 0x3f))
  t121 = (v7192 ^ v7170)
  t122 = (v7199 * v7166)
  t123 = (v7206 ^ v7034)
  t124 = (v7230 * v7210)
  t125 = (v7236 ^ v7034)
  t126 = (v7238 ^ v7232)
  t127 = (v7210 * v7164)
  t128 = (v7256 - v7252)
  t129 = extract<63:56>(v2048)
  t130 = extract<55:48>(v2048)
  t131 = extract<47:40>(v2048)
  t132 = extract<39:32>(v2048)
  t133 = extract<31:24>(v2048)
  t134 = extract<23:16>(v2048)
  t135 = extract<15:8>(v2048)
  t136 = extract<63:56>(v2050)
  t137 = extract<55:48>(v2050)
  t138 = extract<47:40>(v2050)
  t139 = extract<39:32>(v2050)
  t140 = extract<31:24>(v2050)
  t141 = extract<23:16>(v2050)
  t142 = extract<15:8>(v2050)
  t143 = extract<63:56>(v2054)
  t144 = extract<55:48>(v2054)
  t145 = extract<47:40>(v2054)
  t146 = extract<39:32>(v2054)
  t147 = extract<31:24>(v2054)
  t148 = extract<23:16>(v2054)
  t149 = extract<15:8>(v2054)
  t150 = extract<63:56>(v2058)
  t151 = extract<55:48>(v2058)
  t152 = extract<47:40>(v2058)
  t153 = extract<39:32>(v2058)
  t154 = extract<31:24>(v2058)
  t155 = extract<23:16>(v2058)
  t156 = extract<15:8>(v2058)
  t157 = extract<63:56>(v2056)
  t158 = extract<55:48>(v2056)
  t159 = extract<47:40>(v2056)
  t160 = extract<39:32>(v2056)
  t161 = extract<31:24>(v2056)
  t162 = extract<23:16>(v2056)
  t163 = extract<15:8>(v2056)
  t164 = extract<63:56>(v2051)
  t165 = extract<55:48>(v2051)
  t166 = extract<47:40>(v2051)
  t167 = extract<39:32>(v2051)
  t168 = extract<31:24>(v2051)
  t169 = extract<23:16>(v2051)
  t170 = extract<15:8>(v2051)
  t171 = extract<63:56>(v2053)
  t172 = extract<55:48>(v2053)
  t173 = extract<47:40>(v2053)
  t174 = extract<39:32>(v2053)
  t175 = extract<31:24>(v2053)
  t176 = extract<23:16>(v2053)
  t177 = extract<15:8>(v2053)
  t178 = extract<63:56>(v2055)
  t179 = extract<55:48>(v2055)
  t180 = extract<47:40>(v2055)
  t181 = extract<39:32>(v2055)
  t182 = extract<31:24>(v2055)
  t183 = extract<23:16>(v2055)
  t184 = extract<15:8>(v2055)
  t185 = extract<63:56>(v2057)
  t186 = extract<55:48>(v2057)
  t187 = extract<47:40>(v2057)
  t188 = extract<39:32>(v2057)
  t189 = extract<31:24>(v2057)
  t190 = extract<23:16>(v2057)
  t191 = extract<15:8>(v2057)
  t192 = extract<63:56>(v2403)
  t193 = extract<55:48>(v2403)
  t194 = extract<47:40>(v2403)
  t195 = extract<39:32>(v2403)
  t196 = extract<31:24>(v2403)
  t197 = extract<23:16>(v2403)
  t198 = extract<15:8>(v2403)
  t199 = extract<63:56>(v2059)
  t200 = extract<55:48>(v2059)
  t201 = extract<47:40>(v2059)
  t202 = extract<39:32>(v2059)
  t203 = extract<31:24>(v2059)
  t204 = extract<23:16>(v2059)
  t205 = extract<15:8>(v2059)
  t206 = extract<63:56>(v2049)
  t207 = extract<55:48>(v2049)
  t208 = extract<47:40>(v2049)
  t209 = extract<39:32>(v2049)
  t210 = extract<31:24>(v2049)
  t211 = extract<23:16>(v2049)
  t212 = extract<15:8>(v2049)
  t213 = extract<63:56>(v2792)
  t214 = extract<55:48>(v2792)
  t215 = extract<47:40>(v2792)
  t216 = extract<39:32>(v2792)
  t217 = extract<31:24>(v2792)
  t218 = extract<23:16>(v2792)
  t219 = extract<15:8>(v2792)
  t220 = extract<63:56>(v2873)
  t221 = extract<55:48>(v2873)
  t222 = extract<47:40>(v2873)
  t223 = extract<39:32>(v2873)
  t224 = extract<31:24>(v2873)
  t225 = extract<23:16>(v2873)
  t226 = extract<15:8>(v2873)
  t227 = extract<63:56>(v2923)
  t228 = extract<55:48>(v2923)
  t229 = extract<47:40>(v2923)
  t230 = extract<39:32>(v2923)
  t231 = extract<31:24>(v2923)
  t232 = extract<23:16>(v2923)
  t233 = extract<15:8>(v2923)
  t234 = extract<63:56>(v2942)
  t235 = extract<55:48>(v2942)
  t236 = extract<47:40>(v2942)
  t237 = extract<39:32>(v2942)
  t238 = extract<31:24>(v2942)
  t239 = extract<23:16>(v2942)
  t240 = extract<15:8>(v2942)
  t241 = extract<63:56>(v3031)
  t242 = extract<55:48>(v3031)
  t243 = extract<47:40>(v3031)
  t244 = extract<39:32>(v3031)
  t245 = extract<31:24>(v3031)
  t246 = extract<23:16>(v3031)
  t247 = extract<15:8>(v3031)
  t248 = extract<63:56>(v3044)
  t249 = extract<55:48>(v3044)
  t250 = extract<47:40>(v3044)
  t251 = extract<39:32>(v3044)
  t252 = extract<31:24>(v3044)
  t253 = extract<23:16>(v3044)
  t254 = extract<15:8>(v3044)
  t255 = extract<63:56>(v3089)
  t256 = extract<55:48>(v3089)
  t257 = extract<47:40>(v3089)
  t258 = extract<39:32>(v3089)
  t259 = extract<31:24>(v3089)
  t260 = extract<23:16>(v3089)
  t261 = extract<15:8>(v3089)
  t262 = (v4010 - v4017)
  t263 = (0x1 & ((v3935 == 1) ? 0x1 : 0x0))
  t264 = zext<?>(v4076)
  t265 = (extract<31:0>(v4036) & v4077)
  t266 = extract<63:56>(v4081)
  t267 = extract<55:48>(v4081)
  t268 = extract<47:40>(v4081)
  t269 = extract<39:32>(v4081)
  t270 = extract<31:24>(v4080)
  t271 = extract<23:16>(v4080)
  t272 = extract<15:8>(v4080)
  t273 = extract<63:56>(v5076)
  t274 = extract<55:48>(v5076)
  t275 = extract<47:40>(v5076)
  t276 = extract<39:32>(v5076)
  t277 = extract<31:24>(v5076)
  t278 = extract<23:16>(v5076)
  t279 = extract<15:8>(v5076)
  t280 = extract<63:56>(v5281)
  t281 = extract<55:48>(v5281)
  t282 = extract<47:40>(v5281)
  t283 = extract<39:32>(v5281)
  t284 = extract<31:24>(v5281)
  t285 = extract<23:16>(v5281)
  t286 = extract<15:8>(v5281)
  t287 = extract<63:56>(v5387)
  t288 = extract<55:48>(v5387)
  t289 = extract<47:40>(v5387)
  t290 = extract<39:32>(v5387)
  t291 = extract<31:24>(v5387)
  t292 = extract<23:16>(v5387)
  t293 = extract<15:8>(v5387)
  t294 = extract<63:56>(v5469)
  t295 = extract<55:48>(v5469)
  t296 = extract<47:40>(v5469)
  t297 = extract<39:32>(v5469)
  t298 = extract<31:24>(v5469)
  t299 = extract<23:16>(v5469)
  t300 = extract<15:8>(v5469)
  t301 = extract<63:56>(v5592)
  t302 = extract<55:48>(v5592)
  t303 = extract<47:40>(v5592)
  t304 = extract<39:32>(v5592)
  t305 = extract<31:24>(v5592)
  t306 = extract<23:16>(v5592)
  t307 = extract<15:8>(v5592)
  t308 = extract<63:56>(v5820)
  t309 = extract<55:48>(v5820)
  t310 = extract<47:40>(v5820)
  t311 = extract<39:32>(v5820)
  t312 = extract<31:24>(v5820)
  t313 = extract<23:16>(v5820)
  t314 = extract<15:8>(v5820)
  t315 = extract<63:56>(v5871)
  t316 = extract<55:48>(v5871)
  t317 = extract<47:40>(v5871)
  t318 = extract<39:32>(v5871)
  t319 = extract<31:24>(v5871)
  t320 = extract<23:16>(v5871)
  t321 = extract<15:8>(v5871)
  t322 = extract<63:56>(v6302)
  t323 = extract<55:48>(v6302)
  t324 = extract<47:40>(v6302)
  t325 = extract<39:32>(v6302)
  t326 = extract<31:24>(v6302)
  t327 = extract<23:16>(v6302)
  t328 = extract<15:8>(v6302)
  t329 = extract<63:56>(v6315)
  t330 = extract<55:48>(v6315)
  t331 = extract<47:40>(v6315)
  t332 = extract<39:32>(v6315)
  t333 = extract<31:24>(v6315)
  t334 = extract<23:16>(v6315)
  t335 = extract<15:8>(v6315)
  t336 = extract<63:56>(v6328)
  t337 = extract<55:48>(v6328)
  t338 = extract<47:40>(v6328)
  t339 = extract<39:32>(v6328)
  t340 = extract<31:24>(v6328)
  t341 = extract<23:16>(v6328)
  t342 = extract<15:8>(v6328)
  t343 = extract<63:56>(v6341)
  t344 = extract<55:48>(v6341)
  t345 = extract<47:40>(v6341)
  t346 = extract<39:32>(v6341)
  t347 = extract<31:24>(v6341)
  t348 = extract<23:16>(v6341)
  t349 = extract<15:8>(v6341)
  t350 = extract<63:56>(v6354)
  t351 = extract<55:48>(v6354)
  t352 = extract<47:40>(v6354)
  t353 = extract<39:32>(v6354)
  t354 = extract<31:24>(v6354)
  t355 = extract<23:16>(v6354)
  t356 = extract<15:8>(v6354)
  t357 = extract<63:56>(v6367)
  t358 = extract<55:48>(v6367)
  t359 = extract<47:40>(v6367)
  t360 = extract<39:32>(v6367)
  t361 = extract<31:24>(v6367)
  t362 = extract<23:16>(v6367)
  t363 = extract<15:8>(v6367)
  t364 = extract<63:56>(v5839)
  t365 = extract<55:48>(v5839)
  t366 = extract<47:40>(v5839)
  t367 = extract<39:32>(v5839)
  t368 = extract<31:24>(v5839)
  t369 = extract<23:16>(v5839)
  t370 = extract<15:8>(v5839)
  t371 = extract<63:56>(v6660)
  t372 = extract<55:48>(v6660)
  t373 = extract<47:40>(v6660)
  t374 = extract<39:32>(v6660)
  t375 = extract<31:24>(v6660)
  t376 = extract<23:16>(v6660)
  t377 = extract<15:8>(v6660)
  t378 = extract<63:56>(v7040)
  t379 = extract<55:48>(v7040)
  t380 = extract<47:40>(v7040)
  t381 = extract<39:32>(v7040)
  t382 = extract<31:24>(v7040)
  t383 = extract<23:16>(v7040)
  t384 = extract<15:8>(v7040)
  t385 = extract<63:56>(v7048)
  t386 = extract<55:48>(v7048)
  t387 = extract<47:40>(v7048)
  t388 = extract<39:32>(v7048)
  t389 = extract<31:24>(v7048)
  t390 = extract<23:16>(v7048)
  t391 = extract<15:8>(v7048)
  t392 = extract<63:56>(v7080)
  t393 = extract<55:48>(v7080)
  t394 = extract<47:40>(v7080)
  t395 = extract<39:32>(v7080)
  t396 = extract<31:24>(v7080)
  t397 = extract<23:16>(v7080)
  t398 = extract<15:8>(v7080)
  t399 = extract<63:56>(v7078)
  t400 = extract<55:48>(v7078)
  t401 = extract<47:40>(v7078)
  t402 = extract<39:32>(v7078)
  t403 = extract<31:24>(v7078)
  t404 = extract<23:16>(v7078)
  t405 = extract<15:8>(v7078)
  t406 = extract<63:56>(v7084)
  t407 = extract<55:48>(v7084)
  t408 = extract<47:40>(v7084)
  t409 = extract<39:32>(v7084)
  t410 = extract<31:24>(v7084)
  t411 = extract<23:16>(v7084)
  t412 = extract<15:8>(v7084)
  t413 = extract<7:0>(v7258)
  t414 = (0x2 * extract<7:0>(v7258))
  t415 = (0x3 * extract<7:0>(v7258))
  t416 = (0x4 * extract<7:0>(v7258))
  t417 = (0x5 * extract<7:0>(v7258))
  t418 = (0x6 * extract<7:0>(v7258))
  t419 = (0x7 * extract<7:0>(v7258))
  t420 = (0x8 * extract<7:0>(v7258))
  t421 = (0x9 * extract<7:0>(v7258))
  t422 = (0xa * extract<7:0>(v7258))
  t423 = (0xb * extract<7:0>(v7258))
  t424 = (0xc * extract<7:0>(v7258))
  t425 = (0xd * extract<7:0>(v7258))
  t426 = (0xe * extract<7:0>(v7258))
  t427 = (0xf * extract<7:0>(v7258))
  t428 = (0x10 * extract<7:0>(v7258))
  t429 = (0x11 * extract<7:0>(v7258))
  t430 = (0x12 * extract<7:0>(v7258))
  t431 = (0x13 * extract<7:0>(v7258))
  t432 = (0x14 * extract<7:0>(v7258))
  t433 = (0x15 * extract<7:0>(v7258))
  t434 = (0x16 * extract<7:0>(v7258))
  t435 = (0x17 * extract<7:0>(v7258))
  t436 = (0x18 * extract<7:0>(v7258))
  t437 = (0x19 * extract<7:0>(v7258))
  t438 = (0x1a * extract<7:0>(v7258))
  t439 = (0x1b * extract<7:0>(v7258))
  t440 = (0x1c * extract<7:0>(v7258))
  t441 = (0x1d * extract<7:0>(v7258))
  t442 = (0x1e * extract<7:0>(v7258))
  t443 = (0x1f * extract<7:0>(v7258))
  t444 = (0x20 * extract<7:0>(v7258))
  t445 = (0x21 * extract<7:0>(v7258))
  t446 = (0x22 * extract<7:0>(v7258))
  t447 = (0x23 * extract<7:0>(v7258))
  t448 = (0x24 * extract<7:0>(v7258))
  t449 = (0x25 * extract<7:0>(v7258))
  t450 = (0x26 * extract<7:0>(v7258))
  t451 = (0x27 * extract<7:0>(v7258))
  t452 = (0x28 * extract<7:0>(v7258))
  t453 = (0x29 * extract<7:0>(v7258))
  t454 = (0x2a * extract<7:0>(v7258))
  t455 = (0x2b * extract<7:0>(v7258))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1413998da: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141dabb46: mov rbp, rsp
    rbp = v2770;

    // 0x141dabb50: mov rcx, qword ptr [r12 + 0x50]
    rcx = v2054;

    // 0x141dabb59: mov r10, qword ptr [r12 + 0x198]
    r10 = v2731;

    // 0x141dabb8d: sub rcx, rax
    rcx = t1;

    // 0x141dabbae: xor rsi, qword ptr [r12 + 0x150]
    rsi = t2;

    // 0x141dabbd8: mov rsi, qword ptr [r12 + 0xe8]
    rsi = v2051;

    // 0x141dabbe0: add rsi, rdx
    rsi = t3;

    // 0x141dabbe7: add rdx, qword ptr [r12 + 0x100]
    rdx = t4;

    // 0x141dabc10: seta bl
    rbx = t5;

    // 0x141dabc36: mov rdx, qword ptr [r12]
    rdx = v2710;

    // 0x141dabc41: mov rdx, qword ptr [r12 + 8]
    rdx = v2048;

    // 0x141dabc4a: mov rdx, qword ptr [r12 + 0x30]
    rdx = v2050;

    // 0x141dabc58: mov r15, qword ptr [r12 + 0xa8]
    r15 = v2315;

    // 0x141dabc60: mov rsi, qword ptr [r12 + 0xc0]
    rsi = v2390;

    // 0x141dabc6f: mov rdi, qword ptr [r12 + 0xf0]
    rdi = v2406;

    // 0x141dabc7b: mov r8, qword ptr [r12 + 0x158]
    r8 = v2059;

    // 0x141dabc83: mov r14, qword ptr [r12 + 0x170]
    r14 = v2049;

    // 0x141dabcdb: sub rax, rdx
    rax = v3180;

    // 0x141dabcee: add r11, rdx
    r11 = v3206;

    // 0x141dabcf9: add r11, r14
    r11 = v3214;

    // 0x141dabd2d: add r14, rdx
    r14 = v3282;

    // 0x141dabd41: mov rdi, r13
    rdi = v3057;

    // 0x141dabd44: mov r12, r13
    r12 = v3057;

    // 0x141dabd4e: mov rcx, r12
    rcx = v3326;

    // 0x141dabd55: mov rax, r12
    rax = v3326;

    // 0x141dabd5c: shr rax, cl
    rax = v3341;

    // 0x141dabd69: mov rdx, rdi
    rdx = v3315;

    // 0x141dabd73: mov rcx, rdx
    rcx = v3366;

    // 0x141dabd7a: mov rsi, rdx
    rsi = v3366;

    // 0x141dabdac: mov rdx, rdi
    rdx = v3315;

    // 0x141dabdb6: mov rcx, rdx
    rcx = v3445;

    // 0x141dabdbd: mov r12, rdx
    r12 = v3445;

    // 0x141dabde8: mov r12, rdi
    r12 = v3315;

    // 0x141dabdf9: mov rcx, r12
    rcx = v3523;

    // 0x141dabe00: mov r13, r12
    r13 = v3523;

    // 0x141dabe3a: mov rcx, rdi
    rcx = v3604;

    // 0x141dabe41: mov r13, rdi
    r13 = v3604;

    // 0x141dabe67: mov rdi, rdx
    rdi = v3668;

    // 0x141dabe74: mov rsi, r8
    rsi = v3087;

    // 0x141dabe77: xor rsi, rdx
    rsi = t6;

    // 0x141dabe7a: imul rsi, rdx
    rsi = t7;

    // 0x141dabe7e: mov rcx, rsi
    rcx = v3683;

    // 0x141dabe81: shr rcx, 0x3c
    rcx = t8;

    // 0x141dabe85: mov r12, rsi
    r12 = v3683;

    // 0x141dabe88: shr r12, 0x20
    r12 = t9;

    // 0x141dabe8c: shr r12, cl
    r12 = t10;

    // 0x141dabe95: xor r12, rsi
    r12 = t11;

    // 0x141dabe98: imul r12, rdx
    r12 = t12;

    // 0x141dabea6: mov rdx, r8
    rdx = v3087;

    // 0x141dabea9: xor rdx, rax
    rdx = t13;

    // 0x141dabeac: imul rdx, rax
    rdx = t14;

    // 0x141dabeb0: mov rcx, rdx
    rcx = v3752;

    // 0x141dabeb3: shr rcx, 0x3c
    rcx = t15;

    // 0x141dabeb7: mov rsi, rdx
    rsi = v3752;

    // 0x141dabeba: shr rsi, 0x20
    rsi = t16;

    // 0x141dabebe: shr rsi, cl
    rsi = t17;

    // 0x141dabec1: xor rsi, rdx
    rsi = t18;

    // 0x141dabec4: imul rsi, rax
    rsi = t19;

    // 0x141dabec8: xor rsi, r12
    rsi = t20;

    // 0x141dabed5: xor rdx, rsi
    rdx = t21;

    // 0x141dabee2: mov rsi, r8
    rsi = v3087;

    // 0x141dabee5: xor rsi, rax
    rsi = t22;

    // 0x141dabee8: imul rsi, rax
    rsi = t23;

    // 0x141dabeec: mov rcx, rsi
    rcx = v3819;

    // 0x141dabeef: shr rcx, 0x3c
    rcx = t24;

    // 0x141dabef3: mov r13, rsi
    r13 = v3819;

    // 0x141dabef6: shr r13, 0x20
    r13 = t25;

    // 0x141dabefa: shr r13, cl
    r13 = t26;

    // 0x141dabefd: xor r13, rsi
    r13 = t27;

    // 0x141dabf00: imul r13, rax
    r13 = t28;

    // 0x141dabf04: xor r13, r12
    r13 = t29;

    // 0x141dabf11: xor rcx, r13
    rcx = t30;

    // 0x141dabf23: mov r9, r10
    r9 = v2805;

    // 0x141dabf3c: sub rax, r15
    rax = v3916;

    // 0x141dabf3f: imul rax, rsi
    rax = v3918;

    // 0x141dabf43: or rcx, rdx
    rcx = t31;

    // 0x141dabf46: sete dl
    rdx = t32;

    // 0x141dabf53: mov r10, r8
    r10 = v3087;

    // 0x141dabf56: xor r10, rsi
    r10 = t33;

    // 0x141dabf59: imul r10, rsi
    r10 = t34;

    // 0x141dabf5d: mov rcx, r10
    rcx = v3950;

    // 0x141dabf60: shr rcx, 0x3c
    rcx = t35;

    // 0x141dabf64: mov r13, r10
    r13 = v3950;

    // 0x141dabf67: shr r13, 0x20
    r13 = t36;

    // 0x141dabf6b: shr r13, cl
    r13 = t37;

    // 0x141dabf7c: xor r13, r10
    r13 = t38;

    // 0x141dabf7f: imul r13, rsi
    r13 = t39;

    // 0x141dabf83: and dil, dl
    rdi = t40;

    // 0x141dabf86: xor r13, r12
    r13 = t41;

    // 0x141dabf98: sete dl
    rdx = t42;

    // 0x141dabf9b: mov r10, rdx
    r10 = v4034;

    // 0x141dabfa8: xor r8, rdx
    r8 = t43;

    // 0x141dabfab: imul r8, rdx
    r8 = t44;

    // 0x141dabfaf: mov rcx, r8
    rcx = v4047;

    // 0x141dabfb2: shr rcx, 0x3c
    rcx = t45;

    // 0x141dabfb6: mov rsi, r8
    rsi = v4047;

    // 0x141dabfb9: shr rsi, 0x20
    rsi = t46;

    // 0x141dabfbd: shr rsi, cl
    rsi = t47;

    // 0x141dabfc0: movzx ecx, dil
    rcx = t48;

    // 0x141dabfc4: and r10d, ecx
    r10 = t49;

    // 0x141dabfcb: xor rsi, r8
    rsi = t50;

    // 0x141dabfce: imul rsi, rdx
    rsi = t51;

    // 0x141dabfd2: xor rsi, r12
    rsi = t52;

    // 0x141dabfd5: add rax, r15
    rax = v3926;

    // 0x141dabfd8: sub rsi, rax
    rsi = t53;

    // 0x141dabfe5: add r14, rsi
    r14 = t54;

    // 0x141dabfe8: imul r14, r10
    r14 = t55;

    // 0x141dabfec: add r14, rax
    r14 = t56;

    // 0x141dabff9: mov r13, qword ptr [rbp - 0x78]
    r13 = v3074;

    // 0x141dabffd: mov rsi, r13
    rsi = v4157;

    // 0x141dac000: xor rsi, rdx
    rsi = v4155;

    // 0x141dac007: mov rcx, rsi
    rcx = v4168;

    // 0x141dac00e: mov rax, rsi
    rax = v4168;

    // 0x141dac025: mov rdi, r13
    rdi = v4157;

    // 0x141dac028: xor rdi, rsi
    rdi = v4204;

    // 0x141dac02f: mov rcx, rdi
    rcx = v4215;

    // 0x141dac036: mov r11, rdi
    r11 = v4215;

    // 0x141dac058: mov rsi, r13
    rsi = v4157;

    // 0x141dac05b: xor rsi, rdx
    rsi = v4266;

    // 0x141dac062: mov rcx, rsi
    rcx = v4277;

    // 0x141dac069: mov rdi, rsi
    rdi = v4277;

    // 0x141dac097: mov r12, r9
    r12 = v3894;

    // 0x141dac0a9: sub r10, r14
    r10 = t57;

    // 0x141dac0c7: mov rsi, r13
    rsi = v4157;

    // 0x141dac0ca: xor rsi, rdx
    rsi = v4389;

    // 0x141dac0d1: mov rcx, rsi
    rcx = v4400;

    // 0x141dac0d8: mov rdi, rsi
    rdi = v4400;

    // 0x141dac100: mov rdi, rdx
    rdi = v4471;

    // 0x141dac10d: mov rsi, r13
    rsi = v4157;

    // 0x141dac110: xor rsi, rdx
    rsi = v4475;

    // 0x141dac117: mov rcx, rsi
    rcx = v4486;

    // 0x141dac11e: mov r9, rsi
    r9 = v4486;

    // 0x141dac142: mov rax, r9
    rax = v4546;

    // 0x141dac145: sub rax, r14
    rax = t58;

    // 0x141dac148: sub rax, r10
    rax = v4566;

    // 0x141dac155: mov rsi, r13
    rsi = v4157;

    // 0x141dac158: xor rsi, rdx
    rsi = v4582;

    // 0x141dac15f: mov rcx, rsi
    rcx = v4593;

    // 0x141dac166: mov r11, rsi
    r11 = v4593;

    // 0x141dac17a: add r9, rax
    r9 = t59;

    // 0x141dac18e: mov rdx, r13
    rdx = v4157;

    // 0x141dac191: xor rdx, rax
    rdx = v4643;

    // 0x141dac198: mov rcx, rdx
    rcx = v4654;

    // 0x141dac19f: mov rsi, rdx
    rsi = v4654;

    // 0x141dac1ca: mov rdx, r13
    rdx = v4157;

    // 0x141dac1cd: mov r15, r13
    r15 = v4157;

    // 0x141dac1d0: xor rdx, rax
    rdx = v4710;

    // 0x141dac1d7: mov rcx, rdx
    rcx = v4723;

    // 0x141dac1de: mov rsi, rdx
    rsi = v4723;

    // 0x141dac206: mov r13, qword ptr [rbp - 0x18]
    r13 = v2838;

    // 0x141dac211: add rax, r14
    rax = v4147;

    // 0x141dac21e: sub rdx, rax
    rdx = t60;

    // 0x141dac23d: mov rdi, r15
    rdi = v4714;

    // 0x141dac240: mov rsi, r15
    rsi = v4714;

    // 0x141dac243: xor rdi, r8
    rdi = v4840;

    // 0x141dac24a: mov rcx, rdi
    rcx = v4853;

    // 0x141dac251: mov r15, rdi
    r15 = v4853;

    // 0x141dac286: xor rsi, r8
    rsi = v4926;

    // 0x141dac28d: mov rcx, rsi
    rcx = v4935;

    // 0x141dac294: mov r15, rsi
    r15 = v4935;

    // 0x141dac2b5: mov rcx, r15
    rcx = v4984;

    // 0x141dac2b8: sub rcx, r14
    rcx = t61;

    // 0x141dac2bb: sub rcx, r10
    rcx = v5004;

    // 0x141dac2be: sub rcx, r9
    rcx = v5012;

    // 0x141dac2c1: sub rcx, rdx
    rcx = v5020;

    // 0x141dac2ce: add rsi, rcx
    rsi = t62;

    // 0x141dac2d1: add rax, qword ptr [rbp - 0xa0]
    rax = t63;

    // 0x141dac2d8: add rax, rdx
    rax = v5046;

    // 0x141dac2e5: add rcx, rax
    rcx = t64;

    // 0x141dac2ec: add rcx, rsi
    rcx = v5064;

    // 0x141dac307: mov rax, qword ptr [rbp - 0x20]
    rax = v3031;

    // 0x141dac30b: sub rax, r10
    rax = t65;

    // 0x141dac318: add r9, rax
    r9 = t66;

    // 0x141dac324: or rax, qword ptr [rbp - 0xc0]
    rax = v3106;

    // 0x141dac32b: mov rdx, qword ptr [rbp - 0x50]
    rdx = v4081;

    // 0x141dac32f: or rdx, qword ptr [rbp - 0x10]
    rdx = v5150;

    // 0x141dac333: mov r11, qword ptr [rbp - 0x70]
    r11 = v4363;

    // 0x141dac337: or rax, r11
    rax = v5159;

    // 0x141dac33a: or rax, rdx
    rax = v5152;

    // 0x141dac33d: mov r14, rax
    r14 = v5168;

    // 0x141dac340: imul r14, r9
    r14 = t67;

    // 0x141dac351: mov rbx, r12
    rbx = v4342;

    // 0x141dac35b: sub rsi, r14
    rsi = t68;

    // 0x141dac368: add rdi, rsi
    rdi = t69;

    // 0x141dac378: mov r12, qword ptr [rbp - 0x40]
    r12 = v4814;

    // 0x141dac380: sub r9, r14
    r9 = t70;

    // 0x141dac383: sub r9, rdi
    r9 = v5245;

    // 0x141dac386: add r14, r8
    r14 = t71;

    // 0x141dac389: add r14, rdi
    r14 = v5261;

    // 0x141dac390: add r14, r9
    r14 = v5269;

    // 0x141dac397: mov r9, qword ptr [rbp - 0x28]
    r9 = v2873;

    // 0x141dac39b: mov r10, qword ptr [rbp - 0x58]
    r10 = v3044;

    // 0x141dac39f: sub r10, r9
    r10 = t72;

    // 0x141dac3a2: imul rax, r10
    rax = t73;

    // 0x141dac3b3: sub rsi, r9
    rsi = t74;

    // 0x141dac3b6: sub rsi, rax
    rsi = t75;

    // 0x141dac3c3: add rdi, rsi
    rdi = t76;

    // 0x141dac3c6: lea rsi, [rax + r9]
    rsi = t77;

    // 0x141dac3ca: sub r10, rax
    r10 = t78;

    // 0x141dac3d1: add rsi, rdi
    rsi = v5351;

    // 0x141dac3d4: mov rax, r10
    rax = v5353;

    // 0x141dac3d7: sub rax, rdi
    rax = v5373;

    // 0x141dac3de: add rax, rsi
    rax = v5365;

    // 0x141dac3e5: mov rdi, r12
    rdi = v5239;

    // 0x141dac3e8: or rdi, r11
    rdi = v5159;

    // 0x141dac3eb: mov r12, r11
    r12 = v5159;

    // 0x141dac3ee: mov r10, qword ptr [rbp - 0x48]
    r10 = v3712;

    // 0x141dac3f2: mov rax, r10
    rax = v5417;

    // 0x141dac3f5: mov r14, qword ptr [rbp - 0x88]
    r14 = v3898;

    // 0x141dac3fc: or rax, r14
    rax = v5421;

    // 0x141dac3ff: mov rsi, rax
    rsi = v5423;

    // 0x141dac402: or rsi, rdi
    rsi = v5430;

    // 0x141dac405: or rsi, rdx
    rsi = t79;

    // 0x141dac408: or rsi, r13
    rsi = v5439;

    // 0x141dac415: imul r9, rsi
    r9 = t80;

    // 0x141dac423: add rsi, r9
    rsi = t81;

    // 0x141dac426: imul rsi, qword ptr [rbp - 0xb8]
    rsi = t82;

    // 0x141dac440: mov r15, qword ptr [rbp - 0x60]
    r15 = v2792;

    // 0x141dac444: imul r11, r15
    r11 = t83;

    // 0x141dac456: mov r9, r10
    r9 = v5494;

    // 0x141dac45d: add r9, r11
    r9 = v5490;

    // 0x141dac468: imul rsi, r15
    rsi = t84;

    // 0x141dac46c: add rsi, r8
    rsi = t85;

    // 0x141dac46f: or rdi, r13
    rdi = v4966;

    // 0x141dac472: or rdi, rdx
    rdi = v5152;

    // 0x141dac475: imul r15, rbx
    r15 = t86;

    // 0x141dac479: add rsi, r10
    rsi = v5524;

    // 0x141dac47c: add r15, r10
    r15 = v5546;

    // 0x141dac47f: imul rsi, r14
    rsi = v5550;

    // 0x141dac483: add r9, rsi
    r9 = t87;

    // 0x141dac486: mov rdx, r15
    rdx = v5558;

    // 0x141dac489: sub rdx, rsi
    rdx = t88;

    // 0x141dac48c: imul rdx, rdi
    rdx = t89;

    // 0x141dac490: add rdx, r9
    rdx = t90;

    // 0x141dac4b3: mov r15, qword ptr [rbp - 0x78]
    r15 = v3074;

    // 0x141dac4bb: or rax, qword ptr [rbp - 0x50]
    rax = t91;

    // 0x141dac4cd: mov rdi, rax
    rdi = v5638;

    // 0x141dac4d4: add rdi, r8
    rdi = v5627;

    // 0x141dac4ed: add r8, r10
    r8 = v5666;

    // 0x141dac505: add rsi, rax
    rsi = v5687;

    // 0x141dac508: add r9, rax
    r9 = v5681;

    // 0x141dac50b: mov rax, qword ptr [rbp - 0x10]
    rax = v4517;

    // 0x141dac50f: or rax, r12
    rax = v5415;

    // 0x141dac51a: add rdi, rsi
    rdi = v5735;

    // 0x141dac51d: sub r9, rsi
    r9 = v5707;

    // 0x141dac527: mov rax, r13
    rax = v4966;

    // 0x141dac52a: or rax, qword ptr [rbp - 0x40]
    rax = v4814;

    // 0x141dac532: add r9, rdi
    r9 = v5739;

    // 0x141dac540: or r11, r13
    r11 = v5796;

    // 0x141dac543: mov rax, qword ptr [rbp - 0x68]
    rax = v2923;

    // 0x141dac547: imul rax, r11
    rax = v5810;

    // 0x141dac54b: imul r11, qword ptr [rbp - 0xd0]
    r11 = v2942;

    // 0x141dac553: add rax, rdx
    rax = t92;

    // 0x141dac55a: add r11, rdx
    r11 = t93;

    // 0x141dac56b: mov r10, qword ptr [rbp - 0x90]
    r10 = v3089;

    // 0x141dac572: imul rcx, r10
    rcx = t94;

    // 0x141dac576: mov r14, qword ptr [rbp - 0x48]
    r14 = v3712;

    // 0x141dac588: mov rdx, r14
    rdx = v5859;

    // 0x141dac58f: add rdx, rcx
    rdx = v5853;

    // 0x141dac5b0: mov rsi, r15
    rsi = v5625;

    // 0x141dac5c1: mov rax, rsi
    rax = v5922;

    // 0x141dac5c7: mov r13, rax
    r13 = v5933;

    // 0x141dac5de: mov rax, rcx
    rax = v5896;

    // 0x141dac5e4: mov rsi, rax
    rsi = v5956;

    // 0x141dac5e7: mov rdi, rdx
    rdi = v5957;

    // 0x141dac5f1: imul r15, r10
    r15 = t95;

    // 0x141dac5f5: add rsi, r13
    rsi = v5938;

    // 0x141dac625: mov rcx, rsi
    rcx = v5979;

    // 0x141dac632: mov r10, rsi
    r10 = v5979;

    // 0x141dac665: mov rax, rsi
    rax = v5979;

    // 0x141dac6a2: mov r13, qword ptr [rbp - 0xd8]
    r13 = v2673;

    // 0x141dac6a9: mov rcx, qword ptr [rbp - 0x18]
    rcx = v5076;

    // 0x141dac6b1: mov rcx, qword ptr [rbp - 0x20]
    rcx = v5281;

    // 0x141dac6b9: mov rcx, qword ptr [rbp - 0x58]
    rcx = v5387;

    // 0x141dac6c1: mov rcx, qword ptr [rbp - 0x28]
    rcx = v5469;

    // 0x141dac6c9: mov rcx, qword ptr [rbp - 0x60]
    rcx = v5592;

    // 0x141dac6d1: mov rcx, qword ptr [rbp - 0x68]
    rcx = v5820;

    // 0x141dac706: add r15, r14
    r15 = v5975;

    // 0x141dac709: add r9, r15
    r9 = t96;

    // 0x141dac70c: add r9, rax
    r9 = t97;

    // 0x141dac70f: mov rcx, qword ptr [rbp - 0x90]
    rcx = v3089;

    // 0x141dac720: imul rcx, rax
    rcx = t98;

    // 0x141dac724: mov rax, qword ptr [rbp - 0x88]
    rax = v3898;

    // 0x141dac72b: imul r9, rax
    r9 = v6458;

    // 0x141dac72f: sub r14, r9
    r14 = t99;

    // 0x141dac732: add r14, rcx
    r14 = t100;

    // 0x141dac73f: mov r10, qword ptr [rbp - 0x80]
    r10 = v4342;

    // 0x141dac74d: add rdx, r15
    rdx = t101;

    // 0x141dac75a: mov r12, qword ptr [rbp - 0x48]
    r12 = v3712;

    // 0x141dac76c: add rcx, rsi
    rcx = v6531;

    // 0x141dac76f: imul rcx, rax
    rcx = v6533;

    // 0x141dac783: mov rax, qword ptr [rbp - 0x50]
    rax = v4081;

    // 0x141dac787: imul r8, rax
    r8 = t102;

    // 0x141dac78b: mov r11, qword ptr [rbp - 0x30]
    r11 = v5717;

    // 0x141dac78f: or rax, r11
    rax = v6563;

    // 0x141dac792: imul rax, r14
    rax = t103;

    // 0x141dac796: sub rdx, rax
    rdx = t104;

    // 0x141dac799: sub rdx, r9
    rdx = t105;

    // 0x141dac7a6: add rdi, rdx
    rdi = t106;

    // 0x141dac7a9: add r9, qword ptr [rbp - 0x38]
    r9 = t107;

    // 0x141dac7ad: sub r14, rax
    r14 = t108;

    // 0x141dac7b0: add r9, rax
    r9 = t109;

    // 0x141dac7b3: mov rbx, qword ptr [rbp - 0x40]
    rbx = v4814;

    // 0x141dac7bb: sub r14, rdi
    r14 = v6616;

    // 0x141dac7be: add r9, rdi
    r9 = v6624;

    // 0x141dac7c1: mov r15, qword ptr [rbp - 0xa8]
    r15 = v4966;

    // 0x141dac7cc: add r9, r14
    r9 = v6646;

    // 0x141dac7ed: mov r10, qword ptr [rbp - 0xe0]
    r10 = v3061;

    // 0x141dac7fe: mov r9, qword ptr [rbp - 0xa0]
    r9 = v3018;

    // 0x141dac805: mov rax, qword ptr [rbp - 0xb0]
    rax = v4984;

    // 0x141dac80f: sub rax, rdx
    rax = v6716;

    // 0x141dac812: mov rdi, rax
    rdi = v6724;

    // 0x141dac82c: add rdi, rdx
    rdi = v6744;

    // 0x141dac833: add rdi, rax
    rdi = v6746;

    // 0x141dac84f: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v4546;

    // 0x141dac859: sub rdx, rax
    rdx = v6793;

    // 0x141dac85c: mov rdi, rdx
    rdi = v6801;

    // 0x141dac871: add rax, r9
    rax = v6712;

    // 0x141dac881: add rdi, rdx
    rdi = v6835;

    // 0x141dac899: sub rsi, r8
    rsi = t110;

    // 0x141dac8a6: add rdx, rsi
    rdx = t111;

    // 0x141dac8ad: sub rsi, rdx
    rsi = v6868;

    // 0x141dac8ba: add rdi, rsi
    rdi = t112;

    // 0x141dac8c1: sub rsi, rdi
    rsi = v6890;

    // 0x141dac8ce: add r9, rsi
    r9 = t113;

    // 0x141dac8d5: add rax, r10
    rax = v6690;

    // 0x141dac8db: add rax, r8
    rax = t114;

    // 0x141dac8de: add rax, rdx
    rax = v6950;

    // 0x141dac8e1: add rax, rdi
    rax = v6958;

    // 0x141dac8e4: add rax, r9
    rax = v6966;

    // 0x141dac8f1: add rcx, rax
    rcx = t115;

    // 0x141dac8f4: add rcx, qword ptr [rbp - 0x18]
    rcx = t116;

    // 0x141dac8f8: mov r12, r13
    r12 = v6300;

    // 0x141dac902: pop rbp
    rbp = v2057;

    // 0x140446c4b: mov rsp, r12
    rsp = v7000;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6315;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6328;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v6341;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v6354;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v2058;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v6367;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v5779;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v5839;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v6660;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14000fb85: mov rsi, rcx
    rsi = v7028;

    // 0x14000fb92: movabs r9, 0xff51afd7ed558ccd
    r9 = 0xff51afd7ed558ccd;

    // 0x14000fb9c: mov r10, r8
    r10 = v7034;

    // 0x14000fb9f: imul r10, r9
    r10 = t117;

    // 0x14000fba3: mov rbx, r10
    rbx = v7170;

    // 0x14000fba6: shr rbx, 0x20
    rbx = t118;

    // 0x14000fbaa: mov rcx, r10
    rcx = v7170;

    // 0x14000fbad: shr rcx, 0x3c
    rcx = t119;

    // 0x14000fbb1: shr rbx, cl
    rbx = t120;

    // 0x14000fbb4: xor rbx, r10
    rbx = t121;

    // 0x14000fbb7: imul rbx, r9
    rbx = t122;

    // 0x14000fbbb: xor rbx, r8
    rbx = t123;

    // 0x14000fbc1: mov r14, qword ptr gs:[0x188]
    r14 = 0x0;

    // 0x14000fbd4: imul rcx, rbx
    rcx = t124;

    // 0x14000fbe2: xor rdi, r8
    rdi = t125;

    // 0x14000fbe5: xor rdi, rcx
    rdi = t126;

    // 0x14000fbe8: imul rbx, rax
    rbx = t127;

    // 0x14000fbf3: sub rax, rbx
    rax = t128;

    // 0x14000fbf6: mov rcx, rdi
    rcx = v7245;

    // 0x14000fbf9: call rax
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t129;
    *(uint8_t*)0x7fff001fee4e = t130;
    *(uint8_t*)0x7fff001fee4d = t131;
    *(uint8_t*)0x7fff001fee4c = t132;
    *(uint8_t*)0x7fff001fee4b = t133;
    *(uint8_t*)0x7fff001fee4a = t134;
    *(uint8_t*)0x7fff001fee49 = t135;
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
    *(uint8_t*)0x7fff001fee77 = t136;
    *(uint8_t*)0x7fff001fee76 = t137;
    *(uint8_t*)0x7fff001fee75 = t138;
    *(uint8_t*)0x7fff001fee74 = t139;
    *(uint8_t*)0x7fff001fee73 = t140;
    *(uint8_t*)0x7fff001fee72 = t141;
    *(uint8_t*)0x7fff001fee71 = t142;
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
    *(uint8_t*)0x7fff001fee97 = t143;
    *(uint8_t*)0x7fff001fee96 = t144;
    *(uint8_t*)0x7fff001fee95 = t145;
    *(uint8_t*)0x7fff001fee94 = t146;
    *(uint8_t*)0x7fff001fee93 = t147;
    *(uint8_t*)0x7fff001fee92 = t148;
    *(uint8_t*)0x7fff001fee91 = t149;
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
    *(uint8_t*)0x7fff001feecf = t150;
    *(uint8_t*)0x7fff001feece = t151;
    *(uint8_t*)0x7fff001feecd = t152;
    *(uint8_t*)0x7fff001feecc = t153;
    *(uint8_t*)0x7fff001feecb = t154;
    *(uint8_t*)0x7fff001feeca = t155;
    *(uint8_t*)0x7fff001feec9 = t156;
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
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t157;
    *(uint8_t*)0x7fff001fee26 = t158;
    *(uint8_t*)0x7fff001fee25 = t159;
    *(uint8_t*)0x7fff001fee24 = t160;
    *(uint8_t*)0x7fff001fee23 = t161;
    *(uint8_t*)0x7fff001fee22 = t162;
    *(uint8_t*)0x7fff001fee21 = t163;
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
    *(uint8_t*)0x7fff001fef2f = t164;
    *(uint8_t*)0x7fff001fef2e = t165;
    *(uint8_t*)0x7fff001fef2d = t166;
    *(uint8_t*)0x7fff001fef2c = t167;
    *(uint8_t*)0x7fff001fef2b = t168;
    *(uint8_t*)0x7fff001fef2a = t169;
    *(uint8_t*)0x7fff001fef29 = t170;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t171;
    *(uint8_t*)0x7fff001fef3e = t172;
    *(uint8_t*)0x7fff001fef3d = t173;
    *(uint8_t*)0x7fff001fef3c = t174;
    *(uint8_t*)0x7fff001fef3b = t175;
    *(uint8_t*)0x7fff001fef3a = t176;
    *(uint8_t*)0x7fff001fef39 = t177;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t178;
    *(uint8_t*)0x7fff001fef46 = t179;
    *(uint8_t*)0x7fff001fef45 = t180;
    *(uint8_t*)0x7fff001fef44 = t181;
    *(uint8_t*)0x7fff001fef43 = t182;
    *(uint8_t*)0x7fff001fef42 = t183;
    *(uint8_t*)0x7fff001fef41 = t184;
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
    *(uint8_t*)0x7fff001fef67 = t185;
    *(uint8_t*)0x7fff001fef66 = t186;
    *(uint8_t*)0x7fff001fef65 = t187;
    *(uint8_t*)0x7fff001fef64 = t188;
    *(uint8_t*)0x7fff001fef63 = t189;
    *(uint8_t*)0x7fff001fef62 = t190;
    *(uint8_t*)0x7fff001fef61 = t191;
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
    *(uint8_t*)0x7fff001fef97 = t192;
    *(uint8_t*)0x7fff001fef96 = t193;
    *(uint8_t*)0x7fff001fef95 = t194;
    *(uint8_t*)0x7fff001fef94 = t195;
    *(uint8_t*)0x7fff001fef93 = t196;
    *(uint8_t*)0x7fff001fef92 = t197;
    *(uint8_t*)0x7fff001fef91 = t198;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t199;
    *(uint8_t*)0x7fff001fef9e = t200;
    *(uint8_t*)0x7fff001fef9d = t201;
    *(uint8_t*)0x7fff001fef9c = t202;
    *(uint8_t*)0x7fff001fef9b = t203;
    *(uint8_t*)0x7fff001fef9a = t204;
    *(uint8_t*)0x7fff001fef99 = t205;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t206;
    *(uint8_t*)0x7fff001fefb6 = t207;
    *(uint8_t*)0x7fff001fefb5 = t208;
    *(uint8_t*)0x7fff001fefb4 = t209;
    *(uint8_t*)0x7fff001fefb3 = t210;
    *(uint8_t*)0x7fff001fefb2 = t211;
    *(uint8_t*)0x7fff001fefb1 = t212;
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

    // 0x1404012db: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1413998eb: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1413998fc: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141dabb45: push rbp
    *(uint8_t*)0x7fff001fee37 = t185;
    *(uint8_t*)0x7fff001fee36 = t186;
    *(uint8_t*)0x7fff001fee35 = t187;
    *(uint8_t*)0x7fff001fee34 = t188;
    *(uint8_t*)0x7fff001fee33 = t189;
    *(uint8_t*)0x7fff001fee32 = t190;
    *(uint8_t*)0x7fff001fee31 = t191;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141dabb55: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = t213;
    *(uint8_t*)0x7fff001fedd6 = t214;
    *(uint8_t*)0x7fff001fedd5 = t215;
    *(uint8_t*)0x7fff001fedd4 = t216;
    *(uint8_t*)0x7fff001fedd3 = t217;
    *(uint8_t*)0x7fff001fedd2 = t218;
    *(uint8_t*)0x7fff001fedd1 = t219;
    *(uint64_t*)0x7fff001fedd0 = v2792;

    // 0x141dabb6b: cmp r10, rax
    *(bytes<0>*)<sym> = 0xa9e486bab58a9f67;

    // 0x141dabb7f: cmp r10, rax
    *(bytes<0>*)<sym> = 0xa9e486bab58a9f68;

    // 0x141dabbb6: mov qword ptr [rbp - 0x28], rsi
    *(uint8_t*)0x7fff001fee0f = t220;
    *(uint8_t*)0x7fff001fee0e = t221;
    *(uint8_t*)0x7fff001fee0d = t222;
    *(uint8_t*)0x7fff001fee0c = t223;
    *(uint8_t*)0x7fff001fee0b = t224;
    *(uint8_t*)0x7fff001fee0a = t225;
    *(uint8_t*)0x7fff001fee09 = t226;
    *(uint64_t*)0x7fff001fee08 = v2873;

    // 0x141dabbc7: mov qword ptr [rbp - 0x30], rsi
    *(uint64_t*)0x7fff001fee00 = v2893;

    // 0x141dabbe3: mov qword ptr [rbp - 0x68], rsi
    *(uint8_t*)0x7fff001fedcf = t227;
    *(uint8_t*)0x7fff001fedce = t228;
    *(uint8_t*)0x7fff001fedcd = t229;
    *(uint8_t*)0x7fff001fedcc = t230;
    *(uint8_t*)0x7fff001fedcb = t231;
    *(uint8_t*)0x7fff001fedca = t232;
    *(uint8_t*)0x7fff001fedc9 = t233;
    *(uint64_t*)0x7fff001fedc8 = v2923;

    // 0x141dabbef: mov qword ptr [rbp - 0xd0], rdx
    *(uint8_t*)0x7fff001fed67 = t234;
    *(uint8_t*)0x7fff001fed66 = t235;
    *(uint8_t*)0x7fff001fed65 = t236;
    *(uint8_t*)0x7fff001fed64 = t237;
    *(uint8_t*)0x7fff001fed63 = t238;
    *(uint8_t*)0x7fff001fed62 = t239;
    *(uint8_t*)0x7fff001fed61 = t240;
    *(uint64_t*)0x7fff001fed60 = v2942;

    // 0x141dabc0d: cmp r10, rdx
    *(bytes<0>*)<sym> = 0xd6e4a5c0b0284682;

    // 0x141dabc1f: cmp r10, rdx
    *(bytes<0>*)<sym> = 0x11faaefee5bd3f7a;

    // 0x141dabc26: mov dword ptr [rbp - 0x10], esi
    *(uint32_t*)0x7fff001fee20 = 0x1;

    // 0x141dabc33: cmp r10, rdx
    *(bytes<0>*)<sym> = 0x11faaefee5bd3f79;

    // 0x141dabc3a: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed97 = 0x6b;
    *(uint8_t*)0x7fff001fed96 = 0xca;
    *(uint8_t*)0x7fff001fed95 = 0x96;
    *(uint8_t*)0x7fff001fed94 = 0x53;
    *(uint8_t*)0x7fff001fed93 = 0xb6;
    *(uint8_t*)0x7fff001fed92 = 0xed;
    *(uint8_t*)0x7fff001fed91 = 0xa7;
    *(uint64_t*)0x7fff001fed90 = v3018;

    // 0x141dabc46: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = t241;
    *(uint8_t*)0x7fff001fee16 = t242;
    *(uint8_t*)0x7fff001fee15 = t243;
    *(uint8_t*)0x7fff001fee14 = t244;
    *(uint8_t*)0x7fff001fee13 = t245;
    *(uint8_t*)0x7fff001fee12 = t246;
    *(uint8_t*)0x7fff001fee11 = t247;
    *(uint64_t*)0x7fff001fee10 = v3031;

    // 0x141dabc4f: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = t248;
    *(uint8_t*)0x7fff001fedde = t249;
    *(uint8_t*)0x7fff001feddd = t250;
    *(uint8_t*)0x7fff001feddc = t251;
    *(uint8_t*)0x7fff001feddb = t252;
    *(uint8_t*)0x7fff001fedda = t253;
    *(uint8_t*)0x7fff001fedd9 = t254;
    *(uint64_t*)0x7fff001fedd8 = v3044;

    // 0x141dabc68: mov qword ptr [rbp - 0xe0], rsi
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x1;
    *(uint8_t*)0x7fff001fed53 = 0x40;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x3d;
    *(uint64_t*)0x7fff001fed50 = v3061;

    // 0x141dabc77: mov qword ptr [rbp - 0x78], rdi
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v3074;

    // 0x141dabc8b: mov qword ptr [rbp - 0x90], r14
    *(uint8_t*)0x7fff001feda7 = t255;
    *(uint8_t*)0x7fff001feda6 = t256;
    *(uint8_t*)0x7fff001feda5 = t257;
    *(uint8_t*)0x7fff001feda4 = t258;
    *(uint8_t*)0x7fff001feda3 = t259;
    *(uint8_t*)0x7fff001feda2 = t260;
    *(uint8_t*)0x7fff001feda1 = t261;
    *(uint64_t*)0x7fff001feda0 = v3089;

    // 0x141dabc9f: mov qword ptr [rbp - 0xc0], rdi
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v3106;

    // 0x141dabca9: mov qword ptr [rbp - 0x98], r15
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x7f;
    *(uint8_t*)0x7fff001fed9c = 0xff;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x1f;
    *(uint8_t*)0x7fff001fed99 = 0xf0;
    *(uint64_t*)0x7fff001fed98 = v3059;

    // 0x141dabcf1: mov qword ptr [rbp - 0x18], r9
    *(uint64_t*)0x7fff001fee18 = v2838;

    // 0x141dabd3a: mov qword ptr [rbp - 0xd8], r12
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x7f;
    *(uint8_t*)0x7fff001fed5c = 0xff;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x1f;
    *(uint8_t*)0x7fff001fed59 = 0xee;
    *(uint64_t*)0x7fff001fed58 = v2673;

    // 0x141dabdeb: mov qword ptr [rbp - 0xb8], rdi
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x60;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x4;
    *(uint64_t*)0x7fff001fed78 = v3315;

    // 0x141dabe61: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xace6a34f2c0ba4ad;

    // 0x141dabe91: mov qword ptr [rbp - 0x48], rdi
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v3712;

    // 0x141dabf1d: mov byte ptr [rbp - 1], al
    *(uint8_t*)0x7fff001fee2f = 0xce;

    // 0x141dabf2b: mov qword ptr [rbp - 0x88], rsi
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v3898;

    // 0x141dabf78: mov qword ptr [rcx + r11], r14
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x0;
    *(uint8_t*)0x7fff001ff009 = 0xfb;
    *(uint64_t*)0x7fff001ff008 = v3294;

    // 0x141dabf95: cmp r13, rcx
    *(bytes<0>*)<sym> = t262;

    // 0x141dabfc0: movzx ecx, dil
    *(bytes<0>*)<sym> = t263;
    *(bytes<0>*)<sym> = t264;

    // 0x141dabfc4: and r10d, ecx
    *(bytes<0>*)<sym> = t265;

    // 0x141dabfc7: mov qword ptr [rbp - 0x50], r10
    *(uint8_t*)0x7fff001fede7 = t266;
    *(uint8_t*)0x7fff001fede6 = t267;
    *(uint8_t*)0x7fff001fede5 = t268;
    *(uint8_t*)0x7fff001fede4 = t269;
    *(uint8_t*)0x7fff001fede3 = t270;
    *(uint8_t*)0x7fff001fede2 = t271;
    *(uint8_t*)0x7fff001fede1 = t272;
    *(uint64_t*)0x7fff001fede0 = v4081;

    // 0x141dac0af: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v4363;

    // 0x141dac0fa: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfd1614aefe67f230;

    // 0x141dac12d: mov qword ptr [rbp - 0x10], rdi
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v4517;

    // 0x141dac13b: mov qword ptr [rbp - 0xc8], r9
    *(uint8_t*)0x7fff001fed6f = 0x3d;
    *(uint8_t*)0x7fff001fed6e = 0x7e;
    *(uint8_t*)0x7fff001fed6d = 0x8b;
    *(uint8_t*)0x7fff001fed6c = 0x1f;
    *(uint8_t*)0x7fff001fed6b = 0xd8;
    *(uint8_t*)0x7fff001fed6a = 0xc1;
    *(uint8_t*)0x7fff001fed69 = 0x2c;
    *(uint64_t*)0x7fff001fed68 = v4546;

    // 0x141dac225: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v4814;

    // 0x141dac275: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xd478d2e0a0f41a96;

    // 0x141dac2ae: mov qword ptr [rbp - 0xb0], r15
    *(uint8_t*)0x7fff001fed87 = 0xff;
    *(uint8_t*)0x7fff001fed86 = 0x94;
    *(uint8_t*)0x7fff001fed85 = 0x6d;
    *(uint8_t*)0x7fff001fed84 = 0xd0;
    *(uint8_t*)0x7fff001fed83 = 0xd8;
    *(uint8_t*)0x7fff001fed82 = 0xd3;
    *(uint8_t*)0x7fff001fed81 = 0x97;
    *(uint64_t*)0x7fff001fed80 = v4984;

    // 0x141dac2ef: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t273;
    *(uint8_t*)0x7fff001fee1e = t274;
    *(uint8_t*)0x7fff001fee1d = t275;
    *(uint8_t*)0x7fff001fee1c = t276;
    *(uint8_t*)0x7fff001fee1b = t277;
    *(uint8_t*)0x7fff001fee1a = t278;
    *(uint8_t*)0x7fff001fee19 = t279;
    *(uint64_t*)0x7fff001fee18 = v5076;

    // 0x141dac354: mov qword ptr [rbp - 0x80], r12
    *(uint8_t*)0x7fff001fedb7 = 0x73;
    *(uint8_t*)0x7fff001fedb6 = 0xd0;
    *(uint8_t*)0x7fff001fedb5 = 0x21;
    *(uint8_t*)0x7fff001fedb4 = 0x56;
    *(uint8_t*)0x7fff001fedb3 = 0xf7;
    *(uint8_t*)0x7fff001fedb2 = 0x31;
    *(uint8_t*)0x7fff001fedb1 = 0x2;
    *(uint64_t*)0x7fff001fedb0 = v4342;

    // 0x141dac393: mov qword ptr [rbp - 0x20], r14
    *(uint8_t*)0x7fff001fee17 = t280;
    *(uint8_t*)0x7fff001fee16 = t281;
    *(uint8_t*)0x7fff001fee15 = t282;
    *(uint8_t*)0x7fff001fee14 = t283;
    *(uint8_t*)0x7fff001fee13 = t284;
    *(uint8_t*)0x7fff001fee12 = t285;
    *(uint8_t*)0x7fff001fee11 = t286;
    *(uint64_t*)0x7fff001fee10 = v5281;

    // 0x141dac3e1: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t287;
    *(uint8_t*)0x7fff001fedde = t288;
    *(uint8_t*)0x7fff001feddd = t289;
    *(uint8_t*)0x7fff001feddc = t290;
    *(uint8_t*)0x7fff001feddb = t291;
    *(uint8_t*)0x7fff001fedda = t292;
    *(uint8_t*)0x7fff001fedd9 = t293;
    *(uint64_t*)0x7fff001fedd8 = v5387;

    // 0x141dac42e: mov qword ptr [rbp - 0x28], rsi
    *(uint8_t*)0x7fff001fee0f = t294;
    *(uint8_t*)0x7fff001fee0e = t295;
    *(uint8_t*)0x7fff001fee0d = t296;
    *(uint8_t*)0x7fff001fee0c = t297;
    *(uint8_t*)0x7fff001fee0b = t298;
    *(uint8_t*)0x7fff001fee0a = t299;
    *(uint8_t*)0x7fff001fee09 = t300;
    *(uint64_t*)0x7fff001fee08 = v5469;

    // 0x141dac493: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = t301;
    *(uint8_t*)0x7fff001fedd6 = t302;
    *(uint8_t*)0x7fff001fedd5 = t303;
    *(uint8_t*)0x7fff001fedd4 = t304;
    *(uint8_t*)0x7fff001fedd3 = t305;
    *(uint8_t*)0x7fff001fedd2 = t306;
    *(uint8_t*)0x7fff001fedd1 = t307;
    *(uint64_t*)0x7fff001fedd0 = v5592;

    // 0x141dac512: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v5717;

    // 0x141dac520: mov qword ptr [rbp - 0xa8], r13
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v4966;

    // 0x141dac556: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t308;
    *(uint8_t*)0x7fff001fedce = t309;
    *(uint8_t*)0x7fff001fedcd = t310;
    *(uint8_t*)0x7fff001fedcc = t311;
    *(uint8_t*)0x7fff001fedcb = t312;
    *(uint8_t*)0x7fff001fedca = t313;
    *(uint8_t*)0x7fff001fedc9 = t314;
    *(uint64_t*)0x7fff001fedc8 = v5820;

    // 0x141dac592: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = t315;
    *(uint8_t*)0x7fff001fedfe = t316;
    *(uint8_t*)0x7fff001fedfd = t317;
    *(uint8_t*)0x7fff001fedfc = t318;
    *(uint8_t*)0x7fff001fedfb = t319;
    *(uint8_t*)0x7fff001fedfa = t320;
    *(uint8_t*)0x7fff001fedf9 = t321;
    *(uint64_t*)0x7fff001fedf8 = v5871;

    // 0x141dac642: cmp eax, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141dac648: cmp r8d, edx
    *(bytes<0>*)<sym> = 0x2f725e9;

    // 0x141dac686: test r10d, 0x7ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141dac695: cmp r8d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141dac69f: cmp ecx, r13d
    *(bytes<0>*)<sym> = 0x3d9277c;

    // 0x141dac6ad: mov qword ptr [r13], rcx
    *(uint8_t*)0x7fff001fee47 = t322;
    *(uint8_t*)0x7fff001fee46 = t323;
    *(uint8_t*)0x7fff001fee45 = t324;
    *(uint8_t*)0x7fff001fee44 = t325;
    *(uint8_t*)0x7fff001fee43 = t326;
    *(uint8_t*)0x7fff001fee42 = t327;
    *(uint8_t*)0x7fff001fee41 = t328;
    *(uint64_t*)0x7fff001fee40 = v6302;

    // 0x141dac6b5: mov qword ptr [r13 + 8], rcx
    *(uint8_t*)0x7fff001fee4f = t329;
    *(uint8_t*)0x7fff001fee4e = t330;
    *(uint8_t*)0x7fff001fee4d = t331;
    *(uint8_t*)0x7fff001fee4c = t332;
    *(uint8_t*)0x7fff001fee4b = t333;
    *(uint8_t*)0x7fff001fee4a = t334;
    *(uint8_t*)0x7fff001fee49 = t335;
    *(uint64_t*)0x7fff001fee48 = v6315;

    // 0x141dac6bd: mov qword ptr [r13 + 0x30], rcx
    *(uint8_t*)0x7fff001fee77 = t336;
    *(uint8_t*)0x7fff001fee76 = t337;
    *(uint8_t*)0x7fff001fee75 = t338;
    *(uint8_t*)0x7fff001fee74 = t339;
    *(uint8_t*)0x7fff001fee73 = t340;
    *(uint8_t*)0x7fff001fee72 = t341;
    *(uint8_t*)0x7fff001fee71 = t342;
    *(uint64_t*)0x7fff001fee70 = v6328;

    // 0x141dac6c5: mov qword ptr [r13 + 0x48], rcx
    *(uint8_t*)0x7fff001fee8f = t343;
    *(uint8_t*)0x7fff001fee8e = t344;
    *(uint8_t*)0x7fff001fee8d = t345;
    *(uint8_t*)0x7fff001fee8c = t346;
    *(uint8_t*)0x7fff001fee8b = t347;
    *(uint8_t*)0x7fff001fee8a = t348;
    *(uint8_t*)0x7fff001fee89 = t349;
    *(uint64_t*)0x7fff001fee88 = v6341;

    // 0x141dac6cd: mov qword ptr [r13 + 0x50], rcx
    *(uint8_t*)0x7fff001fee97 = t350;
    *(uint8_t*)0x7fff001fee96 = t351;
    *(uint8_t*)0x7fff001fee95 = t352;
    *(uint8_t*)0x7fff001fee94 = t353;
    *(uint8_t*)0x7fff001fee93 = t354;
    *(uint8_t*)0x7fff001fee92 = t355;
    *(uint8_t*)0x7fff001fee91 = t356;
    *(uint64_t*)0x7fff001fee90 = v6354;

    // 0x141dac6d5: mov qword ptr [r13 + 0xe8], rcx
    *(uint8_t*)0x7fff001fef2f = t357;
    *(uint8_t*)0x7fff001fef2e = t358;
    *(uint8_t*)0x7fff001fef2d = t359;
    *(uint8_t*)0x7fff001fef2c = t360;
    *(uint8_t*)0x7fff001fef2b = t361;
    *(uint8_t*)0x7fff001fef2a = t362;
    *(uint8_t*)0x7fff001fef29 = t363;
    *(uint64_t*)0x7fff001fef28 = v6367;

    // 0x141dac6dc: mov qword ptr [r13 + 0xf0], r9
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v5779;

    // 0x141dac6e3: mov qword ptr [r13 + 0x100], r11
    *(uint8_t*)0x7fff001fef47 = t364;
    *(uint8_t*)0x7fff001fef46 = t365;
    *(uint8_t*)0x7fff001fef45 = t366;
    *(uint8_t*)0x7fff001fef44 = t367;
    *(uint8_t*)0x7fff001fef43 = t368;
    *(uint8_t*)0x7fff001fef42 = t369;
    *(uint8_t*)0x7fff001fef41 = t370;
    *(uint64_t*)0x7fff001fef40 = v5839;

    // 0x141dac7cf: mov qword ptr [r13 + 0x170], r9
    *(uint8_t*)0x7fff001fefb7 = t371;
    *(uint8_t*)0x7fff001fefb6 = t372;
    *(uint8_t*)0x7fff001fefb5 = t373;
    *(uint8_t*)0x7fff001fefb4 = t374;
    *(uint8_t*)0x7fff001fefb3 = t375;
    *(uint8_t*)0x7fff001fefb2 = t376;
    *(uint8_t*)0x7fff001fefb1 = t377;
    *(uint64_t*)0x7fff001fefb0 = v6660;

    // 0x141dac836: mov qword ptr [r13 + 0x198], rdi
    *(uint64_t*)0x7fff001fefd8 = v6758;

    // 0x141dac884: mov qword ptr [r13 + 0x1a0], rdi
    *(uint64_t*)0x7fff001fefe0 = v6843;

    // 0x140446c4e: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x44;
    *(uint8_t*)0x7fff001fee39 = 0x6c;
    *(uint64_t*)0x7fff001fee38 = 0x140446c53;

    // 0x140446c5b: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x44;
    *(uint8_t*)0x7fff001feff9 = 0x6c;
    *(uint64_t*)0x7fff001feff8 = 0x140446c5f;

    // 0x14000fb7c: push r14
    *(uint8_t*)0x7fff001feff7 = t378;
    *(uint8_t*)0x7fff001feff6 = t379;
    *(uint8_t*)0x7fff001feff5 = t380;
    *(uint8_t*)0x7fff001feff4 = t381;
    *(uint8_t*)0x7fff001feff3 = t382;
    *(uint8_t*)0x7fff001feff2 = t383;
    *(uint8_t*)0x7fff001feff1 = t384;
    *(uint64_t*)0x7fff001feff0 = v7040;

    // 0x14000fb7e: push rsi
    *(uint8_t*)0x7fff001fefef = t385;
    *(uint8_t*)0x7fff001fefee = t386;
    *(uint8_t*)0x7fff001fefed = t387;
    *(uint8_t*)0x7fff001fefec = t388;
    *(uint8_t*)0x7fff001fefeb = t389;
    *(uint8_t*)0x7fff001fefea = t390;
    *(uint8_t*)0x7fff001fefe9 = t391;
    *(uint64_t*)0x7fff001fefe8 = v7048;

    // 0x14000fb7f: push rdi
    *(uint8_t*)0x7fff001fefe7 = t392;
    *(uint8_t*)0x7fff001fefe6 = t393;
    *(uint8_t*)0x7fff001fefe5 = t394;
    *(uint8_t*)0x7fff001fefe4 = t395;
    *(uint8_t*)0x7fff001fefe3 = t396;
    *(uint8_t*)0x7fff001fefe2 = t397;
    *(uint8_t*)0x7fff001fefe1 = t398;
    *(uint64_t*)0x7fff001fefe0 = v7080;

    // 0x14000fb80: push rbx
    *(uint8_t*)0x7fff001fefdf = t399;
    *(uint8_t*)0x7fff001fefde = t400;
    *(uint8_t*)0x7fff001fefdd = t401;
    *(uint8_t*)0x7fff001fefdc = t402;
    *(uint8_t*)0x7fff001fefdb = t403;
    *(uint8_t*)0x7fff001fefda = t404;
    *(uint8_t*)0x7fff001fefd9 = t405;
    *(uint64_t*)0x7fff001fefd8 = v7078;

    // 0x14000fbbe: mov qword ptr [rsi], rdx
    *(uint8_t*)0x7fff001ff03f = t406;
    *(uint8_t*)0x7fff001ff03e = t407;
    *(uint8_t*)0x7fff001ff03d = t408;
    *(uint8_t*)0x7fff001ff03c = t409;
    *(uint8_t*)0x7fff001ff03b = t410;
    *(uint8_t*)0x7fff001ff03a = t411;
    *(uint8_t*)0x7fff001ff039 = t412;
    *(uint64_t*)0x7fff001ff038 = v7084;

    // 0x14000fbf9: call rax
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0xfb;
    *(uint64_t*)0x7fff001fefa8 = 0x14000fbfb;

    // 0x773a0937462d8e6c: add byte ptr [rax], al
    *(uint8_t*)0x773a0937462d8e6c = t413;
    *(uint8_t*)0x773a0937462d8e6c = t413;

    // 0x773a0937462d8e6e: add byte ptr [rax], al
    *(uint8_t*)0x773a0937462d8e6c = t414;
    *(uint8_t*)0x773a0937462d8e6c = t414;

    // 0x773a0937462d8e70: add byte ptr [rax], al
    *(uint8_t*)0x773a0937462d8e6c = t415;
    *(uint8_t*)0x773a0937462d8e6c = t415;

    // 0x773a0937462d8e72: add byte ptr [rax], al
    *(uint8_t*)0x773a0937462d8e6c = t416;
    *(uint8_t*)0x773a0937462d8e6c = t416;

    // 0x773a0937462d8e74: add byte ptr [rax], al
    *(uint8_t*)0x773a0937462d8e6c = t417;
    *(uint8_t*)0x773a0937462d8e6c = t417;

    // 0x773a0937462d8e76: add byte ptr [rax], al
    *(uint8_t*)0x773a0937462d8e6c = t418;
    *(uint8_t*)0x773a0937462d8e6c = t418;

    // 0x773a0937462d8e78: add byte ptr [rax], al
    *(uint8_t*)0x773a0937462d8e6c = t419;
    *(uint8_t*)0x773a0937462d8e6c = t419;

    // 0x773a0937462d8e7a: add byte ptr [rax], al
    *(uint8_t*)0x773a0937462d8e6c = t420;
    *(uint8_t*)0x773a0937462d8e6c = t420;

    // 0x773a0937462d8e7c: add byte ptr [rax], al
    *(uint8_t*)0x773a0937462d8e6c = t421;
    *(uint8_t*)0x773a0937462d8e6c = t421;

    // 0x773a0937462d8e7e: add byte ptr [rax], al
    *(uint8_t*)0x773a0937462d8e6c = t422;
    *(uint8_t*)0x773a0937462d8e6c = t422;

    // 0x773a0937462d8e80: add byte ptr [rax], al
    *(uint8_t*)0x773a0937462d8e6c = t423;
    *(uint8_t*)0x773a0937462d8e6c = t423;

    // 0x773a0937462d8e82: add byte ptr [rax], al
    *(uint8_t*)0x773a0937462d8e6c = t424;
    *(uint8_t*)0x773a0937462d8e6c = t424;

    // 0x773a0937462d8e84: add byte ptr [rax], al
    *(uint8_t*)0x773a0937462d8e6c = t425;
    *(uint8_t*)0x773a0937462d8e6c = t425;

    // 0x773a0937462d8e86: add byte ptr [rax], al
    *(uint8_t*)0x773a0937462d8e6c = t426;
    *(uint8_t*)0x773a0937462d8e6c = t426;

    // 0x773a0937462d8e88: add byte ptr [rax], al
    *(uint8_t*)0x773a0937462d8e6c = t427;
    *(uint8_t*)0x773a0937462d8e6c = t427;

    // 0x773a0937462d8e8a: add byte ptr [rax], al
    *(uint8_t*)0x773a0937462d8e6c = t428;
    *(uint8_t*)0x773a0937462d8e6c = t428;

    // 0x773a0937462d8e8c: add byte ptr [rax], al
    *(uint8_t*)0x773a0937462d8e6c = t429;
    *(uint8_t*)0x773a0937462d8e6c = t429;

    // 0x773a0937462d8e8e: add byte ptr [rax], al
    *(uint8_t*)0x773a0937462d8e6c = t430;
    *(uint8_t*)0x773a0937462d8e6c = t430;

    // 0x773a0937462d8e90: add byte ptr [rax], al
    *(uint8_t*)0x773a0937462d8e6c = t431;
    *(uint8_t*)0x773a0937462d8e6c = t431;

    // 0x773a0937462d8e92: add byte ptr [rax], al
    *(uint8_t*)0x773a0937462d8e6c = t432;
    *(uint8_t*)0x773a0937462d8e6c = t432;

    // 0x773a0937462d8e94: add byte ptr [rax], al
    *(uint8_t*)0x773a0937462d8e6c = t433;
    *(uint8_t*)0x773a0937462d8e6c = t433;

    // 0x773a0937462d8e96: add byte ptr [rax], al
    *(uint8_t*)0x773a0937462d8e6c = t434;
    *(uint8_t*)0x773a0937462d8e6c = t434;

    // 0x773a0937462d8e98: add byte ptr [rax], al
    *(uint8_t*)0x773a0937462d8e6c = t435;
    *(uint8_t*)0x773a0937462d8e6c = t435;

    // 0x773a0937462d8e9a: add byte ptr [rax], al
    *(uint8_t*)0x773a0937462d8e6c = t436;
    *(uint8_t*)0x773a0937462d8e6c = t436;

    // 0x773a0937462d8e9c: add byte ptr [rax], al
    *(uint8_t*)0x773a0937462d8e6c = t437;
    *(uint8_t*)0x773a0937462d8e6c = t437;

    // 0x773a0937462d8e9e: add byte ptr [rax], al
    *(uint8_t*)0x773a0937462d8e6c = t438;
    *(uint8_t*)0x773a0937462d8e6c = t438;

    // 0x773a0937462d8ea0: add byte ptr [rax], al
    *(uint8_t*)0x773a0937462d8e6c = t439;
    *(uint8_t*)0x773a0937462d8e6c = t439;

    // 0x773a0937462d8ea2: add byte ptr [rax], al
    *(uint8_t*)0x773a0937462d8e6c = t440;
    *(uint8_t*)0x773a0937462d8e6c = t440;

    // 0x773a0937462d8ea4: add byte ptr [rax], al
    *(uint8_t*)0x773a0937462d8e6c = t441;
    *(uint8_t*)0x773a0937462d8e6c = t441;

    // 0x773a0937462d8ea6: add byte ptr [rax], al
    *(uint8_t*)0x773a0937462d8e6c = t442;
    *(uint8_t*)0x773a0937462d8e6c = t442;

    // 0x773a0937462d8ea8: add byte ptr [rax], al
    *(uint8_t*)0x773a0937462d8e6c = t443;
    *(uint8_t*)0x773a0937462d8e6c = t443;

    // 0x773a0937462d8eaa: add byte ptr [rax], al
    *(uint8_t*)0x773a0937462d8e6c = t444;
    *(uint8_t*)0x773a0937462d8e6c = t444;

    // 0x773a0937462d8eac: add byte ptr [rax], al
    *(uint8_t*)0x773a0937462d8e6c = t445;
    *(uint8_t*)0x773a0937462d8e6c = t445;

    // 0x773a0937462d8eae: add byte ptr [rax], al
    *(uint8_t*)0x773a0937462d8e6c = t446;
    *(uint8_t*)0x773a0937462d8e6c = t446;

    // 0x773a0937462d8eb0: add byte ptr [rax], al
    *(uint8_t*)0x773a0937462d8e6c = t447;
    *(uint8_t*)0x773a0937462d8e6c = t447;

    // 0x773a0937462d8eb2: add byte ptr [rax], al
    *(uint8_t*)0x773a0937462d8e6c = t448;
    *(uint8_t*)0x773a0937462d8e6c = t448;

    // 0x773a0937462d8eb4: add byte ptr [rax], al
    *(uint8_t*)0x773a0937462d8e6c = t449;
    *(uint8_t*)0x773a0937462d8e6c = t449;

    // 0x773a0937462d8eb6: add byte ptr [rax], al
    *(uint8_t*)0x773a0937462d8e6c = t450;
    *(uint8_t*)0x773a0937462d8e6c = t450;

    // 0x773a0937462d8eb8: add byte ptr [rax], al
    *(uint8_t*)0x773a0937462d8e6c = t451;
    *(uint8_t*)0x773a0937462d8e6c = t451;

    // 0x773a0937462d8eba: add byte ptr [rax], al
    *(uint8_t*)0x773a0937462d8e6c = t452;
    *(uint8_t*)0x773a0937462d8e6c = t452;

    // 0x773a0937462d8ebc: add byte ptr [rax], al
    *(uint8_t*)0x773a0937462d8e6c = t453;
    *(uint8_t*)0x773a0937462d8e6c = t453;

    // 0x773a0937462d8ebe: add byte ptr [rax], al
    *(uint8_t*)0x773a0937462d8e6c = t454;
    *(uint8_t*)0x773a0937462d8e6c = t454;

    // 0x773a0937462d8ec0: add byte ptr [rax], al
    *(uint8_t*)0x773a0937462d8e6c = t455;
    *(uint8_t*)0x773a0937462d8e6c = t455;
```
