# Devirtualized pseudocode — chain driver_1403b7556

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403b7556` |
| seed | `0x336e0f0866db0619` |
| insns_emulated | `4000` |
| expected_insns | `1230` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xdcb2e7e611b98bea` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1159 |
| raw mem_writes | 6739 |
| stmts after lifting | 7898 |
| constant-only writes before fold | 6830 |
| constant-only writes after fold  | 6830 |
| byte-stores coalesced | 129 |
| stmts killed by DCE | 6239 |
| CSE duplicate RHS avoided | 18 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.24 |

## Final register state (meta.final_regs)

```
   rax = 0xdcb2e7e611b976c2
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0xdcb2e7e611b98bec
```

## CSE common sub-expressions

```
    t1 = (v4166 - v2792)
    t2 = (v4168 - v4155)
    t3 = (v4184 + v4176)
    t4 = (v3733 ^ v4292)
    t5 = (v4296 * v4292)
    t6 = (v4307 >> 0x3c)
    t7 = (v4316 >> 0x20)
    t8 = (v4318 >> (zext<64>(extract<7:0>(v4309)) & 0x3f))
    t9 = (v4325 ^ v4303)
   t10 = (v4339 * v4292)
   t11 = (v4352 ^ v4350)
   t12 = (v4356 * v4350)
   t13 = (v4367 >> 0x3c)
   t14 = (v4376 >> 0x20)
   t15 = (v4378 >> (zext<64>(extract<7:0>(v4369)) & 0x3f))
   t16 = (v4385 ^ v4363)
   t17 = (v4392 * v4350)
   t18 = (v4399 ^ v4346)
   t19 = (v4412 ^ v4410)
   t20 = (v4425 * v4410)
   t21 = (v4436 >> 0x3c)
   t22 = (v4445 >> 0x20)
   t23 = (v4447 >> (zext<64>(extract<7:0>(v4438)) & 0x3f))
   t24 = (v4461 ^ v4403)
   t25 = (v4454 ^ v4432)
   t26 = (v4470 * v4410)
   t27 = (v4477 ^ v4346)
   t28 = (v4488 ^ v4481)
   t29 = (v4490 | v4463)
   t30 = concat(0x0, ((v4539 == 1) ? 0x1 : 0x0))
   t31 = (v4354 ^ v4543)
   t32 = (v4545 * v4543)
   t33 = (v4556 >> 0x3c)
   t34 = (v4565 >> 0x20)
   t35 = (v4567 >> (zext<64>(extract<7:0>(v4558)) & 0x3f))
   t36 = (v4574 ^ v4552)
   t37 = (v4581 * v4543)
   t38 = (v4588 ^ v4346)
   t39 = concat(0x0, ((v4614 == 1) ? 0x1 : 0x0))
   t40 = zext<?>(v4618)
   t41 = (v4635 * v4626)
   t42 = (v4643 - v4637)
   t43 = (v4670 + v4637)
   t44 = (v4678 + v4688)
   t45 = (v4725 * v4641)
   t46 = (v4754 + v4762)
   t47 = zext<?>(v4847)
   t48 = zext<?>(v4850)
   t49 = zext<?>(v4859)
   t50 = (v4911 * v4641)
   t51 = (v3880 - v4919)
   t52 = (v4919 + v3906)
   t53 = (v4976 * v4641)
   t54 = (v4988 - v4984)
   t55 = (v4984 + v3808)
   t56 = (v5016 * v4641)
   t57 = (v5028 - v5024)
   t58 = (v5024 + v4015)
   t59 = (v5058 * v4641)
   t60 = (v5106 - v5091)
   t61 = (v5091 + v3018)
   t62 = (v5191 * v4641)
   t63 = (v5218 + v5226)
   t64 = (v5985 - v5978)
   t65 = (v6081 ^ v6077)
   t66 = (v6083 * v6077)
   t67 = (v6094 >> 0x3c)
   t68 = (v6103 >> 0x20)
   t69 = (v6105 >> (zext<64>(extract<7:0>(v6096)) & 0x3f))
   t70 = (v6112 ^ v6090)
   t71 = (v6128 ^ v6126)
   t72 = (v6130 * v6126)
   t73 = (v6141 >> 0x3c)
   t74 = (v6150 >> 0x20)
   t75 = (v6152 >> (zext<64>(extract<7:0>(v6143)) & 0x3f))
   t76 = (v6119 * v6077)
   t77 = (v6159 ^ v6137)
   t78 = (v6170 * v6126)
   t79 = (v6185 ^ v6183)
   t80 = (v6187 * v6183)
   t81 = (v6198 >> 0x3c)
   t82 = (v6207 >> 0x20)
   t83 = (v6209 >> (zext<64>(extract<7:0>(v6200)) & 0x3f))
   t84 = (v6216 ^ v6194)
   t85 = (v6223 * v6183)
   t86 = (v6230 ^ v6166)
   t87 = (v6241 ^ v6234)
   t88 = (v6252 ^ v6250)
   t89 = (v6254 * v6250)
   t90 = (v6265 >> 0x3c)
   t91 = (v6274 >> 0x20)
   t92 = (v6276 >> (zext<64>(extract<7:0>(v6267)) & 0x3f))
   t93 = (v6283 ^ v6261)
   t94 = (v6290 * v6250)
   t95 = (v6297 ^ v6166)
   t96 = (v6308 ^ v6301)
   t97 = (v6181 ^ v6166)
   t98 = (v6335 + v6317)
   t99 = (v6310 | v6243)
  t100 = concat(0x0, ((v6357 == 1) ? 0x1 : 0x0))
  t101 = (v6363 ^ v6361)
  t102 = (v6365 * v6361)
  t103 = (v6376 >> 0x3c)
  t104 = (v6385 >> 0x20)
  t105 = (v6387 >> (zext<64>(extract<7:0>(v6378)) & 0x3f))
  t106 = (v6394 ^ v6372)
  t107 = (v6401 * v6361)
  t108 = (v6408 ^ v6166)
  t109 = concat(0x0, ((v6427 == 1) ? 0x1 : 0x0))
  t110 = zext<?>(v6433)
  t111 = (v6456 ^ v6454)
  t112 = (v6458 * v6454)
  t113 = (v6469 >> 0x3c)
  t114 = (v6478 >> 0x20)
  t115 = (v6480 >> (zext<64>(extract<7:0>(v6471)) & 0x3f))
  t116 = (v6487 ^ v6465)
  t117 = (v6503 ^ v6501)
  t118 = (v6505 * v6501)
  t119 = (v6516 >> 0x3c)
  t120 = (v6525 >> 0x20)
  t121 = (v6527 >> (zext<64>(extract<7:0>(v6518)) & 0x3f))
  t122 = (v6494 * v6454)
  t123 = (v6534 ^ v6512)
  t124 = (v6545 * v6501)
  t125 = (v6541 ^ v6552)
  t126 = (v6565 ^ v6563)
  t127 = (v6567 * v6563)
  t128 = (v6578 >> 0x3c)
  t129 = (v6587 >> 0x20)
  t130 = (v6589 >> (zext<64>(extract<7:0>(v6580)) & 0x3f))
  t131 = (v6603 ^ v6556)
  t132 = (v6596 ^ v6574)
  t133 = (v6625 * v6563)
  t134 = (v6632 ^ v6552)
  t135 = (v6643 ^ v6636)
  t136 = (v6667 ^ v6665)
  t137 = (v6669 * v6665)
  t138 = (v6680 >> 0x3c)
  t139 = (v6689 >> 0x20)
  t140 = (v6691 >> (zext<64>(extract<7:0>(v6682)) & 0x3f))
  t141 = (v6698 ^ v6676)
  t142 = (v6705 * v6665)
  t143 = (v6712 ^ v6552)
  t144 = (v6723 ^ v6716)
  t145 = (v6337 * v6441)
  t146 = (v6760 - v6745)
  t147 = (v6787 | v6612)
  t148 = (v6789 | v6732)
  t149 = concat(0x0, ((v6808 == 1) ? 0x1 : 0x0))
  t150 = (v6814 ^ v6812)
  t151 = (v6816 * v6812)
  t152 = (v6827 >> 0x3c)
  t153 = (v6836 >> 0x20)
  t154 = (v6838 >> (zext<64>(extract<7:0>(v6829)) & 0x3f))
  t155 = (v6845 ^ v6823)
  t156 = (v6852 * v6812)
  t157 = (v6859 ^ v6552)
  t158 = (v6889 - v6881)
  t159 = (v6899 + v6891)
  t160 = (v7003 - v6953)
  t161 = (v7017 - v6953)
  t162 = (v7391 - v6953)
  t163 = (v7417 + v7409)
  t164 = (v7522 - v6953)
  t165 = (v7556 + v7548)
  t166 = (v6953 + v3039)
  t167 = (v7590 + v7615)
  t168 = (v7646 - v7644)
  t169 = (v7656 * v7648)
  t170 = (v7658 + v7644)
  t171 = (v7664 - v7662)
  t172 = (v7648 - v7680)
  t173 = -(v7662)
  t174 = (v7714 - v7704)
  t175 = (v7868 - v7860)
  t176 = (v7878 + v7870)
  t177 = (v7952 * v7880)
  t178 = (v7967 - v7954)
  t179 = (v7983 + v7975)
  t180 = (v7880 - v7954)
  t181 = (v7954 + v7860)
  t182 = (v8029 + v8021)
  t183 = (v8062 - v8055)
  t184 = (v8072 + v8064)
  t185 = (v8125 * v8074)
  t186 = (v8138 + v8132)
  t187 = (v8220 | v6605)
  t188 = (v8229 - v8231)
  t189 = (v8248 + v8231)
  t190 = (v8260 - v8231)
  t191 = (v8222 | v6645)
  t192 = concat(0xdcb2e7e611b976, ((v8284 == 0) ? 0x1 : 0x0))
  t193 = concat(0xdcb2e7e611b976, (((v8284 == 0) ? 0x1 : 0x0) | 0x1))
  t194 = concat(0xdcb2e7e611b976, ((((v8284 == 0) ? 0x1 : 0x0) | 0x1) & 0xe9))
  t195 = zext<?>(v8375)
  t196 = (v8378 * v8262)
  t197 = (v8393 - v8231)
  t198 = (v8400 - v8385)
  t199 = (v8416 + v8408)
  t200 = (v8385 + v8231)
  t201 = (v8262 - v8385)
  t202 = (v8525 - v8527)
  t203 = (v7945 * v8529)
  t204 = (v8518 - v8527)
  t205 = (v8541 - v8537)
  t206 = (v8557 + v8549)
  t207 = (v8527 + v8537)
  t208 = (v8529 - v8537)
  t209 = (v8622 - v8624)
  t210 = (v8648 - v8640)
  t211 = (v8658 + v8650)
  t212 = (v8674 - v8640)
  t213 = (v8696 - v8640)
  t214 = (v8724 + v8722)
  t215 = (v8740 - v8640)
  t216 = (v8776 + v8774)
  t217 = (v8640 + v3039)
  t218 = (v8818 + v8810)
  t219 = (v8855 * v8863)
  t220 = (v8869 * v8863)
  t221 = (v8875 + v8871)
  t222 = (v8897 + v8889)
  t223 = (v8919 + v8911)
  t224 = (v8941 + v8933)
  t225 = (v8963 + v8955)
  t226 = (v8985 + v8977)
  t227 = (v8999 + v3104)
  t228 = (v9049 + v7625)
  t229 = (v9065 + v9057)
  t230 = extract<63:56>(v2048)
  t231 = extract<55:48>(v2048)
  t232 = extract<47:40>(v2048)
  t233 = extract<39:32>(v2048)
  t234 = extract<31:24>(v2048)
  t235 = extract<23:16>(v2048)
  t236 = extract<15:8>(v2048)
  t237 = extract<63:56>(v2050)
  t238 = extract<55:48>(v2050)
  t239 = extract<47:40>(v2050)
  t240 = extract<39:32>(v2050)
  t241 = extract<31:24>(v2050)
  t242 = extract<23:16>(v2050)
  t243 = extract<15:8>(v2050)
  t244 = extract<63:56>(v2054)
  t245 = extract<55:48>(v2054)
  t246 = extract<47:40>(v2054)
  t247 = extract<39:32>(v2054)
  t248 = extract<31:24>(v2054)
  t249 = extract<23:16>(v2054)
  t250 = extract<15:8>(v2054)
  t251 = extract<63:56>(v2058)
  t252 = extract<55:48>(v2058)
  t253 = extract<47:40>(v2058)
  t254 = extract<39:32>(v2058)
  t255 = extract<31:24>(v2058)
  t256 = extract<23:16>(v2058)
  t257 = extract<15:8>(v2058)
  t258 = extract<63:56>(v2056)
  t259 = extract<55:48>(v2056)
  t260 = extract<47:40>(v2056)
  t261 = extract<39:32>(v2056)
  t262 = extract<31:24>(v2056)
  t263 = extract<23:16>(v2056)
  t264 = extract<15:8>(v2056)
  t265 = extract<63:56>(v2051)
  t266 = extract<55:48>(v2051)
  t267 = extract<47:40>(v2051)
  t268 = extract<39:32>(v2051)
  t269 = extract<31:24>(v2051)
  t270 = extract<23:16>(v2051)
  t271 = extract<15:8>(v2051)
  t272 = extract<63:56>(v2053)
  t273 = extract<55:48>(v2053)
  t274 = extract<47:40>(v2053)
  t275 = extract<39:32>(v2053)
  t276 = extract<31:24>(v2053)
  t277 = extract<23:16>(v2053)
  t278 = extract<15:8>(v2053)
  t279 = extract<63:56>(v2055)
  t280 = extract<55:48>(v2055)
  t281 = extract<47:40>(v2055)
  t282 = extract<39:32>(v2055)
  t283 = extract<31:24>(v2055)
  t284 = extract<23:16>(v2055)
  t285 = extract<15:8>(v2055)
  t286 = extract<63:56>(v2057)
  t287 = extract<55:48>(v2057)
  t288 = extract<47:40>(v2057)
  t289 = extract<39:32>(v2057)
  t290 = extract<31:24>(v2057)
  t291 = extract<23:16>(v2057)
  t292 = extract<15:8>(v2057)
  t293 = extract<63:56>(v2403)
  t294 = extract<55:48>(v2403)
  t295 = extract<47:40>(v2403)
  t296 = extract<39:32>(v2403)
  t297 = extract<31:24>(v2403)
  t298 = extract<23:16>(v2403)
  t299 = extract<15:8>(v2403)
  t300 = extract<63:56>(v2059)
  t301 = extract<55:48>(v2059)
  t302 = extract<47:40>(v2059)
  t303 = extract<39:32>(v2059)
  t304 = extract<31:24>(v2059)
  t305 = extract<23:16>(v2059)
  t306 = extract<15:8>(v2059)
  t307 = extract<63:56>(v2049)
  t308 = extract<55:48>(v2049)
  t309 = extract<47:40>(v2049)
  t310 = extract<39:32>(v2049)
  t311 = extract<31:24>(v2049)
  t312 = extract<23:16>(v2049)
  t313 = extract<15:8>(v2049)
  t314 = extract<63:56>(v3052)
  t315 = extract<55:48>(v3052)
  t316 = extract<47:40>(v3052)
  t317 = extract<39:32>(v3052)
  t318 = extract<31:24>(v3052)
  t319 = extract<23:16>(v3052)
  t320 = extract<15:8>(v3052)
  t321 = extract<63:56>(v3065)
  t322 = extract<55:48>(v3065)
  t323 = extract<47:40>(v3065)
  t324 = extract<39:32>(v3065)
  t325 = extract<31:24>(v3065)
  t326 = extract<23:16>(v3065)
  t327 = extract<15:8>(v3065)
  t328 = extract<63:56>(v3078)
  t329 = extract<55:48>(v3078)
  t330 = extract<47:40>(v3078)
  t331 = extract<39:32>(v3078)
  t332 = extract<31:24>(v3078)
  t333 = extract<23:16>(v3078)
  t334 = extract<15:8>(v3078)
  t335 = extract<63:56>(v3091)
  t336 = extract<55:48>(v3091)
  t337 = extract<47:40>(v3091)
  t338 = extract<39:32>(v3091)
  t339 = extract<31:24>(v3091)
  t340 = extract<23:16>(v3091)
  t341 = extract<15:8>(v3091)
  t342 = extract<63:56>(v3117)
  t343 = extract<55:48>(v3117)
  t344 = extract<47:40>(v3117)
  t345 = extract<39:32>(v3117)
  t346 = extract<31:24>(v3117)
  t347 = extract<23:16>(v3117)
  t348 = extract<15:8>(v3117)
  t349 = extract<63:56>(v3134)
  t350 = extract<55:48>(v3134)
  t351 = extract<47:40>(v3134)
  t352 = extract<39:32>(v3134)
  t353 = extract<31:24>(v3134)
  t354 = extract<23:16>(v3134)
  t355 = extract<15:8>(v3134)
  t356 = extract<63:56>(v3147)
  t357 = extract<55:48>(v3147)
  t358 = extract<47:40>(v3147)
  t359 = extract<39:32>(v3147)
  t360 = extract<31:24>(v3147)
  t361 = extract<23:16>(v3147)
  t362 = extract<15:8>(v3147)
  t363 = extract<63:56>(v3160)
  t364 = extract<55:48>(v3160)
  t365 = extract<47:40>(v3160)
  t366 = extract<39:32>(v3160)
  t367 = extract<31:24>(v3160)
  t368 = extract<23:16>(v3160)
  t369 = extract<15:8>(v3160)
  t370 = extract<63:56>(v3132)
  t371 = extract<55:48>(v3132)
  t372 = extract<47:40>(v3132)
  t373 = extract<39:32>(v3132)
  t374 = extract<31:24>(v3132)
  t375 = extract<23:16>(v3132)
  t376 = extract<15:8>(v3132)
  t377 = extract<15:0>(v3132)
  t378 = extract<15:8>(v4164)
  t379 = extract<15:0>(v4164)
  t380 = extract<63:56>(v4294)
  t381 = extract<55:48>(v4294)
  t382 = extract<47:40>(v4294)
  t383 = extract<39:32>(v4294)
  t384 = extract<31:24>(v4294)
  t385 = extract<23:16>(v4294)
  t386 = extract<15:8>(v4294)
  t387 = (v4592 - v4599)
  t388 = (extract<31:0>(v4616) & extract<31:0>(v4541))
  t389 = extract<31:24>(v4702)
  t390 = extract<23:16>(v4702)
  t391 = extract<15:8>(v4702)
  t392 = extract<31:0>(v4702)
  t393 = (v4847 - 0x958e7c48)
  t394 = (v4850 + 0x958e7c48)
  t395 = extract<63:56>(v5074)
  t396 = extract<55:48>(v5074)
  t397 = extract<47:40>(v5074)
  t398 = extract<39:32>(v5074)
  t399 = extract<31:24>(v5074)
  t400 = extract<23:16>(v5074)
  t401 = extract<15:8>(v5074)
  t402 = extract<63:56>(v4641)
  t403 = extract<55:48>(v4641)
  t404 = extract<47:40>(v4641)
  t405 = extract<39:32>(v4641)
  t406 = extract<31:24>(v4618)
  t407 = extract<23:16>(v4618)
  t408 = extract<15:8>(v4618)
  t409 = extract<63:56>(v5116)
  t410 = extract<55:48>(v5116)
  t411 = extract<47:40>(v5116)
  t412 = extract<39:32>(v5116)
  t413 = extract<31:24>(v5116)
  t414 = extract<23:16>(v5116)
  t415 = extract<15:8>(v5116)
  t416 = extract<63:56>(v6317)
  t417 = extract<55:48>(v6317)
  t418 = extract<47:40>(v6317)
  t419 = extract<39:32>(v6317)
  t420 = extract<31:24>(v6317)
  t421 = extract<23:16>(v6317)
  t422 = extract<15:8>(v6317)
  t423 = (v6412 - v6419)
  t424 = (extract<31:0>(v6431) & extract<31:0>(v6359))
  t425 = extract<63:56>(v6434)
  t426 = extract<55:48>(v6434)
  t427 = extract<47:40>(v6434)
  t428 = extract<39:32>(v6434)
  t429 = extract<31:24>(v6433)
  t430 = extract<23:16>(v6433)
  t431 = extract<15:8>(v6433)
  t432 = extract<63:56>(v6605)
  t433 = extract<55:48>(v6605)
  t434 = extract<47:40>(v6605)
  t435 = extract<39:32>(v6605)
  t436 = extract<31:24>(v6605)
  t437 = extract<23:16>(v6605)
  t438 = extract<15:8>(v6605)
  t439 = extract<63:56>(v6645)
  t440 = extract<55:48>(v6645)
  t441 = extract<47:40>(v6645)
  t442 = extract<39:32>(v6645)
  t443 = extract<31:24>(v6645)
  t444 = extract<23:16>(v6645)
  t445 = extract<15:8>(v6645)
  t446 = extract<63:56>(v6725)
  t447 = extract<55:48>(v6725)
  t448 = extract<47:40>(v6725)
  t449 = extract<39:32>(v6725)
  t450 = extract<31:24>(v6725)
  t451 = extract<23:16>(v6725)
  t452 = extract<15:8>(v6725)
  t453 = extract<63:56>(v6863)
  t454 = extract<55:48>(v6863)
  t455 = extract<47:40>(v6863)
  t456 = extract<39:32>(v6863)
  t457 = extract<31:24>(v6863)
  t458 = extract<23:16>(v6863)
  t459 = extract<15:8>(v6863)
  t460 = extract<63:56>(v7625)
  t461 = extract<55:48>(v7625)
  t462 = extract<47:40>(v7625)
  t463 = extract<39:32>(v7625)
  t464 = extract<31:24>(v7625)
  t465 = extract<23:16>(v7625)
  t466 = extract<15:8>(v7625)
  t467 = extract<63:56>(v7830)
  t468 = extract<55:48>(v7830)
  t469 = extract<47:40>(v7830)
  t470 = extract<39:32>(v7830)
  t471 = extract<31:24>(v7830)
  t472 = extract<23:16>(v7830)
  t473 = extract<15:8>(v7830)
  t474 = extract<63:56>(v8288)
  t475 = extract<55:48>(v8288)
  t476 = extract<47:40>(v8288)
  t477 = extract<39:32>(v8288)
  t478 = extract<31:24>(v8288)
  t479 = extract<23:16>(v8288)
  t480 = extract<15:8>(v8288)
  t481 = extract<63:56>(v8301)
  t482 = extract<55:48>(v8301)
  t483 = extract<47:40>(v8301)
  t484 = extract<39:32>(v8301)
  t485 = extract<31:24>(v8301)
  t486 = extract<23:16>(v8301)
  t487 = extract<15:8>(v8301)
  t488 = extract<63:56>(v8045)
  t489 = extract<55:48>(v8045)
  t490 = extract<47:40>(v8045)
  t491 = extract<39:32>(v8045)
  t492 = extract<31:24>(v8045)
  t493 = extract<23:16>(v8045)
  t494 = extract<15:8>(v8045)
  t495 = extract<63:56>(v8146)
  t496 = extract<55:48>(v8146)
  t497 = extract<47:40>(v8146)
  t498 = extract<39:32>(v8146)
  t499 = extract<31:24>(v8146)
  t500 = extract<23:16>(v8146)
  t501 = extract<15:8>(v8146)
  t502 = extract<63:56>(v8252)
  t503 = extract<55:48>(v8252)
  t504 = extract<47:40>(v8252)
  t505 = extract<39:32>(v8252)
  t506 = extract<31:24>(v8252)
  t507 = extract<23:16>(v8252)
  t508 = extract<15:8>(v8252)
  t509 = ((((v8284 == 0) ? 0x1 : 0x0) | 0x1) & 0xe9)
  t510 = zext<?>(v8374)
  t511 = extract<63:56>(v8462)
  t512 = extract<55:48>(v8462)
  t513 = extract<47:40>(v8462)
  t514 = extract<39:32>(v8462)
  t515 = extract<31:24>(v8462)
  t516 = extract<23:16>(v8462)
  t517 = extract<15:8>(v8462)
  t518 = extract<63:56>(v8497)
  t519 = extract<55:48>(v8497)
  t520 = extract<47:40>(v8497)
  t521 = extract<39:32>(v8497)
  t522 = extract<31:24>(v8497)
  t523 = extract<23:16>(v8497)
  t524 = extract<15:8>(v8497)
  t525 = extract<63:56>(v8603)
  t526 = extract<55:48>(v8603)
  t527 = extract<47:40>(v8603)
  t528 = extract<39:32>(v8603)
  t529 = extract<31:24>(v8603)
  t530 = extract<23:16>(v8603)
  t531 = extract<15:8>(v8603)
  t532 = extract<63:56>(v8834)
  t533 = extract<55:48>(v8834)
  t534 = extract<47:40>(v8834)
  t535 = extract<39:32>(v8834)
  t536 = extract<31:24>(v8834)
  t537 = extract<23:16>(v8834)
  t538 = extract<15:8>(v8834)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141204cb5: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141958d03: mov rbp, rsp
    rbp = v2770;

    // 0x141958d0d: mov r13, qword ptr [r12 + 0xa8]
    r13 = v2315;

    // 0x141958d15: mov rdi, qword ptr [r12 + 0x198]
    rdi = v2731;

    // 0x141958d2a: mov r8, rax
    r8 = v2798;

    // 0x141958d9b: mov rdx, r12
    rdx = v2673;

    // 0x141958da5: mov r12, r15
    r12 = v2924;

    // 0x141958dab: mov rcx, r12
    rcx = v2941;

    // 0x141958dc9: imul rcx, rsi
    rcx = v2972;

    // 0x141958dcd: mov r10, rsi
    r10 = v2922;

    // 0x141958de4: mov r9, rax
    r9 = v3018;

    // 0x141958dee: mov rsi, qword ptr [rdx]
    rsi = v2710;

    // 0x141958df8: mov rsi, qword ptr [rdx + 8]
    rsi = v2048;

    // 0x141958e03: mov rsi, qword ptr [rdx + 0x30]
    rsi = v2050;

    // 0x141958e0e: mov rsi, qword ptr [rdx + 0x50]
    rsi = v2054;

    // 0x141958e19: mov rax, qword ptr [rdx + 0x88]
    rax = v2058;

    // 0x141958e24: mov rsi, qword ptr [rdx + 0xc0]
    rsi = v2390;

    // 0x141958e32: mov rsi, qword ptr [rdx + 0xe8]
    rsi = v2051;

    // 0x141958e40: mov r14, qword ptr [rdx + 0xf0]
    r14 = v2406;

    // 0x141958e47: mov r8, qword ptr [rdx + 0x100]
    r8 = v2055;

    // 0x141958e4e: mov rsi, qword ptr [rdx + 0x120]
    rsi = v2057;

    // 0x141958e5c: mov rsi, qword ptr [rdx + 0x150]
    rsi = v2403;

    // 0x141958e6a: mov rsi, qword ptr [rdx + 0x170]
    rsi = v2049;

    // 0x141958e90: mov rdx, r12
    rdx = v2941;

    // 0x141958ea3: imul rsi, r10
    rsi = v3216;

    // 0x141958ebc: mov r9, r13
    r9 = v2792;

    // 0x141958ecc: mov rdx, rdi
    rdx = v2794;

    // 0x141958f25: mov rdx, r14
    rdx = v3130;

    // 0x141958f28: mov rbx, r14
    rbx = v3130;

    // 0x141958f2b: xor rbx, r11
    rbx = v3360;

    // 0x141958f32: mov rcx, rbx
    rcx = v3373;

    // 0x141958f39: mov rsi, rbx
    rsi = v3373;

    // 0x141958f50: mov rax, r14
    rax = v3130;

    // 0x141958f53: xor rax, rbx
    rax = v3409;

    // 0x141958f5a: mov rcx, rax
    rcx = v3420;

    // 0x141958f61: mov r14, rax
    r14 = v3420;

    // 0x141958f79: mov rax, r14
    rax = v3460;

    // 0x141958f86: mov rbx, rdx
    rbx = v3362;

    // 0x141958f8d: xor rbx, r11
    rbx = v3473;

    // 0x141958f94: mov rcx, rbx
    rcx = v3495;

    // 0x141958f9b: mov r14, rbx
    r14 = v3495;

    // 0x141958fd5: add r15, rdi
    r15 = v2924;

    // 0x141958fda: or r11, rcx
    r11 = v3526;

    // 0x141958feb: xor rdx, r11
    rdx = v3599;

    // 0x141958ff2: mov rcx, rdx
    rcx = v3608;

    // 0x141958ff9: mov r14, rdx
    r14 = v3608;

    // 0x141959024: mov rax, rcx
    rax = v3669;

    // 0x14195902e: sub r8, rdi
    r8 = v3689;

    // 0x14195903e: imul r10, rax
    r10 = v3352;

    // 0x141959045: mov r8, qword ptr [rbp - 0x28]
    r8 = v2854;

    // 0x14195904d: mov rdi, qword ptr [rcx + r15]
    rdi = v3132;

    // 0x14195905b: mov rdx, qword ptr [rbp - 0x50]
    rdx = v2794;

    // 0x141959062: mov rcx, r12
    rcx = v2941;

    // 0x141959068: mov r10, rax
    r10 = v3739;

    // 0x141959080: mov rax, rcx
    rax = v3771;

    // 0x141959083: mov rcx, qword ptr [rbp - 0x18]
    rcx = v2922;

    // 0x141959087: imul rax, rcx
    rax = v3790;

    // 0x1419590b0: mov r14, r12
    r14 = v2941;

    // 0x1419590b6: mov r10, rax
    r10 = v3848;

    // 0x1419590cd: mov rax, r14
    rax = v3880;

    // 0x1419590d0: imul rax, rcx
    rax = v3888;

    // 0x1419590d4: mov rsi, rcx
    rsi = v3792;

    // 0x1419590ff: mov rcx, r12
    rcx = v2941;

    // 0x141959105: mov r10, rax
    r10 = v3946;

    // 0x14195911d: mov rax, rcx
    rax = v3978;

    // 0x141959120: imul rax, rsi
    rax = v3997;

    // 0x141959124: mov r11, rsi
    r11 = v3894;

    // 0x141959159: mov r10, rdx
    r10 = v3737;

    // 0x14195916c: mov rbx, qword ptr [rbp - 0x10]
    rbx = v2886;

    // 0x141959174: mov rcx, r12
    rcx = v2941;

    // 0x14195917a: sub rcx, rdx
    rcx = v4099;

    // 0x14195918d: add rax, rdx
    rax = v4125;

    // 0x141959194: add rax, rsi
    rax = v4133;

    // 0x1419591a4: mov r8, r10
    r8 = v4071;

    // 0x1419591a7: mov r10, qword ptr [rbp - 0xb0]
    r10 = v3132;

    // 0x1419591ae: mov rdx, r10
    rdx = v4164;

    // 0x1419591b1: sub rdx, r13
    rdx = t1;

    // 0x1419591b4: sub rdx, rcx
    rdx = t2;

    // 0x1419591c1: add rsi, rdx
    rsi = t3;

    // 0x1419591c7: mov r9, r13
    r9 = v2792;

    // 0x1419591db: add rdx, rsi
    rdx = v4206;

    // 0x1419591f9: mov r13, r8
    r13 = v4162;

    // 0x1419591fc: mov rcx, r12
    rcx = v2941;

    // 0x14195920f: imul rdx, r11
    rdx = v4262;

    // 0x141959216: mov r15, r9
    r15 = v4202;

    // 0x141959226: mov rsi, rdi
    rsi = v3733;

    // 0x141959229: xor rdi, rdx
    rdi = t4;

    // 0x14195922c: imul rdi, rdx
    rdi = t5;

    // 0x141959230: mov rcx, rdi
    rcx = v4303;

    // 0x141959233: shr rcx, 0x3c
    rcx = t6;

    // 0x141959237: mov r8, rdi
    r8 = v4303;

    // 0x14195923a: shr r8, 0x20
    r8 = t7;

    // 0x14195923e: shr r8, cl
    r8 = t8;

    // 0x141959250: xor r8, rdi
    r8 = t9;

    // 0x141959253: imul r8, rdx
    r8 = t10;

    // 0x141959261: mov rdi, rsi
    rdi = v4294;

    // 0x141959264: mov r10, rsi
    r10 = v4294;

    // 0x141959267: xor rdi, rdx
    rdi = t11;

    // 0x14195926a: imul rdi, rdx
    rdi = t12;

    // 0x14195926e: mov rcx, rdi
    rcx = v4363;

    // 0x141959271: shr rcx, 0x3c
    rcx = t13;

    // 0x141959275: mov rax, rdi
    rax = v4363;

    // 0x141959278: shr rax, 0x20
    rax = t14;

    // 0x14195927c: shr rax, cl
    rax = t15;

    // 0x14195927f: xor rax, rdi
    rax = t16;

    // 0x141959282: imul rax, rdx
    rax = t17;

    // 0x141959286: xor rax, r8
    rax = t18;

    // 0x141959293: mov rdi, rsi
    rdi = v4294;

    // 0x14195929d: xor rdi, rdx
    rdi = t19;

    // 0x1419592a0: imul rdi, rdx
    rdi = t20;

    // 0x1419592a4: mov rcx, rdi
    rcx = v4432;

    // 0x1419592a7: shr rcx, 0x3c
    rcx = t21;

    // 0x1419592ab: mov rbx, rdi
    rbx = v4432;

    // 0x1419592ae: shr rbx, 0x20
    rbx = t22;

    // 0x1419592b2: shr rbx, cl
    rbx = t23;

    // 0x1419592bf: xor rcx, rax
    rcx = t24;

    // 0x1419592c2: xor rbx, rdi
    rbx = t25;

    // 0x1419592c5: imul rbx, rdx
    rbx = t26;

    // 0x1419592c9: xor rbx, r8
    rbx = t27;

    // 0x1419592d6: xor rax, rbx
    rax = t28;

    // 0x1419592f3: mov rdx, qword ptr [rbp - 0x38]
    rdx = v3362;

    // 0x141959300: or rax, rcx
    rax = t29;

    // 0x141959303: sete bl
    rbx = t30;

    // 0x141959310: xor r10, r11
    r10 = t31;

    // 0x141959313: imul r10, r11
    r10 = t32;

    // 0x141959317: mov rcx, r10
    rcx = v4552;

    // 0x14195931a: shr rcx, 0x3c
    rcx = t33;

    // 0x14195931e: mov rax, r10
    rax = v4552;

    // 0x141959321: shr rax, 0x20
    rax = t34;

    // 0x141959325: shr rax, cl
    rax = t35;

    // 0x141959328: xor rax, r10
    rax = t36;

    // 0x14195932b: imul rax, r11
    rax = t37;

    // 0x14195932f: xor rax, r8
    rax = t38;

    // 0x141959341: sete dl
    rdx = t39;

    // 0x141959344: and edx, ebx
    rdx = t40;

    // 0x141959346: or edx, r9d
    rdx = t40;

    // 0x141959349: mov r11, qword ptr [rbp - 0x88]
    r11 = v3323;

    // 0x141959354: imul rax, rdx
    rax = t41;

    // 0x141959358: mov r8, rdx
    r8 = v4626;

    // 0x14195935e: sub rsi, rax
    rsi = t42;

    // 0x14195936b: add rdi, rax
    rdi = t43;

    // 0x14195936e: mov r9, qword ptr [rbp - 0x18]
    r9 = v2922;

    // 0x141959372: imul rsi, r9
    rsi = v4651;

    // 0x141959376: add rdi, rsi
    rdi = t44;

    // 0x141959383: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v3132;

    // 0x14195938d: mov rax, r11
    rax = v4633;

    // 0x141959390: mov rdx, qword ptr [rbp - 0x90]
    rdx = v3276;

    // 0x1419593b7: mov rdi, rdx
    rdi = v4742;

    // 0x1419593c7: imul rcx, r8
    rcx = t45;

    // 0x1419593cb: add rdx, rcx
    rdx = t46;

    // 0x1419593ce: mov rdi, qword ptr [rbp - 0x10]
    rdi = v2886;

    // 0x1419593d9: sub r12, rdx
    r12 = v4780;

    // 0x1419593ec: add rax, rdx
    rax = v4806;

    // 0x1419593ef: mov r10, qword ptr [rbp - 0x28]
    r10 = v2854;

    // 0x1419593f7: add rax, rcx
    rax = v4814;

    // 0x1419593fd: mov r15, r13
    r15 = v4248;

    // 0x141959406: mov edx, esi
    rdx = t47;

    // 0x141959408: sub edx, ecx
    rdx = t48;

    // 0x14195940a: add edx, 0x958e7c48
    rdx = t49;

    // 0x141959413: mov rbx, rdi
    rbx = v4774;

    // 0x14195942b: mov rax, r11
    rax = v4633;

    // 0x141959442: imul rax, r8
    rax = t50;

    // 0x141959446: sub r14, rax
    r14 = t51;

    // 0x141959449: add rax, qword ptr [rbp - 0xf0]
    rax = t52;

    // 0x141959450: imul r14, r9
    r14 = v4923;

    // 0x141959459: mov r13, r11
    r13 = v4633;

    // 0x14195945c: mov r12, r11
    r12 = v4633;

    // 0x141959470: imul r12, r8
    r12 = t53;

    // 0x141959474: mov rdx, qword ptr [rbp - 0x80]
    rdx = v3771;

    // 0x141959478: sub rdx, r12
    rdx = t54;

    // 0x14195947b: add r12, qword ptr [rbp - 0x78]
    r12 = t55;

    // 0x141959490: imul r11, r8
    r11 = t56;

    // 0x141959494: mov rcx, qword ptr [rbp - 0x30]
    rcx = v3978;

    // 0x141959498: sub rcx, r11
    rcx = t57;

    // 0x14195949b: add r11, qword ptr [rbp - 0x68]
    r11 = t58;

    // 0x14195949f: mov r14, r13
    r14 = v4962;

    // 0x1419594b6: mov rax, r9
    rax = v4686;

    // 0x1419594b9: imul rdx, r9
    rdx = v4990;

    // 0x1419594bd: mov r9, rdx
    r9 = v5068;

    // 0x1419594c0: imul rcx, rax
    rcx = v5030;

    // 0x1419594c8: mov rcx, rax
    rcx = v5066;

    // 0x1419594cb: imul r14, r8
    r14 = t59;

    // 0x1419594d3: mov rax, qword ptr [rbp - 0x20]
    rax = v2972;

    // 0x1419594d7: sub rax, r14
    rax = t60;

    // 0x1419594da: imul rax, rcx
    rax = v5108;

    // 0x1419594e2: add r14, qword ptr [rbp - 0x98]
    r14 = t61;

    // 0x1419594f3: mov rdx, r15
    rdx = v4838;

    // 0x14195951a: mov rsi, rdx
    rsi = v5141;

    // 0x14195951d: mov rax, r13
    rax = v4962;

    // 0x14195954d: imul rdx, r8
    rdx = t62;

    // 0x141959551: add rax, rdx
    rax = t63;

    // 0x141959571: imul rdx, qword ptr [rbp - 0x40]
    rdx = v5257;

    // 0x141959580: sub rcx, rax
    rcx = v5277;

    // 0x141959597: add rdi, rax
    rdi = v5307;

    // 0x14195959e: add rdi, rdx
    rdi = v5315;

    // 0x1419595b3: mov rdi, qword ptr [rbp - 0x38]
    rdi = v3362;

    // 0x1419595b7: mov rax, rdi
    rax = v5363;

    // 0x1419595cb: mov rcx, rax
    rcx = v5376;

    // 0x1419595ce: mov rsi, rdx
    rsi = v5377;

    // 0x1419595eb: mov rdi, rdx
    rdi = v5397;

    // 0x1419595ee: add rax, rcx
    rax = v5381;

    // 0x141959628: mov r12, rax
    r12 = v5403;

    // 0x141959634: mov r13, rax
    r13 = v5403;

    // 0x14195964a: mov r10, qword ptr [rbp - 0x30]
    r10 = v5074;

    // 0x14195965d: mov r8, qword ptr [rbp - 0x20]
    r8 = v5116;

    // 0x141959678: mov r8, rax
    r8 = v5403;

    // 0x141959696: mov r8, rax
    r8 = v5403;

    // 0x1419596f2: mov r12, rdi
    r12 = v5438;

    // 0x141959702: mov rdi, qword ptr [rbp - 0x50]
    rdi = v2794;

    // 0x141959750: btr r11, 0x3f
    r11 = v5820;

    // 0x141959758: mov rax, qword ptr [rbp - 0xd8]
    rax = v3078;

    // 0x14195975f: sub rax, r11
    rax = t64;

    // 0x141959766: mov rbx, qword ptr [rbp - 0x10]
    rbx = v2886;

    // 0x14195977b: mov r15, rdi
    r15 = v5834;

    // 0x141959788: sub rcx, rax
    rcx = v6031;

    // 0x141959798: add rax, r11
    rax = v5978;

    // 0x1419597a0: add r12, rax
    r12 = v6057;

    // 0x1419597ad: mov r10, qword ptr [rbp - 0x48]
    r10 = v3091;

    // 0x1419597b1: mov rsi, r10
    rsi = v6079;

    // 0x1419597b4: xor rsi, rdx
    rsi = t65;

    // 0x1419597b7: imul rsi, rdx
    rsi = t66;

    // 0x1419597bb: mov rcx, rsi
    rcx = v6090;

    // 0x1419597be: shr rcx, 0x3c
    rcx = t67;

    // 0x1419597c2: mov rax, rsi
    rax = v6090;

    // 0x1419597c5: shr rax, 0x20
    rax = t68;

    // 0x1419597c9: shr rax, cl
    rax = t69;

    // 0x1419597cc: xor rax, rsi
    rax = t70;

    // 0x1419597d9: mov rdi, r10
    rdi = v6079;

    // 0x1419597dc: xor rdi, rsi
    rdi = t71;

    // 0x1419597df: imul rdi, rsi
    rdi = t72;

    // 0x1419597e3: mov rcx, rdi
    rcx = v6137;

    // 0x1419597e6: shr rcx, 0x3c
    rcx = t73;

    // 0x1419597ea: mov r8, rdi
    r8 = v6137;

    // 0x1419597ed: shr r8, 0x20
    r8 = t74;

    // 0x1419597f1: shr r8, cl
    r8 = t75;

    // 0x1419597f4: imul rax, rdx
    rax = t76;

    // 0x1419597f8: xor r8, rdi
    r8 = t77;

    // 0x1419597fb: imul r8, rsi
    r8 = t78;

    // 0x1419597ff: mov r9, r8
    r9 = v6177;

    // 0x14195980c: mov rsi, r10
    rsi = v6079;

    // 0x14195980f: xor rsi, rdx
    rsi = t79;

    // 0x141959812: imul rsi, rdx
    rsi = t80;

    // 0x141959816: mov rcx, rsi
    rcx = v6194;

    // 0x141959819: shr rcx, 0x3c
    rcx = t81;

    // 0x14195981d: mov rdi, rsi
    rdi = v6194;

    // 0x141959820: shr rdi, 0x20
    rdi = t82;

    // 0x141959824: shr rdi, cl
    rdi = t83;

    // 0x141959827: xor rdi, rsi
    rdi = t84;

    // 0x14195982a: imul rdi, rdx
    rdi = t85;

    // 0x14195982e: xor rdi, rax
    rdi = t86;

    // 0x14195983b: xor rsi, rdi
    rsi = t87;

    // 0x141959848: mov rdi, r10
    rdi = v6079;

    // 0x14195984b: xor rdi, rdx
    rdi = t88;

    // 0x14195984e: imul rdi, rdx
    rdi = t89;

    // 0x141959852: mov rcx, rdi
    rcx = v6261;

    // 0x141959855: shr rcx, 0x3c
    rcx = t90;

    // 0x141959859: mov r8, rdi
    r8 = v6261;

    // 0x14195985c: shr r8, 0x20
    r8 = t91;

    // 0x141959860: shr r8, cl
    r8 = t92;

    // 0x141959863: xor r8, rdi
    r8 = t93;

    // 0x141959866: imul r8, rdx
    r8 = t94;

    // 0x14195986a: xor r8, rax
    r8 = t95;

    // 0x141959877: xor rcx, r8
    rcx = t96;

    // 0x14195987a: xor r9, rax
    r9 = t97;

    // 0x14195988e: add r8, r9
    r8 = t98;

    // 0x141959893: or rcx, rsi
    rcx = t99;

    // 0x141959896: sete dl
    rdx = t100;

    // 0x1419598a3: mov rdi, r10
    rdi = v6079;

    // 0x1419598a6: xor rdi, rsi
    rdi = t101;

    // 0x1419598a9: imul rdi, rsi
    rdi = t102;

    // 0x1419598ad: mov rcx, rdi
    rcx = v6372;

    // 0x1419598b0: shr rcx, 0x3c
    rcx = t103;

    // 0x1419598b4: mov r9, rdi
    r9 = v6372;

    // 0x1419598b7: shr r9, 0x20
    r9 = t104;

    // 0x1419598bb: shr r9, cl
    r9 = t105;

    // 0x1419598be: xor r9, rdi
    r9 = t106;

    // 0x1419598c1: imul r9, rsi
    r9 = t107;

    // 0x1419598c5: xor r9, rax
    r9 = t108;

    // 0x1419598da: sete al
    rax = t109;

    // 0x1419598dd: and eax, edx
    rax = t110;

    // 0x1419598df: mov r11, rax
    r11 = v6434;

    // 0x1419598f0: mov rax, r10
    rax = v6079;

    // 0x1419598f3: xor rax, rsi
    rax = t111;

    // 0x1419598f6: imul rax, rsi
    rax = t112;

    // 0x1419598fa: mov rcx, rax
    rcx = v6465;

    // 0x1419598fd: shr rcx, 0x3c
    rcx = t113;

    // 0x141959901: mov rdx, rax
    rdx = v6465;

    // 0x141959904: shr rdx, 0x20
    rdx = t114;

    // 0x141959908: shr rdx, cl
    rdx = t115;

    // 0x14195990b: xor rdx, rax
    rdx = t116;

    // 0x141959918: mov r9, r10
    r9 = v6079;

    // 0x14195991b: xor r9, rdi
    r9 = t117;

    // 0x14195991e: imul r9, rdi
    r9 = t118;

    // 0x141959922: mov rcx, r9
    rcx = v6512;

    // 0x141959925: shr rcx, 0x3c
    rcx = t119;

    // 0x141959929: mov rax, r9
    rax = v6512;

    // 0x14195992c: shr rax, 0x20
    rax = t120;

    // 0x141959930: shr rax, cl
    rax = t121;

    // 0x141959933: imul rdx, rsi
    rdx = t122;

    // 0x141959937: xor rax, r9
    rax = t123;

    // 0x14195993a: imul rax, rdi
    rax = t124;

    // 0x14195993e: xor rdx, rax
    rdx = t125;

    // 0x14195994b: mov rdi, r10
    rdi = v6079;

    // 0x14195994e: xor rdi, rsi
    rdi = t126;

    // 0x141959951: imul rdi, rsi
    rdi = t127;

    // 0x141959955: mov rcx, rdi
    rcx = v6574;

    // 0x141959958: shr rcx, 0x3c
    rcx = t128;

    // 0x14195995c: mov r9, rdi
    r9 = v6574;

    // 0x14195995f: shr r9, 0x20
    r9 = t129;

    // 0x141959963: shr r9, cl
    r9 = t130;

    // 0x141959970: xor rcx, rdx
    rcx = t131;

    // 0x141959973: mov r13, rcx
    r13 = v6605;

    // 0x14195997a: xor r9, rdi
    r9 = t132;

    // 0x14195997d: imul r9, rsi
    r9 = t133;

    // 0x141959981: xor r9, rax
    r9 = t134;

    // 0x14195998e: xor rcx, r9
    rcx = t135;

    // 0x141959991: mov r9, rcx
    r9 = v6645;

    // 0x1419599a5: mov rsi, r10
    rsi = v6079;

    // 0x1419599a8: xor rsi, rdx
    rsi = t136;

    // 0x1419599ab: imul rsi, rdx
    rsi = t137;

    // 0x1419599af: mov rcx, rsi
    rcx = v6676;

    // 0x1419599b2: shr rcx, 0x3c
    rcx = t138;

    // 0x1419599b6: mov rdi, rsi
    rdi = v6676;

    // 0x1419599b9: shr rdi, 0x20
    rdi = t139;

    // 0x1419599bd: shr rdi, cl
    rdi = t140;

    // 0x1419599c0: xor rdi, rsi
    rdi = t141;

    // 0x1419599c3: imul rdi, rdx
    rdi = t142;

    // 0x1419599c7: xor rdi, rax
    rdi = t143;

    // 0x1419599d4: xor rcx, rdi
    rcx = t144;

    // 0x1419599d7: mov rsi, rcx
    rsi = v6725;

    // 0x1419599de: imul r8, r11
    r8 = t145;

    // 0x1419599e7: mov r14, r15
    r14 = v6021;

    // 0x1419599f4: sub rdx, r8
    rdx = t146;

    // 0x141959a02: mov rcx, r9
    rcx = v6652;

    // 0x141959a05: or rcx, r13
    rcx = t147;

    // 0x141959a0b: or rcx, rsi
    rcx = t148;

    // 0x141959a0e: sete r9b
    r9 = t149;

    // 0x141959a1c: mov rdi, r10
    rdi = v6079;

    // 0x141959a1f: xor rdi, rsi
    rdi = t150;

    // 0x141959a22: imul rdi, rsi
    rdi = t151;

    // 0x141959a26: mov rcx, rdi
    rcx = v6823;

    // 0x141959a29: shr rcx, 0x3c
    rcx = t152;

    // 0x141959a2d: mov r10, rdi
    r10 = v6823;

    // 0x141959a30: shr r10, 0x20
    r10 = t153;

    // 0x141959a34: shr r10, cl
    r10 = t154;

    // 0x141959a37: xor r10, rdi
    r10 = t155;

    // 0x141959a3a: imul r10, rsi
    r10 = t156;

    // 0x141959a3e: xor r10, rax
    r10 = t157;

    // 0x141959a48: add rdx, r8
    rdx = v6745;

    // 0x141959a4b: mov rax, r10
    rax = v6863;

    // 0x141959a4e: sub rax, rdx
    rax = t158;

    // 0x141959a5b: add r10, rax
    r10 = t159;

    // 0x141959a5e: mov rax, rbx
    rax = v6006;

    // 0x141959a68: mov r8, qword ptr [rbp - 0x58]
    r8 = v4641;

    // 0x141959a77: add r10, rdx
    r10 = v6881;

    // 0x141959a84: mov r11, qword ptr [rbp - 0x38]
    r11 = v3362;

    // 0x141959a88: mov rsi, r11
    rsi = v6963;

    // 0x141959a8b: xor rsi, rdx
    rsi = v6961;

    // 0x141959a92: mov rcx, rsi
    rcx = v6974;

    // 0x141959a99: mov r13, rsi
    r13 = v6974;

    // 0x141959aad: sub r15, r10
    r15 = t160;

    // 0x141959abe: sub rax, r10
    rax = t161;

    // 0x141959ac1: sub rax, r15
    rax = v7019;

    // 0x141959ad5: mov rsi, r11
    rsi = v6963;

    // 0x141959ad8: xor rsi, rdx
    rsi = v7046;

    // 0x141959adf: mov rcx, rsi
    rcx = v7057;

    // 0x141959ae6: mov rdi, rsi
    rdi = v7057;

    // 0x141959b11: mov rdi, r11
    rdi = v6963;

    // 0x141959b14: xor rdi, rsi
    rdi = v7113;

    // 0x141959b1b: mov rcx, rdi
    rcx = v7124;

    // 0x141959b22: mov r9, rdi
    r9 = v7124;

    // 0x141959b46: mov r8, qword ptr [rbp - 0x28]
    r8 = v2854;

    // 0x141959b69: mov rdi, r11
    rdi = v6963;

    // 0x141959b6c: xor rdi, rsi
    rdi = v7217;

    // 0x141959b73: mov rcx, rdi
    rcx = v7228;

    // 0x141959b7a: mov r9, rdi
    r9 = v7228;

    // 0x141959b81: shr r9, cl
    r9 = v7243;

    // 0x141959b8e: mov r14, qword ptr [rbp - 0x18]
    r14 = v5327;

    // 0x141959bbe: mov r9, rsi
    r9 = v7313;

    // 0x141959bcb: mov rsi, r11
    rsi = v6963;

    // 0x141959bce: xor rsi, rdx
    rsi = v7322;

    // 0x141959bd5: mov rcx, rsi
    rcx = v7333;

    // 0x141959bdc: mov rdi, rsi
    rdi = v7333;

    // 0x141959bf4: mov rcx, rdi
    rcx = v7373;

    // 0x141959bf7: sub rcx, r10
    rcx = t162;

    // 0x141959bfa: sub rcx, r15
    rcx = v7393;

    // 0x141959bfd: sub rcx, rax
    rcx = v7401;

    // 0x141959c0a: add rdx, rcx
    rdx = t163;

    // 0x141959c17: mov rdi, r11
    rdi = v6963;

    // 0x141959c1a: xor rdi, rsi
    rdi = v7427;

    // 0x141959c21: mov rcx, rdi
    rcx = v7438;

    // 0x141959c28: mov rbx, rdi
    rbx = v7438;

    // 0x141959c32: mov r14, qword ptr [rbp - 0x40]
    r14 = v3669;

    // 0x141959c52: mov r8, r9
    r8 = v7320;

    // 0x141959c59: mov rcx, rbx
    rcx = v7487;

    // 0x141959c5c: sub rcx, r10
    rcx = t164;

    // 0x141959c5f: sub rcx, r15
    rcx = v7524;

    // 0x141959c62: sub rcx, rax
    rcx = v7532;

    // 0x141959c65: sub rcx, rdx
    rcx = v7540;

    // 0x141959c72: add rsi, rcx
    rsi = t165;

    // 0x141959c75: add r10, qword ptr [rbp - 0xe0]
    r10 = t166;

    // 0x141959c7c: add r10, r15
    r10 = v7566;

    // 0x141959c7f: add r10, rax
    r10 = v7574;

    // 0x141959c82: add r10, rdx
    r10 = v7582;

    // 0x141959c89: mov r15, r14
    r15 = v7469;

    // 0x141959c9a: add r10, rax
    r10 = t167;

    // 0x141959c9d: add r10, rsi
    r10 = v7617;

    // 0x141959ca4: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v3134;

    // 0x141959cab: mov rdi, qword ptr [rbp - 0xb8]
    rdi = v3052;

    // 0x141959cb2: sub rdi, rcx
    rdi = t168;

    // 0x141959cb5: mov rax, qword ptr [rbp - 0x20]
    rax = v6434;

    // 0x141959cb9: imul rax, rdi
    rax = t169;

    // 0x141959cbd: lea rdx, [rax + rcx]
    rdx = t170;

    // 0x141959ccb: sub rcx, rdx
    rcx = t171;

    // 0x141959cce: mov rbx, qword ptr [rbp - 0x30]
    rbx = v6770;

    // 0x141959cd6: add rax, rcx
    rax = v7658;

    // 0x141959cd9: sub rdi, rax
    rdi = t172;

    // 0x141959cdc: sub r11, rdx
    r11 = t173;

    // 0x141959cdf: lea rax, [rdx + rcx]
    rax = v7662;

    // 0x141959ce3: sub r11, rcx
    r11 = v7696;

    // 0x141959cf0: sub rcx, rax
    rcx = t174;

    // 0x141959cf3: mov r9, qword ptr [rbp - 0x48]
    r9 = v6911;

    // 0x141959cfb: add rax, rcx
    rax = v7704;

    // 0x141959cfe: sub rdi, rcx
    rdi = v7688;

    // 0x141959d01: sub r11, rcx
    r11 = v7706;

    // 0x141959d04: mov rcx, qword ptr [rbp - 0x58]
    rcx = v6931;

    // 0x141959d0c: add rax, rcx
    rax = v7730;

    // 0x141959d0f: sub r11, rcx
    r11 = v7746;

    // 0x141959d12: sub rdi, rcx
    rdi = v7738;

    // 0x141959d15: mov r14, r8
    r14 = v7509;

    // 0x141959d18: or r14, qword ptr [rbp - 0x10]
    r14 = v7191;

    // 0x141959d24: add rax, r11
    rax = v7760;

    // 0x141959d27: mov rcx, rdi
    rcx = v7776;

    // 0x141959d2a: sub rcx, r11
    rcx = v7816;

    // 0x141959d31: add rcx, rax
    rcx = v7808;

    // 0x141959d45: mov r15, qword ptr [rbp - 0x50]
    r15 = v2794;

    // 0x141959d53: mov rax, qword ptr [rbp - 0x100]
    rax = v3065;

    // 0x141959d5a: sub rax, r10
    rax = t175;

    // 0x141959d67: add rdi, rax
    rdi = t176;

    // 0x141959d77: mov r12, qword ptr [rbp - 0x70]
    r12 = v5978;

    // 0x141959d8b: mov r13, r9
    r13 = v7724;

    // 0x141959d8e: mov r11, r9
    r11 = v7724;

    // 0x141959d91: or r13, rbx
    r13 = v7674;

    // 0x141959d94: mov r8, rbx
    r8 = v7674;

    // 0x141959d9b: mov rsi, qword ptr [rbp - 0x20]
    rsi = v6434;

    // 0x141959d9f: or r13, rsi
    r13 = v7934;

    // 0x141959da2: mov rbx, qword ptr [rbp - 0x58]
    rbx = v6931;

    // 0x141959da6: or r13, rbx
    r13 = v7936;

    // 0x141959da9: mov rdx, r13
    rdx = v7945;

    // 0x141959dac: imul rdx, rdi
    rdx = t177;

    // 0x141959dc0: sub r9, rdx
    r9 = t178;

    // 0x141959dcd: add rax, r9
    rax = t179;

    // 0x141959dd0: sub rdi, rdx
    rdi = t180;

    // 0x141959dd3: add rdx, r10
    rdx = t181;

    // 0x141959dda: sub rdi, rax
    rdi = v7993;

    // 0x141959ddd: add rdx, rax
    rdx = v8001;

    // 0x141959dea: add r9, rdx
    r9 = t182;

    // 0x141959ded: mov r14, qword ptr [rbp - 0x40]
    r14 = v7469;

    // 0x141959df5: add r9, rdi
    r9 = v8031;

    // 0x141959e05: mov rdi, qword ptr [rbp - 0x108]
    rdi = v3117;

    // 0x141959e0c: sub rdi, rax
    rdi = t183;

    // 0x141959e19: add rdx, rdi
    rdx = t184;

    // 0x141959e1c: mov r10, qword ptr [rbp - 0x18]
    r10 = v7320;

    // 0x141959e20: or r10, r14
    r10 = v8039;

    // 0x141959e23: mov rdi, rsi
    rdi = v7934;

    // 0x141959e26: or rdi, r8
    rdi = v8091;

    // 0x141959e29: mov r14, qword ptr [rbp - 0x10]
    r14 = v7191;

    // 0x141959e2d: or rdi, r14
    rdi = v8093;

    // 0x141959e30: or rdi, r10
    rdi = v8102;

    // 0x141959e33: or rdi, r11
    rdi = v8109;

    // 0x141959e36: mov r15, rbx
    r15 = v7943;

    // 0x141959e39: or rdi, rbx
    rdi = v8116;

    // 0x141959e3c: imul rdi, rdx
    rdi = t185;

    // 0x141959e4d: add rsi, rdi
    rsi = t186;

    // 0x141959e50: mov rax, qword ptr [rbp - 0x38]
    rax = v3362;

    // 0x141959e57: lea rdi, [rcx + r12]
    rdi = v7897;

    // 0x141959e5b: sub rax, rcx
    rax = v8156;

    // 0x141959e5e: mov rcx, r10
    rcx = v8084;

    // 0x141959e61: or rcx, r14
    rcx = v8100;

    // 0x141959e64: or rcx, rbx
    rcx = v7943;

    // 0x141959e6b: add rax, rdi
    rax = v8164;

    // 0x141959e7c: or r11, qword ptr [rbp - 0x118]
    r11 = v2824;

    // 0x141959e83: mov r14, qword ptr [rbp - 0x78]
    r14 = v6725;

    // 0x141959e87: or r14, qword ptr [rbp - 0x80]
    r14 = t187;

    // 0x141959e8b: mov r8, qword ptr [rbp - 0xb0]
    r8 = v3132;

    // 0x141959e92: mov rbx, qword ptr [rbp - 0xf8]
    rbx = v4294;

    // 0x141959e99: sub r8, rbx
    r8 = t188;

    // 0x141959e9c: or r11, r10
    r11 = v8213;

    // 0x141959e9f: imul r8, r11
    r8 = v8233;

    // 0x141959ea3: add r8, rbx
    r8 = t189;

    // 0x141959ea6: mov rdi, qword ptr [rbp - 0xd0]
    rdi = v3134;

    // 0x141959ead: sub rdi, rbx
    rdi = t190;

    // 0x141959eb5: or r14, qword ptr [rbp - 0x88]
    r14 = t191;

    // 0x141959ebc: mov r14, qword ptr [rbp - 0x110]
    r14 = v2673;

    // 0x141959ec3: mov r12, qword ptr [rbp - 0x28]
    r12 = v7625;

    // 0x141959eca: mov r12, qword ptr [rbp - 0xb8]
    r12 = v7830;

    // 0x141959eee: setne al
    rax = t192;

    // 0x141959ef1: or al, cl
    rax = t193;

    // 0x141959ef3: and al, dl
    rax = t194;

    // 0x141959ef5: movzx eax, al
    rax = t195;

    // 0x141959ef8: or eax, r15d
    rax = t195;

    // 0x141959efb: imul rax, rdi
    rax = t196;

    // 0x141959f09: mov rsi, qword ptr [rbp - 0x50]
    rsi = v2794;

    // 0x141959f10: sub rcx, rbx
    rcx = t197;

    // 0x141959f13: sub rcx, rax
    rcx = t198;

    // 0x141959f20: add rdx, rcx
    rdx = t199;

    // 0x141959f23: lea rcx, [rax + rbx]
    rcx = t200;

    // 0x141959f27: sub rdi, rax
    rdi = t201;

    // 0x141959f2a: mov r12, qword ptr [rbp - 0x10]
    r12 = v7191;

    // 0x141959f32: add rcx, rdx
    rcx = v8426;

    // 0x141959f35: sub rdi, rdx
    rdi = v8428;

    // 0x141959f3c: add rdi, rcx
    rdi = v8442;

    // 0x141959f46: mov rax, qword ptr [rbp - 0x120]
    rax = v3147;

    // 0x141959f4d: mov rcx, qword ptr [rbp - 0x38]
    rcx = v3362;

    // 0x141959f51: sub rax, rcx
    rax = v8481;

    // 0x141959f54: imul rax, r11
    rax = v8485;

    // 0x141959f58: add rax, rcx
    rax = v8493;

    // 0x141959f6f: mov rdx, qword ptr [rbp - 0x128]
    rdx = v3160;

    // 0x141959f76: mov rdi, qword ptr [rbp - 0xd8]
    rdi = v3078;

    // 0x141959f7d: sub rdx, rdi
    rdx = t202;

    // 0x141959f80: imul r13, rdx
    r13 = t203;

    // 0x141959f84: sub rax, rdi
    rax = t204;

    // 0x141959f87: sub rax, r13
    rax = t205;

    // 0x141959f94: add rcx, rax
    rcx = t206;

    // 0x141959f9c: lea rax, [rdi + r13]
    rax = t207;

    // 0x141959fa0: sub rdx, r13
    rdx = t208;

    // 0x141959fa3: add rax, rcx
    rax = v8571;

    // 0x141959fa6: sub rdx, rcx
    rdx = v8573;

    // 0x141959fa9: mov r11, qword ptr [rbp - 0x40]
    r11 = v7469;

    // 0x141959fb1: add rdx, rax
    rdx = v8581;

    // 0x141959fc5: mov rcx, qword ptr [rbp - 0x98]
    rcx = v6317;

    // 0x141959fcc: sub rax, rcx
    rax = t209;

    // 0x141959fcf: mov r8, qword ptr [rbp - 0x30]
    r8 = v6770;

    // 0x141959fd7: add rax, rcx
    rax = v8624;

    // 0x141959fda: mov rdx, qword ptr [rbp - 0x90]
    rdx = v6863;

    // 0x141959fe1: sub rdx, rax
    rdx = t210;

    // 0x141959fee: add rcx, rdx
    rcx = t211;

    // 0x141959ff1: mov r9, qword ptr [rbp - 0x48]
    r9 = v6911;

    // 0x14195a003: sub rdx, rax
    rdx = t212;

    // 0x14195a006: sub rdx, rcx
    rdx = v8676;

    // 0x14195a00d: mov rsi, qword ptr [rbp - 0x68]
    rsi = v7373;

    // 0x14195a011: sub rsi, rax
    rsi = t213;

    // 0x14195a014: sub rsi, rcx
    rsi = v8698;

    // 0x14195a017: sub rsi, rdx
    rsi = v8706;

    // 0x14195a01a: mov rdi, rsi
    rdi = v8714;

    // 0x14195a027: add rsi, rdi
    rsi = t214;

    // 0x14195a02a: mov r10, qword ptr [rbp - 0x18]
    r10 = v7320;

    // 0x14195a032: mov rdi, qword ptr [rbp - 0xa8]
    rdi = v7487;

    // 0x14195a039: sub rdi, rax
    rdi = t215;

    // 0x14195a03c: sub rdi, rcx
    rdi = v8742;

    // 0x14195a03f: sub rdi, rdx
    rdi = v8750;

    // 0x14195a042: sub rdi, rsi
    rdi = v8758;

    // 0x14195a045: mov rbx, rdi
    rbx = v8766;

    // 0x14195a052: add rdi, rbx
    rdi = t216;

    // 0x14195a055: add rax, qword ptr [rbp - 0xe0]
    rax = t217;

    // 0x14195a05c: add rax, rcx
    rax = v8786;

    // 0x14195a05f: add rax, rdx
    rax = v8794;

    // 0x14195a062: add rax, rsi
    rax = v8802;

    // 0x14195a06f: add rcx, rax
    rcx = t218;

    // 0x14195a076: mov rbx, r11
    rbx = v8597;

    // 0x14195a079: add rcx, rdi
    rcx = v8820;

    // 0x14195a094: mov rax, qword ptr [rbp - 0x20]
    rax = v6434;

    // 0x14195a098: imul r11, rax
    r11 = t219;

    // 0x14195a0a6: imul rcx, rax
    rcx = t220;

    // 0x14195a0b4: add rax, rcx
    rax = t221;

    // 0x14195a0bb: sub rcx, rax
    rcx = v8871;

    // 0x14195a0c8: add rdx, rcx
    rdx = t222;

    // 0x14195a0cf: sub rcx, rdx
    rcx = v8889;

    // 0x14195a0dc: add rsi, rcx
    rsi = t223;

    // 0x14195a0e3: sub rcx, rsi
    rcx = v8911;

    // 0x14195a0f0: add rdi, rcx
    rdi = t224;

    // 0x14195a0f7: sub rcx, rdi
    rcx = v8933;

    // 0x14195a104: add r9, rcx
    r9 = t225;

    // 0x14195a10b: sub rcx, r9
    rcx = v8955;

    // 0x14195a118: add r10, rcx
    r10 = t226;

    // 0x14195a11f: mov rcx, r11
    rcx = v8865;

    // 0x14195a122: add rcx, qword ptr [rbp - 0xc0]
    rcx = t227;

    // 0x14195a129: add rcx, rax
    rcx = v9001;

    // 0x14195a12c: add rcx, rdx
    rcx = v9009;

    // 0x14195a12f: add rcx, rsi
    rcx = v9017;

    // 0x14195a132: add rcx, rdi
    rcx = v9025;

    // 0x14195a135: add rcx, r9
    rcx = v9033;

    // 0x14195a138: add rcx, r10
    rcx = v9041;

    // 0x14195a13b: add rcx, qword ptr [rbp - 0x28]
    rcx = t228;

    // 0x14195a149: add rax, rcx
    rax = t229;

    // 0x14195a14c: mov r12, r14
    r12 = v8286;

    // 0x14195a156: pop rbp
    rbp = v2057;

    // 0x1403ab9cc: mov rsp, r12
    rsp = v9075;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v8301;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v8045;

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
    r9 = v8146;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v8194;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v8252;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v8462;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v8497;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v8603;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1403ab9dc: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t230;
    *(uint8_t*)0x7fff001fee4e = t231;
    *(uint8_t*)0x7fff001fee4d = t232;
    *(uint8_t*)0x7fff001fee4c = t233;
    *(uint8_t*)0x7fff001fee4b = t234;
    *(uint8_t*)0x7fff001fee4a = t235;
    *(uint8_t*)0x7fff001fee49 = t236;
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
    *(uint8_t*)0x7fff001fee77 = t237;
    *(uint8_t*)0x7fff001fee76 = t238;
    *(uint8_t*)0x7fff001fee75 = t239;
    *(uint8_t*)0x7fff001fee74 = t240;
    *(uint8_t*)0x7fff001fee73 = t241;
    *(uint8_t*)0x7fff001fee72 = t242;
    *(uint8_t*)0x7fff001fee71 = t243;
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
    *(uint8_t*)0x7fff001fee97 = t244;
    *(uint8_t*)0x7fff001fee96 = t245;
    *(uint8_t*)0x7fff001fee95 = t246;
    *(uint8_t*)0x7fff001fee94 = t247;
    *(uint8_t*)0x7fff001fee93 = t248;
    *(uint8_t*)0x7fff001fee92 = t249;
    *(uint8_t*)0x7fff001fee91 = t250;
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
    *(uint8_t*)0x7fff001feecf = t251;
    *(uint8_t*)0x7fff001feece = t252;
    *(uint8_t*)0x7fff001feecd = t253;
    *(uint8_t*)0x7fff001feecc = t254;
    *(uint8_t*)0x7fff001feecb = t255;
    *(uint8_t*)0x7fff001feeca = t256;
    *(uint8_t*)0x7fff001feec9 = t257;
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
    *(uint8_t*)0x7fff001fee27 = t258;
    *(uint8_t*)0x7fff001fee26 = t259;
    *(uint8_t*)0x7fff001fee25 = t260;
    *(uint8_t*)0x7fff001fee24 = t261;
    *(uint8_t*)0x7fff001fee23 = t262;
    *(uint8_t*)0x7fff001fee22 = t263;
    *(uint8_t*)0x7fff001fee21 = t264;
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
    *(uint8_t*)0x7fff001fef2f = t265;
    *(uint8_t*)0x7fff001fef2e = t266;
    *(uint8_t*)0x7fff001fef2d = t267;
    *(uint8_t*)0x7fff001fef2c = t268;
    *(uint8_t*)0x7fff001fef2b = t269;
    *(uint8_t*)0x7fff001fef2a = t270;
    *(uint8_t*)0x7fff001fef29 = t271;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t272;
    *(uint8_t*)0x7fff001fef3e = t273;
    *(uint8_t*)0x7fff001fef3d = t274;
    *(uint8_t*)0x7fff001fef3c = t275;
    *(uint8_t*)0x7fff001fef3b = t276;
    *(uint8_t*)0x7fff001fef3a = t277;
    *(uint8_t*)0x7fff001fef39 = t278;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t279;
    *(uint8_t*)0x7fff001fef46 = t280;
    *(uint8_t*)0x7fff001fef45 = t281;
    *(uint8_t*)0x7fff001fef44 = t282;
    *(uint8_t*)0x7fff001fef43 = t283;
    *(uint8_t*)0x7fff001fef42 = t284;
    *(uint8_t*)0x7fff001fef41 = t285;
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
    *(uint8_t*)0x7fff001fef67 = t286;
    *(uint8_t*)0x7fff001fef66 = t287;
    *(uint8_t*)0x7fff001fef65 = t288;
    *(uint8_t*)0x7fff001fef64 = t289;
    *(uint8_t*)0x7fff001fef63 = t290;
    *(uint8_t*)0x7fff001fef62 = t291;
    *(uint8_t*)0x7fff001fef61 = t292;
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
    *(uint8_t*)0x7fff001fef97 = t293;
    *(uint8_t*)0x7fff001fef96 = t294;
    *(uint8_t*)0x7fff001fef95 = t295;
    *(uint8_t*)0x7fff001fef94 = t296;
    *(uint8_t*)0x7fff001fef93 = t297;
    *(uint8_t*)0x7fff001fef92 = t298;
    *(uint8_t*)0x7fff001fef91 = t299;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t300;
    *(uint8_t*)0x7fff001fef9e = t301;
    *(uint8_t*)0x7fff001fef9d = t302;
    *(uint8_t*)0x7fff001fef9c = t303;
    *(uint8_t*)0x7fff001fef9b = t304;
    *(uint8_t*)0x7fff001fef9a = t305;
    *(uint8_t*)0x7fff001fef99 = t306;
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
    *(uint8_t*)0x7fff001fefb7 = t307;
    *(uint8_t*)0x7fff001fefb6 = t308;
    *(uint8_t*)0x7fff001fefb5 = t309;
    *(uint8_t*)0x7fff001fefb4 = t310;
    *(uint8_t*)0x7fff001fefb3 = t311;
    *(uint8_t*)0x7fff001fefb2 = t312;
    *(uint8_t*)0x7fff001fefb1 = t313;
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

    // 0x1403b756d: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141204cc6: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141204cd7: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141958d02: push rbp
    *(uint8_t*)0x7fff001fee37 = t286;
    *(uint8_t*)0x7fff001fee36 = t287;
    *(uint8_t*)0x7fff001fee35 = t288;
    *(uint8_t*)0x7fff001fee34 = t289;
    *(uint8_t*)0x7fff001fee33 = t290;
    *(uint8_t*)0x7fff001fee32 = t291;
    *(uint8_t*)0x7fff001fee31 = t292;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141958d39: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x868f62513fe9b353;

    // 0x141958d3f: mov qword ptr [rbp - 0x118], rdx
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v2824;

    // 0x141958d52: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x868f62513fe9b354;

    // 0x141958d58: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v2854;

    // 0x141958d71: cmp rdi, rax
    *(bytes<0>*)<sym> = 0xd75d20d538a707aa;

    // 0x141958d78: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v2886;

    // 0x141958d86: cmp rdi, rax
    *(bytes<0>*)<sym> = 0xd75d20d538a707a9;

    // 0x141958d8c: mov byte ptr [rbp - 1], al
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x141958d9e: mov qword ptr [rbp - 0x110], r12
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x7f;
    *(uint8_t*)0x7fff001fed24 = 0xff;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x1f;
    *(uint8_t*)0x7fff001fed21 = 0xee;
    *(uint64_t*)0x7fff001fed20 = v2673;

    // 0x141958dae: mov qword ptr [rbp - 0xa0], r8
    *(uint8_t*)0x7fff001fed97 = 0xf3;
    *(uint8_t*)0x7fff001fed96 = 0x4a;
    *(uint8_t*)0x7fff001fed95 = 0x4b;
    *(uint8_t*)0x7fff001fed94 = 0x1d;
    *(uint8_t*)0x7fff001fed93 = 0x27;
    *(uint8_t*)0x7fff001fed92 = 0x43;
    *(uint8_t*)0x7fff001fed91 = 0x59;
    *(uint64_t*)0x7fff001fed90 = v2805;

    // 0x141958dc5: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v2972;

    // 0x141958dd0: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v2922;

    // 0x141958de7: mov qword ptr [rbp - 0x98], rax
    *(uint64_t*)0x7fff001fed98 = v3018;

    // 0x141958df1: mov qword ptr [rbp - 0xe0], rsi
    *(uint8_t*)0x7fff001fed57 = 0x6b;
    *(uint8_t*)0x7fff001fed56 = 0x80;
    *(uint8_t*)0x7fff001fed55 = 0xe7;
    *(uint8_t*)0x7fff001fed54 = 0xa6;
    *(uint8_t*)0x7fff001fed53 = 0x1b;
    *(uint8_t*)0x7fff001fed52 = 0x59;
    *(uint8_t*)0x7fff001fed51 = 0x6e;
    *(uint64_t*)0x7fff001fed50 = v3039;

    // 0x141958dfc: mov qword ptr [rbp - 0xb8], rsi
    *(uint8_t*)0x7fff001fed7f = t314;
    *(uint8_t*)0x7fff001fed7e = t315;
    *(uint8_t*)0x7fff001fed7d = t316;
    *(uint8_t*)0x7fff001fed7c = t317;
    *(uint8_t*)0x7fff001fed7b = t318;
    *(uint8_t*)0x7fff001fed7a = t319;
    *(uint8_t*)0x7fff001fed79 = t320;
    *(uint64_t*)0x7fff001fed78 = v3052;

    // 0x141958e07: mov qword ptr [rbp - 0x100], rsi
    *(uint8_t*)0x7fff001fed37 = t321;
    *(uint8_t*)0x7fff001fed36 = t322;
    *(uint8_t*)0x7fff001fed35 = t323;
    *(uint8_t*)0x7fff001fed34 = t324;
    *(uint8_t*)0x7fff001fed33 = t325;
    *(uint8_t*)0x7fff001fed32 = t326;
    *(uint8_t*)0x7fff001fed31 = t327;
    *(uint64_t*)0x7fff001fed30 = v3065;

    // 0x141958e12: mov qword ptr [rbp - 0xd8], rsi
    *(uint8_t*)0x7fff001fed5f = t328;
    *(uint8_t*)0x7fff001fed5e = t329;
    *(uint8_t*)0x7fff001fed5d = t330;
    *(uint8_t*)0x7fff001fed5c = t331;
    *(uint8_t*)0x7fff001fed5b = t332;
    *(uint8_t*)0x7fff001fed5a = t333;
    *(uint8_t*)0x7fff001fed59 = t334;
    *(uint64_t*)0x7fff001fed58 = v3078;

    // 0x141958e20: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t335;
    *(uint8_t*)0x7fff001fedee = t336;
    *(uint8_t*)0x7fff001feded = t337;
    *(uint8_t*)0x7fff001fedec = t338;
    *(uint8_t*)0x7fff001fedeb = t339;
    *(uint8_t*)0x7fff001fedea = t340;
    *(uint8_t*)0x7fff001fede9 = t341;
    *(uint64_t*)0x7fff001fede8 = v3091;

    // 0x141958e2b: mov qword ptr [rbp - 0xc0], rsi
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x1;
    *(uint8_t*)0x7fff001fed73 = 0x40;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x3d;
    *(uint64_t*)0x7fff001fed70 = v3104;

    // 0x141958e39: mov qword ptr [rbp - 0x108], rsi
    *(uint8_t*)0x7fff001fed2f = t342;
    *(uint8_t*)0x7fff001fed2e = t343;
    *(uint8_t*)0x7fff001fed2d = t344;
    *(uint8_t*)0x7fff001fed2c = t345;
    *(uint8_t*)0x7fff001fed2b = t346;
    *(uint8_t*)0x7fff001fed2a = t347;
    *(uint8_t*)0x7fff001fed29 = t348;
    *(uint64_t*)0x7fff001fed28 = v3117;

    // 0x141958e55: mov qword ptr [rbp - 0xd0], rsi
    *(uint8_t*)0x7fff001fed67 = t349;
    *(uint8_t*)0x7fff001fed66 = t350;
    *(uint8_t*)0x7fff001fed65 = t351;
    *(uint8_t*)0x7fff001fed64 = t352;
    *(uint8_t*)0x7fff001fed63 = t353;
    *(uint8_t*)0x7fff001fed62 = t354;
    *(uint8_t*)0x7fff001fed61 = t355;
    *(uint64_t*)0x7fff001fed60 = v3134;

    // 0x141958e63: mov qword ptr [rbp - 0x120], rsi
    *(uint8_t*)0x7fff001fed17 = t356;
    *(uint8_t*)0x7fff001fed16 = t357;
    *(uint8_t*)0x7fff001fed15 = t358;
    *(uint8_t*)0x7fff001fed14 = t359;
    *(uint8_t*)0x7fff001fed13 = t360;
    *(uint8_t*)0x7fff001fed12 = t361;
    *(uint8_t*)0x7fff001fed11 = t362;
    *(uint64_t*)0x7fff001fed10 = v3147;

    // 0x141958e71: mov qword ptr [rbp - 0x128], rsi
    *(uint8_t*)0x7fff001fed0f = t363;
    *(uint8_t*)0x7fff001fed0e = t364;
    *(uint8_t*)0x7fff001fed0d = t365;
    *(uint8_t*)0x7fff001fed0c = t366;
    *(uint8_t*)0x7fff001fed0b = t367;
    *(uint8_t*)0x7fff001fed0a = t368;
    *(uint8_t*)0x7fff001fed09 = t369;
    *(uint64_t*)0x7fff001fed08 = v3160;

    // 0x141958e78: mov qword ptr [rcx + r9], r8
    *(uint8_t*)0x7fff001fece7 = t370;
    *(uint8_t*)0x7fff001fece6 = t371;
    *(uint8_t*)0x7fff001fece5 = t372;
    *(uint8_t*)0x7fff001fece4 = t373;
    *(uint8_t*)0x7fff001fece3 = t374;
    *(uint8_t*)0x7fff001fece2 = t375;
    *(uint8_t*)0x7fff001fece1 = t376;
    *(uint64_t*)0x7fff001fece0 = v3132;

    // 0x141958e7c: mov qword ptr [rbp - 0xb0], r8
    *(uint8_t*)0x7fff001fed87 = t370;
    *(uint8_t*)0x7fff001fed86 = t371;
    *(uint8_t*)0x7fff001fed85 = t372;
    *(uint8_t*)0x7fff001fed84 = t373;
    *(uint8_t*)0x7fff001fed83 = t374;
    *(uint8_t*)0x7fff001fed82 = t375;
    *(uint8_t*)0x7fff001fed81 = t376;
    *(uint64_t*)0x7fff001fed80 = v3132;

    // 0x141958eb7: mov word ptr [rdx + rcx], r8w
    *(uint8_t*)0x7fff001fece1 = t376;
    *(uint16_t*)0x7fff001fece0 = t377;

    // 0x141958ecf: mov qword ptr [rbp - 0x50], rdi
    *(uint8_t*)0x7fff001fede7 = 0x49;
    *(uint8_t*)0x7fff001fede6 = 0x80;
    *(uint8_t*)0x7fff001fede5 = 0xd8;
    *(uint8_t*)0x7fff001fede4 = 0x5f;
    *(uint8_t*)0x7fff001fede3 = 0xdd;
    *(uint8_t*)0x7fff001fede2 = 0xe3;
    *(uint8_t*)0x7fff001fede1 = 0x1a;
    *(uint64_t*)0x7fff001fede0 = v2794;

    // 0x141958ed6: mov qword ptr [rbp - 0x90], rax
    *(uint64_t*)0x7fff001feda0 = v3276;

    // 0x141958f04: mov qword ptr [rbp - 0x88], rcx
    *(uint64_t*)0x7fff001feda8 = v3323;

    // 0x141958f89: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v3362;

    // 0x141958fbc: mov qword ptr [rbp - 0xa8], rax
    *(uint64_t*)0x7fff001fed88 = v3471;

    // 0x141959017: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141959027: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v3669;

    // 0x14195906b: mov qword ptr [rbp - 0x70], rax
    *(uint64_t*)0x7fff001fedc0 = v3739;

    // 0x14195907c: mov qword ptr [rbp - 0x80], rcx
    *(uint64_t*)0x7fff001fedb0 = v3771;

    // 0x14195909b: mov qword ptr [rbp - 0x78], rsi
    *(uint64_t*)0x7fff001fedb8 = v3808;

    // 0x1419590b9: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = 0x2d;
    *(uint8_t*)0x7fff001fed4e = 0xa0;
    *(uint8_t*)0x7fff001fed4d = 0xd0;
    *(uint8_t*)0x7fff001fed4c = 0xbd;
    *(uint8_t*)0x7fff001fed4b = 0xcf;
    *(uint8_t*)0x7fff001fed4a = 0x46;
    *(uint8_t*)0x7fff001fed49 = 0xfd;
    *(uint64_t*)0x7fff001fed48 = v3848;

    // 0x1419590e7: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = 0x5b;
    *(uint8_t*)0x7fff001fed46 = 0xd7;
    *(uint8_t*)0x7fff001fed45 = 0xe1;
    *(uint8_t*)0x7fff001fed44 = 0xbb;
    *(uint8_t*)0x7fff001fed43 = 0x16;
    *(uint8_t*)0x7fff001fed42 = 0x49;
    *(uint8_t*)0x7fff001fed41 = 0x8d;
    *(uint64_t*)0x7fff001fed40 = v3906;

    // 0x141959108: mov qword ptr [rbp - 0x60], rax
    *(uint64_t*)0x7fff001fedd0 = v3946;

    // 0x141959119: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v3978;

    // 0x141959137: mov qword ptr [rbp - 0x68], rcx
    *(uint64_t*)0x7fff001fedc8 = v4015;

    // 0x1419591e8: mov qword ptr [rcx + rax], rdx
    *(uint8_t*)0x7fff001ff027 = 0x0;
    *(uint8_t*)0x7fff001ff026 = 0x0;
    *(uint8_t*)0x7fff001ff025 = 0x7f;
    *(uint8_t*)0x7fff001ff024 = 0xff;
    *(uint8_t*)0x7fff001ff023 = 0x0;
    *(uint8_t*)0x7fff001ff022 = 0x1f;
    *(uint8_t*)0x7fff001ff021 = 0xf0;
    *(uint64_t*)0x7fff001ff020 = v4218;

    // 0x14195924b: mov word ptr [rcx + rax], r10w
    *(uint8_t*)0x7fff001fece1 = t378;
    *(uint16_t*)0x7fff001fece0 = t379;

    // 0x141959296: mov qword ptr [rbp - 0xf8], rsi
    *(uint8_t*)0x7fff001fed3f = t380;
    *(uint8_t*)0x7fff001fed3e = t381;
    *(uint8_t*)0x7fff001fed3d = t382;
    *(uint8_t*)0x7fff001fed3c = t383;
    *(uint8_t*)0x7fff001fed3b = t384;
    *(uint8_t*)0x7fff001fed3a = t385;
    *(uint8_t*)0x7fff001fed39 = t386;
    *(uint64_t*)0x7fff001fed38 = v4294;

    // 0x14195933e: cmp rax, rcx
    *(bytes<0>*)<sym> = t387;

    // 0x141959344: and edx, ebx
    *(bytes<0>*)<sym> = t388;

    // 0x141959361: mov qword ptr [rbp - 0xc8], r15
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x7f;
    *(uint8_t*)0x7fff001fed6c = 0xff;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x1f;
    *(uint8_t*)0x7fff001fed69 = 0xf0;
    *(uint64_t*)0x7fff001fed68 = v4282;

    // 0x14195938a: mov dword ptr [rax + rdi], esi
    *(uint8_t*)0x7fff001fece3 = t389;
    *(uint8_t*)0x7fff001fece2 = t390;
    *(uint8_t*)0x7fff001fece1 = t391;
    *(uint32_t*)0x7fff001fece0 = t392;

    // 0x141959406: mov edx, esi
    *(bytes<0>*)<sym> = t392;

    // 0x141959408: sub edx, ecx
    *(bytes<0>*)<sym> = t393;

    // 0x14195940a: add edx, 0x958e7c48
    *(bytes<0>*)<sym> = t394;

    // 0x141959428: mov dword ptr [rdx + rax], ecx
    *(uint8_t*)0x7fff001ff02b = 0x0;
    *(uint8_t*)0x7fff001ff02a = 0x0;
    *(uint8_t*)0x7fff001ff029 = 0x0;
    *(uint8_t*)0x7fff001ff028 = 0x0;
    *(uint32_t*)0x7fff001ff028 = 0x0;

    // 0x1419594c4: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t395;
    *(uint8_t*)0x7fff001fee06 = t396;
    *(uint8_t*)0x7fff001fee05 = t397;
    *(uint8_t*)0x7fff001fee04 = t398;
    *(uint8_t*)0x7fff001fee03 = t399;
    *(uint8_t*)0x7fff001fee02 = t400;
    *(uint8_t*)0x7fff001fee01 = t401;
    *(uint64_t*)0x7fff001fee00 = v5074;

    // 0x1419594cf: mov qword ptr [rbp - 0x58], r8
    *(uint8_t*)0x7fff001feddf = t402;
    *(uint8_t*)0x7fff001fedde = t403;
    *(uint8_t*)0x7fff001feddd = t404;
    *(uint8_t*)0x7fff001feddc = t405;
    *(uint8_t*)0x7fff001feddb = t406;
    *(uint8_t*)0x7fff001fedda = t407;
    *(uint8_t*)0x7fff001fedd9 = t408;
    *(uint64_t*)0x7fff001fedd8 = v4641;

    // 0x1419594de: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t409;
    *(uint8_t*)0x7fff001fee16 = t410;
    *(uint8_t*)0x7fff001fee15 = t411;
    *(uint8_t*)0x7fff001fee14 = t412;
    *(uint8_t*)0x7fff001fee13 = t413;
    *(uint8_t*)0x7fff001fee12 = t414;
    *(uint8_t*)0x7fff001fee11 = t415;
    *(uint64_t*)0x7fff001fee10 = v5116;

    // 0x1419595a1: mov qword ptr [rbp - 0x18], rdi
    *(uint64_t*)0x7fff001fee18 = v5327;

    // 0x1419595f4: movups xmmword ptr [r9 + r12], xmm0
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint8_t*)0x7fff001fece8 = 0x0;
    *(uint128_t*)0x7fff001fece0 = 0x0;

    // 0x141959644: cmp esi, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14195964e: mov word ptr [r10 + r11], bx
    *(uint16_t*)0x7fff001fece0 = 0x72ea;

    // 0x141959653: cmp r9d, r8d
    *(bytes<0>*)<sym> = 0x1976c2;

    // 0x141959661: mov qword ptr [r8 + r14], r15
    *(uint8_t*)0x7fff001fece7 = 0xd4;
    *(uint8_t*)0x7fff001fece6 = 0x27;
    *(uint8_t*)0x7fff001fece5 = 0x68;
    *(uint8_t*)0x7fff001fece4 = 0x55;
    *(uint8_t*)0x7fff001fece3 = 0x96;
    *(uint8_t*)0x7fff001fece2 = 0x72;
    *(uint8_t*)0x7fff001fece1 = 0x95;
    *(uint64_t*)0x7fff001fece0 = v5160;

    // 0x1419596b0: test r13d, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1419596c4: cmp r11d, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1419596ce: cmp r12d, ecx
    *(bytes<0>*)<sym> = 0x1f308d;

    // 0x14195971d: cmp r9d, ebx
    *(bytes<0>*)<sym> = 0xffe8d347;

    // 0x141959725: cmp esi, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141959736: test r13d, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141959762: mov qword ptr [rbp - 0x70], r11
    *(uint8_t*)0x7fff001fedc7 = 0xdc;
    *(uint8_t*)0x7fff001fedc6 = 0xb2;
    *(uint8_t*)0x7fff001fedc5 = 0xe7;
    *(uint8_t*)0x7fff001fedc4 = 0xe6;
    *(uint8_t*)0x7fff001fedc3 = 0x11;
    *(uint8_t*)0x7fff001fedc2 = 0xb9;
    *(uint8_t*)0x7fff001fedc1 = 0x76;
    *(uint64_t*)0x7fff001fedc0 = v5978;

    // 0x14195987d: mov qword ptr [rbp - 0x98], r9
    *(uint8_t*)0x7fff001fed9f = t416;
    *(uint8_t*)0x7fff001fed9e = t417;
    *(uint8_t*)0x7fff001fed9d = t418;
    *(uint8_t*)0x7fff001fed9c = t419;
    *(uint8_t*)0x7fff001fed9b = t420;
    *(uint8_t*)0x7fff001fed9a = t421;
    *(uint8_t*)0x7fff001fed99 = t422;
    *(uint64_t*)0x7fff001fed98 = v6317;

    // 0x1419598d2: cmp r9, rax
    *(bytes<0>*)<sym> = t423;

    // 0x1419598dd: and eax, edx
    *(bytes<0>*)<sym> = t424;

    // 0x1419598e2: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t425;
    *(uint8_t*)0x7fff001fee16 = t426;
    *(uint8_t*)0x7fff001fee15 = t427;
    *(uint8_t*)0x7fff001fee14 = t428;
    *(uint8_t*)0x7fff001fee13 = t429;
    *(uint8_t*)0x7fff001fee12 = t430;
    *(uint8_t*)0x7fff001fee11 = t431;
    *(uint64_t*)0x7fff001fee10 = v6434;

    // 0x141959976: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t432;
    *(uint8_t*)0x7fff001fedb6 = t433;
    *(uint8_t*)0x7fff001fedb5 = t434;
    *(uint8_t*)0x7fff001fedb4 = t435;
    *(uint8_t*)0x7fff001fedb3 = t436;
    *(uint8_t*)0x7fff001fedb2 = t437;
    *(uint8_t*)0x7fff001fedb1 = t438;
    *(uint64_t*)0x7fff001fedb0 = v6605;

    // 0x141959994: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = t439;
    *(uint8_t*)0x7fff001fedae = t440;
    *(uint8_t*)0x7fff001fedad = t441;
    *(uint8_t*)0x7fff001fedac = t442;
    *(uint8_t*)0x7fff001fedab = t443;
    *(uint8_t*)0x7fff001fedaa = t444;
    *(uint8_t*)0x7fff001feda9 = t445;
    *(uint64_t*)0x7fff001feda8 = v6645;

    // 0x1419599da: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = t446;
    *(uint8_t*)0x7fff001fedbe = t447;
    *(uint8_t*)0x7fff001fedbd = t448;
    *(uint8_t*)0x7fff001fedbc = t449;
    *(uint8_t*)0x7fff001fedbb = t450;
    *(uint8_t*)0x7fff001fedba = t451;
    *(uint8_t*)0x7fff001fedb9 = t452;
    *(uint64_t*)0x7fff001fedb8 = v6725;

    // 0x1419599fa: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v6770;

    // 0x141959a41: mov qword ptr [rbp - 0x90], r10
    *(uint8_t*)0x7fff001feda7 = t453;
    *(uint8_t*)0x7fff001feda6 = t454;
    *(uint8_t*)0x7fff001feda5 = t455;
    *(uint8_t*)0x7fff001feda4 = t456;
    *(uint8_t*)0x7fff001feda3 = t457;
    *(uint8_t*)0x7fff001feda2 = t458;
    *(uint8_t*)0x7fff001feda1 = t459;
    *(uint64_t*)0x7fff001feda0 = v6863;

    // 0x141959a64: mov qword ptr [rbp - 0x48], r9
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v6911;

    // 0x141959a6f: mov qword ptr [rbp - 0x58], r8
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v6931;

    // 0x141959b51: mov qword ptr [rbp - 0x10], rsi
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v7191;

    // 0x141959b92: mov qword ptr [rcx + r14], r12
    *(uint8_t*)0x7fff001ff00f = 0xdc;
    *(uint8_t*)0x7fff001ff00e = 0xb2;
    *(uint8_t*)0x7fff001ff00d = 0xe7;
    *(uint8_t*)0x7fff001ff00c = 0xe6;
    *(uint8_t*)0x7fff001ff00b = 0x11;
    *(uint8_t*)0x7fff001ff00a = 0xb9;
    *(uint8_t*)0x7fff001ff009 = 0x76;
    *(uint64_t*)0x7fff001ff008 = v6069;

    // 0x141959bad: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x9208703b3eb4312a;

    // 0x141959bf0: mov qword ptr [rbp - 0x68], rdi
    *(uint8_t*)0x7fff001fedcf = 0x13;
    *(uint8_t*)0x7fff001fedce = 0xad;
    *(uint8_t*)0x7fff001fedcd = 0x20;
    *(uint8_t*)0x7fff001fedcc = 0x40;
    *(uint8_t*)0x7fff001fedcb = 0x45;
    *(uint8_t*)0x7fff001fedca = 0xec;
    *(uint8_t*)0x7fff001fedc9 = 0xcf;
    *(uint64_t*)0x7fff001fedc8 = v7373;

    // 0x141959c47: mov qword ptr [rbp - 0xa8], rbx
    *(uint8_t*)0x7fff001fed8f = 0x1e;
    *(uint8_t*)0x7fff001fed8e = 0xfd;
    *(uint8_t*)0x7fff001fed8d = 0x10;
    *(uint8_t*)0x7fff001fed8c = 0x63;
    *(uint8_t*)0x7fff001fed8b = 0x12;
    *(uint8_t*)0x7fff001fed8a = 0x7a;
    *(uint8_t*)0x7fff001fed89 = 0x4a;
    *(uint64_t*)0x7fff001fed88 = v7487;

    // 0x141959c55: mov qword ptr [rbp - 0x18], r9
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v7320;

    // 0x141959c8c: mov qword ptr [rbp - 0x40], r14
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v7469;

    // 0x141959ca0: mov qword ptr [rbp - 0x28], r10
    *(uint8_t*)0x7fff001fee0f = t460;
    *(uint8_t*)0x7fff001fee0e = t461;
    *(uint8_t*)0x7fff001fee0d = t462;
    *(uint8_t*)0x7fff001fee0c = t463;
    *(uint8_t*)0x7fff001fee0b = t464;
    *(uint8_t*)0x7fff001fee0a = t465;
    *(uint8_t*)0x7fff001fee09 = t466;
    *(uint64_t*)0x7fff001fee08 = v7625;

    // 0x141959d20: mov qword ptr [rbp - 0x60], r14
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v7786;

    // 0x141959d34: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = t467;
    *(uint8_t*)0x7fff001fed7e = t468;
    *(uint8_t*)0x7fff001fed7d = t469;
    *(uint8_t*)0x7fff001fed7c = t470;
    *(uint8_t*)0x7fff001fed7b = t471;
    *(uint8_t*)0x7fff001fed7a = t472;
    *(uint8_t*)0x7fff001fed79 = t473;
    *(uint64_t*)0x7fff001fed78 = v7830;

    // 0x141959ec7: mov qword ptr [r14], r12
    *(uint8_t*)0x7fff001fee47 = t474;
    *(uint8_t*)0x7fff001fee46 = t475;
    *(uint8_t*)0x7fff001fee45 = t476;
    *(uint8_t*)0x7fff001fee44 = t477;
    *(uint8_t*)0x7fff001fee43 = t478;
    *(uint8_t*)0x7fff001fee42 = t479;
    *(uint8_t*)0x7fff001fee41 = t480;
    *(uint64_t*)0x7fff001fee40 = v8288;

    // 0x141959ed1: mov qword ptr [r14 + 8], r12
    *(uint8_t*)0x7fff001fee4f = t481;
    *(uint8_t*)0x7fff001fee4e = t482;
    *(uint8_t*)0x7fff001fee4d = t483;
    *(uint8_t*)0x7fff001fee4c = t484;
    *(uint8_t*)0x7fff001fee4b = t485;
    *(uint8_t*)0x7fff001fee4a = t486;
    *(uint8_t*)0x7fff001fee49 = t487;
    *(uint64_t*)0x7fff001fee48 = v8301;

    // 0x141959ed5: mov qword ptr [r14 + 0x30], r9
    *(uint8_t*)0x7fff001fee77 = t488;
    *(uint8_t*)0x7fff001fee76 = t489;
    *(uint8_t*)0x7fff001fee75 = t490;
    *(uint8_t*)0x7fff001fee74 = t491;
    *(uint8_t*)0x7fff001fee73 = t492;
    *(uint8_t*)0x7fff001fee72 = t493;
    *(uint8_t*)0x7fff001fee71 = t494;
    *(uint64_t*)0x7fff001fee70 = v8045;

    // 0x141959ed9: mov qword ptr [r14 + 0xe8], rsi
    *(uint8_t*)0x7fff001fef2f = t495;
    *(uint8_t*)0x7fff001fef2e = t496;
    *(uint8_t*)0x7fff001fef2d = t497;
    *(uint8_t*)0x7fff001fef2c = t498;
    *(uint8_t*)0x7fff001fef2b = t499;
    *(uint8_t*)0x7fff001fef2a = t500;
    *(uint8_t*)0x7fff001fef29 = t501;
    *(uint64_t*)0x7fff001fef28 = v8146;

    // 0x141959ee0: mov qword ptr [r14 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = 0xdc;
    *(uint8_t*)0x7fff001fef36 = 0xb2;
    *(uint8_t*)0x7fff001fef35 = 0xe7;
    *(uint8_t*)0x7fff001fef34 = 0xe6;
    *(uint8_t*)0x7fff001fef33 = 0x11;
    *(uint8_t*)0x7fff001fef32 = 0xb9;
    *(uint8_t*)0x7fff001fef31 = 0x76;
    *(uint64_t*)0x7fff001fef30 = v8194;

    // 0x141959ee7: mov qword ptr [r14 + 0x100], r8
    *(uint8_t*)0x7fff001fef47 = t502;
    *(uint8_t*)0x7fff001fef46 = t503;
    *(uint8_t*)0x7fff001fef45 = t504;
    *(uint8_t*)0x7fff001fef44 = t505;
    *(uint8_t*)0x7fff001fef43 = t506;
    *(uint8_t*)0x7fff001fef42 = t507;
    *(uint8_t*)0x7fff001fef41 = t508;
    *(uint64_t*)0x7fff001fef40 = v8252;

    // 0x141959ef5: movzx eax, al
    *(bytes<0>*)<sym> = t509;
    *(bytes<0>*)<sym> = t510;

    // 0x141959f3f: mov qword ptr [r14 + 0x120], rdi
    *(uint8_t*)0x7fff001fef67 = t511;
    *(uint8_t*)0x7fff001fef66 = t512;
    *(uint8_t*)0x7fff001fef65 = t513;
    *(uint8_t*)0x7fff001fef64 = t514;
    *(uint8_t*)0x7fff001fef63 = t515;
    *(uint8_t*)0x7fff001fef62 = t516;
    *(uint8_t*)0x7fff001fef61 = t517;
    *(uint64_t*)0x7fff001fef60 = v8462;

    // 0x141959f5b: mov qword ptr [r14 + 0x150], rax
    *(uint8_t*)0x7fff001fef97 = t518;
    *(uint8_t*)0x7fff001fef96 = t519;
    *(uint8_t*)0x7fff001fef95 = t520;
    *(uint8_t*)0x7fff001fef94 = t521;
    *(uint8_t*)0x7fff001fef93 = t522;
    *(uint8_t*)0x7fff001fef92 = t523;
    *(uint8_t*)0x7fff001fef91 = t524;
    *(uint64_t*)0x7fff001fef90 = v8497;

    // 0x141959fb4: mov qword ptr [r14 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = t525;
    *(uint8_t*)0x7fff001fefb6 = t526;
    *(uint8_t*)0x7fff001fefb5 = t527;
    *(uint8_t*)0x7fff001fefb4 = t528;
    *(uint8_t*)0x7fff001fefb3 = t529;
    *(uint8_t*)0x7fff001fefb2 = t530;
    *(uint8_t*)0x7fff001fefb1 = t531;
    *(uint64_t*)0x7fff001fefb0 = v8603;

    // 0x14195a07c: mov qword ptr [r14 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t532;
    *(uint8_t*)0x7fff001fefde = t533;
    *(uint8_t*)0x7fff001fefdd = t534;
    *(uint8_t*)0x7fff001fefdc = t535;
    *(uint8_t*)0x7fff001fefdb = t536;
    *(uint8_t*)0x7fff001fefda = t537;
    *(uint8_t*)0x7fff001fefd9 = t538;
    *(uint64_t*)0x7fff001fefd8 = v8834;

    // 0x1403ab9cf: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3a;
    *(uint8_t*)0x7fff001fee39 = 0xb9;
    *(uint64_t*)0x7fff001fee38 = 0x1403ab9d4;

    // 0x1403ab9dc: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3a;
    *(uint8_t*)0x7fff001feff9 = 0xb9;
    *(uint64_t*)0x7fff001feff8 = 0x1403ab9e0;

    // 0xdcb2e7e611b98bea: add byte ptr [rax], al
    *(uint8_t*)0xdcb2e7e611b976c2 = 0xea;
```
