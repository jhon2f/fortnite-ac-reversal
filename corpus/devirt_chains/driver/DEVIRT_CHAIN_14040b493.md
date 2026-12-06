# Devirtualized pseudocode — chain driver_14040b493

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14040b493` |
| seed | `0xbc89e3da402fd55` |
| insns_emulated | `3590` |
| expected_insns | `882` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x5ef25e7717c34c4e` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 900 |
| raw mem_writes | 6254 |
| stmts after lifting | 2046 |
| constant-only writes before fold | 1114 |
| constant-only writes after fold  | 1114 |
| byte-stores coalesced | 104 |
| stmts killed by DCE | 601 |
| CSE duplicate RHS avoided | 50 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.41 |

## Final register state (meta.final_regs)

```
   rax = 0x301837ffbf439d9e
   rcx = 0xabbf7e782c21fc29
   rdx = 0x7b862c92752b9362
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fef88
   rip = 0x5ef25e7717c34c50
```

## CSE common sub-expressions

```
    t1 = (v2965 - v3043)
    t2 = (v3045 + v3036)
    t3 = (v3101 + v3053)
    t4 = (v3444 - v3438)
    t5 = (v3438 + v3043)
    t6 = (v3540 - v3043)
    t7 = (v3542 - v3416)
    t8 = (v3550 - v3494)
    t9 = (v4194 ^ v4190)
   t10 = (v4196 * v4190)
   t11 = (v4207 >> 0x3c)
   t12 = (v4216 >> 0x20)
   t13 = (v4218 >> (zext<64>(extract<7:0>(v4209)) & 0x3f))
   t14 = (v4225 ^ v4203)
   t15 = (v4240 * v4190)
   t16 = (v4253 ^ v4251)
   t17 = (v4257 * v4251)
   t18 = (v4268 >> 0x3c)
   t19 = (v4277 >> 0x20)
   t20 = (v4279 >> (zext<64>(extract<7:0>(v4270)) & 0x3f))
   t21 = (v4286 ^ v4264)
   t22 = (v4293 * v4251)
   t23 = (v4300 ^ v4247)
   t24 = (v4311 ^ v4304)
   t25 = (v4322 ^ v4320)
   t26 = (v4324 * v4320)
   t27 = (v4335 >> 0x3c)
   t28 = (v4344 >> 0x20)
   t29 = (v4346 >> (zext<64>(extract<7:0>(v4337)) & 0x3f))
   t30 = (v4353 ^ v4331)
   t31 = (v4360 * v4320)
   t32 = (v4367 ^ v4247)
   t33 = (v4378 ^ v4371)
   t34 = (v4380 | v4313)
   t35 = concat(extract<63:8>(v4313), ((v4439 == 1) ? 0x1 : 0x0))
   t36 = (v4445 ^ v4443)
   t37 = (v4447 * v4443)
   t38 = (v4458 >> 0x3c)
   t39 = (v4467 >> 0x20)
   t40 = (v4469 >> (zext<64>(extract<7:0>(v4460)) & 0x3f))
   t41 = (v4476 ^ v4454)
   t42 = (v4483 * v4443)
   t43 = concat(0x0, (0x1 & ((v4439 == 1) ? 0x1 : 0x0)))
   t44 = (v4490 ^ v4247)
   t45 = concat(0x0, ((v4516 == 1) ? 0x1 : 0x0))
   t46 = zext<?>(v4523)
   t47 = zext<?>(v4526)
   t48 = (v4547 ^ v4545)
   t49 = (v4549 * v4545)
   t50 = (v4560 >> 0x3c)
   t51 = (v4569 >> 0x20)
   t52 = (v4571 >> (zext<64>(extract<7:0>(v4562)) & 0x3f))
   t53 = (v4578 ^ v4556)
   t54 = (v4585 * v4545)
   t55 = (v4592 ^ v4247)
   t56 = (v4596 - v4232)
   t57 = (v4603 - v4432)
   t58 = (v4619 + v4611)
   t59 = (v4621 * v4527)
   t60 = (v4432 + v4629)
   t61 = (v4659 - v4633)
   t62 = (v4661 - v4232)
   t63 = (v5044 - v4629)
   t64 = (v5068 + v5060)
   t65 = (v5510 - v4629)
   t66 = (v5542 + v5534)
   t67 = (v5552 + v4633)
   t68 = (v5584 + v5576)
   t69 = (v5638 + v2965)
   t70 = (v5640 + v5650)
   t71 = (v5669 * v5665)
   t72 = (v5630 + v5671)
   t73 = zext<?>(v5700)
   t74 = (v5701 + v5671)
   t75 = (v5716 * v5667)
   t76 = (v5722 * v5667)
   t77 = (v5718 + v5735)
   t78 = (v5708 - v5735)
   t79 = (v5729 - v5735)
   t80 = (v5739 + v5765)
   t81 = (v5755 - v5765)
   t82 = (v5787 - v5794)
   t83 = (v5804 + v5796)
   t84 = (v5825 ^ v5837)
   t85 = (v5839 - v5794)
   t86 = (v5846 - v5833)
   t87 = (v5862 + v5833)
   t88 = (v5900 * v5896)
   t89 = (v5923 * v5921)
   t90 = (v5925 + v5657)
   t91 = (v5937 >> 0x5)
   t92 = (v5939 + v5902)
   t93 = (v5969 | v5956)
   t94 = (v5992 * v5994)
   t95 = (v5994 + v5866)
   t96 = (v5996 - v5866)
   t97 = -(v5866)
   t98 = (v6016 * v5985)
   t99 = (v6032 * v5898)
  t100 = (v6041 - v6028)
  t101 = (v6045 * v5985)
  t102 = (v5777 * v6059)
  t103 = (v6066 + v5769)
  t104 = (v6000 + v6024)
  t105 = (v6008 - v6024)
  t106 = (v6117 * v6119)
  t107 = (v6127 * v6125)
  t108 = (v6133 * v6119)
  t109 = (v6121 + v6154)
  t110 = (v6140 - v6154)
  t111 = (v6166 * v6176)
  t112 = (v6183 + v6158)
  t113 = (v6195 * v6039)
  t114 = (v6201 * v6039)
  t115 = (v6197 + v6028)
  t116 = (v6203 - v6028)
  t117 = (v6207 + v6053)
  t118 = (v6215 - v6053)
  t119 = (v6275 | v6152)
  t120 = (v6282 * v6271)
  t121 = (v6293 - v6289)
  t122 = (v6289 + v6261)
  t123 = (v6317 + v6309)
  t124 = (v6361 * v6363)
  t125 = (v6382 * v6376)
  t126 = (v6384 + v6365)
  t127 = (v6396 * v6376)
  t128 = (v6402 * v6380)
  t129 = (v5929 + v6398)
  t130 = (v6409 + v6398)
  t131 = (v6388 + v6431)
  t132 = (v6421 - v6431)
  t133 = (v6443 * v6059)
  t134 = (v6451 + v6435)
  t135 = (v6520 - v6711)
  t136 = (v6713 + v6704)
  t137 = (v6735 - v6711)
  t138 = (v6737 - v6731)
  t139 = (v6753 + v6731)
  t140 = (v6711 + v6759)
  t141 = -(v6759)
  t142 = (v6775 * v6059)
  t143 = (v6783 + v6767)
  t144 = (v6977 * v4527)
  t145 = (v6967 - v6985)
  t146 = (v6997 + v6989)
  t147 = (v7019 + v7011)
  t148 = (v7041 + v7033)
  t149 = (v7071 + v6985)
  t150 = (v7111 + v7103)
  t151 = (v7113 + v5598)
  t152 = (v7161 * v7329)
  t153 = (v7335 >> 0x20)
  t154 = (v7344 >> 0x3c)
  t155 = (v7337 >> (zext<64>(extract<7:0>(v7346)) & 0x3f))
  t156 = (v7353 ^ v7331)
  t157 = (v7360 * v7329)
  t158 = (v7367 ^ v7325)
  t159 = zext<?>(v7380)
  t160 = zext<?>(v7385)
  t161 = (v7185 << 0x5)
  t162 = (v7327 | v7404)
  t163 = zext<?>(v7418)
  t164 = zext<?>(v7421)
  t165 = concat(extract<63:8>(v7422), (extract<7:0>(v7421) ^ 0x26))
  t166 = (v7446 * v7371)
  t167 = (v7452 ^ v7448)
  t168 = (v7479 * v7371)
  t169 = (v7485 ^ v7325)
  t170 = (v7487 ^ v7481)
  t171 = (v7501 * v7371)
  t172 = (v7507 - v7503)
  t173 = extract<63:56>(v2048)
  t174 = extract<55:48>(v2048)
  t175 = extract<47:40>(v2048)
  t176 = extract<39:32>(v2048)
  t177 = extract<31:24>(v2048)
  t178 = extract<23:16>(v2048)
  t179 = extract<15:8>(v2048)
  t180 = extract<63:56>(v2050)
  t181 = extract<55:48>(v2050)
  t182 = extract<47:40>(v2050)
  t183 = extract<39:32>(v2050)
  t184 = extract<31:24>(v2050)
  t185 = extract<23:16>(v2050)
  t186 = extract<15:8>(v2050)
  t187 = extract<63:56>(v2054)
  t188 = extract<55:48>(v2054)
  t189 = extract<47:40>(v2054)
  t190 = extract<39:32>(v2054)
  t191 = extract<31:24>(v2054)
  t192 = extract<23:16>(v2054)
  t193 = extract<15:8>(v2054)
  t194 = extract<63:56>(v2058)
  t195 = extract<55:48>(v2058)
  t196 = extract<47:40>(v2058)
  t197 = extract<39:32>(v2058)
  t198 = extract<31:24>(v2058)
  t199 = extract<23:16>(v2058)
  t200 = extract<15:8>(v2058)
  t201 = extract<63:56>(v2056)
  t202 = extract<55:48>(v2056)
  t203 = extract<47:40>(v2056)
  t204 = extract<39:32>(v2056)
  t205 = extract<31:24>(v2056)
  t206 = extract<23:16>(v2056)
  t207 = extract<15:8>(v2056)
  t208 = extract<63:56>(v2051)
  t209 = extract<55:48>(v2051)
  t210 = extract<47:40>(v2051)
  t211 = extract<39:32>(v2051)
  t212 = extract<31:24>(v2051)
  t213 = extract<23:16>(v2051)
  t214 = extract<15:8>(v2051)
  t215 = extract<63:56>(v2053)
  t216 = extract<55:48>(v2053)
  t217 = extract<47:40>(v2053)
  t218 = extract<39:32>(v2053)
  t219 = extract<31:24>(v2053)
  t220 = extract<23:16>(v2053)
  t221 = extract<15:8>(v2053)
  t222 = extract<63:56>(v2055)
  t223 = extract<55:48>(v2055)
  t224 = extract<47:40>(v2055)
  t225 = extract<39:32>(v2055)
  t226 = extract<31:24>(v2055)
  t227 = extract<23:16>(v2055)
  t228 = extract<15:8>(v2055)
  t229 = extract<63:56>(v2057)
  t230 = extract<55:48>(v2057)
  t231 = extract<47:40>(v2057)
  t232 = extract<39:32>(v2057)
  t233 = extract<31:24>(v2057)
  t234 = extract<23:16>(v2057)
  t235 = extract<15:8>(v2057)
  t236 = extract<63:56>(v2403)
  t237 = extract<55:48>(v2403)
  t238 = extract<47:40>(v2403)
  t239 = extract<39:32>(v2403)
  t240 = extract<31:24>(v2403)
  t241 = extract<23:16>(v2403)
  t242 = extract<15:8>(v2403)
  t243 = extract<63:56>(v2059)
  t244 = extract<55:48>(v2059)
  t245 = extract<47:40>(v2059)
  t246 = extract<39:32>(v2059)
  t247 = extract<31:24>(v2059)
  t248 = extract<23:16>(v2059)
  t249 = extract<15:8>(v2059)
  t250 = extract<63:56>(v2049)
  t251 = extract<55:48>(v2049)
  t252 = extract<47:40>(v2049)
  t253 = extract<39:32>(v2049)
  t254 = extract<31:24>(v2049)
  t255 = extract<23:16>(v2049)
  t256 = extract<15:8>(v2049)
  t257 = extract<63:56>(v2805)
  t258 = extract<55:48>(v2805)
  t259 = extract<47:40>(v2805)
  t260 = extract<39:32>(v2805)
  t261 = extract<31:24>(v2805)
  t262 = extract<23:16>(v2805)
  t263 = extract<15:8>(v2805)
  t264 = extract<63:56>(v2818)
  t265 = extract<55:48>(v2818)
  t266 = extract<47:40>(v2818)
  t267 = extract<39:32>(v2818)
  t268 = extract<31:24>(v2818)
  t269 = extract<23:16>(v2818)
  t270 = extract<15:8>(v2818)
  t271 = extract<63:56>(v2833)
  t272 = extract<55:48>(v2833)
  t273 = extract<47:40>(v2833)
  t274 = extract<39:32>(v2833)
  t275 = extract<31:24>(v2833)
  t276 = extract<23:16>(v2833)
  t277 = extract<15:8>(v2833)
  t278 = extract<63:56>(v2939)
  t279 = extract<55:48>(v2939)
  t280 = extract<47:40>(v2939)
  t281 = extract<39:32>(v2939)
  t282 = extract<31:24>(v2939)
  t283 = extract<23:16>(v2939)
  t284 = extract<15:8>(v2939)
  t285 = extract<63:56>(v2965)
  t286 = extract<55:48>(v2965)
  t287 = extract<47:40>(v2965)
  t288 = extract<39:32>(v2965)
  t289 = extract<31:24>(v2965)
  t290 = extract<23:16>(v2965)
  t291 = extract<15:8>(v2965)
  t292 = extract<63:56>(v2991)
  t293 = extract<55:48>(v2991)
  t294 = extract<47:40>(v2991)
  t295 = extract<39:32>(v2991)
  t296 = extract<31:24>(v2991)
  t297 = extract<23:16>(v2991)
  t298 = extract<15:8>(v2991)
  t299 = extract<63:56>(v3004)
  t300 = extract<55:48>(v3004)
  t301 = extract<47:40>(v3004)
  t302 = extract<39:32>(v3004)
  t303 = extract<31:24>(v3004)
  t304 = extract<23:16>(v3004)
  t305 = extract<15:8>(v3004)
  t306 = extract<63:56>(v3017)
  t307 = extract<55:48>(v3017)
  t308 = extract<47:40>(v3017)
  t309 = extract<39:32>(v3017)
  t310 = extract<31:24>(v3017)
  t311 = extract<23:16>(v3017)
  t312 = extract<15:8>(v3017)
  t313 = extract<63:56>(v3460)
  t314 = extract<55:48>(v3460)
  t315 = extract<47:40>(v3460)
  t316 = extract<39:32>(v3460)
  t317 = extract<31:24>(v3460)
  t318 = extract<23:16>(v3460)
  t319 = extract<15:8>(v3460)
  t320 = extract<63:56>(v3479)
  t321 = extract<55:48>(v3479)
  t322 = extract<47:40>(v3479)
  t323 = extract<39:32>(v3479)
  t324 = extract<31:24>(v3479)
  t325 = extract<23:16>(v3479)
  t326 = extract<15:8>(v3479)
  t327 = (v4501 - v4508)
  t328 = (0x1 & ((v4439 == 1) ? 0x1 : 0x0))
  t329 = zext<?>(v4522)
  t330 = (extract<31:0>(v4520) & v4523)
  t331 = extract<63:56>(v4527)
  t332 = extract<55:48>(v4527)
  t333 = extract<47:40>(v4527)
  t334 = extract<39:32>(v4527)
  t335 = extract<31:24>(v4526)
  t336 = extract<23:16>(v4526)
  t337 = extract<15:8>(v4526)
  t338 = extract<63:56>(v4633)
  t339 = extract<55:48>(v4633)
  t340 = extract<47:40>(v4633)
  t341 = extract<39:32>(v4633)
  t342 = extract<31:24>(v4633)
  t343 = extract<23:16>(v4633)
  t344 = extract<15:8>(v4633)
  t345 = extract<63:56>(v5598)
  t346 = extract<55:48>(v5598)
  t347 = extract<47:40>(v5598)
  t348 = extract<39:32>(v5598)
  t349 = extract<31:24>(v5598)
  t350 = extract<23:16>(v5598)
  t351 = extract<15:8>(v5598)
  t352 = (0x1f & extract<31:0>(v5657))
  t353 = extract<63:56>(v6070)
  t354 = extract<55:48>(v6070)
  t355 = extract<47:40>(v6070)
  t356 = extract<39:32>(v6070)
  t357 = extract<31:24>(v6070)
  t358 = extract<23:16>(v6070)
  t359 = extract<15:8>(v6070)
  t360 = extract<63:56>(v6586)
  t361 = extract<55:48>(v6586)
  t362 = extract<47:40>(v6586)
  t363 = extract<39:32>(v6586)
  t364 = extract<31:24>(v6586)
  t365 = extract<23:16>(v6586)
  t366 = extract<15:8>(v6586)
  t367 = extract<63:56>(v6599)
  t368 = extract<55:48>(v6599)
  t369 = extract<47:40>(v6599)
  t370 = extract<39:32>(v6599)
  t371 = extract<31:24>(v6599)
  t372 = extract<23:16>(v6599)
  t373 = extract<15:8>(v6599)
  t374 = extract<63:56>(v6109)
  t375 = extract<55:48>(v6109)
  t376 = extract<47:40>(v6109)
  t377 = extract<39:32>(v6109)
  t378 = extract<31:24>(v6109)
  t379 = extract<23:16>(v6109)
  t380 = extract<15:8>(v6109)
  t381 = extract<63:56>(v6187)
  t382 = extract<55:48>(v6187)
  t383 = extract<47:40>(v6187)
  t384 = extract<39:32>(v6187)
  t385 = extract<31:24>(v6187)
  t386 = extract<23:16>(v6187)
  t387 = extract<15:8>(v6187)
  t388 = extract<63:56>(v6243)
  t389 = extract<55:48>(v6243)
  t390 = extract<47:40>(v6243)
  t391 = extract<39:32>(v6243)
  t392 = extract<31:24>(v6243)
  t393 = extract<23:16>(v6243)
  t394 = extract<15:8>(v6243)
  t395 = extract<63:56>(v6333)
  t396 = extract<55:48>(v6333)
  t397 = extract<47:40>(v6333)
  t398 = extract<39:32>(v6333)
  t399 = extract<31:24>(v6333)
  t400 = extract<23:16>(v6333)
  t401 = extract<15:8>(v6333)
  t402 = extract<63:56>(v6455)
  t403 = extract<55:48>(v6455)
  t404 = extract<47:40>(v6455)
  t405 = extract<39:32>(v6455)
  t406 = extract<31:24>(v6455)
  t407 = extract<23:16>(v6455)
  t408 = extract<15:8>(v6455)
  t409 = extract<63:56>(v6787)
  t410 = extract<55:48>(v6787)
  t411 = extract<47:40>(v6787)
  t412 = extract<39:32>(v6787)
  t413 = extract<31:24>(v6787)
  t414 = extract<23:16>(v6787)
  t415 = extract<15:8>(v6787)
  t416 = extract<63:56>(v7191)
  t417 = extract<55:48>(v7191)
  t418 = extract<47:40>(v7191)
  t419 = extract<39:32>(v7191)
  t420 = extract<31:24>(v7191)
  t421 = extract<23:16>(v7191)
  t422 = extract<15:8>(v7191)
  t423 = extract<63:56>(v7167)
  t424 = extract<55:48>(v7167)
  t425 = extract<47:40>(v7167)
  t426 = extract<39:32>(v7167)
  t427 = extract<31:24>(v7167)
  t428 = extract<23:16>(v7167)
  t429 = extract<15:8>(v7167)
  t430 = extract<63:56>(v7175)
  t431 = extract<55:48>(v7175)
  t432 = extract<47:40>(v7175)
  t433 = extract<39:32>(v7175)
  t434 = extract<31:24>(v7175)
  t435 = extract<23:16>(v7175)
  t436 = extract<15:8>(v7175)
  t437 = extract<63:56>(v7207)
  t438 = extract<55:48>(v7207)
  t439 = extract<47:40>(v7207)
  t440 = extract<39:32>(v7207)
  t441 = extract<31:24>(v7207)
  t442 = extract<23:16>(v7207)
  t443 = extract<15:8>(v7207)
  t444 = extract<63:56>(v7197)
  t445 = extract<55:48>(v7197)
  t446 = extract<47:40>(v7197)
  t447 = extract<39:32>(v7197)
  t448 = extract<31:24>(v7197)
  t449 = extract<23:16>(v7197)
  t450 = extract<15:8>(v7197)
  t451 = extract<63:56>(v7205)
  t452 = extract<55:48>(v7205)
  t453 = extract<47:40>(v7205)
  t454 = extract<39:32>(v7205)
  t455 = extract<31:24>(v7205)
  t456 = extract<23:16>(v7205)
  t457 = extract<15:8>(v7205)
  t458 = (extract<31:0>(v7371) * 0xffff8f4c)
  t459 = (v7380 ^ 0x80f2)
  t460 = -(extract<15:0>(v7385))
  t461 = extract<31:0>((v7371 + (v7371 * 0x8)))
  t462 = -(v7418)
  t463 = extract<15:8>(v7461)
  t464 = extract<7:0>(v7461)
  t465 = extract<15:0>(v7461)
  t466 = extract<7:0>(v7503)
  t467 = (0x2 * extract<7:0>(v7503))
  t468 = (0x3 * extract<7:0>(v7503))
  t469 = (0x4 * extract<7:0>(v7503))
  t470 = (0x5 * extract<7:0>(v7503))
  t471 = (0x6 * extract<7:0>(v7503))
  t472 = (0x7 * extract<7:0>(v7503))
  t473 = (0x8 * extract<7:0>(v7503))
  t474 = (0x9 * extract<7:0>(v7503))
  t475 = (0xa * extract<7:0>(v7503))
  t476 = (0xb * extract<7:0>(v7503))
  t477 = (0xc * extract<7:0>(v7503))
  t478 = (0xd * extract<7:0>(v7503))
  t479 = (0xe * extract<7:0>(v7503))
  t480 = (0xf * extract<7:0>(v7503))
  t481 = (0x10 * extract<7:0>(v7503))
  t482 = (0x11 * extract<7:0>(v7503))
  t483 = (0x12 * extract<7:0>(v7503))
  t484 = (0x13 * extract<7:0>(v7503))
  t485 = (0x14 * extract<7:0>(v7503))
  t486 = (0x15 * extract<7:0>(v7503))
  t487 = (0x16 * extract<7:0>(v7503))
  t488 = (0x17 * extract<7:0>(v7503))
  t489 = (0x18 * extract<7:0>(v7503))
  t490 = (0x19 * extract<7:0>(v7503))
  t491 = (0x1a * extract<7:0>(v7503))
  t492 = (0x1b * extract<7:0>(v7503))
  t493 = (0x1c * extract<7:0>(v7503))
  t494 = (0x1d * extract<7:0>(v7503))
  t495 = (0x1e * extract<7:0>(v7503))
  t496 = (0x1f * extract<7:0>(v7503))
  t497 = (0x20 * extract<7:0>(v7503))
  t498 = (0x21 * extract<7:0>(v7503))
  t499 = (0x22 * extract<7:0>(v7503))
  t500 = (0x23 * extract<7:0>(v7503))
  t501 = (0x24 * extract<7:0>(v7503))
  t502 = (0x25 * extract<7:0>(v7503))
  t503 = (0x26 * extract<7:0>(v7503))
  t504 = (0x27 * extract<7:0>(v7503))
  t505 = (0x28 * extract<7:0>(v7503))
  t506 = (0x29 * extract<7:0>(v7503))
  t507 = (0x2a * extract<7:0>(v7503))
  t508 = (0x2b * extract<7:0>(v7503))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141af57e5: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14191d422: mov rbp, rsp
    rbp = v2770;

    // 0x14191d42c: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x14191d437: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x14191d440: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x14191d44e: mov rax, qword ptr [r12 + 0x88]
    rax = v2058;

    // 0x14191d45d: mov r8, qword ptr [r12 + 0xc0]
    r8 = v2390;

    // 0x14191d469: mov rsi, qword ptr [r12 + 0x198]
    rsi = v2731;

    // 0x14191d4ac: mov rdi, qword ptr [r12 + 0xa8]
    rdi = v2315;

    // 0x14191d4b4: imul rdx, r15
    rdx = v2909;

    // 0x14191d4be: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v2051;

    // 0x14191d4cd: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2406;

    // 0x14191d4d9: mov rdx, qword ptr [r12 + 0x120]
    rdx = v2057;

    // 0x14191d4f7: mov rcx, qword ptr [r12 + 0x150]
    rcx = v2403;

    // 0x14191d503: mov rcx, qword ptr [r12 + 0x158]
    rcx = v2059;

    // 0x14191d50f: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2049;

    // 0x14191d540: sub rdx, r13
    rdx = t1;

    // 0x14191d543: add rdx, rcx
    rdx = t2;

    // 0x14191d550: mov rbx, rax
    rbx = v3032;

    // 0x14191d553: xor rbx, r10
    rbx = v3061;

    // 0x14191d55a: mov rcx, rbx
    rcx = v3072;

    // 0x14191d561: mov r9, rbx
    r9 = v3072;

    // 0x14191d575: add r8, rdx
    r8 = t3;

    // 0x14191d589: mov rbx, rax
    rbx = v3032;

    // 0x14191d58c: xor rbx, r10
    rbx = v3122;

    // 0x14191d593: mov rcx, rbx
    rcx = v3133;

    // 0x14191d59a: mov rdx, rbx
    rdx = v3133;

    // 0x14191d5c5: mov rbx, rax
    rbx = v3032;

    // 0x14191d5c8: xor rbx, r9
    rbx = v3189;

    // 0x14191d5cf: mov rcx, rbx
    rcx = v3200;

    // 0x14191d5d6: mov r14, rbx
    r14 = v3200;

    // 0x14191d5f9: or rcx, r10
    rcx = v3182;

    // 0x14191d609: mov r10, rax
    r10 = v3032;

    // 0x14191d60c: xor r10, r9
    r10 = v3272;

    // 0x14191d613: mov rcx, r10
    rcx = v3283;

    // 0x14191d61a: mov r14, r10
    r14 = v3283;

    // 0x14191d645: mov r10, rcx
    r10 = v3344;

    // 0x14191d67c: imul rcx, r10
    rcx = v3380;

    // 0x14191d690: imul r8, r10
    r8 = v3103;

    // 0x14191d69e: sub r9, r8
    r9 = t4;

    // 0x14191d6a1: add r8, r13
    r8 = t5;

    // 0x14191d6a8: imul r9, r15
    r9 = v3452;

    // 0x14191d6b0: imul rdi, r15
    rdi = v3430;

    // 0x14191d6d3: mov r9, r8
    r9 = v3536;

    // 0x14191d6d6: mov r8, qword ptr [rbp - 0x48]
    r8 = v3004;

    // 0x14191d6da: sub r8, r13
    r8 = t6;

    // 0x14191d6dd: sub r8, rcx
    r8 = t7;

    // 0x14191d6e0: sub r8, rdi
    r8 = t8;

    // 0x14191d6e3: mov rbx, r8
    rbx = v3558;

    // 0x14191d6f0: mov rdi, rsi
    rdi = v2859;

    // 0x14191d703: mov r13, rdi
    r13 = v3570;

    // 0x14191d716: imul rdi, r15
    rdi = v3600;

    // 0x14191d71a: mov rsi, qword ptr [rbp - 0x40]
    rsi = v2952;

    // 0x14191d71e: mov r8, qword ptr [rbp - 0x80]
    r8 = v2846;

    // 0x14191d756: add rsi, r10
    rsi = v3668;

    // 0x14191d767: mov rdi, r11
    rdi = v2831;

    // 0x14191d771: mov rcx, rdi
    rcx = v3721;

    // 0x14191d778: mov r8, rdi
    r8 = v3721;

    // 0x14191d78f: mov r14, r11
    r14 = v2831;

    // 0x14191d799: mov rcx, r14
    rcx = v3768;

    // 0x14191d7a0: mov rdi, r14
    rdi = v3768;

    // 0x14191d7bf: mov r10, r11
    r10 = v2831;

    // 0x14191d7c9: mov rcx, r10
    rcx = v3823;

    // 0x14191d7d7: mov r12, r10
    r12 = v3823;

    // 0x14191d802: mov r10, r11
    r10 = v2831;

    // 0x14191d80c: mov rcx, r10
    rcx = v3901;

    // 0x14191d813: mov r12, r10
    r12 = v3901;

    // 0x14191d86a: mov r8, r11
    r8 = v2831;

    // 0x14191d874: mov rcx, r8
    rcx = v4027;

    // 0x14191d87b: mov r12, r8
    r12 = v4027;

    // 0x14191d8a7: mov r9, rcx
    r9 = v4088;

    // 0x14191d8b8: xor rax, rdi
    rax = v4108;

    // 0x14191d8bf: mov rcx, rax
    rcx = v4117;

    // 0x14191d8c6: mov r8, rax
    r8 = v4117;

    // 0x14191d8de: sub r8, rsi
    r8 = v4157;

    // 0x14191d8ee: imul r9, qword ptr [rbp - 0x28]
    r9 = v4178;

    // 0x14191d8fd: mov rax, qword ptr [rbp - 0x48]
    rax = v3004;

    // 0x14191d901: mov r8, rax
    r8 = v4192;

    // 0x14191d904: xor r8, rdi
    r8 = t9;

    // 0x14191d907: imul r8, rdi
    r8 = t10;

    // 0x14191d90b: mov rcx, r8
    rcx = v4203;

    // 0x14191d90e: shr rcx, 0x3c
    rcx = t11;

    // 0x14191d912: mov rdx, r8
    rdx = v4203;

    // 0x14191d915: shr rdx, 0x20
    rdx = t12;

    // 0x14191d919: shr rdx, cl
    rdx = t13;

    // 0x14191d91c: add r9, rsi
    r9 = v4186;

    // 0x14191d91f: xor rdx, r8
    rdx = t14;

    // 0x14191d922: imul rdx, rdi
    rdx = t15;

    // 0x14191d930: mov rdi, rax
    rdi = v4192;

    // 0x14191d933: mov r12, rax
    r12 = v4192;

    // 0x14191d936: xor rdi, rsi
    rdi = t16;

    // 0x14191d939: imul rdi, rsi
    rdi = t17;

    // 0x14191d93d: mov rcx, rdi
    rcx = v4264;

    // 0x14191d940: shr rcx, 0x3c
    rcx = t18;

    // 0x14191d944: mov r8, rdi
    r8 = v4264;

    // 0x14191d947: shr r8, 0x20
    r8 = t19;

    // 0x14191d94b: shr r8, cl
    r8 = t20;

    // 0x14191d94e: xor r8, rdi
    r8 = t21;

    // 0x14191d951: imul r8, rsi
    r8 = t22;

    // 0x14191d955: xor r8, rdx
    r8 = t23;

    // 0x14191d962: xor rsi, r8
    rsi = t24;

    // 0x14191d96f: mov r8, rax
    r8 = v4192;

    // 0x14191d972: xor r8, rdi
    r8 = t25;

    // 0x14191d975: imul r8, rdi
    r8 = t26;

    // 0x14191d979: mov rcx, r8
    rcx = v4331;

    // 0x14191d97c: shr rcx, 0x3c
    rcx = t27;

    // 0x14191d980: mov r10, r8
    r10 = v4331;

    // 0x14191d983: shr r10, 0x20
    r10 = t28;

    // 0x14191d987: shr r10, cl
    r10 = t29;

    // 0x14191d98a: xor r10, r8
    r10 = t30;

    // 0x14191d98d: imul r10, rdi
    r10 = t31;

    // 0x14191d991: xor r10, rdx
    r10 = t32;

    // 0x14191d99e: xor rcx, r10
    rcx = t33;

    // 0x14191d9bf: imul rdi, rax
    rdi = v4420;

    // 0x14191d9c3: mov rbx, rdi
    rbx = v4428;

    // 0x14191d9c6: or rcx, rsi
    rcx = t34;

    // 0x14191d9c9: sete sil
    rsi = t35;

    // 0x14191d9d7: mov r8, r12
    r8 = v4255;

    // 0x14191d9da: xor r8, rdi
    r8 = t36;

    // 0x14191d9dd: imul r8, rdi
    r8 = t37;

    // 0x14191d9e1: mov rcx, r8
    rcx = v4454;

    // 0x14191d9e4: shr rcx, 0x3c
    rcx = t38;

    // 0x14191d9e8: mov r10, r8
    r10 = v4454;

    // 0x14191d9eb: shr r10, 0x20
    r10 = t39;

    // 0x14191d9ef: shr r10, cl
    r10 = t40;

    // 0x14191d9f2: xor r10, r8
    r10 = t41;

    // 0x14191d9f5: imul r10, rdi
    r10 = t42;

    // 0x14191d9f9: and r15b, sil
    r15 = t43;

    // 0x14191d9fc: xor r10, rdx
    r10 = t44;

    // 0x14191da11: sete al
    rax = t45;

    // 0x14191da14: movzx ecx, r15b
    rcx = t46;

    // 0x14191da18: and eax, ecx
    rax = t47;

    // 0x14191da28: mov rdi, r12
    rdi = v4255;

    // 0x14191da2b: xor rdi, rsi
    rdi = t48;

    // 0x14191da2e: imul rdi, rsi
    rdi = t49;

    // 0x14191da32: mov rcx, rdi
    rcx = v4556;

    // 0x14191da35: shr rcx, 0x3c
    rcx = t50;

    // 0x14191da39: mov r8, rdi
    r8 = v4556;

    // 0x14191da3c: shr r8, 0x20
    r8 = t51;

    // 0x14191da40: shr r8, cl
    r8 = t52;

    // 0x14191da43: xor r8, rdi
    r8 = t53;

    // 0x14191da46: imul r8, rsi
    r8 = t54;

    // 0x14191da4a: xor r8, rdx
    r8 = t55;

    // 0x14191da4d: sub r8, r9
    r8 = t56;

    // 0x14191da50: sub r8, rbx
    r8 = t57;

    // 0x14191da5d: add rdi, r8
    rdi = t58;

    // 0x14191da60: imul rdi, rax
    rdi = t59;

    // 0x14191da64: lea rax, [rbx + rdi]
    rax = t60;

    // 0x14191da6f: mov rsi, rbx
    rsi = v4432;

    // 0x14191da83: sub r14, rax
    r14 = t61;

    // 0x14191da86: sub r14, r9
    r14 = t62;

    // 0x14191da93: mov r12, r11
    r12 = v2831;

    // 0x14191da9d: mov rcx, r12
    rcx = v4688;

    // 0x14191daa4: mov r15, r12
    r15 = v4688;

    // 0x14191dab8: mov rdx, r11
    rdx = v2831;

    // 0x14191dac2: mov rcx, rdx
    rcx = v4728;

    // 0x14191dac9: mov rax, rdx
    rax = v4728;

    // 0x14191dafb: mov r8, r11
    r8 = v2831;

    // 0x14191db05: mov rcx, r8
    rcx = v4806;

    // 0x14191db0c: mov r12, r8
    r12 = v4806;

    // 0x14191db37: mov r8, r11
    r8 = v2831;

    // 0x14191db41: mov rcx, r8
    rcx = v4873;

    // 0x14191db48: mov r12, r8
    r12 = v4873;

    // 0x14191db6f: mov rbx, qword ptr [rbp - 0xa8]
    rbx = v3538;

    // 0x14191db9e: mov rcx, r11
    rcx = v4989;

    // 0x14191dba5: mov r8, r11
    r8 = v4989;

    // 0x14191dbbf: sub r8, rdi
    r8 = t63;

    // 0x14191dbc2: sub r8, r14
    r8 = v5052;

    // 0x14191dbcf: add rsi, r8
    rsi = t64;

    // 0x14191dbdc: mov rdx, qword ptr [rbp - 0x40]
    rdx = v2952;

    // 0x14191dbe0: mov rax, rdx
    rax = v5080;

    // 0x14191dbe3: xor rax, r15
    rax = v5078;

    // 0x14191dbea: mov rcx, rax
    rcx = v5091;

    // 0x14191dbf1: mov r10, rax
    r10 = v5091;

    // 0x14191dc08: mov r11, rdx
    r11 = v5080;

    // 0x14191dc0b: xor r11, rax
    r11 = v5127;

    // 0x14191dc12: mov rcx, r11
    rcx = v5138;

    // 0x14191dc19: mov r8, r11
    r8 = v5138;

    // 0x14191dc3b: mov r11, rdx
    r11 = v5080;

    // 0x14191dc3e: xor r11, rax
    r11 = v5189;

    // 0x14191dc45: mov rcx, r11
    rcx = v5200;

    // 0x14191dc4c: mov r15, r11
    r15 = v5200;

    // 0x14191dc7a: mov r15, rbx
    r15 = v4938;

    // 0x14191dc88: or rax, rcx
    rax = v5231;

    // 0x14191dc8b: mov rax, qword ptr [rbp - 0x10]
    rax = v3460;

    // 0x14191dc8f: mov rcx, qword ptr [rbp - 8]
    rcx = v3479;

    // 0x14191dca8: mov r11, rdx
    r11 = v5080;

    // 0x14191dcab: xor r11, r10
    r11 = v5315;

    // 0x14191dcb2: mov rcx, r11
    rcx = v5326;

    // 0x14191dcb9: mov r12, r11
    r12 = v5326;

    // 0x14191dcc3: mov rcx, qword ptr [rbp - 0x18]
    rcx = v3500;

    // 0x14191dcc7: mov r13, qword ptr [rbp - 0x30]
    r13 = v3691;

    // 0x14191dccb: mov rbx, qword ptr [rbp - 0xb0]
    rbx = v3957;

    // 0x14191dcfd: mov rbx, rcx
    rbx = v5413;

    // 0x14191dd0e: xor rdx, rax
    rdx = v5433;

    // 0x14191dd15: mov rcx, rdx
    rcx = v5442;

    // 0x14191dd1c: mov r11, rdx
    r11 = v5442;

    // 0x14191dd23: shr r11, cl
    r11 = v5457;

    // 0x14191dd34: mov rax, r11
    rax = v5482;

    // 0x14191dd41: sub rax, rdi
    rax = t65;

    // 0x14191dd44: sub rax, r14
    rax = v5518;

    // 0x14191dd47: sub rax, rsi
    rax = v5526;

    // 0x14191dd54: add rcx, rax
    rcx = t66;

    // 0x14191dd5e: add r9, qword ptr [rbp - 0xa0]
    r9 = t67;

    // 0x14191dd65: add r9, r14
    r9 = v5560;

    // 0x14191dd68: add r9, rsi
    r9 = v5568;

    // 0x14191dd75: add rax, r9
    rax = t68;

    // 0x14191dd7c: add rax, rcx
    rax = v5586;

    // 0x14191dd8d: mov r9, qword ptr [rbp - 0x98]
    r9 = v3588;

    // 0x14191ddae: add rax, qword ptr [rbp - 0xb8]
    rax = t69;

    // 0x14191ddc2: add rax, rdx
    rax = t70;

    // 0x14191ddcf: mov rdi, qword ptr [rbp - 0x38]
    rdi = v2805;

    // 0x14191ddd3: mov rsi, rdi
    rsi = v5667;

    // 0x14191ddd6: imul rsi, r12
    rsi = t71;

    // 0x14191ddda: add rcx, rsi
    rcx = t72;

    // 0x14191ddec: and edx, eax
    rdx = t73;

    // 0x14191ddee: add rdx, rsi
    rdx = t74;

    // 0x14191ddfb: imul rsi, rdi
    rsi = t75;

    // 0x14191de02: imul r12, rdi
    r12 = t76;

    // 0x14191de06: mov rdi, qword ptr [rbp - 0x28]
    rdi = v3351;

    // 0x14191de0a: imul rcx, rdi
    rcx = v5675;

    // 0x14191de0e: add rsi, rcx
    rsi = t77;

    // 0x14191de11: sub rdx, rcx
    rdx = t78;

    // 0x14191de14: sub r12, rcx
    r12 = t79;

    // 0x14191de17: mov r13, qword ptr [rbp - 0x50]
    r13 = v4400;

    // 0x14191de1b: imul rdx, r13
    rdx = v5747;

    // 0x14191de1f: add rsi, rdx
    rsi = t80;

    // 0x14191de22: sub r12, rdx
    r12 = t81;

    // 0x14191de32: mov r10, qword ptr [rbp - 0x20]
    r10 = v2818;

    // 0x14191de36: sub rcx, r10
    rcx = t82;

    // 0x14191de43: add rdx, rcx
    rdx = t83;

    // 0x14191de60: imul rdx, rdi
    rdx = v5806;

    // 0x14191de64: mov r8, qword ptr [rbp - 0x78]
    r8 = v2991;

    // 0x14191de68: xor r14, r8
    r14 = t84;

    // 0x14191de6b: sub r14, r10
    r14 = t85;

    // 0x14191de6e: sub r14, rdx
    r14 = t86;

    // 0x14191de71: imul r14, r13
    r14 = v5854;

    // 0x14191de75: add r14, rdx
    r14 = t87;

    // 0x14191de82: mov rcx, r9
    rcx = v5619;

    // 0x14191de96: mov r15, qword ptr [rbp - 0xd0]
    r15 = v2939;

    // 0x14191de9d: mov r9, r15
    r9 = v5898;

    // 0x14191dea0: imul r9, rdi
    r9 = t88;

    // 0x14191deb4: mov r10, r8
    r10 = v5837;

    // 0x14191deb7: imul r10, r11
    r10 = t89;

    // 0x14191debb: add r10, rax
    r10 = t90;

    // 0x14191debe: mov r8, rax
    r8 = v5657;

    // 0x14191dec1: shr r8, cl
    r8 = t91;

    // 0x14191dec4: add r8, r9
    r8 = t92;

    // 0x14191dec7: mov rcx, qword ptr [rbp - 0x68]
    rcx = v4527;

    // 0x14191decb: or rcx, qword ptr [rbp - 0x60]
    rcx = v5954;

    // 0x14191decf: mov rbx, qword ptr [rbp - 0x58]
    rbx = v4947;

    // 0x14191ded3: mov rax, rbx
    rax = v5963;

    // 0x14191ded6: mov rdx, r13
    rdx = v5763;

    // 0x14191ded9: or rax, r13
    rax = v5763;

    // 0x14191dedc: or rax, rcx
    rax = t93;

    // 0x14191dedf: mov r13, rcx
    r13 = v5956;

    // 0x14191dee2: or r13, rbx
    r13 = v5983;

    // 0x14191deef: mov rcx, qword ptr [rbp - 0x20]
    rcx = v2818;

    // 0x14191def3: imul rbx, rcx
    rbx = t94;

    // 0x14191def7: add rcx, r14
    rcx = t95;

    // 0x14191defa: sub rbx, r14
    rbx = t96;

    // 0x14191defd: neg r14
    r14 = t97;

    // 0x14191df00: imul r14, r13
    r14 = t98;

    // 0x14191df04: imul r8, rdx
    r8 = v5946;

    // 0x14191df0b: mov rdx, r15
    rdx = v5898;

    // 0x14191df0e: imul rdi, r15
    rdi = t99;

    // 0x14191df12: sub rdi, r8
    rdi = t100;

    // 0x14191df15: imul rdi, r13
    rdi = t101;

    // 0x14191df19: mov r15, qword ptr [rbp - 8]
    r15 = v5413;

    // 0x14191df1d: or r13, r15
    r13 = v5985;

    // 0x14191df20: imul r12, r13
    r12 = t102;

    // 0x14191df24: add r12, rsi
    r12 = t103;

    // 0x14191df2b: add rcx, r14
    rcx = t104;

    // 0x14191df2e: sub rbx, r14
    rbx = t105;

    // 0x14191df35: add rbx, rcx
    rbx = v6089;

    // 0x14191df42: mov r9, qword ptr [rbp - 0xd8]
    r9 = v2833;

    // 0x14191df49: imul rcx, r9
    rcx = t106;

    // 0x14191df57: mov r14, r9
    r14 = v6119;

    // 0x14191df5a: imul r14, rsi
    r14 = t107;

    // 0x14191df61: imul rsi, r9
    rsi = t108;

    // 0x14191df65: add r14, qword ptr [rbp - 0x10]
    r14 = v6129;

    // 0x14191df69: mov r9, qword ptr [rbp - 0x28]
    r9 = v3351;

    // 0x14191df6d: imul r14, r9
    r14 = v6144;

    // 0x14191df71: add rcx, r14
    rcx = t109;

    // 0x14191df74: sub rsi, r14
    rsi = t110;

    // 0x14191df77: mov r14, rax
    r14 = v5976;

    // 0x14191df7a: or r14, r15
    r14 = v6174;

    // 0x14191df7d: imul rsi, r14
    rsi = t111;

    // 0x14191df81: add rsi, rcx
    rsi = t112;

    // 0x14191df8e: imul rcx, rdx
    rcx = t113;

    // 0x14191df9c: imul r14, rdx
    r14 = t114;

    // 0x14191dfa0: add rcx, r8
    rcx = t115;

    // 0x14191dfa3: sub r14, r8
    r14 = t116;

    // 0x14191dfa6: add rcx, rdi
    rcx = t117;

    // 0x14191dfa9: sub r14, rdi
    r14 = t118;

    // 0x14191dfb0: add r14, rcx
    r14 = v6223;

    // 0x14191dfbd: mov r8, qword ptr [rbp - 0x40]
    r8 = v2952;

    // 0x14191dfcf: mov r12, qword ptr [rbp - 0x38]
    r12 = v5878;

    // 0x14191dfd6: lea rdi, [rdx + r8]
    rdi = v6263;

    // 0x14191dfda: mov r8, qword ptr [rbp - 0x70]
    r8 = v4088;

    // 0x14191dfde: or rax, r8
    rax = v5976;

    // 0x14191dfe1: or rax, r9
    rax = t119;

    // 0x14191dfe4: imul rax, rdi
    rax = t120;

    // 0x14191dfe8: add rcx, rdx
    rcx = v6263;

    // 0x14191dfeb: sub rcx, rax
    rcx = t121;

    // 0x14191dfee: add rax, r12
    rax = t122;

    // 0x14191dffb: add r12, rax
    r12 = t123;

    // 0x14191dffe: mov rdx, r15
    rdx = v6057;

    // 0x14191e005: add r12, rcx
    r12 = v6319;

    // 0x14191e012: mov rax, qword ptr [rbp - 0xe0]
    rax = v2978;

    // 0x14191e021: add r15, rax
    r15 = v6343;

    // 0x14191e02e: mov rdx, qword ptr [rbp - 0x78]
    rdx = v2991;

    // 0x14191e032: imul rax, rdx
    rax = t124;

    // 0x14191e036: or r9, r8
    r9 = v6152;

    // 0x14191e039: imul r9, rdx
    r9 = v6363;

    // 0x14191e03d: mov r8, rdx
    r8 = v6363;

    // 0x14191e04a: imul rdx, r9
    rdx = t125;

    // 0x14191e04e: add rdx, rax
    rdx = t126;

    // 0x14191e05b: imul rax, r9
    rax = t127;

    // 0x14191e062: imul r11, r8
    r11 = t128;

    // 0x14191e066: add r10, rax
    r10 = t129;

    // 0x14191e069: add r11, rax
    r11 = t130;

    // 0x14191e06c: mov r9, qword ptr [rbp - 0x50]
    r9 = v4400;

    // 0x14191e070: imul r10, r9
    r10 = v6413;

    // 0x14191e074: add rdx, r10
    rdx = t131;

    // 0x14191e077: sub r11, r10
    r11 = t132;

    // 0x14191e07a: imul r11, r13
    r11 = t133;

    // 0x14191e07e: add r11, rdx
    r11 = t134;

    // 0x14191e08b: mov rcx, qword ptr [rbp - 0x10]
    rcx = v5300;

    // 0x14191e08f: mov rax, rcx
    rax = v6465;

    // 0x14191e095: add rax, rax
    rax = v6469;

    // 0x14191e098: add rdx, rcx
    rdx = v6463;

    // 0x14191e09b: mov rdi, rdx
    rdi = v6484;

    // 0x14191e09e: sub rdx, rax
    rdx = v6484;

    // 0x14191e0ab: mov r8, rcx
    r8 = v6465;

    // 0x14191e0b7: mov rax, rcx
    rax = v6465;

    // 0x14191e0c8: mov r10, rcx
    r10 = v6543;

    // 0x14191e0d9: mov rdi, qword ptr [rbp - 0xc0]
    rdi = v2673;

    // 0x14191e0e0: mov r8, qword ptr [rbp - 0x18]
    r8 = v5598;

    // 0x14191e0e7: mov r8, qword ptr [rbp - 0x20]
    r8 = v6070;

    // 0x14191e116: mov r12, rdi
    r12 = v6584;

    // 0x14191e127: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v3017;

    // 0x14191e12e: sub rdx, rcx
    rdx = t135;

    // 0x14191e131: add rdx, rax
    rdx = t136;

    // 0x14191e134: mov rdi, qword ptr [rbp - 0x28]
    rdi = v3351;

    // 0x14191e138: imul rdx, rdi
    rdx = v6721;

    // 0x14191e13c: mov rax, qword ptr [rbp - 0x48]
    rax = v3004;

    // 0x14191e140: sub rax, rcx
    rax = t137;

    // 0x14191e143: sub rax, rdx
    rax = t138;

    // 0x14191e146: imul rax, r9
    rax = v6745;

    // 0x14191e14a: mov r15, r9
    r15 = v6429;

    // 0x14191e14d: add rax, rdx
    rax = t139;

    // 0x14191e150: add rcx, rax
    rcx = t140;

    // 0x14191e153: neg rax
    rax = t141;

    // 0x14191e156: imul rax, r13
    rax = t142;

    // 0x14191e15a: add rax, rcx
    rax = t143;

    // 0x14191e176: mov r8, qword ptr [rbp - 0x70]
    r8 = v4088;

    // 0x14191e188: sub rcx, rax
    rcx = v6822;

    // 0x14191e18b: mov r9, qword ptr [rbp - 0x58]
    r9 = v4947;

    // 0x14191e193: mov rdx, qword ptr [rbp - 0x30]
    rdx = v5482;

    // 0x14191e197: sub rdx, rax
    rdx = v6838;

    // 0x14191e19a: sub rdx, rcx
    rdx = v6840;

    // 0x14191e19d: mov rsi, rdx
    rsi = v6848;

    // 0x14191e1ad: add rax, qword ptr [rbp - 0x88]
    rax = v2792;

    // 0x14191e1b4: add rax, rcx
    rax = v6868;

    // 0x14191e1c4: mov r11, qword ptr [rbp - 8]
    r11 = v5413;

    // 0x14191e1cc: add rcx, rdx
    rcx = v6886;

    // 0x14191e1fd: add rcx, rdx
    rcx = v6931;

    // 0x14191e200: imul rcx, rdi
    rcx = v6933;

    // 0x14191e214: imul rsi, r15
    rsi = v6955;

    // 0x14191e228: imul rdi, qword ptr [rbp - 0x68]
    rdi = t144;

    // 0x14191e22d: sub rdx, rdi
    rdx = t145;

    // 0x14191e23a: add r8, rdx
    r8 = t146;

    // 0x14191e241: sub rdx, r8
    rdx = v6989;

    // 0x14191e24e: add r9, rdx
    r9 = t147;

    // 0x14191e256: sub rdx, r9
    rdx = v7011;

    // 0x14191e263: add r10, rdx
    r10 = t148;

    // 0x14191e26a: add rax, qword ptr [rbp - 0x80]
    rax = v2846;

    // 0x14191e274: add rax, rdi
    rax = t149;

    // 0x14191e277: add rax, r8
    rax = v7079;

    // 0x14191e27a: add rax, r9
    rax = v7087;

    // 0x14191e27d: add rax, r10
    rax = v7095;

    // 0x14191e28a: add rcx, rax
    rcx = t150;

    // 0x14191e28d: add rcx, qword ptr [rbp - 0x18]
    rcx = t151;

    // 0x14191e298: pop rbp
    rbp = v2057;

    // 0x1404144d2: mov rsp, r12
    rsp = v6678;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6599;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6109;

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
    rsi = v6187;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v6243;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v6333;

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
    r10 = v6353;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v6455;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v6787;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140067916: mov rdi, r8
    rdi = v7161;

    // 0x140067919: mov rsi, rcx
    rsi = v7155;

    // 0x140067926: imul r8, rax
    r8 = t152;

    // 0x14006792a: mov r15, r8
    r15 = v7331;

    // 0x14006792d: shr r15, 0x20
    r15 = t153;

    // 0x140067931: mov rcx, r8
    rcx = v7331;

    // 0x140067934: shr rcx, 0x3c
    rcx = t154;

    // 0x140067938: shr r15, cl
    r15 = t155;

    // 0x14006793b: xor r15, r8
    r15 = t156;

    // 0x14006793e: imul r15, rax
    r15 = t157;

    // 0x140067942: xor r15, rdi
    r15 = t158;

    // 0x140067948: imul ecx, r15d, 0xffff8f4c
    rcx = t159;

    // 0x14006794f: xor ecx, 0x80f2
    rcx = t160;

    // 0x14006796c: mov rbx, rdx
    rbx = v7211;

    // 0x14006796f: shl r9, 5
    r9 = t161;

    // 0x140067973: or rsi, r9
    rsi = t162;

    // 0x140067976: lea ecx, [r15 + r15*8]
    rcx = t163;

    // 0x14006797a: neg ecx
    rcx = t164;

    // 0x14006797c: xor cl, 0x26
    rcx = t165;

    // 0x14006798e: imul rcx, r15
    rcx = t166;

    // 0x14006799c: xor rdx, rcx
    rdx = t167;

    // 0x14006799f: add rdx, rax
    rdx = v7454;

    // 0x1400679b3: imul rax, r15
    rax = t168;

    // 0x1400679c1: xor rcx, rdi
    rcx = t169;

    // 0x1400679c4: xor rcx, rax
    rcx = t170;

    // 0x1400679d1: imul rax, r15
    rax = t171;

    // 0x1400679dc: sub r8, rax
    r8 = t172;

    // 0x1400679df: call r8
    rsp = 0x7fff001fef88;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t173;
    *(uint8_t*)0x7fff001fee4e = t174;
    *(uint8_t*)0x7fff001fee4d = t175;
    *(uint8_t*)0x7fff001fee4c = t176;
    *(uint8_t*)0x7fff001fee4b = t177;
    *(uint8_t*)0x7fff001fee4a = t178;
    *(uint8_t*)0x7fff001fee49 = t179;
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
    *(uint8_t*)0x7fff001fee77 = t180;
    *(uint8_t*)0x7fff001fee76 = t181;
    *(uint8_t*)0x7fff001fee75 = t182;
    *(uint8_t*)0x7fff001fee74 = t183;
    *(uint8_t*)0x7fff001fee73 = t184;
    *(uint8_t*)0x7fff001fee72 = t185;
    *(uint8_t*)0x7fff001fee71 = t186;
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
    *(uint8_t*)0x7fff001fee97 = t187;
    *(uint8_t*)0x7fff001fee96 = t188;
    *(uint8_t*)0x7fff001fee95 = t189;
    *(uint8_t*)0x7fff001fee94 = t190;
    *(uint8_t*)0x7fff001fee93 = t191;
    *(uint8_t*)0x7fff001fee92 = t192;
    *(uint8_t*)0x7fff001fee91 = t193;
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
    *(uint8_t*)0x7fff001feecf = t194;
    *(uint8_t*)0x7fff001feece = t195;
    *(uint8_t*)0x7fff001feecd = t196;
    *(uint8_t*)0x7fff001feecc = t197;
    *(uint8_t*)0x7fff001feecb = t198;
    *(uint8_t*)0x7fff001feeca = t199;
    *(uint8_t*)0x7fff001feec9 = t200;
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
    *(uint8_t*)0x7fff001fee27 = t201;
    *(uint8_t*)0x7fff001fee26 = t202;
    *(uint8_t*)0x7fff001fee25 = t203;
    *(uint8_t*)0x7fff001fee24 = t204;
    *(uint8_t*)0x7fff001fee23 = t205;
    *(uint8_t*)0x7fff001fee22 = t206;
    *(uint8_t*)0x7fff001fee21 = t207;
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
    *(uint8_t*)0x7fff001fef2f = t208;
    *(uint8_t*)0x7fff001fef2e = t209;
    *(uint8_t*)0x7fff001fef2d = t210;
    *(uint8_t*)0x7fff001fef2c = t211;
    *(uint8_t*)0x7fff001fef2b = t212;
    *(uint8_t*)0x7fff001fef2a = t213;
    *(uint8_t*)0x7fff001fef29 = t214;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t215;
    *(uint8_t*)0x7fff001fef3e = t216;
    *(uint8_t*)0x7fff001fef3d = t217;
    *(uint8_t*)0x7fff001fef3c = t218;
    *(uint8_t*)0x7fff001fef3b = t219;
    *(uint8_t*)0x7fff001fef3a = t220;
    *(uint8_t*)0x7fff001fef39 = t221;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t222;
    *(uint8_t*)0x7fff001fef46 = t223;
    *(uint8_t*)0x7fff001fef45 = t224;
    *(uint8_t*)0x7fff001fef44 = t225;
    *(uint8_t*)0x7fff001fef43 = t226;
    *(uint8_t*)0x7fff001fef42 = t227;
    *(uint8_t*)0x7fff001fef41 = t228;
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
    *(uint8_t*)0x7fff001fef67 = t229;
    *(uint8_t*)0x7fff001fef66 = t230;
    *(uint8_t*)0x7fff001fef65 = t231;
    *(uint8_t*)0x7fff001fef64 = t232;
    *(uint8_t*)0x7fff001fef63 = t233;
    *(uint8_t*)0x7fff001fef62 = t234;
    *(uint8_t*)0x7fff001fef61 = t235;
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
    *(uint8_t*)0x7fff001fef87 = 0x0;
    *(uint8_t*)0x7fff001fef86 = 0x0;
    *(uint8_t*)0x7fff001fef85 = 0x0;
    *(uint8_t*)0x7fff001fef84 = 0x0;
    *(uint8_t*)0x7fff001fef83 = 0x0;
    *(uint8_t*)0x7fff001fef82 = 0x0;
    *(uint8_t*)0x7fff001fef81 = 0x0;
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t236;
    *(uint8_t*)0x7fff001fef96 = t237;
    *(uint8_t*)0x7fff001fef95 = t238;
    *(uint8_t*)0x7fff001fef94 = t239;
    *(uint8_t*)0x7fff001fef93 = t240;
    *(uint8_t*)0x7fff001fef92 = t241;
    *(uint8_t*)0x7fff001fef91 = t242;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t243;
    *(uint8_t*)0x7fff001fef9e = t244;
    *(uint8_t*)0x7fff001fef9d = t245;
    *(uint8_t*)0x7fff001fef9c = t246;
    *(uint8_t*)0x7fff001fef9b = t247;
    *(uint8_t*)0x7fff001fef9a = t248;
    *(uint8_t*)0x7fff001fef99 = t249;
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
    *(uint8_t*)0x7fff001fefb7 = t250;
    *(uint8_t*)0x7fff001fefb6 = t251;
    *(uint8_t*)0x7fff001fefb5 = t252;
    *(uint8_t*)0x7fff001fefb4 = t253;
    *(uint8_t*)0x7fff001fefb3 = t254;
    *(uint8_t*)0x7fff001fefb2 = t255;
    *(uint8_t*)0x7fff001fefb1 = t256;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14038d15a: movups xmmword ptr [rsp + 0x180], xmm1
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x0;
    *(uint8_t*)0x7fff001fefbb = 0x0;
    *(uint8_t*)0x7fff001fefba = 0x0;
    *(uint8_t*)0x7fff001fefb9 = 0x0;
    *(uint128_t*)0x7fff001fefb8 = 0x0;

    // 0x14038d162: movups xmmword ptr [rsp + 0x190], xmm13
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x14040b4aa: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141af57f6: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141af5807: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x14191d421: push rbp
    *(uint8_t*)0x7fff001fee37 = t229;
    *(uint8_t*)0x7fff001fee36 = t230;
    *(uint8_t*)0x7fff001fee35 = t231;
    *(uint8_t*)0x7fff001fee34 = t232;
    *(uint8_t*)0x7fff001fee33 = t233;
    *(uint8_t*)0x7fff001fee32 = t234;
    *(uint8_t*)0x7fff001fee31 = t235;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14191d430: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0xb3;
    *(uint8_t*)0x7fff001fedae = 0xd;
    *(uint8_t*)0x7fff001fedad = 0x8;
    *(uint8_t*)0x7fff001fedac = 0x5c;
    *(uint8_t*)0x7fff001fedab = 0x3d;
    *(uint8_t*)0x7fff001fedaa = 0x1;
    *(uint8_t*)0x7fff001feda9 = 0xa;
    *(uint64_t*)0x7fff001feda8 = v2792;

    // 0x14191d43c: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t257;
    *(uint8_t*)0x7fff001fedfe = t258;
    *(uint8_t*)0x7fff001fedfd = t259;
    *(uint8_t*)0x7fff001fedfc = t260;
    *(uint8_t*)0x7fff001fedfb = t261;
    *(uint8_t*)0x7fff001fedfa = t262;
    *(uint8_t*)0x7fff001fedf9 = t263;
    *(uint64_t*)0x7fff001fedf8 = v2805;

    // 0x14191d445: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t264;
    *(uint8_t*)0x7fff001fee16 = t265;
    *(uint8_t*)0x7fff001fee15 = t266;
    *(uint8_t*)0x7fff001fee14 = t267;
    *(uint8_t*)0x7fff001fee13 = t268;
    *(uint8_t*)0x7fff001fee12 = t269;
    *(uint8_t*)0x7fff001fee11 = t270;
    *(uint64_t*)0x7fff001fee10 = v2818;

    // 0x14191d456: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = t271;
    *(uint8_t*)0x7fff001fed5e = t272;
    *(uint8_t*)0x7fff001fed5d = t273;
    *(uint8_t*)0x7fff001fed5c = t274;
    *(uint8_t*)0x7fff001fed5b = t275;
    *(uint8_t*)0x7fff001fed5a = t276;
    *(uint8_t*)0x7fff001fed59 = t277;
    *(uint64_t*)0x7fff001fed58 = v2833;

    // 0x14191d465: mov qword ptr [rbp - 0x80], r8
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x1;
    *(uint8_t*)0x7fff001fedb3 = 0x40;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x3d;
    *(uint64_t*)0x7fff001fedb0 = v2846;

    // 0x14191d48b: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0x7b7a0a45ad9106e0;

    // 0x14191d4c6: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = t278;
    *(uint8_t*)0x7fff001fed66 = t279;
    *(uint8_t*)0x7fff001fed65 = t280;
    *(uint8_t*)0x7fff001fed64 = t281;
    *(uint8_t*)0x7fff001fed63 = t282;
    *(uint8_t*)0x7fff001fed62 = t283;
    *(uint8_t*)0x7fff001fed61 = t284;
    *(uint64_t*)0x7fff001fed60 = v2939;

    // 0x14191d4d5: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v2952;

    // 0x14191d4e1: mov qword ptr [rbp - 0xb8], rdx
    *(uint8_t*)0x7fff001fed7f = t285;
    *(uint8_t*)0x7fff001fed7e = t286;
    *(uint8_t*)0x7fff001fed7d = t287;
    *(uint8_t*)0x7fff001fed7c = t288;
    *(uint8_t*)0x7fff001fed7b = t289;
    *(uint8_t*)0x7fff001fed7a = t290;
    *(uint8_t*)0x7fff001fed79 = t291;
    *(uint64_t*)0x7fff001fed78 = v2965;

    // 0x14191d4f0: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v2978;

    // 0x14191d4ff: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = t292;
    *(uint8_t*)0x7fff001fedbe = t293;
    *(uint8_t*)0x7fff001fedbd = t294;
    *(uint8_t*)0x7fff001fedbc = t295;
    *(uint8_t*)0x7fff001fedbb = t296;
    *(uint8_t*)0x7fff001fedba = t297;
    *(uint8_t*)0x7fff001fedb9 = t298;
    *(uint64_t*)0x7fff001fedb8 = v2991;

    // 0x14191d50b: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t299;
    *(uint8_t*)0x7fff001fedee = t300;
    *(uint8_t*)0x7fff001feded = t301;
    *(uint8_t*)0x7fff001fedec = t302;
    *(uint8_t*)0x7fff001fedeb = t303;
    *(uint8_t*)0x7fff001fedea = t304;
    *(uint8_t*)0x7fff001fede9 = t305;
    *(uint64_t*)0x7fff001fede8 = v3004;

    // 0x14191d517: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = t306;
    *(uint8_t*)0x7fff001fed4e = t307;
    *(uint8_t*)0x7fff001fed4d = t308;
    *(uint8_t*)0x7fff001fed4c = t309;
    *(uint8_t*)0x7fff001fed4b = t310;
    *(uint8_t*)0x7fff001fed4a = t311;
    *(uint8_t*)0x7fff001fed49 = t312;
    *(uint64_t*)0x7fff001fed48 = v3017;

    // 0x14191d638: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14191d678: mov qword ptr [rbp - 0x28], r10
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v3351;

    // 0x14191d6a4: mov qword ptr [rbp - 0x10], r8
    *(uint8_t*)0x7fff001fee27 = t313;
    *(uint8_t*)0x7fff001fee26 = t314;
    *(uint8_t*)0x7fff001fee25 = t315;
    *(uint8_t*)0x7fff001fee24 = t316;
    *(uint8_t*)0x7fff001fee23 = t317;
    *(uint8_t*)0x7fff001fee22 = t318;
    *(uint8_t*)0x7fff001fee21 = t319;
    *(uint64_t*)0x7fff001fee20 = v3460;

    // 0x14191d6ac: mov qword ptr [rbp - 8], r9
    *(uint8_t*)0x7fff001fee2f = t320;
    *(uint8_t*)0x7fff001fee2e = t321;
    *(uint8_t*)0x7fff001fee2d = t322;
    *(uint8_t*)0x7fff001fee2c = t323;
    *(uint8_t*)0x7fff001fee2b = t324;
    *(uint8_t*)0x7fff001fee2a = t325;
    *(uint8_t*)0x7fff001fee29 = t326;
    *(uint64_t*)0x7fff001fee28 = v3479;

    // 0x14191d6bb: mov qword ptr [rbp - 0x18], r8
    *(uint64_t*)0x7fff001fee18 = v3500;

    // 0x14191d6cc: cmp rsi, r10
    *(bytes<0>*)<sym> = 0xf3b27fcabde5f504;

    // 0x14191d74f: mov qword ptr [rbp - 0xa8], r9
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v3538;

    // 0x14191d759: mov qword ptr [rbp - 0x30], rsi
    *(uint64_t*)0x7fff001fee00 = v3691;

    // 0x14191d7d0: mov qword ptr [rbp - 0xc0], r12
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x7f;
    *(uint8_t*)0x7fff001fed74 = 0xff;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x1f;
    *(uint8_t*)0x7fff001fed71 = 0xee;
    *(uint64_t*)0x7fff001fed70 = v2673;

    // 0x14191d838: mov qword ptr [rbp - 0xb0], rbx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v3957;

    // 0x14191d842: mov qword ptr [rbp - 0xc8], r8
    *(uint8_t*)0x7fff001fed6f = 0xba;
    *(uint8_t*)0x7fff001fed6e = 0x33;
    *(uint8_t*)0x7fff001fed6d = 0x83;
    *(uint8_t*)0x7fff001fed6c = 0x57;
    *(uint8_t*)0x7fff001fed6b = 0x23;
    *(uint8_t*)0x7fff001fed6a = 0xab;
    *(uint8_t*)0x7fff001fed69 = 0xfd;
    *(uint64_t*)0x7fff001fed68 = v3972;

    // 0x14191d899: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x3fe6f04a2dccc44b;

    // 0x14191d8aa: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v4088;

    // 0x14191d9a1: mov qword ptr [rbp - 0x98], r13
    *(uint8_t*)0x7fff001fed9f = 0x9e;
    *(uint8_t*)0x7fff001fed9e = 0xf8;
    *(uint8_t*)0x7fff001fed9d = 0xaf;
    *(uint8_t*)0x7fff001fed9c = 0xc1;
    *(uint8_t*)0x7fff001fed9b = 0x88;
    *(uint8_t*)0x7fff001fed9a = 0xcd;
    *(uint8_t*)0x7fff001fed99 = 0xd7;
    *(uint64_t*)0x7fff001fed98 = v3588;

    // 0x14191d9ae: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v4400;

    // 0x14191da09: cmp r10, rcx
    *(bytes<0>*)<sym> = t327;

    // 0x14191da14: movzx ecx, r15b
    *(bytes<0>*)<sym> = t328;
    *(bytes<0>*)<sym> = t329;

    // 0x14191da18: and eax, ecx
    *(bytes<0>*)<sym> = t330;

    // 0x14191da1a: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t331;
    *(uint8_t*)0x7fff001fedce = t332;
    *(uint8_t*)0x7fff001fedcd = t333;
    *(uint8_t*)0x7fff001fedcc = t334;
    *(uint8_t*)0x7fff001fedcb = t335;
    *(uint8_t*)0x7fff001fedca = t336;
    *(uint8_t*)0x7fff001fedc9 = t337;
    *(uint64_t*)0x7fff001fedc8 = v4527;

    // 0x14191da68: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = t338;
    *(uint8_t*)0x7fff001fed96 = t339;
    *(uint8_t*)0x7fff001fed95 = t340;
    *(uint8_t*)0x7fff001fed94 = t341;
    *(uint8_t*)0x7fff001fed93 = t342;
    *(uint8_t*)0x7fff001fed92 = t343;
    *(uint8_t*)0x7fff001fed91 = t344;
    *(uint64_t*)0x7fff001fed90 = v4633;

    // 0x14191da72: mov qword ptr [rbp - 0x90], rbx
    *(uint8_t*)0x7fff001feda7 = 0x45;
    *(uint8_t*)0x7fff001feda6 = 0x5b;
    *(uint8_t*)0x7fff001feda5 = 0xba;
    *(uint8_t*)0x7fff001feda4 = 0x5;
    *(uint8_t*)0x7fff001feda3 = 0x7;
    *(uint8_t*)0x7fff001feda2 = 0x7f;
    *(uint8_t*)0x7fff001feda1 = 0xcd;
    *(uint64_t*)0x7fff001feda0 = v4432;

    // 0x14191db7b: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v4947;

    // 0x14191dc80: mov qword ptr [rbp - 0x60], r12
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v5267;

    // 0x14191dc97: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5300;

    // 0x14191dcd2: mov qword ptr [rbx + rcx], r13
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x6;
    *(uint8_t*)0x7fff001ff009 = 0x79;
    *(uint64_t*)0x7fff001ff008 = v5357;

    // 0x14191dced: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14191dd00: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v5413;

    // 0x14191dd30: mov qword ptr [rbp - 0x30], r11
    *(uint8_t*)0x7fff001fee07 = 0xe8;
    *(uint8_t*)0x7fff001fee06 = 0xa5;
    *(uint8_t*)0x7fff001fee05 = 0x53;
    *(uint8_t*)0x7fff001fee04 = 0x9d;
    *(uint8_t*)0x7fff001fee03 = 0xf;
    *(uint8_t*)0x7fff001fee02 = 0x2c;
    *(uint8_t*)0x7fff001fee01 = 0xe;
    *(uint64_t*)0x7fff001fee00 = v5482;

    // 0x14191dd7f: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t345;
    *(uint8_t*)0x7fff001fee1e = t346;
    *(uint8_t*)0x7fff001fee1d = t347;
    *(uint8_t*)0x7fff001fee1c = t348;
    *(uint8_t*)0x7fff001fee1b = t349;
    *(uint8_t*)0x7fff001fee1a = t350;
    *(uint8_t*)0x7fff001fee19 = t351;
    *(uint64_t*)0x7fff001fee18 = v5598;

    // 0x14191ddec: and edx, eax
    *(bytes<0>*)<sym> = t352;

    // 0x14191de88: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = 0x18;
    *(uint8_t*)0x7fff001fedfe = 0x4c;
    *(uint8_t*)0x7fff001fedfd = 0x96;
    *(uint8_t*)0x7fff001fedfc = 0xa8;
    *(uint8_t*)0x7fff001fedfb = 0x9e;
    *(uint8_t*)0x7fff001fedfa = 0xe5;
    *(uint8_t*)0x7fff001fedf9 = 0xfd;
    *(uint64_t*)0x7fff001fedf8 = v5878;

    // 0x14191df27: mov qword ptr [rbp - 0x20], r12
    *(uint8_t*)0x7fff001fee17 = t353;
    *(uint8_t*)0x7fff001fee16 = t354;
    *(uint8_t*)0x7fff001fee15 = t355;
    *(uint8_t*)0x7fff001fee14 = t356;
    *(uint8_t*)0x7fff001fee13 = t357;
    *(uint8_t*)0x7fff001fee12 = t358;
    *(uint8_t*)0x7fff001fee11 = t359;
    *(uint64_t*)0x7fff001fee10 = v6070;

    // 0x14191e0cd: cmp rdx, rdi
    *(bytes<0>*)<sym> = 0x0;

    // 0x14191e0d6: cmp rdi, r8
    *(bytes<0>*)<sym> = v6513;

    // 0x14191e0e4: mov qword ptr [rdi], r8
    *(uint8_t*)0x7fff001fee47 = t360;
    *(uint8_t*)0x7fff001fee46 = t361;
    *(uint8_t*)0x7fff001fee45 = t362;
    *(uint8_t*)0x7fff001fee44 = t363;
    *(uint8_t*)0x7fff001fee43 = t364;
    *(uint8_t*)0x7fff001fee42 = t365;
    *(uint8_t*)0x7fff001fee41 = t366;
    *(uint64_t*)0x7fff001fee40 = v6586;

    // 0x14191e0eb: mov qword ptr [rdi + 8], r8
    *(uint8_t*)0x7fff001fee4f = t367;
    *(uint8_t*)0x7fff001fee4e = t368;
    *(uint8_t*)0x7fff001fee4d = t369;
    *(uint8_t*)0x7fff001fee4c = t370;
    *(uint8_t*)0x7fff001fee4b = t371;
    *(uint8_t*)0x7fff001fee4a = t372;
    *(uint8_t*)0x7fff001fee49 = t373;
    *(uint64_t*)0x7fff001fee48 = v6599;

    // 0x14191e0ef: mov qword ptr [rdi + 0x30], rbx
    *(uint8_t*)0x7fff001fee77 = t374;
    *(uint8_t*)0x7fff001fee76 = t375;
    *(uint8_t*)0x7fff001fee75 = t376;
    *(uint8_t*)0x7fff001fee74 = t377;
    *(uint8_t*)0x7fff001fee73 = t378;
    *(uint8_t*)0x7fff001fee72 = t379;
    *(uint8_t*)0x7fff001fee71 = t380;
    *(uint64_t*)0x7fff001fee70 = v6109;

    // 0x14191e0f3: mov qword ptr [rdi + 0x88], rsi
    *(uint8_t*)0x7fff001feecf = t381;
    *(uint8_t*)0x7fff001feece = t382;
    *(uint8_t*)0x7fff001feecd = t383;
    *(uint8_t*)0x7fff001feecc = t384;
    *(uint8_t*)0x7fff001feecb = t385;
    *(uint8_t*)0x7fff001feeca = t386;
    *(uint8_t*)0x7fff001feec9 = t387;
    *(uint64_t*)0x7fff001feec8 = v6187;

    // 0x14191e0fa: mov qword ptr [rdi + 0xe8], r14
    *(uint8_t*)0x7fff001fef2f = t388;
    *(uint8_t*)0x7fff001fef2e = t389;
    *(uint8_t*)0x7fff001fef2d = t390;
    *(uint8_t*)0x7fff001fef2c = t391;
    *(uint8_t*)0x7fff001fef2b = t392;
    *(uint8_t*)0x7fff001fef2a = t393;
    *(uint8_t*)0x7fff001fef29 = t394;
    *(uint64_t*)0x7fff001fef28 = v6243;

    // 0x14191e101: mov qword ptr [rdi + 0xf0], r12
    *(uint8_t*)0x7fff001fef37 = t395;
    *(uint8_t*)0x7fff001fef36 = t396;
    *(uint8_t*)0x7fff001fef35 = t397;
    *(uint8_t*)0x7fff001fef34 = t398;
    *(uint8_t*)0x7fff001fef33 = t399;
    *(uint8_t*)0x7fff001fef32 = t400;
    *(uint8_t*)0x7fff001fef31 = t401;
    *(uint64_t*)0x7fff001fef30 = v6333;

    // 0x14191e108: mov qword ptr [rdi + 0x128], r15
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = v6353;

    // 0x14191e10f: mov qword ptr [rdi + 0x150], r11
    *(uint8_t*)0x7fff001fef97 = t402;
    *(uint8_t*)0x7fff001fef96 = t403;
    *(uint8_t*)0x7fff001fef95 = t404;
    *(uint8_t*)0x7fff001fef94 = t405;
    *(uint8_t*)0x7fff001fef93 = t406;
    *(uint8_t*)0x7fff001fef92 = t407;
    *(uint8_t*)0x7fff001fef91 = t408;
    *(uint64_t*)0x7fff001fef90 = v6455;

    // 0x14191e15d: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t409;
    *(uint8_t*)0x7fff001fefb6 = t410;
    *(uint8_t*)0x7fff001fefb5 = t411;
    *(uint8_t*)0x7fff001fefb4 = t412;
    *(uint8_t*)0x7fff001fefb3 = t413;
    *(uint8_t*)0x7fff001fefb2 = t414;
    *(uint8_t*)0x7fff001fefb1 = t415;
    *(uint64_t*)0x7fff001fefb0 = v6787;

    // 0x14191e1cf: mov qword ptr [r12 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v6900;

    // 0x1404144d5: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x41;
    *(uint8_t*)0x7fff001fee39 = 0x44;
    *(uint64_t*)0x7fff001fee38 = 0x1404144da;

    // 0x1404144e2: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x41;
    *(uint8_t*)0x7fff001feff9 = 0x44;
    *(uint64_t*)0x7fff001feff8 = 0x1404144e6;

    // 0x140067908: push r15
    *(uint8_t*)0x7fff001feff7 = t416;
    *(uint8_t*)0x7fff001feff6 = t417;
    *(uint8_t*)0x7fff001feff5 = t418;
    *(uint8_t*)0x7fff001feff4 = t419;
    *(uint8_t*)0x7fff001feff3 = t420;
    *(uint8_t*)0x7fff001feff2 = t421;
    *(uint8_t*)0x7fff001feff1 = t422;
    *(uint64_t*)0x7fff001feff0 = v7191;

    // 0x14006790a: push r14
    *(uint8_t*)0x7fff001fefef = t423;
    *(uint8_t*)0x7fff001fefee = t424;
    *(uint8_t*)0x7fff001fefed = t425;
    *(uint8_t*)0x7fff001fefec = t426;
    *(uint8_t*)0x7fff001fefeb = t427;
    *(uint8_t*)0x7fff001fefea = t428;
    *(uint8_t*)0x7fff001fefe9 = t429;
    *(uint64_t*)0x7fff001fefe8 = v7167;

    // 0x14006790c: push r12
    *(uint8_t*)0x7fff001fefe7 = 0x0;
    *(uint8_t*)0x7fff001fefe6 = 0x0;
    *(uint8_t*)0x7fff001fefe5 = 0x60;
    *(uint8_t*)0x7fff001fefe4 = 0x0;
    *(uint8_t*)0x7fff001fefe3 = 0x0;
    *(uint8_t*)0x7fff001fefe2 = 0x0;
    *(uint8_t*)0x7fff001fefe1 = 0x4;
    *(uint64_t*)0x7fff001fefe0 = v7165;

    // 0x14006790e: push rsi
    *(uint8_t*)0x7fff001fefdf = t430;
    *(uint8_t*)0x7fff001fefde = t431;
    *(uint8_t*)0x7fff001fefdd = t432;
    *(uint8_t*)0x7fff001fefdc = t433;
    *(uint8_t*)0x7fff001fefdb = t434;
    *(uint8_t*)0x7fff001fefda = t435;
    *(uint8_t*)0x7fff001fefd9 = t436;
    *(uint64_t*)0x7fff001fefd8 = v7175;

    // 0x14006790f: push rdi
    *(uint8_t*)0x7fff001fefd7 = t437;
    *(uint8_t*)0x7fff001fefd6 = t438;
    *(uint8_t*)0x7fff001fefd5 = t439;
    *(uint8_t*)0x7fff001fefd4 = t440;
    *(uint8_t*)0x7fff001fefd3 = t441;
    *(uint8_t*)0x7fff001fefd2 = t442;
    *(uint8_t*)0x7fff001fefd1 = t443;
    *(uint64_t*)0x7fff001fefd0 = v7207;

    // 0x140067910: push rbp
    *(uint8_t*)0x7fff001fefcf = t444;
    *(uint8_t*)0x7fff001fefce = t445;
    *(uint8_t*)0x7fff001fefcd = t446;
    *(uint8_t*)0x7fff001fefcc = t447;
    *(uint8_t*)0x7fff001fefcb = t448;
    *(uint8_t*)0x7fff001fefca = t449;
    *(uint8_t*)0x7fff001fefc9 = t450;
    *(uint64_t*)0x7fff001fefc8 = v7197;

    // 0x140067911: push rbx
    *(uint8_t*)0x7fff001fefc7 = t451;
    *(uint8_t*)0x7fff001fefc6 = t452;
    *(uint8_t*)0x7fff001fefc5 = t453;
    *(uint8_t*)0x7fff001fefc4 = t454;
    *(uint8_t*)0x7fff001fefc3 = t455;
    *(uint8_t*)0x7fff001fefc2 = t456;
    *(uint8_t*)0x7fff001fefc1 = t457;
    *(uint64_t*)0x7fff001fefc0 = v7205;

    // 0x140067948: imul ecx, r15d, 0xffff8f4c
    *(bytes<0>*)<sym> = t458;

    // 0x14006794f: xor ecx, 0x80f2
    *(bytes<0>*)<sym> = t459;

    // 0x140067955: cmp ax, cx
    *(bytes<0>*)<sym> = t460;

    // 0x140067976: lea ecx, [r15 + r15*8]
    *(bytes<0>*)<sym> = t461;

    // 0x14006797a: neg ecx
    *(bytes<0>*)<sym> = t462;

    // 0x1400679a2: mov word ptr [rsi], ax
    *(uint8_t*)0x4e1 = 0x0;
    *(uint8_t*)0x4e0 = 0x0;
    *(uint16_t*)0x4e0 = 0x0;

    // 0x1400679a5: mov word ptr [rsi + 2], dx
    *(uint8_t*)0x4e3 = t463;
    *(uint8_t*)0x4e2 = t464;
    *(uint16_t*)0x4e2 = t465;

    // 0x1400679df: call r8
    *(uint8_t*)0x7fff001fef8f = 0x0;
    *(uint8_t*)0x7fff001fef8e = 0x0;
    *(uint8_t*)0x7fff001fef8d = 0x0;
    *(uint8_t*)0x7fff001fef8c = 0x1;
    *(uint8_t*)0x7fff001fef8b = 0x40;
    *(uint8_t*)0x7fff001fef8a = 0x6;
    *(uint8_t*)0x7fff001fef89 = 0x79;
    *(uint64_t*)0x7fff001fef88 = 0x1400679e2;

    // 0x5ef25e7717c33806: add byte ptr [rax], al
    *(uint8_t*)0x301837ffbf439d9e = t466;
    *(uint8_t*)0x301837ffbf439d9e = t466;

    // 0x5ef25e7717c33808: add byte ptr [rax], al
    *(uint8_t*)0x301837ffbf439d9e = t467;
    *(uint8_t*)0x301837ffbf439d9e = t467;

    // 0x5ef25e7717c3380a: add byte ptr [rax], al
    *(uint8_t*)0x301837ffbf439d9e = t468;
    *(uint8_t*)0x301837ffbf439d9e = t468;

    // 0x5ef25e7717c3380c: add byte ptr [rax], al
    *(uint8_t*)0x301837ffbf439d9e = t469;
    *(uint8_t*)0x301837ffbf439d9e = t469;

    // 0x5ef25e7717c3380e: add byte ptr [rax], al
    *(uint8_t*)0x301837ffbf439d9e = t470;
    *(uint8_t*)0x301837ffbf439d9e = t470;

    // 0x5ef25e7717c33810: add byte ptr [rax], al
    *(uint8_t*)0x301837ffbf439d9e = t471;
    *(uint8_t*)0x301837ffbf439d9e = t471;

    // 0x5ef25e7717c33812: add byte ptr [rax], al
    *(uint8_t*)0x301837ffbf439d9e = t472;
    *(uint8_t*)0x301837ffbf439d9e = t472;

    // 0x5ef25e7717c33814: add byte ptr [rax], al
    *(uint8_t*)0x301837ffbf439d9e = t473;
    *(uint8_t*)0x301837ffbf439d9e = t473;

    // 0x5ef25e7717c33816: add byte ptr [rax], al
    *(uint8_t*)0x301837ffbf439d9e = t474;
    *(uint8_t*)0x301837ffbf439d9e = t474;

    // 0x5ef25e7717c33818: add byte ptr [rax], al
    *(uint8_t*)0x301837ffbf439d9e = t475;
    *(uint8_t*)0x301837ffbf439d9e = t475;

    // 0x5ef25e7717c3381a: add byte ptr [rax], al
    *(uint8_t*)0x301837ffbf439d9e = t476;
    *(uint8_t*)0x301837ffbf439d9e = t476;

    // 0x5ef25e7717c3381c: add byte ptr [rax], al
    *(uint8_t*)0x301837ffbf439d9e = t477;
    *(uint8_t*)0x301837ffbf439d9e = t477;

    // 0x5ef25e7717c3381e: add byte ptr [rax], al
    *(uint8_t*)0x301837ffbf439d9e = t478;
    *(uint8_t*)0x301837ffbf439d9e = t478;

    // 0x5ef25e7717c33820: add byte ptr [rax], al
    *(uint8_t*)0x301837ffbf439d9e = t479;
    *(uint8_t*)0x301837ffbf439d9e = t479;

    // 0x5ef25e7717c33822: add byte ptr [rax], al
    *(uint8_t*)0x301837ffbf439d9e = t480;
    *(uint8_t*)0x301837ffbf439d9e = t480;

    // 0x5ef25e7717c33824: add byte ptr [rax], al
    *(uint8_t*)0x301837ffbf439d9e = t481;
    *(uint8_t*)0x301837ffbf439d9e = t481;

    // 0x5ef25e7717c33826: add byte ptr [rax], al
    *(uint8_t*)0x301837ffbf439d9e = t482;
    *(uint8_t*)0x301837ffbf439d9e = t482;

    // 0x5ef25e7717c33828: add byte ptr [rax], al
    *(uint8_t*)0x301837ffbf439d9e = t483;
    *(uint8_t*)0x301837ffbf439d9e = t483;

    // 0x5ef25e7717c3382a: add byte ptr [rax], al
    *(uint8_t*)0x301837ffbf439d9e = t484;
    *(uint8_t*)0x301837ffbf439d9e = t484;

    // 0x5ef25e7717c3382c: add byte ptr [rax], al
    *(uint8_t*)0x301837ffbf439d9e = t485;
    *(uint8_t*)0x301837ffbf439d9e = t485;

    // 0x5ef25e7717c3382e: add byte ptr [rax], al
    *(uint8_t*)0x301837ffbf439d9e = t486;
    *(uint8_t*)0x301837ffbf439d9e = t486;

    // 0x5ef25e7717c33830: add byte ptr [rax], al
    *(uint8_t*)0x301837ffbf439d9e = t487;
    *(uint8_t*)0x301837ffbf439d9e = t487;

    // 0x5ef25e7717c33832: add byte ptr [rax], al
    *(uint8_t*)0x301837ffbf439d9e = t488;
    *(uint8_t*)0x301837ffbf439d9e = t488;

    // 0x5ef25e7717c33834: add byte ptr [rax], al
    *(uint8_t*)0x301837ffbf439d9e = t489;
    *(uint8_t*)0x301837ffbf439d9e = t489;

    // 0x5ef25e7717c33836: add byte ptr [rax], al
    *(uint8_t*)0x301837ffbf439d9e = t490;
    *(uint8_t*)0x301837ffbf439d9e = t490;

    // 0x5ef25e7717c33838: add byte ptr [rax], al
    *(uint8_t*)0x301837ffbf439d9e = t491;
    *(uint8_t*)0x301837ffbf439d9e = t491;

    // 0x5ef25e7717c3383a: add byte ptr [rax], al
    *(uint8_t*)0x301837ffbf439d9e = t492;
    *(uint8_t*)0x301837ffbf439d9e = t492;

    // 0x5ef25e7717c3383c: add byte ptr [rax], al
    *(uint8_t*)0x301837ffbf439d9e = t493;
    *(uint8_t*)0x301837ffbf439d9e = t493;

    // 0x5ef25e7717c3383e: add byte ptr [rax], al
    *(uint8_t*)0x301837ffbf439d9e = t494;
    *(uint8_t*)0x301837ffbf439d9e = t494;

    // 0x5ef25e7717c33840: add byte ptr [rax], al
    *(uint8_t*)0x301837ffbf439d9e = t495;
    *(uint8_t*)0x301837ffbf439d9e = t495;

    // 0x5ef25e7717c33842: add byte ptr [rax], al
    *(uint8_t*)0x301837ffbf439d9e = t496;
    *(uint8_t*)0x301837ffbf439d9e = t496;

    // 0x5ef25e7717c33844: add byte ptr [rax], al
    *(uint8_t*)0x301837ffbf439d9e = t497;
    *(uint8_t*)0x301837ffbf439d9e = t497;

    // 0x5ef25e7717c33846: add byte ptr [rax], al
    *(uint8_t*)0x301837ffbf439d9e = t498;
    *(uint8_t*)0x301837ffbf439d9e = t498;

    // 0x5ef25e7717c33848: add byte ptr [rax], al
    *(uint8_t*)0x301837ffbf439d9e = t499;
    *(uint8_t*)0x301837ffbf439d9e = t499;

    // 0x5ef25e7717c3384a: add byte ptr [rax], al
    *(uint8_t*)0x301837ffbf439d9e = t500;
    *(uint8_t*)0x301837ffbf439d9e = t500;

    // 0x5ef25e7717c3384c: add byte ptr [rax], al
    *(uint8_t*)0x301837ffbf439d9e = t501;
    *(uint8_t*)0x301837ffbf439d9e = t501;

    // 0x5ef25e7717c3384e: add byte ptr [rax], al
    *(uint8_t*)0x301837ffbf439d9e = t502;
    *(uint8_t*)0x301837ffbf439d9e = t502;

    // 0x5ef25e7717c33850: add byte ptr [rax], al
    *(uint8_t*)0x301837ffbf439d9e = t503;
    *(uint8_t*)0x301837ffbf439d9e = t503;

    // 0x5ef25e7717c33852: add byte ptr [rax], al
    *(uint8_t*)0x301837ffbf439d9e = t504;
    *(uint8_t*)0x301837ffbf439d9e = t504;

    // 0x5ef25e7717c33854: add byte ptr [rax], al
    *(uint8_t*)0x301837ffbf439d9e = t505;
    *(uint8_t*)0x301837ffbf439d9e = t505;

    // 0x5ef25e7717c33856: add byte ptr [rax], al
    *(uint8_t*)0x301837ffbf439d9e = t506;
    *(uint8_t*)0x301837ffbf439d9e = t506;

    // 0x5ef25e7717c33858: add byte ptr [rax], al
    *(uint8_t*)0x301837ffbf439d9e = t507;
    *(uint8_t*)0x301837ffbf439d9e = t507;

    // 0x5ef25e7717c3385a: add byte ptr [rax], al
    *(uint8_t*)0x301837ffbf439d9e = t508;
    *(uint8_t*)0x301837ffbf439d9e = t508;
```
