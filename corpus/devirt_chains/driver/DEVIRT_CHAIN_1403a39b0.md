# Devirtualized pseudocode — chain driver_1403a39b0

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403a39b0` |
| seed | `0xf6b2ff49ee7b852d` |
| insns_emulated | `3325` |
| expected_insns | `1108` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x801dd040c471c207` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1039 |
| raw mem_writes | 5559 |
| stmts after lifting | 2372 |
| constant-only writes before fold | 1294 |
| constant-only writes after fold  | 1294 |
| byte-stores coalesced | 124 |
| stmts killed by DCE | 736 |
| CSE duplicate RHS avoided | 69 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.49 |

## Final register state (meta.final_regs)

```
   rax = 0x801dd040c471b131
   rcx = 0x0
   rdx = 0x0
   r12 = 0x0
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x801dd040c471c209
```

## CSE common sub-expressions

```
    t1 = (v3098 & v3122)
    t2 = (v3122 >> 0x2a)
    t3 = zext<?>(v3394)
    t4 = (v3407 >> 0x16)
    t5 = zext<?>(v3443)
    t6 = zext<?>(v3451)
    t7 = (v3459 >> 0x17)
    t8 = zext<?>(v3497)
    t9 = concat(0x0, (((~(v3515) & ~(v3519)) == 1) ? 0x1 : 0x0))
   t10 = zext<?>(v3540)
   t11 = zext<?>(v3551)
   t12 = zext<?>(v3577)
   t13 = (v3567 << 0x17)
   t14 = (v3585 | v3452)
   t15 = (v3271 >> 0x2d)
   t16 = (v3622 >> 0x2e)
   t17 = concat(0x0, (((~(v3661) & ~(v3665)) == 1) ? 0x1 : 0x0))
   t18 = zext<?>(v3669)
   t19 = concat(0x0, ((v3690 == 1) ? 0x1 : 0x0))
   t20 = zext<?>(v3694)
   t21 = zext<?>(v3702)
   t22 = zext<?>(v3781)
   t23 = zext<?>(v3790)
   t24 = (v3807 & v3592)
   t25 = (v3799 << 0x2e)
   t26 = (v3809 | v3816)
   t27 = (v3823 - v3841)
   t28 = (v5262 ^ v5258)
   t29 = (v5264 * v5258)
   t30 = (v5275 >> 0x3c)
   t31 = (v5303 >> 0x20)
   t32 = zext<?>(v5314)
   t33 = (v5307 >> (zext<64>(extract<7:0>(v5277)) & 0x3f))
   t34 = (v5317 ^ v5271)
   t35 = (v5333 ^ v5331)
   t36 = (v5335 * v5331)
   t37 = (v5346 >> 0x3c)
   t38 = (v5355 >> 0x20)
   t39 = zext<?>(v5366)
   t40 = (v5359 >> (zext<64>(extract<7:0>(v5348)) & 0x3f))
   t41 = (v5324 * v5258)
   t42 = (v5369 ^ v5342)
   t43 = (v5380 * v5331)
   t44 = (v5387 ^ v5376)
   t45 = (v5400 ^ v5398)
   t46 = (v5402 * v5398)
   t47 = (v5413 >> 0x3c)
   t48 = (v5422 >> 0x20)
   t49 = zext<?>(v5433)
   t50 = (v5426 >> (zext<64>(extract<7:0>(v5415)) & 0x3f))
   t51 = (v5443 ^ v5391)
   t52 = (v5436 ^ v5409)
   t53 = (v5463 * v5398)
   t54 = (v5470 ^ v5376)
   t55 = (v5481 ^ v5474)
   t56 = (v5445 | v5490)
   t57 = concat(extract<63:8>(v5474), ((v5563 == 1) ? 0x1 : 0x0))
   t58 = (v5569 ^ v5567)
   t59 = (v5571 * v5567)
   t60 = (v5582 >> 0x3c)
   t61 = (v5591 >> 0x20)
   t62 = zext<?>(v5602)
   t63 = (v5595 >> (zext<64>(extract<7:0>(v5584)) & 0x3f))
   t64 = (v5605 ^ v5578)
   t65 = (v5627 * v5567)
   t66 = concat(0x0, (0x1 & ((v5563 == 1) ? 0x1 : 0x0)))
   t67 = (v5634 ^ v5376)
   t68 = (v5654 ^ v5647)
   t69 = concat(0x0, ((v5668 == 1) ? 0x1 : 0x0))
   t70 = zext<?>(v5686)
   t71 = (v5260 ^ v5689)
   t72 = (v5691 * v5689)
   t73 = (v5702 >> 0x3c)
   t74 = (v5711 >> 0x20)
   t75 = zext<?>(v5722)
   t76 = (v5715 >> (zext<64>(extract<7:0>(v5704)) & 0x3f))
   t77 = zext<?>(v5732)
   t78 = (v5725 ^ v5698)
   t79 = (v5751 * v5689)
   t80 = (v5758 ^ v5376)
   t81 = (v5788 - v5780)
   t82 = (v5798 + v5790)
   t83 = (v5800 * v5733)
   t84 = (v5816 ^ v5812)
   t85 = (v5818 * v5812)
   t86 = (v5829 >> 0x3c)
   t87 = (v5857 >> 0x12)
   t88 = zext<?>(v5868)
   t89 = (v5861 >> (zext<64>(extract<7:0>(v5831)) & 0x3f))
   t90 = (v5808 + v5780)
   t91 = (v5888 ^ v5886)
   t92 = (v5890 * v5886)
   t93 = (v5901 >> 0x3c)
   t94 = (v5910 >> 0x12)
   t95 = zext<?>(v5921)
   t96 = (v5914 >> (zext<64>(extract<7:0>(v5903)) & 0x3f))
   t97 = (v5871 ^ v5825)
   t98 = (v5931 * v5812)
   t99 = (v5924 ^ v5897)
  t100 = (v5942 * v5886)
  t101 = (v5938 ^ v5949)
  t102 = (v5962 ^ v5960)
  t103 = (v5964 * v5960)
  t104 = (v5975 >> 0x3c)
  t105 = (v5984 >> 0x12)
  t106 = zext<?>(v5995)
  t107 = (v5988 >> (zext<64>(extract<7:0>(v5977)) & 0x3f))
  t108 = (v6005 ^ v5953)
  t109 = (v5998 ^ v5971)
  t110 = (v6014 * v5960)
  t111 = (v6021 ^ v5949)
  t112 = (v6032 ^ v6025)
  t113 = (v6054 - v5878)
  t114 = (v6034 | v6007)
  t115 = concat(0x1dfb4, ((v6086 == 1) ? 0x1 : 0x0))
  t116 = (v6099 ^ v6097)
  t117 = (v6101 * v6097)
  t118 = (v6112 >> 0x3c)
  t119 = (v6121 >> 0x12)
  t120 = zext<?>(v6132)
  t121 = (v6125 >> (zext<64>(extract<7:0>(v6114)) & 0x3f))
  t122 = (v6135 ^ v6108)
  t123 = (v6142 * v6097)
  t124 = (v6149 ^ v5949)
  t125 = concat(0x0, ((v6175 == 1) ? 0x1 : 0x0))
  t126 = (v6183 ^ v6181)
  t127 = (v6185 * v6181)
  t128 = (v6196 >> 0x3c)
  t129 = (v6205 >> 0x12)
  t130 = zext<?>(v6218)
  t131 = (v6211 >> (zext<64>(extract<7:0>(v6198)) & 0x3f))
  t132 = (v6221 ^ v6207)
  t133 = (v6248 * v6181)
  t134 = (v6255 ^ v5949)
  t135 = (v6277 - v5878)
  t136 = (v6295 + v6287)
  t137 = (v6548 - v6540)
  t138 = (v6751 - v5878)
  t139 = (v6785 + v6777)
  t140 = (v6540 + v6795)
  t141 = (v6838 - v6840)
  t142 = concat(extract<63:8>(v6777), 0x4c)
  t143 = (v6881 * v6842)
  t144 = (v6840 + v6888)
  t145 = (v6900 - v6892)
  t146 = (v6842 - v6916)
  t147 = (v6945 - v6892)
  t148 = (v6947 + v6936)
  t149 = (v6989 + v6981)
  t150 = (v7066 - v7059)
  t151 = (v7076 + v7068)
  t152 = (v7097 | v5483)
  t153 = (v7099 | v5445)
  t154 = (0x6d56 + (v7122 + v6830))
  t155 = (v7283 * v6879)
  t156 = (v7347 * v6879)
  t157 = (v7413 * v6879)
  t158 = (v7309 | v7386)
  t159 = concat(extract<63:8>(v6892), ((v7120 == 0) ? 0x1 : 0x0))
  t160 = concat(0x0, (0x4c & ((v7120 == 0) ? 0x1 : 0x0)))
  t161 = zext<?>(v7529)
  t162 = (v7502 * v7436)
  t163 = (v7569 - v7532)
  t164 = (v7607 * v7614)
  t165 = (v7452 - v7616)
  t166 = (v7628 + v7620)
  t167 = (v7614 - v7616)
  t168 = (v7699 + v7532)
  t169 = (v7715 + v7707)
  t170 = (v7753 - v7746)
  t171 = (v7763 + v7755)
  t172 = (v7600 * v7765)
  t173 = (v7779 + v7773)
  t174 = (v7806 + v7808)
  t175 = (v7829 - v7810)
  t176 = -(v7854)
  t177 = (v7856 * v7436)
  t178 = (v7870 - v7864)
  t179 = (v7918 - v7910)
  t180 = (v7928 + v7920)
  t181 = (v7938 - v7910)
  t182 = (v7962 + v7954)
  t183 = (v7403 - v7421)
  t184 = (v7980 + v7972)
  t185 = (v7854 + v7894)
  t186 = -(v7894)
  t187 = (v8035 + v8027)
  t188 = (v8057 + v8049)
  t189 = (v8073 + v8081)
  t190 = (v7808 + v7232)
  t191 = -(v8152)
  t192 = (v8238 + v7332)
  t193 = (v8258 + v8256)
  t194 = (v8289 + v5762)
  t195 = (v8326 + v7421)
  t196 = (v8374 + v8366)
  t197 = (v8376 + v7124)
  t198 = extract<63:56>(v2048)
  t199 = extract<55:48>(v2048)
  t200 = extract<47:40>(v2048)
  t201 = extract<39:32>(v2048)
  t202 = extract<31:24>(v2048)
  t203 = extract<23:16>(v2048)
  t204 = extract<15:8>(v2048)
  t205 = extract<63:56>(v2050)
  t206 = extract<55:48>(v2050)
  t207 = extract<47:40>(v2050)
  t208 = extract<39:32>(v2050)
  t209 = extract<31:24>(v2050)
  t210 = extract<23:16>(v2050)
  t211 = extract<15:8>(v2050)
  t212 = extract<63:56>(v2054)
  t213 = extract<55:48>(v2054)
  t214 = extract<47:40>(v2054)
  t215 = extract<39:32>(v2054)
  t216 = extract<31:24>(v2054)
  t217 = extract<23:16>(v2054)
  t218 = extract<15:8>(v2054)
  t219 = extract<63:56>(v2058)
  t220 = extract<55:48>(v2058)
  t221 = extract<47:40>(v2058)
  t222 = extract<39:32>(v2058)
  t223 = extract<31:24>(v2058)
  t224 = extract<23:16>(v2058)
  t225 = extract<15:8>(v2058)
  t226 = extract<63:56>(v2056)
  t227 = extract<55:48>(v2056)
  t228 = extract<47:40>(v2056)
  t229 = extract<39:32>(v2056)
  t230 = extract<31:24>(v2056)
  t231 = extract<23:16>(v2056)
  t232 = extract<15:8>(v2056)
  t233 = extract<63:56>(v2051)
  t234 = extract<55:48>(v2051)
  t235 = extract<47:40>(v2051)
  t236 = extract<39:32>(v2051)
  t237 = extract<31:24>(v2051)
  t238 = extract<23:16>(v2051)
  t239 = extract<15:8>(v2051)
  t240 = extract<63:56>(v2053)
  t241 = extract<55:48>(v2053)
  t242 = extract<47:40>(v2053)
  t243 = extract<39:32>(v2053)
  t244 = extract<31:24>(v2053)
  t245 = extract<23:16>(v2053)
  t246 = extract<15:8>(v2053)
  t247 = extract<63:56>(v2055)
  t248 = extract<55:48>(v2055)
  t249 = extract<47:40>(v2055)
  t250 = extract<39:32>(v2055)
  t251 = extract<31:24>(v2055)
  t252 = extract<23:16>(v2055)
  t253 = extract<15:8>(v2055)
  t254 = extract<63:56>(v2057)
  t255 = extract<55:48>(v2057)
  t256 = extract<47:40>(v2057)
  t257 = extract<39:32>(v2057)
  t258 = extract<31:24>(v2057)
  t259 = extract<23:16>(v2057)
  t260 = extract<15:8>(v2057)
  t261 = extract<63:56>(v2403)
  t262 = extract<55:48>(v2403)
  t263 = extract<47:40>(v2403)
  t264 = extract<39:32>(v2403)
  t265 = extract<31:24>(v2403)
  t266 = extract<23:16>(v2403)
  t267 = extract<15:8>(v2403)
  t268 = extract<63:56>(v2059)
  t269 = extract<55:48>(v2059)
  t270 = extract<47:40>(v2059)
  t271 = extract<39:32>(v2059)
  t272 = extract<31:24>(v2059)
  t273 = extract<23:16>(v2059)
  t274 = extract<15:8>(v2059)
  t275 = extract<63:56>(v2049)
  t276 = extract<55:48>(v2049)
  t277 = extract<47:40>(v2049)
  t278 = extract<39:32>(v2049)
  t279 = extract<31:24>(v2049)
  t280 = extract<23:16>(v2049)
  t281 = extract<15:8>(v2049)
  t282 = extract<63:56>(v3232)
  t283 = extract<55:48>(v3232)
  t284 = extract<47:40>(v3232)
  t285 = extract<39:32>(v3232)
  t286 = extract<31:24>(v3232)
  t287 = extract<23:16>(v3232)
  t288 = extract<15:8>(v3232)
  t289 = extract<63:56>(v3245)
  t290 = extract<55:48>(v3245)
  t291 = extract<47:40>(v3245)
  t292 = extract<39:32>(v3245)
  t293 = extract<31:24>(v3245)
  t294 = extract<23:16>(v3245)
  t295 = extract<15:8>(v3245)
  t296 = extract<63:56>(v3273)
  t297 = extract<55:48>(v3273)
  t298 = extract<47:40>(v3273)
  t299 = extract<39:32>(v3273)
  t300 = extract<31:24>(v3273)
  t301 = extract<23:16>(v3273)
  t302 = extract<15:8>(v3273)
  t303 = extract<63:56>(v3299)
  t304 = extract<55:48>(v3299)
  t305 = extract<47:40>(v3299)
  t306 = extract<39:32>(v3299)
  t307 = extract<31:24>(v3299)
  t308 = extract<23:16>(v3299)
  t309 = extract<15:8>(v3299)
  t310 = extract<63:56>(v3312)
  t311 = extract<55:48>(v3312)
  t312 = extract<47:40>(v3312)
  t313 = extract<39:32>(v3312)
  t314 = extract<31:24>(v3312)
  t315 = extract<23:16>(v3312)
  t316 = extract<15:8>(v3312)
  t317 = extract<63:56>(v3325)
  t318 = extract<55:48>(v3325)
  t319 = extract<47:40>(v3325)
  t320 = extract<39:32>(v3325)
  t321 = extract<31:24>(v3325)
  t322 = extract<23:16>(v3325)
  t323 = extract<15:8>(v3325)
  t324 = extract<63:56>(v3338)
  t325 = extract<55:48>(v3338)
  t326 = extract<47:40>(v3338)
  t327 = extract<39:32>(v3338)
  t328 = extract<31:24>(v3338)
  t329 = extract<23:16>(v3338)
  t330 = extract<15:8>(v3338)
  t331 = extract<63:56>(v3351)
  t332 = extract<55:48>(v3351)
  t333 = extract<47:40>(v3351)
  t334 = extract<39:32>(v3351)
  t335 = extract<31:24>(v3351)
  t336 = extract<23:16>(v3351)
  t337 = extract<15:8>(v3351)
  t338 = extract<31:0>(v3271)
  t339 = (v3394 & 0x7fffff)
  t340 = extract<31:0>(v3461)
  t341 = -(v3443)
  t342 = (v3497 + extract<31:0>(v3521))
  t343 = (v3540 & 0x7fffff)
  t344 = -(v3551)
  t345 = (extract<31:0>(v3461) + extract<31:0>(v3521))
  t346 = (v3669 & 0x7fffff)
  t347 = (extract<31:0>(v3692) & extract<31:0>(v3521))
  t348 = (v3694 | extract<31:0>(v3667))
  t349 = extract<31:0>(v3645)
  t350 = (v3781 + v3702)
  t351 = extract<63:56>(v3823)
  t352 = extract<55:48>(v3823)
  t353 = extract<47:40>(v3823)
  t354 = extract<39:32>(v3823)
  t355 = extract<31:24>(v3823)
  t356 = extract<23:16>(v3823)
  t357 = extract<15:8>(v3823)
  t358 = extract<31:0>(v5277)
  t359 = extract<31:0>(v5348)
  t360 = extract<31:0>(v5415)
  t361 = extract<63:56>(v5445)
  t362 = extract<55:48>(v5445)
  t363 = extract<47:40>(v5445)
  t364 = extract<39:32>(v5445)
  t365 = extract<31:24>(v5445)
  t366 = extract<23:16>(v5445)
  t367 = extract<15:8>(v5445)
  t368 = extract<63:56>(v5483)
  t369 = extract<55:48>(v5483)
  t370 = extract<47:40>(v5483)
  t371 = extract<39:32>(v5483)
  t372 = extract<31:24>(v5483)
  t373 = extract<23:16>(v5483)
  t374 = extract<15:8>(v5483)
  t375 = extract<31:0>(v5584)
  t376 = extract<63:56>(v5663)
  t377 = extract<55:48>(v5663)
  t378 = extract<47:40>(v5663)
  t379 = extract<39:32>(v5663)
  t380 = extract<31:24>(v5663)
  t381 = extract<23:16>(v5663)
  t382 = extract<15:8>(v5663)
  t383 = (0x1 & ((v5563 == 1) ? 0x1 : 0x0))
  t384 = zext<?>(v5685)
  t385 = extract<31:0>(v5704)
  t386 = (extract<31:0>(v5683) & v5686)
  t387 = extract<63:56>(v5733)
  t388 = extract<55:48>(v5733)
  t389 = extract<47:40>(v5733)
  t390 = extract<39:32>(v5733)
  t391 = extract<31:24>(v5732)
  t392 = extract<23:16>(v5732)
  t393 = extract<15:8>(v5732)
  t394 = extract<63:56>(v5762)
  t395 = extract<55:48>(v5762)
  t396 = extract<47:40>(v5762)
  t397 = extract<39:32>(v5762)
  t398 = extract<31:24>(v5762)
  t399 = extract<23:16>(v5762)
  t400 = extract<15:8>(v5762)
  t401 = extract<31:0>(v5831)
  t402 = extract<31:0>(v5903)
  t403 = extract<31:0>(v5977)
  t404 = extract<31:0>(v6114)
  t405 = (v6153 - v6160)
  t406 = extract<31:0>(v6198)
  t407 = extract<63:56>(v6259)
  t408 = extract<55:48>(v6259)
  t409 = extract<47:40>(v6259)
  t410 = extract<39:32>(v6259)
  t411 = extract<31:24>(v6259)
  t412 = extract<23:16>(v6259)
  t413 = extract<15:8>(v6259)
  t414 = extract<63:56>(v7078)
  t415 = extract<55:48>(v7078)
  t416 = extract<47:40>(v7078)
  t417 = extract<39:32>(v7078)
  t418 = extract<31:24>(v7078)
  t419 = extract<23:16>(v7078)
  t420 = extract<15:8>(v7078)
  t421 = extract<63:56>(v7124)
  t422 = extract<55:48>(v7124)
  t423 = extract<47:40>(v7124)
  t424 = extract<39:32>(v7124)
  t425 = extract<31:24>(v7124)
  t426 = extract<23:16>(v7124)
  t427 = extract<15:8>(v7124)
  t428 = extract<63:56>(v7049)
  t429 = extract<55:48>(v7049)
  t430 = extract<47:40>(v7049)
  t431 = extract<39:32>(v7049)
  t432 = extract<31:24>(v7049)
  t433 = extract<23:16>(v7049)
  t434 = extract<15:8>(v7049)
  t435 = extract<63:56>(v7311)
  t436 = extract<55:48>(v7311)
  t437 = extract<47:40>(v7311)
  t438 = extract<39:32>(v7311)
  t439 = extract<31:24>(v7311)
  t440 = extract<23:16>(v7311)
  t441 = extract<15:8>(v7311)
  t442 = extract<63:56>(v7355)
  t443 = extract<55:48>(v7355)
  t444 = extract<47:40>(v7355)
  t445 = extract<39:32>(v7355)
  t446 = extract<31:24>(v7355)
  t447 = extract<23:16>(v7355)
  t448 = extract<15:8>(v7355)
  t449 = extract<63:56>(v7421)
  t450 = extract<55:48>(v7421)
  t451 = extract<47:40>(v7421)
  t452 = extract<39:32>(v7421)
  t453 = extract<31:24>(v7421)
  t454 = extract<23:16>(v7421)
  t455 = extract<15:8>(v7421)
  t456 = (0x4c & ((v7120 == 0) ? 0x1 : 0x0))
  t457 = zext<?>(v7528)
  t458 = extract<63:56>(v7678)
  t459 = extract<55:48>(v7678)
  t460 = extract<47:40>(v7678)
  t461 = extract<39:32>(v7678)
  t462 = extract<31:24>(v7678)
  t463 = extract<23:16>(v7678)
  t464 = extract<15:8>(v7678)
  t465 = extract<63:56>(v7725)
  t466 = extract<55:48>(v7725)
  t467 = extract<47:40>(v7725)
  t468 = extract<39:32>(v7725)
  t469 = extract<31:24>(v7725)
  t470 = extract<23:16>(v7725)
  t471 = extract<15:8>(v7725)
  t472 = extract<63:56>(v7787)
  t473 = extract<55:48>(v7787)
  t474 = extract<47:40>(v7787)
  t475 = extract<39:32>(v7787)
  t476 = extract<31:24>(v7787)
  t477 = extract<23:16>(v7787)
  t478 = extract<15:8>(v7787)
  t479 = extract<63:56>(v7810)
  t480 = extract<55:48>(v7810)
  t481 = extract<47:40>(v7810)
  t482 = extract<39:32>(v7810)
  t483 = extract<31:24>(v7810)
  t484 = extract<23:16>(v7810)
  t485 = extract<15:8>(v7810)
  t486 = extract<63:56>(v7994)
  t487 = extract<55:48>(v7994)
  t488 = extract<47:40>(v7994)
  t489 = extract<39:32>(v7994)
  t490 = extract<31:24>(v7994)
  t491 = extract<23:16>(v7994)
  t492 = extract<15:8>(v7994)
  t493 = extract<63:56>(v8180)
  t494 = extract<55:48>(v8180)
  t495 = extract<47:40>(v8180)
  t496 = extract<39:32>(v8180)
  t497 = extract<31:24>(v8180)
  t498 = extract<23:16>(v8180)
  t499 = extract<15:8>(v8180)
  t500 = extract<63:56>(v8219)
  t501 = extract<55:48>(v8219)
  t502 = extract<47:40>(v8219)
  t503 = extract<39:32>(v8219)
  t504 = extract<31:24>(v8219)
  t505 = extract<23:16>(v8219)
  t506 = extract<15:8>(v8219)
  t507 = extract<63:56>(v8268)
  t508 = extract<55:48>(v8268)
  t509 = extract<47:40>(v8268)
  t510 = extract<39:32>(v8268)
  t511 = extract<31:24>(v8268)
  t512 = extract<23:16>(v8268)
  t513 = extract<15:8>(v8268)
  t514 = extract<63:56>(v8297)
  t515 = extract<55:48>(v8297)
  t516 = extract<47:40>(v8297)
  t517 = extract<39:32>(v8297)
  t518 = extract<31:24>(v8297)
  t519 = extract<23:16>(v8297)
  t520 = extract<15:8>(v8297)
  t521 = extract<7:0>(v8450)
  t522 = (0x2 * extract<7:0>(v8450))
  t523 = (0x3 * extract<7:0>(v8450))
  t524 = (0x4 * extract<7:0>(v8450))
  t525 = (0x5 * extract<7:0>(v8450))
  t526 = (0x6 * extract<7:0>(v8450))
  t527 = (0x7 * extract<7:0>(v8450))
  t528 = (0x8 * extract<7:0>(v8450))
  t529 = (0x9 * extract<7:0>(v8450))
  t530 = (0xa * extract<7:0>(v8450))
  t531 = (0xb * extract<7:0>(v8450))
  t532 = (0xc * extract<7:0>(v8450))
  t533 = (0xd * extract<7:0>(v8450))
  t534 = (0xe * extract<7:0>(v8450))
  t535 = (0xf * extract<7:0>(v8450))
  t536 = (0x10 * extract<7:0>(v8450))
  t537 = (0x11 * extract<7:0>(v8450))
  t538 = (0x12 * extract<7:0>(v8450))
  t539 = (0x13 * extract<7:0>(v8450))
  t540 = (0x14 * extract<7:0>(v8450))
  t541 = (0x15 * extract<7:0>(v8450))
  t542 = (0x16 * extract<7:0>(v8450))
  t543 = (0x17 * extract<7:0>(v8450))
  t544 = (0x18 * extract<7:0>(v8450))
  t545 = (0x19 * extract<7:0>(v8450))
  t546 = (0x1a * extract<7:0>(v8450))
  t547 = (0x1b * extract<7:0>(v8450))
  t548 = (0x1c * extract<7:0>(v8450))
  t549 = (0x1d * extract<7:0>(v8450))
  t550 = (0x1e * extract<7:0>(v8450))
  t551 = (0x1f * extract<7:0>(v8450))
  t552 = (0x20 * extract<7:0>(v8450))
  t553 = (0x21 * extract<7:0>(v8450))
  t554 = (0x22 * extract<7:0>(v8450))
  t555 = (0x23 * extract<7:0>(v8450))
  t556 = (0x24 * extract<7:0>(v8450))
  t557 = (0x25 * extract<7:0>(v8450))
  t558 = (0x26 * extract<7:0>(v8450))
  t559 = (0x27 * extract<7:0>(v8450))
  t560 = (0x28 * extract<7:0>(v8450))
  t561 = (0x29 * extract<7:0>(v8450))
  t562 = (0x2a * extract<7:0>(v8450))
  t563 = (0x2b * extract<7:0>(v8450))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1400637df: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14068830b: mov rbp, rsp
    rbp = v2770;

    // 0x140688315: mov r9, qword ptr [r12 + 0xa8]
    r9 = v2315;

    // 0x14068831d: mov r11, qword ptr [r12 + 0x198]
    r11 = v2731;

    // 0x14068833c: mov rcx, rax
    rcx = v2807;

    // 0x14068839b: add r10, rsi
    r10 = v2924;

    // 0x1406883c8: mov rcx, rax
    rcx = v2807;

    // 0x1406883e6: add rsi, rdi
    rsi = v3000;

    // 0x14068840e: mov rdx, qword ptr [r12 + 0xf0]
    rdx = v2406;

    // 0x140688419: add rdi, rcx
    rdi = v3071;

    // 0x14068842a: mov rdi, rdx
    rdi = v3069;

    // 0x140688431: mov rcx, rdx
    rcx = v3069;

    // 0x140688437: mov r8, qword ptr [r12 + 0x100]
    r8 = v2055;

    // 0x14068843f: and rax, r8
    rax = t1;

    // 0x14068844a: shr r8, 0x2a
    r8 = t2;

    // 0x140688452: add r8, rdx
    r8 = v3138;

    // 0x140688467: mov r11, r8
    r11 = v3153;

    // 0x140688472: add r8, rax
    r8 = v3182;

    // 0x140688478: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x140688483: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x14068848c: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x14068849e: mov rax, qword ptr [r12 + 0x50]
    rax = v2054;

    // 0x1406884a3: mov rcx, qword ptr [r12 + 0x88]
    rcx = v2058;

    // 0x1406884b2: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2390;

    // 0x1406884be: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v2051;

    // 0x1406884cd: mov rcx, qword ptr [r12 + 0xf8]
    rcx = v2053;

    // 0x1406884dc: mov rcx, qword ptr [r12 + 0x120]
    rcx = v2057;

    // 0x1406884e8: mov rcx, qword ptr [r12 + 0x158]
    rcx = v2059;

    // 0x1406884f4: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2049;

    // 0x140688518: lea r9d, [r8 + rax]
    r9 = t3;

    // 0x14068851c: mov r15d, r9d
    r15 = t3;

    // 0x14068851f: sub r9d, ecx
    r9 = t3;

    // 0x140688522: mov rcx, rax
    rcx = v3271;

    // 0x140688525: shr rcx, 0x16
    rcx = t4;

    // 0x140688529: mov rdi, r8
    rdi = v3203;

    // 0x14068853c: and r15d, ecx
    r15 = t5;

    // 0x14068853f: and r9d, ecx
    r9 = t6;

    // 0x140688542: mov r10, rax
    r10 = v3271;

    // 0x140688545: shr r10, 0x17
    r10 = t7;

    // 0x140688549: mov rdx, r8
    rdx = v3203;

    // 0x14068855d: add edx, r10d
    rdx = t8;

    // 0x140688566: seta r14b
    r14 = t9;

    // 0x140688572: add edx, r14d
    rdx = t10;

    // 0x140688575: mov r15d, edx
    r15 = t10;

    // 0x140688578: and r15d, ecx
    r15 = t11;

    // 0x14068857b: sub edx, edi
    rdx = t10;

    // 0x14068857d: sub edx, ebx
    rdx = t10;

    // 0x14068857f: mov r13d, edx
    r13 = t10;

    // 0x140688582: and r13d, ecx
    r13 = t12;

    // 0x140688585: shl rdx, 0x17
    rdx = t13;

    // 0x140688589: or rdx, r9
    rdx = t14;

    // 0x140688590: mov r9, r8
    r9 = v3203;

    // 0x14068859a: mov r11, rax
    r11 = v3271;

    // 0x14068859d: shr rax, 0x2d
    rax = t15;

    // 0x1406885a8: shr r11, 0x2e
    r11 = t16;

    // 0x1406885b1: seta cl
    rcx = t17;

    // 0x1406885b4: add r10d, r14d
    r10 = t18;

    // 0x1406885c0: sete al
    rax = t19;

    // 0x1406885c3: and eax, r14d
    rax = t20;

    // 0x1406885c6: or eax, ecx
    rax = t21;

    // 0x1406885ea: add r9d, r11d
    r9 = t22;

    // 0x1406885ed: add r9d, eax
    r9 = t23;

    // 0x1406885f0: sub r9d, r10d
    r9 = t23;

    // 0x1406885fd: and rax, rdx
    rax = t24;

    // 0x140688600: shl r9, 0x2e
    r9 = t25;

    // 0x140688604: or rax, r9
    rax = t26;

    // 0x140688615: sub rax, r9
    rax = t27;

    // 0x140688618: mov rdi, qword ptr [rbp - 0x10]
    rdi = v2852;

    // 0x14068862d: mov rbx, qword ptr [rbp - 0x48]
    rbx = v2794;

    // 0x140688642: mov rdx, qword ptr [rbp - 0x28]
    rdx = v3258;

    // 0x140688657: mov rdx, qword ptr [rbp - 0x78]
    rdx = v3286;

    // 0x140688661: sub rdx, rax
    rdx = v3912;

    // 0x140688671: mov r10, rcx
    r10 = v3930;

    // 0x140688674: mov rcx, qword ptr [rbp - 0x18]
    rcx = v2792;

    // 0x14068868b: mov r11, rcx
    r11 = v3942;

    // 0x14068869b: imul rcx, qword ptr [rbp - 0x30]
    rcx = v3971;

    // 0x1406886d0: add rax, r9
    rax = v3841;

    // 0x1406886e4: add r9, rsi
    r9 = v4054;

    // 0x1406886eb: sub rdx, rsi
    rdx = v4062;

    // 0x1406886fb: mov rsi, rax
    rsi = v4103;

    // 0x140688703: mov rdx, qword ptr [rbp - 0x20]
    rdx = v3069;

    // 0x140688707: mov rdi, rdx
    rdi = v4115;

    // 0x14068871b: mov rcx, r9
    rcx = v4140;

    // 0x140688729: mov rax, r12
    rax = v4153;

    // 0x14068873b: add rax, r11
    rax = v4166;

    // 0x14068873e: mov r14, rax
    r14 = v4181;

    // 0x140688741: add rax, rcx
    rax = v4146;

    // 0x14068879d: mov r15, rsi
    r15 = v4249;

    // 0x1406887e3: mov r11, qword ptr [rbp - 0x20]
    r11 = v3069;

    // 0x1406887e7: mov rdi, r11
    rdi = v4443;

    // 0x14068880c: mov rcx, rsi
    rcx = v4249;

    // 0x140688865: mov rsi, rax
    rsi = v4663;

    // 0x140688879: mov r9, qword ptr [rbp - 0x48]
    r9 = v2794;

    // 0x14068889a: mov rax, qword ptr [rbp - 0x78]
    rax = v3286;

    // 0x1406888a1: mov rdi, rdx
    rdi = v4719;

    // 0x1406888c0: sub rdx, rcx
    rdx = v4766;

    // 0x1406888d5: add rsi, rdi
    rsi = v4736;

    // 0x1406888d8: add rsi, rcx
    rsi = v4800;

    // 0x1406888e5: mov r13, r11
    r13 = v4443;

    // 0x1406888e8: mov r8, r11
    r8 = v4443;

    // 0x1406888eb: xor r8, rdi
    r8 = v4816;

    // 0x1406888f2: mov rdx, r8
    rdx = v4829;

    // 0x1406888fc: mov rbx, r9
    rbx = v4685;

    // 0x140688903: mov r14, r8
    r14 = v4829;

    // 0x140688921: mov r8, r11
    r8 = v4443;

    // 0x140688924: xor r8, rdi
    r8 = v4892;

    // 0x14068892b: mov rdx, r8
    rdx = v4903;

    // 0x140688932: mov r9, r8
    r9 = v4903;

    // 0x140688942: mov r11, r9
    r11 = v4936;

    // 0x14068894f: mov r9, r13
    r9 = v4818;

    // 0x140688952: xor r9, r10
    r9 = v4945;

    // 0x140688959: mov rdx, r9
    rdx = v4956;

    // 0x140688960: mov r8, r9
    r8 = v4956;

    // 0x140688985: mov r9, r13
    r9 = v4818;

    // 0x140688988: xor r9, rdi
    r9 = v5011;

    // 0x14068898f: mov rdx, r9
    rdx = v5022;

    // 0x140688996: mov r10, r9
    r10 = v5022;

    // 0x1406889a0: shr r10, cl
    r10 = v5039;

    // 0x1406889f1: mov r10, r13
    r10 = v4818;

    // 0x1406889f4: xor r10, r9
    r10 = v5135;

    // 0x1406889fb: mov rdx, r10
    rdx = v5146;

    // 0x140688a02: mov r11, r10
    r11 = v5146;

    // 0x140688a19: mov rcx, qword ptr [rbp - 0x70]
    rcx = v3079;

    // 0x140688a3d: mov rax, qword ptr [rbp - 0xa8]
    rax = v4035;

    // 0x140688a44: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v4210;

    // 0x140688a5d: mov r12, rax
    r12 = v5238;

    // 0x140688a71: mov r8, qword ptr [rbp - 0x68]
    r8 = v3338;

    // 0x140688a75: mov r10, r8
    r10 = v5260;

    // 0x140688a78: xor r10, rdi
    r10 = t28;

    // 0x140688a7b: imul r10, rdi
    r10 = t29;

    // 0x140688a7f: mov rdx, r10
    rdx = v5271;

    // 0x140688a82: shr rdx, 0x3c
    rdx = t30;

    // 0x140688a86: mov r13, rbx
    r13 = v4844;

    // 0x140688a90: mov r9, r10
    r9 = v5271;

    // 0x140688a95: shr r9, cl
    r9 = t31;

    // 0x140688a98: mov ecx, edx
    rcx = t32;

    // 0x140688a9a: shr r9, cl
    r9 = t33;

    // 0x140688a9d: xor r9, r10
    r9 = t34;

    // 0x140688aaa: mov rbx, r8
    rbx = v5260;

    // 0x140688aad: xor rbx, r11
    rbx = t35;

    // 0x140688ab0: imul rbx, r11
    rbx = t36;

    // 0x140688ab4: mov rdx, rbx
    rdx = v5342;

    // 0x140688ab7: shr rdx, 0x3c
    rdx = t37;

    // 0x140688abb: mov r10, rbx
    r10 = v5342;

    // 0x140688ac0: shr r10, cl
    r10 = t38;

    // 0x140688ac3: mov ecx, edx
    rcx = t39;

    // 0x140688ac5: shr r10, cl
    r10 = t40;

    // 0x140688ac8: imul r9, rdi
    r9 = t41;

    // 0x140688acc: xor r10, rbx
    r10 = t42;

    // 0x140688acf: imul r10, r11
    r10 = t43;

    // 0x140688ad3: xor r10, r9
    r10 = t44;

    // 0x140688ae0: mov r11, r8
    r11 = v5260;

    // 0x140688ae3: xor r11, rdi
    r11 = t45;

    // 0x140688ae6: imul r11, rdi
    r11 = t46;

    // 0x140688aea: mov rdx, r11
    rdx = v5409;

    // 0x140688aed: shr rdx, 0x3c
    rdx = t47;

    // 0x140688af1: mov rbx, r11
    rbx = v5409;

    // 0x140688af6: shr rbx, cl
    rbx = t48;

    // 0x140688af9: mov ecx, edx
    rcx = t49;

    // 0x140688afb: shr rbx, cl
    rbx = t50;

    // 0x140688b08: xor r14, r10
    r14 = t51;

    // 0x140688b12: xor rbx, r11
    rbx = t52;

    // 0x140688b15: imul rbx, rdi
    rbx = t53;

    // 0x140688b19: xor rbx, r9
    rbx = t54;

    // 0x140688b26: xor rcx, rbx
    rcx = t55;

    // 0x140688b29: mov rdi, rcx
    rdi = v5483;

    // 0x140688b37: mov rcx, r13
    rcx = v5284;

    // 0x140688b44: mov r12, qword ptr [rbp - 0x30]
    r12 = v2882;

    // 0x140688b5c: sub r10, r15
    r10 = v5544;

    // 0x140688b5f: imul r10, rdx
    r10 = v5546;

    // 0x140688b63: or r14, rdi
    r14 = t56;

    // 0x140688b66: sete bl
    rbx = t57;

    // 0x140688b73: mov r11, r8
    r11 = v5260;

    // 0x140688b76: xor r11, rdi
    r11 = t58;

    // 0x140688b79: imul r11, rdi
    r11 = t59;

    // 0x140688b7d: mov rdx, r11
    rdx = v5578;

    // 0x140688b80: shr rdx, 0x3c
    rdx = t60;

    // 0x140688b84: mov r14, r11
    r14 = v5578;

    // 0x140688b89: shr r14, cl
    r14 = t61;

    // 0x140688b8c: mov ecx, edx
    rcx = t62;

    // 0x140688b8e: shr r14, cl
    r14 = t63;

    // 0x140688b91: mov rcx, qword ptr [rbp - 0x38]
    rcx = v4074;

    // 0x140688b95: mov rdx, qword ptr [rbp - 0x88]
    rdx = v4225;

    // 0x140688ba0: xor r14, r11
    r14 = t64;

    // 0x140688ba3: imul r14, rdi
    r14 = t65;

    // 0x140688ba7: mov rcx, r12
    rcx = v5524;

    // 0x140688baa: and cl, bl
    rcx = t66;

    // 0x140688bac: xor r14, r9
    r14 = t67;

    // 0x140688bbb: xor rsi, r14
    rsi = t68;

    // 0x140688bc2: sete dl
    rdx = t69;

    // 0x140688bc5: mov r14, rdx
    r14 = v5681;

    // 0x140688bc8: movzx esi, cl
    rsi = t70;

    // 0x140688bd5: xor r8, rdi
    r8 = t71;

    // 0x140688bd8: imul r8, rdi
    r8 = t72;

    // 0x140688bdc: mov rdx, r8
    rdx = v5698;

    // 0x140688bdf: shr rdx, 0x3c
    rdx = t73;

    // 0x140688be3: mov r11, r8
    r11 = v5698;

    // 0x140688be8: shr r11, cl
    r11 = t74;

    // 0x140688beb: mov ecx, edx
    rcx = t75;

    // 0x140688bed: shr r11, cl
    r11 = t76;

    // 0x140688bf0: and r14d, esi
    r14 = t77;

    // 0x140688bfa: xor r11, r8
    r11 = t78;

    // 0x140688bfd: imul r11, rdi
    r11 = t79;

    // 0x140688c01: xor r11, r9
    r11 = t80;

    // 0x140688c0b: add r10, r15
    r10 = v5554;

    // 0x140688c0e: mov rax, r11
    rax = v5762;

    // 0x140688c11: sub rax, r10
    rax = t81;

    // 0x140688c1e: add r13, rax
    r13 = t82;

    // 0x140688c21: imul r13, r14
    r13 = t83;

    // 0x140688c2f: mov r14, qword ptr [rbp - 0xb0]
    r14 = v3273;

    // 0x140688c36: mov r11, r14
    r11 = v5814;

    // 0x140688c39: xor r11, r9
    r11 = t84;

    // 0x140688c3c: imul r11, r9
    r11 = t85;

    // 0x140688c40: mov rdx, r11
    rdx = v5825;

    // 0x140688c43: shr rdx, 0x3c
    rdx = t86;

    // 0x140688c47: mov rsi, qword ptr [rbp - 0x48]
    rsi = v2794;

    // 0x140688c51: mov rdi, r11
    rdi = v5825;

    // 0x140688c56: shr rdi, cl
    rdi = t87;

    // 0x140688c59: mov ecx, edx
    rcx = t88;

    // 0x140688c5b: shr rdi, cl
    rdi = t89;

    // 0x140688c5e: add r13, r10
    r13 = t90;

    // 0x140688c6b: mov rbx, r14
    rbx = v5814;

    // 0x140688c6e: xor rbx, r10
    rbx = t91;

    // 0x140688c71: imul rbx, r10
    rbx = t92;

    // 0x140688c75: mov rdx, rbx
    rdx = v5897;

    // 0x140688c78: shr rdx, 0x3c
    rdx = t93;

    // 0x140688c7c: mov r8, rbx
    r8 = v5897;

    // 0x140688c81: shr r8, cl
    r8 = t94;

    // 0x140688c84: mov ecx, edx
    rcx = t95;

    // 0x140688c86: shr r8, cl
    r8 = t96;

    // 0x140688c89: xor rdi, r11
    rdi = t97;

    // 0x140688c8c: imul rdi, r9
    rdi = t98;

    // 0x140688c90: xor r8, rbx
    r8 = t99;

    // 0x140688c93: imul r8, r10
    r8 = t100;

    // 0x140688c97: xor rdi, r8
    rdi = t101;

    // 0x140688ca4: mov r10, r14
    r10 = v5814;

    // 0x140688ca7: xor r10, r9
    r10 = t102;

    // 0x140688caa: imul r10, r9
    r10 = t103;

    // 0x140688cae: mov rdx, r10
    rdx = v5971;

    // 0x140688cb1: shr rdx, 0x3c
    rdx = t104;

    // 0x140688cb5: mov r11, r10
    r11 = v5971;

    // 0x140688cba: shr r11, cl
    r11 = t105;

    // 0x140688cbd: mov ecx, edx
    rcx = t106;

    // 0x140688cbf: shr r11, cl
    r11 = t107;

    // 0x140688ccc: xor rcx, rdi
    rcx = t108;

    // 0x140688ccf: xor r11, r10
    r11 = t109;

    // 0x140688cd2: imul r11, r9
    r11 = t110;

    // 0x140688cd6: xor r11, r8
    r11 = t111;

    // 0x140688ce3: xor rdx, r11
    rdx = t112;

    // 0x140688ce8: mov r15, rsi
    r15 = v5838;

    // 0x140688ceb: mov r9, qword ptr [rbp - 0x10]
    r9 = v2852;

    // 0x140688cfc: sub rdi, r13
    rdi = t113;

    // 0x140688d0a: or rdx, rcx
    rdx = t114;

    // 0x140688d0d: sete bl
    rbx = t115;

    // 0x140688d1d: mov r10, r14
    r10 = v5814;

    // 0x140688d20: xor r10, r9
    r10 = t116;

    // 0x140688d23: imul r10, r9
    r10 = t117;

    // 0x140688d27: mov rdx, r10
    rdx = v6108;

    // 0x140688d2a: shr rdx, 0x3c
    rdx = t118;

    // 0x140688d2e: mov r11, r10
    r11 = v6108;

    // 0x140688d33: shr r11, cl
    r11 = t119;

    // 0x140688d36: mov ecx, edx
    rcx = t120;

    // 0x140688d38: shr r11, cl
    r11 = t121;

    // 0x140688d3b: xor r11, r10
    r11 = t122;

    // 0x140688d3e: imul r11, r9
    r11 = t123;

    // 0x140688d42: xor r11, r8
    r11 = t124;

    // 0x140688d54: sete dl
    rdx = t125;

    // 0x140688d57: mov rsi, rdx
    rsi = v6177;

    // 0x140688d64: mov rcx, r14
    rcx = v5814;

    // 0x140688d67: xor rcx, r9
    rcx = t126;

    // 0x140688d6a: imul rcx, r9
    rcx = t127;

    // 0x140688d6e: mov rdx, rcx
    rdx = v6192;

    // 0x140688d71: shr rdx, 0x3c
    rdx = t128;

    // 0x140688d75: mov r14, rcx
    r14 = v6192;

    // 0x140688d78: mov r10, rcx
    r10 = v6192;

    // 0x140688d7d: shr r14, cl
    r14 = t129;

    // 0x140688d80: mov ecx, edx
    rcx = t130;

    // 0x140688d82: shr r14, cl
    r14 = t131;

    // 0x140688d8e: xor r14, r10
    r14 = t132;

    // 0x140688d91: imul r14, r9
    r14 = t133;

    // 0x140688d95: xor r14, r8
    r14 = t134;

    // 0x140688d9f: mov rax, r14
    rax = v6259;

    // 0x140688da2: sub rax, r13
    rax = t135;

    // 0x140688da5: sub rax, rdi
    rax = v6279;

    // 0x140688db2: add r8, rax
    r8 = t136;

    // 0x140688db5: mov r14, qword ptr [rbp - 0x70]
    r14 = v5221;

    // 0x140688db9: mov r10, r14
    r10 = v6305;

    // 0x140688dc6: xor r10, rsi
    r10 = v6309;

    // 0x140688dcd: mov rdx, r10
    rdx = v6318;

    // 0x140688ddb: mov r9, r10
    r9 = v6318;

    // 0x140688de8: xor r9, r10
    r9 = v6318;

    // 0x140688df9: mov rbx, r14
    rbx = v6305;

    // 0x140688dfc: mov rsi, r14
    rsi = v6305;

    // 0x140688dff: xor rbx, r11
    rbx = v6379;

    // 0x140688e06: mov rdx, rbx
    rdx = v6392;

    // 0x140688e0d: mov r10, rbx
    r10 = v6392;

    // 0x140688e1a: xor r10, rbx
    r10 = v6392;

    // 0x140688e3b: mov r11, r14
    r11 = v6305;

    // 0x140688e3e: xor r11, r9
    r11 = v6452;

    // 0x140688e45: mov rdx, r11
    rdx = v6463;

    // 0x140688e4c: mov r14, r11
    r14 = v6463;

    // 0x140688e59: xor r14, r11
    r14 = v6463;

    // 0x140688e78: mov r14, qword ptr [rbp - 0x40]
    r14 = v3876;

    // 0x140688e83: add r9, r13
    r9 = v5878;

    // 0x140688e90: sub r11, r9
    r11 = t137;

    // 0x140688eb1: mov r15, rsi
    r15 = v6383;

    // 0x140688eb4: xor r15, r14
    r15 = v6591;

    // 0x140688ebb: mov rdx, r15
    rdx = v6602;

    // 0x140688ec2: mov r12, r15
    r12 = v6602;

    // 0x140688ecf: xor r12, r15
    r12 = v6602;

    // 0x140688ef3: mov r14, rdx
    r14 = v6669;

    // 0x140688f00: mov r15, rsi
    r15 = v6383;

    // 0x140688f03: xor r15, rbx
    r15 = v6678;

    // 0x140688f0a: mov rdx, r15
    rdx = v6689;

    // 0x140688f11: mov rsi, r15
    rsi = v6689;

    // 0x140688f1e: xor rsi, r15
    rsi = v6689;

    // 0x140688f2f: mov rax, rsi
    rax = v6733;

    // 0x140688f32: sub rax, r13
    rax = t138;

    // 0x140688f35: sub rax, rdi
    rax = v6753;

    // 0x140688f38: sub rax, r8
    rax = v6761;

    // 0x140688f3b: sub rax, r11
    rax = v6769;

    // 0x140688f48: add rcx, rax
    rcx = t139;

    // 0x140688f4b: mov r8, qword ptr [rbp - 0xf0]
    r8 = v3219;

    // 0x140688f52: add r9, r8
    r9 = t140;

    // 0x140688f55: add r9, r11
    r9 = v6797;

    // 0x140688f5c: mov r15, r14
    r15 = v6676;

    // 0x140688f63: add r9, rcx
    r9 = v6805;

    // 0x140688f66: mov rdx, qword ptr [rbp - 0x50]
    rdx = v3232;

    // 0x140688f6a: mov rbx, qword ptr [rbp - 0xd0]
    rbx = v3312;

    // 0x140688f71: sub rdx, rbx
    rdx = t141;

    // 0x140688f74: mov al, byte ptr [rbp - 0x80]
    rax = t142;

    // 0x140688f77: or al, byte ptr [rbp - 1]
    rax = t142;

    // 0x140688f84: mov r12, qword ptr [rbp - 0x100]
    r12 = v5733;

    // 0x140688f8b: or rax, r12
    rax = v6879;

    // 0x140688f8e: imul rax, rdx
    rax = t143;

    // 0x140688f92: add rbx, rax
    rbx = t144;

    // 0x140688f95: mov r10, qword ptr [rbp - 0x58]
    r10 = v3325;

    // 0x140688f99: sub r10, rbx
    r10 = t145;

    // 0x140688f9c: mov r14, qword ptr [rbp - 0x68]
    r14 = v6064;

    // 0x140688fa4: add rax, r10
    rax = v6888;

    // 0x140688fa7: sub rdx, rax
    rdx = t146;

    // 0x140688fb4: mov r13, qword ptr [rbp - 0x48]
    r13 = v2794;

    // 0x140688fbb: mov rdi, qword ptr [rbp - 0x78]
    rdi = v3286;

    // 0x140688fbf: mov rcx, rdi
    rcx = v6943;

    // 0x140688fc2: sub rcx, rbx
    rcx = t147;

    // 0x140688fc5: add rcx, rax
    rcx = t148;

    // 0x140688fc8: mov rax, rdx
    rax = v6924;

    // 0x140688fcb: mov r11, rdx
    r11 = v6924;

    // 0x140688fce: mov rsi, qword ptr [rbp - 0x10]
    rsi = v6230;

    // 0x140688fd6: sub rcx, r10
    rcx = v6955;

    // 0x140688fd9: sub rcx, rax
    rcx = v6973;

    // 0x140688fe6: add rdx, rcx
    rdx = t149;

    // 0x140688fe9: add r10, rbx
    r10 = v6892;

    // 0x140688fec: mov rcx, r11
    rcx = v6965;

    // 0x140688fef: sub rcx, rax
    rcx = v7007;

    // 0x140688ff2: add r10, rax
    r10 = v6999;

    // 0x140688ffa: sub rcx, rdx
    rcx = v7009;

    // 0x140688ffd: add r10, rdx
    r10 = v7017;

    // 0x140689004: add r10, rcx
    r10 = v7037;

    // 0x140689014: mov rax, qword ptr [rbp - 0x60]
    rax = v3245;

    // 0x140689018: sub rax, r15
    rax = t150;

    // 0x140689025: add rcx, rax
    rcx = t151;

    // 0x14068902f: mov rax, qword ptr [rbp - 0x38]
    rax = v5663;

    // 0x140689033: or rax, qword ptr [rbp - 0x90]
    rax = t152;

    // 0x14068903a: mov r11, rsi
    r11 = v6967;

    // 0x14068903d: or r11, r14
    r11 = v6910;

    // 0x140689040: or rax, qword ptr [rbp - 0x98]
    rax = t153;

    // 0x140689051: lea rcx, [rax + r9 + 0x6d56]
    rcx = t154;

    // 0x140689060: mov rax, qword ptr [rbp - 0xd8]
    rax = v2673;

    // 0x140689086: mov r10, r13
    r10 = v6934;

    // 0x140689089: mov rax, qword ptr [rbp - 0x28]
    rax = v3258;

    // 0x1406890a1: mov rax, qword ptr [rbp - 0x20]
    rax = v3069;

    // 0x1406890a5: mov rsi, qword ptr [rbp - 0x18]
    rsi = v4719;

    // 0x1406890a9: sub rsi, rax
    rsi = v7220;

    // 0x1406890ac: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v5526;

    // 0x1406890b3: imul rsi, rdx
    rsi = v7222;

    // 0x1406890c8: add rax, rsi
    rax = v7232;

    // 0x1406890ed: mov r13, r12
    r13 = v6879;

    // 0x1406890f0: imul rcx, r12
    rcx = t155;

    // 0x1406890fb: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v5238;

    // 0x140689106: lea rax, [r8 + r14]
    rax = v6795;

    // 0x14068911e: imul rsi, r12
    rsi = t156;

    // 0x14068913e: add rsi, r9
    rsi = v7376;

    // 0x140689141: mov rax, rdx
    rax = v7230;

    // 0x140689144: imul rsi, rdx
    rsi = v7378;

    // 0x14068915f: imul rdx, r12
    rdx = t157;

    // 0x140689167: or r13, rax
    r13 = t158;

    // 0x140689195: mov rsi, rcx
    rsi = v7326;

    // 0x140689198: mov rcx, qword ptr [rbp - 0x28]
    rcx = v7199;

    // 0x1406891a4: sub r15, rsi
    r15 = v7484;

    // 0x1406891b4: mov bl, byte ptr [rbp - 0x98]
    rbx = t159;

    // 0x1406891ba: or bl, byte ptr [rbp - 1]
    rbx = t159;

    // 0x1406891bd: mov rax, qword ptr [rbp - 0x80]
    rax = v6859;

    // 0x1406891c1: and al, bl
    rax = t160;

    // 0x1406891c3: movzx r8d, al
    r8 = t161;

    // 0x1406891c7: imul rdi, r13
    rdi = t162;

    // 0x1406891cb: mov rax, r11
    rax = v7108;

    // 0x1406891d2: mov r15, r11
    r15 = v7108;

    // 0x1406891d5: mov r11, qword ptr [rbp - 0x30]
    r11 = v6558;

    // 0x1406891d9: or r15, r11
    r15 = v7551;

    // 0x1406891dc: mov rbx, qword ptr [rbp - 0x40]
    rbx = v6676;

    // 0x1406891e0: or r15, rbx
    r15 = v7560;

    // 0x1406891e3: sub rcx, rsi
    rcx = v7478;

    // 0x1406891e6: sub rcx, rdi
    rcx = t163;

    // 0x1406891f1: or r15, r8
    r15 = v7530;

    // 0x1406891f4: or r8, rax
    r8 = v7530;

    // 0x1406891f7: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v7078;

    // 0x1406891fe: imul r8, rcx
    r8 = t164;

    // 0x140689202: sub rdx, r8
    rdx = t165;

    // 0x14068920f: add rax, rdx
    rax = t166;

    // 0x140689216: sub rcx, r8
    rcx = t167;

    // 0x140689219: sub rcx, rax
    rcx = v7642;

    // 0x14068921c: add r8, r12
    r8 = v7616;

    // 0x14068921f: add r8, rax
    r8 = v7658;

    // 0x140689226: add r8, rcx
    r8 = v7666;

    // 0x140689229: mov r11, qword ptr [rbp - 0xd8]
    r11 = v2673;

    // 0x140689234: add rsi, qword ptr [rbp - 0x60]
    rsi = v7167;

    // 0x140689238: add rsi, rdi
    rsi = t168;

    // 0x140689245: add rax, rsi
    rax = t169;

    // 0x140689248: add rax, qword ptr [rbp - 0x28]
    rax = v7717;

    // 0x14068925e: mov rdx, qword ptr [rbp - 0x108]
    rdx = v3299;

    // 0x140689265: sub rdx, rax
    rdx = t170;

    // 0x140689272: add rcx, rdx
    rcx = t171;

    // 0x140689275: imul r15, rcx
    r15 = t172;

    // 0x140689286: add rcx, r15
    rcx = t173;

    // 0x140689290: mov rcx, qword ptr [rbp - 0x20]
    rcx = v7256;

    // 0x140689294: mov r11, qword ptr [rbp - 0x90]
    r11 = v7311;

    // 0x14068929b: add rcx, r11
    rcx = t174;

    // 0x1406892a2: mov rax, qword ptr [rbp - 0xe0]
    rax = v3823;

    // 0x1406892a9: sub rax, rcx
    rax = t175;

    // 0x1406892b8: mov r15, qword ptr [rbp - 0xe8]
    r15 = v3351;

    // 0x1406892bf: sub r12, r15
    r12 = t176;

    // 0x1406892c2: imul r12, r13
    r12 = t177;

    // 0x1406892c6: mov rcx, qword ptr [rbp - 0x70]
    rcx = v5221;

    // 0x1406892ca: sub rcx, r15
    rcx = t176;

    // 0x1406892cd: sub rcx, r12
    rcx = t178;

    // 0x1406892d0: mov rax, rcx
    rax = v7878;

    // 0x1406892d3: mov rdx, qword ptr [rbp - 0x68]
    rdx = v6064;

    // 0x1406892db: add r12, rax
    r12 = v7864;

    // 0x1406892de: sub rcx, rax
    rcx = v7878;

    // 0x1406892e1: add r14, qword ptr [rbp - 0x58]
    r14 = v7355;

    // 0x1406892e5: mov rax, qword ptr [rbp - 0xb0]
    rax = v6259;

    // 0x1406892ec: sub rax, r14
    rax = t179;

    // 0x1406892f9: add r8, rax
    r8 = t180;

    // 0x1406892fc: mov rax, qword ptr [rbp - 0x88]
    rax = v6733;

    // 0x140689303: sub rax, r14
    rax = t181;

    // 0x140689306: mov rbx, qword ptr [rbp - 0x10]
    rbx = v6230;

    // 0x14068930e: sub rax, r8
    rax = v7940;

    // 0x14068931b: add rdi, rax
    rdi = t182;

    // 0x14068931e: sub r9, qword ptr [rbp - 0x50]
    r9 = t183;

    // 0x14068932c: add rsi, r9
    rsi = t184;

    // 0x140689333: add r15, r12
    r15 = t185;

    // 0x14068933d: neg r12
    r12 = t186;

    // 0x140689340: mov rax, r12
    rax = v8013;

    // 0x140689347: sub r9, rsi
    r9 = v7972;

    // 0x140689354: add r14, r9
    r14 = t187;

    // 0x14068935b: sub r9, r14
    r9 = v8027;

    // 0x140689368: add r15, r9
    r15 = t188;

    // 0x14068936b: mov rdx, qword ptr [rbp - 0x30]
    rdx = v6558;

    // 0x140689373: sub r9, r15
    r9 = v8049;

    // 0x140689380: add r9, rbx
    r9 = t189;

    // 0x140689383: sub rcx, rax
    rcx = v7902;

    // 0x14068938a: mov rbx, rdx
    rbx = v8067;

    // 0x14068938d: sub r12, rax
    r12 = v8013;

    // 0x140689390: sub r12, rcx
    r12 = v8105;

    // 0x140689393: mov rdx, qword ptr [rbp - 0x40]
    rdx = v6676;

    // 0x1406893a3: or rdx, rbx
    rdx = v8103;

    // 0x1406893a6: add r11, qword ptr [rbp - 0x18]
    r11 = t190;

    // 0x1406893aa: mov rbx, qword ptr [rbp - 0xe0]
    rbx = v7839;

    // 0x1406893b1: add r11, rbx
    r11 = v8142;

    // 0x1406893b4: neg r11
    r11 = t191;

    // 0x1406893bb: add rbx, qword ptr [rbp - 0x20]
    rbx = v7810;

    // 0x1406893bf: add rbx, r11
    rbx = v8172;

    // 0x1406893c2: mov r11, qword ptr [rbp - 0xd8]
    r11 = v2673;

    // 0x1406893d0: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v7994;

    // 0x1406893d7: add rdx, rax
    rdx = v8201;

    // 0x1406893da: add rdx, rcx
    rdx = v8203;

    // 0x1406893dd: add r12, rdx
    r12 = v8211;

    // 0x1406893e7: mov rax, qword ptr [rbp - 0x58]
    rax = v7355;

    // 0x1406893eb: add rax, qword ptr [rbp - 0xc8]
    rax = t192;

    // 0x1406893f2: add rax, r8
    rax = v8240;

    // 0x1406893f5: mov rcx, rax
    rcx = v8248;

    // 0x140689402: add rax, rcx
    rax = t193;

    // 0x140689405: add rax, rdi
    rax = v8260;

    // 0x140689420: add rax, qword ptr [rbp - 0xb8]
    rax = t194;

    // 0x14068942e: mov r12, r11
    r12 = v8188;

    // 0x140689431: add r10, qword ptr [rbp - 0x78]
    r10 = v3286;

    // 0x14068943c: add r10, qword ptr [rbp - 0x50]
    r10 = t195;

    // 0x140689440: add r10, rsi
    r10 = v8334;

    // 0x140689443: add r10, r14
    r10 = v8342;

    // 0x140689446: add r10, r15
    r10 = v8350;

    // 0x140689449: add r10, r9
    r10 = v8358;

    // 0x140689456: add rax, r10
    rax = t196;

    // 0x140689459: add rax, qword ptr [rbp - 0xd0]
    rax = t197;

    // 0x140689467: pop rbp
    rbp = v2057;

    // 0x14038dcd8: mov rsp, r12
    rsp = v8316;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7049;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7678;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v7725;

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
    r9 = v7787;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v8180;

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
    rdx = v8219;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14038dce8: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t198;
    *(uint8_t*)0x7fff001fee4e = t199;
    *(uint8_t*)0x7fff001fee4d = t200;
    *(uint8_t*)0x7fff001fee4c = t201;
    *(uint8_t*)0x7fff001fee4b = t202;
    *(uint8_t*)0x7fff001fee4a = t203;
    *(uint8_t*)0x7fff001fee49 = t204;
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
    *(uint8_t*)0x7fff001fee77 = t205;
    *(uint8_t*)0x7fff001fee76 = t206;
    *(uint8_t*)0x7fff001fee75 = t207;
    *(uint8_t*)0x7fff001fee74 = t208;
    *(uint8_t*)0x7fff001fee73 = t209;
    *(uint8_t*)0x7fff001fee72 = t210;
    *(uint8_t*)0x7fff001fee71 = t211;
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
    *(uint8_t*)0x7fff001fee97 = t212;
    *(uint8_t*)0x7fff001fee96 = t213;
    *(uint8_t*)0x7fff001fee95 = t214;
    *(uint8_t*)0x7fff001fee94 = t215;
    *(uint8_t*)0x7fff001fee93 = t216;
    *(uint8_t*)0x7fff001fee92 = t217;
    *(uint8_t*)0x7fff001fee91 = t218;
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
    *(uint8_t*)0x7fff001feecf = t219;
    *(uint8_t*)0x7fff001feece = t220;
    *(uint8_t*)0x7fff001feecd = t221;
    *(uint8_t*)0x7fff001feecc = t222;
    *(uint8_t*)0x7fff001feecb = t223;
    *(uint8_t*)0x7fff001feeca = t224;
    *(uint8_t*)0x7fff001feec9 = t225;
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
    *(uint8_t*)0x7fff001fee27 = t226;
    *(uint8_t*)0x7fff001fee26 = t227;
    *(uint8_t*)0x7fff001fee25 = t228;
    *(uint8_t*)0x7fff001fee24 = t229;
    *(uint8_t*)0x7fff001fee23 = t230;
    *(uint8_t*)0x7fff001fee22 = t231;
    *(uint8_t*)0x7fff001fee21 = t232;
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
    *(uint8_t*)0x7fff001fef2f = t233;
    *(uint8_t*)0x7fff001fef2e = t234;
    *(uint8_t*)0x7fff001fef2d = t235;
    *(uint8_t*)0x7fff001fef2c = t236;
    *(uint8_t*)0x7fff001fef2b = t237;
    *(uint8_t*)0x7fff001fef2a = t238;
    *(uint8_t*)0x7fff001fef29 = t239;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t240;
    *(uint8_t*)0x7fff001fef3e = t241;
    *(uint8_t*)0x7fff001fef3d = t242;
    *(uint8_t*)0x7fff001fef3c = t243;
    *(uint8_t*)0x7fff001fef3b = t244;
    *(uint8_t*)0x7fff001fef3a = t245;
    *(uint8_t*)0x7fff001fef39 = t246;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t247;
    *(uint8_t*)0x7fff001fef46 = t248;
    *(uint8_t*)0x7fff001fef45 = t249;
    *(uint8_t*)0x7fff001fef44 = t250;
    *(uint8_t*)0x7fff001fef43 = t251;
    *(uint8_t*)0x7fff001fef42 = t252;
    *(uint8_t*)0x7fff001fef41 = t253;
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
    *(uint8_t*)0x7fff001fef67 = t254;
    *(uint8_t*)0x7fff001fef66 = t255;
    *(uint8_t*)0x7fff001fef65 = t256;
    *(uint8_t*)0x7fff001fef64 = t257;
    *(uint8_t*)0x7fff001fef63 = t258;
    *(uint8_t*)0x7fff001fef62 = t259;
    *(uint8_t*)0x7fff001fef61 = t260;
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
    *(uint8_t*)0x7fff001fef97 = t261;
    *(uint8_t*)0x7fff001fef96 = t262;
    *(uint8_t*)0x7fff001fef95 = t263;
    *(uint8_t*)0x7fff001fef94 = t264;
    *(uint8_t*)0x7fff001fef93 = t265;
    *(uint8_t*)0x7fff001fef92 = t266;
    *(uint8_t*)0x7fff001fef91 = t267;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t268;
    *(uint8_t*)0x7fff001fef9e = t269;
    *(uint8_t*)0x7fff001fef9d = t270;
    *(uint8_t*)0x7fff001fef9c = t271;
    *(uint8_t*)0x7fff001fef9b = t272;
    *(uint8_t*)0x7fff001fef9a = t273;
    *(uint8_t*)0x7fff001fef99 = t274;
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
    *(uint8_t*)0x7fff001fefb7 = t275;
    *(uint8_t*)0x7fff001fefb6 = t276;
    *(uint8_t*)0x7fff001fefb5 = t277;
    *(uint8_t*)0x7fff001fefb4 = t278;
    *(uint8_t*)0x7fff001fefb3 = t279;
    *(uint8_t*)0x7fff001fefb2 = t280;
    *(uint8_t*)0x7fff001fefb1 = t281;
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

    // 0x1403a39c7: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1400637f0: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x140063801: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x14068830a: push rbp
    *(uint8_t*)0x7fff001fee37 = t254;
    *(uint8_t*)0x7fff001fee36 = t255;
    *(uint8_t*)0x7fff001fee35 = t256;
    *(uint8_t*)0x7fff001fee34 = t257;
    *(uint8_t*)0x7fff001fee33 = t258;
    *(uint8_t*)0x7fff001fee32 = t259;
    *(uint8_t*)0x7fff001fee31 = t260;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14068835b: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xe4bb930d12d13b92;

    // 0x140688361: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v2852;

    // 0x140688371: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x10c6c92d82e02e68;

    // 0x140688378: mov qword ptr [rbp - 0x30], rdi
    *(uint64_t*)0x7fff001fee00 = v2882;

    // 0x140688386: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x10c6c92d82e02e67;

    // 0x14068838c: mov byte ptr [rbp - 1], cl
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x1406883e2: mov qword ptr [rbp - 0x18], r9
    *(uint64_t*)0x7fff001fee18 = v2792;

    // 0x1406883f6: mov qword ptr [rbp - 0x48], r11
    *(uint8_t*)0x7fff001fedef = 0x54;
    *(uint8_t*)0x7fff001fedee = 0x4d;
    *(uint8_t*)0x7fff001feded = 0x11;
    *(uint8_t*)0x7fff001fedec = 0xfc;
    *(uint8_t*)0x7fff001fedeb = 0x1;
    *(uint8_t*)0x7fff001fedea = 0xdf;
    *(uint8_t*)0x7fff001fede9 = 0xb4;
    *(uint64_t*)0x7fff001fede8 = v2794;

    // 0x14068841c: mov qword ptr [rbp - 0x70], rdi
    *(uint64_t*)0x7fff001fedc0 = v3079;

    // 0x14068842d: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v3069;

    // 0x14068847c: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = 0x96;
    *(uint8_t*)0x7fff001fed46 = 0x29;
    *(uint8_t*)0x7fff001fed45 = 0x49;
    *(uint8_t*)0x7fff001fed44 = 0x33;
    *(uint8_t*)0x7fff001fed43 = 0x36;
    *(uint8_t*)0x7fff001fed42 = 0xf7;
    *(uint8_t*)0x7fff001fed41 = 0x35;
    *(uint64_t*)0x7fff001fed40 = v3219;

    // 0x140688488: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t282;
    *(uint8_t*)0x7fff001fede6 = t283;
    *(uint8_t*)0x7fff001fede5 = t284;
    *(uint8_t*)0x7fff001fede4 = t285;
    *(uint8_t*)0x7fff001fede3 = t286;
    *(uint8_t*)0x7fff001fede2 = t287;
    *(uint8_t*)0x7fff001fede1 = t288;
    *(uint64_t*)0x7fff001fede0 = v3232;

    // 0x140688491: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t289;
    *(uint8_t*)0x7fff001fedd6 = t290;
    *(uint8_t*)0x7fff001fedd5 = t291;
    *(uint8_t*)0x7fff001fedd4 = t292;
    *(uint8_t*)0x7fff001fedd3 = t293;
    *(uint8_t*)0x7fff001fedd2 = t294;
    *(uint8_t*)0x7fff001fedd1 = t295;
    *(uint64_t*)0x7fff001fedd0 = v3245;

    // 0x14068849a: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v3258;

    // 0x1406884ab: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = t296;
    *(uint8_t*)0x7fff001fed86 = t297;
    *(uint8_t*)0x7fff001fed85 = t298;
    *(uint8_t*)0x7fff001fed84 = t299;
    *(uint8_t*)0x7fff001fed83 = t300;
    *(uint8_t*)0x7fff001fed82 = t301;
    *(uint8_t*)0x7fff001fed81 = t302;
    *(uint64_t*)0x7fff001fed80 = v3273;

    // 0x1406884ba: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x1;
    *(uint8_t*)0x7fff001fedbb = 0x40;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x3d;
    *(uint64_t*)0x7fff001fedb8 = v3286;

    // 0x1406884c6: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = t303;
    *(uint8_t*)0x7fff001fed2e = t304;
    *(uint8_t*)0x7fff001fed2d = t305;
    *(uint8_t*)0x7fff001fed2c = t306;
    *(uint8_t*)0x7fff001fed2b = t307;
    *(uint8_t*)0x7fff001fed2a = t308;
    *(uint8_t*)0x7fff001fed29 = t309;
    *(uint64_t*)0x7fff001fed28 = v3299;

    // 0x1406884d5: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = t310;
    *(uint8_t*)0x7fff001fed66 = t311;
    *(uint8_t*)0x7fff001fed65 = t312;
    *(uint8_t*)0x7fff001fed64 = t313;
    *(uint8_t*)0x7fff001fed63 = t314;
    *(uint8_t*)0x7fff001fed62 = t315;
    *(uint8_t*)0x7fff001fed61 = t316;
    *(uint64_t*)0x7fff001fed60 = v3312;

    // 0x1406884e4: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = t317;
    *(uint8_t*)0x7fff001fedde = t318;
    *(uint8_t*)0x7fff001feddd = t319;
    *(uint8_t*)0x7fff001feddc = t320;
    *(uint8_t*)0x7fff001feddb = t321;
    *(uint8_t*)0x7fff001fedda = t322;
    *(uint8_t*)0x7fff001fedd9 = t323;
    *(uint64_t*)0x7fff001fedd8 = v3325;

    // 0x1406884f0: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = t324;
    *(uint8_t*)0x7fff001fedce = t325;
    *(uint8_t*)0x7fff001fedcd = t326;
    *(uint8_t*)0x7fff001fedcc = t327;
    *(uint8_t*)0x7fff001fedcb = t328;
    *(uint8_t*)0x7fff001fedca = t329;
    *(uint8_t*)0x7fff001fedc9 = t330;
    *(uint64_t*)0x7fff001fedc8 = v3338;

    // 0x1406884fc: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = t331;
    *(uint8_t*)0x7fff001fed4e = t332;
    *(uint8_t*)0x7fff001fed4d = t333;
    *(uint8_t*)0x7fff001fed4c = t334;
    *(uint8_t*)0x7fff001fed4b = t335;
    *(uint8_t*)0x7fff001fed4a = t336;
    *(uint8_t*)0x7fff001fed49 = t337;
    *(uint64_t*)0x7fff001fed48 = v3351;

    // 0x14068850d: mov qword ptr [rcx + r10], r14
    *(uint8_t*)0x7fff001ff037 = 0x0;
    *(uint8_t*)0x7fff001ff036 = 0x0;
    *(uint8_t*)0x7fff001ff035 = 0x7f;
    *(uint8_t*)0x7fff001ff034 = 0xff;
    *(uint8_t*)0x7fff001ff033 = 0x0;
    *(uint8_t*)0x7fff001ff032 = 0x1f;
    *(uint8_t*)0x7fff001ff031 = 0xf0;
    *(uint64_t*)0x7fff001ff030 = v2959;

    // 0x140688518: lea r9d, [r8 + rax]
    *(bytes<0>*)<sym> = t338;

    // 0x14068853c: and r15d, ecx
    *(bytes<0>*)<sym> = t339;

    // 0x14068853f: and r9d, ecx
    *(bytes<0>*)<sym> = t339;

    // 0x140688550: mov qword ptr [rbp - 0xd8], r12
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x7f;
    *(uint8_t*)0x7fff001fed5c = 0xff;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x1f;
    *(uint8_t*)0x7fff001fed59 = 0xee;
    *(uint64_t*)0x7fff001fed58 = v2673;

    // 0x14068855d: add edx, r10d
    *(bytes<0>*)<sym> = t340;

    // 0x140688563: cmp ebx, r15d
    *(bytes<0>*)<sym> = t341;

    // 0x14068856c: cmp r9d, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140688572: add edx, r14d
    *(bytes<0>*)<sym> = t342;

    // 0x140688578: and r15d, ecx
    *(bytes<0>*)<sym> = t343;

    // 0x140688582: and r13d, ecx
    *(bytes<0>*)<sym> = t343;

    // 0x1406885ae: cmp r12d, r15d
    *(bytes<0>*)<sym> = t344;

    // 0x1406885b4: add r10d, r14d
    *(bytes<0>*)<sym> = t345;

    // 0x1406885b9: test r10d, 0x7fffff
    *(bytes<0>*)<sym> = t346;

    // 0x1406885c3: and eax, r14d
    *(bytes<0>*)<sym> = t347;

    // 0x1406885c6: or eax, ecx
    *(bytes<0>*)<sym> = t348;

    // 0x1406885ca: cmp r13d, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1406885d7: test edi, 0x7fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1406885ea: add r9d, r11d
    *(bytes<0>*)<sym> = t349;

    // 0x1406885ed: add r9d, eax
    *(bytes<0>*)<sym> = t350;

    // 0x140688607: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = t351;
    *(uint8_t*)0x7fff001fed56 = t352;
    *(uint8_t*)0x7fff001fed55 = t353;
    *(uint8_t*)0x7fff001fed54 = t354;
    *(uint8_t*)0x7fff001fed53 = t355;
    *(uint8_t*)0x7fff001fed52 = t356;
    *(uint8_t*)0x7fff001fed51 = t357;
    *(uint64_t*)0x7fff001fed50 = v3823;

    // 0x140688631: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0xaca9ed3f7032140c;

    // 0x140688646: mov qword ptr [rcx + rsi], rdx
    *(uint8_t*)0x7fff001ff027 = 0x0;
    *(uint8_t*)0x7fff001ff026 = 0x0;
    *(uint8_t*)0x7fff001ff025 = 0x60;
    *(uint8_t*)0x7fff001ff024 = 0x0;
    *(uint8_t*)0x7fff001ff023 = 0x0;
    *(uint8_t*)0x7fff001ff022 = 0x0;
    *(uint8_t*)0x7fff001ff021 = 0x4;
    *(uint64_t*)0x7fff001ff020 = v3880;

    // 0x1406886d3: mov qword ptr [rbp - 0xa8], rax
    *(uint64_t*)0x7fff001fed88 = v4035;

    // 0x1406886e7: mov qword ptr [rbp - 0x38], r9
    *(uint64_t*)0x7fff001fedf8 = v4074;

    // 0x140688737: mov qword ptr [rbp - 0x18], r11
    *(uint64_t*)0x7fff001fee18 = v4166;

    // 0x140688744: mov qword ptr [rbp - 0x40], r8
    *(uint64_t*)0x7fff001fedf0 = v3876;

    // 0x14068874c: mov qword ptr [rbp - 0xa0], r10
    *(uint64_t*)0x7fff001fed90 = v4210;

    // 0x140688757: mov qword ptr [rbp - 0x88], rsi
    *(uint64_t*)0x7fff001feda8 = v4225;

    // 0x1406887b6: cmp r10d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1406887bd: cmp ecx, ebx
    *(bytes<0>*)<sym> = 0x71b131;

    // 0x140688815: cmp qword ptr [rbp - 0x18], r14
    *(bytes<0>*)<sym> = v4166;

    // 0x14068881d: cmp rsi, r14
    *(bytes<0>*)<sym> = v4249;

    // 0x14068882f: cmp ebx, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14068883d: test eax, 0x1ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14068884c: cmp r15d, r13d
    *(bytes<0>*)<sym> = 0xe82062;

    // 0x140688868: mov qword ptr [rbp - 0xc8], rax
    *(uint64_t*)0x7fff001fed68 = v4663;

    // 0x1406888a4: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v4719;

    // 0x1406889ca: mov qword ptr [rbp - 0xc0], r11
    *(uint64_t*)0x7fff001fed70 = v5091;

    // 0x140688a23: mov byte ptr [rax + rcx], dl
    *(uint8_t*)0x7fff001ff028 = 0x1;

    // 0x140688a3a: cmp r11, rax
    *(bytes<0>*)<sym> = 0x822f095ab4d2f3e2;

    // 0x140688a4f: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v5221;

    // 0x140688a60: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v5238;

    // 0x140688a98: mov ecx, edx
    *(bytes<0>*)<sym> = t358;

    // 0x140688ac3: mov ecx, edx
    *(bytes<0>*)<sym> = t359;

    // 0x140688af9: mov ecx, edx
    *(bytes<0>*)<sym> = t360;

    // 0x140688b0b: mov qword ptr [rbp - 0x98], r14
    *(uint8_t*)0x7fff001fed9f = t361;
    *(uint8_t*)0x7fff001fed9e = t362;
    *(uint8_t*)0x7fff001fed9d = t363;
    *(uint8_t*)0x7fff001fed9c = t364;
    *(uint8_t*)0x7fff001fed9b = t365;
    *(uint8_t*)0x7fff001fed9a = t366;
    *(uint8_t*)0x7fff001fed99 = t367;
    *(uint64_t*)0x7fff001fed98 = v5445;

    // 0x140688b2c: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = t368;
    *(uint8_t*)0x7fff001feda6 = t369;
    *(uint8_t*)0x7fff001feda5 = t370;
    *(uint8_t*)0x7fff001feda4 = t371;
    *(uint8_t*)0x7fff001feda3 = t372;
    *(uint8_t*)0x7fff001feda2 = t373;
    *(uint8_t*)0x7fff001feda1 = t374;
    *(uint64_t*)0x7fff001feda0 = v5483;

    // 0x140688b4b: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v5526;

    // 0x140688b8c: mov ecx, edx
    *(bytes<0>*)<sym> = t375;

    // 0x140688b9c: mov qword ptr [rdx + rcx], rsi
    *(uint8_t*)0x7fff001ff00f = 0x80;
    *(uint8_t*)0x7fff001ff00e = 0x1d;
    *(uint8_t*)0x7fff001ff00d = 0xd0;
    *(uint8_t*)0x7fff001ff00c = 0x40;
    *(uint8_t*)0x7fff001ff00b = 0xc4;
    *(uint8_t*)0x7fff001ff00a = 0x71;
    *(uint8_t*)0x7fff001ff009 = 0xb1;
    *(uint64_t*)0x7fff001ff008 = v4808;

    // 0x140688bbe: mov qword ptr [rbp - 0x38], rsi
    *(uint8_t*)0x7fff001fedff = t376;
    *(uint8_t*)0x7fff001fedfe = t377;
    *(uint8_t*)0x7fff001fedfd = t378;
    *(uint8_t*)0x7fff001fedfc = t379;
    *(uint8_t*)0x7fff001fedfb = t380;
    *(uint8_t*)0x7fff001fedfa = t381;
    *(uint8_t*)0x7fff001fedf9 = t382;
    *(uint64_t*)0x7fff001fedf8 = v5663;

    // 0x140688bc8: movzx esi, cl
    *(bytes<0>*)<sym> = t383;
    *(bytes<0>*)<sym> = t384;

    // 0x140688beb: mov ecx, edx
    *(bytes<0>*)<sym> = t385;

    // 0x140688bf0: and r14d, esi
    *(bytes<0>*)<sym> = t386;

    // 0x140688bf3: mov qword ptr [rbp - 0x100], r14
    *(uint8_t*)0x7fff001fed37 = t387;
    *(uint8_t*)0x7fff001fed36 = t388;
    *(uint8_t*)0x7fff001fed35 = t389;
    *(uint8_t*)0x7fff001fed34 = t390;
    *(uint8_t*)0x7fff001fed33 = t391;
    *(uint8_t*)0x7fff001fed32 = t392;
    *(uint8_t*)0x7fff001fed31 = t393;
    *(uint64_t*)0x7fff001fed30 = v5733;

    // 0x140688c04: mov qword ptr [rbp - 0xb8], r11
    *(uint8_t*)0x7fff001fed7f = t394;
    *(uint8_t*)0x7fff001fed7e = t395;
    *(uint8_t*)0x7fff001fed7d = t396;
    *(uint8_t*)0x7fff001fed7c = t397;
    *(uint8_t*)0x7fff001fed7b = t398;
    *(uint8_t*)0x7fff001fed7a = t399;
    *(uint8_t*)0x7fff001fed79 = t400;
    *(uint64_t*)0x7fff001fed78 = v5762;

    // 0x140688c59: mov ecx, edx
    *(bytes<0>*)<sym> = t401;

    // 0x140688c84: mov ecx, edx
    *(bytes<0>*)<sym> = t402;

    // 0x140688cbd: mov ecx, edx
    *(bytes<0>*)<sym> = t403;

    // 0x140688d02: mov qword ptr [rbp - 0x68], rsi
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v6064;

    // 0x140688d36: mov ecx, edx
    *(bytes<0>*)<sym> = t404;

    // 0x140688d51: cmp r11, rcx
    *(bytes<0>*)<sym> = t405;

    // 0x140688d80: mov ecx, edx
    *(bytes<0>*)<sym> = t406;

    // 0x140688d8a: mov qword ptr [rbp - 0x10], rsi
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6230;

    // 0x140688d98: mov qword ptr [rbp - 0xb0], r14
    *(uint8_t*)0x7fff001fed87 = t407;
    *(uint8_t*)0x7fff001fed86 = t408;
    *(uint8_t*)0x7fff001fed85 = t409;
    *(uint8_t*)0x7fff001fed84 = t410;
    *(uint8_t*)0x7fff001fed83 = t411;
    *(uint8_t*)0x7fff001fed82 = t412;
    *(uint8_t*)0x7fff001fed81 = t413;
    *(uint64_t*)0x7fff001fed80 = v6259;

    // 0x140688e96: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v6558;

    // 0x140688ee3: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x4f15d96496380a3b;

    // 0x140688f28: mov qword ptr [rbp - 0x88], rsi
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x75;
    *(uint8_t*)0x7fff001fedad = 0x9;
    *(uint8_t*)0x7fff001fedac = 0xa;
    *(uint8_t*)0x7fff001fedab = 0xf2;
    *(uint8_t*)0x7fff001fedaa = 0x5d;
    *(uint8_t*)0x7fff001feda9 = 0x6e;
    *(uint64_t*)0x7fff001feda8 = v6733;

    // 0x140688f5f: mov qword ptr [rbp - 0x40], r14
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v6676;

    // 0x140688f7d: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v6859;

    // 0x140689028: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = t414;
    *(uint8_t*)0x7fff001fed3e = t415;
    *(uint8_t*)0x7fff001fed3d = t416;
    *(uint8_t*)0x7fff001fed3c = t417;
    *(uint8_t*)0x7fff001fed3b = t418;
    *(uint8_t*)0x7fff001fed3a = t419;
    *(uint8_t*)0x7fff001fed39 = t420;
    *(uint64_t*)0x7fff001fed38 = v7078;

    // 0x140689059: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = t421;
    *(uint8_t*)0x7fff001fed66 = t422;
    *(uint8_t*)0x7fff001fed65 = t423;
    *(uint8_t*)0x7fff001fed64 = t424;
    *(uint8_t*)0x7fff001fed63 = t425;
    *(uint8_t*)0x7fff001fed62 = t426;
    *(uint8_t*)0x7fff001fed61 = t427;
    *(uint64_t*)0x7fff001fed60 = v7124;

    // 0x140689067: mov qword ptr [rax], rcx
    *(uint8_t*)0x7fff001fee47 = t421;
    *(uint8_t*)0x7fff001fee46 = t422;
    *(uint8_t*)0x7fff001fee45 = t423;
    *(uint8_t*)0x7fff001fee44 = t424;
    *(uint8_t*)0x7fff001fee43 = t425;
    *(uint8_t*)0x7fff001fee42 = t426;
    *(uint8_t*)0x7fff001fee41 = t427;
    *(uint64_t*)0x7fff001fee40 = v7124;

    // 0x14068906a: mov qword ptr [rax + 8], r10
    *(uint8_t*)0x7fff001fee4f = t428;
    *(uint8_t*)0x7fff001fee4e = t429;
    *(uint8_t*)0x7fff001fee4d = t430;
    *(uint8_t*)0x7fff001fee4c = t431;
    *(uint8_t*)0x7fff001fee4b = t432;
    *(uint8_t*)0x7fff001fee4a = t433;
    *(uint8_t*)0x7fff001fee49 = t434;
    *(uint64_t*)0x7fff001fee48 = v7049;

    // 0x140689082: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0xc7;
    *(uint8_t*)0x7fff001fedd6 = 0x30;
    *(uint8_t*)0x7fff001fedd5 = 0x77;
    *(uint8_t*)0x7fff001fedd4 = 0xc8;
    *(uint8_t*)0x7fff001fedd3 = 0xe9;
    *(uint8_t*)0x7fff001fedd2 = 0xda;
    *(uint8_t*)0x7fff001fedd1 = 0xc9;
    *(uint64_t*)0x7fff001fedd0 = v7167;

    // 0x14068909d: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v7199;

    // 0x1406890b7: mov qword ptr [rbp - 0x18], rsi
    *(uint8_t*)0x7fff001fee1f = 0x80;
    *(uint8_t*)0x7fff001fee1e = 0x1d;
    *(uint8_t*)0x7fff001fee1d = 0xd0;
    *(uint8_t*)0x7fff001fee1c = 0x40;
    *(uint8_t*)0x7fff001fee1b = 0xc4;
    *(uint8_t*)0x7fff001fee1a = 0x71;
    *(uint8_t*)0x7fff001fee19 = 0xb1;
    *(uint64_t*)0x7fff001fee18 = v7232;

    // 0x1406890cb: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v7256;

    // 0x1406890f4: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = t435;
    *(uint8_t*)0x7fff001feda6 = t436;
    *(uint8_t*)0x7fff001feda5 = t437;
    *(uint8_t*)0x7fff001feda4 = t438;
    *(uint8_t*)0x7fff001feda3 = t439;
    *(uint8_t*)0x7fff001feda2 = t440;
    *(uint8_t*)0x7fff001feda1 = t441;
    *(uint64_t*)0x7fff001feda0 = v7311;

    // 0x14068910a: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = 0x96;
    *(uint8_t*)0x7fff001fed6e = 0x29;
    *(uint8_t*)0x7fff001fed6d = 0x49;
    *(uint8_t*)0x7fff001fed6c = 0x33;
    *(uint8_t*)0x7fff001fed6b = 0x36;
    *(uint8_t*)0x7fff001fed6a = 0xf7;
    *(uint8_t*)0x7fff001fed69 = 0x35;
    *(uint64_t*)0x7fff001fed68 = v7332;

    // 0x140689122: mov qword ptr [rbp - 0x58], rsi
    *(uint8_t*)0x7fff001feddf = t442;
    *(uint8_t*)0x7fff001fedde = t443;
    *(uint8_t*)0x7fff001feddd = t444;
    *(uint8_t*)0x7fff001feddc = t445;
    *(uint8_t*)0x7fff001feddb = t446;
    *(uint8_t*)0x7fff001fedda = t447;
    *(uint8_t*)0x7fff001fedd9 = t448;
    *(uint64_t*)0x7fff001fedd8 = v7355;

    // 0x140689148: mov qword ptr [rbp - 0xc0], rsi
    *(uint8_t*)0x7fff001fed77 = 0xc5;
    *(uint8_t*)0x7fff001fed76 = 0x3f;
    *(uint8_t*)0x7fff001fed75 = 0x13;
    *(uint8_t*)0x7fff001fed74 = 0xa6;
    *(uint8_t*)0x7fff001fed73 = 0x9a;
    *(uint8_t*)0x7fff001fed72 = 0x52;
    *(uint8_t*)0x7fff001fed71 = 0xaa;
    *(uint64_t*)0x7fff001fed70 = v7388;

    // 0x140689163: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = t449;
    *(uint8_t*)0x7fff001fede6 = t450;
    *(uint8_t*)0x7fff001fede5 = t451;
    *(uint8_t*)0x7fff001fede4 = t452;
    *(uint8_t*)0x7fff001fede3 = t453;
    *(uint8_t*)0x7fff001fede2 = t454;
    *(uint8_t*)0x7fff001fede1 = t455;
    *(uint64_t*)0x7fff001fede0 = v7421;

    // 0x1406891c3: movzx r8d, al
    *(bytes<0>*)<sym> = t456;
    *(bytes<0>*)<sym> = t457;

    // 0x1406891ce: mov qword ptr [rbp - 0x38], r11
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v7108;

    // 0x1406891ed: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v7585;

    // 0x140689230: mov qword ptr [r11 + 0x30], r8
    *(uint8_t*)0x7fff001fee77 = t458;
    *(uint8_t*)0x7fff001fee76 = t459;
    *(uint8_t*)0x7fff001fee75 = t460;
    *(uint8_t*)0x7fff001fee74 = t461;
    *(uint8_t*)0x7fff001fee73 = t462;
    *(uint8_t*)0x7fff001fee72 = t463;
    *(uint8_t*)0x7fff001fee71 = t464;
    *(uint64_t*)0x7fff001fee70 = v7678;

    // 0x14068924c: mov qword ptr [r11 + 0x48], rax
    *(uint8_t*)0x7fff001fee8f = t465;
    *(uint8_t*)0x7fff001fee8e = t466;
    *(uint8_t*)0x7fff001fee8d = t467;
    *(uint8_t*)0x7fff001fee8c = t468;
    *(uint8_t*)0x7fff001fee8b = t469;
    *(uint8_t*)0x7fff001fee8a = t470;
    *(uint8_t*)0x7fff001fee89 = t471;
    *(uint64_t*)0x7fff001fee88 = v7725;

    // 0x140689289: mov qword ptr [r11 + 0xe8], rcx
    *(uint8_t*)0x7fff001fef2f = t472;
    *(uint8_t*)0x7fff001fef2e = t473;
    *(uint8_t*)0x7fff001fef2d = t474;
    *(uint8_t*)0x7fff001fef2c = t475;
    *(uint8_t*)0x7fff001fef2b = t476;
    *(uint8_t*)0x7fff001fef2a = t477;
    *(uint8_t*)0x7fff001fef29 = t478;
    *(uint64_t*)0x7fff001fef28 = v7787;

    // 0x14068929e: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t479;
    *(uint8_t*)0x7fff001fee16 = t480;
    *(uint8_t*)0x7fff001fee15 = t481;
    *(uint8_t*)0x7fff001fee14 = t482;
    *(uint8_t*)0x7fff001fee13 = t483;
    *(uint8_t*)0x7fff001fee12 = t484;
    *(uint8_t*)0x7fff001fee11 = t485;
    *(uint64_t*)0x7fff001fee10 = v7810;

    // 0x1406892b1: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v7839;

    // 0x140689336: mov qword ptr [rbp - 0xe8], r15
    *(uint8_t*)0x7fff001fed4f = t486;
    *(uint8_t*)0x7fff001fed4e = t487;
    *(uint8_t*)0x7fff001fed4d = t488;
    *(uint8_t*)0x7fff001fed4c = t489;
    *(uint8_t*)0x7fff001fed4b = t490;
    *(uint8_t*)0x7fff001fed4a = t491;
    *(uint8_t*)0x7fff001fed49 = t492;
    *(uint64_t*)0x7fff001fed48 = v7994;

    // 0x1406893c9: mov qword ptr [r11 + 0xf0], rbx
    *(uint8_t*)0x7fff001fef37 = t493;
    *(uint8_t*)0x7fff001fef36 = t494;
    *(uint8_t*)0x7fff001fef35 = t495;
    *(uint8_t*)0x7fff001fef34 = t496;
    *(uint8_t*)0x7fff001fef33 = t497;
    *(uint8_t*)0x7fff001fef32 = t498;
    *(uint8_t*)0x7fff001fef31 = t499;
    *(uint64_t*)0x7fff001fef30 = v8180;

    // 0x1406893e0: mov qword ptr [r11 + 0x170], r12
    *(uint8_t*)0x7fff001fefb7 = t500;
    *(uint8_t*)0x7fff001fefb6 = t501;
    *(uint8_t*)0x7fff001fefb5 = t502;
    *(uint8_t*)0x7fff001fefb4 = t503;
    *(uint8_t*)0x7fff001fefb3 = t504;
    *(uint8_t*)0x7fff001fefb2 = t505;
    *(uint8_t*)0x7fff001fefb1 = t506;
    *(uint64_t*)0x7fff001fefb0 = v8219;

    // 0x140689408: mov qword ptr [r11 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t507;
    *(uint8_t*)0x7fff001fefde = t508;
    *(uint8_t*)0x7fff001fefdd = t509;
    *(uint8_t*)0x7fff001fefdc = t510;
    *(uint8_t*)0x7fff001fefdb = t511;
    *(uint8_t*)0x7fff001fefda = t512;
    *(uint8_t*)0x7fff001fefd9 = t513;
    *(uint64_t*)0x7fff001fefd8 = v8268;

    // 0x140689427: mov qword ptr [r11 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = t514;
    *(uint8_t*)0x7fff001fefe6 = t515;
    *(uint8_t*)0x7fff001fefe5 = t516;
    *(uint8_t*)0x7fff001fefe4 = t517;
    *(uint8_t*)0x7fff001fefe3 = t518;
    *(uint8_t*)0x7fff001fefe2 = t519;
    *(uint8_t*)0x7fff001fefe1 = t520;
    *(uint64_t*)0x7fff001fefe0 = v8297;

    // 0x14038dcdb: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x38;
    *(uint8_t*)0x7fff001fee39 = 0xdc;
    *(uint64_t*)0x7fff001fee38 = 0x14038dce0;

    // 0x14038dce8: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x38;
    *(uint8_t*)0x7fff001feff9 = 0xdc;
    *(uint64_t*)0x7fff001feff8 = 0x14038dcec;

    // 0x801dd040c471b131: add byte ptr [rax], al
    *(uint8_t*)0x801dd040c471b131 = t521;
    *(uint8_t*)0x801dd040c471b131 = t521;

    // 0x801dd040c471b133: add byte ptr [rax], al
    *(uint8_t*)0x801dd040c471b131 = t522;
    *(uint8_t*)0x801dd040c471b131 = t522;

    // 0x801dd040c471b135: add byte ptr [rax], al
    *(uint8_t*)0x801dd040c471b131 = t523;
    *(uint8_t*)0x801dd040c471b131 = t523;

    // 0x801dd040c471b137: add byte ptr [rax], al
    *(uint8_t*)0x801dd040c471b131 = t524;
    *(uint8_t*)0x801dd040c471b131 = t524;

    // 0x801dd040c471b139: add byte ptr [rax], al
    *(uint8_t*)0x801dd040c471b131 = t525;
    *(uint8_t*)0x801dd040c471b131 = t525;

    // 0x801dd040c471b13b: add byte ptr [rax], al
    *(uint8_t*)0x801dd040c471b131 = t526;
    *(uint8_t*)0x801dd040c471b131 = t526;

    // 0x801dd040c471b13d: add byte ptr [rax], al
    *(uint8_t*)0x801dd040c471b131 = t527;
    *(uint8_t*)0x801dd040c471b131 = t527;

    // 0x801dd040c471b13f: add byte ptr [rax], al
    *(uint8_t*)0x801dd040c471b131 = t528;
    *(uint8_t*)0x801dd040c471b131 = t528;

    // 0x801dd040c471b141: add byte ptr [rax], al
    *(uint8_t*)0x801dd040c471b131 = t529;
    *(uint8_t*)0x801dd040c471b131 = t529;

    // 0x801dd040c471b143: add byte ptr [rax], al
    *(uint8_t*)0x801dd040c471b131 = t530;
    *(uint8_t*)0x801dd040c471b131 = t530;

    // 0x801dd040c471b145: add byte ptr [rax], al
    *(uint8_t*)0x801dd040c471b131 = t531;
    *(uint8_t*)0x801dd040c471b131 = t531;

    // 0x801dd040c471b147: add byte ptr [rax], al
    *(uint8_t*)0x801dd040c471b131 = t532;
    *(uint8_t*)0x801dd040c471b131 = t532;

    // 0x801dd040c471b149: add byte ptr [rax], al
    *(uint8_t*)0x801dd040c471b131 = t533;
    *(uint8_t*)0x801dd040c471b131 = t533;

    // 0x801dd040c471b14b: add byte ptr [rax], al
    *(uint8_t*)0x801dd040c471b131 = t534;
    *(uint8_t*)0x801dd040c471b131 = t534;

    // 0x801dd040c471b14d: add byte ptr [rax], al
    *(uint8_t*)0x801dd040c471b131 = t535;
    *(uint8_t*)0x801dd040c471b131 = t535;

    // 0x801dd040c471b14f: add byte ptr [rax], al
    *(uint8_t*)0x801dd040c471b131 = t536;
    *(uint8_t*)0x801dd040c471b131 = t536;

    // 0x801dd040c471b151: add byte ptr [rax], al
    *(uint8_t*)0x801dd040c471b131 = t537;
    *(uint8_t*)0x801dd040c471b131 = t537;

    // 0x801dd040c471b153: add byte ptr [rax], al
    *(uint8_t*)0x801dd040c471b131 = t538;
    *(uint8_t*)0x801dd040c471b131 = t538;

    // 0x801dd040c471b155: add byte ptr [rax], al
    *(uint8_t*)0x801dd040c471b131 = t539;
    *(uint8_t*)0x801dd040c471b131 = t539;

    // 0x801dd040c471b157: add byte ptr [rax], al
    *(uint8_t*)0x801dd040c471b131 = t540;
    *(uint8_t*)0x801dd040c471b131 = t540;

    // 0x801dd040c471b159: add byte ptr [rax], al
    *(uint8_t*)0x801dd040c471b131 = t541;
    *(uint8_t*)0x801dd040c471b131 = t541;

    // 0x801dd040c471b15b: add byte ptr [rax], al
    *(uint8_t*)0x801dd040c471b131 = t542;
    *(uint8_t*)0x801dd040c471b131 = t542;

    // 0x801dd040c471b15d: add byte ptr [rax], al
    *(uint8_t*)0x801dd040c471b131 = t543;
    *(uint8_t*)0x801dd040c471b131 = t543;

    // 0x801dd040c471b15f: add byte ptr [rax], al
    *(uint8_t*)0x801dd040c471b131 = t544;
    *(uint8_t*)0x801dd040c471b131 = t544;

    // 0x801dd040c471b161: add byte ptr [rax], al
    *(uint8_t*)0x801dd040c471b131 = t545;
    *(uint8_t*)0x801dd040c471b131 = t545;

    // 0x801dd040c471b163: add byte ptr [rax], al
    *(uint8_t*)0x801dd040c471b131 = t546;
    *(uint8_t*)0x801dd040c471b131 = t546;

    // 0x801dd040c471b165: add byte ptr [rax], al
    *(uint8_t*)0x801dd040c471b131 = t547;
    *(uint8_t*)0x801dd040c471b131 = t547;

    // 0x801dd040c471b167: add byte ptr [rax], al
    *(uint8_t*)0x801dd040c471b131 = t548;
    *(uint8_t*)0x801dd040c471b131 = t548;

    // 0x801dd040c471b169: add byte ptr [rax], al
    *(uint8_t*)0x801dd040c471b131 = t549;
    *(uint8_t*)0x801dd040c471b131 = t549;

    // 0x801dd040c471b16b: add byte ptr [rax], al
    *(uint8_t*)0x801dd040c471b131 = t550;
    *(uint8_t*)0x801dd040c471b131 = t550;

    // 0x801dd040c471b16d: add byte ptr [rax], al
    *(uint8_t*)0x801dd040c471b131 = t551;
    *(uint8_t*)0x801dd040c471b131 = t551;

    // 0x801dd040c471b16f: add byte ptr [rax], al
    *(uint8_t*)0x801dd040c471b131 = t552;
    *(uint8_t*)0x801dd040c471b131 = t552;

    // 0x801dd040c471b171: add byte ptr [rax], al
    *(uint8_t*)0x801dd040c471b131 = t553;
    *(uint8_t*)0x801dd040c471b131 = t553;

    // 0x801dd040c471b173: add byte ptr [rax], al
    *(uint8_t*)0x801dd040c471b131 = t554;
    *(uint8_t*)0x801dd040c471b131 = t554;

    // 0x801dd040c471b175: add byte ptr [rax], al
    *(uint8_t*)0x801dd040c471b131 = t555;
    *(uint8_t*)0x801dd040c471b131 = t555;

    // 0x801dd040c471b177: add byte ptr [rax], al
    *(uint8_t*)0x801dd040c471b131 = t556;
    *(uint8_t*)0x801dd040c471b131 = t556;

    // 0x801dd040c471b179: add byte ptr [rax], al
    *(uint8_t*)0x801dd040c471b131 = t557;
    *(uint8_t*)0x801dd040c471b131 = t557;

    // 0x801dd040c471b17b: add byte ptr [rax], al
    *(uint8_t*)0x801dd040c471b131 = t558;
    *(uint8_t*)0x801dd040c471b131 = t558;

    // 0x801dd040c471b17d: add byte ptr [rax], al
    *(uint8_t*)0x801dd040c471b131 = t559;
    *(uint8_t*)0x801dd040c471b131 = t559;

    // 0x801dd040c471b17f: add byte ptr [rax], al
    *(uint8_t*)0x801dd040c471b131 = t560;
    *(uint8_t*)0x801dd040c471b131 = t560;

    // 0x801dd040c471b181: add byte ptr [rax], al
    *(uint8_t*)0x801dd040c471b131 = t561;
    *(uint8_t*)0x801dd040c471b131 = t561;

    // 0x801dd040c471b183: add byte ptr [rax], al
    *(uint8_t*)0x801dd040c471b131 = t562;
    *(uint8_t*)0x801dd040c471b131 = t562;

    // 0x801dd040c471b185: add byte ptr [rax], al
    *(uint8_t*)0x801dd040c471b131 = t563;
    *(uint8_t*)0x801dd040c471b131 = t563;
```
