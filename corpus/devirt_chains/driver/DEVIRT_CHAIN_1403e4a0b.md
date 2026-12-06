# Devirtualized pseudocode — chain driver_1403e4a0b

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403e4a0b` |
| seed | `0x19c2eb56144b2c03` |
| insns_emulated | `3946` |
| expected_insns | `1451` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x5deacc22dca8ef0c` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1387 |
| raw mem_writes | 6154 |
| stmts after lifting | 2809 |
| constant-only writes before fold | 1659 |
| constant-only writes after fold  | 1659 |
| byte-stores coalesced | 129 |
| stmts killed by DCE | 985 |
| CSE duplicate RHS avoided | 53 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.86 |

## Final register state (meta.final_regs)

```
   rax = 0x913f1149e1332a38
   rcx = 0xe65687b2eff8b896
   rdx = 0x5deacc22dca8dc40
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefb8
   rip = 0x5deacc22dca8ef0e
```

## CSE common sub-expressions

```
    t1 = zext<?>(v2796)
    t2 = zext<?>(v2799)
    t3 = zext<?>(v2816)
    t4 = zext<?>(v2819)
    t5 = (v2827 >> 0x1d)
    t6 = zext<?>(v2860)
    t7 = zext<?>(v2863)
    t8 = zext<?>(v2888)
    t9 = zext<?>(v2891)
   t10 = zext<?>(v2902)
   t11 = (v2892 << 0x1d)
   t12 = (v2820 | v2910)
   t13 = (v2924 >> 0x3a)
   t14 = concat(extract<63:8>(v2926), (extract<7:0>(v2926) + zext<?>(v2946)))
   t15 = zext<?>(v2963)
   t16 = (v2964 << 0x3a)
   t17 = (v2917 & v2973)
   t18 = (v2975 | v2966)
   t19 = (v3120 - v2982)
   t20 = zext<?>(v4152)
   t21 = zext<?>(v4157)
   t22 = (v4165 >> 0x1a)
   t23 = concat(0x0, ((v4183 == 1) ? 0x1 : 0x0))
   t24 = zext<?>(v4191)
   t25 = (v4200 << 0x1a)
   t26 = (v4158 | v4202)
   t27 = (v4216 >> 0x34)
   t28 = concat(0x0, ((v4237 == 1) ? 0x1 : 0x0))
   t29 = zext<?>(v4241)
   t30 = zext<?>(v4249)
   t31 = (v4250 << 0x34)
   t32 = (v4209 & v4265)
   t33 = (v4267 - v3977)
   t34 = (v4274 + v4258)
   t35 = zext<?>(v4660)
   t36 = zext<?>(v4665)
   t37 = zext<?>(v4683)
   t38 = zext<?>(v4692)
   t39 = (v4684 << 0x1d)
   t40 = (v4666 | v4700)
   t41 = concat(extract<63:8>(v4722), (extract<7:0>(v4722) + zext<?>(v4716)))
   t42 = (v4707 & v4732)
   t43 = zext<?>(v4742)
   t44 = (v4743 << 0x3a)
   t45 = (v4734 | v4808)
   t46 = (v4975 - v4815)
   t47 = (v4815 - v4652)
   t48 = (v4652 + v5219)
   t49 = (v5223 - v5219)
   t50 = (v5179 - v5219)
   t51 = (v5231 + v5251)
   t52 = (v5241 - v5251)
   t53 = (v5282 + v5274)
   t54 = (v7512 * v7514)
   t55 = (v7514 * v7520)
   t56 = zext<?>(v7528)
   t57 = zext<?>(v7531)
   t58 = zext<?>(v7539)
   t59 = zext<?>(v7550)
   t60 = zext<?>(v7555)
   t61 = zext<?>(v7563)
   t62 = zext<?>(v7572)
   t63 = zext<?>(v7575)
   t64 = zext<?>(v7584)
   t65 = (v7594 >> 0x1a)
   t66 = (v7603 >> 0x19)
   t67 = zext<?>(v7614)
   t68 = concat(0x0, ((v7631 == 1) ? 0x1 : 0x0))
   t69 = concat(0x0, (((~(v7648) & ~(v7652)) == 1) ? 0x1 : 0x0))
   t70 = zext<?>(v7656)
   t71 = zext<?>(v7667)
   t72 = zext<?>(v7672)
   t73 = zext<?>(v7680)
   t74 = zext<?>(v7689)
   t75 = zext<?>(v7698)
   t76 = (v7690 << 0x1a)
   t77 = (v7585 | v7706)
   t78 = (v7722 >> 0x34)
   t79 = (v7720 >> 0x33)
   t80 = zext<?>(v7738)
   t81 = concat(0x0, ((v7758 == 1) ? 0x1 : 0x0))
   t82 = zext<?>(v7762)
   t83 = concat(0x0, ((v7779 == 1) ? 0x1 : 0x0))
   t84 = zext<?>(v7787)
   t85 = zext<?>(v7795)
   t86 = zext<?>(v7804)
   t87 = concat(0x0, ((v7825 == 1) ? 0x1 : 0x0))
   t88 = zext<?>(v7829)
   t89 = concat(0x0, (((~(v7846) & ~(v7850)) == 1) ? 0x1 : 0x0))
   t90 = zext<?>(v7854)
   t91 = zext<?>(v7862)
   t92 = zext<?>(v7870)
   t93 = zext<?>(v7879)
   t94 = (v7713 & v7888)
   t95 = zext<?>(v7897)
   t96 = (v7898 << 0x34)
   t97 = (v7890 + v7522)
   t98 = (v7913 + v7906)
   t99 = (v7929 * v3495)
  t100 = (v7936 - v7966)
  t101 = (v7522 - v7966)
  t102 = -(v7966)
  t103 = (v8050 + v7976)
  t104 = (v8090 - v8078)
  t105 = (v8114 + v7962)
  t106 = (v7998 - v8098)
  t107 = (v8130 + v8098)
  t108 = (v8231 - v8224)
  t109 = (v8233 + v8241)
  t110 = (v8312 - v8308)
  t111 = (v8314 - v8224)
  t112 = (v8322 + v8241)
  t113 = (v8308 + v8224)
  t114 = (v8374 + v8366)
  t115 = -(v8402)
  t116 = (v8424 * v8426)
  t117 = -(v9016)
  t118 = (v9095 * v9097)
  t119 = (v9087 + v9097)
  t120 = (v9099 + v9087)
  t121 = (v9111 - v9107)
  t122 = (v9103 - v9147)
  t123 = (v9268 - v9107)
  t124 = (v9284 - v9157)
  t125 = (v9149 - v9157)
  t126 = (v9292 + v9157)
  t127 = (v9344 + v9336)
  t128 = (v9377 * v9379)
  t129 = -(v9410)
  t130 = (v9506 ^ v9379)
  t131 = -(v9521)
  t132 = (v9553 - v9551)
  t133 = -(v9577)
  t134 = (v9579 - v9521)
  t135 = (v9589 + v9514)
  t136 = (v9525 - v9569)
  t137 = (v9631 - v9619)
  t138 = (v9565 + v9551)
  t139 = (v9569 + v9639)
  t140 = (v9649 + v9639)
  t141 = -(v9657)
  t142 = (v10175 * v10173)
  t143 = (v10181 >> 0x20)
  t144 = (v10190 >> 0x3c)
  t145 = (v10183 >> (zext<64>(extract<7:0>(v10192)) & 0x3f))
  t146 = (v10199 ^ v10177)
  t147 = (v10206 * v10173)
  t148 = (v10213 ^ v10117)
  t149 = concat(extract<63:8>(v10111), 0x0)
  t150 = (v10228 * v10217)
  t151 = (v10234 ^ v10117)
  t152 = (v10236 ^ v10230)
  t153 = (v10250 * v10217)
  t154 = (v10256 - v10252)
  t155 = extract<63:56>(v2048)
  t156 = extract<55:48>(v2048)
  t157 = extract<47:40>(v2048)
  t158 = extract<39:32>(v2048)
  t159 = extract<31:24>(v2048)
  t160 = extract<23:16>(v2048)
  t161 = extract<15:8>(v2048)
  t162 = extract<63:56>(v2050)
  t163 = extract<55:48>(v2050)
  t164 = extract<47:40>(v2050)
  t165 = extract<39:32>(v2050)
  t166 = extract<31:24>(v2050)
  t167 = extract<23:16>(v2050)
  t168 = extract<15:8>(v2050)
  t169 = extract<63:56>(v2054)
  t170 = extract<55:48>(v2054)
  t171 = extract<47:40>(v2054)
  t172 = extract<39:32>(v2054)
  t173 = extract<31:24>(v2054)
  t174 = extract<23:16>(v2054)
  t175 = extract<15:8>(v2054)
  t176 = extract<63:56>(v2058)
  t177 = extract<55:48>(v2058)
  t178 = extract<47:40>(v2058)
  t179 = extract<39:32>(v2058)
  t180 = extract<31:24>(v2058)
  t181 = extract<23:16>(v2058)
  t182 = extract<15:8>(v2058)
  t183 = extract<63:56>(v2056)
  t184 = extract<55:48>(v2056)
  t185 = extract<47:40>(v2056)
  t186 = extract<39:32>(v2056)
  t187 = extract<31:24>(v2056)
  t188 = extract<23:16>(v2056)
  t189 = extract<15:8>(v2056)
  t190 = extract<63:56>(v2051)
  t191 = extract<55:48>(v2051)
  t192 = extract<47:40>(v2051)
  t193 = extract<39:32>(v2051)
  t194 = extract<31:24>(v2051)
  t195 = extract<23:16>(v2051)
  t196 = extract<15:8>(v2051)
  t197 = extract<63:56>(v2053)
  t198 = extract<55:48>(v2053)
  t199 = extract<47:40>(v2053)
  t200 = extract<39:32>(v2053)
  t201 = extract<31:24>(v2053)
  t202 = extract<23:16>(v2053)
  t203 = extract<15:8>(v2053)
  t204 = extract<63:56>(v2055)
  t205 = extract<55:48>(v2055)
  t206 = extract<47:40>(v2055)
  t207 = extract<39:32>(v2055)
  t208 = extract<31:24>(v2055)
  t209 = extract<23:16>(v2055)
  t210 = extract<15:8>(v2055)
  t211 = extract<63:56>(v2057)
  t212 = extract<55:48>(v2057)
  t213 = extract<47:40>(v2057)
  t214 = extract<39:32>(v2057)
  t215 = extract<31:24>(v2057)
  t216 = extract<23:16>(v2057)
  t217 = extract<15:8>(v2057)
  t218 = extract<63:56>(v2403)
  t219 = extract<55:48>(v2403)
  t220 = extract<47:40>(v2403)
  t221 = extract<39:32>(v2403)
  t222 = extract<31:24>(v2403)
  t223 = extract<23:16>(v2403)
  t224 = extract<15:8>(v2403)
  t225 = extract<63:56>(v2059)
  t226 = extract<55:48>(v2059)
  t227 = extract<47:40>(v2059)
  t228 = extract<39:32>(v2059)
  t229 = extract<31:24>(v2059)
  t230 = extract<23:16>(v2059)
  t231 = extract<15:8>(v2059)
  t232 = extract<63:56>(v2049)
  t233 = extract<55:48>(v2049)
  t234 = extract<47:40>(v2049)
  t235 = extract<39:32>(v2049)
  t236 = extract<31:24>(v2049)
  t237 = extract<23:16>(v2049)
  t238 = extract<15:8>(v2049)
  t239 = extract<31:0>(v2792)
  t240 = (v2796 & 0x1fffffff)
  t241 = extract<31:24>(v2799)
  t242 = extract<23:16>(v2799)
  t243 = extract<15:8>(v2799)
  t244 = extract<31:0>((0x1c8 + v2792))
  t245 = (v2816 & 0x1fffffff)
  t246 = extract<63:56>(v2792)
  t247 = extract<55:48>(v2792)
  t248 = extract<47:40>(v2792)
  t249 = extract<39:32>(v2792)
  t250 = extract<31:24>(v2792)
  t251 = extract<23:16>(v2792)
  t252 = extract<15:8>(v2792)
  t253 = extract<63:56>(v2842)
  t254 = extract<55:48>(v2842)
  t255 = extract<47:40>(v2842)
  t256 = extract<39:32>(v2842)
  t257 = extract<31:24>(v2842)
  t258 = extract<23:16>(v2842)
  t259 = extract<15:8>(v2842)
  t260 = extract<31:0>(v2842)
  t261 = (v2860 & 0x1fffffff)
  t262 = extract<31:24>(v2863)
  t263 = extract<23:16>(v2863)
  t264 = extract<15:8>(v2863)
  t265 = (v2819 - v2799)
  t266 = (v2888 + zext<?>(v2882))
  t267 = (v2891 & 0x1fffffff)
  t268 = extract<63:56>(v2926)
  t269 = extract<55:48>(v2926)
  t270 = extract<47:40>(v2926)
  t271 = extract<39:32>(v2926)
  t272 = extract<31:24>(v2926)
  t273 = extract<23:16>(v2926)
  t274 = extract<15:8>(v2926)
  t275 = (v2902 - v2863)
  t276 = (extract<7:0>(v2926) + zext<?>(v2946))
  t277 = zext<?>(v2962)
  t278 = extract<63:56>(v3495)
  t279 = extract<55:48>(v3495)
  t280 = extract<47:40>(v3495)
  t281 = extract<39:32>(v3495)
  t282 = extract<31:24>(v3495)
  t283 = extract<23:16>(v3495)
  t284 = extract<15:8>(v3495)
  t285 = extract<63:56>(v3508)
  t286 = extract<55:48>(v3508)
  t287 = extract<47:40>(v3508)
  t288 = extract<39:32>(v3508)
  t289 = extract<31:24>(v3508)
  t290 = extract<23:16>(v3508)
  t291 = extract<15:8>(v3508)
  t292 = extract<63:56>(v3534)
  t293 = extract<55:48>(v3534)
  t294 = extract<47:40>(v3534)
  t295 = extract<39:32>(v3534)
  t296 = extract<31:24>(v3534)
  t297 = extract<23:16>(v3534)
  t298 = extract<15:8>(v3534)
  t299 = extract<63:56>(v3547)
  t300 = extract<55:48>(v3547)
  t301 = extract<47:40>(v3547)
  t302 = extract<39:32>(v3547)
  t303 = extract<31:24>(v3547)
  t304 = extract<23:16>(v3547)
  t305 = extract<15:8>(v3547)
  t306 = extract<63:56>(v3573)
  t307 = extract<55:48>(v3573)
  t308 = extract<47:40>(v3573)
  t309 = extract<39:32>(v3573)
  t310 = extract<31:24>(v3573)
  t311 = extract<23:16>(v3573)
  t312 = extract<15:8>(v3573)
  t313 = extract<63:56>(v3586)
  t314 = extract<55:48>(v3586)
  t315 = extract<47:40>(v3586)
  t316 = extract<39:32>(v3586)
  t317 = extract<31:24>(v3586)
  t318 = extract<23:16>(v3586)
  t319 = extract<15:8>(v3586)
  t320 = extract<63:56>(v3599)
  t321 = extract<55:48>(v3599)
  t322 = extract<47:40>(v3599)
  t323 = extract<39:32>(v3599)
  t324 = extract<31:24>(v3599)
  t325 = extract<23:16>(v3599)
  t326 = extract<15:8>(v3599)
  t327 = extract<63:56>(v3612)
  t328 = extract<55:48>(v3612)
  t329 = extract<47:40>(v3612)
  t330 = extract<39:32>(v3612)
  t331 = extract<31:24>(v3612)
  t332 = extract<23:16>(v3612)
  t333 = extract<15:8>(v3612)
  t334 = extract<63:56>(v3625)
  t335 = extract<55:48>(v3625)
  t336 = extract<47:40>(v3625)
  t337 = extract<39:32>(v3625)
  t338 = extract<31:24>(v3625)
  t339 = extract<23:16>(v3625)
  t340 = extract<15:8>(v3625)
  t341 = extract<63:56>(v3638)
  t342 = extract<55:48>(v3638)
  t343 = extract<47:40>(v3638)
  t344 = extract<39:32>(v3638)
  t345 = extract<31:24>(v3638)
  t346 = extract<23:16>(v3638)
  t347 = extract<15:8>(v3638)
  t348 = extract<31:0>((v4150 + v4148))
  t349 = (v4152 & 0x3ffffff)
  t350 = (v4157 - 0x598)
  t351 = (extract<31:0>(v4167) + extract<31:0>(v4189))
  t352 = (v4191 & 0x3ffffff)
  t353 = (extract<31:0>(v4239) & extract<31:0>(v4189))
  t354 = (v4241 + extract<31:0>(v4218))
  t355 = extract<31:0>((0x418 + v4150))
  t356 = (v4660 & 0x1fffffff)
  t357 = (v4665 - v2799)
  t358 = (extract<31:0>(v4681) + zext<?>(v4675))
  t359 = (0x1fffffff & v4683)
  t360 = (v4692 - v2863)
  t361 = (extract<7:0>(v4722) + zext<?>(v4716))
  t362 = zext<?>(v4741)
  t363 = extract<63:56>(v5255)
  t364 = extract<55:48>(v5255)
  t365 = extract<47:40>(v5255)
  t366 = extract<39:32>(v5255)
  t367 = extract<31:24>(v5255)
  t368 = extract<23:16>(v5255)
  t369 = extract<15:8>(v5255)
  t370 = extract<63:56>(v5284)
  t371 = extract<55:48>(v5284)
  t372 = extract<47:40>(v5284)
  t373 = extract<39:32>(v5284)
  t374 = extract<31:24>(v5284)
  t375 = extract<23:16>(v5284)
  t376 = extract<15:8>(v5284)
  t377 = extract<31:0>(v7526)
  t378 = (v7528 & 0x16aa244)
  t379 = (v7531 + v7531)
  t380 = extract<31:0>((v7526 + v7548))
  t381 = (v7550 & 0x3ffffff)
  t382 = -(v7539)
  t383 = extract<31:0>((v7526 + v7564))
  t384 = (v7572 + 0x36aa244)
  t385 = (v7575 & 0x3ffffff)
  t386 = (extract<31:0>(v7607) & 0x2585369)
  t387 = (v7555 - 0x36aa244)
  t388 = (v7584 - v7555)
  t389 = (extract<31:0>(v7596) + extract<31:0>(v7637))
  t390 = extract<31:0>((v7657 + v7665))
  t391 = (v7667 & 0x3ffffff)
  t392 = (v7667 - v7614)
  t393 = (v7680 - extract<31:0>(v7654))
  t394 = (0x3ffffff & v7689)
  t395 = (extract<31:0>(v7731) & 0x7fc)
  t396 = (v7656 & 0x3ffffff)
  t397 = (extract<31:0>(v7760) & extract<31:0>(v7637))
  t398 = (v7672 - 0x12c29b4)
  t399 = (extract<31:0>(v7785) | v7762)
  t400 = (v7614 + extract<31:0>(v7654))
  t401 = -(v7795)
  t402 = (v7804 & 0x3ffffff)
  t403 = (extract<31:0>(v7827) & extract<31:0>(v7654))
  t404 = (v7698 - v7672)
  t405 = (extract<31:0>(v7852) | v7829)
  t406 = (v7854 | v7738)
  t407 = (v7787 + extract<31:0>(v7724))
  t408 = (v7870 - v7862)
  t409 = (v7879 + 0xbfe)
  t410 = extract<63:56>(v8214)
  t411 = extract<55:48>(v8214)
  t412 = extract<47:40>(v8214)
  t413 = extract<39:32>(v8214)
  t414 = extract<31:24>(v8214)
  t415 = extract<23:16>(v8214)
  t416 = extract<15:8>(v8214)
  t417 = extract<63:56>(v8390)
  t418 = extract<55:48>(v8390)
  t419 = extract<47:40>(v8390)
  t420 = extract<39:32>(v8390)
  t421 = extract<31:24>(v8390)
  t422 = extract<23:16>(v8390)
  t423 = extract<15:8>(v8390)
  t424 = extract<63:56>(v8436)
  t425 = extract<55:48>(v8436)
  t426 = extract<47:40>(v8436)
  t427 = extract<39:32>(v8436)
  t428 = extract<31:24>(v8436)
  t429 = extract<23:16>(v8436)
  t430 = extract<15:8>(v8436)
  t431 = extract<63:56>(v8416)
  t432 = extract<55:48>(v8416)
  t433 = extract<47:40>(v8416)
  t434 = extract<39:32>(v8416)
  t435 = extract<31:24>(v8416)
  t436 = extract<23:16>(v8416)
  t437 = extract<15:8>(v8416)
  t438 = extract<63:56>(v8804)
  t439 = extract<55:48>(v8804)
  t440 = extract<47:40>(v8804)
  t441 = extract<39:32>(v8804)
  t442 = extract<31:24>(v8804)
  t443 = extract<23:16>(v8804)
  t444 = extract<15:8>(v8804)
  t445 = extract<63:56>(v9030)
  t446 = extract<55:48>(v9030)
  t447 = extract<47:40>(v9030)
  t448 = extract<39:32>(v9030)
  t449 = extract<31:24>(v9030)
  t450 = extract<23:16>(v9030)
  t451 = extract<15:8>(v9030)
  t452 = extract<63:56>(v9358)
  t453 = extract<55:48>(v9358)
  t454 = extract<47:40>(v9358)
  t455 = extract<39:32>(v9358)
  t456 = extract<31:24>(v9358)
  t457 = extract<23:16>(v9358)
  t458 = extract<15:8>(v9358)
  t459 = extract<63:56>(v9389)
  t460 = extract<55:48>(v9389)
  t461 = extract<47:40>(v9389)
  t462 = extract<39:32>(v9389)
  t463 = extract<31:24>(v9389)
  t464 = extract<23:16>(v9389)
  t465 = extract<15:8>(v9389)
  t466 = extract<63:56>(v9424)
  t467 = extract<55:48>(v9424)
  t468 = extract<47:40>(v9424)
  t469 = extract<39:32>(v9424)
  t470 = extract<31:24>(v9424)
  t471 = extract<23:16>(v9424)
  t472 = extract<15:8>(v9424)
  t473 = extract<63:56>(v9741)
  t474 = extract<55:48>(v9741)
  t475 = extract<47:40>(v9741)
  t476 = extract<39:32>(v9741)
  t477 = extract<31:24>(v9741)
  t478 = extract<23:16>(v9741)
  t479 = extract<15:8>(v9741)
  t480 = extract<63:56>(v10081)
  t481 = extract<55:48>(v10081)
  t482 = extract<47:40>(v10081)
  t483 = extract<39:32>(v10081)
  t484 = extract<31:24>(v10081)
  t485 = extract<23:16>(v10081)
  t486 = extract<15:8>(v10081)
  t487 = extract<63:56>(v10111)
  t488 = extract<55:48>(v10111)
  t489 = extract<47:40>(v10111)
  t490 = extract<39:32>(v10111)
  t491 = extract<31:24>(v10111)
  t492 = extract<23:16>(v10111)
  t493 = extract<15:8>(v10111)
  t494 = extract<7:0>(v10252)
  t495 = (0x2 * extract<7:0>(v10252))
  t496 = (0x3 * extract<7:0>(v10252))
  t497 = (0x4 * extract<7:0>(v10252))
  t498 = (0x5 * extract<7:0>(v10252))
  t499 = (0x6 * extract<7:0>(v10252))
  t500 = (0x7 * extract<7:0>(v10252))
  t501 = (0x8 * extract<7:0>(v10252))
  t502 = (0x9 * extract<7:0>(v10252))
  t503 = (0xa * extract<7:0>(v10252))
  t504 = (0xb * extract<7:0>(v10252))
  t505 = (0xc * extract<7:0>(v10252))
  t506 = (0xd * extract<7:0>(v10252))
  t507 = (0xe * extract<7:0>(v10252))
  t508 = (0xf * extract<7:0>(v10252))
  t509 = (0x10 * extract<7:0>(v10252))
  t510 = (0x11 * extract<7:0>(v10252))
  t511 = (0x12 * extract<7:0>(v10252))
  t512 = (0x13 * extract<7:0>(v10252))
  t513 = (0x14 * extract<7:0>(v10252))
  t514 = (0x15 * extract<7:0>(v10252))
  t515 = (0x16 * extract<7:0>(v10252))
  t516 = (0x17 * extract<7:0>(v10252))
  t517 = (0x18 * extract<7:0>(v10252))
  t518 = (0x19 * extract<7:0>(v10252))
  t519 = (0x1a * extract<7:0>(v10252))
  t520 = (0x1b * extract<7:0>(v10252))
  t521 = (0x1c * extract<7:0>(v10252))
  t522 = (0x1d * extract<7:0>(v10252))
  t523 = (0x1e * extract<7:0>(v10252))
  t524 = (0x1f * extract<7:0>(v10252))
  t525 = (0x20 * extract<7:0>(v10252))
  t526 = (0x21 * extract<7:0>(v10252))
  t527 = (0x22 * extract<7:0>(v10252))
  t528 = (0x23 * extract<7:0>(v10252))
  t529 = (0x24 * extract<7:0>(v10252))
  t530 = (0x25 * extract<7:0>(v10252))
  t531 = (0x26 * extract<7:0>(v10252))
  t532 = (0x27 * extract<7:0>(v10252))
  t533 = (0x28 * extract<7:0>(v10252))
  t534 = (0x29 * extract<7:0>(v10252))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1401ae286: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141fa3efc: mov rbp, rsp
    rbp = v2770;

    // 0x141fa3f06: mov rcx, qword ptr [r12 + 0x158]
    rcx = v2059;

    // 0x141fa3f13: mov eax, ecx
    rax = t1;

    // 0x141fa3f15: and eax, esi
    rax = t2;

    // 0x141fa3f17: mov edx, eax
    rdx = t2;

    // 0x141fa3f1c: lea eax, [rcx + 0x1c8]
    rax = t3;

    // 0x141fa3f22: and eax, esi
    rax = t4;

    // 0x141fa3f24: mov r8, rcx
    r8 = v2792;

    // 0x141fa3f27: mov r9, rcx
    r9 = v2792;

    // 0x141fa3f31: shr r8, 0x1d
    r8 = t5;

    // 0x141fa3f39: mov ecx, r8d
    rcx = t6;

    // 0x141fa3f3c: and ecx, esi
    rcx = t7;

    // 0x141fa3f3e: mov edi, ecx
    rdi = t7;

    // 0x141fa3f45: mov ecx, r8d
    rcx = t8;

    // 0x141fa3f48: adc ecx, 0
    rcx = t9;

    // 0x141fa3f4b: mov edx, ecx
    rdx = t9;

    // 0x141fa3f4d: and edx, esi
    rdx = t10;

    // 0x141fa3f4f: shl rcx, 0x1d
    rcx = t11;

    // 0x141fa3f53: or rax, rcx
    rax = t12;

    // 0x141fa3f56: mov rcx, r9
    rcx = v2829;

    // 0x141fa3f59: shr rcx, 0x3a
    rcx = t13;

    // 0x141fa3f63: adc cl, 0
    rcx = t14;

    // 0x141fa3f66: mov rdi, qword ptr [r12 + 0x198]
    rdi = v2731;

    // 0x141fa3f6e: movzx ecx, cl
    rcx = t15;

    // 0x141fa3f71: shl rcx, 0x3a
    rcx = t16;

    // 0x141fa3f7f: and rax, rdx
    rax = t17;

    // 0x141fa3f82: or rax, rcx
    rax = t18;

    // 0x141fa3fb0: mov rsi, rdx
    rsi = v3036;

    // 0x141fa3fe6: mov rcx, rdx
    rcx = v3098;

    // 0x141fa3fe9: or rcx, rsi
    rcx = v3038;

    // 0x141fa3ff3: sub r9, rax
    r9 = t19;

    // 0x141fa3ff6: imul r9, rcx
    r9 = v3122;

    // 0x141fa401a: mov rcx, rdi
    rcx = v2960;

    // 0x141fa4031: mov r8, rcx
    r8 = v3165;

    // 0x141fa4038: mov rcx, qword ptr [r12 + 0xa8]
    rcx = v2315;

    // 0x141fa4055: mov rsi, qword ptr [r12 + 0xf0]
    rsi = v2406;

    // 0x141fa4067: mov r14, rsi
    r14 = v3244;

    // 0x141fa406a: xor r14, rbx
    r14 = v3246;

    // 0x141fa4071: mov rdx, r14
    rdx = v3257;

    // 0x141fa4083: mov r10, r14
    r10 = v3257;

    // 0x141fa40af: mov rbx, rsi
    rbx = v3244;

    // 0x141fa40b2: xor rbx, rdi
    rbx = v3328;

    // 0x141fa40b9: mov rdx, rbx
    rdx = v3339;

    // 0x141fa40c0: mov r14, rbx
    r14 = v3339;

    // 0x141fa40e2: mov rdi, r14
    rdi = v3379;

    // 0x141fa4101: mov r14, rsi
    r14 = v3244;

    // 0x141fa4104: xor r14, r10
    r14 = v3421;

    // 0x141fa410b: mov rdx, r14
    rdx = v3432;

    // 0x141fa4112: mov r15, r12
    r15 = v2673;

    // 0x141fa4115: mov r12, r14
    r12 = v3432;

    // 0x141fa412e: mov rcx, qword ptr [r15]
    rcx = v2710;

    // 0x141fa4138: mov rcx, qword ptr [r15 + 8]
    rcx = v2048;

    // 0x141fa4140: mov rcx, qword ptr [r15 + 0x30]
    rcx = v2050;

    // 0x141fa4156: mov rcx, qword ptr [r15 + 0x50]
    rcx = v2054;

    // 0x141fa4161: mov rcx, qword ptr [r15 + 0x88]
    rcx = v2058;

    // 0x141fa416f: mov rcx, qword ptr [r15 + 0xc0]
    rcx = v2390;

    // 0x141fa417d: mov rcx, qword ptr [r15 + 0xe8]
    rcx = v2051;

    // 0x141fa418b: mov rcx, qword ptr [r15 + 0xf8]
    rcx = v2053;

    // 0x141fa4199: mov rcx, qword ptr [r15 + 0x100]
    rcx = v2055;

    // 0x141fa41a7: mov rcx, qword ptr [r15 + 0x120]
    rcx = v2057;

    // 0x141fa41b5: mov rcx, qword ptr [r15 + 0x150]
    rcx = v2403;

    // 0x141fa41c3: mov rcx, qword ptr [r15 + 0x170]
    rcx = v2049;

    // 0x141fa420c: mov r9, rsi
    r9 = v3244;

    // 0x141fa420f: mov r14, rsi
    r14 = v3244;

    // 0x141fa4216: xor r9, rax
    r9 = v3721;

    // 0x141fa421d: mov rdx, r9
    rdx = v3745;

    // 0x141fa4224: mov r10, r9
    r10 = v3745;

    // 0x141fa425f: mov rdi, rcx
    rdi = v3819;

    // 0x141fa4262: add r8, r11
    r8 = v3385;

    // 0x141fa4265: mov r15, qword ptr [rbp - 0x18]
    r15 = v3167;

    // 0x141fa4274: mov rdx, qword ptr [r8 + rsi]
    rdx = v3244;

    // 0x141fa4287: mov rcx, rdx
    rcx = v3848;

    // 0x141fa428a: mov r9, rdx
    r9 = v3848;

    // 0x141fa42a1: mov rax, rcx
    rax = v3902;

    // 0x141fa42a8: or rbx, rax
    rbx = v3856;

    // 0x141fa42ab: mov rax, r9
    rax = v3865;

    // 0x141fa42dd: add rbx, rax
    rbx = v3979;

    // 0x141fa42e0: mov r9, rdi
    r9 = v3830;

    // 0x141fa42eb: add rbx, r11
    rbx = v3385;

    // 0x141fa42f8: mov r11, qword ptr [rbp - 0x40]
    r11 = v3165;

    // 0x141fa42ff: mov rdx, qword ptr [rbp - 0x10]
    rdx = v3202;

    // 0x141fa4303: mov rdi, qword ptr [rbp - 0x88]
    rdi = v3560;

    // 0x141fa4334: mov rcx, rdi
    rcx = v4033;

    // 0x141fa434e: add rsi, rdx
    rsi = v4109;

    // 0x141fa4365: mov r10, qword ptr [rbp - 0xe8]
    r10 = v2792;

    // 0x141fa436c: lea edi, [r10 + rax]
    rdi = t20;

    // 0x141fa4375: and edi, ecx
    rdi = t21;

    // 0x141fa4377: mov rcx, r10
    rcx = v4150;

    // 0x141fa437a: shr rcx, 0x1a
    rcx = t22;

    // 0x141fa4382: setb dl
    rdx = t23;

    // 0x141fa4385: add ecx, edx
    rcx = t24;

    // 0x141fa4387: mov rax, rcx
    rax = v4192;

    // 0x141fa438a: shl rax, 0x1a
    rax = t25;

    // 0x141fa438e: or rdi, rax
    rdi = t26;

    // 0x141fa4391: mov rax, r10
    rax = v4150;

    // 0x141fa4394: shr rax, 0x34
    rax = t27;

    // 0x141fa43a1: sete r9b
    r9 = t28;

    // 0x141fa43a5: and r9d, edx
    r9 = t29;

    // 0x141fa43a8: add r9d, eax
    r9 = t30;

    // 0x141fa43ab: shl r9, 0x34
    r9 = t31;

    // 0x141fa43b9: and rdi, rax
    rdi = t32;

    // 0x141fa43bc: sub rdi, r8
    rdi = t33;

    // 0x141fa43bf: add rdi, r9
    rdi = t34;

    // 0x141fa43d0: mov r9, rcx
    r9 = v4290;

    // 0x141fa43d3: mov r8, rcx
    r8 = v4290;

    // 0x141fa43d6: xor r9, rax
    r9 = v4292;

    // 0x141fa43dd: mov rdx, r9
    rdx = v4305;

    // 0x141fa43e7: mov r15, r11
    r15 = v4022;

    // 0x141fa43f0: mov r14, r9
    r14 = v4305;

    // 0x141fa440f: mov r12, r8
    r12 = v4296;

    // 0x141fa4412: xor r12, r9
    r12 = v4368;

    // 0x141fa4419: mov rdx, r12
    rdx = v4379;

    // 0x141fa4420: mov rsi, r12
    rsi = v4379;

    // 0x141fa4456: mov r12, r8
    r12 = v4296;

    // 0x141fa4459: xor r12, r14
    r12 = v4439;

    // 0x141fa4460: mov rdx, r12
    rdx = v4461;

    // 0x141fa4467: mov r13, r12
    r13 = v4461;

    // 0x141fa44ae: mov r12, r8
    r12 = v4296;

    // 0x141fa44b1: xor r12, r9
    r12 = v4552;

    // 0x141fa44b8: mov rdx, r12
    rdx = v4563;

    // 0x141fa44bf: mov r13, r12
    r13 = v4563;

    // 0x141fa44fe: add rdi, r8
    rdi = v4650;

    // 0x141fa4501: lea r12d, [r10 + 0x418]
    r12 = t35;

    // 0x141fa450d: and r12d, ecx
    r12 = t36;

    // 0x141fa4514: mov rax, qword ptr [rbp - 0x28]
    rax = v2842;

    // 0x141fa4518: adc eax, 0
    rax = t37;

    // 0x141fa451b: and ecx, eax
    rcx = t38;

    // 0x141fa451d: shl rax, 0x1d
    rax = t39;

    // 0x141fa4521: or r12, rax
    r12 = t40;

    // 0x141fa4527: mov rax, qword ptr [rbp - 0x20]
    rax = v2926;

    // 0x141fa452b: adc al, 0
    rax = t41;

    // 0x141fa4537: and r12, rcx
    r12 = t42;

    // 0x141fa453a: movzx r9d, al
    r9 = t43;

    // 0x141fa4548: mov rdx, qword ptr [rbp - 0x68]
    rdx = v3244;

    // 0x141fa454c: mov r13, rdx
    r13 = v4747;

    // 0x141fa454f: xor r13, r11
    r13 = v4745;

    // 0x141fa4556: mov rsi, r13
    rsi = v4758;

    // 0x141fa455d: mov r10, r15
    r10 = v4320;

    // 0x141fa4568: mov r14, r13
    r14 = v4758;

    // 0x141fa4576: shl r9, 0x3a
    r9 = t44;

    // 0x141fa457a: or r12, r9
    r12 = t45;

    // 0x141fa458e: mov r13, rdx
    r13 = v4747;

    // 0x141fa4591: xor r13, r9
    r13 = v4833;

    // 0x141fa4598: mov rsi, r13
    rsi = v4844;

    // 0x141fa459f: mov r11, r13
    r11 = v4844;

    // 0x141fa45ce: mov rsi, rdx
    rsi = v4747;

    // 0x141fa45d1: xor rsi, r9
    rsi = v4904;

    // 0x141fa45d8: mov rax, rsi
    rax = v4915;

    // 0x141fa45df: mov r11, rsi
    r11 = v4915;

    // 0x141fa4604: mov r11, r8
    r11 = v4650;

    // 0x141fa4607: sub r11, r12
    r11 = t46;

    // 0x141fa461e: xor rdx, r8
    rdx = v5001;

    // 0x141fa4625: mov rax, rdx
    rax = v5010;

    // 0x141fa462c: mov r13, rdx
    r13 = v5010;

    // 0x141fa4666: sub r12, rdi
    r12 = t47;

    // 0x141fa4669: add r12, r11
    r12 = v5097;

    // 0x141fa46a2: add rdx, rcx
    rdx = v5132;

    // 0x141fa46a5: mov rax, qword ptr [rbp - 0x88]
    rax = v3560;

    // 0x141fa46c3: mov rax, qword ptr [rbp - 0x98]
    rax = v4133;

    // 0x141fa46ca: mov rax, qword ptr [rax + rcx]
    rax = v3244;

    // 0x141fa46d2: mov r9, qword ptr [rbp - 0x58]
    r9 = v3068;

    // 0x141fa46d6: imul r12, r9
    r12 = v5105;

    // 0x141fa46dd: lea rax, [rdi + r12]
    rax = t48;

    // 0x141fa46e1: sub rcx, r12
    rcx = t49;

    // 0x141fa46e4: sub rdx, r12
    rdx = t50;

    // 0x141fa46e7: mov r11, qword ptr [rbp - 0x30]
    r11 = v3036;

    // 0x141fa46eb: imul rcx, r11
    rcx = v5233;

    // 0x141fa46ef: add rax, rcx
    rax = t51;

    // 0x141fa46f9: sub rdx, rcx
    rdx = t52;

    // 0x141fa4706: add rax, rdx
    rax = t53;

    // 0x141fa471a: mov rdi, qword ptr [rbp - 0x60]
    rdi = v3217;

    // 0x141fa473a: lea rbx, [rcx + r8]
    rbx = v5336;

    // 0x141fa474f: mov rdx, r8
    rdx = v5340;

    // 0x141fa4769: add rax, rsi
    rax = v5381;

    // 0x141fa476c: sub rax, rcx
    rax = v5389;

    // 0x141fa477c: imul rsi, r9
    rsi = v5407;

    // 0x141fa4780: mov r12, r9
    r12 = v5217;

    // 0x141fa4793: mov r9, rdi
    r9 = v5312;

    // 0x141fa4796: sub rax, rcx
    rax = v5430;

    // 0x141fa47ce: add rax, rdx
    rax = v5497;

    // 0x141fa47d1: sub rax, rcx
    rax = v5505;

    // 0x141fa47da: imul rdi, r11
    rdi = v5458;

    // 0x141fa47f5: mov r13, rcx
    r13 = v5570;

    // 0x141fa4822: imul rcx, r12
    rcx = v5608;

    // 0x141fa4846: imul rdx, r11
    rdx = v5647;

    // 0x141fa4857: mov r11, r10
    r11 = v4771;

    // 0x141fa4884: mov rdi, qword ptr [rbp - 0x18]
    rdi = v3167;

    // 0x141fa488c: add rax, rsi
    rax = v5714;

    // 0x141fa48a0: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v4296;

    // 0x141fa48a7: xor rcx, rax
    rcx = v5747;

    // 0x141fa48ae: mov rsi, rcx
    rsi = v5758;

    // 0x141fa48b5: mov rdx, rcx
    rdx = v5758;

    // 0x141fa48b8: mov r8, rcx
    r8 = v5758;

    // 0x141fa48ee: mov r9, qword ptr [rbp - 0x68]
    r9 = v3244;

    // 0x141fa48f2: xor r9, rdx
    r9 = v5821;

    // 0x141fa48f9: mov rsi, r9
    rsi = v5832;

    // 0x141fa4900: mov r10, r9
    r10 = v5832;

    // 0x141fa491d: mov r14, r12
    r14 = v5419;

    // 0x141fa4930: sub r9, rax
    r9 = v5898;

    // 0x141fa493a: imul r9, rcx
    r9 = v5900;

    // 0x141fa493e: add r9, rax
    r9 = v5921;

    // 0x141fa494e: mov rbx, rax
    rbx = v5935;

    // 0x141fa495f: mov r11, qword ptr [rbp - 0xd8]
    r11 = v3521;

    // 0x141fa4966: mov rdx, r11
    rdx = v5958;

    // 0x141fa4970: mov rsi, rdx
    rsi = v5969;

    // 0x141fa4977: mov r10, rdx
    r10 = v5969;

    // 0x141fa4982: shr r10, cl
    r10 = v5986;

    // 0x141fa4996: mov rdx, r11
    rdx = v5958;

    // 0x141fa4999: mov r8, r11
    r8 = v5958;

    // 0x141fa49a3: mov rsi, rdx
    rsi = v6026;

    // 0x141fa49aa: mov r11, rdx
    r11 = v6026;

    // 0x141fa49bf: mov r12, qword ptr [rbp - 0x20]
    r12 = v5284;

    // 0x141fa49d2: mov rax, qword ptr [rbp - 0x28]
    rax = v5075;

    // 0x141fa49dd: mov rdi, r14
    rdi = v5887;

    // 0x141fa4a08: mov rdx, r8
    rdx = v6017;

    // 0x141fa4a12: mov rsi, rdx
    rsi = v6162;

    // 0x141fa4a19: mov r11, rdx
    r11 = v6162;

    // 0x141fa4a50: mov r11, r8
    r11 = v6017;

    // 0x141fa4a5a: mov rsi, r11
    rsi = v6250;

    // 0x141fa4a61: mov r13, r11
    r13 = v6250;

    // 0x141fa4a93: mov rdi, rcx
    rdi = v6322;

    // 0x141fa4aa4: mov rdx, r8
    rdx = v6017;

    // 0x141fa4aae: mov rsi, rdx
    rsi = v6353;

    // 0x141fa4ab5: mov r14, rdx
    r14 = v6353;

    // 0x141fa4ad4: add rbx, r9
    rbx = v5925;

    // 0x141fa4ad7: mov rax, r14
    rax = v6397;

    // 0x141fa4aee: add r14, rbx
    r14 = v6415;

    // 0x141fa4afb: mov r15, qword ptr [rbp - 0x68]
    r15 = v3244;

    // 0x141fa4aff: mov r9, r15
    r9 = v6457;

    // 0x141fa4b02: xor r9, rax
    r9 = v6455;

    // 0x141fa4b09: mov rsi, r9
    rsi = v6468;

    // 0x141fa4b10: mov rdi, qword ptr [rbp - 0x40]
    rdi = v3165;

    // 0x141fa4b1c: mov r10, r9
    r10 = v6468;

    // 0x141fa4b36: mov rbx, r15
    rbx = v6457;

    // 0x141fa4b39: xor rbx, r11
    rbx = v6527;

    // 0x141fa4b40: mov rsi, rbx
    rsi = v6538;

    // 0x141fa4b47: mov r9, rbx
    r9 = v6538;

    // 0x141fa4b6c: mov r11, r15
    r11 = v6457;

    // 0x141fa4b6f: xor r11, rax
    r11 = v6593;

    // 0x141fa4b76: mov rsi, r11
    rsi = v6604;

    // 0x141fa4b7d: mov rbx, r11
    rbx = v6604;

    // 0x141fa4bae: mov rsi, rdi
    rsi = v6481;

    // 0x141fa4bbc: mov rdi, qword ptr [rbp - 0x30]
    rdi = v3036;

    // 0x141fa4bd8: imul rbx, rsi
    rbx = v6699;

    // 0x141fa4bdf: mov rax, qword ptr [rbp - 0x98]
    rax = v5255;

    // 0x141fa4be6: mov rax, qword ptr [r12 + rax]
    rax = v3244;

    // 0x141fa4bfb: mov r9, r15
    r9 = v6457;

    // 0x141fa4bfe: xor r9, r8
    r9 = v6748;

    // 0x141fa4c05: mov rsi, r9
    rsi = v6759;

    // 0x141fa4c0c: mov r11, r9
    r11 = v6759;

    // 0x141fa4c19: mov rcx, qword ptr [rbp - 0x10]
    rcx = v5541;

    // 0x141fa4c1d: mov rsi, qword ptr [rbp - 0x110]
    rsi = v5728;

    // 0x141fa4c24: mov r12, qword ptr [rbp - 0x90]
    r12 = v6076;

    // 0x141fa4c5a: mov r8, r15
    r8 = v6457;

    // 0x141fa4c5d: xor r8, rdi
    r8 = v6853;

    // 0x141fa4c64: mov rsi, r8
    rsi = v6864;

    // 0x141fa4c6b: mov r9, r8
    r9 = v6864;

    // 0x141fa4c75: shr r9, cl
    r9 = v6881;

    // 0x141fa4ca9: mov r11, qword ptr [rbp - 0x50]
    r11 = v5204;

    // 0x141fa4cad: mov rsi, r11
    rsi = v6963;

    // 0x141fa4cb0: xor rsi, r8
    rsi = v6961;

    // 0x141fa4cb7: mov rdx, rsi
    rdx = v6974;

    // 0x141fa4cbe: mov rax, rsi
    rax = v6974;

    // 0x141fa4cdd: mov r10, r11
    r10 = v6963;

    // 0x141fa4ce0: mov r13, r11
    r13 = v6963;

    // 0x141fa4ce3: xor r10, r9
    r10 = v7016;

    // 0x141fa4cea: mov rdx, r10
    rdx = v7029;

    // 0x141fa4cf1: mov rsi, r10
    rsi = v7029;

    // 0x141fa4d17: xor r11, r10
    r11 = v7084;

    // 0x141fa4d1e: mov rdx, r11
    rdx = v7093;

    // 0x141fa4d25: mov r8, r11
    r8 = v7093;

    // 0x141fa4d54: mov r10, r13
    r10 = v7020;

    // 0x141fa4d57: xor r10, rax
    r10 = v7153;

    // 0x141fa4d5e: mov rdx, r10
    rdx = v7164;

    // 0x141fa4d65: mov r11, r10
    r11 = v7164;

    // 0x141fa4d9e: mov r9, qword ptr [rbp - 0x18]
    r9 = v3167;

    // 0x141fa4da9: lea rax, [rbx + rdi]
    rax = v6720;

    // 0x141fa4dd3: mov r12, r8
    r12 = v7306;

    // 0x141fa4dd6: mov rcx, r9
    rcx = v7244;

    // 0x141fa4de5: mov r11, rcx
    r11 = v7319;

    // 0x141fa4df2: mov r9, qword ptr [rbp - 0x68]
    r9 = v3244;

    // 0x141fa4df6: xor r9, r8
    r9 = v7328;

    // 0x141fa4dfd: mov rdx, r9
    rdx = v7339;

    // 0x141fa4e04: mov r10, r9
    r10 = v7339;

    // 0x141fa4e2b: mov rcx, r10
    rcx = v7401;

    // 0x141fa4e34: sub rcx, rdi
    rcx = v7429;

    // 0x141fa4e37: sub rcx, rsi
    rcx = v7437;

    // 0x141fa4e4e: add rax, rsi
    rax = v7463;

    // 0x141fa4e62: add rcx, rdx
    rcx = v7481;

    // 0x141fa4e73: mov r12, qword ptr [rbp - 0x80]
    r12 = v3495;

    // 0x141fa4e77: imul r15, r12
    r15 = t54;

    // 0x141fa4e85: imul r12, rbx
    r12 = t55;

    // 0x141fa4e89: mov r9, qword ptr [rbp - 0xe0]
    r9 = v3547;

    // 0x141fa4e90: mov eax, r9d
    rax = t56;

    // 0x141fa4e93: and eax, 0x16aa244
    rax = t57;

    // 0x141fa4e98: add eax, eax
    rax = t58;

    // 0x141fa4e9f: lea r8d, [r9 + rdx]
    r8 = t59;

    // 0x141fa4ea8: and r8d, ecx
    r8 = t60;

    // 0x141fa4eab: neg eax
    rax = t61;

    // 0x141fa4ead: lea edi, [r9 + rax]
    rdi = t62;

    // 0x141fa4eb1: add edi, 0x36aa244
    rdi = t63;

    // 0x141fa4eb7: and edi, ecx
    rdi = t64;

    // 0x141fa4ebf: mov rsi, r9
    rsi = v7526;

    // 0x141fa4ec2: shr rsi, 0x1a
    rsi = t65;

    // 0x141fa4ec6: mov rcx, r9
    rcx = v7526;

    // 0x141fa4ec9: mov rax, r9
    rax = v7526;

    // 0x141fa4ecc: shr rcx, 0x19
    rcx = t66;

    // 0x141fa4ed0: and ecx, 0x2585369
    rcx = t67;

    // 0x141fa4edc: setb r11b
    r11 = t68;

    // 0x141fa4ee5: seta dl
    rdx = t69;

    // 0x141fa4ee8: add esi, r11d
    rsi = t70;

    // 0x141fa4ef1: lea r8d, [rsi + r14]
    r8 = t71;

    // 0x141fa4ef5: mov r9d, r8d
    r9 = t71;

    // 0x141fa4ef8: and r9d, r10d
    r9 = t72;

    // 0x141fa4efb: sub r8d, ecx
    r8 = t73;

    // 0x141fa4efe: sub r8d, edx
    r8 = t74;

    // 0x141fa4f01: and r10d, r8d
    r10 = t75;

    // 0x141fa4f04: shl r8, 0x1a
    r8 = t76;

    // 0x141fa4f08: or rdi, r8
    rdi = t77;

    // 0x141fa4f0b: mov r8, rax
    r8 = v7605;

    // 0x141fa4f0e: mov r13, rax
    r13 = v7605;

    // 0x141fa4f11: shr r13, 0x34
    r13 = t78;

    // 0x141fa4f15: shr r8, 0x33
    r8 = t79;

    // 0x141fa4f19: and r8d, 0x7fc
    r8 = t80;

    // 0x141fa4f28: sete al
    rax = t81;

    // 0x141fa4f2b: and eax, r11d
    rax = t82;

    // 0x141fa4f33: setb sil
    rsi = t83;

    // 0x141fa4f37: or esi, eax
    rsi = t84;

    // 0x141fa4f39: add ecx, edx
    rcx = t85;

    // 0x141fa4f3b: neg ecx
    rcx = t86;

    // 0x141fa4f45: sete al
    rax = t87;

    // 0x141fa4f48: and eax, edx
    rax = t88;

    // 0x141fa4f4f: seta cl
    rcx = t89;

    // 0x141fa4f52: or ecx, eax
    rcx = t90;

    // 0x141fa4f54: or ecx, r8d
    rcx = t91;

    // 0x141fa4f57: add esi, r13d
    rsi = t92;

    // 0x141fa4f5a: sub esi, ecx
    rsi = t93;

    // 0x141fa4f66: and rdi, rax
    rdi = t94;

    // 0x141fa4f69: add esi, 0xbfe
    rsi = t95;

    // 0x141fa4f6f: shl rsi, 0x34
    rsi = t96;

    // 0x141fa4f73: add rdi, r12
    rdi = t97;

    // 0x141fa4f76: add rdi, rsi
    rdi = t98;

    // 0x141fa4f7c: imul rbx, qword ptr [rbp - 0x80]
    rbx = t99;

    // 0x141fa4f86: mov r13, r12
    r13 = v7522;

    // 0x141fa4f89: sub r13, rdi
    r13 = v7944;

    // 0x141fa4f8c: add r13, qword ptr [rbp - 0x58]
    r13 = v7946;

    // 0x141fa4f90: imul r13, qword ptr [rbp - 0x38]
    r13 = v7954;

    // 0x141fa4f95: lea rax, [rdi + r13]
    rax = v7962;

    // 0x141fa4f99: sub rbx, rax
    rbx = t100;

    // 0x141fa4f9c: sub r12, rax
    r12 = t101;

    // 0x141fa4f9f: neg rax
    rax = t102;

    // 0x141fa4fa2: mov r8, qword ptr [rbp - 0x28]
    r8 = v6093;

    // 0x141fa4faa: sub rbx, rax
    rbx = v7968;

    // 0x141fa4fad: mov r14, qword ptr [rbp - 0x40]
    r14 = v3165;

    // 0x141fa4fba: mov rdx, qword ptr [rbp - 0x50]
    rdx = v5204;

    // 0x141fa4fc1: mov rcx, rbx
    rcx = v7998;

    // 0x141fa4fc4: mov r9, qword ptr [rbp - 0x20]
    r9 = v6322;

    // 0x141fa4fcc: add rdx, r12
    rdx = v7976;

    // 0x141fa4fcf: mov rsi, qword ptr [rbp - 0x100]
    rsi = v3612;

    // 0x141fa4fd6: add rsi, r12
    rsi = t103;

    // 0x141fa4fd9: sub rsi, rax
    rsi = v8052;

    // 0x141fa4fdc: sub rsi, rcx
    rsi = v8060;

    // 0x141fa4fdf: mov r10, qword ptr [rbp - 0x48]
    r10 = v6707;

    // 0x141fa4fe3: imul rsi, r10
    rsi = v8068;

    // 0x141fa4fe7: sub rdx, rax
    rdx = v8042;

    // 0x141fa4fea: sub rdx, rcx
    rdx = v8082;

    // 0x141fa4fed: add rcx, rsi
    rcx = v8078;

    // 0x141fa4ff0: sub rdx, rsi
    rdx = t104;

    // 0x141fa4ff3: add rdi, r15
    rdi = v7516;

    // 0x141fa4ff6: add rdi, r13
    rdi = t105;

    // 0x141fa4ff9: add rdi, rax
    rdi = v8122;

    // 0x141fa4ffc: sub rbx, rcx
    rbx = t106;

    // 0x141fa4fff: add rdi, rcx
    rdi = t107;

    // 0x141fa5002: mov rax, rbx
    rax = v8138;

    // 0x141fa5005: mov r11, qword ptr [rbp - 0x30]
    r11 = v6899;

    // 0x141fa500d: sub rdx, rax
    rdx = v8106;

    // 0x141fa5010: sub rbx, rax
    rbx = v8138;

    // 0x141fa5013: add rdi, rax
    rdi = v8146;

    // 0x141fa5016: mov r15, qword ptr [rbp - 0x10]
    r15 = v7275;

    // 0x141fa501e: sub rbx, rdx
    rbx = v8170;

    // 0x141fa5021: add rdi, rdx
    rdi = v8178;

    // 0x141fa5024: mov r12, qword ptr [rbp - 0x18]
    r12 = v7372;

    // 0x141fa502c: add rdi, rbx
    rdi = v8200;

    // 0x141fa503c: mov rsi, qword ptr [rbp - 0x118]
    rsi = v3508;

    // 0x141fa5043: sub rsi, rax
    rsi = t108;

    // 0x141fa5050: add rsi, rcx
    rsi = t109;

    // 0x141fa5061: or rbx, r11
    rbx = v8156;

    // 0x141fa5064: mov rdx, qword ptr [rbp - 0x120]
    rdx = v3098;

    // 0x141fa506b: or rdx, r10
    rdx = v8076;

    // 0x141fa506e: or rdx, r8
    rdx = v8280;

    // 0x141fa5071: or rdx, rbx
    rdx = v8287;

    // 0x141fa5074: or rdx, r9
    rdx = v8294;

    // 0x141fa5077: imul rdx, rsi
    rdx = v8243;

    // 0x141fa507b: mov r8, qword ptr [rbp - 0xd8]
    r8 = v3521;

    // 0x141fa5082: sub r8, rdx
    r8 = t110;

    // 0x141fa5085: sub r8, rax
    r8 = t111;

    // 0x141fa5088: add r8, rcx
    r8 = t112;

    // 0x141fa508f: sub rsi, r8
    rsi = v8243;

    // 0x141fa5095: add rdx, rax
    rdx = t113;

    // 0x141fa5098: add rdx, r8
    rdx = v8358;

    // 0x141fa50a5: add r14, rdx
    r14 = t114;

    // 0x141fa50a8: mov rcx, r12
    rcx = v8208;

    // 0x141fa50af: add r14, rsi
    r14 = v8376;

    // 0x141fa50b2: mov r8, qword ptr [rbp - 0x50]
    r8 = v5204;

    // 0x141fa50b6: mov r12, r8
    r12 = v8398;

    // 0x141fa50b9: mov rax, qword ptr [rbp - 0xe0]
    rax = v3547;

    // 0x141fa50c0: sub r12, rax
    r12 = t115;

    // 0x141fa50c7: add r12, rax
    r12 = v8402;

    // 0x141fa50d4: mov rax, qword ptr [rbp - 0xf0]
    rax = v3534;

    // 0x141fa50db: imul r13, rax
    r13 = t116;

    // 0x141fa50e3: add r13, rax
    r13 = v8426;

    // 0x141fa50f1: mov r11, r8
    r11 = v8398;

    // 0x141fa513e: or r8, r9
    r8 = v8550;

    // 0x141fa5168: mov rsi, qword ptr [rbp - 0xf8]
    rsi = v3445;

    // 0x141fa516f: mov r9, qword ptr [rbp - 0x78]
    r9 = v7493;

    // 0x141fa5189: mov r12, rsi
    r12 = v8628;

    // 0x141fa51b8: or r8, rax
    r8 = v8740;

    // 0x141fa51bb: mov rax, qword ptr [rbp - 0x80]
    rax = v8251;

    // 0x141fa51c2: mov rcx, qword ptr [rbp - 0x128]
    rcx = v3573;

    // 0x141fa51c9: sub rcx, r8
    rcx = v8772;

    // 0x141fa51d2: mov r13, qword ptr [rbp - 0x18]
    r13 = v7372;

    // 0x141fa51d6: or rax, r13
    rax = v8784;

    // 0x141fa51d9: imul rax, rcx
    rax = v8774;

    // 0x141fa51dd: add rax, r8
    rax = v8800;

    // 0x141fa51f2: mov r8, qword ptr [rbp - 0x40]
    r8 = v3165;

    // 0x141fa51f9: mov r15, qword ptr [rbp - 0x68]
    r15 = v3244;

    // 0x141fa51fd: sub rax, r15
    rax = v8827;

    // 0x141fa521f: mov rdi, qword ptr [rbp - 0x10]
    rdi = v7275;

    // 0x141fa5227: sub rax, r15
    rax = v8856;

    // 0x141fa522a: sub rax, rcx
    rax = v8866;

    // 0x141fa522d: add rcx, r15
    rcx = v8834;

    // 0x141fa5234: add rax, rcx
    rax = v8882;

    // 0x141fa523f: mov rdx, qword ptr [rbp - 0x148]
    rdx = v3006;

    // 0x141fa5246: or rdx, rbx
    rdx = v8271;

    // 0x141fa524c: mov rsi, qword ptr [rbp - 0x130]
    rsi = v3586;

    // 0x141fa5253: sub rsi, rax
    rsi = v8924;

    // 0x141fa525a: add rax, rdx
    rax = v8934;

    // 0x141fa526a: sub rcx, rdx
    rcx = v8948;

    // 0x141fa526d: sub rsi, rdx
    rsi = v8926;

    // 0x141fa5274: add rax, rcx
    rax = v8971;

    // 0x141fa5277: sub rsi, rcx
    rsi = v8963;

    // 0x141fa527e: add rsi, rax
    rsi = v8975;

    // 0x141fa5289: mov rax, qword ptr [rbp - 0x58]
    rax = v6733;

    // 0x141fa528d: mov rcx, qword ptr [rbp - 0x138]
    rcx = v3599;

    // 0x141fa5294: sub rax, rcx
    rax = t117;

    // 0x141fa529b: add rax, rcx
    rax = v9016;

    // 0x141fa52e0: sub rsi, rcx
    rsi = v9085;

    // 0x141fa52ed: mov rax, qword ptr [rbp - 0x100]
    rax = v3612;

    // 0x141fa52f4: imul rdx, rax
    rdx = t118;

    // 0x141fa52f8: lea r11, [rsi + rax]
    r11 = t119;

    // 0x141fa52fc: mov r14, r11
    r14 = v9103;

    // 0x141fa52ff: imul r14, qword ptr [rbp - 0x38]
    r14 = v9105;

    // 0x141fa5304: add rdx, rsi
    rdx = t120;

    // 0x141fa5307: sub rdx, r14
    rdx = t121;

    // 0x141fa530f: mov rbx, qword ptr [rbp - 0x48]
    rbx = v6707;

    // 0x141fa5313: or rbx, qword ptr [rbp - 0x20]
    rbx = v9131;

    // 0x141fa5317: or rbx, qword ptr [rbp - 0x30]
    rbx = v9133;

    // 0x141fa531b: lea rax, [r14 + rdx]
    rax = v9107;

    // 0x141fa531f: sub r11, rax
    r11 = t122;

    // 0x141fa5322: imul rbx, r11
    rbx = v9149;

    // 0x141fa5326: mov r10, r15
    r10 = v8834;

    // 0x141fa533a: mov r9, r10
    r9 = v9187;

    // 0x141fa5341: or rdi, r9
    rdi = v9074;

    // 0x141fa536e: add rdi, r8
    rdi = v9244;

    // 0x141fa5374: sub rdi, r14
    rdi = t123;

    // 0x141fa5377: sub rdi, rdx
    rdi = v9276;

    // 0x141fa537a: add rcx, rax
    rcx = v9147;

    // 0x141fa537d: sub rdi, rbx
    rdi = t124;

    // 0x141fa5380: sub r11, rbx
    r11 = t125;

    // 0x141fa5383: add rcx, rbx
    rcx = t126;

    // 0x141fa538b: sub r11, rdi
    r11 = v9308;

    // 0x141fa538e: add rcx, rdi
    rcx = v9316;

    // 0x141fa539b: add rax, rcx
    rax = t127;

    // 0x141fa53a2: add rax, r11
    rax = v9346;

    // 0x141fa53b7: mov rsi, qword ptr [rbp - 0x150]
    rsi = v3625;

    // 0x141fa53be: imul rax, rsi
    rax = t128;

    // 0x141fa53c6: add rax, rsi
    rax = v9379;

    // 0x141fa53d1: mov rax, qword ptr [rbp - 0x140]
    rax = v3848;

    // 0x141fa53d8: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v2792;

    // 0x141fa53df: sub rax, rcx
    rax = t129;

    // 0x141fa53e6: add rax, rcx
    rax = v9410;

    // 0x141fa53f1: mov rdx, qword ptr [rbp - 0x60]
    rdx = v5935;

    // 0x141fa53f5: mov rcx, qword ptr [rbp - 0x28]
    rcx = v6093;

    // 0x141fa5401: mov rax, qword ptr [rbp - 0xa8]
    rax = v6397;

    // 0x141fa5408: sub rax, rdx
    rax = v9462;

    // 0x141fa5418: mov r15, qword ptr [rbp - 0x20]
    r15 = v6322;

    // 0x141fa5420: or r15, rcx
    r15 = v9445;

    // 0x141fa543e: xor rdx, rsi
    rdx = t130;

    // 0x141fa5441: mov r11, qword ptr [rbp - 0x158]
    r11 = v3638;

    // 0x141fa5448: mov rax, qword ptr [rbp - 0x58]
    rax = v6733;

    // 0x141fa544c: sub rax, r11
    rax = t131;

    // 0x141fa5459: mov rsi, qword ptr [rbp - 0x70]
    rsi = v4628;

    // 0x141fa5473: lea r8, [r11 + rsi]
    r8 = v9521;

    // 0x141fa5477: mov rbx, qword ptr [rbp - 0xf0]
    rbx = v3534;

    // 0x141fa547e: sub rbx, r8
    rbx = t132;

    // 0x141fa5481: mov r12, qword ptr [rbp - 0x38]
    r12 = v5908;

    // 0x141fa5485: imul rbx, r12
    rbx = v9555;

    // 0x141fa5489: add rsi, rbx
    rsi = v9565;

    // 0x141fa548c: mov r9, rsi
    r9 = v9569;

    // 0x141fa548f: neg r9
    r9 = t133;

    // 0x141fa5492: mov r10, r9
    r10 = v9579;

    // 0x141fa5495: sub r9, r11
    r9 = t134;

    // 0x141fa5498: add r9, rdx
    r9 = t135;

    // 0x141fa549f: sub r9, r10
    r9 = v9597;

    // 0x141fa54a2: mov r13, qword ptr [rbp - 0x48]
    r13 = v6707;

    // 0x141fa54a6: imul r9, r13
    r9 = v9609;

    // 0x141fa54aa: sub rax, rsi
    rax = t136;

    // 0x141fa54ad: sub rax, r10
    rax = v9623;

    // 0x141fa54b0: lea rdx, [r10 + r9]
    rdx = v9619;

    // 0x141fa54b4: sub rax, r9
    rax = t137;

    // 0x141fa54b7: add rbx, r8
    rbx = t138;

    // 0x141fa54ba: add rsi, rdx
    rsi = t139;

    // 0x141fa54bd: add rbx, rdx
    rbx = t140;

    // 0x141fa54c0: neg rsi
    rsi = t141;

    // 0x141fa54c3: mov rdx, rsi
    rdx = v9673;

    // 0x141fa54c6: mov r9, qword ptr [rbp - 0x30]
    r9 = v6899;

    // 0x141fa54ce: sub rax, rdx
    rax = v9641;

    // 0x141fa54d1: sub rsi, rdx
    rsi = v9673;

    // 0x141fa54d4: add rbx, rdx
    rbx = v9665;

    // 0x141fa54d7: mov r10, qword ptr [rbp - 0x10]
    r10 = v7275;

    // 0x141fa54df: sub rsi, rax
    rsi = v9697;

    // 0x141fa54e2: add rbx, rax
    rbx = v9705;

    // 0x141fa54e5: mov r8, qword ptr [rbp - 0x18]
    r8 = v7372;

    // 0x141fa54ed: add rbx, rsi
    rbx = v9727;

    // 0x141fa54f0: mov r11, qword ptr [rbp - 0xf8]
    r11 = v3445;

    // 0x141fa54fe: mov rsi, qword ptr [rbp - 0x60]
    rsi = v9447;

    // 0x141fa5502: mov rax, qword ptr [rbp - 0xb0]
    rax = v7401;

    // 0x141fa5509: sub rax, rsi
    rax = v9764;

    // 0x141fa550c: sub rax, r14
    rax = v9766;

    // 0x141fa551c: add rsi, qword ptr [rbp - 0x108]
    rsi = v3482;

    // 0x141fa5523: add rsi, r14
    rsi = v9792;

    // 0x141fa5526: mov rax, rsi
    rax = v9800;

    // 0x141fa553a: mov rax, r8
    rax = v9735;

    // 0x141fa553d: add rsi, rdx
    rsi = v9812;

    // 0x141fa5551: add rdx, rdi
    rdx = v9845;

    // 0x141fa5554: imul rdx, r12
    rdx = v9847;

    // 0x141fa555f: sub rdi, r15
    rdi = v9859;

    // 0x141fa556f: imul rsi, r13
    rsi = v9881;

    // 0x141fa5587: sub rdi, r8
    rdi = v9893;

    // 0x141fa559b: sub rdi, r9
    rdi = v9915;

    // 0x141fa55af: add rcx, qword ptr [rbp - 0x88]
    rcx = v3560;

    // 0x141fa55b9: add rcx, r15
    rcx = v9967;

    // 0x141fa55bf: add rcx, r8
    rcx = v9983;

    // 0x141fa55c2: add rcx, r9
    rcx = v9991;

    // 0x141fa55c5: add rcx, r10
    rcx = v9999;

    // 0x141fa55d9: mov r12, r11
    r12 = v9749;

    // 0x141fa55e3: pop rbp
    rbp = v2057;

    // 0x1403babf3: mov rsp, r12
    rsp = v10033;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v8214;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v8390;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v8436;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v8416;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v8804;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v8894;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v8995;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v9030;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v9358;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v9389;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v9424;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v9741;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140015fa8: mov rax, rcx
    rax = v10061;

    // 0x140015fab: movabs r8, 0xff51afd7ed558ccd
    r8 = 0xff51afd7ed558ccd;

    // 0x140015fb5: mov r9, rdx
    r9 = v10117;

    // 0x140015fb8: imul r9, r8
    r9 = t142;

    // 0x140015fbc: mov r10, r9
    r10 = v10177;

    // 0x140015fbf: shr r10, 0x20
    r10 = t143;

    // 0x140015fc3: mov rcx, r9
    rcx = v10177;

    // 0x140015fc6: shr rcx, 0x3c
    rcx = t144;

    // 0x140015fca: shr r10, cl
    r10 = t145;

    // 0x140015fcd: xor r10, r9
    r10 = t146;

    // 0x140015fd0: imul r10, r8
    r10 = t147;

    // 0x140015fd4: xor r10, rdx
    r10 = t148;

    // 0x140015fd7: mov bl, byte ptr [rax + 8]
    rbx = t149;

    // 0x140015fda: mov rsi, qword ptr gs:[0x188]
    rsi = 0x0;

    // 0x140015fed: imul rax, r10
    rax = t150;

    // 0x140015ffb: xor rcx, rdx
    rcx = t151;

    // 0x140015ffe: xor rcx, rax
    rcx = t152;

    // 0x14001600b: imul rax, r10
    rax = t153;

    // 0x140016016: sub rdx, rax
    rdx = t154;

    // 0x140016019: call rdx
    rsp = 0x7fff001fefb8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t155;
    *(uint8_t*)0x7fff001fee4e = t156;
    *(uint8_t*)0x7fff001fee4d = t157;
    *(uint8_t*)0x7fff001fee4c = t158;
    *(uint8_t*)0x7fff001fee4b = t159;
    *(uint8_t*)0x7fff001fee4a = t160;
    *(uint8_t*)0x7fff001fee49 = t161;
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
    *(uint8_t*)0x7fff001fee77 = t162;
    *(uint8_t*)0x7fff001fee76 = t163;
    *(uint8_t*)0x7fff001fee75 = t164;
    *(uint8_t*)0x7fff001fee74 = t165;
    *(uint8_t*)0x7fff001fee73 = t166;
    *(uint8_t*)0x7fff001fee72 = t167;
    *(uint8_t*)0x7fff001fee71 = t168;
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
    *(uint8_t*)0x7fff001fee97 = t169;
    *(uint8_t*)0x7fff001fee96 = t170;
    *(uint8_t*)0x7fff001fee95 = t171;
    *(uint8_t*)0x7fff001fee94 = t172;
    *(uint8_t*)0x7fff001fee93 = t173;
    *(uint8_t*)0x7fff001fee92 = t174;
    *(uint8_t*)0x7fff001fee91 = t175;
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
    *(uint8_t*)0x7fff001feecf = t176;
    *(uint8_t*)0x7fff001feece = t177;
    *(uint8_t*)0x7fff001feecd = t178;
    *(uint8_t*)0x7fff001feecc = t179;
    *(uint8_t*)0x7fff001feecb = t180;
    *(uint8_t*)0x7fff001feeca = t181;
    *(uint8_t*)0x7fff001feec9 = t182;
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
    *(uint8_t*)0x7fff001fee27 = t183;
    *(uint8_t*)0x7fff001fee26 = t184;
    *(uint8_t*)0x7fff001fee25 = t185;
    *(uint8_t*)0x7fff001fee24 = t186;
    *(uint8_t*)0x7fff001fee23 = t187;
    *(uint8_t*)0x7fff001fee22 = t188;
    *(uint8_t*)0x7fff001fee21 = t189;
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
    *(uint8_t*)0x7fff001fef2f = t190;
    *(uint8_t*)0x7fff001fef2e = t191;
    *(uint8_t*)0x7fff001fef2d = t192;
    *(uint8_t*)0x7fff001fef2c = t193;
    *(uint8_t*)0x7fff001fef2b = t194;
    *(uint8_t*)0x7fff001fef2a = t195;
    *(uint8_t*)0x7fff001fef29 = t196;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t197;
    *(uint8_t*)0x7fff001fef3e = t198;
    *(uint8_t*)0x7fff001fef3d = t199;
    *(uint8_t*)0x7fff001fef3c = t200;
    *(uint8_t*)0x7fff001fef3b = t201;
    *(uint8_t*)0x7fff001fef3a = t202;
    *(uint8_t*)0x7fff001fef39 = t203;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t204;
    *(uint8_t*)0x7fff001fef46 = t205;
    *(uint8_t*)0x7fff001fef45 = t206;
    *(uint8_t*)0x7fff001fef44 = t207;
    *(uint8_t*)0x7fff001fef43 = t208;
    *(uint8_t*)0x7fff001fef42 = t209;
    *(uint8_t*)0x7fff001fef41 = t210;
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
    *(uint8_t*)0x7fff001fef67 = t211;
    *(uint8_t*)0x7fff001fef66 = t212;
    *(uint8_t*)0x7fff001fef65 = t213;
    *(uint8_t*)0x7fff001fef64 = t214;
    *(uint8_t*)0x7fff001fef63 = t215;
    *(uint8_t*)0x7fff001fef62 = t216;
    *(uint8_t*)0x7fff001fef61 = t217;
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
    *(uint8_t*)0x7fff001fef97 = t218;
    *(uint8_t*)0x7fff001fef96 = t219;
    *(uint8_t*)0x7fff001fef95 = t220;
    *(uint8_t*)0x7fff001fef94 = t221;
    *(uint8_t*)0x7fff001fef93 = t222;
    *(uint8_t*)0x7fff001fef92 = t223;
    *(uint8_t*)0x7fff001fef91 = t224;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t225;
    *(uint8_t*)0x7fff001fef9e = t226;
    *(uint8_t*)0x7fff001fef9d = t227;
    *(uint8_t*)0x7fff001fef9c = t228;
    *(uint8_t*)0x7fff001fef9b = t229;
    *(uint8_t*)0x7fff001fef9a = t230;
    *(uint8_t*)0x7fff001fef99 = t231;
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
    *(uint8_t*)0x7fff001fefb7 = t232;
    *(uint8_t*)0x7fff001fefb6 = t233;
    *(uint8_t*)0x7fff001fefb5 = t234;
    *(uint8_t*)0x7fff001fefb4 = t235;
    *(uint8_t*)0x7fff001fefb3 = t236;
    *(uint8_t*)0x7fff001fefb2 = t237;
    *(uint8_t*)0x7fff001fefb1 = t238;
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

    // 0x1403e4a22: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1401ae297: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1401ae2a8: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141fa3efb: push rbp
    *(uint8_t*)0x7fff001fee37 = t211;
    *(uint8_t*)0x7fff001fee36 = t212;
    *(uint8_t*)0x7fff001fee35 = t213;
    *(uint8_t*)0x7fff001fee34 = t214;
    *(uint8_t*)0x7fff001fee33 = t215;
    *(uint8_t*)0x7fff001fee32 = t216;
    *(uint8_t*)0x7fff001fee31 = t217;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141fa3f13: mov eax, ecx
    *(bytes<0>*)<sym> = t239;

    // 0x141fa3f15: and eax, esi
    *(bytes<0>*)<sym> = t240;

    // 0x141fa3f19: mov dword ptr [rbp - 0x50], eax
    *(uint8_t*)0x7fff001fede3 = t241;
    *(uint8_t*)0x7fff001fede2 = t242;
    *(uint8_t*)0x7fff001fede1 = t243;
    *(uint32_t*)0x7fff001fede0 = v2799;

    // 0x141fa3f1c: lea eax, [rcx + 0x1c8]
    *(bytes<0>*)<sym> = t244;

    // 0x141fa3f22: and eax, esi
    *(bytes<0>*)<sym> = t245;

    // 0x141fa3f2a: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = t246;
    *(uint8_t*)0x7fff001fed4e = t247;
    *(uint8_t*)0x7fff001fed4d = t248;
    *(uint8_t*)0x7fff001fed4c = t249;
    *(uint8_t*)0x7fff001fed4b = t250;
    *(uint8_t*)0x7fff001fed4a = t251;
    *(uint8_t*)0x7fff001fed49 = t252;
    *(uint64_t*)0x7fff001fed48 = v2792;

    // 0x141fa3f35: mov qword ptr [rbp - 0x28], r8
    *(uint8_t*)0x7fff001fee0f = t253;
    *(uint8_t*)0x7fff001fee0e = t254;
    *(uint8_t*)0x7fff001fee0d = t255;
    *(uint8_t*)0x7fff001fee0c = t256;
    *(uint8_t*)0x7fff001fee0b = t257;
    *(uint8_t*)0x7fff001fee0a = t258;
    *(uint8_t*)0x7fff001fee09 = t259;
    *(uint64_t*)0x7fff001fee08 = v2842;

    // 0x141fa3f39: mov ecx, r8d
    *(bytes<0>*)<sym> = t260;

    // 0x141fa3f3c: and ecx, esi
    *(bytes<0>*)<sym> = t261;

    // 0x141fa3f40: mov dword ptr [rbp - 0x48], ecx
    *(uint8_t*)0x7fff001fedeb = t262;
    *(uint8_t*)0x7fff001fedea = t263;
    *(uint8_t*)0x7fff001fede9 = t264;
    *(uint32_t*)0x7fff001fede8 = v2863;

    // 0x141fa3f43: cmp eax, edx
    *(bytes<0>*)<sym> = t265;

    // 0x141fa3f45: mov ecx, r8d
    *(bytes<0>*)<sym> = t260;

    // 0x141fa3f48: adc ecx, 0
    *(bytes<0>*)<sym> = t266;

    // 0x141fa3f4d: and edx, esi
    *(bytes<0>*)<sym> = t267;

    // 0x141fa3f5d: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t268;
    *(uint8_t*)0x7fff001fee16 = t269;
    *(uint8_t*)0x7fff001fee15 = t270;
    *(uint8_t*)0x7fff001fee14 = t271;
    *(uint8_t*)0x7fff001fee13 = t272;
    *(uint8_t*)0x7fff001fee12 = t273;
    *(uint8_t*)0x7fff001fee11 = t274;
    *(uint64_t*)0x7fff001fee10 = v2926;

    // 0x141fa3f61: cmp edx, edi
    *(bytes<0>*)<sym> = t275;

    // 0x141fa3f6e: movzx ecx, cl
    *(bytes<0>*)<sym> = t276;
    *(bytes<0>*)<sym> = t277;

    // 0x141fa3f91: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x1a841a04889dd56f;

    // 0x141fa3f97: mov qword ptr [rbp - 0x148], rdx
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v3006;

    // 0x141fa3faa: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x1a841a04889dd570;

    // 0x141fa3fb3: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v3036;

    // 0x141fa3fc3: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x47df54b3264befac;

    // 0x141fa3fc9: mov qword ptr [rbp - 0x58], rdx
    *(uint64_t*)0x7fff001fedd8 = v3068;

    // 0x141fa3fd9: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x47df54b3264befab;

    // 0x141fa3fdf: mov qword ptr [rbp - 0x120], rdx
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v3098;

    // 0x141fa4004: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xdcd307c92450d93f;

    // 0x141fa4007: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x1;

    // 0x141fa4017: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xdcd307c92450d940;

    // 0x141fa4020: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v3167;

    // 0x141fa4034: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0xc9;
    *(uint8_t*)0x7fff001fedf6 = 0x6b;
    *(uint8_t*)0x7fff001fedf5 = 0x4e;
    *(uint8_t*)0x7fff001fedf4 = 0xc8;
    *(uint8_t*)0x7fff001fedf3 = 0x85;
    *(uint8_t*)0x7fff001fedf2 = 0x86;
    *(uint8_t*)0x7fff001fedf1 = 0x40;
    *(uint64_t*)0x7fff001fedf0 = v3165;

    // 0x141fa4040: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v3202;

    // 0x141fa404e: mov qword ptr [rbp - 0x60], rcx
    *(uint64_t*)0x7fff001fedd0 = v3217;

    // 0x141fa40f1: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x8de78d3cbb964f97;

    // 0x141fa411b: mov byte ptr [rbp - 1], r13b
    *(uint8_t*)0x7fff001fee2f = 0x62;

    // 0x141fa4127: mov qword ptr [rbp - 0xf8], r15
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x7f;
    *(uint8_t*)0x7fff001fed3c = 0xff;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x1f;
    *(uint8_t*)0x7fff001fed39 = 0xee;
    *(uint64_t*)0x7fff001fed38 = v3445;

    // 0x141fa4131: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = 0x9;
    *(uint8_t*)0x7fff001fed2e = 0x43;
    *(uint8_t*)0x7fff001fed2d = 0x2a;
    *(uint8_t*)0x7fff001fed2c = 0xe6;
    *(uint8_t*)0x7fff001fed2b = 0x67;
    *(uint8_t*)0x7fff001fed2a = 0x6f;
    *(uint8_t*)0x7fff001fed29 = 0x3c;
    *(uint64_t*)0x7fff001fed28 = v3482;

    // 0x141fa413c: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t278;
    *(uint8_t*)0x7fff001fedb6 = t279;
    *(uint8_t*)0x7fff001fedb5 = t280;
    *(uint8_t*)0x7fff001fedb4 = t281;
    *(uint8_t*)0x7fff001fedb3 = t282;
    *(uint8_t*)0x7fff001fedb2 = t283;
    *(uint8_t*)0x7fff001fedb1 = t284;
    *(uint64_t*)0x7fff001fedb0 = v3495;

    // 0x141fa4144: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = t285;
    *(uint8_t*)0x7fff001fed1e = t286;
    *(uint8_t*)0x7fff001fed1d = t287;
    *(uint8_t*)0x7fff001fed1c = t288;
    *(uint8_t*)0x7fff001fed1b = t289;
    *(uint8_t*)0x7fff001fed1a = t290;
    *(uint8_t*)0x7fff001fed19 = t291;
    *(uint64_t*)0x7fff001fed18 = v3508;

    // 0x141fa414f: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x60;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x4;
    *(uint64_t*)0x7fff001fed58 = v3521;

    // 0x141fa415a: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = t292;
    *(uint8_t*)0x7fff001fed46 = t293;
    *(uint8_t*)0x7fff001fed45 = t294;
    *(uint8_t*)0x7fff001fed44 = t295;
    *(uint8_t*)0x7fff001fed43 = t296;
    *(uint8_t*)0x7fff001fed42 = t297;
    *(uint8_t*)0x7fff001fed41 = t298;
    *(uint64_t*)0x7fff001fed40 = v3534;

    // 0x141fa4168: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = t299;
    *(uint8_t*)0x7fff001fed56 = t300;
    *(uint8_t*)0x7fff001fed55 = t301;
    *(uint8_t*)0x7fff001fed54 = t302;
    *(uint8_t*)0x7fff001fed53 = t303;
    *(uint8_t*)0x7fff001fed52 = t304;
    *(uint8_t*)0x7fff001fed51 = t305;
    *(uint64_t*)0x7fff001fed50 = v3547;

    // 0x141fa4176: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x1;
    *(uint8_t*)0x7fff001fedab = 0x40;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x3d;
    *(uint64_t*)0x7fff001feda8 = v3560;

    // 0x141fa4184: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = t306;
    *(uint8_t*)0x7fff001fed0e = t307;
    *(uint8_t*)0x7fff001fed0d = t308;
    *(uint8_t*)0x7fff001fed0c = t309;
    *(uint8_t*)0x7fff001fed0b = t310;
    *(uint8_t*)0x7fff001fed0a = t311;
    *(uint8_t*)0x7fff001fed09 = t312;
    *(uint64_t*)0x7fff001fed08 = v3573;

    // 0x141fa4192: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = t313;
    *(uint8_t*)0x7fff001fed06 = t314;
    *(uint8_t*)0x7fff001fed05 = t315;
    *(uint8_t*)0x7fff001fed04 = t316;
    *(uint8_t*)0x7fff001fed03 = t317;
    *(uint8_t*)0x7fff001fed02 = t318;
    *(uint8_t*)0x7fff001fed01 = t319;
    *(uint64_t*)0x7fff001fed00 = v3586;

    // 0x141fa41a0: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = t320;
    *(uint8_t*)0x7fff001fecfe = t321;
    *(uint8_t*)0x7fff001fecfd = t322;
    *(uint8_t*)0x7fff001fecfc = t323;
    *(uint8_t*)0x7fff001fecfb = t324;
    *(uint8_t*)0x7fff001fecfa = t325;
    *(uint8_t*)0x7fff001fecf9 = t326;
    *(uint64_t*)0x7fff001fecf8 = v3599;

    // 0x141fa41ae: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = t327;
    *(uint8_t*)0x7fff001fed36 = t328;
    *(uint8_t*)0x7fff001fed35 = t329;
    *(uint8_t*)0x7fff001fed34 = t330;
    *(uint8_t*)0x7fff001fed33 = t331;
    *(uint8_t*)0x7fff001fed32 = t332;
    *(uint8_t*)0x7fff001fed31 = t333;
    *(uint64_t*)0x7fff001fed30 = v3612;

    // 0x141fa41bc: mov qword ptr [rbp - 0x150], rcx
    *(uint8_t*)0x7fff001fece7 = t334;
    *(uint8_t*)0x7fff001fece6 = t335;
    *(uint8_t*)0x7fff001fece5 = t336;
    *(uint8_t*)0x7fff001fece4 = t337;
    *(uint8_t*)0x7fff001fece3 = t338;
    *(uint8_t*)0x7fff001fece2 = t339;
    *(uint8_t*)0x7fff001fece1 = t340;
    *(uint64_t*)0x7fff001fece0 = v3625;

    // 0x141fa41ca: mov qword ptr [rbp - 0x158], rcx
    *(uint8_t*)0x7fff001fecdf = t341;
    *(uint8_t*)0x7fff001fecde = t342;
    *(uint8_t*)0x7fff001fecdd = t343;
    *(uint8_t*)0x7fff001fecdc = t344;
    *(uint8_t*)0x7fff001fecdb = t345;
    *(uint8_t*)0x7fff001fecda = t346;
    *(uint8_t*)0x7fff001fecd9 = t347;
    *(uint64_t*)0x7fff001fecd8 = v3638;

    // 0x141fa41d1: mov qword ptr [r9 + rax], rsi
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v3244;

    // 0x141fa41dc: mov qword ptr [rbp - 0x78], rdi
    *(uint64_t*)0x7fff001fedb8 = v3400;

    // 0x141fa41ed: cmp r12, rax
    *(bytes<0>*)<sym> = 0xf9a285a646a0bfda;

    // 0x141fa41fc: mov dword ptr [rbp - 0xb0], eax
    *(uint32_t*)0x7fff001fed80 = 0x0;

    // 0x141fa4212: mov qword ptr [rbp - 0x68], rsi
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v3244;

    // 0x141fa4246: cmp r10, rax
    *(bytes<0>*)<sym> = 0x6d7a5938baab339c;

    // 0x141fa4251: mov dword ptr [rbp - 0xcc], eax
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint32_t*)0x7fff001fed64 = 0x0;

    // 0x141fa428d: mov qword ptr [rbp - 0x140], rdx
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v3848;

    // 0x141fa429a: cmp ebx, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x141fa42b2: test ecx, 0x3fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141fa42e3: mov qword ptr [rbp - 0x38], rdi
    *(uint64_t*)0x7fff001fedf8 = v3830;

    // 0x141fa430d: mov qword ptr [rbp - 0xb8], rdx
    *(uint64_t*)0x7fff001fed78 = v4035;

    // 0x141fa4359: mov qword ptr [rbp - 0x98], rsi
    *(uint64_t*)0x7fff001fed98 = v4133;

    // 0x141fa436c: lea edi, [r10 + rax]
    *(bytes<0>*)<sym> = t348;

    // 0x141fa4375: and edi, ecx
    *(bytes<0>*)<sym> = t349;

    // 0x141fa4380: cmp edi, eax
    *(bytes<0>*)<sym> = t350;

    // 0x141fa4385: add ecx, edx
    *(bytes<0>*)<sym> = t351;

    // 0x141fa439b: test ecx, 0x3ffffff
    *(bytes<0>*)<sym> = t352;

    // 0x141fa43a5: and r9d, edx
    *(bytes<0>*)<sym> = t353;

    // 0x141fa43a8: add r9d, eax
    *(bytes<0>*)<sym> = t354;

    // 0x141fa444f: mov qword ptr [rbp - 0xa8], r8
    *(uint64_t*)0x7fff001fed88 = v4296;

    // 0x141fa4483: mov qword ptr [rbp - 0xa0], rsi
    *(uint8_t*)0x7fff001fed97 = 0xd0;
    *(uint8_t*)0x7fff001fed96 = 0x61;
    *(uint8_t*)0x7fff001fed95 = 0x3b;
    *(uint8_t*)0x7fff001fed94 = 0xf2;
    *(uint8_t*)0x7fff001fed93 = 0xf;
    *(uint8_t*)0x7fff001fed92 = 0x34;
    *(uint8_t*)0x7fff001fed91 = 0xb0;
    *(uint64_t*)0x7fff001fed90 = v4419;

    // 0x141fa44e1: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xbcbc2232126a929d;

    // 0x141fa44ef: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v4628;

    // 0x141fa4501: lea r12d, [r10 + 0x418]
    *(bytes<0>*)<sym> = t355;

    // 0x141fa450d: and r12d, ecx
    *(bytes<0>*)<sym> = t356;

    // 0x141fa4510: cmp r12d, dword ptr [rbp - 0x50]
    *(bytes<0>*)<sym> = t357;

    // 0x141fa4518: adc eax, 0
    *(bytes<0>*)<sym> = t358;

    // 0x141fa451b: and ecx, eax
    *(bytes<0>*)<sym> = t359;

    // 0x141fa4524: cmp ecx, dword ptr [rbp - 0x48]
    *(bytes<0>*)<sym> = t360;

    // 0x141fa453a: movzx r9d, al
    *(bytes<0>*)<sym> = t361;
    *(bytes<0>*)<sym> = t362;

    // 0x141fa464e: cmp r13, rax
    *(bytes<0>*)<sym> = 0x6bb1bfb12a67fe1e;

    // 0x141fa4662: mov qword ptr [rbp - 0x28], r13
    *(uint64_t*)0x7fff001fee08 = v5075;

    // 0x141fa46bc: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v5189;

    // 0x141fa46ce: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v5204;

    // 0x141fa46f2: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = t363;
    *(uint8_t*)0x7fff001fed9e = t364;
    *(uint8_t*)0x7fff001fed9d = t365;
    *(uint8_t*)0x7fff001fed9c = t366;
    *(uint8_t*)0x7fff001fed9b = t367;
    *(uint8_t*)0x7fff001fed9a = t368;
    *(uint8_t*)0x7fff001fed99 = t369;
    *(uint64_t*)0x7fff001fed98 = v5255;

    // 0x141fa4709: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t370;
    *(uint8_t*)0x7fff001fee16 = t371;
    *(uint8_t*)0x7fff001fee15 = t372;
    *(uint8_t*)0x7fff001fee14 = t373;
    *(uint8_t*)0x7fff001fee13 = t374;
    *(uint8_t*)0x7fff001fee12 = t375;
    *(uint8_t*)0x7fff001fee11 = t376;
    *(uint64_t*)0x7fff001fee10 = v5284;

    // 0x141fa47e1: mov qword ptr [rbp - 0x10], rbx
    *(uint64_t*)0x7fff001fee20 = v5541;

    // 0x141fa488f: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x1;
    *(uint8_t*)0x7fff001fed23 = 0x40;
    *(uint8_t*)0x7fff001fed22 = 0x1;
    *(uint8_t*)0x7fff001fed21 = 0x5f;
    *(uint64_t*)0x7fff001fed20 = v5728;

    // 0x141fa4936: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v5908;

    // 0x141fa4951: mov qword ptr [rbp - 0x60], rax
    *(uint64_t*)0x7fff001fedd0 = v5935;

    // 0x141fa49cb: mov qword ptr [rbp - 0x90], r13
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v6076;

    // 0x141fa49d9: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v6093;

    // 0x141fa49f7: cmp r11, rax
    *(bytes<0>*)<sym> = 0xe040f037a931b5dc;

    // 0x141fa4a40: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x6a82d8f6d8ec95ed;

    // 0x141fa4a83: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xbb2a8bfe109cd908;

    // 0x141fa4a96: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v6322;

    // 0x141fa4acd: mov qword ptr [rbp - 0xa8], r14
    *(uint8_t*)0x7fff001fed8f = 0xae;
    *(uint8_t*)0x7fff001fed8e = 0x5c;
    *(uint8_t*)0x7fff001fed8d = 0x44;
    *(uint8_t*)0x7fff001fed8c = 0x43;
    *(uint8_t*)0x7fff001fed8b = 0x6d;
    *(uint8_t*)0x7fff001fed8a = 0xd3;
    *(uint8_t*)0x7fff001fed89 = 0xe6;
    *(uint64_t*)0x7fff001fed88 = v6397;

    // 0x141fa4bd4: mov qword ptr [rbp - 0x48], rsi
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v6707;

    // 0x141fa4bea: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v6733;

    // 0x141fa4c2b: mov qword ptr [r12 + rcx], rsi
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x1;
    *(uint8_t*)0x7fff001ff009 = 0x5f;
    *(uint64_t*)0x7fff001ff008 = v6794;

    // 0x141fa4c49: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x37f9eee66e046b63;

    // 0x141fa4c7e: mov qword ptr [rbp - 0x30], r12
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v6899;

    // 0x141fa4dc1: mov qword ptr [rbp - 0x10], r8
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v7275;

    // 0x141fa4e15: mov qword ptr [rbp - 0x18], r12
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v7372;

    // 0x141fa4e24: mov qword ptr [rbp - 0xb0], r10
    *(uint8_t*)0x7fff001fed87 = 0xa;
    *(uint8_t*)0x7fff001fed86 = 0x62;
    *(uint8_t*)0x7fff001fed85 = 0xfd;
    *(uint8_t*)0x7fff001fed84 = 0x4a;
    *(uint8_t*)0x7fff001fed83 = 0xc8;
    *(uint8_t*)0x7fff001fed82 = 0x12;
    *(uint8_t*)0x7fff001fed81 = 0xf3;
    *(uint64_t*)0x7fff001fed80 = v7401;

    // 0x141fa4e65: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = 0x98;
    *(uint8_t*)0x7fff001fedbe = 0x58;
    *(uint8_t*)0x7fff001fedbd = 0xd7;
    *(uint8_t*)0x7fff001fedbc = 0x5a;
    *(uint8_t*)0x7fff001fedbb = 0x56;
    *(uint8_t*)0x7fff001fedba = 0xc3;
    *(uint8_t*)0x7fff001fedb9 = 0xd9;
    *(uint64_t*)0x7fff001fedb8 = v7493;

    // 0x141fa4e90: mov eax, r9d
    *(bytes<0>*)<sym> = t377;

    // 0x141fa4e93: and eax, 0x16aa244
    *(bytes<0>*)<sym> = t378;

    // 0x141fa4e98: add eax, eax
    *(bytes<0>*)<sym> = t379;

    // 0x141fa4e9f: lea r8d, [r9 + rdx]
    *(bytes<0>*)<sym> = t380;

    // 0x141fa4ea8: and r8d, ecx
    *(bytes<0>*)<sym> = t381;

    // 0x141fa4eab: neg eax
    *(bytes<0>*)<sym> = t382;

    // 0x141fa4ead: lea edi, [r9 + rax]
    *(bytes<0>*)<sym> = t383;

    // 0x141fa4eb1: add edi, 0x36aa244
    *(bytes<0>*)<sym> = t384;

    // 0x141fa4eb7: and edi, ecx
    *(bytes<0>*)<sym> = t385;

    // 0x141fa4ed0: and ecx, 0x2585369
    *(bytes<0>*)<sym> = t386;

    // 0x141fa4ed9: cmp r8d, edx
    *(bytes<0>*)<sym> = t387;

    // 0x141fa4ee2: cmp edi, r8d
    *(bytes<0>*)<sym> = t388;

    // 0x141fa4ee8: add esi, r11d
    *(bytes<0>*)<sym> = t389;

    // 0x141fa4ef1: lea r8d, [rsi + r14]
    *(bytes<0>*)<sym> = t390;

    // 0x141fa4ef8: and r9d, r10d
    *(bytes<0>*)<sym> = t391;

    // 0x141fa4efb: sub r8d, ecx
    *(bytes<0>*)<sym> = t392;

    // 0x141fa4efe: sub r8d, edx
    *(bytes<0>*)<sym> = t393;

    // 0x141fa4f01: and r10d, r8d
    *(bytes<0>*)<sym> = t394;

    // 0x141fa4f19: and r8d, 0x7fc
    *(bytes<0>*)<sym> = t395;

    // 0x141fa4f22: test esi, 0x3ffffff
    *(bytes<0>*)<sym> = t396;

    // 0x141fa4f2b: and eax, r11d
    *(bytes<0>*)<sym> = t397;

    // 0x141fa4f30: cmp r9d, r14d
    *(bytes<0>*)<sym> = t398;

    // 0x141fa4f37: or esi, eax
    *(bytes<0>*)<sym> = t399;

    // 0x141fa4f39: add ecx, edx
    *(bytes<0>*)<sym> = t400;

    // 0x141fa4f3b: neg ecx
    *(bytes<0>*)<sym> = t401;

    // 0x141fa4f3f: test ecx, 0x3ffffff
    *(bytes<0>*)<sym> = t402;

    // 0x141fa4f48: and eax, edx
    *(bytes<0>*)<sym> = t403;

    // 0x141fa4f4c: cmp r10d, r9d
    *(bytes<0>*)<sym> = t404;

    // 0x141fa4f52: or ecx, eax
    *(bytes<0>*)<sym> = t405;

    // 0x141fa4f54: or ecx, r8d
    *(bytes<0>*)<sym> = t406;

    // 0x141fa4f57: add esi, r13d
    *(bytes<0>*)<sym> = t407;

    // 0x141fa4f5a: sub esi, ecx
    *(bytes<0>*)<sym> = t408;

    // 0x141fa4f69: add esi, 0xbfe
    *(bytes<0>*)<sym> = t409;

    // 0x141fa505a: mov qword ptr [rbp - 0x80], rbx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v8251;

    // 0x141fa5112: cmp r10d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141fa511a: cmp r9d, r10d
    *(bytes<0>*)<sym> = 0xc0000001;

    // 0x141fa514d: cmp r10d, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141fa5154: test r11d, 0x3fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141fa5165: cmp esi, r10d
    *(bytes<0>*)<sym> = 0xfffc0001;

    // 0x141fa5173: mov qword ptr [rsi], r9
    *(uint8_t*)0x7fff001fee47 = 0x98;
    *(uint8_t*)0x7fff001fee46 = 0x58;
    *(uint8_t*)0x7fff001fee45 = 0xd7;
    *(uint8_t*)0x7fff001fee44 = 0x5a;
    *(uint8_t*)0x7fff001fee43 = 0x56;
    *(uint8_t*)0x7fff001fee42 = 0xc3;
    *(uint8_t*)0x7fff001fee41 = 0xd9;
    *(uint64_t*)0x7fff001fee40 = v8630;

    // 0x141fa5176: mov qword ptr [rsi + 8], rdi
    *(uint8_t*)0x7fff001fee4f = t410;
    *(uint8_t*)0x7fff001fee4e = t411;
    *(uint8_t*)0x7fff001fee4d = t412;
    *(uint8_t*)0x7fff001fee4c = t413;
    *(uint8_t*)0x7fff001fee4b = t414;
    *(uint8_t*)0x7fff001fee4a = t415;
    *(uint8_t*)0x7fff001fee49 = t416;
    *(uint64_t*)0x7fff001fee48 = v8214;

    // 0x141fa517a: mov qword ptr [rsi + 0x30], r14
    *(uint8_t*)0x7fff001fee77 = t417;
    *(uint8_t*)0x7fff001fee76 = t418;
    *(uint8_t*)0x7fff001fee75 = t419;
    *(uint8_t*)0x7fff001fee74 = t420;
    *(uint8_t*)0x7fff001fee73 = t421;
    *(uint8_t*)0x7fff001fee72 = t422;
    *(uint8_t*)0x7fff001fee71 = t423;
    *(uint64_t*)0x7fff001fee70 = v8390;

    // 0x141fa517e: mov qword ptr [rsi + 0x50], r13
    *(uint8_t*)0x7fff001fee97 = t424;
    *(uint8_t*)0x7fff001fee96 = t425;
    *(uint8_t*)0x7fff001fee95 = t426;
    *(uint8_t*)0x7fff001fee94 = t427;
    *(uint8_t*)0x7fff001fee93 = t428;
    *(uint8_t*)0x7fff001fee92 = t429;
    *(uint8_t*)0x7fff001fee91 = t430;
    *(uint64_t*)0x7fff001fee90 = v8436;

    // 0x141fa5182: mov qword ptr [rsi + 0x88], r12
    *(uint8_t*)0x7fff001feecf = t431;
    *(uint8_t*)0x7fff001feece = t432;
    *(uint8_t*)0x7fff001feecd = t433;
    *(uint8_t*)0x7fff001feecc = t434;
    *(uint8_t*)0x7fff001feecb = t435;
    *(uint8_t*)0x7fff001feeca = t436;
    *(uint8_t*)0x7fff001feec9 = t437;
    *(uint64_t*)0x7fff001feec8 = v8416;

    // 0x141fa5194: test edx, 0x3ffc0001
    *(bytes<0>*)<sym> = 0x3ffc0001;

    // 0x141fa51e0: mov qword ptr [r12 + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t438;
    *(uint8_t*)0x7fff001fef2e = t439;
    *(uint8_t*)0x7fff001fef2d = t440;
    *(uint8_t*)0x7fff001fef2c = t441;
    *(uint8_t*)0x7fff001fef2b = t442;
    *(uint8_t*)0x7fff001fef2a = t443;
    *(uint8_t*)0x7fff001fef29 = t444;
    *(uint64_t*)0x7fff001fef28 = v8804;

    // 0x141fa5237: mov qword ptr [r12 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v8894;

    // 0x141fa5281: mov qword ptr [r12 + 0xf8], rsi
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x0;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x0;
    *(uint64_t*)0x7fff001fef38 = v8995;

    // 0x141fa529e: mov qword ptr [r12 + 0x100], rax
    *(uint8_t*)0x7fff001fef47 = t445;
    *(uint8_t*)0x7fff001fef46 = t446;
    *(uint8_t*)0x7fff001fef45 = t447;
    *(uint8_t*)0x7fff001fef44 = t448;
    *(uint8_t*)0x7fff001fef43 = t449;
    *(uint8_t*)0x7fff001fef42 = t450;
    *(uint8_t*)0x7fff001fef41 = t451;
    *(uint64_t*)0x7fff001fef40 = v9030;

    // 0x141fa5330: cmp edi, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141fa5348: test r10d, 0x3fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141fa53a5: mov qword ptr [r12 + 0x120], rax
    *(uint8_t*)0x7fff001fef67 = t452;
    *(uint8_t*)0x7fff001fef66 = t453;
    *(uint8_t*)0x7fff001fef65 = t454;
    *(uint8_t*)0x7fff001fef64 = t455;
    *(uint8_t*)0x7fff001fef63 = t456;
    *(uint8_t*)0x7fff001fef62 = t457;
    *(uint8_t*)0x7fff001fef61 = t458;
    *(uint64_t*)0x7fff001fef60 = v9358;

    // 0x141fa53c9: mov qword ptr [r12 + 0x150], rax
    *(uint8_t*)0x7fff001fef97 = t459;
    *(uint8_t*)0x7fff001fef96 = t460;
    *(uint8_t*)0x7fff001fef95 = t461;
    *(uint8_t*)0x7fff001fef94 = t462;
    *(uint8_t*)0x7fff001fef93 = t463;
    *(uint8_t*)0x7fff001fef92 = t464;
    *(uint8_t*)0x7fff001fef91 = t465;
    *(uint64_t*)0x7fff001fef90 = v9389;

    // 0x141fa53e9: mov qword ptr [r12 + 0x158], rax
    *(uint8_t*)0x7fff001fef9f = t466;
    *(uint8_t*)0x7fff001fef9e = t467;
    *(uint8_t*)0x7fff001fef9d = t468;
    *(uint8_t*)0x7fff001fef9c = t469;
    *(uint8_t*)0x7fff001fef9b = t470;
    *(uint8_t*)0x7fff001fef9a = t471;
    *(uint8_t*)0x7fff001fef99 = t472;
    *(uint64_t*)0x7fff001fef98 = v9424;

    // 0x141fa53fd: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v9447;

    // 0x141fa54f7: mov qword ptr [r11 + 0x170], rbx
    *(uint8_t*)0x7fff001fefb7 = t473;
    *(uint8_t*)0x7fff001fefb6 = t474;
    *(uint8_t*)0x7fff001fefb5 = t475;
    *(uint8_t*)0x7fff001fefb4 = t476;
    *(uint8_t*)0x7fff001fefb3 = t477;
    *(uint8_t*)0x7fff001fefb2 = t478;
    *(uint8_t*)0x7fff001fefb1 = t479;
    *(uint64_t*)0x7fff001fefb0 = v9741;

    // 0x141fa5540: mov qword ptr [r11 + 0x198], rsi
    *(uint8_t*)0x7fff001fefdf = 0xb8;
    *(uint8_t*)0x7fff001fefde = 0xbc;
    *(uint8_t*)0x7fff001fefdd = 0x1f;
    *(uint8_t*)0x7fff001fefdc = 0x52;
    *(uint8_t*)0x7fff001fefdb = 0x62;
    *(uint8_t*)0x7fff001fefda = 0x9e;
    *(uint8_t*)0x7fff001fefd9 = 0xf3;
    *(uint64_t*)0x7fff001fefd8 = v9826;

    // 0x1403babf6: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3b;
    *(uint8_t*)0x7fff001fee39 = 0xab;
    *(uint64_t*)0x7fff001fee38 = 0x1403babfb;

    // 0x1403bac03: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3b;
    *(uint8_t*)0x7fff001feff9 = 0xac;
    *(uint64_t*)0x7fff001feff8 = 0x1403bac07;

    // 0x140015fa2: push rsi
    *(uint8_t*)0x7fff001feff7 = t480;
    *(uint8_t*)0x7fff001feff6 = t481;
    *(uint8_t*)0x7fff001feff5 = t482;
    *(uint8_t*)0x7fff001feff4 = t483;
    *(uint8_t*)0x7fff001feff3 = t484;
    *(uint8_t*)0x7fff001feff2 = t485;
    *(uint8_t*)0x7fff001feff1 = t486;
    *(uint64_t*)0x7fff001feff0 = v10081;

    // 0x140015fa3: push rbx
    *(uint8_t*)0x7fff001fefef = t487;
    *(uint8_t*)0x7fff001fefee = t488;
    *(uint8_t*)0x7fff001fefed = t489;
    *(uint8_t*)0x7fff001fefec = t490;
    *(uint8_t*)0x7fff001fefeb = t491;
    *(uint8_t*)0x7fff001fefea = t492;
    *(uint8_t*)0x7fff001fefe9 = t493;
    *(uint64_t*)0x7fff001fefe8 = v10111;

    // 0x140016019: call rdx
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x1;
    *(uint8_t*)0x7fff001fefbb = 0x40;
    *(uint8_t*)0x7fff001fefba = 0x1;
    *(uint8_t*)0x7fff001fefb9 = 0x60;
    *(uint64_t*)0x7fff001fefb8 = 0x14001601b;

    // 0x5deacc22dca8dc40: add byte ptr [rax], al
    *(uint8_t*)0x913f1149e1332a38 = t494;
    *(uint8_t*)0x913f1149e1332a38 = t494;

    // 0x5deacc22dca8dc42: add byte ptr [rax], al
    *(uint8_t*)0x913f1149e1332a38 = t495;
    *(uint8_t*)0x913f1149e1332a38 = t495;

    // 0x5deacc22dca8dc44: add byte ptr [rax], al
    *(uint8_t*)0x913f1149e1332a38 = t496;
    *(uint8_t*)0x913f1149e1332a38 = t496;

    // 0x5deacc22dca8dc46: add byte ptr [rax], al
    *(uint8_t*)0x913f1149e1332a38 = t497;
    *(uint8_t*)0x913f1149e1332a38 = t497;

    // 0x5deacc22dca8dc48: add byte ptr [rax], al
    *(uint8_t*)0x913f1149e1332a38 = t498;
    *(uint8_t*)0x913f1149e1332a38 = t498;

    // 0x5deacc22dca8dc4a: add byte ptr [rax], al
    *(uint8_t*)0x913f1149e1332a38 = t499;
    *(uint8_t*)0x913f1149e1332a38 = t499;

    // 0x5deacc22dca8dc4c: add byte ptr [rax], al
    *(uint8_t*)0x913f1149e1332a38 = t500;
    *(uint8_t*)0x913f1149e1332a38 = t500;

    // 0x5deacc22dca8dc4e: add byte ptr [rax], al
    *(uint8_t*)0x913f1149e1332a38 = t501;
    *(uint8_t*)0x913f1149e1332a38 = t501;

    // 0x5deacc22dca8dc50: add byte ptr [rax], al
    *(uint8_t*)0x913f1149e1332a38 = t502;
    *(uint8_t*)0x913f1149e1332a38 = t502;

    // 0x5deacc22dca8dc52: add byte ptr [rax], al
    *(uint8_t*)0x913f1149e1332a38 = t503;
    *(uint8_t*)0x913f1149e1332a38 = t503;

    // 0x5deacc22dca8dc54: add byte ptr [rax], al
    *(uint8_t*)0x913f1149e1332a38 = t504;
    *(uint8_t*)0x913f1149e1332a38 = t504;

    // 0x5deacc22dca8dc56: add byte ptr [rax], al
    *(uint8_t*)0x913f1149e1332a38 = t505;
    *(uint8_t*)0x913f1149e1332a38 = t505;

    // 0x5deacc22dca8dc58: add byte ptr [rax], al
    *(uint8_t*)0x913f1149e1332a38 = t506;
    *(uint8_t*)0x913f1149e1332a38 = t506;

    // 0x5deacc22dca8dc5a: add byte ptr [rax], al
    *(uint8_t*)0x913f1149e1332a38 = t507;
    *(uint8_t*)0x913f1149e1332a38 = t507;

    // 0x5deacc22dca8dc5c: add byte ptr [rax], al
    *(uint8_t*)0x913f1149e1332a38 = t508;
    *(uint8_t*)0x913f1149e1332a38 = t508;

    // 0x5deacc22dca8dc5e: add byte ptr [rax], al
    *(uint8_t*)0x913f1149e1332a38 = t509;
    *(uint8_t*)0x913f1149e1332a38 = t509;

    // 0x5deacc22dca8dc60: add byte ptr [rax], al
    *(uint8_t*)0x913f1149e1332a38 = t510;
    *(uint8_t*)0x913f1149e1332a38 = t510;

    // 0x5deacc22dca8dc62: add byte ptr [rax], al
    *(uint8_t*)0x913f1149e1332a38 = t511;
    *(uint8_t*)0x913f1149e1332a38 = t511;

    // 0x5deacc22dca8dc64: add byte ptr [rax], al
    *(uint8_t*)0x913f1149e1332a38 = t512;
    *(uint8_t*)0x913f1149e1332a38 = t512;

    // 0x5deacc22dca8dc66: add byte ptr [rax], al
    *(uint8_t*)0x913f1149e1332a38 = t513;
    *(uint8_t*)0x913f1149e1332a38 = t513;

    // 0x5deacc22dca8dc68: add byte ptr [rax], al
    *(uint8_t*)0x913f1149e1332a38 = t514;
    *(uint8_t*)0x913f1149e1332a38 = t514;

    // 0x5deacc22dca8dc6a: add byte ptr [rax], al
    *(uint8_t*)0x913f1149e1332a38 = t515;
    *(uint8_t*)0x913f1149e1332a38 = t515;

    // 0x5deacc22dca8dc6c: add byte ptr [rax], al
    *(uint8_t*)0x913f1149e1332a38 = t516;
    *(uint8_t*)0x913f1149e1332a38 = t516;

    // 0x5deacc22dca8dc6e: add byte ptr [rax], al
    *(uint8_t*)0x913f1149e1332a38 = t517;
    *(uint8_t*)0x913f1149e1332a38 = t517;

    // 0x5deacc22dca8dc70: add byte ptr [rax], al
    *(uint8_t*)0x913f1149e1332a38 = t518;
    *(uint8_t*)0x913f1149e1332a38 = t518;

    // 0x5deacc22dca8dc72: add byte ptr [rax], al
    *(uint8_t*)0x913f1149e1332a38 = t519;
    *(uint8_t*)0x913f1149e1332a38 = t519;

    // 0x5deacc22dca8dc74: add byte ptr [rax], al
    *(uint8_t*)0x913f1149e1332a38 = t520;
    *(uint8_t*)0x913f1149e1332a38 = t520;

    // 0x5deacc22dca8dc76: add byte ptr [rax], al
    *(uint8_t*)0x913f1149e1332a38 = t521;
    *(uint8_t*)0x913f1149e1332a38 = t521;

    // 0x5deacc22dca8dc78: add byte ptr [rax], al
    *(uint8_t*)0x913f1149e1332a38 = t522;
    *(uint8_t*)0x913f1149e1332a38 = t522;

    // 0x5deacc22dca8dc7a: add byte ptr [rax], al
    *(uint8_t*)0x913f1149e1332a38 = t523;
    *(uint8_t*)0x913f1149e1332a38 = t523;

    // 0x5deacc22dca8dc7c: add byte ptr [rax], al
    *(uint8_t*)0x913f1149e1332a38 = t524;
    *(uint8_t*)0x913f1149e1332a38 = t524;

    // 0x5deacc22dca8dc7e: add byte ptr [rax], al
    *(uint8_t*)0x913f1149e1332a38 = t525;
    *(uint8_t*)0x913f1149e1332a38 = t525;

    // 0x5deacc22dca8dc80: add byte ptr [rax], al
    *(uint8_t*)0x913f1149e1332a38 = t526;
    *(uint8_t*)0x913f1149e1332a38 = t526;

    // 0x5deacc22dca8dc82: add byte ptr [rax], al
    *(uint8_t*)0x913f1149e1332a38 = t527;
    *(uint8_t*)0x913f1149e1332a38 = t527;

    // 0x5deacc22dca8dc84: add byte ptr [rax], al
    *(uint8_t*)0x913f1149e1332a38 = t528;
    *(uint8_t*)0x913f1149e1332a38 = t528;

    // 0x5deacc22dca8dc86: add byte ptr [rax], al
    *(uint8_t*)0x913f1149e1332a38 = t529;
    *(uint8_t*)0x913f1149e1332a38 = t529;

    // 0x5deacc22dca8dc88: add byte ptr [rax], al
    *(uint8_t*)0x913f1149e1332a38 = t530;
    *(uint8_t*)0x913f1149e1332a38 = t530;

    // 0x5deacc22dca8dc8a: add byte ptr [rax], al
    *(uint8_t*)0x913f1149e1332a38 = t531;
    *(uint8_t*)0x913f1149e1332a38 = t531;

    // 0x5deacc22dca8dc8c: add byte ptr [rax], al
    *(uint8_t*)0x913f1149e1332a38 = t532;
    *(uint8_t*)0x913f1149e1332a38 = t532;

    // 0x5deacc22dca8dc8e: add byte ptr [rax], al
    *(uint8_t*)0x913f1149e1332a38 = t533;
    *(uint8_t*)0x913f1149e1332a38 = t533;

    // 0x5deacc22dca8dc90: add byte ptr [rax], al
    *(uint8_t*)0x913f1149e1332a38 = t534;
    *(uint8_t*)0x913f1149e1332a38 = t534;
```
