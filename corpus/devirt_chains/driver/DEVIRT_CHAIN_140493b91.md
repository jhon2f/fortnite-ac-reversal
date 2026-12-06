# Devirtualized pseudocode — chain driver_140493b91

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140493b91` |
| seed | `0x1f8b3e7238a52c66` |
| insns_emulated | `3997` |
| expected_insns | `1074` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x165a` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 988 |
| raw mem_writes | 7100 |
| stmts after lifting | 2450 |
| constant-only writes before fold | 1409 |
| constant-only writes after fold  | 1409 |
| byte-stores coalesced | 137 |
| stmts killed by DCE | 752 |
| CSE duplicate RHS avoided | 64 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.19 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x600000000400
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x165c
```

## CSE common sub-expressions

```
    t1 = (v3112 & v3097)
    t2 = (v3099 >> 0x18)
    t3 = (v3157 & v3097)
    t4 = zext<?>(v3276)
    t5 = zext<?>(v3306)
    t6 = zext<?>(v3309)
    t7 = zext<?>(v3317)
    t8 = zext<?>(v3325)
    t9 = (v3333 >> 0x1f)
   t10 = zext<?>(v3342)
   t11 = zext<?>(v3347)
   t12 = zext<?>(v3379)
   t13 = (v3409 >> 0x30)
   t14 = (v3564 >> 0x1e)
   t15 = (v3598 << 0x1f)
   t16 = (v3326 | v3608)
   t17 = (v3622 >> 0x3d)
   t18 = zext<?>(v3649)
   t19 = (v3657 >> 0x3e)
   t20 = zext<?>(v3681)
   t21 = concat(extract<63:8>(v3562), 0x0)
   t22 = concat(0x0, extract<7:0>(v3659))
   t23 = zext<?>(v3796)
   t24 = (v3797 << 0x3e)
   t25 = (v3615 & v3806)
   t26 = (v3808 | v3799)
   t27 = (v4369 - v4376)
   t28 = (v4407 - v4376)
   t29 = (v4430 + v4422)
   t30 = (v4730 * v4728)
   t31 = (v4546 * v4759)
   t32 = (v4911 * v4909)
   t33 = (v5440 ^ v5438)
   t34 = (v5442 * v5438)
   t35 = (v5453 >> 0x3c)
   t36 = (v5462 >> 0x20)
   t37 = (v5464 >> (zext<64>(extract<7:0>(v5455)) & 0x3f))
   t38 = (v5480 ^ v5478)
   t39 = (v5482 * v5478)
   t40 = (v5493 >> 0x3c)
   t41 = (v5502 >> 0x20)
   t42 = (v5504 >> (zext<64>(extract<7:0>(v5495)) & 0x3f))
   t43 = (v5471 ^ v5449)
   t44 = (v5518 * v5438)
   t45 = (v5511 ^ v5489)
   t46 = (v5529 * v5478)
   t47 = (v5525 ^ v5536)
   t48 = (v5547 ^ v5540)
   t49 = (v5558 ^ v5556)
   t50 = (v5560 * v5556)
   t51 = (v5571 >> 0x3c)
   t52 = (v5580 >> 0x20)
   t53 = (v5582 >> (zext<64>(extract<7:0>(v5573)) & 0x3f))
   t54 = (v5589 ^ v5567)
   t55 = (v5596 * v5556)
   t56 = (v5603 ^ v5536)
   t57 = (v5614 ^ v5607)
   t58 = (v5616 | v5549)
   t59 = concat(0x0, ((v5668 == 1) ? 0x1 : 0x0))
   t60 = (v5674 ^ v5672)
   t61 = (v5687 * v5672)
   t62 = (v5698 >> 0x3c)
   t63 = (v5707 >> 0x20)
   t64 = (v5709 >> (zext<64>(extract<7:0>(v5700)) & 0x3f))
   t65 = (v5716 ^ v5694)
   t66 = (v5723 * v5672)
   t67 = (v5730 ^ v5536)
   t68 = concat(0x0, ((v5758 == 1) ? 0x1 : 0x0))
   t69 = (v5788 ^ v5786)
   t70 = (v5790 * v5786)
   t71 = (v5801 >> 0x3c)
   t72 = (v5810 >> 0x20)
   t73 = (v5812 >> (zext<64>(extract<7:0>(v5803)) & 0x3f))
   t74 = (v5819 ^ v5797)
   t75 = (v5826 * v5786)
   t76 = (v5833 ^ v5536)
   t77 = (v5860 + v5852)
   t78 = (v5878 ^ v5874)
   t79 = (v5880 * v5874)
   t80 = (v5891 >> 0x3c)
   t81 = (v5900 >> 0x20)
   t82 = (v5902 >> (zext<64>(extract<7:0>(v5893)) & 0x3f))
   t83 = (v5909 ^ v5887)
   t84 = (v5924 * v5874)
   t85 = (v5937 ^ v5935)
   t86 = (v5941 * v5935)
   t87 = (v5952 >> 0x3c)
   t88 = (v5961 >> 0x20)
   t89 = (v5963 >> (zext<64>(extract<7:0>(v5954)) & 0x3f))
   t90 = (v5970 ^ v5948)
   t91 = (v5977 * v5935)
   t92 = (v5931 ^ v5984)
   t93 = (v5995 ^ v5988)
   t94 = (v5876 ^ v6004)
   t95 = (v6006 * v6004)
   t96 = (v6017 >> 0x3c)
   t97 = (v6026 >> 0x20)
   t98 = (v6028 >> (zext<64>(extract<7:0>(v6019)) & 0x3f))
   t99 = (v6035 ^ v6013)
  t100 = (v6042 * v6004)
  t101 = (v6049 ^ v5984)
  t102 = (v6062 ^ v6060)
  t103 = (v6066 * v6060)
  t104 = (v6077 >> 0x3c)
  t105 = (v6086 >> 0x20)
  t106 = (v6088 >> (zext<64>(extract<7:0>(v6079)) & 0x3f))
  t107 = (v6102 ^ v6053)
  t108 = (v6104 | v5997)
  t109 = (v6095 ^ v6073)
  t110 = (v6118 * v6060)
  t111 = (v6125 ^ v5984)
  t112 = (v6136 ^ v6129)
  t113 = (v6138 | v6111)
  t114 = concat(0x0, ((v6197 == 1) ? 0x1 : 0x0))
  t115 = (v6205 ^ v6203)
  t116 = (v6207 * v6203)
  t117 = (v6218 >> 0x3c)
  t118 = (v6227 >> 0x20)
  t119 = (v6229 >> (zext<64>(extract<7:0>(v6220)) & 0x3f))
  t120 = (v6236 ^ v6214)
  t121 = (v6252 * v6203)
  t122 = (v6259 ^ v5984)
  t123 = (v6354 + v6291)
  t124 = (v6985 * v6987)
  t125 = (v7010 * v7004)
  t126 = (v7004 * v6983)
  t127 = (v7032 + v4917)
  t128 = (v7057 * v7059)
  t129 = (v7082 * v7076)
  t130 = (v7076 * v7055)
  t131 = (v7104 + v4736)
  t132 = (v7144 * v7138)
  t133 = (v7138 * v7166)
  t134 = (v7168 + v4765)
  t135 = (v6690 - v6263)
  t136 = (v7216 + v7224)
  t137 = (v7409 - v7407)
  t138 = -(v7444)
  t139 = -(v7460)
  t140 = -(v4533)
  t141 = (v7616 - v7610)
  t142 = -(v7824)
  t143 = (v7909 + v6989)
  t144 = (v8016 + v7061)
  t145 = (v8070 * v4546)
  t146 = (v8081 + v8077)
  t147 = (v8163 + v8112)
  t148 = (v8173 + v8165)
  t149 = extract<63:56>(v2048)
  t150 = extract<55:48>(v2048)
  t151 = extract<47:40>(v2048)
  t152 = extract<39:32>(v2048)
  t153 = extract<31:24>(v2048)
  t154 = extract<23:16>(v2048)
  t155 = extract<15:8>(v2048)
  t156 = extract<63:56>(v2050)
  t157 = extract<55:48>(v2050)
  t158 = extract<47:40>(v2050)
  t159 = extract<39:32>(v2050)
  t160 = extract<31:24>(v2050)
  t161 = extract<23:16>(v2050)
  t162 = extract<15:8>(v2050)
  t163 = extract<63:56>(v2054)
  t164 = extract<55:48>(v2054)
  t165 = extract<47:40>(v2054)
  t166 = extract<39:32>(v2054)
  t167 = extract<31:24>(v2054)
  t168 = extract<23:16>(v2054)
  t169 = extract<15:8>(v2054)
  t170 = extract<63:56>(v2058)
  t171 = extract<55:48>(v2058)
  t172 = extract<47:40>(v2058)
  t173 = extract<39:32>(v2058)
  t174 = extract<31:24>(v2058)
  t175 = extract<23:16>(v2058)
  t176 = extract<15:8>(v2058)
  t177 = extract<63:56>(v2056)
  t178 = extract<55:48>(v2056)
  t179 = extract<47:40>(v2056)
  t180 = extract<39:32>(v2056)
  t181 = extract<31:24>(v2056)
  t182 = extract<23:16>(v2056)
  t183 = extract<15:8>(v2056)
  t184 = extract<63:56>(v2051)
  t185 = extract<55:48>(v2051)
  t186 = extract<47:40>(v2051)
  t187 = extract<39:32>(v2051)
  t188 = extract<31:24>(v2051)
  t189 = extract<23:16>(v2051)
  t190 = extract<15:8>(v2051)
  t191 = extract<63:56>(v2053)
  t192 = extract<55:48>(v2053)
  t193 = extract<47:40>(v2053)
  t194 = extract<39:32>(v2053)
  t195 = extract<31:24>(v2053)
  t196 = extract<23:16>(v2053)
  t197 = extract<15:8>(v2053)
  t198 = extract<63:56>(v2055)
  t199 = extract<55:48>(v2055)
  t200 = extract<47:40>(v2055)
  t201 = extract<39:32>(v2055)
  t202 = extract<31:24>(v2055)
  t203 = extract<23:16>(v2055)
  t204 = extract<15:8>(v2055)
  t205 = extract<63:56>(v2057)
  t206 = extract<55:48>(v2057)
  t207 = extract<47:40>(v2057)
  t208 = extract<39:32>(v2057)
  t209 = extract<31:24>(v2057)
  t210 = extract<23:16>(v2057)
  t211 = extract<15:8>(v2057)
  t212 = extract<63:56>(v2403)
  t213 = extract<55:48>(v2403)
  t214 = extract<47:40>(v2403)
  t215 = extract<39:32>(v2403)
  t216 = extract<31:24>(v2403)
  t217 = extract<23:16>(v2403)
  t218 = extract<15:8>(v2403)
  t219 = extract<63:56>(v2059)
  t220 = extract<55:48>(v2059)
  t221 = extract<47:40>(v2059)
  t222 = extract<39:32>(v2059)
  t223 = extract<31:24>(v2059)
  t224 = extract<23:16>(v2059)
  t225 = extract<15:8>(v2059)
  t226 = extract<63:56>(v2049)
  t227 = extract<55:48>(v2049)
  t228 = extract<47:40>(v2049)
  t229 = extract<39:32>(v2049)
  t230 = extract<31:24>(v2049)
  t231 = extract<23:16>(v2049)
  t232 = extract<15:8>(v2049)
  t233 = extract<63:56>(v2805)
  t234 = extract<55:48>(v2805)
  t235 = extract<47:40>(v2805)
  t236 = extract<39:32>(v2805)
  t237 = extract<31:24>(v2805)
  t238 = extract<23:16>(v2805)
  t239 = extract<15:8>(v2805)
  t240 = extract<63:56>(v3263)
  t241 = extract<55:48>(v3263)
  t242 = extract<47:40>(v3263)
  t243 = extract<39:32>(v3263)
  t244 = extract<31:24>(v3263)
  t245 = extract<23:16>(v3263)
  t246 = extract<15:8>(v3263)
  t247 = extract<31:0>(v3263)
  t248 = (v3306 & 0x7fffffff)
  t249 = (v3276 & 0x7fffffff)
  t250 = extract<31:0>(v3335)
  t251 = (v3342 & 0x7fffffff)
  t252 = extract<31:24>(v3347)
  t253 = extract<23:16>(v3347)
  t254 = extract<15:8>(v3347)
  t255 = (v3379 & 0x7fffffff)
  t256 = extract<7:0>(v3659)
  t257 = zext<?>(v3795)
  t258 = extract<63:56>(v3815)
  t259 = extract<55:48>(v3815)
  t260 = extract<47:40>(v3815)
  t261 = extract<39:32>(v3815)
  t262 = extract<31:24>(v3815)
  t263 = extract<23:16>(v3815)
  t264 = extract<15:8>(v3815)
  t265 = extract<63:56>(v4378)
  t266 = extract<55:48>(v4378)
  t267 = extract<47:40>(v4378)
  t268 = extract<39:32>(v4378)
  t269 = extract<31:24>(v4378)
  t270 = extract<23:16>(v4378)
  t271 = extract<15:8>(v4378)
  t272 = extract<63:56>(v4477)
  t273 = extract<55:48>(v4477)
  t274 = extract<47:40>(v4477)
  t275 = extract<39:32>(v4477)
  t276 = extract<31:24>(v4477)
  t277 = extract<23:16>(v4477)
  t278 = extract<15:8>(v4477)
  t279 = extract<63:56>(v4507)
  t280 = extract<55:48>(v4507)
  t281 = extract<47:40>(v4507)
  t282 = extract<39:32>(v4507)
  t283 = extract<31:24>(v4507)
  t284 = extract<23:16>(v4507)
  t285 = extract<15:8>(v4507)
  t286 = extract<63:56>(v4520)
  t287 = extract<55:48>(v4520)
  t288 = extract<47:40>(v4520)
  t289 = extract<39:32>(v4520)
  t290 = extract<31:24>(v4520)
  t291 = extract<23:16>(v4520)
  t292 = extract<15:8>(v4520)
  t293 = extract<63:56>(v4533)
  t294 = extract<55:48>(v4533)
  t295 = extract<47:40>(v4533)
  t296 = extract<39:32>(v4533)
  t297 = extract<31:24>(v4533)
  t298 = extract<23:16>(v4533)
  t299 = extract<15:8>(v4533)
  t300 = extract<63:56>(v4546)
  t301 = extract<55:48>(v4546)
  t302 = extract<47:40>(v4546)
  t303 = extract<39:32>(v4546)
  t304 = extract<31:24>(v4546)
  t305 = extract<23:16>(v4546)
  t306 = extract<15:8>(v4546)
  t307 = extract<63:56>(v4454)
  t308 = extract<55:48>(v4454)
  t309 = extract<47:40>(v4454)
  t310 = extract<39:32>(v4454)
  t311 = extract<31:24>(v4454)
  t312 = extract<23:16>(v4454)
  t313 = extract<15:8>(v4454)
  t314 = extract<63:56>(v4736)
  t315 = extract<55:48>(v4736)
  t316 = extract<47:40>(v4736)
  t317 = extract<39:32>(v4736)
  t318 = extract<31:24>(v4736)
  t319 = extract<23:16>(v4736)
  t320 = extract<15:8>(v4736)
  t321 = extract<63:56>(v4765)
  t322 = extract<55:48>(v4765)
  t323 = extract<47:40>(v4765)
  t324 = extract<39:32>(v4765)
  t325 = extract<31:24>(v4765)
  t326 = extract<23:16>(v4765)
  t327 = extract<15:8>(v4765)
  t328 = extract<63:56>(v4917)
  t329 = extract<55:48>(v4917)
  t330 = extract<47:40>(v4917)
  t331 = extract<39:32>(v4917)
  t332 = extract<31:24>(v4917)
  t333 = extract<23:16>(v4917)
  t334 = extract<15:8>(v4917)
  t335 = extract<63:56>(v4505)
  t336 = extract<55:48>(v4505)
  t337 = extract<47:40>(v4505)
  t338 = extract<39:32>(v4505)
  t339 = extract<31:24>(v4505)
  t340 = extract<23:16>(v4505)
  t341 = extract<15:8>(v4505)
  t342 = (v5743 - v5750)
  t343 = extract<63:56>(v6263)
  t344 = extract<55:48>(v6263)
  t345 = extract<47:40>(v6263)
  t346 = extract<39:32>(v6263)
  t347 = extract<31:24>(v6263)
  t348 = extract<23:16>(v6263)
  t349 = extract<15:8>(v6263)
  t350 = extract<63:56>(v6989)
  t351 = extract<55:48>(v6989)
  t352 = extract<47:40>(v6989)
  t353 = extract<39:32>(v6989)
  t354 = extract<31:24>(v6989)
  t355 = extract<23:16>(v6989)
  t356 = extract<15:8>(v6989)
  t357 = extract<63:56>(v7017)
  t358 = extract<55:48>(v7017)
  t359 = extract<47:40>(v7017)
  t360 = extract<39:32>(v7017)
  t361 = extract<31:24>(v7017)
  t362 = extract<23:16>(v7017)
  t363 = extract<15:8>(v7017)
  t364 = extract<63:56>(v7036)
  t365 = extract<55:48>(v7036)
  t366 = extract<47:40>(v7036)
  t367 = extract<39:32>(v7036)
  t368 = extract<31:24>(v7036)
  t369 = extract<23:16>(v7036)
  t370 = extract<15:8>(v7036)
  t371 = extract<63:56>(v7061)
  t372 = extract<55:48>(v7061)
  t373 = extract<47:40>(v7061)
  t374 = extract<39:32>(v7061)
  t375 = extract<31:24>(v7061)
  t376 = extract<23:16>(v7061)
  t377 = extract<15:8>(v7061)
  t378 = extract<63:56>(v7089)
  t379 = extract<55:48>(v7089)
  t380 = extract<47:40>(v7089)
  t381 = extract<39:32>(v7089)
  t382 = extract<31:24>(v7089)
  t383 = extract<23:16>(v7089)
  t384 = extract<15:8>(v7089)
  t385 = extract<63:56>(v7108)
  t386 = extract<55:48>(v7108)
  t387 = extract<47:40>(v7108)
  t388 = extract<39:32>(v7108)
  t389 = extract<31:24>(v7108)
  t390 = extract<23:16>(v7108)
  t391 = extract<15:8>(v7108)
  t392 = extract<63:56>(v7151)
  t393 = extract<55:48>(v7151)
  t394 = extract<47:40>(v7151)
  t395 = extract<39:32>(v7151)
  t396 = extract<31:24>(v7151)
  t397 = extract<23:16>(v7151)
  t398 = extract<15:8>(v7151)
  t399 = extract<63:56>(v7172)
  t400 = extract<55:48>(v7172)
  t401 = extract<47:40>(v7172)
  t402 = extract<39:32>(v7172)
  t403 = extract<31:24>(v7172)
  t404 = extract<23:16>(v7172)
  t405 = extract<15:8>(v7172)
  t406 = extract<63:56>(v7232)
  t407 = extract<55:48>(v7232)
  t408 = extract<47:40>(v7232)
  t409 = extract<39:32>(v7232)
  t410 = extract<31:24>(v7232)
  t411 = extract<23:16>(v7232)
  t412 = extract<15:8>(v7232)
  t413 = extract<63:56>(v7733)
  t414 = extract<55:48>(v7733)
  t415 = extract<47:40>(v7733)
  t416 = extract<39:32>(v7733)
  t417 = extract<31:24>(v7733)
  t418 = extract<23:16>(v7733)
  t419 = extract<15:8>(v7733)
  t420 = extract<63:56>(v7752)
  t421 = extract<55:48>(v7752)
  t422 = extract<47:40>(v7752)
  t423 = extract<39:32>(v7752)
  t424 = extract<31:24>(v7752)
  t425 = extract<23:16>(v7752)
  t426 = extract<15:8>(v7752)
  t427 = extract<63:56>(v7890)
  t428 = extract<55:48>(v7890)
  t429 = extract<47:40>(v7890)
  t430 = extract<39:32>(v7890)
  t431 = extract<31:24>(v7890)
  t432 = extract<23:16>(v7890)
  t433 = extract<15:8>(v7890)
  t434 = extract<63:56>(v7921)
  t435 = extract<55:48>(v7921)
  t436 = extract<47:40>(v7921)
  t437 = extract<39:32>(v7921)
  t438 = extract<31:24>(v7921)
  t439 = extract<23:16>(v7921)
  t440 = extract<15:8>(v7921)
  t441 = extract<63:56>(v7997)
  t442 = extract<55:48>(v7997)
  t443 = extract<47:40>(v7997)
  t444 = extract<39:32>(v7997)
  t445 = extract<31:24>(v7997)
  t446 = extract<23:16>(v7997)
  t447 = extract<15:8>(v7997)
  t448 = extract<63:56>(v8028)
  t449 = extract<55:48>(v8028)
  t450 = extract<47:40>(v8028)
  t451 = extract<39:32>(v8028)
  t452 = extract<31:24>(v8028)
  t453 = extract<23:16>(v8028)
  t454 = extract<15:8>(v8028)
  t455 = extract<63:56>(v8049)
  t456 = extract<55:48>(v8049)
  t457 = extract<47:40>(v8049)
  t458 = extract<39:32>(v8049)
  t459 = extract<31:24>(v8049)
  t460 = extract<23:16>(v8049)
  t461 = extract<15:8>(v8049)
  t462 = extract<63:56>(v8093)
  t463 = extract<55:48>(v8093)
  t464 = extract<47:40>(v8093)
  t465 = extract<39:32>(v8093)
  t466 = extract<31:24>(v8093)
  t467 = extract<23:16>(v8093)
  t468 = extract<15:8>(v8093)
  t469 = extract<63:56>(v8183)
  t470 = extract<55:48>(v8183)
  t471 = extract<47:40>(v8183)
  t472 = extract<39:32>(v8183)
  t473 = extract<31:24>(v8183)
  t474 = extract<23:16>(v8183)
  t475 = extract<15:8>(v8183)
  t476 = extract<7:0>(v8369)
  t477 = (0x2 * extract<7:0>(v8369))
  t478 = (0x3 * extract<7:0>(v8369))
  t479 = (0x4 * extract<7:0>(v8369))
  t480 = (0x5 * extract<7:0>(v8369))
  t481 = (0x6 * extract<7:0>(v8369))
  t482 = (0x7 * extract<7:0>(v8369))
  t483 = (0x8 * extract<7:0>(v8369))
  t484 = (0x9 * extract<7:0>(v8369))
  t485 = (0xa * extract<7:0>(v8369))
  t486 = (0xb * extract<7:0>(v8369))
  t487 = (0xc * extract<7:0>(v8369))
  t488 = (0xd * extract<7:0>(v8369))
  t489 = (0xe * extract<7:0>(v8369))
  t490 = (0xf * extract<7:0>(v8369))
  t491 = (0x10 * extract<7:0>(v8369))
  t492 = (0x11 * extract<7:0>(v8369))
  t493 = (0x12 * extract<7:0>(v8369))
  t494 = (0x13 * extract<7:0>(v8369))
  t495 = (0x14 * extract<7:0>(v8369))
  t496 = (0x15 * extract<7:0>(v8369))
  t497 = (0x16 * extract<7:0>(v8369))
  t498 = (0x17 * extract<7:0>(v8369))
  t499 = (0x18 * extract<7:0>(v8369))
  t500 = (0x19 * extract<7:0>(v8369))
  t501 = (0x1a * extract<7:0>(v8369))
  t502 = (0x1b * extract<7:0>(v8369))
  t503 = (0x1c * extract<7:0>(v8369))
  t504 = (0x1d * extract<7:0>(v8369))
  t505 = (0x1e * extract<7:0>(v8369))
  t506 = (0x1f * extract<7:0>(v8369))
  t507 = (0x20 * extract<7:0>(v8369))
  t508 = (0x21 * extract<7:0>(v8369))
  t509 = (0x22 * extract<7:0>(v8369))
  t510 = (0x23 * extract<7:0>(v8369))
  t511 = (0x24 * extract<7:0>(v8369))
  t512 = (0x25 * extract<7:0>(v8369))
  t513 = (0x26 * extract<7:0>(v8369))
  t514 = (0x27 * extract<7:0>(v8369))
  t515 = (0x28 * extract<7:0>(v8369))
  t516 = (0x29 * extract<7:0>(v8369))
  t517 = (0x2a * extract<7:0>(v8369))
  t518 = (0x2b * extract<7:0>(v8369))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141c87aec: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141ffe7ec: mov rbp, rsp
    rbp = v2783;

    // 0x141ffe7f6: mov rsi, qword ptr [r12 + 0x88]
    rsi = v2058;

    // 0x141ffe7fe: mov rdx, qword ptr [r12 + 0xa8]
    rdx = v2315;

    // 0x141ffe806: mov r9, qword ptr [r12 + 0x1a0]
    r9 = v2744;

    // 0x141ffe83d: mov rdi, rdx
    rdi = v2807;

    // 0x141ffe896: add r10, rax
    r10 = v2813;

    // 0x141ffe8bf: mov r8, rdx
    r8 = v3006;

    // 0x141ffe8d6: sub rcx, rax
    rcx = v3030;

    // 0x141ffe8e6: mov r9, qword ptr [r12 + 0xf0]
    r9 = v2406;

    // 0x141ffe8f5: add r10, rax
    r10 = v3062;

    // 0x141ffe8f8: add r10, rdx
    r10 = v3070;

    // 0x141ffe904: mov rdi, rsi
    rdi = v2805;

    // 0x141ffe90e: mov r11, rsi
    r11 = v2805;

    // 0x141ffe911: and r11, rcx
    r11 = t1;

    // 0x141ffe914: mov r10, r9
    r10 = v3056;

    // 0x141ffe91e: mov r15, r9
    r15 = v3056;

    // 0x141ffe92b: shr rdi, 0x18
    rdi = t2;

    // 0x141ffe92f: and rdi, rcx
    rdi = t3;

    // 0x141ffe932: mov rax, r15
    rax = v3136;

    // 0x141ffe93d: mov r14, r10
    r14 = v3150;

    // 0x141ffe944: mov rcx, r14
    rcx = v3190;

    // 0x141ffe94b: add rcx, rax
    rcx = v3173;

    // 0x141ffe94e: mov rax, r12
    rax = v2673;

    // 0x141ffe958: mov r12, r15
    r12 = v3136;

    // 0x141ffe95f: mov rsi, r12
    rsi = v3226;

    // 0x141ffe966: add rsi, rcx
    rsi = v3203;

    // 0x141ffe979: mov rbx, qword ptr [rax + 0x50]
    rbx = v2054;

    // 0x141ffe984: lea r9d, [rsi + rbx]
    r9 = t4;

    // 0x141ffe98c: mov eax, r9d
    rax = t4;

    // 0x141ffe98f: sub r9d, esi
    r9 = t4;

    // 0x141ffe998: mov esi, ebx
    rsi = t5;

    // 0x141ffe99a: and esi, r8d
    rsi = t6;

    // 0x141ffe99d: and eax, r8d
    rax = t7;

    // 0x141ffe9a0: and r9d, r8d
    r9 = t8;

    // 0x141ffe9a3: mov r8, rbx
    r8 = v3263;

    // 0x141ffe9a6: shr r8, 0x1f
    r8 = t9;

    // 0x141ffe9aa: mov ebx, r8d
    rbx = t10;

    // 0x141ffe9b3: and ebx, r13d
    rbx = t11;

    // 0x141ffe9c0: add r8d, ebx
    r8 = t12;

    // 0x141ffe9d0: mov rdi, qword ptr [rbp - 0x100]
    rdi = v2805;

    // 0x141ffe9d7: shr rdi, 0x30
    rdi = t13;

    // 0x141ffe9df: mov r15, qword ptr [rbp - 0xa8]
    r15 = v3056;

    // 0x141ffe9ee: mov r11, rdx
    r11 = v3256;

    // 0x141ffea2b: mov rdi, qword ptr [rbp - 0x98]
    rdi = v3263;

    // 0x141ffea32: mov rcx, rdi
    rcx = v3562;

    // 0x141ffea35: shr rcx, 0x1e
    rcx = t14;

    // 0x141ffea3d: mov ecx, r8d
    rcx = t12;

    // 0x141ffea40: sub ecx, edx
    rcx = t12;

    // 0x141ffea42: add ecx, r11d
    rcx = t12;

    // 0x141ffea45: mov r10d, ecx
    r10 = t12;

    // 0x141ffea48: shl rcx, 0x1f
    rcx = t15;

    // 0x141ffea4c: or r9, rcx
    r9 = t16;

    // 0x141ffea4f: mov r14, rdi
    r14 = v3562;

    // 0x141ffea52: shr r14, 0x3d
    r14 = t17;

    // 0x141ffea64: and r10d, r15d
    r10 = t18;

    // 0x141ffea67: mov rax, rdi
    rax = v3562;

    // 0x141ffea6a: shr rax, 0x3e
    rax = t19;

    // 0x141ffea71: add r8d, r11d
    r8 = t12;

    // 0x141ffea74: and r8d, r15d
    r8 = t20;

    // 0x141ffea7b: seta dil
    rdi = t21;

    // 0x141ffea96: seta dil
    rdi = t21;

    // 0x141ffeaac: add cl, al
    rcx = t22;

    // 0x141ffeaae: add cl, bl
    rcx = t22;

    // 0x141ffeab0: sub cl, sil
    rcx = t22;

    // 0x141ffeab3: movzx eax, cl
    rax = t23;

    // 0x141ffeab6: shl rax, 0x3e
    rax = t24;

    // 0x141ffeac4: and r9, rcx
    r9 = t25;

    // 0x141ffeac7: or r9, rax
    r9 = t26;

    // 0x141ffead6: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v3056;

    // 0x141ffeadd: mov rcx, rsi
    rcx = v3835;

    // 0x141ffeae3: mov r14, rsi
    r14 = v3835;

    // 0x141ffeae6: mov r13, rsi
    r13 = v3835;

    // 0x141ffeaf7: mov r11, r10
    r11 = v3864;

    // 0x141ffeb05: add r11, rax
    r11 = v3877;

    // 0x141ffeb0f: mov rdi, r8
    rdi = v3889;

    // 0x141ffeb16: add rdi, r11
    rdi = v3881;

    // 0x141ffeb6f: mov r15, r13
    r15 = v3848;

    // 0x141ffeb98: mov r10, rsi
    r10 = v3919;

    // 0x141ffec38: or rdx, rax
    rdx = v4353;

    // 0x141ffec3b: mov r9, qword ptr [rbp - 0xf0]
    r9 = v3815;

    // 0x141ffec42: sub rdx, r9
    rdx = t27;

    // 0x141ffec4c: mov rax, rdx
    rax = v4378;

    // 0x141ffec5e: mov r12, qword ptr [rbp - 0x38]
    r12 = v2809;

    // 0x141ffec65: sub rcx, r9
    rcx = t28;

    // 0x141ffec68: sub rcx, rax
    rcx = v4414;

    // 0x141ffec75: add rdx, rcx
    rdx = t29;

    // 0x141ffec78: add rax, r9
    rax = v4376;

    // 0x141ffec7b: mov r15, qword ptr [rbp - 0x50]
    r15 = v3006;

    // 0x141ffec83: add rdx, rax
    rdx = v4440;

    // 0x141ffec86: mov rax, qword ptr [rbp - 0xe8]
    rax = v2673;

    // 0x141ffec8d: mov rcx, qword ptr [rax]
    rcx = v2710;

    // 0x141ffec97: mov rcx, qword ptr [rax + 8]
    rcx = v2048;

    // 0x141ffeca6: mov rcx, qword ptr [rax + 0xc0]
    rcx = v2390;

    // 0x141ffecb4: mov r14, qword ptr [rax + 0xf8]
    r14 = v2053;

    // 0x141ffecbb: mov rcx, qword ptr [rax + 0x100]
    rcx = v2055;

    // 0x141ffecc9: mov r10, qword ptr [rax + 0x120]
    r10 = v2057;

    // 0x141ffecd4: mov rcx, qword ptr [rax + 0x150]
    rcx = v2403;

    // 0x141ffece2: mov r9, qword ptr [rax + 0x158]
    r9 = v2059;

    // 0x141ffecf0: mov rax, qword ptr [rax + 0x198]
    rax = v2729;

    // 0x141ffed08: mov rcx, qword ptr [rbp - 0x18]
    rcx = v3078;

    // 0x141ffed1d: mov rax, qword ptr [rbp - 0x108]
    rax = v2807;

    // 0x141ffedaf: mov rdx, r10
    rdx = v4520;

    // 0x141ffedb2: imul rdx, r8
    rdx = t30;

    // 0x141ffedb6: add rdx, qword ptr [rsi + r11]
    rdx = v4732;

    // 0x141ffedcf: imul r9, rdx
    r9 = t31;

    // 0x141ffedd3: add r9, qword ptr [rdi + r11]
    r9 = v4761;

    // 0x141ffee32: mov r13, r9
    r13 = v4857;

    // 0x141ffee53: mov rsi, r11
    rsi = v4598;

    // 0x141ffee5a: mov r11, r15
    r11 = v4448;

    // 0x141ffee67: mov rcx, r14
    rcx = v4505;

    // 0x141ffee6a: imul rcx, rdx
    rcx = t32;

    // 0x141ffee6e: add rcx, qword ptr [rdi + rsi]
    rcx = v4913;

    // 0x141ffee93: mov r15, rax
    r15 = v4955;

    // 0x141ffeea0: mov rsi, rbx
    rsi = v4490;

    // 0x141ffeeaa: mov rcx, rsi
    rcx = v4976;

    // 0x141ffeeb1: mov rdx, rsi
    rdx = v4976;

    // 0x141ffeec5: mov r8, rbx
    r8 = v4490;

    // 0x141ffeecf: mov rcx, r8
    rcx = v5016;

    // 0x141ffeed6: mov r9, r8
    r9 = v5016;

    // 0x141ffeef8: mov rsi, rbx
    rsi = v4490;

    // 0x141ffef02: mov rcx, rsi
    rcx = v5078;

    // 0x141ffef09: mov r8, rsi
    r8 = v5078;

    // 0x141ffef64: mov r8, rbx
    r8 = v4490;

    // 0x141ffef75: mov rcx, r8
    rcx = v5234;

    // 0x141ffef7c: mov r9, r8
    r9 = v5234;

    // 0x141ffefba: mov r8, rbx
    r8 = v4490;

    // 0x141ffefc4: mov rcx, r8
    rcx = v5337;

    // 0x141ffefcb: mov r9, r8
    r9 = v5337;

    // 0x141ffefff: mov rbx, rcx
    rbx = v5418;

    // 0x141fff013: mov r8, r14
    r8 = v4505;

    // 0x141fff016: xor r8, rdi
    r8 = t33;

    // 0x141fff019: imul r8, rdi
    r8 = t34;

    // 0x141fff01d: mov rcx, r8
    rcx = v5449;

    // 0x141fff020: shr rcx, 0x3c
    rcx = t35;

    // 0x141fff024: mov rsi, r8
    rsi = v5449;

    // 0x141fff027: shr rsi, 0x20
    rsi = t36;

    // 0x141fff02b: shr rsi, cl
    rsi = t37;

    // 0x141fff038: mov r10, r14
    r10 = v4505;

    // 0x141fff03b: xor r10, r9
    r10 = t38;

    // 0x141fff03e: imul r10, r9
    r10 = t39;

    // 0x141fff042: mov rcx, r10
    rcx = v5489;

    // 0x141fff045: shr rcx, 0x3c
    rcx = t40;

    // 0x141fff049: mov rdx, r10
    rdx = v5489;

    // 0x141fff04c: shr rdx, 0x20
    rdx = t41;

    // 0x141fff050: shr rdx, cl
    rdx = t42;

    // 0x141fff053: xor rsi, r8
    rsi = t43;

    // 0x141fff056: imul rsi, rdi
    rsi = t44;

    // 0x141fff05a: xor rdx, r10
    rdx = t45;

    // 0x141fff05d: imul rdx, r9
    rdx = t46;

    // 0x141fff061: xor rsi, rdx
    rsi = t47;

    // 0x141fff06e: xor rdi, rsi
    rdi = t48;

    // 0x141fff07b: mov r8, r14
    r8 = v4505;

    // 0x141fff07e: xor r8, rsi
    r8 = t49;

    // 0x141fff081: imul r8, rsi
    r8 = t50;

    // 0x141fff085: mov rcx, r8
    rcx = v5567;

    // 0x141fff088: shr rcx, 0x3c
    rcx = t51;

    // 0x141fff08c: mov r9, r8
    r9 = v5567;

    // 0x141fff08f: shr r9, 0x20
    r9 = t52;

    // 0x141fff093: shr r9, cl
    r9 = t53;

    // 0x141fff096: xor r9, r8
    r9 = t54;

    // 0x141fff099: imul r9, rsi
    r9 = t55;

    // 0x141fff09d: xor r9, rdx
    r9 = t56;

    // 0x141fff0aa: xor rcx, r9
    rcx = t57;

    // 0x141fff0b4: mov r10, qword ptr [rbp - 0x28]
    r10 = v2837;

    // 0x141fff0c9: sub rsi, rax
    rsi = v5649;

    // 0x141fff0d0: or rcx, rdi
    rcx = t58;

    // 0x141fff0d3: sete bl
    rbx = t59;

    // 0x141fff0e0: mov r8, r14
    r8 = v4505;

    // 0x141fff0e7: xor r8, rdi
    r8 = t60;

    // 0x141fff0ea: imul r8, rdi
    r8 = t61;

    // 0x141fff0ee: mov rcx, r8
    rcx = v5694;

    // 0x141fff0f1: shr rcx, 0x3c
    rcx = t62;

    // 0x141fff0f5: mov r9, r8
    r9 = v5694;

    // 0x141fff0f8: shr r9, 0x20
    r9 = t63;

    // 0x141fff0fc: shr r9, cl
    r9 = t64;

    // 0x141fff0ff: xor r9, r8
    r9 = t65;

    // 0x141fff102: imul r9, rdi
    r9 = t66;

    // 0x141fff106: mov rdi, r10
    rdi = v5629;

    // 0x141fff10c: xor r9, rdx
    r9 = t67;

    // 0x141fff122: sete r8b
    r8 = t68;

    // 0x141fff12d: mov r10, r8
    r10 = v5766;

    // 0x141fff13e: mov r8, r14
    r8 = v4505;

    // 0x141fff141: xor r8, rdi
    r8 = t69;

    // 0x141fff144: imul r8, rdi
    r8 = t70;

    // 0x141fff148: mov rcx, r8
    rcx = v5797;

    // 0x141fff14b: shr rcx, 0x3c
    rcx = t71;

    // 0x141fff14f: mov r9, r8
    r9 = v5797;

    // 0x141fff152: shr r9, 0x20
    r9 = t72;

    // 0x141fff156: shr r9, cl
    r9 = t73;

    // 0x141fff159: xor r9, r8
    r9 = t74;

    // 0x141fff15c: imul r9, rdi
    r9 = t75;

    // 0x141fff160: xor r9, rdx
    r9 = t76;

    // 0x141fff163: add rsi, rax
    rsi = v5623;

    // 0x141fff166: sub r9, rsi
    r9 = v5837;

    // 0x141fff173: add r13, r9
    r13 = t77;

    // 0x141fff184: mov r8, qword ptr [rbp - 0x98]
    r8 = v3263;

    // 0x141fff18b: mov rdx, r8
    rdx = v5876;

    // 0x141fff18e: xor rdx, rax
    rdx = t78;

    // 0x141fff191: imul rdx, rax
    rdx = t79;

    // 0x141fff195: mov rcx, rdx
    rcx = v5887;

    // 0x141fff198: shr rcx, 0x3c
    rcx = t80;

    // 0x141fff19c: mov rdi, rdx
    rdi = v5887;

    // 0x141fff19f: shr rdi, 0x20
    rdi = t81;

    // 0x141fff1a3: shr rdi, cl
    rdi = t82;

    // 0x141fff1a6: add r13, rsi
    r13 = v5844;

    // 0x141fff1a9: xor rdi, rdx
    rdi = t83;

    // 0x141fff1ac: imul rdi, rax
    rdi = t84;

    // 0x141fff1ba: mov rsi, r8
    rsi = v5876;

    // 0x141fff1bd: mov r9, r8
    r9 = v5876;

    // 0x141fff1c0: xor rsi, rdx
    rsi = t85;

    // 0x141fff1c3: imul rsi, rdx
    rsi = t86;

    // 0x141fff1c7: mov rcx, rsi
    rcx = v5948;

    // 0x141fff1ca: shr rcx, 0x3c
    rcx = t87;

    // 0x141fff1ce: mov rax, rsi
    rax = v5948;

    // 0x141fff1d1: shr rax, 0x20
    rax = t88;

    // 0x141fff1d5: shr rax, cl
    rax = t89;

    // 0x141fff1d8: xor rax, rsi
    rax = t90;

    // 0x141fff1db: imul rax, rdx
    rax = t91;

    // 0x141fff1df: xor rdi, rax
    rdi = t92;

    // 0x141fff1ec: xor rdx, rdi
    rdx = t93;

    // 0x141fff1f9: xor r8, rdi
    r8 = t94;

    // 0x141fff1fc: imul r8, rdi
    r8 = t95;

    // 0x141fff200: mov rcx, r8
    rcx = v6013;

    // 0x141fff203: shr rcx, 0x3c
    rcx = t96;

    // 0x141fff207: mov rsi, r8
    rsi = v6013;

    // 0x141fff20a: shr rsi, 0x20
    rsi = t97;

    // 0x141fff20e: shr rsi, cl
    rsi = t98;

    // 0x141fff211: xor rsi, r8
    rsi = t99;

    // 0x141fff214: imul rsi, rdi
    rsi = t100;

    // 0x141fff218: xor rsi, rax
    rsi = t101;

    // 0x141fff225: mov r8, r9
    r8 = v5939;

    // 0x141fff228: mov r10, r9
    r10 = v5939;

    // 0x141fff22b: xor r8, rdi
    r8 = t102;

    // 0x141fff22e: imul r8, rdi
    r8 = t103;

    // 0x141fff232: mov rcx, r8
    rcx = v6073;

    // 0x141fff235: shr rcx, 0x3c
    rcx = t104;

    // 0x141fff239: mov r9, r8
    r9 = v6073;

    // 0x141fff23c: shr r9, 0x20
    r9 = t105;

    // 0x141fff240: shr r9, cl
    r9 = t106;

    // 0x141fff24d: xor rcx, rsi
    rcx = t107;

    // 0x141fff250: or rcx, rdx
    rcx = t108;

    // 0x141fff253: xor r9, r8
    r9 = t109;

    // 0x141fff256: imul r9, rdi
    r9 = t110;

    // 0x141fff25a: xor r9, rax
    r9 = t111;

    // 0x141fff267: xor rdx, r9
    rdx = t112;

    // 0x141fff26a: mov rdi, qword ptr [rbp - 8]
    rdi = v2926;

    // 0x141fff27d: sub r8, r13
    r8 = v6156;

    // 0x141fff28e: mov rbx, r8
    rbx = v6179;

    // 0x141fff293: or rdx, rcx
    rdx = t113;

    // 0x141fff296: sete sil
    rsi = t114;

    // 0x141fff29a: mov r9, rsi
    r9 = v6199;

    // 0x141fff2a7: mov rsi, r10
    rsi = v6064;

    // 0x141fff2aa: xor rsi, rdx
    rsi = t115;

    // 0x141fff2ad: imul rsi, rdx
    rsi = t116;

    // 0x141fff2b1: mov rcx, rsi
    rcx = v6214;

    // 0x141fff2b4: shr rcx, 0x3c
    rcx = t117;

    // 0x141fff2b8: mov r8, rsi
    r8 = v6214;

    // 0x141fff2bb: shr r8, 0x20
    r8 = t118;

    // 0x141fff2bf: shr r8, cl
    r8 = t119;

    // 0x141fff2c5: mov r10, r9
    r10 = v6243;

    // 0x141fff2c8: xor r8, rsi
    r8 = t120;

    // 0x141fff2cb: imul r8, rdx
    r8 = t121;

    // 0x141fff2cf: xor r8, rax
    r8 = t122;

    // 0x141fff2d9: mov rdx, r8
    rdx = v6263;

    // 0x141fff2dc: sub rdx, r13
    rdx = v6281;

    // 0x141fff2df: sub rdx, rbx
    rdx = v6283;

    // 0x141fff2e2: mov r14, rbx
    r14 = v6183;

    // 0x141fff2f3: mov r8, qword ptr [rbp - 0x40]
    r8 = v4711;

    // 0x141fff2f7: mov rdi, r8
    rdi = v6314;

    // 0x141fff2fa: xor rdi, rsi
    rdi = v6312;

    // 0x141fff301: mov rcx, rdi
    rcx = v6325;

    // 0x141fff308: mov rax, rdi
    rax = v6325;

    // 0x141fff31c: add rbx, rdx
    rbx = t123;

    // 0x141fff330: mov rsi, r8
    rsi = v6314;

    // 0x141fff333: xor rsi, rdx
    rsi = v6375;

    // 0x141fff33a: mov rcx, rsi
    rcx = v6386;

    // 0x141fff341: mov rdi, rsi
    rdi = v6386;

    // 0x141fff36c: mov rdi, r8
    rdi = v6314;

    // 0x141fff36f: mov r9, r8
    r9 = v6314;

    // 0x141fff372: xor rdi, rsi
    rdi = v6442;

    // 0x141fff379: mov rcx, rdi
    rcx = v6455;

    // 0x141fff380: mov r8, rdi
    r8 = v6455;

    // 0x141fff3a1: mov rsi, rbx
    rsi = v6356;

    // 0x141fff3b6: add r12, r13
    r12 = v5916;

    // 0x141fff3c3: sub r14, r12
    r14 = v6547;

    // 0x141fff3e5: mov rdi, r9
    rdi = v6446;

    // 0x141fff3e8: mov rbx, r9
    rbx = v6446;

    // 0x141fff3eb: xor rdi, rdx
    rdi = v6583;

    // 0x141fff3f2: mov rcx, rdi
    rcx = v6596;

    // 0x141fff3f9: mov r9, rdi
    r9 = v6596;

    // 0x141fff426: mov rdi, qword ptr [rbp - 0x58]
    rdi = v5118;

    // 0x141fff436: mov r15, qword ptr [rbp - 0xc8]
    r15 = v4464;

    // 0x141fff43d: mov r9, r15
    r9 = v6686;

    // 0x141fff443: mov rdi, r9
    rdi = v6690;

    // 0x141fff462: sub rdi, rdx
    rdi = v6700;

    // 0x141fff465: mov rdx, qword ptr [rbp - 0x60]
    rdx = v5133;

    // 0x141fff469: add rdi, qword ptr [rdx + rcx]
    rdi = v6733;

    // 0x141fff477: xor rbx, r11
    rbx = v6751;

    // 0x141fff47e: mov rcx, rbx
    rcx = v6760;

    // 0x141fff485: mov rdx, rbx
    rdx = v6760;

    // 0x141fff4b0: sub rdx, r13
    rdx = v6809;

    // 0x141fff4b3: sub rdx, qword ptr [rbp - 0x48]
    rdx = v6837;

    // 0x141fff4b7: sub rdx, qword ptr [rbp - 8]
    rdx = v6845;

    // 0x141fff4bb: sub rdx, r14
    rdx = v6853;

    // 0x141fff4cb: add r12, r15
    r12 = v6686;

    // 0x141fff4ce: add r12, r14
    r12 = v6879;

    // 0x141fff4d1: mov r11, rsi
    r11 = v6791;

    // 0x141fff4df: add r12, rax
    r12 = v6887;

    // 0x141fff4e2: mov r15, qword ptr [rbp - 0x28]
    r15 = v5766;

    // 0x141fff4e6: or r15, qword ptr [rbp - 0x68]
    r15 = v5631;

    // 0x141fff4ea: mov rax, qword ptr [rbp - 0x70]
    rax = v5297;

    // 0x141fff4f2: mov rdx, qword ptr [rbp - 0x18]
    rdx = v5401;

    // 0x141fff4f9: mov r8, qword ptr [rbp - 0xb8]
    r8 = v6166;

    // 0x141fff500: or rdx, r8
    rdx = v6940;

    // 0x141fff503: mov rsi, r10
    rsi = v6250;

    // 0x141fff506: or rdx, r10
    rdx = v6949;

    // 0x141fff509: or rdx, r15
    rdx = v6958;

    // 0x141fff51e: mov rbx, qword ptr [rbp - 0x10]
    rbx = v4505;

    // 0x141fff522: imul rcx, rbx
    rcx = t124;

    // 0x141fff52a: imul rbx, rdx
    rbx = v6987;

    // 0x141fff53b: imul rcx, rbx
    rcx = t125;

    // 0x141fff543: imul rbx, rax
    rbx = t126;

    // 0x141fff547: add rbx, qword ptr [rbp - 0x80]
    rbx = t127;

    // 0x141fff55d: mov rbx, qword ptr [rbp - 0x20]
    rbx = v4520;

    // 0x141fff561: imul rcx, rbx
    rcx = t128;

    // 0x141fff569: imul rbx, rdx
    rbx = v7059;

    // 0x141fff57a: imul rcx, rbx
    rcx = t129;

    // 0x141fff582: imul rbx, rax
    rbx = t130;

    // 0x141fff586: add rbx, qword ptr [rbp - 0x88]
    rbx = t131;

    // 0x141fff598: imul rdx, qword ptr [rbp - 0xe0]
    rdx = v4546;

    // 0x141fff5ad: imul rax, rdx
    rax = t132;

    // 0x141fff5c2: imul rdx, rax
    rdx = t133;

    // 0x141fff5c6: add rdx, qword ptr [rbp - 0x30]
    rdx = t134;

    // 0x141fff5db: mov r14, rax
    r14 = v7193;

    // 0x141fff5e8: mov rbx, qword ptr [rbp - 0x38]
    rbx = v2809;

    // 0x141fff5fc: sub r9, qword ptr [rbp - 0xc0]
    r9 = t135;

    // 0x141fff603: add rdx, r9
    rdx = t136;

    // 0x141fff63e: add rdi, rax
    rdi = v7280;

    // 0x141fff649: sub rax, rdi
    rax = v7276;

    // 0x141fff656: add rdi, rax
    rdi = v7313;

    // 0x141fff664: sub rax, rdi
    rax = v7305;

    // 0x141fff667: add rdx, rax
    rdx = v7251;

    // 0x141fff67c: sub rax, rdx
    rax = v7338;

    // 0x141fff689: add rcx, rax
    rcx = v7388;

    // 0x141fff694: mov r12, qword ptr [rbp - 0x140]
    r12 = v4490;

    // 0x141fff69b: mov rdi, qword ptr [rbp - 0x158]
    rdi = v4477;

    // 0x141fff6a2: sub rdi, r12
    rdi = t137;

    // 0x141fff6a5: mov rdx, r11
    rdx = v6895;

    // 0x141fff6a8: or rdx, qword ptr [rbp - 0xb0]
    rdx = v6557;

    // 0x141fff6af: mov r9, qword ptr [rbp - 0x148]
    r9 = v4888;

    // 0x141fff6b9: mov r11, r12
    r11 = v7407;

    // 0x141fff6c0: mov r15, qword ptr [rbp - 0x98]
    r15 = v3263;

    // 0x141fff6c7: mov r10, qword ptr [rbp - 0x50]
    r10 = v6671;

    // 0x141fff6cb: sub r10, r15
    r10 = t138;

    // 0x141fff6d2: mov r13, qword ptr [rbp - 0x100]
    r13 = v2805;

    // 0x141fff6d9: mov r8, qword ptr [rbp - 0x150]
    r8 = v4871;

    // 0x141fff6e0: sub r8, r13
    r8 = t139;

    // 0x141fff6e7: mov rax, qword ptr [rbp - 0x10]
    rax = v7036;

    // 0x141fff6f3: mov rax, qword ptr [rbp - 0x20]
    rax = v7108;

    // 0x141fff6ff: mov rax, qword ptr [rbp - 0x40]
    rax = v4711;

    // 0x141fff703: sub rax, qword ptr [rbp - 0xf8]
    rax = t140;

    // 0x141fff712: mov rax, qword ptr [rbp - 0x18]
    rax = v7172;

    // 0x141fff729: mov rax, qword ptr [rbp - 8]
    rax = v7232;

    // 0x141fff73d: or rdx, rsi
    rdx = v6956;

    // 0x141fff740: mov r12, qword ptr [rbp - 0xa0]
    r12 = v5418;

    // 0x141fff747: mov rsi, r12
    rsi = v7606;

    // 0x141fff74a: mov rax, qword ptr [rbp - 0xd8]
    rax = v4507;

    // 0x141fff755: mov r14, qword ptr [rbp - 0x160]
    r14 = v4559;

    // 0x141fff75c: sub r14, rax
    r14 = t141;

    // 0x141fff76d: add r14, rcx
    r14 = v7618;

    // 0x141fff770: mov rax, qword ptr [rbp - 0x28]
    rax = v6922;

    // 0x141fff778: or rax, r12
    rax = v7606;

    // 0x141fff783: or rbx, rdx
    rbx = v7599;

    // 0x141fff78a: mov r12, qword ptr [rbp - 0xe8]
    r12 = v2673;

    // 0x141fff791: mov rdi, qword ptr [rbp - 0x30]
    rdi = v7255;

    // 0x141fff799: add rbx, r11
    rbx = v7438;

    // 0x141fff7a1: add r9, r11
    r9 = v7438;

    // 0x141fff7a9: add r10, r15
    r10 = v7444;

    // 0x141fff7b1: add r8, r13
    r8 = v7460;

    // 0x141fff7bc: mov r9, qword ptr [rbp - 0xb0]
    r9 = v6557;

    // 0x141fff7c3: mov rdi, qword ptr [rbp - 0x128]
    rdi = v6965;

    // 0x141fff7ca: or rdi, r9
    rdi = v7773;

    // 0x141fff7cd: mov r10, qword ptr [rbp - 0x118]
    r10 = v6791;

    // 0x141fff7d4: or rdi, r10
    rdi = v7775;

    // 0x141fff7e1: imul rbx, rdi
    rbx = v7791;

    // 0x141fff7f2: imul r15, qword ptr [rbp - 0x108]
    r15 = v2807;

    // 0x141fff802: mov rbx, qword ptr [rbp - 0xa8]
    rbx = v3056;

    // 0x141fff809: mov rdi, qword ptr [rbp - 0xf0]
    rdi = v3815;

    // 0x141fff810: sub rbx, rdi
    rbx = t142;

    // 0x141fff817: add rdi, rax
    rdi = v7824;

    // 0x141fff81a: mov r15, qword ptr [rbp - 0x168]
    r15 = v4378;

    // 0x141fff821: sub r15, rax
    r15 = v7846;

    // 0x141fff824: sub rbx, rax
    rbx = v7826;

    // 0x141fff827: mov r8, qword ptr [rbp - 0xb8]
    r8 = v6166;

    // 0x141fff832: add rdi, r15
    rdi = v7838;

    // 0x141fff835: sub rbx, r15
    rbx = v7856;

    // 0x141fff83c: add rbx, rdi
    rbx = v7870;

    // 0x141fff847: mov rax, qword ptr [rbp - 0x68]
    rax = v7017;

    // 0x141fff84b: add rax, qword ptr [rbp - 0x70]
    rax = t143;

    // 0x141fff84f: mov rdx, qword ptr [rbp - 0x10]
    rdx = v7478;

    // 0x141fff853: add rdx, rax
    rdx = v7911;

    // 0x141fff86c: add rax, qword ptr [rbp - 0xd8]
    rax = v4507;

    // 0x141fff873: mov rdx, r9
    rdx = v7771;

    // 0x141fff876: or rdx, r8
    rdx = v7864;

    // 0x141fff879: or rdx, qword ptr [rbp - 0x120]
    rdx = v6250;

    // 0x141fff880: add rax, r14
    rax = v7946;

    // 0x141fff883: sub rcx, r14
    rcx = v7628;

    // 0x141fff886: or rdx, r10
    rdx = v7782;

    // 0x141fff88d: add rcx, rax
    rcx = v7970;

    // 0x141fff898: mov rax, qword ptr [rbp - 0x78]
    rax = v7089;

    // 0x141fff89c: add rax, qword ptr [rbp - 0x80]
    rax = t144;

    // 0x141fff8a0: mov rcx, qword ptr [rbp - 0x20]
    rcx = v7495;

    // 0x141fff8a4: add rcx, rax
    rcx = v8018;

    // 0x141fff8af: mov rax, qword ptr [rbp - 0x40]
    rax = v7520;

    // 0x141fff8b3: add rax, qword ptr [rbp - 0xf8]
    rax = v4533;

    // 0x141fff8cf: imul rax, qword ptr [rbp - 0xe0]
    rax = t145;

    // 0x141fff8d7: mov rcx, qword ptr [rbp - 0x88]
    rcx = v7151;

    // 0x141fff8de: add rcx, rax
    rcx = t146;

    // 0x141fff8e1: mov rax, qword ptr [rbp - 0x18]
    rax = v7537;

    // 0x141fff8e5: add rax, rcx
    rax = v8083;

    // 0x141fff8f0: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v4464;

    // 0x141fff8f7: mov rax, qword ptr [rbp - 0xd0]
    rax = v5148;

    // 0x141fff901: add rax, qword ptr [rbp - 0x58]
    rax = v8116;

    // 0x141fff905: mov rcx, rax
    rcx = v8124;

    // 0x141fff915: add rax, qword ptr [rbp - 0x90]
    rax = v8136;

    // 0x141fff924: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v6263;

    // 0x141fff92b: add rcx, rdx
    rcx = t147;

    // 0x141fff938: add rax, rcx
    rax = t148;

    // 0x141fff93b: add rax, qword ptr [rbp - 8]
    rax = v8175;

    // 0x141fff947: mov rsi, qword ptr [rbp - 0x60]
    rsi = v6818;

    // 0x141fff94f: mov rcx, qword ptr [rbp - 0x170]
    rcx = v4492;

    // 0x141fff966: add rax, rsi
    rax = v8220;

    // 0x141fff983: add rax, rcx
    rax = v8208;

    // 0x141fff986: add rax, qword ptr [rbp - 0x48]
    rax = v8253;

    // 0x141fff98a: add rax, qword ptr [rbp - 0x138]
    rax = v8261;

    // 0x141fff991: add rax, qword ptr [rbp - 0x130]
    rax = v8269;

    // 0x141fff998: add rax, qword ptr [rbp - 0x38]
    rax = v8277;

    // 0x141fff9b4: pop rbp
    rbp = v2057;

    // 0x14044e770: mov rsp, r12
    rsp = v7680;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7695;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v2050;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v7714;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v7733;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v7752;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v2051;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7890;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v7921;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v7997;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v8028;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v8049;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v8093;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v2049;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14044e780: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t149;
    *(uint8_t*)0x7fff001fee4e = t150;
    *(uint8_t*)0x7fff001fee4d = t151;
    *(uint8_t*)0x7fff001fee4c = t152;
    *(uint8_t*)0x7fff001fee4b = t153;
    *(uint8_t*)0x7fff001fee4a = t154;
    *(uint8_t*)0x7fff001fee49 = t155;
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
    *(uint8_t*)0x7fff001fee77 = t156;
    *(uint8_t*)0x7fff001fee76 = t157;
    *(uint8_t*)0x7fff001fee75 = t158;
    *(uint8_t*)0x7fff001fee74 = t159;
    *(uint8_t*)0x7fff001fee73 = t160;
    *(uint8_t*)0x7fff001fee72 = t161;
    *(uint8_t*)0x7fff001fee71 = t162;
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
    *(uint8_t*)0x7fff001fee97 = t163;
    *(uint8_t*)0x7fff001fee96 = t164;
    *(uint8_t*)0x7fff001fee95 = t165;
    *(uint8_t*)0x7fff001fee94 = t166;
    *(uint8_t*)0x7fff001fee93 = t167;
    *(uint8_t*)0x7fff001fee92 = t168;
    *(uint8_t*)0x7fff001fee91 = t169;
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
    *(uint8_t*)0x7fff001feecf = t170;
    *(uint8_t*)0x7fff001feece = t171;
    *(uint8_t*)0x7fff001feecd = t172;
    *(uint8_t*)0x7fff001feecc = t173;
    *(uint8_t*)0x7fff001feecb = t174;
    *(uint8_t*)0x7fff001feeca = t175;
    *(uint8_t*)0x7fff001feec9 = t176;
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
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t177;
    *(uint8_t*)0x7fff001fee26 = t178;
    *(uint8_t*)0x7fff001fee25 = t179;
    *(uint8_t*)0x7fff001fee24 = t180;
    *(uint8_t*)0x7fff001fee23 = t181;
    *(uint8_t*)0x7fff001fee22 = t182;
    *(uint8_t*)0x7fff001fee21 = t183;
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
    *(uint8_t*)0x7fff001fef2f = t184;
    *(uint8_t*)0x7fff001fef2e = t185;
    *(uint8_t*)0x7fff001fef2d = t186;
    *(uint8_t*)0x7fff001fef2c = t187;
    *(uint8_t*)0x7fff001fef2b = t188;
    *(uint8_t*)0x7fff001fef2a = t189;
    *(uint8_t*)0x7fff001fef29 = t190;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t191;
    *(uint8_t*)0x7fff001fef3e = t192;
    *(uint8_t*)0x7fff001fef3d = t193;
    *(uint8_t*)0x7fff001fef3c = t194;
    *(uint8_t*)0x7fff001fef3b = t195;
    *(uint8_t*)0x7fff001fef3a = t196;
    *(uint8_t*)0x7fff001fef39 = t197;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t198;
    *(uint8_t*)0x7fff001fef46 = t199;
    *(uint8_t*)0x7fff001fef45 = t200;
    *(uint8_t*)0x7fff001fef44 = t201;
    *(uint8_t*)0x7fff001fef43 = t202;
    *(uint8_t*)0x7fff001fef42 = t203;
    *(uint8_t*)0x7fff001fef41 = t204;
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
    *(uint8_t*)0x7fff001fef67 = t205;
    *(uint8_t*)0x7fff001fef66 = t206;
    *(uint8_t*)0x7fff001fef65 = t207;
    *(uint8_t*)0x7fff001fef64 = t208;
    *(uint8_t*)0x7fff001fef63 = t209;
    *(uint8_t*)0x7fff001fef62 = t210;
    *(uint8_t*)0x7fff001fef61 = t211;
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
    *(uint8_t*)0x7fff001fef97 = t212;
    *(uint8_t*)0x7fff001fef96 = t213;
    *(uint8_t*)0x7fff001fef95 = t214;
    *(uint8_t*)0x7fff001fef94 = t215;
    *(uint8_t*)0x7fff001fef93 = t216;
    *(uint8_t*)0x7fff001fef92 = t217;
    *(uint8_t*)0x7fff001fef91 = t218;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t219;
    *(uint8_t*)0x7fff001fef9e = t220;
    *(uint8_t*)0x7fff001fef9d = t221;
    *(uint8_t*)0x7fff001fef9c = t222;
    *(uint8_t*)0x7fff001fef9b = t223;
    *(uint8_t*)0x7fff001fef9a = t224;
    *(uint8_t*)0x7fff001fef99 = t225;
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
    *(uint8_t*)0x7fff001fefb7 = t226;
    *(uint8_t*)0x7fff001fefb6 = t227;
    *(uint8_t*)0x7fff001fefb5 = t228;
    *(uint8_t*)0x7fff001fefb4 = t229;
    *(uint8_t*)0x7fff001fefb3 = t230;
    *(uint8_t*)0x7fff001fefb2 = t231;
    *(uint8_t*)0x7fff001fefb1 = t232;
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

    // 0x140493ba8: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141c87afd: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141c87b0b: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x141c87b20: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x141ffe7eb: push rbp
    *(uint8_t*)0x7fff001fee37 = t205;
    *(uint8_t*)0x7fff001fee36 = t206;
    *(uint8_t*)0x7fff001fee35 = t207;
    *(uint8_t*)0x7fff001fee34 = t208;
    *(uint8_t*)0x7fff001fee33 = t209;
    *(uint8_t*)0x7fff001fee32 = t210;
    *(uint8_t*)0x7fff001fee31 = t211;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141ffe828: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xd9005261a4717a7c;

    // 0x141ffe82f: mov qword ptr [rbp - 0x28], r8
    *(uint64_t*)0x7fff001fee08 = v2837;

    // 0x141ffe840: mov qword ptr [rbp - 0x108], rdx
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x7f;
    *(uint8_t*)0x7fff001fed2c = 0xff;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x1f;
    *(uint8_t*)0x7fff001fed29 = 0xf0;
    *(uint64_t*)0x7fff001fed28 = v2807;

    // 0x141ffe865: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xa05d6aaf47434335;

    // 0x141ffe87b: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xa05d6aaf47434336;

    // 0x141ffe881: mov qword ptr [rbp - 8], rdx
    *(uint64_t*)0x7fff001fee28 = v2926;

    // 0x141ffe892: mov qword ptr [rbp - 0x38], r9
    *(uint64_t*)0x7fff001fedf8 = v2809;

    // 0x141ffe8b9: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x6835ffb416746fba;

    // 0x141ffe8c2: mov qword ptr [rbp - 0x50], rdx
    *(uint64_t*)0x7fff001fede0 = v3006;

    // 0x141ffe8fb: mov qword ptr [rbp - 0x18], r10
    *(uint64_t*)0x7fff001fee18 = v3078;

    // 0x141ffe907: mov qword ptr [rbp - 0x100], rsi
    *(uint8_t*)0x7fff001fed37 = t233;
    *(uint8_t*)0x7fff001fed36 = t234;
    *(uint8_t*)0x7fff001fed35 = t235;
    *(uint8_t*)0x7fff001fed34 = t236;
    *(uint8_t*)0x7fff001fed33 = t237;
    *(uint8_t*)0x7fff001fed32 = t238;
    *(uint8_t*)0x7fff001fed31 = t239;
    *(uint64_t*)0x7fff001fed30 = v2805;

    // 0x141ffe917: mov qword ptr [rbp - 0xa8], r9
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v3056;

    // 0x141ffe939: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v3173;

    // 0x141ffe951: mov qword ptr [rbp - 0xe8], r12
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x7f;
    *(uint8_t*)0x7fff001fed4c = 0xff;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x1f;
    *(uint8_t*)0x7fff001fed49 = 0xee;
    *(uint64_t*)0x7fff001fed48 = v2673;

    // 0x141ffe97d: mov qword ptr [rbp - 0x98], rbx
    *(uint8_t*)0x7fff001fed9f = t240;
    *(uint8_t*)0x7fff001fed9e = t241;
    *(uint8_t*)0x7fff001fed9d = t242;
    *(uint8_t*)0x7fff001fed9c = t243;
    *(uint8_t*)0x7fff001fed9b = t244;
    *(uint8_t*)0x7fff001fed9a = t245;
    *(uint8_t*)0x7fff001fed99 = t246;
    *(uint64_t*)0x7fff001fed98 = v3263;

    // 0x141ffe984: lea r9d, [rsi + rbx]
    *(bytes<0>*)<sym> = t247;

    // 0x141ffe998: mov esi, ebx
    *(bytes<0>*)<sym> = t247;

    // 0x141ffe99a: and esi, r8d
    *(bytes<0>*)<sym> = t248;

    // 0x141ffe99d: and eax, r8d
    *(bytes<0>*)<sym> = t249;

    // 0x141ffe9a0: and r9d, r8d
    *(bytes<0>*)<sym> = t249;

    // 0x141ffe9aa: mov ebx, r8d
    *(bytes<0>*)<sym> = t250;

    // 0x141ffe9b3: and ebx, r13d
    *(bytes<0>*)<sym> = t251;

    // 0x141ffe9b6: mov dword ptr [rbp - 0x20], ebx
    *(uint8_t*)0x7fff001fee13 = t252;
    *(uint8_t*)0x7fff001fee12 = t253;
    *(uint8_t*)0x7fff001fee11 = t254;
    *(uint32_t*)0x7fff001fee10 = v3347;

    // 0x141ffe9bb: cmp esi, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x141ffe9c0: add r8d, ebx
    *(bytes<0>*)<sym> = t250;

    // 0x141ffe9c5: cmp r9d, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x141ffe9ff: cmp qword ptr [rbp - 0x10], rcx
    *(bytes<0>*)<sym> = v3173;

    // 0x141ffea12: cmp rdx, rcx
    *(bytes<0>*)<sym> = v3256;

    // 0x141ffea64: and r10d, r15d
    *(bytes<0>*)<sym> = t255;

    // 0x141ffea74: and r8d, r15d
    *(bytes<0>*)<sym> = t255;

    // 0x141ffea77: cmp dword ptr [rbp - 0x20], r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141ffea82: test r11d, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141ffea93: cmp r10d, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141ffea9a: test edx, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141ffeab3: movzx eax, cl
    *(bytes<0>*)<sym> = t256;
    *(bytes<0>*)<sym> = t257;

    // 0x141ffeaca: mov qword ptr [rbp - 0xf0], r9
    *(uint8_t*)0x7fff001fed47 = t258;
    *(uint8_t*)0x7fff001fed46 = t259;
    *(uint8_t*)0x7fff001fed45 = t260;
    *(uint8_t*)0x7fff001fed44 = t261;
    *(uint8_t*)0x7fff001fed43 = t262;
    *(uint8_t*)0x7fff001fed42 = t263;
    *(uint8_t*)0x7fff001fed41 = t264;
    *(uint64_t*)0x7fff001fed40 = v3815;

    // 0x141ffeb5a: cmp r12d, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141ffeb62: cmp edx, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141ffeba1: cmp rax, r11
    *(bytes<0>*)<sym> = v3877;

    // 0x141ffeba7: cmp rsi, r11
    *(bytes<0>*)<sym> = v3919;

    // 0x141ffebee: test r10d, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141ffec02: cmp r10d, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x141ffec0c: cmp r8d, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141ffec12: test esi, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141ffec45: mov qword ptr [rbp - 0x168], rdx
    *(uint8_t*)0x7fff001feccf = t265;
    *(uint8_t*)0x7fff001fecce = t266;
    *(uint8_t*)0x7fff001feccd = t267;
    *(uint8_t*)0x7fff001feccc = t268;
    *(uint8_t*)0x7fff001feccb = t269;
    *(uint8_t*)0x7fff001fecca = t270;
    *(uint8_t*)0x7fff001fecc9 = t271;
    *(uint64_t*)0x7fff001fecc8 = v4378;

    // 0x141ffec90: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = 0x5f;
    *(uint8_t*)0x7fff001fed6e = 0xb4;
    *(uint8_t*)0x7fff001fed6d = 0x92;
    *(uint8_t*)0x7fff001fed6c = 0xf0;
    *(uint8_t*)0x7fff001fed6b = 0xbd;
    *(uint8_t*)0x7fff001fed6a = 0x6c;
    *(uint8_t*)0x7fff001fed69 = 0x1e;
    *(uint64_t*)0x7fff001fed68 = v4464;

    // 0x141ffec9b: mov qword ptr [rbp - 0x158], rcx
    *(uint8_t*)0x7fff001fecdf = t272;
    *(uint8_t*)0x7fff001fecde = t273;
    *(uint8_t*)0x7fff001fecdd = t274;
    *(uint8_t*)0x7fff001fecdc = t275;
    *(uint8_t*)0x7fff001fecdb = t276;
    *(uint8_t*)0x7fff001fecda = t277;
    *(uint8_t*)0x7fff001fecd9 = t278;
    *(uint64_t*)0x7fff001fecd8 = v4477;

    // 0x141ffecad: mov qword ptr [rbp - 0x170], rcx
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x1;
    *(uint8_t*)0x7fff001fecc3 = 0x40;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x3d;
    *(uint64_t*)0x7fff001fecc0 = v4492;

    // 0x141ffecc2: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = t279;
    *(uint8_t*)0x7fff001fed5e = t280;
    *(uint8_t*)0x7fff001fed5d = t281;
    *(uint8_t*)0x7fff001fed5c = t282;
    *(uint8_t*)0x7fff001fed5b = t283;
    *(uint8_t*)0x7fff001fed5a = t284;
    *(uint8_t*)0x7fff001fed59 = t285;
    *(uint64_t*)0x7fff001fed58 = v4507;

    // 0x141ffecd0: mov qword ptr [rbp - 0x20], r10
    *(uint8_t*)0x7fff001fee17 = t286;
    *(uint8_t*)0x7fff001fee16 = t287;
    *(uint8_t*)0x7fff001fee15 = t288;
    *(uint8_t*)0x7fff001fee14 = t289;
    *(uint8_t*)0x7fff001fee13 = t290;
    *(uint8_t*)0x7fff001fee12 = t291;
    *(uint8_t*)0x7fff001fee11 = t292;
    *(uint64_t*)0x7fff001fee10 = v4520;

    // 0x141ffecdb: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = t293;
    *(uint8_t*)0x7fff001fed3e = t294;
    *(uint8_t*)0x7fff001fed3d = t295;
    *(uint8_t*)0x7fff001fed3c = t296;
    *(uint8_t*)0x7fff001fed3b = t297;
    *(uint8_t*)0x7fff001fed3a = t298;
    *(uint8_t*)0x7fff001fed39 = t299;
    *(uint64_t*)0x7fff001fed38 = v4533;

    // 0x141ffece9: mov qword ptr [rbp - 0xe0], r9
    *(uint8_t*)0x7fff001fed57 = t300;
    *(uint8_t*)0x7fff001fed56 = t301;
    *(uint8_t*)0x7fff001fed55 = t302;
    *(uint8_t*)0x7fff001fed54 = t303;
    *(uint8_t*)0x7fff001fed53 = t304;
    *(uint8_t*)0x7fff001fed52 = t305;
    *(uint8_t*)0x7fff001fed51 = t306;
    *(uint64_t*)0x7fff001fed50 = v4546;

    // 0x141ffecf7: mov qword ptr [rbp - 0x160], rax
    *(uint8_t*)0x7fff001fecd7 = 0xef;
    *(uint8_t*)0x7fff001fecd6 = 0x67;
    *(uint8_t*)0x7fff001fecd5 = 0x52;
    *(uint8_t*)0x7fff001fecd4 = 0xb4;
    *(uint8_t*)0x7fff001fecd3 = 0xd8;
    *(uint8_t*)0x7fff001fecd2 = 0x96;
    *(uint8_t*)0x7fff001fecd1 = 0xbe;
    *(uint64_t*)0x7fff001fecd0 = v4559;

    // 0x141ffed0c: mov qword ptr [rax + rcx], rdx
    *(uint8_t*)0x7fff001ff00f = t307;
    *(uint8_t*)0x7fff001ff00e = t308;
    *(uint8_t*)0x7fff001ff00d = t309;
    *(uint8_t*)0x7fff001ff00c = t310;
    *(uint8_t*)0x7fff001ff00b = t311;
    *(uint8_t*)0x7fff001ff00a = t312;
    *(uint8_t*)0x7fff001ff009 = t313;
    *(uint64_t*)0x7fff001ff008 = v4454;

    // 0x141ffed9d: mov qword ptr [rbp - 0x40], rdx
    *(uint64_t*)0x7fff001fedf0 = v4711;

    // 0x141ffedba: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fedaf = t314;
    *(uint8_t*)0x7fff001fedae = t315;
    *(uint8_t*)0x7fff001fedad = t316;
    *(uint8_t*)0x7fff001fedac = t317;
    *(uint8_t*)0x7fff001fedab = t318;
    *(uint8_t*)0x7fff001fedaa = t319;
    *(uint8_t*)0x7fff001feda9 = t320;
    *(uint64_t*)0x7fff001feda8 = v4736;

    // 0x141ffedd7: mov qword ptr [rbp - 0x30], r9
    *(uint8_t*)0x7fff001fee07 = t321;
    *(uint8_t*)0x7fff001fee06 = t322;
    *(uint8_t*)0x7fff001fee05 = t323;
    *(uint8_t*)0x7fff001fee04 = t324;
    *(uint8_t*)0x7fff001fee03 = t325;
    *(uint8_t*)0x7fff001fee02 = t326;
    *(uint8_t*)0x7fff001fee01 = t327;
    *(uint64_t*)0x7fff001fee00 = v4765;

    // 0x141ffee3d: mov qword ptr [rbp - 0x150], rcx
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v4871;

    // 0x141ffee4c: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v4888;

    // 0x141ffee72: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t328;
    *(uint8_t*)0x7fff001fedb6 = t329;
    *(uint8_t*)0x7fff001fedb5 = t330;
    *(uint8_t*)0x7fff001fedb4 = t331;
    *(uint8_t*)0x7fff001fedb3 = t332;
    *(uint8_t*)0x7fff001fedb2 = t333;
    *(uint8_t*)0x7fff001fedb1 = t334;
    *(uint64_t*)0x7fff001fedb0 = v4917;

    // 0x141ffef1e: mov qword ptr [rbp - 0x58], r13
    *(uint64_t*)0x7fff001fedd8 = v5118;

    // 0x141ffef26: mov qword ptr [rbp - 0x60], r15
    *(uint64_t*)0x7fff001fedd0 = v5133;

    // 0x141ffef2d: mov qword ptr [rbp - 0xd0], r9
    *(uint8_t*)0x7fff001fed67 = 0x47;
    *(uint8_t*)0x7fff001fed66 = 0x84;
    *(uint8_t*)0x7fff001fed65 = 0x88;
    *(uint8_t*)0x7fff001fed64 = 0xf2;
    *(uint8_t*)0x7fff001fed63 = 0x5;
    *(uint8_t*)0x7fff001fed62 = 0xd0;
    *(uint8_t*)0x7fff001fed61 = 0x5;
    *(uint64_t*)0x7fff001fed60 = v5148;

    // 0x141ffef56: mov qword ptr [rbp - 0x78], rcx
    *(uint64_t*)0x7fff001fedb8 = v5199;

    // 0x141ffef67: mov qword ptr [rbp - 0x140], rbx
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x60;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x4;
    *(uint64_t*)0x7fff001fecf0 = v4490;

    // 0x141ffefa3: mov qword ptr [rbp - 0x70], rsi
    *(uint64_t*)0x7fff001fedc0 = v5297;

    // 0x141ffefeb: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xe4119b3622312080;

    // 0x141ffeff1: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v5401;

    // 0x141fff002: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v5418;

    // 0x141fff0bb: mov qword ptr [rbp - 0x68], r8
    *(uint64_t*)0x7fff001fedc8 = v5631;

    // 0x141fff0e3: mov qword ptr [rbp - 0x10], r14
    *(uint8_t*)0x7fff001fee27 = t335;
    *(uint8_t*)0x7fff001fee26 = t336;
    *(uint8_t*)0x7fff001fee25 = t337;
    *(uint8_t*)0x7fff001fee24 = t338;
    *(uint8_t*)0x7fff001fee23 = t339;
    *(uint8_t*)0x7fff001fee22 = t340;
    *(uint8_t*)0x7fff001fee21 = t341;
    *(uint64_t*)0x7fff001fee20 = v4505;

    // 0x141fff119: cmp r9, rcx
    *(bytes<0>*)<sym> = t342;

    // 0x141fff130: mov qword ptr [rbp - 0x28], r8
    *(uint64_t*)0x7fff001fee08 = v5766;

    // 0x141fff283: mov qword ptr [rbp - 0xb8], rsi
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v6166;

    // 0x141fff2d2: mov qword ptr [rbp - 0xc0], r8
    *(uint8_t*)0x7fff001fed77 = t343;
    *(uint8_t*)0x7fff001fed76 = t344;
    *(uint8_t*)0x7fff001fed75 = t345;
    *(uint8_t*)0x7fff001fed74 = t346;
    *(uint8_t*)0x7fff001fed73 = t347;
    *(uint8_t*)0x7fff001fed72 = t348;
    *(uint8_t*)0x7fff001fed71 = t349;
    *(uint64_t*)0x7fff001fed70 = v6263;

    // 0x141fff2e5: mov qword ptr [rbp - 0x48], rbx
    *(uint64_t*)0x7fff001fede8 = v6183;

    // 0x141fff3a8: mov qword ptr [rbp - 8], rsi
    *(uint64_t*)0x7fff001fee28 = v6513;

    // 0x141fff3c9: mov qword ptr [rbp - 0xb0], rsi
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v6557;

    // 0x141fff41c: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xc28e94b11b84283a;

    // 0x141fff42e: mov qword ptr [rbp - 0x50], rdi
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v6671;

    // 0x141fff45e: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v6718;

    // 0x141fff4ac: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0xe;
    *(uint8_t*)0x7fff001fedd6 = 0x6b;
    *(uint8_t*)0x7fff001fedd5 = 0x6b;
    *(uint8_t*)0x7fff001fedd4 = 0x46;
    *(uint8_t*)0x7fff001fedd3 = 0x4b;
    *(uint8_t*)0x7fff001fedd2 = 0xa2;
    *(uint8_t*)0x7fff001fedd1 = 0xd9;
    *(uint64_t*)0x7fff001fedd0 = v6818;

    // 0x141fff4d4: mov qword ptr [rbp - 0x118], rsi
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v6791;

    // 0x141fff50c: mov qword ptr [rbp - 0x28], r15
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v6922;

    // 0x141fff526: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = t350;
    *(uint8_t*)0x7fff001fedc6 = t351;
    *(uint8_t*)0x7fff001fedc5 = t352;
    *(uint8_t*)0x7fff001fedc4 = t353;
    *(uint8_t*)0x7fff001fedc3 = t354;
    *(uint8_t*)0x7fff001fedc2 = t355;
    *(uint8_t*)0x7fff001fedc1 = t356;
    *(uint64_t*)0x7fff001fedc0 = v6989;

    // 0x141fff53f: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = t357;
    *(uint8_t*)0x7fff001fedce = t358;
    *(uint8_t*)0x7fff001fedcd = t359;
    *(uint8_t*)0x7fff001fedcc = t360;
    *(uint8_t*)0x7fff001fedcb = t361;
    *(uint8_t*)0x7fff001fedca = t362;
    *(uint8_t*)0x7fff001fedc9 = t363;
    *(uint64_t*)0x7fff001fedc8 = v7017;

    // 0x141fff54b: mov qword ptr [rbp - 0x10], rbx
    *(uint8_t*)0x7fff001fee27 = t364;
    *(uint8_t*)0x7fff001fee26 = t365;
    *(uint8_t*)0x7fff001fee25 = t366;
    *(uint8_t*)0x7fff001fee24 = t367;
    *(uint8_t*)0x7fff001fee23 = t368;
    *(uint8_t*)0x7fff001fee22 = t369;
    *(uint8_t*)0x7fff001fee21 = t370;
    *(uint64_t*)0x7fff001fee20 = v7036;

    // 0x141fff565: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t371;
    *(uint8_t*)0x7fff001fedb6 = t372;
    *(uint8_t*)0x7fff001fedb5 = t373;
    *(uint8_t*)0x7fff001fedb4 = t374;
    *(uint8_t*)0x7fff001fedb3 = t375;
    *(uint8_t*)0x7fff001fedb2 = t376;
    *(uint8_t*)0x7fff001fedb1 = t377;
    *(uint64_t*)0x7fff001fedb0 = v7061;

    // 0x141fff57e: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = t378;
    *(uint8_t*)0x7fff001fedbe = t379;
    *(uint8_t*)0x7fff001fedbd = t380;
    *(uint8_t*)0x7fff001fedbc = t381;
    *(uint8_t*)0x7fff001fedbb = t382;
    *(uint8_t*)0x7fff001fedba = t383;
    *(uint8_t*)0x7fff001fedb9 = t384;
    *(uint64_t*)0x7fff001fedb8 = v7089;

    // 0x141fff58d: mov qword ptr [rbp - 0x20], rbx
    *(uint8_t*)0x7fff001fee17 = t385;
    *(uint8_t*)0x7fff001fee16 = t386;
    *(uint8_t*)0x7fff001fee15 = t387;
    *(uint8_t*)0x7fff001fee14 = t388;
    *(uint8_t*)0x7fff001fee13 = t389;
    *(uint8_t*)0x7fff001fee12 = t390;
    *(uint8_t*)0x7fff001fee11 = t391;
    *(uint64_t*)0x7fff001fee10 = v7108;

    // 0x141fff591: mov qword ptr [rbp - 0x128], rdx
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v6965;

    // 0x141fff5b1: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = t392;
    *(uint8_t*)0x7fff001fedae = t393;
    *(uint8_t*)0x7fff001fedad = t394;
    *(uint8_t*)0x7fff001fedac = t395;
    *(uint8_t*)0x7fff001fedab = t396;
    *(uint8_t*)0x7fff001fedaa = t397;
    *(uint8_t*)0x7fff001feda9 = t398;
    *(uint64_t*)0x7fff001feda8 = v7151;

    // 0x141fff5ca: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = t399;
    *(uint8_t*)0x7fff001fee1e = t400;
    *(uint8_t*)0x7fff001fee1d = t401;
    *(uint8_t*)0x7fff001fee1c = t402;
    *(uint8_t*)0x7fff001fee1b = t403;
    *(uint8_t*)0x7fff001fee1a = t404;
    *(uint8_t*)0x7fff001fee19 = t405;
    *(uint64_t*)0x7fff001fee18 = v7172;

    // 0x141fff606: mov qword ptr [rbp - 8], rdx
    *(uint8_t*)0x7fff001fee2f = t406;
    *(uint8_t*)0x7fff001fee2e = t407;
    *(uint8_t*)0x7fff001fee2d = t408;
    *(uint8_t*)0x7fff001fee2c = t409;
    *(uint8_t*)0x7fff001fee2b = t410;
    *(uint8_t*)0x7fff001fee2a = t411;
    *(uint8_t*)0x7fff001fee29 = t412;
    *(uint64_t*)0x7fff001fee28 = v7232;

    // 0x141fff61e: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0xa9;
    *(uint8_t*)0x7fff001fee06 = 0xf4;
    *(uint8_t*)0x7fff001fee05 = 0xe1;
    *(uint8_t*)0x7fff001fee04 = 0xcc;
    *(uint8_t*)0x7fff001fee03 = 0xad;
    *(uint8_t*)0x7fff001fee02 = 0xdf;
    *(uint8_t*)0x7fff001fee01 = 0x91;
    *(uint64_t*)0x7fff001fee00 = v7255;

    // 0x141fff645: mov qword ptr [rbp - 0x48], rdi
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v7290;

    // 0x141fff65d: mov qword ptr [rbp - 0x138], rdi
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v7323;

    // 0x141fff66e: mov qword ptr [rbp - 0x130], rdx
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v7354;

    // 0x141fff675: mov qword ptr [rbp - 0x120], r10
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v6250;

    // 0x141fff6ef: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v7478;

    // 0x141fff6fb: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v7495;

    // 0x141fff70e: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v7520;

    // 0x141fff71a: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v7537;

    // 0x141fff722: mov qword ptr [rbp - 0x90], r14
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v7552;

    // 0x141fff731: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v7569;

    // 0x141fff739: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v7584;

    // 0x141fff795: mov qword ptr [r12], rdi
    *(uint8_t*)0x7fff001fee47 = 0xa9;
    *(uint8_t*)0x7fff001fee46 = 0xf4;
    *(uint8_t*)0x7fff001fee45 = 0xe1;
    *(uint8_t*)0x7fff001fee44 = 0xcc;
    *(uint8_t*)0x7fff001fee43 = 0xad;
    *(uint8_t*)0x7fff001fee42 = 0xdf;
    *(uint8_t*)0x7fff001fee41 = 0x91;
    *(uint64_t*)0x7fff001fee40 = v7682;

    // 0x141fff79c: mov qword ptr [r12 + 8], rbx
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x60;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x4;
    *(uint64_t*)0x7fff001fee48 = v7695;

    // 0x141fff7a4: mov qword ptr [r12 + 0x48], r9
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x60;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x4;
    *(uint64_t*)0x7fff001fee88 = v7714;

    // 0x141fff7ac: mov qword ptr [r12 + 0x50], r10
    *(uint8_t*)0x7fff001fee97 = t413;
    *(uint8_t*)0x7fff001fee96 = t414;
    *(uint8_t*)0x7fff001fee95 = t415;
    *(uint8_t*)0x7fff001fee94 = t416;
    *(uint8_t*)0x7fff001fee93 = t417;
    *(uint8_t*)0x7fff001fee92 = t418;
    *(uint8_t*)0x7fff001fee91 = t419;
    *(uint64_t*)0x7fff001fee90 = v7733;

    // 0x141fff7b4: mov qword ptr [r12 + 0x88], r8
    *(uint8_t*)0x7fff001feecf = t420;
    *(uint8_t*)0x7fff001feece = t421;
    *(uint8_t*)0x7fff001feecd = t422;
    *(uint8_t*)0x7fff001feecc = t423;
    *(uint8_t*)0x7fff001feecb = t424;
    *(uint8_t*)0x7fff001feeca = t425;
    *(uint8_t*)0x7fff001feec9 = t426;
    *(uint64_t*)0x7fff001feec8 = v7752;

    // 0x141fff7fa: mov qword ptr [r12 + 0xa8], r15
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x7f;
    *(uint8_t*)0x7fff001feeec = 0xff;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x1f;
    *(uint8_t*)0x7fff001feee9 = 0xf0;
    *(uint64_t*)0x7fff001feee8 = v7807;

    // 0x141fff83f: mov qword ptr [r12 + 0xf0], rbx
    *(uint8_t*)0x7fff001fef37 = t427;
    *(uint8_t*)0x7fff001fef36 = t428;
    *(uint8_t*)0x7fff001fef35 = t429;
    *(uint8_t*)0x7fff001fef34 = t430;
    *(uint8_t*)0x7fff001fef33 = t431;
    *(uint8_t*)0x7fff001fef32 = t432;
    *(uint8_t*)0x7fff001fef31 = t433;
    *(uint64_t*)0x7fff001fef30 = v7890;

    // 0x141fff856: mov qword ptr [r12 + 0xf8], rdx
    *(uint8_t*)0x7fff001fef3f = t434;
    *(uint8_t*)0x7fff001fef3e = t435;
    *(uint8_t*)0x7fff001fef3d = t436;
    *(uint8_t*)0x7fff001fef3c = t437;
    *(uint8_t*)0x7fff001fef3b = t438;
    *(uint8_t*)0x7fff001fef3a = t439;
    *(uint8_t*)0x7fff001fef39 = t440;
    *(uint64_t*)0x7fff001fef38 = v7921;

    // 0x141fff890: mov qword ptr [r12 + 0x100], rcx
    *(uint8_t*)0x7fff001fef47 = t441;
    *(uint8_t*)0x7fff001fef46 = t442;
    *(uint8_t*)0x7fff001fef45 = t443;
    *(uint8_t*)0x7fff001fef44 = t444;
    *(uint8_t*)0x7fff001fef43 = t445;
    *(uint8_t*)0x7fff001fef42 = t446;
    *(uint8_t*)0x7fff001fef41 = t447;
    *(uint64_t*)0x7fff001fef40 = v7997;

    // 0x141fff8a7: mov qword ptr [r12 + 0x120], rcx
    *(uint8_t*)0x7fff001fef67 = t448;
    *(uint8_t*)0x7fff001fef66 = t449;
    *(uint8_t*)0x7fff001fef65 = t450;
    *(uint8_t*)0x7fff001fef64 = t451;
    *(uint8_t*)0x7fff001fef63 = t452;
    *(uint8_t*)0x7fff001fef62 = t453;
    *(uint8_t*)0x7fff001fef61 = t454;
    *(uint64_t*)0x7fff001fef60 = v8028;

    // 0x141fff8ba: mov qword ptr [r12 + 0x150], rax
    *(uint8_t*)0x7fff001fef97 = t455;
    *(uint8_t*)0x7fff001fef96 = t456;
    *(uint8_t*)0x7fff001fef95 = t457;
    *(uint8_t*)0x7fff001fef94 = t458;
    *(uint8_t*)0x7fff001fef93 = t459;
    *(uint8_t*)0x7fff001fef92 = t460;
    *(uint8_t*)0x7fff001fef91 = t461;
    *(uint64_t*)0x7fff001fef90 = v8049;

    // 0x141fff8e8: mov qword ptr [r12 + 0x158], rax
    *(uint8_t*)0x7fff001fef9f = t462;
    *(uint8_t*)0x7fff001fef9e = t463;
    *(uint8_t*)0x7fff001fef9d = t464;
    *(uint8_t*)0x7fff001fef9c = t465;
    *(uint8_t*)0x7fff001fef9b = t466;
    *(uint8_t*)0x7fff001fef9a = t467;
    *(uint8_t*)0x7fff001fef99 = t468;
    *(uint64_t*)0x7fff001fef98 = v8093;

    // 0x141fff91c: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = 0x38;
    *(uint8_t*)0x7fff001fefde = 0x6e;
    *(uint8_t*)0x7fff001fefdd = 0xd9;
    *(uint8_t*)0x7fff001fefdc = 0x51;
    *(uint8_t*)0x7fff001fefdb = 0xd5;
    *(uint8_t*)0x7fff001fefda = 0xa;
    *(uint8_t*)0x7fff001fefd9 = 0x32;
    *(uint64_t*)0x7fff001fefd8 = v8144;

    // 0x141fff93f: mov qword ptr [r12 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = t469;
    *(uint8_t*)0x7fff001fefe6 = t470;
    *(uint8_t*)0x7fff001fefe5 = t471;
    *(uint8_t*)0x7fff001fefe4 = t472;
    *(uint8_t*)0x7fff001fefe3 = t473;
    *(uint8_t*)0x7fff001fefe2 = t474;
    *(uint8_t*)0x7fff001fefe1 = t475;
    *(uint64_t*)0x7fff001fefe0 = v8183;

    // 0x141fff969: mov qword ptr [r12 + 0x1a8], rax
    *(uint8_t*)0x7fff001fefef = 0x0;
    *(uint8_t*)0x7fff001fefee = 0x0;
    *(uint8_t*)0x7fff001fefed = 0x0;
    *(uint8_t*)0x7fff001fefec = 0x1;
    *(uint8_t*)0x7fff001fefeb = 0x40;
    *(uint8_t*)0x7fff001fefea = 0x47;
    *(uint8_t*)0x7fff001fefe9 = 0x9c;
    *(uint64_t*)0x7fff001fefe8 = v8228;

    // 0x14044e773: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x44;
    *(uint8_t*)0x7fff001fee39 = 0xe7;
    *(uint64_t*)0x7fff001fee38 = 0x14044e778;

    // 0x14044e780: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x44;
    *(uint8_t*)0x7fff001feff9 = 0xe7;
    *(uint64_t*)0x7fff001feff8 = 0x14044e784;

    // 0x0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t476;
    *(uint8_t*)0x0 = t476;

    // 0x2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t477;
    *(uint8_t*)0x0 = t477;

    // 0x4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t478;
    *(uint8_t*)0x0 = t478;

    // 0x6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t479;
    *(uint8_t*)0x0 = t479;

    // 0x8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t480;
    *(uint8_t*)0x0 = t480;

    // 0xa: add byte ptr [rax], al
    *(uint8_t*)0x0 = t481;
    *(uint8_t*)0x0 = t481;

    // 0xc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t482;
    *(uint8_t*)0x0 = t482;

    // 0xe: add byte ptr [rax], al
    *(uint8_t*)0x0 = t483;
    *(uint8_t*)0x0 = t483;

    // 0x10: add byte ptr [rax], al
    *(uint8_t*)0x0 = t484;
    *(uint8_t*)0x0 = t484;

    // 0x12: add byte ptr [rax], al
    *(uint8_t*)0x0 = t485;
    *(uint8_t*)0x0 = t485;

    // 0x14: add byte ptr [rax], al
    *(uint8_t*)0x0 = t486;
    *(uint8_t*)0x0 = t486;

    // 0x16: add byte ptr [rax], al
    *(uint8_t*)0x0 = t487;
    *(uint8_t*)0x0 = t487;

    // 0x18: add byte ptr [rax], al
    *(uint8_t*)0x0 = t488;
    *(uint8_t*)0x0 = t488;

    // 0x1a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t489;
    *(uint8_t*)0x0 = t489;

    // 0x1c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t490;
    *(uint8_t*)0x0 = t490;

    // 0x1e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t491;
    *(uint8_t*)0x0 = t491;

    // 0x20: add byte ptr [rax], al
    *(uint8_t*)0x0 = t492;
    *(uint8_t*)0x0 = t492;

    // 0x22: add byte ptr [rax], al
    *(uint8_t*)0x0 = t493;
    *(uint8_t*)0x0 = t493;

    // 0x24: add byte ptr [rax], al
    *(uint8_t*)0x0 = t494;
    *(uint8_t*)0x0 = t494;

    // 0x26: add byte ptr [rax], al
    *(uint8_t*)0x0 = t495;
    *(uint8_t*)0x0 = t495;

    // 0x28: add byte ptr [rax], al
    *(uint8_t*)0x0 = t496;
    *(uint8_t*)0x0 = t496;

    // 0x2a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t497;
    *(uint8_t*)0x0 = t497;

    // 0x2c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t498;
    *(uint8_t*)0x0 = t498;

    // 0x2e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t499;
    *(uint8_t*)0x0 = t499;

    // 0x30: add byte ptr [rax], al
    *(uint8_t*)0x0 = t500;
    *(uint8_t*)0x0 = t500;

    // 0x32: add byte ptr [rax], al
    *(uint8_t*)0x0 = t501;
    *(uint8_t*)0x0 = t501;

    // 0x34: add byte ptr [rax], al
    *(uint8_t*)0x0 = t502;
    *(uint8_t*)0x0 = t502;

    // 0x36: add byte ptr [rax], al
    *(uint8_t*)0x0 = t503;
    *(uint8_t*)0x0 = t503;

    // 0x38: add byte ptr [rax], al
    *(uint8_t*)0x0 = t504;
    *(uint8_t*)0x0 = t504;

    // 0x3a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t505;
    *(uint8_t*)0x0 = t505;

    // 0x3c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t506;
    *(uint8_t*)0x0 = t506;

    // 0x3e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t507;
    *(uint8_t*)0x0 = t507;

    // 0x40: add byte ptr [rax], al
    *(uint8_t*)0x0 = t508;
    *(uint8_t*)0x0 = t508;

    // 0x42: add byte ptr [rax], al
    *(uint8_t*)0x0 = t509;
    *(uint8_t*)0x0 = t509;

    // 0x44: add byte ptr [rax], al
    *(uint8_t*)0x0 = t510;
    *(uint8_t*)0x0 = t510;

    // 0x46: add byte ptr [rax], al
    *(uint8_t*)0x0 = t511;
    *(uint8_t*)0x0 = t511;

    // 0x48: add byte ptr [rax], al
    *(uint8_t*)0x0 = t512;
    *(uint8_t*)0x0 = t512;

    // 0x4a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t513;
    *(uint8_t*)0x0 = t513;

    // 0x4c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t514;
    *(uint8_t*)0x0 = t514;

    // 0x4e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t515;
    *(uint8_t*)0x0 = t515;

    // 0x50: add byte ptr [rax], al
    *(uint8_t*)0x0 = t516;
    *(uint8_t*)0x0 = t516;

    // 0x52: add byte ptr [rax], al
    *(uint8_t*)0x0 = t517;
    *(uint8_t*)0x0 = t517;

    // 0x54: add byte ptr [rax], al
    *(uint8_t*)0x0 = t518;
    *(uint8_t*)0x0 = t518;
```
