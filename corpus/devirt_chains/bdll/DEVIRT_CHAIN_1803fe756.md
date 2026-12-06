# Devirtualized pseudocode — chain bdll_1803fe756

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803fe756` |
| seed | `0x73d702aa7d0d5a3d` |
| insns_emulated | `4000` |
| expected_insns | `1635` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x8292ba29dc4ff0bd` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1565 |
| raw mem_writes | 6051 |
| stmts after lifting | 3177 |
| constant-only writes before fold | 1976 |
| constant-only writes after fold  | 1976 |
| byte-stores coalesced | 154 |
| stmts killed by DCE | 1338 |
| CSE duplicate RHS avoided | 66 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.01 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x8292ba29dc4ff0bf
```

## CSE common sub-expressions

```
    t1 = (v2841 + v2890)
    t2 = (v2903 - v2798)
    t3 = (v2911 - v2867)
    t4 = (v4011 + v4003)
    t5 = (v4003 + v2053)
    t6 = concat(extract<63:8>(v3966), 0x0)
    t7 = zext<?>(v4257)
    t8 = concat(extract<63:8>(v4258), 0x0)
    t9 = (v5552 - v5548)
   t10 = (v5548 + v3983)
   t11 = (v5572 + v5570)
   t12 = (v5609 * v5611)
   t13 = (v5652 * v5646)
   t14 = (v5654 + v5613)
   t15 = (v5611 * v5650)
   t16 = (v5666 + v2890)
   t17 = (v5646 * v5678)
   t18 = (v5680 + v5670)
   t19 = (v7108 + v2054)
   t20 = (v8003 - v7999)
   t21 = (v8019 + v8011)
   t22 = zext<?>(v8130)
   t23 = zext<?>(v8173)
   t24 = zext<?>(v8181)
   t25 = zext<?>(v8189)
   t26 = zext<?>(v8210)
   t27 = concat(extract<63:16>(v8211), extract<15:0>(v8210))
   t28 = zext<?>(v8257)
   t29 = zext<?>(v8266)
   t30 = zext<?>(v8274)
   t31 = zext<?>(v8291)
   t32 = zext<?>(v8300)
   t33 = (v9009 ^ v9005)
   t34 = (v9011 * v9005)
   t35 = (v9022 >> 0x3c)
   t36 = (v9031 >> 0x20)
   t37 = (v9033 >> (zext<64>(extract<7:0>(v9024)) & 0x3f))
   t38 = (v9049 ^ v9047)
   t39 = (v9051 * v9047)
   t40 = (v9062 >> 0x3c)
   t41 = (v9071 >> 0x20)
   t42 = (v9073 >> (zext<64>(extract<7:0>(v9064)) & 0x3f))
   t43 = (v9040 ^ v9018)
   t44 = (v9087 * v9005)
   t45 = (v9080 ^ v9058)
   t46 = (v9098 * v9047)
   t47 = (v9105 ^ v9094)
   t48 = (v9116 ^ v9109)
   t49 = (v9127 ^ v9125)
   t50 = (v9129 * v9125)
   t51 = (v9140 >> 0x3c)
   t52 = (v9149 >> 0x20)
   t53 = (v9151 >> (zext<64>(extract<7:0>(v9142)) & 0x3f))
   t54 = (v9158 ^ v9136)
   t55 = (v9165 * v9125)
   t56 = (v9172 ^ v9094)
   t57 = (v9183 ^ v9176)
   t58 = (v9185 | v9118)
   t59 = concat(0xd6686f, ((v9235 == 1) ? 0x1 : 0x0))
   t60 = (v9241 ^ v9239)
   t61 = (v9243 * v9239)
   t62 = (v9254 >> 0x3c)
   t63 = (v9263 >> 0x20)
   t64 = (v9265 >> (zext<64>(extract<7:0>(v9256)) & 0x3f))
   t65 = (v9272 ^ v9250)
   t66 = (v9297 * v9239)
   t67 = (v9304 ^ v9094)
   t68 = concat(0x0, ((v9330 == 1) ? 0x1 : 0x0))
   t69 = (v9338 ^ v9336)
   t70 = (v9340 * v9336)
   t71 = (v9351 >> 0x3c)
   t72 = (v9360 >> 0x20)
   t73 = (v9362 >> (zext<64>(extract<7:0>(v9353)) & 0x3f))
   t74 = (v9369 ^ v9347)
   t75 = (v9398 * v9336)
   t76 = (v9405 ^ v9094)
   t77 = (v9409 - v8997)
   t78 = (v9474 + v9424)
   t79 = (v9928 - v9921)
   t80 = (v9938 + v9930)
   t81 = zext<?>(v10027)
   t82 = (v9973 + v10035)
   t83 = zext<?>(v10047)
   t84 = zext<?>(v10076)
   t85 = zext<?>(v10084)
   t86 = zext<?>(v10140)
   t87 = zext<?>(v10148)
   t88 = zext<?>(v10169)
   t89 = (v10185 * v10170)
   t90 = (v10191 * v10170)
   t91 = (v10199 + v10193)
   t92 = (v10247 + v10229)
   t93 = (v10229 + v7294)
   t94 = (v10221 + v10267)
   t95 = (v10249 - v10267)
   t96 = (v10257 - v10267)
   t97 = (v10418 - v10420)
   t98 = (v10542 - v10420)
   t99 = (v10572 - v10420)
  t100 = (v10592 + v10590)
  t101 = (v11178 * v11176)
  t102 = (v11184 >> 0x20)
  t103 = (v11193 >> 0x3c)
  t104 = (v11186 >> (zext<64>(extract<7:0>(v11195)) & 0x3f))
  t105 = (v11202 ^ v11180)
  t106 = (v11211 * v11176)
  t107 = (v11218 ^ v11174)
  t108 = (v11229 * v11222)
  t109 = -(v11231)
  t110 = (v11247 * v11222)
  t111 = -(v11249)
  t112 = (v11265 * v11222)
  t113 = -(v11267)
  t114 = (v11283 * v11222)
  t115 = (v11289 ^ v11174)
  t116 = (v11291 ^ v11285)
  t117 = (v11305 * v11222)
  t118 = (v11311 - v11307)
  t119 = extract<63:56>(v2059)
  t120 = extract<55:48>(v2059)
  t121 = extract<47:40>(v2059)
  t122 = extract<39:32>(v2059)
  t123 = extract<31:24>(v2059)
  t124 = extract<23:16>(v2059)
  t125 = extract<15:8>(v2059)
  t126 = extract<63:56>(v2050)
  t127 = extract<55:48>(v2050)
  t128 = extract<47:40>(v2050)
  t129 = extract<39:32>(v2050)
  t130 = extract<31:24>(v2050)
  t131 = extract<23:16>(v2050)
  t132 = extract<15:8>(v2050)
  t133 = extract<63:56>(v2056)
  t134 = extract<55:48>(v2056)
  t135 = extract<47:40>(v2056)
  t136 = extract<39:32>(v2056)
  t137 = extract<31:24>(v2056)
  t138 = extract<23:16>(v2056)
  t139 = extract<15:8>(v2056)
  t140 = extract<63:56>(v2048)
  t141 = extract<55:48>(v2048)
  t142 = extract<47:40>(v2048)
  t143 = extract<39:32>(v2048)
  t144 = extract<31:24>(v2048)
  t145 = extract<23:16>(v2048)
  t146 = extract<15:8>(v2048)
  t147 = extract<63:56>(v2049)
  t148 = extract<55:48>(v2049)
  t149 = extract<47:40>(v2049)
  t150 = extract<39:32>(v2049)
  t151 = extract<31:24>(v2049)
  t152 = extract<23:16>(v2049)
  t153 = extract<15:8>(v2049)
  t154 = extract<63:56>(v2055)
  t155 = extract<55:48>(v2055)
  t156 = extract<47:40>(v2055)
  t157 = extract<39:32>(v2055)
  t158 = extract<31:24>(v2055)
  t159 = extract<23:16>(v2055)
  t160 = extract<15:8>(v2055)
  t161 = extract<63:56>(v2054)
  t162 = extract<55:48>(v2054)
  t163 = extract<47:40>(v2054)
  t164 = extract<39:32>(v2054)
  t165 = extract<31:24>(v2054)
  t166 = extract<23:16>(v2054)
  t167 = extract<15:8>(v2054)
  t168 = extract<63:56>(v2051)
  t169 = extract<55:48>(v2051)
  t170 = extract<47:40>(v2051)
  t171 = extract<39:32>(v2051)
  t172 = extract<31:24>(v2051)
  t173 = extract<23:16>(v2051)
  t174 = extract<15:8>(v2051)
  t175 = extract<63:56>(v2247)
  t176 = extract<55:48>(v2247)
  t177 = extract<47:40>(v2247)
  t178 = extract<39:32>(v2247)
  t179 = extract<31:24>(v2247)
  t180 = extract<23:16>(v2247)
  t181 = extract<15:8>(v2247)
  t182 = extract<63:56>(v2058)
  t183 = extract<55:48>(v2058)
  t184 = extract<47:40>(v2058)
  t185 = extract<39:32>(v2058)
  t186 = extract<31:24>(v2058)
  t187 = extract<23:16>(v2058)
  t188 = extract<15:8>(v2058)
  t189 = extract<63:56>(v2053)
  t190 = extract<55:48>(v2053)
  t191 = extract<47:40>(v2053)
  t192 = extract<39:32>(v2053)
  t193 = extract<31:24>(v2053)
  t194 = extract<23:16>(v2053)
  t195 = extract<15:8>(v2053)
  t196 = extract<63:56>(v2057)
  t197 = extract<55:48>(v2057)
  t198 = extract<47:40>(v2057)
  t199 = extract<39:32>(v2057)
  t200 = extract<31:24>(v2057)
  t201 = extract<23:16>(v2057)
  t202 = extract<15:8>(v2057)
  t203 = extract<63:56>(v2890)
  t204 = extract<55:48>(v2890)
  t205 = extract<47:40>(v2890)
  t206 = extract<39:32>(v2890)
  t207 = extract<31:24>(v2890)
  t208 = extract<23:16>(v2890)
  t209 = extract<15:8>(v2890)
  t210 = extract<63:56>(v3966)
  t211 = extract<55:48>(v3966)
  t212 = extract<47:40>(v3966)
  t213 = extract<39:32>(v3966)
  t214 = extract<31:24>(v3966)
  t215 = extract<23:16>(v3966)
  t216 = extract<15:8>(v3966)
  t217 = extract<63:56>(v4013)
  t218 = extract<55:48>(v4013)
  t219 = extract<47:40>(v4013)
  t220 = extract<39:32>(v4013)
  t221 = extract<31:24>(v4013)
  t222 = extract<23:16>(v4013)
  t223 = extract<15:8>(v4013)
  t224 = extract<63:56>(v4032)
  t225 = extract<55:48>(v4032)
  t226 = extract<47:40>(v4032)
  t227 = extract<39:32>(v4032)
  t228 = extract<31:24>(v4032)
  t229 = extract<23:16>(v4032)
  t230 = extract<15:8>(v4032)
  t231 = extract<31:0>(v4193)
  t232 = extract<63:56>(v5021)
  t233 = extract<55:48>(v5021)
  t234 = extract<47:40>(v5021)
  t235 = extract<39:32>(v5021)
  t236 = extract<31:24>(v5021)
  t237 = extract<23:16>(v5021)
  t238 = extract<15:8>(v5021)
  t239 = extract<63:56>(v5034)
  t240 = extract<55:48>(v5034)
  t241 = extract<47:40>(v5034)
  t242 = extract<39:32>(v5034)
  t243 = extract<31:24>(v5034)
  t244 = extract<23:16>(v5034)
  t245 = extract<15:8>(v5034)
  t246 = extract<63:56>(v5531)
  t247 = extract<55:48>(v5531)
  t248 = extract<47:40>(v5531)
  t249 = extract<39:32>(v5531)
  t250 = extract<31:24>(v5531)
  t251 = extract<23:16>(v5531)
  t252 = extract<15:8>(v5531)
  t253 = extract<63:56>(v5588)
  t254 = extract<55:48>(v5588)
  t255 = extract<47:40>(v5588)
  t256 = extract<39:32>(v5588)
  t257 = extract<31:24>(v5588)
  t258 = extract<23:16>(v5588)
  t259 = extract<15:8>(v5588)
  t260 = extract<63:56>(v5696)
  t261 = extract<55:48>(v5696)
  t262 = extract<47:40>(v5696)
  t263 = extract<39:32>(v5696)
  t264 = extract<31:24>(v5696)
  t265 = extract<23:16>(v5696)
  t266 = extract<15:8>(v5696)
  t267 = extract<63:56>(v5865)
  t268 = extract<55:48>(v5865)
  t269 = extract<47:40>(v5865)
  t270 = extract<39:32>(v5865)
  t271 = extract<31:24>(v5865)
  t272 = extract<23:16>(v5865)
  t273 = extract<15:8>(v5865)
  t274 = extract<63:56>(v6743)
  t275 = extract<55:48>(v6743)
  t276 = extract<47:40>(v6743)
  t277 = extract<39:32>(v6743)
  t278 = extract<31:24>(v6743)
  t279 = extract<23:16>(v6743)
  t280 = extract<15:8>(v6743)
  t281 = extract<63:56>(v7294)
  t282 = extract<55:48>(v7294)
  t283 = extract<47:40>(v7294)
  t284 = extract<39:32>(v7294)
  t285 = extract<31:24>(v7294)
  t286 = extract<23:16>(v7294)
  t287 = extract<15:8>(v7294)
  t288 = extract<63:56>(v7307)
  t289 = extract<55:48>(v7307)
  t290 = extract<47:40>(v7307)
  t291 = extract<39:32>(v7307)
  t292 = extract<31:24>(v7307)
  t293 = extract<23:16>(v7307)
  t294 = extract<15:8>(v7307)
  t295 = extract<63:56>(v7320)
  t296 = extract<55:48>(v7320)
  t297 = extract<47:40>(v7320)
  t298 = extract<39:32>(v7320)
  t299 = extract<31:24>(v7320)
  t300 = extract<23:16>(v7320)
  t301 = extract<15:8>(v7320)
  t302 = extract<63:56>(v7333)
  t303 = extract<55:48>(v7333)
  t304 = extract<47:40>(v7333)
  t305 = extract<39:32>(v7333)
  t306 = extract<31:24>(v7333)
  t307 = extract<23:16>(v7333)
  t308 = extract<15:8>(v7333)
  t309 = extract<63:56>(v7346)
  t310 = extract<55:48>(v7346)
  t311 = extract<47:40>(v7346)
  t312 = extract<39:32>(v7346)
  t313 = extract<31:24>(v7346)
  t314 = extract<23:16>(v7346)
  t315 = extract<15:8>(v7346)
  t316 = extract<63:56>(v7359)
  t317 = extract<55:48>(v7359)
  t318 = extract<47:40>(v7359)
  t319 = extract<39:32>(v7359)
  t320 = extract<31:24>(v7359)
  t321 = extract<23:16>(v7359)
  t322 = extract<15:8>(v7359)
  t323 = extract<63:56>(v7372)
  t324 = extract<55:48>(v7372)
  t325 = extract<47:40>(v7372)
  t326 = extract<39:32>(v7372)
  t327 = extract<31:24>(v7372)
  t328 = extract<23:16>(v7372)
  t329 = extract<15:8>(v7372)
  t330 = (extract<31:0>(v7320) * 0x67ed8559)
  t331 = extract<63:56>(v8131)
  t332 = extract<55:48>(v8131)
  t333 = extract<47:40>(v8131)
  t334 = extract<39:32>(v8131)
  t335 = extract<31:24>(v8130)
  t336 = extract<23:16>(v8130)
  t337 = extract<15:8>(v8130)
  t338 = (v8130 & 0x3ffff)
  t339 = (v8130 >> 0x12)
  t340 = extract<31:0>(v8249)
  t341 = (v8257 << 0x12)
  t342 = (v8266 | v8189)
  t343 = (0x54aada37 - v8274)
  t344 = (v8291 + 0xa609c00b)
  t345 = extract<31:24>(v8274)
  t346 = extract<23:16>(v8274)
  t347 = extract<15:8>(v8274)
  t348 = extract<63:56>(v8409)
  t349 = extract<55:48>(v8409)
  t350 = extract<47:40>(v8409)
  t351 = extract<39:32>(v8409)
  t352 = extract<31:24>(v8409)
  t353 = extract<23:16>(v8409)
  t354 = extract<15:8>(v8409)
  t355 = (v9308 - v9315)
  t356 = (v8130 << 0x1b)
  t357 = (v10027 ^ v8130)
  t358 = (v10047 >> 0x1f)
  t359 = (v10076 ^ v10047)
  t360 = (v10084 << 0x13)
  t361 = (v10140 ^ v10084)
  t362 = extract<63:56>(v10039)
  t363 = extract<55:48>(v10039)
  t364 = extract<47:40>(v10039)
  t365 = extract<39:32>(v10039)
  t366 = extract<31:24>(v10039)
  t367 = extract<23:16>(v10039)
  t368 = extract<15:8>(v10039)
  t369 = extract<63:56>(v10512)
  t370 = extract<55:48>(v10512)
  t371 = extract<47:40>(v10512)
  t372 = extract<39:32>(v10512)
  t373 = extract<31:24>(v10512)
  t374 = extract<23:16>(v10512)
  t375 = extract<15:8>(v10512)
  t376 = extract<63:56>(v10644)
  t377 = extract<55:48>(v10644)
  t378 = extract<47:40>(v10644)
  t379 = extract<39:32>(v10644)
  t380 = extract<31:24>(v10644)
  t381 = extract<23:16>(v10644)
  t382 = extract<15:8>(v10644)
  t383 = extract<63:56>(v10665)
  t384 = extract<55:48>(v10665)
  t385 = extract<47:40>(v10665)
  t386 = extract<39:32>(v10665)
  t387 = extract<31:24>(v10665)
  t388 = extract<23:16>(v10665)
  t389 = extract<15:8>(v10665)
  t390 = extract<63:56>(v10742)
  t391 = extract<55:48>(v10742)
  t392 = extract<47:40>(v10742)
  t393 = extract<39:32>(v10742)
  t394 = extract<31:24>(v10742)
  t395 = extract<23:16>(v10742)
  t396 = extract<15:8>(v10742)
  t397 = extract<63:56>(v11054)
  t398 = extract<55:48>(v11054)
  t399 = extract<47:40>(v11054)
  t400 = extract<39:32>(v11054)
  t401 = extract<31:24>(v11054)
  t402 = extract<23:16>(v11054)
  t403 = extract<15:8>(v11054)
  t404 = extract<63:56>(v11070)
  t405 = extract<55:48>(v11070)
  t406 = extract<47:40>(v11070)
  t407 = extract<39:32>(v11070)
  t408 = extract<31:24>(v11070)
  t409 = extract<23:16>(v11070)
  t410 = extract<15:8>(v11070)
  t411 = extract<63:56>(v11028)
  t412 = extract<55:48>(v11028)
  t413 = extract<47:40>(v11028)
  t414 = extract<39:32>(v11028)
  t415 = extract<31:24>(v11028)
  t416 = extract<23:16>(v11028)
  t417 = extract<15:8>(v11028)
  t418 = extract<63:56>(v11084)
  t419 = extract<55:48>(v11084)
  t420 = extract<47:40>(v11084)
  t421 = extract<39:32>(v11084)
  t422 = extract<31:24>(v11084)
  t423 = extract<23:16>(v11084)
  t424 = extract<15:8>(v11084)
  t425 = extract<63:56>(v11062)
  t426 = extract<55:48>(v11062)
  t427 = extract<47:40>(v11062)
  t428 = extract<39:32>(v11062)
  t429 = extract<31:24>(v11062)
  t430 = extract<23:16>(v11062)
  t431 = extract<15:8>(v11062)
  t432 = extract<7:0>(v11307)
  t433 = (0x2 * extract<7:0>(v11307))
  t434 = (0x3 * extract<7:0>(v11307))
  t435 = (0x4 * extract<7:0>(v11307))
  t436 = (0x5 * extract<7:0>(v11307))
  t437 = (0x6 * extract<7:0>(v11307))
  t438 = (0x7 * extract<7:0>(v11307))
  t439 = (0x8 * extract<7:0>(v11307))
  t440 = (0x9 * extract<7:0>(v11307))
  t441 = (0xa * extract<7:0>(v11307))
  t442 = (0xb * extract<7:0>(v11307))
  t443 = (0xc * extract<7:0>(v11307))
  t444 = (0xd * extract<7:0>(v11307))
  t445 = (0xe * extract<7:0>(v11307))
  t446 = (0xf * extract<7:0>(v11307))
  t447 = (0x10 * extract<7:0>(v11307))
  t448 = (0x11 * extract<7:0>(v11307))
  t449 = (0x12 * extract<7:0>(v11307))
  t450 = (0x13 * extract<7:0>(v11307))
  t451 = (0x14 * extract<7:0>(v11307))
  t452 = (0x15 * extract<7:0>(v11307))
  t453 = (0x16 * extract<7:0>(v11307))
  t454 = (0x17 * extract<7:0>(v11307))
  t455 = (0x18 * extract<7:0>(v11307))
  t456 = (0x19 * extract<7:0>(v11307))
  t457 = (0x1a * extract<7:0>(v11307))
  t458 = (0x1b * extract<7:0>(v11307))
  t459 = (0x1c * extract<7:0>(v11307))
  t460 = (0x1d * extract<7:0>(v11307))
  t461 = (0x1e * extract<7:0>(v11307))
  t462 = (0x1f * extract<7:0>(v11307))
  t463 = (0x20 * extract<7:0>(v11307))
  t464 = (0x21 * extract<7:0>(v11307))
  t465 = (0x22 * extract<7:0>(v11307))
  t466 = (0x23 * extract<7:0>(v11307))
  t467 = (0x24 * extract<7:0>(v11307))
  t468 = (0x25 * extract<7:0>(v11307))
  t469 = (0x26 * extract<7:0>(v11307))
  t470 = (0x27 * extract<7:0>(v11307))
  t471 = (0x28 * extract<7:0>(v11307))
  t472 = (0x29 * extract<7:0>(v11307))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x1808facec: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x18058744e: mov rbp, rsp
    rbp = v2770;

    // 0x180587458: mov r9, qword ptr [r12 + 0x50]
    r9 = v2234;

    // 0x18058745d: mov r15, qword ptr [r12 + 0x198]
    r15 = v2731;

    // 0x180587484: mov rsi, rcx
    rsi = v2822;

    // 0x18058748b: mov rax, qword ptr [r12 + 0xc0]
    rax = v2398;

    // 0x1805874ad: imul rdx, rsi
    rdx = v2859;

    // 0x1805874c5: mov rsi, qword ptr [r12 + 0xf0]
    rsi = v2247;

    // 0x1805874d4: add rcx, rsi
    rcx = t1;

    // 0x1805874d7: sub rcx, r10
    rcx = t2;

    // 0x1805874da: sub rcx, rdx
    rcx = t3;

    // 0x1805874e1: mov r14, r8
    r14 = v2888;

    // 0x1805874ea: add r10, rcx
    r10 = v2941;

    // 0x180587521: mov rdi, r9
    rdi = v2792;

    // 0x18058752b: mov rcx, rdi
    rcx = v3019;

    // 0x180587532: mov rdx, rdi
    rdx = v3019;

    // 0x180587546: mov r10, r9
    r10 = v2792;

    // 0x180587549: mov r11, r9
    r11 = v2792;

    // 0x180587553: mov rcx, r10
    rcx = v3061;

    // 0x18058755a: mov r13, r10
    r13 = v3061;

    // 0x180587598: mov rsi, r9
    rsi = v2792;

    // 0x1805875a2: mov rcx, rsi
    rcx = v3157;

    // 0x1805875a9: mov rdi, rsi
    rdi = v3157;

    // 0x1805875dc: mov rsi, r11
    rsi = v3052;

    // 0x1805875e6: mov rcx, rsi
    rcx = v3231;

    // 0x1805875ed: mov rdi, rsi
    rdi = v3231;

    // 0x18058760e: mov rbx, qword ptr [r12 + 0x170]
    rbx = v2411;

    // 0x180587628: mov rdi, rbx
    rdi = v3288;

    // 0x18058762b: xor rdi, rdx
    rdi = v3296;

    // 0x180587632: mov rcx, rdi
    rcx = v3307;

    // 0x180587639: mov rsi, rdi
    rsi = v3307;

    // 0x180587654: mov rdi, rbx
    rdi = v3288;

    // 0x180587657: xor rdi, rdx
    rdi = v3347;

    // 0x18058765e: mov rcx, rdi
    rcx = v3358;

    // 0x180587665: mov r11, rdi
    r11 = v3358;

    // 0x1805876b7: mov rdi, rbx
    rdi = v3288;

    // 0x1805876ba: xor rdi, rsi
    rdi = v3477;

    // 0x1805876c1: mov rcx, rdi
    rcx = v3488;

    // 0x1805876c8: mov r8, rdi
    r8 = v3488;

    // 0x1805876f3: mov r9, rsi
    r9 = v3563;

    // 0x180587707: mov rdi, rbx
    rdi = v3288;

    // 0x18058770a: xor rdi, rsi
    rdi = v3578;

    // 0x180587711: mov rcx, rdi
    rcx = v3589;

    // 0x180587718: mov r8, rdi
    r8 = v3589;

    // 0x180587772: or rax, rcx
    rax = v3724;

    // 0x18058777c: or rsi, r10
    rsi = v3717;

    // 0x180587786: or rax, rsi
    rax = v3755;

    // 0x180587793: imul rcx, rax
    rcx = v3780;

    // 0x1805877a4: mov r11, rax
    r11 = v3788;

    // 0x1805877c2: mov rsi, rax
    rsi = v3807;

    // 0x1805877c5: mov r10, rax
    r10 = v3807;

    // 0x1805877c8: xor rsi, rdx
    rsi = v3811;

    // 0x1805877cf: mov rcx, rsi
    rcx = v3824;

    // 0x1805877d6: mov rax, rsi
    rax = v3824;

    // 0x1805877dd: shr rax, cl
    rax = v3839;

    // 0x1805877ea: mov r8, r10
    r8 = v3815;

    // 0x1805877ed: xor r8, rdi
    r8 = v3853;

    // 0x1805877f4: mov rcx, r8
    rcx = v3864;

    // 0x1805877fb: mov r9, r8
    r9 = v3864;

    // 0x180587802: shr r9, cl
    r9 = v3879;

    // 0x18058781d: mov rsi, r10
    rsi = v3815;

    // 0x180587820: xor rsi, rdx
    rsi = v3915;

    // 0x180587827: mov rcx, rsi
    rcx = v3926;

    // 0x18058782e: mov rdi, rsi
    rdi = v3926;

    // 0x18058783f: imul r11, qword ptr [r12 + 0x38]
    r11 = v2050;

    // 0x18058786d: mov rdx, qword ptr [r12 + 0x78]
    rdx = v2048;

    // 0x180587872: add rdx, rcx
    rdx = t4;

    // 0x18058787c: add rcx, qword ptr [r12 + 0x138]
    rcx = t5;

    // 0x18058788b: mov rcx, r9
    rcx = v3911;

    // 0x1805878ce: mov rdi, r10
    rdi = v3815;

    // 0x1805878d1: xor rdi, rsi
    rdi = v4114;

    // 0x1805878d8: mov rcx, rdi
    rcx = v4136;

    // 0x1805878df: mov r8, rdi
    r8 = v4136;

    // 0x180587900: sete r11b
    r11 = t6;

    // 0x180587912: mov rdi, r10
    rdi = v3815;

    // 0x180587915: xor rdi, rsi
    rdi = v4199;

    // 0x18058791c: mov rcx, rdi
    rcx = v4210;

    // 0x180587923: mov r8, rdi
    r8 = v4210;

    // 0x180587937: mov esi, r11d
    rsi = t7;

    // 0x18058793a: and sil, dl
    rsi = t8;

    // 0x18058795e: mov r8, rbx
    r8 = v3288;

    // 0x180587961: xor r8, rdi
    r8 = v4295;

    // 0x180587968: mov rcx, r8
    rcx = v4306;

    // 0x18058796f: mov rax, r8
    rax = v4306;

    // 0x18058798a: mov r8, rbx
    r8 = v3288;

    // 0x18058798d: xor r8, rdi
    r8 = v4346;

    // 0x180587994: mov rcx, r8
    rcx = v4357;

    // 0x18058799b: mov r11, r8
    r11 = v4357;

    // 0x1805879dd: mov rdi, rbx
    rdi = v3288;

    // 0x1805879e0: xor rdi, rsi
    rdi = v4444;

    // 0x1805879e7: mov rcx, rdi
    rcx = v4455;

    // 0x1805879ee: mov r8, rdi
    r8 = v4455;

    // 0x180587a21: mov rdi, rbx
    rdi = v3288;

    // 0x180587a24: xor rdi, rsi
    rdi = v4518;

    // 0x180587a2b: mov rcx, rdi
    rcx = v4529;

    // 0x180587a32: mov r8, rdi
    r8 = v4529;

    // 0x180587a6d: mov r8, r11
    r8 = v4601;

    // 0x180587a70: xor r8, rdi
    r8 = v4603;

    // 0x180587a77: mov rcx, r8
    rcx = v4614;

    // 0x180587a7e: mov rax, r8
    rax = v4614;

    // 0x180587a99: mov r8, r11
    r8 = v4601;

    // 0x180587a9c: xor r8, rdi
    r8 = v4654;

    // 0x180587aa3: mov rcx, r8
    rcx = v4665;

    // 0x180587aaa: mov r15, r8
    r15 = v4665;

    // 0x180587ac2: mov rdx, qword ptr [rbp - 0x60]
    rdx = v2822;

    // 0x180587ad6: sub r14, r9
    r14 = v4734;

    // 0x180587ad9: imul r14, rcx
    r14 = v4736;

    // 0x180587aff: mov rdi, r11
    rdi = v4601;

    // 0x180587b02: xor rdi, rsi
    rdi = v4771;

    // 0x180587b09: mov rcx, rdi
    rcx = v4782;

    // 0x180587b10: mov r8, rdi
    r8 = v4782;

    // 0x180587b44: mov rdi, r11
    rdi = v4601;

    // 0x180587b47: xor rdi, r8
    rdi = v4855;

    // 0x180587b4e: mov rcx, rdi
    rcx = v4866;

    // 0x180587b55: mov r10, r12
    r10 = v2673;

    // 0x180587b58: mov r12, rdi
    r12 = v4866;

    // 0x180587b97: xor r11, rsi
    r11 = v4959;

    // 0x180587b9e: mov rcx, r11
    rcx = v4968;

    // 0x180587ba5: mov rdi, r11
    rdi = v4968;

    // 0x180587bac: shr rdi, cl
    rdi = v4983;

    // 0x180587bb3: mov r12, qword ptr [r10]
    r12 = v2710;

    // 0x180587bbd: mov rcx, qword ptr [r10 + 0x80]
    rcx = v2049;

    // 0x180587bcb: mov rcx, qword ptr [r10 + 0x178]
    rcx = v2057;

    // 0x180587bff: mov rdx, qword ptr [rbp - 0x18]
    rdx = v2949;

    // 0x180587c1f: add r14, r9
    r14 = v4744;

    // 0x180587c22: mov rax, rdi
    rax = v5101;

    // 0x180587c40: imul rdi, rax
    rdi = v5139;

    // 0x180587c4e: mov r8, qword ptr [rbp - 0x78]
    r8 = v2792;

    // 0x180587c59: mov rcx, r8
    rcx = v5182;

    // 0x180587c60: mov rax, r8
    rax = v5182;

    // 0x180587c77: mov rcx, qword ptr [rbp - 0x70]
    rcx = v2794;

    // 0x180587c99: sub rax, r10
    rax = v5273;

    // 0x180587c9c: mov rdx, qword ptr [rbp - 0x58]
    rdx = v4716;

    // 0x180587ca0: mov r13, rdx
    r13 = v5289;

    // 0x180587cb1: mov r15, r13
    r15 = v5293;

    // 0x180587cc6: mov r8, rbx
    r8 = v3288;

    // 0x180587cde: xor rbx, rsi
    rbx = v5328;

    // 0x180587ce5: mov rcx, rbx
    rcx = v5337;

    // 0x180587cec: mov r14, rbx
    r14 = v5337;

    // 0x180587d15: mov rbx, qword ptr [rbp - 0x68]
    rbx = v3416;

    // 0x180587d21: add rax, rdi
    rax = v5211;

    // 0x180587d24: mov rsi, r14
    rsi = v5387;

    // 0x180587d2a: sub rsi, r10
    rsi = v5423;

    // 0x180587d2d: sub rsi, rcx
    rsi = v5431;

    // 0x180587d45: add rax, rcx
    rax = v5457;

    // 0x180587d48: sub rsi, rcx
    rsi = v5439;

    // 0x180587d5d: add rdi, rax
    rdi = v5469;

    // 0x180587d64: mov rcx, qword ptr [rbp - 0x30]
    rcx = v4879;

    // 0x180587d6b: mov rax, qword ptr [rbp - 0xe8]
    rax = v3966;

    // 0x180587d76: mov rdi, rcx
    rdi = v5518;

    // 0x180587d79: mov rax, qword ptr [rbp - 0xd0]
    rax = v4013;

    // 0x180587d80: imul rax, qword ptr [rbp - 0xf8]
    rax = v5546;

    // 0x180587d88: mov rsi, qword ptr [rbp - 0xd8]
    rsi = v4032;

    // 0x180587d8f: sub rsi, rax
    rsi = t9;

    // 0x180587d92: add rax, qword ptr [rbp - 0xe0]
    rax = t10;

    // 0x180587d99: mov rcx, rax
    rcx = v5562;

    // 0x180587da6: add rax, rcx
    rax = t11;

    // 0x180587da9: mov r14, qword ptr [rbp - 0x100]
    r14 = v3737;

    // 0x180587db4: add rax, rsi
    rax = v5574;

    // 0x180587dc9: mov rcx, qword ptr [rbp - 0x88]
    rcx = v5021;

    // 0x180587dd0: imul rdi, rcx
    rdi = t12;

    // 0x180587dd4: mov rax, rbx
    rax = v5405;

    // 0x180587dd7: or rax, qword ptr [rbp - 0x18]
    rax = v5246;

    // 0x180587ddb: mov rsi, qword ptr [rbp - 0x50]
    rsi = v5149;

    // 0x180587ddf: mov rbx, rsi
    rbx = v5626;

    // 0x180587de5: mov r10, rbx
    r10 = v5630;

    // 0x180587de8: or r10, rax
    r10 = v5637;

    // 0x180587deb: imul r10, rcx
    r10 = v5611;

    // 0x180587dfe: imul rdx, r10
    rdx = t13;

    // 0x180587e02: add rdx, rdi
    rdx = t14;

    // 0x180587e05: imul rcx, r12
    rcx = t15;

    // 0x180587e09: add rcx, qword ptr [rbp - 0x120]
    rcx = t16;

    // 0x180587e1a: imul r10, rdi
    r10 = t17;

    // 0x180587e1e: add r10, rcx
    r10 = t18;

    // 0x180587e25: add r10, rdx
    r10 = v5658;

    // 0x180587e28: mov r12, qword ptr [rbp - 0x30]
    r12 = v4879;

    // 0x180587e34: add r15, qword ptr [rbp - 0xc8]
    r15 = v3815;

    // 0x180587e49: add r9, r13
    r9 = v5727;

    // 0x180587e50: add r15, r9
    r15 = v5739;

    // 0x180587e53: sub r13, r9
    r13 = v5727;

    // 0x180587e56: add r8, r13
    r8 = v5751;

    // 0x180587e59: mov rdx, qword ptr [rbp - 0x98]
    rdx = v5077;

    // 0x180587e60: add r11, rdx
    r11 = v5767;

    // 0x180587e63: add r11, r13
    r11 = v5751;

    // 0x180587e6a: add r15, r8
    r15 = v5785;

    // 0x180587e6d: sub r11, r8
    r11 = v5777;

    // 0x180587e74: add r11, r15
    r11 = v5789;

    // 0x180587e7f: or rax, r14
    rax = v5582;

    // 0x180587e82: mov r14, qword ptr [rbp - 0xc0]
    r14 = v4399;

    // 0x180587e89: or rax, r14
    rax = v5835;

    // 0x180587e8c: or rax, rbx
    rax = v5630;

    // 0x180587e8f: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v5034;

    // 0x180587e96: sub rcx, rdx
    rcx = v5851;

    // 0x180587e99: imul rax, rcx
    rax = v5853;

    // 0x180587e9d: add rax, rdx
    rax = v5861;

    // 0x180587eb2: mov r12, qword ptr [rbp - 0xa8]
    r12 = v5060;

    // 0x180587eb9: mov rax, r12
    rax = v5886;

    // 0x180587ebf: mov rcx, rax
    rcx = v5890;

    // 0x180587ecc: mov rax, r12
    rax = v5886;

    // 0x180587ed3: add rdx, rax
    rdx = v5901;

    // 0x180587ed6: mov r15, qword ptr [rbp - 0xb0]
    r15 = v5047;

    // 0x180587ee1: add r11, rdx
    r11 = v5905;

    // 0x180587f05: mov rax, qword ptr [rbp - 0x60]
    rax = v2822;

    // 0x180587f23: mov rbx, qword ptr [rbp - 0x70]
    rbx = v2794;

    // 0x180587f32: mov rsi, rax
    rsi = v6049;

    // 0x180587f3c: mov r10, rax
    r10 = v6062;

    // 0x180587f3f: mov rdi, rdx
    rdi = v6063;

    // 0x180587f42: add rdi, rsi
    rdi = v6058;

    // 0x180587f4f: mov rsi, rdi
    rsi = v6071;

    // 0x180587f59: mov r9, rax
    r9 = v6087;

    // 0x180587f5c: mov r8, rdx
    r8 = v6088;

    // 0x180587f6d: add r8, rax
    r8 = v6098;

    // 0x180587f70: add r8, rsi
    r8 = v6083;

    // 0x180587f73: add r9, rcx
    r9 = v5895;

    // 0x180587f7f: mov rax, qword ptr [rbp - 0x110]
    rax = v2931;

    // 0x180587f86: mov rcx, rbx
    rcx = v6019;

    // 0x180587f90: mov rbx, qword ptr [rbp - 0x118]
    rbx = v3563;

    // 0x180587fb3: mov rax, r12
    rax = v5886;

    // 0x180587fb9: mov rcx, rax
    rcx = v6189;

    // 0x180587fbc: add rdx, rsi
    rdx = v6181;

    // 0x180587fbf: mov rax, r15
    rax = v5913;

    // 0x180587fc6: add rax, rdx
    rax = v6196;

    // 0x180587fc9: mov rsi, rax
    rsi = v6210;

    // 0x180587fde: mov rax, r10
    rax = v6067;

    // 0x180587fe4: add rdx, r13
    rdx = v6226;

    // 0x180587fe7: add rdx, rdi
    rdx = v6222;

    // 0x180587fea: add rax, rcx
    rax = v6194;

    // 0x180587ff8: add rax, r9
    rax = v6118;

    // 0x180587ffe: mov r12, qword ptr [rbp - 0x30]
    r12 = v4879;

    // 0x180588023: mov r8, r14
    r8 = v5835;

    // 0x180588034: sub rcx, rax
    rcx = v6333;

    // 0x180588037: mov rbx, qword ptr [rbp - 0x58]
    rbx = v4716;

    // 0x18058803b: imul rcx, rbx
    rcx = v6335;

    // 0x18058803f: add rcx, rax
    rcx = v6345;

    // 0x180588042: mov r14, qword ptr [rbp - 0x90]
    r14 = v5008;

    // 0x18058805a: mov r15, qword ptr [rbp - 0x50]
    r15 = v5149;

    // 0x18058805e: imul rax, r15
    rax = v6363;

    // 0x18058807e: mov r9, qword ptr [rbp - 0x78]
    r9 = v2792;

    // 0x180588082: add r8, r9
    r8 = v6389;

    // 0x180588098: mov r11, qword ptr [rbp - 0xb8]
    r11 = v5387;

    // 0x1805880a2: mov r9, qword ptr [rbp - 0x18]
    r9 = v5246;

    // 0x1805880ad: sub r11, r10
    r11 = v6441;

    // 0x1805880c0: add rax, r10
    rax = v6467;

    // 0x1805880d0: mov r11, qword ptr [rbp - 0x80]
    r11 = v3697;

    // 0x1805880d8: add rdx, rcx
    rdx = v6485;

    // 0x180588109: add rax, rdi
    rax = v6547;

    // 0x18058810c: imul rax, rbx
    rax = v6549;

    // 0x180588120: imul rcx, r15
    rcx = v6571;

    // 0x180588138: sub rdi, rdx
    rdi = v6583;

    // 0x18058814d: sub rdi, r9
    rdi = v6605;

    // 0x180588162: sub rdi, r10
    rdi = v6627;

    // 0x180588172: add r8, rdx
    r8 = v6677;

    // 0x180588175: add r8, r9
    r8 = v6685;

    // 0x180588178: add r8, r10
    r8 = v6693;

    // 0x18058817b: add r8, rdi
    r8 = v6701;

    // 0x180588196: pop rbp
    rbp = v2057;

    // 0x1809a7f12: mov rbp, rsp
    rbp = v6748;

    // 0x1809a7f1c: mov rsi, qword ptr [r12 + 0xc0]
    rsi = v2398;

    // 0x1809a7f28: mov r13, qword ptr [r12 + 0x1a0]
    r13 = v6528;

    // 0x1809a7f64: mov r8, rdx
    r8 = v6836;

    // 0x1809a7f6b: mov r9, qword ptr [r12 + 0x170]
    r9 = v5809;

    // 0x1809a7f7d: mov rax, r15
    rax = v6855;

    // 0x1809a7f90: imul rdx, r8
    rdx = v6875;

    // 0x1809a7fb3: mov r8, rax
    r8 = v6897;

    // 0x1809a7fb6: mov r10, rax
    r10 = v6897;

    // 0x1809a7fb9: xor r8, rsi
    r8 = v6912;

    // 0x1809a7fc0: mov rcx, r8
    rcx = v6925;

    // 0x1809a7fc7: mov rax, r8
    rax = v6925;

    // 0x1809a7fe5: mov rsi, r10
    rsi = v6916;

    // 0x1809a7fe8: mov r11, r10
    r11 = v6916;

    // 0x1809a7feb: xor rsi, rdx
    rsi = v6973;

    // 0x1809a7ff2: mov rcx, rsi
    rcx = v6986;

    // 0x1809a7ff9: mov r8, rsi
    r8 = v6986;

    // 0x1809a800d: mov r10, r8
    r10 = v7022;

    // 0x1809a8027: mov rsi, r11
    rsi = v6977;

    // 0x1809a802e: xor rsi, rax
    rsi = v7044;

    // 0x1809a8035: mov rcx, rsi
    rcx = v7066;

    // 0x1809a803c: mov r8, rsi
    r8 = v7066;

    // 0x1809a805a: add r14, qword ptr [r12 + 0xb8]
    r14 = t19;

    // 0x1809a8088: mov rsi, r11
    rsi = v6977;

    // 0x1809a808b: xor rsi, rdx
    rsi = v7166;

    // 0x1809a8092: mov rcx, rsi
    rcx = v7177;

    // 0x1809a8099: mov r8, rsi
    r8 = v7177;

    // 0x1809a80d6: add rax, qword ptr [r12 + 0x50]
    rax = v2234;

    // 0x1809a80e2: mov rax, qword ptr [r12]
    rax = v5499;

    // 0x1809a80ed: mov rax, qword ptr [r12 + 8]
    rax = v2059;

    // 0x1809a80f6: mov rax, qword ptr [r12 + 0x38]
    rax = v5531;

    // 0x1809a80ff: mov rax, qword ptr [r12 + 0x78]
    rax = v5588;

    // 0x1809a8108: mov rax, qword ptr [r12 + 0x80]
    rax = v5696;

    // 0x1809a8117: mov rax, qword ptr [r12 + 0xa0]
    rax = v2055;

    // 0x1809a8126: mov rax, qword ptr [r12 + 0xf0]
    rax = v2247;

    // 0x1809a8135: mov rax, qword ptr [r12 + 0x138]
    rax = v2053;

    // 0x1809a8141: mov rax, qword ptr [r12 + 0x198]
    rax = v6499;

    // 0x1809a815a: mov rdi, qword ptr [rax + rdi]
    rdi = v5077;

    // 0x1809a8186: mov rax, rdi
    rax = v7400;

    // 0x1809a818d: mov r13, r10
    r13 = v7404;

    // 0x1809a81b5: or rdx, r9
    rdx = v7504;

    // 0x1809a81bf: mov r9, r10
    r9 = v7404;

    // 0x1809a81f3: or rdx, rsi
    rdx = v7604;

    // 0x1809a8200: mov r8, qword ptr [rbp - 0x70]
    r8 = v6783;

    // 0x1809a822b: sub rsi, rdx
    rsi = v7665;

    // 0x1809a822e: mov rdi, qword ptr [rbp - 0x18]
    rdi = v6836;

    // 0x1809a8232: imul rsi, rdi
    rsi = v7667;

    // 0x1809a8236: imul rcx, rdi
    rcx = v7657;

    // 0x1809a8287: add rax, rsi
    rax = v7781;

    // 0x1809a829f: mov rsi, rax
    rsi = v7803;

    // 0x1809a82a2: mov rdi, rax
    rdi = v7803;

    // 0x1809a82c1: or rcx, r13
    rcx = v7876;

    // 0x1809a82fa: or rcx, r8
    rcx = v7969;

    // 0x1809a8304: mov rax, r15
    rax = v7983;

    // 0x1809a8307: sub rax, rcx
    rax = v7985;

    // 0x1809a830a: mov rsi, rax
    rsi = v7987;

    // 0x1809a830d: mov r12, qword ptr [rbp - 0x18]
    r12 = v6836;

    // 0x1809a8311: imul rsi, r12
    rsi = v7995;

    // 0x1809a8315: sub r14, rcx
    r14 = v7115;

    // 0x1809a8318: sub r14, rsi
    r14 = t20;

    // 0x1809a8325: add rdi, r14
    rdi = t21;

    // 0x1809a8328: add rcx, rsi
    rcx = v7999;

    // 0x1809a832b: mov r14, qword ptr [rbp - 0x10]
    r14 = v7732;

    // 0x1809a8333: add rcx, rdi
    rcx = v8029;

    // 0x1809a8343: mov r13, qword ptr [rbp - 0x70]
    r13 = v6783;

    // 0x1809a834e: mov r11, r9
    r11 = v8070;

    // 0x1809a835b: sub rax, rdi
    rax = v8085;

    // 0x1809a836e: imul r10d, dword ptr [rbp - 0x38], 0x67ed8559
    r10 = t22;

    // 0x1809a837e: lea edi, [rdx + r10]
    rdi = t22;

    // 0x1809a8382: mov r8d, edi
    r8 = t22;

    // 0x1809a8385: sub edi, ebx
    rdi = t22;

    // 0x1809a838c: mov r9d, r10d
    r9 = t22;

    // 0x1809a8396: and r9d, ebx
    r9 = t23;

    // 0x1809a8399: and r8d, ebx
    r8 = t24;

    // 0x1809a839c: and edi, ebx
    rdi = t25;

    // 0x1809a83a5: mov ebx, r10d
    rbx = t22;

    // 0x1809a83a8: shr ebx, 0x12
    rbx = t26;

    // 0x1809a83b8: adc bx, dx
    rbx = t27;

    // 0x1809a83bb: sub ebx, esi
    rbx = t28;

    // 0x1809a83bd: shl ebx, 0x12
    rbx = t29;

    // 0x1809a83c0: or ebx, edi
    rbx = t30;

    // 0x1809a83cb: sub edx, ebx
    rdx = t31;

    // 0x1809a83cd: add edx, 0xa609c00b
    rdx = t32;

    // 0x1809a83d7: add edx, ebx
    rdx = t30;

    // 0x1809a83f0: mov rcx, qword ptr [rbp - 0x20]
    rcx = v6770;

    // 0x1809a83fa: mov r8, rcx
    r8 = v8341;

    // 0x1809a840a: mov rbx, qword ptr [rbp - 0x68]
    rbx = v7238;

    // 0x1809a8412: mov rdx, r15
    rdx = v7983;

    // 0x1809a8418: mov rax, rdx
    rax = v8377;

    // 0x1809a841b: mov r15, rdx
    r15 = v8377;

    // 0x1809a841e: sub rax, rcx
    rax = v8385;

    // 0x1809a8421: add rcx, rdi
    rcx = v8337;

    // 0x1809a8424: imul rax, r12
    rax = v8389;

    // 0x1809a8428: mov r11, qword ptr [rbp - 0x78]
    r11 = v7294;

    // 0x1809a845b: mov r8, qword ptr [rbp - 0x48]
    r8 = v6977;

    // 0x1809a845f: xor r8, rax
    r8 = v8453;

    // 0x1809a8466: mov rcx, r8
    rcx = v8464;

    // 0x1809a846d: mov rsi, r8
    rsi = v8464;

    // 0x1809a8477: add rdi, rdx
    rdi = v8337;

    // 0x1809a847a: sub r15, rdx
    r15 = v8387;

    // 0x1809a8484: mov r8, rsi
    r8 = v8516;

    // 0x1809a8491: mov r14, qword ptr [rbp - 0x28]
    r14 = v7803;

    // 0x1809a8495: mov rsi, r14
    rsi = v8524;

    // 0x1809a8498: xor rsi, rax
    rsi = v8522;

    // 0x1809a849f: mov rcx, rsi
    rcx = v8535;

    // 0x1809a84a6: mov rdx, rsi
    rdx = v8535;

    // 0x1809a84b4: mov r10, r8
    r10 = v8564;

    // 0x1809a84cc: mov r8, r14
    r8 = v8524;

    // 0x1809a84cf: xor r8, rsi
    r8 = v8595;

    // 0x1809a84d6: mov rcx, r8
    rcx = v8606;

    // 0x1809a84dd: mov rax, r8
    rax = v8606;

    // 0x1809a8508: mov rsi, r14
    rsi = v8524;

    // 0x1809a850b: xor rsi, rdx
    rsi = v8662;

    // 0x1809a8512: mov rcx, rsi
    rcx = v8673;

    // 0x1809a8519: mov r9, rsi
    r9 = v8673;

    // 0x1809a853a: imul r15, r12
    r15 = v8501;

    // 0x1809a8563: sub rdx, rsi
    rdx = v8767;

    // 0x1809a8566: imul rdx, r9
    rdx = v8769;

    // 0x1809a857a: mov r9, r14
    r9 = v8524;

    // 0x1809a857d: xor r9, r8
    r9 = v8790;

    // 0x1809a8584: mov rcx, r9
    rcx = v8801;

    // 0x1809a858b: mov r10, r9
    r10 = v8801;

    // 0x1809a85b6: mov r10, r8
    r10 = v8872;

    // 0x1809a85c3: mov r9, r14
    r9 = v8524;

    // 0x1809a85c6: xor r9, r8
    r9 = v8876;

    // 0x1809a85cd: mov rcx, r9
    rcx = v8887;

    // 0x1809a85d4: mov rbx, r9
    rbx = v8887;

    // 0x1809a85fa: add rdx, rsi
    rdx = v8777;

    // 0x1809a85fd: mov rcx, rbx
    rcx = v8947;

    // 0x1809a8614: add r12, rdx
    r12 = v8965;

    // 0x1809a8621: mov r14, qword ptr [rbp - 0x40]
    r14 = v7372;

    // 0x1809a8625: mov rsi, r14
    rsi = v9007;

    // 0x1809a8628: xor rsi, rdx
    rsi = t33;

    // 0x1809a862b: imul rsi, rdx
    rsi = t34;

    // 0x1809a862f: mov rcx, rsi
    rcx = v9018;

    // 0x1809a8632: shr rcx, 0x3c
    rcx = t35;

    // 0x1809a8636: mov r9, rsi
    r9 = v9018;

    // 0x1809a8639: shr r9, 0x20
    r9 = t36;

    // 0x1809a863d: shr r9, cl
    r9 = t37;

    // 0x1809a864a: mov r10, r14
    r10 = v9007;

    // 0x1809a864d: xor r10, r8
    r10 = t38;

    // 0x1809a8650: imul r10, r8
    r10 = t39;

    // 0x1809a8654: mov rcx, r10
    rcx = v9058;

    // 0x1809a8657: shr rcx, 0x3c
    rcx = t40;

    // 0x1809a865b: mov rbx, r10
    rbx = v9058;

    // 0x1809a865e: shr rbx, 0x20
    rbx = t41;

    // 0x1809a8662: shr rbx, cl
    rbx = t42;

    // 0x1809a8665: xor r9, rsi
    r9 = t43;

    // 0x1809a8668: imul r9, rdx
    r9 = t44;

    // 0x1809a866c: xor rbx, r10
    rbx = t45;

    // 0x1809a866f: imul rbx, r8
    rbx = t46;

    // 0x1809a8673: xor rbx, r9
    rbx = t47;

    // 0x1809a8680: xor rsi, rbx
    rsi = t48;

    // 0x1809a868d: mov r8, r14
    r8 = v9007;

    // 0x1809a8690: xor r8, rdx
    r8 = t49;

    // 0x1809a8693: imul r8, rdx
    r8 = t50;

    // 0x1809a8697: mov rcx, r8
    rcx = v9136;

    // 0x1809a869a: shr rcx, 0x3c
    rcx = t51;

    // 0x1809a869e: mov r10, r8
    r10 = v9136;

    // 0x1809a86a1: shr r10, 0x20
    r10 = t52;

    // 0x1809a86a5: shr r10, cl
    r10 = t53;

    // 0x1809a86a8: xor r10, r8
    r10 = t54;

    // 0x1809a86ab: imul r10, rdx
    r10 = t55;

    // 0x1809a86af: xor r10, r9
    r10 = t56;

    // 0x1809a86bc: xor rcx, r10
    rcx = t57;

    // 0x1809a86c2: mov rax, qword ptr [rbp - 0x10]
    rax = v7732;

    // 0x1809a86e1: or rcx, rsi
    rcx = t58;

    // 0x1809a86e4: sete bl
    rbx = t59;

    // 0x1809a86f1: mov r8, r14
    r8 = v9007;

    // 0x1809a86f4: xor r8, rsi
    r8 = t60;

    // 0x1809a86f7: imul r8, rsi
    r8 = t61;

    // 0x1809a86fb: mov rcx, r8
    rcx = v9250;

    // 0x1809a86fe: shr rcx, 0x3c
    rcx = t62;

    // 0x1809a8702: mov r10, r8
    r10 = v9250;

    // 0x1809a8705: shr r10, 0x20
    r10 = t63;

    // 0x1809a8709: shr r10, cl
    r10 = t64;

    // 0x1809a8712: xor r10, r8
    r10 = t65;

    // 0x1809a8715: imul r10, rsi
    r10 = t66;

    // 0x1809a8719: xor r10, r9
    r10 = t67;

    // 0x1809a872b: sete sil
    rsi = t68;

    // 0x1809a872f: mov r10, rsi
    r10 = v9332;

    // 0x1809a873c: mov r8, r14
    r8 = v9007;

    // 0x1809a873f: xor r8, rdi
    r8 = t69;

    // 0x1809a8742: imul r8, rdi
    r8 = t70;

    // 0x1809a8746: mov rcx, r8
    rcx = v9347;

    // 0x1809a8749: shr rcx, 0x3c
    rcx = t71;

    // 0x1809a874d: mov rsi, r8
    rsi = v9347;

    // 0x1809a8750: shr rsi, 0x20
    rsi = t72;

    // 0x1809a8754: shr rsi, cl
    rsi = t73;

    // 0x1809a875d: mov rax, r10
    rax = v9378;

    // 0x1809a8764: xor rsi, r8
    rsi = t74;

    // 0x1809a8767: imul rsi, rdi
    rsi = t75;

    // 0x1809a876b: xor rsi, r9
    rsi = t76;

    // 0x1809a876e: sub rsi, r12
    rsi = t77;

    // 0x1809a8771: sub rsi, rdx
    rsi = v9416;

    // 0x1809a877e: mov rbx, qword ptr [rbp - 0x80]
    rbx = v6851;

    // 0x1809a8782: mov r10, rbx
    r10 = v9434;

    // 0x1809a8785: xor r10, r8
    r10 = v9432;

    // 0x1809a878c: mov rcx, r10
    rcx = v9445;

    // 0x1809a8793: mov r9, r10
    r9 = v9445;

    // 0x1809a87a7: add rdi, rsi
    rdi = t78;

    // 0x1809a87bb: mov r8, rbx
    r8 = v9434;

    // 0x1809a87be: mov r14, rbx
    r14 = v9434;

    // 0x1809a87c1: xor r8, rsi
    r8 = v9495;

    // 0x1809a87c8: mov rcx, r8
    rcx = v9508;

    // 0x1809a87cf: mov r10, r8
    r10 = v9508;

    // 0x1809a87fa: mov r9, rbx
    r9 = v9434;

    // 0x1809a87fd: xor r9, rsi
    r9 = v9564;

    // 0x1809a8804: mov rcx, r9
    rcx = v9575;

    // 0x1809a880b: mov rbx, r9
    rbx = v9575;

    // 0x1809a8834: add rsi, r12
    rsi = v8997;

    // 0x1809a8837: mov r11, qword ptr [rbp - 0xa0]
    r11 = v8070;

    // 0x1809a8841: mov rax, r13
    rax = v8060;

    // 0x1809a8863: add rsi, rbx
    rsi = v9668;

    // 0x1809a887a: mov r11, r14
    r11 = v9499;

    // 0x1809a887d: xor r14, r9
    r14 = v9706;

    // 0x1809a8884: mov rcx, r14
    rcx = v9717;

    // 0x1809a888b: mov r15, r14
    r15 = v9717;

    // 0x1809a88c4: mov r14, r11
    r14 = v9708;

    // 0x1809a88c7: xor r14, r8
    r14 = v9792;

    // 0x1809a88ce: mov rcx, r14
    rcx = v9803;

    // 0x1809a88d5: mov r15, r14
    r15 = v9803;

    // 0x1809a88ec: sub r15, rdx
    r15 = v9850;

    // 0x1809a88ef: sub r15, rdi
    r15 = v9858;

    // 0x1809a88f2: sub r15, rbx
    r15 = v9866;

    // 0x1809a8906: add rcx, rsi
    rcx = v9682;

    // 0x1809a8909: mov r11, rcx
    r11 = v9896;

    // 0x1809a891a: mov r8, rax
    r8 = v9649;

    // 0x1809a8920: mov rdx, qword ptr [rbp - 0x60]
    rdx = v7307;

    // 0x1809a8924: sub rdx, rcx
    rdx = t79;

    // 0x1809a8931: add rax, rdx
    rax = t80;

    // 0x1809a8934: mov rbx, qword ptr [rbp - 0x30]
    rbx = v8110;

    // 0x1809a893b: or rbx, qword ptr [rbp - 0x50]
    rbx = v7702;

    // 0x1809a893f: or r9, r13
    r9 = v9676;

    // 0x1809a894f: or rbx, qword ptr [rbp - 0x10]
    rbx = v9957;

    // 0x1809a8953: or rbx, r9
    rbx = v9981;

    // 0x1809a8963: mov rdi, qword ptr [rbp - 0xa8]
    rdi = v8131;

    // 0x1809a896a: mov esi, edi
    rsi = t22;

    // 0x1809a896c: shl esi, cl
    rsi = t81;

    // 0x1809a896e: imul rax, rbx
    rax = v9940;

    // 0x1809a8972: add rdx, rax
    rdx = t82;

    // 0x1809a8975: xor esi, edi
    rsi = t83;

    // 0x1809a897a: mov rdi, r8
    rdi = v9919;

    // 0x1809a8983: mov r10d, esi
    r10 = t83;

    // 0x1809a8986: shr r10d, cl
    r10 = t84;

    // 0x1809a8989: xor r10d, esi
    r10 = t85;

    // 0x1809a89b2: mov esi, r10d
    rsi = t85;

    // 0x1809a89b5: shl esi, cl
    rsi = t86;

    // 0x1809a89b7: xor esi, r10d
    rsi = t87;

    // 0x1809a89ba: mov rcx, qword ptr [rbp - 0x88]
    rcx = v6293;

    // 0x1809a89c4: rol esi, 3
    rsi = t88;

    // 0x1809a89d5: imul rbx, rsi
    rbx = t89;

    // 0x1809a89e3: imul rdx, rsi
    rdx = t90;

    // 0x1809a89f4: add rsi, rdx
    rsi = t91;

    // 0x1809a89f7: mov rcx, qword ptr [rbp - 0x68]
    rcx = v7238;

    // 0x1809a89ff: add rbx, rsi
    rbx = v10187;

    // 0x1809a8a02: sub rdx, rsi
    rdx = v10193;

    // 0x1809a8a05: mov rax, qword ptr [rbp - 0x28]
    rax = v7803;

    // 0x1809a8a09: add rax, rdx
    rax = v10229;

    // 0x1809a8a0c: mov r13, qword ptr [rbp - 0x38]
    r13 = v7320;

    // 0x1809a8a10: add r13, rdx
    r13 = t92;

    // 0x1809a8a13: add rdx, qword ptr [rbp - 0x78]
    rdx = t93;

    // 0x1809a8a17: mov rsi, qword ptr [rbp - 0x20]
    rsi = v8749;

    // 0x1809a8a1b: imul rax, rsi
    rax = v10239;

    // 0x1809a8a1f: add rbx, rax
    rbx = t94;

    // 0x1809a8a22: sub r13, rax
    r13 = t95;

    // 0x1809a8a25: sub rdx, rax
    rdx = t96;

    // 0x1809a8a40: add r8, rax
    r8 = v10301;

    // 0x1809a8a43: imul r8, rsi
    r8 = v10303;

    // 0x1809a8a57: mov r11, qword ptr [rbp - 0xb0]
    r11 = v8918;

    // 0x1809a8a66: sub rax, rcx
    rax = v10315;

    // 0x1809a8a76: mov rdi, qword ptr [rbp - 0x18]
    rdi = v9213;

    // 0x1809a8a7e: sub rax, r15
    rax = v10350;

    // 0x1809a8a8e: mov rcx, qword ptr [rbp - 0x10]
    rcx = v9378;

    // 0x1809a8a96: sub rax, r12
    rax = v10374;

    // 0x1809a8aa6: mov rax, rsi
    rax = v10408;

    // 0x1809a8aa9: mov r14, qword ptr [rbp - 0xb8]
    r14 = v7385;

    // 0x1809a8ab0: mov r10, qword ptr [rbp - 0xc0]
    r10 = v7346;

    // 0x1809a8ab7: sub r14, r10
    r14 = t97;

    // 0x1809a8ac6: or r9, rcx
    r9 = v10392;

    // 0x1809a8ac9: mov rax, r13
    rax = v10279;

    // 0x1809a8ad0: add rbx, rax
    rbx = v10271;

    // 0x1809a8ad3: sub rdx, rax
    rdx = v10287;

    // 0x1809a8ad6: sub r13, rax
    r13 = v10279;

    // 0x1809a8add: mov rsi, rdi
    rsi = v10368;

    // 0x1809a8ae0: add rbx, rdx
    rbx = v10462;

    // 0x1809a8ae3: sub r13, rdx
    r13 = v10478;

    // 0x1809a8aea: add r13, rbx
    r13 = v10492;

    // 0x1809a8aed: mov rbx, qword ptr [rbp - 0x88]
    rbx = v6293;

    // 0x1809a8af8: mov rax, qword ptr [rbp - 0x30]
    rax = v8110;

    // 0x1809a8aff: mov r13, qword ptr [rbp - 0xc8]
    r13 = v7333;

    // 0x1809a8b06: sub r13, r10
    r13 = t98;

    // 0x1809a8b0f: or rax, r11
    rax = v10333;

    // 0x1809a8b16: mov rcx, qword ptr [rbp - 0x50]
    rcx = v10103;

    // 0x1809a8b1a: sub rcx, r10
    rcx = t99;

    // 0x1809a8b1d: sub rcx, rax
    rcx = v10574;

    // 0x1809a8b20: mov rdi, rcx
    rdi = v10582;

    // 0x1809a8b2d: add rcx, rdi
    rcx = t100;

    // 0x1809a8b30: sub r13, rax
    r13 = v10544;

    // 0x1809a8b33: add rax, r10
    rax = v10420;

    // 0x1809a8b36: mov rdx, r10
    rdx = v10420;

    // 0x1809a8b3d: add rax, rcx
    rax = v10610;

    // 0x1809a8b40: sub r13, rcx
    r13 = v10602;

    // 0x1809a8b47: add r13, rax
    r13 = v10624;

    // 0x1809a8b4a: mov r10, rbx
    r10 = v10520;

    // 0x1809a8b54: add r14, rdx
    r14 = v10618;

    // 0x1809a8b68: mov rdi, qword ptr [rbp - 0x80]
    rdi = v6851;

    // 0x1809a8b6c: sub rax, rdi
    rax = v10684;

    // 0x1809a8b7d: mov rsi, qword ptr [rbp - 0x68]
    rsi = v7238;

    // 0x1809a8b8f: sub rdx, rax
    rdx = v10708;

    // 0x1809a8b92: add rax, rdi
    rax = v10686;

    // 0x1809a8b97: mov r13, qword ptr [rbp - 0xd0]
    r13 = v7359;

    // 0x1809a8b9e: sub r13, rdi
    r13 = v10728;

    // 0x1809a8ba1: imul r13, qword ptr [rbp - 0x60]
    r13 = v10730;

    // 0x1809a8ba6: add r13, rdi
    r13 = v10738;

    // 0x1809a8bba: mov r13, qword ptr [rbp - 0x90]
    r13 = v7281;

    // 0x1809a8bcc: mov rsi, qword ptr [rbp - 0x48]
    rsi = v8947;

    // 0x1809a8bd3: sub rsi, rdi
    rsi = v10787;

    // 0x1809a8be7: or r11, qword ptr [rbp - 0x20]
    r11 = v8749;

    // 0x1809a8beb: add rcx, rdx
    rcx = v10710;

    // 0x1809a8bee: imul rcx, r11
    rcx = v10824;

    // 0x1809a8bf2: or r9, qword ptr [rbp - 0x18]
    r9 = v9213;

    // 0x1809a8bfd: add rax, rcx
    rax = v10832;

    // 0x1809a8c0d: add rcx, rdx
    rcx = v10851;

    // 0x1809a8c21: add rax, rdi
    rax = v10892;

    // 0x1809a8c24: add rax, rbx
    rax = v10894;

    // 0x1809a8c49: add r8, qword ptr [rbp - 0x28]
    r8 = v10942;

    // 0x1809a8c4d: add r8, r15
    r8 = v10950;

    // 0x1809a8c50: add r8, r12
    r8 = v10958;

    // 0x1809a8c53: add r8, qword ptr [rbp - 0x38]
    r8 = v10966;

    // 0x1809a8c68: mov r12, r10
    r12 = v10652;

    // 0x1809a8c72: pop rbp
    rbp = v6743;

    // 0x1803c1d96: mov rsp, r12
    rsp = v11000;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v10039;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v10512;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v10644;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v10665;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v2051;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v10742;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = 0x600000000400;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v2058;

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
    rax = v10873;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v5865;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x18019f203: mov rdi, rcx
    rdi = v11042;

    // 0x18019f210: mov r8, rcx
    r8 = v11042;

    // 0x18019f213: imul r8, rax
    r8 = t101;

    // 0x18019f217: mov r14, r8
    r14 = v11180;

    // 0x18019f21a: shr r14, 0x20
    r14 = t102;

    // 0x18019f21e: mov rcx, r8
    rcx = v11180;

    // 0x18019f221: shr rcx, 0x3c
    rcx = t103;

    // 0x18019f225: shr r14, cl
    r14 = t104;

    // 0x18019f228: mov rsi, rdx
    rsi = v11044;

    // 0x18019f22b: xor r14, r8
    r14 = t105;

    // 0x18019f22e: imul r14, rax
    r14 = t106;

    // 0x18019f232: xor r14, rdi
    r14 = t107;

    // 0x18019f23f: imul rax, r14
    rax = t108;

    // 0x18019f24a: neg rax
    rax = t109;

    // 0x18019f24d: mov rcx, qword ptr [rcx + rax]
    rcx = 0x0;

    // 0x18019f25b: imul rax, r14
    rax = t110;

    // 0x18019f266: neg rax
    rax = t111;

    // 0x18019f269: mov rbx, qword ptr [rdx + rax]
    rbx = 0x0;

    // 0x18019f277: imul rax, r14
    rax = t112;

    // 0x18019f282: neg rax
    rax = t113;

    // 0x18019f285: mov rdx, qword ptr [rdx + rax]
    rdx = 0x0;

    // 0x18019f293: imul rax, r14
    rax = t114;

    // 0x18019f2a1: xor r8, rdi
    r8 = t115;

    // 0x18019f2a4: xor r8, rax
    r8 = t116;

    // 0x18019f2b1: imul rax, r14
    rax = t117;

    // 0x18019f2bc: sub r9, rax
    r9 = t118;

    // 0x18019f2bf: call r9
    rsp = 0x7fff001fefa8;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t119;
    *(uint8_t*)0x7fff001fee4e = t120;
    *(uint8_t*)0x7fff001fee4d = t121;
    *(uint8_t*)0x7fff001fee4c = t122;
    *(uint8_t*)0x7fff001fee4b = t123;
    *(uint8_t*)0x7fff001fee4a = t124;
    *(uint8_t*)0x7fff001fee49 = t125;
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
    *(uint8_t*)0x7fff001fee7f = t126;
    *(uint8_t*)0x7fff001fee7e = t127;
    *(uint8_t*)0x7fff001fee7d = t128;
    *(uint8_t*)0x7fff001fee7c = t129;
    *(uint8_t*)0x7fff001fee7b = t130;
    *(uint8_t*)0x7fff001fee7a = t131;
    *(uint8_t*)0x7fff001fee79 = t132;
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
    *(uint8_t*)0x7fff001fee27 = t133;
    *(uint8_t*)0x7fff001fee26 = t134;
    *(uint8_t*)0x7fff001fee25 = t135;
    *(uint8_t*)0x7fff001fee24 = t136;
    *(uint8_t*)0x7fff001fee23 = t137;
    *(uint8_t*)0x7fff001fee22 = t138;
    *(uint8_t*)0x7fff001fee21 = t139;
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
    *(uint8_t*)0x7fff001feebf = t140;
    *(uint8_t*)0x7fff001feebe = t141;
    *(uint8_t*)0x7fff001feebd = t142;
    *(uint8_t*)0x7fff001feebc = t143;
    *(uint8_t*)0x7fff001feebb = t144;
    *(uint8_t*)0x7fff001feeba = t145;
    *(uint8_t*)0x7fff001feeb9 = t146;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t147;
    *(uint8_t*)0x7fff001feec6 = t148;
    *(uint8_t*)0x7fff001feec5 = t149;
    *(uint8_t*)0x7fff001feec4 = t150;
    *(uint8_t*)0x7fff001feec3 = t151;
    *(uint8_t*)0x7fff001feec2 = t152;
    *(uint8_t*)0x7fff001feec1 = t153;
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
    *(uint8_t*)0x7fff001feee7 = t154;
    *(uint8_t*)0x7fff001feee6 = t155;
    *(uint8_t*)0x7fff001feee5 = t156;
    *(uint8_t*)0x7fff001feee4 = t157;
    *(uint8_t*)0x7fff001feee3 = t158;
    *(uint8_t*)0x7fff001feee2 = t159;
    *(uint8_t*)0x7fff001feee1 = t160;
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
    *(uint8_t*)0x7fff001feeff = t161;
    *(uint8_t*)0x7fff001feefe = t162;
    *(uint8_t*)0x7fff001feefd = t163;
    *(uint8_t*)0x7fff001feefc = t164;
    *(uint8_t*)0x7fff001feefb = t165;
    *(uint8_t*)0x7fff001feefa = t166;
    *(uint8_t*)0x7fff001feef9 = t167;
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
    *(uint8_t*)0x7fff001fef0f = t168;
    *(uint8_t*)0x7fff001fef0e = t169;
    *(uint8_t*)0x7fff001fef0d = t170;
    *(uint8_t*)0x7fff001fef0c = t171;
    *(uint8_t*)0x7fff001fef0b = t172;
    *(uint8_t*)0x7fff001fef0a = t173;
    *(uint8_t*)0x7fff001fef09 = t174;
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
    *(uint8_t*)0x7fff001fef37 = t175;
    *(uint8_t*)0x7fff001fef36 = t176;
    *(uint8_t*)0x7fff001fef35 = t177;
    *(uint8_t*)0x7fff001fef34 = t178;
    *(uint8_t*)0x7fff001fef33 = t179;
    *(uint8_t*)0x7fff001fef32 = t180;
    *(uint8_t*)0x7fff001fef31 = t181;
    *(uint64_t*)0x7fff001fef30 = v2247;

    // 0x1803901d6: mov qword ptr [rsp + 0x100], r12
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x60;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x4;
    *(uint64_t*)0x7fff001fef38 = 0x600000000400;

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
    *(uint8_t*)0x7fff001fef67 = t182;
    *(uint8_t*)0x7fff001fef66 = t183;
    *(uint8_t*)0x7fff001fef65 = t184;
    *(uint8_t*)0x7fff001fef64 = t185;
    *(uint8_t*)0x7fff001fef63 = t186;
    *(uint8_t*)0x7fff001fef62 = t187;
    *(uint8_t*)0x7fff001fef61 = t188;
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
    *(uint8_t*)0x7fff001fef7f = t189;
    *(uint8_t*)0x7fff001fef7e = t190;
    *(uint8_t*)0x7fff001fef7d = t191;
    *(uint8_t*)0x7fff001fef7c = t192;
    *(uint8_t*)0x7fff001fef7b = t193;
    *(uint8_t*)0x7fff001fef7a = t194;
    *(uint8_t*)0x7fff001fef79 = t195;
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
    *(uint8_t*)0x7fff001fefbf = t196;
    *(uint8_t*)0x7fff001fefbe = t197;
    *(uint8_t*)0x7fff001fefbd = t198;
    *(uint8_t*)0x7fff001fefbc = t199;
    *(uint8_t*)0x7fff001fefbb = t200;
    *(uint8_t*)0x7fff001fefba = t201;
    *(uint8_t*)0x7fff001fefb9 = t202;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803fe76d: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1808facfd: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1808fad0e: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x18058744d: push rbp
    *(uint8_t*)0x7fff001fee37 = t196;
    *(uint8_t*)0x7fff001fee36 = t197;
    *(uint8_t*)0x7fff001fee35 = t198;
    *(uint8_t*)0x7fff001fee34 = t199;
    *(uint8_t*)0x7fff001fee33 = t200;
    *(uint8_t*)0x7fff001fee32 = t201;
    *(uint8_t*)0x7fff001fee31 = t202;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x18058747e: cmp r15, rax
    *(bytes<0>*)<sym> = 0x1e3baa334f244796;

    // 0x180587487: mov qword ptr [rbp - 0x60], rcx
    *(uint64_t*)0x7fff001fedd0 = v2822;

    // 0x1805874be: cmp r15, rsi
    *(bytes<0>*)<sym> = 0xc1052ca73f9da330;

    // 0x1805874cd: mov qword ptr [rbp - 0x120], rsi
    *(uint8_t*)0x7fff001fed17 = t203;
    *(uint8_t*)0x7fff001fed16 = t204;
    *(uint8_t*)0x7fff001fed15 = t205;
    *(uint8_t*)0x7fff001fed14 = t206;
    *(uint8_t*)0x7fff001fed13 = t207;
    *(uint8_t*)0x7fff001fed12 = t208;
    *(uint8_t*)0x7fff001fed11 = t209;
    *(uint64_t*)0x7fff001fed10 = v2890;

    // 0x1805874ed: mov qword ptr [rbp - 0x18], r10
    *(uint64_t*)0x7fff001fee18 = v2949;

    // 0x1805874fb: cmp r15, rax
    *(bytes<0>*)<sym> = 0xc9df1b8917e4c157;

    // 0x18058750e: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xc9df1b8917e4c158;

    // 0x180587514: mov dword ptr [rbp - 0x10], eax
    *(uint32_t*)0x7fff001fee20 = 0x0;

    // 0x18058757f: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0xf278670eff32740;

    // 0x180587594: mov qword ptr [rbp - 0x78], r9
    *(uint64_t*)0x7fff001fedb8 = v2792;

    // 0x1805875c7: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xc66881ca3b0613fd;

    // 0x18058760b: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xd4762aed9eee6a06;

    // 0x18058761a: mov byte ptr [rbp - 7], r10b
    *(uint8_t*)0x7fff001fee29 = 0x0;

    // 0x180587686: mov qword ptr [rbp - 0x68], r10
    *(uint64_t*)0x7fff001fedc8 = v3416;

    // 0x18058768d: mov qword ptr [rbp - 0x110], r14
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v2931;

    // 0x1805876a4: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0xa4c45c2fc1c329b8;

    // 0x1805876aa: mov byte ptr [rbp - 6], al
    *(uint8_t*)0x7fff001fee2a = 0x0;

    // 0x1805876dc: mov qword ptr [rbp - 0x28], r11
    *(uint64_t*)0x7fff001fee08 = v3394;

    // 0x1805876ec: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x5b7f4004dc456891;

    // 0x1805876f6: mov qword ptr [rbp - 0x118], rsi
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v3563;

    // 0x18058773e: cmp r8, rsi
    *(bytes<0>*)<sym> = 0xd52b7afd14f15491;

    // 0x180587744: mov qword ptr [rbp - 0x70], r15
    *(uint64_t*)0x7fff001fedc0 = v2794;

    // 0x180587754: mov dword ptr [rbp - 0x44], edi
    *(uint32_t*)0x7fff001fedec = 0x0;

    // 0x180587760: mov qword ptr [rbp - 0x80], rax
    *(uint64_t*)0x7fff001fedb0 = v3697;

    // 0x18058776e: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v3724;

    // 0x180587775: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v3737;

    // 0x18058777f: mov qword ptr [rbp - 0xf8], rsi
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v3755;

    // 0x180587845: mov qword ptr [rbp - 0xe8], r11
    *(uint8_t*)0x7fff001fed4f = t210;
    *(uint8_t*)0x7fff001fed4e = t211;
    *(uint8_t*)0x7fff001fed4d = t212;
    *(uint8_t*)0x7fff001fed4c = t213;
    *(uint8_t*)0x7fff001fed4b = t214;
    *(uint8_t*)0x7fff001fed4a = t215;
    *(uint8_t*)0x7fff001fed49 = t216;
    *(uint64_t*)0x7fff001fed48 = v3966;

    // 0x180587859: mov qword ptr [rbp - 0xe0], rdx
    *(uint8_t*)0x7fff001fed57 = 0xf1;
    *(uint8_t*)0x7fff001fed56 = 0xad;
    *(uint8_t*)0x7fff001fed55 = 0x17;
    *(uint8_t*)0x7fff001fed54 = 0xc8;
    *(uint8_t*)0x7fff001fed53 = 0xab;
    *(uint8_t*)0x7fff001fed52 = 0xa5;
    *(uint8_t*)0x7fff001fed51 = 0xf7;
    *(uint64_t*)0x7fff001fed50 = v3983;

    // 0x180587875: mov qword ptr [rbp - 0xd0], rdx
    *(uint8_t*)0x7fff001fed67 = t217;
    *(uint8_t*)0x7fff001fed66 = t218;
    *(uint8_t*)0x7fff001fed65 = t219;
    *(uint8_t*)0x7fff001fed64 = t220;
    *(uint8_t*)0x7fff001fed63 = t221;
    *(uint8_t*)0x7fff001fed62 = t222;
    *(uint8_t*)0x7fff001fed61 = t223;
    *(uint64_t*)0x7fff001fed60 = v4013;

    // 0x180587884: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = t224;
    *(uint8_t*)0x7fff001fed5e = t225;
    *(uint8_t*)0x7fff001fed5d = t226;
    *(uint8_t*)0x7fff001fed5c = t227;
    *(uint8_t*)0x7fff001fed5b = t228;
    *(uint8_t*)0x7fff001fed5a = t229;
    *(uint8_t*)0x7fff001fed59 = t230;
    *(uint64_t*)0x7fff001fed58 = v4032;

    // 0x180587891: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = 0xb4;
    *(uint8_t*)0x7fff001fed2e = 0x62;
    *(uint8_t*)0x7fff001fed2d = 0x90;
    *(uint8_t*)0x7fff001fed2c = 0x7b;
    *(uint8_t*)0x7fff001fed2b = 0x12;
    *(uint8_t*)0x7fff001fed2a = 0x87;
    *(uint8_t*)0x7fff001fed29 = 0x5c;
    *(uint64_t*)0x7fff001fed28 = v4053;

    // 0x1805878b4: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xe61a8d8e7f08184;

    // 0x1805878ba: mov dword ptr [rbp - 0x40], edx
    *(uint32_t*)0x7fff001fedf0 = 0x0;

    // 0x1805878c7: mov qword ptr [rbp - 0xc8], r10
    *(uint64_t*)0x7fff001fed68 = v3815;

    // 0x1805878fd: cmp r8, rcx
    *(bytes<0>*)<sym> = 0xa54ad652d21eb08e;

    // 0x180587904: mov byte ptr [rbp - 5], r11b
    *(uint8_t*)0x7fff001fee2b = 0x0;

    // 0x180587937: mov esi, r11d
    *(bytes<0>*)<sym> = t231;

    // 0x180587949: cmp r8, rax
    *(bytes<0>*)<sym> = 0xa67abdb337bb1780;

    // 0x180587951: mov dword ptr [rbp - 0x3c], ecx
    *(uint32_t*)0x7fff001fedf4 = 0x0;

    // 0x1805879b2: mov qword ptr [rbp - 0xc0], rcx
    *(uint64_t*)0x7fff001fed70 = v4399;

    // 0x1805879ca: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x284249bdfbf0eff9;

    // 0x1805879d0: mov byte ptr [rbp - 3], dl
    *(uint8_t*)0x7fff001fee2d = 0x1;

    // 0x180587a0c: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x7f9707fadaf7d51c;

    // 0x180587a13: mov byte ptr [rbp - 4], r10b
    *(uint8_t*)0x7fff001fee2c = 0x1;

    // 0x180587a56: cmp r8, rax
    *(bytes<0>*)<sym> = 0x57408ba2d3eb915a;

    // 0x180587a5c: mov byte ptr [rbp - 2], dl
    *(uint8_t*)0x7fff001fee2e = 0x1;

    // 0x180587ac8: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v4716;

    // 0x180587aea: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180587b30: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180587b37: mov dword ptr [rbp - 0x38], esi
    *(uint32_t*)0x7fff001fedf8 = 0x1;

    // 0x180587b81: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180587b8a: mov dword ptr [rbp - 0x34], edx
    *(uint32_t*)0x7fff001fedfc = 0x1;

    // 0x180587baf: mov qword ptr [rbp - 0x30], r10
    *(uint64_t*)0x7fff001fee00 = v4879;

    // 0x180587bb6: mov qword ptr [rbp - 0x90], r12
    *(uint64_t*)0x7fff001feda0 = v5008;

    // 0x180587bc4: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = t232;
    *(uint8_t*)0x7fff001fedae = t233;
    *(uint8_t*)0x7fff001fedad = t234;
    *(uint8_t*)0x7fff001fedac = t235;
    *(uint8_t*)0x7fff001fedab = t236;
    *(uint8_t*)0x7fff001fedaa = t237;
    *(uint8_t*)0x7fff001feda9 = t238;
    *(uint64_t*)0x7fff001feda8 = v5021;

    // 0x180587bd2: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = t239;
    *(uint8_t*)0x7fff001fed96 = t240;
    *(uint8_t*)0x7fff001fed95 = t241;
    *(uint8_t*)0x7fff001fed94 = t242;
    *(uint8_t*)0x7fff001fed93 = t243;
    *(uint8_t*)0x7fff001fed92 = t244;
    *(uint8_t*)0x7fff001fed91 = t245;
    *(uint64_t*)0x7fff001fed90 = v5034;

    // 0x180587be0: mov qword ptr [rbp - 0xb0], rcx
    *(uint64_t*)0x7fff001fed80 = v5047;

    // 0x180587bee: mov qword ptr [rbp - 0xa8], rcx
    *(uint64_t*)0x7fff001fed88 = v5060;

    // 0x180587c07: mov qword ptr [rbp - 0x98], rcx
    *(uint64_t*)0x7fff001fed98 = v5077;

    // 0x180587c18: mov qword ptr [rbp - 0xf0], rdi
    *(uint8_t*)0x7fff001fed47 = 0x3e;
    *(uint8_t*)0x7fff001fed46 = 0xa5;
    *(uint8_t*)0x7fff001fed45 = 0xc1;
    *(uint8_t*)0x7fff001fed44 = 0x79;
    *(uint8_t*)0x7fff001fed43 = 0xdf;
    *(uint8_t*)0x7fff001fed42 = 0xe;
    *(uint8_t*)0x7fff001fed41 = 0x48;
    *(uint64_t*)0x7fff001fed40 = v5101;

    // 0x180587c3c: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v5149;

    // 0x180587c81: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v5246;

    // 0x180587d0e: mov qword ptr [rbp - 0xb8], r14
    *(uint64_t*)0x7fff001fed78 = v5387;

    // 0x180587d60: mov qword ptr [rbp - 0x28], rdi
    *(uint64_t*)0x7fff001fee08 = v5499;

    // 0x180587d68: mov qword ptr [rcx], rdi
    *(uint64_t*)0x7fff001fee40 = v5499;

    // 0x180587d72: mov qword ptr [rcx + 0x38], rax
    *(uint8_t*)0x7fff001fee7f = t246;
    *(uint8_t*)0x7fff001fee7e = t247;
    *(uint8_t*)0x7fff001fee7d = t248;
    *(uint8_t*)0x7fff001fee7c = t249;
    *(uint8_t*)0x7fff001fee7b = t250;
    *(uint8_t*)0x7fff001fee7a = t251;
    *(uint8_t*)0x7fff001fee79 = t252;
    *(uint64_t*)0x7fff001fee78 = v5531;

    // 0x180587db7: mov qword ptr [rdi + 0x78], rax
    *(uint8_t*)0x7fff001feebf = t253;
    *(uint8_t*)0x7fff001feebe = t254;
    *(uint8_t*)0x7fff001feebd = t255;
    *(uint8_t*)0x7fff001feebc = t256;
    *(uint8_t*)0x7fff001feebb = t257;
    *(uint8_t*)0x7fff001feeba = t258;
    *(uint8_t*)0x7fff001feeb9 = t259;
    *(uint64_t*)0x7fff001feeb8 = v5588;

    // 0x180587e2c: mov qword ptr [r12 + 0x80], r10
    *(uint8_t*)0x7fff001feec7 = t260;
    *(uint8_t*)0x7fff001feec6 = t261;
    *(uint8_t*)0x7fff001feec5 = t262;
    *(uint8_t*)0x7fff001feec4 = t263;
    *(uint8_t*)0x7fff001feec3 = t264;
    *(uint8_t*)0x7fff001feec2 = t265;
    *(uint8_t*)0x7fff001feec1 = t266;
    *(uint64_t*)0x7fff001feec0 = v5696;

    // 0x180587e77: mov qword ptr [r12 + 0x170], r11
    *(uint64_t*)0x7fff001fefb0 = v5809;

    // 0x180587ea0: mov qword ptr [r12 + 0x178], rax
    *(uint8_t*)0x7fff001fefbf = t267;
    *(uint8_t*)0x7fff001fefbe = t268;
    *(uint8_t*)0x7fff001fefbd = t269;
    *(uint8_t*)0x7fff001fefbc = t270;
    *(uint8_t*)0x7fff001fefbb = t271;
    *(uint8_t*)0x7fff001fefba = t272;
    *(uint8_t*)0x7fff001fefb9 = t273;
    *(uint64_t*)0x7fff001fefb8 = v5865;

    // 0x180588002: mov qword ptr [r12 + 0x180], rax
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint64_t*)0x7fff001fefc0 = v6277;

    // 0x18058800a: mov qword ptr [r12 + 0x188], rdx
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint64_t*)0x7fff001fefc8 = v6285;

    // 0x1805880db: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v6499;

    // 0x1805880f7: mov qword ptr [r12 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v6528;

    // 0x1809a7f11: push rbp
    *(uint8_t*)0x7fff001fee37 = t274;
    *(uint8_t*)0x7fff001fee36 = t275;
    *(uint8_t*)0x7fff001fee35 = t276;
    *(uint8_t*)0x7fff001fee34 = t277;
    *(uint8_t*)0x7fff001fee33 = t278;
    *(uint8_t*)0x7fff001fee32 = t279;
    *(uint8_t*)0x7fff001fee31 = t280;
    *(uint64_t*)0x7fff001fee30 = v6743;

    // 0x1809a7f24: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v6770;

    // 0x1809a7f47: cmp r13, rax
    *(bytes<0>*)<sym> = 0x720f59518fba8b8f;

    // 0x1809a7f4a: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x1809a7f5a: cmp r13, rax
    *(bytes<0>*)<sym> = 0x720f59518fba8b90;

    // 0x1809a7f5d: mov qword ptr [rbp - 0x70], r13
    *(uint8_t*)0x7fff001fedc7 = 0x96;
    *(uint8_t*)0x7fff001fedc6 = 0x55;
    *(uint8_t*)0x7fff001fedc5 = 0x9f;
    *(uint8_t*)0x7fff001fedc4 = 0x22;
    *(uint8_t*)0x7fff001fedc3 = 0xd6;
    *(uint8_t*)0x7fff001fedc2 = 0x68;
    *(uint8_t*)0x7fff001fedc1 = 0x6f;
    *(uint64_t*)0x7fff001fedc0 = v6783;

    // 0x1809a7f67: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v6836;

    // 0x1809a7fa5: mov qword ptr [rbp - 0x80], r9
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v6851;

    // 0x1809a802a: mov qword ptr [rbp - 0x48], r11
    *(uint64_t*)0x7fff001fede8 = v6977;

    // 0x1809a8065: mov qword ptr [rbp - 0x58], r10
    *(uint64_t*)0x7fff001fedd8 = v7033;

    // 0x1809a80b7: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x2d39fc8397b675c9;

    // 0x1809a80c4: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v7238;

    // 0x1809a80db: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x1;
    *(uint8_t*)0x7fff001fed5b = 0x7f;
    *(uint8_t*)0x7fff001fed5a = 0xff;
    *(uint8_t*)0x7fff001fed59 = 0xb6;
    *(uint64_t*)0x7fff001fed58 = v7262;

    // 0x1809a80e6: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0x33;
    *(uint8_t*)0x7fff001feda6 = 0xfa;
    *(uint8_t*)0x7fff001feda5 = 0x2d;
    *(uint8_t*)0x7fff001feda4 = 0x47;
    *(uint8_t*)0x7fff001feda3 = 0x43;
    *(uint8_t*)0x7fff001feda2 = 0xc3;
    *(uint8_t*)0x7fff001feda1 = 0x42;
    *(uint64_t*)0x7fff001feda0 = v7281;

    // 0x1809a80f2: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t281;
    *(uint8_t*)0x7fff001fedbe = t282;
    *(uint8_t*)0x7fff001fedbd = t283;
    *(uint8_t*)0x7fff001fedbc = t284;
    *(uint8_t*)0x7fff001fedbb = t285;
    *(uint8_t*)0x7fff001fedba = t286;
    *(uint8_t*)0x7fff001fedb9 = t287;
    *(uint64_t*)0x7fff001fedb8 = v7294;

    // 0x1809a80fb: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t288;
    *(uint8_t*)0x7fff001fedd6 = t289;
    *(uint8_t*)0x7fff001fedd5 = t290;
    *(uint8_t*)0x7fff001fedd4 = t291;
    *(uint8_t*)0x7fff001fedd3 = t292;
    *(uint8_t*)0x7fff001fedd2 = t293;
    *(uint8_t*)0x7fff001fedd1 = t294;
    *(uint64_t*)0x7fff001fedd0 = v7307;

    // 0x1809a8104: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t295;
    *(uint8_t*)0x7fff001fedfe = t296;
    *(uint8_t*)0x7fff001fedfd = t297;
    *(uint8_t*)0x7fff001fedfc = t298;
    *(uint8_t*)0x7fff001fedfb = t299;
    *(uint8_t*)0x7fff001fedfa = t300;
    *(uint8_t*)0x7fff001fedf9 = t301;
    *(uint64_t*)0x7fff001fedf8 = v7320;

    // 0x1809a8110: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = t302;
    *(uint8_t*)0x7fff001fed6e = t303;
    *(uint8_t*)0x7fff001fed6d = t304;
    *(uint8_t*)0x7fff001fed6c = t305;
    *(uint8_t*)0x7fff001fed6b = t306;
    *(uint8_t*)0x7fff001fed6a = t307;
    *(uint8_t*)0x7fff001fed69 = t308;
    *(uint64_t*)0x7fff001fed68 = v7333;

    // 0x1809a811f: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = t309;
    *(uint8_t*)0x7fff001fed76 = t310;
    *(uint8_t*)0x7fff001fed75 = t311;
    *(uint8_t*)0x7fff001fed74 = t312;
    *(uint8_t*)0x7fff001fed73 = t313;
    *(uint8_t*)0x7fff001fed72 = t314;
    *(uint8_t*)0x7fff001fed71 = t315;
    *(uint64_t*)0x7fff001fed70 = v7346;

    // 0x1809a812e: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = t316;
    *(uint8_t*)0x7fff001fed66 = t317;
    *(uint8_t*)0x7fff001fed65 = t318;
    *(uint8_t*)0x7fff001fed64 = t319;
    *(uint8_t*)0x7fff001fed63 = t320;
    *(uint8_t*)0x7fff001fed62 = t321;
    *(uint8_t*)0x7fff001fed61 = t322;
    *(uint64_t*)0x7fff001fed60 = v7359;

    // 0x1809a813d: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t323;
    *(uint8_t*)0x7fff001fedf6 = t324;
    *(uint8_t*)0x7fff001fedf5 = t325;
    *(uint8_t*)0x7fff001fedf4 = t326;
    *(uint8_t*)0x7fff001fedf3 = t327;
    *(uint8_t*)0x7fff001fedf2 = t328;
    *(uint8_t*)0x7fff001fedf1 = t329;
    *(uint64_t*)0x7fff001fedf0 = v7372;

    // 0x1809a8149: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = 0xe4;
    *(uint8_t*)0x7fff001fed7e = 0x59;
    *(uint8_t*)0x7fff001fed7d = 0x2d;
    *(uint8_t*)0x7fff001fed7c = 0x63;
    *(uint8_t*)0x7fff001fed7b = 0x4c;
    *(uint8_t*)0x7fff001fed7a = 0x65;
    *(uint8_t*)0x7fff001fed79 = 0xd5;
    *(uint64_t*)0x7fff001fed78 = v7385;

    // 0x1809a8176: mov dword ptr [rbp - 0x30], eax
    *(uint32_t*)0x7fff001fee00 = 0x0;

    // 0x1809a8194: mov qword ptr [rbp - 0x88], r12
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x7f;
    *(uint8_t*)0x7fff001fedac = 0xff;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x1f;
    *(uint8_t*)0x7fff001feda9 = 0xee;
    *(uint64_t*)0x7fff001feda8 = v6293;

    // 0x1809a81a3: cmp ecx, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1809a81cb: cmp r12d, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1809a81d3: test eax, 0x1ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1809a8246: cmp r8, rdi
    *(bytes<0>*)<sym> = 0xe878c5009f96f42d;

    // 0x1809a824c: mov qword ptr [rbp - 0x50], rbx
    *(uint64_t*)0x7fff001fede0 = v7702;

    // 0x1809a825c: cmp r8, rdi
    *(bytes<0>*)<sym> = 0xe878c5009f96f42e;

    // 0x1809a8262: mov qword ptr [rbp - 0x10], rbx
    *(uint64_t*)0x7fff001fee20 = v7732;

    // 0x1809a82a5: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v7803;

    // 0x1809a82af: cmp dword ptr [rbp - 0x30], ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1809a82cd: cmp r12d, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1809a82d6: test esi, 0x1ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1809a8347: cmp r13, r8
    *(bytes<0>*)<sym> = 0xcb86adb38aa98698;

    // 0x1809a8351: mov qword ptr [rbp - 0xa0], r9
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v8070;

    // 0x1809a8367: mov qword ptr [rbp - 0x30], rdi
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v8110;

    // 0x1809a836e: imul r10d, dword ptr [rbp - 0x38], 0x67ed8559
    *(bytes<0>*)<sym> = t330;

    // 0x1809a838f: mov qword ptr [rbp - 0xa8], r10
    *(uint8_t*)0x7fff001fed8f = t331;
    *(uint8_t*)0x7fff001fed8e = t332;
    *(uint8_t*)0x7fff001fed8d = t333;
    *(uint8_t*)0x7fff001fed8c = t334;
    *(uint8_t*)0x7fff001fed8b = t335;
    *(uint8_t*)0x7fff001fed8a = t336;
    *(uint8_t*)0x7fff001fed89 = t337;
    *(uint64_t*)0x7fff001fed88 = v8131;

    // 0x1809a8396: and r9d, ebx
    *(bytes<0>*)<sym> = t338;

    // 0x1809a8399: and r8d, ebx
    *(bytes<0>*)<sym> = t338;

    // 0x1809a839c: and edi, ebx
    *(bytes<0>*)<sym> = t338;

    // 0x1809a83a8: shr ebx, 0x12
    *(bytes<0>*)<sym> = t339;

    // 0x1809a83ae: cmp r8d, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1809a83b5: cmp r8d, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1809a83bb: sub ebx, esi
    *(bytes<0>*)<sym> = t340;

    // 0x1809a83bd: shl ebx, 0x12
    *(bytes<0>*)<sym> = t341;

    // 0x1809a83c0: or ebx, edi
    *(bytes<0>*)<sym> = t342;

    // 0x1809a83cb: sub edx, ebx
    *(bytes<0>*)<sym> = t343;

    // 0x1809a83cd: add edx, 0xa609c00b
    *(bytes<0>*)<sym> = t344;

    // 0x1809a83d9: mov dword ptr [rax + rcx], edx
    *(uint8_t*)0x7fff001fed9b = t345;
    *(uint8_t*)0x7fff001fed9a = t346;
    *(uint8_t*)0x7fff001fed99 = t347;
    *(uint32_t*)0x7fff001fed98 = v8274;

    // 0x1809a842c: mov qword ptr [rax + rcx], r11
    *(uint8_t*)0x7fff001fed9f = t348;
    *(uint8_t*)0x7fff001fed9e = t349;
    *(uint8_t*)0x7fff001fed9d = t350;
    *(uint8_t*)0x7fff001fed9c = t351;
    *(uint8_t*)0x7fff001fed9b = t352;
    *(uint8_t*)0x7fff001fed9a = t353;
    *(uint8_t*)0x7fff001fed99 = t354;
    *(uint64_t*)0x7fff001fed98 = v8409;

    // 0x1809a84b7: mov qword ptr [rbp - 0x58], r8
    *(uint8_t*)0x7fff001feddf = 0x7;
    *(uint8_t*)0x7fff001fedde = 0xc6;
    *(uint8_t*)0x7fff001feddd = 0xa0;
    *(uint8_t*)0x7fff001feddc = 0x57;
    *(uint8_t*)0x7fff001feddb = 0x16;
    *(uint8_t*)0x7fff001fedda = 0xde;
    *(uint8_t*)0x7fff001fedd9 = 0xa9;
    *(uint64_t*)0x7fff001fedd8 = v8564;

    // 0x1809a8555: mov qword ptr [rbp - 0x20], r9
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v8749;

    // 0x1809a85af: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x246311973c00d461;

    // 0x1809a85e5: mov qword ptr [rbp - 0xb0], r10
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v8918;

    // 0x1809a85f6: mov qword ptr [rbp - 0x48], rbx
    *(uint8_t*)0x7fff001fedef = 0x6e;
    *(uint8_t*)0x7fff001fedee = 0xf4;
    *(uint8_t*)0x7fff001feded = 0xee;
    *(uint8_t*)0x7fff001fedec = 0x66;
    *(uint8_t*)0x7fff001fedeb = 0xdb;
    *(uint8_t*)0x7fff001fedea = 0xf4;
    *(uint8_t*)0x7fff001fede9 = 0xd1;
    *(uint64_t*)0x7fff001fede8 = v8947;

    // 0x1809a86d9: mov qword ptr [rbp - 0x18], r8
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v9213;

    // 0x1809a870c: mov qword ptr [r15 + rdi], r11
    *(uint8_t*)0x7fff001fed9f = t348;
    *(uint8_t*)0x7fff001fed9e = t349;
    *(uint8_t*)0x7fff001fed9d = t350;
    *(uint8_t*)0x7fff001fed9c = t351;
    *(uint8_t*)0x7fff001fed9b = t352;
    *(uint8_t*)0x7fff001fed9a = t353;
    *(uint8_t*)0x7fff001fed99 = t354;
    *(uint64_t*)0x7fff001fed98 = v8409;

    // 0x1809a8728: cmp r10, rcx
    *(bytes<0>*)<sym> = t355;

    // 0x1809a8760: mov qword ptr [rbp - 0x10], r10
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v9378;

    // 0x1809a88ac: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x64c59930f727b8e9;

    // 0x1809a890c: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0xbb;
    *(uint8_t*)0x7fff001fedf6 = 0xa1;
    *(uint8_t*)0x7fff001fedf5 = 0x9b;
    *(uint8_t*)0x7fff001fedf4 = 0x14;
    *(uint8_t*)0x7fff001fedf3 = 0x98;
    *(uint8_t*)0x7fff001fedf2 = 0x89;
    *(uint8_t*)0x7fff001fedf1 = 0xac;
    *(uint64_t*)0x7fff001fedf0 = v9896;

    // 0x1809a8956: mov qword ptr [rbp - 0x60], rbx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v9988;

    // 0x1809a896c: shl esi, cl
    *(bytes<0>*)<sym> = t356;

    // 0x1809a8975: xor esi, edi
    *(bytes<0>*)<sym> = t357;

    // 0x1809a8986: shr r10d, cl
    *(bytes<0>*)<sym> = t358;

    // 0x1809a8989: xor r10d, esi
    *(bytes<0>*)<sym> = t359;

    // 0x1809a89a6: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = 0x4a;
    *(uint8_t*)0x7fff001fede6 = 0x47;
    *(uint8_t*)0x7fff001fede5 = 0xe3;
    *(uint8_t*)0x7fff001fede4 = 0x80;
    *(uint8_t*)0x7fff001fede3 = 0x3;
    *(uint8_t*)0x7fff001fede2 = 0xa4;
    *(uint8_t*)0x7fff001fede1 = 0xb1;
    *(uint64_t*)0x7fff001fede0 = v10103;

    // 0x1809a89b5: shl esi, cl
    *(bytes<0>*)<sym> = t360;

    // 0x1809a89b7: xor esi, r10d
    *(bytes<0>*)<sym> = t361;

    // 0x1809a89c1: mov qword ptr [rcx], r11
    *(uint8_t*)0x7fff001fee47 = 0xbb;
    *(uint8_t*)0x7fff001fee46 = 0xa1;
    *(uint8_t*)0x7fff001fee45 = 0x9b;
    *(uint8_t*)0x7fff001fee44 = 0x14;
    *(uint8_t*)0x7fff001fee43 = 0x98;
    *(uint8_t*)0x7fff001fee42 = 0x89;
    *(uint8_t*)0x7fff001fee41 = 0xac;
    *(uint64_t*)0x7fff001fee40 = v9904;

    // 0x1809a89c7: mov qword ptr [rcx + 0x38], rdx
    *(uint8_t*)0x7fff001fee7f = t362;
    *(uint8_t*)0x7fff001fee7e = t363;
    *(uint8_t*)0x7fff001fee7d = t364;
    *(uint8_t*)0x7fff001fee7c = t365;
    *(uint8_t*)0x7fff001fee7b = t366;
    *(uint8_t*)0x7fff001fee7a = t367;
    *(uint8_t*)0x7fff001fee79 = t368;
    *(uint64_t*)0x7fff001fee78 = v10039;

    // 0x1809a8a62: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v10335;

    // 0x1809a8ac2: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v10434;

    // 0x1809a8af4: mov qword ptr [rbx + 0x78], r13
    *(uint8_t*)0x7fff001feebf = t369;
    *(uint8_t*)0x7fff001feebe = t370;
    *(uint8_t*)0x7fff001feebd = t371;
    *(uint8_t*)0x7fff001feebc = t372;
    *(uint8_t*)0x7fff001feebb = t373;
    *(uint8_t*)0x7fff001feeba = t374;
    *(uint8_t*)0x7fff001feeb9 = t375;
    *(uint64_t*)0x7fff001feeb8 = v10512;

    // 0x1809a8b4d: mov qword ptr [rbx + 0x80], r13
    *(uint8_t*)0x7fff001feec7 = t376;
    *(uint8_t*)0x7fff001feec6 = t377;
    *(uint8_t*)0x7fff001feec5 = t378;
    *(uint8_t*)0x7fff001feec4 = t379;
    *(uint8_t*)0x7fff001feec3 = t380;
    *(uint8_t*)0x7fff001feec2 = t381;
    *(uint8_t*)0x7fff001feec1 = t382;
    *(uint64_t*)0x7fff001feec0 = v10644;

    // 0x1809a8b57: mov qword ptr [rbx + 0xa0], r14
    *(uint8_t*)0x7fff001feee7 = t383;
    *(uint8_t*)0x7fff001feee6 = t384;
    *(uint8_t*)0x7fff001feee5 = t385;
    *(uint8_t*)0x7fff001feee4 = t386;
    *(uint8_t*)0x7fff001feee3 = t387;
    *(uint8_t*)0x7fff001feee2 = t388;
    *(uint8_t*)0x7fff001feee1 = t389;
    *(uint64_t*)0x7fff001feee0 = v10665;

    // 0x1809a8ba9: mov qword ptr [rbx + 0xf0], r13
    *(uint8_t*)0x7fff001fef37 = t390;
    *(uint8_t*)0x7fff001fef36 = t391;
    *(uint8_t*)0x7fff001fef35 = t392;
    *(uint8_t*)0x7fff001fef34 = t393;
    *(uint8_t*)0x7fff001fef33 = t394;
    *(uint8_t*)0x7fff001fef32 = t395;
    *(uint8_t*)0x7fff001fef31 = t396;
    *(uint64_t*)0x7fff001fef30 = v10742;

    // 0x1809a8c10: mov qword ptr [r10 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v10873;

    // 0x1809a8c27: mov qword ptr [r10 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v10902;

    // 0x1809a8c3b: mov qword ptr [r10 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v10923;

    // 0x1803c1d99: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3c;
    *(uint8_t*)0x7fff001fee39 = 0x1d;
    *(uint64_t*)0x7fff001fee38 = 0x1803c1d9e;

    // 0x1803c1da6: call 0x18019f1f9
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3c;
    *(uint8_t*)0x7fff001feff9 = 0x1d;
    *(uint64_t*)0x7fff001feff8 = 0x1803c1dab;

    // 0x18019f1f9: push r14
    *(uint8_t*)0x7fff001feff7 = t397;
    *(uint8_t*)0x7fff001feff6 = t398;
    *(uint8_t*)0x7fff001feff5 = t399;
    *(uint8_t*)0x7fff001feff4 = t400;
    *(uint8_t*)0x7fff001feff3 = t401;
    *(uint8_t*)0x7fff001feff2 = t402;
    *(uint8_t*)0x7fff001feff1 = t403;
    *(uint64_t*)0x7fff001feff0 = v11054;

    // 0x18019f1fb: push rsi
    *(uint8_t*)0x7fff001fefef = t404;
    *(uint8_t*)0x7fff001fefee = t405;
    *(uint8_t*)0x7fff001fefed = t406;
    *(uint8_t*)0x7fff001fefec = t407;
    *(uint8_t*)0x7fff001fefeb = t408;
    *(uint8_t*)0x7fff001fefea = t409;
    *(uint8_t*)0x7fff001fefe9 = t410;
    *(uint64_t*)0x7fff001fefe8 = v11070;

    // 0x18019f1fc: push rdi
    *(uint8_t*)0x7fff001fefe7 = t411;
    *(uint8_t*)0x7fff001fefe6 = t412;
    *(uint8_t*)0x7fff001fefe5 = t413;
    *(uint8_t*)0x7fff001fefe4 = t414;
    *(uint8_t*)0x7fff001fefe3 = t415;
    *(uint8_t*)0x7fff001fefe2 = t416;
    *(uint8_t*)0x7fff001fefe1 = t417;
    *(uint64_t*)0x7fff001fefe0 = v11028;

    // 0x18019f1fd: push rbp
    *(uint8_t*)0x7fff001fefdf = t418;
    *(uint8_t*)0x7fff001fefde = t419;
    *(uint8_t*)0x7fff001fefdd = t420;
    *(uint8_t*)0x7fff001fefdc = t421;
    *(uint8_t*)0x7fff001fefdb = t422;
    *(uint8_t*)0x7fff001fefda = t423;
    *(uint8_t*)0x7fff001fefd9 = t424;
    *(uint64_t*)0x7fff001fefd8 = v11084;

    // 0x18019f1fe: push rbx
    *(uint8_t*)0x7fff001fefd7 = t425;
    *(uint8_t*)0x7fff001fefd6 = t426;
    *(uint8_t*)0x7fff001fefd5 = t427;
    *(uint8_t*)0x7fff001fefd4 = t428;
    *(uint8_t*)0x7fff001fefd3 = t429;
    *(uint8_t*)0x7fff001fefd2 = t430;
    *(uint8_t*)0x7fff001fefd1 = t431;
    *(uint64_t*)0x7fff001fefd0 = v11062;

    // 0x18019f2bf: call r9
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x80;
    *(uint8_t*)0x7fff001fefaa = 0x19;
    *(uint8_t*)0x7fff001fefa9 = 0xf2;
    *(uint64_t*)0x7fff001fefa8 = 0x18019f2c2;

    // 0x8292ba29dc4fdf17: add byte ptr [rax], al
    *(uint8_t*)0x0 = t432;
    *(uint8_t*)0x0 = t432;

    // 0x8292ba29dc4fdf19: add byte ptr [rax], al
    *(uint8_t*)0x0 = t433;
    *(uint8_t*)0x0 = t433;

    // 0x8292ba29dc4fdf1b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t434;
    *(uint8_t*)0x0 = t434;

    // 0x8292ba29dc4fdf1d: add byte ptr [rax], al
    *(uint8_t*)0x0 = t435;
    *(uint8_t*)0x0 = t435;

    // 0x8292ba29dc4fdf1f: add byte ptr [rax], al
    *(uint8_t*)0x0 = t436;
    *(uint8_t*)0x0 = t436;

    // 0x8292ba29dc4fdf21: add byte ptr [rax], al
    *(uint8_t*)0x0 = t437;
    *(uint8_t*)0x0 = t437;

    // 0x8292ba29dc4fdf23: add byte ptr [rax], al
    *(uint8_t*)0x0 = t438;
    *(uint8_t*)0x0 = t438;

    // 0x8292ba29dc4fdf25: add byte ptr [rax], al
    *(uint8_t*)0x0 = t439;
    *(uint8_t*)0x0 = t439;

    // 0x8292ba29dc4fdf27: add byte ptr [rax], al
    *(uint8_t*)0x0 = t440;
    *(uint8_t*)0x0 = t440;

    // 0x8292ba29dc4fdf29: add byte ptr [rax], al
    *(uint8_t*)0x0 = t441;
    *(uint8_t*)0x0 = t441;

    // 0x8292ba29dc4fdf2b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t442;
    *(uint8_t*)0x0 = t442;

    // 0x8292ba29dc4fdf2d: add byte ptr [rax], al
    *(uint8_t*)0x0 = t443;
    *(uint8_t*)0x0 = t443;

    // 0x8292ba29dc4fdf2f: add byte ptr [rax], al
    *(uint8_t*)0x0 = t444;
    *(uint8_t*)0x0 = t444;

    // 0x8292ba29dc4fdf31: add byte ptr [rax], al
    *(uint8_t*)0x0 = t445;
    *(uint8_t*)0x0 = t445;

    // 0x8292ba29dc4fdf33: add byte ptr [rax], al
    *(uint8_t*)0x0 = t446;
    *(uint8_t*)0x0 = t446;

    // 0x8292ba29dc4fdf35: add byte ptr [rax], al
    *(uint8_t*)0x0 = t447;
    *(uint8_t*)0x0 = t447;

    // 0x8292ba29dc4fdf37: add byte ptr [rax], al
    *(uint8_t*)0x0 = t448;
    *(uint8_t*)0x0 = t448;

    // 0x8292ba29dc4fdf39: add byte ptr [rax], al
    *(uint8_t*)0x0 = t449;
    *(uint8_t*)0x0 = t449;

    // 0x8292ba29dc4fdf3b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t450;
    *(uint8_t*)0x0 = t450;

    // 0x8292ba29dc4fdf3d: add byte ptr [rax], al
    *(uint8_t*)0x0 = t451;
    *(uint8_t*)0x0 = t451;

    // 0x8292ba29dc4fdf3f: add byte ptr [rax], al
    *(uint8_t*)0x0 = t452;
    *(uint8_t*)0x0 = t452;

    // 0x8292ba29dc4fdf41: add byte ptr [rax], al
    *(uint8_t*)0x0 = t453;
    *(uint8_t*)0x0 = t453;

    // 0x8292ba29dc4fdf43: add byte ptr [rax], al
    *(uint8_t*)0x0 = t454;
    *(uint8_t*)0x0 = t454;

    // 0x8292ba29dc4fdf45: add byte ptr [rax], al
    *(uint8_t*)0x0 = t455;
    *(uint8_t*)0x0 = t455;

    // 0x8292ba29dc4fdf47: add byte ptr [rax], al
    *(uint8_t*)0x0 = t456;
    *(uint8_t*)0x0 = t456;

    // 0x8292ba29dc4fdf49: add byte ptr [rax], al
    *(uint8_t*)0x0 = t457;
    *(uint8_t*)0x0 = t457;

    // 0x8292ba29dc4fdf4b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t458;
    *(uint8_t*)0x0 = t458;

    // 0x8292ba29dc4fdf4d: add byte ptr [rax], al
    *(uint8_t*)0x0 = t459;
    *(uint8_t*)0x0 = t459;

    // 0x8292ba29dc4fdf4f: add byte ptr [rax], al
    *(uint8_t*)0x0 = t460;
    *(uint8_t*)0x0 = t460;

    // 0x8292ba29dc4fdf51: add byte ptr [rax], al
    *(uint8_t*)0x0 = t461;
    *(uint8_t*)0x0 = t461;

    // 0x8292ba29dc4fdf53: add byte ptr [rax], al
    *(uint8_t*)0x0 = t462;
    *(uint8_t*)0x0 = t462;

    // 0x8292ba29dc4fdf55: add byte ptr [rax], al
    *(uint8_t*)0x0 = t463;
    *(uint8_t*)0x0 = t463;

    // 0x8292ba29dc4fdf57: add byte ptr [rax], al
    *(uint8_t*)0x0 = t464;
    *(uint8_t*)0x0 = t464;

    // 0x8292ba29dc4fdf59: add byte ptr [rax], al
    *(uint8_t*)0x0 = t465;
    *(uint8_t*)0x0 = t465;

    // 0x8292ba29dc4fdf5b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t466;
    *(uint8_t*)0x0 = t466;

    // 0x8292ba29dc4fdf5d: add byte ptr [rax], al
    *(uint8_t*)0x0 = t467;
    *(uint8_t*)0x0 = t467;

    // 0x8292ba29dc4fdf5f: add byte ptr [rax], al
    *(uint8_t*)0x0 = t468;
    *(uint8_t*)0x0 = t468;

    // 0x8292ba29dc4fdf61: add byte ptr [rax], al
    *(uint8_t*)0x0 = t469;
    *(uint8_t*)0x0 = t469;

    // 0x8292ba29dc4fdf63: add byte ptr [rax], al
    *(uint8_t*)0x0 = t470;
    *(uint8_t*)0x0 = t470;

    // 0x8292ba29dc4fdf65: add byte ptr [rax], al
    *(uint8_t*)0x0 = t471;
    *(uint8_t*)0x0 = t471;

    // 0x8292ba29dc4fdf67: add byte ptr [rax], al
    *(uint8_t*)0x0 = t472;
    *(uint8_t*)0x0 = t472;
```
