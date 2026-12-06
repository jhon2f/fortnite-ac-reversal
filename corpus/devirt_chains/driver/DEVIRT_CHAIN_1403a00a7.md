# Devirtualized pseudocode — chain driver_1403a00a7

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403a00a7` |
| seed | `0x1bd679e94b55ff63` |
| insns_emulated | `3391` |
| expected_insns | `877` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xc7ac146427048ae1` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 888 |
| raw mem_writes | 5959 |
| stmts after lifting | 2139 |
| constant-only writes before fold | 1145 |
| constant-only writes after fold  | 1145 |
| byte-stores coalesced | 118 |
| stmts killed by DCE | 665 |
| CSE duplicate RHS avoided | 64 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.63 |

## Final register state (meta.final_regs)

```
   rax = 0xc7ac146427047829
   rcx = 0x0
   rdx = 0x0
   r12 = 0x0
   r13 = 0x0
   rsp = 0x7fff001feed8
   rip = 0xc7ac146427048ae3
```

## CSE common sub-expressions

```
    t1 = zext<?>(v3169)
    t2 = zext<?>(v4025)
    t3 = zext<?>(v4047)
    t4 = zext<?>(v4056)
    t5 = zext<?>(v4065)
    t6 = zext<?>(v4078)
    t7 = zext<?>(v4087)
    t8 = (v4349 ^ v4345)
    t9 = (v4351 * v4345)
   t10 = (v4362 >> 0x3c)
   t11 = (v4371 >> 0x20)
   t12 = (v4373 >> (zext<64>(extract<7:0>(v4364)) & 0x3f))
   t13 = (v4380 ^ v4358)
   t14 = (v4399 * v4345)
   t15 = (v4412 ^ v4410)
   t16 = (v4414 * v4410)
   t17 = (v4425 >> 0x3c)
   t18 = (v4434 >> 0x20)
   t19 = (v4436 >> (zext<64>(extract<7:0>(v4427)) & 0x3f))
   t20 = (v4443 ^ v4421)
   t21 = (v4450 * v4410)
   t22 = (v4457 ^ v4406)
   t23 = (v4470 ^ v4468)
   t24 = (v4472 * v4468)
   t25 = (v4483 >> 0x3c)
   t26 = (v4492 >> 0x20)
   t27 = (v4494 >> (zext<64>(extract<7:0>(v4485)) & 0x3f))
   t28 = (v4508 + v4461)
   t29 = (v4501 ^ v4479)
   t30 = (v4518 * v4468)
   t31 = (v4525 ^ v4406)
   t32 = (v4538 ^ v4536)
   t33 = (v4540 * v4536)
   t34 = (v4551 >> 0x3c)
   t35 = (v4560 >> 0x20)
   t36 = (v4562 >> (zext<64>(extract<7:0>(v4553)) & 0x3f))
   t37 = (v4576 ^ v4529)
   t38 = (v4569 ^ v4547)
   t39 = (v4585 * v4536)
   t40 = (v4592 ^ v4406)
   t41 = (v4603 ^ v4596)
   t42 = (v4605 | v4578)
   t43 = concat(0x0, ((v4660 == 1) ? 0x1 : 0x0))
   t44 = (v4347 ^ v4664)
   t45 = (v4666 * v4664)
   t46 = (v4677 >> 0x3c)
   t47 = (v4686 >> 0x20)
   t48 = (v4688 >> (zext<64>(extract<7:0>(v4679)) & 0x3f))
   t49 = (v4695 ^ v4673)
   t50 = (v4711 * v4664)
   t51 = (v4718 ^ v4406)
   t52 = concat(0x0, ((v4744 == 1) ? 0x1 : 0x0))
   t53 = zext<?>(v4790)
   t54 = (v4791 * v4510)
   t55 = (v4875 - v4798)
   t56 = (v4877 + 0x54123)
   t57 = (v4906 + v4798)
   t58 = (v5186 - v5193)
   t59 = (v5209 + v5201)
   t60 = (v5235 ^ v5231)
   t61 = (v5237 * v5231)
   t62 = (v5248 >> 0x3c)
   t63 = (v5257 >> 0x20)
   t64 = (v5259 >> (zext<64>(extract<7:0>(v5250)) & 0x3f))
   t65 = (v5266 ^ v5244)
   t66 = (v5282 ^ v5280)
   t67 = (v5284 * v5280)
   t68 = (v5295 >> 0x3c)
   t69 = (v5304 >> 0x20)
   t70 = (v5306 >> (zext<64>(extract<7:0>(v5297)) & 0x3f))
   t71 = (v5273 * v5231)
   t72 = (v5313 ^ v5291)
   t73 = (v5324 * v5280)
   t74 = (v5331 ^ v5320)
   t75 = (v5344 ^ v5342)
   t76 = (v5348 * v5342)
   t77 = (v5359 >> 0x3c)
   t78 = (v5368 >> 0x20)
   t79 = (v5370 >> (zext<64>(extract<7:0>(v5361)) & 0x3f))
   t80 = (v5384 ^ v5335)
   t81 = (v5377 ^ v5355)
   t82 = (v5406 * v5342)
   t83 = (v5413 ^ v5320)
   t84 = (v5424 ^ v5417)
   t85 = (v5457 - v5223)
   t86 = (v5484 | v5426)
   t87 = concat(extract<63:8>(v5393), ((v5491 == 1) ? 0x1 : 0x0))
   t88 = (v5497 ^ v5495)
   t89 = (v5499 * v5495)
   t90 = (v5510 >> 0x3c)
   t91 = (v5519 >> 0x20)
   t92 = (v5521 >> (zext<64>(extract<7:0>(v5512)) & 0x3f))
   t93 = concat(extract<63:8>(v5393), (((v5491 == 1) ? 0x1 : 0x0) & 0x1))
   t94 = (v5528 ^ v5506)
   t95 = (v5542 * v5495)
   t96 = (v5549 ^ v5320)
   t97 = (v5560 ^ v5553)
   t98 = concat(0x0, ((v5574 == 1) ? 0x1 : 0x0))
   t99 = (v5593 ^ v5591)
  t100 = (v5595 * v5591)
  t101 = (v5606 >> 0x3c)
  t102 = (v5615 >> 0x20)
  t103 = (v5617 >> (zext<64>(extract<7:0>(v5608)) & 0x3f))
  t104 = zext<?>(v5632)
  t105 = zext<?>(v5635)
  t106 = (v5624 ^ v5602)
  t107 = (v5656 * v5591)
  t108 = (v5663 ^ v5320)
  t109 = (v5667 - v5223)
  t110 = (v5674 - v5480)
  t111 = (v5732 + v5682)
  t112 = (v5734 * v5643)
  t113 = (v5480 + v5806)
  t114 = (v5821 + v5223)
  t115 = (v5831 - v5823)
  t116 = (v6129 - v5223)
  t117 = (v6131 - v5480)
  t118 = (v6139 - v5806)
  t119 = (v6147 - v5854)
  t120 = (v6163 + v6155)
  t121 = (v5823 + v2805)
  t122 = (v6173 + v5854)
  t123 = (v6189 + v6181)
  t124 = concat(extract<63:8>(v6203), 0x0)
  t125 = concat(extract<63:8>(v6203), 0xa4)
  t126 = (v6256 | v5467)
  t127 = zext<?>(v6278)
  t128 = zext<?>(v6286)
  t129 = (v6294 * v6226)
  t130 = (v6379 - v6377)
  t131 = (v6381 - v6389)
  t132 = (v6399 + v6391)
  t133 = (v6401 * v6426)
  t134 = (v6418 - v6428)
  t135 = (v6440 + v6432)
  t136 = (v6458 + v6428)
  t137 = (v6474 + v6466)
  t138 = (v6476 + v6493)
  t139 = (v6514 | v5636)
  t140 = (v6528 * 0xdf96a18d76833144)
  t141 = (v6600 - v6592)
  t142 = (v6610 + v6602)
  t143 = (v6612 * v6426)
  t144 = (v6633 - v6620)
  t145 = (v6649 + v6641)
  t146 = (v6620 + v6592)
  t147 = (v6667 + v6659)
  t148 = (v6669 + v6677)
  t149 = (v6539 + v6693)
  t150 = (v6707 * v6426)
  t151 = (v6729 - v6715)
  t152 = (v6715 + v6743)
  t153 = (v6762 + v6739)
  t154 = (v6789 | v5386)
  t155 = (v6798 - v6800)
  t156 = concat(extract<63:8>(v6770), 0x0)
  t157 = concat(extract<63:8>(v6426), 0xa4)
  t158 = (v6791 | v5426)
  t159 = concat(0x7fff001fee, ((v6826 == 0) ? 0x1 : 0x0))
  t160 = concat(0x7fff001fee, (((v6826 == 0) ? 0x1 : 0x0) & 0xa4))
  t161 = zext<?>(v6919)
  t162 = (v6920 | v6486)
  t163 = (v6922 * v6802)
  t164 = (v6929 + v6800)
  t165 = (v6954 - v6961)
  t166 = (v6971 + v6963)
  t167 = (v6981 + v6961)
  t168 = (v3198 + v4612)
  t169 = (v7004 - v6689)
  t170 = (v7006 * v7014)
  t171 = (v6721 - v7016)
  t172 = (v7016 + v6743)
  t173 = (v7032 + v7028)
  t174 = (v7126 * v7014)
  t175 = (v7116 - v7134)
  t176 = (v7146 + v7138)
  t177 = (v7138 - v7156)
  t178 = (v7168 + v7160)
  t179 = (v7190 + v7134)
  t180 = (v7198 + v7156)
  t181 = (v7222 + v7214)
  t182 = (v7224 + v6203)
  t183 = (v7475 * v7473)
  t184 = (v7481 >> 0x20)
  t185 = (v7490 >> 0x3c)
  t186 = (v7483 >> (zext<64>(extract<7:0>(v7492)) & 0x3f))
  t187 = (v7499 ^ v7477)
  t188 = (v7506 * v7473)
  t189 = (v7513 ^ v7467)
  t190 = (v7524 * v7517)
  t191 = (v7530 ^ v7526)
  t192 = (v7532 * v7465)
  t193 = (v7543 * v7517)
  t194 = -(v7545)
  t195 = (v7561 * v7517)
  t196 = -(v7563)
  t197 = (v7579 * v7517)
  t198 = (v7585 ^ v7467)
  t199 = (v7587 ^ v7581)
  t200 = (v7469 * v7517)
  t201 = (v7621 - v7617)
  t202 = extract<63:56>(v2048)
  t203 = extract<55:48>(v2048)
  t204 = extract<47:40>(v2048)
  t205 = extract<39:32>(v2048)
  t206 = extract<31:24>(v2048)
  t207 = extract<23:16>(v2048)
  t208 = extract<15:8>(v2048)
  t209 = extract<63:56>(v2050)
  t210 = extract<55:48>(v2050)
  t211 = extract<47:40>(v2050)
  t212 = extract<39:32>(v2050)
  t213 = extract<31:24>(v2050)
  t214 = extract<23:16>(v2050)
  t215 = extract<15:8>(v2050)
  t216 = extract<63:56>(v2054)
  t217 = extract<55:48>(v2054)
  t218 = extract<47:40>(v2054)
  t219 = extract<39:32>(v2054)
  t220 = extract<31:24>(v2054)
  t221 = extract<23:16>(v2054)
  t222 = extract<15:8>(v2054)
  t223 = extract<63:56>(v2058)
  t224 = extract<55:48>(v2058)
  t225 = extract<47:40>(v2058)
  t226 = extract<39:32>(v2058)
  t227 = extract<31:24>(v2058)
  t228 = extract<23:16>(v2058)
  t229 = extract<15:8>(v2058)
  t230 = extract<63:56>(v2056)
  t231 = extract<55:48>(v2056)
  t232 = extract<47:40>(v2056)
  t233 = extract<39:32>(v2056)
  t234 = extract<31:24>(v2056)
  t235 = extract<23:16>(v2056)
  t236 = extract<15:8>(v2056)
  t237 = extract<63:56>(v2051)
  t238 = extract<55:48>(v2051)
  t239 = extract<47:40>(v2051)
  t240 = extract<39:32>(v2051)
  t241 = extract<31:24>(v2051)
  t242 = extract<23:16>(v2051)
  t243 = extract<15:8>(v2051)
  t244 = extract<63:56>(v2053)
  t245 = extract<55:48>(v2053)
  t246 = extract<47:40>(v2053)
  t247 = extract<39:32>(v2053)
  t248 = extract<31:24>(v2053)
  t249 = extract<23:16>(v2053)
  t250 = extract<15:8>(v2053)
  t251 = extract<63:56>(v2055)
  t252 = extract<55:48>(v2055)
  t253 = extract<47:40>(v2055)
  t254 = extract<39:32>(v2055)
  t255 = extract<31:24>(v2055)
  t256 = extract<23:16>(v2055)
  t257 = extract<15:8>(v2055)
  t258 = extract<63:56>(v2057)
  t259 = extract<55:48>(v2057)
  t260 = extract<47:40>(v2057)
  t261 = extract<39:32>(v2057)
  t262 = extract<31:24>(v2057)
  t263 = extract<23:16>(v2057)
  t264 = extract<15:8>(v2057)
  t265 = extract<63:56>(v2403)
  t266 = extract<55:48>(v2403)
  t267 = extract<47:40>(v2403)
  t268 = extract<39:32>(v2403)
  t269 = extract<31:24>(v2403)
  t270 = extract<23:16>(v2403)
  t271 = extract<15:8>(v2403)
  t272 = extract<63:56>(v2059)
  t273 = extract<55:48>(v2059)
  t274 = extract<47:40>(v2059)
  t275 = extract<39:32>(v2059)
  t276 = extract<31:24>(v2059)
  t277 = extract<23:16>(v2059)
  t278 = extract<15:8>(v2059)
  t279 = extract<63:56>(v2049)
  t280 = extract<55:48>(v2049)
  t281 = extract<47:40>(v2049)
  t282 = extract<39:32>(v2049)
  t283 = extract<31:24>(v2049)
  t284 = extract<23:16>(v2049)
  t285 = extract<15:8>(v2049)
  t286 = extract<63:56>(v3048)
  t287 = extract<55:48>(v3048)
  t288 = extract<47:40>(v3048)
  t289 = extract<39:32>(v3048)
  t290 = extract<31:24>(v3048)
  t291 = extract<23:16>(v3048)
  t292 = extract<15:8>(v3048)
  t293 = extract<63:56>(v3077)
  t294 = extract<55:48>(v3077)
  t295 = extract<47:40>(v3077)
  t296 = extract<39:32>(v3077)
  t297 = extract<31:24>(v3077)
  t298 = extract<23:16>(v3077)
  t299 = extract<15:8>(v3077)
  t300 = extract<63:56>(v3102)
  t301 = extract<55:48>(v3102)
  t302 = extract<47:40>(v3102)
  t303 = extract<39:32>(v3102)
  t304 = extract<31:24>(v3102)
  t305 = extract<23:16>(v3102)
  t306 = extract<15:8>(v3102)
  t307 = extract<63:56>(v3117)
  t308 = extract<55:48>(v3117)
  t309 = extract<47:40>(v3117)
  t310 = extract<39:32>(v3117)
  t311 = extract<31:24>(v3117)
  t312 = extract<23:16>(v3117)
  t313 = extract<15:8>(v3117)
  t314 = extract<63:56>(v3143)
  t315 = extract<55:48>(v3143)
  t316 = extract<47:40>(v3143)
  t317 = extract<39:32>(v3143)
  t318 = extract<31:24>(v3143)
  t319 = extract<23:16>(v3143)
  t320 = extract<15:8>(v3143)
  t321 = extract<63:56>(v3156)
  t322 = extract<55:48>(v3156)
  t323 = extract<47:40>(v3156)
  t324 = extract<39:32>(v3156)
  t325 = extract<31:24>(v3156)
  t326 = extract<23:16>(v3156)
  t327 = extract<15:8>(v3156)
  t328 = extract<31:0>(v2059)
  t329 = extract<63:56>(v3198)
  t330 = extract<55:48>(v3198)
  t331 = extract<47:40>(v3198)
  t332 = extract<39:32>(v3198)
  t333 = extract<31:24>(v3198)
  t334 = extract<23:16>(v3198)
  t335 = extract<15:8>(v3198)
  t336 = (v3169 - extract<31:0>(v4023))
  t337 = (0x9371201e - extract<31:0>(v4023))
  t338 = (v4047 - v4025)
  t339 = (v4056 + 0x6c8f5512)
  t340 = (v4065 + v4025)
  t341 = (v4078 + extract<31:0>(v4023))
  t342 = extract<63:56>((v3198 + v4612))
  t343 = extract<55:48>((v3198 + v4612))
  t344 = extract<47:40>((v3198 + v4612))
  t345 = extract<39:32>((v3198 + v4612))
  t346 = extract<31:24>((v3198 + v4612))
  t347 = extract<23:16>((v3198 + v4612))
  t348 = extract<15:8>((v3198 + v4612))
  t349 = extract<31:24>(v4087)
  t350 = extract<23:16>(v4087)
  t351 = extract<15:8>(v4087)
  t352 = extract<7:0>(v4087)
  t353 = (v4722 - v4729)
  t354 = (extract<31:0>(v4746) & extract<31:0>(v4662))
  t355 = extract<63:56>(v5386)
  t356 = extract<55:48>(v5386)
  t357 = extract<47:40>(v5386)
  t358 = extract<39:32>(v5386)
  t359 = extract<31:24>(v5386)
  t360 = extract<23:16>(v5386)
  t361 = extract<15:8>(v5386)
  t362 = extract<63:56>(v5426)
  t363 = extract<55:48>(v5426)
  t364 = extract<47:40>(v5426)
  t365 = extract<39:32>(v5426)
  t366 = extract<31:24>(v5426)
  t367 = extract<23:16>(v5426)
  t368 = extract<15:8>(v5426)
  t369 = extract<63:56>(v5569)
  t370 = extract<55:48>(v5569)
  t371 = extract<47:40>(v5569)
  t372 = extract<39:32>(v5569)
  t373 = extract<31:24>(v5569)
  t374 = extract<23:16>(v5569)
  t375 = extract<15:8>(v5569)
  t376 = (((v5491 == 1) ? 0x1 : 0x0) & 0x1)
  t377 = zext<?>(v5631)
  t378 = (extract<31:0>(v5589) & v5632)
  t379 = extract<63:56>(v5636)
  t380 = extract<55:48>(v5636)
  t381 = extract<47:40>(v5636)
  t382 = extract<39:32>(v5636)
  t383 = extract<31:24>(v5635)
  t384 = extract<23:16>(v5635)
  t385 = extract<15:8>(v5635)
  t386 = extract<63:56>(v6203)
  t387 = extract<55:48>(v6203)
  t388 = extract<47:40>(v6203)
  t389 = extract<39:32>(v6203)
  t390 = extract<31:24>(v6203)
  t391 = extract<23:16>(v6203)
  t392 = extract<15:8>(v6203)
  t393 = extract<63:56>(v6258)
  t394 = extract<55:48>(v6258)
  t395 = extract<47:40>(v6258)
  t396 = extract<39:32>(v6258)
  t397 = extract<31:24>(v6258)
  t398 = extract<23:16>(v6258)
  t399 = extract<15:8>(v6258)
  t400 = (0xa4 & extract<31:0>(v6258))
  t401 = (v6278 & 0x1)
  t402 = extract<63:56>(v6770)
  t403 = extract<55:48>(v6770)
  t404 = extract<47:40>(v6770)
  t405 = extract<39:32>(v6770)
  t406 = extract<31:24>(v6770)
  t407 = extract<23:16>(v6770)
  t408 = extract<15:8>(v6770)
  t409 = extract<63:56>(v6830)
  t410 = extract<55:48>(v6830)
  t411 = extract<47:40>(v6830)
  t412 = extract<39:32>(v6830)
  t413 = extract<31:24>(v6830)
  t414 = extract<23:16>(v6830)
  t415 = extract<15:8>(v6830)
  t416 = extract<63:56>(v6316)
  t417 = extract<55:48>(v6316)
  t418 = extract<47:40>(v6316)
  t419 = extract<39:32>(v6316)
  t420 = extract<31:24>(v6316)
  t421 = extract<23:16>(v6316)
  t422 = extract<15:8>(v6316)
  t423 = extract<63:56>(v6497)
  t424 = extract<55:48>(v6497)
  t425 = extract<47:40>(v6497)
  t426 = extract<39:32>(v6497)
  t427 = extract<31:24>(v6497)
  t428 = extract<23:16>(v6497)
  t429 = extract<15:8>(v6497)
  t430 = extract<63:56>(v6703)
  t431 = extract<55:48>(v6703)
  t432 = extract<47:40>(v6703)
  t433 = extract<39:32>(v6703)
  t434 = extract<31:24>(v6703)
  t435 = extract<23:16>(v6703)
  t436 = extract<15:8>(v6703)
  t437 = extract<63:56>(v6681)
  t438 = extract<55:48>(v6681)
  t439 = extract<47:40>(v6681)
  t440 = extract<39:32>(v6681)
  t441 = extract<31:24>(v6681)
  t442 = extract<23:16>(v6681)
  t443 = extract<15:8>(v6681)
  t444 = extract<63:56>(v6887)
  t445 = extract<55:48>(v6887)
  t446 = extract<47:40>(v6887)
  t447 = extract<39:32>(v6887)
  t448 = extract<31:24>(v6887)
  t449 = extract<23:16>(v6887)
  t450 = extract<15:8>(v6887)
  t451 = (((v6826 == 0) ? 0x1 : 0x0) & 0xa4)
  t452 = zext<?>(v6918)
  t453 = extract<63:56>(v6933)
  t454 = extract<55:48>(v6933)
  t455 = extract<47:40>(v6933)
  t456 = extract<39:32>(v6933)
  t457 = extract<31:24>(v6933)
  t458 = extract<23:16>(v6933)
  t459 = extract<15:8>(v6933)
  t460 = extract<63:56>(v6985)
  t461 = extract<55:48>(v6985)
  t462 = extract<47:40>(v6985)
  t463 = extract<39:32>(v6985)
  t464 = extract<31:24>(v6985)
  t465 = extract<23:16>(v6985)
  t466 = extract<15:8>(v6985)
  t467 = extract<63:56>(v7040)
  t468 = extract<55:48>(v7040)
  t469 = extract<47:40>(v7040)
  t470 = extract<39:32>(v7040)
  t471 = extract<31:24>(v7040)
  t472 = extract<23:16>(v7040)
  t473 = extract<15:8>(v7040)
  t474 = extract<63:56>(v7302)
  t475 = extract<55:48>(v7302)
  t476 = extract<47:40>(v7302)
  t477 = extract<39:32>(v7302)
  t478 = extract<31:24>(v7302)
  t479 = extract<23:16>(v7302)
  t480 = extract<15:8>(v7302)
  t481 = extract<63:56>(v7278)
  t482 = extract<55:48>(v7278)
  t483 = extract<47:40>(v7278)
  t484 = extract<39:32>(v7278)
  t485 = extract<31:24>(v7278)
  t486 = extract<23:16>(v7278)
  t487 = extract<15:8>(v7278)
  t488 = extract<63:56>(v7300)
  t489 = extract<55:48>(v7300)
  t490 = extract<47:40>(v7300)
  t491 = extract<39:32>(v7300)
  t492 = extract<31:24>(v7300)
  t493 = extract<23:16>(v7300)
  t494 = extract<15:8>(v7300)
  t495 = extract<63:56>(v7276)
  t496 = extract<55:48>(v7276)
  t497 = extract<47:40>(v7276)
  t498 = extract<39:32>(v7276)
  t499 = extract<31:24>(v7276)
  t500 = extract<23:16>(v7276)
  t501 = extract<15:8>(v7276)
  t502 = extract<63:56>(v7286)
  t503 = extract<55:48>(v7286)
  t504 = extract<47:40>(v7286)
  t505 = extract<39:32>(v7286)
  t506 = extract<31:24>(v7286)
  t507 = extract<23:16>(v7286)
  t508 = extract<15:8>(v7286)
  t509 = extract<63:56>(v7318)
  t510 = extract<55:48>(v7318)
  t511 = extract<47:40>(v7318)
  t512 = extract<39:32>(v7318)
  t513 = extract<31:24>(v7318)
  t514 = extract<23:16>(v7318)
  t515 = extract<15:8>(v7318)
  t516 = extract<63:56>(v7308)
  t517 = extract<55:48>(v7308)
  t518 = extract<47:40>(v7308)
  t519 = extract<39:32>(v7308)
  t520 = extract<31:24>(v7308)
  t521 = extract<23:16>(v7308)
  t522 = extract<15:8>(v7308)
  t523 = extract<63:56>(v7316)
  t524 = extract<55:48>(v7316)
  t525 = extract<47:40>(v7316)
  t526 = extract<39:32>(v7316)
  t527 = extract<31:24>(v7316)
  t528 = extract<23:16>(v7316)
  t529 = extract<15:8>(v7316)
  t530 = extract<63:56>(v7322)
  t531 = extract<55:48>(v7322)
  t532 = extract<47:40>(v7322)
  t533 = extract<39:32>(v7322)
  t534 = extract<31:24>(v7322)
  t535 = extract<23:16>(v7322)
  t536 = extract<15:8>(v7322)
  t537 = extract<7:0>(v7623)
  t538 = (0x2 * extract<7:0>(v7623))
  t539 = (0x3 * extract<7:0>(v7623))
  t540 = (0x4 * extract<7:0>(v7623))
  t541 = (0x5 * extract<7:0>(v7623))
  t542 = (0x6 * extract<7:0>(v7623))
  t543 = (0x7 * extract<7:0>(v7623))
  t544 = (0x8 * extract<7:0>(v7623))
  t545 = (0x9 * extract<7:0>(v7623))
  t546 = (0xa * extract<7:0>(v7623))
  t547 = (0xb * extract<7:0>(v7623))
  t548 = (0xc * extract<7:0>(v7623))
  t549 = (0xd * extract<7:0>(v7623))
  t550 = (0xe * extract<7:0>(v7623))
  t551 = (0xf * extract<7:0>(v7623))
  t552 = (0x10 * extract<7:0>(v7623))
  t553 = (0x11 * extract<7:0>(v7623))
  t554 = (0x12 * extract<7:0>(v7623))
  t555 = (0x13 * extract<7:0>(v7623))
  t556 = (0x14 * extract<7:0>(v7623))
  t557 = (0x15 * extract<7:0>(v7623))
  t558 = (0x16 * extract<7:0>(v7623))
  t559 = (0x17 * extract<7:0>(v7623))
  t560 = (0x18 * extract<7:0>(v7623))
  t561 = (0x19 * extract<7:0>(v7623))
  t562 = (0x1a * extract<7:0>(v7623))
  t563 = (0x1b * extract<7:0>(v7623))
  t564 = (0x1c * extract<7:0>(v7623))
  t565 = (0x1d * extract<7:0>(v7623))
  t566 = (0x1e * extract<7:0>(v7623))
  t567 = (0x1f * extract<7:0>(v7623))
  t568 = (0x20 * extract<7:0>(v7623))
  t569 = (0x21 * extract<7:0>(v7623))
  t570 = (0x22 * extract<7:0>(v7623))
  t571 = (0x23 * extract<7:0>(v7623))
  t572 = (0x24 * extract<7:0>(v7623))
  t573 = (0x25 * extract<7:0>(v7623))
  t574 = (0x26 * extract<7:0>(v7623))
  t575 = (0x27 * extract<7:0>(v7623))
  t576 = (0x28 * extract<7:0>(v7623))
  t577 = (0x29 * extract<7:0>(v7623))
  t578 = (0x2a * extract<7:0>(v7623))
  t579 = (0x2b * extract<7:0>(v7623))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1412f33df: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1410b5a77: mov rbp, rsp
    rbp = v2783;

    // 0x1410b5a81: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x1410b5a8c: mov r13, qword ptr [r12 + 0x1a0]
    r13 = v2744;

    // 0x1410b5ab8: mov rdi, qword ptr [r12 + 0xc0]
    rdi = v2390;

    // 0x1410b5add: imul r9, rsi
    r9 = v2880;

    // 0x1410b5b0f: mov rdx, rcx
    rdx = v2933;

    // 0x1410b5b29: imul rax, rsi
    rax = v2966;

    // 0x1410b5b2d: mov r14, rsi
    r14 = v2923;

    // 0x1410b5b75: mov rdx, qword ptr [r12 + 8]
    rdx = v2048;

    // 0x1410b5b84: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x1410b5b90: imul r8, r11
    r8 = v3040;

    // 0x1410b5b97: mov rax, qword ptr [r12 + 0x88]
    rax = v2058;

    // 0x1410b5ba3: mov rdx, qword ptr [r12 + 0xa8]
    rdx = v2315;

    // 0x1410b5bab: mov rax, qword ptr [r12 + 0xe8]
    rax = v2051;

    // 0x1410b5bba: mov rax, qword ptr [r12 + 0xf0]
    rax = v2406;

    // 0x1410b5bc6: mov r15, qword ptr [r12 + 0x100]
    r15 = v2055;

    // 0x1410b5bd5: mov rax, qword ptr [r12 + 0x150]
    rax = v2403;

    // 0x1410b5be1: mov r8d, dword ptr [r12 + 0x158]
    r8 = t1;

    // 0x1410b5be9: mov rdi, qword ptr [r12 + 0x198]
    rdi = v2729;

    // 0x1410b5c01: mov rdi, qword ptr [r12 + 0x170]
    rdi = v2049;

    // 0x1410b5c4c: mov rsi, qword ptr [rbp - 0x38]
    rsi = v2846;

    // 0x1410b5c50: imul r9, rsi
    r9 = v3254;

    // 0x1410b5c5a: mov r10, rcx
    r10 = v3276;

    // 0x1410b5c6d: mov rax, r14
    rax = v2978;

    // 0x1410b5c70: imul rbx, r14
    rbx = v3296;

    // 0x1410b5c9e: imul r14, r11
    r14 = v3337;

    // 0x1410b5cdd: imul r10, rsi
    r10 = v3425;

    // 0x1410b5ce4: mov r9, rcx
    r9 = v3276;

    // 0x1410b5cf7: imul rbx, rax
    rbx = v3457;

    // 0x1410b5d21: imul r14, r11
    r14 = v3496;

    // 0x1410b5d7d: mov rbx, rdi
    rbx = v3560;

    // 0x1410b5d80: imul rbx, rsi
    rbx = v3617;

    // 0x1410b5d87: imul r14, r11
    r14 = v3623;

    // 0x1410b5d8b: mov rdx, r11
    rdx = v3011;

    // 0x1410b5ddd: imul r10, rsi
    r10 = v3715;

    // 0x1410b5de4: mov r14, rcx
    r14 = v3276;

    // 0x1410b5df7: imul r15, rax
    r15 = v3747;

    // 0x1410b5e22: mov r11, qword ptr [rbp - 0x28]
    r11 = v3115;

    // 0x1410b5e2c: imul r12, rdx
    r12 = v3797;

    // 0x1410b5e6c: mov rdi, r13
    rdi = v2818;

    // 0x1410b5e7f: mov r13, rsi
    r13 = v3262;

    // 0x1410b5e82: imul r9, rsi
    r9 = v3899;

    // 0x1410b5e89: mov r10, rcx
    r10 = v3276;

    // 0x1410b5e9c: mov r15, rax
    r15 = v3304;

    // 0x1410b5ea3: imul rbx, rax
    rbx = v3933;

    // 0x1410b5ecd: mov rsi, rdx
    rsi = v3635;

    // 0x1410b5ed0: imul r14, rdx
    r14 = v3985;

    // 0x1410b5ed7: mov rax, qword ptr [rbp - 0x58]
    rax = v3156;

    // 0x1410b5edb: sub r8d, eax
    r8 = t2;

    // 0x1410b5ede: imul r8d, r13d
    r8 = t2;

    // 0x1410b5eea: sub ebx, eax
    rbx = t3;

    // 0x1410b5eec: sub ebx, r8d
    rbx = t4;

    // 0x1410b5eef: add ebx, 0x6c8f5512
    rbx = t5;

    // 0x1410b5ef5: imul ebx, esi
    rbx = t5;

    // 0x1410b5ef8: add ebx, r8d
    rbx = t6;

    // 0x1410b5efb: add ebx, eax
    rbx = t7;

    // 0x1410b5f27: imul rdx, r13
    rdx = v4124;

    // 0x1410b5f3e: imul r10, r15
    r10 = v4154;

    // 0x1410b5f68: imul r14, rsi
    r14 = v4193;

    // 0x1410b5f6c: mov rax, rsi
    rax = v4009;

    // 0x1410b5fa0: imul r10, r13
    r10 = v4270;

    // 0x1410b5fb1: mov rsi, rdi
    rsi = v3887;

    // 0x1410b5fe5: mov r11, qword ptr [rbp - 0x40]
    r11 = v3102;

    // 0x1410b5fe9: mov r12, r11
    r12 = v4347;

    // 0x1410b5fec: xor r12, r15
    r12 = t8;

    // 0x1410b5fef: imul r12, r15
    r12 = t9;

    // 0x1410b5ff3: mov rcx, r12
    rcx = v4358;

    // 0x1410b5ff6: shr rcx, 0x3c
    rcx = t10;

    // 0x1410b5ffa: mov r10, r12
    r10 = v4358;

    // 0x1410b5ffd: shr r10, 0x20
    r10 = t11;

    // 0x1410b6001: shr r10, cl
    r10 = t12;

    // 0x1410b6004: imul r14, rax
    r14 = v4311;

    // 0x1410b600b: xor r10, r12
    r10 = t13;

    // 0x1410b600e: imul r10, r15
    r10 = t14;

    // 0x1410b601c: mov r15, r11
    r15 = v4347;

    // 0x1410b601f: xor r15, r14
    r15 = t15;

    // 0x1410b6022: imul r15, r14
    r15 = t16;

    // 0x1410b6026: mov rcx, r15
    rcx = v4421;

    // 0x1410b6029: shr rcx, 0x3c
    rcx = t17;

    // 0x1410b602d: mov r12, r15
    r12 = v4421;

    // 0x1410b6030: shr r12, 0x20
    r12 = t18;

    // 0x1410b6034: shr r12, cl
    r12 = t19;

    // 0x1410b6037: xor r12, r15
    r12 = t20;

    // 0x1410b603a: imul r12, r14
    r12 = t21;

    // 0x1410b603e: xor r12, r10
    r12 = t22;

    // 0x1410b604b: mov rdi, r11
    rdi = v4347;

    // 0x1410b604e: xor rdi, rax
    rdi = t23;

    // 0x1410b6051: imul rdi, rax
    rdi = t24;

    // 0x1410b6055: mov rcx, rdi
    rcx = v4479;

    // 0x1410b6058: shr rcx, 0x3c
    rcx = t25;

    // 0x1410b605c: mov r15, rdi
    r15 = v4479;

    // 0x1410b605f: shr r15, 0x20
    r15 = t26;

    // 0x1410b6063: shr r15, cl
    r15 = t27;

    // 0x1410b6070: add r14, r12
    r14 = t28;

    // 0x1410b6073: xor r15, rdi
    r15 = t29;

    // 0x1410b6076: imul r15, rax
    r15 = t30;

    // 0x1410b607a: xor r15, r10
    r15 = t31;

    // 0x1410b6087: mov rdi, r11
    rdi = v4347;

    // 0x1410b608a: xor rdi, rax
    rdi = t32;

    // 0x1410b608d: imul rdi, rax
    rdi = t33;

    // 0x1410b6091: mov rcx, rdi
    rcx = v4547;

    // 0x1410b6094: shr rcx, 0x3c
    rcx = t34;

    // 0x1410b6098: mov r12, rdi
    r12 = v4547;

    // 0x1410b609b: shr r12, 0x20
    r12 = t35;

    // 0x1410b609f: shr r12, cl
    r12 = t36;

    // 0x1410b60ac: xor rcx, r15
    rcx = t37;

    // 0x1410b60af: xor r12, rdi
    r12 = t38;

    // 0x1410b60b2: imul r12, rax
    r12 = t39;

    // 0x1410b60b6: xor r12, r10
    r12 = t40;

    // 0x1410b60c3: xor rax, r12
    rax = t41;

    // 0x1410b60c6: mov rdi, qword ptr [rbp - 0x10]
    rdi = v3850;

    // 0x1410b60d8: or rax, rcx
    rax = t42;

    // 0x1410b60db: sete r15b
    r15 = t43;

    // 0x1410b60e9: xor r11, rax
    r11 = t44;

    // 0x1410b60ec: imul r11, rax
    r11 = t45;

    // 0x1410b60f0: mov rcx, r11
    rcx = v4673;

    // 0x1410b60f3: shr rcx, 0x3c
    rcx = t46;

    // 0x1410b60f7: mov rdi, r11
    rdi = v4673;

    // 0x1410b60fa: shr rdi, 0x20
    rdi = t47;

    // 0x1410b60fe: shr rdi, cl
    rdi = t48;

    // 0x1410b610f: xor rdi, r11
    rdi = t49;

    // 0x1410b6112: imul rdi, rax
    rdi = t50;

    // 0x1410b6116: xor rdi, r10
    rdi = t51;

    // 0x1410b6128: sete al
    rax = t52;

    // 0x1410b6135: mov r10, qword ptr [rbp - 0x78]
    r10 = v3213;

    // 0x1410b6139: mov r9, r10
    r9 = v4750;

    // 0x1410b613c: xor r9, rdi
    r9 = v4748;

    // 0x1410b6143: mov rcx, r9
    rcx = v4761;

    // 0x1410b614a: mov r12, r9
    r12 = v4761;

    // 0x1410b6154: and eax, r15d
    rax = t53;

    // 0x1410b6157: imul rax, r14
    rax = t54;

    // 0x1410b616c: mov r9, r10
    r9 = v4750;

    // 0x1410b616f: mov r11, r10
    r11 = v4750;

    // 0x1410b6172: xor r9, rdi
    r9 = v4813;

    // 0x1410b6179: mov rcx, r9
    rcx = v4826;

    // 0x1410b6180: mov r10, r9
    r10 = v4826;

    // 0x1410b61a1: sub r9, rax
    r9 = t55;

    // 0x1410b61a4: add r9, 0x54123
    r9 = t56;

    // 0x1410b61b2: imul r9, rcx
    r9 = v4885;

    // 0x1410b61d8: mov r15, r11
    r15 = v4817;

    // 0x1410b61db: xor r11, rdi
    r11 = v4943;

    // 0x1410b61e2: mov rcx, r11
    rcx = v4954;

    // 0x1410b61e9: mov r14, r11
    r14 = v4954;

    // 0x1410b621a: mov r14, r15
    r14 = v4945;

    // 0x1410b621d: xor r14, r11
    r14 = v5020;

    // 0x1410b6224: mov rcx, r14
    rcx = v5031;

    // 0x1410b622b: mov r12, r14
    r12 = v5031;

    // 0x1410b626b: mov r8, r15
    r8 = v4945;

    // 0x1410b626e: xor r8, rdx
    r8 = v5110;

    // 0x1410b6275: mov rcx, r8
    rcx = v5121;

    // 0x1410b627c: mov r11, r8
    r11 = v5121;

    // 0x1410b629a: add r9, rax
    r9 = t57;

    // 0x1410b629d: sub r11, r9
    r11 = t58;

    // 0x1410b62aa: add r10, r11
    r10 = t59;

    // 0x1410b62b1: add r10, r9
    r10 = v5193;

    // 0x1410b62be: mov r13, qword ptr [rbp - 0x58]
    r13 = v3156;

    // 0x1410b62c2: mov rdi, r13
    rdi = v5233;

    // 0x1410b62c5: xor rdi, rdx
    rdi = t60;

    // 0x1410b62c8: imul rdi, rdx
    rdi = t61;

    // 0x1410b62cc: mov rcx, rdi
    rcx = v5244;

    // 0x1410b62cf: shr rcx, 0x3c
    rcx = t62;

    // 0x1410b62d3: mov rax, rdi
    rax = v5244;

    // 0x1410b62d6: shr rax, 0x20
    rax = t63;

    // 0x1410b62da: shr rax, cl
    rax = t64;

    // 0x1410b62dd: xor rax, rdi
    rax = t65;

    // 0x1410b62ea: mov r9, r13
    r9 = v5233;

    // 0x1410b62ed: xor r9, r8
    r9 = t66;

    // 0x1410b62f0: imul r9, r8
    r9 = t67;

    // 0x1410b62f4: mov rcx, r9
    rcx = v5291;

    // 0x1410b62f7: shr rcx, 0x3c
    rcx = t68;

    // 0x1410b62fb: mov rdi, r9
    rdi = v5291;

    // 0x1410b62fe: shr rdi, 0x20
    rdi = t69;

    // 0x1410b6302: shr rdi, cl
    rdi = t70;

    // 0x1410b6305: imul rax, rdx
    rax = t71;

    // 0x1410b6309: xor rdi, r9
    rdi = t72;

    // 0x1410b630c: imul rdi, r8
    rdi = t73;

    // 0x1410b6310: xor rdi, rax
    rdi = t74;

    // 0x1410b631d: mov r8, r13
    r8 = v5233;

    // 0x1410b6320: mov r11, r13
    r11 = v5233;

    // 0x1410b6323: xor r8, rdx
    r8 = t75;

    // 0x1410b6326: imul r8, rdx
    r8 = t76;

    // 0x1410b632a: mov rcx, r8
    rcx = v5355;

    // 0x1410b632d: shr rcx, 0x3c
    rcx = t77;

    // 0x1410b6331: mov r9, r8
    r9 = v5355;

    // 0x1410b6334: shr r9, 0x20
    r9 = t78;

    // 0x1410b6338: shr r9, cl
    r9 = t79;

    // 0x1410b6345: xor rcx, rdi
    rcx = t80;

    // 0x1410b6348: mov rbx, rcx
    rbx = v5386;

    // 0x1410b6352: xor r9, r8
    r9 = t81;

    // 0x1410b6355: imul r9, rdx
    r9 = t82;

    // 0x1410b6359: xor r9, rax
    r9 = t83;

    // 0x1410b6366: xor rdx, r9
    rdx = t84;

    // 0x1410b6370: mov rdi, qword ptr [rbp - 0x30]
    rdi = v3304;

    // 0x1410b6376: mov r13, rsi
    r13 = v4291;

    // 0x1410b6386: sub r12, r10
    r12 = t85;

    // 0x1410b6390: imul r12, rcx
    r12 = v5459;

    // 0x1410b6394: mov rcx, rbx
    rcx = v5393;

    // 0x1410b6397: or rcx, rdx
    rcx = t86;

    // 0x1410b639a: sete bl
    rbx = t87;

    // 0x1410b63a7: mov r8, r11
    r8 = v5346;

    // 0x1410b63aa: xor r8, rdx
    r8 = t88;

    // 0x1410b63ad: imul r8, rdx
    r8 = t89;

    // 0x1410b63b1: mov rcx, r8
    rcx = v5506;

    // 0x1410b63b4: shr rcx, 0x3c
    rcx = t90;

    // 0x1410b63b8: mov r9, r8
    r9 = v5506;

    // 0x1410b63bb: shr r9, 0x20
    r9 = t91;

    // 0x1410b63bf: shr r9, cl
    r9 = t92;

    // 0x1410b63c2: and bl, dil
    rbx = t93;

    // 0x1410b63c5: xor r9, r8
    r9 = t94;

    // 0x1410b63c8: imul r9, rdx
    r9 = t95;

    // 0x1410b63cc: xor r9, rax
    r9 = t96;

    // 0x1410b63db: xor rcx, r9
    rcx = t97;

    // 0x1410b63e5: sete dl
    rdx = t98;

    // 0x1410b63e8: mov rsi, rdx
    rsi = v5587;

    // 0x1410b63f5: mov r9, r11
    r9 = v5346;

    // 0x1410b63f8: xor r9, r8
    r9 = t99;

    // 0x1410b63fb: imul r9, r8
    r9 = t100;

    // 0x1410b63ff: mov rcx, r9
    rcx = v5602;

    // 0x1410b6402: shr rcx, 0x3c
    rcx = t101;

    // 0x1410b6406: mov rdx, r9
    rdx = v5602;

    // 0x1410b6409: shr rdx, 0x20
    rdx = t102;

    // 0x1410b640d: shr rdx, cl
    rdx = t103;

    // 0x1410b6410: movzx ecx, bl
    rcx = t104;

    // 0x1410b6413: and esi, ecx
    rsi = t105;

    // 0x1410b6415: mov r11, rsi
    r11 = v5636;

    // 0x1410b641c: xor rdx, r9
    rdx = t106;

    // 0x1410b641f: imul rdx, r8
    rdx = t107;

    // 0x1410b6423: xor rdx, rax
    rdx = t108;

    // 0x1410b6426: sub rdx, r10
    rdx = t109;

    // 0x1410b6429: sub rdx, r12
    rdx = t110;

    // 0x1410b6436: mov rdi, qword ptr [rbp - 0x20]
    rdi = v3130;

    // 0x1410b643a: mov r9, rdi
    r9 = v5692;

    // 0x1410b643d: xor r9, r8
    r9 = v5690;

    // 0x1410b6444: mov rcx, r9
    rcx = v5703;

    // 0x1410b644b: mov rax, r9
    rax = v5703;

    // 0x1410b645f: add r14, rdx
    r14 = t111;

    // 0x1410b6473: mov r9, rdi
    r9 = v5692;

    // 0x1410b6476: mov rbx, rdi
    rbx = v5692;

    // 0x1410b6479: xor r9, r8
    r9 = v5753;

    // 0x1410b6480: mov rcx, r9
    rcx = v5766;

    // 0x1410b6487: mov rsi, r9
    rsi = v5766;

    // 0x1410b6498: imul r14, r11
    r14 = t112;

    // 0x1410b649c: mov rdx, qword ptr [rbp - 0x48]
    rdx = v4009;

    // 0x1410b64a5: lea r8, [r12 + r14]
    r8 = t113;

    // 0x1410b64a9: add r8, r10
    r8 = t114;

    // 0x1410b64b6: sub r9, r8
    r9 = t115;

    // 0x1410b64c0: imul r9, rcx
    r9 = v5833;

    // 0x1410b64e6: mov rax, rbx
    rax = v5757;

    // 0x1410b64e9: xor rax, rdx
    rax = v5891;

    // 0x1410b64f0: mov rcx, rax
    rcx = v5902;

    // 0x1410b64f7: mov r11, rax
    r11 = v5902;

    // 0x1410b6527: mov r15, rbx
    r15 = v5757;

    // 0x1410b652a: xor r15, rdx
    r15 = v5968;

    // 0x1410b6531: mov rcx, r15
    rcx = v5979;

    // 0x1410b6538: mov r11, r15
    r11 = v5979;

    // 0x1410b6566: mov rdx, rbx
    rdx = v5757;

    // 0x1410b6577: xor rdx, r11
    rdx = v6066;

    // 0x1410b657e: mov rcx, rdx
    rcx = v6075;

    // 0x1410b6585: mov rbx, rdx
    rbx = v6075;

    // 0x1410b659c: mov rcx, rbx
    rcx = v6122;

    // 0x1410b659f: sub rcx, r10
    rcx = t116;

    // 0x1410b65a2: sub rcx, r12
    rcx = t117;

    // 0x1410b65a5: sub rcx, r14
    rcx = t118;

    // 0x1410b65a8: sub rcx, r9
    rcx = t119;

    // 0x1410b65b5: add rdx, rcx
    rdx = t120;

    // 0x1410b65b8: add r8, qword ptr [rbp - 0x90]
    r8 = t121;

    // 0x1410b65bf: add r8, r9
    r8 = t122;

    // 0x1410b65cc: add rax, r8
    rax = t123;

    // 0x1410b65d3: add rax, rdx
    rax = v6191;

    // 0x1410b65da: mov rcx, qword ptr [rbp - 0x50]
    rcx = v3048;

    // 0x1410b65de: mov rsi, qword ptr [rbp - 0x78]
    rsi = v3213;

    // 0x1410b65e2: sub rcx, rsi
    rcx = v6222;

    // 0x1410b65f0: mov al, byte ptr [rbp - 0x18]
    rax = t124;

    // 0x1410b65f3: or al, dil
    rax = t125;

    // 0x1410b65f6: mov rdi, qword ptr [rbp - 0x70]
    rdi = v5636;

    // 0x1410b65fa: or rdi, qword ptr [rbp - 0x28]
    rdi = t126;

    // 0x1410b6606: and r10d, edi
    r10 = t127;

    // 0x1410b6609: and r10d, 1
    r10 = t128;

    // 0x1410b660d: or r10d, r15d
    r10 = t128;

    // 0x1410b6614: imul r10, rcx
    r10 = t129;

    // 0x1410b6618: add r10, rsi
    r10 = v6312;

    // 0x1410b6645: mov rdi, qword ptr [rbp - 0x38]
    rdi = v5157;

    // 0x1410b6649: mov r8, rdi
    r8 = v6360;

    // 0x1410b664c: mov rdx, qword ptr [rbp - 0x40]
    rdx = v4893;

    // 0x1410b6650: or r8, rdx
    r8 = v6364;

    // 0x1410b6653: imul r9, r8
    r9 = v6352;

    // 0x1410b665b: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v3077;

    // 0x1410b6662: sub rcx, r11
    rcx = t130;

    // 0x1410b6665: mov rax, qword ptr [rbp - 0x68]
    rax = v2859;

    // 0x1410b6669: sub rcx, rax
    rcx = t131;

    // 0x1410b6676: add r14, rcx
    r14 = t132;

    // 0x1410b6689: mov rcx, qword ptr [rbp - 0x18]
    rcx = v6258;

    // 0x1410b668d: imul r14, rcx
    r14 = t133;

    // 0x1410b6691: sub r12, r14
    r12 = t134;

    // 0x1410b669e: add r11, r12
    r11 = t135;

    // 0x1410b66a7: add rsi, r14
    rsi = t136;

    // 0x1410b66b4: add r14, rsi
    r14 = t137;

    // 0x1410b66b7: mov r9, r15
    r9 = v6104;

    // 0x1410b66ba: or r9, qword ptr [rbp - 0x30]
    r9 = v5841;

    // 0x1410b66be: imul r11, r9
    r11 = v6442;

    // 0x1410b66c2: add r14, r11
    r14 = t138;

    // 0x1410b66c5: mov rax, qword ptr [rbp - 0x28]
    rax = v5467;

    // 0x1410b66c9: or rax, rdx
    rax = v6505;

    // 0x1410b66cf: or rax, qword ptr [rbp - 0x70]
    rax = t139;

    // 0x1410b66d3: or rax, rdi
    rax = v6521;

    // 0x1410b66d6: imul rax, qword ptr [rbp - 0x80]
    rax = t140;

    // 0x1410b66db: mov rdi, rax
    rdi = v6535;

    // 0x1410b670f: imul r12, r8
    r12 = v6580;

    // 0x1410b6716: mov rax, qword ptr [rbp - 0xe0]
    rax = v3117;

    // 0x1410b671d: sub rax, r12
    rax = t141;

    // 0x1410b672a: add rsi, rax
    rsi = t142;

    // 0x1410b672d: imul rsi, rcx
    rsi = t143;

    // 0x1410b6741: sub r11, rsi
    r11 = t144;

    // 0x1410b674e: add rax, r11
    rax = t145;

    // 0x1410b6751: add rsi, r12
    rsi = t146;

    // 0x1410b675e: add r12, rsi
    r12 = t147;

    // 0x1410b6761: imul rax, r9
    rax = v6651;

    // 0x1410b6765: add r12, rax
    r12 = t148;

    // 0x1410b6768: imul r8, qword ptr [rbp - 0xc0]
    r8 = v3560;

    // 0x1410b6770: mov rdx, qword ptr [rbp - 0x60]
    rdx = v3639;

    // 0x1410b6774: add rdi, rdx
    rdi = t149;

    // 0x1410b6777: mov r13, rdi
    r13 = v6695;

    // 0x1410b677a: mov rsi, qword ptr [rbp - 0x10]
    rsi = v3850;

    // 0x1410b6781: imul rsi, rcx
    rsi = t150;

    // 0x1410b6785: mov rdi, qword ptr [rbp - 0xc8]
    rdi = v3598;

    // 0x1410b678f: mov rax, rdi
    rax = v6721;

    // 0x1410b6792: sub rax, rsi
    rax = t151;

    // 0x1410b6795: imul rax, r9
    rax = v6731;

    // 0x1410b67a0: add rsi, rdx
    rsi = t152;

    // 0x1410b67a3: add rsi, rax
    rsi = t153;

    // 0x1410b67aa: mov rax, qword ptr [rbp - 0xa0]
    rax = v5569;

    // 0x1410b67b1: or rax, qword ptr [rbp - 0xa8]
    rax = t154;

    // 0x1410b67b8: mov r11, qword ptr [rbp - 0xd8]
    r11 = v3143;

    // 0x1410b67bf: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v3172;

    // 0x1410b67c6: sub r11, rdx
    r11 = t155;

    // 0x1410b67c9: mov sil, byte ptr [rbp - 1]
    rsi = t156;

    // 0x1410b67cd: mov cl, byte ptr [rbp - 0x50]
    rcx = t157;

    // 0x1410b67d0: or cl, sil
    rcx = t157;

    // 0x1410b67d3: or rax, qword ptr [rbp - 0xb0]
    rax = t158;

    // 0x1410b67da: mov rax, qword ptr [rbp - 0xb8]
    rax = v2673;

    // 0x1410b67e1: mov r15, qword ptr [rbp - 0x20]
    r15 = v6203;

    // 0x1410b67fb: mov r10, qword ptr [rbp - 0x10]
    r10 = v6770;

    // 0x1410b6806: mov r12, rax
    r12 = v6828;

    // 0x1410b6809: setne al
    rax = t159;

    // 0x1410b680c: or al, sil
    rax = t159;

    // 0x1410b680f: and al, cl
    rax = t160;

    // 0x1410b6811: movzx eax, al
    rax = t161;

    // 0x1410b6814: or rax, r9
    rax = t162;

    // 0x1410b6817: imul rax, r11
    rax = t163;

    // 0x1410b681b: add rax, rdx
    rax = t164;

    // 0x1410b6837: mov rdx, qword ptr [rbp - 0x58]
    rdx = v3156;

    // 0x1410b683b: sub rax, rdx
    rax = t165;

    // 0x1410b6848: add rsi, rax
    rsi = t166;

    // 0x1410b684b: imul rsi, r9
    rsi = v6973;

    // 0x1410b684f: add rsi, rdx
    rsi = t167;

    // 0x1410b685a: mov rax, qword ptr [rbp - 0x88]
    rax = t168;

    // 0x1410b6861: sub rax, r8
    rax = t169;

    // 0x1410b6864: mov r8, qword ptr [rbp - 0x18]
    r8 = v6258;

    // 0x1410b6868: imul rax, r8
    rax = t170;

    // 0x1410b686c: sub rdi, rax
    rdi = t171;

    // 0x1410b686f: imul rdi, r9
    rdi = v7020;

    // 0x1410b6873: add rax, qword ptr [rbp - 0x60]
    rax = t172;

    // 0x1410b6877: add rax, rdi
    rax = t173;

    // 0x1410b68a8: mov rcx, qword ptr [rbp - 0x40]
    rcx = v4893;

    // 0x1410b68ac: imul rax, rcx
    rax = v7088;

    // 0x1410b68ba: imul rcx, rdx
    rcx = v7096;

    // 0x1410b68d0: sub rcx, rsi
    rcx = v7098;

    // 0x1410b68e0: imul rdi, r8
    rdi = t174;

    // 0x1410b68e4: sub rcx, rdi
    rcx = t175;

    // 0x1410b68f1: add rdx, rcx
    rdx = t176;

    // 0x1410b68f4: imul rdx, qword ptr [rbp - 0x30]
    rdx = v7148;

    // 0x1410b68f9: sub rcx, rdx
    rcx = t177;

    // 0x1410b6906: add r8, rcx
    r8 = t178;

    // 0x1410b6912: add rax, rsi
    rax = v7182;

    // 0x1410b6915: add rax, rdi
    rax = t179;

    // 0x1410b6918: add rax, rdx
    rax = t180;

    // 0x1410b691b: add rax, r8
    rax = v7206;

    // 0x1410b6928: add rdx, rax
    rdx = t181;

    // 0x1410b692b: add rdx, qword ptr [rbp - 0x20]
    rdx = t182;

    // 0x1410b6936: pop rbp
    rbp = v2057;

    // 0x1404891c3: mov rsp, r12
    rsp = v6900;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6316;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6497;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v6703;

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
    r9 = v6681;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v6887;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v6933;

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
    rbx = v6985;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7040;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1401c07e9: mov rdi, r9
    rdi = v7296;

    // 0x1401c07ec: mov rsi, r8
    rsi = v7272;

    // 0x1401c07f4: mov r15, rcx
    r15 = v7266;

    // 0x1401c07f7: mov eax, dword ptr [rsp + 0x140]
    rax = t7;

    // 0x1401c07fe: mov rbx, qword ptr [rsp + 0x158]
    rbx = v3143;

    // 0x1401c0810: movabs r10, 0xffffffffffff
    r10 = 0xffffffffffff;

    // 0x1401c0824: mov r8, rbx
    r8 = v7467;

    // 0x1401c0827: imul r8, rdx
    r8 = t183;

    // 0x1401c082b: mov r13, r8
    r13 = v7477;

    // 0x1401c082e: shr r13, 0x20
    r13 = t184;

    // 0x1401c0832: mov rcx, r8
    rcx = v7477;

    // 0x1401c0835: shr rcx, 0x3c
    rcx = t185;

    // 0x1401c0839: shr r13, cl
    r13 = t186;

    // 0x1401c083c: xor r13, r8
    r13 = t187;

    // 0x1401c083f: imul r13, rdx
    r13 = t188;

    // 0x1401c0843: xor r13, rbx
    r13 = t189;

    // 0x1401c0850: imul rcx, r13
    rcx = t190;

    // 0x1401c085e: xor r14, rcx
    r14 = t191;

    // 0x1401c0861: imul r14, rax
    r14 = t192;

    // 0x1401c086f: imul rax, r13
    rax = t193;

    // 0x1401c087a: neg rax
    rax = t194;

    // 0x1401c088b: imul rax, r13
    rax = t195;

    // 0x1401c0896: neg rax
    rax = t196;

    // 0x1401c0899: mov rdx, qword ptr [rdx + rax]
    rdx = 0x0;

    // 0x1401c08a7: imul rax, r13
    rax = t197;

    // 0x1401c08b5: xor rbp, rbx
    rbp = t198;

    // 0x1401c08b8: xor rbp, rax
    rbp = t199;

    // 0x1401c08bb: mov r9, rcx
    r9 = v7559;

    // 0x1401c08be: and r9, r10
    r9 = 0x0;

    // 0x1401c08c1: shr rcx, 0x30
    rcx = 0x0;

    // 0x1401c08c5: imul r12, r13
    r12 = t200;

    // 0x1401c08d0: sub rax, r12
    rax = t201;

    // 0x1401c08d3: mov r8, rbp
    r8 = v7594;

    // 0x1401c08d6: call rax
    rsp = 0x7fff001feed8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t202;
    *(uint8_t*)0x7fff001fee4e = t203;
    *(uint8_t*)0x7fff001fee4d = t204;
    *(uint8_t*)0x7fff001fee4c = t205;
    *(uint8_t*)0x7fff001fee4b = t206;
    *(uint8_t*)0x7fff001fee4a = t207;
    *(uint8_t*)0x7fff001fee49 = t208;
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
    *(uint8_t*)0x7fff001fee77 = t209;
    *(uint8_t*)0x7fff001fee76 = t210;
    *(uint8_t*)0x7fff001fee75 = t211;
    *(uint8_t*)0x7fff001fee74 = t212;
    *(uint8_t*)0x7fff001fee73 = t213;
    *(uint8_t*)0x7fff001fee72 = t214;
    *(uint8_t*)0x7fff001fee71 = t215;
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

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t216;
    *(uint8_t*)0x7fff001fee96 = t217;
    *(uint8_t*)0x7fff001fee95 = t218;
    *(uint8_t*)0x7fff001fee94 = t219;
    *(uint8_t*)0x7fff001fee93 = t220;
    *(uint8_t*)0x7fff001fee92 = t221;
    *(uint8_t*)0x7fff001fee91 = t222;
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
    *(uint8_t*)0x7fff001feecf = t223;
    *(uint8_t*)0x7fff001feece = t224;
    *(uint8_t*)0x7fff001feecd = t225;
    *(uint8_t*)0x7fff001feecc = t226;
    *(uint8_t*)0x7fff001feecb = t227;
    *(uint8_t*)0x7fff001feeca = t228;
    *(uint8_t*)0x7fff001feec9 = t229;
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
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t230;
    *(uint8_t*)0x7fff001fee26 = t231;
    *(uint8_t*)0x7fff001fee25 = t232;
    *(uint8_t*)0x7fff001fee24 = t233;
    *(uint8_t*)0x7fff001fee23 = t234;
    *(uint8_t*)0x7fff001fee22 = t235;
    *(uint8_t*)0x7fff001fee21 = t236;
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
    *(uint8_t*)0x7fff001fef2f = t237;
    *(uint8_t*)0x7fff001fef2e = t238;
    *(uint8_t*)0x7fff001fef2d = t239;
    *(uint8_t*)0x7fff001fef2c = t240;
    *(uint8_t*)0x7fff001fef2b = t241;
    *(uint8_t*)0x7fff001fef2a = t242;
    *(uint8_t*)0x7fff001fef29 = t243;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t244;
    *(uint8_t*)0x7fff001fef3e = t245;
    *(uint8_t*)0x7fff001fef3d = t246;
    *(uint8_t*)0x7fff001fef3c = t247;
    *(uint8_t*)0x7fff001fef3b = t248;
    *(uint8_t*)0x7fff001fef3a = t249;
    *(uint8_t*)0x7fff001fef39 = t250;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t251;
    *(uint8_t*)0x7fff001fef46 = t252;
    *(uint8_t*)0x7fff001fef45 = t253;
    *(uint8_t*)0x7fff001fef44 = t254;
    *(uint8_t*)0x7fff001fef43 = t255;
    *(uint8_t*)0x7fff001fef42 = t256;
    *(uint8_t*)0x7fff001fef41 = t257;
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
    *(uint8_t*)0x7fff001fef67 = t258;
    *(uint8_t*)0x7fff001fef66 = t259;
    *(uint8_t*)0x7fff001fef65 = t260;
    *(uint8_t*)0x7fff001fef64 = t261;
    *(uint8_t*)0x7fff001fef63 = t262;
    *(uint8_t*)0x7fff001fef62 = t263;
    *(uint8_t*)0x7fff001fef61 = t264;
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
    *(uint8_t*)0x7fff001fef97 = t265;
    *(uint8_t*)0x7fff001fef96 = t266;
    *(uint8_t*)0x7fff001fef95 = t267;
    *(uint8_t*)0x7fff001fef94 = t268;
    *(uint8_t*)0x7fff001fef93 = t269;
    *(uint8_t*)0x7fff001fef92 = t270;
    *(uint8_t*)0x7fff001fef91 = t271;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t272;
    *(uint8_t*)0x7fff001fef9e = t273;
    *(uint8_t*)0x7fff001fef9d = t274;
    *(uint8_t*)0x7fff001fef9c = t275;
    *(uint8_t*)0x7fff001fef9b = t276;
    *(uint8_t*)0x7fff001fef9a = t277;
    *(uint8_t*)0x7fff001fef99 = t278;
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
    *(uint8_t*)0x7fff001fefb7 = t279;
    *(uint8_t*)0x7fff001fefb6 = t280;
    *(uint8_t*)0x7fff001fefb5 = t281;
    *(uint8_t*)0x7fff001fefb4 = t282;
    *(uint8_t*)0x7fff001fefb3 = t283;
    *(uint8_t*)0x7fff001fefb2 = t284;
    *(uint8_t*)0x7fff001fefb1 = t285;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14038d15a: movups xmmword ptr [rsp + 0x180], xmm1
    *(uint128_t*)0x7fff001fefb8 = 0x0;

    // 0x14038d162: movups xmmword ptr [rsp + 0x190], xmm13
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x1403a00be: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1412f33f0: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1412f33fe: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x1412f3413: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x1410b5a76: push rbp
    *(uint8_t*)0x7fff001fee37 = t258;
    *(uint8_t*)0x7fff001fee36 = t259;
    *(uint8_t*)0x7fff001fee35 = t260;
    *(uint8_t*)0x7fff001fee34 = t261;
    *(uint8_t*)0x7fff001fee33 = t262;
    *(uint8_t*)0x7fff001fee32 = t263;
    *(uint8_t*)0x7fff001fee31 = t264;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1410b5a85: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0x4e;
    *(uint8_t*)0x7fff001feda6 = 0xb1;
    *(uint8_t*)0x7fff001feda5 = 0xed;
    *(uint8_t*)0x7fff001feda4 = 0x5e;
    *(uint8_t*)0x7fff001feda3 = 0x31;
    *(uint8_t*)0x7fff001feda2 = 0x89;
    *(uint8_t*)0x7fff001feda1 = 0xfe;
    *(uint64_t*)0x7fff001feda0 = v2805;

    // 0x1410b5aad: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xbd86058cc3b62568;

    // 0x1410b5ab4: mov qword ptr [rbp - 0x38], rsi
    *(uint64_t*)0x7fff001fedf8 = v2846;

    // 0x1410b5aeb: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x7de3bee2c3dd707b;

    // 0x1410b5aee: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x1410b5afe: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x7de3bee2c3dd707c;

    // 0x1410b5b18: mov qword ptr [rbp - 0x68], rdi
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x1;
    *(uint8_t*)0x7fff001fedcb = 0x40;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x3d;
    *(uint64_t*)0x7fff001fedc8 = v2859;

    // 0x1410b5b3a: cmp r13, rdx
    *(bytes<0>*)<sym> = 0x7024b57849091773;

    // 0x1410b5b4e: cmp r13, rdx
    *(bytes<0>*)<sym> = 0x7024b57849091774;

    // 0x1410b5b7a: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = t286;
    *(uint8_t*)0x7fff001fede6 = t287;
    *(uint8_t*)0x7fff001fede5 = t288;
    *(uint8_t*)0x7fff001fede4 = t289;
    *(uint8_t*)0x7fff001fede3 = t290;
    *(uint8_t*)0x7fff001fede2 = t291;
    *(uint8_t*)0x7fff001fede1 = t292;
    *(uint64_t*)0x7fff001fede0 = v3048;

    // 0x1410b5b89: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = t293;
    *(uint8_t*)0x7fff001fed66 = t294;
    *(uint8_t*)0x7fff001fed65 = t295;
    *(uint8_t*)0x7fff001fed64 = t296;
    *(uint8_t*)0x7fff001fed63 = t297;
    *(uint8_t*)0x7fff001fed62 = t298;
    *(uint8_t*)0x7fff001fed61 = t299;
    *(uint64_t*)0x7fff001fed60 = v3077;

    // 0x1410b5b9f: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t300;
    *(uint8_t*)0x7fff001fedf6 = t301;
    *(uint8_t*)0x7fff001fedf5 = t302;
    *(uint8_t*)0x7fff001fedf4 = t303;
    *(uint8_t*)0x7fff001fedf3 = t304;
    *(uint8_t*)0x7fff001fedf2 = t305;
    *(uint8_t*)0x7fff001fedf1 = t306;
    *(uint64_t*)0x7fff001fedf0 = v3102;

    // 0x1410b5bb3: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = t307;
    *(uint8_t*)0x7fff001fed56 = t308;
    *(uint8_t*)0x7fff001fed55 = t309;
    *(uint8_t*)0x7fff001fed54 = t310;
    *(uint8_t*)0x7fff001fed53 = t311;
    *(uint8_t*)0x7fff001fed52 = t312;
    *(uint8_t*)0x7fff001fed51 = t313;
    *(uint64_t*)0x7fff001fed50 = v3117;

    // 0x1410b5bc2: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v3130;

    // 0x1410b5bce: mov qword ptr [rbp - 0xd8], r15
    *(uint8_t*)0x7fff001fed5f = t314;
    *(uint8_t*)0x7fff001fed5e = t315;
    *(uint8_t*)0x7fff001fed5d = t316;
    *(uint8_t*)0x7fff001fed5c = t317;
    *(uint8_t*)0x7fff001fed5b = t318;
    *(uint8_t*)0x7fff001fed5a = t319;
    *(uint8_t*)0x7fff001fed59 = t320;
    *(uint64_t*)0x7fff001fed58 = v3143;

    // 0x1410b5bdd: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t321;
    *(uint8_t*)0x7fff001fedde = t322;
    *(uint8_t*)0x7fff001feddd = t323;
    *(uint8_t*)0x7fff001feddc = t324;
    *(uint8_t*)0x7fff001feddb = t325;
    *(uint8_t*)0x7fff001fedda = t326;
    *(uint8_t*)0x7fff001fedd9 = t327;
    *(uint64_t*)0x7fff001fedd8 = v3156;

    // 0x1410b5be1: mov r8d, dword ptr [r12 + 0x158]
    *(bytes<0>*)<sym> = t328;

    // 0x1410b5bf1: mov qword ptr [rbp - 0xe8], rdi
    *(uint8_t*)0x7fff001fed4f = 0xd1;
    *(uint8_t*)0x7fff001fed4e = 0xd;
    *(uint8_t*)0x7fff001fed4d = 0xc8;
    *(uint8_t*)0x7fff001fed4c = 0x5f;
    *(uint8_t*)0x7fff001fed4b = 0x60;
    *(uint8_t*)0x7fff001fed4a = 0x3a;
    *(uint8_t*)0x7fff001fed49 = 0x4c;
    *(uint64_t*)0x7fff001fed48 = v3172;

    // 0x1410b5bfd: mov qword ptr [rbp - 0x80], rdi
    *(uint64_t*)0x7fff001fedb0 = v3185;

    // 0x1410b5c09: mov qword ptr [rbp - 0x88], rdi
    *(uint8_t*)0x7fff001fedaf = t329;
    *(uint8_t*)0x7fff001fedae = t330;
    *(uint8_t*)0x7fff001fedad = t331;
    *(uint8_t*)0x7fff001fedac = t332;
    *(uint8_t*)0x7fff001fedab = t333;
    *(uint8_t*)0x7fff001fedaa = t334;
    *(uint8_t*)0x7fff001feda9 = t335;
    *(uint64_t*)0x7fff001feda8 = v3198;

    // 0x1410b5c1e: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v3213;

    // 0x1410b5c97: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v3115;

    // 0x1410b5caf: mov qword ptr [r10 + r9], r15
    *(uint8_t*)0x7fff001ff03f = t314;
    *(uint8_t*)0x7fff001ff03e = t315;
    *(uint8_t*)0x7fff001ff03d = t316;
    *(uint8_t*)0x7fff001ff03c = t317;
    *(uint8_t*)0x7fff001ff03b = t318;
    *(uint8_t*)0x7fff001ff03a = t319;
    *(uint8_t*)0x7fff001ff039 = t320;
    *(uint64_t*)0x7fff001ff038 = v3143;

    // 0x1410b5d52: mov qword ptr [rbp - 0xc0], rdi
    *(uint8_t*)0x7fff001fed77 = 0x33;
    *(uint8_t*)0x7fff001fed76 = 0x7b;
    *(uint8_t*)0x7fff001fed75 = 0xb;
    *(uint8_t*)0x7fff001fed74 = 0xed;
    *(uint8_t*)0x7fff001fed73 = 0x86;
    *(uint8_t*)0x7fff001fed72 = 0x5d;
    *(uint8_t*)0x7fff001fed71 = 0xda;
    *(uint64_t*)0x7fff001fed70 = v3560;

    // 0x1410b5d76: mov qword ptr [rbp - 0xc8], r14
    *(uint8_t*)0x7fff001fed6f = 0xdf;
    *(uint8_t*)0x7fff001fed6e = 0x96;
    *(uint8_t*)0x7fff001fed6d = 0x41;
    *(uint8_t*)0x7fff001fed6c = 0x8d;
    *(uint8_t*)0x7fff001fed6b = 0x76;
    *(uint8_t*)0x7fff001fed6a = 0x83;
    *(uint8_t*)0x7fff001fed69 = 0x2d;
    *(uint64_t*)0x7fff001fed68 = v3598;

    // 0x1410b5d9b: mov qword ptr [rbp - 0x60], rdi
    *(uint64_t*)0x7fff001fedd0 = v3639;

    // 0x1410b5daf: mov qword ptr [r14 + r10], rbx
    *(uint8_t*)0x7fff001ff037 = 0x0;
    *(uint8_t*)0x7fff001ff036 = 0x0;
    *(uint8_t*)0x7fff001ff035 = 0x0;
    *(uint8_t*)0x7fff001ff034 = 0x0;
    *(uint8_t*)0x7fff001ff033 = 0x0;
    *(uint8_t*)0x7fff001ff032 = 0x0;
    *(uint8_t*)0x7fff001ff031 = 0x0;
    *(uint64_t*)0x7fff001ff030 = v3666;

    // 0x1410b5e0e: mov qword ptr [rbp - 0xb8], r12
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x7f;
    *(uint8_t*)0x7fff001fed7c = 0xff;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x1f;
    *(uint8_t*)0x7fff001fed79 = 0xee;
    *(uint64_t*)0x7fff001fed78 = v2673;

    // 0x1410b5e3d: mov qword ptr [r14 + r10], rbx
    *(uint8_t*)0x7fff001ff02f = 0x0;
    *(uint8_t*)0x7fff001ff02e = 0x0;
    *(uint8_t*)0x7fff001ff02d = 0x0;
    *(uint8_t*)0x7fff001ff02c = 0x0;
    *(uint8_t*)0x7fff001ff02b = 0x0;
    *(uint8_t*)0x7fff001ff02a = 0x0;
    *(uint8_t*)0x7fff001ff029 = 0x0;
    *(uint64_t*)0x7fff001ff028 = v3666;

    // 0x1410b5e4e: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v3850;

    // 0x1410b5e9f: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v3304;

    // 0x1410b5edb: sub r8d, eax
    *(bytes<0>*)<sym> = t336;

    // 0x1410b5eea: sub ebx, eax
    *(bytes<0>*)<sym> = t337;

    // 0x1410b5eec: sub ebx, r8d
    *(bytes<0>*)<sym> = t338;

    // 0x1410b5eef: add ebx, 0x6c8f5512
    *(bytes<0>*)<sym> = t339;

    // 0x1410b5ef8: add ebx, r8d
    *(bytes<0>*)<sym> = t340;

    // 0x1410b5efb: add ebx, eax
    *(bytes<0>*)<sym> = t341;

    // 0x1410b5f6f: mov qword ptr [rbp - 0x48], rsi
    *(uint64_t*)0x7fff001fede8 = v4009;

    // 0x1410b60ca: add qword ptr [rbp - 0x80], rdi
    *(uint8_t*)0x7fff001fedb7 = 0xdf;
    *(uint8_t*)0x7fff001fedb6 = 0x96;
    *(uint8_t*)0x7fff001fedb5 = 0xa1;
    *(uint8_t*)0x7fff001fedb4 = 0x8d;
    *(uint8_t*)0x7fff001fedb3 = 0x76;
    *(uint8_t*)0x7fff001fedb2 = 0x83;
    *(uint8_t*)0x7fff001fedb1 = 0x31;
    *(uint64_t*)0x7fff001fedb0 = 0xdf96a18d76833144;

    // 0x1410b60ce: add qword ptr [rbp - 0x88], rdi
    *(uint8_t*)0x7fff001fedaf = t342;
    *(uint8_t*)0x7fff001fedae = t343;
    *(uint8_t*)0x7fff001fedad = t344;
    *(uint8_t*)0x7fff001fedac = t345;
    *(uint8_t*)0x7fff001fedab = t346;
    *(uint8_t*)0x7fff001fedaa = t347;
    *(uint8_t*)0x7fff001feda9 = t348;
    *(uint64_t*)0x7fff001feda8 = t168;

    // 0x1410b610b: mov dword ptr [rcx + r9], ebx
    *(uint8_t*)0x7fff001ff023 = t349;
    *(uint8_t*)0x7fff001ff022 = t350;
    *(uint8_t*)0x7fff001ff021 = t351;
    *(uint8_t*)0x7fff001ff020 = t352;
    *(uint32_t*)0x7fff001ff020 = v4087;

    // 0x1410b6125: cmp rdi, rcx
    *(bytes<0>*)<sym> = t353;

    // 0x1410b6154: and eax, r15d
    *(bytes<0>*)<sym> = t354;

    // 0x1410b61ae: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v4893;

    // 0x1410b61c5: cmp r12, rcx
    *(bytes<0>*)<sym> = 0xf82403938e5e83ae;

    // 0x1410b6209: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x8ace53708f4a6b6d;

    // 0x1410b623f: mov qword ptr [rcx + rdx], r8
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x1c;
    *(uint8_t*)0x7fff001ff009 = 0x7;
    *(uint64_t*)0x7fff001ff008 = v4391;

    // 0x1410b625a: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x1e4d21a95e5c016;

    // 0x1410b628c: mov qword ptr [rbp - 0x38], r14
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v5157;

    // 0x1410b634b: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = t355;
    *(uint8_t*)0x7fff001fed8e = t356;
    *(uint8_t*)0x7fff001fed8d = t357;
    *(uint8_t*)0x7fff001fed8c = t358;
    *(uint8_t*)0x7fff001fed8b = t359;
    *(uint8_t*)0x7fff001fed8a = t360;
    *(uint8_t*)0x7fff001fed89 = t361;
    *(uint64_t*)0x7fff001fed88 = v5386;

    // 0x1410b6369: mov qword ptr [rbp - 0xb0], rdx
    *(uint8_t*)0x7fff001fed87 = t362;
    *(uint8_t*)0x7fff001fed86 = t363;
    *(uint8_t*)0x7fff001fed85 = t364;
    *(uint8_t*)0x7fff001fed84 = t365;
    *(uint8_t*)0x7fff001fed83 = t366;
    *(uint8_t*)0x7fff001fed82 = t367;
    *(uint8_t*)0x7fff001fed81 = t368;
    *(uint64_t*)0x7fff001fed80 = v5426;

    // 0x1410b638c: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5467;

    // 0x1410b63de: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = t369;
    *(uint8_t*)0x7fff001fed96 = t370;
    *(uint8_t*)0x7fff001fed95 = t371;
    *(uint8_t*)0x7fff001fed94 = t372;
    *(uint8_t*)0x7fff001fed93 = t373;
    *(uint8_t*)0x7fff001fed92 = t374;
    *(uint8_t*)0x7fff001fed91 = t375;
    *(uint64_t*)0x7fff001fed90 = v5569;

    // 0x1410b6410: movzx ecx, bl
    *(bytes<0>*)<sym> = t376;
    *(bytes<0>*)<sym> = t377;

    // 0x1410b6413: and esi, ecx
    *(bytes<0>*)<sym> = t378;

    // 0x1410b6418: mov qword ptr [rbp - 0x70], rsi
    *(uint8_t*)0x7fff001fedc7 = t379;
    *(uint8_t*)0x7fff001fedc6 = t380;
    *(uint8_t*)0x7fff001fedc5 = t381;
    *(uint8_t*)0x7fff001fedc4 = t382;
    *(uint8_t*)0x7fff001fedc3 = t383;
    *(uint8_t*)0x7fff001fedc2 = t384;
    *(uint8_t*)0x7fff001fedc1 = t385;
    *(uint64_t*)0x7fff001fedc0 = v5636;

    // 0x1410b64bc: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v5841;

    // 0x1410b64d3: cmp rax, rcx
    *(bytes<0>*)<sym> = 0xd5c32bf709c13811;

    // 0x1410b6517: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x3c308df9e1a2eb6e;

    // 0x1410b6556: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x50dbbd32456354f5;

    // 0x1410b6569: add qword ptr [rbp - 0x10], rbx
    *(uint64_t*)0x7fff001fee20 = v3850;

    // 0x1410b65d6: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t386;
    *(uint8_t*)0x7fff001fee16 = t387;
    *(uint8_t*)0x7fff001fee15 = t388;
    *(uint8_t*)0x7fff001fee14 = t389;
    *(uint8_t*)0x7fff001fee13 = t390;
    *(uint8_t*)0x7fff001fee12 = t391;
    *(uint8_t*)0x7fff001fee11 = t392;
    *(uint64_t*)0x7fff001fee10 = v6203;

    // 0x1410b65fe: mov qword ptr [rbp - 0x18], rdi
    *(uint8_t*)0x7fff001fee1f = t393;
    *(uint8_t*)0x7fff001fee1e = t394;
    *(uint8_t*)0x7fff001fee1d = t395;
    *(uint8_t*)0x7fff001fee1c = t396;
    *(uint8_t*)0x7fff001fee1b = t397;
    *(uint8_t*)0x7fff001fee1a = t398;
    *(uint8_t*)0x7fff001fee19 = t399;
    *(uint64_t*)0x7fff001fee18 = v6258;

    // 0x1410b6606: and r10d, edi
    *(bytes<0>*)<sym> = t400;

    // 0x1410b6609: and r10d, 1
    *(bytes<0>*)<sym> = t401;

    // 0x1410b6610: mov qword ptr [rbp - 0x48], r15
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v6104;

    // 0x1410b66f8: mov qword ptr [rbp - 0x98], r13
    *(uint8_t*)0x7fff001fed9f = 0xf1;
    *(uint8_t*)0x7fff001fed9e = 0xd8;
    *(uint8_t*)0x7fff001fed9d = 0xa3;
    *(uint8_t*)0x7fff001fed9c = 0xb5;
    *(uint8_t*)0x7fff001fed9b = 0x5b;
    *(uint8_t*)0x7fff001fed9a = 0x24;
    *(uint8_t*)0x7fff001fed99 = 0x28;
    *(uint64_t*)0x7fff001fed98 = v5448;

    // 0x1410b679c: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = 0x53;
    *(uint8_t*)0x7fff001fedd6 = 0xe4;
    *(uint8_t*)0x7fff001fedd5 = 0xca;
    *(uint8_t*)0x7fff001fedd4 = 0x60;
    *(uint8_t*)0x7fff001fedd3 = 0xf;
    *(uint8_t*)0x7fff001fedd2 = 0xda;
    *(uint8_t*)0x7fff001fedd1 = 0xad;
    *(uint64_t*)0x7fff001fedd0 = v6743;

    // 0x1410b67a6: mov qword ptr [rbp - 0x10], rsi
    *(uint8_t*)0x7fff001fee27 = t402;
    *(uint8_t*)0x7fff001fee26 = t403;
    *(uint8_t*)0x7fff001fee25 = t404;
    *(uint8_t*)0x7fff001fee24 = t405;
    *(uint8_t*)0x7fff001fee23 = t406;
    *(uint8_t*)0x7fff001fee22 = t407;
    *(uint8_t*)0x7fff001fee21 = t408;
    *(uint64_t*)0x7fff001fee20 = v6770;

    // 0x1410b67e5: mov qword ptr [rax], r15
    *(uint8_t*)0x7fff001fee47 = t409;
    *(uint8_t*)0x7fff001fee46 = t410;
    *(uint8_t*)0x7fff001fee45 = t411;
    *(uint8_t*)0x7fff001fee44 = t412;
    *(uint8_t*)0x7fff001fee43 = t413;
    *(uint8_t*)0x7fff001fee42 = t414;
    *(uint8_t*)0x7fff001fee41 = t415;
    *(uint64_t*)0x7fff001fee40 = v6830;

    // 0x1410b67e8: mov qword ptr [rax + 8], r10
    *(uint8_t*)0x7fff001fee4f = t416;
    *(uint8_t*)0x7fff001fee4e = t417;
    *(uint8_t*)0x7fff001fee4d = t418;
    *(uint8_t*)0x7fff001fee4c = t419;
    *(uint8_t*)0x7fff001fee4b = t420;
    *(uint8_t*)0x7fff001fee4a = t421;
    *(uint8_t*)0x7fff001fee49 = t422;
    *(uint64_t*)0x7fff001fee48 = v6316;

    // 0x1410b67ec: mov qword ptr [rax + 0x30], r14
    *(uint8_t*)0x7fff001fee77 = t423;
    *(uint8_t*)0x7fff001fee76 = t424;
    *(uint8_t*)0x7fff001fee75 = t425;
    *(uint8_t*)0x7fff001fee74 = t426;
    *(uint8_t*)0x7fff001fee73 = t427;
    *(uint8_t*)0x7fff001fee72 = t428;
    *(uint8_t*)0x7fff001fee71 = t429;
    *(uint64_t*)0x7fff001fee70 = v6497;

    // 0x1410b67f0: mov qword ptr [rax + 0x48], r13
    *(uint8_t*)0x7fff001fee8f = t430;
    *(uint8_t*)0x7fff001fee8e = t431;
    *(uint8_t*)0x7fff001fee8d = t432;
    *(uint8_t*)0x7fff001fee8c = t433;
    *(uint8_t*)0x7fff001fee8b = t434;
    *(uint8_t*)0x7fff001fee8a = t435;
    *(uint8_t*)0x7fff001fee89 = t436;
    *(uint64_t*)0x7fff001fee88 = v6703;

    // 0x1410b67f4: mov qword ptr [rax + 0xe8], r12
    *(uint8_t*)0x7fff001fef2f = t437;
    *(uint8_t*)0x7fff001fef2e = t438;
    *(uint8_t*)0x7fff001fef2d = t439;
    *(uint8_t*)0x7fff001fef2c = t440;
    *(uint8_t*)0x7fff001fef2b = t441;
    *(uint8_t*)0x7fff001fef2a = t442;
    *(uint8_t*)0x7fff001fef29 = t443;
    *(uint64_t*)0x7fff001fef28 = v6681;

    // 0x1410b67ff: mov qword ptr [rax + 0xf0], r10
    *(uint8_t*)0x7fff001fef37 = t444;
    *(uint8_t*)0x7fff001fef36 = t445;
    *(uint8_t*)0x7fff001fef35 = t446;
    *(uint8_t*)0x7fff001fef34 = t447;
    *(uint8_t*)0x7fff001fef33 = t448;
    *(uint8_t*)0x7fff001fef32 = t449;
    *(uint8_t*)0x7fff001fef31 = t450;
    *(uint64_t*)0x7fff001fef30 = v6887;

    // 0x1410b6811: movzx eax, al
    *(bytes<0>*)<sym> = t451;
    *(bytes<0>*)<sym> = t452;

    // 0x1410b681e: mov qword ptr [r12 + 0x100], rax
    *(uint8_t*)0x7fff001fef47 = t453;
    *(uint8_t*)0x7fff001fef46 = t454;
    *(uint8_t*)0x7fff001fef45 = t455;
    *(uint8_t*)0x7fff001fef44 = t456;
    *(uint8_t*)0x7fff001fef43 = t457;
    *(uint8_t*)0x7fff001fef42 = t458;
    *(uint8_t*)0x7fff001fef41 = t459;
    *(uint64_t*)0x7fff001fef40 = v6933;

    // 0x1410b6852: mov qword ptr [r12 + 0x150], rsi
    *(uint8_t*)0x7fff001fef97 = t460;
    *(uint8_t*)0x7fff001fef96 = t461;
    *(uint8_t*)0x7fff001fef95 = t462;
    *(uint8_t*)0x7fff001fef94 = t463;
    *(uint8_t*)0x7fff001fef93 = t464;
    *(uint8_t*)0x7fff001fef92 = t465;
    *(uint8_t*)0x7fff001fef91 = t466;
    *(uint64_t*)0x7fff001fef90 = v6985;

    // 0x1410b687a: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t467;
    *(uint8_t*)0x7fff001fefb6 = t468;
    *(uint8_t*)0x7fff001fefb5 = t469;
    *(uint8_t*)0x7fff001fefb4 = t470;
    *(uint8_t*)0x7fff001fefb3 = t471;
    *(uint8_t*)0x7fff001fefb2 = t472;
    *(uint8_t*)0x7fff001fefb1 = t473;
    *(uint64_t*)0x7fff001fefb0 = v7040;

    // 0x1410b6896: mov qword ptr [r12 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v7069;

    // 0x1404891c6: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x48;
    *(uint8_t*)0x7fff001fee39 = 0x91;
    *(uint64_t*)0x7fff001fee38 = 0x1404891cb;

    // 0x1404891d3: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x48;
    *(uint8_t*)0x7fff001feff9 = 0x91;
    *(uint64_t*)0x7fff001feff8 = 0x1404891d7;

    // 0x1401c07d6: push r15
    *(uint8_t*)0x7fff001feff7 = t474;
    *(uint8_t*)0x7fff001feff6 = t475;
    *(uint8_t*)0x7fff001feff5 = t476;
    *(uint8_t*)0x7fff001feff4 = t477;
    *(uint8_t*)0x7fff001feff3 = t478;
    *(uint8_t*)0x7fff001feff2 = t479;
    *(uint8_t*)0x7fff001feff1 = t480;
    *(uint64_t*)0x7fff001feff0 = v7302;

    // 0x1401c07d8: push r14
    *(uint8_t*)0x7fff001fefef = t481;
    *(uint8_t*)0x7fff001fefee = t482;
    *(uint8_t*)0x7fff001fefed = t483;
    *(uint8_t*)0x7fff001fefec = t484;
    *(uint8_t*)0x7fff001fefeb = t485;
    *(uint8_t*)0x7fff001fefea = t486;
    *(uint8_t*)0x7fff001fefe9 = t487;
    *(uint64_t*)0x7fff001fefe8 = v7278;

    // 0x1401c07da: push r13
    *(uint8_t*)0x7fff001fefe7 = t488;
    *(uint8_t*)0x7fff001fefe6 = t489;
    *(uint8_t*)0x7fff001fefe5 = t490;
    *(uint8_t*)0x7fff001fefe4 = t491;
    *(uint8_t*)0x7fff001fefe3 = t492;
    *(uint8_t*)0x7fff001fefe2 = t493;
    *(uint8_t*)0x7fff001fefe1 = t494;
    *(uint64_t*)0x7fff001fefe0 = v7300;

    // 0x1401c07dc: push r12
    *(uint8_t*)0x7fff001fefdf = t495;
    *(uint8_t*)0x7fff001fefde = t496;
    *(uint8_t*)0x7fff001fefdd = t497;
    *(uint8_t*)0x7fff001fefdc = t498;
    *(uint8_t*)0x7fff001fefdb = t499;
    *(uint8_t*)0x7fff001fefda = t500;
    *(uint8_t*)0x7fff001fefd9 = t501;
    *(uint64_t*)0x7fff001fefd8 = v7276;

    // 0x1401c07de: push rsi
    *(uint8_t*)0x7fff001fefd7 = t502;
    *(uint8_t*)0x7fff001fefd6 = t503;
    *(uint8_t*)0x7fff001fefd5 = t504;
    *(uint8_t*)0x7fff001fefd4 = t505;
    *(uint8_t*)0x7fff001fefd3 = t506;
    *(uint8_t*)0x7fff001fefd2 = t507;
    *(uint8_t*)0x7fff001fefd1 = t508;
    *(uint64_t*)0x7fff001fefd0 = v7286;

    // 0x1401c07df: push rdi
    *(uint8_t*)0x7fff001fefcf = t509;
    *(uint8_t*)0x7fff001fefce = t510;
    *(uint8_t*)0x7fff001fefcd = t511;
    *(uint8_t*)0x7fff001fefcc = t512;
    *(uint8_t*)0x7fff001fefcb = t513;
    *(uint8_t*)0x7fff001fefca = t514;
    *(uint8_t*)0x7fff001fefc9 = t515;
    *(uint64_t*)0x7fff001fefc8 = v7318;

    // 0x1401c07e0: push rbp
    *(uint8_t*)0x7fff001fefc7 = t516;
    *(uint8_t*)0x7fff001fefc6 = t517;
    *(uint8_t*)0x7fff001fefc5 = t518;
    *(uint8_t*)0x7fff001fefc4 = t519;
    *(uint8_t*)0x7fff001fefc3 = t520;
    *(uint8_t*)0x7fff001fefc2 = t521;
    *(uint8_t*)0x7fff001fefc1 = t522;
    *(uint64_t*)0x7fff001fefc0 = v7308;

    // 0x1401c07e1: push rbx
    *(uint8_t*)0x7fff001fefbf = t523;
    *(uint8_t*)0x7fff001fefbe = t524;
    *(uint8_t*)0x7fff001fefbd = t525;
    *(uint8_t*)0x7fff001fefbc = t526;
    *(uint8_t*)0x7fff001fefbb = t527;
    *(uint8_t*)0x7fff001fefba = t528;
    *(uint8_t*)0x7fff001fefb9 = t529;
    *(uint64_t*)0x7fff001fefb8 = v7316;

    // 0x1401c07ef: mov qword ptr [rsp + 0x30], rdx
    *(uint8_t*)0x7fff001fef17 = t530;
    *(uint8_t*)0x7fff001fef16 = t531;
    *(uint8_t*)0x7fff001fef15 = t532;
    *(uint8_t*)0x7fff001fef14 = t533;
    *(uint8_t*)0x7fff001fef13 = t534;
    *(uint8_t*)0x7fff001fef12 = t535;
    *(uint8_t*)0x7fff001fef11 = t536;
    *(uint64_t*)0x7fff001fef10 = v7322;

    // 0x1401c08d6: call rax
    *(uint8_t*)0x7fff001feedf = 0x0;
    *(uint8_t*)0x7fff001feede = 0x0;
    *(uint8_t*)0x7fff001feedd = 0x0;
    *(uint8_t*)0x7fff001feedc = 0x1;
    *(uint8_t*)0x7fff001feedb = 0x40;
    *(uint8_t*)0x7fff001feeda = 0x1c;
    *(uint8_t*)0x7fff001feed9 = 0x8;
    *(uint64_t*)0x7fff001feed8 = 0x1401c08d8;

    // 0xc7ac146427047829: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t537;
    *(uint8_t*)0xc7ac146427047829 = t537;

    // 0xc7ac14642704782b: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t538;
    *(uint8_t*)0xc7ac146427047829 = t538;

    // 0xc7ac14642704782d: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t539;
    *(uint8_t*)0xc7ac146427047829 = t539;

    // 0xc7ac14642704782f: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t540;
    *(uint8_t*)0xc7ac146427047829 = t540;

    // 0xc7ac146427047831: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t541;
    *(uint8_t*)0xc7ac146427047829 = t541;

    // 0xc7ac146427047833: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t542;
    *(uint8_t*)0xc7ac146427047829 = t542;

    // 0xc7ac146427047835: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t543;
    *(uint8_t*)0xc7ac146427047829 = t543;

    // 0xc7ac146427047837: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t544;
    *(uint8_t*)0xc7ac146427047829 = t544;

    // 0xc7ac146427047839: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t545;
    *(uint8_t*)0xc7ac146427047829 = t545;

    // 0xc7ac14642704783b: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t546;
    *(uint8_t*)0xc7ac146427047829 = t546;

    // 0xc7ac14642704783d: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t547;
    *(uint8_t*)0xc7ac146427047829 = t547;

    // 0xc7ac14642704783f: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t548;
    *(uint8_t*)0xc7ac146427047829 = t548;

    // 0xc7ac146427047841: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t549;
    *(uint8_t*)0xc7ac146427047829 = t549;

    // 0xc7ac146427047843: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t550;
    *(uint8_t*)0xc7ac146427047829 = t550;

    // 0xc7ac146427047845: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t551;
    *(uint8_t*)0xc7ac146427047829 = t551;

    // 0xc7ac146427047847: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t552;
    *(uint8_t*)0xc7ac146427047829 = t552;

    // 0xc7ac146427047849: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t553;
    *(uint8_t*)0xc7ac146427047829 = t553;

    // 0xc7ac14642704784b: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t554;
    *(uint8_t*)0xc7ac146427047829 = t554;

    // 0xc7ac14642704784d: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t555;
    *(uint8_t*)0xc7ac146427047829 = t555;

    // 0xc7ac14642704784f: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t556;
    *(uint8_t*)0xc7ac146427047829 = t556;

    // 0xc7ac146427047851: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t557;
    *(uint8_t*)0xc7ac146427047829 = t557;

    // 0xc7ac146427047853: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t558;
    *(uint8_t*)0xc7ac146427047829 = t558;

    // 0xc7ac146427047855: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t559;
    *(uint8_t*)0xc7ac146427047829 = t559;

    // 0xc7ac146427047857: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t560;
    *(uint8_t*)0xc7ac146427047829 = t560;

    // 0xc7ac146427047859: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t561;
    *(uint8_t*)0xc7ac146427047829 = t561;

    // 0xc7ac14642704785b: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t562;
    *(uint8_t*)0xc7ac146427047829 = t562;

    // 0xc7ac14642704785d: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t563;
    *(uint8_t*)0xc7ac146427047829 = t563;

    // 0xc7ac14642704785f: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t564;
    *(uint8_t*)0xc7ac146427047829 = t564;

    // 0xc7ac146427047861: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t565;
    *(uint8_t*)0xc7ac146427047829 = t565;

    // 0xc7ac146427047863: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t566;
    *(uint8_t*)0xc7ac146427047829 = t566;

    // 0xc7ac146427047865: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t567;
    *(uint8_t*)0xc7ac146427047829 = t567;

    // 0xc7ac146427047867: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t568;
    *(uint8_t*)0xc7ac146427047829 = t568;

    // 0xc7ac146427047869: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t569;
    *(uint8_t*)0xc7ac146427047829 = t569;

    // 0xc7ac14642704786b: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t570;
    *(uint8_t*)0xc7ac146427047829 = t570;

    // 0xc7ac14642704786d: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t571;
    *(uint8_t*)0xc7ac146427047829 = t571;

    // 0xc7ac14642704786f: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t572;
    *(uint8_t*)0xc7ac146427047829 = t572;

    // 0xc7ac146427047871: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t573;
    *(uint8_t*)0xc7ac146427047829 = t573;

    // 0xc7ac146427047873: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t574;
    *(uint8_t*)0xc7ac146427047829 = t574;

    // 0xc7ac146427047875: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t575;
    *(uint8_t*)0xc7ac146427047829 = t575;

    // 0xc7ac146427047877: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t576;
    *(uint8_t*)0xc7ac146427047829 = t576;

    // 0xc7ac146427047879: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t577;
    *(uint8_t*)0xc7ac146427047829 = t577;

    // 0xc7ac14642704787b: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t578;
    *(uint8_t*)0xc7ac146427047829 = t578;

    // 0xc7ac14642704787d: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t579;
    *(uint8_t*)0xc7ac146427047829 = t579;
```
