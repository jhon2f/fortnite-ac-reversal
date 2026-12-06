# Devirtualized pseudocode — chain driver_1403ec53b

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403ec53b` |
| seed | `0x44a705565c8c947b` |
| insns_emulated | `3848` |
| expected_insns | `1212` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd259e4` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1166 |
| raw mem_writes | 6411 |
| stmts after lifting | 2587 |
| constant-only writes before fold | 1503 |
| constant-only writes after fold  | 1503 |
| byte-stores coalesced | 132 |
| stmts killed by DCE | 864 |
| CSE duplicate RHS avoided | 60 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.53 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd259e6
```

## CSE common sub-expressions

```
    t1 = concat(extract<63:8>(v2053), 0x1)
    t2 = (v4969 - v4941)
    t3 = (v6325 ^ v6321)
    t4 = (v6327 * v6321)
    t5 = (v6338 >> 0x3c)
    t6 = (v6347 >> 0x20)
    t7 = (v6349 >> (zext<64>(extract<7:0>(v6340)) & 0x3f))
    t8 = (v6365 ^ v6363)
    t9 = (v6369 * v6363)
   t10 = (v6380 >> 0x3c)
   t11 = (v6389 >> 0x20)
   t12 = (v6391 >> (zext<64>(extract<7:0>(v6382)) & 0x3f))
   t13 = (v6356 ^ v6334)
   t14 = (v6405 * v6321)
   t15 = (v6398 ^ v6376)
   t16 = (v6416 * v6363)
   t17 = (v6429 ^ v6427)
   t18 = (v6431 * v6427)
   t19 = (v6442 >> 0x3c)
   t20 = (v6451 >> 0x20)
   t21 = (v6453 >> (zext<64>(extract<7:0>(v6444)) & 0x3f))
   t22 = (v6460 ^ v6438)
   t23 = (v6467 * v6427)
   t24 = (v6474 ^ v6423)
   t25 = (v6487 ^ v6485)
   t26 = (v6489 * v6485)
   t27 = (v6500 >> 0x3c)
   t28 = (v6509 >> 0x20)
   t29 = (v6511 >> (zext<64>(extract<7:0>(v6502)) & 0x3f))
   t30 = (v6525 ^ v6478)
   t31 = (v6518 ^ v6496)
   t32 = (v6534 * v6485)
   t33 = (v6541 ^ v6423)
   t34 = (v6552 ^ v6545)
   t35 = (v6412 ^ v6423)
   t36 = (v6579 + v6561)
   t37 = (v6554 | v6527)
   t38 = concat(0x0, ((v6601 == 1) ? 0x1 : 0x0))
   t39 = (v6607 ^ v6605)
   t40 = (v6611 * v6605)
   t41 = (v6622 >> 0x3c)
   t42 = (v6631 >> 0x20)
   t43 = (v6633 >> (zext<64>(extract<7:0>(v6624)) & 0x3f))
   t44 = (v6640 ^ v6618)
   t45 = (v6647 * v6605)
   t46 = (v6654 ^ v6423)
   t47 = concat(0x0, ((v6680 == 1) ? 0x1 : 0x0))
   t48 = zext<?>(v6739)
   t49 = (v6581 * v6740)
   t50 = (v6793 - v6789)
   t51 = (v6805 + v6789)
   t52 = (v6776 - v6809)
   t53 = (v6825 + v6817)
   t54 = (v6907 - v6841)
   t55 = (v6900 - v6841)
   t56 = (v6923 - v6919)
   t57 = (v6979 + v6931)
   t58 = (v7024 + v6841)
   t59 = (v7034 - v6841)
   t60 = (v7036 - v6919)
   t61 = (v7060 - v7026)
   t62 = (v7052 - v7072)
   t63 = (v7084 + v7076)
   t64 = (v7026 + v5524)
   t65 = (v7094 + v7072)
   t66 = (v7110 + v7102)
   t67 = (v7154 - v7156)
   t68 = (v7166 + v7156)
   t69 = (v7178 - v7170)
   t70 = -(v7170)
   t71 = (v7170 + v7240)
   t72 = (v7244 - v7240)
   t73 = (v7270 + v7252)
   t74 = (v7295 * v7297)
   t75 = (v7313 * v7307)
   t76 = (v7315 + v7299)
   t77 = (v7297 * v7311)
   t78 = (v7307 * v7293)
   t79 = (v7327 + v6609)
   t80 = (v7331 + v7335)
   t81 = (v7351 + v7319)
   t82 = (v7431 * v7438)
   t83 = (v7463 * v7446)
   t84 = (v7465 + v7440)
   t85 = (v7438 * v7461)
   t86 = zext<?>(v7496)
   t87 = zext<?>(v7504)
   t88 = zext<?>(v7545)
   t89 = zext<?>(v7550)
   t90 = zext<?>(v7558)
   t91 = (v7584 >> 0x1b)
   t92 = zext<?>(v7593)
   t93 = zext<?>(v7596)
   t94 = zext<?>(v7604)
   t95 = zext<?>(v7607)
   t96 = concat(0x0, (((~(v7641) & ~(v7645)) == 1) ? 0x1 : 0x0))
   t97 = zext<?>(v7659)
   t98 = zext<?>(v7675)
   t99 = zext<?>(v7684)
  t100 = (v7676 << 0x1b)
  t101 = (v7494 >> 0x36)
  t102 = zext<?>(v7722)
  t103 = concat(0x0, (((~(v7794) & ~(v7798)) == 1) ? 0x1 : 0x0))
  t104 = zext<?>(v7802)
  t105 = zext<?>(v7811)
  t106 = concat(0x0, ((v7832 == 1) ? 0x1 : 0x0))
  t107 = zext<?>(v7836)
  t108 = zext<?>(v7844)
  t109 = zext<?>(v7852)
  t110 = zext<?>(v7861)
  t111 = zext<?>(v7878)
  t112 = (v7699 & v7887)
  t113 = (v7889 + v7477)
  t114 = (v7904 * v7906)
  t115 = (v7908 + v7896)
  t116 = (v7879 << 0x36)
  t117 = (v7912 + v7920)
  t118 = (v7937 + v7469)
  t119 = (v8127 - v8125)
  t120 = concat(extract<63:8>(v7723), 0x1)
  t121 = concat(extract<63:8>(v7723), 0x0)
  t122 = (v8189 + v8125)
  t123 = (v8232 + v8214)
  t124 = (v8214 + v5615)
  t125 = (v8252 + v8224)
  t126 = (v8256 + v8224)
  t127 = (v8280 & v8276)
  t128 = (v8282 + v8282)
  t129 = (v8276 + v8278)
  t130 = (v8297 - v8289)
  t131 = (v8315 & v8317)
  t132 = (v8305 & v8317)
  t133 = (v8307 & v8317)
  t134 = (v8340 >> 0x2a)
  t135 = (v8278 >> 0x29)
  t136 = zext<?>(v8356)
  t137 = concat(0x0, (((~(v8375) & ~(v8379)) == 1) ? 0x1 : 0x0))
  t138 = zext<?>(v8383)
  t139 = zext<?>(v8523)
  t140 = zext<?>(v8543)
  t141 = zext<?>(v8552)
  t142 = (v8553 << 0x2a)
  t143 = (v8561 | v8333)
  t144 = (v8582 - v8568)
  t145 = -(v8568)
  t146 = (v8616 - v8610)
  t147 = (v8632 + v8610)
  t148 = (v8636 + v8568)
  t149 = (v8785 + v6561)
  t150 = (v8787 * v8815)
  t151 = (v8807 + v8817)
  t152 = (v8840 * v8815)
  t153 = (v8848 * v8846)
  t154 = (v8854 + v8850)
  t155 = (v8850 - v8864)
  t156 = (v8876 + v8868)
  t157 = (v8898 + v8890)
  t158 = (v8890 - v8908)
  t159 = (v8920 + v8912)
  t160 = (v8912 - v8930)
  t161 = (v8942 + v8934)
  t162 = (v8842 + v8672)
  t163 = (v8956 + v8864)
  t164 = (v8972 + v8908)
  t165 = (v8980 + v8930)
  t166 = (v9004 + v8996)
  t167 = (v9006 + v7126)
  t168 = (v9188 * v9186)
  t169 = (v9194 >> 0x20)
  t170 = (v9203 >> 0x3c)
  t171 = (v9196 >> (zext<64>(extract<7:0>(v9205)) & 0x3f))
  t172 = (v9212 ^ v9190)
  t173 = (v9221 * v9186)
  t174 = (v9228 ^ v9182)
  t175 = (v9184 << 0x30)
  t176 = (v9239 | v9078)
  t177 = (v9253 * v9232)
  t178 = -(v9255)
  t179 = (v9271 * v9232)
  t180 = (v9277 ^ v9182)
  t181 = (v9279 ^ v9273)
  t182 = (v9293 * v9232)
  t183 = (v9299 - v9295)
  t184 = extract<63:56>(v2048)
  t185 = extract<55:48>(v2048)
  t186 = extract<47:40>(v2048)
  t187 = extract<39:32>(v2048)
  t188 = extract<31:24>(v2048)
  t189 = extract<23:16>(v2048)
  t190 = extract<15:8>(v2048)
  t191 = extract<63:56>(v2050)
  t192 = extract<55:48>(v2050)
  t193 = extract<47:40>(v2050)
  t194 = extract<39:32>(v2050)
  t195 = extract<31:24>(v2050)
  t196 = extract<23:16>(v2050)
  t197 = extract<15:8>(v2050)
  t198 = extract<63:56>(v2054)
  t199 = extract<55:48>(v2054)
  t200 = extract<47:40>(v2054)
  t201 = extract<39:32>(v2054)
  t202 = extract<31:24>(v2054)
  t203 = extract<23:16>(v2054)
  t204 = extract<15:8>(v2054)
  t205 = extract<63:56>(v2058)
  t206 = extract<55:48>(v2058)
  t207 = extract<47:40>(v2058)
  t208 = extract<39:32>(v2058)
  t209 = extract<31:24>(v2058)
  t210 = extract<23:16>(v2058)
  t211 = extract<15:8>(v2058)
  t212 = extract<63:56>(v2056)
  t213 = extract<55:48>(v2056)
  t214 = extract<47:40>(v2056)
  t215 = extract<39:32>(v2056)
  t216 = extract<31:24>(v2056)
  t217 = extract<23:16>(v2056)
  t218 = extract<15:8>(v2056)
  t219 = extract<63:56>(v2051)
  t220 = extract<55:48>(v2051)
  t221 = extract<47:40>(v2051)
  t222 = extract<39:32>(v2051)
  t223 = extract<31:24>(v2051)
  t224 = extract<23:16>(v2051)
  t225 = extract<15:8>(v2051)
  t226 = extract<63:56>(v2053)
  t227 = extract<55:48>(v2053)
  t228 = extract<47:40>(v2053)
  t229 = extract<39:32>(v2053)
  t230 = extract<31:24>(v2053)
  t231 = extract<23:16>(v2053)
  t232 = extract<15:8>(v2053)
  t233 = extract<63:56>(v2055)
  t234 = extract<55:48>(v2055)
  t235 = extract<47:40>(v2055)
  t236 = extract<39:32>(v2055)
  t237 = extract<31:24>(v2055)
  t238 = extract<23:16>(v2055)
  t239 = extract<15:8>(v2055)
  t240 = extract<63:56>(v2057)
  t241 = extract<55:48>(v2057)
  t242 = extract<47:40>(v2057)
  t243 = extract<39:32>(v2057)
  t244 = extract<31:24>(v2057)
  t245 = extract<23:16>(v2057)
  t246 = extract<15:8>(v2057)
  t247 = extract<63:56>(v2403)
  t248 = extract<55:48>(v2403)
  t249 = extract<47:40>(v2403)
  t250 = extract<39:32>(v2403)
  t251 = extract<31:24>(v2403)
  t252 = extract<23:16>(v2403)
  t253 = extract<15:8>(v2403)
  t254 = extract<63:56>(v2059)
  t255 = extract<55:48>(v2059)
  t256 = extract<47:40>(v2059)
  t257 = extract<39:32>(v2059)
  t258 = extract<31:24>(v2059)
  t259 = extract<23:16>(v2059)
  t260 = extract<15:8>(v2059)
  t261 = extract<63:56>(v2049)
  t262 = extract<55:48>(v2049)
  t263 = extract<47:40>(v2049)
  t264 = extract<39:32>(v2049)
  t265 = extract<31:24>(v2049)
  t266 = extract<23:16>(v2049)
  t267 = extract<15:8>(v2049)
  t268 = extract<63:56>(v4486)
  t269 = extract<55:48>(v4486)
  t270 = extract<47:40>(v4486)
  t271 = extract<39:32>(v4486)
  t272 = extract<31:24>(v4486)
  t273 = extract<23:16>(v4486)
  t274 = extract<15:8>(v4486)
  t275 = extract<63:56>(v4969)
  t276 = extract<55:48>(v4969)
  t277 = extract<47:40>(v4969)
  t278 = extract<39:32>(v4969)
  t279 = extract<31:24>(v4969)
  t280 = extract<23:16>(v4969)
  t281 = extract<15:8>(v4969)
  t282 = extract<63:56>(v5537)
  t283 = extract<55:48>(v5537)
  t284 = extract<47:40>(v5537)
  t285 = extract<39:32>(v5537)
  t286 = extract<31:24>(v5537)
  t287 = extract<23:16>(v5537)
  t288 = extract<15:8>(v5537)
  t289 = extract<63:56>(v5550)
  t290 = extract<55:48>(v5550)
  t291 = extract<47:40>(v5550)
  t292 = extract<39:32>(v5550)
  t293 = extract<31:24>(v5550)
  t294 = extract<23:16>(v5550)
  t295 = extract<15:8>(v5550)
  t296 = extract<63:56>(v5563)
  t297 = extract<55:48>(v5563)
  t298 = extract<47:40>(v5563)
  t299 = extract<39:32>(v5563)
  t300 = extract<31:24>(v5563)
  t301 = extract<23:16>(v5563)
  t302 = extract<15:8>(v5563)
  t303 = extract<63:56>(v5576)
  t304 = extract<55:48>(v5576)
  t305 = extract<47:40>(v5576)
  t306 = extract<39:32>(v5576)
  t307 = extract<31:24>(v5576)
  t308 = extract<23:16>(v5576)
  t309 = extract<15:8>(v5576)
  t310 = extract<63:56>(v5589)
  t311 = extract<55:48>(v5589)
  t312 = extract<47:40>(v5589)
  t313 = extract<39:32>(v5589)
  t314 = extract<31:24>(v5589)
  t315 = extract<23:16>(v5589)
  t316 = extract<15:8>(v5589)
  t317 = extract<63:56>(v5602)
  t318 = extract<55:48>(v5602)
  t319 = extract<47:40>(v5602)
  t320 = extract<39:32>(v5602)
  t321 = extract<31:24>(v5602)
  t322 = extract<23:16>(v5602)
  t323 = extract<15:8>(v5602)
  t324 = extract<63:56>(v5615)
  t325 = extract<55:48>(v5615)
  t326 = extract<47:40>(v5615)
  t327 = extract<39:32>(v5615)
  t328 = extract<31:24>(v5615)
  t329 = extract<23:16>(v5615)
  t330 = extract<15:8>(v5615)
  t331 = extract<63:56>(v5628)
  t332 = extract<55:48>(v5628)
  t333 = extract<47:40>(v5628)
  t334 = extract<39:32>(v5628)
  t335 = extract<31:24>(v5628)
  t336 = extract<23:16>(v5628)
  t337 = extract<15:8>(v5628)
  t338 = extract<63:56>(v6561)
  t339 = extract<55:48>(v6561)
  t340 = extract<47:40>(v6561)
  t341 = extract<39:32>(v6561)
  t342 = extract<31:24>(v6561)
  t343 = extract<23:16>(v6561)
  t344 = extract<15:8>(v6561)
  t345 = (v6658 - v6665)
  t346 = (extract<31:0>(v6682) & extract<31:0>(v6603))
  t347 = extract<63:56>(v6740)
  t348 = extract<55:48>(v6740)
  t349 = extract<47:40>(v6740)
  t350 = extract<39:32>(v6740)
  t351 = extract<31:24>(v6739)
  t352 = extract<23:16>(v6739)
  t353 = extract<15:8>(v6739)
  t354 = extract<63:56>(v7126)
  t355 = extract<55:48>(v7126)
  t356 = extract<47:40>(v7126)
  t357 = extract<39:32>(v7126)
  t358 = extract<31:24>(v7126)
  t359 = extract<23:16>(v7126)
  t360 = extract<15:8>(v7126)
  t361 = extract<63:56>(v7274)
  t362 = extract<55:48>(v7274)
  t363 = extract<47:40>(v7274)
  t364 = extract<39:32>(v7274)
  t365 = extract<31:24>(v7274)
  t366 = extract<23:16>(v7274)
  t367 = extract<15:8>(v7274)
  t368 = extract<63:56>(v7446)
  t369 = extract<55:48>(v7446)
  t370 = extract<47:40>(v7446)
  t371 = extract<39:32>(v7446)
  t372 = extract<31:24>(v7446)
  t373 = extract<23:16>(v7446)
  t374 = extract<15:8>(v7446)
  t375 = extract<63:56>(v7477)
  t376 = extract<55:48>(v7477)
  t377 = extract<47:40>(v7477)
  t378 = extract<39:32>(v7477)
  t379 = extract<31:24>(v7477)
  t380 = extract<23:16>(v7477)
  t381 = extract<15:8>(v7477)
  t382 = extract<31:0>(v7494)
  t383 = extract<63:56>(v7530)
  t384 = extract<55:48>(v7530)
  t385 = extract<47:40>(v7530)
  t386 = extract<39:32>(v7530)
  t387 = extract<31:24>(v7530)
  t388 = extract<23:16>(v7530)
  t389 = extract<15:8>(v7530)
  t390 = (v7545 & 0x7ffffff)
  t391 = (v7504 & 0x7ffffff)
  t392 = extract<31:0>(v7586)
  t393 = (v7593 & 0x7ffffff)
  t394 = -(v7558)
  t395 = (v7604 & 0x7ffffff)
  t396 = -(extract<31:0>(v7647))
  t397 = (0x7ffffff & v7675)
  t398 = extract<31:0>(v7713)
  t399 = (v7684 - v7659)
  t400 = (v7607 + extract<31:0>(v7647))
  t401 = -(v7802)
  t402 = (v7811 & 0x7ffffff)
  t403 = (extract<31:0>(v7834) & extract<31:0>(v7647))
  t404 = (v7836 | extract<31:0>(v7800))
  t405 = (v7844 + v7722)
  t406 = (v7861 - v7852)
  t407 = extract<63:56>(v7941)
  t408 = extract<55:48>(v7941)
  t409 = extract<47:40>(v7941)
  t410 = extract<39:32>(v7941)
  t411 = extract<31:24>(v7941)
  t412 = extract<23:16>(v7941)
  t413 = extract<15:8>(v7941)
  t414 = (extract<31:0>(v8349) & 0x20df4)
  t415 = (v8333 - v8326)
  t416 = (extract<31:0>(v8381) | v8356)
  t417 = (v8326 - v8319)
  t418 = extract<63:56>(v8401)
  t419 = extract<55:48>(v8401)
  t420 = extract<47:40>(v8401)
  t421 = extract<39:32>(v8401)
  t422 = extract<31:24>(v8401)
  t423 = extract<23:16>(v8401)
  t424 = extract<15:8>(v8401)
  t425 = extract<63:56>(v8414)
  t426 = extract<55:48>(v8414)
  t427 = extract<47:40>(v8414)
  t428 = extract<39:32>(v8414)
  t429 = extract<31:24>(v8414)
  t430 = extract<23:16>(v8414)
  t431 = extract<15:8>(v8414)
  t432 = extract<63:56>(v7355)
  t433 = extract<55:48>(v7355)
  t434 = extract<47:40>(v7355)
  t435 = extract<39:32>(v7355)
  t436 = extract<31:24>(v7355)
  t437 = extract<23:16>(v7355)
  t438 = extract<15:8>(v7355)
  t439 = extract<63:56>(v8438)
  t440 = extract<55:48>(v8438)
  t441 = extract<47:40>(v8438)
  t442 = extract<39:32>(v8438)
  t443 = extract<31:24>(v8438)
  t444 = extract<23:16>(v8438)
  t445 = extract<15:8>(v8438)
  t446 = extract<63:56>(v8451)
  t447 = extract<55:48>(v8451)
  t448 = extract<47:40>(v8451)
  t449 = extract<39:32>(v8451)
  t450 = extract<31:24>(v8451)
  t451 = extract<23:16>(v8451)
  t452 = extract<15:8>(v8451)
  t453 = extract<63:56>(v8475)
  t454 = extract<55:48>(v8475)
  t455 = extract<47:40>(v8475)
  t456 = extract<39:32>(v8475)
  t457 = extract<31:24>(v8475)
  t458 = extract<23:16>(v8475)
  t459 = extract<15:8>(v8475)
  t460 = extract<63:56>(v8193)
  t461 = extract<55:48>(v8193)
  t462 = extract<47:40>(v8193)
  t463 = extract<39:32>(v8193)
  t464 = extract<31:24>(v8193)
  t465 = extract<23:16>(v8193)
  t466 = extract<15:8>(v8193)
  t467 = extract<63:56>(v8260)
  t468 = extract<55:48>(v8260)
  t469 = extract<47:40>(v8260)
  t470 = extract<39:32>(v8260)
  t471 = extract<31:24>(v8260)
  t472 = extract<23:16>(v8260)
  t473 = extract<15:8>(v8260)
  t474 = (extract<31:0>(v8342) + zext<?>(v8393))
  t475 = extract<63:56>(v8268)
  t476 = extract<55:48>(v8268)
  t477 = extract<47:40>(v8268)
  t478 = extract<39:32>(v8268)
  t479 = extract<31:24>(v8268)
  t480 = extract<23:16>(v8268)
  t481 = extract<15:8>(v8268)
  t482 = (v8523 - v8383)
  t483 = (v8543 + 0x106fa)
  t484 = extract<63:56>(v8644)
  t485 = extract<55:48>(v8644)
  t486 = extract<47:40>(v8644)
  t487 = extract<39:32>(v8644)
  t488 = extract<31:24>(v8644)
  t489 = extract<23:16>(v8644)
  t490 = extract<15:8>(v8644)
  t491 = extract<63:56>(v8821)
  t492 = extract<55:48>(v8821)
  t493 = extract<47:40>(v8821)
  t494 = extract<39:32>(v8821)
  t495 = extract<31:24>(v8821)
  t496 = extract<23:16>(v8821)
  t497 = extract<15:8>(v8821)
  t498 = extract<63:56>(v9060)
  t499 = extract<55:48>(v9060)
  t500 = extract<47:40>(v9060)
  t501 = extract<39:32>(v9060)
  t502 = extract<31:24>(v9060)
  t503 = extract<23:16>(v9060)
  t504 = extract<15:8>(v9060)
  t505 = extract<63:56>(v9068)
  t506 = extract<55:48>(v9068)
  t507 = extract<47:40>(v9068)
  t508 = extract<39:32>(v9068)
  t509 = extract<31:24>(v9068)
  t510 = extract<23:16>(v9068)
  t511 = extract<15:8>(v9068)
  t512 = extract<63:56>(v9100)
  t513 = extract<55:48>(v9100)
  t514 = extract<47:40>(v9100)
  t515 = extract<39:32>(v9100)
  t516 = extract<31:24>(v9100)
  t517 = extract<23:16>(v9100)
  t518 = extract<15:8>(v9100)
  t519 = extract<63:56>(v9098)
  t520 = extract<55:48>(v9098)
  t521 = extract<47:40>(v9098)
  t522 = extract<39:32>(v9098)
  t523 = extract<31:24>(v9098)
  t524 = extract<23:16>(v9098)
  t525 = extract<15:8>(v9098)
  t526 = extract<7:0>(v9246)
  t527 = (0x2 * extract<7:0>(v9246))
  t528 = (0x3 * extract<7:0>(v9246))
  t529 = (0x4 * extract<7:0>(v9246))
  t530 = (0x5 * extract<7:0>(v9246))
  t531 = (0x6 * extract<7:0>(v9246))
  t532 = (0x7 * extract<7:0>(v9246))
  t533 = (0x8 * extract<7:0>(v9246))
  t534 = (0x9 * extract<7:0>(v9246))
  t535 = (0xa * extract<7:0>(v9246))
  t536 = (0xb * extract<7:0>(v9246))
  t537 = (0xc * extract<7:0>(v9246))
  t538 = (0xd * extract<7:0>(v9246))
  t539 = (0xe * extract<7:0>(v9246))
  t540 = (0xf * extract<7:0>(v9246))
  t541 = (0x10 * extract<7:0>(v9246))
  t542 = (0x11 * extract<7:0>(v9246))
  t543 = (0x12 * extract<7:0>(v9246))
  t544 = (0x13 * extract<7:0>(v9246))
  t545 = (0x14 * extract<7:0>(v9246))
  t546 = (0x15 * extract<7:0>(v9246))
  t547 = (0x16 * extract<7:0>(v9246))
  t548 = (0x17 * extract<7:0>(v9246))
  t549 = (0x18 * extract<7:0>(v9246))
  t550 = (0x19 * extract<7:0>(v9246))
  t551 = (0x1a * extract<7:0>(v9246))
  t552 = (0x1b * extract<7:0>(v9246))
  t553 = (0x1c * extract<7:0>(v9246))
  t554 = (0x1d * extract<7:0>(v9246))
  t555 = (0x1e * extract<7:0>(v9246))
  t556 = (0x1f * extract<7:0>(v9246))
  t557 = (0x20 * extract<7:0>(v9246))
  t558 = (0x21 * extract<7:0>(v9246))
  t559 = (0x22 * extract<7:0>(v9246))
  t560 = (0x23 * extract<7:0>(v9246))
  t561 = (0x24 * extract<7:0>(v9246))
  t562 = (0x25 * extract<7:0>(v9246))
  t563 = (0x26 * extract<7:0>(v9246))
  t564 = (0x27 * extract<7:0>(v9246))
  t565 = (0x28 * extract<7:0>(v9246))
  t566 = (0x29 * extract<7:0>(v9246))
  t567 = (0x2a * extract<7:0>(v9246))
  t568 = (0x2b * extract<7:0>(v9246))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1422053ef: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140f4a958: mov rbp, rsp
    rbp = v2783;

    // 0x140f4a962: mov rsi, qword ptr [r12 + 0xf0]
    rsi = v2406;

    // 0x140f4a96a: mov rdi, qword ptr [r12 + 0x1a0]
    rdi = v2744;

    // 0x140f4a97c: mov rax, rsi
    rax = v2805;

    // 0x140f4a989: mov rdx, rsi
    rdx = v2805;

    // 0x140f4a98c: mov r14, rsi
    r14 = v2805;

    // 0x140f4a99d: or rdx, rcx
    rdx = v2822;

    // 0x140f4a9a0: mov r8, rdx
    r8 = v2863;

    // 0x140f4a9b1: mov rsi, rdi
    rsi = v2807;

    // 0x140f4a9c8: seta r13b
    r13 = t1;

    // 0x140f4a9ee: mov rax, rsi
    rax = v2885;

    // 0x140f4aa11: imul rdx, rcx
    rdx = v2986;

    // 0x140f4aa39: mov r8, r14
    r8 = v2831;

    // 0x140f4aa3c: xor r8, rsi
    r8 = v3039;

    // 0x140f4aa43: mov rcx, r8
    rcx = v3050;

    // 0x140f4aa4a: mov r15, r8
    r15 = v3050;

    // 0x140f4aa5e: mov r10, r14
    r10 = v2831;

    // 0x140f4aa61: xor r10, r9
    r10 = v3079;

    // 0x140f4aa68: mov rcx, r10
    rcx = v3090;

    // 0x140f4aa6f: mov rdx, r10
    rdx = v3090;

    // 0x140f4aa76: shr rdx, cl
    rdx = v3105;

    // 0x140f4aa91: mov r9, r14
    r9 = v2831;

    // 0x140f4aa94: xor r9, r8
    r9 = v3141;

    // 0x140f4aa9b: mov rcx, r9
    rcx = v3152;

    // 0x140f4aaa2: mov rsi, r9
    rsi = v3152;

    // 0x140f4aab6: mov r11, r14
    r11 = v2831;

    // 0x140f4aab9: xor r11, r10
    r11 = v3181;

    // 0x140f4aac0: mov rcx, r11
    rcx = v3192;

    // 0x140f4aac7: mov rbx, r11
    rbx = v3192;

    // 0x140f4aae1: mov r10, rax
    r10 = v2947;

    // 0x140f4ab55: mov r15, rcx
    r15 = v3402;

    // 0x140f4ab5f: mov rcx, qword ptr [r12 + 0x198]
    rcx = v2729;

    // 0x140f4ab75: mov rsi, rcx
    rsi = v3422;

    // 0x140f4ab78: mov r9, rcx
    r9 = v3422;

    // 0x140f4ab82: mov rcx, rsi
    rcx = v3448;

    // 0x140f4ab89: mov rdi, rsi
    rdi = v3448;

    // 0x140f4ab96: mov r11, rdi
    r11 = v3477;

    // 0x140f4aba3: mov r8, r9
    r8 = v3439;

    // 0x140f4abad: mov rcx, r8
    rcx = v3497;

    // 0x140f4abb4: mov rsi, r8
    rsi = v3497;

    // 0x140f4abd6: mov rdi, r9
    rdi = v3439;

    // 0x140f4abe7: mov rcx, rdi
    rcx = v3570;

    // 0x140f4abee: mov r8, rdi
    r8 = v3570;

    // 0x140f4ac44: mov rdi, r9
    rdi = v3439;

    // 0x140f4ac4e: mov rcx, rdi
    rcx = v3697;

    // 0x140f4ac55: mov r8, rdi
    r8 = v3697;

    // 0x140f4ac85: mov rdi, rcx
    rdi = v3778;

    // 0x140f4ac92: mov rsi, r14
    rsi = v2831;

    // 0x140f4ac95: xor rsi, rax
    rsi = v3782;

    // 0x140f4ac9c: mov rcx, rsi
    rcx = v3793;

    // 0x140f4aca3: mov r8, rsi
    r8 = v3793;

    // 0x140f4acb2: mov r9, rdi
    r9 = v3824;

    // 0x140f4acca: mov rsi, r14
    rsi = v2831;

    // 0x140f4accd: xor rsi, rdx
    rsi = v3855;

    // 0x140f4acd4: mov rcx, rsi
    rcx = v3866;

    // 0x140f4acdb: mov rax, rsi
    rax = v3866;

    // 0x140f4acf9: mov rsi, r14
    rsi = v2831;

    // 0x140f4acfc: xor rsi, rdx
    rsi = v3913;

    // 0x140f4ad03: mov rcx, rsi
    rcx = v3924;

    // 0x140f4ad0a: mov rdi, rsi
    rdi = v3924;

    // 0x140f4ad49: mov rsi, r14
    rsi = v2831;

    // 0x140f4ad4c: xor rsi, rdx
    rsi = v4007;

    // 0x140f4ad53: mov rcx, rsi
    rcx = v4018;

    // 0x140f4ad5a: mov rdi, rsi
    rdi = v4018;

    // 0x140f4ad7b: mov r13, qword ptr [rbp - 0x10]
    r13 = v3026;

    // 0x140f4ad9f: or rax, qword ptr [rbp - 0x28]
    rax = v4112;

    // 0x140f4ada3: mov rdi, r9
    rdi = v3831;

    // 0x140f4ada6: or rdi, r15
    rdi = v3409;

    // 0x140f4ada9: or rdi, rax
    rdi = v4125;

    // 0x140f4adc4: mov rcx, rax
    rcx = v4177;

    // 0x140f4adc7: or rcx, rsi
    rcx = v4190;

    // 0x140f4add1: mov rdx, rdi
    rdx = v4141;

    // 0x140f4ade8: imul rax, rdx
    rax = v4230;

    // 0x140f4adf9: mov r11, rcx
    r11 = v4238;

    // 0x140f4ae06: imul rax, rdx
    rax = v4248;

    // 0x140f4ae17: mov rbx, rcx
    rbx = v4256;

    // 0x140f4ae27: mov rcx, qword ptr [r12 + 0xa8]
    rcx = v2315;

    // 0x140f4ae52: mov r12, r14
    r12 = v2831;

    // 0x140f4ae55: mov r13, r14
    r13 = v2831;

    // 0x140f4ae5b: mov rcx, r14
    rcx = v2831;

    // 0x140f4ae73: mov rdx, rsi
    rdx = v4356;

    // 0x140f4ae81: mov r9, r8
    r9 = v4369;

    // 0x140f4ae93: add r9, rax
    r9 = v4382;

    // 0x140f4ae96: mov r14, r9
    r14 = v4397;

    // 0x140f4ae99: add r9, rdx
    r9 = v4362;

    // 0x140f4aea9: mov rdi, r9
    rdi = v4407;

    // 0x140f4aecb: mov rax, qword ptr [rbp - 0x38]
    rax = v2673;

    // 0x140f4aecf: imul r11, qword ptr [rax + 0xf8]
    r11 = v2053;

    // 0x140f4aef0: imul r10, qword ptr [rbp - 0x10]
    r10 = v4308;

    // 0x140f4af3d: mov rax, rdi
    rax = v4426;

    // 0x140f4affa: mov r13, rsi
    r13 = v4786;

    // 0x140f4b021: mov rcx, qword ptr [rbp - 0x38]
    rcx = v2673;

    // 0x140f4b025: mov rdi, qword ptr [rcx + 0x100]
    rdi = v2055;

    // 0x140f4b033: sub rdi, r13
    rdi = t2;

    // 0x140f4b03d: mov rcx, qword ptr [rcx + 0xc0]
    rcx = v2390;

    // 0x140f4b061: mov rcx, r8
    rcx = v5014;

    // 0x140f4b0e0: mov r8, rbx
    r8 = v5248;

    // 0x140f4b0ea: mov rcx, r8
    rcx = v5266;

    // 0x140f4b0f1: mov rdx, r8
    rdx = v5266;

    // 0x140f4b10c: mov r9, rbx
    r9 = v5248;

    // 0x140f4b116: mov rcx, r9
    rcx = v5317;

    // 0x140f4b11d: mov rax, r9
    rax = v5317;

    // 0x140f4b13b: mov r9, rbx
    r9 = v5248;

    // 0x140f4b145: mov rcx, r9
    rcx = v5375;

    // 0x140f4b14c: mov r10, r9
    r10 = v5375;

    // 0x140f4b193: mov rcx, rbx
    rcx = v5465;

    // 0x140f4b19a: mov r9, rbx
    r9 = v5465;

    // 0x140f4b1bb: mov rcx, qword ptr [rbp - 0x38]
    rcx = v2673;

    // 0x140f4b1bf: mov rax, qword ptr [rcx]
    rax = v2710;

    // 0x140f4b1c9: mov rax, qword ptr [rcx + 8]
    rax = v2048;

    // 0x140f4b1d4: mov rax, qword ptr [rcx + 0x30]
    rax = v2050;

    // 0x140f4b1df: mov rax, qword ptr [rcx + 0x50]
    rax = v2054;

    // 0x140f4b1ea: mov rax, qword ptr [rcx + 0x88]
    rax = v2058;

    // 0x140f4b1f8: mov rax, qword ptr [rcx + 0xe8]
    rax = v2051;

    // 0x140f4b206: mov rax, qword ptr [rcx + 0x150]
    rax = v2403;

    // 0x140f4b214: mov rax, qword ptr [rcx + 0x158]
    rax = v2059;

    // 0x140f4b222: mov rax, qword ptr [rcx + 0x170]
    rax = v2049;

    // 0x140f4b230: mov rax, qword ptr [rbp - 0x60]
    rax = v2863;

    // 0x140f4b234: mov rcx, qword ptr [rbp - 0x50]
    rcx = v2994;

    // 0x140f4b24d: add rax, r13
    rax = v4941;

    // 0x140f4b257: mov rdx, qword ptr [rbp - 0x40]
    rdx = v4518;

    // 0x140f4b269: mov r15, qword ptr [rbp - 0x90]
    r15 = v3245;

    // 0x140f4b273: mov r9, qword ptr [rbp - 0x18]
    r9 = v5001;

    // 0x140f4b277: mov rdx, r9
    rdx = v5707;

    // 0x140f4b29a: mov rdi, r10
    rdi = v5681;

    // 0x140f4b29d: mov r14, qword ptr [rbp - 0x48]
    r14 = v4275;

    // 0x140f4b2a4: mov rsi, rdi
    rsi = v5750;

    // 0x140f4b2ca: mov r13, qword ptr [rbp - 0x58]
    r13 = v2971;

    // 0x140f4b2ce: imul r8, r13
    r8 = v5770;

    // 0x140f4b2eb: mov r11, qword ptr [rbp - 0x10]
    r11 = v3026;

    // 0x140f4b2ef: imul rsi, r11
    rsi = v5827;

    // 0x140f4b2f6: imul rax, r11
    rax = v5729;

    // 0x140f4b317: mov rax, rdx
    rax = v5884;

    // 0x140f4b33a: or rax, rdx
    rax = v5916;

    // 0x140f4b340: imul r10, r13
    r10 = v5953;

    // 0x140f4b3ce: imul rcx, r13
    rcx = v6180;

    // 0x140f4b3f8: imul rsi, r11
    rsi = v6219;

    // 0x140f4b429: imul rdi, r11
    rdi = v6283;

    // 0x140f4b44b: mov rdi, qword ptr [rbp - 0xa8]
    rdi = v5602;

    // 0x140f4b452: mov r8, rdi
    r8 = v6323;

    // 0x140f4b455: xor r8, rdx
    r8 = t3;

    // 0x140f4b458: imul r8, rdx
    r8 = t4;

    // 0x140f4b45c: mov rcx, r8
    rcx = v6334;

    // 0x140f4b45f: shr rcx, 0x3c
    rcx = t5;

    // 0x140f4b463: mov r10, r8
    r10 = v6334;

    // 0x140f4b466: shr r10, 0x20
    r10 = t6;

    // 0x140f4b46a: shr r10, cl
    r10 = t7;

    // 0x140f4b477: mov r11, rdi
    r11 = v6323;

    // 0x140f4b47a: mov rbx, rdi
    rbx = v6323;

    // 0x140f4b47d: xor r11, r9
    r11 = t8;

    // 0x140f4b480: imul r11, r9
    r11 = t9;

    // 0x140f4b484: mov rcx, r11
    rcx = v6376;

    // 0x140f4b487: shr rcx, 0x3c
    rcx = t10;

    // 0x140f4b48b: mov rdi, r11
    rdi = v6376;

    // 0x140f4b48e: shr rdi, 0x20
    rdi = t11;

    // 0x140f4b492: shr rdi, cl
    rdi = t12;

    // 0x140f4b495: xor r10, r8
    r10 = t13;

    // 0x140f4b498: imul r10, rdx
    r10 = t14;

    // 0x140f4b49c: xor rdi, r11
    rdi = t15;

    // 0x140f4b49f: imul rdi, r9
    rdi = t16;

    // 0x140f4b4ad: mov r8, rbx
    r8 = v6367;

    // 0x140f4b4b0: xor r8, rdx
    r8 = t17;

    // 0x140f4b4b3: imul r8, rdx
    r8 = t18;

    // 0x140f4b4b7: mov rcx, r8
    rcx = v6438;

    // 0x140f4b4ba: shr rcx, 0x3c
    rcx = t19;

    // 0x140f4b4be: mov r9, r8
    r9 = v6438;

    // 0x140f4b4c1: shr r9, 0x20
    r9 = t20;

    // 0x140f4b4c5: shr r9, cl
    r9 = t21;

    // 0x140f4b4c8: xor r9, r8
    r9 = t22;

    // 0x140f4b4cb: imul r9, rdx
    r9 = t23;

    // 0x140f4b4cf: xor r9, rdi
    r9 = t24;

    // 0x140f4b4dc: mov r8, rbx
    r8 = v6367;

    // 0x140f4b4df: xor r8, rdx
    r8 = t25;

    // 0x140f4b4e2: imul r8, rdx
    r8 = t26;

    // 0x140f4b4e6: mov rcx, r8
    rcx = v6496;

    // 0x140f4b4e9: shr rcx, 0x3c
    rcx = t27;

    // 0x140f4b4ed: mov r11, r8
    r11 = v6496;

    // 0x140f4b4f0: shr r11, 0x20
    r11 = t28;

    // 0x140f4b4f4: shr r11, cl
    r11 = t29;

    // 0x140f4b501: xor rcx, r9
    rcx = t30;

    // 0x140f4b504: xor r11, r8
    r11 = t31;

    // 0x140f4b507: imul r11, rdx
    r11 = t32;

    // 0x140f4b50b: xor r11, rdi
    r11 = t33;

    // 0x140f4b518: xor r8, r11
    r8 = t34;

    // 0x140f4b51b: xor r10, rdi
    r10 = t35;

    // 0x140f4b52c: add r9, r10
    r9 = t36;

    // 0x140f4b531: or r8, rcx
    r8 = t37;

    // 0x140f4b534: sete dl
    rdx = t38;

    // 0x140f4b541: mov r11, rbx
    r11 = v6367;

    // 0x140f4b544: mov r14, rbx
    r14 = v6367;

    // 0x140f4b547: xor r11, r8
    r11 = t39;

    // 0x140f4b54a: imul r11, r8
    r11 = t40;

    // 0x140f4b54e: mov rcx, r11
    rcx = v6618;

    // 0x140f4b551: shr rcx, 0x3c
    rcx = t41;

    // 0x140f4b555: mov rbx, r11
    rbx = v6618;

    // 0x140f4b558: shr rbx, 0x20
    rbx = t42;

    // 0x140f4b55c: shr rbx, cl
    rbx = t43;

    // 0x140f4b55f: xor rbx, r11
    rbx = t44;

    // 0x140f4b562: imul rbx, r8
    rbx = t45;

    // 0x140f4b566: xor rbx, rdi
    rbx = t46;

    // 0x140f4b579: sete r10b
    r10 = t47;

    // 0x140f4b587: mov rbx, qword ptr [rbp - 0xb8]
    rbx = v2831;

    // 0x140f4b58e: mov r8, rbx
    r8 = v6686;

    // 0x140f4b591: xor r8, rdi
    r8 = v6684;

    // 0x140f4b598: mov rcx, r8
    rcx = v6697;

    // 0x140f4b59f: mov r11, r8
    r11 = v6697;

    // 0x140f4b5b7: and r10d, edx
    r10 = t48;

    // 0x140f4b5c9: mov rdx, r11
    rdx = v6769;

    // 0x140f4b5d0: imul r9, r10
    r9 = t49;

    // 0x140f4b5de: sub rcx, r9
    rcx = t50;

    // 0x140f4b5e1: mov r11, qword ptr [rbp - 0x28]
    r11 = v3247;

    // 0x140f4b5e5: imul rcx, r11
    rcx = v6795;

    // 0x140f4b5e9: add rcx, r9
    rcx = t51;

    // 0x140f4b5ec: sub rdx, rcx
    rdx = t52;

    // 0x140f4b5f9: add rax, rdx
    rax = t53;

    // 0x140f4b5fc: mov r9, qword ptr [rbp - 0xa0]
    r9 = v3402;

    // 0x140f4b607: add rax, rcx
    rax = v6809;

    // 0x140f4b614: mov rdi, qword ptr [rbp - 0xe8]
    rdi = v3439;

    // 0x140f4b622: mov rcx, rdi
    rcx = v6860;

    // 0x140f4b629: mov rsi, rdi
    rsi = v6860;

    // 0x140f4b648: sub rdx, rax
    rdx = t54;

    // 0x140f4b64b: mov r10, qword ptr [rbp - 0x128]
    r10 = v4112;

    // 0x140f4b652: imul rdx, r10
    rdx = v6909;

    // 0x140f4b656: sub rsi, rax
    rsi = t55;

    // 0x140f4b659: sub rsi, rdx
    rsi = t56;

    // 0x140f4b666: mov r8, rbx
    r8 = v6686;

    // 0x140f4b669: xor r8, rdi
    r8 = v6939;

    // 0x140f4b670: mov rcx, r8
    rcx = v6950;

    // 0x140f4b677: mov r12, r8
    r12 = v6950;

    // 0x140f4b68b: add rcx, rsi
    rcx = t57;

    // 0x140f4b69d: mov rbx, qword ptr [rbp - 0x30]
    rbx = v3824;

    // 0x140f4b6a5: lea rsi, [rdx + rcx]
    rsi = v6919;

    // 0x140f4b6a9: add rsi, rax
    rsi = t58;

    // 0x140f4b6ac: mov rdi, r12
    rdi = v7000;

    // 0x140f4b6af: sub rdi, rax
    rdi = t59;

    // 0x140f4b6b2: sub rdi, rdx
    rdi = t60;

    // 0x140f4b6b5: sub rdi, rcx
    rdi = v7044;

    // 0x140f4b6c2: sub rax, rsi
    rax = t61;

    // 0x140f4b6c5: mov r8, qword ptr [rbp - 0xc8]
    r8 = v4177;

    // 0x140f4b6cc: imul rax, r8
    rax = v7062;

    // 0x140f4b6d0: sub rdi, rax
    rdi = t62;

    // 0x140f4b6dd: add rcx, rdi
    rcx = t63;

    // 0x140f4b6e0: add rsi, qword ptr [rbp - 0xd8]
    rsi = t64;

    // 0x140f4b6e7: add rsi, rax
    rsi = t65;

    // 0x140f4b6f4: add rax, rsi
    rax = t66;

    // 0x140f4b6f7: mov rdi, qword ptr [rbp - 0xd0]
    rdi = v4159;

    // 0x140f4b702: add rax, rcx
    rax = v7112;

    // 0x140f4b709: mov rcx, rbx
    rcx = v7018;

    // 0x140f4b70c: or rcx, r10
    rcx = v6917;

    // 0x140f4b70f: mov rax, qword ptr [rbp - 0xc0]
    rax = v5615;

    // 0x140f4b716: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v5628;

    // 0x140f4b71d: sub rax, rdx
    rax = t67;

    // 0x140f4b720: imul rax, r11
    rax = v7158;

    // 0x140f4b724: add rax, rdx
    rax = t68;

    // 0x140f4b727: mov rsi, qword ptr [rbp - 0x108]
    rsi = v5537;

    // 0x140f4b72e: sub rsi, rax
    rsi = t69;

    // 0x140f4b731: mov rdx, rcx
    rdx = v7147;

    // 0x140f4b734: mov r12, rcx
    r12 = v7147;

    // 0x140f4b73b: or rdx, r9
    rdx = v7188;

    // 0x140f4b73e: mov r10, r15
    r10 = v5698;

    // 0x140f4b74a: mov r15, qword ptr [rbp - 0x100]
    r15 = v5869;

    // 0x140f4b751: mov r11, r15
    r11 = v7229;

    // 0x140f4b757: imul rdx, rsi
    rdx = v7180;

    // 0x140f4b75b: sub r11, rax
    r11 = t70;

    // 0x140f4b75e: add rax, rdx
    rax = t71;

    // 0x140f4b761: sub r11, rdx
    r11 = t72;

    // 0x140f4b764: mov r9, qword ptr [rbp - 0xe0]
    r9 = v4192;

    // 0x140f4b76b: imul r11, r9
    r11 = v7260;

    // 0x140f4b76f: add r11, rax
    r11 = t73;

    // 0x140f4b784: mov rbx, qword ptr [rbp - 0x110]
    rbx = v5550;

    // 0x140f4b78b: imul rcx, rbx
    rcx = t74;

    // 0x140f4b78f: mov r11, qword ptr [rbp - 0x20]
    r11 = v4141;

    // 0x140f4b793: mov r13, r11
    r13 = v7303;

    // 0x140f4b796: imul r13, rbx
    r13 = v7297;

    // 0x140f4b7a8: imul rsi, r13
    rsi = t75;

    // 0x140f4b7ac: add rsi, rcx
    rsi = t76;

    // 0x140f4b7af: imul rbx, rdx
    rbx = t77;

    // 0x140f4b7b3: imul r13, rax
    r13 = t78;

    // 0x140f4b7b7: add rbx, r14
    rbx = t79;

    // 0x140f4b7ba: add r13, rbx
    r13 = t80;

    // 0x140f4b7bd: imul r13, r9
    r13 = v7343;

    // 0x140f4b7c1: add r13, rsi
    r13 = t81;

    // 0x140f4b7c4: mov rcx, qword ptr [rbp - 0x80]
    rcx = v3342;

    // 0x140f4b7cf: mov rax, qword ptr [rbp - 0x140]
    rax = v3371;

    // 0x140f4b7d9: or rax, qword ptr [rbp - 0xf0]
    rax = v7374;

    // 0x140f4b7e0: or rax, r8
    rax = v7381;

    // 0x140f4b7e6: or rax, rdi
    rax = v7395;

    // 0x140f4b7e9: mov rcx, rax
    rcx = v7402;

    // 0x140f4b7f6: imul rax, rcx
    rax = v7411;

    // 0x140f4b807: mov rdi, rcx
    rdi = v7419;

    // 0x140f4b817: mov rsi, qword ptr [rbp - 0x98]
    rsi = v5589;

    // 0x140f4b81e: imul rax, rsi
    rax = t82;

    // 0x140f4b822: mov rdx, r11
    rdx = v7303;

    // 0x140f4b825: imul rdx, rsi
    rdx = v7438;

    // 0x140f4b83b: imul r12, rdx
    r12 = t83;

    // 0x140f4b83f: add r12, rax
    r12 = t84;

    // 0x140f4b842: imul rsi, rcx
    rsi = t85;

    // 0x140f4b850: mov r14, qword ptr [rbp - 0x118]
    r14 = v5563;

    // 0x140f4b857: or eax, r14d
    rax = t86;

    // 0x140f4b85a: lea ecx, [r15 + r14]
    rcx = t87;

    // 0x140f4b85e: mov esi, ecx
    rsi = t87;

    // 0x140f4b86a: imul rdi, r14
    rdi = v7494;

    // 0x140f4b875: mov edi, r14d
    rdi = t88;

    // 0x140f4b87d: and edi, eax
    rdi = t89;

    // 0x140f4b87f: and esi, eax
    rsi = t90;

    // 0x140f4b889: mov r10, r15
    r10 = v7229;

    // 0x140f4b890: mov rax, r14
    rax = v7494;

    // 0x140f4b893: shr rax, 0x1b
    rax = t91;

    // 0x140f4b897: mov r8d, eax
    r8 = t92;

    // 0x140f4b89a: and r8d, r11d
    r8 = t93;

    // 0x140f4b89d: lea ebx, [r10 + rax]
    rbx = t94;

    // 0x140f4b8a1: or eax, r10d
    rax = t95;

    // 0x140f4b8b1: seta dil
    rdi = t96;

    // 0x140f4b8b5: add ebx, r9d
    rbx = t94;

    // 0x140f4b8b8: mov esi, ebx
    rsi = t94;

    // 0x140f4b8ba: and esi, r11d
    rsi = t97;

    // 0x140f4b8bf: sub ebx, edi
    rbx = t98;

    // 0x140f4b8c1: and r11d, ebx
    r11 = t99;

    // 0x140f4b8c4: shl rbx, 0x1b
    rbx = t100;

    // 0x140f4b8c8: or rcx, rbx
    rcx = v7692;

    // 0x140f4b8cf: shr r14, 0x36
    r14 = t101;

    // 0x140f4b8d6: or ebx, r14d
    rbx = t102;

    // 0x140f4b8fd: seta dl
    rdx = t103;

    // 0x140f4b900: add eax, edi
    rax = t104;

    // 0x140f4b902: neg eax
    rax = t105;

    // 0x140f4b90b: sete sil
    rsi = t106;

    // 0x140f4b90f: and esi, edi
    rsi = t107;

    // 0x140f4b911: or esi, edx
    rsi = t108;

    // 0x140f4b913: add esi, ebx
    rsi = t109;

    // 0x140f4b915: add r15d, r14d
    r15 = t110;

    // 0x140f4b918: add r15d, r8d
    r15 = t110;

    // 0x140f4b91b: sub r15d, esi
    r15 = t111;

    // 0x140f4b928: and rcx, rax
    rcx = t112;

    // 0x140f4b92b: add rcx, qword ptr [rbp - 0x98]
    rcx = t113;

    // 0x140f4b932: mov rax, qword ptr [rbp - 0x20]
    rax = v7446;

    // 0x140f4b940: imul rax, rsi
    rax = t114;

    // 0x140f4b944: add rax, rcx
    rax = t115;

    // 0x140f4b947: shl r15, 0x36
    r15 = t116;

    // 0x140f4b94b: add rax, r15
    rax = t117;

    // 0x140f4b94e: mov r15, qword ptr [rbp - 0xe0]
    r15 = v4192;

    // 0x140f4b955: imul rax, r15
    rax = v7927;

    // 0x140f4b959: add rax, r12
    rax = t118;

    // 0x140f4b96a: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v2831;

    // 0x140f4b97f: mov rdx, rsi
    rdx = v7962;

    // 0x140f4b982: mov rdi, rsi
    rdi = v7962;

    // 0x140f4b9a5: add rdi, rdx
    rdi = v7974;

    // 0x140f4b9ad: add rdi, r8
    rdi = v8010;

    // 0x140f4b9b0: imul rdi, qword ptr [rbp - 0x28]
    rdi = v8012;

    // 0x140f4b9c0: add rsi, rdi
    rsi = v8020;

    // 0x140f4b9c3: add rax, rsi
    rax = v8036;

    // 0x140f4b9d3: imul rcx, qword ptr [rbp - 0x30]
    rcx = v8052;

    // 0x140f4b9de: add rdx, qword ptr [rbp - 0x50]
    rdx = v8088;

    // 0x140f4b9e2: imul rdx, r15
    rdx = v8096;

    // 0x140f4b9e6: add rdx, rax
    rdx = v8104;

    // 0x140f4b9e9: mov r8, qword ptr [rbp - 0x160]
    r8 = v3760;

    // 0x140f4b9f7: mov rdi, qword ptr [rbp - 0xe8]
    rdi = v3439;

    // 0x140f4b9fe: mov r9, qword ptr [rbp - 0x138]
    r9 = v4969;

    // 0x140f4ba05: sub r9, rdi
    r9 = t119;

    // 0x140f4ba1f: setne bl
    rbx = t120;

    // 0x140f4ba22: or bl, sil
    rbx = t120;

    // 0x140f4ba25: and bl, cl
    rbx = t121;

    // 0x140f4ba2a: or rcx, r15
    rcx = v7935;

    // 0x140f4ba2d: imul rcx, r9
    rcx = v8129;

    // 0x140f4ba31: add rcx, rdi
    rcx = t122;

    // 0x140f4ba3e: mov r11, qword ptr [rbp - 0x90]
    r11 = v3245;

    // 0x140f4ba62: mov r14, qword ptr [rbp - 0xa8]
    r14 = v5602;

    // 0x140f4ba69: add r14, r9
    r14 = t123;

    // 0x140f4ba6c: add r9, qword ptr [rbp - 0xc0]
    r9 = t124;

    // 0x140f4ba73: mov rsi, qword ptr [rbp - 0x158]
    rsi = v4212;

    // 0x140f4ba7a: imul r14, rsi
    r14 = v8234;

    // 0x140f4ba7e: imul r9, rsi
    r9 = v8242;

    // 0x140f4ba82: add r14, rdi
    r14 = t125;

    // 0x140f4ba85: add r9, rdi
    r9 = t126;

    // 0x140f4ba92: mov rbx, qword ptr [rbp - 0x130]
    rbx = v5576;

    // 0x140f4ba99: mov rdi, rbx
    rdi = v8278;

    // 0x140f4ba9c: and rdi, rsi
    rdi = t127;

    // 0x140f4ba9f: add rdi, rdi
    rdi = t128;

    // 0x140f4baa2: add rsi, rbx
    rsi = t129;

    // 0x140f4baa5: mov r8, rsi
    r8 = v8297;

    // 0x140f4baa8: sub rsi, rdi
    rsi = t130;

    // 0x140f4baab: mov rdi, rbx
    rdi = v8278;

    // 0x140f4bab8: and rdi, r10
    rdi = t131;

    // 0x140f4babb: and r8, r10
    r8 = t132;

    // 0x140f4babe: and rsi, r10
    rsi = t133;

    // 0x140f4bac1: mov r10, rbx
    r10 = v8278;

    // 0x140f4bac4: shr r10, 0x2a
    r10 = t134;

    // 0x140f4bac8: shr rbx, 0x29
    rbx = t135;

    // 0x140f4bacc: and ebx, 0x20df4
    rbx = t136;

    // 0x140f4bad2: mov r12, rbx
    r12 = v8357;

    // 0x140f4bada: seta bl
    rbx = t137;

    // 0x140f4badd: or ebx, r12d
    rbx = t138;

    // 0x140f4bae3: mov r12, qword ptr [rbp - 0x38]
    r12 = v2673;

    // 0x140f4bae7: mov rdi, qword ptr [rbp - 0x10]
    rdi = v7126;

    // 0x140f4baef: mov rdi, qword ptr [rbp - 0x68]
    rdi = v7274;

    // 0x140f4bafd: mov rdi, qword ptr [rbp - 0x88]
    rdi = v7530;

    // 0x140f4bb09: mov rdi, qword ptr [rbp - 0x20]
    rdi = v7941;

    // 0x140f4bb1d: mov rdx, qword ptr [rbp - 0x148]
    rdx = v4486;

    // 0x140f4bb34: mov rcx, qword ptr [rbp - 0x150]
    rcx = v4501;

    // 0x140f4bb4b: adc r10d, 0
    r10 = t139;

    // 0x140f4bb57: sub r10d, ebx
    r10 = t140;

    // 0x140f4bb5a: add r10d, 0x106fa
    r10 = t141;

    // 0x140f4bb61: shl r10, 0x2a
    r10 = t142;

    // 0x140f4bb65: or r10, rsi
    r10 = t143;

    // 0x140f4bb68: or rax, qword ptr [rbp - 0xf0]
    rax = v2949;

    // 0x140f4bb6f: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v5628;

    // 0x140f4bb76: sub rcx, r10
    rcx = t144;

    // 0x140f4bb79: mov rdi, qword ptr [rbp - 0xa0]
    rdi = v3402;

    // 0x140f4bb80: or rax, rdi
    rax = v8592;

    // 0x140f4bb83: mov r9, qword ptr [rbp - 0x30]
    r9 = v7147;

    // 0x140f4bb87: or rax, r9
    rax = v8601;

    // 0x140f4bb8a: imul rax, rcx
    rax = v8584;

    // 0x140f4bb8e: mov rdx, qword ptr [rbp - 0x60]
    rdx = v5884;

    // 0x140f4bb92: sub rdx, r10
    rdx = t145;

    // 0x140f4bb95: sub rdx, rax
    rdx = t146;

    // 0x140f4bb98: imul rdx, r15
    rdx = v8624;

    // 0x140f4bb9c: add rdx, rax
    rdx = t147;

    // 0x140f4bb9f: add rdx, r10
    rdx = t148;

    // 0x140f4bbb7: mov r11, qword ptr [rbp - 0x18]
    r11 = v5001;

    // 0x140f4bbbe: mov r8, qword ptr [rbp - 0xd8]
    r8 = v5524;

    // 0x140f4bbc5: mov rcx, r8
    rcx = v8682;

    // 0x140f4bbe4: sub rcx, rdx
    rcx = v8712;

    // 0x140f4bbf4: add rdx, rax
    rdx = v8674;

    // 0x140f4bc04: mov r10, qword ptr [rbp - 0xd0]
    r10 = v4159;

    // 0x140f4bc0f: add rax, rsi
    rax = v8752;

    // 0x140f4bc24: add rax, qword ptr [rbp - 0x58]
    rax = t149;

    // 0x140f4bc28: mov rdx, r8
    rdx = v8682;

    // 0x140f4bc3b: mov rdx, qword ptr [rbp - 0x48]
    rdx = v6740;

    // 0x140f4bc3f: imul rax, rdx
    rax = t150;

    // 0x140f4bc43: add rcx, rax
    rcx = t151;

    // 0x140f4bc58: imul rax, rdx
    rax = t152;

    // 0x140f4bc5c: mov rcx, rdx
    rcx = v8815;

    // 0x140f4bc69: imul rdx, rcx
    rdx = t153;

    // 0x140f4bc77: add rcx, rdx
    rcx = t154;

    // 0x140f4bc7a: imul rcx, qword ptr [rbp - 0x28]
    rcx = v8856;

    // 0x140f4bc7f: sub rdx, rcx
    rdx = t155;

    // 0x140f4bc8c: add rsi, rdx
    rsi = t156;

    // 0x140f4bc93: sub rdx, rsi
    rdx = v8868;

    // 0x140f4bca0: add rdi, rdx
    rdi = t157;

    // 0x140f4bca3: imul rdi, r9
    rdi = v8900;

    // 0x140f4bca7: sub rdx, rdi
    rdx = t158;

    // 0x140f4bcb4: add r8, rdx
    r8 = t159;

    // 0x140f4bcb7: imul r8, qword ptr [rbp - 0xc8]
    r8 = v8922;

    // 0x140f4bcbf: sub rdx, r8
    rdx = t160;

    // 0x140f4bccc: add r9, rdx
    r9 = t161;

    // 0x140f4bcd3: add rax, r11
    rax = t162;

    // 0x140f4bcd6: add rax, rcx
    rax = t163;

    // 0x140f4bcd9: add rax, rsi
    rax = v8964;

    // 0x140f4bcdc: add rax, rdi
    rax = t164;

    // 0x140f4bcdf: add rax, r8
    rax = t165;

    // 0x140f4bce2: add rax, r9
    rax = v8988;

    // 0x140f4bcef: add rcx, rax
    rcx = t166;

    // 0x140f4bcf2: add rcx, qword ptr [rbp - 0x10]
    rcx = t167;

    // 0x140f4bcfd: pop rbp
    rbp = v2057;

    // 0x1403f65ce: mov rsp, r12
    rsp = v8399;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v8414;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7355;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v8438;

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
    r9 = v8451;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v8108;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v8475;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v8193;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = v8499;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v8260;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v8268;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v8644;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v9054;

    // 0x14014ff7b: mov rax, rcx
    rax = v9048;

    // 0x14014ff88: mov r10, rsi
    r10 = v9182;

    // 0x14014ff8b: imul r10, r8
    r10 = t168;

    // 0x14014ff8f: mov rbx, r10
    rbx = v9190;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t169;

    // 0x14014ff96: mov rcx, r10
    rcx = v9190;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t170;

    // 0x14014ff9d: shr rbx, cl
    rbx = t171;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v9104;

    // 0x14014ffa3: xor rbx, r10
    rbx = t172;

    // 0x14014ffa6: imul rbx, r8
    rbx = t173;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t174;

    // 0x14014ffad: shl rax, 0x30
    rax = t175;

    // 0x14014ffb1: or rax, r9
    rax = t176;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t177;

    // 0x14014ffc9: neg rcx
    rcx = t178;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t179;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t180;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t181;

    // 0x14014fff8: imul rdx, rbx
    rdx = t182;

    // 0x140150003: sub r9, rdx
    r9 = t183;

    // 0x140150006: mov rdx, rax
    rdx = v9246;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t184;
    *(uint8_t*)0x7fff001fee4e = t185;
    *(uint8_t*)0x7fff001fee4d = t186;
    *(uint8_t*)0x7fff001fee4c = t187;
    *(uint8_t*)0x7fff001fee4b = t188;
    *(uint8_t*)0x7fff001fee4a = t189;
    *(uint8_t*)0x7fff001fee49 = t190;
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
    *(uint8_t*)0x7fff001fee77 = t191;
    *(uint8_t*)0x7fff001fee76 = t192;
    *(uint8_t*)0x7fff001fee75 = t193;
    *(uint8_t*)0x7fff001fee74 = t194;
    *(uint8_t*)0x7fff001fee73 = t195;
    *(uint8_t*)0x7fff001fee72 = t196;
    *(uint8_t*)0x7fff001fee71 = t197;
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
    *(uint8_t*)0x7fff001fee97 = t198;
    *(uint8_t*)0x7fff001fee96 = t199;
    *(uint8_t*)0x7fff001fee95 = t200;
    *(uint8_t*)0x7fff001fee94 = t201;
    *(uint8_t*)0x7fff001fee93 = t202;
    *(uint8_t*)0x7fff001fee92 = t203;
    *(uint8_t*)0x7fff001fee91 = t204;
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
    *(uint8_t*)0x7fff001feecf = t205;
    *(uint8_t*)0x7fff001feece = t206;
    *(uint8_t*)0x7fff001feecd = t207;
    *(uint8_t*)0x7fff001feecc = t208;
    *(uint8_t*)0x7fff001feecb = t209;
    *(uint8_t*)0x7fff001feeca = t210;
    *(uint8_t*)0x7fff001feec9 = t211;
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
    *(uint8_t*)0x7fff001fee27 = t212;
    *(uint8_t*)0x7fff001fee26 = t213;
    *(uint8_t*)0x7fff001fee25 = t214;
    *(uint8_t*)0x7fff001fee24 = t215;
    *(uint8_t*)0x7fff001fee23 = t216;
    *(uint8_t*)0x7fff001fee22 = t217;
    *(uint8_t*)0x7fff001fee21 = t218;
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
    *(uint8_t*)0x7fff001fef2f = t219;
    *(uint8_t*)0x7fff001fef2e = t220;
    *(uint8_t*)0x7fff001fef2d = t221;
    *(uint8_t*)0x7fff001fef2c = t222;
    *(uint8_t*)0x7fff001fef2b = t223;
    *(uint8_t*)0x7fff001fef2a = t224;
    *(uint8_t*)0x7fff001fef29 = t225;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t226;
    *(uint8_t*)0x7fff001fef3e = t227;
    *(uint8_t*)0x7fff001fef3d = t228;
    *(uint8_t*)0x7fff001fef3c = t229;
    *(uint8_t*)0x7fff001fef3b = t230;
    *(uint8_t*)0x7fff001fef3a = t231;
    *(uint8_t*)0x7fff001fef39 = t232;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t233;
    *(uint8_t*)0x7fff001fef46 = t234;
    *(uint8_t*)0x7fff001fef45 = t235;
    *(uint8_t*)0x7fff001fef44 = t236;
    *(uint8_t*)0x7fff001fef43 = t237;
    *(uint8_t*)0x7fff001fef42 = t238;
    *(uint8_t*)0x7fff001fef41 = t239;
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
    *(uint8_t*)0x7fff001fef67 = t240;
    *(uint8_t*)0x7fff001fef66 = t241;
    *(uint8_t*)0x7fff001fef65 = t242;
    *(uint8_t*)0x7fff001fef64 = t243;
    *(uint8_t*)0x7fff001fef63 = t244;
    *(uint8_t*)0x7fff001fef62 = t245;
    *(uint8_t*)0x7fff001fef61 = t246;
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
    *(uint8_t*)0x7fff001fef97 = t247;
    *(uint8_t*)0x7fff001fef96 = t248;
    *(uint8_t*)0x7fff001fef95 = t249;
    *(uint8_t*)0x7fff001fef94 = t250;
    *(uint8_t*)0x7fff001fef93 = t251;
    *(uint8_t*)0x7fff001fef92 = t252;
    *(uint8_t*)0x7fff001fef91 = t253;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t254;
    *(uint8_t*)0x7fff001fef9e = t255;
    *(uint8_t*)0x7fff001fef9d = t256;
    *(uint8_t*)0x7fff001fef9c = t257;
    *(uint8_t*)0x7fff001fef9b = t258;
    *(uint8_t*)0x7fff001fef9a = t259;
    *(uint8_t*)0x7fff001fef99 = t260;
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
    *(uint8_t*)0x7fff001fefb7 = t261;
    *(uint8_t*)0x7fff001fefb6 = t262;
    *(uint8_t*)0x7fff001fefb5 = t263;
    *(uint8_t*)0x7fff001fefb4 = t264;
    *(uint8_t*)0x7fff001fefb3 = t265;
    *(uint8_t*)0x7fff001fefb2 = t266;
    *(uint8_t*)0x7fff001fefb1 = t267;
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

    // 0x1403ec552: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x142205400: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14220540e: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x142205423: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x140f4a957: push rbp
    *(uint8_t*)0x7fff001fee37 = t240;
    *(uint8_t*)0x7fff001fee36 = t241;
    *(uint8_t*)0x7fff001fee35 = t242;
    *(uint8_t*)0x7fff001fee34 = t243;
    *(uint8_t*)0x7fff001fee33 = t244;
    *(uint8_t*)0x7fff001fee32 = t245;
    *(uint8_t*)0x7fff001fee31 = t246;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140f4a993: cmp rcx, rax
    *(bytes<0>*)<sym> = v2822;

    // 0x140f4a9a3: mov qword ptr [rbp - 0x60], rdx
    *(uint64_t*)0x7fff001fedd0 = v2863;

    // 0x140f4a9b4: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x16f801e2f5dbb70f;

    // 0x140f4a9b7: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x140f4a9c5: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x16f801e2f5dbb710;

    // 0x140f4a9d8: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0x565780194468a444;

    // 0x140f4a9eb: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0x565780194468a443;

    // 0x140f4a9f4: mov qword ptr [rbp - 0xf0], rdx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v2949;

    // 0x140f4aa03: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v2971;

    // 0x140f4aa15: mov qword ptr [rbp - 0x50], rdx
    *(uint64_t*)0x7fff001fede0 = v2994;

    // 0x140f4aa25: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0x3a9abf58c6dbe00;

    // 0x140f4aa2b: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v3026;

    // 0x140f4aae6: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v3247;

    // 0x140f4aaea: mov qword ptr [rbp - 0x78], r15
    *(uint64_t*)0x7fff001fedb8 = v3126;

    // 0x140f4ab0b: mov qword ptr [rbp - 0x88], r8
    *(uint64_t*)0x7fff001feda8 = v3313;

    // 0x140f4ab26: mov qword ptr [rbp - 0x80], r9
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v3342;

    // 0x140f4ab3e: mov qword ptr [rbp - 0x140], r9
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v3371;

    // 0x140f4ab58: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v3402;

    // 0x140f4ab67: mov qword ptr [rbp - 0x38], r12
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x7f;
    *(uint8_t*)0x7fff001fedfc = 0xff;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x1f;
    *(uint8_t*)0x7fff001fedf9 = 0xee;
    *(uint64_t*)0x7fff001fedf8 = v2673;

    // 0x140f4abd9: mov qword ptr [rbp - 0xe8], r9
    *(uint8_t*)0x7fff001fed4f = 0x3c;
    *(uint8_t*)0x7fff001fed4e = 0xa1;
    *(uint8_t*)0x7fff001fed4d = 0xcb;
    *(uint8_t*)0x7fff001fed4c = 0x77;
    *(uint8_t*)0x7fff001fed4b = 0x17;
    *(uint8_t*)0x7fff001fed4a = 0xe5;
    *(uint8_t*)0x7fff001fed49 = 0x55;
    *(uint64_t*)0x7fff001fed48 = v3439;

    // 0x140f4ac05: mov qword ptr [rbp - 0x168], rcx
    *(uint8_t*)0x7fff001feccf = 0x47;
    *(uint8_t*)0x7fff001fecce = 0x76;
    *(uint8_t*)0x7fff001feccd = 0x2a;
    *(uint8_t*)0x7fff001feccc = 0x47;
    *(uint8_t*)0x7fff001feccb = 0xa7;
    *(uint8_t*)0x7fff001fecca = 0x77;
    *(uint8_t*)0x7fff001fecc9 = 0x6a;
    *(uint64_t*)0x7fff001fecc8 = v3601;

    // 0x140f4ac16: mov qword ptr [rbp - 0x70], r11
    *(uint64_t*)0x7fff001fedc0 = v3526;

    // 0x140f4ac27: mov qword ptr [rbp - 0x170], rdx
    *(uint8_t*)0x7fff001fecc7 = 0xac;
    *(uint8_t*)0x7fff001fecc6 = 0x63;
    *(uint8_t*)0x7fff001fecc5 = 0xf1;
    *(uint8_t*)0x7fff001fecc4 = 0x6e;
    *(uint8_t*)0x7fff001fecc3 = 0x7e;
    *(uint8_t*)0x7fff001fecc2 = 0xd6;
    *(uint8_t*)0x7fff001fecc1 = 0x96;
    *(uint64_t*)0x7fff001fecc0 = v3650;

    // 0x140f4ac7b: mov qword ptr [rbp - 0x160], rax
    *(uint8_t*)0x7fff001fecd7 = 0xe5;
    *(uint8_t*)0x7fff001fecd6 = 0xf0;
    *(uint8_t*)0x7fff001fecd5 = 0x41;
    *(uint8_t*)0x7fff001fecd4 = 0xd8;
    *(uint8_t*)0x7fff001fecd3 = 0x39;
    *(uint8_t*)0x7fff001fecd2 = 0xa6;
    *(uint8_t*)0x7fff001fecd1 = 0xae;
    *(uint64_t*)0x7fff001fecd0 = v3760;

    // 0x140f4acb5: mov qword ptr [rbp - 0x30], rdi
    *(uint64_t*)0x7fff001fee00 = v3824;

    // 0x140f4ad2b: mov qword ptr [rbp - 0x68], r8
    *(uint64_t*)0x7fff001fedc8 = v3851;

    // 0x140f4ad82: mov qword ptr [rbp - 0x90], r10
    *(uint8_t*)0x7fff001feda7 = 0xcf;
    *(uint8_t*)0x7fff001feda6 = 0x31;
    *(uint8_t*)0x7fff001feda5 = 0x26;
    *(uint8_t*)0x7fff001feda4 = 0x81;
    *(uint8_t*)0x7fff001feda3 = 0xe0;
    *(uint8_t*)0x7fff001feda2 = 0x54;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v3245;

    // 0x140f4ad98: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v4112;

    // 0x140f4adac: mov qword ptr [rbp - 0x20], rdi
    *(uint64_t*)0x7fff001fee10 = v4141;

    // 0x140f4adb3: mov qword ptr [rbp - 0xd0], rsi
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v4159;

    // 0x140f4adbd: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v4177;

    // 0x140f4adca: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v4192;

    // 0x140f4add7: mov qword ptr [rbp - 0x158], rdx
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v4212;

    // 0x140f4ae2f: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v4275;

    // 0x140f4ae5e: mov qword ptr [rbp - 0xb8], r14
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v2831;

    // 0x140f4ae8f: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v4382;

    // 0x140f4aed7: mov qword ptr [rbp - 0x148], r11
    *(uint8_t*)0x7fff001fecef = t268;
    *(uint8_t*)0x7fff001fecee = t269;
    *(uint8_t*)0x7fff001feced = t270;
    *(uint8_t*)0x7fff001fecec = t271;
    *(uint8_t*)0x7fff001feceb = t272;
    *(uint8_t*)0x7fff001fecea = t273;
    *(uint8_t*)0x7fff001fece9 = t274;
    *(uint64_t*)0x7fff001fece8 = v4486;

    // 0x140f4aee6: mov qword ptr [rbp - 0x150], rbx
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v4501;

    // 0x140f4aef5: mov qword ptr [rbp - 0x40], r10
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x3;
    *(uint64_t*)0x7fff001fedf0 = v4518;

    // 0x140f4af0b: cmp r11d, r15d
    *(bytes<0>*)<sym> = 0xfd5003f1;

    // 0x140f4af47: cmp qword ptr [rbp - 0x18], r14
    *(bytes<0>*)<sym> = v4382;

    // 0x140f4af4f: cmp rdi, r14
    *(bytes<0>*)<sym> = v4426;

    // 0x140f4af6c: cmp ebx, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140f4afc2: cmp r11d, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x140f4afcb: test eax, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x140f4afda: cmp edi, r13d
    *(bytes<0>*)<sym> = 0x4821caf;

    // 0x140f4b02c: mov qword ptr [rbp - 0x138], rdi
    *(uint8_t*)0x7fff001fecff = t275;
    *(uint8_t*)0x7fff001fecfe = t276;
    *(uint8_t*)0x7fff001fecfd = t277;
    *(uint8_t*)0x7fff001fecfc = t278;
    *(uint8_t*)0x7fff001fecfb = t279;
    *(uint8_t*)0x7fff001fecfa = t280;
    *(uint8_t*)0x7fff001fecf9 = t281;
    *(uint64_t*)0x7fff001fecf8 = v4969;

    // 0x140f4b036: mov qword ptr [rbp - 0x120], r13
    *(uint8_t*)0x7fff001fed17 = 0x89;
    *(uint8_t*)0x7fff001fed16 = 0x64;
    *(uint8_t*)0x7fff001fed15 = 0x10;
    *(uint8_t*)0x7fff001fed14 = 0xe5;
    *(uint8_t*)0x7fff001fed13 = 0x7a;
    *(uint8_t*)0x7fff001fed12 = 0xaf;
    *(uint8_t*)0x7fff001fed11 = 0xfc;
    *(uint64_t*)0x7fff001fed10 = v4941;

    // 0x140f4b044: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x1;
    *(uint8_t*)0x7fff001fee1b = 0x40;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x3d;
    *(uint64_t*)0x7fff001fee18 = v5001;

    // 0x140f4b071: cmp r12d, edx
    *(bytes<0>*)<sym> = 0x55003f1;

    // 0x140f4b0a0: cmp r10d, 0x37de351
    *(bytes<0>*)<sym> = 0xfc821cb0;

    // 0x140f4b0af: cmp ecx, r15d
    *(bytes<0>*)<sym> = 0x37de350;

    // 0x140f4b1b8: cmp r9, rax
    *(bytes<0>*)<sym> = 0xaa8cf4c2c6bb7670;

    // 0x140f4b1c2: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = 0x92;
    *(uint8_t*)0x7fff001fed5e = 0x63;
    *(uint8_t*)0x7fff001fed5d = 0x41;
    *(uint8_t*)0x7fff001fed5c = 0xb8;
    *(uint8_t*)0x7fff001fed5b = 0xc2;
    *(uint8_t*)0x7fff001fed5a = 0x6b;
    *(uint8_t*)0x7fff001fed59 = 0x85;
    *(uint64_t*)0x7fff001fed58 = v5524;

    // 0x140f4b1cd: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = t282;
    *(uint8_t*)0x7fff001fed2e = t283;
    *(uint8_t*)0x7fff001fed2d = t284;
    *(uint8_t*)0x7fff001fed2c = t285;
    *(uint8_t*)0x7fff001fed2b = t286;
    *(uint8_t*)0x7fff001fed2a = t287;
    *(uint8_t*)0x7fff001fed29 = t288;
    *(uint64_t*)0x7fff001fed28 = v5537;

    // 0x140f4b1d8: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = t289;
    *(uint8_t*)0x7fff001fed26 = t290;
    *(uint8_t*)0x7fff001fed25 = t291;
    *(uint8_t*)0x7fff001fed24 = t292;
    *(uint8_t*)0x7fff001fed23 = t293;
    *(uint8_t*)0x7fff001fed22 = t294;
    *(uint8_t*)0x7fff001fed21 = t295;
    *(uint64_t*)0x7fff001fed20 = v5550;

    // 0x140f4b1e3: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = t296;
    *(uint8_t*)0x7fff001fed1e = t297;
    *(uint8_t*)0x7fff001fed1d = t298;
    *(uint8_t*)0x7fff001fed1c = t299;
    *(uint8_t*)0x7fff001fed1b = t300;
    *(uint8_t*)0x7fff001fed1a = t301;
    *(uint8_t*)0x7fff001fed19 = t302;
    *(uint64_t*)0x7fff001fed18 = v5563;

    // 0x140f4b1f1: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = t303;
    *(uint8_t*)0x7fff001fed06 = t304;
    *(uint8_t*)0x7fff001fed05 = t305;
    *(uint8_t*)0x7fff001fed04 = t306;
    *(uint8_t*)0x7fff001fed03 = t307;
    *(uint8_t*)0x7fff001fed02 = t308;
    *(uint8_t*)0x7fff001fed01 = t309;
    *(uint64_t*)0x7fff001fed00 = v5576;

    // 0x140f4b1ff: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = t310;
    *(uint8_t*)0x7fff001fed9e = t311;
    *(uint8_t*)0x7fff001fed9d = t312;
    *(uint8_t*)0x7fff001fed9c = t313;
    *(uint8_t*)0x7fff001fed9b = t314;
    *(uint8_t*)0x7fff001fed9a = t315;
    *(uint8_t*)0x7fff001fed99 = t316;
    *(uint64_t*)0x7fff001fed98 = v5589;

    // 0x140f4b20d: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = t317;
    *(uint8_t*)0x7fff001fed8e = t318;
    *(uint8_t*)0x7fff001fed8d = t319;
    *(uint8_t*)0x7fff001fed8c = t320;
    *(uint8_t*)0x7fff001fed8b = t321;
    *(uint8_t*)0x7fff001fed8a = t322;
    *(uint8_t*)0x7fff001fed89 = t323;
    *(uint64_t*)0x7fff001fed88 = v5602;

    // 0x140f4b21b: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = t324;
    *(uint8_t*)0x7fff001fed76 = t325;
    *(uint8_t*)0x7fff001fed75 = t326;
    *(uint8_t*)0x7fff001fed74 = t327;
    *(uint8_t*)0x7fff001fed73 = t328;
    *(uint8_t*)0x7fff001fed72 = t329;
    *(uint8_t*)0x7fff001fed71 = t330;
    *(uint64_t*)0x7fff001fed70 = v5615;

    // 0x140f4b229: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = t331;
    *(uint8_t*)0x7fff001fed86 = t332;
    *(uint8_t*)0x7fff001fed85 = t333;
    *(uint8_t*)0x7fff001fed84 = t334;
    *(uint8_t*)0x7fff001fed83 = t335;
    *(uint8_t*)0x7fff001fed82 = t336;
    *(uint8_t*)0x7fff001fed81 = t337;
    *(uint64_t*)0x7fff001fed80 = v5628;

    // 0x140f4b249: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v5658;

    // 0x140f4b25b: mov qword ptr [rdx + r10], rax
    *(uint8_t*)0x7fff001ff08f = 0x89;
    *(uint8_t*)0x7fff001ff08e = 0x64;
    *(uint8_t*)0x7fff001ff08d = 0x10;
    *(uint8_t*)0x7fff001ff08c = 0xe5;
    *(uint8_t*)0x7fff001ff08b = 0x7a;
    *(uint8_t*)0x7fff001ff08a = 0xaf;
    *(uint8_t*)0x7fff001ff089 = 0xfc;
    *(uint64_t*)0x7fff001ff088 = v5673;

    // 0x140f4b2fe: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v5869;

    // 0x140f4b313: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v5884;

    // 0x140f4b32f: cmp rdx, 8
    *(bytes<0>*)<sym> = 0x0;

    // 0x140f4b363: cmp sil, bl
    *(bytes<0>*)<sym> = 0x4;

    // 0x140f4b38b: cmp bl, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x140f4b392: cmp dl, r8b
    *(bytes<0>*)<sym> = 0x3;

    // 0x140f4b3ad: mov byte ptr [r10 + rax], r12b
    *(uint8_t*)0x7fff001fed38 = 0xdc;

    // 0x140f4b51e: mov qword ptr [rbp - 0x58], r10
    *(uint8_t*)0x7fff001feddf = t338;
    *(uint8_t*)0x7fff001fedde = t339;
    *(uint8_t*)0x7fff001feddd = t340;
    *(uint8_t*)0x7fff001feddc = t341;
    *(uint8_t*)0x7fff001feddb = t342;
    *(uint8_t*)0x7fff001fedda = t343;
    *(uint8_t*)0x7fff001fedd9 = t344;
    *(uint64_t*)0x7fff001fedd8 = v6561;

    // 0x140f4b576: cmp rbx, rcx
    *(bytes<0>*)<sym> = t345;

    // 0x140f4b5b3: mov qword ptr [rcx + rax], rsi
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v6313;

    // 0x140f4b5b7: and r10d, edx
    *(bytes<0>*)<sym> = t346;

    // 0x140f4b5ba: mov qword ptr [rbp - 0x48], r10
    *(uint8_t*)0x7fff001fedef = t347;
    *(uint8_t*)0x7fff001fedee = t348;
    *(uint8_t*)0x7fff001feded = t349;
    *(uint8_t*)0x7fff001fedec = t350;
    *(uint8_t*)0x7fff001fedeb = t351;
    *(uint8_t*)0x7fff001fedea = t352;
    *(uint8_t*)0x7fff001fede9 = t353;
    *(uint64_t*)0x7fff001fede8 = v6740;

    // 0x140f4b5cc: mov qword ptr [rbp - 0x78], r11
    *(uint8_t*)0x7fff001fedbf = 0x4e;
    *(uint8_t*)0x7fff001fedbe = 0x37;
    *(uint8_t*)0x7fff001fedbd = 0x7;
    *(uint8_t*)0x7fff001fedbc = 0x12;
    *(uint8_t*)0x7fff001fedbb = 0x7a;
    *(uint8_t*)0x7fff001fedba = 0x44;
    *(uint8_t*)0x7fff001fedb9 = 0xdc;
    *(uint64_t*)0x7fff001fedb8 = v6769;

    // 0x140f4b699: mov qword ptr [rbp - 0x70], r12
    *(uint8_t*)0x7fff001fedc7 = 0xb0;
    *(uint8_t*)0x7fff001fedc6 = 0xa6;
    *(uint8_t*)0x7fff001fedc5 = 0x28;
    *(uint8_t*)0x7fff001fedc4 = 0x14;
    *(uint8_t*)0x7fff001fedc3 = 0xdc;
    *(uint8_t*)0x7fff001fedc2 = 0x6b;
    *(uint8_t*)0x7fff001fedc1 = 0xa3;
    *(uint64_t*)0x7fff001fedc0 = v7000;

    // 0x140f4b705: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t354;
    *(uint8_t*)0x7fff001fee26 = t355;
    *(uint8_t*)0x7fff001fee25 = t356;
    *(uint8_t*)0x7fff001fee24 = t357;
    *(uint8_t*)0x7fff001fee23 = t358;
    *(uint8_t*)0x7fff001fee22 = t359;
    *(uint8_t*)0x7fff001fee21 = t360;
    *(uint64_t*)0x7fff001fee20 = v7126;

    // 0x140f4b737: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v7147;

    // 0x140f4b772: mov qword ptr [rbp - 0x68], r11
    *(uint8_t*)0x7fff001fedcf = t361;
    *(uint8_t*)0x7fff001fedce = t362;
    *(uint8_t*)0x7fff001fedcd = t363;
    *(uint8_t*)0x7fff001fedcc = t364;
    *(uint8_t*)0x7fff001fedcb = t365;
    *(uint8_t*)0x7fff001fedca = t366;
    *(uint8_t*)0x7fff001fedc9 = t367;
    *(uint64_t*)0x7fff001fedc8 = v7274;

    // 0x140f4b829: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = t368;
    *(uint8_t*)0x7fff001fee16 = t369;
    *(uint8_t*)0x7fff001fee15 = t370;
    *(uint8_t*)0x7fff001fee14 = t371;
    *(uint8_t*)0x7fff001fee13 = t372;
    *(uint8_t*)0x7fff001fee12 = t373;
    *(uint8_t*)0x7fff001fee11 = t374;
    *(uint64_t*)0x7fff001fee10 = v7446;

    // 0x140f4b846: mov qword ptr [rbp - 0x98], rsi
    *(uint8_t*)0x7fff001fed9f = t375;
    *(uint8_t*)0x7fff001fed9e = t376;
    *(uint8_t*)0x7fff001fed9d = t377;
    *(uint8_t*)0x7fff001fed9c = t378;
    *(uint8_t*)0x7fff001fed9b = t379;
    *(uint8_t*)0x7fff001fed9a = t380;
    *(uint8_t*)0x7fff001fed99 = t381;
    *(uint64_t*)0x7fff001fed98 = v7477;

    // 0x140f4b857: or eax, r14d
    *(bytes<0>*)<sym> = t382;

    // 0x140f4b85a: lea ecx, [r15 + r14]
    *(bytes<0>*)<sym> = t382;

    // 0x140f4b86e: mov qword ptr [rbp - 0x88], rdi
    *(uint8_t*)0x7fff001fedaf = t383;
    *(uint8_t*)0x7fff001fedae = t384;
    *(uint8_t*)0x7fff001fedad = t385;
    *(uint8_t*)0x7fff001fedac = t386;
    *(uint8_t*)0x7fff001fedab = t387;
    *(uint8_t*)0x7fff001fedaa = t388;
    *(uint8_t*)0x7fff001feda9 = t389;
    *(uint64_t*)0x7fff001feda8 = v7530;

    // 0x140f4b875: mov edi, r14d
    *(bytes<0>*)<sym> = t382;

    // 0x140f4b87d: and edi, eax
    *(bytes<0>*)<sym> = t390;

    // 0x140f4b87f: and esi, eax
    *(bytes<0>*)<sym> = t391;

    // 0x140f4b897: mov r8d, eax
    *(bytes<0>*)<sym> = t392;

    // 0x140f4b89a: and r8d, r11d
    *(bytes<0>*)<sym> = t393;

    // 0x140f4b89d: lea ebx, [r10 + rax]
    *(bytes<0>*)<sym> = t392;

    // 0x140f4b8a1: or eax, r10d
    *(bytes<0>*)<sym> = t392;

    // 0x140f4b8a7: cmp edi, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x140f4b8af: cmp ecx, esi
    *(bytes<0>*)<sym> = t394;

    // 0x140f4b8ba: and esi, r11d
    *(bytes<0>*)<sym> = t395;

    // 0x140f4b8bf: sub ebx, edi
    *(bytes<0>*)<sym> = t396;

    // 0x140f4b8c1: and r11d, ebx
    *(bytes<0>*)<sym> = t397;

    // 0x140f4b8d6: or ebx, r14d
    *(bytes<0>*)<sym> = t398;

    // 0x140f4b8db: cmp r8d, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x140f4b8e7: test r10d, 0x7ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140f4b8fa: cmp r11d, esi
    *(bytes<0>*)<sym> = t399;

    // 0x140f4b900: add eax, edi
    *(bytes<0>*)<sym> = t400;

    // 0x140f4b902: neg eax
    *(bytes<0>*)<sym> = t401;

    // 0x140f4b906: test eax, 0x7ffffff
    *(bytes<0>*)<sym> = t402;

    // 0x140f4b90f: and esi, edi
    *(bytes<0>*)<sym> = t403;

    // 0x140f4b911: or esi, edx
    *(bytes<0>*)<sym> = t404;

    // 0x140f4b913: add esi, ebx
    *(bytes<0>*)<sym> = t405;

    // 0x140f4b915: add r15d, r14d
    *(bytes<0>*)<sym> = t398;

    // 0x140f4b91b: sub r15d, esi
    *(bytes<0>*)<sym> = t406;

    // 0x140f4b95c: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t407;
    *(uint8_t*)0x7fff001fee16 = t408;
    *(uint8_t*)0x7fff001fee15 = t409;
    *(uint8_t*)0x7fff001fee14 = t410;
    *(uint8_t*)0x7fff001fee13 = t411;
    *(uint8_t*)0x7fff001fee12 = t412;
    *(uint8_t*)0x7fff001fee11 = t413;
    *(uint64_t*)0x7fff001fee10 = v7941;

    // 0x140f4bacc: and ebx, 0x20df4
    *(bytes<0>*)<sym> = t414;

    // 0x140f4bad7: cmp rsi, r8
    *(bytes<0>*)<sym> = t415;

    // 0x140f4badd: or ebx, r12d
    *(bytes<0>*)<sym> = t416;

    // 0x140f4bae0: cmp r8, rdi
    *(bytes<0>*)<sym> = t417;

    // 0x140f4baeb: mov qword ptr [r12], rdi
    *(uint8_t*)0x7fff001fee47 = t418;
    *(uint8_t*)0x7fff001fee46 = t419;
    *(uint8_t*)0x7fff001fee45 = t420;
    *(uint8_t*)0x7fff001fee44 = t421;
    *(uint8_t*)0x7fff001fee43 = t422;
    *(uint8_t*)0x7fff001fee42 = t423;
    *(uint8_t*)0x7fff001fee41 = t424;
    *(uint64_t*)0x7fff001fee40 = v8401;

    // 0x140f4baf3: mov qword ptr [r12 + 8], rdi
    *(uint8_t*)0x7fff001fee4f = t425;
    *(uint8_t*)0x7fff001fee4e = t426;
    *(uint8_t*)0x7fff001fee4d = t427;
    *(uint8_t*)0x7fff001fee4c = t428;
    *(uint8_t*)0x7fff001fee4b = t429;
    *(uint8_t*)0x7fff001fee4a = t430;
    *(uint8_t*)0x7fff001fee49 = t431;
    *(uint64_t*)0x7fff001fee48 = v8414;

    // 0x140f4baf8: mov qword ptr [r12 + 0x30], r13
    *(uint8_t*)0x7fff001fee77 = t432;
    *(uint8_t*)0x7fff001fee76 = t433;
    *(uint8_t*)0x7fff001fee75 = t434;
    *(uint8_t*)0x7fff001fee74 = t435;
    *(uint8_t*)0x7fff001fee73 = t436;
    *(uint8_t*)0x7fff001fee72 = t437;
    *(uint8_t*)0x7fff001fee71 = t438;
    *(uint64_t*)0x7fff001fee70 = v7355;

    // 0x140f4bb04: mov qword ptr [r12 + 0x50], rdi
    *(uint8_t*)0x7fff001fee97 = t439;
    *(uint8_t*)0x7fff001fee96 = t440;
    *(uint8_t*)0x7fff001fee95 = t441;
    *(uint8_t*)0x7fff001fee94 = t442;
    *(uint8_t*)0x7fff001fee93 = t443;
    *(uint8_t*)0x7fff001fee92 = t444;
    *(uint8_t*)0x7fff001fee91 = t445;
    *(uint64_t*)0x7fff001fee90 = v8438;

    // 0x140f4bb0d: mov qword ptr [r12 + 0xe8], rdi
    *(uint8_t*)0x7fff001fef2f = t446;
    *(uint8_t*)0x7fff001fef2e = t447;
    *(uint8_t*)0x7fff001fef2d = t448;
    *(uint8_t*)0x7fff001fef2c = t449;
    *(uint8_t*)0x7fff001fef2b = t450;
    *(uint8_t*)0x7fff001fef2a = t451;
    *(uint8_t*)0x7fff001fef29 = t452;
    *(uint64_t*)0x7fff001fef28 = v8451;

    // 0x140f4bb15: mov qword ptr [r12 + 0xf0], rdx
    *(uint8_t*)0x7fff001fef37 = 0x89;
    *(uint8_t*)0x7fff001fef36 = 0x64;
    *(uint8_t*)0x7fff001fef35 = 0x10;
    *(uint8_t*)0x7fff001fef34 = 0xe5;
    *(uint8_t*)0x7fff001fef33 = 0x7a;
    *(uint8_t*)0x7fff001fef32 = 0xaf;
    *(uint8_t*)0x7fff001fef31 = 0xfc;
    *(uint64_t*)0x7fff001fef30 = v8108;

    // 0x140f4bb24: mov qword ptr [r12 + 0xf8], rdx
    *(uint8_t*)0x7fff001fef3f = t453;
    *(uint8_t*)0x7fff001fef3e = t454;
    *(uint8_t*)0x7fff001fef3d = t455;
    *(uint8_t*)0x7fff001fef3c = t456;
    *(uint8_t*)0x7fff001fef3b = t457;
    *(uint8_t*)0x7fff001fef3a = t458;
    *(uint8_t*)0x7fff001fef39 = t459;
    *(uint64_t*)0x7fff001fef38 = v8475;

    // 0x140f4bb2c: mov qword ptr [r12 + 0x100], rcx
    *(uint8_t*)0x7fff001fef47 = t460;
    *(uint8_t*)0x7fff001fef46 = t461;
    *(uint8_t*)0x7fff001fef45 = t462;
    *(uint8_t*)0x7fff001fef44 = t463;
    *(uint8_t*)0x7fff001fef43 = t464;
    *(uint8_t*)0x7fff001fef42 = t465;
    *(uint8_t*)0x7fff001fef41 = t466;
    *(uint64_t*)0x7fff001fef40 = v8193;

    // 0x140f4bb3b: mov qword ptr [r12 + 0x128], rcx
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = v8499;

    // 0x140f4bb43: mov qword ptr [r12 + 0x150], r14
    *(uint8_t*)0x7fff001fef97 = t467;
    *(uint8_t*)0x7fff001fef96 = t468;
    *(uint8_t*)0x7fff001fef95 = t469;
    *(uint8_t*)0x7fff001fef94 = t470;
    *(uint8_t*)0x7fff001fef93 = t471;
    *(uint8_t*)0x7fff001fef92 = t472;
    *(uint8_t*)0x7fff001fef91 = t473;
    *(uint64_t*)0x7fff001fef90 = v8260;

    // 0x140f4bb4b: adc r10d, 0
    *(bytes<0>*)<sym> = t474;

    // 0x140f4bb4f: mov qword ptr [r12 + 0x158], r9
    *(uint8_t*)0x7fff001fef9f = t475;
    *(uint8_t*)0x7fff001fef9e = t476;
    *(uint8_t*)0x7fff001fef9d = t477;
    *(uint8_t*)0x7fff001fef9c = t478;
    *(uint8_t*)0x7fff001fef9b = t479;
    *(uint8_t*)0x7fff001fef9a = t480;
    *(uint8_t*)0x7fff001fef99 = t481;
    *(uint64_t*)0x7fff001fef98 = v8268;

    // 0x140f4bb57: sub r10d, ebx
    *(bytes<0>*)<sym> = t482;

    // 0x140f4bb5a: add r10d, 0x106fa
    *(bytes<0>*)<sym> = t483;

    // 0x140f4bba2: mov qword ptr [r12 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = t484;
    *(uint8_t*)0x7fff001fefb6 = t485;
    *(uint8_t*)0x7fff001fefb5 = t486;
    *(uint8_t*)0x7fff001fefb4 = t487;
    *(uint8_t*)0x7fff001fefb3 = t488;
    *(uint8_t*)0x7fff001fefb2 = t489;
    *(uint8_t*)0x7fff001fefb1 = t490;
    *(uint64_t*)0x7fff001fefb0 = v8644;

    // 0x140f4bc12: mov qword ptr [r12 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v8766;

    // 0x140f4bc46: mov qword ptr [r12 + 0x1a0], rcx
    *(uint8_t*)0x7fff001fefe7 = t491;
    *(uint8_t*)0x7fff001fefe6 = t492;
    *(uint8_t*)0x7fff001fefe5 = t493;
    *(uint8_t*)0x7fff001fefe4 = t494;
    *(uint8_t*)0x7fff001fefe3 = t495;
    *(uint8_t*)0x7fff001fefe2 = t496;
    *(uint8_t*)0x7fff001fefe1 = t497;
    *(uint64_t*)0x7fff001fefe0 = v8821;

    // 0x1403f65d1: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3f;
    *(uint8_t*)0x7fff001fee39 = 0x65;
    *(uint64_t*)0x7fff001fee38 = 0x1403f65d6;

    // 0x1403f65de: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3f;
    *(uint8_t*)0x7fff001feff9 = 0x65;
    *(uint64_t*)0x7fff001feff8 = 0x1403f65e2;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t498;
    *(uint8_t*)0x7fff001feff6 = t499;
    *(uint8_t*)0x7fff001feff5 = t500;
    *(uint8_t*)0x7fff001feff4 = t501;
    *(uint8_t*)0x7fff001feff3 = t502;
    *(uint8_t*)0x7fff001feff2 = t503;
    *(uint8_t*)0x7fff001feff1 = t504;
    *(uint64_t*)0x7fff001feff0 = v9060;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t505;
    *(uint8_t*)0x7fff001fefee = t506;
    *(uint8_t*)0x7fff001fefed = t507;
    *(uint8_t*)0x7fff001fefec = t508;
    *(uint8_t*)0x7fff001fefeb = t509;
    *(uint8_t*)0x7fff001fefea = t510;
    *(uint8_t*)0x7fff001fefe9 = t511;
    *(uint64_t*)0x7fff001fefe8 = v9068;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t512;
    *(uint8_t*)0x7fff001fefe6 = t513;
    *(uint8_t*)0x7fff001fefe5 = t514;
    *(uint8_t*)0x7fff001fefe4 = t515;
    *(uint8_t*)0x7fff001fefe3 = t516;
    *(uint8_t*)0x7fff001fefe2 = t517;
    *(uint8_t*)0x7fff001fefe1 = t518;
    *(uint64_t*)0x7fff001fefe0 = v9100;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t519;
    *(uint8_t*)0x7fff001fefde = t520;
    *(uint8_t*)0x7fff001fefdd = t521;
    *(uint8_t*)0x7fff001fefdc = t522;
    *(uint8_t*)0x7fff001fefdb = t523;
    *(uint8_t*)0x7fff001fefda = t524;
    *(uint8_t*)0x7fff001fefd9 = t525;
    *(uint64_t*)0x7fff001fefd8 = v9098;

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
    *(uint8_t*)0x0 = t526;
    *(uint8_t*)0x0 = t526;

    // 0x17d7a31d5cd24614: add byte ptr [rax], al
    *(uint8_t*)0x0 = t527;
    *(uint8_t*)0x0 = t527;

    // 0x17d7a31d5cd24616: add byte ptr [rax], al
    *(uint8_t*)0x0 = t528;
    *(uint8_t*)0x0 = t528;

    // 0x17d7a31d5cd24618: add byte ptr [rax], al
    *(uint8_t*)0x0 = t529;
    *(uint8_t*)0x0 = t529;

    // 0x17d7a31d5cd2461a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t530;
    *(uint8_t*)0x0 = t530;

    // 0x17d7a31d5cd2461c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t531;
    *(uint8_t*)0x0 = t531;

    // 0x17d7a31d5cd2461e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t532;
    *(uint8_t*)0x0 = t532;

    // 0x17d7a31d5cd24620: add byte ptr [rax], al
    *(uint8_t*)0x0 = t533;
    *(uint8_t*)0x0 = t533;

    // 0x17d7a31d5cd24622: add byte ptr [rax], al
    *(uint8_t*)0x0 = t534;
    *(uint8_t*)0x0 = t534;

    // 0x17d7a31d5cd24624: add byte ptr [rax], al
    *(uint8_t*)0x0 = t535;
    *(uint8_t*)0x0 = t535;

    // 0x17d7a31d5cd24626: add byte ptr [rax], al
    *(uint8_t*)0x0 = t536;
    *(uint8_t*)0x0 = t536;

    // 0x17d7a31d5cd24628: add byte ptr [rax], al
    *(uint8_t*)0x0 = t537;
    *(uint8_t*)0x0 = t537;

    // 0x17d7a31d5cd2462a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t538;
    *(uint8_t*)0x0 = t538;

    // 0x17d7a31d5cd2462c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t539;
    *(uint8_t*)0x0 = t539;

    // 0x17d7a31d5cd2462e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t540;
    *(uint8_t*)0x0 = t540;

    // 0x17d7a31d5cd24630: add byte ptr [rax], al
    *(uint8_t*)0x0 = t541;
    *(uint8_t*)0x0 = t541;

    // 0x17d7a31d5cd24632: add byte ptr [rax], al
    *(uint8_t*)0x0 = t542;
    *(uint8_t*)0x0 = t542;

    // 0x17d7a31d5cd24634: add byte ptr [rax], al
    *(uint8_t*)0x0 = t543;
    *(uint8_t*)0x0 = t543;

    // 0x17d7a31d5cd24636: add byte ptr [rax], al
    *(uint8_t*)0x0 = t544;
    *(uint8_t*)0x0 = t544;

    // 0x17d7a31d5cd24638: add byte ptr [rax], al
    *(uint8_t*)0x0 = t545;
    *(uint8_t*)0x0 = t545;

    // 0x17d7a31d5cd2463a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t546;
    *(uint8_t*)0x0 = t546;

    // 0x17d7a31d5cd2463c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t547;
    *(uint8_t*)0x0 = t547;

    // 0x17d7a31d5cd2463e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t548;
    *(uint8_t*)0x0 = t548;

    // 0x17d7a31d5cd24640: add byte ptr [rax], al
    *(uint8_t*)0x0 = t549;
    *(uint8_t*)0x0 = t549;

    // 0x17d7a31d5cd24642: add byte ptr [rax], al
    *(uint8_t*)0x0 = t550;
    *(uint8_t*)0x0 = t550;

    // 0x17d7a31d5cd24644: add byte ptr [rax], al
    *(uint8_t*)0x0 = t551;
    *(uint8_t*)0x0 = t551;

    // 0x17d7a31d5cd24646: add byte ptr [rax], al
    *(uint8_t*)0x0 = t552;
    *(uint8_t*)0x0 = t552;

    // 0x17d7a31d5cd24648: add byte ptr [rax], al
    *(uint8_t*)0x0 = t553;
    *(uint8_t*)0x0 = t553;

    // 0x17d7a31d5cd2464a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t554;
    *(uint8_t*)0x0 = t554;

    // 0x17d7a31d5cd2464c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t555;
    *(uint8_t*)0x0 = t555;

    // 0x17d7a31d5cd2464e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t556;
    *(uint8_t*)0x0 = t556;

    // 0x17d7a31d5cd24650: add byte ptr [rax], al
    *(uint8_t*)0x0 = t557;
    *(uint8_t*)0x0 = t557;

    // 0x17d7a31d5cd24652: add byte ptr [rax], al
    *(uint8_t*)0x0 = t558;
    *(uint8_t*)0x0 = t558;

    // 0x17d7a31d5cd24654: add byte ptr [rax], al
    *(uint8_t*)0x0 = t559;
    *(uint8_t*)0x0 = t559;

    // 0x17d7a31d5cd24656: add byte ptr [rax], al
    *(uint8_t*)0x0 = t560;
    *(uint8_t*)0x0 = t560;

    // 0x17d7a31d5cd24658: add byte ptr [rax], al
    *(uint8_t*)0x0 = t561;
    *(uint8_t*)0x0 = t561;

    // 0x17d7a31d5cd2465a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t562;
    *(uint8_t*)0x0 = t562;

    // 0x17d7a31d5cd2465c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t563;
    *(uint8_t*)0x0 = t563;

    // 0x17d7a31d5cd2465e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t564;
    *(uint8_t*)0x0 = t564;

    // 0x17d7a31d5cd24660: add byte ptr [rax], al
    *(uint8_t*)0x0 = t565;
    *(uint8_t*)0x0 = t565;

    // 0x17d7a31d5cd24662: add byte ptr [rax], al
    *(uint8_t*)0x0 = t566;
    *(uint8_t*)0x0 = t566;

    // 0x17d7a31d5cd24664: add byte ptr [rax], al
    *(uint8_t*)0x0 = t567;
    *(uint8_t*)0x0 = t567;

    // 0x17d7a31d5cd24666: add byte ptr [rax], al
    *(uint8_t*)0x0 = t568;
    *(uint8_t*)0x0 = t568;
```
