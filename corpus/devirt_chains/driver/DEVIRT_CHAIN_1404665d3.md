# Devirtualized pseudocode — chain driver_1404665d3

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1404665d3` |
| seed | `0xc43bf39330403168` |
| insns_emulated | `3737` |
| expected_insns | `1048` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x73e91e6596bb06e1` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1020 |
| raw mem_writes | 6383 |
| stmts after lifting | 2293 |
| constant-only writes before fold | 1273 |
| constant-only writes after fold  | 1273 |
| byte-stores coalesced | 119 |
| stmts killed by DCE | 708 |
| CSE duplicate RHS avoided | 58 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.34 |

## Final register state (meta.final_regs)

```
   rax = 0x73e91e6596baf297
   rcx = 0x3f00cb8e58a25371
   rdx = 0xf4be3fc0dd5b2530
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x73e91e6596bb06e3
```

## CSE common sub-expressions

```
    t1 = (v3216 - v3076)
    t2 = concat(v3148, v3149, v3150, v3151, v3208, v3209, v3210, v3211)
    t3 = (v3449 - v3447)
    t4 = (v3439 + v3451)
    t5 = (v3469 + v3451)
    t6 = (v3447 + v3484)
    t7 = (v3476 - v3484)
    t8 = (v3504 + v3496)
    t9 = (v3514 + v3488)
   t10 = (v4875 ^ v4871)
   t11 = (v4877 * v4871)
   t12 = (v4888 >> 0x3c)
   t13 = (v4897 >> 0x20)
   t14 = (v4899 >> (zext<64>(extract<7:0>(v4890)) & 0x3f))
   t15 = (v4906 ^ v4884)
   t16 = (v4923 * v4871)
   t17 = (v4936 ^ v4934)
   t18 = (v4938 * v4934)
   t19 = (v4949 >> 0x3c)
   t20 = (v4958 >> 0x20)
   t21 = (v4960 >> (zext<64>(extract<7:0>(v4951)) & 0x3f))
   t22 = (v4967 ^ v4945)
   t23 = (v4974 * v4934)
   t24 = (v4930 ^ v4981)
   t25 = (v4992 ^ v4985)
   t26 = (v5003 ^ v5001)
   t27 = (v5007 * v5001)
   t28 = (v5018 >> 0x3c)
   t29 = (v5027 >> 0x20)
   t30 = (v5029 >> (zext<64>(extract<7:0>(v5020)) & 0x3f))
   t31 = (v5036 ^ v5014)
   t32 = (v5043 * v5001)
   t33 = (v5050 ^ v4981)
   t34 = (v5061 ^ v5054)
   t35 = (v5063 | v4994)
   t36 = concat(extract<63:8>(v4994), ((v5127 == 1) ? 0x1 : 0x0))
   t37 = (v5133 ^ v5131)
   t38 = (v5135 * v5131)
   t39 = (v5146 >> 0x3c)
   t40 = (v5155 >> 0x20)
   t41 = (v5157 >> (zext<64>(extract<7:0>(v5148)) & 0x3f))
   t42 = concat(extract<63:8>(v4994), (((v5127 == 1) ? 0x1 : 0x0) & 0x1))
   t43 = (v5164 ^ v5142)
   t44 = (v5178 * v5131)
   t45 = (v5185 ^ v4981)
   t46 = concat(0x0, ((v5204 == 1) ? 0x1 : 0x0))
   t47 = zext<?>(v5211)
   t48 = zext<?>(v5214)
   t49 = (v5226 ^ v5224)
   t50 = (v5228 * v5224)
   t51 = (v5239 >> 0x3c)
   t52 = (v5248 >> 0x20)
   t53 = (v5250 >> (zext<64>(extract<7:0>(v5241)) & 0x3f))
   t54 = (v5257 ^ v5235)
   t55 = (v5264 * v5224)
   t56 = (v5271 ^ v4981)
   t57 = (v5293 - v4472)
   t58 = (v5295 - v4746)
   t59 = (v5311 - v5118)
   t60 = (v5327 + v5319)
   t61 = (v5329 * v5222)
   t62 = (v5355 + v5363)
   t63 = (v5399 - v5397)
   t64 = (v5463 ^ v3076)
   t65 = (v5401 - v5504)
   t66 = (v5520 * v5471)
   t67 = (v5471 - v5426)
   t68 = (v5526 - v5487)
   t69 = (v5522 - v5426)
   t70 = (v5542 - v5487)
   t71 = (v5558 - v5426)
   t72 = (v5560 - v5487)
   t73 = (v5550 - v5584)
   t74 = (v5568 - v5584)
   t75 = (v5604 - v5584)
   t76 = (v5576 + v5584)
   t77 = (v5634 - v5650)
   t78 = (v5642 + v5650)
   t79 = (v5654 * v5222)
   t80 = (v5662 + v5674)
   t81 = zext<?>(v5729)
   t82 = (v5730 - v5732)
   t83 = (v5732 + v5742)
   t84 = (v6111 - v5746)
   t85 = (v6120 - v5746)
   t86 = (v6146 - v5746)
   t87 = (v6134 + v5746)
   t88 = (v6138 - v6134)
   t89 = (v6148 - v6134)
   t90 = (v6134 + v5742)
   t91 = (v6188 + v6214)
   t92 = (v6204 + v6214)
   t93 = -(v6226)
   t94 = (v6234 * v6242)
   t95 = (v6244 + v6218)
   t96 = (v6260 + v6278)
   t97 = (v6280 - v6288)
   t98 = (v6298 + v6290)
   t99 = (v6312 * v6278)
  t100 = (v6314 - v6288)
  t101 = (v6318 - v6308)
  t102 = (v6334 + v6326)
  t103 = (v6358 | v6212)
  t104 = (v6350 + v6288)
  t105 = -(v6350)
  t106 = (v6371 * v6360)
  t107 = (v6379 + v6367)
  t108 = (v6400 - v6369)
  t109 = concat(extract<63:8>(v6369), 0x4e)
  t110 = zext<?>(v6412)
  t111 = concat(extract<63:8>(v6413), 0x4e)
  t112 = (v6433 | v6360)
  t113 = (v6463 * v6402)
  t114 = zext<?>(v6515)
  t115 = concat(extract<63:8>(v6516), 0x4e)
  t116 = (v6497 * v6534)
  t117 = (v6507 + v6552)
  t118 = (v6579 & v6575)
  t119 = (v6577 >> 0x1c)
  t120 = (v6611 & v6575)
  t121 = (v6470 + v3022)
  t122 = (v6855 >> 0x38)
  t123 = (v7269 - v7262)
  t124 = (v7271 * v6534)
  t125 = (v7279 + v7262)
  t126 = (v7313 - v7306)
  t127 = (v7315 + v7323)
  t128 = (v7387 + v7379)
  t129 = (v7401 * v7403)
  t130 = (v7403 - v7371)
  t131 = (v7409 + v6260)
  t132 = (v7417 - v7397)
  t133 = (v7433 + v7425)
  t134 = (v7405 - v7371)
  t135 = (v7447 - v7397)
  t136 = (v7455 - v7443)
  t137 = (v7471 + v7463)
  t138 = (v7379 - v7397)
  t139 = (v7487 - v7443)
  t140 = (v7503 + v7291)
  t141 = (v7325 - v7519)
  t142 = (v7397 + v7371)
  t143 = (v7527 - v7443)
  t144 = (v7535 + v7443)
  t145 = (v7559 - v7577)
  t146 = (v7567 + v7577)
  t147 = (v7597 + v7589)
  t148 = (v7581 * v7607)
  t149 = (v7599 + v7609)
  t150 = (v7720 * v7607)
  t151 = (v7730 + v7738)
  t152 = (v7797 * v7607)
  t153 = (v7807 + v7815)
  t154 = (v7838 * v7607)
  t155 = (v7844 + v7840)
  t156 = (v7867 - v7865)
  t157 = (v7877 + v7869)
  t158 = (v7879 * v7607)
  t159 = (v7899 + v7907)
  t160 = (v8042 * v7607)
  t161 = (v8094 + v8050)
  t162 = (v8110 + v8102)
  t163 = (v8112 + v5378)
  t164 = (v8296 * v8294)
  t165 = (v8302 >> 0x20)
  t166 = (v8311 >> 0x3c)
  t167 = (v8304 >> (zext<64>(extract<7:0>(v8313)) & 0x3f))
  t168 = (v8320 ^ v8298)
  t169 = (v8327 * v8294)
  t170 = (v8334 ^ v8162)
  t171 = (v8358 * v8338)
  t172 = (v8364 ^ v8162)
  t173 = (v8366 ^ v8360)
  t174 = (v8338 * v8292)
  t175 = (v8384 - v8380)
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
  t260 = extract<63:56>(v2844)
  t261 = extract<55:48>(v2844)
  t262 = extract<47:40>(v2844)
  t263 = extract<39:32>(v2844)
  t264 = extract<31:24>(v2844)
  t265 = extract<23:16>(v2844)
  t266 = extract<15:8>(v2844)
  t267 = extract<63:56>(v3007)
  t268 = extract<55:48>(v3007)
  t269 = extract<47:40>(v3007)
  t270 = extract<39:32>(v3007)
  t271 = extract<31:24>(v3007)
  t272 = extract<23:16>(v3007)
  t273 = extract<15:8>(v3007)
  t274 = extract<63:56>(v3022)
  t275 = extract<55:48>(v3022)
  t276 = extract<47:40>(v3022)
  t277 = extract<39:32>(v3022)
  t278 = extract<31:24>(v3022)
  t279 = extract<23:16>(v3022)
  t280 = extract<15:8>(v3022)
  t281 = extract<63:56>(v3050)
  t282 = extract<55:48>(v3050)
  t283 = extract<47:40>(v3050)
  t284 = extract<39:32>(v3050)
  t285 = extract<31:24>(v3050)
  t286 = extract<23:16>(v3050)
  t287 = extract<15:8>(v3050)
  t288 = extract<63:56>(v3078)
  t289 = extract<55:48>(v3078)
  t290 = extract<47:40>(v3078)
  t291 = extract<39:32>(v3078)
  t292 = extract<31:24>(v3078)
  t293 = extract<23:16>(v3078)
  t294 = extract<15:8>(v3078)
  t295 = extract<63:56>(v3091)
  t296 = extract<55:48>(v3091)
  t297 = extract<47:40>(v3091)
  t298 = extract<39:32>(v3091)
  t299 = extract<31:24>(v3091)
  t300 = extract<23:16>(v3091)
  t301 = extract<15:8>(v3091)
  t302 = extract<63:56>(v3104)
  t303 = extract<55:48>(v3104)
  t304 = extract<47:40>(v3104)
  t305 = extract<39:32>(v3104)
  t306 = extract<31:24>(v3104)
  t307 = extract<23:16>(v3104)
  t308 = extract<15:8>(v3104)
  t309 = extract<63:56>(v3117)
  t310 = extract<55:48>(v3117)
  t311 = extract<47:40>(v3117)
  t312 = extract<39:32>(v3117)
  t313 = extract<31:24>(v3117)
  t314 = extract<23:16>(v3117)
  t315 = extract<15:8>(v3117)
  t316 = extract<63:56>(v3035)
  t317 = extract<55:48>(v3035)
  t318 = extract<47:40>(v3035)
  t319 = extract<39:32>(v3035)
  t320 = extract<31:24>(v3035)
  t321 = extract<23:16>(v3035)
  t322 = extract<15:8>(v3035)
  t323 = extract<31:0>(v3091)
  t324 = extract<63:56>(v3076)
  t325 = extract<55:48>(v3076)
  t326 = extract<47:40>(v3076)
  t327 = extract<39:32>(v3076)
  t328 = extract<31:24>(v3076)
  t329 = extract<23:16>(v3076)
  t330 = extract<15:8>(v3076)
  t331 = extract<63:56>(v3529)
  t332 = extract<55:48>(v3529)
  t333 = extract<47:40>(v3529)
  t334 = extract<39:32>(v3529)
  t335 = extract<31:24>(v3529)
  t336 = extract<23:16>(v3529)
  t337 = extract<15:8>(v3529)
  t338 = (v5189 - v5196)
  t339 = (((v5127 == 1) ? 0x1 : 0x0) & 0x1)
  t340 = zext<?>(v5210)
  t341 = (extract<31:0>(v5208) & v5211)
  t342 = extract<63:56>(v5275)
  t343 = extract<55:48>(v5275)
  t344 = extract<47:40>(v5275)
  t345 = extract<39:32>(v5275)
  t346 = extract<31:24>(v5275)
  t347 = extract<23:16>(v5275)
  t348 = extract<15:8>(v5275)
  t349 = extract<63:56>(v5222)
  t350 = extract<55:48>(v5222)
  t351 = extract<47:40>(v5222)
  t352 = extract<39:32>(v5222)
  t353 = extract<31:24>(v5214)
  t354 = extract<23:16>(v5214)
  t355 = extract<15:8>(v5214)
  t356 = extract<63:56>(v5378)
  t357 = extract<55:48>(v5378)
  t358 = extract<47:40>(v5378)
  t359 = extract<39:32>(v5378)
  t360 = extract<31:24>(v5378)
  t361 = extract<23:16>(v5378)
  t362 = extract<15:8>(v5378)
  t363 = extract<63:56>(v5698)
  t364 = extract<55:48>(v5698)
  t365 = extract<47:40>(v5698)
  t366 = extract<39:32>(v5698)
  t367 = extract<31:24>(v5698)
  t368 = extract<23:16>(v5698)
  t369 = extract<15:8>(v5698)
  t370 = extract<31:0>(v6410)
  t371 = extract<63:56>(v6534)
  t372 = extract<55:48>(v6534)
  t373 = extract<47:40>(v6534)
  t374 = extract<39:32>(v6534)
  t375 = extract<63:56>(v6556)
  t376 = extract<55:48>(v6556)
  t377 = extract<47:40>(v6556)
  t378 = extract<39:32>(v6556)
  t379 = extract<31:24>(v6556)
  t380 = extract<23:16>(v6556)
  t381 = extract<15:8>(v6556)
  t382 = extract<63:56>(v6692)
  t383 = extract<55:48>(v6692)
  t384 = extract<47:40>(v6692)
  t385 = extract<39:32>(v6692)
  t386 = extract<31:24>(v6692)
  t387 = extract<23:16>(v6692)
  t388 = extract<15:8>(v6692)
  t389 = extract<63:56>(v7006)
  t390 = extract<55:48>(v7006)
  t391 = extract<47:40>(v7006)
  t392 = extract<39:32>(v7006)
  t393 = extract<31:24>(v7006)
  t394 = extract<23:16>(v7006)
  t395 = extract<15:8>(v7006)
  t396 = extract<63:56>(v7150)
  t397 = extract<55:48>(v7150)
  t398 = extract<47:40>(v7150)
  t399 = extract<39:32>(v7150)
  t400 = extract<31:24>(v7150)
  t401 = extract<23:16>(v7150)
  t402 = extract<15:8>(v7150)
  t403 = extract<63:56>(v7163)
  t404 = extract<55:48>(v7163)
  t405 = extract<47:40>(v7163)
  t406 = extract<39:32>(v7163)
  t407 = extract<31:24>(v7163)
  t408 = extract<23:16>(v7163)
  t409 = extract<15:8>(v7163)
  t410 = extract<63:56>(v6248)
  t411 = extract<55:48>(v6248)
  t412 = extract<47:40>(v6248)
  t413 = extract<39:32>(v6248)
  t414 = extract<31:24>(v6248)
  t415 = extract<23:16>(v6248)
  t416 = extract<15:8>(v6248)
  t417 = extract<63:56>(v6383)
  t418 = extract<55:48>(v6383)
  t419 = extract<47:40>(v6383)
  t420 = extract<39:32>(v6383)
  t421 = extract<31:24>(v6383)
  t422 = extract<23:16>(v6383)
  t423 = extract<15:8>(v6383)
  t424 = extract<63:56>(v7198)
  t425 = extract<55:48>(v7198)
  t426 = extract<47:40>(v7198)
  t427 = extract<39:32>(v7198)
  t428 = extract<31:24>(v7198)
  t429 = extract<23:16>(v7198)
  t430 = extract<15:8>(v7198)
  t431 = extract<63:56>(v7211)
  t432 = extract<55:48>(v7211)
  t433 = extract<47:40>(v7211)
  t434 = extract<39:32>(v7211)
  t435 = extract<31:24>(v7211)
  t436 = extract<23:16>(v7211)
  t437 = extract<15:8>(v7211)
  t438 = extract<63:56>(v7283)
  t439 = extract<55:48>(v7283)
  t440 = extract<47:40>(v7283)
  t441 = extract<39:32>(v7283)
  t442 = extract<31:24>(v7283)
  t443 = extract<23:16>(v7283)
  t444 = extract<15:8>(v7283)
  t445 = extract<63:56>(v7613)
  t446 = extract<55:48>(v7613)
  t447 = extract<47:40>(v7613)
  t448 = extract<39:32>(v7613)
  t449 = extract<31:24>(v7613)
  t450 = extract<23:16>(v7613)
  t451 = extract<15:8>(v7613)
  t452 = extract<63:56>(v7742)
  t453 = extract<55:48>(v7742)
  t454 = extract<47:40>(v7742)
  t455 = extract<39:32>(v7742)
  t456 = extract<31:24>(v7742)
  t457 = extract<23:16>(v7742)
  t458 = extract<15:8>(v7742)
  t459 = extract<63:56>(v7819)
  t460 = extract<55:48>(v7819)
  t461 = extract<47:40>(v7819)
  t462 = extract<39:32>(v7819)
  t463 = extract<31:24>(v7819)
  t464 = extract<23:16>(v7819)
  t465 = extract<15:8>(v7819)
  t466 = extract<63:56>(v7846)
  t467 = extract<55:48>(v7846)
  t468 = extract<47:40>(v7846)
  t469 = extract<39:32>(v7846)
  t470 = extract<31:24>(v7846)
  t471 = extract<23:16>(v7846)
  t472 = extract<15:8>(v7846)
  t473 = extract<63:56>(v7911)
  t474 = extract<55:48>(v7911)
  t475 = extract<47:40>(v7911)
  t476 = extract<39:32>(v7911)
  t477 = extract<31:24>(v7911)
  t478 = extract<23:16>(v7911)
  t479 = extract<15:8>(v7911)
  t480 = extract<63:56>(v8168)
  t481 = extract<55:48>(v8168)
  t482 = extract<47:40>(v8168)
  t483 = extract<39:32>(v8168)
  t484 = extract<31:24>(v8168)
  t485 = extract<23:16>(v8168)
  t486 = extract<15:8>(v8168)
  t487 = extract<63:56>(v8176)
  t488 = extract<55:48>(v8176)
  t489 = extract<47:40>(v8176)
  t490 = extract<39:32>(v8176)
  t491 = extract<31:24>(v8176)
  t492 = extract<23:16>(v8176)
  t493 = extract<15:8>(v8176)
  t494 = extract<63:56>(v8208)
  t495 = extract<55:48>(v8208)
  t496 = extract<47:40>(v8208)
  t497 = extract<39:32>(v8208)
  t498 = extract<31:24>(v8208)
  t499 = extract<23:16>(v8208)
  t500 = extract<15:8>(v8208)
  t501 = extract<63:56>(v8206)
  t502 = extract<55:48>(v8206)
  t503 = extract<47:40>(v8206)
  t504 = extract<39:32>(v8206)
  t505 = extract<31:24>(v8206)
  t506 = extract<23:16>(v8206)
  t507 = extract<15:8>(v8206)
  t508 = extract<63:56>(v8212)
  t509 = extract<55:48>(v8212)
  t510 = extract<47:40>(v8212)
  t511 = extract<39:32>(v8212)
  t512 = extract<31:24>(v8212)
  t513 = extract<23:16>(v8212)
  t514 = extract<15:8>(v8212)
  t515 = extract<7:0>(v8386)
  t516 = (0x2 * extract<7:0>(v8386))
  t517 = (0x3 * extract<7:0>(v8386))
  t518 = (0x4 * extract<7:0>(v8386))
  t519 = (0x5 * extract<7:0>(v8386))
  t520 = (0x6 * extract<7:0>(v8386))
  t521 = (0x7 * extract<7:0>(v8386))
  t522 = (0x8 * extract<7:0>(v8386))
  t523 = (0x9 * extract<7:0>(v8386))
  t524 = (0xa * extract<7:0>(v8386))
  t525 = (0xb * extract<7:0>(v8386))
  t526 = (0xc * extract<7:0>(v8386))
  t527 = (0xd * extract<7:0>(v8386))
  t528 = (0xe * extract<7:0>(v8386))
  t529 = (0xf * extract<7:0>(v8386))
  t530 = (0x10 * extract<7:0>(v8386))
  t531 = (0x11 * extract<7:0>(v8386))
  t532 = (0x12 * extract<7:0>(v8386))
  t533 = (0x13 * extract<7:0>(v8386))
  t534 = (0x14 * extract<7:0>(v8386))
  t535 = (0x15 * extract<7:0>(v8386))
  t536 = (0x16 * extract<7:0>(v8386))
  t537 = (0x17 * extract<7:0>(v8386))
  t538 = (0x18 * extract<7:0>(v8386))
  t539 = (0x19 * extract<7:0>(v8386))
  t540 = (0x1a * extract<7:0>(v8386))
  t541 = (0x1b * extract<7:0>(v8386))
  t542 = (0x1c * extract<7:0>(v8386))
  t543 = (0x1d * extract<7:0>(v8386))
  t544 = (0x1e * extract<7:0>(v8386))
  t545 = (0x1f * extract<7:0>(v8386))
  t546 = (0x20 * extract<7:0>(v8386))
  t547 = (0x21 * extract<7:0>(v8386))
  t548 = (0x22 * extract<7:0>(v8386))
  t549 = (0x23 * extract<7:0>(v8386))
  t550 = (0x24 * extract<7:0>(v8386))
  t551 = (0x25 * extract<7:0>(v8386))
  t552 = (0x26 * extract<7:0>(v8386))
  t553 = (0x27 * extract<7:0>(v8386))
  t554 = (0x28 * extract<7:0>(v8386))
  t555 = (0x29 * extract<7:0>(v8386))
  t556 = (0x2a * extract<7:0>(v8386))
  t557 = (0x2b * extract<7:0>(v8386))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1401fe5f5: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140c6315d: mov rbp, rsp
    rbp = v2809;

    // 0x140c63167: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x140c63172: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x140c6317b: mov r11, qword ptr [r12 + 0x1b0]
    r11 = v2770;

    // 0x140c631a2: mov rdx, rcx
    rdx = v2885;

    // 0x140c631a9: mov rcx, qword ptr [r12 + 0xa8]
    rcx = v2315;

    // 0x140c631e8: mov rdx, r10
    rdx = v2957;

    // 0x140c631fe: imul r9, rbx
    r9 = v2977;

    // 0x140c63208: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x140c63216: mov rax, qword ptr [r12 + 0x50]
    rax = v2054;

    // 0x140c6321f: mov r14, qword ptr [r12 + 0x88]
    r14 = v2058;

    // 0x140c63227: mov r13, qword ptr [r12 + 0xc0]
    r13 = v2390;

    // 0x140c63236: mov rax, qword ptr [r12 + 0xe8]
    rax = v2051;

    // 0x140c63242: mov rax, qword ptr [r12 + 0xf0]
    rax = v2406;

    // 0x140c6324e: mov rdi, qword ptr [r12 + 0x100]
    rdi = v2055;

    // 0x140c63256: mov rax, qword ptr [r12 + 0x120]
    rax = v2057;

    // 0x140c63265: mov rdx, qword ptr [r12 + 0x150]
    rdx = v2403;

    // 0x140c63271: mov rax, qword ptr [r12 + 0x158]
    rax = v2059;

    // 0x140c6327d: mov rax, qword ptr [r12 + 0x170]
    rax = v2049;

    // 0x140c6328c: mov rax, qword ptr [r12 + 0x198]
    rax = v2729;

    // 0x140c63298: mov rax, qword ptr [r12 + 0x1a8]
    rax = v2755;

    // 0x140c632cb: imul r14, rbx
    r14 = v3177;

    // 0x140c632ea: mov r10, rdx
    r10 = v3214;

    // 0x140c632f4: sub r10, rdi
    r10 = t1;

    // 0x140c632f7: imul r10, rbx
    r10 = v3229;

    // 0x140c6331b: imul rbx, r8
    rbx = v3268;

    // 0x140c6333f: mov r8, rdx
    r8 = v3214;

    // 0x140c63345: mov rdx, qword ptr [rbp - 0x10]
    rdx = v2885;

    // 0x140c63349: imul r14, rdx
    r14 = v3307;

    // 0x140c6339e: mov r8, rcx
    r8 = v3418;

    // 0x140c633bb: mov rcx, qword ptr [r10 + rdi]
    rcx = t2;

    // 0x140c633bf: mov r10, r13
    r10 = v3037;

    // 0x140c633c2: sub r10, rcx
    r10 = t3;

    // 0x140c633c5: add rbx, r10
    rbx = t4;

    // 0x140c633d5: add r14, r10
    r14 = t5;

    // 0x140c633d8: imul rbx, rdx
    rbx = v3459;

    // 0x140c633dc: add rcx, rbx
    rcx = t6;

    // 0x140c633df: sub r14, rbx
    r14 = t7;

    // 0x140c633ec: add r10, r14
    r10 = t8;

    // 0x140c633ef: imul r10, rsi
    r10 = v3506;

    // 0x140c633f7: add r10, rcx
    r10 = t9;

    // 0x140c6340b: mov r14, rax
    r14 = v3143;

    // 0x140c63415: mov rcx, r14
    rcx = v3559;

    // 0x140c6341c: mov r13, r14
    r13 = v3559;

    // 0x140c63437: mov r12, rax
    r12 = v3143;

    // 0x140c63441: mov rcx, r12
    rcx = v3610;

    // 0x140c63448: mov rbx, r12
    rbx = v3610;

    // 0x140c6346a: mov r15, rax
    r15 = v3143;

    // 0x140c63474: mov rcx, r15
    rcx = v3672;

    // 0x140c6347b: mov r10, r15
    r10 = v3672;

    // 0x140c63499: mov r15, rax
    r15 = v3143;

    // 0x140c634a3: mov rcx, r15
    rcx = v3730;

    // 0x140c634aa: mov r12, r15
    r12 = v3730;

    // 0x140c634d8: imul r8, rsi
    r8 = v3426;

    // 0x140c63515: mov rcx, rax
    rcx = v3863;

    // 0x140c6351c: mov r12, rax
    r12 = v3863;

    // 0x140c63542: mov r8, rcx
    r8 = v3927;

    // 0x140c6354f: mov rdx, qword ptr [rbp - 0x30]
    rdx = v3063;

    // 0x140c63553: mov r15, rdx
    r15 = v3933;

    // 0x140c63556: xor r15, rbx
    r15 = v3931;

    // 0x140c6355d: mov rcx, r15
    rcx = v3944;

    // 0x140c63564: mov rax, r15
    rax = v3944;

    // 0x140c63589: mov r14, rdx
    r14 = v3933;

    // 0x140c6358c: xor r14, rbx
    r14 = v4002;

    // 0x140c63593: mov rcx, r14
    rcx = v4013;

    // 0x140c6359a: mov r15, r14
    r15 = v4013;

    // 0x140c635cc: mov r15, rdx
    r15 = v3933;

    // 0x140c635cf: xor r15, r14
    r15 = v4080;

    // 0x140c635d6: mov rcx, r15
    rcx = v4091;

    // 0x140c635dd: mov rbx, r15
    rbx = v4091;

    // 0x140c635fb: mov r15, rdx
    r15 = v3933;

    // 0x140c635fe: xor r15, r14
    r15 = v4138;

    // 0x140c63605: mov rcx, r15
    rcx = v4149;

    // 0x140c6360c: mov r12, r15
    r12 = v4149;

    // 0x140c63623: mov r13, rcx
    r13 = v4180;

    // 0x140c63644: mov r14, rcx
    r14 = v4220;

    // 0x140c6365e: mov rdi, qword ptr [rbp - 0x18]
    rdi = v2919;

    // 0x140c63675: sub rbx, r10
    rbx = v4279;

    // 0x140c63678: imul rbx, rcx
    rbx = v4281;

    // 0x140c6367c: mov rcx, r13
    rcx = v4187;

    // 0x140c6368f: mov r15, rcx
    r15 = v4313;

    // 0x140c636a3: xor rdx, r8
    rdx = v4333;

    // 0x140c636aa: mov rcx, rdx
    rcx = v4342;

    // 0x140c636b1: mov rdi, rdx
    rdi = v4342;

    // 0x140c636cc: add rbx, r10
    rbx = v4289;

    // 0x140c636cf: mov rcx, rdi
    rcx = v4382;

    // 0x140c636ec: mov r14, r9
    r14 = v3020;

    // 0x140c636f6: mov rcx, r14
    rcx = v4439;

    // 0x140c636fd: mov r10, r14
    r10 = v4439;

    // 0x140c6370b: add rax, rbx
    rax = v4400;

    // 0x140c6371f: mov r14, r9
    r14 = v3020;

    // 0x140c63729: mov rcx, r14
    rcx = v4502;

    // 0x140c63730: mov r8, r14
    r8 = v4502;

    // 0x140c6374e: mov r14, r9
    r14 = v3020;

    // 0x140c63758: mov rcx, r14
    rcx = v4560;

    // 0x140c6375f: mov r15, r14
    r15 = v4560;

    // 0x140c6379a: mov r14, r9
    r14 = v3020;

    // 0x140c637a4: mov rcx, r14
    rcx = v4643;

    // 0x140c637ab: mov r15, r14
    r15 = v4643;

    // 0x140c637cc: mov r12, r11
    r12 = v2857;

    // 0x140c637d6: mov rdx, qword ptr [rbp - 0x10]
    rdx = v2885;

    // 0x140c637f2: imul rbx, rsi
    rbx = v4725;

    // 0x140c63810: mov rcx, r9
    rcx = v4775;

    // 0x140c63817: mov r14, r9
    r14 = v4775;

    // 0x140c63823: mov rdx, rdi
    rdx = v4804;

    // 0x140c6383b: mov r8, r14
    r8 = v4835;

    // 0x140c6384e: mov r15, qword ptr [rbp - 0x38]
    r15 = v3104;

    // 0x140c63852: mov r14, r15
    r14 = v4873;

    // 0x140c63855: xor r14, r10
    r14 = t10;

    // 0x140c63858: imul r14, r10
    r14 = t11;

    // 0x140c6385c: mov rcx, r14
    rcx = v4884;

    // 0x140c6385f: shr rcx, 0x3c
    rcx = t12;

    // 0x140c63863: mov r9, r14
    r9 = v4884;

    // 0x140c63866: shr r9, 0x20
    r9 = t13;

    // 0x140c6386a: shr r9, cl
    r9 = t14;

    // 0x140c6387a: xor r9, r14
    r9 = t15;

    // 0x140c6387d: imul r9, r10
    r9 = t16;

    // 0x140c6388b: mov r14, r15
    r14 = v4873;

    // 0x140c6388e: xor r14, r10
    r14 = t17;

    // 0x140c63891: imul r14, r10
    r14 = t18;

    // 0x140c63895: mov rcx, r14
    rcx = v4945;

    // 0x140c63898: shr rcx, 0x3c
    rcx = t19;

    // 0x140c6389c: mov r8, r14
    r8 = v4945;

    // 0x140c6389f: shr r8, 0x20
    r8 = t20;

    // 0x140c638a3: shr r8, cl
    r8 = t21;

    // 0x140c638a6: xor r8, r14
    r8 = t22;

    // 0x140c638a9: imul r8, r10
    r8 = t23;

    // 0x140c638ad: xor r9, r8
    r9 = t24;

    // 0x140c638ba: xor r14, r9
    r14 = t25;

    // 0x140c638c7: mov r10, r15
    r10 = v4873;

    // 0x140c638ca: mov r11, r15
    r11 = v4873;

    // 0x140c638cd: xor r10, r9
    r10 = t26;

    // 0x140c638d0: imul r10, r9
    r10 = t27;

    // 0x140c638d4: mov rcx, r10
    rcx = v5014;

    // 0x140c638d7: shr rcx, 0x3c
    rcx = t28;

    // 0x140c638db: mov r15, r10
    r15 = v5014;

    // 0x140c638de: shr r15, 0x20
    r15 = t29;

    // 0x140c638e2: shr r15, cl
    r15 = t30;

    // 0x140c638e5: xor r15, r10
    r15 = t31;

    // 0x140c638e8: imul r15, r9
    r15 = t32;

    // 0x140c638ec: xor r15, r8
    r15 = t33;

    // 0x140c638f9: xor rcx, r15
    rcx = t34;

    // 0x140c63903: mov rsi, qword ptr [rbp - 0x28]
    rsi = v3381;

    // 0x140c6390a: lea r9, [rbx + rdi]
    r9 = v4746;

    // 0x140c63926: imul r10, rdx
    r10 = v5097;

    // 0x140c6392a: or rcx, r14
    rcx = t35;

    // 0x140c6392d: sete r14b
    r14 = t36;

    // 0x140c6393b: mov r12, r11
    r12 = v5005;

    // 0x140c6393e: xor r12, r15
    r12 = t37;

    // 0x140c63941: imul r12, r15
    r12 = t38;

    // 0x140c63945: mov rcx, r12
    rcx = v5142;

    // 0x140c63948: shr rcx, 0x3c
    rcx = t39;

    // 0x140c6394c: mov r13, r12
    r13 = v5142;

    // 0x140c6394f: shr r13, 0x20
    r13 = t40;

    // 0x140c63953: shr r13, cl
    r13 = t41;

    // 0x140c63956: and r14b, sil
    r14 = t42;

    // 0x140c63959: xor r13, r12
    r13 = t43;

    // 0x140c6395c: imul r13, r15
    r13 = t44;

    // 0x140c63960: xor r13, r8
    r13 = t45;

    // 0x140c63975: sete dl
    rdx = t46;

    // 0x140c63978: movzx ecx, r14b
    rcx = t47;

    // 0x140c6397c: and edx, ecx
    rdx = t48;

    // 0x140c6397e: mov r15, rdx
    r15 = v5215;

    // 0x140c6398b: mov r14, r11
    r14 = v5005;

    // 0x140c6398e: xor r14, rsi
    r14 = t49;

    // 0x140c63991: imul r14, rsi
    r14 = t50;

    // 0x140c63995: mov rcx, r14
    rcx = v5235;

    // 0x140c63998: shr rcx, 0x3c
    rcx = t51;

    // 0x140c6399c: mov rdx, r14
    rdx = v5235;

    // 0x140c6399f: shr rdx, 0x20
    rdx = t52;

    // 0x140c639a3: shr rdx, cl
    rdx = t53;

    // 0x140c639a6: xor rdx, r14
    rdx = t54;

    // 0x140c639a9: imul rdx, rsi
    rdx = t55;

    // 0x140c639ad: xor rdx, r8
    rdx = t56;

    // 0x140c639b7: mov rcx, rdx
    rcx = v5275;

    // 0x140c639ba: sub rcx, rax
    rcx = t57;

    // 0x140c639bd: sub rcx, rbx
    rcx = t58;

    // 0x140c639c0: sub rcx, rdi
    rcx = v5303;

    // 0x140c639c3: sub rcx, r10
    rcx = t59;

    // 0x140c639d0: add rax, rcx
    rax = t60;

    // 0x140c639ea: imul rax, r15
    rax = t61;

    // 0x140c639f5: add rcx, rax
    rcx = t62;

    // 0x140c639fc: mov rdi, qword ptr [rbp - 0x48]
    rdi = v3130;

    // 0x140c63a00: mov r8, qword ptr [rbp - 0x50]
    r8 = v2844;

    // 0x140c63a04: sub r8, rdi
    r8 = t63;

    // 0x140c63a07: mov rax, qword ptr [rbp - 0xa0]
    rax = v3973;

    // 0x140c63a1c: mov rdx, qword ptr [rbp - 0x78]
    rdx = v2857;

    // 0x140c63a23: add rdi, rax
    rdi = v5397;

    // 0x140c63a50: xor rcx, qword ptr [rbp - 0xc8]
    rcx = t64;

    // 0x140c63a57: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v4313;

    // 0x140c63a5e: or rdx, qword ptr [rbp - 0xb8]
    rdx = v4261;

    // 0x140c63a65: imul r10, rdx
    r10 = v5444;

    // 0x140c63a69: mov r9, rdx
    r9 = v5480;

    // 0x140c63a70: add rax, r10
    rax = v5487;

    // 0x140c63a73: sub r8, rax
    r8 = t65;

    // 0x140c63a80: imul rax, rcx
    rax = t66;

    // 0x140c63a84: sub rcx, rdi
    rcx = t67;

    // 0x140c63a87: sub rcx, r10
    rcx = t68;

    // 0x140c63a8a: sub rax, rdi
    rax = t69;

    // 0x140c63a8d: sub rax, r10
    rax = t70;

    // 0x140c63a90: mov rsi, qword ptr [rbp - 0x40]
    rsi = v3022;

    // 0x140c63a94: sub rsi, rdi
    rsi = t71;

    // 0x140c63a97: sub rsi, r10
    rsi = t72;

    // 0x140c63a9d: imul rcx, qword ptr [rbp - 0x18]
    rcx = v5534;

    // 0x140c63aa2: sub rax, rcx
    rax = t73;

    // 0x140c63aa5: sub rsi, rcx
    rsi = t74;

    // 0x140c63aa8: mov rdx, r8
    rdx = v5512;

    // 0x140c63aab: sub rdx, rcx
    rdx = t75;

    // 0x140c63aae: add r10, rcx
    r10 = t76;

    // 0x140c63ab6: sub rsi, rax
    rsi = v5596;

    // 0x140c63ab9: sub rdx, rax
    rdx = v5606;

    // 0x140c63abc: add r10, rax
    r10 = v5614;

    // 0x140c63abf: imul rsi, qword ptr [rbp - 0x10]
    rsi = v5626;

    // 0x140c63ac4: sub rdx, rsi
    rdx = t77;

    // 0x140c63ac7: add r10, rsi
    r10 = t78;

    // 0x140c63aca: imul rdx, r15
    rdx = t79;

    // 0x140c63ace: mov rdi, rdx
    rdi = v5670;

    // 0x140c63ad1: mov r8, qword ptr [rbp - 0x30]
    r8 = v3063;

    // 0x140c63ad5: mov rcx, r8
    rcx = v5676;

    // 0x140c63ae6: mov rax, rcx
    rax = v5680;

    // 0x140c63aec: mov rsi, rax
    rsi = v5691;

    // 0x140c63aef: add r10, rdi
    r10 = t80;

    // 0x140c63afd: add rdi, rdx
    rdi = v5692;

    // 0x140c63b00: mov ecx, dword ptr [rbp - 0x20]
    rcx = t81;

    // 0x140c63b03: mov r13, qword ptr [rbp - 0x58]
    r13 = v3007;

    // 0x140c63b07: sub rcx, r13
    rcx = t82;

    // 0x140c63b0a: imul rcx, r9
    rcx = v5734;

    // 0x140c63b0e: add r13, rcx
    r13 = t83;

    // 0x140c63b2b: add rax, rsi
    rax = v5696;

    // 0x140c63b5e: mov r8, rax
    r8 = v5770;

    // 0x140c63b65: mov rdi, rax
    rdi = v5770;

    // 0x140c63ba9: mov r15, rax
    r15 = v5770;

    // 0x140c63c1f: sub r11, r13
    r11 = t84;

    // 0x140c63c22: mov r12, qword ptr [rbp - 0x18]
    r12 = v4733;

    // 0x140c63c26: imul r11, r12
    r11 = v6124;

    // 0x140c63c2a: sub rax, r13
    rax = t85;

    // 0x140c63c2d: mov rsi, qword ptr [rbp - 0x20]
    rsi = v3091;

    // 0x140c63c31: sub rsi, r13
    rsi = t86;

    // 0x140c63c34: lea rdx, [r11 + r13]
    rdx = t87;

    // 0x140c63c38: sub rax, r11
    rax = t88;

    // 0x140c63c3b: sub rsi, r11
    rsi = t89;

    // 0x140c63c3e: add r11, rcx
    r11 = t90;

    // 0x140c63c41: mov rbx, qword ptr [rbp - 0x80]
    rbx = v4804;

    // 0x140c63c49: add rdx, rax
    rdx = v6156;

    // 0x140c63c4c: sub rsi, rax
    rsi = v6166;

    // 0x140c63c4f: add r11, rax
    r11 = v6174;

    // 0x140c63c52: mov r8, qword ptr [rbp - 0x10]
    r8 = v5105;

    // 0x140c63c56: imul rsi, r8
    rsi = v6196;

    // 0x140c63c5a: add rdx, rsi
    rdx = t91;

    // 0x140c63c5d: add r11, rsi
    r11 = t92;

    // 0x140c63c60: neg r11
    r11 = t93;

    // 0x140c63c63: mov r9, qword ptr [rbp - 0x90]
    r9 = v5222;

    // 0x140c63c6a: imul r11, r9
    r11 = t94;

    // 0x140c63c6e: add r11, rdx
    r11 = t95;

    // 0x140c63c7b: mov r14, qword ptr [rbp - 0x78]
    r14 = v2857;

    // 0x140c63c86: mov rsi, qword ptr [rbp - 0x98]
    rsi = v3078;

    // 0x140c63c8d: add rax, rsi
    rax = t96;

    // 0x140c63c90: mov rdx, qword ptr [rbp - 0x40]
    rdx = v3022;

    // 0x140c63c94: sub rax, rdx
    rax = t97;

    // 0x140c63ca1: add rcx, rax
    rcx = t98;

    // 0x140c63ca4: imul rcx, r12
    rcx = v6300;

    // 0x140c63cb2: imul rax, rsi
    rax = t99;

    // 0x140c63cb6: sub rax, rdx
    rax = t100;

    // 0x140c63cb9: sub rax, rcx
    rax = t101;

    // 0x140c63cc6: add r10, rax
    r10 = t102;

    // 0x140c63cc9: mov rdi, rbx
    rdi = v6182;

    // 0x140c63cd0: add r10, rcx
    r10 = v6308;

    // 0x140c63cd3: mov rax, r9
    rax = v6242;

    // 0x140c63cd6: or rax, r8
    rax = t103;

    // 0x140c63cd9: lea rcx, [r10 + rdx]
    rcx = t104;

    // 0x140c63cdd: mov r8, rdx
    r8 = v6288;

    // 0x140c63ce0: neg r10
    r10 = t105;

    // 0x140c63ce3: imul r10, rax
    r10 = t106;

    // 0x140c63ce7: add r10, rcx
    r10 = t107;

    // 0x140c63cea: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v4220;

    // 0x140c63cf8: mov rsi, qword ptr [rbp - 0x68]
    rsi = v3050;

    // 0x140c63cfc: sub rsi, r8
    rsi = t108;

    // 0x140c63cff: mov r8b, byte ptr [rbp - 4]
    r8 = t109;

    // 0x140c63d03: mov ecx, r8d
    rcx = t110;

    // 0x140c63d09: or cl, bl
    rcx = t111;

    // 0x140c63d15: or r12, rdi
    r12 = v6132;

    // 0x140c63d18: or r12, rax
    r12 = t112;

    // 0x140c63d22: or r12, rax
    r12 = v6440;

    // 0x140c63d25: imul r12, rsi
    r12 = t113;

    // 0x140c63d36: mov rdi, qword ptr [rbp - 0x30]
    rdi = v3063;

    // 0x140c63d3a: mov rcx, rdi
    rcx = v6483;

    // 0x140c63d5a: mov eax, r8d
    rax = t114;

    // 0x140c63d5d: or al, byte ptr [rbp - 0x60]
    rax = t115;

    // 0x140c63d66: or rax, r9
    rax = v6242;

    // 0x140c63d6d: imul rdx, rax
    rdx = t116;

    // 0x140c63d71: add rcx, rdx
    rcx = t117;

    // 0x140c63d7d: mov rdx, qword ptr [rbp - 0x38]
    rdx = v3104;

    // 0x140c63d81: mov r9, rdx
    r9 = v6577;

    // 0x140c63d84: and r9, rax
    r9 = t118;

    // 0x140c63d87: mov rbx, rdi
    rbx = v6483;

    // 0x140c63d94: shr rdx, 0x1c
    rdx = t119;

    // 0x140c63d98: and rdx, rax
    rdx = t120;

    // 0x140c63d9b: mov rax, r9
    rax = v6581;

    // 0x140c63da2: mov r14, rax
    r14 = v6627;

    // 0x140c63da9: mov r8, r9
    r8 = v6581;

    // 0x140c63db0: mov rax, r8
    rax = v6646;

    // 0x140c63db7: mov rsi, rdx
    rsi = v6618;

    // 0x140c63dbe: mov rcx, rsi
    rcx = v6661;

    // 0x140c63dc5: add rcx, r14
    rcx = v6631;

    // 0x140c63dc8: mov r13, rcx
    r13 = v6674;

    // 0x140c63dcb: add rcx, rax
    rcx = v6652;

    // 0x140c63dce: add r12, qword ptr [rbp - 0x40]
    r12 = t121;

    // 0x140c63e2e: mov rdi, qword ptr [rbp - 0x30]
    rdi = v3063;

    // 0x140c63e42: mov rdi, qword ptr [rbp - 0x38]
    rdi = v3104;

    // 0x140c63e46: shr rdi, 0x38
    rdi = t122;

    // 0x140c63e56: mov rsi, rax
    rsi = v6720;

    // 0x140c63e91: mov r8, qword ptr [rbp - 0x110]
    r8 = v3331;

    // 0x140c63e98: mov r9, qword ptr [rbp - 0x100]
    r9 = v3529;

    // 0x140c63e9f: mov rbx, qword ptr [rbp - 0xf8]
    rbx = v3795;

    // 0x140c63ee3: mov rax, qword ptr [rbp - 0xb0]
    rax = v2673;

    // 0x140c63eea: mov rdx, qword ptr [rbp - 0x28]
    rdx = v5378;

    // 0x140c63ef1: mov rdx, qword ptr [rbp - 0x48]
    rdx = v5698;

    // 0x140c63f01: mov rdx, qword ptr [rbp - 0x60]
    rdx = v6692;

    // 0x140c63f0c: mov rdx, qword ptr [rbp - 0x68]
    rdx = v6556;

    // 0x140c63f17: mov rdx, rax
    rdx = v7148;

    // 0x140c63f38: mov rax, qword ptr [rbp - 0x38]
    rax = v3104;

    // 0x140c63f3c: sub rax, r15
    rax = t123;

    // 0x140c63f3f: imul rax, qword ptr [rbp - 0x70]
    rax = t124;

    // 0x140c63f44: add rax, r15
    rax = t125;

    // 0x140c63f47: mov r12, r15
    r12 = v7262;

    // 0x140c63f5f: mov r13, qword ptr [rbp - 0x118]
    r13 = v3117;

    // 0x140c63f66: sub r13, rcx
    r13 = t126;

    // 0x140c63f73: add r13, rax
    r13 = t127;

    // 0x140c63f76: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v3037;

    // 0x140c63f7d: mov rsi, qword ptr [rbp - 0x88]
    rsi = v2831;

    // 0x140c63f95: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v3973;

    // 0x140c63fc0: add rcx, rsi
    rcx = v7306;

    // 0x140c63fc6: mov r15, qword ptr [rbp - 0x40]
    r15 = v3022;

    // 0x140c63fca: add r15, rax
    r15 = t128;

    // 0x140c63fcd: imul r15, qword ptr [rbp - 0x50]
    r15 = v7389;

    // 0x140c63fdc: mov r11, qword ptr [rbp - 0x98]
    r11 = v3078;

    // 0x140c63fe3: imul r10, r11
    r10 = t129;

    // 0x140c63fe7: sub r11, rcx
    r11 = t130;

    // 0x140c63fea: add r11, qword ptr [rbp - 0x20]
    r11 = t131;

    // 0x140c63fee: sub r11, r15
    r11 = t132;

    // 0x140c63ffb: add rbx, r11
    rbx = t133;

    // 0x140c63ffe: imul rbx, qword ptr [rbp - 0x18]
    rbx = v7435;

    // 0x140c64003: sub r10, rcx
    r10 = t134;

    // 0x140c64006: sub r10, r15
    r10 = t135;

    // 0x140c64009: sub r10, rbx
    r10 = t136;

    // 0x140c64016: add r11, r10
    r11 = t137;

    // 0x140c64019: mov r10, qword ptr [rbp - 0x80]
    r10 = v4804;

    // 0x140c64021: sub rax, r15
    rax = t138;

    // 0x140c64024: sub rax, rbx
    rax = t139;

    // 0x140c64027: sub rax, r11
    rax = v7495;

    // 0x140c6402a: add rax, r12
    rax = t140;

    // 0x140c6402d: add rsi, r15
    rsi = v7397;

    // 0x140c64030: sub r13, rsi
    r13 = t141;

    // 0x140c64033: add r15, rcx
    r15 = t142;

    // 0x140c64036: sub r13, rbx
    r13 = t143;

    // 0x140c64039: add r15, rbx
    r15 = t144;

    // 0x140c6403c: sub r13, r11
    r13 = v7543;

    // 0x140c6403f: add r15, r11
    r15 = v7551;

    // 0x140c64042: mov r12, qword ptr [rbp - 0x10]
    r12 = v5105;

    // 0x140c64046: imul rax, r12
    rax = v7511;

    // 0x140c6404a: sub r13, rax
    r13 = t145;

    // 0x140c6404d: add r15, rax
    r15 = t146;

    // 0x140c6405a: add rax, r15
    rax = t147;

    // 0x140c6405d: mov rbx, qword ptr [rbp - 0x90]
    rbx = v5222;

    // 0x140c64064: imul r13, rbx
    r13 = t148;

    // 0x140c64068: add rax, r13
    rax = t149;

    // 0x140c6406b: mov r15, qword ptr [rbp - 0xb0]
    r15 = v2673;

    // 0x140c64079: add r14, r8
    r14 = v7337;

    // 0x140c6407c: mov r11, qword ptr [rbp - 0xc0]
    r11 = v3037;

    // 0x140c64083: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v4835;

    // 0x140c6408d: sub rcx, r8
    rcx = v7646;

    // 0x140c6409d: mov r8, qword ptr [rbp - 0xa8]
    r8 = v4313;

    // 0x140c640a8: sub rcx, rax
    rcx = v7654;

    // 0x140c640ab: mov rsi, rcx
    rsi = v7678;

    // 0x140c640bb: add rax, r14
    rax = v7634;

    // 0x140c640c2: add rax, rcx
    rax = v7698;

    // 0x140c640df: imul rcx, rbx
    rcx = t150;

    // 0x140c640e3: add rsi, rcx
    rsi = t151;

    // 0x140c640ed: mov rdi, qword ptr [rbp - 0x88]
    rdi = v2831;

    // 0x140c640f4: mov rcx, qword ptr [rbp - 0x120]
    rcx = v3810;

    // 0x140c6410f: add rax, rcx
    rax = v7765;

    // 0x140c6412c: imul rcx, rbx
    rcx = t152;

    // 0x140c64130: add rsi, rcx
    rsi = t153;

    // 0x140c64144: imul rax, rbx
    rax = t154;

    // 0x140c64152: add rcx, rax
    rcx = t155;

    // 0x140c6415c: mov rcx, qword ptr [rbp - 0x108]
    rcx = v4382;

    // 0x140c64163: mov rsi, qword ptr [rbp - 0xe8]
    rsi = v5275;

    // 0x140c6416a: sub rsi, rcx
    rsi = t156;

    // 0x140c64177: add rax, rsi
    rax = t157;

    // 0x140c6417d: mov rsi, rcx
    rsi = v7887;

    // 0x140c6418d: imul rax, rbx
    rax = t158;

    // 0x140c64191: add rcx, rax
    rcx = t159;

    // 0x140c641a5: add rax, r9
    rax = v7930;

    // 0x140c641a8: imul rax, qword ptr [rbp - 0xb8]
    rax = v7932;

    // 0x140c641c4: sub r9, rcx
    r9 = v7944;

    // 0x140c641d4: imul rsi, qword ptr [rbp - 0x18]
    rsi = v7976;

    // 0x140c641ed: sub r9, rdi
    r9 = v7988;

    // 0x140c641fd: imul r8, r12
    r8 = v8020;

    // 0x140c64211: imul r10, rbx
    r10 = t160;

    // 0x140c64215: add rdx, r11
    rdx = v7642;

    // 0x140c6421b: add rdx, rcx
    rdx = v8062;

    // 0x140c64221: add rdx, rdi
    rdx = v8078;

    // 0x140c64227: add rdx, r10
    rdx = t161;

    // 0x140c64234: add rax, rdx
    rax = t162;

    // 0x140c64237: add rax, qword ptr [rbp - 0x28]
    rax = t163;

    // 0x140c6423b: mov r12, r15
    r12 = v7621;

    // 0x140c64245: pop rbp
    rbp = v2057;

    // 0x14042d1e0: mov rsp, r12
    rsp = v8128;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7163;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6248;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v6383;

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
    r9 = v7198;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7211;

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
    rdi = v7283;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7613;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140172625: mov rsi, rcx
    rsi = v8156;

    // 0x140172632: movabs r9, 0xff51afd7ed558ccd
    r9 = 0xff51afd7ed558ccd;

    // 0x14017263c: mov r10, r8
    r10 = v8162;

    // 0x14017263f: imul r10, r9
    r10 = t164;

    // 0x140172643: mov rbx, r10
    rbx = v8298;

    // 0x140172646: shr rbx, 0x20
    rbx = t165;

    // 0x14017264a: mov rcx, r10
    rcx = v8298;

    // 0x14017264d: shr rcx, 0x3c
    rcx = t166;

    // 0x140172651: shr rbx, cl
    rbx = t167;

    // 0x140172654: xor rbx, r10
    rbx = t168;

    // 0x140172657: imul rbx, r9
    rbx = t169;

    // 0x14017265b: xor rbx, r8
    rbx = t170;

    // 0x140172661: mov r14, qword ptr gs:[0x188]
    r14 = 0x0;

    // 0x140172674: imul rcx, rbx
    rcx = t171;

    // 0x140172682: xor rdi, r8
    rdi = t172;

    // 0x140172685: xor rdi, rcx
    rdi = t173;

    // 0x140172688: imul rbx, rax
    rbx = t174;

    // 0x140172693: sub rax, rbx
    rax = t175;

    // 0x140172696: mov rcx, rdi
    rcx = v8373;

    // 0x140172699: call rax
    rsp = 0x7fff001fefa8;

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
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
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
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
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

    // 0x1404665ea: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1401fe606: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1401fe614: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x1401fe626: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2742;

    // 0x1401fe638: mov qword ptr [r12 + 0x1a8], rdx
    *(uint64_t*)0x7fff001fefe8 = v2755;

    // 0x1401fe64d: mov qword ptr [r12 + 0x1b0], rdx
    *(uint64_t*)0x7fff001feff0 = v2770;

    // 0x140c6315c: push rbp
    *(uint8_t*)0x7fff001fee37 = t232;
    *(uint8_t*)0x7fff001fee36 = t233;
    *(uint8_t*)0x7fff001fee35 = t234;
    *(uint8_t*)0x7fff001fee34 = t235;
    *(uint8_t*)0x7fff001fee33 = t236;
    *(uint8_t*)0x7fff001fee32 = t237;
    *(uint8_t*)0x7fff001fee31 = t238;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140c6316b: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0x7a;
    *(uint8_t*)0x7fff001fedae = 0xa9;
    *(uint8_t*)0x7fff001fedad = 0xc8;
    *(uint8_t*)0x7fff001fedac = 0x29;
    *(uint8_t*)0x7fff001fedab = 0xf5;
    *(uint8_t*)0x7fff001fedaa = 0xb;
    *(uint8_t*)0x7fff001feda9 = 0x1f;
    *(uint64_t*)0x7fff001feda8 = v2831;

    // 0x140c63177: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t260;
    *(uint8_t*)0x7fff001fede6 = t261;
    *(uint8_t*)0x7fff001fede5 = t262;
    *(uint8_t*)0x7fff001fede4 = t263;
    *(uint8_t*)0x7fff001fede3 = t264;
    *(uint8_t*)0x7fff001fede2 = t265;
    *(uint8_t*)0x7fff001fede1 = t266;
    *(uint64_t*)0x7fff001fede0 = v2844;

    // 0x140c6319c: cmp r11, rax
    *(bytes<0>*)<sym> = 0x1dfb6d240f43c268;

    // 0x140c631a5: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v2885;

    // 0x140c631be: cmp r11, rax
    *(bytes<0>*)<sym> = 0x6e8ae26885dd4714;

    // 0x140c631c5: mov qword ptr [rbp - 0x18], r8
    *(uint64_t*)0x7fff001fee18 = v2919;

    // 0x140c631d3: cmp r11, rax
    *(bytes<0>*)<sym> = 0x6e8ae26885dd4713;

    // 0x140c6320d: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t267;
    *(uint8_t*)0x7fff001fedde = t268;
    *(uint8_t*)0x7fff001feddd = t269;
    *(uint8_t*)0x7fff001feddc = t270;
    *(uint8_t*)0x7fff001feddb = t271;
    *(uint8_t*)0x7fff001fedda = t272;
    *(uint8_t*)0x7fff001fedd9 = t273;
    *(uint64_t*)0x7fff001fedd8 = v3007;

    // 0x140c6321b: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t274;
    *(uint8_t*)0x7fff001fedf6 = t275;
    *(uint8_t*)0x7fff001fedf5 = t276;
    *(uint8_t*)0x7fff001fedf4 = t277;
    *(uint8_t*)0x7fff001fedf3 = t278;
    *(uint8_t*)0x7fff001fedf2 = t279;
    *(uint8_t*)0x7fff001fedf1 = t280;
    *(uint64_t*)0x7fff001fedf0 = v3022;

    // 0x140c6322f: mov qword ptr [rbp - 0xc0], r13
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x1;
    *(uint8_t*)0x7fff001fed73 = 0x40;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x3d;
    *(uint64_t*)0x7fff001fed70 = v3037;

    // 0x140c6323e: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t281;
    *(uint8_t*)0x7fff001fedce = t282;
    *(uint8_t*)0x7fff001fedcd = t283;
    *(uint8_t*)0x7fff001fedcc = t284;
    *(uint8_t*)0x7fff001fedcb = t285;
    *(uint8_t*)0x7fff001fedca = t286;
    *(uint8_t*)0x7fff001fedc9 = t287;
    *(uint64_t*)0x7fff001fedc8 = v3050;

    // 0x140c6324a: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v3063;

    // 0x140c6325e: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = t288;
    *(uint8_t*)0x7fff001fed9e = t289;
    *(uint8_t*)0x7fff001fed9d = t290;
    *(uint8_t*)0x7fff001fed9c = t291;
    *(uint8_t*)0x7fff001fed9b = t292;
    *(uint8_t*)0x7fff001fed9a = t293;
    *(uint8_t*)0x7fff001fed99 = t294;
    *(uint64_t*)0x7fff001fed98 = v3078;

    // 0x140c6326d: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = t295;
    *(uint8_t*)0x7fff001fee16 = t296;
    *(uint8_t*)0x7fff001fee15 = t297;
    *(uint8_t*)0x7fff001fee14 = t298;
    *(uint8_t*)0x7fff001fee13 = t299;
    *(uint8_t*)0x7fff001fee12 = t300;
    *(uint8_t*)0x7fff001fee11 = t301;
    *(uint64_t*)0x7fff001fee10 = v3091;

    // 0x140c63279: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t302;
    *(uint8_t*)0x7fff001fedfe = t303;
    *(uint8_t*)0x7fff001fedfd = t304;
    *(uint8_t*)0x7fff001fedfc = t305;
    *(uint8_t*)0x7fff001fedfb = t306;
    *(uint8_t*)0x7fff001fedfa = t307;
    *(uint8_t*)0x7fff001fedf9 = t308;
    *(uint64_t*)0x7fff001fedf8 = v3104;

    // 0x140c63285: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = t309;
    *(uint8_t*)0x7fff001fed1e = t310;
    *(uint8_t*)0x7fff001fed1d = t311;
    *(uint8_t*)0x7fff001fed1c = t312;
    *(uint8_t*)0x7fff001fed1b = t313;
    *(uint8_t*)0x7fff001fed1a = t314;
    *(uint8_t*)0x7fff001fed19 = t315;
    *(uint64_t*)0x7fff001fed18 = v3117;

    // 0x140c63294: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v3130;

    // 0x140c632aa: mov qword ptr [r15 + rsi], r14
    *(uint8_t*)0x7fff001fed0f = t316;
    *(uint8_t*)0x7fff001fed0e = t317;
    *(uint8_t*)0x7fff001fed0d = t318;
    *(uint8_t*)0x7fff001fed0c = t319;
    *(uint8_t*)0x7fff001fed0b = t320;
    *(uint8_t*)0x7fff001fed0a = t321;
    *(uint8_t*)0x7fff001fed09 = t322;
    *(uint64_t*)0x7fff001fed08 = v3035;

    // 0x140c632df: mov dword ptr [r10 + rsi], edx
    *(uint8_t*)0x7fff001fed0b = t299;
    *(uint8_t*)0x7fff001fed0a = t300;
    *(uint8_t*)0x7fff001fed09 = t301;
    *(uint32_t*)0x7fff001fed08 = t323;

    // 0x140c632ed: mov qword ptr [rbp - 0xc8], rdi
    *(uint8_t*)0x7fff001fed6f = t324;
    *(uint8_t*)0x7fff001fed6e = t325;
    *(uint8_t*)0x7fff001fed6d = t326;
    *(uint8_t*)0x7fff001fed6c = t327;
    *(uint8_t*)0x7fff001fed6b = t328;
    *(uint8_t*)0x7fff001fed6a = t329;
    *(uint8_t*)0x7fff001fed69 = t330;
    *(uint64_t*)0x7fff001fed68 = v3076;

    // 0x140c63350: mov qword ptr [rbp - 0x110], r8
    *(uint8_t*)0x7fff001fed27 = 0x28;
    *(uint8_t*)0x7fff001fed26 = 0x2b;
    *(uint8_t*)0x7fff001fed25 = 0xbe;
    *(uint8_t*)0x7fff001fed24 = 0xfd;
    *(uint8_t*)0x7fff001fed23 = 0x60;
    *(uint8_t*)0x7fff001fed22 = 0xe8;
    *(uint8_t*)0x7fff001fed21 = 0xcc;
    *(uint64_t*)0x7fff001fed20 = v3331;

    // 0x140c63361: cmp r11, rsi
    *(bytes<0>*)<sym> = 0x6be346165d6311d;

    // 0x140c63374: cmp r11, r15
    *(bytes<0>*)<sym> = 0x6be346165d6311e;

    // 0x140c633f3: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v3381;

    // 0x140c633fa: mov qword ptr [rbp - 0x100], r10
    *(uint8_t*)0x7fff001fed37 = t331;
    *(uint8_t*)0x7fff001fed36 = t332;
    *(uint8_t*)0x7fff001fed35 = t333;
    *(uint8_t*)0x7fff001fed34 = t334;
    *(uint8_t*)0x7fff001fed33 = t335;
    *(uint8_t*)0x7fff001fed32 = t336;
    *(uint8_t*)0x7fff001fed31 = t337;
    *(uint64_t*)0x7fff001fed30 = v3529;

    // 0x140c63430: mov qword ptr [rbp - 0xb0], r12
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x7f;
    *(uint8_t*)0x7fff001fed84 = 0xff;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x1f;
    *(uint8_t*)0x7fff001fed81 = 0xee;
    *(uint64_t*)0x7fff001fed80 = v2673;

    // 0x140c634dc: mov qword ptr [rbp - 0xf8], r8
    *(uint8_t*)0x7fff001fed3f = 0xd7;
    *(uint8_t*)0x7fff001fed3e = 0xd4;
    *(uint8_t*)0x7fff001fed3d = 0xc1;
    *(uint8_t*)0x7fff001fed3c = 0x1;
    *(uint8_t*)0x7fff001fed3b = 0x9f;
    *(uint8_t*)0x7fff001fed3a = 0x37;
    *(uint8_t*)0x7fff001fed39 = 0x23;
    *(uint64_t*)0x7fff001fed38 = v3795;

    // 0x140c634e6: mov qword ptr [rbp - 0x120], r13
    *(uint8_t*)0x7fff001fed17 = 0x73;
    *(uint8_t*)0x7fff001fed16 = 0xba;
    *(uint8_t*)0x7fff001fed15 = 0x29;
    *(uint8_t*)0x7fff001fed14 = 0x28;
    *(uint8_t*)0x7fff001fed13 = 0xd7;
    *(uint8_t*)0x7fff001fed12 = 0xc4;
    *(uint8_t*)0x7fff001fed11 = 0xc4;
    *(uint64_t*)0x7fff001fed10 = v3810;

    // 0x140c6353c: cmp r12, rax
    *(bytes<0>*)<sym> = 0x9c736c3953662f9a;

    // 0x140c63571: mov qword ptr [rbp - 0xa0], r8
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v3973;

    // 0x140c635bb: mov qword ptr [rbp - 0xe0], rsi
    *(uint8_t*)0x7fff001fed57 = 0xf1;
    *(uint8_t*)0x7fff001fed56 = 0xad;
    *(uint8_t*)0x7fff001fed55 = 0x5;
    *(uint8_t*)0x7fff001fed54 = 0xe3;
    *(uint8_t*)0x7fff001fed53 = 0x9f;
    *(uint8_t*)0x7fff001fed52 = 0xac;
    *(uint8_t*)0x7fff001fed51 = 0x63;
    *(uint64_t*)0x7fff001fed50 = v4062;

    // 0x140c63626: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = 0x33;
    *(uint8_t*)0x7fff001fed5e = 0x42;
    *(uint8_t*)0x7fff001fed5d = 0xf;
    *(uint8_t*)0x7fff001fed5c = 0xc6;
    *(uint8_t*)0x7fff001fed5b = 0xfe;
    *(uint8_t*)0x7fff001fed5a = 0x69;
    *(uint8_t*)0x7fff001fed59 = 0x17;
    *(uint64_t*)0x7fff001fed58 = v4180;

    // 0x140c63647: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = 0xa9;
    *(uint8_t*)0x7fff001fed66 = 0x9f;
    *(uint8_t*)0x7fff001fed65 = 0xd8;
    *(uint8_t*)0x7fff001fed64 = 0xad;
    *(uint8_t*)0x7fff001fed63 = 0xb3;
    *(uint8_t*)0x7fff001fed62 = 0x8;
    *(uint8_t*)0x7fff001fed61 = 0x73;
    *(uint64_t*)0x7fff001fed60 = v4220;

    // 0x140c63664: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v4261;

    // 0x140c63692: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v4313;

    // 0x140c636c5: mov qword ptr [rbp - 0x108], rdi
    *(uint8_t*)0x7fff001fed2f = 0x76;
    *(uint8_t*)0x7fff001fed2e = 0xa1;
    *(uint8_t*)0x7fff001fed2d = 0xd1;
    *(uint8_t*)0x7fff001fed2c = 0xc5;
    *(uint8_t*)0x7fff001fed2b = 0x95;
    *(uint8_t*)0x7fff001fed2a = 0x80;
    *(uint8_t*)0x7fff001fed29 = 0xed;
    *(uint64_t*)0x7fff001fed28 = v4382;

    // 0x140c637cf: mov qword ptr [rbp - 0x78], r11
    *(uint8_t*)0x7fff001fedbf = 0xe5;
    *(uint8_t*)0x7fff001fedbe = 0xd2;
    *(uint8_t*)0x7fff001fedbd = 0xf1;
    *(uint8_t*)0x7fff001fedbc = 0x66;
    *(uint8_t*)0x7fff001fedbb = 0xf3;
    *(uint8_t*)0x7fff001fedba = 0xbb;
    *(uint8_t*)0x7fff001fedb9 = 0xd5;
    *(uint64_t*)0x7fff001fedb8 = v2857;

    // 0x140c637ee: mov qword ptr [rbp - 0x18], rsi
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v4733;

    // 0x140c63826: mov qword ptr [rbp - 0x80], rdi
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v4804;

    // 0x140c63834: mov qword ptr [rbp - 0xf0], r14
    *(uint8_t*)0x7fff001fed47 = 0xbf;
    *(uint8_t*)0x7fff001fed46 = 0xaa;
    *(uint8_t*)0x7fff001fed45 = 0xf6;
    *(uint8_t*)0x7fff001fed44 = 0x14;
    *(uint8_t*)0x7fff001fed43 = 0x72;
    *(uint8_t*)0x7fff001fed42 = 0x6d;
    *(uint8_t*)0x7fff001fed41 = 0x81;
    *(uint64_t*)0x7fff001fed40 = v4835;

    // 0x140c63922: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5105;

    // 0x140c6396d: cmp r13, rcx
    *(bytes<0>*)<sym> = t338;

    // 0x140c63978: movzx ecx, r14b
    *(bytes<0>*)<sym> = t339;
    *(bytes<0>*)<sym> = t340;

    // 0x140c6397c: and edx, ecx
    *(bytes<0>*)<sym> = t341;

    // 0x140c639b0: mov qword ptr [rbp - 0xe8], rdx
    *(uint8_t*)0x7fff001fed4f = t342;
    *(uint8_t*)0x7fff001fed4e = t343;
    *(uint8_t*)0x7fff001fed4d = t344;
    *(uint8_t*)0x7fff001fed4c = t345;
    *(uint8_t*)0x7fff001fed4b = t346;
    *(uint8_t*)0x7fff001fed4a = t347;
    *(uint8_t*)0x7fff001fed49 = t348;
    *(uint64_t*)0x7fff001fed48 = v5275;

    // 0x140c639ee: mov qword ptr [rbp - 0x90], r15
    *(uint8_t*)0x7fff001feda7 = t349;
    *(uint8_t*)0x7fff001feda6 = t350;
    *(uint8_t*)0x7fff001feda5 = t351;
    *(uint8_t*)0x7fff001feda4 = t352;
    *(uint8_t*)0x7fff001feda3 = t353;
    *(uint8_t*)0x7fff001feda2 = t354;
    *(uint8_t*)0x7fff001feda1 = t355;
    *(uint64_t*)0x7fff001feda0 = v5222;

    // 0x140c639f8: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t356;
    *(uint8_t*)0x7fff001fee0e = t357;
    *(uint8_t*)0x7fff001fee0d = t358;
    *(uint8_t*)0x7fff001fee0c = t359;
    *(uint8_t*)0x7fff001fee0b = t360;
    *(uint8_t*)0x7fff001fee0a = t361;
    *(uint8_t*)0x7fff001fee09 = t362;
    *(uint64_t*)0x7fff001fee08 = v5378;

    // 0x140c63a6c: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v5480;

    // 0x140c63af2: mov qword ptr [rbp - 0x48], r10
    *(uint8_t*)0x7fff001fedef = t363;
    *(uint8_t*)0x7fff001fedee = t364;
    *(uint8_t*)0x7fff001feded = t365;
    *(uint8_t*)0x7fff001fedec = t366;
    *(uint8_t*)0x7fff001fedeb = t367;
    *(uint8_t*)0x7fff001fedea = t368;
    *(uint8_t*)0x7fff001fede9 = t369;
    *(uint64_t*)0x7fff001fede8 = v5698;

    // 0x140c63b00: mov ecx, dword ptr [rbp - 0x20]
    *(bytes<0>*)<sym> = t323;

    // 0x140c63b74: cmp r10d, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c63b7c: cmp r11d, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c63bb4: test r8d, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c63bc2: cmp r9d, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c63bcc: cmp r14d, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c63bdd: test edi, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c63c82: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0x7f;
    *(uint8_t*)0x7fff001fee16 = 0x5e;
    *(uint8_t*)0x7fff001fee15 = 0x11;
    *(uint8_t*)0x7fff001fee14 = 0x30;
    *(uint8_t*)0x7fff001fee13 = 0x55;
    *(uint8_t*)0x7fff001fee12 = 0x33;
    *(uint8_t*)0x7fff001fee11 = 0xf7;
    *(uint64_t*)0x7fff001fee10 = v6260;

    // 0x140c63d03: mov ecx, r8d
    *(bytes<0>*)<sym> = t370;

    // 0x140c63d5a: mov eax, r8d
    *(bytes<0>*)<sym> = t370;

    // 0x140c63d69: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t371;
    *(uint8_t*)0x7fff001fedc6 = t372;
    *(uint8_t*)0x7fff001fedc5 = t373;
    *(uint8_t*)0x7fff001fedc4 = t374;
    *(uint8_t*)0x7fff001fedc3 = t353;
    *(uint8_t*)0x7fff001fedc2 = t354;
    *(uint8_t*)0x7fff001fedc1 = t355;
    *(uint64_t*)0x7fff001fedc0 = v6534;

    // 0x140c63d74: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = t375;
    *(uint8_t*)0x7fff001fedce = t376;
    *(uint8_t*)0x7fff001fedcd = t377;
    *(uint8_t*)0x7fff001fedcc = t378;
    *(uint8_t*)0x7fff001fedcb = t379;
    *(uint8_t*)0x7fff001fedca = t380;
    *(uint8_t*)0x7fff001fedc9 = t381;
    *(uint64_t*)0x7fff001fedc8 = v6556;

    // 0x140c63da5: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v6627;

    // 0x140c63dd2: mov qword ptr [rbp - 0x60], r12
    *(uint8_t*)0x7fff001fedd7 = t382;
    *(uint8_t*)0x7fff001fedd6 = t383;
    *(uint8_t*)0x7fff001fedd5 = t384;
    *(uint8_t*)0x7fff001fedd4 = t385;
    *(uint8_t*)0x7fff001fedd3 = t386;
    *(uint8_t*)0x7fff001fedd2 = t387;
    *(uint8_t*)0x7fff001fedd1 = t388;
    *(uint64_t*)0x7fff001fedd0 = v6692;

    // 0x140c63e13: mov dword ptr [rbp - 4], r12d
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint32_t*)0x7fff001fee2c = 0x0;

    // 0x140c63e25: cmp r15d, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c63e5f: cmp qword ptr [rbp - 0x58], r13
    *(bytes<0>*)<sym> = v6627;

    // 0x140c63e66: cmp rax, r13
    *(bytes<0>*)<sym> = v6720;

    // 0x140c63e87: cmp r14d, dword ptr [rbp - 4]
    *(bytes<0>*)<sym> = 0x5d5b2530;

    // 0x140c63ea6: mov qword ptr [rbx + r8], r9
    *(uint8_t*)0x7fff001ff00f = t389;
    *(uint8_t*)0x7fff001ff00e = t390;
    *(uint8_t*)0x7fff001ff00d = t391;
    *(uint8_t*)0x7fff001ff00c = t392;
    *(uint8_t*)0x7fff001ff00b = t393;
    *(uint8_t*)0x7fff001ff00a = t394;
    *(uint8_t*)0x7fff001ff009 = t395;
    *(uint64_t*)0x7fff001ff008 = v7006;

    // 0x140c63ec6: cmp r12d, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c63ed1: test eax, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c63ee0: cmp r8d, edi
    *(bytes<0>*)<sym> = 0x697c7f81;

    // 0x140c63eee: mov qword ptr [rax], rdx
    *(uint8_t*)0x7fff001fee47 = t396;
    *(uint8_t*)0x7fff001fee46 = t397;
    *(uint8_t*)0x7fff001fee45 = t398;
    *(uint8_t*)0x7fff001fee44 = t399;
    *(uint8_t*)0x7fff001fee43 = t400;
    *(uint8_t*)0x7fff001fee42 = t401;
    *(uint8_t*)0x7fff001fee41 = t402;
    *(uint64_t*)0x7fff001fee40 = v7150;

    // 0x140c63ef5: mov qword ptr [rax + 8], rdx
    *(uint8_t*)0x7fff001fee4f = t403;
    *(uint8_t*)0x7fff001fee4e = t404;
    *(uint8_t*)0x7fff001fee4d = t405;
    *(uint8_t*)0x7fff001fee4c = t406;
    *(uint8_t*)0x7fff001fee4b = t407;
    *(uint8_t*)0x7fff001fee4a = t408;
    *(uint8_t*)0x7fff001fee49 = t409;
    *(uint64_t*)0x7fff001fee48 = v7163;

    // 0x140c63ef9: mov qword ptr [rax + 0x30], r11
    *(uint8_t*)0x7fff001fee77 = t410;
    *(uint8_t*)0x7fff001fee76 = t411;
    *(uint8_t*)0x7fff001fee75 = t412;
    *(uint8_t*)0x7fff001fee74 = t413;
    *(uint8_t*)0x7fff001fee73 = t414;
    *(uint8_t*)0x7fff001fee72 = t415;
    *(uint8_t*)0x7fff001fee71 = t416;
    *(uint64_t*)0x7fff001fee70 = v6248;

    // 0x140c63efd: mov qword ptr [rax + 0x50], r10
    *(uint8_t*)0x7fff001fee97 = t417;
    *(uint8_t*)0x7fff001fee96 = t418;
    *(uint8_t*)0x7fff001fee95 = t419;
    *(uint8_t*)0x7fff001fee94 = t420;
    *(uint8_t*)0x7fff001fee93 = t421;
    *(uint8_t*)0x7fff001fee92 = t422;
    *(uint8_t*)0x7fff001fee91 = t423;
    *(uint64_t*)0x7fff001fee90 = v6383;

    // 0x140c63f05: mov qword ptr [rax + 0xe8], rdx
    *(uint8_t*)0x7fff001fef2f = t424;
    *(uint8_t*)0x7fff001fef2e = t425;
    *(uint8_t*)0x7fff001fef2d = t426;
    *(uint8_t*)0x7fff001fef2c = t427;
    *(uint8_t*)0x7fff001fef2b = t428;
    *(uint8_t*)0x7fff001fef2a = t429;
    *(uint8_t*)0x7fff001fef29 = t430;
    *(uint64_t*)0x7fff001fef28 = v7198;

    // 0x140c63f10: mov qword ptr [rax + 0xf0], rdx
    *(uint8_t*)0x7fff001fef37 = t431;
    *(uint8_t*)0x7fff001fef36 = t432;
    *(uint8_t*)0x7fff001fef35 = t433;
    *(uint8_t*)0x7fff001fef34 = t434;
    *(uint8_t*)0x7fff001fef33 = t435;
    *(uint8_t*)0x7fff001fef32 = t436;
    *(uint8_t*)0x7fff001fef31 = t437;
    *(uint64_t*)0x7fff001fef30 = v7211;

    // 0x140c63f4a: mov qword ptr [rdx + 0x158], rax
    *(uint8_t*)0x7fff001fef9f = t438;
    *(uint8_t*)0x7fff001fef9e = t439;
    *(uint8_t*)0x7fff001fef9d = t440;
    *(uint8_t*)0x7fff001fef9c = t441;
    *(uint8_t*)0x7fff001fef9b = t442;
    *(uint8_t*)0x7fff001fef9a = t443;
    *(uint8_t*)0x7fff001fef99 = t444;
    *(uint64_t*)0x7fff001fef98 = v7283;

    // 0x140c64072: mov qword ptr [r15 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t445;
    *(uint8_t*)0x7fff001fefb6 = t446;
    *(uint8_t*)0x7fff001fefb5 = t447;
    *(uint8_t*)0x7fff001fefb4 = t448;
    *(uint8_t*)0x7fff001fefb3 = t449;
    *(uint8_t*)0x7fff001fefb2 = t450;
    *(uint8_t*)0x7fff001fefb1 = t451;
    *(uint64_t*)0x7fff001fefb0 = v7613;

    // 0x140c640e6: mov qword ptr [r15 + 0x198], rsi
    *(uint8_t*)0x7fff001fefdf = t452;
    *(uint8_t*)0x7fff001fefde = t453;
    *(uint8_t*)0x7fff001fefdd = t454;
    *(uint8_t*)0x7fff001fefdc = t455;
    *(uint8_t*)0x7fff001fefdb = t456;
    *(uint8_t*)0x7fff001fefda = t457;
    *(uint8_t*)0x7fff001fefd9 = t458;
    *(uint64_t*)0x7fff001fefd8 = v7742;

    // 0x140c64133: mov qword ptr [r15 + 0x1a0], rsi
    *(uint8_t*)0x7fff001fefe7 = t459;
    *(uint8_t*)0x7fff001fefe6 = t460;
    *(uint8_t*)0x7fff001fefe5 = t461;
    *(uint8_t*)0x7fff001fefe4 = t462;
    *(uint8_t*)0x7fff001fefe3 = t463;
    *(uint8_t*)0x7fff001fefe2 = t464;
    *(uint8_t*)0x7fff001fefe1 = t465;
    *(uint64_t*)0x7fff001fefe0 = v7819;

    // 0x140c64155: mov qword ptr [r15 + 0x1a8], rcx
    *(uint8_t*)0x7fff001fefef = t466;
    *(uint8_t*)0x7fff001fefee = t467;
    *(uint8_t*)0x7fff001fefed = t468;
    *(uint8_t*)0x7fff001fefec = t469;
    *(uint8_t*)0x7fff001fefeb = t470;
    *(uint8_t*)0x7fff001fefea = t471;
    *(uint8_t*)0x7fff001fefe9 = t472;
    *(uint64_t*)0x7fff001fefe8 = v7846;

    // 0x140c64194: mov qword ptr [r15 + 0x1b0], rcx
    *(uint8_t*)0x7fff001feff7 = t473;
    *(uint8_t*)0x7fff001feff6 = t474;
    *(uint8_t*)0x7fff001feff5 = t475;
    *(uint8_t*)0x7fff001feff4 = t476;
    *(uint8_t*)0x7fff001feff3 = t477;
    *(uint8_t*)0x7fff001feff2 = t478;
    *(uint8_t*)0x7fff001feff1 = t479;
    *(uint64_t*)0x7fff001feff0 = v7911;

    // 0x14042d1e3: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x42;
    *(uint8_t*)0x7fff001fee39 = 0xd1;
    *(uint64_t*)0x7fff001fee38 = 0x14042d1e8;

    // 0x14042d1f0: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x42;
    *(uint8_t*)0x7fff001feff9 = 0xd1;
    *(uint64_t*)0x7fff001feff8 = 0x14042d1f4;

    // 0x14017261c: push r14
    *(uint8_t*)0x7fff001feff7 = t480;
    *(uint8_t*)0x7fff001feff6 = t481;
    *(uint8_t*)0x7fff001feff5 = t482;
    *(uint8_t*)0x7fff001feff4 = t483;
    *(uint8_t*)0x7fff001feff3 = t484;
    *(uint8_t*)0x7fff001feff2 = t485;
    *(uint8_t*)0x7fff001feff1 = t486;
    *(uint64_t*)0x7fff001feff0 = v8168;

    // 0x14017261e: push rsi
    *(uint8_t*)0x7fff001fefef = t487;
    *(uint8_t*)0x7fff001fefee = t488;
    *(uint8_t*)0x7fff001fefed = t489;
    *(uint8_t*)0x7fff001fefec = t490;
    *(uint8_t*)0x7fff001fefeb = t491;
    *(uint8_t*)0x7fff001fefea = t492;
    *(uint8_t*)0x7fff001fefe9 = t493;
    *(uint64_t*)0x7fff001fefe8 = v8176;

    // 0x14017261f: push rdi
    *(uint8_t*)0x7fff001fefe7 = t494;
    *(uint8_t*)0x7fff001fefe6 = t495;
    *(uint8_t*)0x7fff001fefe5 = t496;
    *(uint8_t*)0x7fff001fefe4 = t497;
    *(uint8_t*)0x7fff001fefe3 = t498;
    *(uint8_t*)0x7fff001fefe2 = t499;
    *(uint8_t*)0x7fff001fefe1 = t500;
    *(uint64_t*)0x7fff001fefe0 = v8208;

    // 0x140172620: push rbx
    *(uint8_t*)0x7fff001fefdf = t501;
    *(uint8_t*)0x7fff001fefde = t502;
    *(uint8_t*)0x7fff001fefdd = t503;
    *(uint8_t*)0x7fff001fefdc = t504;
    *(uint8_t*)0x7fff001fefdb = t505;
    *(uint8_t*)0x7fff001fefda = t506;
    *(uint8_t*)0x7fff001fefd9 = t507;
    *(uint64_t*)0x7fff001fefd8 = v8206;

    // 0x14017265e: mov qword ptr [rsi], rdx
    *(uint8_t*)0x7 = t508;
    *(uint8_t*)0x6 = t509;
    *(uint8_t*)0x5 = t510;
    *(uint8_t*)0x4 = t511;
    *(uint8_t*)0x3 = t512;
    *(uint8_t*)0x2 = t513;
    *(uint8_t*)0x1 = t514;
    *(uint64_t*)0x0 = v8212;

    // 0x140172699: call rax
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x17;
    *(uint8_t*)0x7fff001fefa9 = 0x26;
    *(uint64_t*)0x7fff001fefa8 = 0x14017269b;

    // 0x73e91e6596baf297: add byte ptr [rax], al
    *(uint8_t*)0x73e91e6596baf297 = t515;
    *(uint8_t*)0x73e91e6596baf297 = t515;

    // 0x73e91e6596baf299: add byte ptr [rax], al
    *(uint8_t*)0x73e91e6596baf297 = t516;
    *(uint8_t*)0x73e91e6596baf297 = t516;

    // 0x73e91e6596baf29b: add byte ptr [rax], al
    *(uint8_t*)0x73e91e6596baf297 = t517;
    *(uint8_t*)0x73e91e6596baf297 = t517;

    // 0x73e91e6596baf29d: add byte ptr [rax], al
    *(uint8_t*)0x73e91e6596baf297 = t518;
    *(uint8_t*)0x73e91e6596baf297 = t518;

    // 0x73e91e6596baf29f: add byte ptr [rax], al
    *(uint8_t*)0x73e91e6596baf297 = t519;
    *(uint8_t*)0x73e91e6596baf297 = t519;

    // 0x73e91e6596baf2a1: add byte ptr [rax], al
    *(uint8_t*)0x73e91e6596baf297 = t520;
    *(uint8_t*)0x73e91e6596baf297 = t520;

    // 0x73e91e6596baf2a3: add byte ptr [rax], al
    *(uint8_t*)0x73e91e6596baf297 = t521;
    *(uint8_t*)0x73e91e6596baf297 = t521;

    // 0x73e91e6596baf2a5: add byte ptr [rax], al
    *(uint8_t*)0x73e91e6596baf297 = t522;
    *(uint8_t*)0x73e91e6596baf297 = t522;

    // 0x73e91e6596baf2a7: add byte ptr [rax], al
    *(uint8_t*)0x73e91e6596baf297 = t523;
    *(uint8_t*)0x73e91e6596baf297 = t523;

    // 0x73e91e6596baf2a9: add byte ptr [rax], al
    *(uint8_t*)0x73e91e6596baf297 = t524;
    *(uint8_t*)0x73e91e6596baf297 = t524;

    // 0x73e91e6596baf2ab: add byte ptr [rax], al
    *(uint8_t*)0x73e91e6596baf297 = t525;
    *(uint8_t*)0x73e91e6596baf297 = t525;

    // 0x73e91e6596baf2ad: add byte ptr [rax], al
    *(uint8_t*)0x73e91e6596baf297 = t526;
    *(uint8_t*)0x73e91e6596baf297 = t526;

    // 0x73e91e6596baf2af: add byte ptr [rax], al
    *(uint8_t*)0x73e91e6596baf297 = t527;
    *(uint8_t*)0x73e91e6596baf297 = t527;

    // 0x73e91e6596baf2b1: add byte ptr [rax], al
    *(uint8_t*)0x73e91e6596baf297 = t528;
    *(uint8_t*)0x73e91e6596baf297 = t528;

    // 0x73e91e6596baf2b3: add byte ptr [rax], al
    *(uint8_t*)0x73e91e6596baf297 = t529;
    *(uint8_t*)0x73e91e6596baf297 = t529;

    // 0x73e91e6596baf2b5: add byte ptr [rax], al
    *(uint8_t*)0x73e91e6596baf297 = t530;
    *(uint8_t*)0x73e91e6596baf297 = t530;

    // 0x73e91e6596baf2b7: add byte ptr [rax], al
    *(uint8_t*)0x73e91e6596baf297 = t531;
    *(uint8_t*)0x73e91e6596baf297 = t531;

    // 0x73e91e6596baf2b9: add byte ptr [rax], al
    *(uint8_t*)0x73e91e6596baf297 = t532;
    *(uint8_t*)0x73e91e6596baf297 = t532;

    // 0x73e91e6596baf2bb: add byte ptr [rax], al
    *(uint8_t*)0x73e91e6596baf297 = t533;
    *(uint8_t*)0x73e91e6596baf297 = t533;

    // 0x73e91e6596baf2bd: add byte ptr [rax], al
    *(uint8_t*)0x73e91e6596baf297 = t534;
    *(uint8_t*)0x73e91e6596baf297 = t534;

    // 0x73e91e6596baf2bf: add byte ptr [rax], al
    *(uint8_t*)0x73e91e6596baf297 = t535;
    *(uint8_t*)0x73e91e6596baf297 = t535;

    // 0x73e91e6596baf2c1: add byte ptr [rax], al
    *(uint8_t*)0x73e91e6596baf297 = t536;
    *(uint8_t*)0x73e91e6596baf297 = t536;

    // 0x73e91e6596baf2c3: add byte ptr [rax], al
    *(uint8_t*)0x73e91e6596baf297 = t537;
    *(uint8_t*)0x73e91e6596baf297 = t537;

    // 0x73e91e6596baf2c5: add byte ptr [rax], al
    *(uint8_t*)0x73e91e6596baf297 = t538;
    *(uint8_t*)0x73e91e6596baf297 = t538;

    // 0x73e91e6596baf2c7: add byte ptr [rax], al
    *(uint8_t*)0x73e91e6596baf297 = t539;
    *(uint8_t*)0x73e91e6596baf297 = t539;

    // 0x73e91e6596baf2c9: add byte ptr [rax], al
    *(uint8_t*)0x73e91e6596baf297 = t540;
    *(uint8_t*)0x73e91e6596baf297 = t540;

    // 0x73e91e6596baf2cb: add byte ptr [rax], al
    *(uint8_t*)0x73e91e6596baf297 = t541;
    *(uint8_t*)0x73e91e6596baf297 = t541;

    // 0x73e91e6596baf2cd: add byte ptr [rax], al
    *(uint8_t*)0x73e91e6596baf297 = t542;
    *(uint8_t*)0x73e91e6596baf297 = t542;

    // 0x73e91e6596baf2cf: add byte ptr [rax], al
    *(uint8_t*)0x73e91e6596baf297 = t543;
    *(uint8_t*)0x73e91e6596baf297 = t543;

    // 0x73e91e6596baf2d1: add byte ptr [rax], al
    *(uint8_t*)0x73e91e6596baf297 = t544;
    *(uint8_t*)0x73e91e6596baf297 = t544;

    // 0x73e91e6596baf2d3: add byte ptr [rax], al
    *(uint8_t*)0x73e91e6596baf297 = t545;
    *(uint8_t*)0x73e91e6596baf297 = t545;

    // 0x73e91e6596baf2d5: add byte ptr [rax], al
    *(uint8_t*)0x73e91e6596baf297 = t546;
    *(uint8_t*)0x73e91e6596baf297 = t546;

    // 0x73e91e6596baf2d7: add byte ptr [rax], al
    *(uint8_t*)0x73e91e6596baf297 = t547;
    *(uint8_t*)0x73e91e6596baf297 = t547;

    // 0x73e91e6596baf2d9: add byte ptr [rax], al
    *(uint8_t*)0x73e91e6596baf297 = t548;
    *(uint8_t*)0x73e91e6596baf297 = t548;

    // 0x73e91e6596baf2db: add byte ptr [rax], al
    *(uint8_t*)0x73e91e6596baf297 = t549;
    *(uint8_t*)0x73e91e6596baf297 = t549;

    // 0x73e91e6596baf2dd: add byte ptr [rax], al
    *(uint8_t*)0x73e91e6596baf297 = t550;
    *(uint8_t*)0x73e91e6596baf297 = t550;

    // 0x73e91e6596baf2df: add byte ptr [rax], al
    *(uint8_t*)0x73e91e6596baf297 = t551;
    *(uint8_t*)0x73e91e6596baf297 = t551;

    // 0x73e91e6596baf2e1: add byte ptr [rax], al
    *(uint8_t*)0x73e91e6596baf297 = t552;
    *(uint8_t*)0x73e91e6596baf297 = t552;

    // 0x73e91e6596baf2e3: add byte ptr [rax], al
    *(uint8_t*)0x73e91e6596baf297 = t553;
    *(uint8_t*)0x73e91e6596baf297 = t553;

    // 0x73e91e6596baf2e5: add byte ptr [rax], al
    *(uint8_t*)0x73e91e6596baf297 = t554;
    *(uint8_t*)0x73e91e6596baf297 = t554;

    // 0x73e91e6596baf2e7: add byte ptr [rax], al
    *(uint8_t*)0x73e91e6596baf297 = t555;
    *(uint8_t*)0x73e91e6596baf297 = t555;

    // 0x73e91e6596baf2e9: add byte ptr [rax], al
    *(uint8_t*)0x73e91e6596baf297 = t556;
    *(uint8_t*)0x73e91e6596baf297 = t556;

    // 0x73e91e6596baf2eb: add byte ptr [rax], al
    *(uint8_t*)0x73e91e6596baf297 = t557;
    *(uint8_t*)0x73e91e6596baf297 = t557;
```
