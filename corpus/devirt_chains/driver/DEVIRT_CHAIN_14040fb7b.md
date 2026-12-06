# Devirtualized pseudocode — chain driver_14040fb7b

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14040fb7b` |
| seed | `0xec39943810238841` |
| insns_emulated | `3616` |
| expected_insns | `980` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xb473ee7ac7c8ceaf` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 908 |
| raw mem_writes | 6337 |
| stmts after lifting | 2181 |
| constant-only writes before fold | 1244 |
| constant-only writes after fold  | 1244 |
| byte-stores coalesced | 117 |
| stmts killed by DCE | 633 |
| CSE duplicate RHS avoided | 58 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.34 |

## Final register state (meta.final_regs)

```
   rax = 0xb473ee7ac7c8ba93
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0xb473ee7ac7c8ceb1
```

## CSE common sub-expressions

```
    t1 = (v4993 ^ v4991)
    t2 = (v4995 * v4991)
    t3 = (v5006 >> 0x3c)
    t4 = (v5015 >> 0x20)
    t5 = (v5017 >> (zext<64>(extract<7:0>(v5008)) & 0x3f))
    t6 = (v5024 ^ v5002)
    t7 = (v5040 ^ v5038)
    t8 = (v5042 * v5038)
    t9 = (v5053 >> 0x3c)
   t10 = (v5062 >> 0x20)
   t11 = (v5064 >> (zext<64>(extract<7:0>(v5055)) & 0x3f))
   t12 = (v5031 * v4991)
   t13 = (v5071 ^ v5049)
   t14 = (v5082 * v5038)
   t15 = (v5078 ^ v5089)
   t16 = (v5102 ^ v5100)
   t17 = (v5104 * v5100)
   t18 = (v5115 >> 0x3c)
   t19 = (v5124 >> 0x20)
   t20 = (v5126 >> (zext<64>(extract<7:0>(v5117)) & 0x3f))
   t21 = (v5140 + v5093)
   t22 = (v5133 ^ v5111)
   t23 = (v5150 * v5100)
   t24 = (v5157 ^ v5089)
   t25 = (v5168 ^ v5161)
   t26 = (v5179 ^ v5177)
   t27 = (v5181 * v5177)
   t28 = (v5192 >> 0x3c)
   t29 = (v5201 >> 0x20)
   t30 = (v5203 >> (zext<64>(extract<7:0>(v5194)) & 0x3f))
   t31 = (v5210 ^ v5188)
   t32 = (v5217 * v5177)
   t33 = (v5224 ^ v5089)
   t34 = (v5235 ^ v5228)
   t35 = (v5237 | v5170)
   t36 = concat(0x0, ((v5279 == 1) ? 0x1 : 0x0))
   t37 = (v4437 ^ v5283)
   t38 = (v5285 * v5283)
   t39 = (v5296 >> 0x3c)
   t40 = (v5305 >> 0x20)
   t41 = (v5307 >> (zext<64>(extract<7:0>(v5298)) & 0x3f))
   t42 = (v5314 ^ v5292)
   t43 = (v5321 * v5283)
   t44 = (v5328 ^ v5089)
   t45 = concat(0x0, ((v5354 == 1) ? 0x1 : 0x0))
   t46 = zext<?>(v5358)
   t47 = (v5368 ^ v5366)
   t48 = (v5370 * v5366)
   t49 = (v5381 >> 0x3c)
   t50 = (v5390 >> 0x20)
   t51 = (v5392 >> (zext<64>(extract<7:0>(v5383)) & 0x3f))
   t52 = (v5359 * v5142)
   t53 = (v5399 ^ v5377)
   t54 = (v5410 * v5366)
   t55 = (v5423 ^ v5421)
   t56 = (v5425 * v5421)
   t57 = (v5436 >> 0x3c)
   t58 = (v5445 >> 0x20)
   t59 = (v5447 >> (zext<64>(extract<7:0>(v5438)) & 0x3f))
   t60 = (v5454 ^ v5432)
   t61 = (v5461 * v5421)
   t62 = (v5417 ^ v5468)
   t63 = (v5479 ^ v5472)
   t64 = (v5490 ^ v5488)
   t65 = (v5492 * v5488)
   t66 = (v5503 >> 0x3c)
   t67 = (v5512 >> 0x20)
   t68 = (v5514 >> (zext<64>(extract<7:0>(v5505)) & 0x3f))
   t69 = (v5521 ^ v5499)
   t70 = (v5528 * v5488)
   t71 = (v5535 ^ v5468)
   t72 = (v5548 ^ v5546)
   t73 = (v5561 * v5546)
   t74 = (v5572 >> 0x3c)
   t75 = (v5581 >> 0x20)
   t76 = (v5583 >> (zext<64>(extract<7:0>(v5574)) & 0x3f))
   t77 = (v5597 ^ v5539)
   t78 = (v5599 | v5481)
   t79 = (v5590 ^ v5568)
   t80 = (v5613 * v5546)
   t81 = (v5620 ^ v5468)
   t82 = (v5631 ^ v5624)
   t83 = (v5651 - v5406)
   t84 = (v5653 + 0x3bbb4)
   t85 = (v5633 | v5606)
   t86 = concat(0x0, ((v5702 == 1) ? 0x1 : 0x0))
   t87 = zext<?>(v5708)
   t88 = (v4396 ^ v5729)
   t89 = (v5731 * v5729)
   t90 = (v5742 >> 0x3c)
   t91 = (v5751 >> 0x20)
   t92 = (v5753 >> (zext<64>(extract<7:0>(v5744)) & 0x3f))
   t93 = (v5760 ^ v5738)
   t94 = (v5767 * v5729)
   t95 = (v5774 ^ v5468)
   t96 = (v5406 + v4357)
   t97 = (v5406 + v5682)
   t98 = (v5817 - v5809)
   t99 = (v5827 + v5819)
  t100 = (v5829 * v5716)
  t101 = (v5809 + v6050)
  t102 = (v6084 - v6076)
  t103 = (v6276 - v6076)
  t104 = (v6283 - v6107)
  t105 = (v6299 + v6291)
  t106 = (v6313 ^ v6309)
  t107 = (v6315 * v6309)
  t108 = (v6326 >> 0x3c)
  t109 = (v6335 >> 0x20)
  t110 = (v6337 >> (zext<64>(extract<7:0>(v6328)) & 0x3f))
  t111 = (v6355 + v6076)
  t112 = (v6376 - v6368)
  t113 = (v6344 ^ v6322)
  t114 = (v6386 * v6309)
  t115 = (v6399 ^ v6397)
  t116 = (v6401 * v6397)
  t117 = (v6412 >> 0x3c)
  t118 = (v6421 >> 0x20)
  t119 = (v6423 >> (zext<64>(extract<7:0>(v6414)) & 0x3f))
  t120 = (v6430 ^ v6408)
  t121 = (v6437 * v6397)
  t122 = (v6444 ^ v6393)
  t123 = (v6455 ^ v6448)
  t124 = (v6466 ^ v6464)
  t125 = (v6468 * v6464)
  t126 = (v6479 >> 0x3c)
  t127 = (v6488 >> 0x20)
  t128 = (v6490 >> (zext<64>(extract<7:0>(v6481)) & 0x3f))
  t129 = (v6497 ^ v6475)
  t130 = (v6504 * v6464)
  t131 = (v6511 ^ v6393)
  t132 = (v6524 ^ v6522)
  t133 = (v6526 * v6522)
  t134 = (v6537 >> 0x3c)
  t135 = (v6546 >> 0x20)
  t136 = (v6548 >> (zext<64>(extract<7:0>(v6539)) & 0x3f))
  t137 = (v6562 ^ v6515)
  t138 = (v6564 | v6457)
  t139 = (v6555 ^ v6533)
  t140 = (v6578 * v6522)
  t141 = (v6585 ^ v6393)
  t142 = (v6596 ^ v6589)
  t143 = (v6598 | v6571)
  t144 = concat(0x0, ((v6656 == 1) ? 0x1 : 0x0))
  t145 = (v6662 ^ v6660)
  t146 = (v6664 * v6660)
  t147 = (v6675 >> 0x3c)
  t148 = (v6684 >> 0x20)
  t149 = (v6686 >> (zext<64>(extract<7:0>(v6677)) & 0x3f))
  t150 = zext<?>(v6700)
  t151 = (v6693 ^ v6671)
  t152 = (v6708 * v6660)
  t153 = (v6715 ^ v6393)
  t154 = (v6737 - v6076)
  t155 = (v6739 - v6107)
  t156 = (v6755 - v6640)
  t157 = (v6771 + v6763)
  t158 = (v6781 + v5796)
  t159 = (v6783 + v6050)
  t160 = (v6791 + v6355)
  t161 = (v6799 + v6640)
  t162 = (v6773 * v6701)
  t163 = (v6807 + v6819)
  t164 = (v6821 + v6815)
  t165 = zext<?>(v6888)
  t166 = zext<?>(v6896)
  t167 = zext<?>(v6906)
  t168 = (v6914 - v6916)
  t169 = zext<?>(v6926)
  t170 = zext<?>(v6934)
  t171 = (v6935 * v6918)
  t172 = (v6942 + v6916)
  t173 = (v6965 - v6963)
  t174 = (v6975 | v6977)
  t175 = concat(extract<63:8>(v6076), 0x0)
  t176 = concat(extract<63:8>(v6955), 0x1)
  t177 = concat(extract<63:8>(v6955), 0x0)
  t178 = (v7101 * v6967)
  t179 = (v7108 + v6963)
  t180 = (v7145 | v6701)
  t181 = (v7152 | v7159)
  t182 = (v7161 | v6886)
  t183 = (v7133 * v7168)
  t184 = (v7202 * v7168)
  t185 = (v7206 + v2811)
  t186 = (v7320 * v7175)
  t187 = (v7312 - v7330)
  t188 = (v7353 + v7334)
  t189 = (v7159 | v7328)
  t190 = (v7367 * v7286)
  t191 = (v7278 + v7374)
  t192 = (v7294 - v7374)
  t193 = (v7286 - v7374)
  t194 = (v7378 + v7404)
  t195 = (v7394 - v7404)
  t196 = (v7416 * v6701)
  t197 = (v7424 + v7408)
  t198 = (v7451 * v7168)
  t199 = (v7486 * v7168)
  t200 = (v7523 * v7328)
  t201 = (v7537 + v7535)
  t202 = (v7547 - v7531)
  t203 = (v7571 + v7563)
  t204 = (v7573 * v6701)
  t205 = (v7581 + v7555)
  t206 = (v7613 + v7535)
  t207 = (v7615 - v7606)
  t208 = (v7633 + v7631)
  t209 = (v7635 * v7328)
  t210 = (v7649 + v7643)
  t211 = (v7680 + v5796)
  t212 = (v7707 - v7363)
  t213 = (v7717 + v7709)
  t214 = (v7709 - v7727)
  t215 = (v7741 + v7739)
  t216 = (v7743 * v6701)
  t217 = (v7755 + v7330)
  t218 = (v7763 + v7363)
  t219 = (v7771 + v7727)
  t220 = (v7779 + v7751)
  t221 = (v7795 + v7787)
  t222 = (v7797 + v6829)
  t223 = extract<63:56>(v2048)
  t224 = extract<55:48>(v2048)
  t225 = extract<47:40>(v2048)
  t226 = extract<39:32>(v2048)
  t227 = extract<31:24>(v2048)
  t228 = extract<23:16>(v2048)
  t229 = extract<15:8>(v2048)
  t230 = extract<63:56>(v2050)
  t231 = extract<55:48>(v2050)
  t232 = extract<47:40>(v2050)
  t233 = extract<39:32>(v2050)
  t234 = extract<31:24>(v2050)
  t235 = extract<23:16>(v2050)
  t236 = extract<15:8>(v2050)
  t237 = extract<63:56>(v2054)
  t238 = extract<55:48>(v2054)
  t239 = extract<47:40>(v2054)
  t240 = extract<39:32>(v2054)
  t241 = extract<31:24>(v2054)
  t242 = extract<23:16>(v2054)
  t243 = extract<15:8>(v2054)
  t244 = extract<63:56>(v2058)
  t245 = extract<55:48>(v2058)
  t246 = extract<47:40>(v2058)
  t247 = extract<39:32>(v2058)
  t248 = extract<31:24>(v2058)
  t249 = extract<23:16>(v2058)
  t250 = extract<15:8>(v2058)
  t251 = extract<63:56>(v2056)
  t252 = extract<55:48>(v2056)
  t253 = extract<47:40>(v2056)
  t254 = extract<39:32>(v2056)
  t255 = extract<31:24>(v2056)
  t256 = extract<23:16>(v2056)
  t257 = extract<15:8>(v2056)
  t258 = extract<63:56>(v2051)
  t259 = extract<55:48>(v2051)
  t260 = extract<47:40>(v2051)
  t261 = extract<39:32>(v2051)
  t262 = extract<31:24>(v2051)
  t263 = extract<23:16>(v2051)
  t264 = extract<15:8>(v2051)
  t265 = extract<63:56>(v2053)
  t266 = extract<55:48>(v2053)
  t267 = extract<47:40>(v2053)
  t268 = extract<39:32>(v2053)
  t269 = extract<31:24>(v2053)
  t270 = extract<23:16>(v2053)
  t271 = extract<15:8>(v2053)
  t272 = extract<63:56>(v2055)
  t273 = extract<55:48>(v2055)
  t274 = extract<47:40>(v2055)
  t275 = extract<39:32>(v2055)
  t276 = extract<31:24>(v2055)
  t277 = extract<23:16>(v2055)
  t278 = extract<15:8>(v2055)
  t279 = extract<63:56>(v2057)
  t280 = extract<55:48>(v2057)
  t281 = extract<47:40>(v2057)
  t282 = extract<39:32>(v2057)
  t283 = extract<31:24>(v2057)
  t284 = extract<23:16>(v2057)
  t285 = extract<15:8>(v2057)
  t286 = extract<63:56>(v2403)
  t287 = extract<55:48>(v2403)
  t288 = extract<47:40>(v2403)
  t289 = extract<39:32>(v2403)
  t290 = extract<31:24>(v2403)
  t291 = extract<23:16>(v2403)
  t292 = extract<15:8>(v2403)
  t293 = extract<63:56>(v2059)
  t294 = extract<55:48>(v2059)
  t295 = extract<47:40>(v2059)
  t296 = extract<39:32>(v2059)
  t297 = extract<31:24>(v2059)
  t298 = extract<23:16>(v2059)
  t299 = extract<15:8>(v2059)
  t300 = extract<63:56>(v2049)
  t301 = extract<55:48>(v2049)
  t302 = extract<47:40>(v2049)
  t303 = extract<39:32>(v2049)
  t304 = extract<31:24>(v2049)
  t305 = extract<23:16>(v2049)
  t306 = extract<15:8>(v2049)
  t307 = extract<63:56>(v4370)
  t308 = extract<55:48>(v4370)
  t309 = extract<47:40>(v4370)
  t310 = extract<39:32>(v4370)
  t311 = extract<31:24>(v4370)
  t312 = extract<23:16>(v4370)
  t313 = extract<15:8>(v4370)
  t314 = extract<63:56>(v4383)
  t315 = extract<55:48>(v4383)
  t316 = extract<47:40>(v4383)
  t317 = extract<39:32>(v4383)
  t318 = extract<31:24>(v4383)
  t319 = extract<23:16>(v4383)
  t320 = extract<15:8>(v4383)
  t321 = extract<63:56>(v4411)
  t322 = extract<55:48>(v4411)
  t323 = extract<47:40>(v4411)
  t324 = extract<39:32>(v4411)
  t325 = extract<31:24>(v4411)
  t326 = extract<23:16>(v4411)
  t327 = extract<15:8>(v4411)
  t328 = extract<63:56>(v4424)
  t329 = extract<55:48>(v4424)
  t330 = extract<47:40>(v4424)
  t331 = extract<39:32>(v4424)
  t332 = extract<31:24>(v4424)
  t333 = extract<23:16>(v4424)
  t334 = extract<15:8>(v4424)
  t335 = (v5332 - v5339)
  t336 = (extract<31:0>(v5356) & extract<31:0>(v5281))
  t337 = extract<63:56>(v4396)
  t338 = extract<55:48>(v4396)
  t339 = extract<47:40>(v4396)
  t340 = extract<39:32>(v4396)
  t341 = extract<31:24>(v4396)
  t342 = extract<23:16>(v4396)
  t343 = extract<15:8>(v4396)
  t344 = extract<63:56>(v5682)
  t345 = extract<55:48>(v5682)
  t346 = extract<47:40>(v5682)
  t347 = extract<39:32>(v5682)
  t348 = extract<31:24>(v5682)
  t349 = extract<23:16>(v5682)
  t350 = extract<15:8>(v5682)
  t351 = (extract<31:0>(v5706) & 0x1)
  t352 = extract<63:56>(v5709)
  t353 = extract<55:48>(v5709)
  t354 = extract<47:40>(v5709)
  t355 = extract<39:32>(v5709)
  t356 = extract<31:24>(v5708)
  t357 = extract<23:16>(v5708)
  t358 = extract<15:8>(v5708)
  t359 = extract<63:56>(v5778)
  t360 = extract<55:48>(v5778)
  t361 = extract<47:40>(v5778)
  t362 = extract<39:32>(v5778)
  t363 = extract<31:24>(v5778)
  t364 = extract<23:16>(v5778)
  t365 = extract<15:8>(v5778)
  t366 = extract<63:56>(v5796)
  t367 = extract<55:48>(v5796)
  t368 = extract<47:40>(v5796)
  t369 = extract<39:32>(v5796)
  t370 = extract<31:24>(v5796)
  t371 = extract<23:16>(v5796)
  t372 = extract<15:8>(v5796)
  t373 = extract<63:56>(v6050)
  t374 = extract<55:48>(v6050)
  t375 = extract<47:40>(v6050)
  t376 = extract<39:32>(v6050)
  t377 = extract<31:24>(v6050)
  t378 = extract<23:16>(v6050)
  t379 = extract<15:8>(v6050)
  t380 = extract<63:56>(v6355)
  t381 = extract<55:48>(v6355)
  t382 = extract<47:40>(v6355)
  t383 = extract<39:32>(v6355)
  t384 = extract<31:24>(v6355)
  t385 = extract<23:16>(v6355)
  t386 = extract<15:8>(v6355)
  t387 = (extract<31:0>(v6658) & 0x1)
  t388 = extract<63:56>(v6719)
  t389 = extract<55:48>(v6719)
  t390 = extract<47:40>(v6719)
  t391 = extract<39:32>(v6719)
  t392 = extract<31:24>(v6719)
  t393 = extract<23:16>(v6719)
  t394 = extract<15:8>(v6719)
  t395 = extract<63:56>(v6829)
  t396 = extract<55:48>(v6829)
  t397 = extract<47:40>(v6829)
  t398 = extract<39:32>(v6829)
  t399 = extract<31:24>(v6829)
  t400 = extract<23:16>(v6829)
  t401 = extract<15:8>(v6829)
  t402 = (0xd8 | v5708)
  t403 = (v6888 | 0x1)
  t404 = (0xd8 & v6896)
  t405 = (v6906 & 0x1)
  t406 = (v6926 | v6700)
  t407 = extract<63:56>(v6955)
  t408 = extract<55:48>(v6955)
  t409 = extract<47:40>(v6955)
  t410 = extract<39:32>(v6955)
  t411 = extract<31:24>(v6955)
  t412 = extract<23:16>(v6955)
  t413 = extract<15:8>(v6955)
  t414 = extract<63:56>(v7112)
  t415 = extract<55:48>(v7112)
  t416 = extract<47:40>(v7112)
  t417 = extract<39:32>(v7112)
  t418 = extract<31:24>(v7112)
  t419 = extract<23:16>(v7112)
  t420 = extract<15:8>(v7112)
  t421 = extract<63:56>(v7181)
  t422 = extract<55:48>(v7181)
  t423 = extract<47:40>(v7181)
  t424 = extract<39:32>(v7181)
  t425 = extract<31:24>(v7181)
  t426 = extract<23:16>(v7181)
  t427 = extract<15:8>(v7181)
  t428 = extract<63:56>(v7210)
  t429 = extract<55:48>(v7210)
  t430 = extract<47:40>(v7210)
  t431 = extract<39:32>(v7210)
  t432 = extract<31:24>(v7210)
  t433 = extract<23:16>(v7210)
  t434 = extract<15:8>(v7210)
  t435 = extract<63:56>(v7334)
  t436 = extract<55:48>(v7334)
  t437 = extract<47:40>(v7334)
  t438 = extract<39:32>(v7334)
  t439 = extract<31:24>(v7334)
  t440 = extract<23:16>(v7334)
  t441 = extract<15:8>(v7334)
  t442 = extract<63:56>(v7428)
  t443 = extract<55:48>(v7428)
  t444 = extract<47:40>(v7428)
  t445 = extract<39:32>(v7428)
  t446 = extract<31:24>(v7428)
  t447 = extract<23:16>(v7428)
  t448 = extract<15:8>(v7428)
  t449 = extract<63:56>(v7463)
  t450 = extract<55:48>(v7463)
  t451 = extract<47:40>(v7463)
  t452 = extract<39:32>(v7463)
  t453 = extract<31:24>(v7463)
  t454 = extract<23:16>(v7463)
  t455 = extract<15:8>(v7463)
  t456 = extract<63:56>(v7498)
  t457 = extract<55:48>(v7498)
  t458 = extract<47:40>(v7498)
  t459 = extract<39:32>(v7498)
  t460 = extract<31:24>(v7498)
  t461 = extract<23:16>(v7498)
  t462 = extract<15:8>(v7498)
  t463 = extract<63:56>(v7585)
  t464 = extract<55:48>(v7585)
  t465 = extract<47:40>(v7585)
  t466 = extract<39:32>(v7585)
  t467 = extract<31:24>(v7585)
  t468 = extract<23:16>(v7585)
  t469 = extract<15:8>(v7585)
  t470 = extract<63:56>(v7657)
  t471 = extract<55:48>(v7657)
  t472 = extract<47:40>(v7657)
  t473 = extract<39:32>(v7657)
  t474 = extract<31:24>(v7657)
  t475 = extract<23:16>(v7657)
  t476 = extract<15:8>(v7657)
  t477 = extract<63:56>(v7688)
  t478 = extract<55:48>(v7688)
  t479 = extract<47:40>(v7688)
  t480 = extract<39:32>(v7688)
  t481 = extract<31:24>(v7688)
  t482 = extract<23:16>(v7688)
  t483 = extract<15:8>(v7688)
  t484 = extract<7:0>(v7871)
  t485 = (0x2 * extract<7:0>(v7871))
  t486 = (0x3 * extract<7:0>(v7871))
  t487 = (0x4 * extract<7:0>(v7871))
  t488 = (0x5 * extract<7:0>(v7871))
  t489 = (0x6 * extract<7:0>(v7871))
  t490 = (0x7 * extract<7:0>(v7871))
  t491 = (0x8 * extract<7:0>(v7871))
  t492 = (0x9 * extract<7:0>(v7871))
  t493 = (0xa * extract<7:0>(v7871))
  t494 = (0xb * extract<7:0>(v7871))
  t495 = (0xc * extract<7:0>(v7871))
  t496 = (0xd * extract<7:0>(v7871))
  t497 = (0xe * extract<7:0>(v7871))
  t498 = (0xf * extract<7:0>(v7871))
  t499 = (0x10 * extract<7:0>(v7871))
  t500 = (0x11 * extract<7:0>(v7871))
  t501 = (0x12 * extract<7:0>(v7871))
  t502 = (0x13 * extract<7:0>(v7871))
  t503 = (0x14 * extract<7:0>(v7871))
  t504 = (0x15 * extract<7:0>(v7871))
  t505 = (0x16 * extract<7:0>(v7871))
  t506 = (0x17 * extract<7:0>(v7871))
  t507 = (0x18 * extract<7:0>(v7871))
  t508 = (0x19 * extract<7:0>(v7871))
  t509 = (0x1a * extract<7:0>(v7871))
  t510 = (0x1b * extract<7:0>(v7871))
  t511 = (0x1c * extract<7:0>(v7871))
  t512 = (0x1d * extract<7:0>(v7871))
  t513 = (0x1e * extract<7:0>(v7871))
  t514 = (0x1f * extract<7:0>(v7871))
  t515 = (0x20 * extract<7:0>(v7871))
  t516 = (0x21 * extract<7:0>(v7871))
  t517 = (0x22 * extract<7:0>(v7871))
  t518 = (0x23 * extract<7:0>(v7871))
  t519 = (0x24 * extract<7:0>(v7871))
  t520 = (0x25 * extract<7:0>(v7871))
  t521 = (0x26 * extract<7:0>(v7871))
  t522 = (0x27 * extract<7:0>(v7871))
  t523 = (0x28 * extract<7:0>(v7871))
  t524 = (0x29 * extract<7:0>(v7871))
  t525 = (0x2a * extract<7:0>(v7871))
  t526 = (0x2b * extract<7:0>(v7871))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14137e190: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141d549c8: mov rbp, rsp
    rbp = v2783;

    // 0x141d549d2: mov rdx, qword ptr [r12 + 0xa8]
    rdx = v2315;

    // 0x141d549da: mov rdi, qword ptr [r12 + 0x1a0]
    rdi = v2744;

    // 0x141d54a0d: mov r8, rcx
    r8 = v2811;

    // 0x141d54a10: mov rsi, rcx
    rsi = v2811;

    // 0x141d54a41: mov rax, rsi
    rax = v2857;

    // 0x141d54a91: mov rsi, rcx
    rsi = v3051;

    // 0x141d54ab2: mov rcx, rdx
    rcx = v2805;

    // 0x141d54abb: imul rax, rsi
    rax = v3095;

    // 0x141d54af4: imul rdx, rsi
    rdx = v3161;

    // 0x141d54b31: mov r10, rdi
    r10 = v2807;

    // 0x141d54b4e: mov rdx, qword ptr [r12 + 0xf0]
    rdx = v2406;

    // 0x141d54b62: mov rdi, rdx
    rdi = v3281;

    // 0x141d54b76: mov rcx, r9
    rcx = v3319;

    // 0x141d54b84: mov r15, rsi
    r15 = v3332;

    // 0x141d54b96: add r15, r11
    r15 = v3345;

    // 0x141d54b99: mov r11, r15
    r11 = v3360;

    // 0x141d54b9c: add r15, rcx
    r15 = v3325;

    // 0x141d54b9f: imul rax, r8
    rax = v3273;

    // 0x141d54c00: mov r13, r15
    r13 = v3370;

    // 0x141d54c54: mov r8, qword ptr [rbp - 0x98]
    r8 = v3281;

    // 0x141d54c5b: mov rax, r8
    rax = v3643;

    // 0x141d54c73: mov rax, rbx
    rax = v3422;

    // 0x141d54ce2: mov r15, rcx
    r15 = v3894;

    // 0x141d54cf1: mov rcx, r8
    rcx = v3643;

    // 0x141d54cf7: mov r11, r8
    r11 = v3643;

    // 0x141d54cfa: mov r13, r8
    r13 = v3643;

    // 0x141d54d16: mov r12, r9
    r12 = v3958;

    // 0x141d54d1d: add r12, rax
    r12 = v3943;

    // 0x141d54d27: mov rbx, rsi
    rbx = v3979;

    // 0x141d54d2e: add rbx, r12
    rbx = v3971;

    // 0x141d54d39: add rcx, rcx
    rcx = v4002;

    // 0x141d54d42: add r8, rbx
    r8 = v4017;

    // 0x141d54d45: mov rdi, r8
    rdi = v4019;

    // 0x141d54d48: sub r8, rcx
    r8 = v4019;

    // 0x141d54d80: imul rdx, qword ptr [rbp - 0x20]
    rdx = v4086;

    // 0x141d54d8f: mov rax, r13
    rax = v3927;

    // 0x141d54db9: mov rax, r10
    rax = v4046;

    // 0x141d54e1e: imul rcx, qword ptr [rbp - 0x40]
    rcx = v4317;

    // 0x141d54e26: mov rcx, qword ptr [rbp - 0x90]
    rcx = v2673;

    // 0x141d54e2d: mov r12, qword ptr [rcx]
    r12 = v2710;

    // 0x141d54e37: mov rdx, qword ptr [rcx + 8]
    rdx = v2048;

    // 0x141d54e42: mov rdx, qword ptr [rcx + 0x50]
    rdx = v2054;

    // 0x141d54e4a: mov r13, qword ptr [rcx + 0x88]
    r13 = v2058;

    // 0x141d54e51: mov rdx, qword ptr [rcx + 0xc0]
    rdx = v2390;

    // 0x141d54e5f: mov rdx, qword ptr [rcx + 0x150]
    rdx = v2403;

    // 0x141d54e6d: mov rdx, qword ptr [rcx + 0x158]
    rdx = v2059;

    // 0x141d54e7b: mov r11, qword ptr [rcx + 0x170]
    r11 = v2049;

    // 0x141d54e82: mov rcx, qword ptr [rcx + 0x198]
    rcx = v2729;

    // 0x141d54e8d: mov rcx, qword ptr [rbp - 0x60]
    rcx = v3378;

    // 0x141d54e95: mov rdx, qword ptr [rbp - 0x88]
    rdx = v2811;

    // 0x141d54ea9: mov r9, qword ptr [rbp - 0x58]
    r9 = v2870;

    // 0x141d54ec7: mov r8, qword ptr [rbp - 0x50]
    r8 = v2949;

    // 0x141d54ef4: mov rax, r10
    rax = v4579;

    // 0x141d54efa: mov rbx, qword ptr [rbp - 0x20]
    rbx = v3051;

    // 0x141d54efe: imul rax, rbx
    rax = v4583;

    // 0x141d54f09: mov rsi, rdx
    rsi = v4465;

    // 0x141d54f1b: mov rdx, rcx
    rdx = v4636;

    // 0x141d54f46: mov rax, r10
    rax = v4579;

    // 0x141d54f4c: imul rax, rbx
    rax = v4719;

    // 0x141d54f69: mov rdx, rcx
    rdx = v4768;

    // 0x141d54f9a: mov rax, r10
    rax = v4579;

    // 0x141d54fa0: imul rax, rbx
    rax = v4860;

    // 0x141d54fb3: mov rsi, r9
    rsi = v4486;

    // 0x141d54fb8: mov rcx, rsi
    rcx = v4902;

    // 0x141d54fdc: mov r14, rdx
    r14 = v4971;

    // 0x141d54fed: mov rdx, r11
    rdx = v4437;

    // 0x141d54ff0: xor rdx, rax
    rdx = t1;

    // 0x141d54ff3: imul rdx, rax
    rdx = t2;

    // 0x141d54ff7: mov rcx, rdx
    rcx = v5002;

    // 0x141d54ffa: shr rcx, 0x3c
    rcx = t3;

    // 0x141d54ffe: mov rsi, rdx
    rsi = v5002;

    // 0x141d55001: shr rsi, 0x20
    rsi = t4;

    // 0x141d55005: shr rsi, cl
    rsi = t5;

    // 0x141d55008: xor rsi, rdx
    rsi = t6;

    // 0x141d55015: mov r8, r11
    r8 = v4437;

    // 0x141d55018: xor r8, rdi
    r8 = t7;

    // 0x141d5501b: imul r8, rdi
    r8 = t8;

    // 0x141d5501f: mov rcx, r8
    rcx = v5049;

    // 0x141d55022: shr rcx, 0x3c
    rcx = t9;

    // 0x141d55026: mov rdx, r8
    rdx = v5049;

    // 0x141d55029: shr rdx, 0x20
    rdx = t10;

    // 0x141d5502d: shr rdx, cl
    rdx = t11;

    // 0x141d55030: imul rsi, rax
    rsi = t12;

    // 0x141d55034: xor rdx, r8
    rdx = t13;

    // 0x141d55037: imul rdx, rdi
    rdx = t14;

    // 0x141d5503b: xor rsi, rdx
    rsi = t15;

    // 0x141d55048: mov r8, r11
    r8 = v4437;

    // 0x141d5504b: xor r8, rdi
    r8 = t16;

    // 0x141d5504e: imul r8, rdi
    r8 = t17;

    // 0x141d55052: mov rcx, r8
    rcx = v5111;

    // 0x141d55055: shr rcx, 0x3c
    rcx = t18;

    // 0x141d55059: mov r9, r8
    r9 = v5111;

    // 0x141d5505c: shr r9, 0x20
    r9 = t19;

    // 0x141d55060: shr r9, cl
    r9 = t20;

    // 0x141d5506d: add rax, rsi
    rax = t21;

    // 0x141d55070: xor r9, r8
    r9 = t22;

    // 0x141d55073: imul r9, rdi
    r9 = t23;

    // 0x141d55077: xor r9, rdx
    r9 = t24;

    // 0x141d55084: xor rdi, r9
    rdi = t25;

    // 0x141d55091: mov r8, r11
    r8 = v4437;

    // 0x141d55094: xor r8, rsi
    r8 = t26;

    // 0x141d55097: imul r8, rsi
    r8 = t27;

    // 0x141d5509b: mov rcx, r8
    rcx = v5188;

    // 0x141d5509e: shr rcx, 0x3c
    rcx = t28;

    // 0x141d550a2: mov r9, r8
    r9 = v5188;

    // 0x141d550a5: shr r9, 0x20
    r9 = t29;

    // 0x141d550a9: shr r9, cl
    r9 = t30;

    // 0x141d550ac: xor r9, r8
    r9 = t31;

    // 0x141d550af: imul r9, rsi
    r9 = t32;

    // 0x141d550b3: xor r9, rdx
    r9 = t33;

    // 0x141d550c0: xor rcx, r9
    rcx = t34;

    // 0x141d550c6: imul r10, rbx
    r10 = v5244;

    // 0x141d550d3: or rcx, rdi
    rcx = t35;

    // 0x141d550d6: sete sil
    rsi = t36;

    // 0x141d550e4: xor r11, rdi
    r11 = t37;

    // 0x141d550e7: imul r11, rdi
    r11 = t38;

    // 0x141d550eb: mov rcx, r11
    rcx = v5292;

    // 0x141d550ee: shr rcx, 0x3c
    rcx = t39;

    // 0x141d550f2: mov r9, r11
    r9 = v5292;

    // 0x141d550f5: shr r9, 0x20
    r9 = t40;

    // 0x141d550f9: shr r9, cl
    r9 = t41;

    // 0x141d550fc: xor r9, r11
    r9 = t42;

    // 0x141d550ff: imul r9, rdi
    r9 = t43;

    // 0x141d55103: xor r9, rdx
    r9 = t44;

    // 0x141d55116: sete r14b
    r14 = t45;

    // 0x141d5511a: and r14d, esi
    r14 = t46;

    // 0x141d55127: mov rdi, r13
    rdi = v4396;

    // 0x141d5512a: xor rdi, rdx
    rdi = t47;

    // 0x141d5512d: imul rdi, rdx
    rdi = t48;

    // 0x141d55131: mov rcx, rdi
    rcx = v5377;

    // 0x141d55134: shr rcx, 0x3c
    rcx = t49;

    // 0x141d55138: mov rsi, rdi
    rsi = v5377;

    // 0x141d5513b: shr rsi, 0x20
    rsi = t50;

    // 0x141d5513f: shr rsi, cl
    rsi = t51;

    // 0x141d55142: imul r14, rax
    r14 = t52;

    // 0x141d55146: xor rsi, rdi
    rsi = t53;

    // 0x141d55149: imul rsi, rdx
    rsi = t54;

    // 0x141d55157: mov rdi, r13
    rdi = v4396;

    // 0x141d5515a: xor rdi, rdx
    rdi = t55;

    // 0x141d5515d: imul rdi, rdx
    rdi = t56;

    // 0x141d55161: mov rcx, rdi
    rcx = v5432;

    // 0x141d55164: shr rcx, 0x3c
    rcx = t57;

    // 0x141d55168: mov rax, rdi
    rax = v5432;

    // 0x141d5516b: shr rax, 0x20
    rax = t58;

    // 0x141d5516f: shr rax, cl
    rax = t59;

    // 0x141d55172: xor rax, rdi
    rax = t60;

    // 0x141d55175: imul rax, rdx
    rax = t61;

    // 0x141d55179: xor rsi, rax
    rsi = t62;

    // 0x141d55186: xor rdx, rsi
    rdx = t63;

    // 0x141d55193: mov r9, r13
    r9 = v4396;

    // 0x141d55196: xor r9, rdi
    r9 = t64;

    // 0x141d55199: imul r9, rdi
    r9 = t65;

    // 0x141d5519d: mov rcx, r9
    rcx = v5499;

    // 0x141d551a0: shr rcx, 0x3c
    rcx = t66;

    // 0x141d551a4: mov rsi, r9
    rsi = v5499;

    // 0x141d551a7: shr rsi, 0x20
    rsi = t67;

    // 0x141d551ab: shr rsi, cl
    rsi = t68;

    // 0x141d551ae: xor rsi, r9
    rsi = t69;

    // 0x141d551b1: imul rsi, rdi
    rsi = t70;

    // 0x141d551b5: xor rsi, rax
    rsi = t71;

    // 0x141d551c2: mov r9, r13
    r9 = v4396;

    // 0x141d551cc: xor r9, rdi
    r9 = t72;

    // 0x141d551cf: imul r9, rdi
    r9 = t73;

    // 0x141d551d3: mov rcx, r9
    rcx = v5568;

    // 0x141d551d6: shr rcx, 0x3c
    rcx = t74;

    // 0x141d551da: mov r10, r9
    r10 = v5568;

    // 0x141d551dd: shr r10, 0x20
    r10 = t75;

    // 0x141d551e1: shr r10, cl
    r10 = t76;

    // 0x141d551ee: xor rcx, rsi
    rcx = t77;

    // 0x141d551f1: or rcx, rdx
    rcx = t78;

    // 0x141d551f4: xor r10, r9
    r10 = t79;

    // 0x141d551f7: imul r10, rdi
    r10 = t80;

    // 0x141d551fb: xor r10, rax
    r10 = t81;

    // 0x141d55208: xor rdx, r10
    rdx = t82;

    // 0x141d5520b: mov rsi, rbx
    rsi = v4591;

    // 0x141d5520e: mov r8, qword ptr [rbp - 0x80]
    r8 = v2807;

    // 0x141d5521f: sub r9, r14
    r9 = t83;

    // 0x141d55222: add r9, 0x3bbb4
    r9 = t84;

    // 0x141d55230: imul r9, rdi
    r9 = v5661;

    // 0x141d55238: or rdx, rcx
    rdx = t85;

    // 0x141d55240: sete cl
    rcx = t86;

    // 0x141d55243: and ecx, esi
    rcx = t87;

    // 0x141d55245: mov rbx, rcx
    rbx = v5709;

    // 0x141d55259: xor r13, rdx
    r13 = t88;

    // 0x141d5525c: imul r13, rdx
    r13 = t89;

    // 0x141d55260: mov rcx, r13
    rcx = v5738;

    // 0x141d55263: shr rcx, 0x3c
    rcx = t90;

    // 0x141d55267: mov rdi, r13
    rdi = v5738;

    // 0x141d5526a: shr rdi, 0x20
    rdi = t91;

    // 0x141d5526e: shr rdi, cl
    rdi = t92;

    // 0x141d55271: xor rdi, r13
    rdi = t93;

    // 0x141d55274: imul rdi, rdx
    rdi = t94;

    // 0x141d55278: xor rdi, rax
    rdi = t95;

    // 0x141d5527f: lea rax, [r14 + r12]
    rax = t96;

    // 0x141d55287: add r14, r9
    r14 = t97;

    // 0x141d5528a: mov rax, rdi
    rax = v5778;

    // 0x141d5528d: sub rax, r14
    rax = t98;

    // 0x141d5529a: add r15, rax
    r15 = t99;

    // 0x141d552a7: mov r10, qword ptr [rbp - 0x38]
    r10 = v4439;

    // 0x141d552ab: mov rsi, r10
    rsi = v5839;

    // 0x141d552b5: mov rcx, rsi
    rcx = v5850;

    // 0x141d552bc: mov rax, rsi
    rax = v5850;

    // 0x141d552c3: shr rax, cl
    rax = v5865;

    // 0x141d552d0: mov r9, r10
    r9 = v5839;

    // 0x141d552d3: mov r11, r10
    r11 = v5839;

    // 0x141d552dd: mov rcx, r9
    rcx = v5892;

    // 0x141d552e4: mov r10, r9
    r10 = v5892;

    // 0x141d5530c: mov r10, rcx
    r10 = v5952;

    // 0x141d55320: mov rsi, r11
    rsi = v5883;

    // 0x141d5532a: mov rcx, rsi
    rcx = v5983;

    // 0x141d55331: mov rdi, rsi
    rdi = v5983;

    // 0x141d55359: imul r15, rbx
    r15 = t100;

    // 0x141d55364: mov rsi, qword ptr [rbp - 0x30]
    rsi = v3146;

    // 0x141d5536b: add r14, r15
    r14 = t101;

    // 0x141d55378: sub r15, r14
    r15 = t102;

    // 0x141d55385: imul r15, rcx
    r15 = v6086;

    // 0x141d55389: mov rcx, r10
    rcx = v5959;

    // 0x141d5539f: mov rdi, r11
    rdi = v5883;

    // 0x141d553a9: mov rcx, rdi
    rcx = v6140;

    // 0x141d553b0: mov r10, rdi
    r10 = v6140;

    // 0x141d553e9: mov rdi, r11
    rdi = v5883;

    // 0x141d553f3: mov rcx, rdi
    rcx = v6227;

    // 0x141d553fa: mov r10, rdi
    r10 = v6227;

    // 0x141d55414: sub r10, r14
    r10 = t103;

    // 0x141d55417: sub r10, r15
    r10 = t104;

    // 0x141d55424: add r11, r10
    r11 = t105;

    // 0x141d55431: mov r12, qword ptr [rbp - 0x10]
    r12 = v4383;

    // 0x141d55435: mov r10, r12
    r10 = v6311;

    // 0x141d55438: xor r10, rax
    r10 = t106;

    // 0x141d5543b: imul r10, rax
    r10 = t107;

    // 0x141d5543f: mov rcx, r10
    rcx = v6322;

    // 0x141d55442: shr rcx, 0x3c
    rcx = t108;

    // 0x141d55446: mov rdx, r10
    rdx = v6322;

    // 0x141d55449: shr rdx, 0x20
    rdx = t109;

    // 0x141d5544d: shr rdx, cl
    rdx = t110;

    // 0x141d55454: lea rcx, [r15 + r11]
    rcx = v6107;

    // 0x141d5545f: add rcx, r14
    rcx = t111;

    // 0x141d5546c: sub r9, rcx
    r9 = t112;

    // 0x141d5546f: xor rdx, r10
    rdx = t113;

    // 0x141d55472: imul rdx, rax
    rdx = t114;

    // 0x141d55480: mov r10, r12
    r10 = v6311;

    // 0x141d55483: xor r10, rax
    r10 = t115;

    // 0x141d55486: imul r10, rax
    r10 = t116;

    // 0x141d5548a: mov rcx, r10
    rcx = v6408;

    // 0x141d5548d: shr rcx, 0x3c
    rcx = t117;

    // 0x141d55491: mov rbx, r10
    rbx = v6408;

    // 0x141d55494: shr rbx, 0x20
    rbx = t118;

    // 0x141d55498: shr rbx, cl
    rbx = t119;

    // 0x141d5549b: xor rbx, r10
    rbx = t120;

    // 0x141d5549e: imul rbx, rax
    rbx = t121;

    // 0x141d554a2: xor rbx, rdx
    rbx = t122;

    // 0x141d554af: xor rsi, rbx
    rsi = t123;

    // 0x141d554bc: mov rax, r12
    rax = v6311;

    // 0x141d554bf: xor rax, rbx
    rax = t124;

    // 0x141d554c2: imul rax, rbx
    rax = t125;

    // 0x141d554c6: mov rcx, rax
    rcx = v6475;

    // 0x141d554c9: shr rcx, 0x3c
    rcx = t126;

    // 0x141d554cd: mov r10, rax
    r10 = v6475;

    // 0x141d554d0: shr r10, 0x20
    r10 = t127;

    // 0x141d554d4: shr r10, cl
    r10 = t128;

    // 0x141d554d7: xor r10, rax
    r10 = t129;

    // 0x141d554da: imul r10, rbx
    r10 = t130;

    // 0x141d554de: xor r10, rdx
    r10 = t131;

    // 0x141d554eb: mov rax, r12
    rax = v6311;

    // 0x141d554ee: xor rax, rdi
    rax = t132;

    // 0x141d554f1: imul rax, rdi
    rax = t133;

    // 0x141d554f5: mov rcx, rax
    rcx = v6533;

    // 0x141d554f8: shr rcx, 0x3c
    rcx = t134;

    // 0x141d554fc: mov rbx, rax
    rbx = v6533;

    // 0x141d554ff: shr rbx, 0x20
    rbx = t135;

    // 0x141d55503: shr rbx, cl
    rbx = t136;

    // 0x141d55510: xor rcx, r10
    rcx = t137;

    // 0x141d55513: or rcx, rsi
    rcx = t138;

    // 0x141d55516: xor rbx, rax
    rbx = t139;

    // 0x141d55519: imul rbx, rdi
    rbx = t140;

    // 0x141d5551d: xor rbx, rdx
    rbx = t141;

    // 0x141d5552a: xor rax, rbx
    rax = t142;

    // 0x141d5552d: mov rdi, r8
    rdi = v5642;

    // 0x141d55535: mov r8, qword ptr [rbp - 0x40]
    r8 = v3212;

    // 0x141d55547: imul r9, rsi
    r9 = v6378;

    // 0x141d5554e: or rax, rcx
    rax = t143;

    // 0x141d55551: sete r10b
    r10 = t144;

    // 0x141d5555f: mov rdi, r12
    rdi = v6311;

    // 0x141d55562: xor rdi, rsi
    rdi = t145;

    // 0x141d55565: imul rdi, rsi
    rdi = t146;

    // 0x141d55569: mov rcx, rdi
    rcx = v6671;

    // 0x141d5556c: shr rcx, 0x3c
    rcx = t147;

    // 0x141d55570: mov rax, rdi
    rax = v6671;

    // 0x141d55573: shr rax, 0x20
    rax = t148;

    // 0x141d55577: shr rax, cl
    rax = t149;

    // 0x141d5557a: and r10d, r8d
    r10 = t150;

    // 0x141d5557d: xor rax, rdi
    rax = t151;

    // 0x141d55580: imul rax, rsi
    rax = t152;

    // 0x141d55584: xor rax, rdx
    rax = t153;

    // 0x141d5558b: mov rcx, rax
    rcx = v6719;

    // 0x141d5558e: sub rcx, r14
    rcx = t154;

    // 0x141d55591: sub rcx, r15
    rcx = t155;

    // 0x141d55594: sub rcx, r11
    rcx = v6747;

    // 0x141d55597: sub rcx, r9
    rcx = t156;

    // 0x141d555a4: add rdx, rcx
    rdx = t157;

    // 0x141d555a7: mov r12, qword ptr [rbp - 0x28]
    r12 = v5682;

    // 0x141d555ab: add r12, qword ptr [rbp - 0x20]
    r12 = t158;

    // 0x141d555af: add r12, qword ptr [rbp - 0x48]
    r12 = t159;

    // 0x141d555b3: add r12, qword ptr [rbp - 0xa0]
    r12 = t160;

    // 0x141d555ba: add r12, r9
    r12 = t161;

    // 0x141d555bd: imul rdx, r10
    rdx = t162;

    // 0x141d555cb: add r12, rax
    r12 = t163;

    // 0x141d555ce: add r12, rdx
    r12 = t164;

    // 0x141d555d5: or r13, qword ptr [rbp - 0xa8]
    r13 = v6094;

    // 0x141d555ef: mov r15, qword ptr [rbp - 0xb8]
    r15 = v5709;

    // 0x141d555f6: or edx, r15d
    rdx = t165;

    // 0x141d555f9: or edx, r13d
    rdx = t166;

    // 0x141d55600: and r8d, edx
    r8 = t167;

    // 0x141d55603: mov rdx, qword ptr [rbp - 0x108]
    rdx = v4370;

    // 0x141d5560a: mov r13, qword ptr [rbp - 0xd0]
    r13 = v4396;

    // 0x141d55611: sub rdx, r13
    rdx = t168;

    // 0x141d55614: and r8d, 1
    r8 = t169;

    // 0x141d55618: or r8d, r10d
    r8 = t170;

    // 0x141d5561b: imul r8, rdx
    r8 = t171;

    // 0x141d5561f: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v6196;

    // 0x141d5562d: add r8, r13
    r8 = t172;

    // 0x141d55630: mov r9, qword ptr [rbp - 0x38]
    r9 = v4439;

    // 0x141d55634: mov rax, qword ptr [rbp - 0x10]
    rax = v4383;

    // 0x141d55638: sub rax, r9
    rax = t173;

    // 0x141d5563b: mov r11, r10
    r11 = v6701;

    // 0x141d5563e: mov rcx, qword ptr [rbp - 0x30]
    rcx = v6627;

    // 0x141d55642: or r11, rcx
    r11 = t174;

    // 0x141d55645: mov r14b, byte ptr [rbp - 1]
    r14 = t175;

    // 0x141d55653: mov rdx, qword ptr [rbp - 0x68]
    rdx = v4561;

    // 0x141d55657: mov rsi, qword ptr [rbp - 0x60]
    rsi = v4593;

    // 0x141d55663: mov rdx, qword ptr [rbp - 0x100]
    rdx = v4699;

    // 0x141d5566a: mov rdi, qword ptr [rbp - 0xf8]
    rdi = v4727;

    // 0x141d55679: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v4831;

    // 0x141d55680: mov rdi, qword ptr [rbp - 0xe8]
    rdi = v4868;

    // 0x141d5568b: mov rdx, qword ptr [rbp - 0x50]
    rdx = v4971;

    // 0x141d5568f: mov rdi, qword ptr [rbp - 0xd8]
    rdi = v5252;

    // 0x141d5569e: mov rdx, qword ptr [rbp - 0x90]
    rdx = v2673;

    // 0x141d556ac: setne r8b
    r8 = t176;

    // 0x141d556b0: or r8b, r14b
    r8 = t176;

    // 0x141d556b3: and r8b, bl
    r8 = t177;

    // 0x141d556ba: or r8, r11
    r8 = v6979;

    // 0x141d556bd: imul r8, rax
    r8 = t178;

    // 0x141d556c1: add r8, r9
    r8 = t179;

    // 0x141d556c8: mov r8, r13
    r8 = v6916;

    // 0x141d556cb: sub r8, rsi
    r8 = v7131;

    // 0x141d556ce: mov r14, qword ptr [rbp - 0x18]
    r14 = v5669;

    // 0x141d556d2: mov r13, r14
    r13 = v7141;

    // 0x141d556d8: or r13, r10
    r13 = t180;

    // 0x141d556db: mov r11, qword ptr [rbp - 0x48]
    r11 = v6848;

    // 0x141d556df: or r13, r11
    r13 = t181;

    // 0x141d556e2: or r13, r15
    r13 = t182;

    // 0x141d556e5: mov rbx, r15
    rbx = v6886;

    // 0x141d556e8: imul r8, r13
    r8 = t183;

    // 0x141d556ec: add r8, rsi
    r8 = v7177;

    // 0x141d55708: imul r8, r13
    r8 = t184;

    // 0x141d5570c: add r8, qword ptr [rbp - 0x88]
    r8 = t185;

    // 0x141d55724: mov r8, qword ptr [rbp - 0x98]
    r8 = v3281;

    // 0x141d55739: mov r12, r8
    r12 = v7231;

    // 0x141d55747: mov r8, qword ptr [rbp - 0x118]
    r8 = v3894;

    // 0x141d5574e: add r8, r12
    r8 = v7256;

    // 0x141d55751: add r12, qword ptr [rbp - 0x110]
    r12 = v4291;

    // 0x141d55758: imul r8, r14
    r8 = v7258;

    // 0x141d5575c: add r9, r8
    r9 = v7274;

    // 0x141d5576f: mov rsi, r14
    rsi = v7141;

    // 0x141d55772: imul r8, r14
    r8 = v7302;

    // 0x141d55780: imul rsi, rdi
    rsi = v7310;

    // 0x141d55799: mov rdi, rbx
    rdi = v7175;

    // 0x141d5579c: imul rcx, rbx
    rcx = t186;

    // 0x141d557a0: sub rsi, rcx
    rsi = t187;

    // 0x141d557b1: add rbx, rsi
    rbx = t188;

    // 0x141d557b4: imul rbx, r11
    rbx = v7355;

    // 0x141d557b8: or r11, rdi
    r11 = t189;

    // 0x141d557bb: imul r11, r15
    r11 = t190;

    // 0x141d557bf: add r9, r11
    r9 = t191;

    // 0x141d557c2: sub r12, r11
    r12 = t192;

    // 0x141d557c5: sub r15, r11
    r15 = t193;

    // 0x141d557c8: mov r14, qword ptr [rbp - 0x30]
    r14 = v6627;

    // 0x141d557cc: imul r12, r14
    r12 = v7386;

    // 0x141d557d0: add r9, r12
    r9 = t194;

    // 0x141d557d3: sub r15, r12
    r15 = t195;

    // 0x141d557d6: imul r15, r10
    r15 = t196;

    // 0x141d557da: add r15, r9
    r15 = t197;

    // 0x141d557e4: mov r9, qword ptr [rbp - 0x120]
    r9 = v4411;

    // 0x141d557eb: mov rax, qword ptr [rbp - 0x70]
    rax = v7006;

    // 0x141d557ef: sub r9, rax
    r9 = v7447;

    // 0x141d557f2: imul r9, r13
    r9 = t198;

    // 0x141d557f6: add r9, rax
    r9 = v7459;

    // 0x141d55800: mov rsi, qword ptr [rbp - 0x128]
    rsi = v4424;

    // 0x141d55807: mov rax, qword ptr [rbp - 0x10]
    rax = v7023;

    // 0x141d5580b: sub rsi, rax
    rsi = v7482;

    // 0x141d5580e: imul rsi, r13
    rsi = t199;

    // 0x141d55812: add rsi, rax
    rsi = v7494;

    // 0x141d5581c: mov r12, rdx
    r12 = v7059;

    // 0x141d55829: mov rdx, qword ptr [rbp - 0x78]
    rdx = v7046;

    // 0x141d5582d: sub rsi, rdx
    rsi = v7519;

    // 0x141d55830: imul rsi, rdi
    rsi = t200;

    // 0x141d55834: mov r9, qword ptr [rbp - 0xe0]
    r9 = v4357;

    // 0x141d5583b: mov rax, qword ptr [rbp - 0x40]
    rax = v6719;

    // 0x141d5583f: add rax, r9
    rax = t201;

    // 0x141d55842: sub rax, rdx
    rax = v7539;

    // 0x141d55845: add rdx, rsi
    rdx = v7531;

    // 0x141d55848: sub rax, rsi
    rax = t202;

    // 0x141d55855: add rsi, rax
    rsi = t203;

    // 0x141d55858: imul rsi, r10
    rsi = t204;

    // 0x141d5585c: add rsi, rdx
    rsi = t205;

    // 0x141d55875: mov rdx, qword ptr [rbp - 0x58]
    rdx = v5778;

    // 0x141d55879: add rdx, r9
    rdx = t206;

    // 0x141d5587c: sub rdx, rax
    rdx = t207;

    // 0x141d5587f: mov rsi, rdx
    rsi = v7623;

    // 0x141d5588c: add rdx, rsi
    rdx = t208;

    // 0x141d5588f: imul rdx, rdi
    rdx = t209;

    // 0x141d558a0: add rsi, rdx
    rsi = t210;

    // 0x141d558b5: mov rsi, qword ptr [rbp - 0x130]
    rsi = v4398;

    // 0x141d558bf: add rax, qword ptr [rbp - 0x20]
    rax = t211;

    // 0x141d558cb: mov rdx, qword ptr [rbp - 0x18]
    rdx = v7334;

    // 0x141d558cf: sub rdx, rbx
    rdx = t212;

    // 0x141d558dc: add rax, rdx
    rax = t213;

    // 0x141d558df: imul rax, r14
    rax = v7719;

    // 0x141d558e3: sub rdx, rax
    rdx = t214;

    // 0x141d558e6: mov r9, rdx
    r9 = v7731;

    // 0x141d558f3: add rdx, r9
    rdx = t215;

    // 0x141d558f6: imul rdx, r10
    rdx = t216;

    // 0x141d558fd: add r8, rcx
    r8 = t217;

    // 0x141d55900: add r8, rbx
    r8 = t218;

    // 0x141d55903: add r8, rax
    r8 = t219;

    // 0x141d55906: add r8, rdx
    r8 = t220;

    // 0x141d55913: add rax, r8
    rax = t221;

    // 0x141d55916: add rax, qword ptr [rbp - 0x28]
    rax = t222;

    // 0x141d55921: pop rbp
    rbp = v2057;

    // 0x140465146: mov rsp, r12
    rsp = v7517;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6955;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v2050;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v7112;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v7181;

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
    rax = v7428;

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
    rbx = v7463;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v7498;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v2049;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140465156: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t223;
    *(uint8_t*)0x7fff001fee4e = t224;
    *(uint8_t*)0x7fff001fee4d = t225;
    *(uint8_t*)0x7fff001fee4c = t226;
    *(uint8_t*)0x7fff001fee4b = t227;
    *(uint8_t*)0x7fff001fee4a = t228;
    *(uint8_t*)0x7fff001fee49 = t229;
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
    *(uint8_t*)0x7fff001fee77 = t230;
    *(uint8_t*)0x7fff001fee76 = t231;
    *(uint8_t*)0x7fff001fee75 = t232;
    *(uint8_t*)0x7fff001fee74 = t233;
    *(uint8_t*)0x7fff001fee73 = t234;
    *(uint8_t*)0x7fff001fee72 = t235;
    *(uint8_t*)0x7fff001fee71 = t236;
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
    *(uint8_t*)0x7fff001fee97 = t237;
    *(uint8_t*)0x7fff001fee96 = t238;
    *(uint8_t*)0x7fff001fee95 = t239;
    *(uint8_t*)0x7fff001fee94 = t240;
    *(uint8_t*)0x7fff001fee93 = t241;
    *(uint8_t*)0x7fff001fee92 = t242;
    *(uint8_t*)0x7fff001fee91 = t243;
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
    *(uint8_t*)0x7fff001feecf = t244;
    *(uint8_t*)0x7fff001feece = t245;
    *(uint8_t*)0x7fff001feecd = t246;
    *(uint8_t*)0x7fff001feecc = t247;
    *(uint8_t*)0x7fff001feecb = t248;
    *(uint8_t*)0x7fff001feeca = t249;
    *(uint8_t*)0x7fff001feec9 = t250;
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
    *(uint8_t*)0x7fff001fee27 = t251;
    *(uint8_t*)0x7fff001fee26 = t252;
    *(uint8_t*)0x7fff001fee25 = t253;
    *(uint8_t*)0x7fff001fee24 = t254;
    *(uint8_t*)0x7fff001fee23 = t255;
    *(uint8_t*)0x7fff001fee22 = t256;
    *(uint8_t*)0x7fff001fee21 = t257;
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
    *(uint8_t*)0x7fff001fef2f = t258;
    *(uint8_t*)0x7fff001fef2e = t259;
    *(uint8_t*)0x7fff001fef2d = t260;
    *(uint8_t*)0x7fff001fef2c = t261;
    *(uint8_t*)0x7fff001fef2b = t262;
    *(uint8_t*)0x7fff001fef2a = t263;
    *(uint8_t*)0x7fff001fef29 = t264;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t265;
    *(uint8_t*)0x7fff001fef3e = t266;
    *(uint8_t*)0x7fff001fef3d = t267;
    *(uint8_t*)0x7fff001fef3c = t268;
    *(uint8_t*)0x7fff001fef3b = t269;
    *(uint8_t*)0x7fff001fef3a = t270;
    *(uint8_t*)0x7fff001fef39 = t271;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t272;
    *(uint8_t*)0x7fff001fef46 = t273;
    *(uint8_t*)0x7fff001fef45 = t274;
    *(uint8_t*)0x7fff001fef44 = t275;
    *(uint8_t*)0x7fff001fef43 = t276;
    *(uint8_t*)0x7fff001fef42 = t277;
    *(uint8_t*)0x7fff001fef41 = t278;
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
    *(uint8_t*)0x7fff001fef67 = t279;
    *(uint8_t*)0x7fff001fef66 = t280;
    *(uint8_t*)0x7fff001fef65 = t281;
    *(uint8_t*)0x7fff001fef64 = t282;
    *(uint8_t*)0x7fff001fef63 = t283;
    *(uint8_t*)0x7fff001fef62 = t284;
    *(uint8_t*)0x7fff001fef61 = t285;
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
    *(uint8_t*)0x7fff001fef97 = t286;
    *(uint8_t*)0x7fff001fef96 = t287;
    *(uint8_t*)0x7fff001fef95 = t288;
    *(uint8_t*)0x7fff001fef94 = t289;
    *(uint8_t*)0x7fff001fef93 = t290;
    *(uint8_t*)0x7fff001fef92 = t291;
    *(uint8_t*)0x7fff001fef91 = t292;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t293;
    *(uint8_t*)0x7fff001fef9e = t294;
    *(uint8_t*)0x7fff001fef9d = t295;
    *(uint8_t*)0x7fff001fef9c = t296;
    *(uint8_t*)0x7fff001fef9b = t297;
    *(uint8_t*)0x7fff001fef9a = t298;
    *(uint8_t*)0x7fff001fef99 = t299;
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
    *(uint8_t*)0x7fff001fefb7 = t300;
    *(uint8_t*)0x7fff001fefb6 = t301;
    *(uint8_t*)0x7fff001fefb5 = t302;
    *(uint8_t*)0x7fff001fefb4 = t303;
    *(uint8_t*)0x7fff001fefb3 = t304;
    *(uint8_t*)0x7fff001fefb2 = t305;
    *(uint8_t*)0x7fff001fefb1 = t306;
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

    // 0x14040fb92: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14137e1a1: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14137e1af: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x14137e1c4: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x141d549c7: push rbp
    *(uint8_t*)0x7fff001fee37 = t279;
    *(uint8_t*)0x7fff001fee36 = t280;
    *(uint8_t*)0x7fff001fee35 = t281;
    *(uint8_t*)0x7fff001fee34 = t282;
    *(uint8_t*)0x7fff001fee33 = t283;
    *(uint8_t*)0x7fff001fee32 = t284;
    *(uint8_t*)0x7fff001fee31 = t285;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141d549f0: mov qword ptr [rbp - 0x138], rdx
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x7f;
    *(uint8_t*)0x7fff001fecfc = 0xff;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x1f;
    *(uint8_t*)0x7fff001fecf9 = 0xf0;
    *(uint64_t*)0x7fff001fecf8 = v2805;

    // 0x141d54a03: mov dword ptr [rbp - 0x28], eax
    *(uint32_t*)0x7fff001fee08 = 0x3fe9000;

    // 0x141d54a13: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = 0x6d;
    *(uint8_t*)0x7fff001fedae = 0xcd;
    *(uint8_t*)0x7fff001fedad = 0xc4;
    *(uint8_t*)0x7fff001fedac = 0xa0;
    *(uint8_t*)0x7fff001fedab = 0xa3;
    *(uint8_t*)0x7fff001fedaa = 0xfe;
    *(uint8_t*)0x7fff001feda9 = 0x90;
    *(uint64_t*)0x7fff001feda8 = v2811;

    // 0x141d54a1e: mov qword ptr [rbp - 0x58], r8
    *(uint64_t*)0x7fff001fedd8 = v2870;

    // 0x141d54a2a: mov dword ptr [rbp - 0x68], eax
    *(uint32_t*)0x7fff001fedc8 = 0x3712828;

    // 0x141d54a2d: cmp r14d, r10d
    *(bytes<0>*)<sym> = 0x40;

    // 0x141d54a48: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v2949;

    // 0x141d54a4c: cmp ecx, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141d54a76: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x6afa79115d547643;

    // 0x141d54a7c: mov dword ptr [rbp - 0x78], ecx
    *(uint32_t*)0x7fff001fedb8 = 0x0;

    // 0x141d54a8b: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x6afa79115d547644;

    // 0x141d54a94: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v3051;

    // 0x141d54acc: cmp rdi, rdx
    *(bytes<0>*)<sym> = 0x36a901788a4a9dd5;

    // 0x141d54acf: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x141d54adf: cmp rdi, rdx
    *(bytes<0>*)<sym> = 0x36a901788a4a9dd6;

    // 0x141d54ae6: mov qword ptr [rbp - 0x30], rsi
    *(uint64_t*)0x7fff001fee00 = v3146;

    // 0x141d54b05: cmp rdi, rsi
    *(bytes<0>*)<sym> = 0xf367c3e8214d555;

    // 0x141d54b19: cmp rdi, rsi
    *(bytes<0>*)<sym> = 0xf367c3e8214d556;

    // 0x141d54b20: mov qword ptr [rbp - 0x40], r8
    *(uint64_t*)0x7fff001fedf0 = v3212;

    // 0x141d54b34: mov qword ptr [rbp - 0x80], rdi
    *(uint8_t*)0x7fff001fedb7 = 0xeb;
    *(uint8_t*)0x7fff001fedb6 = 0xd9;
    *(uint8_t*)0x7fff001fedb5 = 0x1a;
    *(uint8_t*)0x7fff001fedb4 = 0xe0;
    *(uint8_t*)0x7fff001fedb3 = 0x51;
    *(uint8_t*)0x7fff001fedb2 = 0xa6;
    *(uint8_t*)0x7fff001fedb1 = 0x1f;
    *(uint64_t*)0x7fff001fedb0 = v2807;

    // 0x141d54b56: mov qword ptr [rbp - 0x98], rdx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v3281;

    // 0x141d54b92: mov qword ptr [rbp - 0x38], r11
    *(uint64_t*)0x7fff001fedf8 = v3345;

    // 0x141d54ba3: mov qword ptr [rbp - 0x60], rax
    *(uint64_t*)0x7fff001fedd0 = v3378;

    // 0x141d54bb4: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v3395;

    // 0x141d54beb: mov qword ptr [rbp - 0x90], r12
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x7f;
    *(uint8_t*)0x7fff001feda4 = 0xff;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x1f;
    *(uint8_t*)0x7fff001feda1 = 0xee;
    *(uint64_t*)0x7fff001feda0 = v2673;

    // 0x141d54c0d: mov dword ptr [rbp - 0x10], ecx
    *(uint32_t*)0x7fff001fee20 = 0x0;

    // 0x141d54c1d: cmp r12d, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x141d54c23: cmp eax, r10d
    *(bytes<0>*)<sym> = 0x3340ae;

    // 0x141d54c7c: cmp qword ptr [rbp - 0x38], r11
    *(bytes<0>*)<sym> = v3345;

    // 0x141d54c84: cmp rbx, r11
    *(bytes<0>*)<sym> = v3422;

    // 0x141d54ca5: test r15d, 0x3fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141d54cb4: cmp r10d, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141d54cc0: cmp r13d, dword ptr [rbp - 0x10]
    *(bytes<0>*)<sym> = 0x303e55;

    // 0x141d54ce5: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = 0xe5;
    *(uint8_t*)0x7fff001fed1e = 0xed;
    *(uint8_t*)0x7fff001fed1d = 0x4c;
    *(uint8_t*)0x7fff001fed1c = 0xf;
    *(uint8_t*)0x7fff001fed1b = 0x95;
    *(uint8_t*)0x7fff001fed1a = 0x73;
    *(uint8_t*)0x7fff001fed19 = 0x40;
    *(uint64_t*)0x7fff001fed18 = v3894;

    // 0x141d54d0b: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v3943;

    // 0x141d54d88: cmp r8, rdi
    *(bytes<0>*)<sym> = 0x0;

    // 0x141d54dc3: cmp qword ptr [rbp - 0x10], r12
    *(bytes<0>*)<sym> = v3943;

    // 0x141d54dcb: cmp r10, r12
    *(bytes<0>*)<sym> = v4046;

    // 0x141d54dec: cmp rdi, rbx
    *(bytes<0>*)<sym> = v4062;

    // 0x141d54e00: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = 0xb4;
    *(uint8_t*)0x7fff001fed26 = 0x73;
    *(uint8_t*)0x7fff001fed25 = 0xee;
    *(uint8_t*)0x7fff001fed24 = 0x7a;
    *(uint8_t*)0x7fff001fed23 = 0xc7;
    *(uint8_t*)0x7fff001fed22 = 0xc8;
    *(uint8_t*)0x7fff001fed21 = 0xba;
    *(uint64_t*)0x7fff001fed20 = v4291;

    // 0x141d54e30: mov qword ptr [rbp - 0xe0], r12
    *(uint8_t*)0x7fff001fed57 = 0x5f;
    *(uint8_t*)0x7fff001fed56 = 0x9a;
    *(uint8_t*)0x7fff001fed55 = 0xca;
    *(uint8_t*)0x7fff001fed54 = 0xfe;
    *(uint8_t*)0x7fff001fed53 = 0x71;
    *(uint8_t*)0x7fff001fed52 = 0x7a;
    *(uint8_t*)0x7fff001fed51 = 0xda;
    *(uint64_t*)0x7fff001fed50 = v4357;

    // 0x141d54e3b: mov qword ptr [rbp - 0x108], rdx
    *(uint8_t*)0x7fff001fed2f = t307;
    *(uint8_t*)0x7fff001fed2e = t308;
    *(uint8_t*)0x7fff001fed2d = t309;
    *(uint8_t*)0x7fff001fed2c = t310;
    *(uint8_t*)0x7fff001fed2b = t311;
    *(uint8_t*)0x7fff001fed2a = t312;
    *(uint8_t*)0x7fff001fed29 = t313;
    *(uint64_t*)0x7fff001fed28 = v4370;

    // 0x141d54e46: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = t314;
    *(uint8_t*)0x7fff001fee26 = t315;
    *(uint8_t*)0x7fff001fee25 = t316;
    *(uint8_t*)0x7fff001fee24 = t317;
    *(uint8_t*)0x7fff001fee23 = t318;
    *(uint8_t*)0x7fff001fee22 = t319;
    *(uint8_t*)0x7fff001fee21 = t320;
    *(uint64_t*)0x7fff001fee20 = v4383;

    // 0x141d54e58: mov qword ptr [rbp - 0x130], rdx
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x1;
    *(uint8_t*)0x7fff001fed03 = 0x40;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x3d;
    *(uint64_t*)0x7fff001fed00 = v4398;

    // 0x141d54e66: mov qword ptr [rbp - 0x120], rdx
    *(uint8_t*)0x7fff001fed17 = t321;
    *(uint8_t*)0x7fff001fed16 = t322;
    *(uint8_t*)0x7fff001fed15 = t323;
    *(uint8_t*)0x7fff001fed14 = t324;
    *(uint8_t*)0x7fff001fed13 = t325;
    *(uint8_t*)0x7fff001fed12 = t326;
    *(uint8_t*)0x7fff001fed11 = t327;
    *(uint64_t*)0x7fff001fed10 = v4411;

    // 0x141d54e74: mov qword ptr [rbp - 0x128], rdx
    *(uint8_t*)0x7fff001fed0f = t328;
    *(uint8_t*)0x7fff001fed0e = t329;
    *(uint8_t*)0x7fff001fed0d = t330;
    *(uint8_t*)0x7fff001fed0c = t331;
    *(uint8_t*)0x7fff001fed0b = t332;
    *(uint8_t*)0x7fff001fed0a = t333;
    *(uint8_t*)0x7fff001fed09 = t334;
    *(uint64_t*)0x7fff001fed08 = v4424;

    // 0x141d54e89: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0xb8;
    *(uint8_t*)0x7fff001fedfe = 0xae;
    *(uint8_t*)0x7fff001fedfd = 0xcb;
    *(uint8_t*)0x7fff001fedfc = 0xc;
    *(uint8_t*)0x7fff001fedfb = 0x43;
    *(uint8_t*)0x7fff001fedfa = 0x7b;
    *(uint8_t*)0x7fff001fedf9 = 0xc8;
    *(uint64_t*)0x7fff001fedf8 = v4439;

    // 0x141d54e91: mov qword ptr [rcx + r14], rax
    *(uint8_t*)0x7fff001ff00f = 0xb4;
    *(uint8_t*)0x7fff001ff00e = 0x73;
    *(uint8_t*)0x7fff001ff00d = 0xee;
    *(uint8_t*)0x7fff001ff00c = 0x7a;
    *(uint8_t*)0x7fff001ff00b = 0xc7;
    *(uint8_t*)0x7fff001ff00a = 0xc8;
    *(uint8_t*)0x7fff001ff009 = 0xba;
    *(uint64_t*)0x7fff001ff008 = v4347;

    // 0x141d54ea6: cmp esi, dword ptr [rbp - 0x28]
    *(bytes<0>*)<sym> = 0x48;

    // 0x141d54ec4: cmp ecx, dword ptr [rbp - 0x68]
    *(bytes<0>*)<sym> = 0x0;

    // 0x141d54ee9: mov qword ptr [rbp - 0x68], rsi
    *(uint8_t*)0x7fff001fedcf = 0x6d;
    *(uint8_t*)0x7fff001fedce = 0xcd;
    *(uint8_t*)0x7fff001fedcd = 0xc4;
    *(uint8_t*)0x7fff001fedcc = 0xa0;
    *(uint8_t*)0x7fff001fedcb = 0xa3;
    *(uint8_t*)0x7fff001fedca = 0xfe;
    *(uint8_t*)0x7fff001fedc9 = 0x90;
    *(uint64_t*)0x7fff001fedc8 = v4561;

    // 0x141d54f02: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0x92;
    *(uint8_t*)0x7fff001fedd6 = 0x32;
    *(uint8_t*)0x7fff001fedd5 = 0xbb;
    *(uint8_t*)0x7fff001fedd4 = 0x5e;
    *(uint8_t*)0x7fff001fedd3 = 0x5c;
    *(uint8_t*)0x7fff001fedd2 = 0x21;
    *(uint8_t*)0x7fff001fedd1 = 0x5c;
    *(uint64_t*)0x7fff001fedd0 = v4593;

    // 0x141d54f11: cmp edi, 0x50
    *(bytes<0>*)<sym> = 0x3fe9000;

    // 0x141d54f27: test ecx, 0x3ffffff
    *(bytes<0>*)<sym> = 0x3712828;

    // 0x141d54f3f: mov qword ptr [rbp - 0x100], rdi
    *(uint8_t*)0x7fff001fed37 = 0x6d;
    *(uint8_t*)0x7fff001fed36 = 0xcd;
    *(uint8_t*)0x7fff001fed35 = 0xc4;
    *(uint8_t*)0x7fff001fed34 = 0xa0;
    *(uint8_t*)0x7fff001fed33 = 0xa3;
    *(uint8_t*)0x7fff001fed32 = 0xfe;
    *(uint8_t*)0x7fff001fed31 = 0x90;
    *(uint64_t*)0x7fff001fed30 = v4699;

    // 0x141d54f50: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = 0x92;
    *(uint8_t*)0x7fff001fed3e = 0x32;
    *(uint8_t*)0x7fff001fed3d = 0xbb;
    *(uint8_t*)0x7fff001fed3c = 0x5e;
    *(uint8_t*)0x7fff001fed3b = 0x5c;
    *(uint8_t*)0x7fff001fed3a = 0x21;
    *(uint8_t*)0x7fff001fed39 = 0x5c;
    *(uint64_t*)0x7fff001fed38 = v4727;

    // 0x141d54f5f: cmp edi, 0x58
    *(bytes<0>*)<sym> = 0x3fe9000;

    // 0x141d54f75: test ecx, 0x3ffffff
    *(bytes<0>*)<sym> = 0x3712828;

    // 0x141d54f8d: mov qword ptr [rbp - 0xf0], rdi
    *(uint8_t*)0x7fff001fed47 = 0x6d;
    *(uint8_t*)0x7fff001fed46 = 0xcd;
    *(uint8_t*)0x7fff001fed45 = 0xc4;
    *(uint8_t*)0x7fff001fed44 = 0xa0;
    *(uint8_t*)0x7fff001fed43 = 0xa3;
    *(uint8_t*)0x7fff001fed42 = 0xfe;
    *(uint8_t*)0x7fff001fed41 = 0x90;
    *(uint64_t*)0x7fff001fed40 = v4831;

    // 0x141d54fa4: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = 0x92;
    *(uint8_t*)0x7fff001fed4e = 0x32;
    *(uint8_t*)0x7fff001fed4d = 0xbb;
    *(uint8_t*)0x7fff001fed4c = 0x5e;
    *(uint8_t*)0x7fff001fed4b = 0x5c;
    *(uint8_t*)0x7fff001fed4a = 0x21;
    *(uint8_t*)0x7fff001fed49 = 0x5c;
    *(uint64_t*)0x7fff001fed48 = v4868;

    // 0x141d54fad: cmp edx, 0x60
    *(bytes<0>*)<sym> = 0x3fe9000;

    // 0x141d54fc4: test esi, 0x3ffffff
    *(bytes<0>*)<sym> = 0x3712828;

    // 0x141d54fdf: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = 0x6d;
    *(uint8_t*)0x7fff001fede6 = 0xcd;
    *(uint8_t*)0x7fff001fede5 = 0xc4;
    *(uint8_t*)0x7fff001fede4 = 0xa0;
    *(uint8_t*)0x7fff001fede3 = 0xa3;
    *(uint8_t*)0x7fff001fede2 = 0xfe;
    *(uint8_t*)0x7fff001fede1 = 0x90;
    *(uint64_t*)0x7fff001fede0 = v4971;

    // 0x141d550ca: mov qword ptr [rbp - 0xd8], r10
    *(uint8_t*)0x7fff001fed5f = 0x92;
    *(uint8_t*)0x7fff001fed5e = 0x32;
    *(uint8_t*)0x7fff001fed5d = 0xbb;
    *(uint8_t*)0x7fff001fed5c = 0x5e;
    *(uint8_t*)0x7fff001fed5b = 0x5c;
    *(uint8_t*)0x7fff001fed5a = 0x21;
    *(uint8_t*)0x7fff001fed59 = 0x5c;
    *(uint64_t*)0x7fff001fed58 = v5252;

    // 0x141d55113: cmp r9, rcx
    *(bytes<0>*)<sym> = t335;

    // 0x141d5511a: and r14d, esi
    *(bytes<0>*)<sym> = t336;

    // 0x141d551c5: mov qword ptr [rbp - 0xd0], r13
    *(uint8_t*)0x7fff001fed67 = t337;
    *(uint8_t*)0x7fff001fed66 = t338;
    *(uint8_t*)0x7fff001fed65 = t339;
    *(uint8_t*)0x7fff001fed64 = t340;
    *(uint8_t*)0x7fff001fed63 = t341;
    *(uint8_t*)0x7fff001fed62 = t342;
    *(uint8_t*)0x7fff001fed61 = t343;
    *(uint64_t*)0x7fff001fed60 = v4396;

    // 0x141d5522c: mov qword ptr [rbp - 0x18], rdi
    *(uint64_t*)0x7fff001fee18 = v5669;

    // 0x141d55234: mov qword ptr [rbp - 0x28], r9
    *(uint8_t*)0x7fff001fee0f = t344;
    *(uint8_t*)0x7fff001fee0e = t345;
    *(uint8_t*)0x7fff001fee0d = t346;
    *(uint8_t*)0x7fff001fee0c = t347;
    *(uint8_t*)0x7fff001fee0b = t348;
    *(uint8_t*)0x7fff001fee0a = t349;
    *(uint8_t*)0x7fff001fee09 = t350;
    *(uint64_t*)0x7fff001fee08 = v5682;

    // 0x141d55243: and ecx, esi
    *(bytes<0>*)<sym> = t351;

    // 0x141d55248: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = t352;
    *(uint8_t*)0x7fff001fed7e = t353;
    *(uint8_t*)0x7fff001fed7d = t354;
    *(uint8_t*)0x7fff001fed7c = t355;
    *(uint8_t*)0x7fff001fed7b = t356;
    *(uint8_t*)0x7fff001fed7a = t357;
    *(uint8_t*)0x7fff001fed79 = t358;
    *(uint64_t*)0x7fff001fed78 = v5709;

    // 0x141d5527b: mov qword ptr [rbp - 0x58], rdi
    *(uint8_t*)0x7fff001feddf = t359;
    *(uint8_t*)0x7fff001fedde = t360;
    *(uint8_t*)0x7fff001feddd = t361;
    *(uint8_t*)0x7fff001feddc = t362;
    *(uint8_t*)0x7fff001feddb = t363;
    *(uint8_t*)0x7fff001fedda = t364;
    *(uint8_t*)0x7fff001fedd9 = t365;
    *(uint64_t*)0x7fff001fedd8 = v5778;

    // 0x141d55283: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t366;
    *(uint8_t*)0x7fff001fee16 = t367;
    *(uint8_t*)0x7fff001fee15 = t368;
    *(uint8_t*)0x7fff001fee14 = t369;
    *(uint8_t*)0x7fff001fee13 = t370;
    *(uint8_t*)0x7fff001fee12 = t371;
    *(uint8_t*)0x7fff001fee11 = t372;
    *(uint64_t*)0x7fff001fee10 = v5796;

    // 0x141d5530f: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = 0xc1;
    *(uint8_t*)0x7fff001fed6e = 0xf9;
    *(uint8_t*)0x7fff001fed6d = 0x19;
    *(uint8_t*)0x7fff001fed6c = 0x7;
    *(uint8_t*)0x7fff001fed6b = 0xec;
    *(uint8_t*)0x7fff001fed6a = 0x8;
    *(uint8_t*)0x7fff001fed69 = 0xfa;
    *(uint64_t*)0x7fff001fed68 = v5952;

    // 0x141d55352: mov qword ptr [rbp - 0xc0], rdx
    *(uint8_t*)0x7fff001fed77 = 0x76;
    *(uint8_t*)0x7fff001fed76 = 0xe4;
    *(uint8_t*)0x7fff001fed75 = 0xe8;
    *(uint8_t*)0x7fff001fed74 = 0x79;
    *(uint8_t*)0x7fff001fed73 = 0x98;
    *(uint8_t*)0x7fff001fed72 = 0x80;
    *(uint8_t*)0x7fff001fed71 = 0x89;
    *(uint64_t*)0x7fff001fed70 = v6032;

    // 0x141d5535d: mov qword ptr [rbp - 0x48], r15
    *(uint8_t*)0x7fff001fedef = t373;
    *(uint8_t*)0x7fff001fedee = t374;
    *(uint8_t*)0x7fff001feded = t375;
    *(uint8_t*)0x7fff001fedec = t376;
    *(uint8_t*)0x7fff001fedeb = t377;
    *(uint8_t*)0x7fff001fedea = t378;
    *(uint8_t*)0x7fff001fede9 = t379;
    *(uint64_t*)0x7fff001fede8 = v6050;

    // 0x141d5537e: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v6094;

    // 0x141d553d4: mov qword ptr [rbp - 0xb0], rsi
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0xc;
    *(uint8_t*)0x7fff001fed85 = 0xa7;
    *(uint8_t*)0x7fff001fed84 = 0xb5;
    *(uint8_t*)0x7fff001fed83 = 0xfc;
    *(uint8_t*)0x7fff001fed82 = 0x93;
    *(uint8_t*)0x7fff001fed81 = 0xad;
    *(uint64_t*)0x7fff001fed80 = v6196;

    // 0x141d55458: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = t380;
    *(uint8_t*)0x7fff001fed96 = t381;
    *(uint8_t*)0x7fff001fed95 = t382;
    *(uint8_t*)0x7fff001fed94 = t383;
    *(uint8_t*)0x7fff001fed93 = t384;
    *(uint8_t*)0x7fff001fed92 = t385;
    *(uint8_t*)0x7fff001fed91 = t386;
    *(uint64_t*)0x7fff001fed90 = v6355;

    // 0x141d55543: mov qword ptr [rbp - 0x30], rsi
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v6627;

    // 0x141d5557a: and r10d, r8d
    *(bytes<0>*)<sym> = t387;

    // 0x141d55587: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t388;
    *(uint8_t*)0x7fff001fedf6 = t389;
    *(uint8_t*)0x7fff001fedf5 = t390;
    *(uint8_t*)0x7fff001fedf4 = t391;
    *(uint8_t*)0x7fff001fedf3 = t392;
    *(uint8_t*)0x7fff001fedf2 = t393;
    *(uint8_t*)0x7fff001fedf1 = t394;
    *(uint64_t*)0x7fff001fedf0 = v6719;

    // 0x141d555d1: mov qword ptr [rbp - 0x28], r12
    *(uint8_t*)0x7fff001fee0f = t395;
    *(uint8_t*)0x7fff001fee0e = t396;
    *(uint8_t*)0x7fff001fee0d = t397;
    *(uint8_t*)0x7fff001fee0c = t398;
    *(uint8_t*)0x7fff001fee0b = t399;
    *(uint8_t*)0x7fff001fee0a = t400;
    *(uint8_t*)0x7fff001fee09 = t401;
    *(uint64_t*)0x7fff001fee08 = v6829;

    // 0x141d555dc: mov qword ptr [rbp - 0x48], r13
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v6848;

    // 0x141d555f6: or edx, r15d
    *(bytes<0>*)<sym> = t402;

    // 0x141d555f9: or edx, r13d
    *(bytes<0>*)<sym> = t403;

    // 0x141d55600: and r8d, edx
    *(bytes<0>*)<sym> = t404;

    // 0x141d55614: and r8d, 1
    *(bytes<0>*)<sym> = t405;

    // 0x141d55618: or r8d, r10d
    *(bytes<0>*)<sym> = t406;

    // 0x141d5565f: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v7006;

    // 0x141d55675: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v7023;

    // 0x141d5569a: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v7046;

    // 0x141d556a5: mov qword ptr [rdx], r12
    *(uint8_t*)0x7fff001fee47 = t395;
    *(uint8_t*)0x7fff001fee46 = t396;
    *(uint8_t*)0x7fff001fee45 = t397;
    *(uint8_t*)0x7fff001fee44 = t398;
    *(uint8_t*)0x7fff001fee43 = t399;
    *(uint8_t*)0x7fff001fee42 = t400;
    *(uint8_t*)0x7fff001fee41 = t401;
    *(uint64_t*)0x7fff001fee40 = v6829;

    // 0x141d556a8: mov qword ptr [rdx + 8], r8
    *(uint8_t*)0x7fff001fee4f = t407;
    *(uint8_t*)0x7fff001fee4e = t408;
    *(uint8_t*)0x7fff001fee4d = t409;
    *(uint8_t*)0x7fff001fee4c = t410;
    *(uint8_t*)0x7fff001fee4b = t411;
    *(uint8_t*)0x7fff001fee4a = t412;
    *(uint8_t*)0x7fff001fee49 = t413;
    *(uint64_t*)0x7fff001fee48 = v6955;

    // 0x141d556c4: mov qword ptr [rdx + 0x50], r8
    *(uint8_t*)0x7fff001fee97 = t414;
    *(uint8_t*)0x7fff001fee96 = t415;
    *(uint8_t*)0x7fff001fee95 = t416;
    *(uint8_t*)0x7fff001fee94 = t417;
    *(uint8_t*)0x7fff001fee93 = t418;
    *(uint8_t*)0x7fff001fee92 = t419;
    *(uint8_t*)0x7fff001fee91 = t420;
    *(uint64_t*)0x7fff001fee90 = v7112;

    // 0x141d556ef: mov qword ptr [rdx + 0x88], r8
    *(uint8_t*)0x7fff001feecf = t421;
    *(uint8_t*)0x7fff001feece = t422;
    *(uint8_t*)0x7fff001feecd = t423;
    *(uint8_t*)0x7fff001feecc = t424;
    *(uint8_t*)0x7fff001feecb = t425;
    *(uint8_t*)0x7fff001feeca = t426;
    *(uint8_t*)0x7fff001feec9 = t427;
    *(uint64_t*)0x7fff001feec8 = v7181;

    // 0x141d55713: mov qword ptr [rdx + 0xa8], r8
    *(uint8_t*)0x7fff001feeef = t428;
    *(uint8_t*)0x7fff001feeee = t429;
    *(uint8_t*)0x7fff001feeed = t430;
    *(uint8_t*)0x7fff001feeec = t431;
    *(uint8_t*)0x7fff001feeeb = t432;
    *(uint8_t*)0x7fff001feeea = t433;
    *(uint8_t*)0x7fff001feee9 = t434;
    *(uint64_t*)0x7fff001feee8 = v7210;

    // 0x141d557a3: mov qword ptr [rbp - 0x18], rsi
    *(uint8_t*)0x7fff001fee1f = t435;
    *(uint8_t*)0x7fff001fee1e = t436;
    *(uint8_t*)0x7fff001fee1d = t437;
    *(uint8_t*)0x7fff001fee1c = t438;
    *(uint8_t*)0x7fff001fee1b = t439;
    *(uint8_t*)0x7fff001fee1a = t440;
    *(uint8_t*)0x7fff001fee19 = t441;
    *(uint64_t*)0x7fff001fee18 = v7334;

    // 0x141d557dd: mov qword ptr [rdx + 0xf0], r15
    *(uint8_t*)0x7fff001fef37 = t442;
    *(uint8_t*)0x7fff001fef36 = t443;
    *(uint8_t*)0x7fff001fef35 = t444;
    *(uint8_t*)0x7fff001fef34 = t445;
    *(uint8_t*)0x7fff001fef33 = t446;
    *(uint8_t*)0x7fff001fef32 = t447;
    *(uint8_t*)0x7fff001fef31 = t448;
    *(uint64_t*)0x7fff001fef30 = v7428;

    // 0x141d557f9: mov qword ptr [rdx + 0x150], r9
    *(uint8_t*)0x7fff001fef97 = t449;
    *(uint8_t*)0x7fff001fef96 = t450;
    *(uint8_t*)0x7fff001fef95 = t451;
    *(uint8_t*)0x7fff001fef94 = t452;
    *(uint8_t*)0x7fff001fef93 = t453;
    *(uint8_t*)0x7fff001fef92 = t454;
    *(uint8_t*)0x7fff001fef91 = t455;
    *(uint64_t*)0x7fff001fef90 = v7463;

    // 0x141d55815: mov qword ptr [rdx + 0x158], rsi
    *(uint8_t*)0x7fff001fef9f = t456;
    *(uint8_t*)0x7fff001fef9e = t457;
    *(uint8_t*)0x7fff001fef9d = t458;
    *(uint8_t*)0x7fff001fef9c = t459;
    *(uint8_t*)0x7fff001fef9b = t460;
    *(uint8_t*)0x7fff001fef9a = t461;
    *(uint8_t*)0x7fff001fef99 = t462;
    *(uint64_t*)0x7fff001fef98 = v7498;

    // 0x141d5585f: mov qword ptr [r12 + 0x198], rsi
    *(uint8_t*)0x7fff001fefdf = t463;
    *(uint8_t*)0x7fff001fefde = t464;
    *(uint8_t*)0x7fff001fefdd = t465;
    *(uint8_t*)0x7fff001fefdc = t466;
    *(uint8_t*)0x7fff001fefdb = t467;
    *(uint8_t*)0x7fff001fefda = t468;
    *(uint8_t*)0x7fff001fefd9 = t469;
    *(uint64_t*)0x7fff001fefd8 = v7585;

    // 0x141d558a3: mov qword ptr [r12 + 0x1a0], rsi
    *(uint8_t*)0x7fff001fefe7 = t470;
    *(uint8_t*)0x7fff001fefe6 = t471;
    *(uint8_t*)0x7fff001fefe5 = t472;
    *(uint8_t*)0x7fff001fefe4 = t473;
    *(uint8_t*)0x7fff001fefe3 = t474;
    *(uint8_t*)0x7fff001fefe2 = t475;
    *(uint8_t*)0x7fff001fefe1 = t476;
    *(uint64_t*)0x7fff001fefe0 = v7657;

    // 0x141d558c3: mov qword ptr [r12 + 0x1a8], rax
    *(uint8_t*)0x7fff001fefef = t477;
    *(uint8_t*)0x7fff001fefee = t478;
    *(uint8_t*)0x7fff001fefed = t479;
    *(uint8_t*)0x7fff001fefec = t480;
    *(uint8_t*)0x7fff001fefeb = t481;
    *(uint8_t*)0x7fff001fefea = t482;
    *(uint8_t*)0x7fff001fefe9 = t483;
    *(uint64_t*)0x7fff001fefe8 = v7688;

    // 0x140465149: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x46;
    *(uint8_t*)0x7fff001fee39 = 0x51;
    *(uint64_t*)0x7fff001fee38 = 0x14046514e;

    // 0x140465156: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x46;
    *(uint8_t*)0x7fff001feff9 = 0x51;
    *(uint64_t*)0x7fff001feff8 = 0x14046515a;

    // 0xb473ee7ac7c8ba93: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t484;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t484;

    // 0xb473ee7ac7c8ba95: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t485;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t485;

    // 0xb473ee7ac7c8ba97: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t486;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t486;

    // 0xb473ee7ac7c8ba99: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t487;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t487;

    // 0xb473ee7ac7c8ba9b: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t488;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t488;

    // 0xb473ee7ac7c8ba9d: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t489;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t489;

    // 0xb473ee7ac7c8ba9f: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t490;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t490;

    // 0xb473ee7ac7c8baa1: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t491;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t491;

    // 0xb473ee7ac7c8baa3: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t492;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t492;

    // 0xb473ee7ac7c8baa5: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t493;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t493;

    // 0xb473ee7ac7c8baa7: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t494;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t494;

    // 0xb473ee7ac7c8baa9: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t495;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t495;

    // 0xb473ee7ac7c8baab: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t496;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t496;

    // 0xb473ee7ac7c8baad: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t497;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t497;

    // 0xb473ee7ac7c8baaf: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t498;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t498;

    // 0xb473ee7ac7c8bab1: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t499;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t499;

    // 0xb473ee7ac7c8bab3: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t500;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t500;

    // 0xb473ee7ac7c8bab5: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t501;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t501;

    // 0xb473ee7ac7c8bab7: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t502;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t502;

    // 0xb473ee7ac7c8bab9: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t503;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t503;

    // 0xb473ee7ac7c8babb: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t504;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t504;

    // 0xb473ee7ac7c8babd: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t505;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t505;

    // 0xb473ee7ac7c8babf: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t506;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t506;

    // 0xb473ee7ac7c8bac1: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t507;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t507;

    // 0xb473ee7ac7c8bac3: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t508;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t508;

    // 0xb473ee7ac7c8bac5: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t509;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t509;

    // 0xb473ee7ac7c8bac7: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t510;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t510;

    // 0xb473ee7ac7c8bac9: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t511;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t511;

    // 0xb473ee7ac7c8bacb: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t512;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t512;

    // 0xb473ee7ac7c8bacd: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t513;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t513;

    // 0xb473ee7ac7c8bacf: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t514;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t514;

    // 0xb473ee7ac7c8bad1: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t515;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t515;

    // 0xb473ee7ac7c8bad3: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t516;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t516;

    // 0xb473ee7ac7c8bad5: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t517;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t517;

    // 0xb473ee7ac7c8bad7: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t518;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t518;

    // 0xb473ee7ac7c8bad9: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t519;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t519;

    // 0xb473ee7ac7c8badb: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t520;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t520;

    // 0xb473ee7ac7c8badd: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t521;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t521;

    // 0xb473ee7ac7c8badf: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t522;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t522;

    // 0xb473ee7ac7c8bae1: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t523;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t523;

    // 0xb473ee7ac7c8bae3: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t524;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t524;

    // 0xb473ee7ac7c8bae5: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t525;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t525;

    // 0xb473ee7ac7c8bae7: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t526;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t526;
```
