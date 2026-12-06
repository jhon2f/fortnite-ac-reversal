# Devirtualized pseudocode — chain driver_14043891c

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14043891c` |
| seed | `0xb39235fc51040269` |
| insns_emulated | `4000` |
| expected_insns | `745` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x7ef24d32e412f8a0` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1066 |
| raw mem_writes | 8609 |
| stmts after lifting | 4643 |
| constant-only writes before fold | 3004 |
| constant-only writes after fold  | 3004 |
| byte-stores coalesced | 373 |
| stmts killed by DCE | 2154 |
| CSE duplicate RHS avoided | 62 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.55 |

## Final register state (meta.final_regs)

```
   rax = 0x107df725c1f9f68a
   rcx = 0xcfa930bc9245252e
   rdx = 0x0
   r12 = 0x7fff001feec4
   r13 = 0x2000000
   rsp = 0x7fff001fedf8
   rip = 0x7ef24d32e412f8a2
```

## CSE common sub-expressions

```
    t1 = (v3320 ^ v3318)
    t2 = (v3322 * v3318)
    t3 = (v3333 >> 0x3c)
    t4 = (v3342 >> 0x20)
    t5 = (v3344 >> (zext<64>(extract<7:0>(v3335)) & 0x3f))
    t6 = (v3360 ^ v3358)
    t7 = (v3362 * v3358)
    t8 = (v3373 >> 0x3c)
    t9 = (v3382 >> 0x20)
   t10 = (v3384 >> (zext<64>(extract<7:0>(v3375)) & 0x3f))
   t11 = (v3351 ^ v3329)
   t12 = (v3398 * v3318)
   t13 = (v3391 ^ v3369)
   t14 = (v3409 * v3358)
   t15 = (v3405 ^ v3416)
   t16 = (v3427 ^ v3420)
   t17 = (v3449 ^ v3436)
   t18 = (v3451 * v3436)
   t19 = (v3462 >> 0x3c)
   t20 = (v3471 >> 0x20)
   t21 = (v3473 >> (zext<64>(extract<7:0>(v3464)) & 0x3f))
   t22 = (v3480 ^ v3458)
   t23 = (v3487 * v3436)
   t24 = (v3494 ^ v3416)
   t25 = (v3516 ^ v3498)
   t26 = (v3518 | v3429)
   t27 = concat(extract<63:8>(v3429), ((v3541 == 1) ? 0x1 : 0x0))
   t28 = (v3316 ^ v3545)
   t29 = (v3547 * v3545)
   t30 = (v3558 >> 0x3c)
   t31 = (v3567 >> 0x20)
   t32 = (v3569 >> (zext<64>(extract<7:0>(v3560)) & 0x3f))
   t33 = (v3576 ^ v3554)
   t34 = (v3583 * v3545)
   t35 = concat(extract<63:8>(v3429), (((v3541 == 1) ? 0x1 : 0x0) & 0x1))
   t36 = (v3590 ^ v3416)
   t37 = concat(0x0, ((v3616 == 1) ? 0x1 : 0x0))
   t38 = zext<?>(v3623)
   t39 = zext<?>(v3626)
   t40 = (v3979 | v3634)
   t41 = (v4038 | v4031)
   t42 = (v4052 * v4045)
   t43 = (v4058 + v4054)
   t44 = (v4060 * v2059)
   t45 = (v5090 ^ v5098)
   t46 = (v5098 ^ v5118)
   t47 = (v5120 * v5118)
   t48 = (v5131 >> 0x3c)
   t49 = (v5140 >> 0x20)
   t50 = (v5142 >> (zext<64>(extract<7:0>(v5133)) & 0x3f))
   t51 = (v5149 ^ v5127)
   t52 = (v5156 * v5118)
   t53 = (v5163 ^ v3416)
   t54 = (v5190 - v5060)
   t55 = (v5192 - v5186)
   t56 = (v5250 + v5200)
   t57 = (v5252 * v5278)
   t58 = (v5186 + v5280)
   t59 = (v5284 + v5060)
   t60 = (v5302 - v5280)
   t61 = (v5318 - v5286)
   t62 = (v5310 - v5330)
   t63 = (v5342 + v5334)
   t64 = (v5286 + v4085)
   t65 = (v5352 + v5330)
   t66 = (v5368 + v5360)
   t67 = (v5167 - v5468)
   t68 = (v5493 - v5478)
   t69 = (v5509 + v5501)
   t70 = (v5421 | v5278)
   t71 = (v5536 * v5278)
   t72 = (v5511 * v5278)
   t73 = (v5278 | v5184)
   t74 = (v5581 - v5583)
   t75 = (v5599 * v5583)
   t76 = (v5601 - v5595)
   t77 = (v5619 - v5583)
   t78 = (v5621 - v5595)
   t79 = (v5637 + v5583)
   t80 = -(v5637)
   t81 = (v5663 * v5574)
   t82 = (v5653 + v5665)
   t83 = (v5645 - v5665)
   t84 = (v5655 - v5665)
   t85 = (v5669 + v5693)
   t86 = (v5685 - v5693)
   t87 = (v5753 * v5755)
   t88 = (v5761 * v5755)
   t89 = (v5769 * v5767)
   t90 = (v5771 + v5757)
   t91 = (v5763 * v5751)
   t92 = (v5787 * v5755)
   t93 = (v5755 * v5767)
   t94 = (v5789 + v5797)
   t95 = (v5799 + v5783)
   t96 = (v5793 + v5783)
   t97 = (v5775 + v5823)
   t98 = (v5815 - v5823)
   t99 = -(v5797)
  t100 = (v5888 * v5872)
  t101 = (v5890 - v5884)
  t102 = (v5962 - v5555)
  t103 = (v5993 - v5995)
  t104 = (v6025 * v5997)
  t105 = (v6036 - v5995)
  t106 = (v6038 - v6032)
  t107 = (v6082 * v5574)
  t108 = (v6072 - v6090)
  t109 = (v6102 + v6094)
  t110 = (v6118 | v5574)
  t111 = (v6132 + v5906)
  t112 = -(v5906)
  t113 = (v6142 * v6125)
  t114 = (v6150 + v6134)
  t115 = (v5555 + v5526)
  t116 = (v6175 + v5978)
  t117 = -(v6183)
  t118 = (v6232 | v6125)
  t119 = (v6246 - v6248)
  t120 = (v6239 * v6250)
  t121 = (v6258 + v6248)
  t122 = (v6294 + v6032)
  t123 = (v6304 - v6032)
  t124 = (v6296 + v6054)
  t125 = (v6306 - v6054)
  t126 = (v6375 + v5559)
  t127 = (v6094 - v6112)
  t128 = (v6412 + v6404)
  t129 = (v6434 + v6090)
  t130 = (v6442 + v6112)
  t131 = (v6466 + v6458)
  t132 = (v6468 + v5384)
  t133 = zext<?>(v7290)
  t134 = zext<?>(v7367)
  t135 = zext<?>(v7444)
  t136 = zext<?>(v7597)
  t137 = zext<?>(v7826)
  t138 = zext<?>(v7865)
  t139 = zext<?>(v7942)
  t140 = zext<?>(v8057)
  t141 = zext<?>(v8096)
  t142 = zext<?>(v8135)
  t143 = (v8490 ^ v8476)
  t144 = zext<?>(v9595)
  t145 = zext<?>(v9748)
  t146 = zext<?>(v9977)
  t147 = zext<?>(v10016)
  t148 = zext<?>(v10207)
  t149 = zext<?>(v10284)
  t150 = (v10594 ^ v10442)
  t151 = (v10660 ^ v10442)
  t152 = (v10699 ^ v10442)
  t153 = (v10923 * v10921)
  t154 = (v10929 >> 0x20)
  t155 = (v10938 >> 0x3c)
  t156 = (v10931 >> (zext<64>(extract<7:0>(v10940)) & 0x3f))
  t157 = (v10947 ^ v10925)
  t158 = (v10954 * v10921)
  t159 = (v10961 ^ v10919)
  t160 = (v10972 * v10965)
  t161 = (v10978 ^ v10919)
  t162 = (v10980 ^ v10974)
  t163 = (v10994 * v10965)
  t164 = (v11000 ^ v10996)
  t165 = (v11009 * v10965)
  t166 = (v11015 - v11011)
  t167 = extract<63:56>(v2048)
  t168 = extract<55:48>(v2048)
  t169 = extract<47:40>(v2048)
  t170 = extract<39:32>(v2048)
  t171 = extract<31:24>(v2048)
  t172 = extract<23:16>(v2048)
  t173 = extract<15:8>(v2048)
  t174 = extract<63:56>(v2050)
  t175 = extract<55:48>(v2050)
  t176 = extract<47:40>(v2050)
  t177 = extract<39:32>(v2050)
  t178 = extract<31:24>(v2050)
  t179 = extract<23:16>(v2050)
  t180 = extract<15:8>(v2050)
  t181 = extract<63:56>(v2054)
  t182 = extract<55:48>(v2054)
  t183 = extract<47:40>(v2054)
  t184 = extract<39:32>(v2054)
  t185 = extract<31:24>(v2054)
  t186 = extract<23:16>(v2054)
  t187 = extract<15:8>(v2054)
  t188 = extract<63:56>(v2058)
  t189 = extract<55:48>(v2058)
  t190 = extract<47:40>(v2058)
  t191 = extract<39:32>(v2058)
  t192 = extract<31:24>(v2058)
  t193 = extract<23:16>(v2058)
  t194 = extract<15:8>(v2058)
  t195 = extract<63:56>(v2056)
  t196 = extract<55:48>(v2056)
  t197 = extract<47:40>(v2056)
  t198 = extract<39:32>(v2056)
  t199 = extract<31:24>(v2056)
  t200 = extract<23:16>(v2056)
  t201 = extract<15:8>(v2056)
  t202 = extract<63:56>(v2051)
  t203 = extract<55:48>(v2051)
  t204 = extract<47:40>(v2051)
  t205 = extract<39:32>(v2051)
  t206 = extract<31:24>(v2051)
  t207 = extract<23:16>(v2051)
  t208 = extract<15:8>(v2051)
  t209 = extract<63:56>(v2053)
  t210 = extract<55:48>(v2053)
  t211 = extract<47:40>(v2053)
  t212 = extract<39:32>(v2053)
  t213 = extract<31:24>(v2053)
  t214 = extract<23:16>(v2053)
  t215 = extract<15:8>(v2053)
  t216 = extract<63:56>(v2055)
  t217 = extract<55:48>(v2055)
  t218 = extract<47:40>(v2055)
  t219 = extract<39:32>(v2055)
  t220 = extract<31:24>(v2055)
  t221 = extract<23:16>(v2055)
  t222 = extract<15:8>(v2055)
  t223 = extract<63:56>(v2057)
  t224 = extract<55:48>(v2057)
  t225 = extract<47:40>(v2057)
  t226 = extract<39:32>(v2057)
  t227 = extract<31:24>(v2057)
  t228 = extract<23:16>(v2057)
  t229 = extract<15:8>(v2057)
  t230 = extract<63:56>(v2403)
  t231 = extract<55:48>(v2403)
  t232 = extract<47:40>(v2403)
  t233 = extract<39:32>(v2403)
  t234 = extract<31:24>(v2403)
  t235 = extract<23:16>(v2403)
  t236 = extract<15:8>(v2403)
  t237 = extract<63:56>(v2059)
  t238 = extract<55:48>(v2059)
  t239 = extract<47:40>(v2059)
  t240 = extract<39:32>(v2059)
  t241 = extract<31:24>(v2059)
  t242 = extract<23:16>(v2059)
  t243 = extract<15:8>(v2059)
  t244 = extract<63:56>(v2049)
  t245 = extract<55:48>(v2049)
  t246 = extract<47:40>(v2049)
  t247 = extract<39:32>(v2049)
  t248 = extract<31:24>(v2049)
  t249 = extract<23:16>(v2049)
  t250 = extract<15:8>(v2049)
  t251 = extract<63:56>(v3316)
  t252 = extract<55:48>(v3316)
  t253 = extract<47:40>(v3316)
  t254 = extract<39:32>(v3316)
  t255 = extract<31:24>(v3316)
  t256 = extract<23:16>(v3316)
  t257 = extract<15:8>(v3316)
  t258 = extract<63:56>(v3416)
  t259 = extract<55:48>(v3416)
  t260 = extract<47:40>(v3416)
  t261 = extract<39:32>(v3416)
  t262 = extract<31:24>(v3416)
  t263 = extract<23:16>(v3416)
  t264 = extract<15:8>(v3416)
  t265 = (v3601 - v3608)
  t266 = (((v3541 == 1) ? 0x1 : 0x0) & 0x1)
  t267 = zext<?>(v3622)
  t268 = (extract<31:0>(v3620) & v3623)
  t269 = extract<63:56>(v3627)
  t270 = extract<55:48>(v3627)
  t271 = extract<47:40>(v3627)
  t272 = extract<39:32>(v3627)
  t273 = extract<31:24>(v3626)
  t274 = extract<23:16>(v3626)
  t275 = extract<15:8>(v3626)
  t276 = extract<63:56>(v4070)
  t277 = extract<55:48>(v4070)
  t278 = extract<47:40>(v4070)
  t279 = extract<39:32>(v4070)
  t280 = extract<31:24>(v4070)
  t281 = extract<23:16>(v4070)
  t282 = extract<15:8>(v4070)
  t283 = extract<63:56>(v4098)
  t284 = extract<55:48>(v4098)
  t285 = extract<47:40>(v4098)
  t286 = extract<39:32>(v4098)
  t287 = extract<31:24>(v4098)
  t288 = extract<23:16>(v4098)
  t289 = extract<15:8>(v4098)
  t290 = extract<63:56>(v4111)
  t291 = extract<55:48>(v4111)
  t292 = extract<47:40>(v4111)
  t293 = extract<39:32>(v4111)
  t294 = extract<31:24>(v4111)
  t295 = extract<23:16>(v4111)
  t296 = extract<15:8>(v4111)
  t297 = extract<63:56>(v4124)
  t298 = extract<55:48>(v4124)
  t299 = extract<47:40>(v4124)
  t300 = extract<39:32>(v4124)
  t301 = extract<31:24>(v4124)
  t302 = extract<23:16>(v4124)
  t303 = extract<15:8>(v4124)
  t304 = extract<63:56>(v4137)
  t305 = extract<55:48>(v4137)
  t306 = extract<47:40>(v4137)
  t307 = extract<39:32>(v4137)
  t308 = extract<31:24>(v4137)
  t309 = extract<23:16>(v4137)
  t310 = extract<15:8>(v4137)
  t311 = extract<63:56>(v4163)
  t312 = extract<55:48>(v4163)
  t313 = extract<47:40>(v4163)
  t314 = extract<39:32>(v4163)
  t315 = extract<31:24>(v4163)
  t316 = extract<23:16>(v4163)
  t317 = extract<15:8>(v4163)
  t318 = extract<63:56>(v4176)
  t319 = extract<55:48>(v4176)
  t320 = extract<47:40>(v4176)
  t321 = extract<39:32>(v4176)
  t322 = extract<31:24>(v4176)
  t323 = extract<23:16>(v4176)
  t324 = extract<15:8>(v4176)
  t325 = extract<63:56>(v5100)
  t326 = extract<55:48>(v5100)
  t327 = extract<47:40>(v5100)
  t328 = extract<39:32>(v5100)
  t329 = extract<31:24>(v5100)
  t330 = extract<23:16>(v5100)
  t331 = extract<15:8>(v5100)
  t332 = extract<63:56>(v5384)
  t333 = extract<55:48>(v5384)
  t334 = extract<47:40>(v5384)
  t335 = extract<39:32>(v5384)
  t336 = extract<31:24>(v5384)
  t337 = extract<23:16>(v5384)
  t338 = extract<15:8>(v5384)
  t339 = extract<63:56>(v5559)
  t340 = extract<55:48>(v5559)
  t341 = extract<47:40>(v5559)
  t342 = extract<39:32>(v5559)
  t343 = extract<31:24>(v5559)
  t344 = extract<23:16>(v5559)
  t345 = extract<15:8>(v5559)
  t346 = extract<63:56>(v5717)
  t347 = extract<55:48>(v5717)
  t348 = extract<47:40>(v5717)
  t349 = extract<39:32>(v5717)
  t350 = extract<31:24>(v5717)
  t351 = extract<23:16>(v5717)
  t352 = extract<15:8>(v5717)
  t353 = extract<63:56>(v5849)
  t354 = extract<55:48>(v5849)
  t355 = extract<47:40>(v5849)
  t356 = extract<39:32>(v5849)
  t357 = extract<31:24>(v5849)
  t358 = extract<23:16>(v5849)
  t359 = extract<15:8>(v5849)
  t360 = extract<63:56>(v5978)
  t361 = extract<55:48>(v5978)
  t362 = extract<47:40>(v5978)
  t363 = extract<39:32>(v5978)
  t364 = extract<31:24>(v5978)
  t365 = extract<23:16>(v5978)
  t366 = extract<15:8>(v5978)
  t367 = extract<63:56>(v5997)
  t368 = extract<55:48>(v5997)
  t369 = extract<47:40>(v5997)
  t370 = extract<39:32>(v5997)
  t371 = extract<31:24>(v5997)
  t372 = extract<23:16>(v5997)
  t373 = extract<15:8>(v5997)
  t374 = extract<63:56>(v6154)
  t375 = extract<55:48>(v6154)
  t376 = extract<47:40>(v6154)
  t377 = extract<39:32>(v6154)
  t378 = extract<31:24>(v6154)
  t379 = extract<23:16>(v6154)
  t380 = extract<15:8>(v6154)
  t381 = extract<63:56>(v6213)
  t382 = extract<55:48>(v6213)
  t383 = extract<47:40>(v6213)
  t384 = extract<39:32>(v6213)
  t385 = extract<31:24>(v6213)
  t386 = extract<23:16>(v6213)
  t387 = extract<15:8>(v6213)
  t388 = extract<63:56>(v6262)
  t389 = extract<55:48>(v6262)
  t390 = extract<47:40>(v6262)
  t391 = extract<39:32>(v6262)
  t392 = extract<31:24>(v6262)
  t393 = extract<23:16>(v6262)
  t394 = extract<15:8>(v6262)
  t395 = extract<63:56>(v6281)
  t396 = extract<55:48>(v6281)
  t397 = extract<47:40>(v6281)
  t398 = extract<39:32>(v6281)
  t399 = extract<31:24>(v6281)
  t400 = extract<23:16>(v6281)
  t401 = extract<15:8>(v6281)
  t402 = extract<63:56>(v6334)
  t403 = extract<55:48>(v6334)
  t404 = extract<47:40>(v6334)
  t405 = extract<39:32>(v6334)
  t406 = extract<31:24>(v6334)
  t407 = extract<23:16>(v6334)
  t408 = extract<15:8>(v6334)
  t409 = extract<63:56>(v6383)
  t410 = extract<55:48>(v6383)
  t411 = extract<47:40>(v6383)
  t412 = extract<39:32>(v6383)
  t413 = extract<31:24>(v6383)
  t414 = extract<23:16>(v6383)
  t415 = extract<15:8>(v6383)
  t416 = extract<63:56>(v6510)
  t417 = extract<55:48>(v6510)
  t418 = extract<47:40>(v6510)
  t419 = extract<39:32>(v6510)
  t420 = extract<31:24>(v6510)
  t421 = extract<23:16>(v6510)
  t422 = extract<15:8>(v6510)
  t423 = extract<63:56>(v6516)
  t424 = extract<55:48>(v6516)
  t425 = extract<47:40>(v6516)
  t426 = extract<39:32>(v6516)
  t427 = extract<31:24>(v6516)
  t428 = extract<23:16>(v6516)
  t429 = extract<15:8>(v6516)
  t430 = extract<63:56>(v6522)
  t431 = extract<55:48>(v6522)
  t432 = extract<47:40>(v6522)
  t433 = extract<39:32>(v6522)
  t434 = extract<31:24>(v6522)
  t435 = extract<23:16>(v6522)
  t436 = extract<15:8>(v6522)
  t437 = extract<63:56>(v6530)
  t438 = extract<55:48>(v6530)
  t439 = extract<47:40>(v6530)
  t440 = extract<39:32>(v6530)
  t441 = extract<31:24>(v6530)
  t442 = extract<23:16>(v6530)
  t443 = extract<15:8>(v6530)
  t444 = extract<63:56>(v6542)
  t445 = extract<55:48>(v6542)
  t446 = extract<47:40>(v6542)
  t447 = extract<39:32>(v6542)
  t448 = extract<31:24>(v6542)
  t449 = extract<23:16>(v6542)
  t450 = extract<15:8>(v6542)
  t451 = extract<63:56>(v6810)
  t452 = extract<55:48>(v6810)
  t453 = extract<47:40>(v6810)
  t454 = extract<39:32>(v6810)
  t455 = extract<31:24>(v6810)
  t456 = extract<23:16>(v6810)
  t457 = extract<15:8>(v6810)
  t458 = extract<63:56>(v6857)
  t459 = extract<55:48>(v6857)
  t460 = extract<47:40>(v6857)
  t461 = extract<39:32>(v6857)
  t462 = extract<31:24>(v6857)
  t463 = extract<23:16>(v6857)
  t464 = extract<15:8>(v6857)
  t465 = extract<63:56>(v6560)
  t466 = extract<55:48>(v6560)
  t467 = extract<47:40>(v6560)
  t468 = extract<39:32>(v6560)
  t469 = extract<31:24>(v6560)
  t470 = extract<23:16>(v6560)
  t471 = extract<15:8>(v6560)
  t472 = extract<63:56>(v6540)
  t473 = extract<55:48>(v6540)
  t474 = extract<47:40>(v6540)
  t475 = extract<39:32>(v6540)
  t476 = extract<31:24>(v6540)
  t477 = extract<23:16>(v6540)
  t478 = extract<15:8>(v6540)
  t479 = extract<63:56>(v6935)
  t480 = extract<55:48>(v6935)
  t481 = extract<47:40>(v6935)
  t482 = extract<39:32>(v6935)
  t483 = extract<31:24>(v6935)
  t484 = extract<23:16>(v6935)
  t485 = extract<15:8>(v6935)
  t486 = extract<63:56>(v6544)
  t487 = extract<55:48>(v6544)
  t488 = extract<47:40>(v6544)
  t489 = extract<39:32>(v6544)
  t490 = extract<31:24>(v6544)
  t491 = extract<23:16>(v6544)
  t492 = extract<15:8>(v6544)
  t493 = extract<63:56>(v6546)
  t494 = extract<55:48>(v6546)
  t495 = extract<47:40>(v6546)
  t496 = extract<39:32>(v6546)
  t497 = extract<31:24>(v6546)
  t498 = extract<23:16>(v6546)
  t499 = extract<15:8>(v6546)
  t500 = extract<63:56>(v6552)
  t501 = extract<55:48>(v6552)
  t502 = extract<47:40>(v6552)
  t503 = extract<39:32>(v6552)
  t504 = extract<31:24>(v6552)
  t505 = extract<23:16>(v6552)
  t506 = extract<15:8>(v6552)
  t507 = extract<63:56>(v6932)
  t508 = extract<55:48>(v6932)
  t509 = extract<47:40>(v6932)
  t510 = extract<39:32>(v6932)
  t511 = extract<31:24>(v6932)
  t512 = extract<23:16>(v6932)
  t513 = extract<15:8>(v6932)
  t514 = extract<63:56>(v6562)
  t515 = extract<55:48>(v6562)
  t516 = extract<47:40>(v6562)
  t517 = extract<39:32>(v6562)
  t518 = extract<31:24>(v6562)
  t519 = extract<23:16>(v6562)
  t520 = extract<15:8>(v6562)
  t521 = extract<63:56>(v6566)
  t522 = extract<55:48>(v6566)
  t523 = extract<47:40>(v6566)
  t524 = extract<39:32>(v6566)
  t525 = extract<31:24>(v6566)
  t526 = extract<23:16>(v6566)
  t527 = extract<15:8>(v6566)
  t528 = concat(v6623, v6624, v6625, v6626, v6627, v6628, v6629, v6630, v6604, v6605, v6606, v6607, v6608, v6609, v6610, v6611)
  t529 = concat(v6653, v6654, v6655, v6656, v6657, v6658, v6659, v6660, v6634, v6635, v6636, v6637, v6638, v6639, v6640, v6641)
  t530 = concat(v6694, v6695, v6696, v6697, v6698, v6699, v6700, v6701, v6683, v6684, v6685, v6686, v6687, v6688, v6689, v6690)
  t531 = concat(v6800, v6801, v6802, v6803, v6804, v6805, v6806, v6807, v6762, v6763, v6764, v6765, v6766, v6767, v6768, v6769)
  t532 = concat(v6990, v6991, v6992, v6993, v6994, v6995, v6996, v6997, v6979, v6980, v6981, v6982, v6983, v6984, v6985, v6986)
  t533 = concat(v7012, v7013, v7014, v7015, v7016, v7017, v7018, v7019, v7001, v7002, v7003, v7004, v7005, v7006, v7007, v7008)
  t534 = concat(v7053, v7054, v7055, v7056, v7057, v7058, v7059, v7060, v7034, v7035, v7036, v7037, v7038, v7039, v7040, v7041)
  t535 = concat(v7113, v7114, v7115, v7116, v7117, v7118, v7119, v7120, v7094, v7095, v7096, v7097, v7098, v7099, v7100, v7101)
  t536 = concat(v7143, v7144, v7145, v7146, v7147, v7148, v7149, v7150, v7124, v7125, v7126, v7127, v7128, v7129, v7130, v7131)
  t537 = concat(v7154, v7155, v7156, v7157, v7158, v7159, v7160, v7161, v7135, v7136, v7137, v7138, v7139, v7140, v7141, v7142)
  t538 = extract<63:56>(v8279)
  t539 = extract<55:48>(v8279)
  t540 = extract<47:40>(v8279)
  t541 = extract<39:32>(v8279)
  t542 = extract<31:24>(v8279)
  t543 = extract<23:16>(v8279)
  t544 = extract<15:8>(v8279)
  t545 = extract<63:56>(v8271)
  t546 = extract<55:48>(v8271)
  t547 = extract<47:40>(v8271)
  t548 = extract<39:32>(v8271)
  t549 = extract<31:24>(v8271)
  t550 = extract<23:16>(v8271)
  t551 = extract<15:8>(v8271)
  t552 = extract<63:56>(v8273)
  t553 = extract<55:48>(v8273)
  t554 = extract<47:40>(v8273)
  t555 = extract<39:32>(v8273)
  t556 = extract<31:24>(v8273)
  t557 = extract<23:16>(v8273)
  t558 = extract<15:8>(v8273)
  t559 = extract<63:56>(v8283)
  t560 = extract<55:48>(v8283)
  t561 = extract<47:40>(v8283)
  t562 = extract<39:32>(v8283)
  t563 = extract<31:24>(v8283)
  t564 = extract<23:16>(v8283)
  t565 = extract<15:8>(v8283)
  t566 = extract<63:56>(v8281)
  t567 = extract<55:48>(v8281)
  t568 = extract<47:40>(v8281)
  t569 = extract<39:32>(v8281)
  t570 = extract<31:24>(v8281)
  t571 = extract<23:16>(v8281)
  t572 = extract<15:8>(v8281)
  t573 = extract<63:56>(v8269)
  t574 = extract<55:48>(v8269)
  t575 = extract<47:40>(v8269)
  t576 = extract<39:32>(v8269)
  t577 = extract<31:24>(v8269)
  t578 = extract<23:16>(v8269)
  t579 = extract<15:8>(v8269)
  t580 = extract<63:56>(v8533)
  t581 = extract<55:48>(v8533)
  t582 = extract<47:40>(v8533)
  t583 = extract<39:32>(v8533)
  t584 = extract<31:24>(v8533)
  t585 = extract<23:16>(v8533)
  t586 = extract<15:8>(v8533)
  t587 = extract<63:56>(v8539)
  t588 = extract<55:48>(v8539)
  t589 = extract<47:40>(v8539)
  t590 = extract<39:32>(v8539)
  t591 = extract<31:24>(v8539)
  t592 = extract<23:16>(v8539)
  t593 = extract<15:8>(v8539)
  t594 = extract<63:56>(v8622)
  t595 = extract<55:48>(v8622)
  t596 = extract<47:40>(v8622)
  t597 = extract<39:32>(v8622)
  t598 = extract<31:24>(v8622)
  t599 = extract<23:16>(v8622)
  t600 = extract<15:8>(v8622)
  t601 = extract<63:56>(v8675)
  t602 = extract<55:48>(v8675)
  t603 = extract<47:40>(v8675)
  t604 = extract<39:32>(v8675)
  t605 = extract<31:24>(v8675)
  t606 = extract<23:16>(v8675)
  t607 = extract<15:8>(v8675)
  t608 = extract<63:56>(v8683)
  t609 = extract<55:48>(v8683)
  t610 = extract<47:40>(v8683)
  t611 = extract<39:32>(v8683)
  t612 = extract<31:24>(v8683)
  t613 = extract<23:16>(v8683)
  t614 = extract<15:8>(v8683)
  t615 = extract<63:56>(v8713)
  t616 = extract<55:48>(v8713)
  t617 = extract<47:40>(v8713)
  t618 = extract<39:32>(v8713)
  t619 = extract<31:24>(v8713)
  t620 = extract<23:16>(v8713)
  t621 = extract<15:8>(v8713)
  t622 = extract<63:56>(v8693)
  t623 = extract<55:48>(v8693)
  t624 = extract<47:40>(v8693)
  t625 = extract<39:32>(v8693)
  t626 = extract<31:24>(v8693)
  t627 = extract<23:16>(v8693)
  t628 = extract<15:8>(v8693)
  t629 = extract<63:56>(v8697)
  t630 = extract<55:48>(v8697)
  t631 = extract<47:40>(v8697)
  t632 = extract<39:32>(v8697)
  t633 = extract<31:24>(v8697)
  t634 = extract<23:16>(v8697)
  t635 = extract<15:8>(v8697)
  t636 = extract<63:56>(v8699)
  t637 = extract<55:48>(v8699)
  t638 = extract<47:40>(v8699)
  t639 = extract<39:32>(v8699)
  t640 = extract<31:24>(v8699)
  t641 = extract<23:16>(v8699)
  t642 = extract<15:8>(v8699)
  t643 = extract<63:56>(v9085)
  t644 = extract<55:48>(v9085)
  t645 = extract<47:40>(v9085)
  t646 = extract<39:32>(v9085)
  t647 = extract<31:24>(v9085)
  t648 = extract<23:16>(v9085)
  t649 = extract<15:8>(v9085)
  t650 = extract<63:56>(v8719)
  t651 = extract<55:48>(v8719)
  t652 = extract<47:40>(v8719)
  t653 = extract<39:32>(v8719)
  t654 = extract<31:24>(v8719)
  t655 = extract<23:16>(v8719)
  t656 = extract<15:8>(v8719)
  t657 = concat(v8847, v8848, v8849, v8850, v8851, v8852, v8853, v8854, v8836, v8837, v8838, v8839, v8840, v8841, v8842, v8843)
  t658 = concat(v8953, v8954, v8955, v8956, v8957, v8958, v8959, v8960, v8915, v8916, v8917, v8918, v8919, v8920, v8921, v8922)
  t659 = concat(v9143, v9144, v9145, v9146, v9147, v9148, v9149, v9150, v9132, v9133, v9134, v9135, v9136, v9137, v9138, v9139)
  t660 = concat(v9165, v9166, v9167, v9168, v9169, v9170, v9171, v9172, v9154, v9155, v9156, v9157, v9158, v9159, v9160, v9161)
  t661 = concat(v9266, v9267, v9268, v9269, v9270, v9271, v9272, v9273, v9247, v9248, v9249, v9250, v9251, v9252, v9253, v9254)
  t662 = concat(v9307, v9308, v9309, v9310, v9311, v9312, v9313, v9314, v9288, v9289, v9290, v9291, v9292, v9293, v9294, v9295)
  t663 = extract<63:56>(v10434)
  t664 = extract<55:48>(v10434)
  t665 = extract<47:40>(v10434)
  t666 = extract<39:32>(v10434)
  t667 = extract<31:24>(v10434)
  t668 = extract<23:16>(v10434)
  t669 = extract<15:8>(v10434)
  t670 = extract<63:56>(v10424)
  t671 = extract<55:48>(v10424)
  t672 = extract<47:40>(v10424)
  t673 = extract<39:32>(v10424)
  t674 = extract<31:24>(v10424)
  t675 = extract<23:16>(v10424)
  t676 = extract<15:8>(v10424)
  t677 = extract<63:56>(v10432)
  t678 = extract<55:48>(v10432)
  t679 = extract<47:40>(v10432)
  t680 = extract<39:32>(v10432)
  t681 = extract<31:24>(v10432)
  t682 = extract<23:16>(v10432)
  t683 = extract<15:8>(v10432)
  t684 = extract<63:56>(v10426)
  t685 = extract<55:48>(v10426)
  t686 = extract<47:40>(v10426)
  t687 = extract<39:32>(v10426)
  t688 = extract<31:24>(v10426)
  t689 = extract<23:16>(v10426)
  t690 = extract<15:8>(v10426)
  t691 = extract<63:56>(v10438)
  t692 = extract<55:48>(v10438)
  t693 = extract<47:40>(v10438)
  t694 = extract<39:32>(v10438)
  t695 = extract<31:24>(v10438)
  t696 = extract<23:16>(v10438)
  t697 = extract<15:8>(v10438)
  t698 = extract<63:56>(v10596)
  t699 = extract<55:48>(v10596)
  t700 = extract<47:40>(v10596)
  t701 = extract<39:32>(v10596)
  t702 = extract<31:24>(v10596)
  t703 = extract<23:16>(v10596)
  t704 = extract<15:8>(v10596)
  t705 = extract<63:56>(v10662)
  t706 = extract<55:48>(v10662)
  t707 = extract<47:40>(v10662)
  t708 = extract<39:32>(v10662)
  t709 = extract<31:24>(v10662)
  t710 = extract<23:16>(v10662)
  t711 = extract<15:8>(v10662)
  t712 = extract<63:56>(v10701)
  t713 = extract<55:48>(v10701)
  t714 = extract<47:40>(v10701)
  t715 = extract<39:32>(v10701)
  t716 = extract<31:24>(v10701)
  t717 = extract<23:16>(v10701)
  t718 = extract<15:8>(v10701)
  t719 = extract<63:56>(v10735)
  t720 = extract<55:48>(v10735)
  t721 = extract<47:40>(v10735)
  t722 = extract<39:32>(v10735)
  t723 = extract<31:24>(v10735)
  t724 = extract<23:16>(v10735)
  t725 = extract<15:8>(v10735)
  t726 = extract<63:56>(v10845)
  t727 = extract<55:48>(v10845)
  t728 = extract<47:40>(v10845)
  t729 = extract<39:32>(v10845)
  t730 = extract<31:24>(v10845)
  t731 = extract<23:16>(v10845)
  t732 = extract<15:8>(v10845)
  t733 = extract<7:0>(v11011)
  t734 = (0x2 * extract<7:0>(v11011))
  t735 = (0x3 * extract<7:0>(v11011))
  t736 = (0x4 * extract<7:0>(v11011))
  t737 = (0x5 * extract<7:0>(v11011))
  t738 = (0x6 * extract<7:0>(v11011))
  t739 = (0x7 * extract<7:0>(v11011))
  t740 = (0x8 * extract<7:0>(v11011))
  t741 = (0x9 * extract<7:0>(v11011))
  t742 = (0xa * extract<7:0>(v11011))
  t743 = (0xb * extract<7:0>(v11011))
  t744 = (0xc * extract<7:0>(v11011))
  t745 = (0xd * extract<7:0>(v11011))
  t746 = (0xe * extract<7:0>(v11011))
  t747 = (0xf * extract<7:0>(v11011))
  t748 = (0x10 * extract<7:0>(v11011))
  t749 = (0x11 * extract<7:0>(v11011))
  t750 = (0x12 * extract<7:0>(v11011))
  t751 = (0x13 * extract<7:0>(v11011))
  t752 = (0x14 * extract<7:0>(v11011))
  t753 = (0x15 * extract<7:0>(v11011))
  t754 = (0x16 * extract<7:0>(v11011))
  t755 = (0x17 * extract<7:0>(v11011))
  t756 = (0x18 * extract<7:0>(v11011))
  t757 = (0x19 * extract<7:0>(v11011))
  t758 = (0x1a * extract<7:0>(v11011))
  t759 = (0x1b * extract<7:0>(v11011))
  t760 = (0x1c * extract<7:0>(v11011))
  t761 = (0x1d * extract<7:0>(v11011))
  t762 = (0x1e * extract<7:0>(v11011))
  t763 = (0x1f * extract<7:0>(v11011))
  t764 = (0x20 * extract<7:0>(v11011))
  t765 = (0x21 * extract<7:0>(v11011))
  t766 = (0x22 * extract<7:0>(v11011))
  t767 = (0x23 * extract<7:0>(v11011))
  t768 = (0x24 * extract<7:0>(v11011))
  t769 = (0x25 * extract<7:0>(v11011))
  t770 = (0x26 * extract<7:0>(v11011))
  t771 = (0x27 * extract<7:0>(v11011))
  t772 = (0x28 * extract<7:0>(v11011))
  t773 = (0x29 * extract<7:0>(v11011))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x140f77982: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1419d37e4: mov rbp, rsp
    rbp = v2783;

    // 0x1419d37ee: mov rsi, qword ptr [r12 + 0xa8]
    rsi = v2315;

    // 0x1419d37fa: mov r13, qword ptr [r12 + 0xf0]
    r13 = v2406;

    // 0x1419d3802: mov rbx, qword ptr [r12 + 0x1a0]
    rbx = v2744;

    // 0x1419d3851: imul rdx, rcx
    rdx = v2892;

    // 0x1419d3886: mov rsi, r13
    rsi = v2818;

    // 0x1419d3889: xor rsi, r8
    rsi = v2948;

    // 0x1419d3890: mov rcx, rsi
    rcx = v2959;

    // 0x1419d3897: mov rdi, rsi
    rdi = v2959;

    // 0x1419d38ae: mov r10, r13
    r10 = v2818;

    // 0x1419d38b1: xor r10, r9
    r10 = v2995;

    // 0x1419d38b8: mov rcx, r10
    rcx = v3006;

    // 0x1419d38bf: mov rax, r10
    rax = v3006;

    // 0x1419d38d7: mov rsi, rax
    rsi = v3046;

    // 0x1419d38fe: mov r8, r13
    r8 = v2818;

    // 0x1419d3901: xor r8, rdi
    r8 = v3099;

    // 0x1419d3908: mov rcx, r8
    rcx = v3110;

    // 0x1419d390f: mov r9, r8
    r9 = v3110;

    // 0x1419d3951: mov r8, r13
    r8 = v2818;

    // 0x1419d3954: xor r8, rdi
    r8 = v3208;

    // 0x1419d395b: mov rcx, r8
    rcx = v3219;

    // 0x1419d3962: mov r9, r8
    r9 = v3219;

    // 0x1419d3997: mov rax, qword ptr [r12 + 0x150]
    rax = v2403;

    // 0x1419d39a9: mov r9, rax
    r9 = v3316;

    // 0x1419d39ac: xor r9, r8
    r9 = t1;

    // 0x1419d39af: imul r9, r8
    r9 = t2;

    // 0x1419d39b3: mov rcx, r9
    rcx = v3329;

    // 0x1419d39b6: shr rcx, 0x3c
    rcx = t3;

    // 0x1419d39ba: mov rdi, r9
    rdi = v3329;

    // 0x1419d39bd: shr rdi, 0x20
    rdi = t4;

    // 0x1419d39c1: shr rdi, cl
    rdi = t5;

    // 0x1419d39ce: mov r11, rax
    r11 = v3316;

    // 0x1419d39d1: xor r11, r10
    r11 = t6;

    // 0x1419d39d4: imul r11, r10
    r11 = t7;

    // 0x1419d39d8: mov rcx, r11
    rcx = v3369;

    // 0x1419d39db: shr rcx, 0x3c
    rcx = t8;

    // 0x1419d39df: mov r14, r11
    r14 = v3369;

    // 0x1419d39e2: shr r14, 0x20
    r14 = t9;

    // 0x1419d39e6: shr r14, cl
    r14 = t10;

    // 0x1419d39e9: xor rdi, r9
    rdi = t11;

    // 0x1419d39ec: imul rdi, r8
    rdi = t12;

    // 0x1419d39f0: xor r14, r11
    r14 = t13;

    // 0x1419d39f3: imul r14, r10
    r14 = t14;

    // 0x1419d39f7: xor rdi, r14
    rdi = t15;

    // 0x1419d3a04: xor r8, rdi
    r8 = t16;

    // 0x1419d3a15: mov r9, rax
    r9 = v3316;

    // 0x1419d3a18: xor r9, rdi
    r9 = t17;

    // 0x1419d3a1b: imul r9, rdi
    r9 = t18;

    // 0x1419d3a1f: mov rcx, r9
    rcx = v3458;

    // 0x1419d3a22: shr rcx, 0x3c
    rcx = t19;

    // 0x1419d3a26: mov r10, r9
    r10 = v3458;

    // 0x1419d3a29: shr r10, 0x20
    r10 = t20;

    // 0x1419d3a2d: shr r10, cl
    r10 = t21;

    // 0x1419d3a30: xor r10, r9
    r10 = t22;

    // 0x1419d3a33: imul r10, rdi
    r10 = t23;

    // 0x1419d3a37: xor r10, r14
    r10 = t24;

    // 0x1419d3a4b: xor rcx, r10
    rcx = t25;

    // 0x1419d3a57: or rcx, r8
    rcx = t26;

    // 0x1419d3a5a: sete r8b
    r8 = t27;

    // 0x1419d3a68: xor rax, r9
    rax = t28;

    // 0x1419d3a6b: imul rax, r9
    rax = t29;

    // 0x1419d3a6f: mov rcx, rax
    rcx = v3554;

    // 0x1419d3a72: shr rcx, 0x3c
    rcx = t30;

    // 0x1419d3a76: mov r11, rax
    r11 = v3554;

    // 0x1419d3a79: shr r11, 0x20
    r11 = t31;

    // 0x1419d3a7d: shr r11, cl
    r11 = t32;

    // 0x1419d3a80: xor r11, rax
    r11 = t33;

    // 0x1419d3a83: imul r11, r9
    r11 = t34;

    // 0x1419d3a87: and r8b, sil
    r8 = t35;

    // 0x1419d3a8a: xor r11, r14
    r11 = t36;

    // 0x1419d3aa0: sete r9b
    r9 = t37;

    // 0x1419d3aa4: movzx ecx, r8b
    rcx = t38;

    // 0x1419d3aa8: and r9d, ecx
    r9 = t39;

    // 0x1419d3aab: mov rax, r9
    rax = v3627;

    // 0x1419d3abf: mov r9, r13
    r9 = v2818;

    // 0x1419d3ac2: xor r9, r8
    r9 = v3647;

    // 0x1419d3ac9: mov rcx, r9
    rcx = v3658;

    // 0x1419d3ad0: mov r11, r9
    r11 = v3658;

    // 0x1419d3ae4: mov r14, r13
    r14 = v2818;

    // 0x1419d3ae7: xor r14, r10
    r14 = v3687;

    // 0x1419d3aee: mov rcx, r14
    rcx = v3698;

    // 0x1419d3af9: mov r12, r14
    r12 = v3698;

    // 0x1419d3b2b: mov r10, r13
    r10 = v2818;

    // 0x1419d3b2e: xor r10, r8
    r10 = v3776;

    // 0x1419d3b35: mov rcx, r10
    rcx = v3787;

    // 0x1419d3b3c: mov r14, r10
    r14 = v3787;

    // 0x1419d3b60: mov rsi, qword ptr [rbp - 0x98]
    rsi = v2839;

    // 0x1419d3b7b: mov r14, r13
    r14 = v2818;

    // 0x1419d3b7e: xor r14, r10
    r14 = v3863;

    // 0x1419d3b85: mov rcx, r14
    rcx = v3874;

    // 0x1419d3b8c: mov r12, r14
    r12 = v3874;

    // 0x1419d3bd0: mov rdi, rcx
    rdi = v3962;

    // 0x1419d3bd3: mov r9, qword ptr [rbp - 0x70]
    r9 = v2935;

    // 0x1419d3bd7: or rdi, r9
    rdi = v3975;

    // 0x1419d3bec: or rcx, qword ptr [rbp - 0x18]
    rcx = v3997;

    // 0x1419d3bf4: or rcx, qword ptr [rbp - 0x20]
    rcx = v4017;

    // 0x1419d3bf8: or rcx, r10
    rcx = v4024;

    // 0x1419d3bfb: or rdi, rax
    rdi = t40;

    // 0x1419d3bfe: or rdi, rcx
    rdi = t41;

    // 0x1419d3c0b: imul rcx, rdi
    rcx = t42;

    // 0x1419d3c19: add rdi, rcx
    rdi = t43;

    // 0x1419d3c1c: mov rcx, qword ptr [rbp - 0x48]
    rcx = v2673;

    // 0x1419d3c20: imul rdi, qword ptr [rcx + 0x158]
    rdi = t44;

    // 0x1419d3c2f: mov rdi, qword ptr [rcx]
    rdi = v2710;

    // 0x1419d3c39: mov rax, qword ptr [rcx + 8]
    rax = v2048;

    // 0x1419d3c44: mov rax, qword ptr [rcx + 0x30]
    rax = v2050;

    // 0x1419d3c4f: mov rax, qword ptr [rcx + 0x50]
    rax = v2054;

    // 0x1419d3c5a: mov rax, qword ptr [rcx + 0x88]
    rax = v2058;

    // 0x1419d3c65: mov r12, qword ptr [rcx + 0xc0]
    r12 = v2390;

    // 0x1419d3c73: mov rdi, qword ptr [rcx + 0x100]
    rdi = v2055;

    // 0x1419d3c7e: mov rax, qword ptr [rcx + 0x170]
    rax = v2049;

    // 0x1419d3c89: mov r8, qword ptr [rcx + 0x198]
    r8 = v2729;

    // 0x1419d3ca8: mov rdi, qword ptr [rbp - 0x30]
    rdi = v2805;

    // 0x1419d3cac: mov rdx, rdi
    rdx = v4222;

    // 0x1419d3ce3: imul rcx, rsi
    rcx = v4244;

    // 0x1419d3cfb: mov r10, rdi
    r10 = v4222;

    // 0x1419d3d2b: imul rdi, rdx
    rdi = v4334;

    // 0x1419d3d55: imul r8, rsi
    r8 = v4403;

    // 0x1419d3d66: mov r9, rbx
    r9 = v2820;

    // 0x1419d3d89: imul r8, rsi
    r8 = v4469;

    // 0x1419d3db8: mov r8, r13
    r8 = v2818;

    // 0x1419d3dbb: xor r8, rdi
    r8 = v4520;

    // 0x1419d3dc2: mov rcx, r8
    rcx = v4531;

    // 0x1419d3dc9: mov rdx, r8
    rdx = v4531;

    // 0x1419d3de0: mov r14, r13
    r14 = v2818;

    // 0x1419d3de3: xor r14, rbx
    r14 = v4567;

    // 0x1419d3dea: mov rcx, r14
    rcx = v4578;

    // 0x1419d3df1: mov r8, r14
    r8 = v4578;

    // 0x1419d3e13: mov r14, r13
    r14 = v2818;

    // 0x1419d3e16: xor r14, rbx
    r14 = v4629;

    // 0x1419d3e1d: mov rcx, r14
    rcx = v4640;

    // 0x1419d3e24: mov r12, r14
    r12 = v4640;

    // 0x1419d3e5c: mov r14, r13
    r14 = v2818;

    // 0x1419d3e5f: xor r14, rbx
    r14 = v4706;

    // 0x1419d3e66: mov rcx, r14
    rcx = v4717;

    // 0x1419d3e6d: mov r12, r14
    r12 = v4717;

    // 0x1419d3ea0: mov r14, r13
    r14 = v2818;

    // 0x1419d3ea3: xor r14, r8
    r14 = v4789;

    // 0x1419d3eaa: mov rcx, r14
    rcx = v4800;

    // 0x1419d3eb1: mov r12, r14
    r12 = v4800;

    // 0x1419d3ef0: sub rdi, rdx
    rdi = v4897;

    // 0x1419d3efa: imul rdi, rcx
    rdi = v4907;

    // 0x1419d3efe: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v3177;

    // 0x1419d3f11: mov r10, qword ptr [rbp - 0x40]
    r10 = v3290;

    // 0x1419d3f26: mov r8, r13
    r8 = v2818;

    // 0x1419d3f29: xor r8, rax
    r8 = v4959;

    // 0x1419d3f30: mov rcx, r8
    rcx = v4970;

    // 0x1419d3f37: mov rsi, r8
    rsi = v4970;

    // 0x1419d3f53: add rdi, rdx
    rdi = v4915;

    // 0x1419d3f56: mov rax, rsi
    rax = v5010;

    // 0x1419d3f6d: add rsi, rdi
    rsi = v5028;

    // 0x1419d3f91: mov rdx, qword ptr [rbp - 0x38]
    rdx = v3316;

    // 0x1419d3f95: xor rcx, rdx
    rcx = t45;

    // 0x1419d3fa6: xor rdx, rdi
    rdx = t46;

    // 0x1419d3fa9: imul rdx, rdi
    rdx = t47;

    // 0x1419d3fad: mov rcx, rdx
    rcx = v5127;

    // 0x1419d3fb0: shr rcx, 0x3c
    rcx = t48;

    // 0x1419d3fb4: mov rax, rdx
    rax = v5127;

    // 0x1419d3fb7: shr rax, 0x20
    rax = t49;

    // 0x1419d3fbb: shr rax, cl
    rax = t50;

    // 0x1419d3fbe: xor rax, rdx
    rax = t51;

    // 0x1419d3fc1: imul rax, rdi
    rax = t52;

    // 0x1419d3fc5: xor rax, qword ptr [rbp - 0xe0]
    rax = t53;

    // 0x1419d3fd9: mov r10, qword ptr [rbp - 0xc0]
    r10 = v3962;

    // 0x1419d3fe0: imul rdx, r10
    rdx = v5176;

    // 0x1419d3fe4: mov rdi, rax
    rdi = v5167;

    // 0x1419d3fe7: sub rdi, rsi
    rdi = t54;

    // 0x1419d3fea: sub rdi, rdx
    rdi = t55;

    // 0x1419d3ff7: mov r12, r13
    r12 = v2818;

    // 0x1419d3ffa: mov r14, r13
    r14 = v2818;

    // 0x1419d3ffd: xor r14, r8
    r14 = v5208;

    // 0x1419d4004: mov rcx, r14
    rcx = v5221;

    // 0x1419d400b: mov r15, r14
    r15 = v5221;

    // 0x1419d401f: add rcx, rdi
    rcx = t56;

    // 0x1419d402c: mov r8, qword ptr [rbp - 0xb8]
    r8 = v3627;

    // 0x1419d4033: imul rcx, r8
    rcx = t57;

    // 0x1419d4037: lea rdi, [rdx + rcx]
    rdi = t58;

    // 0x1419d403b: add rdi, rsi
    rdi = t59;

    // 0x1419d4044: sub r15, rcx
    r15 = t60;

    // 0x1419d4051: sub rcx, rdi
    rcx = t61;

    // 0x1419d4054: mov r11, qword ptr [rbp - 0xc8]
    r11 = v3997;

    // 0x1419d405b: imul rcx, r11
    rcx = v5320;

    // 0x1419d405f: sub r15, rcx
    r15 = t62;

    // 0x1419d406c: add rdx, r15
    rdx = t63;

    // 0x1419d406f: add rdi, qword ptr [rbp - 0x88]
    rdi = t64;

    // 0x1419d4076: add rdi, rcx
    rdi = t65;

    // 0x1419d4083: add r13, rdi
    r13 = t66;

    // 0x1419d4086: mov rbx, qword ptr [rbp - 0x68]
    rbx = v3944;

    // 0x1419d408e: add r13, rdx
    r13 = v5370;

    // 0x1419d4095: mov rcx, qword ptr [rbp - 0x28]
    rcx = v3086;

    // 0x1419d409d: mov r14, qword ptr [rbp - 0xd0]
    r14 = v3979;

    // 0x1419d40a8: or r14, rcx
    r14 = v5414;

    // 0x1419d40b8: sub rcx, r12
    rcx = v5430;

    // 0x1419d40d6: mov rdx, qword ptr [rbp - 8]
    rdx = v5010;

    // 0x1419d40dd: imul rdi, r10
    rdi = v5470;

    // 0x1419d40e5: sub rax, rdx
    rax = t67;

    // 0x1419d40e8: sub rax, rdi
    rax = t68;

    // 0x1419d40f5: add rdx, rax
    rdx = t69;

    // 0x1419d40f8: or r14, r8
    r14 = t70;

    // 0x1419d40fb: imul r15, r10
    r15 = v5458;

    // 0x1419d4114: imul rdi, r8
    rdi = t71;

    // 0x1419d4118: imul rdx, r8
    rdx = t72;

    // 0x1419d4120: or r8, r10
    r8 = t73;

    // 0x1419d4123: mov rax, qword ptr [rbp - 0x80]
    rax = v4163;

    // 0x1419d4127: mov rsi, qword ptr [rbp - 0xd8]
    rsi = v4098;

    // 0x1419d412e: sub rax, rsi
    rax = t74;

    // 0x1419d4131: mov r10, qword ptr [rbp - 0x30]
    r10 = v4879;

    // 0x1419d4135: imul rax, r10
    rax = v5585;

    // 0x1419d4143: imul rdx, rsi
    rdx = t75;

    // 0x1419d4147: sub rdx, rax
    rdx = t76;

    // 0x1419d414a: mov r12, qword ptr [rbp - 0x40]
    r12 = v4941;

    // 0x1419d4152: mov rcx, qword ptr [rbp - 0x108]
    rcx = v2871;

    // 0x1419d4159: sub rcx, rsi
    rcx = t77;

    // 0x1419d415c: sub rcx, rax
    rcx = t78;

    // 0x1419d415f: add rax, rdx
    rax = v5595;

    // 0x1419d4162: sub rcx, rdx
    rcx = v5629;

    // 0x1419d4165: lea rdx, [rax + rsi]
    rdx = t79;

    // 0x1419d4169: neg rax
    rax = t80;

    // 0x1419d416c: mov rsi, rax
    rsi = v5655;

    // 0x1419d416f: imul rsi, r8
    rsi = t81;

    // 0x1419d4173: add rdx, rsi
    rdx = t82;

    // 0x1419d4176: sub rcx, rsi
    rcx = t83;

    // 0x1419d4179: sub rax, rsi
    rax = t84;

    // 0x1419d417c: imul rcx, r11
    rcx = v5677;

    // 0x1419d4180: add rdx, rcx
    rdx = t85;

    // 0x1419d4183: sub rax, rcx
    rax = t86;

    // 0x1419d418a: add rax, rdx
    rax = v5697;

    // 0x1419d418d: mov rcx, qword ptr [rbp - 0x48]
    rcx = v2673;

    // 0x1419d4198: mov r13, rcx
    r13 = v5725;

    // 0x1419d41a9: mov r9, qword ptr [rbp - 0xb0]
    r9 = v4111;

    // 0x1419d41b0: imul rdx, r9
    rdx = t87;

    // 0x1419d41b4: mov rcx, r14
    rcx = v5519;

    // 0x1419d41b7: imul rcx, r9
    rcx = t88;

    // 0x1419d41c5: mov r14, rcx
    r14 = v5763;

    // 0x1419d41c8: imul r14, rsi
    r14 = t89;

    // 0x1419d41cc: add r14, rdx
    r14 = t90;

    // 0x1419d41cf: imul rcx, rax
    rcx = t91;

    // 0x1419d41d7: imul rax, r9
    rax = t92;

    // 0x1419d41db: imul r9, rsi
    r9 = t93;

    // 0x1419d41df: mov rsi, qword ptr [rbp - 0x78]
    rsi = v4137;

    // 0x1419d41e3: add rax, rsi
    rax = t94;

    // 0x1419d41e6: add rax, rcx
    rax = t95;

    // 0x1419d41e9: add r9, rcx
    r9 = t96;

    // 0x1419d41ec: imul rax, r11
    rax = v5807;

    // 0x1419d41f0: mov rcx, r11
    rcx = v5328;

    // 0x1419d41f3: add r14, rax
    r14 = t97;

    // 0x1419d41f6: sub r9, rax
    r9 = t98;

    // 0x1419d41fd: add r9, r14
    r9 = v5829;

    // 0x1419d4204: mov r11, qword ptr [rbp - 0x60]
    r11 = v5210;

    // 0x1419d420b: mov r9, rsi
    r9 = v5797;

    // 0x1419d420e: sub rdx, rsi
    rdx = t99;

    // 0x1419d4211: mov rsi, r10
    rsi = v5593;

    // 0x1419d4214: imul rdx, r10
    rdx = v5874;

    // 0x1419d4222: imul rax, r9
    rax = t100;

    // 0x1419d4226: sub rax, rdx
    rax = t101;

    // 0x1419d422d: add rax, rdx
    rax = v5884;

    // 0x1419d4230: mov rdx, qword ptr [rbp - 0x90]
    rdx = v4441;

    // 0x1419d4241: or r10, qword ptr [rbp - 0x70]
    r10 = v2935;

    // 0x1419d424f: mov rdx, rsi
    rdx = v5882;

    // 0x1419d4252: imul r9, rsi
    r9 = v5934;

    // 0x1419d4256: mov r14, rsi
    r14 = v5882;

    // 0x1419d4263: imul rdx, rsi
    rdx = v5944;

    // 0x1419d4267: mov rsi, rdx
    rsi = v5946;

    // 0x1419d426a: mov rdx, qword ptr [rbp - 0x50]
    rdx = v4271;

    // 0x1419d426e: sub rdx, r11
    rdx = v5952;

    // 0x1419d4274: sub rdx, rdi
    rdx = t102;

    // 0x1419d4277: imul rdx, rcx
    rdx = v5970;

    // 0x1419d427f: mov rdx, qword ptr [rbp - 0x58]
    rdx = v4176;

    // 0x1419d4283: mov rbx, qword ptr [rbp - 0x10]
    rbx = v5100;

    // 0x1419d4287: sub rdx, rbx
    rdx = t103;

    // 0x1419d428e: mov r15, r12
    r15 = v5613;

    // 0x1419d4291: or r10, r12
    r10 = v5613;

    // 0x1419d4294: or r10, r8
    r10 = v5574;

    // 0x1419d4297: imul r10, rdx
    r10 = t104;

    // 0x1419d429b: mov r12, qword ptr [rbp - 0xf0]
    r12 = v4124;

    // 0x1419d42a2: sub r12, rbx
    r12 = t105;

    // 0x1419d42a5: sub r12, r10
    r12 = t106;

    // 0x1419d42a8: imul r12, rcx
    r12 = v6046;

    // 0x1419d42bd: sub rsi, r11
    rsi = v5950;

    // 0x1419d42cd: imul r13, r8
    r13 = t107;

    // 0x1419d42d1: sub rsi, r13
    rsi = t108;

    // 0x1419d42de: add rdx, rsi
    rdx = t109;

    // 0x1419d42e1: imul rdx, rcx
    rdx = v6104;

    // 0x1419d42e5: mov rbx, qword ptr [rbp - 0x68]
    rbx = v3944;

    // 0x1419d42e9: or rcx, rbx
    rcx = v5827;

    // 0x1419d42ec: or rcx, r8
    rcx = t110;

    // 0x1419d42ef: mov r8, qword ptr [rbp - 0x78]
    r8 = v4137;

    // 0x1419d42f3: add r8, rax
    r8 = t111;

    // 0x1419d42f6: neg rax
    rax = t112;

    // 0x1419d42f9: imul rax, rcx
    rax = t113;

    // 0x1419d42fd: add rax, r8
    rax = t114;

    // 0x1419d4300: mov r8, qword ptr [rbp - 0x48]
    r8 = v2673;

    // 0x1419d430b: add rdi, qword ptr [rbp - 0x18]
    rdi = t115;

    // 0x1419d430f: add rdi, qword ptr [rbp - 0x50]
    rdi = t116;

    // 0x1419d4313: mov rax, qword ptr [rbp - 0x60]
    rax = v5210;

    // 0x1419d4317: add rax, rdi
    rax = v6183;

    // 0x1419d431a: neg rdi
    rdi = t117;

    // 0x1419d4321: add rdi, rax
    rdi = v6193;

    // 0x1419d432b: or r14, r15
    r14 = v5942;

    // 0x1419d432e: or r14, rcx
    r14 = t118;

    // 0x1419d4331: mov rax, qword ptr [rbp - 0x80]
    rax = v4163;

    // 0x1419d4335: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v4189;

    // 0x1419d433c: sub rax, rcx
    rax = t119;

    // 0x1419d433f: imul r14, rax
    r14 = t120;

    // 0x1419d4343: add r14, rcx
    r14 = t121;

    // 0x1419d434d: mov rax, qword ptr [rbp - 0x100]
    rax = v4070;

    // 0x1419d435b: mov rax, qword ptr [rbp - 0x10]
    rax = v5100;

    // 0x1419d435f: add rax, r10
    rax = t122;

    // 0x1419d4362: mov rcx, qword ptr [rbp - 0x58]
    rcx = v5997;

    // 0x1419d4366: sub rcx, r10
    rcx = t123;

    // 0x1419d4369: add rax, r12
    rax = t124;

    // 0x1419d436c: sub rcx, r12
    rcx = t125;

    // 0x1419d4373: add rcx, rax
    rcx = v6314;

    // 0x1419d437d: mov rax, qword ptr [rbp - 8]
    rax = v5010;

    // 0x1419d438c: mov rcx, rax
    rcx = v6363;

    // 0x1419d439c: add rax, qword ptr [rbp - 0x20]
    rax = t126;

    // 0x1419d43a7: mov r12, r8
    r12 = v6162;

    // 0x1419d43aa: sub rsi, rdx
    rsi = t127;

    // 0x1419d43b7: add rax, rsi
    rax = t128;

    // 0x1419d43c5: add r9, r11
    r9 = v6426;

    // 0x1419d43c8: add r9, r13
    r9 = t129;

    // 0x1419d43cb: add r9, rdx
    r9 = t130;

    // 0x1419d43ce: add r9, rax
    r9 = v6450;

    // 0x1419d43db: add rax, r9
    rax = t131;

    // 0x1419d43de: add rax, qword ptr [rbp - 0x38]
    rax = t132;

    // 0x1419d43e9: pop rbp
    rbp = v2057;

    // 0x14040baea: mov rsp, r12
    rsp = v6402;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v5717;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v5849;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v2054;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v6154;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v2051;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v6213;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v6262;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v6281;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v6334;

    // 0x14038d2f8: pop rax
    rax = v6542;

    // 0x14038d313: pop rax
    rax = v6810;

    // 0x14038d3d5: pop rbx
    rbx = v6560;

    // 0x14038d3d6: pop rax
    rax = v6857;

    // 0x14021fee5: mov rax, qword ptr [r12 + 0xb8]
    rax = v6919;

    // 0x14038efbe: mov rbx, qword ptr [r12 + 0x198]
    rbx = v7235;

    // 0x14038efcd: mov rsp, r12
    rsp = v7202;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    zmm0 = t133;
    zmm0 = t134;
    zmm0 = t135;
    zmm0 = t136;
    zmm0 = t137;
    zmm0 = t138;
    zmm0 = t139;
    zmm0 = t140;
    zmm0 = t141;
    zmm0 = t142;

    // 0x14038f004: mov r12, rsp
    r12 = v7275;

    // 0x140ed4edd: mov rcx, qword ptr [r12]
    rcx = v6510;

    // 0x140ed4ee1: mov rdx, qword ptr [r12 + 0x48]
    rdx = v6522;

    // 0x140ed4ee6: mov rsi, qword ptr [r12 + 0x80]
    rsi = v6530;

    // 0x140ed4efe: mov r8, qword ptr [r12 + 0x118]
    r8 = v6552;

    // 0x140ed4f06: mov r9, qword ptr [r12 + 0x148]
    r9 = v6932;

    // 0x140ed4f0e: mov r10, qword ptr [r12 + 0x150]
    r10 = v6562;

    // 0x14042d442: mov rbp, qword ptr [r12 + 0x190]
    rbp = v8407;

    // 0x140080a06: mov rbp, rsp
    rbp = v8446;

    // 0x140080a0a: mov r8, qword ptr [r12 + 0xa0]
    r8 = v8377;

    // 0x140080a1a: mov rcx, qword ptr [r12 + 0x168]
    rcx = v6566;

    // 0x140080a22: mov rdx, qword ptr [r12 + 0x190]
    rdx = v8431;

    // 0x140080a3f: xor rsi, rcx
    rsi = t143;

    // 0x140080a59: cmove r11, r8
    r11 = v8480;

    // 0x140080a5d: cmovne r10, qword ptr [r12]
    r10 = v8509;

    // 0x140080a62: mov r8, qword ptr [r12 + 0x28]
    r8 = v6516;

    // 0x140080a67: mov rbx, qword ptr [r12 + 0x80]
    rbx = v6530;

    // 0x140080a6f: cmove rbx, r8
    rbx = v8529;

    // 0x140080a73: cmovne rdx, qword ptr [r12 + 0xe8]
    rdx = v8478;

    // 0x140080a7c: mov r14, qword ptr [r12 + 0x148]
    r14 = v6932;

    // 0x140080a84: cmove r14, rcx
    r14 = v8476;

    // 0x140080a91: cmovne r9, r8
    r9 = v8552;

    // 0x140080ac2: cmovne rsi, rcx
    rsi = v8492;

    // 0x140080ace: cmovne rax, rdi
    rax = v8501;

    // 0x140080ad6: pop rbp
    rbp = v8429;

    // 0x1403fe230: mov rsp, r12
    rsp = v8250;

    // 0x14038d3d8: mov rcx, qword ptr [rsp + 8]
    rcx = v8527;

    // 0x14038d3e8: mov r8, qword ptr [rsp + 0x30]
    r8 = v8554;

    // 0x14038d3f8: mov r14, qword ptr [rsp + 0x50]
    r14 = v6522;

    // 0x14038d40d: mov rsi, qword ptr [rsp + 0x88]
    rsi = v8533;

    // 0x14038d437: mov r9, qword ptr [rsp + 0xe8]
    r9 = v6540;

    // 0x14038d43f: mov rax, qword ptr [rsp + 0xf0]
    rax = v8535;

    // 0x14038d447: mov r13, qword ptr [rsp + 0xf8]
    r13 = v6544;

    // 0x14038d44f: mov r15, qword ptr [rsp + 0x100]
    r15 = v6546;

    // 0x14038d468: mov rbp, qword ptr [rsp + 0x120]
    rbp = v8340;

    // 0x14038d489: mov rbx, qword ptr [rsp + 0x150]
    rbx = v8539;

    // 0x14038d4a1: mov rdx, qword ptr [rsp + 0x170]
    rdx = v8622;

    // 0x14038d2f8: pop rax
    rax = v8695;

    // 0x14038d313: pop rax
    rax = v8963;

    // 0x14038d3d5: pop rbx
    rbx = v8713;

    // 0x14038d3d6: pop rax
    rax = v9010;

    // 0x14189ddb2: mov rax, qword ptr [r12 + 0xb8]
    rax = v9072;

    // 0x14038efbe: mov rbx, qword ptr [r12 + 0x198]
    rbx = v9388;

    // 0x14038efcd: mov rsp, r12
    rsp = v9355;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    zmm0 = t144;
    zmm0 = t145;
    zmm0 = t146;
    zmm0 = t147;
    zmm0 = t148;
    zmm0 = t149;

    // 0x14038f004: mov r12, rsp
    r12 = v9428;

    // 0x141d0f85d: mov r9, qword ptr [r12 + 0x48]
    r9 = v8675;

    // 0x141d0f862: mov r10, qword ptr [r12 + 0x80]
    r10 = v8683;

    // 0x141d0f87a: mov r11, qword ptr [r12 + 0xf0]
    r11 = v8697;

    // 0x141d0f882: mov rbx, qword ptr [r12 + 0xf8]
    rbx = v8699;

    // 0x141d0f892: mov r15, qword ptr [r12 + 0x148]
    r15 = v9085;

    // 0x141d0f8a2: mov rdx, qword ptr [r12 + 0x168]
    rdx = v8719;

    // 0x141d0f8fe: xor rsi, rdx
    rsi = t150;

    // 0x141d0f943: xor rsi, rdx
    rsi = t151;

    // 0x141d0f964: xor rcx, rdx
    rcx = t152;

    // 0x14130e962: mov rax, qword ptr [r12 + 0xa0]
    rax = v10625;

    // 0x14130e97a: mov rsi, qword ptr [r12 + 0x148]
    rsi = v10701;

    // 0x14045d391: mov rsp, r12
    rsp = v10399;

    // 0x14038d3d8: mov rcx, qword ptr [rsp + 8]
    rcx = v10735;

    // 0x14038d3dd: movups xmm2, xmmword ptr [rsp + 0x10]
    zmm2 = 0x0;

    // 0x14038d3e2: movups xmm12, xmmword ptr [rsp + 0x20]
    zmm12 = 0x0;

    // 0x14038d3ed: movups xmm9, xmmword ptr [rsp + 0x38]
    zmm9 = 0x0;

    // 0x14038d3f3: mov r12, qword ptr [rsp + 0x48]
    r12 = v10581;

    // 0x14038d3f8: mov r14, qword ptr [rsp + 0x50]
    r14 = v10596;

    // 0x14038d3fd: movups xmm3, xmmword ptr [rsp + 0x58]
    zmm3 = 0x0;

    // 0x14038d402: movups xmm8, xmmword ptr [rsp + 0x68]
    zmm8 = 0x0;

    // 0x14038d408: movups xmm5, xmmword ptr [rsp + 0x78]
    zmm5 = 0x0;

    // 0x14038d415: movups xmm15, xmmword ptr [rsp + 0x98]
    zmm15 = 0x0;

    // 0x14038d41e: movups xmm7, xmmword ptr [rsp + 0xb0]
    zmm7 = 0x0;

    // 0x14038d426: movups xmm14, xmmword ptr [rsp + 0xc8]
    zmm14 = 0x0;

    // 0x14038d42f: movups xmm6, xmmword ptr [rsp + 0xd8]
    zmm6 = 0x0;

    // 0x14038d437: mov r9, qword ptr [rsp + 0xe8]
    r9 = v8693;

    // 0x14038d447: mov r13, qword ptr [rsp + 0xf8]
    r13 = 0x2000000;

    // 0x14038d44f: mov r15, qword ptr [rsp + 0x100]
    r15 = v10662;

    // 0x14038d457: mov r11, qword ptr [rsp + 0x108]
    r11 = 0x0;

    // 0x14038d45f: movups xmm11, xmmword ptr [rsp + 0x110]
    zmm11 = 0x0;

    // 0x14038d468: mov rbp, qword ptr [rsp + 0x120]
    rbp = v10680;

    // 0x14038d470: mov r10, qword ptr [rsp + 0x128]
    r10 = 0x0;

    // 0x14038d478: movups xmm4, xmmword ptr [rsp + 0x130]
    zmm4 = 0x0;

    // 0x14038d480: movups xmm10, xmmword ptr [rsp + 0x140]
    zmm10 = 0x0;

    // 0x14038d489: mov rbx, qword ptr [rsp + 0x150]
    rbx = v10701;

    // 0x14038d499: movups xmm0, xmmword ptr [rsp + 0x160]
    zmm0 = 0x0;

    // 0x14038d4a1: mov rdx, qword ptr [rsp + 0x170]
    rdx = v10733;

    // 0x14038d4a9: movups xmm1, xmmword ptr [rsp + 0x178]
    zmm1 = 0x0;

    // 0x14038d4b1: movups xmm13, xmmword ptr [rsp + 0x188]
    zmm13 = 0x0;

    // 0x1401b0885: mov rsi, rdx
    rsi = v10851;

    // 0x1401b0888: mov rdi, rcx
    rdi = v10795;

    // 0x1401b0895: mov rdx, rcx
    rdx = v10795;

    // 0x1401b0898: imul rdx, rax
    rdx = t153;

    // 0x1401b089c: mov rbx, rdx
    rbx = v10925;

    // 0x1401b089f: shr rbx, 0x20
    rbx = t154;

    // 0x1401b08a3: mov rcx, rdx
    rcx = v10925;

    // 0x1401b08a6: shr rcx, 0x3c
    rcx = t155;

    // 0x1401b08aa: shr rbx, cl
    rbx = t156;

    // 0x1401b08ad: xor rbx, rdx
    rbx = t157;

    // 0x1401b08b0: imul rbx, rax
    rbx = t158;

    // 0x1401b08b4: xor rbx, rdi
    rbx = t159;

    // 0x1401b08c1: imul rax, rbx
    rax = t160;

    // 0x1401b08cf: xor rcx, rdi
    rcx = t161;

    // 0x1401b08d2: xor rcx, rax
    rcx = t162;

    // 0x1401b08df: imul rax, rbx
    rax = t163;

    // 0x1401b08ed: xor r8, rax
    r8 = t164;

    // 0x1401b08fa: imul rax, rbx
    rax = t165;

    // 0x1401b0905: sub r9, rax
    r9 = t166;

    // 0x1401b0908: xor edx, edx
    rdx = 0x0;

    // 0x1401b090a: call r9
    rsp = 0x7fff001fedf8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t167;
    *(uint8_t*)0x7fff001fee4e = t168;
    *(uint8_t*)0x7fff001fee4d = t169;
    *(uint8_t*)0x7fff001fee4c = t170;
    *(uint8_t*)0x7fff001fee4b = t171;
    *(uint8_t*)0x7fff001fee4a = t172;
    *(uint8_t*)0x7fff001fee49 = t173;
    *(uint64_t*)0x7fff001fee48 = v2048;

    // 0x14038d073: mov qword ptr [rsp + 0x38], r8
    *(uint8_t*)0x7fff001fee77 = t174;
    *(uint8_t*)0x7fff001fee76 = t175;
    *(uint8_t*)0x7fff001fee75 = t176;
    *(uint8_t*)0x7fff001fee74 = t177;
    *(uint8_t*)0x7fff001fee73 = t178;
    *(uint8_t*)0x7fff001fee72 = t179;
    *(uint8_t*)0x7fff001fee71 = t180;
    *(uint64_t*)0x7fff001fee70 = v2050;

    // 0x14038d078: movups xmmword ptr [rsp + 0x40], xmm9
    *(uint128_t*)0x7fff001fee78 = 0x0;

    // 0x14038d07e: mov qword ptr [rsp + 0x50], r12
    *(uint64_t*)0x7fff001fee88 = 0x600000000400;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t181;
    *(uint8_t*)0x7fff001fee96 = t182;
    *(uint8_t*)0x7fff001fee95 = t183;
    *(uint8_t*)0x7fff001fee94 = t184;
    *(uint8_t*)0x7fff001fee93 = t185;
    *(uint8_t*)0x7fff001fee92 = t186;
    *(uint8_t*)0x7fff001fee91 = t187;
    *(uint64_t*)0x7fff001fee90 = v2054;

    // 0x14038d09b: mov qword ptr [rsp + 0x90], rsi
    *(uint8_t*)0x7fff001feecf = t188;
    *(uint8_t*)0x7fff001feece = t189;
    *(uint8_t*)0x7fff001feecd = t190;
    *(uint8_t*)0x7fff001feecc = t191;
    *(uint8_t*)0x7fff001feecb = t192;
    *(uint8_t*)0x7fff001feeca = t193;
    *(uint8_t*)0x7fff001feec9 = t194;
    *(uint64_t*)0x7fff001feec8 = v2058;

    // 0x14038d0a6: mov qword ptr [rsp + 0xa0], rax
    *(uint64_t*)0x7fff001feed0 = v2267;

    // 0x14038d0af: movups xmmword ptr [rsp + 0xa0], xmm15
    *(uint128_t*)0x7fff001feed8 = 0x0;

    // 0x14038d0b8: push rax
    *(uint64_t*)0x7fff001fee30 = v2281;

    // 0x14038d0c1: mov qword ptr [rsp + 0xb8], rax
    *(uint64_t*)0x7fff001feee8 = v2315;

    // 0x14038d0ca: movups xmmword ptr [rsp + 0xb8], xmm7
    *(uint128_t*)0x7fff001feef0 = 0x0;

    // 0x14038d171: push rax
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t195;
    *(uint8_t*)0x7fff001fee26 = t196;
    *(uint8_t*)0x7fff001fee25 = t197;
    *(uint8_t*)0x7fff001fee24 = t198;
    *(uint8_t*)0x7fff001fee23 = t199;
    *(uint8_t*)0x7fff001fee22 = t200;
    *(uint8_t*)0x7fff001fee21 = t201;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x14038d183: mov qword ptr [rsp + 0xe0], rbx
    *(uint64_t*)0x7fff001fef00 = v2390;

    // 0x14038d0e0: movups xmmword ptr [rsp + 0xe0], xmm6
    *(uint128_t*)0x7fff001fef18 = 0x0;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t202;
    *(uint8_t*)0x7fff001fef2e = t203;
    *(uint8_t*)0x7fff001fef2d = t204;
    *(uint8_t*)0x7fff001fef2c = t205;
    *(uint8_t*)0x7fff001fef2b = t206;
    *(uint8_t*)0x7fff001fef2a = t207;
    *(uint8_t*)0x7fff001fef29 = t208;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t209;
    *(uint8_t*)0x7fff001fef3e = t210;
    *(uint8_t*)0x7fff001fef3d = t211;
    *(uint8_t*)0x7fff001fef3c = t212;
    *(uint8_t*)0x7fff001fef3b = t213;
    *(uint8_t*)0x7fff001fef3a = t214;
    *(uint8_t*)0x7fff001fef39 = t215;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t216;
    *(uint8_t*)0x7fff001fef46 = t217;
    *(uint8_t*)0x7fff001fef45 = t218;
    *(uint8_t*)0x7fff001fef44 = t219;
    *(uint8_t*)0x7fff001fef43 = t220;
    *(uint8_t*)0x7fff001fef42 = t221;
    *(uint8_t*)0x7fff001fef41 = t222;
    *(uint64_t*)0x7fff001fef40 = v2055;

    // 0x14038d108: mov qword ptr [rsp + 0x110], r11
    *(uint64_t*)0x7fff001fef48 = 0x0;

    // 0x14038d110: movups xmmword ptr [rsp + 0x118], xmm11
    *(uint128_t*)0x7fff001fef50 = 0x0;

    // 0x14038d119: mov qword ptr [rsp + 0x128], rbp
    *(uint8_t*)0x7fff001fef67 = t223;
    *(uint8_t*)0x7fff001fef66 = t224;
    *(uint8_t*)0x7fff001fef65 = t225;
    *(uint8_t*)0x7fff001fef64 = t226;
    *(uint8_t*)0x7fff001fef63 = t227;
    *(uint8_t*)0x7fff001fef62 = t228;
    *(uint8_t*)0x7fff001fef61 = t229;
    *(uint64_t*)0x7fff001fef60 = v2057;

    // 0x14038d121: mov qword ptr [rsp + 0x130], r10
    *(uint64_t*)0x7fff001fef68 = 0x0;

    // 0x14038d131: movups xmmword ptr [rsp + 0x148], xmm10
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t230;
    *(uint8_t*)0x7fff001fef96 = t231;
    *(uint8_t*)0x7fff001fef95 = t232;
    *(uint8_t*)0x7fff001fef94 = t233;
    *(uint8_t*)0x7fff001fef93 = t234;
    *(uint8_t*)0x7fff001fef92 = t235;
    *(uint8_t*)0x7fff001fef91 = t236;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t237;
    *(uint8_t*)0x7fff001fef9e = t238;
    *(uint8_t*)0x7fff001fef9d = t239;
    *(uint8_t*)0x7fff001fef9c = t240;
    *(uint8_t*)0x7fff001fef9b = t241;
    *(uint8_t*)0x7fff001fef9a = t242;
    *(uint8_t*)0x7fff001fef99 = t243;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t244;
    *(uint8_t*)0x7fff001fefb6 = t245;
    *(uint8_t*)0x7fff001fefb5 = t246;
    *(uint8_t*)0x7fff001fefb4 = t247;
    *(uint8_t*)0x7fff001fefb3 = t248;
    *(uint8_t*)0x7fff001fefb2 = t249;
    *(uint8_t*)0x7fff001fefb1 = t250;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14038d162: movups xmmword ptr [rsp + 0x190], xmm13
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x140438933: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x140f77993: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x140f779a1: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x140f779b6: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x1419d37e3: push rbp
    *(uint8_t*)0x7fff001fee37 = t223;
    *(uint8_t*)0x7fff001fee36 = t224;
    *(uint8_t*)0x7fff001fee35 = t225;
    *(uint8_t*)0x7fff001fee34 = t226;
    *(uint8_t*)0x7fff001fee33 = t227;
    *(uint8_t*)0x7fff001fee32 = t228;
    *(uint8_t*)0x7fff001fee31 = t229;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1419d37f6: mov qword ptr [rbp - 0x30], rsi
    *(uint64_t*)0x7fff001fee00 = v2805;

    // 0x1419d3816: cmp rbx, rax
    *(bytes<0>*)<sym> = 0xaaa3346171c9d82;

    // 0x1419d381c: mov qword ptr [rbp - 0x98], rcx
    *(uint64_t*)0x7fff001fed98 = v2839;

    // 0x1419d3840: mov qword ptr [rbp - 0x108], rdx
    *(uint64_t*)0x7fff001fed28 = v2871;

    // 0x1419d385f: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x6343ce657ba5aa4e;

    // 0x1419d3872: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x847098a990518199;

    // 0x1419d3878: mov qword ptr [rbp - 0x70], rax
    *(uint64_t*)0x7fff001fedc0 = v2935;

    // 0x1419d38e9: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v3068;

    // 0x1419d38f0: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v3086;

    // 0x1419d3923: mov qword ptr [rbp - 0xa0], rsi
    *(uint64_t*)0x7fff001fed90 = v3057;

    // 0x1419d3939: mov qword ptr [rbp - 0xa8], rax
    *(uint64_t*)0x7fff001fed88 = v3177;

    // 0x1419d3943: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v3195;

    // 0x1419d3985: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x7964bc1bc6bbd0e4;

    // 0x1419d398b: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v3290;

    // 0x1419d3993: mov qword ptr [rbp - 0x18], r8
    *(uint64_t*)0x7fff001fee18 = v3303;

    // 0x1419d3a11: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t251;
    *(uint8_t*)0x7fff001fedfe = t252;
    *(uint8_t*)0x7fff001fedfd = t253;
    *(uint8_t*)0x7fff001fedfc = t254;
    *(uint8_t*)0x7fff001fedfb = t255;
    *(uint8_t*)0x7fff001fedfa = t256;
    *(uint8_t*)0x7fff001fedf9 = t257;
    *(uint64_t*)0x7fff001fedf8 = v3316;

    // 0x1419d3a3a: mov qword ptr [rbp - 0xe0], r14
    *(uint8_t*)0x7fff001fed57 = t258;
    *(uint8_t*)0x7fff001fed56 = t259;
    *(uint8_t*)0x7fff001fed55 = t260;
    *(uint8_t*)0x7fff001fed54 = t261;
    *(uint8_t*)0x7fff001fed53 = t262;
    *(uint8_t*)0x7fff001fed52 = t263;
    *(uint8_t*)0x7fff001fed51 = t264;
    *(uint64_t*)0x7fff001fed50 = v3416;

    // 0x1419d3a97: cmp r11, rcx
    *(bytes<0>*)<sym> = t265;

    // 0x1419d3aa4: movzx ecx, r8b
    *(bytes<0>*)<sym> = t266;
    *(bytes<0>*)<sym> = t267;

    // 0x1419d3aa8: and r9d, ecx
    *(bytes<0>*)<sym> = t268;

    // 0x1419d3aae: mov qword ptr [rbp - 0xb8], r9
    *(uint8_t*)0x7fff001fed7f = t269;
    *(uint8_t*)0x7fff001fed7e = t270;
    *(uint8_t*)0x7fff001fed7d = t271;
    *(uint8_t*)0x7fff001fed7c = t272;
    *(uint8_t*)0x7fff001fed7b = t273;
    *(uint8_t*)0x7fff001fed7a = t274;
    *(uint8_t*)0x7fff001fed79 = t275;
    *(uint64_t*)0x7fff001fed78 = v3627;

    // 0x1419d3af5: mov qword ptr [rbp - 0x48], r12
    *(uint64_t*)0x7fff001fede8 = v2673;

    // 0x1419d3bad: cmp r12, rcx
    *(bytes<0>*)<sym> = 0xfa6d834e02bafe37;

    // 0x1419d3bc1: mov qword ptr [rbp - 0x68], r10
    *(uint64_t*)0x7fff001fedc8 = v3944;

    // 0x1419d3bc9: mov qword ptr [rbp - 0xc0], rcx
    *(uint64_t*)0x7fff001fed70 = v3962;

    // 0x1419d3bda: mov qword ptr [rbp - 0xd0], rdi
    *(uint64_t*)0x7fff001fed60 = v3979;

    // 0x1419d3be5: mov qword ptr [rbp - 0xc8], rcx
    *(uint64_t*)0x7fff001fed68 = v3997;

    // 0x1419d3c28: mov qword ptr [rbp - 0x100], rdi
    *(uint8_t*)0x7fff001fed37 = t276;
    *(uint8_t*)0x7fff001fed36 = t277;
    *(uint8_t*)0x7fff001fed35 = t278;
    *(uint8_t*)0x7fff001fed34 = t279;
    *(uint8_t*)0x7fff001fed33 = t280;
    *(uint8_t*)0x7fff001fed32 = t281;
    *(uint8_t*)0x7fff001fed31 = t282;
    *(uint64_t*)0x7fff001fed30 = v4070;

    // 0x1419d3c32: mov qword ptr [rbp - 0x88], rdi
    *(uint64_t*)0x7fff001feda8 = v4085;

    // 0x1419d3c3d: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = t283;
    *(uint8_t*)0x7fff001fed5e = t284;
    *(uint8_t*)0x7fff001fed5d = t285;
    *(uint8_t*)0x7fff001fed5c = t286;
    *(uint8_t*)0x7fff001fed5b = t287;
    *(uint8_t*)0x7fff001fed5a = t288;
    *(uint8_t*)0x7fff001fed59 = t289;
    *(uint64_t*)0x7fff001fed58 = v4098;

    // 0x1419d3c48: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = t290;
    *(uint8_t*)0x7fff001fed86 = t291;
    *(uint8_t*)0x7fff001fed85 = t292;
    *(uint8_t*)0x7fff001fed84 = t293;
    *(uint8_t*)0x7fff001fed83 = t294;
    *(uint8_t*)0x7fff001fed82 = t295;
    *(uint8_t*)0x7fff001fed81 = t296;
    *(uint64_t*)0x7fff001fed80 = v4111;

    // 0x1419d3c53: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = t297;
    *(uint8_t*)0x7fff001fed46 = t298;
    *(uint8_t*)0x7fff001fed45 = t299;
    *(uint8_t*)0x7fff001fed44 = t300;
    *(uint8_t*)0x7fff001fed43 = t301;
    *(uint8_t*)0x7fff001fed42 = t302;
    *(uint8_t*)0x7fff001fed41 = t303;
    *(uint64_t*)0x7fff001fed40 = v4124;

    // 0x1419d3c61: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t304;
    *(uint8_t*)0x7fff001fedbe = t305;
    *(uint8_t*)0x7fff001fedbd = t306;
    *(uint8_t*)0x7fff001fedbc = t307;
    *(uint8_t*)0x7fff001fedbb = t308;
    *(uint8_t*)0x7fff001fedba = t309;
    *(uint8_t*)0x7fff001fedb9 = t310;
    *(uint64_t*)0x7fff001fedb8 = v4137;

    // 0x1419d3c6c: mov qword ptr [rbp - 0xe8], r12
    *(uint64_t*)0x7fff001fed48 = v4150;

    // 0x1419d3c7a: mov qword ptr [rbp - 0x80], rdi
    *(uint8_t*)0x7fff001fedb7 = t311;
    *(uint8_t*)0x7fff001fedb6 = t312;
    *(uint8_t*)0x7fff001fedb5 = t313;
    *(uint8_t*)0x7fff001fedb4 = t314;
    *(uint8_t*)0x7fff001fedb3 = t315;
    *(uint8_t*)0x7fff001fedb2 = t316;
    *(uint8_t*)0x7fff001fedb1 = t317;
    *(uint64_t*)0x7fff001fedb0 = v4163;

    // 0x1419d3c85: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t318;
    *(uint8_t*)0x7fff001fedde = t319;
    *(uint8_t*)0x7fff001feddd = t320;
    *(uint8_t*)0x7fff001feddc = t321;
    *(uint8_t*)0x7fff001feddb = t322;
    *(uint8_t*)0x7fff001fedda = t323;
    *(uint8_t*)0x7fff001fedd9 = t324;
    *(uint64_t*)0x7fff001fedd8 = v4176;

    // 0x1419d3c90: mov qword ptr [rbp - 0xf8], r8
    *(uint64_t*)0x7fff001fed38 = v4189;

    // 0x1419d3c97: mov qword ptr [rdx + r15], rdi
    *(uint8_t*)0x7fff001ff037 = t311;
    *(uint8_t*)0x7fff001ff036 = t312;
    *(uint8_t*)0x7fff001ff035 = t313;
    *(uint8_t*)0x7fff001ff034 = t314;
    *(uint8_t*)0x7fff001ff033 = t315;
    *(uint8_t*)0x7fff001ff032 = t316;
    *(uint8_t*)0x7fff001ff031 = t317;
    *(uint64_t*)0x7fff001ff030 = v4163;

    // 0x1419d3cdf: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v4271;

    // 0x1419d3ce7: mov qword ptr [rcx + r15], rax
    *(uint8_t*)0x7fff001ff03f = 0x0;
    *(uint8_t*)0x7fff001ff03e = 0x0;
    *(uint8_t*)0x7fff001ff03d = 0x7f;
    *(uint8_t*)0x7fff001ff03c = 0xff;
    *(uint8_t*)0x7fff001ff03b = 0x0;
    *(uint8_t*)0x7fff001ff03a = 0x1f;
    *(uint8_t*)0x7fff001ff039 = 0xf1;
    *(uint64_t*)0x7fff001ff038 = v4271;

    // 0x1419d3d1a: cmp rbx, rdi
    *(bytes<0>*)<sym> = 0x847098a99051819a;

    // 0x1419d3daa: mov qword ptr [rdx + rcx], rdi
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x22;
    *(uint8_t*)0x7fff001ff009 = 0x94;
    *(uint64_t*)0x7fff001ff008 = v4499;

    // 0x1419d3ed1: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x2430fba96394995f;

    // 0x1419d3ee2: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v4879;

    // 0x1419d3f18: mov qword ptr [rbp - 0x40], r10
    *(uint64_t*)0x7fff001fedf0 = v4941;

    // 0x1419d3f4f: mov qword ptr [rbp - 8], rsi
    *(uint64_t*)0x7fff001fee28 = v5010;

    // 0x1419d3f7a: mov qword ptr [rbp - 0x90], r9
    *(uint64_t*)0x7fff001feda0 = v4441;

    // 0x1419d3f98: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t325;
    *(uint8_t*)0x7fff001fee26 = t326;
    *(uint8_t*)0x7fff001fee25 = t327;
    *(uint8_t*)0x7fff001fee24 = t328;
    *(uint8_t*)0x7fff001fee23 = t329;
    *(uint8_t*)0x7fff001fee22 = t330;
    *(uint8_t*)0x7fff001fee21 = t331;
    *(uint64_t*)0x7fff001fee20 = v5100;

    // 0x1419d4091: mov qword ptr [rbp - 0x38], r13
    *(uint8_t*)0x7fff001fedff = t332;
    *(uint8_t*)0x7fff001fedfe = t333;
    *(uint8_t*)0x7fff001fedfd = t334;
    *(uint8_t*)0x7fff001fedfc = t335;
    *(uint8_t*)0x7fff001fedfb = t336;
    *(uint8_t*)0x7fff001fedfa = t337;
    *(uint8_t*)0x7fff001fedf9 = t338;
    *(uint64_t*)0x7fff001fedf8 = v5384;

    // 0x1419d40bb: mov qword ptr [rbp - 0x60], r12
    *(uint64_t*)0x7fff001fedd0 = v5210;

    // 0x1419d40e1: mov qword ptr [rbp - 0x28], rdi
    *(uint64_t*)0x7fff001fee08 = v5478;

    // 0x1419d4110: mov qword ptr [rbp - 0x18], r15
    *(uint64_t*)0x7fff001fee18 = v5526;

    // 0x1419d411c: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = t339;
    *(uint8_t*)0x7fff001fee16 = t340;
    *(uint8_t*)0x7fff001fee15 = t341;
    *(uint8_t*)0x7fff001fee14 = t342;
    *(uint8_t*)0x7fff001fee13 = t343;
    *(uint8_t*)0x7fff001fee12 = t344;
    *(uint8_t*)0x7fff001fee11 = t345;
    *(uint64_t*)0x7fff001fee10 = v5559;

    // 0x1419d4191: mov qword ptr [rcx], r13
    *(uint8_t*)0x7fff001fee47 = t332;
    *(uint8_t*)0x7fff001fee46 = t333;
    *(uint8_t*)0x7fff001fee45 = t334;
    *(uint8_t*)0x7fff001fee44 = t335;
    *(uint8_t*)0x7fff001fee43 = t336;
    *(uint8_t*)0x7fff001fee42 = t337;
    *(uint8_t*)0x7fff001fee41 = t338;
    *(uint64_t*)0x7fff001fee40 = v5384;

    // 0x1419d4194: mov qword ptr [rcx + 8], rax
    *(uint8_t*)0x7fff001fee4f = t346;
    *(uint8_t*)0x7fff001fee4e = t347;
    *(uint8_t*)0x7fff001fee4d = t348;
    *(uint8_t*)0x7fff001fee4c = t349;
    *(uint8_t*)0x7fff001fee4b = t350;
    *(uint8_t*)0x7fff001fee4a = t351;
    *(uint8_t*)0x7fff001fee49 = t352;
    *(uint64_t*)0x7fff001fee48 = v5717;

    // 0x1419d4200: mov qword ptr [r13 + 0x30], r9
    *(uint8_t*)0x7fff001fee77 = t353;
    *(uint8_t*)0x7fff001fee76 = t354;
    *(uint8_t*)0x7fff001fee75 = t355;
    *(uint8_t*)0x7fff001fee74 = t356;
    *(uint8_t*)0x7fff001fee73 = t357;
    *(uint8_t*)0x7fff001fee72 = t358;
    *(uint8_t*)0x7fff001fee71 = t359;
    *(uint64_t*)0x7fff001fee70 = v5849;

    // 0x1419d427b: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = t360;
    *(uint8_t*)0x7fff001fede6 = t361;
    *(uint8_t*)0x7fff001fede5 = t362;
    *(uint8_t*)0x7fff001fede4 = t363;
    *(uint8_t*)0x7fff001fede3 = t364;
    *(uint8_t*)0x7fff001fede2 = t365;
    *(uint8_t*)0x7fff001fede1 = t366;
    *(uint64_t*)0x7fff001fede0 = v5978;

    // 0x1419d428a: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = t367;
    *(uint8_t*)0x7fff001fedde = t368;
    *(uint8_t*)0x7fff001feddd = t369;
    *(uint8_t*)0x7fff001feddc = t370;
    *(uint8_t*)0x7fff001feddb = t371;
    *(uint8_t*)0x7fff001fedda = t372;
    *(uint8_t*)0x7fff001fedd9 = t373;
    *(uint64_t*)0x7fff001fedd8 = v5997;

    // 0x1419d4304: mov qword ptr [r8 + 0x88], rax
    *(uint8_t*)0x7fff001feecf = t374;
    *(uint8_t*)0x7fff001feece = t375;
    *(uint8_t*)0x7fff001feecd = t376;
    *(uint8_t*)0x7fff001feecc = t377;
    *(uint8_t*)0x7fff001feecb = t378;
    *(uint8_t*)0x7fff001feeca = t379;
    *(uint8_t*)0x7fff001feec9 = t380;
    *(uint64_t*)0x7fff001feec8 = v6154;

    // 0x1419d4324: mov qword ptr [r8 + 0xf0], rdi
    *(uint8_t*)0x7fff001fef37 = t381;
    *(uint8_t*)0x7fff001fef36 = t382;
    *(uint8_t*)0x7fff001fef35 = t383;
    *(uint8_t*)0x7fff001fef34 = t384;
    *(uint8_t*)0x7fff001fef33 = t385;
    *(uint8_t*)0x7fff001fef32 = t386;
    *(uint8_t*)0x7fff001fef31 = t387;
    *(uint64_t*)0x7fff001fef30 = v6213;

    // 0x1419d4346: mov qword ptr [r8 + 0x100], r14
    *(uint8_t*)0x7fff001fef47 = t388;
    *(uint8_t*)0x7fff001fef46 = t389;
    *(uint8_t*)0x7fff001fef45 = t390;
    *(uint8_t*)0x7fff001fef44 = t391;
    *(uint8_t*)0x7fff001fef43 = t392;
    *(uint8_t*)0x7fff001fef42 = t393;
    *(uint8_t*)0x7fff001fef41 = t394;
    *(uint64_t*)0x7fff001fef40 = v6262;

    // 0x1419d4354: mov qword ptr [r8 + 0x158], rax
    *(uint8_t*)0x7fff001fef9f = t395;
    *(uint8_t*)0x7fff001fef9e = t396;
    *(uint8_t*)0x7fff001fef9d = t397;
    *(uint8_t*)0x7fff001fef9c = t398;
    *(uint8_t*)0x7fff001fef9b = t399;
    *(uint8_t*)0x7fff001fef9a = t400;
    *(uint8_t*)0x7fff001fef99 = t401;
    *(uint64_t*)0x7fff001fef98 = v6281;

    // 0x1419d4376: mov qword ptr [r8 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t402;
    *(uint8_t*)0x7fff001fefb6 = t403;
    *(uint8_t*)0x7fff001fefb5 = t404;
    *(uint8_t*)0x7fff001fefb4 = t405;
    *(uint8_t*)0x7fff001fefb3 = t406;
    *(uint8_t*)0x7fff001fefb2 = t407;
    *(uint8_t*)0x7fff001fefb1 = t408;
    *(uint64_t*)0x7fff001fefb0 = v6334;

    // 0x1419d43a0: mov qword ptr [r8 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t409;
    *(uint8_t*)0x7fff001fefde = t410;
    *(uint8_t*)0x7fff001fefdd = t411;
    *(uint8_t*)0x7fff001fefdc = t412;
    *(uint8_t*)0x7fff001fefdb = t413;
    *(uint8_t*)0x7fff001fefda = t414;
    *(uint8_t*)0x7fff001fefd9 = t415;
    *(uint64_t*)0x7fff001fefd8 = v6383;

    // 0x14040bafa: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x40;
    *(uint8_t*)0x7fff001feff9 = 0xba;
    *(uint64_t*)0x7fff001feff8 = 0x14040bafe;

    // 0x14038d2b0: mov qword ptr [rsp + 8], rcx
    *(uint8_t*)0x7fff001fee3f = t416;
    *(uint8_t*)0x7fff001fee3e = t417;
    *(uint8_t*)0x7fff001fee3d = t418;
    *(uint8_t*)0x7fff001fee3c = t419;
    *(uint8_t*)0x7fff001fee3b = t420;
    *(uint8_t*)0x7fff001fee3a = t421;
    *(uint8_t*)0x7fff001fee39 = t422;
    *(uint64_t*)0x7fff001fee38 = v6510;

    // 0x14038d2c0: mov qword ptr [rsp + 0x30], r8
    *(uint8_t*)0x7fff001fee67 = t423;
    *(uint8_t*)0x7fff001fee66 = t424;
    *(uint8_t*)0x7fff001fee65 = t425;
    *(uint8_t*)0x7fff001fee64 = t426;
    *(uint8_t*)0x7fff001fee63 = t427;
    *(uint8_t*)0x7fff001fee62 = t428;
    *(uint8_t*)0x7fff001fee61 = t429;
    *(uint64_t*)0x7fff001fee60 = v6516;

    // 0x14038d2c5: movups xmmword ptr [rsp + 0x38], xmm9
    *(uint128_t*)0x7fff001fee68 = 0x0;

    // 0x14038d2cb: mov qword ptr [rsp + 0x48], r12
    *(uint64_t*)0x7fff001fee78 = v6520;

    // 0x14038d2d0: mov qword ptr [rsp + 0x50], r14
    *(uint8_t*)0x7fff001fee87 = t430;
    *(uint8_t*)0x7fff001fee86 = t431;
    *(uint8_t*)0x7fff001fee85 = t432;
    *(uint8_t*)0x7fff001fee84 = t433;
    *(uint8_t*)0x7fff001fee83 = t434;
    *(uint8_t*)0x7fff001fee82 = t435;
    *(uint8_t*)0x7fff001fee81 = t436;
    *(uint64_t*)0x7fff001fee80 = v6522;

    // 0x14038d2d5: movups xmmword ptr [rsp + 0x58], xmm3
    *(uint128_t*)0x7fff001fee88 = 0x0;

    // 0x14038d2da: movups xmmword ptr [rsp + 0x68], xmm8
    *(uint128_t*)0x7fff001fee98 = 0x0;

    // 0x14038d2e0: movups xmmword ptr [rsp + 0x78], xmm5
    *(uint128_t*)0x7fff001feea8 = 0x0;

    // 0x14038d2e5: mov qword ptr [rsp + 0x88], rsi
    *(uint8_t*)0x7fff001feebf = t437;
    *(uint8_t*)0x7fff001feebe = t438;
    *(uint8_t*)0x7fff001feebd = t439;
    *(uint8_t*)0x7fff001feebc = t440;
    *(uint8_t*)0x7fff001feebb = t441;
    *(uint8_t*)0x7fff001feeba = t442;
    *(uint8_t*)0x7fff001feeb9 = t443;
    *(uint64_t*)0x7fff001feeb8 = v6530;

    // 0x14038d2ed: push rax
    *(uint8_t*)0x7fff001fee2f = t444;
    *(uint8_t*)0x7fff001fee2e = t445;
    *(uint8_t*)0x7fff001fee2d = t446;
    *(uint8_t*)0x7fff001fee2c = t447;
    *(uint8_t*)0x7fff001fee2b = t448;
    *(uint8_t*)0x7fff001fee2a = t449;
    *(uint8_t*)0x7fff001fee29 = t450;
    *(uint64_t*)0x7fff001fee28 = v6542;

    // 0x14038d2f0: mov qword ptr [rsp + 0x98], rax
    *(uint64_t*)0x7fff001feec0 = v6796;

    // 0x14038d302: push rax
    *(uint8_t*)0x7fff001fee2f = t451;
    *(uint8_t*)0x7fff001fee2e = t452;
    *(uint8_t*)0x7fff001fee2d = t453;
    *(uint8_t*)0x7fff001fee2c = t454;
    *(uint8_t*)0x7fff001fee2b = t455;
    *(uint8_t*)0x7fff001fee2a = t456;
    *(uint8_t*)0x7fff001fee29 = t457;
    *(uint64_t*)0x7fff001fee28 = v6810;

    // 0x14038d30b: mov qword ptr [rsp + 0xb0], rax
    *(uint64_t*)0x7fff001feed8 = v6844;

    // 0x14038d314: movups xmmword ptr [rsp + 0xb0], xmm7
    *(uint128_t*)0x7fff001feee0 = 0x0;

    // 0x14038d3bb: push rax
    *(uint8_t*)0x7fff001fee27 = t458;
    *(uint8_t*)0x7fff001fee26 = t459;
    *(uint8_t*)0x7fff001fee25 = t460;
    *(uint8_t*)0x7fff001fee24 = t461;
    *(uint8_t*)0x7fff001fee23 = t462;
    *(uint8_t*)0x7fff001fee22 = t463;
    *(uint8_t*)0x7fff001fee21 = t464;
    *(uint64_t*)0x7fff001fee20 = v6857;

    // 0x14038d3bc: push rbx
    *(uint8_t*)0x7fff001fee1f = t465;
    *(uint8_t*)0x7fff001fee1e = t466;
    *(uint8_t*)0x7fff001fee1d = t467;
    *(uint8_t*)0x7fff001fee1c = t468;
    *(uint8_t*)0x7fff001fee1b = t469;
    *(uint8_t*)0x7fff001fee1a = t470;
    *(uint8_t*)0x7fff001fee19 = t471;
    *(uint64_t*)0x7fff001fee18 = v6560;

    // 0x14038d3cd: mov qword ptr [rsp + 0xd8], rbx
    *(uint64_t*)0x7fff001feef0 = v6919;

    // 0x14038d321: movups xmmword ptr [rsp + 0xc8], xmm14
    *(uint128_t*)0x7fff001feef8 = 0x0;

    // 0x14038d32a: movups xmmword ptr [rsp + 0xd8], xmm6
    *(uint8_t*)0x7fff001fef17 = 0x0;
    *(uint8_t*)0x7fff001fef16 = 0x0;
    *(uint8_t*)0x7fff001fef15 = 0x0;
    *(uint8_t*)0x7fff001fef14 = 0x0;
    *(uint8_t*)0x7fff001fef13 = 0x0;
    *(uint8_t*)0x7fff001fef12 = 0x0;
    *(uint8_t*)0x7fff001fef11 = 0x0;
    *(uint8_t*)0x7fff001fef10 = 0x0;
    *(uint128_t*)0x7fff001fef08 = 0x0;

    // 0x14038d332: mov qword ptr [rsp + 0xe8], r9
    *(uint8_t*)0x7fff001fef1f = t472;
    *(uint8_t*)0x7fff001fef1e = t473;
    *(uint8_t*)0x7fff001fef1d = t474;
    *(uint8_t*)0x7fff001fef1c = t475;
    *(uint8_t*)0x7fff001fef1b = t476;
    *(uint8_t*)0x7fff001fef1a = t477;
    *(uint8_t*)0x7fff001fef19 = t478;
    *(uint64_t*)0x7fff001fef18 = v6540;

    // 0x14038d33a: mov qword ptr [rsp + 0xf0], rax
    *(uint8_t*)0x7fff001fef27 = t479;
    *(uint8_t*)0x7fff001fef26 = t480;
    *(uint8_t*)0x7fff001fef25 = t481;
    *(uint8_t*)0x7fff001fef24 = t482;
    *(uint8_t*)0x7fff001fef23 = t483;
    *(uint8_t*)0x7fff001fef22 = t484;
    *(uint8_t*)0x7fff001fef21 = t485;
    *(uint64_t*)0x7fff001fef20 = v6935;

    // 0x14038d342: mov qword ptr [rsp + 0xf8], r13
    *(uint8_t*)0x7fff001fef2f = t486;
    *(uint8_t*)0x7fff001fef2e = t487;
    *(uint8_t*)0x7fff001fef2d = t488;
    *(uint8_t*)0x7fff001fef2c = t489;
    *(uint8_t*)0x7fff001fef2b = t490;
    *(uint8_t*)0x7fff001fef2a = t491;
    *(uint8_t*)0x7fff001fef29 = t492;
    *(uint64_t*)0x7fff001fef28 = v6544;

    // 0x14038d34a: mov qword ptr [rsp + 0x100], r15
    *(uint8_t*)0x7fff001fef37 = t493;
    *(uint8_t*)0x7fff001fef36 = t494;
    *(uint8_t*)0x7fff001fef35 = t495;
    *(uint8_t*)0x7fff001fef34 = t496;
    *(uint8_t*)0x7fff001fef33 = t497;
    *(uint8_t*)0x7fff001fef32 = t498;
    *(uint8_t*)0x7fff001fef31 = t499;
    *(uint64_t*)0x7fff001fef30 = v6546;

    // 0x14038d352: mov qword ptr [rsp + 0x108], r11
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x0;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x0;
    *(uint64_t*)0x7fff001fef38 = v6548;

    // 0x14038d35a: movups xmmword ptr [rsp + 0x110], xmm11
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint8_t*)0x7fff001fef47 = 0x0;
    *(uint8_t*)0x7fff001fef46 = 0x0;
    *(uint8_t*)0x7fff001fef45 = 0x0;
    *(uint8_t*)0x7fff001fef44 = 0x0;
    *(uint8_t*)0x7fff001fef43 = 0x0;
    *(uint8_t*)0x7fff001fef42 = 0x0;
    *(uint8_t*)0x7fff001fef41 = 0x0;
    *(uint128_t*)0x7fff001fef40 = 0x0;

    // 0x14038d363: mov qword ptr [rsp + 0x120], rbp
    *(uint8_t*)0x7fff001fef57 = t500;
    *(uint8_t*)0x7fff001fef56 = t501;
    *(uint8_t*)0x7fff001fef55 = t502;
    *(uint8_t*)0x7fff001fef54 = t503;
    *(uint8_t*)0x7fff001fef53 = t504;
    *(uint8_t*)0x7fff001fef52 = t505;
    *(uint8_t*)0x7fff001fef51 = t506;
    *(uint64_t*)0x7fff001fef50 = v6552;

    // 0x14038d36b: mov qword ptr [rsp + 0x128], r10
    *(uint8_t*)0x7fff001fef5f = 0x0;
    *(uint8_t*)0x7fff001fef5e = 0x0;
    *(uint8_t*)0x7fff001fef5d = 0x0;
    *(uint8_t*)0x7fff001fef5c = 0x0;
    *(uint8_t*)0x7fff001fef5b = 0x0;
    *(uint8_t*)0x7fff001fef5a = 0x0;
    *(uint8_t*)0x7fff001fef59 = 0x0;
    *(uint64_t*)0x7fff001fef58 = v6554;

    // 0x14038d373: movups xmmword ptr [rsp + 0x130], xmm4
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint8_t*)0x7fff001fef67 = 0x0;
    *(uint8_t*)0x7fff001fef66 = 0x0;
    *(uint8_t*)0x7fff001fef65 = 0x0;
    *(uint8_t*)0x7fff001fef64 = 0x0;
    *(uint8_t*)0x7fff001fef63 = 0x0;
    *(uint8_t*)0x7fff001fef62 = 0x0;
    *(uint8_t*)0x7fff001fef61 = 0x0;
    *(uint128_t*)0x7fff001fef60 = 0x0;

    // 0x14038d37b: movups xmmword ptr [rsp + 0x140], xmm10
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

    // 0x14038d384: mov qword ptr [rsp + 0x150], rbx
    *(uint8_t*)0x7fff001fef87 = t507;
    *(uint8_t*)0x7fff001fef86 = t508;
    *(uint8_t*)0x7fff001fef85 = t509;
    *(uint8_t*)0x7fff001fef84 = t510;
    *(uint8_t*)0x7fff001fef83 = t511;
    *(uint8_t*)0x7fff001fef82 = t512;
    *(uint8_t*)0x7fff001fef81 = t513;
    *(uint64_t*)0x7fff001fef80 = v6932;

    // 0x14038d38c: mov qword ptr [rsp + 0x158], rdi
    *(uint8_t*)0x7fff001fef8f = t514;
    *(uint8_t*)0x7fff001fef8e = t515;
    *(uint8_t*)0x7fff001fef8d = t516;
    *(uint8_t*)0x7fff001fef8c = t517;
    *(uint8_t*)0x7fff001fef8b = t518;
    *(uint8_t*)0x7fff001fef8a = t519;
    *(uint8_t*)0x7fff001fef89 = t520;
    *(uint64_t*)0x7fff001fef88 = v6562;

    // 0x14038d394: movups xmmword ptr [rsp + 0x160], xmm0
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint128_t*)0x7fff001fef90 = 0x0;

    // 0x14038d39c: mov qword ptr [rsp + 0x170], rdx
    *(uint8_t*)0x7fff001fefa7 = t521;
    *(uint8_t*)0x7fff001fefa6 = t522;
    *(uint8_t*)0x7fff001fefa5 = t523;
    *(uint8_t*)0x7fff001fefa4 = t524;
    *(uint8_t*)0x7fff001fefa3 = t525;
    *(uint8_t*)0x7fff001fefa2 = t526;
    *(uint8_t*)0x7fff001fefa1 = t527;
    *(uint64_t*)0x7fff001fefa0 = v6566;

    // 0x14038d3a4: movups xmmword ptr [rsp + 0x178], xmm1
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint128_t*)0x7fff001fefa8 = 0x0;

    // 0x14038d3ac: movups xmmword ptr [rsp + 0x188], xmm13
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

    // 0x14021feed: mov qword ptr [r12 + 0x190], 0xffffffffffffff18
    *(uint8_t*)0x7fff001fefcf = 0xff;
    *(uint8_t*)0x7fff001fefce = 0xff;
    *(uint8_t*)0x7fff001fefcd = 0xff;
    *(uint8_t*)0x7fff001fefcc = 0xff;
    *(uint8_t*)0x7fff001fefcb = 0xff;
    *(uint8_t*)0x7fff001fefca = 0xff;
    *(uint8_t*)0x7fff001fefc9 = 0xff;
    *(uint64_t*)0x7fff001fefc8 = 0xffffffffffffff18;

    // 0x14021ff00: mov qword ptr [r12 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd0 = v7235;

    // 0x14038efd4: test rax, rax
    *(bytes<0>*)<sym> = v7257;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t528;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fed5f = v6623;
    *(uint8_t*)0x7fff001fed5e = v6624;
    *(uint8_t*)0x7fff001fed5d = v6625;
    *(uint8_t*)0x7fff001fed5c = v6626;
    *(uint8_t*)0x7fff001fed5b = v6627;
    *(uint8_t*)0x7fff001fed5a = v6628;
    *(uint8_t*)0x7fff001fed59 = v6629;
    *(uint8_t*)0x7fff001fed57 = v6604;
    *(uint8_t*)0x7fff001fed56 = v6605;
    *(uint8_t*)0x7fff001fed55 = v6606;
    *(uint8_t*)0x7fff001fed54 = v6607;
    *(uint8_t*)0x7fff001fed53 = v6608;
    *(uint8_t*)0x7fff001fed52 = v6609;
    *(uint8_t*)0x7fff001fed51 = v6610;
    *(uint128_t*)0x7fff001fed50 = v7290;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffe80;
    *(bytes<0>*)<sym> = 0xfffffffffffffe90;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t529;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fed7f = v6653;
    *(uint8_t*)0x7fff001fed7e = v6654;
    *(uint8_t*)0x7fff001fed7d = v6655;
    *(uint8_t*)0x7fff001fed7c = v6656;
    *(uint8_t*)0x7fff001fed7b = v6657;
    *(uint8_t*)0x7fff001fed7a = v6658;
    *(uint8_t*)0x7fff001fed79 = v6659;
    *(uint8_t*)0x7fff001fed77 = v6634;
    *(uint8_t*)0x7fff001fed76 = v6635;
    *(uint8_t*)0x7fff001fed75 = v6636;
    *(uint8_t*)0x7fff001fed74 = v6637;
    *(uint8_t*)0x7fff001fed73 = v6638;
    *(uint8_t*)0x7fff001fed72 = v6639;
    *(uint8_t*)0x7fff001fed71 = v6640;
    *(uint128_t*)0x7fff001fed70 = v7367;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffea0;
    *(bytes<0>*)<sym> = 0xfffffffffffffeb0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t530;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fed9f = v6694;
    *(uint8_t*)0x7fff001fed9e = v6695;
    *(uint8_t*)0x7fff001fed9d = v6696;
    *(uint8_t*)0x7fff001fed9c = v6697;
    *(uint8_t*)0x7fff001fed9b = v6698;
    *(uint8_t*)0x7fff001fed9a = v6699;
    *(uint8_t*)0x7fff001fed99 = v6700;
    *(uint8_t*)0x7fff001fed97 = v6683;
    *(uint8_t*)0x7fff001fed96 = v6684;
    *(uint8_t*)0x7fff001fed95 = v6685;
    *(uint8_t*)0x7fff001fed94 = v6686;
    *(uint8_t*)0x7fff001fed93 = v6687;
    *(uint8_t*)0x7fff001fed92 = v6688;
    *(uint8_t*)0x7fff001fed91 = v6689;
    *(uint128_t*)0x7fff001fed90 = v7444;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffec0;
    *(bytes<0>*)<sym> = 0xfffffffffffffed0;
    *(bytes<0>*)<sym> = 0xfffffffffffffee0;
    *(bytes<0>*)<sym> = 0xfffffffffffffef0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t531;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feddf = v6800;
    *(uint8_t*)0x7fff001fedde = v6801;
    *(uint8_t*)0x7fff001feddd = v6802;
    *(uint8_t*)0x7fff001feddc = v6803;
    *(uint8_t*)0x7fff001feddb = v6804;
    *(uint8_t*)0x7fff001fedda = v6805;
    *(uint8_t*)0x7fff001fedd9 = v6806;
    *(uint8_t*)0x7fff001fedd7 = v6762;
    *(uint8_t*)0x7fff001fedd6 = v6763;
    *(uint8_t*)0x7fff001fedd5 = v6764;
    *(uint8_t*)0x7fff001fedd4 = v6765;
    *(uint8_t*)0x7fff001fedd3 = v6766;
    *(uint8_t*)0x7fff001fedd2 = v6767;
    *(uint8_t*)0x7fff001fedd1 = v6768;
    *(uint128_t*)0x7fff001fedd0 = v7597;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff00;
    *(bytes<0>*)<sym> = 0xffffffffffffff10;
    *(bytes<0>*)<sym> = 0xffffffffffffff20;
    *(bytes<0>*)<sym> = 0xffffffffffffff30;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint128_t*)0x7fff001fee10 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff40;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint128_t*)0x7fff001fee20 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff50;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t532;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee3f = v6990;
    *(uint8_t*)0x7fff001fee3e = v6991;
    *(uint8_t*)0x7fff001fee3d = v6992;
    *(uint8_t*)0x7fff001fee3c = v6993;
    *(uint8_t*)0x7fff001fee3b = v6994;
    *(uint8_t*)0x7fff001fee3a = v6995;
    *(uint8_t*)0x7fff001fee39 = v6996;
    *(uint8_t*)0x7fff001fee37 = v6979;
    *(uint8_t*)0x7fff001fee36 = v6980;
    *(uint8_t*)0x7fff001fee35 = v6981;
    *(uint8_t*)0x7fff001fee34 = v6982;
    *(uint8_t*)0x7fff001fee33 = v6983;
    *(uint8_t*)0x7fff001fee32 = v6984;
    *(uint8_t*)0x7fff001fee31 = v6985;
    *(uint128_t*)0x7fff001fee30 = v7826;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff60;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t533;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee4f = v7012;
    *(uint8_t*)0x7fff001fee4e = v7013;
    *(uint8_t*)0x7fff001fee4d = v7014;
    *(uint8_t*)0x7fff001fee4c = v7015;
    *(uint8_t*)0x7fff001fee4b = v7016;
    *(uint8_t*)0x7fff001fee4a = v7017;
    *(uint8_t*)0x7fff001fee49 = v7018;
    *(uint8_t*)0x7fff001fee47 = v7001;
    *(uint8_t*)0x7fff001fee46 = v7002;
    *(uint8_t*)0x7fff001fee45 = v7003;
    *(uint8_t*)0x7fff001fee44 = v7004;
    *(uint8_t*)0x7fff001fee43 = v7005;
    *(uint8_t*)0x7fff001fee42 = v7006;
    *(uint8_t*)0x7fff001fee41 = v7007;
    *(uint128_t*)0x7fff001fee40 = v7865;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff70;
    *(bytes<0>*)<sym> = 0xffffffffffffff80;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t534;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee6f = v7053;
    *(uint8_t*)0x7fff001fee6e = v7054;
    *(uint8_t*)0x7fff001fee6d = v7055;
    *(uint8_t*)0x7fff001fee6c = v7056;
    *(uint8_t*)0x7fff001fee6b = v7057;
    *(uint8_t*)0x7fff001fee6a = v7058;
    *(uint8_t*)0x7fff001fee69 = v7059;
    *(uint8_t*)0x7fff001fee67 = v7034;
    *(uint8_t*)0x7fff001fee66 = v7035;
    *(uint8_t*)0x7fff001fee65 = v7036;
    *(uint8_t*)0x7fff001fee64 = v7037;
    *(uint8_t*)0x7fff001fee63 = v7038;
    *(uint8_t*)0x7fff001fee62 = v7039;
    *(uint8_t*)0x7fff001fee61 = v7040;
    *(uint128_t*)0x7fff001fee60 = v7942;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff90;
    *(bytes<0>*)<sym> = 0xffffffffffffffa0;
    *(bytes<0>*)<sym> = 0xffffffffffffffb0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t535;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee9f = v7113;
    *(uint8_t*)0x7fff001fee9e = v7114;
    *(uint8_t*)0x7fff001fee9d = v7115;
    *(uint8_t*)0x7fff001fee9c = v7116;
    *(uint8_t*)0x7fff001fee9b = v7117;
    *(uint8_t*)0x7fff001fee9a = v7118;
    *(uint8_t*)0x7fff001fee99 = v7119;
    *(uint8_t*)0x7fff001fee97 = v7094;
    *(uint8_t*)0x7fff001fee96 = v7095;
    *(uint8_t*)0x7fff001fee95 = v7096;
    *(uint8_t*)0x7fff001fee94 = v7097;
    *(uint8_t*)0x7fff001fee93 = v7098;
    *(uint8_t*)0x7fff001fee92 = v7099;
    *(uint8_t*)0x7fff001fee91 = v7100;
    *(uint128_t*)0x7fff001fee90 = v8057;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffc0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t536;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feeaf = v7143;
    *(uint8_t*)0x7fff001feeae = v7144;
    *(uint8_t*)0x7fff001feead = v7145;
    *(uint8_t*)0x7fff001feeac = v7146;
    *(uint8_t*)0x7fff001feeab = v7147;
    *(uint8_t*)0x7fff001feeaa = v7148;
    *(uint8_t*)0x7fff001feea9 = v7149;
    *(uint8_t*)0x7fff001feea7 = v7124;
    *(uint8_t*)0x7fff001feea6 = v7125;
    *(uint8_t*)0x7fff001feea5 = v7126;
    *(uint8_t*)0x7fff001feea4 = v7127;
    *(uint8_t*)0x7fff001feea3 = v7128;
    *(uint8_t*)0x7fff001feea2 = v7129;
    *(uint8_t*)0x7fff001feea1 = v7130;
    *(uint128_t*)0x7fff001feea0 = v8096;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffd0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t537;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feebf = v7154;
    *(uint8_t*)0x7fff001feebe = v7155;
    *(uint8_t*)0x7fff001feebd = v7156;
    *(uint8_t*)0x7fff001feebc = v7157;
    *(uint8_t*)0x7fff001feebb = v7158;
    *(uint8_t*)0x7fff001feeba = v7159;
    *(uint8_t*)0x7fff001feeb9 = v7160;
    *(uint8_t*)0x7fff001feeb7 = v7135;
    *(uint8_t*)0x7fff001feeb6 = v7136;
    *(uint8_t*)0x7fff001feeb5 = v7137;
    *(uint8_t*)0x7fff001feeb4 = v7138;
    *(uint8_t*)0x7fff001feeb3 = v7139;
    *(uint8_t*)0x7fff001feeb2 = v7140;
    *(uint8_t*)0x7fff001feeb1 = v7141;
    *(uint128_t*)0x7fff001feeb0 = v8135;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffe0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint128_t*)0x7fff001feec0 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffff0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint128_t*)0x7fff001feed0 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140ed4f16: mov qword ptr [rdi - 8], r8
    *(uint8_t*)0x7fff001feff7 = t538;
    *(uint8_t*)0x7fff001feff6 = t539;
    *(uint8_t*)0x7fff001feff5 = t540;
    *(uint8_t*)0x7fff001feff4 = t541;
    *(uint8_t*)0x7fff001feff3 = t542;
    *(uint8_t*)0x7fff001feff2 = t543;
    *(uint8_t*)0x7fff001feff1 = t544;
    *(uint64_t*)0x7fff001feff0 = v8279;

    // 0x140ed4f1a: mov qword ptr [rdi - 0x10], rdx
    *(uint8_t*)0x7fff001fefef = t545;
    *(uint8_t*)0x7fff001fefee = t546;
    *(uint8_t*)0x7fff001fefed = t547;
    *(uint8_t*)0x7fff001fefec = t548;
    *(uint8_t*)0x7fff001fefeb = t549;
    *(uint8_t*)0x7fff001fefea = t550;
    *(uint8_t*)0x7fff001fefe9 = t551;
    *(uint64_t*)0x7fff001fefe8 = v8271;

    // 0x140ed4f1e: mov qword ptr [rdi - 0x18], rsi
    *(uint8_t*)0x7fff001fefe7 = t552;
    *(uint8_t*)0x7fff001fefe6 = t553;
    *(uint8_t*)0x7fff001fefe5 = t554;
    *(uint8_t*)0x7fff001fefe4 = t555;
    *(uint8_t*)0x7fff001fefe3 = t556;
    *(uint8_t*)0x7fff001fefe2 = t557;
    *(uint8_t*)0x7fff001fefe1 = t558;
    *(uint64_t*)0x7fff001fefe0 = v8273;

    // 0x140ed4f22: mov qword ptr [rdi - 0x20], r10
    *(uint8_t*)0x7fff001fefdf = t559;
    *(uint8_t*)0x7fff001fefde = t560;
    *(uint8_t*)0x7fff001fefdd = t561;
    *(uint8_t*)0x7fff001fefdc = t562;
    *(uint8_t*)0x7fff001fefdb = t563;
    *(uint8_t*)0x7fff001fefda = t564;
    *(uint8_t*)0x7fff001fefd9 = t565;
    *(uint64_t*)0x7fff001fefd8 = v8283;

    // 0x140ed4f26: mov qword ptr [rdi - 0x28], r9
    *(uint8_t*)0x7fff001fefd7 = t566;
    *(uint8_t*)0x7fff001fefd6 = t567;
    *(uint8_t*)0x7fff001fefd5 = t568;
    *(uint8_t*)0x7fff001fefd4 = t569;
    *(uint8_t*)0x7fff001fefd3 = t570;
    *(uint8_t*)0x7fff001fefd2 = t571;
    *(uint8_t*)0x7fff001fefd1 = t572;
    *(uint64_t*)0x7fff001fefd0 = v8281;

    // 0x140ed4f2e: mov qword ptr [rdi - 0x68], rcx
    *(uint8_t*)0x7fff001fef97 = t573;
    *(uint8_t*)0x7fff001fef96 = t574;
    *(uint8_t*)0x7fff001fef95 = t575;
    *(uint8_t*)0x7fff001fef94 = t576;
    *(uint8_t*)0x7fff001fef93 = t577;
    *(uint8_t*)0x7fff001fef92 = t578;
    *(uint8_t*)0x7fff001fef91 = t579;
    *(uint64_t*)0x7fff001fef90 = v8269;

    // 0x140ed4f36: mov qword ptr [rdi - 0x70], 0xeacc227
    *(uint8_t*)0x7fff001fef8f = 0x0;
    *(uint8_t*)0x7fff001fef8e = 0x0;
    *(uint8_t*)0x7fff001fef8d = 0x0;
    *(uint8_t*)0x7fff001fef8c = 0x0;
    *(uint8_t*)0x7fff001fef8b = 0xe;
    *(uint8_t*)0x7fff001fef8a = 0xac;
    *(uint8_t*)0x7fff001fef89 = 0xc2;
    *(uint64_t*)0x7fff001fef88 = 0xeacc227;

    // 0x140ed4f3e: mov qword ptr [rax + 0x373f55], rcx
    *(uint64_t*)0x140377d18 = v8353;

    // 0x140ed4f4c: mov qword ptr [r12 + 0xa0], rdi
    *(uint64_t*)0x7fff001fedf0 = v8377;

    // 0x140ed4f54: mov qword ptr [r12 + 0x118], rdx
    *(uint64_t*)0x7fff001fee68 = v8340;

    // 0x140ed4f63: mov qword ptr [r12 + 0x190], rcx
    *(uint64_t*)0x7fff001feee0 = v8407;

    // 0x14042d44e: mov qword ptr [r12 + 0x190], rax
    *(uint64_t*)0x7fff001feee0 = v8431;

    // 0x140080a05: push rbp
    *(uint64_t*)0x7fff001fed40 = v8429;

    // 0x140080a09: push rax
    *(uint64_t*)0x7fff001fed38 = v8431;

    // 0x140080a52: test dl, 0xfe
    *(bytes<0>*)<sym> = 0x0;

    // 0x140080a88: mov qword ptr [r11], r9
    *(uint8_t*)0x7fff001fef1f = 0x0;
    *(uint8_t*)0x7fff001fef1e = 0x0;
    *(uint8_t*)0x7fff001fef1d = 0x0;
    *(uint8_t*)0x7fff001fef1c = 0x1;
    *(uint8_t*)0x7fff001fef1b = 0x40;
    *(uint8_t*)0x7fff001fef1a = 0x0;
    *(uint8_t*)0x7fff001fef19 = 0xf7;
    *(uint64_t*)0x7fff001fef18 = v8488;

    // 0x140080a95: mov qword ptr [r12], r10
    *(uint64_t*)0x7fff001fed50 = v8527;

    // 0x140080a99: mov qword ptr [r12 + 0x28], r9
    *(uint64_t*)0x7fff001fed78 = v8554;

    // 0x140080a9e: mov qword ptr [r12 + 0x80], rbx
    *(uint8_t*)0x7fff001fedd7 = t580;
    *(uint8_t*)0x7fff001fedd6 = t581;
    *(uint8_t*)0x7fff001fedd5 = t582;
    *(uint8_t*)0x7fff001fedd4 = t583;
    *(uint8_t*)0x7fff001fedd3 = t584;
    *(uint8_t*)0x7fff001fedd2 = t585;
    *(uint8_t*)0x7fff001fedd1 = t586;
    *(uint64_t*)0x7fff001fedd0 = v8533;

    // 0x140080aa6: mov qword ptr [r12 + 0xe8], rdx
    *(uint64_t*)0x7fff001fee38 = v8535;

    // 0x140080aae: mov qword ptr [r12 + 0x148], r14
    *(uint8_t*)0x7fff001fee9f = t587;
    *(uint8_t*)0x7fff001fee9e = t588;
    *(uint8_t*)0x7fff001fee9d = t589;
    *(uint8_t*)0x7fff001fee9c = t590;
    *(uint8_t*)0x7fff001fee9b = t591;
    *(uint8_t*)0x7fff001fee9a = t592;
    *(uint8_t*)0x7fff001fee99 = t593;
    *(uint64_t*)0x7fff001fee98 = v8539;

    // 0x140080ac6: mov qword ptr [r12 + 0x168], rsi
    *(uint8_t*)0x7fff001feebf = t594;
    *(uint8_t*)0x7fff001feebe = t595;
    *(uint8_t*)0x7fff001feebd = t596;
    *(uint8_t*)0x7fff001feebc = t597;
    *(uint8_t*)0x7fff001feebb = t598;
    *(uint8_t*)0x7fff001feeba = t599;
    *(uint8_t*)0x7fff001feeb9 = t600;
    *(uint64_t*)0x7fff001feeb8 = v8622;

    // 0x1403fe240: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fef0f = 0x0;
    *(uint8_t*)0x7fff001fef0e = 0x0;
    *(uint8_t*)0x7fff001fef0d = 0x0;
    *(uint8_t*)0x7fff001fef0c = 0x1;
    *(uint8_t*)0x7fff001fef0b = 0x40;
    *(uint8_t*)0x7fff001fef0a = 0x3f;
    *(uint8_t*)0x7fff001fef09 = 0xe2;
    *(uint64_t*)0x7fff001fef08 = 0x1403fe244;

    // 0x14042044d: call 0x14038d2b0
    *(uint64_t*)0x7fff001fed40 = 0x140420452;

    // 0x14038d2b0: mov qword ptr [rsp + 8], rcx
    *(uint64_t*)0x7fff001fed48 = v8663;

    // 0x14038d2c0: mov qword ptr [rsp + 0x30], r8
    *(uint64_t*)0x7fff001fed70 = v8669;

    // 0x14038d2c5: movups xmmword ptr [rsp + 0x38], xmm9
    *(uint128_t*)0x7fff001fed78 = 0x0;

    // 0x14038d2cb: mov qword ptr [rsp + 0x48], r12
    *(uint64_t*)0x7fff001fed88 = v8673;

    // 0x14038d2d0: mov qword ptr [rsp + 0x50], r14
    *(uint8_t*)0x7fff001fed97 = t601;
    *(uint8_t*)0x7fff001fed96 = t602;
    *(uint8_t*)0x7fff001fed95 = t603;
    *(uint8_t*)0x7fff001fed94 = t604;
    *(uint8_t*)0x7fff001fed93 = t605;
    *(uint8_t*)0x7fff001fed92 = t606;
    *(uint8_t*)0x7fff001fed91 = t607;
    *(uint64_t*)0x7fff001fed90 = v8675;

    // 0x14038d2d5: movups xmmword ptr [rsp + 0x58], xmm3
    *(uint128_t*)0x7fff001fed98 = 0x0;

    // 0x14038d2da: movups xmmword ptr [rsp + 0x68], xmm8
    *(uint128_t*)0x7fff001feda8 = 0x0;

    // 0x14038d2e0: movups xmmword ptr [rsp + 0x78], xmm5
    *(uint128_t*)0x7fff001fedb8 = 0x0;

    // 0x14038d2e5: mov qword ptr [rsp + 0x88], rsi
    *(uint8_t*)0x7fff001fedcf = t608;
    *(uint8_t*)0x7fff001fedce = t609;
    *(uint8_t*)0x7fff001fedcd = t610;
    *(uint8_t*)0x7fff001fedcc = t611;
    *(uint8_t*)0x7fff001fedcb = t612;
    *(uint8_t*)0x7fff001fedca = t613;
    *(uint8_t*)0x7fff001fedc9 = t614;
    *(uint64_t*)0x7fff001fedc8 = v8683;

    // 0x14038d2ed: push rax
    *(uint64_t*)0x7fff001fed38 = v8695;

    // 0x14038d2f0: mov qword ptr [rsp + 0x98], rax
    *(uint64_t*)0x7fff001fedd0 = v8949;

    // 0x14038d2f9: movups xmmword ptr [rsp + 0x98], xmm15
    *(uint128_t*)0x7fff001fedd8 = 0x0;

    // 0x14038d302: push rax
    *(uint64_t*)0x7fff001fed38 = v8963;

    // 0x14038d30b: mov qword ptr [rsp + 0xb0], rax
    *(uint64_t*)0x7fff001fede8 = v8997;

    // 0x14038d31c: call 0x14038d3bb
    *(uint64_t*)0x7fff001fed38 = 0x14038d321;

    // 0x14038d3bb: push rax
    *(uint64_t*)0x7fff001fed30 = v9010;

    // 0x14038d3bc: push rbx
    *(uint8_t*)0x7fff001fed2f = t615;
    *(uint8_t*)0x7fff001fed2e = t616;
    *(uint8_t*)0x7fff001fed2d = t617;
    *(uint8_t*)0x7fff001fed2c = t618;
    *(uint8_t*)0x7fff001fed2b = t619;
    *(uint8_t*)0x7fff001fed2a = t620;
    *(uint8_t*)0x7fff001fed29 = t621;
    *(uint64_t*)0x7fff001fed28 = v8713;

    // 0x14038d3cd: mov qword ptr [rsp + 0xd8], rbx
    *(uint64_t*)0x7fff001fee00 = v9072;

    // 0x14038d321: movups xmmword ptr [rsp + 0xc8], xmm14
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint128_t*)0x7fff001fee08 = 0x0;

    // 0x14038d32a: movups xmmword ptr [rsp + 0xd8], xmm6
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint128_t*)0x7fff001fee18 = 0x0;

    // 0x14038d332: mov qword ptr [rsp + 0xe8], r9
    *(uint8_t*)0x7fff001fee2f = t622;
    *(uint8_t*)0x7fff001fee2e = t623;
    *(uint8_t*)0x7fff001fee2d = t624;
    *(uint8_t*)0x7fff001fee2c = t625;
    *(uint8_t*)0x7fff001fee2b = t626;
    *(uint8_t*)0x7fff001fee2a = t627;
    *(uint8_t*)0x7fff001fee29 = t628;
    *(uint64_t*)0x7fff001fee28 = v8693;

    // 0x14038d33a: mov qword ptr [rsp + 0xf0], rax
    *(uint64_t*)0x7fff001fee30 = v9088;

    // 0x14038d342: mov qword ptr [rsp + 0xf8], r13
    *(uint8_t*)0x7fff001fee3f = t629;
    *(uint8_t*)0x7fff001fee3e = t630;
    *(uint8_t*)0x7fff001fee3d = t631;
    *(uint8_t*)0x7fff001fee3c = t632;
    *(uint8_t*)0x7fff001fee3b = t633;
    *(uint8_t*)0x7fff001fee3a = t634;
    *(uint8_t*)0x7fff001fee39 = t635;
    *(uint64_t*)0x7fff001fee38 = v8697;

    // 0x14038d34a: mov qword ptr [rsp + 0x100], r15
    *(uint8_t*)0x7fff001fee47 = t636;
    *(uint8_t*)0x7fff001fee46 = t637;
    *(uint8_t*)0x7fff001fee45 = t638;
    *(uint8_t*)0x7fff001fee44 = t639;
    *(uint8_t*)0x7fff001fee43 = t640;
    *(uint8_t*)0x7fff001fee42 = t641;
    *(uint8_t*)0x7fff001fee41 = t642;
    *(uint64_t*)0x7fff001fee40 = v8699;

    // 0x14038d352: mov qword ptr [rsp + 0x108], r11
    *(uint64_t*)0x7fff001fee48 = v8701;

    // 0x14038d35a: movups xmmword ptr [rsp + 0x110], xmm11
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

    // 0x14038d363: mov qword ptr [rsp + 0x120], rbp
    *(uint8_t*)0x7fff001fee67 = 0x0;
    *(uint8_t*)0x7fff001fee66 = 0x0;
    *(uint8_t*)0x7fff001fee65 = 0x7f;
    *(uint8_t*)0x7fff001fee64 = 0xff;
    *(uint8_t*)0x7fff001fee63 = 0x0;
    *(uint8_t*)0x7fff001fee62 = 0x1f;
    *(uint8_t*)0x7fff001fee61 = 0xef;
    *(uint64_t*)0x7fff001fee60 = v8705;

    // 0x14038d36b: mov qword ptr [rsp + 0x128], r10
    *(uint8_t*)0x7fff001fee6f = 0x0;
    *(uint8_t*)0x7fff001fee6e = 0x0;
    *(uint8_t*)0x7fff001fee6d = 0x0;
    *(uint8_t*)0x7fff001fee6c = 0x0;
    *(uint8_t*)0x7fff001fee6b = 0x0;
    *(uint8_t*)0x7fff001fee6a = 0x0;
    *(uint8_t*)0x7fff001fee69 = 0x0;
    *(uint64_t*)0x7fff001fee68 = v8707;

    // 0x14038d373: movups xmmword ptr [rsp + 0x130], xmm4
    *(uint8_t*)0x7fff001fee7f = 0x0;
    *(uint8_t*)0x7fff001fee7e = 0x0;
    *(uint8_t*)0x7fff001fee7d = 0x0;
    *(uint8_t*)0x7fff001fee7c = 0x0;
    *(uint8_t*)0x7fff001fee7b = 0x0;
    *(uint8_t*)0x7fff001fee7a = 0x0;
    *(uint8_t*)0x7fff001fee79 = 0x0;
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x0;
    *(uint8_t*)0x7fff001fee74 = 0x0;
    *(uint8_t*)0x7fff001fee73 = 0x0;
    *(uint8_t*)0x7fff001fee72 = 0x0;
    *(uint8_t*)0x7fff001fee71 = 0x0;
    *(uint128_t*)0x7fff001fee70 = 0x0;

    // 0x14038d37b: movups xmmword ptr [rsp + 0x140], xmm10
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x0;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x0;
    *(uint8_t*)0x7fff001fee87 = 0x0;
    *(uint8_t*)0x7fff001fee86 = 0x0;
    *(uint8_t*)0x7fff001fee85 = 0x0;
    *(uint8_t*)0x7fff001fee84 = 0x0;
    *(uint8_t*)0x7fff001fee83 = 0x0;
    *(uint8_t*)0x7fff001fee82 = 0x0;
    *(uint8_t*)0x7fff001fee81 = 0x0;
    *(uint128_t*)0x7fff001fee80 = 0x0;

    // 0x14038d384: mov qword ptr [rsp + 0x150], rbx
    *(uint8_t*)0x7fff001fee97 = t643;
    *(uint8_t*)0x7fff001fee96 = t644;
    *(uint8_t*)0x7fff001fee95 = t645;
    *(uint8_t*)0x7fff001fee94 = t646;
    *(uint8_t*)0x7fff001fee93 = t647;
    *(uint8_t*)0x7fff001fee92 = t648;
    *(uint8_t*)0x7fff001fee91 = t649;
    *(uint64_t*)0x7fff001fee90 = v9085;

    // 0x14038d38c: mov qword ptr [rsp + 0x158], rdi
    *(uint64_t*)0x7fff001fee98 = v8715;

    // 0x14038d394: movups xmmword ptr [rsp + 0x160], xmm0
    *(uint8_t*)0x7fff001feeaf = 0x0;
    *(uint8_t*)0x7fff001feeae = 0x0;
    *(uint8_t*)0x7fff001feead = 0x0;
    *(uint8_t*)0x7fff001feeac = 0x0;
    *(uint128_t*)0x7fff001feea0 = 0x0;

    // 0x14038d39c: mov qword ptr [rsp + 0x170], rdx
    *(uint8_t*)0x7fff001feeb7 = t650;
    *(uint8_t*)0x7fff001feeb6 = t651;
    *(uint8_t*)0x7fff001feeb5 = t652;
    *(uint8_t*)0x7fff001feeb4 = t653;
    *(uint8_t*)0x7fff001feeb3 = t654;
    *(uint8_t*)0x7fff001feeb2 = t655;
    *(uint8_t*)0x7fff001feeb1 = t656;
    *(uint64_t*)0x7fff001feeb0 = v8719;

    // 0x14038d3a4: movups xmmword ptr [rsp + 0x178], xmm1
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0x0;
    *(uint8_t*)0x7fff001feec4 = 0x0;
    *(uint8_t*)0x7fff001feec3 = 0x0;
    *(uint8_t*)0x7fff001feec2 = 0x0;
    *(uint8_t*)0x7fff001feec1 = 0x0;
    *(uint8_t*)0x7fff001feebb = 0x0;
    *(uint8_t*)0x7fff001feeba = 0x0;
    *(uint8_t*)0x7fff001feeb9 = 0x0;
    *(uint128_t*)0x7fff001feeb8 = 0x0;

    // 0x14038d3ac: movups xmmword ptr [rsp + 0x188], xmm13
    *(uint128_t*)0x7fff001feec8 = 0x0;

    // 0x14189ddcd: mov qword ptr [r12 + 0x198], rcx
    *(uint64_t*)0x7fff001feee0 = v9388;

    // 0x14038efd4: test rax, rax
    *(bytes<0>*)<sym> = v9410;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x0;
    *(uint8_t*)0x7fff001fec8c = 0x0;
    *(uint8_t*)0x7fff001fec8b = 0x0;
    *(uint8_t*)0x7fff001fec8a = 0x0;
    *(uint8_t*)0x7fff001fec89 = 0x0;
    *(uint8_t*)0x7fff001fec88 = 0x0;
    *(uint128_t*)0x7fff001fec80 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffe80;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x0;
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x0;
    *(uint8_t*)0x7fff001fec98 = 0x0;
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x0;
    *(uint8_t*)0x7fff001fec94 = 0x0;
    *(uint8_t*)0x7fff001fec93 = 0x0;
    *(uint8_t*)0x7fff001fec92 = 0x0;
    *(uint8_t*)0x7fff001fec91 = 0x0;
    *(uint128_t*)0x7fff001fec90 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffe90;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x0;
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0x0;
    *(uint8_t*)0x7fff001feca8 = 0xb;
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint128_t*)0x7fff001feca0 = 0xb0000000000000000;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffea0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint8_t*)0x7fff001fecb8 = 0x0;
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint128_t*)0x7fff001fecb0 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffeb0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t657;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feccf = v8847;
    *(uint8_t*)0x7fff001fecce = v8848;
    *(uint8_t*)0x7fff001feccd = v8849;
    *(uint8_t*)0x7fff001feccc = v8850;
    *(uint8_t*)0x7fff001feccb = v8851;
    *(uint8_t*)0x7fff001fecca = v8852;
    *(uint8_t*)0x7fff001fecc9 = v8853;
    *(uint8_t*)0x7fff001fecc7 = v8836;
    *(uint8_t*)0x7fff001fecc6 = v8837;
    *(uint8_t*)0x7fff001fecc5 = v8838;
    *(uint8_t*)0x7fff001fecc4 = v8839;
    *(uint8_t*)0x7fff001fecc3 = v8840;
    *(uint8_t*)0x7fff001fecc2 = v8841;
    *(uint8_t*)0x7fff001fecc1 = v8842;
    *(uint128_t*)0x7fff001fecc0 = v9595;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffec0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint8_t*)0x7fff001fecd8 = 0x0;
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint128_t*)0x7fff001fecd0 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffed0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint8_t*)0x7fff001fece8 = 0x0;
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint128_t*)0x7fff001fece0 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffee0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint8_t*)0x7fff001fecf8 = 0x0;
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint128_t*)0x7fff001fecf0 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffef0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t658;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fed0f = v8953;
    *(uint8_t*)0x7fff001fed0e = v8954;
    *(uint8_t*)0x7fff001fed0d = v8955;
    *(uint8_t*)0x7fff001fed0c = v8956;
    *(uint8_t*)0x7fff001fed0b = v8957;
    *(uint8_t*)0x7fff001fed0a = v8958;
    *(uint8_t*)0x7fff001fed09 = v8959;
    *(uint8_t*)0x7fff001fed08 = v8960;
    *(uint8_t*)0x7fff001fed07 = v8915;
    *(uint8_t*)0x7fff001fed06 = v8916;
    *(uint8_t*)0x7fff001fed05 = v8917;
    *(uint8_t*)0x7fff001fed04 = v8918;
    *(uint8_t*)0x7fff001fed03 = v8919;
    *(uint8_t*)0x7fff001fed02 = v8920;
    *(uint8_t*)0x7fff001fed01 = v8921;
    *(uint128_t*)0x7fff001fed00 = v9748;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff00;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint8_t*)0x7fff001fed18 = 0x0;
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint128_t*)0x7fff001fed10 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff10;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint128_t*)0x7fff001fed20 = 0x7fff001fef08;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff20;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x1;
    *(uint8_t*)0x7fff001fed3b = 0x40;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x3d;
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint128_t*)0x7fff001fed30 = 0x140003dc30000000000000000;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff30;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint128_t*)0x7fff001fed40 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff40;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint128_t*)0x7fff001fed50 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff50;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t659;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fed6f = v9143;
    *(uint8_t*)0x7fff001fed6e = v9144;
    *(uint8_t*)0x7fff001fed6d = v9145;
    *(uint8_t*)0x7fff001fed6c = v9146;
    *(uint8_t*)0x7fff001fed6b = v9147;
    *(uint8_t*)0x7fff001fed6a = v9148;
    *(uint8_t*)0x7fff001fed69 = v9149;
    *(uint8_t*)0x7fff001fed67 = v9132;
    *(uint8_t*)0x7fff001fed66 = v9133;
    *(uint8_t*)0x7fff001fed65 = v9134;
    *(uint8_t*)0x7fff001fed64 = v9135;
    *(uint8_t*)0x7fff001fed63 = v9136;
    *(uint8_t*)0x7fff001fed62 = v9137;
    *(uint8_t*)0x7fff001fed61 = v9138;
    *(uint128_t*)0x7fff001fed60 = v9977;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff60;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t660;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fed7f = v9165;
    *(uint8_t*)0x7fff001fed7e = v9166;
    *(uint8_t*)0x7fff001fed7d = v9167;
    *(uint8_t*)0x7fff001fed7c = v9168;
    *(uint8_t*)0x7fff001fed7b = v9169;
    *(uint8_t*)0x7fff001fed7a = v9170;
    *(uint8_t*)0x7fff001fed79 = v9171;
    *(uint8_t*)0x7fff001fed77 = v9154;
    *(uint8_t*)0x7fff001fed76 = v9155;
    *(uint8_t*)0x7fff001fed75 = v9156;
    *(uint8_t*)0x7fff001fed74 = v9157;
    *(uint8_t*)0x7fff001fed73 = v9158;
    *(uint8_t*)0x7fff001fed72 = v9159;
    *(uint8_t*)0x7fff001fed71 = v9160;
    *(uint128_t*)0x7fff001fed70 = v10016;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff70;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint128_t*)0x7fff001fed80 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff80;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint128_t*)0x7fff001fed90 = 0x7fff001fef900000000000000000;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff90;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint128_t*)0x7fff001feda0 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffa0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint128_t*)0x7fff001fedb0 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffb0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t661;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fedcf = v9266;
    *(uint8_t*)0x7fff001fedce = v9267;
    *(uint8_t*)0x7fff001fedcd = v9268;
    *(uint8_t*)0x7fff001fedcc = v9269;
    *(uint8_t*)0x7fff001fedcb = v9270;
    *(uint8_t*)0x7fff001fedca = v9271;
    *(uint8_t*)0x7fff001fedc9 = v9272;
    *(uint8_t*)0x7fff001fedc7 = v9247;
    *(uint8_t*)0x7fff001fedc6 = v9248;
    *(uint8_t*)0x7fff001fedc5 = v9249;
    *(uint8_t*)0x7fff001fedc4 = v9250;
    *(uint8_t*)0x7fff001fedc3 = v9251;
    *(uint8_t*)0x7fff001fedc2 = v9252;
    *(uint8_t*)0x7fff001fedc1 = v9253;
    *(uint128_t*)0x7fff001fedc0 = v10207;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffc0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint128_t*)0x7fff001fedd0 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffd0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t662;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fedef = v9307;
    *(uint8_t*)0x7fff001fedee = v9308;
    *(uint8_t*)0x7fff001feded = v9309;
    *(uint8_t*)0x7fff001fedec = v9310;
    *(uint8_t*)0x7fff001fedeb = v9311;
    *(uint8_t*)0x7fff001fedea = v9312;
    *(uint8_t*)0x7fff001fede9 = v9313;
    *(uint8_t*)0x7fff001fede7 = v9288;
    *(uint8_t*)0x7fff001fede6 = v9289;
    *(uint8_t*)0x7fff001fede5 = v9290;
    *(uint8_t*)0x7fff001fede4 = v9291;
    *(uint8_t*)0x7fff001fede3 = v9292;
    *(uint8_t*)0x7fff001fede2 = v9293;
    *(uint8_t*)0x7fff001fede1 = v9294;
    *(uint128_t*)0x7fff001fede0 = v10284;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffe0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint128_t*)0x7fff001fedf0 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffff0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint128_t*)0x7fff001fee00 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141d0f8aa: mov qword ptr [rcx - 8], r14
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x7f;
    *(uint8_t*)0x7fff001fef04 = 0xff;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x1f;
    *(uint8_t*)0x7fff001fef01 = 0xef;
    *(uint64_t*)0x7fff001fef00 = v10436;

    // 0x141d0f8ae: mov qword ptr [rcx - 0x10], rbx
    *(uint8_t*)0x7fff001feeff = t663;
    *(uint8_t*)0x7fff001feefe = t664;
    *(uint8_t*)0x7fff001feefd = t665;
    *(uint8_t*)0x7fff001feefc = t666;
    *(uint8_t*)0x7fff001feefb = t667;
    *(uint8_t*)0x7fff001feefa = t668;
    *(uint8_t*)0x7fff001feef9 = t669;
    *(uint64_t*)0x7fff001feef8 = v10434;

    // 0x141d0f8b2: mov qword ptr [rcx - 0x18], r9
    *(uint8_t*)0x7fff001feef7 = t670;
    *(uint8_t*)0x7fff001feef6 = t671;
    *(uint8_t*)0x7fff001feef5 = t672;
    *(uint8_t*)0x7fff001feef4 = t673;
    *(uint8_t*)0x7fff001feef3 = t674;
    *(uint8_t*)0x7fff001feef2 = t675;
    *(uint8_t*)0x7fff001feef1 = t676;
    *(uint64_t*)0x7fff001feef0 = v10424;

    // 0x141d0f8b6: mov qword ptr [rcx - 0x20], r11
    *(uint8_t*)0x7fff001feeef = t677;
    *(uint8_t*)0x7fff001feeee = t678;
    *(uint8_t*)0x7fff001feeed = t679;
    *(uint8_t*)0x7fff001feeec = t680;
    *(uint8_t*)0x7fff001feeeb = t681;
    *(uint8_t*)0x7fff001feeea = t682;
    *(uint8_t*)0x7fff001feee9 = t683;
    *(uint64_t*)0x7fff001feee8 = v10432;

    // 0x141d0f8ba: mov qword ptr [rcx - 0x28], r8
    *(uint8_t*)0x7fff001feee7 = 0x0;
    *(uint8_t*)0x7fff001feee6 = 0x0;
    *(uint8_t*)0x7fff001feee5 = 0x60;
    *(uint8_t*)0x7fff001feee4 = 0x0;
    *(uint8_t*)0x7fff001feee3 = 0x0;
    *(uint8_t*)0x7fff001feee2 = 0x0;
    *(uint8_t*)0x7fff001feee1 = 0x4;
    *(uint64_t*)0x7fff001feee0 = v10422;

    // 0x141d0f8be: mov qword ptr [rcx - 0x30], r10
    *(uint8_t*)0x7fff001feedf = t684;
    *(uint8_t*)0x7fff001feede = t685;
    *(uint8_t*)0x7fff001feedd = t686;
    *(uint8_t*)0x7fff001feedc = t687;
    *(uint8_t*)0x7fff001feedb = t688;
    *(uint8_t*)0x7fff001feeda = t689;
    *(uint8_t*)0x7fff001feed9 = t690;
    *(uint64_t*)0x7fff001feed8 = v10426;

    // 0x141d0f8c2: mov qword ptr [rcx - 0x38], r13
    *(uint8_t*)0x7fff001feed7 = 0x0;
    *(uint8_t*)0x7fff001feed6 = 0x0;
    *(uint8_t*)0x7fff001feed5 = 0x0;
    *(uint8_t*)0x7fff001feed4 = 0x0;
    *(uint8_t*)0x7fff001feed3 = 0x0;
    *(uint8_t*)0x7fff001feed2 = 0x0;
    *(uint8_t*)0x7fff001feed1 = 0x0;
    *(uint64_t*)0x7fff001feed0 = v10440;

    // 0x141d0f8c6: mov qword ptr [rcx - 0x40], r15
    *(uint8_t*)0x7fff001feecf = t691;
    *(uint8_t*)0x7fff001feece = t692;
    *(uint8_t*)0x7fff001feecd = t693;
    *(uint8_t*)0x7fff001feecc = t694;
    *(uint8_t*)0x7fff001feecb = t695;
    *(uint8_t*)0x7fff001feeca = t696;
    *(uint8_t*)0x7fff001feec9 = t697;
    *(uint64_t*)0x7fff001feec8 = v10438;

    // 0x141d0f8ca: mov qword ptr [rcx - 0x68], rsi
    *(uint8_t*)0x7fff001feea7 = 0x0;
    *(uint8_t*)0x7fff001feea6 = 0x0;
    *(uint8_t*)0x7fff001feea5 = 0x0;
    *(uint8_t*)0x7fff001feea4 = 0x0;
    *(uint8_t*)0x7fff001feea3 = 0x0;
    *(uint8_t*)0x7fff001feea2 = 0x0;
    *(uint8_t*)0x7fff001feea1 = 0x0;
    *(uint64_t*)0x7fff001feea0 = v10418;

    // 0x141d0f8ce: mov dword ptr [rcx - 0x60], edi
    *(uint8_t*)0x7fff001feeab = 0x0;
    *(uint8_t*)0x7fff001feeaa = 0x0;
    *(uint8_t*)0x7fff001feea9 = 0x0;
    *(uint32_t*)0x7fff001feea8 = 0xb;

    // 0x141d0f8d5: mov qword ptr [rcx - 0x70], 0xeacde35
    *(uint8_t*)0x7fff001fee9f = 0x0;
    *(uint8_t*)0x7fff001fee9e = 0x0;
    *(uint8_t*)0x7fff001fee9d = 0x0;
    *(uint8_t*)0x7fff001fee9c = 0x0;
    *(uint8_t*)0x7fff001fee9b = 0xe;
    *(uint8_t*)0x7fff001fee9a = 0xac;
    *(uint8_t*)0x7fff001fee99 = 0xde;
    *(uint64_t*)0x7fff001fee98 = 0xeacde35;

    // 0x141d0f8dd: mov qword ptr [rax + 0x373f55], rsi
    *(uint8_t*)0x140377d1f = 0x0;
    *(uint8_t*)0x140377d1e = 0x0;
    *(uint8_t*)0x140377d1d = 0x7f;
    *(uint8_t*)0x140377d1c = 0xff;
    *(uint8_t*)0x140377d1b = 0x0;
    *(uint8_t*)0x140377d1a = 0x1f;
    *(uint8_t*)0x140377d19 = 0xee;
    *(uint64_t*)0x140377d18 = v10550;

    // 0x141d0f8e4: mov dword ptr [rcx - 0x4c], 0x1000
    *(uint8_t*)0x7fff001feebf = 0x0;
    *(uint8_t*)0x7fff001feebe = 0x0;
    *(uint8_t*)0x7fff001feebd = 0x10;
    *(uint8_t*)0x7fff001feebc = 0x0;
    *(uint32_t*)0x7fff001feebc = 0x1000;

    // 0x141d0f8ef: mov qword ptr [r12 + 0x40], rsi
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x7f;
    *(uint8_t*)0x7fff001fecc4 = 0xff;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x1f;
    *(uint8_t*)0x7fff001fecc1 = 0xee;
    *(uint64_t*)0x7fff001fecc0 = v10581;

    // 0x141d0f901: mov qword ptr [r12 + 0x48], rsi
    *(uint8_t*)0x7fff001feccf = t698;
    *(uint8_t*)0x7fff001fecce = t699;
    *(uint8_t*)0x7fff001feccd = t700;
    *(uint8_t*)0x7fff001feccc = t701;
    *(uint8_t*)0x7fff001feccb = t702;
    *(uint8_t*)0x7fff001fecca = t703;
    *(uint8_t*)0x7fff001fecc9 = t704;
    *(uint64_t*)0x7fff001fecc8 = v10596;

    // 0x141d0f906: mov qword ptr [r12 + 0x80], 0
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = 0x0;

    // 0x141d0f919: mov qword ptr [r12 + 0xa0], rsi
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x7f;
    *(uint8_t*)0x7fff001fed24 = 0xff;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x1f;
    *(uint8_t*)0x7fff001fed21 = 0xee;
    *(uint64_t*)0x7fff001fed20 = v10625;

    // 0x141d0f921: mov qword ptr [r12 + 0xe8], 0x1000
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x10;
    *(uint64_t*)0x7fff001fed68 = 0x1000;

    // 0x141d0f92d: mov qword ptr [r12 + 0xf0], 0x2000000
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x2;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = 0x2000000;

    // 0x141d0f946: mov qword ptr [r12 + 0xf8], rsi
    *(uint8_t*)0x7fff001fed7f = t705;
    *(uint8_t*)0x7fff001fed7e = t706;
    *(uint8_t*)0x7fff001fed7d = t707;
    *(uint8_t*)0x7fff001fed7c = t708;
    *(uint8_t*)0x7fff001fed7b = t709;
    *(uint8_t*)0x7fff001fed7a = t710;
    *(uint8_t*)0x7fff001fed79 = t711;
    *(uint64_t*)0x7fff001fed78 = v10662;

    // 0x141d0f952: mov qword ptr [r12 + 0x118], rcx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x7f;
    *(uint8_t*)0x7fff001fed9c = 0xff;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x1f;
    *(uint8_t*)0x7fff001fed99 = 0xee;
    *(uint64_t*)0x7fff001fed98 = v10680;

    // 0x141d0f967: mov qword ptr [r12 + 0x148], rcx
    *(uint8_t*)0x7fff001fedcf = t712;
    *(uint8_t*)0x7fff001fedce = t713;
    *(uint8_t*)0x7fff001fedcd = t714;
    *(uint8_t*)0x7fff001fedcc = t715;
    *(uint8_t*)0x7fff001fedcb = t716;
    *(uint8_t*)0x7fff001fedca = t717;
    *(uint8_t*)0x7fff001fedc9 = t718;
    *(uint64_t*)0x7fff001fedc8 = v10701;

    // 0x14130e989: mov qword ptr [rax + 8], rdi
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x1;
    *(uint8_t*)0x7fff001fee4b = 0x40;
    *(uint8_t*)0x7fff001fee4a = 0x1b;
    *(uint8_t*)0x7fff001fee49 = 0x8;
    *(uint64_t*)0x7fff001fee48 = v10737;

    // 0x14130e98d: mov qword ptr [r12], rsi
    *(uint8_t*)0x7fff001fec87 = t719;
    *(uint8_t*)0x7fff001fec86 = t720;
    *(uint8_t*)0x7fff001fec85 = t721;
    *(uint8_t*)0x7fff001fec84 = t722;
    *(uint8_t*)0x7fff001fec83 = t723;
    *(uint8_t*)0x7fff001fec82 = t724;
    *(uint8_t*)0x7fff001fec81 = t725;
    *(uint64_t*)0x7fff001fec80 = v10735;

    // 0x14130e991: mov qword ptr [r12 + 0x168], rdx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x10;
    *(uint64_t*)0x7fff001fede8 = v10733;

    // 0x14045d394: call 0x14038d3d8
    *(uint8_t*)0x7fff001fec7f = 0x0;
    *(uint8_t*)0x7fff001fec7e = 0x0;
    *(uint8_t*)0x7fff001fec7d = 0x0;
    *(uint8_t*)0x7fff001fec7c = 0x1;
    *(uint8_t*)0x7fff001fec7b = 0x40;
    *(uint8_t*)0x7fff001fec7a = 0x45;
    *(uint8_t*)0x7fff001fec79 = 0xd3;
    *(uint64_t*)0x7fff001fec78 = 0x14045d399;

    // 0x14045d3a1: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x45;
    *(uint8_t*)0x7fff001fee39 = 0xd3;
    *(uint64_t*)0x7fff001fee38 = 0x14045d3a5;

    // 0x1401b087e: push rsi
    *(uint8_t*)0x7fff001fee37 = 0x0;
    *(uint8_t*)0x7fff001fee36 = 0x0;
    *(uint8_t*)0x7fff001fee35 = 0x0;
    *(uint8_t*)0x7fff001fee34 = 0x0;
    *(uint8_t*)0x7fff001fee33 = 0x0;
    *(uint8_t*)0x7fff001fee32 = 0x0;
    *(uint8_t*)0x7fff001fee31 = 0x0;
    *(uint64_t*)0x7fff001fee30 = v10815;

    // 0x1401b087f: push rdi
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v10847;

    // 0x1401b0880: push rbx
    *(uint8_t*)0x7fff001fee27 = t726;
    *(uint8_t*)0x7fff001fee26 = t727;
    *(uint8_t*)0x7fff001fee25 = t728;
    *(uint8_t*)0x7fff001fee24 = t729;
    *(uint8_t*)0x7fff001fee23 = t730;
    *(uint8_t*)0x7fff001fee22 = t731;
    *(uint8_t*)0x7fff001fee21 = t732;
    *(uint64_t*)0x7fff001fee20 = v10845;

    // 0x1401b090a: call r9
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x1;
    *(uint8_t*)0x7fff001fedfb = 0x40;
    *(uint8_t*)0x7fff001fedfa = 0x1b;
    *(uint8_t*)0x7fff001fedf9 = 0x9;
    *(uint64_t*)0x7fff001fedf8 = 0x1401b090d;

    // 0x7ef24d32e412e4a8: add byte ptr [rax], al
    *(uint8_t*)0x107df725c1f9f68a = t733;
    *(uint8_t*)0x107df725c1f9f68a = t733;

    // 0x7ef24d32e412e4aa: add byte ptr [rax], al
    *(uint8_t*)0x107df725c1f9f68a = t734;
    *(uint8_t*)0x107df725c1f9f68a = t734;

    // 0x7ef24d32e412e4ac: add byte ptr [rax], al
    *(uint8_t*)0x107df725c1f9f68a = t735;
    *(uint8_t*)0x107df725c1f9f68a = t735;

    // 0x7ef24d32e412e4ae: add byte ptr [rax], al
    *(uint8_t*)0x107df725c1f9f68a = t736;
    *(uint8_t*)0x107df725c1f9f68a = t736;

    // 0x7ef24d32e412e4b0: add byte ptr [rax], al
    *(uint8_t*)0x107df725c1f9f68a = t737;
    *(uint8_t*)0x107df725c1f9f68a = t737;

    // 0x7ef24d32e412e4b2: add byte ptr [rax], al
    *(uint8_t*)0x107df725c1f9f68a = t738;
    *(uint8_t*)0x107df725c1f9f68a = t738;

    // 0x7ef24d32e412e4b4: add byte ptr [rax], al
    *(uint8_t*)0x107df725c1f9f68a = t739;
    *(uint8_t*)0x107df725c1f9f68a = t739;

    // 0x7ef24d32e412e4b6: add byte ptr [rax], al
    *(uint8_t*)0x107df725c1f9f68a = t740;
    *(uint8_t*)0x107df725c1f9f68a = t740;

    // 0x7ef24d32e412e4b8: add byte ptr [rax], al
    *(uint8_t*)0x107df725c1f9f68a = t741;
    *(uint8_t*)0x107df725c1f9f68a = t741;

    // 0x7ef24d32e412e4ba: add byte ptr [rax], al
    *(uint8_t*)0x107df725c1f9f68a = t742;
    *(uint8_t*)0x107df725c1f9f68a = t742;

    // 0x7ef24d32e412e4bc: add byte ptr [rax], al
    *(uint8_t*)0x107df725c1f9f68a = t743;
    *(uint8_t*)0x107df725c1f9f68a = t743;

    // 0x7ef24d32e412e4be: add byte ptr [rax], al
    *(uint8_t*)0x107df725c1f9f68a = t744;
    *(uint8_t*)0x107df725c1f9f68a = t744;

    // 0x7ef24d32e412e4c0: add byte ptr [rax], al
    *(uint8_t*)0x107df725c1f9f68a = t745;
    *(uint8_t*)0x107df725c1f9f68a = t745;

    // 0x7ef24d32e412e4c2: add byte ptr [rax], al
    *(uint8_t*)0x107df725c1f9f68a = t746;
    *(uint8_t*)0x107df725c1f9f68a = t746;

    // 0x7ef24d32e412e4c4: add byte ptr [rax], al
    *(uint8_t*)0x107df725c1f9f68a = t747;
    *(uint8_t*)0x107df725c1f9f68a = t747;

    // 0x7ef24d32e412e4c6: add byte ptr [rax], al
    *(uint8_t*)0x107df725c1f9f68a = t748;
    *(uint8_t*)0x107df725c1f9f68a = t748;

    // 0x7ef24d32e412e4c8: add byte ptr [rax], al
    *(uint8_t*)0x107df725c1f9f68a = t749;
    *(uint8_t*)0x107df725c1f9f68a = t749;

    // 0x7ef24d32e412e4ca: add byte ptr [rax], al
    *(uint8_t*)0x107df725c1f9f68a = t750;
    *(uint8_t*)0x107df725c1f9f68a = t750;

    // 0x7ef24d32e412e4cc: add byte ptr [rax], al
    *(uint8_t*)0x107df725c1f9f68a = t751;
    *(uint8_t*)0x107df725c1f9f68a = t751;

    // 0x7ef24d32e412e4ce: add byte ptr [rax], al
    *(uint8_t*)0x107df725c1f9f68a = t752;
    *(uint8_t*)0x107df725c1f9f68a = t752;

    // 0x7ef24d32e412e4d0: add byte ptr [rax], al
    *(uint8_t*)0x107df725c1f9f68a = t753;
    *(uint8_t*)0x107df725c1f9f68a = t753;

    // 0x7ef24d32e412e4d2: add byte ptr [rax], al
    *(uint8_t*)0x107df725c1f9f68a = t754;
    *(uint8_t*)0x107df725c1f9f68a = t754;

    // 0x7ef24d32e412e4d4: add byte ptr [rax], al
    *(uint8_t*)0x107df725c1f9f68a = t755;
    *(uint8_t*)0x107df725c1f9f68a = t755;

    // 0x7ef24d32e412e4d6: add byte ptr [rax], al
    *(uint8_t*)0x107df725c1f9f68a = t756;
    *(uint8_t*)0x107df725c1f9f68a = t756;

    // 0x7ef24d32e412e4d8: add byte ptr [rax], al
    *(uint8_t*)0x107df725c1f9f68a = t757;
    *(uint8_t*)0x107df725c1f9f68a = t757;

    // 0x7ef24d32e412e4da: add byte ptr [rax], al
    *(uint8_t*)0x107df725c1f9f68a = t758;
    *(uint8_t*)0x107df725c1f9f68a = t758;

    // 0x7ef24d32e412e4dc: add byte ptr [rax], al
    *(uint8_t*)0x107df725c1f9f68a = t759;
    *(uint8_t*)0x107df725c1f9f68a = t759;

    // 0x7ef24d32e412e4de: add byte ptr [rax], al
    *(uint8_t*)0x107df725c1f9f68a = t760;
    *(uint8_t*)0x107df725c1f9f68a = t760;

    // 0x7ef24d32e412e4e0: add byte ptr [rax], al
    *(uint8_t*)0x107df725c1f9f68a = t761;
    *(uint8_t*)0x107df725c1f9f68a = t761;

    // 0x7ef24d32e412e4e2: add byte ptr [rax], al
    *(uint8_t*)0x107df725c1f9f68a = t762;
    *(uint8_t*)0x107df725c1f9f68a = t762;

    // 0x7ef24d32e412e4e4: add byte ptr [rax], al
    *(uint8_t*)0x107df725c1f9f68a = t763;
    *(uint8_t*)0x107df725c1f9f68a = t763;

    // 0x7ef24d32e412e4e6: add byte ptr [rax], al
    *(uint8_t*)0x107df725c1f9f68a = t764;
    *(uint8_t*)0x107df725c1f9f68a = t764;

    // 0x7ef24d32e412e4e8: add byte ptr [rax], al
    *(uint8_t*)0x107df725c1f9f68a = t765;
    *(uint8_t*)0x107df725c1f9f68a = t765;

    // 0x7ef24d32e412e4ea: add byte ptr [rax], al
    *(uint8_t*)0x107df725c1f9f68a = t766;
    *(uint8_t*)0x107df725c1f9f68a = t766;

    // 0x7ef24d32e412e4ec: add byte ptr [rax], al
    *(uint8_t*)0x107df725c1f9f68a = t767;
    *(uint8_t*)0x107df725c1f9f68a = t767;

    // 0x7ef24d32e412e4ee: add byte ptr [rax], al
    *(uint8_t*)0x107df725c1f9f68a = t768;
    *(uint8_t*)0x107df725c1f9f68a = t768;

    // 0x7ef24d32e412e4f0: add byte ptr [rax], al
    *(uint8_t*)0x107df725c1f9f68a = t769;
    *(uint8_t*)0x107df725c1f9f68a = t769;

    // 0x7ef24d32e412e4f2: add byte ptr [rax], al
    *(uint8_t*)0x107df725c1f9f68a = t770;
    *(uint8_t*)0x107df725c1f9f68a = t770;

    // 0x7ef24d32e412e4f4: add byte ptr [rax], al
    *(uint8_t*)0x107df725c1f9f68a = t771;
    *(uint8_t*)0x107df725c1f9f68a = t771;

    // 0x7ef24d32e412e4f6: add byte ptr [rax], al
    *(uint8_t*)0x107df725c1f9f68a = t772;
    *(uint8_t*)0x107df725c1f9f68a = t772;

    // 0x7ef24d32e412e4f8: add byte ptr [rax], al
    *(uint8_t*)0x107df725c1f9f68a = t773;
    *(uint8_t*)0x107df725c1f9f68a = t773;
```
