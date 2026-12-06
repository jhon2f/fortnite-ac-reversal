# Devirtualized pseudocode — chain driver_140394dd8

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140394dd8` |
| seed | `0x4bf92bfe4e667b98` |
| insns_emulated | `3571` |
| expected_insns | `1076` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd258ca` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1057 |
| raw mem_writes | 6054 |
| stmts after lifting | 2403 |
| constant-only writes before fold | 1284 |
| constant-only writes after fold  | 1284 |
| byte-stores coalesced | 124 |
| stmts killed by DCE | 662 |
| CSE duplicate RHS avoided | 51 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.57 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd258cc
```

## CSE common sub-expressions

```
    t1 = (v2880 - v2992)
    t2 = (v3013 - v2985)
    t3 = (v3034 + v3026)
    t4 = (v3057 - v2910)
    t5 = (v2985 + v3059)
    t6 = (v3075 + v3067)
    t7 = (v3105 - v3098)
    t8 = (v3115 + v3107)
    t9 = (v3098 + v3059)
   t10 = (v3729 + v3721)
   t11 = (v3731 + v3746)
   t12 = (v4280 + v3077)
   t13 = (v4434 - v4427)
   t14 = (v4444 + v4436)
   t15 = (v4454 * v3244)
   t16 = (v4462 ^ v4460)
   t17 = (v4464 * v4460)
   t18 = (v4475 >> 0x3c)
   t19 = (v4484 >> 0x20)
   t20 = (v4486 >> (zext<64>(extract<7:0>(v4477)) & 0x3f))
   t21 = (v4502 ^ v4500)
   t22 = (v4504 * v4500)
   t23 = (v4515 >> 0x3c)
   t24 = (v4524 >> 0x20)
   t25 = (v4526 >> (zext<64>(extract<7:0>(v4517)) & 0x3f))
   t26 = (v4493 ^ v4471)
   t27 = (v4540 * v4460)
   t28 = (v4533 ^ v4511)
   t29 = (v4551 * v4500)
   t30 = (v4558 ^ v4547)
   t31 = (v4618 ^ v4611)
   t32 = concat(0x0, ((v4632 == 0) ? 0x1 : 0x0))
   t33 = (v4649 ^ v4647)
   t34 = (v4653 * v4647)
   t35 = (v4664 >> 0x3c)
   t36 = (v4673 >> 0x20)
   t37 = (v4675 >> (zext<64>(extract<7:0>(v4666)) & 0x3f))
   t38 = (v4682 ^ v4660)
   t39 = (v4702 * v4647)
   t40 = (v4709 ^ v4547)
   t41 = (v4720 ^ v4713)
   t42 = concat(0x0, ((v4734 == 0) ? 0x1 : 0x0))
   t43 = (v4729 | v4627)
   t44 = concat(0x0, ((v4761 == 1) ? 0x1 : 0x0))
   t45 = (v4767 ^ v4765)
   t46 = (v4780 * v4765)
   t47 = (v4791 >> 0x3c)
   t48 = (v4800 >> 0x20)
   t49 = (v4802 >> (zext<64>(extract<7:0>(v4793)) & 0x3f))
   t50 = (v4809 ^ v4787)
   t51 = (v4816 * v4765)
   t52 = (v4823 ^ v4547)
   t53 = concat(0x0, ((v4849 == 0) ? 0x1 : 0x0))
   t54 = concat(0x0, ((v4849 == 1) ? 0x1 : 0x0))
   t55 = zext<?>(v4868)
   t56 = (v4887 - v4880)
   t57 = (v4897 + v4889)
   t58 = (v4446 * v4869)
   t59 = (v4921 - v4929)
   t60 = (v4941 + v4933)
   t61 = (v4427 + v2992)
   t62 = (v4951 + v4929)
   t63 = (v4959 + v4967)
   t64 = (v5027 * v4869)
   t65 = (v5074 - v5082)
   t66 = (v5105 + v5097)
   t67 = (v5115 + v5082)
   t68 = (v5123 + v5131)
   t69 = (v5203 ^ v5201)
   t70 = (v5205 * v5201)
   t71 = (v5216 >> 0x3c)
   t72 = (v5225 >> 0x20)
   t73 = (v5227 >> (zext<64>(extract<7:0>(v5218)) & 0x3f))
   t74 = (v5234 ^ v5212)
   t75 = (v5249 * v5201)
   t76 = (v5256 ^ v4547)
   t77 = (v5282 ^ v5278)
   t78 = (v5284 * v5278)
   t79 = (v5295 >> 0x3c)
   t80 = (v5304 >> 0x20)
   t81 = (v5306 >> (zext<64>(extract<7:0>(v5297)) & 0x3f))
   t82 = (v5322 ^ v5320)
   t83 = (v5324 * v5320)
   t84 = (v5335 >> 0x3c)
   t85 = (v5344 >> 0x20)
   t86 = (v5346 >> (zext<64>(extract<7:0>(v5337)) & 0x3f))
   t87 = (v5313 ^ v5291)
   t88 = (v5360 * v5278)
   t89 = (v5353 ^ v5331)
   t90 = (v5371 * v5320)
   t91 = (v5378 ^ v5367)
   t92 = (v5389 ^ v5382)
   t93 = (v5400 ^ v5398)
   t94 = (v5404 * v5398)
   t95 = (v5415 >> 0x3c)
   t96 = (v5424 >> 0x20)
   t97 = (v5426 >> (zext<64>(extract<7:0>(v5417)) & 0x3f))
   t98 = (v5433 ^ v5411)
   t99 = (v5440 * v5398)
  t100 = (v5447 ^ v5367)
  t101 = (v5458 ^ v5451)
  t102 = (v5467 + v5260)
  t103 = (v5469 * v4869)
  t104 = (v5460 | v5391)
  t105 = concat(0x0, ((v5493 == 1) ? 0x1 : 0x0))
  t106 = (v5552 ^ v5550)
  t107 = (v5554 * v5550)
  t108 = (v5565 >> 0x3c)
  t109 = (v5574 >> 0x20)
  t110 = (v5576 >> (zext<64>(extract<7:0>(v5567)) & 0x3f))
  t111 = (v5583 ^ v5561)
  t112 = (v5603 * v5550)
  t113 = (v5610 ^ v5367)
  t114 = concat(0x0, ((v5636 == 1) ? 0x1 : 0x0))
  t115 = (v5644 ^ v5642)
  t116 = (v5646 * v5642)
  t117 = (v5657 >> 0x3c)
  t118 = (v5666 >> 0x20)
  t119 = (v5668 >> (zext<64>(extract<7:0>(v5659)) & 0x3f))
  t120 = zext<?>(v5682)
  t121 = (v5675 ^ v5653)
  t122 = (v5701 * v5642)
  t123 = (v5708 ^ v5367)
  t124 = (v5730 - v5477)
  t125 = (v5740 + v5732)
  t126 = (v5742 * v5683)
  t127 = (v5792 + v5477)
  t128 = (v6049 - v5796)
  t129 = (v6148 - v5796)
  t130 = (v6150 - v6059)
  t131 = (v6166 + v6158)
  t132 = (v6227 - v5796)
  t133 = (v6247 - v6059)
  t134 = (v6263 + v5796)
  t135 = (v6047 - v6293)
  t136 = (v6265 - v6303)
  t137 = (v6315 + v6307)
  t138 = (v6293 + v6303)
  t139 = (v6356 + v6341)
  t140 = (v6372 - v6364)
  t141 = (v5796 + v3140)
  t142 = (v6382 + v6263)
  t143 = (v6390 + v6303)
  t144 = (v6398 + v6341)
  t145 = (v6414 + v6406)
  t146 = (v6453 * v6455)
  t147 = (v6463 * v4869)
  t148 = (v6455 - v6475)
  t149 = (v6491 * v5683)
  t150 = -(v6475)
  t151 = (v6475 + v6493)
  t152 = (v6525 - v6493)
  t153 = (v6483 - v6493)
  t154 = (v6533 + v6559)
  t155 = (v6549 - v6559)
  t156 = (v6541 - v6559)
  t157 = (v6604 + v6650)
  t158 = (v6662 - v6650)
  t159 = concat(extract<63:8>(v6686), 0x0)
  t160 = zext<?>(v6883)
  t161 = zext<?>(v6886)
  t162 = zext<?>(v6895)
  t163 = (v6880 - v6918)
  t164 = (v6925 + v6933)
  t165 = (v6908 - v6949)
  t166 = (v6957 + v6933)
  t167 = (v6973 - v6981)
  t168 = (v6981 + v6949)
  t169 = (v7001 + v6993)
  t170 = (v7003 + v7042)
  t171 = (v7160 | v4634)
  t172 = (v7169 | v5683)
  t173 = (v7162 | v7171)
  t174 = (v7187 * v7194)
  t175 = (v7178 * v7194)
  t176 = (v7206 * v7204)
  t177 = (v7210 + v7196)
  t178 = (v7222 * v7194)
  t179 = (v7208 * v7315)
  t180 = (v7344 * v7204)
  t181 = (v7336 + v7317)
  t182 = (v7346 + v7317)
  t183 = (v7214 + v7370)
  t184 = (v7358 - v7370)
  t185 = (v7350 - v7370)
  t186 = (v7404 + v7428)
  t187 = (v7420 - v7428)
  t188 = (v7548 - v7541)
  t189 = (v7558 * v7560)
  t190 = (v7566 * v7560)
  t191 = (v7560 | v7572)
  t192 = (v7550 + v7581)
  t193 = (v7574 * v7583)
  t194 = (v7591 - v7585)
  t195 = (v7599 + v7581)
  t196 = (v7625 + v7568)
  t197 = (v7627 * v7572)
  t198 = (v7568 - v7635)
  t199 = (v7639 + v7647)
  t200 = (v7678 * v3244)
  t201 = (v7684 + v4651)
  t202 = (v7707 - v7585)
  t203 = (v7709 - v7621)
  t204 = (v7717 + v7725)
  t205 = (v7585 + v7541)
  t206 = (v7617 - v7621)
  t207 = (v7735 + v7621)
  t208 = (v7773 - v7789)
  t209 = (v7781 + v7789)
  t210 = (v7809 + v7801)
  t211 = (v7858 - v7860)
  t212 = (v7870 + v7862)
  t213 = (v7872 * v5683)
  t214 = (v7862 - v7880)
  t215 = (v7892 + v7884)
  t216 = (v7880 + v7860)
  t217 = (v7922 - v7914)
  t218 = (v7914 + v7846)
  t219 = (v7940 + v7932)
  t220 = (v7850 - v8000)
  t221 = (v8010 + v8002)
  t222 = (v8000 + v7846)
  t223 = (v8028 + v8020)
  t224 = (v7639 - v7651)
  t225 = (v8098 + v8090)
  t226 = (v7647 + v8112)
  t227 = (v8112 - v8128)
  t228 = (v8140 + v8132)
  t229 = (v7562 + v2792)
  t230 = (v8154 + v7635)
  t231 = (v8162 + v7651)
  t232 = (v8178 + v8128)
  t233 = (v8202 + v8194)
  t234 = (v8204 + v6432)
  t235 = (v8382 << 0x30)
  t236 = (v8437 | v8276)
  t237 = extract<63:56>(v2048)
  t238 = extract<55:48>(v2048)
  t239 = extract<47:40>(v2048)
  t240 = extract<39:32>(v2048)
  t241 = extract<31:24>(v2048)
  t242 = extract<23:16>(v2048)
  t243 = extract<15:8>(v2048)
  t244 = extract<63:56>(v2050)
  t245 = extract<55:48>(v2050)
  t246 = extract<47:40>(v2050)
  t247 = extract<39:32>(v2050)
  t248 = extract<31:24>(v2050)
  t249 = extract<23:16>(v2050)
  t250 = extract<15:8>(v2050)
  t251 = extract<63:56>(v2054)
  t252 = extract<55:48>(v2054)
  t253 = extract<47:40>(v2054)
  t254 = extract<39:32>(v2054)
  t255 = extract<31:24>(v2054)
  t256 = extract<23:16>(v2054)
  t257 = extract<15:8>(v2054)
  t258 = extract<63:56>(v2058)
  t259 = extract<55:48>(v2058)
  t260 = extract<47:40>(v2058)
  t261 = extract<39:32>(v2058)
  t262 = extract<31:24>(v2058)
  t263 = extract<23:16>(v2058)
  t264 = extract<15:8>(v2058)
  t265 = extract<63:56>(v2056)
  t266 = extract<55:48>(v2056)
  t267 = extract<47:40>(v2056)
  t268 = extract<39:32>(v2056)
  t269 = extract<31:24>(v2056)
  t270 = extract<23:16>(v2056)
  t271 = extract<15:8>(v2056)
  t272 = extract<63:56>(v2051)
  t273 = extract<55:48>(v2051)
  t274 = extract<47:40>(v2051)
  t275 = extract<39:32>(v2051)
  t276 = extract<31:24>(v2051)
  t277 = extract<23:16>(v2051)
  t278 = extract<15:8>(v2051)
  t279 = extract<63:56>(v2053)
  t280 = extract<55:48>(v2053)
  t281 = extract<47:40>(v2053)
  t282 = extract<39:32>(v2053)
  t283 = extract<31:24>(v2053)
  t284 = extract<23:16>(v2053)
  t285 = extract<15:8>(v2053)
  t286 = extract<63:56>(v2055)
  t287 = extract<55:48>(v2055)
  t288 = extract<47:40>(v2055)
  t289 = extract<39:32>(v2055)
  t290 = extract<31:24>(v2055)
  t291 = extract<23:16>(v2055)
  t292 = extract<15:8>(v2055)
  t293 = extract<63:56>(v2057)
  t294 = extract<55:48>(v2057)
  t295 = extract<47:40>(v2057)
  t296 = extract<39:32>(v2057)
  t297 = extract<31:24>(v2057)
  t298 = extract<23:16>(v2057)
  t299 = extract<15:8>(v2057)
  t300 = extract<63:56>(v2403)
  t301 = extract<55:48>(v2403)
  t302 = extract<47:40>(v2403)
  t303 = extract<39:32>(v2403)
  t304 = extract<31:24>(v2403)
  t305 = extract<23:16>(v2403)
  t306 = extract<15:8>(v2403)
  t307 = extract<63:56>(v2059)
  t308 = extract<55:48>(v2059)
  t309 = extract<47:40>(v2059)
  t310 = extract<39:32>(v2059)
  t311 = extract<31:24>(v2059)
  t312 = extract<23:16>(v2059)
  t313 = extract<15:8>(v2059)
  t314 = extract<63:56>(v2049)
  t315 = extract<55:48>(v2049)
  t316 = extract<47:40>(v2049)
  t317 = extract<39:32>(v2049)
  t318 = extract<31:24>(v2049)
  t319 = extract<23:16>(v2049)
  t320 = extract<15:8>(v2049)
  t321 = extract<63:56>(v2992)
  t322 = extract<55:48>(v2992)
  t323 = extract<47:40>(v2992)
  t324 = extract<39:32>(v2992)
  t325 = extract<31:24>(v2992)
  t326 = extract<23:16>(v2992)
  t327 = extract<15:8>(v2992)
  t328 = extract<63:56>(v3005)
  t329 = extract<55:48>(v3005)
  t330 = extract<47:40>(v3005)
  t331 = extract<39:32>(v3005)
  t332 = extract<31:24>(v3005)
  t333 = extract<23:16>(v3005)
  t334 = extract<15:8>(v3005)
  t335 = extract<63:56>(v3036)
  t336 = extract<55:48>(v3036)
  t337 = extract<47:40>(v3036)
  t338 = extract<39:32>(v3036)
  t339 = extract<31:24>(v3036)
  t340 = extract<23:16>(v3036)
  t341 = extract<15:8>(v3036)
  t342 = extract<63:56>(v3077)
  t343 = extract<55:48>(v3077)
  t344 = extract<47:40>(v3077)
  t345 = extract<39:32>(v3077)
  t346 = extract<31:24>(v3077)
  t347 = extract<23:16>(v3077)
  t348 = extract<15:8>(v3077)
  t349 = extract<63:56>(v3153)
  t350 = extract<55:48>(v3153)
  t351 = extract<47:40>(v3153)
  t352 = extract<39:32>(v3153)
  t353 = extract<31:24>(v3153)
  t354 = extract<23:16>(v3153)
  t355 = extract<15:8>(v3153)
  t356 = extract<63:56>(v3166)
  t357 = extract<55:48>(v3166)
  t358 = extract<47:40>(v3166)
  t359 = extract<39:32>(v3166)
  t360 = extract<31:24>(v3166)
  t361 = extract<23:16>(v3166)
  t362 = extract<15:8>(v3166)
  t363 = extract<63:56>(v3192)
  t364 = extract<55:48>(v3192)
  t365 = extract<47:40>(v3192)
  t366 = extract<39:32>(v3192)
  t367 = extract<31:24>(v3192)
  t368 = extract<23:16>(v3192)
  t369 = extract<15:8>(v3192)
  t370 = extract<63:56>(v3205)
  t371 = extract<55:48>(v3205)
  t372 = extract<47:40>(v3205)
  t373 = extract<39:32>(v3205)
  t374 = extract<31:24>(v3205)
  t375 = extract<23:16>(v3205)
  t376 = extract<15:8>(v3205)
  t377 = extract<63:56>(v3231)
  t378 = extract<55:48>(v3231)
  t379 = extract<47:40>(v3231)
  t380 = extract<39:32>(v3231)
  t381 = extract<31:24>(v3231)
  t382 = extract<23:16>(v3231)
  t383 = extract<15:8>(v3231)
  t384 = extract<63:56>(v3244)
  t385 = extract<55:48>(v3244)
  t386 = extract<47:40>(v3244)
  t387 = extract<39:32>(v3244)
  t388 = extract<31:24>(v3244)
  t389 = extract<23:16>(v3244)
  t390 = extract<15:8>(v3244)
  t391 = extract<63:56>(v3257)
  t392 = extract<55:48>(v3257)
  t393 = extract<47:40>(v3257)
  t394 = extract<39:32>(v3257)
  t395 = extract<31:24>(v3257)
  t396 = extract<23:16>(v3257)
  t397 = extract<15:8>(v3257)
  t398 = extract<63:56>(v4284)
  t399 = extract<55:48>(v4284)
  t400 = extract<47:40>(v4284)
  t401 = extract<39:32>(v4284)
  t402 = extract<31:24>(v4284)
  t403 = extract<23:16>(v4284)
  t404 = extract<15:8>(v4284)
  t405 = extract<63:56>(v4566)
  t406 = extract<55:48>(v4566)
  t407 = extract<47:40>(v4566)
  t408 = extract<39:32>(v4566)
  t409 = extract<31:24>(v4566)
  t410 = extract<23:16>(v4566)
  t411 = extract<15:8>(v4566)
  t412 = extract<63:56>(v4651)
  t413 = extract<55:48>(v4651)
  t414 = extract<47:40>(v4651)
  t415 = extract<39:32>(v4651)
  t416 = extract<31:24>(v4651)
  t417 = extract<23:16>(v4651)
  t418 = extract<15:8>(v4651)
  t419 = (v4827 - v4834)
  t420 = (extract<31:0>(v4866) & extract<31:0>(v4763))
  t421 = extract<63:56>(v4971)
  t422 = extract<55:48>(v4971)
  t423 = extract<47:40>(v4971)
  t424 = extract<39:32>(v4971)
  t425 = extract<31:24>(v4971)
  t426 = extract<23:16>(v4971)
  t427 = extract<15:8>(v4971)
  t428 = extract<63:56>(v4869)
  t429 = extract<55:48>(v4869)
  t430 = extract<47:40>(v4869)
  t431 = extract<39:32>(v4869)
  t432 = extract<31:24>(v4868)
  t433 = extract<23:16>(v4868)
  t434 = extract<15:8>(v4868)
  t435 = extract<63:56>(v5260)
  t436 = extract<55:48>(v5260)
  t437 = extract<47:40>(v5260)
  t438 = extract<39:32>(v5260)
  t439 = extract<31:24>(v5260)
  t440 = extract<23:16>(v5260)
  t441 = extract<15:8>(v5260)
  t442 = (v5614 - v5621)
  t443 = (extract<31:0>(v5640) & extract<31:0>(v5548))
  t444 = extract<63:56>(v5683)
  t445 = extract<55:48>(v5683)
  t446 = extract<47:40>(v5683)
  t447 = extract<39:32>(v5683)
  t448 = extract<31:24>(v5682)
  t449 = extract<23:16>(v5682)
  t450 = extract<15:8>(v5682)
  t451 = extract<63:56>(v5712)
  t452 = extract<55:48>(v5712)
  t453 = extract<47:40>(v5712)
  t454 = extract<39:32>(v5712)
  t455 = extract<31:24>(v5712)
  t456 = extract<23:16>(v5712)
  t457 = extract<15:8>(v5712)
  t458 = extract<63:56>(v6432)
  t459 = extract<55:48>(v6432)
  t460 = extract<47:40>(v6432)
  t461 = extract<39:32>(v6432)
  t462 = extract<31:24>(v6432)
  t463 = extract<23:16>(v6432)
  t464 = extract<15:8>(v6432)
  t465 = extract<63:56>(v6440)
  t466 = extract<55:48>(v6440)
  t467 = extract<47:40>(v6440)
  t468 = extract<39:32>(v6440)
  t469 = extract<31:24>(v6440)
  t470 = extract<23:16>(v6440)
  t471 = extract<15:8>(v6440)
  t472 = extract<63:56>(v6686)
  t473 = extract<55:48>(v6686)
  t474 = extract<47:40>(v6686)
  t475 = extract<39:32>(v6686)
  t476 = extract<31:24>(v6686)
  t477 = extract<23:16>(v6686)
  t478 = extract<15:8>(v6686)
  t479 = extract<7:0>(v6880)
  t480 = zext<?>(v6882)
  t481 = (0xed292ecc - v6883)
  t482 = (v6886 + 0x12d6d135)
  t483 = extract<63:56>(v7046)
  t484 = extract<55:48>(v7046)
  t485 = extract<47:40>(v7046)
  t486 = extract<39:32>(v7046)
  t487 = extract<31:24>(v7046)
  t488 = extract<23:16>(v7046)
  t489 = extract<15:8>(v7046)
  t490 = extract<63:56>(v7452)
  t491 = extract<55:48>(v7452)
  t492 = extract<47:40>(v7452)
  t493 = extract<39:32>(v7452)
  t494 = extract<31:24>(v7452)
  t495 = extract<23:16>(v7452)
  t496 = extract<15:8>(v7452)
  t497 = extract<63:56>(v7688)
  t498 = extract<55:48>(v7688)
  t499 = extract<47:40>(v7688)
  t500 = extract<39:32>(v7688)
  t501 = extract<31:24>(v7688)
  t502 = extract<23:16>(v7688)
  t503 = extract<15:8>(v7688)
  t504 = extract<63:56>(v7825)
  t505 = extract<55:48>(v7825)
  t506 = extract<47:40>(v7825)
  t507 = extract<39:32>(v7825)
  t508 = extract<31:24>(v7825)
  t509 = extract<23:16>(v7825)
  t510 = extract<15:8>(v7825)
  t511 = extract<63:56>(v7954)
  t512 = extract<55:48>(v7954)
  t513 = extract<47:40>(v7954)
  t514 = extract<39:32>(v7954)
  t515 = extract<31:24>(v7954)
  t516 = extract<23:16>(v7954)
  t517 = extract<15:8>(v7954)
  t518 = extract<63:56>(v8042)
  t519 = extract<55:48>(v8042)
  t520 = extract<47:40>(v8042)
  t521 = extract<39:32>(v8042)
  t522 = extract<31:24>(v8042)
  t523 = extract<23:16>(v8042)
  t524 = extract<15:8>(v8042)
  t525 = extract<63:56>(v8258)
  t526 = extract<55:48>(v8258)
  t527 = extract<47:40>(v8258)
  t528 = extract<39:32>(v8258)
  t529 = extract<31:24>(v8258)
  t530 = extract<23:16>(v8258)
  t531 = extract<15:8>(v8258)
  t532 = extract<63:56>(v8298)
  t533 = extract<55:48>(v8298)
  t534 = extract<47:40>(v8298)
  t535 = extract<39:32>(v8298)
  t536 = extract<31:24>(v8298)
  t537 = extract<23:16>(v8298)
  t538 = extract<15:8>(v8298)
  t539 = extract<63:56>(v8296)
  t540 = extract<55:48>(v8296)
  t541 = extract<47:40>(v8296)
  t542 = extract<39:32>(v8296)
  t543 = extract<31:24>(v8296)
  t544 = extract<23:16>(v8296)
  t545 = extract<15:8>(v8296)
  t546 = extract<7:0>(v8444)
  t547 = (0x2 * extract<7:0>(v8444))
  t548 = (0x3 * extract<7:0>(v8444))
  t549 = (0x4 * extract<7:0>(v8444))
  t550 = (0x5 * extract<7:0>(v8444))
  t551 = (0x6 * extract<7:0>(v8444))
  t552 = (0x7 * extract<7:0>(v8444))
  t553 = (0x8 * extract<7:0>(v8444))
  t554 = (0x9 * extract<7:0>(v8444))
  t555 = (0xa * extract<7:0>(v8444))
  t556 = (0xb * extract<7:0>(v8444))
  t557 = (0xc * extract<7:0>(v8444))
  t558 = (0xd * extract<7:0>(v8444))
  t559 = (0xe * extract<7:0>(v8444))
  t560 = (0xf * extract<7:0>(v8444))
  t561 = (0x10 * extract<7:0>(v8444))
  t562 = (0x11 * extract<7:0>(v8444))
  t563 = (0x12 * extract<7:0>(v8444))
  t564 = (0x13 * extract<7:0>(v8444))
  t565 = (0x14 * extract<7:0>(v8444))
  t566 = (0x15 * extract<7:0>(v8444))
  t567 = (0x16 * extract<7:0>(v8444))
  t568 = (0x17 * extract<7:0>(v8444))
  t569 = (0x18 * extract<7:0>(v8444))
  t570 = (0x19 * extract<7:0>(v8444))
  t571 = (0x1a * extract<7:0>(v8444))
  t572 = (0x1b * extract<7:0>(v8444))
  t573 = (0x1c * extract<7:0>(v8444))
  t574 = (0x1d * extract<7:0>(v8444))
  t575 = (0x1e * extract<7:0>(v8444))
  t576 = (0x1f * extract<7:0>(v8444))
  t577 = (0x20 * extract<7:0>(v8444))
  t578 = (0x21 * extract<7:0>(v8444))
  t579 = (0x22 * extract<7:0>(v8444))
  t580 = (0x23 * extract<7:0>(v8444))
  t581 = (0x24 * extract<7:0>(v8444))
  t582 = (0x25 * extract<7:0>(v8444))
  t583 = (0x26 * extract<7:0>(v8444))
  t584 = (0x27 * extract<7:0>(v8444))
  t585 = (0x28 * extract<7:0>(v8444))
  t586 = (0x29 * extract<7:0>(v8444))
  t587 = (0x2a * extract<7:0>(v8444))
  t588 = (0x2b * extract<7:0>(v8444))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14188b39a: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1411ceda5: mov rbp, rsp
    rbp = v2770;

    // 0x1411cedaf: mov rsi, qword ptr [r12 + 0xc0]
    rsi = v2390;

    // 0x1411cedbe: mov rdi, qword ptr [r12 + 0xf0]
    rdi = v2406;

    // 0x1411cedcd: mov r9, qword ptr [r12 + 0x198]
    r9 = v2731;

    // 0x1411cedff: mov r10, rcx
    r10 = v2863;

    // 0x1411cee16: mov r15, rcx
    r15 = v2876;

    // 0x1411cee19: mov r8, rcx
    r8 = v2876;

    // 0x1411cee1f: mov rcx, r15
    rcx = v2882;

    // 0x1411cee54: mov rbx, rdi
    rbx = v2949;

    // 0x1411cee57: add rcx, rdx
    rcx = v2941;

    // 0x1411cee64: mov rdi, r9
    rdi = v2818;

    // 0x1411cee6e: mov rsi, qword ptr [r12 + 0x120]
    rsi = v2057;

    // 0x1411cee7a: sub r8, rsi
    r8 = t1;

    // 0x1411cee7d: mov rax, r8
    rax = v3005;

    // 0x1411cee84: sub rax, rdx
    rax = t2;

    // 0x1411cee91: add r9, rax
    r9 = t3;

    // 0x1411cee94: mov r14, r9
    r14 = v3036;

    // 0x1411cee9b: mov rax, rsi
    rax = v2992;

    // 0x1411cee9e: sub rax, r13
    rax = t4;

    // 0x1411ceea1: add rdx, rax
    rdx = t5;

    // 0x1411ceeae: add rsi, rdx
    rsi = t6;

    // 0x1411ceec2: mov rdx, r8
    rdx = v3005;

    // 0x1411ceec5: sub rdx, r9
    rdx = t7;

    // 0x1411ceed2: add r11, rdx
    r11 = t8;

    // 0x1411ceed9: imul rcx, r10
    rcx = v2962;

    // 0x1411ceedd: mov rdx, qword ptr [r12]
    rdx = v2710;

    // 0x1411ceee8: mov rdx, qword ptr [r12 + 8]
    rdx = v2048;

    // 0x1411ceef4: mov rdx, qword ptr [r12 + 0x30]
    rdx = v2050;

    // 0x1411cef09: mov rdx, qword ptr [r12 + 0x50]
    rdx = v2054;

    // 0x1411cef15: mov rdx, qword ptr [r12 + 0x88]
    rdx = v2058;

    // 0x1411cef24: mov rdx, qword ptr [r12 + 0xa8]
    rdx = v2315;

    // 0x1411cef30: mov rdx, qword ptr [r12 + 0xe8]
    rdx = v2051;

    // 0x1411cef3f: mov rdx, qword ptr [r12 + 0x150]
    rdx = v2403;

    // 0x1411cef4e: mov rdx, qword ptr [r12 + 0x170]
    rdx = v2049;

    // 0x1411cef5d: mov rdi, r13
    rdi = v2910;

    // 0x1411cef64: mov rdx, r14
    rdx = v3044;

    // 0x1411cef6b: mov r13, rbx
    r13 = v2960;

    // 0x1411cef72: add rdx, rsi
    rdx = v3077;

    // 0x1411cef75: imul rdx, r10
    rdx = v3293;

    // 0x1411cef9c: mov rdi, rsi
    rdi = v3305;

    // 0x1411cefad: or rdi, rdx
    rdi = v3322;

    // 0x1411cefba: mov rsi, rdi
    rsi = v3372;

    // 0x1411cefbd: mov r12, rdi
    r12 = v3372;

    // 0x1411cefc0: xor rsi, rdx
    rsi = v3379;

    // 0x1411cefc7: mov rcx, rsi
    rcx = v3392;

    // 0x1411cefce: mov r10, rsi
    r10 = v3392;

    // 0x1411cefe5: mov rbx, rdi
    rbx = v3372;

    // 0x1411cefe8: xor rbx, rsi
    rbx = v3428;

    // 0x1411cefef: mov rcx, rbx
    rcx = v3439;

    // 0x1411ceff6: mov rdi, rbx
    rdi = v3439;

    // 0x1411cf00e: mov r8, rdi
    r8 = v3479;

    // 0x1411cf01b: mov rsi, r12
    rsi = v3383;

    // 0x1411cf01e: xor rsi, rdx
    rsi = v3492;

    // 0x1411cf025: mov rcx, rsi
    rcx = v3503;

    // 0x1411cf02c: mov rbx, rsi
    rbx = v3503;

    // 0x1411cf043: mov rdi, rcx
    rdi = v3534;

    // 0x1411cf071: or rcx, rdi
    rcx = v3541;

    // 0x1411cf081: mov r10, r12
    r10 = v3383;

    // 0x1411cf084: xor r10, rsi
    r10 = v3619;

    // 0x1411cf08b: mov rcx, r10
    rcx = v3630;

    // 0x1411cf092: mov rbx, r10
    rbx = v3630;

    // 0x1411cf0c4: mov r14, rcx
    r14 = v3701;

    // 0x1411cf0cb: add r9, rax
    r9 = t9;

    // 0x1411cf0d8: add rax, r9
    rax = t10;

    // 0x1411cf0db: or r14, r13
    r14 = v3708;

    // 0x1411cf0de: imul r11, r14
    r11 = v3117;

    // 0x1411cf0e2: add rax, r11
    rax = t11;

    // 0x1411cf0e5: mov r9, qword ptr [rbp - 0x20]
    r9 = v2865;

    // 0x1411cf0e9: imul rax, r9
    rax = v3750;

    // 0x1411cf0ff: mov rsi, rdx
    rsi = v3766;

    // 0x1411cf102: xor rsi, rdi
    rsi = v3768;

    // 0x1411cf109: mov rcx, rsi
    rcx = v3779;

    // 0x1411cf110: mov rax, rsi
    rax = v3779;

    // 0x1411cf12b: mov rsi, rdx
    rsi = v3766;

    // 0x1411cf12e: xor rsi, rdi
    rsi = v3819;

    // 0x1411cf135: mov rcx, rsi
    rcx = v3830;

    // 0x1411cf13c: mov rbx, rsi
    rbx = v3830;

    // 0x1411cf15a: mov rsi, rdx
    rsi = v3766;

    // 0x1411cf15d: xor rsi, rdi
    rsi = v3877;

    // 0x1411cf164: mov rcx, rsi
    rcx = v3888;

    // 0x1411cf16b: mov r11, rsi
    r11 = v3888;

    // 0x1411cf199: mov r8, rax
    r8 = v3946;

    // 0x1411cf1a3: mov r13, r12
    r13 = v3383;

    // 0x1411cf1b0: sub r11, r12
    r11 = v3976;

    // 0x1411cf1b3: mov rax, r14
    rax = v3739;

    // 0x1411cf1b6: imul rax, r11
    rax = v3978;

    // 0x1411cf1bd: imul rax, r9
    rax = v3992;

    // 0x1411cf1da: or r8, rcx
    r8 = v3919;

    // 0x1411cf1f1: xor rdx, r8
    rdx = v4060;

    // 0x1411cf1f8: mov rcx, rdx
    rcx = v4069;

    // 0x1411cf1ff: mov r10, rdx
    r10 = v4069;

    // 0x1411cf231: or rcx, rdi
    rcx = v4140;

    // 0x1411cf23b: imul r11, r14
    r11 = v3978;

    // 0x1411cf24c: mov rcx, rsi
    rcx = v4004;

    // 0x1411cf24f: or rcx, rax
    rcx = v4184;

    // 0x1411cf252: lea rdx, [rsi + rax]
    rdx = v4184;

    // 0x1411cf256: mov rdi, rdx
    rdi = v4195;

    // 0x1411cf25c: imul r11, r9
    r11 = v4176;

    // 0x1411cf284: or rsi, rdx
    rsi = v4243;

    // 0x1411cf287: imul r14, qword ptr [rbp - 8]
    r14 = v3036;

    // 0x1411cf28c: add r14, qword ptr [rbp - 0x70]
    r14 = t12;

    // 0x1411cf29e: mov r12, qword ptr [rbp - 0x78]
    r12 = v2818;

    // 0x1411cf2a5: mov rcx, r15
    rcx = v2882;

    // 0x1411cf2b8: mov r8, qword ptr [rbp - 0x38]
    r8 = v2912;

    // 0x1411cf2cc: mov rdi, qword ptr [rbp - 0x18]
    rdi = v2960;

    // 0x1411cf2d4: add rbx, rdx
    rbx = v4346;

    // 0x1411cf308: add r9, rcx
    r9 = v4405;

    // 0x1411cf318: mov rax, qword ptr [rbp - 0x10]
    rax = v3005;

    // 0x1411cf31c: sub rax, r14
    rax = t13;

    // 0x1411cf329: add r13, rax
    r13 = t14;

    // 0x1411cf336: imul rdi, qword ptr [rbp - 0xa0]
    rdi = t15;

    // 0x1411cf348: mov r15, rdi
    r15 = v4456;

    // 0x1411cf34b: xor r15, r12
    r15 = t16;

    // 0x1411cf34e: imul r15, r12
    r15 = t17;

    // 0x1411cf352: mov rcx, r15
    rcx = v4471;

    // 0x1411cf355: shr rcx, 0x3c
    rcx = t18;

    // 0x1411cf359: mov r8, r15
    r8 = v4471;

    // 0x1411cf35c: shr r8, 0x20
    r8 = t19;

    // 0x1411cf360: shr r8, cl
    r8 = t20;

    // 0x1411cf36d: mov rdx, rdi
    rdx = v4456;

    // 0x1411cf370: xor rdx, r10
    rdx = t21;

    // 0x1411cf373: imul rdx, r10
    rdx = t22;

    // 0x1411cf377: mov rcx, rdx
    rcx = v4511;

    // 0x1411cf37a: shr rcx, 0x3c
    rcx = t23;

    // 0x1411cf37e: mov rax, rdx
    rax = v4511;

    // 0x1411cf381: shr rax, 0x20
    rax = t24;

    // 0x1411cf385: shr rax, cl
    rax = t25;

    // 0x1411cf388: xor r8, r15
    r8 = t26;

    // 0x1411cf38b: imul r8, r12
    r8 = t27;

    // 0x1411cf38f: xor rax, rdx
    rax = t28;

    // 0x1411cf392: imul rax, r10
    rax = t29;

    // 0x1411cf396: mov r12, qword ptr [rbp - 0x20]
    r12 = v2865;

    // 0x1411cf39a: mov rdx, qword ptr [rbp - 8]
    rdx = v4284;

    // 0x1411cf39e: imul rdx, r12
    rdx = v4564;

    // 0x1411cf3a6: imul rbx, r12
    rbx = v4360;

    // 0x1411cf3ae: imul r9, r12
    r9 = v4417;

    // 0x1411cf3b6: xor rax, r8
    rax = t30;

    // 0x1411cf3c5: xor r15, rax
    r15 = t31;

    // 0x1411cf3c8: setne cl
    rcx = t32;

    // 0x1411cf3dc: mov rdx, rdi
    rdx = v4456;

    // 0x1411cf3df: mov r9, rdi
    r9 = v4456;

    // 0x1411cf3e2: xor rdx, rax
    rdx = t33;

    // 0x1411cf3e5: imul rdx, rax
    rdx = t34;

    // 0x1411cf3e9: mov rcx, rdx
    rcx = v4660;

    // 0x1411cf3ec: shr rcx, 0x3c
    rcx = t35;

    // 0x1411cf3f0: mov rdi, rdx
    rdi = v4660;

    // 0x1411cf3f3: shr rdi, 0x20
    rdi = t36;

    // 0x1411cf3f7: shr rdi, cl
    rdi = t37;

    // 0x1411cf402: xor rdi, rdx
    rdi = t38;

    // 0x1411cf405: imul rdi, rax
    rdi = t39;

    // 0x1411cf409: xor rdi, r8
    rdi = t40;

    // 0x1411cf418: xor rcx, rdi
    rcx = t41;

    // 0x1411cf41b: setne al
    rax = t42;

    // 0x1411cf427: or rcx, r15
    rcx = t43;

    // 0x1411cf42a: sete al
    rax = t44;

    // 0x1411cf437: mov rsi, r9
    rsi = v4651;

    // 0x1411cf43e: xor rsi, rdx
    rsi = t45;

    // 0x1411cf441: imul rsi, rdx
    rsi = t46;

    // 0x1411cf445: mov rcx, rsi
    rcx = v4787;

    // 0x1411cf448: shr rcx, 0x3c
    rcx = t47;

    // 0x1411cf44c: mov rdi, rsi
    rdi = v4787;

    // 0x1411cf44f: shr rdi, 0x20
    rdi = t48;

    // 0x1411cf453: shr rdi, cl
    rdi = t49;

    // 0x1411cf456: xor rdi, rsi
    rdi = t50;

    // 0x1411cf459: imul rdi, rdx
    rdi = t51;

    // 0x1411cf45d: xor rdi, r8
    rdi = t52;

    // 0x1411cf46f: setne dl
    rdx = t53;

    // 0x1411cf47e: sete bl
    rbx = t54;

    // 0x1411cf481: and ebx, eax
    rbx = t55;

    // 0x1411cf48d: mov r10, qword ptr [rbp - 0x78]
    r10 = v2818;

    // 0x1411cf494: mov rsi, qword ptr [rbp - 0x10]
    rsi = v3005;

    // 0x1411cf498: sub rsi, rax
    rsi = t56;

    // 0x1411cf4a5: add rcx, rsi
    rcx = t57;

    // 0x1411cf4a8: mov r11, qword ptr [rbp - 0x18]
    r11 = v2960;

    // 0x1411cf4b3: add rax, rcx
    rax = v4913;

    // 0x1411cf4b6: imul r13, rbx
    r13 = t58;

    // 0x1411cf4ba: sub rax, r13
    rax = t59;

    // 0x1411cf4c7: add rcx, rax
    rcx = t60;

    // 0x1411cf4ca: add r14, qword ptr [rbp - 0x30]
    r14 = t61;

    // 0x1411cf4ce: add r14, r13
    r14 = t62;

    // 0x1411cf4d1: imul rcx, r12
    rcx = v4943;

    // 0x1411cf4d5: add r14, rcx
    r14 = t63;

    // 0x1411cf4e6: mov r14, r10
    r14 = v4878;

    // 0x1411cf4f3: mov r15, qword ptr [rbp - 0x68]
    r15 = v3218;

    // 0x1411cf4fa: mov rcx, rax
    rcx = v5005;

    // 0x1411cf4fd: mov r10, rax
    r10 = v5005;

    // 0x1411cf534: add rcx, rsi
    rcx = v5066;

    // 0x1411cf537: imul rax, rbx
    rax = t64;

    // 0x1411cf53f: sub rcx, rax
    rcx = t65;

    // 0x1411cf54c: add rsi, rcx
    rsi = t66;

    // 0x1411cf552: add rdx, rax
    rdx = t67;

    // 0x1411cf555: imul rsi, r12
    rsi = v5107;

    // 0x1411cf559: add rdx, rsi
    rdx = t68;

    // 0x1411cf59a: imul rsi, r12
    rsi = v5171;

    // 0x1411cf5a8: mov rdi, r9
    rdi = v4651;

    // 0x1411cf5ab: xor rdi, rax
    rdi = t69;

    // 0x1411cf5ae: imul rdi, rax
    rdi = t70;

    // 0x1411cf5b2: mov rcx, rdi
    rcx = v5212;

    // 0x1411cf5b5: shr rcx, 0x3c
    rcx = t71;

    // 0x1411cf5b9: mov r10, rdi
    r10 = v5212;

    // 0x1411cf5bc: shr r10, 0x20
    r10 = t72;

    // 0x1411cf5c0: shr r10, cl
    r10 = t73;

    // 0x1411cf5c6: xor r10, rdi
    r10 = t74;

    // 0x1411cf5c9: imul r10, rax
    r10 = t75;

    // 0x1411cf5cd: xor r10, r8
    r10 = t76;

    // 0x1411cf5de: mov r15, qword ptr [rbp - 0x90]
    r15 = v3205;

    // 0x1411cf5e5: mov r8, r15
    r8 = v5280;

    // 0x1411cf5e8: xor r8, rsi
    r8 = t77;

    // 0x1411cf5eb: imul r8, rsi
    r8 = t78;

    // 0x1411cf5ef: mov rcx, r8
    rcx = v5291;

    // 0x1411cf5f2: shr rcx, 0x3c
    rcx = t79;

    // 0x1411cf5f6: mov rax, r8
    rax = v5291;

    // 0x1411cf5f9: shr rax, 0x20
    rax = t80;

    // 0x1411cf5fd: shr rax, cl
    rax = t81;

    // 0x1411cf60a: mov r9, r15
    r9 = v5280;

    // 0x1411cf60d: xor r9, rdi
    r9 = t82;

    // 0x1411cf610: imul r9, rdi
    r9 = t83;

    // 0x1411cf614: mov rcx, r9
    rcx = v5331;

    // 0x1411cf617: shr rcx, 0x3c
    rcx = t84;

    // 0x1411cf61b: mov r13, r9
    r13 = v5331;

    // 0x1411cf61e: shr r13, 0x20
    r13 = t85;

    // 0x1411cf622: shr r13, cl
    r13 = t86;

    // 0x1411cf625: xor rax, r8
    rax = t87;

    // 0x1411cf628: imul rax, rsi
    rax = t88;

    // 0x1411cf62c: xor r13, r9
    r13 = t89;

    // 0x1411cf62f: imul r13, rdi
    r13 = t90;

    // 0x1411cf633: xor r13, rax
    r13 = t91;

    // 0x1411cf640: xor r8, r13
    r8 = t92;

    // 0x1411cf64d: mov rdi, r15
    rdi = v5280;

    // 0x1411cf650: mov r12, r15
    r12 = v5280;

    // 0x1411cf653: xor rdi, rsi
    rdi = t93;

    // 0x1411cf656: imul rdi, rsi
    rdi = t94;

    // 0x1411cf65a: mov rcx, rdi
    rcx = v5411;

    // 0x1411cf65d: shr rcx, 0x3c
    rcx = t95;

    // 0x1411cf661: mov r9, rdi
    r9 = v5411;

    // 0x1411cf664: shr r9, 0x20
    r9 = t96;

    // 0x1411cf668: shr r9, cl
    r9 = t97;

    // 0x1411cf66b: xor r9, rdi
    r9 = t98;

    // 0x1411cf66e: imul r9, rsi
    r9 = t99;

    // 0x1411cf672: xor r9, rax
    r9 = t100;

    // 0x1411cf67f: xor rcx, r9
    rcx = t101;

    // 0x1411cf68c: add rsi, r10
    rsi = t102;

    // 0x1411cf68f: imul rsi, rbx
    rsi = t103;

    // 0x1411cf696: or rcx, r8
    rcx = t104;

    // 0x1411cf69d: mov rdi, qword ptr [rbp - 8]
    rdi = v4566;

    // 0x1411cf6a1: mov rdi, qword ptr [rdi + rcx]
    rdi = v4273;

    // 0x1411cf6ac: mov rdi, qword ptr [rbp - 0x50]
    rdi = v4581;

    // 0x1411cf6b4: mov rdi, qword ptr [rbp - 0x58]
    rdi = v4596;

    // 0x1411cf6ca: mov rdi, qword ptr [rbp - 0x10]
    rdi = v4971;

    // 0x1411cf6d9: sete r13b
    r13 = t105;

    // 0x1411cf6e7: mov r9, r12
    r9 = v5402;

    // 0x1411cf6ea: xor r9, rdi
    r9 = t106;

    // 0x1411cf6ed: imul r9, rdi
    r9 = t107;

    // 0x1411cf6f1: mov rcx, r9
    rcx = v5561;

    // 0x1411cf6f4: shr rcx, 0x3c
    rcx = t108;

    // 0x1411cf6f8: mov r10, r9
    r10 = v5561;

    // 0x1411cf6fb: shr r10, 0x20
    r10 = t109;

    // 0x1411cf6ff: shr r10, cl
    r10 = t110;

    // 0x1411cf710: xor r10, r9
    r10 = t111;

    // 0x1411cf713: imul r10, rdi
    r10 = t112;

    // 0x1411cf717: xor r10, rax
    r10 = t113;

    // 0x1411cf729: sete dl
    rdx = t114;

    // 0x1411cf72c: mov r8, rdx
    r8 = v5638;

    // 0x1411cf739: mov r9, r12
    r9 = v5402;

    // 0x1411cf73c: xor r9, rdx
    r9 = t115;

    // 0x1411cf73f: imul r9, rdx
    r9 = t116;

    // 0x1411cf743: mov rcx, r9
    rcx = v5653;

    // 0x1411cf746: shr rcx, 0x3c
    rcx = t117;

    // 0x1411cf74a: mov rdi, r9
    rdi = v5653;

    // 0x1411cf74d: shr rdi, 0x20
    rdi = t118;

    // 0x1411cf751: shr rdi, cl
    rdi = t119;

    // 0x1411cf754: and r8d, r13d
    r8 = t120;

    // 0x1411cf75b: xor rdi, r9
    rdi = t121;

    // 0x1411cf75e: imul rdi, rdx
    rdi = t122;

    // 0x1411cf762: xor rdi, rax
    rdi = t123;

    // 0x1411cf769: mov rcx, rdi
    rcx = v5712;

    // 0x1411cf76c: sub rcx, rsi
    rcx = t124;

    // 0x1411cf779: add rax, rcx
    rax = t125;

    // 0x1411cf786: mov rdi, qword ptr [rbp - 0x48]
    rdi = v3179;

    // 0x1411cf78a: mov r10, rdi
    r10 = v5752;

    // 0x1411cf794: mov rcx, r10
    rcx = v5763;

    // 0x1411cf79b: mov rdx, r10
    rdx = v5763;

    // 0x1411cf7a5: imul rax, r8
    rax = t126;

    // 0x1411cf7a9: add rax, rsi
    rax = t127;

    // 0x1411cf7bd: mov r10, rdi
    r10 = v5752;

    // 0x1411cf7c7: mov rcx, r10
    rcx = v5826;

    // 0x1411cf7ce: mov rsi, r10
    rsi = v5826;

    // 0x1411cf7ec: mov r10, rdi
    r10 = v5752;

    // 0x1411cf7f6: mov rcx, r10
    rcx = v5884;

    // 0x1411cf7fd: mov rbx, r10
    rbx = v5884;

    // 0x1411cf838: mov r9, rdi
    r9 = v5752;

    // 0x1411cf842: mov rcx, r9
    rcx = v5967;

    // 0x1411cf849: mov r10, r9
    r10 = v5967;

    // 0x1411cf86a: mov r12, r14
    r12 = v4992;

    // 0x1411cf870: mov r14, qword ptr [rbp - 0x20]
    r14 = v2865;

    // 0x1411cf885: mov rbx, r10
    rbx = v6047;

    // 0x1411cf888: sub rbx, rax
    rbx = t128;

    // 0x1411cf88b: imul rbx, rsi
    rbx = v6051;

    // 0x1411cf8a3: mov rsi, rdi
    rsi = v5752;

    // 0x1411cf8ad: mov rcx, rsi
    rcx = v6090;

    // 0x1411cf8b4: mov rdi, rsi
    rdi = v6090;

    // 0x1411cf8bb: shr rdi, cl
    rdi = v6105;

    // 0x1411cf8cc: mov rcx, rdi
    rcx = v6130;

    // 0x1411cf8cf: sub rcx, rax
    rcx = t129;

    // 0x1411cf8d2: sub rcx, rbx
    rcx = t130;

    // 0x1411cf8df: add rdx, rcx
    rdx = t131;

    // 0x1411cf8ec: mov rsi, qword ptr [rbp - 0xd0]
    rsi = v3383;

    // 0x1411cf8f3: xor rsi, r9
    rsi = v6176;

    // 0x1411cf8fa: mov rcx, rsi
    rcx = v6187;

    // 0x1411cf901: mov r13, rsi
    r13 = v6187;

    // 0x1411cf91d: mov rdi, r8
    rdi = v6234;

    // 0x1411cf920: sub r13, rax
    r13 = t132;

    // 0x1411cf923: sub r13, rbx
    r13 = t133;

    // 0x1411cf926: lea rcx, [rbx + rdx]
    rcx = v6059;

    // 0x1411cf92a: sub r13, rdx
    r13 = v6255;

    // 0x1411cf92d: mov rsi, qword ptr [rbp - 0x40]
    rsi = v4147;

    // 0x1411cf938: lea rdx, [rcx + rax]
    rdx = t134;

    // 0x1411cf93c: sub r10, rdx
    r10 = t135;

    // 0x1411cf93f: imul r10, rsi
    r10 = v6295;

    // 0x1411cf943: sub r13, r10
    r13 = t136;

    // 0x1411cf950: add r9, r13
    r9 = t137;

    // 0x1411cf953: mov r8, qword ptr [rbp - 0x28]
    r8 = v3701;

    // 0x1411cf95e: imul r9, r8
    r9 = v6317;

    // 0x1411cf966: add rdx, r10
    rdx = t138;

    // 0x1411cf969: add rdx, r9
    rdx = t139;

    // 0x1411cf976: sub rbx, rdx
    rbx = t140;

    // 0x1411cf979: add rax, qword ptr [rbp - 0xa8]
    rax = t141;

    // 0x1411cf980: add rax, rcx
    rax = t142;

    // 0x1411cf983: add rax, r10
    rax = t143;

    // 0x1411cf986: add rax, r9
    rax = t144;

    // 0x1411cf993: add rcx, rax
    rcx = t145;

    // 0x1411cf99e: mov r9, rax
    r9 = v6424;

    // 0x1411cf9a1: add rcx, rbx
    rcx = v6416;

    // 0x1411cf9a4: mov r13, rcx
    r13 = v6432;

    // 0x1411cf9b5: mov rsi, qword ptr [rbp - 0x110]
    rsi = v3153;

    // 0x1411cf9bc: imul rdx, rsi
    rdx = t146;

    // 0x1411cf9c0: mov r11, qword ptr [rbp - 0xc0]
    r11 = v5535;

    // 0x1411cf9c7: sub rdx, r11
    rdx = v6457;

    // 0x1411cf9ca: imul rdx, qword ptr [rbp - 0x38]
    rdx = t147;

    // 0x1411cf9cf: add rdx, r11
    rdx = v6471;

    // 0x1411cf9d2: sub rsi, rdx
    rsi = t148;

    // 0x1411cf9d5: mov rax, rsi
    rax = v6483;

    // 0x1411cf9d8: imul rax, qword ptr [rbp - 8]
    rax = t149;

    // 0x1411cf9dd: mov r14, r12
    r14 = v6023;

    // 0x1411cf9e9: mov r10, r15
    r10 = v5514;

    // 0x1411cf9ef: sub r10, rdx
    r10 = t150;

    // 0x1411cf9f2: add rdx, rax
    rdx = t151;

    // 0x1411cf9f5: sub r10, rax
    r10 = t152;

    // 0x1411cf9f8: sub rsi, rax
    rsi = t153;

    // 0x1411cf9fb: mov rax, r10
    rax = v6541;

    // 0x1411cf9fe: imul rax, qword ptr [rbp - 0x30]
    rax = v6557;

    // 0x1411cfa03: add rdx, rax
    rdx = t154;

    // 0x1411cfa06: sub rsi, rax
    rsi = t155;

    // 0x1411cfa09: sub r10, rax
    r10 = t156;

    // 0x1411cfa0c: mov rax, rsi
    rax = v6571;

    // 0x1411cfa17: add rdx, rax
    rdx = v6563;

    // 0x1411cfa1a: sub r10, rax
    r10 = v6579;

    // 0x1411cfa1d: sub rsi, rax
    rsi = v6571;

    // 0x1411cfa20: mov rax, r8
    rax = v6327;

    // 0x1411cfa23: mov r8, qword ptr [rbp - 0x40]
    r8 = v6275;

    // 0x1411cfa27: or rax, r8
    rax = v6628;

    // 0x1411cfa2e: imul r10, rax
    r10 = v6612;

    // 0x1411cfa32: add rdx, r10
    rdx = t157;

    // 0x1411cfa35: mov rax, rsi
    rax = v6620;

    // 0x1411cfa38: sub rax, r10
    rax = t158;

    // 0x1411cfa3f: mov r12, r9
    r12 = v6430;

    // 0x1411cfa42: add rax, rdx
    rax = v6654;

    // 0x1411cfa45: mov rdx, rax
    rdx = v6678;

    // 0x1411cfa4d: mov rsi, qword ptr [rbp - 0x120]
    rsi = v3166;

    // 0x1411cfa54: sub rsi, r11
    rsi = v6692;

    // 0x1411cfa65: or rbx, rdi
    rbx = v6245;

    // 0x1411cfa6a: mov rdi, qword ptr [rbp - 0xf0]
    rdi = v4118;

    // 0x1411cfa71: or rdi, qword ptr [rbp - 0xf8]
    rdi = v4040;

    // 0x1411cfa7b: mov rdi, qword ptr [rbp - 0x100]
    rdi = v3679;

    // 0x1411cfa82: or rdi, qword ptr [rbp - 0x108]
    rdi = v3585;

    // 0x1411cfa95: or rdi, qword ptr [rbp - 0x118]
    rdi = v3534;

    // 0x1411cfa9c: mov rdi, qword ptr [rbp - 0x98]
    rdi = v2673;

    // 0x1411cfaaa: setne dl
    rdx = t159;

    // 0x1411cfab9: or r10, r12
    r10 = v6676;

    // 0x1411cfabc: mov r13, r12
    r13 = v6676;

    // 0x1411cfabf: mov rax, rsi
    rax = v6694;

    // 0x1411cfac6: add rax, r11
    rax = v6461;

    // 0x1411cfad3: mov rsi, r14
    rsi = v6497;

    // 0x1411cfade: mov r14, qword ptr [rbp - 0x128]
    r14 = v3192;

    // 0x1411cfae5: movzx eax, r14b
    rax = t160;

    // 0x1411cfae9: sub edx, eax
    rdx = t161;

    // 0x1411cfaeb: add edx, 0x12d6d135
    rdx = t162;

    // 0x1411cfaf4: add edx, eax
    rdx = t160;

    // 0x1411cfb03: sub r14, rax
    r14 = t163;

    // 0x1411cfb10: add r14, r9
    r14 = t164;

    // 0x1411cfb13: mov r12, rbx
    r12 = v6720;

    // 0x1411cfb1a: add rax, r12
    rax = v6918;

    // 0x1411cfb1d: sub rdx, rax
    rdx = t165;

    // 0x1411cfb20: add rdx, r9
    rdx = t166;

    // 0x1411cfb23: sub r14, r12
    r14 = v6935;

    // 0x1411cfb26: imul rdx, r8
    rdx = v6965;

    // 0x1411cfb2a: sub r14, rdx
    r14 = t167;

    // 0x1411cfb2d: add rdx, rax
    rdx = t168;

    // 0x1411cfb3a: add rax, rdx
    rax = t169;

    // 0x1411cfb3d: mov rcx, qword ptr [rbp - 0x28]
    rcx = v6327;

    // 0x1411cfb45: or rcx, r13
    rcx = v7011;

    // 0x1411cfb4c: imul r14, rcx
    r14 = v6985;

    // 0x1411cfb50: add rax, r14
    rax = t170;

    // 0x1411cfb57: mov rcx, qword ptr [rbp - 0x90]
    rcx = v3205;

    // 0x1411cfb5e: mov rax, qword ptr [rbp - 0xc8]
    rax = v5499;

    // 0x1411cfb65: sub rcx, rax
    rcx = v7065;

    // 0x1411cfb6c: mov rdx, qword ptr [rbp - 0x130]
    rdx = v3305;

    // 0x1411cfb73: sub rdx, rax
    rdx = v7081;

    // 0x1411cfb76: add rax, rbx
    rax = v7077;

    // 0x1411cfb79: sub rdx, rbx
    rdx = v7083;

    // 0x1411cfb7c: sub rcx, rbx
    rcx = v7069;

    // 0x1411cfb7f: mov r14, qword ptr [rbp - 0x18]
    r14 = v6632;

    // 0x1411cfb87: add rax, rdx
    rax = v7117;

    // 0x1411cfb8a: sub rcx, rdx
    rcx = v7107;

    // 0x1411cfb91: add rcx, rax
    rcx = v7121;

    // 0x1411cfb9b: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v4851;

    // 0x1411cfba2: or rcx, qword ptr [rbp - 0xe8]
    rcx = t171;

    // 0x1411cfba9: mov rax, qword ptr [rbp - 0xe0]
    rax = v4736;

    // 0x1411cfbb0: or rax, qword ptr [rbp - 8]
    rax = t172;

    // 0x1411cfbb4: or rcx, rax
    rcx = t173;

    // 0x1411cfbc4: mov r9, qword ptr [rbp - 0x138]
    r9 = v3231;

    // 0x1411cfbcb: imul rax, r9
    rax = t174;

    // 0x1411cfbcf: imul rcx, r9
    rcx = t175;

    // 0x1411cfbdd: mov rdx, rcx
    rdx = v7200;

    // 0x1411cfbe0: mov r13, rcx
    r13 = v7200;

    // 0x1411cfbe3: imul rdx, r11
    rdx = t176;

    // 0x1411cfbe7: add rdx, rax
    rdx = t177;

    // 0x1411cfbee: imul r12, r9
    r12 = t178;

    // 0x1411cfbf2: mov r8, r15
    r8 = v5514;

    // 0x1411cfc11: and rcx, rdi
    rcx = v7250;

    // 0x1411cfc33: imul r13, rcx
    r13 = t179;

    // 0x1411cfc37: add r15, r12
    r15 = v7224;

    // 0x1411cfc3e: add r15, rax
    r15 = v7321;

    // 0x1411cfc41: mov rcx, r9
    rcx = v7194;

    // 0x1411cfc44: imul rcx, r11
    rcx = t180;

    // 0x1411cfc48: add r15, r13
    r15 = t181;

    // 0x1411cfc4b: add rcx, r13
    rcx = t182;

    // 0x1411cfc4e: mov rax, r15
    rax = v7350;

    // 0x1411cfc51: mov r9, qword ptr [rbp - 0x30]
    r9 = v6029;

    // 0x1411cfc55: imul rax, r9
    rax = v7366;

    // 0x1411cfc59: add rdx, rax
    rdx = t183;

    // 0x1411cfc5c: sub rcx, rax
    rcx = t184;

    // 0x1411cfc5f: sub r15, rax
    r15 = t185;

    // 0x1411cfc62: mov rax, rcx
    rax = v7382;

    // 0x1411cfc6a: add rdx, rax
    rdx = v7374;

    // 0x1411cfc6d: sub r15, rax
    r15 = v7390;

    // 0x1411cfc70: sub rcx, rax
    rcx = v7382;

    // 0x1411cfc73: imul r15, r14
    r15 = v7412;

    // 0x1411cfc77: add rdx, r15
    rdx = t186;

    // 0x1411cfc7a: sub rcx, r15
    rcx = t187;

    // 0x1411cfc82: add rcx, rdx
    rcx = v7432;

    // 0x1411cfc85: mov rsi, qword ptr [rbp - 0x98]
    rsi = v2673;

    // 0x1411cfc9d: mov r8, qword ptr [rbp - 0x78]
    r8 = v2818;

    // 0x1411cfca4: mov rdx, qword ptr [rbp - 0x148]
    rdx = v2805;

    // 0x1411cfccc: add rdx, rcx
    rdx = v7510;

    // 0x1411cfcd6: mov rdx, rsi
    rdx = v7460;

    // 0x1411cfce6: mov rax, qword ptr [rbp - 0x140]
    rax = v3257;

    // 0x1411cfced: sub rax, rdi
    rax = t188;

    // 0x1411cfcfa: mov r12, qword ptr [rbp - 0x38]
    r12 = v4869;

    // 0x1411cfcfe: imul r10, r12
    r10 = t189;

    // 0x1411cfd0c: imul r8, r12
    r8 = t190;

    // 0x1411cfd10: mov r14, qword ptr [rbp - 8]
    r14 = v5683;

    // 0x1411cfd14: or r12, r14
    r12 = t191;

    // 0x1411cfd21: lea rcx, [rax + rbx]
    rcx = t192;

    // 0x1411cfd25: imul r12, rcx
    r12 = t193;

    // 0x1411cfd29: mov rsi, qword ptr [rbp - 0x50]
    rsi = v5518;

    // 0x1411cfd30: sub rsi, r12
    rsi = t194;

    // 0x1411cfd33: add rsi, rbx
    rsi = t195;

    // 0x1411cfd36: mov rcx, rsi
    rcx = v7607;

    // 0x1411cfd39: mov r11, rsi
    r11 = v7607;

    // 0x1411cfd3c: mov rsi, r9
    rsi = v7368;

    // 0x1411cfd3f: imul rcx, r9
    rcx = v7615;

    // 0x1411cfd4d: add rbx, r8
    rbx = t196;

    // 0x1411cfd50: imul rbx, r14
    rbx = t197;

    // 0x1411cfd54: sub r8, rbx
    r8 = t198;

    // 0x1411cfd61: lea r13, [r8 + r14]
    r13 = t199;

    // 0x1411cfd65: imul r13, r9
    r13 = v7649;

    // 0x1411cfd69: mov r15, qword ptr [rbp - 0x10]
    r15 = v6245;

    // 0x1411cfd6d: or rsi, r15
    rsi = v7619;

    // 0x1411cfd74: or rsi, qword ptr [rbp - 0x40]
    rsi = v7664;

    // 0x1411cfd82: imul r9, qword ptr [rbp - 0xa0]
    r9 = t200;

    // 0x1411cfd8a: imul r9, rsi
    r9 = v7680;

    // 0x1411cfd8e: add r9, qword ptr [rbp - 0x70]
    r9 = t201;

    // 0x1411cfd99: mov rsi, rax
    rsi = v7550;

    // 0x1411cfd9c: sub rsi, r12
    rsi = t202;

    // 0x1411cfd9f: sub rsi, rcx
    rsi = t203;

    // 0x1411cfdac: add rsi, rax
    rsi = t204;

    // 0x1411cfdaf: add r12, rdi
    r12 = t205;

    // 0x1411cfdb2: sub r11, rcx
    r11 = t206;

    // 0x1411cfdb5: add r12, rcx
    r12 = t207;

    // 0x1411cfdb8: mov rax, rsi
    rax = v7727;

    // 0x1411cfdbf: sub r11, rax
    r11 = v7743;

    // 0x1411cfdc2: sub rsi, rax
    rsi = v7727;

    // 0x1411cfdc5: add r12, rax
    r12 = v7751;

    // 0x1411cfdc8: imul r11, qword ptr [rbp - 0x18]
    r11 = v7765;

    // 0x1411cfdcd: sub rsi, r11
    rsi = t208;

    // 0x1411cfdd0: add r12, r11
    r12 = t209;

    // 0x1411cfddd: add rax, r12
    rax = t210;

    // 0x1411cfde0: mov r11, qword ptr [rbp - 0x20]
    r11 = v6833;

    // 0x1411cfde8: add rax, rsi
    rax = v7811;

    // 0x1411cfdeb: mov r12, rdx
    r12 = v7537;

    // 0x1411cfdf5: mov r9, qword ptr [rbp - 0xa8]
    r9 = v3140;

    // 0x1411cfdfc: mov rax, r9
    rax = v7846;

    // 0x1411cfe02: mov rcx, rax
    rcx = v7850;

    // 0x1411cfe05: mov rdi, qword ptr [rbp - 0x68]
    rdi = v5260;

    // 0x1411cfe09: sub rcx, rdi
    rcx = t211;

    // 0x1411cfe16: add rdx, rcx
    rdx = t212;

    // 0x1411cfe19: imul rdx, qword ptr [rbp - 8]
    rdx = t213;

    // 0x1411cfe1e: sub rcx, rdx
    rcx = t214;

    // 0x1411cfe2b: add rsi, rcx
    rsi = t215;

    // 0x1411cfe2e: add rdx, rdi
    rdx = t216;

    // 0x1411cfe35: add rdx, rsi
    rdx = v7902;

    // 0x1411cfe42: sub rcx, rdx
    rcx = t217;

    // 0x1411cfe45: add rdx, r9
    rdx = t218;

    // 0x1411cfe52: add rsi, rdx
    rsi = t219;

    // 0x1411cfe59: add rsi, rcx
    rsi = v7942;

    // 0x1411cfe7c: add rdx, rcx
    rdx = v7979;

    // 0x1411cfe87: mov rdx, qword ptr [rbp - 0x58]
    rdx = v5712;

    // 0x1411cfe8b: sub rax, rdx
    rax = t220;

    // 0x1411cfe98: add rcx, rax
    rcx = t221;

    // 0x1411cfe9b: add rdx, r9
    rdx = t222;

    // 0x1411cfea8: add rax, rdx
    rax = t223;

    // 0x1411cfeaf: add rax, rcx
    rax = v8030;

    // 0x1411cfed3: sub r8, r13
    r8 = t224;

    // 0x1411cfee0: add rax, r8
    rax = t225;

    // 0x1411cfee7: sub r8, rax
    r8 = v8090;

    // 0x1411cfeea: add r14, r8
    r14 = t226;

    // 0x1411cfeed: imul r14, qword ptr [rbp - 0x18]
    r14 = v8120;

    // 0x1411cfef2: sub r8, r14
    r8 = t227;

    // 0x1411cfeff: add rcx, r8
    rcx = t228;

    // 0x1411cff06: add r10, qword ptr [rbp - 0xb0]
    r10 = t229;

    // 0x1411cff0d: add r10, rbx
    r10 = t230;

    // 0x1411cff10: add r10, r13
    r10 = t231;

    // 0x1411cff13: add r10, rax
    r10 = v8170;

    // 0x1411cff16: add r10, r14
    r10 = t232;

    // 0x1411cff19: add r10, rcx
    r10 = v8186;

    // 0x1411cff26: add rax, r10
    rax = t233;

    // 0x1411cff29: add rax, qword ptr [rbp - 0x60]
    rax = t234;

    // 0x1411cff34: pop rbp
    rbp = v2057;

    // 0x14044babd: mov rsp, r12
    rsp = v7833;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6686;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6841;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v7046;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v7141;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v7452;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7518;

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
    rbx = v7688;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7825;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v8252;

    // 0x14014ff7b: mov rax, rcx
    rax = v8246;

    // 0x14014ff88: mov r10, rsi
    r10 = v8380;

    // 0x14014ff8b: imul r10, r8
    r10 = 0x0;

    // 0x14014ff8f: mov rbx, r10
    rbx = v8388;

    // 0x14014ff96: mov rcx, r10
    rcx = v8388;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v8302;

    // 0x14014ffa3: xor rbx, r10
    rbx = v8410;

    // 0x14014ffaa: xor rbx, rsi
    rbx = v8426;

    // 0x14014ffad: shl rax, 0x30
    rax = t235;

    // 0x14014ffb1: or rax, r9
    rax = t236;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffe8: xor rcx, rsi
    rcx = v8475;

    // 0x14014ffeb: xor rcx, rdx
    rcx = v8477;

    // 0x140150003: sub r9, rdx
    r9 = v8497;

    // 0x140150006: mov rdx, rax
    rdx = v8444;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t237;
    *(uint8_t*)0x7fff001fee4e = t238;
    *(uint8_t*)0x7fff001fee4d = t239;
    *(uint8_t*)0x7fff001fee4c = t240;
    *(uint8_t*)0x7fff001fee4b = t241;
    *(uint8_t*)0x7fff001fee4a = t242;
    *(uint8_t*)0x7fff001fee49 = t243;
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
    *(uint8_t*)0x7fff001fee77 = t244;
    *(uint8_t*)0x7fff001fee76 = t245;
    *(uint8_t*)0x7fff001fee75 = t246;
    *(uint8_t*)0x7fff001fee74 = t247;
    *(uint8_t*)0x7fff001fee73 = t248;
    *(uint8_t*)0x7fff001fee72 = t249;
    *(uint8_t*)0x7fff001fee71 = t250;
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
    *(uint8_t*)0x7fff001fee97 = t251;
    *(uint8_t*)0x7fff001fee96 = t252;
    *(uint8_t*)0x7fff001fee95 = t253;
    *(uint8_t*)0x7fff001fee94 = t254;
    *(uint8_t*)0x7fff001fee93 = t255;
    *(uint8_t*)0x7fff001fee92 = t256;
    *(uint8_t*)0x7fff001fee91 = t257;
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
    *(uint8_t*)0x7fff001feecf = t258;
    *(uint8_t*)0x7fff001feece = t259;
    *(uint8_t*)0x7fff001feecd = t260;
    *(uint8_t*)0x7fff001feecc = t261;
    *(uint8_t*)0x7fff001feecb = t262;
    *(uint8_t*)0x7fff001feeca = t263;
    *(uint8_t*)0x7fff001feec9 = t264;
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
    *(uint8_t*)0x7fff001fee27 = t265;
    *(uint8_t*)0x7fff001fee26 = t266;
    *(uint8_t*)0x7fff001fee25 = t267;
    *(uint8_t*)0x7fff001fee24 = t268;
    *(uint8_t*)0x7fff001fee23 = t269;
    *(uint8_t*)0x7fff001fee22 = t270;
    *(uint8_t*)0x7fff001fee21 = t271;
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
    *(uint8_t*)0x7fff001fef2f = t272;
    *(uint8_t*)0x7fff001fef2e = t273;
    *(uint8_t*)0x7fff001fef2d = t274;
    *(uint8_t*)0x7fff001fef2c = t275;
    *(uint8_t*)0x7fff001fef2b = t276;
    *(uint8_t*)0x7fff001fef2a = t277;
    *(uint8_t*)0x7fff001fef29 = t278;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t279;
    *(uint8_t*)0x7fff001fef3e = t280;
    *(uint8_t*)0x7fff001fef3d = t281;
    *(uint8_t*)0x7fff001fef3c = t282;
    *(uint8_t*)0x7fff001fef3b = t283;
    *(uint8_t*)0x7fff001fef3a = t284;
    *(uint8_t*)0x7fff001fef39 = t285;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t286;
    *(uint8_t*)0x7fff001fef46 = t287;
    *(uint8_t*)0x7fff001fef45 = t288;
    *(uint8_t*)0x7fff001fef44 = t289;
    *(uint8_t*)0x7fff001fef43 = t290;
    *(uint8_t*)0x7fff001fef42 = t291;
    *(uint8_t*)0x7fff001fef41 = t292;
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
    *(uint8_t*)0x7fff001fef67 = t293;
    *(uint8_t*)0x7fff001fef66 = t294;
    *(uint8_t*)0x7fff001fef65 = t295;
    *(uint8_t*)0x7fff001fef64 = t296;
    *(uint8_t*)0x7fff001fef63 = t297;
    *(uint8_t*)0x7fff001fef62 = t298;
    *(uint8_t*)0x7fff001fef61 = t299;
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
    *(uint8_t*)0x7fff001fef97 = t300;
    *(uint8_t*)0x7fff001fef96 = t301;
    *(uint8_t*)0x7fff001fef95 = t302;
    *(uint8_t*)0x7fff001fef94 = t303;
    *(uint8_t*)0x7fff001fef93 = t304;
    *(uint8_t*)0x7fff001fef92 = t305;
    *(uint8_t*)0x7fff001fef91 = t306;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t307;
    *(uint8_t*)0x7fff001fef9e = t308;
    *(uint8_t*)0x7fff001fef9d = t309;
    *(uint8_t*)0x7fff001fef9c = t310;
    *(uint8_t*)0x7fff001fef9b = t311;
    *(uint8_t*)0x7fff001fef9a = t312;
    *(uint8_t*)0x7fff001fef99 = t313;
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
    *(uint8_t*)0x7fff001fefb7 = t314;
    *(uint8_t*)0x7fff001fefb6 = t315;
    *(uint8_t*)0x7fff001fefb5 = t316;
    *(uint8_t*)0x7fff001fefb4 = t317;
    *(uint8_t*)0x7fff001fefb3 = t318;
    *(uint8_t*)0x7fff001fefb2 = t319;
    *(uint8_t*)0x7fff001fefb1 = t320;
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

    // 0x140394def: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14188b3ab: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14188b3bc: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1411ceda4: push rbp
    *(uint8_t*)0x7fff001fee37 = t293;
    *(uint8_t*)0x7fff001fee36 = t294;
    *(uint8_t*)0x7fff001fee35 = t295;
    *(uint8_t*)0x7fff001fee34 = t296;
    *(uint8_t*)0x7fff001fee33 = t297;
    *(uint8_t*)0x7fff001fee32 = t298;
    *(uint8_t*)0x7fff001fee31 = t299;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1411cedb7: mov qword ptr [rbp - 0xb0], rsi
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x1;
    *(uint8_t*)0x7fff001fed83 = 0x40;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x3d;
    *(uint64_t*)0x7fff001fed80 = v2792;

    // 0x1411cedc6: mov qword ptr [rbp - 0x148], rdi
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v2805;

    // 0x1411cede1: cmp r9, rax
    *(bytes<0>*)<sym> = 0x12c1ea2e85febcdd;

    // 0x1411cede7: mov dword ptr [rbp - 0x88], ecx
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint8_t*)0x7fff001feda8 = 0x0;
    *(uint32_t*)0x7fff001feda8 = 0x0;

    // 0x1411cedf9: cmp r9, rax
    *(bytes<0>*)<sym> = 0x12c1ea2e85febcde;

    // 0x1411cee39: mov qword ptr [rbp - 0x38], rsi
    *(uint64_t*)0x7fff001fedf8 = v2912;

    // 0x1411cee67: mov qword ptr [rbp - 0x78], r9
    *(uint8_t*)0x7fff001fedbf = 0x6c;
    *(uint8_t*)0x7fff001fedbe = 0xbf;
    *(uint8_t*)0x7fff001fedbd = 0x98;
    *(uint8_t*)0x7fff001fedbc = 0xd3;
    *(uint8_t*)0x7fff001fedbb = 0x4f;
    *(uint8_t*)0x7fff001fedba = 0x8;
    *(uint8_t*)0x7fff001fedb9 = 0xf;
    *(uint64_t*)0x7fff001fedb8 = v2818;

    // 0x1411cee76: mov qword ptr [rbp - 0x30], rsi
    *(uint8_t*)0x7fff001fee07 = t321;
    *(uint8_t*)0x7fff001fee06 = t322;
    *(uint8_t*)0x7fff001fee05 = t323;
    *(uint8_t*)0x7fff001fee04 = t324;
    *(uint8_t*)0x7fff001fee03 = t325;
    *(uint8_t*)0x7fff001fee02 = t326;
    *(uint8_t*)0x7fff001fee01 = t327;
    *(uint64_t*)0x7fff001fee00 = v2992;

    // 0x1411cee80: mov qword ptr [rbp - 0x10], r8
    *(uint8_t*)0x7fff001fee27 = t328;
    *(uint8_t*)0x7fff001fee26 = t329;
    *(uint8_t*)0x7fff001fee25 = t330;
    *(uint8_t*)0x7fff001fee24 = t331;
    *(uint8_t*)0x7fff001fee23 = t332;
    *(uint8_t*)0x7fff001fee22 = t333;
    *(uint8_t*)0x7fff001fee21 = t334;
    *(uint64_t*)0x7fff001fee20 = v3005;

    // 0x1411cee97: mov qword ptr [rbp - 8], r9
    *(uint8_t*)0x7fff001fee2f = t335;
    *(uint8_t*)0x7fff001fee2e = t336;
    *(uint8_t*)0x7fff001fee2d = t337;
    *(uint8_t*)0x7fff001fee2c = t338;
    *(uint8_t*)0x7fff001fee2b = t339;
    *(uint8_t*)0x7fff001fee2a = t340;
    *(uint8_t*)0x7fff001fee29 = t341;
    *(uint64_t*)0x7fff001fee28 = v3036;

    // 0x1411ceeb1: mov qword ptr [rbp - 0x70], rsi
    *(uint8_t*)0x7fff001fedc7 = t342;
    *(uint8_t*)0x7fff001fedc6 = t343;
    *(uint8_t*)0x7fff001fedc5 = t344;
    *(uint8_t*)0x7fff001fedc4 = t345;
    *(uint8_t*)0x7fff001fedc3 = t346;
    *(uint8_t*)0x7fff001fedc2 = t347;
    *(uint8_t*)0x7fff001fedc1 = t348;
    *(uint64_t*)0x7fff001fedc0 = v3077;

    // 0x1411ceed5: mov qword ptr [rbp - 0x20], r10
    *(uint64_t*)0x7fff001fee10 = v2865;

    // 0x1411ceee1: mov qword ptr [rbp - 0xa8], rdx
    *(uint8_t*)0x7fff001fed8f = 0x13;
    *(uint8_t*)0x7fff001fed8e = 0x20;
    *(uint8_t*)0x7fff001fed8d = 0x65;
    *(uint8_t*)0x7fff001fed8c = 0xd2;
    *(uint8_t*)0x7fff001fed8b = 0xf4;
    *(uint8_t*)0x7fff001fed8a = 0x5b;
    *(uint8_t*)0x7fff001fed89 = 0x3a;
    *(uint64_t*)0x7fff001fed88 = v3140;

    // 0x1411ceeed: mov qword ptr [rbp - 0x110], rdx
    *(uint8_t*)0x7fff001fed27 = t349;
    *(uint8_t*)0x7fff001fed26 = t350;
    *(uint8_t*)0x7fff001fed25 = t351;
    *(uint8_t*)0x7fff001fed24 = t352;
    *(uint8_t*)0x7fff001fed23 = t353;
    *(uint8_t*)0x7fff001fed22 = t354;
    *(uint8_t*)0x7fff001fed21 = t355;
    *(uint64_t*)0x7fff001fed20 = v3153;

    // 0x1411ceef9: mov qword ptr [rbp - 0x120], rdx
    *(uint8_t*)0x7fff001fed17 = t356;
    *(uint8_t*)0x7fff001fed16 = t357;
    *(uint8_t*)0x7fff001fed15 = t358;
    *(uint8_t*)0x7fff001fed14 = t359;
    *(uint8_t*)0x7fff001fed13 = t360;
    *(uint8_t*)0x7fff001fed12 = t361;
    *(uint8_t*)0x7fff001fed11 = t362;
    *(uint64_t*)0x7fff001fed10 = v3166;

    // 0x1411cef05: mov qword ptr [rbp - 0x48], rdx
    *(uint64_t*)0x7fff001fede8 = v3179;

    // 0x1411cef0e: mov qword ptr [rbp - 0x128], rdx
    *(uint8_t*)0x7fff001fed0f = t363;
    *(uint8_t*)0x7fff001fed0e = t364;
    *(uint8_t*)0x7fff001fed0d = t365;
    *(uint8_t*)0x7fff001fed0c = t366;
    *(uint8_t*)0x7fff001fed0b = t367;
    *(uint8_t*)0x7fff001fed0a = t368;
    *(uint8_t*)0x7fff001fed09 = t369;
    *(uint64_t*)0x7fff001fed08 = v3192;

    // 0x1411cef1d: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = t370;
    *(uint8_t*)0x7fff001feda6 = t371;
    *(uint8_t*)0x7fff001feda5 = t372;
    *(uint8_t*)0x7fff001feda4 = t373;
    *(uint8_t*)0x7fff001feda3 = t374;
    *(uint8_t*)0x7fff001feda2 = t375;
    *(uint8_t*)0x7fff001feda1 = t376;
    *(uint64_t*)0x7fff001feda0 = v3205;

    // 0x1411cef2c: mov qword ptr [rbp - 0x68], rdx
    *(uint64_t*)0x7fff001fedc8 = v3218;

    // 0x1411cef38: mov qword ptr [rbp - 0x138], rdx
    *(uint8_t*)0x7fff001fecff = t377;
    *(uint8_t*)0x7fff001fecfe = t378;
    *(uint8_t*)0x7fff001fecfd = t379;
    *(uint8_t*)0x7fff001fecfc = t380;
    *(uint8_t*)0x7fff001fecfb = t381;
    *(uint8_t*)0x7fff001fecfa = t382;
    *(uint8_t*)0x7fff001fecf9 = t383;
    *(uint64_t*)0x7fff001fecf8 = v3231;

    // 0x1411cef47: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed97 = t384;
    *(uint8_t*)0x7fff001fed96 = t385;
    *(uint8_t*)0x7fff001fed95 = t386;
    *(uint8_t*)0x7fff001fed94 = t387;
    *(uint8_t*)0x7fff001fed93 = t388;
    *(uint8_t*)0x7fff001fed92 = t389;
    *(uint8_t*)0x7fff001fed91 = t390;
    *(uint64_t*)0x7fff001fed90 = v3244;

    // 0x1411cef56: mov qword ptr [rbp - 0x140], rdx
    *(uint8_t*)0x7fff001fecf7 = t391;
    *(uint8_t*)0x7fff001fecf6 = t392;
    *(uint8_t*)0x7fff001fecf5 = t393;
    *(uint8_t*)0x7fff001fecf4 = t394;
    *(uint8_t*)0x7fff001fecf3 = t395;
    *(uint8_t*)0x7fff001fecf2 = t396;
    *(uint8_t*)0x7fff001fecf1 = t397;
    *(uint64_t*)0x7fff001fecf0 = v3257;

    // 0x1411cef6e: mov qword ptr [rbp - 0x18], rbx
    *(uint64_t*)0x7fff001fee18 = v2960;

    // 0x1411cef7d: mov qword ptr [rbp - 0x130], rsi
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v3305;

    // 0x1411cef95: mov qword ptr [rbp - 0x98], r12
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x7f;
    *(uint8_t*)0x7fff001fed9c = 0xff;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x1f;
    *(uint8_t*)0x7fff001fed99 = 0xee;
    *(uint64_t*)0x7fff001fed98 = v2673;

    // 0x1411cefa3: cmp rdx, rcx
    *(bytes<0>*)<sym> = v3322;

    // 0x1411cf046: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v3534;

    // 0x1411cf057: mov qword ptr [rbp - 0x60], r8
    *(uint64_t*)0x7fff001fedd0 = v3490;

    // 0x1411cf068: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v3585;

    // 0x1411cf0b3: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v3679;

    // 0x1411cf0c7: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v3701;

    // 0x1411cf19c: mov qword ptr [rbp - 0xd0], r12
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v3383;

    // 0x1411cf1ca: mov dword ptr [rbp - 0x84], eax
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint32_t*)0x7fff001fedac = 0x0;

    // 0x1411cf1dd: mov qword ptr [rbp - 0xf8], r8
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v4040;

    // 0x1411cf220: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v4118;

    // 0x1411cf234: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v4147;

    // 0x1411cf271: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1411cf27a: cmp rdi, rdx
    *(bytes<0>*)<sym> = v4213;

    // 0x1411cf290: mov qword ptr [rbp - 8], r14
    *(uint8_t*)0x7fff001fee2f = t398;
    *(uint8_t*)0x7fff001fee2e = t399;
    *(uint8_t*)0x7fff001fee2d = t400;
    *(uint8_t*)0x7fff001fee2c = t401;
    *(uint8_t*)0x7fff001fee2b = t402;
    *(uint8_t*)0x7fff001fee2a = t403;
    *(uint8_t*)0x7fff001fee29 = t404;
    *(uint64_t*)0x7fff001fee28 = v4284;

    // 0x1411cf3a2: mov qword ptr [rbp - 8], rdx
    *(uint8_t*)0x7fff001fee2f = t405;
    *(uint8_t*)0x7fff001fee2e = t406;
    *(uint8_t*)0x7fff001fee2d = t407;
    *(uint8_t*)0x7fff001fee2c = t408;
    *(uint8_t*)0x7fff001fee2b = t409;
    *(uint8_t*)0x7fff001fee2a = t410;
    *(uint8_t*)0x7fff001fee29 = t411;
    *(uint64_t*)0x7fff001fee28 = v4566;

    // 0x1411cf3aa: mov qword ptr [rbp - 0x50], rbx
    *(uint64_t*)0x7fff001fede0 = v4581;

    // 0x1411cf3b2: mov qword ptr [rbp - 0x58], r9
    *(uint64_t*)0x7fff001fedd8 = v4596;

    // 0x1411cf3cb: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v4634;

    // 0x1411cf3fe: mov qword ptr [r11 + rcx], rsi
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v4273;

    // 0x1411cf41e: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v4736;

    // 0x1411cf43a: mov qword ptr [rbp - 0x70], r9
    *(uint8_t*)0x7fff001fedc7 = t412;
    *(uint8_t*)0x7fff001fedc6 = t413;
    *(uint8_t*)0x7fff001fedc5 = t414;
    *(uint8_t*)0x7fff001fedc4 = t415;
    *(uint8_t*)0x7fff001fedc3 = t416;
    *(uint8_t*)0x7fff001fedc2 = t417;
    *(uint8_t*)0x7fff001fedc1 = t418;
    *(uint64_t*)0x7fff001fedc0 = v4651;

    // 0x1411cf46c: cmp rdi, rcx
    *(bytes<0>*)<sym> = t419;

    // 0x1411cf472: mov qword ptr [rbp - 0xd8], rdx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v4851;

    // 0x1411cf481: and ebx, eax
    *(bytes<0>*)<sym> = t420;

    // 0x1411cf4d8: mov qword ptr [rbp - 0x10], r14
    *(uint8_t*)0x7fff001fee27 = t421;
    *(uint8_t*)0x7fff001fee26 = t422;
    *(uint8_t*)0x7fff001fee25 = t423;
    *(uint8_t*)0x7fff001fee24 = t424;
    *(uint8_t*)0x7fff001fee23 = t425;
    *(uint8_t*)0x7fff001fee22 = t426;
    *(uint8_t*)0x7fff001fee21 = t427;
    *(uint64_t*)0x7fff001fee20 = v4971;

    // 0x1411cf53b: mov qword ptr [rbp - 0x38], rbx
    *(uint8_t*)0x7fff001fedff = t428;
    *(uint8_t*)0x7fff001fedfe = t429;
    *(uint8_t*)0x7fff001fedfd = t430;
    *(uint8_t*)0x7fff001fedfc = t431;
    *(uint8_t*)0x7fff001fedfb = t432;
    *(uint8_t*)0x7fff001fedfa = t433;
    *(uint8_t*)0x7fff001fedf9 = t434;
    *(uint64_t*)0x7fff001fedf8 = v4869;

    // 0x1411cf5d0: mov qword ptr [rbp - 0x68], r10
    *(uint8_t*)0x7fff001fedcf = t435;
    *(uint8_t*)0x7fff001fedce = t436;
    *(uint8_t*)0x7fff001fedcd = t437;
    *(uint8_t*)0x7fff001fedcc = t438;
    *(uint8_t*)0x7fff001fedcb = t439;
    *(uint8_t*)0x7fff001fedca = t440;
    *(uint8_t*)0x7fff001fedc9 = t441;
    *(uint64_t*)0x7fff001fedc8 = v5260;

    // 0x1411cf6a5: mov qword ptr [rbp - 0xc8], rdi
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v5499;

    // 0x1411cf6bc: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v5518;

    // 0x1411cf6d2: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v5535;

    // 0x1411cf70c: mov qword ptr [rcx + rdx], r11
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v5241;

    // 0x1411cf726: cmp r10, rcx
    *(bytes<0>*)<sym> = t442;

    // 0x1411cf754: and r8d, r13d
    *(bytes<0>*)<sym> = t443;

    // 0x1411cf757: mov qword ptr [rbp - 8], r8
    *(uint8_t*)0x7fff001fee2f = t444;
    *(uint8_t*)0x7fff001fee2e = t445;
    *(uint8_t*)0x7fff001fee2d = t446;
    *(uint8_t*)0x7fff001fee2c = t447;
    *(uint8_t*)0x7fff001fee2b = t448;
    *(uint8_t*)0x7fff001fee2a = t449;
    *(uint8_t*)0x7fff001fee29 = t450;
    *(uint64_t*)0x7fff001fee28 = v5683;

    // 0x1411cf765: mov qword ptr [rbp - 0x58], rdi
    *(uint8_t*)0x7fff001feddf = t451;
    *(uint8_t*)0x7fff001fedde = t452;
    *(uint8_t*)0x7fff001feddd = t453;
    *(uint8_t*)0x7fff001feddc = t454;
    *(uint8_t*)0x7fff001feddb = t455;
    *(uint8_t*)0x7fff001fedda = t456;
    *(uint8_t*)0x7fff001fedd9 = t457;
    *(uint64_t*)0x7fff001fedd8 = v5712;

    // 0x1411cf877: mov qword ptr [rbp - 0x30], rsi
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v6029;

    // 0x1411cf8c8: mov qword ptr [rbp - 0x48], rdi
    *(uint8_t*)0x7fff001fedef = 0xcf;
    *(uint8_t*)0x7fff001fedee = 0x59;
    *(uint8_t*)0x7fff001feded = 0xdf;
    *(uint8_t*)0x7fff001fedec = 0x9a;
    *(uint8_t*)0x7fff001fedeb = 0x9a;
    *(uint8_t*)0x7fff001fedea = 0xbb;
    *(uint8_t*)0x7fff001fede9 = 0x3e;
    *(uint64_t*)0x7fff001fede8 = v6130;

    // 0x1411cf934: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v6275;

    // 0x1411cf962: mov qword ptr [rbp - 0x28], r8
    *(uint64_t*)0x7fff001fee08 = v6327;

    // 0x1411cf9a7: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = t458;
    *(uint8_t*)0x7fff001fedd6 = t459;
    *(uint8_t*)0x7fff001fedd5 = t460;
    *(uint8_t*)0x7fff001fedd4 = t461;
    *(uint8_t*)0x7fff001fedd3 = t462;
    *(uint8_t*)0x7fff001fedd2 = t463;
    *(uint8_t*)0x7fff001fedd1 = t464;
    *(uint64_t*)0x7fff001fedd0 = v6432;

    // 0x1411cfa0f: mov qword ptr [rbp - 0x10], rdi
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6245;

    // 0x1411cfa2a: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v6632;

    // 0x1411cfaa3: mov qword ptr [rdi], r13
    *(uint8_t*)0x7fff001fee47 = t465;
    *(uint8_t*)0x7fff001fee46 = t466;
    *(uint8_t*)0x7fff001fee45 = t467;
    *(uint8_t*)0x7fff001fee44 = t468;
    *(uint8_t*)0x7fff001fee43 = t469;
    *(uint8_t*)0x7fff001fee42 = t470;
    *(uint8_t*)0x7fff001fee41 = t471;
    *(uint64_t*)0x7fff001fee40 = v6440;

    // 0x1411cfaa6: mov qword ptr [rdi + 8], rdx
    *(uint8_t*)0x7fff001fee4f = t472;
    *(uint8_t*)0x7fff001fee4e = t473;
    *(uint8_t*)0x7fff001fee4d = t474;
    *(uint8_t*)0x7fff001fee4c = t475;
    *(uint8_t*)0x7fff001fee4b = t476;
    *(uint8_t*)0x7fff001fee4a = t477;
    *(uint8_t*)0x7fff001fee49 = t478;
    *(uint64_t*)0x7fff001fee48 = v6686;

    // 0x1411cfac9: mov qword ptr [rdi + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x0;
    *(uint8_t*)0x7fff001fee74 = 0x0;
    *(uint8_t*)0x7fff001fee73 = 0x0;
    *(uint8_t*)0x7fff001fee72 = 0x0;
    *(uint8_t*)0x7fff001fee71 = 0x0;
    *(uint64_t*)0x7fff001fee70 = v6841;

    // 0x1411cfae5: movzx eax, r14b
    *(bytes<0>*)<sym> = t479;
    *(bytes<0>*)<sym> = t480;

    // 0x1411cfae9: sub edx, eax
    *(bytes<0>*)<sym> = t481;

    // 0x1411cfaeb: add edx, 0x12d6d135
    *(bytes<0>*)<sym> = t482;

    // 0x1411cfb41: mov qword ptr [rbp - 0x20], r13
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v6833;

    // 0x1411cfb48: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v7024;

    // 0x1411cfb53: mov qword ptr [rdi + 0x50], rax
    *(uint8_t*)0x7fff001fee97 = t483;
    *(uint8_t*)0x7fff001fee96 = t484;
    *(uint8_t*)0x7fff001fee95 = t485;
    *(uint8_t*)0x7fff001fee94 = t486;
    *(uint8_t*)0x7fff001fee93 = t487;
    *(uint8_t*)0x7fff001fee92 = t488;
    *(uint8_t*)0x7fff001fee91 = t489;
    *(uint64_t*)0x7fff001fee90 = v7046;

    // 0x1411cfb94: mov qword ptr [rdi + 0x88], rcx
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint64_t*)0x7fff001feec8 = v7141;

    // 0x1411cfc16: cmp rcx, rdi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1411cfc22: cmp rcx, r15
    *(bytes<0>*)<sym> = v7252;

    // 0x1411cfc8c: mov qword ptr [rsi + 0xe8], rcx
    *(uint8_t*)0x7fff001fef2f = t490;
    *(uint8_t*)0x7fff001fef2e = t491;
    *(uint8_t*)0x7fff001fef2d = t492;
    *(uint8_t*)0x7fff001fef2c = t493;
    *(uint8_t*)0x7fff001fef2b = t494;
    *(uint8_t*)0x7fff001fef2a = t495;
    *(uint8_t*)0x7fff001fef29 = t496;
    *(uint64_t*)0x7fff001fef28 = v7452;

    // 0x1411cfccf: mov qword ptr [rsi + 0xf0], rdx
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0xff;
    *(uint8_t*)0x7fff001fef34 = 0xff;
    *(uint8_t*)0x7fff001fef33 = 0xff;
    *(uint8_t*)0x7fff001fef32 = 0xff;
    *(uint8_t*)0x7fff001fef31 = 0xff;
    *(uint64_t*)0x7fff001fef30 = v7518;

    // 0x1411cfd92: mov qword ptr [rdx + 0x150], r9
    *(uint8_t*)0x7fff001fef97 = t497;
    *(uint8_t*)0x7fff001fef96 = t498;
    *(uint8_t*)0x7fff001fef95 = t499;
    *(uint8_t*)0x7fff001fef94 = t500;
    *(uint8_t*)0x7fff001fef93 = t501;
    *(uint8_t*)0x7fff001fef92 = t502;
    *(uint8_t*)0x7fff001fef91 = t503;
    *(uint64_t*)0x7fff001fef90 = v7688;

    // 0x1411cfdee: mov qword ptr [rdx + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t504;
    *(uint8_t*)0x7fff001fefb6 = t505;
    *(uint8_t*)0x7fff001fefb5 = t506;
    *(uint8_t*)0x7fff001fefb4 = t507;
    *(uint8_t*)0x7fff001fefb3 = t508;
    *(uint8_t*)0x7fff001fefb2 = t509;
    *(uint8_t*)0x7fff001fefb1 = t510;
    *(uint64_t*)0x7fff001fefb0 = v7825;

    // 0x1411cfe5c: mov qword ptr [r12 + 0x198], rsi
    *(uint8_t*)0x7fff001fefdf = t511;
    *(uint8_t*)0x7fff001fefde = t512;
    *(uint8_t*)0x7fff001fefdd = t513;
    *(uint8_t*)0x7fff001fefdc = t514;
    *(uint8_t*)0x7fff001fefdb = t515;
    *(uint8_t*)0x7fff001fefda = t516;
    *(uint8_t*)0x7fff001fefd9 = t517;
    *(uint64_t*)0x7fff001fefd8 = v7954;

    // 0x1411cfe7f: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v7981;

    // 0x1411cfeb2: mov qword ptr [r12 + 0x1a8], rax
    *(uint8_t*)0x7fff001fefef = t518;
    *(uint8_t*)0x7fff001fefee = t519;
    *(uint8_t*)0x7fff001fefed = t520;
    *(uint8_t*)0x7fff001fefec = t521;
    *(uint8_t*)0x7fff001fefeb = t522;
    *(uint8_t*)0x7fff001fefea = t523;
    *(uint8_t*)0x7fff001fefe9 = t524;
    *(uint64_t*)0x7fff001fefe8 = v8042;

    // 0x1411cfecb: mov qword ptr [r12 + 0x1b0], rax
    *(uint64_t*)0x7fff001feff0 = v8071;

    // 0x14044bac0: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x44;
    *(uint8_t*)0x7fff001fee39 = 0xba;
    *(uint64_t*)0x7fff001fee38 = 0x14044bac5;

    // 0x14044bacd: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x44;
    *(uint8_t*)0x7fff001feff9 = 0xba;
    *(uint64_t*)0x7fff001feff8 = 0x14044bad1;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t525;
    *(uint8_t*)0x7fff001feff6 = t526;
    *(uint8_t*)0x7fff001feff5 = t527;
    *(uint8_t*)0x7fff001feff4 = t528;
    *(uint8_t*)0x7fff001feff3 = t529;
    *(uint8_t*)0x7fff001feff2 = t530;
    *(uint8_t*)0x7fff001feff1 = t531;
    *(uint64_t*)0x7fff001feff0 = v8258;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = 0x0;
    *(uint8_t*)0x7fff001fefee = 0x0;
    *(uint8_t*)0x7fff001fefed = 0x0;
    *(uint8_t*)0x7fff001fefec = 0x0;
    *(uint8_t*)0x7fff001fefeb = 0x0;
    *(uint8_t*)0x7fff001fefea = 0x0;
    *(uint8_t*)0x7fff001fefe9 = 0x0;
    *(uint64_t*)0x7fff001fefe8 = v8266;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t532;
    *(uint8_t*)0x7fff001fefe6 = t533;
    *(uint8_t*)0x7fff001fefe5 = t534;
    *(uint8_t*)0x7fff001fefe4 = t535;
    *(uint8_t*)0x7fff001fefe3 = t536;
    *(uint8_t*)0x7fff001fefe2 = t537;
    *(uint8_t*)0x7fff001fefe1 = t538;
    *(uint64_t*)0x7fff001fefe0 = v8298;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t539;
    *(uint8_t*)0x7fff001fefde = t540;
    *(uint8_t*)0x7fff001fefdd = t541;
    *(uint8_t*)0x7fff001fefdc = t542;
    *(uint8_t*)0x7fff001fefdb = t543;
    *(uint8_t*)0x7fff001fefda = t544;
    *(uint8_t*)0x7fff001fefd9 = t545;
    *(uint64_t*)0x7fff001fefd8 = v8296;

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
    *(uint8_t*)0x0 = t546;
    *(uint8_t*)0x0 = t546;

    // 0x17d7a31d5cd24614: add byte ptr [rax], al
    *(uint8_t*)0x0 = t547;
    *(uint8_t*)0x0 = t547;

    // 0x17d7a31d5cd24616: add byte ptr [rax], al
    *(uint8_t*)0x0 = t548;
    *(uint8_t*)0x0 = t548;

    // 0x17d7a31d5cd24618: add byte ptr [rax], al
    *(uint8_t*)0x0 = t549;
    *(uint8_t*)0x0 = t549;

    // 0x17d7a31d5cd2461a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t550;
    *(uint8_t*)0x0 = t550;

    // 0x17d7a31d5cd2461c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t551;
    *(uint8_t*)0x0 = t551;

    // 0x17d7a31d5cd2461e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t552;
    *(uint8_t*)0x0 = t552;

    // 0x17d7a31d5cd24620: add byte ptr [rax], al
    *(uint8_t*)0x0 = t553;
    *(uint8_t*)0x0 = t553;

    // 0x17d7a31d5cd24622: add byte ptr [rax], al
    *(uint8_t*)0x0 = t554;
    *(uint8_t*)0x0 = t554;

    // 0x17d7a31d5cd24624: add byte ptr [rax], al
    *(uint8_t*)0x0 = t555;
    *(uint8_t*)0x0 = t555;

    // 0x17d7a31d5cd24626: add byte ptr [rax], al
    *(uint8_t*)0x0 = t556;
    *(uint8_t*)0x0 = t556;

    // 0x17d7a31d5cd24628: add byte ptr [rax], al
    *(uint8_t*)0x0 = t557;
    *(uint8_t*)0x0 = t557;

    // 0x17d7a31d5cd2462a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t558;
    *(uint8_t*)0x0 = t558;

    // 0x17d7a31d5cd2462c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t559;
    *(uint8_t*)0x0 = t559;

    // 0x17d7a31d5cd2462e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t560;
    *(uint8_t*)0x0 = t560;

    // 0x17d7a31d5cd24630: add byte ptr [rax], al
    *(uint8_t*)0x0 = t561;
    *(uint8_t*)0x0 = t561;

    // 0x17d7a31d5cd24632: add byte ptr [rax], al
    *(uint8_t*)0x0 = t562;
    *(uint8_t*)0x0 = t562;

    // 0x17d7a31d5cd24634: add byte ptr [rax], al
    *(uint8_t*)0x0 = t563;
    *(uint8_t*)0x0 = t563;

    // 0x17d7a31d5cd24636: add byte ptr [rax], al
    *(uint8_t*)0x0 = t564;
    *(uint8_t*)0x0 = t564;

    // 0x17d7a31d5cd24638: add byte ptr [rax], al
    *(uint8_t*)0x0 = t565;
    *(uint8_t*)0x0 = t565;

    // 0x17d7a31d5cd2463a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t566;
    *(uint8_t*)0x0 = t566;

    // 0x17d7a31d5cd2463c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t567;
    *(uint8_t*)0x0 = t567;

    // 0x17d7a31d5cd2463e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t568;
    *(uint8_t*)0x0 = t568;

    // 0x17d7a31d5cd24640: add byte ptr [rax], al
    *(uint8_t*)0x0 = t569;
    *(uint8_t*)0x0 = t569;

    // 0x17d7a31d5cd24642: add byte ptr [rax], al
    *(uint8_t*)0x0 = t570;
    *(uint8_t*)0x0 = t570;

    // 0x17d7a31d5cd24644: add byte ptr [rax], al
    *(uint8_t*)0x0 = t571;
    *(uint8_t*)0x0 = t571;

    // 0x17d7a31d5cd24646: add byte ptr [rax], al
    *(uint8_t*)0x0 = t572;
    *(uint8_t*)0x0 = t572;

    // 0x17d7a31d5cd24648: add byte ptr [rax], al
    *(uint8_t*)0x0 = t573;
    *(uint8_t*)0x0 = t573;

    // 0x17d7a31d5cd2464a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t574;
    *(uint8_t*)0x0 = t574;

    // 0x17d7a31d5cd2464c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t575;
    *(uint8_t*)0x0 = t575;

    // 0x17d7a31d5cd2464e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t576;
    *(uint8_t*)0x0 = t576;

    // 0x17d7a31d5cd24650: add byte ptr [rax], al
    *(uint8_t*)0x0 = t577;
    *(uint8_t*)0x0 = t577;

    // 0x17d7a31d5cd24652: add byte ptr [rax], al
    *(uint8_t*)0x0 = t578;
    *(uint8_t*)0x0 = t578;

    // 0x17d7a31d5cd24654: add byte ptr [rax], al
    *(uint8_t*)0x0 = t579;
    *(uint8_t*)0x0 = t579;

    // 0x17d7a31d5cd24656: add byte ptr [rax], al
    *(uint8_t*)0x0 = t580;
    *(uint8_t*)0x0 = t580;

    // 0x17d7a31d5cd24658: add byte ptr [rax], al
    *(uint8_t*)0x0 = t581;
    *(uint8_t*)0x0 = t581;

    // 0x17d7a31d5cd2465a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t582;
    *(uint8_t*)0x0 = t582;

    // 0x17d7a31d5cd2465c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t583;
    *(uint8_t*)0x0 = t583;

    // 0x17d7a31d5cd2465e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t584;
    *(uint8_t*)0x0 = t584;

    // 0x17d7a31d5cd24660: add byte ptr [rax], al
    *(uint8_t*)0x0 = t585;
    *(uint8_t*)0x0 = t585;

    // 0x17d7a31d5cd24662: add byte ptr [rax], al
    *(uint8_t*)0x0 = t586;
    *(uint8_t*)0x0 = t586;

    // 0x17d7a31d5cd24664: add byte ptr [rax], al
    *(uint8_t*)0x0 = t587;
    *(uint8_t*)0x0 = t587;

    // 0x17d7a31d5cd24666: add byte ptr [rax], al
    *(uint8_t*)0x0 = t588;
    *(uint8_t*)0x0 = t588;
```
