# Devirtualized pseudocode — chain bdll_1803fe998

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803fe998` |
| seed | `0x2237316b966e5697` |
| insns_emulated | `3769` |
| expected_insns | `1049` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x8d302f593a2b393d` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1045 |
| raw mem_writes | 6400 |
| stmts after lifting | 2301 |
| constant-only writes before fold | 1106 |
| constant-only writes after fold  | 1106 |
| byte-stores coalesced | 113 |
| stmts killed by DCE | 589 |
| CSE duplicate RHS avoided | 59 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.44 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x8d302f593a2b393f
```

## CSE common sub-expressions

```
    t1 = zext<?>(v2798)
    t2 = zext<?>(v2801)
    t3 = zext<?>(v2818)
    t4 = zext<?>(v2821)
    t5 = (v2829 >> 0x1e)
    t6 = zext<?>(v2840)
    t7 = zext<?>(v2843)
    t8 = concat(0x0, ((v2860 == 1) ? 0x1 : 0x0))
    t9 = zext<?>(v2868)
   t10 = (v2871 << 0x1e)
   t11 = (v2822 | v2873)
   t12 = (v2887 >> 0x3c)
   t13 = concat(extract<63:8>(v2247), ((v2914 == 1) ? 0x1 : 0x0))
   t14 = concat(0x0, (((v2860 == 1) ? 0x1 : 0x0) & ((v2914 == 1) ? 0x1 : 0x0)))
   t15 = concat(0x0, ((((v2860 == 1) ? 0x1 : 0x0) & ((v2914 == 1) ? 0x1 : 0x0)) + extract<7:0>(v2902)))
   t16 = zext<?>(v2934)
   t17 = (v2935 << 0x3c)
   t18 = (v2880 & v2944)
   t19 = (v2946 | v2937)
   t20 = (v2993 - v2953)
   t21 = (v3011 + v2058)
   t22 = zext<?>(v3050)
   t23 = zext<?>(v3053)
   t24 = zext<?>(v3069)
   t25 = zext<?>(v3072)
   t26 = (v3073 << 0x1e)
   t27 = (v3054 | v3083)
   t28 = zext<?>(v3097)
   t29 = zext<?>(v3122)
   t30 = concat(extract<63:8>(v3123), (extract<7:0>(v2902) + zext<?>(v3116)))
   t31 = zext<?>(v3292)
   t32 = (v3293 << 0x3c)
   t33 = (v3090 & v3302)
   t34 = (v3304 | v3295)
   t35 = (v3320 - v3311)
   t36 = zext<?>(v3439)
   t37 = zext<?>(v3442)
   t38 = zext<?>(v3458)
   t39 = zext<?>(v3461)
   t40 = (v3462 << 0x1e)
   t41 = (v3443 | v3472)
   t42 = zext<?>(v3486)
   t43 = zext<?>(v3502)
   t44 = concat(extract<63:8>(v3503), (extract<7:0>(v2902) + zext<?>(v3496)))
   t45 = zext<?>(v3516)
   t46 = (v3517 << 0x3c)
   t47 = (v3479 & v3302)
   t48 = (v3566 | v3519)
   t49 = (v3799 - v3573)
   t50 = (v4074 - v3573)
   t51 = (v4076 - v4070)
   t52 = zext<?>(v4098)
   t53 = zext<?>(v4101)
   t54 = zext<?>(v4117)
   t55 = zext<?>(v4126)
   t56 = (v4118 << 0x1e)
   t57 = (v4102 | v4134)
   t58 = concat(extract<63:8>(v3505), (extract<7:0>(v3505) + zext<?>(v4150)))
   t59 = (v4141 & v4164)
   t60 = zext<?>(v4174)
   t61 = (v4175 << 0x3c)
   t62 = (v4166 | v4177)
   t63 = (v4295 - v4226)
   t64 = (v4070 + v3573)
   t65 = (v4559 ^ v4555)
   t66 = (v4561 * v4555)
   t67 = (v4572 >> 0x3c)
   t68 = (v4581 >> 0x20)
   t69 = (v4583 >> (zext<64>(extract<7:0>(v4574)) & 0x3f))
   t70 = (v4599 ^ v4597)
   t71 = (v4601 * v4597)
   t72 = (v4612 >> 0x3c)
   t73 = (v4621 >> 0x20)
   t74 = (v4623 >> (zext<64>(extract<7:0>(v4614)) & 0x3f))
   t75 = (v4590 ^ v4568)
   t76 = (v4637 * v4555)
   t77 = (v4630 ^ v4608)
   t78 = (v4648 * v4597)
   t79 = (v4655 ^ v4644)
   t80 = (v4666 ^ v4659)
   t81 = (v4690 ^ v4688)
   t82 = (v4692 * v4688)
   t83 = (v4703 >> 0x3c)
   t84 = (v4712 >> 0x20)
   t85 = (v4714 >> (zext<64>(extract<7:0>(v4705)) & 0x3f))
   t86 = (v4721 ^ v4699)
   t87 = (v4728 * v4688)
   t88 = (v4735 ^ v4644)
   t89 = (v4746 ^ v4739)
   t90 = (v4748 | v4675)
   t91 = concat(0x0, ((v4778 == 1) ? 0x1 : 0x0))
   t92 = (v4784 ^ v4782)
   t93 = (v4788 * v4782)
   t94 = (v4799 >> 0x3c)
   t95 = (v4808 >> 0x20)
   t96 = (v4810 >> (zext<64>(extract<7:0>(v4801)) & 0x3f))
   t97 = (v4817 ^ v4795)
   t98 = (v4824 * v4782)
   t99 = (v4831 ^ v4644)
  t100 = (v4842 ^ v4835)
  t101 = concat(0x0, ((v4849 == 1) ? 0x1 : 0x0))
  t102 = zext<?>(v4866)
  t103 = (v4297 * v4890)
  t104 = (v4901 - v4226)
  t105 = (v4897 + v4226)
  t106 = (v4903 - v4897)
  t107 = (v4960 * v4890)
  t108 = (v4972 - v4968)
  t109 = (v4980 + v4968)
  t110 = (v4996 + v5004)
  t111 = (v5122 ^ v5120)
  t112 = (v5124 * v5120)
  t113 = (v5135 >> 0x3c)
  t114 = (v5144 >> 0x20)
  t115 = (v5146 >> (zext<64>(extract<7:0>(v5137)) & 0x3f))
  t116 = (v5153 ^ v5131)
  t117 = (v5169 * v5120)
  t118 = (v5176 ^ v4644)
  t119 = (v5217 - v5213)
  t120 = (v5269 + v5219)
  t121 = (v5498 * v4888)
  t122 = (v5213 + v5511)
  t123 = -(v5523)
  t124 = (v5511 + v5537)
  t125 = (v5271 - v5552)
  t126 = (v5096 - v5515)
  t127 = (v5595 - v5537)
  t128 = zext<?>(v5617)
  t129 = (v5560 - v5611)
  t130 = (v5636 * v5618)
  t131 = (v5537 + v5611)
  t132 = (v5525 - v5659)
  t133 = (v5672 - v5655)
  t134 = (v5730 + v5680)
  t135 = (v6088 - v5515)
  t136 = (v6090 - v5537)
  t137 = (v6098 - v5611)
  t138 = (v6106 - v5655)
  t139 = (v6114 - v5911)
  t140 = (v6130 + v6122)
  t141 = (v5515 + v3133)
  t142 = (v6140 + v5659)
  t143 = (v6148 + v5655)
  t144 = (v6156 + v5911)
  t145 = (v6172 + v6164)
  t146 = (v6205 * v6207)
  t147 = (v6221 * v6217)
  t148 = (v6217 * v6227)
  t149 = (v6229 + v6209)
  t150 = (v6241 * v6207)
  t151 = (v6207 * v6227)
  t152 = (v6243 + v6223)
  t153 = (v6259 * v6261)
  t154 = (v6223 - v6263)
  t155 = (v6247 + v6267)
  t156 = (v6263 + v6279)
  t157 = (v6283 - v6279)
  t158 = (v6233 + v6291)
  t159 = (v6251 - v6291)
  t160 = (v6307 + v6327)
  t161 = (v6315 - v6327)
  t162 = (v6371 | v6351)
  t163 = (v6339 * v6373)
  t164 = (v6380 + v6331)
  t165 = (v6405 - v6403)
  t166 = (v6490 | v6261)
  t167 = (v6492 * v6482)
  t168 = -(v6503)
  t169 = (v6482 - v6499)
  t170 = (v6519 - v6515)
  t171 = (v6535 + v3031)
  t172 = (v6556 - v6499)
  t173 = (v6503 + v6515)
  t174 = (v6564 - v6515)
  t175 = (v6588 | v6325)
  t176 = (v6592 * v6527)
  t177 = (v6572 + v6599)
  t178 = (v6580 - v6599)
  t179 = (v6527 - v6599)
  t180 = (v6603 + v6627)
  t181 = (v6619 - v6627)
  t182 = (v6859 | v4668)
  t183 = (v6861 | v4748)
  t184 = concat(extract<63:8>(v6901), ((v6873 == 0) ? 0x1 : 0x0))
  t185 = concat(0x0, (0x1 | ((v6873 == 0) ? 0x1 : 0x0)))
  t186 = concat(0x0, ((v6873 == 0) ? 0x1 : 0x0))
  t187 = zext<?>(v6966)
  t188 = zext<?>(v6970)
  t189 = zext<?>(v6973)
  t190 = (v6974 | v6845)
  t191 = (v6988 * v6981)
  t192 = (v6994 + v6990)
  t193 = (v6996 * v3211)
  t194 = (v7028 * v7030)
  t195 = (v7032 - v7021)
  t196 = (v7036 + v7044)
  t197 = (v7054 * v7030)
  t198 = (v7056 - v7021)
  t199 = (v7060 - v7050)
  t200 = (v7044 + v7068)
  t201 = (v7076 * v6709)
  t202 = (v7044 - v7078)
  t203 = (v7036 + v7082)
  t204 = (v7068 + v7082)
  t205 = (v7082 + v7030)
  t206 = (v7106 - v7021)
  t207 = (v7090 - v7050)
  t208 = (v7114 - v7050)
  t209 = (v7050 + v7078)
  t210 = (v7050 + v7124)
  t211 = (v7150 + v7078)
  t212 = -(v7148)
  t213 = (v7132 - v7174)
  t214 = (v7098 - v7174)
  t215 = (v7140 - v7174)
  t216 = (v7158 + v7174)
  t217 = (v7186 - v7212)
  t218 = (v7194 - v7212)
  t219 = (v7202 + v7212)
  t220 = (v7216 * v6590)
  t221 = (v7224 - v7242)
  t222 = (v7232 + v7242)
  t223 = (v7254 + v7264)
  t224 = (v7287 - v3031)
  t225 = (v7297 + v7289)
  t226 = (v7360 * v7362)
  t227 = (v7342 + v7364)
  t228 = (v7332 - v7370)
  t229 = -(v7370)
  t230 = (v7364 + v7404)
  t231 = (v7368 + v7408)
  t232 = (v7352 - v7408)
  t233 = (v7378 - v7404)
  t234 = (v7416 + v7458)
  t235 = (v7424 - v7458)
  t236 = -(v7458)
  t237 = (v7470 * v7240)
  t238 = (v7462 + v7486)
  t239 = (v7478 - v7486)
  t240 = (v7506 + v7490)
  t241 = (v7732 - v7728)
  t242 = (v7742 + v7734)
  t243 = (v7752 * v7579)
  t244 = (v7728 + v7754)
  t245 = (v7718 - v7758)
  t246 = (v7768 - v7758)
  t247 = -(v7758)
  t248 = (v7760 - v7786)
  t249 = (v7754 + v7786)
  t250 = (v7770 - v7786)
  t251 = (v7744 - v7798)
  t252 = (v7818 - v7814)
  t253 = (v7826 * v7669)
  t254 = (v7806 - v7814)
  t255 = (v7838 - v7834)
  t256 = (v7854 + v7846)
  t257 = (v7864 + v7798)
  t258 = (v7872 + v7814)
  t259 = (v7880 + v7834)
  t260 = (v7896 + v7888)
  t261 = (v7955 * v7579)
  t262 = (v7910 - v7957)
  t263 = (v7961 - v7969)
  t264 = (v7939 + v7973)
  t265 = (v7973 - v7989)
  t266 = (v7953 + v7993)
  t267 = (v8001 * v7669)
  t268 = (v7993 - v8009)
  t269 = (v8021 + v8013)
  t270 = (v8013 - v8031)
  t271 = (v8043 + v8035)
  t272 = (v7957 + v7945)
  t273 = (v8057 + v7969)
  t274 = (v8065 + v7989)
  t275 = (v8073 + v8009)
  t276 = (v8081 + v8031)
  t277 = (v8097 + v6186)
  t278 = (v8113 + v8105)
  t279 = (v8299 * v8297)
  t280 = (v8305 >> 0x20)
  t281 = (v8314 >> 0x3c)
  t282 = (v8307 >> (zext<64>(extract<7:0>(v8316)) & 0x3f))
  t283 = (v8323 ^ v8301)
  t284 = (v8332 * v8297)
  t285 = (v8339 ^ v8295)
  t286 = (v8350 * v8343)
  t287 = -(v8352)
  t288 = (v8368 * v8343)
  t289 = -(v8370)
  t290 = (v8386 * v8343)
  t291 = -(v8388)
  t292 = (v8404 * v8343)
  t293 = (v8410 ^ v8295)
  t294 = (v8412 ^ v8406)
  t295 = (v8426 * v8343)
  t296 = (v8432 - v8428)
  t297 = extract<63:56>(v2059)
  t298 = extract<55:48>(v2059)
  t299 = extract<47:40>(v2059)
  t300 = extract<39:32>(v2059)
  t301 = extract<31:24>(v2059)
  t302 = extract<23:16>(v2059)
  t303 = extract<15:8>(v2059)
  t304 = extract<63:56>(v2050)
  t305 = extract<55:48>(v2050)
  t306 = extract<47:40>(v2050)
  t307 = extract<39:32>(v2050)
  t308 = extract<31:24>(v2050)
  t309 = extract<23:16>(v2050)
  t310 = extract<15:8>(v2050)
  t311 = extract<63:56>(v2056)
  t312 = extract<55:48>(v2056)
  t313 = extract<47:40>(v2056)
  t314 = extract<39:32>(v2056)
  t315 = extract<31:24>(v2056)
  t316 = extract<23:16>(v2056)
  t317 = extract<15:8>(v2056)
  t318 = extract<63:56>(v2048)
  t319 = extract<55:48>(v2048)
  t320 = extract<47:40>(v2048)
  t321 = extract<39:32>(v2048)
  t322 = extract<31:24>(v2048)
  t323 = extract<23:16>(v2048)
  t324 = extract<15:8>(v2048)
  t325 = extract<63:56>(v2049)
  t326 = extract<55:48>(v2049)
  t327 = extract<47:40>(v2049)
  t328 = extract<39:32>(v2049)
  t329 = extract<31:24>(v2049)
  t330 = extract<23:16>(v2049)
  t331 = extract<15:8>(v2049)
  t332 = extract<63:56>(v2055)
  t333 = extract<55:48>(v2055)
  t334 = extract<47:40>(v2055)
  t335 = extract<39:32>(v2055)
  t336 = extract<31:24>(v2055)
  t337 = extract<23:16>(v2055)
  t338 = extract<15:8>(v2055)
  t339 = extract<63:56>(v2054)
  t340 = extract<55:48>(v2054)
  t341 = extract<47:40>(v2054)
  t342 = extract<39:32>(v2054)
  t343 = extract<31:24>(v2054)
  t344 = extract<23:16>(v2054)
  t345 = extract<15:8>(v2054)
  t346 = extract<63:56>(v2051)
  t347 = extract<55:48>(v2051)
  t348 = extract<47:40>(v2051)
  t349 = extract<39:32>(v2051)
  t350 = extract<31:24>(v2051)
  t351 = extract<23:16>(v2051)
  t352 = extract<15:8>(v2051)
  t353 = extract<63:56>(v2247)
  t354 = extract<55:48>(v2247)
  t355 = extract<47:40>(v2247)
  t356 = extract<39:32>(v2247)
  t357 = extract<31:24>(v2247)
  t358 = extract<23:16>(v2247)
  t359 = extract<15:8>(v2247)
  t360 = extract<63:56>(v2058)
  t361 = extract<55:48>(v2058)
  t362 = extract<47:40>(v2058)
  t363 = extract<39:32>(v2058)
  t364 = extract<31:24>(v2058)
  t365 = extract<23:16>(v2058)
  t366 = extract<15:8>(v2058)
  t367 = extract<63:56>(v2053)
  t368 = extract<55:48>(v2053)
  t369 = extract<47:40>(v2053)
  t370 = extract<39:32>(v2053)
  t371 = extract<31:24>(v2053)
  t372 = extract<23:16>(v2053)
  t373 = extract<15:8>(v2053)
  t374 = extract<63:56>(v2057)
  t375 = extract<55:48>(v2057)
  t376 = extract<47:40>(v2057)
  t377 = extract<39:32>(v2057)
  t378 = extract<31:24>(v2057)
  t379 = extract<23:16>(v2057)
  t380 = extract<15:8>(v2057)
  t381 = extract<31:0>(v2792)
  t382 = (v2798 & 0x3fffffff)
  t383 = extract<31:24>(v2801)
  t384 = extract<23:16>(v2801)
  t385 = extract<15:8>(v2801)
  t386 = extract<31:0>((0x38 + v2792))
  t387 = (v2818 & 0x3fffffff)
  t388 = extract<31:0>(v2833)
  t389 = (v2840 & 0x3fffffff)
  t390 = (v2821 - 0x38)
  t391 = extract<31:0>((v2866 + v2833))
  t392 = extract<63:56>(v2831)
  t393 = extract<55:48>(v2831)
  t394 = extract<47:40>(v2831)
  t395 = extract<39:32>(v2831)
  t396 = extract<31:24>(v2831)
  t397 = extract<23:16>(v2831)
  t398 = extract<15:8>(v2831)
  t399 = (v2868 & 0x3fffffff)
  t400 = ((((v2860 == 1) ? 0x1 : 0x0) & ((v2914 == 1) ? 0x1 : 0x0)) + extract<7:0>(v2902))
  t401 = zext<?>(v2933)
  t402 = extract<63:56>(v3031)
  t403 = extract<55:48>(v3031)
  t404 = extract<47:40>(v3031)
  t405 = extract<39:32>(v3031)
  t406 = extract<31:24>(v3031)
  t407 = extract<23:16>(v3031)
  t408 = extract<15:8>(v3031)
  t409 = extract<31:0>((0x40 + v2889))
  t410 = (v3050 & 0x3fffffff)
  t411 = (v3053 - v2801)
  t412 = (v3069 + zext<?>(v3063))
  t413 = (v3072 & 0x3fffffff)
  t414 = extract<31:24>(v2843)
  t415 = extract<23:16>(v2843)
  t416 = extract<15:8>(v2843)
  t417 = (v3097 - v2843)
  t418 = extract<31:0>(v2902)
  t419 = extract<63:56>(v3146)
  t420 = extract<55:48>(v3146)
  t421 = extract<47:40>(v3146)
  t422 = extract<39:32>(v3146)
  t423 = extract<31:24>(v3146)
  t424 = extract<23:16>(v3146)
  t425 = extract<15:8>(v3146)
  t426 = extract<63:56>(v3172)
  t427 = extract<55:48>(v3172)
  t428 = extract<47:40>(v3172)
  t429 = extract<39:32>(v3172)
  t430 = extract<31:24>(v3172)
  t431 = extract<23:16>(v3172)
  t432 = extract<15:8>(v3172)
  t433 = extract<63:56>(v3185)
  t434 = extract<55:48>(v3185)
  t435 = extract<47:40>(v3185)
  t436 = extract<39:32>(v3185)
  t437 = extract<31:24>(v3185)
  t438 = extract<23:16>(v3185)
  t439 = extract<15:8>(v3185)
  t440 = extract<63:56>(v3211)
  t441 = extract<55:48>(v3211)
  t442 = extract<47:40>(v3211)
  t443 = extract<39:32>(v3211)
  t444 = extract<31:24>(v3211)
  t445 = extract<23:16>(v3211)
  t446 = extract<15:8>(v3211)
  t447 = extract<63:56>(v3226)
  t448 = extract<55:48>(v3226)
  t449 = extract<47:40>(v3226)
  t450 = extract<39:32>(v3226)
  t451 = extract<31:24>(v3226)
  t452 = extract<23:16>(v3226)
  t453 = extract<15:8>(v3226)
  t454 = extract<63:56>(v3239)
  t455 = extract<55:48>(v3239)
  t456 = extract<47:40>(v3239)
  t457 = extract<39:32>(v3239)
  t458 = extract<31:24>(v3239)
  t459 = extract<23:16>(v3239)
  t460 = extract<15:8>(v3239)
  t461 = (extract<7:0>(v2902) + zext<?>(v3116))
  t462 = zext<?>(v3291)
  t463 = extract<31:0>((0x28 + v3437))
  t464 = (v3439 & 0x3fffffff)
  t465 = (v3442 - v2801)
  t466 = (v3458 + zext<?>(v3452))
  t467 = (v3461 & 0x3fffffff)
  t468 = (v3486 - v2843)
  t469 = (extract<7:0>(v2902) + zext<?>(v3496))
  t470 = zext<?>(v3515)
  t471 = extract<31:0>((0x48 + v4096))
  t472 = (v4098 & 0x3fffffff)
  t473 = (v4101 - v2801)
  t474 = (extract<31:0>(v2833) + zext<?>(v4111))
  t475 = (0x3fffffff & v4117)
  t476 = (v4126 - v2843)
  t477 = (extract<7:0>(v3505) + zext<?>(v4150))
  t478 = zext<?>(v4173)
  t479 = extract<63:56>(v4668)
  t480 = extract<55:48>(v4668)
  t481 = extract<47:40>(v4668)
  t482 = extract<39:32>(v4668)
  t483 = extract<31:24>(v4668)
  t484 = extract<23:16>(v4668)
  t485 = extract<15:8>(v4668)
  t486 = extract<63:56>(v4748)
  t487 = extract<55:48>(v4748)
  t488 = extract<47:40>(v4748)
  t489 = extract<39:32>(v4748)
  t490 = extract<31:24>(v4748)
  t491 = extract<23:16>(v4748)
  t492 = extract<15:8>(v4748)
  t493 = extract<63:56>(v4844)
  t494 = extract<55:48>(v4844)
  t495 = extract<47:40>(v4844)
  t496 = extract<39:32>(v4844)
  t497 = extract<31:24>(v4844)
  t498 = extract<23:16>(v4844)
  t499 = extract<15:8>(v4844)
  t500 = (extract<31:0>(v4864) & extract<31:0>(v4780))
  t501 = extract<63:56>(v5180)
  t502 = extract<55:48>(v5180)
  t503 = extract<47:40>(v5180)
  t504 = extract<39:32>(v5180)
  t505 = extract<31:24>(v5180)
  t506 = extract<23:16>(v5180)
  t507 = extract<15:8>(v5180)
  t508 = extract<63:56>(v4888)
  t509 = extract<55:48>(v4888)
  t510 = extract<47:40>(v4888)
  t511 = extract<39:32>(v4888)
  t512 = extract<31:24>(v4866)
  t513 = extract<23:16>(v4866)
  t514 = extract<15:8>(v4866)
  t515 = (v4866 & 0x1)
  t516 = extract<63:56>(v5618)
  t517 = extract<55:48>(v5618)
  t518 = extract<47:40>(v5618)
  t519 = extract<39:32>(v5618)
  t520 = extract<31:24>(v5617)
  t521 = extract<23:16>(v5617)
  t522 = extract<15:8>(v5617)
  t523 = extract<63:56>(v5611)
  t524 = extract<55:48>(v5611)
  t525 = extract<47:40>(v5611)
  t526 = extract<39:32>(v5611)
  t527 = extract<31:24>(v5611)
  t528 = extract<23:16>(v5611)
  t529 = extract<15:8>(v5611)
  t530 = extract<63:56>(v5659)
  t531 = extract<55:48>(v5659)
  t532 = extract<47:40>(v5659)
  t533 = extract<39:32>(v5659)
  t534 = extract<31:24>(v5659)
  t535 = extract<23:16>(v5659)
  t536 = extract<15:8>(v5659)
  t537 = extract<63:56>(v6186)
  t538 = extract<55:48>(v6186)
  t539 = extract<47:40>(v6186)
  t540 = extract<39:32>(v6186)
  t541 = extract<31:24>(v6186)
  t542 = extract<23:16>(v6186)
  t543 = extract<15:8>(v6186)
  t544 = extract<63:56>(v6459)
  t545 = extract<55:48>(v6459)
  t546 = extract<47:40>(v6459)
  t547 = extract<39:32>(v6459)
  t548 = extract<31:24>(v6459)
  t549 = extract<23:16>(v6459)
  t550 = extract<15:8>(v6459)
  t551 = extract<63:56>(v6537)
  t552 = extract<55:48>(v6537)
  t553 = extract<47:40>(v6537)
  t554 = extract<39:32>(v6537)
  t555 = extract<31:24>(v6537)
  t556 = extract<23:16>(v6537)
  t557 = extract<15:8>(v6537)
  t558 = extract<63:56>(v6877)
  t559 = extract<55:48>(v6877)
  t560 = extract<47:40>(v6877)
  t561 = extract<39:32>(v6877)
  t562 = extract<31:24>(v6877)
  t563 = extract<23:16>(v6877)
  t564 = extract<15:8>(v6877)
  t565 = extract<63:56>(v6384)
  t566 = extract<55:48>(v6384)
  t567 = extract<47:40>(v6384)
  t568 = extract<39:32>(v6384)
  t569 = extract<31:24>(v6384)
  t570 = extract<23:16>(v6384)
  t571 = extract<15:8>(v6384)
  t572 = extract<63:56>(v6901)
  t573 = extract<55:48>(v6901)
  t574 = extract<47:40>(v6901)
  t575 = extract<39:32>(v6901)
  t576 = extract<31:24>(v6901)
  t577 = extract<23:16>(v6901)
  t578 = extract<15:8>(v6901)
  t579 = extract<63:56>(v6651)
  t580 = extract<55:48>(v6651)
  t581 = extract<47:40>(v6651)
  t582 = extract<39:32>(v6651)
  t583 = extract<31:24>(v6651)
  t584 = extract<23:16>(v6651)
  t585 = extract<15:8>(v6651)
  t586 = ((v6873 == 0) ? 0x1 : 0x0)
  t587 = zext<?>(v6965)
  t588 = (0x1 | ((v6873 == 0) ? 0x1 : 0x0))
  t589 = zext<?>(v6969)
  t590 = (v6970 & v6966)
  t591 = extract<63:56>(v7004)
  t592 = extract<55:48>(v7004)
  t593 = extract<47:40>(v7004)
  t594 = extract<39:32>(v7004)
  t595 = extract<31:24>(v7004)
  t596 = extract<23:16>(v7004)
  t597 = extract<15:8>(v7004)
  t598 = extract<63:56>(v7268)
  t599 = extract<55:48>(v7268)
  t600 = extract<47:40>(v7268)
  t601 = extract<39:32>(v7268)
  t602 = extract<31:24>(v7268)
  t603 = extract<23:16>(v7268)
  t604 = extract<15:8>(v7268)
  t605 = extract<63:56>(v7311)
  t606 = extract<55:48>(v7311)
  t607 = extract<47:40>(v7311)
  t608 = extract<39:32>(v7311)
  t609 = extract<31:24>(v7311)
  t610 = extract<23:16>(v7311)
  t611 = extract<15:8>(v7311)
  t612 = extract<63:56>(v7510)
  t613 = extract<55:48>(v7510)
  t614 = extract<47:40>(v7510)
  t615 = extract<39:32>(v7510)
  t616 = extract<31:24>(v7510)
  t617 = extract<23:16>(v7510)
  t618 = extract<15:8>(v7510)
  t619 = extract<63:56>(v7920)
  t620 = extract<55:48>(v7920)
  t621 = extract<47:40>(v7920)
  t622 = extract<39:32>(v7920)
  t623 = extract<31:24>(v7920)
  t624 = extract<23:16>(v7920)
  t625 = extract<15:8>(v7920)
  t626 = extract<63:56>(v8171)
  t627 = extract<55:48>(v8171)
  t628 = extract<47:40>(v8171)
  t629 = extract<39:32>(v8171)
  t630 = extract<31:24>(v8171)
  t631 = extract<23:16>(v8171)
  t632 = extract<15:8>(v8171)
  t633 = extract<63:56>(v8175)
  t634 = extract<55:48>(v8175)
  t635 = extract<47:40>(v8175)
  t636 = extract<39:32>(v8175)
  t637 = extract<31:24>(v8175)
  t638 = extract<23:16>(v8175)
  t639 = extract<15:8>(v8175)
  t640 = extract<63:56>(v8191)
  t641 = extract<55:48>(v8191)
  t642 = extract<47:40>(v8191)
  t643 = extract<39:32>(v8191)
  t644 = extract<31:24>(v8191)
  t645 = extract<23:16>(v8191)
  t646 = extract<15:8>(v8191)
  t647 = extract<63:56>(v8149)
  t648 = extract<55:48>(v8149)
  t649 = extract<47:40>(v8149)
  t650 = extract<39:32>(v8149)
  t651 = extract<31:24>(v8149)
  t652 = extract<23:16>(v8149)
  t653 = extract<15:8>(v8149)
  t654 = extract<63:56>(v8183)
  t655 = extract<55:48>(v8183)
  t656 = extract<47:40>(v8183)
  t657 = extract<39:32>(v8183)
  t658 = extract<31:24>(v8183)
  t659 = extract<23:16>(v8183)
  t660 = extract<15:8>(v8183)
  t661 = extract<7:0>(v8428)
  t662 = (0x2 * extract<7:0>(v8428))
  t663 = (0x3 * extract<7:0>(v8428))
  t664 = (0x4 * extract<7:0>(v8428))
  t665 = (0x5 * extract<7:0>(v8428))
  t666 = (0x6 * extract<7:0>(v8428))
  t667 = (0x7 * extract<7:0>(v8428))
  t668 = (0x8 * extract<7:0>(v8428))
  t669 = (0x9 * extract<7:0>(v8428))
  t670 = (0xa * extract<7:0>(v8428))
  t671 = (0xb * extract<7:0>(v8428))
  t672 = (0xc * extract<7:0>(v8428))
  t673 = (0xd * extract<7:0>(v8428))
  t674 = (0xe * extract<7:0>(v8428))
  t675 = (0xf * extract<7:0>(v8428))
  t676 = (0x10 * extract<7:0>(v8428))
  t677 = (0x11 * extract<7:0>(v8428))
  t678 = (0x12 * extract<7:0>(v8428))
  t679 = (0x13 * extract<7:0>(v8428))
  t680 = (0x14 * extract<7:0>(v8428))
  t681 = (0x15 * extract<7:0>(v8428))
  t682 = (0x16 * extract<7:0>(v8428))
  t683 = (0x17 * extract<7:0>(v8428))
  t684 = (0x18 * extract<7:0>(v8428))
  t685 = (0x19 * extract<7:0>(v8428))
  t686 = (0x1a * extract<7:0>(v8428))
  t687 = (0x1b * extract<7:0>(v8428))
  t688 = (0x1c * extract<7:0>(v8428))
  t689 = (0x1d * extract<7:0>(v8428))
  t690 = (0x1e * extract<7:0>(v8428))
  t691 = (0x1f * extract<7:0>(v8428))
  t692 = (0x20 * extract<7:0>(v8428))
  t693 = (0x21 * extract<7:0>(v8428))
  t694 = (0x22 * extract<7:0>(v8428))
  t695 = (0x23 * extract<7:0>(v8428))
  t696 = (0x24 * extract<7:0>(v8428))
  t697 = (0x25 * extract<7:0>(v8428))
  t698 = (0x26 * extract<7:0>(v8428))
  t699 = (0x27 * extract<7:0>(v8428))
  t700 = (0x28 * extract<7:0>(v8428))
  t701 = (0x29 * extract<7:0>(v8428))
  t702 = (0x2a * extract<7:0>(v8428))
  t703 = (0x2b * extract<7:0>(v8428))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x18131b9b2: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x181001240: mov rbp, rsp
    rbp = v2770;

    // 0x18100124a: mov rcx, qword ptr [r12 + 8]
    rcx = v2059;

    // 0x18100124f: mov r8, qword ptr [r12 + 0x198]
    r8 = v2731;

    // 0x18100125d: mov eax, ecx
    rax = t1;

    // 0x18100125f: and eax, r11d
    rax = t2;

    // 0x181001262: mov edi, eax
    rdi = t2;

    // 0x181001267: lea eax, [rcx + 0x38]
    rax = t3;

    // 0x18100126a: and eax, r11d
    rax = t4;

    // 0x18100126d: mov r15, rcx
    r15 = v2792;

    // 0x181001270: mov r9, rcx
    r9 = v2792;

    // 0x181001273: shr r15, 0x1e
    r15 = t5;

    // 0x181001277: mov r13d, r15d
    r13 = t6;

    // 0x18100127a: and r13d, r11d
    r13 = t7;

    // 0x181001282: setb cl
    rcx = t8;

    // 0x181001285: lea esi, [rcx + r15]
    rsi = t9;

    // 0x181001289: mov rdx, rsi
    rdx = v2869;

    // 0x18100128c: shl rdx, 0x1e
    rdx = t10;

    // 0x181001290: or rax, rdx
    rax = t11;

    // 0x181001293: mov r10, r9
    r10 = v2831;

    // 0x181001296: mov rdx, r9
    rdx = v2831;

    // 0x18100129d: shr r10, 0x3c
    r10 = t12;

    // 0x1810012a7: sete bl
    rbx = t13;

    // 0x1810012aa: and cl, bl
    rcx = t14;

    // 0x1810012ac: add cl, r10b
    rcx = t15;

    // 0x1810012af: movzx ecx, cl
    rcx = t16;

    // 0x1810012b2: shl rcx, 0x3c
    rcx = t17;

    // 0x1810012c0: and rax, rsi
    rax = t18;

    // 0x1810012c3: or rax, rcx
    rax = t19;

    // 0x1810012ef: sub rsi, rax
    rsi = t20;

    // 0x1810012f2: imul rsi, r9
    rsi = v2995;

    // 0x1810012f6: mov r14, r9
    r14 = v2991;

    // 0x181001306: mov r9, r8
    r9 = v2794;

    // 0x18100130d: add rcx, qword ptr [r12 + 0x120]
    rcx = t21;

    // 0x18100131c: lea ecx, [rdx + 0x40]
    rcx = t22;

    // 0x18100131f: and ecx, r11d
    rcx = t23;

    // 0x181001324: mov r8d, r15d
    r8 = t24;

    // 0x181001327: adc r8d, 0
    r8 = t25;

    // 0x18100132b: mov ebx, r8d
    rbx = t25;

    // 0x18100132e: shl r8, 0x1e
    r8 = t26;

    // 0x181001332: or rcx, r8
    rcx = t27;

    // 0x181001335: and ebx, r11d
    rbx = t28;

    // 0x181001338: mov edi, r13d
    rdi = t7;

    // 0x181001342: mov ebx, r10d
    rbx = t29;

    // 0x181001345: adc bl, 0
    rbx = t30;

    // 0x181001348: mov rdx, qword ptr [r12]
    rdx = v2710;

    // 0x181001353: mov rdx, qword ptr [r12 + 0x38]
    rdx = v2050;

    // 0x18100135f: mov rdx, qword ptr [r12 + 0x50]
    rdx = v2234;

    // 0x18100136b: mov rdx, qword ptr [r12 + 0x78]
    rdx = v2048;

    // 0x181001374: mov rdx, qword ptr [r12 + 0x80]
    rdx = v2049;

    // 0x181001392: mov rdx, qword ptr [r12 + 0xa0]
    rdx = v2055;

    // 0x1810013a1: mov r8, qword ptr [r12 + 0xc0]
    r8 = v2398;

    // 0x1810013a9: mov rdx, qword ptr [r12 + 0xc8]
    rdx = v2051;

    // 0x1810013b5: mov rdx, qword ptr [r12 + 0xf0]
    rdx = v2247;

    // 0x1810013c4: mov rdx, qword ptr [r12 + 0x170]
    rdx = v2411;

    // 0x1810013ea: movzx eax, bl
    rax = t31;

    // 0x1810013ed: shl rax, 0x3c
    rax = t32;

    // 0x1810013fb: and rcx, rsi
    rcx = t33;

    // 0x1810013fe: or rcx, rax
    rcx = t34;

    // 0x181001405: mov rax, rdx
    rax = v3318;

    // 0x181001408: sub rax, rcx
    rax = t35;

    // 0x18100140f: imul rax, r14
    rax = v3322;

    // 0x18100142b: mov rax, rdx
    rax = v3318;

    // 0x181001449: imul rcx, r14
    rcx = v3409;

    // 0x181001453: mov rax, qword ptr [rbp - 0x28]
    rax = v2831;

    // 0x181001457: lea r9d, [rax + 0x28]
    r9 = t36;

    // 0x18100145b: and r9d, r11d
    r9 = t37;

    // 0x181001462: mov eax, r15d
    rax = t38;

    // 0x181001465: adc eax, 0
    rax = t39;

    // 0x181001468: mov ecx, eax
    rcx = t39;

    // 0x18100146a: shl rax, 0x1e
    rax = t40;

    // 0x18100146e: or r9, rax
    r9 = t41;

    // 0x181001471: and ecx, r11d
    rcx = t42;

    // 0x181001476: mov eax, r10d
    rax = t43;

    // 0x181001479: mov rdi, r10
    rdi = v2902;

    // 0x18100147c: adc al, 0
    rax = t44;

    // 0x18100147e: movzx eax, al
    rax = t45;

    // 0x181001481: shl rax, 0x3c
    rax = t46;

    // 0x18100148f: mov rbx, r13
    rbx = v3345;

    // 0x181001492: xor rbx, r10
    rbx = v3526;

    // 0x181001499: mov rcx, rbx
    rcx = v3537;

    // 0x1810014a0: mov r8, rbx
    r8 = v3537;

    // 0x1810014aa: and r9, rsi
    r9 = t47;

    // 0x1810014ad: or r9, rax
    r9 = t48;

    // 0x1810014c1: mov rbx, r13
    rbx = v3345;

    // 0x1810014c4: xor rbx, r10
    rbx = v3591;

    // 0x1810014cb: mov rcx, rbx
    rcx = v3602;

    // 0x1810014d2: mov rax, rbx
    rax = v3602;

    // 0x1810014f0: mov rbx, r13
    rbx = v3345;

    // 0x1810014f3: xor rbx, r10
    rbx = v3649;

    // 0x1810014fa: mov rcx, rbx
    rcx = v3660;

    // 0x181001501: mov r14, rbx
    r14 = v3660;

    // 0x18100153c: mov rbx, r13
    rbx = v3345;

    // 0x18100153f: xor rbx, r10
    rbx = v3732;

    // 0x181001546: mov rcx, rbx
    rcx = v3743;

    // 0x18100154d: mov r14, rbx
    r14 = v3743;

    // 0x181001575: sub r10, r9
    r10 = t49;

    // 0x18100157f: mov rsi, r13
    rsi = v3345;

    // 0x181001586: mov rax, r13
    rax = v3345;

    // 0x1810015f6: imul r10, rax
    r10 = v3801;

    // 0x1810015fe: sub rbx, r9
    rbx = t50;

    // 0x181001601: sub rbx, r10
    rbx = t51;

    // 0x181001604: imul rbx, qword ptr [rbp - 8]
    rbx = v4084;

    // 0x181001609: mov rax, qword ptr [rbp - 0x28]
    rax = v2831;

    // 0x18100160d: lea edx, [rax + 0x48]
    rdx = t52;

    // 0x181001610: and edx, r11d
    rdx = t53;

    // 0x181001616: adc r15d, 0
    r15 = t54;

    // 0x18100161a: and r11d, r15d
    r11 = t55;

    // 0x18100161d: shl r15, 0x1e
    r15 = t56;

    // 0x181001621: or rdx, r15
    rdx = t57;

    // 0x181001628: adc dil, 0
    rdi = t58;

    // 0x181001636: and rdx, rcx
    rdx = t59;

    // 0x181001639: movzx esi, dil
    rsi = t60;

    // 0x18100163d: shl rsi, 0x3c
    rsi = t61;

    // 0x18100164b: mov rax, qword ptr [rbp - 0x60]
    rax = v3278;

    // 0x18100164f: mov r11, rax
    r11 = v4186;

    // 0x181001652: xor r11, rdi
    r11 = v4184;

    // 0x181001659: mov rcx, r11
    rcx = v4197;

    // 0x181001660: mov r8, r11
    r8 = v4197;

    // 0x18100166a: or rdx, rsi
    rdx = t62;

    // 0x18100167e: mov rdi, rax
    rdi = v4186;

    // 0x181001681: xor rdi, rsi
    rdi = v4244;

    // 0x181001688: mov rcx, rdi
    rcx = v4255;

    // 0x18100168f: mov r11, rdi
    r11 = v4255;

    // 0x1810016a7: sub r14, rdx
    r14 = t63;

    // 0x1810016cf: mov rdi, rax
    rdi = v4186;

    // 0x1810016d2: xor rdi, rsi
    rdi = v4341;

    // 0x1810016d9: mov rcx, rdi
    rcx = v4352;

    // 0x1810016e0: mov r11, rdi
    r11 = v4352;

    // 0x181001718: lea rsi, [r10 + r9]
    rsi = t64;

    // 0x181001736: mov r10, rax
    r10 = v4186;

    // 0x181001739: xor r10, r9
    r10 = v4466;

    // 0x181001740: mov rcx, r10
    rcx = v4477;

    // 0x181001747: mov r12, r10
    r12 = v4477;

    // 0x181001784: mov rdi, qword ptr [rbp - 0x80]
    rdi = v3226;

    // 0x181001788: mov r13, rdi
    r13 = v4557;

    // 0x18100178b: xor r13, rbx
    r13 = t65;

    // 0x18100178e: imul r13, rbx
    r13 = t66;

    // 0x181001792: mov rcx, r13
    rcx = v4568;

    // 0x181001795: shr rcx, 0x3c
    rcx = t67;

    // 0x181001799: mov rsi, r13
    rsi = v4568;

    // 0x18100179c: shr rsi, 0x20
    rsi = t68;

    // 0x1810017a0: shr rsi, cl
    rsi = t69;

    // 0x1810017ad: mov rax, rdi
    rax = v4557;

    // 0x1810017b0: xor rax, r9
    rax = t70;

    // 0x1810017b3: imul rax, r9
    rax = t71;

    // 0x1810017b7: mov rcx, rax
    rcx = v4608;

    // 0x1810017ba: shr rcx, 0x3c
    rcx = t72;

    // 0x1810017be: mov r12, rax
    r12 = v4608;

    // 0x1810017c1: shr r12, 0x20
    r12 = t73;

    // 0x1810017c5: shr r12, cl
    r12 = t74;

    // 0x1810017c8: xor rsi, r13
    rsi = t75;

    // 0x1810017cb: imul rsi, rbx
    rsi = t76;

    // 0x1810017cf: xor r12, rax
    r12 = t77;

    // 0x1810017d2: imul r12, r9
    r12 = t78;

    // 0x1810017d6: xor r12, rsi
    r12 = t79;

    // 0x1810017e3: xor rax, r12
    rax = t80;

    // 0x1810017e6: mov r12, rax
    r12 = v4668;

    // 0x1810017fa: mov r9, rdi
    r9 = v4557;

    // 0x1810017fd: xor r9, rax
    r9 = t81;

    // 0x181001800: imul r9, rax
    r9 = t82;

    // 0x181001804: mov rcx, r9
    rcx = v4699;

    // 0x181001807: shr rcx, 0x3c
    rcx = t83;

    // 0x18100180b: mov rbx, r9
    rbx = v4699;

    // 0x18100180e: shr rbx, 0x20
    rbx = t84;

    // 0x181001812: shr rbx, cl
    rbx = t85;

    // 0x181001815: xor rbx, r9
    rbx = t86;

    // 0x181001818: imul rbx, rax
    rbx = t87;

    // 0x18100181c: xor rbx, rsi
    rbx = t88;

    // 0x181001829: xor rax, rbx
    rax = t89;

    // 0x181001835: or rax, r12
    rax = t90;

    // 0x181001838: sete bl
    rbx = t91;

    // 0x181001845: mov r9, rdi
    r9 = v4557;

    // 0x181001848: mov r13, rdi
    r13 = v4557;

    // 0x18100184b: xor r9, rax
    r9 = t92;

    // 0x18100184e: imul r9, rax
    r9 = t93;

    // 0x181001852: mov rcx, r9
    rcx = v4795;

    // 0x181001855: shr rcx, 0x3c
    rcx = t94;

    // 0x181001859: mov r12, r9
    r12 = v4795;

    // 0x18100185c: shr r12, 0x20
    r12 = t95;

    // 0x181001860: shr r12, cl
    r12 = t96;

    // 0x181001863: xor r12, r9
    r12 = t97;

    // 0x181001866: imul r12, rax
    r12 = t98;

    // 0x18100186a: xor r12, rsi
    r12 = t99;

    // 0x181001877: xor rax, r12
    rax = t100;

    // 0x181001886: sete al
    rax = t101;

    // 0x181001889: and eax, ebx
    rax = t102;

    // 0x18100188b: or r11, qword ptr [rbp - 0x40]
    r11 = v4453;

    // 0x18100188f: or r15, rax
    r15 = v4867;

    // 0x181001892: mov rbx, rax
    rbx = v4867;

    // 0x181001895: or r11, r15
    r11 = v4881;

    // 0x181001898: imul r14, r11
    r14 = t103;

    // 0x1810018a0: sub rcx, rdx
    rcx = t104;

    // 0x1810018a3: lea rax, [r14 + rdx]
    rax = t105;

    // 0x1810018a7: sub rcx, r14
    rcx = t106;

    // 0x1810018aa: mov rdi, qword ptr [rbp - 8]
    rdi = v3007;

    // 0x1810018ae: imul rcx, rdi
    rcx = v4913;

    // 0x1810018da: mov r9, qword ptr [rbp - 0x38]
    r9 = v3224;

    // 0x1810018e1: imul r14, r11
    r14 = t107;

    // 0x1810018ec: sub rdx, r14
    rdx = t108;

    // 0x1810018ef: add rcx, r14
    rcx = t109;

    // 0x1810018f2: imul rdx, rdi
    rdx = v4988;

    // 0x1810018f6: add rcx, rdx
    rcx = t110;

    // 0x181001910: mov rdx, qword ptr [rbp - 0x60]
    rdx = v3278;

    // 0x181001914: xor rdx, rax
    rdx = v5025;

    // 0x18100191b: mov rcx, rdx
    rcx = v5036;

    // 0x181001922: mov rdi, rdx
    rdi = v5036;

    // 0x181001949: or r10, qword ptr [rbp - 0x30]
    r10 = v4321;

    // 0x18100195a: mov r8, r13
    r8 = v4786;

    // 0x18100195d: xor r8, rdi
    r8 = t111;

    // 0x181001960: imul r8, rdi
    r8 = t112;

    // 0x181001964: mov rcx, r8
    rcx = v5131;

    // 0x181001967: shr rcx, 0x3c
    rcx = t113;

    // 0x18100196b: mov r9, r8
    r9 = v5131;

    // 0x18100196e: shr r9, 0x20
    r9 = t114;

    // 0x181001972: shr r9, cl
    r9 = t115;

    // 0x181001975: mov rcx, qword ptr [rbp - 0x10]
    rcx = v4440;

    // 0x18100197b: xor r9, r8
    r9 = t116;

    // 0x18100197e: imul r9, rdi
    r9 = t117;

    // 0x181001982: xor r9, rsi
    r9 = t118;

    // 0x18100198c: mov r14, rcx
    r14 = v5162;

    // 0x18100198f: mov r12, rcx
    r12 = v5162;

    // 0x181001996: imul r14, r15
    r14 = v5096;

    // 0x18100199a: mov rdi, r9
    rdi = v5180;

    // 0x18100199d: sub rdi, r14
    rdi = t119;

    // 0x1810019aa: mov r10, qword ptr [rbp - 0x78]
    r10 = v4425;

    // 0x1810019ae: mov r9, r10
    r9 = v5229;

    // 0x1810019b1: xor r9, r8
    r9 = v5227;

    // 0x1810019b8: mov rcx, r9
    rcx = v5240;

    // 0x1810019bf: mov rsi, r9
    rsi = v5240;

    // 0x1810019d3: add rax, rdi
    rax = t120;

    // 0x1810019e7: mov r9, r10
    r9 = v5229;

    // 0x1810019ea: xor r9, r8
    r9 = v5290;

    // 0x1810019f1: mov rcx, r9
    rcx = v5301;

    // 0x1810019f8: mov rdi, r9
    rdi = v5301;

    // 0x181001a16: mov r9, r10
    r9 = v5229;

    // 0x181001a19: xor r9, r8
    r9 = v5348;

    // 0x181001a20: mov rcx, r9
    rcx = v5359;

    // 0x181001a27: mov r11, r9
    r11 = v5359;

    // 0x181001a62: mov r9, r10
    r9 = v5229;

    // 0x181001a65: xor r9, rdi
    r9 = v5431;

    // 0x181001a6c: mov rcx, r9
    rcx = v5442;

    // 0x181001a73: mov r11, r9
    r11 = v5442;

    // 0x181001a94: mov rcx, rax
    rcx = v5271;

    // 0x181001a9b: imul rcx, rbx
    rcx = t121;

    // 0x181001a9f: add r14, rcx
    r14 = t122;

    // 0x181001aa2: mov rsi, r14
    rsi = v5515;

    // 0x181001aa5: neg rsi
    rsi = t123;

    // 0x181001aa8: mov rdx, qword ptr [rbp - 0x50]
    rdx = v4057;

    // 0x181001aac: mov r11, rdx
    r11 = v5533;

    // 0x181001aaf: imul r11, rsi
    r11 = v5525;

    // 0x181001abf: add rcx, r11
    rcx = t124;

    // 0x181001ac2: sub rax, rcx
    rax = t125;

    // 0x181001ac8: mov rcx, rdx
    rcx = v5533;

    // 0x181001ad1: sub r15, r14
    r15 = t126;

    // 0x181001ad4: sub r15, r11
    r15 = t127;

    // 0x181001ad7: imul r15, rdi
    r15 = v5603;

    // 0x181001adb: mov edx, ebx
    rdx = t102;

    // 0x181001add: and edx, ecx
    rdx = t128;

    // 0x181001ae6: sub rax, r15
    rax = t129;

    // 0x181001af0: imul rax, rdx
    rax = t130;

    // 0x181001af4: lea rcx, [r11 + r15]
    rcx = t131;

    // 0x181001afc: sub rsi, rcx
    rsi = t132;

    // 0x181001aff: sub rsi, rax
    rsi = t133;

    // 0x181001b0c: mov rdx, qword ptr [rbp - 0x88]
    rdx = v3252;

    // 0x181001b13: mov r9, rdx
    r9 = v5690;

    // 0x181001b16: xor r9, r8
    r9 = v5688;

    // 0x181001b1d: mov rcx, r9
    rcx = v5701;

    // 0x181001b24: mov r13, r9
    r13 = v5701;

    // 0x181001b38: add r15, rsi
    r15 = t134;

    // 0x181001b4c: mov r9, rdx
    r9 = v5690;

    // 0x181001b4f: xor r9, r8
    r9 = v5751;

    // 0x181001b56: mov rcx, r9
    rcx = v5762;

    // 0x181001b5d: mov rsi, r9
    rsi = v5762;

    // 0x181001b7b: mov r9, rdx
    r9 = v5690;

    // 0x181001b7e: xor r9, r8
    r9 = v5809;

    // 0x181001b85: mov rcx, r9
    rcx = v5820;

    // 0x181001b8c: mov r12, r9
    r12 = v5820;

    // 0x181001bba: mov rbx, qword ptr [rbp - 8]
    rbx = v3007;

    // 0x181001bc1: mov r10, qword ptr [rbp - 0x58]
    r10 = v2794;

    // 0x181001bd0: imul r15, rdi
    r15 = v5732;

    // 0x181001be5: mov r12, rdx
    r12 = v5690;

    // 0x181001be8: xor r12, rsi
    r12 = v5924;

    // 0x181001bef: mov rcx, r12
    rcx = v5935;

    // 0x181001bf6: mov r9, r12
    r9 = v5935;

    // 0x181001c20: mov r12, rsi
    r12 = v6006;

    // 0x181001c2d: mov rsi, rdx
    rsi = v5690;

    // 0x181001c30: xor rsi, r9
    rsi = v6010;

    // 0x181001c37: mov rcx, rsi
    rcx = v6021;

    // 0x181001c3e: mov rdx, rsi
    rdx = v6021;

    // 0x181001c60: mov rcx, rdx
    rcx = v6070;

    // 0x181001c63: sub rcx, r14
    rcx = t135;

    // 0x181001c66: sub rcx, r11
    rcx = t136;

    // 0x181001c69: sub rcx, qword ptr [rbp - 0xb0]
    rcx = t137;

    // 0x181001c70: sub rcx, rax
    rcx = t138;

    // 0x181001c73: sub rcx, r15
    rcx = t139;

    // 0x181001c80: add rdx, rcx
    rdx = t140;

    // 0x181001c83: add r14, qword ptr [rbp - 0xa0]
    r14 = t141;

    // 0x181001c8a: add r14, qword ptr [rbp - 0x18]
    r14 = t142;

    // 0x181001c8e: add r14, rax
    r14 = t143;

    // 0x181001c91: add r14, r15
    r14 = t144;

    // 0x181001c9e: add rax, r14
    rax = t145;

    // 0x181001ca5: add rax, rdx
    rax = v6174;

    // 0x181001cb6: mov r8, qword ptr [rbp - 0xf8]
    r8 = v3146;

    // 0x181001cbd: imul rdx, r8
    rdx = t146;

    // 0x181001cc1: mov rbx, qword ptr [rbp - 0x10]
    rbx = v5162;

    // 0x181001cc5: mov rax, rbx
    rax = v6213;

    // 0x181001cc8: imul rax, r8
    rax = v6207;

    // 0x181001cd6: imul rcx, rax
    rcx = t147;

    // 0x181001ce4: imul rax, rsi
    rax = t148;

    // 0x181001ce8: add rax, rdx
    rax = t149;

    // 0x181001cf5: imul r11, r8
    r11 = t150;

    // 0x181001cf9: imul r8, rsi
    r8 = t151;

    // 0x181001cfd: add r11, rcx
    r11 = t152;

    // 0x181001d00: mov rdx, r11
    rdx = v6251;

    // 0x181001d03: mov r9, qword ptr [rbp - 0x20]
    r9 = v4888;

    // 0x181001d07: imul rdx, r9
    rdx = t153;

    // 0x181001d0b: sub rcx, rdx
    rcx = t154;

    // 0x181001d0e: mov rdi, qword ptr [rbp - 0x50]
    rdi = v4057;

    // 0x181001d12: mov rsi, rdi
    rsi = v6275;

    // 0x181001d15: imul rsi, rcx
    rsi = v6267;

    // 0x181001d19: add r8, rcx
    r8 = t155;

    // 0x181001d1c: add rdx, rsi
    rdx = t156;

    // 0x181001d1f: sub r8, rsi
    r8 = t157;

    // 0x181001d22: add rax, rdx
    rax = t158;

    // 0x181001d25: sub r11, rdx
    r11 = t159;

    // 0x181001d28: mov rcx, r8
    rcx = v6299;

    // 0x181001d2b: mov rdx, qword ptr [rbp - 0x30]
    rdx = v5577;

    // 0x181001d2f: imul rcx, rdx
    rcx = v6323;

    // 0x181001d33: add rax, rcx
    rax = t160;

    // 0x181001d36: sub r11, rcx
    r11 = t161;

    // 0x181001d39: mov rsi, r12
    rsi = v6052;

    // 0x181001d3c: mov r14, qword ptr [rbp - 0x38]
    r14 = v5898;

    // 0x181001d40: or rsi, r14
    rsi = v6349;

    // 0x181001d47: mov r13, qword ptr [rbp - 0xc0]
    r13 = v5618;

    // 0x181001d4e: mov rcx, r13
    rcx = v6369;

    // 0x181001d51: or rcx, rsi
    rcx = t162;

    // 0x181001d54: imul r11, rcx
    r11 = t163;

    // 0x181001d58: add r11, rax
    r11 = t164;

    // 0x181001d63: mov rcx, qword ptr [rbp - 0x28]
    rcx = v2831;

    // 0x181001d67: mov r10, qword ptr [rbp - 0x68]
    r10 = v3172;

    // 0x181001d6b: sub r10, rcx
    r10 = t165;

    // 0x181001d74: or rax, r12
    rax = v6052;

    // 0x181001d82: mov rsi, r10
    rsi = v6407;

    // 0x181001d89: add rsi, rcx
    rsi = v6403;

    // 0x181001d90: mov r10, qword ptr [rbp - 0x100]
    r10 = v3185;

    // 0x181001d97: mov r15, qword ptr [rbp - 0xd0]
    r15 = v4506;

    // 0x181001d9e: sub r10, r15
    r10 = v6478;

    // 0x181001da1: mov rcx, rbx
    rcx = v6213;

    // 0x181001da4: or rcx, r9
    rcx = t166;

    // 0x181001da7: imul rcx, r10
    rcx = t167;

    // 0x181001dab: lea rax, [rcx + r15]
    rax = v6499;

    // 0x181001daf: mov r8, qword ptr [rbp - 0x78]
    r8 = v4425;

    // 0x181001db3: sub r8, rax
    r8 = t168;

    // 0x181001db6: imul r8, rdi
    r8 = v6507;

    // 0x181001dba: sub r10, rcx
    r10 = t169;

    // 0x181001dbd: sub r10, r8
    r10 = t170;

    // 0x181001dca: add rsi, qword ptr [rbp - 0x98]
    rsi = t171;

    // 0x181001dd5: sub rsi, r15
    rsi = v6537;

    // 0x181001dd8: sub rsi, rcx
    rsi = t172;

    // 0x181001ddb: add rax, r8
    rax = t173;

    // 0x181001dde: sub rsi, r8
    rsi = t174;

    // 0x181001de1: mov rcx, r13
    rcx = v6369;

    // 0x181001de4: mov r8, r13
    r8 = v6369;

    // 0x181001de7: or rcx, rdx
    rcx = t175;

    // 0x181001dea: imul rcx, r10
    rcx = t176;

    // 0x181001dee: add rax, rcx
    rax = t177;

    // 0x181001df1: sub rsi, rcx
    rsi = t178;

    // 0x181001df4: sub r10, rcx
    r10 = t179;

    // 0x181001df7: imul rsi, r14
    rsi = v6611;

    // 0x181001dfb: add rax, rsi
    rax = t180;

    // 0x181001dfe: sub r10, rsi
    r10 = t181;

    // 0x181001e05: add r10, rax
    r10 = v6631;

    // 0x181001e12: mov r12, qword ptr [rbp - 0x108]
    r12 = v3198;

    // 0x181001e2f: mov rax, rbx
    rax = v6667;

    // 0x181001e40: add rax, rsi
    rax = v6663;

    // 0x181001e51: add r9, rcx
    r9 = v6673;

    // 0x181001e54: mov rsi, r9
    rsi = v6699;

    // 0x181001e57: mov rdi, qword ptr [rbp - 0x20]
    rdi = v4888;

    // 0x181001e5f: sub rcx, rsi
    rcx = v6673;

    // 0x181001e62: mov rbx, qword ptr [rbp - 0x50]
    rbx = v4057;

    // 0x181001e66: mov r15, rbx
    r15 = v6723;

    // 0x181001e6d: add rsi, r15
    rsi = v6727;

    // 0x181001e70: add rax, rsi
    rax = v6731;

    // 0x181001e73: sub r9, rsi
    r9 = v6699;

    // 0x181001e88: add r14, rcx
    r14 = v6715;

    // 0x181001e8b: add r13, rcx
    r13 = v6715;

    // 0x181001e8e: sub r14, r15
    r14 = v6765;

    // 0x181001e91: sub r13, r15
    r13 = v6773;

    // 0x181001e98: add rax, r14
    rax = v6797;

    // 0x181001e9b: sub r9, r14
    r9 = v6747;

    // 0x181001e9e: sub r13, r14
    r13 = v6789;

    // 0x181001ea5: add rax, r9
    rax = v6825;

    // 0x181001ea8: sub r13, r9
    r13 = v6817;

    // 0x181001eab: mov rdx, qword ptr [rbp - 8]
    rdx = v6351;

    // 0x181001eb3: add r13, rax
    r13 = v6829;

    // 0x181001eb6: mov rax, qword ptr [rbp - 0xd8]
    rax = v4844;

    // 0x181001ebd: or rax, qword ptr [rbp - 0xe0]
    rax = t182;

    // 0x181001ec4: or rax, qword ptr [rbp - 0xe8]
    rax = t183;

    // 0x181001ecb: mov r12, qword ptr [rbp - 0x90]
    r12 = v2673;

    // 0x181001ed2: mov rax, qword ptr [rbp - 0x18]
    rax = v6186;

    // 0x181001edf: mov rax, qword ptr [rbp - 0x68]
    rax = v6459;

    // 0x181001ef8: setne al
    rax = t184;

    // 0x181001efb: mov r10, rbx
    r10 = v6723;

    // 0x181001f01: or cl, al
    rcx = t185;

    // 0x181001f0a: or sil, al
    rsi = t186;

    // 0x181001f0d: movzx eax, sil
    rax = t187;

    // 0x181001f11: movzx ecx, cl
    rcx = t188;

    // 0x181001f14: and ecx, eax
    rcx = t189;

    // 0x181001f16: or rcx, rdx
    rcx = t190;

    // 0x181001f23: imul rax, rcx
    rax = t191;

    // 0x181001f31: add rcx, rax
    rcx = t192;

    // 0x181001f34: imul rcx, qword ptr [rbp - 0x110]
    rcx = t193;

    // 0x181001f5c: mov rsi, qword ptr [rbp - 0x80]
    rsi = v3226;

    // 0x181001f60: imul r15, rsi
    r15 = t194;

    // 0x181001f64: sub r15, rax
    r15 = t195;

    // 0x181001f71: lea r14, [r15 + r11]
    r14 = t196;

    // 0x181001f75: mov rdx, qword ptr [rbp - 0x10]
    rdx = v5162;

    // 0x181001f79: imul r14, rdx
    r14 = v7046;

    // 0x181001f87: imul r13, rsi
    r13 = t197;

    // 0x181001f8b: sub r13, rax
    r13 = t198;

    // 0x181001f8e: sub r13, r14
    r13 = t199;

    // 0x181001f91: lea rcx, [r11 + r13]
    rcx = t200;

    // 0x181001f95: imul rcx, rdi
    rcx = t201;

    // 0x181001f99: sub r11, rcx
    r11 = t202;

    // 0x181001f9c: add r15, r11
    r15 = t203;

    // 0x181001f9f: add r13, r11
    r13 = t204;

    // 0x181001fa2: add r11, rsi
    r11 = t205;

    // 0x181001fa5: sub r11, rax
    r11 = t206;

    // 0x181001fb5: sub r15, r14
    r15 = t207;

    // 0x181001fb8: sub r11, r14
    r11 = t208;

    // 0x181001fbb: lea rax, [r14 + rcx]
    rax = t209;

    // 0x181001fbf: add r14, r9
    r14 = t210;

    // 0x181001fc2: add r14, rcx
    r14 = t211;

    // 0x181001fc5: neg rax
    rax = t212;

    // 0x181001fc8: imul rax, rbx
    rax = v7166;

    // 0x181001fcc: sub r15, rax
    r15 = t213;

    // 0x181001fcf: sub r13, rax
    r13 = t214;

    // 0x181001fd2: sub r11, rax
    r11 = t215;

    // 0x181001fd5: add r14, rax
    r14 = t216;

    // 0x181001fd8: mov rbx, qword ptr [rbp - 0x30]
    rbx = v5577;

    // 0x181001fdc: imul r15, rbx
    r15 = v7178;

    // 0x181001fe0: sub r13, r15
    r13 = t217;

    // 0x181001fe3: sub r11, r15
    r11 = t218;

    // 0x181001fe6: add r14, r15
    r14 = t219;

    // 0x181001fe9: mov rdi, r8
    rdi = v6590;

    // 0x181001fec: imul r13, r8
    r13 = t220;

    // 0x181001ff0: sub r11, r13
    r11 = t221;

    // 0x181001ff3: add r14, r13
    r14 = t222;

    // 0x181001ff6: mov r13, qword ptr [rbp - 8]
    r13 = v6351;

    // 0x181001ffa: imul r11, r13
    r11 = v7246;

    // 0x181001ffe: add r14, r11
    r14 = t223;

    // 0x181002009: mov rcx, qword ptr [rbp - 0x118]
    rcx = v3239;

    // 0x181002010: sub rcx, qword ptr [rbp - 0x98]
    rcx = t224;

    // 0x181002021: add rax, rcx
    rax = t225;

    // 0x181002029: add rax, qword ptr [rbp - 0x28]
    rax = v6537;

    // 0x181002035: mov r11, qword ptr [rbp - 0x60]
    r11 = v3278;

    // 0x181002039: sub r9, r11
    r9 = v7124;

    // 0x18100203c: mov r14, rdx
    r14 = v7048;

    // 0x18100203f: imul rdx, r9
    rdx = v7332;

    // 0x181002054: mov r8, rax
    r8 = v7352;

    // 0x181002057: mov r12, qword ptr [rbp - 0x20]
    r12 = v4888;

    // 0x18100205b: imul r8, r12
    r8 = t226;

    // 0x18100205f: lea rcx, [rdx + r11]
    rcx = v7342;

    // 0x181002063: add rdx, r8
    rdx = t227;

    // 0x181002066: sub r9, rdx
    r9 = t228;

    // 0x181002069: mov rsi, qword ptr [rbp - 0x88]
    rsi = v3252;

    // 0x181002070: sub rsi, rdx
    rsi = t229;

    // 0x181002073: neg rdx
    rdx = t229;

    // 0x181002076: imul rdx, r10
    rdx = v7396;

    // 0x18100207a: add r8, rdx
    r8 = t230;

    // 0x18100207d: add rcx, r8
    rcx = t231;

    // 0x181002080: sub rax, r8
    rax = t232;

    // 0x181002083: sub rsi, r11
    rsi = v7388;

    // 0x181002086: sub r9, rdx
    r9 = t233;

    // 0x18100208c: mov r15, rbx
    r15 = v7210;

    // 0x18100208f: imul r9, rbx
    r9 = v7440;

    // 0x181002093: add rcx, r9
    rcx = t234;

    // 0x181002096: sub rax, r9
    rax = t235;

    // 0x181002099: sub rsi, r9
    rsi = t236;

    // 0x18100209c: imul rax, rdi
    rax = t237;

    // 0x1810020a0: add rcx, rax
    rcx = t238;

    // 0x1810020a3: sub rsi, rax
    rsi = t239;

    // 0x1810020a6: imul rsi, r13
    rsi = v7498;

    // 0x1810020aa: add rsi, rcx
    rsi = t240;

    // 0x1810020ad: mov rbx, qword ptr [rbp - 0x90]
    rbx = v2673;

    // 0x1810020bb: mov rcx, r14
    rcx = v7340;

    // 0x1810020be: mov r11, qword ptr [rbp - 0x120]
    r11 = v3265;

    // 0x1810020e5: add rcx, r11
    rcx = v7533;

    // 0x1810020fa: add rdx, rax
    rdx = v7541;

    // 0x1810020fd: mov rsi, rdx
    rsi = v7569;

    // 0x181002100: mov r13, r12
    r13 = v7362;

    // 0x181002107: add rcx, rsi
    rcx = v7581;

    // 0x18100210a: sub rax, rsi
    rax = v7541;

    // 0x18100210d: mov r8, r10
    r8 = v6938;

    // 0x181002114: add r11, rax
    r11 = v7593;

    // 0x181002117: sub r11, r8
    r11 = v7607;

    // 0x181002122: add r8, rsi
    r8 = v7581;

    // 0x181002125: sub rdx, r8
    rdx = v7569;

    // 0x181002128: sub rdx, r11
    rdx = v7637;

    // 0x18100212b: add rcx, r9
    rcx = v7627;

    // 0x18100212e: sub rax, r9
    rax = v7593;

    // 0x181002131: mov r11, rdi
    r11 = v7240;

    // 0x181002138: add rcx, rdx
    rcx = v7671;

    // 0x18100213b: sub rax, rdx
    rax = v7661;

    // 0x181002143: add rax, rcx
    rax = v7675;

    // 0x181002146: mov r12, rbx
    r12 = v7518;

    // 0x18100215e: mov rax, r14
    rax = v7340;

    // 0x181002161: imul rax, rcx
    rax = v7718;

    // 0x181002165: mov rsi, qword ptr [rbp - 0xf0]
    rsi = v5180;

    // 0x18100216c: sub rsi, rax
    rsi = t241;

    // 0x181002179: add rdx, rsi
    rdx = t242;

    // 0x18100217c: mov r8, rdx
    r8 = v7744;

    // 0x18100217f: imul r8, r13
    r8 = t243;

    // 0x181002183: lea rsi, [rax + r8]
    rsi = t244;

    // 0x181002187: sub rcx, rsi
    rcx = t245;

    // 0x18100218a: mov rdi, qword ptr [rbp - 0xb8]
    rdi = v6070;

    // 0x181002191: sub rdi, rsi
    rdi = t246;

    // 0x181002194: neg rsi
    rsi = t247;

    // 0x181002197: imul rsi, r10
    rsi = v7778;

    // 0x18100219b: sub rcx, rsi
    rcx = t248;

    // 0x18100219e: add r8, rsi
    r8 = t249;

    // 0x1810021a1: sub rdi, rsi
    rdi = t250;

    // 0x1810021a4: imul rcx, r15
    rcx = v7790;

    // 0x1810021a8: sub rdx, r8
    rdx = t251;

    // 0x1810021ab: sub rdx, rcx
    rdx = t252;

    // 0x1810021ae: imul rdx, r11
    rdx = t253;

    // 0x1810021b2: sub rdi, rcx
    rdi = t254;

    // 0x1810021b5: sub rdi, rdx
    rdi = t255;

    // 0x1810021c2: add r9, rdi
    r9 = t256;

    // 0x1810021cc: add rax, r8
    rax = t257;

    // 0x1810021cf: add rax, rcx
    rax = t258;

    // 0x1810021d2: add rax, rdx
    rax = t259;

    // 0x1810021df: add rcx, rax
    rcx = t260;

    // 0x1810021ec: mov rdx, r14
    rdx = v7340;

    // 0x1810021ef: imul rsi, r14
    rsi = v7906;

    // 0x1810021f3: mov rbx, qword ptr [rbp - 0xc8]
    rbx = v6052;

    // 0x1810021fe: add rcx, r9
    rcx = v7898;

    // 0x181002213: imul rdx, rcx
    rdx = v7939;

    // 0x18100222c: imul rax, r13
    rax = t261;

    // 0x181002230: sub rsi, rax
    rsi = t262;

    // 0x181002233: imul r10, rsi
    r10 = v7961;

    // 0x181002237: sub rsi, r10
    rsi = t263;

    // 0x18100223a: add rcx, rsi
    rcx = t264;

    // 0x18100223d: imul rcx, r15
    rcx = v7981;

    // 0x181002241: sub rsi, rcx
    rsi = t265;

    // 0x181002244: add r8, rsi
    r8 = t266;

    // 0x181002247: imul r8, r11
    r8 = t267;

    // 0x18100224b: sub rsi, r8
    rsi = t268;

    // 0x181002258: add rdi, rsi
    rdi = t269;

    // 0x18100225b: imul rdi, qword ptr [rbp - 0x38]
    rdi = v8023;

    // 0x181002260: sub rsi, rdi
    rsi = t270;

    // 0x18100226d: add r9, rsi
    r9 = t271;

    // 0x181002274: add rax, rdx
    rax = t272;

    // 0x181002277: add rax, r10
    rax = t273;

    // 0x18100227a: add rax, rcx
    rax = t274;

    // 0x18100227d: add rax, r8
    rax = t275;

    // 0x181002280: add rax, rdi
    rax = t276;

    // 0x181002283: add rax, r9
    rax = v8089;

    // 0x181002286: add rax, qword ptr [rbp - 0x18]
    rax = t277;

    // 0x181002294: add rcx, rax
    rcx = t278;

    // 0x18100229e: pop rbp
    rbp = v2057;

    // 0x1803bf04b: mov rsp, r12
    rsp = v7703;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v6384;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v6901;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v6651;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = v6851;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v7004;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v7268;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v7311;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = 0x600000000400;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v2058;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v2053;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v7510;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = v7695;

    // 0x1801987f6: mov rdi, rcx
    rdi = v8163;

    // 0x180198803: mov r8, rcx
    r8 = v8163;

    // 0x180198806: imul r8, rax
    r8 = t279;

    // 0x18019880a: mov r14, r8
    r14 = v8301;

    // 0x18019880d: shr r14, 0x20
    r14 = t280;

    // 0x180198811: mov rcx, r8
    rcx = v8301;

    // 0x180198814: shr rcx, 0x3c
    rcx = t281;

    // 0x180198818: shr r14, cl
    r14 = t282;

    // 0x18019881b: mov rsi, rdx
    rsi = v8165;

    // 0x18019881e: xor r14, r8
    r14 = t283;

    // 0x180198821: imul r14, rax
    r14 = t284;

    // 0x180198825: xor r14, rdi
    r14 = t285;

    // 0x180198832: imul rax, r14
    rax = t286;

    // 0x18019883d: neg rax
    rax = t287;

    // 0x180198840: mov rcx, qword ptr [rcx + rax]
    rcx = 0x0;

    // 0x18019884e: imul rax, r14
    rax = t288;

    // 0x180198859: neg rax
    rax = t289;

    // 0x18019885c: mov rbx, qword ptr [rdx + rax]
    rbx = 0x0;

    // 0x18019886a: imul rax, r14
    rax = t290;

    // 0x180198875: neg rax
    rax = t291;

    // 0x180198878: mov rdx, qword ptr [rdx + rax]
    rdx = 0x0;

    // 0x180198886: imul rax, r14
    rax = t292;

    // 0x180198894: xor r8, rdi
    r8 = t293;

    // 0x180198897: xor r8, rax
    r8 = t294;

    // 0x1801988a4: imul rax, r14
    rax = t295;

    // 0x1801988af: sub r9, rax
    r9 = t296;

    // 0x1801988b2: call r9
    rsp = 0x7fff001fefa8;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t297;
    *(uint8_t*)0x7fff001fee4e = t298;
    *(uint8_t*)0x7fff001fee4d = t299;
    *(uint8_t*)0x7fff001fee4c = t300;
    *(uint8_t*)0x7fff001fee4b = t301;
    *(uint8_t*)0x7fff001fee4a = t302;
    *(uint8_t*)0x7fff001fee49 = t303;
    *(uint64_t*)0x7fff001fee48 = v2059;

    // 0x18039013e: mov qword ptr [rsp + 0x20], rax
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x0;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x0;
    *(uint64_t*)0x7fff001fee50 = v2109;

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
    *(uint8_t*)0x7fff001fee7f = t304;
    *(uint8_t*)0x7fff001fee7e = t305;
    *(uint8_t*)0x7fff001fee7d = t306;
    *(uint8_t*)0x7fff001fee7c = t307;
    *(uint8_t*)0x7fff001fee7b = t308;
    *(uint8_t*)0x7fff001fee7a = t309;
    *(uint8_t*)0x7fff001fee79 = t310;
    *(uint64_t*)0x7fff001fee78 = v2050;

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
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t311;
    *(uint8_t*)0x7fff001fee26 = t312;
    *(uint8_t*)0x7fff001fee25 = t313;
    *(uint8_t*)0x7fff001fee24 = t314;
    *(uint8_t*)0x7fff001fee23 = t315;
    *(uint8_t*)0x7fff001fee22 = t316;
    *(uint8_t*)0x7fff001fee21 = t317;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x180390259: mov qword ptr [rsp + 0x70], rbx
    *(uint8_t*)0x7fff001fee97 = 0x0;
    *(uint8_t*)0x7fff001fee96 = 0x0;
    *(uint8_t*)0x7fff001fee95 = 0x0;
    *(uint8_t*)0x7fff001fee94 = 0x1;
    *(uint8_t*)0x7fff001fee93 = 0x7f;
    *(uint8_t*)0x7fff001fee92 = 0xff;
    *(uint8_t*)0x7fff001fee91 = 0xb6;
    *(uint64_t*)0x7fff001fee90 = v2234;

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
    *(uint8_t*)0x7fff001feebf = t318;
    *(uint8_t*)0x7fff001feebe = t319;
    *(uint8_t*)0x7fff001feebd = t320;
    *(uint8_t*)0x7fff001feebc = t321;
    *(uint8_t*)0x7fff001feebb = t322;
    *(uint8_t*)0x7fff001feeba = t323;
    *(uint8_t*)0x7fff001feeb9 = t324;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t325;
    *(uint8_t*)0x7fff001feec6 = t326;
    *(uint8_t*)0x7fff001feec5 = t327;
    *(uint8_t*)0x7fff001feec4 = t328;
    *(uint8_t*)0x7fff001feec3 = t329;
    *(uint8_t*)0x7fff001feec2 = t330;
    *(uint8_t*)0x7fff001feec1 = t331;
    *(uint64_t*)0x7fff001feec0 = v2049;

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
    *(uint8_t*)0x7fff001feee7 = t332;
    *(uint8_t*)0x7fff001feee6 = t333;
    *(uint8_t*)0x7fff001feee5 = t334;
    *(uint8_t*)0x7fff001feee4 = t335;
    *(uint8_t*)0x7fff001feee3 = t336;
    *(uint8_t*)0x7fff001feee2 = t337;
    *(uint8_t*)0x7fff001feee1 = t338;
    *(uint64_t*)0x7fff001feee0 = v2055;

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
    *(uint8_t*)0x7fff001feeff = t339;
    *(uint8_t*)0x7fff001feefe = t340;
    *(uint8_t*)0x7fff001feefd = t341;
    *(uint8_t*)0x7fff001feefc = t342;
    *(uint8_t*)0x7fff001feefb = t343;
    *(uint8_t*)0x7fff001feefa = t344;
    *(uint8_t*)0x7fff001feef9 = t345;
    *(uint64_t*)0x7fff001feef8 = v2054;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v2250;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x7f;
    *(uint8_t*)0x7fff001fef04 = 0xff;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x1f;
    *(uint8_t*)0x7fff001fef01 = 0xf0;
    *(uint64_t*)0x7fff001fef00 = v2398;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t346;
    *(uint8_t*)0x7fff001fef0e = t347;
    *(uint8_t*)0x7fff001fef0d = t348;
    *(uint8_t*)0x7fff001fef0c = t349;
    *(uint8_t*)0x7fff001fef0b = t350;
    *(uint8_t*)0x7fff001fef0a = t351;
    *(uint8_t*)0x7fff001fef09 = t352;
    *(uint64_t*)0x7fff001fef08 = v2051;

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
    *(uint8_t*)0x7fff001fef37 = t353;
    *(uint8_t*)0x7fff001fef36 = t354;
    *(uint8_t*)0x7fff001fef35 = t355;
    *(uint8_t*)0x7fff001fef34 = t356;
    *(uint8_t*)0x7fff001fef33 = t357;
    *(uint8_t*)0x7fff001fef32 = t358;
    *(uint8_t*)0x7fff001fef31 = t359;
    *(uint64_t*)0x7fff001fef30 = v2247;

    // 0x1803901d6: mov qword ptr [rsp + 0x100], r12
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x60;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x4;
    *(uint64_t*)0x7fff001fef38 = 0x600000000400;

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
    *(uint8_t*)0x7fff001fef67 = t360;
    *(uint8_t*)0x7fff001fef66 = t361;
    *(uint8_t*)0x7fff001fef65 = t362;
    *(uint8_t*)0x7fff001fef64 = t363;
    *(uint8_t*)0x7fff001fef63 = t364;
    *(uint8_t*)0x7fff001fef62 = t365;
    *(uint8_t*)0x7fff001fef61 = t366;
    *(uint64_t*)0x7fff001fef60 = v2058;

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
    *(uint8_t*)0x7fff001fef7f = t367;
    *(uint8_t*)0x7fff001fef7e = t368;
    *(uint8_t*)0x7fff001fef7d = t369;
    *(uint8_t*)0x7fff001fef7c = t370;
    *(uint8_t*)0x7fff001fef7b = t371;
    *(uint8_t*)0x7fff001fef7a = t372;
    *(uint8_t*)0x7fff001fef79 = t373;
    *(uint64_t*)0x7fff001fef78 = v2053;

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
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t374;
    *(uint8_t*)0x7fff001fefbe = t375;
    *(uint8_t*)0x7fff001fefbd = t376;
    *(uint8_t*)0x7fff001fefbc = t377;
    *(uint8_t*)0x7fff001fefbb = t378;
    *(uint8_t*)0x7fff001fefba = t379;
    *(uint8_t*)0x7fff001fefb9 = t380;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint8_t*)0x7fff001fefc8 = 0x0;
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803fe9af: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x18131b9c3: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x18131b9d4: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x18100123f: push rbp
    *(uint8_t*)0x7fff001fee37 = t374;
    *(uint8_t*)0x7fff001fee36 = t375;
    *(uint8_t*)0x7fff001fee35 = t376;
    *(uint8_t*)0x7fff001fee34 = t377;
    *(uint8_t*)0x7fff001fee33 = t378;
    *(uint8_t*)0x7fff001fee32 = t379;
    *(uint8_t*)0x7fff001fee31 = t380;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x18100125d: mov eax, ecx
    *(bytes<0>*)<sym> = t381;

    // 0x18100125f: and eax, r11d
    *(bytes<0>*)<sym> = t382;

    // 0x181001264: mov dword ptr [rbp - 0x10], eax
    *(uint8_t*)0x7fff001fee23 = t383;
    *(uint8_t*)0x7fff001fee22 = t384;
    *(uint8_t*)0x7fff001fee21 = t385;
    *(uint32_t*)0x7fff001fee20 = v2801;

    // 0x181001267: lea eax, [rcx + 0x38]
    *(bytes<0>*)<sym> = t386;

    // 0x18100126a: and eax, r11d
    *(bytes<0>*)<sym> = t387;

    // 0x181001277: mov r13d, r15d
    *(bytes<0>*)<sym> = t388;

    // 0x18100127a: and r13d, r11d
    *(bytes<0>*)<sym> = t389;

    // 0x18100127f: cmp eax, 0x38
    *(bytes<0>*)<sym> = t390;

    // 0x181001285: lea esi, [rcx + r15]
    *(bytes<0>*)<sym> = t391;

    // 0x181001299: mov qword ptr [rbp - 0x28], r9
    *(uint8_t*)0x7fff001fee0f = t392;
    *(uint8_t*)0x7fff001fee0e = t393;
    *(uint8_t*)0x7fff001fee0d = t394;
    *(uint8_t*)0x7fff001fee0c = t395;
    *(uint8_t*)0x7fff001fee0b = t396;
    *(uint8_t*)0x7fff001fee0a = t397;
    *(uint8_t*)0x7fff001fee09 = t398;
    *(uint64_t*)0x7fff001fee08 = v2831;

    // 0x1810012a1: test esi, 0x3fffffff
    *(bytes<0>*)<sym> = t399;

    // 0x1810012af: movzx ecx, cl
    *(bytes<0>*)<sym> = t400;
    *(bytes<0>*)<sym> = t401;

    // 0x1810012d0: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x17ed6ef46fd7a041;

    // 0x1810012e4: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x17ed6ef46fd7a042;

    // 0x181001309: mov qword ptr [rbp - 0x58], r8
    *(uint8_t*)0x7fff001feddf = 0xb2;
    *(uint8_t*)0x7fff001fedde = 0x8e;
    *(uint8_t*)0x7fff001feddd = 0x62;
    *(uint8_t*)0x7fff001feddc = 0x6f;
    *(uint8_t*)0x7fff001feddb = 0x90;
    *(uint8_t*)0x7fff001fedda = 0x14;
    *(uint8_t*)0x7fff001fedd9 = 0x3e;
    *(uint64_t*)0x7fff001fedd8 = v2794;

    // 0x181001315: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = t402;
    *(uint8_t*)0x7fff001fed9e = t403;
    *(uint8_t*)0x7fff001fed9d = t404;
    *(uint8_t*)0x7fff001fed9c = t405;
    *(uint8_t*)0x7fff001fed9b = t406;
    *(uint8_t*)0x7fff001fed9a = t407;
    *(uint8_t*)0x7fff001fed99 = t408;
    *(uint64_t*)0x7fff001fed98 = v3031;

    // 0x18100131c: lea ecx, [rdx + 0x40]
    *(bytes<0>*)<sym> = t409;

    // 0x18100131f: and ecx, r11d
    *(bytes<0>*)<sym> = t410;

    // 0x181001322: cmp ecx, edi
    *(bytes<0>*)<sym> = t411;

    // 0x181001324: mov r8d, r15d
    *(bytes<0>*)<sym> = t388;

    // 0x181001327: adc r8d, 0
    *(bytes<0>*)<sym> = t412;

    // 0x181001335: and ebx, r11d
    *(bytes<0>*)<sym> = t413;

    // 0x18100133b: mov dword ptr [rbp - 0x20], r13d
    *(uint8_t*)0x7fff001fee13 = t414;
    *(uint8_t*)0x7fff001fee12 = t415;
    *(uint8_t*)0x7fff001fee11 = t416;
    *(uint32_t*)0x7fff001fee10 = v2843;

    // 0x18100133f: cmp ebx, r13d
    *(bytes<0>*)<sym> = t417;

    // 0x181001342: mov ebx, r10d
    *(bytes<0>*)<sym> = t418;

    // 0x18100134c: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed97 = 0xd7;
    *(uint8_t*)0x7fff001fed96 = 0x31;
    *(uint8_t*)0x7fff001fed95 = 0xa3;
    *(uint8_t*)0x7fff001fed94 = 0x19;
    *(uint8_t*)0x7fff001fed93 = 0xc2;
    *(uint8_t*)0x7fff001fed92 = 0x41;
    *(uint8_t*)0x7fff001fed91 = 0xe9;
    *(uint64_t*)0x7fff001fed90 = v3133;

    // 0x181001358: mov qword ptr [rbp - 0xf8], rdx
    *(uint8_t*)0x7fff001fed3f = t419;
    *(uint8_t*)0x7fff001fed3e = t420;
    *(uint8_t*)0x7fff001fed3d = t421;
    *(uint8_t*)0x7fff001fed3c = t422;
    *(uint8_t*)0x7fff001fed3b = t423;
    *(uint8_t*)0x7fff001fed3a = t424;
    *(uint8_t*)0x7fff001fed39 = t425;
    *(uint64_t*)0x7fff001fed38 = v3146;

    // 0x181001364: mov qword ptr [rbp - 0x128], rdx
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x1;
    *(uint8_t*)0x7fff001fed0b = 0x7f;
    *(uint8_t*)0x7fff001fed0a = 0xff;
    *(uint8_t*)0x7fff001fed09 = 0xb6;
    *(uint64_t*)0x7fff001fed08 = v3159;

    // 0x181001370: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fedcf = t426;
    *(uint8_t*)0x7fff001fedce = t427;
    *(uint8_t*)0x7fff001fedcd = t428;
    *(uint8_t*)0x7fff001fedcc = t429;
    *(uint8_t*)0x7fff001fedcb = t430;
    *(uint8_t*)0x7fff001fedca = t431;
    *(uint8_t*)0x7fff001fedc9 = t432;
    *(uint64_t*)0x7fff001fedc8 = v3172;

    // 0x18100137c: mov qword ptr [rbp - 0x100], rdx
    *(uint8_t*)0x7fff001fed37 = t433;
    *(uint8_t*)0x7fff001fed36 = t434;
    *(uint8_t*)0x7fff001fed35 = t435;
    *(uint8_t*)0x7fff001fed34 = t436;
    *(uint8_t*)0x7fff001fed33 = t437;
    *(uint8_t*)0x7fff001fed32 = t438;
    *(uint8_t*)0x7fff001fed31 = t439;
    *(uint64_t*)0x7fff001fed30 = v3185;

    // 0x18100138b: mov qword ptr [rbp - 0x108], rdx
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v3198;

    // 0x18100139a: mov qword ptr [rbp - 0x110], rdx
    *(uint8_t*)0x7fff001fed27 = t440;
    *(uint8_t*)0x7fff001fed26 = t441;
    *(uint8_t*)0x7fff001fed25 = t442;
    *(uint8_t*)0x7fff001fed24 = t443;
    *(uint8_t*)0x7fff001fed23 = t444;
    *(uint8_t*)0x7fff001fed22 = t445;
    *(uint8_t*)0x7fff001fed21 = t446;
    *(uint64_t*)0x7fff001fed20 = v3211;

    // 0x1810013b1: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fedb7 = t447;
    *(uint8_t*)0x7fff001fedb6 = t448;
    *(uint8_t*)0x7fff001fedb5 = t449;
    *(uint8_t*)0x7fff001fedb4 = t450;
    *(uint8_t*)0x7fff001fedb3 = t451;
    *(uint8_t*)0x7fff001fedb2 = t452;
    *(uint8_t*)0x7fff001fedb1 = t453;
    *(uint64_t*)0x7fff001fedb0 = v3226;

    // 0x1810013bd: mov qword ptr [rbp - 0x118], rdx
    *(uint8_t*)0x7fff001fed1f = t454;
    *(uint8_t*)0x7fff001fed1e = t455;
    *(uint8_t*)0x7fff001fed1d = t456;
    *(uint8_t*)0x7fff001fed1c = t457;
    *(uint8_t*)0x7fff001fed1b = t458;
    *(uint8_t*)0x7fff001fed1a = t459;
    *(uint8_t*)0x7fff001fed19 = t460;
    *(uint64_t*)0x7fff001fed18 = v3239;

    // 0x1810013cc: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v3252;

    // 0x1810013db: mov qword ptr [rbp - 0x120], rdx
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v3265;

    // 0x1810013e6: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v3278;

    // 0x1810013ea: movzx eax, bl
    *(bytes<0>*)<sym> = t461;
    *(bytes<0>*)<sym> = t462;

    // 0x18100140b: mov qword ptr [rbp - 8], r14
    *(uint64_t*)0x7fff001fee28 = v3007;

    // 0x181001417: mov qword ptr [rbp - 0x90], r12
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x7f;
    *(uint8_t*)0x7fff001feda4 = 0xff;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x1f;
    *(uint8_t*)0x7fff001feda1 = 0xee;
    *(uint64_t*)0x7fff001feda0 = v2673;

    // 0x18100142e: mov qword ptr [rbp - 0x38], r8
    *(uint64_t*)0x7fff001fedf8 = v3224;

    // 0x181001435: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v3380;

    // 0x181001457: lea r9d, [rax + 0x28]
    *(bytes<0>*)<sym> = t463;

    // 0x18100145b: and r9d, r11d
    *(bytes<0>*)<sym> = t464;

    // 0x18100145e: cmp r9d, dword ptr [rbp - 0x10]
    *(bytes<0>*)<sym> = t465;

    // 0x181001462: mov eax, r15d
    *(bytes<0>*)<sym> = t388;

    // 0x181001465: adc eax, 0
    *(bytes<0>*)<sym> = t466;

    // 0x181001471: and ecx, r11d
    *(bytes<0>*)<sym> = t467;

    // 0x181001474: cmp ecx, edi
    *(bytes<0>*)<sym> = t468;

    // 0x181001476: mov eax, r10d
    *(bytes<0>*)<sym> = t418;

    // 0x18100147e: movzx eax, al
    *(bytes<0>*)<sym> = t469;
    *(bytes<0>*)<sym> = t470;

    // 0x1810015af: cmp r14d, edx
    *(bytes<0>*)<sym> = 0x10;

    // 0x1810015ba: test ecx, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1810015cb: cmp eax, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1810015f2: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v4057;

    // 0x18100160d: lea edx, [rax + 0x48]
    *(bytes<0>*)<sym> = t471;

    // 0x181001610: and edx, r11d
    *(bytes<0>*)<sym> = t472;

    // 0x181001613: cmp edx, dword ptr [rbp - 0x10]
    *(bytes<0>*)<sym> = t473;

    // 0x181001616: adc r15d, 0
    *(bytes<0>*)<sym> = t474;

    // 0x18100161a: and r11d, r15d
    *(bytes<0>*)<sym> = t475;

    // 0x181001624: cmp r11d, dword ptr [rbp - 0x20]
    *(bytes<0>*)<sym> = t476;

    // 0x181001639: movzx esi, dil
    *(bytes<0>*)<sym> = t477;
    *(bytes<0>*)<sym> = t478;

    // 0x1810016bd: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v4321;

    // 0x181001703: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x181001714: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v4425;

    // 0x181001720: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v4440;

    // 0x181001728: mov qword ptr [rbp - 0x40], r13
    *(uint64_t*)0x7fff001fedf0 = v4453;

    // 0x181001755: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v4506;

    // 0x1810017e9: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = t479;
    *(uint8_t*)0x7fff001fed56 = t480;
    *(uint8_t*)0x7fff001fed55 = t481;
    *(uint8_t*)0x7fff001fed54 = t482;
    *(uint8_t*)0x7fff001fed53 = t483;
    *(uint8_t*)0x7fff001fed52 = t484;
    *(uint8_t*)0x7fff001fed51 = t485;
    *(uint64_t*)0x7fff001fed50 = v4668;

    // 0x18100182c: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = t486;
    *(uint8_t*)0x7fff001fed4e = t487;
    *(uint8_t*)0x7fff001fed4d = t488;
    *(uint8_t*)0x7fff001fed4c = t489;
    *(uint8_t*)0x7fff001fed4b = t490;
    *(uint8_t*)0x7fff001fed4a = t491;
    *(uint8_t*)0x7fff001fed49 = t492;
    *(uint64_t*)0x7fff001fed48 = v4748;

    // 0x18100187a: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = t493;
    *(uint8_t*)0x7fff001fed5e = t494;
    *(uint8_t*)0x7fff001fed5d = t495;
    *(uint8_t*)0x7fff001fed5c = t496;
    *(uint8_t*)0x7fff001fed5b = t497;
    *(uint8_t*)0x7fff001fed5a = t498;
    *(uint8_t*)0x7fff001fed59 = t499;
    *(uint64_t*)0x7fff001fed58 = v4844;

    // 0x181001889: and eax, ebx
    *(bytes<0>*)<sym> = t500;

    // 0x181001903: mov dword ptr [rdx + rcx], eax
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint8_t*)0x7fff001fedc0 = 0x0;
    *(uint32_t*)0x7fff001fedc0 = 0x0;

    // 0x181001936: mov qword ptr [rbp - 0x40], rdi
    *(uint8_t*)0x7fff001fedf7 = 0xdd;
    *(uint8_t*)0x7fff001fedf6 = 0x37;
    *(uint8_t*)0x7fff001fedf5 = 0x8d;
    *(uint8_t*)0x7fff001fedf4 = 0x8;
    *(uint8_t*)0x7fff001fedf3 = 0xff;
    *(uint8_t*)0x7fff001fedf2 = 0x45;
    *(uint8_t*)0x7fff001fedf1 = 0x15;
    *(uint64_t*)0x7fff001fedf0 = v5076;

    // 0x181001985: mov qword ptr [rbp - 0xf0], r9
    *(uint8_t*)0x7fff001fed47 = t501;
    *(uint8_t*)0x7fff001fed46 = t502;
    *(uint8_t*)0x7fff001fed45 = t503;
    *(uint8_t*)0x7fff001fed44 = t504;
    *(uint8_t*)0x7fff001fed43 = t505;
    *(uint8_t*)0x7fff001fed42 = t506;
    *(uint8_t*)0x7fff001fed41 = t507;
    *(uint64_t*)0x7fff001fed40 = v5180;

    // 0x181001992: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5162;

    // 0x181001a97: mov qword ptr [rbp - 0x20], rbx
    *(uint8_t*)0x7fff001fee17 = t508;
    *(uint8_t*)0x7fff001fee16 = t509;
    *(uint8_t*)0x7fff001fee15 = t510;
    *(uint8_t*)0x7fff001fee14 = t511;
    *(uint8_t*)0x7fff001fee13 = t512;
    *(uint8_t*)0x7fff001fee12 = t513;
    *(uint8_t*)0x7fff001fee11 = t514;
    *(uint64_t*)0x7fff001fee10 = v4888;

    // 0x181001acd: mov qword ptr [rbp - 0x30], rdi
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v5577;

    // 0x181001add: and edx, ecx
    *(bytes<0>*)<sym> = t515;

    // 0x181001adf: mov qword ptr [rbp - 0xc0], rdx
    *(uint8_t*)0x7fff001fed77 = t516;
    *(uint8_t*)0x7fff001fed76 = t517;
    *(uint8_t*)0x7fff001fed75 = t518;
    *(uint8_t*)0x7fff001fed74 = t519;
    *(uint8_t*)0x7fff001fed73 = t520;
    *(uint8_t*)0x7fff001fed72 = t521;
    *(uint8_t*)0x7fff001fed71 = t522;
    *(uint64_t*)0x7fff001fed70 = v5618;

    // 0x181001ae9: mov qword ptr [rbp - 0xb0], r15
    *(uint8_t*)0x7fff001fed87 = t523;
    *(uint8_t*)0x7fff001fed86 = t524;
    *(uint8_t*)0x7fff001fed85 = t525;
    *(uint8_t*)0x7fff001fed84 = t526;
    *(uint8_t*)0x7fff001fed83 = t527;
    *(uint8_t*)0x7fff001fed82 = t528;
    *(uint8_t*)0x7fff001fed81 = t529;
    *(uint64_t*)0x7fff001fed80 = v5611;

    // 0x181001af8: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t530;
    *(uint8_t*)0x7fff001fee1e = t531;
    *(uint8_t*)0x7fff001fee1d = t532;
    *(uint8_t*)0x7fff001fee1c = t533;
    *(uint8_t*)0x7fff001fee1b = t534;
    *(uint8_t*)0x7fff001fee1a = t535;
    *(uint8_t*)0x7fff001fee19 = t536;
    *(uint64_t*)0x7fff001fee18 = v5659;

    // 0x181001bcc: mov qword ptr [rbp - 0x38], rdi
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v5898;

    // 0x181001c19: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x7fb685b58fcfca70;

    // 0x181001c59: mov qword ptr [rbp - 0xb8], rdx
    *(uint8_t*)0x7fff001fed7f = 0x33;
    *(uint8_t*)0x7fff001fed7e = 0xf0;
    *(uint8_t*)0x7fff001fed7d = 0xe3;
    *(uint8_t*)0x7fff001fed7c = 0x8;
    *(uint8_t*)0x7fff001fed7b = 0xd1;
    *(uint8_t*)0x7fff001fed7a = 0x95;
    *(uint8_t*)0x7fff001fed79 = 0xb3;
    *(uint64_t*)0x7fff001fed78 = v6070;

    // 0x181001ca8: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t537;
    *(uint8_t*)0x7fff001fee1e = t538;
    *(uint8_t*)0x7fff001fee1d = t539;
    *(uint8_t*)0x7fff001fee1c = t540;
    *(uint8_t*)0x7fff001fee1b = t541;
    *(uint8_t*)0x7fff001fee1a = t542;
    *(uint8_t*)0x7fff001fee19 = t543;
    *(uint64_t*)0x7fff001fee18 = v6186;

    // 0x181001d43: mov qword ptr [rbp - 8], rsi
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v6351;

    // 0x181001d77: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v6424;

    // 0x181001d7b: mov qword ptr [rbp - 0xc8], r12
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v6052;

    // 0x181001d8c: mov qword ptr [rbp - 0x68], rsi
    *(uint8_t*)0x7fff001fedcf = t544;
    *(uint8_t*)0x7fff001fedce = t545;
    *(uint8_t*)0x7fff001fedcd = t546;
    *(uint8_t*)0x7fff001fedcc = t547;
    *(uint8_t*)0x7fff001fedcb = t548;
    *(uint8_t*)0x7fff001fedca = t549;
    *(uint8_t*)0x7fff001fedc9 = t550;
    *(uint64_t*)0x7fff001fedc8 = v6459;

    // 0x181001dd1: mov qword ptr [rbp - 0x28], rsi
    *(uint8_t*)0x7fff001fee0f = t551;
    *(uint8_t*)0x7fff001fee0e = t552;
    *(uint8_t*)0x7fff001fee0d = t553;
    *(uint8_t*)0x7fff001fee0c = t554;
    *(uint8_t*)0x7fff001fee0b = t555;
    *(uint8_t*)0x7fff001fee0a = t556;
    *(uint8_t*)0x7fff001fee09 = t557;
    *(uint64_t*)0x7fff001fee08 = v6537;

    // 0x181001ed6: mov qword ptr [r12], rax
    *(uint8_t*)0x7fff001fee47 = t558;
    *(uint8_t*)0x7fff001fee46 = t559;
    *(uint8_t*)0x7fff001fee45 = t560;
    *(uint8_t*)0x7fff001fee44 = t561;
    *(uint8_t*)0x7fff001fee43 = t562;
    *(uint8_t*)0x7fff001fee42 = t563;
    *(uint8_t*)0x7fff001fee41 = t564;
    *(uint64_t*)0x7fff001fee40 = v6877;

    // 0x181001eda: mov qword ptr [r12 + 0x38], r11
    *(uint8_t*)0x7fff001fee7f = t565;
    *(uint8_t*)0x7fff001fee7e = t566;
    *(uint8_t*)0x7fff001fee7d = t567;
    *(uint8_t*)0x7fff001fee7c = t568;
    *(uint8_t*)0x7fff001fee7b = t569;
    *(uint8_t*)0x7fff001fee7a = t570;
    *(uint8_t*)0x7fff001fee79 = t571;
    *(uint64_t*)0x7fff001fee78 = v6384;

    // 0x181001ee3: mov qword ptr [r12 + 0x78], rax
    *(uint8_t*)0x7fff001feebf = t572;
    *(uint8_t*)0x7fff001feebe = t573;
    *(uint8_t*)0x7fff001feebd = t574;
    *(uint8_t*)0x7fff001feebc = t575;
    *(uint8_t*)0x7fff001feebb = t576;
    *(uint8_t*)0x7fff001feeba = t577;
    *(uint8_t*)0x7fff001feeb9 = t578;
    *(uint64_t*)0x7fff001feeb8 = v6901;

    // 0x181001ee8: mov qword ptr [r12 + 0x80], r10
    *(uint8_t*)0x7fff001feec7 = t579;
    *(uint8_t*)0x7fff001feec6 = t580;
    *(uint8_t*)0x7fff001feec5 = t581;
    *(uint8_t*)0x7fff001feec4 = t582;
    *(uint8_t*)0x7fff001feec3 = t583;
    *(uint8_t*)0x7fff001feec2 = t584;
    *(uint8_t*)0x7fff001feec1 = t585;
    *(uint64_t*)0x7fff001feec0 = v6651;

    // 0x181001ef0: mov qword ptr [r12 + 0x88], r13
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint64_t*)0x7fff001feec8 = v6851;

    // 0x181001f0d: movzx eax, sil
    *(bytes<0>*)<sym> = t586;
    *(bytes<0>*)<sym> = t587;

    // 0x181001f11: movzx ecx, cl
    *(bytes<0>*)<sym> = t588;
    *(bytes<0>*)<sym> = t589;

    // 0x181001f14: and ecx, eax
    *(bytes<0>*)<sym> = t590;

    // 0x181001f3c: mov qword ptr [r12 + 0xa0], rcx
    *(uint8_t*)0x7fff001feee7 = t591;
    *(uint8_t*)0x7fff001feee6 = t592;
    *(uint8_t*)0x7fff001feee5 = t593;
    *(uint8_t*)0x7fff001feee4 = t594;
    *(uint8_t*)0x7fff001feee3 = t595;
    *(uint8_t*)0x7fff001feee2 = t596;
    *(uint8_t*)0x7fff001feee1 = t597;
    *(uint64_t*)0x7fff001feee0 = v7004;

    // 0x181002001: mov qword ptr [r12 + 0xc8], r14
    *(uint8_t*)0x7fff001fef0f = t598;
    *(uint8_t*)0x7fff001fef0e = t599;
    *(uint8_t*)0x7fff001fef0d = t600;
    *(uint8_t*)0x7fff001fef0c = t601;
    *(uint8_t*)0x7fff001fef0b = t602;
    *(uint8_t*)0x7fff001fef0a = t603;
    *(uint8_t*)0x7fff001fef09 = t604;
    *(uint64_t*)0x7fff001fef08 = v7268;

    // 0x18100202d: mov qword ptr [r12 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = t605;
    *(uint8_t*)0x7fff001fef36 = t606;
    *(uint8_t*)0x7fff001fef35 = t607;
    *(uint8_t*)0x7fff001fef34 = t608;
    *(uint8_t*)0x7fff001fef33 = t609;
    *(uint8_t*)0x7fff001fef32 = t610;
    *(uint8_t*)0x7fff001fef31 = t611;
    *(uint64_t*)0x7fff001fef30 = v7311;

    // 0x1810020b4: mov qword ptr [rbx + 0x170], rsi
    *(uint8_t*)0x7fff001fefb7 = t612;
    *(uint8_t*)0x7fff001fefb6 = t613;
    *(uint8_t*)0x7fff001fefb5 = t614;
    *(uint8_t*)0x7fff001fefb4 = t615;
    *(uint8_t*)0x7fff001fefb3 = t616;
    *(uint8_t*)0x7fff001fefb2 = t617;
    *(uint8_t*)0x7fff001fefb1 = t618;
    *(uint64_t*)0x7fff001fefb0 = v7510;

    // 0x181002149: mov qword ptr [rbx + 0x190], rax
    *(uint64_t*)0x7fff001fefd0 = v7695;

    // 0x181002201: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t619;
    *(uint8_t*)0x7fff001fefde = t620;
    *(uint8_t*)0x7fff001fefdd = t621;
    *(uint8_t*)0x7fff001fefdc = t622;
    *(uint8_t*)0x7fff001fefdb = t623;
    *(uint8_t*)0x7fff001fefda = t624;
    *(uint8_t*)0x7fff001fefd9 = t625;
    *(uint64_t*)0x7fff001fefd8 = v7920;

    // 0x1803bf04e: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3b;
    *(uint8_t*)0x7fff001fee39 = 0xf0;
    *(uint64_t*)0x7fff001fee38 = 0x1803bf053;

    // 0x1803bf05b: call 0x1801987eb
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3b;
    *(uint8_t*)0x7fff001feff9 = 0xf0;
    *(uint64_t*)0x7fff001feff8 = 0x1803bf060;

    // 0x1801987eb: push r15
    *(uint8_t*)0x7fff001feff7 = t626;
    *(uint8_t*)0x7fff001feff6 = t627;
    *(uint8_t*)0x7fff001feff5 = t628;
    *(uint8_t*)0x7fff001feff4 = t629;
    *(uint8_t*)0x7fff001feff3 = t630;
    *(uint8_t*)0x7fff001feff2 = t631;
    *(uint8_t*)0x7fff001feff1 = t632;
    *(uint64_t*)0x7fff001feff0 = v8171;

    // 0x1801987ed: push r14
    *(uint8_t*)0x7fff001fefef = t633;
    *(uint8_t*)0x7fff001fefee = t634;
    *(uint8_t*)0x7fff001fefed = t635;
    *(uint8_t*)0x7fff001fefec = t636;
    *(uint8_t*)0x7fff001fefeb = t637;
    *(uint8_t*)0x7fff001fefea = t638;
    *(uint8_t*)0x7fff001fefe9 = t639;
    *(uint64_t*)0x7fff001fefe8 = v8175;

    // 0x1801987ef: push rsi
    *(uint8_t*)0x7fff001fefe7 = t640;
    *(uint8_t*)0x7fff001fefe6 = t641;
    *(uint8_t*)0x7fff001fefe5 = t642;
    *(uint8_t*)0x7fff001fefe4 = t643;
    *(uint8_t*)0x7fff001fefe3 = t644;
    *(uint8_t*)0x7fff001fefe2 = t645;
    *(uint8_t*)0x7fff001fefe1 = t646;
    *(uint64_t*)0x7fff001fefe0 = v8191;

    // 0x1801987f0: push rdi
    *(uint8_t*)0x7fff001fefdf = t647;
    *(uint8_t*)0x7fff001fefde = t648;
    *(uint8_t*)0x7fff001fefdd = t649;
    *(uint8_t*)0x7fff001fefdc = t650;
    *(uint8_t*)0x7fff001fefdb = t651;
    *(uint8_t*)0x7fff001fefda = t652;
    *(uint8_t*)0x7fff001fefd9 = t653;
    *(uint64_t*)0x7fff001fefd8 = v8149;

    // 0x1801987f1: push rbx
    *(uint8_t*)0x7fff001fefd7 = t654;
    *(uint8_t*)0x7fff001fefd6 = t655;
    *(uint8_t*)0x7fff001fefd5 = t656;
    *(uint8_t*)0x7fff001fefd4 = t657;
    *(uint8_t*)0x7fff001fefd3 = t658;
    *(uint8_t*)0x7fff001fefd2 = t659;
    *(uint8_t*)0x7fff001fefd1 = t660;
    *(uint64_t*)0x7fff001fefd0 = v8183;

    // 0x1801988b2: call r9
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x80;
    *(uint8_t*)0x7fff001fefaa = 0x19;
    *(uint8_t*)0x7fff001fefa9 = 0x88;
    *(uint64_t*)0x7fff001fefa8 = 0x1801988b5;

    // 0x8d302f593a2b24d1: add byte ptr [rax], al
    *(uint8_t*)0x0 = t661;
    *(uint8_t*)0x0 = t661;

    // 0x8d302f593a2b24d3: add byte ptr [rax], al
    *(uint8_t*)0x0 = t662;
    *(uint8_t*)0x0 = t662;

    // 0x8d302f593a2b24d5: add byte ptr [rax], al
    *(uint8_t*)0x0 = t663;
    *(uint8_t*)0x0 = t663;

    // 0x8d302f593a2b24d7: add byte ptr [rax], al
    *(uint8_t*)0x0 = t664;
    *(uint8_t*)0x0 = t664;

    // 0x8d302f593a2b24d9: add byte ptr [rax], al
    *(uint8_t*)0x0 = t665;
    *(uint8_t*)0x0 = t665;

    // 0x8d302f593a2b24db: add byte ptr [rax], al
    *(uint8_t*)0x0 = t666;
    *(uint8_t*)0x0 = t666;

    // 0x8d302f593a2b24dd: add byte ptr [rax], al
    *(uint8_t*)0x0 = t667;
    *(uint8_t*)0x0 = t667;

    // 0x8d302f593a2b24df: add byte ptr [rax], al
    *(uint8_t*)0x0 = t668;
    *(uint8_t*)0x0 = t668;

    // 0x8d302f593a2b24e1: add byte ptr [rax], al
    *(uint8_t*)0x0 = t669;
    *(uint8_t*)0x0 = t669;

    // 0x8d302f593a2b24e3: add byte ptr [rax], al
    *(uint8_t*)0x0 = t670;
    *(uint8_t*)0x0 = t670;

    // 0x8d302f593a2b24e5: add byte ptr [rax], al
    *(uint8_t*)0x0 = t671;
    *(uint8_t*)0x0 = t671;

    // 0x8d302f593a2b24e7: add byte ptr [rax], al
    *(uint8_t*)0x0 = t672;
    *(uint8_t*)0x0 = t672;

    // 0x8d302f593a2b24e9: add byte ptr [rax], al
    *(uint8_t*)0x0 = t673;
    *(uint8_t*)0x0 = t673;

    // 0x8d302f593a2b24eb: add byte ptr [rax], al
    *(uint8_t*)0x0 = t674;
    *(uint8_t*)0x0 = t674;

    // 0x8d302f593a2b24ed: add byte ptr [rax], al
    *(uint8_t*)0x0 = t675;
    *(uint8_t*)0x0 = t675;

    // 0x8d302f593a2b24ef: add byte ptr [rax], al
    *(uint8_t*)0x0 = t676;
    *(uint8_t*)0x0 = t676;

    // 0x8d302f593a2b24f1: add byte ptr [rax], al
    *(uint8_t*)0x0 = t677;
    *(uint8_t*)0x0 = t677;

    // 0x8d302f593a2b24f3: add byte ptr [rax], al
    *(uint8_t*)0x0 = t678;
    *(uint8_t*)0x0 = t678;

    // 0x8d302f593a2b24f5: add byte ptr [rax], al
    *(uint8_t*)0x0 = t679;
    *(uint8_t*)0x0 = t679;

    // 0x8d302f593a2b24f7: add byte ptr [rax], al
    *(uint8_t*)0x0 = t680;
    *(uint8_t*)0x0 = t680;

    // 0x8d302f593a2b24f9: add byte ptr [rax], al
    *(uint8_t*)0x0 = t681;
    *(uint8_t*)0x0 = t681;

    // 0x8d302f593a2b24fb: add byte ptr [rax], al
    *(uint8_t*)0x0 = t682;
    *(uint8_t*)0x0 = t682;

    // 0x8d302f593a2b24fd: add byte ptr [rax], al
    *(uint8_t*)0x0 = t683;
    *(uint8_t*)0x0 = t683;

    // 0x8d302f593a2b24ff: add byte ptr [rax], al
    *(uint8_t*)0x0 = t684;
    *(uint8_t*)0x0 = t684;

    // 0x8d302f593a2b2501: add byte ptr [rax], al
    *(uint8_t*)0x0 = t685;
    *(uint8_t*)0x0 = t685;

    // 0x8d302f593a2b2503: add byte ptr [rax], al
    *(uint8_t*)0x0 = t686;
    *(uint8_t*)0x0 = t686;

    // 0x8d302f593a2b2505: add byte ptr [rax], al
    *(uint8_t*)0x0 = t687;
    *(uint8_t*)0x0 = t687;

    // 0x8d302f593a2b2507: add byte ptr [rax], al
    *(uint8_t*)0x0 = t688;
    *(uint8_t*)0x0 = t688;

    // 0x8d302f593a2b2509: add byte ptr [rax], al
    *(uint8_t*)0x0 = t689;
    *(uint8_t*)0x0 = t689;

    // 0x8d302f593a2b250b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t690;
    *(uint8_t*)0x0 = t690;

    // 0x8d302f593a2b250d: add byte ptr [rax], al
    *(uint8_t*)0x0 = t691;
    *(uint8_t*)0x0 = t691;

    // 0x8d302f593a2b250f: add byte ptr [rax], al
    *(uint8_t*)0x0 = t692;
    *(uint8_t*)0x0 = t692;

    // 0x8d302f593a2b2511: add byte ptr [rax], al
    *(uint8_t*)0x0 = t693;
    *(uint8_t*)0x0 = t693;

    // 0x8d302f593a2b2513: add byte ptr [rax], al
    *(uint8_t*)0x0 = t694;
    *(uint8_t*)0x0 = t694;

    // 0x8d302f593a2b2515: add byte ptr [rax], al
    *(uint8_t*)0x0 = t695;
    *(uint8_t*)0x0 = t695;

    // 0x8d302f593a2b2517: add byte ptr [rax], al
    *(uint8_t*)0x0 = t696;
    *(uint8_t*)0x0 = t696;

    // 0x8d302f593a2b2519: add byte ptr [rax], al
    *(uint8_t*)0x0 = t697;
    *(uint8_t*)0x0 = t697;

    // 0x8d302f593a2b251b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t698;
    *(uint8_t*)0x0 = t698;

    // 0x8d302f593a2b251d: add byte ptr [rax], al
    *(uint8_t*)0x0 = t699;
    *(uint8_t*)0x0 = t699;

    // 0x8d302f593a2b251f: add byte ptr [rax], al
    *(uint8_t*)0x0 = t700;
    *(uint8_t*)0x0 = t700;

    // 0x8d302f593a2b2521: add byte ptr [rax], al
    *(uint8_t*)0x0 = t701;
    *(uint8_t*)0x0 = t701;

    // 0x8d302f593a2b2523: add byte ptr [rax], al
    *(uint8_t*)0x0 = t702;
    *(uint8_t*)0x0 = t702;

    // 0x8d302f593a2b2525: add byte ptr [rax], al
    *(uint8_t*)0x0 = t703;
    *(uint8_t*)0x0 = t703;
```
