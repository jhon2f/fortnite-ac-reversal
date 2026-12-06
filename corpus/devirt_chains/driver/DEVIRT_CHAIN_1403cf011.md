# Devirtualized pseudocode — chain driver_1403cf011

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403cf011` |
| seed | `0xc972b57508016190` |
| insns_emulated | `3475` |
| expected_insns | `958` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x2029d75bf0630714` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 932 |
| raw mem_writes | 6053 |
| stmts after lifting | 2219 |
| constant-only writes before fold | 1199 |
| constant-only writes after fold  | 1199 |
| byte-stores coalesced | 119 |
| stmts killed by DCE | 682 |
| CSE duplicate RHS avoided | 54 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.96 |

## Final register state (meta.final_regs)

```
   rax = 0x2029d75bf062f422
   rcx = 0xb25999fb9e9866e6
   rdx = 0xf4be3fc0dd5b2530
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x2029d75bf0630716
```

## CSE common sub-expressions

```
    t1 = (v2999 + v2884)
    t2 = (v3025 + v3006)
    t3 = (v2831 - v3089)
    t4 = concat(v3200, v3201, v3202, v3203, v3262, v3263, v3264, v3265)
    t5 = (v3482 - v3480)
    t6 = (v3492 + v3484)
    t7 = (v3511 - v3519)
    t8 = (v3531 + v3523)
    t9 = (v3519 + v3480)
   t10 = (v3549 + v3541)
   t11 = (v3551 + v3559)
   t12 = (v3952 ^ v3950)
   t13 = (v3954 * v3950)
   t14 = (v3965 >> 0x3c)
   t15 = (v3974 >> 0x20)
   t16 = (v3976 >> (zext<64>(extract<7:0>(v3967)) & 0x3f))
   t17 = (v3992 ^ v3990)
   t18 = (v3994 * v3990)
   t19 = (v4005 >> 0x3c)
   t20 = (v4014 >> 0x20)
   t21 = (v4016 >> (zext<64>(extract<7:0>(v4007)) & 0x3f))
   t22 = (v3983 ^ v3961)
   t23 = (v4030 * v3950)
   t24 = (v4023 ^ v4001)
   t25 = (v4041 * v3990)
   t26 = (v4037 ^ v4048)
   t27 = (v4059 ^ v4052)
   t28 = (v4070 ^ v4068)
   t29 = (v4072 * v4068)
   t30 = (v4083 >> 0x3c)
   t31 = (v4092 >> 0x20)
   t32 = (v4094 >> (zext<64>(extract<7:0>(v4085)) & 0x3f))
   t33 = (v4101 ^ v4079)
   t34 = (v4108 * v4068)
   t35 = (v4115 ^ v4048)
   t36 = (v4126 ^ v4119)
   t37 = (v4128 | v4061)
   t38 = concat(extract<63:8>(v4061), ((v4203 == 1) ? 0x1 : 0x0))
   t39 = (v4209 ^ v4207)
   t40 = (v4211 * v4207)
   t41 = (v4222 >> 0x3c)
   t42 = (v4231 >> 0x20)
   t43 = (v4233 >> (zext<64>(extract<7:0>(v4224)) & 0x3f))
   t44 = (v4240 ^ v4218)
   t45 = (v4247 * v4207)
   t46 = concat(0x0, (0x1 & ((v4203 == 1) ? 0x1 : 0x0)))
   t47 = (v4254 ^ v4048)
   t48 = concat(0x0, ((v4280 == 1) ? 0x1 : 0x0))
   t49 = zext<?>(v4287)
   t50 = zext<?>(v4290)
   t51 = (v3467 ^ v4311)
   t52 = (v4313 * v4311)
   t53 = (v4324 >> 0x3c)
   t54 = (v4333 >> 0x20)
   t55 = (v4335 >> (zext<64>(extract<7:0>(v4326)) & 0x3f))
   t56 = (v4342 ^ v4320)
   t57 = (v4349 * v4311)
   t58 = (v4356 ^ v4048)
   t59 = (v4386 - v4378)
   t60 = (v4396 + v4388)
   t61 = (v4398 * v4298)
   t62 = (v4406 + v4378)
   t63 = (v4690 - v4450)
   t64 = (v5092 - v4450)
   t65 = (v5094 - v4717)
   t66 = (v5154 + v5104)
   t67 = (v5326 + v4450)
   t68 = (v5338 - v5330)
   t69 = (v5535 - v4450)
   t70 = (v5537 - v5328)
   t71 = (v5553 - v5361)
   t72 = (v5569 + v5561)
   t73 = (v5330 + v3048)
   t74 = (v5579 + v5361)
   t75 = (v5595 + v5587)
   t76 = (v5641 ^ v5649)
   t77 = (v5658 - v5651)
   t78 = (v5676 - v5685)
   t79 = (v5695 + v5687)
   t80 = (v5709 - v5705)
   t81 = (v5725 + v2884)
   t82 = (v5727 + v5737)
   t83 = (v5763 - v5651)
   t84 = (v5685 + v5705)
   t85 = (v5773 - v5705)
   t86 = (v5826 | v5840)
   t87 = (v5842 * v5717)
   t88 = (v5781 + v5862)
   t89 = (v5789 - v5862)
   t90 = (v5860 - v5862)
   t91 = (v5866 + v5892)
   t92 = (v5882 - v5892)
   t93 = (v5957 ^ v5649)
   t94 = zext<?>(v5983)
   t95 = (v5986 - v5984)
   t96 = (v5996 | v5840)
   t97 = (v5988 * v6000)
   t98 = (v5965 - v5984)
   t99 = (v5984 + v6007)
  t100 = (v6011 - v6007)
  t101 = (v6042 + v6019)
  t102 = (v6067 - v6065)
  t103 = (v6077 | v5998)
  t104 = (v6095 * v6069)
  t105 = (v6106 - v3006)
  t106 = (v6129 * v6000)
  t107 = (v5755 - v6178)
  t108 = (v6188 + v6178)
  t109 = (v6102 + v6065)
  t110 = (v6958 - v6960)
  t111 = (v6960 + v3027)
  t112 = (v6962 + v6951)
  t113 = (v6970 + v6988)
  t114 = (v7013 - v7011)
  t115 = (v7023 + v7011)
  t116 = (v7048 - v7055)
  t117 = (v7065 + v7057)
  t118 = (v7075 + v7055)
  t119 = (v7100 - v7098)
  t120 = (v7126 - v7116)
  t121 = (v7116 + v7138)
  t122 = (v7102 - v7150)
  t123 = (v7158 * v5842)
  t124 = (v7166 + v7142)
  t125 = (v6951 - v7170)
  t126 = (v7186 + v7170)
  t127 = (v7368 + v4360)
  t128 = (v7411 * v4291)
  t129 = (v7405 - v7419)
  t130 = (v7431 + v7423)
  t131 = (v7423 - v7441)
  t132 = (v7455 + v7453)
  t133 = (v7477 + v7469)
  t134 = (v7469 - v7487)
  t135 = (v7499 + v7491)
  t136 = (v7513 + v7419)
  t137 = (v7521 + v7441)
  t138 = (v7537 + v7487)
  t139 = (v7561 + v7553)
  t140 = (v7563 + v6856)
  t141 = (v7745 * v7743)
  t142 = (v7751 >> 0x20)
  t143 = (v7760 >> 0x3c)
  t144 = (v7753 >> (zext<64>(extract<7:0>(v7762)) & 0x3f))
  t145 = (v7769 ^ v7747)
  t146 = (v7776 * v7743)
  t147 = (v7783 ^ v7611)
  t148 = (v7807 * v7787)
  t149 = (v7813 ^ v7611)
  t150 = (v7815 ^ v7809)
  t151 = (v7787 * v7741)
  t152 = (v7833 - v7829)
  t153 = extract<63:56>(v2048)
  t154 = extract<55:48>(v2048)
  t155 = extract<47:40>(v2048)
  t156 = extract<39:32>(v2048)
  t157 = extract<31:24>(v2048)
  t158 = extract<23:16>(v2048)
  t159 = extract<15:8>(v2048)
  t160 = extract<63:56>(v2050)
  t161 = extract<55:48>(v2050)
  t162 = extract<47:40>(v2050)
  t163 = extract<39:32>(v2050)
  t164 = extract<31:24>(v2050)
  t165 = extract<23:16>(v2050)
  t166 = extract<15:8>(v2050)
  t167 = extract<63:56>(v2054)
  t168 = extract<55:48>(v2054)
  t169 = extract<47:40>(v2054)
  t170 = extract<39:32>(v2054)
  t171 = extract<31:24>(v2054)
  t172 = extract<23:16>(v2054)
  t173 = extract<15:8>(v2054)
  t174 = extract<63:56>(v2058)
  t175 = extract<55:48>(v2058)
  t176 = extract<47:40>(v2058)
  t177 = extract<39:32>(v2058)
  t178 = extract<31:24>(v2058)
  t179 = extract<23:16>(v2058)
  t180 = extract<15:8>(v2058)
  t181 = extract<63:56>(v2056)
  t182 = extract<55:48>(v2056)
  t183 = extract<47:40>(v2056)
  t184 = extract<39:32>(v2056)
  t185 = extract<31:24>(v2056)
  t186 = extract<23:16>(v2056)
  t187 = extract<15:8>(v2056)
  t188 = extract<63:56>(v2051)
  t189 = extract<55:48>(v2051)
  t190 = extract<47:40>(v2051)
  t191 = extract<39:32>(v2051)
  t192 = extract<31:24>(v2051)
  t193 = extract<23:16>(v2051)
  t194 = extract<15:8>(v2051)
  t195 = extract<63:56>(v2053)
  t196 = extract<55:48>(v2053)
  t197 = extract<47:40>(v2053)
  t198 = extract<39:32>(v2053)
  t199 = extract<31:24>(v2053)
  t200 = extract<23:16>(v2053)
  t201 = extract<15:8>(v2053)
  t202 = extract<63:56>(v2055)
  t203 = extract<55:48>(v2055)
  t204 = extract<47:40>(v2055)
  t205 = extract<39:32>(v2055)
  t206 = extract<31:24>(v2055)
  t207 = extract<23:16>(v2055)
  t208 = extract<15:8>(v2055)
  t209 = extract<63:56>(v2057)
  t210 = extract<55:48>(v2057)
  t211 = extract<47:40>(v2057)
  t212 = extract<39:32>(v2057)
  t213 = extract<31:24>(v2057)
  t214 = extract<23:16>(v2057)
  t215 = extract<15:8>(v2057)
  t216 = extract<63:56>(v2403)
  t217 = extract<55:48>(v2403)
  t218 = extract<47:40>(v2403)
  t219 = extract<39:32>(v2403)
  t220 = extract<31:24>(v2403)
  t221 = extract<23:16>(v2403)
  t222 = extract<15:8>(v2403)
  t223 = extract<63:56>(v2059)
  t224 = extract<55:48>(v2059)
  t225 = extract<47:40>(v2059)
  t226 = extract<39:32>(v2059)
  t227 = extract<31:24>(v2059)
  t228 = extract<23:16>(v2059)
  t229 = extract<15:8>(v2059)
  t230 = extract<63:56>(v2049)
  t231 = extract<55:48>(v2049)
  t232 = extract<47:40>(v2049)
  t233 = extract<39:32>(v2049)
  t234 = extract<31:24>(v2049)
  t235 = extract<23:16>(v2049)
  t236 = extract<15:8>(v2049)
  t237 = extract<63:56>(v2884)
  t238 = extract<55:48>(v2884)
  t239 = extract<47:40>(v2884)
  t240 = extract<39:32>(v2884)
  t241 = extract<31:24>(v2884)
  t242 = extract<23:16>(v2884)
  t243 = extract<15:8>(v2884)
  t244 = extract<63:56>(v3006)
  t245 = extract<55:48>(v3006)
  t246 = extract<47:40>(v3006)
  t247 = extract<39:32>(v3006)
  t248 = extract<31:24>(v3006)
  t249 = extract<23:16>(v3006)
  t250 = extract<15:8>(v3006)
  t251 = extract<63:56>(v3027)
  t252 = extract<55:48>(v3027)
  t253 = extract<47:40>(v3027)
  t254 = extract<39:32>(v3027)
  t255 = extract<31:24>(v3027)
  t256 = extract<23:16>(v3027)
  t257 = extract<15:8>(v3027)
  t258 = extract<63:56>(v3061)
  t259 = extract<55:48>(v3061)
  t260 = extract<47:40>(v3061)
  t261 = extract<39:32>(v3061)
  t262 = extract<31:24>(v3061)
  t263 = extract<23:16>(v3061)
  t264 = extract<15:8>(v3061)
  t265 = extract<63:56>(v3074)
  t266 = extract<55:48>(v3074)
  t267 = extract<47:40>(v3074)
  t268 = extract<39:32>(v3074)
  t269 = extract<31:24>(v3074)
  t270 = extract<23:16>(v3074)
  t271 = extract<15:8>(v3074)
  t272 = extract<63:56>(v3091)
  t273 = extract<55:48>(v3091)
  t274 = extract<47:40>(v3091)
  t275 = extract<39:32>(v3091)
  t276 = extract<31:24>(v3091)
  t277 = extract<23:16>(v3091)
  t278 = extract<15:8>(v3091)
  t279 = extract<63:56>(v3117)
  t280 = extract<55:48>(v3117)
  t281 = extract<47:40>(v3117)
  t282 = extract<39:32>(v3117)
  t283 = extract<31:24>(v3117)
  t284 = extract<23:16>(v3117)
  t285 = extract<15:8>(v3117)
  t286 = extract<63:56>(v3143)
  t287 = extract<55:48>(v3143)
  t288 = extract<47:40>(v3143)
  t289 = extract<39:32>(v3143)
  t290 = extract<31:24>(v3143)
  t291 = extract<23:16>(v3143)
  t292 = extract<15:8>(v3143)
  t293 = extract<63:56>(v3156)
  t294 = extract<55:48>(v3156)
  t295 = extract<47:40>(v3156)
  t296 = extract<39:32>(v3156)
  t297 = extract<31:24>(v3156)
  t298 = extract<23:16>(v3156)
  t299 = extract<15:8>(v3156)
  t300 = extract<63:56>(v3169)
  t301 = extract<55:48>(v3169)
  t302 = extract<47:40>(v3169)
  t303 = extract<39:32>(v3169)
  t304 = extract<31:24>(v3169)
  t305 = extract<23:16>(v3169)
  t306 = extract<15:8>(v3169)
  t307 = extract<63:56>(v3182)
  t308 = extract<55:48>(v3182)
  t309 = extract<47:40>(v3182)
  t310 = extract<39:32>(v3182)
  t311 = extract<31:24>(v3182)
  t312 = extract<23:16>(v3182)
  t313 = extract<15:8>(v3182)
  t314 = extract<63:56>(v3035)
  t315 = extract<55:48>(v3035)
  t316 = extract<47:40>(v3035)
  t317 = extract<39:32>(v3035)
  t318 = extract<31:24>(v3035)
  t319 = extract<23:16>(v3035)
  t320 = extract<15:8>(v3035)
  t321 = extract<31:0>(v3169)
  t322 = extract<63:56>(v3089)
  t323 = extract<55:48>(v3089)
  t324 = extract<47:40>(v3089)
  t325 = extract<39:32>(v3089)
  t326 = extract<31:24>(v3089)
  t327 = extract<23:16>(v3089)
  t328 = extract<15:8>(v3089)
  t329 = extract<63:56>(v3603)
  t330 = extract<55:48>(v3603)
  t331 = extract<47:40>(v3603)
  t332 = extract<39:32>(v3603)
  t333 = extract<31:24>(v3603)
  t334 = extract<23:16>(v3603)
  t335 = extract<15:8>(v3603)
  t336 = (v4265 - v4272)
  t337 = (0x1 & ((v4203 == 1) ? 0x1 : 0x0))
  t338 = zext<?>(v4286)
  t339 = (extract<31:0>(v4284) & v4287)
  t340 = extract<63:56>(v4291)
  t341 = extract<55:48>(v4291)
  t342 = extract<47:40>(v4291)
  t343 = extract<39:32>(v4291)
  t344 = extract<31:24>(v4290)
  t345 = extract<23:16>(v4290)
  t346 = extract<15:8>(v4290)
  t347 = extract<63:56>(v4360)
  t348 = extract<55:48>(v4360)
  t349 = extract<47:40>(v4360)
  t350 = extract<39:32>(v4360)
  t351 = extract<31:24>(v4360)
  t352 = extract<23:16>(v4360)
  t353 = extract<15:8>(v4360)
  t354 = extract<63:56>(v5609)
  t355 = extract<55:48>(v5609)
  t356 = extract<47:40>(v5609)
  t357 = extract<39:32>(v5609)
  t358 = extract<31:24>(v5609)
  t359 = extract<23:16>(v5609)
  t360 = extract<15:8>(v5609)
  t361 = extract<63:56>(v5842)
  t362 = extract<55:48>(v5842)
  t363 = extract<47:40>(v5842)
  t364 = extract<39:32>(v5842)
  t365 = extract<31:24>(v5842)
  t366 = extract<23:16>(v5842)
  t367 = extract<15:8>(v5842)
  t368 = extract<63:56>(v5927)
  t369 = extract<55:48>(v5927)
  t370 = extract<47:40>(v5927)
  t371 = extract<39:32>(v5927)
  t372 = extract<31:24>(v5927)
  t373 = extract<23:16>(v5927)
  t374 = extract<15:8>(v5927)
  t375 = extract<63:56>(v5965)
  t376 = extract<55:48>(v5965)
  t377 = extract<47:40>(v5965)
  t378 = extract<39:32>(v5965)
  t379 = extract<31:24>(v5965)
  t380 = extract<23:16>(v5965)
  t381 = extract<15:8>(v5965)
  t382 = extract<63:56>(v6046)
  t383 = extract<55:48>(v6046)
  t384 = extract<47:40>(v6046)
  t385 = extract<39:32>(v6046)
  t386 = extract<31:24>(v6046)
  t387 = extract<23:16>(v6046)
  t388 = extract<15:8>(v6046)
  t389 = extract<63:56>(v6108)
  t390 = extract<55:48>(v6108)
  t391 = extract<47:40>(v6108)
  t392 = extract<39:32>(v6108)
  t393 = extract<31:24>(v6108)
  t394 = extract<23:16>(v6108)
  t395 = extract<15:8>(v6108)
  t396 = extract<63:56>(v6151)
  t397 = extract<55:48>(v6151)
  t398 = extract<47:40>(v6151)
  t399 = extract<39:32>(v6151)
  t400 = extract<31:24>(v6151)
  t401 = extract<23:16>(v6151)
  t402 = extract<15:8>(v6151)
  t403 = extract<63:56>(v6192)
  t404 = extract<55:48>(v6192)
  t405 = extract<47:40>(v6192)
  t406 = extract<39:32>(v6192)
  t407 = extract<31:24>(v6192)
  t408 = extract<23:16>(v6192)
  t409 = extract<15:8>(v6192)
  t410 = extract<63:56>(v6211)
  t411 = extract<55:48>(v6211)
  t412 = extract<47:40>(v6211)
  t413 = extract<39:32>(v6211)
  t414 = extract<31:24>(v6211)
  t415 = extract<23:16>(v6211)
  t416 = extract<15:8>(v6211)
  t417 = extract<63:56>(v6397)
  t418 = extract<55:48>(v6397)
  t419 = extract<47:40>(v6397)
  t420 = extract<39:32>(v6397)
  t421 = extract<31:24>(v6397)
  t422 = extract<23:16>(v6397)
  t423 = extract<15:8>(v6397)
  t424 = extract<63:56>(v6856)
  t425 = extract<55:48>(v6856)
  t426 = extract<47:40>(v6856)
  t427 = extract<39:32>(v6856)
  t428 = extract<31:24>(v6856)
  t429 = extract<23:16>(v6856)
  t430 = extract<15:8>(v6856)
  t431 = extract<63:56>(v6869)
  t432 = extract<55:48>(v6869)
  t433 = extract<47:40>(v6869)
  t434 = extract<39:32>(v6869)
  t435 = extract<31:24>(v6869)
  t436 = extract<23:16>(v6869)
  t437 = extract<15:8>(v6869)
  t438 = extract<63:56>(v6882)
  t439 = extract<55:48>(v6882)
  t440 = extract<47:40>(v6882)
  t441 = extract<39:32>(v6882)
  t442 = extract<31:24>(v6882)
  t443 = extract<23:16>(v6882)
  t444 = extract<15:8>(v6882)
  t445 = extract<63:56>(v6895)
  t446 = extract<55:48>(v6895)
  t447 = extract<47:40>(v6895)
  t448 = extract<39:32>(v6895)
  t449 = extract<31:24>(v6895)
  t450 = extract<23:16>(v6895)
  t451 = extract<15:8>(v6895)
  t452 = extract<63:56>(v6908)
  t453 = extract<55:48>(v6908)
  t454 = extract<47:40>(v6908)
  t455 = extract<39:32>(v6908)
  t456 = extract<31:24>(v6908)
  t457 = extract<23:16>(v6908)
  t458 = extract<15:8>(v6908)
  t459 = extract<63:56>(v6992)
  t460 = extract<55:48>(v6992)
  t461 = extract<47:40>(v6992)
  t462 = extract<39:32>(v6992)
  t463 = extract<31:24>(v6992)
  t464 = extract<23:16>(v6992)
  t465 = extract<15:8>(v6992)
  t466 = extract<63:56>(v7027)
  t467 = extract<55:48>(v7027)
  t468 = extract<47:40>(v7027)
  t469 = extract<39:32>(v7027)
  t470 = extract<31:24>(v7027)
  t471 = extract<23:16>(v7027)
  t472 = extract<15:8>(v7027)
  t473 = extract<63:56>(v7079)
  t474 = extract<55:48>(v7079)
  t475 = extract<47:40>(v7079)
  t476 = extract<39:32>(v7079)
  t477 = extract<31:24>(v7079)
  t478 = extract<23:16>(v7079)
  t479 = extract<15:8>(v7079)
  t480 = extract<63:56>(v7190)
  t481 = extract<55:48>(v7190)
  t482 = extract<47:40>(v7190)
  t483 = extract<39:32>(v7190)
  t484 = extract<31:24>(v7190)
  t485 = extract<23:16>(v7190)
  t486 = extract<15:8>(v7190)
  t487 = extract<63:56>(v7376)
  t488 = extract<55:48>(v7376)
  t489 = extract<47:40>(v7376)
  t490 = extract<39:32>(v7376)
  t491 = extract<31:24>(v7376)
  t492 = extract<23:16>(v7376)
  t493 = extract<15:8>(v7376)
  t494 = extract<63:56>(v7617)
  t495 = extract<55:48>(v7617)
  t496 = extract<47:40>(v7617)
  t497 = extract<39:32>(v7617)
  t498 = extract<31:24>(v7617)
  t499 = extract<23:16>(v7617)
  t500 = extract<15:8>(v7617)
  t501 = extract<63:56>(v7625)
  t502 = extract<55:48>(v7625)
  t503 = extract<47:40>(v7625)
  t504 = extract<39:32>(v7625)
  t505 = extract<31:24>(v7625)
  t506 = extract<23:16>(v7625)
  t507 = extract<15:8>(v7625)
  t508 = extract<63:56>(v7657)
  t509 = extract<55:48>(v7657)
  t510 = extract<47:40>(v7657)
  t511 = extract<39:32>(v7657)
  t512 = extract<31:24>(v7657)
  t513 = extract<23:16>(v7657)
  t514 = extract<15:8>(v7657)
  t515 = extract<63:56>(v7655)
  t516 = extract<55:48>(v7655)
  t517 = extract<47:40>(v7655)
  t518 = extract<39:32>(v7655)
  t519 = extract<31:24>(v7655)
  t520 = extract<23:16>(v7655)
  t521 = extract<15:8>(v7655)
  t522 = extract<63:56>(v7661)
  t523 = extract<55:48>(v7661)
  t524 = extract<47:40>(v7661)
  t525 = extract<39:32>(v7661)
  t526 = extract<31:24>(v7661)
  t527 = extract<23:16>(v7661)
  t528 = extract<15:8>(v7661)
  t529 = extract<7:0>(v7835)
  t530 = (0x2 * extract<7:0>(v7835))
  t531 = (0x3 * extract<7:0>(v7835))
  t532 = (0x4 * extract<7:0>(v7835))
  t533 = (0x5 * extract<7:0>(v7835))
  t534 = (0x6 * extract<7:0>(v7835))
  t535 = (0x7 * extract<7:0>(v7835))
  t536 = (0x8 * extract<7:0>(v7835))
  t537 = (0x9 * extract<7:0>(v7835))
  t538 = (0xa * extract<7:0>(v7835))
  t539 = (0xb * extract<7:0>(v7835))
  t540 = (0xc * extract<7:0>(v7835))
  t541 = (0xd * extract<7:0>(v7835))
  t542 = (0xe * extract<7:0>(v7835))
  t543 = (0xf * extract<7:0>(v7835))
  t544 = (0x10 * extract<7:0>(v7835))
  t545 = (0x11 * extract<7:0>(v7835))
  t546 = (0x12 * extract<7:0>(v7835))
  t547 = (0x13 * extract<7:0>(v7835))
  t548 = (0x14 * extract<7:0>(v7835))
  t549 = (0x15 * extract<7:0>(v7835))
  t550 = (0x16 * extract<7:0>(v7835))
  t551 = (0x17 * extract<7:0>(v7835))
  t552 = (0x18 * extract<7:0>(v7835))
  t553 = (0x19 * extract<7:0>(v7835))
  t554 = (0x1a * extract<7:0>(v7835))
  t555 = (0x1b * extract<7:0>(v7835))
  t556 = (0x1c * extract<7:0>(v7835))
  t557 = (0x1d * extract<7:0>(v7835))
  t558 = (0x1e * extract<7:0>(v7835))
  t559 = (0x1f * extract<7:0>(v7835))
  t560 = (0x20 * extract<7:0>(v7835))
  t561 = (0x21 * extract<7:0>(v7835))
  t562 = (0x22 * extract<7:0>(v7835))
  t563 = (0x23 * extract<7:0>(v7835))
  t564 = (0x24 * extract<7:0>(v7835))
  t565 = (0x25 * extract<7:0>(v7835))
  t566 = (0x26 * extract<7:0>(v7835))
  t567 = (0x27 * extract<7:0>(v7835))
  t568 = (0x28 * extract<7:0>(v7835))
  t569 = (0x29 * extract<7:0>(v7835))
  t570 = (0x2a * extract<7:0>(v7835))
  t571 = (0x2b * extract<7:0>(v7835))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14197f6fb: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140a85426: mov rbp, rsp
    rbp = v2796;

    // 0x140a85430: mov r13, qword ptr [r12 + 0xa8]
    r13 = v2315;

    // 0x140a85438: mov r14, qword ptr [r12 + 0x1a8]
    r14 = v2757;

    // 0x140a85454: mov r9, rdx
    r9 = v2831;

    // 0x140a8545a: mov rax, r9
    rax = v2835;

    // 0x140a8547f: mov rcx, rax
    rcx = v2880;

    // 0x140a85482: mov rax, qword ptr [r12 + 0x120]
    rax = v2057;

    // 0x140a854be: or r11, rcx
    r11 = v2882;

    // 0x140a854c1: mov r8, rcx
    r8 = v2882;

    // 0x140a854c8: imul rsi, r11
    rsi = v2855;

    // 0x140a854df: add rcx, rax
    rcx = t1;

    // 0x140a854f0: add rax, rcx
    rax = t2;

    // 0x140a854f3: mov r15, rax
    r15 = v3027;

    // 0x140a854fd: mov rsi, qword ptr [r12]
    rsi = v2710;

    // 0x140a85508: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x140a85511: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x140a8551f: mov rcx, qword ptr [r12 + 0x50]
    rcx = v2054;

    // 0x140a85524: mov rax, qword ptr [r12 + 0x88]
    rax = v2058;

    // 0x140a85533: mov rax, qword ptr [r12 + 0xc0]
    rax = v2390;

    // 0x140a85542: mov rax, qword ptr [r12 + 0xe8]
    rax = v2051;

    // 0x140a8554e: mov rax, qword ptr [r12 + 0xf0]
    rax = v2406;

    // 0x140a8555a: mov rax, qword ptr [r12 + 0x100]
    rax = v2055;

    // 0x140a85566: mov rax, qword ptr [r12 + 0x150]
    rax = v2403;

    // 0x140a85575: mov rax, qword ptr [r12 + 0x158]
    rax = v2059;

    // 0x140a85584: mov rsi, qword ptr [r12 + 0x170]
    rsi = v2049;

    // 0x140a85593: mov rsi, qword ptr [r12 + 0x1a0]
    rsi = v2742;

    // 0x140a855b6: mov rbx, r9
    rbx = v2835;

    // 0x140a855c9: imul r15, r11
    r15 = v3231;

    // 0x140a855e4: sub rdx, rcx
    rdx = t3;

    // 0x140a855e7: imul rdx, r11
    rdx = v3279;

    // 0x140a85615: mov r11, qword ptr [rbp - 8]
    r11 = v2914;

    // 0x140a85619: imul rax, r11
    rax = v3319;

    // 0x140a85630: imul rdi, r8
    rdi = v3351;

    // 0x140a8566e: imul rbx, r8
    rbx = v3409;

    // 0x140a85680: mov rdx, qword ptr [rdx + rcx]
    rdx = t4;

    // 0x140a85691: mov rax, qword ptr [rbp - 0xa8]
    rax = v3104;

    // 0x140a8569c: mov r9, rdx
    r9 = v3467;

    // 0x140a8569f: sub r9, rdi
    r9 = t5;

    // 0x140a856ac: add rbx, r9
    rbx = t6;

    // 0x140a856bf: imul rbx, r11
    rbx = v3494;

    // 0x140a856c3: sub r9, rbx
    r9 = t7;

    // 0x140a856d0: add r15, r9
    r15 = t8;

    // 0x140a856d3: add rbx, rdi
    rbx = t9;

    // 0x140a856e0: add rax, rbx
    rax = t10;

    // 0x140a856e3: imul r15, r8
    r15 = v3533;

    // 0x140a856f1: mov r9, r10
    r9 = v3087;

    // 0x140a856fb: mov rcx, r9
    rcx = v3574;

    // 0x140a85702: mov rbx, r9
    rbx = v3574;

    // 0x140a8570c: add rax, r15
    rax = t11;

    // 0x140a85727: mov r9, r10
    r9 = v3087;

    // 0x140a85731: mov rcx, r9
    rcx = v3644;

    // 0x140a85738: mov r15, r9
    r15 = v3644;

    // 0x140a8576a: mov r12, r10
    r12 = v3087;

    // 0x140a85774: mov rcx, r12
    rcx = v3723;

    // 0x140a8577b: mov rdi, r12
    rdi = v3723;

    // 0x140a85799: mov r12, r10
    r12 = v3087;

    // 0x140a857a3: mov rcx, r12
    rcx = v3781;

    // 0x140a857aa: mov r13, r12
    r13 = v3781;

    // 0x140a857f2: mov rcx, r10
    rcx = v3871;

    // 0x140a857f9: mov r12, r10
    r12 = v3871;

    // 0x140a85835: mov r15, rdx
    r15 = v3467;

    // 0x140a85838: xor r15, rdi
    r15 = t12;

    // 0x140a8583b: imul r15, rdi
    r15 = t13;

    // 0x140a8583f: mov rcx, r15
    rcx = v3961;

    // 0x140a85842: shr rcx, 0x3c
    rcx = t14;

    // 0x140a85846: mov rbx, r15
    rbx = v3961;

    // 0x140a85849: shr rbx, 0x20
    rbx = t15;

    // 0x140a8584d: shr rbx, cl
    rbx = t16;

    // 0x140a8585a: mov r13, rdx
    r13 = v3467;

    // 0x140a8585d: xor r13, r12
    r13 = t17;

    // 0x140a85860: imul r13, r12
    r13 = t18;

    // 0x140a85864: mov rcx, r13
    rcx = v4001;

    // 0x140a85867: shr rcx, 0x3c
    rcx = t19;

    // 0x140a8586b: mov r10, r13
    r10 = v4001;

    // 0x140a8586e: shr r10, 0x20
    r10 = t20;

    // 0x140a85872: shr r10, cl
    r10 = t21;

    // 0x140a85875: xor rbx, r15
    rbx = t22;

    // 0x140a85878: imul rbx, rdi
    rbx = t23;

    // 0x140a8587c: xor r10, r13
    r10 = t24;

    // 0x140a8587f: imul r10, r12
    r10 = t25;

    // 0x140a85883: xor rbx, r10
    rbx = t26;

    // 0x140a85890: xor rdi, rbx
    rdi = t27;

    // 0x140a8589d: mov r15, rdx
    r15 = v3467;

    // 0x140a858a0: xor r15, rbx
    r15 = t28;

    // 0x140a858a3: imul r15, rbx
    r15 = t29;

    // 0x140a858a7: mov rcx, r15
    rcx = v4079;

    // 0x140a858aa: shr rcx, 0x3c
    rcx = t30;

    // 0x140a858ae: mov r12, r15
    r12 = v4079;

    // 0x140a858b1: shr r12, 0x20
    r12 = t31;

    // 0x140a858b5: shr r12, cl
    r12 = t32;

    // 0x140a858b8: xor r12, r15
    r12 = t33;

    // 0x140a858bb: imul r12, rbx
    r12 = t34;

    // 0x140a858bf: xor r12, r10
    r12 = t35;

    // 0x140a858cc: xor rcx, r12
    rcx = t36;

    // 0x140a858d3: mov r11, r14
    r11 = v2820;

    // 0x140a858e1: mov r8, qword ptr [rbp - 8]
    r8 = v2914;

    // 0x140a858f9: sub rbx, r9
    rbx = v4176;

    // 0x140a85903: imul rbx, rax
    rbx = v4186;

    // 0x140a85907: or rcx, rdi
    rcx = t37;

    // 0x140a8590a: sete dil
    rdi = t38;

    // 0x140a85918: mov r12, rdx
    r12 = v3467;

    // 0x140a8591b: xor r12, r15
    r12 = t39;

    // 0x140a8591e: imul r12, r15
    r12 = t40;

    // 0x140a85922: mov rcx, r12
    rcx = v4218;

    // 0x140a85925: shr rcx, 0x3c
    rcx = t41;

    // 0x140a85929: mov r13, r12
    r13 = v4218;

    // 0x140a8592c: shr r13, 0x20
    r13 = t42;

    // 0x140a85930: shr r13, cl
    r13 = t43;

    // 0x140a85933: xor r13, r12
    r13 = t44;

    // 0x140a85936: imul r13, r15
    r13 = t45;

    // 0x140a8593a: and r8b, dil
    r8 = t46;

    // 0x140a8593d: xor r13, r10
    r13 = t47;

    // 0x140a85952: sete al
    rax = t48;

    // 0x140a85955: movzx ecx, r8b
    rcx = t49;

    // 0x140a85959: and eax, ecx
    rax = t50;

    // 0x140a8595b: mov r8, rax
    r8 = v4291;

    // 0x140a8596c: xor rdx, rdi
    rdx = t51;

    // 0x140a8596f: imul rdx, rdi
    rdx = t52;

    // 0x140a85973: mov rcx, rdx
    rcx = v4320;

    // 0x140a85976: shr rcx, 0x3c
    rcx = t53;

    // 0x140a8597a: mov rax, rdx
    rax = v4320;

    // 0x140a8597d: shr rax, 0x20
    rax = t54;

    // 0x140a85981: shr rax, cl
    rax = t55;

    // 0x140a85984: xor rax, rdx
    rax = t56;

    // 0x140a85987: imul rax, rdi
    rax = t57;

    // 0x140a8598b: xor rax, r10
    rax = t58;

    // 0x140a85995: add rbx, r9
    rbx = v4194;

    // 0x140a85998: mov rcx, rax
    rcx = v4360;

    // 0x140a8599b: sub rcx, rbx
    rcx = t59;

    // 0x140a859a8: add rdx, rcx
    rdx = t60;

    // 0x140a859ab: imul rdx, r8
    rdx = t61;

    // 0x140a859b9: mov r9, rsi
    r9 = v3195;

    // 0x140a859c3: mov rcx, r9
    rcx = v4421;

    // 0x140a859ca: mov r8, r9
    r8 = v4421;

    // 0x140a859d1: shr r8, cl
    r8 = v4436;

    // 0x140a859d4: add rdx, rbx
    rdx = t62;

    // 0x140a859e8: mov r10, rsi
    r10 = v3195;

    // 0x140a859f2: mov rcx, r10
    rcx = v4480;

    // 0x140a859f9: mov r9, r10
    r9 = v4480;

    // 0x140a85a24: mov rbx, rsi
    rbx = v3195;

    // 0x140a85a2e: mov rcx, rbx
    rcx = v4547;

    // 0x140a85a35: mov r8, rbx
    r8 = v4547;

    // 0x140a85a53: mov rbx, rsi
    rbx = v3195;

    // 0x140a85a5d: mov rcx, rbx
    rcx = v4605;

    // 0x140a85a64: mov r15, rbx
    r15 = v4605;

    // 0x140a85a95: mov r14, qword ptr [rbp - 0x10]
    r14 = v2882;

    // 0x140a85a9c: mov r8, r11
    r8 = v4139;

    // 0x140a85aac: sub r10, rdx
    r10 = t63;

    // 0x140a85ab6: imul r10, rax
    r10 = v4692;

    // 0x140a85aba: mov r11, r10
    r11 = v4713;

    // 0x140a85acd: mov rdi, rsi
    rdi = v3195;

    // 0x140a85ad7: mov rcx, rdi
    rcx = v4739;

    // 0x140a85ade: mov r10, rdi
    r10 = v4739;

    // 0x140a85af5: mov r13, rsi
    r13 = v3195;

    // 0x140a85aff: mov rcx, r13
    rcx = v4786;

    // 0x140a85b06: mov rdi, r13
    rdi = v4786;

    // 0x140a85b28: mov r12, rsi
    r12 = v3195;

    // 0x140a85b32: mov rcx, r12
    rcx = v4848;

    // 0x140a85b39: mov r13, r12
    r13 = v4848;

    // 0x140a85b74: mov r12, rsi
    r12 = v3195;

    // 0x140a85b7e: mov rcx, r12
    rcx = v4931;

    // 0x140a85b85: mov r13, r12
    r13 = v4931;

    // 0x140a85bc1: mov rcx, rsi
    rcx = v5012;

    // 0x140a85bc8: mov rax, rsi
    rax = v5012;

    // 0x140a85bd9: mov r15, rcx
    r15 = v5043;

    // 0x140a85bf1: mov rdi, rax
    rdi = v5074;

    // 0x140a85bf4: sub rdi, rdx
    rdi = t64;

    // 0x140a85bf7: mov r12, r11
    r12 = v4717;

    // 0x140a85bfa: sub rdi, r11
    rdi = t65;

    // 0x140a85c07: mov r14, qword ptr [rbp - 0x28]
    r14 = v3130;

    // 0x140a85c0b: mov r10, r14
    r10 = v5114;

    // 0x140a85c0e: xor r10, r9
    r10 = v5112;

    // 0x140a85c15: mov rcx, r10
    rcx = v5125;

    // 0x140a85c1c: mov rsi, r10
    rsi = v5125;

    // 0x140a85c30: add rax, rdi
    rax = t66;

    // 0x140a85c44: mov r9, r14
    r9 = v5114;

    // 0x140a85c47: xor r9, rdi
    r9 = v5175;

    // 0x140a85c4e: mov rcx, r9
    rcx = v5186;

    // 0x140a85c55: mov rbx, r9
    rbx = v5186;

    // 0x140a85c80: mov r9, r14
    r9 = v5114;

    // 0x140a85c83: mov r13, r14
    r13 = v5114;

    // 0x140a85c86: xor r9, rdi
    r9 = v5242;

    // 0x140a85c8d: mov rcx, r9
    rcx = v5255;

    // 0x140a85c94: mov rbx, r9
    rbx = v5255;

    // 0x140a85cbc: mov r11, qword ptr [rbp - 0x18]
    r11 = v3380;

    // 0x140a85cc3: lea rdi, [r12 + rax]
    rdi = v5102;

    // 0x140a85cc7: mov r14, r12
    r14 = v5102;

    // 0x140a85cca: add rdi, rdx
    rdi = t67;

    // 0x140a85cd7: sub r9, rdi
    r9 = t68;

    // 0x140a85ce1: imul r9, rbx
    r9 = v5340;

    // 0x140a85cf5: mov r15, r13
    r15 = v5246;

    // 0x140a85cf8: xor r15, r10
    r15 = v5374;

    // 0x140a85cff: mov rcx, r15
    rcx = v5385;

    // 0x140a85d06: mov r12, r15
    r12 = v5385;

    // 0x140a85d3a: mov r15, r10
    r15 = v5455;

    // 0x140a85d47: mov r11, r13
    r11 = v5246;

    // 0x140a85d4a: mov r12, r13
    r12 = v5246;

    // 0x140a85d4d: xor r11, r10
    r11 = v5464;

    // 0x140a85d54: mov rcx, r11
    rcx = v5477;

    // 0x140a85d5b: mov rbx, r11
    rbx = v5477;

    // 0x140a85d73: mov rcx, rbx
    rcx = v5517;

    // 0x140a85d76: sub rcx, rdx
    rcx = t69;

    // 0x140a85d79: sub rcx, r14
    rcx = t70;

    // 0x140a85d7c: sub rcx, rax
    rcx = v5545;

    // 0x140a85d7f: sub rcx, r9
    rcx = t71;

    // 0x140a85d8c: add rax, rcx
    rax = t72;

    // 0x140a85d8f: add rdi, qword ptr [rbp - 0xb0]
    rdi = t73;

    // 0x140a85d96: add rdi, r9
    rdi = t74;

    // 0x140a85da3: add rcx, rdi
    rcx = t75;

    // 0x140a85daa: add rcx, rax
    rcx = v5597;

    // 0x140a85dbe: mov rdi, r8
    rdi = v4681;

    // 0x140a85dd1: mov r8, qword ptr [rbp - 0x30]
    r8 = v3143;

    // 0x140a85dd5: xor rdx, r8
    rdx = t76;

    // 0x140a85dd8: mov r9, qword ptr [rbp - 0x60]
    r9 = v3061;

    // 0x140a85ddc: sub r9, rdx
    r9 = t77;

    // 0x140a85ddf: mov rsi, r9
    rsi = v5660;

    // 0x140a85df7: mov r10, rdi
    r10 = v5630;

    // 0x140a85dfa: lea rax, [rsi + rdx]
    rax = v5651;

    // 0x140a85dfe: sub rcx, rax
    rcx = t78;

    // 0x140a85e0b: add rdi, rcx
    rdi = t79;

    // 0x140a85e0e: imul rdi, qword ptr [rbp - 0x88]
    rdi = v5697;

    // 0x140a85e16: sub r9, rsi
    r9 = v5660;

    // 0x140a85e19: sub r9, rdi
    r9 = t80;

    // 0x140a85e26: add r11, qword ptr [rbp - 0x38]
    r11 = t81;

    // 0x140a85e3e: add r11, rcx
    r11 = t82;

    // 0x140a85e41: mov rcx, r11
    rcx = v5755;

    // 0x140a85e44: sub rcx, rdx
    rcx = t83;

    // 0x140a85e47: sub rcx, rsi
    rcx = v5765;

    // 0x140a85e4a: add rax, rdi
    rax = t84;

    // 0x140a85e4d: sub rcx, rdi
    rcx = t85;

    // 0x140a85e5d: or r13, qword ptr [rbp - 0x40]
    r13 = v2944;

    // 0x140a85e61: mov rdx, qword ptr [rbp - 0x70]
    rdx = v5043;

    // 0x140a85e65: or rdx, qword ptr [rbp - 8]
    rdx = v4700;

    // 0x140a85e69: or r13, rdx
    r13 = v5826;

    // 0x140a85e6c: mov rdi, qword ptr [rbp - 0x78]
    rdi = v4291;

    // 0x140a85e70: or rdx, rdi
    rdx = t86;

    // 0x140a85e77: mov rsi, r9
    rsi = v5717;

    // 0x140a85e7a: imul rdx, r9
    rdx = t87;

    // 0x140a85e7e: add rax, rdx
    rax = t88;

    // 0x140a85e81: sub rcx, rdx
    rcx = t89;

    // 0x140a85e84: sub rsi, rdx
    rsi = t90;

    // 0x140a85e87: mov r9, qword ptr [rbp - 0x10]
    r9 = v5348;

    // 0x140a85e8b: imul rcx, r9
    rcx = v5874;

    // 0x140a85e8f: add rax, rcx
    rax = t91;

    // 0x140a85e92: sub rsi, rcx
    rsi = t92;

    // 0x140a85ea0: add rsi, rax
    rsi = v5896;

    // 0x140a85ec1: xor r10, r8
    r10 = t93;

    // 0x140a85ec8: mov eax, dword ptr [rbp - 0xa0]
    rax = t94;

    // 0x140a85ece: mov rdx, qword ptr [rbp - 0x48]
    rdx = v3074;

    // 0x140a85ed2: sub rdx, rax
    rdx = t95;

    // 0x140a85ed5: mov rsi, r13
    rsi = v5833;

    // 0x140a85ed8: mov rcx, rdi
    rcx = v5840;

    // 0x140a85edb: or rsi, rdi
    rsi = t96;

    // 0x140a85ede: imul rdx, rsi
    rdx = t97;

    // 0x140a85ee2: sub r10, rax
    r10 = t98;

    // 0x140a85ee5: add rax, rdx
    rax = t99;

    // 0x140a85ee8: sub r10, rdx
    r10 = t100;

    // 0x140a85eeb: or r15, r9
    r15 = v5890;

    // 0x140a85eee: imul r10, r15
    r10 = v6027;

    // 0x140a85ef2: add r10, rax
    r10 = t101;

    // 0x140a85ef9: mov rdi, qword ptr [rbp - 0x98]
    rdi = v3091;

    // 0x140a85f00: mov rax, qword ptr [rbp - 0x50]
    rax = v3117;

    // 0x140a85f04: sub rax, rdi
    rax = t102;

    // 0x140a85f07: or r13, r15
    r13 = v5833;

    // 0x140a85f0e: or r13, rcx
    r13 = t103;

    // 0x140a85f11: imul r13, rax
    r13 = t104;

    // 0x140a85f1f: sub rcx, qword ptr [rbp - 0x58]
    rcx = t105;

    // 0x140a85f27: mov rax, r12
    rax = v5468;

    // 0x140a85f2a: lea r9, [rcx + r12]
    r9 = v6108;

    // 0x140a85f2e: mov rcx, r12
    rcx = v5468;

    // 0x140a85f3f: mov r8, rax
    r8 = v6133;

    // 0x140a85f45: mov rbx, rax
    rbx = v6144;

    // 0x140a85f48: imul r9, rsi
    r9 = t106;

    // 0x140a85f57: add rsi, rdx
    rsi = v6145;

    // 0x140a85f5a: mov rax, qword ptr [rbp - 0x80]
    rax = v3089;

    // 0x140a85f5e: sub r11, rax
    r11 = t107;

    // 0x140a85f61: imul r11, r15
    r11 = v6180;

    // 0x140a85f65: add r11, rax
    r11 = t108;

    // 0x140a85f6c: add r13, rdi
    r13 = t109;

    // 0x140a85f8d: mov rax, rcx
    rax = v6232;

    // 0x140a85f93: mov r9, rax
    r9 = v6243;

    // 0x140a85f96: add r9, rbx
    r9 = v6149;

    // 0x140a85f9c: mov rsi, rdx
    rsi = v6258;

    // 0x140a85fd0: mov rax, r9
    rax = v6250;

    // 0x140a85fd7: mov rdx, r9
    rdx = v6250;

    // 0x140a85fff: mov rdi, qword ptr [rbp - 0xf8]
    rdi = v3448;

    // 0x140a86006: mov r8, qword ptr [rbp - 0xe8]
    r8 = v3603;

    // 0x140a86030: mov r8, r9
    r8 = v6250;

    // 0x140a8604a: mov r12, r9
    r12 = v6250;

    // 0x140a860ce: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v6258;

    // 0x140a860d5: mov r15, rcx
    r15 = v6710;

    // 0x140a860dd: mov rax, qword ptr [rbp - 0x20]
    rax = v5797;

    // 0x140a86129: mov r12, qword ptr [rbp - 0x100]
    r12 = v2673;

    // 0x140a86130: mov r11, qword ptr [rbp - 0xd8]
    r11 = v5609;

    // 0x140a8613b: mov rdi, qword ptr [rbp - 0x60]
    rdi = v5927;

    // 0x140a86144: mov rsi, qword ptr [rbp - 0x48]
    rsi = v6046;

    // 0x140a8614d: mov rsi, qword ptr [rbp - 0x28]
    rsi = v6192;

    // 0x140a86156: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v6211;

    // 0x140a86175: btr r10, 0x3f
    r10 = v6703;

    // 0x140a8617d: mov rax, qword ptr [rbp - 0x58]
    rax = v6108;

    // 0x140a86181: mov rcx, qword ptr [rbp - 0x50]
    rcx = v6151;

    // 0x140a86185: sub rax, rcx
    rax = t110;

    // 0x140a86188: add rcx, qword ptr [rbp - 0x108]
    rcx = t111;

    // 0x140a8618f: add rax, r10
    rax = t112;

    // 0x140a86192: mov r9, qword ptr [rbp - 0x30]
    r9 = v6035;

    // 0x140a86196: imul rax, r9
    rax = v6978;

    // 0x140a8619a: add rcx, rax
    rcx = t113;

    // 0x140a861a5: mov rax, qword ptr [rbp - 0x110]
    rax = v3156;

    // 0x140a861ac: mov rcx, qword ptr [rbp - 0x38]
    rcx = v5965;

    // 0x140a861b0: sub rcx, rax
    rcx = t114;

    // 0x140a861b3: imul rcx, r9
    rcx = v7015;

    // 0x140a861b7: add rcx, rax
    rcx = t115;

    // 0x140a861d3: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v3169;

    // 0x140a861da: sub rax, rdx
    rax = t116;

    // 0x140a861e7: add rcx, rax
    rcx = t117;

    // 0x140a861ea: imul rcx, r9
    rcx = v7067;

    // 0x140a861ee: add rcx, rdx
    rcx = t118;

    // 0x140a861f9: mov rax, qword ptr [rbp - 0x80]
    rax = v3089;

    // 0x140a861fd: mov rcx, qword ptr [rbp - 0x118]
    rcx = v3182;

    // 0x140a86204: sub rcx, rax
    rcx = t119;

    // 0x140a86207: mov rdx, qword ptr [rbp - 0x90]
    rdx = v3932;

    // 0x140a86212: add rax, rdx
    rax = v7098;

    // 0x140a86215: mov rdi, rdx
    rdi = v7112;

    // 0x140a86218: mov rdx, qword ptr [rbp - 0x98]
    rdx = v3091;

    // 0x140a8621f: sub rdx, rax
    rdx = t120;

    // 0x140a86222: mov r8, qword ptr [rbp - 0x88]
    r8 = v4158;

    // 0x140a86229: imul rdx, r8
    rdx = v7128;

    // 0x140a8622d: add rax, rdx
    rax = t121;

    // 0x140a86230: add rdx, rdi
    rdx = v7138;

    // 0x140a86233: sub rcx, rdx
    rcx = t122;

    // 0x140a86236: imul rcx, qword ptr [rbp - 0x40]
    rcx = t123;

    // 0x140a8623b: add rcx, rax
    rcx = t124;

    // 0x140a8623e: sub r10, rcx
    r10 = t125;

    // 0x140a86241: imul r10, r9
    r10 = v7178;

    // 0x140a86245: add r10, rcx
    r10 = t126;

    // 0x140a8625a: mov rdi, qword ptr [rbp - 0x70]
    rdi = v5043;

    // 0x140a8626c: add rcx, rax
    rcx = v7217;

    // 0x140a86287: add rdx, rax
    rdx = v7233;

    // 0x140a8628a: mov r10, qword ptr [rbp - 0xd0]
    r10 = v5462;

    // 0x140a86295: add rdx, rcx
    rdx = v7235;

    // 0x140a862aa: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v3048;

    // 0x140a862bf: mov rdx, qword ptr [rbp - 0x18]
    rdx = v5517;

    // 0x140a862c6: sub rdx, rax
    rdx = v7294;

    // 0x140a862e0: add rdx, rax
    rdx = v7320;

    // 0x140a862e7: add rdx, rcx
    rdx = v7322;

    // 0x140a86311: add rax, qword ptr [rbp - 0xf0]
    rax = t127;

    // 0x140a8632a: mov rsi, r8
    rsi = v7136;

    // 0x140a8632d: imul rax, r8
    rax = v7395;

    // 0x140a8633b: imul rsi, rcx
    rsi = v7403;

    // 0x140a8634c: imul rcx, qword ptr [rbp - 0x78]
    rcx = t128;

    // 0x140a86351: sub rsi, rcx
    rsi = t129;

    // 0x140a8635e: add rdx, rsi
    rdx = t130;

    // 0x140a86361: imul rdx, qword ptr [rbp - 8]
    rdx = v7433;

    // 0x140a86366: sub rsi, rdx
    rsi = t131;

    // 0x140a86369: mov r9, rsi
    r9 = v7445;

    // 0x140a86376: add rsi, r9
    rsi = t132;

    // 0x140a8637d: sub r9, rsi
    r9 = v7453;

    // 0x140a8638a: add rdi, r9
    rdi = t133;

    // 0x140a8638d: imul rdi, qword ptr [rbp - 0x10]
    rdi = v7479;

    // 0x140a86392: sub r9, rdi
    r9 = t134;

    // 0x140a8639f: add r8, r9
    r8 = t135;

    // 0x140a863ad: add rax, rcx
    rax = t136;

    // 0x140a863b0: add rax, rdx
    rax = t137;

    // 0x140a863b3: add rax, rsi
    rax = v7529;

    // 0x140a863b6: add rax, rdi
    rax = t138;

    // 0x140a863b9: add rax, r8
    rax = v7545;

    // 0x140a863c6: add rcx, rax
    rcx = t139;

    // 0x140a863c9: add rcx, r11
    rcx = t140;

    // 0x140a863d3: pop rbp
    rbp = v2057;

    // 0x1403ed81c: mov rsp, r12
    rsp = v6854;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6869;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6882;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v6895;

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
    r9 = v6908;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v6992;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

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
    rbx = v7027;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v7079;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7190;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140172625: mov rsi, rcx
    rsi = v7605;

    // 0x140172632: movabs r9, 0xff51afd7ed558ccd
    r9 = 0xff51afd7ed558ccd;

    // 0x14017263c: mov r10, r8
    r10 = v7611;

    // 0x14017263f: imul r10, r9
    r10 = t141;

    // 0x140172643: mov rbx, r10
    rbx = v7747;

    // 0x140172646: shr rbx, 0x20
    rbx = t142;

    // 0x14017264a: mov rcx, r10
    rcx = v7747;

    // 0x14017264d: shr rcx, 0x3c
    rcx = t143;

    // 0x140172651: shr rbx, cl
    rbx = t144;

    // 0x140172654: xor rbx, r10
    rbx = t145;

    // 0x140172657: imul rbx, r9
    rbx = t146;

    // 0x14017265b: xor rbx, r8
    rbx = t147;

    // 0x140172661: mov r14, qword ptr gs:[0x188]
    r14 = 0x0;

    // 0x140172674: imul rcx, rbx
    rcx = t148;

    // 0x140172682: xor rdi, r8
    rdi = t149;

    // 0x140172685: xor rdi, rcx
    rdi = t150;

    // 0x140172688: imul rbx, rax
    rbx = t151;

    // 0x140172693: sub rax, rbx
    rax = t152;

    // 0x140172696: mov rcx, rdi
    rcx = v7822;

    // 0x140172699: call rax
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t153;
    *(uint8_t*)0x7fff001fee4e = t154;
    *(uint8_t*)0x7fff001fee4d = t155;
    *(uint8_t*)0x7fff001fee4c = t156;
    *(uint8_t*)0x7fff001fee4b = t157;
    *(uint8_t*)0x7fff001fee4a = t158;
    *(uint8_t*)0x7fff001fee49 = t159;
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
    *(uint8_t*)0x7fff001fee77 = t160;
    *(uint8_t*)0x7fff001fee76 = t161;
    *(uint8_t*)0x7fff001fee75 = t162;
    *(uint8_t*)0x7fff001fee74 = t163;
    *(uint8_t*)0x7fff001fee73 = t164;
    *(uint8_t*)0x7fff001fee72 = t165;
    *(uint8_t*)0x7fff001fee71 = t166;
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
    *(uint8_t*)0x7fff001fee97 = t167;
    *(uint8_t*)0x7fff001fee96 = t168;
    *(uint8_t*)0x7fff001fee95 = t169;
    *(uint8_t*)0x7fff001fee94 = t170;
    *(uint8_t*)0x7fff001fee93 = t171;
    *(uint8_t*)0x7fff001fee92 = t172;
    *(uint8_t*)0x7fff001fee91 = t173;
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
    *(uint8_t*)0x7fff001feecf = t174;
    *(uint8_t*)0x7fff001feece = t175;
    *(uint8_t*)0x7fff001feecd = t176;
    *(uint8_t*)0x7fff001feecc = t177;
    *(uint8_t*)0x7fff001feecb = t178;
    *(uint8_t*)0x7fff001feeca = t179;
    *(uint8_t*)0x7fff001feec9 = t180;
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
    *(uint8_t*)0x7fff001fee27 = t181;
    *(uint8_t*)0x7fff001fee26 = t182;
    *(uint8_t*)0x7fff001fee25 = t183;
    *(uint8_t*)0x7fff001fee24 = t184;
    *(uint8_t*)0x7fff001fee23 = t185;
    *(uint8_t*)0x7fff001fee22 = t186;
    *(uint8_t*)0x7fff001fee21 = t187;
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
    *(uint8_t*)0x7fff001fef2f = t188;
    *(uint8_t*)0x7fff001fef2e = t189;
    *(uint8_t*)0x7fff001fef2d = t190;
    *(uint8_t*)0x7fff001fef2c = t191;
    *(uint8_t*)0x7fff001fef2b = t192;
    *(uint8_t*)0x7fff001fef2a = t193;
    *(uint8_t*)0x7fff001fef29 = t194;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t195;
    *(uint8_t*)0x7fff001fef3e = t196;
    *(uint8_t*)0x7fff001fef3d = t197;
    *(uint8_t*)0x7fff001fef3c = t198;
    *(uint8_t*)0x7fff001fef3b = t199;
    *(uint8_t*)0x7fff001fef3a = t200;
    *(uint8_t*)0x7fff001fef39 = t201;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t202;
    *(uint8_t*)0x7fff001fef46 = t203;
    *(uint8_t*)0x7fff001fef45 = t204;
    *(uint8_t*)0x7fff001fef44 = t205;
    *(uint8_t*)0x7fff001fef43 = t206;
    *(uint8_t*)0x7fff001fef42 = t207;
    *(uint8_t*)0x7fff001fef41 = t208;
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
    *(uint8_t*)0x7fff001fef67 = t209;
    *(uint8_t*)0x7fff001fef66 = t210;
    *(uint8_t*)0x7fff001fef65 = t211;
    *(uint8_t*)0x7fff001fef64 = t212;
    *(uint8_t*)0x7fff001fef63 = t213;
    *(uint8_t*)0x7fff001fef62 = t214;
    *(uint8_t*)0x7fff001fef61 = t215;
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
    *(uint8_t*)0x7fff001fef97 = t216;
    *(uint8_t*)0x7fff001fef96 = t217;
    *(uint8_t*)0x7fff001fef95 = t218;
    *(uint8_t*)0x7fff001fef94 = t219;
    *(uint8_t*)0x7fff001fef93 = t220;
    *(uint8_t*)0x7fff001fef92 = t221;
    *(uint8_t*)0x7fff001fef91 = t222;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t223;
    *(uint8_t*)0x7fff001fef9e = t224;
    *(uint8_t*)0x7fff001fef9d = t225;
    *(uint8_t*)0x7fff001fef9c = t226;
    *(uint8_t*)0x7fff001fef9b = t227;
    *(uint8_t*)0x7fff001fef9a = t228;
    *(uint8_t*)0x7fff001fef99 = t229;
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
    *(uint8_t*)0x7fff001fefb7 = t230;
    *(uint8_t*)0x7fff001fefb6 = t231;
    *(uint8_t*)0x7fff001fefb5 = t232;
    *(uint8_t*)0x7fff001fefb4 = t233;
    *(uint8_t*)0x7fff001fefb3 = t234;
    *(uint8_t*)0x7fff001fefb2 = t235;
    *(uint8_t*)0x7fff001fefb1 = t236;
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

    // 0x1403cf028: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14197f70c: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14197f71a: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x14197f72c: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2742;

    // 0x14197f741: mov qword ptr [r12 + 0x1a8], rdx
    *(uint64_t*)0x7fff001fefe8 = v2757;

    // 0x140a85425: push rbp
    *(uint8_t*)0x7fff001fee37 = t209;
    *(uint8_t*)0x7fff001fee36 = t210;
    *(uint8_t*)0x7fff001fee35 = t211;
    *(uint8_t*)0x7fff001fee34 = t212;
    *(uint8_t*)0x7fff001fee33 = t213;
    *(uint8_t*)0x7fff001fee32 = t214;
    *(uint8_t*)0x7fff001fee31 = t215;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140a85479: cmp r14, r8
    *(bytes<0>*)<sym> = 0x427a303590881d2c;

    // 0x140a8548a: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t237;
    *(uint8_t*)0x7fff001fedfe = t238;
    *(uint8_t*)0x7fff001fedfd = t239;
    *(uint8_t*)0x7fff001fedfc = t240;
    *(uint8_t*)0x7fff001fedfb = t241;
    *(uint8_t*)0x7fff001fedfa = t242;
    *(uint8_t*)0x7fff001fedf9 = t243;
    *(uint64_t*)0x7fff001fedf8 = v2884;

    // 0x140a8549b: cmp r14, r10
    *(bytes<0>*)<sym> = 0x6a5bb8e3c2fccbaa;

    // 0x140a854a2: mov qword ptr [rbp - 8], r8
    *(uint64_t*)0x7fff001fee28 = v2914;

    // 0x140a854b3: cmp r14, r10
    *(bytes<0>*)<sym> = 0x6a5bb8e3c2fccba9;

    // 0x140a854ba: mov qword ptr [rbp - 0x40], r11
    *(uint64_t*)0x7fff001fedf0 = v2944;

    // 0x140a854c4: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v2882;

    // 0x140a854e2: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = t244;
    *(uint8_t*)0x7fff001fedde = t245;
    *(uint8_t*)0x7fff001feddd = t246;
    *(uint8_t*)0x7fff001feddc = t247;
    *(uint8_t*)0x7fff001feddb = t248;
    *(uint8_t*)0x7fff001fedda = t249;
    *(uint8_t*)0x7fff001fedd9 = t250;
    *(uint64_t*)0x7fff001fedd8 = v3006;

    // 0x140a854f6: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = t251;
    *(uint8_t*)0x7fff001fed2e = t252;
    *(uint8_t*)0x7fff001fed2d = t253;
    *(uint8_t*)0x7fff001fed2c = t254;
    *(uint8_t*)0x7fff001fed2b = t255;
    *(uint8_t*)0x7fff001fed2a = t256;
    *(uint8_t*)0x7fff001fed29 = t257;
    *(uint64_t*)0x7fff001fed28 = v3027;

    // 0x140a85501: mov qword ptr [rbp - 0xb0], rsi
    *(uint8_t*)0x7fff001fed87 = 0x33;
    *(uint8_t*)0x7fff001fed86 = 0xbd;
    *(uint8_t*)0x7fff001fed85 = 0x3a;
    *(uint8_t*)0x7fff001fed84 = 0xd5;
    *(uint8_t*)0x7fff001fed83 = 0xb7;
    *(uint8_t*)0x7fff001fed82 = 0x23;
    *(uint8_t*)0x7fff001fed81 = 0xeb;
    *(uint64_t*)0x7fff001fed80 = v3048;

    // 0x140a8550d: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t258;
    *(uint8_t*)0x7fff001fedd6 = t259;
    *(uint8_t*)0x7fff001fedd5 = t260;
    *(uint8_t*)0x7fff001fedd4 = t261;
    *(uint8_t*)0x7fff001fedd3 = t262;
    *(uint8_t*)0x7fff001fedd2 = t263;
    *(uint8_t*)0x7fff001fedd1 = t264;
    *(uint64_t*)0x7fff001fedd0 = v3061;

    // 0x140a85516: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t265;
    *(uint8_t*)0x7fff001fedee = t266;
    *(uint8_t*)0x7fff001feded = t267;
    *(uint8_t*)0x7fff001fedec = t268;
    *(uint8_t*)0x7fff001fedeb = t269;
    *(uint8_t*)0x7fff001fedea = t270;
    *(uint8_t*)0x7fff001fede9 = t271;
    *(uint64_t*)0x7fff001fede8 = v3074;

    // 0x140a8552c: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = t272;
    *(uint8_t*)0x7fff001fed9e = t273;
    *(uint8_t*)0x7fff001fed9d = t274;
    *(uint8_t*)0x7fff001fed9c = t275;
    *(uint8_t*)0x7fff001fed9b = t276;
    *(uint8_t*)0x7fff001fed9a = t277;
    *(uint8_t*)0x7fff001fed99 = t278;
    *(uint64_t*)0x7fff001fed98 = v3091;

    // 0x140a8553b: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x1;
    *(uint8_t*)0x7fff001fed8b = 0x40;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x3d;
    *(uint64_t*)0x7fff001fed88 = v3104;

    // 0x140a8554a: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t279;
    *(uint8_t*)0x7fff001fede6 = t280;
    *(uint8_t*)0x7fff001fede5 = t281;
    *(uint8_t*)0x7fff001fede4 = t282;
    *(uint8_t*)0x7fff001fede3 = t283;
    *(uint8_t*)0x7fff001fede2 = t284;
    *(uint8_t*)0x7fff001fede1 = t285;
    *(uint64_t*)0x7fff001fede0 = v3117;

    // 0x140a85556: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v3130;

    // 0x140a85562: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t286;
    *(uint8_t*)0x7fff001fee06 = t287;
    *(uint8_t*)0x7fff001fee05 = t288;
    *(uint8_t*)0x7fff001fee04 = t289;
    *(uint8_t*)0x7fff001fee03 = t290;
    *(uint8_t*)0x7fff001fee02 = t291;
    *(uint8_t*)0x7fff001fee01 = t292;
    *(uint64_t*)0x7fff001fee00 = v3143;

    // 0x140a8556e: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = t293;
    *(uint8_t*)0x7fff001fed26 = t294;
    *(uint8_t*)0x7fff001fed25 = t295;
    *(uint8_t*)0x7fff001fed24 = t296;
    *(uint8_t*)0x7fff001fed23 = t297;
    *(uint8_t*)0x7fff001fed22 = t298;
    *(uint8_t*)0x7fff001fed21 = t299;
    *(uint64_t*)0x7fff001fed20 = v3156;

    // 0x140a8557d: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = t300;
    *(uint8_t*)0x7fff001fed96 = t301;
    *(uint8_t*)0x7fff001fed95 = t302;
    *(uint8_t*)0x7fff001fed94 = t303;
    *(uint8_t*)0x7fff001fed93 = t304;
    *(uint8_t*)0x7fff001fed92 = t305;
    *(uint8_t*)0x7fff001fed91 = t306;
    *(uint64_t*)0x7fff001fed90 = v3169;

    // 0x140a8558c: mov qword ptr [rbp - 0x118], rsi
    *(uint8_t*)0x7fff001fed1f = t307;
    *(uint8_t*)0x7fff001fed1e = t308;
    *(uint8_t*)0x7fff001fed1d = t309;
    *(uint8_t*)0x7fff001fed1c = t310;
    *(uint8_t*)0x7fff001fed1b = t311;
    *(uint8_t*)0x7fff001fed1a = t312;
    *(uint8_t*)0x7fff001fed19 = t313;
    *(uint64_t*)0x7fff001fed18 = v3182;

    // 0x140a855a5: mov qword ptr [rbx + rdi], r15
    *(uint8_t*)0x7fff001fed17 = t314;
    *(uint8_t*)0x7fff001fed16 = t315;
    *(uint8_t*)0x7fff001fed15 = t316;
    *(uint8_t*)0x7fff001fed14 = t317;
    *(uint8_t*)0x7fff001fed13 = t318;
    *(uint8_t*)0x7fff001fed12 = t319;
    *(uint8_t*)0x7fff001fed11 = t320;
    *(uint64_t*)0x7fff001fed10 = v3035;

    // 0x140a855dd: mov dword ptr [rbx + rdi], eax
    *(uint8_t*)0x7fff001fed13 = t304;
    *(uint8_t*)0x7fff001fed12 = t305;
    *(uint8_t*)0x7fff001fed11 = t306;
    *(uint32_t*)0x7fff001fed10 = t321;

    // 0x140a855e0: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t322;
    *(uint8_t*)0x7fff001fedb6 = t323;
    *(uint8_t*)0x7fff001fedb5 = t324;
    *(uint8_t*)0x7fff001fedb4 = t325;
    *(uint8_t*)0x7fff001fedb3 = t326;
    *(uint8_t*)0x7fff001fedb2 = t327;
    *(uint8_t*)0x7fff001fedb1 = t328;
    *(uint64_t*)0x7fff001fedb0 = v3089;

    // 0x140a85641: cmp r14, r9
    *(bytes<0>*)<sym> = 0x268ab80dfea8b100;

    // 0x140a85672: mov qword ptr [rbp - 0x18], r8
    *(uint64_t*)0x7fff001fee18 = v3380;

    // 0x140a85679: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = 0x86;
    *(uint8_t*)0x7fff001fed3e = 0x7;
    *(uint8_t*)0x7fff001fed3d = 0xec;
    *(uint8_t*)0x7fff001fed3c = 0xf6;
    *(uint8_t*)0x7fff001fed3b = 0xdd;
    *(uint8_t*)0x7fff001fed3a = 0xa9;
    *(uint8_t*)0x7fff001fed39 = 0x98;
    *(uint64_t*)0x7fff001fed38 = v3448;

    // 0x140a8570f: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = t329;
    *(uint8_t*)0x7fff001fed4e = t330;
    *(uint8_t*)0x7fff001fed4d = t331;
    *(uint8_t*)0x7fff001fed4c = t332;
    *(uint8_t*)0x7fff001fed4b = t333;
    *(uint8_t*)0x7fff001fed4a = t334;
    *(uint8_t*)0x7fff001fed49 = t335;
    *(uint64_t*)0x7fff001fed48 = v3603;

    // 0x140a85763: mov qword ptr [rbp - 0x100], r12
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x7f;
    *(uint8_t*)0x7fff001fed34 = 0xff;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x1f;
    *(uint8_t*)0x7fff001fed31 = 0xee;
    *(uint64_t*)0x7fff001fed30 = v2673;

    // 0x140a85817: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x9b8571365fe9faf2;

    // 0x140a85824: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v3932;

    // 0x140a858e8: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v4158;

    // 0x140a8594a: cmp r13, rcx
    *(bytes<0>*)<sym> = t336;

    // 0x140a85955: movzx ecx, r8b
    *(bytes<0>*)<sym> = t337;
    *(bytes<0>*)<sym> = t338;

    // 0x140a85959: and eax, ecx
    *(bytes<0>*)<sym> = t339;

    // 0x140a8595e: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t340;
    *(uint8_t*)0x7fff001fedbe = t341;
    *(uint8_t*)0x7fff001fedbd = t342;
    *(uint8_t*)0x7fff001fedbc = t343;
    *(uint8_t*)0x7fff001fedbb = t344;
    *(uint8_t*)0x7fff001fedba = t345;
    *(uint8_t*)0x7fff001fedb9 = t346;
    *(uint64_t*)0x7fff001fedb8 = v4291;

    // 0x140a8598e: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = t347;
    *(uint8_t*)0x7fff001fed46 = t348;
    *(uint8_t*)0x7fff001fed45 = t349;
    *(uint8_t*)0x7fff001fed44 = t350;
    *(uint8_t*)0x7fff001fed43 = t351;
    *(uint8_t*)0x7fff001fed42 = t352;
    *(uint8_t*)0x7fff001fed41 = t353;
    *(uint64_t*)0x7fff001fed40 = v4360;

    // 0x140a85ab2: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v4700;

    // 0x140a85bdc: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v5043;

    // 0x140a85bea: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = 0x1c;
    *(uint8_t*)0x7fff001fed56 = 0xe0;
    *(uint8_t*)0x7fff001fed55 = 0x56;
    *(uint8_t*)0x7fff001fed54 = 0x70;
    *(uint8_t*)0x7fff001fed53 = 0x42;
    *(uint8_t*)0x7fff001fed52 = 0xa4;
    *(uint8_t*)0x7fff001fed51 = 0xeb;
    *(uint64_t*)0x7fff001fed50 = v5074;

    // 0x140a85cdd: mov qword ptr [rbp - 0x10], rbx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5348;

    // 0x140a85d27: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x3e0a08e235744348;

    // 0x140a85d6f: mov qword ptr [rbp - 0x18], rbx
    *(uint8_t*)0x7fff001fee1f = 0x90;
    *(uint8_t*)0x7fff001fee1e = 0xad;
    *(uint8_t*)0x7fff001fee1d = 0x83;
    *(uint8_t*)0x7fff001fee1c = 0x15;
    *(uint8_t*)0x7fff001fee1b = 0xfc;
    *(uint8_t*)0x7fff001fee1a = 0xdb;
    *(uint8_t*)0x7fff001fee19 = 0xc6;
    *(uint64_t*)0x7fff001fee18 = v5517;

    // 0x140a85dad: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = t354;
    *(uint8_t*)0x7fff001fed5e = t355;
    *(uint8_t*)0x7fff001fed5d = t356;
    *(uint8_t*)0x7fff001fed5c = t357;
    *(uint8_t*)0x7fff001fed5b = t358;
    *(uint8_t*)0x7fff001fed5a = t359;
    *(uint8_t*)0x7fff001fed59 = t360;
    *(uint64_t*)0x7fff001fed58 = v5609;

    // 0x140a85e37: mov qword ptr [rbp - 0xc8], r10
    *(uint8_t*)0x7fff001fed6f = 0xd0;
    *(uint8_t*)0x7fff001fed6e = 0xc8;
    *(uint8_t*)0x7fff001fed6d = 0x3e;
    *(uint8_t*)0x7fff001fed6c = 0x33;
    *(uint8_t*)0x7fff001fed6b = 0x4e;
    *(uint8_t*)0x7fff001fed6a = 0x3b;
    *(uint8_t*)0x7fff001fed69 = 0x35;
    *(uint64_t*)0x7fff001fed68 = v5683;

    // 0x140a85e55: mov qword ptr [rbp - 0x20], r13
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5797;

    // 0x140a85e73: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = t361;
    *(uint8_t*)0x7fff001fedf6 = t362;
    *(uint8_t*)0x7fff001fedf5 = t363;
    *(uint8_t*)0x7fff001fedf4 = t364;
    *(uint8_t*)0x7fff001fedf3 = t365;
    *(uint8_t*)0x7fff001fedf2 = t366;
    *(uint8_t*)0x7fff001fedf1 = t367;
    *(uint64_t*)0x7fff001fedf0 = v5842;

    // 0x140a85e95: mov qword ptr [rbp - 0xd0], r15
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v5462;

    // 0x140a85ea3: mov qword ptr [rbp - 0x60], rsi
    *(uint8_t*)0x7fff001fedd7 = t368;
    *(uint8_t*)0x7fff001fedd6 = t369;
    *(uint8_t*)0x7fff001fedd5 = t370;
    *(uint8_t*)0x7fff001fedd4 = t371;
    *(uint8_t*)0x7fff001fedd3 = t372;
    *(uint8_t*)0x7fff001fedd2 = t373;
    *(uint8_t*)0x7fff001fedd1 = t374;
    *(uint64_t*)0x7fff001fedd0 = v5927;

    // 0x140a85ec4: mov qword ptr [rbp - 0x38], r10
    *(uint8_t*)0x7fff001fedff = t375;
    *(uint8_t*)0x7fff001fedfe = t376;
    *(uint8_t*)0x7fff001fedfd = t377;
    *(uint8_t*)0x7fff001fedfc = t378;
    *(uint8_t*)0x7fff001fedfb = t379;
    *(uint8_t*)0x7fff001fedfa = t380;
    *(uint8_t*)0x7fff001fedf9 = t381;
    *(uint64_t*)0x7fff001fedf8 = v5965;

    // 0x140a85ec8: mov eax, dword ptr [rbp - 0xa0]
    *(bytes<0>*)<sym> = t321;

    // 0x140a85ef5: mov qword ptr [rbp - 0x48], r10
    *(uint8_t*)0x7fff001fedef = t382;
    *(uint8_t*)0x7fff001fedee = t383;
    *(uint8_t*)0x7fff001feded = t384;
    *(uint8_t*)0x7fff001fedec = t385;
    *(uint8_t*)0x7fff001fedeb = t386;
    *(uint8_t*)0x7fff001fedea = t387;
    *(uint8_t*)0x7fff001fede9 = t388;
    *(uint64_t*)0x7fff001fede8 = v6046;

    // 0x140a85f0a: mov qword ptr [rbp - 0x30], r15
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v6035;

    // 0x140a85f23: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = t389;
    *(uint8_t*)0x7fff001fedde = t390;
    *(uint8_t*)0x7fff001feddd = t391;
    *(uint8_t*)0x7fff001feddc = t392;
    *(uint8_t*)0x7fff001feddb = t393;
    *(uint8_t*)0x7fff001fedda = t394;
    *(uint8_t*)0x7fff001fedd9 = t395;
    *(uint64_t*)0x7fff001fedd8 = v6108;

    // 0x140a85f4c: mov qword ptr [rbp - 0x50], r9
    *(uint8_t*)0x7fff001fede7 = t396;
    *(uint8_t*)0x7fff001fede6 = t397;
    *(uint8_t*)0x7fff001fede5 = t398;
    *(uint8_t*)0x7fff001fede4 = t399;
    *(uint8_t*)0x7fff001fede3 = t400;
    *(uint8_t*)0x7fff001fede2 = t401;
    *(uint8_t*)0x7fff001fede1 = t402;
    *(uint64_t*)0x7fff001fede0 = v6151;

    // 0x140a85f68: mov qword ptr [rbp - 0x28], r11
    *(uint8_t*)0x7fff001fee0f = t403;
    *(uint8_t*)0x7fff001fee0e = t404;
    *(uint8_t*)0x7fff001fee0d = t405;
    *(uint8_t*)0x7fff001fee0c = t406;
    *(uint8_t*)0x7fff001fee0b = t407;
    *(uint8_t*)0x7fff001fee0a = t408;
    *(uint8_t*)0x7fff001fee09 = t409;
    *(uint64_t*)0x7fff001fee08 = v6192;

    // 0x140a85f6f: mov qword ptr [rbp - 0xc0], r13
    *(uint8_t*)0x7fff001fed77 = t410;
    *(uint8_t*)0x7fff001fed76 = t411;
    *(uint8_t*)0x7fff001fed75 = t412;
    *(uint8_t*)0x7fff001fed74 = t413;
    *(uint8_t*)0x7fff001fed73 = t414;
    *(uint8_t*)0x7fff001fed72 = t415;
    *(uint8_t*)0x7fff001fed71 = t416;
    *(uint64_t*)0x7fff001fed70 = v6211;

    // 0x140a85f9f: mov qword ptr [rbp - 0xb8], rdx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v6258;

    // 0x140a85fe6: cmp edi, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a85fee: cmp r10d, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a8600d: mov qword ptr [rcx + rdi], r8
    *(uint8_t*)0x7fff001ff00f = t417;
    *(uint8_t*)0x7fff001ff00e = t418;
    *(uint8_t*)0x7fff001ff00d = t419;
    *(uint8_t*)0x7fff001ff00c = t420;
    *(uint8_t*)0x7fff001ff00b = t421;
    *(uint8_t*)0x7fff001ff00a = t422;
    *(uint8_t*)0x7fff001ff009 = t423;
    *(uint64_t*)0x7fff001ff008 = v6397;

    // 0x140a86013: mov dword ptr [rbp - 0x68], ebx
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint8_t*)0x7fff001fedc8 = 0x0;
    *(uint32_t*)0x7fff001fedc8 = 0x0;

    // 0x140a8605b: test eax, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a8606b: cmp r11d, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a86073: mov dword ptr [rbp - 0x64], r15d
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint32_t*)0x7fff001fedcc = 0x0;

    // 0x140a8607e: test edx, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a86090: cmp r13d, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a860f0: cmp r11d, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a860fe: test esi, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a8611a: test edx, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a86126: cmp r13d, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a86137: mov qword ptr [r12], r11
    *(uint8_t*)0x7fff001fee47 = t424;
    *(uint8_t*)0x7fff001fee46 = t425;
    *(uint8_t*)0x7fff001fee45 = t426;
    *(uint8_t*)0x7fff001fee44 = t427;
    *(uint8_t*)0x7fff001fee43 = t428;
    *(uint8_t*)0x7fff001fee42 = t429;
    *(uint8_t*)0x7fff001fee41 = t430;
    *(uint64_t*)0x7fff001fee40 = v6856;

    // 0x140a8613f: mov qword ptr [r12 + 8], rdi
    *(uint8_t*)0x7fff001fee4f = t431;
    *(uint8_t*)0x7fff001fee4e = t432;
    *(uint8_t*)0x7fff001fee4d = t433;
    *(uint8_t*)0x7fff001fee4c = t434;
    *(uint8_t*)0x7fff001fee4b = t435;
    *(uint8_t*)0x7fff001fee4a = t436;
    *(uint8_t*)0x7fff001fee49 = t437;
    *(uint64_t*)0x7fff001fee48 = v6869;

    // 0x140a86148: mov qword ptr [r12 + 0x30], rsi
    *(uint8_t*)0x7fff001fee77 = t438;
    *(uint8_t*)0x7fff001fee76 = t439;
    *(uint8_t*)0x7fff001fee75 = t440;
    *(uint8_t*)0x7fff001fee74 = t441;
    *(uint8_t*)0x7fff001fee73 = t442;
    *(uint8_t*)0x7fff001fee72 = t443;
    *(uint8_t*)0x7fff001fee71 = t444;
    *(uint64_t*)0x7fff001fee70 = v6882;

    // 0x140a86151: mov qword ptr [r12 + 0x50], rsi
    *(uint8_t*)0x7fff001fee97 = t445;
    *(uint8_t*)0x7fff001fee96 = t446;
    *(uint8_t*)0x7fff001fee95 = t447;
    *(uint8_t*)0x7fff001fee94 = t448;
    *(uint8_t*)0x7fff001fee93 = t449;
    *(uint8_t*)0x7fff001fee92 = t450;
    *(uint8_t*)0x7fff001fee91 = t451;
    *(uint64_t*)0x7fff001fee90 = v6895;

    // 0x140a8615d: mov qword ptr [r12 + 0xe8], rsi
    *(uint8_t*)0x7fff001fef2f = t452;
    *(uint8_t*)0x7fff001fef2e = t453;
    *(uint8_t*)0x7fff001fef2d = t454;
    *(uint8_t*)0x7fff001fef2c = t455;
    *(uint8_t*)0x7fff001fef2b = t456;
    *(uint8_t*)0x7fff001fef2a = t457;
    *(uint8_t*)0x7fff001fef29 = t458;
    *(uint64_t*)0x7fff001fef28 = v6908;

    // 0x140a8619d: mov qword ptr [r12 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = t459;
    *(uint8_t*)0x7fff001fef36 = t460;
    *(uint8_t*)0x7fff001fef35 = t461;
    *(uint8_t*)0x7fff001fef34 = t462;
    *(uint8_t*)0x7fff001fef33 = t463;
    *(uint8_t*)0x7fff001fef32 = t464;
    *(uint8_t*)0x7fff001fef31 = t465;
    *(uint64_t*)0x7fff001fef30 = v6992;

    // 0x140a861ba: mov qword ptr [r12 + 0x150], rcx
    *(uint8_t*)0x7fff001fef97 = t466;
    *(uint8_t*)0x7fff001fef96 = t467;
    *(uint8_t*)0x7fff001fef95 = t468;
    *(uint8_t*)0x7fff001fef94 = t469;
    *(uint8_t*)0x7fff001fef93 = t470;
    *(uint8_t*)0x7fff001fef92 = t471;
    *(uint8_t*)0x7fff001fef91 = t472;
    *(uint64_t*)0x7fff001fef90 = v7027;

    // 0x140a861f1: mov qword ptr [r12 + 0x158], rcx
    *(uint8_t*)0x7fff001fef9f = t473;
    *(uint8_t*)0x7fff001fef9e = t474;
    *(uint8_t*)0x7fff001fef9d = t475;
    *(uint8_t*)0x7fff001fef9c = t476;
    *(uint8_t*)0x7fff001fef9b = t477;
    *(uint8_t*)0x7fff001fef9a = t478;
    *(uint8_t*)0x7fff001fef99 = t479;
    *(uint64_t*)0x7fff001fef98 = v7079;

    // 0x140a86248: mov qword ptr [r12 + 0x170], r10
    *(uint8_t*)0x7fff001fefb7 = t480;
    *(uint8_t*)0x7fff001fefb6 = t481;
    *(uint8_t*)0x7fff001fefb5 = t482;
    *(uint8_t*)0x7fff001fefb4 = t483;
    *(uint8_t*)0x7fff001fefb3 = t484;
    *(uint8_t*)0x7fff001fefb2 = t485;
    *(uint8_t*)0x7fff001fefb1 = t486;
    *(uint64_t*)0x7fff001fefb0 = v7190;

    // 0x140a86298: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v7249;

    // 0x140a862ea: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v7334;

    // 0x140a862fc: mov qword ptr [r12 + 0x1a8], rax
    *(uint64_t*)0x7fff001fefe8 = v7353;

    // 0x140a86318: mov qword ptr [r12 + 0x1b0], rax
    *(uint8_t*)0x7fff001feff7 = t487;
    *(uint8_t*)0x7fff001feff6 = t488;
    *(uint8_t*)0x7fff001feff5 = t489;
    *(uint8_t*)0x7fff001feff4 = t490;
    *(uint8_t*)0x7fff001feff3 = t491;
    *(uint8_t*)0x7fff001feff2 = t492;
    *(uint8_t*)0x7fff001feff1 = t493;
    *(uint64_t*)0x7fff001feff0 = v7376;

    // 0x1403ed81f: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3e;
    *(uint8_t*)0x7fff001fee39 = 0xd8;
    *(uint64_t*)0x7fff001fee38 = 0x1403ed824;

    // 0x1403ed82c: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3e;
    *(uint8_t*)0x7fff001feff9 = 0xd8;
    *(uint64_t*)0x7fff001feff8 = 0x1403ed830;

    // 0x14017261c: push r14
    *(uint8_t*)0x7fff001feff7 = t494;
    *(uint8_t*)0x7fff001feff6 = t495;
    *(uint8_t*)0x7fff001feff5 = t496;
    *(uint8_t*)0x7fff001feff4 = t497;
    *(uint8_t*)0x7fff001feff3 = t498;
    *(uint8_t*)0x7fff001feff2 = t499;
    *(uint8_t*)0x7fff001feff1 = t500;
    *(uint64_t*)0x7fff001feff0 = v7617;

    // 0x14017261e: push rsi
    *(uint8_t*)0x7fff001fefef = t501;
    *(uint8_t*)0x7fff001fefee = t502;
    *(uint8_t*)0x7fff001fefed = t503;
    *(uint8_t*)0x7fff001fefec = t504;
    *(uint8_t*)0x7fff001fefeb = t505;
    *(uint8_t*)0x7fff001fefea = t506;
    *(uint8_t*)0x7fff001fefe9 = t507;
    *(uint64_t*)0x7fff001fefe8 = v7625;

    // 0x14017261f: push rdi
    *(uint8_t*)0x7fff001fefe7 = t508;
    *(uint8_t*)0x7fff001fefe6 = t509;
    *(uint8_t*)0x7fff001fefe5 = t510;
    *(uint8_t*)0x7fff001fefe4 = t511;
    *(uint8_t*)0x7fff001fefe3 = t512;
    *(uint8_t*)0x7fff001fefe2 = t513;
    *(uint8_t*)0x7fff001fefe1 = t514;
    *(uint64_t*)0x7fff001fefe0 = v7657;

    // 0x140172620: push rbx
    *(uint8_t*)0x7fff001fefdf = t515;
    *(uint8_t*)0x7fff001fefde = t516;
    *(uint8_t*)0x7fff001fefdd = t517;
    *(uint8_t*)0x7fff001fefdc = t518;
    *(uint8_t*)0x7fff001fefdb = t519;
    *(uint8_t*)0x7fff001fefda = t520;
    *(uint8_t*)0x7fff001fefd9 = t521;
    *(uint64_t*)0x7fff001fefd8 = v7655;

    // 0x14017265e: mov qword ptr [rsi], rdx
    *(uint8_t*)0x9f = t522;
    *(uint8_t*)0x9e = t523;
    *(uint8_t*)0x9d = t524;
    *(uint8_t*)0x9c = t525;
    *(uint8_t*)0x9b = t526;
    *(uint8_t*)0x9a = t527;
    *(uint8_t*)0x99 = t528;
    *(uint64_t*)0x98 = v7661;

    // 0x140172699: call rax
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x17;
    *(uint8_t*)0x7fff001fefa9 = 0x26;
    *(uint64_t*)0x7fff001fefa8 = 0x14017269b;

    // 0x2029d75bf062f422: add byte ptr [rax], al
    *(uint8_t*)0x2029d75bf062f422 = t529;
    *(uint8_t*)0x2029d75bf062f422 = t529;

    // 0x2029d75bf062f424: add byte ptr [rax], al
    *(uint8_t*)0x2029d75bf062f422 = t530;
    *(uint8_t*)0x2029d75bf062f422 = t530;

    // 0x2029d75bf062f426: add byte ptr [rax], al
    *(uint8_t*)0x2029d75bf062f422 = t531;
    *(uint8_t*)0x2029d75bf062f422 = t531;

    // 0x2029d75bf062f428: add byte ptr [rax], al
    *(uint8_t*)0x2029d75bf062f422 = t532;
    *(uint8_t*)0x2029d75bf062f422 = t532;

    // 0x2029d75bf062f42a: add byte ptr [rax], al
    *(uint8_t*)0x2029d75bf062f422 = t533;
    *(uint8_t*)0x2029d75bf062f422 = t533;

    // 0x2029d75bf062f42c: add byte ptr [rax], al
    *(uint8_t*)0x2029d75bf062f422 = t534;
    *(uint8_t*)0x2029d75bf062f422 = t534;

    // 0x2029d75bf062f42e: add byte ptr [rax], al
    *(uint8_t*)0x2029d75bf062f422 = t535;
    *(uint8_t*)0x2029d75bf062f422 = t535;

    // 0x2029d75bf062f430: add byte ptr [rax], al
    *(uint8_t*)0x2029d75bf062f422 = t536;
    *(uint8_t*)0x2029d75bf062f422 = t536;

    // 0x2029d75bf062f432: add byte ptr [rax], al
    *(uint8_t*)0x2029d75bf062f422 = t537;
    *(uint8_t*)0x2029d75bf062f422 = t537;

    // 0x2029d75bf062f434: add byte ptr [rax], al
    *(uint8_t*)0x2029d75bf062f422 = t538;
    *(uint8_t*)0x2029d75bf062f422 = t538;

    // 0x2029d75bf062f436: add byte ptr [rax], al
    *(uint8_t*)0x2029d75bf062f422 = t539;
    *(uint8_t*)0x2029d75bf062f422 = t539;

    // 0x2029d75bf062f438: add byte ptr [rax], al
    *(uint8_t*)0x2029d75bf062f422 = t540;
    *(uint8_t*)0x2029d75bf062f422 = t540;

    // 0x2029d75bf062f43a: add byte ptr [rax], al
    *(uint8_t*)0x2029d75bf062f422 = t541;
    *(uint8_t*)0x2029d75bf062f422 = t541;

    // 0x2029d75bf062f43c: add byte ptr [rax], al
    *(uint8_t*)0x2029d75bf062f422 = t542;
    *(uint8_t*)0x2029d75bf062f422 = t542;

    // 0x2029d75bf062f43e: add byte ptr [rax], al
    *(uint8_t*)0x2029d75bf062f422 = t543;
    *(uint8_t*)0x2029d75bf062f422 = t543;

    // 0x2029d75bf062f440: add byte ptr [rax], al
    *(uint8_t*)0x2029d75bf062f422 = t544;
    *(uint8_t*)0x2029d75bf062f422 = t544;

    // 0x2029d75bf062f442: add byte ptr [rax], al
    *(uint8_t*)0x2029d75bf062f422 = t545;
    *(uint8_t*)0x2029d75bf062f422 = t545;

    // 0x2029d75bf062f444: add byte ptr [rax], al
    *(uint8_t*)0x2029d75bf062f422 = t546;
    *(uint8_t*)0x2029d75bf062f422 = t546;

    // 0x2029d75bf062f446: add byte ptr [rax], al
    *(uint8_t*)0x2029d75bf062f422 = t547;
    *(uint8_t*)0x2029d75bf062f422 = t547;

    // 0x2029d75bf062f448: add byte ptr [rax], al
    *(uint8_t*)0x2029d75bf062f422 = t548;
    *(uint8_t*)0x2029d75bf062f422 = t548;

    // 0x2029d75bf062f44a: add byte ptr [rax], al
    *(uint8_t*)0x2029d75bf062f422 = t549;
    *(uint8_t*)0x2029d75bf062f422 = t549;

    // 0x2029d75bf062f44c: add byte ptr [rax], al
    *(uint8_t*)0x2029d75bf062f422 = t550;
    *(uint8_t*)0x2029d75bf062f422 = t550;

    // 0x2029d75bf062f44e: add byte ptr [rax], al
    *(uint8_t*)0x2029d75bf062f422 = t551;
    *(uint8_t*)0x2029d75bf062f422 = t551;

    // 0x2029d75bf062f450: add byte ptr [rax], al
    *(uint8_t*)0x2029d75bf062f422 = t552;
    *(uint8_t*)0x2029d75bf062f422 = t552;

    // 0x2029d75bf062f452: add byte ptr [rax], al
    *(uint8_t*)0x2029d75bf062f422 = t553;
    *(uint8_t*)0x2029d75bf062f422 = t553;

    // 0x2029d75bf062f454: add byte ptr [rax], al
    *(uint8_t*)0x2029d75bf062f422 = t554;
    *(uint8_t*)0x2029d75bf062f422 = t554;

    // 0x2029d75bf062f456: add byte ptr [rax], al
    *(uint8_t*)0x2029d75bf062f422 = t555;
    *(uint8_t*)0x2029d75bf062f422 = t555;

    // 0x2029d75bf062f458: add byte ptr [rax], al
    *(uint8_t*)0x2029d75bf062f422 = t556;
    *(uint8_t*)0x2029d75bf062f422 = t556;

    // 0x2029d75bf062f45a: add byte ptr [rax], al
    *(uint8_t*)0x2029d75bf062f422 = t557;
    *(uint8_t*)0x2029d75bf062f422 = t557;

    // 0x2029d75bf062f45c: add byte ptr [rax], al
    *(uint8_t*)0x2029d75bf062f422 = t558;
    *(uint8_t*)0x2029d75bf062f422 = t558;

    // 0x2029d75bf062f45e: add byte ptr [rax], al
    *(uint8_t*)0x2029d75bf062f422 = t559;
    *(uint8_t*)0x2029d75bf062f422 = t559;

    // 0x2029d75bf062f460: add byte ptr [rax], al
    *(uint8_t*)0x2029d75bf062f422 = t560;
    *(uint8_t*)0x2029d75bf062f422 = t560;

    // 0x2029d75bf062f462: add byte ptr [rax], al
    *(uint8_t*)0x2029d75bf062f422 = t561;
    *(uint8_t*)0x2029d75bf062f422 = t561;

    // 0x2029d75bf062f464: add byte ptr [rax], al
    *(uint8_t*)0x2029d75bf062f422 = t562;
    *(uint8_t*)0x2029d75bf062f422 = t562;

    // 0x2029d75bf062f466: add byte ptr [rax], al
    *(uint8_t*)0x2029d75bf062f422 = t563;
    *(uint8_t*)0x2029d75bf062f422 = t563;

    // 0x2029d75bf062f468: add byte ptr [rax], al
    *(uint8_t*)0x2029d75bf062f422 = t564;
    *(uint8_t*)0x2029d75bf062f422 = t564;

    // 0x2029d75bf062f46a: add byte ptr [rax], al
    *(uint8_t*)0x2029d75bf062f422 = t565;
    *(uint8_t*)0x2029d75bf062f422 = t565;

    // 0x2029d75bf062f46c: add byte ptr [rax], al
    *(uint8_t*)0x2029d75bf062f422 = t566;
    *(uint8_t*)0x2029d75bf062f422 = t566;

    // 0x2029d75bf062f46e: add byte ptr [rax], al
    *(uint8_t*)0x2029d75bf062f422 = t567;
    *(uint8_t*)0x2029d75bf062f422 = t567;

    // 0x2029d75bf062f470: add byte ptr [rax], al
    *(uint8_t*)0x2029d75bf062f422 = t568;
    *(uint8_t*)0x2029d75bf062f422 = t568;

    // 0x2029d75bf062f472: add byte ptr [rax], al
    *(uint8_t*)0x2029d75bf062f422 = t569;
    *(uint8_t*)0x2029d75bf062f422 = t569;

    // 0x2029d75bf062f474: add byte ptr [rax], al
    *(uint8_t*)0x2029d75bf062f422 = t570;
    *(uint8_t*)0x2029d75bf062f422 = t570;

    // 0x2029d75bf062f476: add byte ptr [rax], al
    *(uint8_t*)0x2029d75bf062f422 = t571;
    *(uint8_t*)0x2029d75bf062f422 = t571;
```
