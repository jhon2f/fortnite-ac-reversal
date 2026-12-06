# Devirtualized pseudocode — chain driver_140469f26

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140469f26` |
| seed | `0x3ea7a22485196a0d` |
| insns_emulated | `3712` |
| expected_insns | `1018` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x8f704458a60cef82` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 989 |
| raw mem_writes | 6422 |
| stmts after lifting | 2295 |
| constant-only writes before fold | 1269 |
| constant-only writes after fold  | 1269 |
| byte-stores coalesced | 124 |
| stmts killed by DCE | 669 |
| CSE duplicate RHS avoided | 71 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.40 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0xdc3596107e73cb60
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefb8
   rip = 0x8f704458a60cef84
```

## CSE common sub-expressions

```
    t1 = (v3321 * v2805)
    t2 = zext<?>(v3338)
    t3 = zext<?>(v3374)
    t4 = zext<?>(v3390)
    t5 = zext<?>(v3398)
    t6 = zext<?>(v3406)
    t7 = zext<?>(v3448)
    t8 = concat(extract<63:16>(v3449), extract<15:0>(v3448))
    t9 = zext<?>(v3495)
   t10 = zext<?>(v3504)
   t11 = zext<?>(v3512)
   t12 = (v4519 - v4521)
   t13 = (v4533 + v4523)
   t14 = (v4548 + v4540)
   t15 = (v4560 + v4523)
   t16 = (v4567 - v4575)
   t17 = (v4589 + v4581)
   t18 = (v4575 + v4521)
   t19 = (v4607 + v4599)
   t20 = (v5265 ^ v5261)
   t21 = (v5267 * v5261)
   t22 = (v5278 >> 0x3c)
   t23 = (v5287 >> 0x20)
   t24 = (v5289 >> (zext<64>(extract<7:0>(v5280)) & 0x3f))
   t25 = (v5296 ^ v5274)
   t26 = (v5313 * v5261)
   t27 = (v5326 ^ v5324)
   t28 = (v5328 * v5324)
   t29 = (v5339 >> 0x3c)
   t30 = (v5348 >> 0x20)
   t31 = (v5350 >> (zext<64>(extract<7:0>(v5341)) & 0x3f))
   t32 = (v5357 ^ v5335)
   t33 = (v5364 * v5324)
   t34 = (v5371 ^ v5320)
   t35 = (v5461 ^ v5454)
   t36 = (v5476 ^ v5474)
   t37 = (v5478 * v5474)
   t38 = (v5489 >> 0x3c)
   t39 = (v5498 >> 0x20)
   t40 = (v5500 >> (zext<64>(extract<7:0>(v5491)) & 0x3f))
   t41 = (v5507 ^ v5485)
   t42 = (v5514 * v5474)
   t43 = (v5521 ^ v5320)
   t44 = (v5532 ^ v5525)
   t45 = (v5547 ^ v5545)
   t46 = (v5549 * v5545)
   t47 = (v5560 >> 0x3c)
   t48 = (v5569 >> 0x20)
   t49 = (v5571 >> (zext<64>(extract<7:0>(v5562)) & 0x3f))
   t50 = (v5578 ^ v5556)
   t51 = (v5615 * v5545)
   t52 = (v5622 ^ v5320)
   t53 = (v5633 ^ v5626)
   t54 = (v5534 | v5463)
   t55 = (v5646 | v5635)
   t56 = concat(0x0, ((v5665 == 1) ? 0x1 : 0x0))
   t57 = (v5671 ^ v5669)
   t58 = (v5673 * v5669)
   t59 = (v5684 >> 0x3c)
   t60 = (v5693 >> 0x20)
   t61 = (v5695 >> (zext<64>(extract<7:0>(v5686)) & 0x3f))
   t62 = (v5702 ^ v5680)
   t63 = (v5709 * v5669)
   t64 = (v5716 ^ v5320)
   t65 = (v5740 - v5239)
   t66 = (v5748 - v5408)
   t67 = (v5764 + v5756)
   t68 = zext<?>(v5774)
   t69 = (v5766 * v5775)
   t70 = (v5797 + v5793)
   t71 = (v5855 - v5805)
   t72 = (v5927 + v5793)
   t73 = (v5929 + v5961)
   t74 = concat(extract<63:8>(v6049), 0x0)
   t75 = (v6248 - v5793)
   t76 = (v6256 - v5961)
   t77 = (v6272 + v6264)
   t78 = zext<?>(v6282)
   t79 = concat(extract<63:8>(v6283), 0x0)
   t80 = zext<?>(v6331)
   t81 = zext<?>(v6334)
   t82 = zext<?>(v6367)
   t83 = zext<?>(v6394)
   t84 = zext<?>(v6402)
   t85 = zext<?>(v6431)
   t86 = zext<?>(v6439)
   t87 = zext<?>(v6447)
   t88 = (v6450 * v6448)
   t89 = (v6456 * v6448)
   t90 = (v6462 + v6458)
   t91 = (v6505 + v6486)
   t92 = (v6553 + v6486)
   t93 = (v6563 - v6549)
   t94 = (v6537 - v6549)
   t95 = (v6587 - v6583)
   t96 = (v6486 + v3013)
   t97 = (v6611 + v6549)
   t98 = (v6619 - v6549)
   t99 = (v6595 * v6643)
  t100 = (v6635 - v6583)
  t101 = (v6583 + v6645)
  t102 = (v6649 - v6645)
  t103 = (v6627 + v6657)
  t104 = (v6571 - v6657)
  t105 = (v6667 + v6685)
  t106 = (v6675 - v6685)
  t107 = (v6741 - v6734)
  t108 = (v6751 + v6743)
  t109 = concat(extract<63:8>(v6743), ((v5539 == 0) ? 0x1 : 0x0))
  t110 = concat(extract<63:8>(v6743), (((v5539 == 0) ? 0x1 : 0x0) | ((v5640 == 0) ? 0x1 : 0x0)))
  t111 = concat(extract<63:8>(v6645), ((v5468 == 0) ? 0x1 : 0x0))
  t112 = concat(extract<63:8>(v6549), 0x0)
  t113 = concat(extract<63:8>(v6645), (((v5468 == 0) ? 0x1 : 0x0) | (((v5539 == 0) ? 0x1 : 0x0) | ((v5640 == 0) ? 0x1 : 0x0))))
  t114 = concat(extract<63:8>(v6743), 0x68)
  t115 = zext<?>(v6807)
  t116 = zext<?>(v6810)
  t117 = (v6811 | v6828)
  t118 = (v6753 * v6835)
  t119 = (v6820 + v6842)
  t120 = (v6547 | v6643)
  t121 = (v6854 | v6828)
  t122 = (v6861 | v6581)
  t123 = (v6914 * v6922)
  t124 = (v6943 + v6929)
  t125 = (v6961 * v6835)
  t126 = (v7001 - v6994)
  t127 = (v7011 + v7003)
  t128 = (v7013 * v6835)
  t129 = concat(extract<63:8>(v6835), 0x0)
  t130 = concat(extract<63:8>(v7003), 0x68)
  t131 = concat(0x0, ((v5640 == 0) ? 0x1 : 0x0))
  t132 = concat(0x0, (((v5640 == 0) ? 0x1 : 0x0) | ((v5468 == 0) ? 0x1 : 0x0)))
  t133 = concat(0x0, ((v5539 == 0) ? 0x1 : 0x0))
  t134 = concat(0x0, (((v5539 == 0) ? 0x1 : 0x0) | (((v5640 == 0) ? 0x1 : 0x0) | ((v5468 == 0) ? 0x1 : 0x0))))
  t135 = zext<?>(v7128)
  t136 = zext<?>(v7134)
  t137 = (v7021 + v7027)
  t138 = (v7027 - v7244)
  t139 = (v7379 * v7246)
  t140 = (v7392 - v7244)
  t141 = (v7399 - v7386)
  t142 = (v7415 + v7407)
  t143 = (v7425 + v7386)
  t144 = (v7437 + v7429)
  t145 = -(v7429)
  t146 = (v7558 - v7552)
  t147 = (v7576 + v7574)
  t148 = (v7578 * v7377)
  t149 = (v7598 - v7586)
  t150 = (v7614 + v7606)
  t151 = (v7632 + v7586)
  t152 = (v7652 + v7644)
  t153 = (v7755 * v7377)
  t154 = (v7745 - v7763)
  t155 = (v7775 + v7767)
  t156 = (v7767 - v7785)
  t157 = (v7789 + v7737)
  t158 = (v7833 + v7763)
  t159 = (v7841 + v7785)
  t160 = (v7865 + v7857)
  t161 = (v7867 + v7263)
  t162 = (v8037 * v8035)
  t163 = (v8043 >> 0x20)
  t164 = (v8052 >> 0x3c)
  t165 = (v8045 >> (zext<64>(extract<7:0>(v8054)) & 0x3f))
  t166 = (v8061 ^ v8039)
  t167 = (v8068 * v8035)
  t168 = (v8075 ^ v8033)
  t169 = (v8086 * v8079)
  t170 = (v8092 ^ v8033)
  t171 = (v8094 ^ v8088)
  t172 = (v8108 * v8079)
  t173 = (v8114 ^ v8110)
  t174 = (v8123 * v8079)
  t175 = (v8129 - v8125)
  t176 = extract<63:56>(v2048)
  t177 = extract<55:48>(v2048)
  t178 = extract<47:40>(v2048)
  t179 = extract<39:32>(v2048)
  t180 = extract<31:24>(v2048)
  t181 = extract<23:16>(v2048)
  t182 = extract<15:8>(v2048)
  t183 = extract<63:56>(v2050)
  t184 = extract<55:48>(v2050)
  t185 = extract<47:40>(v2050)
  t186 = extract<39:32>(v2050)
  t187 = extract<31:24>(v2050)
  t188 = extract<23:16>(v2050)
  t189 = extract<15:8>(v2050)
  t190 = extract<63:56>(v2054)
  t191 = extract<55:48>(v2054)
  t192 = extract<47:40>(v2054)
  t193 = extract<39:32>(v2054)
  t194 = extract<31:24>(v2054)
  t195 = extract<23:16>(v2054)
  t196 = extract<15:8>(v2054)
  t197 = extract<63:56>(v2058)
  t198 = extract<55:48>(v2058)
  t199 = extract<47:40>(v2058)
  t200 = extract<39:32>(v2058)
  t201 = extract<31:24>(v2058)
  t202 = extract<23:16>(v2058)
  t203 = extract<15:8>(v2058)
  t204 = extract<63:56>(v2056)
  t205 = extract<55:48>(v2056)
  t206 = extract<47:40>(v2056)
  t207 = extract<39:32>(v2056)
  t208 = extract<31:24>(v2056)
  t209 = extract<23:16>(v2056)
  t210 = extract<15:8>(v2056)
  t211 = extract<63:56>(v2051)
  t212 = extract<55:48>(v2051)
  t213 = extract<47:40>(v2051)
  t214 = extract<39:32>(v2051)
  t215 = extract<31:24>(v2051)
  t216 = extract<23:16>(v2051)
  t217 = extract<15:8>(v2051)
  t218 = extract<63:56>(v2053)
  t219 = extract<55:48>(v2053)
  t220 = extract<47:40>(v2053)
  t221 = extract<39:32>(v2053)
  t222 = extract<31:24>(v2053)
  t223 = extract<23:16>(v2053)
  t224 = extract<15:8>(v2053)
  t225 = extract<63:56>(v2055)
  t226 = extract<55:48>(v2055)
  t227 = extract<47:40>(v2055)
  t228 = extract<39:32>(v2055)
  t229 = extract<31:24>(v2055)
  t230 = extract<23:16>(v2055)
  t231 = extract<15:8>(v2055)
  t232 = extract<63:56>(v2057)
  t233 = extract<55:48>(v2057)
  t234 = extract<47:40>(v2057)
  t235 = extract<39:32>(v2057)
  t236 = extract<31:24>(v2057)
  t237 = extract<23:16>(v2057)
  t238 = extract<15:8>(v2057)
  t239 = extract<63:56>(v2403)
  t240 = extract<55:48>(v2403)
  t241 = extract<47:40>(v2403)
  t242 = extract<39:32>(v2403)
  t243 = extract<31:24>(v2403)
  t244 = extract<23:16>(v2403)
  t245 = extract<15:8>(v2403)
  t246 = extract<63:56>(v2059)
  t247 = extract<55:48>(v2059)
  t248 = extract<47:40>(v2059)
  t249 = extract<39:32>(v2059)
  t250 = extract<31:24>(v2059)
  t251 = extract<23:16>(v2059)
  t252 = extract<15:8>(v2059)
  t253 = extract<63:56>(v2049)
  t254 = extract<55:48>(v2049)
  t255 = extract<47:40>(v2049)
  t256 = extract<39:32>(v2049)
  t257 = extract<31:24>(v2049)
  t258 = extract<23:16>(v2049)
  t259 = extract<15:8>(v2049)
  t260 = extract<63:56>(v2805)
  t261 = extract<55:48>(v2805)
  t262 = extract<47:40>(v2805)
  t263 = extract<39:32>(v2805)
  t264 = extract<31:24>(v2805)
  t265 = extract<23:16>(v2805)
  t266 = extract<15:8>(v2805)
  t267 = extract<63:56>(v2818)
  t268 = extract<55:48>(v2818)
  t269 = extract<47:40>(v2818)
  t270 = extract<39:32>(v2818)
  t271 = extract<31:24>(v2818)
  t272 = extract<23:16>(v2818)
  t273 = extract<15:8>(v2818)
  t274 = extract<63:56>(v2948)
  t275 = extract<55:48>(v2948)
  t276 = extract<47:40>(v2948)
  t277 = extract<39:32>(v2948)
  t278 = extract<31:24>(v2948)
  t279 = extract<23:16>(v2948)
  t280 = extract<15:8>(v2948)
  t281 = extract<63:56>(v2961)
  t282 = extract<55:48>(v2961)
  t283 = extract<47:40>(v2961)
  t284 = extract<39:32>(v2961)
  t285 = extract<31:24>(v2961)
  t286 = extract<23:16>(v2961)
  t287 = extract<15:8>(v2961)
  t288 = extract<63:56>(v3000)
  t289 = extract<55:48>(v3000)
  t290 = extract<47:40>(v3000)
  t291 = extract<39:32>(v3000)
  t292 = extract<31:24>(v3000)
  t293 = extract<23:16>(v3000)
  t294 = extract<15:8>(v3000)
  t295 = extract<63:56>(v3013)
  t296 = extract<55:48>(v3013)
  t297 = extract<47:40>(v3013)
  t298 = extract<39:32>(v3013)
  t299 = extract<31:24>(v3013)
  t300 = extract<23:16>(v3013)
  t301 = extract<15:8>(v3013)
  t302 = extract<63:56>(v3026)
  t303 = extract<55:48>(v3026)
  t304 = extract<47:40>(v3026)
  t305 = extract<39:32>(v3026)
  t306 = extract<31:24>(v3026)
  t307 = extract<23:16>(v3026)
  t308 = extract<15:8>(v3026)
  t309 = extract<63:56>(v3065)
  t310 = extract<55:48>(v3065)
  t311 = extract<47:40>(v3065)
  t312 = extract<39:32>(v3065)
  t313 = extract<31:24>(v3065)
  t314 = extract<23:16>(v3065)
  t315 = extract<15:8>(v3065)
  t316 = extract<31:0>(v3323)
  t317 = extract<63:56>(v3323)
  t318 = extract<55:48>(v3323)
  t319 = extract<47:40>(v3323)
  t320 = extract<39:32>(v3323)
  t321 = extract<31:24>(v3323)
  t322 = extract<23:16>(v3323)
  t323 = extract<15:8>(v3323)
  t324 = (v3374 & 0xfffff)
  t325 = (v3338 & 0xfffff)
  t326 = (extract<31:0>(v3377) >> 0x14)
  t327 = extract<31:0>(v3487)
  t328 = (v3495 << 0x14)
  t329 = (v3504 | v3406)
  t330 = extract<31:24>(v3512)
  t331 = extract<23:16>(v3512)
  t332 = extract<15:8>(v3512)
  t333 = extract<63:56>(v4624)
  t334 = extract<55:48>(v4624)
  t335 = extract<47:40>(v4624)
  t336 = extract<39:32>(v4624)
  t337 = extract<31:24>(v4624)
  t338 = extract<23:16>(v4624)
  t339 = extract<15:8>(v4624)
  t340 = ((v5468 == 0) ? 0x1 : 0x0)
  t341 = ((v5539 == 0) ? 0x1 : 0x0)
  t342 = extract<63:56>(v5598)
  t343 = extract<55:48>(v5598)
  t344 = extract<47:40>(v5598)
  t345 = extract<39:32>(v5598)
  t346 = extract<31:24>(v5598)
  t347 = extract<23:16>(v5598)
  t348 = extract<15:8>(v5598)
  t349 = extract<63:56>(v5720)
  t350 = extract<55:48>(v5720)
  t351 = extract<47:40>(v5720)
  t352 = extract<39:32>(v5720)
  t353 = extract<31:24>(v5720)
  t354 = extract<23:16>(v5720)
  t355 = extract<15:8>(v5720)
  t356 = (extract<31:0>(v5667) & 0x1)
  t357 = extract<63:56>(v5775)
  t358 = extract<55:48>(v5775)
  t359 = extract<47:40>(v5775)
  t360 = extract<39:32>(v5775)
  t361 = extract<31:24>(v5774)
  t362 = extract<23:16>(v5774)
  t363 = extract<15:8>(v5774)
  t364 = extract<63:56>(v5965)
  t365 = extract<55:48>(v5965)
  t366 = extract<47:40>(v5965)
  t367 = extract<39:32>(v5965)
  t368 = extract<31:24>(v5965)
  t369 = extract<23:16>(v5965)
  t370 = extract<15:8>(v5965)
  t371 = extract<63:56>(v6049)
  t372 = extract<55:48>(v6049)
  t373 = extract<47:40>(v6049)
  t374 = extract<39:32>(v6049)
  t375 = extract<31:24>(v6049)
  t376 = extract<23:16>(v6049)
  t377 = extract<15:8>(v6049)
  t378 = extract<31:0>(v6092)
  t379 = extract<31:0>(v6329)
  t380 = (v6331 << 0x5)
  t381 = extract<63:56>(v6348)
  t382 = extract<55:48>(v6348)
  t383 = extract<47:40>(v6348)
  t384 = extract<39:32>(v6348)
  t385 = extract<31:24>(v6348)
  t386 = extract<23:16>(v6348)
  t387 = extract<15:8>(v6348)
  t388 = (v6334 ^ extract<31:0>(v6329))
  t389 = (v6367 >> 0x19)
  t390 = (v6394 ^ v6367)
  t391 = (v6402 << 0x1d)
  t392 = (v6431 ^ v6402)
  t393 = ~(v6439)
  t394 = (((v5468 == 0) ? 0x1 : 0x0) | (((v5539 == 0) ? 0x1 : 0x0) | ((v5640 == 0) ? 0x1 : 0x0)))
  t395 = zext<?>(v6806)
  t396 = (v6807 & 0x69)
  t397 = extract<63:56>(v6973)
  t398 = extract<55:48>(v6973)
  t399 = extract<47:40>(v6973)
  t400 = extract<39:32>(v6973)
  t401 = extract<31:24>(v6973)
  t402 = extract<23:16>(v6973)
  t403 = extract<15:8>(v6973)
  t404 = extract<31:0>(v7121)
  t405 = (((v5539 == 0) ? 0x1 : 0x0) | (((v5640 == 0) ? 0x1 : 0x0) | ((v5468 == 0) ? 0x1 : 0x0)))
  t406 = zext<?>(v7133)
  t407 = extract<63:56>(v7263)
  t408 = extract<55:48>(v7263)
  t409 = extract<47:40>(v7263)
  t410 = extract<39:32>(v7263)
  t411 = extract<31:24>(v7263)
  t412 = extract<23:16>(v7263)
  t413 = extract<15:8>(v7263)
  t414 = extract<63:56>(v6722)
  t415 = extract<55:48>(v6722)
  t416 = extract<47:40>(v6722)
  t417 = extract<39:32>(v6722)
  t418 = extract<31:24>(v6722)
  t419 = extract<23:16>(v6722)
  t420 = extract<15:8>(v6722)
  t421 = extract<63:56>(v6846)
  t422 = extract<55:48>(v6846)
  t423 = extract<47:40>(v6846)
  t424 = extract<39:32>(v6846)
  t425 = extract<31:24>(v6846)
  t426 = extract<23:16>(v6846)
  t427 = extract<15:8>(v6846)
  t428 = extract<63:56>(v6951)
  t429 = extract<55:48>(v6951)
  t430 = extract<47:40>(v6951)
  t431 = extract<39:32>(v6951)
  t432 = extract<31:24>(v6951)
  t433 = extract<23:16>(v6951)
  t434 = extract<15:8>(v6951)
  t435 = extract<63:56>(v7309)
  t436 = extract<55:48>(v7309)
  t437 = extract<47:40>(v7309)
  t438 = extract<39:32>(v7309)
  t439 = extract<31:24>(v7309)
  t440 = extract<23:16>(v7309)
  t441 = extract<15:8>(v7309)
  t442 = extract<63:56>(v7211)
  t443 = extract<55:48>(v7211)
  t444 = extract<47:40>(v7211)
  t445 = extract<39:32>(v7211)
  t446 = extract<31:24>(v7211)
  t447 = extract<23:16>(v7211)
  t448 = extract<15:8>(v7211)
  t449 = extract<63:56>(v7461)
  t450 = extract<55:48>(v7461)
  t451 = extract<47:40>(v7461)
  t452 = extract<39:32>(v7461)
  t453 = extract<31:24>(v7461)
  t454 = extract<23:16>(v7461)
  t455 = extract<15:8>(v7461)
  t456 = extract<63:56>(v7662)
  t457 = extract<55:48>(v7662)
  t458 = extract<47:40>(v7662)
  t459 = extract<39:32>(v7662)
  t460 = extract<31:24>(v7662)
  t461 = extract<23:16>(v7662)
  t462 = extract<15:8>(v7662)
  t463 = extract<63:56>(v7929)
  t464 = extract<55:48>(v7929)
  t465 = extract<47:40>(v7929)
  t466 = extract<39:32>(v7929)
  t467 = extract<31:24>(v7929)
  t468 = extract<23:16>(v7929)
  t469 = extract<15:8>(v7929)
  t470 = extract<63:56>(v7961)
  t471 = extract<55:48>(v7961)
  t472 = extract<47:40>(v7961)
  t473 = extract<39:32>(v7961)
  t474 = extract<31:24>(v7961)
  t475 = extract<23:16>(v7961)
  t476 = extract<15:8>(v7961)
  t477 = extract<63:56>(v7959)
  t478 = extract<55:48>(v7959)
  t479 = extract<47:40>(v7959)
  t480 = extract<39:32>(v7959)
  t481 = extract<31:24>(v7959)
  t482 = extract<23:16>(v7959)
  t483 = extract<15:8>(v7959)
  t484 = extract<7:0>(v8125)
  t485 = (0x2 * extract<7:0>(v8125))
  t486 = (0x3 * extract<7:0>(v8125))
  t487 = (0x4 * extract<7:0>(v8125))
  t488 = (0x5 * extract<7:0>(v8125))
  t489 = (0x6 * extract<7:0>(v8125))
  t490 = (0x7 * extract<7:0>(v8125))
  t491 = (0x8 * extract<7:0>(v8125))
  t492 = (0x9 * extract<7:0>(v8125))
  t493 = (0xa * extract<7:0>(v8125))
  t494 = (0xb * extract<7:0>(v8125))
  t495 = (0xc * extract<7:0>(v8125))
  t496 = (0xd * extract<7:0>(v8125))
  t497 = (0xe * extract<7:0>(v8125))
  t498 = (0xf * extract<7:0>(v8125))
  t499 = (0x10 * extract<7:0>(v8125))
  t500 = (0x11 * extract<7:0>(v8125))
  t501 = (0x12 * extract<7:0>(v8125))
  t502 = (0x13 * extract<7:0>(v8125))
  t503 = (0x14 * extract<7:0>(v8125))
  t504 = (0x15 * extract<7:0>(v8125))
  t505 = (0x16 * extract<7:0>(v8125))
  t506 = (0x17 * extract<7:0>(v8125))
  t507 = (0x18 * extract<7:0>(v8125))
  t508 = (0x19 * extract<7:0>(v8125))
  t509 = (0x1a * extract<7:0>(v8125))
  t510 = (0x1b * extract<7:0>(v8125))
  t511 = (0x1c * extract<7:0>(v8125))
  t512 = (0x1d * extract<7:0>(v8125))
  t513 = (0x1e * extract<7:0>(v8125))
  t514 = (0x1f * extract<7:0>(v8125))
  t515 = (0x20 * extract<7:0>(v8125))
  t516 = (0x21 * extract<7:0>(v8125))
  t517 = (0x22 * extract<7:0>(v8125))
  t518 = (0x23 * extract<7:0>(v8125))
  t519 = (0x24 * extract<7:0>(v8125))
  t520 = (0x25 * extract<7:0>(v8125))
  t521 = (0x26 * extract<7:0>(v8125))
  t522 = (0x27 * extract<7:0>(v8125))
  t523 = (0x28 * extract<7:0>(v8125))
  t524 = (0x29 * extract<7:0>(v8125))
  t525 = (0x2a * extract<7:0>(v8125))
  t526 = (0x2b * extract<7:0>(v8125))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x142ae3813: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141b2e93d: mov rbp, rsp
    rbp = v2770;

    // 0x141b2e947: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x141b2e952: mov r15, qword ptr [r12 + 8]
    r15 = v2048;

    // 0x141b2e95e: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x141b2e96a: mov rsi, qword ptr [r12 + 0xa8]
    rsi = v2315;

    // 0x141b2e972: mov r14, qword ptr [r12 + 0x198]
    r14 = v2731;

    // 0x141b2e9ab: mov r8, rdi
    r8 = v2875;

    // 0x141b2e9b5: mov rax, rdx
    rax = v2879;

    // 0x141b2e9b8: mov r13, rdx
    r13 = v2879;

    // 0x141b2e9be: mov rdx, rax
    rdx = v2885;

    // 0x141b2e9da: imul rdi, r8
    rdi = v2905;

    // 0x141b2e9de: mov rbx, r8
    rbx = v2877;

    // 0x141b2e9e7: mov rdx, qword ptr [r12 + 0x50]
    rdx = v2054;

    // 0x141b2e9f3: mov rdx, qword ptr [r12 + 0x88]
    rdx = v2058;

    // 0x141b2e9ff: mov rdx, qword ptr [r12 + 0xc0]
    rdx = v2390;

    // 0x141b2ea0e: mov r8, qword ptr [r12 + 0xf0]
    r8 = v2406;

    // 0x141b2ea1a: mov rdx, qword ptr [r12 + 0x100]
    rdx = v2055;

    // 0x141b2ea29: mov rdx, qword ptr [r12 + 0x150]
    rdx = v2403;

    // 0x141b2ea38: mov rdx, qword ptr [r12 + 0x158]
    rdx = v2059;

    // 0x141b2ea65: mov rdx, qword ptr [r12 + 0x170]
    rdx = v2049;

    // 0x141b2ea8c: mov r10, rdi
    r10 = v3080;

    // 0x141b2eab8: mov r9, rcx
    r9 = v3095;

    // 0x141b2eac9: or rdi, r11
    rdi = v3110;

    // 0x141b2eacc: mov r10, r13
    r10 = v2883;

    // 0x141b2eacf: sub r10, rdi
    r10 = v3163;

    // 0x141b2ead2: imul r10, rbx
    r10 = v3165;

    // 0x141b2eae7: mov r13, r14
    r13 = v2833;

    // 0x141b2eafa: imul r11, rbx
    r11 = v3200;

    // 0x141b2eafe: mov r14, rbx
    r14 = v2930;

    // 0x141b2eb1d: add rcx, rax
    rcx = v3254;

    // 0x141b2eb31: or rax, rcx
    rax = v3264;

    // 0x141b2eb34: mov r10, rax
    r10 = v3301;

    // 0x141b2eb45: imul r9, r15
    r9 = t1;

    // 0x141b2eb49: mov rdx, rdi
    rdx = v3177;

    // 0x141b2eb51: lea eax, [rdi + r9]
    rax = t2;

    // 0x141b2eb55: mov r11, rdi
    r11 = v3177;

    // 0x141b2eb5c: mov edx, eax
    rdx = t2;

    // 0x141b2eb5e: sub eax, ecx
    rax = t2;

    // 0x141b2eb60: sub eax, ecx
    rax = t2;

    // 0x141b2eb67: mov r8d, r9d
    r8 = t3;

    // 0x141b2eb6a: mov rdi, r9
    rdi = v3323;

    // 0x141b2eb74: and r8d, ebx
    r8 = t4;

    // 0x141b2eb77: and edx, ebx
    rdx = t5;

    // 0x141b2eb79: and eax, ebx
    rax = t6;

    // 0x141b2eb82: sub r9, r10
    r9 = v3414;

    // 0x141b2eb85: imul r9, r14
    r9 = v3416;

    // 0x141b2eb94: shr edi, 0x14
    rdi = t7;

    // 0x141b2eba3: adc di, r9w
    rdi = t8;

    // 0x141b2eba7: sub edi, ecx
    rdi = t9;

    // 0x141b2eba9: shl edi, 0x14
    rdi = t10;

    // 0x141b2ebac: or edi, eax
    rdi = t11;

    // 0x141b2ebb8: mov rdx, rsi
    rdx = v2831;

    // 0x141b2ebdc: mov rsi, qword ptr [rbp - 0x50]
    rsi = v2987;

    // 0x141b2ebee: mov r11, rdi
    r11 = v3562;

    // 0x141b2ebf1: xor r11, r10
    r11 = v3566;

    // 0x141b2ebf8: mov rcx, r11
    rcx = v3577;

    // 0x141b2ebff: mov rbx, r11
    rbx = v3577;

    // 0x141b2ec27: mov r10, rdi
    r10 = v3562;

    // 0x141b2ec2a: xor r10, r9
    r10 = v3627;

    // 0x141b2ec31: mov rcx, r10
    rcx = v3638;

    // 0x141b2ec38: mov r11, r10
    r11 = v3638;

    // 0x141b2ec63: mov r11, rdi
    r11 = v3562;

    // 0x141b2ec66: xor r11, r9
    r11 = v3694;

    // 0x141b2ec6d: mov rcx, r11
    rcx = v3705;

    // 0x141b2ec74: mov r14, r11
    r14 = v3705;

    // 0x141b2ecad: mov r11, rdi
    r11 = v3562;

    // 0x141b2ecb0: xor r11, r10
    r11 = v3788;

    // 0x141b2ecb7: mov rcx, r11
    rcx = v3799;

    // 0x141b2ecbe: mov r14, r11
    r14 = v3799;

    // 0x141b2ed1c: sub r15, rax
    r15 = v3927;

    // 0x141b2ed1f: mov rbx, r15
    rbx = v3935;

    // 0x141b2ed22: add rax, r8
    rax = v3527;

    // 0x141b2ed2d: lea rax, [r9 + r8]
    rax = v3527;

    // 0x141b2ed60: mov rax, rsi
    rax = v3560;

    // 0x141b2ed63: mov r14, rsi
    r14 = v3560;

    // 0x141b2ed66: xor r14, r8
    r14 = v4016;

    // 0x141b2ed6d: mov rcx, r14
    rcx = v4029;

    // 0x141b2ed74: mov r13, r14
    r13 = v4029;

    // 0x141b2ed8b: mov r15, rsi
    r15 = v3560;

    // 0x141b2ed8e: xor r15, r14
    r15 = v4065;

    // 0x141b2ed95: mov rcx, r15
    rcx = v4076;

    // 0x141b2eda3: mov r12, r15
    r12 = v4076;

    // 0x141b2edb8: mov rsi, qword ptr [rbp - 0x78]
    rsi = v2930;

    // 0x141b2edbc: imul rbx, rsi
    rbx = v3943;

    // 0x141b2eded: mov rbx, rax
    rbx = v4018;

    // 0x141b2edf0: mov r14, rax
    r14 = v4018;

    // 0x141b2edf3: xor r14, r8
    r14 = v4181;

    // 0x141b2edfa: mov rcx, r14
    rcx = v4194;

    // 0x141b2ee01: mov r15, r14
    r15 = v4194;

    // 0x141b2ee39: mov r14, rbx
    r14 = v4183;

    // 0x141b2ee3c: xor r14, r8
    r14 = v4267;

    // 0x141b2ee43: mov rcx, r14
    rcx = v4278;

    // 0x141b2ee4a: mov r15, r14
    r15 = v4278;

    // 0x141b2ee82: sub rdx, r9
    rdx = v3531;

    // 0x141b2ee8e: imul r11, rcx
    r11 = v4008;

    // 0x141b2eeb7: mov r9, qword ptr [rbp - 0x20]
    r9 = v3188;

    // 0x141b2eee4: sub r8, rcx
    r8 = v4493;

    // 0x141b2eef4: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v2974;

    // 0x141b2eefb: mov r12, qword ptr [rbp - 0xd8]
    r12 = v2948;

    // 0x141b2ef02: sub rcx, r12
    rcx = t12;

    // 0x141b2ef12: add rdx, rcx
    rdx = t13;

    // 0x141b2ef1f: add r8, rdx
    r8 = t14;

    // 0x141b2ef2f: add rdx, rcx
    rdx = t15;

    // 0x141b2ef32: imul r8, rsi
    r8 = v4550;

    // 0x141b2ef36: mov r14, rsi
    r14 = v4131;

    // 0x141b2ef39: sub rdx, r8
    rdx = t16;

    // 0x141b2ef46: add rcx, rdx
    rcx = t17;

    // 0x141b2ef49: add r8, r12
    r8 = t18;

    // 0x141b2ef4c: imul rcx, rax
    rcx = v4591;

    // 0x141b2ef50: mov r15, rax
    r15 = v4482;

    // 0x141b2ef5a: add rcx, r8
    rcx = t19;

    // 0x141b2ef6e: mov rsi, qword ptr [rbp - 0x30]
    rsi = v3177;

    // 0x141b2ef72: mov r9, rsi
    r9 = v4645;

    // 0x141b2ef75: xor r9, r8
    r9 = v4643;

    // 0x141b2ef7c: mov rcx, r9
    rcx = v4656;

    // 0x141b2ef83: mov rdx, r9
    rdx = v4656;

    // 0x141b2ef97: mov r11, rsi
    r11 = v4645;

    // 0x141b2ef9a: xor r11, r10
    r11 = v4685;

    // 0x141b2efa1: mov rcx, r11
    rcx = v4696;

    // 0x141b2efa8: mov rax, r11
    rax = v4696;

    // 0x141b2efaf: shr rax, cl
    rax = v4711;

    // 0x141b2efca: mov r10, rsi
    r10 = v4645;

    // 0x141b2efcd: xor r10, r9
    r10 = v4747;

    // 0x141b2efd4: mov rcx, r10
    rcx = v4758;

    // 0x141b2efdb: mov r8, r10
    r8 = v4758;

    // 0x141b2eff9: mov r10, rsi
    r10 = v4645;

    // 0x141b2effc: xor r10, r9
    r10 = v4805;

    // 0x141b2f003: mov rcx, r10
    rcx = v4816;

    // 0x141b2f00a: mov r11, r10
    r11 = v4816;

    // 0x141b2f038: imul rbx, r15
    rbx = v4511;

    // 0x141b2f06e: xor rsi, r10
    rsi = v4940;

    // 0x141b2f075: mov rcx, rsi
    rcx = v4949;

    // 0x141b2f07c: mov r11, rsi
    r11 = v4949;

    // 0x141b2f0ac: xor rdi, rdx
    rdi = v5015;

    // 0x141b2f0b3: mov rcx, rdi
    rcx = v5024;

    // 0x141b2f0ba: mov r10, rdi
    r10 = v5024;

    // 0x141b2f0e1: mov rax, r10
    rax = v5082;

    // 0x141b2f0e4: sub rax, r9
    rax = v5104;

    // 0x141b2f0f9: add r11, r9
    r11 = v5100;

    // 0x141b2f106: mov rdx, qword ptr [rbp - 0x50]
    rdx = v2987;

    // 0x141b2f10a: xor rdx, rax
    rdx = v5136;

    // 0x141b2f111: mov rcx, rdx
    rcx = v5147;

    // 0x141b2f118: mov rdi, rdx
    rdi = v5147;

    // 0x141b2f133: mov r9, qword ptr [rbp - 0x20]
    r9 = v3188;

    // 0x141b2f13a: mov rax, r14
    rax = v4579;

    // 0x141b2f150: sub r14, r11
    r14 = v5229;

    // 0x141b2f153: imul r14, rcx
    r14 = v5231;

    // 0x141b2f157: mov rdx, rdi
    rdx = v5187;

    // 0x141b2f15a: sub rdx, r11
    rdx = v5243;

    // 0x141b2f16a: mov r10, r12
    r10 = v4521;

    // 0x141b2f16d: mov rdi, r12
    rdi = v4521;

    // 0x141b2f170: xor rdi, rsi
    rdi = t20;

    // 0x141b2f173: imul rdi, rsi
    rdi = t21;

    // 0x141b2f177: mov rcx, rdi
    rcx = v5274;

    // 0x141b2f17a: shr rcx, 0x3c
    rcx = t22;

    // 0x141b2f17e: mov r8, rdi
    r8 = v5274;

    // 0x141b2f181: shr r8, 0x20
    r8 = t23;

    // 0x141b2f185: shr r8, cl
    r8 = t24;

    // 0x141b2f195: xor r8, rdi
    r8 = t25;

    // 0x141b2f198: imul r8, rsi
    r8 = t26;

    // 0x141b2f1a6: mov rsi, r12
    rsi = v4521;

    // 0x141b2f1a9: xor rsi, rdx
    rsi = t27;

    // 0x141b2f1ac: imul rsi, rdx
    rsi = t28;

    // 0x141b2f1b0: mov rcx, rsi
    rcx = v5335;

    // 0x141b2f1b3: shr rcx, 0x3c
    rcx = t29;

    // 0x141b2f1b7: mov r15, rsi
    r15 = v5335;

    // 0x141b2f1ba: shr r15, 0x20
    r15 = t30;

    // 0x141b2f1be: shr r15, cl
    r15 = t31;

    // 0x141b2f1c1: xor r15, rsi
    r15 = t32;

    // 0x141b2f1c4: imul r15, rdx
    r15 = t33;

    // 0x141b2f1d1: mov rcx, qword ptr [rbp - 0x18]
    rcx = v4380;

    // 0x141b2f1db: imul rbx, rcx
    rbx = v5305;

    // 0x141b2f1df: mov rax, qword ptr [rbp - 0xa8]
    rax = v2792;

    // 0x141b2f1e6: add rax, r11
    rax = v5412;

    // 0x141b2f1fb: xor r15, r8
    r15 = t34;

    // 0x141b2f208: xor rdx, r15
    rdx = t35;

    // 0x141b2f219: mov r15, r12
    r15 = v4521;

    // 0x141b2f21c: xor r15, rsi
    r15 = t36;

    // 0x141b2f21f: imul r15, rsi
    r15 = t37;

    // 0x141b2f223: mov rcx, r15
    rcx = v5485;

    // 0x141b2f226: shr rcx, 0x3c
    rcx = t38;

    // 0x141b2f22a: mov r13, r15
    r13 = v5485;

    // 0x141b2f22d: shr r13, 0x20
    r13 = t39;

    // 0x141b2f231: shr r13, cl
    r13 = t40;

    // 0x141b2f234: xor r13, r15
    r13 = t41;

    // 0x141b2f237: imul r13, rsi
    r13 = t42;

    // 0x141b2f23b: xor r13, r8
    r13 = t43;

    // 0x141b2f248: xor rsi, r13
    rsi = t44;

    // 0x141b2f259: mov rax, r12
    rax = v4521;

    // 0x141b2f25c: xor rax, r15
    rax = t45;

    // 0x141b2f25f: imul rax, r15
    rax = t46;

    // 0x141b2f263: mov rcx, rax
    rcx = v5556;

    // 0x141b2f266: shr rcx, 0x3c
    rcx = t47;

    // 0x141b2f26a: mov r13, rax
    r13 = v5556;

    // 0x141b2f26d: shr r13, 0x20
    r13 = t48;

    // 0x141b2f271: shr r13, cl
    r13 = t49;

    // 0x141b2f274: mov rcx, qword ptr [rbp - 0x40]
    rcx = v3301;

    // 0x141b2f278: mov r9, qword ptr [rbp - 0x38]
    r9 = v3424;

    // 0x141b2f27c: mov r12d, dword ptr [rbp - 0x68]
    r12 = t11;

    // 0x141b2f284: mov rcx, qword ptr [rbp - 0x28]
    rcx = v2961;

    // 0x141b2f288: mov r9, qword ptr [rbp - 0x60]
    r9 = v3945;

    // 0x141b2f28c: mov r12, qword ptr [rbp - 0x58]
    r12 = v4133;

    // 0x141b2f294: xor r13, rax
    r13 = t50;

    // 0x141b2f297: imul r13, r15
    r13 = t51;

    // 0x141b2f29b: xor r13, r8
    r13 = t52;

    // 0x141b2f2a8: xor rax, r13
    rax = t53;

    // 0x141b2f2af: or rsi, rdx
    rsi = t54;

    // 0x141b2f2b5: or rsi, rax
    rsi = t55;

    // 0x141b2f2b8: sete r9b
    r9 = t56;

    // 0x141b2f2c6: mov rdx, r10
    rdx = v5263;

    // 0x141b2f2c9: xor rdx, rax
    rdx = t57;

    // 0x141b2f2cc: imul rdx, rax
    rdx = t58;

    // 0x141b2f2d0: mov rcx, rdx
    rcx = v5680;

    // 0x141b2f2d3: shr rcx, 0x3c
    rcx = t59;

    // 0x141b2f2d7: mov rsi, rdx
    rsi = v5680;

    // 0x141b2f2da: shr rsi, 0x20
    rsi = t60;

    // 0x141b2f2de: shr rsi, cl
    rsi = t61;

    // 0x141b2f2e1: xor rsi, rdx
    rsi = t62;

    // 0x141b2f2e4: imul rsi, rax
    rsi = t63;

    // 0x141b2f2e8: xor rsi, r8
    rsi = t64;

    // 0x141b2f2ef: mov rax, rsi
    rax = v5720;

    // 0x141b2f2f2: sub rax, r11
    rax = v5738;

    // 0x141b2f2f5: sub rax, r14
    rax = t65;

    // 0x141b2f2f8: sub rax, rbx
    rax = t66;

    // 0x141b2f305: add rsi, rax
    rsi = t67;

    // 0x141b2f308: and r9d, dword ptr [rbp - 0x78]
    r9 = t68;

    // 0x141b2f310: imul rsi, r9
    rsi = t69;

    // 0x141b2f314: add rdi, r11
    rdi = v5422;

    // 0x141b2f317: add rdi, rsi
    rdi = t70;

    // 0x141b2f324: mov r10, qword ptr [rbp - 0x70]
    r10 = v2913;

    // 0x141b2f328: mov r15, r10
    r15 = v5815;

    // 0x141b2f332: mov rcx, r15
    rcx = v5826;

    // 0x141b2f339: mov rax, r15
    rax = v5826;

    // 0x141b2f34d: sub rdx, rdi
    rdx = t71;

    // 0x141b2f361: mov r8, r10
    r8 = v5815;

    // 0x141b2f36b: mov rcx, r8
    rcx = v5887;

    // 0x141b2f372: mov r15, r8
    r15 = v5887;

    // 0x141b2f383: mov rdi, qword ptr [rbp - 0x10]
    rdi = v5435;

    // 0x141b2f387: add rdi, rsi
    rdi = t72;

    // 0x141b2f38a: mov r9, qword ptr [rbp - 0x98]
    r9 = v4482;

    // 0x141b2f39e: imul rdx, rcx
    rdx = v5857;

    // 0x141b2f3a2: add rdi, rdx
    rdi = t73;

    // 0x141b2f3cb: mov r8, r10
    r8 = v5815;

    // 0x141b2f3d5: mov rcx, r8
    rcx = v6018;

    // 0x141b2f3dc: mov r13, r8
    r13 = v6018;

    // 0x141b2f3e6: mov rcx, qword ptr [rbp - 0x48]
    rcx = v3968;

    // 0x141b2f3ea: mov r15, qword ptr [rbp - 0xd0]
    r15 = v4624;

    // 0x141b2f3f1: mov rbx, qword ptr [rbp - 0xc8]
    rbx = v4881;

    // 0x141b2f413: sete r15b
    r15 = t74;

    // 0x141b2f425: mov r8, r10
    r8 = v5815;

    // 0x141b2f42f: mov rcx, r8
    rcx = v6109;

    // 0x141b2f436: mov r13, r8
    r13 = v6109;

    // 0x141b2f469: mov rdi, r10
    rdi = v5815;

    // 0x141b2f473: mov rcx, rdi
    rcx = v6183;

    // 0x141b2f47a: mov rbx, rdi
    rbx = v6183;

    // 0x141b2f48e: mov rax, rbx
    rax = v6223;

    // 0x141b2f491: sub rax, r11
    rax = v6230;

    // 0x141b2f49e: sub rax, rsi
    rax = t75;

    // 0x141b2f4a1: sub rax, rdx
    rax = t76;

    // 0x141b2f4ae: add rdx, rax
    rdx = t77;

    // 0x141b2f4b1: mov eax, r15d
    rax = t78;

    // 0x141b2f4b4: and al, r12b
    rax = t79;

    // 0x141b2f4b7: and al, r13b
    rax = t79;

    // 0x141b2f4c0: mov r8, rax
    r8 = v6301;

    // 0x141b2f4c3: mov rsi, qword ptr [rbp - 0x20]
    rsi = v3188;

    // 0x141b2f4cf: mov rdi, qword ptr [rbp - 0xf8]
    rdi = v3323;

    // 0x141b2f4d6: mov eax, edi
    rax = t80;

    // 0x141b2f4d8: shl eax, cl
    rax = t81;

    // 0x141b2f4de: mov r14, r8
    r14 = v6308;

    // 0x141b2f4e1: add rdx, qword ptr [rbp - 0x10]
    rdx = v5965;

    // 0x141b2f4e9: xor eax, edi
    rax = t82;

    // 0x141b2f4f3: mov edx, eax
    rdx = t82;

    // 0x141b2f4f5: shr edx, cl
    rdx = t83;

    // 0x141b2f4f7: xor edx, eax
    rdx = t84;

    // 0x141b2f4fb: mov r8, rsi
    r8 = v6310;

    // 0x141b2f504: mov esi, edx
    rsi = t84;

    // 0x141b2f506: shl esi, cl
    rsi = t85;

    // 0x141b2f508: xor esi, edx
    rsi = t86;

    // 0x141b2f50a: not esi
    rsi = t87;

    // 0x141b2f516: imul rax, rsi
    rax = t88;

    // 0x141b2f524: imul rcx, rsi
    rcx = t89;

    // 0x141b2f528: mov rdx, rdi
    rdx = v6329;

    // 0x141b2f52b: add rdx, rcx
    rdx = t90;

    // 0x141b2f52e: mov rsi, qword ptr [rbp - 0x30]
    rsi = v5053;

    // 0x141b2f536: add rax, rdx
    rax = v6452;

    // 0x141b2f539: sub rcx, rdx
    rcx = v6458;

    // 0x141b2f556: add rdx, rcx
    rdx = t91;

    // 0x141b2f559: mov r13, qword ptr [rbp - 0x80]
    r13 = v3865;

    // 0x141b2f561: mov rsi, qword ptr [rbp - 0x50]
    rsi = v2987;

    // 0x141b2f565: add rsi, rcx
    rsi = v6486;

    // 0x141b2f568: sub rsi, rdx
    rsi = v6529;

    // 0x141b2f56b: mov r8, rsi
    r8 = v6537;

    // 0x141b2f56e: mov r15, qword ptr [rbp - 0xa0]
    r15 = v5211;

    // 0x141b2f575: imul r8, r15
    r8 = v6545;

    // 0x141b2f579: mov r12, qword ptr [rbp - 0x120]
    r12 = v2805;

    // 0x141b2f580: add r12, rcx
    r12 = t92;

    // 0x141b2f583: sub r12, rdx
    r12 = v6555;

    // 0x141b2f586: sub r12, r8
    r12 = t93;

    // 0x141b2f589: mov r9, r12
    r9 = v6571;

    // 0x141b2f58c: mov r10, qword ptr [rbp - 0x18]
    r10 = v5390;

    // 0x141b2f590: imul r9, r10
    r9 = v6579;

    // 0x141b2f594: sub rsi, r8
    rsi = t94;

    // 0x141b2f597: sub rsi, r9
    rsi = t95;

    // 0x141b2f59a: add rcx, qword ptr [rbp - 0x128]
    rcx = t96;

    // 0x141b2f5a1: add rax, rdx
    rax = v6478;

    // 0x141b2f5a4: sub rcx, rdx
    rcx = v6603;

    // 0x141b2f5a7: add rax, r8
    rax = t97;

    // 0x141b2f5aa: sub rcx, r8
    rcx = t98;

    // 0x141b2f5ad: mov r11, qword ptr [rbp - 0x38]
    r11 = v5775;

    // 0x141b2f5b1: imul rsi, r11
    rsi = t99;

    // 0x141b2f5b5: sub rcx, r9
    rcx = t100;

    // 0x141b2f5b8: lea rdx, [r9 + rsi]
    rdx = t101;

    // 0x141b2f5bc: sub rcx, rsi
    rcx = t102;

    // 0x141b2f5bf: add rax, rdx
    rax = t103;

    // 0x141b2f5c2: sub r12, rdx
    r12 = t104;

    // 0x141b2f5c5: mov r9, qword ptr [rbp - 0x28]
    r9 = v5948;

    // 0x141b2f5c9: imul rcx, r9
    rcx = v6659;

    // 0x141b2f5cd: add rax, rcx
    rax = t105;

    // 0x141b2f5d0: sub r12, rcx
    r12 = t106;

    // 0x141b2f5d3: mov rdi, r14
    rdi = v6346;

    // 0x141b2f5de: add r12, rax
    r12 = v6689;

    // 0x141b2f5eb: mov r14, qword ptr [rbp - 0x20]
    r14 = v3188;

    // 0x141b2f5f2: mov rax, qword ptr [rbp - 0x130]
    rax = v2818;

    // 0x141b2f5f9: sub rax, rdx
    rax = t107;

    // 0x141b2f606: add rcx, rax
    rcx = t108;

    // 0x141b2f609: mov al, byte ptr [rbp - 1]
    rax = t109;

    // 0x141b2f60c: or al, byte ptr [rbp - 0x40]
    rax = t110;

    // 0x141b2f60f: mov sil, byte ptr [rbp - 3]
    rsi = t111;

    // 0x141b2f613: mov r8b, byte ptr [rbp - 4]
    r8 = t112;

    // 0x141b2f617: or sil, r8b
    rsi = t111;

    // 0x141b2f61a: or sil, al
    rsi = t113;

    // 0x141b2f61d: mov al, byte ptr [rbp - 2]
    rax = t114;

    // 0x141b2f620: or al, r8b
    rax = t114;

    // 0x141b2f62a: movzx eax, sil
    rax = t115;

    // 0x141b2f62e: and eax, r8d
    rax = t116;

    // 0x141b2f63e: or rdi, r9
    rdi = v6683;

    // 0x141b2f641: or rax, rdi
    rax = t117;

    // 0x141b2f644: imul rcx, rax
    rcx = t118;

    // 0x141b2f648: add r8, rcx
    r8 = t119;

    // 0x141b2f64b: or r15, r11
    r15 = t120;

    // 0x141b2f64e: or r15, rdi
    r15 = t121;

    // 0x141b2f651: mov rdi, qword ptr [rbp - 0x50]
    rdi = v2987;

    // 0x141b2f66d: add r9, rdx
    r9 = v6876;

    // 0x141b2f683: sub r11, rsi
    r11 = v6892;

    // 0x141b2f68a: add r9, r11
    r9 = v6902;

    // 0x141b2f68d: sub rdx, r9
    rdx = v6876;

    // 0x141b2f690: or r15, r10
    r15 = t122;

    // 0x141b2f693: imul rdx, r15
    rdx = t123;

    // 0x141b2f697: add r11, rsi
    r11 = v6890;

    // 0x141b2f6a4: add r9, r11
    r9 = v6941;

    // 0x141b2f6a7: add r9, rdx
    r9 = t124;

    // 0x141b2f6aa: mov rcx, qword ptr [rbp - 0x88]
    rcx = v3000;

    // 0x141b2f6b1: sub rcx, rdi
    rcx = v6959;

    // 0x141b2f6b4: imul rcx, rax
    rcx = t125;

    // 0x141b2f6b8: add rcx, rdi
    rcx = v6969;

    // 0x141b2f6cf: mov rdx, qword ptr [rbp - 0x138]
    rdx = v3026;

    // 0x141b2f6d6: sub rdx, rcx
    rdx = t126;

    // 0x141b2f6e3: add rsi, rdx
    rsi = t127;

    // 0x141b2f6e6: imul rsi, rax
    rsi = t128;

    // 0x141b2f6f7: mov al, byte ptr [rbp - 0x60]
    rax = t129;

    // 0x141b2f6fa: and al, byte ptr [rbp - 0x58]
    rax = t129;

    // 0x141b2f6fd: and al, byte ptr [rbp - 0x48]
    rax = t129;

    // 0x141b2f709: mov dl, byte ptr [rbp - 2]
    rdx = t130;

    // 0x141b2f70c: or dl, byte ptr [rbp - 5]
    rdx = t130;

    // 0x141b2f70f: mov rcx, qword ptr [rbp - 0x78]
    rcx = v2930;

    // 0x141b2f723: mov dil, byte ptr [rbp - 0x40]
    rdi = t131;

    // 0x141b2f727: or dil, byte ptr [rbp - 3]
    rdi = t132;

    // 0x141b2f72b: mov cl, byte ptr [rbp - 1]
    rcx = t133;

    // 0x141b2f732: or cl, r10b
    rcx = t133;

    // 0x141b2f735: or cl, dil
    rcx = t134;

    // 0x141b2f738: mov edi, ecx
    rdi = t135;

    // 0x141b2f73d: movzx r14d, dil
    r14 = t136;

    // 0x141b2f747: mov rdi, qword ptr [rbp - 0x140]
    rdi = v3039;

    // 0x141b2f74e: mov rax, rdi
    rax = v7151;

    // 0x141b2f754: mov rcx, rdx
    rcx = v7156;

    // 0x141b2f757: mov r15, qword ptr [rbp - 0x148]
    r15 = v3052;

    // 0x141b2f75e: mov rdx, r15
    rdx = v7162;

    // 0x141b2f765: add rcx, rdx
    rcx = v7166;

    // 0x141b2f787: add rdx, r14
    rdx = v7186;

    // 0x141b2f78a: add rdx, rcx
    rdx = v7180;

    // 0x141b2f78d: add rsi, r11
    rsi = t137;

    // 0x141b2f790: add rax, rdi
    rax = v7151;

    // 0x141b2f796: mov rcx, qword ptr [rbp - 0x100]
    rcx = v4343;

    // 0x141b2f79d: or rcx, qword ptr [rbp - 0x108]
    rcx = v4243;

    // 0x141b2f7a4: mov r14, qword ptr [rbp - 0x150]
    r14 = v3065;

    // 0x141b2f7ab: sub r11, r14
    r11 = t138;

    // 0x141b2f7ae: or rcx, qword ptr [rbp - 0x110]
    rcx = v4157;

    // 0x141b2f7b5: mov rcx, qword ptr [rbp - 0x118]
    rcx = v2673;

    // 0x141b2f7bc: mov r13, qword ptr [rbp - 0x10]
    r13 = v6348;

    // 0x141b2f7d2: mov rdi, qword ptr [rbp - 0x88]
    rdi = v6973;

    // 0x141b2f7f5: mov r12, rcx
    r12 = v7261;

    // 0x141b2f801: mov r9, qword ptr [rbp - 0xa0]
    r9 = v5211;

    // 0x141b2f80b: mov r15, qword ptr [rbp - 0x38]
    r15 = v5775;

    // 0x141b2f80f: or eax, r15d
    rax = t68;

    // 0x141b2f812: imul rax, r11
    rax = t139;

    // 0x141b2f824: sub rcx, r14
    rcx = t140;

    // 0x141b2f827: sub rcx, rax
    rcx = t141;

    // 0x141b2f834: add rdx, rcx
    rdx = t142;

    // 0x141b2f837: imul rdx, qword ptr [rbp - 0x28]
    rdx = v7417;

    // 0x141b2f83c: add rdx, rax
    rdx = t143;

    // 0x141b2f83f: mov rax, r14
    rax = v7244;

    // 0x141b2f842: add rax, rdx
    rax = t144;

    // 0x141b2f845: neg rdx
    rdx = t145;

    // 0x141b2f848: mov r10, qword ptr [rbp - 0x70]
    r10 = v6346;

    // 0x141b2f850: add rdx, rax
    rdx = v7439;

    // 0x141b2f86c: mov r8, qword ptr [rbp - 0x30]
    r8 = v5053;

    // 0x141b2f874: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v5082;

    // 0x141b2f87b: sub rdx, rcx
    rdx = v7496;

    // 0x141b2f88b: mov rdi, qword ptr [rbp - 0x80]
    rdi = v3865;

    // 0x141b2f893: add rax, rcx
    rax = v7492;

    // 0x141b2f896: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v5187;

    // 0x141b2f89d: sub rdx, rax
    rdx = v7530;

    // 0x141b2f8ad: mov r11, qword ptr [rbp - 0x18]
    r11 = v5390;

    // 0x141b2f8b1: imul rcx, r11
    rcx = v7542;

    // 0x141b2f8b5: mov rdx, qword ptr [rbp - 0x68]
    rdx = v5720;

    // 0x141b2f8b9: sub rdx, rax
    rdx = v7556;

    // 0x141b2f8bc: sub rdx, rcx
    rdx = t146;

    // 0x141b2f8bf: mov rsi, rdx
    rsi = v7566;

    // 0x141b2f8cc: add rdx, rsi
    rdx = t147;

    // 0x141b2f8cf: imul rdx, r15
    rdx = t148;

    // 0x141b2f8d3: sub rbx, rax
    rbx = v6223;

    // 0x141b2f8d9: sub rbx, rdx
    rbx = t149;

    // 0x141b2f8e6: add rsi, rbx
    rsi = t150;

    // 0x141b2f8e9: add rax, qword ptr [rbp - 0xa8]
    rax = v2792;

    // 0x141b2f8f7: add rax, rdx
    rax = t151;

    // 0x141b2f904: add rcx, rax
    rcx = t152;

    // 0x141b2f907: add rcx, rsi
    rcx = v7654;

    // 0x141b2f938: add rdx, rcx
    rdx = v7693;

    // 0x141b2f93f: sub rcx, rdx
    rcx = v7689;

    // 0x141b2f94c: add rsi, rcx
    rsi = v7715;

    // 0x141b2f94f: imul rsi, r9
    rsi = v7717;

    // 0x141b2f964: imul rdi, r11
    rdi = v7739;

    // 0x141b2f978: imul r9, r15
    r9 = t153;

    // 0x141b2f97c: sub rcx, r9
    rcx = t154;

    // 0x141b2f989: add r11, rcx
    r11 = t155;

    // 0x141b2f98c: imul r11, qword ptr [rbp - 0x28]
    r11 = v7777;

    // 0x141b2f991: sub rcx, r11
    rcx = t156;

    // 0x141b2f994: add rcx, r8
    rcx = t157;

    // 0x141b2f99b: add rax, qword ptr [rbp - 0xb0]
    rax = v2974;

    // 0x141b2f9a2: add rax, rdx
    rax = v7809;

    // 0x141b2f9ab: add rax, r9
    rax = t158;

    // 0x141b2f9ae: add rax, r11
    rax = t159;

    // 0x141b2f9b1: add rax, rcx
    rax = v7849;

    // 0x141b2f9be: add rcx, rax
    rcx = t160;

    // 0x141b2f9c1: add rcx, r13
    rcx = t161;

    // 0x141b2f9cb: pop rbp
    rbp = v2057;

    // 0x1403f181b: mov rsp, r12
    rsp = v7355;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6722;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6846;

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
    r9 = v2051;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v6951;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v7309;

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
    rdi = v7211;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7461;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1401b0885: mov rsi, rdx
    rsi = v7965;

    // 0x1401b0888: mov rdi, rcx
    rdi = v7909;

    // 0x1401b0895: mov rdx, rcx
    rdx = v7909;

    // 0x1401b0898: imul rdx, rax
    rdx = t162;

    // 0x1401b089c: mov rbx, rdx
    rbx = v8039;

    // 0x1401b089f: shr rbx, 0x20
    rbx = t163;

    // 0x1401b08a3: mov rcx, rdx
    rcx = v8039;

    // 0x1401b08a6: shr rcx, 0x3c
    rcx = t164;

    // 0x1401b08aa: shr rbx, cl
    rbx = t165;

    // 0x1401b08ad: xor rbx, rdx
    rbx = t166;

    // 0x1401b08b0: imul rbx, rax
    rbx = t167;

    // 0x1401b08b4: xor rbx, rdi
    rbx = t168;

    // 0x1401b08c1: imul rax, rbx
    rax = t169;

    // 0x1401b08cf: xor rcx, rdi
    rcx = t170;

    // 0x1401b08d2: xor rcx, rax
    rcx = t171;

    // 0x1401b08df: imul rax, rbx
    rax = t172;

    // 0x1401b08ed: xor r8, rax
    r8 = t173;

    // 0x1401b08fa: imul rax, rbx
    rax = t174;

    // 0x1401b0905: sub r9, rax
    r9 = t175;

    // 0x1401b0908: xor edx, edx
    rdx = 0x0;

    // 0x1401b090a: call r9
    rsp = 0x7fff001fefb8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t176;
    *(uint8_t*)0x7fff001fee4e = t177;
    *(uint8_t*)0x7fff001fee4d = t178;
    *(uint8_t*)0x7fff001fee4c = t179;
    *(uint8_t*)0x7fff001fee4b = t180;
    *(uint8_t*)0x7fff001fee4a = t181;
    *(uint8_t*)0x7fff001fee49 = t182;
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
    *(uint8_t*)0x7fff001fee77 = t183;
    *(uint8_t*)0x7fff001fee76 = t184;
    *(uint8_t*)0x7fff001fee75 = t185;
    *(uint8_t*)0x7fff001fee74 = t186;
    *(uint8_t*)0x7fff001fee73 = t187;
    *(uint8_t*)0x7fff001fee72 = t188;
    *(uint8_t*)0x7fff001fee71 = t189;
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
    *(uint8_t*)0x7fff001fee97 = t190;
    *(uint8_t*)0x7fff001fee96 = t191;
    *(uint8_t*)0x7fff001fee95 = t192;
    *(uint8_t*)0x7fff001fee94 = t193;
    *(uint8_t*)0x7fff001fee93 = t194;
    *(uint8_t*)0x7fff001fee92 = t195;
    *(uint8_t*)0x7fff001fee91 = t196;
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
    *(uint8_t*)0x7fff001feecf = t197;
    *(uint8_t*)0x7fff001feece = t198;
    *(uint8_t*)0x7fff001feecd = t199;
    *(uint8_t*)0x7fff001feecc = t200;
    *(uint8_t*)0x7fff001feecb = t201;
    *(uint8_t*)0x7fff001feeca = t202;
    *(uint8_t*)0x7fff001feec9 = t203;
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
    *(uint8_t*)0x7fff001fee27 = t204;
    *(uint8_t*)0x7fff001fee26 = t205;
    *(uint8_t*)0x7fff001fee25 = t206;
    *(uint8_t*)0x7fff001fee24 = t207;
    *(uint8_t*)0x7fff001fee23 = t208;
    *(uint8_t*)0x7fff001fee22 = t209;
    *(uint8_t*)0x7fff001fee21 = t210;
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
    *(uint8_t*)0x7fff001fef2f = t211;
    *(uint8_t*)0x7fff001fef2e = t212;
    *(uint8_t*)0x7fff001fef2d = t213;
    *(uint8_t*)0x7fff001fef2c = t214;
    *(uint8_t*)0x7fff001fef2b = t215;
    *(uint8_t*)0x7fff001fef2a = t216;
    *(uint8_t*)0x7fff001fef29 = t217;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t218;
    *(uint8_t*)0x7fff001fef3e = t219;
    *(uint8_t*)0x7fff001fef3d = t220;
    *(uint8_t*)0x7fff001fef3c = t221;
    *(uint8_t*)0x7fff001fef3b = t222;
    *(uint8_t*)0x7fff001fef3a = t223;
    *(uint8_t*)0x7fff001fef39 = t224;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t225;
    *(uint8_t*)0x7fff001fef46 = t226;
    *(uint8_t*)0x7fff001fef45 = t227;
    *(uint8_t*)0x7fff001fef44 = t228;
    *(uint8_t*)0x7fff001fef43 = t229;
    *(uint8_t*)0x7fff001fef42 = t230;
    *(uint8_t*)0x7fff001fef41 = t231;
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
    *(uint8_t*)0x7fff001fef67 = t232;
    *(uint8_t*)0x7fff001fef66 = t233;
    *(uint8_t*)0x7fff001fef65 = t234;
    *(uint8_t*)0x7fff001fef64 = t235;
    *(uint8_t*)0x7fff001fef63 = t236;
    *(uint8_t*)0x7fff001fef62 = t237;
    *(uint8_t*)0x7fff001fef61 = t238;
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
    *(uint8_t*)0x7fff001fef97 = t239;
    *(uint8_t*)0x7fff001fef96 = t240;
    *(uint8_t*)0x7fff001fef95 = t241;
    *(uint8_t*)0x7fff001fef94 = t242;
    *(uint8_t*)0x7fff001fef93 = t243;
    *(uint8_t*)0x7fff001fef92 = t244;
    *(uint8_t*)0x7fff001fef91 = t245;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t246;
    *(uint8_t*)0x7fff001fef9e = t247;
    *(uint8_t*)0x7fff001fef9d = t248;
    *(uint8_t*)0x7fff001fef9c = t249;
    *(uint8_t*)0x7fff001fef9b = t250;
    *(uint8_t*)0x7fff001fef9a = t251;
    *(uint8_t*)0x7fff001fef99 = t252;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t253;
    *(uint8_t*)0x7fff001fefb6 = t254;
    *(uint8_t*)0x7fff001fefb5 = t255;
    *(uint8_t*)0x7fff001fefb4 = t256;
    *(uint8_t*)0x7fff001fefb3 = t257;
    *(uint8_t*)0x7fff001fefb2 = t258;
    *(uint8_t*)0x7fff001fefb1 = t259;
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

    // 0x140469f3d: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x142ae3824: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x142ae3835: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141b2e93c: push rbp
    *(uint8_t*)0x7fff001fee37 = t232;
    *(uint8_t*)0x7fff001fee36 = t233;
    *(uint8_t*)0x7fff001fee35 = t234;
    *(uint8_t*)0x7fff001fee34 = t235;
    *(uint8_t*)0x7fff001fee33 = t236;
    *(uint8_t*)0x7fff001fee32 = t237;
    *(uint8_t*)0x7fff001fee31 = t238;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141b2e94b: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0x33;
    *(uint8_t*)0x7fff001fed8e = 0xcc;
    *(uint8_t*)0x7fff001fed8d = 0xfa;
    *(uint8_t*)0x7fff001fed8c = 0xdb;
    *(uint8_t*)0x7fff001fed8b = 0xc2;
    *(uint8_t*)0x7fff001fed8a = 0x30;
    *(uint8_t*)0x7fff001fed89 = 0xcd;
    *(uint64_t*)0x7fff001fed88 = v2792;

    // 0x141b2e957: mov qword ptr [rbp - 0x120], r15
    *(uint8_t*)0x7fff001fed17 = t260;
    *(uint8_t*)0x7fff001fed16 = t261;
    *(uint8_t*)0x7fff001fed15 = t262;
    *(uint8_t*)0x7fff001fed14 = t263;
    *(uint8_t*)0x7fff001fed13 = t264;
    *(uint8_t*)0x7fff001fed12 = t265;
    *(uint8_t*)0x7fff001fed11 = t266;
    *(uint64_t*)0x7fff001fed10 = v2805;

    // 0x141b2e963: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = t267;
    *(uint8_t*)0x7fff001fed06 = t268;
    *(uint8_t*)0x7fff001fed05 = t269;
    *(uint8_t*)0x7fff001fed04 = t270;
    *(uint8_t*)0x7fff001fed03 = t271;
    *(uint8_t*)0x7fff001fed02 = t272;
    *(uint8_t*)0x7fff001fed01 = t273;
    *(uint64_t*)0x7fff001fed00 = v2818;

    // 0x141b2e991: cmp r14, rax
    *(bytes<0>*)<sym> = 0x497bc0a7b663e147;

    // 0x141b2e994: setb byte ptr [rbp - 4]
    *(uint8_t*)0x7fff001fee2c = 0x0;

    // 0x141b2e9a4: cmp r14, rax
    *(bytes<0>*)<sym> = 0x497bc0a7b663e148;

    // 0x141b2e9d6: mov qword ptr [rbp - 0x70], rdx
    *(uint64_t*)0x7fff001fedc0 = v2913;

    // 0x141b2e9ec: mov qword ptr [rbp - 0xd8], rdx
    *(uint8_t*)0x7fff001fed5f = t274;
    *(uint8_t*)0x7fff001fed5e = t275;
    *(uint8_t*)0x7fff001fed5d = t276;
    *(uint8_t*)0x7fff001fed5c = t277;
    *(uint8_t*)0x7fff001fed5b = t278;
    *(uint8_t*)0x7fff001fed5a = t279;
    *(uint8_t*)0x7fff001fed59 = t280;
    *(uint64_t*)0x7fff001fed58 = v2948;

    // 0x141b2e9fb: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = t281;
    *(uint8_t*)0x7fff001fee0e = t282;
    *(uint8_t*)0x7fff001fee0d = t283;
    *(uint8_t*)0x7fff001fee0c = t284;
    *(uint8_t*)0x7fff001fee0b = t285;
    *(uint8_t*)0x7fff001fee0a = t286;
    *(uint8_t*)0x7fff001fee09 = t287;
    *(uint64_t*)0x7fff001fee08 = v2961;

    // 0x141b2ea07: mov qword ptr [rbp - 0xb0], rdx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x1;
    *(uint8_t*)0x7fff001fed83 = 0x40;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x3d;
    *(uint64_t*)0x7fff001fed80 = v2974;

    // 0x141b2ea16: mov qword ptr [rbp - 0x50], r8
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v2987;

    // 0x141b2ea22: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fedaf = t288;
    *(uint8_t*)0x7fff001fedae = t289;
    *(uint8_t*)0x7fff001fedad = t290;
    *(uint8_t*)0x7fff001fedac = t291;
    *(uint8_t*)0x7fff001fedab = t292;
    *(uint8_t*)0x7fff001fedaa = t293;
    *(uint8_t*)0x7fff001feda9 = t294;
    *(uint64_t*)0x7fff001feda8 = v3000;

    // 0x141b2ea31: mov qword ptr [rbp - 0x128], rdx
    *(uint8_t*)0x7fff001fed0f = t295;
    *(uint8_t*)0x7fff001fed0e = t296;
    *(uint8_t*)0x7fff001fed0d = t297;
    *(uint8_t*)0x7fff001fed0c = t298;
    *(uint8_t*)0x7fff001fed0b = t299;
    *(uint8_t*)0x7fff001fed0a = t300;
    *(uint8_t*)0x7fff001fed09 = t301;
    *(uint64_t*)0x7fff001fed08 = v3013;

    // 0x141b2ea40: mov qword ptr [rbp - 0x138], rdx
    *(uint8_t*)0x7fff001fecff = t302;
    *(uint8_t*)0x7fff001fecfe = t303;
    *(uint8_t*)0x7fff001fecfd = t304;
    *(uint8_t*)0x7fff001fecfc = t305;
    *(uint8_t*)0x7fff001fecfb = t306;
    *(uint8_t*)0x7fff001fecfa = t307;
    *(uint8_t*)0x7fff001fecf9 = t308;
    *(uint64_t*)0x7fff001fecf8 = v3026;

    // 0x141b2ea4f: mov qword ptr [rbp - 0x140], rdx
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v3039;

    // 0x141b2ea5e: mov qword ptr [rbp - 0x148], rdx
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v3052;

    // 0x141b2ea6d: mov qword ptr [rbp - 0x150], rdx
    *(uint8_t*)0x7fff001fece7 = t309;
    *(uint8_t*)0x7fff001fece6 = t310;
    *(uint8_t*)0x7fff001fece5 = t311;
    *(uint8_t*)0x7fff001fece4 = t312;
    *(uint8_t*)0x7fff001fece3 = t313;
    *(uint8_t*)0x7fff001fece2 = t314;
    *(uint8_t*)0x7fff001fece1 = t315;
    *(uint64_t*)0x7fff001fece0 = v3065;

    // 0x141b2eabf: cmp r11, r10
    *(bytes<0>*)<sym> = v3110;

    // 0x141b2eb01: mov qword ptr [rbp - 0x78], rbx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v2930;

    // 0x141b2eb08: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v2831;

    // 0x141b2eb27: cmp rcx, r8
    *(bytes<0>*)<sym> = v3264;

    // 0x141b2eb37: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v3301;

    // 0x141b2eb51: lea eax, [rdi + r9]
    *(bytes<0>*)<sym> = t316;

    // 0x141b2eb58: mov qword ptr [rbp - 0x30], rdi
    *(uint64_t*)0x7fff001fee00 = v3177;

    // 0x141b2eb67: mov r8d, r9d
    *(bytes<0>*)<sym> = t316;

    // 0x141b2eb6d: mov qword ptr [rbp - 0xf8], r9
    *(uint8_t*)0x7fff001fed3f = t317;
    *(uint8_t*)0x7fff001fed3e = t318;
    *(uint8_t*)0x7fff001fed3d = t319;
    *(uint8_t*)0x7fff001fed3c = t320;
    *(uint8_t*)0x7fff001fed3b = t321;
    *(uint8_t*)0x7fff001fed3a = t322;
    *(uint8_t*)0x7fff001fed39 = t323;
    *(uint64_t*)0x7fff001fed38 = v3323;

    // 0x141b2eb74: and r8d, ebx
    *(bytes<0>*)<sym> = t324;

    // 0x141b2eb77: and edx, ebx
    *(bytes<0>*)<sym> = t325;

    // 0x141b2eb79: and eax, ebx
    *(bytes<0>*)<sym> = t325;

    // 0x141b2eb89: mov qword ptr [rbp - 0x38], r9
    *(uint64_t*)0x7fff001fedf8 = v3424;

    // 0x141b2eb94: shr edi, 0x14
    *(bytes<0>*)<sym> = t326;

    // 0x141b2eb9a: cmp edx, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b2eba0: cmp edx, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b2eba7: sub edi, ecx
    *(bytes<0>*)<sym> = t327;

    // 0x141b2eba9: shl edi, 0x14
    *(bytes<0>*)<sym> = t328;

    // 0x141b2ebac: or edi, eax
    *(bytes<0>*)<sym> = t329;

    // 0x141b2ebae: mov dword ptr [rbp - 0x68], edi
    *(uint8_t*)0x7fff001fedcb = t330;
    *(uint8_t*)0x7fff001fedca = t331;
    *(uint8_t*)0x7fff001fedc9 = t332;
    *(uint32_t*)0x7fff001fedc8 = v3512;

    // 0x141b2ec88: mov qword ptr [rbp - 0x10], rbx
    *(uint64_t*)0x7fff001fee20 = v3623;

    // 0x141b2ecdf: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x986812c45fb218cf;

    // 0x141b2ecf3: mov qword ptr [rbp - 0x20], r13
    *(uint8_t*)0x7fff001fee17 = 0x91;
    *(uint8_t*)0x7fff001fee16 = 0xdc;
    *(uint8_t*)0x7fff001fee15 = 0x95;
    *(uint8_t*)0x7fff001fee14 = 0x8d;
    *(uint8_t*)0x7fff001fee13 = 0xc0;
    *(uint8_t*)0x7fff001fee12 = 0x47;
    *(uint8_t*)0x7fff001fee11 = 0x6c;
    *(uint64_t*)0x7fff001fee10 = v3188;

    // 0x141b2ed0a: mov qword ptr [rbp - 0x80], r10
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v3865;

    // 0x141b2ed25: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x7f;
    *(uint8_t*)0x7fff001fedd4 = 0xff;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x1f;
    *(uint8_t*)0x7fff001fedd1 = 0xec;
    *(uint64_t*)0x7fff001fedd0 = v3945;

    // 0x141b2ed31: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v3968;

    // 0x141b2ed9c: mov qword ptr [rbp - 0x118], r12
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x7f;
    *(uint8_t*)0x7fff001fed1c = 0xff;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x1f;
    *(uint8_t*)0x7fff001fed19 = 0xee;
    *(uint64_t*)0x7fff001fed18 = v2673;

    // 0x141b2edc0: mov qword ptr [rbp - 0x58], rbx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v4133;

    // 0x141b2edd4: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v4157;

    // 0x141b2eddf: mov byte ptr [rbp - 6], r12b
    *(uint8_t*)0x7fff001fee2a = 0x1;

    // 0x141b2ee22: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v4243;

    // 0x141b2ee2c: mov byte ptr [rbp - 7], al
    *(uint8_t*)0x7fff001fee29 = 0x1;

    // 0x141b2ee72: mov qword ptr [rbp - 0x100], r8
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v4343;

    // 0x141b2ee7c: mov dword ptr [rbp - 0x8c], eax
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x1;
    *(uint32_t*)0x7fff001feda4 = 0x1;

    // 0x141b2ee8a: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v4380;

    // 0x141b2eea9: add qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x7f;
    *(uint8_t*)0x7fff001fedec = 0xff;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x1f;
    *(uint8_t*)0x7fff001fede9 = 0xec;
    *(uint64_t*)0x7fff001fede8 = v3968;

    // 0x141b2eebb: cmp r9, r8
    *(bytes<0>*)<sym> = 0x5a4e9ebe69653c7;

    // 0x141b2eebe: setb byte ptr [rbp - 5]
    *(uint8_t*)0x7fff001fee2b = 0x0;

    // 0x141b2eece: cmp r9, r8
    *(bytes<0>*)<sym> = 0x5a4e9ebe69653c8;

    // 0x141b2ef53: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v4482;

    // 0x141b2ef5d: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = t333;
    *(uint8_t*)0x7fff001fed66 = t334;
    *(uint8_t*)0x7fff001fed65 = t335;
    *(uint8_t*)0x7fff001fed64 = t336;
    *(uint8_t*)0x7fff001fed63 = t337;
    *(uint8_t*)0x7fff001fed62 = t338;
    *(uint8_t*)0x7fff001fed61 = t339;
    *(uint64_t*)0x7fff001fed60 = v4624;

    // 0x141b2f03c: mov qword ptr [rbp - 0xc8], rbx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x3;
    *(uint64_t*)0x7fff001fed68 = v4881;

    // 0x141b2f046: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = 0xb1;
    *(uint8_t*)0x7fff001fed46 = 0xf7;
    *(uint8_t*)0x7fff001fed45 = 0xc2;
    *(uint8_t*)0x7fff001fed44 = 0x2;
    *(uint8_t*)0x7fff001fed43 = 0x1e;
    *(uint8_t*)0x7fff001fed42 = 0x65;
    *(uint8_t*)0x7fff001fed41 = 0x8;
    *(uint64_t*)0x7fff001fed40 = v4896;

    // 0x141b2f09c: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x2a8f26a711a54fe1;

    // 0x141b2f0c7: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v5053;

    // 0x141b2f0d6: mov qword ptr [rbp - 0xe8], r10
    *(uint8_t*)0x7fff001fed4f = 0xfa;
    *(uint8_t*)0x7fff001fed4e = 0x6a;
    *(uint8_t*)0x7fff001fed4d = 0x9;
    *(uint8_t*)0x7fff001fed4c = 0x34;
    *(uint8_t*)0x7fff001fed4b = 0xed;
    *(uint8_t*)0x7fff001fed4a = 0x6a;
    *(uint8_t*)0x7fff001fed49 = 0x4c;
    *(uint64_t*)0x7fff001fed48 = v5082;

    // 0x141b2f12c: mov qword ptr [rbp - 0xe0], rdi
    *(uint8_t*)0x7fff001fed57 = 0xbc;
    *(uint8_t*)0x7fff001fed56 = 0x22;
    *(uint8_t*)0x7fff001fed55 = 0xd4;
    *(uint8_t*)0x7fff001fed54 = 0x10;
    *(uint8_t*)0x7fff001fed53 = 0xb8;
    *(uint8_t*)0x7fff001fed52 = 0xdc;
    *(uint8_t*)0x7fff001fed51 = 0xfa;
    *(uint64_t*)0x7fff001fed50 = v5187;

    // 0x141b2f13f: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v5211;

    // 0x141b2f1ce: mov byte ptr [rbp - 2], cl
    *(uint8_t*)0x7fff001fee2e = 0x68;

    // 0x141b2f1d7: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5390;

    // 0x141b2f1ed: mov qword ptr [rbp - 0xc0], rbx
    *(uint8_t*)0x7fff001fed77 = 0x4c;
    *(uint8_t*)0x7fff001fed76 = 0x63;
    *(uint8_t*)0x7fff001fed75 = 0x28;
    *(uint8_t*)0x7fff001fed74 = 0xdd;
    *(uint8_t*)0x7fff001fed73 = 0xe3;
    *(uint8_t*)0x7fff001fed72 = 0x2c;
    *(uint8_t*)0x7fff001fed71 = 0x4b;
    *(uint64_t*)0x7fff001fed70 = v5408;

    // 0x141b2f1f7: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v5435;

    // 0x141b2f20b: setne byte ptr [rbp - 3]
    *(uint8_t*)0x7fff001fee2d = t340;
    *(uint8_t*)0x7fff001fee2d = t340;

    // 0x141b2f24b: setne byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = t341;
    *(uint8_t*)0x7fff001fee2f = t341;

    // 0x141b2f280: mov dword ptr [r9 + rcx], r12d
    *(uint8_t*)0x7fff001fed7b = t330;
    *(uint8_t*)0x7fff001fed7a = t331;
    *(uint8_t*)0x7fff001fed79 = t332;
    *(uint32_t*)0x7fff001fed78 = v3512;

    // 0x141b2f290: mov qword ptr [r12 + r9], rcx
    *(uint8_t*)0x7fff001fed7f = t342;
    *(uint8_t*)0x7fff001fed7e = t343;
    *(uint8_t*)0x7fff001fed7d = t344;
    *(uint8_t*)0x7fff001fed7c = t345;
    *(uint8_t*)0x7fff001fed7b = t346;
    *(uint8_t*)0x7fff001fed7a = t347;
    *(uint8_t*)0x7fff001fed79 = t348;
    *(uint64_t*)0x7fff001fed78 = v5598;

    // 0x141b2f2eb: mov qword ptr [rbp - 0x68], rsi
    *(uint8_t*)0x7fff001fedcf = t349;
    *(uint8_t*)0x7fff001fedce = t350;
    *(uint8_t*)0x7fff001fedcd = t351;
    *(uint8_t*)0x7fff001fedcc = t352;
    *(uint8_t*)0x7fff001fedcb = t353;
    *(uint8_t*)0x7fff001fedca = t354;
    *(uint8_t*)0x7fff001fedc9 = t355;
    *(uint64_t*)0x7fff001fedc8 = v5720;

    // 0x141b2f308: and r9d, dword ptr [rbp - 0x78]
    *(bytes<0>*)<sym> = t356;

    // 0x141b2f30c: mov qword ptr [rbp - 0x38], r9
    *(uint8_t*)0x7fff001fedff = t357;
    *(uint8_t*)0x7fff001fedfe = t358;
    *(uint8_t*)0x7fff001fedfd = t359;
    *(uint8_t*)0x7fff001fedfc = t360;
    *(uint8_t*)0x7fff001fedfb = t361;
    *(uint8_t*)0x7fff001fedfa = t362;
    *(uint8_t*)0x7fff001fedf9 = t363;
    *(uint64_t*)0x7fff001fedf8 = v5775;

    // 0x141b2f39a: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5948;

    // 0x141b2f3a5: mov qword ptr [rbp - 0x10], rdi
    *(uint8_t*)0x7fff001fee27 = t364;
    *(uint8_t*)0x7fff001fee26 = t365;
    *(uint8_t*)0x7fff001fee25 = t366;
    *(uint8_t*)0x7fff001fee24 = t367;
    *(uint8_t*)0x7fff001fee23 = t368;
    *(uint8_t*)0x7fff001fee22 = t369;
    *(uint8_t*)0x7fff001fee21 = t370;
    *(uint64_t*)0x7fff001fee20 = v5965;

    // 0x141b2f3b6: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xa46cfdfa61f5d8ee;

    // 0x141b2f3f8: mov qword ptr [rbx + rcx], r15
    *(uint8_t*)0x7fff001ff00f = t371;
    *(uint8_t*)0x7fff001ff00e = t372;
    *(uint8_t*)0x7fff001ff00d = t373;
    *(uint8_t*)0x7fff001ff00c = t374;
    *(uint8_t*)0x7fff001ff00b = t375;
    *(uint8_t*)0x7fff001ff00a = t376;
    *(uint8_t*)0x7fff001ff009 = t377;
    *(uint64_t*)0x7fff001ff008 = v6049;

    // 0x141b2f410: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x5e87388d8104485c;

    // 0x141b2f454: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x93f900fd7def7d2c;

    // 0x141b2f4b1: mov eax, r15d
    *(bytes<0>*)<sym> = t378;

    // 0x141b2f4d6: mov eax, edi
    *(bytes<0>*)<sym> = t379;

    // 0x141b2f4d8: shl eax, cl
    *(bytes<0>*)<sym> = t380;

    // 0x141b2f4e5: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = t381;
    *(uint8_t*)0x7fff001fee26 = t382;
    *(uint8_t*)0x7fff001fee25 = t383;
    *(uint8_t*)0x7fff001fee24 = t384;
    *(uint8_t*)0x7fff001fee23 = t385;
    *(uint8_t*)0x7fff001fee22 = t386;
    *(uint8_t*)0x7fff001fee21 = t387;
    *(uint64_t*)0x7fff001fee20 = v6348;

    // 0x141b2f4e9: xor eax, edi
    *(bytes<0>*)<sym> = t388;

    // 0x141b2f4f5: shr edx, cl
    *(bytes<0>*)<sym> = t389;

    // 0x141b2f4f7: xor edx, eax
    *(bytes<0>*)<sym> = t390;

    // 0x141b2f506: shl esi, cl
    *(bytes<0>*)<sym> = t391;

    // 0x141b2f508: xor esi, edx
    *(bytes<0>*)<sym> = t392;

    // 0x141b2f50a: not esi
    *(bytes<0>*)<sym> = t393;

    // 0x141b2f5d6: mov qword ptr [rbp - 0x70], r14
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v6346;

    // 0x141b2f62a: movzx eax, sil
    *(bytes<0>*)<sym> = t394;
    *(bytes<0>*)<sym> = t395;

    // 0x141b2f62e: and eax, r8d
    *(bytes<0>*)<sym> = t396;

    // 0x141b2f6bb: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = t397;
    *(uint8_t*)0x7fff001fedae = t398;
    *(uint8_t*)0x7fff001fedad = t399;
    *(uint8_t*)0x7fff001fedac = t400;
    *(uint8_t*)0x7fff001fedab = t401;
    *(uint8_t*)0x7fff001fedaa = t402;
    *(uint8_t*)0x7fff001feda9 = t403;
    *(uint64_t*)0x7fff001feda8 = v6973;

    // 0x141b2f738: mov edi, ecx
    *(bytes<0>*)<sym> = t404;

    // 0x141b2f73d: movzx r14d, dil
    *(bytes<0>*)<sym> = t405;
    *(bytes<0>*)<sym> = t406;

    // 0x141b2f7c0: mov qword ptr [rcx], r13
    *(uint8_t*)0x7fff001fee47 = t407;
    *(uint8_t*)0x7fff001fee46 = t408;
    *(uint8_t*)0x7fff001fee45 = t409;
    *(uint8_t*)0x7fff001fee44 = t410;
    *(uint8_t*)0x7fff001fee43 = t411;
    *(uint8_t*)0x7fff001fee42 = t412;
    *(uint8_t*)0x7fff001fee41 = t413;
    *(uint64_t*)0x7fff001fee40 = v7263;

    // 0x141b2f7c3: mov qword ptr [rcx + 8], r12
    *(uint8_t*)0x7fff001fee4f = t414;
    *(uint8_t*)0x7fff001fee4e = t415;
    *(uint8_t*)0x7fff001fee4d = t416;
    *(uint8_t*)0x7fff001fee4c = t417;
    *(uint8_t*)0x7fff001fee4b = t418;
    *(uint8_t*)0x7fff001fee4a = t419;
    *(uint8_t*)0x7fff001fee49 = t420;
    *(uint64_t*)0x7fff001fee48 = v6722;

    // 0x141b2f7c7: mov qword ptr [rcx + 0x30], r8
    *(uint8_t*)0x7fff001fee77 = t421;
    *(uint8_t*)0x7fff001fee76 = t422;
    *(uint8_t*)0x7fff001fee75 = t423;
    *(uint8_t*)0x7fff001fee74 = t424;
    *(uint8_t*)0x7fff001fee73 = t425;
    *(uint8_t*)0x7fff001fee72 = t426;
    *(uint8_t*)0x7fff001fee71 = t427;
    *(uint64_t*)0x7fff001fee70 = v6846;

    // 0x141b2f7cb: mov qword ptr [rcx + 0xf0], r9
    *(uint8_t*)0x7fff001fef37 = t428;
    *(uint8_t*)0x7fff001fef36 = t429;
    *(uint8_t*)0x7fff001fef35 = t430;
    *(uint8_t*)0x7fff001fef34 = t431;
    *(uint8_t*)0x7fff001fef33 = t432;
    *(uint8_t*)0x7fff001fef32 = t433;
    *(uint8_t*)0x7fff001fef31 = t434;
    *(uint64_t*)0x7fff001fef30 = v6951;

    // 0x141b2f7d9: mov qword ptr [rcx + 0x100], rdi
    *(uint8_t*)0x7fff001fef47 = t435;
    *(uint8_t*)0x7fff001fef46 = t436;
    *(uint8_t*)0x7fff001fef45 = t437;
    *(uint8_t*)0x7fff001fef44 = t438;
    *(uint8_t*)0x7fff001fef43 = t439;
    *(uint8_t*)0x7fff001fef42 = t440;
    *(uint8_t*)0x7fff001fef41 = t441;
    *(uint64_t*)0x7fff001fef40 = v7309;

    // 0x141b2f7e0: mov qword ptr [rcx + 0x158], rsi
    *(uint8_t*)0x7fff001fef9f = t442;
    *(uint8_t*)0x7fff001fef9e = t443;
    *(uint8_t*)0x7fff001fef9d = t444;
    *(uint8_t*)0x7fff001fef9c = t445;
    *(uint8_t*)0x7fff001fef9b = t446;
    *(uint8_t*)0x7fff001fef9a = t447;
    *(uint8_t*)0x7fff001fef99 = t448;
    *(uint64_t*)0x7fff001fef98 = v7211;

    // 0x141b2f7e7: mov qword ptr [rcx + 0x168], rdx
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = v7227;

    // 0x141b2f7ee: mov qword ptr [rcx + 0x160], rax
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint64_t*)0x7fff001fefa0 = v7219;

    // 0x141b2f853: mov qword ptr [r12 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = t449;
    *(uint8_t*)0x7fff001fefb6 = t450;
    *(uint8_t*)0x7fff001fefb5 = t451;
    *(uint8_t*)0x7fff001fefb4 = t452;
    *(uint8_t*)0x7fff001fefb3 = t453;
    *(uint8_t*)0x7fff001fefb2 = t454;
    *(uint8_t*)0x7fff001fefb1 = t455;
    *(uint64_t*)0x7fff001fefb0 = v7461;

    // 0x141b2f90a: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t456;
    *(uint8_t*)0x7fff001fefde = t457;
    *(uint8_t*)0x7fff001fefdd = t458;
    *(uint8_t*)0x7fff001fefdc = t459;
    *(uint8_t*)0x7fff001fefdb = t460;
    *(uint8_t*)0x7fff001fefda = t461;
    *(uint8_t*)0x7fff001fefd9 = t462;
    *(uint64_t*)0x7fff001fefd8 = v7662;

    // 0x1403f181e: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3f;
    *(uint8_t*)0x7fff001fee39 = 0x18;
    *(uint64_t*)0x7fff001fee38 = 0x1403f1823;

    // 0x1403f182b: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3f;
    *(uint8_t*)0x7fff001feff9 = 0x18;
    *(uint64_t*)0x7fff001feff8 = 0x1403f182f;

    // 0x1401b087e: push rsi
    *(uint8_t*)0x7fff001feff7 = t463;
    *(uint8_t*)0x7fff001feff6 = t464;
    *(uint8_t*)0x7fff001feff5 = t465;
    *(uint8_t*)0x7fff001feff4 = t466;
    *(uint8_t*)0x7fff001feff3 = t467;
    *(uint8_t*)0x7fff001feff2 = t468;
    *(uint8_t*)0x7fff001feff1 = t469;
    *(uint64_t*)0x7fff001feff0 = v7929;

    // 0x1401b087f: push rdi
    *(uint8_t*)0x7fff001fefef = t470;
    *(uint8_t*)0x7fff001fefee = t471;
    *(uint8_t*)0x7fff001fefed = t472;
    *(uint8_t*)0x7fff001fefec = t473;
    *(uint8_t*)0x7fff001fefeb = t474;
    *(uint8_t*)0x7fff001fefea = t475;
    *(uint8_t*)0x7fff001fefe9 = t476;
    *(uint64_t*)0x7fff001fefe8 = v7961;

    // 0x1401b0880: push rbx
    *(uint8_t*)0x7fff001fefe7 = t477;
    *(uint8_t*)0x7fff001fefe6 = t478;
    *(uint8_t*)0x7fff001fefe5 = t479;
    *(uint8_t*)0x7fff001fefe4 = t480;
    *(uint8_t*)0x7fff001fefe3 = t481;
    *(uint8_t*)0x7fff001fefe2 = t482;
    *(uint8_t*)0x7fff001fefe1 = t483;
    *(uint64_t*)0x7fff001fefe0 = v7959;

    // 0x1401b090a: call r9
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x1;
    *(uint8_t*)0x7fff001fefbb = 0x40;
    *(uint8_t*)0x7fff001fefba = 0x1b;
    *(uint8_t*)0x7fff001fefb9 = 0x9;
    *(uint64_t*)0x7fff001fefb8 = 0x1401b090d;

    // 0x8f704458a60cdb32: add byte ptr [rax], al
    *(uint8_t*)0x0 = t484;
    *(uint8_t*)0x0 = t484;

    // 0x8f704458a60cdb34: add byte ptr [rax], al
    *(uint8_t*)0x0 = t485;
    *(uint8_t*)0x0 = t485;

    // 0x8f704458a60cdb36: add byte ptr [rax], al
    *(uint8_t*)0x0 = t486;
    *(uint8_t*)0x0 = t486;

    // 0x8f704458a60cdb38: add byte ptr [rax], al
    *(uint8_t*)0x0 = t487;
    *(uint8_t*)0x0 = t487;

    // 0x8f704458a60cdb3a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t488;
    *(uint8_t*)0x0 = t488;

    // 0x8f704458a60cdb3c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t489;
    *(uint8_t*)0x0 = t489;

    // 0x8f704458a60cdb3e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t490;
    *(uint8_t*)0x0 = t490;

    // 0x8f704458a60cdb40: add byte ptr [rax], al
    *(uint8_t*)0x0 = t491;
    *(uint8_t*)0x0 = t491;

    // 0x8f704458a60cdb42: add byte ptr [rax], al
    *(uint8_t*)0x0 = t492;
    *(uint8_t*)0x0 = t492;

    // 0x8f704458a60cdb44: add byte ptr [rax], al
    *(uint8_t*)0x0 = t493;
    *(uint8_t*)0x0 = t493;

    // 0x8f704458a60cdb46: add byte ptr [rax], al
    *(uint8_t*)0x0 = t494;
    *(uint8_t*)0x0 = t494;

    // 0x8f704458a60cdb48: add byte ptr [rax], al
    *(uint8_t*)0x0 = t495;
    *(uint8_t*)0x0 = t495;

    // 0x8f704458a60cdb4a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t496;
    *(uint8_t*)0x0 = t496;

    // 0x8f704458a60cdb4c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t497;
    *(uint8_t*)0x0 = t497;

    // 0x8f704458a60cdb4e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t498;
    *(uint8_t*)0x0 = t498;

    // 0x8f704458a60cdb50: add byte ptr [rax], al
    *(uint8_t*)0x0 = t499;
    *(uint8_t*)0x0 = t499;

    // 0x8f704458a60cdb52: add byte ptr [rax], al
    *(uint8_t*)0x0 = t500;
    *(uint8_t*)0x0 = t500;

    // 0x8f704458a60cdb54: add byte ptr [rax], al
    *(uint8_t*)0x0 = t501;
    *(uint8_t*)0x0 = t501;

    // 0x8f704458a60cdb56: add byte ptr [rax], al
    *(uint8_t*)0x0 = t502;
    *(uint8_t*)0x0 = t502;

    // 0x8f704458a60cdb58: add byte ptr [rax], al
    *(uint8_t*)0x0 = t503;
    *(uint8_t*)0x0 = t503;

    // 0x8f704458a60cdb5a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t504;
    *(uint8_t*)0x0 = t504;

    // 0x8f704458a60cdb5c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t505;
    *(uint8_t*)0x0 = t505;

    // 0x8f704458a60cdb5e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t506;
    *(uint8_t*)0x0 = t506;

    // 0x8f704458a60cdb60: add byte ptr [rax], al
    *(uint8_t*)0x0 = t507;
    *(uint8_t*)0x0 = t507;

    // 0x8f704458a60cdb62: add byte ptr [rax], al
    *(uint8_t*)0x0 = t508;
    *(uint8_t*)0x0 = t508;

    // 0x8f704458a60cdb64: add byte ptr [rax], al
    *(uint8_t*)0x0 = t509;
    *(uint8_t*)0x0 = t509;

    // 0x8f704458a60cdb66: add byte ptr [rax], al
    *(uint8_t*)0x0 = t510;
    *(uint8_t*)0x0 = t510;

    // 0x8f704458a60cdb68: add byte ptr [rax], al
    *(uint8_t*)0x0 = t511;
    *(uint8_t*)0x0 = t511;

    // 0x8f704458a60cdb6a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t512;
    *(uint8_t*)0x0 = t512;

    // 0x8f704458a60cdb6c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t513;
    *(uint8_t*)0x0 = t513;

    // 0x8f704458a60cdb6e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t514;
    *(uint8_t*)0x0 = t514;

    // 0x8f704458a60cdb70: add byte ptr [rax], al
    *(uint8_t*)0x0 = t515;
    *(uint8_t*)0x0 = t515;

    // 0x8f704458a60cdb72: add byte ptr [rax], al
    *(uint8_t*)0x0 = t516;
    *(uint8_t*)0x0 = t516;

    // 0x8f704458a60cdb74: add byte ptr [rax], al
    *(uint8_t*)0x0 = t517;
    *(uint8_t*)0x0 = t517;

    // 0x8f704458a60cdb76: add byte ptr [rax], al
    *(uint8_t*)0x0 = t518;
    *(uint8_t*)0x0 = t518;

    // 0x8f704458a60cdb78: add byte ptr [rax], al
    *(uint8_t*)0x0 = t519;
    *(uint8_t*)0x0 = t519;

    // 0x8f704458a60cdb7a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t520;
    *(uint8_t*)0x0 = t520;

    // 0x8f704458a60cdb7c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t521;
    *(uint8_t*)0x0 = t521;

    // 0x8f704458a60cdb7e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t522;
    *(uint8_t*)0x0 = t522;

    // 0x8f704458a60cdb80: add byte ptr [rax], al
    *(uint8_t*)0x0 = t523;
    *(uint8_t*)0x0 = t523;

    // 0x8f704458a60cdb82: add byte ptr [rax], al
    *(uint8_t*)0x0 = t524;
    *(uint8_t*)0x0 = t524;

    // 0x8f704458a60cdb84: add byte ptr [rax], al
    *(uint8_t*)0x0 = t525;
    *(uint8_t*)0x0 = t525;

    // 0x8f704458a60cdb86: add byte ptr [rax], al
    *(uint8_t*)0x0 = t526;
    *(uint8_t*)0x0 = t526;
```
