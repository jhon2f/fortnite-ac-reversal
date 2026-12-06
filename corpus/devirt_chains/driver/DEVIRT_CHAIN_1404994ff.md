# Devirtualized pseudocode — chain driver_1404994ff

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1404994ff` |
| seed | `0xfd0c80a60751869` |
| insns_emulated | `4000` |
| expected_insns | `1326` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1c16d595290e62eb` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1279 |
| raw mem_writes | 6593 |
| stmts after lifting | 2824 |
| constant-only writes before fold | 1705 |
| constant-only writes after fold  | 1705 |
| byte-stores coalesced | 145 |
| stmts killed by DCE | 968 |
| CSE duplicate RHS avoided | 74 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 2.89 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefb8
   rip = 0x1c16d595290e62ed
```

## CSE common sub-expressions

```
    t1 = (v2917 - v2883)
    t2 = (v2927 - v2889)
    t3 = (v2937 + v2929)
    t4 = (v2953 + v2883)
    t5 = (v2919 - v3311)
    t6 = (v3326 + v3318)
    t7 = (v3311 + v2883)
    t8 = (v3353 + v3336)
    t9 = (v3340 - v3382)
   t10 = (v3375 + v3384)
   t11 = (v3411 + v3403)
   t12 = (v3868 + v2883)
   t13 = (v3870 + v3861)
   t14 = (v3897 - v3825)
   t15 = (v3946 + v3953)
   t16 = (v3963 + v3955)
   t17 = (v4003 + v3953)
   t18 = (v4020 + v4010)
   t19 = (v4282 + v4018)
   t20 = (v4297 + v4289)
   t21 = (v4359 + v4018)
   t22 = (v4374 + v4366)
   t23 = (v4386 + v4018)
   t24 = (v4401 + v4393)
   t25 = (v4648 + v4018)
   t26 = (v4676 + v4668)
   t27 = (v5048 - v4591)
   t28 = concat(extract<63:8>(v5056), 0x22)
   t29 = zext<?>(v5277)
   t30 = zext<?>(v5341)
   t31 = zext<?>(v5415)
   t32 = zext<?>(v5488)
   t33 = zext<?>(v5619)
   t34 = zext<?>(v5713)
   t35 = (v5811 ^ v5807)
   t36 = (v5813 * v5807)
   t37 = (v5824 >> 0x3c)
   t38 = (v5850 >> 0x18)
   t39 = zext<?>(v5861)
   t40 = (v5854 >> (zext<64>(extract<7:0>(v5826)) & 0x3f))
   t41 = (v5864 ^ v5820)
   t42 = (v5871 * v5807)
   t43 = (v5884 ^ v5882)
   t44 = (v5886 * v5882)
   t45 = (v5897 >> 0x3c)
   t46 = (v5906 >> 0x18)
   t47 = zext<?>(v5917)
   t48 = (v5910 >> (zext<64>(extract<7:0>(v5899)) & 0x3f))
   t49 = (v5920 ^ v5893)
   t50 = (v5927 * v5882)
   t51 = (v5934 ^ v5878)
   t52 = concat(0x0, ((v5964 == 0) ? 0x1 : 0x0))
   t53 = zext<?>(v5968)
   t54 = (v5980 ^ v5978)
   t55 = (v5982 * v5978)
   t56 = (v5993 >> 0x3c)
   t57 = (v6002 >> 0x18)
   t58 = zext<?>(v6013)
   t59 = (v6006 >> (zext<64>(extract<7:0>(v5995)) & 0x3f))
   t60 = (v6016 ^ v5989)
   t61 = (v6023 * v5978)
   t62 = (v6030 ^ v5878)
   t63 = concat(0x0, ((v6056 == 0) ? 0x1 : 0x0))
   t64 = zext<?>(v6060)
   t65 = (v6072 ^ v6070)
   t66 = (v6074 * v6070)
   t67 = (v6085 >> 0x3c)
   t68 = (v6094 >> 0x18)
   t69 = zext<?>(v6107)
   t70 = (v6100 >> (zext<64>(extract<7:0>(v6087)) & 0x3f))
   t71 = (v6110 ^ v6096)
   t72 = (v6149 * v6070)
   t73 = (v6156 ^ v5878)
   t74 = zext<?>(v6169)
   t75 = concat(0x0, ((v6192 == 0) ? 0x1 : 0x0))
   t76 = zext<?>(v6196)
   t77 = zext<?>(v6326)
   t78 = zext<?>(v6336)
   t79 = (v6357 * v6337)
   t80 = (v6717 - v6369)
   t81 = (v6733 + v6725)
   t82 = (v6786 - v6747)
   t83 = (v6894 - v6773)
   t84 = (v6910 - v6890)
   t85 = (v6926 + v6918)
   t86 = (v7395 - v6369)
   t87 = (v7411 - v6890)
   t88 = (v7419 - v7066)
   t89 = (v7435 + v7427)
   t90 = (v7445 + v6747)
   t91 = (v7453 + v6890)
   t92 = (v7461 + v7066)
   t93 = (v7477 + v7469)
   t94 = (v7508 >> 0x22)
   t95 = (v7510 - v7542)
   t96 = (v7573 - v7565)
   t97 = (v7575 * v7585)
   t98 = -(v7583)
   t99 = (v7603 - v7587)
  t100 = (v7587 + v7583)
  t101 = -(v7591)
  t102 = (v7611 - v7646)
  t103 = (v7636 - v7646)
  t104 = (v7619 + v7646)
  t105 = (v7658 - v7676)
  t106 = (v7666 + v7676)
  t107 = (v7708 - v7710)
  t108 = zext<?>(v7836)
  t109 = (v7837 | v7753)
  t110 = (v7844 * v7712)
  t111 = (v7851 + v7710)
  t112 = -(v7905)
  t113 = (v7921 - v7905)
  t114 = (v7944 + v7936)
  t115 = (v7946 * v7585)
  t116 = (v7905 + v7958)
  t117 = -(v7958)
  t118 = (v7982 + v7966)
  t119 = zext<?>(v8086)
  t120 = (v8087 - v8094)
  t121 = (v8128 - v8118)
  t122 = (v8110 + v8130)
  t123 = (v8138 * v7585)
  t124 = (v8209 * v7585)
  t125 = (v8352 - v8118)
  t126 = (v8354 - v8195)
  t127 = (v8195 + v8118)
  t128 = -(v8344)
  t129 = (v8362 - v8386)
  t130 = (v8378 - v8386)
  t131 = (v8370 + v8386)
  t132 = (v8398 - v8414)
  t133 = (v8406 + v8414)
  t134 = zext<?>(v8475)
  t135 = zext<?>(v8478)
  t136 = zext<?>(v8486)
  t137 = zext<?>(v8496)
  t138 = zext<?>(v8553)
  t139 = zext<?>(v8560)
  t140 = zext<?>(v8569)
  t141 = zext<?>(v8617)
  t142 = zext<?>(v8630)
  t143 = zext<?>(v8641)
  t144 = zext<?>(v8656)
  t145 = zext<?>(v8689)
  t146 = zext<?>(v8701)
  t147 = zext<?>(v8710)
  t148 = zext<?>(v8733)
  t149 = zext<?>(v8748)
  t150 = zext<?>(v8759)
  t151 = zext<?>(v8780)
  t152 = zext<?>(v8818)
  t153 = zext<?>(v8825)
  t154 = zext<?>(v8838)
  t155 = zext<?>(v8849)
  t156 = zext<?>(v8870)
  t157 = zext<?>(v8901)
  t158 = zext<?>(v8908)
  t159 = zext<?>(v8921)
  t160 = zext<?>(v8932)
  t161 = zext<?>(v8953)
  t162 = zext<?>(v8989)
  t163 = zext<?>(v8996)
  t164 = zext<?>(v9009)
  t165 = zext<?>(v9020)
  t166 = zext<?>(v9041)
  t167 = zext<?>(v9074)
  t168 = zext<?>(v9091)
  t169 = zext<?>(v9100)
  t170 = zext<?>(v9113)
  t171 = zext<?>(v9124)
  t172 = zext<?>(v9145)
  t173 = -(v8217)
  t174 = (v9300 + v9292)
  t175 = (v9322 + v9314)
  t176 = (v9314 - v9332)
  t177 = (v9344 + v9336)
  t178 = (v9336 - v9354)
  t179 = (v9366 + v9358)
  t180 = (v9388 + v8217)
  t181 = (v9404 + v9332)
  t182 = (v9412 + v9354)
  t183 = (v9436 + v9428)
  t184 = (v9438 + v7521)
  t185 = (v9598 * v9596)
  t186 = (v9604 >> 0x20)
  t187 = (v9613 >> 0x3c)
  t188 = (v9622 >> (zext<64>(extract<7:0>(v9615)) & 0x3f))
  t189 = (v9624 ^ v9600)
  t190 = (v9639 * v9596)
  t191 = (v9646 ^ v9594)
  t192 = (v9606 >> (zext<64>(extract<7:0>(v9615)) & 0x3f))
  t193 = (v9657 ^ v9600)
  t194 = (v9664 * v9596)
  t195 = (v9671 ^ v9594)
  t196 = (v9682 * v9650)
  t197 = -(v9684)
  t198 = (v9700 * v9650)
  t199 = -(v9702)
  t200 = (v9718 * v9675)
  t201 = (v9724 ^ v9594)
  t202 = (v9726 ^ v9720)
  t203 = (v9756 * v9650)
  t204 = (v9762 - v9758)
  t205 = extract<63:56>(v2048)
  t206 = extract<55:48>(v2048)
  t207 = extract<47:40>(v2048)
  t208 = extract<39:32>(v2048)
  t209 = extract<31:24>(v2048)
  t210 = extract<23:16>(v2048)
  t211 = extract<15:8>(v2048)
  t212 = extract<63:56>(v2050)
  t213 = extract<55:48>(v2050)
  t214 = extract<47:40>(v2050)
  t215 = extract<39:32>(v2050)
  t216 = extract<31:24>(v2050)
  t217 = extract<23:16>(v2050)
  t218 = extract<15:8>(v2050)
  t219 = extract<63:56>(v2054)
  t220 = extract<55:48>(v2054)
  t221 = extract<47:40>(v2054)
  t222 = extract<39:32>(v2054)
  t223 = extract<31:24>(v2054)
  t224 = extract<23:16>(v2054)
  t225 = extract<15:8>(v2054)
  t226 = extract<63:56>(v2058)
  t227 = extract<55:48>(v2058)
  t228 = extract<47:40>(v2058)
  t229 = extract<39:32>(v2058)
  t230 = extract<31:24>(v2058)
  t231 = extract<23:16>(v2058)
  t232 = extract<15:8>(v2058)
  t233 = extract<63:56>(v2056)
  t234 = extract<55:48>(v2056)
  t235 = extract<47:40>(v2056)
  t236 = extract<39:32>(v2056)
  t237 = extract<31:24>(v2056)
  t238 = extract<23:16>(v2056)
  t239 = extract<15:8>(v2056)
  t240 = extract<63:56>(v2051)
  t241 = extract<55:48>(v2051)
  t242 = extract<47:40>(v2051)
  t243 = extract<39:32>(v2051)
  t244 = extract<31:24>(v2051)
  t245 = extract<23:16>(v2051)
  t246 = extract<15:8>(v2051)
  t247 = extract<63:56>(v2053)
  t248 = extract<55:48>(v2053)
  t249 = extract<47:40>(v2053)
  t250 = extract<39:32>(v2053)
  t251 = extract<31:24>(v2053)
  t252 = extract<23:16>(v2053)
  t253 = extract<15:8>(v2053)
  t254 = extract<63:56>(v2055)
  t255 = extract<55:48>(v2055)
  t256 = extract<47:40>(v2055)
  t257 = extract<39:32>(v2055)
  t258 = extract<31:24>(v2055)
  t259 = extract<23:16>(v2055)
  t260 = extract<15:8>(v2055)
  t261 = extract<63:56>(v2057)
  t262 = extract<55:48>(v2057)
  t263 = extract<47:40>(v2057)
  t264 = extract<39:32>(v2057)
  t265 = extract<31:24>(v2057)
  t266 = extract<23:16>(v2057)
  t267 = extract<15:8>(v2057)
  t268 = extract<63:56>(v2403)
  t269 = extract<55:48>(v2403)
  t270 = extract<47:40>(v2403)
  t271 = extract<39:32>(v2403)
  t272 = extract<31:24>(v2403)
  t273 = extract<23:16>(v2403)
  t274 = extract<15:8>(v2403)
  t275 = extract<63:56>(v2059)
  t276 = extract<55:48>(v2059)
  t277 = extract<47:40>(v2059)
  t278 = extract<39:32>(v2059)
  t279 = extract<31:24>(v2059)
  t280 = extract<23:16>(v2059)
  t281 = extract<15:8>(v2059)
  t282 = extract<63:56>(v2049)
  t283 = extract<55:48>(v2049)
  t284 = extract<47:40>(v2049)
  t285 = extract<39:32>(v2049)
  t286 = extract<31:24>(v2049)
  t287 = extract<23:16>(v2049)
  t288 = extract<15:8>(v2049)
  t289 = extract<63:56>(v2844)
  t290 = extract<55:48>(v2844)
  t291 = extract<47:40>(v2844)
  t292 = extract<39:32>(v2844)
  t293 = extract<31:24>(v2844)
  t294 = extract<23:16>(v2844)
  t295 = extract<15:8>(v2844)
  t296 = extract<63:56>(v2857)
  t297 = extract<55:48>(v2857)
  t298 = extract<47:40>(v2857)
  t299 = extract<39:32>(v2857)
  t300 = extract<31:24>(v2857)
  t301 = extract<23:16>(v2857)
  t302 = extract<15:8>(v2857)
  t303 = extract<63:56>(v2989)
  t304 = extract<55:48>(v2989)
  t305 = extract<47:40>(v2989)
  t306 = extract<39:32>(v2989)
  t307 = extract<31:24>(v2989)
  t308 = extract<23:16>(v2989)
  t309 = extract<15:8>(v2989)
  t310 = extract<63:56>(v3028)
  t311 = extract<55:48>(v3028)
  t312 = extract<47:40>(v3028)
  t313 = extract<39:32>(v3028)
  t314 = extract<31:24>(v3028)
  t315 = extract<23:16>(v3028)
  t316 = extract<15:8>(v3028)
  t317 = extract<63:56>(v3054)
  t318 = extract<55:48>(v3054)
  t319 = extract<47:40>(v3054)
  t320 = extract<39:32>(v3054)
  t321 = extract<31:24>(v3054)
  t322 = extract<23:16>(v3054)
  t323 = extract<15:8>(v3054)
  t324 = extract<63:56>(v2883)
  t325 = extract<55:48>(v2883)
  t326 = extract<47:40>(v2883)
  t327 = extract<39:32>(v2883)
  t328 = extract<31:24>(v2883)
  t329 = extract<23:16>(v2883)
  t330 = extract<15:8>(v2883)
  t331 = extract<63:56>(v3384)
  t332 = extract<55:48>(v3384)
  t333 = extract<47:40>(v3384)
  t334 = extract<39:32>(v3384)
  t335 = extract<31:24>(v3384)
  t336 = extract<23:16>(v3384)
  t337 = extract<15:8>(v3384)
  t338 = extract<63:56>(v3878)
  t339 = extract<55:48>(v3878)
  t340 = extract<47:40>(v3878)
  t341 = extract<39:32>(v3878)
  t342 = extract<31:24>(v3878)
  t343 = extract<23:16>(v3878)
  t344 = extract<15:8>(v3878)
  t345 = extract<63:56>(v5056)
  t346 = extract<55:48>(v5056)
  t347 = extract<47:40>(v5056)
  t348 = extract<39:32>(v5056)
  t349 = extract<31:24>(v5056)
  t350 = extract<23:16>(v5056)
  t351 = extract<15:8>(v5056)
  t352 = extract<31:0>(v5275)
  t353 = extract<31:0>(v5826)
  t354 = extract<31:0>(v5899)
  t355 = (v5942 - v5949)
  t356 = extract<31:0>(v5966)
  t357 = extract<31:0>(v5995)
  t358 = (v6034 - v6041)
  t359 = extract<31:0>(v6058)
  t360 = extract<31:0>(v6087)
  t361 = (v6060 | v5968)
  t362 = (v6160 - v6177)
  t363 = extract<31:0>(v6194)
  t364 = (v6169 | v6196)
  t365 = (v6326 & 0x1)
  t366 = extract<63:56>(v6337)
  t367 = extract<55:48>(v6337)
  t368 = extract<47:40>(v6337)
  t369 = extract<39:32>(v6337)
  t370 = extract<31:24>(v6336)
  t371 = extract<23:16>(v6336)
  t372 = extract<15:8>(v6336)
  t373 = extract<63:56>(v6747)
  t374 = extract<55:48>(v6747)
  t375 = extract<47:40>(v6747)
  t376 = extract<39:32>(v6747)
  t377 = extract<31:24>(v6747)
  t378 = extract<23:16>(v6747)
  t379 = extract<15:8>(v6747)
  t380 = extract<63:56>(v6369)
  t381 = extract<55:48>(v6369)
  t382 = extract<47:40>(v6369)
  t383 = extract<39:32>(v6369)
  t384 = extract<31:24>(v6369)
  t385 = extract<23:16>(v6369)
  t386 = extract<15:8>(v6369)
  t387 = extract<63:56>(v7521)
  t388 = extract<55:48>(v7521)
  t389 = extract<47:40>(v7521)
  t390 = extract<39:32>(v7521)
  t391 = extract<31:24>(v7521)
  t392 = extract<23:16>(v7521)
  t393 = extract<15:8>(v7521)
  t394 = extract<63:56>(v7529)
  t395 = extract<55:48>(v7529)
  t396 = extract<47:40>(v7529)
  t397 = extract<39:32>(v7529)
  t398 = extract<31:24>(v7529)
  t399 = extract<23:16>(v7529)
  t400 = extract<15:8>(v7529)
  t401 = extract<63:56>(v7700)
  t402 = extract<55:48>(v7700)
  t403 = extract<47:40>(v7700)
  t404 = extract<39:32>(v7700)
  t405 = extract<31:24>(v7700)
  t406 = extract<23:16>(v7700)
  t407 = extract<15:8>(v7700)
  t408 = (0x1 | v6336)
  t409 = extract<63:56>(v7855)
  t410 = extract<55:48>(v7855)
  t411 = extract<47:40>(v7855)
  t412 = extract<39:32>(v7855)
  t413 = extract<31:24>(v7855)
  t414 = extract<23:16>(v7855)
  t415 = extract<15:8>(v7855)
  t416 = extract<63:56>(v7986)
  t417 = extract<55:48>(v7986)
  t418 = extract<47:40>(v7986)
  t419 = extract<39:32>(v7986)
  t420 = extract<31:24>(v7986)
  t421 = extract<23:16>(v7986)
  t422 = extract<15:8>(v7986)
  t423 = (extract<31:0>(v8084) & 0x731ed0f5)
  t424 = extract<63:56>(v8438)
  t425 = extract<55:48>(v8438)
  t426 = extract<47:40>(v8438)
  t427 = extract<39:32>(v8438)
  t428 = extract<31:24>(v8438)
  t429 = extract<23:16>(v8438)
  t430 = extract<15:8>(v8438)
  t431 = (v8475 | extract<31:0>(v6194))
  t432 = (v8478 | extract<31:0>(v5966))
  t433 = (v8486 & 0x1)
  t434 = (0x29a39151 * v8496)
  t435 = (0xf9ad5f0 - v8553)
  t436 = (v8560 + 0xeaf78751)
  t437 = (0x5dacd7d8 - v8553)
  t438 = (v8617 + v8553)
  t439 = (0x7edd514e - v8630)
  t440 = (v8630 + 0x150878af)
  t441 = extract<31:24>(v8656)
  t442 = extract<23:16>(v8656)
  t443 = extract<15:8>(v8656)
  t444 = (0xabe943c3 * v8496)
  t445 = (0xa2043b1b - v8689)
  t446 = (v8701 + 0xcc8c39ad)
  t447 = (0x5ea8d2e4 - v8689)
  t448 = (v8733 + v8689)
  t449 = (0x3c3e20ea - v8748)
  t450 = (v8748 + 0x3373c653)
  t451 = extract<31:24>(v8780)
  t452 = extract<23:16>(v8780)
  t453 = extract<15:8>(v8780)
  t454 = extract<7:0>(v8780)
  t455 = (0x8a9a06de * v8496)
  t456 = (0xd8c8567e - v8818)
  t457 = (v8825 + v8818)
  t458 = (0x6e1ba541 - v8838)
  t459 = (v8838 + 0x760d1d94)
  t460 = extract<31:24>(v8870)
  t461 = extract<23:16>(v8870)
  t462 = extract<15:8>(v8870)
  t463 = (0xcb9247d0 * v8496)
  t464 = (0xe813e037 - v8901)
  t465 = (v8908 + v8901)
  t466 = (0x6c97665c - v8921)
  t467 = (v8921 + 0x139a3258)
  t468 = extract<31:24>(v8953)
  t469 = extract<23:16>(v8953)
  t470 = extract<15:8>(v8953)
  t471 = extract<7:0>(v8953)
  t472 = (0xbd94aa9b * v8496)
  t473 = (0xa4f23303 - v8989)
  t474 = (v8996 + v8989)
  t475 = (0xefc9c1e7 - v9009)
  t476 = (v9009 + 0x82a97043)
  t477 = extract<31:24>(v9041)
  t478 = extract<23:16>(v9041)
  t479 = extract<15:8>(v9041)
  t480 = (0xea4865b8 * v8496)
  t481 = (0x1732f66f - v9074)
  t482 = (v9091 + 0xea4865b7)
  t483 = (v9100 + v9074)
  t484 = (0x7305a5ff - v9113)
  t485 = (v9113 + 0x15b79a49)
  t486 = extract<31:24>(v9145)
  t487 = extract<23:16>(v9145)
  t488 = extract<15:8>(v9145)
  t489 = extract<7:0>(v9145)
  t490 = extract<63:56>(v9502)
  t491 = extract<55:48>(v9502)
  t492 = extract<47:40>(v9502)
  t493 = extract<39:32>(v9502)
  t494 = extract<31:24>(v9502)
  t495 = extract<23:16>(v9502)
  t496 = extract<15:8>(v9502)
  t497 = extract<63:56>(v9534)
  t498 = extract<55:48>(v9534)
  t499 = extract<47:40>(v9534)
  t500 = extract<39:32>(v9534)
  t501 = extract<31:24>(v9534)
  t502 = extract<23:16>(v9534)
  t503 = extract<15:8>(v9534)
  t504 = extract<7:0>(v9758)
  t505 = (0x2 * extract<7:0>(v9758))
  t506 = (0x3 * extract<7:0>(v9758))
  t507 = (0x4 * extract<7:0>(v9758))
  t508 = (0x5 * extract<7:0>(v9758))
  t509 = (0x6 * extract<7:0>(v9758))
  t510 = (0x7 * extract<7:0>(v9758))
  t511 = (0x8 * extract<7:0>(v9758))
  t512 = (0x9 * extract<7:0>(v9758))
  t513 = (0xa * extract<7:0>(v9758))
  t514 = (0xb * extract<7:0>(v9758))
  t515 = (0xc * extract<7:0>(v9758))
  t516 = (0xd * extract<7:0>(v9758))
  t517 = (0xe * extract<7:0>(v9758))
  t518 = (0xf * extract<7:0>(v9758))
  t519 = (0x10 * extract<7:0>(v9758))
  t520 = (0x11 * extract<7:0>(v9758))
  t521 = (0x12 * extract<7:0>(v9758))
  t522 = (0x13 * extract<7:0>(v9758))
  t523 = (0x14 * extract<7:0>(v9758))
  t524 = (0x15 * extract<7:0>(v9758))
  t525 = (0x16 * extract<7:0>(v9758))
  t526 = (0x17 * extract<7:0>(v9758))
  t527 = (0x18 * extract<7:0>(v9758))
  t528 = (0x19 * extract<7:0>(v9758))
  t529 = (0x1a * extract<7:0>(v9758))
  t530 = (0x1b * extract<7:0>(v9758))
  t531 = (0x1c * extract<7:0>(v9758))
  t532 = (0x1d * extract<7:0>(v9758))
  t533 = (0x1e * extract<7:0>(v9758))
  t534 = (0x1f * extract<7:0>(v9758))
  t535 = (0x20 * extract<7:0>(v9758))
  t536 = (0x21 * extract<7:0>(v9758))
  t537 = (0x22 * extract<7:0>(v9758))
  t538 = (0x23 * extract<7:0>(v9758))
  t539 = (0x24 * extract<7:0>(v9758))
  t540 = (0x25 * extract<7:0>(v9758))
  t541 = (0x26 * extract<7:0>(v9758))
  t542 = (0x27 * extract<7:0>(v9758))
  t543 = (0x28 * extract<7:0>(v9758))
  t544 = (0x29 * extract<7:0>(v9758))
  t545 = (0x2a * extract<7:0>(v9758))
  t546 = (0x2b * extract<7:0>(v9758))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141d8d9e1: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141808c89: mov rbp, rsp
    rbp = v2809;

    // 0x141808c93: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x141808c9e: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x141808caa: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x141808cc2: mov r14, qword ptr [r12 + 0x120]
    r14 = v2057;

    // 0x141808cca: mov r11, qword ptr [r12 + 0x1b0]
    r11 = v2770;

    // 0x141808cfa: mov rax, r15
    rax = v2915;

    // 0x141808cfd: sub rax, r14
    rax = t1;

    // 0x141808d00: mov rdx, rax
    rdx = v2919;

    // 0x141808d03: sub rdx, rcx
    rdx = t2;

    // 0x141808d10: add rsi, rdx
    rsi = t3;

    // 0x141808d13: imul rsi, r9
    rsi = v2939;

    // 0x141808d42: mov rcx, qword ptr [r12 + 0x50]
    rcx = v2054;

    // 0x141808d4b: mov rcx, qword ptr [r12 + 0xa8]
    rcx = v2315;

    // 0x141808d5a: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2390;

    // 0x141808d69: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v2051;

    // 0x141808d78: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2406;

    // 0x141808d87: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2049;

    // 0x141808d96: mov rcx, qword ptr [r12 + 0x198]
    rcx = v2729;

    // 0x141808da5: mov rcx, qword ptr [r12 + 0x1a8]
    rcx = v2755;

    // 0x141808db1: lea rcx, [rdx + r14]
    rcx = t4;

    // 0x141808dc3: mov rdx, rsi
    rdx = v3095;

    // 0x141808dc6: mov r10, rsi
    r10 = v3095;

    // 0x141808ddf: mov r8, rdx
    r8 = v3147;

    // 0x141808de6: or rcx, r8
    rcx = v3101;

    // 0x141808de9: mov r8, r10
    r8 = v3110;

    // 0x141808e14: or rcx, rdx
    rcx = v3215;

    // 0x141808e17: mov rdx, r15
    rdx = v2915;

    // 0x141808e1d: imul rdx, r9
    rdx = v3231;

    // 0x141808e56: sub rax, rcx
    rax = t5;

    // 0x141808e63: add rdx, rax
    rdx = t6;

    // 0x141808e66: imul rdx, r9
    rdx = v3328;

    // 0x141808e6a: mov rsi, r14
    rsi = v2883;

    // 0x141808e74: add rcx, r14
    rcx = t7;

    // 0x141808e77: add rcx, rdx
    rcx = t8;

    // 0x141808e9b: sub rsi, rdx
    rsi = t9;

    // 0x141808ea2: add rcx, rsi
    rcx = t10;

    // 0x141808eaf: add r8, rcx
    r8 = t11;

    // 0x141808ec2: mov r14, rdi
    r14 = v3428;

    // 0x141808ec5: xor r14, rbx
    r14 = v3430;

    // 0x141808ecc: mov rax, r14
    rax = v3441;

    // 0x141808ede: mov r10, r14
    r10 = v3441;

    // 0x141808f03: mov r12, rdi
    r12 = v3428;

    // 0x141808f06: xor r12, r14
    r12 = v3502;

    // 0x141808f0d: mov rax, r12
    rax = v3524;

    // 0x141808f14: mov rbx, r12
    rbx = v3524;

    // 0x141808f2b: mov r13, rbx
    r13 = v3564;

    // 0x141808f3b: mov rbx, rax
    rbx = v3579;

    // 0x141808f4f: mov r14, rdi
    r14 = v3428;

    // 0x141808f56: xor r14, r10
    r14 = v3599;

    // 0x141808f5d: mov rax, r14
    rax = v3621;

    // 0x141808f64: mov r12, r14
    r12 = v3621;

    // 0x141808f72: shr r12, cl
    r12 = v3642;

    // 0x141808f7f: mov rdx, r13
    rdx = v3575;

    // 0x141808fb1: xor rdi, r14
    rdi = v3725;

    // 0x141808fb8: mov rax, rdi
    rax = v3734;

    // 0x141808fbf: mov r13, rdi
    r13 = v3734;

    // 0x141809000: mov rax, r15
    rax = v3827;

    // 0x141809003: sub rax, r8
    rax = v3835;

    // 0x141809006: add r8, rsi
    r8 = v3825;

    // 0x141809009: imul rax, r9
    rax = v3837;

    // 0x141809028: add r8, qword ptr [rbp - 0x110]
    r8 = t12;

    // 0x14180902f: add r8, rax
    r8 = t13;

    // 0x141809039: mov rax, r8
    rax = v3878;

    // 0x14180903c: sub rax, rsi
    rax = t14;

    // 0x141809043: mov r8, r15
    r8 = v3827;

    // 0x141809046: sub r8, rax
    r8 = v3911;

    // 0x141809049: add rax, rsi
    rax = v3825;

    // 0x14180904c: imul r8, r9
    r8 = v3913;

    // 0x141809061: mov rdx, qword ptr [rbp - 0x10]
    rdx = v3384;

    // 0x141809065: add rax, rdx
    rax = t15;

    // 0x141809072: add r8, rax
    r8 = t16;

    // 0x141809079: mov rax, r15
    rax = v3827;

    // 0x14180907c: sub rax, r8
    rax = v3977;

    // 0x14180907f: add r8, rsi
    r8 = v3825;

    // 0x141809082: imul rax, r9
    rax = v3979;

    // 0x141809086: mov r10, qword ptr [rax + r8]
    r10 = v3857;

    // 0x141809097: add rax, rdx
    rax = t17;

    // 0x14180909a: mov r8, rdx
    r8 = v3953;

    // 0x1418090a7: add rdx, rax
    rdx = t18;

    // 0x1418090ae: mov rax, r15
    rax = v3827;

    // 0x1418090b1: sub rax, rdx
    rax = v4034;

    // 0x1418090b4: add rdx, rsi
    rdx = v3825;

    // 0x1418090be: imul rax, r9
    rax = v4036;

    // 0x1418090df: mov rax, r10
    rax = v3999;

    // 0x1418090e6: mov r13, rcx
    r13 = v3857;

    // 0x141809109: or rsi, r13
    rsi = v4091;

    // 0x141809142: or rsi, rax
    rsi = v4246;

    // 0x141809156: add rax, r8
    rax = t19;

    // 0x141809163: add rdx, rax
    rdx = t20;

    // 0x141809173: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v3002;

    // 0x1418091a5: add rax, r8
    rax = t21;

    // 0x1418091b2: add rcx, rax
    rcx = t22;

    // 0x1418091c2: add rax, r8
    rax = t23;

    // 0x1418091cf: add r10, rax
    r10 = t24;

    // 0x1418091da: mov rdi, r15
    rdi = v3827;

    // 0x1418091dd: sub rdi, rdx
    rdi = v4426;

    // 0x1418091e0: add rdx, r14
    rdx = v4318;

    // 0x1418091ea: imul rdi, r9
    rdi = v4428;

    // 0x1418091f9: mov rdx, r15
    rdx = v3827;

    // 0x1418091fc: sub rdx, rsi
    rdx = v4474;

    // 0x1418091ff: add rsi, r14
    rsi = v4318;

    // 0x141809206: imul rdx, r9
    rdx = v4476;

    // 0x141809212: mov rdx, r15
    rdx = v3827;

    // 0x141809215: sub rdx, rcx
    rdx = v4522;

    // 0x141809218: add rcx, r14
    rcx = v4318;

    // 0x141809222: imul rdx, r9
    rdx = v4524;

    // 0x141809238: mov r13, r15
    r13 = v3827;

    // 0x14180923b: sub r13, r10
    r13 = v4581;

    // 0x14180923e: imul r13, r9
    r13 = v4583;

    // 0x141809242: lea rax, [r10 + r14]
    rax = v4318;

    // 0x141809273: mov rcx, r11
    rcx = v2885;

    // 0x14180927d: add rax, r8
    rax = t25;

    // 0x14180928a: add r14, rax
    r14 = t26;

    // 0x14180929e: mov rdx, rbx
    rdx = v4686;

    // 0x1418092a1: xor rdx, r11
    rdx = v4688;

    // 0x1418092a8: mov rsi, rdx
    rsi = v4699;

    // 0x1418092b5: mov r9, rdx
    r9 = v4699;

    // 0x1418092cf: mov r12, rbx
    r12 = v4686;

    // 0x1418092d2: xor r12, rdx
    r12 = v4756;

    // 0x1418092d9: mov rdi, r12
    rdi = v4767;

    // 0x1418092e0: mov r8, r12
    r8 = v4767;

    // 0x141809305: mov rdi, rbx
    rdi = v4686;

    // 0x14180930c: mov rdx, rbx
    rdx = v4686;

    // 0x14180930f: xor rdx, r11
    rdx = v4822;

    // 0x141809316: mov rsi, rdx
    rsi = v4846;

    // 0x14180931d: mov r12, rdx
    r12 = v4846;

    // 0x141809359: or rdx, rcx
    rdx = v4887;

    // 0x141809369: mov r9, rdi
    r9 = v4824;

    // 0x14180936c: xor r9, rdx
    r9 = v4948;

    // 0x141809373: mov rsi, r9
    rsi = v4959;

    // 0x14180937a: mov r12, r9
    r12 = v4959;

    // 0x1418093a8: imul r14, rcx
    r14 = v4678;

    // 0x1418093ac: mov rsi, rcx
    rsi = v5024;

    // 0x1418093b3: sub r14, r10
    r14 = v5031;

    // 0x1418093b6: sub r14, r13
    r14 = t27;

    // 0x1418093bd: mov rdx, qword ptr [rbp - 0x18]
    rdx = v2953;

    // 0x1418093c1: mov rcx, qword ptr [rbp - 0x20]
    rcx = v4320;

    // 0x1418093d2: mov r13, qword ptr [rbp - 0xd0]
    r13 = v2885;

    // 0x1418093ec: mov r12, qword ptr [rbp - 0x38]
    r12 = v3814;

    // 0x1418093fb: add rax, rdx
    rax = v5122;

    // 0x1418093fe: sub r15, rdx
    r15 = v3827;

    // 0x141809401: imul rcx, rsi
    rcx = v5108;

    // 0x141809405: sub rcx, rdx
    rcx = v5140;

    // 0x141809408: imul r15, qword ptr [rbp - 0xe0]
    r15 = v5132;

    // 0x14180941a: mov r8, rcx
    r8 = v5175;

    // 0x14180945b: mov rdx, rcx
    rdx = v5231;

    // 0x14180945e: mov rbx, qword ptr [rbp - 0xd8]
    rbx = v4633;

    // 0x141809465: imul r10, rbx
    r10 = v5213;

    // 0x141809473: mov r11, qword ptr [rbp - 0x100]
    r11 = v2870;

    // 0x14180947a: mov r9, r11
    r9 = v5249;

    // 0x141809484: mov rsi, r9
    rsi = v5260;

    // 0x14180948b: mov rdi, r9
    rdi = v5260;

    // 0x14180948e: mov r14b, byte ptr [rbp - 0x58]
    r14 = t28;

    // 0x141809492: mov ecx, r14d
    rcx = t29;

    // 0x1418094ae: mov r15, r11
    r15 = v5249;

    // 0x1418094b8: mov rsi, r15
    rsi = v5326;

    // 0x1418094bf: mov r10, r15
    r10 = v5326;

    // 0x1418094c2: mov ecx, r14d
    rcx = t30;

    // 0x1418094e8: mov r9, r11
    r9 = v5249;

    // 0x1418094f2: mov rsi, r9
    rsi = v5400;

    // 0x1418094f9: mov rax, r9
    rax = v5400;

    // 0x1418094fc: mov ecx, r14d
    rcx = t31;

    // 0x141809528: mov r9, r11
    r9 = v5249;

    // 0x141809532: mov rsi, r9
    rsi = v5473;

    // 0x141809539: mov r10, r9
    r10 = v5473;

    // 0x14180953c: mov ecx, r14d
    rcx = t32;

    // 0x14180956b: mov rax, rbx
    rax = v5241;

    // 0x14180956e: mov rbx, qword ptr [rbp - 0x70]
    rbx = v5056;

    // 0x141809572: imul rbx, rax
    rbx = v5545;

    // 0x141809576: imul r8, rax
    r8 = v5183;

    // 0x141809599: mov rdx, r11
    rdx = v5249;

    // 0x1418095a3: mov rsi, rdx
    rsi = v5604;

    // 0x1418095aa: mov r10, rdx
    r10 = v5604;

    // 0x1418095ad: mov ecx, r14d
    rcx = t33;

    // 0x1418095e6: mov rcx, qword ptr [rbp - 0x28]
    rcx = v3428;

    // 0x1418095ea: xor rcx, rax
    rcx = v5685;

    // 0x1418095f1: mov rsi, rcx
    rsi = v5696;

    // 0x1418095f8: mov rdx, rcx
    rdx = v5696;

    // 0x1418095fb: mov r10, rcx
    r10 = v5696;

    // 0x1418095fe: mov ecx, r14d
    rcx = t34;

    // 0x141809609: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v4044;

    // 0x141809610: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v4063;

    // 0x141809617: mov r8, qword ptr [rbp - 0x48]
    r8 = v4262;

    // 0x141809638: sub rdx, r15
    rdx = v5778;

    // 0x141809652: mov r11, qword ptr [rbp - 0x40]
    r11 = v2989;

    // 0x141809656: mov r9, r11
    r9 = v5809;

    // 0x141809659: xor r9, r8
    r9 = t35;

    // 0x14180965c: imul r9, r8
    r9 = t36;

    // 0x141809660: mov rsi, r9
    rsi = v5820;

    // 0x141809663: shr rsi, 0x3c
    rsi = t37;

    // 0x141809670: mov rax, r9
    rax = v5820;

    // 0x141809675: shr rax, cl
    rax = t38;

    // 0x141809678: mov ecx, esi
    rcx = t39;

    // 0x14180967a: shr rax, cl
    rax = t40;

    // 0x14180967d: xor rax, r9
    rax = t41;

    // 0x141809680: imul rax, r8
    rax = t42;

    // 0x14180968e: mov r9, r11
    r9 = v5809;

    // 0x141809691: xor r9, r8
    r9 = t43;

    // 0x141809694: imul r9, r8
    r9 = t44;

    // 0x141809698: mov rsi, r9
    rsi = v5893;

    // 0x14180969b: shr rsi, 0x3c
    rsi = t45;

    // 0x14180969f: mov r10, r9
    r10 = v5893;

    // 0x1418096a4: shr r10, cl
    r10 = t46;

    // 0x1418096a7: mov ecx, esi
    rcx = t47;

    // 0x1418096a9: shr r10, cl
    r10 = t48;

    // 0x1418096ac: xor r10, r9
    r10 = t49;

    // 0x1418096af: imul r10, r8
    r10 = t50;

    // 0x1418096b7: xor r10, rax
    r10 = t51;

    // 0x1418096c9: setne sil
    rsi = t52;

    // 0x1418096cd: mov edi, esi
    rdi = t53;

    // 0x1418096df: mov r9, r11
    r9 = v5809;

    // 0x1418096e2: xor r9, r8
    r9 = t54;

    // 0x1418096e5: imul r9, r8
    r9 = t55;

    // 0x1418096e9: mov rsi, r9
    rsi = v5989;

    // 0x1418096ec: shr rsi, 0x3c
    rsi = t56;

    // 0x1418096f0: mov r10, r9
    r10 = v5989;

    // 0x1418096f5: shr r10, cl
    r10 = t57;

    // 0x1418096f8: mov ecx, esi
    rcx = t58;

    // 0x1418096fa: shr r10, cl
    r10 = t59;

    // 0x1418096fd: xor r10, r9
    r10 = t60;

    // 0x141809700: imul r10, r8
    r10 = t61;

    // 0x141809704: xor r10, rax
    r10 = t62;

    // 0x141809716: setne sil
    rsi = t63;

    // 0x14180971a: mov r10d, esi
    r10 = t64;

    // 0x14180972d: mov rcx, r11
    rcx = v5809;

    // 0x141809730: xor rcx, r8
    rcx = t65;

    // 0x141809733: imul rcx, r8
    rcx = t66;

    // 0x141809737: mov rsi, rcx
    rsi = v6081;

    // 0x14180973a: shr rsi, 0x3c
    rsi = t67;

    // 0x14180973e: mov r9, rcx
    r9 = v6081;

    // 0x141809741: mov r11, rcx
    r11 = v6081;

    // 0x141809746: shr r9, cl
    r9 = t68;

    // 0x141809749: mov ecx, esi
    rcx = t69;

    // 0x14180974b: shr r9, cl
    r9 = t70;

    // 0x14180974e: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v4436;

    // 0x141809755: mov rsi, qword ptr [rbp - 0x90]
    rsi = v4455;

    // 0x14180975c: mov rcx, qword ptr [rsi + rcx]
    rcx = v5736;

    // 0x141809764: mov rsi, qword ptr [rbp - 0x60]
    rsi = v4484;

    // 0x141809768: mov r12, qword ptr [rbp - 0x50]
    r12 = v4503;

    // 0x141809770: xor r9, r11
    r9 = t71;

    // 0x141809773: imul r9, r8
    r9 = t72;

    // 0x141809777: xor r9, rax
    r9 = t73;

    // 0x14180977a: mov r12d, r10d
    r12 = t64;

    // 0x14180977d: or r12d, edi
    r12 = t74;

    // 0x14180978f: setne cl
    rcx = t75;

    // 0x141809792: mov edi, ecx
    rdi = t76;

    // 0x14180979a: add r14, r15
    r14 = v5785;

    // 0x1418097a7: mov r11, qword ptr [rbp - 0x30]
    r11 = v3080;

    // 0x1418097ab: mov r9, r11
    r9 = v6216;

    // 0x1418097b5: mov rsi, r9
    rsi = v6227;

    // 0x1418097bc: mov r8, r9
    r8 = v6227;

    // 0x1418097da: mov r10, r11
    r10 = v6216;

    // 0x1418097e4: mov rsi, r10
    rsi = v6282;

    // 0x1418097eb: mov rax, r10
    rax = v6282;

    // 0x1418097ff: or r12d, edi
    r12 = t77;

    // 0x141809802: mov rdi, qword ptr [rbp - 0xe0]
    rdi = v2913;

    // 0x141809809: and r12d, edi
    r12 = t78;

    // 0x14180981a: sub rcx, r14
    rcx = v6355;

    // 0x14180981d: imul rcx, r12
    rcx = t79;

    // 0x141809821: mov r13, rcx
    r13 = v6365;

    // 0x14180984d: mov r10, r11
    r10 = v6216;

    // 0x141809857: mov rsi, r10
    rsi = v6417;

    // 0x14180985e: mov r15, r10
    r15 = v6417;

    // 0x1418098a0: mov r15, r11
    r15 = v6216;

    // 0x1418098aa: mov rsi, r15
    rsi = v6516;

    // 0x1418098b1: mov r12, r15
    r12 = v6516;

    // 0x1418098d5: mov rcx, qword ptr [rbp - 0x98]
    rcx = v4532;

    // 0x1418098dc: mov rsi, qword ptr [rbp - 0x88]
    rsi = v4551;

    // 0x1418098e3: mov rcx, qword ptr [rsi + rcx]
    rcx = v6121;

    // 0x1418098eb: mov rcx, qword ptr [rbp - 0x80]
    rcx = v4597;

    // 0x141809906: mov r8, rcx
    r8 = v6611;

    // 0x141809913: mov rcx, r11
    rcx = v6216;

    // 0x14180991d: mov rsi, rcx
    rsi = v6631;

    // 0x141809924: mov r9, rcx
    r9 = v6631;

    // 0x141809927: mov rdi, rcx
    rdi = v6631;

    // 0x141809934: mov rdx, r8
    rdx = v6618;

    // 0x14180994f: mov rcx, r9
    rcx = v6697;

    // 0x141809952: sub rcx, r14
    rcx = v6715;

    // 0x141809955: sub rcx, r13
    rcx = t80;

    // 0x141809962: add rsi, rcx
    rsi = t81;

    // 0x141809969: lea rax, [rsi + r13]
    rax = v6369;

    // 0x14180996d: mov r8, rsi
    r8 = v6743;

    // 0x14180997e: mov r10, r13
    r10 = v6369;

    // 0x141809992: sub r13, rax
    r13 = t82;

    // 0x141809995: sub r13, r14
    r13 = v6788;

    // 0x1418099a2: mov rax, qword ptr [rbp - 0x78]
    rax = v4686;

    // 0x1418099a6: xor rax, rsi
    rax = v6804;

    // 0x1418099ad: mov rdx, rax
    rdx = v6815;

    // 0x1418099b4: mov rbx, rax
    rbx = v6815;

    // 0x1418099d1: mov rax, qword ptr [rbp - 0xd0]
    rax = v2885;

    // 0x1418099d8: mov rdi, qword ptr [rbp - 0xd8]
    rdi = v4633;

    // 0x1418099e5: imul r13, rax
    r13 = v6796;

    // 0x1418099e9: sub rbx, r14
    rbx = v6861;

    // 0x1418099ec: sub rbx, r10
    rbx = t83;

    // 0x1418099ef: sub rbx, r8
    rbx = v6902;

    // 0x1418099f2: sub rbx, r13
    rbx = t84;

    // 0x1418099ff: add r10, rbx
    r10 = t85;

    // 0x141809a0c: mov rbx, r12
    rbx = v6596;

    // 0x141809a0f: xor rbx, rsi
    rbx = v6936;

    // 0x141809a16: mov rdx, rbx
    rdx = v6947;

    // 0x141809a1d: mov r15, rbx
    r15 = v6947;

    // 0x141809a3c: mov r11, r12
    r11 = v6596;

    // 0x141809a3f: xor r11, rsi
    r11 = v6991;

    // 0x141809a46: mov rdx, r11
    rdx = v7002;

    // 0x141809a4d: mov rbx, r11
    rbx = v7002;

    // 0x141809a62: mov rax, qword ptr [rbp - 0x10]
    rax = v5024;

    // 0x141809a6c: imul r10, rax
    r10 = v6928;

    // 0x141809a93: mov rdx, r12
    rdx = v6596;

    // 0x141809a96: xor rdx, r8
    rdx = v7103;

    // 0x141809a9d: mov rax, rdx
    rax = v7114;

    // 0x141809aa4: mov rbx, rdx
    rbx = v7114;

    // 0x141809ae3: mov rdx, r12
    rdx = v6596;

    // 0x141809ae6: xor rdx, rdi
    rdx = v7202;

    // 0x141809aed: mov rax, rdx
    rax = v7213;

    // 0x141809af4: mov rbx, rdx
    rbx = v7213;

    // 0x141809b02: mov rax, qword ptr [rbp - 0x18]
    rax = v5156;

    // 0x141809b06: mov rcx, qword ptr [rbp - 0x20]
    rcx = v5296;

    // 0x141809b0a: mov r11, qword ptr [rbp - 0x148]
    r11 = v5551;

    // 0x141809b3e: mov rbx, rax
    rbx = v7311;

    // 0x141809b4b: mov rdi, r12
    rdi = v6596;

    // 0x141809b4e: xor rdi, rax
    rdi = v7320;

    // 0x141809b55: mov rdx, rdi
    rdx = v7331;

    // 0x141809b5c: mov rsi, rdi
    rsi = v7331;

    // 0x141809b78: mov rax, rsi
    rax = v7375;

    // 0x141809b7b: sub rax, r14
    rax = v7393;

    // 0x141809b7e: sub rax, qword ptr [rbp - 0x130]
    rax = t86;

    // 0x141809b85: sub rax, qword ptr [rbp - 0x138]
    rax = v7403;

    // 0x141809b8c: sub rax, r13
    rax = t87;

    // 0x141809b8f: sub rax, r10
    rax = t88;

    // 0x141809b9c: add rdx, rax
    rdx = t89;

    // 0x141809b9f: add r14, qword ptr [rbp - 0x120]
    r14 = v2831;

    // 0x141809ba6: add r14, qword ptr [rbp - 0x140]
    r14 = t90;

    // 0x141809bad: add r14, r13
    r14 = t91;

    // 0x141809bb0: add r14, r10
    r14 = t92;

    // 0x141809bbd: add rax, r14
    rax = t93;

    // 0x141809bc0: mov rdi, rax
    rdi = v7479;

    // 0x141809bc3: mov r14, qword ptr [rbp - 0xd0]
    r14 = v2885;

    // 0x141809bd3: mov rax, qword ptr [rbp - 0xf8]
    rax = v3878;

    // 0x141809bda: shr rax, cl
    rax = t94;

    // 0x141809be1: add rdi, rdx
    rdi = v7487;

    // 0x141809be4: mov r9, rdi
    r9 = v7521;

    // 0x141809beb: mov rcx, qword ptr [rbp - 0x178]
    rcx = v2844;

    // 0x141809bf2: sub rax, rcx
    rax = t95;

    // 0x141809bf5: mov rdi, qword ptr [rbp - 0x38]
    rdi = v3814;

    // 0x141809bf9: or rdi, qword ptr [rbp - 0x28]
    rdi = v5749;

    // 0x141809c01: add rcx, rax
    rcx = v7542;

    // 0x141809c04: mov r10, qword ptr [rbp - 0x170]
    r10 = v3067;

    // 0x141809c0b: sub r10, rcx
    r10 = t96;

    // 0x141809c0e: mov rdx, rcx
    rdx = v7565;

    // 0x141809c11: mov r13, qword ptr [rbp - 0x50]
    r13 = v6337;

    // 0x141809c15: imul r10, r13
    r10 = t97;

    // 0x141809c19: add rax, r10
    rax = v7587;

    // 0x141809c1c: mov rcx, r12
    rcx = v6596;

    // 0x141809c1f: mov r15, r12
    r15 = v6596;

    // 0x141809c22: sub rcx, rdx
    rcx = t98;

    // 0x141809c25: sub rcx, r10
    rcx = t99;

    // 0x141809c28: add r10, rdx
    r10 = t100;

    // 0x141809c2b: mov rdx, qword ptr [rbp - 0x30]
    rdx = v6668;

    // 0x141809c2f: or rdx, qword ptr [rbp - 0x40]
    rdx = v6872;

    // 0x141809c33: neg rax
    rax = t101;

    // 0x141809c36: mov r8, rax
    r8 = v7636;

    // 0x141809c39: imul r8, rdx
    r8 = v7644;

    // 0x141809c3d: sub rcx, r8
    rcx = t102;

    // 0x141809c40: sub rax, r8
    rax = t103;

    // 0x141809c43: add r10, r8
    r10 = t104;

    // 0x141809c46: mov r11, qword ptr [rbp - 0x10]
    r11 = v7048;

    // 0x141809c4a: imul rcx, r11
    rcx = v7650;

    // 0x141809c4e: sub rax, rcx
    rax = t105;

    // 0x141809c51: add r10, rcx
    r10 = t106;

    // 0x141809c58: add r10, rax
    r10 = v7688;

    // 0x141809c5b: mov r8, qword ptr [rbp - 0xc8]
    r8 = v2857;

    // 0x141809c62: mov rsi, qword ptr [rbp - 0x48]
    rsi = v6581;

    // 0x141809c66: sub r8, rsi
    r8 = t107;

    // 0x141809c69: mov rax, rbx
    rax = v7318;

    // 0x141809c6c: mov r12, rbx
    r12 = v7318;

    // 0x141809c73: or rax, r11
    rax = v7674;

    // 0x141809c82: mov r11, qword ptr [rbp - 0x150]
    r11 = v5665;

    // 0x141809c90: mov r11, qword ptr [rbp - 0x158]
    r11 = v3794;

    // 0x141809ca7: mov r11, qword ptr [rbp - 0x108]
    r11 = v2673;

    // 0x141809cba: mov rbx, r13
    rbx = v7585;

    // 0x141809cbd: or ecx, ebx
    rcx = t108;

    // 0x141809cbf: or rcx, rax
    rcx = t109;

    // 0x141809cc2: imul rcx, r8
    rcx = t110;

    // 0x141809cc6: add rcx, rsi
    rcx = t111;

    // 0x141809cd7: mov r8, qword ptr [rbp - 0xe8]
    r8 = v3002;

    // 0x141809ce6: add rcx, r8
    rcx = v7876;

    // 0x141809cf0: mov r10, qword ptr [rbp - 0xc0]
    r10 = v3028;

    // 0x141809cf7: sub r15, r10
    r15 = t112;

    // 0x141809d0b: sub rcx, r10
    rcx = t113;

    // 0x141809d0e: sub rcx, r15
    rcx = v7928;

    // 0x141809d1b: add r8, rcx
    r8 = t114;

    // 0x141809d1e: imul r8, r13
    r8 = t115;

    // 0x141809d22: add r8, r15
    r8 = v7954;

    // 0x141809d25: add r10, r8
    r10 = t116;

    // 0x141809d28: neg r8
    r8 = t117;

    // 0x141809d2b: imul r8, rax
    r8 = v7974;

    // 0x141809d2f: add r8, r10
    r8 = t118;

    // 0x141809d39: mov rax, qword ptr [rbp - 0x180]
    rax = v3095;

    // 0x141809d40: mov rsi, qword ptr [rbp - 0x58]
    rsi = v6121;

    // 0x141809d44: sub rsi, rax
    rsi = v8007;

    // 0x141809d4b: add rsi, rax
    rsi = v8005;

    // 0x141809d89: mov r11, qword ptr [rbp - 0xf8]
    r11 = v3878;

    // 0x141809d90: and r11d, eax
    r11 = t119;

    // 0x141809d93: mov r8, qword ptr [rbp - 0x188]
    r8 = v3054;

    // 0x141809d9a: sub r11, r8
    r11 = t120;

    // 0x141809dae: add r8, r11
    r8 = v8094;

    // 0x141809db1: mov rdi, r11
    rdi = v8104;

    // 0x141809db4: mov rax, qword ptr [rbp - 0x110]
    rax = v2883;

    // 0x141809dbb: sub rax, r8
    rax = t121;

    // 0x141809dbe: add rcx, rax
    rcx = t122;

    // 0x141809dda: add rax, r12
    rax = v8152;

    // 0x141809df0: mov rbx, qword ptr [rbp - 0x118]
    rbx = v3041;

    // 0x141809dfb: sub rbx, rsi
    rbx = v8179;

    // 0x141809dfe: mov r14, r13
    r14 = v7585;

    // 0x141809e01: imul rcx, r13
    rcx = t123;

    // 0x141809e05: sub r12, rax
    r12 = v8148;

    // 0x141809e12: add r15, r12
    r15 = v8207;

    // 0x141809e15: imul r15, r13
    r15 = t124;

    // 0x141809e1d: mov rax, qword ptr [rbp - 0x190]
    rax = v2974;

    // 0x141809e24: sub rax, rsi
    rax = v8225;

    // 0x141809e27: sub rax, r14
    rax = v8227;

    // 0x141809e2f: sub r9, rsi
    r9 = v8181;

    // 0x141809e32: sub r9, r14
    r9 = v8247;

    // 0x141809e35: sub r9, rax
    r9 = v8255;

    // 0x141809e38: add rax, r14
    rax = v8221;

    // 0x141809e3b: mov r13, qword ptr [rbp - 0x40]
    r13 = v6872;

    // 0x141809e43: sub rbx, rax
    rbx = v8185;

    // 0x141809e46: sub rbx, r9
    rbx = v8285;

    // 0x141809e51: add rax, rsi
    rax = v8021;

    // 0x141809e54: add rax, r9
    rax = v8281;

    // 0x141809e57: add rax, rbx
    rax = v8301;

    // 0x141809e5a: mov r11, qword ptr [rbp - 0x108]
    r11 = v2673;

    // 0x141809e68: mov rax, rdi
    rax = v8126;

    // 0x141809e6b: add rax, rcx
    rax = v8195;

    // 0x141809e6e: mov r9, qword ptr [rbp - 0x100]
    r9 = v2870;

    // 0x141809e75: sub r9, r8
    r9 = t125;

    // 0x141809e78: sub r9, rcx
    r9 = t126;

    // 0x141809e7b: add rcx, r8
    rcx = t127;

    // 0x141809e7e: neg rax
    rax = t128;

    // 0x141809e81: imul rdx, rax
    rdx = v8378;

    // 0x141809e85: sub r9, rdx
    r9 = t129;

    // 0x141809e88: sub rax, rdx
    rax = t130;

    // 0x141809e8b: add rcx, rdx
    rcx = t131;

    // 0x141809e8e: imul r9, qword ptr [rbp - 0x10]
    r9 = v8390;

    // 0x141809e93: sub rax, r9
    rax = t132;

    // 0x141809e96: add rcx, r9
    rcx = t133;

    // 0x141809e9e: add rcx, rax
    rcx = v8426;

    // 0x141809ebc: mov esi, dword ptr [rbp - 0xb0]
    rsi = t134;

    // 0x141809ec2: or esi, dword ptr [rbp - 0xa8]
    rsi = t135;

    // 0x141809ec8: or esi, dword ptr [rbp - 0xb8]
    rsi = t136;

    // 0x141809ece: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v2913;

    // 0x141809ed5: and esi, ecx
    rsi = t137;

    // 0x141809ef7: mov r14, qword ptr [rbp - 0x120]
    r14 = v2831;

    // 0x141809f12: imul ebx, esi
    rbx = t138;

    // 0x141809f18: sub r9d, ebx
    r9 = t139;

    // 0x141809f1b: add r9d, r8d
    r9 = t140;

    // 0x141809f22: add r9d, ebx
    r9 = t138;

    // 0x141809f3c: sub r8d, r9d
    r8 = t141;

    // 0x141809f3f: imul r8d, r13d
    r8 = t141;

    // 0x141809f43: add r8d, r9d
    r8 = t142;

    // 0x141809f4c: sub r9d, r8d
    r9 = t143;

    // 0x141809f53: lea ebx, [r9 + r8]
    rbx = t142;

    // 0x141809f57: add ebx, 0x150878af
    rbx = t144;

    // 0x141809f6f: imul eax, esi
    rax = t145;

    // 0x141809f76: sub edx, eax
    rdx = t146;

    // 0x141809f78: add edx, ebx
    rdx = t147;

    // 0x141809f7d: add edx, eax
    rdx = t145;

    // 0x141809f84: sub eax, edx
    rax = t148;

    // 0x141809f86: mov rcx, r13
    rcx = v8279;

    // 0x141809f89: imul eax, ecx
    rax = t148;

    // 0x141809f8c: add eax, edx
    rax = t149;

    // 0x141809f93: sub edx, eax
    rdx = t150;

    // 0x141809f98: add eax, edx
    rax = t149;

    // 0x141809f9a: add eax, 0x3373c653
    rax = t151;

    // 0x141809fb0: mov r10, qword ptr [rbp - 0x128]
    r10 = v3015;

    // 0x141809fc7: imul edx, esi
    rdx = t152;

    // 0x141809fd0: sub r8d, edx
    r8 = t153;

    // 0x141809fd3: imul r8d, ecx
    r8 = t153;

    // 0x141809fd7: add r8d, edx
    r8 = t154;

    // 0x141809fdf: sub edx, r8d
    rdx = t155;

    // 0x141809fe5: add edx, r8d
    rdx = t154;

    // 0x141809fe8: add edx, 0x760d1d94
    rdx = t156;

    // 0x141809ffe: imul eax, esi
    rax = t157;

    // 0x14180a006: sub edx, eax
    rdx = t158;

    // 0x14180a008: imul edx, ecx
    rdx = t158;

    // 0x14180a00b: add edx, eax
    rdx = t159;

    // 0x14180a012: sub eax, edx
    rax = t160;

    // 0x14180a017: add eax, edx
    rax = t159;

    // 0x14180a019: add eax, 0x139a3258
    rax = t161;

    // 0x14180a03b: imul eax, esi
    rax = t162;

    // 0x14180a044: sub r8d, eax
    r8 = t163;

    // 0x14180a047: imul r8d, ecx
    r8 = t163;

    // 0x14180a04b: add r8d, eax
    r8 = t164;

    // 0x14180a053: sub eax, r8d
    rax = t165;

    // 0x14180a059: add eax, r8d
    rax = t164;

    // 0x14180a05c: add eax, 0x82a97043
    rax = t166;

    // 0x14180a073: imul edx, esi
    rdx = t167;

    // 0x14180a086: sub r9d, edx
    r9 = t168;

    // 0x14180a089: add r9d, eax
    r9 = t169;

    // 0x14180a08c: imul r9d, ecx
    r9 = t169;

    // 0x14180a090: add r9d, edx
    r9 = t170;

    // 0x14180a098: sub eax, r9d
    rax = t171;

    // 0x14180a09e: add eax, r9d
    rax = t170;

    // 0x14180a0a1: add eax, 0x15b79a49
    rax = t172;

    // 0x14180a110: sub r12, r15
    r12 = t173;

    // 0x14180a11d: add rdx, r12
    rdx = t174;

    // 0x14180a125: sub r12, rdx
    r12 = v9292;

    // 0x14180a132: add rsi, r12
    rsi = t175;

    // 0x14180a135: imul rsi, r13
    rsi = v9324;

    // 0x14180a139: sub r12, rsi
    r12 = t176;

    // 0x14180a146: add r8, r12
    r8 = t177;

    // 0x14180a149: imul r8, qword ptr [rbp - 0x10]
    r8 = v9346;

    // 0x14180a14e: sub r12, r8
    r12 = t178;

    // 0x14180a15b: add r9, r12
    r9 = t179;

    // 0x14180a163: add rax, r10
    rax = v8798;

    // 0x14180a166: add rax, qword ptr [rbp - 0x38]
    rax = v9380;

    // 0x14180a16a: add rax, r15
    rax = t180;

    // 0x14180a16d: add rax, rdx
    rax = v9396;

    // 0x14180a170: add rax, rsi
    rax = t181;

    // 0x14180a173: add rax, r8
    rax = t182;

    // 0x14180a176: add rax, r9
    rax = v9420;

    // 0x14180a183: add rcx, rax
    rcx = t183;

    // 0x14180a186: add rcx, qword ptr [rbp - 0x20]
    rcx = t184;

    // 0x14180a18a: mov r12, r11
    r12 = v8329;

    // 0x14180a194: pop rbp
    rbp = v2057;

    // 0x1404972fc: mov rsp, r12
    rsp = v9454;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7700;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7855;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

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
    r9 = v7986;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v8321;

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
    rdx = v8438;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1401b82f7: mov rsi, rdx
    rsi = v9538;

    // 0x1401b82fa: mov rax, rcx
    rax = v9482;

    // 0x1401b8307: mov r8, rcx
    r8 = v9482;

    // 0x1401b830a: imul r8, rdx
    r8 = t185;

    // 0x1401b830e: mov rdi, r8
    rdi = v9600;

    // 0x1401b8311: shr rdi, 0x20
    rdi = t186;

    // 0x1401b8315: mov rcx, r8
    rcx = v9600;

    // 0x1401b8318: shr rcx, 0x3c
    rcx = t187;

    // 0x1401b831c: mov r10, rdi
    r10 = v9606;

    // 0x1401b831f: shr r10, cl
    r10 = t188;

    // 0x1401b832b: xor r10, r8
    r10 = t189;

    // 0x1401b832e: imul r10, rdx
    r10 = t190;

    // 0x1401b8332: xor r10, rax
    r10 = t191;

    // 0x1401b8335: shr rdi, cl
    rdi = t192;

    // 0x1401b8338: xor rdi, r8
    rdi = t193;

    // 0x1401b833b: imul rdi, rdx
    rdi = t194;

    // 0x1401b833f: xor rdi, rax
    rdi = t195;

    // 0x1401b834c: imul rcx, r10
    rcx = t196;

    // 0x1401b8357: neg rcx
    rcx = t197;

    // 0x1401b8368: imul rdx, r10
    rdx = t198;

    // 0x1401b8373: neg rdx
    rdx = t199;

    // 0x1401b8376: mov rdx, qword ptr [r8 + rdx]
    rdx = 0x0;

    // 0x1401b8384: imul r9, rdi
    r9 = t200;

    // 0x1401b8392: xor r8, rax
    r8 = t201;

    // 0x1401b8395: xor r8, r9
    r8 = t202;

    // 0x1401b83a2: and r9, rcx
    r9 = 0x0;

    // 0x1401b83a5: shr rcx, 0x30
    rcx = 0x0;

    // 0x1401b83b3: imul rax, r10
    rax = t203;

    // 0x1401b83be: sub r10, rax
    r10 = t204;

    // 0x1401b83c1: call r10
    rsp = 0x7fff001fefb8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t205;
    *(uint8_t*)0x7fff001fee4e = t206;
    *(uint8_t*)0x7fff001fee4d = t207;
    *(uint8_t*)0x7fff001fee4c = t208;
    *(uint8_t*)0x7fff001fee4b = t209;
    *(uint8_t*)0x7fff001fee4a = t210;
    *(uint8_t*)0x7fff001fee49 = t211;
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
    *(uint8_t*)0x7fff001fee77 = t212;
    *(uint8_t*)0x7fff001fee76 = t213;
    *(uint8_t*)0x7fff001fee75 = t214;
    *(uint8_t*)0x7fff001fee74 = t215;
    *(uint8_t*)0x7fff001fee73 = t216;
    *(uint8_t*)0x7fff001fee72 = t217;
    *(uint8_t*)0x7fff001fee71 = t218;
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
    *(uint8_t*)0x7fff001fee97 = t219;
    *(uint8_t*)0x7fff001fee96 = t220;
    *(uint8_t*)0x7fff001fee95 = t221;
    *(uint8_t*)0x7fff001fee94 = t222;
    *(uint8_t*)0x7fff001fee93 = t223;
    *(uint8_t*)0x7fff001fee92 = t224;
    *(uint8_t*)0x7fff001fee91 = t225;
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
    *(uint8_t*)0x7fff001feecf = t226;
    *(uint8_t*)0x7fff001feece = t227;
    *(uint8_t*)0x7fff001feecd = t228;
    *(uint8_t*)0x7fff001feecc = t229;
    *(uint8_t*)0x7fff001feecb = t230;
    *(uint8_t*)0x7fff001feeca = t231;
    *(uint8_t*)0x7fff001feec9 = t232;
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
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t233;
    *(uint8_t*)0x7fff001fee26 = t234;
    *(uint8_t*)0x7fff001fee25 = t235;
    *(uint8_t*)0x7fff001fee24 = t236;
    *(uint8_t*)0x7fff001fee23 = t237;
    *(uint8_t*)0x7fff001fee22 = t238;
    *(uint8_t*)0x7fff001fee21 = t239;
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
    *(uint8_t*)0x7fff001fef2f = t240;
    *(uint8_t*)0x7fff001fef2e = t241;
    *(uint8_t*)0x7fff001fef2d = t242;
    *(uint8_t*)0x7fff001fef2c = t243;
    *(uint8_t*)0x7fff001fef2b = t244;
    *(uint8_t*)0x7fff001fef2a = t245;
    *(uint8_t*)0x7fff001fef29 = t246;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t247;
    *(uint8_t*)0x7fff001fef3e = t248;
    *(uint8_t*)0x7fff001fef3d = t249;
    *(uint8_t*)0x7fff001fef3c = t250;
    *(uint8_t*)0x7fff001fef3b = t251;
    *(uint8_t*)0x7fff001fef3a = t252;
    *(uint8_t*)0x7fff001fef39 = t253;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t254;
    *(uint8_t*)0x7fff001fef46 = t255;
    *(uint8_t*)0x7fff001fef45 = t256;
    *(uint8_t*)0x7fff001fef44 = t257;
    *(uint8_t*)0x7fff001fef43 = t258;
    *(uint8_t*)0x7fff001fef42 = t259;
    *(uint8_t*)0x7fff001fef41 = t260;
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
    *(uint8_t*)0x7fff001fef67 = t261;
    *(uint8_t*)0x7fff001fef66 = t262;
    *(uint8_t*)0x7fff001fef65 = t263;
    *(uint8_t*)0x7fff001fef64 = t264;
    *(uint8_t*)0x7fff001fef63 = t265;
    *(uint8_t*)0x7fff001fef62 = t266;
    *(uint8_t*)0x7fff001fef61 = t267;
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
    *(uint8_t*)0x7fff001fef97 = t268;
    *(uint8_t*)0x7fff001fef96 = t269;
    *(uint8_t*)0x7fff001fef95 = t270;
    *(uint8_t*)0x7fff001fef94 = t271;
    *(uint8_t*)0x7fff001fef93 = t272;
    *(uint8_t*)0x7fff001fef92 = t273;
    *(uint8_t*)0x7fff001fef91 = t274;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t275;
    *(uint8_t*)0x7fff001fef9e = t276;
    *(uint8_t*)0x7fff001fef9d = t277;
    *(uint8_t*)0x7fff001fef9c = t278;
    *(uint8_t*)0x7fff001fef9b = t279;
    *(uint8_t*)0x7fff001fef9a = t280;
    *(uint8_t*)0x7fff001fef99 = t281;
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
    *(uint8_t*)0x7fff001fefb7 = t282;
    *(uint8_t*)0x7fff001fefb6 = t283;
    *(uint8_t*)0x7fff001fefb5 = t284;
    *(uint8_t*)0x7fff001fefb4 = t285;
    *(uint8_t*)0x7fff001fefb3 = t286;
    *(uint8_t*)0x7fff001fefb2 = t287;
    *(uint8_t*)0x7fff001fefb1 = t288;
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

    // 0x140499516: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141d8d9f2: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141d8da00: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x141d8da12: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2742;

    // 0x141d8da24: mov qword ptr [r12 + 0x1a8], rdx
    *(uint64_t*)0x7fff001fefe8 = v2755;

    // 0x141d8da39: mov qword ptr [r12 + 0x1b0], rdx
    *(uint64_t*)0x7fff001feff0 = v2770;

    // 0x141808c88: push rbp
    *(uint8_t*)0x7fff001fee37 = t261;
    *(uint8_t*)0x7fff001fee36 = t262;
    *(uint8_t*)0x7fff001fee35 = t263;
    *(uint8_t*)0x7fff001fee34 = t264;
    *(uint8_t*)0x7fff001fee33 = t265;
    *(uint8_t*)0x7fff001fee32 = t266;
    *(uint8_t*)0x7fff001fee31 = t267;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141808c97: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = 0x1;
    *(uint8_t*)0x7fff001fed16 = 0xdf;
    *(uint8_t*)0x7fff001fed15 = 0xc5;
    *(uint8_t*)0x7fff001fed14 = 0x89;
    *(uint8_t*)0x7fff001fed13 = 0x92;
    *(uint8_t*)0x7fff001fed12 = 0x6;
    *(uint8_t*)0x7fff001fed11 = 0x93;
    *(uint64_t*)0x7fff001fed10 = v2831;

    // 0x141808ca3: mov qword ptr [rbp - 0x178], rax
    *(uint8_t*)0x7fff001fecbf = t289;
    *(uint8_t*)0x7fff001fecbe = t290;
    *(uint8_t*)0x7fff001fecbd = t291;
    *(uint8_t*)0x7fff001fecbc = t292;
    *(uint8_t*)0x7fff001fecbb = t293;
    *(uint8_t*)0x7fff001fecba = t294;
    *(uint8_t*)0x7fff001fecb9 = t295;
    *(uint64_t*)0x7fff001fecb8 = v2844;

    // 0x141808caf: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = t296;
    *(uint8_t*)0x7fff001fed6e = t297;
    *(uint8_t*)0x7fff001fed6d = t298;
    *(uint8_t*)0x7fff001fed6c = t299;
    *(uint8_t*)0x7fff001fed6b = t300;
    *(uint8_t*)0x7fff001fed6a = t301;
    *(uint8_t*)0x7fff001fed69 = t302;
    *(uint64_t*)0x7fff001fed68 = v2857;

    // 0x141808cbb: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x60;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x4;
    *(uint64_t*)0x7fff001fed30 = v2870;

    // 0x141808cec: cmp r11, rax
    *(bytes<0>*)<sym> = 0x5f57bb10a62edb46;

    // 0x141808d24: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v2953;

    // 0x141808d3b: mov qword ptr [rbp - 0x190], rcx
    *(uint8_t*)0x7fff001feca7 = 0x2;
    *(uint8_t*)0x7fff001feca6 = 0xe3;
    *(uint8_t*)0x7fff001feca5 = 0x8f;
    *(uint8_t*)0x7fff001feca4 = 0xea;
    *(uint8_t*)0x7fff001feca3 = 0x3c;
    *(uint8_t*)0x7fff001feca2 = 0x44;
    *(uint8_t*)0x7fff001feca1 = 0x93;
    *(uint64_t*)0x7fff001feca0 = v2974;

    // 0x141808d47: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = t303;
    *(uint8_t*)0x7fff001fedf6 = t304;
    *(uint8_t*)0x7fff001fedf5 = t305;
    *(uint8_t*)0x7fff001fedf4 = t306;
    *(uint8_t*)0x7fff001fedf3 = t307;
    *(uint8_t*)0x7fff001fedf2 = t308;
    *(uint8_t*)0x7fff001fedf1 = t309;
    *(uint64_t*)0x7fff001fedf0 = v2989;

    // 0x141808d53: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x7f;
    *(uint8_t*)0x7fff001fed4c = 0xff;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x1f;
    *(uint8_t*)0x7fff001fed49 = 0xf0;
    *(uint64_t*)0x7fff001fed48 = v3002;

    // 0x141808d62: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x1;
    *(uint8_t*)0x7fff001fed0b = 0x40;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x3d;
    *(uint64_t*)0x7fff001fed08 = v3015;

    // 0x141808d71: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = t310;
    *(uint8_t*)0x7fff001fed76 = t311;
    *(uint8_t*)0x7fff001fed75 = t312;
    *(uint8_t*)0x7fff001fed74 = t313;
    *(uint8_t*)0x7fff001fed73 = t314;
    *(uint8_t*)0x7fff001fed72 = t315;
    *(uint8_t*)0x7fff001fed71 = t316;
    *(uint64_t*)0x7fff001fed70 = v3028;

    // 0x141808d80: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v3041;

    // 0x141808d8f: mov qword ptr [rbp - 0x188], rcx
    *(uint8_t*)0x7fff001fecaf = t317;
    *(uint8_t*)0x7fff001fecae = t318;
    *(uint8_t*)0x7fff001fecad = t319;
    *(uint8_t*)0x7fff001fecac = t320;
    *(uint8_t*)0x7fff001fecab = t321;
    *(uint8_t*)0x7fff001fecaa = t322;
    *(uint8_t*)0x7fff001feca9 = t323;
    *(uint64_t*)0x7fff001feca8 = v3054;

    // 0x141808d9e: mov qword ptr [rbp - 0x170], rcx
    *(uint8_t*)0x7fff001fecc7 = 0x41;
    *(uint8_t*)0x7fff001fecc6 = 0x8a;
    *(uint8_t*)0x7fff001fecc5 = 0xbd;
    *(uint8_t*)0x7fff001fecc4 = 0x74;
    *(uint8_t*)0x7fff001fecc3 = 0x9c;
    *(uint8_t*)0x7fff001fecc2 = 0xe8;
    *(uint8_t*)0x7fff001fecc1 = 0x64;
    *(uint64_t*)0x7fff001fecc0 = v3067;

    // 0x141808dad: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v3080;

    // 0x141808dc9: mov qword ptr [rbp - 0x180], rsi
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint64_t*)0x7fff001fecb0 = v3095;

    // 0x141808dd6: cmp ecx, 0x78
    *(bytes<0>*)<sym> = 0x0;

    // 0x141808df0: test edx, 0x3fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141808e39: cmp r10d, r8d
    *(bytes<0>*)<sym> = 0x1;

    // 0x141808e46: mov dword ptr [rdx + rcx], esi
    *(uint32_t*)0x7fff001fec98 = 0x1;

    // 0x141808e6d: mov qword ptr [rbp - 0x110], r14
    *(uint8_t*)0x7fff001fed27 = t324;
    *(uint8_t*)0x7fff001fed26 = t325;
    *(uint8_t*)0x7fff001fed25 = t326;
    *(uint8_t*)0x7fff001fed24 = t327;
    *(uint8_t*)0x7fff001fed23 = t328;
    *(uint8_t*)0x7fff001fed22 = t329;
    *(uint8_t*)0x7fff001fed21 = t330;
    *(uint64_t*)0x7fff001fed20 = v2883;

    // 0x141808e9e: mov qword ptr [rbp - 0x10], rsi
    *(uint8_t*)0x7fff001fee27 = t331;
    *(uint8_t*)0x7fff001fee26 = t332;
    *(uint8_t*)0x7fff001fee25 = t333;
    *(uint8_t*)0x7fff001fee24 = t334;
    *(uint8_t*)0x7fff001fee23 = t335;
    *(uint8_t*)0x7fff001fee22 = t336;
    *(uint8_t*)0x7fff001fee21 = t337;
    *(uint64_t*)0x7fff001fee20 = v3384;

    // 0x141808efc: mov qword ptr [rbp - 0x108], r12
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x7f;
    *(uint8_t*)0x7fff001fed2c = 0xff;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x1f;
    *(uint8_t*)0x7fff001fed29 = 0xee;
    *(uint64_t*)0x7fff001fed28 = v2673;

    // 0x141808f3e: mov qword ptr [rbp - 0x160], rax
    *(uint8_t*)0x7fff001fecd7 = 0xfd;
    *(uint8_t*)0x7fff001fecd6 = 0x66;
    *(uint8_t*)0x7fff001fecd5 = 0x46;
    *(uint8_t*)0x7fff001fecd4 = 0x25;
    *(uint8_t*)0x7fff001fecd3 = 0x5;
    *(uint8_t*)0x7fff001fecd2 = 0x79;
    *(uint8_t*)0x7fff001fecd1 = 0x48;
    *(uint64_t*)0x7fff001fecd0 = v3579;

    // 0x141808f52: mov qword ptr [rbp - 0x28], rdi
    *(uint64_t*)0x7fff001fee08 = v3428;

    // 0x141808f82: mov qword ptr [rbp - 0xb8], r13
    *(uint8_t*)0x7fff001fed7f = 0x7a;
    *(uint8_t*)0x7fff001fed7e = 0x2;
    *(uint8_t*)0x7fff001fed7d = 0x99;
    *(uint8_t*)0x7fff001fed7c = 0xb5;
    *(uint64_t*)0x7fff001fed78 = v3575;

    // 0x141808f96: mov qword ptr [rbp - 0x168], rax
    *(uint8_t*)0x7fff001feccf = 0x65;
    *(uint8_t*)0x7fff001fecce = 0xf8;
    *(uint8_t*)0x7fff001feccd = 0x3e;
    *(uint8_t*)0x7fff001feccc = 0x9b;
    *(uint8_t*)0x7fff001feccb = 0x59;
    *(uint8_t*)0x7fff001fecca = 0x3f;
    *(uint8_t*)0x7fff001fecc9 = 0x7d;
    *(uint64_t*)0x7fff001fecc8 = v3691;

    // 0x141808fe5: mov qword ptr [rbp - 0x158], rax
    *(uint8_t*)0x7fff001fecdf = 0x1a;
    *(uint8_t*)0x7fff001fecde = 0xc2;
    *(uint8_t*)0x7fff001fecdd = 0x9d;
    *(uint8_t*)0x7fff001fecdc = 0x57;
    *(uint8_t*)0x7fff001fecdb = 0xca;
    *(uint8_t*)0x7fff001fecda = 0x4d;
    *(uint8_t*)0x7fff001fecd9 = 0x73;
    *(uint64_t*)0x7fff001fecd8 = v3794;

    // 0x141809032: mov qword ptr [rbp - 0xf8], r8
    *(uint8_t*)0x7fff001fed3f = t338;
    *(uint8_t*)0x7fff001fed3e = t339;
    *(uint8_t*)0x7fff001fed3d = t340;
    *(uint8_t*)0x7fff001fed3c = t341;
    *(uint8_t*)0x7fff001fed3b = t342;
    *(uint8_t*)0x7fff001fed3a = t343;
    *(uint8_t*)0x7fff001fed39 = t344;
    *(uint64_t*)0x7fff001fed38 = v3878;

    // 0x141809050: mov qword ptr [r8 + rax], rcx
    *(uint64_t*)0x7fff001fec98 = v3857;

    // 0x1418090b7: mov qword ptr [rbp - 0xb0], rdx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x7f;
    *(uint8_t*)0x7fff001fed84 = 0xff;
    *(uint64_t*)0x7fff001fed80 = v4044;

    // 0x1418090c2: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0xff;
    *(uint8_t*)0x7fff001fed8e = 0xff;
    *(uint8_t*)0x7fff001fed8d = 0xff;
    *(uint8_t*)0x7fff001fed8c = 0xff;
    *(uint64_t*)0x7fff001fed88 = v4063;

    // 0x1418090f5: cmp r12d, esi
    *(bytes<0>*)<sym> = 0xffffffff;

    // 0x141809117: cmp edx, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x14180911c: test eax, 0x3fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141809145: mov qword ptr [rbp - 0x48], rsi
    *(uint64_t*)0x7fff001fede8 = v4262;

    // 0x141809184: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v4320;

    // 0x1418091d2: mov qword ptr [rbp - 0x38], rbx
    *(uint64_t*)0x7fff001fedf8 = v3814;

    // 0x1418091e3: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x7f;
    *(uint8_t*)0x7fff001fed94 = 0xff;
    *(uint64_t*)0x7fff001fed90 = v4436;

    // 0x1418091ee: mov qword ptr [rbp - 0x90], rdi
    *(uint8_t*)0x7fff001feda7 = 0xff;
    *(uint8_t*)0x7fff001feda6 = 0xff;
    *(uint8_t*)0x7fff001feda5 = 0xff;
    *(uint8_t*)0x7fff001feda4 = 0xff;
    *(uint64_t*)0x7fff001feda0 = v4455;

    // 0x141809202: mov qword ptr [rbp - 0x60], rsi
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x7f;
    *(uint8_t*)0x7fff001fedd4 = 0xff;
    *(uint64_t*)0x7fff001fedd0 = v4484;

    // 0x14180920a: mov qword ptr [rbp - 0x50], rdx
    *(uint64_t*)0x7fff001fede0 = v4503;

    // 0x14180921b: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x7f;
    *(uint8_t*)0x7fff001fed9c = 0xff;
    *(uint64_t*)0x7fff001fed98 = v4532;

    // 0x141809226: mov qword ptr [rbp - 0x88], rdx
    *(uint64_t*)0x7fff001feda8 = v4551;

    // 0x14180922d: mov qword ptr [rbp - 0xe0], r9
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v2913;

    // 0x141809249: mov qword ptr [rbp - 0x80], rax
    *(uint64_t*)0x7fff001fedb0 = v4597;

    // 0x141809259: cmp r11, rax
    *(bytes<0>*)<sym> = 0x66482dbc53a3d4c;

    // 0x14180925f: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v4633;

    // 0x141809276: mov qword ptr [rbp - 0xd0], r11
    *(uint8_t*)0x7fff001fed67 = 0xa9;
    *(uint8_t*)0x7fff001fed66 = 0x91;
    *(uint8_t*)0x7fff001fed65 = 0x49;
    *(uint8_t*)0x7fff001fed64 = 0x63;
    *(uint8_t*)0x7fff001fed63 = 0x11;
    *(uint8_t*)0x7fff001fed62 = 0xef;
    *(uint8_t*)0x7fff001fed61 = 0xd5;
    *(uint64_t*)0x7fff001fed60 = v2885;

    // 0x141809308: mov qword ptr [rbp - 0x78], rbx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v4686;

    // 0x141809324: mov byte ptr [rbp - 1], al
    *(uint8_t*)0x7fff001fee2f = 0x20;

    // 0x141809346: mov qword ptr [rbp - 0x68], r8
    *(uint8_t*)0x7fff001fedcf = 0x5c;
    *(uint8_t*)0x7fff001fedce = 0x29;
    *(uint8_t*)0x7fff001fedcd = 0xd8;
    *(uint8_t*)0x7fff001fedcc = 0x8b;
    *(uint64_t*)0x7fff001fedc8 = v4811;

    // 0x14180939b: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1418093af: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v5024;

    // 0x1418093b9: mov qword ptr [rbp - 0x70], r14
    *(uint8_t*)0x7fff001fedc7 = t345;
    *(uint8_t*)0x7fff001fedc6 = t346;
    *(uint8_t*)0x7fff001fedc5 = t347;
    *(uint8_t*)0x7fff001fedc4 = t348;
    *(uint8_t*)0x7fff001fedc3 = t349;
    *(uint8_t*)0x7fff001fedc2 = t350;
    *(uint8_t*)0x7fff001fedc1 = t351;
    *(uint64_t*)0x7fff001fedc0 = v5056;

    // 0x141809413: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v5156;

    // 0x141809492: mov ecx, r14d
    *(bytes<0>*)<sym> = t352;

    // 0x1418094a0: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v5296;

    // 0x1418094c2: mov ecx, r14d
    *(bytes<0>*)<sym> = t352;

    // 0x1418094fc: mov ecx, r14d
    *(bytes<0>*)<sym> = t352;

    // 0x14180953c: mov ecx, r14d
    *(bytes<0>*)<sym> = t352;

    // 0x14180957a: mov qword ptr [rbp - 0x148], r8
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x3;
    *(uint64_t*)0x7fff001fece8 = v5551;

    // 0x141809587: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fedc7 = 0xfe;
    *(uint8_t*)0x7fff001fedc6 = 0x46;
    *(uint8_t*)0x7fff001fedc5 = 0xff;
    *(uint8_t*)0x7fff001fedc4 = 0xf7;
    *(uint8_t*)0x7fff001fedc3 = 0xff;
    *(uint8_t*)0x7fff001fedc2 = 0xb7;
    *(uint8_t*)0x7fff001fedc1 = 0xbf;
    *(uint64_t*)0x7fff001fedc0 = v5573;

    // 0x1418095ad: mov ecx, r14d
    *(bytes<0>*)<sym> = t352;

    // 0x1418095d1: mov qword ptr [rbp - 0x150], rax
    *(uint8_t*)0x7fff001fece7 = 0xc6;
    *(uint8_t*)0x7fff001fece6 = 0xfe;
    *(uint8_t*)0x7fff001fece5 = 0x64;
    *(uint8_t*)0x7fff001fece4 = 0x82;
    *(uint8_t*)0x7fff001fece3 = 0x4c;
    *(uint8_t*)0x7fff001fece2 = 0x6f;
    *(uint8_t*)0x7fff001fece1 = 0x3b;
    *(uint64_t*)0x7fff001fece0 = v5665;

    // 0x1418095fe: mov ecx, r14d
    *(bytes<0>*)<sym> = t352;

    // 0x14180961b: mov qword ptr [rsi + rcx], r8
    *(uint64_t*)0x7fff001fec98 = v5736;

    // 0x141809622: mov qword ptr [rbp - 0x28], rdi
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5749;

    // 0x141809678: mov ecx, esi
    *(bytes<0>*)<sym> = t353;

    // 0x1418096a7: mov ecx, esi
    *(bytes<0>*)<sym> = t354;

    // 0x1418096c6: cmp r10, rcx
    *(bytes<0>*)<sym> = t355;

    // 0x1418096cd: mov edi, esi
    *(bytes<0>*)<sym> = t356;

    // 0x1418096cf: mov dword ptr [rbp - 0xb8], esi
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint32_t*)0x7fff001fed78 = t356;

    // 0x1418096f8: mov ecx, esi
    *(bytes<0>*)<sym> = t357;

    // 0x141809713: cmp r10, rcx
    *(bytes<0>*)<sym> = t358;

    // 0x14180971a: mov r10d, esi
    *(bytes<0>*)<sym> = t359;

    // 0x14180971d: mov dword ptr [rbp - 0xb0], esi
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint32_t*)0x7fff001fed80 = t359;

    // 0x141809749: mov ecx, esi
    *(bytes<0>*)<sym> = t360;

    // 0x141809760: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v6121;

    // 0x14180976c: mov qword ptr [r12 + rsi], rcx
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x0;
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x0;
    *(uint64_t*)0x7fff001fec98 = v6121;

    // 0x14180977d: or r12d, edi
    *(bytes<0>*)<sym> = t361;

    // 0x14180978c: cmp r9, rax
    *(bytes<0>*)<sym> = t362;

    // 0x141809792: mov edi, ecx
    *(bytes<0>*)<sym> = t363;

    // 0x141809794: mov dword ptr [rbp - 0xa8], ecx
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint32_t*)0x7fff001fed88 = t363;

    // 0x1418097ff: or r12d, edi
    *(bytes<0>*)<sym> = t364;

    // 0x141809809: and r12d, edi
    *(bytes<0>*)<sym> = t365;

    // 0x14180980c: mov qword ptr [rbp - 0x50], r12
    *(uint8_t*)0x7fff001fede7 = t366;
    *(uint8_t*)0x7fff001fede6 = t367;
    *(uint8_t*)0x7fff001fede5 = t368;
    *(uint8_t*)0x7fff001fede4 = t369;
    *(uint8_t*)0x7fff001fede3 = t370;
    *(uint8_t*)0x7fff001fede2 = t371;
    *(uint8_t*)0x7fff001fede1 = t372;
    *(uint64_t*)0x7fff001fede0 = v6337;

    // 0x141809833: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x247bd07373eb59bd;

    // 0x14180983d: mov dword ptr [rbp - 0xa0], esi
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint32_t*)0x7fff001fed90 = 0x0;

    // 0x141809887: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x1c33c481a8322666;

    // 0x141809890: mov dword ptr [rbp - 0x90], esi
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint32_t*)0x7fff001feda0 = 0x0;

    // 0x1418098d2: cmp r12, rcx
    *(bytes<0>*)<sym> = 0xa21bb5f6b3529cfa;

    // 0x1418098e7: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v6581;

    // 0x1418098fc: mov dword ptr [rbp - 0x98], esi
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint32_t*)0x7fff001fed98 = 0x0;

    // 0x14180993a: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v6668;

    // 0x141809948: mov qword ptr [rbp - 0x88], r9
    *(uint8_t*)0x7fff001fedaf = 0xa9;
    *(uint8_t*)0x7fff001fedae = 0xc0;
    *(uint8_t*)0x7fff001fedad = 0xcd;
    *(uint8_t*)0x7fff001fedac = 0xcd;
    *(uint8_t*)0x7fff001fedab = 0x38;
    *(uint8_t*)0x7fff001fedaa = 0x7f;
    *(uint8_t*)0x7fff001feda9 = 0x9a;
    *(uint64_t*)0x7fff001feda8 = v6697;

    // 0x141809970: mov qword ptr [rbp - 0x138], rsi
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v6743;

    // 0x141809977: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001fecf7 = t373;
    *(uint8_t*)0x7fff001fecf6 = t374;
    *(uint8_t*)0x7fff001fecf5 = t375;
    *(uint8_t*)0x7fff001fecf4 = t376;
    *(uint8_t*)0x7fff001fecf3 = t377;
    *(uint8_t*)0x7fff001fecf2 = t378;
    *(uint8_t*)0x7fff001fecf1 = t379;
    *(uint64_t*)0x7fff001fecf0 = v6747;

    // 0x141809981: mov qword ptr [rbp - 0x130], r13
    *(uint8_t*)0x7fff001fed07 = t380;
    *(uint8_t*)0x7fff001fed06 = t381;
    *(uint8_t*)0x7fff001fed05 = t382;
    *(uint8_t*)0x7fff001fed04 = t383;
    *(uint8_t*)0x7fff001fed03 = t384;
    *(uint8_t*)0x7fff001fed02 = t385;
    *(uint8_t*)0x7fff001fed01 = t386;
    *(uint64_t*)0x7fff001fed00 = v6369;

    // 0x1418099e1: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v6872;

    // 0x141809a68: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v7048;

    // 0x141809a7f: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x22e33b74e713265;

    // 0x141809a86: mov dword ptr [rbp - 0x78], esi
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint32_t*)0x7fff001fedb8 = 0x0;

    // 0x141809ace: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x2c1faea0ce304187;

    // 0x141809ad6: mov dword ptr [rbp - 0x60], ecx
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint32_t*)0x7fff001fedd0 = 0x0;

    // 0x141809b11: mov qword ptr [r11 + rax], rcx
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x1b;
    *(uint8_t*)0x7fff001ff009 = 0x82;
    *(uint64_t*)0x7fff001ff008 = v7248;

    // 0x141809b29: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x499ff112f9c33751;

    // 0x141809b34: mov dword ptr [rbp - 0x68], ecx
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint32_t*)0x7fff001fedc8 = 0x0;

    // 0x141809b74: mov qword ptr [rbp - 0x80], rsi
    *(uint8_t*)0x7fff001fedb7 = 0x51;
    *(uint8_t*)0x7fff001fedb6 = 0x9f;
    *(uint8_t*)0x7fff001fedb5 = 0x75;
    *(uint8_t*)0x7fff001fedb4 = 0x73;
    *(uint8_t*)0x7fff001fedb3 = 0x28;
    *(uint8_t*)0x7fff001fedb2 = 0x95;
    *(uint8_t*)0x7fff001fedb1 = 0x87;
    *(uint64_t*)0x7fff001fedb0 = v7375;

    // 0x141809be7: mov qword ptr [rbp - 0x20], rdi
    *(uint8_t*)0x7fff001fee17 = t387;
    *(uint8_t*)0x7fff001fee16 = t388;
    *(uint8_t*)0x7fff001fee15 = t389;
    *(uint8_t*)0x7fff001fee14 = t390;
    *(uint8_t*)0x7fff001fee13 = t391;
    *(uint8_t*)0x7fff001fee12 = t392;
    *(uint8_t*)0x7fff001fee11 = t393;
    *(uint64_t*)0x7fff001fee10 = v7521;

    // 0x141809c6f: mov qword ptr [rbp - 0x18], rbx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v7318;

    // 0x141809c76: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v7735;

    // 0x141809cae: mov qword ptr [r11], r9
    *(uint8_t*)0x7fff001fee47 = t394;
    *(uint8_t*)0x7fff001fee46 = t395;
    *(uint8_t*)0x7fff001fee45 = t396;
    *(uint8_t*)0x7fff001fee44 = t397;
    *(uint8_t*)0x7fff001fee43 = t398;
    *(uint8_t*)0x7fff001fee42 = t399;
    *(uint8_t*)0x7fff001fee41 = t400;
    *(uint64_t*)0x7fff001fee40 = v7529;

    // 0x141809cb1: mov qword ptr [r11 + 8], r10
    *(uint8_t*)0x7fff001fee4f = t401;
    *(uint8_t*)0x7fff001fee4e = t402;
    *(uint8_t*)0x7fff001fee4d = t403;
    *(uint8_t*)0x7fff001fee4c = t404;
    *(uint8_t*)0x7fff001fee4b = t405;
    *(uint8_t*)0x7fff001fee4a = t406;
    *(uint8_t*)0x7fff001fee49 = t407;
    *(uint64_t*)0x7fff001fee48 = v7700;

    // 0x141809cbd: or ecx, ebx
    *(bytes<0>*)<sym> = t408;

    // 0x141809cc9: mov qword ptr [r11 + 0x30], rcx
    *(uint8_t*)0x7fff001fee77 = t409;
    *(uint8_t*)0x7fff001fee76 = t410;
    *(uint8_t*)0x7fff001fee75 = t411;
    *(uint8_t*)0x7fff001fee74 = t412;
    *(uint8_t*)0x7fff001fee73 = t413;
    *(uint8_t*)0x7fff001fee72 = t414;
    *(uint8_t*)0x7fff001fee71 = t415;
    *(uint64_t*)0x7fff001fee70 = v7855;

    // 0x141809ce9: mov qword ptr [r11 + 0xa8], rcx
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x7f;
    *(uint8_t*)0x7fff001feeec = 0xff;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x1f;
    *(uint8_t*)0x7fff001feee9 = 0xf0;
    *(uint64_t*)0x7fff001feee8 = v7886;

    // 0x141809d32: mov qword ptr [r11 + 0xe8], r8
    *(uint8_t*)0x7fff001fef2f = t416;
    *(uint8_t*)0x7fff001fef2e = t417;
    *(uint8_t*)0x7fff001fef2d = t418;
    *(uint8_t*)0x7fff001fef2c = t419;
    *(uint8_t*)0x7fff001fef2b = t420;
    *(uint8_t*)0x7fff001fef2a = t421;
    *(uint8_t*)0x7fff001fef29 = t422;
    *(uint64_t*)0x7fff001fef28 = v7986;

    // 0x141809d75: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = 0x83;
    *(uint8_t*)0x7fff001fed76 = 0xe4;
    *(uint8_t*)0x7fff001fed75 = 0xf4;
    *(uint8_t*)0x7fff001fed74 = 0x16;
    *(uint8_t*)0x7fff001fed73 = 0x65;
    *(uint8_t*)0x7fff001fed72 = 0x18;
    *(uint8_t*)0x7fff001fed71 = 0x38;
    *(uint64_t*)0x7fff001fed70 = v8049;

    // 0x141809d90: and r11d, eax
    *(bytes<0>*)<sym> = t423;

    // 0x141809de2: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v8162;

    // 0x141809e61: mov qword ptr [r11 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v8321;

    // 0x141809ea1: mov qword ptr [r11 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t424;
    *(uint8_t*)0x7fff001fefb6 = t425;
    *(uint8_t*)0x7fff001fefb5 = t426;
    *(uint8_t*)0x7fff001fefb4 = t427;
    *(uint8_t*)0x7fff001fefb3 = t428;
    *(uint8_t*)0x7fff001fefb2 = t429;
    *(uint8_t*)0x7fff001fefb1 = t430;
    *(uint64_t*)0x7fff001fefb0 = v8438;

    // 0x141809ebc: mov esi, dword ptr [rbp - 0xb0]
    *(bytes<0>*)<sym> = t359;

    // 0x141809ec2: or esi, dword ptr [rbp - 0xa8]
    *(bytes<0>*)<sym> = t431;

    // 0x141809ec8: or esi, dword ptr [rbp - 0xb8]
    *(bytes<0>*)<sym> = t432;

    // 0x141809ed5: and esi, ecx
    *(bytes<0>*)<sym> = t433;

    // 0x141809f12: imul ebx, esi
    *(bytes<0>*)<sym> = t434;

    // 0x141809f18: sub r9d, ebx
    *(bytes<0>*)<sym> = t435;

    // 0x141809f1b: add r9d, r8d
    *(bytes<0>*)<sym> = t436;

    // 0x141809f3c: sub r8d, r9d
    *(bytes<0>*)<sym> = t437;

    // 0x141809f43: add r8d, r9d
    *(bytes<0>*)<sym> = t438;

    // 0x141809f4c: sub r9d, r8d
    *(bytes<0>*)<sym> = t439;

    // 0x141809f57: add ebx, 0x150878af
    *(bytes<0>*)<sym> = t440;

    // 0x141809f5d: mov dword ptr [r11 + 0x198], ebx
    *(uint8_t*)0x7fff001fefdb = t441;
    *(uint8_t*)0x7fff001fefda = t442;
    *(uint8_t*)0x7fff001fefd9 = t443;
    *(uint32_t*)0x7fff001fefd8 = v8656;

    // 0x141809f6f: imul eax, esi
    *(bytes<0>*)<sym> = t444;

    // 0x141809f76: sub edx, eax
    *(bytes<0>*)<sym> = t445;

    // 0x141809f78: add edx, ebx
    *(bytes<0>*)<sym> = t446;

    // 0x141809f84: sub eax, edx
    *(bytes<0>*)<sym> = t447;

    // 0x141809f8c: add eax, edx
    *(bytes<0>*)<sym> = t448;

    // 0x141809f93: sub edx, eax
    *(bytes<0>*)<sym> = t449;

    // 0x141809f9a: add eax, 0x3373c653
    *(bytes<0>*)<sym> = t450;

    // 0x141809f9f: mov dword ptr [r11 + 0x19c], eax
    *(uint8_t*)0x7fff001fefdf = t451;
    *(uint8_t*)0x7fff001fefde = t452;
    *(uint8_t*)0x7fff001fefdd = t453;
    *(uint8_t*)0x7fff001fefdc = t454;
    *(uint32_t*)0x7fff001fefdc = v8780;

    // 0x141809fc7: imul edx, esi
    *(bytes<0>*)<sym> = t455;

    // 0x141809fd0: sub r8d, edx
    *(bytes<0>*)<sym> = t456;

    // 0x141809fd7: add r8d, edx
    *(bytes<0>*)<sym> = t457;

    // 0x141809fdf: sub edx, r8d
    *(bytes<0>*)<sym> = t458;

    // 0x141809fe8: add edx, 0x760d1d94
    *(bytes<0>*)<sym> = t459;

    // 0x141809fee: mov dword ptr [r11 + 0x1a0], edx
    *(uint8_t*)0x7fff001fefe3 = t460;
    *(uint8_t*)0x7fff001fefe2 = t461;
    *(uint8_t*)0x7fff001fefe1 = t462;
    *(uint32_t*)0x7fff001fefe0 = v8870;

    // 0x141809ffe: imul eax, esi
    *(bytes<0>*)<sym> = t463;

    // 0x14180a006: sub edx, eax
    *(bytes<0>*)<sym> = t464;

    // 0x14180a00b: add edx, eax
    *(bytes<0>*)<sym> = t465;

    // 0x14180a012: sub eax, edx
    *(bytes<0>*)<sym> = t466;

    // 0x14180a019: add eax, 0x139a3258
    *(bytes<0>*)<sym> = t467;

    // 0x14180a01e: mov dword ptr [r11 + 0x1a4], eax
    *(uint8_t*)0x7fff001fefe7 = t468;
    *(uint8_t*)0x7fff001fefe6 = t469;
    *(uint8_t*)0x7fff001fefe5 = t470;
    *(uint8_t*)0x7fff001fefe4 = t471;
    *(uint32_t*)0x7fff001fefe4 = v8953;

    // 0x14180a03b: imul eax, esi
    *(bytes<0>*)<sym> = t472;

    // 0x14180a044: sub r8d, eax
    *(bytes<0>*)<sym> = t473;

    // 0x14180a04b: add r8d, eax
    *(bytes<0>*)<sym> = t474;

    // 0x14180a053: sub eax, r8d
    *(bytes<0>*)<sym> = t475;

    // 0x14180a05c: add eax, 0x82a97043
    *(bytes<0>*)<sym> = t476;

    // 0x14180a061: mov dword ptr [r11 + 0x1a8], eax
    *(uint8_t*)0x7fff001fefeb = t477;
    *(uint8_t*)0x7fff001fefea = t478;
    *(uint8_t*)0x7fff001fefe9 = t479;
    *(uint32_t*)0x7fff001fefe8 = v9041;

    // 0x14180a073: imul edx, esi
    *(bytes<0>*)<sym> = t480;

    // 0x14180a086: sub r9d, edx
    *(bytes<0>*)<sym> = t481;

    // 0x14180a089: add r9d, eax
    *(bytes<0>*)<sym> = t482;

    // 0x14180a090: add r9d, edx
    *(bytes<0>*)<sym> = t483;

    // 0x14180a098: sub eax, r9d
    *(bytes<0>*)<sym> = t484;

    // 0x14180a0a1: add eax, 0x15b79a49
    *(bytes<0>*)<sym> = t485;

    // 0x14180a0a6: mov dword ptr [r11 + 0x1ac], eax
    *(uint8_t*)0x7fff001fefef = t486;
    *(uint8_t*)0x7fff001fefee = t487;
    *(uint8_t*)0x7fff001fefed = t488;
    *(uint8_t*)0x7fff001fefec = t489;
    *(uint32_t*)0x7fff001fefec = v9145;

    // 0x14180a0e4: mov dword ptr [r11 + 0x1b0], esi
    *(uint32_t*)0x7fff001feff0 = 0xbdb1ad3f;

    // 0x14180a0fa: mov dword ptr [r11 + 0x1b4], edx
    *(uint32_t*)0x7fff001feff4 = 0xd7ae7838;

    // 0x1404972ff: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x49;
    *(uint8_t*)0x7fff001fee39 = 0x73;
    *(uint64_t*)0x7fff001fee38 = 0x140497304;

    // 0x14049730c: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x49;
    *(uint8_t*)0x7fff001feff9 = 0x73;
    *(uint64_t*)0x7fff001feff8 = 0x140497310;

    // 0x1401b82f1: push rsi
    *(uint8_t*)0x7fff001feff7 = t490;
    *(uint8_t*)0x7fff001feff6 = t491;
    *(uint8_t*)0x7fff001feff5 = t492;
    *(uint8_t*)0x7fff001feff4 = t493;
    *(uint8_t*)0x7fff001feff3 = t494;
    *(uint8_t*)0x7fff001feff2 = t495;
    *(uint8_t*)0x7fff001feff1 = t496;
    *(uint64_t*)0x7fff001feff0 = v9502;

    // 0x1401b82f2: push rdi
    *(uint8_t*)0x7fff001fefef = t497;
    *(uint8_t*)0x7fff001fefee = t498;
    *(uint8_t*)0x7fff001fefed = t499;
    *(uint8_t*)0x7fff001fefec = t500;
    *(uint8_t*)0x7fff001fefeb = t501;
    *(uint8_t*)0x7fff001fefea = t502;
    *(uint8_t*)0x7fff001fefe9 = t503;
    *(uint64_t*)0x7fff001fefe8 = v9534;

    // 0x1401b8322: test rsi, rsi
    *(bytes<0>*)<sym> = v9592;

    // 0x1401b83c1: call r10
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x1;
    *(uint8_t*)0x7fff001fefbb = 0x40;
    *(uint8_t*)0x7fff001fefba = 0x1b;
    *(uint8_t*)0x7fff001fefb9 = 0x83;
    *(uint64_t*)0x7fff001fefb8 = 0x1401b83c4;

    // 0x1c16d595290e4edf: add byte ptr [rax], al
    *(uint8_t*)0x0 = t504;
    *(uint8_t*)0x0 = t504;

    // 0x1c16d595290e4ee1: add byte ptr [rax], al
    *(uint8_t*)0x0 = t505;
    *(uint8_t*)0x0 = t505;

    // 0x1c16d595290e4ee3: add byte ptr [rax], al
    *(uint8_t*)0x0 = t506;
    *(uint8_t*)0x0 = t506;

    // 0x1c16d595290e4ee5: add byte ptr [rax], al
    *(uint8_t*)0x0 = t507;
    *(uint8_t*)0x0 = t507;

    // 0x1c16d595290e4ee7: add byte ptr [rax], al
    *(uint8_t*)0x0 = t508;
    *(uint8_t*)0x0 = t508;

    // 0x1c16d595290e4ee9: add byte ptr [rax], al
    *(uint8_t*)0x0 = t509;
    *(uint8_t*)0x0 = t509;

    // 0x1c16d595290e4eeb: add byte ptr [rax], al
    *(uint8_t*)0x0 = t510;
    *(uint8_t*)0x0 = t510;

    // 0x1c16d595290e4eed: add byte ptr [rax], al
    *(uint8_t*)0x0 = t511;
    *(uint8_t*)0x0 = t511;

    // 0x1c16d595290e4eef: add byte ptr [rax], al
    *(uint8_t*)0x0 = t512;
    *(uint8_t*)0x0 = t512;

    // 0x1c16d595290e4ef1: add byte ptr [rax], al
    *(uint8_t*)0x0 = t513;
    *(uint8_t*)0x0 = t513;

    // 0x1c16d595290e4ef3: add byte ptr [rax], al
    *(uint8_t*)0x0 = t514;
    *(uint8_t*)0x0 = t514;

    // 0x1c16d595290e4ef5: add byte ptr [rax], al
    *(uint8_t*)0x0 = t515;
    *(uint8_t*)0x0 = t515;

    // 0x1c16d595290e4ef7: add byte ptr [rax], al
    *(uint8_t*)0x0 = t516;
    *(uint8_t*)0x0 = t516;

    // 0x1c16d595290e4ef9: add byte ptr [rax], al
    *(uint8_t*)0x0 = t517;
    *(uint8_t*)0x0 = t517;

    // 0x1c16d595290e4efb: add byte ptr [rax], al
    *(uint8_t*)0x0 = t518;
    *(uint8_t*)0x0 = t518;

    // 0x1c16d595290e4efd: add byte ptr [rax], al
    *(uint8_t*)0x0 = t519;
    *(uint8_t*)0x0 = t519;

    // 0x1c16d595290e4eff: add byte ptr [rax], al
    *(uint8_t*)0x0 = t520;
    *(uint8_t*)0x0 = t520;

    // 0x1c16d595290e4f01: add byte ptr [rax], al
    *(uint8_t*)0x0 = t521;
    *(uint8_t*)0x0 = t521;

    // 0x1c16d595290e4f03: add byte ptr [rax], al
    *(uint8_t*)0x0 = t522;
    *(uint8_t*)0x0 = t522;

    // 0x1c16d595290e4f05: add byte ptr [rax], al
    *(uint8_t*)0x0 = t523;
    *(uint8_t*)0x0 = t523;

    // 0x1c16d595290e4f07: add byte ptr [rax], al
    *(uint8_t*)0x0 = t524;
    *(uint8_t*)0x0 = t524;

    // 0x1c16d595290e4f09: add byte ptr [rax], al
    *(uint8_t*)0x0 = t525;
    *(uint8_t*)0x0 = t525;

    // 0x1c16d595290e4f0b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t526;
    *(uint8_t*)0x0 = t526;

    // 0x1c16d595290e4f0d: add byte ptr [rax], al
    *(uint8_t*)0x0 = t527;
    *(uint8_t*)0x0 = t527;

    // 0x1c16d595290e4f0f: add byte ptr [rax], al
    *(uint8_t*)0x0 = t528;
    *(uint8_t*)0x0 = t528;

    // 0x1c16d595290e4f11: add byte ptr [rax], al
    *(uint8_t*)0x0 = t529;
    *(uint8_t*)0x0 = t529;

    // 0x1c16d595290e4f13: add byte ptr [rax], al
    *(uint8_t*)0x0 = t530;
    *(uint8_t*)0x0 = t530;

    // 0x1c16d595290e4f15: add byte ptr [rax], al
    *(uint8_t*)0x0 = t531;
    *(uint8_t*)0x0 = t531;

    // 0x1c16d595290e4f17: add byte ptr [rax], al
    *(uint8_t*)0x0 = t532;
    *(uint8_t*)0x0 = t532;

    // 0x1c16d595290e4f19: add byte ptr [rax], al
    *(uint8_t*)0x0 = t533;
    *(uint8_t*)0x0 = t533;

    // 0x1c16d595290e4f1b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t534;
    *(uint8_t*)0x0 = t534;

    // 0x1c16d595290e4f1d: add byte ptr [rax], al
    *(uint8_t*)0x0 = t535;
    *(uint8_t*)0x0 = t535;

    // 0x1c16d595290e4f1f: add byte ptr [rax], al
    *(uint8_t*)0x0 = t536;
    *(uint8_t*)0x0 = t536;

    // 0x1c16d595290e4f21: add byte ptr [rax], al
    *(uint8_t*)0x0 = t537;
    *(uint8_t*)0x0 = t537;

    // 0x1c16d595290e4f23: add byte ptr [rax], al
    *(uint8_t*)0x0 = t538;
    *(uint8_t*)0x0 = t538;

    // 0x1c16d595290e4f25: add byte ptr [rax], al
    *(uint8_t*)0x0 = t539;
    *(uint8_t*)0x0 = t539;

    // 0x1c16d595290e4f27: add byte ptr [rax], al
    *(uint8_t*)0x0 = t540;
    *(uint8_t*)0x0 = t540;

    // 0x1c16d595290e4f29: add byte ptr [rax], al
    *(uint8_t*)0x0 = t541;
    *(uint8_t*)0x0 = t541;

    // 0x1c16d595290e4f2b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t542;
    *(uint8_t*)0x0 = t542;

    // 0x1c16d595290e4f2d: add byte ptr [rax], al
    *(uint8_t*)0x0 = t543;
    *(uint8_t*)0x0 = t543;

    // 0x1c16d595290e4f2f: add byte ptr [rax], al
    *(uint8_t*)0x0 = t544;
    *(uint8_t*)0x0 = t544;

    // 0x1c16d595290e4f31: add byte ptr [rax], al
    *(uint8_t*)0x0 = t545;
    *(uint8_t*)0x0 = t545;

    // 0x1c16d595290e4f33: add byte ptr [rax], al
    *(uint8_t*)0x0 = t546;
    *(uint8_t*)0x0 = t546;
```
