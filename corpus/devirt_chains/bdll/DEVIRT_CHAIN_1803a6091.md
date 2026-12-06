# Devirtualized pseudocode — chain bdll_1803a6091

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803a6091` |
| seed | `0x3d8a42f0c76c3992` |
| insns_emulated | `3914` |
| expected_insns | `1416` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x34f86c756b08c9a4` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1391 |
| raw mem_writes | 6127 |
| stmts after lifting | 2834 |
| constant-only writes before fold | 1711 |
| constant-only writes after fold  | 1711 |
| byte-stores coalesced | 133 |
| stmts killed by DCE | 918 |
| CSE duplicate RHS avoided | 51 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.34 |

## Final register state (meta.final_regs)

```
   rax = 0x34f86c756b08b708
   rcx = 0x7db44e529d5670c2
   rdx = 0xd13f181f35f05c38
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x34f86c756b08c9a6
```

## CSE common sub-expressions

```
    t1 = (v2861 & v2859)
    t2 = (0x8 + v2805)
    t3 = (v2870 & v2859)
    t4 = (v2879 >> 0x23)
    t5 = zext<?>(v2896)
    t6 = zext<?>(v2899)
    t7 = (v2900 << 0x23)
    t8 = (v2908 | v2872)
    t9 = (v2956 - v2915)
   t10 = (v3115 - v2805)
   t11 = (0x18 + v2805)
   t12 = (v3129 & v2859)
   t13 = zext<?>(v3157)
   t14 = zext<?>(v3160)
   t15 = (v3161 << 0x23)
   t16 = (v3169 | v3142)
   t17 = (v3185 - v3176)
   t18 = (0x10 + v2805)
   t19 = (v3212 & v2859)
   t20 = zext<?>(v3229)
   t21 = (v3230 << 0x23)
   t22 = (v3238 | v3214)
   t23 = (v3252 - v3245)
   t24 = zext<?>(v5248)
   t25 = (v5253 ^ v5251)
   t26 = (v5255 * v5251)
   t27 = (v5266 >> 0x3c)
   t28 = (v5275 >> 0x20)
   t29 = (v5277 >> (zext<64>(extract<7:0>(v5268)) & 0x3f))
   t30 = (v5284 ^ v5262)
   t31 = (v5300 ^ v5298)
   t32 = (v5302 * v5298)
   t33 = (v5313 >> 0x3c)
   t34 = (v5322 >> 0x20)
   t35 = (v5324 >> (zext<64>(extract<7:0>(v5315)) & 0x3f))
   t36 = (v5291 * v5251)
   t37 = (v5331 ^ v5309)
   t38 = (v5342 * v5298)
   t39 = (v5349 ^ v5338)
   t40 = (v5360 ^ v5353)
   t41 = concat(0x0, ((v5374 == 1) ? 0x1 : 0x0))
   t42 = (v5387 ^ v5385)
   t43 = (v5389 * v5385)
   t44 = (v5400 >> 0x3c)
   t45 = (v5409 >> 0x20)
   t46 = (v5411 >> (zext<64>(extract<7:0>(v5402)) & 0x3f))
   t47 = (v5418 ^ v5396)
   t48 = (v5425 * v5385)
   t49 = (v5432 ^ v5338)
   t50 = (v5443 ^ v5436)
   t51 = concat(0x0, ((v5457 == 1) ? 0x1 : 0x0))
   t52 = (v5470 ^ v5468)
   t53 = (v5472 * v5468)
   t54 = (v5483 >> 0x3c)
   t55 = (v5492 >> 0x20)
   t56 = (v5494 >> (zext<64>(extract<7:0>(v5485)) & 0x3f))
   t57 = (v5452 | v5369)
   t58 = (v5501 ^ v5479)
   t59 = (v5515 * v5468)
   t60 = (v5522 ^ v5338)
   t61 = (v5533 ^ v5526)
   t62 = concat(0x0, ((v5547 == 1) ? 0x1 : 0x0))
   t63 = (v5542 | v5508)
   t64 = concat(0x0, ((v5574 == 0) ? 0x1 : 0x0))
   t65 = (v5858 | v5576)
   t66 = (v5865 * v5240)
   t67 = (v5876 + v5872)
   t68 = (v5884 - v4578)
   t69 = (v5892 - v5206)
   t70 = (v5948 + v5900)
   t71 = zext<?>(v6392)
   t72 = (v5249 ^ v6414)
   t73 = (v6416 * v6414)
   t74 = (v6427 >> 0x3c)
   t75 = (v6436 >> 0x20)
   t76 = (v6438 >> (zext<64>(extract<7:0>(v6429)) & 0x3f))
   t77 = zext<?>(v6454)
   t78 = (v6445 ^ v6423)
   t79 = (v6484 * v6414)
   t80 = (v6491 ^ v5338)
   t81 = (v6502 & v6407)
   t82 = (v6495 - v6382)
   t83 = (v6567 ^ v6565)
   t84 = (v6569 * v6565)
   t85 = (v6580 >> 0x3c)
   t86 = (v6589 >> 0x20)
   t87 = (v6591 >> (zext<64>(extract<7:0>(v6582)) & 0x3f))
   t88 = (v6605 + v6557)
   t89 = (v6598 ^ v6576)
   t90 = (v6615 * v6565)
   t91 = (v6628 ^ v6626)
   t92 = (v6630 * v6626)
   t93 = (v6641 >> 0x3c)
   t94 = (v6650 >> 0x20)
   t95 = (v6652 >> (zext<64>(extract<7:0>(v6643)) & 0x3f))
   t96 = (v6659 ^ v6637)
   t97 = (v6666 * v6626)
   t98 = (v6673 ^ v6622)
   t99 = (v6684 ^ v6677)
  t100 = (v6695 ^ v6693)
  t101 = (v6697 * v6693)
  t102 = (v6708 >> 0x3c)
  t103 = (v6717 >> 0x20)
  t104 = (v6719 >> (zext<64>(extract<7:0>(v6710)) & 0x3f))
  t105 = (v6726 ^ v6704)
  t106 = (v6733 * v6693)
  t107 = (v6740 ^ v6622)
  t108 = (v6751 ^ v6744)
  t109 = (v6753 | v6686)
  t110 = concat(extract<63:8>(v6686), ((v6769 == 1) ? 0x1 : 0x0))
  t111 = (v6775 ^ v6773)
  t112 = (v6777 * v6773)
  t113 = (v6788 >> 0x3c)
  t114 = (v6797 >> 0x20)
  t115 = (v6799 >> (zext<64>(extract<7:0>(v6790)) & 0x3f))
  t116 = (v6806 ^ v6784)
  t117 = (v6813 * v6773)
  t118 = concat(extract<63:8>(v6686), 0x0)
  t119 = (v6820 ^ v6622)
  t120 = concat(0x0, ((v6855 == 1) ? 0x1 : 0x0))
  t121 = (v6504 ^ v6867)
  t122 = (v6869 * v6867)
  t123 = (v6880 >> 0x3c)
  t124 = (v6889 >> 0x20)
  t125 = (v6891 >> (zext<64>(extract<7:0>(v6882)) & 0x3f))
  t126 = (v6898 ^ v6876)
  t127 = (v6914 * v6867)
  t128 = (v6921 ^ v6622)
  t129 = (v6943 - v6382)
  t130 = (v7009 + v6961)
  t131 = (v7510 + v2805)
  t132 = (v7512 - v3009)
  t133 = (v7617 + v4028)
  t134 = -(v7858)
  t135 = (v7844 - v7854)
  t136 = (v7890 - v7854)
  t137 = (v8247 ^ v2983)
  t138 = (v8256 - v8202)
  t139 = (v8307 - v8270)
  t140 = (v8474 + v8523)
  t141 = -(v8527)
  t142 = (v8549 - v8523)
  t143 = (v8503 - v8523)
  t144 = (v8607 + v8599)
  t145 = (v8685 - v8249)
  t146 = (v8695 + v8249)
  t147 = concat(extract<63:8>(v9471), 0x0)
  t148 = (v9588 - v9569)
  t149 = (v9810 - v9802)
  t150 = (v9820 + v9812)
  t151 = (v10293 * v10291)
  t152 = (v10299 >> 0x20)
  t153 = (v10308 >> 0x3c)
  t154 = (v10301 >> (zext<64>(extract<7:0>(v10310)) & 0x3f))
  t155 = (v10317 ^ v10295)
  t156 = (v10324 * v10291)
  t157 = (v10331 ^ v10133)
  t158 = (v10359 * v10335)
  t159 = (v10365 ^ v10133)
  t160 = (v10367 ^ v10361)
  t161 = (v10381 * v10335)
  t162 = (v10387 ^ v10383)
  t163 = (v10335 * v10289)
  t164 = (v10426 - v10422)
  t165 = extract<63:56>(v2059)
  t166 = extract<55:48>(v2059)
  t167 = extract<47:40>(v2059)
  t168 = extract<39:32>(v2059)
  t169 = extract<31:24>(v2059)
  t170 = extract<23:16>(v2059)
  t171 = extract<15:8>(v2059)
  t172 = extract<63:56>(v2050)
  t173 = extract<55:48>(v2050)
  t174 = extract<47:40>(v2050)
  t175 = extract<39:32>(v2050)
  t176 = extract<31:24>(v2050)
  t177 = extract<23:16>(v2050)
  t178 = extract<15:8>(v2050)
  t179 = extract<63:56>(v2056)
  t180 = extract<55:48>(v2056)
  t181 = extract<47:40>(v2056)
  t182 = extract<39:32>(v2056)
  t183 = extract<31:24>(v2056)
  t184 = extract<23:16>(v2056)
  t185 = extract<15:8>(v2056)
  t186 = extract<63:56>(v2048)
  t187 = extract<55:48>(v2048)
  t188 = extract<47:40>(v2048)
  t189 = extract<39:32>(v2048)
  t190 = extract<31:24>(v2048)
  t191 = extract<23:16>(v2048)
  t192 = extract<15:8>(v2048)
  t193 = extract<63:56>(v2049)
  t194 = extract<55:48>(v2049)
  t195 = extract<47:40>(v2049)
  t196 = extract<39:32>(v2049)
  t197 = extract<31:24>(v2049)
  t198 = extract<23:16>(v2049)
  t199 = extract<15:8>(v2049)
  t200 = extract<63:56>(v2055)
  t201 = extract<55:48>(v2055)
  t202 = extract<47:40>(v2055)
  t203 = extract<39:32>(v2055)
  t204 = extract<31:24>(v2055)
  t205 = extract<23:16>(v2055)
  t206 = extract<15:8>(v2055)
  t207 = extract<63:56>(v2054)
  t208 = extract<55:48>(v2054)
  t209 = extract<47:40>(v2054)
  t210 = extract<39:32>(v2054)
  t211 = extract<31:24>(v2054)
  t212 = extract<23:16>(v2054)
  t213 = extract<15:8>(v2054)
  t214 = extract<63:56>(v2051)
  t215 = extract<55:48>(v2051)
  t216 = extract<47:40>(v2051)
  t217 = extract<39:32>(v2051)
  t218 = extract<31:24>(v2051)
  t219 = extract<23:16>(v2051)
  t220 = extract<15:8>(v2051)
  t221 = extract<63:56>(v2247)
  t222 = extract<55:48>(v2247)
  t223 = extract<47:40>(v2247)
  t224 = extract<39:32>(v2247)
  t225 = extract<31:24>(v2247)
  t226 = extract<23:16>(v2247)
  t227 = extract<15:8>(v2247)
  t228 = extract<63:56>(v2058)
  t229 = extract<55:48>(v2058)
  t230 = extract<47:40>(v2058)
  t231 = extract<39:32>(v2058)
  t232 = extract<31:24>(v2058)
  t233 = extract<23:16>(v2058)
  t234 = extract<15:8>(v2058)
  t235 = extract<63:56>(v2053)
  t236 = extract<55:48>(v2053)
  t237 = extract<47:40>(v2053)
  t238 = extract<39:32>(v2053)
  t239 = extract<31:24>(v2053)
  t240 = extract<23:16>(v2053)
  t241 = extract<15:8>(v2053)
  t242 = extract<63:56>(v2057)
  t243 = extract<55:48>(v2057)
  t244 = extract<47:40>(v2057)
  t245 = extract<39:32>(v2057)
  t246 = extract<31:24>(v2057)
  t247 = extract<23:16>(v2057)
  t248 = extract<15:8>(v2057)
  t249 = extract<63:56>(v2807)
  t250 = extract<55:48>(v2807)
  t251 = extract<47:40>(v2807)
  t252 = extract<39:32>(v2807)
  t253 = extract<31:24>(v2807)
  t254 = extract<23:16>(v2807)
  t255 = extract<15:8>(v2807)
  t256 = extract<63:56>(v2833)
  t257 = extract<55:48>(v2833)
  t258 = extract<47:40>(v2833)
  t259 = extract<39:32>(v2833)
  t260 = extract<31:24>(v2833)
  t261 = extract<23:16>(v2833)
  t262 = extract<15:8>(v2833)
  t263 = (v2872 - v2863)
  t264 = extract<31:0>(v2881)
  t265 = (v2896 + zext<?>(v2890))
  t266 = extract<63:56>(v2970)
  t267 = extract<55:48>(v2970)
  t268 = extract<47:40>(v2970)
  t269 = extract<39:32>(v2970)
  t270 = extract<31:24>(v2970)
  t271 = extract<23:16>(v2970)
  t272 = extract<15:8>(v2970)
  t273 = extract<63:56>(v2983)
  t274 = extract<55:48>(v2983)
  t275 = extract<47:40>(v2983)
  t276 = extract<39:32>(v2983)
  t277 = extract<31:24>(v2983)
  t278 = extract<23:16>(v2983)
  t279 = extract<15:8>(v2983)
  t280 = extract<63:56>(v2996)
  t281 = extract<55:48>(v2996)
  t282 = extract<47:40>(v2996)
  t283 = extract<39:32>(v2996)
  t284 = extract<31:24>(v2996)
  t285 = extract<23:16>(v2996)
  t286 = extract<15:8>(v2996)
  t287 = extract<63:56>(v3022)
  t288 = extract<55:48>(v3022)
  t289 = extract<47:40>(v3022)
  t290 = extract<39:32>(v3022)
  t291 = extract<31:24>(v3022)
  t292 = extract<23:16>(v3022)
  t293 = extract<15:8>(v3022)
  t294 = extract<63:56>(v3035)
  t295 = extract<55:48>(v3035)
  t296 = extract<47:40>(v3035)
  t297 = extract<39:32>(v3035)
  t298 = extract<31:24>(v3035)
  t299 = extract<23:16>(v3035)
  t300 = extract<15:8>(v3035)
  t301 = extract<63:56>(v3061)
  t302 = extract<55:48>(v3061)
  t303 = extract<47:40>(v3061)
  t304 = extract<39:32>(v3061)
  t305 = extract<31:24>(v3061)
  t306 = extract<23:16>(v3061)
  t307 = extract<15:8>(v3061)
  t308 = extract<63:56>(v2805)
  t309 = extract<55:48>(v2805)
  t310 = extract<47:40>(v2805)
  t311 = extract<39:32>(v2805)
  t312 = extract<31:24>(v2805)
  t313 = extract<23:16>(v2805)
  t314 = extract<15:8>(v2805)
  t315 = (v3142 - 0x18)
  t316 = (v3157 + zext<?>(v3151))
  t317 = (v3214 - 0x10)
  t318 = (extract<31:0>(v2881) + zext<?>(v3223))
  t319 = zext<?>(v3006)
  t320 = extract<31:0>(v5376)
  t321 = extract<31:0>(v5459)
  t322 = (extract<31:0>(v6390) & extract<31:0>(v5376))
  t323 = (v6833 - v6840)
  t324 = extract<63:56>(v6925)
  t325 = extract<55:48>(v6925)
  t326 = extract<47:40>(v6925)
  t327 = extract<39:32>(v6925)
  t328 = extract<31:24>(v6925)
  t329 = extract<23:16>(v6925)
  t330 = extract<15:8>(v6925)
  t331 = extract<63:56>(v7621)
  t332 = extract<55:48>(v7621)
  t333 = extract<47:40>(v7621)
  t334 = extract<39:32>(v7621)
  t335 = extract<31:24>(v7621)
  t336 = extract<23:16>(v7621)
  t337 = extract<15:8>(v7621)
  t338 = extract<63:56>(v8036)
  t339 = extract<55:48>(v8036)
  t340 = extract<47:40>(v8036)
  t341 = extract<39:32>(v8036)
  t342 = extract<31:24>(v8036)
  t343 = extract<23:16>(v8036)
  t344 = extract<15:8>(v8036)
  t345 = extract<63:56>(v8699)
  t346 = extract<55:48>(v8699)
  t347 = extract<47:40>(v8699)
  t348 = extract<39:32>(v8699)
  t349 = extract<31:24>(v8699)
  t350 = extract<23:16>(v8699)
  t351 = extract<15:8>(v8699)
  t352 = extract<63:56>(v9421)
  t353 = extract<55:48>(v9421)
  t354 = extract<47:40>(v9421)
  t355 = extract<39:32>(v9421)
  t356 = extract<31:24>(v9421)
  t357 = extract<23:16>(v9421)
  t358 = extract<15:8>(v9421)
  t359 = extract<63:56>(v9434)
  t360 = extract<55:48>(v9434)
  t361 = extract<47:40>(v9434)
  t362 = extract<39:32>(v9434)
  t363 = extract<31:24>(v9434)
  t364 = extract<23:16>(v9434)
  t365 = extract<15:8>(v9434)
  t366 = extract<63:56>(v8677)
  t367 = extract<55:48>(v8677)
  t368 = extract<47:40>(v8677)
  t369 = extract<39:32>(v8677)
  t370 = extract<31:24>(v8677)
  t371 = extract<23:16>(v8677)
  t372 = extract<15:8>(v8677)
  t373 = extract<63:56>(v9471)
  t374 = extract<55:48>(v9471)
  t375 = extract<47:40>(v9471)
  t376 = extract<39:32>(v9471)
  t377 = extract<31:24>(v9471)
  t378 = extract<23:16>(v9471)
  t379 = extract<15:8>(v9471)
  t380 = extract<63:56>(v10139)
  t381 = extract<55:48>(v10139)
  t382 = extract<47:40>(v10139)
  t383 = extract<39:32>(v10139)
  t384 = extract<31:24>(v10139)
  t385 = extract<23:16>(v10139)
  t386 = extract<15:8>(v10139)
  t387 = extract<63:56>(v10163)
  t388 = extract<55:48>(v10163)
  t389 = extract<47:40>(v10163)
  t390 = extract<39:32>(v10163)
  t391 = extract<31:24>(v10163)
  t392 = extract<23:16>(v10163)
  t393 = extract<15:8>(v10163)
  t394 = extract<63:56>(v10117)
  t395 = extract<55:48>(v10117)
  t396 = extract<47:40>(v10117)
  t397 = extract<39:32>(v10117)
  t398 = extract<31:24>(v10117)
  t399 = extract<23:16>(v10117)
  t400 = extract<15:8>(v10117)
  t401 = extract<63:56>(v10151)
  t402 = extract<55:48>(v10151)
  t403 = extract<47:40>(v10151)
  t404 = extract<39:32>(v10151)
  t405 = extract<31:24>(v10151)
  t406 = extract<23:16>(v10151)
  t407 = extract<15:8>(v10151)
  t408 = extract<7:0>(v10428)
  t409 = (0x2 * extract<7:0>(v10428))
  t410 = (0x3 * extract<7:0>(v10428))
  t411 = (0x4 * extract<7:0>(v10428))
  t412 = (0x5 * extract<7:0>(v10428))
  t413 = (0x6 * extract<7:0>(v10428))
  t414 = (0x7 * extract<7:0>(v10428))
  t415 = (0x8 * extract<7:0>(v10428))
  t416 = (0x9 * extract<7:0>(v10428))
  t417 = (0xa * extract<7:0>(v10428))
  t418 = (0xb * extract<7:0>(v10428))
  t419 = (0xc * extract<7:0>(v10428))
  t420 = (0xd * extract<7:0>(v10428))
  t421 = (0xe * extract<7:0>(v10428))
  t422 = (0xf * extract<7:0>(v10428))
  t423 = (0x10 * extract<7:0>(v10428))
  t424 = (0x11 * extract<7:0>(v10428))
  t425 = (0x12 * extract<7:0>(v10428))
  t426 = (0x13 * extract<7:0>(v10428))
  t427 = (0x14 * extract<7:0>(v10428))
  t428 = (0x15 * extract<7:0>(v10428))
  t429 = (0x16 * extract<7:0>(v10428))
  t430 = (0x17 * extract<7:0>(v10428))
  t431 = (0x18 * extract<7:0>(v10428))
  t432 = (0x19 * extract<7:0>(v10428))
  t433 = (0x1a * extract<7:0>(v10428))
  t434 = (0x1b * extract<7:0>(v10428))
  t435 = (0x1c * extract<7:0>(v10428))
  t436 = (0x1d * extract<7:0>(v10428))
  t437 = (0x1e * extract<7:0>(v10428))
  t438 = (0x1f * extract<7:0>(v10428))
  t439 = (0x20 * extract<7:0>(v10428))
  t440 = (0x21 * extract<7:0>(v10428))
  t441 = (0x22 * extract<7:0>(v10428))
  t442 = (0x23 * extract<7:0>(v10428))
  t443 = (0x24 * extract<7:0>(v10428))
  t444 = (0x25 * extract<7:0>(v10428))
  t445 = (0x26 * extract<7:0>(v10428))
  t446 = (0x27 * extract<7:0>(v10428))
  t447 = (0x28 * extract<7:0>(v10428))
  t448 = (0x29 * extract<7:0>(v10428))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x181735deb: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1812cfce0: mov rbp, rsp
    rbp = v2770;

    // 0x1812cfcea: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x1812cfcf5: mov r8, qword ptr [r12 + 8]
    r8 = v2059;

    // 0x1812cfcfa: mov rax, qword ptr [r12 + 0x38]
    rax = v2050;

    // 0x1812cfd03: mov rax, qword ptr [r12 + 0x50]
    rax = v2234;

    // 0x1812cfd0f: mov rax, qword ptr [r12 + 0x78]
    rax = v2048;

    // 0x1812cfd1b: mov rdi, qword ptr [r12 + 0x198]
    rdi = v2731;

    // 0x1812cfd31: mov rax, r8
    rax = v2805;

    // 0x1812cfd34: and rax, r10
    rax = t1;

    // 0x1812cfd37: lea rsi, [r8 + 8]
    rsi = t2;

    // 0x1812cfd3b: and rsi, r10
    rsi = t3;

    // 0x1812cfd3e: mov rdx, r8
    rdx = v2805;

    // 0x1812cfd41: shr rdx, 0x23
    rdx = t4;

    // 0x1812cfd48: mov ecx, edx
    rcx = t5;

    // 0x1812cfd4a: adc ecx, 0
    rcx = t6;

    // 0x1812cfd4d: shl rcx, 0x23
    rcx = t7;

    // 0x1812cfd51: or rcx, rsi
    rcx = t8;

    // 0x1812cfd68: mov rdi, r12
    rdi = v2673;

    // 0x1812cfd79: mov rsi, r12
    rsi = v2954;

    // 0x1812cfd7c: sub rsi, rcx
    rsi = t9;

    // 0x1812cfd83: mov rax, qword ptr [rdi + 0x80]
    rax = v2049;

    // 0x1812cfd91: mov rax, qword ptr [rdi + 0xa0]
    rax = v2055;

    // 0x1812cfd9c: mov rax, qword ptr [rdi + 0xb8]
    rax = v2054;

    // 0x1812cfdaa: mov rax, qword ptr [rdi + 0xc0]
    rax = v2398;

    // 0x1812cfdb5: mov rax, qword ptr [rdi + 0xc8]
    rax = v2051;

    // 0x1812cfdc3: mov rax, qword ptr [rdi + 0xf0]
    rax = v2247;

    // 0x1812cfddf: mov rax, qword ptr [rdi + 0x120]
    rax = v2058;

    // 0x1812cfded: mov rax, qword ptr [rdi + 0x170]
    rax = v2411;

    // 0x1812cfe1b: mov rcx, r12
    rcx = v2954;

    // 0x1812cfe1e: sub rcx, r8
    rcx = t10;

    // 0x1812cfe25: lea rsi, [r8 + 0x18]
    rsi = t11;

    // 0x1812cfe2d: and rsi, r10
    rsi = t12;

    // 0x1812cfe34: mov edi, edx
    rdi = t13;

    // 0x1812cfe36: adc edi, 0
    rdi = t14;

    // 0x1812cfe39: shl rdi, 0x23
    rdi = t15;

    // 0x1812cfe3d: or rdi, rsi
    rdi = t16;

    // 0x1812cfe44: mov rsi, r12
    rsi = v2954;

    // 0x1812cfe47: sub rsi, rdi
    rsi = t17;

    // 0x1812cfe56: lea rsi, [r8 + 0x10]
    rsi = t18;

    // 0x1812cfe5a: and rsi, r10
    rsi = t19;

    // 0x1812cfe61: adc edx, 0
    rdx = t20;

    // 0x1812cfe64: shl rdx, 0x23
    rdx = t21;

    // 0x1812cfe68: or rdx, rsi
    rdx = t22;

    // 0x1812cfe6b: mov rsi, r12
    rsi = v2954;

    // 0x1812cfe6e: sub rsi, rdx
    rsi = t23;

    // 0x1812cfe75: mov r9, rax
    r9 = v3113;

    // 0x1812cfe7b: add rcx, rax
    rcx = v3113;

    // 0x1812cfe7e: mov r8, rcx
    r8 = v3275;

    // 0x1812cfe84: mov rbx, rax
    rbx = v3113;

    // 0x1812cfe87: mov r15, rax
    r15 = v3113;

    // 0x1812cfe9a: mov r14, rbx
    r14 = v3307;

    // 0x1812cfea7: mov rax, rdi
    rax = v3337;

    // 0x1812cfeae: or rax, r8
    rax = v3285;

    // 0x1812cfeb8: mov r8, r11
    r8 = v3210;

    // 0x1812cfebb: sub r8, rax
    r8 = v3372;

    // 0x1812cfebe: mov rax, r11
    rax = v3210;

    // 0x1812cfec5: mov r13, r11
    r13 = v3384;

    // 0x1812cfecf: mov r11, rax
    r11 = v3382;

    // 0x1812cfedc: mov r11, rax
    r11 = v3382;

    // 0x1812cfee5: mov rbx, r15
    rbx = v3294;

    // 0x1812cfee8: sub rbx, rax
    rbx = v3441;

    // 0x1812cfeeb: mov r15, rax
    r15 = v3382;

    // 0x1812cfef9: sub rcx, r15
    rcx = v3275;

    // 0x1812cff1d: or rax, rcx
    rax = v3496;

    // 0x1812cff28: mov rcx, r15
    rcx = v3451;

    // 0x1812cff54: mov r13, rax
    r13 = v3552;

    // 0x1812cff57: xor r13, r14
    r13 = v3632;

    // 0x1812cff5e: mov rcx, r13
    rcx = v3643;

    // 0x1812cff65: mov r15, r13
    r15 = v3643;

    // 0x1812cff83: mov r13, rax
    r13 = v3552;

    // 0x1812cff86: xor r13, r11
    r13 = v3690;

    // 0x1812cff8d: mov rcx, r13
    rcx = v3701;

    // 0x1812cff94: mov r14, r13
    r14 = v3701;

    // 0x1812cffbf: mov r10, rax
    r10 = v3552;

    // 0x1812cffc2: xor r10, r15
    r10 = v3757;

    // 0x1812cffc9: mov rcx, r10
    rcx = v3768;

    // 0x1812cffd0: mov r13, r10
    r13 = v3768;

    // 0x1812cfffb: xor rax, r10
    rax = v3824;

    // 0x1812d0002: mov rcx, rax
    rcx = v3833;

    // 0x1812d0009: mov r13, rax
    r13 = v3833;

    // 0x1812d0013: or r15, r11
    r15 = v3750;

    // 0x1812d002d: or rax, r15
    rax = v3862;

    // 0x1812d0051: mov rax, qword ptr [rbp - 0xd0]
    rax = v3354;

    // 0x1812d0058: add rax, rcx
    rax = v3937;

    // 0x1812d0070: mov r10, qword ptr [rbp - 0x28]
    r10 = v2846;

    // 0x1812d0092: mov rbx, qword ptr [rbp - 0x38]
    rbx = v3009;

    // 0x1812d00aa: mov r13, qword ptr [rbp - 0x60]
    r13 = v2939;

    // 0x1812d00c0: mov rsi, r15
    rsi = v4063;

    // 0x1812d00c3: xor rsi, rdx
    rsi = v4065;

    // 0x1812d00ca: mov rcx, rsi
    rcx = v4076;

    // 0x1812d00d1: mov r8, rsi
    r8 = v4076;

    // 0x1812d00e5: mov r9, r15
    r9 = v4063;

    // 0x1812d00e8: xor r9, rax
    r9 = v4105;

    // 0x1812d00ef: mov rcx, r9
    rcx = v4116;

    // 0x1812d00f6: mov rdi, r9
    rdi = v4116;

    // 0x1812d0122: mov r11, r10
    r11 = v4176;

    // 0x1812d0128: mov rdx, rbx
    rdx = v4018;

    // 0x1812d015e: mov r8, r15
    r8 = v4063;

    // 0x1812d0161: xor r8, rax
    r8 = v4236;

    // 0x1812d0168: mov rcx, r8
    rcx = v4247;

    // 0x1812d016f: mov rbx, r8
    rbx = v4247;

    // 0x1812d019e: or rax, r14
    rax = v4216;

    // 0x1812d01ae: mov r8, r15
    r8 = v4063;

    // 0x1812d01b1: xor r8, rax
    r8 = v4339;

    // 0x1812d01b8: mov rcx, r8
    rcx = v4350;

    // 0x1812d01bf: mov r14, r8
    r14 = v4350;

    // 0x1812d01fe: imul rax, rcx
    rax = v4449;

    // 0x1812d020f: add rsi, r9
    rsi = v4479;

    // 0x1812d0220: mov rax, r15
    rax = v4063;

    // 0x1812d023a: add rsi, r15
    rsi = v4514;

    // 0x1812d0240: mov rcx, r15
    rcx = v4063;

    // 0x1812d0243: mov r12, r15
    r12 = v4063;

    // 0x1812d0266: mov r15, rdx
    r15 = v4501;

    // 0x1812d026d: mov r8, rdx
    r8 = v4501;

    // 0x1812d0273: mov rbx, r9
    rbx = v4505;

    // 0x1812d0279: mov r9, r12
    r9 = v4533;

    // 0x1812d027c: sub r9, rdx
    r9 = v4632;

    // 0x1812d027f: mov rsi, r9
    rsi = v4634;

    // 0x1812d0285: mov r14, rbx
    r14 = v4623;

    // 0x1812d02a0: add r9, r8
    r9 = v4695;

    // 0x1812d02b8: mov r8, r12
    r8 = v4533;

    // 0x1812d02c1: sub rdx, r12
    rdx = v4501;

    // 0x1812d02cb: mov rbx, rdx
    rbx = v4761;

    // 0x1812d02f5: or rax, rsi
    rax = v4644;

    // 0x1812d030b: mov r12, rax
    r12 = v4858;

    // 0x1812d030e: xor r12, r14
    r12 = v4881;

    // 0x1812d0315: mov rcx, r12
    rcx = v4892;

    // 0x1812d031c: mov r8, r12
    r8 = v4892;

    // 0x1812d033f: mov r12, rax
    r12 = v4858;

    // 0x1812d0342: xor r12, r9
    r12 = v4948;

    // 0x1812d0349: mov rcx, r12
    rcx = v4959;

    // 0x1812d0350: mov r14, r12
    r14 = v4959;

    // 0x1812d036e: mov r13, rax
    r13 = v4858;

    // 0x1812d0371: xor r13, r12
    r13 = v5006;

    // 0x1812d0378: mov rcx, r13
    rcx = v5017;

    // 0x1812d037f: mov r9, r13
    r9 = v5017;

    // 0x1812d0386: shr r9, cl
    r9 = v5032;

    // 0x1812d03aa: xor rax, r8
    rax = v5073;

    // 0x1812d03b1: mov rcx, rax
    rcx = v5082;

    // 0x1812d03b8: mov r12, rax
    r12 = v5082;

    // 0x1812d0401: or rax, qword ptr [rbp - 0x20]
    rax = v5186;

    // 0x1812d0405: imul rax, r10
    rax = v4596;

    // 0x1812d042b: movzx r15d, byte ptr [rbp - 0xc0]
    r15 = t24;

    // 0x1812d043d: mov rsi, r15
    rsi = v5249;

    // 0x1812d0440: xor rsi, rax
    rsi = t25;

    // 0x1812d0443: imul rsi, rax
    rsi = t26;

    // 0x1812d0447: mov rcx, rsi
    rcx = v5262;

    // 0x1812d044a: shr rcx, 0x3c
    rcx = t27;

    // 0x1812d044e: mov r9, rsi
    r9 = v5262;

    // 0x1812d0451: shr r9, 0x20
    r9 = t28;

    // 0x1812d0455: shr r9, cl
    r9 = t29;

    // 0x1812d0458: xor r9, rsi
    r9 = t30;

    // 0x1812d0465: mov r8, r15
    r8 = v5249;

    // 0x1812d0468: xor r8, rsi
    r8 = t31;

    // 0x1812d046b: imul r8, rsi
    r8 = t32;

    // 0x1812d046f: mov rcx, r8
    rcx = v5309;

    // 0x1812d0472: shr rcx, 0x3c
    rcx = t33;

    // 0x1812d0476: mov r11, r8
    r11 = v5309;

    // 0x1812d0479: shr r11, 0x20
    r11 = t34;

    // 0x1812d047d: shr r11, cl
    r11 = t35;

    // 0x1812d0480: imul r9, rax
    r9 = t36;

    // 0x1812d0484: xor r11, r8
    r11 = t37;

    // 0x1812d0487: imul r11, rsi
    r11 = t38;

    // 0x1812d048b: xor r11, r9
    r11 = t39;

    // 0x1812d049a: xor rax, r11
    rax = t40;

    // 0x1812d049d: sete cl
    rcx = t41;

    // 0x1812d04ad: mov r8, r15
    r8 = v5249;

    // 0x1812d04b0: xor r8, rsi
    r8 = t42;

    // 0x1812d04b3: imul r8, rsi
    r8 = t43;

    // 0x1812d04b7: mov rcx, r8
    rcx = v5396;

    // 0x1812d04ba: shr rcx, 0x3c
    rcx = t44;

    // 0x1812d04be: mov r11, r8
    r11 = v5396;

    // 0x1812d04c1: shr r11, 0x20
    r11 = t45;

    // 0x1812d04c5: shr r11, cl
    r11 = t46;

    // 0x1812d04c8: xor r11, r8
    r11 = t47;

    // 0x1812d04cb: imul r11, rsi
    r11 = t48;

    // 0x1812d04cf: xor r11, r9
    r11 = t49;

    // 0x1812d04de: xor r8, r11
    r8 = t50;

    // 0x1812d04e1: sete cl
    rcx = t51;

    // 0x1812d04f1: mov r11, r15
    r11 = v5249;

    // 0x1812d04f4: xor r11, rsi
    r11 = t52;

    // 0x1812d04f7: imul r11, rsi
    r11 = t53;

    // 0x1812d04fb: mov rcx, r11
    rcx = v5479;

    // 0x1812d04fe: shr rcx, 0x3c
    rcx = t54;

    // 0x1812d0502: mov r12, r11
    r12 = v5479;

    // 0x1812d0505: shr r12, 0x20
    r12 = t55;

    // 0x1812d0509: shr r12, cl
    r12 = t56;

    // 0x1812d050c: or r8, rax
    r8 = t57;

    // 0x1812d050f: xor r12, r11
    r12 = t58;

    // 0x1812d0512: imul r12, rsi
    r12 = t59;

    // 0x1812d0516: xor r12, r9
    r12 = t60;

    // 0x1812d0525: xor rax, r12
    rax = t61;

    // 0x1812d0528: sete cl
    rcx = t62;

    // 0x1812d0531: or rax, r8
    rax = t63;

    // 0x1812d0534: setne sil
    rsi = t64;

    // 0x1812d0538: mov rbx, qword ptr [rbp - 0xa8]
    rbx = v3074;

    // 0x1812d054b: mov r11, rdx
    r11 = v5580;

    // 0x1812d054e: xor r11, rax
    r11 = v5582;

    // 0x1812d0555: mov rcx, r11
    rcx = v5593;

    // 0x1812d055c: mov r8, r11
    r8 = v5593;

    // 0x1812d0577: mov r12, rdx
    r12 = v5580;

    // 0x1812d057a: xor r12, r11
    r12 = v5633;

    // 0x1812d0581: mov rcx, r12
    rcx = v5644;

    // 0x1812d0588: mov rax, r12
    rax = v5644;

    // 0x1812d05a6: mov r13, rdx
    r13 = v5580;

    // 0x1812d05a9: xor r13, r11
    r13 = v5691;

    // 0x1812d05b0: mov rcx, r13
    rcx = v5702;

    // 0x1812d05b7: mov r12, r13
    r12 = v5702;

    // 0x1812d05e8: or r11, rcx
    r11 = v5733;

    // 0x1812d05f9: xor rdx, r11
    rdx = v5783;

    // 0x1812d0600: mov rcx, rdx
    rcx = v5792;

    // 0x1812d0607: mov r12, rdx
    r12 = v5792;

    // 0x1812d0630: or rcx, rsi
    rcx = t65;

    // 0x1812d0633: imul rcx, r14
    rcx = t66;

    // 0x1812d063b: add r10, rcx
    r10 = t67;

    // 0x1812d063e: sub r10, qword ptr [rbp - 0x10]
    r10 = t68;

    // 0x1812d0642: sub r10, qword ptr [rbp - 8]
    r10 = t69;

    // 0x1812d0650: mov rsi, qword ptr [rbp - 0x70]
    rsi = v4063;

    // 0x1812d0654: xor rsi, rdx
    rsi = v5908;

    // 0x1812d065b: mov rcx, rsi
    rcx = v5919;

    // 0x1812d0662: mov r8, rsi
    r8 = v5919;

    // 0x1812d0676: add rax, r10
    rax = t70;

    // 0x1812d068d: mov r10, rbx
    r10 = v5578;

    // 0x1812d0690: xor r10, rdx
    r10 = v5976;

    // 0x1812d0697: mov rcx, r10
    rcx = v5987;

    // 0x1812d069e: mov rsi, r10
    rsi = v5987;

    // 0x1812d06c6: mov r10, rbx
    r10 = v5578;

    // 0x1812d06c9: xor r10, rdx
    r10 = v6037;

    // 0x1812d06d0: mov rcx, r10
    rcx = v6048;

    // 0x1812d06d7: mov r8, r10
    r8 = v6048;

    // 0x1812d06f5: mov r10, rbx
    r10 = v5578;

    // 0x1812d06f8: xor r10, rdx
    r10 = v6095;

    // 0x1812d06ff: mov rcx, r10
    rcx = v6106;

    // 0x1812d0706: mov r11, r10
    r11 = v6106;

    // 0x1812d0734: mov r12, qword ptr [rbp - 0x60]
    r12 = v2939;

    // 0x1812d073c: imul rdi, qword ptr [rbp - 0x20]
    rdi = v6018;

    // 0x1812d0755: mov r10, rbx
    r10 = v5578;

    // 0x1812d0758: xor r10, rdx
    r10 = v6197;

    // 0x1812d075f: mov rcx, r10
    rcx = v6208;

    // 0x1812d0766: mov r11, r10
    r11 = v6208;

    // 0x1812d076d: shr r11, cl
    r11 = v6223;

    // 0x1812d0792: mov r10, rcx
    r10 = v6269;

    // 0x1812d07a6: mov r8, rbx
    r8 = v5578;

    // 0x1812d07a9: xor r8, rdx
    r8 = v6289;

    // 0x1812d07b0: mov rcx, r8
    rcx = v6300;

    // 0x1812d07b7: mov r11, r8
    r11 = v6300;

    // 0x1812d07d2: mov rcx, r11
    rcx = v6340;

    // 0x1812d07e9: add r13, rdi
    r13 = v6177;

    // 0x1812d07ec: mov rdi, qword ptr [rbp - 0x18]
    rdi = v5549;

    // 0x1812d07f0: and edi, dword ptr [rbp - 0x48]
    rdi = t71;

    // 0x1812d07f7: or rbx, r15
    rbx = v5249;

    // 0x1812d0804: xor r15, rsi
    r15 = t72;

    // 0x1812d0807: imul r15, rsi
    r15 = t73;

    // 0x1812d080b: mov rcx, r15
    rcx = v6423;

    // 0x1812d080e: shr rcx, 0x3c
    rcx = t74;

    // 0x1812d0812: mov r8, r15
    r8 = v6423;

    // 0x1812d0815: shr r8, 0x20
    r8 = t75;

    // 0x1812d0819: shr r8, cl
    r8 = t76;

    // 0x1812d081c: mov r10, r12
    r10 = v6171;

    // 0x1812d081f: mov ecx, dword ptr [rbp - 0x30]
    rcx = t77;

    // 0x1812d0827: mov r11, rdi
    r11 = v6464;

    // 0x1812d082e: xor r8, r15
    r8 = t78;

    // 0x1812d0831: imul r8, rsi
    r8 = t79;

    // 0x1812d0835: xor r8, r9
    r8 = t80;

    // 0x1812d0842: and rdi, rbx
    rdi = t81;

    // 0x1812d0848: mov rbx, r12
    rbx = v6171;

    // 0x1812d0866: sub r8, r13
    r8 = t82;

    // 0x1812d0869: sub r8, r12
    r8 = v6549;

    // 0x1812d0876: mov r9, rdi
    r9 = v6504;

    // 0x1812d0879: xor r9, rdx
    r9 = t83;

    // 0x1812d087c: imul r9, rdx
    r9 = t84;

    // 0x1812d0880: mov rcx, r9
    rcx = v6576;

    // 0x1812d0883: shr rcx, 0x3c
    rcx = t85;

    // 0x1812d0887: mov rsi, r9
    rsi = v6576;

    // 0x1812d088a: shr rsi, 0x20
    rsi = t86;

    // 0x1812d088e: shr rsi, cl
    rsi = t87;

    // 0x1812d089b: add r14, r8
    r14 = t88;

    // 0x1812d089e: xor rsi, r9
    rsi = t89;

    // 0x1812d08a1: imul rsi, rdx
    rsi = t90;

    // 0x1812d08af: mov r8, rdi
    r8 = v6504;

    // 0x1812d08b2: xor r8, rdx
    r8 = t91;

    // 0x1812d08b5: imul r8, rdx
    r8 = t92;

    // 0x1812d08b9: mov rcx, r8
    rcx = v6637;

    // 0x1812d08bc: shr rcx, 0x3c
    rcx = t93;

    // 0x1812d08c0: mov r9, r8
    r9 = v6637;

    // 0x1812d08c3: shr r9, 0x20
    r9 = t94;

    // 0x1812d08c7: shr r9, cl
    r9 = t95;

    // 0x1812d08ca: xor r9, r8
    r9 = t96;

    // 0x1812d08cd: imul r9, rdx
    r9 = t97;

    // 0x1812d08d1: xor r9, rsi
    r9 = t98;

    // 0x1812d08de: xor rdx, r9
    rdx = t99;

    // 0x1812d08eb: mov r9, rdi
    r9 = v6504;

    // 0x1812d08ee: xor r9, r8
    r9 = t100;

    // 0x1812d08f1: imul r9, r8
    r9 = t101;

    // 0x1812d08f5: mov rcx, r9
    rcx = v6704;

    // 0x1812d08f8: shr rcx, 0x3c
    rcx = t102;

    // 0x1812d08fc: mov r10, r9
    r10 = v6704;

    // 0x1812d08ff: shr r10, 0x20
    r10 = t103;

    // 0x1812d0903: shr r10, cl
    r10 = t104;

    // 0x1812d0906: xor r10, r9
    r10 = t105;

    // 0x1812d0909: imul r10, r8
    r10 = t106;

    // 0x1812d090d: xor r10, rsi
    r10 = t107;

    // 0x1812d091a: xor rcx, r10
    rcx = t108;

    // 0x1812d0921: or rcx, rdx
    rcx = t109;

    // 0x1812d0924: sete dl
    rdx = t110;

    // 0x1812d0931: mov r9, rdi
    r9 = v6504;

    // 0x1812d0934: xor r9, r8
    r9 = t111;

    // 0x1812d0937: imul r9, r8
    r9 = t112;

    // 0x1812d093b: mov rcx, r9
    rcx = v6784;

    // 0x1812d093e: shr rcx, 0x3c
    rcx = t113;

    // 0x1812d0942: mov r10, r9
    r10 = v6784;

    // 0x1812d0945: shr r10, 0x20
    r10 = t114;

    // 0x1812d0949: shr r10, cl
    r10 = t115;

    // 0x1812d094c: xor r10, r9
    r10 = t116;

    // 0x1812d094f: imul r10, r8
    r10 = t117;

    // 0x1812d0953: mov r11, rbx
    r11 = v6513;

    // 0x1812d0956: and dl, r11b
    rdx = t118;

    // 0x1812d0959: xor r10, rsi
    r10 = t119;

    // 0x1812d096c: mov rcx, qword ptr [rbp - 0x10]
    rcx = v4578;

    // 0x1812d0970: mov r9, qword ptr [rbp - 8]
    r9 = v5206;

    // 0x1812d097c: sete r8b
    r8 = t120;

    // 0x1812d098a: xor rdi, rax
    rdi = t121;

    // 0x1812d098d: imul rdi, rax
    rdi = t122;

    // 0x1812d0991: mov rcx, rdi
    rcx = v6876;

    // 0x1812d0994: shr rcx, 0x3c
    rcx = t123;

    // 0x1812d0998: mov r9, rdi
    r9 = v6876;

    // 0x1812d099b: shr r9, 0x20
    r9 = t124;

    // 0x1812d099f: shr r9, cl
    r9 = t125;

    // 0x1812d09a8: xor r9, rdi
    r9 = t126;

    // 0x1812d09ab: imul r9, rax
    r9 = t127;

    // 0x1812d09af: xor r9, rsi
    r9 = t128;

    // 0x1812d09b6: mov rsi, r9
    rsi = v6925;

    // 0x1812d09b9: sub rsi, r13
    rsi = t129;

    // 0x1812d09bc: sub rsi, r12
    rsi = v6945;

    // 0x1812d09bf: sub rsi, r14
    rsi = v6953;

    // 0x1812d09cc: mov r9, r15
    r9 = v6863;

    // 0x1812d09cf: xor r9, rdi
    r9 = v6969;

    // 0x1812d09d6: mov rcx, r9
    rcx = v6980;

    // 0x1812d09dd: mov rax, r9
    rax = v6980;

    // 0x1812d09f1: add rdx, rsi
    rdx = t130;

    // 0x1812d0a05: mov r9, r15
    r9 = v6863;

    // 0x1812d0a08: xor r9, rsi
    r9 = v7030;

    // 0x1812d0a0f: mov rcx, r9
    rcx = v7041;

    // 0x1812d0a16: mov rdi, r9
    rdi = v7041;

    // 0x1812d0a5b: mov rsi, r15
    rsi = v6863;

    // 0x1812d0a5e: xor rsi, rax
    rsi = v7131;

    // 0x1812d0a65: mov rcx, rsi
    rcx = v7142;

    // 0x1812d0a6c: mov r9, rsi
    r9 = v7142;

    // 0x1812d0aac: mov r9, r15
    r9 = v6863;

    // 0x1812d0aaf: xor r9, rsi
    r9 = v7226;

    // 0x1812d0ab6: mov rcx, r9
    rcx = v7237;

    // 0x1812d0abd: mov r11, r9
    r11 = v7237;

    // 0x1812d0afc: mov r11, r15
    r11 = v6863;

    // 0x1812d0aff: xor r11, rsi
    r11 = v7314;

    // 0x1812d0b06: mov rcx, r11
    rcx = v7325;

    // 0x1812d0b0d: mov r10, r11
    r10 = v7325;

    // 0x1812d0b2b: mov rax, r10
    rax = v7372;

    // 0x1812d0b31: sub rax, r12
    rax = v7392;

    // 0x1812d0b34: sub rax, r14
    rax = v7400;

    // 0x1812d0b37: sub rax, rdx
    rax = v7408;

    // 0x1812d0b4e: add r13, r12
    r13 = v7434;

    // 0x1812d0b51: add r13, r14
    r13 = v7442;

    // 0x1812d0b54: add r13, rdx
    r13 = v7450;

    // 0x1812d0b6c: add rax, rcx
    rax = v7468;

    // 0x1812d0b76: mov rax, qword ptr [rbp - 0x78]
    rax = v3997;

    // 0x1812d0b7a: add rax, qword ptr [rbp - 0x50]
    rax = t131;

    // 0x1812d0b7e: sub rax, qword ptr [rbp - 0x38]
    rax = t132;

    // 0x1812d0b82: or r9, r8
    r9 = v6907;

    // 0x1812d0b89: mov r13, qword ptr [rbp - 0x30]
    r13 = v6532;

    // 0x1812d0b8d: mov rcx, r13
    rcx = v7546;

    // 0x1812d0b90: mov r12, qword ptr [rbp - 0x18]
    r12 = v6464;

    // 0x1812d0b94: or rcx, r12
    rcx = v7550;

    // 0x1812d0b97: or rcx, r9
    rcx = v7528;

    // 0x1812d0b9e: mov r14, qword ptr [rbp - 0xa0]
    r14 = v6269;

    // 0x1812d0ba5: or rcx, r14
    rcx = v7577;

    // 0x1812d0baf: mov r8, qword ptr [rbp - 0x20]
    r8 = v4431;

    // 0x1812d0bb3: or rcx, r8
    rcx = v7597;

    // 0x1812d0bbd: imul rax, rcx
    rax = v7520;

    // 0x1812d0bc1: add rax, qword ptr [rbp - 0x118]
    rax = t133;

    // 0x1812d0bd4: mov rcx, rdx
    rcx = v7640;

    // 0x1812d0bd7: or rcx, rax
    rcx = v7642;

    // 0x1812d0bdd: add rcx, rdx
    rcx = v7653;

    // 0x1812d0be7: lea rsi, [rdx + rax]
    rsi = v7642;

    // 0x1812d0c0b: or rcx, rdi
    rcx = v7712;

    // 0x1812d0c0e: mov r10, qword ptr [rbp - 0x70]
    r10 = v4063;

    // 0x1812d0c15: mov rsi, rdx
    rsi = v7737;

    // 0x1812d0c18: or rsi, rax
    rsi = v7642;

    // 0x1812d0c1b: add rax, rdx
    rax = v7642;

    // 0x1812d0c21: lea rdi, [rdx + rsi]
    rdi = v7756;

    // 0x1812d0c42: or rdi, rsi
    rdi = v7807;

    // 0x1812d0c45: sub rdi, rcx
    rdi = v7821;

    // 0x1812d0c51: mov rsi, qword ptr [rbp - 0x58]
    rsi = v2807;

    // 0x1812d0c55: sub rsi, r11
    rsi = v7842;

    // 0x1812d0c58: mov rbx, rsi
    rbx = v7844;

    // 0x1812d0c5b: imul rbx, r8
    rbx = v7852;

    // 0x1812d0c5f: lea rdx, [rdi + rbx]
    rdx = v7854;

    // 0x1812d0c63: neg rdx
    rdx = t134;

    // 0x1812d0c6a: sub rsi, rbx
    rsi = t135;

    // 0x1812d0c6d: sub rsi, rdx
    rsi = v7872;

    // 0x1812d0c70: mov rax, qword ptr [rbp - 0xb0]
    rax = v3035;

    // 0x1812d0c77: sub rax, r11
    rax = v7888;

    // 0x1812d0c7a: sub rax, rbx
    rax = t136;

    // 0x1812d0c7d: add rbx, rcx
    rbx = v7854;

    // 0x1812d0c80: add rbx, rdi
    rbx = v7906;

    // 0x1812d0c83: mov rcx, rsi
    rcx = v7880;

    // 0x1812d0c86: mov r9, r13
    r9 = v7546;

    // 0x1812d0c8d: sub rax, rcx
    rax = v7898;

    // 0x1812d0c90: sub rax, rdx
    rax = v7930;

    // 0x1812d0c93: add rbx, rdx
    rbx = v7914;

    // 0x1812d0c96: sub rsi, rcx
    rsi = v7880;

    // 0x1812d0c99: add rbx, rcx
    rbx = v7946;

    // 0x1812d0ca0: sub rsi, rax
    rsi = v7954;

    // 0x1812d0ca3: add rbx, rax
    rbx = v7962;

    // 0x1812d0ca6: mov r13, qword ptr [rbp - 8]
    r13 = v7528;

    // 0x1812d0cb8: mov rdi, r10
    rdi = v7735;

    // 0x1812d0cbb: xor rdi, rdx
    rdi = v7996;

    // 0x1812d0cc2: mov rcx, rdi
    rcx = v8007;

    // 0x1812d0cc9: mov rax, rdi
    rax = v8007;

    // 0x1812d0cd3: add rbx, rsi
    rbx = v7982;

    // 0x1812d0ceb: xor r10, rdx
    r10 = v8066;

    // 0x1812d0cf2: mov rcx, r10
    rcx = v8075;

    // 0x1812d0cf9: mov r11, r10
    r11 = v8075;

    // 0x1812d0d27: mov rsi, qword ptr [rbp - 0x38]
    rsi = v3009;

    // 0x1812d0d2b: mov rax, rsi
    rax = v8141;

    // 0x1812d0d42: mov rdi, rsi
    rdi = v8141;

    // 0x1812d0d59: mov rcx, qword ptr [rbp - 0x130]
    rcx = v4310;

    // 0x1812d0d60: or rcx, qword ptr [rbp - 0x138]
    rcx = v4223;

    // 0x1812d0d67: mov rax, qword ptr [rbp - 0x80]
    rax = v4414;

    // 0x1812d0d6b: or rax, r14
    rax = v7577;

    // 0x1812d0d6e: mov rbx, r14
    rbx = v7577;

    // 0x1812d0d71: or rax, rcx
    rax = v8211;

    // 0x1812d0d78: mov r10, qword ptr [rbp - 0xc8]
    r10 = v3048;

    // 0x1812d0d7f: xor r10, qword ptr [rbp - 0x40]
    r10 = t137;

    // 0x1812d0d83: mov rdi, r10
    rdi = v8249;

    // 0x1812d0d86: sub rdi, rdx
    rdi = t138;

    // 0x1812d0d8d: add rdi, rdx
    rdi = v8202;

    // 0x1812d0d9a: mov r14, qword ptr [rbp - 0x28]
    r14 = v2846;

    // 0x1812d0da1: mov rdx, rsi
    rdx = v8141;

    // 0x1812d0daa: mov rcx, qword ptr [rbp - 0x88]
    rcx = v2833;

    // 0x1812d0db1: sub rcx, rdi
    rcx = t139;

    // 0x1812d0db4: mov rax, rcx
    rax = v8309;

    // 0x1812d0dbb: sub rdx, rax
    rdx = v8299;

    // 0x1812d0dcb: add rdi, rax
    rdi = v8270;

    // 0x1812d0dce: sub rcx, rax
    rcx = v8309;

    // 0x1812d0dd5: add rdi, r11
    rdi = v8341;

    // 0x1812d0dd8: sub rcx, r11
    rcx = v8349;

    // 0x1812d0ddf: add rcx, rdi
    rcx = v8361;

    // 0x1812d0de9: mov rax, qword ptr [rbp - 0x120]
    rax = v4761;

    // 0x1812d0dfb: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v4832;

    // 0x1812d0e0b: or rdi, rax
    rdi = v8410;

    // 0x1812d0e12: add rcx, qword ptr [rbp - 0x128]
    rcx = v4782;

    // 0x1812d0e1c: imul rcx, qword ptr [rbp - 0x68]
    rcx = v8466;

    // 0x1812d0e31: sub rsi, rdi
    rsi = v8141;

    // 0x1812d0e37: mov r13, qword ptr [rbp - 0xb0]
    r13 = v3035;

    // 0x1812d0e3e: sub r13, rdi
    r13 = v8511;

    // 0x1812d0e41: mov r8, qword ptr [rbp - 0x20]
    r8 = v4431;

    // 0x1812d0e45: imul r13, r8
    r13 = v8513;

    // 0x1812d0e49: add rcx, r13
    rcx = t140;

    // 0x1812d0e4c: neg rcx
    rcx = t141;

    // 0x1812d0e53: mov rdx, qword ptr [rbp - 0x148]
    rdx = v2970;

    // 0x1812d0e5a: sub rdx, rdi
    rdx = v8547;

    // 0x1812d0e5d: sub rdx, r13
    rdx = t142;

    // 0x1812d0e60: sub rdx, rcx
    rdx = v8557;

    // 0x1812d0e63: mov rax, rdx
    rax = v8565;

    // 0x1812d0e66: mov r11, rdx
    r11 = v8565;

    // 0x1812d0e6d: mov r12, r9
    r12 = v7924;

    // 0x1812d0e70: sub rsi, r13
    rsi = t143;

    // 0x1812d0e73: sub rsi, rcx
    rsi = v8583;

    // 0x1812d0e76: sub rsi, rax
    rsi = v8591;

    // 0x1812d0e83: add rdx, rsi
    rdx = t144;

    // 0x1812d0e86: add r13, rdi
    r13 = v8523;

    // 0x1812d0e89: add r13, rcx
    r13 = v8617;

    // 0x1812d0e8c: sub r11, rax
    r11 = v8575;

    // 0x1812d0e8f: add r13, rax
    r13 = v8625;

    // 0x1812d0e92: mov r9, qword ptr [rbp - 0x18]
    r9 = v6464;

    // 0x1812d0e9a: sub r11, rdx
    r11 = v8633;

    // 0x1812d0e9d: add r13, rdx
    r13 = v8641;

    // 0x1812d0ea0: mov r14, qword ptr [rbp - 8]
    r14 = v7528;

    // 0x1812d0ea8: add r13, r11
    r13 = v8663;

    // 0x1812d0eab: mov rax, qword ptr [rbp - 0x40]
    rax = v2983;

    // 0x1812d0eaf: sub rax, r10
    rax = t145;

    // 0x1812d0eb2: imul rax, qword ptr [rbp - 0xe0]
    rax = v8687;

    // 0x1812d0eba: add rax, r10
    rax = t146;

    // 0x1812d0ec1: mov r10, qword ptr [rbp - 0xc0]
    r10 = v2996;

    // 0x1812d0ec8: mov r11, qword ptr [rbp - 0x140]
    r11 = v3451;

    // 0x1812d0ecf: sub r10, r11
    r10 = v8718;

    // 0x1812d0ed2: mov rax, qword ptr [rbp - 0x28]
    rax = v2846;

    // 0x1812d0eda: mov rdx, r15
    rdx = v6863;

    // 0x1812d0ee2: mov rsi, qword ptr [rbp - 0x70]
    rsi = v4063;

    // 0x1812d0ee6: mov rdi, rsi
    rdi = v8758;

    // 0x1812d0ef4: sub rdi, rdx
    rdi = v8762;

    // 0x1812d0efc: add rdx, rdi
    rdx = v8781;

    // 0x1812d0eff: sub rsi, rdx
    rsi = v8758;

    // 0x1812d0f06: add rdi, rsi
    rdi = v8801;

    // 0x1812d0f10: mov rcx, qword ptr [rbp - 0x180]
    rcx = v3022;

    // 0x1812d0f17: sub rcx, rdx
    rcx = v8825;

    // 0x1812d0f1a: sub rcx, rsi
    rcx = v8827;

    // 0x1812d0f1d: sub rcx, rdi
    rcx = v8835;

    // 0x1812d0f20: mov rax, rcx
    rax = v8843;

    // 0x1812d0f27: sub r15, rdx
    r15 = v6863;

    // 0x1812d0f2a: sub r15, rsi
    r15 = v8857;

    // 0x1812d0f2d: sub r15, rdi
    r15 = v8865;

    // 0x1812d0f30: sub r15, rax
    r15 = v8873;

    // 0x1812d0f37: sub rcx, rax
    rcx = v8843;

    // 0x1812d0f3a: sub rcx, r15
    rcx = v8893;

    // 0x1812d0f41: add rsi, rdx
    rsi = v8785;

    // 0x1812d0f44: mov rdx, rsi
    rdx = v8913;

    // 0x1812d0f47: add rdx, rdi
    rdx = v8821;

    // 0x1812d0f4a: add rdx, rax
    rdx = v8853;

    // 0x1812d0f4d: add rdx, r15
    rdx = v8889;

    // 0x1812d0f50: add rdx, rcx
    rdx = v8909;

    // 0x1812d0f53: mov r9, rdx
    r9 = v8947;

    // 0x1812d0f60: mov rax, qword ptr [rbp - 0xc8]
    rax = v3048;

    // 0x1812d0f70: add rdx, rax
    rdx = v8959;

    // 0x1812d0f73: mov r8, r11
    r8 = v8720;

    // 0x1812d0f76: add r10, r11
    r10 = v8720;

    // 0x1812d0f79: mov rcx, qword ptr [rbp - 0x158]
    rcx = v3113;

    // 0x1812d0f80: mov rax, rcx
    rax = v8987;

    // 0x1812d0f93: sub r8, rcx
    r8 = v8977;

    // 0x1812d0fa0: mov r12, qword ptr [rbp - 0x150]
    r12 = v3384;

    // 0x1812d0fba: mov rax, rcx
    rax = v8987;

    // 0x1812d0fbd: mov rsi, rcx
    rsi = v8987;

    // 0x1812d0fc4: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v3575;

    // 0x1812d0fe5: or r12, r8
    r12 = v9016;

    // 0x1812d0ff2: mov r11, r12
    r11 = v9133;

    // 0x1812d0ff5: xor r11, rax
    r11 = v9140;

    // 0x1812d0ffc: mov rcx, r11
    rcx = v9151;

    // 0x1812d1003: mov r8, r11
    r8 = v9151;

    // 0x1812d101a: mov r15, r12
    r15 = v9133;

    // 0x1812d101d: xor r15, r11
    r15 = v9187;

    // 0x1812d1024: mov rcx, r15
    rcx = v9198;

    // 0x1812d102b: mov r14, r15
    r14 = v9198;

    // 0x1812d104d: mov r11, r12
    r11 = v9133;

    // 0x1812d1050: xor r11, rax
    r11 = v9249;

    // 0x1812d1057: mov rcx, r11
    rcx = v9260;

    // 0x1812d105e: mov r15, r11
    r15 = v9260;

    // 0x1812d108c: or rax, rcx
    rax = v9291;

    // 0x1812d1099: mov r15, r12
    r15 = v9133;

    // 0x1812d109c: xor r15, r8
    r15 = v9332;

    // 0x1812d10a3: mov rcx, r15
    rcx = v9343;

    // 0x1812d10aa: mov r11, r15
    r11 = v9343;

    // 0x1812d10cb: or rcx, rax
    rcx = v9325;

    // 0x1812d10ce: mov r12, qword ptr [rbp - 0x188]
    r12 = v2673;

    // 0x1812d10d5: mov r14, qword ptr [rbp - 0xf8]
    r14 = v7491;

    // 0x1812d10e0: mov rax, qword ptr [rbp - 0x78]
    rax = v7621;

    // 0x1812d10e9: mov rax, qword ptr [rbp - 0x58]
    rax = v8036;

    // 0x1812d10f2: mov rax, qword ptr [rbp - 0x88]
    rax = v8381;

    // 0x1812d1106: mov rax, qword ptr [rbp - 0x40]
    rax = v8699;

    // 0x1812d112c: setne al
    rax = t147;

    // 0x1812d112f: and al, bl
    rax = t147;

    // 0x1812d1131: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v3575;

    // 0x1812d1142: mov rax, rsi
    rax = v9067;

    // 0x1812d114e: or rcx, rax
    rcx = v9567;

    // 0x1812d1159: mov rdx, qword ptr [rbp - 0x190]
    rdx = v3061;

    // 0x1812d1160: sub rdx, rcx
    rdx = t148;

    // 0x1812d1167: sub rdx, rsi
    rdx = v9590;

    // 0x1812d116a: mov rcx, qword ptr [rbp - 0x50]
    rcx = v7559;

    // 0x1812d1172: add rdx, rax
    rdx = v9598;

    // 0x1812d117d: mov rax, qword ptr [rbp - 0xa8]
    rax = v3074;

    // 0x1812d1184: sub rax, qword ptr [rbp - 0xd0]
    rax = v9633;

    // 0x1812d118b: sub rax, qword ptr [rbp - 0x170]
    rax = v9635;

    // 0x1812d1196: add rax, qword ptr [rbp - 0x178]
    rax = v3954;

    // 0x1812d11bd: mov r11, qword ptr [rbp - 0x198]
    r11 = v3087;

    // 0x1812d11c4: mov rax, r11
    rax = v9699;

    // 0x1812d11e6: mov r8, qword ptr [rbp - 0x1a0]
    r8 = v3100;

    // 0x1812d11f5: add rdi, rdx
    rdi = v9716;

    // 0x1812d11f8: add rdi, rsi
    rdi = v9709;

    // 0x1812d11fb: add rax, r11
    rax = v9699;

    // 0x1812d121b: mov rcx, qword ptr [rbp - 0x110]
    rcx = v6340;

    // 0x1812d1225: mov r8, qword ptr [rbp - 0x30]
    r8 = v6532;

    // 0x1812d122d: add rax, rcx
    rax = v9786;

    // 0x1812d1230: mov rdx, qword ptr [rbp - 0x48]
    rdx = v6925;

    // 0x1812d1234: sub rdx, rax
    rdx = t149;

    // 0x1812d1241: add rcx, rdx
    rcx = t150;

    // 0x1812d1244: mov r9, qword ptr [rbp - 0x100]
    r9 = v6907;

    // 0x1812d124f: mov rdx, qword ptr [rbp - 0x108]
    rdx = v7372;

    // 0x1812d1259: sub rdx, rcx
    rdx = v9838;

    // 0x1812d125c: mov rsi, rdx
    rsi = v9846;

    // 0x1812d1273: add rax, rcx
    rax = v9866;

    // 0x1812d1283: mov r10, qword ptr [rbp - 0x10]
    r10 = v7354;

    // 0x1812d128b: add rcx, rdx
    rcx = v9884;

    // 0x1812d12a0: mov rax, qword ptr [rbp - 0x20]
    rax = v4431;

    // 0x1812d12a4: imul rcx, rax
    rcx = v9917;

    // 0x1812d12b9: imul rdx, rax
    rdx = v9933;

    // 0x1812d12d2: sub rdx, rax
    rdx = v9935;

    // 0x1812d12e7: sub rdx, rdi
    rdx = v9953;

    // 0x1812d12fc: sub rdx, r8
    rdx = v9969;

    // 0x1812d1306: sub rdx, rsi
    rdx = v9991;

    // 0x1812d131a: add rax, rcx
    rax = v9925;

    // 0x1812d131d: add rax, rdi
    rax = v10033;

    // 0x1812d1320: add rax, r8
    rax = v10041;

    // 0x1812d1323: add rax, rsi
    rax = v10049;

    // 0x1812d1326: add rax, r9
    rax = v10057;

    // 0x1812d1340: pop rbp
    rbp = v2057;

    // 0x18039bb1e: mov rsp, r12
    rsp = v9406;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v9421;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v9434;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v9447;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v8677;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v9471;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v8979;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v8955;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v2247;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v8969;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v9614;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v2053;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v9655;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x18006d77f: mov rsi, rcx
    rsi = v10131;

    // 0x18006d796: mov r8, rdx
    r8 = v10133;

    // 0x18006d799: imul r8, rax
    r8 = t151;

    // 0x18006d79d: mov r15, r8
    r15 = v10295;

    // 0x18006d7a0: shr r15, 0x20
    r15 = t152;

    // 0x18006d7a4: mov rcx, r8
    rcx = v10295;

    // 0x18006d7a7: shr rcx, 0x3c
    rcx = t153;

    // 0x18006d7ab: shr r15, cl
    r15 = t154;

    // 0x18006d7ae: xor r15, r8
    r15 = t155;

    // 0x18006d7b1: imul r15, rax
    r15 = t156;

    // 0x18006d7b5: xor r15, rdx
    r15 = t157;

    // 0x18006d7d3: imul rax, r15
    rax = t158;

    // 0x18006d7e1: xor rdi, rdx
    rdi = t159;

    // 0x18006d7e4: xor rdi, rax
    rdi = t160;

    // 0x18006d7f1: imul rax, r15
    rax = t161;

    // 0x18006d7ff: xor rbx, rax
    rbx = t162;

    // 0x18006d83f: and r8d, 0x1ff
    r8 = 0x0;

    // 0x18006d846: shr r9, 9
    r9 = 0x0;

    // 0x18006d84a: imul r15, r14
    r15 = t163;

    // 0x18006d855: sub rax, r15
    rax = t164;

    // 0x18006d858: mov rcx, rdi
    rcx = v10374;

    // 0x18006d85b: mov rdx, rbx
    rdx = v10389;

    // 0x18006d862: pop rbx
    rbx = v10151;

    // 0x18006d863: pop rdi
    rdi = v10117;

    // 0x18006d864: pop rsi
    rsi = v10159;

    // 0x18006d865: pop r12
    r12 = v10153;

    // 0x18006d867: pop r13
    r13 = v10163;

    // 0x18006d869: pop r14
    r14 = v10143;

    // 0x18006d86b: pop r15
    r15 = v10139;
    rsp = 0x7fff001feff8;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t165;
    *(uint8_t*)0x7fff001fee4e = t166;
    *(uint8_t*)0x7fff001fee4d = t167;
    *(uint8_t*)0x7fff001fee4c = t168;
    *(uint8_t*)0x7fff001fee4b = t169;
    *(uint8_t*)0x7fff001fee4a = t170;
    *(uint8_t*)0x7fff001fee49 = t171;
    *(uint64_t*)0x7fff001fee48 = v2059;

    // 0x18039013e: mov qword ptr [rsp + 0x20], rax
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x0;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x0;
    *(uint64_t*)0x7fff001fee50 = v2109;

    // 0x180390144: movups xmmword ptr [rsp + 0x20], xmm2
    *(uint8_t*)0x7fff001fee67 = 0x0;
    *(uint8_t*)0x7fff001fee66 = 0x0;
    *(uint8_t*)0x7fff001fee65 = 0x0;
    *(uint8_t*)0x7fff001fee64 = 0x0;
    *(uint8_t*)0x7fff001fee63 = 0x0;
    *(uint8_t*)0x7fff001fee62 = 0x0;
    *(uint8_t*)0x7fff001fee61 = 0x0;
    *(uint8_t*)0x7fff001fee60 = 0x0;
    *(uint8_t*)0x7fff001fee5f = 0x0;
    *(uint8_t*)0x7fff001fee5e = 0x0;
    *(uint8_t*)0x7fff001fee5d = 0x0;
    *(uint8_t*)0x7fff001fee5c = 0x0;
    *(uint8_t*)0x7fff001fee5b = 0x0;
    *(uint8_t*)0x7fff001fee5a = 0x0;
    *(uint8_t*)0x7fff001fee59 = 0x0;
    *(uint128_t*)0x7fff001fee58 = 0x0;

    // 0x180390149: movups xmmword ptr [rsp + 0x30], xmm3
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x0;
    *(uint8_t*)0x7fff001fee74 = 0x0;
    *(uint8_t*)0x7fff001fee73 = 0x0;
    *(uint8_t*)0x7fff001fee72 = 0x0;
    *(uint8_t*)0x7fff001fee71 = 0x0;
    *(uint8_t*)0x7fff001fee70 = 0x0;
    *(uint8_t*)0x7fff001fee6f = 0x0;
    *(uint8_t*)0x7fff001fee6e = 0x0;
    *(uint8_t*)0x7fff001fee6d = 0x0;
    *(uint8_t*)0x7fff001fee6c = 0x0;
    *(uint8_t*)0x7fff001fee6b = 0x0;
    *(uint8_t*)0x7fff001fee6a = 0x0;
    *(uint8_t*)0x7fff001fee69 = 0x0;
    *(uint128_t*)0x7fff001fee68 = 0x0;

    // 0x18039014e: mov qword ptr [rsp + 0x40], r8
    *(uint8_t*)0x7fff001fee7f = t172;
    *(uint8_t*)0x7fff001fee7e = t173;
    *(uint8_t*)0x7fff001fee7d = t174;
    *(uint8_t*)0x7fff001fee7c = t175;
    *(uint8_t*)0x7fff001fee7b = t176;
    *(uint8_t*)0x7fff001fee7a = t177;
    *(uint8_t*)0x7fff001fee79 = t178;
    *(uint64_t*)0x7fff001fee78 = v2050;

    // 0x180390153: movups xmmword ptr [rsp + 0x48], xmm11
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x0;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x0;
    *(uint8_t*)0x7fff001fee88 = 0x0;
    *(uint8_t*)0x7fff001fee87 = 0x0;
    *(uint8_t*)0x7fff001fee86 = 0x0;
    *(uint8_t*)0x7fff001fee85 = 0x0;
    *(uint8_t*)0x7fff001fee84 = 0x0;
    *(uint8_t*)0x7fff001fee83 = 0x0;
    *(uint8_t*)0x7fff001fee82 = 0x0;
    *(uint8_t*)0x7fff001fee81 = 0x0;
    *(uint128_t*)0x7fff001fee80 = 0x0;

    // 0x180390247: push rax
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t179;
    *(uint8_t*)0x7fff001fee26 = t180;
    *(uint8_t*)0x7fff001fee25 = t181;
    *(uint8_t*)0x7fff001fee24 = t182;
    *(uint8_t*)0x7fff001fee23 = t183;
    *(uint8_t*)0x7fff001fee22 = t184;
    *(uint8_t*)0x7fff001fee21 = t185;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x180390259: mov qword ptr [rsp + 0x70], rbx
    *(uint8_t*)0x7fff001fee97 = 0x0;
    *(uint8_t*)0x7fff001fee96 = 0x0;
    *(uint8_t*)0x7fff001fee95 = 0x0;
    *(uint8_t*)0x7fff001fee94 = 0x1;
    *(uint8_t*)0x7fff001fee93 = 0x7f;
    *(uint8_t*)0x7fff001fee92 = 0xff;
    *(uint8_t*)0x7fff001fee91 = 0xb6;
    *(uint64_t*)0x7fff001fee90 = v2234;

    // 0x18039015e: movups xmmword ptr [rsp + 0x60], xmm8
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

    // 0x180390164: movups xmmword ptr [rsp + 0x70], xmm7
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

    // 0x180390169: mov qword ptr [rsp + 0x80], rcx
    *(uint8_t*)0x7fff001feebf = t186;
    *(uint8_t*)0x7fff001feebe = t187;
    *(uint8_t*)0x7fff001feebd = t188;
    *(uint8_t*)0x7fff001feebc = t189;
    *(uint8_t*)0x7fff001feebb = t190;
    *(uint8_t*)0x7fff001feeba = t191;
    *(uint8_t*)0x7fff001feeb9 = t192;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t193;
    *(uint8_t*)0x7fff001feec6 = t194;
    *(uint8_t*)0x7fff001feec5 = t195;
    *(uint8_t*)0x7fff001feec4 = t196;
    *(uint8_t*)0x7fff001feec3 = t197;
    *(uint8_t*)0x7fff001feec2 = t198;
    *(uint8_t*)0x7fff001feec1 = t199;
    *(uint64_t*)0x7fff001feec0 = v2049;

    // 0x180390179: mov qword ptr [rsp + 0x90], r11
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint64_t*)0x7fff001feec8 = 0x0;

    // 0x180390181: movups xmmword ptr [rsp + 0x98], xmm10
    *(uint8_t*)0x7fff001feedf = 0x0;
    *(uint8_t*)0x7fff001feede = 0x0;
    *(uint8_t*)0x7fff001feedd = 0x0;
    *(uint8_t*)0x7fff001feedc = 0x0;
    *(uint8_t*)0x7fff001feedb = 0x0;
    *(uint8_t*)0x7fff001feeda = 0x0;
    *(uint8_t*)0x7fff001feed9 = 0x0;
    *(uint8_t*)0x7fff001feed8 = 0x0;
    *(uint8_t*)0x7fff001feed7 = 0x0;
    *(uint8_t*)0x7fff001feed6 = 0x0;
    *(uint8_t*)0x7fff001feed5 = 0x0;
    *(uint8_t*)0x7fff001feed4 = 0x0;
    *(uint8_t*)0x7fff001feed3 = 0x0;
    *(uint8_t*)0x7fff001feed2 = 0x0;
    *(uint8_t*)0x7fff001feed1 = 0x0;
    *(uint128_t*)0x7fff001feed0 = 0x0;

    // 0x18039018a: mov qword ptr [rsp + 0xa8], r15
    *(uint8_t*)0x7fff001feee7 = t200;
    *(uint8_t*)0x7fff001feee6 = t201;
    *(uint8_t*)0x7fff001feee5 = t202;
    *(uint8_t*)0x7fff001feee4 = t203;
    *(uint8_t*)0x7fff001feee3 = t204;
    *(uint8_t*)0x7fff001feee2 = t205;
    *(uint8_t*)0x7fff001feee1 = t206;
    *(uint64_t*)0x7fff001feee0 = v2055;

    // 0x180390192: movups xmmword ptr [rsp + 0xb0], xmm13
    *(uint8_t*)0x7fff001feef7 = 0x0;
    *(uint8_t*)0x7fff001feef6 = 0x0;
    *(uint8_t*)0x7fff001feef5 = 0x0;
    *(uint8_t*)0x7fff001feef4 = 0x0;
    *(uint8_t*)0x7fff001feef3 = 0x0;
    *(uint8_t*)0x7fff001feef2 = 0x0;
    *(uint8_t*)0x7fff001feef1 = 0x0;
    *(uint8_t*)0x7fff001feef0 = 0x0;
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x0;
    *(uint8_t*)0x7fff001feeec = 0x0;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x0;
    *(uint8_t*)0x7fff001feee9 = 0x0;
    *(uint128_t*)0x7fff001feee8 = 0x0;

    // 0x18039019b: mov qword ptr [rsp + 0xc0], r14
    *(uint8_t*)0x7fff001feeff = t207;
    *(uint8_t*)0x7fff001feefe = t208;
    *(uint8_t*)0x7fff001feefd = t209;
    *(uint8_t*)0x7fff001feefc = t210;
    *(uint8_t*)0x7fff001feefb = t211;
    *(uint8_t*)0x7fff001feefa = t212;
    *(uint8_t*)0x7fff001feef9 = t213;
    *(uint64_t*)0x7fff001feef8 = v2054;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v2250;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x7f;
    *(uint8_t*)0x7fff001fef04 = 0xff;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x1f;
    *(uint8_t*)0x7fff001fef01 = 0xf0;
    *(uint64_t*)0x7fff001fef00 = v2398;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t214;
    *(uint8_t*)0x7fff001fef0e = t215;
    *(uint8_t*)0x7fff001fef0d = t216;
    *(uint8_t*)0x7fff001fef0c = t217;
    *(uint8_t*)0x7fff001fef0b = t218;
    *(uint8_t*)0x7fff001fef0a = t219;
    *(uint8_t*)0x7fff001fef09 = t220;
    *(uint64_t*)0x7fff001fef08 = v2051;

    // 0x1803901bd: movups xmmword ptr [rsp + 0xd8], xmm14
    *(uint8_t*)0x7fff001fef1f = 0x0;
    *(uint8_t*)0x7fff001fef1e = 0x0;
    *(uint8_t*)0x7fff001fef1d = 0x0;
    *(uint8_t*)0x7fff001fef1c = 0x0;
    *(uint8_t*)0x7fff001fef1b = 0x0;
    *(uint8_t*)0x7fff001fef1a = 0x0;
    *(uint8_t*)0x7fff001fef19 = 0x0;
    *(uint8_t*)0x7fff001fef18 = 0x0;
    *(uint8_t*)0x7fff001fef17 = 0x0;
    *(uint8_t*)0x7fff001fef16 = 0x0;
    *(uint8_t*)0x7fff001fef15 = 0x0;
    *(uint8_t*)0x7fff001fef14 = 0x0;
    *(uint8_t*)0x7fff001fef13 = 0x0;
    *(uint8_t*)0x7fff001fef12 = 0x0;
    *(uint8_t*)0x7fff001fef11 = 0x0;
    *(uint128_t*)0x7fff001fef10 = 0x0;

    // 0x1803901c6: movups xmmword ptr [rsp + 0xe8], xmm4
    *(uint8_t*)0x7fff001fef2f = 0x0;
    *(uint8_t*)0x7fff001fef2e = 0x0;
    *(uint8_t*)0x7fff001fef2d = 0x0;
    *(uint8_t*)0x7fff001fef2c = 0x0;
    *(uint8_t*)0x7fff001fef2b = 0x0;
    *(uint8_t*)0x7fff001fef2a = 0x0;
    *(uint8_t*)0x7fff001fef29 = 0x0;
    *(uint8_t*)0x7fff001fef28 = 0x0;
    *(uint8_t*)0x7fff001fef27 = 0x0;
    *(uint8_t*)0x7fff001fef26 = 0x0;
    *(uint8_t*)0x7fff001fef25 = 0x0;
    *(uint8_t*)0x7fff001fef24 = 0x0;
    *(uint8_t*)0x7fff001fef23 = 0x0;
    *(uint8_t*)0x7fff001fef22 = 0x0;
    *(uint8_t*)0x7fff001fef21 = 0x0;
    *(uint128_t*)0x7fff001fef20 = 0x0;

    // 0x1803901ce: mov qword ptr [rsp + 0xf8], rbx
    *(uint8_t*)0x7fff001fef37 = t221;
    *(uint8_t*)0x7fff001fef36 = t222;
    *(uint8_t*)0x7fff001fef35 = t223;
    *(uint8_t*)0x7fff001fef34 = t224;
    *(uint8_t*)0x7fff001fef33 = t225;
    *(uint8_t*)0x7fff001fef32 = t226;
    *(uint8_t*)0x7fff001fef31 = t227;
    *(uint64_t*)0x7fff001fef30 = v2247;

    // 0x1803901de: movups xmmword ptr [rsp + 0x108], xmm15
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint8_t*)0x7fff001fef48 = 0x0;
    *(uint8_t*)0x7fff001fef47 = 0x0;
    *(uint8_t*)0x7fff001fef46 = 0x0;
    *(uint8_t*)0x7fff001fef45 = 0x0;
    *(uint8_t*)0x7fff001fef44 = 0x0;
    *(uint8_t*)0x7fff001fef43 = 0x0;
    *(uint8_t*)0x7fff001fef42 = 0x0;
    *(uint8_t*)0x7fff001fef41 = 0x0;
    *(uint128_t*)0x7fff001fef40 = 0x0;

    // 0x1803901e7: movups xmmword ptr [rsp + 0x118], xmm5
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

    // 0x1803901ef: mov qword ptr [rsp + 0x128], rsi
    *(uint8_t*)0x7fff001fef67 = t228;
    *(uint8_t*)0x7fff001fef66 = t229;
    *(uint8_t*)0x7fff001fef65 = t230;
    *(uint8_t*)0x7fff001fef64 = t231;
    *(uint8_t*)0x7fff001fef63 = t232;
    *(uint8_t*)0x7fff001fef62 = t233;
    *(uint8_t*)0x7fff001fef61 = t234;
    *(uint64_t*)0x7fff001fef60 = v2058;

    // 0x1803901f7: movups xmmword ptr [rsp + 0x130], xmm9
    *(uint8_t*)0x7fff001fef77 = 0x0;
    *(uint8_t*)0x7fff001fef76 = 0x0;
    *(uint8_t*)0x7fff001fef75 = 0x0;
    *(uint8_t*)0x7fff001fef74 = 0x0;
    *(uint8_t*)0x7fff001fef73 = 0x0;
    *(uint8_t*)0x7fff001fef72 = 0x0;
    *(uint8_t*)0x7fff001fef71 = 0x0;
    *(uint8_t*)0x7fff001fef70 = 0x0;
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint128_t*)0x7fff001fef68 = 0x0;

    // 0x180390200: mov qword ptr [rsp + 0x140], r13
    *(uint8_t*)0x7fff001fef7f = t235;
    *(uint8_t*)0x7fff001fef7e = t236;
    *(uint8_t*)0x7fff001fef7d = t237;
    *(uint8_t*)0x7fff001fef7c = t238;
    *(uint8_t*)0x7fff001fef7b = t239;
    *(uint8_t*)0x7fff001fef7a = t240;
    *(uint8_t*)0x7fff001fef79 = t241;
    *(uint64_t*)0x7fff001fef78 = v2053;

    // 0x180390208: movups xmmword ptr [rsp + 0x148], xmm1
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

    // 0x180390210: movups xmmword ptr [rsp + 0x158], xmm6
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint8_t*)0x7fff001fef98 = 0x0;
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint128_t*)0x7fff001fef90 = 0x0;

    // 0x180390218: movups xmmword ptr [rsp + 0x168], xmm12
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

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t242;
    *(uint8_t*)0x7fff001fefbe = t243;
    *(uint8_t*)0x7fff001fefbd = t244;
    *(uint8_t*)0x7fff001fefbc = t245;
    *(uint8_t*)0x7fff001fefbb = t246;
    *(uint8_t*)0x7fff001fefba = t247;
    *(uint8_t*)0x7fff001fefb9 = t248;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803a60a8: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x181735dfc: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x181735e0d: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1812cfcdf: push rbp
    *(uint8_t*)0x7fff001fee37 = t242;
    *(uint8_t*)0x7fff001fee36 = t243;
    *(uint8_t*)0x7fff001fee35 = t244;
    *(uint8_t*)0x7fff001fee34 = t245;
    *(uint8_t*)0x7fff001fee33 = t246;
    *(uint8_t*)0x7fff001fee32 = t247;
    *(uint8_t*)0x7fff001fee31 = t248;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1812cfcee: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = 0x8e;
    *(uint8_t*)0x7fff001fed5e = 0x17;
    *(uint8_t*)0x7fff001fed5d = 0xaf;
    *(uint8_t*)0x7fff001fed5c = 0xd;
    *(uint8_t*)0x7fff001fed5b = 0xcd;
    *(uint8_t*)0x7fff001fed5a = 0x38;
    *(uint8_t*)0x7fff001fed59 = 0x63;
    *(uint64_t*)0x7fff001fed58 = v2792;

    // 0x1812cfcff: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t249;
    *(uint8_t*)0x7fff001fedde = t250;
    *(uint8_t*)0x7fff001feddd = t251;
    *(uint8_t*)0x7fff001feddc = t252;
    *(uint8_t*)0x7fff001feddb = t253;
    *(uint8_t*)0x7fff001fedda = t254;
    *(uint8_t*)0x7fff001fedd9 = t255;
    *(uint64_t*)0x7fff001fedd8 = v2807;

    // 0x1812cfd08: mov qword ptr [rbp - 0x1a8], rax
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x0;
    *(uint8_t*)0x7fff001fec8c = 0x1;
    *(uint8_t*)0x7fff001fec8b = 0x7f;
    *(uint8_t*)0x7fff001fec8a = 0xff;
    *(uint8_t*)0x7fff001fec89 = 0xb6;
    *(uint64_t*)0x7fff001fec88 = v2820;

    // 0x1812cfd14: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = t256;
    *(uint8_t*)0x7fff001fedae = t257;
    *(uint8_t*)0x7fff001fedad = t258;
    *(uint8_t*)0x7fff001fedac = t259;
    *(uint8_t*)0x7fff001fedab = t260;
    *(uint8_t*)0x7fff001fedaa = t261;
    *(uint8_t*)0x7fff001feda9 = t262;
    *(uint64_t*)0x7fff001feda8 = v2833;

    // 0x1812cfd23: mov qword ptr [rbp - 0x28], rdi
    *(uint8_t*)0x7fff001fee0f = 0x71;
    *(uint8_t*)0x7fff001fee0e = 0x45;
    *(uint8_t*)0x7fff001fee0d = 0x60;
    *(uint8_t*)0x7fff001fee0c = 0x9;
    *(uint8_t*)0x7fff001fee0b = 0x74;
    *(uint8_t*)0x7fff001fee0a = 0xff;
    *(uint8_t*)0x7fff001fee09 = 0x17;
    *(uint64_t*)0x7fff001fee08 = v2846;

    // 0x1812cfd45: cmp rsi, rax
    *(bytes<0>*)<sym> = t263;

    // 0x1812cfd48: mov ecx, edx
    *(bytes<0>*)<sym> = t264;

    // 0x1812cfd4a: adc ecx, 0
    *(bytes<0>*)<sym> = t265;

    // 0x1812cfd61: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x929072b820f47e7c;

    // 0x1812cfd6b: mov qword ptr [rbp - 0x188], r12
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x7f;
    *(uint8_t*)0x7fff001fecac = 0xff;
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x1f;
    *(uint8_t*)0x7fff001feca9 = 0xee;
    *(uint64_t*)0x7fff001feca8 = v2673;

    // 0x1812cfd8a: mov qword ptr [rbp - 0x148], rax
    *(uint8_t*)0x7fff001fecef = t266;
    *(uint8_t*)0x7fff001fecee = t267;
    *(uint8_t*)0x7fff001feced = t268;
    *(uint8_t*)0x7fff001fecec = t269;
    *(uint8_t*)0x7fff001feceb = t270;
    *(uint8_t*)0x7fff001fecea = t271;
    *(uint8_t*)0x7fff001fece9 = t272;
    *(uint64_t*)0x7fff001fece8 = v2970;

    // 0x1812cfd98: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t273;
    *(uint8_t*)0x7fff001fedf6 = t274;
    *(uint8_t*)0x7fff001fedf5 = t275;
    *(uint8_t*)0x7fff001fedf4 = t276;
    *(uint8_t*)0x7fff001fedf3 = t277;
    *(uint8_t*)0x7fff001fedf2 = t278;
    *(uint8_t*)0x7fff001fedf1 = t279;
    *(uint64_t*)0x7fff001fedf0 = v2983;

    // 0x1812cfda3: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = t280;
    *(uint8_t*)0x7fff001fed76 = t281;
    *(uint8_t*)0x7fff001fed75 = t282;
    *(uint8_t*)0x7fff001fed74 = t283;
    *(uint8_t*)0x7fff001fed73 = t284;
    *(uint8_t*)0x7fff001fed72 = t285;
    *(uint8_t*)0x7fff001fed71 = t286;
    *(uint64_t*)0x7fff001fed70 = v2996;

    // 0x1812cfdb1: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x7f;
    *(uint8_t*)0x7fff001fedfc = 0xff;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x1f;
    *(uint8_t*)0x7fff001fedf9 = 0xf0;
    *(uint64_t*)0x7fff001fedf8 = v3009;

    // 0x1812cfdbc: mov qword ptr [rbp - 0x180], rax
    *(uint8_t*)0x7fff001fecb7 = t287;
    *(uint8_t*)0x7fff001fecb6 = t288;
    *(uint8_t*)0x7fff001fecb5 = t289;
    *(uint8_t*)0x7fff001fecb4 = t290;
    *(uint8_t*)0x7fff001fecb3 = t291;
    *(uint8_t*)0x7fff001fecb2 = t292;
    *(uint8_t*)0x7fff001fecb1 = t293;
    *(uint64_t*)0x7fff001fecb0 = v3022;

    // 0x1812cfdca: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = t294;
    *(uint8_t*)0x7fff001fed86 = t295;
    *(uint8_t*)0x7fff001fed85 = t296;
    *(uint8_t*)0x7fff001fed84 = t297;
    *(uint8_t*)0x7fff001fed83 = t298;
    *(uint8_t*)0x7fff001fed82 = t299;
    *(uint8_t*)0x7fff001fed81 = t300;
    *(uint64_t*)0x7fff001fed80 = v3035;

    // 0x1812cfdd8: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x60;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x4;
    *(uint64_t*)0x7fff001fed68 = v3048;

    // 0x1812cfde6: mov qword ptr [rbp - 0x190], rax
    *(uint8_t*)0x7fff001feca7 = t301;
    *(uint8_t*)0x7fff001feca6 = t302;
    *(uint8_t*)0x7fff001feca5 = t303;
    *(uint8_t*)0x7fff001feca4 = t304;
    *(uint8_t*)0x7fff001feca3 = t305;
    *(uint8_t*)0x7fff001feca2 = t306;
    *(uint8_t*)0x7fff001feca1 = t307;
    *(uint64_t*)0x7fff001feca0 = v3061;

    // 0x1812cfdf4: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v3074;

    // 0x1812cfe02: mov qword ptr [rbp - 0x198], rax
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x0;
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x0;
    *(uint64_t*)0x7fff001fec98 = v3087;

    // 0x1812cfe10: mov qword ptr [rbp - 0x1a0], rax
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x0;
    *(uint8_t*)0x7fff001fec94 = 0x0;
    *(uint8_t*)0x7fff001fec93 = 0x0;
    *(uint8_t*)0x7fff001fec92 = 0x0;
    *(uint8_t*)0x7fff001fec91 = 0x0;
    *(uint64_t*)0x7fff001fec90 = v3100;

    // 0x1812cfe29: mov qword ptr [rbp - 0x50], r8
    *(uint8_t*)0x7fff001fede7 = t308;
    *(uint8_t*)0x7fff001fede6 = t309;
    *(uint8_t*)0x7fff001fede5 = t310;
    *(uint8_t*)0x7fff001fede4 = t311;
    *(uint8_t*)0x7fff001fede3 = t312;
    *(uint8_t*)0x7fff001fede2 = t313;
    *(uint8_t*)0x7fff001fede1 = t314;
    *(uint64_t*)0x7fff001fede0 = v2805;

    // 0x1812cfe30: cmp rsi, 0x18
    *(bytes<0>*)<sym> = t315;

    // 0x1812cfe34: mov edi, edx
    *(bytes<0>*)<sym> = t264;

    // 0x1812cfe36: adc edi, 0
    *(bytes<0>*)<sym> = t316;

    // 0x1812cfe4e: mov qword ptr [rbp - 0x60], r9
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v2939;

    // 0x1812cfe5d: cmp rsi, 0x10
    *(bytes<0>*)<sym> = t317;

    // 0x1812cfe61: adc edx, 0
    *(bytes<0>*)<sym> = t318;

    // 0x1812cfe8a: mov qword ptr [rbp - 0x158], rax
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v3113;

    // 0x1812cfe95: cmp r8, r9
    *(bytes<0>*)<sym> = v3285;

    // 0x1812cfe9d: mov qword ptr [rbp - 0x160], rbx
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v3307;

    // 0x1812cfeb1: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v3354;

    // 0x1812cfec8: mov qword ptr [rbp - 0x150], r11
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v3384;

    // 0x1812cfed5: mov qword ptr [rbp - 0x168], r11
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v3406;

    // 0x1812cfef3: cmp r9, rbx
    *(bytes<0>*)<sym> = v3268;

    // 0x1812cfefc: mov qword ptr [rbp - 0x140], r15
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v3451;

    // 0x1812cff06: cmp rcx, rbx
    *(bytes<0>*)<sym> = v3496;

    // 0x1812cff0c: cmp r11, 1
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x1812cff2f: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v3575;

    // 0x1812d004a: mov qword ptr [rbp - 0x170], rcx
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v3937;

    // 0x1812d005b: mov qword ptr [rbp - 0x178], rax
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint64_t*)0x7fff001fecb8 = v3954;

    // 0x1812d0062: mov qword ptr [rsi + rdx], rax
    *(uint8_t*)0x17 = 0x0;
    *(uint8_t*)0x16 = 0x0;
    *(uint8_t*)0x15 = 0x0;
    *(uint8_t*)0x14 = 0x0;
    *(uint8_t*)0x13 = 0x0;
    *(uint8_t*)0x12 = 0x0;
    *(uint8_t*)0x11 = 0x0;
    *(uint64_t*)0x10 = v3954;

    // 0x1812d0084: mov qword ptr [rbp - 0x78], rsi
    *(uint64_t*)0x7fff001fedb8 = v3997;

    // 0x1812d009c: mov qword ptr [rbp - 0x118], rdx
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x7f;
    *(uint8_t*)0x7fff001fed1c = 0xff;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x1f;
    *(uint8_t*)0x7fff001fed19 = 0xf0;
    *(uint64_t*)0x7fff001fed18 = v4028;

    // 0x1812d014d: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v4223;

    // 0x1812d0195: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v4310;

    // 0x1812d01df: cmp r14, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1812d01e5: mov qword ptr [rbp - 0x80], rcx
    *(uint64_t*)0x7fff001fedb0 = v4414;

    // 0x1812d01f3: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v4431;

    // 0x1812d0246: mov qword ptr [rbp - 0x70], r15
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v4063;

    // 0x1812d024e: cmp rsi, rax
    *(bytes<0>*)<sym> = v4524;

    // 0x1812d025f: mov qword ptr [rbp - 0x10], r8
    *(uint64_t*)0x7fff001fee20 = v4578;

    // 0x1812d0288: cmp rsi, rax
    *(bytes<0>*)<sym> = v4644;

    // 0x1812d0290: cmp r8, 1
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x1812d02a6: cmp r9, r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1812d02c4: mov qword ptr [rbp - 0x120], rdx
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v4761;

    // 0x1812d02d1: mov qword ptr [rbp - 0x128], rbx
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v4782;

    // 0x1812d02d8: cmp rbx, r8
    *(bytes<0>*)<sym> = v4782;

    // 0x1812d02df: cmp r8, 1
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x1812d02ea: mov qword ptr [rbp - 0xf0], r15
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v4832;

    // 0x1812d03fd: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v5186;

    // 0x1812d0409: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v5206;

    // 0x1812d042b: movzx r15d, byte ptr [rbp - 0xc0]
    *(bytes<0>*)<sym> = t319;

    // 0x1812d04a0: mov dword ptr [rbp - 0x48], ecx
    *(uint32_t*)0x7fff001fede8 = t320;

    // 0x1812d04e4: mov dword ptr [rbp - 0x30], ecx
    *(uint32_t*)0x7fff001fee00 = t321;

    // 0x1812d052b: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v5549;

    // 0x1812d0627: cmp r12, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1812d0784: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x8ebab52fd3d2a0e2;

    // 0x1812d0795: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v6269;

    // 0x1812d07cb: mov qword ptr [rbp - 0x110], r11
    *(uint8_t*)0x7fff001fed27 = 0xbf;
    *(uint8_t*)0x7fff001fed26 = 0x43;
    *(uint8_t*)0x7fff001fed25 = 0x9b;
    *(uint8_t*)0x7fff001fed24 = 0x79;
    *(uint8_t*)0x7fff001fed23 = 0xe8;
    *(uint8_t*)0x7fff001fed22 = 0x4;
    *(uint8_t*)0x7fff001fed21 = 0x15;
    *(uint64_t*)0x7fff001fed20 = v6340;

    // 0x1812d07f0: and edi, dword ptr [rbp - 0x48]
    *(bytes<0>*)<sym> = t322;

    // 0x1812d081f: mov ecx, dword ptr [rbp - 0x30]
    *(bytes<0>*)<sym> = t321;

    // 0x1812d082a: mov qword ptr [rbp - 0x18], rdi
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v6464;

    // 0x1812d085e: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v6532;

    // 0x1812d0969: cmp r10, rcx
    *(bytes<0>*)<sym> = t323;

    // 0x1812d09b2: mov qword ptr [rbp - 0x48], r9
    *(uint8_t*)0x7fff001fedef = t324;
    *(uint8_t*)0x7fff001fedee = t325;
    *(uint8_t*)0x7fff001feded = t326;
    *(uint8_t*)0x7fff001fedec = t327;
    *(uint8_t*)0x7fff001fedeb = t328;
    *(uint8_t*)0x7fff001fedea = t329;
    *(uint8_t*)0x7fff001fede9 = t330;
    *(uint64_t*)0x7fff001fede8 = v6925;

    // 0x1812d0a2b: mov qword ptr [rbp - 0x100], r8
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v6907;

    // 0x1812d0a41: cmp rax, rcx
    *(bytes<0>*)<sym> = 0xaeb4f0a8942bd540;

    // 0x1812d0a4b: mov dword ptr [rbp - 0x94], esi
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint32_t*)0x7fff001fed9c = 0x0;

    // 0x1812d0a92: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x2bbefcac61c5259c;

    // 0x1812d0a9c: mov dword ptr [rbp - 0x90], esi
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint8_t*)0x7fff001feda0 = 0x0;
    *(uint32_t*)0x7fff001feda0 = 0x0;

    // 0x1812d0adb: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x66c50389de295948;

    // 0x1812d0ae6: mov dword ptr [rbp - 0x8c], ecx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint32_t*)0x7fff001feda4 = 0x0;

    // 0x1812d0b24: mov qword ptr [rbp - 0x108], r10
    *(uint8_t*)0x7fff001fed2f = 0x4f;
    *(uint8_t*)0x7fff001fed2e = 0x38;
    *(uint8_t*)0x7fff001fed2d = 0x29;
    *(uint8_t*)0x7fff001fed2c = 0x1e;
    *(uint8_t*)0x7fff001fed2b = 0xb5;
    *(uint8_t*)0x7fff001fed2a = 0xda;
    *(uint8_t*)0x7fff001fed29 = 0x47;
    *(uint64_t*)0x7fff001fed28 = v7372;

    // 0x1812d0b64: mov qword ptr [rbp - 0x10], r9
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v7354;

    // 0x1812d0b6f: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = 0x68;
    *(uint8_t*)0x7fff001fed3e = 0x99;
    *(uint8_t*)0x7fff001fed3d = 0xf7;
    *(uint8_t*)0x7fff001fed3c = 0x79;
    *(uint8_t*)0x7fff001fed3b = 0x2d;
    *(uint8_t*)0x7fff001fed3a = 0xbb;
    *(uint8_t*)0x7fff001fed39 = 0x77;
    *(uint64_t*)0x7fff001fed38 = v7491;

    // 0x1812d0b85: mov qword ptr [rbp - 8], r9
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v7528;

    // 0x1812d0b9a: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v7559;

    // 0x1812d0ba8: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v7579;

    // 0x1812d0bb6: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v7599;

    // 0x1812d0bc8: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t331;
    *(uint8_t*)0x7fff001fedbe = t332;
    *(uint8_t*)0x7fff001fedbd = t333;
    *(uint8_t*)0x7fff001fedbc = t334;
    *(uint8_t*)0x7fff001fedbb = t335;
    *(uint8_t*)0x7fff001fedba = t336;
    *(uint8_t*)0x7fff001fedb9 = t337;
    *(uint64_t*)0x7fff001fedb8 = v7621;

    // 0x1812d0bed: cmp rdx, rsi
    *(bytes<0>*)<sym> = 0xfffffffffffffe01;

    // 0x1812d0bf4: cmp rsi, rcx
    *(bytes<0>*)<sym> = v7677;

    // 0x1812d0c2e: cmp rdx, rax
    *(bytes<0>*)<sym> = 0xfffffffffffffe01;

    // 0x1812d0c35: cmp rax, rdi
    *(bytes<0>*)<sym> = v7748;

    // 0x1812d0cd6: mov qword ptr [rbp - 0x58], rbx
    *(uint8_t*)0x7fff001feddf = t338;
    *(uint8_t*)0x7fff001fedde = t339;
    *(uint8_t*)0x7fff001feddd = t340;
    *(uint8_t*)0x7fff001feddc = t341;
    *(uint8_t*)0x7fff001feddb = t342;
    *(uint8_t*)0x7fff001fedda = t343;
    *(uint8_t*)0x7fff001fedd9 = t344;
    *(uint64_t*)0x7fff001fedd8 = v8036;

    // 0x1812d0d4d: cmp rcx, rax
    *(bytes<0>*)<sym> = 0xb8;

    // 0x1812d0d74: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v8229;

    // 0x1812d0de2: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x7f;
    *(uint8_t*)0x7fff001fedac = 0xff;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x1f;
    *(uint8_t*)0x7fff001feda9 = 0xf0;
    *(uint64_t*)0x7fff001feda8 = v8381;

    // 0x1812d0df7: cmp rax, 0x27
    *(bytes<0>*)<sym> = 0x0;

    // 0x1812d0ebd: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t345;
    *(uint8_t*)0x7fff001fedf6 = t346;
    *(uint8_t*)0x7fff001fedf5 = t347;
    *(uint8_t*)0x7fff001fedf4 = t348;
    *(uint8_t*)0x7fff001fedf3 = t349;
    *(uint8_t*)0x7fff001fedf2 = t350;
    *(uint8_t*)0x7fff001fedf1 = t351;
    *(uint64_t*)0x7fff001fedf0 = v8699;

    // 0x1812d0f99: cmp r8, qword ptr [rbp - 0x168]
    *(bytes<0>*)<sym> = v9016;

    // 0x1812d0fab: cmp rax, 1
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x1812d10dc: mov qword ptr [r12], r14
    *(uint8_t*)0x7fff001fee47 = 0x68;
    *(uint8_t*)0x7fff001fee46 = 0x99;
    *(uint8_t*)0x7fff001fee45 = 0xf7;
    *(uint8_t*)0x7fff001fee44 = 0x79;
    *(uint8_t*)0x7fff001fee43 = 0x2d;
    *(uint8_t*)0x7fff001fee42 = 0xbb;
    *(uint8_t*)0x7fff001fee41 = 0x77;
    *(uint64_t*)0x7fff001fee40 = v9408;

    // 0x1812d10e4: mov qword ptr [r12 + 8], rax
    *(uint8_t*)0x7fff001fee4f = t352;
    *(uint8_t*)0x7fff001fee4e = t353;
    *(uint8_t*)0x7fff001fee4d = t354;
    *(uint8_t*)0x7fff001fee4c = t355;
    *(uint8_t*)0x7fff001fee4b = t356;
    *(uint8_t*)0x7fff001fee4a = t357;
    *(uint8_t*)0x7fff001fee49 = t358;
    *(uint64_t*)0x7fff001fee48 = v9421;

    // 0x1812d10ed: mov qword ptr [r12 + 0x38], rax
    *(uint8_t*)0x7fff001fee7f = t359;
    *(uint8_t*)0x7fff001fee7e = t360;
    *(uint8_t*)0x7fff001fee7d = t361;
    *(uint8_t*)0x7fff001fee7c = t362;
    *(uint8_t*)0x7fff001fee7b = t363;
    *(uint8_t*)0x7fff001fee7a = t364;
    *(uint8_t*)0x7fff001fee79 = t365;
    *(uint64_t*)0x7fff001fee78 = v9434;

    // 0x1812d10f9: mov qword ptr [r12 + 0x78], rax
    *(uint8_t*)0x7fff001feebf = 0x0;
    *(uint8_t*)0x7fff001feebe = 0x0;
    *(uint8_t*)0x7fff001feebd = 0x7f;
    *(uint8_t*)0x7fff001feebc = 0xff;
    *(uint8_t*)0x7fff001feebb = 0x0;
    *(uint8_t*)0x7fff001feeba = 0x1f;
    *(uint8_t*)0x7fff001feeb9 = 0xf0;
    *(uint64_t*)0x7fff001feeb8 = v9447;

    // 0x1812d10fe: mov qword ptr [r12 + 0x80], r13
    *(uint8_t*)0x7fff001feec7 = t366;
    *(uint8_t*)0x7fff001feec6 = t367;
    *(uint8_t*)0x7fff001feec5 = t368;
    *(uint8_t*)0x7fff001feec4 = t369;
    *(uint8_t*)0x7fff001feec3 = t370;
    *(uint8_t*)0x7fff001feec2 = t371;
    *(uint8_t*)0x7fff001feec1 = t372;
    *(uint64_t*)0x7fff001feec0 = v8677;

    // 0x1812d110a: mov qword ptr [r12 + 0xa0], rax
    *(uint8_t*)0x7fff001feee7 = t373;
    *(uint8_t*)0x7fff001feee6 = t374;
    *(uint8_t*)0x7fff001feee5 = t375;
    *(uint8_t*)0x7fff001feee4 = t376;
    *(uint8_t*)0x7fff001feee3 = t377;
    *(uint8_t*)0x7fff001feee2 = t378;
    *(uint8_t*)0x7fff001feee1 = t379;
    *(uint64_t*)0x7fff001feee0 = v9471;

    // 0x1812d1112: mov qword ptr [r12 + 0xb8], r10
    *(uint8_t*)0x7fff001feeff = 0x0;
    *(uint8_t*)0x7fff001feefe = 0x0;
    *(uint8_t*)0x7fff001feefd = 0x0;
    *(uint8_t*)0x7fff001feefc = 0x0;
    *(uint8_t*)0x7fff001feefb = 0x0;
    *(uint8_t*)0x7fff001feefa = 0x0;
    *(uint8_t*)0x7fff001feef9 = 0x0;
    *(uint64_t*)0x7fff001feef8 = v8979;

    // 0x1812d111a: mov qword ptr [r12 + 0xc8], r9
    *(uint8_t*)0x7fff001fef0f = 0x0;
    *(uint8_t*)0x7fff001fef0e = 0x0;
    *(uint8_t*)0x7fff001fef0d = 0x0;
    *(uint8_t*)0x7fff001fef0c = 0x0;
    *(uint8_t*)0x7fff001fef0b = 0x0;
    *(uint8_t*)0x7fff001fef0a = 0x0;
    *(uint8_t*)0x7fff001fef09 = 0x0;
    *(uint64_t*)0x7fff001fef08 = v8955;

    // 0x1812d1122: mov qword ptr [r12 + 0xf8], rdx
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x60;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x4;
    *(uint64_t*)0x7fff001fef38 = v8969;

    // 0x1812d1175: mov qword ptr [r12 + 0x120], rdx
    *(uint8_t*)0x7fff001fef67 = 0x0;
    *(uint8_t*)0x7fff001fef66 = 0x0;
    *(uint8_t*)0x7fff001fef65 = 0x0;
    *(uint8_t*)0x7fff001fef64 = 0x0;
    *(uint8_t*)0x7fff001fef63 = 0x0;
    *(uint8_t*)0x7fff001fef62 = 0x0;
    *(uint8_t*)0x7fff001fef61 = 0x0;
    *(uint64_t*)0x7fff001fef60 = v9614;

    // 0x1812d119d: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v9655;

    // 0x1812d1201: mov qword ptr [r12 + 0x180], rax
    *(uint64_t*)0x7fff001fefc0 = v9746;

    // 0x1812d1209: mov qword ptr [r12 + 0x188], rdi
    *(uint64_t*)0x7fff001fefc8 = v9754;

    // 0x1812d128e: mov qword ptr [r12 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v9898;

    // 0x18039bb21: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x39;
    *(uint8_t*)0x7fff001fee39 = 0xbb;
    *(uint64_t*)0x7fff001fee38 = 0x18039bb26;

    // 0x18039bb2e: call 0x18006d770
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x39;
    *(uint8_t*)0x7fff001feff9 = 0xbb;
    *(uint64_t*)0x7fff001feff8 = 0x18039bb33;

    // 0x18006d770: push r15
    *(uint8_t*)0x7fff001feff7 = t380;
    *(uint8_t*)0x7fff001feff6 = t381;
    *(uint8_t*)0x7fff001feff5 = t382;
    *(uint8_t*)0x7fff001feff4 = t383;
    *(uint8_t*)0x7fff001feff3 = t384;
    *(uint8_t*)0x7fff001feff2 = t385;
    *(uint8_t*)0x7fff001feff1 = t386;
    *(uint64_t*)0x7fff001feff0 = v10139;

    // 0x18006d772: push r14
    *(uint8_t*)0x7fff001fefef = 0x0;
    *(uint8_t*)0x7fff001fefee = 0x0;
    *(uint8_t*)0x7fff001fefed = 0x0;
    *(uint8_t*)0x7fff001fefec = 0x0;
    *(uint8_t*)0x7fff001fefeb = 0x0;
    *(uint8_t*)0x7fff001fefea = 0x0;
    *(uint8_t*)0x7fff001fefe9 = 0x0;
    *(uint64_t*)0x7fff001fefe8 = v10143;

    // 0x18006d774: push r13
    *(uint8_t*)0x7fff001fefe7 = t387;
    *(uint8_t*)0x7fff001fefe6 = t388;
    *(uint8_t*)0x7fff001fefe5 = t389;
    *(uint8_t*)0x7fff001fefe4 = t390;
    *(uint8_t*)0x7fff001fefe3 = t391;
    *(uint8_t*)0x7fff001fefe2 = t392;
    *(uint8_t*)0x7fff001fefe1 = t393;
    *(uint64_t*)0x7fff001fefe0 = v10163;

    // 0x18006d776: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v10153;

    // 0x18006d778: push rsi
    *(uint8_t*)0x7fff001fefd7 = 0x0;
    *(uint8_t*)0x7fff001fefd6 = 0x0;
    *(uint8_t*)0x7fff001fefd5 = 0x0;
    *(uint8_t*)0x7fff001fefd4 = 0x0;
    *(uint8_t*)0x7fff001fefd3 = 0x0;
    *(uint8_t*)0x7fff001fefd2 = 0x0;
    *(uint8_t*)0x7fff001fefd1 = 0x0;
    *(uint64_t*)0x7fff001fefd0 = v10159;

    // 0x18006d779: push rdi
    *(uint8_t*)0x7fff001fefcf = t394;
    *(uint8_t*)0x7fff001fefce = t395;
    *(uint8_t*)0x7fff001fefcd = t396;
    *(uint8_t*)0x7fff001fefcc = t397;
    *(uint8_t*)0x7fff001fefcb = t398;
    *(uint8_t*)0x7fff001fefca = t399;
    *(uint8_t*)0x7fff001fefc9 = t400;
    *(uint64_t*)0x7fff001fefc8 = v10117;

    // 0x18006d77a: push rbx
    *(uint8_t*)0x7fff001fefc7 = t401;
    *(uint8_t*)0x7fff001fefc6 = t402;
    *(uint8_t*)0x7fff001fefc5 = t403;
    *(uint8_t*)0x7fff001fefc4 = t404;
    *(uint8_t*)0x7fff001fefc3 = t405;
    *(uint8_t*)0x7fff001fefc2 = t406;
    *(uint8_t*)0x7fff001fefc1 = t407;
    *(uint64_t*)0x7fff001fefc0 = v10151;

    // 0x18006d7bf: mov qword ptr [rcx], 0
    *(uint8_t*)0x7 = 0x0;
    *(uint8_t*)0x6 = 0x0;
    *(uint8_t*)0x5 = 0x0;
    *(uint8_t*)0x4 = 0x0;
    *(uint8_t*)0x3 = 0x0;
    *(uint8_t*)0x2 = 0x0;
    *(uint8_t*)0x1 = 0x0;
    *(uint64_t*)0x0 = 0x0;

    // 0x18006d802: test r9, r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x34f86c756b08b708: add byte ptr [rax], al
    *(uint8_t*)0x34f86c756b08b708 = t408;
    *(uint8_t*)0x34f86c756b08b708 = t408;

    // 0x34f86c756b08b70a: add byte ptr [rax], al
    *(uint8_t*)0x34f86c756b08b708 = t409;
    *(uint8_t*)0x34f86c756b08b708 = t409;

    // 0x34f86c756b08b70c: add byte ptr [rax], al
    *(uint8_t*)0x34f86c756b08b708 = t410;
    *(uint8_t*)0x34f86c756b08b708 = t410;

    // 0x34f86c756b08b70e: add byte ptr [rax], al
    *(uint8_t*)0x34f86c756b08b708 = t411;
    *(uint8_t*)0x34f86c756b08b708 = t411;

    // 0x34f86c756b08b710: add byte ptr [rax], al
    *(uint8_t*)0x34f86c756b08b708 = t412;
    *(uint8_t*)0x34f86c756b08b708 = t412;

    // 0x34f86c756b08b712: add byte ptr [rax], al
    *(uint8_t*)0x34f86c756b08b708 = t413;
    *(uint8_t*)0x34f86c756b08b708 = t413;

    // 0x34f86c756b08b714: add byte ptr [rax], al
    *(uint8_t*)0x34f86c756b08b708 = t414;
    *(uint8_t*)0x34f86c756b08b708 = t414;

    // 0x34f86c756b08b716: add byte ptr [rax], al
    *(uint8_t*)0x34f86c756b08b708 = t415;
    *(uint8_t*)0x34f86c756b08b708 = t415;

    // 0x34f86c756b08b718: add byte ptr [rax], al
    *(uint8_t*)0x34f86c756b08b708 = t416;
    *(uint8_t*)0x34f86c756b08b708 = t416;

    // 0x34f86c756b08b71a: add byte ptr [rax], al
    *(uint8_t*)0x34f86c756b08b708 = t417;
    *(uint8_t*)0x34f86c756b08b708 = t417;

    // 0x34f86c756b08b71c: add byte ptr [rax], al
    *(uint8_t*)0x34f86c756b08b708 = t418;
    *(uint8_t*)0x34f86c756b08b708 = t418;

    // 0x34f86c756b08b71e: add byte ptr [rax], al
    *(uint8_t*)0x34f86c756b08b708 = t419;
    *(uint8_t*)0x34f86c756b08b708 = t419;

    // 0x34f86c756b08b720: add byte ptr [rax], al
    *(uint8_t*)0x34f86c756b08b708 = t420;
    *(uint8_t*)0x34f86c756b08b708 = t420;

    // 0x34f86c756b08b722: add byte ptr [rax], al
    *(uint8_t*)0x34f86c756b08b708 = t421;
    *(uint8_t*)0x34f86c756b08b708 = t421;

    // 0x34f86c756b08b724: add byte ptr [rax], al
    *(uint8_t*)0x34f86c756b08b708 = t422;
    *(uint8_t*)0x34f86c756b08b708 = t422;

    // 0x34f86c756b08b726: add byte ptr [rax], al
    *(uint8_t*)0x34f86c756b08b708 = t423;
    *(uint8_t*)0x34f86c756b08b708 = t423;

    // 0x34f86c756b08b728: add byte ptr [rax], al
    *(uint8_t*)0x34f86c756b08b708 = t424;
    *(uint8_t*)0x34f86c756b08b708 = t424;

    // 0x34f86c756b08b72a: add byte ptr [rax], al
    *(uint8_t*)0x34f86c756b08b708 = t425;
    *(uint8_t*)0x34f86c756b08b708 = t425;

    // 0x34f86c756b08b72c: add byte ptr [rax], al
    *(uint8_t*)0x34f86c756b08b708 = t426;
    *(uint8_t*)0x34f86c756b08b708 = t426;

    // 0x34f86c756b08b72e: add byte ptr [rax], al
    *(uint8_t*)0x34f86c756b08b708 = t427;
    *(uint8_t*)0x34f86c756b08b708 = t427;

    // 0x34f86c756b08b730: add byte ptr [rax], al
    *(uint8_t*)0x34f86c756b08b708 = t428;
    *(uint8_t*)0x34f86c756b08b708 = t428;

    // 0x34f86c756b08b732: add byte ptr [rax], al
    *(uint8_t*)0x34f86c756b08b708 = t429;
    *(uint8_t*)0x34f86c756b08b708 = t429;

    // 0x34f86c756b08b734: add byte ptr [rax], al
    *(uint8_t*)0x34f86c756b08b708 = t430;
    *(uint8_t*)0x34f86c756b08b708 = t430;

    // 0x34f86c756b08b736: add byte ptr [rax], al
    *(uint8_t*)0x34f86c756b08b708 = t431;
    *(uint8_t*)0x34f86c756b08b708 = t431;

    // 0x34f86c756b08b738: add byte ptr [rax], al
    *(uint8_t*)0x34f86c756b08b708 = t432;
    *(uint8_t*)0x34f86c756b08b708 = t432;

    // 0x34f86c756b08b73a: add byte ptr [rax], al
    *(uint8_t*)0x34f86c756b08b708 = t433;
    *(uint8_t*)0x34f86c756b08b708 = t433;

    // 0x34f86c756b08b73c: add byte ptr [rax], al
    *(uint8_t*)0x34f86c756b08b708 = t434;
    *(uint8_t*)0x34f86c756b08b708 = t434;

    // 0x34f86c756b08b73e: add byte ptr [rax], al
    *(uint8_t*)0x34f86c756b08b708 = t435;
    *(uint8_t*)0x34f86c756b08b708 = t435;

    // 0x34f86c756b08b740: add byte ptr [rax], al
    *(uint8_t*)0x34f86c756b08b708 = t436;
    *(uint8_t*)0x34f86c756b08b708 = t436;

    // 0x34f86c756b08b742: add byte ptr [rax], al
    *(uint8_t*)0x34f86c756b08b708 = t437;
    *(uint8_t*)0x34f86c756b08b708 = t437;

    // 0x34f86c756b08b744: add byte ptr [rax], al
    *(uint8_t*)0x34f86c756b08b708 = t438;
    *(uint8_t*)0x34f86c756b08b708 = t438;

    // 0x34f86c756b08b746: add byte ptr [rax], al
    *(uint8_t*)0x34f86c756b08b708 = t439;
    *(uint8_t*)0x34f86c756b08b708 = t439;

    // 0x34f86c756b08b748: add byte ptr [rax], al
    *(uint8_t*)0x34f86c756b08b708 = t440;
    *(uint8_t*)0x34f86c756b08b708 = t440;

    // 0x34f86c756b08b74a: add byte ptr [rax], al
    *(uint8_t*)0x34f86c756b08b708 = t441;
    *(uint8_t*)0x34f86c756b08b708 = t441;

    // 0x34f86c756b08b74c: add byte ptr [rax], al
    *(uint8_t*)0x34f86c756b08b708 = t442;
    *(uint8_t*)0x34f86c756b08b708 = t442;

    // 0x34f86c756b08b74e: add byte ptr [rax], al
    *(uint8_t*)0x34f86c756b08b708 = t443;
    *(uint8_t*)0x34f86c756b08b708 = t443;

    // 0x34f86c756b08b750: add byte ptr [rax], al
    *(uint8_t*)0x34f86c756b08b708 = t444;
    *(uint8_t*)0x34f86c756b08b708 = t444;

    // 0x34f86c756b08b752: add byte ptr [rax], al
    *(uint8_t*)0x34f86c756b08b708 = t445;
    *(uint8_t*)0x34f86c756b08b708 = t445;

    // 0x34f86c756b08b754: add byte ptr [rax], al
    *(uint8_t*)0x34f86c756b08b708 = t446;
    *(uint8_t*)0x34f86c756b08b708 = t446;

    // 0x34f86c756b08b756: add byte ptr [rax], al
    *(uint8_t*)0x34f86c756b08b708 = t447;
    *(uint8_t*)0x34f86c756b08b708 = t447;

    // 0x34f86c756b08b758: add byte ptr [rax], al
    *(uint8_t*)0x34f86c756b08b708 = t448;
    *(uint8_t*)0x34f86c756b08b708 = t448;
```
