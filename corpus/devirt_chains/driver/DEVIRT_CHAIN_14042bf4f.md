# Devirtualized pseudocode — chain driver_14042bf4f

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14042bf4f` |
| seed | `0xcd856752876926e6` |
| insns_emulated | `4000` |
| expected_insns | `1396` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd259a4` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1338 |
| raw mem_writes | 6462 |
| stmts after lifting | 2870 |
| constant-only writes before fold | 1646 |
| constant-only writes after fold  | 1646 |
| byte-stores coalesced | 135 |
| stmts killed by DCE | 929 |
| CSE duplicate RHS avoided | 62 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.42 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0x0
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd259a6
```

## CSE common sub-expressions

```
    t1 = (v3644 + v3625)
    t2 = -(v5083)
    t3 = (v5104 + v5083)
    t4 = (v6529 ^ v6525)
    t5 = (v6531 * v6525)
    t6 = (v6542 >> 0x3c)
    t7 = (v6551 >> 0x20)
    t8 = (v6553 >> (zext<64>(extract<7:0>(v6544)) & 0x3f))
    t9 = (v6560 ^ v6538)
   t10 = (v6587 * v6525)
   t11 = (v6600 ^ v6598)
   t12 = (v6602 * v6598)
   t13 = (v6613 >> 0x3c)
   t14 = (v6622 >> 0x20)
   t15 = (v6624 >> (zext<64>(extract<7:0>(v6615)) & 0x3f))
   t16 = (v6631 ^ v6609)
   t17 = (v6638 * v6598)
   t18 = (v6645 ^ v6594)
   t19 = (v6656 ^ v6649)
   t20 = (v6667 ^ v6665)
   t21 = (v6669 * v6665)
   t22 = (v6680 >> 0x3c)
   t23 = (v6689 >> 0x20)
   t24 = (v6691 >> (zext<64>(extract<7:0>(v6682)) & 0x3f))
   t25 = (v6698 ^ v6676)
   t26 = (v6705 * v6665)
   t27 = (v6712 ^ v6594)
   t28 = (v6725 ^ v6723)
   t29 = (v6727 * v6723)
   t30 = (v6738 >> 0x3c)
   t31 = (v6747 >> 0x20)
   t32 = (v6749 >> (zext<64>(extract<7:0>(v6740)) & 0x3f))
   t33 = (v6763 ^ v6716)
   t34 = (v6765 | v6658)
   t35 = (v6756 ^ v6734)
   t36 = (v6779 * v6723)
   t37 = (v6786 ^ v6594)
   t38 = (v6797 ^ v6790)
   t39 = (v6799 | v6772)
   t40 = concat(0x0, ((v6880 == 0) ? 0x1 : 0x0))
   t41 = zext<?>(v6884)
   t42 = zext<?>(v6901)
   t43 = zext<?>(v7073)
   t44 = zext<?>(v7078)
   t45 = zext<?>(v7086)
   t46 = zext<?>(v7089)
   t47 = zext<?>(v7097)
   t48 = zext<?>(v7106)
   t49 = zext<?>(v7109)
   t50 = zext<?>(v7117)
   t51 = zext<?>(v7126)
   t52 = zext<?>(v7129)
   t53 = zext<?>(v7138)
   t54 = (v7146 >> 0x16)
   t55 = zext<?>(v7155)
   t56 = zext<?>(v7158)
   t57 = (v7168 >> 0x15)
   t58 = zext<?>(v7179)
   t59 = concat(0x0, (((~(v7196) & ~(v7200)) == 1) ? 0x1 : 0x0))
   t60 = zext<?>(v7212)
   t61 = zext<?>(v7223)
   t62 = zext<?>(v7232)
   t63 = (v7233 << 0x16)
   t64 = (v7139 | v7243)
   t65 = zext<?>(v7257)
   t66 = zext<?>(v7265)
   t67 = (v7273 >> 0x2c)
   t68 = (v7282 >> 0x2b)
   t69 = zext<?>(v7291)
   t70 = concat(0x0, (((~(v7308) & ~(v7312)) == 1) ? 0x1 : 0x0))
   t71 = zext<?>(v7331)
   t72 = zext<?>(v7340)
   t73 = concat(0x0, ((v7361 == 1) ? 0x1 : 0x0))
   t74 = zext<?>(v7365)
   t75 = zext<?>(v7373)
   t76 = zext<?>(v7381)
   t77 = zext<?>(v7398)
   t78 = zext<?>(v7407)
   t79 = (v7250 & v7416)
   t80 = zext<?>(v7425)
   t81 = (v7426 << 0x2c)
   t82 = (v7418 | v7434)
   t83 = (v7448 * v4017)
   t84 = (v7450 - v7441)
   t85 = (v7466 * v7441)
   t86 = (v7468 - v7462)
   t87 = zext<?>(v7484)
   t88 = zext<?>(v7487)
   t89 = zext<?>(v7495)
   t90 = zext<?>(v7506)
   t91 = zext<?>(v7511)
   t92 = zext<?>(v7519)
   t93 = zext<?>(v7528)
   t94 = zext<?>(v7537)
   t95 = zext<?>(v7546)
   t96 = (v7554 >> 0x1a)
   t97 = (v7563 >> 0x19)
   t98 = zext<?>(v7572)
   t99 = concat(0x0, ((v7589 == 1) ? 0x1 : 0x0))
  t100 = concat(0x0, (((~(v7606) & ~(v7610)) == 1) ? 0x1 : 0x0))
  t101 = zext<?>(v7614)
  t102 = zext<?>(v7625)
  t103 = zext<?>(v7630)
  t104 = zext<?>(v7638)
  t105 = zext<?>(v7647)
  t106 = zext<?>(v7656)
  t107 = (v7648 << 0x1a)
  t108 = (v7547 | v7664)
  t109 = (v7678 >> 0x34)
  t110 = (v7170 >> 0x33)
  t111 = zext<?>(v7694)
  t112 = concat(0x0, ((v7714 == 1) ? 0x1 : 0x0))
  t113 = zext<?>(v7718)
  t114 = concat(0x0, ((v7735 == 1) ? 0x1 : 0x0))
  t115 = zext<?>(v7743)
  t116 = (v7462 + v7441)
  t117 = concat(0x0, (((~(v7760) & ~(v7764)) == 1) ? 0x1 : 0x0))
  t118 = zext<?>(v7770)
  t119 = zext<?>(v7779)
  t120 = concat(0x0, ((v7800 == 1) ? 0x1 : 0x0))
  t121 = zext<?>(v7804)
  t122 = zext<?>(v7812)
  t123 = zext<?>(v7820)
  t124 = zext<?>(v7829)
  t125 = zext<?>(v7838)
  t126 = (v7847 & v7671)
  t127 = zext<?>(v7856)
  t128 = (v7857 << 0x34)
  t129 = (v7849 | v7865)
  t130 = (v7879 - v7766)
  t131 = (v7889 - v7766)
  t132 = -(v7766)
  t133 = (v7937 + v7967)
  t134 = (v7949 - v7967)
  t135 = (v7957 - v7967)
  t136 = (v8017 | v6851)
  t137 = (v8009 * v8019)
  t138 = (v8026 + v8001)
  t139 = (v8124 - v8118)
  t140 = (v8132 * v8030)
  t141 = (v8159 + v8140)
  t142 = (v8186 * v8030)
  t143 = (v8194 + v8184)
  t144 = zext<?>(v8225)
  t145 = zext<?>(v8233)
  t146 = zext<?>(v8246)
  t147 = zext<?>(v8251)
  t148 = zext<?>(v8259)
  t149 = (v8274 >> 0x1d)
  t150 = zext<?>(v8285)
  t151 = zext<?>(v8288)
  t152 = zext<?>(v8305)
  t153 = zext<?>(v8308)
  t154 = concat(0x0, (((~(v8342) & ~(v8346)) == 1) ? 0x1 : 0x0))
  t155 = zext<?>(v8368)
  t156 = (v8369 << 0x1d)
  t157 = zext<?>(v8395)
  t158 = zext<?>(v8403)
  t159 = (v8276 >> 0x3a)
  t160 = concat(0x0, extract<7:0>(v8411))
  t161 = concat(extract<63:8>(v8289), 0x0)
  t162 = concat(extract<63:8>(v8396), (((~(v8477) & ~(v8481)) == 1) ? 0x1 : 0x0))
  t163 = zext<?>(v8485)
  t164 = zext<?>(v8494)
  t165 = concat(extract<63:8>(v8495), ((v8508 == 1) ? 0x1 : 0x0))
  t166 = concat(0x0, ((((~(v8342) & ~(v8346)) == 1) ? 0x1 : 0x0) & ((v8508 == 1) ? 0x1 : 0x0)))
  t167 = concat(0x0, (((((~(v8342) & ~(v8346)) == 1) ? 0x1 : 0x0) & ((v8508 == 1) ? 0x1 : 0x0)) | (((~(v8477) & ~(v8481)) == 1) ? 0x1 : 0x0)))
  t168 = concat(0x0, ((((((~(v8342) & ~(v8346)) == 1) ? 0x1 : 0x0) & ((v8508 == 1) ? 0x1 : 0x0)) | (((~(v8477) & ~(v8481)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v8411)))
  t169 = concat(0x0, (extract<7:0>(v8411) - ((((((~(v8342) & ~(v8346)) == 1) ? 0x1 : 0x0) & ((v8508 == 1) ? 0x1 : 0x0)) | (((~(v8477) & ~(v8481)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v8411))))
  t170 = (v8386 & v8558)
  t171 = (v8560 + v3625)
  t172 = zext<?>(v8576)
  t173 = (v8577 << 0x3a)
  t174 = (v8567 + v8579)
  t175 = (v8586 - v8217)
  t176 = (v8217 + v3605)
  t177 = (v8610 + v8602)
  t178 = (v8594 * v8620)
  t179 = (v8612 + v8622)
  t180 = (v9024 - v9017)
  t181 = (v9034 + v9026)
  t182 = (v9091 | v9080)
  t183 = (v9098 * v9036)
  t184 = (v9111 + v9105)
  t185 = (v9127 | v6902)
  t186 = (v9150 * v9143)
  t187 = (v9156 + v9152)
  t188 = (v7872 - v9201)
  t189 = (v9201 + v9217)
  t190 = (v9217 + v9197)
  t191 = (v9174 - v9229)
  t192 = (v9453 - v9221)
  t193 = (v9485 * v9089)
  t194 = (v9495 + v9221)
  t195 = (v9551 - v9543)
  t196 = (v9553 + v9561)
  t197 = (v9528 + v9573)
  t198 = (v9539 - v9577)
  t199 = (v9593 + v9585)
  t200 = (v9563 - v9573)
  t201 = (v9573 + v9543)
  t202 = -(v9627)
  t203 = (v9645 - v9623)
  t204 = (v9653 + v9561)
  t205 = (v9669 + v9623)
  t206 = (v9685 + v9677)
  t207 = (v9661 * v9493)
  t208 = (v9687 + v9695)
  t209 = (v9960 * v9493)
  t210 = (v9988 + v9968)
  t211 = (v10004 + v9996)
  t212 = (v10006 + v9319)
  t213 = (v10190 * v10188)
  t214 = (v10196 >> 0x20)
  t215 = (v10205 >> 0x3c)
  t216 = (v10198 >> (zext<64>(extract<7:0>(v10207)) & 0x3f))
  t217 = (v10214 ^ v10192)
  t218 = (v10223 * v10188)
  t219 = (v10230 ^ v10184)
  t220 = (v10186 << 0x30)
  t221 = (v10241 | v10080)
  t222 = (v10255 * v10234)
  t223 = -(v10257)
  t224 = (v10273 * v10234)
  t225 = (v10279 ^ v10184)
  t226 = (v10281 ^ v10275)
  t227 = (v10295 * v10234)
  t228 = (v10301 - v10297)
  t229 = extract<63:56>(v2048)
  t230 = extract<55:48>(v2048)
  t231 = extract<47:40>(v2048)
  t232 = extract<39:32>(v2048)
  t233 = extract<31:24>(v2048)
  t234 = extract<23:16>(v2048)
  t235 = extract<15:8>(v2048)
  t236 = extract<63:56>(v2050)
  t237 = extract<55:48>(v2050)
  t238 = extract<47:40>(v2050)
  t239 = extract<39:32>(v2050)
  t240 = extract<31:24>(v2050)
  t241 = extract<23:16>(v2050)
  t242 = extract<15:8>(v2050)
  t243 = extract<63:56>(v2054)
  t244 = extract<55:48>(v2054)
  t245 = extract<47:40>(v2054)
  t246 = extract<39:32>(v2054)
  t247 = extract<31:24>(v2054)
  t248 = extract<23:16>(v2054)
  t249 = extract<15:8>(v2054)
  t250 = extract<63:56>(v2058)
  t251 = extract<55:48>(v2058)
  t252 = extract<47:40>(v2058)
  t253 = extract<39:32>(v2058)
  t254 = extract<31:24>(v2058)
  t255 = extract<23:16>(v2058)
  t256 = extract<15:8>(v2058)
  t257 = extract<63:56>(v2056)
  t258 = extract<55:48>(v2056)
  t259 = extract<47:40>(v2056)
  t260 = extract<39:32>(v2056)
  t261 = extract<31:24>(v2056)
  t262 = extract<23:16>(v2056)
  t263 = extract<15:8>(v2056)
  t264 = extract<63:56>(v2051)
  t265 = extract<55:48>(v2051)
  t266 = extract<47:40>(v2051)
  t267 = extract<39:32>(v2051)
  t268 = extract<31:24>(v2051)
  t269 = extract<23:16>(v2051)
  t270 = extract<15:8>(v2051)
  t271 = extract<63:56>(v2053)
  t272 = extract<55:48>(v2053)
  t273 = extract<47:40>(v2053)
  t274 = extract<39:32>(v2053)
  t275 = extract<31:24>(v2053)
  t276 = extract<23:16>(v2053)
  t277 = extract<15:8>(v2053)
  t278 = extract<63:56>(v2055)
  t279 = extract<55:48>(v2055)
  t280 = extract<47:40>(v2055)
  t281 = extract<39:32>(v2055)
  t282 = extract<31:24>(v2055)
  t283 = extract<23:16>(v2055)
  t284 = extract<15:8>(v2055)
  t285 = extract<63:56>(v2057)
  t286 = extract<55:48>(v2057)
  t287 = extract<47:40>(v2057)
  t288 = extract<39:32>(v2057)
  t289 = extract<31:24>(v2057)
  t290 = extract<23:16>(v2057)
  t291 = extract<15:8>(v2057)
  t292 = extract<63:56>(v2403)
  t293 = extract<55:48>(v2403)
  t294 = extract<47:40>(v2403)
  t295 = extract<39:32>(v2403)
  t296 = extract<31:24>(v2403)
  t297 = extract<23:16>(v2403)
  t298 = extract<15:8>(v2403)
  t299 = extract<63:56>(v2059)
  t300 = extract<55:48>(v2059)
  t301 = extract<47:40>(v2059)
  t302 = extract<39:32>(v2059)
  t303 = extract<31:24>(v2059)
  t304 = extract<23:16>(v2059)
  t305 = extract<15:8>(v2059)
  t306 = extract<63:56>(v2049)
  t307 = extract<55:48>(v2049)
  t308 = extract<47:40>(v2049)
  t309 = extract<39:32>(v2049)
  t310 = extract<31:24>(v2049)
  t311 = extract<23:16>(v2049)
  t312 = extract<15:8>(v2049)
  t313 = extract<63:56>(v3646)
  t314 = extract<55:48>(v3646)
  t315 = extract<47:40>(v3646)
  t316 = extract<39:32>(v3646)
  t317 = extract<31:24>(v3646)
  t318 = extract<23:16>(v3646)
  t319 = extract<15:8>(v3646)
  t320 = extract<63:56>(v4017)
  t321 = extract<55:48>(v4017)
  t322 = extract<47:40>(v4017)
  t323 = extract<39:32>(v4017)
  t324 = extract<31:24>(v4017)
  t325 = extract<23:16>(v4017)
  t326 = extract<15:8>(v4017)
  t327 = extract<63:56>(v4030)
  t328 = extract<55:48>(v4030)
  t329 = extract<47:40>(v4030)
  t330 = extract<39:32>(v4030)
  t331 = extract<31:24>(v4030)
  t332 = extract<23:16>(v4030)
  t333 = extract<15:8>(v4030)
  t334 = extract<63:56>(v4043)
  t335 = extract<55:48>(v4043)
  t336 = extract<47:40>(v4043)
  t337 = extract<39:32>(v4043)
  t338 = extract<31:24>(v4043)
  t339 = extract<23:16>(v4043)
  t340 = extract<15:8>(v4043)
  t341 = extract<63:56>(v4056)
  t342 = extract<55:48>(v4056)
  t343 = extract<47:40>(v4056)
  t344 = extract<39:32>(v4056)
  t345 = extract<31:24>(v4056)
  t346 = extract<23:16>(v4056)
  t347 = extract<15:8>(v4056)
  t348 = extract<63:56>(v4082)
  t349 = extract<55:48>(v4082)
  t350 = extract<47:40>(v4082)
  t351 = extract<39:32>(v4082)
  t352 = extract<31:24>(v4082)
  t353 = extract<23:16>(v4082)
  t354 = extract<15:8>(v4082)
  t355 = extract<63:56>(v4108)
  t356 = extract<55:48>(v4108)
  t357 = extract<47:40>(v4108)
  t358 = extract<39:32>(v4108)
  t359 = extract<31:24>(v4108)
  t360 = extract<23:16>(v4108)
  t361 = extract<15:8>(v4108)
  t362 = extract<63:56>(v4134)
  t363 = extract<55:48>(v4134)
  t364 = extract<47:40>(v4134)
  t365 = extract<39:32>(v4134)
  t366 = extract<31:24>(v4134)
  t367 = extract<23:16>(v4134)
  t368 = extract<15:8>(v4134)
  t369 = extract<63:56>(v4147)
  t370 = extract<55:48>(v4147)
  t371 = extract<47:40>(v4147)
  t372 = extract<39:32>(v4147)
  t373 = extract<31:24>(v4147)
  t374 = extract<23:16>(v4147)
  t375 = extract<15:8>(v4147)
  t376 = extract<63:56>(v4160)
  t377 = extract<55:48>(v4160)
  t378 = extract<47:40>(v4160)
  t379 = extract<39:32>(v4160)
  t380 = extract<31:24>(v4160)
  t381 = extract<23:16>(v4160)
  t382 = extract<15:8>(v4160)
  t383 = extract<63:56>(v5108)
  t384 = extract<55:48>(v5108)
  t385 = extract<47:40>(v5108)
  t386 = extract<39:32>(v5108)
  t387 = extract<31:24>(v5108)
  t388 = extract<23:16>(v5108)
  t389 = extract<15:8>(v5108)
  t390 = (extract<31:0>(v6882) & 0x1)
  t391 = (0x1 & v6884)
  t392 = extract<63:56>(v6902)
  t393 = extract<55:48>(v6902)
  t394 = extract<47:40>(v6902)
  t395 = extract<39:32>(v6902)
  t396 = extract<31:24>(v6901)
  t397 = extract<23:16>(v6901)
  t398 = extract<15:8>(v6901)
  t399 = extract<31:0>(v7071)
  t400 = (v7073 & 0x3fffff)
  t401 = (v7086 & 0x1de412)
  t402 = (v7089 + v7089)
  t403 = extract<31:0>((0x3de412 + v6527))
  t404 = (v7106 & 0x3fffff)
  t405 = -(v7097)
  t406 = extract<31:0>((v6527 + v7118))
  t407 = (v7126 + 0x3de412)
  t408 = (v7129 & 0x3fffff)
  t409 = extract<31:0>(v7148)
  t410 = (v7155 & 0x3fffff)
  t411 = (extract<31:0>(v7172) & 0x2c5617)
  t412 = (v7138 - v7109)
  t413 = (v7109 - v7078)
  t414 = ((extract<31:0>(v7148) + 0x362b0b) + zext<?>(v7206))
  t415 = (v7212 - v7179)
  t416 = (v7223 - extract<31:0>(v7202))
  t417 = (v7232 & 0x3fffff)
  t418 = (v7212 & 0x3fffff)
  t419 = (extract<31:0>(v7284) & 0x646d5)
  t420 = (v7257 - v7265)
  t421 = (v7179 + extract<31:0>(v7202))
  t422 = -(v7331)
  t423 = (v7340 & 0x3fffff)
  t424 = (extract<31:0>(v7363) & extract<31:0>(v7202))
  t425 = (v7365 | extract<31:0>(v7314))
  t426 = (v7373 + v7291)
  t427 = (v7265 - v7158)
  t428 = (extract<31:0>(v7275) + zext<?>(v7392))
  t429 = (v7398 - v7381)
  t430 = (v7407 + 0x3236a)
  t431 = extract<31:0>(v7170)
  t432 = (v7484 & 0x64a39c)
  t433 = (v7487 + v7487)
  t434 = extract<31:0>((v7170 + v7504))
  t435 = (v7506 & 0x3ffffff)
  t436 = -(v7495)
  t437 = (v7519 + extract<31:0>(v7170))
  t438 = (v7528 + 0x264a39c)
  t439 = (v7537 & 0x3ffffff)
  t440 = (extract<31:0>(v7565) & 0x2402193)
  t441 = (v7511 - 0x264a39c)
  t442 = (v7546 - v7511)
  t443 = (extract<31:0>(v7556) + extract<31:0>(v7595))
  t444 = extract<31:0>((v7615 + v7623))
  t445 = (v7625 & 0x3ffffff)
  t446 = (v7625 - v7572)
  t447 = (v7638 - extract<31:0>(v7612))
  t448 = (0x3ffffff & v7647)
  t449 = (extract<31:0>(v7687) & 0xbd5)
  t450 = (v7614 & 0x3ffffff)
  t451 = (extract<31:0>(v7716) & extract<31:0>(v7595))
  t452 = (v7630 - 0x32010c9)
  t453 = (extract<31:0>(v7741) | v7718)
  t454 = (v7656 - v7630)
  t455 = (v7572 + extract<31:0>(v7612))
  t456 = -(v7770)
  t457 = (v7779 & 0x3ffffff)
  t458 = (extract<31:0>(v7802) & extract<31:0>(v7612))
  t459 = (v7804 | extract<31:0>(v7768))
  t460 = (v7812 + v7694)
  t461 = (v7743 + extract<31:0>(v7680))
  t462 = (v7829 - v7820)
  t463 = (v7838 + 0xdea)
  t464 = extract<63:56>(v8030)
  t465 = extract<55:48>(v8030)
  t466 = extract<47:40>(v8030)
  t467 = extract<39:32>(v8030)
  t468 = extract<31:24>(v8030)
  t469 = extract<23:16>(v8030)
  t470 = extract<15:8>(v8030)
  t471 = extract<63:56>(v8163)
  t472 = extract<55:48>(v8163)
  t473 = extract<47:40>(v8163)
  t474 = extract<39:32>(v8163)
  t475 = extract<31:24>(v8163)
  t476 = extract<23:16>(v8163)
  t477 = extract<15:8>(v8163)
  t478 = extract<63:56>(v8198)
  t479 = extract<55:48>(v8198)
  t480 = extract<47:40>(v8198)
  t481 = extract<39:32>(v8198)
  t482 = extract<31:24>(v8198)
  t483 = extract<23:16>(v8198)
  t484 = extract<15:8>(v8198)
  t485 = extract<31:0>(v8223)
  t486 = (v8246 & 0x1fffffff)
  t487 = (v8233 & 0x1fffffff)
  t488 = extract<31:0>(v8278)
  t489 = (v8285 & 0x1fffffff)
  t490 = -(v8259)
  t491 = -(extract<31:0>(v8348))
  t492 = (v8305 & 0x1fffffff)
  t493 = (v8368 & 0x1fffffff)
  t494 = (v8403 - v8395)
  t495 = (v8308 + extract<31:0>(v8348))
  t496 = -(v8485)
  t497 = (v8494 & 0x1fffffff)
  t498 = (extract<7:0>(v8411) - ((((((~(v8342) & ~(v8346)) == 1) ? 0x1 : 0x0) & ((v8508 == 1) ? 0x1 : 0x0)) | (((~(v8477) & ~(v8481)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v8411)))
  t499 = zext<?>(v8575)
  t500 = extract<63:56>(v8626)
  t501 = extract<55:48>(v8626)
  t502 = extract<47:40>(v8626)
  t503 = extract<39:32>(v8626)
  t504 = extract<31:24>(v8626)
  t505 = extract<23:16>(v8626)
  t506 = extract<15:8>(v8626)
  t507 = extract<63:56>(v8032)
  t508 = extract<55:48>(v8032)
  t509 = extract<47:40>(v8032)
  t510 = extract<39:32>(v8032)
  t511 = extract<31:24>(v8032)
  t512 = extract<23:16>(v8032)
  t513 = extract<15:8>(v8032)
  t514 = extract<63:56>(v9343)
  t515 = extract<55:48>(v9343)
  t516 = extract<47:40>(v9343)
  t517 = extract<39:32>(v9343)
  t518 = extract<31:24>(v9343)
  t519 = extract<23:16>(v9343)
  t520 = extract<15:8>(v9343)
  t521 = extract<63:56>(v9356)
  t522 = extract<55:48>(v9356)
  t523 = extract<47:40>(v9356)
  t524 = extract<39:32>(v9356)
  t525 = extract<31:24>(v9356)
  t526 = extract<23:16>(v9356)
  t527 = extract<15:8>(v9356)
  t528 = extract<63:56>(v9369)
  t529 = extract<55:48>(v9369)
  t530 = extract<47:40>(v9369)
  t531 = extract<39:32>(v9369)
  t532 = extract<31:24>(v9369)
  t533 = extract<23:16>(v9369)
  t534 = extract<15:8>(v9369)
  t535 = extract<63:56>(v9119)
  t536 = extract<55:48>(v9119)
  t537 = extract<47:40>(v9119)
  t538 = extract<39:32>(v9119)
  t539 = extract<31:24>(v9119)
  t540 = extract<23:16>(v9119)
  t541 = extract<15:8>(v9119)
  t542 = extract<63:56>(v9507)
  t543 = extract<55:48>(v9507)
  t544 = extract<47:40>(v9507)
  t545 = extract<39:32>(v9507)
  t546 = extract<31:24>(v9507)
  t547 = extract<23:16>(v9507)
  t548 = extract<15:8>(v9507)
  t549 = extract<63:56>(v9699)
  t550 = extract<55:48>(v9699)
  t551 = extract<47:40>(v9699)
  t552 = extract<39:32>(v9699)
  t553 = extract<31:24>(v9699)
  t554 = extract<23:16>(v9699)
  t555 = extract<15:8>(v9699)
  t556 = extract<63:56>(v10062)
  t557 = extract<55:48>(v10062)
  t558 = extract<47:40>(v10062)
  t559 = extract<39:32>(v10062)
  t560 = extract<31:24>(v10062)
  t561 = extract<23:16>(v10062)
  t562 = extract<15:8>(v10062)
  t563 = extract<63:56>(v10070)
  t564 = extract<55:48>(v10070)
  t565 = extract<47:40>(v10070)
  t566 = extract<39:32>(v10070)
  t567 = extract<31:24>(v10070)
  t568 = extract<23:16>(v10070)
  t569 = extract<15:8>(v10070)
  t570 = extract<63:56>(v10102)
  t571 = extract<55:48>(v10102)
  t572 = extract<47:40>(v10102)
  t573 = extract<39:32>(v10102)
  t574 = extract<31:24>(v10102)
  t575 = extract<23:16>(v10102)
  t576 = extract<15:8>(v10102)
  t577 = extract<63:56>(v10100)
  t578 = extract<55:48>(v10100)
  t579 = extract<47:40>(v10100)
  t580 = extract<39:32>(v10100)
  t581 = extract<31:24>(v10100)
  t582 = extract<23:16>(v10100)
  t583 = extract<15:8>(v10100)
  t584 = extract<7:0>(v10248)
  t585 = (0x2 * extract<7:0>(v10248))
  t586 = (0x3 * extract<7:0>(v10248))
  t587 = (0x4 * extract<7:0>(v10248))
  t588 = (0x5 * extract<7:0>(v10248))
  t589 = (0x6 * extract<7:0>(v10248))
  t590 = (0x7 * extract<7:0>(v10248))
  t591 = (0x8 * extract<7:0>(v10248))
  t592 = (0x9 * extract<7:0>(v10248))
  t593 = (0xa * extract<7:0>(v10248))
  t594 = (0xb * extract<7:0>(v10248))
  t595 = (0xc * extract<7:0>(v10248))
  t596 = (0xd * extract<7:0>(v10248))
  t597 = (0xe * extract<7:0>(v10248))
  t598 = (0xf * extract<7:0>(v10248))
  t599 = (0x10 * extract<7:0>(v10248))
  t600 = (0x11 * extract<7:0>(v10248))
  t601 = (0x12 * extract<7:0>(v10248))
  t602 = (0x13 * extract<7:0>(v10248))
  t603 = (0x14 * extract<7:0>(v10248))
  t604 = (0x15 * extract<7:0>(v10248))
  t605 = (0x16 * extract<7:0>(v10248))
  t606 = (0x17 * extract<7:0>(v10248))
  t607 = (0x18 * extract<7:0>(v10248))
  t608 = (0x19 * extract<7:0>(v10248))
  t609 = (0x1a * extract<7:0>(v10248))
  t610 = (0x1b * extract<7:0>(v10248))
  t611 = (0x1c * extract<7:0>(v10248))
  t612 = (0x1d * extract<7:0>(v10248))
  t613 = (0x1e * extract<7:0>(v10248))
  t614 = (0x1f * extract<7:0>(v10248))
  t615 = (0x20 * extract<7:0>(v10248))
  t616 = (0x21 * extract<7:0>(v10248))
  t617 = (0x22 * extract<7:0>(v10248))
  t618 = (0x23 * extract<7:0>(v10248))
  t619 = (0x24 * extract<7:0>(v10248))
  t620 = (0x25 * extract<7:0>(v10248))
  t621 = (0x26 * extract<7:0>(v10248))
  t622 = (0x27 * extract<7:0>(v10248))
  t623 = (0x28 * extract<7:0>(v10248))
  t624 = (0x29 * extract<7:0>(v10248))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14020c601: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1424837ad: mov rbp, rsp
    rbp = v2770;

    // 0x1424837bc: mov r9, qword ptr [r12 + 0xf0]
    r9 = v2406;

    // 0x1424837c4: mov r14, qword ptr [r12 + 0x198]
    r14 = v2731;

    // 0x1424837de: mov r13, rcx
    r13 = v2815;

    // 0x1424837f8: mov rdx, rdi
    rdx = v2792;

    // 0x1424837fb: mov r8, rdi
    r8 = v2792;

    // 0x142483809: mov r11, r9
    r11 = v2794;

    // 0x142483827: mov rcx, r8
    rcx = v2852;

    // 0x142483856: mov r8, rcx
    r8 = v2992;

    // 0x142483859: mov r10, rcx
    r10 = v2992;

    // 0x14248385c: xor r8, rdi
    r8 = v2994;

    // 0x142483863: mov rcx, r8
    rcx = v3007;

    // 0x14248386a: mov rdx, r8
    rdx = v3007;

    // 0x142483881: or rsi, rax
    rsi = v3038;

    // 0x142483895: mov rax, r10
    rax = v2998;

    // 0x142483898: xor rax, rdi
    rax = v3063;

    // 0x14248389f: mov rcx, rax
    rcx = v3074;

    // 0x1424838a6: mov r8, rax
    r8 = v3074;

    // 0x1424838ad: shr r8, cl
    r8 = v3089;

    // 0x1424838be: mov rdi, rax
    rdi = v3110;

    // 0x1424838f2: mov rax, r10
    rax = v2998;

    // 0x1424838f9: mov r9, r10
    r9 = v2998;

    // 0x1424838fc: xor r9, rdx
    r9 = v3171;

    // 0x142483903: mov rcx, r9
    rcx = v3195;

    // 0x14248390a: mov r10, r9
    r10 = v3195;

    // 0x142483940: mov r9, rax
    r9 = v3173;

    // 0x142483943: xor r9, rdx
    r9 = v3272;

    // 0x14248394a: mov rcx, r9
    rcx = v3283;

    // 0x142483951: mov r10, r9
    r10 = v3283;

    // 0x14248398c: imul rdx, rdi
    rdx = v3118;

    // 0x14248399d: mov rdi, r11
    rdi = v2874;

    // 0x1424839a0: xor rdi, r9
    rdi = v3388;

    // 0x1424839a7: mov rcx, rdi
    rcx = v3399;

    // 0x1424839ae: mov rsi, rdi
    rsi = v3399;

    // 0x1424839c5: mov rdi, r11
    rdi = v2874;

    // 0x1424839c8: xor r11, r10
    r11 = v3435;

    // 0x1424839cf: mov rcx, r11
    rcx = v3446;

    // 0x1424839d6: mov rax, r11
    rax = v3446;

    // 0x1424839f8: mov r10, rdi
    r10 = v3437;

    // 0x1424839fb: mov r8, rdi
    r8 = v3437;

    // 0x142483a02: xor r10, r9
    r10 = v3497;

    // 0x142483a09: mov rcx, r10
    rcx = v3521;

    // 0x142483a10: mov r11, r10
    r11 = v3521;

    // 0x142483a35: mov rbx, r12
    rbx = v2673;

    // 0x142483a45: imul rdx, r13
    rdx = v3380;

    // 0x142483a71: mov rsi, qword ptr [rbx + 0xe8]
    rsi = v2051;

    // 0x142483a78: add rsi, rdi
    rsi = t1;

    // 0x142483a8f: mov rsi, qword ptr [rbx + 0xa8]
    rsi = v2315;

    // 0x142483abb: or r12, rcx
    r12 = v3552;

    // 0x142483acc: mov r12, r8
    r12 = v3501;

    // 0x142483acf: xor r12, r11
    r12 = v3734;

    // 0x142483ad6: mov rcx, r12
    rcx = v3745;

    // 0x142483add: mov r13, r12
    r13 = v3745;

    // 0x142483b11: imul rcx, rax
    rcx = v3824;

    // 0x142483b51: mov rax, qword ptr [rbp - 0x88]
    rax = v3674;

    // 0x142483b61: imul rsi, rdi
    rsi = v3910;

    // 0x142483b8b: imul r10, qword ptr [rbp - 0x10]
    r10 = v3957;

    // 0x142483b9a: mov rsi, qword ptr [rbx]
    rsi = v2710;

    // 0x142483ba4: mov rsi, qword ptr [rbx + 8]
    rsi = v2048;

    // 0x142483bac: mov rsi, qword ptr [rbx + 0x30]
    rsi = v2050;

    // 0x142483bb4: mov rsi, qword ptr [rbx + 0x50]
    rsi = v2054;

    // 0x142483bbf: mov rsi, qword ptr [rbx + 0x88]
    rsi = v2058;

    // 0x142483bcd: mov rsi, qword ptr [rbx + 0xc0]
    rsi = v2390;

    // 0x142483bdb: mov rsi, qword ptr [rbx + 0x100]
    rsi = v2055;

    // 0x142483bf7: mov rsi, qword ptr [rbx + 0x120]
    rsi = v2057;

    // 0x142483c13: mov rsi, qword ptr [rbx + 0x150]
    rsi = v2403;

    // 0x142483c21: mov rsi, qword ptr [rbx + 0x158]
    rsi = v2059;

    // 0x142483c2c: mov r9, qword ptr [rbx + 0x170]
    r9 = v2049;

    // 0x142483c62: mov r12, rsi
    r12 = v4177;

    // 0x142483c8d: or rdx, rcx
    rdx = v4201;

    // 0x142483c93: mov rax, rsi
    rax = v4177;

    // 0x142483cc0: add rdx, rcx
    rdx = v4343;

    // 0x142483ccd: mov rax, qword ptr [rbp - 0x50]
    rax = v2998;

    // 0x142483cd1: mov r12, rax
    r12 = v4361;

    // 0x142483cd4: xor r12, r9
    r12 = v4359;

    // 0x142483cdb: mov rcx, r12
    rcx = v4372;

    // 0x142483ce2: mov r10, r12
    r10 = v4372;

    // 0x142483cf9: xor rax, r12
    rax = v4408;

    // 0x142483d00: mov rcx, rax
    rcx = v4417;

    // 0x142483d07: mov r13, rax
    r13 = v4417;

    // 0x142483d58: mov r13, qword ptr [rbp - 0x10]
    r13 = v2815;

    // 0x142483d5c: imul rdx, r13
    rdx = v4351;

    // 0x142483d71: mov rax, rsi
    rax = v4177;

    // 0x142483d82: mov r8, rax
    r8 = v4595;

    // 0x142483d89: or rcx, r8
    rcx = v4562;

    // 0x142483d8c: mov r8, rsi
    r8 = v4177;

    // 0x142483dbd: or rcx, r9
    rcx = v4679;

    // 0x142483dca: mov r10, qword ptr [rbp - 8]
    r10 = v3806;

    // 0x142483dce: imul rdx, r10
    rdx = v4695;

    // 0x142483de2: mov rdi, qword ptr [rbp - 0x88]
    rdi = v3674;

    // 0x142483de9: mov rcx, rdi
    rcx = v4726;

    // 0x142483df2: mov rax, r11
    rax = v3890;

    // 0x142483df8: mov rbx, qword ptr [rbp - 0x18]
    rbx = v3877;

    // 0x142483dfc: imul rax, rbx
    rax = v4748;

    // 0x142483e13: imul rax, r13
    rax = v4780;

    // 0x142483e2c: mov r11, qword ptr [rbp - 0x48]
    r11 = v3689;

    // 0x142483e30: mov rax, r11
    rax = v4814;

    // 0x142483e43: mov rax, qword ptr [rbp - 0x38]
    rax = v3437;

    // 0x142483e5f: add rcx, rdx
    rcx = v4860;

    // 0x142483e80: imul r8, r10
    r8 = v4889;

    // 0x142483e8d: imul rcx, rbx
    rcx = v4911;

    // 0x142483ea8: mov rsi, qword ptr [rbp - 0xd8]
    rsi = v4210;

    // 0x142483eb3: mov r15, rbx
    r15 = v4953;

    // 0x142483eba: or r9, r15
    r9 = v4927;

    // 0x142483ef1: add rdx, r8
    rdx = v5013;

    // 0x142483ef7: mov r15, rdi
    r15 = v4726;

    // 0x142483efd: imul rdx, r13
    rdx = v5045;

    // 0x142483f04: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v4082;

    // 0x142483f0b: sub r12, rsi
    r12 = t2;

    // 0x142483f0e: mov rdx, qword ptr [rbp - 0x98]
    rdx = v3847;

    // 0x142483f15: or rdx, r13
    rdx = v4537;

    // 0x142483f18: mov r10, r13
    r10 = v4537;

    // 0x142483f1b: imul rdx, r12
    rdx = v5085;

    // 0x142483f1f: add rdx, rsi
    rdx = t3;

    // 0x142483f3d: mov rsi, qword ptr [rbp - 0xc8]
    rsi = v4069;

    // 0x142483f44: mov rax, rsi
    rax = v5138;

    // 0x142483f6e: mov r8, r11
    r8 = v4814;

    // 0x142483f81: mov r8, r15
    r8 = v5061;

    // 0x142483f97: mov r13, qword ptr [rbp - 0xb8]
    r13 = v4838;

    // 0x142483fa2: add rdx, r9
    rdx = v5219;

    // 0x142483fb5: imul rcx, r10
    rcx = v5162;

    // 0x142483fb9: mov rax, rdi
    rax = v5142;

    // 0x142483fc7: mov rbx, qword ptr [rbp - 0x18]
    rbx = v3877;

    // 0x142483fcb: imul rdx, rbx
    rdx = v5233;

    // 0x142483ff3: mov r8, r11
    r8 = v4814;

    // 0x142484023: imul rdx, qword ptr [rbp - 8]
    rdx = v5341;

    // 0x142484039: add rcx, r9
    rcx = v5392;

    // 0x142484042: mov r11, rbx
    r11 = v5277;

    // 0x142484045: imul rcx, rbx
    rcx = v5410;

    // 0x14248406f: mov rax, r10
    rax = v5102;

    // 0x142484072: imul r8, r10
    r8 = v5451;

    // 0x1424840a7: imul r9, rbx
    r9 = v5528;

    // 0x1424840de: mov rbx, rsi
    rbx = v5593;

    // 0x1424840e1: imul r8, r10
    r8 = v5567;

    // 0x1424840ef: mov rsi, qword ptr [rbp - 0x38]
    rsi = v3437;

    // 0x1424840f3: mov r9, rsi
    r9 = v5609;

    // 0x1424840f6: xor r9, rdi
    r9 = v5607;

    // 0x1424840fd: mov rcx, r9
    rcx = v5620;

    // 0x142484104: mov r10, r9
    r10 = v5620;

    // 0x142484123: mov r15, r10
    r15 = v5679;

    // 0x142484137: mov r9, rsi
    r9 = v5609;

    // 0x14248413a: xor r9, r8
    r9 = v5699;

    // 0x142484141: mov rcx, r9
    rcx = v5710;

    // 0x142484148: mov rdi, r9
    rdi = v5710;

    // 0x14248415c: mov rbx, rsi
    rbx = v5609;

    // 0x14248415f: xor rbx, r10
    rbx = v5739;

    // 0x142484166: mov rcx, rbx
    rcx = v5750;

    // 0x14248416d: mov r14, rbx
    r14 = v5750;

    // 0x142484174: shr r14, cl
    r14 = v5765;

    // 0x142484195: mov r14, rcx
    r14 = v5810;

    // 0x1424841a9: mov r9, rsi
    r9 = v5609;

    // 0x1424841ac: xor r9, r8
    r9 = v5830;

    // 0x1424841b3: mov rcx, r9
    rcx = v5841;

    // 0x1424841ba: mov r10, r9
    r10 = v5841;

    // 0x1424841e2: imul r12, rax
    r12 = v5312;

    // 0x1424841f3: imul r10, qword ptr [rbp - 8]
    r10 = v5914;

    // 0x14248420a: mov r9, rsi
    r9 = v5609;

    // 0x14248420d: xor r9, r8
    r9 = v5942;

    // 0x142484214: mov rcx, r9
    rcx = v5953;

    // 0x14248421b: mov r14, r9
    r14 = v5953;

    // 0x142484248: mov r14, rcx
    r14 = v6027;

    // 0x142484255: mov r9, rsi
    r9 = v5609;

    // 0x142484258: xor r9, r8
    r9 = v6031;

    // 0x14248425f: mov rcx, r9
    rcx = v6042;

    // 0x142484266: mov rsi, r9
    rsi = v6042;

    // 0x142484270: mov rax, qword ptr [rbp - 0x40]
    rax = v5283;

    // 0x14248428c: mov rcx, rsi
    rcx = v6093;

    // 0x1424842a3: mov r12, r14
    r12 = v6075;

    // 0x1424842aa: add rax, r10
    rax = v5922;

    // 0x1424842b7: mov r9, r15
    r9 = v6073;

    // 0x1424842ba: xor r9, r8
    r9 = v6156;

    // 0x1424842c1: mov rcx, r9
    rcx = v6167;

    // 0x1424842c8: mov rdi, r9
    rdi = v6167;

    // 0x1424842df: mov rbx, r15
    rbx = v6073;

    // 0x1424842e2: xor rbx, r10
    rbx = v6203;

    // 0x1424842e9: mov rcx, rbx
    rcx = v6214;

    // 0x1424842f0: mov r9, rbx
    r9 = v6214;

    // 0x142484312: mov r10, r15
    r10 = v6073;

    // 0x142484319: xor r10, r8
    r10 = v6265;

    // 0x142484320: mov rcx, r10
    rcx = v6287;

    // 0x142484327: mov rbx, r10
    rbx = v6287;

    // 0x14248433e: mov r14, rcx
    r14 = v6318;

    // 0x14248435f: mov rbx, rcx
    rbx = v6358;

    // 0x142484373: mov r9, r15
    r9 = v6073;

    // 0x142484376: xor r9, r8
    r9 = v6378;

    // 0x14248437d: mov rcx, r9
    rcx = v6389;

    // 0x142484384: mov r10, r9
    r10 = v6389;

    // 0x1424843a5: mov rdi, rcx
    rdi = v6438;

    // 0x1424843b2: mov rsi, qword ptr [rbp - 0x60]
    rsi = v2796;

    // 0x1424843cd: imul r15, rcx
    r15 = v6471;

    // 0x1424843d1: mov rcx, rbx
    rcx = v6365;

    // 0x1424843e5: mov r10, rcx
    r10 = v6516;

    // 0x1424843f2: mov r14, qword ptr [rbp - 0x120]
    r14 = v4043;

    // 0x1424843f9: mov r9, r14
    r9 = v6527;

    // 0x1424843fc: xor r9, r8
    r9 = t4;

    // 0x1424843ff: imul r9, r8
    r9 = t5;

    // 0x142484403: mov rcx, r9
    rcx = v6538;

    // 0x142484406: shr rcx, 0x3c
    rcx = t6;

    // 0x14248440a: mov rdi, r9
    rdi = v6538;

    // 0x14248440d: shr rdi, 0x20
    rdi = t7;

    // 0x142484411: shr rdi, cl
    rdi = t8;

    // 0x142484417: mov r13, r10
    r13 = v6567;

    // 0x142484421: xor rdi, r9
    rdi = t9;

    // 0x142484424: imul rdi, r8
    rdi = t10;

    // 0x142484432: mov r9, r14
    r9 = v6527;

    // 0x142484435: xor r9, r8
    r9 = t11;

    // 0x142484438: imul r9, r8
    r9 = t12;

    // 0x14248443c: mov rcx, r9
    rcx = v6609;

    // 0x14248443f: shr rcx, 0x3c
    rcx = t13;

    // 0x142484443: mov r10, r9
    r10 = v6609;

    // 0x142484446: shr r10, 0x20
    r10 = t14;

    // 0x14248444a: shr r10, cl
    r10 = t15;

    // 0x14248444d: xor r10, r9
    r10 = t16;

    // 0x142484450: imul r10, r8
    r10 = t17;

    // 0x142484454: xor r10, rdi
    r10 = t18;

    // 0x142484461: xor r8, r10
    r8 = t19;

    // 0x14248446e: mov r11, r14
    r11 = v6527;

    // 0x142484471: xor r11, r10
    r11 = t20;

    // 0x142484474: imul r11, r10
    r11 = t21;

    // 0x142484478: mov rcx, r11
    rcx = v6676;

    // 0x14248447b: shr rcx, 0x3c
    rcx = t22;

    // 0x14248447f: mov r9, r11
    r9 = v6676;

    // 0x142484482: shr r9, 0x20
    r9 = t23;

    // 0x142484486: shr r9, cl
    r9 = t24;

    // 0x142484489: xor r9, r11
    r9 = t25;

    // 0x14248448c: imul r9, r10
    r9 = t26;

    // 0x142484490: xor r9, rdi
    r9 = t27;

    // 0x14248449d: mov r11, r14
    r11 = v6527;

    // 0x1424844a0: xor r11, r10
    r11 = t28;

    // 0x1424844a3: imul r11, r10
    r11 = t29;

    // 0x1424844a7: mov rcx, r11
    rcx = v6734;

    // 0x1424844aa: shr rcx, 0x3c
    rcx = t30;

    // 0x1424844ae: mov rbx, r11
    rbx = v6734;

    // 0x1424844b1: shr rbx, 0x20
    rbx = t31;

    // 0x1424844b5: shr rbx, cl
    rbx = t32;

    // 0x1424844c2: xor rcx, r9
    rcx = t33;

    // 0x1424844c5: or rcx, r8
    rcx = t34;

    // 0x1424844c8: xor rbx, r11
    rbx = t35;

    // 0x1424844cb: imul rbx, r10
    rbx = t36;

    // 0x1424844cf: xor rbx, rdi
    rbx = t37;

    // 0x1424844dc: xor r10, rbx
    r10 = t38;

    // 0x1424844f4: mov r11, qword ptr [rbp - 0x10]
    r11 = v2815;

    // 0x1424844fe: add rdi, r9
    rdi = v6806;

    // 0x142484515: imul r8, rsi
    r8 = v6843;

    // 0x14248451b: or r10, rcx
    r10 = t39;

    // 0x14248451e: setne bl
    rbx = t40;

    // 0x142484521: and ebx, dword ptr [rbp - 0x9c]
    rbx = t41;

    // 0x142484527: mov rcx, r11
    rcx = v6822;

    // 0x14248452d: and ecx, ebx
    rcx = t42;

    // 0x14248452f: mov rsi, rcx
    rsi = v6902;

    // 0x142484540: mov rbx, qword ptr [rbp - 0x50]
    rbx = v2998;

    // 0x142484544: xor rbx, r10
    rbx = v6922;

    // 0x14248454b: mov rcx, rbx
    rcx = v6933;

    // 0x142484552: mov r11, rbx
    r11 = v6933;

    // 0x14248456d: sub r11, r9
    r11 = v6988;

    // 0x14248459b: add rcx, rax
    rcx = v7040;

    // 0x1424845a2: mov rsi, r14
    rsi = v6527;

    // 0x1424845a5: mov r9d, esi
    r9 = t43;

    // 0x1424845ad: and r9d, ebx
    r9 = t44;

    // 0x1424845b0: mov eax, esi
    rax = t45;

    // 0x1424845b2: and eax, 0x1de412
    rax = t46;

    // 0x1424845b7: add eax, eax
    rax = t47;

    // 0x1424845b9: lea r10d, [r14 + 0x3de412]
    r10 = t48;

    // 0x1424845c0: and r10d, ebx
    r10 = t49;

    // 0x1424845c3: neg eax
    rax = t50;

    // 0x1424845c5: lea r15d, [r14 + rax]
    r15 = t51;

    // 0x1424845c9: add r15d, 0x3de412
    r15 = t52;

    // 0x1424845d0: and r15d, ebx
    r15 = t53;

    // 0x1424845d3: mov rcx, r14
    rcx = v6527;

    // 0x1424845d6: shr rcx, 0x16
    rcx = t54;

    // 0x1424845da: mov edi, ecx
    rdi = t55;

    // 0x1424845dc: and edi, ebx
    rdi = t56;

    // 0x1424845e4: mov r8, r14
    r8 = v6527;

    // 0x1424845e7: mov rax, r14
    rax = v6527;

    // 0x1424845ea: shr r8, 0x15
    r8 = t57;

    // 0x1424845ee: and r8d, 0x2c5617
    r8 = t58;

    // 0x1424845fa: seta bl
    rbx = t59;

    // 0x142484600: adc ecx, 0x362b0b
    rcx = t60;

    // 0x142484606: mov r9d, ecx
    r9 = t60;

    // 0x142484609: sub r9d, r8d
    r9 = t61;

    // 0x14248460c: sub r9d, ebx
    r9 = t62;

    // 0x14248460f: mov r10d, r9d
    r10 = t62;

    // 0x142484612: shl r9, 0x16
    r9 = t63;

    // 0x142484616: or r15, r9
    r15 = t64;

    // 0x142484619: and r10d, r11d
    r10 = t65;

    // 0x14248461c: and ecx, r11d
    rcx = t66;

    // 0x14248461f: mov r9, r14
    r9 = v6527;

    // 0x142484622: shr r9, 0x2c
    r9 = t67;

    // 0x142484626: mov r11, r14
    r11 = v6527;

    // 0x142484629: shr r11, 0x2b
    r11 = t68;

    // 0x14248462d: and r11d, 0x646d5
    r11 = t69;

    // 0x14248463a: seta r14b
    r14 = t70;

    // 0x142484648: mov rsi, qword ptr [rbp - 0x100]
    rsi = v5649;

    // 0x142484653: add r8d, ebx
    r8 = t71;

    // 0x142484656: neg r8d
    r8 = t72;

    // 0x142484662: sete dl
    rdx = t73;

    // 0x142484665: and edx, ebx
    rdx = t74;

    // 0x142484667: or edx, r14d
    rdx = t75;

    // 0x14248466a: add edx, r11d
    rdx = t76;

    // 0x14248466f: adc r9d, 0
    r9 = t77;

    // 0x142484673: sub r9d, edx
    r9 = t78;

    // 0x142484680: and r15, rcx
    r15 = t79;

    // 0x142484683: add r9d, 0x3236a
    r9 = t80;

    // 0x14248468a: shl r9, 0x2c
    r9 = t81;

    // 0x14248468e: or r15, r9
    r15 = t82;

    // 0x14248469b: imul rcx, qword ptr [rbp - 0x20]
    rcx = t83;

    // 0x1424846a0: sub rcx, r15
    rcx = t84;

    // 0x1424846a3: imul rcx, qword ptr [rbp - 8]
    rcx = v7454;

    // 0x1424846b2: imul rsi, r15
    rsi = t85;

    // 0x1424846b6: sub rsi, rcx
    rsi = t86;

    // 0x1424846bd: mov edi, eax
    rdi = t87;

    // 0x1424846bf: and edi, 0x64a39c
    rdi = t88;

    // 0x1424846c5: add edi, edi
    rdi = t89;

    // 0x1424846cd: lea r14d, [rax + r11]
    r14 = t90;

    // 0x1424846d6: and r14d, edx
    r14 = t91;

    // 0x1424846d9: neg edi
    rdi = t92;

    // 0x1424846db: add edi, eax
    rdi = t93;

    // 0x1424846dd: add edi, 0x264a39c
    rdi = t94;

    // 0x1424846e3: and edi, edx
    rdi = t95;

    // 0x1424846e5: mov r8, rax
    r8 = v7170;

    // 0x1424846e8: shr r8, 0x1a
    r8 = t96;

    // 0x1424846ec: mov r10, rax
    r10 = v7170;

    // 0x1424846ef: shr r10, 0x19
    r10 = t97;

    // 0x1424846f3: and r10d, 0x2402193
    r10 = t98;

    // 0x142484700: setb r9b
    r9 = t99;

    // 0x142484709: seta bl
    rbx = t100;

    // 0x14248470c: add r8d, r9d
    r8 = t101;

    // 0x142484715: lea r11d, [r8 + r12]
    r11 = t102;

    // 0x142484719: mov r14d, r11d
    r14 = t102;

    // 0x14248471c: and r14d, edx
    r14 = t103;

    // 0x14248471f: sub r11d, r10d
    r11 = t104;

    // 0x142484722: sub r11d, ebx
    r11 = t105;

    // 0x142484725: and edx, r11d
    rdx = t106;

    // 0x142484728: shl r11, 0x1a
    r11 = t107;

    // 0x14248472c: or rdi, r11
    rdi = t108;

    // 0x14248472f: mov r11, rax
    r11 = v7170;

    // 0x142484732: shr r11, 0x34
    r11 = t109;

    // 0x142484736: shr rax, 0x33
    rax = t110;

    // 0x14248473a: and eax, 0xbd5
    rax = t111;

    // 0x142484749: sete r13b
    r13 = t112;

    // 0x14248474d: and r13d, r9d
    r13 = t113;

    // 0x142484756: setb r9b
    r9 = t114;

    // 0x14248475a: or r9d, r13d
    r9 = t115;

    // 0x142484763: lea r15, [rcx + r15]
    r15 = t116;

    // 0x142484767: seta r8b
    r8 = t117;

    // 0x14248476b: add r10d, ebx
    r10 = t118;

    // 0x14248476e: neg r10d
    r10 = t119;

    // 0x14248477a: sete cl
    rcx = t120;

    // 0x14248477d: and ecx, ebx
    rcx = t121;

    // 0x14248477f: or ecx, r8d
    rcx = t122;

    // 0x142484782: add ecx, eax
    rcx = t123;

    // 0x142484784: add r9d, r11d
    r9 = t124;

    // 0x142484787: sub r9d, ecx
    r9 = t125;

    // 0x142484794: and r12, rdi
    r12 = t126;

    // 0x142484797: add r9d, 0xdea
    r9 = t127;

    // 0x14248479e: shl r9, 0x34
    r9 = t128;

    // 0x1424847a2: or r12, r9
    r12 = t129;

    // 0x1424847a5: mov rdx, r12
    rdx = v7872;

    // 0x1424847a8: sub rdx, r15
    rdx = t130;

    // 0x1424847ab: mov rdi, qword ptr [rbp - 0x20]
    rdi = v4017;

    // 0x1424847af: sub rdi, r15
    rdi = t131;

    // 0x1424847b2: mov rax, qword ptr [rbp - 0x60]
    rax = v2796;

    // 0x1424847be: mov r11, qword ptr [rbp - 0x140]
    r11 = v5264;

    // 0x1424847c5: mov r14, r11
    r14 = v7918;

    // 0x1424847cb: sub r14, r15
    r14 = t132;

    // 0x1424847ce: lea rax, [r15 + rsi]
    rax = v7766;

    // 0x1424847d2: sub rdx, rsi
    rdx = v7881;

    // 0x1424847d5: mov rcx, rdi
    rcx = v7891;

    // 0x1424847d8: sub rcx, rsi
    rcx = v7947;

    // 0x1424847db: sub r14, rsi
    r14 = v7929;

    // 0x1424847de: mov rsi, qword ptr [rbp - 0x28]
    rsi = v6479;

    // 0x1424847e2: imul rdx, rsi
    rdx = v7939;

    // 0x1424847e6: add rax, rdx
    rax = t133;

    // 0x1424847e9: sub rcx, rdx
    rcx = t134;

    // 0x1424847ec: sub r14, rdx
    r14 = t135;

    // 0x1424847ef: mov r9, qword ptr [rbp - 0xb0]
    r9 = v6567;

    // 0x1424847fa: add rax, rcx
    rax = v7971;

    // 0x1424847fd: sub r14, rcx
    r14 = v7987;

    // 0x142484800: mov rcx, qword ptr [rbp - 0x10]
    rcx = v6902;

    // 0x142484804: or rcx, qword ptr [rbp - 0x18]
    rcx = t136;

    // 0x142484808: imul r14, rcx
    r14 = t137;

    // 0x14248480c: mov r8, rcx
    r8 = v8019;

    // 0x14248480f: add r14, rax
    r14 = t138;

    // 0x142484812: mov rcx, qword ptr [rbp - 0x108]
    rcx = v6009;

    // 0x142484820: mov rax, qword ptr [rbp - 0x38]
    rax = v3437;

    // 0x142484824: mov rdx, qword ptr [rbp - 0x70]
    rdx = v4030;

    // 0x142484828: sub rdx, rax
    rdx = v8051;

    // 0x14248482b: or r9, rsi
    r9 = v7965;

    // 0x142484842: mov r10, qword ptr [rbp - 8]
    r10 = v3806;

    // 0x14248484c: imul rdx, r10
    rdx = v8053;

    // 0x142484850: mov rcx, qword ptr [rbp - 0x80]
    rcx = v4147;

    // 0x142484854: sub rcx, rax
    rcx = v8122;

    // 0x142484857: sub rcx, rdx
    rcx = t139;

    // 0x14248485a: add rdx, rax
    rdx = v8118;

    // 0x142484861: imul rcx, r8
    rcx = t140;

    // 0x142484865: add rcx, rdx
    rcx = t141;

    // 0x14248486c: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v4177;

    // 0x142484873: mov rax, qword ptr [rbp - 0x78]
    rax = v2792;

    // 0x14248487a: imul rcx, r8
    rcx = t142;

    // 0x14248487e: add rcx, rax
    rcx = t143;

    // 0x142484885: imul r10, qword ptr [rbp - 0x168]
    r10 = v3646;

    // 0x142484890: mov rdi, qword ptr [rbp - 0x158]
    rdi = v4056;

    // 0x142484897: or eax, edi
    rax = t144;

    // 0x142484899: lea ecx, [r11 + rdi]
    rcx = t145;

    // 0x14248489d: mov ebx, ecx
    rbx = t145;

    // 0x1424848a1: mov edx, edi
    rdx = t146;

    // 0x1424848a8: and edx, esi
    rdx = t147;

    // 0x1424848aa: and ebx, esi
    rbx = t148;

    // 0x1424848ae: mov rax, rdi
    rax = v8223;

    // 0x1424848b1: mov r15, rdi
    r15 = v8223;

    // 0x1424848b4: shr rax, 0x1d
    rax = t149;

    // 0x1424848b8: mov r13d, eax
    r13 = t150;

    // 0x1424848bb: and r13d, esi
    r13 = t151;

    // 0x1424848be: mov rdi, r11
    rdi = v7918;

    // 0x1424848c5: lea r8d, [rdi + rax]
    r8 = t152;

    // 0x1424848c9: or eax, edi
    rax = t153;

    // 0x1424848d7: seta dl
    rdx = t154;

    // 0x1424848da: add r8d, esi
    r8 = t152;

    // 0x1424848dd: mov ebx, r8d
    rbx = t152;

    // 0x1424848e3: sub r8d, edx
    r8 = t155;

    // 0x1424848e6: mov r9d, r8d
    r9 = t155;

    // 0x1424848e9: shl r8, 0x1d
    r8 = t156;

    // 0x1424848ed: or rcx, r8
    rcx = v8379;

    // 0x1424848f6: and ebx, r8d
    rbx = t157;

    // 0x1424848f9: and r9d, r8d
    r9 = t158;

    // 0x1424848fc: shr r15, 0x3a
    r15 = t159;

    // 0x142484907: or r8b, r15b
    r8 = t160;

    // 0x14248490d: seta r13b
    r13 = t161;

    // 0x142484926: seta bl
    rbx = t162;

    // 0x142484929: add eax, edx
    rax = t163;

    // 0x14248492b: neg eax
    rax = t164;

    // 0x142484932: sete al
    rax = t165;

    // 0x142484935: add r11b, r15b
    r11 = t160;

    // 0x142484938: add r11b, sil
    r11 = t160;

    // 0x14248493b: and dl, al
    rdx = t166;

    // 0x14248493d: or dl, bl
    rdx = t167;

    // 0x14248493f: add dl, r8b
    rdx = t168;

    // 0x142484942: sub r11b, dl
    r11 = t169;

    // 0x14248494f: and rcx, rax
    rcx = t170;

    // 0x142484952: add rcx, qword ptr [rbp - 0x170]
    rcx = t171;

    // 0x142484959: movzx eax, r11b
    rax = t172;

    // 0x14248495d: shl rax, 0x3a
    rax = t173;

    // 0x142484961: add rcx, rax
    rcx = t174;

    // 0x142484964: sub rcx, r10
    rcx = t175;

    // 0x142484967: add r10, qword ptr [rbp - 0x180]
    r10 = t176;

    // 0x142484978: add rax, r10
    rax = t177;

    // 0x14248497b: mov r11, qword ptr [rbp - 0x68]
    r11 = v8030;

    // 0x14248497f: imul rcx, r11
    rcx = t178;

    // 0x142484983: add rax, rcx
    rax = t179;

    // 0x14248498a: mov rax, qword ptr [rbp - 0x38]
    rax = v3437;

    // 0x14248498e: mov rbx, qword ptr [rbp - 0x30]
    rbx = v4792;

    // 0x142484992: sub rax, rbx
    rax = v8645;

    // 0x142484995: mov rcx, rax
    rcx = v8649;

    // 0x1424849ab: sub rsi, rcx
    rsi = v8665;

    // 0x1424849b3: add rsi, rcx
    rsi = v8659;

    // 0x1424849b6: sub rax, rsi
    rax = v8649;

    // 0x1424849b9: mov rdi, qword ptr [rbp - 0x160]
    rdi = v4173;

    // 0x1424849c0: sub rdi, rsi
    rdi = v8697;

    // 0x1424849c3: mov r13, qword ptr [rbp - 0x90]
    r13 = v4479;

    // 0x1424849ca: sub r13, rsi
    r13 = v8707;

    // 0x1424849d6: add rcx, rax
    rcx = v8719;

    // 0x1424849d9: mov rsi, rdi
    rsi = v8699;

    // 0x1424849dc: sub rsi, rbx
    rsi = v8731;

    // 0x1424849df: sub rsi, rax
    rsi = v8733;

    // 0x1424849e2: mov rdx, r13
    rdx = v8709;

    // 0x1424849e5: sub rdx, rbx
    rdx = v8749;

    // 0x1424849e8: sub rdx, rax
    rdx = v8751;

    // 0x1424849f0: add rcx, rsi
    rcx = v8767;

    // 0x1424849f3: sub rdx, rsi
    rdx = v8759;

    // 0x1424849fb: add rdx, rcx
    rdx = v8771;

    // 0x142484a05: mov rdx, qword ptr [rbp - 0x60]
    rdx = v2796;

    // 0x142484a0d: mov rcx, qword ptr [rbp - 0x98]
    rcx = v3847;

    // 0x142484a16: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v4082;

    // 0x142484a1d: mov rdi, qword ptr [rbp - 0x48]
    rdi = v6073;

    // 0x142484a21: sub rsi, rdi
    rsi = v8825;

    // 0x142484a2a: mov r10, qword ptr [rbp - 0xb0]
    r10 = v6567;

    // 0x142484a31: or rax, r10
    rax = v8846;

    // 0x142484a38: mov rsi, rbx
    rsi = v8647;

    // 0x142484a3b: sub rsi, rdi
    rsi = v8859;

    // 0x142484a3e: sub rsi, rax
    rsi = v8861;

    // 0x142484a41: add rax, rdi
    rax = v8827;

    // 0x142484a48: add rsi, rax
    rsi = v8877;

    // 0x142484a5d: mov r15, qword ptr [rbp - 0x178]
    r15 = v4095;

    // 0x142484a68: mov r13, qword ptr [rbp - 0x28]
    r13 = v6479;

    // 0x142484a75: mov r8, rax
    r8 = v8929;

    // 0x142484a86: mov rcx, r8
    rcx = v8933;

    // 0x142484a8d: add rcx, rdi
    rcx = v8914;

    // 0x142484aa6: add rsi, r8
    rsi = v8953;

    // 0x142484aa9: add r15, r8
    r15 = v8953;

    // 0x142484ab0: add rcx, rsi
    rcx = v8983;

    // 0x142484ab3: sub r15, rsi
    r15 = v8975;

    // 0x142484aba: add r15, rcx
    r15 = v8987;

    // 0x142484aca: mov rdi, qword ptr [rbp - 0x188]
    rdi = v4108;

    // 0x142484ad1: sub rdi, rsi
    rdi = t180;

    // 0x142484ade: add rcx, rdi
    rcx = t181;

    // 0x142484ae1: mov r9, qword ptr [rbp - 0x128]
    r9 = v6438;

    // 0x142484aef: mov r8, qword ptr [rbp - 0xb8]
    r8 = v4838;

    // 0x142484b0e: mov rdi, r11
    rdi = v8620;

    // 0x142484b11: mov rdx, r11
    rdx = v8620;

    // 0x142484b14: or rdi, qword ptr [rbp - 0x98]
    rdi = v9087;

    // 0x142484b1b: or rdi, r8
    rdi = t182;

    // 0x142484b1e: imul rdi, rcx
    rdi = t183;

    // 0x142484b2f: add rcx, rdi
    rcx = t184;

    // 0x142484b32: or rax, qword ptr [rbp - 0x18]
    rax = v8929;

    // 0x142484b36: or rax, qword ptr [rbp - 0x10]
    rax = t185;

    // 0x142484b3a: mov r9, r10
    r9 = v8846;

    // 0x142484b3d: or rax, r10
    rax = v9134;

    // 0x142484b4a: imul rdi, rax
    rdi = t186;

    // 0x142484b58: add rsi, rdi
    rsi = t187;

    // 0x142484b63: mov r8, qword ptr [rbp - 0x38]
    r8 = v3437;

    // 0x142484b67: mov r10, qword ptr [rbp - 0x198]
    r10 = v4134;

    // 0x142484b6e: sub r10, r8
    r10 = v9172;

    // 0x142484b71: mov r11, qword ptr [rbp - 8]
    r11 = v3806;

    // 0x142484b75: mov rax, r11
    rax = v9182;

    // 0x142484b78: mov rbx, qword ptr [rbp - 0x40]
    rbx = v6075;

    // 0x142484b7c: or rax, rbx
    rax = v9184;

    // 0x142484b7f: mov rdi, rax
    rdi = v9188;

    // 0x142484b82: imul rdi, r10
    rdi = v9174;

    // 0x142484b86: add r8, rdi
    r8 = v9197;

    // 0x142484b89: sub r12, r8
    r12 = t188;

    // 0x142484b8c: imul r12, r13
    r12 = v9209;

    // 0x142484b90: add r8, r12
    r8 = t189;

    // 0x142484b93: add r12, rdi
    r12 = t190;

    // 0x142484b96: sub r10, r12
    r10 = t191;

    // 0x142484b99: mov rdi, qword ptr [rbp - 0xd0]
    rdi = v4177;

    // 0x142484ba7: mov r12, r9
    r12 = v9141;

    // 0x142484bb9: mov r9, qword ptr [rbp - 0xd8]
    r9 = v4210;

    // 0x142484bcb: or rdi, r9
    rdi = v9263;

    // 0x142484bd5: mov r9, qword ptr [rbp - 0x1a0]
    r9 = v3588;

    // 0x142484bdc: mov r13, qword ptr [rbp - 0x58]
    r13 = v7052;

    // 0x142484be7: mov r14, qword ptr [rbp - 0x80]
    r14 = v8163;

    // 0x142484bef: mov r14, qword ptr [rbp - 0x50]
    r14 = v8198;

    // 0x142484bf7: mov r14, qword ptr [rbp - 0x78]
    r14 = v8626;

    // 0x142484c02: mov r14, qword ptr [rbp - 0x90]
    r14 = v8791;

    // 0x142484c10: mov r14, qword ptr [rbp - 0x30]
    r14 = v8889;

    // 0x142484c30: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v4289;

    // 0x142484c4e: sub rdi, r8
    rdi = t192;

    // 0x142484c51: add rdi, rcx
    rdi = v9469;

    // 0x142484c54: sub rdi, r10
    rdi = v9477;

    // 0x142484c57: mov r14, rdx
    r14 = v9089;

    // 0x142484c5a: imul rdi, rdx
    rdi = t193;

    // 0x142484c5e: add rdi, r8
    rdi = t194;

    // 0x142484c61: add rdi, r10
    rdi = v9499;

    // 0x142484c83: mov rsi, qword ptr [rbp - 0x88]
    rsi = v3674;

    // 0x142484c91: mov r10, qword ptr [rbp - 0x1a8]
    r10 = v4160;

    // 0x142484c98: sub r10, rsi
    r10 = t195;

    // 0x142484ca5: add r10, rdi
    r10 = t196;

    // 0x142484ca8: mov r8, r11
    r8 = v9182;

    // 0x142484cab: imul r8, r10
    r8 = v9563;

    // 0x142484caf: add rcx, r8
    rcx = t197;

    // 0x142484cb2: sub rdx, rcx
    rdx = t198;

    // 0x142484cbf: add rcx, rdx
    rcx = t199;

    // 0x142484cc6: sub r10, r8
    r10 = t200;

    // 0x142484cc9: sub r10, rcx
    r10 = v9607;

    // 0x142484ccc: imul r10, qword ptr [rbp - 0x20]
    r10 = v9615;

    // 0x142484cd1: add r8, rsi
    r8 = t201;

    // 0x142484cd4: mov rdx, qword ptr [rbp - 0x48]
    rdx = v6073;

    // 0x142484cd8: sub rdx, r8
    rdx = t202;

    // 0x142484cdb: sub rdx, rcx
    rdx = v9637;

    // 0x142484cde: sub rdx, r10
    rdx = t203;

    // 0x142484ce1: add rdx, rdi
    rdx = t204;

    // 0x142484ce4: add r8, rcx
    r8 = v9627;

    // 0x142484ce7: add r8, r10
    r8 = t205;

    // 0x142484cf4: add rcx, r8
    rcx = t206;

    // 0x142484cf7: imul rdx, r14
    rdx = t207;

    // 0x142484cfb: add rcx, rdx
    rcx = t208;

    // 0x142484d1d: mov rdi, qword ptr [rbp - 0xe8]
    rdi = v4004;

    // 0x142484d27: add rdx, rcx
    rdx = v9728;

    // 0x142484d42: add rsi, rcx
    rsi = v9750;

    // 0x142484d49: add rsi, rdx
    rsi = v9752;

    // 0x142484d6b: add rdx, rcx
    rdx = v9789;

    // 0x142484d8d: add rdx, rcx
    rdx = v9816;

    // 0x142484d97: mov rdx, qword ptr [rbp - 0x150]
    rdx = v5679;

    // 0x142484d9e: mov rsi, qword ptr [rbp - 0x148]
    rsi = v6093;

    // 0x142484dbc: mov rsi, rdx
    rsi = v9863;

    // 0x142484dcc: add rdx, rcx
    rdx = v9875;

    // 0x142484de0: imul rcx, rax
    rcx = v9902;

    // 0x142484dee: imul rdx, rax
    rdx = v9908;

    // 0x142484dff: imul rax, qword ptr [rbp - 0x28]
    rax = v9916;

    // 0x142484e18: sub rdx, rsi
    rdx = v9928;

    // 0x142484e28: imul rdi, r14
    rdi = t209;

    // 0x142484e36: add rcx, rsi
    rcx = v9980;

    // 0x142484e39: add rcx, rdi
    rcx = t210;

    // 0x142484e46: add rax, rcx
    rax = t211;

    // 0x142484e49: add rax, r13
    rax = t212;

    // 0x142484e4c: mov r12, r9
    r12 = v9317;

    // 0x142484e56: pop rbp
    rbp = v2057;

    // 0x140425e16: mov rsp, r12
    rsp = v10022;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v8032;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v9343;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v9356;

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
    r9 = v9369;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v9382;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v9395;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = v9007;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v9119;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = v9166;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v9507;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v9699;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v10056;

    // 0x14014ff7b: mov rax, rcx
    rax = v10050;

    // 0x14014ff88: mov r10, rsi
    r10 = v10184;

    // 0x14014ff8b: imul r10, r8
    r10 = t213;

    // 0x14014ff8f: mov rbx, r10
    rbx = v10192;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t214;

    // 0x14014ff96: mov rcx, r10
    rcx = v10192;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t215;

    // 0x14014ff9d: shr rbx, cl
    rbx = t216;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v10106;

    // 0x14014ffa3: xor rbx, r10
    rbx = t217;

    // 0x14014ffa6: imul rbx, r8
    rbx = t218;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t219;

    // 0x14014ffad: shl rax, 0x30
    rax = t220;

    // 0x14014ffb1: or rax, r9
    rax = t221;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t222;

    // 0x14014ffc9: neg rcx
    rcx = t223;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t224;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t225;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t226;

    // 0x14014fff8: imul rdx, rbx
    rdx = t227;

    // 0x140150003: sub r9, rdx
    r9 = t228;

    // 0x140150006: mov rdx, rax
    rdx = v10248;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t229;
    *(uint8_t*)0x7fff001fee4e = t230;
    *(uint8_t*)0x7fff001fee4d = t231;
    *(uint8_t*)0x7fff001fee4c = t232;
    *(uint8_t*)0x7fff001fee4b = t233;
    *(uint8_t*)0x7fff001fee4a = t234;
    *(uint8_t*)0x7fff001fee49 = t235;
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
    *(uint8_t*)0x7fff001fee77 = t236;
    *(uint8_t*)0x7fff001fee76 = t237;
    *(uint8_t*)0x7fff001fee75 = t238;
    *(uint8_t*)0x7fff001fee74 = t239;
    *(uint8_t*)0x7fff001fee73 = t240;
    *(uint8_t*)0x7fff001fee72 = t241;
    *(uint8_t*)0x7fff001fee71 = t242;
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
    *(uint8_t*)0x7fff001fee97 = t243;
    *(uint8_t*)0x7fff001fee96 = t244;
    *(uint8_t*)0x7fff001fee95 = t245;
    *(uint8_t*)0x7fff001fee94 = t246;
    *(uint8_t*)0x7fff001fee93 = t247;
    *(uint8_t*)0x7fff001fee92 = t248;
    *(uint8_t*)0x7fff001fee91 = t249;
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
    *(uint8_t*)0x7fff001feecf = t250;
    *(uint8_t*)0x7fff001feece = t251;
    *(uint8_t*)0x7fff001feecd = t252;
    *(uint8_t*)0x7fff001feecc = t253;
    *(uint8_t*)0x7fff001feecb = t254;
    *(uint8_t*)0x7fff001feeca = t255;
    *(uint8_t*)0x7fff001feec9 = t256;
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
    *(uint8_t*)0x7fff001fee27 = t257;
    *(uint8_t*)0x7fff001fee26 = t258;
    *(uint8_t*)0x7fff001fee25 = t259;
    *(uint8_t*)0x7fff001fee24 = t260;
    *(uint8_t*)0x7fff001fee23 = t261;
    *(uint8_t*)0x7fff001fee22 = t262;
    *(uint8_t*)0x7fff001fee21 = t263;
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
    *(uint8_t*)0x7fff001fef2f = t264;
    *(uint8_t*)0x7fff001fef2e = t265;
    *(uint8_t*)0x7fff001fef2d = t266;
    *(uint8_t*)0x7fff001fef2c = t267;
    *(uint8_t*)0x7fff001fef2b = t268;
    *(uint8_t*)0x7fff001fef2a = t269;
    *(uint8_t*)0x7fff001fef29 = t270;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t271;
    *(uint8_t*)0x7fff001fef3e = t272;
    *(uint8_t*)0x7fff001fef3d = t273;
    *(uint8_t*)0x7fff001fef3c = t274;
    *(uint8_t*)0x7fff001fef3b = t275;
    *(uint8_t*)0x7fff001fef3a = t276;
    *(uint8_t*)0x7fff001fef39 = t277;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t278;
    *(uint8_t*)0x7fff001fef46 = t279;
    *(uint8_t*)0x7fff001fef45 = t280;
    *(uint8_t*)0x7fff001fef44 = t281;
    *(uint8_t*)0x7fff001fef43 = t282;
    *(uint8_t*)0x7fff001fef42 = t283;
    *(uint8_t*)0x7fff001fef41 = t284;
    *(uint64_t*)0x7fff001fef40 = v2055;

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
    *(uint8_t*)0x7fff001fef67 = t285;
    *(uint8_t*)0x7fff001fef66 = t286;
    *(uint8_t*)0x7fff001fef65 = t287;
    *(uint8_t*)0x7fff001fef64 = t288;
    *(uint8_t*)0x7fff001fef63 = t289;
    *(uint8_t*)0x7fff001fef62 = t290;
    *(uint8_t*)0x7fff001fef61 = t291;
    *(uint64_t*)0x7fff001fef60 = v2057;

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
    *(uint8_t*)0x7fff001fef97 = t292;
    *(uint8_t*)0x7fff001fef96 = t293;
    *(uint8_t*)0x7fff001fef95 = t294;
    *(uint8_t*)0x7fff001fef94 = t295;
    *(uint8_t*)0x7fff001fef93 = t296;
    *(uint8_t*)0x7fff001fef92 = t297;
    *(uint8_t*)0x7fff001fef91 = t298;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t299;
    *(uint8_t*)0x7fff001fef9e = t300;
    *(uint8_t*)0x7fff001fef9d = t301;
    *(uint8_t*)0x7fff001fef9c = t302;
    *(uint8_t*)0x7fff001fef9b = t303;
    *(uint8_t*)0x7fff001fef9a = t304;
    *(uint8_t*)0x7fff001fef99 = t305;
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
    *(uint8_t*)0x7fff001fefb7 = t306;
    *(uint8_t*)0x7fff001fefb6 = t307;
    *(uint8_t*)0x7fff001fefb5 = t308;
    *(uint8_t*)0x7fff001fefb4 = t309;
    *(uint8_t*)0x7fff001fefb3 = t310;
    *(uint8_t*)0x7fff001fefb2 = t311;
    *(uint8_t*)0x7fff001fefb1 = t312;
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

    // 0x14042bf66: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14020c612: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14020c623: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1424837ac: push rbp
    *(uint8_t*)0x7fff001fee37 = t285;
    *(uint8_t*)0x7fff001fee36 = t286;
    *(uint8_t*)0x7fff001fee35 = t287;
    *(uint8_t*)0x7fff001fee34 = t288;
    *(uint8_t*)0x7fff001fee33 = t289;
    *(uint8_t*)0x7fff001fee32 = t290;
    *(uint8_t*)0x7fff001fee31 = t291;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1424837d8: cmp r14, rax
    *(bytes<0>*)<sym> = 0x16e2095f3bc77f2c;

    // 0x1424837e1: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v2815;

    // 0x1424837fe: mov qword ptr [rbp - 0x78], rdi
    *(uint64_t*)0x7fff001fedb8 = v2792;

    // 0x142483811: cmp ecx, esi
    *(bytes<0>*)<sym> = 0xfffffc00;

    // 0x14248382e: cmp edi, ebx
    *(bytes<0>*)<sym> = 0xfffd0000;

    // 0x142483833: test edx, 0x1fffffff
    *(bytes<0>*)<sym> = 0x30000;

    // 0x1424838dd: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1424838e5: mov dword ptr [rbp - 0x30], eax
    *(uint32_t*)0x7fff001fee00 = 0x1;

    // 0x1424838f5: mov qword ptr [rbp - 0x50], r10
    *(uint64_t*)0x7fff001fede0 = v2998;

    // 0x14248391e: mov qword ptr [rbp - 0x68], r8
    *(uint64_t*)0x7fff001fedc8 = v3112;

    // 0x14248392f: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142483967: mov dword ptr [rbp - 0x9c], eax
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x1;
    *(uint32_t*)0x7fff001fed94 = 0x1;

    // 0x14248397a: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142483985: mov dword ptr [rbp - 0x58], ecx
    *(uint32_t*)0x7fff001fedd8 = 0x1;

    // 0x1424839fe: mov qword ptr [rbp - 0x38], rdi
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v3437;

    // 0x142483a31: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v3486;

    // 0x142483a56: mov qword ptr [rbp - 0x180], rsi
    *(uint8_t*)0x7fff001fecb7 = 0x45;
    *(uint8_t*)0x7fff001fecb6 = 0xb8;
    *(uint8_t*)0x7fff001fecb5 = 0xa5;
    *(uint8_t*)0x7fff001fecb4 = 0x4e;
    *(uint8_t*)0x7fff001fecb3 = 0x28;
    *(uint8_t*)0x7fff001fecb2 = 0xb2;
    *(uint8_t*)0x7fff001fecb1 = 0xed;
    *(uint64_t*)0x7fff001fecb0 = v3605;

    // 0x142483a6a: mov qword ptr [rbp - 0x170], rdi
    *(uint8_t*)0x7fff001fecc7 = 0x98;
    *(uint8_t*)0x7fff001fecc6 = 0x80;
    *(uint8_t*)0x7fff001fecc5 = 0x61;
    *(uint8_t*)0x7fff001fecc4 = 0x19;
    *(uint8_t*)0x7fff001fecc3 = 0xcc;
    *(uint8_t*)0x7fff001fecc2 = 0xa;
    *(uint8_t*)0x7fff001fecc1 = 0xfb;
    *(uint64_t*)0x7fff001fecc0 = v3625;

    // 0x142483a7b: mov qword ptr [rbp - 0x168], rsi
    *(uint8_t*)0x7fff001feccf = t313;
    *(uint8_t*)0x7fff001fecce = t314;
    *(uint8_t*)0x7fff001feccd = t315;
    *(uint8_t*)0x7fff001feccc = t316;
    *(uint8_t*)0x7fff001feccb = t317;
    *(uint8_t*)0x7fff001fecca = t318;
    *(uint8_t*)0x7fff001fecc9 = t319;
    *(uint64_t*)0x7fff001fecc8 = v3646;

    // 0x142483a96: mov qword ptr [rbp - 0x88], rsi
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x7f;
    *(uint8_t*)0x7fff001fedac = 0xff;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x1f;
    *(uint8_t*)0x7fff001feda9 = 0xf0;
    *(uint64_t*)0x7fff001feda8 = v3674;

    // 0x142483aa7: mov qword ptr [rbp - 0x48], rdi
    *(uint64_t*)0x7fff001fede8 = v3689;

    // 0x142483afb: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142483b09: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v3806;

    // 0x142483b22: cmp r14, r10
    *(bytes<0>*)<sym> = 0x7b5537a8a020f2b1;

    // 0x142483b29: mov qword ptr [rbp - 0x98], r11
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v3847;

    // 0x142483b3c: cmp r14, r10
    *(bytes<0>*)<sym> = 0x7b5537a8a020f2b2;

    // 0x142483b43: mov qword ptr [rbp - 0x18], rdi
    *(uint64_t*)0x7fff001fee18 = v3877;

    // 0x142483b93: mov qword ptr [rbp - 0x1a0], rbx
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x7f;
    *(uint8_t*)0x7fff001fec94 = 0xff;
    *(uint8_t*)0x7fff001fec93 = 0x0;
    *(uint8_t*)0x7fff001fec92 = 0x1f;
    *(uint8_t*)0x7fff001fec91 = 0xee;
    *(uint64_t*)0x7fff001fec90 = v3588;

    // 0x142483b9d: mov qword ptr [rbp - 0xe8], rsi
    *(uint8_t*)0x7fff001fed4f = 0x83;
    *(uint8_t*)0x7fff001fed4e = 0xfc;
    *(uint8_t*)0x7fff001fed4d = 0xd;
    *(uint8_t*)0x7fff001fed4c = 0x1;
    *(uint8_t*)0x7fff001fed4b = 0x53;
    *(uint8_t*)0x7fff001fed4a = 0x36;
    *(uint8_t*)0x7fff001fed49 = 0xa1;
    *(uint64_t*)0x7fff001fed48 = v4004;

    // 0x142483ba8: mov qword ptr [rbp - 0x20], rsi
    *(uint8_t*)0x7fff001fee17 = t320;
    *(uint8_t*)0x7fff001fee16 = t321;
    *(uint8_t*)0x7fff001fee15 = t322;
    *(uint8_t*)0x7fff001fee14 = t323;
    *(uint8_t*)0x7fff001fee13 = t324;
    *(uint8_t*)0x7fff001fee12 = t325;
    *(uint8_t*)0x7fff001fee11 = t326;
    *(uint64_t*)0x7fff001fee10 = v4017;

    // 0x142483bb0: mov qword ptr [rbp - 0x70], rsi
    *(uint8_t*)0x7fff001fedc7 = t327;
    *(uint8_t*)0x7fff001fedc6 = t328;
    *(uint8_t*)0x7fff001fedc5 = t329;
    *(uint8_t*)0x7fff001fedc4 = t330;
    *(uint8_t*)0x7fff001fedc3 = t331;
    *(uint8_t*)0x7fff001fedc2 = t332;
    *(uint8_t*)0x7fff001fedc1 = t333;
    *(uint64_t*)0x7fff001fedc0 = v4030;

    // 0x142483bb8: mov qword ptr [rbp - 0x120], rsi
    *(uint8_t*)0x7fff001fed17 = t334;
    *(uint8_t*)0x7fff001fed16 = t335;
    *(uint8_t*)0x7fff001fed15 = t336;
    *(uint8_t*)0x7fff001fed14 = t337;
    *(uint8_t*)0x7fff001fed13 = t338;
    *(uint8_t*)0x7fff001fed12 = t339;
    *(uint8_t*)0x7fff001fed11 = t340;
    *(uint64_t*)0x7fff001fed10 = v4043;

    // 0x142483bc6: mov qword ptr [rbp - 0x158], rsi
    *(uint8_t*)0x7fff001fecdf = t341;
    *(uint8_t*)0x7fff001fecde = t342;
    *(uint8_t*)0x7fff001fecdd = t343;
    *(uint8_t*)0x7fff001fecdc = t344;
    *(uint8_t*)0x7fff001fecdb = t345;
    *(uint8_t*)0x7fff001fecda = t346;
    *(uint8_t*)0x7fff001fecd9 = t347;
    *(uint64_t*)0x7fff001fecd8 = v4056;

    // 0x142483bd4: mov qword ptr [rbp - 0xc8], rsi
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x1;
    *(uint8_t*)0x7fff001fed6b = 0x40;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x3d;
    *(uint64_t*)0x7fff001fed68 = v4069;

    // 0x142483be2: mov qword ptr [rbp - 0xc0], rsi
    *(uint8_t*)0x7fff001fed77 = t348;
    *(uint8_t*)0x7fff001fed76 = t349;
    *(uint8_t*)0x7fff001fed75 = t350;
    *(uint8_t*)0x7fff001fed74 = t351;
    *(uint8_t*)0x7fff001fed73 = t352;
    *(uint8_t*)0x7fff001fed72 = t353;
    *(uint8_t*)0x7fff001fed71 = t354;
    *(uint64_t*)0x7fff001fed70 = v4082;

    // 0x142483bf0: mov qword ptr [rbp - 0x178], rsi
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint64_t*)0x7fff001fecb8 = v4095;

    // 0x142483bfe: mov qword ptr [rbp - 0x188], rsi
    *(uint8_t*)0x7fff001fecaf = t355;
    *(uint8_t*)0x7fff001fecae = t356;
    *(uint8_t*)0x7fff001fecad = t357;
    *(uint8_t*)0x7fff001fecac = t358;
    *(uint8_t*)0x7fff001fecab = t359;
    *(uint8_t*)0x7fff001fecaa = t360;
    *(uint8_t*)0x7fff001feca9 = t361;
    *(uint64_t*)0x7fff001feca8 = v4108;

    // 0x142483c0c: mov qword ptr [rbp - 0x190], rsi
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint64_t*)0x7fff001feca0 = v4121;

    // 0x142483c1a: mov qword ptr [rbp - 0x198], rsi
    *(uint8_t*)0x7fff001fec9f = t362;
    *(uint8_t*)0x7fff001fec9e = t363;
    *(uint8_t*)0x7fff001fec9d = t364;
    *(uint8_t*)0x7fff001fec9c = t365;
    *(uint8_t*)0x7fff001fec9b = t366;
    *(uint8_t*)0x7fff001fec9a = t367;
    *(uint8_t*)0x7fff001fec99 = t368;
    *(uint64_t*)0x7fff001fec98 = v4134;

    // 0x142483c28: mov qword ptr [rbp - 0x80], rsi
    *(uint8_t*)0x7fff001fedb7 = t369;
    *(uint8_t*)0x7fff001fedb6 = t370;
    *(uint8_t*)0x7fff001fedb5 = t371;
    *(uint8_t*)0x7fff001fedb4 = t372;
    *(uint8_t*)0x7fff001fedb3 = t373;
    *(uint8_t*)0x7fff001fedb2 = t374;
    *(uint8_t*)0x7fff001fedb1 = t375;
    *(uint64_t*)0x7fff001fedb0 = v4147;

    // 0x142483c33: mov qword ptr [rbp - 0x1a8], r9
    *(uint8_t*)0x7fff001fec8f = t376;
    *(uint8_t*)0x7fff001fec8e = t377;
    *(uint8_t*)0x7fff001fec8d = t378;
    *(uint8_t*)0x7fff001fec8c = t379;
    *(uint8_t*)0x7fff001fec8b = t380;
    *(uint8_t*)0x7fff001fec8a = t381;
    *(uint8_t*)0x7fff001fec89 = t382;
    *(uint64_t*)0x7fff001fec88 = v4160;

    // 0x142483c57: mov dword ptr [rbp - 0xa4], eax
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint32_t*)0x7fff001fed8c = 0x0;

    // 0x142483c69: mov qword ptr [rbp - 0xd8], r12
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v4210;

    // 0x142483c78: mov dword ptr [rbp - 0xa0], eax
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint8_t*)0x7fff001fed90 = 0x0;
    *(uint32_t*)0x7fff001fed90 = 0x0;

    // 0x142483c7e: cmp edx, ecx
    *(bytes<0>*)<sym> = 0x1;

    // 0x142483c9a: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v4289;

    // 0x142483ca1: cmp r9d, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x142483d39: mov qword ptr [rbp - 0x90], rcx
    *(uint64_t*)0x7fff001feda0 = v4479;

    // 0x142483d4a: mov qword ptr [rbp - 0x160], r8
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v4173;

    // 0x142483d63: mov dword ptr [rdx + r11], r15d
    *(uint8_t*)0x4 = 0x0;
    *(uint8_t*)0x3 = 0x0;
    *(uint8_t*)0x2 = 0x0;
    *(uint8_t*)0x1 = 0x0;
    *(uint32_t*)0x1 = 0x0;

    // 0x142483d7a: cmp ecx, 0x10
    *(bytes<0>*)<sym> = 0x0;

    // 0x142483d8f: mov qword ptr [rbp - 0xd0], rsi
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v4177;

    // 0x142483d9d: test eax, 0x3fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x142483e1b: mov qword ptr [rbp - 0x30], r12
    *(uint64_t*)0x7fff001fee00 = v4792;

    // 0x142483e4a: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v4838;

    // 0x142483ea0: cmp r9d, 5
    *(bytes<0>*)<sym> = 0x0;

    // 0x142483ebd: test ebx, 0x1fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x142483f2c: mov qword ptr [rcx + rax], rdx
    *(uint8_t*)0xc = t383;
    *(uint8_t*)0xb = t384;
    *(uint8_t*)0xa = t385;
    *(uint8_t*)0x9 = t386;
    *(uint8_t*)0x8 = t387;
    *(uint8_t*)0x7 = t388;
    *(uint8_t*)0x6 = t389;
    *(uint64_t*)0x5 = v5108;

    // 0x142483fc0: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v5264;

    // 0x142483fd2: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v5283;

    // 0x142484093: mov qword ptr [rbp - 0x60], r14
    *(uint8_t*)0x7fff001fedd7 = 0xd6;
    *(uint8_t*)0x7fff001fedd6 = 0x8d;
    *(uint8_t*)0x7fff001fedd5 = 0x5;
    *(uint8_t*)0x7fff001fedd4 = 0x81;
    *(uint8_t*)0x7fff001fedd3 = 0xf6;
    *(uint8_t*)0x7fff001fedd2 = 0x3f;
    *(uint8_t*)0x7fff001fedd1 = 0xe6;
    *(uint64_t*)0x7fff001fedd0 = v2796;

    // 0x142484111: mov qword ptr [rbp - 0x100], rbx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x1;
    *(uint8_t*)0x7fff001fed33 = 0x40;
    *(uint8_t*)0x7fff001fed32 = 0x14;
    *(uint8_t*)0x7fff001fed31 = 0xff;
    *(uint64_t*)0x7fff001fed30 = v5649;

    // 0x142484126: mov qword ptr [rbp - 0x150], r10
    *(uint8_t*)0x7fff001fece7 = 0xd;
    *(uint8_t*)0x7fff001fece6 = 0xe6;
    *(uint8_t*)0x7fff001fece5 = 0xb;
    *(uint8_t*)0x7fff001fece4 = 0xe8;
    *(uint8_t*)0x7fff001fece3 = 0x3b;
    *(uint8_t*)0x7fff001fece2 = 0x72;
    *(uint8_t*)0x7fff001fece1 = 0x5a;
    *(uint64_t*)0x7fff001fece0 = v5679;

    // 0x142484198: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = 0x87;
    *(uint8_t*)0x7fff001fed26 = 0xe2;
    *(uint8_t*)0x7fff001fed25 = 0x33;
    *(uint8_t*)0x7fff001fed24 = 0x1;
    *(uint8_t*)0x7fff001fed23 = 0xf9;
    *(uint8_t*)0x7fff001fed22 = 0xa3;
    *(uint8_t*)0x7fff001fed21 = 0x52;
    *(uint64_t*)0x7fff001fed20 = v5810;

    // 0x1424841db: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = 0x44;
    *(uint8_t*)0x7fff001fed1e = 0x73;
    *(uint8_t*)0x7fff001fed1d = 0x25;
    *(uint8_t*)0x7fff001fed1c = 0x2;
    *(uint8_t*)0x7fff001fed1b = 0xc7;
    *(uint8_t*)0x7fff001fed1a = 0xa8;
    *(uint8_t*)0x7fff001fed19 = 0x4d;
    *(uint64_t*)0x7fff001fed18 = v5890;

    // 0x14248423e: mov qword ptr [rbp - 0x108], r8
    *(uint8_t*)0x7fff001fed2f = 0xfd;
    *(uint8_t*)0x7fff001fed2e = 0x8;
    *(uint8_t*)0x7fff001fed2d = 0xa7;
    *(uint8_t*)0x7fff001fed2c = 0x8c;
    *(uint8_t*)0x7fff001fed2b = 0x2;
    *(uint8_t*)0x7fff001fed2a = 0x4b;
    *(uint8_t*)0x7fff001fed29 = 0x6;
    *(uint64_t*)0x7fff001fed28 = v6009;

    // 0x142484285: mov qword ptr [rbp - 0x148], rsi
    *(uint8_t*)0x7fff001fecef = 0xb5;
    *(uint8_t*)0x7fff001fecee = 0xa9;
    *(uint8_t*)0x7fff001feced = 0x4b;
    *(uint8_t*)0x7fff001fecec = 0x37;
    *(uint8_t*)0x7fff001feceb = 0x6f;
    *(uint8_t*)0x7fff001fecea = 0x6b;
    *(uint8_t*)0x7fff001fece9 = 0x90;
    *(uint64_t*)0x7fff001fece8 = v6093;

    // 0x1424842a6: mov qword ptr [rbp - 0x40], r14
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v6075;

    // 0x142484315: mov qword ptr [rbp - 0x48], r15
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v6073;

    // 0x142484341: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = 0x76;
    *(uint8_t*)0x7fff001fecfe = 0x5;
    *(uint8_t*)0x7fff001fecfd = 0x5c;
    *(uint8_t*)0x7fff001fecfc = 0xc8;
    *(uint8_t*)0x7fff001fecfb = 0x48;
    *(uint8_t*)0x7fff001fecfa = 0x7;
    *(uint8_t*)0x7fff001fecf9 = 0x41;
    *(uint64_t*)0x7fff001fecf8 = v6318;

    // 0x142484362: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = 0x9;
    *(uint8_t*)0x7fff001fed06 = 0x83;
    *(uint8_t*)0x7fff001fed05 = 0xab;
    *(uint8_t*)0x7fff001fed04 = 0x87;
    *(uint8_t*)0x7fff001fed03 = 0x3e;
    *(uint8_t*)0x7fff001fed02 = 0x7f;
    *(uint8_t*)0x7fff001fed01 = 0xf9;
    *(uint64_t*)0x7fff001fed00 = v6358;

    // 0x1424843a8: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = 0xc1;
    *(uint8_t*)0x7fff001fed0e = 0xf6;
    *(uint8_t*)0x7fff001fed0d = 0xcc;
    *(uint8_t*)0x7fff001fed0c = 0x40;
    *(uint8_t*)0x7fff001fed0b = 0xcb;
    *(uint8_t*)0x7fff001fed0a = 0x71;
    *(uint8_t*)0x7fff001fed09 = 0xdc;
    *(uint64_t*)0x7fff001fed08 = v6438;

    // 0x1424843c9: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v6479;

    // 0x14248441a: mov qword ptr [rbp - 0xb0], r10
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v6567;

    // 0x142484511: mov qword ptr [rbp - 0x18], rsi
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v6851;

    // 0x142484521: and ebx, dword ptr [rbp - 0x9c]
    *(bytes<0>*)<sym> = t390;

    // 0x14248452d: and ecx, ebx
    *(bytes<0>*)<sym> = t391;

    // 0x142484532: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t392;
    *(uint8_t*)0x7fff001fee26 = t393;
    *(uint8_t*)0x7fff001fee25 = t394;
    *(uint8_t*)0x7fff001fee24 = t395;
    *(uint8_t*)0x7fff001fee23 = t396;
    *(uint8_t*)0x7fff001fee22 = t397;
    *(uint8_t*)0x7fff001fee21 = t398;
    *(uint64_t*)0x7fff001fee20 = v6902;

    // 0x14248459e: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0x5b;
    *(uint8_t*)0x7fff001fedde = 0xad;
    *(uint8_t*)0x7fff001feddd = 0xd4;
    *(uint8_t*)0x7fff001feddc = 0xfc;
    *(uint8_t*)0x7fff001feddb = 0x49;
    *(uint8_t*)0x7fff001fedda = 0xe2;
    *(uint8_t*)0x7fff001fedd9 = 0x66;
    *(uint64_t*)0x7fff001fedd8 = v7052;

    // 0x1424845a5: mov r9d, esi
    *(bytes<0>*)<sym> = t399;

    // 0x1424845ad: and r9d, ebx
    *(bytes<0>*)<sym> = t400;

    // 0x1424845b0: mov eax, esi
    *(bytes<0>*)<sym> = t399;

    // 0x1424845b2: and eax, 0x1de412
    *(bytes<0>*)<sym> = t401;

    // 0x1424845b7: add eax, eax
    *(bytes<0>*)<sym> = t402;

    // 0x1424845b9: lea r10d, [r14 + 0x3de412]
    *(bytes<0>*)<sym> = t403;

    // 0x1424845c0: and r10d, ebx
    *(bytes<0>*)<sym> = t404;

    // 0x1424845c3: neg eax
    *(bytes<0>*)<sym> = t405;

    // 0x1424845c5: lea r15d, [r14 + rax]
    *(bytes<0>*)<sym> = t406;

    // 0x1424845c9: add r15d, 0x3de412
    *(bytes<0>*)<sym> = t407;

    // 0x1424845d0: and r15d, ebx
    *(bytes<0>*)<sym> = t408;

    // 0x1424845da: mov edi, ecx
    *(bytes<0>*)<sym> = t409;

    // 0x1424845dc: and edi, ebx
    *(bytes<0>*)<sym> = t410;

    // 0x1424845ee: and r8d, 0x2c5617
    *(bytes<0>*)<sym> = t411;

    // 0x1424845f7: cmp r15d, r10d
    *(bytes<0>*)<sym> = t412;

    // 0x1424845fd: cmp r10d, r9d
    *(bytes<0>*)<sym> = t413;

    // 0x142484600: adc ecx, 0x362b0b
    *(bytes<0>*)<sym> = t414;

    // 0x142484609: sub r9d, r8d
    *(bytes<0>*)<sym> = t415;

    // 0x14248460c: sub r9d, ebx
    *(bytes<0>*)<sym> = t416;

    // 0x142484619: and r10d, r11d
    *(bytes<0>*)<sym> = t417;

    // 0x14248461c: and ecx, r11d
    *(bytes<0>*)<sym> = t418;

    // 0x14248462d: and r11d, 0x646d5
    *(bytes<0>*)<sym> = t419;

    // 0x142484637: cmp r10d, ecx
    *(bytes<0>*)<sym> = t420;

    // 0x14248464f: mov qword ptr [r10 + rdx], rsi
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v7318;

    // 0x142484653: add r8d, ebx
    *(bytes<0>*)<sym> = t421;

    // 0x142484656: neg r8d
    *(bytes<0>*)<sym> = t422;

    // 0x14248465b: test r8d, 0x3fffff
    *(bytes<0>*)<sym> = t423;

    // 0x142484665: and edx, ebx
    *(bytes<0>*)<sym> = t424;

    // 0x142484667: or edx, r14d
    *(bytes<0>*)<sym> = t425;

    // 0x14248466a: add edx, r11d
    *(bytes<0>*)<sym> = t426;

    // 0x14248466d: cmp ecx, edi
    *(bytes<0>*)<sym> = t427;

    // 0x14248466f: adc r9d, 0
    *(bytes<0>*)<sym> = t428;

    // 0x142484673: sub r9d, edx
    *(bytes<0>*)<sym> = t429;

    // 0x142484683: add r9d, 0x3236a
    *(bytes<0>*)<sym> = t430;

    // 0x1424846bd: mov edi, eax
    *(bytes<0>*)<sym> = t431;

    // 0x1424846bf: and edi, 0x64a39c
    *(bytes<0>*)<sym> = t432;

    // 0x1424846c5: add edi, edi
    *(bytes<0>*)<sym> = t433;

    // 0x1424846cd: lea r14d, [rax + r11]
    *(bytes<0>*)<sym> = t434;

    // 0x1424846d6: and r14d, edx
    *(bytes<0>*)<sym> = t435;

    // 0x1424846d9: neg edi
    *(bytes<0>*)<sym> = t436;

    // 0x1424846db: add edi, eax
    *(bytes<0>*)<sym> = t437;

    // 0x1424846dd: add edi, 0x264a39c
    *(bytes<0>*)<sym> = t438;

    // 0x1424846e3: and edi, edx
    *(bytes<0>*)<sym> = t439;

    // 0x1424846f3: and r10d, 0x2402193
    *(bytes<0>*)<sym> = t440;

    // 0x1424846fd: cmp r14d, r11d
    *(bytes<0>*)<sym> = t441;

    // 0x142484706: cmp edi, r14d
    *(bytes<0>*)<sym> = t442;

    // 0x14248470c: add r8d, r9d
    *(bytes<0>*)<sym> = t443;

    // 0x142484715: lea r11d, [r8 + r12]
    *(bytes<0>*)<sym> = t444;

    // 0x14248471c: and r14d, edx
    *(bytes<0>*)<sym> = t445;

    // 0x14248471f: sub r11d, r10d
    *(bytes<0>*)<sym> = t446;

    // 0x142484722: sub r11d, ebx
    *(bytes<0>*)<sym> = t447;

    // 0x142484725: and edx, r11d
    *(bytes<0>*)<sym> = t448;

    // 0x14248473a: and eax, 0xbd5
    *(bytes<0>*)<sym> = t449;

    // 0x142484742: test r8d, 0x3ffffff
    *(bytes<0>*)<sym> = t450;

    // 0x14248474d: and r13d, r9d
    *(bytes<0>*)<sym> = t451;

    // 0x142484753: cmp r14d, r12d
    *(bytes<0>*)<sym> = t452;

    // 0x14248475a: or r9d, r13d
    *(bytes<0>*)<sym> = t453;

    // 0x142484760: cmp edx, r14d
    *(bytes<0>*)<sym> = t454;

    // 0x14248476b: add r10d, ebx
    *(bytes<0>*)<sym> = t455;

    // 0x14248476e: neg r10d
    *(bytes<0>*)<sym> = t456;

    // 0x142484773: test r10d, 0x3ffffff
    *(bytes<0>*)<sym> = t457;

    // 0x14248477d: and ecx, ebx
    *(bytes<0>*)<sym> = t458;

    // 0x14248477f: or ecx, r8d
    *(bytes<0>*)<sym> = t459;

    // 0x142484782: add ecx, eax
    *(bytes<0>*)<sym> = t460;

    // 0x142484784: add r9d, r11d
    *(bytes<0>*)<sym> = t461;

    // 0x142484787: sub r9d, ecx
    *(bytes<0>*)<sym> = t462;

    // 0x142484797: add r9d, 0xdea
    *(bytes<0>*)<sym> = t463;

    // 0x14248482e: mov qword ptr [rbp - 0x20], r9
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v8061;

    // 0x14248483f: mov dword ptr [rbp - 0x70], esi
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint32_t*)0x7fff001fedc0 = 0x1;

    // 0x14248485d: mov qword ptr [rbp - 0x68], r8
    *(uint8_t*)0x7fff001fedcf = t464;
    *(uint8_t*)0x7fff001fedce = t465;
    *(uint8_t*)0x7fff001fedcd = t466;
    *(uint8_t*)0x7fff001fedcc = t467;
    *(uint8_t*)0x7fff001fedcb = t468;
    *(uint8_t*)0x7fff001fedca = t469;
    *(uint8_t*)0x7fff001fedc9 = t470;
    *(uint64_t*)0x7fff001fedc8 = v8030;

    // 0x142484868: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t471;
    *(uint8_t*)0x7fff001fedb6 = t472;
    *(uint8_t*)0x7fff001fedb5 = t473;
    *(uint8_t*)0x7fff001fedb4 = t474;
    *(uint8_t*)0x7fff001fedb3 = t475;
    *(uint8_t*)0x7fff001fedb2 = t476;
    *(uint8_t*)0x7fff001fedb1 = t477;
    *(uint64_t*)0x7fff001fedb0 = v8163;

    // 0x142484881: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = t478;
    *(uint8_t*)0x7fff001fede6 = t479;
    *(uint8_t*)0x7fff001fede5 = t480;
    *(uint8_t*)0x7fff001fede4 = t481;
    *(uint8_t*)0x7fff001fede3 = t482;
    *(uint8_t*)0x7fff001fede2 = t483;
    *(uint8_t*)0x7fff001fede1 = t484;
    *(uint64_t*)0x7fff001fede0 = v8198;

    // 0x142484897: or eax, edi
    *(bytes<0>*)<sym> = t485;

    // 0x142484899: lea ecx, [r11 + rdi]
    *(bytes<0>*)<sym> = t485;

    // 0x1424848a1: mov edx, edi
    *(bytes<0>*)<sym> = t485;

    // 0x1424848a8: and edx, esi
    *(bytes<0>*)<sym> = t486;

    // 0x1424848aa: and ebx, esi
    *(bytes<0>*)<sym> = t487;

    // 0x1424848b8: mov r13d, eax
    *(bytes<0>*)<sym> = t488;

    // 0x1424848bb: and r13d, esi
    *(bytes<0>*)<sym> = t489;

    // 0x1424848c5: lea r8d, [rdi + rax]
    *(bytes<0>*)<sym> = t488;

    // 0x1424848c9: or eax, edi
    *(bytes<0>*)<sym> = t488;

    // 0x1424848cd: cmp edx, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1424848d5: cmp ecx, ebx
    *(bytes<0>*)<sym> = t490;

    // 0x1424848e3: sub r8d, edx
    *(bytes<0>*)<sym> = t491;

    // 0x1424848f6: and ebx, r8d
    *(bytes<0>*)<sym> = t492;

    // 0x1424848f9: and r9d, r8d
    *(bytes<0>*)<sym> = t493;

    // 0x14248490a: cmp r13d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142484913: test edi, 0x1fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x142484923: cmp r9d, ebx
    *(bytes<0>*)<sym> = t494;

    // 0x142484929: add eax, edx
    *(bytes<0>*)<sym> = t495;

    // 0x14248492b: neg eax
    *(bytes<0>*)<sym> = t496;

    // 0x14248492d: test eax, 0x1fffffff
    *(bytes<0>*)<sym> = t497;

    // 0x142484959: movzx eax, r11b
    *(bytes<0>*)<sym> = t498;
    *(bytes<0>*)<sym> = t499;

    // 0x142484986: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t500;
    *(uint8_t*)0x7fff001fedbe = t501;
    *(uint8_t*)0x7fff001fedbd = t502;
    *(uint8_t*)0x7fff001fedbc = t503;
    *(uint8_t*)0x7fff001fedbb = t504;
    *(uint8_t*)0x7fff001fedba = t505;
    *(uint8_t*)0x7fff001fedb9 = t506;
    *(uint64_t*)0x7fff001fedb8 = v8626;

    // 0x1424849fe: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v8791;

    // 0x142484a4b: mov qword ptr [rbp - 0x30], rsi
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v8889;

    // 0x142484bb3: cmp edi, dword ptr [rbp - 0xa4]
    *(bytes<0>*)<sym> = 0xd;

    // 0x142484bce: cmp r13d, dword ptr [rbp - 0xa0]
    *(bytes<0>*)<sym> = 0x0;

    // 0x142484be0: mov qword ptr [r9], r13
    *(uint8_t*)0x7fff001fee47 = 0x5b;
    *(uint8_t*)0x7fff001fee46 = 0xad;
    *(uint8_t*)0x7fff001fee45 = 0xd4;
    *(uint8_t*)0x7fff001fee44 = 0xfc;
    *(uint8_t*)0x7fff001fee43 = 0x49;
    *(uint8_t*)0x7fff001fee42 = 0xe2;
    *(uint8_t*)0x7fff001fee41 = 0x66;
    *(uint64_t*)0x7fff001fee40 = v9319;

    // 0x142484be3: mov qword ptr [r9 + 8], r14
    *(uint8_t*)0x7fff001fee4f = t507;
    *(uint8_t*)0x7fff001fee4e = t508;
    *(uint8_t*)0x7fff001fee4d = t509;
    *(uint8_t*)0x7fff001fee4c = t510;
    *(uint8_t*)0x7fff001fee4b = t511;
    *(uint8_t*)0x7fff001fee4a = t512;
    *(uint8_t*)0x7fff001fee49 = t513;
    *(uint64_t*)0x7fff001fee48 = v8032;

    // 0x142484beb: mov qword ptr [r9 + 0x30], r14
    *(uint8_t*)0x7fff001fee77 = t514;
    *(uint8_t*)0x7fff001fee76 = t515;
    *(uint8_t*)0x7fff001fee75 = t516;
    *(uint8_t*)0x7fff001fee74 = t517;
    *(uint8_t*)0x7fff001fee73 = t518;
    *(uint8_t*)0x7fff001fee72 = t519;
    *(uint8_t*)0x7fff001fee71 = t520;
    *(uint64_t*)0x7fff001fee70 = v9343;

    // 0x142484bf3: mov qword ptr [r9 + 0x48], r14
    *(uint8_t*)0x7fff001fee8f = t521;
    *(uint8_t*)0x7fff001fee8e = t522;
    *(uint8_t*)0x7fff001fee8d = t523;
    *(uint8_t*)0x7fff001fee8c = t524;
    *(uint8_t*)0x7fff001fee8b = t525;
    *(uint8_t*)0x7fff001fee8a = t526;
    *(uint8_t*)0x7fff001fee89 = t527;
    *(uint64_t*)0x7fff001fee88 = v9356;

    // 0x142484bfb: mov qword ptr [r9 + 0xe8], r14
    *(uint8_t*)0x7fff001fef2f = t528;
    *(uint8_t*)0x7fff001fef2e = t529;
    *(uint8_t*)0x7fff001fef2d = t530;
    *(uint8_t*)0x7fff001fef2c = t531;
    *(uint8_t*)0x7fff001fef2b = t532;
    *(uint8_t*)0x7fff001fef2a = t533;
    *(uint8_t*)0x7fff001fef29 = t534;
    *(uint64_t*)0x7fff001fef28 = v9369;

    // 0x142484c09: mov qword ptr [r9 + 0xf0], r14
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v9382;

    // 0x142484c14: mov qword ptr [r9 + 0x100], r14
    *(uint8_t*)0x7fff001fef47 = 0x0;
    *(uint8_t*)0x7fff001fef46 = 0x0;
    *(uint8_t*)0x7fff001fef45 = 0x0;
    *(uint8_t*)0x7fff001fef44 = 0x0;
    *(uint8_t*)0x7fff001fef43 = 0x0;
    *(uint8_t*)0x7fff001fef42 = 0x0;
    *(uint8_t*)0x7fff001fef41 = 0x0;
    *(uint64_t*)0x7fff001fef40 = v9395;

    // 0x142484c1b: mov qword ptr [r9 + 0x108], r15
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint64_t*)0x7fff001fef48 = v9007;

    // 0x142484c22: mov qword ptr [r9 + 0x120], rcx
    *(uint8_t*)0x7fff001fef67 = t535;
    *(uint8_t*)0x7fff001fef66 = t536;
    *(uint8_t*)0x7fff001fef65 = t537;
    *(uint8_t*)0x7fff001fef64 = t538;
    *(uint8_t*)0x7fff001fef63 = t539;
    *(uint8_t*)0x7fff001fef62 = t540;
    *(uint8_t*)0x7fff001fef61 = t541;
    *(uint64_t*)0x7fff001fef60 = v9119;

    // 0x142484c29: mov qword ptr [r9 + 0x128], rsi
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = v9166;

    // 0x142484c64: mov qword ptr [r9 + 0x150], rdi
    *(uint8_t*)0x7fff001fef97 = t542;
    *(uint8_t*)0x7fff001fef96 = t543;
    *(uint8_t*)0x7fff001fef95 = t544;
    *(uint8_t*)0x7fff001fef94 = t545;
    *(uint8_t*)0x7fff001fef93 = t546;
    *(uint8_t*)0x7fff001fef92 = t547;
    *(uint8_t*)0x7fff001fef91 = t548;
    *(uint64_t*)0x7fff001fef90 = v9507;

    // 0x142484cfe: mov qword ptr [r9 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t549;
    *(uint8_t*)0x7fff001fefb6 = t550;
    *(uint8_t*)0x7fff001fefb5 = t551;
    *(uint8_t*)0x7fff001fefb4 = t552;
    *(uint8_t*)0x7fff001fefb3 = t553;
    *(uint8_t*)0x7fff001fefb2 = t554;
    *(uint8_t*)0x7fff001fefb1 = t555;
    *(uint64_t*)0x7fff001fefb0 = v9699;

    // 0x142484d4c: mov qword ptr [r9 + 0x198], rsi
    *(uint64_t*)0x7fff001fefd8 = v9764;

    // 0x142484d6e: mov qword ptr [r9 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v9791;

    // 0x142484d90: mov qword ptr [r9 + 0x1a8], rdx
    *(uint64_t*)0x7fff001fefe8 = v9818;

    // 0x142484dcf: mov qword ptr [r9 + 0x1b0], rdx
    *(uint64_t*)0x7fff001feff0 = v9883;

    // 0x140425e19: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x42;
    *(uint8_t*)0x7fff001fee39 = 0x5e;
    *(uint64_t*)0x7fff001fee38 = 0x140425e1e;

    // 0x140425e26: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x42;
    *(uint8_t*)0x7fff001feff9 = 0x5e;
    *(uint64_t*)0x7fff001feff8 = 0x140425e2a;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t556;
    *(uint8_t*)0x7fff001feff6 = t557;
    *(uint8_t*)0x7fff001feff5 = t558;
    *(uint8_t*)0x7fff001feff4 = t559;
    *(uint8_t*)0x7fff001feff3 = t560;
    *(uint8_t*)0x7fff001feff2 = t561;
    *(uint8_t*)0x7fff001feff1 = t562;
    *(uint64_t*)0x7fff001feff0 = v10062;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t563;
    *(uint8_t*)0x7fff001fefee = t564;
    *(uint8_t*)0x7fff001fefed = t565;
    *(uint8_t*)0x7fff001fefec = t566;
    *(uint8_t*)0x7fff001fefeb = t567;
    *(uint8_t*)0x7fff001fefea = t568;
    *(uint8_t*)0x7fff001fefe9 = t569;
    *(uint64_t*)0x7fff001fefe8 = v10070;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t570;
    *(uint8_t*)0x7fff001fefe6 = t571;
    *(uint8_t*)0x7fff001fefe5 = t572;
    *(uint8_t*)0x7fff001fefe4 = t573;
    *(uint8_t*)0x7fff001fefe3 = t574;
    *(uint8_t*)0x7fff001fefe2 = t575;
    *(uint8_t*)0x7fff001fefe1 = t576;
    *(uint64_t*)0x7fff001fefe0 = v10102;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t577;
    *(uint8_t*)0x7fff001fefde = t578;
    *(uint8_t*)0x7fff001fefdd = t579;
    *(uint8_t*)0x7fff001fefdc = t580;
    *(uint8_t*)0x7fff001fefdb = t581;
    *(uint8_t*)0x7fff001fefda = t582;
    *(uint8_t*)0x7fff001fefd9 = t583;
    *(uint64_t*)0x7fff001fefd8 = v10100;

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
    *(uint8_t*)0x0 = t584;
    *(uint8_t*)0x0 = t584;

    // 0x17d7a31d5cd24614: add byte ptr [rax], al
    *(uint8_t*)0x0 = t585;
    *(uint8_t*)0x0 = t585;

    // 0x17d7a31d5cd24616: add byte ptr [rax], al
    *(uint8_t*)0x0 = t586;
    *(uint8_t*)0x0 = t586;

    // 0x17d7a31d5cd24618: add byte ptr [rax], al
    *(uint8_t*)0x0 = t587;
    *(uint8_t*)0x0 = t587;

    // 0x17d7a31d5cd2461a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t588;
    *(uint8_t*)0x0 = t588;

    // 0x17d7a31d5cd2461c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t589;
    *(uint8_t*)0x0 = t589;

    // 0x17d7a31d5cd2461e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t590;
    *(uint8_t*)0x0 = t590;

    // 0x17d7a31d5cd24620: add byte ptr [rax], al
    *(uint8_t*)0x0 = t591;
    *(uint8_t*)0x0 = t591;

    // 0x17d7a31d5cd24622: add byte ptr [rax], al
    *(uint8_t*)0x0 = t592;
    *(uint8_t*)0x0 = t592;

    // 0x17d7a31d5cd24624: add byte ptr [rax], al
    *(uint8_t*)0x0 = t593;
    *(uint8_t*)0x0 = t593;

    // 0x17d7a31d5cd24626: add byte ptr [rax], al
    *(uint8_t*)0x0 = t594;
    *(uint8_t*)0x0 = t594;

    // 0x17d7a31d5cd24628: add byte ptr [rax], al
    *(uint8_t*)0x0 = t595;
    *(uint8_t*)0x0 = t595;

    // 0x17d7a31d5cd2462a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t596;
    *(uint8_t*)0x0 = t596;

    // 0x17d7a31d5cd2462c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t597;
    *(uint8_t*)0x0 = t597;

    // 0x17d7a31d5cd2462e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t598;
    *(uint8_t*)0x0 = t598;

    // 0x17d7a31d5cd24630: add byte ptr [rax], al
    *(uint8_t*)0x0 = t599;
    *(uint8_t*)0x0 = t599;

    // 0x17d7a31d5cd24632: add byte ptr [rax], al
    *(uint8_t*)0x0 = t600;
    *(uint8_t*)0x0 = t600;

    // 0x17d7a31d5cd24634: add byte ptr [rax], al
    *(uint8_t*)0x0 = t601;
    *(uint8_t*)0x0 = t601;

    // 0x17d7a31d5cd24636: add byte ptr [rax], al
    *(uint8_t*)0x0 = t602;
    *(uint8_t*)0x0 = t602;

    // 0x17d7a31d5cd24638: add byte ptr [rax], al
    *(uint8_t*)0x0 = t603;
    *(uint8_t*)0x0 = t603;

    // 0x17d7a31d5cd2463a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t604;
    *(uint8_t*)0x0 = t604;

    // 0x17d7a31d5cd2463c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t605;
    *(uint8_t*)0x0 = t605;

    // 0x17d7a31d5cd2463e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t606;
    *(uint8_t*)0x0 = t606;

    // 0x17d7a31d5cd24640: add byte ptr [rax], al
    *(uint8_t*)0x0 = t607;
    *(uint8_t*)0x0 = t607;

    // 0x17d7a31d5cd24642: add byte ptr [rax], al
    *(uint8_t*)0x0 = t608;
    *(uint8_t*)0x0 = t608;

    // 0x17d7a31d5cd24644: add byte ptr [rax], al
    *(uint8_t*)0x0 = t609;
    *(uint8_t*)0x0 = t609;

    // 0x17d7a31d5cd24646: add byte ptr [rax], al
    *(uint8_t*)0x0 = t610;
    *(uint8_t*)0x0 = t610;

    // 0x17d7a31d5cd24648: add byte ptr [rax], al
    *(uint8_t*)0x0 = t611;
    *(uint8_t*)0x0 = t611;

    // 0x17d7a31d5cd2464a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t612;
    *(uint8_t*)0x0 = t612;

    // 0x17d7a31d5cd2464c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t613;
    *(uint8_t*)0x0 = t613;

    // 0x17d7a31d5cd2464e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t614;
    *(uint8_t*)0x0 = t614;

    // 0x17d7a31d5cd24650: add byte ptr [rax], al
    *(uint8_t*)0x0 = t615;
    *(uint8_t*)0x0 = t615;

    // 0x17d7a31d5cd24652: add byte ptr [rax], al
    *(uint8_t*)0x0 = t616;
    *(uint8_t*)0x0 = t616;

    // 0x17d7a31d5cd24654: add byte ptr [rax], al
    *(uint8_t*)0x0 = t617;
    *(uint8_t*)0x0 = t617;

    // 0x17d7a31d5cd24656: add byte ptr [rax], al
    *(uint8_t*)0x0 = t618;
    *(uint8_t*)0x0 = t618;

    // 0x17d7a31d5cd24658: add byte ptr [rax], al
    *(uint8_t*)0x0 = t619;
    *(uint8_t*)0x0 = t619;

    // 0x17d7a31d5cd2465a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t620;
    *(uint8_t*)0x0 = t620;

    // 0x17d7a31d5cd2465c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t621;
    *(uint8_t*)0x0 = t621;

    // 0x17d7a31d5cd2465e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t622;
    *(uint8_t*)0x0 = t622;

    // 0x17d7a31d5cd24660: add byte ptr [rax], al
    *(uint8_t*)0x0 = t623;
    *(uint8_t*)0x0 = t623;

    // 0x17d7a31d5cd24662: add byte ptr [rax], al
    *(uint8_t*)0x0 = t624;
    *(uint8_t*)0x0 = t624;
```
