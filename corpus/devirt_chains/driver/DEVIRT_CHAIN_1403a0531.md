# Devirtualized pseudocode — chain driver_1403a0531

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403a0531` |
| seed | `0x8fcfb0f64047fec5` |
| insns_emulated | `3571` |
| expected_insns | `1145` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xd7ffbe321590c848` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1083 |
| raw mem_writes | 5886 |
| stmts after lifting | 2325 |
| constant-only writes before fold | 1316 |
| constant-only writes after fold  | 1316 |
| byte-stores coalesced | 107 |
| stmts killed by DCE | 721 |
| CSE duplicate RHS avoided | 52 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.40 |

## Final register state (meta.final_regs)

```
   rax = 0xd7ffbe321590b5d0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0xd7ffbe321590c84a
```

## CSE common sub-expressions

```
    t1 = (v5179 ^ v5175)
    t2 = (v5181 * v5175)
    t3 = (v5192 >> 0x3c)
    t4 = (v5201 >> 0x20)
    t5 = (v5203 >> (zext<64>(extract<7:0>(v5194)) & 0x3f))
    t6 = (v5210 ^ v5188)
    t7 = (v5237 * v5175)
    t8 = (v5250 ^ v5248)
    t9 = (v5252 * v5248)
   t10 = (v5263 >> 0x3c)
   t11 = (v5272 >> 0x20)
   t12 = (v5274 >> (zext<64>(extract<7:0>(v5265)) & 0x3f))
   t13 = (v5281 ^ v5259)
   t14 = (v5288 * v5248)
   t15 = (v5295 ^ v5244)
   t16 = (v5306 ^ v5299)
   t17 = (v5317 ^ v5315)
   t18 = (v5319 * v5315)
   t19 = (v5330 >> 0x3c)
   t20 = (v5339 >> 0x20)
   t21 = (v5341 >> (zext<64>(extract<7:0>(v5332)) & 0x3f))
   t22 = (v5348 ^ v5326)
   t23 = (v5355 * v5315)
   t24 = (v5362 ^ v5244)
   t25 = (v5373 ^ v5366)
   t26 = (v5375 | v5308)
   t27 = concat(extract<63:8>(v5308), ((v5429 == 1) ? 0x1 : 0x0))
   t28 = concat(extract<63:8>(v5308), (((v5429 == 1) ? 0x1 : 0x0) & 0x1))
   t29 = (v5442 ^ v5440)
   t30 = (v5444 * v5440)
   t31 = (v5455 >> 0x3c)
   t32 = (v5464 >> 0x20)
   t33 = (v5466 >> (zext<64>(extract<7:0>(v5457)) & 0x3f))
   t34 = (v5473 ^ v5451)
   t35 = (v5480 * v5440)
   t36 = (v5487 ^ v5244)
   t37 = concat(0x0, ((v5506 == 1) ? 0x1 : 0x0))
   t38 = zext<?>(v5513)
   t39 = zext<?>(v5516)
   t40 = (v5539 ^ v5537)
   t41 = (v5541 * v5537)
   t42 = (v5552 >> 0x3c)
   t43 = (v5561 >> 0x20)
   t44 = (v5563 >> (zext<64>(extract<7:0>(v5554)) & 0x3f))
   t45 = (v5570 ^ v5548)
   t46 = (v5577 * v5537)
   t47 = (v5584 ^ v5244)
   t48 = (v5614 - v5606)
   t49 = (v5624 + v5616)
   t50 = (v5626 * v5524)
   t51 = (v5634 + v5606)
   t52 = (v5761 - v5678)
   t53 = (v6149 - v5678)
   t54 = (v6151 - v5784)
   t55 = (v6207 + v6159)
   t56 = (v6451 + v5678)
   t57 = (v6461 - v6453)
   t58 = (v6595 - v5678)
   t59 = (v6597 - v5784)
   t60 = (v6629 + v6621)
   t61 = (v6453 + v2915)
   t62 = (v6655 + v6647)
   t63 = zext<?>(v6690)
   t64 = zext<?>(v6695)
   t65 = zext<?>(v6703)
   t66 = zext<?>(v6712)
   t67 = zext<?>(v6719)
   t68 = (v6728 >> 0x16)
   t69 = (v6737 >> 0x16)
   t70 = zext<?>(v6746)
   t71 = zext<?>(v6756)
   t72 = zext<?>(v6759)
   t73 = zext<?>(v6767)
   t74 = zext<?>(v6775)
   t75 = (v6783 >> 0x17)
   t76 = (v6792 >> 0x17)
   t77 = zext<?>(v6801)
   t78 = zext<?>(v6804)
   t79 = concat(0x0, (((~(v6821) & ~(v6825)) == 1) ? 0x1 : 0x0))
   t80 = concat(0x0, (((~(v6838) & ~(v6842)) == 1) ? 0x1 : 0x0))
   t81 = zext<?>(v6863)
   t82 = zext<?>(v6874)
   t83 = zext<?>(v6882)
   t84 = zext<?>(v6891)
   t85 = zext<?>(v6900)
   t86 = (v6892 << 0x17)
   t87 = (v6776 | v6908)
   t88 = (v6922 >> 0x2d)
   t89 = (v6931 >> 0x2d)
   t90 = zext<?>(v6940)
   t91 = (v6948 >> 0x2e)
   t92 = (v6957 >> 0x2e)
   t93 = concat(0x0, (((~(v6975) & ~(v6979)) == 1) ? 0x1 : 0x0))
   t94 = zext<?>(v6983)
   t95 = concat(0x0, ((v7004 == 1) ? 0x1 : 0x0))
   t96 = zext<?>(v7008)
   t97 = zext<?>(v7016)
   t98 = concat(0x0, (((~(v7033) & ~(v7037)) == 1) ? 0x1 : 0x0))
   t99 = zext<?>(v7041)
  t100 = zext<?>(v7050)
  t101 = concat(0x0, ((v7071 == 1) ? 0x1 : 0x0))
  t102 = zext<?>(v7075)
  t103 = zext<?>(v7083)
  t104 = zext<?>(v7091)
  t105 = zext<?>(v7100)
  t106 = zext<?>(v7109)
  t107 = zext<?>(v7118)
  t108 = (v7127 & v6915)
  t109 = (v7119 << 0x2e)
  t110 = (v7129 | v7136)
  t111 = (v7150 - v7143)
  t112 = (v7174 - v7166)
  t113 = (v7152 - v7188)
  t114 = -(v6693)
  t115 = (v7236 - v7166)
  t116 = -(v7166)
  t117 = (v7166 + v7184)
  t118 = (v7238 - v7184)
  t119 = (v7274 - v7184)
  t120 = (v7300 * v7302)
  t121 = (v7284 - v7304)
  t122 = (v7292 - v7304)
  t123 = (v7304 + v7325)
  t124 = (v7340 - v7325)
  t125 = (v7282 + v7348)
  t126 = (v7372 - v7348)
  t127 = (v7455 - v7448)
  t128 = (v7457 + v7465)
  t129 = (v7509 | v7502)
  t130 = (v7511 * v7467)
  t131 = (v7522 - v7518)
  t132 = (v7524 - v7448)
  t133 = (v7532 + v7540)
  t134 = (v7554 - v7518)
  t135 = (v7518 + v7448)
  t136 = (v7586 + v7578)
  t137 = (v7726 & v7736)
  t138 = (v7715 >> 0x21)
  t139 = zext<?>(v7770)
  t140 = zext<?>(v7786)
  t141 = zext<?>(v7810)
  t142 = (v7811 << 0x21)
  t143 = (v7851 - v7837)
  t144 = (v7877 + v7837)
  t145 = (v7502 * v7904)
  t146 = (v7902 + v7912)
  t147 = (v7926 - v7916)
  t148 = (v7928 - v7916)
  t149 = (v7916 + v7940)
  t150 = (v7944 - v7940)
  t151 = (v7940 + v7912)
  t152 = (v7904 - v7968)
  t153 = (v8107 - v8105)
  t154 = (v8098 - v8135)
  t155 = (v8151 + v8143)
  t156 = (v8109 - v8167)
  t157 = -(v8135)
  t158 = (v8187 - v8163)
  t159 = (v8163 + v8135)
  t160 = (v8213 | v8211)
  t161 = (v8215 * v8183)
  t162 = (v8195 - v8222)
  t163 = (v8183 - v8222)
  t164 = (v8203 + v8222)
  t165 = (v8303 * v8211)
  t166 = (v8297 + v8311)
  t167 = (v8323 - v8315)
  t168 = (v8335 + v8325)
  t169 = (v8345 - v8333)
  t170 = (v8367 + v8359)
  t171 = (v8311 + v8299)
  t172 = (v8393 + v8385)
  t173 = (v8428 + v5588)
  t174 = (v8479 * v8211)
  t175 = (v8469 - v8487)
  t176 = (v8499 + v8491)
  t177 = (v8491 - v8509)
  t178 = (v8521 + v8513)
  t179 = (v8543 + v8535)
  t180 = (v8565 + v8557)
  t181 = (v8587 + v8487)
  t182 = (v8595 + v8509)
  t183 = (v8627 + v6669)
  t184 = (v8643 + v8635)
  t185 = extract<63:56>(v2048)
  t186 = extract<55:48>(v2048)
  t187 = extract<47:40>(v2048)
  t188 = extract<39:32>(v2048)
  t189 = extract<31:24>(v2048)
  t190 = extract<23:16>(v2048)
  t191 = extract<15:8>(v2048)
  t192 = extract<63:56>(v2050)
  t193 = extract<55:48>(v2050)
  t194 = extract<47:40>(v2050)
  t195 = extract<39:32>(v2050)
  t196 = extract<31:24>(v2050)
  t197 = extract<23:16>(v2050)
  t198 = extract<15:8>(v2050)
  t199 = extract<63:56>(v2054)
  t200 = extract<55:48>(v2054)
  t201 = extract<47:40>(v2054)
  t202 = extract<39:32>(v2054)
  t203 = extract<31:24>(v2054)
  t204 = extract<23:16>(v2054)
  t205 = extract<15:8>(v2054)
  t206 = extract<63:56>(v2058)
  t207 = extract<55:48>(v2058)
  t208 = extract<47:40>(v2058)
  t209 = extract<39:32>(v2058)
  t210 = extract<31:24>(v2058)
  t211 = extract<23:16>(v2058)
  t212 = extract<15:8>(v2058)
  t213 = extract<63:56>(v2056)
  t214 = extract<55:48>(v2056)
  t215 = extract<47:40>(v2056)
  t216 = extract<39:32>(v2056)
  t217 = extract<31:24>(v2056)
  t218 = extract<23:16>(v2056)
  t219 = extract<15:8>(v2056)
  t220 = extract<63:56>(v2051)
  t221 = extract<55:48>(v2051)
  t222 = extract<47:40>(v2051)
  t223 = extract<39:32>(v2051)
  t224 = extract<31:24>(v2051)
  t225 = extract<23:16>(v2051)
  t226 = extract<15:8>(v2051)
  t227 = extract<63:56>(v2053)
  t228 = extract<55:48>(v2053)
  t229 = extract<47:40>(v2053)
  t230 = extract<39:32>(v2053)
  t231 = extract<31:24>(v2053)
  t232 = extract<23:16>(v2053)
  t233 = extract<15:8>(v2053)
  t234 = extract<63:56>(v2055)
  t235 = extract<55:48>(v2055)
  t236 = extract<47:40>(v2055)
  t237 = extract<39:32>(v2055)
  t238 = extract<31:24>(v2055)
  t239 = extract<23:16>(v2055)
  t240 = extract<15:8>(v2055)
  t241 = extract<63:56>(v2057)
  t242 = extract<55:48>(v2057)
  t243 = extract<47:40>(v2057)
  t244 = extract<39:32>(v2057)
  t245 = extract<31:24>(v2057)
  t246 = extract<23:16>(v2057)
  t247 = extract<15:8>(v2057)
  t248 = extract<63:56>(v2403)
  t249 = extract<55:48>(v2403)
  t250 = extract<47:40>(v2403)
  t251 = extract<39:32>(v2403)
  t252 = extract<31:24>(v2403)
  t253 = extract<23:16>(v2403)
  t254 = extract<15:8>(v2403)
  t255 = extract<63:56>(v2059)
  t256 = extract<55:48>(v2059)
  t257 = extract<47:40>(v2059)
  t258 = extract<39:32>(v2059)
  t259 = extract<31:24>(v2059)
  t260 = extract<23:16>(v2059)
  t261 = extract<15:8>(v2059)
  t262 = extract<63:56>(v2049)
  t263 = extract<55:48>(v2049)
  t264 = extract<47:40>(v2049)
  t265 = extract<39:32>(v2049)
  t266 = extract<31:24>(v2049)
  t267 = extract<23:16>(v2049)
  t268 = extract<15:8>(v2049)
  t269 = extract<63:56>(v2932)
  t270 = extract<55:48>(v2932)
  t271 = extract<47:40>(v2932)
  t272 = extract<39:32>(v2932)
  t273 = extract<31:24>(v2932)
  t274 = extract<23:16>(v2932)
  t275 = extract<15:8>(v2932)
  t276 = extract<63:56>(v2945)
  t277 = extract<55:48>(v2945)
  t278 = extract<47:40>(v2945)
  t279 = extract<39:32>(v2945)
  t280 = extract<31:24>(v2945)
  t281 = extract<23:16>(v2945)
  t282 = extract<15:8>(v2945)
  t283 = extract<63:56>(v2958)
  t284 = extract<55:48>(v2958)
  t285 = extract<47:40>(v2958)
  t286 = extract<39:32>(v2958)
  t287 = extract<31:24>(v2958)
  t288 = extract<23:16>(v2958)
  t289 = extract<15:8>(v2958)
  t290 = extract<63:56>(v2971)
  t291 = extract<55:48>(v2971)
  t292 = extract<47:40>(v2971)
  t293 = extract<39:32>(v2971)
  t294 = extract<31:24>(v2971)
  t295 = extract<23:16>(v2971)
  t296 = extract<15:8>(v2971)
  t297 = extract<63:56>(v2997)
  t298 = extract<55:48>(v2997)
  t299 = extract<47:40>(v2997)
  t300 = extract<39:32>(v2997)
  t301 = extract<31:24>(v2997)
  t302 = extract<23:16>(v2997)
  t303 = extract<15:8>(v2997)
  t304 = extract<63:56>(v3023)
  t305 = extract<55:48>(v3023)
  t306 = extract<47:40>(v3023)
  t307 = extract<39:32>(v3023)
  t308 = extract<31:24>(v3023)
  t309 = extract<23:16>(v3023)
  t310 = extract<15:8>(v3023)
  t311 = extract<63:56>(v3036)
  t312 = extract<55:48>(v3036)
  t313 = extract<47:40>(v3036)
  t314 = extract<39:32>(v3036)
  t315 = extract<31:24>(v3036)
  t316 = extract<23:16>(v3036)
  t317 = extract<15:8>(v3036)
  t318 = extract<63:56>(v3049)
  t319 = extract<55:48>(v3049)
  t320 = extract<47:40>(v3049)
  t321 = extract<39:32>(v3049)
  t322 = extract<31:24>(v3049)
  t323 = extract<23:16>(v3049)
  t324 = extract<15:8>(v3049)
  t325 = extract<63:56>(v3062)
  t326 = extract<55:48>(v3062)
  t327 = extract<47:40>(v3062)
  t328 = extract<39:32>(v3062)
  t329 = extract<31:24>(v3062)
  t330 = extract<23:16>(v3062)
  t331 = extract<15:8>(v3062)
  t332 = (v5491 - v5498)
  t333 = (((v5429 == 1) ? 0x1 : 0x0) & 0x1)
  t334 = zext<?>(v5512)
  t335 = (extract<31:0>(v5510) & v5513)
  t336 = extract<63:56>(v5517)
  t337 = extract<55:48>(v5517)
  t338 = extract<47:40>(v5517)
  t339 = extract<39:32>(v5517)
  t340 = extract<31:24>(v5516)
  t341 = extract<23:16>(v5516)
  t342 = extract<15:8>(v5516)
  t343 = extract<63:56>(v5588)
  t344 = extract<55:48>(v5588)
  t345 = extract<47:40>(v5588)
  t346 = extract<39:32>(v5588)
  t347 = extract<31:24>(v5588)
  t348 = extract<23:16>(v5588)
  t349 = extract<15:8>(v5588)
  t350 = extract<63:56>(v6669)
  t351 = extract<55:48>(v6669)
  t352 = extract<47:40>(v6669)
  t353 = extract<39:32>(v6669)
  t354 = extract<31:24>(v6669)
  t355 = extract<23:16>(v6669)
  t356 = extract<15:8>(v6669)
  t357 = extract<31:0>(v6688)
  t358 = (v6690 & extract<31:0>(v6693))
  t359 = (v6695 + v6695)
  t360 = extract<31:0>((v6688 + v6693))
  t361 = (v6712 - v6703)
  t362 = (extract<31:0>(v6730) & extract<31:0>(v6739))
  t363 = extract<31:0>(v6693)
  t364 = (v6756 & 0x7fffff)
  t365 = (v6712 & 0x7fffff)
  t366 = (v6719 & 0x7fffff)
  t367 = extract<31:0>((v6794 + v6785))
  t368 = (extract<31:0>(v6785) & 0x7fffff)
  t369 = (v6759 - v6767)
  t370 = (v6775 - v6767)
  t371 = (v6801 + extract<31:0>(v6827))
  t372 = (v6863 & 0x7fffff)
  t373 = (v6863 - v6746)
  t374 = (v6882 - extract<31:0>(v6844))
  t375 = (0x7fffff & v6891)
  t376 = (extract<31:0>(v6933) & extract<31:0>(v6924))
  t377 = (v6804 - v6874)
  t378 = (extract<31:0>(v6794) + extract<31:0>(v6827))
  t379 = (v6983 & 0x7fffff)
  t380 = (extract<31:0>(v7006) & extract<31:0>(v6827))
  t381 = (v7008 | extract<31:0>(v6981))
  t382 = (v6900 - v6874)
  t383 = (v6746 + extract<31:0>(v6844))
  t384 = -(v7041)
  t385 = (v7050 & 0x7fffff)
  t386 = (extract<31:0>(v7073) & extract<31:0>(v6844))
  t387 = (v7075 | extract<31:0>(v7039))
  t388 = (v7083 + v6940)
  t389 = (extract<31:0>(v6959) + extract<31:0>(v6950))
  t390 = (v7100 + v7016)
  t391 = (v7109 - v7091)
  t392 = extract<63:56>(v7420)
  t393 = extract<55:48>(v7420)
  t394 = extract<47:40>(v7420)
  t395 = extract<39:32>(v7420)
  t396 = extract<31:24>(v7420)
  t397 = extract<23:16>(v7420)
  t398 = extract<15:8>(v7420)
  t399 = extract<63:56>(v7410)
  t400 = extract<55:48>(v7410)
  t401 = extract<47:40>(v7410)
  t402 = extract<39:32>(v7410)
  t403 = extract<31:24>(v7410)
  t404 = extract<23:16>(v7410)
  t405 = extract<15:8>(v7410)
  t406 = extract<63:56>(v7600)
  t407 = extract<55:48>(v7600)
  t408 = extract<47:40>(v7600)
  t409 = extract<39:32>(v7600)
  t410 = extract<31:24>(v7600)
  t411 = extract<23:16>(v7600)
  t412 = extract<15:8>(v7600)
  t413 = extract<31:0>(v7754)
  t414 = (extract<31:0>(v7754) + zext<?>(v7780))
  t415 = (v7786 - (v7770 + zext<?>(v7804)))
  t416 = extract<63:56>(v7703)
  t417 = extract<55:48>(v7703)
  t418 = extract<47:40>(v7703)
  t419 = extract<39:32>(v7703)
  t420 = extract<31:24>(v7703)
  t421 = extract<23:16>(v7703)
  t422 = extract<15:8>(v7703)
  t423 = extract<63:56>(v7881)
  t424 = extract<55:48>(v7881)
  t425 = extract<47:40>(v7881)
  t426 = extract<39:32>(v7881)
  t427 = extract<31:24>(v7881)
  t428 = extract<23:16>(v7881)
  t429 = extract<15:8>(v7881)
  t430 = extract<63:56>(v8012)
  t431 = extract<55:48>(v8012)
  t432 = extract<47:40>(v8012)
  t433 = extract<39:32>(v8012)
  t434 = extract<31:24>(v8012)
  t435 = extract<23:16>(v8012)
  t436 = extract<15:8>(v8012)
  t437 = extract<63:56>(v8081)
  t438 = extract<55:48>(v8081)
  t439 = extract<47:40>(v8081)
  t440 = extract<39:32>(v8081)
  t441 = extract<31:24>(v8081)
  t442 = extract<23:16>(v8081)
  t443 = extract<15:8>(v8081)
  t444 = extract<63:56>(v8276)
  t445 = extract<55:48>(v8276)
  t446 = extract<47:40>(v8276)
  t447 = extract<39:32>(v8276)
  t448 = extract<31:24>(v8276)
  t449 = extract<23:16>(v8276)
  t450 = extract<15:8>(v8276)
  t451 = extract<63:56>(v8407)
  t452 = extract<55:48>(v8407)
  t453 = extract<47:40>(v8407)
  t454 = extract<39:32>(v8407)
  t455 = extract<31:24>(v8407)
  t456 = extract<23:16>(v8407)
  t457 = extract<15:8>(v8407)
  t458 = extract<63:56>(v8436)
  t459 = extract<55:48>(v8436)
  t460 = extract<47:40>(v8436)
  t461 = extract<39:32>(v8436)
  t462 = extract<31:24>(v8436)
  t463 = extract<23:16>(v8436)
  t464 = extract<15:8>(v8436)
  t465 = extract<7:0>(v8713)
  t466 = (0x2 * extract<7:0>(v8713))
  t467 = (0x3 * extract<7:0>(v8713))
  t468 = (0x4 * extract<7:0>(v8713))
  t469 = (0x5 * extract<7:0>(v8713))
  t470 = (0x6 * extract<7:0>(v8713))
  t471 = (0x7 * extract<7:0>(v8713))
  t472 = (0x8 * extract<7:0>(v8713))
  t473 = (0x9 * extract<7:0>(v8713))
  t474 = (0xa * extract<7:0>(v8713))
  t475 = (0xb * extract<7:0>(v8713))
  t476 = (0xc * extract<7:0>(v8713))
  t477 = (0xd * extract<7:0>(v8713))
  t478 = (0xe * extract<7:0>(v8713))
  t479 = (0xf * extract<7:0>(v8713))
  t480 = (0x10 * extract<7:0>(v8713))
  t481 = (0x11 * extract<7:0>(v8713))
  t482 = (0x12 * extract<7:0>(v8713))
  t483 = (0x13 * extract<7:0>(v8713))
  t484 = (0x14 * extract<7:0>(v8713))
  t485 = (0x15 * extract<7:0>(v8713))
  t486 = (0x16 * extract<7:0>(v8713))
  t487 = (0x17 * extract<7:0>(v8713))
  t488 = (0x18 * extract<7:0>(v8713))
  t489 = (0x19 * extract<7:0>(v8713))
  t490 = (0x1a * extract<7:0>(v8713))
  t491 = (0x1b * extract<7:0>(v8713))
  t492 = (0x1c * extract<7:0>(v8713))
  t493 = (0x1d * extract<7:0>(v8713))
  t494 = (0x1e * extract<7:0>(v8713))
  t495 = (0x1f * extract<7:0>(v8713))
  t496 = (0x20 * extract<7:0>(v8713))
  t497 = (0x21 * extract<7:0>(v8713))
  t498 = (0x22 * extract<7:0>(v8713))
  t499 = (0x23 * extract<7:0>(v8713))
  t500 = (0x24 * extract<7:0>(v8713))
  t501 = (0x25 * extract<7:0>(v8713))
  t502 = (0x26 * extract<7:0>(v8713))
  t503 = (0x27 * extract<7:0>(v8713))
  t504 = (0x28 * extract<7:0>(v8713))
  t505 = (0x29 * extract<7:0>(v8713))
  t506 = (0x2a * extract<7:0>(v8713))
  t507 = (0x2b * extract<7:0>(v8713))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x140fef46e: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14065fbd5: mov rbp, rsp
    rbp = v2770;

    // 0x14065fbeb: mov r14, qword ptr [r12 + 0x198]
    r14 = v2731;

    // 0x14065fc33: mov rbx, qword ptr [r12 + 0xc0]
    rbx = v2390;

    // 0x14065fc59: mov rax, rsi
    rax = v2876;

    // 0x14065fc6c: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x14065fc7b: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x14065fc87: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x14065fc93: mov rax, qword ptr [r12 + 0x50]
    rax = v2054;

    // 0x14065fc9f: mov rax, qword ptr [r12 + 0x88]
    rax = v2058;

    // 0x14065fcab: mov rax, qword ptr [r12 + 0xa8]
    rax = v2315;

    // 0x14065fcb7: mov rdx, qword ptr [r12 + 0xe8]
    rdx = v2051;

    // 0x14065fcc6: mov rax, qword ptr [r12 + 0xf0]
    rax = v2406;

    // 0x14065fcd2: mov rdx, qword ptr [r12 + 0x120]
    rdx = v2057;

    // 0x14065fce1: mov rdx, qword ptr [r12 + 0x150]
    rdx = v2403;

    // 0x14065fcf0: mov rax, qword ptr [r12 + 0x158]
    rax = v2059;

    // 0x14065fcfc: mov rdx, qword ptr [r12 + 0x170]
    rdx = v2049;

    // 0x14065fd19: mov r9, rcx
    r9 = v3075;

    // 0x14065fd1c: mov r13, rcx
    r13 = v3075;

    // 0x14065fd1f: xor r9, rdx
    r9 = v3077;

    // 0x14065fd26: mov rcx, r9
    rcx = v3090;

    // 0x14065fd2d: mov r10, r9
    r10 = v3090;

    // 0x14065fd44: mov r11, r13
    r11 = v3081;

    // 0x14065fd47: xor r11, rax
    r11 = v3126;

    // 0x14065fd4e: mov rcx, r11
    rcx = v3137;

    // 0x14065fd55: mov r9, r11
    r9 = v3137;

    // 0x14065fd6d: mov rax, r10
    rax = v3166;

    // 0x14065fd7a: mov r10, r13
    r10 = v3081;

    // 0x14065fd81: xor r10, rdx
    r10 = v3190;

    // 0x14065fd88: mov rcx, r10
    rcx = v3212;

    // 0x14065fd8f: mov r11, r10
    r11 = v3212;

    // 0x14065fdc1: mov rdx, rbx
    rdx = v2863;

    // 0x14065fdd0: or r9, rcx
    r9 = v3243;

    // 0x14065fde0: mov r10, r13
    r10 = v3081;

    // 0x14065fde3: xor r10, r9
    r10 = v3316;

    // 0x14065fdea: mov rcx, r10
    rcx = v3327;

    // 0x14065fdf1: mov r11, r10
    r11 = v3327;

    // 0x14065fe29: imul r8, rax
    r8 = v2907;

    // 0x14065fe30: mov r9, rcx
    r9 = v3422;

    // 0x14065fe60: imul rdi, rax
    rdi = v3451;

    // 0x14065fe64: mov r8, rax
    r8 = v3393;

    // 0x14065feb2: mov rsi, rax
    rsi = v3583;

    // 0x14065fed6: imul rax, rsi
    rax = v3617;

    // 0x14065ff0b: mov r9, rsi
    r9 = v3687;

    // 0x14065ff3f: mov r10, qword ptr [rbp - 0x10]
    r10 = v2984;

    // 0x14065ff61: imul rcx, r9
    rcx = v3729;

    // 0x14065ff78: imul rdi, r8
    rdi = v3776;

    // 0x14065ff89: add rax, rsi
    rax = v3834;

    // 0x14065ff98: mov rcx, qword ptr [rbp - 0x50]
    rcx = v3010;

    // 0x14065ff9c: mov r11, rcx
    r11 = v3867;

    // 0x14065ffa2: mov rbx, rcx
    rbx = v3867;

    // 0x14065ffa5: mov rsi, rcx
    rsi = v3867;

    // 0x14065ffb6: mov rcx, r14
    rcx = v3896;

    // 0x14065ffc4: mov r10, r9
    r10 = v3909;

    // 0x14065ffd2: add r10, rdi
    r10 = v3922;

    // 0x14065ffd5: mov rdx, r10
    rdx = v3926;

    // 0x14065ffd8: add r10, rcx
    r10 = v3902;

    // 0x14065ffe4: add rcx, rcx
    rcx = v3946;

    // 0x14065ffed: add r13, r10
    r13 = v3961;

    // 0x14065fff0: mov r8, r13
    r8 = v3963;

    // 0x14065fff3: sub r8, rcx
    r8 = v3971;

    // 0x140660007: mov r12, r13
    r12 = v3963;

    // 0x140660040: mov rcx, r10
    rcx = v4039;

    // 0x14066004f: mov r12, rsi
    r12 = v3880;

    // 0x1406600ce: mov r12, rcx
    r12 = v4290;

    // 0x1406600dd: mov rcx, qword ptr [rbp - 0x50]
    rcx = v3010;

    // 0x1406600e1: mov r9, rcx
    r9 = v4312;

    // 0x1406600e7: mov r11, rcx
    r11 = v4312;

    // 0x1406600ea: mov r15, rcx
    r15 = v4312;

    // 0x1406600fb: mov rsi, rbx
    rsi = v4341;

    // 0x140660109: mov rdx, rax
    rdx = v4354;

    // 0x140660117: add rdx, r14
    rdx = v4367;

    // 0x14066011a: mov rcx, rdx
    rcx = v4371;

    // 0x14066011d: add rdx, rsi
    rdx = v4347;

    // 0x14066012d: add rsi, rsi
    rsi = v4391;

    // 0x14066013a: add r8, rdx
    r8 = v4406;

    // 0x14066013d: mov r10, r8
    r10 = v4408;

    // 0x140660140: sub r8, rsi
    r8 = v4408;

    // 0x140660159: mov rsi, r15
    rsi = v4325;

    // 0x14066016e: mov rax, qword ptr [rbp - 0x98]
    rax = v2863;

    // 0x140660175: mov r15, qword ptr [rbp - 0x10]
    r15 = v4012;

    // 0x14066018e: imul r9, qword ptr [rbp - 0x18]
    r9 = v4509;

    // 0x1406601b3: mov rdi, r12
    rdi = v4524;

    // 0x14066020a: mov r14, qword ptr [rbp - 0x48]
    r14 = v2805;

    // 0x14066021a: mov r12, qword ptr [rbp - 0x58]
    r12 = v3687;

    // 0x14066021e: imul rax, r12
    rax = v4725;

    // 0x14066024d: add rax, rdx
    rax = v4783;

    // 0x140660261: mov r13, qword ptr [rbp - 0x50]
    r13 = v3010;

    // 0x140660265: mov rdx, r13
    rdx = v4816;

    // 0x140660268: xor rdx, rax
    rdx = v4814;

    // 0x14066026f: mov rcx, rdx
    rcx = v4827;

    // 0x140660276: mov r9, rdx
    r9 = v4827;

    // 0x14066028a: mov rdi, r13
    rdi = v4816;

    // 0x14066028d: xor rdi, rsi
    rdi = v4856;

    // 0x140660294: mov rcx, rdi
    rcx = v4867;

    // 0x14066029b: mov r8, rdi
    r8 = v4867;

    // 0x1406602bd: mov rsi, r13
    rsi = v4816;

    // 0x1406602c0: xor rsi, rdx
    rsi = v4918;

    // 0x1406602c7: mov rcx, rsi
    rcx = v4929;

    // 0x1406602ce: mov rax, rsi
    rax = v4929;

    // 0x1406602ec: mov rsi, r13
    rsi = v4816;

    // 0x1406602ef: xor rsi, rdx
    rsi = v4976;

    // 0x1406602f6: mov rcx, rsi
    rcx = v4987;

    // 0x1406602fd: mov rdi, rsi
    rdi = v4987;

    // 0x140660354: mov rdi, r13
    rdi = v4816;

    // 0x140660357: xor rdi, rsi
    rdi = v5096;

    // 0x14066035e: mov rcx, rdi
    rcx = v5107;

    // 0x140660365: mov r9, rdi
    r9 = v5107;

    // 0x14066036c: shr r9, cl
    r9 = v5122;

    // 0x14066038c: mov r9, rsi
    r9 = v5171;

    // 0x140660399: mov r15, qword ptr [rbp - 0x28]
    r15 = v3049;

    // 0x14066039d: mov rdi, r15
    rdi = v5177;

    // 0x1406603a0: xor rdi, rsi
    rdi = t1;

    // 0x1406603a3: imul rdi, rsi
    rdi = t2;

    // 0x1406603a7: mov rcx, rdi
    rcx = v5188;

    // 0x1406603aa: shr rcx, 0x3c
    rcx = t3;

    // 0x1406603ae: mov r8, rdi
    r8 = v5188;

    // 0x1406603b1: shr r8, 0x20
    r8 = t4;

    // 0x1406603b5: shr r8, cl
    r8 = t5;

    // 0x1406603bb: mov r10, r9
    r10 = v5217;

    // 0x1406603c2: xor r8, rdi
    r8 = t6;

    // 0x1406603c5: imul r8, rsi
    r8 = t7;

    // 0x1406603d3: mov rsi, r15
    rsi = v5177;

    // 0x1406603d6: xor rsi, rdx
    rsi = t8;

    // 0x1406603d9: imul rsi, rdx
    rsi = t9;

    // 0x1406603dd: mov rcx, rsi
    rcx = v5259;

    // 0x1406603e0: shr rcx, 0x3c
    rcx = t10;

    // 0x1406603e4: mov rdi, rsi
    rdi = v5259;

    // 0x1406603e7: shr rdi, 0x20
    rdi = t11;

    // 0x1406603eb: shr rdi, cl
    rdi = t12;

    // 0x1406603ee: xor rdi, rsi
    rdi = t13;

    // 0x1406603f1: imul rdi, rdx
    rdi = t14;

    // 0x1406603f5: xor rdi, r8
    rdi = t15;

    // 0x140660402: xor rdx, rdi
    rdx = t16;

    // 0x14066040f: mov rdi, r15
    rdi = v5177;

    // 0x140660412: xor rdi, rsi
    rdi = t17;

    // 0x140660415: imul rdi, rsi
    rdi = t18;

    // 0x140660419: mov rcx, rdi
    rcx = v5326;

    // 0x14066041c: shr rcx, 0x3c
    rcx = t19;

    // 0x140660420: mov r9, rdi
    r9 = v5326;

    // 0x140660423: shr r9, 0x20
    r9 = t20;

    // 0x140660427: shr r9, cl
    r9 = t21;

    // 0x14066042a: xor r9, rdi
    r9 = t22;

    // 0x14066042d: imul r9, rsi
    r9 = t23;

    // 0x140660431: xor r9, r8
    r9 = t24;

    // 0x14066043e: xor rcx, r9
    rcx = t25;

    // 0x140660445: mov rdi, qword ptr [rbp - 0x18]
    rdi = v3583;

    // 0x140660458: sub r9, rax
    r9 = v5397;

    // 0x140660462: imul r9, rsi
    r9 = v5399;

    // 0x140660466: or rcx, rdx
    rcx = t26;

    // 0x140660469: sete dl
    rdx = t27;

    // 0x14066046c: and dl, dil
    rdx = t28;

    // 0x140660479: mov rdi, r15
    rdi = v5177;

    // 0x14066047c: xor rdi, rsi
    rdi = t29;

    // 0x14066047f: imul rdi, rsi
    rdi = t30;

    // 0x140660483: mov rcx, rdi
    rcx = v5451;

    // 0x140660486: shr rcx, 0x3c
    rcx = t31;

    // 0x14066048a: mov r10, rdi
    r10 = v5451;

    // 0x14066048d: shr r10, 0x20
    r10 = t32;

    // 0x140660491: shr r10, cl
    r10 = t33;

    // 0x140660494: xor r10, rdi
    r10 = t34;

    // 0x140660497: imul r10, rsi
    r10 = t35;

    // 0x14066049b: xor r10, r8
    r10 = t36;

    // 0x1406604b0: sete sil
    rsi = t37;

    // 0x1406604b4: movzx ecx, dl
    rcx = t38;

    // 0x1406604b7: and esi, ecx
    rsi = t39;

    // 0x1406604b9: mov r10, rsi
    r10 = v5517;

    // 0x1406604ca: mov rdi, r15
    rdi = v5177;

    // 0x1406604cd: xor rdi, rdx
    rdi = t40;

    // 0x1406604d0: imul rdi, rdx
    rdi = t41;

    // 0x1406604d4: mov rcx, rdi
    rcx = v5548;

    // 0x1406604d7: shr rcx, 0x3c
    rcx = t42;

    // 0x1406604db: mov rsi, rdi
    rsi = v5548;

    // 0x1406604de: shr rsi, 0x20
    rsi = t43;

    // 0x1406604e2: shr rsi, cl
    rsi = t44;

    // 0x1406604e5: xor rsi, rdi
    rsi = t45;

    // 0x1406604e8: imul rsi, rdx
    rsi = t46;

    // 0x1406604ec: xor rsi, r8
    rsi = t47;

    // 0x1406604f6: add r9, rax
    r9 = v5420;

    // 0x1406604f9: mov rax, rsi
    rax = v5588;

    // 0x1406604fc: sub rax, r9
    rax = t48;

    // 0x140660509: add rdx, rax
    rdx = t49;

    // 0x14066050c: imul rdx, r10
    rdx = t50;

    // 0x14066051a: mov rsi, r13
    rsi = v4816;

    // 0x14066051d: xor rsi, rax
    rsi = v5638;

    // 0x140660524: mov rcx, rsi
    rcx = v5649;

    // 0x14066052b: mov r8, rsi
    r8 = v5649;

    // 0x140660532: shr r8, cl
    r8 = v5664;

    // 0x140660535: add rdx, r9
    rdx = t51;

    // 0x140660549: mov rsi, r13
    rsi = v4816;

    // 0x14066054c: xor rsi, rax
    rsi = v5697;

    // 0x140660553: mov rcx, rsi
    rcx = v5708;

    // 0x14066055a: mov rdi, rsi
    rdi = v5708;

    // 0x14066056b: mov rbx, r12
    rbx = v4733;

    // 0x140660573: mov r15, r14
    r15 = v4700;

    // 0x140660580: sub rsi, rdx
    rsi = t52;

    // 0x14066058a: imul rsi, rax
    rsi = v5763;

    // 0x1406605b4: mov r9, r13
    r9 = v4816;

    // 0x1406605b7: xor r9, rdi
    r9 = v5824;

    // 0x1406605be: mov rcx, r9
    rcx = v5835;

    // 0x1406605c5: mov r10, r9
    r10 = v5835;

    // 0x140660605: mov r9, r13
    r9 = v4816;

    // 0x140660608: xor r9, rdi
    r9 = v5927;

    // 0x14066060f: mov rcx, r9
    rcx = v5938;

    // 0x140660616: mov r10, r9
    r10 = v5938;

    // 0x140660643: mov r9, qword ptr [rbp - 0x38]
    r9 = v3502;

    // 0x14066064f: mov r9, qword ptr [rbp - 0x30]
    r9 = v3517;

    // 0x14066066d: mov r11, rdi
    r11 = v6054;

    // 0x14066067a: mov r9, r13
    r9 = v4816;

    // 0x14066067d: xor r9, rdi
    r9 = v6058;

    // 0x140660684: mov rcx, r9
    rcx = v6069;

    // 0x14066068b: mov r10, r9
    r10 = v6069;

    // 0x14066069b: mov r14, r11
    r14 = v6100;

    // 0x1406606b0: mov rdi, r10
    rdi = v6131;

    // 0x1406606b3: sub rdi, rdx
    rdi = t53;

    // 0x1406606b6: sub rdi, rsi
    rdi = t54;

    // 0x1406606c3: mov r10, rbx
    r10 = v6028;

    // 0x1406606c6: xor r10, r9
    r10 = v6167;

    // 0x1406606cd: mov rcx, r10
    rcx = v6178;

    // 0x1406606d4: mov r8, r10
    r8 = v6178;

    // 0x1406606e8: add rax, rdi
    rax = t55;

    // 0x1406606fc: mov r9, rbx
    r9 = v6028;

    // 0x1406606ff: xor r9, rdi
    r9 = v6228;

    // 0x140660706: mov rcx, r9
    rcx = v6239;

    // 0x14066070d: mov r10, r9
    r10 = v6239;

    // 0x140660738: mov r11, rbx
    r11 = v6028;

    // 0x14066073b: xor r11, r10
    r11 = v6295;

    // 0x140660742: mov rcx, r11
    rcx = v6306;

    // 0x140660749: mov r9, r11
    r9 = v6306;

    // 0x140660767: mov r11, rbx
    r11 = v6028;

    // 0x14066076a: xor r11, r10
    r11 = v6353;

    // 0x140660771: mov rcx, r11
    rcx = v6364;

    // 0x140660778: mov rbx, r11
    rbx = v6364;

    // 0x1406607ad: mov r11, qword ptr [rbp - 0x20]
    r11 = v2861;

    // 0x1406607b7: lea r10, [rsi + rax]
    r10 = v5784;

    // 0x1406607bb: add r10, rdx
    r10 = t56;

    // 0x1406607c8: sub rdi, r10
    rdi = t57;

    // 0x1406607e5: mov r14, rcx
    r14 = v6499;

    // 0x1406607f2: mov r9, qword ptr [rbp - 0x40]
    r9 = v3081;

    // 0x1406607f6: xor r9, r8
    r9 = v6508;

    // 0x1406607fd: mov rcx, r9
    rcx = v6519;

    // 0x140660804: mov rbx, r9
    rbx = v6519;

    // 0x140660824: mov rcx, rbx
    rcx = v6577;

    // 0x140660827: sub rcx, rdx
    rcx = t58;

    // 0x14066082a: sub rcx, rsi
    rcx = t59;

    // 0x14066082d: sub rcx, rax
    rcx = v6605;

    // 0x140660830: sub rcx, rdi
    rcx = v6613;

    // 0x14066083d: add rax, rcx
    rax = t60;

    // 0x140660840: add r10, qword ptr [rbp - 0xa0]
    r10 = t61;

    // 0x140660847: add r10, rdi
    r10 = v6639;

    // 0x140660854: add rcx, r10
    rcx = t62;

    // 0x14066085b: add rcx, rax
    rcx = v6657;

    // 0x140660862: mov rcx, qword ptr [rbp - 0x80]
    rcx = v2971;

    // 0x140660866: mov eax, ecx
    rax = t63;

    // 0x140660868: mov r13, qword ptr [rbp - 0x100]
    r13 = v2958;

    // 0x14066086f: and eax, r13d
    rax = t64;

    // 0x140660872: add eax, eax
    rax = t65;

    // 0x140660874: lea r9d, [rcx + r13]
    r9 = t66;

    // 0x140660878: mov r15, rcx
    r15 = v6688;

    // 0x14066087b: mov esi, r9d
    rsi = t66;

    // 0x14066087e: sub r9d, eax
    r9 = t67;

    // 0x140660881: mov rdx, rcx
    rdx = v6688;

    // 0x140660884: shr rdx, 0x16
    rdx = t68;

    // 0x140660888: mov rcx, r13
    rcx = v6693;

    // 0x14066088b: shr rcx, 0x16
    rcx = t69;

    // 0x14066088f: and edx, ecx
    rdx = t70;

    // 0x140660896: mov edi, r13d
    rdi = t71;

    // 0x140660899: and edi, ebx
    rdi = t72;

    // 0x14066089b: and esi, ebx
    rsi = t73;

    // 0x14066089d: and r9d, ebx
    r9 = t74;

    // 0x1406608a0: mov rcx, r13
    rcx = v6693;

    // 0x1406608a3: shr rcx, 0x17
    rcx = t75;

    // 0x1406608a7: mov r10, r15
    r10 = v6715;

    // 0x1406608aa: shr r10, 0x17
    r10 = t76;

    // 0x1406608ae: lea r11d, [r10 + rcx]
    r11 = t77;

    // 0x1406608b2: and ecx, ebx
    rcx = t78;

    // 0x1406608b9: seta r8b
    r8 = t79;

    // 0x1406608c3: seta r14b
    r14 = t80;

    // 0x1406608d1: mov rax, qword ptr [rbp - 0xd8]
    rax = v3846;

    // 0x1406608d8: mov rdi, qword ptr [rbp - 0xb0]
    rdi = v4795;

    // 0x1406608e3: add r11d, r8d
    r11 = t81;

    // 0x1406608e6: mov edi, r11d
    rdi = t81;

    // 0x1406608e9: and edi, ebx
    rdi = t82;

    // 0x1406608eb: sub r11d, edx
    r11 = t83;

    // 0x1406608ee: sub r11d, r14d
    r11 = t84;

    // 0x1406608f1: and ebx, r11d
    rbx = t85;

    // 0x1406608f4: shl r11, 0x17
    r11 = t86;

    // 0x1406608f8: or r9, r11
    r9 = t87;

    // 0x1406608fb: mov r11, r13
    r11 = v6693;

    // 0x1406608fe: shr r11, 0x2d
    r11 = t88;

    // 0x140660902: mov rsi, r15
    rsi = v6715;

    // 0x140660905: shr rsi, 0x2d
    rsi = t89;

    // 0x140660909: and esi, r11d
    rsi = t90;

    // 0x14066090c: mov r11, r15
    r11 = v6715;

    // 0x14066090f: shr r11, 0x2e
    r11 = t91;

    // 0x140660913: mov r15, r13
    r15 = v6693;

    // 0x140660916: shr r15, 0x2e
    r15 = t92;

    // 0x14066091e: seta al
    rax = t93;

    // 0x140660921: add r10d, r8d
    r10 = t94;

    // 0x14066092d: sete cl
    rcx = t95;

    // 0x140660930: and ecx, r8d
    rcx = t96;

    // 0x140660933: or ecx, eax
    rcx = t97;

    // 0x140660939: seta al
    rax = t98;

    // 0x14066093c: add edx, r14d
    rdx = t99;

    // 0x14066093f: neg edx
    rdx = t100;

    // 0x140660949: sete dil
    rdi = t101;

    // 0x14066094d: and edi, r14d
    rdi = t102;

    // 0x140660950: or edi, eax
    rdi = t103;

    // 0x140660952: add edi, esi
    rdi = t104;

    // 0x140660954: add r15d, r11d
    r15 = t105;

    // 0x140660957: add r15d, ecx
    r15 = t106;

    // 0x14066095a: sub r15d, edi
    r15 = t107;

    // 0x140660967: and rax, r9
    rax = t108;

    // 0x14066096a: shl r15, 0x2e
    r15 = t109;

    // 0x14066096e: or rax, r15
    rax = t110;

    // 0x140660971: mov r8, qword ptr [rbp - 0x110]
    r8 = v2932;

    // 0x140660978: sub r8, rax
    r8 = t111;

    // 0x14066097b: mov rcx, r8
    rcx = v7152;

    // 0x140660983: add rax, rcx
    rax = v7143;

    // 0x140660986: mov rdx, qword ptr [rbp - 0x90]
    rdx = v3023;

    // 0x14066098d: sub rdx, rax
    rdx = t112;

    // 0x140660990: imul rdx, qword ptr [rbp - 0x10]
    rdx = v7176;

    // 0x140660995: add rcx, rdx
    rcx = v7184;

    // 0x140660998: sub r8, rcx
    r8 = t113;

    // 0x14066099b: mov r10, qword ptr [rbp - 0x30]
    r10 = v6100;

    // 0x14066099f: mov rbx, r10
    rbx = v7204;

    // 0x1406609b4: add r15, r13
    r15 = v6693;

    // 0x1406609b7: mov r12, qword ptr [rbp - 0x40]
    r12 = v3081;

    // 0x1406609bb: sub r12, r13
    r12 = t114;

    // 0x1406609be: mov rsi, r13
    rsi = v6693;

    // 0x1406609c1: sub rsi, rax
    rsi = t115;

    // 0x1406609c4: mov r9, qword ptr [rbp - 0x48]
    r9 = v2805;

    // 0x1406609d1: mov rdi, qword ptr [rbp - 0x28]
    rdi = v6013;

    // 0x1406609d8: sub rdi, rax
    rdi = t116;

    // 0x1406609db: lea rcx, [rax + rdx]
    rcx = t117;

    // 0x1406609df: sub rsi, rdx
    rsi = t118;

    // 0x1406609e2: sub rdi, rdx
    rdi = t119;

    // 0x1406609e5: mov rdx, r8
    rdx = v7196;

    // 0x1406609e8: mov r13, qword ptr [rbp - 0x70]
    r13 = v5517;

    // 0x1406609ec: imul rdx, r13
    rdx = t120;

    // 0x1406609f0: mov rax, r10
    rax = v7204;

    // 0x1406609f3: or rax, qword ptr [rbp - 0x18]
    rax = v5771;

    // 0x1406609f7: sub rsi, rdx
    rsi = t121;

    // 0x1406609fa: imul rsi, rax
    rsi = v7317;

    // 0x140660a02: sub rdi, rdx
    rdi = t122;

    // 0x140660a05: add rdx, rsi
    rdx = t123;

    // 0x140660a08: sub rdi, rsi
    rdi = t124;

    // 0x140660a0b: add rcx, rdx
    rcx = t125;

    // 0x140660a0e: mov rsi, r8
    rsi = v7196;

    // 0x140660a11: sub rsi, rdx
    rsi = t126;

    // 0x140660a14: mov r11, qword ptr [rbp - 0x38]
    r11 = v6471;

    // 0x140660a1c: add rcx, rdi
    rcx = v7364;

    // 0x140660a1f: sub rsi, rdi
    rsi = v7374;

    // 0x140660a22: mov rdi, qword ptr [rbp - 0x60]
    rdi = v6548;

    // 0x140660a2a: add rsi, rcx
    rsi = v7388;

    // 0x140660a2d: mov r14, qword ptr [rbp - 0x108]
    r14 = v2673;

    // 0x140660a34: mov rcx, qword ptr [rbp - 0x20]
    rcx = v6669;

    // 0x140660a49: mov rdx, r9
    rdx = v7246;

    // 0x140660a4f: mov r10, qword ptr [rbp - 0x120]
    r10 = v2945;

    // 0x140660a56: sub r10, rcx
    r10 = t127;

    // 0x140660a63: add r10, rsi
    r10 = t128;

    // 0x140660a78: or rdx, r13
    rdx = v7302;

    // 0x140660a7b: mov r8, rax
    r8 = v7310;

    // 0x140660a7e: or r8, rdx
    r8 = t129;

    // 0x140660a81: imul r8, r10
    r8 = t130;

    // 0x140660a85: mov r9, qword ptr [rbp - 0x88]
    r9 = v3036;

    // 0x140660a8c: sub r9, r8
    r9 = t131;

    // 0x140660a8f: sub r9, rcx
    r9 = t132;

    // 0x140660a9c: add r9, rax
    r9 = t133;

    // 0x140660aa3: sub r10, r9
    r10 = v7467;

    // 0x140660aa6: sub r10, r8
    r10 = t134;

    // 0x140660aa9: add r8, rcx
    r8 = t135;

    // 0x140660aac: add r8, r9
    r8 = v7570;

    // 0x140660ab9: add rcx, r8
    rcx = t136;

    // 0x140660ac0: add rcx, r10
    rcx = v7588;

    // 0x140660ac7: mov rcx, rdi
    rcx = v7404;

    // 0x140660aca: mov r10, rdi
    r10 = v7404;

    // 0x140660acd: or rcx, r11
    rcx = v7382;

    // 0x140660ad0: mov rdi, qword ptr [rbp - 0x128]
    rdi = v2792;

    // 0x140660ae9: add r8, rdi
    r8 = v7630;

    // 0x140660af0: mov r13, r14
    r13 = v7418;

    // 0x140660b01: add r12, rdi
    r12 = v7228;

    // 0x140660b08: add r15, r12
    r15 = v7218;

    // 0x140660b0b: sub rdi, r12
    rdi = v7665;

    // 0x140660b12: mov r12, r10
    r12 = v7621;

    // 0x140660b15: add rdi, r15
    rdi = v7681;

    // 0x140660b18: mov rax, qword ptr [rbp - 0x28]
    rax = v6013;

    // 0x140660b1c: mov r9, rax
    r9 = v7711;

    // 0x140660b1f: mov r15, qword ptr [rbp - 0x80]
    r15 = v2971;

    // 0x140660b23: or r9, r15
    r9 = v7715;

    // 0x140660b26: lea r8, [rax + r15]
    r8 = v7715;

    // 0x140660b2a: mov r10, r8
    r10 = v7724;

    // 0x140660b3a: mov r11, rax
    r11 = v7711;

    // 0x140660b40: and r10, r9
    r10 = t137;

    // 0x140660b43: shr r15, 0x21
    r15 = t138;

    // 0x140660b4d: or ebx, r15d
    rbx = t139;

    // 0x140660b53: adc eax, r15d
    rax = t140;

    // 0x140660b5c: sbb eax, ebx
    rax = t141;

    // 0x140660b62: shl rax, 0x21
    rax = t142;

    // 0x140660b66: or rax, r8
    rax = v7830;

    // 0x140660b6d: mov rdi, qword ptr [rbp - 0x130]
    rdi = v2997;

    // 0x140660b74: sub rdi, rax
    rdi = t143;

    // 0x140660b7e: or rsi, r12
    rsi = v7863;

    // 0x140660b81: imul rsi, rdi
    rsi = v7853;

    // 0x140660b85: add rsi, rax
    rsi = t144;

    // 0x140660b8f: mov r8, qword ptr [rbp - 0x50]
    r8 = v3010;

    // 0x140660b93: mov r9, qword ptr [rbp - 0xf0]
    r9 = v4290;

    // 0x140660b9d: imul rdx, r8
    rdx = t145;

    // 0x140660ba1: add r9, rdx
    r9 = t146;

    // 0x140660bae: mov rdi, qword ptr [rbp - 0xe8]
    rdi = v4680;

    // 0x140660bb9: sub rdi, r9
    rdi = t147;

    // 0x140660bbc: imul rdi, qword ptr [rbp - 0x18]
    rdi = v7932;

    // 0x140660bc1: sub rsi, r9
    rsi = t148;

    // 0x140660bc4: add r9, rdi
    r9 = t149;

    // 0x140660bc7: sub rsi, rdi
    rsi = t150;

    // 0x140660bca: add rdi, rdx
    rdi = t151;

    // 0x140660bcd: sub r8, rdi
    r8 = t152;

    // 0x140660bd0: mov r14, qword ptr [rbp - 0x30]
    r14 = v6100;

    // 0x140660bd8: add r9, rsi
    r9 = v7952;

    // 0x140660bdb: mov rdx, r8
    rdx = v7976;

    // 0x140660bde: sub rdx, rsi
    rdx = v7998;

    // 0x140660be5: add rdx, r9
    rdx = v7990;

    // 0x140660bef: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v5811;

    // 0x140660bf6: or rdx, qword ptr [rbp - 0x118]
    rdx = v8031;

    // 0x140660bfd: mov rsi, qword ptr [rbp - 0xc8]
    rsi = v5898;

    // 0x140660c07: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v6041;

    // 0x140660c11: or rdx, rcx
    rdx = v8051;

    // 0x140660c1e: imul rcx, rdx
    rcx = v8065;

    // 0x140660c2f: imul rdx, qword ptr [rbp - 0x90]
    rdx = v3023;

    // 0x140660c4c: mov r9, qword ptr [rbp - 0x88]
    r9 = v3036;

    // 0x140660c53: mov r10, qword ptr [rbp - 0x138]
    r10 = v3062;

    // 0x140660c5a: sub r10, r9
    r10 = t153;

    // 0x140660c67: mov rdi, qword ptr [rbp - 0x78]
    rdi = v5217;

    // 0x140660c81: add r9, rdi
    r9 = v8105;

    // 0x140660c84: sub rdx, r9
    rdx = t154;

    // 0x140660c91: add r8, rdx
    r8 = t155;

    // 0x140660c94: mov r11, qword ptr [rbp - 0x10]
    r11 = v5407;

    // 0x140660c98: imul r8, r11
    r8 = v8153;

    // 0x140660c9c: add rdi, r8
    rdi = v8163;

    // 0x140660c9f: sub r10, rdi
    r10 = t156;

    // 0x140660ca2: mov rdx, r10
    rdx = v8175;

    // 0x140660ca5: mov rdi, qword ptr [rbp - 0xb8]
    rdi = v6028;

    // 0x140660cac: sub rdi, r9
    rdi = t157;

    // 0x140660caf: sub rdi, r8
    rdi = t158;

    // 0x140660cb2: add r8, r9
    r8 = t159;

    // 0x140660cb5: mov r10, qword ptr [rbp - 0x70]
    r10 = v5517;

    // 0x140660cb9: mov rax, qword ptr [rbp - 0x40]
    rax = v7310;

    // 0x140660cbd: or rax, r10
    rax = t160;

    // 0x140660cc0: imul rax, rdx
    rax = t161;

    // 0x140660cc4: sub rdi, rax
    rdi = t162;

    // 0x140660cc7: sub rdx, rax
    rdx = t163;

    // 0x140660cca: add r8, rax
    r8 = t164;

    // 0x140660ccd: mov rbx, qword ptr [rbp - 0x38]
    rbx = v6471;

    // 0x140660cd5: sub rdx, rdi
    rdx = v8234;

    // 0x140660cd8: add r8, rdi
    r8 = v8242;

    // 0x140660cdf: add r8, rdx
    r8 = v8264;

    // 0x140660ce9: mov r9, qword ptr [rbp - 0xa0]
    r9 = v2915;

    // 0x140660cf0: mov rdi, qword ptr [rbp - 0xf8]
    rdi = v5052;

    // 0x140660d08: imul rdx, r10
    rdx = t165;

    // 0x140660d0c: add rdi, rdx
    rdi = t166;

    // 0x140660d0f: mov r15, qword ptr [rbp - 0x58]
    r15 = v6131;

    // 0x140660d13: sub r15, rdi
    r15 = t167;

    // 0x140660d16: mov r8, rdi
    r8 = v8315;

    // 0x140660d23: add rdi, r15
    rdi = t168;

    // 0x140660d26: mov r15, qword ptr [rbp - 0x68]
    r15 = v6577;

    // 0x140660d2a: sub r15, r8
    r15 = t169;

    // 0x140660d31: sub r15, rdi
    r15 = v8347;

    // 0x140660d3e: add r8, r15
    r8 = t170;

    // 0x140660d41: add rdx, rax
    rdx = t171;

    // 0x140660d44: add rdx, rdi
    rdx = v8377;

    // 0x140660d51: add rax, rdx
    rax = t172;

    // 0x140660d58: add rax, r8
    rax = v8395;

    // 0x140660d6f: add rax, qword ptr [rbp - 0xe0]
    rax = t173;

    // 0x140660d87: add rax, rsi
    rax = v8455;

    // 0x140660d8a: imul rax, r11
    rax = v8457;

    // 0x140660d9e: imul rdx, r10
    rdx = t174;

    // 0x140660da2: sub rsi, rdx
    rsi = t175;

    // 0x140660daf: add rdi, rsi
    rdi = t176;

    // 0x140660db2: imul rdi, qword ptr [rbp - 0x18]
    rdi = v8501;

    // 0x140660db7: sub rsi, rdi
    rsi = t177;

    // 0x140660dc4: add r8, rsi
    r8 = t178;

    // 0x140660dcb: sub rsi, r8
    rsi = v8513;

    // 0x140660dd8: add r9, rsi
    r9 = t179;

    // 0x140660ddf: sub rsi, r9
    rsi = v8535;

    // 0x140660dec: add r10, rsi
    r10 = t180;

    // 0x140660df3: add rcx, qword ptr [rbp - 0x98]
    rcx = v2863;

    // 0x140660dfd: add rcx, rdx
    rcx = t181;

    // 0x140660e00: add rcx, rdi
    rcx = t182;

    // 0x140660e03: add rcx, r8
    rcx = v8603;

    // 0x140660e06: add rcx, r9
    rcx = v8611;

    // 0x140660e09: add rcx, r10
    rcx = v8619;

    // 0x140660e0c: add rcx, qword ptr [rbp - 0x20]
    rcx = t183;

    // 0x140660e1a: add rax, rcx
    rax = t184;

    // 0x140660e1d: mov r12, r13
    r12 = v7661;

    // 0x140660e27: pop rbp
    rbp = v2057;

    // 0x14045e603: mov rsp, r12
    rsp = v8653;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7410;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7600;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v7642;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v7703;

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
    r9 = v7881;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v8012;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v8081;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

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
    rdx = v8276;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14045e613: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t185;
    *(uint8_t*)0x7fff001fee4e = t186;
    *(uint8_t*)0x7fff001fee4d = t187;
    *(uint8_t*)0x7fff001fee4c = t188;
    *(uint8_t*)0x7fff001fee4b = t189;
    *(uint8_t*)0x7fff001fee4a = t190;
    *(uint8_t*)0x7fff001fee49 = t191;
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
    *(uint8_t*)0x7fff001fee77 = t192;
    *(uint8_t*)0x7fff001fee76 = t193;
    *(uint8_t*)0x7fff001fee75 = t194;
    *(uint8_t*)0x7fff001fee74 = t195;
    *(uint8_t*)0x7fff001fee73 = t196;
    *(uint8_t*)0x7fff001fee72 = t197;
    *(uint8_t*)0x7fff001fee71 = t198;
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
    *(uint8_t*)0x7fff001fee97 = t199;
    *(uint8_t*)0x7fff001fee96 = t200;
    *(uint8_t*)0x7fff001fee95 = t201;
    *(uint8_t*)0x7fff001fee94 = t202;
    *(uint8_t*)0x7fff001fee93 = t203;
    *(uint8_t*)0x7fff001fee92 = t204;
    *(uint8_t*)0x7fff001fee91 = t205;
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
    *(uint8_t*)0x7fff001feecf = t206;
    *(uint8_t*)0x7fff001feece = t207;
    *(uint8_t*)0x7fff001feecd = t208;
    *(uint8_t*)0x7fff001feecc = t209;
    *(uint8_t*)0x7fff001feecb = t210;
    *(uint8_t*)0x7fff001feeca = t211;
    *(uint8_t*)0x7fff001feec9 = t212;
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
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t213;
    *(uint8_t*)0x7fff001fee26 = t214;
    *(uint8_t*)0x7fff001fee25 = t215;
    *(uint8_t*)0x7fff001fee24 = t216;
    *(uint8_t*)0x7fff001fee23 = t217;
    *(uint8_t*)0x7fff001fee22 = t218;
    *(uint8_t*)0x7fff001fee21 = t219;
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
    *(uint8_t*)0x7fff001fef2f = t220;
    *(uint8_t*)0x7fff001fef2e = t221;
    *(uint8_t*)0x7fff001fef2d = t222;
    *(uint8_t*)0x7fff001fef2c = t223;
    *(uint8_t*)0x7fff001fef2b = t224;
    *(uint8_t*)0x7fff001fef2a = t225;
    *(uint8_t*)0x7fff001fef29 = t226;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t227;
    *(uint8_t*)0x7fff001fef3e = t228;
    *(uint8_t*)0x7fff001fef3d = t229;
    *(uint8_t*)0x7fff001fef3c = t230;
    *(uint8_t*)0x7fff001fef3b = t231;
    *(uint8_t*)0x7fff001fef3a = t232;
    *(uint8_t*)0x7fff001fef39 = t233;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t234;
    *(uint8_t*)0x7fff001fef46 = t235;
    *(uint8_t*)0x7fff001fef45 = t236;
    *(uint8_t*)0x7fff001fef44 = t237;
    *(uint8_t*)0x7fff001fef43 = t238;
    *(uint8_t*)0x7fff001fef42 = t239;
    *(uint8_t*)0x7fff001fef41 = t240;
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
    *(uint8_t*)0x7fff001fef67 = t241;
    *(uint8_t*)0x7fff001fef66 = t242;
    *(uint8_t*)0x7fff001fef65 = t243;
    *(uint8_t*)0x7fff001fef64 = t244;
    *(uint8_t*)0x7fff001fef63 = t245;
    *(uint8_t*)0x7fff001fef62 = t246;
    *(uint8_t*)0x7fff001fef61 = t247;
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
    *(uint8_t*)0x7fff001fef97 = t248;
    *(uint8_t*)0x7fff001fef96 = t249;
    *(uint8_t*)0x7fff001fef95 = t250;
    *(uint8_t*)0x7fff001fef94 = t251;
    *(uint8_t*)0x7fff001fef93 = t252;
    *(uint8_t*)0x7fff001fef92 = t253;
    *(uint8_t*)0x7fff001fef91 = t254;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t255;
    *(uint8_t*)0x7fff001fef9e = t256;
    *(uint8_t*)0x7fff001fef9d = t257;
    *(uint8_t*)0x7fff001fef9c = t258;
    *(uint8_t*)0x7fff001fef9b = t259;
    *(uint8_t*)0x7fff001fef9a = t260;
    *(uint8_t*)0x7fff001fef99 = t261;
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
    *(uint8_t*)0x7fff001fefb7 = t262;
    *(uint8_t*)0x7fff001fefb6 = t263;
    *(uint8_t*)0x7fff001fefb5 = t264;
    *(uint8_t*)0x7fff001fefb4 = t265;
    *(uint8_t*)0x7fff001fefb3 = t266;
    *(uint8_t*)0x7fff001fefb2 = t267;
    *(uint8_t*)0x7fff001fefb1 = t268;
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

    // 0x1403a0548: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x140fef47f: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x140fef490: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x14065fbd4: push rbp
    *(uint8_t*)0x7fff001fee37 = t241;
    *(uint8_t*)0x7fff001fee36 = t242;
    *(uint8_t*)0x7fff001fee35 = t243;
    *(uint8_t*)0x7fff001fee34 = t244;
    *(uint8_t*)0x7fff001fee33 = t245;
    *(uint8_t*)0x7fff001fee32 = t246;
    *(uint8_t*)0x7fff001fee31 = t247;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14065fbe4: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x60;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x4;
    *(uint64_t*)0x7fff001fed08 = v2792;

    // 0x14065fc18: cmp r14, rax
    *(bytes<0>*)<sym> = 0xcb34d93f7fd97c3f;

    // 0x14065fc1b: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x1;

    // 0x14065fc2c: cmp r14, rax
    *(bytes<0>*)<sym> = 0xcb34d93f7fd97c40;

    // 0x14065fc52: mov qword ptr [rbp - 0x98], rbx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x1;
    *(uint8_t*)0x7fff001fed9b = 0x40;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x3d;
    *(uint64_t*)0x7fff001fed98 = v2863;

    // 0x14065fc70: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = 0x92;
    *(uint8_t*)0x7fff001fed96 = 0xab;
    *(uint8_t*)0x7fff001fed95 = 0x43;
    *(uint8_t*)0x7fff001fed94 = 0x46;
    *(uint8_t*)0x7fff001fed93 = 0xdd;
    *(uint8_t*)0x7fff001fed92 = 0xc7;
    *(uint8_t*)0x7fff001fed91 = 0x73;
    *(uint64_t*)0x7fff001fed90 = v2915;

    // 0x14065fc80: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = t269;
    *(uint8_t*)0x7fff001fed26 = t270;
    *(uint8_t*)0x7fff001fed25 = t271;
    *(uint8_t*)0x7fff001fed24 = t272;
    *(uint8_t*)0x7fff001fed23 = t273;
    *(uint8_t*)0x7fff001fed22 = t274;
    *(uint8_t*)0x7fff001fed21 = t275;
    *(uint64_t*)0x7fff001fed20 = v2932;

    // 0x14065fc8c: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = t276;
    *(uint8_t*)0x7fff001fed16 = t277;
    *(uint8_t*)0x7fff001fed15 = t278;
    *(uint8_t*)0x7fff001fed14 = t279;
    *(uint8_t*)0x7fff001fed13 = t280;
    *(uint8_t*)0x7fff001fed12 = t281;
    *(uint8_t*)0x7fff001fed11 = t282;
    *(uint64_t*)0x7fff001fed10 = v2945;

    // 0x14065fc98: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = t283;
    *(uint8_t*)0x7fff001fed36 = t284;
    *(uint8_t*)0x7fff001fed35 = t285;
    *(uint8_t*)0x7fff001fed34 = t286;
    *(uint8_t*)0x7fff001fed33 = t287;
    *(uint8_t*)0x7fff001fed32 = t288;
    *(uint8_t*)0x7fff001fed31 = t289;
    *(uint64_t*)0x7fff001fed30 = v2958;

    // 0x14065fca7: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t290;
    *(uint8_t*)0x7fff001fedb6 = t291;
    *(uint8_t*)0x7fff001fedb5 = t292;
    *(uint8_t*)0x7fff001fedb4 = t293;
    *(uint8_t*)0x7fff001fedb3 = t294;
    *(uint8_t*)0x7fff001fedb2 = t295;
    *(uint8_t*)0x7fff001fedb1 = t296;
    *(uint64_t*)0x7fff001fedb0 = v2971;

    // 0x14065fcb3: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v2984;

    // 0x14065fcbf: mov qword ptr [rbp - 0x130], rdx
    *(uint8_t*)0x7fff001fed07 = t297;
    *(uint8_t*)0x7fff001fed06 = t298;
    *(uint8_t*)0x7fff001fed05 = t299;
    *(uint8_t*)0x7fff001fed04 = t300;
    *(uint8_t*)0x7fff001fed03 = t301;
    *(uint8_t*)0x7fff001fed02 = t302;
    *(uint8_t*)0x7fff001fed01 = t303;
    *(uint64_t*)0x7fff001fed00 = v2997;

    // 0x14065fcce: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v3010;

    // 0x14065fcda: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = t304;
    *(uint8_t*)0x7fff001feda6 = t305;
    *(uint8_t*)0x7fff001feda5 = t306;
    *(uint8_t*)0x7fff001feda4 = t307;
    *(uint8_t*)0x7fff001feda3 = t308;
    *(uint8_t*)0x7fff001feda2 = t309;
    *(uint8_t*)0x7fff001feda1 = t310;
    *(uint64_t*)0x7fff001feda0 = v3023;

    // 0x14065fce9: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fedaf = t311;
    *(uint8_t*)0x7fff001fedae = t312;
    *(uint8_t*)0x7fff001fedad = t313;
    *(uint8_t*)0x7fff001fedac = t314;
    *(uint8_t*)0x7fff001fedab = t315;
    *(uint8_t*)0x7fff001fedaa = t316;
    *(uint8_t*)0x7fff001feda9 = t317;
    *(uint64_t*)0x7fff001feda8 = v3036;

    // 0x14065fcf8: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t318;
    *(uint8_t*)0x7fff001fee0e = t319;
    *(uint8_t*)0x7fff001fee0d = t320;
    *(uint8_t*)0x7fff001fee0c = t321;
    *(uint8_t*)0x7fff001fee0b = t322;
    *(uint8_t*)0x7fff001fee0a = t323;
    *(uint8_t*)0x7fff001fee09 = t324;
    *(uint64_t*)0x7fff001fee08 = v3049;

    // 0x14065fd04: mov qword ptr [rbp - 0x138], rdx
    *(uint8_t*)0x7fff001fecff = t325;
    *(uint8_t*)0x7fff001fecfe = t326;
    *(uint8_t*)0x7fff001fecfd = t327;
    *(uint8_t*)0x7fff001fecfc = t328;
    *(uint8_t*)0x7fff001fecfb = t329;
    *(uint8_t*)0x7fff001fecfa = t330;
    *(uint8_t*)0x7fff001fecf9 = t331;
    *(uint64_t*)0x7fff001fecf8 = v3062;

    // 0x14065fd7d: mov qword ptr [rbp - 0x40], r13
    *(uint64_t*)0x7fff001fedf0 = v3081;

    // 0x14065fdb0: mov qword ptr [rbp - 0x68], rax
    *(uint64_t*)0x7fff001fedc8 = v3188;

    // 0x14065fe11: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14065fe67: mov qword ptr [rbp - 0x60], rax
    *(uint64_t*)0x7fff001fedd0 = v3393;

    // 0x14065fe72: mov qword ptr [rbp - 0x38], r9
    *(uint64_t*)0x7fff001fedf8 = v3502;

    // 0x14065fe7a: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v3517;

    // 0x14065fe7e: mov qword ptr [rbp - 0x20], r15
    *(uint64_t*)0x7fff001fee10 = v2861;

    // 0x14065fe99: cmp r14, rdx
    *(bytes<0>*)<sym> = 0x78e9658de0eb785f;

    // 0x14065fe9c: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x14065feac: cmp r14, rdx
    *(bytes<0>*)<sym> = 0x78e9658de0eb7860;

    // 0x14065feb5: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v3583;

    // 0x14065fee6: cmp r14, rdx
    *(bytes<0>*)<sym> = 0x34c8181e026acd11;

    // 0x14065feed: mov qword ptr [rbp - 0x118], rsi
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v3646;

    // 0x14065ff00: cmp r14, rdx
    *(bytes<0>*)<sym> = 0x34c8181e026acd12;

    // 0x14065ff03: mov qword ptr [rbp - 0x48], r14
    *(uint8_t*)0x7fff001fedef = 0xb3;
    *(uint8_t*)0x7fff001fedee = 0x4e;
    *(uint8_t*)0x7fff001feded = 0x46;
    *(uint8_t*)0x7fff001fedec = 0x1b;
    *(uint8_t*)0x7fff001fedeb = 0xa9;
    *(uint8_t*)0x7fff001fedea = 0x1e;
    *(uint8_t*)0x7fff001fede9 = 0xe;
    *(uint64_t*)0x7fff001fede8 = v2805;

    // 0x14065ff0e: mov qword ptr [rbp - 0x58], rsi
    *(uint64_t*)0x7fff001fedd8 = v3687;

    // 0x14065ff8c: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = 0xcb;
    *(uint8_t*)0x7fff001fed5e = 0xd4;
    *(uint8_t*)0x7fff001fed5d = 0x70;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x5d;
    *(uint8_t*)0x7fff001fed5a = 0x35;
    *(uint8_t*)0x7fff001fed59 = 0xbc;
    *(uint64_t*)0x7fff001fed58 = v3846;

    // 0x140660000: mov qword ptr [rbp - 0x108], r12
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x7f;
    *(uint8_t*)0x7fff001fed2c = 0xff;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x1f;
    *(uint8_t*)0x7fff001fed29 = 0xee;
    *(uint64_t*)0x7fff001fed28 = v2673;

    // 0x14066001e: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v4012;

    // 0x140660039: cmp r8, r12
    *(bytes<0>*)<sym> = 0x0;

    // 0x14066006c: cmp rdi, rdx
    *(bytes<0>*)<sym> = v3922;

    // 0x140660094: cmp r10, rdx
    *(bytes<0>*)<sym> = v4039;

    // 0x1406600b5: cmp r13d, 0x113d0ff1
    *(bytes<0>*)<sym> = 0x0;

    // 0x1406600d1: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = 0x29;
    *(uint8_t*)0x7fff001fed46 = 0x89;
    *(uint8_t*)0x7fff001fed45 = 0x18;
    *(uint8_t*)0x7fff001fed44 = 0x10;
    *(uint8_t*)0x7fff001fed43 = 0x89;
    *(uint8_t*)0x7fff001fed42 = 0xe8;
    *(uint8_t*)0x7fff001fed41 = 0x7f;
    *(uint64_t*)0x7fff001fed40 = v4290;

    // 0x1406601bc: cmp r14, rcx
    *(bytes<0>*)<sym> = v4367;

    // 0x1406601c3: cmp r12, rcx
    *(bytes<0>*)<sym> = v4524;

    // 0x1406601de: cmp r10, rdx
    *(bytes<0>*)<sym> = v4540;

    // 0x1406601e6: cmp r10, r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1406601f9: mov qword ptr [rbp - 0xe8], rdi
    *(uint8_t*)0x7fff001fed4f = 0xd7;
    *(uint8_t*)0x7fff001fed4e = 0xff;
    *(uint8_t*)0x7fff001fed4d = 0xbe;
    *(uint8_t*)0x7fff001fed4c = 0x32;
    *(uint8_t*)0x7fff001fed4b = 0x15;
    *(uint8_t*)0x7fff001fed4a = 0x90;
    *(uint8_t*)0x7fff001fed49 = 0xb5;
    *(uint64_t*)0x7fff001fed48 = v4680;

    // 0x140660250: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0xd7;
    *(uint8_t*)0x7fff001fed86 = 0xff;
    *(uint8_t*)0x7fff001fed85 = 0xbe;
    *(uint8_t*)0x7fff001fed84 = 0x32;
    *(uint8_t*)0x7fff001fed83 = 0x15;
    *(uint8_t*)0x7fff001fed82 = 0x90;
    *(uint8_t*)0x7fff001fed81 = 0xb5;
    *(uint64_t*)0x7fff001fed80 = v4795;

    // 0x14066032e: mov qword ptr [rbp - 0xf8], r9
    *(uint8_t*)0x7fff001fed3f = 0x90;
    *(uint8_t*)0x7fff001fed3e = 0x75;
    *(uint8_t*)0x7fff001fed3d = 0x58;
    *(uint8_t*)0x7fff001fed3c = 0xdc;
    *(uint8_t*)0x7fff001fed3b = 0x54;
    *(uint8_t*)0x7fff001fed3a = 0x6f;
    *(uint8_t*)0x7fff001fed39 = 0x48;
    *(uint64_t*)0x7fff001fed38 = v5052;

    // 0x140660385: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xb696535201366166;

    // 0x1406603be: mov qword ptr [rbp - 0x78], r9
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v5217;

    // 0x14066045e: mov qword ptr [rbp - 0x10], rsi
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5407;

    // 0x1406604a8: cmp r10, rcx
    *(bytes<0>*)<sym> = t332;

    // 0x1406604b4: movzx ecx, dl
    *(bytes<0>*)<sym> = t333;
    *(bytes<0>*)<sym> = t334;

    // 0x1406604b7: and esi, ecx
    *(bytes<0>*)<sym> = t335;

    // 0x1406604bc: mov qword ptr [rbp - 0x70], rsi
    *(uint8_t*)0x7fff001fedc7 = t336;
    *(uint8_t*)0x7fff001fedc6 = t337;
    *(uint8_t*)0x7fff001fedc5 = t338;
    *(uint8_t*)0x7fff001fedc4 = t339;
    *(uint8_t*)0x7fff001fedc3 = t340;
    *(uint8_t*)0x7fff001fedc2 = t341;
    *(uint8_t*)0x7fff001fedc1 = t342;
    *(uint64_t*)0x7fff001fedc0 = v5517;

    // 0x1406604ef: mov qword ptr [rbp - 0xe0], rsi
    *(uint8_t*)0x7fff001fed57 = t343;
    *(uint8_t*)0x7fff001fed56 = t344;
    *(uint8_t*)0x7fff001fed55 = t345;
    *(uint8_t*)0x7fff001fed54 = t346;
    *(uint8_t*)0x7fff001fed53 = t347;
    *(uint8_t*)0x7fff001fed52 = t348;
    *(uint8_t*)0x7fff001fed51 = t349;
    *(uint64_t*)0x7fff001fed50 = v5588;

    // 0x140660586: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5771;

    // 0x1406605a3: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v5811;

    // 0x1406605ec: mov qword ptr [rbp - 0xc8], rdi
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v5898;

    // 0x140660639: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x67a6c5e370ffdf4d;

    // 0x14066064b: mov qword ptr [rbp - 0x28], r9
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v6013;

    // 0x140660657: mov qword ptr [rbp - 0xb8], rbx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v6028;

    // 0x140660662: mov qword ptr [rbp - 0xc0], r11
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v6041;

    // 0x14066069e: mov qword ptr [rbp - 0x30], r11
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v6100;

    // 0x1406606ac: mov qword ptr [rbp - 0x58], r10
    *(uint8_t*)0x7fff001feddf = 0x93;
    *(uint8_t*)0x7fff001fedde = 0x7a;
    *(uint8_t*)0x7fff001feddd = 0x1b;
    *(uint8_t*)0x7fff001feddc = 0x2d;
    *(uint8_t*)0x7fff001feddb = 0xd7;
    *(uint8_t*)0x7fff001fedda = 0x7d;
    *(uint8_t*)0x7fff001fedd9 = 0xa7;
    *(uint64_t*)0x7fff001fedd8 = v6131;

    // 0x1406607cf: mov qword ptr [rbp - 0x38], r9
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v6471;

    // 0x140660811: mov qword ptr [rbp - 0x60], r14
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v6548;

    // 0x140660820: mov qword ptr [rbp - 0x68], rbx
    *(uint8_t*)0x7fff001fedcf = 0xa2;
    *(uint8_t*)0x7fff001fedce = 0x1d;
    *(uint8_t*)0x7fff001fedcd = 0xe2;
    *(uint8_t*)0x7fff001fedcc = 0xfe;
    *(uint8_t*)0x7fff001fedcb = 0xfe;
    *(uint8_t*)0x7fff001fedca = 0xb8;
    *(uint8_t*)0x7fff001fedc9 = 0xd8;
    *(uint64_t*)0x7fff001fedc8 = v6577;

    // 0x14066085e: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t350;
    *(uint8_t*)0x7fff001fee16 = t351;
    *(uint8_t*)0x7fff001fee15 = t352;
    *(uint8_t*)0x7fff001fee14 = t353;
    *(uint8_t*)0x7fff001fee13 = t354;
    *(uint8_t*)0x7fff001fee12 = t355;
    *(uint8_t*)0x7fff001fee11 = t356;
    *(uint64_t*)0x7fff001fee10 = v6669;

    // 0x140660866: mov eax, ecx
    *(bytes<0>*)<sym> = t357;

    // 0x14066086f: and eax, r13d
    *(bytes<0>*)<sym> = t358;

    // 0x140660872: add eax, eax
    *(bytes<0>*)<sym> = t359;

    // 0x140660874: lea r9d, [rcx + r13]
    *(bytes<0>*)<sym> = t360;

    // 0x14066087e: sub r9d, eax
    *(bytes<0>*)<sym> = t361;

    // 0x14066088f: and edx, ecx
    *(bytes<0>*)<sym> = t362;

    // 0x140660896: mov edi, r13d
    *(bytes<0>*)<sym> = t363;

    // 0x140660899: and edi, ebx
    *(bytes<0>*)<sym> = t364;

    // 0x14066089b: and esi, ebx
    *(bytes<0>*)<sym> = t365;

    // 0x14066089d: and r9d, ebx
    *(bytes<0>*)<sym> = t366;

    // 0x1406608ae: lea r11d, [r10 + rcx]
    *(bytes<0>*)<sym> = t367;

    // 0x1406608b2: and ecx, ebx
    *(bytes<0>*)<sym> = t368;

    // 0x1406608b7: cmp edi, esi
    *(bytes<0>*)<sym> = t369;

    // 0x1406608c0: cmp r9d, esi
    *(bytes<0>*)<sym> = t370;

    // 0x1406608df: mov qword ptr [rsi + rax], rdi
    *(uint8_t*)0x7fff001ff00f = 0xd7;
    *(uint8_t*)0x7fff001ff00e = 0xff;
    *(uint8_t*)0x7fff001ff00d = 0xbe;
    *(uint8_t*)0x7fff001ff00c = 0x32;
    *(uint8_t*)0x7fff001ff00b = 0x15;
    *(uint8_t*)0x7fff001ff00a = 0x90;
    *(uint8_t*)0x7fff001ff009 = 0xb5;
    *(uint64_t*)0x7fff001ff008 = v6850;

    // 0x1406608e3: add r11d, r8d
    *(bytes<0>*)<sym> = t371;

    // 0x1406608e9: and edi, ebx
    *(bytes<0>*)<sym> = t372;

    // 0x1406608eb: sub r11d, edx
    *(bytes<0>*)<sym> = t373;

    // 0x1406608ee: sub r11d, r14d
    *(bytes<0>*)<sym> = t374;

    // 0x1406608f1: and ebx, r11d
    *(bytes<0>*)<sym> = t375;

    // 0x140660909: and esi, r11d
    *(bytes<0>*)<sym> = t376;

    // 0x14066091c: cmp ecx, edi
    *(bytes<0>*)<sym> = t377;

    // 0x140660921: add r10d, r8d
    *(bytes<0>*)<sym> = t378;

    // 0x140660926: test r10d, 0x7fffff
    *(bytes<0>*)<sym> = t379;

    // 0x140660930: and ecx, r8d
    *(bytes<0>*)<sym> = t380;

    // 0x140660933: or ecx, eax
    *(bytes<0>*)<sym> = t381;

    // 0x140660937: cmp ebx, edi
    *(bytes<0>*)<sym> = t382;

    // 0x14066093c: add edx, r14d
    *(bytes<0>*)<sym> = t383;

    // 0x14066093f: neg edx
    *(bytes<0>*)<sym> = t384;

    // 0x140660943: test edx, 0x7fffff
    *(bytes<0>*)<sym> = t385;

    // 0x14066094d: and edi, r14d
    *(bytes<0>*)<sym> = t386;

    // 0x140660950: or edi, eax
    *(bytes<0>*)<sym> = t387;

    // 0x140660952: add edi, esi
    *(bytes<0>*)<sym> = t388;

    // 0x140660954: add r15d, r11d
    *(bytes<0>*)<sym> = t389;

    // 0x140660957: add r15d, ecx
    *(bytes<0>*)<sym> = t390;

    // 0x14066095a: sub r15d, edi
    *(bytes<0>*)<sym> = t391;

    // 0x1406609fe: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v7310;

    // 0x140660a38: mov qword ptr [r14], rcx
    *(uint8_t*)0x7fff001fee47 = t392;
    *(uint8_t*)0x7fff001fee46 = t393;
    *(uint8_t*)0x7fff001fee45 = t394;
    *(uint8_t*)0x7fff001fee44 = t395;
    *(uint8_t*)0x7fff001fee43 = t396;
    *(uint8_t*)0x7fff001fee42 = t397;
    *(uint8_t*)0x7fff001fee41 = t398;
    *(uint64_t*)0x7fff001fee40 = v7420;

    // 0x140660a3b: mov qword ptr [r14 + 8], rsi
    *(uint8_t*)0x7fff001fee4f = t399;
    *(uint8_t*)0x7fff001fee4e = t400;
    *(uint8_t*)0x7fff001fee4d = t401;
    *(uint8_t*)0x7fff001fee4c = t402;
    *(uint8_t*)0x7fff001fee4b = t403;
    *(uint8_t*)0x7fff001fee4a = t404;
    *(uint8_t*)0x7fff001fee49 = t405;
    *(uint64_t*)0x7fff001fee48 = v7410;

    // 0x140660ac3: mov qword ptr [r14 + 0x30], rcx
    *(uint8_t*)0x7fff001fee77 = t406;
    *(uint8_t*)0x7fff001fee76 = t407;
    *(uint8_t*)0x7fff001fee75 = t408;
    *(uint8_t*)0x7fff001fee74 = t409;
    *(uint8_t*)0x7fff001fee73 = t410;
    *(uint8_t*)0x7fff001fee72 = t411;
    *(uint8_t*)0x7fff001fee71 = t412;
    *(uint64_t*)0x7fff001fee70 = v7600;

    // 0x140660aec: mov qword ptr [r14 + 0x48], r8
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x60;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x4;
    *(uint64_t*)0x7fff001fee88 = v7642;

    // 0x140660b4d: or ebx, r15d
    *(bytes<0>*)<sym> = t413;

    // 0x140660b50: cmp r10, r11
    *(bytes<0>*)<sym> = v7747;

    // 0x140660b53: adc eax, r15d
    *(bytes<0>*)<sym> = t414;

    // 0x140660b59: cmp r10, r8
    *(bytes<0>*)<sym> = v7747;

    // 0x140660b5c: sbb eax, ebx
    *(bytes<0>*)<sym> = t415;

    // 0x140660b5e: mov qword ptr [r14 + 0x50], rdi
    *(uint8_t*)0x7fff001fee97 = t416;
    *(uint8_t*)0x7fff001fee96 = t417;
    *(uint8_t*)0x7fff001fee95 = t418;
    *(uint8_t*)0x7fff001fee94 = t419;
    *(uint8_t*)0x7fff001fee93 = t420;
    *(uint8_t*)0x7fff001fee92 = t421;
    *(uint8_t*)0x7fff001fee91 = t422;
    *(uint64_t*)0x7fff001fee90 = v7703;

    // 0x140660b88: mov qword ptr [r14 + 0xe8], rsi
    *(uint8_t*)0x7fff001fef2f = t423;
    *(uint8_t*)0x7fff001fef2e = t424;
    *(uint8_t*)0x7fff001fef2d = t425;
    *(uint8_t*)0x7fff001fef2c = t426;
    *(uint8_t*)0x7fff001fef2b = t427;
    *(uint8_t*)0x7fff001fef2a = t428;
    *(uint8_t*)0x7fff001fef29 = t429;
    *(uint64_t*)0x7fff001fef28 = v7881;

    // 0x140660be8: mov qword ptr [r13 + 0xf0], rdx
    *(uint8_t*)0x7fff001fef37 = t430;
    *(uint8_t*)0x7fff001fef36 = t431;
    *(uint8_t*)0x7fff001fef35 = t432;
    *(uint8_t*)0x7fff001fef34 = t433;
    *(uint8_t*)0x7fff001fef33 = t434;
    *(uint8_t*)0x7fff001fef32 = t435;
    *(uint8_t*)0x7fff001fef31 = t436;
    *(uint64_t*)0x7fff001fef30 = v8012;

    // 0x140660c37: mov qword ptr [r13 + 0x120], rdx
    *(uint8_t*)0x7fff001fef67 = t437;
    *(uint8_t*)0x7fff001fef66 = t438;
    *(uint8_t*)0x7fff001fef65 = t439;
    *(uint8_t*)0x7fff001fef64 = t440;
    *(uint8_t*)0x7fff001fef63 = t441;
    *(uint8_t*)0x7fff001fef62 = t442;
    *(uint8_t*)0x7fff001fef61 = t443;
    *(uint64_t*)0x7fff001fef60 = v8081;

    // 0x140660ce2: mov qword ptr [r13 + 0x170], r8
    *(uint8_t*)0x7fff001fefb7 = t444;
    *(uint8_t*)0x7fff001fefb6 = t445;
    *(uint8_t*)0x7fff001fefb5 = t446;
    *(uint8_t*)0x7fff001fefb4 = t447;
    *(uint8_t*)0x7fff001fefb3 = t448;
    *(uint8_t*)0x7fff001fefb2 = t449;
    *(uint8_t*)0x7fff001fefb1 = t450;
    *(uint64_t*)0x7fff001fefb0 = v8276;

    // 0x140660d5b: mov qword ptr [r13 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t451;
    *(uint8_t*)0x7fff001fefde = t452;
    *(uint8_t*)0x7fff001fefdd = t453;
    *(uint8_t*)0x7fff001fefdc = t454;
    *(uint8_t*)0x7fff001fefdb = t455;
    *(uint8_t*)0x7fff001fefda = t456;
    *(uint8_t*)0x7fff001fefd9 = t457;
    *(uint64_t*)0x7fff001fefd8 = v8407;

    // 0x140660d76: mov qword ptr [r13 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = t458;
    *(uint8_t*)0x7fff001fefe6 = t459;
    *(uint8_t*)0x7fff001fefe5 = t460;
    *(uint8_t*)0x7fff001fefe4 = t461;
    *(uint8_t*)0x7fff001fefe3 = t462;
    *(uint8_t*)0x7fff001fefe2 = t463;
    *(uint8_t*)0x7fff001fefe1 = t464;
    *(uint64_t*)0x7fff001fefe0 = v8436;

    // 0x14045e606: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x45;
    *(uint8_t*)0x7fff001fee39 = 0xe6;
    *(uint64_t*)0x7fff001fee38 = 0x14045e60b;

    // 0x14045e613: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x45;
    *(uint8_t*)0x7fff001feff9 = 0xe6;
    *(uint64_t*)0x7fff001feff8 = 0x14045e617;

    // 0xd7ffbe321590b5d0: add byte ptr [rax], al
    *(uint8_t*)0xd7ffbe321590b5d0 = t465;
    *(uint8_t*)0xd7ffbe321590b5d0 = t465;

    // 0xd7ffbe321590b5d2: add byte ptr [rax], al
    *(uint8_t*)0xd7ffbe321590b5d0 = t466;
    *(uint8_t*)0xd7ffbe321590b5d0 = t466;

    // 0xd7ffbe321590b5d4: add byte ptr [rax], al
    *(uint8_t*)0xd7ffbe321590b5d0 = t467;
    *(uint8_t*)0xd7ffbe321590b5d0 = t467;

    // 0xd7ffbe321590b5d6: add byte ptr [rax], al
    *(uint8_t*)0xd7ffbe321590b5d0 = t468;
    *(uint8_t*)0xd7ffbe321590b5d0 = t468;

    // 0xd7ffbe321590b5d8: add byte ptr [rax], al
    *(uint8_t*)0xd7ffbe321590b5d0 = t469;
    *(uint8_t*)0xd7ffbe321590b5d0 = t469;

    // 0xd7ffbe321590b5da: add byte ptr [rax], al
    *(uint8_t*)0xd7ffbe321590b5d0 = t470;
    *(uint8_t*)0xd7ffbe321590b5d0 = t470;

    // 0xd7ffbe321590b5dc: add byte ptr [rax], al
    *(uint8_t*)0xd7ffbe321590b5d0 = t471;
    *(uint8_t*)0xd7ffbe321590b5d0 = t471;

    // 0xd7ffbe321590b5de: add byte ptr [rax], al
    *(uint8_t*)0xd7ffbe321590b5d0 = t472;
    *(uint8_t*)0xd7ffbe321590b5d0 = t472;

    // 0xd7ffbe321590b5e0: add byte ptr [rax], al
    *(uint8_t*)0xd7ffbe321590b5d0 = t473;
    *(uint8_t*)0xd7ffbe321590b5d0 = t473;

    // 0xd7ffbe321590b5e2: add byte ptr [rax], al
    *(uint8_t*)0xd7ffbe321590b5d0 = t474;
    *(uint8_t*)0xd7ffbe321590b5d0 = t474;

    // 0xd7ffbe321590b5e4: add byte ptr [rax], al
    *(uint8_t*)0xd7ffbe321590b5d0 = t475;
    *(uint8_t*)0xd7ffbe321590b5d0 = t475;

    // 0xd7ffbe321590b5e6: add byte ptr [rax], al
    *(uint8_t*)0xd7ffbe321590b5d0 = t476;
    *(uint8_t*)0xd7ffbe321590b5d0 = t476;

    // 0xd7ffbe321590b5e8: add byte ptr [rax], al
    *(uint8_t*)0xd7ffbe321590b5d0 = t477;
    *(uint8_t*)0xd7ffbe321590b5d0 = t477;

    // 0xd7ffbe321590b5ea: add byte ptr [rax], al
    *(uint8_t*)0xd7ffbe321590b5d0 = t478;
    *(uint8_t*)0xd7ffbe321590b5d0 = t478;

    // 0xd7ffbe321590b5ec: add byte ptr [rax], al
    *(uint8_t*)0xd7ffbe321590b5d0 = t479;
    *(uint8_t*)0xd7ffbe321590b5d0 = t479;

    // 0xd7ffbe321590b5ee: add byte ptr [rax], al
    *(uint8_t*)0xd7ffbe321590b5d0 = t480;
    *(uint8_t*)0xd7ffbe321590b5d0 = t480;

    // 0xd7ffbe321590b5f0: add byte ptr [rax], al
    *(uint8_t*)0xd7ffbe321590b5d0 = t481;
    *(uint8_t*)0xd7ffbe321590b5d0 = t481;

    // 0xd7ffbe321590b5f2: add byte ptr [rax], al
    *(uint8_t*)0xd7ffbe321590b5d0 = t482;
    *(uint8_t*)0xd7ffbe321590b5d0 = t482;

    // 0xd7ffbe321590b5f4: add byte ptr [rax], al
    *(uint8_t*)0xd7ffbe321590b5d0 = t483;
    *(uint8_t*)0xd7ffbe321590b5d0 = t483;

    // 0xd7ffbe321590b5f6: add byte ptr [rax], al
    *(uint8_t*)0xd7ffbe321590b5d0 = t484;
    *(uint8_t*)0xd7ffbe321590b5d0 = t484;

    // 0xd7ffbe321590b5f8: add byte ptr [rax], al
    *(uint8_t*)0xd7ffbe321590b5d0 = t485;
    *(uint8_t*)0xd7ffbe321590b5d0 = t485;

    // 0xd7ffbe321590b5fa: add byte ptr [rax], al
    *(uint8_t*)0xd7ffbe321590b5d0 = t486;
    *(uint8_t*)0xd7ffbe321590b5d0 = t486;

    // 0xd7ffbe321590b5fc: add byte ptr [rax], al
    *(uint8_t*)0xd7ffbe321590b5d0 = t487;
    *(uint8_t*)0xd7ffbe321590b5d0 = t487;

    // 0xd7ffbe321590b5fe: add byte ptr [rax], al
    *(uint8_t*)0xd7ffbe321590b5d0 = t488;
    *(uint8_t*)0xd7ffbe321590b5d0 = t488;

    // 0xd7ffbe321590b600: add byte ptr [rax], al
    *(uint8_t*)0xd7ffbe321590b5d0 = t489;
    *(uint8_t*)0xd7ffbe321590b5d0 = t489;

    // 0xd7ffbe321590b602: add byte ptr [rax], al
    *(uint8_t*)0xd7ffbe321590b5d0 = t490;
    *(uint8_t*)0xd7ffbe321590b5d0 = t490;

    // 0xd7ffbe321590b604: add byte ptr [rax], al
    *(uint8_t*)0xd7ffbe321590b5d0 = t491;
    *(uint8_t*)0xd7ffbe321590b5d0 = t491;

    // 0xd7ffbe321590b606: add byte ptr [rax], al
    *(uint8_t*)0xd7ffbe321590b5d0 = t492;
    *(uint8_t*)0xd7ffbe321590b5d0 = t492;

    // 0xd7ffbe321590b608: add byte ptr [rax], al
    *(uint8_t*)0xd7ffbe321590b5d0 = t493;
    *(uint8_t*)0xd7ffbe321590b5d0 = t493;

    // 0xd7ffbe321590b60a: add byte ptr [rax], al
    *(uint8_t*)0xd7ffbe321590b5d0 = t494;
    *(uint8_t*)0xd7ffbe321590b5d0 = t494;

    // 0xd7ffbe321590b60c: add byte ptr [rax], al
    *(uint8_t*)0xd7ffbe321590b5d0 = t495;
    *(uint8_t*)0xd7ffbe321590b5d0 = t495;

    // 0xd7ffbe321590b60e: add byte ptr [rax], al
    *(uint8_t*)0xd7ffbe321590b5d0 = t496;
    *(uint8_t*)0xd7ffbe321590b5d0 = t496;

    // 0xd7ffbe321590b610: add byte ptr [rax], al
    *(uint8_t*)0xd7ffbe321590b5d0 = t497;
    *(uint8_t*)0xd7ffbe321590b5d0 = t497;

    // 0xd7ffbe321590b612: add byte ptr [rax], al
    *(uint8_t*)0xd7ffbe321590b5d0 = t498;
    *(uint8_t*)0xd7ffbe321590b5d0 = t498;

    // 0xd7ffbe321590b614: add byte ptr [rax], al
    *(uint8_t*)0xd7ffbe321590b5d0 = t499;
    *(uint8_t*)0xd7ffbe321590b5d0 = t499;

    // 0xd7ffbe321590b616: add byte ptr [rax], al
    *(uint8_t*)0xd7ffbe321590b5d0 = t500;
    *(uint8_t*)0xd7ffbe321590b5d0 = t500;

    // 0xd7ffbe321590b618: add byte ptr [rax], al
    *(uint8_t*)0xd7ffbe321590b5d0 = t501;
    *(uint8_t*)0xd7ffbe321590b5d0 = t501;

    // 0xd7ffbe321590b61a: add byte ptr [rax], al
    *(uint8_t*)0xd7ffbe321590b5d0 = t502;
    *(uint8_t*)0xd7ffbe321590b5d0 = t502;

    // 0xd7ffbe321590b61c: add byte ptr [rax], al
    *(uint8_t*)0xd7ffbe321590b5d0 = t503;
    *(uint8_t*)0xd7ffbe321590b5d0 = t503;

    // 0xd7ffbe321590b61e: add byte ptr [rax], al
    *(uint8_t*)0xd7ffbe321590b5d0 = t504;
    *(uint8_t*)0xd7ffbe321590b5d0 = t504;

    // 0xd7ffbe321590b620: add byte ptr [rax], al
    *(uint8_t*)0xd7ffbe321590b5d0 = t505;
    *(uint8_t*)0xd7ffbe321590b5d0 = t505;

    // 0xd7ffbe321590b622: add byte ptr [rax], al
    *(uint8_t*)0xd7ffbe321590b5d0 = t506;
    *(uint8_t*)0xd7ffbe321590b5d0 = t506;

    // 0xd7ffbe321590b624: add byte ptr [rax], al
    *(uint8_t*)0xd7ffbe321590b5d0 = t507;
    *(uint8_t*)0xd7ffbe321590b5d0 = t507;
```
