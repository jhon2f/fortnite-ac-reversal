# Devirtualized pseudocode — chain driver_14042f0ab

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14042f0ab` |
| seed | `0x53cc272d9d068415` |
| insns_emulated | `3758` |
| expected_insns | `1159` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x26fd45117c5421f4` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1120 |
| raw mem_writes | 6346 |
| stmts after lifting | 2540 |
| constant-only writes before fold | 1467 |
| constant-only writes after fold  | 1467 |
| byte-stores coalesced | 135 |
| stmts killed by DCE | 833 |
| CSE duplicate RHS avoided | 57 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.60 |

## Final register state (meta.final_regs)

```
   rax = 0x6872ff4729b8ccd0
   rcx = 0x4a5b52e02ce7489d
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefb8
   rip = 0x26fd45117c5421f6
```

## CSE common sub-expressions

```
    t1 = (v2894 + v2054)
    t2 = (v2941 ^ v2974)
    t3 = (v2994 * v2976)
    t4 = (v2996 + v2057)
    t5 = (v3150 + v2403)
    t6 = (v3361 ^ v2974)
    t7 = (v3429 ^ v2974)
    t8 = (v3497 ^ v2974)
    t9 = (v3565 ^ v2974)
   t10 = (v3633 ^ v2974)
   t11 = (v3701 ^ v2974)
   t12 = (v3769 ^ v2974)
   t13 = (v3837 ^ v2974)
   t14 = (v3905 ^ v2974)
   t15 = (v3973 ^ v2974)
   t16 = (v4041 ^ v2974)
   t17 = (v4109 ^ v2974)
   t18 = (v4351 ^ v2974)
   t19 = (v4423 ^ v2974)
   t20 = (v4522 - v4504)
   t21 = (v5208 ^ v2974)
   t22 = (v5220 - v5227)
   t23 = (v5251 + v5243)
   t24 = (v6120 ^ v6116)
   t25 = (v6122 * v6116)
   t26 = (v6133 >> 0x3c)
   t27 = (v6142 >> 0x20)
   t28 = (v6144 >> (zext<64>(extract<7:0>(v6135)) & 0x3f))
   t29 = (v6160 ^ v6158)
   t30 = (v6162 * v6158)
   t31 = (v6173 >> 0x3c)
   t32 = (v6182 >> 0x20)
   t33 = (v6184 >> (zext<64>(extract<7:0>(v6175)) & 0x3f))
   t34 = (v6151 ^ v6129)
   t35 = (v6198 * v6116)
   t36 = (v6191 ^ v6169)
   t37 = (v6209 * v6158)
   t38 = (v6216 ^ v6205)
   t39 = (v6276 ^ v6269)
   t40 = concat(0x0, ((v6290 == 1) ? 0x1 : 0x0))
   t41 = (v6318 ^ v6305)
   t42 = (v6320 * v6305)
   t43 = (v6331 >> 0x3c)
   t44 = (v6340 >> 0x20)
   t45 = (v6342 >> (zext<64>(extract<7:0>(v6333)) & 0x3f))
   t46 = (v6349 ^ v6327)
   t47 = (v6356 * v6305)
   t48 = (v6363 ^ v6205)
   t49 = (v6374 ^ v6367)
   t50 = (v6398 ^ v6396)
   t51 = (v6400 * v6396)
   t52 = (v6411 >> 0x3c)
   t53 = (v6420 >> 0x20)
   t54 = (v6422 >> (zext<64>(extract<7:0>(v6413)) & 0x3f))
   t55 = (v6429 ^ v6407)
   t56 = (v6436 * v6396)
   t57 = (v6443 ^ v6205)
   t58 = (v6454 ^ v6447)
   t59 = (v6285 | v6383)
   t60 = (v6474 | v6456)
   t61 = concat(0x0, ((v6493 == 0) ? 0x1 : 0x0))
   t62 = (v7284 - v7286)
   t63 = (v7317 - v7307)
   t64 = (v7276 + v7319)
   t65 = (v7416 - v7307)
   t66 = (v7526 - v7315)
   t67 = (v7528 - v7519)
   t68 = (v7544 + v7536)
   t69 = (v7564 + v7649)
   t70 = (v7672 + v2898)
   t71 = (v7699 + v7716)
   t72 = (v7757 - v7759)
   t73 = (v7769 + v7759)
   t74 = (v7802 ^ v7810)
   t75 = (v7819 * v7812)
   t76 = (v7925 | v6376)
   t77 = concat(0x0, ((v7932 == 1) ? 0x1 : 0x0))
   t78 = zext<?>(v8034)
   t79 = (v8067 | v8035)
   t80 = (v8083 * v8081)
   t81 = (v8089 + v8085)
   t82 = (v8091 * v7810)
   t83 = (v8114 * v2976)
   t84 = (v8122 + v8116)
   t85 = (v8151 + v8147)
   t86 = (v8183 * v8185)
   t87 = (v8187 - v8176)
   t88 = (v8191 + v8199)
   t89 = (v8185 - v8215)
   t90 = (v8223 + v8199)
   t91 = (v8883 * v8881)
   t92 = (v8889 >> 0x20)
   t93 = (v8898 >> 0x3c)
   t94 = (v8891 >> (zext<64>(extract<7:0>(v8900)) & 0x3f))
   t95 = (v8907 ^ v8885)
   t96 = (v8914 * v8881)
   t97 = (v8921 ^ v8879)
   t98 = (v8932 * v8925)
   t99 = (v8938 ^ v8879)
  t100 = (v8940 ^ v8934)
  t101 = (v8954 * v8925)
  t102 = (v8960 ^ v8956)
  t103 = (v8969 * v8925)
  t104 = (v8975 - v8971)
  t105 = extract<63:56>(v2048)
  t106 = extract<55:48>(v2048)
  t107 = extract<47:40>(v2048)
  t108 = extract<39:32>(v2048)
  t109 = extract<31:24>(v2048)
  t110 = extract<23:16>(v2048)
  t111 = extract<15:8>(v2048)
  t112 = extract<63:56>(v2050)
  t113 = extract<55:48>(v2050)
  t114 = extract<47:40>(v2050)
  t115 = extract<39:32>(v2050)
  t116 = extract<31:24>(v2050)
  t117 = extract<23:16>(v2050)
  t118 = extract<15:8>(v2050)
  t119 = extract<63:56>(v2054)
  t120 = extract<55:48>(v2054)
  t121 = extract<47:40>(v2054)
  t122 = extract<39:32>(v2054)
  t123 = extract<31:24>(v2054)
  t124 = extract<23:16>(v2054)
  t125 = extract<15:8>(v2054)
  t126 = extract<63:56>(v2058)
  t127 = extract<55:48>(v2058)
  t128 = extract<47:40>(v2058)
  t129 = extract<39:32>(v2058)
  t130 = extract<31:24>(v2058)
  t131 = extract<23:16>(v2058)
  t132 = extract<15:8>(v2058)
  t133 = extract<63:56>(v2056)
  t134 = extract<55:48>(v2056)
  t135 = extract<47:40>(v2056)
  t136 = extract<39:32>(v2056)
  t137 = extract<31:24>(v2056)
  t138 = extract<23:16>(v2056)
  t139 = extract<15:8>(v2056)
  t140 = extract<63:56>(v2051)
  t141 = extract<55:48>(v2051)
  t142 = extract<47:40>(v2051)
  t143 = extract<39:32>(v2051)
  t144 = extract<31:24>(v2051)
  t145 = extract<23:16>(v2051)
  t146 = extract<15:8>(v2051)
  t147 = extract<63:56>(v2053)
  t148 = extract<55:48>(v2053)
  t149 = extract<47:40>(v2053)
  t150 = extract<39:32>(v2053)
  t151 = extract<31:24>(v2053)
  t152 = extract<23:16>(v2053)
  t153 = extract<15:8>(v2053)
  t154 = extract<63:56>(v2055)
  t155 = extract<55:48>(v2055)
  t156 = extract<47:40>(v2055)
  t157 = extract<39:32>(v2055)
  t158 = extract<31:24>(v2055)
  t159 = extract<23:16>(v2055)
  t160 = extract<15:8>(v2055)
  t161 = extract<63:56>(v2057)
  t162 = extract<55:48>(v2057)
  t163 = extract<47:40>(v2057)
  t164 = extract<39:32>(v2057)
  t165 = extract<31:24>(v2057)
  t166 = extract<23:16>(v2057)
  t167 = extract<15:8>(v2057)
  t168 = extract<63:56>(v2403)
  t169 = extract<55:48>(v2403)
  t170 = extract<47:40>(v2403)
  t171 = extract<39:32>(v2403)
  t172 = extract<31:24>(v2403)
  t173 = extract<23:16>(v2403)
  t174 = extract<15:8>(v2403)
  t175 = extract<63:56>(v2059)
  t176 = extract<55:48>(v2059)
  t177 = extract<47:40>(v2059)
  t178 = extract<39:32>(v2059)
  t179 = extract<31:24>(v2059)
  t180 = extract<23:16>(v2059)
  t181 = extract<15:8>(v2059)
  t182 = extract<63:56>(v2049)
  t183 = extract<55:48>(v2049)
  t184 = extract<47:40>(v2049)
  t185 = extract<39:32>(v2049)
  t186 = extract<31:24>(v2049)
  t187 = extract<23:16>(v2049)
  t188 = extract<15:8>(v2049)
  t189 = extract<63:56>(v2898)
  t190 = extract<55:48>(v2898)
  t191 = extract<47:40>(v2898)
  t192 = extract<39:32>(v2898)
  t193 = extract<31:24>(v2898)
  t194 = extract<23:16>(v2898)
  t195 = extract<15:8>(v2898)
  t196 = extract<63:56>(v2955)
  t197 = extract<55:48>(v2955)
  t198 = extract<47:40>(v2955)
  t199 = extract<39:32>(v2955)
  t200 = extract<31:24>(v2955)
  t201 = extract<23:16>(v2955)
  t202 = extract<15:8>(v2955)
  t203 = extract<63:56>(v2976)
  t204 = extract<55:48>(v2976)
  t205 = extract<47:40>(v2976)
  t206 = extract<39:32>(v2976)
  t207 = extract<31:24>(v2976)
  t208 = extract<23:16>(v2976)
  t209 = extract<15:8>(v2976)
  t210 = extract<63:56>(v3000)
  t211 = extract<55:48>(v3000)
  t212 = extract<47:40>(v3000)
  t213 = extract<39:32>(v3000)
  t214 = extract<31:24>(v3000)
  t215 = extract<23:16>(v3000)
  t216 = extract<15:8>(v3000)
  t217 = extract<63:56>(v3154)
  t218 = extract<55:48>(v3154)
  t219 = extract<47:40>(v3154)
  t220 = extract<39:32>(v3154)
  t221 = extract<31:24>(v3154)
  t222 = extract<23:16>(v3154)
  t223 = extract<15:8>(v3154)
  t224 = extract<63:56>(v3186)
  t225 = extract<55:48>(v3186)
  t226 = extract<47:40>(v3186)
  t227 = extract<39:32>(v3186)
  t228 = extract<31:24>(v3186)
  t229 = extract<23:16>(v3186)
  t230 = extract<15:8>(v3186)
  t231 = extract<63:56>(v3199)
  t232 = extract<55:48>(v3199)
  t233 = extract<47:40>(v3199)
  t234 = extract<39:32>(v3199)
  t235 = extract<31:24>(v3199)
  t236 = extract<23:16>(v3199)
  t237 = extract<15:8>(v3199)
  t238 = extract<63:56>(v3212)
  t239 = extract<55:48>(v3212)
  t240 = extract<47:40>(v3212)
  t241 = extract<39:32>(v3212)
  t242 = extract<31:24>(v3212)
  t243 = extract<23:16>(v3212)
  t244 = extract<15:8>(v3212)
  t245 = extract<63:56>(v3238)
  t246 = extract<55:48>(v3238)
  t247 = extract<47:40>(v3238)
  t248 = extract<39:32>(v3238)
  t249 = extract<31:24>(v3238)
  t250 = extract<23:16>(v3238)
  t251 = extract<15:8>(v3238)
  t252 = extract<63:56>(v3251)
  t253 = extract<55:48>(v3251)
  t254 = extract<47:40>(v3251)
  t255 = extract<39:32>(v3251)
  t256 = extract<31:24>(v3251)
  t257 = extract<23:16>(v3251)
  t258 = extract<15:8>(v3251)
  t259 = extract<63:56>(v3373)
  t260 = extract<55:48>(v3373)
  t261 = extract<47:40>(v3373)
  t262 = extract<39:32>(v3373)
  t263 = extract<31:24>(v3373)
  t264 = extract<23:16>(v3373)
  t265 = extract<15:8>(v3373)
  t266 = extract<63:56>(v3441)
  t267 = extract<55:48>(v3441)
  t268 = extract<47:40>(v3441)
  t269 = extract<39:32>(v3441)
  t270 = extract<31:24>(v3441)
  t271 = extract<23:16>(v3441)
  t272 = extract<15:8>(v3441)
  t273 = extract<63:56>(v3509)
  t274 = extract<55:48>(v3509)
  t275 = extract<47:40>(v3509)
  t276 = extract<39:32>(v3509)
  t277 = extract<31:24>(v3509)
  t278 = extract<23:16>(v3509)
  t279 = extract<15:8>(v3509)
  t280 = extract<63:56>(v3577)
  t281 = extract<55:48>(v3577)
  t282 = extract<47:40>(v3577)
  t283 = extract<39:32>(v3577)
  t284 = extract<31:24>(v3577)
  t285 = extract<23:16>(v3577)
  t286 = extract<15:8>(v3577)
  t287 = extract<63:56>(v3645)
  t288 = extract<55:48>(v3645)
  t289 = extract<47:40>(v3645)
  t290 = extract<39:32>(v3645)
  t291 = extract<31:24>(v3645)
  t292 = extract<23:16>(v3645)
  t293 = extract<15:8>(v3645)
  t294 = extract<63:56>(v3713)
  t295 = extract<55:48>(v3713)
  t296 = extract<47:40>(v3713)
  t297 = extract<39:32>(v3713)
  t298 = extract<31:24>(v3713)
  t299 = extract<23:16>(v3713)
  t300 = extract<15:8>(v3713)
  t301 = extract<63:56>(v3781)
  t302 = extract<55:48>(v3781)
  t303 = extract<47:40>(v3781)
  t304 = extract<39:32>(v3781)
  t305 = extract<31:24>(v3781)
  t306 = extract<23:16>(v3781)
  t307 = extract<15:8>(v3781)
  t308 = extract<63:56>(v3849)
  t309 = extract<55:48>(v3849)
  t310 = extract<47:40>(v3849)
  t311 = extract<39:32>(v3849)
  t312 = extract<31:24>(v3849)
  t313 = extract<23:16>(v3849)
  t314 = extract<15:8>(v3849)
  t315 = extract<63:56>(v3917)
  t316 = extract<55:48>(v3917)
  t317 = extract<47:40>(v3917)
  t318 = extract<39:32>(v3917)
  t319 = extract<31:24>(v3917)
  t320 = extract<23:16>(v3917)
  t321 = extract<15:8>(v3917)
  t322 = extract<63:56>(v3985)
  t323 = extract<55:48>(v3985)
  t324 = extract<47:40>(v3985)
  t325 = extract<39:32>(v3985)
  t326 = extract<31:24>(v3985)
  t327 = extract<23:16>(v3985)
  t328 = extract<15:8>(v3985)
  t329 = extract<63:56>(v4053)
  t330 = extract<55:48>(v4053)
  t331 = extract<47:40>(v4053)
  t332 = extract<39:32>(v4053)
  t333 = extract<31:24>(v4053)
  t334 = extract<23:16>(v4053)
  t335 = extract<15:8>(v4053)
  t336 = extract<63:56>(v4121)
  t337 = extract<55:48>(v4121)
  t338 = extract<47:40>(v4121)
  t339 = extract<39:32>(v4121)
  t340 = extract<31:24>(v4121)
  t341 = extract<23:16>(v4121)
  t342 = extract<15:8>(v4121)
  t343 = extract<63:56>(v2974)
  t344 = extract<55:48>(v2974)
  t345 = extract<47:40>(v2974)
  t346 = extract<39:32>(v2974)
  t347 = extract<31:24>(v2974)
  t348 = extract<23:16>(v2974)
  t349 = extract<15:8>(v2974)
  t350 = extract<63:56>(v4504)
  t351 = extract<55:48>(v4504)
  t352 = extract<47:40>(v4504)
  t353 = extract<39:32>(v4504)
  t354 = extract<31:24>(v4504)
  t355 = extract<23:16>(v4504)
  t356 = extract<15:8>(v4504)
  t357 = extract<63:56>(v4541)
  t358 = extract<55:48>(v4541)
  t359 = extract<47:40>(v4541)
  t360 = extract<39:32>(v4541)
  t361 = extract<31:24>(v4541)
  t362 = extract<23:16>(v4541)
  t363 = extract<15:8>(v4541)
  t364 = extract<63:56>(v6118)
  t365 = extract<55:48>(v6118)
  t366 = extract<47:40>(v6118)
  t367 = extract<39:32>(v6118)
  t368 = extract<31:24>(v6118)
  t369 = extract<23:16>(v6118)
  t370 = extract<15:8>(v6118)
  t371 = extract<63:56>(v6376)
  t372 = extract<55:48>(v6376)
  t373 = extract<47:40>(v6376)
  t374 = extract<39:32>(v6376)
  t375 = extract<31:24>(v6376)
  t376 = extract<23:16>(v6376)
  t377 = extract<15:8>(v6376)
  t378 = extract<63:56>(v6456)
  t379 = extract<55:48>(v6456)
  t380 = extract<47:40>(v6456)
  t381 = extract<39:32>(v6456)
  t382 = extract<31:24>(v6456)
  t383 = extract<23:16>(v6456)
  t384 = extract<15:8>(v6456)
  t385 = extract<63:56>(v7498)
  t386 = extract<55:48>(v7498)
  t387 = extract<47:40>(v7498)
  t388 = extract<39:32>(v7498)
  t389 = extract<31:24>(v7498)
  t390 = extract<23:16>(v7498)
  t391 = extract<15:8>(v7498)
  t392 = extract<63:56>(v7653)
  t393 = extract<55:48>(v7653)
  t394 = extract<47:40>(v7653)
  t395 = extract<39:32>(v7653)
  t396 = extract<31:24>(v7653)
  t397 = extract<23:16>(v7653)
  t398 = extract<15:8>(v7653)
  t399 = extract<63:56>(v7949)
  t400 = extract<55:48>(v7949)
  t401 = extract<47:40>(v7949)
  t402 = extract<39:32>(v7949)
  t403 = extract<31:24>(v7949)
  t404 = extract<23:16>(v7949)
  t405 = extract<15:8>(v7949)
  t406 = extract<63:56>(v7962)
  t407 = extract<55:48>(v7962)
  t408 = extract<47:40>(v7962)
  t409 = extract<39:32>(v7962)
  t410 = extract<31:24>(v7962)
  t411 = extract<23:16>(v7962)
  t412 = extract<15:8>(v7962)
  t413 = extract<63:56>(v7720)
  t414 = extract<55:48>(v7720)
  t415 = extract<47:40>(v7720)
  t416 = extract<39:32>(v7720)
  t417 = extract<31:24>(v7720)
  t418 = extract<23:16>(v7720)
  t419 = extract<15:8>(v7720)
  t420 = extract<63:56>(v7753)
  t421 = extract<55:48>(v7753)
  t422 = extract<47:40>(v7753)
  t423 = extract<39:32>(v7753)
  t424 = extract<31:24>(v7753)
  t425 = extract<23:16>(v7753)
  t426 = extract<15:8>(v7753)
  t427 = extract<63:56>(v7781)
  t428 = extract<55:48>(v7781)
  t429 = extract<47:40>(v7781)
  t430 = extract<39:32>(v7781)
  t431 = extract<31:24>(v7781)
  t432 = extract<23:16>(v7781)
  t433 = extract<15:8>(v7781)
  t434 = extract<63:56>(v7910)
  t435 = extract<55:48>(v7910)
  t436 = extract<47:40>(v7910)
  t437 = extract<39:32>(v7910)
  t438 = extract<31:24>(v7910)
  t439 = extract<23:16>(v7910)
  t440 = extract<15:8>(v7910)
  t441 = (extract<31:0>(v8032) & extract<31:0>(v8030))
  t442 = extract<63:56>(v8099)
  t443 = extract<55:48>(v8099)
  t444 = extract<47:40>(v8099)
  t445 = extract<39:32>(v8099)
  t446 = extract<31:24>(v8099)
  t447 = extract<23:16>(v8099)
  t448 = extract<15:8>(v8099)
  t449 = extract<63:56>(v8126)
  t450 = extract<55:48>(v8126)
  t451 = extract<47:40>(v8126)
  t452 = extract<39:32>(v8126)
  t453 = extract<31:24>(v8126)
  t454 = extract<23:16>(v8126)
  t455 = extract<15:8>(v8126)
  t456 = extract<63:56>(v8155)
  t457 = extract<55:48>(v8155)
  t458 = extract<47:40>(v8155)
  t459 = extract<39:32>(v8155)
  t460 = extract<31:24>(v8155)
  t461 = extract<23:16>(v8155)
  t462 = extract<15:8>(v8155)
  t463 = extract<63:56>(v8775)
  t464 = extract<55:48>(v8775)
  t465 = extract<47:40>(v8775)
  t466 = extract<39:32>(v8775)
  t467 = extract<31:24>(v8775)
  t468 = extract<23:16>(v8775)
  t469 = extract<15:8>(v8775)
  t470 = extract<63:56>(v8807)
  t471 = extract<55:48>(v8807)
  t472 = extract<47:40>(v8807)
  t473 = extract<39:32>(v8807)
  t474 = extract<31:24>(v8807)
  t475 = extract<23:16>(v8807)
  t476 = extract<15:8>(v8807)
  t477 = extract<63:56>(v8805)
  t478 = extract<55:48>(v8805)
  t479 = extract<47:40>(v8805)
  t480 = extract<39:32>(v8805)
  t481 = extract<31:24>(v8805)
  t482 = extract<23:16>(v8805)
  t483 = extract<15:8>(v8805)
  t484 = extract<7:0>(v8971)
  t485 = (0x2 * extract<7:0>(v8971))
  t486 = (0x3 * extract<7:0>(v8971))
  t487 = (0x4 * extract<7:0>(v8971))
  t488 = (0x5 * extract<7:0>(v8971))
  t489 = (0x6 * extract<7:0>(v8971))
  t490 = (0x7 * extract<7:0>(v8971))
  t491 = (0x8 * extract<7:0>(v8971))
  t492 = (0x9 * extract<7:0>(v8971))
  t493 = (0xa * extract<7:0>(v8971))
  t494 = (0xb * extract<7:0>(v8971))
  t495 = (0xc * extract<7:0>(v8971))
  t496 = (0xd * extract<7:0>(v8971))
  t497 = (0xe * extract<7:0>(v8971))
  t498 = (0xf * extract<7:0>(v8971))
  t499 = (0x10 * extract<7:0>(v8971))
  t500 = (0x11 * extract<7:0>(v8971))
  t501 = (0x12 * extract<7:0>(v8971))
  t502 = (0x13 * extract<7:0>(v8971))
  t503 = (0x14 * extract<7:0>(v8971))
  t504 = (0x15 * extract<7:0>(v8971))
  t505 = (0x16 * extract<7:0>(v8971))
  t506 = (0x17 * extract<7:0>(v8971))
  t507 = (0x18 * extract<7:0>(v8971))
  t508 = (0x19 * extract<7:0>(v8971))
  t509 = (0x1a * extract<7:0>(v8971))
  t510 = (0x1b * extract<7:0>(v8971))
  t511 = (0x1c * extract<7:0>(v8971))
  t512 = (0x1d * extract<7:0>(v8971))
  t513 = (0x1e * extract<7:0>(v8971))
  t514 = (0x1f * extract<7:0>(v8971))
  t515 = (0x20 * extract<7:0>(v8971))
  t516 = (0x21 * extract<7:0>(v8971))
  t517 = (0x22 * extract<7:0>(v8971))
  t518 = (0x23 * extract<7:0>(v8971))
  t519 = (0x24 * extract<7:0>(v8971))
  t520 = (0x25 * extract<7:0>(v8971))
  t521 = (0x26 * extract<7:0>(v8971))
  t522 = (0x27 * extract<7:0>(v8971))
  t523 = (0x28 * extract<7:0>(v8971))
  t524 = (0x29 * extract<7:0>(v8971))
  t525 = (0x2a * extract<7:0>(v8971))
  t526 = (0x2b * extract<7:0>(v8971))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141406f32: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1404b9635: mov rbp, rsp
    rbp = v2770;

    // 0x1404b963f: mov r8, qword ptr [r12 + 0xa8]
    r8 = v2315;

    // 0x1404b9647: mov r9, qword ptr [r12 + 0xf0]
    r9 = v2406;

    // 0x1404b964f: mov r15, qword ptr [r12 + 0x198]
    r15 = v2731;

    // 0x1404b9682: mov r10, rcx
    r10 = v2845;

    // 0x1404b9699: mov rcx, r8
    rcx = v2792;

    // 0x1404b96c1: add rdx, qword ptr [r12 + 0x50]
    rdx = t1;

    // 0x1404b96ff: add rsi, qword ptr [r12 + 0xf8]
    rsi = v2053;

    // 0x1404b970e: mov r14, qword ptr [r12 + 0x100]
    r14 = v2055;

    // 0x1404b9716: xor rdx, r14
    rdx = t2;

    // 0x1404b972a: imul rsi, rdx
    rsi = t3;

    // 0x1404b972e: add rsi, qword ptr [r12 + 0x120]
    rsi = t4;

    // 0x1404b973d: mov rdx, r9
    rdx = v2794;

    // 0x1404b975f: or rsi, r9
    rsi = v3027;

    // 0x1404b9764: mov r9, rdx
    r9 = v3019;

    // 0x1404b9767: mov rbx, rdx
    rbx = v3019;

    // 0x1404b978a: or rdx, rsi
    rdx = v3114;

    // 0x1404b979e: imul rsi, rdx
    rsi = v3148;

    // 0x1404b97a2: add rsi, qword ptr [r12 + 0x150]
    rsi = t5;

    // 0x1404b97b1: mov rdx, qword ptr [r12]
    rdx = v2710;

    // 0x1404b97bc: mov rdx, qword ptr [r12 + 8]
    rdx = v2048;

    // 0x1404b97c5: mov rdx, qword ptr [r12 + 0x30]
    rdx = v2050;

    // 0x1404b97ce: mov rsi, qword ptr [r12 + 0x88]
    rsi = v2058;

    // 0x1404b97dd: mov rdx, qword ptr [r12 + 0xc0]
    rdx = v2390;

    // 0x1404b97e9: mov rdx, qword ptr [r12 + 0xe8]
    rdx = v2051;

    // 0x1404b97f8: mov rdx, qword ptr [r12 + 0x170]
    rdx = v2049;

    // 0x1404b980b: mov rax, rbx
    rax = v3087;

    // 0x1404b980e: mov r9, rbx
    r9 = v3087;

    // 0x1404b9864: xor rdi, r14
    rdi = t6;

    // 0x1404b98a6: xor rdi, r14
    rdi = t7;

    // 0x1404b98e8: xor rdi, r14
    rdi = t8;

    // 0x1404b992a: xor rdi, r14
    rdi = t9;

    // 0x1404b996c: xor rdi, r14
    rdi = t10;

    // 0x1404b99ae: xor rdi, r14
    rdi = t11;

    // 0x1404b99f0: xor rdi, r14
    rdi = t12;

    // 0x1404b9a32: xor rdi, r14
    rdi = t13;

    // 0x1404b9a74: xor rdi, r14
    rdi = t14;

    // 0x1404b9ab6: xor rdi, r14
    rdi = t15;

    // 0x1404b9af8: xor rdi, r14
    rdi = t16;

    // 0x1404b9b3a: xor rsi, r14
    rsi = t17;

    // 0x1404b9b76: mov rdx, rcx
    rdx = v4195;

    // 0x1404b9b7d: mov rax, r11
    rax = v2858;

    // 0x1404b9bab: sub rax, rcx
    rax = v4262;

    // 0x1404b9bbe: mov r11, r8
    r11 = v2792;

    // 0x1404b9bc5: add rbx, rcx
    rbx = v4288;

    // 0x1404b9bd0: add rbx, rsi
    rbx = v4309;

    // 0x1404b9c0f: mov r12, r9
    r12 = v4368;

    // 0x1404b9c12: xor r12, rsi
    r12 = v4370;

    // 0x1404b9c19: mov rcx, r12
    rcx = v4392;

    // 0x1404b9c20: mov r8, r12
    r8 = v4392;

    // 0x1404b9c48: mov r12, r9
    r12 = v4368;

    // 0x1404b9c4b: xor r12, rax
    r12 = v4442;

    // 0x1404b9c52: mov rcx, r12
    rcx = v4453;

    // 0x1404b9c59: mov rsi, r12
    rsi = v4453;

    // 0x1404b9c6e: xor rdx, r14
    rdx = t18;

    // 0x1404b9c78: xor rdi, r14
    rdi = t19;

    // 0x1404b9c7b: sub rdi, rdx
    rdi = t20;

    // 0x1404b9c82: add rdi, rdx
    rdi = v4504;

    // 0x1404b9cda: mov rax, r9
    rax = v4368;

    // 0x1404b9cdd: xor rax, rsi
    rax = v4624;

    // 0x1404b9ce4: mov rcx, rax
    rcx = v4646;

    // 0x1404b9ceb: mov r14, rax
    r14 = v4646;

    // 0x1404b9d2d: xor r9, rax
    r9 = v4743;

    // 0x1404b9d34: mov rcx, r9
    rcx = v4752;

    // 0x1404b9d3b: mov r14, r9
    r14 = v4752;

    // 0x1404b9d83: imul rax, rcx
    rax = v4863;

    // 0x1404b9dc0: mov rsi, rdi
    rsi = v4918;

    // 0x1404b9dc3: mov r8, qword ptr [rbp - 0x10]
    r8 = v2847;

    // 0x1404b9dc7: or rsi, r8
    rsi = v4931;

    // 0x1404b9dca: mov rdi, qword ptr [rbp - 0x20]
    rdi = v4212;

    // 0x1404b9dd4: imul rdx, rsi
    rdx = v4952;

    // 0x1404b9dd8: mov r9, qword ptr [rbp - 0x58]
    r9 = v2792;

    // 0x1404b9def: mov r11, qword ptr [rax + r12]
    r11 = v4121;

    // 0x1404b9e00: mov rsi, rdi
    rsi = v4942;

    // 0x1404b9e30: imul rdi, rcx
    rdi = v5042;

    // 0x1404b9e34: mov r14, qword ptr [rbp - 0x28]
    r14 = v4195;

    // 0x1404b9e3c: add rax, rdx
    rax = v4996;

    // 0x1404b9e66: sub rdx, rcx
    rdx = v5107;

    // 0x1404b9e79: add rax, rcx
    rax = v5133;

    // 0x1404b9e80: add rax, rsi
    rax = v5141;

    // 0x1404b9ecb: xor rdi, qword ptr [rbp - 0x80]
    rdi = t21;

    // 0x1404b9ed3: sub rdi, rcx
    rdi = t22;

    // 0x1404b9ed6: sub rdi, rsi
    rdi = v5235;

    // 0x1404b9ee3: add rdx, rdi
    rdx = t23;

    // 0x1404b9ee6: add rcx, rsi
    rcx = v5227;

    // 0x1404b9efa: add rsi, rdx
    rsi = v5271;

    // 0x1404b9f15: mov rdx, qword ptr [rbp - 0x38]
    rdx = v3087;

    // 0x1404b9f19: mov rdi, rdx
    rdi = v5306;

    // 0x1404b9f1c: xor rdi, rax
    rdi = v5304;

    // 0x1404b9f23: mov rcx, rdi
    rcx = v5317;

    // 0x1404b9f2a: mov rsi, rdi
    rsi = v5317;

    // 0x1404b9f3e: mov r10, rdx
    r10 = v5306;

    // 0x1404b9f41: mov r12, rdx
    r12 = v5306;

    // 0x1404b9f44: xor r10, r8
    r10 = v5346;

    // 0x1404b9f4b: mov rcx, r10
    rcx = v5359;

    // 0x1404b9f52: mov rdx, r10
    rdx = v5359;

    // 0x1404b9f84: mov rdi, r12
    rdi = v5350;

    // 0x1404b9f87: xor rdi, rsi
    rdi = v5427;

    // 0x1404b9f8e: mov rcx, rdi
    rcx = v5438;

    // 0x1404b9f95: mov r8, rdi
    r8 = v5438;

    // 0x1404b9fc0: mov r8, r12
    r8 = v5350;

    // 0x1404b9fc3: xor r8, rsi
    r8 = v5494;

    // 0x1404b9fca: mov rcx, r8
    rcx = v5505;

    // 0x1404b9fd1: mov r10, r8
    r10 = v5505;

    // 0x1404ba005: mov r8, r12
    r8 = v5350;

    // 0x1404ba008: xor r8, rdi
    r8 = v5577;

    // 0x1404ba00f: mov rcx, r8
    rcx = v5588;

    // 0x1404ba016: mov r10, r8
    r10 = v5588;

    // 0x1404ba01d: shr r10, cl
    r10 = v5603;

    // 0x1404ba041: mov r9, rcx
    r9 = v5649;

    // 0x1404ba055: mov rdi, r12
    rdi = v5350;

    // 0x1404ba058: xor rdi, rdx
    rdi = v5669;

    // 0x1404ba05f: mov rcx, rdi
    rcx = v5680;

    // 0x1404ba066: mov rsi, rdi
    rsi = v5680;

    // 0x1404ba07a: mov r10, r12
    r10 = v5350;

    // 0x1404ba07d: xor r10, r8
    r10 = v5709;

    // 0x1404ba084: mov rcx, r10
    rcx = v5720;

    // 0x1404ba08b: mov rbx, r10
    rbx = v5720;

    // 0x1404ba0bd: mov r8, r12
    r8 = v5350;

    // 0x1404ba0c0: xor r8, rdx
    r8 = v5787;

    // 0x1404ba0c7: mov rcx, r8
    rcx = v5798;

    // 0x1404ba0ce: mov r10, r8
    r10 = v5798;

    // 0x1404ba107: sub rdx, rax
    rdx = v5878;

    // 0x1404ba11e: mov r8, r12
    r8 = v5350;

    // 0x1404ba121: xor r8, rdi
    r8 = v5901;

    // 0x1404ba128: mov rcx, r8
    rcx = v5912;

    // 0x1404ba12f: mov r10, r8
    r10 = v5912;

    // 0x1404ba159: mov r10, rdi
    r10 = v5983;

    // 0x1404ba166: mov r8, r12
    r8 = v5350;

    // 0x1404ba169: xor r8, rdi
    r8 = v5987;

    // 0x1404ba170: mov rcx, r8
    rcx = v5998;

    // 0x1404ba177: mov r9, r8
    r9 = v5998;

    // 0x1404ba19d: add rdx, rax
    rdx = v5854;

    // 0x1404ba1a0: mov rax, r9
    rax = v6058;

    // 0x1404ba1a3: sub rax, rdx
    rax = v6084;

    // 0x1404ba1b7: add rbx, rdx
    rbx = v6076;

    // 0x1404ba1c4: mov rsi, r11
    rsi = v4992;

    // 0x1404ba1c7: mov rdi, r11
    rdi = v4992;

    // 0x1404ba1ca: xor rdi, rdx
    rdi = t24;

    // 0x1404ba1cd: imul rdi, rdx
    rdi = t25;

    // 0x1404ba1d1: mov rcx, rdi
    rcx = v6129;

    // 0x1404ba1d4: shr rcx, 0x3c
    rcx = t26;

    // 0x1404ba1d8: mov rax, rdi
    rax = v6129;

    // 0x1404ba1db: shr rax, 0x20
    rax = t27;

    // 0x1404ba1df: shr rax, cl
    rax = t28;

    // 0x1404ba1ec: mov r10, r11
    r10 = v4992;

    // 0x1404ba1ef: xor r10, r8
    r10 = t29;

    // 0x1404ba1f2: imul r10, r8
    r10 = t30;

    // 0x1404ba1f6: mov rcx, r10
    rcx = v6169;

    // 0x1404ba1f9: shr rcx, 0x3c
    rcx = t31;

    // 0x1404ba1fd: mov r14, r10
    r14 = v6169;

    // 0x1404ba200: shr r14, 0x20
    r14 = t32;

    // 0x1404ba204: shr r14, cl
    r14 = t33;

    // 0x1404ba207: xor rax, rdi
    rax = t34;

    // 0x1404ba20a: imul rax, rdx
    rax = t35;

    // 0x1404ba20e: xor r14, r10
    r14 = t36;

    // 0x1404ba211: imul r14, r8
    r14 = t37;

    // 0x1404ba21b: mov r11, r15
    r11 = v2796;

    // 0x1404ba22f: sub r15, rbx
    r15 = v6242;

    // 0x1404ba23d: xor r14, rax
    r14 = t38;

    // 0x1404ba24c: xor rdx, r14
    rdx = t39;

    // 0x1404ba24f: sete cl
    rcx = t40;

    // 0x1404ba26a: mov r8, rsi
    r8 = v6118;

    // 0x1404ba26d: xor r8, rdi
    r8 = t41;

    // 0x1404ba270: imul r8, rdi
    r8 = t42;

    // 0x1404ba274: mov rcx, r8
    rcx = v6327;

    // 0x1404ba277: shr rcx, 0x3c
    rcx = t43;

    // 0x1404ba27b: mov r10, r8
    r10 = v6327;

    // 0x1404ba27e: shr r10, 0x20
    r10 = t44;

    // 0x1404ba282: shr r10, cl
    r10 = t45;

    // 0x1404ba285: xor r10, r8
    r10 = t46;

    // 0x1404ba288: imul r10, rdi
    r10 = t47;

    // 0x1404ba28c: xor r10, rax
    r10 = t48;

    // 0x1404ba299: xor rcx, r10
    rcx = t49;

    // 0x1404ba29c: mov r9, rcx
    r9 = v6376;

    // 0x1404ba2b0: mov r8, rsi
    r8 = v6118;

    // 0x1404ba2b3: xor r8, rdi
    r8 = t50;

    // 0x1404ba2b6: imul r8, rdi
    r8 = t51;

    // 0x1404ba2ba: mov rcx, r8
    rcx = v6407;

    // 0x1404ba2bd: shr rcx, 0x3c
    rcx = t52;

    // 0x1404ba2c1: mov r10, r8
    r10 = v6407;

    // 0x1404ba2c4: shr r10, 0x20
    r10 = t53;

    // 0x1404ba2c8: shr r10, cl
    r10 = t54;

    // 0x1404ba2cb: xor r10, r8
    r10 = t55;

    // 0x1404ba2ce: imul r10, rdi
    r10 = t56;

    // 0x1404ba2d2: xor r10, rax
    r10 = t57;

    // 0x1404ba2df: xor rcx, r10
    rcx = t58;

    // 0x1404ba2e9: or rdx, r9
    rdx = t59;

    // 0x1404ba2ee: or rdx, rcx
    rdx = t60;

    // 0x1404ba2f1: setne al
    rax = t61;

    // 0x1404ba2ff: mov rsi, rax
    rsi = v6511;

    // 0x1404ba310: mov rdi, qword ptr [rbp - 0x18]
    rdi = v4368;

    // 0x1404ba314: xor rdi, rax
    rdi = v6531;

    // 0x1404ba31b: mov rcx, rdi
    rcx = v6542;

    // 0x1404ba322: mov rdx, rdi
    rdx = v6542;

    // 0x1404ba33b: mov rax, rdx
    rax = v6582;

    // 0x1404ba33e: sub rax, rbx
    rax = v6600;

    // 0x1404ba348: sub rax, r15
    rax = v6602;

    // 0x1404ba364: add rax, rbx
    rax = v6108;

    // 0x1404ba371: sub r15, rax
    r15 = v6664;

    // 0x1404ba37e: mov rsi, r12
    rsi = v5350;

    // 0x1404ba381: mov rdx, r12
    rdx = v5350;

    // 0x1404ba384: xor rdx, rax
    rdx = v6674;

    // 0x1404ba38b: mov rcx, rdx
    rcx = v6687;

    // 0x1404ba392: mov rdi, rdx
    rdi = v6687;

    // 0x1404ba3a6: xor r12, r14
    r12 = v6716;

    // 0x1404ba3ad: mov rcx, r12
    rcx = v6725;

    // 0x1404ba3b4: mov r13, r12
    r13 = v6725;

    // 0x1404ba3e6: mov r14, rsi
    r14 = v6676;

    // 0x1404ba3e9: xor r14, rdx
    r14 = v6792;

    // 0x1404ba3f0: mov rcx, r14
    rcx = v6803;

    // 0x1404ba3f7: mov r12, r14
    r12 = v6803;

    // 0x1404ba41b: mov r8, qword ptr [rbp - 0x10]
    r8 = v2847;

    // 0x1404ba443: mov rdx, rsi
    rdx = v6676;

    // 0x1404ba446: xor rdx, rax
    rdx = v6905;

    // 0x1404ba44d: mov rcx, rdx
    rcx = v6916;

    // 0x1404ba454: mov r11, rdx
    r11 = v6916;

    // 0x1404ba47a: mov rax, rcx
    rax = v6980;

    // 0x1404ba47d: mov r9, qword ptr [rbp - 0x70]
    r9 = v5860;

    // 0x1404ba481: mov rcx, r9
    rcx = v6984;

    // 0x1404ba4a4: mov r14, rsi
    r14 = v6676;

    // 0x1404ba4a7: add r13, rsi
    r13 = v6676;

    // 0x1404ba4b8: add rcx, r11
    rcx = v7000;

    // 0x1404ba4bb: mov rsi, qword ptr [rbp - 0x20]
    rsi = v6029;

    // 0x1404ba4ca: sub r11, rcx
    r11 = v7000;

    // 0x1404ba4cd: mov r10, r11
    r10 = v7045;

    // 0x1404ba4d0: sub r10, r14
    r10 = v7053;

    // 0x1404ba4dd: xor r14, rdx
    r14 = v7063;

    // 0x1404ba4e4: mov rcx, r14
    rcx = v7072;

    // 0x1404ba4eb: mov r12, r14
    r12 = v7072;

    // 0x1404ba50d: mov rcx, r12
    rcx = v7132;

    // 0x1404ba510: sub rcx, rbx
    rcx = v7150;

    // 0x1404ba513: mov r14, qword ptr [rbp - 0xa0]
    r14 = v6265;

    // 0x1404ba51a: sub rcx, r14
    rcx = v7152;

    // 0x1404ba51d: sub rcx, r15
    rcx = v7162;

    // 0x1404ba520: mov rdi, qword ptr [rbp - 8]
    rdi = v6639;

    // 0x1404ba524: sub rcx, rdi
    rcx = v7170;

    // 0x1404ba534: add rbx, qword ptr [rbp - 0x88]
    rbx = v3173;

    // 0x1404ba53b: add rbx, r14
    rbx = v7198;

    // 0x1404ba53e: add rbx, rdi
    rbx = v7206;

    // 0x1404ba541: add rbx, r15
    rbx = v7214;

    // 0x1404ba555: add rcx, rdx
    rcx = v7232;

    // 0x1404ba566: mov r15, qword ptr [rbp - 0x98]
    r15 = v2796;

    // 0x1404ba57d: mov rcx, qword ptr [rbp - 0x68]
    rcx = v3186;

    // 0x1404ba581: mov rax, qword ptr [rbp - 0xd8]
    rax = v4504;

    // 0x1404ba588: sub rcx, rax
    rcx = t62;

    // 0x1404ba58b: or rsi, r9
    rsi = v6984;

    // 0x1404ba592: add rax, rsi
    rax = v7286;

    // 0x1404ba595: mov r9, qword ptr [rbp - 0x60]
    r9 = v3225;

    // 0x1404ba599: mov r8, r9
    r8 = v7315;

    // 0x1404ba59c: sub r8, rax
    r8 = t63;

    // 0x1404ba59f: add rdi, r8
    rdi = t64;

    // 0x1404ba5a2: mov rbx, qword ptr [rbp - 0x28]
    rbx = v6252;

    // 0x1404ba5aa: add rsi, rdi
    rsi = v7337;

    // 0x1404ba5ad: sub rcx, rsi
    rcx = v7288;

    // 0x1404ba5c2: mov r12, qword ptr [rbp - 0x58]
    r12 = v2792;

    // 0x1404ba5f1: sub rdx, rax
    rdx = t65;

    // 0x1404ba5f4: lea r8, [rax + rdi]
    r8 = v7307;

    // 0x1404ba5f8: sub rdx, rdi
    rdx = v7420;

    // 0x1404ba5fb: mov r14, qword ptr [rbp - 0x30]
    r14 = v6511;

    // 0x1404ba5ff: mov rdi, r14
    rdi = v7438;

    // 0x1404ba606: add r8, rdi
    r8 = v7428;

    // 0x1404ba609: sub rdx, rdi
    rdx = v7430;

    // 0x1404ba60c: sub rcx, rdi
    rcx = v7349;

    // 0x1404ba60f: mov rsi, qword ptr [rbp - 0x18]
    rsi = v6870;

    // 0x1404ba617: add r8, rdx
    r8 = v7446;

    // 0x1404ba61a: sub rcx, rdx
    rcx = v7462;

    // 0x1404ba61d: mov rax, qword ptr [rbp - 0x10]
    rax = v7103;

    // 0x1404ba625: add rcx, r8
    rcx = v7476;

    // 0x1404ba639: mov rcx, qword ptr [rbp - 0x50]
    rcx = v3199;

    // 0x1404ba63d: sub rcx, r9
    rcx = t66;

    // 0x1404ba640: sub rcx, rdx
    rcx = t67;

    // 0x1404ba64d: add r8, rcx
    r8 = t68;

    // 0x1404ba66b: or rax, rsi
    rax = v7470;

    // 0x1404ba672: or rax, rdx
    rax = v7578;

    // 0x1404ba675: mov rdi, qword ptr [rbp - 0x48]
    rdi = v4165;

    // 0x1404ba679: or rdi, rbx
    rdi = v7610;

    // 0x1404ba67c: or rdi, qword ptr [rbp - 0x20]
    rdi = v7612;

    // 0x1404ba680: or rdi, rax
    rdi = v7619;

    // 0x1404ba683: mov r9, rax
    r9 = v7603;

    // 0x1404ba686: or r9, qword ptr [rbp - 0x78]
    r9 = v4918;

    // 0x1404ba68a: or r9, r14
    r9 = v7635;

    // 0x1404ba68d: imul r8, r9
    r8 = v7546;

    // 0x1404ba691: add rcx, r8
    rcx = t69;

    // 0x1404ba6a2: add r8, qword ptr [rbp - 0x110]
    r8 = t70;

    // 0x1404ba6a9: mov rcx, qword ptr [rbp - 0x118]
    rcx = v2815;

    // 0x1404ba6b0: or rcx, rdx
    rcx = v7682;

    // 0x1404ba6ce: mov r12, qword ptr [rbp - 0x10]
    r12 = v7103;

    // 0x1404ba6d2: or rcx, r12
    rcx = v7684;

    // 0x1404ba6d5: imul r8, rcx
    r8 = v7674;

    // 0x1404ba6d9: add rdx, r8
    rdx = t71;

    // 0x1404ba6dc: or rdi, r14
    rdi = v7626;

    // 0x1404ba6df: mov rax, r14
    rax = v7438;

    // 0x1404ba6ec: imul r8, rdi
    r8 = v7737;

    // 0x1404ba6fd: imul rbx, qword ptr [rbp - 0x100]
    rbx = v3212;

    // 0x1404ba705: mov r8, qword ptr [rbp - 0x108]
    r8 = v3238;

    // 0x1404ba70c: mov r14, qword ptr [rbp - 0xa8]
    r14 = v6118;

    // 0x1404ba713: sub r8, r14
    r8 = t72;

    // 0x1404ba716: imul r8, r9
    r8 = v7761;

    // 0x1404ba71a: add r8, r14
    r8 = t73;

    // 0x1404ba71d: mov r14, r8
    r14 = v7773;

    // 0x1404ba720: add r13, qword ptr [rbp - 0x90]
    r13 = v7030;

    // 0x1404ba741: mov r9, qword ptr [rbp - 0x80]
    r9 = v2974;

    // 0x1404ba745: xor r8, r9
    r8 = t74;

    // 0x1404ba752: imul rsi, r8
    rsi = t75;

    // 0x1404ba756: add r10, rsi
    r10 = v7821;

    // 0x1404ba759: or rax, qword ptr [rbp - 0x28]
    rax = v6252;

    // 0x1404ba761: add r13, rax
    r13 = v7840;

    // 0x1404ba764: sub r10, rax
    r10 = v7825;

    // 0x1404ba767: sub r11, rax
    r11 = v7045;

    // 0x1404ba76f: add r13, r10
    r13 = v7868;

    // 0x1404ba772: sub r11, r10
    r11 = v7860;

    // 0x1404ba779: add r11, r13
    r11 = v7872;

    // 0x1404ba78e: imul rdi, qword ptr [rbp - 0x128]
    rdi = v2955;

    // 0x1404ba796: add rdi, rsi
    rdi = v7906;

    // 0x1404ba79b: mov rax, qword ptr [rbp - 0xb0]
    rax = v6456;

    // 0x1404ba7a2: or rax, qword ptr [rbp - 0xb8]
    rax = t76;

    // 0x1404ba7a9: mov r13, qword ptr [rbp - 0xf8]
    r13 = v2673;

    // 0x1404ba7b0: mov rax, qword ptr [rbp - 8]
    rax = v7244;

    // 0x1404ba7b8: mov rax, qword ptr [rbp - 0x68]
    rax = v7498;

    // 0x1404ba7c0: mov rax, qword ptr [rbp - 0x48]
    rax = v7653;

    // 0x1404ba7e8: sete sil
    rsi = t77;

    // 0x1404ba7ec: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v6292;

    // 0x1404ba7f3: and edx, esi
    rdx = t78;

    // 0x1404ba7f5: mov rax, qword ptr [rbp - 0xf0]
    rax = v4609;

    // 0x1404ba7fc: or rax, qword ptr [rbp - 0x78]
    rax = v4918;

    // 0x1404ba800: or rax, qword ptr [rbp - 0xe8]
    rax = v8044;

    // 0x1404ba807: or rax, qword ptr [rbp - 0xe0]
    rax = v8051;

    // 0x1404ba80e: mov r14, qword ptr [rbp - 0x50]
    r14 = v7585;

    // 0x1404ba812: or rax, r14
    rax = v8058;

    // 0x1404ba815: or rax, rdx
    rax = t79;

    // 0x1404ba818: mov rdx, rax
    rdx = v8074;

    // 0x1404ba825: imul rax, rdx
    rax = t80;

    // 0x1404ba833: add rdx, rax
    rdx = t81;

    // 0x1404ba836: imul rdx, r9
    rdx = t82;

    // 0x1404ba84b: imul rax, qword ptr [rbp - 0x150]
    rax = t83;

    // 0x1404ba853: mov rdx, qword ptr [rbp - 0x148]
    rdx = v3000;

    // 0x1404ba85a: imul rdx, rcx
    rdx = v8120;

    // 0x1404ba85e: add rdx, rax
    rdx = t84;

    // 0x1404ba872: imul rax, qword ptr [rbp - 0x138]
    rax = v8145;

    // 0x1404ba87a: imul rcx, qword ptr [rbp - 0x130]
    rcx = v3154;

    // 0x1404ba882: add rcx, rax
    rcx = t85;

    // 0x1404ba8a3: mov r11, qword ptr [rbp - 0x140]
    r11 = v3251;

    // 0x1404ba8aa: imul rax, r11
    rax = t86;

    // 0x1404ba8ae: sub rax, rdx
    rax = t87;

    // 0x1404ba8bb: add rax, rsi
    rax = t88;

    // 0x1404ba8be: mov r9, qword ptr [rbp - 0x70]
    r9 = v5860;

    // 0x1404ba8c6: add rax, rdx
    rax = v8176;

    // 0x1404ba8c9: sub r11, rax
    r11 = t89;

    // 0x1404ba8cc: add r11, rsi
    r11 = t90;

    // 0x1404ba8dc: mov rbx, qword ptr [rbp - 0x58]
    rbx = v2792;

    // 0x1404ba901: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v5649;

    // 0x1404ba916: add rdx, rdi
    rdx = v8284;

    // 0x1404ba91d: mov rsi, qword ptr [rbp - 0x20]
    rsi = v6029;

    // 0x1404ba925: sub rdi, rdx
    rdi = v8280;

    // 0x1404ba932: add r9, rdi
    r9 = v8312;

    // 0x1404ba939: mov r15, r11
    r15 = v8231;

    // 0x1404ba940: sub rbx, rsi
    rbx = v8258;

    // 0x1404ba950: mov r12, qword ptr [rbp - 0x28]
    r12 = v6252;

    // 0x1404ba958: mov r10, qword ptr [rbp - 0x30]
    r10 = v6511;

    // 0x1404ba95c: or r14, r10
    r14 = v8356;

    // 0x1404ba95f: sub r15, rsi
    r15 = v8326;

    // 0x1404ba962: sub r15, r11
    r15 = v8365;

    // 0x1404ba969: add rsi, rax
    rsi = v8215;

    // 0x1404ba96c: add rsi, r11
    rsi = v8385;

    // 0x1404ba97c: add rax, r15
    rax = v8403;

    // 0x1404ba986: mov rsi, qword ptr [rbp - 0x40]
    rsi = v6582;

    // 0x1404ba98a: sub rsi, r8
    rsi = v8430;

    // 0x1404ba99e: add rax, r8
    rax = v8300;

    // 0x1404ba9ab: sub rsi, rax
    rsi = v8462;

    // 0x1404ba9ae: mov r15, qword ptr [rbp - 0x18]
    r15 = v6870;

    // 0x1404ba9b6: mov r8, qword ptr [rbp - 0x38]
    r8 = v7132;

    // 0x1404ba9ba: sub r8, rax
    r8 = v8478;

    // 0x1404ba9bd: sub r8, rsi
    r8 = v8480;

    // 0x1404ba9c0: mov r11, r8
    r11 = v8488;

    // 0x1404ba9d0: add rax, qword ptr [rbp - 0x88]
    rax = v3173;

    // 0x1404ba9d7: add rax, rsi
    rax = v8508;

    // 0x1404ba9e7: mov rbx, qword ptr [rbp - 0x10]
    rbx = v7103;

    // 0x1404ba9ef: add rsi, r8
    rsi = v8526;

    // 0x1404baa07: sub rdi, r9
    rdi = v8304;

    // 0x1404baa14: add rsi, rdi
    rsi = v8573;

    // 0x1404baa1b: sub rdi, rsi
    rdi = v8565;

    // 0x1404baa28: add r8, rdi
    r8 = v8595;

    // 0x1404baa2f: sub rdi, r8
    rdi = v8587;

    // 0x1404baa3c: add r10, rdi
    r10 = v8617;

    // 0x1404baa43: sub rdi, r10
    rdi = v8609;

    // 0x1404baa50: add r11, rdi
    r11 = v8639;

    // 0x1404baa57: add rax, qword ptr [rbp - 0x60]
    rax = v3225;

    // 0x1404baa5b: add rax, rdx
    rax = v8653;

    // 0x1404baa5e: add rax, r9
    rax = v8661;

    // 0x1404baa61: add rax, rsi
    rax = v8669;

    // 0x1404baa64: add rax, r8
    rax = v8677;

    // 0x1404baa67: add rax, r10
    rax = v8685;

    // 0x1404baa6a: add rax, r11
    rax = v8693;

    // 0x1404baa7e: mov r12, r13
    r12 = v7934;

    // 0x1404baa88: pop rbp
    rbp = v2057;

    // 0x1403af57b: mov rsp, r12
    rsp = v8727;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7949;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7962;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v7720;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v7753;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v7781;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7892;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v7910;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v8099;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v8126;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v8155;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v8411;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1401b0885: mov rsi, rdx
    rsi = v8811;

    // 0x1401b0888: mov rdi, rcx
    rdi = v8755;

    // 0x1401b0895: mov rdx, rcx
    rdx = v8755;

    // 0x1401b0898: imul rdx, rax
    rdx = t91;

    // 0x1401b089c: mov rbx, rdx
    rbx = v8885;

    // 0x1401b089f: shr rbx, 0x20
    rbx = t92;

    // 0x1401b08a3: mov rcx, rdx
    rcx = v8885;

    // 0x1401b08a6: shr rcx, 0x3c
    rcx = t93;

    // 0x1401b08aa: shr rbx, cl
    rbx = t94;

    // 0x1401b08ad: xor rbx, rdx
    rbx = t95;

    // 0x1401b08b0: imul rbx, rax
    rbx = t96;

    // 0x1401b08b4: xor rbx, rdi
    rbx = t97;

    // 0x1401b08c1: imul rax, rbx
    rax = t98;

    // 0x1401b08cf: xor rcx, rdi
    rcx = t99;

    // 0x1401b08d2: xor rcx, rax
    rcx = t100;

    // 0x1401b08df: imul rax, rbx
    rax = t101;

    // 0x1401b08ed: xor r8, rax
    r8 = t102;

    // 0x1401b08fa: imul rax, rbx
    rax = t103;

    // 0x1401b0905: sub r9, rax
    r9 = t104;

    // 0x1401b0908: xor edx, edx
    rdx = 0x0;

    // 0x1401b090a: call r9
    rsp = 0x7fff001fefb8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t105;
    *(uint8_t*)0x7fff001fee4e = t106;
    *(uint8_t*)0x7fff001fee4d = t107;
    *(uint8_t*)0x7fff001fee4c = t108;
    *(uint8_t*)0x7fff001fee4b = t109;
    *(uint8_t*)0x7fff001fee4a = t110;
    *(uint8_t*)0x7fff001fee49 = t111;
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
    *(uint8_t*)0x7fff001fee77 = t112;
    *(uint8_t*)0x7fff001fee76 = t113;
    *(uint8_t*)0x7fff001fee75 = t114;
    *(uint8_t*)0x7fff001fee74 = t115;
    *(uint8_t*)0x7fff001fee73 = t116;
    *(uint8_t*)0x7fff001fee72 = t117;
    *(uint8_t*)0x7fff001fee71 = t118;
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
    *(uint8_t*)0x7fff001fee97 = t119;
    *(uint8_t*)0x7fff001fee96 = t120;
    *(uint8_t*)0x7fff001fee95 = t121;
    *(uint8_t*)0x7fff001fee94 = t122;
    *(uint8_t*)0x7fff001fee93 = t123;
    *(uint8_t*)0x7fff001fee92 = t124;
    *(uint8_t*)0x7fff001fee91 = t125;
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
    *(uint8_t*)0x7fff001feecf = t126;
    *(uint8_t*)0x7fff001feece = t127;
    *(uint8_t*)0x7fff001feecd = t128;
    *(uint8_t*)0x7fff001feecc = t129;
    *(uint8_t*)0x7fff001feecb = t130;
    *(uint8_t*)0x7fff001feeca = t131;
    *(uint8_t*)0x7fff001feec9 = t132;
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
    *(uint8_t*)0x7fff001fee27 = t133;
    *(uint8_t*)0x7fff001fee26 = t134;
    *(uint8_t*)0x7fff001fee25 = t135;
    *(uint8_t*)0x7fff001fee24 = t136;
    *(uint8_t*)0x7fff001fee23 = t137;
    *(uint8_t*)0x7fff001fee22 = t138;
    *(uint8_t*)0x7fff001fee21 = t139;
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
    *(uint8_t*)0x7fff001fef2f = t140;
    *(uint8_t*)0x7fff001fef2e = t141;
    *(uint8_t*)0x7fff001fef2d = t142;
    *(uint8_t*)0x7fff001fef2c = t143;
    *(uint8_t*)0x7fff001fef2b = t144;
    *(uint8_t*)0x7fff001fef2a = t145;
    *(uint8_t*)0x7fff001fef29 = t146;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t147;
    *(uint8_t*)0x7fff001fef3e = t148;
    *(uint8_t*)0x7fff001fef3d = t149;
    *(uint8_t*)0x7fff001fef3c = t150;
    *(uint8_t*)0x7fff001fef3b = t151;
    *(uint8_t*)0x7fff001fef3a = t152;
    *(uint8_t*)0x7fff001fef39 = t153;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t154;
    *(uint8_t*)0x7fff001fef46 = t155;
    *(uint8_t*)0x7fff001fef45 = t156;
    *(uint8_t*)0x7fff001fef44 = t157;
    *(uint8_t*)0x7fff001fef43 = t158;
    *(uint8_t*)0x7fff001fef42 = t159;
    *(uint8_t*)0x7fff001fef41 = t160;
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
    *(uint8_t*)0x7fff001fef67 = t161;
    *(uint8_t*)0x7fff001fef66 = t162;
    *(uint8_t*)0x7fff001fef65 = t163;
    *(uint8_t*)0x7fff001fef64 = t164;
    *(uint8_t*)0x7fff001fef63 = t165;
    *(uint8_t*)0x7fff001fef62 = t166;
    *(uint8_t*)0x7fff001fef61 = t167;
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
    *(uint8_t*)0x7fff001fef97 = t168;
    *(uint8_t*)0x7fff001fef96 = t169;
    *(uint8_t*)0x7fff001fef95 = t170;
    *(uint8_t*)0x7fff001fef94 = t171;
    *(uint8_t*)0x7fff001fef93 = t172;
    *(uint8_t*)0x7fff001fef92 = t173;
    *(uint8_t*)0x7fff001fef91 = t174;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t175;
    *(uint8_t*)0x7fff001fef9e = t176;
    *(uint8_t*)0x7fff001fef9d = t177;
    *(uint8_t*)0x7fff001fef9c = t178;
    *(uint8_t*)0x7fff001fef9b = t179;
    *(uint8_t*)0x7fff001fef9a = t180;
    *(uint8_t*)0x7fff001fef99 = t181;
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
    *(uint8_t*)0x7fff001fefb7 = t182;
    *(uint8_t*)0x7fff001fefb6 = t183;
    *(uint8_t*)0x7fff001fefb5 = t184;
    *(uint8_t*)0x7fff001fefb4 = t185;
    *(uint8_t*)0x7fff001fefb3 = t186;
    *(uint8_t*)0x7fff001fefb2 = t187;
    *(uint8_t*)0x7fff001fefb1 = t188;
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

    // 0x14042f0c2: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141406f43: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141406f54: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1404b9634: push rbp
    *(uint8_t*)0x7fff001fee37 = t161;
    *(uint8_t*)0x7fff001fee36 = t162;
    *(uint8_t*)0x7fff001fee35 = t163;
    *(uint8_t*)0x7fff001fee34 = t164;
    *(uint8_t*)0x7fff001fee33 = t165;
    *(uint8_t*)0x7fff001fee32 = t166;
    *(uint8_t*)0x7fff001fee31 = t167;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1404b9663: cmp r15, rax
    *(bytes<0>*)<sym> = 0x744f821b95414997;

    // 0x1404b9669: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v2815;

    // 0x1404b967c: cmp r15, rax
    *(bytes<0>*)<sym> = 0x744f821b95414998;

    // 0x1404b96c6: mov qword ptr [rbp - 0x110], rdx
    *(uint8_t*)0x7fff001fed27 = t189;
    *(uint8_t*)0x7fff001fed26 = t190;
    *(uint8_t*)0x7fff001fed25 = t191;
    *(uint8_t*)0x7fff001fed24 = t192;
    *(uint8_t*)0x7fff001fed23 = t193;
    *(uint8_t*)0x7fff001fed22 = t194;
    *(uint8_t*)0x7fff001fed21 = t195;
    *(uint64_t*)0x7fff001fed20 = v2898;

    // 0x1404b96d0: mov qword ptr [rbp - 0x120], rdi
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v2917;

    // 0x1404b9707: mov qword ptr [rbp - 0x128], rsi
    *(uint8_t*)0x7fff001fed0f = t196;
    *(uint8_t*)0x7fff001fed0e = t197;
    *(uint8_t*)0x7fff001fed0d = t198;
    *(uint8_t*)0x7fff001fed0c = t199;
    *(uint8_t*)0x7fff001fed0b = t200;
    *(uint8_t*)0x7fff001fed0a = t201;
    *(uint8_t*)0x7fff001fed09 = t202;
    *(uint64_t*)0x7fff001fed08 = v2955;

    // 0x1404b9719: mov qword ptr [rbp - 0x150], rdx
    *(uint8_t*)0x7fff001fece7 = t203;
    *(uint8_t*)0x7fff001fece6 = t204;
    *(uint8_t*)0x7fff001fece5 = t205;
    *(uint8_t*)0x7fff001fece4 = t206;
    *(uint8_t*)0x7fff001fece3 = t207;
    *(uint8_t*)0x7fff001fece2 = t208;
    *(uint8_t*)0x7fff001fece1 = t209;
    *(uint64_t*)0x7fff001fece0 = v2976;

    // 0x1404b9736: mov qword ptr [rbp - 0x148], rsi
    *(uint8_t*)0x7fff001fecef = t210;
    *(uint8_t*)0x7fff001fecee = t211;
    *(uint8_t*)0x7fff001feced = t212;
    *(uint8_t*)0x7fff001fecec = t213;
    *(uint8_t*)0x7fff001feceb = t214;
    *(uint8_t*)0x7fff001fecea = t215;
    *(uint8_t*)0x7fff001fece9 = t216;
    *(uint64_t*)0x7fff001fece8 = v3000;

    // 0x1404b9751: cmp esi, 1
    *(bytes<0>*)<sym> = 0x0;

    // 0x1404b976e: cmp edi, 1
    *(bytes<0>*)<sym> = 0x0;

    // 0x1404b978d: mov qword ptr [rbp - 0x138], rdx
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v3130;

    // 0x1404b97aa: mov qword ptr [rbp - 0x130], rsi
    *(uint8_t*)0x7fff001fed07 = t217;
    *(uint8_t*)0x7fff001fed06 = t218;
    *(uint8_t*)0x7fff001fed05 = t219;
    *(uint8_t*)0x7fff001fed04 = t220;
    *(uint8_t*)0x7fff001fed03 = t221;
    *(uint8_t*)0x7fff001fed02 = t222;
    *(uint8_t*)0x7fff001fed01 = t223;
    *(uint64_t*)0x7fff001fed00 = v3154;

    // 0x1404b97b5: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fedaf = 0x83;
    *(uint8_t*)0x7fff001fedae = 0x33;
    *(uint8_t*)0x7fff001fedad = 0x8a;
    *(uint8_t*)0x7fff001fedac = 0x23;
    *(uint8_t*)0x7fff001fedab = 0x63;
    *(uint8_t*)0x7fff001fedaa = 0x46;
    *(uint8_t*)0x7fff001feda9 = 0x78;
    *(uint64_t*)0x7fff001feda8 = v3173;

    // 0x1404b97c1: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fedcf = t224;
    *(uint8_t*)0x7fff001fedce = t225;
    *(uint8_t*)0x7fff001fedcd = t226;
    *(uint8_t*)0x7fff001fedcc = t227;
    *(uint8_t*)0x7fff001fedcb = t228;
    *(uint8_t*)0x7fff001fedca = t229;
    *(uint8_t*)0x7fff001fedc9 = t230;
    *(uint64_t*)0x7fff001fedc8 = v3186;

    // 0x1404b97ca: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = t231;
    *(uint8_t*)0x7fff001fede6 = t232;
    *(uint8_t*)0x7fff001fede5 = t233;
    *(uint8_t*)0x7fff001fede4 = t234;
    *(uint8_t*)0x7fff001fede3 = t235;
    *(uint8_t*)0x7fff001fede2 = t236;
    *(uint8_t*)0x7fff001fede1 = t237;
    *(uint64_t*)0x7fff001fede0 = v3199;

    // 0x1404b97d6: mov qword ptr [rbp - 0x100], rsi
    *(uint8_t*)0x7fff001fed37 = t238;
    *(uint8_t*)0x7fff001fed36 = t239;
    *(uint8_t*)0x7fff001fed35 = t240;
    *(uint8_t*)0x7fff001fed34 = t241;
    *(uint8_t*)0x7fff001fed33 = t242;
    *(uint8_t*)0x7fff001fed32 = t243;
    *(uint8_t*)0x7fff001fed31 = t244;
    *(uint64_t*)0x7fff001fed30 = v3212;

    // 0x1404b97e5: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x1;
    *(uint8_t*)0x7fff001fedd3 = 0x40;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x3d;
    *(uint64_t*)0x7fff001fedd0 = v3225;

    // 0x1404b97f1: mov qword ptr [rbp - 0x108], rdx
    *(uint8_t*)0x7fff001fed2f = t245;
    *(uint8_t*)0x7fff001fed2e = t246;
    *(uint8_t*)0x7fff001fed2d = t247;
    *(uint8_t*)0x7fff001fed2c = t248;
    *(uint8_t*)0x7fff001fed2b = t249;
    *(uint8_t*)0x7fff001fed2a = t250;
    *(uint8_t*)0x7fff001fed29 = t251;
    *(uint64_t*)0x7fff001fed28 = v3238;

    // 0x1404b9800: mov qword ptr [rbp - 0x140], rdx
    *(uint8_t*)0x7fff001fecf7 = t252;
    *(uint8_t*)0x7fff001fecf6 = t253;
    *(uint8_t*)0x7fff001fecf5 = t254;
    *(uint8_t*)0x7fff001fecf4 = t255;
    *(uint8_t*)0x7fff001fecf3 = t256;
    *(uint8_t*)0x7fff001fecf2 = t257;
    *(uint8_t*)0x7fff001fecf1 = t258;
    *(uint64_t*)0x7fff001fecf0 = v3251;

    // 0x1404b9807: mov qword ptr [rax + r11], rsi
    *(uint8_t*)0x7fff001fecd7 = t238;
    *(uint8_t*)0x7fff001fecd6 = t239;
    *(uint8_t*)0x7fff001fecd5 = t240;
    *(uint8_t*)0x7fff001fecd4 = t241;
    *(uint8_t*)0x7fff001fecd3 = t242;
    *(uint8_t*)0x7fff001fecd2 = t243;
    *(uint8_t*)0x7fff001fecd1 = t244;
    *(uint64_t*)0x7fff001fecd0 = v3212;

    // 0x1404b9811: mov qword ptr [rbp - 0x38], rbx
    *(uint64_t*)0x7fff001fedf8 = v3087;

    // 0x1404b9867: mov qword ptr [rsi + r11], rdi
    *(uint8_t*)0x7fff001fecd7 = t259;
    *(uint8_t*)0x7fff001fecd6 = t260;
    *(uint8_t*)0x7fff001fecd5 = t261;
    *(uint8_t*)0x7fff001fecd4 = t262;
    *(uint8_t*)0x7fff001fecd3 = t263;
    *(uint8_t*)0x7fff001fecd2 = t264;
    *(uint8_t*)0x7fff001fecd1 = t265;
    *(uint64_t*)0x7fff001fecd0 = v3373;

    // 0x1404b98a9: mov qword ptr [rsi + r11], rdi
    *(uint8_t*)0x7fff001fecd7 = t266;
    *(uint8_t*)0x7fff001fecd6 = t267;
    *(uint8_t*)0x7fff001fecd5 = t268;
    *(uint8_t*)0x7fff001fecd4 = t269;
    *(uint8_t*)0x7fff001fecd3 = t270;
    *(uint8_t*)0x7fff001fecd2 = t271;
    *(uint8_t*)0x7fff001fecd1 = t272;
    *(uint64_t*)0x7fff001fecd0 = v3441;

    // 0x1404b98eb: mov qword ptr [rsi + r11], rdi
    *(uint8_t*)0x7fff001fecd7 = t273;
    *(uint8_t*)0x7fff001fecd6 = t274;
    *(uint8_t*)0x7fff001fecd5 = t275;
    *(uint8_t*)0x7fff001fecd4 = t276;
    *(uint8_t*)0x7fff001fecd3 = t277;
    *(uint8_t*)0x7fff001fecd2 = t278;
    *(uint8_t*)0x7fff001fecd1 = t279;
    *(uint64_t*)0x7fff001fecd0 = v3509;

    // 0x1404b992d: mov qword ptr [rsi + r11], rdi
    *(uint8_t*)0x7fff001fecd7 = t280;
    *(uint8_t*)0x7fff001fecd6 = t281;
    *(uint8_t*)0x7fff001fecd5 = t282;
    *(uint8_t*)0x7fff001fecd4 = t283;
    *(uint8_t*)0x7fff001fecd3 = t284;
    *(uint8_t*)0x7fff001fecd2 = t285;
    *(uint8_t*)0x7fff001fecd1 = t286;
    *(uint64_t*)0x7fff001fecd0 = v3577;

    // 0x1404b996f: mov qword ptr [rsi + r11], rdi
    *(uint8_t*)0x7fff001fecd7 = t287;
    *(uint8_t*)0x7fff001fecd6 = t288;
    *(uint8_t*)0x7fff001fecd5 = t289;
    *(uint8_t*)0x7fff001fecd4 = t290;
    *(uint8_t*)0x7fff001fecd3 = t291;
    *(uint8_t*)0x7fff001fecd2 = t292;
    *(uint8_t*)0x7fff001fecd1 = t293;
    *(uint64_t*)0x7fff001fecd0 = v3645;

    // 0x1404b99b1: mov qword ptr [rsi + r11], rdi
    *(uint8_t*)0x7fff001fecd7 = t294;
    *(uint8_t*)0x7fff001fecd6 = t295;
    *(uint8_t*)0x7fff001fecd5 = t296;
    *(uint8_t*)0x7fff001fecd4 = t297;
    *(uint8_t*)0x7fff001fecd3 = t298;
    *(uint8_t*)0x7fff001fecd2 = t299;
    *(uint8_t*)0x7fff001fecd1 = t300;
    *(uint64_t*)0x7fff001fecd0 = v3713;

    // 0x1404b99f3: mov qword ptr [rsi + r11], rdi
    *(uint8_t*)0x7fff001fecd7 = t301;
    *(uint8_t*)0x7fff001fecd6 = t302;
    *(uint8_t*)0x7fff001fecd5 = t303;
    *(uint8_t*)0x7fff001fecd4 = t304;
    *(uint8_t*)0x7fff001fecd3 = t305;
    *(uint8_t*)0x7fff001fecd2 = t306;
    *(uint8_t*)0x7fff001fecd1 = t307;
    *(uint64_t*)0x7fff001fecd0 = v3781;

    // 0x1404b9a35: mov qword ptr [rsi + r11], rdi
    *(uint8_t*)0x7fff001fecd7 = t308;
    *(uint8_t*)0x7fff001fecd6 = t309;
    *(uint8_t*)0x7fff001fecd5 = t310;
    *(uint8_t*)0x7fff001fecd4 = t311;
    *(uint8_t*)0x7fff001fecd3 = t312;
    *(uint8_t*)0x7fff001fecd2 = t313;
    *(uint8_t*)0x7fff001fecd1 = t314;
    *(uint64_t*)0x7fff001fecd0 = v3849;

    // 0x1404b9a77: mov qword ptr [rsi + r11], rdi
    *(uint8_t*)0x7fff001fecd7 = t315;
    *(uint8_t*)0x7fff001fecd6 = t316;
    *(uint8_t*)0x7fff001fecd5 = t317;
    *(uint8_t*)0x7fff001fecd4 = t318;
    *(uint8_t*)0x7fff001fecd3 = t319;
    *(uint8_t*)0x7fff001fecd2 = t320;
    *(uint8_t*)0x7fff001fecd1 = t321;
    *(uint64_t*)0x7fff001fecd0 = v3917;

    // 0x1404b9ab9: mov qword ptr [rsi + r11], rdi
    *(uint8_t*)0x7fff001fecd7 = t322;
    *(uint8_t*)0x7fff001fecd6 = t323;
    *(uint8_t*)0x7fff001fecd5 = t324;
    *(uint8_t*)0x7fff001fecd4 = t325;
    *(uint8_t*)0x7fff001fecd3 = t326;
    *(uint8_t*)0x7fff001fecd2 = t327;
    *(uint8_t*)0x7fff001fecd1 = t328;
    *(uint64_t*)0x7fff001fecd0 = v3985;

    // 0x1404b9afb: mov qword ptr [rsi + r11], rdi
    *(uint8_t*)0x7fff001fecd7 = t329;
    *(uint8_t*)0x7fff001fecd6 = t330;
    *(uint8_t*)0x7fff001fecd5 = t331;
    *(uint8_t*)0x7fff001fecd4 = t332;
    *(uint8_t*)0x7fff001fecd3 = t333;
    *(uint8_t*)0x7fff001fecd2 = t334;
    *(uint8_t*)0x7fff001fecd1 = t335;
    *(uint64_t*)0x7fff001fecd0 = v4053;

    // 0x1404b9b3d: mov qword ptr [rcx + r11], rsi
    *(uint8_t*)0x7fff001fecd7 = t336;
    *(uint8_t*)0x7fff001fecd6 = t337;
    *(uint8_t*)0x7fff001fecd5 = t338;
    *(uint8_t*)0x7fff001fecd4 = t339;
    *(uint8_t*)0x7fff001fecd3 = t340;
    *(uint8_t*)0x7fff001fecd2 = t341;
    *(uint8_t*)0x7fff001fecd1 = t342;
    *(uint64_t*)0x7fff001fecd0 = v4121;

    // 0x1404b9b5a: cmp r15, rax
    *(bytes<0>*)<sym> = 0xf504980bbe87f029;

    // 0x1404b9b60: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v4165;

    // 0x1404b9b70: cmp r15, rax
    *(bytes<0>*)<sym> = 0xf504980bbe87f02a;

    // 0x1404b9b79: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v4195;

    // 0x1404b9b83: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v4212;

    // 0x1404b9bc1: mov qword ptr [rbp - 0x58], r8
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x7f;
    *(uint8_t*)0x7fff001feddc = 0xff;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x1f;
    *(uint8_t*)0x7fff001fedd9 = 0xf0;
    *(uint64_t*)0x7fff001fedd8 = v2792;

    // 0x1404b9bcc: mov qword ptr [rbp - 0x10], r10
    *(uint64_t*)0x7fff001fee20 = v2847;

    // 0x1404b9c08: mov qword ptr [rbp - 0xf8], r12
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x7f;
    *(uint8_t*)0x7fff001fed3c = 0xff;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x1f;
    *(uint8_t*)0x7fff001fed39 = 0xee;
    *(uint64_t*)0x7fff001fed38 = v2673;

    // 0x1404b9c6a: mov qword ptr [rbp - 0x80], r14
    *(uint8_t*)0x7fff001fedb7 = t343;
    *(uint8_t*)0x7fff001fedb6 = t344;
    *(uint8_t*)0x7fff001fedb5 = t345;
    *(uint8_t*)0x7fff001fedb4 = t346;
    *(uint8_t*)0x7fff001fedb3 = t347;
    *(uint8_t*)0x7fff001fedb2 = t348;
    *(uint8_t*)0x7fff001fedb1 = t349;
    *(uint64_t*)0x7fff001fedb0 = v2974;

    // 0x1404b9c71: mov qword ptr [rbp - 0xd8], rdx
    *(uint8_t*)0x7fff001fed5f = t350;
    *(uint8_t*)0x7fff001fed5e = t351;
    *(uint8_t*)0x7fff001fed5d = t352;
    *(uint8_t*)0x7fff001fed5c = t353;
    *(uint8_t*)0x7fff001fed5b = t354;
    *(uint8_t*)0x7fff001fed5a = t355;
    *(uint8_t*)0x7fff001fed59 = t356;
    *(uint64_t*)0x7fff001fed58 = v4504;

    // 0x1404b9cbb: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1404b9cc1: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v4609;

    // 0x1404b9cd6: mov qword ptr [rbp - 0x18], r9
    *(uint64_t*)0x7fff001fee18 = v4368;

    // 0x1404b9cff: mov qword ptr [rbp - 8], r8
    *(uint64_t*)0x7fff001fee28 = v4438;

    // 0x1404b9d12: cmp r14, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1404b9d18: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v4728;

    // 0x1404b9d48: mov dword ptr [rbp - 0x30], r11d
    *(uint32_t*)0x7fff001fee00 = 0x1;

    // 0x1404b9d62: cmp r14, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1404b9d68: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v4830;

    // 0x1404b9d77: mov dword ptr [rbp - 0x40], eax
    *(uint32_t*)0x7fff001fedf0 = 0x1;

    // 0x1404b9d94: cmp r15, rsi
    *(bytes<0>*)<sym> = 0x8be80eeef1b4fb86;

    // 0x1404b9da5: mov qword ptr [rsi + rbx], rdi
    *(uint8_t*)0x7fff001ff13f = t357;
    *(uint8_t*)0x7fff001ff13e = t358;
    *(uint8_t*)0x7fff001ff13d = t359;
    *(uint8_t*)0x7fff001ff13c = t360;
    *(uint8_t*)0x7fff001ff13b = t361;
    *(uint8_t*)0x7fff001ff13a = t362;
    *(uint8_t*)0x7fff001ff139 = t363;
    *(uint64_t*)0x7fff001ff138 = v4541;

    // 0x1404b9db5: cmp r15, rsi
    *(bytes<0>*)<sym> = 0x8be80eeef1b4fb85;

    // 0x1404b9dbc: mov qword ptr [rbp - 0x78], rdi
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v4918;

    // 0x1404b9f07: mov qword ptr [rcx + rax], rsi
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x1b;
    *(uint8_t*)0x7fff001ff009 = 0x8;
    *(uint64_t*)0x7fff001ff008 = v5283;

    // 0x1404ba034: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x729c458abeacf647;

    // 0x1404ba044: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v5649;

    // 0x1404ba0f9: mov qword ptr [rbp - 0x70], r8
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v5860;

    // 0x1404ba152: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x1d682ccd0789c103;

    // 0x1404ba188: mov qword ptr [rbp - 0x20], r10
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v6029;

    // 0x1404ba196: mov qword ptr [rbp - 0xc8], r9
    *(uint8_t*)0x7fff001fed6f = 0x60;
    *(uint8_t*)0x7fff001fed6e = 0x9a;
    *(uint8_t*)0x7fff001fed6d = 0x69;
    *(uint8_t*)0x7fff001fed6c = 0x8f;
    *(uint8_t*)0x7fff001fed6b = 0x7;
    *(uint8_t*)0x7fff001fed6a = 0x2e;
    *(uint8_t*)0x7fff001fed69 = 0xcb;
    *(uint64_t*)0x7fff001fed68 = v6058;

    // 0x1404ba21e: mov qword ptr [rbp - 0x98], r15
    *(uint8_t*)0x7fff001fed9f = 0xc;
    *(uint8_t*)0x7fff001fed9e = 0x7f;
    *(uint8_t*)0x7fff001fed9d = 0x2a;
    *(uint8_t*)0x7fff001fed9c = 0x60;
    *(uint8_t*)0x7fff001fed9b = 0x65;
    *(uint8_t*)0x7fff001fed9a = 0x1f;
    *(uint8_t*)0x7fff001fed99 = 0x8d;
    *(uint64_t*)0x7fff001fed98 = v2796;

    // 0x1404ba235: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v6252;

    // 0x1404ba252: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v6292;

    // 0x1404ba263: mov qword ptr [rbp - 0xa8], rsi
    *(uint8_t*)0x7fff001fed8f = t364;
    *(uint8_t*)0x7fff001fed8e = t365;
    *(uint8_t*)0x7fff001fed8d = t366;
    *(uint8_t*)0x7fff001fed8c = t367;
    *(uint8_t*)0x7fff001fed8b = t368;
    *(uint8_t*)0x7fff001fed8a = t369;
    *(uint8_t*)0x7fff001fed89 = t370;
    *(uint64_t*)0x7fff001fed88 = v6118;

    // 0x1404ba29f: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = t371;
    *(uint8_t*)0x7fff001fed7e = t372;
    *(uint8_t*)0x7fff001fed7d = t373;
    *(uint8_t*)0x7fff001fed7c = t374;
    *(uint8_t*)0x7fff001fed7b = t375;
    *(uint8_t*)0x7fff001fed7a = t376;
    *(uint8_t*)0x7fff001fed79 = t377;
    *(uint64_t*)0x7fff001fed78 = v6376;

    // 0x1404ba2e2: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = t378;
    *(uint8_t*)0x7fff001fed86 = t379;
    *(uint8_t*)0x7fff001fed85 = t380;
    *(uint8_t*)0x7fff001fed84 = t381;
    *(uint8_t*)0x7fff001fed83 = t382;
    *(uint8_t*)0x7fff001fed82 = t383;
    *(uint8_t*)0x7fff001fed81 = t384;
    *(uint64_t*)0x7fff001fed80 = v6456;

    // 0x1404ba302: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v6511;

    // 0x1404ba337: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = 0x5a;
    *(uint8_t*)0x7fff001fedf6 = 0xa3;
    *(uint8_t*)0x7fff001fedf5 = 0xd0;
    *(uint8_t*)0x7fff001fedf4 = 0xc0;
    *(uint8_t*)0x7fff001fedf3 = 0x28;
    *(uint8_t*)0x7fff001fedf2 = 0x63;
    *(uint8_t*)0x7fff001fedf1 = 0x70;
    *(uint64_t*)0x7fff001fedf0 = v6582;

    // 0x1404ba341: mov qword ptr [rbp - 0xa0], r15
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v6265;

    // 0x1404ba35c: mov qword ptr [rbp - 8], rcx
    *(uint64_t*)0x7fff001fee28 = v6639;

    // 0x1404ba425: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v6870;

    // 0x1404ba474: cmp r11, rax
    *(bytes<0>*)<sym> = 0xb73afdc857cd04d4;

    // 0x1404ba4c3: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v7030;

    // 0x1404ba4fb: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v7103;

    // 0x1404ba509: mov qword ptr [rbp - 0x38], r12
    *(uint8_t*)0x7fff001fedff = 0xbc;
    *(uint8_t*)0x7fff001fedfe = 0xb0;
    *(uint8_t*)0x7fff001fedfd = 0x2;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0xdc;
    *(uint8_t*)0x7fff001fedfa = 0x13;
    *(uint8_t*)0x7fff001fedf9 = 0xe8;
    *(uint64_t*)0x7fff001fedf8 = v7132;

    // 0x1404ba558: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2f = 0x6b;
    *(uint8_t*)0x7fff001fee2e = 0xd8;
    *(uint8_t*)0x7fff001fee2d = 0x8b;
    *(uint8_t*)0x7fff001fee2c = 0xe1;
    *(uint8_t*)0x7fff001fee2b = 0x70;
    *(uint8_t*)0x7fff001fee2a = 0xb9;
    *(uint8_t*)0x7fff001fee29 = 0x60;
    *(uint64_t*)0x7fff001fee28 = v7244;

    // 0x1404ba628: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = t385;
    *(uint8_t*)0x7fff001fedce = t386;
    *(uint8_t*)0x7fff001fedcd = t387;
    *(uint8_t*)0x7fff001fedcc = t388;
    *(uint8_t*)0x7fff001fedcb = t389;
    *(uint8_t*)0x7fff001fedca = t390;
    *(uint8_t*)0x7fff001fedc9 = t391;
    *(uint64_t*)0x7fff001fedc8 = v7498;

    // 0x1404ba66e: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v7585;

    // 0x1404ba694: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t392;
    *(uint8_t*)0x7fff001fedee = t393;
    *(uint8_t*)0x7fff001feded = t394;
    *(uint8_t*)0x7fff001fedec = t395;
    *(uint8_t*)0x7fff001fedeb = t396;
    *(uint8_t*)0x7fff001fedea = t397;
    *(uint8_t*)0x7fff001fede9 = t398;
    *(uint64_t*)0x7fff001fede8 = v7653;

    // 0x1404ba7b4: mov qword ptr [r13], rax
    *(uint8_t*)0x7fff001fee47 = 0x6b;
    *(uint8_t*)0x7fff001fee46 = 0xd8;
    *(uint8_t*)0x7fff001fee45 = 0x8b;
    *(uint8_t*)0x7fff001fee44 = 0xe1;
    *(uint8_t*)0x7fff001fee43 = 0x70;
    *(uint8_t*)0x7fff001fee42 = 0xb9;
    *(uint8_t*)0x7fff001fee41 = 0x60;
    *(uint64_t*)0x7fff001fee40 = v7936;

    // 0x1404ba7bc: mov qword ptr [r13 + 8], rax
    *(uint8_t*)0x7fff001fee4f = t399;
    *(uint8_t*)0x7fff001fee4e = t400;
    *(uint8_t*)0x7fff001fee4d = t401;
    *(uint8_t*)0x7fff001fee4c = t402;
    *(uint8_t*)0x7fff001fee4b = t403;
    *(uint8_t*)0x7fff001fee4a = t404;
    *(uint8_t*)0x7fff001fee49 = t405;
    *(uint64_t*)0x7fff001fee48 = v7949;

    // 0x1404ba7c4: mov qword ptr [r13 + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t406;
    *(uint8_t*)0x7fff001fee76 = t407;
    *(uint8_t*)0x7fff001fee75 = t408;
    *(uint8_t*)0x7fff001fee74 = t409;
    *(uint8_t*)0x7fff001fee73 = t410;
    *(uint8_t*)0x7fff001fee72 = t411;
    *(uint8_t*)0x7fff001fee71 = t412;
    *(uint64_t*)0x7fff001fee70 = v7962;

    // 0x1404ba7c8: mov qword ptr [r13 + 0x50], rdx
    *(uint8_t*)0x7fff001fee97 = t413;
    *(uint8_t*)0x7fff001fee96 = t414;
    *(uint8_t*)0x7fff001fee95 = t415;
    *(uint8_t*)0x7fff001fee94 = t416;
    *(uint8_t*)0x7fff001fee93 = t417;
    *(uint8_t*)0x7fff001fee92 = t418;
    *(uint8_t*)0x7fff001fee91 = t419;
    *(uint64_t*)0x7fff001fee90 = v7720;

    // 0x1404ba7cc: mov qword ptr [r13 + 0x88], rbx
    *(uint8_t*)0x7fff001feecf = t420;
    *(uint8_t*)0x7fff001feece = t421;
    *(uint8_t*)0x7fff001feecd = t422;
    *(uint8_t*)0x7fff001feecc = t423;
    *(uint8_t*)0x7fff001feecb = t424;
    *(uint8_t*)0x7fff001feeca = t425;
    *(uint8_t*)0x7fff001feec9 = t426;
    *(uint64_t*)0x7fff001feec8 = v7753;

    // 0x1404ba7d3: mov qword ptr [r13 + 0xe8], r14
    *(uint8_t*)0x7fff001fef2f = t427;
    *(uint8_t*)0x7fff001fef2e = t428;
    *(uint8_t*)0x7fff001fef2d = t429;
    *(uint8_t*)0x7fff001fef2c = t430;
    *(uint8_t*)0x7fff001fef2b = t431;
    *(uint8_t*)0x7fff001fef2a = t432;
    *(uint8_t*)0x7fff001fef29 = t433;
    *(uint64_t*)0x7fff001fef28 = v7781;

    // 0x1404ba7da: mov qword ptr [r13 + 0xf0], r11
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v7892;

    // 0x1404ba7e1: mov qword ptr [r13 + 0xf8], rdi
    *(uint8_t*)0x7fff001fef3f = t434;
    *(uint8_t*)0x7fff001fef3e = t435;
    *(uint8_t*)0x7fff001fef3d = t436;
    *(uint8_t*)0x7fff001fef3c = t437;
    *(uint8_t*)0x7fff001fef3b = t438;
    *(uint8_t*)0x7fff001fef3a = t439;
    *(uint8_t*)0x7fff001fef39 = t440;
    *(uint64_t*)0x7fff001fef38 = v7910;

    // 0x1404ba7f3: and edx, esi
    *(bytes<0>*)<sym> = t441;

    // 0x1404ba83a: mov qword ptr [r13 + 0x100], rdx
    *(uint8_t*)0x7fff001fef47 = t442;
    *(uint8_t*)0x7fff001fef46 = t443;
    *(uint8_t*)0x7fff001fef45 = t444;
    *(uint8_t*)0x7fff001fef44 = t445;
    *(uint8_t*)0x7fff001fef43 = t446;
    *(uint8_t*)0x7fff001fef42 = t447;
    *(uint8_t*)0x7fff001fef41 = t448;
    *(uint64_t*)0x7fff001fef40 = v8099;

    // 0x1404ba861: mov qword ptr [r13 + 0x120], rdx
    *(uint8_t*)0x7fff001fef67 = t449;
    *(uint8_t*)0x7fff001fef66 = t450;
    *(uint8_t*)0x7fff001fef65 = t451;
    *(uint8_t*)0x7fff001fef64 = t452;
    *(uint8_t*)0x7fff001fef63 = t453;
    *(uint8_t*)0x7fff001fef62 = t454;
    *(uint8_t*)0x7fff001fef61 = t455;
    *(uint64_t*)0x7fff001fef60 = v8126;

    // 0x1404ba885: mov qword ptr [r13 + 0x150], rcx
    *(uint8_t*)0x7fff001fef97 = t456;
    *(uint8_t*)0x7fff001fef96 = t457;
    *(uint8_t*)0x7fff001fef95 = t458;
    *(uint8_t*)0x7fff001fef94 = t459;
    *(uint8_t*)0x7fff001fef93 = t460;
    *(uint8_t*)0x7fff001fef92 = t461;
    *(uint8_t*)0x7fff001fef91 = t462;
    *(uint64_t*)0x7fff001fef90 = v8155;

    // 0x1404ba97f: mov qword ptr [r13 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x4;
    *(uint64_t*)0x7fff001fefb0 = v8411;

    // 0x1404ba9f2: mov qword ptr [r13 + 0x198], rsi
    *(uint8_t*)0x7fff001fefdf = 0x6d;
    *(uint8_t*)0x7fff001fefde = 0xc5;
    *(uint8_t*)0x7fff001fefdd = 0x36;
    *(uint8_t*)0x7fff001fefdc = 0x52;
    *(uint8_t*)0x7fff001fefdb = 0x6e;
    *(uint8_t*)0x7fff001fefda = 0xf0;
    *(uint8_t*)0x7fff001fefd9 = 0x58;
    *(uint64_t*)0x7fff001fefd8 = v8540;

    // 0x1403af57e: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3a;
    *(uint8_t*)0x7fff001fee39 = 0xf5;
    *(uint64_t*)0x7fff001fee38 = 0x1403af583;

    // 0x1403af58b: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3a;
    *(uint8_t*)0x7fff001feff9 = 0xf5;
    *(uint64_t*)0x7fff001feff8 = 0x1403af58f;

    // 0x1401b087e: push rsi
    *(uint8_t*)0x7fff001feff7 = t463;
    *(uint8_t*)0x7fff001feff6 = t464;
    *(uint8_t*)0x7fff001feff5 = t465;
    *(uint8_t*)0x7fff001feff4 = t466;
    *(uint8_t*)0x7fff001feff3 = t467;
    *(uint8_t*)0x7fff001feff2 = t468;
    *(uint8_t*)0x7fff001feff1 = t469;
    *(uint64_t*)0x7fff001feff0 = v8775;

    // 0x1401b087f: push rdi
    *(uint8_t*)0x7fff001fefef = t470;
    *(uint8_t*)0x7fff001fefee = t471;
    *(uint8_t*)0x7fff001fefed = t472;
    *(uint8_t*)0x7fff001fefec = t473;
    *(uint8_t*)0x7fff001fefeb = t474;
    *(uint8_t*)0x7fff001fefea = t475;
    *(uint8_t*)0x7fff001fefe9 = t476;
    *(uint64_t*)0x7fff001fefe8 = v8807;

    // 0x1401b0880: push rbx
    *(uint8_t*)0x7fff001fefe7 = t477;
    *(uint8_t*)0x7fff001fefe6 = t478;
    *(uint8_t*)0x7fff001fefe5 = t479;
    *(uint8_t*)0x7fff001fefe4 = t480;
    *(uint8_t*)0x7fff001fefe3 = t481;
    *(uint8_t*)0x7fff001fefe2 = t482;
    *(uint8_t*)0x7fff001fefe1 = t483;
    *(uint64_t*)0x7fff001fefe0 = v8805;

    // 0x1401b090a: call r9
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x1;
    *(uint8_t*)0x7fff001fefbb = 0x40;
    *(uint8_t*)0x7fff001fefba = 0x1b;
    *(uint8_t*)0x7fff001fefb9 = 0x9;
    *(uint64_t*)0x7fff001fefb8 = 0x1401b090d;

    // 0x26fd45117c540e62: add byte ptr [rax], al
    *(uint8_t*)0x6872ff4729b8ccd0 = t484;
    *(uint8_t*)0x6872ff4729b8ccd0 = t484;

    // 0x26fd45117c540e64: add byte ptr [rax], al
    *(uint8_t*)0x6872ff4729b8ccd0 = t485;
    *(uint8_t*)0x6872ff4729b8ccd0 = t485;

    // 0x26fd45117c540e66: add byte ptr [rax], al
    *(uint8_t*)0x6872ff4729b8ccd0 = t486;
    *(uint8_t*)0x6872ff4729b8ccd0 = t486;

    // 0x26fd45117c540e68: add byte ptr [rax], al
    *(uint8_t*)0x6872ff4729b8ccd0 = t487;
    *(uint8_t*)0x6872ff4729b8ccd0 = t487;

    // 0x26fd45117c540e6a: add byte ptr [rax], al
    *(uint8_t*)0x6872ff4729b8ccd0 = t488;
    *(uint8_t*)0x6872ff4729b8ccd0 = t488;

    // 0x26fd45117c540e6c: add byte ptr [rax], al
    *(uint8_t*)0x6872ff4729b8ccd0 = t489;
    *(uint8_t*)0x6872ff4729b8ccd0 = t489;

    // 0x26fd45117c540e6e: add byte ptr [rax], al
    *(uint8_t*)0x6872ff4729b8ccd0 = t490;
    *(uint8_t*)0x6872ff4729b8ccd0 = t490;

    // 0x26fd45117c540e70: add byte ptr [rax], al
    *(uint8_t*)0x6872ff4729b8ccd0 = t491;
    *(uint8_t*)0x6872ff4729b8ccd0 = t491;

    // 0x26fd45117c540e72: add byte ptr [rax], al
    *(uint8_t*)0x6872ff4729b8ccd0 = t492;
    *(uint8_t*)0x6872ff4729b8ccd0 = t492;

    // 0x26fd45117c540e74: add byte ptr [rax], al
    *(uint8_t*)0x6872ff4729b8ccd0 = t493;
    *(uint8_t*)0x6872ff4729b8ccd0 = t493;

    // 0x26fd45117c540e76: add byte ptr [rax], al
    *(uint8_t*)0x6872ff4729b8ccd0 = t494;
    *(uint8_t*)0x6872ff4729b8ccd0 = t494;

    // 0x26fd45117c540e78: add byte ptr [rax], al
    *(uint8_t*)0x6872ff4729b8ccd0 = t495;
    *(uint8_t*)0x6872ff4729b8ccd0 = t495;

    // 0x26fd45117c540e7a: add byte ptr [rax], al
    *(uint8_t*)0x6872ff4729b8ccd0 = t496;
    *(uint8_t*)0x6872ff4729b8ccd0 = t496;

    // 0x26fd45117c540e7c: add byte ptr [rax], al
    *(uint8_t*)0x6872ff4729b8ccd0 = t497;
    *(uint8_t*)0x6872ff4729b8ccd0 = t497;

    // 0x26fd45117c540e7e: add byte ptr [rax], al
    *(uint8_t*)0x6872ff4729b8ccd0 = t498;
    *(uint8_t*)0x6872ff4729b8ccd0 = t498;

    // 0x26fd45117c540e80: add byte ptr [rax], al
    *(uint8_t*)0x6872ff4729b8ccd0 = t499;
    *(uint8_t*)0x6872ff4729b8ccd0 = t499;

    // 0x26fd45117c540e82: add byte ptr [rax], al
    *(uint8_t*)0x6872ff4729b8ccd0 = t500;
    *(uint8_t*)0x6872ff4729b8ccd0 = t500;

    // 0x26fd45117c540e84: add byte ptr [rax], al
    *(uint8_t*)0x6872ff4729b8ccd0 = t501;
    *(uint8_t*)0x6872ff4729b8ccd0 = t501;

    // 0x26fd45117c540e86: add byte ptr [rax], al
    *(uint8_t*)0x6872ff4729b8ccd0 = t502;
    *(uint8_t*)0x6872ff4729b8ccd0 = t502;

    // 0x26fd45117c540e88: add byte ptr [rax], al
    *(uint8_t*)0x6872ff4729b8ccd0 = t503;
    *(uint8_t*)0x6872ff4729b8ccd0 = t503;

    // 0x26fd45117c540e8a: add byte ptr [rax], al
    *(uint8_t*)0x6872ff4729b8ccd0 = t504;
    *(uint8_t*)0x6872ff4729b8ccd0 = t504;

    // 0x26fd45117c540e8c: add byte ptr [rax], al
    *(uint8_t*)0x6872ff4729b8ccd0 = t505;
    *(uint8_t*)0x6872ff4729b8ccd0 = t505;

    // 0x26fd45117c540e8e: add byte ptr [rax], al
    *(uint8_t*)0x6872ff4729b8ccd0 = t506;
    *(uint8_t*)0x6872ff4729b8ccd0 = t506;

    // 0x26fd45117c540e90: add byte ptr [rax], al
    *(uint8_t*)0x6872ff4729b8ccd0 = t507;
    *(uint8_t*)0x6872ff4729b8ccd0 = t507;

    // 0x26fd45117c540e92: add byte ptr [rax], al
    *(uint8_t*)0x6872ff4729b8ccd0 = t508;
    *(uint8_t*)0x6872ff4729b8ccd0 = t508;

    // 0x26fd45117c540e94: add byte ptr [rax], al
    *(uint8_t*)0x6872ff4729b8ccd0 = t509;
    *(uint8_t*)0x6872ff4729b8ccd0 = t509;

    // 0x26fd45117c540e96: add byte ptr [rax], al
    *(uint8_t*)0x6872ff4729b8ccd0 = t510;
    *(uint8_t*)0x6872ff4729b8ccd0 = t510;

    // 0x26fd45117c540e98: add byte ptr [rax], al
    *(uint8_t*)0x6872ff4729b8ccd0 = t511;
    *(uint8_t*)0x6872ff4729b8ccd0 = t511;

    // 0x26fd45117c540e9a: add byte ptr [rax], al
    *(uint8_t*)0x6872ff4729b8ccd0 = t512;
    *(uint8_t*)0x6872ff4729b8ccd0 = t512;

    // 0x26fd45117c540e9c: add byte ptr [rax], al
    *(uint8_t*)0x6872ff4729b8ccd0 = t513;
    *(uint8_t*)0x6872ff4729b8ccd0 = t513;

    // 0x26fd45117c540e9e: add byte ptr [rax], al
    *(uint8_t*)0x6872ff4729b8ccd0 = t514;
    *(uint8_t*)0x6872ff4729b8ccd0 = t514;

    // 0x26fd45117c540ea0: add byte ptr [rax], al
    *(uint8_t*)0x6872ff4729b8ccd0 = t515;
    *(uint8_t*)0x6872ff4729b8ccd0 = t515;

    // 0x26fd45117c540ea2: add byte ptr [rax], al
    *(uint8_t*)0x6872ff4729b8ccd0 = t516;
    *(uint8_t*)0x6872ff4729b8ccd0 = t516;

    // 0x26fd45117c540ea4: add byte ptr [rax], al
    *(uint8_t*)0x6872ff4729b8ccd0 = t517;
    *(uint8_t*)0x6872ff4729b8ccd0 = t517;

    // 0x26fd45117c540ea6: add byte ptr [rax], al
    *(uint8_t*)0x6872ff4729b8ccd0 = t518;
    *(uint8_t*)0x6872ff4729b8ccd0 = t518;

    // 0x26fd45117c540ea8: add byte ptr [rax], al
    *(uint8_t*)0x6872ff4729b8ccd0 = t519;
    *(uint8_t*)0x6872ff4729b8ccd0 = t519;

    // 0x26fd45117c540eaa: add byte ptr [rax], al
    *(uint8_t*)0x6872ff4729b8ccd0 = t520;
    *(uint8_t*)0x6872ff4729b8ccd0 = t520;

    // 0x26fd45117c540eac: add byte ptr [rax], al
    *(uint8_t*)0x6872ff4729b8ccd0 = t521;
    *(uint8_t*)0x6872ff4729b8ccd0 = t521;

    // 0x26fd45117c540eae: add byte ptr [rax], al
    *(uint8_t*)0x6872ff4729b8ccd0 = t522;
    *(uint8_t*)0x6872ff4729b8ccd0 = t522;

    // 0x26fd45117c540eb0: add byte ptr [rax], al
    *(uint8_t*)0x6872ff4729b8ccd0 = t523;
    *(uint8_t*)0x6872ff4729b8ccd0 = t523;

    // 0x26fd45117c540eb2: add byte ptr [rax], al
    *(uint8_t*)0x6872ff4729b8ccd0 = t524;
    *(uint8_t*)0x6872ff4729b8ccd0 = t524;

    // 0x26fd45117c540eb4: add byte ptr [rax], al
    *(uint8_t*)0x6872ff4729b8ccd0 = t525;
    *(uint8_t*)0x6872ff4729b8ccd0 = t525;

    // 0x26fd45117c540eb6: add byte ptr [rax], al
    *(uint8_t*)0x6872ff4729b8ccd0 = t526;
    *(uint8_t*)0x6872ff4729b8ccd0 = t526;
```
