# Devirtualized pseudocode — chain driver_1403ea28a

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403ea28a` |
| seed | `0x2fe5bc1ceca50b2b` |
| insns_emulated | `3654` |
| expected_insns | `1040` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xc7ac146427048ba9` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1064 |
| raw mem_writes | 6046 |
| stmts after lifting | 2202 |
| constant-only writes before fold | 1184 |
| constant-only writes after fold  | 1184 |
| byte-stores coalesced | 102 |
| stmts killed by DCE | 674 |
| CSE duplicate RHS avoided | 64 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.75 |

## Final register state (meta.final_regs)

```
   rax = 0xc7ac146427047829
   rcx = 0x0
   rdx = 0x0
   r12 = 0x0
   r13 = 0x0
   rsp = 0x7fff001feed8
   rip = 0xc7ac146427048bab
```

## CSE common sub-expressions

```
    t1 = zext<?>(v3045)
    t2 = zext<?>(v4351)
    t3 = zext<?>(v4360)
    t4 = zext<?>(v4392)
    t5 = zext<?>(v4409)
    t6 = zext<?>(v4418)
    t7 = zext<?>(v4461)
    t8 = (v4820 ^ v4816)
    t9 = (v4822 * v4816)
   t10 = (v4833 >> 0x3c)
   t11 = (v4842 >> 0x20)
   t12 = (v4844 >> (zext<64>(extract<7:0>(v4835)) & 0x3f))
   t13 = (v4851 ^ v4829)
   t14 = (v4867 ^ v4865)
   t15 = (v4869 * v4865)
   t16 = (v4880 >> 0x3c)
   t17 = (v4889 >> 0x20)
   t18 = (v4891 >> (zext<64>(extract<7:0>(v4882)) & 0x3f))
   t19 = (v4858 * v4816)
   t20 = (v4898 ^ v4876)
   t21 = (v4909 * v4865)
   t22 = (v4922 ^ v4920)
   t23 = (v4924 * v4920)
   t24 = (v4935 >> 0x3c)
   t25 = (v4944 >> 0x20)
   t26 = (v4946 >> (zext<64>(extract<7:0>(v4937)) & 0x3f))
   t27 = (v4953 ^ v4931)
   t28 = (v4960 * v4920)
   t29 = (v4967 ^ v4905)
   t30 = (v4978 ^ v4971)
   t31 = (v4989 ^ v4987)
   t32 = (v4991 * v4987)
   t33 = (v5002 >> 0x3c)
   t34 = (v5011 >> 0x20)
   t35 = (v5013 >> (zext<64>(extract<7:0>(v5004)) & 0x3f))
   t36 = (v5020 ^ v4998)
   t37 = (v5027 * v4987)
   t38 = (v5034 ^ v4905)
   t39 = (v5045 ^ v5038)
   t40 = (v4916 ^ v4905)
   t41 = (v5072 + v5054)
   t42 = (v5047 | v4980)
   t43 = concat(0x0, ((v5094 == 1) ? 0x1 : 0x0))
   t44 = (v5100 ^ v5098)
   t45 = (v5102 * v5098)
   t46 = (v5113 >> 0x3c)
   t47 = (v5122 >> 0x20)
   t48 = (v5124 >> (zext<64>(extract<7:0>(v5115)) & 0x3f))
   t49 = (v5131 ^ v5109)
   t50 = (v5138 * v5098)
   t51 = (v5145 ^ v4905)
   t52 = concat(0x0, ((v5164 == 1) ? 0x1 : 0x0))
   t53 = zext<?>(v5170)
   t54 = (v5193 ^ v5191)
   t55 = (v5195 * v5191)
   t56 = (v5206 >> 0x3c)
   t57 = (v5215 >> 0x20)
   t58 = (v5217 >> (zext<64>(extract<7:0>(v5208)) & 0x3f))
   t59 = (v5224 ^ v5202)
   t60 = (v5240 ^ v5238)
   t61 = (v5242 * v5238)
   t62 = (v5253 >> 0x3c)
   t63 = (v5262 >> 0x20)
   t64 = (v5264 >> (zext<64>(extract<7:0>(v5255)) & 0x3f))
   t65 = (v5231 * v5191)
   t66 = (v5271 ^ v5249)
   t67 = (v5282 * v5238)
   t68 = (v5289 ^ v5278)
   t69 = (v5302 ^ v5300)
   t70 = (v5304 * v5300)
   t71 = (v5315 >> 0x3c)
   t72 = (v5324 >> 0x20)
   t73 = (v5326 >> (zext<64>(extract<7:0>(v5317)) & 0x3f))
   t74 = (v5340 ^ v5293)
   t75 = (v5333 ^ v5311)
   t76 = (v5349 * v5300)
   t77 = (v5356 ^ v5278)
   t78 = (v5367 ^ v5360)
   t79 = (v5369 | v5342)
   t80 = (v5385 ^ v5383)
   t81 = (v5387 * v5383)
   t82 = (v5398 >> 0x3c)
   t83 = (v5407 >> 0x20)
   t84 = (v5409 >> (zext<64>(extract<7:0>(v5400)) & 0x3f))
   t85 = (v5416 ^ v5394)
   t86 = (v5423 * v5383)
   t87 = (v5430 ^ v5278)
   t88 = (v5441 ^ v5434)
   t89 = (v5074 * v5178)
   t90 = (v5489 - v5450)
   t91 = (v5443 | v5376)
   t92 = concat(0x0, ((v5508 == 1) ? 0x1 : 0x0))
   t93 = zext<?>(v5514)
   t94 = (v5535 ^ v5533)
   t95 = (v5537 * v5533)
   t96 = (v5548 >> 0x3c)
   t97 = (v5557 >> 0x20)
   t98 = (v5559 >> (zext<64>(extract<7:0>(v5550)) & 0x3f))
   t99 = (v5566 ^ v5544)
  t100 = (v5573 * v5533)
  t101 = (v5580 ^ v5278)
  t102 = (v5499 + v5450)
  t103 = (v5584 - v5591)
  t104 = (v5607 + v5599)
  t105 = (v5609 * v5515)
  t106 = (v5617 + v5591)
  t107 = (v5912 - v5663)
  t108 = (v5979 - v5977)
  t109 = -(v5977)
  t110 = (v5981 + 0x91a80)
  t111 = (v6017 + v6009)
  t112 = zext<?>(v6403)
  t113 = zext<?>(v6413)
  t114 = zext<?>(v6423)
  t115 = zext<?>(v6440)
  t116 = zext<?>(v6458)
  t117 = (v6468 * v6450)
  t118 = (v6536 - v5663)
  t119 = (v6575 + v6567)
  t120 = (v5663 + v2792)
  t121 = (v6617 + v6609)
  t122 = (v6689 - v6687)
  t123 = (v6691 - v6680)
  t124 = (v6707 + v6699)
  t125 = (v6717 * v6401)
  t126 = (v6680 + v6719)
  t127 = (v6725 - v6734)
  t128 = (v6744 + v6736)
  t129 = (v6719 + v6756)
  t130 = (v6709 - v6760)
  t131 = (v6776 * v6411)
  t132 = (v6786 - v6734)
  t133 = (v6793 - v6756)
  t134 = (v6801 - v6780)
  t135 = (v6817 + v6809)
  t136 = (v6829 - v6734)
  t137 = (v6836 - v6756)
  t138 = (v6844 - v6780)
  t139 = (v6768 - v6864)
  t140 = (v6898 + v6890)
  t141 = (v6908 + v6760)
  t142 = (v6916 + v6864)
  t143 = (v6968 + v6960)
  t144 = (v7025 - v7018)
  t145 = (v7035 + v7027)
  t146 = (v7045 * v7047)
  t147 = (v7018 + v7049)
  t148 = (v7055 - v7064)
  t149 = (v7080 + v7072)
  t150 = (v7049 + v7090)
  t151 = (v7037 - v7094)
  t152 = (v7110 * v6778)
  t153 = (v7118 - v7064)
  t154 = (v7125 - v7090)
  t155 = (v7133 - v7112)
  t156 = (v7149 + v7141)
  t157 = (v7161 - v7064)
  t158 = (v7174 - v7090)
  t159 = (v7182 - v7112)
  t160 = (v7102 - v7198)
  t161 = (v7236 + v7228)
  t162 = (v7090 + v7064)
  t163 = (v7246 + v7198)
  t164 = (v7300 + v7292)
  t165 = (v7357 * v7047)
  t166 = (v7365 - v7359)
  t167 = (v7383 - v7359)
  t168 = (v7395 - v7359)
  t169 = (v7359 + v7375)
  t170 = (v7385 - v7375)
  t171 = (v7397 - v7375)
  t172 = (v7349 - v7405)
  t173 = (v7437 * v7439)
  t174 = (v7413 - v7441)
  t175 = (v7421 - v7441)
  t176 = (v7429 - v7465)
  t177 = (v7405 + v7489)
  t178 = (v7491 + v7465)
  t179 = (v7580 - v7337)
  t180 = (v7582 + v7590)
  t181 = (v7600 * v7602)
  t182 = (v7363 - v7604)
  t183 = (v7620 - v7604)
  t184 = (v7393 - v7604)
  t185 = (v7604 + v7616)
  t186 = (v7640 - v7616)
  t187 = (v7630 - v7616)
  t188 = (v7592 - v7638)
  t189 = (v7666 * v7439)
  t190 = (v7642 - v7670)
  t191 = (v7650 - v7670)
  t192 = (v7714 + v7638)
  t193 = (v7658 - v7696)
  t194 = (v7716 + v7696)
  t195 = (v7742 * v7602)
  t196 = (v7744 + v7748)
  t197 = (v7744 - v7752)
  t198 = (v7764 + v7756)
  t199 = (v7766 * v7668)
  t200 = (v7756 - v7774)
  t201 = (v7786 + v7778)
  t202 = (v7800 - v7802)
  t203 = (v7740 * v7818)
  t204 = (v7818 + v7824)
  t205 = (v7802 + v2792)
  t206 = (v7931 + v7923)
  t207 = (v7968 + v7960)
  t208 = (v7982 + v7990)
  t209 = (v7820 + v2844)
  t210 = (v8004 + v7752)
  t211 = (v8012 + v7774)
  t212 = (v8052 + v6633)
  t213 = (v8068 + v8060)
  t214 = (v8315 * v8313)
  t215 = (v8321 >> 0x20)
  t216 = (v8330 >> 0x3c)
  t217 = (v8323 >> (zext<64>(extract<7:0>(v8332)) & 0x3f))
  t218 = (v8339 ^ v8317)
  t219 = (v8346 * v8313)
  t220 = (v8353 ^ v8307)
  t221 = (v8364 * v8357)
  t222 = (v8370 ^ v8366)
  t223 = (v8372 * v8305)
  t224 = (v8383 * v8357)
  t225 = -(v8385)
  t226 = (v8401 * v8357)
  t227 = -(v8403)
  t228 = (v8419 * v8357)
  t229 = (v8425 ^ v8307)
  t230 = (v8427 ^ v8421)
  t231 = (v8309 * v8357)
  t232 = (v8461 - v8457)
  t233 = extract<63:56>(v2048)
  t234 = extract<55:48>(v2048)
  t235 = extract<47:40>(v2048)
  t236 = extract<39:32>(v2048)
  t237 = extract<31:24>(v2048)
  t238 = extract<23:16>(v2048)
  t239 = extract<15:8>(v2048)
  t240 = extract<63:56>(v2050)
  t241 = extract<55:48>(v2050)
  t242 = extract<47:40>(v2050)
  t243 = extract<39:32>(v2050)
  t244 = extract<31:24>(v2050)
  t245 = extract<23:16>(v2050)
  t246 = extract<15:8>(v2050)
  t247 = extract<63:56>(v2054)
  t248 = extract<55:48>(v2054)
  t249 = extract<47:40>(v2054)
  t250 = extract<39:32>(v2054)
  t251 = extract<31:24>(v2054)
  t252 = extract<23:16>(v2054)
  t253 = extract<15:8>(v2054)
  t254 = extract<63:56>(v2058)
  t255 = extract<55:48>(v2058)
  t256 = extract<47:40>(v2058)
  t257 = extract<39:32>(v2058)
  t258 = extract<31:24>(v2058)
  t259 = extract<23:16>(v2058)
  t260 = extract<15:8>(v2058)
  t261 = extract<63:56>(v2056)
  t262 = extract<55:48>(v2056)
  t263 = extract<47:40>(v2056)
  t264 = extract<39:32>(v2056)
  t265 = extract<31:24>(v2056)
  t266 = extract<23:16>(v2056)
  t267 = extract<15:8>(v2056)
  t268 = extract<63:56>(v2051)
  t269 = extract<55:48>(v2051)
  t270 = extract<47:40>(v2051)
  t271 = extract<39:32>(v2051)
  t272 = extract<31:24>(v2051)
  t273 = extract<23:16>(v2051)
  t274 = extract<15:8>(v2051)
  t275 = extract<63:56>(v2053)
  t276 = extract<55:48>(v2053)
  t277 = extract<47:40>(v2053)
  t278 = extract<39:32>(v2053)
  t279 = extract<31:24>(v2053)
  t280 = extract<23:16>(v2053)
  t281 = extract<15:8>(v2053)
  t282 = extract<63:56>(v2055)
  t283 = extract<55:48>(v2055)
  t284 = extract<47:40>(v2055)
  t285 = extract<39:32>(v2055)
  t286 = extract<31:24>(v2055)
  t287 = extract<23:16>(v2055)
  t288 = extract<15:8>(v2055)
  t289 = extract<63:56>(v2057)
  t290 = extract<55:48>(v2057)
  t291 = extract<47:40>(v2057)
  t292 = extract<39:32>(v2057)
  t293 = extract<31:24>(v2057)
  t294 = extract<23:16>(v2057)
  t295 = extract<15:8>(v2057)
  t296 = extract<63:56>(v2403)
  t297 = extract<55:48>(v2403)
  t298 = extract<47:40>(v2403)
  t299 = extract<39:32>(v2403)
  t300 = extract<31:24>(v2403)
  t301 = extract<23:16>(v2403)
  t302 = extract<15:8>(v2403)
  t303 = extract<63:56>(v2059)
  t304 = extract<55:48>(v2059)
  t305 = extract<47:40>(v2059)
  t306 = extract<39:32>(v2059)
  t307 = extract<31:24>(v2059)
  t308 = extract<23:16>(v2059)
  t309 = extract<15:8>(v2059)
  t310 = extract<63:56>(v2049)
  t311 = extract<55:48>(v2049)
  t312 = extract<47:40>(v2049)
  t313 = extract<39:32>(v2049)
  t314 = extract<31:24>(v2049)
  t315 = extract<23:16>(v2049)
  t316 = extract<15:8>(v2049)
  t317 = extract<63:56>(v2805)
  t318 = extract<55:48>(v2805)
  t319 = extract<47:40>(v2805)
  t320 = extract<39:32>(v2805)
  t321 = extract<31:24>(v2805)
  t322 = extract<23:16>(v2805)
  t323 = extract<15:8>(v2805)
  t324 = extract<63:56>(v2818)
  t325 = extract<55:48>(v2818)
  t326 = extract<47:40>(v2818)
  t327 = extract<39:32>(v2818)
  t328 = extract<31:24>(v2818)
  t329 = extract<23:16>(v2818)
  t330 = extract<15:8>(v2818)
  t331 = extract<63:56>(v2831)
  t332 = extract<55:48>(v2831)
  t333 = extract<47:40>(v2831)
  t334 = extract<39:32>(v2831)
  t335 = extract<31:24>(v2831)
  t336 = extract<23:16>(v2831)
  t337 = extract<15:8>(v2831)
  t338 = extract<63:56>(v3006)
  t339 = extract<55:48>(v3006)
  t340 = extract<47:40>(v3006)
  t341 = extract<39:32>(v3006)
  t342 = extract<31:24>(v3006)
  t343 = extract<23:16>(v3006)
  t344 = extract<15:8>(v3006)
  t345 = extract<63:56>(v3032)
  t346 = extract<55:48>(v3032)
  t347 = extract<47:40>(v3032)
  t348 = extract<39:32>(v3032)
  t349 = extract<31:24>(v3032)
  t350 = extract<23:16>(v3032)
  t351 = extract<15:8>(v3032)
  t352 = extract<31:0>(v2059)
  t353 = extract<63:56>(v3048)
  t354 = extract<55:48>(v3048)
  t355 = extract<47:40>(v3048)
  t356 = extract<39:32>(v3048)
  t357 = extract<31:24>(v3048)
  t358 = extract<23:16>(v3048)
  t359 = extract<15:8>(v3048)
  t360 = extract<63:56>(v3550)
  t361 = extract<55:48>(v3550)
  t362 = extract<47:40>(v3550)
  t363 = extract<39:32>(v3550)
  t364 = extract<31:24>(v3550)
  t365 = extract<23:16>(v3550)
  t366 = extract<15:8>(v3550)
  t367 = (v3045 - 0x3d24e4fb)
  t368 = (v4351 + 0xe293ff97)
  t369 = (0xa45c2d4f - v4360)
  t370 = (v4360 + 0x3d24e4fb)
  t371 = (v4392 + 0xeb71c0ab)
  t372 = (v4409 + 0x1d6c0069)
  t373 = extract<31:24>(v4461)
  t374 = extract<23:16>(v4461)
  t375 = extract<15:8>(v4461)
  t376 = extract<7:0>(v4461)
  t377 = extract<63:56>(v5054)
  t378 = extract<55:48>(v5054)
  t379 = extract<47:40>(v5054)
  t380 = extract<39:32>(v5054)
  t381 = extract<31:24>(v5054)
  t382 = extract<23:16>(v5054)
  t383 = extract<15:8>(v5054)
  t384 = (v5149 - v5156)
  t385 = (extract<31:0>(v5168) & extract<31:0>(v5096))
  t386 = extract<63:56>(v5171)
  t387 = extract<55:48>(v5171)
  t388 = extract<47:40>(v5171)
  t389 = extract<39:32>(v5171)
  t390 = extract<31:24>(v5170)
  t391 = extract<23:16>(v5170)
  t392 = extract<15:8>(v5170)
  t393 = (extract<31:0>(v5512) & 0x1)
  t394 = extract<63:56>(v5515)
  t395 = extract<55:48>(v5515)
  t396 = extract<47:40>(v5515)
  t397 = extract<39:32>(v5515)
  t398 = extract<31:24>(v5514)
  t399 = extract<23:16>(v5514)
  t400 = extract<15:8>(v5514)
  t401 = (0xb0 & v5170)
  t402 = (v6403 | v5514)
  t403 = (0xb1 & v6413)
  t404 = (0xb1 & v6423)
  t405 = (v6440 & 0x1)
  t406 = extract<63:56>(v6633)
  t407 = extract<55:48>(v6633)
  t408 = extract<47:40>(v6633)
  t409 = extract<39:32>(v6633)
  t410 = extract<31:24>(v6633)
  t411 = extract<23:16>(v6633)
  t412 = extract<15:8>(v6633)
  t413 = extract<63:56>(v6479)
  t414 = extract<55:48>(v6479)
  t415 = extract<47:40>(v6479)
  t416 = extract<39:32>(v6479)
  t417 = extract<31:24>(v6479)
  t418 = extract<23:16>(v6479)
  t419 = extract<15:8>(v6479)
  t420 = extract<63:56>(v6993)
  t421 = extract<55:48>(v6993)
  t422 = extract<47:40>(v6993)
  t423 = extract<39:32>(v6993)
  t424 = extract<31:24>(v6993)
  t425 = extract<23:16>(v6993)
  t426 = extract<15:8>(v6993)
  t427 = extract<63:56>(v7314)
  t428 = extract<55:48>(v7314)
  t429 = extract<47:40>(v7314)
  t430 = extract<39:32>(v7314)
  t431 = extract<31:24>(v7314)
  t432 = extract<23:16>(v7314)
  t433 = extract<15:8>(v7314)
  t434 = extract<63:56>(v7561)
  t435 = extract<55:48>(v7561)
  t436 = extract<47:40>(v7561)
  t437 = extract<39:32>(v7561)
  t438 = extract<31:24>(v7561)
  t439 = extract<23:16>(v7561)
  t440 = extract<15:8>(v7561)
  t441 = extract<63:56>(v7902)
  t442 = extract<55:48>(v7902)
  t443 = extract<47:40>(v7902)
  t444 = extract<39:32>(v7902)
  t445 = extract<31:24>(v7902)
  t446 = extract<23:16>(v7902)
  t447 = extract<15:8>(v7902)
  t448 = extract<63:56>(v7941)
  t449 = extract<55:48>(v7941)
  t450 = extract<47:40>(v7941)
  t451 = extract<39:32>(v7941)
  t452 = extract<31:24>(v7941)
  t453 = extract<23:16>(v7941)
  t454 = extract<15:8>(v7941)
  t455 = extract<63:56>(v8142)
  t456 = extract<55:48>(v8142)
  t457 = extract<47:40>(v8142)
  t458 = extract<39:32>(v8142)
  t459 = extract<31:24>(v8142)
  t460 = extract<23:16>(v8142)
  t461 = extract<15:8>(v8142)
  t462 = extract<63:56>(v8118)
  t463 = extract<55:48>(v8118)
  t464 = extract<47:40>(v8118)
  t465 = extract<39:32>(v8118)
  t466 = extract<31:24>(v8118)
  t467 = extract<23:16>(v8118)
  t468 = extract<15:8>(v8118)
  t469 = extract<63:56>(v8140)
  t470 = extract<55:48>(v8140)
  t471 = extract<47:40>(v8140)
  t472 = extract<39:32>(v8140)
  t473 = extract<31:24>(v8140)
  t474 = extract<23:16>(v8140)
  t475 = extract<15:8>(v8140)
  t476 = extract<63:56>(v8126)
  t477 = extract<55:48>(v8126)
  t478 = extract<47:40>(v8126)
  t479 = extract<39:32>(v8126)
  t480 = extract<31:24>(v8126)
  t481 = extract<23:16>(v8126)
  t482 = extract<15:8>(v8126)
  t483 = extract<63:56>(v8158)
  t484 = extract<55:48>(v8158)
  t485 = extract<47:40>(v8158)
  t486 = extract<39:32>(v8158)
  t487 = extract<31:24>(v8158)
  t488 = extract<23:16>(v8158)
  t489 = extract<15:8>(v8158)
  t490 = extract<63:56>(v8148)
  t491 = extract<55:48>(v8148)
  t492 = extract<47:40>(v8148)
  t493 = extract<39:32>(v8148)
  t494 = extract<31:24>(v8148)
  t495 = extract<23:16>(v8148)
  t496 = extract<15:8>(v8148)
  t497 = extract<63:56>(v8156)
  t498 = extract<55:48>(v8156)
  t499 = extract<47:40>(v8156)
  t500 = extract<39:32>(v8156)
  t501 = extract<31:24>(v8156)
  t502 = extract<23:16>(v8156)
  t503 = extract<15:8>(v8156)
  t504 = extract<63:56>(v8162)
  t505 = extract<55:48>(v8162)
  t506 = extract<47:40>(v8162)
  t507 = extract<39:32>(v8162)
  t508 = extract<31:24>(v8162)
  t509 = extract<23:16>(v8162)
  t510 = extract<15:8>(v8162)
  t511 = extract<7:0>(v8463)
  t512 = (0x2 * extract<7:0>(v8463))
  t513 = (0x3 * extract<7:0>(v8463))
  t514 = (0x4 * extract<7:0>(v8463))
  t515 = (0x5 * extract<7:0>(v8463))
  t516 = (0x6 * extract<7:0>(v8463))
  t517 = (0x7 * extract<7:0>(v8463))
  t518 = (0x8 * extract<7:0>(v8463))
  t519 = (0x9 * extract<7:0>(v8463))
  t520 = (0xa * extract<7:0>(v8463))
  t521 = (0xb * extract<7:0>(v8463))
  t522 = (0xc * extract<7:0>(v8463))
  t523 = (0xd * extract<7:0>(v8463))
  t524 = (0xe * extract<7:0>(v8463))
  t525 = (0xf * extract<7:0>(v8463))
  t526 = (0x10 * extract<7:0>(v8463))
  t527 = (0x11 * extract<7:0>(v8463))
  t528 = (0x12 * extract<7:0>(v8463))
  t529 = (0x13 * extract<7:0>(v8463))
  t530 = (0x14 * extract<7:0>(v8463))
  t531 = (0x15 * extract<7:0>(v8463))
  t532 = (0x16 * extract<7:0>(v8463))
  t533 = (0x17 * extract<7:0>(v8463))
  t534 = (0x18 * extract<7:0>(v8463))
  t535 = (0x19 * extract<7:0>(v8463))
  t536 = (0x1a * extract<7:0>(v8463))
  t537 = (0x1b * extract<7:0>(v8463))
  t538 = (0x1c * extract<7:0>(v8463))
  t539 = (0x1d * extract<7:0>(v8463))
  t540 = (0x1e * extract<7:0>(v8463))
  t541 = (0x1f * extract<7:0>(v8463))
  t542 = (0x20 * extract<7:0>(v8463))
  t543 = (0x21 * extract<7:0>(v8463))
  t544 = (0x22 * extract<7:0>(v8463))
  t545 = (0x23 * extract<7:0>(v8463))
  t546 = (0x24 * extract<7:0>(v8463))
  t547 = (0x25 * extract<7:0>(v8463))
  t548 = (0x26 * extract<7:0>(v8463))
  t549 = (0x27 * extract<7:0>(v8463))
  t550 = (0x28 * extract<7:0>(v8463))
  t551 = (0x29 * extract<7:0>(v8463))
  t552 = (0x2a * extract<7:0>(v8463))
  t553 = (0x2b * extract<7:0>(v8463))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x142160b6d: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141008081: mov rbp, rsp
    rbp = v2770;

    // 0x14100808b: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x141008093: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x14100809c: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x1410080a8: mov rax, qword ptr [r12 + 0x88]
    rax = v2058;

    // 0x1410080b4: mov r8, qword ptr [r12 + 0xc0]
    r8 = v2390;

    // 0x1410080bc: mov rax, qword ptr [r12 + 0x198]
    rax = v2731;

    // 0x141008140: imul rdi, rdx
    rdi = v2877;

    // 0x141008144: mov rcx, qword ptr [r12 + 0xa8]
    rcx = v2315;

    // 0x141008156: mov rdx, qword ptr [r12 + 0xe8]
    rdx = v2051;

    // 0x141008165: mov rdx, qword ptr [r12 + 0xf0]
    rdx = v2406;

    // 0x141008174: mov rcx, qword ptr [r12 + 0x100]
    rcx = v2055;

    // 0x141008180: mov edx, dword ptr [r12 + 0x158]
    rdx = t1;

    // 0x141008188: mov rdi, qword ptr [r12 + 0x170]
    rdi = v2049;

    // 0x14100820b: mov r15, rdi
    r15 = v3154;

    // 0x141008225: imul r11, r13
    r11 = v3137;

    // 0x141008252: add r15, rbx
    r15 = v3217;

    // 0x141008255: mov r9, r10
    r9 = v2946;

    // 0x14100826c: sub rbx, r15
    rbx = v3282;

    // 0x14100827f: add r11, r15
    r11 = v3308;

    // 0x141008282: mov rcx, qword ptr [rbp - 0x18]
    rcx = v2916;

    // 0x14100828a: add r11, r14
    r11 = v3316;

    // 0x1410082d6: mov r8, qword ptr [rbp - 0x10]
    r8 = v2977;

    // 0x1410082dd: mov r15, rdi
    r15 = v3400;

    // 0x1410082f4: imul r11, r13
    r11 = v3381;

    // 0x14100830f: add rbx, r12
    rbx = v3461;

    // 0x141008326: sub r14, rbx
    r14 = v3494;

    // 0x141008339: add r11, rbx
    r11 = v3520;

    // 0x141008340: add r11, r15
    r11 = v3528;

    // 0x14100834d: mov r10, qword ptr [rbp - 0x20]
    r10 = v3032;

    // 0x14100838c: mov r14, rdi
    r14 = v3400;

    // 0x14100839f: imul r10, r13
    r10 = v3591;

    // 0x1410083ba: add r11, r15
    r11 = v3650;

    // 0x1410083d1: sub rbx, r11
    rbx = v3683;

    // 0x1410083e4: add r10, r11
    r10 = v3709;

    // 0x1410083eb: add r10, r14
    r10 = v3717;

    // 0x14100840b: mov r14, r8
    r14 = v3739;

    // 0x14100841b: mov rbx, r8
    rbx = v3767;

    // 0x141008459: mov r15, r14
    r15 = v3763;

    // 0x141008477: mov r11, rbx
    r11 = v3775;

    // 0x14100847a: imul r11, r13
    r11 = v3877;

    // 0x14100847e: mov rbx, r8
    rbx = v3807;

    // 0x14100848b: sub r14, rbx
    r14 = v3897;

    // 0x1410084a5: add r11, rbx
    r11 = v3893;

    // 0x1410084ac: add r11, r14
    r11 = v3950;

    // 0x1410084f4: mov r15, rdi
    r15 = v3400;

    // 0x141008507: imul r10, r13
    r10 = v4003;

    // 0x141008522: add rbx, r12
    rbx = v4062;

    // 0x141008539: sub r14, rbx
    r14 = v4095;

    // 0x141008549: mov r12, qword ptr [rbp - 0x10]
    r12 = v2977;

    // 0x141008550: add r10, rbx
    r10 = v4123;

    // 0x141008557: add r10, r15
    r10 = v4131;

    // 0x14100859f: mov r14, rdi
    r14 = v3400;

    // 0x1410085b2: imul r10, r13
    r10 = v4192;

    // 0x1410085cd: add r11, r15
    r11 = v4251;

    // 0x1410085d4: mov r15, r9
    r15 = v3267;

    // 0x1410085e7: sub rbx, r11
    rbx = v4286;

    // 0x1410085fa: mov r9, r12
    r9 = v4121;

    // 0x1410085fd: add r10, r11
    r10 = v4312;

    // 0x141008604: add r10, r14
    r10 = v4322;

    // 0x14100860f: sub edx, ebx
    rdx = t2;

    // 0x141008611: add edx, 0xe293ff97
    rdx = t3;

    // 0x141008617: mov r11d, edx
    r11 = t3;

    // 0x14100861a: imul r11d, r13d
    r11 = t3;

    // 0x14100862b: sub r14d, r11d
    r14 = t4;

    // 0x141008631: add r11d, ebx
    r11 = t5;

    // 0x141008634: add r14d, 0xeb71c0ab
    r14 = t6;

    // 0x14100863b: mov rbx, r15
    rbx = v4275;

    // 0x141008645: add r11d, r14d
    r11 = t5;

    // 0x14100864b: add edx, r11d
    rdx = t5;

    // 0x14100864e: add edx, 0x1d6c0069
    rdx = t7;

    // 0x1410086ad: imul r12, r13
    r12 = v4507;

    // 0x1410086c4: add rdx, r11
    rdx = v4568;

    // 0x1410086db: sub rsi, rdx
    rsi = v4597;

    // 0x1410086ee: add r12, rdx
    r12 = v4623;

    // 0x1410086f1: mov r8, rcx
    r8 = v3324;

    // 0x1410086f8: add r12, rdi
    r12 = v4631;

    // 0x141008725: imul rcx, r13
    rcx = v4681;

    // 0x14100875d: sub rdx, rsi
    rdx = v4741;

    // 0x141008771: add rcx, rsi
    rcx = v4767;

    // 0x141008785: add rdx, rdi
    rdx = v4785;

    // 0x141008796: mov r15, qword ptr [rbp - 0x70]
    r15 = v2831;

    // 0x14100879a: mov rdi, r15
    rdi = v4818;

    // 0x14100879d: xor rdi, rdx
    rdi = t8;

    // 0x1410087a0: imul rdi, rdx
    rdi = t9;

    // 0x1410087a4: mov rcx, rdi
    rcx = v4829;

    // 0x1410087a7: shr rcx, 0x3c
    rcx = t10;

    // 0x1410087ab: mov rsi, rdi
    rsi = v4829;

    // 0x1410087ae: shr rsi, 0x20
    rsi = t11;

    // 0x1410087b2: shr rsi, cl
    rsi = t12;

    // 0x1410087b5: xor rsi, rdi
    rsi = t13;

    // 0x1410087c2: mov r10, r15
    r10 = v4818;

    // 0x1410087c5: xor r10, rdi
    r10 = t14;

    // 0x1410087c8: imul r10, rdi
    r10 = t15;

    // 0x1410087cc: mov rcx, r10
    rcx = v4876;

    // 0x1410087cf: shr rcx, 0x3c
    rcx = t16;

    // 0x1410087d3: mov r8, r10
    r8 = v4876;

    // 0x1410087d6: shr r8, 0x20
    r8 = t17;

    // 0x1410087da: shr r8, cl
    r8 = t18;

    // 0x1410087dd: imul rsi, rdx
    rsi = t19;

    // 0x1410087e1: xor r8, r10
    r8 = t20;

    // 0x1410087e4: imul r8, rdi
    r8 = t21;

    // 0x1410087f2: mov rdi, r15
    rdi = v4818;

    // 0x1410087f5: xor rdi, rdx
    rdi = t22;

    // 0x1410087f8: imul rdi, rdx
    rdi = t23;

    // 0x1410087fc: mov rcx, rdi
    rcx = v4931;

    // 0x1410087ff: shr rcx, 0x3c
    rcx = t24;

    // 0x141008803: mov r11, rdi
    r11 = v4931;

    // 0x141008806: shr r11, 0x20
    r11 = t25;

    // 0x14100880a: shr r11, cl
    r11 = t26;

    // 0x14100880d: xor r11, rdi
    r11 = t27;

    // 0x141008810: imul r11, rdx
    r11 = t28;

    // 0x141008814: xor r11, rsi
    r11 = t29;

    // 0x141008821: xor r10, r11
    r10 = t30;

    // 0x14100882e: mov rdi, r15
    rdi = v4818;

    // 0x141008831: xor rdi, rdx
    rdi = t31;

    // 0x141008834: imul rdi, rdx
    rdi = t32;

    // 0x141008838: mov rcx, rdi
    rcx = v4998;

    // 0x14100883b: shr rcx, 0x3c
    rcx = t33;

    // 0x14100883f: mov r11, rdi
    r11 = v4998;

    // 0x141008842: shr r11, 0x20
    r11 = t34;

    // 0x141008846: shr r11, cl
    r11 = t35;

    // 0x141008849: xor r11, rdi
    r11 = t36;

    // 0x14100884c: imul r11, rdx
    r11 = t37;

    // 0x141008850: xor r11, rsi
    r11 = t38;

    // 0x14100885d: xor rcx, r11
    rcx = t39;

    // 0x141008860: xor r8, rsi
    r8 = t40;

    // 0x141008874: add rdx, r8
    rdx = t41;

    // 0x141008879: or rcx, r10
    rcx = t42;

    // 0x14100887c: sete dil
    rdi = t43;

    // 0x14100888a: mov r11, r15
    r11 = v4818;

    // 0x14100888d: xor r11, r10
    r11 = t44;

    // 0x141008890: imul r11, r10
    r11 = t45;

    // 0x141008894: mov rcx, r11
    rcx = v5109;

    // 0x141008897: shr rcx, 0x3c
    rcx = t46;

    // 0x14100889b: mov r14, r11
    r14 = v5109;

    // 0x14100889e: shr r14, 0x20
    r14 = t47;

    // 0x1410088a2: shr r14, cl
    r14 = t48;

    // 0x1410088a5: xor r14, r11
    r14 = t49;

    // 0x1410088a8: imul r14, r10
    r14 = t50;

    // 0x1410088ac: xor r14, rsi
    r14 = t51;

    // 0x1410088c1: sete cl
    rcx = t52;

    // 0x1410088c4: and ecx, edi
    rcx = t53;

    // 0x1410088c6: mov r8, rcx
    r8 = v5171;

    // 0x1410088d7: mov r10, r15
    r10 = v4818;

    // 0x1410088da: xor r10, rdi
    r10 = t54;

    // 0x1410088dd: imul r10, rdi
    r10 = t55;

    // 0x1410088e1: mov rcx, r10
    rcx = v5202;

    // 0x1410088e4: shr rcx, 0x3c
    rcx = t56;

    // 0x1410088e8: mov rsi, r10
    rsi = v5202;

    // 0x1410088eb: shr rsi, 0x20
    rsi = t57;

    // 0x1410088ef: shr rsi, cl
    rsi = t58;

    // 0x1410088f2: xor rsi, r10
    rsi = t59;

    // 0x1410088ff: mov r14, r15
    r14 = v4818;

    // 0x141008902: xor r14, r11
    r14 = t60;

    // 0x141008905: imul r14, r11
    r14 = t61;

    // 0x141008909: mov rcx, r14
    rcx = v5249;

    // 0x14100890c: shr rcx, 0x3c
    rcx = t62;

    // 0x141008910: mov r10, r14
    r10 = v5249;

    // 0x141008913: shr r10, 0x20
    r10 = t63;

    // 0x141008917: shr r10, cl
    r10 = t64;

    // 0x14100891a: imul rsi, rdi
    rsi = t65;

    // 0x14100891e: xor r10, r14
    r10 = t66;

    // 0x141008921: imul r10, r11
    r10 = t67;

    // 0x141008925: xor r10, rsi
    r10 = t68;

    // 0x141008932: mov r11, r15
    r11 = v4818;

    // 0x141008935: xor r11, rdi
    r11 = t69;

    // 0x141008938: imul r11, rdi
    r11 = t70;

    // 0x14100893c: mov rcx, r11
    rcx = v5311;

    // 0x14100893f: shr rcx, 0x3c
    rcx = t71;

    // 0x141008943: mov r14, r11
    r14 = v5311;

    // 0x141008946: shr r14, 0x20
    r14 = t72;

    // 0x14100894a: shr r14, cl
    r14 = t73;

    // 0x141008957: xor rcx, r10
    rcx = t74;

    // 0x14100895a: xor r14, r11
    r14 = t75;

    // 0x14100895d: imul r14, rdi
    r14 = t76;

    // 0x141008961: xor r14, rsi
    r14 = t77;

    // 0x14100896e: xor r10, r14
    r10 = t78;

    // 0x141008971: or r10, rcx
    r10 = t79;

    // 0x14100897e: mov r11, r15
    r11 = v4818;

    // 0x141008981: xor r11, rdi
    r11 = t80;

    // 0x141008984: imul r11, rdi
    r11 = t81;

    // 0x141008988: mov rcx, r11
    rcx = v5394;

    // 0x14100898b: shr rcx, 0x3c
    rcx = t82;

    // 0x14100898f: mov r14, r11
    r14 = v5394;

    // 0x141008992: shr r14, 0x20
    r14 = t83;

    // 0x141008996: shr r14, cl
    r14 = t84;

    // 0x141008999: xor r14, r11
    r14 = t85;

    // 0x14100899c: imul r14, rdi
    r14 = t86;

    // 0x1410089a0: xor r14, rsi
    r14 = t87;

    // 0x1410089ad: xor rcx, r14
    rcx = t88;

    // 0x1410089b0: imul rdx, r8
    rdx = t89;

    // 0x1410089c1: mov r14, rax
    r14 = v2846;

    // 0x1410089d5: sub rdi, rdx
    rdi = t90;

    // 0x1410089d8: imul rdi, r8
    rdi = v5491;

    // 0x1410089dc: or rcx, r10
    rcx = t91;

    // 0x1410089e4: sete al
    rax = t92;

    // 0x1410089e7: and eax, r13d
    rax = t93;

    // 0x1410089f8: mov r8, r15
    r8 = v4818;

    // 0x1410089fb: xor r8, r10
    r8 = t94;

    // 0x1410089fe: imul r8, r10
    r8 = t95;

    // 0x141008a02: mov rcx, r8
    rcx = v5544;

    // 0x141008a05: shr rcx, 0x3c
    rcx = t96;

    // 0x141008a09: mov r11, r8
    r11 = v5544;

    // 0x141008a0c: shr r11, 0x20
    r11 = t97;

    // 0x141008a10: shr r11, cl
    r11 = t98;

    // 0x141008a13: xor r11, r8
    r11 = t99;

    // 0x141008a16: imul r11, r10
    r11 = t100;

    // 0x141008a1a: xor r11, rsi
    r11 = t101;

    // 0x141008a1d: add rdi, rdx
    rdi = t102;

    // 0x141008a20: sub r11, rdi
    r11 = t103;

    // 0x141008a2d: add r13, r11
    r13 = t104;

    // 0x141008a30: imul r13, rax
    r13 = t105;

    // 0x141008a3e: mov r8, qword ptr [rbp - 0x30]
    r8 = v3063;

    // 0x141008a42: mov rsi, r8
    rsi = v5623;

    // 0x141008a45: xor rsi, rdx
    rsi = v5621;

    // 0x141008a4c: mov rcx, rsi
    rcx = v5634;

    // 0x141008a53: mov rax, rsi
    rax = v5634;

    // 0x141008a5a: shr rax, cl
    rax = v5649;

    // 0x141008a5d: add r13, rdi
    r13 = t106;

    // 0x141008a71: mov rsi, r8
    rsi = v5623;

    // 0x141008a74: xor rsi, rdx
    rsi = v5682;

    // 0x141008a7b: mov rcx, rsi
    rcx = v5693;

    // 0x141008a82: mov rdi, rsi
    rdi = v5693;

    // 0x141008aad: mov rdi, r8
    rdi = v5623;

    // 0x141008ab0: xor rdi, rsi
    rdi = v5749;

    // 0x141008ab7: mov rcx, rdi
    rcx = v5760;

    // 0x141008abe: mov r10, rdi
    r10 = v5760;

    // 0x141008ae9: xor r8, rdi
    r8 = v5816;

    // 0x141008af0: mov rcx, r8
    rcx = v5825;

    // 0x141008af7: mov r10, r8
    r10 = v5825;

    // 0x141008b1b: mov rdx, rbx
    rdx = v4427;

    // 0x141008b20: mov r11, r14
    r11 = v5469;

    // 0x141008b34: sub rbx, r13
    rbx = t107;

    // 0x141008b52: mov rcx, rax
    rcx = v5957;

    // 0x141008b59: lea rax, [rbx + r13]
    rax = v5663;

    // 0x141008b67: sub r15, rax
    r15 = t108;

    // 0x141008b6a: neg rax
    rax = t109;

    // 0x141008b6d: add r15, 0x91a80
    r15 = t110;

    // 0x141008b78: sub rax, r15
    rax = v5989;

    // 0x141008b85: add r14, rax
    r14 = t111;

    // 0x141008b92: mov r9, qword ptr [rbp - 0x80]
    r9 = v3340;

    // 0x141008b96: mov rsi, r9
    rsi = v6029;

    // 0x141008b99: xor rsi, r10
    rsi = v6027;

    // 0x141008ba0: mov rcx, rsi
    rcx = v6040;

    // 0x141008ba7: mov rax, rsi
    rax = v6040;

    // 0x141008bbe: mov rsi, r9
    rsi = v6029;

    // 0x141008bc1: xor rsi, rdx
    rsi = v6076;

    // 0x141008bc8: mov rcx, rsi
    rcx = v6087;

    // 0x141008bcf: mov r8, rsi
    r8 = v6087;

    // 0x141008be7: mov rdx, qword ptr [rbp - 0x18]
    rdx = v2916;

    // 0x141008c18: mov rsi, r9
    rsi = v6029;

    // 0x141008c1b: xor rsi, rax
    rsi = v6185;

    // 0x141008c22: mov rcx, rsi
    rcx = v6196;

    // 0x141008c29: mov r10, rsi
    r10 = v6196;

    // 0x141008c5b: mov rax, r9
    rax = v6029;

    // 0x141008c5e: xor rax, rsi
    rax = v6269;

    // 0x141008c65: mov rcx, rax
    rcx = v6280;

    // 0x141008c6c: mov r10, rax
    r10 = v6280;

    // 0x141008c80: mov r11, qword ptr [rbp - 0x78]
    r11 = v4797;

    // 0x141008cab: mov rsi, rax
    rsi = v6363;

    // 0x141008cc1: mov r12, qword ptr [rbp - 0x20]
    r12 = v5171;

    // 0x141008cc5: and eax, r12d
    rax = t112;

    // 0x141008cc8: mov r11, qword ptr [rbp - 0x50]
    r11 = v5515;

    // 0x141008ccc: or eax, r11d
    rax = t113;

    // 0x141008cd2: and ecx, eax
    rcx = t114;

    // 0x141008cd4: or ecx, dword ptr [rbp - 0x10]
    rcx = t114;

    // 0x141008cda: and eax, ecx
    rax = t115;

    // 0x141008cdc: mov rcx, qword ptr [rbp - 0x40]
    rcx = v2805;

    // 0x141008ce0: sub rcx, r9
    rcx = v6448;

    // 0x141008ce3: and eax, 1
    rax = t116;

    // 0x141008ce6: mov r10, rsi
    r10 = v6370;

    // 0x141008ce9: or eax, r10d
    rax = t116;

    // 0x141008cec: imul rax, rcx
    rax = t117;

    // 0x141008cf0: add rax, r9
    rax = v6475;

    // 0x141008cfd: xor r9, rsi
    r9 = v6487;

    // 0x141008d04: mov rcx, r9
    rcx = v6496;

    // 0x141008d0b: mov rdi, r9
    rdi = v6496;

    // 0x141008d1f: sub rdi, r13
    rdi = t118;

    // 0x141008d22: sub rdi, rbx
    rdi = v6543;

    // 0x141008d25: sub rdi, r15
    rdi = v6551;

    // 0x141008d28: sub rdi, r14
    rdi = v6559;

    // 0x141008d35: add rdx, rdi
    rdx = t119;

    // 0x141008d38: add r13, qword ptr [rbp - 0x60]
    r13 = t120;

    // 0x141008d3c: add r13, rbx
    r13 = v6585;

    // 0x141008d3f: add r13, r15
    r13 = v6593;

    // 0x141008d42: add r13, r14
    r13 = v6601;

    // 0x141008d4f: add rcx, r13
    rcx = t121;

    // 0x141008d56: mov r13, r10
    r13 = v6466;

    // 0x141008d59: add rcx, rdx
    rcx = v6619;

    // 0x141008d60: mov rdx, qword ptr [rbp - 0x38]
    rdx = v2673;

    // 0x141008d75: mov rsi, qword ptr [rbp - 0x68]
    rsi = v5469;

    // 0x141008d7c: mov r14, qword ptr [rbp - 0x48]
    r14 = v2844;

    // 0x141008d80: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v2818;

    // 0x141008d87: sub rcx, r14
    rcx = t122;

    // 0x141008d8a: sub rcx, rax
    rcx = t123;

    // 0x141008d97: add rdx, rcx
    rdx = t124;

    // 0x141008d9a: mov rdi, rdx
    rdi = v6709;

    // 0x141008d9d: imul rdi, r12
    rdi = t125;

    // 0x141008dae: mov rcx, rsi
    rcx = v6678;

    // 0x141008db1: lea rsi, [rax + rdi]
    rsi = t126;

    // 0x141008db5: sub r8, rsi
    r8 = t127;

    // 0x141008dc2: add r9, r8
    r9 = t128;

    // 0x141008dc5: mov r12, qword ptr [rbp - 0x58]
    r12 = v5471;

    // 0x141008dc9: imul r9, r12
    r9 = v6746;

    // 0x141008dcd: add rdi, r9
    rdi = t129;

    // 0x141008dd0: sub rdx, rdi
    rdx = t130;

    // 0x141008dd3: mov r10, rdx
    r10 = v6768;

    // 0x141008dd6: mov r15, r11
    r15 = v6411;

    // 0x141008dd9: imul r10, r11
    r10 = t131;

    // 0x141008dea: sub r8, rsi
    r8 = t132;

    // 0x141008ded: sub r8, r9
    r8 = t133;

    // 0x141008df0: sub r8, r10
    r8 = t134;

    // 0x141008dfd: add rbx, r8
    rbx = t135;

    // 0x141008e0d: sub r8, rsi
    r8 = t136;

    // 0x141008e10: sub r8, r9
    r8 = t137;

    // 0x141008e18: sub r8, r10
    r8 = t138;

    // 0x141008e1b: lea rsi, [r10 + rbx]
    rsi = v6780;

    // 0x141008e1f: sub r8, rbx
    r8 = v6856;

    // 0x141008e22: sub rdx, rsi
    rdx = t139;

    // 0x141008e25: mov r11, qword ptr [rbp - 0x10]
    r11 = v5957;

    // 0x141008e29: mov r9, r11
    r9 = v6882;

    // 0x141008e30: sub r8, r9
    r8 = v6866;

    // 0x141008e3d: add r10, r8
    r10 = t140;

    // 0x141008e43: add rax, rdi
    rax = t141;

    // 0x141008e46: add rax, rsi
    rax = t142;

    // 0x141008e49: sub rdx, r9
    rdx = v6874;

    // 0x141008e4c: add rax, r9
    rax = v6924;

    // 0x141008e54: sub rdx, r10
    rdx = v6932;

    // 0x141008e57: add rax, r10
    rax = v6940;

    // 0x141008e64: add rsi, rax
    rsi = t143;

    // 0x141008e6f: add rsi, rdx
    rsi = v6970;

    // 0x141008e72: mov rax, qword ptr [rbp - 0x38]
    rax = v2673;

    // 0x141008e84: mov rdi, rcx
    rdi = v6732;

    // 0x141008e8a: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v3006;

    // 0x141008e91: sub rcx, rdx
    rcx = t144;

    // 0x141008e9e: add rax, rcx
    rax = t145;

    // 0x141008ea1: mov rsi, rax
    rsi = v7037;

    // 0x141008ea4: mov r14, qword ptr [rbp - 0x20]
    r14 = v5171;

    // 0x141008ea8: imul rsi, r14
    rsi = t146;

    // 0x141008eb9: mov rcx, rdi
    rcx = v7016;

    // 0x141008ebc: add rdx, rsi
    rdx = t147;

    // 0x141008ebf: sub r8, rdx
    r8 = t148;

    // 0x141008ecc: add rdi, r8
    rdi = t149;

    // 0x141008ecf: imul rdi, r12
    rdi = v7082;

    // 0x141008ed3: add rsi, rdi
    rsi = t150;

    // 0x141008ed6: sub rax, rsi
    rax = t151;

    // 0x141008ed9: mov rsi, rax
    rsi = v7102;

    // 0x141008edc: imul rsi, r15
    rsi = t152;

    // 0x141008eed: sub r8, rdx
    r8 = t153;

    // 0x141008ef0: sub r8, rdi
    r8 = t154;

    // 0x141008ef3: sub r8, rsi
    r8 = t155;

    // 0x141008f00: add r9, r8
    r9 = t156;

    // 0x141008f10: mov rbx, qword ptr [rbp - 0x30]
    rbx = v5922;

    // 0x141008f18: sub r8, rdx
    r8 = t157;

    // 0x141008f1b: sub r8, rdi
    r8 = t158;

    // 0x141008f1e: sub r8, rsi
    r8 = t159;

    // 0x141008f21: add rsi, r9
    rsi = v7112;

    // 0x141008f24: sub r8, r9
    r8 = v7190;

    // 0x141008f27: sub rax, rsi
    rax = t160;

    // 0x141008f2a: mov r9, r11
    r9 = v6882;

    // 0x141008f31: sub r8, r9
    r8 = v7206;

    // 0x141008f3e: add r10, r8
    r10 = t161;

    // 0x141008f41: add rdi, rdx
    rdi = t162;

    // 0x141008f44: add rdi, rsi
    rdi = t163;

    // 0x141008f47: sub rax, r9
    rax = v7214;

    // 0x141008f4a: add rdi, r9
    rdi = v7254;

    // 0x141008f4d: mov r11, qword ptr [rbp - 0x28]
    r11 = v6142;

    // 0x141008f55: sub rax, r10
    rax = v7262;

    // 0x141008f58: add rdi, r10
    rdi = v7270;

    // 0x141008f65: add rdx, rdi
    rdx = t164;

    // 0x141008f6c: add rdx, rax
    rdx = v7302;

    // 0x141008f6f: mov rax, qword ptr [rbp - 0x38]
    rax = v2673;

    // 0x141008f7a: mov r9, qword ptr [rbp - 0xc8]
    r9 = v3019;

    // 0x141008f81: mov r13, qword ptr [rbp - 0x90]
    r13 = v3763;

    // 0x141008f98: mov rdx, r9
    rdx = v7349;

    // 0x141008f9b: imul rdx, r14
    rdx = t165;

    // 0x141008f9f: mov rcx, qword ptr [rbp - 0x98]
    rcx = v3767;

    // 0x141008fa6: mov rdi, rcx
    rdi = v7363;

    // 0x141008fa9: sub rdi, rdx
    rdi = t166;

    // 0x141008fac: imul rdi, r12
    rdi = v7367;

    // 0x141008fb0: mov r15, r12
    r15 = v6754;

    // 0x141008fb3: mov r14, qword ptr [rbp - 0xa0]
    r14 = v3807;

    // 0x141008fba: mov r8, r14
    r8 = v7381;

    // 0x141008fbd: sub r8, rdx
    r8 = t167;

    // 0x141008fc0: mov r12, qword ptr [rbp - 0xa8]
    r12 = v3858;

    // 0x141008fc7: mov rsi, r12
    rsi = v7393;

    // 0x141008fca: sub rsi, rdx
    rsi = t168;

    // 0x141008fcd: add rdx, rdi
    rdx = t169;

    // 0x141008fd0: sub r8, rdi
    r8 = t170;

    // 0x141008fd3: sub rsi, rdi
    rsi = t171;

    // 0x141008fd6: sub r9, rdx
    r9 = t172;

    // 0x141008fd9: mov rdi, r9
    rdi = v7429;

    // 0x141008fdc: mov r10, qword ptr [rbp - 0x50]
    r10 = v5515;

    // 0x141008fe0: imul rdi, r10
    rdi = t173;

    // 0x141008fe4: sub r8, rdi
    r8 = t174;

    // 0x141008feb: sub rsi, rdi
    rsi = t175;

    // 0x141008fee: add rdi, r8
    rdi = v7441;

    // 0x141008ff1: sub rsi, r8
    rsi = v7457;

    // 0x141008ff4: sub r9, rdi
    r9 = t176;

    // 0x141008ff7: mov r8, qword ptr [rbp - 0xb0]
    r8 = v3915;

    // 0x141008ffe: add rdx, r8
    rdx = t177;

    // 0x141009001: add rdx, rdi
    rdx = t178;

    // 0x141009004: mov rdi, qword ptr [rbp - 0x10]
    rdi = v5957;

    // 0x14100900c: sub rsi, rdi
    rsi = v7473;

    // 0x14100900f: sub r9, rdi
    r9 = v7481;

    // 0x141009012: add rdx, rdi
    rdx = v7499;

    // 0x141009019: sub r9, rsi
    r9 = v7521;

    // 0x14100901c: add rdx, rsi
    rdx = v7529;

    // 0x141009024: add rdx, r9
    rdx = v7549;

    // 0x14100902e: mov rbx, qword ptr [rbp - 0xd0]
    rbx = v3048;

    // 0x141009035: sub rbx, r13
    rbx = t179;

    // 0x141009042: add rbx, rax
    rbx = t180;

    // 0x141009045: mov rax, rbx
    rax = v7592;

    // 0x141009048: mov r13, qword ptr [rbp - 0x20]
    r13 = v5171;

    // 0x14100904c: imul rax, r13
    rax = t181;

    // 0x141009050: sub rcx, rax
    rcx = t182;

    // 0x141009053: imul rcx, r15
    rcx = v7608;

    // 0x141009057: mov rdi, r14
    rdi = v7381;

    // 0x14100905a: sub rdi, rax
    rdi = t183;

    // 0x14100905d: sub r12, rax
    r12 = t184;

    // 0x141009060: lea rsi, [rax + rcx]
    rsi = t185;

    // 0x141009064: mov rax, rdi
    rax = v7622;

    // 0x141009067: sub rax, rcx
    rax = t186;

    // 0x14100906a: sub r12, rcx
    r12 = t187;

    // 0x14100906d: sub rbx, rsi
    rbx = t188;

    // 0x141009070: mov rdx, rbx
    rdx = v7658;

    // 0x141009073: mov r9, r10
    r9 = v7439;

    // 0x141009076: imul rdx, r10
    rdx = t189;

    // 0x14100907a: sub rax, rdx
    rax = t190;

    // 0x14100907d: mov r10, qword ptr [rbp - 0x30]
    r10 = v5922;

    // 0x141009085: sub r12, rdx
    r12 = t191;

    // 0x141009088: add rdx, rax
    rdx = v7670;

    // 0x14100908b: sub r12, rax
    r12 = v7688;

    // 0x14100908e: mov rax, r12
    rax = v7704;

    // 0x141009091: mov r11, r8
    r11 = v7489;

    // 0x141009094: add r11, rsi
    r11 = t192;

    // 0x141009097: sub rbx, rdx
    rbx = t193;

    // 0x14100909a: add r11, rdx
    r11 = t194;

    // 0x14100909d: mov rdi, r13
    rdi = v7602;

    // 0x1410090aa: imul r15, r13
    r15 = t195;

    // 0x1410090b8: lea r14, [r15 + rcx]
    r14 = t196;

    // 0x1410090bc: imul r14, qword ptr [rbp - 0x58]
    r14 = v7750;

    // 0x1410090c1: sub r15, r14
    r15 = t197;

    // 0x1410090ce: add rdx, r15
    rdx = t198;

    // 0x1410090d1: imul rdx, r9
    rdx = t199;

    // 0x1410090d5: sub r15, rdx
    r15 = t200;

    // 0x1410090e2: add r8, r15
    r8 = t201;

    // 0x1410090f3: mov rsi, qword ptr [rbp - 0x88]
    rsi = v5054;

    // 0x1410090fa: sub r9, rsi
    r9 = t202;

    // 0x1410090fd: mov r12, qword ptr [rbp - 0x10]
    r12 = v5957;

    // 0x14100910f: imul rdi, r10
    rdi = t203;

    // 0x141009113: sub r15, r8
    r15 = v7778;

    // 0x141009116: add r10, r15
    r10 = t204;

    // 0x141009121: sub rax, r12
    rax = v7712;

    // 0x141009124: sub rbx, r12
    rbx = v7724;

    // 0x141009127: add r11, r12
    r11 = v7732;

    // 0x14100912a: mov r13, qword ptr [rbp - 0x28]
    r13 = v6142;

    // 0x141009132: sub rbx, rax
    rbx = v7856;

    // 0x141009135: mov r12, r11
    r12 = v7864;

    // 0x141009138: add r12, rax
    r12 = v7886;

    // 0x14100913b: mov r11, qword ptr [rbp - 0x18]
    r11 = v6631;

    // 0x141009143: add r12, rbx
    r12 = v7888;

    // 0x141009146: mov rcx, qword ptr [rbp - 0x38]
    rcx = v2673;

    // 0x141009151: add rsi, qword ptr [rbp - 0x60]
    rsi = t205;

    // 0x14100915f: add rbx, rsi
    rbx = t206;

    // 0x141009162: add rbx, r9
    rbx = v7933;

    // 0x14100916c: sub r15, r10
    r15 = v7824;

    // 0x141009179: add r9, r15
    r9 = t207;

    // 0x141009180: sub r15, r9
    r15 = v7960;

    // 0x14100918d: add r15, rax
    r15 = t208;

    // 0x141009194: add rdi, qword ptr [rbp - 0x48]
    rdi = t209;

    // 0x141009198: add rdi, r14
    rdi = t210;

    // 0x14100919b: add rdi, rdx
    rdi = t211;

    // 0x14100919e: add rdi, r8
    rdi = v8020;

    // 0x1410091a1: add rdi, r10
    rdi = v8028;

    // 0x1410091a4: add rdi, r9
    rdi = v8036;

    // 0x1410091a7: add rdi, r15
    rdi = v8044;

    // 0x1410091aa: add rdi, qword ptr [rbp - 0x40]
    rdi = t212;

    // 0x1410091b8: add rax, rdi
    rax = t213;

    // 0x1410091bb: mov r12, rcx
    r12 = v7910;

    // 0x1410091c5: pop rbp
    rbp = v2057;

    // 0x1403bab89: mov rsp, r12
    rsp = v8078;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6479;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6993;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v2054;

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
    r9 = v7314;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7561;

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
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7902;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1401c07e9: mov rdi, r9
    rdi = v8136;

    // 0x1401c07ec: mov rsi, r8
    rsi = v8112;

    // 0x1401c07f4: mov r15, rcx
    r15 = v8106;

    // 0x1401c07f7: mov eax, dword ptr [rsp + 0x140]
    rax = t7;

    // 0x1401c07fe: mov rbx, qword ptr [rsp + 0x158]
    rbx = v3550;

    // 0x1401c0810: movabs r10, 0xffffffffffff
    r10 = 0xffffffffffff;

    // 0x1401c0824: mov r8, rbx
    r8 = v8307;

    // 0x1401c0827: imul r8, rdx
    r8 = t214;

    // 0x1401c082b: mov r13, r8
    r13 = v8317;

    // 0x1401c082e: shr r13, 0x20
    r13 = t215;

    // 0x1401c0832: mov rcx, r8
    rcx = v8317;

    // 0x1401c0835: shr rcx, 0x3c
    rcx = t216;

    // 0x1401c0839: shr r13, cl
    r13 = t217;

    // 0x1401c083c: xor r13, r8
    r13 = t218;

    // 0x1401c083f: imul r13, rdx
    r13 = t219;

    // 0x1401c0843: xor r13, rbx
    r13 = t220;

    // 0x1401c0850: imul rcx, r13
    rcx = t221;

    // 0x1401c085e: xor r14, rcx
    r14 = t222;

    // 0x1401c0861: imul r14, rax
    r14 = t223;

    // 0x1401c086f: imul rax, r13
    rax = t224;

    // 0x1401c087a: neg rax
    rax = t225;

    // 0x1401c088b: imul rax, r13
    rax = t226;

    // 0x1401c0896: neg rax
    rax = t227;

    // 0x1401c0899: mov rdx, qword ptr [rdx + rax]
    rdx = 0x0;

    // 0x1401c08a7: imul rax, r13
    rax = t228;

    // 0x1401c08b5: xor rbp, rbx
    rbp = t229;

    // 0x1401c08b8: xor rbp, rax
    rbp = t230;

    // 0x1401c08bb: mov r9, rcx
    r9 = v8399;

    // 0x1401c08be: and r9, r10
    r9 = 0x0;

    // 0x1401c08c1: shr rcx, 0x30
    rcx = 0x0;

    // 0x1401c08c5: imul r12, r13
    r12 = t231;

    // 0x1401c08d0: sub rax, r12
    rax = t232;

    // 0x1401c08d3: mov r8, rbp
    r8 = v8434;

    // 0x1401c08d6: call rax
    rsp = 0x7fff001feed8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t233;
    *(uint8_t*)0x7fff001fee4e = t234;
    *(uint8_t*)0x7fff001fee4d = t235;
    *(uint8_t*)0x7fff001fee4c = t236;
    *(uint8_t*)0x7fff001fee4b = t237;
    *(uint8_t*)0x7fff001fee4a = t238;
    *(uint8_t*)0x7fff001fee49 = t239;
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
    *(uint8_t*)0x7fff001fee77 = t240;
    *(uint8_t*)0x7fff001fee76 = t241;
    *(uint8_t*)0x7fff001fee75 = t242;
    *(uint8_t*)0x7fff001fee74 = t243;
    *(uint8_t*)0x7fff001fee73 = t244;
    *(uint8_t*)0x7fff001fee72 = t245;
    *(uint8_t*)0x7fff001fee71 = t246;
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
    *(uint8_t*)0x7fff001fee97 = t247;
    *(uint8_t*)0x7fff001fee96 = t248;
    *(uint8_t*)0x7fff001fee95 = t249;
    *(uint8_t*)0x7fff001fee94 = t250;
    *(uint8_t*)0x7fff001fee93 = t251;
    *(uint8_t*)0x7fff001fee92 = t252;
    *(uint8_t*)0x7fff001fee91 = t253;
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
    *(uint8_t*)0x7fff001feecf = t254;
    *(uint8_t*)0x7fff001feece = t255;
    *(uint8_t*)0x7fff001feecd = t256;
    *(uint8_t*)0x7fff001feecc = t257;
    *(uint8_t*)0x7fff001feecb = t258;
    *(uint8_t*)0x7fff001feeca = t259;
    *(uint8_t*)0x7fff001feec9 = t260;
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
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t261;
    *(uint8_t*)0x7fff001fee26 = t262;
    *(uint8_t*)0x7fff001fee25 = t263;
    *(uint8_t*)0x7fff001fee24 = t264;
    *(uint8_t*)0x7fff001fee23 = t265;
    *(uint8_t*)0x7fff001fee22 = t266;
    *(uint8_t*)0x7fff001fee21 = t267;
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
    *(uint8_t*)0x7fff001fef2f = t268;
    *(uint8_t*)0x7fff001fef2e = t269;
    *(uint8_t*)0x7fff001fef2d = t270;
    *(uint8_t*)0x7fff001fef2c = t271;
    *(uint8_t*)0x7fff001fef2b = t272;
    *(uint8_t*)0x7fff001fef2a = t273;
    *(uint8_t*)0x7fff001fef29 = t274;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t275;
    *(uint8_t*)0x7fff001fef3e = t276;
    *(uint8_t*)0x7fff001fef3d = t277;
    *(uint8_t*)0x7fff001fef3c = t278;
    *(uint8_t*)0x7fff001fef3b = t279;
    *(uint8_t*)0x7fff001fef3a = t280;
    *(uint8_t*)0x7fff001fef39 = t281;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t282;
    *(uint8_t*)0x7fff001fef46 = t283;
    *(uint8_t*)0x7fff001fef45 = t284;
    *(uint8_t*)0x7fff001fef44 = t285;
    *(uint8_t*)0x7fff001fef43 = t286;
    *(uint8_t*)0x7fff001fef42 = t287;
    *(uint8_t*)0x7fff001fef41 = t288;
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
    *(uint8_t*)0x7fff001fef67 = t289;
    *(uint8_t*)0x7fff001fef66 = t290;
    *(uint8_t*)0x7fff001fef65 = t291;
    *(uint8_t*)0x7fff001fef64 = t292;
    *(uint8_t*)0x7fff001fef63 = t293;
    *(uint8_t*)0x7fff001fef62 = t294;
    *(uint8_t*)0x7fff001fef61 = t295;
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
    *(uint8_t*)0x7fff001fef97 = t296;
    *(uint8_t*)0x7fff001fef96 = t297;
    *(uint8_t*)0x7fff001fef95 = t298;
    *(uint8_t*)0x7fff001fef94 = t299;
    *(uint8_t*)0x7fff001fef93 = t300;
    *(uint8_t*)0x7fff001fef92 = t301;
    *(uint8_t*)0x7fff001fef91 = t302;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t303;
    *(uint8_t*)0x7fff001fef9e = t304;
    *(uint8_t*)0x7fff001fef9d = t305;
    *(uint8_t*)0x7fff001fef9c = t306;
    *(uint8_t*)0x7fff001fef9b = t307;
    *(uint8_t*)0x7fff001fef9a = t308;
    *(uint8_t*)0x7fff001fef99 = t309;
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
    *(uint8_t*)0x7fff001fefb7 = t310;
    *(uint8_t*)0x7fff001fefb6 = t311;
    *(uint8_t*)0x7fff001fefb5 = t312;
    *(uint8_t*)0x7fff001fefb4 = t313;
    *(uint8_t*)0x7fff001fefb3 = t314;
    *(uint8_t*)0x7fff001fefb2 = t315;
    *(uint8_t*)0x7fff001fefb1 = t316;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14038d15a: movups xmmword ptr [rsp + 0x180], xmm1
    *(uint128_t*)0x7fff001fefb8 = 0x0;

    // 0x14038d162: movups xmmword ptr [rsp + 0x190], xmm13
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x1403ea2a1: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x142160b7e: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x142160b8f: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141008080: push rbp
    *(uint8_t*)0x7fff001fee37 = t289;
    *(uint8_t*)0x7fff001fee36 = t290;
    *(uint8_t*)0x7fff001fee35 = t291;
    *(uint8_t*)0x7fff001fee34 = t292;
    *(uint8_t*)0x7fff001fee33 = t293;
    *(uint8_t*)0x7fff001fee32 = t294;
    *(uint8_t*)0x7fff001fee31 = t295;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14100808f: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0xa5;
    *(uint8_t*)0x7fff001fedd6 = 0x7f;
    *(uint8_t*)0x7fff001fedd5 = 0xfe;
    *(uint8_t*)0x7fff001fedd4 = 0xba;
    *(uint8_t*)0x7fff001fedd3 = 0x10;
    *(uint8_t*)0x7fff001fedd2 = 0xdd;
    *(uint8_t*)0x7fff001fedd1 = 0x53;
    *(uint64_t*)0x7fff001fedd0 = v2792;

    // 0x141008098: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t317;
    *(uint8_t*)0x7fff001fedf6 = t318;
    *(uint8_t*)0x7fff001fedf5 = t319;
    *(uint8_t*)0x7fff001fedf4 = t320;
    *(uint8_t*)0x7fff001fedf3 = t321;
    *(uint8_t*)0x7fff001fedf2 = t322;
    *(uint8_t*)0x7fff001fedf1 = t323;
    *(uint64_t*)0x7fff001fedf0 = v2805;

    // 0x1410080a1: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = t324;
    *(uint8_t*)0x7fff001fed7e = t325;
    *(uint8_t*)0x7fff001fed7d = t326;
    *(uint8_t*)0x7fff001fed7c = t327;
    *(uint8_t*)0x7fff001fed7b = t328;
    *(uint8_t*)0x7fff001fed7a = t329;
    *(uint8_t*)0x7fff001fed79 = t330;
    *(uint64_t*)0x7fff001fed78 = v2818;

    // 0x1410080b0: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t331;
    *(uint8_t*)0x7fff001fedc6 = t332;
    *(uint8_t*)0x7fff001fedc5 = t333;
    *(uint8_t*)0x7fff001fedc4 = t334;
    *(uint8_t*)0x7fff001fedc3 = t335;
    *(uint8_t*)0x7fff001fedc2 = t336;
    *(uint8_t*)0x7fff001fedc1 = t337;
    *(uint64_t*)0x7fff001fedc0 = v2831;

    // 0x1410080f5: cmp rax, rcx
    *(bytes<0>*)<sym> = 0x9f4570df98bcdd11;

    // 0x1410080f8: setb byte ptr [rbp - 4]
    *(uint8_t*)0x7fff001fee2c = 0x1;

    // 0x141008108: cmp rax, rcx
    *(bytes<0>*)<sym> = 0x9f4570df98bcdd12;

    // 0x14100810f: mov qword ptr [rbp - 0x18], rdi
    *(uint64_t*)0x7fff001fee18 = v2916;

    // 0x141008120: cmp rax, rcx
    *(bytes<0>*)<sym> = 0xc303dadba04837e0;

    // 0x141008131: cmp rax, rcx
    *(bytes<0>*)<sym> = 0xc303dadba04837df;

    // 0x141008137: mov byte ptr [rbp - 3], cl
    *(uint8_t*)0x7fff001fee2d = 0x1;

    // 0x14100814c: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v2977;

    // 0x14100815e: mov qword ptr [rbp - 0xc0], rdx
    *(uint8_t*)0x7fff001fed77 = t338;
    *(uint8_t*)0x7fff001fed76 = t339;
    *(uint8_t*)0x7fff001fed75 = t340;
    *(uint8_t*)0x7fff001fed74 = t341;
    *(uint8_t*)0x7fff001fed73 = t342;
    *(uint8_t*)0x7fff001fed72 = t343;
    *(uint8_t*)0x7fff001fed71 = t344;
    *(uint64_t*)0x7fff001fed70 = v3006;

    // 0x14100816d: mov qword ptr [rbp - 0xc8], rdx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v3019;

    // 0x14100817c: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t345;
    *(uint8_t*)0x7fff001fee16 = t346;
    *(uint8_t*)0x7fff001fee15 = t347;
    *(uint8_t*)0x7fff001fee14 = t348;
    *(uint8_t*)0x7fff001fee13 = t349;
    *(uint8_t*)0x7fff001fee12 = t350;
    *(uint8_t*)0x7fff001fee11 = t351;
    *(uint64_t*)0x7fff001fee10 = v3032;

    // 0x141008180: mov edx, dword ptr [r12 + 0x158]
    *(bytes<0>*)<sym> = t352;

    // 0x141008190: mov qword ptr [rbp - 0xd0], rdi
    *(uint8_t*)0x7fff001fed67 = t353;
    *(uint8_t*)0x7fff001fed66 = t354;
    *(uint8_t*)0x7fff001fed65 = t355;
    *(uint8_t*)0x7fff001fed64 = t356;
    *(uint8_t*)0x7fff001fed63 = t357;
    *(uint8_t*)0x7fff001fed62 = t358;
    *(uint8_t*)0x7fff001fed61 = t359;
    *(uint64_t*)0x7fff001fed60 = v3048;

    // 0x1410081a4: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v3063;

    // 0x1410081bf: cmp rax, rdi
    *(bytes<0>*)<sym> = 0x186e96cd6ab9493d;

    // 0x1410081c2: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x1410081d3: cmp rax, rdi
    *(bytes<0>*)<sym> = 0x186e96cd6ab9493e;

    // 0x141008211: mov qword ptr [rbp - 0x48], r8
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x1;
    *(uint8_t*)0x7fff001fedeb = 0x40;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x3d;
    *(uint64_t*)0x7fff001fede8 = v2844;

    // 0x141008248: mov dword ptr [rbp - 0x28], esi
    *(uint32_t*)0x7fff001fee08 = 0x0;

    // 0x14100829b: mov qword ptr [rbp - 0x80], r8
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v3340;

    // 0x1410082e3: mov qword ptr [rbp - 0x38], r12
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x7f;
    *(uint8_t*)0x7fff001fedfc = 0xff;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x1f;
    *(uint8_t*)0x7fff001fedf9 = 0xee;
    *(uint64_t*)0x7fff001fedf8 = v2673;

    // 0x141008351: mov qword ptr [rbx + r11], r10
    *(uint8_t*)0x7fff001ff03f = t360;
    *(uint8_t*)0x7fff001ff03e = t361;
    *(uint8_t*)0x7fff001ff03d = t362;
    *(uint8_t*)0x7fff001ff03c = t363;
    *(uint8_t*)0x7fff001ff03b = t364;
    *(uint8_t*)0x7fff001ff03a = t365;
    *(uint8_t*)0x7fff001ff039 = t366;
    *(uint64_t*)0x7fff001ff038 = v3550;

    // 0x14100841e: mov qword ptr [rbp - 0x98], r8
    *(uint8_t*)0x7fff001fed9f = 0xd5;
    *(uint8_t*)0x7fff001fed9e = 0xe1;
    *(uint8_t*)0x7fff001fed9d = 0x4b;
    *(uint8_t*)0x7fff001fed9c = 0xb2;
    *(uint8_t*)0x7fff001fed9b = 0xc2;
    *(uint8_t*)0x7fff001fed9a = 0x7e;
    *(uint8_t*)0x7fff001fed99 = 0x99;
    *(uint64_t*)0x7fff001fed98 = v3767;

    // 0x141008442: mov qword ptr [rbp - 0xa0], r8
    *(uint8_t*)0x7fff001fed97 = 0x14;
    *(uint8_t*)0x7fff001fed96 = 0x2;
    *(uint8_t*)0x7fff001fed95 = 0x61;
    *(uint8_t*)0x7fff001fed94 = 0x48;
    *(uint8_t*)0x7fff001fed93 = 0xb9;
    *(uint8_t*)0x7fff001fed92 = 0x11;
    *(uint8_t*)0x7fff001fed91 = 0xfd;
    *(uint64_t*)0x7fff001fed90 = v3807;

    // 0x14100845c: mov qword ptr [rbp - 0x90], r14
    *(uint8_t*)0x7fff001feda7 = 0x7c;
    *(uint8_t*)0x7fff001feda6 = 0xdc;
    *(uint8_t*)0x7fff001feda5 = 0x51;
    *(uint8_t*)0x7fff001feda4 = 0xbc;
    *(uint8_t*)0x7fff001feda3 = 0x8e;
    *(uint8_t*)0x7fff001feda2 = 0x8e;
    *(uint8_t*)0x7fff001feda1 = 0x19;
    *(uint64_t*)0x7fff001feda0 = v3763;

    // 0x141008470: mov qword ptr [rbp - 0xa8], r14
    *(uint8_t*)0x7fff001fed8f = 0x69;
    *(uint8_t*)0x7fff001fed8e = 0xa5;
    *(uint8_t*)0x7fff001fed8d = 0x5d;
    *(uint8_t*)0x7fff001fed8c = 0x38;
    *(uint8_t*)0x7fff001fed8b = 0x9a;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0xde;
    *(uint64_t*)0x7fff001fed88 = v3858;

    // 0x14100849b: mov qword ptr [rbp - 0xb0], r8
    *(uint8_t*)0x7fff001fed87 = 0x2a;
    *(uint8_t*)0x7fff001fed86 = 0x1e;
    *(uint8_t*)0x7fff001fed85 = 0xb4;
    *(uint8_t*)0x7fff001fed84 = 0x4d;
    *(uint8_t*)0x7fff001fed83 = 0x3d;
    *(uint8_t*)0x7fff001fed82 = 0x81;
    *(uint8_t*)0x7fff001fed81 = 0x66;
    *(uint64_t*)0x7fff001fed80 = v3915;

    // 0x1410084b9: mov qword ptr [rbx + r10], r11
    *(uint8_t*)0x7fff001ff037 = 0x0;
    *(uint8_t*)0x7fff001ff036 = 0x0;
    *(uint8_t*)0x7fff001ff035 = 0x0;
    *(uint8_t*)0x7fff001ff034 = 0x0;
    *(uint8_t*)0x7fff001ff033 = 0x0;
    *(uint8_t*)0x7fff001ff032 = 0x0;
    *(uint8_t*)0x7fff001ff031 = 0x0;
    *(uint64_t*)0x7fff001ff030 = v3954;

    // 0x141008564: mov qword ptr [rbx + r10], r11
    *(uint8_t*)0x7fff001ff02f = 0x0;
    *(uint8_t*)0x7fff001ff02e = 0x0;
    *(uint8_t*)0x7fff001ff02d = 0x0;
    *(uint8_t*)0x7fff001ff02c = 0x0;
    *(uint8_t*)0x7fff001ff02b = 0x0;
    *(uint8_t*)0x7fff001ff02a = 0x0;
    *(uint8_t*)0x7fff001ff029 = 0x0;
    *(uint64_t*)0x7fff001ff028 = v3954;

    // 0x14100860f: sub edx, ebx
    *(bytes<0>*)<sym> = t367;

    // 0x141008611: add edx, 0xe293ff97
    *(bytes<0>*)<sym> = t368;

    // 0x14100862b: sub r14d, r11d
    *(bytes<0>*)<sym> = t369;

    // 0x141008631: add r11d, ebx
    *(bytes<0>*)<sym> = t370;

    // 0x141008634: add r14d, 0xeb71c0ab
    *(bytes<0>*)<sym> = t371;

    // 0x14100864e: add edx, 0x1d6c0069
    *(bytes<0>*)<sym> = t372;

    // 0x14100865e: mov dword ptr [r11 + r10], edx
    *(uint8_t*)0x7fff001ff023 = t373;
    *(uint8_t*)0x7fff001ff022 = t374;
    *(uint8_t*)0x7fff001ff021 = t375;
    *(uint8_t*)0x7fff001ff020 = t376;
    *(uint32_t*)0x7fff001ff020 = v4461;

    // 0x141008788: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x1;
    *(uint8_t*)0x7fff001fedbb = 0x40;
    *(uint8_t*)0x7fff001fedba = 0x1c;
    *(uint8_t*)0x7fff001fedb9 = 0x7;
    *(uint64_t*)0x7fff001fedb8 = v4797;

    // 0x141008863: mov qword ptr [rbp - 0x88], r8
    *(uint8_t*)0x7fff001fedaf = t377;
    *(uint8_t*)0x7fff001fedae = t378;
    *(uint8_t*)0x7fff001fedad = t379;
    *(uint8_t*)0x7fff001fedac = t380;
    *(uint8_t*)0x7fff001fedab = t381;
    *(uint8_t*)0x7fff001fedaa = t382;
    *(uint8_t*)0x7fff001feda9 = t383;
    *(uint64_t*)0x7fff001feda8 = v5054;

    // 0x1410088b9: cmp r14, rcx
    *(bytes<0>*)<sym> = t384;

    // 0x1410088c4: and ecx, edi
    *(bytes<0>*)<sym> = t385;

    // 0x1410088c9: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t386;
    *(uint8_t*)0x7fff001fee16 = t387;
    *(uint8_t*)0x7fff001fee15 = t388;
    *(uint8_t*)0x7fff001fee14 = t389;
    *(uint8_t*)0x7fff001fee13 = t390;
    *(uint8_t*)0x7fff001fee12 = t391;
    *(uint8_t*)0x7fff001fee11 = t392;
    *(uint64_t*)0x7fff001fee10 = v5171;

    // 0x1410089ba: mov byte ptr [rbp - 1], dil
    *(uint8_t*)0x7fff001fee2f = 0xb0;

    // 0x1410089c7: mov qword ptr [rbp - 0x58], r8
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v5471;

    // 0x1410089e7: and eax, r13d
    *(bytes<0>*)<sym> = t393;

    // 0x1410089ea: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t394;
    *(uint8_t*)0x7fff001fede6 = t395;
    *(uint8_t*)0x7fff001fede5 = t396;
    *(uint8_t*)0x7fff001fede4 = t397;
    *(uint8_t*)0x7fff001fede3 = t398;
    *(uint8_t*)0x7fff001fede2 = t399;
    *(uint8_t*)0x7fff001fede1 = t400;
    *(uint64_t*)0x7fff001fede0 = v5515;

    // 0x141008b23: mov qword ptr [rbp - 0x68], r14
    *(uint8_t*)0x7fff001fedcf = 0x29;
    *(uint8_t*)0x7fff001fedce = 0xf5;
    *(uint8_t*)0x7fff001fedcd = 0x48;
    *(uint8_t*)0x7fff001fedcc = 0x2d;
    *(uint8_t*)0x7fff001fedcb = 0x3a;
    *(uint8_t*)0x7fff001fedca = 0x5c;
    *(uint8_t*)0x7fff001fedc9 = 0x81;
    *(uint64_t*)0x7fff001fedc8 = v5469;

    // 0x141008b3a: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v5922;

    // 0x141008b55: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5957;

    // 0x141008bf0: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v6142;

    // 0x141008c07: cmp rax, rcx
    *(bytes<0>*)<sym> = 0x687ace4898e94a85;

    // 0x141008c4b: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x674db9eeef05c315;

    // 0x141008c84: mov qword ptr [rcx + r12], r11
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x1c;
    *(uint8_t*)0x7fff001ff009 = 0x7;
    *(uint64_t*)0x7fff001ff008 = v6311;

    // 0x141008c9c: cmp r10, rax
    *(bytes<0>*)<sym> = 0x92d720967abdc823;

    // 0x141008cc5: and eax, r12d
    *(bytes<0>*)<sym> = t401;

    // 0x141008ccc: or eax, r11d
    *(bytes<0>*)<sym> = t402;

    // 0x141008cd2: and ecx, eax
    *(bytes<0>*)<sym> = t403;

    // 0x141008cda: and eax, ecx
    *(bytes<0>*)<sym> = t404;

    // 0x141008ce3: and eax, 1
    *(bytes<0>*)<sym> = t405;

    // 0x141008d5c: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = t406;
    *(uint8_t*)0x7fff001fedf6 = t407;
    *(uint8_t*)0x7fff001fedf5 = t408;
    *(uint8_t*)0x7fff001fedf4 = t409;
    *(uint8_t*)0x7fff001fedf3 = t410;
    *(uint8_t*)0x7fff001fedf2 = t411;
    *(uint8_t*)0x7fff001fedf1 = t412;
    *(uint64_t*)0x7fff001fedf0 = v6633;

    // 0x141008d64: mov qword ptr [rdx], rcx
    *(uint8_t*)0x7fff001fee47 = t406;
    *(uint8_t*)0x7fff001fee46 = t407;
    *(uint8_t*)0x7fff001fee45 = t408;
    *(uint8_t*)0x7fff001fee44 = t409;
    *(uint8_t*)0x7fff001fee43 = t410;
    *(uint8_t*)0x7fff001fee42 = t411;
    *(uint8_t*)0x7fff001fee41 = t412;
    *(uint64_t*)0x7fff001fee40 = v6633;

    // 0x141008d67: mov qword ptr [rdx + 8], rax
    *(uint8_t*)0x7fff001fee4f = t413;
    *(uint8_t*)0x7fff001fee4e = t414;
    *(uint8_t*)0x7fff001fee4d = t415;
    *(uint8_t*)0x7fff001fee4c = t416;
    *(uint8_t*)0x7fff001fee4b = t417;
    *(uint8_t*)0x7fff001fee4a = t418;
    *(uint8_t*)0x7fff001fee49 = t419;
    *(uint64_t*)0x7fff001fee48 = v6479;

    // 0x141008e67: mov qword ptr [rbp - 0x18], r13
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v6631;

    // 0x141008e76: mov qword ptr [rax + 0x30], rsi
    *(uint8_t*)0x7fff001fee77 = t420;
    *(uint8_t*)0x7fff001fee76 = t421;
    *(uint8_t*)0x7fff001fee75 = t422;
    *(uint8_t*)0x7fff001fee74 = t423;
    *(uint8_t*)0x7fff001fee73 = t424;
    *(uint8_t*)0x7fff001fee72 = t425;
    *(uint8_t*)0x7fff001fee71 = t426;
    *(uint64_t*)0x7fff001fee70 = v6993;

    // 0x141008f73: mov qword ptr [rax + 0xe8], rdx
    *(uint8_t*)0x7fff001fef2f = t427;
    *(uint8_t*)0x7fff001fef2e = t428;
    *(uint8_t*)0x7fff001fef2d = t429;
    *(uint8_t*)0x7fff001fef2c = t430;
    *(uint8_t*)0x7fff001fef2b = t431;
    *(uint8_t*)0x7fff001fef2a = t432;
    *(uint8_t*)0x7fff001fef29 = t433;
    *(uint64_t*)0x7fff001fef28 = v7314;

    // 0x141009027: mov qword ptr [rax + 0xf0], rdx
    *(uint8_t*)0x7fff001fef37 = t434;
    *(uint8_t*)0x7fff001fef36 = t435;
    *(uint8_t*)0x7fff001fef35 = t436;
    *(uint8_t*)0x7fff001fef34 = t437;
    *(uint8_t*)0x7fff001fef33 = t438;
    *(uint8_t*)0x7fff001fef32 = t439;
    *(uint8_t*)0x7fff001fef31 = t440;
    *(uint64_t*)0x7fff001fef30 = v7561;

    // 0x14100914a: mov qword ptr [rcx + 0x170], r12
    *(uint8_t*)0x7fff001fefb7 = t441;
    *(uint8_t*)0x7fff001fefb6 = t442;
    *(uint8_t*)0x7fff001fefb5 = t443;
    *(uint8_t*)0x7fff001fefb4 = t444;
    *(uint8_t*)0x7fff001fefb3 = t445;
    *(uint8_t*)0x7fff001fefb2 = t446;
    *(uint8_t*)0x7fff001fefb1 = t447;
    *(uint64_t*)0x7fff001fefb0 = v7902;

    // 0x141009165: mov qword ptr [rcx + 0x198], rbx
    *(uint8_t*)0x7fff001fefdf = t448;
    *(uint8_t*)0x7fff001fefde = t449;
    *(uint8_t*)0x7fff001fefdd = t450;
    *(uint8_t*)0x7fff001fefdc = t451;
    *(uint8_t*)0x7fff001fefdb = t452;
    *(uint8_t*)0x7fff001fefda = t453;
    *(uint8_t*)0x7fff001fefd9 = t454;
    *(uint64_t*)0x7fff001fefd8 = v7941;

    // 0x1403bab8c: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3b;
    *(uint8_t*)0x7fff001fee39 = 0xab;
    *(uint64_t*)0x7fff001fee38 = 0x1403bab91;

    // 0x1403bab99: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3b;
    *(uint8_t*)0x7fff001feff9 = 0xab;
    *(uint64_t*)0x7fff001feff8 = 0x1403bab9d;

    // 0x1401c07d6: push r15
    *(uint8_t*)0x7fff001feff7 = t455;
    *(uint8_t*)0x7fff001feff6 = t456;
    *(uint8_t*)0x7fff001feff5 = t457;
    *(uint8_t*)0x7fff001feff4 = t458;
    *(uint8_t*)0x7fff001feff3 = t459;
    *(uint8_t*)0x7fff001feff2 = t460;
    *(uint8_t*)0x7fff001feff1 = t461;
    *(uint64_t*)0x7fff001feff0 = v8142;

    // 0x1401c07d8: push r14
    *(uint8_t*)0x7fff001fefef = t462;
    *(uint8_t*)0x7fff001fefee = t463;
    *(uint8_t*)0x7fff001fefed = t464;
    *(uint8_t*)0x7fff001fefec = t465;
    *(uint8_t*)0x7fff001fefeb = t466;
    *(uint8_t*)0x7fff001fefea = t467;
    *(uint8_t*)0x7fff001fefe9 = t468;
    *(uint64_t*)0x7fff001fefe8 = v8118;

    // 0x1401c07da: push r13
    *(uint8_t*)0x7fff001fefe7 = t469;
    *(uint8_t*)0x7fff001fefe6 = t470;
    *(uint8_t*)0x7fff001fefe5 = t471;
    *(uint8_t*)0x7fff001fefe4 = t472;
    *(uint8_t*)0x7fff001fefe3 = t473;
    *(uint8_t*)0x7fff001fefe2 = t474;
    *(uint8_t*)0x7fff001fefe1 = t475;
    *(uint64_t*)0x7fff001fefe0 = v8140;

    // 0x1401c07dc: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v8116;

    // 0x1401c07de: push rsi
    *(uint8_t*)0x7fff001fefd7 = t476;
    *(uint8_t*)0x7fff001fefd6 = t477;
    *(uint8_t*)0x7fff001fefd5 = t478;
    *(uint8_t*)0x7fff001fefd4 = t479;
    *(uint8_t*)0x7fff001fefd3 = t480;
    *(uint8_t*)0x7fff001fefd2 = t481;
    *(uint8_t*)0x7fff001fefd1 = t482;
    *(uint64_t*)0x7fff001fefd0 = v8126;

    // 0x1401c07df: push rdi
    *(uint8_t*)0x7fff001fefcf = t483;
    *(uint8_t*)0x7fff001fefce = t484;
    *(uint8_t*)0x7fff001fefcd = t485;
    *(uint8_t*)0x7fff001fefcc = t486;
    *(uint8_t*)0x7fff001fefcb = t487;
    *(uint8_t*)0x7fff001fefca = t488;
    *(uint8_t*)0x7fff001fefc9 = t489;
    *(uint64_t*)0x7fff001fefc8 = v8158;

    // 0x1401c07e0: push rbp
    *(uint8_t*)0x7fff001fefc7 = t490;
    *(uint8_t*)0x7fff001fefc6 = t491;
    *(uint8_t*)0x7fff001fefc5 = t492;
    *(uint8_t*)0x7fff001fefc4 = t493;
    *(uint8_t*)0x7fff001fefc3 = t494;
    *(uint8_t*)0x7fff001fefc2 = t495;
    *(uint8_t*)0x7fff001fefc1 = t496;
    *(uint64_t*)0x7fff001fefc0 = v8148;

    // 0x1401c07e1: push rbx
    *(uint8_t*)0x7fff001fefbf = t497;
    *(uint8_t*)0x7fff001fefbe = t498;
    *(uint8_t*)0x7fff001fefbd = t499;
    *(uint8_t*)0x7fff001fefbc = t500;
    *(uint8_t*)0x7fff001fefbb = t501;
    *(uint8_t*)0x7fff001fefba = t502;
    *(uint8_t*)0x7fff001fefb9 = t503;
    *(uint64_t*)0x7fff001fefb8 = v8156;

    // 0x1401c07ef: mov qword ptr [rsp + 0x30], rdx
    *(uint8_t*)0x7fff001fef17 = t504;
    *(uint8_t*)0x7fff001fef16 = t505;
    *(uint8_t*)0x7fff001fef15 = t506;
    *(uint8_t*)0x7fff001fef14 = t507;
    *(uint8_t*)0x7fff001fef13 = t508;
    *(uint8_t*)0x7fff001fef12 = t509;
    *(uint8_t*)0x7fff001fef11 = t510;
    *(uint64_t*)0x7fff001fef10 = v8162;

    // 0x1401c08d6: call rax
    *(uint8_t*)0x7fff001feedf = 0x0;
    *(uint8_t*)0x7fff001feede = 0x0;
    *(uint8_t*)0x7fff001feedd = 0x0;
    *(uint8_t*)0x7fff001feedc = 0x1;
    *(uint8_t*)0x7fff001feedb = 0x40;
    *(uint8_t*)0x7fff001feeda = 0x1c;
    *(uint8_t*)0x7fff001feed9 = 0x8;
    *(uint64_t*)0x7fff001feed8 = 0x1401c08d8;

    // 0xc7ac146427047829: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t511;
    *(uint8_t*)0xc7ac146427047829 = t511;

    // 0xc7ac14642704782b: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t512;
    *(uint8_t*)0xc7ac146427047829 = t512;

    // 0xc7ac14642704782d: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t513;
    *(uint8_t*)0xc7ac146427047829 = t513;

    // 0xc7ac14642704782f: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t514;
    *(uint8_t*)0xc7ac146427047829 = t514;

    // 0xc7ac146427047831: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t515;
    *(uint8_t*)0xc7ac146427047829 = t515;

    // 0xc7ac146427047833: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t516;
    *(uint8_t*)0xc7ac146427047829 = t516;

    // 0xc7ac146427047835: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t517;
    *(uint8_t*)0xc7ac146427047829 = t517;

    // 0xc7ac146427047837: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t518;
    *(uint8_t*)0xc7ac146427047829 = t518;

    // 0xc7ac146427047839: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t519;
    *(uint8_t*)0xc7ac146427047829 = t519;

    // 0xc7ac14642704783b: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t520;
    *(uint8_t*)0xc7ac146427047829 = t520;

    // 0xc7ac14642704783d: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t521;
    *(uint8_t*)0xc7ac146427047829 = t521;

    // 0xc7ac14642704783f: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t522;
    *(uint8_t*)0xc7ac146427047829 = t522;

    // 0xc7ac146427047841: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t523;
    *(uint8_t*)0xc7ac146427047829 = t523;

    // 0xc7ac146427047843: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t524;
    *(uint8_t*)0xc7ac146427047829 = t524;

    // 0xc7ac146427047845: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t525;
    *(uint8_t*)0xc7ac146427047829 = t525;

    // 0xc7ac146427047847: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t526;
    *(uint8_t*)0xc7ac146427047829 = t526;

    // 0xc7ac146427047849: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t527;
    *(uint8_t*)0xc7ac146427047829 = t527;

    // 0xc7ac14642704784b: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t528;
    *(uint8_t*)0xc7ac146427047829 = t528;

    // 0xc7ac14642704784d: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t529;
    *(uint8_t*)0xc7ac146427047829 = t529;

    // 0xc7ac14642704784f: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t530;
    *(uint8_t*)0xc7ac146427047829 = t530;

    // 0xc7ac146427047851: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t531;
    *(uint8_t*)0xc7ac146427047829 = t531;

    // 0xc7ac146427047853: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t532;
    *(uint8_t*)0xc7ac146427047829 = t532;

    // 0xc7ac146427047855: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t533;
    *(uint8_t*)0xc7ac146427047829 = t533;

    // 0xc7ac146427047857: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t534;
    *(uint8_t*)0xc7ac146427047829 = t534;

    // 0xc7ac146427047859: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t535;
    *(uint8_t*)0xc7ac146427047829 = t535;

    // 0xc7ac14642704785b: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t536;
    *(uint8_t*)0xc7ac146427047829 = t536;

    // 0xc7ac14642704785d: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t537;
    *(uint8_t*)0xc7ac146427047829 = t537;

    // 0xc7ac14642704785f: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t538;
    *(uint8_t*)0xc7ac146427047829 = t538;

    // 0xc7ac146427047861: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t539;
    *(uint8_t*)0xc7ac146427047829 = t539;

    // 0xc7ac146427047863: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t540;
    *(uint8_t*)0xc7ac146427047829 = t540;

    // 0xc7ac146427047865: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t541;
    *(uint8_t*)0xc7ac146427047829 = t541;

    // 0xc7ac146427047867: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t542;
    *(uint8_t*)0xc7ac146427047829 = t542;

    // 0xc7ac146427047869: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t543;
    *(uint8_t*)0xc7ac146427047829 = t543;

    // 0xc7ac14642704786b: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t544;
    *(uint8_t*)0xc7ac146427047829 = t544;

    // 0xc7ac14642704786d: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t545;
    *(uint8_t*)0xc7ac146427047829 = t545;

    // 0xc7ac14642704786f: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t546;
    *(uint8_t*)0xc7ac146427047829 = t546;

    // 0xc7ac146427047871: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t547;
    *(uint8_t*)0xc7ac146427047829 = t547;

    // 0xc7ac146427047873: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t548;
    *(uint8_t*)0xc7ac146427047829 = t548;

    // 0xc7ac146427047875: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t549;
    *(uint8_t*)0xc7ac146427047829 = t549;

    // 0xc7ac146427047877: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t550;
    *(uint8_t*)0xc7ac146427047829 = t550;

    // 0xc7ac146427047879: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t551;
    *(uint8_t*)0xc7ac146427047829 = t551;

    // 0xc7ac14642704787b: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t552;
    *(uint8_t*)0xc7ac146427047829 = t552;

    // 0xc7ac14642704787d: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t553;
    *(uint8_t*)0xc7ac146427047829 = t553;
```
