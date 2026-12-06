# Devirtualized pseudocode — chain driver_1403a0fd6

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403a0fd6` |
| seed | `0x104e3de56b37b82e` |
| insns_emulated | `3925` |
| expected_insns | `1514` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd25822` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1466 |
| raw mem_writes | 6058 |
| stmts after lifting | 2980 |
| constant-only writes before fold | 1500 |
| constant-only writes after fold  | 1500 |
| byte-stores coalesced | 138 |
| stmts killed by DCE | 938 |
| CSE duplicate RHS avoided | 58 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.42 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd25824
```

## CSE common sub-expressions

```
    t1 = (v3328 ^ v3326)
    t2 = (v3330 * v3326)
    t3 = (v3341 >> 0x3c)
    t4 = (v3350 >> 0x20)
    t5 = (v3352 >> (zext<64>(extract<7:0>(v3343)) & 0x3f))
    t6 = (v3359 ^ v3337)
    t7 = (v3384 * v3326)
    t8 = (v3397 ^ v3395)
    t9 = (v3399 * v3395)
   t10 = (v3410 >> 0x3c)
   t11 = (v3419 >> 0x20)
   t12 = (v3421 >> (zext<64>(extract<7:0>(v3412)) & 0x3f))
   t13 = (v3428 ^ v3406)
   t14 = (v3435 * v3395)
   t15 = (v3442 ^ v3391)
   t16 = (v3453 ^ v3446)
   t17 = (v3464 ^ v3462)
   t18 = (v3466 * v3462)
   t19 = (v3477 >> 0x3c)
   t20 = (v3486 >> 0x20)
   t21 = (v3488 >> (zext<64>(extract<7:0>(v3479)) & 0x3f))
   t22 = (v3495 ^ v3473)
   t23 = (v3502 * v3462)
   t24 = (v3509 ^ v3391)
   t25 = (v3520 ^ v3513)
   t26 = (v3522 | v3455)
   t27 = concat(0x0, ((v3541 == 1) ? 0x1 : 0x0))
   t28 = (v3547 ^ v3545)
   t29 = (v3549 * v3545)
   t30 = (v3560 >> 0x3c)
   t31 = (v3569 >> 0x20)
   t32 = (v3571 >> (zext<64>(extract<7:0>(v3562)) & 0x3f))
   t33 = (v3578 ^ v3556)
   t34 = (v3585 * v3545)
   t35 = (v3592 ^ v3391)
   t36 = concat(0x0, ((v3611 == 1) ? 0x1 : 0x0))
   t37 = zext<?>(v3617)
   t38 = (v3657 + v3649)
   t39 = (v3649 + v2049)
   t40 = (v3697 * v3618)
   t41 = (v3699 + v2390)
   t42 = (v3301 ^ v3837)
   t43 = (v3839 * v3837)
   t44 = (v3850 >> 0x3c)
   t45 = (v3859 >> 0x20)
   t46 = (v3861 >> (zext<64>(extract<7:0>(v3852)) & 0x3f))
   t47 = (v3868 ^ v3846)
   t48 = (v3885 * v3837)
   t49 = (v3892 ^ v3391)
   t50 = (v4111 + v3903)
   t51 = (v4113 * v3703)
   t52 = (v4149 - v4121)
   t53 = (v4159 + v4121)
   t54 = (v4326 - v4333)
   t55 = (v4389 + v4341)
   t56 = (v4403 - v4333)
   t57 = (v4762 - v4333)
   t58 = (v4793 + v4785)
   t59 = (v4333 + v3735)
   t60 = (v4827 + v4819)
   t61 = (v4888 * v4896)
   t62 = (v4913 * v4896)
   t63 = (v4896 | v4919)
   t64 = (v4953 * v4946)
   t65 = (v4955 + v4963)
   t66 = (v5003 - v5001)
   t67 = (v5005 * v4946)
   t68 = (v5013 + v5001)
   t69 = (v5040 - v5001)
   t70 = (v5052 + v5044)
   t71 = (v5038 - v5001)
   t72 = (v5077 + v5064)
   t73 = (v5085 - v5093)
   t74 = (v5105 + v5097)
   t75 = (v4928 * v3678)
   t76 = (v5142 - v5138)
   t77 = (v5158 + v5150)
   t78 = (v5182 - v5138)
   t79 = (v5198 + v5190)
   t80 = (v5208 + v4915)
   t81 = (v4915 - v5218)
   t82 = (v5230 + v5222)
   t83 = (v5252 + v5244)
   t84 = (v5274 + v5266)
   t85 = (v5130 + v5001)
   t86 = -(v5130)
   t87 = (v5336 + v3366)
   t88 = (v5346 * v5001)
   t89 = (v5348 - v5338)
   t90 = (v5001 - v5338)
   t91 = (v5364 - v5360)
   t92 = (v5384 - v5338)
   t93 = (v5338 + v5360)
   t94 = (v5386 - v5360)
   t95 = (v5138 + v4963)
   t96 = (v5484 + v5486)
   t97 = (v5490 - v5488)
   t98 = (v5486 + v5500)
   t99 = (v5514 - v5512)
  t100 = (v5500 + v5488)
  t101 = (v5536 + v5528)
  t102 = (v5218 + v3716)
  t103 = (v5618 + v5610)
  t104 = (v5620 + v4854)
  t105 = (v6074 + v6082)
  t106 = (v6315 >> 0x24)
  t107 = (v6326 * v6324)
  t108 = extract<127:64>((zext<?>(v6326) * 0xf28bb1b000000000))
  t109 = zext<?>(v6356)
  t110 = (v6357 + (v6357 * 0x8))
  t111 = zext<?>(v6366)
  t112 = (v6386 & v6313)
  t113 = (v6388 * v6395)
  t114 = extract<127:64>((sext<?>(v6388) * 0xffffffffffffffffaefe772dcf28bb1b))
  t115 = (v6402 + v6333)
  t116 = zext<?>(v6412)
  t117 = zext<?>(v6542)
  t118 = zext<?>(v6545)
  t119 = zext<?>(v6555)
  t120 = zext<?>(v6558)
  t121 = zext<?>(v6566)
  t122 = zext<?>(v6575)
  t123 = zext<?>(v6584)
  t124 = zext<?>(v6592)
  t125 = zext<?>(v6601)
  t126 = zext<?>(v6604)
  t127 = zext<?>(v6613)
  t128 = (v6621 >> 0x17)
  t129 = zext<?>(v6630)
  t130 = zext<?>(v6633)
  t131 = (v6641 >> 0x16)
  t132 = zext<?>(v6650)
  t133 = concat(0x0, (((~(v6667) & ~(v6671)) == 1) ? 0x1 : 0x0))
  t134 = zext<?>(v6683)
  t135 = zext<?>(v6694)
  t136 = zext<?>(v6703)
  t137 = (v6704 << 0x17)
  t138 = (v6614 | v6714)
  t139 = zext<?>(v6729)
  t140 = (v6732 >> 0x2e)
  t141 = zext<?>(v6741)
  t142 = zext<?>(v6749)
  t143 = zext<?>(v6757)
  t144 = zext<?>(v6765)
  t145 = (v6404 >> 0x2d)
  t146 = zext<?>(v6780)
  t147 = concat(0x0, (((~(v6797) & ~(v6801)) == 1) ? 0x1 : 0x0))
  t148 = zext<?>(v6805)
  t149 = zext<?>(v6813)
  t150 = concat(0x0, ((v6834 == 1) ? 0x1 : 0x0))
  t151 = zext<?>(v6838)
  t152 = zext<?>(v6846)
  t153 = zext<?>(v6854)
  t154 = zext<?>(v6885)
  t155 = zext<?>(v6898)
  t156 = (v6907 & v6721)
  t157 = zext<?>(v6916)
  t158 = (v6917 << 0x2e)
  t159 = (v6909 | v6925)
  t160 = (v6932 - v6952)
  t161 = (v6968 + v6960)
  t162 = (v7438 ^ v7434)
  t163 = (v7440 * v7434)
  t164 = (v7451 >> 0x3c)
  t165 = (v7460 >> 0x20)
  t166 = (v7462 >> (zext<64>(extract<7:0>(v7453)) & 0x3f))
  t167 = (v7478 ^ v7476)
  t168 = (v7482 * v7476)
  t169 = (v7493 >> 0x3c)
  t170 = (v7502 >> 0x20)
  t171 = (v7504 >> (zext<64>(extract<7:0>(v7495)) & 0x3f))
  t172 = (v7469 ^ v7447)
  t173 = (v7518 * v7434)
  t174 = (v7511 ^ v7489)
  t175 = (v7529 * v7476)
  t176 = (v7525 ^ v7536)
  t177 = (v7547 ^ v7540)
  t178 = (v7558 ^ v7556)
  t179 = (v7560 * v7556)
  t180 = (v7571 >> 0x3c)
  t181 = (v7580 >> 0x20)
  t182 = (v7582 >> (zext<64>(extract<7:0>(v7573)) & 0x3f))
  t183 = (v7589 ^ v7567)
  t184 = (v7596 * v7556)
  t185 = (v7603 ^ v7536)
  t186 = (v7614 ^ v7607)
  t187 = (v7616 | v7549)
  t188 = concat(0x0, ((v7666 == 1) ? 0x1 : 0x0))
  t189 = (v7672 ^ v7670)
  t190 = (v7674 * v7670)
  t191 = (v7685 >> 0x3c)
  t192 = (v7694 >> 0x20)
  t193 = (v7696 >> (zext<64>(extract<7:0>(v7687)) & 0x3f))
  t194 = (v7703 ^ v7681)
  t195 = (v7710 * v7670)
  t196 = (v7717 ^ v7536)
  t197 = concat(0x0, ((v7743 == 1) ? 0x1 : 0x0))
  t198 = (v7773 ^ v7771)
  t199 = (v7775 * v7771)
  t200 = (v7786 >> 0x3c)
  t201 = (v7795 >> 0x20)
  t202 = (v7797 >> (zext<64>(extract<7:0>(v7788)) & 0x3f))
  t203 = (v7804 ^ v7782)
  t204 = (v7811 * v7771)
  t205 = (v7818 ^ v7536)
  t206 = (v7858 + v7850)
  t207 = (v7870 ^ v7868)
  t208 = (v7872 * v7868)
  t209 = (v7883 >> 0x3c)
  t210 = (v7892 >> 0x20)
  t211 = (v7894 >> (zext<64>(extract<7:0>(v7885)) & 0x3f))
  t212 = (v7901 ^ v7879)
  t213 = (v7920 * v7868)
  t214 = (v7933 ^ v7931)
  t215 = (v7935 * v7931)
  t216 = (v7946 >> 0x3c)
  t217 = (v7955 >> 0x20)
  t218 = (v7957 >> (zext<64>(extract<7:0>(v7948)) & 0x3f))
  t219 = (v7964 ^ v7942)
  t220 = (v7971 * v7931)
  t221 = (v7978 ^ v7927)
  t222 = (v7991 ^ v7989)
  t223 = (v7993 * v7989)
  t224 = (v8004 >> 0x3c)
  t225 = (v8013 >> 0x20)
  t226 = (v8015 >> (zext<64>(extract<7:0>(v8006)) & 0x3f))
  t227 = (v8029 ^ v7982)
  t228 = (v8022 ^ v8000)
  t229 = (v8038 * v7989)
  t230 = (v8045 ^ v7927)
  t231 = (v8056 ^ v8049)
  t232 = (v8058 | v8031)
  t233 = concat(0x0, ((v8108 == 1) ? 0x1 : 0x0))
  t234 = (v8132 ^ v8130)
  t235 = (v8134 * v8130)
  t236 = (v8145 >> 0x3c)
  t237 = (v8154 >> 0x20)
  t238 = (v8156 >> (zext<64>(extract<7:0>(v8147)) & 0x3f))
  t239 = (v8163 ^ v8141)
  t240 = (v8170 * v8130)
  t241 = (v8177 ^ v7927)
  t242 = (v8188 ^ v8181)
  t243 = concat(0x0, ((v8195 == 1) ? 0x1 : 0x0))
  t244 = (v8236 ^ v8234)
  t245 = (v8238 * v8234)
  t246 = (v8249 >> 0x3c)
  t247 = (v8258 >> 0x20)
  t248 = (v8260 >> (zext<64>(extract<7:0>(v8251)) & 0x3f))
  t249 = (v8267 ^ v8245)
  t250 = (v8274 * v8234)
  t251 = (v8281 ^ v7927)
  t252 = (v8308 + v8300)
  t253 = (v8798 + v8790)
  t254 = (v9111 - v9113)
  t255 = (v9113 * v9159)
  t256 = (v9256 * v6460)
  t257 = (v9279 * v6082)
  t258 = (v9298 & v9310)
  t259 = (v9335 >> 0x25)
  t260 = zext<?>(v9346)
  t261 = zext<?>(v9362)
  t262 = zext<?>(v9386)
  t263 = (v9387 << 0x25)
  t264 = (v9491 - v9419)
  t265 = -(v9419)
  t266 = (v9740 * v9736)
  t267 = (v9746 * v9738)
  t268 = (v9757 + v9742)
  t269 = (v9807 + v9787)
  t270 = (v9830 + v9822)
  t271 = (v9971 | v8103)
  t272 = concat(extract<63:8>(v10019), ((v9978 == 0) ? 0x1 : 0x0))
  t273 = concat(extract<63:8>(v10019), (((v9978 == 0) ? 0x1 : 0x0) | 0x1))
  t274 = zext<?>(v10073)
  t275 = zext<?>(v10076)
  t276 = (v10091 * v10084)
  t277 = (v10097 + v10093)
  t278 = (v10099 + 0x1)
  t279 = (v10107 * v6486)
  t280 = (v10136 * v10138)
  t281 = (v10238 - v10236)
  t282 = (v10248 + v10240)
  t283 = (v10286 - v10262)
  t284 = (v10298 - v10296)
  t285 = (v10314 + v10306)
  t286 = (v10262 + v10296)
  t287 = (v10340 + v10332)
  t288 = (v10373 + v10296)
  t289 = (v10375 + v8720)
  t290 = (v10590 + v8812)
  t291 = (v10772 * v10770)
  t292 = (v10778 >> 0x20)
  t293 = (v10787 >> 0x3c)
  t294 = (v10780 >> (zext<64>(extract<7:0>(v10789)) & 0x3f))
  t295 = (v10796 ^ v10774)
  t296 = (v10805 * v10770)
  t297 = (v10812 ^ v10766)
  t298 = (v10837 * v10816)
  t299 = -(v10839)
  t300 = (v10855 * v10816)
  t301 = (v10861 ^ v10766)
  t302 = (v10863 ^ v10857)
  t303 = (v10877 * v10816)
  t304 = (v10883 - v10879)
  t305 = extract<63:56>(v2048)
  t306 = extract<55:48>(v2048)
  t307 = extract<47:40>(v2048)
  t308 = extract<39:32>(v2048)
  t309 = extract<31:24>(v2048)
  t310 = extract<23:16>(v2048)
  t311 = extract<15:8>(v2048)
  t312 = extract<63:56>(v2050)
  t313 = extract<55:48>(v2050)
  t314 = extract<47:40>(v2050)
  t315 = extract<39:32>(v2050)
  t316 = extract<31:24>(v2050)
  t317 = extract<23:16>(v2050)
  t318 = extract<15:8>(v2050)
  t319 = extract<63:56>(v2054)
  t320 = extract<55:48>(v2054)
  t321 = extract<47:40>(v2054)
  t322 = extract<39:32>(v2054)
  t323 = extract<31:24>(v2054)
  t324 = extract<23:16>(v2054)
  t325 = extract<15:8>(v2054)
  t326 = extract<63:56>(v2058)
  t327 = extract<55:48>(v2058)
  t328 = extract<47:40>(v2058)
  t329 = extract<39:32>(v2058)
  t330 = extract<31:24>(v2058)
  t331 = extract<23:16>(v2058)
  t332 = extract<15:8>(v2058)
  t333 = extract<63:56>(v2056)
  t334 = extract<55:48>(v2056)
  t335 = extract<47:40>(v2056)
  t336 = extract<39:32>(v2056)
  t337 = extract<31:24>(v2056)
  t338 = extract<23:16>(v2056)
  t339 = extract<15:8>(v2056)
  t340 = extract<63:56>(v2051)
  t341 = extract<55:48>(v2051)
  t342 = extract<47:40>(v2051)
  t343 = extract<39:32>(v2051)
  t344 = extract<31:24>(v2051)
  t345 = extract<23:16>(v2051)
  t346 = extract<15:8>(v2051)
  t347 = extract<63:56>(v2053)
  t348 = extract<55:48>(v2053)
  t349 = extract<47:40>(v2053)
  t350 = extract<39:32>(v2053)
  t351 = extract<31:24>(v2053)
  t352 = extract<23:16>(v2053)
  t353 = extract<15:8>(v2053)
  t354 = extract<63:56>(v2055)
  t355 = extract<55:48>(v2055)
  t356 = extract<47:40>(v2055)
  t357 = extract<39:32>(v2055)
  t358 = extract<31:24>(v2055)
  t359 = extract<23:16>(v2055)
  t360 = extract<15:8>(v2055)
  t361 = extract<63:56>(v2057)
  t362 = extract<55:48>(v2057)
  t363 = extract<47:40>(v2057)
  t364 = extract<39:32>(v2057)
  t365 = extract<31:24>(v2057)
  t366 = extract<23:16>(v2057)
  t367 = extract<15:8>(v2057)
  t368 = extract<63:56>(v2403)
  t369 = extract<55:48>(v2403)
  t370 = extract<47:40>(v2403)
  t371 = extract<39:32>(v2403)
  t372 = extract<31:24>(v2403)
  t373 = extract<23:16>(v2403)
  t374 = extract<15:8>(v2403)
  t375 = extract<63:56>(v2059)
  t376 = extract<55:48>(v2059)
  t377 = extract<47:40>(v2059)
  t378 = extract<39:32>(v2059)
  t379 = extract<31:24>(v2059)
  t380 = extract<23:16>(v2059)
  t381 = extract<15:8>(v2059)
  t382 = extract<63:56>(v2049)
  t383 = extract<55:48>(v2049)
  t384 = extract<47:40>(v2049)
  t385 = extract<39:32>(v2049)
  t386 = extract<31:24>(v2049)
  t387 = extract<23:16>(v2049)
  t388 = extract<15:8>(v2049)
  t389 = (v3596 - v3603)
  t390 = (extract<31:0>(v3615) & extract<31:0>(v3543))
  t391 = extract<63:56>(v3659)
  t392 = extract<55:48>(v3659)
  t393 = extract<47:40>(v3659)
  t394 = extract<39:32>(v3659)
  t395 = extract<31:24>(v3659)
  t396 = extract<23:16>(v3659)
  t397 = extract<15:8>(v3659)
  t398 = extract<63:56>(v3678)
  t399 = extract<55:48>(v3678)
  t400 = extract<47:40>(v3678)
  t401 = extract<39:32>(v3678)
  t402 = extract<31:24>(v3678)
  t403 = extract<23:16>(v3678)
  t404 = extract<15:8>(v3678)
  t405 = extract<63:56>(v3618)
  t406 = extract<55:48>(v3618)
  t407 = extract<47:40>(v3618)
  t408 = extract<39:32>(v3618)
  t409 = extract<31:24>(v3617)
  t410 = extract<23:16>(v3617)
  t411 = extract<15:8>(v3617)
  t412 = extract<63:56>(v3716)
  t413 = extract<55:48>(v3716)
  t414 = extract<47:40>(v3716)
  t415 = extract<39:32>(v3716)
  t416 = extract<31:24>(v3716)
  t417 = extract<23:16>(v3716)
  t418 = extract<15:8>(v3716)
  t419 = extract<63:56>(v3748)
  t420 = extract<55:48>(v3748)
  t421 = extract<47:40>(v3748)
  t422 = extract<39:32>(v3748)
  t423 = extract<31:24>(v3748)
  t424 = extract<23:16>(v3748)
  t425 = extract<15:8>(v3748)
  t426 = extract<63:56>(v3761)
  t427 = extract<55:48>(v3761)
  t428 = extract<47:40>(v3761)
  t429 = extract<39:32>(v3761)
  t430 = extract<31:24>(v3761)
  t431 = extract<23:16>(v3761)
  t432 = extract<15:8>(v3761)
  t433 = extract<63:56>(v3896)
  t434 = extract<55:48>(v3896)
  t435 = extract<47:40>(v3896)
  t436 = extract<39:32>(v3896)
  t437 = extract<31:24>(v3896)
  t438 = extract<23:16>(v3896)
  t439 = extract<15:8>(v3896)
  t440 = extract<63:56>(v4854)
  t441 = extract<55:48>(v4854)
  t442 = extract<47:40>(v4854)
  t443 = extract<39:32>(v4854)
  t444 = extract<31:24>(v4854)
  t445 = extract<23:16>(v4854)
  t446 = extract<15:8>(v4854)
  t447 = extract<63:56>(v4898)
  t448 = extract<55:48>(v4898)
  t449 = extract<47:40>(v4898)
  t450 = extract<39:32>(v4898)
  t451 = extract<31:24>(v4898)
  t452 = extract<23:16>(v4898)
  t453 = extract<15:8>(v4898)
  t454 = extract<63:56>(v4982)
  t455 = extract<55:48>(v4982)
  t456 = extract<47:40>(v4982)
  t457 = extract<39:32>(v4982)
  t458 = extract<31:24>(v4982)
  t459 = extract<23:16>(v4982)
  t460 = extract<15:8>(v4982)
  t461 = extract<63:56>(v5017)
  t462 = extract<55:48>(v5017)
  t463 = extract<47:40>(v5017)
  t464 = extract<39:32>(v5017)
  t465 = extract<31:24>(v5017)
  t466 = extract<23:16>(v5017)
  t467 = extract<15:8>(v5017)
  t468 = extract<63:56>(v5315)
  t469 = extract<55:48>(v5315)
  t470 = extract<47:40>(v5315)
  t471 = extract<39:32>(v5315)
  t472 = extract<31:24>(v5315)
  t473 = extract<23:16>(v5315)
  t474 = extract<15:8>(v5315)
  t475 = extract<63:56>(v5430)
  t476 = extract<55:48>(v5430)
  t477 = extract<47:40>(v5430)
  t478 = extract<39:32>(v5430)
  t479 = extract<31:24>(v5430)
  t480 = extract<23:16>(v5430)
  t481 = extract<15:8>(v5430)
  t482 = extract<63:56>(v5465)
  t483 = extract<55:48>(v5465)
  t484 = extract<47:40>(v5465)
  t485 = extract<39:32>(v5465)
  t486 = extract<31:24>(v5465)
  t487 = extract<23:16>(v5465)
  t488 = extract<15:8>(v5465)
  t489 = extract<63:56>(v5546)
  t490 = extract<55:48>(v5546)
  t491 = extract<47:40>(v5546)
  t492 = extract<39:32>(v5546)
  t493 = extract<31:24>(v5546)
  t494 = extract<23:16>(v5546)
  t495 = extract<15:8>(v5546)
  t496 = extract<63:56>(v5644)
  t497 = extract<55:48>(v5644)
  t498 = extract<47:40>(v5644)
  t499 = extract<39:32>(v5644)
  t500 = extract<31:24>(v5644)
  t501 = extract<23:16>(v5644)
  t502 = extract<15:8>(v5644)
  t503 = extract<63:56>(v6082)
  t504 = extract<55:48>(v6082)
  t505 = extract<47:40>(v6082)
  t506 = extract<39:32>(v6082)
  t507 = extract<31:24>(v6082)
  t508 = extract<23:16>(v6082)
  t509 = extract<15:8>(v6082)
  t510 = (extract<31:0>(v6317) << 0x2)
  t511 = (extract<95:64>((zext<?>(v6326) * 0xf28bb1b000000000)) - extract<31:0>(v6364))
  t512 = ((extract<95:64>((sext<?>(v6388) * 0xffffffffffffffffaefe772dcf28bb1b)) + v6366) + zext<?>(v6406))
  t513 = extract<63:56>(v6432)
  t514 = extract<55:48>(v6432)
  t515 = extract<47:40>(v6432)
  t516 = extract<39:32>(v6432)
  t517 = extract<31:24>(v6432)
  t518 = extract<23:16>(v6432)
  t519 = extract<15:8>(v6432)
  t520 = extract<63:56>(v6447)
  t521 = extract<55:48>(v6447)
  t522 = extract<47:40>(v6447)
  t523 = extract<39:32>(v6447)
  t524 = extract<31:24>(v6447)
  t525 = extract<23:16>(v6447)
  t526 = extract<15:8>(v6447)
  t527 = extract<63:56>(v6460)
  t528 = extract<55:48>(v6460)
  t529 = extract<47:40>(v6460)
  t530 = extract<39:32>(v6460)
  t531 = extract<31:24>(v6460)
  t532 = extract<23:16>(v6460)
  t533 = extract<15:8>(v6460)
  t534 = extract<63:56>(v6473)
  t535 = extract<55:48>(v6473)
  t536 = extract<47:40>(v6473)
  t537 = extract<39:32>(v6473)
  t538 = extract<31:24>(v6473)
  t539 = extract<23:16>(v6473)
  t540 = extract<15:8>(v6473)
  t541 = extract<63:56>(v6486)
  t542 = extract<55:48>(v6486)
  t543 = extract<47:40>(v6486)
  t544 = extract<39:32>(v6486)
  t545 = extract<31:24>(v6486)
  t546 = extract<23:16>(v6486)
  t547 = extract<15:8>(v6486)
  t548 = extract<63:56>(v6499)
  t549 = extract<55:48>(v6499)
  t550 = extract<47:40>(v6499)
  t551 = extract<39:32>(v6499)
  t552 = extract<31:24>(v6499)
  t553 = extract<23:16>(v6499)
  t554 = extract<15:8>(v6499)
  t555 = extract<63:56>(v6512)
  t556 = extract<55:48>(v6512)
  t557 = extract<47:40>(v6512)
  t558 = extract<39:32>(v6512)
  t559 = extract<31:24>(v6512)
  t560 = extract<23:16>(v6512)
  t561 = extract<15:8>(v6512)
  t562 = extract<31:0>(v6404)
  t563 = (v6542 & 0x7fffff)
  t564 = (v6555 & 0x27a36c)
  t565 = (v6558 + v6558)
  t566 = (0x27a36c + extract<31:0>(v6404))
  t567 = (v6575 & 0x7fffff)
  t568 = -(v6566)
  t569 = extract<31:0>((v6404 + v6593))
  t570 = (v6601 + 0x27a36c)
  t571 = (v6604 & 0x7fffff)
  t572 = extract<31:0>(v6623)
  t573 = (v6630 & 0x7fffff)
  t574 = (extract<31:0>(v6643) & 0x234258)
  t575 = (v6613 - v6584)
  t576 = (v6584 - v6545)
  t577 = ((extract<31:0>(v6623) + 0x11a12c) + zext<?>(v6677))
  t578 = (v6683 - v6650)
  t579 = (v6694 - extract<31:0>(v6673))
  t580 = extract<7:0>(v6412)
  t581 = zext<?>(v6728)
  t582 = (v6729 << 0x12)
  t583 = (v6741 | extract<31:0>(v6734))
  t584 = (v6703 & 0x7fffff)
  t585 = (v6683 & 0x7fffff)
  t586 = (extract<31:0>(v6773) & 0x28ad0)
  t587 = (v6757 - v6765)
  t588 = (v6650 | extract<31:0>(v6673))
  t589 = -(v6805)
  t590 = (v6813 & 0x7fffff)
  t591 = (extract<31:0>(v6836) & extract<31:0>(v6673))
  t592 = (v6838 | extract<31:0>(v6803))
  t593 = (v6846 | v6780)
  t594 = (v6765 - v6633)
  t595 = (v6749 + zext<?>(v6864))
  t596 = (v6885 - v6854)
  t597 = (v6898 + 0x14568)
  t598 = extract<63:56>(v6932)
  t599 = extract<55:48>(v6932)
  t600 = extract<47:40>(v6932)
  t601 = extract<39:32>(v6932)
  t602 = extract<31:24>(v6932)
  t603 = extract<23:16>(v6932)
  t604 = extract<15:8>(v6932)
  t605 = (v7728 - v7735)
  t606 = extract<63:56>(v7822)
  t607 = extract<55:48>(v7822)
  t608 = extract<47:40>(v7822)
  t609 = extract<39:32>(v7822)
  t610 = extract<31:24>(v7822)
  t611 = extract<23:16>(v7822)
  t612 = extract<15:8>(v7822)
  t613 = extract<63:56>(v8103)
  t614 = extract<55:48>(v8103)
  t615 = extract<47:40>(v8103)
  t616 = extract<39:32>(v8103)
  t617 = extract<31:24>(v8103)
  t618 = extract<23:16>(v8103)
  t619 = extract<15:8>(v8103)
  t620 = extract<63:56>(v8190)
  t621 = extract<55:48>(v8190)
  t622 = extract<47:40>(v8190)
  t623 = extract<39:32>(v8190)
  t624 = extract<31:24>(v8190)
  t625 = extract<23:16>(v8190)
  t626 = extract<15:8>(v8190)
  t627 = extract<63:56>(v8812)
  t628 = extract<55:48>(v8812)
  t629 = extract<47:40>(v8812)
  t630 = extract<39:32>(v8812)
  t631 = extract<31:24>(v8812)
  t632 = extract<23:16>(v8812)
  t633 = extract<15:8>(v8812)
  t634 = extract<63:56>(v9215)
  t635 = extract<55:48>(v9215)
  t636 = extract<47:40>(v9215)
  t637 = extract<39:32>(v9215)
  t638 = extract<31:24>(v9215)
  t639 = extract<23:16>(v9215)
  t640 = extract<15:8>(v9215)
  t641 = extract<63:56>(v9264)
  t642 = extract<55:48>(v9264)
  t643 = extract<47:40>(v9264)
  t644 = extract<39:32>(v9264)
  t645 = extract<31:24>(v9264)
  t646 = extract<23:16>(v9264)
  t647 = extract<15:8>(v9264)
  t648 = extract<31:0>(v9337)
  t649 = (extract<31:0>(v9337) + zext<?>(v9356))
  t650 = (v9362 - (v9346 + zext<?>(v9380)))
  t651 = extract<63:56>(v9493)
  t652 = extract<55:48>(v9493)
  t653 = extract<47:40>(v9493)
  t654 = extract<39:32>(v9493)
  t655 = extract<31:24>(v9493)
  t656 = extract<23:16>(v9493)
  t657 = extract<15:8>(v9493)
  t658 = extract<63:56>(v9982)
  t659 = extract<55:48>(v9982)
  t660 = extract<47:40>(v9982)
  t661 = extract<39:32>(v9982)
  t662 = extract<31:24>(v9982)
  t663 = extract<23:16>(v9982)
  t664 = extract<15:8>(v9982)
  t665 = extract<63:56>(v10006)
  t666 = extract<55:48>(v10006)
  t667 = extract<47:40>(v10006)
  t668 = extract<39:32>(v10006)
  t669 = extract<31:24>(v10006)
  t670 = extract<23:16>(v10006)
  t671 = extract<15:8>(v10006)
  t672 = extract<63:56>(v10019)
  t673 = extract<55:48>(v10019)
  t674 = extract<47:40>(v10019)
  t675 = extract<39:32>(v10019)
  t676 = extract<31:24>(v10019)
  t677 = extract<23:16>(v10019)
  t678 = extract<15:8>(v10019)
  t679 = extract<63:56>(v9728)
  t680 = extract<55:48>(v9728)
  t681 = extract<47:40>(v9728)
  t682 = extract<39:32>(v9728)
  t683 = extract<31:24>(v9728)
  t684 = extract<23:16>(v9728)
  t685 = extract<15:8>(v9728)
  t686 = extract<63:56>(v9948)
  t687 = extract<55:48>(v9948)
  t688 = extract<47:40>(v9948)
  t689 = extract<39:32>(v9948)
  t690 = extract<31:24>(v9948)
  t691 = extract<23:16>(v9948)
  t692 = extract<15:8>(v9948)
  t693 = (((v9978 == 0) ? 0x1 : 0x0) | 0x1)
  t694 = zext<?>(v10072)
  t695 = (v10073 & 0x1)
  t696 = extract<63:56>(v10114)
  t697 = extract<55:48>(v10114)
  t698 = extract<47:40>(v10114)
  t699 = extract<39:32>(v10114)
  t700 = extract<31:24>(v10114)
  t701 = extract<23:16>(v10114)
  t702 = extract<15:8>(v10114)
  t703 = extract<63:56>(v10354)
  t704 = extract<55:48>(v10354)
  t705 = extract<47:40>(v10354)
  t706 = extract<39:32>(v10354)
  t707 = extract<31:24>(v10354)
  t708 = extract<23:16>(v10354)
  t709 = extract<15:8>(v10354)
  t710 = extract<63:56>(v10383)
  t711 = extract<55:48>(v10383)
  t712 = extract<47:40>(v10383)
  t713 = extract<39:32>(v10383)
  t714 = extract<31:24>(v10383)
  t715 = extract<23:16>(v10383)
  t716 = extract<15:8>(v10383)
  t717 = extract<63:56>(v10644)
  t718 = extract<55:48>(v10644)
  t719 = extract<47:40>(v10644)
  t720 = extract<39:32>(v10644)
  t721 = extract<31:24>(v10644)
  t722 = extract<23:16>(v10644)
  t723 = extract<15:8>(v10644)
  t724 = extract<63:56>(v10652)
  t725 = extract<55:48>(v10652)
  t726 = extract<47:40>(v10652)
  t727 = extract<39:32>(v10652)
  t728 = extract<31:24>(v10652)
  t729 = extract<23:16>(v10652)
  t730 = extract<15:8>(v10652)
  t731 = extract<63:56>(v10684)
  t732 = extract<55:48>(v10684)
  t733 = extract<47:40>(v10684)
  t734 = extract<39:32>(v10684)
  t735 = extract<31:24>(v10684)
  t736 = extract<23:16>(v10684)
  t737 = extract<15:8>(v10684)
  t738 = extract<63:56>(v10682)
  t739 = extract<55:48>(v10682)
  t740 = extract<47:40>(v10682)
  t741 = extract<39:32>(v10682)
  t742 = extract<31:24>(v10682)
  t743 = extract<23:16>(v10682)
  t744 = extract<15:8>(v10682)
  t745 = extract<7:0>(v10830)
  t746 = (0x2 * extract<7:0>(v10830))
  t747 = (0x3 * extract<7:0>(v10830))
  t748 = (0x4 * extract<7:0>(v10830))
  t749 = (0x5 * extract<7:0>(v10830))
  t750 = (0x6 * extract<7:0>(v10830))
  t751 = (0x7 * extract<7:0>(v10830))
  t752 = (0x8 * extract<7:0>(v10830))
  t753 = (0x9 * extract<7:0>(v10830))
  t754 = (0xa * extract<7:0>(v10830))
  t755 = (0xb * extract<7:0>(v10830))
  t756 = (0xc * extract<7:0>(v10830))
  t757 = (0xd * extract<7:0>(v10830))
  t758 = (0xe * extract<7:0>(v10830))
  t759 = (0xf * extract<7:0>(v10830))
  t760 = (0x10 * extract<7:0>(v10830))
  t761 = (0x11 * extract<7:0>(v10830))
  t762 = (0x12 * extract<7:0>(v10830))
  t763 = (0x13 * extract<7:0>(v10830))
  t764 = (0x14 * extract<7:0>(v10830))
  t765 = (0x15 * extract<7:0>(v10830))
  t766 = (0x16 * extract<7:0>(v10830))
  t767 = (0x17 * extract<7:0>(v10830))
  t768 = (0x18 * extract<7:0>(v10830))
  t769 = (0x19 * extract<7:0>(v10830))
  t770 = (0x1a * extract<7:0>(v10830))
  t771 = (0x1b * extract<7:0>(v10830))
  t772 = (0x1c * extract<7:0>(v10830))
  t773 = (0x1d * extract<7:0>(v10830))
  t774 = (0x1e * extract<7:0>(v10830))
  t775 = (0x1f * extract<7:0>(v10830))
  t776 = (0x20 * extract<7:0>(v10830))
  t777 = (0x21 * extract<7:0>(v10830))
  t778 = (0x22 * extract<7:0>(v10830))
  t779 = (0x23 * extract<7:0>(v10830))
  t780 = (0x24 * extract<7:0>(v10830))
  t781 = (0x25 * extract<7:0>(v10830))
  t782 = (0x26 * extract<7:0>(v10830))
  t783 = (0x27 * extract<7:0>(v10830))
  t784 = (0x28 * extract<7:0>(v10830))
  t785 = (0x29 * extract<7:0>(v10830))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1401a0448: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140ffdd9a: mov rbp, rsp
    rbp = v2770;

    // 0x140ffdda4: mov rsi, qword ptr [r12 + 0xa8]
    rsi = v2315;

    // 0x140ffddb0: mov rdx, qword ptr [r12 + 0x198]
    rdx = v2731;

    // 0x140ffdde0: mov rdx, qword ptr [r12 + 0xf0]
    rdx = v2406;

    // 0x140ffddff: imul rsi, rdi
    rsi = v2879;

    // 0x140ffde0f: mov r8, rdx
    r8 = v2857;

    // 0x140ffde23: mov r9, rax
    r9 = v2925;

    // 0x140ffde2a: add r9, r10
    r9 = v2921;

    // 0x140ffde2d: mov rbx, rdx
    rbx = v2857;

    // 0x140ffde30: mov r13, rdx
    r13 = v2857;

    // 0x140ffde45: mov rdx, rdi
    rdx = v2975;

    // 0x140ffde4c: add rdx, r9
    rdx = v2938;

    // 0x140ffde69: mov r14, rdx
    r14 = v2988;

    // 0x140ffde6f: add rdx, r11
    rdx = v3012;

    // 0x140ffde72: add r14, r14
    r14 = v3016;

    // 0x140ffde79: mov r12, rdx
    r12 = v3023;

    // 0x140ffde7c: sub rdx, r14
    rdx = v3023;

    // 0x140ffde8f: mov r11, r12
    r11 = v3062;

    // 0x140ffdea0: mov rsi, rcx
    rsi = v3005;

    // 0x140ffdea7: mov r14, r13
    r14 = v2948;

    // 0x140ffdf1e: mov r10, qword ptr [rbp - 0x28]
    r10 = v2673;

    // 0x140ffdf22: mov rax, qword ptr [r10 + 0x158]
    rax = v2059;

    // 0x140ffdf3f: mov r8, rax
    r8 = v3301;

    // 0x140ffdf42: xor r8, rdi
    r8 = t1;

    // 0x140ffdf45: imul r8, rdi
    r8 = t2;

    // 0x140ffdf49: mov rcx, r8
    rcx = v3337;

    // 0x140ffdf4c: shr rcx, 0x3c
    rcx = t3;

    // 0x140ffdf50: mov rbx, r8
    rbx = v3337;

    // 0x140ffdf53: shr rbx, 0x20
    rbx = t4;

    // 0x140ffdf57: shr rbx, cl
    rbx = t5;

    // 0x140ffdf61: xor rbx, r8
    rbx = t6;

    // 0x140ffdf64: imul rbx, rdi
    rbx = t7;

    // 0x140ffdf72: mov rdi, rax
    rdi = v3301;

    // 0x140ffdf75: xor rdi, rdx
    rdi = t8;

    // 0x140ffdf78: imul rdi, rdx
    rdi = t9;

    // 0x140ffdf7c: mov rcx, rdi
    rcx = v3406;

    // 0x140ffdf7f: shr rcx, 0x3c
    rcx = t10;

    // 0x140ffdf83: mov r8, rdi
    r8 = v3406;

    // 0x140ffdf86: shr r8, 0x20
    r8 = t11;

    // 0x140ffdf8a: shr r8, cl
    r8 = t12;

    // 0x140ffdf8d: xor r8, rdi
    r8 = t13;

    // 0x140ffdf90: imul r8, rdx
    r8 = t14;

    // 0x140ffdf94: xor r8, rbx
    r8 = t15;

    // 0x140ffdfa1: xor rdi, r8
    rdi = t16;

    // 0x140ffdfae: mov r8, rax
    r8 = v3301;

    // 0x140ffdfb1: xor r8, rdx
    r8 = t17;

    // 0x140ffdfb4: imul r8, rdx
    r8 = t18;

    // 0x140ffdfb8: mov rcx, r8
    rcx = v3473;

    // 0x140ffdfbb: shr rcx, 0x3c
    rcx = t19;

    // 0x140ffdfbf: mov r9, r8
    r9 = v3473;

    // 0x140ffdfc2: shr r9, 0x20
    r9 = t20;

    // 0x140ffdfc6: shr r9, cl
    r9 = t21;

    // 0x140ffdfc9: xor r9, r8
    r9 = t22;

    // 0x140ffdfcc: imul r9, rdx
    r9 = t23;

    // 0x140ffdfd0: xor r9, rbx
    r9 = t24;

    // 0x140ffdfdd: xor rcx, r9
    rcx = t25;

    // 0x140ffdfe2: or rcx, rdi
    rcx = t26;

    // 0x140ffdfe5: sete dl
    rdx = t27;

    // 0x140ffdff2: mov r8, rax
    r8 = v3301;

    // 0x140ffdff5: xor r8, rdi
    r8 = t28;

    // 0x140ffdff8: imul r8, rdi
    r8 = t29;

    // 0x140ffdffc: mov rcx, r8
    rcx = v3556;

    // 0x140ffdfff: shr rcx, 0x3c
    rcx = t30;

    // 0x140ffe003: mov r9, r8
    r9 = v3556;

    // 0x140ffe006: shr r9, 0x20
    r9 = t31;

    // 0x140ffe00a: shr r9, cl
    r9 = t32;

    // 0x140ffe00d: xor r9, r8
    r9 = t33;

    // 0x140ffe010: imul r9, rdi
    r9 = t34;

    // 0x140ffe014: xor r9, rbx
    r9 = t35;

    // 0x140ffe02a: sete r12b
    r12 = t36;

    // 0x140ffe02e: and r12d, edx
    r12 = t37;

    // 0x140ffe03b: mov r11, qword ptr [rbp - 0x30]
    r11 = v2805;

    // 0x140ffe056: mov r8, qword ptr [r10 + 8]
    r8 = v2048;

    // 0x140ffe05a: add r8, rdi
    r8 = t38;

    // 0x140ffe061: add rdi, qword ptr [r10 + 0x170]
    rdi = t39;

    // 0x140ffe079: imul rdi, r12
    rdi = t40;

    // 0x140ffe07d: mov r14, r12
    r14 = v3618;

    // 0x140ffe084: add rdi, qword ptr [r10 + 0xc0]
    rdi = t41;

    // 0x140ffe092: mov rdi, qword ptr [r10]
    rdi = v2710;

    // 0x140ffe099: mov rdi, qword ptr [r10 + 0x30]
    rdi = v2050;

    // 0x140ffe0a4: mov rdi, qword ptr [r10 + 0x50]
    rdi = v2054;

    // 0x140ffe0b9: mov rdi, qword ptr [rbp - 0x18]
    rdi = v2891;

    // 0x140ffe0e6: mov rdx, r15
    rdx = v3817;

    // 0x140ffe0fa: xor rax, rdi
    rax = t42;

    // 0x140ffe0fd: imul rax, rdi
    rax = t43;

    // 0x140ffe101: mov rcx, rax
    rcx = v3846;

    // 0x140ffe104: shr rcx, 0x3c
    rcx = t44;

    // 0x140ffe108: mov r8, rax
    r8 = v3846;

    // 0x140ffe10b: shr r8, 0x20
    r8 = t45;

    // 0x140ffe10f: shr r8, cl
    r8 = t46;

    // 0x140ffe11f: xor r8, rax
    r8 = t47;

    // 0x140ffe122: imul r8, rdi
    r8 = t48;

    // 0x140ffe126: xor r8, rbx
    r8 = t49;

    // 0x140ffe129: mov r10, r8
    r10 = v3896;

    // 0x140ffe13a: mov r9, qword ptr [rbp - 0x10]
    r9 = v2857;

    // 0x140ffe13e: mov rdx, r9
    rdx = v3918;

    // 0x140ffe141: xor rdx, rax
    rdx = v3916;

    // 0x140ffe148: mov rcx, rdx
    rcx = v3929;

    // 0x140ffe14f: mov r13, rdx
    r13 = v3929;

    // 0x140ffe163: mov r8, r9
    r8 = v3918;

    // 0x140ffe166: mov rbx, r9
    rbx = v3918;

    // 0x140ffe169: xor r8, rdi
    r8 = v3958;

    // 0x140ffe170: mov rcx, r8
    rcx = v3971;

    // 0x140ffe177: mov r9, r8
    r9 = v3971;

    // 0x140ffe17e: shr r9, cl
    r9 = v3986;

    // 0x140ffe1a9: mov r9, rbx
    r9 = v3962;

    // 0x140ffe1ac: mov rdx, rbx
    rdx = v3962;

    // 0x140ffe1af: xor rdx, rax
    rdx = v4038;

    // 0x140ffe1b6: mov rcx, rdx
    rcx = v4051;

    // 0x140ffe1bd: mov r8, rdx
    r8 = v4051;

    // 0x140ffe1ec: add rax, r10
    rax = t50;

    // 0x140ffe1ef: imul rax, r14
    rax = t51;

    // 0x140ffe1f6: mov r14, r11
    r14 = v3627;

    // 0x140ffe1f9: mov r10, qword ptr [rbp - 8]
    r10 = v2844;

    // 0x140ffe20e: sub rdx, rax
    rdx = t52;

    // 0x140ffe211: imul rdx, r8
    rdx = v4151;

    // 0x140ffe225: mov r8, r9
    r8 = v4040;

    // 0x140ffe228: mov r11, r9
    r11 = v4040;

    // 0x140ffe22b: xor r8, rdi
    r8 = v4172;

    // 0x140ffe232: mov rcx, r8
    rcx = v4185;

    // 0x140ffe239: mov r9, r8
    r9 = v4185;

    // 0x140ffe24d: mov rbx, r10
    rbx = v4225;

    // 0x140ffe266: mov r10, qword ptr [rsi + rcx]
    r10 = v3366;

    // 0x140ffe26e: mov r9, rdi
    r9 = v4262;

    // 0x140ffe27b: xor r11, rsi
    r11 = v4266;

    // 0x140ffe282: mov rcx, r11
    rcx = v4275;

    // 0x140ffe289: mov rdi, r11
    rdi = v4275;

    // 0x140ffe299: mov rbx, r9
    rbx = v4306;

    // 0x140ffe2a6: add rdx, rax
    rdx = t53;

    // 0x140ffe2a9: sub rdi, rdx
    rdi = t54;

    // 0x140ffe2b6: mov r9, r10
    r9 = v4260;

    // 0x140ffe2c0: mov rcx, r9
    rcx = v4360;

    // 0x140ffe2c7: mov rax, r9
    rax = v4360;

    // 0x140ffe2db: add rsi, rdi
    rsi = t55;

    // 0x140ffe2ec: sub rdi, rdx
    rdi = t56;

    // 0x140ffe2ef: sub rdi, rsi
    rdi = v4405;

    // 0x140ffe303: mov r9, r10
    r9 = v4260;

    // 0x140ffe306: mov r11, r10
    r11 = v4260;

    // 0x140ffe310: mov rcx, r9
    rcx = v4445;

    // 0x140ffe317: mov r10, r9
    r10 = v4445;

    // 0x140ffe342: mov r10, r11
    r10 = v4436;

    // 0x140ffe345: mov r13, r11
    r13 = v4436;

    // 0x140ffe34f: mov rcx, r10
    rcx = v4514;

    // 0x140ffe356: mov r11, r10
    r11 = v4514;

    // 0x140ffe39d: mov r10, r13
    r10 = v4505;

    // 0x140ffe3ab: mov rcx, r10
    rcx = v4634;

    // 0x140ffe3b2: mov r11, r10
    r11 = v4634;

    // 0x140ffe3da: mov r14, r9
    r14 = v4698;

    // 0x140ffe3e7: mov r10, r13
    r10 = v4505;

    // 0x140ffe3f1: mov rcx, r10
    rcx = v4713;

    // 0x140ffe3f8: mov r11, r10
    r11 = v4713;

    // 0x140ffe3ff: shr r11, cl
    r11 = v4728;

    // 0x140ffe413: sub r11, rdx
    r11 = t57;

    // 0x140ffe416: sub r11, rsi
    r11 = v4769;

    // 0x140ffe419: sub r11, rdi
    r11 = v4777;

    // 0x140ffe426: add rax, r11
    rax = t58;

    // 0x140ffe429: add rdx, qword ptr [rbp - 0x40]
    rdx = t59;

    // 0x140ffe42d: add rdx, rsi
    rdx = v4803;

    // 0x140ffe430: add rdx, rdi
    rdx = v4811;

    // 0x140ffe43d: add rcx, rdx
    rcx = t60;

    // 0x140ffe444: mov rdx, r14
    rdx = v4744;

    // 0x140ffe44b: add rcx, rax
    rcx = v4829;

    // 0x140ffe452: mov rsi, qword ptr [rbp - 0x28]
    rsi = v2673;

    // 0x140ffe459: mov rax, qword ptr [rbp - 0x10]
    rax = v2857;

    // 0x140ffe461: mov r10, qword ptr [rbp - 0x78]
    r10 = v3618;

    // 0x140ffe465: imul rax, r10
    rax = t61;

    // 0x140ffe477: imul rdi, r10
    rdi = t62;

    // 0x140ffe47b: mov r13, qword ptr [rbp - 0x80]
    r13 = v4131;

    // 0x140ffe47f: or r10, r13
    r10 = t63;

    // 0x140ffe482: or r10, rbx
    r10 = v4921;

    // 0x140ffe485: mov rax, r10
    rax = v4928;

    // 0x140ffe488: mov r14, qword ptr [rbp - 8]
    r14 = v4579;

    // 0x140ffe48c: or rax, r14
    rax = v4935;

    // 0x140ffe48f: or rax, rdx
    rax = v4939;

    // 0x140ffe492: mov rdx, qword ptr [rbp - 0x20]
    rdx = v3659;

    // 0x140ffe496: imul rdx, rax
    rdx = t64;

    // 0x140ffe4a4: mov rcx, qword ptr [rbp - 0x98]
    rcx = v3629;

    // 0x140ffe4b2: add rdx, r8
    rdx = t65;

    // 0x140ffe4b9: mov r9, qword ptr [rbp - 0x88]
    r9 = v3761;

    // 0x140ffe4c0: mov rdx, qword ptr [rbp - 0x90]
    rdx = v3748;

    // 0x140ffe4c7: sub rdx, r9
    rdx = t66;

    // 0x140ffe4ca: imul rdx, rax
    rdx = t67;

    // 0x140ffe4ce: add rdx, r9
    rdx = t68;

    // 0x140ffe4df: mov r8, qword ptr [rbp - 0x48]
    r8 = v2792;

    // 0x140ffe4e7: sub rax, r9
    rax = t69;

    // 0x140ffe4f4: add rdx, rax
    rdx = t70;

    // 0x140ffe513: sub r8, r9
    r8 = t71;

    // 0x140ffe516: add r8, rax
    r8 = t72;

    // 0x140ffe519: imul rdx, r13
    rdx = v5054;

    // 0x140ffe51d: sub r8, rdx
    r8 = t73;

    // 0x140ffe52a: add rax, r8
    rax = t74;

    // 0x140ffe535: add rax, rdx
    rax = v5093;

    // 0x140ffe538: imul r10, qword ptr [rbp - 0xa0]
    r10 = t75;

    // 0x140ffe543: sub rsi, r10
    rsi = t76;

    // 0x140ffe550: add rdx, rsi
    rdx = t77;

    // 0x140ffe556: mov rcx, r14
    rcx = v4937;

    // 0x140ffe55d: sub r15, rdx
    r15 = v5168;

    // 0x140ffe560: sub r15, r10
    r15 = t78;

    // 0x140ffe56d: add r11, r15
    r11 = t79;

    // 0x140ffe57a: add rsi, rdi
    rsi = t80;

    // 0x140ffe57d: imul rsi, r13
    rsi = v5210;

    // 0x140ffe581: sub rdi, rsi
    rdi = t81;

    // 0x140ffe58e: add r15, rdi
    r15 = t82;

    // 0x140ffe595: sub rdi, r15
    rdi = v5222;

    // 0x140ffe5a2: add r8, rdi
    r8 = t83;

    // 0x140ffe5a9: sub rdi, r8
    rdi = v5244;

    // 0x140ffe5b6: add rbx, rdi
    rbx = t84;

    // 0x140ffe5b9: mov r14, qword ptr [rbp - 0x60]
    r14 = v4744;

    // 0x140ffe5c5: or r14, rcx
    r14 = v5176;

    // 0x140ffe5c8: lea rdi, [rax + r9]
    rdi = t85;

    // 0x140ffe5cc: neg rax
    rax = t86;

    // 0x140ffe5d3: add rax, rdi
    rax = v5301;

    // 0x140ffe5d6: mov r12, qword ptr [rbp - 0x28]
    r12 = v2673;

    // 0x140ffe5df: mov rdi, qword ptr [rbp - 0x10]
    rdi = v4898;

    // 0x140ffe5e3: add rdi, qword ptr [rbp - 0x38]
    rdi = t87;

    // 0x140ffe5f1: imul rcx, r9
    rcx = t88;

    // 0x140ffe5f5: sub rcx, rdi
    rcx = t89;

    // 0x140ffe5f8: imul rcx, r13
    rcx = v5352;

    // 0x140ffe5fc: sub r9, rdi
    r9 = t90;

    // 0x140ffe5ff: sub r9, rcx
    r9 = t91;

    // 0x140ffe607: mov rax, qword ptr [rbp - 0x70]
    rax = v4505;

    // 0x140ffe60b: sub rax, rdi
    rax = t92;

    // 0x140ffe60e: add rdi, rcx
    rdi = t93;

    // 0x140ffe611: sub rax, rcx
    rax = t94;

    // 0x140ffe614: add rdi, r9
    rdi = v5394;

    // 0x140ffe617: sub rax, r9
    rax = v5402;

    // 0x140ffe61e: add rax, rdi
    rax = v5410;

    // 0x140ffe629: add r10, qword ptr [rbp - 0x20]
    r10 = t95;

    // 0x140ffe62d: add r10, rdx
    r10 = v5449;

    // 0x140ffe630: add r10, r11
    r10 = v5457;

    // 0x140ffe63b: mov rdi, qword ptr [rbp - 0x40]
    rdi = v3735;

    // 0x140ffe63f: mov rdx, qword ptr [rbp - 0x18]
    rdx = v3896;

    // 0x140ffe643: lea rax, [rdi + rdx]
    rax = t96;

    // 0x140ffe651: sub rcx, rax
    rcx = t97;

    // 0x140ffe654: imul rcx, r13
    rcx = v5492;

    // 0x140ffe658: add rdx, rcx
    rdx = t98;

    // 0x140ffe65b: mov r10, rdx
    r10 = v5504;

    // 0x140ffe668: sub rdx, r10
    rdx = t99;

    // 0x140ffe670: add rcx, rax
    rcx = t100;

    // 0x140ffe67d: add rax, rcx
    rax = t101;

    // 0x140ffe680: add rax, rdx
    rax = v5538;

    // 0x140ffe6a0: add rsi, qword ptr [rbp - 0xa8]
    rsi = t102;

    // 0x140ffe6a7: add rsi, r15
    rsi = v5586;

    // 0x140ffe6aa: add rsi, r8
    rsi = v5594;

    // 0x140ffe6ad: add rsi, rbx
    rsi = v5602;

    // 0x140ffe6ba: add rax, rsi
    rax = t103;

    // 0x140ffe6bd: add rax, qword ptr [rbp - 0x68]
    rax = t104;

    // 0x140ffe6c8: pop rbp
    rbp = v2057;

    // 0x141837c5b: mov rbp, rsp
    rbp = v5649;

    // 0x141837c65: mov r8, qword ptr [r12 + 0xa8]
    r8 = v2315;

    // 0x141837c71: mov r11, qword ptr [r12 + 0xc0]
    r11 = v2390;

    // 0x141837c79: mov r13, qword ptr [r12 + 0x1a0]
    r13 = v5567;

    // 0x141837ca9: mov rcx, rdx
    rcx = v5716;

    // 0x141837caf: mov rsi, rcx
    rsi = v5720;

    // 0x141837cc9: add rbx, rdi
    rbx = v5752;

    // 0x141837cfa: mov rdi, rdx
    rdi = v5807;

    // 0x141837d0d: mov rdi, rsi
    rdi = v5827;

    // 0x141837d47: sub r8, rdi
    r8 = v5883;

    // 0x141837d6f: sub rsi, rdi
    rsi = v5827;

    // 0x141837d75: add r14, rdi
    r14 = v5940;

    // 0x141837d78: sub rsi, r9
    rsi = v5932;

    // 0x141837d7b: add r14, r9
    r14 = v5948;

    // 0x141837d82: mov r9, r15
    r9 = v5930;

    // 0x141837d85: add r14, rsi
    r14 = v5964;

    // 0x141837dba: add r15, rdx
    r15 = v5988;

    // 0x141837dd4: mov rdi, qword ptr [r12 + 0xf0]
    rdi = v5430;

    // 0x141837de0: add rsi, rdi
    rsi = t105;

    // 0x141837de3: sub rsi, rdx
    rsi = v6095;

    // 0x141837dee: sub rsi, r8
    rsi = v6103;

    // 0x141837df4: add r15, r8
    r15 = v6134;

    // 0x141837df7: mov r11, r9
    r11 = v5976;

    // 0x141837e02: add r15, rsi
    r15 = v6142;

    // 0x141837e33: add rdi, rdx
    rdi = v6177;

    // 0x141837e5e: sub rcx, rsi
    rcx = v6265;

    // 0x141837e72: add rdi, rsi
    rdi = v6291;

    // 0x141837e75: mov r9, rdi
    r9 = v6299;

    // 0x141837e7c: mov r10, qword ptr [rbp - 0x30]
    r10 = v6082;

    // 0x141837e80: mov rdi, r10
    rdi = v6313;

    // 0x141837e83: shr rdi, 0x24
    rdi = t106;

    // 0x141837e91: mov rax, rdi
    rax = v6317;

    // 0x141837e94: mul rcx
    rax = t107;
    rdx = t108;

    // 0x141837e97: mov rsi, rax
    rsi = v6328;

    // 0x141837e9a: mov r11, rdx
    r11 = v6329;

    // 0x141837e9d: add r9, r8
    r9 = v6307;

    // 0x141837ea7: shl edi, 2
    rdi = t109;

    // 0x141837eaa: lea rax, [rdi + rdi*8]
    rax = t110;

    // 0x141837eae: sub r11d, eax
    r11 = t111;

    // 0x141837eb1: mov r8, r12
    r8 = v5323;

    // 0x141837ecb: and rax, r10
    rax = t112;

    // 0x141837ed8: imul rcx
    rax = t113;
    rdx = t114;

    // 0x141837edb: mov rdi, rax
    rdi = v6397;

    // 0x141837ede: add rdi, rsi
    rdi = t115;

    // 0x141837ee1: adc edx, r11d
    rdx = t116;

    // 0x141837eeb: mov rax, qword ptr [r8]
    rax = v4854;

    // 0x141837ef5: mov r11, qword ptr [r8 + 8]
    r11 = v4982;

    // 0x141837ef9: mov rax, qword ptr [r8 + 0x30]
    rax = v5017;

    // 0x141837f01: mov rax, qword ptr [r8 + 0x50]
    rax = v5315;

    // 0x141837f09: mov rax, qword ptr [r8 + 0xe8]
    rax = v2051;

    // 0x141837f14: mov rax, qword ptr [r8 + 0x150]
    rax = v2403;

    // 0x141837f22: mov rax, qword ptr [r8 + 0x170]
    rax = v5465;

    // 0x141837f30: mov rax, qword ptr [r8 + 0x198]
    rax = v5546;

    // 0x141837f48: mov rcx, qword ptr [rbp - 0x20]
    rcx = v5779;

    // 0x141837f56: mov r9d, edi
    r9 = t117;

    // 0x141837f59: and r9d, r10d
    r9 = t118;

    // 0x141837f61: mov ecx, edi
    rcx = t119;

    // 0x141837f63: and ecx, eax
    rcx = t120;

    // 0x141837f65: add ecx, ecx
    rcx = t121;

    // 0x141837f67: add eax, edi
    rax = t122;

    // 0x141837f69: and eax, r10d
    rax = t123;

    // 0x141837f6c: neg ecx
    rcx = t124;

    // 0x141837f6e: lea r8d, [rdi + rcx]
    r8 = t125;

    // 0x141837f72: add r8d, 0x27a36c
    r8 = t126;

    // 0x141837f79: and r8d, r10d
    r8 = t127;

    // 0x141837f7c: mov rsi, rdi
    rsi = v6404;

    // 0x141837f7f: shr rsi, 0x17
    rsi = t128;

    // 0x141837f83: mov ebx, esi
    rbx = t129;

    // 0x141837f85: and ebx, r10d
    rbx = t130;

    // 0x141837f88: mov rcx, rdi
    rcx = v6404;

    // 0x141837f8b: shr rcx, 0x16
    rcx = t131;

    // 0x141837f8f: and ecx, 0x234258
    rcx = t132;

    // 0x141837f9b: seta r13b
    r13 = t133;

    // 0x141837fa2: adc esi, 0x11a12c
    rsi = t134;

    // 0x141837fa8: mov eax, esi
    rax = t134;

    // 0x141837faa: sub eax, ecx
    rax = t135;

    // 0x141837fac: sub eax, r13d
    rax = t136;

    // 0x141837faf: mov r9d, eax
    r9 = t136;

    // 0x141837fb2: shl rax, 0x17
    rax = t137;

    // 0x141837fb6: or r8, rax
    r8 = t138;

    // 0x141837fb9: movzx edx, dl
    rdx = t139;

    // 0x141837fbc: mov rax, rdi
    rax = v6404;

    // 0x141837fbf: shr rax, 0x2e
    rax = t140;

    // 0x141837fc3: shl edx, 0x12
    rdx = t141;

    // 0x141837fc6: or edx, eax
    rdx = t142;

    // 0x141837fc8: and r9d, r10d
    r9 = t143;

    // 0x141837fcb: and esi, r10d
    rsi = t144;

    // 0x141837fce: shr rdi, 0x2d
    rdi = t145;

    // 0x141837fd2: and edi, 0x28ad0
    rdi = t146;

    // 0x141837fdd: seta al
    rax = t147;

    // 0x141837fe0: or ecx, r13d
    rcx = t148;

    // 0x141837fe3: neg ecx
    rcx = t149;

    // 0x141837fee: sete r9b
    r9 = t150;

    // 0x141837ff2: and r9d, r13d
    r9 = t151;

    // 0x141837ff5: or r9d, eax
    r9 = t152;

    // 0x141837ff8: or r9d, edi
    r9 = t153;

    // 0x14183800f: adc edx, 0
    rdx = t154;

    // 0x141838020: sub edx, r9d
    rdx = t155;

    // 0x14183802d: and rcx, r8
    rcx = t156;

    // 0x141838030: add edx, 0x14568
    rdx = t157;

    // 0x141838036: shl rdx, 0x2e
    rdx = t158;

    // 0x14183803a: or rcx, rdx
    rcx = t159;

    // 0x141838044: mov rax, qword ptr [rbp - 0x48]
    rax = v5684;

    // 0x14183804b: sub rcx, rax
    rcx = t160;

    // 0x141838058: add rdx, rcx
    rdx = t161;

    // 0x141838065: mov r15, qword ptr [rbp - 0x68]
    r15 = v5686;

    // 0x14183806f: mov r13, qword ptr [rbp - 0x18]
    r13 = v5714;

    // 0x141838077: sub rcx, rdx
    rcx = v6989;

    // 0x141838087: add rdx, rax
    rdx = v6952;

    // 0x14183809c: add rax, rsi
    rax = v7031;

    // 0x1418380b0: mov rsi, r14
    rsi = v6896;

    // 0x1418380b3: xor rsi, rax
    rsi = v7062;

    // 0x1418380ba: mov rcx, rsi
    rcx = v7073;

    // 0x1418380c1: mov r9, rsi
    r9 = v7073;

    // 0x1418380d5: mov r8, r14
    r8 = v6896;

    // 0x1418380d8: xor r8, rdi
    r8 = v7102;

    // 0x1418380df: mov rcx, r8
    rcx = v7113;

    // 0x1418380e6: mov rdx, r8
    rdx = v7113;

    // 0x141838108: mov rdi, r14
    rdi = v6896;

    // 0x14183810b: xor rdi, rsi
    rdi = v7164;

    // 0x141838112: mov rcx, rdi
    rcx = v7175;

    // 0x141838119: mov rax, rdi
    rax = v7175;

    // 0x141838137: mov rdi, r14
    rdi = v6896;

    // 0x14183813a: xor rdi, rsi
    rdi = v7222;

    // 0x141838141: mov rcx, rdi
    rcx = v7233;

    // 0x141838148: mov r8, rdi
    r8 = v7233;

    // 0x1418381a0: mov r8, r14
    r8 = v6896;

    // 0x1418381a3: xor r8, rdi
    r8 = v7342;

    // 0x1418381aa: mov rcx, r8
    rcx = v7353;

    // 0x1418381b1: mov r9, r8
    r9 = v7353;

    // 0x1418381dc: mov rbx, rcx
    rbx = v7414;

    // 0x1418381ed: mov rdx, qword ptr [rbp - 0x30]
    rdx = v6082;

    // 0x1418381f1: mov r8, rdx
    r8 = v7436;

    // 0x1418381f4: xor r8, rdi
    r8 = t162;

    // 0x1418381f7: imul r8, rdi
    r8 = t163;

    // 0x1418381fb: mov rcx, r8
    rcx = v7447;

    // 0x1418381fe: shr rcx, 0x3c
    rcx = t164;

    // 0x141838202: mov rsi, r8
    rsi = v7447;

    // 0x141838205: shr rsi, 0x20
    rsi = t165;

    // 0x141838209: shr rsi, cl
    rsi = t166;

    // 0x141838216: mov r10, rdx
    r10 = v7436;

    // 0x141838219: mov r12, rdx
    r12 = v7436;

    // 0x14183821c: xor r10, r9
    r10 = t167;

    // 0x14183821f: imul r10, r9
    r10 = t168;

    // 0x141838223: mov rcx, r10
    rcx = v7489;

    // 0x141838226: shr rcx, 0x3c
    rcx = t169;

    // 0x14183822a: mov rdx, r10
    rdx = v7489;

    // 0x14183822d: shr rdx, 0x20
    rdx = t170;

    // 0x141838231: shr rdx, cl
    rdx = t171;

    // 0x141838234: xor rsi, r8
    rsi = t172;

    // 0x141838237: imul rsi, rdi
    rsi = t173;

    // 0x14183823b: xor rdx, r10
    rdx = t174;

    // 0x14183823e: imul rdx, r9
    rdx = t175;

    // 0x141838242: xor rsi, rdx
    rsi = t176;

    // 0x14183824f: xor rdi, rsi
    rdi = t177;

    // 0x14183825c: mov r8, r12
    r8 = v7480;

    // 0x14183825f: xor r8, rsi
    r8 = t178;

    // 0x141838262: imul r8, rsi
    r8 = t179;

    // 0x141838266: mov rcx, r8
    rcx = v7567;

    // 0x141838269: shr rcx, 0x3c
    rcx = t180;

    // 0x14183826d: mov r9, r8
    r9 = v7567;

    // 0x141838270: shr r9, 0x20
    r9 = t181;

    // 0x141838274: shr r9, cl
    r9 = t182;

    // 0x141838277: xor r9, r8
    r9 = t183;

    // 0x14183827a: imul r9, rsi
    r9 = t184;

    // 0x14183827e: xor r9, rdx
    r9 = t185;

    // 0x14183828b: xor rcx, r9
    rcx = t186;

    // 0x1418382a6: sub r10, rax
    r10 = v7647;

    // 0x1418382ad: or rcx, rdi
    rcx = t187;

    // 0x1418382b0: sete bl
    rbx = t188;

    // 0x1418382bd: mov rdi, r12
    rdi = v7480;

    // 0x1418382c0: xor rdi, rsi
    rdi = t189;

    // 0x1418382c3: imul rdi, rsi
    rdi = t190;

    // 0x1418382c7: mov rcx, rdi
    rcx = v7681;

    // 0x1418382ca: shr rcx, 0x3c
    rcx = t191;

    // 0x1418382ce: mov r8, rdi
    r8 = v7681;

    // 0x1418382d1: shr r8, 0x20
    r8 = t192;

    // 0x1418382d5: shr r8, cl
    r8 = t193;

    // 0x1418382d8: xor r8, rdi
    r8 = t194;

    // 0x1418382db: imul r8, rsi
    r8 = t195;

    // 0x1418382e2: xor r8, rdx
    r8 = t196;

    // 0x1418382f7: sete sil
    rsi = t197;

    // 0x141838301: mov r9, rsi
    r9 = v7751;

    // 0x141838312: mov rdi, r12
    rdi = v7480;

    // 0x141838315: xor rdi, rsi
    rdi = t198;

    // 0x141838318: imul rdi, rsi
    rdi = t199;

    // 0x14183831c: mov rcx, rdi
    rcx = v7782;

    // 0x14183831f: shr rcx, 0x3c
    rcx = t200;

    // 0x141838323: mov r8, rdi
    r8 = v7782;

    // 0x141838326: shr r8, 0x20
    r8 = t201;

    // 0x14183832a: shr r8, cl
    r8 = t202;

    // 0x14183832d: xor r8, rdi
    r8 = t203;

    // 0x141838330: imul r8, rsi
    r8 = t204;

    // 0x141838334: xor r8, rdx
    r8 = t205;

    // 0x14183833e: add r10, rax
    r10 = v7623;

    // 0x141838341: mov rax, r8
    rax = v7822;

    // 0x141838344: sub rax, r10
    rax = v7848;

    // 0x141838351: add rdx, rax
    rdx = t206;

    // 0x14183835e: mov rdi, r12
    rdi = v7480;

    // 0x141838361: xor rdi, rax
    rdi = t207;

    // 0x141838364: imul rdi, rax
    rdi = t208;

    // 0x141838368: mov rcx, rdi
    rcx = v7879;

    // 0x14183836b: shr rcx, 0x3c
    rcx = t209;

    // 0x14183836f: mov rsi, rdi
    rsi = v7879;

    // 0x141838372: shr rsi, 0x20
    rsi = t210;

    // 0x141838376: shr rsi, cl
    rsi = t211;

    // 0x14183837d: add rdx, r10
    rdx = v7840;

    // 0x141838380: xor rsi, rdi
    rsi = t212;

    // 0x141838383: imul rsi, rax
    rsi = t213;

    // 0x141838391: mov r8, r12
    r8 = v7480;

    // 0x141838394: xor r8, rdi
    r8 = t214;

    // 0x141838397: imul r8, rdi
    r8 = t215;

    // 0x14183839b: mov rcx, r8
    rcx = v7942;

    // 0x14183839e: shr rcx, 0x3c
    rcx = t216;

    // 0x1418383a2: mov rax, r8
    rax = v7942;

    // 0x1418383a5: shr rax, 0x20
    rax = t217;

    // 0x1418383a9: shr rax, cl
    rax = t218;

    // 0x1418383ac: xor rax, r8
    rax = t219;

    // 0x1418383af: imul rax, rdi
    rax = t220;

    // 0x1418383b3: xor rax, rsi
    rax = t221;

    // 0x1418383c0: mov r8, r12
    r8 = v7480;

    // 0x1418383c3: xor r8, rdi
    r8 = t222;

    // 0x1418383c6: imul r8, rdi
    r8 = t223;

    // 0x1418383ca: mov rcx, r8
    rcx = v8000;

    // 0x1418383cd: shr rcx, 0x3c
    rcx = t224;

    // 0x1418383d1: mov r9, r8
    r9 = v8000;

    // 0x1418383d4: shr r9, 0x20
    r9 = t225;

    // 0x1418383d8: shr r9, cl
    r9 = t226;

    // 0x1418383e5: xor rcx, rax
    rcx = t227;

    // 0x1418383e8: xor r9, r8
    r9 = t228;

    // 0x1418383eb: imul r9, rdi
    r9 = t229;

    // 0x1418383ef: xor r9, rsi
    r9 = t230;

    // 0x1418383fc: xor r10, r9
    r10 = t231;

    // 0x141838402: mov r8, qword ptr [rbp - 0x10]
    r8 = v5872;

    // 0x141838413: sub rdi, rdx
    rdi = v8076;

    // 0x141838421: or r10, rcx
    r10 = t232;

    // 0x14183842b: sete al
    rax = t233;

    // 0x14183843b: mov r9, r12
    r9 = v7480;

    // 0x14183843e: xor r9, r8
    r9 = t234;

    // 0x141838441: imul r9, r8
    r9 = t235;

    // 0x141838445: mov rcx, r9
    rcx = v8141;

    // 0x141838448: shr rcx, 0x3c
    rcx = t236;

    // 0x14183844c: mov r10, r9
    r10 = v8141;

    // 0x14183844f: shr r10, 0x20
    r10 = t237;

    // 0x141838453: shr r10, cl
    r10 = t238;

    // 0x141838456: xor r10, r9
    r10 = t239;

    // 0x141838459: imul r10, r8
    r10 = t240;

    // 0x14183845d: xor r10, rsi
    r10 = t241;

    // 0x14183846a: xor rcx, r10
    rcx = t242;

    // 0x141838479: sete cl
    rcx = t243;

    // 0x141838481: mov r13, rcx
    r13 = v8214;

    // 0x141838492: mov r8, r12
    r8 = v7480;

    // 0x141838495: xor r8, rax
    r8 = t244;

    // 0x141838498: imul r8, rax
    r8 = t245;

    // 0x14183849c: mov rcx, r8
    rcx = v8245;

    // 0x14183849f: shr rcx, 0x3c
    rcx = t246;

    // 0x1418384a3: mov r9, r8
    r9 = v8245;

    // 0x1418384a6: shr r9, 0x20
    r9 = t247;

    // 0x1418384aa: shr r9, cl
    r9 = t248;

    // 0x1418384ad: xor r9, r8
    r9 = t249;

    // 0x1418384b0: imul r9, rax
    r9 = t250;

    // 0x1418384b4: xor r9, rsi
    r9 = t251;

    // 0x1418384b7: sub r9, rdx
    r9 = v8285;

    // 0x1418384ba: sub r9, rdi
    r9 = v8292;

    // 0x1418384c7: add r10, r9
    r10 = t252;

    // 0x1418384d4: mov r8, r14
    r8 = v6896;

    // 0x1418384d7: xor r8, rsi
    r8 = v8318;

    // 0x1418384de: mov rcx, r8
    rcx = v8329;

    // 0x1418384e5: mov rax, r8
    rax = v8329;

    // 0x1418384fc: mov r9, r14
    r9 = v6896;

    // 0x1418384ff: xor r9, r8
    r9 = v8365;

    // 0x141838506: mov rcx, r9
    rcx = v8376;

    // 0x14183850d: mov rbx, r9
    rbx = v8376;

    // 0x14183852f: mov r8, r14
    r8 = v6896;

    // 0x141838532: mov r12, r14
    r12 = v6896;

    // 0x141838535: xor r8, rsi
    r8 = v8427;

    // 0x14183853c: mov rcx, r8
    rcx = v8440;

    // 0x141838543: mov r9, r8
    r9 = v8440;

    // 0x141838578: mov r9, qword ptr [rbp - 0x38]
    r9 = v5976;

    // 0x141838583: add r14, rdx
    r14 = v7912;

    // 0x141838590: sub rax, r14
    rax = v8530;

    // 0x1418385b3: mov r9, r12
    r9 = v8431;

    // 0x1418385b6: mov r13, r12
    r13 = v8431;

    // 0x1418385c0: xor r9, r8
    r9 = v8573;

    // 0x1418385c7: mov rcx, r9
    rcx = v8597;

    // 0x1418385ce: mov r12, r9
    r12 = v8597;

    // 0x141838600: mov r12, r8
    r12 = v8660;

    // 0x14183860d: mov r8, r13
    r8 = v8577;

    // 0x141838610: xor r8, rsi
    r8 = v8669;

    // 0x141838617: mov rcx, r8
    rcx = v8680;

    // 0x14183861e: mov r9, r8
    r9 = v8680;

    // 0x141838636: mov rcx, r9
    rcx = v8720;

    // 0x141838639: sub rcx, rdx
    rcx = v8738;

    // 0x14183863c: sub rcx, rdi
    rcx = v8740;

    // 0x14183863f: sub rcx, r10
    rcx = v8748;

    // 0x141838642: sub rcx, rax
    rcx = v8756;

    // 0x141838652: add r14, qword ptr [rbp - 0x90]
    r14 = v6432;

    // 0x141838659: add r14, rax
    r14 = v8782;

    // 0x141838666: add rax, r14
    rax = t253;

    // 0x14183866d: add rax, rdx
    rax = v8800;

    // 0x141838697: mov r8, qword ptr [rbp - 0x80]
    r8 = v6872;

    // 0x14183869b: mov rax, r8
    rax = v8867;

    // 0x1418386a1: sub r11, rax
    r11 = v6445;

    // 0x1418386a4: mov r13, qword ptr [rbp - 0x78]
    r13 = v7414;

    // 0x1418386a8: mov rdx, r13
    rdx = v8886;

    // 0x1418386af: add rax, rdx
    rax = v8890;

    // 0x1418386b2: mov rcx, qword ptr [rbp - 0x48]
    rcx = v5684;

    // 0x1418386b6: sub rcx, rax
    rcx = v8902;

    // 0x1418386bc: mov rsi, qword ptr [rbp - 0x20]
    rsi = v7629;

    // 0x1418386cd: mov rdi, r8
    rdi = v8867;

    // 0x1418386d3: add rdx, r14
    rdx = v8922;

    // 0x1418386d6: sub r11, rdx
    r11 = v8878;

    // 0x1418386d9: sub rdi, rax
    rdi = v8945;

    // 0x1418386dc: sub rdi, r14
    rdi = v8968;

    // 0x1418386df: add r14, rax
    r14 = v8894;

    // 0x1418386e2: mov rax, r11
    rax = v8960;

    // 0x1418386e5: mov r15, qword ptr [rbp - 0x70]
    r15 = v7751;

    // 0x1418386ed: sub rdi, rax
    rdi = v8976;

    // 0x1418386f0: sub r11, rax
    r11 = v8960;

    // 0x1418386f3: add r14, rax
    r14 = v8996;

    // 0x1418386f6: mov r9, qword ptr [rbp - 0x18]
    r9 = v8086;

    // 0x1418386fe: sub r11, rdi
    r11 = v9008;

    // 0x141838701: add r14, rdi
    r14 = v9026;

    // 0x14183870b: mov r8, r12
    r8 = v8667;

    // 0x14183870e: mov rcx, qword ptr [rbp - 0x60]
    rcx = v8540;

    // 0x141838712: or r8, rcx
    r8 = v9059;

    // 0x14183871c: mov rbx, qword ptr [rbp - 0x58]
    rbx = v8214;

    // 0x141838720: or r8, rbx
    r8 = v9079;

    // 0x14183872e: add r14, r11
    r14 = v9088;

    // 0x141838731: mov rdi, qword ptr [rbp - 0x50]
    rdi = v6447;

    // 0x141838735: mov rdx, qword ptr [rbp - 0x88]
    rdx = v6486;

    // 0x14183873c: sub rdi, rdx
    rdi = t254;

    // 0x14183873f: or r15, rsi
    r15 = v8920;

    // 0x141838742: mov rax, r9
    rax = v9024;

    // 0x141838745: or rax, rcx
    rax = v9059;

    // 0x141838748: or rax, r15
    rax = v9123;

    // 0x14183874b: or r15, r13
    r15 = v8886;

    // 0x14183874e: mov rcx, r15
    rcx = v9146;

    // 0x14183875f: mov rsi, rdx
    rsi = v9113;

    // 0x141838762: imul rdx, r10
    rdx = t255;

    // 0x141838766: sub rdx, rcx
    rdx = v9163;

    // 0x141838769: sub rdi, rcx
    rdi = v9115;

    // 0x14183876c: add rcx, rsi
    rcx = v9161;

    // 0x141838773: add rcx, rdx
    rcx = v9183;

    // 0x141838776: sub rdi, rdx
    rdi = v9175;

    // 0x14183877d: add rdi, rcx
    rdi = v9195;

    // 0x141838784: or rax, rbx
    rax = v9079;

    // 0x141838787: or rax, r12
    rax = v8667;

    // 0x1418387a2: add rax, rcx
    rax = v9254;

    // 0x1418387a5: imul rax, qword ptr [rbp - 0x40]
    rax = t256;

    // 0x1418387b8: imul r9, qword ptr [rbp - 0x30]
    r9 = t257;

    // 0x1418387bd: mov r10, qword ptr [rbp - 0x80]
    r10 = v6872;

    // 0x1418387c1: mov rcx, r10
    rcx = v9285;

    // 0x1418387c4: or rcx, r9
    rcx = v9281;

    // 0x1418387c7: lea rax, [r10 + r9]
    rax = v9281;

    // 0x1418387cb: mov rdx, rax
    rdx = v9296;

    // 0x1418387d1: mov rcx, r10
    rcx = v9285;

    // 0x1418387e1: and rdx, rdi
    rdx = t258;

    // 0x1418387e4: mov r11, r10
    r11 = v9285;

    // 0x1418387eb: mov r12, r9
    r12 = v9281;

    // 0x1418387ee: shr r12, 0x25
    r12 = t259;

    // 0x1418387f5: or r13d, r12d
    r13 = t260;

    // 0x1418387fb: adc r11d, r12d
    r11 = t261;

    // 0x141838804: sbb r11d, r13d
    r11 = t262;

    // 0x141838811: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v6337;

    // 0x141838818: mov rsi, qword ptr [rbp - 0xd0]
    rsi = v7043;

    // 0x141838823: shl r11, 0x25
    r11 = t263;

    // 0x141838827: or r11, rax
    r11 = v9412;

    // 0x14183882a: mov rdx, r10
    rdx = v9285;

    // 0x141838852: or r12, rax
    r12 = v9464;

    // 0x14183885c: mov rax, qword ptr [rbp - 0x28]
    rax = v6473;

    // 0x141838860: sub rax, r11
    rax = t264;

    // 0x141838867: mov r10, r15
    r10 = v9146;

    // 0x1418388c1: or rcx, rax
    rcx = v9660;

    // 0x1418388c4: sub rcx, r11
    rcx = t265;

    // 0x1418388c7: lea rax, [r10 + r11]
    rax = v9419;

    // 0x1418388cb: sub rcx, r10
    rcx = v9674;

    // 0x1418388ce: mov r13, qword ptr [rbp - 0x28]
    r13 = v9493;

    // 0x1418388d2: sub r13, r10
    r13 = v9692;

    // 0x1418388d5: mov r8, qword ptr [rbp - 0x18]
    r8 = v8086;

    // 0x1418388dd: add rax, rcx
    rax = v9682;

    // 0x1418388e0: sub r13, rcx
    r13 = v9694;

    // 0x1418388eb: add r13, rax
    r13 = v9708;

    // 0x1418388f8: mov rax, qword ptr [rbp - 0x30]
    rax = v6082;

    // 0x1418388fc: mov rdi, rax
    rdi = v9738;

    // 0x1418388ff: imul rdi, r11
    rdi = t266;

    // 0x141838906: imul r11, rax
    r11 = t267;

    // 0x14183890a: mov rax, qword ptr [rbp - 0xd8]
    rax = v6932;

    // 0x141838911: add rax, rdi
    rax = t268;

    // 0x141838919: add r9, rax
    r9 = v9281;

    // 0x14183891c: sub r11, rax
    r11 = v9753;

    // 0x14183891f: sub rdi, rax
    rdi = v9742;

    // 0x141838922: mov rax, r11
    rax = v9779;

    // 0x141838925: mov rbx, qword ptr [rbp - 0x70]
    rbx = v7751;

    // 0x141838937: mov r12, qword ptr [rbp - 0x68]
    r12 = v5686;

    // 0x14183893e: add rcx, rdi
    rcx = t269;

    // 0x141838941: sub rcx, rax
    rcx = v9814;

    // 0x14183894e: add rdx, rcx
    rdx = t270;

    // 0x141838959: add r9, rcx
    r9 = v9771;

    // 0x14183895c: sub r11, rcx
    r11 = v9779;

    // 0x14183895f: mov r8, qword ptr [rbp - 0xb0]
    r8 = v8431;

    // 0x141838966: add rdi, r8
    rdi = v9787;

    // 0x141838969: sub rdi, rax
    rdi = v9864;

    // 0x14183896c: sub rdi, rdx
    rdi = v9872;

    // 0x14183896f: mov rax, r11
    rax = v9854;

    // 0x141838972: mov r10, qword ptr [rbp - 0x58]
    r10 = v8214;

    // 0x14183897a: add r9, rax
    r9 = v9846;

    // 0x14183897d: sub rdi, rax
    rdi = v9880;

    // 0x141838980: sub r11, rax
    r11 = v9854;

    // 0x141838983: mov rsi, qword ptr [rbp - 0x60]
    rsi = v8540;

    // 0x14183898b: add r9, rdi
    r9 = v9896;

    // 0x14183898e: sub r11, rdi
    r11 = v9912;

    // 0x141838991: mov rdi, qword ptr [rbp - 0xa0]
    rdi = v8667;

    // 0x14183899c: add r11, r9
    r11 = v9926;

    // 0x14183899f: mov rax, r12
    rax = v9805;

    // 0x1418389a9: mov rcx, rax
    rcx = v9962;

    // 0x1418389ac: mov rax, qword ptr [rbp - 0xb8]
    rax = v8190;

    // 0x1418389b3: or rax, qword ptr [rbp - 0xc0]
    rax = t271;

    // 0x1418389ba: mov r12, qword ptr [rbp - 0xf0]
    r12 = v6375;

    // 0x1418389c1: mov rax, qword ptr [rbp - 0x10]
    rax = v8812;

    // 0x1418389ce: mov rax, qword ptr [rbp - 0x50]
    rax = v9215;

    // 0x1418389d7: mov rax, qword ptr [rbp - 0x40]
    rax = v9264;

    // 0x1418389f0: setne al
    rax = t272;

    // 0x1418389f3: or al, dl
    rax = t273;

    // 0x1418389fb: movzx eax, al
    rax = t274;

    // 0x1418389fe: and eax, ecx
    rax = t275;

    // 0x141838a00: or rax, qword ptr [rbp - 0xa8]
    rax = v10077;

    // 0x141838a11: imul rdx, rax
    rdx = t276;

    // 0x141838a1f: add rax, rdx
    rax = t277;

    // 0x141838a22: inc rax
    rax = t278;

    // 0x141838a25: imul rax, qword ptr [rbp - 0x88]
    rax = t279;

    // 0x141838a42: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v6499;

    // 0x141838a49: imul rax, rcx
    rax = t280;

    // 0x141838a4d: sub rcx, r8
    rcx = v10138;

    // 0x141838a53: mov r9, r10
    r9 = v9890;

    // 0x141838a5a: sub rax, r8
    rax = v10140;

    // 0x141838a61: sub rax, r15
    rax = v10165;

    // 0x141838a64: sub rcx, r15
    rcx = v10144;

    // 0x141838a6b: add rdx, rax
    rdx = v10191;

    // 0x141838a6e: sub rcx, rax
    rcx = v10183;

    // 0x141838a71: mov r11, rdi
    r11 = v9942;

    // 0x141838a78: add rcx, rdx
    rcx = v10195;

    // 0x141838a83: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v7298;

    // 0x141838a8a: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v7822;

    // 0x141838a91: sub rdx, rcx
    rdx = t281;

    // 0x141838a9e: add rax, rdx
    rax = t282;

    // 0x141838aa5: add rax, rcx
    rax = v10236;

    // 0x141838ab9: mov r10, rsi
    r10 = v9920;

    // 0x141838abc: mov rdi, qword ptr [rbp - 0x100]
    rdi = v6512;

    // 0x141838ac3: sub rdi, rax
    rdi = t283;

    // 0x141838ac6: mov rsi, qword ptr [rbp - 0x90]
    rsi = v6432;

    // 0x141838acd: sub rdi, rcx
    rdi = v10288;

    // 0x141838ad0: sub rdi, rsi
    rdi = t284;

    // 0x141838add: add rdx, rdi
    rdx = t285;

    // 0x141838ae0: add rax, rsi
    rax = t286;

    // 0x141838ae3: add rax, rcx
    rax = v10324;

    // 0x141838af0: add rcx, rax
    rcx = t287;

    // 0x141838af7: add rcx, rdx
    rcx = v10342;

    // 0x141838b0c: add rax, rsi
    rax = t288;

    // 0x141838b0f: add rax, qword ptr [rbp - 0x38]
    rax = t289;

    // 0x141838b25: mov rcx, qword ptr [rbp - 0x78]
    rcx = v7414;

    // 0x141838b45: lea rdx, [rsi + rcx]
    rdx = v10416;

    // 0x141838b4e: sub rsi, rdx
    rsi = v10412;

    // 0x141838b5b: add rdi, rsi
    rdi = v10432;

    // 0x141838b62: sub rsi, rdi
    rsi = v10424;

    // 0x141838b6f: add r8, rsi
    r8 = v10454;

    // 0x141838b77: sub rsi, r8
    rsi = v10446;

    // 0x141838b7a: add rcx, rsi
    rcx = v10416;

    // 0x141838b81: sub rsi, rcx
    rsi = v10468;

    // 0x141838b8e: add r9, rsi
    r9 = v10496;

    // 0x141838b95: sub rsi, r9
    rsi = v10488;

    // 0x141838ba2: add r10, rsi
    r10 = v10518;

    // 0x141838ba9: add rax, qword ptr [rbp - 0x48]
    rax = v5684;

    // 0x141838bad: add rax, rdx
    rax = v10532;

    // 0x141838bb0: add rax, rdi
    rax = v10540;

    // 0x141838bb3: add rax, r8
    rax = v10548;

    // 0x141838bb6: add rax, rcx
    rax = v10556;

    // 0x141838bb9: add rax, r9
    rax = v10564;

    // 0x141838bbc: add rax, r10
    rax = v10572;

    // 0x141838bcc: add rcx, qword ptr [rbp - 0x10]
    rcx = t290;

    // 0x141838bd7: pop rbp
    rbp = v5644;

    // 0x140414f89: mov rsp, r12
    rsp = v9980;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v9103;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v10006;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v10019;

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
    r9 = v9728;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v9948;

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
    rbx = v10114;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v10217;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v10638;

    // 0x14014ff7b: mov rax, rcx
    rax = v10632;

    // 0x14014ff88: mov r10, rsi
    r10 = v10766;

    // 0x14014ff8b: imul r10, r8
    r10 = t291;

    // 0x14014ff8f: mov rbx, r10
    rbx = v10774;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t292;

    // 0x14014ff96: mov rcx, r10
    rcx = v10774;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t293;

    // 0x14014ff9d: shr rbx, cl
    rbx = t294;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v10688;

    // 0x14014ffa3: xor rbx, r10
    rbx = t295;

    // 0x14014ffa6: imul rbx, r8
    rbx = t296;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t297;

    // 0x14014ffb1: or rax, r9
    rax = v10662;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t298;

    // 0x14014ffc9: neg rcx
    rcx = t299;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t300;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t301;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t302;

    // 0x14014fff8: imul rdx, rbx
    rdx = t303;

    // 0x140150003: sub r9, rdx
    r9 = t304;

    // 0x140150006: mov rdx, rax
    rdx = v10830;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t305;
    *(uint8_t*)0x7fff001fee4e = t306;
    *(uint8_t*)0x7fff001fee4d = t307;
    *(uint8_t*)0x7fff001fee4c = t308;
    *(uint8_t*)0x7fff001fee4b = t309;
    *(uint8_t*)0x7fff001fee4a = t310;
    *(uint8_t*)0x7fff001fee49 = t311;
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
    *(uint8_t*)0x7fff001fee77 = t312;
    *(uint8_t*)0x7fff001fee76 = t313;
    *(uint8_t*)0x7fff001fee75 = t314;
    *(uint8_t*)0x7fff001fee74 = t315;
    *(uint8_t*)0x7fff001fee73 = t316;
    *(uint8_t*)0x7fff001fee72 = t317;
    *(uint8_t*)0x7fff001fee71 = t318;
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
    *(uint8_t*)0x7fff001fee97 = t319;
    *(uint8_t*)0x7fff001fee96 = t320;
    *(uint8_t*)0x7fff001fee95 = t321;
    *(uint8_t*)0x7fff001fee94 = t322;
    *(uint8_t*)0x7fff001fee93 = t323;
    *(uint8_t*)0x7fff001fee92 = t324;
    *(uint8_t*)0x7fff001fee91 = t325;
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
    *(uint8_t*)0x7fff001feecf = t326;
    *(uint8_t*)0x7fff001feece = t327;
    *(uint8_t*)0x7fff001feecd = t328;
    *(uint8_t*)0x7fff001feecc = t329;
    *(uint8_t*)0x7fff001feecb = t330;
    *(uint8_t*)0x7fff001feeca = t331;
    *(uint8_t*)0x7fff001feec9 = t332;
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
    *(uint8_t*)0x7fff001fee27 = t333;
    *(uint8_t*)0x7fff001fee26 = t334;
    *(uint8_t*)0x7fff001fee25 = t335;
    *(uint8_t*)0x7fff001fee24 = t336;
    *(uint8_t*)0x7fff001fee23 = t337;
    *(uint8_t*)0x7fff001fee22 = t338;
    *(uint8_t*)0x7fff001fee21 = t339;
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
    *(uint8_t*)0x7fff001fef2f = t340;
    *(uint8_t*)0x7fff001fef2e = t341;
    *(uint8_t*)0x7fff001fef2d = t342;
    *(uint8_t*)0x7fff001fef2c = t343;
    *(uint8_t*)0x7fff001fef2b = t344;
    *(uint8_t*)0x7fff001fef2a = t345;
    *(uint8_t*)0x7fff001fef29 = t346;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t347;
    *(uint8_t*)0x7fff001fef3e = t348;
    *(uint8_t*)0x7fff001fef3d = t349;
    *(uint8_t*)0x7fff001fef3c = t350;
    *(uint8_t*)0x7fff001fef3b = t351;
    *(uint8_t*)0x7fff001fef3a = t352;
    *(uint8_t*)0x7fff001fef39 = t353;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t354;
    *(uint8_t*)0x7fff001fef46 = t355;
    *(uint8_t*)0x7fff001fef45 = t356;
    *(uint8_t*)0x7fff001fef44 = t357;
    *(uint8_t*)0x7fff001fef43 = t358;
    *(uint8_t*)0x7fff001fef42 = t359;
    *(uint8_t*)0x7fff001fef41 = t360;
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
    *(uint8_t*)0x7fff001fef67 = t361;
    *(uint8_t*)0x7fff001fef66 = t362;
    *(uint8_t*)0x7fff001fef65 = t363;
    *(uint8_t*)0x7fff001fef64 = t364;
    *(uint8_t*)0x7fff001fef63 = t365;
    *(uint8_t*)0x7fff001fef62 = t366;
    *(uint8_t*)0x7fff001fef61 = t367;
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
    *(uint8_t*)0x7fff001fef97 = t368;
    *(uint8_t*)0x7fff001fef96 = t369;
    *(uint8_t*)0x7fff001fef95 = t370;
    *(uint8_t*)0x7fff001fef94 = t371;
    *(uint8_t*)0x7fff001fef93 = t372;
    *(uint8_t*)0x7fff001fef92 = t373;
    *(uint8_t*)0x7fff001fef91 = t374;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t375;
    *(uint8_t*)0x7fff001fef9e = t376;
    *(uint8_t*)0x7fff001fef9d = t377;
    *(uint8_t*)0x7fff001fef9c = t378;
    *(uint8_t*)0x7fff001fef9b = t379;
    *(uint8_t*)0x7fff001fef9a = t380;
    *(uint8_t*)0x7fff001fef99 = t381;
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
    *(uint8_t*)0x7fff001fefb7 = t382;
    *(uint8_t*)0x7fff001fefb6 = t383;
    *(uint8_t*)0x7fff001fefb5 = t384;
    *(uint8_t*)0x7fff001fefb4 = t385;
    *(uint8_t*)0x7fff001fefb3 = t386;
    *(uint8_t*)0x7fff001fefb2 = t387;
    *(uint8_t*)0x7fff001fefb1 = t388;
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

    // 0x1403a0fed: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1401a0459: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1401a046a: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x140ffdd99: push rbp
    *(uint8_t*)0x7fff001fee37 = t361;
    *(uint8_t*)0x7fff001fee36 = t362;
    *(uint8_t*)0x7fff001fee35 = t363;
    *(uint8_t*)0x7fff001fee34 = t364;
    *(uint8_t*)0x7fff001fee33 = t365;
    *(uint8_t*)0x7fff001fee32 = t366;
    *(uint8_t*)0x7fff001fee31 = t367;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140ffddac: mov qword ptr [rbp - 0x48], rsi
    *(uint64_t*)0x7fff001fede8 = v2792;

    // 0x140ffddb8: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v2805;

    // 0x140ffddd5: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0x245fdb2273b0ec94;

    // 0x140ffdddc: mov qword ptr [rbp - 8], rdi
    *(uint64_t*)0x7fff001fee28 = v2844;

    // 0x140ffde06: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v2891;

    // 0x140ffde33: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v2857;

    // 0x140ffde75: mov qword ptr [rbp - 0x28], r12
    *(uint64_t*)0x7fff001fee08 = v2673;

    // 0x140ffde99: cmp rdx, r12
    *(bytes<0>*)<sym> = 0x0;

    // 0x140ffdece: cmp r10, r9
    *(bytes<0>*)<sym> = v2921;

    // 0x140ffdef5: cmp rcx, r9
    *(bytes<0>*)<sym> = v3005;

    // 0x140ffdf15: cmp r11, 0x49736019
    *(bytes<0>*)<sym> = 0x0;

    // 0x140ffdf5d: mov qword ptr [rbp - 0x38], rsi
    *(uint64_t*)0x7fff001fedf8 = v3366;

    // 0x140ffe021: cmp r9, rcx
    *(bytes<0>*)<sym> = t389;

    // 0x140ffe02e: and r12d, edx
    *(bytes<0>*)<sym> = t390;

    // 0x140ffe042: mov qword ptr [rbp - 0x98], rcx
    *(uint64_t*)0x7fff001fed98 = v3629;

    // 0x140ffe05d: mov qword ptr [rbp - 0x20], r8
    *(uint8_t*)0x7fff001fee17 = t391;
    *(uint8_t*)0x7fff001fee16 = t392;
    *(uint8_t*)0x7fff001fee15 = t393;
    *(uint8_t*)0x7fff001fee14 = t394;
    *(uint8_t*)0x7fff001fee13 = t395;
    *(uint8_t*)0x7fff001fee12 = t396;
    *(uint8_t*)0x7fff001fee11 = t397;
    *(uint64_t*)0x7fff001fee10 = v3659;

    // 0x140ffe068: mov qword ptr [rbp - 0xa0], rdi
    *(uint8_t*)0x7fff001fed97 = t398;
    *(uint8_t*)0x7fff001fed96 = t399;
    *(uint8_t*)0x7fff001fed95 = t400;
    *(uint8_t*)0x7fff001fed94 = t401;
    *(uint8_t*)0x7fff001fed93 = t402;
    *(uint8_t*)0x7fff001fed92 = t403;
    *(uint8_t*)0x7fff001fed91 = t404;
    *(uint64_t*)0x7fff001fed90 = v3678;

    // 0x140ffe080: mov qword ptr [rbp - 0x78], r12
    *(uint8_t*)0x7fff001fedbf = t405;
    *(uint8_t*)0x7fff001fedbe = t406;
    *(uint8_t*)0x7fff001fedbd = t407;
    *(uint8_t*)0x7fff001fedbc = t408;
    *(uint8_t*)0x7fff001fedbb = t409;
    *(uint8_t*)0x7fff001fedba = t410;
    *(uint8_t*)0x7fff001fedb9 = t411;
    *(uint64_t*)0x7fff001fedb8 = v3618;

    // 0x140ffe08b: mov qword ptr [rbp - 0xa8], rdi
    *(uint8_t*)0x7fff001fed8f = t412;
    *(uint8_t*)0x7fff001fed8e = t413;
    *(uint8_t*)0x7fff001fed8d = t414;
    *(uint8_t*)0x7fff001fed8c = t415;
    *(uint8_t*)0x7fff001fed8b = t416;
    *(uint8_t*)0x7fff001fed8a = t417;
    *(uint8_t*)0x7fff001fed89 = t418;
    *(uint64_t*)0x7fff001fed88 = v3716;

    // 0x140ffe095: mov qword ptr [rbp - 0x40], rdi
    *(uint64_t*)0x7fff001fedf0 = v3735;

    // 0x140ffe09d: mov qword ptr [rbp - 0x90], rdi
    *(uint8_t*)0x7fff001feda7 = t419;
    *(uint8_t*)0x7fff001feda6 = t420;
    *(uint8_t*)0x7fff001feda5 = t421;
    *(uint8_t*)0x7fff001feda4 = t422;
    *(uint8_t*)0x7fff001feda3 = t423;
    *(uint8_t*)0x7fff001feda2 = t424;
    *(uint8_t*)0x7fff001feda1 = t425;
    *(uint64_t*)0x7fff001feda0 = v3748;

    // 0x140ffe0a8: mov qword ptr [rbp - 0x88], rdi
    *(uint8_t*)0x7fff001fedaf = t426;
    *(uint8_t*)0x7fff001fedae = t427;
    *(uint8_t*)0x7fff001fedad = t428;
    *(uint8_t*)0x7fff001fedac = t429;
    *(uint8_t*)0x7fff001fedab = t430;
    *(uint8_t*)0x7fff001fedaa = t431;
    *(uint8_t*)0x7fff001feda9 = t432;
    *(uint64_t*)0x7fff001feda8 = v3761;

    // 0x140ffe0bd: mov qword ptr [rcx + rdi], rsi
    *(uint64_t*)0x7fff001fede0 = v3366;

    // 0x140ffe0ce: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xc5e0123a8ec68f68;

    // 0x140ffe12c: mov qword ptr [rbp - 0x18], r8
    *(uint8_t*)0x7fff001fee1f = t433;
    *(uint8_t*)0x7fff001fee1e = t434;
    *(uint8_t*)0x7fff001fee1d = t435;
    *(uint8_t*)0x7fff001fee1c = t436;
    *(uint8_t*)0x7fff001fee1b = t437;
    *(uint8_t*)0x7fff001fee1a = t438;
    *(uint8_t*)0x7fff001fee19 = t439;
    *(uint64_t*)0x7fff001fee18 = v3896;

    // 0x140ffe200: mov qword ptr [rbp - 0x80], r8
    *(uint64_t*)0x7fff001fedb0 = v4131;

    // 0x140ffe25f: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x9d64151ec3716162;

    // 0x140ffe381: mov qword ptr [rbp - 8], r9
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v4579;

    // 0x140ffe3a0: mov qword ptr [rbp - 0x70], r13
    *(uint64_t*)0x7fff001fedc0 = v4505;

    // 0x140ffe3d3: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x525359c493a747bd;

    // 0x140ffe447: mov qword ptr [rbp - 0x60], r14
    *(uint64_t*)0x7fff001fedd0 = v4744;

    // 0x140ffe44e: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = t440;
    *(uint8_t*)0x7fff001fedce = t441;
    *(uint8_t*)0x7fff001fedcd = t442;
    *(uint8_t*)0x7fff001fedcc = t443;
    *(uint8_t*)0x7fff001fedcb = t444;
    *(uint8_t*)0x7fff001fedca = t445;
    *(uint8_t*)0x7fff001fedc9 = t446;
    *(uint64_t*)0x7fff001fedc8 = v4854;

    // 0x140ffe456: mov qword ptr [rsi], rcx
    *(uint8_t*)0x7fff001fee47 = t440;
    *(uint8_t*)0x7fff001fee46 = t441;
    *(uint8_t*)0x7fff001fee45 = t442;
    *(uint8_t*)0x7fff001fee44 = t443;
    *(uint8_t*)0x7fff001fee43 = t444;
    *(uint8_t*)0x7fff001fee42 = t445;
    *(uint8_t*)0x7fff001fee41 = t446;
    *(uint64_t*)0x7fff001fee40 = v4854;

    // 0x140ffe469: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t447;
    *(uint8_t*)0x7fff001fee26 = t448;
    *(uint8_t*)0x7fff001fee25 = t449;
    *(uint8_t*)0x7fff001fee24 = t450;
    *(uint8_t*)0x7fff001fee23 = t451;
    *(uint8_t*)0x7fff001fee22 = t452;
    *(uint8_t*)0x7fff001fee21 = t453;
    *(uint64_t*)0x7fff001fee20 = v4898;

    // 0x140ffe4ae: mov qword ptr [rbp - 0x20], r8
    *(uint64_t*)0x7fff001fee10 = v4963;

    // 0x140ffe4b5: mov qword ptr [rsi + 8], rdx
    *(uint8_t*)0x7fff001fee4f = t454;
    *(uint8_t*)0x7fff001fee4e = t455;
    *(uint8_t*)0x7fff001fee4d = t456;
    *(uint8_t*)0x7fff001fee4c = t457;
    *(uint8_t*)0x7fff001fee4b = t458;
    *(uint8_t*)0x7fff001fee4a = t459;
    *(uint8_t*)0x7fff001fee49 = t460;
    *(uint64_t*)0x7fff001fee48 = v4982;

    // 0x140ffe4d1: mov qword ptr [rsi + 0x30], rdx
    *(uint8_t*)0x7fff001fee77 = t461;
    *(uint8_t*)0x7fff001fee76 = t462;
    *(uint8_t*)0x7fff001fee75 = t463;
    *(uint8_t*)0x7fff001fee74 = t464;
    *(uint8_t*)0x7fff001fee73 = t465;
    *(uint8_t*)0x7fff001fee72 = t466;
    *(uint8_t*)0x7fff001fee71 = t467;
    *(uint64_t*)0x7fff001fee70 = v5017;

    // 0x140ffe531: mov qword ptr [rbp - 0x58], rbx
    *(uint64_t*)0x7fff001fedd8 = v4313;

    // 0x140ffe5da: mov qword ptr [r12 + 0x50], rax
    *(uint8_t*)0x7fff001fee97 = t468;
    *(uint8_t*)0x7fff001fee96 = t469;
    *(uint8_t*)0x7fff001fee95 = t470;
    *(uint8_t*)0x7fff001fee94 = t471;
    *(uint8_t*)0x7fff001fee93 = t472;
    *(uint8_t*)0x7fff001fee92 = t473;
    *(uint8_t*)0x7fff001fee91 = t474;
    *(uint64_t*)0x7fff001fee90 = v5315;

    // 0x140ffe621: mov qword ptr [r12 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = t475;
    *(uint8_t*)0x7fff001fef36 = t476;
    *(uint8_t*)0x7fff001fef35 = t477;
    *(uint8_t*)0x7fff001fef34 = t478;
    *(uint8_t*)0x7fff001fef33 = t479;
    *(uint8_t*)0x7fff001fef32 = t480;
    *(uint8_t*)0x7fff001fef31 = t481;
    *(uint64_t*)0x7fff001fef30 = v5430;

    // 0x140ffe633: mov qword ptr [r12 + 0x170], r10
    *(uint8_t*)0x7fff001fefb7 = t482;
    *(uint8_t*)0x7fff001fefb6 = t483;
    *(uint8_t*)0x7fff001fefb5 = t484;
    *(uint8_t*)0x7fff001fefb4 = t485;
    *(uint8_t*)0x7fff001fefb3 = t486;
    *(uint8_t*)0x7fff001fefb2 = t487;
    *(uint8_t*)0x7fff001fefb1 = t488;
    *(uint64_t*)0x7fff001fefb0 = v5465;

    // 0x140ffe683: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t489;
    *(uint8_t*)0x7fff001fefde = t490;
    *(uint8_t*)0x7fff001fefdd = t491;
    *(uint8_t*)0x7fff001fefdc = t492;
    *(uint8_t*)0x7fff001fefdb = t493;
    *(uint8_t*)0x7fff001fefda = t494;
    *(uint8_t*)0x7fff001fefd9 = t495;
    *(uint64_t*)0x7fff001fefd8 = v5546;

    // 0x140ffe698: mov qword ptr [r12 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v5567;

    // 0x141837c5a: push rbp
    *(uint8_t*)0x7fff001fee37 = t496;
    *(uint8_t*)0x7fff001fee36 = t497;
    *(uint8_t*)0x7fff001fee35 = t498;
    *(uint8_t*)0x7fff001fee34 = t499;
    *(uint8_t*)0x7fff001fee33 = t500;
    *(uint8_t*)0x7fff001fee32 = t501;
    *(uint8_t*)0x7fff001fee31 = t502;
    *(uint64_t*)0x7fff001fee30 = v5644;

    // 0x141837c6d: mov qword ptr [rbp - 0x28], r8
    *(uint64_t*)0x7fff001fee08 = v5671;

    // 0x141837c9b: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xed3e47ab9f29365a;

    // 0x141837ce6: mov qword ptr [rbp - 0x20], rdi
    *(uint64_t*)0x7fff001fee10 = v5779;

    // 0x141837d1e: cmp r13, r8
    *(bytes<0>*)<sym> = 0xc4c509b4b076d1af;

    // 0x141837d21: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x141837d31: cmp r13, r8
    *(bytes<0>*)<sym> = 0xc4c509b4b076d1b0;

    // 0x141837d68: cmp r13, r8
    *(bytes<0>*)<sym> = 0xa7a0fb81ea0f5426;

    // 0x141837da5: mov qword ptr [rbp - 0x18], r10
    *(uint64_t*)0x7fff001fee18 = v5714;

    // 0x141837dcd: mov qword ptr [rbp - 0x48], r11
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x1;
    *(uint8_t*)0x7fff001fedeb = 0x40;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x3d;
    *(uint64_t*)0x7fff001fede8 = v5684;

    // 0x141837ddc: mov qword ptr [rbp - 0x30], rdi
    *(uint8_t*)0x7fff001fee07 = t503;
    *(uint8_t*)0x7fff001fee06 = t504;
    *(uint8_t*)0x7fff001fee05 = t505;
    *(uint8_t*)0x7fff001fee04 = t506;
    *(uint8_t*)0x7fff001fee03 = t507;
    *(uint8_t*)0x7fff001fee02 = t508;
    *(uint8_t*)0x7fff001fee01 = t509;
    *(uint64_t*)0x7fff001fee00 = v6082;

    // 0x141837de6: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v5872;

    // 0x141837dfa: mov qword ptr [rbp - 0x38], r9
    *(uint64_t*)0x7fff001fedf8 = v5976;

    // 0x141837e43: mov qword ptr [rbp - 0x68], r13
    *(uint8_t*)0x7fff001fedcf = 0x45;
    *(uint8_t*)0x7fff001fedce = 0xdf;
    *(uint8_t*)0x7fff001fedcd = 0xf2;
    *(uint8_t*)0x7fff001fedcc = 0x1f;
    *(uint8_t*)0x7fff001fedcb = 0xbe;
    *(uint8_t*)0x7fff001fedca = 0xfe;
    *(uint8_t*)0x7fff001fedc9 = 0x1a;
    *(uint64_t*)0x7fff001fedc8 = v5686;

    // 0x141837ea0: mov qword ptr [rbp - 0xe8], r9
    *(uint8_t*)0x7fff001fed4f = 0x34;
    *(uint8_t*)0x7fff001fed4e = 0xa4;
    *(uint8_t*)0x7fff001fed4d = 0x28;
    *(uint8_t*)0x7fff001fed4c = 0xad;
    *(uint8_t*)0x7fff001fed4b = 0x2a;
    *(uint8_t*)0x7fff001fed4a = 0x60;
    *(uint8_t*)0x7fff001fed49 = 0x72;
    *(uint64_t*)0x7fff001fed48 = v6337;

    // 0x141837ea7: shl edi, 2
    *(bytes<0>*)<sym> = t510;

    // 0x141837eae: sub r11d, eax
    *(bytes<0>*)<sym> = t511;

    // 0x141837ee1: adc edx, r11d
    *(bytes<0>*)<sym> = t512;

    // 0x141837ee4: mov qword ptr [rbp - 0xf0], r8
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x7f;
    *(uint8_t*)0x7fff001fed44 = 0xff;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x1f;
    *(uint8_t*)0x7fff001fed41 = 0xee;
    *(uint64_t*)0x7fff001fed40 = v6375;

    // 0x141837eee: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t513;
    *(uint8_t*)0x7fff001feda6 = t514;
    *(uint8_t*)0x7fff001feda5 = t515;
    *(uint8_t*)0x7fff001feda4 = t516;
    *(uint8_t*)0x7fff001feda3 = t517;
    *(uint8_t*)0x7fff001feda2 = t518;
    *(uint8_t*)0x7fff001feda1 = t519;
    *(uint64_t*)0x7fff001feda0 = v6432;

    // 0x141837efd: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t520;
    *(uint8_t*)0x7fff001fede6 = t521;
    *(uint8_t*)0x7fff001fede5 = t522;
    *(uint8_t*)0x7fff001fede4 = t523;
    *(uint8_t*)0x7fff001fede3 = t524;
    *(uint8_t*)0x7fff001fede2 = t525;
    *(uint8_t*)0x7fff001fede1 = t526;
    *(uint64_t*)0x7fff001fede0 = v6447;

    // 0x141837f05: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t527;
    *(uint8_t*)0x7fff001fedf6 = t528;
    *(uint8_t*)0x7fff001fedf5 = t529;
    *(uint8_t*)0x7fff001fedf4 = t530;
    *(uint8_t*)0x7fff001fedf3 = t531;
    *(uint8_t*)0x7fff001fedf2 = t532;
    *(uint8_t*)0x7fff001fedf1 = t533;
    *(uint64_t*)0x7fff001fedf0 = v6460;

    // 0x141837f10: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t534;
    *(uint8_t*)0x7fff001fee0e = t535;
    *(uint8_t*)0x7fff001fee0d = t536;
    *(uint8_t*)0x7fff001fee0c = t537;
    *(uint8_t*)0x7fff001fee0b = t538;
    *(uint8_t*)0x7fff001fee0a = t539;
    *(uint8_t*)0x7fff001fee09 = t540;
    *(uint64_t*)0x7fff001fee08 = v6473;

    // 0x141837f1b: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = t541;
    *(uint8_t*)0x7fff001fedae = t542;
    *(uint8_t*)0x7fff001fedad = t543;
    *(uint8_t*)0x7fff001fedac = t544;
    *(uint8_t*)0x7fff001fedab = t545;
    *(uint8_t*)0x7fff001fedaa = t546;
    *(uint8_t*)0x7fff001feda9 = t547;
    *(uint64_t*)0x7fff001feda8 = v6486;

    // 0x141837f29: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = t548;
    *(uint8_t*)0x7fff001fed3e = t549;
    *(uint8_t*)0x7fff001fed3d = t550;
    *(uint8_t*)0x7fff001fed3c = t551;
    *(uint8_t*)0x7fff001fed3b = t552;
    *(uint8_t*)0x7fff001fed3a = t553;
    *(uint8_t*)0x7fff001fed39 = t554;
    *(uint64_t*)0x7fff001fed38 = v6499;

    // 0x141837f37: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = t555;
    *(uint8_t*)0x7fff001fed36 = t556;
    *(uint8_t*)0x7fff001fed35 = t557;
    *(uint8_t*)0x7fff001fed34 = t558;
    *(uint8_t*)0x7fff001fed33 = t559;
    *(uint8_t*)0x7fff001fed32 = t560;
    *(uint8_t*)0x7fff001fed31 = t561;
    *(uint64_t*)0x7fff001fed30 = v6512;

    // 0x141837f4c: mov qword ptr [rax + rbx], rcx
    *(uint8_t*)0x7fff001ff0c7 = 0xff;
    *(uint8_t*)0x7fff001ff0c6 = 0xff;
    *(uint8_t*)0x7fff001ff0c5 = 0xff;
    *(uint8_t*)0x7fff001ff0c4 = 0xff;
    *(uint8_t*)0x7fff001ff0c3 = 0xff;
    *(uint8_t*)0x7fff001ff0c2 = 0xf0;
    *(uint8_t*)0x7fff001ff0c1 = 0xbd;
    *(uint64_t*)0x7fff001ff0c0 = v6527;

    // 0x141837f56: mov r9d, edi
    *(bytes<0>*)<sym> = t562;

    // 0x141837f59: and r9d, r10d
    *(bytes<0>*)<sym> = t563;

    // 0x141837f61: mov ecx, edi
    *(bytes<0>*)<sym> = t562;

    // 0x141837f63: and ecx, eax
    *(bytes<0>*)<sym> = t564;

    // 0x141837f65: add ecx, ecx
    *(bytes<0>*)<sym> = t565;

    // 0x141837f67: add eax, edi
    *(bytes<0>*)<sym> = t566;

    // 0x141837f69: and eax, r10d
    *(bytes<0>*)<sym> = t567;

    // 0x141837f6c: neg ecx
    *(bytes<0>*)<sym> = t568;

    // 0x141837f6e: lea r8d, [rdi + rcx]
    *(bytes<0>*)<sym> = t569;

    // 0x141837f72: add r8d, 0x27a36c
    *(bytes<0>*)<sym> = t570;

    // 0x141837f79: and r8d, r10d
    *(bytes<0>*)<sym> = t571;

    // 0x141837f83: mov ebx, esi
    *(bytes<0>*)<sym> = t572;

    // 0x141837f85: and ebx, r10d
    *(bytes<0>*)<sym> = t573;

    // 0x141837f8f: and ecx, 0x234258
    *(bytes<0>*)<sym> = t574;

    // 0x141837f98: cmp r8d, eax
    *(bytes<0>*)<sym> = t575;

    // 0x141837f9f: cmp eax, r9d
    *(bytes<0>*)<sym> = t576;

    // 0x141837fa2: adc esi, 0x11a12c
    *(bytes<0>*)<sym> = t577;

    // 0x141837faa: sub eax, ecx
    *(bytes<0>*)<sym> = t578;

    // 0x141837fac: sub eax, r13d
    *(bytes<0>*)<sym> = t579;

    // 0x141837fb9: movzx edx, dl
    *(bytes<0>*)<sym> = t580;
    *(bytes<0>*)<sym> = t581;

    // 0x141837fc3: shl edx, 0x12
    *(bytes<0>*)<sym> = t582;

    // 0x141837fc6: or edx, eax
    *(bytes<0>*)<sym> = t583;

    // 0x141837fc8: and r9d, r10d
    *(bytes<0>*)<sym> = t584;

    // 0x141837fcb: and esi, r10d
    *(bytes<0>*)<sym> = t585;

    // 0x141837fd2: and edi, 0x28ad0
    *(bytes<0>*)<sym> = t586;

    // 0x141837fda: cmp r9d, esi
    *(bytes<0>*)<sym> = t587;

    // 0x141837fe0: or ecx, r13d
    *(bytes<0>*)<sym> = t588;

    // 0x141837fe3: neg ecx
    *(bytes<0>*)<sym> = t589;

    // 0x141837fe8: test ecx, 0x7fffff
    *(bytes<0>*)<sym> = t590;

    // 0x141837ff2: and r9d, r13d
    *(bytes<0>*)<sym> = t591;

    // 0x141837ff5: or r9d, eax
    *(bytes<0>*)<sym> = t592;

    // 0x141837ff8: or r9d, edi
    *(bytes<0>*)<sym> = t593;

    // 0x141837ffb: cmp esi, ebx
    *(bytes<0>*)<sym> = t594;

    // 0x14183800b: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v6872;

    // 0x14183800f: adc edx, 0
    *(bytes<0>*)<sym> = t595;

    // 0x141838020: sub edx, r9d
    *(bytes<0>*)<sym> = t596;

    // 0x141838030: add edx, 0x14568
    *(bytes<0>*)<sym> = t597;

    // 0x14183803d: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = t598;
    *(uint8_t*)0x7fff001fed5e = t599;
    *(uint8_t*)0x7fff001fed5d = t600;
    *(uint8_t*)0x7fff001fed5c = t601;
    *(uint8_t*)0x7fff001fed5b = t602;
    *(uint8_t*)0x7fff001fed5a = t603;
    *(uint8_t*)0x7fff001fed59 = t604;
    *(uint64_t*)0x7fff001fed58 = v6932;

    // 0x14183809f: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x1;
    *(uint8_t*)0x7fff001fed63 = 0x40;
    *(uint8_t*)0x7fff001fed62 = 0x14;
    *(uint8_t*)0x7fff001fed61 = 0xff;
    *(uint64_t*)0x7fff001fed60 = v7043;

    // 0x141838179: mov qword ptr [rbp - 0xe0], r9
    *(uint8_t*)0x7fff001fed57 = 0xb2;
    *(uint8_t*)0x7fff001fed56 = 0xef;
    *(uint8_t*)0x7fff001fed55 = 0x8e;
    *(uint8_t*)0x7fff001fed54 = 0x6e;
    *(uint8_t*)0x7fff001fed53 = 0xf1;
    *(uint8_t*)0x7fff001fed52 = 0x8;
    *(uint8_t*)0x7fff001fed51 = 0x6e;
    *(uint64_t*)0x7fff001fed50 = v7298;

    // 0x1418381cf: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xd7ea7231dcb0c14c;

    // 0x1418381df: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v7414;

    // 0x141838298: mov qword ptr [rbp - 0x20], rsi
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v7629;

    // 0x1418382ef: cmp r8, rcx
    *(bytes<0>*)<sym> = t605;

    // 0x141838304: mov qword ptr [rbp - 0x70], rsi
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v7751;

    // 0x141838337: mov qword ptr [rbp - 0xc8], r8
    *(uint8_t*)0x7fff001fed6f = t606;
    *(uint8_t*)0x7fff001fed6e = t607;
    *(uint8_t*)0x7fff001fed6d = t608;
    *(uint8_t*)0x7fff001fed6c = t609;
    *(uint8_t*)0x7fff001fed6b = t610;
    *(uint8_t*)0x7fff001fed6a = t611;
    *(uint8_t*)0x7fff001fed69 = t612;
    *(uint64_t*)0x7fff001fed68 = v7822;

    // 0x141838419: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v8086;

    // 0x141838424: mov qword ptr [rbp - 0xc0], r10
    *(uint8_t*)0x7fff001fed77 = t613;
    *(uint8_t*)0x7fff001fed76 = t614;
    *(uint8_t*)0x7fff001fed75 = t615;
    *(uint8_t*)0x7fff001fed74 = t616;
    *(uint8_t*)0x7fff001fed73 = t617;
    *(uint8_t*)0x7fff001fed72 = t618;
    *(uint8_t*)0x7fff001fed71 = t619;
    *(uint64_t*)0x7fff001fed70 = v8103;

    // 0x14183846d: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = t620;
    *(uint8_t*)0x7fff001fed7e = t621;
    *(uint8_t*)0x7fff001fed7d = t622;
    *(uint8_t*)0x7fff001fed7c = t623;
    *(uint8_t*)0x7fff001fed7b = t624;
    *(uint8_t*)0x7fff001fed7a = t625;
    *(uint8_t*)0x7fff001fed79 = t626;
    *(uint64_t*)0x7fff001fed78 = v8190;

    // 0x141838484: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v8214;

    // 0x141838597: mov qword ptr [rbp - 0x60], r8
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v8540;

    // 0x1418385b9: mov qword ptr [rbp - 0xb0], r12
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v8431;

    // 0x1418385ec: cmp r12, rcx
    *(bytes<0>*)<sym> = 0xe51ab373af567f13;

    // 0x141838632: mov qword ptr [rbp - 0x38], r9
    *(uint8_t*)0x7fff001fedff = 0x8f;
    *(uint8_t*)0x7fff001fedfe = 0xa8;
    *(uint8_t*)0x7fff001fedfd = 0xbd;
    *(uint8_t*)0x7fff001fedfc = 0x2f;
    *(uint8_t*)0x7fff001fedfb = 0x80;
    *(uint8_t*)0x7fff001fedfa = 0x3a;
    *(uint8_t*)0x7fff001fedf9 = 0xf7;
    *(uint64_t*)0x7fff001fedf8 = v8720;

    // 0x141838670: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t627;
    *(uint8_t*)0x7fff001fee26 = t628;
    *(uint8_t*)0x7fff001fee25 = t629;
    *(uint8_t*)0x7fff001fee24 = t630;
    *(uint8_t*)0x7fff001fee23 = t631;
    *(uint8_t*)0x7fff001fee22 = t632;
    *(uint8_t*)0x7fff001fee21 = t633;
    *(uint64_t*)0x7fff001fee20 = v8812;

    // 0x141838704: mov qword ptr [rbp - 0xa0], r12
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v8667;

    // 0x141838715: mov qword ptr [rbp - 0xa8], r8
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v9061;

    // 0x141838727: mov qword ptr [rbp - 0x98], r8
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v9081;

    // 0x141838780: mov qword ptr [rbp - 0x50], rdi
    *(uint8_t*)0x7fff001fede7 = t634;
    *(uint8_t*)0x7fff001fede6 = t635;
    *(uint8_t*)0x7fff001fede5 = t636;
    *(uint8_t*)0x7fff001fede4 = t637;
    *(uint8_t*)0x7fff001fede3 = t638;
    *(uint8_t*)0x7fff001fede2 = t639;
    *(uint8_t*)0x7fff001fede1 = t640;
    *(uint64_t*)0x7fff001fede0 = v9215;

    // 0x1418387aa: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t641;
    *(uint8_t*)0x7fff001fedf6 = t642;
    *(uint8_t*)0x7fff001fedf5 = t643;
    *(uint8_t*)0x7fff001fedf4 = t644;
    *(uint8_t*)0x7fff001fedf3 = t645;
    *(uint8_t*)0x7fff001fedf2 = t646;
    *(uint8_t*)0x7fff001fedf1 = t647;
    *(uint64_t*)0x7fff001fedf0 = v9264;

    // 0x1418387f5: or r13d, r12d
    *(bytes<0>*)<sym> = t648;

    // 0x1418387f8: cmp rdx, rcx
    *(bytes<0>*)<sym> = v9319;

    // 0x1418387fb: adc r11d, r12d
    *(bytes<0>*)<sym> = t649;

    // 0x141838801: cmp rdx, rax
    *(bytes<0>*)<sym> = v9319;

    // 0x141838804: sbb r11d, r13d
    *(bytes<0>*)<sym> = t650;

    // 0x14183881f: mov qword ptr [rcx + rdx], rsi
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v9399;

    // 0x141838863: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t651;
    *(uint8_t*)0x7fff001fee0e = t652;
    *(uint8_t*)0x7fff001fee0d = t653;
    *(uint8_t*)0x7fff001fee0c = t654;
    *(uint8_t*)0x7fff001fee0b = t655;
    *(uint8_t*)0x7fff001fee0a = t656;
    *(uint8_t*)0x7fff001fee09 = t657;
    *(uint64_t*)0x7fff001fee08 = v9493;

    // 0x141838880: cmp esi, ecx
    *(bytes<0>*)<sym> = 0xc0000001;

    // 0x141838890: cmp r8d, ecx
    *(bytes<0>*)<sym> = 0xfffc0001;

    // 0x141838899: test r13d, 0x3fffffff
    *(bytes<0>*)<sym> = 0x3ffff;

    // 0x1418388a7: cmp ecx, edi
    *(bytes<0>*)<sym> = 0x3ffff;

    // 0x1418389c5: mov qword ptr [r12], rax
    *(uint8_t*)0x7fff001fee47 = t658;
    *(uint8_t*)0x7fff001fee46 = t659;
    *(uint8_t*)0x7fff001fee45 = t660;
    *(uint8_t*)0x7fff001fee44 = t661;
    *(uint8_t*)0x7fff001fee43 = t662;
    *(uint8_t*)0x7fff001fee42 = t663;
    *(uint8_t*)0x7fff001fee41 = t664;
    *(uint64_t*)0x7fff001fee40 = v9982;

    // 0x1418389c9: mov qword ptr [r12 + 8], r14
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint64_t*)0x7fff001fee48 = v9103;

    // 0x1418389d2: mov qword ptr [r12 + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t665;
    *(uint8_t*)0x7fff001fee76 = t666;
    *(uint8_t*)0x7fff001fee75 = t667;
    *(uint8_t*)0x7fff001fee74 = t668;
    *(uint8_t*)0x7fff001fee73 = t669;
    *(uint8_t*)0x7fff001fee72 = t670;
    *(uint8_t*)0x7fff001fee71 = t671;
    *(uint64_t*)0x7fff001fee70 = v10006;

    // 0x1418389db: mov qword ptr [r12 + 0x50], rax
    *(uint8_t*)0x7fff001fee97 = t672;
    *(uint8_t*)0x7fff001fee96 = t673;
    *(uint8_t*)0x7fff001fee95 = t674;
    *(uint8_t*)0x7fff001fee94 = t675;
    *(uint8_t*)0x7fff001fee93 = t676;
    *(uint8_t*)0x7fff001fee92 = t677;
    *(uint8_t*)0x7fff001fee91 = t678;
    *(uint64_t*)0x7fff001fee90 = v10019;

    // 0x1418389e0: mov qword ptr [r12 + 0xe8], r13
    *(uint8_t*)0x7fff001fef2f = t679;
    *(uint8_t*)0x7fff001fef2e = t680;
    *(uint8_t*)0x7fff001fef2d = t681;
    *(uint8_t*)0x7fff001fef2c = t682;
    *(uint8_t*)0x7fff001fef2b = t683;
    *(uint8_t*)0x7fff001fef2a = t684;
    *(uint8_t*)0x7fff001fef29 = t685;
    *(uint64_t*)0x7fff001fef28 = v9728;

    // 0x1418389e8: mov qword ptr [r12 + 0xf0], r11
    *(uint8_t*)0x7fff001fef37 = t686;
    *(uint8_t*)0x7fff001fef36 = t687;
    *(uint8_t*)0x7fff001fef35 = t688;
    *(uint8_t*)0x7fff001fef34 = t689;
    *(uint8_t*)0x7fff001fef33 = t690;
    *(uint8_t*)0x7fff001fef32 = t691;
    *(uint8_t*)0x7fff001fef31 = t692;
    *(uint64_t*)0x7fff001fef30 = v9948;

    // 0x1418389fb: movzx eax, al
    *(bytes<0>*)<sym> = t693;
    *(bytes<0>*)<sym> = t694;

    // 0x1418389fe: and eax, ecx
    *(bytes<0>*)<sym> = t695;

    // 0x141838a2d: mov qword ptr [r12 + 0x150], rax
    *(uint8_t*)0x7fff001fef97 = t696;
    *(uint8_t*)0x7fff001fef96 = t697;
    *(uint8_t*)0x7fff001fef95 = t698;
    *(uint8_t*)0x7fff001fef94 = t699;
    *(uint8_t*)0x7fff001fef93 = t700;
    *(uint8_t*)0x7fff001fef92 = t701;
    *(uint8_t*)0x7fff001fef91 = t702;
    *(uint64_t*)0x7fff001fef90 = v10114;

    // 0x141838a7b: mov qword ptr [r12 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v10217;

    // 0x141838afa: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t703;
    *(uint8_t*)0x7fff001fefde = t704;
    *(uint8_t*)0x7fff001fefdd = t705;
    *(uint8_t*)0x7fff001fefdc = t706;
    *(uint8_t*)0x7fff001fefdb = t707;
    *(uint8_t*)0x7fff001fefda = t708;
    *(uint8_t*)0x7fff001fefd9 = t709;
    *(uint64_t*)0x7fff001fefd8 = v10354;

    // 0x141838b13: mov qword ptr [r12 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = t710;
    *(uint8_t*)0x7fff001fefe6 = t711;
    *(uint8_t*)0x7fff001fefe5 = t712;
    *(uint8_t*)0x7fff001fefe4 = t713;
    *(uint8_t*)0x7fff001fefe3 = t714;
    *(uint8_t*)0x7fff001fefe2 = t715;
    *(uint8_t*)0x7fff001fefe1 = t716;
    *(uint64_t*)0x7fff001fefe0 = v10383;

    // 0x140414f8c: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x41;
    *(uint8_t*)0x7fff001fee39 = 0x4f;
    *(uint64_t*)0x7fff001fee38 = 0x140414f91;

    // 0x140414f99: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x41;
    *(uint8_t*)0x7fff001feff9 = 0x4f;
    *(uint64_t*)0x7fff001feff8 = 0x140414f9d;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t717;
    *(uint8_t*)0x7fff001feff6 = t718;
    *(uint8_t*)0x7fff001feff5 = t719;
    *(uint8_t*)0x7fff001feff4 = t720;
    *(uint8_t*)0x7fff001feff3 = t721;
    *(uint8_t*)0x7fff001feff2 = t722;
    *(uint8_t*)0x7fff001feff1 = t723;
    *(uint64_t*)0x7fff001feff0 = v10644;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t724;
    *(uint8_t*)0x7fff001fefee = t725;
    *(uint8_t*)0x7fff001fefed = t726;
    *(uint8_t*)0x7fff001fefec = t727;
    *(uint8_t*)0x7fff001fefeb = t728;
    *(uint8_t*)0x7fff001fefea = t729;
    *(uint8_t*)0x7fff001fefe9 = t730;
    *(uint64_t*)0x7fff001fefe8 = v10652;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t731;
    *(uint8_t*)0x7fff001fefe6 = t732;
    *(uint8_t*)0x7fff001fefe5 = t733;
    *(uint8_t*)0x7fff001fefe4 = t734;
    *(uint8_t*)0x7fff001fefe3 = t735;
    *(uint8_t*)0x7fff001fefe2 = t736;
    *(uint8_t*)0x7fff001fefe1 = t737;
    *(uint64_t*)0x7fff001fefe0 = v10684;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t738;
    *(uint8_t*)0x7fff001fefde = t739;
    *(uint8_t*)0x7fff001fefdd = t740;
    *(uint8_t*)0x7fff001fefdc = t741;
    *(uint8_t*)0x7fff001fefdb = t742;
    *(uint8_t*)0x7fff001fefda = t743;
    *(uint8_t*)0x7fff001fefd9 = t744;
    *(uint64_t*)0x7fff001fefd8 = v10682;

    // 0x140150009: call r9
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x15;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = 0x14015000c;

    // 0x17d7a31d5cd24612: add byte ptr [rax], al
    *(uint8_t*)0x0 = t745;
    *(uint8_t*)0x0 = t745;

    // 0x17d7a31d5cd24614: add byte ptr [rax], al
    *(uint8_t*)0x0 = t746;
    *(uint8_t*)0x0 = t746;

    // 0x17d7a31d5cd24616: add byte ptr [rax], al
    *(uint8_t*)0x0 = t747;
    *(uint8_t*)0x0 = t747;

    // 0x17d7a31d5cd24618: add byte ptr [rax], al
    *(uint8_t*)0x0 = t748;
    *(uint8_t*)0x0 = t748;

    // 0x17d7a31d5cd2461a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t749;
    *(uint8_t*)0x0 = t749;

    // 0x17d7a31d5cd2461c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t750;
    *(uint8_t*)0x0 = t750;

    // 0x17d7a31d5cd2461e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t751;
    *(uint8_t*)0x0 = t751;

    // 0x17d7a31d5cd24620: add byte ptr [rax], al
    *(uint8_t*)0x0 = t752;
    *(uint8_t*)0x0 = t752;

    // 0x17d7a31d5cd24622: add byte ptr [rax], al
    *(uint8_t*)0x0 = t753;
    *(uint8_t*)0x0 = t753;

    // 0x17d7a31d5cd24624: add byte ptr [rax], al
    *(uint8_t*)0x0 = t754;
    *(uint8_t*)0x0 = t754;

    // 0x17d7a31d5cd24626: add byte ptr [rax], al
    *(uint8_t*)0x0 = t755;
    *(uint8_t*)0x0 = t755;

    // 0x17d7a31d5cd24628: add byte ptr [rax], al
    *(uint8_t*)0x0 = t756;
    *(uint8_t*)0x0 = t756;

    // 0x17d7a31d5cd2462a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t757;
    *(uint8_t*)0x0 = t757;

    // 0x17d7a31d5cd2462c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t758;
    *(uint8_t*)0x0 = t758;

    // 0x17d7a31d5cd2462e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t759;
    *(uint8_t*)0x0 = t759;

    // 0x17d7a31d5cd24630: add byte ptr [rax], al
    *(uint8_t*)0x0 = t760;
    *(uint8_t*)0x0 = t760;

    // 0x17d7a31d5cd24632: add byte ptr [rax], al
    *(uint8_t*)0x0 = t761;
    *(uint8_t*)0x0 = t761;

    // 0x17d7a31d5cd24634: add byte ptr [rax], al
    *(uint8_t*)0x0 = t762;
    *(uint8_t*)0x0 = t762;

    // 0x17d7a31d5cd24636: add byte ptr [rax], al
    *(uint8_t*)0x0 = t763;
    *(uint8_t*)0x0 = t763;

    // 0x17d7a31d5cd24638: add byte ptr [rax], al
    *(uint8_t*)0x0 = t764;
    *(uint8_t*)0x0 = t764;

    // 0x17d7a31d5cd2463a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t765;
    *(uint8_t*)0x0 = t765;

    // 0x17d7a31d5cd2463c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t766;
    *(uint8_t*)0x0 = t766;

    // 0x17d7a31d5cd2463e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t767;
    *(uint8_t*)0x0 = t767;

    // 0x17d7a31d5cd24640: add byte ptr [rax], al
    *(uint8_t*)0x0 = t768;
    *(uint8_t*)0x0 = t768;

    // 0x17d7a31d5cd24642: add byte ptr [rax], al
    *(uint8_t*)0x0 = t769;
    *(uint8_t*)0x0 = t769;

    // 0x17d7a31d5cd24644: add byte ptr [rax], al
    *(uint8_t*)0x0 = t770;
    *(uint8_t*)0x0 = t770;

    // 0x17d7a31d5cd24646: add byte ptr [rax], al
    *(uint8_t*)0x0 = t771;
    *(uint8_t*)0x0 = t771;

    // 0x17d7a31d5cd24648: add byte ptr [rax], al
    *(uint8_t*)0x0 = t772;
    *(uint8_t*)0x0 = t772;

    // 0x17d7a31d5cd2464a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t773;
    *(uint8_t*)0x0 = t773;

    // 0x17d7a31d5cd2464c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t774;
    *(uint8_t*)0x0 = t774;

    // 0x17d7a31d5cd2464e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t775;
    *(uint8_t*)0x0 = t775;

    // 0x17d7a31d5cd24650: add byte ptr [rax], al
    *(uint8_t*)0x0 = t776;
    *(uint8_t*)0x0 = t776;

    // 0x17d7a31d5cd24652: add byte ptr [rax], al
    *(uint8_t*)0x0 = t777;
    *(uint8_t*)0x0 = t777;

    // 0x17d7a31d5cd24654: add byte ptr [rax], al
    *(uint8_t*)0x0 = t778;
    *(uint8_t*)0x0 = t778;

    // 0x17d7a31d5cd24656: add byte ptr [rax], al
    *(uint8_t*)0x0 = t779;
    *(uint8_t*)0x0 = t779;

    // 0x17d7a31d5cd24658: add byte ptr [rax], al
    *(uint8_t*)0x0 = t780;
    *(uint8_t*)0x0 = t780;

    // 0x17d7a31d5cd2465a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t781;
    *(uint8_t*)0x0 = t781;

    // 0x17d7a31d5cd2465c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t782;
    *(uint8_t*)0x0 = t782;

    // 0x17d7a31d5cd2465e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t783;
    *(uint8_t*)0x0 = t783;

    // 0x17d7a31d5cd24660: add byte ptr [rax], al
    *(uint8_t*)0x0 = t784;
    *(uint8_t*)0x0 = t784;

    // 0x17d7a31d5cd24662: add byte ptr [rax], al
    *(uint8_t*)0x0 = t785;
    *(uint8_t*)0x0 = t785;
```
