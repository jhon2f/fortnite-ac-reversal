# Devirtualized pseudocode — chain driver_1403fb1f4

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403fb1f4` |
| seed | `0x8910ecd2cb456e22` |
| insns_emulated | `2568` |
| expected_insns | `2507` |
| halt_reason | `top_level_ret` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x14048a62f` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 2281 |
| raw mem_writes | 2491 |
| stmts after lifting | 4772 |
| constant-only writes before fold | 3038 |
| constant-only writes after fold  | 3038 |
| byte-stores coalesced | 259 |
| stmts killed by DCE | 2397 |
| CSE duplicate RHS avoided | 22 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.08 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001ff080
   rip = 0x0
```

## CSE common sub-expressions

```
    t1 = (v5136 ^ v5132)
    t2 = (v5138 * v5132)
    t3 = (v5149 >> 0x3c)
    t4 = (v5158 >> 0x20)
    t5 = (v5160 >> (zext<64>(extract<7:0>(v5151)) & 0x3f))
    t6 = (v5167 ^ v5145)
    t7 = (v5182 * v5132)
    t8 = (v5195 ^ v5193)
    t9 = (v5199 * v5193)
   t10 = (v5210 >> 0x3c)
   t11 = (v5219 >> 0x20)
   t12 = (v5221 >> (zext<64>(extract<7:0>(v5212)) & 0x3f))
   t13 = (v5228 ^ v5206)
   t14 = (v5235 * v5193)
   t15 = (v5189 ^ v5242)
   t16 = (v5253 ^ v5246)
   t17 = (v5264 ^ v5262)
   t18 = (v5266 * v5262)
   t19 = (v5277 >> 0x3c)
   t20 = (v5286 >> 0x20)
   t21 = (v5288 >> (zext<64>(extract<7:0>(v5279)) & 0x3f))
   t22 = (v5295 ^ v5273)
   t23 = (v5302 * v5262)
   t24 = (v5309 ^ v5242)
   t25 = (v5322 ^ v5320)
   t26 = (v5324 * v5320)
   t27 = (v5335 >> 0x3c)
   t28 = (v5344 >> 0x20)
   t29 = (v5346 >> (zext<64>(extract<7:0>(v5337)) & 0x3f))
   t30 = (v5360 ^ v5313)
   t31 = (v5362 | v5255)
   t32 = (v5353 ^ v5331)
   t33 = (v5376 * v5320)
   t34 = (v5383 ^ v5242)
   t35 = (v5394 ^ v5387)
   t36 = (v5396 | v5369)
   t37 = concat(0x0, ((v5455 == 1) ? 0x1 : 0x0))
   t38 = (v5463 ^ v5461)
   t39 = (v5465 * v5461)
   t40 = (v5476 >> 0x3c)
   t41 = (v5485 >> 0x20)
   t42 = (v5487 >> (zext<64>(extract<7:0>(v5478)) & 0x3f))
   t43 = (v5494 ^ v5472)
   t44 = (v5521 * v5461)
   t45 = (v5528 ^ v5242)
   t46 = (v5550 - v5174)
   t47 = (v5572 ^ v5568)
   t48 = (v5574 * v5568)
   t49 = (v5585 >> 0x3c)
   t50 = (v5594 >> 0x20)
   t51 = (v5596 >> (zext<64>(extract<7:0>(v5587)) & 0x3f))
   t52 = (v5610 + v5560)
   t53 = (v5603 ^ v5581)
   t54 = (v5620 * v5568)
   t55 = (v5633 ^ v5631)
   t56 = (v5635 * v5631)
   t57 = (v5646 >> 0x3c)
   t58 = (v5655 >> 0x20)
   t59 = (v5657 >> (zext<64>(extract<7:0>(v5648)) & 0x3f))
   t60 = (v5664 ^ v5642)
   t61 = (v5671 * v5631)
   t62 = (v5627 ^ v5678)
   t63 = (v5689 ^ v5682)
   t64 = (v5700 ^ v5698)
   t65 = (v5702 * v5698)
   t66 = (v5713 >> 0x3c)
   t67 = (v5722 >> 0x20)
   t68 = (v5724 >> (zext<64>(extract<7:0>(v5715)) & 0x3f))
   t69 = (v5731 ^ v5709)
   t70 = (v5738 * v5698)
   t71 = (v5745 ^ v5678)
   t72 = (v5758 ^ v5756)
   t73 = (v5762 * v5756)
   t74 = (v5773 >> 0x3c)
   t75 = (v5782 >> 0x20)
   t76 = (v5784 >> (zext<64>(extract<7:0>(v5775)) & 0x3f))
   t77 = (v5798 ^ v5749)
   t78 = (v5800 | v5691)
   t79 = (v5791 ^ v5769)
   t80 = (v5814 * v5756)
   t81 = (v5821 ^ v5678)
   t82 = (v5832 ^ v5825)
   t83 = (v5834 | v5807)
   t84 = concat(0x0, ((v5905 == 1) ? 0x1 : 0x0))
   t85 = (v5911 ^ v5909)
   t86 = (v5913 * v5909)
   t87 = (v5924 >> 0x3c)
   t88 = (v5933 >> 0x20)
   t89 = (v5935 >> (zext<64>(extract<7:0>(v5926)) & 0x3f))
   t90 = (v5942 ^ v5920)
   t91 = (v5973 * v5909)
   t92 = (v5980 ^ v5678)
   t93 = (v5991 - v5174)
   t94 = (v6025 + v6017)
   t95 = zext<?>(v6099)
   t96 = zext<?>(v6102)
   t97 = zext<?>(v6110)
   t98 = zext<?>(v6119)
   t99 = (0x36b15eeb + v6120)
  t100 = (v6124 - v6111)
  t101 = (v6097 - v6134)
  t102 = concat(0x0, (((~(v6186) & ~(v6190)) == 1) ? 0x1 : 0x0))
  t103 = zext<?>(v6202)
  t104 = (v6203 << 0x27)
  t105 = (v6126 & v6218)
  t106 = (v6220 - v6134)
  t107 = (v6227 + v6211)
  t108 = (v6173 + v6134)
  t109 = (v6235 - v6173)
  t110 = (v6136 - v6173)
  t111 = (v6339 - v6332)
  t112 = (v6349 + v6341)
  t113 = (v6381 + v6403)
  t114 = (v6424 - v6426)
  t115 = (v6428 - v6417)
  t116 = (v6444 + v6436)
  t117 = (v6464 + v6472)
  t118 = (v6583 & v6579)
  t119 = (v6585 + v6585)
  t120 = (v6581 + v6579)
  t121 = (v6600 - v6592)
  t122 = (v6602 & v6612)
  t123 = (v6604 & v6612)
  t124 = (v6628 - v6581)
  t125 = (v6638 + v6581)
  t126 = (v6667 >> 0x27)
  t127 = (v6581 >> 0x26)
  t128 = zext<?>(v6683)
  t129 = concat(0x0, (((~(v6700) & ~(v6704)) == 1) ? 0x1 : 0x0))
  t130 = zext<?>(v6708)
  t131 = zext<?>(v6798)
  t132 = zext<?>(v6807)
  t133 = zext<?>(v6816)
  t134 = (v6817 << 0x27)
  t135 = (v6825 | v6621)
  t136 = (v6832 >> 0x34)
  t137 = (v6846 - v6839)
  t138 = (v6856 + v6839)
  t139 = (v6883 + v5532)
  t140 = (v7033 + v5984)
  t141 = (v7089 + v7081)
  t142 = zext<?>(v10148)
  t143 = zext<?>(v10151)
  t144 = (v10152 + v10152)
  t145 = (v10167 + v10146)
  t146 = (v10169 - v10159)
  t147 = (v10177 & v10187)
  t148 = (v10196 >> 0x21)
  t149 = (v10205 >> 0x20)
  t150 = zext<?>(v10214)
  t151 = (v10222 >> 0x3)
  t152 = zext<?>(v10239)
  t153 = (v10179 & v10187)
  t154 = zext<?>(v10263)
  t155 = zext<?>(v10272)
  t156 = (v10273 << 0x21)
  t157 = (v10281 | v10248)
  t158 = (v10295 - v10288)
  t159 = (v10305 + v10288)
  t160 = (v10146 - v10288)
  t161 = (v10566 - v10288)
  t162 = (v10288 + v10562)
  t163 = (v10568 - v10562)
  t164 = (v10481 - v10562)
  t165 = (v10576 + v10600)
  t166 = (v10592 - v10600)
  t167 = (v10629 + v10604)
  t168 = -(v10837)
  t169 = (v10857 + v10837)
  t170 = zext<?>(v11333)
  t171 = zext<?>(v11394)
  t172 = zext<?>(v11485)
  t173 = zext<?>(v11546)
  t174 = zext<?>(v11577)
  t175 = zext<?>(v11608)
  t176 = zext<?>(v11789)
  t177 = zext<?>(v11880)
  t178 = zext<?>(v11941)
  t179 = zext<?>(v12032)
  t180 = (v14884 - v14877)
  t181 = (v14926 + v14877)
  t182 = zext<?>(v15000)
  t183 = zext<?>(v15003)
  t184 = (v15004 + v15004)
  t185 = (v15019 + v14998)
  t186 = (v15021 - v15011)
  t187 = (v15029 & v15039)
  t188 = (v15048 >> 0x21)
  t189 = (v15057 >> 0x20)
  t190 = zext<?>(v15066)
  t191 = (v15074 >> 0x3)
  t192 = zext<?>(v15091)
  t193 = (v15031 & v15039)
  t194 = zext<?>(v15115)
  t195 = zext<?>(v15124)
  t196 = (v15125 << 0x21)
  t197 = (v15133 | v15100)
  t198 = (v15147 - v15140)
  t199 = (v15157 + v15140)
  t200 = (v14998 - v15140)
  t201 = -(v15140)
  t202 = (v15140 + v15414)
  t203 = (v15420 - v15414)
  t204 = (v15333 - v15414)
  t205 = (v15428 + v15452)
  t206 = (v15444 - v15452)
  t207 = (v15563 - v15556)
  t208 = (v15575 + v15556)
  t209 = (v15677 - v15679)
  t210 = (v15693 - v15689)
  t211 = (v15713 + v15679)
  t212 = (v15740 - v15742)
  t213 = (v15752 + v15742)
  t214 = extract<63:56>(v2048)
  t215 = extract<55:48>(v2048)
  t216 = extract<47:40>(v2048)
  t217 = extract<39:32>(v2048)
  t218 = extract<31:24>(v2048)
  t219 = extract<23:16>(v2048)
  t220 = extract<15:8>(v2048)
  t221 = extract<63:56>(v2050)
  t222 = extract<55:48>(v2050)
  t223 = extract<47:40>(v2050)
  t224 = extract<39:32>(v2050)
  t225 = extract<31:24>(v2050)
  t226 = extract<23:16>(v2050)
  t227 = extract<15:8>(v2050)
  t228 = extract<63:56>(v2054)
  t229 = extract<55:48>(v2054)
  t230 = extract<47:40>(v2054)
  t231 = extract<39:32>(v2054)
  t232 = extract<31:24>(v2054)
  t233 = extract<23:16>(v2054)
  t234 = extract<15:8>(v2054)
  t235 = extract<63:56>(v2058)
  t236 = extract<55:48>(v2058)
  t237 = extract<47:40>(v2058)
  t238 = extract<39:32>(v2058)
  t239 = extract<31:24>(v2058)
  t240 = extract<23:16>(v2058)
  t241 = extract<15:8>(v2058)
  t242 = extract<63:56>(v2056)
  t243 = extract<55:48>(v2056)
  t244 = extract<47:40>(v2056)
  t245 = extract<39:32>(v2056)
  t246 = extract<31:24>(v2056)
  t247 = extract<23:16>(v2056)
  t248 = extract<15:8>(v2056)
  t249 = extract<63:56>(v2051)
  t250 = extract<55:48>(v2051)
  t251 = extract<47:40>(v2051)
  t252 = extract<39:32>(v2051)
  t253 = extract<31:24>(v2051)
  t254 = extract<23:16>(v2051)
  t255 = extract<15:8>(v2051)
  t256 = extract<63:56>(v2053)
  t257 = extract<55:48>(v2053)
  t258 = extract<47:40>(v2053)
  t259 = extract<39:32>(v2053)
  t260 = extract<31:24>(v2053)
  t261 = extract<23:16>(v2053)
  t262 = extract<15:8>(v2053)
  t263 = extract<63:56>(v2055)
  t264 = extract<55:48>(v2055)
  t265 = extract<47:40>(v2055)
  t266 = extract<39:32>(v2055)
  t267 = extract<31:24>(v2055)
  t268 = extract<23:16>(v2055)
  t269 = extract<15:8>(v2055)
  t270 = extract<63:56>(v2057)
  t271 = extract<55:48>(v2057)
  t272 = extract<47:40>(v2057)
  t273 = extract<39:32>(v2057)
  t274 = extract<31:24>(v2057)
  t275 = extract<23:16>(v2057)
  t276 = extract<15:8>(v2057)
  t277 = extract<63:56>(v2403)
  t278 = extract<55:48>(v2403)
  t279 = extract<47:40>(v2403)
  t280 = extract<39:32>(v2403)
  t281 = extract<31:24>(v2403)
  t282 = extract<23:16>(v2403)
  t283 = extract<15:8>(v2403)
  t284 = extract<63:56>(v2059)
  t285 = extract<55:48>(v2059)
  t286 = extract<47:40>(v2059)
  t287 = extract<39:32>(v2059)
  t288 = extract<31:24>(v2059)
  t289 = extract<23:16>(v2059)
  t290 = extract<15:8>(v2059)
  t291 = extract<63:56>(v2049)
  t292 = extract<55:48>(v2049)
  t293 = extract<47:40>(v2049)
  t294 = extract<39:32>(v2049)
  t295 = extract<31:24>(v2049)
  t296 = extract<23:16>(v2049)
  t297 = extract<15:8>(v2049)
  t298 = extract<63:56>(v2805)
  t299 = extract<55:48>(v2805)
  t300 = extract<47:40>(v2805)
  t301 = extract<39:32>(v2805)
  t302 = extract<31:24>(v2805)
  t303 = extract<23:16>(v2805)
  t304 = extract<15:8>(v2805)
  t305 = extract<63:56>(v2986)
  t306 = extract<55:48>(v2986)
  t307 = extract<47:40>(v2986)
  t308 = extract<39:32>(v2986)
  t309 = extract<31:24>(v2986)
  t310 = extract<23:16>(v2986)
  t311 = extract<15:8>(v2986)
  t312 = extract<63:56>(v2999)
  t313 = extract<55:48>(v2999)
  t314 = extract<47:40>(v2999)
  t315 = extract<39:32>(v2999)
  t316 = extract<31:24>(v2999)
  t317 = extract<23:16>(v2999)
  t318 = extract<15:8>(v2999)
  t319 = extract<63:56>(v3025)
  t320 = extract<55:48>(v3025)
  t321 = extract<47:40>(v3025)
  t322 = extract<39:32>(v3025)
  t323 = extract<31:24>(v3025)
  t324 = extract<23:16>(v3025)
  t325 = extract<15:8>(v3025)
  t326 = extract<63:56>(v3051)
  t327 = extract<55:48>(v3051)
  t328 = extract<47:40>(v3051)
  t329 = extract<39:32>(v3051)
  t330 = extract<31:24>(v3051)
  t331 = extract<23:16>(v3051)
  t332 = extract<15:8>(v3051)
  t333 = extract<63:56>(v3064)
  t334 = extract<55:48>(v3064)
  t335 = extract<47:40>(v3064)
  t336 = extract<39:32>(v3064)
  t337 = extract<31:24>(v3064)
  t338 = extract<23:16>(v3064)
  t339 = extract<15:8>(v3064)
  t340 = extract<63:56>(v5532)
  t341 = extract<55:48>(v5532)
  t342 = extract<47:40>(v5532)
  t343 = extract<39:32>(v5532)
  t344 = extract<31:24>(v5532)
  t345 = extract<23:16>(v5532)
  t346 = extract<15:8>(v5532)
  t347 = extract<31:0>(v6097)
  t348 = (v6099 & 0x36b15eeb)
  t349 = (v6102 + v6102)
  t350 = (v6120 - v6122)
  t351 = (v6122 - v6126)
  t352 = (extract<31:0>(v6192) - zext<?>(v6196))
  t353 = (extract<31:0>(v6676) & 0xd10802)
  t354 = (v6621 - v6614)
  t355 = (extract<31:0>(v6706) | v6683)
  t356 = (v6614 - v6579)
  t357 = extract<63:56>(v6320)
  t358 = extract<55:48>(v6320)
  t359 = extract<47:40>(v6320)
  t360 = extract<39:32>(v6320)
  t361 = extract<31:24>(v6320)
  t362 = extract<23:16>(v6320)
  t363 = extract<15:8>(v6320)
  t364 = extract<63:56>(v6407)
  t365 = extract<55:48>(v6407)
  t366 = extract<47:40>(v6407)
  t367 = extract<39:32>(v6407)
  t368 = extract<31:24>(v6407)
  t369 = extract<23:16>(v6407)
  t370 = extract<15:8>(v6407)
  t371 = extract<63:56>(v6642)
  t372 = extract<55:48>(v6642)
  t373 = extract<47:40>(v6642)
  t374 = extract<39:32>(v6642)
  t375 = extract<31:24>(v6642)
  t376 = extract<23:16>(v6642)
  t377 = extract<15:8>(v6642)
  t378 = extract<63:56>(v6476)
  t379 = extract<55:48>(v6476)
  t380 = extract<47:40>(v6476)
  t381 = extract<39:32>(v6476)
  t382 = extract<31:24>(v6476)
  t383 = extract<23:16>(v6476)
  t384 = extract<15:8>(v6476)
  t385 = (extract<31:0>(v6669) + zext<?>(v6718))
  t386 = (v6798 - v6708)
  t387 = (v6807 + 0x1688401)
  t388 = extract<63:56>(v6860)
  t389 = extract<55:48>(v6860)
  t390 = extract<47:40>(v6860)
  t391 = extract<39:32>(v6860)
  t392 = extract<31:24>(v6860)
  t393 = extract<23:16>(v6860)
  t394 = extract<15:8>(v6860)
  t395 = extract<63:56>(v7290)
  t396 = extract<55:48>(v7290)
  t397 = extract<47:40>(v7290)
  t398 = extract<39:32>(v7290)
  t399 = extract<31:24>(v7290)
  t400 = extract<23:16>(v7290)
  t401 = extract<15:8>(v7290)
  t402 = extract<63:56>(v7821)
  t403 = extract<55:48>(v7821)
  t404 = extract<47:40>(v7821)
  t405 = extract<39:32>(v7821)
  t406 = extract<31:24>(v7821)
  t407 = extract<23:16>(v7821)
  t408 = extract<15:8>(v7821)
  t409 = extract<63:56>(v7834)
  t410 = extract<55:48>(v7834)
  t411 = extract<47:40>(v7834)
  t412 = extract<39:32>(v7834)
  t413 = extract<31:24>(v7834)
  t414 = extract<23:16>(v7834)
  t415 = extract<15:8>(v7834)
  t416 = extract<63:56>(v7847)
  t417 = extract<55:48>(v7847)
  t418 = extract<47:40>(v7847)
  t419 = extract<39:32>(v7847)
  t420 = extract<31:24>(v7847)
  t421 = extract<23:16>(v7847)
  t422 = extract<15:8>(v7847)
  t423 = extract<63:56>(v7862)
  t424 = extract<55:48>(v7862)
  t425 = extract<47:40>(v7862)
  t426 = extract<39:32>(v7862)
  t427 = extract<31:24>(v7862)
  t428 = extract<23:16>(v7862)
  t429 = extract<15:8>(v7862)
  t430 = extract<63:56>(v7875)
  t431 = extract<55:48>(v7875)
  t432 = extract<47:40>(v7875)
  t433 = extract<39:32>(v7875)
  t434 = extract<31:24>(v7875)
  t435 = extract<23:16>(v7875)
  t436 = extract<15:8>(v7875)
  t437 = extract<63:56>(v7888)
  t438 = extract<55:48>(v7888)
  t439 = extract<47:40>(v7888)
  t440 = extract<39:32>(v7888)
  t441 = extract<31:24>(v7888)
  t442 = extract<23:16>(v7888)
  t443 = extract<15:8>(v7888)
  t444 = extract<63:56>(v10091)
  t445 = extract<55:48>(v10091)
  t446 = extract<47:40>(v10091)
  t447 = extract<39:32>(v10091)
  t448 = extract<31:24>(v10091)
  t449 = extract<23:16>(v10091)
  t450 = extract<15:8>(v10091)
  t451 = extract<31:0>(v10146)
  t452 = (v10148 & 0xcc9078e8)
  t453 = (extract<31:0>(v10207) & 0x308bf3ad)
  t454 = (extract<31:0>(v10224) - 0x39920f1d)
  t455 = (extract<31:0>(v10198) + zext<?>(v10233))
  t456 = (v10189 - v10248)
  t457 = (v10239 - (v10214 + zext<?>(v10257)))
  t458 = (v10263 + 0x5845f9d6)
  t459 = extract<63:56>(v10351)
  t460 = extract<55:48>(v10351)
  t461 = extract<47:40>(v10351)
  t462 = extract<39:32>(v10351)
  t463 = extract<31:24>(v10351)
  t464 = extract<23:16>(v10351)
  t465 = extract<15:8>(v10351)
  t466 = extract<63:56>(v10633)
  t467 = extract<55:48>(v10633)
  t468 = extract<47:40>(v10633)
  t469 = extract<39:32>(v10633)
  t470 = extract<31:24>(v10633)
  t471 = extract<23:16>(v10633)
  t472 = extract<15:8>(v10633)
  t473 = extract<63:56>(v10727)
  t474 = extract<55:48>(v10727)
  t475 = extract<47:40>(v10727)
  t476 = extract<39:32>(v10727)
  t477 = extract<31:24>(v10727)
  t478 = extract<23:16>(v10727)
  t479 = extract<15:8>(v10727)
  t480 = extract<63:56>(v10869)
  t481 = extract<55:48>(v10869)
  t482 = extract<47:40>(v10869)
  t483 = extract<39:32>(v10869)
  t484 = extract<31:24>(v10869)
  t485 = extract<23:16>(v10869)
  t486 = extract<15:8>(v10869)
  t487 = extract<63:56>(v10904)
  t488 = extract<55:48>(v10904)
  t489 = extract<47:40>(v10904)
  t490 = extract<39:32>(v10904)
  t491 = extract<31:24>(v10904)
  t492 = extract<23:16>(v10904)
  t493 = extract<15:8>(v10904)
  t494 = concat(v2644, v2645, v2646, v2647, v2648, v2649, v2650, v2651, v10913, v10914, v10915, v10916, v10917, v10918, v10919, v10920)
  t495 = concat(v10878, v10879, v10880, v10881, v10882, v10883, v10884, v10885, v2584, v2585, v2586, v2587, v2588, v2589, v2590, v2591)
  t496 = concat(v2535, v2536, v2537, v2538, v2539, v2540, v2541, v2542, v2524, v2525, v2526, v2527, v2528, v2529, v2530, v2531)
  t497 = concat(v2494, v2495, v2496, v2497, v2498, v2499, v2500, v2501, v2483, v2484, v2485, v2486, v2487, v2488, v2489, v2490)
  t498 = concat(v2472, v2473, v2474, v2475, v2476, v2477, v2478, v2479, v10815, v10816, v10817, v10818, v10819, v10820, v10821, v10822)
  t499 = concat(v10736, v10737, v10738, v10739, v10740, v10741, v10742, v10743, v2431, v2432, v2433, v2434, v2435, v2436, v2437, v2438)
  t500 = concat(v10642, v10643, v10644, v10645, v10646, v10647, v10648, v10649, v2214, v2215, v2216, v2217, v2218, v2219, v2220, v2221)
  t501 = concat(v2184, v2185, v2186, v2187, v2188, v2189, v2190, v2191, v2165, v2166, v2167, v2168, v2169, v2170, v2171, v2172)
  t502 = concat(v2143, v2144, v2145, v2146, v2147, v2148, v2149, v2150, v10360, v10361, v10362, v10363, v10364, v10365, v10366, v10367)
  t503 = concat(v10136, v10137, v10138, v10139, v10140, v10141, v10142, v10143, v10125, v10126, v10127, v10128, v10129, v10130, v10131, v10132)
  t504 = extract<63:56>(v11243)
  t505 = extract<55:48>(v11243)
  t506 = extract<47:40>(v11243)
  t507 = extract<39:32>(v11243)
  t508 = extract<31:24>(v11243)
  t509 = extract<23:16>(v11243)
  t510 = extract<15:8>(v11243)
  t511 = extract<63:56>(v12673)
  t512 = extract<55:48>(v12673)
  t513 = extract<47:40>(v12673)
  t514 = extract<39:32>(v12673)
  t515 = extract<31:24>(v12673)
  t516 = extract<23:16>(v12673)
  t517 = extract<15:8>(v12673)
  t518 = extract<63:56>(v12686)
  t519 = extract<55:48>(v12686)
  t520 = extract<47:40>(v12686)
  t521 = extract<39:32>(v12686)
  t522 = extract<31:24>(v12686)
  t523 = extract<23:16>(v12686)
  t524 = extract<15:8>(v12686)
  t525 = extract<63:56>(v12699)
  t526 = extract<55:48>(v12699)
  t527 = extract<47:40>(v12699)
  t528 = extract<39:32>(v12699)
  t529 = extract<31:24>(v12699)
  t530 = extract<23:16>(v12699)
  t531 = extract<15:8>(v12699)
  t532 = extract<63:56>(v12714)
  t533 = extract<55:48>(v12714)
  t534 = extract<47:40>(v12714)
  t535 = extract<39:32>(v12714)
  t536 = extract<31:24>(v12714)
  t537 = extract<23:16>(v12714)
  t538 = extract<15:8>(v12714)
  t539 = extract<63:56>(v12727)
  t540 = extract<55:48>(v12727)
  t541 = extract<47:40>(v12727)
  t542 = extract<39:32>(v12727)
  t543 = extract<31:24>(v12727)
  t544 = extract<23:16>(v12727)
  t545 = extract<15:8>(v12727)
  t546 = extract<63:56>(v12740)
  t547 = extract<55:48>(v12740)
  t548 = extract<47:40>(v12740)
  t549 = extract<39:32>(v12740)
  t550 = extract<31:24>(v12740)
  t551 = extract<23:16>(v12740)
  t552 = extract<15:8>(v12740)
  t553 = extract<63:56>(v14943)
  t554 = extract<55:48>(v14943)
  t555 = extract<47:40>(v14943)
  t556 = extract<39:32>(v14943)
  t557 = extract<31:24>(v14943)
  t558 = extract<23:16>(v14943)
  t559 = extract<15:8>(v14943)
  t560 = extract<31:0>(v14998)
  t561 = (v15000 & 0xcc9078e8)
  t562 = (extract<31:0>(v15059) & 0x308bf3ad)
  t563 = (extract<31:0>(v15076) - 0x39920f1d)
  t564 = (extract<31:0>(v15050) + zext<?>(v15085))
  t565 = (v15041 - v15100)
  t566 = (v15091 - (v15066 + zext<?>(v15109)))
  t567 = (v15115 + 0x5845f9d6)
  t568 = extract<63:56>(v15203)
  t569 = extract<55:48>(v15203)
  t570 = extract<47:40>(v15203)
  t571 = extract<39:32>(v15203)
  t572 = extract<31:24>(v15203)
  t573 = extract<23:16>(v15203)
  t574 = extract<15:8>(v15203)
  t575 = extract<63:56>(v15485)
  t576 = extract<55:48>(v15485)
  t577 = extract<47:40>(v15485)
  t578 = extract<39:32>(v15485)
  t579 = extract<31:24>(v15485)
  t580 = extract<23:16>(v15485)
  t581 = extract<15:8>(v15485)
  t582 = extract<63:56>(v15579)
  t583 = extract<55:48>(v15579)
  t584 = extract<47:40>(v15579)
  t585 = extract<39:32>(v15579)
  t586 = extract<31:24>(v15579)
  t587 = extract<23:16>(v15579)
  t588 = extract<15:8>(v15579)
  t589 = extract<63:56>(v15721)
  t590 = extract<55:48>(v15721)
  t591 = extract<47:40>(v15721)
  t592 = extract<39:32>(v15721)
  t593 = extract<31:24>(v15721)
  t594 = extract<23:16>(v15721)
  t595 = extract<15:8>(v15721)
  t596 = extract<63:56>(v15756)
  t597 = extract<55:48>(v15756)
  t598 = extract<47:40>(v15756)
  t599 = extract<39:32>(v15756)
  t600 = extract<31:24>(v15756)
  t601 = extract<23:16>(v15756)
  t602 = extract<15:8>(v15756)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1400e5b0e: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141a12c42: mov rbp, rsp
    rbp = v2770;

    // 0x141a12c4c: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x141a12c54: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x141a12c5d: mov rbx, qword ptr [r12 + 0xa8]
    rbx = v2315;

    // 0x141a12c65: mov r11, qword ptr [r12 + 0x198]
    r11 = v2731;

    // 0x141a12c81: mov rcx, rax
    rcx = v2831;

    // 0x141a12c87: mov rsi, rcx
    rsi = v2835;

    // 0x141a12cae: mov r9, r8
    r9 = v2880;

    // 0x141a12ce4: mov rsi, r8
    rsi = v2931;

    // 0x141a12ce7: or rsi, r9
    rsi = v2944;

    // 0x141a12cea: mov r13, r9
    r13 = v2882;

    // 0x141a12cf1: imul rdi, rsi
    rdi = v2855;

    // 0x141a12cfb: mov rdi, qword ptr [r12 + 0x30]
    rdi = v2050;

    // 0x141a12d07: mov r8, qword ptr [r12 + 0x88]
    r8 = v2058;

    // 0x141a12d16: mov r10, qword ptr [r12 + 0xc0]
    r10 = v2390;

    // 0x141a12d22: mov rdi, qword ptr [r12 + 0xe8]
    rdi = v2051;

    // 0x141a12d31: mov rdi, qword ptr [r12 + 0xf0]
    rdi = v2406;

    // 0x141a12d3d: mov r9, qword ptr [r12 + 0x158]
    r9 = v2059;

    // 0x141a12d49: mov rdi, qword ptr [r12 + 0x170]
    rdi = v2049;

    // 0x141a12d73: mov rdi, rcx
    rdi = v2835;

    // 0x141a12d86: imul r8, rsi
    r8 = v3111;

    // 0x141a12dab: mov rdi, rcx
    rdi = v2835;

    // 0x141a12de8: imul r8, rsi
    r8 = v3173;

    // 0x141a12e10: imul r8, rsi
    r8 = v3260;

    // 0x141a12e32: mov rax, rcx
    rax = v2835;

    // 0x141a12e45: imul rdx, rsi
    rdx = v3314;

    // 0x141a12e7d: mov rax, rcx
    rax = v2835;

    // 0x141a12e90: imul rdx, rsi
    rdx = v3401;

    // 0x141a12efa: mov rcx, rax
    rcx = v3541;

    // 0x141a12efd: imul rcx, rdx
    rcx = v3549;

    // 0x141a12f2e: sub rax, rdi
    rax = v3590;

    // 0x141a12f31: add r8, rdi
    r8 = v3606;

    // 0x141a12f38: add r8, rax
    r8 = v3626;

    // 0x141a12f44: mov rsi, qword ptr [rbp - 0x28]
    rsi = v3038;

    // 0x141a12f48: mov r11, rsi
    r11 = v3659;

    // 0x141a12f4e: mov r14, rsi
    r14 = v3659;

    // 0x141a12f5f: mov rdx, rax
    rdx = v3686;

    // 0x141a12f6d: add rdx, r13
    rdx = v3699;

    // 0x141a12f77: mov r8, r10
    r8 = v3711;

    // 0x141a12f7e: add r8, rdx
    r8 = v3703;

    // 0x141a12fd8: mov r12, rsi
    r12 = v3659;

    // 0x141a13001: mov rax, rcx
    rax = v3741;

    // 0x141a1309a: or rcx, rax
    rcx = v4181;

    // 0x141a130a7: mov r13, qword ptr [rbp - 0x58]
    r13 = v2820;

    // 0x141a130b5: mov rbx, rcx
    rbx = v4197;

    // 0x141a130c9: mov r8, rsi
    r8 = v3659;

    // 0x141a130cc: mov rdi, rsi
    rdi = v3659;

    // 0x141a130cf: xor rdi, rdx
    rdi = v4244;

    // 0x141a130d6: mov rcx, rdi
    rcx = v4257;

    // 0x141a130dd: mov r9, rdi
    r9 = v4257;

    // 0x141a130e4: shr r9, cl
    r9 = v4272;

    // 0x141a130fb: mov r11, r9
    r11 = v4303;

    // 0x141a13108: mov rdx, r8
    rdx = v4246;

    // 0x141a1310b: mov r12, r8
    r12 = v4246;

    // 0x141a1310e: xor rdx, rax
    rdx = v4309;

    // 0x141a13115: mov rcx, rdx
    rcx = v4322;

    // 0x141a1311c: mov r8, rdx
    r8 = v4322;

    // 0x141a13130: mov r9, r12
    r9 = v4313;

    // 0x141a13133: xor r9, rdi
    r9 = v4351;

    // 0x141a1313a: mov rcx, r9
    rcx = v4362;

    // 0x141a13141: mov r10, r9
    r10 = v4362;

    // 0x141a13173: mov rdi, r12
    rdi = v4313;

    // 0x141a13176: xor rdi, rax
    rdi = v4429;

    // 0x141a1317d: mov rcx, rdi
    rcx = v4440;

    // 0x141a13184: mov r9, rdi
    r9 = v4440;

    // 0x141a131a5: mov r14, qword ptr [rbp - 8]
    r14 = v2901;

    // 0x141a131ad: add rsi, rbx
    rsi = v4231;

    // 0x141a131e0: mov r9, r12
    r9 = v4313;

    // 0x141a131e3: xor r9, rdx
    r9 = v4565;

    // 0x141a131ea: mov rcx, r9
    rcx = v4576;

    // 0x141a131f1: mov r10, r9
    r10 = v4576;

    // 0x141a13217: mov rsi, rdx
    rsi = v4640;

    // 0x141a13224: mov r8, r12
    r8 = v4313;

    // 0x141a13227: xor r8, rdx
    r8 = v4644;

    // 0x141a1322e: mov rcx, r8
    rcx = v4655;

    // 0x141a13235: mov rbx, r8
    rbx = v4655;

    // 0x141a13249: mov r9, qword ptr [rbp - 0x68]
    r9 = v3361;

    // 0x141a13268: mov r8, r12
    r8 = v4313;

    // 0x141a1326b: xor r8, rdx
    r8 = v4728;

    // 0x141a13272: mov rcx, r8
    rcx = v4739;

    // 0x141a13279: mov rax, r8
    rax = v4739;

    // 0x141a13297: mov r8, r12
    r8 = v4313;

    // 0x141a1329a: xor r8, rdx
    r8 = v4786;

    // 0x141a132a1: mov rcx, r8
    rcx = v4797;

    // 0x141a132a8: mov r9, r8
    r9 = v4797;

    // 0x141a132dd: mov r15, qword ptr [rbp - 0x10]
    r15 = v3518;

    // 0x141a132f2: sub rdx, rdi
    rdx = v4888;

    // 0x141a132f5: imul rdx, r8
    rdx = v4890;

    // 0x141a13309: mov r9, r12
    r9 = v4313;

    // 0x141a1330c: xor r9, r8
    r9 = v4911;

    // 0x141a13313: mov rcx, r9
    rcx = v4922;

    // 0x141a1331a: mov r10, r9
    r10 = v4922;

    // 0x141a1332e: mov rsi, qword ptr [rbp - 0x20]
    rsi = v3432;

    // 0x141a13332: mov r11, qword ptr [rbp - 0x18]
    r11 = v3462;

    // 0x141a13341: mov rsi, r15
    rsi = v4868;

    // 0x141a13365: mov r8, rcx
    r8 = v5011;

    // 0x141a13376: mov rsi, r12
    rsi = v4313;

    // 0x141a13379: xor rsi, rax
    rsi = v5031;

    // 0x141a13380: mov rcx, rsi
    rcx = v5042;

    // 0x141a13387: mov r9, rsi
    r9 = v5042;

    // 0x141a133a2: add rdx, rdi
    rdx = v4898;

    // 0x141a133a5: mov rax, r9
    rax = v5082;

    // 0x141a133c6: mov r15, qword ptr [rbp - 0x50]
    r15 = v2805;

    // 0x141a133ca: mov r8, r15
    r8 = v5134;

    // 0x141a133cd: xor r8, rax
    r8 = t1;

    // 0x141a133d0: imul r8, rax
    r8 = t2;

    // 0x141a133d4: mov rcx, r8
    rcx = v5145;

    // 0x141a133d7: shr rcx, 0x3c
    rcx = t3;

    // 0x141a133db: mov rsi, r8
    rsi = v5145;

    // 0x141a133de: shr rsi, 0x20
    rsi = t4;

    // 0x141a133e2: shr rsi, cl
    rsi = t5;

    // 0x141a133e5: add r12, rdx
    r12 = v5100;

    // 0x141a133e8: xor rsi, r8
    rsi = t6;

    // 0x141a133eb: imul rsi, rax
    rsi = t7;

    // 0x141a133f9: mov r8, r15
    r8 = v5134;

    // 0x141a133fc: mov rdi, r15
    rdi = v5134;

    // 0x141a133ff: xor r8, rdx
    r8 = t8;

    // 0x141a13402: imul r8, rdx
    r8 = t9;

    // 0x141a13406: mov rcx, r8
    rcx = v5206;

    // 0x141a13409: shr rcx, 0x3c
    rcx = t10;

    // 0x141a1340d: mov rax, r8
    rax = v5206;

    // 0x141a13410: shr rax, 0x20
    rax = t11;

    // 0x141a13414: shr rax, cl
    rax = t12;

    // 0x141a13417: xor rax, r8
    rax = t13;

    // 0x141a1341a: imul rax, rdx
    rax = t14;

    // 0x141a1341e: xor rsi, rax
    rsi = t15;

    // 0x141a1342b: xor rdx, rsi
    rdx = t16;

    // 0x141a13438: mov r9, r15
    r9 = v5134;

    // 0x141a1343b: xor r9, r8
    r9 = t17;

    // 0x141a1343e: imul r9, r8
    r9 = t18;

    // 0x141a13442: mov rcx, r9
    rcx = v5273;

    // 0x141a13445: shr rcx, 0x3c
    rcx = t19;

    // 0x141a13449: mov rsi, r9
    rsi = v5273;

    // 0x141a1344c: shr rsi, 0x20
    rsi = t20;

    // 0x141a13450: shr rsi, cl
    rsi = t21;

    // 0x141a13453: xor rsi, r9
    rsi = t22;

    // 0x141a13456: imul rsi, r8
    rsi = t23;

    // 0x141a1345a: xor rsi, rax
    rsi = t24;

    // 0x141a13467: mov r9, r15
    r9 = v5134;

    // 0x141a1346a: xor r9, r8
    r9 = t25;

    // 0x141a1346d: imul r9, r8
    r9 = t26;

    // 0x141a13471: mov rcx, r9
    rcx = v5331;

    // 0x141a13474: shr rcx, 0x3c
    rcx = t27;

    // 0x141a13478: mov r10, r9
    r10 = v5331;

    // 0x141a1347b: shr r10, 0x20
    r10 = t28;

    // 0x141a1347f: shr r10, cl
    r10 = t29;

    // 0x141a1348c: xor rcx, rsi
    rcx = t30;

    // 0x141a1348f: or rcx, rdx
    rcx = t31;

    // 0x141a13492: xor r10, r9
    r10 = t32;

    // 0x141a13495: imul r10, r8
    r10 = t33;

    // 0x141a13499: xor r10, rax
    r10 = t34;

    // 0x141a134a6: xor rdx, r10
    rdx = t35;

    // 0x141a134a9: mov r9, r14
    r9 = v4496;

    // 0x141a134af: mov r10, r13
    r10 = v4206;

    // 0x141a134d0: or rdx, rcx
    rdx = t36;

    // 0x141a134d3: sete r8b
    r8 = t37;

    // 0x141a134d7: mov r11, r8
    r11 = v5457;

    // 0x141a134e4: mov r8, rdi
    r8 = v5197;

    // 0x141a134e7: xor r8, rdx
    r8 = t38;

    // 0x141a134ea: imul r8, rdx
    r8 = t39;

    // 0x141a134ee: mov rcx, r8
    rcx = v5472;

    // 0x141a134f1: shr rcx, 0x3c
    rcx = t40;

    // 0x141a134f5: mov rbx, r8
    rbx = v5472;

    // 0x141a134f8: shr rbx, 0x20
    rbx = t41;

    // 0x141a134fc: shr rbx, cl
    rbx = t42;

    // 0x141a13502: mov rsi, r11
    rsi = v5501;

    // 0x141a13509: xor rbx, r8
    rbx = t43;

    // 0x141a1350c: imul rbx, rdx
    rbx = t44;

    // 0x141a13510: xor rbx, rax
    rbx = t45;

    // 0x141a13517: mov rax, rbx
    rax = v5532;

    // 0x141a1351a: sub rax, r12
    rax = t46;

    // 0x141a1351d: sub rax, r15
    rax = v5552;

    // 0x141a1352a: mov rdx, rdi
    rdx = v5197;

    // 0x141a1352d: mov r9, rdi
    r9 = v5197;

    // 0x141a13530: xor r9, r8
    r9 = t47;

    // 0x141a13533: imul r9, r8
    r9 = t48;

    // 0x141a13537: mov rcx, r9
    rcx = v5581;

    // 0x141a1353a: shr rcx, 0x3c
    rcx = t49;

    // 0x141a1353e: mov r11, r9
    r11 = v5581;

    // 0x141a13541: shr r11, 0x20
    r11 = t50;

    // 0x141a13545: shr r11, cl
    r11 = t51;

    // 0x141a13552: add rdi, rax
    rdi = t52;

    // 0x141a13555: xor r11, r9
    r11 = t53;

    // 0x141a13558: imul r11, r8
    r11 = t54;

    // 0x141a13566: mov r9, rdx
    r9 = v5570;

    // 0x141a13569: xor r9, r8
    r9 = t55;

    // 0x141a1356c: imul r9, r8
    r9 = t56;

    // 0x141a13570: mov rcx, r9
    rcx = v5642;

    // 0x141a13573: shr rcx, 0x3c
    rcx = t57;

    // 0x141a13577: mov rax, r9
    rax = v5642;

    // 0x141a1357a: shr rax, 0x20
    rax = t58;

    // 0x141a1357e: shr rax, cl
    rax = t59;

    // 0x141a13581: xor rax, r9
    rax = t60;

    // 0x141a13584: imul rax, r8
    rax = t61;

    // 0x141a13588: xor r11, rax
    r11 = t62;

    // 0x141a13595: xor r8, r11
    r8 = t63;

    // 0x141a135a2: mov rbx, rdx
    rbx = v5570;

    // 0x141a135a5: xor rbx, r11
    rbx = t64;

    // 0x141a135a8: imul rbx, r11
    rbx = t65;

    // 0x141a135ac: mov rcx, rbx
    rcx = v5709;

    // 0x141a135af: shr rcx, 0x3c
    rcx = t66;

    // 0x141a135b3: mov r9, rbx
    r9 = v5709;

    // 0x141a135b6: shr r9, 0x20
    r9 = t67;

    // 0x141a135ba: shr r9, cl
    r9 = t68;

    // 0x141a135bd: xor r9, rbx
    r9 = t69;

    // 0x141a135c0: imul r9, r11
    r9 = t70;

    // 0x141a135c4: xor r9, rax
    r9 = t71;

    // 0x141a135d1: mov rbx, rdx
    rbx = v5570;

    // 0x141a135d4: mov r13, rdx
    r13 = v5570;

    // 0x141a135d7: xor rbx, r11
    rbx = t72;

    // 0x141a135da: imul rbx, r11
    rbx = t73;

    // 0x141a135de: mov rcx, rbx
    rcx = v5769;

    // 0x141a135e1: shr rcx, 0x3c
    rcx = t74;

    // 0x141a135e5: mov r14, rbx
    r14 = v5769;

    // 0x141a135e8: shr r14, 0x20
    r14 = t75;

    // 0x141a135ec: shr r14, cl
    r14 = t76;

    // 0x141a135f9: xor rcx, r9
    rcx = t77;

    // 0x141a135fc: or rcx, r8
    rcx = t78;

    // 0x141a135ff: xor r14, rbx
    r14 = t79;

    // 0x141a13602: imul r14, r11
    r14 = t80;

    // 0x141a13606: xor r14, rax
    r14 = t81;

    // 0x141a13613: xor r8, r14
    r8 = t82;

    // 0x141a1361a: mov r9, qword ptr [rbp - 0x30]
    r9 = v2882;

    // 0x141a13628: add rdx, r12
    rdx = v5174;

    // 0x141a13645: or r8, rcx
    r8 = t83;

    // 0x141a13648: sete sil
    rsi = t84;

    // 0x141a13656: mov rbx, r13
    rbx = v5760;

    // 0x141a13659: xor rbx, r8
    rbx = t85;

    // 0x141a1365c: imul rbx, r8
    rbx = t86;

    // 0x141a13660: mov rcx, rbx
    rcx = v5920;

    // 0x141a13663: shr rcx, 0x3c
    rcx = t87;

    // 0x141a13667: mov r13, rbx
    r13 = v5920;

    // 0x141a1366a: shr r13, 0x20
    r13 = t88;

    // 0x141a1366e: shr r13, cl
    r13 = t89;

    // 0x141a1367b: mov r14, qword ptr [rbp - 0x38]
    r14 = v3638;

    // 0x141a1367f: mov r10, qword ptr [rbp - 0x88]
    r10 = v4502;

    // 0x141a1368d: xor r13, rbx
    r13 = t90;

    // 0x141a13690: imul r13, r8
    r13 = t91;

    // 0x141a13694: xor r13, rax
    r13 = t92;

    // 0x141a13697: mov rax, r13
    rax = v5984;

    // 0x141a1369a: sub rax, r12
    rax = t93;

    // 0x141a1369d: sub rax, r15
    rax = v5993;

    // 0x141a136a0: sub rax, rdi
    rax = v6001;

    // 0x141a136a3: sub rax, r11
    rax = v6009;

    // 0x141a136b0: add rcx, rax
    rcx = t94;

    // 0x141a136b7: add rdx, r11
    rdx = v6035;

    // 0x141a136be: mov r10, rsi
    r10 = v5966;

    // 0x141a136d2: add rdx, rcx
    rdx = v6070;

    // 0x141a136d9: mov r9, qword ptr [rbp - 0x50]
    r9 = v2805;

    // 0x141a136dd: mov ecx, r9d
    rcx = t95;

    // 0x141a136e0: and ecx, 0x36b15eeb
    rcx = t96;

    // 0x141a136e6: add ecx, ecx
    rcx = t97;

    // 0x141a136e8: mov edx, r9d
    rdx = t98;

    // 0x141a136eb: lea r8, [rdx + 0x36b15eeb]
    r8 = t99;

    // 0x141a136f2: mov rax, r8
    rax = v6122;

    // 0x141a136f5: sub rax, rcx
    rax = t100;

    // 0x141a136f8: mov rdi, qword ptr [rbp - 0x40]
    rdi = v3051;

    // 0x141a136fc: sub r9, rdi
    r9 = t101;

    // 0x141a136ff: mov rcx, qword ptr [rbp - 0x48]
    rcx = v4699;

    // 0x141a13703: or rcx, qword ptr [rbp - 0x60]
    rcx = v4870;

    // 0x141a13707: or rcx, qword ptr [rbp - 0x20]
    rcx = v6146;

    // 0x141a1370b: mov rsi, rcx
    rsi = v6153;

    // 0x141a13712: imul rsi, r9
    rsi = v6136;

    // 0x141a1371c: seta r11b
    r11 = t102;

    // 0x141a13723: sbb r11d, 0
    r11 = t103;

    // 0x141a13727: shl r11, 0x27
    r11 = t104;

    // 0x141a13735: and rax, rdx
    rax = t105;

    // 0x141a13738: sub rax, rdi
    rax = t106;

    // 0x141a1373b: add rax, r11
    rax = t107;

    // 0x141a1373e: lea rdx, [rsi + rdi]
    rdx = t108;

    // 0x141a13742: sub rax, rsi
    rax = t109;

    // 0x141a13745: sub r9, rsi
    r9 = t110;

    // 0x141a13748: mov r14, qword ptr [rbp - 0x10]
    r14 = v5426;

    // 0x141a13750: add rdx, rax
    rdx = v6243;

    // 0x141a13753: sub r9, rax
    r9 = v6253;

    // 0x141a13756: mov rax, r10
    rax = v6055;

    // 0x141a13759: or rax, qword ptr [rbp - 0x18]
    rax = v5876;

    // 0x141a1375d: mov r15, rax
    r15 = v6285;

    // 0x141a13760: mov r11, rax
    r11 = v6285;

    // 0x141a13767: mov r8, qword ptr [rbp - 8]
    r8 = v5501;

    // 0x141a1376b: or r15, r8
    r15 = v6307;

    // 0x141a13772: add r9, rdx
    r9 = v6267;

    // 0x141a1377f: mov r12, qword ptr [rbp - 0x58]
    r12 = v2820;

    // 0x141a13786: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v2986;

    // 0x141a1378d: sub rdx, rax
    rdx = t111;

    // 0x141a1379a: add rsi, rdx
    rsi = t112;

    // 0x141a137a8: or rdi, qword ptr [rbp - 0xc0]
    rdi = v2931;

    // 0x141a137bc: or rdi, r8
    rdi = v6372;

    // 0x141a137bf: or rdi, r11
    rdi = v6389;

    // 0x141a137c2: imul rsi, rdi
    rsi = v6351;

    // 0x141a137c6: add rbx, rsi
    rbx = t113;

    // 0x141a137d6: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v3025;

    // 0x141a137dd: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v2818;

    // 0x141a137e4: sub rdx, rsi
    rdx = t114;

    // 0x141a137e7: sub rdx, rax
    rdx = t115;

    // 0x141a137f4: add r11, rdx
    r11 = t116;

    // 0x141a13807: imul r11, rdi
    r11 = v6446;

    // 0x141a1380b: add r8, r11
    r8 = t117;

    // 0x141a13818: mov r10, qword ptr [rbp - 0x28]
    r10 = v3038;

    // 0x141a13820: mov rsi, qword ptr [rbp - 0x98]
    rsi = v4197;

    // 0x141a1382a: imul rax, rcx
    rax = v6494;

    // 0x141a1382e: mov rdx, qword ptr [rbp - 0x68]
    rdx = v3361;

    // 0x141a13840: mov rax, r10
    rax = v6486;

    // 0x141a13843: sub rax, r11
    rax = v6530;

    // 0x141a13846: add r11, rdx
    r11 = v6526;

    // 0x141a13849: sub rax, rdx
    rax = v6532;

    // 0x141a13850: add rax, r11
    rax = v6540;

    // 0x141a13861: mov rsi, qword ptr [rbp - 0x50]
    rsi = v2805;

    // 0x141a13865: mov r15, rsi
    r15 = v6581;

    // 0x141a13868: and r15, r14
    r15 = t118;

    // 0x141a1386b: add r15, r15
    r15 = t119;

    // 0x141a1386e: lea r11, [rsi + r14]
    r11 = t120;

    // 0x141a13872: mov rdx, r11
    rdx = v6600;

    // 0x141a13875: sub r11, r15
    r11 = t121;

    // 0x141a13882: and rdx, rcx
    rdx = t122;

    // 0x141a13885: and r11, rcx
    r11 = t123;

    // 0x141a13888: mov r10, qword ptr [rbp - 0xd0]
    r10 = v2999;

    // 0x141a1388f: sub r10, rsi
    r10 = t124;

    // 0x141a13892: imul r10, rdi
    r10 = v6630;

    // 0x141a13896: add r10, rsi
    r10 = t125;

    // 0x141a138a2: mov r15, rsi
    r15 = v6581;

    // 0x141a138a5: shr r15, 0x27
    r15 = t126;

    // 0x141a138a9: shr rsi, 0x26
    rsi = t127;

    // 0x141a138ad: and esi, 0xd10802
    rsi = t128;

    // 0x141a138b8: seta al
    rax = t129;

    // 0x141a138bb: or eax, esi
    rax = t130;

    // 0x141a138c0: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v2673;

    // 0x141a138c7: mov r14, qword ptr [rbp - 0x30]
    r14 = v6078;

    // 0x141a138e4: mov rsi, qword ptr [rbp - 0x28]
    rsi = v6560;

    // 0x141a138ef: mov r10, rdx
    r10 = v6724;

    // 0x141a138f2: adc r15d, 0
    r15 = t131;

    // 0x141a138f6: sub r15d, eax
    r15 = t132;

    // 0x141a138f9: add r15d, 0x1688401
    r15 = t133;

    // 0x141a13900: shl r15, 0x27
    r15 = t134;

    // 0x141a13904: or r15, r11
    r15 = t135;

    // 0x141a13907: shr r15, cl
    r15 = t136;

    // 0x141a1390a: mov rax, qword ptr [rbp - 0xd8]
    rax = v3064;

    // 0x141a13911: sub rax, r15
    rax = t137;

    // 0x141a13914: imul rax, rdi
    rax = v6848;

    // 0x141a13918: add rax, r15
    rax = t138;

    // 0x141a1392c: mov r9, qword ptr [rbp - 0x78]
    r9 = v2792;

    // 0x141a13933: add rax, qword ptr [rbp - 0x80]
    rax = t139;

    // 0x141a13944: mov rbx, qword ptr [rbp - 8]
    rbx = v5501;

    // 0x141a1394c: sub rcx, rax
    rcx = v6901;

    // 0x141a13966: add rcx, rax
    rcx = v6932;

    // 0x141a13969: mov r15, qword ptr [rbp - 0x40]
    r15 = v6285;

    // 0x141a13971: add rcx, rdx
    rcx = v6934;

    // 0x141a13985: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v4521;

    // 0x141a1398f: imul rax, qword ptr [rbp - 0x60]
    rax = v6971;

    // 0x141a13997: mov rdx, qword ptr [rbp - 0x90]
    rdx = v5082;

    // 0x141a139bd: mov r11, qword ptr [rbp - 0x48]
    r11 = v6153;

    // 0x141a139c1: imul rdx, r11
    rdx = v7015;

    // 0x141a139c5: mov rsi, qword ptr [rbp - 0x70]
    rsi = v3012;

    // 0x141a139cf: mov rdi, rsi
    rdi = v7033;

    // 0x141a139d2: sub rdi, rcx
    rdi = v7041;

    // 0x141a139e7: add rsi, r13
    rsi = t140;

    // 0x141a139ea: sub rsi, rcx
    rsi = v7065;

    // 0x141a139ed: sub rsi, r8
    rsi = v7073;

    // 0x141a139fa: add rdi, rsi
    rdi = t141;

    // 0x141a13a05: add rax, rcx
    rax = v7103;

    // 0x141a13a08: add rax, r8
    rax = v7111;

    // 0x141a13a18: add rcx, rdi
    rcx = v7129;

    // 0x141a13a33: imul rsi, r11
    rsi = v7158;

    // 0x141a13a49: sub rsi, rax
    rsi = v7166;

    // 0x141a13a64: sub rsi, rcx
    rsi = v7184;

    // 0x141a13a67: mov rdi, rsi
    rdi = v7214;

    // 0x141a13a7b: add rdx, rax
    rdx = v7025;

    // 0x141a13a7e: add rdx, rcx
    rdx = v7238;

    // 0x141a13a81: add rdx, rsi
    rdx = v7246;

    // 0x141a13a94: mov r12, r10
    r12 = v6796;

    // 0x141a13a9e: pop rbp
    rbp = v2057;

    // 0x140f82d41: mov rbp, rsp
    rbp = v7295;

    // 0x140f82d4b: mov rdx, qword ptr [r12 + 0xa8]
    rdx = v2315;

    // 0x140f82d53: mov rax, qword ptr [r12 + 0xf0]
    rax = v6783;

    // 0x140f82d5f: mov r13, qword ptr [r12 + 0x1a0]
    r13 = v7137;

    // 0x140f82d81: mov r8, rax
    r8 = v7343;

    // 0x140f82d84: mov r10, rax
    r10 = v7343;

    // 0x140f82d87: xor r8, rsi
    r8 = v7345;

    // 0x140f82d8e: mov rcx, r8
    rcx = v7358;

    // 0x140f82d95: mov rax, r12
    rax = v7280;

    // 0x140f82d98: mov r9, r8
    r9 = v7358;

    // 0x140f82dba: mov r8, r10
    r8 = v7349;

    // 0x140f82dbd: mov rbx, r10
    rbx = v7349;

    // 0x140f82dc0: xor r8, rsi
    r8 = v7402;

    // 0x140f82dc7: mov rcx, r8
    rcx = v7415;

    // 0x140f82dce: mov r10, r8
    r10 = v7415;

    // 0x140f82df9: mov r8, rbx
    r8 = v7406;

    // 0x140f82dfc: mov r14, rbx
    r14 = v7406;

    // 0x140f82e03: xor r8, rsi
    r8 = v7471;

    // 0x140f82e0a: mov rcx, r8
    rcx = v7495;

    // 0x140f82e11: mov rbx, r8
    rbx = v7495;

    // 0x140f82e1b: mov rcx, r12
    rcx = v7389;

    // 0x140f82e21: mov r10, rcx
    r10 = v7526;

    // 0x140f82e52: or rcx, r11
    rcx = v7464;

    // 0x140f82e63: mov rbx, r14
    rbx = v7475;

    // 0x140f82e66: xor rbx, r11
    rbx = v7611;

    // 0x140f82e6d: mov rcx, rbx
    rcx = v7622;

    // 0x140f82e74: mov r14, rbx
    r14 = v7622;

    // 0x140f82ea7: imul rbx, rcx
    rbx = v7679;

    // 0x140f82ebe: mov rcx, rsi
    rcx = v7724;

    // 0x140f82ec8: mov rsi, r11
    rsi = v7728;

    // 0x140f82ede: imul r8, rcx
    r8 = v7759;

    // 0x140f82ee2: mov rsi, rcx
    rsi = v7726;

    // 0x140f82eef: mov r8, qword ptr [rax]
    r8 = v6726;

    // 0x140f82ef6: mov rcx, qword ptr [rax + 8]
    rcx = v6320;

    // 0x140f82efe: mov rcx, qword ptr [rax + 0x30]
    rcx = v6407;

    // 0x140f82f09: mov rcx, qword ptr [rax + 0x88]
    rcx = v6642;

    // 0x140f82f17: mov r15, qword ptr [rax + 0xc0]
    r15 = v2390;

    // 0x140f82f1e: mov r8, qword ptr [rax + 0xe8]
    r8 = v6476;

    // 0x140f82f2c: mov r8, qword ptr [rax + 0x158]
    r8 = v2059;

    // 0x140f82f3a: mov r8, qword ptr [rax + 0x170]
    r8 = v6860;

    // 0x140f82f48: mov rax, qword ptr [rax + 0x198]
    rax = v6948;

    // 0x140f82f74: mov r10, r13
    r10 = v7332;

    // 0x140f82f8e: mov r8, rdx
    r8 = v7317;

    // 0x140f82fbe: imul rdi, rax
    rdi = v7990;

    // 0x140f82fe3: mov r14, rdx
    r14 = v7317;

    // 0x140f82ff3: mov rax, r15
    rax = v7860;

    // 0x140f8300e: mov r12, qword ptr [rbp - 0x70]
    r12 = v7685;

    // 0x140f83012: imul r15, r12
    r15 = v8101;

    // 0x140f8301f: mov rbx, rsi
    rbx = v7787;

    // 0x140f83022: imul r8, rsi
    r8 = v8125;

    // 0x140f83029: mov rsi, rax
    rsi = v8070;

    // 0x140f83052: mov rcx, rdx
    rcx = v8063;

    // 0x140f8305e: mov rdx, qword ptr [rbp - 0x10]
    rdx = v7948;

    // 0x140f83062: imul rax, rdx
    rax = v8192;

    // 0x140f83087: mov rcx, qword ptr [rbp - 0x48]
    rcx = v8072;

    // 0x140f8309e: mov r13, r10
    r13 = v7938;

    // 0x140f830a4: imul rcx, r12
    rcx = v8272;

    // 0x140f830af: imul rax, rbx
    rax = v8311;

    // 0x140f830cc: mov r11, rsi
    r11 = v8147;

    // 0x140f830dc: imul r14, rdx
    r14 = v8360;

    // 0x140f830e3: mov rax, qword ptr [rbp - 0x18]
    rax = v7526;

    // 0x140f830ee: imul rax, r12
    rax = v8419;

    // 0x140f830f8: imul rdi, rbx
    rdi = v8439;

    // 0x140f8311e: mov r10, qword ptr [rbp - 0x28]
    r10 = v7406;

    // 0x140f83122: xor r10, rdi
    r10 = v8498;

    // 0x140f83129: mov rcx, r10
    rcx = v8509;

    // 0x140f83130: mov rsi, r10
    rsi = v8509;

    // 0x140f8315f: mov r9, qword ptr [rbp - 0x68]
    r9 = v7319;

    // 0x140f83163: mov r10, r9
    r10 = v8580;

    // 0x140f83166: xor r10, rax
    r10 = v8578;

    // 0x140f8316d: mov rcx, r10
    rcx = v8591;

    // 0x140f83174: mov rdi, r10
    rdi = v8591;

    // 0x140f83197: mov r11, r9
    r11 = v8580;

    // 0x140f8319a: xor r11, r10
    r11 = v8649;

    // 0x140f831a1: mov rcx, r11
    rcx = v8660;

    // 0x140f831a8: mov rax, r11
    rax = v8660;

    // 0x140f831d3: mov r10, r9
    r10 = v8580;

    // 0x140f831d6: xor r10, rdi
    r10 = v8716;

    // 0x140f831dd: mov rcx, r10
    rcx = v8727;

    // 0x140f831e4: mov r14, r10
    r14 = v8727;

    // 0x140f83212: imul rdi, r12
    rdi = v8785;

    // 0x140f8322a: mov r14, r9
    r14 = v8580;

    // 0x140f8322d: xor r14, r11
    r14 = v8813;

    // 0x140f83234: mov rcx, r14
    rcx = v8824;

    // 0x140f8323b: mov r15, r14
    r15 = v8824;

    // 0x140f83242: shr r15, cl
    r15 = v8839;

    // 0x140f83267: mov rdx, rcx
    rdx = v8885;

    // 0x140f83278: mov r11, r9
    r11 = v8580;

    // 0x140f8327b: xor r11, r10
    r11 = v8905;

    // 0x140f83282: mov rcx, r11
    rcx = v8916;

    // 0x140f83289: mov r9, r11
    r9 = v8916;

    // 0x140f832a1: mov rcx, r9
    rcx = v8956;

    // 0x140f832b8: add rax, rdi
    rax = v8793;

    // 0x140f832c5: mov r9, qword ptr [rbp - 0x78]
    r9 = v7901;

    // 0x140f832c9: mov r11, r9
    r11 = v9008;

    // 0x140f832d3: mov rcx, r11
    rcx = v9019;

    // 0x140f832da: mov r10, r11
    r10 = v9019;

    // 0x140f832ee: mov r15, r9
    r15 = v9008;

    // 0x140f832f8: mov rcx, r15
    rcx = v9059;

    // 0x140f832ff: mov r12, r15
    r12 = v9059;

    // 0x140f83331: mov rsi, r9
    rsi = v9008;

    // 0x140f83334: mov r14, r9
    r14 = v9008;

    // 0x140f8333e: mov rcx, r14
    rcx = v9139;

    // 0x140f83345: mov r15, r14
    r15 = v9139;

    // 0x140f83369: mov r9, qword ptr [rbp - 0x20]
    r9 = v8133;

    // 0x140f83384: imul r13, rdx
    r13 = v9219;

    // 0x140f83398: mov r15, rsi
    r15 = v9128;

    // 0x140f8339b: mov rdi, rsi
    rdi = v9128;

    // 0x140f833a5: mov rcx, r15
    rcx = v9253;

    // 0x140f833ac: mov r12, r15
    r12 = v9253;

    // 0x140f833bd: mov rsi, r9
    rsi = v9197;

    // 0x140f833dd: mov rdx, qword ptr [rbp - 0x40]
    rdx = v8232;

    // 0x140f833f3: mov rbx, rdx
    rbx = v9331;

    // 0x140f8340b: mov rcx, rdi
    rcx = v9360;

    // 0x140f83412: mov r11, rdi
    r11 = v9360;

    // 0x140f8343d: lea rcx, [rsi + r13]
    rcx = v9227;

    // 0x140f83462: mov r15, r9
    r15 = v9323;

    // 0x140f83465: xor r15, r11
    r15 = v9468;

    // 0x140f8346c: mov rcx, r15
    rcx = v9479;

    // 0x140f83473: mov r10, r15
    r10 = v9479;

    // 0x140f8348a: mov rdi, r9
    rdi = v9323;

    // 0x140f8348d: xor rdi, r12
    rdi = v9515;

    // 0x140f83494: mov rcx, rdi
    rcx = v9526;

    // 0x140f8349b: mov r15, rdi
    r15 = v9526;

    // 0x140f834bd: mov r11, r9
    r11 = v9323;

    // 0x140f834c0: mov r14, r9
    r14 = v9323;

    // 0x140f834c3: xor r11, rdi
    r11 = v9577;

    // 0x140f834ca: mov rcx, r11
    rcx = v9590;

    // 0x140f834d1: mov r12, r11
    r12 = v9590;

    // 0x140f834ff: mov r9, qword ptr [rbp - 0x60]
    r9 = v7938;

    // 0x140f83506: mov rbx, qword ptr [rbp - 0x10]
    rbx = v7948;

    // 0x140f83515: imul rdx, r9
    rdx = v9460;

    // 0x140f8353c: mov r11, r14
    r11 = v9581;

    // 0x140f8353f: mov r15, r14
    r15 = v9581;

    // 0x140f83542: xor r11, rdi
    r11 = v9709;

    // 0x140f83549: mov rcx, r11
    rcx = v9722;

    // 0x140f83550: mov r12, r11
    r12 = v9722;

    // 0x140f83564: mov r9, qword ptr [rbp - 0x38]
    r9 = v8459;

    // 0x140f83568: mov r14, qword ptr [rbp - 0x30]
    r14 = v8548;

    // 0x140f835aa: mov r11, r15
    r11 = v9713;

    // 0x140f835ad: xor r11, r8
    r11 = v9816;

    // 0x140f835b4: mov rcx, r11
    rcx = v9838;

    // 0x140f835bb: mov r9, r11
    r9 = v9838;

    // 0x140f835d3: mov rcx, r9
    rcx = v9878;

    // 0x140f835dc: sub rcx, rsi
    rcx = v9906;

    // 0x140f83605: add rax, rsi
    rax = v9956;

    // 0x140f83608: mov r11, qword ptr [rbp - 8]
    r11 = v9331;

    // 0x140f8360c: or r11, qword ptr [rbp - 0x90]
    r11 = v9199;

    // 0x140f83617: mov r9, qword ptr [rbp - 0x60]
    r9 = v7938;

    // 0x140f83626: mov rcx, qword ptr [rbp - 0x50]
    rcx = v7821;

    // 0x140f8362a: sub rcx, r15
    rcx = v10032;

    // 0x140f8362d: or r11, qword ptr [rbp - 0x18]
    r11 = v9989;

    // 0x140f83631: mov rsi, qword ptr [rbp - 0x20]
    rsi = v9668;

    // 0x140f83635: mov r12, qword ptr [rbp - 0x70]
    r12 = v7685;

    // 0x140f83639: or rsi, r12
    rsi = v10049;

    // 0x140f8363c: or rsi, r11
    rsi = v10053;

    // 0x140f8363f: or rsi, rdi
    rsi = v10060;

    // 0x140f83642: imul rcx, rsi
    rcx = v10034;

    // 0x140f83646: mov rdi, rsi
    rdi = v10067;

    // 0x140f8364d: add rcx, r15
    rcx = v10074;

    // 0x140f83669: mov r14, qword ptr [rbp - 0xa0]
    r14 = v7371;

    // 0x140f83677: mov r15, qword ptr [rbp - 0xa8]
    r15 = v7847;

    // 0x140f8367e: mov ecx, r15d
    rcx = t142;

    // 0x140f83681: and ecx, 0xcc9078e8
    rcx = t143;

    // 0x140f83687: add rcx, rcx
    rcx = t144;

    // 0x140f83694: add rax, r15
    rax = t145;

    // 0x140f83697: mov rdx, rax
    rdx = v10169;

    // 0x140f8369a: sub rax, rcx
    rax = t146;

    // 0x140f836a7: and rdx, r10
    rdx = t147;

    // 0x140f836aa: mov r13, r15
    r13 = v10146;

    // 0x140f836ad: shr r13, 0x21
    r13 = t148;

    // 0x140f836b1: mov rcx, r15
    rcx = v10146;

    // 0x140f836b4: shr rcx, 0x20
    rcx = t149;

    // 0x140f836b8: and ecx, 0x308bf3ad
    rcx = t150;

    // 0x140f836be: mov rsi, rdx
    rsi = v10189;

    // 0x140f836c1: shr rsi, 3
    rsi = t151;

    // 0x140f836cb: adc r13d, 0
    r13 = t152;

    // 0x140f836cf: and rax, r10
    rax = t153;

    // 0x140f836d5: sbb r13d, ecx
    r13 = t154;

    // 0x140f836d8: add r13d, 0x5845f9d6
    r13 = t155;

    // 0x140f836df: shl r13, 0x21
    r13 = t156;

    // 0x140f836e3: or r13, rax
    r13 = t157;

    // 0x140f836e6: mov r8, qword ptr [rbp - 0xb0]
    r8 = v7834;

    // 0x140f836ed: sub r8, r13
    r8 = t158;

    // 0x140f836f0: imul r8, rdi
    r8 = v10297;

    // 0x140f836fe: mov rdi, qword ptr [rbp - 0x28]
    rdi = v7406;

    // 0x140f83702: mov rsi, rdi
    rsi = v10311;

    // 0x140f83705: xor rsi, rdx
    rsi = v10309;

    // 0x140f8370c: mov rcx, rsi
    rcx = v10322;

    // 0x140f83713: mov rax, rsi
    rax = v10322;

    // 0x140f8371d: add r8, r13
    r8 = t159;

    // 0x140f83735: mov rsi, rdi
    rsi = v10311;

    // 0x140f83738: xor rsi, rdx
    rsi = v10381;

    // 0x140f8373f: mov rcx, rsi
    rcx = v10392;

    // 0x140f83742: mov rdi, rsi
    rdi = v10392;

    // 0x140f83792: sub r15, r13
    r15 = t160;

    // 0x140f83795: imul rcx, r12
    rcx = v10473;

    // 0x140f837aa: mov rax, qword ptr [rbp - 0x68]
    rax = v7319;

    // 0x140f837ae: add rdx, rax
    rdx = v10495;

    // 0x140f837bb: imul rbx, r12
    rbx = v10099;

    // 0x140f837c9: imul rdi, r12
    rdi = v10547;

    // 0x140f837cd: mov rsi, qword ptr [rbp - 0x18]
    rsi = v8885;

    // 0x140f837d1: or r12, rsi
    r12 = v10051;

    // 0x140f837d4: imul r12, r15
    r12 = v10481;

    // 0x140f837d8: mov rax, qword ptr [rbp - 0x78]
    rax = v7901;

    // 0x140f837dc: sub rax, r13
    rax = t161;

    // 0x140f837df: add r13, r12
    r13 = t162;

    // 0x140f837e2: sub rax, r12
    rax = t163;

    // 0x140f837e5: sub r15, r12
    r15 = t164;

    // 0x140f837e8: imul rax, qword ptr [rbp - 8]
    rax = v10584;

    // 0x140f837ed: add r13, rax
    r13 = t165;

    // 0x140f837f0: sub r15, rax
    r15 = t166;

    // 0x140f837f3: mov r9, qword ptr [rbp - 0x20]
    r9 = v9668;

    // 0x140f837f7: or r9, qword ptr [rbp - 0x10]
    r9 = v10620;

    // 0x140f837fb: imul r15, r9
    r15 = v10612;

    // 0x140f837ff: add r15, r13
    r15 = t167;

    // 0x140f83809: mov rax, qword ptr [rbp - 0x98]
    rax = v9713;

    // 0x140f83810: mov r12, rax
    r12 = v10652;

    // 0x140f83830: or r10, r12
    r10 = v10690;

    // 0x140f83833: mov r15, qword ptr [rbp - 0xc0]
    r15 = v7862;

    // 0x140f8383a: sub r15, r10
    r15 = v10711;

    // 0x140f8383d: mov r12, qword ptr [rbp - 0x30]
    r12 = v10067;

    // 0x140f83841: imul r15, r12
    r15 = v10713;

    // 0x140f83845: add r15, r10
    r15 = v10723;

    // 0x140f8385e: add r10, qword ptr [rbp - 0x28]
    r10 = v10495;

    // 0x140f83868: sub r10, rdx
    r10 = v10760;

    // 0x140f8386b: add rcx, rdx
    rcx = v10768;

    // 0x140f8387f: add rdx, r10
    rdx = v10802;

    // 0x140f83889: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v7875;

    // 0x140f83890: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v7916;

    // 0x140f83897: sub rcx, rdx
    rcx = v10825;

    // 0x140f8389a: imul r11, rcx
    r11 = v10829;

    // 0x140f8389e: sub rax, rdx
    rax = v10652;

    // 0x140f838a1: sub rax, r11
    rax = t168;

    // 0x140f838a4: imul rax, r9
    rax = v10849;

    // 0x140f838a8: add rax, r11
    rax = t169;

    // 0x140f838ab: add rax, rdx
    rax = v10861;

    // 0x140f838b5: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v7888;

    // 0x140f838bc: mov rax, qword ptr [rbp - 0x40]
    rax = v9694;

    // 0x140f838c0: sub rcx, rax
    rcx = v10888;

    // 0x140f838c3: imul rcx, r12
    rcx = v10892;

    // 0x140f838c7: add rcx, rax
    rcx = v10900;

    // 0x140f838db: mov r8, qword ptr [rbp - 0x80]
    r8 = v7808;

    // 0x140f838e6: mov r10, rsi
    r10 = v10553;

    // 0x140f838ed: sub rax, rcx
    rax = v10890;

    // 0x140f838fa: add rdx, rax
    rdx = v10957;

    // 0x140f83907: add rsi, rcx
    rsi = v10967;

    // 0x140f8390a: imul rdx, r9
    rdx = v10959;

    // 0x140f83926: mov rsi, r8
    rsi = v10925;

    // 0x140f83929: mov rax, qword ptr [rbp - 0x58]
    rax = v8620;

    // 0x140f8394d: imul rdx, r9
    rdx = v11031;

    // 0x140f8396e: mov rax, qword ptr [rbp - 0xb8]
    rax = v8147;

    // 0x140f83985: add rdx, rcx
    rdx = v11098;

    // 0x140f839a0: sub rdi, rcx
    rdi = v10549;

    // 0x140f839b0: imul rdx, qword ptr [rbp - 8]
    rdx = v11149;

    // 0x140f839c5: imul rsi, r9
    rsi = v11171;

    // 0x140f839cc: add rbx, rcx
    rbx = v11183;

    // 0x140f839e6: mov r12, r14
    r12 = v10122;

    // 0x140f839f0: pop rbp
    rbp = v7290;

    // 0x14038d643: mov rax, qword ptr [r12 + 0x1a0]
    rax = v11053;

    // 0x14038d64b: mov rbx, qword ptr [r12 + 0x1a8]
    rbx = v11106;

    // 0x14038d65a: mov rsp, r12
    rsp = v11233;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    zmm0 = t170;
    zmm0 = t171;
    zmm0 = t172;
    zmm0 = t173;
    zmm0 = t174;
    zmm0 = t175;
    zmm0 = t176;
    zmm0 = t177;
    zmm0 = t178;
    zmm0 = t179;

    // 0x14038d691: mov r12, rsp
    r12 = v12055;

    // 0x140f82d41: mov rbp, rsp
    rbp = v12147;

    // 0x140f82d5f: mov r13, qword ptr [r12 + 0x1a0]
    r13 = v12108;

    // 0x140f82d81: mov r8, rax
    r8 = v12195;

    // 0x140f82d84: mov r10, rax
    r10 = v12195;

    // 0x140f82d87: xor r8, rsi
    r8 = v12197;

    // 0x140f82d8e: mov rcx, r8
    rcx = v12210;

    // 0x140f82d95: mov rax, r12
    rax = v12064;

    // 0x140f82d98: mov r9, r8
    r9 = v12210;

    // 0x140f82dba: mov r8, r10
    r8 = v12201;

    // 0x140f82dbd: mov rbx, r10
    rbx = v12201;

    // 0x140f82dc0: xor r8, rsi
    r8 = v12254;

    // 0x140f82dc7: mov rcx, r8
    rcx = v12267;

    // 0x140f82dce: mov r10, r8
    r10 = v12267;

    // 0x140f82df9: mov r8, rbx
    r8 = v12258;

    // 0x140f82dfc: mov r14, rbx
    r14 = v12258;

    // 0x140f82e03: xor r8, rsi
    r8 = v12323;

    // 0x140f82e0a: mov rcx, r8
    rcx = v12347;

    // 0x140f82e11: mov rbx, r8
    rbx = v12347;

    // 0x140f82e1b: mov rcx, r12
    rcx = v12241;

    // 0x140f82e21: mov r10, rcx
    r10 = v12378;

    // 0x140f82e52: or rcx, r11
    rcx = v12316;

    // 0x140f82e63: mov rbx, r14
    rbx = v12327;

    // 0x140f82e66: xor rbx, r11
    rbx = v12463;

    // 0x140f82e6d: mov rcx, rbx
    rcx = v12474;

    // 0x140f82e74: mov r14, rbx
    r14 = v12474;

    // 0x140f82ea7: imul rbx, rcx
    rbx = v12531;

    // 0x140f82ebe: mov rcx, rsi
    rcx = v12576;

    // 0x140f82ec8: mov rsi, r11
    rsi = v12580;

    // 0x140f82ede: imul r8, rcx
    r8 = v12611;

    // 0x140f82ee2: mov rsi, rcx
    rsi = v12578;

    // 0x140f82eef: mov r8, qword ptr [rax]
    r8 = v12087;

    // 0x140f82ef6: mov rcx, qword ptr [rax + 8]
    rcx = v10091;

    // 0x140f82efe: mov rcx, qword ptr [rax + 0x30]
    rcx = v10351;

    // 0x140f82f09: mov rcx, qword ptr [rax + 0x88]
    rcx = v10633;

    // 0x140f82f1e: mov r8, qword ptr [rax + 0xe8]
    r8 = v10727;

    // 0x140f82f2c: mov r8, qword ptr [rax + 0x158]
    r8 = v10869;

    // 0x140f82f3a: mov r8, qword ptr [rax + 0x170]
    r8 = v10904;

    // 0x140f82f5d: mov rax, qword ptr [r8 + rdi]
    rax = v7901;

    // 0x140f82f74: mov r10, r13
    r10 = v12184;

    // 0x140f82f8e: mov r8, rdx
    r8 = v12169;

    // 0x140f82fe3: mov r14, rdx
    r14 = v12169;

    // 0x140f82ff3: mov rax, r15
    rax = v12712;

    // 0x140f8300e: mov r12, qword ptr [rbp - 0x70]
    r12 = v12537;

    // 0x140f83012: imul r15, r12
    r15 = v12953;

    // 0x140f8301f: mov rbx, rsi
    rbx = v12639;

    // 0x140f83022: imul r8, rsi
    r8 = v12977;

    // 0x140f83029: mov rsi, rax
    rsi = v12922;

    // 0x140f83052: mov rcx, rdx
    rcx = v12915;

    // 0x140f8305e: mov rdx, qword ptr [rbp - 0x10]
    rdx = v12800;

    // 0x140f83066: add rcx, rax
    rcx = v13070;

    // 0x140f83087: mov rcx, qword ptr [rbp - 0x48]
    rcx = v12924;

    // 0x140f8309e: mov r13, r10
    r13 = v12790;

    // 0x140f830a4: imul rcx, r12
    rcx = v13124;

    // 0x140f830af: imul rax, rbx
    rax = v13163;

    // 0x140f830cc: mov r11, rsi
    r11 = v12999;

    // 0x140f830e0: add r8, r14
    r8 = v13249;

    // 0x140f830e3: mov rax, qword ptr [rbp - 0x18]
    rax = v12378;

    // 0x140f830ee: imul rax, r12
    rax = v13271;

    // 0x140f830f8: imul rdi, rbx
    rdi = v13291;

    // 0x140f8311e: mov r10, qword ptr [rbp - 0x28]
    r10 = v12258;

    // 0x140f83122: xor r10, rdi
    r10 = v13350;

    // 0x140f83129: mov rcx, r10
    rcx = v13361;

    // 0x140f83130: mov rsi, r10
    rsi = v13361;

    // 0x140f8315f: mov r9, qword ptr [rbp - 0x68]
    r9 = v12171;

    // 0x140f83163: mov r10, r9
    r10 = v13432;

    // 0x140f83166: xor r10, rax
    r10 = v13430;

    // 0x140f8316d: mov rcx, r10
    rcx = v13443;

    // 0x140f83174: mov rdi, r10
    rdi = v13443;

    // 0x140f83197: mov r11, r9
    r11 = v13432;

    // 0x140f8319a: xor r11, r10
    r11 = v13501;

    // 0x140f831a1: mov rcx, r11
    rcx = v13512;

    // 0x140f831a8: mov rax, r11
    rax = v13512;

    // 0x140f831d3: mov r10, r9
    r10 = v13432;

    // 0x140f831d6: xor r10, rdi
    r10 = v13568;

    // 0x140f831dd: mov rcx, r10
    rcx = v13579;

    // 0x140f831e4: mov r14, r10
    r14 = v13579;

    // 0x140f83212: imul rdi, r12
    rdi = v13637;

    // 0x140f8322a: mov r14, r9
    r14 = v13432;

    // 0x140f8322d: xor r14, r11
    r14 = v13665;

    // 0x140f83234: mov rcx, r14
    rcx = v13676;

    // 0x140f8323b: mov r15, r14
    r15 = v13676;

    // 0x140f83242: shr r15, cl
    r15 = v13691;

    // 0x140f83267: mov rdx, rcx
    rdx = v13737;

    // 0x140f83278: mov r11, r9
    r11 = v13432;

    // 0x140f8327b: xor r11, r10
    r11 = v13757;

    // 0x140f83282: mov rcx, r11
    rcx = v13768;

    // 0x140f83289: mov r9, r11
    r9 = v13768;

    // 0x140f832a1: mov rcx, r9
    rcx = v13808;

    // 0x140f832b8: add rax, rdi
    rax = v13645;

    // 0x140f832c5: mov r9, qword ptr [rbp - 0x78]
    r9 = v12753;

    // 0x140f832c9: mov r11, r9
    r11 = v13860;

    // 0x140f832cc: xor r11, rdi
    r11 = v13858;

    // 0x140f832d3: mov rcx, r11
    rcx = v13871;

    // 0x140f832da: mov r10, r11
    r10 = v13871;

    // 0x140f832ee: mov r15, r9
    r15 = v13860;

    // 0x140f832f1: xor r15, r14
    r15 = v13900;

    // 0x140f832f8: mov rcx, r15
    rcx = v13911;

    // 0x140f832ff: mov r12, r15
    r12 = v13911;

    // 0x140f83331: mov rsi, r9
    rsi = v13860;

    // 0x140f83334: mov r14, r9
    r14 = v13860;

    // 0x140f83337: xor r14, r11
    r14 = v13978;

    // 0x140f8333e: mov rcx, r14
    rcx = v13991;

    // 0x140f83345: mov r15, r14
    r15 = v13991;

    // 0x140f83369: mov r9, qword ptr [rbp - 0x20]
    r9 = v12985;

    // 0x140f83384: imul r13, rdx
    r13 = v14071;

    // 0x140f83398: mov r15, rsi
    r15 = v13980;

    // 0x140f8339b: mov rdi, rsi
    rdi = v13980;

    // 0x140f8339e: xor r15, r11
    r15 = v14092;

    // 0x140f833a5: mov rcx, r15
    rcx = v14105;

    // 0x140f833ac: mov r12, r15
    r12 = v14105;

    // 0x140f833bd: mov rsi, r9
    rsi = v14049;

    // 0x140f833dd: mov rdx, qword ptr [rbp - 0x40]
    rdx = v13084;

    // 0x140f833e1: mov r9, qword ptr [rcx + rdx]
    r9 = v12861;

    // 0x140f833f3: mov rbx, rdx
    rbx = v14183;

    // 0x140f83404: xor rdi, rdx
    rdi = v14203;

    // 0x140f8340b: mov rcx, rdi
    rcx = v14212;

    // 0x140f83412: mov r11, rdi
    r11 = v14212;

    // 0x140f8343d: lea rcx, [rsi + r13]
    rcx = v14079;

    // 0x140f83462: mov r15, r9
    r15 = v14175;

    // 0x140f8346c: mov rcx, r15
    rcx = v14331;

    // 0x140f83473: mov r10, r15
    r10 = v14331;

    // 0x140f8347a: shr r10, cl
    r10 = v14346;

    // 0x140f8348a: mov rdi, r9
    rdi = v14175;

    // 0x140f83494: mov rcx, rdi
    rcx = v14378;

    // 0x140f8349b: mov r15, rdi
    r15 = v14378;

    // 0x140f834bd: mov r11, r9
    r11 = v14175;

    // 0x140f834c0: mov r14, r9
    r14 = v14175;

    // 0x140f834ca: mov rcx, r11
    rcx = v14442;

    // 0x140f834d1: mov r12, r11
    r12 = v14442;

    // 0x140f834ff: mov r9, qword ptr [rbp - 0x60]
    r9 = v12790;

    // 0x140f83506: mov rbx, qword ptr [rbp - 0x10]
    rbx = v12800;

    // 0x140f83526: mov rcx, qword ptr [rcx + r8]
    rcx = v12861;

    // 0x140f8353c: mov r11, r14
    r11 = v14433;

    // 0x140f8353f: mov r15, r14
    r15 = v14433;

    // 0x140f83549: mov rcx, r11
    rcx = v14574;

    // 0x140f83550: mov r12, r11
    r12 = v14574;

    // 0x140f83564: mov r9, qword ptr [rbp - 0x38]
    r9 = v13311;

    // 0x140f83568: mov r14, qword ptr [rbp - 0x30]
    r14 = v13400;

    // 0x140f835aa: mov r11, r15
    r11 = v14565;

    // 0x140f835b4: mov rcx, r11
    rcx = v14690;

    // 0x140f835bb: mov r9, r11
    r9 = v14690;

    // 0x140f835d3: mov rcx, r9
    rcx = v14730;

    // 0x140f835dc: sub rcx, rsi
    rcx = v14758;

    // 0x140f835df: sub rcx, rdx
    rcx = v14766;

    // 0x140f835fa: add rax, rdx
    rax = v14800;

    // 0x140f83605: add rax, rsi
    rax = v14808;

    // 0x140f83608: mov r11, qword ptr [rbp - 8]
    r11 = v14183;

    // 0x140f8360c: or r11, qword ptr [rbp - 0x90]
    r11 = v14051;

    // 0x140f83617: mov r9, qword ptr [rbp - 0x60]
    r9 = v12790;

    // 0x140f83626: mov rcx, qword ptr [rbp - 0x50]
    rcx = v12673;

    // 0x140f8362a: sub rcx, r15
    rcx = t180;

    // 0x140f8362d: or r11, qword ptr [rbp - 0x18]
    r11 = v14841;

    // 0x140f83631: mov rsi, qword ptr [rbp - 0x20]
    rsi = v14520;

    // 0x140f83635: mov r12, qword ptr [rbp - 0x70]
    r12 = v12537;

    // 0x140f83639: or rsi, r12
    rsi = v14903;

    // 0x140f8363c: or rsi, r11
    rsi = v14905;

    // 0x140f8363f: or rsi, rdi
    rsi = v14912;

    // 0x140f83642: imul rcx, rsi
    rcx = v14886;

    // 0x140f83646: mov rdi, rsi
    rdi = v14919;

    // 0x140f8364d: add rcx, r15
    rcx = t181;

    // 0x140f83669: mov r14, qword ptr [rbp - 0xa0]
    r14 = v12223;

    // 0x140f83677: mov r15, qword ptr [rbp - 0xa8]
    r15 = v12699;

    // 0x140f8367e: mov ecx, r15d
    rcx = t182;

    // 0x140f83681: and ecx, 0xcc9078e8
    rcx = t183;

    // 0x140f83687: add rcx, rcx
    rcx = t184;

    // 0x140f83694: add rax, r15
    rax = t185;

    // 0x140f83697: mov rdx, rax
    rdx = v15021;

    // 0x140f8369a: sub rax, rcx
    rax = t186;

    // 0x140f836a7: and rdx, r10
    rdx = t187;

    // 0x140f836aa: mov r13, r15
    r13 = v14998;

    // 0x140f836ad: shr r13, 0x21
    r13 = t188;

    // 0x140f836b1: mov rcx, r15
    rcx = v14998;

    // 0x140f836b4: shr rcx, 0x20
    rcx = t189;

    // 0x140f836b8: and ecx, 0x308bf3ad
    rcx = t190;

    // 0x140f836be: mov rsi, rdx
    rsi = v15041;

    // 0x140f836c1: shr rsi, 3
    rsi = t191;

    // 0x140f836cb: adc r13d, 0
    r13 = t192;

    // 0x140f836cf: and rax, r10
    rax = t193;

    // 0x140f836d5: sbb r13d, ecx
    r13 = t194;

    // 0x140f836d8: add r13d, 0x5845f9d6
    r13 = t195;

    // 0x140f836df: shl r13, 0x21
    r13 = t196;

    // 0x140f836e3: or r13, rax
    r13 = t197;

    // 0x140f836e6: mov r8, qword ptr [rbp - 0xb0]
    r8 = v12686;

    // 0x140f836ed: sub r8, r13
    r8 = t198;

    // 0x140f836f0: imul r8, rdi
    r8 = v15149;

    // 0x140f836fe: mov rdi, qword ptr [rbp - 0x28]
    rdi = v12258;

    // 0x140f83702: mov rsi, rdi
    rsi = v15163;

    // 0x140f83705: xor rsi, rdx
    rsi = v15161;

    // 0x140f8370c: mov rcx, rsi
    rcx = v15174;

    // 0x140f83713: mov rax, rsi
    rax = v15174;

    // 0x140f8371d: add r8, r13
    r8 = t199;

    // 0x140f83735: mov rsi, rdi
    rsi = v15163;

    // 0x140f83738: xor rsi, rdx
    rsi = v15233;

    // 0x140f8373f: mov rcx, rsi
    rcx = v15244;

    // 0x140f83742: mov rdi, rsi
    rdi = v15244;

    // 0x140f83792: sub r15, r13
    r15 = t200;

    // 0x140f83795: imul rcx, r12
    rcx = v15325;

    // 0x140f837aa: mov rax, qword ptr [rbp - 0x68]
    rax = v12171;

    // 0x140f837ae: add rdx, rax
    rdx = v15347;

    // 0x140f837bb: imul rbx, r12
    rbx = v14951;

    // 0x140f837c9: imul rdi, r12
    rdi = v15399;

    // 0x140f837cd: mov rsi, qword ptr [rbp - 0x18]
    rsi = v13737;

    // 0x140f837d1: or r12, rsi
    r12 = v14903;

    // 0x140f837d4: imul r12, r15
    r12 = v15333;

    // 0x140f837d8: mov rax, qword ptr [rbp - 0x78]
    rax = v12753;

    // 0x140f837dc: sub rax, r13
    rax = t201;

    // 0x140f837df: add r13, r12
    r13 = t202;

    // 0x140f837e2: sub rax, r12
    rax = t203;

    // 0x140f837e5: sub r15, r12
    r15 = t204;

    // 0x140f837e8: imul rax, qword ptr [rbp - 8]
    rax = v15436;

    // 0x140f837ed: add r13, rax
    r13 = t205;

    // 0x140f837f0: sub r15, rax
    r15 = t206;

    // 0x140f837f3: mov r9, qword ptr [rbp - 0x20]
    r9 = v14520;

    // 0x140f837f7: or r9, qword ptr [rbp - 0x10]
    r9 = v14661;

    // 0x140f837ff: add r15, r13
    r15 = v15456;

    // 0x140f83809: mov rax, qword ptr [rbp - 0x98]
    rax = v14565;

    // 0x140f83810: mov r12, rax
    r12 = v15504;

    // 0x140f83833: mov r15, qword ptr [rbp - 0xc0]
    r15 = v12714;

    // 0x140f8383a: sub r15, r10
    r15 = t207;

    // 0x140f8383d: mov r12, qword ptr [rbp - 0x30]
    r12 = v14919;

    // 0x140f83841: imul r15, r12
    r15 = v15565;

    // 0x140f83845: add r15, r10
    r15 = t208;

    // 0x140f8385e: add r10, qword ptr [rbp - 0x28]
    r10 = v15347;

    // 0x140f83868: sub r10, rdx
    r10 = v15612;

    // 0x140f8386b: add rcx, rdx
    rcx = v15620;

    // 0x140f8387f: add rdx, r10
    rdx = v15654;

    // 0x140f83889: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v12727;

    // 0x140f83890: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v12768;

    // 0x140f83897: sub rcx, rdx
    rcx = t209;

    // 0x140f8389a: imul r11, rcx
    r11 = v15681;

    // 0x140f838a1: sub rax, r11
    rax = t210;

    // 0x140f838a8: add rax, r11
    rax = v15689;

    // 0x140f838ab: add rax, rdx
    rax = t211;

    // 0x140f838b5: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v12740;

    // 0x140f838bc: mov rax, qword ptr [rbp - 0x40]
    rax = v14546;

    // 0x140f838c0: sub rcx, rax
    rcx = t212;

    // 0x140f838c3: imul rcx, r12
    rcx = v15744;

    // 0x140f838c7: add rcx, rax
    rcx = t213;

    // 0x140f838db: mov r8, qword ptr [rbp - 0x80]
    r8 = v12660;

    // 0x140f838e6: mov r10, rsi
    r10 = v15405;

    // 0x140f838ed: sub rax, rcx
    rax = v15742;

    // 0x140f83907: add rsi, rcx
    rsi = v15819;

    // 0x140f8390e: add rsi, rdx
    rsi = v15821;

    // 0x140f83926: mov rsi, r8
    rsi = v15777;

    // 0x140f83929: mov rax, qword ptr [rbp - 0x58]
    rax = v13472;

    // 0x140f83951: add rcx, rdx
    rcx = v15893;

    // 0x140f8396e: mov rax, qword ptr [rbp - 0xb8]
    rax = v12999;

    // 0x140f83985: add rdx, rcx
    rdx = v15950;

    // 0x140f839a0: sub rdi, rcx
    rdi = v15401;

    // 0x140f839b0: imul rdx, qword ptr [rbp - 8]
    rdx = v16001;

    // 0x140f839cc: add rbx, rcx
    rbx = v16035;

    // 0x140f839d2: add rbx, rsi
    rbx = v16051;

    // 0x140f839e6: mov r12, r14
    r12 = v14974;

    // 0x140f839f0: pop rbp
    rbp = v11243;

    // 0x14048a61f: mov rsp, r12
    rsp = v16085;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v14943;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v15203;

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
    rsi = v15485;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v15579;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v15658;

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
    rdi = v15721;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v15756;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14048a62f: ret
    rsp = 0x7fff001ff080;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t214;
    *(uint8_t*)0x7fff001fee4e = t215;
    *(uint8_t*)0x7fff001fee4d = t216;
    *(uint8_t*)0x7fff001fee4c = t217;
    *(uint8_t*)0x7fff001fee4b = t218;
    *(uint8_t*)0x7fff001fee4a = t219;
    *(uint8_t*)0x7fff001fee49 = t220;
    *(uint64_t*)0x7fff001fee48 = v2048;

    // 0x14038d068: movups xmmword ptr [rsp + 0x18], xmm2
    *(uint128_t*)0x7fff001fee50 = 0x0;

    // 0x14038d06d: movups xmmword ptr [rsp + 0x28], xmm12
    *(uint128_t*)0x7fff001fee60 = 0x0;

    // 0x14038d073: mov qword ptr [rsp + 0x38], r8
    *(uint8_t*)0x7fff001fee77 = t221;
    *(uint8_t*)0x7fff001fee76 = t222;
    *(uint8_t*)0x7fff001fee75 = t223;
    *(uint8_t*)0x7fff001fee74 = t224;
    *(uint8_t*)0x7fff001fee73 = t225;
    *(uint8_t*)0x7fff001fee72 = t226;
    *(uint8_t*)0x7fff001fee71 = t227;
    *(uint64_t*)0x7fff001fee70 = v2050;

    // 0x14038d078: movups xmmword ptr [rsp + 0x40], xmm9
    *(uint128_t*)0x7fff001fee78 = 0x0;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t228;
    *(uint8_t*)0x7fff001fee96 = t229;
    *(uint8_t*)0x7fff001fee95 = t230;
    *(uint8_t*)0x7fff001fee94 = t231;
    *(uint8_t*)0x7fff001fee93 = t232;
    *(uint8_t*)0x7fff001fee92 = t233;
    *(uint8_t*)0x7fff001fee91 = t234;
    *(uint64_t*)0x7fff001fee90 = v2054;

    // 0x14038d088: movups xmmword ptr [rsp + 0x60], xmm3
    *(uint128_t*)0x7fff001fee98 = 0x0;

    // 0x14038d08d: movups xmmword ptr [rsp + 0x70], xmm8
    *(uint8_t*)0x7fff001feeaf = 0x0;
    *(uint8_t*)0x7fff001feeae = 0x0;
    *(uint8_t*)0x7fff001feead = 0x0;
    *(uint8_t*)0x7fff001feeac = 0x0;
    *(uint8_t*)0x7fff001feeab = 0x0;
    *(uint8_t*)0x7fff001feeaa = 0x0;
    *(uint8_t*)0x7fff001feea9 = 0x0;
    *(uint128_t*)0x7fff001feea8 = 0x0;

    // 0x14038d09b: mov qword ptr [rsp + 0x90], rsi
    *(uint8_t*)0x7fff001feecf = t235;
    *(uint8_t*)0x7fff001feece = t236;
    *(uint8_t*)0x7fff001feecd = t237;
    *(uint8_t*)0x7fff001feecc = t238;
    *(uint8_t*)0x7fff001feecb = t239;
    *(uint8_t*)0x7fff001feeca = t240;
    *(uint8_t*)0x7fff001feec9 = t241;
    *(uint64_t*)0x7fff001feec8 = v2058;

    // 0x14038d0a6: mov qword ptr [rsp + 0xa0], rax
    *(uint64_t*)0x7fff001feed0 = v2267;

    // 0x14038d0b8: push rax
    *(uint64_t*)0x7fff001fee30 = v2281;

    // 0x14038d0c1: mov qword ptr [rsp + 0xb8], rax
    *(uint64_t*)0x7fff001feee8 = v2315;

    // 0x14038d0ca: movups xmmword ptr [rsp + 0xb8], xmm7
    *(uint128_t*)0x7fff001feef0 = 0x0;

    // 0x14038d171: push rax
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t242;
    *(uint8_t*)0x7fff001fee26 = t243;
    *(uint8_t*)0x7fff001fee25 = t244;
    *(uint8_t*)0x7fff001fee24 = t245;
    *(uint8_t*)0x7fff001fee23 = t246;
    *(uint8_t*)0x7fff001fee22 = t247;
    *(uint8_t*)0x7fff001fee21 = t248;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x14038d183: mov qword ptr [rsp + 0xe0], rbx
    *(uint64_t*)0x7fff001fef00 = v2390;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t249;
    *(uint8_t*)0x7fff001fef2e = t250;
    *(uint8_t*)0x7fff001fef2d = t251;
    *(uint8_t*)0x7fff001fef2c = t252;
    *(uint8_t*)0x7fff001fef2b = t253;
    *(uint8_t*)0x7fff001fef2a = t254;
    *(uint8_t*)0x7fff001fef29 = t255;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t256;
    *(uint8_t*)0x7fff001fef3e = t257;
    *(uint8_t*)0x7fff001fef3d = t258;
    *(uint8_t*)0x7fff001fef3c = t259;
    *(uint8_t*)0x7fff001fef3b = t260;
    *(uint8_t*)0x7fff001fef3a = t261;
    *(uint8_t*)0x7fff001fef39 = t262;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t263;
    *(uint8_t*)0x7fff001fef46 = t264;
    *(uint8_t*)0x7fff001fef45 = t265;
    *(uint8_t*)0x7fff001fef44 = t266;
    *(uint8_t*)0x7fff001fef43 = t267;
    *(uint8_t*)0x7fff001fef42 = t268;
    *(uint8_t*)0x7fff001fef41 = t269;
    *(uint64_t*)0x7fff001fef40 = v2055;

    // 0x14038d108: mov qword ptr [rsp + 0x110], r11
    *(uint64_t*)0x7fff001fef48 = 0x0;

    // 0x14038d110: movups xmmword ptr [rsp + 0x118], xmm11
    *(uint128_t*)0x7fff001fef50 = 0x0;

    // 0x14038d119: mov qword ptr [rsp + 0x128], rbp
    *(uint8_t*)0x7fff001fef67 = t270;
    *(uint8_t*)0x7fff001fef66 = t271;
    *(uint8_t*)0x7fff001fef65 = t272;
    *(uint8_t*)0x7fff001fef64 = t273;
    *(uint8_t*)0x7fff001fef63 = t274;
    *(uint8_t*)0x7fff001fef62 = t275;
    *(uint8_t*)0x7fff001fef61 = t276;
    *(uint64_t*)0x7fff001fef60 = v2057;

    // 0x14038d121: mov qword ptr [rsp + 0x130], r10
    *(uint64_t*)0x7fff001fef68 = 0x0;

    // 0x14038d129: movups xmmword ptr [rsp + 0x138], xmm4
    *(uint128_t*)0x7fff001fef70 = 0x0;

    // 0x14038d131: movups xmmword ptr [rsp + 0x148], xmm10
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t277;
    *(uint8_t*)0x7fff001fef96 = t278;
    *(uint8_t*)0x7fff001fef95 = t279;
    *(uint8_t*)0x7fff001fef94 = t280;
    *(uint8_t*)0x7fff001fef93 = t281;
    *(uint8_t*)0x7fff001fef92 = t282;
    *(uint8_t*)0x7fff001fef91 = t283;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t284;
    *(uint8_t*)0x7fff001fef9e = t285;
    *(uint8_t*)0x7fff001fef9d = t286;
    *(uint8_t*)0x7fff001fef9c = t287;
    *(uint8_t*)0x7fff001fef9b = t288;
    *(uint8_t*)0x7fff001fef9a = t289;
    *(uint8_t*)0x7fff001fef99 = t290;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t291;
    *(uint8_t*)0x7fff001fefb6 = t292;
    *(uint8_t*)0x7fff001fefb5 = t293;
    *(uint8_t*)0x7fff001fefb4 = t294;
    *(uint8_t*)0x7fff001fefb3 = t295;
    *(uint8_t*)0x7fff001fefb2 = t296;
    *(uint8_t*)0x7fff001fefb1 = t297;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x1403fb20b: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1400e5b1f: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1400e5b30: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141a12c41: push rbp
    *(uint8_t*)0x7fff001fee37 = t270;
    *(uint8_t*)0x7fff001fee36 = t271;
    *(uint8_t*)0x7fff001fee35 = t272;
    *(uint8_t*)0x7fff001fee34 = t273;
    *(uint8_t*)0x7fff001fee33 = t274;
    *(uint8_t*)0x7fff001fee32 = t275;
    *(uint8_t*)0x7fff001fee31 = t276;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141a12c50: mov qword ptr [rbp - 0x78], rax
    *(uint64_t*)0x7fff001fedb8 = v2792;

    // 0x141a12c59: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t298;
    *(uint8_t*)0x7fff001fede6 = t299;
    *(uint8_t*)0x7fff001fede5 = t300;
    *(uint8_t*)0x7fff001fede4 = t301;
    *(uint8_t*)0x7fff001fede3 = t302;
    *(uint8_t*)0x7fff001fede2 = t303;
    *(uint8_t*)0x7fff001fede1 = t304;
    *(uint64_t*)0x7fff001fede0 = v2805;

    // 0x141a12ca7: cmp r11, rsi
    *(bytes<0>*)<sym> = 0x92bef74a15e869c4;

    // 0x141a12cbe: cmp r11, rsi
    *(bytes<0>*)<sym> = 0xc38cd215cfb40d84;

    // 0x141a12cc5: mov qword ptr [rbp - 8], r14
    *(uint64_t*)0x7fff001fee28 = v2901;

    // 0x141a12cd6: cmp r11, rsi
    *(bytes<0>*)<sym> = 0xc38cd215cfb40d83;

    // 0x141a12cdd: mov qword ptr [rbp - 0xc0], r8
    *(uint64_t*)0x7fff001fed70 = v2931;

    // 0x141a12ced: mov qword ptr [rbp - 0x30], r9
    *(uint64_t*)0x7fff001fee00 = v2882;

    // 0x141a12d00: mov qword ptr [rbp - 0xb8], rdi
    *(uint8_t*)0x7fff001fed7f = t305;
    *(uint8_t*)0x7fff001fed7e = t306;
    *(uint8_t*)0x7fff001fed7d = t307;
    *(uint8_t*)0x7fff001fed7c = t308;
    *(uint8_t*)0x7fff001fed7b = t309;
    *(uint8_t*)0x7fff001fed7a = t310;
    *(uint8_t*)0x7fff001fed79 = t311;
    *(uint64_t*)0x7fff001fed78 = v2986;

    // 0x141a12d0f: mov qword ptr [rbp - 0xd0], r8
    *(uint8_t*)0x7fff001fed67 = t312;
    *(uint8_t*)0x7fff001fed66 = t313;
    *(uint8_t*)0x7fff001fed65 = t314;
    *(uint8_t*)0x7fff001fed64 = t315;
    *(uint8_t*)0x7fff001fed63 = t316;
    *(uint8_t*)0x7fff001fed62 = t317;
    *(uint8_t*)0x7fff001fed61 = t318;
    *(uint64_t*)0x7fff001fed60 = v2999;

    // 0x141a12d1e: mov qword ptr [rbp - 0x70], r10
    *(uint64_t*)0x7fff001fedc0 = v3012;

    // 0x141a12d2a: mov qword ptr [rbp - 0xc8], rdi
    *(uint8_t*)0x7fff001fed6f = t319;
    *(uint8_t*)0x7fff001fed6e = t320;
    *(uint8_t*)0x7fff001fed6d = t321;
    *(uint8_t*)0x7fff001fed6c = t322;
    *(uint8_t*)0x7fff001fed6b = t323;
    *(uint8_t*)0x7fff001fed6a = t324;
    *(uint8_t*)0x7fff001fed69 = t325;
    *(uint64_t*)0x7fff001fed68 = v3025;

    // 0x141a12d39: mov qword ptr [rbp - 0x28], rdi
    *(uint64_t*)0x7fff001fee08 = v3038;

    // 0x141a12d45: mov qword ptr [rbp - 0x40], r9
    *(uint8_t*)0x7fff001fedf7 = t326;
    *(uint8_t*)0x7fff001fedf6 = t327;
    *(uint8_t*)0x7fff001fedf5 = t328;
    *(uint8_t*)0x7fff001fedf4 = t329;
    *(uint8_t*)0x7fff001fedf3 = t330;
    *(uint8_t*)0x7fff001fedf2 = t331;
    *(uint8_t*)0x7fff001fedf1 = t332;
    *(uint64_t*)0x7fff001fedf0 = v3051;

    // 0x141a12d51: mov qword ptr [rbp - 0xd8], rdi
    *(uint8_t*)0x7fff001fed5f = t333;
    *(uint8_t*)0x7fff001fed5e = t334;
    *(uint8_t*)0x7fff001fed5d = t335;
    *(uint8_t*)0x7fff001fed5c = t336;
    *(uint8_t*)0x7fff001fed5b = t337;
    *(uint8_t*)0x7fff001fed5a = t338;
    *(uint8_t*)0x7fff001fed59 = t339;
    *(uint64_t*)0x7fff001fed58 = v3064;

    // 0x141a12d62: mov qword ptr [rdi + rdx], r8
    *(uint8_t*)0x7fff001fed57 = t312;
    *(uint8_t*)0x7fff001fed56 = t313;
    *(uint8_t*)0x7fff001fed55 = t314;
    *(uint8_t*)0x7fff001fed54 = t315;
    *(uint8_t*)0x7fff001fed53 = t316;
    *(uint8_t*)0x7fff001fed52 = t317;
    *(uint8_t*)0x7fff001fed51 = t318;
    *(uint64_t*)0x7fff001fed50 = v2999;

    // 0x141a12d9a: mov qword ptr [rdi + rdx], r9
    *(uint8_t*)0x7fff001fed57 = t326;
    *(uint8_t*)0x7fff001fed56 = t327;
    *(uint8_t*)0x7fff001fed55 = t328;
    *(uint8_t*)0x7fff001fed54 = t329;
    *(uint8_t*)0x7fff001fed53 = t330;
    *(uint8_t*)0x7fff001fed52 = t331;
    *(uint8_t*)0x7fff001fed51 = t332;
    *(uint64_t*)0x7fff001fed50 = v3051;

    // 0x141a12dec: mov qword ptr [r8 + rdi], r9
    *(uint64_t*)0x7fff001fed50 = v3210;

    // 0x141a12e21: mov qword ptr [rax + r8], rdi
    *(uint64_t*)0x7fff001fed50 = v3191;

    // 0x141a12e6c: mov qword ptr [rbp - 0x68], rdx
    *(uint64_t*)0x7fff001fedc8 = v3361;

    // 0x141a12e97: mov qword ptr [rbp - 0xa8], rbx
    *(uint64_t*)0x7fff001fed88 = v2818;

    // 0x141a12ea1: mov qword ptr [rbp - 0x20], rdi
    *(uint64_t*)0x7fff001fee10 = v3432;

    // 0x141a12ebf: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v3462;

    // 0x141a12edc: cmp r11, rax
    *(bytes<0>*)<sym> = 0x2dca04bb2f2a7d6;

    // 0x141a12edf: mov qword ptr [rbp - 0x58], r11
    *(uint64_t*)0x7fff001fedd8 = v2820;

    // 0x141a12ee6: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v3518;

    // 0x141a12f3b: mov qword ptr [rbp - 0x38], r8
    *(uint64_t*)0x7fff001fedf8 = v3638;

    // 0x141a12fa8: mov qword ptr [rbp - 0xb0], r12
    *(uint64_t*)0x7fff001fed80 = v2673;

    // 0x141a12fc2: cmp r12d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a12fcb: cmp edi, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a1300b: cmp r13, rdx
    *(bytes<0>*)<sym> = v3699;

    // 0x141a13012: cmp rcx, rdx
    *(bytes<0>*)<sym> = v3741;

    // 0x141a13059: test eax, 0x3fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a1306a: cmp eax, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a13075: cmp r10d, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a1307b: test ecx, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a130b8: mov qword ptr [rbp - 0x98], rcx
    *(uint64_t*)0x7fff001fed98 = v4197;

    // 0x141a131b0: mov qword ptr [rbp - 0x88], rsi
    *(uint64_t*)0x7fff001feda8 = v4502;

    // 0x141a131ba: mov qword ptr [rbp - 0xa0], r11
    *(uint64_t*)0x7fff001fed90 = v4521;

    // 0x141a13211: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xacf24ef1e9514f9a;

    // 0x141a1324d: mov qword ptr [rcx + r15], r9
    *(uint64_t*)0x7fff001fed50 = v4686;

    // 0x141a13253: mov qword ptr [rbp - 0x48], rsi
    *(uint64_t*)0x7fff001fede8 = v4699;

    // 0x141a132e4: mov qword ptr [rbp - 0x60], r8
    *(uint64_t*)0x7fff001fedd0 = v4870;

    // 0x141a13336: mov qword ptr [rcx + rsi], r11
    *(uint64_t*)0x7fff001fed50 = v4955;

    // 0x141a13354: cmp r10, rax
    *(bytes<0>*)<sym> = 0xd7c41068ddb06a8c;

    // 0x141a13368: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v5011;

    // 0x141a1339b: mov qword ptr [rbp - 0x90], r9
    *(uint64_t*)0x7fff001feda0 = v5082;

    // 0x141a134c5: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v5426;

    // 0x141a13505: mov qword ptr [rbp - 8], r11
    *(uint64_t*)0x7fff001fee28 = v5501;

    // 0x141a13513: mov qword ptr [rbp - 0x80], rbx
    *(uint8_t*)0x7fff001fedb7 = t340;
    *(uint8_t*)0x7fff001fedb6 = t341;
    *(uint8_t*)0x7fff001fedb5 = t342;
    *(uint8_t*)0x7fff001fedb4 = t343;
    *(uint8_t*)0x7fff001fedb3 = t344;
    *(uint8_t*)0x7fff001fedb2 = t345;
    *(uint8_t*)0x7fff001fedb1 = t346;
    *(uint64_t*)0x7fff001fedb0 = v5532;

    // 0x141a1363b: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v5876;

    // 0x141a13686: mov qword ptr [rcx + r14], r10
    *(uint8_t*)0x7fff001fed57 = 0x1;
    *(uint8_t*)0x7fff001fed56 = 0x52;
    *(uint8_t*)0x7fff001fed55 = 0xab;
    *(uint8_t*)0x7fff001fed54 = 0xe7;
    *(uint8_t*)0x7fff001fed53 = 0x9d;
    *(uint8_t*)0x7fff001fed52 = 0xb8;
    *(uint8_t*)0x7fff001fed51 = 0xe8;
    *(uint64_t*)0x7fff001fed50 = v5953;

    // 0x141a136c1: mov qword ptr [rbp - 0x38], rsi
    *(uint64_t*)0x7fff001fedf8 = v5966;

    // 0x141a136d5: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v6078;

    // 0x141a136dd: mov ecx, r9d
    *(bytes<0>*)<sym> = t347;

    // 0x141a136e0: and ecx, 0x36b15eeb
    *(bytes<0>*)<sym> = t348;

    // 0x141a136e6: add ecx, ecx
    *(bytes<0>*)<sym> = t349;

    // 0x141a136e8: mov edx, r9d
    *(bytes<0>*)<sym> = t347;

    // 0x141a1370e: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v6153;

    // 0x141a13719: cmp rdx, r8
    *(bytes<0>*)<sym> = t350;

    // 0x141a13720: cmp r8, rax
    *(bytes<0>*)<sym> = t351;

    // 0x141a13723: sbb r11d, 0
    *(bytes<0>*)<sym> = t352;

    // 0x141a13763: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v6285;

    // 0x141a13853: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v6560;

    // 0x141a138ad: and esi, 0xd10802
    *(bytes<0>*)<sym> = t353;

    // 0x141a138b5: cmp r11, rdx
    *(bytes<0>*)<sym> = t354;

    // 0x141a138bb: or eax, esi
    *(bytes<0>*)<sym> = t355;

    // 0x141a138bd: cmp rdx, r14
    *(bytes<0>*)<sym> = t356;

    // 0x141a138cb: mov qword ptr [rdx], r14
    *(uint64_t*)0x7fff001fee40 = v6726;

    // 0x141a138ce: mov qword ptr [rdx + 8], r9
    *(uint8_t*)0x7fff001fee4f = t357;
    *(uint8_t*)0x7fff001fee4e = t358;
    *(uint8_t*)0x7fff001fee4d = t359;
    *(uint8_t*)0x7fff001fee4c = t360;
    *(uint8_t*)0x7fff001fee4b = t361;
    *(uint8_t*)0x7fff001fee4a = t362;
    *(uint8_t*)0x7fff001fee49 = t363;
    *(uint64_t*)0x7fff001fee48 = v6320;

    // 0x141a138d2: mov qword ptr [rdx + 0x30], rbx
    *(uint8_t*)0x7fff001fee77 = t364;
    *(uint8_t*)0x7fff001fee76 = t365;
    *(uint8_t*)0x7fff001fee75 = t366;
    *(uint8_t*)0x7fff001fee74 = t367;
    *(uint8_t*)0x7fff001fee73 = t368;
    *(uint8_t*)0x7fff001fee72 = t369;
    *(uint8_t*)0x7fff001fee71 = t370;
    *(uint64_t*)0x7fff001fee70 = v6407;

    // 0x141a138d6: mov qword ptr [rdx + 0x88], r10
    *(uint8_t*)0x7fff001feecf = t371;
    *(uint8_t*)0x7fff001feece = t372;
    *(uint8_t*)0x7fff001feecd = t373;
    *(uint8_t*)0x7fff001feecc = t374;
    *(uint8_t*)0x7fff001feecb = t375;
    *(uint8_t*)0x7fff001feeca = t376;
    *(uint8_t*)0x7fff001feec9 = t377;
    *(uint64_t*)0x7fff001feec8 = v6642;

    // 0x141a138dd: mov qword ptr [rdx + 0xe8], r8
    *(uint8_t*)0x7fff001fef2f = t378;
    *(uint8_t*)0x7fff001fef2e = t379;
    *(uint8_t*)0x7fff001fef2d = t380;
    *(uint8_t*)0x7fff001fef2c = t381;
    *(uint8_t*)0x7fff001fef2b = t382;
    *(uint8_t*)0x7fff001fef2a = t383;
    *(uint8_t*)0x7fff001fef29 = t384;
    *(uint64_t*)0x7fff001fef28 = v6476;

    // 0x141a138e8: mov qword ptr [rdx + 0xf0], rsi
    *(uint64_t*)0x7fff001fef30 = v6783;

    // 0x141a138f2: adc r15d, 0
    *(bytes<0>*)<sym> = t385;

    // 0x141a138f6: sub r15d, eax
    *(bytes<0>*)<sym> = t386;

    // 0x141a138f9: add r15d, 0x1688401
    *(bytes<0>*)<sym> = t387;

    // 0x141a1391b: mov qword ptr [rdx + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t388;
    *(uint8_t*)0x7fff001fefb6 = t389;
    *(uint8_t*)0x7fff001fefb5 = t390;
    *(uint8_t*)0x7fff001fefb4 = t391;
    *(uint8_t*)0x7fff001fefb3 = t392;
    *(uint8_t*)0x7fff001fefb2 = t393;
    *(uint8_t*)0x7fff001fefb1 = t394;
    *(uint64_t*)0x7fff001fefb0 = v6860;

    // 0x141a13974: mov qword ptr [r10 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v6948;

    // 0x141a13a1b: mov qword ptr [r10 + 0x1a0], rcx
    *(uint64_t*)0x7fff001fefe0 = v7137;

    // 0x140f82d40: push rbp
    *(uint8_t*)0x7fff001fee37 = t395;
    *(uint8_t*)0x7fff001fee36 = t396;
    *(uint8_t*)0x7fff001fee35 = t397;
    *(uint8_t*)0x7fff001fee34 = t398;
    *(uint8_t*)0x7fff001fee33 = t399;
    *(uint8_t*)0x7fff001fee32 = t400;
    *(uint8_t*)0x7fff001fee31 = t401;
    *(uint64_t*)0x7fff001fee30 = v7290;

    // 0x140f82d5b: mov qword ptr [rbp - 0x68], rax
    *(uint64_t*)0x7fff001fedc8 = v7319;

    // 0x140f82dff: mov qword ptr [rbp - 0x28], rbx
    *(uint64_t*)0x7fff001fee08 = v7406;

    // 0x140f82e24: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v7526;

    // 0x140f82e3f: mov qword ptr [rbp - 8], r9
    *(uint64_t*)0x7fff001fee28 = v7398;

    // 0x140f82e92: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140f82ea3: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v7685;

    // 0x140f82eb7: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x58b5b07b398741ce;

    // 0x140f82ece: mov qword ptr [rbp - 0x58], rsi
    *(uint64_t*)0x7fff001fedd8 = v7732;

    // 0x140f82ee8: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x7f;
    *(uint8_t*)0x7fff001fed94 = 0xff;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x1f;
    *(uint8_t*)0x7fff001fed91 = 0xee;
    *(uint64_t*)0x7fff001fed90 = v7371;

    // 0x140f82ef2: mov qword ptr [rbp - 0x80], r8
    *(uint8_t*)0x7fff001fedb7 = 0x33;
    *(uint8_t*)0x7fff001fedb6 = 0xe9;
    *(uint8_t*)0x7fff001fedb5 = 0xe4;
    *(uint8_t*)0x7fff001fedb4 = 0x13;
    *(uint8_t*)0x7fff001fedb3 = 0xe7;
    *(uint8_t*)0x7fff001fedb2 = 0xa0;
    *(uint8_t*)0x7fff001fedb1 = 0xc;
    *(uint64_t*)0x7fff001fedb0 = v7808;

    // 0x140f82efa: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = t402;
    *(uint8_t*)0x7fff001fede6 = t403;
    *(uint8_t*)0x7fff001fede5 = t404;
    *(uint8_t*)0x7fff001fede4 = t405;
    *(uint8_t*)0x7fff001fede3 = t406;
    *(uint8_t*)0x7fff001fede2 = t407;
    *(uint8_t*)0x7fff001fede1 = t408;
    *(uint64_t*)0x7fff001fede0 = v7821;

    // 0x140f82f02: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = t409;
    *(uint8_t*)0x7fff001fed86 = t410;
    *(uint8_t*)0x7fff001fed85 = t411;
    *(uint8_t*)0x7fff001fed84 = t412;
    *(uint8_t*)0x7fff001fed83 = t413;
    *(uint8_t*)0x7fff001fed82 = t414;
    *(uint8_t*)0x7fff001fed81 = t415;
    *(uint64_t*)0x7fff001fed80 = v7834;

    // 0x140f82f10: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = t416;
    *(uint8_t*)0x7fff001fed8e = t417;
    *(uint8_t*)0x7fff001fed8d = t418;
    *(uint8_t*)0x7fff001fed8c = t419;
    *(uint8_t*)0x7fff001fed8b = t420;
    *(uint8_t*)0x7fff001fed8a = t421;
    *(uint8_t*)0x7fff001fed89 = t422;
    *(uint64_t*)0x7fff001fed88 = v7847;

    // 0x140f82f25: mov qword ptr [rbp - 0xc0], r8
    *(uint8_t*)0x7fff001fed77 = t423;
    *(uint8_t*)0x7fff001fed76 = t424;
    *(uint8_t*)0x7fff001fed75 = t425;
    *(uint8_t*)0x7fff001fed74 = t426;
    *(uint8_t*)0x7fff001fed73 = t427;
    *(uint8_t*)0x7fff001fed72 = t428;
    *(uint8_t*)0x7fff001fed71 = t429;
    *(uint64_t*)0x7fff001fed70 = v7862;

    // 0x140f82f33: mov qword ptr [rbp - 0xd0], r8
    *(uint8_t*)0x7fff001fed67 = t430;
    *(uint8_t*)0x7fff001fed66 = t431;
    *(uint8_t*)0x7fff001fed65 = t432;
    *(uint8_t*)0x7fff001fed64 = t433;
    *(uint8_t*)0x7fff001fed63 = t434;
    *(uint8_t*)0x7fff001fed62 = t435;
    *(uint8_t*)0x7fff001fed61 = t436;
    *(uint64_t*)0x7fff001fed60 = v7875;

    // 0x140f82f41: mov qword ptr [rbp - 0xd8], r8
    *(uint8_t*)0x7fff001fed5f = t437;
    *(uint8_t*)0x7fff001fed5e = t438;
    *(uint8_t*)0x7fff001fed5d = t439;
    *(uint8_t*)0x7fff001fed5c = t440;
    *(uint8_t*)0x7fff001fed5b = t441;
    *(uint8_t*)0x7fff001fed5a = t442;
    *(uint8_t*)0x7fff001fed59 = t443;
    *(uint64_t*)0x7fff001fed58 = v7888;

    // 0x140f82f4f: mov qword ptr [rbp - 0x78], rax
    *(uint64_t*)0x7fff001fedb8 = v7901;

    // 0x140f82f61: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v7916;

    // 0x140f82f77: cmp r13, rdi
    *(bytes<0>*)<sym> = 0x10447664841f2748;

    // 0x140f82f7d: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v7948;

    // 0x140f82fc2: mov qword ptr [rdi + r11], rbx
    *(uint64_t*)0x7fff001ff060 = v8009;

    // 0x140f82ff9: mov qword ptr [rbp - 0x48], r12
    *(uint64_t*)0x7fff001fede8 = v8072;

    // 0x140f83069: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v8232;

    // 0x140f830ab: mov qword ptr [rbp - 0x20], rbx
    *(uint64_t*)0x7fff001fee10 = v8133;

    // 0x140f830cf: mov qword ptr [rbp - 0xb8], rsi
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x1;
    *(uint8_t*)0x7fff001fed7b = 0x40;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x3d;
    *(uint64_t*)0x7fff001fed78 = v8147;

    // 0x140f830ff: mov qword ptr [rbp - 0x38], r9
    *(uint64_t*)0x7fff001fedf8 = v8459;

    // 0x140f83110: mov qword ptr [rbp - 0x60], r10
    *(uint64_t*)0x7fff001fedd0 = v7938;

    // 0x140f8314a: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v8548;

    // 0x140f83182: mov qword ptr [rbp - 0x58], rsi
    *(uint64_t*)0x7fff001fedd8 = v8620;

    // 0x140f83259: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x4ec479bd67280cd9;

    // 0x140f8326a: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v8885;

    // 0x140f8329d: mov qword ptr [rbp - 0x48], r9
    *(uint64_t*)0x7fff001fede8 = v8956;

    // 0x140f83370: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v9199;

    // 0x140f833d0: cmp r12, rcx
    *(bytes<0>*)<sym> = 0xe84d25976bac9337;

    // 0x140f833f6: mov qword ptr [rbp - 8], rdx
    *(uint64_t*)0x7fff001fee28 = v9331;

    // 0x140f83441: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = 0x87;
    *(uint8_t*)0x7fff001fedae = 0xd5;
    *(uint8_t*)0x7fff001fedad = 0x36;
    *(uint8_t*)0x7fff001fedac = 0x41;
    *(uint8_t*)0x7fff001fedab = 0x65;
    *(uint8_t*)0x7fff001fedaa = 0xa5;
    *(uint8_t*)0x7fff001feda9 = 0xff;
    *(uint64_t*)0x7fff001feda8 = v9437;

    // 0x140f83511: mov qword ptr [rbp - 0x20], r9
    *(uint64_t*)0x7fff001fee10 = v9668;

    // 0x140f8352a: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v9694;

    // 0x140f8356c: mov qword ptr [rcx + r9], r14
    *(uint8_t*)0x7fff001fed4f = 0xa0;
    *(uint8_t*)0x7fff001fed4e = 0x73;
    *(uint8_t*)0x7fff001fed4d = 0x34;
    *(uint8_t*)0x7fff001fed4c = 0xa3;
    *(uint8_t*)0x7fff001fed4b = 0x3c;
    *(uint8_t*)0x7fff001fed4a = 0x59;
    *(uint8_t*)0x7fff001fed49 = 0x14;
    *(uint64_t*)0x7fff001fed48 = v9755;

    // 0x140f83587: cmp r12, rcx
    *(bytes<0>*)<sym> = 0xc69d51170a7bef04;

    // 0x140f835a3: mov qword ptr [rbp - 0x98], r15
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v9713;

    // 0x140f835cf: mov qword ptr [rbp - 0x38], r9
    *(uint64_t*)0x7fff001fedf8 = v9878;

    // 0x140f835fd: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v9809;

    // 0x140f83613: mov qword ptr [rbp - 8], r11
    *(uint64_t*)0x7fff001fee28 = v9989;

    // 0x140f83649: mov qword ptr [rbp - 0x30], rsi
    *(uint64_t*)0x7fff001fee00 = v10067;

    // 0x140f83665: mov qword ptr [rbp - 0x50], rdx
    *(uint64_t*)0x7fff001fede0 = v10103;

    // 0x140f83670: mov qword ptr [r14], rdx
    *(uint64_t*)0x7fff001fee40 = v10103;

    // 0x140f83673: mov qword ptr [r14 + 8], rcx
    *(uint8_t*)0x7fff001fee4f = t444;
    *(uint8_t*)0x7fff001fee4e = t445;
    *(uint8_t*)0x7fff001fee4d = t446;
    *(uint8_t*)0x7fff001fee4c = t447;
    *(uint8_t*)0x7fff001fee4b = t448;
    *(uint8_t*)0x7fff001fee4a = t449;
    *(uint8_t*)0x7fff001fee49 = t450;
    *(uint64_t*)0x7fff001fee48 = v10091;

    // 0x140f8367e: mov ecx, r15d
    *(bytes<0>*)<sym> = t451;

    // 0x140f83681: and ecx, 0xcc9078e8
    *(bytes<0>*)<sym> = t452;

    // 0x140f836b8: and ecx, 0x308bf3ad
    *(bytes<0>*)<sym> = t453;

    // 0x140f836c5: cmp esi, 0x39920f1d
    *(bytes<0>*)<sym> = t454;

    // 0x140f836cb: adc r13d, 0
    *(bytes<0>*)<sym> = t455;

    // 0x140f836d2: cmp rdx, rax
    *(bytes<0>*)<sym> = t456;

    // 0x140f836d5: sbb r13d, ecx
    *(bytes<0>*)<sym> = t457;

    // 0x140f836d8: add r13d, 0x5845f9d6
    *(bytes<0>*)<sym> = t458;

    // 0x140f83720: mov qword ptr [r14 + 0x30], r8
    *(uint8_t*)0x7fff001fee77 = t459;
    *(uint8_t*)0x7fff001fee76 = t460;
    *(uint8_t*)0x7fff001fee75 = t461;
    *(uint8_t*)0x7fff001fee74 = t462;
    *(uint8_t*)0x7fff001fee73 = t463;
    *(uint8_t*)0x7fff001fee72 = t464;
    *(uint8_t*)0x7fff001fee71 = t465;
    *(uint64_t*)0x7fff001fee70 = v10351;

    // 0x140f837a6: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v10495;

    // 0x140f83802: mov qword ptr [r14 + 0x88], r15
    *(uint8_t*)0x7fff001feecf = t466;
    *(uint8_t*)0x7fff001feece = t467;
    *(uint8_t*)0x7fff001feecd = t468;
    *(uint8_t*)0x7fff001feecc = t469;
    *(uint8_t*)0x7fff001feecb = t470;
    *(uint8_t*)0x7fff001feeca = t471;
    *(uint8_t*)0x7fff001feec9 = t472;
    *(uint64_t*)0x7fff001feec8 = v10633;

    // 0x140f83848: mov qword ptr [r14 + 0xe8], r15
    *(uint8_t*)0x7fff001fef2f = t473;
    *(uint8_t*)0x7fff001fef2e = t474;
    *(uint8_t*)0x7fff001fef2d = t475;
    *(uint8_t*)0x7fff001fef2c = t476;
    *(uint8_t*)0x7fff001fef2b = t477;
    *(uint8_t*)0x7fff001fef2a = t478;
    *(uint8_t*)0x7fff001fef29 = t479;
    *(uint64_t*)0x7fff001fef28 = v10727;

    // 0x140f83882: mov qword ptr [r14 + 0xf0], rdx
    *(uint64_t*)0x7fff001fef30 = v10806;

    // 0x140f838ae: mov qword ptr [r14 + 0x158], rax
    *(uint8_t*)0x7fff001fef9f = t480;
    *(uint8_t*)0x7fff001fef9e = t481;
    *(uint8_t*)0x7fff001fef9d = t482;
    *(uint8_t*)0x7fff001fef9c = t483;
    *(uint8_t*)0x7fff001fef9b = t484;
    *(uint8_t*)0x7fff001fef9a = t485;
    *(uint8_t*)0x7fff001fef99 = t486;
    *(uint64_t*)0x7fff001fef98 = v10869;

    // 0x140f838ca: mov qword ptr [r14 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t487;
    *(uint8_t*)0x7fff001fefb6 = t488;
    *(uint8_t*)0x7fff001fefb5 = t489;
    *(uint8_t*)0x7fff001fefb4 = t490;
    *(uint8_t*)0x7fff001fefb3 = t491;
    *(uint8_t*)0x7fff001fefb2 = t492;
    *(uint8_t*)0x7fff001fefb1 = t493;
    *(uint64_t*)0x7fff001fefb0 = v10904;

    // 0x140f83911: mov qword ptr [r14 + 0x198], rsi
    *(uint64_t*)0x7fff001fefd8 = v10981;

    // 0x140f83954: mov qword ptr [r14 + 0x1a0], rcx
    *(uint64_t*)0x7fff001fefe0 = v11053;

    // 0x140f83988: mov qword ptr [r14 + 0x1a8], rdx
    *(uint64_t*)0x7fff001fefe8 = v11106;

    // 0x14038d661: test rax, rax
    *(bytes<0>*)<sym> = v11247;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff04f = 0x0;
    *(uint8_t*)0x7fff001ff04e = 0x0;
    *(uint8_t*)0x7fff001ff04d = 0x0;
    *(uint8_t*)0x7fff001ff04c = 0x0;
    *(uint8_t*)0x7fff001ff04b = 0x0;
    *(uint8_t*)0x7fff001ff04a = 0x0;
    *(uint8_t*)0x7fff001ff049 = 0x0;
    *(uint128_t*)0x7fff001ff048 = 0x0;
    *(uint8_t*)0x7fff001ff047 = 0x0;
    *(uint8_t*)0x7fff001ff046 = 0x0;
    *(uint8_t*)0x7fff001ff045 = 0x0;
    *(uint8_t*)0x7fff001ff044 = 0x0;
    *(uint8_t*)0x7fff001ff043 = 0x0;
    *(uint8_t*)0x7fff001ff042 = 0x0;
    *(uint8_t*)0x7fff001ff041 = 0x0;
    *(uint8_t*)0x7fff001ff040 = 0x0;
    *(uint8_t*)0x7fff001ff03f = 0x0;
    *(uint8_t*)0x7fff001ff03e = 0x0;
    *(uint8_t*)0x7fff001ff03d = 0x0;
    *(uint8_t*)0x7fff001ff03c = 0x0;
    *(uint8_t*)0x7fff001ff03b = 0x0;
    *(uint8_t*)0x7fff001ff03a = 0x0;
    *(uint8_t*)0x7fff001ff039 = 0x0;
    *(uint128_t*)0x7fff001ff038 = 0x0;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t494;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff037 = v2644;
    *(uint8_t*)0x7fff001ff036 = v2645;
    *(uint8_t*)0x7fff001ff035 = v2646;
    *(uint8_t*)0x7fff001ff034 = v2647;
    *(uint8_t*)0x7fff001ff033 = v2648;
    *(uint8_t*)0x7fff001ff032 = v2649;
    *(uint8_t*)0x7fff001ff031 = v2650;
    *(uint8_t*)0x7fff001ff030 = v2651;
    *(uint8_t*)0x7fff001ff02f = v10913;
    *(uint8_t*)0x7fff001ff02e = v10914;
    *(uint8_t*)0x7fff001ff02d = v10915;
    *(uint8_t*)0x7fff001ff02c = v10916;
    *(uint8_t*)0x7fff001ff02b = v10917;
    *(uint8_t*)0x7fff001ff02a = v10918;
    *(uint8_t*)0x7fff001ff029 = v10919;
    *(uint128_t*)0x7fff001ff028 = v11333;
    *(uint8_t*)0x7fff001ff027 = 0x0;
    *(uint8_t*)0x7fff001ff026 = 0x0;
    *(uint8_t*)0x7fff001ff025 = 0x0;
    *(uint8_t*)0x7fff001ff024 = 0x0;
    *(uint8_t*)0x7fff001ff023 = 0x0;
    *(uint8_t*)0x7fff001ff022 = 0x0;
    *(uint8_t*)0x7fff001ff021 = 0x0;
    *(uint8_t*)0x7fff001ff020 = 0x0;
    *(uint8_t*)0x7fff001ff01f = 0x0;
    *(uint8_t*)0x7fff001ff01e = 0x0;
    *(uint8_t*)0x7fff001ff01d = 0x0;
    *(uint8_t*)0x7fff001ff01c = 0x0;
    *(uint8_t*)0x7fff001ff01b = 0x0;
    *(uint8_t*)0x7fff001ff01a = 0x0;
    *(uint8_t*)0x7fff001ff019 = 0x0;
    *(uint128_t*)0x7fff001ff018 = 0x0;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t495;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff017 = v10878;
    *(uint8_t*)0x7fff001ff016 = v10879;
    *(uint8_t*)0x7fff001ff015 = v10880;
    *(uint8_t*)0x7fff001ff014 = v10881;
    *(uint8_t*)0x7fff001ff013 = v10882;
    *(uint8_t*)0x7fff001ff012 = v10883;
    *(uint8_t*)0x7fff001ff011 = v10884;
    *(uint8_t*)0x7fff001ff00f = v2584;
    *(uint8_t*)0x7fff001ff00e = v2585;
    *(uint8_t*)0x7fff001ff00d = v2586;
    *(uint8_t*)0x7fff001ff00c = v2587;
    *(uint8_t*)0x7fff001ff00b = v2588;
    *(uint8_t*)0x7fff001ff00a = v2589;
    *(uint8_t*)0x7fff001ff009 = v2590;
    *(uint128_t*)0x7fff001ff008 = v11394;
    *(uint8_t*)0x7fff001ff007 = 0x0;
    *(uint8_t*)0x7fff001ff006 = 0x0;
    *(uint8_t*)0x7fff001ff005 = 0x0;
    *(uint8_t*)0x7fff001ff004 = 0x0;
    *(uint8_t*)0x7fff001ff003 = 0x0;
    *(uint8_t*)0x7fff001ff002 = 0x0;
    *(uint8_t*)0x7fff001ff001 = 0x0;
    *(uint8_t*)0x7fff001ff000 = 0x0;
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x0;
    *(uint8_t*)0x7fff001feffb = 0x0;
    *(uint8_t*)0x7fff001feffa = 0x0;
    *(uint8_t*)0x7fff001feff9 = 0x0;
    *(uint128_t*)0x7fff001feff8 = 0x0;
    *(uint8_t*)0x7fff001feff7 = 0x0;
    *(uint8_t*)0x7fff001feff6 = 0x0;
    *(uint8_t*)0x7fff001feff5 = 0x0;
    *(uint8_t*)0x7fff001feff4 = 0x0;
    *(uint8_t*)0x7fff001feff3 = 0x0;
    *(uint8_t*)0x7fff001feff2 = 0x0;
    *(uint8_t*)0x7fff001feff1 = 0x0;
    *(uint8_t*)0x7fff001feff0 = 0x0;
    *(uint8_t*)0x7fff001fefef = 0x0;
    *(uint8_t*)0x7fff001fefee = 0x0;
    *(uint8_t*)0x7fff001fefed = 0x0;
    *(uint8_t*)0x7fff001fefec = 0x0;
    *(uint8_t*)0x7fff001fefeb = 0x0;
    *(uint8_t*)0x7fff001fefea = 0x0;
    *(uint8_t*)0x7fff001fefe9 = 0x0;
    *(uint128_t*)0x7fff001fefe8 = 0x0;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t496;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fefe7 = v2535;
    *(uint8_t*)0x7fff001fefe6 = v2536;
    *(uint8_t*)0x7fff001fefe5 = v2537;
    *(uint8_t*)0x7fff001fefe4 = v2538;
    *(uint8_t*)0x7fff001fefe3 = v2539;
    *(uint8_t*)0x7fff001fefe2 = v2540;
    *(uint8_t*)0x7fff001fefe1 = v2541;
    *(uint8_t*)0x7fff001fefdf = v2524;
    *(uint8_t*)0x7fff001fefde = v2525;
    *(uint8_t*)0x7fff001fefdd = v2526;
    *(uint8_t*)0x7fff001fefdc = v2527;
    *(uint8_t*)0x7fff001fefdb = v2528;
    *(uint8_t*)0x7fff001fefda = v2529;
    *(uint8_t*)0x7fff001fefd9 = v2530;
    *(uint128_t*)0x7fff001fefd8 = v11485;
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

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t497;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fefc7 = v2494;
    *(uint8_t*)0x7fff001fefc6 = v2495;
    *(uint8_t*)0x7fff001fefc5 = v2496;
    *(uint8_t*)0x7fff001fefc4 = v2497;
    *(uint8_t*)0x7fff001fefc3 = v2498;
    *(uint8_t*)0x7fff001fefc2 = v2499;
    *(uint8_t*)0x7fff001fefc1 = v2500;
    *(uint8_t*)0x7fff001fefc0 = v2501;
    *(uint8_t*)0x7fff001fefbf = v2483;
    *(uint8_t*)0x7fff001fefbe = v2484;
    *(uint8_t*)0x7fff001fefbd = v2485;
    *(uint8_t*)0x7fff001fefbc = v2486;
    *(uint8_t*)0x7fff001fefbb = v2487;
    *(uint8_t*)0x7fff001fefba = v2488;
    *(uint8_t*)0x7fff001fefb9 = v2489;
    *(uint128_t*)0x7fff001fefb8 = v11546;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t498;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fefb7 = v2472;
    *(uint8_t*)0x7fff001fefb6 = v2473;
    *(uint8_t*)0x7fff001fefb5 = v2474;
    *(uint8_t*)0x7fff001fefb4 = v2475;
    *(uint8_t*)0x7fff001fefb3 = v2476;
    *(uint8_t*)0x7fff001fefb2 = v2477;
    *(uint8_t*)0x7fff001fefb1 = v2478;
    *(uint8_t*)0x7fff001fefaf = v10815;
    *(uint8_t*)0x7fff001fefae = v10816;
    *(uint8_t*)0x7fff001fefad = v10817;
    *(uint8_t*)0x7fff001fefac = v10818;
    *(uint8_t*)0x7fff001fefab = v10819;
    *(uint8_t*)0x7fff001fefaa = v10820;
    *(uint8_t*)0x7fff001fefa9 = v10821;
    *(uint128_t*)0x7fff001fefa8 = v11577;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t499;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fefa7 = v10736;
    *(uint8_t*)0x7fff001fefa6 = v10737;
    *(uint8_t*)0x7fff001fefa5 = v10738;
    *(uint8_t*)0x7fff001fefa4 = v10739;
    *(uint8_t*)0x7fff001fefa3 = v10740;
    *(uint8_t*)0x7fff001fefa2 = v10741;
    *(uint8_t*)0x7fff001fefa1 = v10742;
    *(uint8_t*)0x7fff001fef9f = v2431;
    *(uint8_t*)0x7fff001fef9e = v2432;
    *(uint8_t*)0x7fff001fef9d = v2433;
    *(uint8_t*)0x7fff001fef9c = v2434;
    *(uint8_t*)0x7fff001fef9b = v2435;
    *(uint8_t*)0x7fff001fef9a = v2436;
    *(uint8_t*)0x7fff001fef99 = v2437;
    *(uint128_t*)0x7fff001fef98 = v11608;
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint8_t*)0x7fff001fef8f = 0x0;
    *(uint8_t*)0x7fff001fef8e = 0x0;
    *(uint8_t*)0x7fff001fef8d = 0x0;
    *(uint8_t*)0x7fff001fef8c = 0x0;
    *(uint8_t*)0x7fff001fef8b = 0x0;
    *(uint8_t*)0x7fff001fef8a = 0x0;
    *(uint8_t*)0x7fff001fef89 = 0x0;
    *(uint128_t*)0x7fff001fef88 = 0x0;
    *(uint8_t*)0x7fff001fef87 = 0x0;
    *(uint8_t*)0x7fff001fef86 = 0x0;
    *(uint8_t*)0x7fff001fef85 = 0x0;
    *(uint8_t*)0x7fff001fef84 = 0x0;
    *(uint8_t*)0x7fff001fef83 = 0x0;
    *(uint8_t*)0x7fff001fef82 = 0x0;
    *(uint8_t*)0x7fff001fef81 = 0x0;
    *(uint8_t*)0x7fff001fef7f = 0x0;
    *(uint8_t*)0x7fff001fef7e = 0x0;
    *(uint8_t*)0x7fff001fef7d = 0x0;
    *(uint8_t*)0x7fff001fef7c = 0x1;
    *(uint8_t*)0x7fff001fef7b = 0x40;
    *(uint8_t*)0x7fff001fef7a = 0x0;
    *(uint8_t*)0x7fff001fef79 = 0x3d;
    *(uint128_t*)0x7fff001fef78 = 0x140003dc3;
    *(uint8_t*)0x7fff001fef77 = 0x0;
    *(uint8_t*)0x7fff001fef76 = 0x0;
    *(uint8_t*)0x7fff001fef75 = 0x0;
    *(uint8_t*)0x7fff001fef74 = 0x0;
    *(uint8_t*)0x7fff001fef73 = 0x0;
    *(uint8_t*)0x7fff001fef72 = 0x0;
    *(uint8_t*)0x7fff001fef71 = 0x0;
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint128_t*)0x7fff001fef68 = 0x0;
    *(uint8_t*)0x7fff001fef67 = 0x0;
    *(uint8_t*)0x7fff001fef66 = 0x0;
    *(uint8_t*)0x7fff001fef65 = 0x7f;
    *(uint8_t*)0x7fff001fef64 = 0xff;
    *(uint8_t*)0x7fff001fef63 = 0x0;
    *(uint8_t*)0x7fff001fef62 = 0x1f;
    *(uint8_t*)0x7fff001fef61 = 0xf0;
    *(uint8_t*)0x7fff001fef5f = 0x0;
    *(uint8_t*)0x7fff001fef5e = 0x0;
    *(uint8_t*)0x7fff001fef5d = 0x0;
    *(uint8_t*)0x7fff001fef5c = 0x0;
    *(uint8_t*)0x7fff001fef5b = 0x0;
    *(uint8_t*)0x7fff001fef5a = 0x0;
    *(uint8_t*)0x7fff001fef59 = 0x0;
    *(uint128_t*)0x7fff001fef58 = 0x7fff001ff0000000000000000000;
    *(uint8_t*)0x7fff001fef57 = 0x0;
    *(uint8_t*)0x7fff001fef56 = 0x0;
    *(uint8_t*)0x7fff001fef55 = 0x0;
    *(uint8_t*)0x7fff001fef54 = 0x0;
    *(uint8_t*)0x7fff001fef53 = 0x0;
    *(uint8_t*)0x7fff001fef52 = 0x0;
    *(uint8_t*)0x7fff001fef51 = 0x0;
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint128_t*)0x7fff001fef48 = 0x2;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t500;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef47 = v10642;
    *(uint8_t*)0x7fff001fef46 = v10643;
    *(uint8_t*)0x7fff001fef45 = v10644;
    *(uint8_t*)0x7fff001fef44 = v10645;
    *(uint8_t*)0x7fff001fef43 = v10646;
    *(uint8_t*)0x7fff001fef42 = v10647;
    *(uint8_t*)0x7fff001fef41 = v10648;
    *(uint8_t*)0x7fff001fef3f = v2214;
    *(uint8_t*)0x7fff001fef3e = v2215;
    *(uint8_t*)0x7fff001fef3d = v2216;
    *(uint8_t*)0x7fff001fef3c = v2217;
    *(uint8_t*)0x7fff001fef3b = v2218;
    *(uint8_t*)0x7fff001fef3a = v2219;
    *(uint8_t*)0x7fff001fef39 = v2220;
    *(uint128_t*)0x7fff001fef38 = v11789;
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint8_t*)0x7fff001fef2f = 0x0;
    *(uint8_t*)0x7fff001fef2e = 0x0;
    *(uint8_t*)0x7fff001fef2d = 0x0;
    *(uint8_t*)0x7fff001fef2c = 0x0;
    *(uint8_t*)0x7fff001fef2b = 0x0;
    *(uint8_t*)0x7fff001fef2a = 0x0;
    *(uint8_t*)0x7fff001fef29 = 0x0;
    *(uint128_t*)0x7fff001fef28 = 0x0;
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

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t501;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef17 = v2184;
    *(uint8_t*)0x7fff001fef16 = v2185;
    *(uint8_t*)0x7fff001fef15 = v2186;
    *(uint8_t*)0x7fff001fef14 = v2187;
    *(uint8_t*)0x7fff001fef13 = v2188;
    *(uint8_t*)0x7fff001fef12 = v2189;
    *(uint8_t*)0x7fff001fef11 = v2190;
    *(uint8_t*)0x7fff001fef10 = v2191;
    *(uint8_t*)0x7fff001fef0f = v2165;
    *(uint8_t*)0x7fff001fef0e = v2166;
    *(uint8_t*)0x7fff001fef0d = v2167;
    *(uint8_t*)0x7fff001fef0c = v2168;
    *(uint8_t*)0x7fff001fef0b = v2169;
    *(uint8_t*)0x7fff001fef0a = v2170;
    *(uint8_t*)0x7fff001fef09 = v2171;
    *(uint128_t*)0x7fff001fef08 = v11880;
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x60;
    *(uint8_t*)0x7fff001fef04 = 0x0;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x0;
    *(uint8_t*)0x7fff001fef01 = 0x4;
    *(uint8_t*)0x7fff001feeff = 0x0;
    *(uint8_t*)0x7fff001feefe = 0x0;
    *(uint8_t*)0x7fff001feefd = 0x0;
    *(uint8_t*)0x7fff001feefc = 0x0;
    *(uint8_t*)0x7fff001feefb = 0x0;
    *(uint8_t*)0x7fff001feefa = 0x0;
    *(uint8_t*)0x7fff001feef9 = 0x0;
    *(uint128_t*)0x7fff001feef8 = 0x6000000004000000000000000000;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t502;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001feef7 = v2143;
    *(uint8_t*)0x7fff001feef6 = v2144;
    *(uint8_t*)0x7fff001feef5 = v2145;
    *(uint8_t*)0x7fff001feef4 = v2146;
    *(uint8_t*)0x7fff001feef3 = v2147;
    *(uint8_t*)0x7fff001feef2 = v2148;
    *(uint8_t*)0x7fff001feef1 = v2149;
    *(uint8_t*)0x7fff001feeef = v10360;
    *(uint8_t*)0x7fff001feeee = v10361;
    *(uint8_t*)0x7fff001feeed = v10362;
    *(uint8_t*)0x7fff001feeec = v10363;
    *(uint8_t*)0x7fff001feeeb = v10364;
    *(uint8_t*)0x7fff001feeea = v10365;
    *(uint8_t*)0x7fff001feee9 = v10366;
    *(uint128_t*)0x7fff001feee8 = v11941;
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
    *(uint8_t*)0x7fff001feed7 = 0x0;
    *(uint8_t*)0x7fff001feed6 = 0x0;
    *(uint8_t*)0x7fff001feed5 = 0x0;
    *(uint8_t*)0x7fff001feed4 = 0x0;
    *(uint8_t*)0x7fff001feed3 = 0x0;
    *(uint8_t*)0x7fff001feed2 = 0x0;
    *(uint8_t*)0x7fff001feed1 = 0x0;
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint128_t*)0x7fff001feec8 = 0x0;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t503;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001feec7 = v10136;
    *(uint8_t*)0x7fff001feec6 = v10137;
    *(uint8_t*)0x7fff001feec5 = v10138;
    *(uint8_t*)0x7fff001feec4 = v10139;
    *(uint8_t*)0x7fff001feec3 = v10140;
    *(uint8_t*)0x7fff001feec2 = v10141;
    *(uint8_t*)0x7fff001feec1 = v10142;
    *(uint8_t*)0x7fff001feebf = v10125;
    *(uint8_t*)0x7fff001feebe = v10126;
    *(uint8_t*)0x7fff001feebd = v10127;
    *(uint8_t*)0x7fff001feebc = v10128;
    *(uint8_t*)0x7fff001feebb = v10129;
    *(uint8_t*)0x7fff001feeba = v10130;
    *(uint8_t*)0x7fff001feeb9 = v10131;
    *(uint128_t*)0x7fff001feeb8 = v12032;

    // 0x141b6faae: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001feeb8 = v12087;

    // 0x141b6fabf: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001ff058 = v12108;

    // 0x140f82d40: push rbp
    *(uint8_t*)0x7fff001feea7 = t504;
    *(uint8_t*)0x7fff001feea6 = t505;
    *(uint8_t*)0x7fff001feea5 = t506;
    *(uint8_t*)0x7fff001feea4 = t507;
    *(uint8_t*)0x7fff001feea3 = t508;
    *(uint8_t*)0x7fff001feea2 = t509;
    *(uint8_t*)0x7fff001feea1 = t510;
    *(uint64_t*)0x7fff001feea0 = v11243;

    // 0x140f82d5b: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x0;
    *(uint8_t*)0x7fff001fee3b = 0x0;
    *(uint8_t*)0x7fff001fee3a = 0x0;
    *(uint8_t*)0x7fff001fee39 = 0x0;
    *(uint64_t*)0x7fff001fee38 = v12171;

    // 0x140f82dff: mov qword ptr [rbp - 0x28], rbx
    *(uint64_t*)0x7fff001fee78 = v12258;

    // 0x140f82e24: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee88 = v12378;

    // 0x140f82e3f: mov qword ptr [rbp - 8], r9
    *(uint64_t*)0x7fff001fee98 = v12250;

    // 0x140f82e92: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140f82ea3: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fee37 = 0x0;
    *(uint8_t*)0x7fff001fee36 = 0x0;
    *(uint8_t*)0x7fff001fee35 = 0x0;
    *(uint8_t*)0x7fff001fee34 = 0x0;
    *(uint8_t*)0x7fff001fee33 = 0x0;
    *(uint8_t*)0x7fff001fee32 = 0x0;
    *(uint8_t*)0x7fff001fee31 = 0x0;
    *(uint64_t*)0x7fff001fee30 = v12537;

    // 0x140f82eb7: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x20428faeabc1459c;

    // 0x140f82ece: mov qword ptr [rbp - 0x58], rsi
    *(uint64_t*)0x7fff001fee48 = v12584;

    // 0x140f82ee8: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x7f;
    *(uint8_t*)0x7fff001fee04 = 0xff;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x1f;
    *(uint8_t*)0x7fff001fee01 = 0xee;
    *(uint64_t*)0x7fff001fee00 = v12223;

    // 0x140f82ef2: mov qword ptr [rbp - 0x80], r8
    *(uint8_t*)0x7fff001fee27 = 0x33;
    *(uint8_t*)0x7fff001fee26 = 0xe9;
    *(uint8_t*)0x7fff001fee25 = 0xe4;
    *(uint8_t*)0x7fff001fee24 = 0x13;
    *(uint8_t*)0x7fff001fee23 = 0xe7;
    *(uint8_t*)0x7fff001fee22 = 0xa0;
    *(uint8_t*)0x7fff001fee21 = 0xc;
    *(uint64_t*)0x7fff001fee20 = v12660;

    // 0x140f82efa: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fee57 = t511;
    *(uint8_t*)0x7fff001fee56 = t512;
    *(uint8_t*)0x7fff001fee55 = t513;
    *(uint8_t*)0x7fff001fee54 = t514;
    *(uint8_t*)0x7fff001fee53 = t515;
    *(uint8_t*)0x7fff001fee52 = t516;
    *(uint8_t*)0x7fff001fee51 = t517;
    *(uint64_t*)0x7fff001fee50 = v12673;

    // 0x140f82f02: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fedf7 = t518;
    *(uint8_t*)0x7fff001fedf6 = t519;
    *(uint8_t*)0x7fff001fedf5 = t520;
    *(uint8_t*)0x7fff001fedf4 = t521;
    *(uint8_t*)0x7fff001fedf3 = t522;
    *(uint8_t*)0x7fff001fedf2 = t523;
    *(uint8_t*)0x7fff001fedf1 = t524;
    *(uint64_t*)0x7fff001fedf0 = v12686;

    // 0x140f82f10: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fedff = t525;
    *(uint8_t*)0x7fff001fedfe = t526;
    *(uint8_t*)0x7fff001fedfd = t527;
    *(uint8_t*)0x7fff001fedfc = t528;
    *(uint8_t*)0x7fff001fedfb = t529;
    *(uint8_t*)0x7fff001fedfa = t530;
    *(uint8_t*)0x7fff001fedf9 = t531;
    *(uint64_t*)0x7fff001fedf8 = v12699;

    // 0x140f82f25: mov qword ptr [rbp - 0xc0], r8
    *(uint8_t*)0x7fff001fede7 = t532;
    *(uint8_t*)0x7fff001fede6 = t533;
    *(uint8_t*)0x7fff001fede5 = t534;
    *(uint8_t*)0x7fff001fede4 = t535;
    *(uint8_t*)0x7fff001fede3 = t536;
    *(uint8_t*)0x7fff001fede2 = t537;
    *(uint8_t*)0x7fff001fede1 = t538;
    *(uint64_t*)0x7fff001fede0 = v12714;

    // 0x140f82f33: mov qword ptr [rbp - 0xd0], r8
    *(uint8_t*)0x7fff001fedd7 = t539;
    *(uint8_t*)0x7fff001fedd6 = t540;
    *(uint8_t*)0x7fff001fedd5 = t541;
    *(uint8_t*)0x7fff001fedd4 = t542;
    *(uint8_t*)0x7fff001fedd3 = t543;
    *(uint8_t*)0x7fff001fedd2 = t544;
    *(uint8_t*)0x7fff001fedd1 = t545;
    *(uint64_t*)0x7fff001fedd0 = v12727;

    // 0x140f82f41: mov qword ptr [rbp - 0xd8], r8
    *(uint8_t*)0x7fff001fedcf = t546;
    *(uint8_t*)0x7fff001fedce = t547;
    *(uint8_t*)0x7fff001fedcd = t548;
    *(uint8_t*)0x7fff001fedcc = t549;
    *(uint8_t*)0x7fff001fedcb = t550;
    *(uint8_t*)0x7fff001fedca = t551;
    *(uint8_t*)0x7fff001fedc9 = t552;
    *(uint64_t*)0x7fff001fedc8 = v12740;

    // 0x140f82f4f: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v12753;

    // 0x140f82f61: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001feddf = 0x40;
    *(uint8_t*)0x7fff001fedde = 0x81;
    *(uint8_t*)0x7fff001feddd = 0x93;
    *(uint8_t*)0x7fff001feddc = 0xe3;
    *(uint8_t*)0x7fff001feddb = 0x4d;
    *(uint8_t*)0x7fff001fedda = 0x67;
    *(uint8_t*)0x7fff001fedd9 = 0x1;
    *(uint64_t*)0x7fff001fedd8 = v12768;

    // 0x140f82f77: cmp r13, rdi
    *(bytes<0>*)<sym> = 0xd7d15597f6592b16;

    // 0x140f82f7d: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee90 = v12800;

    // 0x140f82fc2: mov qword ptr [rdi + r11], rbx
    *(uint64_t*)0x7fff001fedb8 = v12861;

    // 0x140f82ff9: mov qword ptr [rbp - 0x48], r12
    *(uint64_t*)0x7fff001fee58 = v12924;

    // 0x140f83069: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fee60 = v13084;

    // 0x140f830ab: mov qword ptr [rbp - 0x20], rbx
    *(uint64_t*)0x7fff001fee80 = v12985;

    // 0x140f830cf: mov qword ptr [rbp - 0xb8], rsi
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x1;
    *(uint8_t*)0x7fff001fedeb = 0x40;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x3d;
    *(uint64_t*)0x7fff001fede8 = v12999;

    // 0x140f830ff: mov qword ptr [rbp - 0x38], r9
    *(uint64_t*)0x7fff001fee68 = v13311;

    // 0x140f83110: mov qword ptr [rbp - 0x60], r10
    *(uint8_t*)0x7fff001fee47 = 0x84;
    *(uint8_t*)0x7fff001fee46 = 0x26;
    *(uint8_t*)0x7fff001fee45 = 0xa5;
    *(uint8_t*)0x7fff001fee44 = 0xaf;
    *(uint8_t*)0x7fff001fee43 = 0xe8;
    *(uint8_t*)0x7fff001fee42 = 0x2b;
    *(uint8_t*)0x7fff001fee41 = 0x14;
    *(uint64_t*)0x7fff001fee40 = v12790;

    // 0x140f8314a: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee70 = v13400;

    // 0x140f83182: mov qword ptr [rbp - 0x58], rsi
    *(uint8_t*)0x7fff001fee4f = 0xf9;
    *(uint8_t*)0x7fff001fee4e = 0xc3;
    *(uint8_t*)0x7fff001fee4d = 0x53;
    *(uint8_t*)0x7fff001fee4c = 0xfb;
    *(uint8_t*)0x7fff001fee4b = 0xd8;
    *(uint8_t*)0x7fff001fee4a = 0x51;
    *(uint8_t*)0x7fff001fee49 = 0x8;
    *(uint64_t*)0x7fff001fee48 = v13472;

    // 0x140f83259: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x4ec479bd67280cd9;

    // 0x140f8326a: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x0;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x0;
    *(uint64_t*)0x7fff001fee88 = v13737;

    // 0x140f8329d: mov qword ptr [rbp - 0x48], r9
    *(uint8_t*)0x7fff001fee5f = 0x4c;
    *(uint8_t*)0x7fff001fee5e = 0x20;
    *(uint8_t*)0x7fff001fee5d = 0x1f;
    *(uint8_t*)0x7fff001fee5c = 0x98;
    *(uint8_t*)0x7fff001fee5b = 0x9d;
    *(uint8_t*)0x7fff001fee5a = 0x20;
    *(uint8_t*)0x7fff001fee59 = 0x67;
    *(uint64_t*)0x7fff001fee58 = v13808;

    // 0x140f83370: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v14051;

    // 0x140f833d0: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x33251aafceb4524b;

    // 0x140f833f6: mov qword ptr [rbp - 8], rdx
    *(uint64_t*)0x7fff001fee98 = v14183;

    // 0x140f83441: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fee1f = 0x87;
    *(uint8_t*)0x7fff001fee1e = 0xd5;
    *(uint8_t*)0x7fff001fee1d = 0x36;
    *(uint8_t*)0x7fff001fee1c = 0x41;
    *(uint8_t*)0x7fff001fee1b = 0x65;
    *(uint8_t*)0x7fff001fee1a = 0xa5;
    *(uint8_t*)0x7fff001fee19 = 0xff;
    *(uint64_t*)0x7fff001fee18 = v14289;

    // 0x140f83511: mov qword ptr [rbp - 0x20], r9
    *(uint8_t*)0x7fff001fee87 = 0x0;
    *(uint8_t*)0x7fff001fee86 = 0x0;
    *(uint8_t*)0x7fff001fee85 = 0x0;
    *(uint8_t*)0x7fff001fee84 = 0x0;
    *(uint8_t*)0x7fff001fee83 = 0x0;
    *(uint8_t*)0x7fff001fee82 = 0x0;
    *(uint8_t*)0x7fff001fee81 = 0x0;
    *(uint64_t*)0x7fff001fee80 = v14520;

    // 0x140f8352a: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fee67 = 0xe8;
    *(uint8_t*)0x7fff001fee66 = 0xb6;
    *(uint8_t*)0x7fff001fee65 = 0xe1;
    *(uint8_t*)0x7fff001fee64 = 0xad;
    *(uint8_t*)0x7fff001fee63 = 0x8b;
    *(uint8_t*)0x7fff001fee62 = 0x45;
    *(uint8_t*)0x7fff001fee61 = 0xfb;
    *(uint64_t*)0x7fff001fee60 = v14546;

    // 0x140f8356c: mov qword ptr [rcx + r9], r14
    *(uint8_t*)0x7fff001fedbf = 0xd8;
    *(uint8_t*)0x7fff001fedbe = 0xd7;
    *(uint8_t*)0x7fff001fedbd = 0xd0;
    *(uint8_t*)0x7fff001fedbc = 0xf1;
    *(uint8_t*)0x7fff001fedbb = 0xc1;
    *(uint8_t*)0x7fff001fedba = 0xb3;
    *(uint8_t*)0x7fff001fedb9 = 0x10;
    *(uint64_t*)0x7fff001fedb8 = v14607;

    // 0x140f83587: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x860540a727f50fa6;

    // 0x140f835a3: mov qword ptr [rbp - 0x98], r15
    *(uint8_t*)0x7fff001fee0f = 0xe8;
    *(uint8_t*)0x7fff001fee0e = 0xb6;
    *(uint8_t*)0x7fff001fee0d = 0xe1;
    *(uint8_t*)0x7fff001fee0c = 0xad;
    *(uint8_t*)0x7fff001fee0b = 0x8b;
    *(uint8_t*)0x7fff001fee0a = 0x45;
    *(uint8_t*)0x7fff001fee09 = 0xfb;
    *(uint64_t*)0x7fff001fee08 = v14565;

    // 0x140f835cf: mov qword ptr [rbp - 0x38], r9
    *(uint8_t*)0x7fff001fee6f = 0x63;
    *(uint8_t*)0x7fff001fee6e = 0x34;
    *(uint8_t*)0x7fff001fee6d = 0xe6;
    *(uint8_t*)0x7fff001fee6c = 0x3b;
    *(uint8_t*)0x7fff001fee6b = 0x5a;
    *(uint8_t*)0x7fff001fee6a = 0x82;
    *(uint8_t*)0x7fff001fee69 = 0xc3;
    *(uint64_t*)0x7fff001fee68 = v14730;

    // 0x140f835fd: mov qword ptr [rbp - 0x10], rdi
    *(uint8_t*)0x7fff001fee97 = 0x0;
    *(uint8_t*)0x7fff001fee96 = 0x0;
    *(uint8_t*)0x7fff001fee95 = 0x0;
    *(uint8_t*)0x7fff001fee94 = 0x0;
    *(uint8_t*)0x7fff001fee93 = 0x0;
    *(uint8_t*)0x7fff001fee92 = 0x0;
    *(uint8_t*)0x7fff001fee91 = 0x0;
    *(uint64_t*)0x7fff001fee90 = v14661;

    // 0x140f83613: mov qword ptr [rbp - 8], r11
    *(uint8_t*)0x7fff001fee9f = 0x0;
    *(uint8_t*)0x7fff001fee9e = 0x0;
    *(uint8_t*)0x7fff001fee9d = 0x0;
    *(uint8_t*)0x7fff001fee9c = 0x0;
    *(uint8_t*)0x7fff001fee9b = 0x0;
    *(uint8_t*)0x7fff001fee9a = 0x0;
    *(uint8_t*)0x7fff001fee99 = 0x0;
    *(uint64_t*)0x7fff001fee98 = v14841;

    // 0x140f83649: mov qword ptr [rbp - 0x30], rsi
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x0;
    *(uint8_t*)0x7fff001fee74 = 0x0;
    *(uint8_t*)0x7fff001fee73 = 0x0;
    *(uint8_t*)0x7fff001fee72 = 0x0;
    *(uint8_t*)0x7fff001fee71 = 0x0;
    *(uint64_t*)0x7fff001fee70 = v14919;

    // 0x140f83665: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fee57 = 0xbb;
    *(uint8_t*)0x7fff001fee56 = 0xbf;
    *(uint8_t*)0x7fff001fee55 = 0x1a;
    *(uint8_t*)0x7fff001fee54 = 0x55;
    *(uint8_t*)0x7fff001fee53 = 0x4d;
    *(uint8_t*)0x7fff001fee52 = 0x46;
    *(uint8_t*)0x7fff001fee51 = 0xc;
    *(uint64_t*)0x7fff001fee50 = v14955;

    // 0x140f83670: mov qword ptr [r14], rdx
    *(uint8_t*)0x7fff001feebf = 0xbb;
    *(uint8_t*)0x7fff001feebe = 0xbf;
    *(uint8_t*)0x7fff001feebd = 0x1a;
    *(uint8_t*)0x7fff001feebc = 0x55;
    *(uint8_t*)0x7fff001feebb = 0x4d;
    *(uint8_t*)0x7fff001feeba = 0x46;
    *(uint8_t*)0x7fff001feeb9 = 0xc;
    *(uint64_t*)0x7fff001feeb8 = v14955;

    // 0x140f83673: mov qword ptr [r14 + 8], rcx
    *(uint8_t*)0x7fff001feec7 = t553;
    *(uint8_t*)0x7fff001feec6 = t554;
    *(uint8_t*)0x7fff001feec5 = t555;
    *(uint8_t*)0x7fff001feec4 = t556;
    *(uint8_t*)0x7fff001feec3 = t557;
    *(uint8_t*)0x7fff001feec2 = t558;
    *(uint8_t*)0x7fff001feec1 = t559;
    *(uint64_t*)0x7fff001feec0 = v14943;

    // 0x140f8367e: mov ecx, r15d
    *(bytes<0>*)<sym> = t560;

    // 0x140f83681: and ecx, 0xcc9078e8
    *(bytes<0>*)<sym> = t561;

    // 0x140f836b8: and ecx, 0x308bf3ad
    *(bytes<0>*)<sym> = t562;

    // 0x140f836c5: cmp esi, 0x39920f1d
    *(bytes<0>*)<sym> = t563;

    // 0x140f836cb: adc r13d, 0
    *(bytes<0>*)<sym> = t564;

    // 0x140f836d2: cmp rdx, rax
    *(bytes<0>*)<sym> = t565;

    // 0x140f836d5: sbb r13d, ecx
    *(bytes<0>*)<sym> = t566;

    // 0x140f836d8: add r13d, 0x5845f9d6
    *(bytes<0>*)<sym> = t567;

    // 0x140f83720: mov qword ptr [r14 + 0x30], r8
    *(uint8_t*)0x7fff001feeef = t568;
    *(uint8_t*)0x7fff001feeee = t569;
    *(uint8_t*)0x7fff001feeed = t570;
    *(uint8_t*)0x7fff001feeec = t571;
    *(uint8_t*)0x7fff001feeeb = t572;
    *(uint8_t*)0x7fff001feeea = t573;
    *(uint8_t*)0x7fff001feee9 = t574;
    *(uint64_t*)0x7fff001feee8 = v15203;

    // 0x140f837a6: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee7f = 0xa6;
    *(uint8_t*)0x7fff001fee7e = 0x5c;
    *(uint8_t*)0x7fff001fee7d = 0x1b;
    *(uint8_t*)0x7fff001fee7c = 0x21;
    *(uint8_t*)0x7fff001fee7b = 0xb2;
    *(uint8_t*)0x7fff001fee7a = 0xdd;
    *(uint8_t*)0x7fff001fee79 = 0x79;
    *(uint64_t*)0x7fff001fee78 = v15347;

    // 0x140f83802: mov qword ptr [r14 + 0x88], r15
    *(uint8_t*)0x7fff001fef47 = t575;
    *(uint8_t*)0x7fff001fef46 = t576;
    *(uint8_t*)0x7fff001fef45 = t577;
    *(uint8_t*)0x7fff001fef44 = t578;
    *(uint8_t*)0x7fff001fef43 = t579;
    *(uint8_t*)0x7fff001fef42 = t580;
    *(uint8_t*)0x7fff001fef41 = t581;
    *(uint64_t*)0x7fff001fef40 = v15485;

    // 0x140f83848: mov qword ptr [r14 + 0xe8], r15
    *(uint8_t*)0x7fff001fefa7 = t582;
    *(uint8_t*)0x7fff001fefa6 = t583;
    *(uint8_t*)0x7fff001fefa5 = t584;
    *(uint8_t*)0x7fff001fefa4 = t585;
    *(uint8_t*)0x7fff001fefa3 = t586;
    *(uint8_t*)0x7fff001fefa2 = t587;
    *(uint8_t*)0x7fff001fefa1 = t588;
    *(uint64_t*)0x7fff001fefa0 = v15579;

    // 0x140f83882: mov qword ptr [r14 + 0xf0], rdx
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = v15658;

    // 0x140f838ae: mov qword ptr [r14 + 0x158], rax
    *(uint8_t*)0x7fff001ff017 = t589;
    *(uint8_t*)0x7fff001ff016 = t590;
    *(uint8_t*)0x7fff001ff015 = t591;
    *(uint8_t*)0x7fff001ff014 = t592;
    *(uint8_t*)0x7fff001ff013 = t593;
    *(uint8_t*)0x7fff001ff012 = t594;
    *(uint8_t*)0x7fff001ff011 = t595;
    *(uint64_t*)0x7fff001ff010 = v15721;

    // 0x140f838ca: mov qword ptr [r14 + 0x170], rcx
    *(uint8_t*)0x7fff001ff02f = t596;
    *(uint8_t*)0x7fff001ff02e = t597;
    *(uint8_t*)0x7fff001ff02d = t598;
    *(uint8_t*)0x7fff001ff02c = t599;
    *(uint8_t*)0x7fff001ff02b = t600;
    *(uint8_t*)0x7fff001ff02a = t601;
    *(uint8_t*)0x7fff001ff029 = t602;
    *(uint64_t*)0x7fff001ff028 = v15756;

    // 0x140f83911: mov qword ptr [r14 + 0x198], rsi
    *(uint8_t*)0x7fff001ff057 = 0x40;
    *(uint8_t*)0x7fff001ff056 = 0x81;
    *(uint8_t*)0x7fff001ff055 = 0x93;
    *(uint8_t*)0x7fff001ff054 = 0xe3;
    *(uint8_t*)0x7fff001ff053 = 0x4d;
    *(uint8_t*)0x7fff001ff052 = 0x67;
    *(uint8_t*)0x7fff001ff051 = 0x1;
    *(uint64_t*)0x7fff001ff050 = v15833;

    // 0x140f83954: mov qword ptr [r14 + 0x1a0], rcx
    *(uint8_t*)0x7fff001ff05f = 0xbc;
    *(uint8_t*)0x7fff001ff05e = 0x99;
    *(uint8_t*)0x7fff001ff05d = 0xc6;
    *(uint8_t*)0x7fff001ff05c = 0x7c;
    *(uint8_t*)0x7fff001ff05b = 0x75;
    *(uint8_t*)0x7fff001ff05a = 0xf1;
    *(uint8_t*)0x7fff001ff059 = 0x10;
    *(uint64_t*)0x7fff001ff058 = v15905;

    // 0x140f83988: mov qword ptr [r14 + 0x1a8], rdx
    *(uint8_t*)0x7fff001ff067 = 0x0;
    *(uint8_t*)0x7fff001ff066 = 0x0;
    *(uint8_t*)0x7fff001ff065 = 0x0;
    *(uint8_t*)0x7fff001ff064 = 0x1;
    *(uint8_t*)0x7fff001ff063 = 0x40;
    *(uint8_t*)0x7fff001ff062 = 0x43;
    *(uint8_t*)0x7fff001ff061 = 0x31;
    *(uint64_t*)0x7fff001ff060 = v15958;

    // 0x14048a622: call 0x14038d18e
    *(uint8_t*)0x7fff001feeb7 = 0x0;
    *(uint8_t*)0x7fff001feeb6 = 0x0;
    *(uint8_t*)0x7fff001feeb5 = 0x0;
    *(uint8_t*)0x7fff001feeb4 = 0x1;
    *(uint8_t*)0x7fff001feeb3 = 0x40;
    *(uint8_t*)0x7fff001feeb2 = 0x48;
    *(uint8_t*)0x7fff001feeb1 = 0xa6;
    *(uint64_t*)0x7fff001feeb0 = 0x14048a627;
```
