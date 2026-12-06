# Devirtualized pseudocode — chain driver_1403b253b

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403b253b` |
| seed | `0xa5fa688d9187ce39` |
| insns_emulated | `1220` |
| expected_insns | `1033` |
| halt_reason | `cpu_fault=1 (disasm='div r8' va=0x140097e22)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x140097e22` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1103 |
| raw mem_writes | 1403 |
| stmts after lifting | 2506 |
| constant-only writes before fold | 1375 |
| constant-only writes after fold  | 1375 |
| byte-stores coalesced | 145 |
| stmts killed by DCE | 852 |
| CSE duplicate RHS avoided | 45 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.07 |

## Final register state (meta.final_regs)

```
   rax = 0xffffffffffffffff
   rcx = 0x1
   rdx = 0x0
   r12 = 0xc7ac1462e6ef78ba
   r13 = 0x8681c1b2370bded3
   rsp = 0x7fff001fee70
   rip = 0x140097e22
```

## CSE common sub-expressions

```
    t1 = (v4970 ^ v4966)
    t2 = (v4972 * v4966)
    t3 = (v4983 >> 0x3c)
    t4 = (v4992 >> 0x20)
    t5 = (v4994 >> (zext<64>(extract<7:0>(v4985)) & 0x3f))
    t6 = (v5010 ^ v5008)
    t7 = (v5012 * v5008)
    t8 = (v5023 >> 0x3c)
    t9 = (v5032 >> 0x20)
   t10 = (v5034 >> (zext<64>(extract<7:0>(v5025)) & 0x3f))
   t11 = (v5001 ^ v4979)
   t12 = (v5048 * v4966)
   t13 = (v5041 ^ v5019)
   t14 = (v5059 * v5008)
   t15 = (v5055 ^ v5066)
   t16 = (v5077 + v5070)
   t17 = (v5089 ^ v5087)
   t18 = (v5091 * v5087)
   t19 = (v5102 >> 0x3c)
   t20 = (v5111 >> 0x20)
   t21 = (v5113 >> (zext<64>(extract<7:0>(v5104)) & 0x3f))
   t22 = (v5120 ^ v5098)
   t23 = (v5127 * v5087)
   t24 = (v5134 ^ v5066)
   t25 = (v5145 ^ v5138)
   t26 = (v5156 ^ v5154)
   t27 = (v5158 * v5154)
   t28 = (v5169 >> 0x3c)
   t29 = (v5178 >> 0x20)
   t30 = (v5180 >> (zext<64>(extract<7:0>(v5171)) & 0x3f))
   t31 = (v5187 ^ v5165)
   t32 = (v5194 * v5154)
   t33 = (v5201 ^ v5066)
   t34 = (v5212 ^ v5205)
   t35 = (v5214 | v5147)
   t36 = concat(0x0, ((v5233 == 1) ? 0x1 : 0x0))
   t37 = (v5239 ^ v5237)
   t38 = (v5241 * v5237)
   t39 = (v5252 >> 0x3c)
   t40 = (v5261 >> 0x20)
   t41 = (v5263 >> (zext<64>(extract<7:0>(v5254)) & 0x3f))
   t42 = (v5270 ^ v5248)
   t43 = (v5277 * v5237)
   t44 = (v5284 ^ v5066)
   t45 = concat(0x0, ((v5303 == 1) ? 0x1 : 0x0))
   t46 = zext<?>(v5309)
   t47 = (v5332 ^ v5328)
   t48 = (v5334 * v5328)
   t49 = (v5345 >> 0x3c)
   t50 = (v5354 >> 0x20)
   t51 = (v5356 >> (zext<64>(extract<7:0>(v5347)) & 0x3f))
   t52 = (v5383 ^ v5370)
   t53 = (v5385 * v5370)
   t54 = (v5396 >> 0x3c)
   t55 = (v5405 >> 0x20)
   t56 = (v5407 >> (zext<64>(extract<7:0>(v5398)) & 0x3f))
   t57 = (v5363 ^ v5341)
   t58 = (v5421 * v5328)
   t59 = (v5414 ^ v5392)
   t60 = (v5432 * v5370)
   t61 = (v5428 ^ v5439)
   t62 = (v5450 ^ v5443)
   t63 = (v5461 ^ v5459)
   t64 = (v5463 * v5459)
   t65 = (v5474 >> 0x3c)
   t66 = (v5483 >> 0x20)
   t67 = (v5485 >> (zext<64>(extract<7:0>(v5476)) & 0x3f))
   t68 = (v5492 ^ v5470)
   t69 = (v5499 * v5459)
   t70 = (v5506 ^ v5439)
   t71 = (v5517 ^ v5510)
   t72 = (v5528 ^ v5526)
   t73 = (v5530 * v5526)
   t74 = (v5541 >> 0x3c)
   t75 = (v5550 >> 0x20)
   t76 = (v5552 >> (zext<64>(extract<7:0>(v5543)) & 0x3f))
   t77 = (v5519 | v5452)
   t78 = (v5559 ^ v5537)
   t79 = (v5573 * v5526)
   t80 = (v5580 ^ v5439)
   t81 = (v5591 ^ v5584)
   t82 = (v5079 * v5310)
   t83 = (v5624 - v5600)
   t84 = (v5593 | v5566)
   t85 = concat(0x0, ((v5643 == 1) ? 0x1 : 0x0))
   t86 = zext<?>(v5649)
   t87 = (v5672 ^ v5670)
   t88 = (v5674 * v5670)
   t89 = (v5685 >> 0x3c)
   t90 = (v5694 >> 0x20)
   t91 = (v5696 >> (zext<64>(extract<7:0>(v5687)) & 0x3f))
   t92 = (v5703 ^ v5681)
   t93 = (v5710 * v5670)
   t94 = (v5717 ^ v5439)
   t95 = (v5634 + v5600)
   t96 = (v5721 - v5728)
   t97 = (v5744 + v5736)
   t98 = (v5746 * v5657)
   t99 = (v5754 + v5728)
  t100 = (v6049 - v5800)
  t101 = (v6158 - v5800)
  t102 = (v6165 - v6072)
  t103 = (v6181 + v6173)
  t104 = (v6193 ^ v6191)
  t105 = (v6195 * v6191)
  t106 = (v6206 >> 0x3c)
  t107 = (v6215 >> 0x20)
  t108 = (v6217 >> (zext<64>(extract<7:0>(v6208)) & 0x3f))
  t109 = (v6224 ^ v6202)
  t110 = (v6240 ^ v6238)
  t111 = (v6242 * v6238)
  t112 = (v6253 >> 0x3c)
  t113 = (v6262 >> 0x20)
  t114 = (v6264 >> (zext<64>(extract<7:0>(v6255)) & 0x3f))
  t115 = (v6231 * v6191)
  t116 = (v6271 ^ v6249)
  t117 = (v6282 * v6238)
  t118 = (v6278 ^ v6289)
  t119 = (v6302 ^ v6300)
  t120 = (v6304 * v6300)
  t121 = (v6315 >> 0x3c)
  t122 = (v6324 >> 0x20)
  t123 = (v6326 >> (zext<64>(extract<7:0>(v6317)) & 0x3f))
  t124 = (v6340 ^ v6293)
  t125 = (v6333 ^ v6311)
  t126 = (v6349 * v6300)
  t127 = (v6356 ^ v6289)
  t128 = (v6367 ^ v6360)
  t129 = (v6369 | v6342)
  t130 = (v6385 ^ v6383)
  t131 = (v6387 * v6383)
  t132 = (v6398 >> 0x3c)
  t133 = (v6407 >> 0x20)
  t134 = (v6409 >> (zext<64>(extract<7:0>(v6400)) & 0x3f))
  t135 = (v6416 ^ v6394)
  t136 = (v6423 * v6383)
  t137 = (v6430 ^ v6289)
  t138 = (v6441 ^ v6434)
  t139 = (v6478 + v5800)
  t140 = (v6488 - v6480)
  t141 = (v6443 | v6376)
  t142 = concat(0x0, ((v6527 == 1) ? 0x1 : 0x0))
  t143 = (v6535 + v5330)
  t144 = (v5330 ^ v6558)
  t145 = (v6560 * v6558)
  t146 = (v6571 >> 0x3c)
  t147 = (v6580 >> 0x20)
  t148 = (v6582 >> (zext<64>(extract<7:0>(v6573)) & 0x3f))
  t149 = zext<?>(v6596)
  t150 = (v6589 ^ v6567)
  t151 = (v6604 * v6558)
  t152 = (v6611 ^ v6289)
  t153 = (v6632 + v6615)
  t154 = (v6615 - v5800)
  t155 = (v6659 - v6072)
  t156 = (v6675 - v6511)
  t157 = (v6691 + v6683)
  t158 = (v6480 + v2805)
  t159 = (v6701 + v6511)
  t160 = (v6717 + v6709)
  t161 = (v6693 * v6597)
  t162 = (v6719 + v6729)
  t163 = (v6796 - v6798)
  t164 = (v6800 * v6828)
  t165 = (v6848 + v6798)
  t166 = (v6892 + v6881)
  t167 = (v6961 - v6971)
  t168 = (v6983 * v6846)
  t169 = (v6991 + v6975)
  t170 = (v7024 | v5606)
  t171 = (v7033 * v7035)
  t172 = (v7041 + v7037)
  t173 = (v7043 * v7026)
  t174 = (v7037 - v7051)
  t175 = (v7074 + v7066)
  t176 = (v7066 - v7084)
  t177 = (v7109 + v7101)
  t178 = (v7130 | v7123)
  t179 = (v7144 * v7137)
  t180 = (v7146 + v7020)
  t181 = (v7169 * v7171)
  t182 = (v7171 - v7177)
  t183 = (v7173 - v7177)
  t184 = (v7195 - v3006)
  t185 = (v7197 * v7026)
  t186 = (v7026 * v7179)
  t187 = (v7220 + v7177)
  t188 = (v7187 - v7220)
  t189 = (v7179 - v7220)
  t190 = (v7224 + v7242)
  t191 = (v7234 - v7242)
  t192 = (v7262 * v7035)
  t193 = (v7268 | v7099)
  t194 = (v7270 | v5606)
  t195 = (v7279 | v7123)
  t196 = (v7123 | v6995)
  t197 = (v7254 * v7304)
  t198 = (v7311 + v7246)
  t199 = (v7358 | v6995)
  t200 = (v7360 | v7286)
  t201 = (v7367 * v7350)
  t202 = (v7380 + v7374)
  t203 = (v7407 - v7409)
  t204 = (v7419 + v7411)
  t205 = (v7421 * v6828)
  t206 = (v7431 + v7439)
  t207 = (v7581 * v7137)
  t208 = (v7587 + v7583)
  t209 = (v7589 * v2993)
  t210 = (v7612 * v7614)
  t211 = (v7616 - v7620)
  t212 = (v7630 + v7620)
  t213 = (v7614 + v7634)
  t214 = -(v7634)
  t215 = (v7650 * v7304)
  t216 = (v7658 + v7642)
  t217 = (v7695 * v7137)
  t218 = (v7703 + v7685)
  t219 = (v7740 * v7137)
  t220 = (v7748 + v7730)
  t221 = (v7771 - v7773)
  t222 = (v7783 + v7775)
  t223 = (v7785 * v6828)
  t224 = (v7850 * v7556)
  t225 = (v7842 + v7852)
  t226 = (v7883 + v7875)
  t227 = (v7875 - v7893)
  t228 = (v7905 + v7897)
  t229 = (v7907 * v7556)
  t230 = (v7264 + v2965)
  t231 = (v7919 + v7051)
  t232 = (v7927 + v7084)
  t233 = (v7943 + v7893)
  t234 = (v7951 + v7915)
  t235 = (v7967 + v7959)
  t236 = (v7969 + v6733)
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
  t321 = extract<63:56>(v2818)
  t322 = extract<55:48>(v2818)
  t323 = extract<47:40>(v2818)
  t324 = extract<39:32>(v2818)
  t325 = extract<31:24>(v2818)
  t326 = extract<23:16>(v2818)
  t327 = extract<15:8>(v2818)
  t328 = extract<63:56>(v2831)
  t329 = extract<55:48>(v2831)
  t330 = extract<47:40>(v2831)
  t331 = extract<39:32>(v2831)
  t332 = extract<31:24>(v2831)
  t333 = extract<23:16>(v2831)
  t334 = extract<15:8>(v2831)
  t335 = extract<63:56>(v2919)
  t336 = extract<55:48>(v2919)
  t337 = extract<47:40>(v2919)
  t338 = extract<39:32>(v2919)
  t339 = extract<31:24>(v2919)
  t340 = extract<23:16>(v2919)
  t341 = extract<15:8>(v2919)
  t342 = extract<63:56>(v2952)
  t343 = extract<55:48>(v2952)
  t344 = extract<47:40>(v2952)
  t345 = extract<39:32>(v2952)
  t346 = extract<31:24>(v2952)
  t347 = extract<23:16>(v2952)
  t348 = extract<15:8>(v2952)
  t349 = extract<63:56>(v2967)
  t350 = extract<55:48>(v2967)
  t351 = extract<47:40>(v2967)
  t352 = extract<39:32>(v2967)
  t353 = extract<31:24>(v2967)
  t354 = extract<23:16>(v2967)
  t355 = extract<15:8>(v2967)
  t356 = extract<63:56>(v2993)
  t357 = extract<55:48>(v2993)
  t358 = extract<47:40>(v2993)
  t359 = extract<39:32>(v2993)
  t360 = extract<31:24>(v2993)
  t361 = extract<23:16>(v2993)
  t362 = extract<15:8>(v2993)
  t363 = extract<63:56>(v3006)
  t364 = extract<55:48>(v3006)
  t365 = extract<47:40>(v3006)
  t366 = extract<39:32>(v3006)
  t367 = extract<31:24>(v3006)
  t368 = extract<23:16>(v3006)
  t369 = extract<15:8>(v3006)
  t370 = extract<63:56>(v3032)
  t371 = extract<55:48>(v3032)
  t372 = extract<47:40>(v3032)
  t373 = extract<39:32>(v3032)
  t374 = extract<31:24>(v3032)
  t375 = extract<23:16>(v3032)
  t376 = extract<15:8>(v3032)
  t377 = extract<63:56>(v3058)
  t378 = extract<55:48>(v3058)
  t379 = extract<47:40>(v3058)
  t380 = extract<39:32>(v3058)
  t381 = extract<31:24>(v3058)
  t382 = extract<23:16>(v3058)
  t383 = extract<15:8>(v3058)
  t384 = extract<63:56>(v3073)
  t385 = extract<55:48>(v3073)
  t386 = extract<47:40>(v3073)
  t387 = extract<39:32>(v3073)
  t388 = extract<31:24>(v3073)
  t389 = extract<23:16>(v3073)
  t390 = extract<15:8>(v3073)
  t391 = extract<63:56>(v3071)
  t392 = extract<55:48>(v3071)
  t393 = extract<47:40>(v3071)
  t394 = extract<39:32>(v3071)
  t395 = extract<31:24>(v3071)
  t396 = extract<23:16>(v3071)
  t397 = extract<15:8>(v3071)
  t398 = extract<63:56>(v3473)
  t399 = extract<55:48>(v3473)
  t400 = extract<47:40>(v3473)
  t401 = extract<39:32>(v3473)
  t402 = extract<31:24>(v3473)
  t403 = extract<23:16>(v3473)
  t404 = extract<15:8>(v3473)
  t405 = extract<63:56>(v3539)
  t406 = extract<55:48>(v3539)
  t407 = extract<47:40>(v3539)
  t408 = extract<39:32>(v3539)
  t409 = extract<31:24>(v3539)
  t410 = extract<23:16>(v3539)
  t411 = extract<15:8>(v3539)
  t412 = (v5288 - v5295)
  t413 = (extract<31:0>(v5307) & extract<31:0>(v5235))
  t414 = extract<63:56>(v5310)
  t415 = extract<55:48>(v5310)
  t416 = extract<47:40>(v5310)
  t417 = extract<39:32>(v5310)
  t418 = extract<31:24>(v5309)
  t419 = extract<23:16>(v5309)
  t420 = extract<15:8>(v5309)
  t421 = (extract<31:0>(v5647) & 0x1)
  t422 = extract<63:56>(v5650)
  t423 = extract<55:48>(v5650)
  t424 = extract<47:40>(v5650)
  t425 = extract<39:32>(v5650)
  t426 = extract<31:24>(v5649)
  t427 = extract<23:16>(v5649)
  t428 = extract<15:8>(v5649)
  t429 = extract<63:56>(v6539)
  t430 = extract<55:48>(v6539)
  t431 = extract<47:40>(v6539)
  t432 = extract<39:32>(v6539)
  t433 = extract<31:24>(v6539)
  t434 = extract<23:16>(v6539)
  t435 = extract<15:8>(v6539)
  t436 = (extract<31:0>(v6529) & 0x1)
  t437 = extract<63:56>(v6640)
  t438 = extract<55:48>(v6640)
  t439 = extract<47:40>(v6640)
  t440 = extract<39:32>(v6640)
  t441 = extract<31:24>(v6640)
  t442 = extract<23:16>(v6640)
  t443 = extract<15:8>(v6640)
  t444 = extract<63:56>(v6733)
  t445 = extract<55:48>(v6733)
  t446 = extract<47:40>(v6733)
  t447 = extract<39:32>(v6733)
  t448 = extract<31:24>(v6733)
  t449 = extract<23:16>(v6733)
  t450 = extract<15:8>(v6733)
  t451 = extract<63:56>(v6828)
  t452 = extract<55:48>(v6828)
  t453 = extract<47:40>(v6828)
  t454 = extract<39:32>(v6828)
  t455 = extract<31:24>(v6596)
  t456 = extract<23:16>(v6596)
  t457 = extract<15:8>(v6596)
  t458 = extract<63:56>(v6852)
  t459 = extract<55:48>(v6852)
  t460 = extract<47:40>(v6852)
  t461 = extract<39:32>(v6852)
  t462 = extract<31:24>(v6852)
  t463 = extract<23:16>(v6852)
  t464 = extract<15:8>(v6852)
  t465 = extract<63:56>(v6997)
  t466 = extract<55:48>(v6997)
  t467 = extract<47:40>(v6997)
  t468 = extract<39:32>(v6997)
  t469 = extract<31:24>(v6997)
  t470 = extract<23:16>(v6997)
  t471 = extract<15:8>(v6997)
  t472 = extract<63:56>(v7051)
  t473 = extract<55:48>(v7051)
  t474 = extract<47:40>(v7051)
  t475 = extract<39:32>(v7051)
  t476 = extract<31:24>(v7051)
  t477 = extract<23:16>(v7051)
  t478 = extract<15:8>(v7051)
  t479 = extract<63:56>(v7084)
  t480 = extract<55:48>(v7084)
  t481 = extract<47:40>(v7084)
  t482 = extract<39:32>(v7084)
  t483 = extract<31:24>(v7084)
  t484 = extract<23:16>(v7084)
  t485 = extract<15:8>(v7084)
  t486 = extract<63:56>(v7150)
  t487 = extract<55:48>(v7150)
  t488 = extract<47:40>(v7150)
  t489 = extract<39:32>(v7150)
  t490 = extract<31:24>(v7150)
  t491 = extract<23:16>(v7150)
  t492 = extract<15:8>(v7150)
  t493 = extract<63:56>(v7205)
  t494 = extract<55:48>(v7205)
  t495 = extract<47:40>(v7205)
  t496 = extract<39:32>(v7205)
  t497 = extract<31:24>(v7205)
  t498 = extract<23:16>(v7205)
  t499 = extract<15:8>(v7205)
  t500 = extract<63:56>(v6995)
  t501 = extract<55:48>(v6995)
  t502 = extract<47:40>(v6995)
  t503 = extract<39:32>(v6995)
  t504 = extract<63:56>(v7315)
  t505 = extract<55:48>(v7315)
  t506 = extract<47:40>(v7315)
  t507 = extract<39:32>(v7315)
  t508 = extract<31:24>(v7315)
  t509 = extract<23:16>(v7315)
  t510 = extract<15:8>(v7315)
  t511 = extract<63:56>(v7388)
  t512 = extract<55:48>(v7388)
  t513 = extract<47:40>(v7388)
  t514 = extract<39:32>(v7388)
  t515 = extract<31:24>(v7388)
  t516 = extract<23:16>(v7388)
  t517 = extract<15:8>(v7388)
  t518 = extract<63:56>(v7443)
  t519 = extract<55:48>(v7443)
  t520 = extract<47:40>(v7443)
  t521 = extract<39:32>(v7443)
  t522 = extract<31:24>(v7443)
  t523 = extract<23:16>(v7443)
  t524 = extract<15:8>(v7443)
  t525 = extract<63:56>(v7597)
  t526 = extract<55:48>(v7597)
  t527 = extract<47:40>(v7597)
  t528 = extract<39:32>(v7597)
  t529 = extract<31:24>(v7597)
  t530 = extract<23:16>(v7597)
  t531 = extract<15:8>(v7597)
  t532 = extract<63:56>(v7662)
  t533 = extract<55:48>(v7662)
  t534 = extract<47:40>(v7662)
  t535 = extract<39:32>(v7662)
  t536 = extract<31:24>(v7662)
  t537 = extract<23:16>(v7662)
  t538 = extract<15:8>(v7662)
  t539 = extract<63:56>(v7707)
  t540 = extract<55:48>(v7707)
  t541 = extract<47:40>(v7707)
  t542 = extract<39:32>(v7707)
  t543 = extract<31:24>(v7707)
  t544 = extract<23:16>(v7707)
  t545 = extract<15:8>(v7707)
  t546 = extract<63:56>(v7752)
  t547 = extract<55:48>(v7752)
  t548 = extract<47:40>(v7752)
  t549 = extract<39:32>(v7752)
  t550 = extract<31:24>(v7752)
  t551 = extract<23:16>(v7752)
  t552 = extract<15:8>(v7752)
  t553 = extract<63:56>(v7807)
  t554 = extract<55:48>(v7807)
  t555 = extract<47:40>(v7807)
  t556 = extract<39:32>(v7807)
  t557 = extract<31:24>(v7807)
  t558 = extract<23:16>(v7807)
  t559 = extract<15:8>(v7807)
  t560 = extract<63:56>(v7856)
  t561 = extract<55:48>(v7856)
  t562 = extract<47:40>(v7856)
  t563 = extract<39:32>(v7856)
  t564 = extract<31:24>(v7856)
  t565 = extract<23:16>(v7856)
  t566 = extract<15:8>(v7856)
  t567 = extract<63:56>(v8049)
  t568 = extract<55:48>(v8049)
  t569 = extract<47:40>(v8049)
  t570 = extract<39:32>(v8049)
  t571 = extract<31:24>(v8049)
  t572 = extract<23:16>(v8049)
  t573 = extract<15:8>(v8049)
  t574 = extract<63:56>(v8025)
  t575 = extract<55:48>(v8025)
  t576 = extract<47:40>(v8025)
  t577 = extract<39:32>(v8025)
  t578 = extract<31:24>(v8025)
  t579 = extract<23:16>(v8025)
  t580 = extract<15:8>(v8025)
  t581 = extract<63:56>(v8047)
  t582 = extract<55:48>(v8047)
  t583 = extract<47:40>(v8047)
  t584 = extract<39:32>(v8047)
  t585 = extract<31:24>(v8047)
  t586 = extract<23:16>(v8047)
  t587 = extract<15:8>(v8047)
  t588 = extract<63:56>(v8033)
  t589 = extract<55:48>(v8033)
  t590 = extract<47:40>(v8033)
  t591 = extract<39:32>(v8033)
  t592 = extract<31:24>(v8033)
  t593 = extract<23:16>(v8033)
  t594 = extract<15:8>(v8033)
  t595 = extract<63:56>(v8065)
  t596 = extract<55:48>(v8065)
  t597 = extract<47:40>(v8065)
  t598 = extract<39:32>(v8065)
  t599 = extract<31:24>(v8065)
  t600 = extract<23:16>(v8065)
  t601 = extract<15:8>(v8065)
  t602 = extract<63:56>(v8055)
  t603 = extract<55:48>(v8055)
  t604 = extract<47:40>(v8055)
  t605 = extract<39:32>(v8055)
  t606 = extract<31:24>(v8055)
  t607 = extract<23:16>(v8055)
  t608 = extract<15:8>(v8055)
  t609 = extract<63:56>(v8063)
  t610 = extract<55:48>(v8063)
  t611 = extract<47:40>(v8063)
  t612 = extract<39:32>(v8063)
  t613 = extract<31:24>(v8063)
  t614 = extract<23:16>(v8063)
  t615 = extract<15:8>(v8063)
  t616 = extract<63:56>(v8069)
  t617 = extract<55:48>(v8069)
  t618 = extract<47:40>(v8069)
  t619 = extract<39:32>(v8069)
  t620 = extract<31:24>(v8069)
  t621 = extract<23:16>(v8069)
  t622 = extract<15:8>(v8069)
  t623 = extract<63:56>(v8197)
  t624 = extract<55:48>(v8197)
  t625 = extract<47:40>(v8197)
  t626 = extract<39:32>(v8197)
  t627 = extract<31:24>(v8197)
  t628 = extract<23:16>(v8197)
  t629 = extract<15:8>(v8197)
  t630 = extract<63:56>(v8195)
  t631 = extract<55:48>(v8195)
  t632 = extract<47:40>(v8195)
  t633 = extract<39:32>(v8195)
  t634 = extract<31:24>(v8195)
  t635 = extract<23:16>(v8195)
  t636 = extract<15:8>(v8195)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1417cd945: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14157d401: mov rbp, rsp
    rbp = v2783;

    // 0x14157d40b: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x14157d413: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x14157d41c: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x14157d42e: mov rax, qword ptr [r12 + 0xa8]
    rax = v2315;

    // 0x14157d436: mov rcx, qword ptr [r12 + 0x1a0]
    rcx = v2744;

    // 0x14157d469: mov rdi, rsi
    rdi = v2891;

    // 0x14157d47c: mov rdx, qword ptr [r12 + 0x50]
    rdx = v2054;

    // 0x14157d485: imul r8, r9
    r8 = v2911;

    // 0x14157d48f: mov r8, qword ptr [r12 + 0x88]
    r8 = v2058;

    // 0x14157d49b: mov r15, qword ptr [r12 + 0xc0]
    r15 = v2390;

    // 0x14157d4a3: mov rdi, qword ptr [r12 + 0xe8]
    rdi = v2051;

    // 0x14157d4b2: mov rdi, qword ptr [r12 + 0xf0]
    rdi = v2406;

    // 0x14157d4be: mov r13, qword ptr [r12 + 0xf8]
    r13 = v2053;

    // 0x14157d4cd: mov r14, qword ptr [r12 + 0x100]
    r14 = v2055;

    // 0x14157d4e8: mov rdi, qword ptr [r12 + 0x120]
    rdi = v2057;

    // 0x14157d503: mov rdi, qword ptr [r12 + 0x150]
    rdi = v2403;

    // 0x14157d50f: mov rdi, qword ptr [r12 + 0x158]
    rdi = v2059;

    // 0x14157d517: mov rbx, qword ptr [r12 + 0x170]
    rbx = v2049;

    // 0x14157d526: mov rbx, qword ptr [r12 + 0x198]
    rbx = v2729;

    // 0x14157d54d: mov rbx, rsi
    rbx = v2891;

    // 0x14157d560: imul r14, r9
    r14 = v3133;

    // 0x14157d585: mov rbx, rsi
    rbx = v2891;

    // 0x14157d598: imul r14, r9
    r14 = v3195;

    // 0x14157d5bd: mov rbx, rsi
    rbx = v2891;

    // 0x14157d5d0: imul r14, r9
    r14 = v3257;

    // 0x14157d5f5: mov rbx, rsi
    rbx = v2891;

    // 0x14157d608: imul r14, r9
    r14 = v3319;

    // 0x14157d62d: mov rbx, rsi
    rbx = v2891;

    // 0x14157d640: imul r14, r9
    r14 = v3381;

    // 0x14157d665: mov r11, rsi
    r11 = v2891;

    // 0x14157d678: imul rbx, r9
    rbx = v3443;

    // 0x14157d68c: mov rdx, qword ptr [rbp - 0x18]
    rdx = v3032;

    // 0x14157d6a1: mov r10, rsi
    r10 = v2891;

    // 0x14157d6b4: imul r11, r9
    r11 = v3507;

    // 0x14157d6bb: mov r14, rax
    r14 = v2857;

    // 0x14157d6cb: mov rax, qword ptr [rbp - 8]
    rax = v3058;

    // 0x14157d6e0: mov r8, rsi
    r8 = v2891;

    // 0x14157d71d: imul r10, r9
    r10 = v3573;

    // 0x14157d740: mov r10, rdx
    r10 = v3661;

    // 0x14157d753: imul r11, r9
    r11 = v3675;

    // 0x14157d775: mov r8, rsi
    r8 = v2891;

    // 0x14157d788: imul r10, r9
    r10 = v3729;

    // 0x14157d7c7: mov r10, rsi
    r10 = v2891;

    // 0x14157d7da: imul r8, r9
    r8 = v3810;

    // 0x14157d806: mov r11, rax
    r11 = v3869;

    // 0x14157d82f: imul rbx, rax
    rbx = v3900;

    // 0x14157d86d: imul rbx, rax
    rbx = v3964;

    // 0x14157d88f: mov r8, rsi
    r8 = v2891;

    // 0x14157d8a2: imul r10, r9
    r10 = v4028;

    // 0x14157d8cc: imul rbx, rax
    rbx = v4067;

    // 0x14157d8ed: mov r10, rax
    r10 = v4114;

    // 0x14157d8f0: mov r13, rax
    r13 = v4114;

    // 0x14157d917: imul rbx, r11
    rbx = v4146;

    // 0x14157d939: mov r8, r14
    r8 = v3527;

    // 0x14157d93c: mov r10, rdx
    r10 = v3661;

    // 0x14157d952: mov rax, qword ptr [rbp - 0x68]
    rax = v2980;

    // 0x14157d97c: add rdx, r8
    rdx = v4254;

    // 0x14157d986: imul rdi, r11
    rdi = v4220;

    // 0x14157d99b: mov rdi, rsi
    rdi = v2891;

    // 0x14157d9ae: imul r8, r9
    r8 = v4309;

    // 0x14157d9d8: imul r10, r11
    r10 = v4348;

    // 0x14157d9ec: mov r8, r13
    r8 = v4123;

    // 0x14157da0c: imul r10, r11
    r10 = v4405;

    // 0x14157da2e: mov rdx, rsi
    rdx = v2891;

    // 0x14157da6a: mov rdx, rax
    rdx = v4513;

    // 0x14157da6d: or rdx, r11
    rdx = v3871;

    // 0x14157da70: imul r10, rdx
    r10 = v4469;

    // 0x14157da84: mov rax, qword ptr [r10 + r8]
    rax = v3768;

    // 0x14157da9c: mov r10, rsi
    r10 = v2891;

    // 0x14157daaf: imul rbx, rdx
    rbx = v4591;

    // 0x14157dac3: mov rax, qword ptr [r10 + r8]
    rax = v3768;

    // 0x14157dadb: mov r10, rsi
    r10 = v2891;

    // 0x14157daee: imul rbx, rdx
    rbx = v4655;

    // 0x14157db02: mov rax, qword ptr [rdx + r8]
    rax = v3768;

    // 0x14157db0d: mov rdx, r9
    rdx = v2887;

    // 0x14157db10: imul rdx, rsi
    rdx = v2891;

    // 0x14157db31: mov r8, rsi
    r8 = v2891;

    // 0x14157db41: imul r10, rdi
    r10 = v4723;

    // 0x14157db4f: imul r8, r11
    r8 = v4772;

    // 0x14157db53: mov rax, qword ptr [r8 + rdx]
    rax = v3768;

    // 0x14157db61: mov r10, rcx
    r10 = v2859;

    // 0x14157db77: imul r8, r9
    r8 = v4818;

    // 0x14157db88: mov rsi, r10
    rsi = v4799;

    // 0x14157dba4: imul r10, r11
    r10 = v4859;

    // 0x14157dbd2: imul r8, r11
    r8 = v4933;

    // 0x14157dbf1: mov rax, qword ptr [rbp - 0x48]
    rax = v2818;

    // 0x14157dbf5: mov rbx, rax
    rbx = v4968;

    // 0x14157dbf8: xor rbx, rdx
    rbx = t1;

    // 0x14157dbfb: imul rbx, rdx
    rbx = t2;

    // 0x14157dbff: mov rcx, rbx
    rcx = v4979;

    // 0x14157dc02: shr rcx, 0x3c
    rcx = t3;

    // 0x14157dc06: mov r10, rbx
    r10 = v4979;

    // 0x14157dc09: shr r10, 0x20
    r10 = t4;

    // 0x14157dc0d: shr r10, cl
    r10 = t5;

    // 0x14157dc1a: mov r15, rax
    r15 = v4968;

    // 0x14157dc1d: xor r15, r14
    r15 = t6;

    // 0x14157dc20: imul r15, r14
    r15 = t7;

    // 0x14157dc24: mov rcx, r15
    rcx = v5019;

    // 0x14157dc27: shr rcx, 0x3c
    rcx = t8;

    // 0x14157dc2b: mov r8, r15
    r8 = v5019;

    // 0x14157dc2e: shr r8, 0x20
    r8 = t9;

    // 0x14157dc32: shr r8, cl
    r8 = t10;

    // 0x14157dc35: xor r10, rbx
    r10 = t11;

    // 0x14157dc38: imul r10, rdx
    r10 = t12;

    // 0x14157dc3c: xor r8, r15
    r8 = t13;

    // 0x14157dc3f: imul r8, r14
    r8 = t14;

    // 0x14157dc43: xor r10, r8
    r10 = t15;

    // 0x14157dc50: add rdx, r10
    rdx = t16;

    // 0x14157dc5d: mov rbx, rax
    rbx = v4968;

    // 0x14157dc60: xor rbx, r10
    rbx = t17;

    // 0x14157dc63: imul rbx, r10
    rbx = t18;

    // 0x14157dc67: mov rcx, rbx
    rcx = v5098;

    // 0x14157dc6a: shr rcx, 0x3c
    rcx = t19;

    // 0x14157dc6e: mov r14, rbx
    r14 = v5098;

    // 0x14157dc71: shr r14, 0x20
    r14 = t20;

    // 0x14157dc75: shr r14, cl
    r14 = t21;

    // 0x14157dc78: xor r14, rbx
    r14 = t22;

    // 0x14157dc7b: imul r14, r10
    r14 = t23;

    // 0x14157dc7f: xor r14, r8
    r14 = t24;

    // 0x14157dc8c: xor r10, r14
    r10 = t25;

    // 0x14157dc99: mov r14, rax
    r14 = v4968;

    // 0x14157dc9c: xor r14, rbx
    r14 = t26;

    // 0x14157dc9f: imul r14, rbx
    r14 = t27;

    // 0x14157dca3: mov rcx, r14
    rcx = v5165;

    // 0x14157dca6: shr rcx, 0x3c
    rcx = t28;

    // 0x14157dcaa: mov r15, r14
    r15 = v5165;

    // 0x14157dcad: shr r15, 0x20
    r15 = t29;

    // 0x14157dcb1: shr r15, cl
    r15 = t30;

    // 0x14157dcb4: xor r15, r14
    r15 = t31;

    // 0x14157dcb7: imul r15, rbx
    r15 = t32;

    // 0x14157dcbb: xor r15, r8
    r15 = t33;

    // 0x14157dcc8: xor rcx, r15
    rcx = t34;

    // 0x14157dccd: or rcx, r10
    rcx = t35;

    // 0x14157dcd0: sete bl
    rbx = t36;

    // 0x14157dcdd: mov r14, rax
    r14 = v4968;

    // 0x14157dce0: xor r14, r10
    r14 = t37;

    // 0x14157dce3: imul r14, r10
    r14 = t38;

    // 0x14157dce7: mov rcx, r14
    rcx = v5248;

    // 0x14157dcea: shr rcx, 0x3c
    rcx = t39;

    // 0x14157dcee: mov r15, r14
    r15 = v5248;

    // 0x14157dcf1: shr r15, 0x20
    r15 = t40;

    // 0x14157dcf5: shr r15, cl
    r15 = t41;

    // 0x14157dcf8: xor r15, r14
    r15 = t42;

    // 0x14157dcfb: imul r15, r10
    r15 = t43;

    // 0x14157dcff: xor r15, r8
    r15 = t44;

    // 0x14157dd14: sete al
    rax = t45;

    // 0x14157dd17: and eax, ebx
    rax = t46;

    // 0x14157dd2a: mov r13, qword ptr [rbp - 0x30]
    r13 = v2919;

    // 0x14157dd2e: mov r14, r13
    r14 = v5330;

    // 0x14157dd31: xor r14, r10
    r14 = t47;

    // 0x14157dd34: imul r14, r10
    r14 = t48;

    // 0x14157dd38: mov rcx, r14
    rcx = v5341;

    // 0x14157dd3b: shr rcx, 0x3c
    rcx = t49;

    // 0x14157dd3f: mov rbx, r14
    rbx = v5341;

    // 0x14157dd42: shr rbx, 0x20
    rbx = t50;

    // 0x14157dd46: shr rbx, cl
    rbx = t51;

    // 0x14157dd5a: mov r12, r13
    r12 = v5330;

    // 0x14157dd5d: xor r12, r15
    r12 = t52;

    // 0x14157dd60: imul r12, r15
    r12 = t53;

    // 0x14157dd64: mov rcx, r12
    rcx = v5392;

    // 0x14157dd67: shr rcx, 0x3c
    rcx = t54;

    // 0x14157dd6b: mov r8, r12
    r8 = v5392;

    // 0x14157dd6e: shr r8, 0x20
    r8 = t55;

    // 0x14157dd72: shr r8, cl
    r8 = t56;

    // 0x14157dd75: xor rbx, r14
    rbx = t57;

    // 0x14157dd78: imul rbx, r10
    rbx = t58;

    // 0x14157dd7c: xor r8, r12
    r8 = t59;

    // 0x14157dd7f: imul r8, r15
    r8 = t60;

    // 0x14157dd83: xor rbx, r8
    rbx = t61;

    // 0x14157dd90: xor r10, rbx
    r10 = t62;

    // 0x14157dd9d: mov r14, r13
    r14 = v5330;

    // 0x14157dda0: xor r14, rbx
    r14 = t63;

    // 0x14157dda3: imul r14, rbx
    r14 = t64;

    // 0x14157dda7: mov rcx, r14
    rcx = v5470;

    // 0x14157ddaa: shr rcx, 0x3c
    rcx = t65;

    // 0x14157ddae: mov r15, r14
    r15 = v5470;

    // 0x14157ddb1: shr r15, 0x20
    r15 = t66;

    // 0x14157ddb5: shr r15, cl
    r15 = t67;

    // 0x14157ddb8: xor r15, r14
    r15 = t68;

    // 0x14157ddbb: imul r15, rbx
    r15 = t69;

    // 0x14157ddbf: xor r15, r8
    r15 = t70;

    // 0x14157ddcc: xor rbx, r15
    rbx = t71;

    // 0x14157ddd9: mov r15, r13
    r15 = v5330;

    // 0x14157dddc: xor r15, r14
    r15 = t72;

    // 0x14157dddf: imul r15, r14
    r15 = t73;

    // 0x14157dde3: mov rcx, r15
    rcx = v5537;

    // 0x14157dde6: shr rcx, 0x3c
    rcx = t74;

    // 0x14157ddea: mov r12, r15
    r12 = v5537;

    // 0x14157dded: shr r12, 0x20
    r12 = t75;

    // 0x14157ddf1: shr r12, cl
    r12 = t76;

    // 0x14157ddf4: or rbx, r10
    rbx = t77;

    // 0x14157ddf7: xor r12, r15
    r12 = t78;

    // 0x14157ddfa: imul r12, r14
    r12 = t79;

    // 0x14157ddfe: xor r12, r8
    r12 = t80;

    // 0x14157de0b: xor rcx, r12
    rcx = t81;

    // 0x14157de0e: imul rdx, rax
    rdx = t82;

    // 0x14157de25: sub r10, rdx
    r10 = t83;

    // 0x14157de28: imul r10, rax
    r10 = v5626;

    // 0x14157de2c: or rcx, rbx
    rcx = t84;

    // 0x14157de34: sete al
    rax = t85;

    // 0x14157de37: and eax, r9d
    rax = t86;

    // 0x14157de3a: mov r9, rax
    r9 = v5650;

    // 0x14157de4b: mov rbx, r13
    rbx = v5330;

    // 0x14157de4e: xor rbx, rax
    rbx = t87;

    // 0x14157de51: imul rbx, rax
    rbx = t88;

    // 0x14157de55: mov rcx, rbx
    rcx = v5681;

    // 0x14157de58: shr rcx, 0x3c
    rcx = t89;

    // 0x14157de5c: mov r15, rbx
    r15 = v5681;

    // 0x14157de5f: shr r15, 0x20
    r15 = t90;

    // 0x14157de63: shr r15, cl
    r15 = t91;

    // 0x14157de66: xor r15, rbx
    r15 = t92;

    // 0x14157de69: imul r15, rax
    r15 = t93;

    // 0x14157de6d: xor r15, r8
    r15 = t94;

    // 0x14157de70: add r10, rdx
    r10 = t95;

    // 0x14157de73: sub r15, r10
    r15 = t96;

    // 0x14157de80: add r14, r15
    r14 = t97;

    // 0x14157de83: imul r14, r9
    r14 = t98;

    // 0x14157de91: mov r9, qword ptr [rbp - 0x10]
    r9 = v2844;

    // 0x14157de95: mov r8, r9
    r8 = v5760;

    // 0x14157de9f: mov rcx, r8
    rcx = v5771;

    // 0x14157dea6: mov rax, r8
    rax = v5771;

    // 0x14157deb0: add r14, r10
    r14 = t99;

    // 0x14157dec4: mov r8, r9
    r8 = v5760;

    // 0x14157dece: mov rcx, r8
    rcx = v5830;

    // 0x14157ded5: mov r10, r8
    r10 = v5830;

    // 0x14157df00: mov rbx, r9
    rbx = v5760;

    // 0x14157df0a: mov rcx, rbx
    rcx = v5897;

    // 0x14157df11: mov r8, rbx
    r8 = v5897;

    // 0x14157df2f: mov rbx, r9
    rbx = v5760;

    // 0x14157df39: mov rcx, rbx
    rcx = v5955;

    // 0x14157df40: mov r15, rbx
    r15 = v5955;

    // 0x14157df76: mov r10, rsi
    r10 = v4839;

    // 0x14157df8a: sub r15, r14
    r15 = t100;

    // 0x14157df97: imul r15, rsi
    r15 = v6051;

    // 0x14157dfa8: mov rsi, rcx
    rsi = v6087;

    // 0x14157dfbc: mov r8, r9
    r8 = v5760;

    // 0x14157dfc6: mov rcx, r8
    rcx = v6118;

    // 0x14157dfcd: mov rdi, r8
    rdi = v6118;

    // 0x14157dfe1: sub rdi, r14
    rdi = t101;

    // 0x14157dfe4: sub rdi, r15
    rdi = t102;

    // 0x14157dff1: add r11, rdi
    r11 = t103;

    // 0x14157dffe: mov rax, r13
    rax = v5330;

    // 0x14157e001: xor rax, rdi
    rax = t104;

    // 0x14157e004: imul rax, rdi
    rax = t105;

    // 0x14157e008: mov rcx, rax
    rcx = v6202;

    // 0x14157e00b: shr rcx, 0x3c
    rcx = t106;

    // 0x14157e00f: mov rdx, rax
    rdx = v6202;

    // 0x14157e012: shr rdx, 0x20
    rdx = t107;

    // 0x14157e016: shr rdx, cl
    rdx = t108;

    // 0x14157e019: xor rdx, rax
    rdx = t109;

    // 0x14157e026: mov r9, r13
    r9 = v5330;

    // 0x14157e029: xor r9, r8
    r9 = t110;

    // 0x14157e02c: imul r9, r8
    r9 = t111;

    // 0x14157e030: mov rcx, r9
    rcx = v6249;

    // 0x14157e033: shr rcx, 0x3c
    rcx = t112;

    // 0x14157e037: mov rax, r9
    rax = v6249;

    // 0x14157e03a: shr rax, 0x20
    rax = t113;

    // 0x14157e03e: shr rax, cl
    rax = t114;

    // 0x14157e041: imul rdx, rdi
    rdx = t115;

    // 0x14157e045: xor rax, r9
    rax = t116;

    // 0x14157e048: imul rax, r8
    rax = t117;

    // 0x14157e04c: xor rdx, rax
    rdx = t118;

    // 0x14157e059: mov r8, r13
    r8 = v5330;

    // 0x14157e05c: xor r8, rdi
    r8 = t119;

    // 0x14157e05f: imul r8, rdi
    r8 = t120;

    // 0x14157e063: mov rcx, r8
    rcx = v6311;

    // 0x14157e066: shr rcx, 0x3c
    rcx = t121;

    // 0x14157e06a: mov r9, r8
    r9 = v6311;

    // 0x14157e06d: shr r9, 0x20
    r9 = t122;

    // 0x14157e071: shr r9, cl
    r9 = t123;

    // 0x14157e07e: xor rcx, rdx
    rcx = t124;

    // 0x14157e081: xor r9, r8
    r9 = t125;

    // 0x14157e084: imul r9, rdi
    r9 = t126;

    // 0x14157e088: xor r9, rax
    r9 = t127;

    // 0x14157e095: xor rdx, r9
    rdx = t128;

    // 0x14157e098: or rdx, rcx
    rdx = t129;

    // 0x14157e0a5: mov r8, r13
    r8 = v5330;

    // 0x14157e0a8: xor r8, rdi
    r8 = t130;

    // 0x14157e0ab: imul r8, rdi
    r8 = t131;

    // 0x14157e0af: mov rcx, r8
    rcx = v6394;

    // 0x14157e0b2: shr rcx, 0x3c
    rcx = t132;

    // 0x14157e0b6: mov r9, r8
    r9 = v6394;

    // 0x14157e0b9: shr r9, 0x20
    r9 = t133;

    // 0x14157e0bd: shr r9, cl
    r9 = t134;

    // 0x14157e0c0: xor r9, r8
    r9 = t135;

    // 0x14157e0c3: imul r9, rdi
    r9 = t136;

    // 0x14157e0c7: xor r9, rax
    r9 = t137;

    // 0x14157e0d4: xor rcx, r9
    rcx = t138;

    // 0x14157e0d7: mov rdi, r11
    rdi = v6183;

    // 0x14157e0e2: mov r11, qword ptr [rbp - 0x28]
    r11 = v3871;

    // 0x14157e0ec: lea r8, [r15 + rdi]
    r8 = v6072;

    // 0x14157e0f0: add r8, r14
    r8 = t139;

    // 0x14157e0fd: sub r10, r8
    r10 = t140;

    // 0x14157e107: imul r10, rsi
    r10 = v6490;

    // 0x14157e10d: or rcx, rdx
    rcx = t141;

    // 0x14157e110: sete sil
    rsi = t142;

    // 0x14157e11e: mov r12, qword ptr [rbp - 0xc0]
    r12 = v4557;

    // 0x14157e129: add rcx, r13
    rcx = t143;

    // 0x14157e13d: xor r13, rbx
    r13 = t144;

    // 0x14157e140: imul r13, rbx
    r13 = t145;

    // 0x14157e144: mov rcx, r13
    rcx = v6567;

    // 0x14157e147: shr rcx, 0x3c
    rcx = t146;

    // 0x14157e14b: mov rdx, r13
    rdx = v6567;

    // 0x14157e14e: shr rdx, 0x20
    rdx = t147;

    // 0x14157e152: shr rdx, cl
    rdx = t148;

    // 0x14157e155: and esi, r11d
    rsi = t149;

    // 0x14157e158: xor rdx, r13
    rdx = t150;

    // 0x14157e15b: imul rdx, rbx
    rdx = t151;

    // 0x14157e15f: xor rdx, rax
    rdx = t152;

    // 0x14157e16c: mov rdi, qword ptr [rbp - 0xa8]
    rdi = v6059;

    // 0x14157e173: imul rax, rdi
    rax = v6622;

    // 0x14157e184: add rcx, rdx
    rcx = t153;

    // 0x14157e18b: sub rdx, r14
    rdx = t154;

    // 0x14157e18e: sub rdx, r15
    rdx = t155;

    // 0x14157e191: sub rdx, qword ptr [rbp - 0x20]
    rdx = v6667;

    // 0x14157e195: sub rdx, r10
    rdx = t156;

    // 0x14157e1a2: add rax, rdx
    rax = t157;

    // 0x14157e1a5: add r8, qword ptr [rbp - 0x80]
    r8 = t158;

    // 0x14157e1a9: add r8, r10
    r8 = t159;

    // 0x14157e1b6: add rdx, r8
    rdx = t160;

    // 0x14157e1b9: mov r8, rsi
    r8 = v6597;

    // 0x14157e1bc: imul rax, rsi
    rax = t161;

    // 0x14157e1c0: add rdx, rax
    rdx = t162;

    // 0x14157e1d1: mov rax, qword ptr [rbp - 0x98]
    rax = v4839;

    // 0x14157e1ec: mov r14, qword ptr [rbp - 0xb8]
    r14 = v2673;

    // 0x14157e1f6: mov rdx, qword ptr [rbp - 0x48]
    rdx = v2818;

    // 0x14157e1fa: mov rsi, qword ptr [rbp - 0x70]
    rsi = v2952;

    // 0x14157e1fe: sub rdx, rsi
    rdx = t163;

    // 0x14157e20b: mov rax, qword ptr [rbp - 8]
    rax = v3839;

    // 0x14157e20f: or rax, r15
    rax = v6812;

    // 0x14157e212: or rax, r8
    rax = v6727;

    // 0x14157e219: mov rbx, r8
    rbx = v6727;

    // 0x14157e21c: imul rdx, rax
    rdx = t164;

    // 0x14157e220: add rdx, rsi
    rdx = t165;

    // 0x14157e231: mov r8, qword ptr [rbp - 0xc8]
    r8 = v4685;

    // 0x14157e24a: or r15, qword ptr [rbp - 0x38]
    r15 = v4513;

    // 0x14157e24e: mov r10, qword ptr [rbp - 0x40]
    r10 = v2831;

    // 0x14157e252: add r10, rsi
    r10 = t166;

    // 0x14157e25c: mov r9, r15
    r9 = v6885;

    // 0x14157e25f: mov r13, qword ptr [rbp - 0xa0]
    r13 = v6087;

    // 0x14157e266: or r9, r13
    r9 = v6920;

    // 0x14157e269: mov rsi, r10
    rsi = v6894;

    // 0x14157e270: sub rcx, rsi
    rcx = v6910;

    // 0x14157e280: add rdx, rsi
    rdx = v6875;

    // 0x14157e283: sub r10, rsi
    r10 = v6894;

    // 0x14157e286: mov rax, qword ptr [rbp - 0x10]
    rax = v6498;

    // 0x14157e28a: imul r8, rax
    r8 = v6945;

    // 0x14157e291: sub r10, r8
    r10 = t167;

    // 0x14157e294: imul r10, rbx
    r10 = t168;

    // 0x14157e298: mov r8, rbx
    r8 = v6846;

    // 0x14157e29b: add r10, rdx
    r10 = t169;

    // 0x14157e2a2: mov r10, r14
    r10 = v6783;

    // 0x14157e2b3: mov rbx, qword ptr [rbp - 0x18]
    rbx = v5650;

    // 0x14157e2b7: or rbx, qword ptr [rbp - 0x58]
    rbx = t170;

    // 0x14157e2c5: mov r11, qword ptr [rbp - 0xb0]
    r11 = v5310;

    // 0x14157e2cc: imul rsi, r11
    rsi = t171;

    // 0x14157e2da: add rdx, rsi
    rdx = t172;

    // 0x14157e2dd: imul rdx, rbx
    rdx = t173;

    // 0x14157e2e5: sub rsi, rdx
    rsi = t174;

    // 0x14157e2f2: add rdx, rsi
    rdx = t175;

    // 0x14157e2f5: imul rdx, rdi
    rdx = v7076;

    // 0x14157e2fd: mov r14, rdi
    r14 = v6624;

    // 0x14157e300: sub rsi, rdx
    rsi = t176;

    // 0x14157e30d: add r12, rsi
    r12 = t177;

    // 0x14157e314: or r13, rax
    r13 = v6969;

    // 0x14157e317: or r15, r8
    r15 = v6995;

    // 0x14157e31a: or r15, r13
    r15 = t178;

    // 0x14157e31d: mov rax, qword ptr [rbp - 0x90]
    rax = v6539;

    // 0x14157e324: imul rax, r15
    rax = t179;

    // 0x14157e328: add rax, rcx
    rax = t180;

    // 0x14157e339: mov rax, qword ptr [rbp - 0x70]
    rax = v2952;

    // 0x14157e33d: imul rcx, rax
    rcx = t181;

    // 0x14157e341: mov rdi, qword ptr [rbp - 0x48]
    rdi = v2818;

    // 0x14157e345: sub rax, rdi
    rax = t182;

    // 0x14157e348: sub rcx, rdi
    rcx = t183;

    // 0x14157e34b: mov rdx, qword ptr [rbp - 0x50]
    rdx = v3086;

    // 0x14157e34f: sub rdx, qword ptr [rbp - 0x78]
    rdx = t184;

    // 0x14157e353: imul rdx, rbx
    rdx = t185;

    // 0x14157e35b: imul rbx, rax
    rbx = t186;

    // 0x14157e35f: lea rdx, [rbx + rdi]
    rdx = t187;

    // 0x14157e363: sub rcx, rbx
    rcx = t188;

    // 0x14157e366: sub rax, rbx
    rax = t189;

    // 0x14157e369: imul rcx, r14
    rcx = v7226;

    // 0x14157e36d: add rdx, rcx
    rdx = t190;

    // 0x14157e370: sub rax, rcx
    rax = t191;

    // 0x14157e37d: imul rdi, r11
    rdi = t192;

    // 0x14157e381: mov rcx, r11
    rcx = v7035;

    // 0x14157e384: or rcx, r14
    rcx = t193;

    // 0x14157e387: mov r11, r14
    r11 = v7099;

    // 0x14157e38a: or rcx, qword ptr [rbp - 0x58]
    rcx = t194;

    // 0x14157e38e: or rcx, r13
    rcx = t195;

    // 0x14157e398: or r13, r8
    r13 = t196;

    // 0x14157e39b: imul rax, r13
    rax = t197;

    // 0x14157e39f: add rax, rdx
    rax = t198;

    // 0x14157e3b3: mov rbx, qword ptr [rbp - 0xd0]
    rbx = v3527;

    // 0x14157e3d9: mov rdx, qword ptr [rbp - 0x18]
    rdx = v5650;

    // 0x14157e3dd: or rdx, r8
    rdx = t199;

    // 0x14157e3e0: or rdx, rcx
    rdx = t200;

    // 0x14157e3e3: imul rdx, rbx
    rdx = t201;

    // 0x14157e3f4: add rcx, rdx
    rcx = t202;

    // 0x14157e3fe: mov rcx, qword ptr [rbp - 0x100]
    rcx = v2967;

    // 0x14157e405: mov rdx, qword ptr [rbp - 0x20]
    rdx = v6765;

    // 0x14157e409: sub rcx, rdx
    rcx = t203;

    // 0x14157e416: add rax, rcx
    rax = t204;

    // 0x14157e426: imul rax, qword ptr [rbp - 8]
    rax = t205;

    // 0x14157e42b: add rcx, rax
    rcx = t206;

    // 0x14157e435: mov r8, r10
    r8 = v7016;

    // 0x14157e446: mov rax, qword ptr [rbp - 0x68]
    rax = v2980;

    // 0x14157e45c: mov rbx, r9
    rbx = v7474;

    // 0x14157e463: add rbx, rcx
    rbx = v7470;

    // 0x14157e475: add r14, rcx
    r14 = v7496;

    // 0x14157e480: add r14, r9
    r14 = v7510;

    // 0x14157e483: add rax, r9
    rax = v7510;

    // 0x14157e486: mov r9, qword ptr [rbp - 0x10]
    r9 = v6498;

    // 0x14157e48e: add rbx, r14
    rbx = v7536;

    // 0x14157e491: sub rax, r14
    rax = v7526;

    // 0x14157e494: mov r14, qword ptr [rbp - 0x88]
    r14 = v6995;

    // 0x14157e49f: add rax, rbx
    rax = v7540;

    // 0x14157e4b3: imul rax, r15
    rax = t207;

    // 0x14157e4c1: add rcx, rax
    rcx = t208;

    // 0x14157e4c4: imul rcx, qword ptr [rbp - 0xf8]
    rcx = t209;

    // 0x14157e4dd: mov rcx, qword ptr [rbp - 0x78]
    rcx = v3006;

    // 0x14157e4e1: imul rax, rcx
    rax = t210;

    // 0x14157e4e5: mov rdx, qword ptr [rbp - 0x50]
    rdx = v7205;

    // 0x14157e4e9: sub rax, rdx
    rax = t211;

    // 0x14157e4ec: imul rax, r11
    rax = v7622;

    // 0x14157e4f0: add rax, rdx
    rax = t212;

    // 0x14157e4f3: add rcx, rax
    rcx = t213;

    // 0x14157e4f6: neg rax
    rax = t214;

    // 0x14157e4f9: imul rax, r13
    rax = t215;

    // 0x14157e4fd: add rax, rcx
    rax = t216;

    // 0x14157e511: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v4621;

    // 0x14157e52a: add rcx, qword ptr [rbp - 0x108]
    rcx = v7691;

    // 0x14157e531: imul rcx, r15
    rcx = t217;

    // 0x14157e535: add rcx, rax
    rcx = t218;

    // 0x14157e549: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v4795;

    // 0x14157e562: add rcx, qword ptr [rbp - 0x110]
    rcx = v7736;

    // 0x14157e569: imul rcx, r15
    rcx = t219;

    // 0x14157e56d: add rcx, rax
    rcx = t220;

    // 0x14157e577: mov rcx, qword ptr [rbp - 0x118]
    rcx = v3073;

    // 0x14157e57e: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v4114;

    // 0x14157e585: sub rcx, rdx
    rcx = t221;

    // 0x14157e592: add rax, rcx
    rax = t222;

    // 0x14157e595: imul rax, qword ptr [rbp - 8]
    rax = t223;

    // 0x14157e5a7: add rcx, rax
    rcx = v7793;

    // 0x14157e5bb: imul rax, r11
    rax = v7826;

    // 0x14157e5d0: mov rax, qword ptr [rbp - 0x28]
    rax = v6640;

    // 0x14157e5d4: imul rax, r14
    rax = t224;

    // 0x14157e5d8: add rcx, rax
    rcx = t225;

    // 0x14157e5e2: sub rsi, r12
    rsi = v7101;

    // 0x14157e5ef: add rax, rsi
    rax = t226;

    // 0x14157e5f2: imul rax, r9
    rax = v7885;

    // 0x14157e5f6: sub rsi, rax
    rsi = t227;

    // 0x14157e603: add rcx, rsi
    rcx = t228;

    // 0x14157e606: imul rcx, r14
    rcx = t229;

    // 0x14157e60a: add rdi, qword ptr [rbp - 0x60]
    rdi = t230;

    // 0x14157e60e: add rdi, qword ptr [rbp - 0x40]
    rdi = t231;

    // 0x14157e612: add rdi, qword ptr [rbp - 0x38]
    rdi = t232;

    // 0x14157e616: add rdi, r12
    rdi = v7935;

    // 0x14157e619: add rdi, rax
    rdi = t233;

    // 0x14157e61c: add rdi, rcx
    rdi = t234;

    // 0x14157e629: add rax, rdi
    rax = t235;

    // 0x14157e62c: add rax, qword ptr [rbp - 0x30]
    rax = t236;

    // 0x14157e630: mov r12, r8
    r12 = v7462;

    // 0x14157e63a: pop rbp
    rbp = v2057;

    // 0x1403f6d54: mov rsp, r12
    rsp = v7985;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6852;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6997;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v7150;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v7315;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v7443;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7562;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v7597;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v7662;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = v7707;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = v7752;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7807;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1401c07e9: mov rdi, r9
    rdi = v8043;

    // 0x1401c07ec: mov rsi, r8
    rsi = v8019;

    // 0x1401c07f4: mov r15, rcx
    r15 = v8013;

    // 0x1401c07fe: mov rbx, qword ptr [rsp + 0x158]
    rbx = v3986;

    // 0x1401c0824: mov r8, rbx
    r8 = v8214;

    // 0x1401c082b: mov r13, r8
    r13 = v8224;

    // 0x1401c0832: mov rcx, r8
    rcx = v8224;

    // 0x1401c0843: xor r13, rbx
    r13 = 0x8681c1b2370bded3;

    // 0x1401c0861: imul r14, rax
    r14 = 0x0;

    // 0x1401c08b8: xor rbp, rax
    rbp = 0x6e0ef6515c7010d0;

    // 0x1401c08bb: mov r9, rcx
    r9 = v8306;

    // 0x1401c08c5: imul r12, r13
    r12 = 0xc7ac1462e6ef78ba;

    // 0x1401c08d3: mov r8, rbp
    r8 = v8341;

    // 0x14014ff78: mov rsi, r8
    rsi = v8378;

    // 0x14014ff7b: mov rax, rcx
    rax = v8357;

    // 0x14014ff88: mov r10, rsi
    r10 = v8448;

    // 0x14014ff8f: mov rbx, r10
    rbx = v8456;

    // 0x14014ff96: mov rcx, r10
    rcx = v8456;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v8324;

    // 0x14014ffaa: xor rbx, rsi
    rbx = 0x16e1723a0c476b42;

    // 0x14014ffb1: or rax, r9
    rax = v8350;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x140150006: mov rdx, rax
    rdx = v8512;

    // 0x140097d90: push rbx
    rsp = 0x7fff001fee70;

    // 0x140097d91: mov r9, rdx
    r9 = v8575;

    // 0x140097d94: mov rax, rcx
    rax = v8552;

    // 0x140097da1: mov r10, rcx
    r10 = v8552;

    // 0x140097da8: mov rsi, r10
    rsi = v8633;

    // 0x140097daf: mov rcx, r10
    rcx = v8633;

    // 0x140097db6: shr rsi, cl
    rsi = v8639;

    // 0x140097ddb: xor rcx, rax
    rcx = 0x1;

    // 0x140097df6: xor r11, rax
    r11 = 0x3;

    // 0x140097e11: xor rsi, rax
    rsi = 0x2;

    // 0x140097e14: mov r10, rcx
    r10 = v8688;

    // 0x140097e1c: mov rax, r10
    rax = v8725;

    // 0x140097e22: div r8
    rax = 0xffffffffffffffff;
    rdx = 0x0;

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
    *(uint128_t*)0x7fff001fee78 = 0x0;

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
    *(uint8_t*)0x7fff001fefb7 = t314;
    *(uint8_t*)0x7fff001fefb6 = t315;
    *(uint8_t*)0x7fff001fefb5 = t316;
    *(uint8_t*)0x7fff001fefb4 = t317;
    *(uint8_t*)0x7fff001fefb3 = t318;
    *(uint8_t*)0x7fff001fefb2 = t319;
    *(uint8_t*)0x7fff001fefb1 = t320;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14038d15a: movups xmmword ptr [rsp + 0x180], xmm1
    *(uint128_t*)0x7fff001fefb8 = 0x0;

    // 0x14038d162: movups xmmword ptr [rsp + 0x190], xmm13
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x1403b2552: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1417cd956: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1417cd964: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x1417cd979: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x14157d400: push rbp
    *(uint8_t*)0x7fff001fee37 = t293;
    *(uint8_t*)0x7fff001fee36 = t294;
    *(uint8_t*)0x7fff001fee35 = t295;
    *(uint8_t*)0x7fff001fee34 = t296;
    *(uint8_t*)0x7fff001fee33 = t297;
    *(uint8_t*)0x7fff001fee32 = t298;
    *(uint8_t*)0x7fff001fee31 = t299;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14157d40f: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = 0x57;
    *(uint8_t*)0x7fff001fedb6 = 0x57;
    *(uint8_t*)0x7fff001fedb5 = 0x89;
    *(uint8_t*)0x7fff001fedb4 = 0x1f;
    *(uint8_t*)0x7fff001fedb3 = 0xb9;
    *(uint8_t*)0x7fff001fedb2 = 0xc;
    *(uint8_t*)0x7fff001fedb1 = 0x69;
    *(uint64_t*)0x7fff001fedb0 = v2805;

    // 0x14157d418: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t321;
    *(uint8_t*)0x7fff001fedee = t322;
    *(uint8_t*)0x7fff001feded = t323;
    *(uint8_t*)0x7fff001fedec = t324;
    *(uint8_t*)0x7fff001fedeb = t325;
    *(uint8_t*)0x7fff001fedea = t326;
    *(uint8_t*)0x7fff001fede9 = t327;
    *(uint64_t*)0x7fff001fede8 = v2818;

    // 0x14157d421: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t328;
    *(uint8_t*)0x7fff001fedf6 = t329;
    *(uint8_t*)0x7fff001fedf5 = t330;
    *(uint8_t*)0x7fff001fedf4 = t331;
    *(uint8_t*)0x7fff001fedf3 = t332;
    *(uint8_t*)0x7fff001fedf2 = t333;
    *(uint8_t*)0x7fff001fedf1 = t334;
    *(uint64_t*)0x7fff001fedf0 = v2831;

    // 0x14157d42a: mov qword ptr [rbp - 0x10], r10
    *(uint64_t*)0x7fff001fee20 = v2844;

    // 0x14157d458: cmp rcx, rdx
    *(bytes<0>*)<sym> = 0xc6b00f8c7fd29bd0;

    // 0x14157d481: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = t335;
    *(uint8_t*)0x7fff001fee06 = t336;
    *(uint8_t*)0x7fff001fee05 = t337;
    *(uint8_t*)0x7fff001fee04 = t338;
    *(uint8_t*)0x7fff001fee03 = t339;
    *(uint8_t*)0x7fff001fee02 = t340;
    *(uint8_t*)0x7fff001fee01 = t341;
    *(uint64_t*)0x7fff001fee00 = v2919;

    // 0x14157d497: mov qword ptr [rbp - 0x70], r8
    *(uint8_t*)0x7fff001fedc7 = t342;
    *(uint8_t*)0x7fff001fedc6 = t343;
    *(uint8_t*)0x7fff001fedc5 = t344;
    *(uint8_t*)0x7fff001fedc4 = t345;
    *(uint8_t*)0x7fff001fedc3 = t346;
    *(uint8_t*)0x7fff001fedc2 = t347;
    *(uint8_t*)0x7fff001fedc1 = t348;
    *(uint64_t*)0x7fff001fedc0 = v2952;

    // 0x14157d4ab: mov qword ptr [rbp - 0x100], rdi
    *(uint8_t*)0x7fff001fed37 = t349;
    *(uint8_t*)0x7fff001fed36 = t350;
    *(uint8_t*)0x7fff001fed35 = t351;
    *(uint8_t*)0x7fff001fed34 = t352;
    *(uint8_t*)0x7fff001fed33 = t353;
    *(uint8_t*)0x7fff001fed32 = t354;
    *(uint8_t*)0x7fff001fed31 = t355;
    *(uint64_t*)0x7fff001fed30 = v2967;

    // 0x14157d4ba: mov qword ptr [rbp - 0x68], rdi
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v2980;

    // 0x14157d4c6: mov qword ptr [rbp - 0xf8], r13
    *(uint8_t*)0x7fff001fed3f = t356;
    *(uint8_t*)0x7fff001fed3e = t357;
    *(uint8_t*)0x7fff001fed3d = t358;
    *(uint8_t*)0x7fff001fed3c = t359;
    *(uint8_t*)0x7fff001fed3b = t360;
    *(uint8_t*)0x7fff001fed3a = t361;
    *(uint8_t*)0x7fff001fed39 = t362;
    *(uint64_t*)0x7fff001fed38 = v2993;

    // 0x14157d4d5: mov qword ptr [rbp - 0x78], r14
    *(uint8_t*)0x7fff001fedbf = t363;
    *(uint8_t*)0x7fff001fedbe = t364;
    *(uint8_t*)0x7fff001fedbd = t365;
    *(uint8_t*)0x7fff001fedbc = t366;
    *(uint8_t*)0x7fff001fedbb = t367;
    *(uint8_t*)0x7fff001fedba = t368;
    *(uint8_t*)0x7fff001fedb9 = t369;
    *(uint64_t*)0x7fff001fedb8 = v3006;

    // 0x14157d4e1: mov qword ptr [rbp - 0x108], rdi
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v3019;

    // 0x14157d4f0: mov qword ptr [rbp - 0x18], rdi
    *(uint8_t*)0x7fff001fee1f = t370;
    *(uint8_t*)0x7fff001fee1e = t371;
    *(uint8_t*)0x7fff001fee1d = t372;
    *(uint8_t*)0x7fff001fee1c = t373;
    *(uint8_t*)0x7fff001fee1b = t374;
    *(uint8_t*)0x7fff001fee1a = t375;
    *(uint8_t*)0x7fff001fee19 = t376;
    *(uint64_t*)0x7fff001fee18 = v3032;

    // 0x14157d4fc: mov qword ptr [rbp - 0x110], rdi
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v3045;

    // 0x14157d50b: mov qword ptr [rbp - 8], rdi
    *(uint8_t*)0x7fff001fee2f = t377;
    *(uint8_t*)0x7fff001fee2e = t378;
    *(uint8_t*)0x7fff001fee2d = t379;
    *(uint8_t*)0x7fff001fee2c = t380;
    *(uint8_t*)0x7fff001fee2b = t381;
    *(uint8_t*)0x7fff001fee2a = t382;
    *(uint8_t*)0x7fff001fee29 = t383;
    *(uint64_t*)0x7fff001fee28 = v3058;

    // 0x14157d51f: mov qword ptr [rbp - 0x118], rbx
    *(uint8_t*)0x7fff001fed1f = t384;
    *(uint8_t*)0x7fff001fed1e = t385;
    *(uint8_t*)0x7fff001fed1d = t386;
    *(uint8_t*)0x7fff001fed1c = t387;
    *(uint8_t*)0x7fff001fed1b = t388;
    *(uint8_t*)0x7fff001fed1a = t389;
    *(uint8_t*)0x7fff001fed19 = t390;
    *(uint64_t*)0x7fff001fed18 = v3073;

    // 0x14157d52e: mov qword ptr [rbp - 0x50], rbx
    *(uint64_t*)0x7fff001fede0 = v3086;

    // 0x14157d53c: mov qword ptr [rbx + r11], r14
    *(uint8_t*)0x7fff001fed17 = t363;
    *(uint8_t*)0x7fff001fed16 = t364;
    *(uint8_t*)0x7fff001fed15 = t365;
    *(uint8_t*)0x7fff001fed14 = t366;
    *(uint8_t*)0x7fff001fed13 = t367;
    *(uint8_t*)0x7fff001fed12 = t368;
    *(uint8_t*)0x7fff001fed11 = t369;
    *(uint64_t*)0x7fff001fed10 = v3006;

    // 0x14157d574: mov qword ptr [rbx + r11], rdx
    *(uint8_t*)0x7fff001fed17 = t335;
    *(uint8_t*)0x7fff001fed16 = t336;
    *(uint8_t*)0x7fff001fed15 = t337;
    *(uint8_t*)0x7fff001fed14 = t338;
    *(uint8_t*)0x7fff001fed13 = t339;
    *(uint8_t*)0x7fff001fed12 = t340;
    *(uint8_t*)0x7fff001fed11 = t341;
    *(uint64_t*)0x7fff001fed10 = v2919;

    // 0x14157d5ac: mov qword ptr [rbx + r11], r13
    *(uint8_t*)0x7fff001fed17 = t356;
    *(uint8_t*)0x7fff001fed16 = t357;
    *(uint8_t*)0x7fff001fed15 = t358;
    *(uint8_t*)0x7fff001fed14 = t359;
    *(uint8_t*)0x7fff001fed13 = t360;
    *(uint8_t*)0x7fff001fed12 = t361;
    *(uint8_t*)0x7fff001fed11 = t362;
    *(uint64_t*)0x7fff001fed10 = v2993;

    // 0x14157d5e4: mov qword ptr [rbx + r11], r10
    *(uint64_t*)0x7fff001fed10 = v2844;

    // 0x14157d61c: mov qword ptr [rbx + r11], r8
    *(uint8_t*)0x7fff001fed17 = t342;
    *(uint8_t*)0x7fff001fed16 = t343;
    *(uint8_t*)0x7fff001fed15 = t344;
    *(uint8_t*)0x7fff001fed14 = t345;
    *(uint8_t*)0x7fff001fed13 = t346;
    *(uint8_t*)0x7fff001fed12 = t347;
    *(uint8_t*)0x7fff001fed11 = t348;
    *(uint64_t*)0x7fff001fed10 = v2952;

    // 0x14157d654: mov qword ptr [rbx + r11], rdi
    *(uint8_t*)0x7fff001fed17 = t391;
    *(uint8_t*)0x7fff001fed16 = t392;
    *(uint8_t*)0x7fff001fed15 = t393;
    *(uint8_t*)0x7fff001fed14 = t394;
    *(uint8_t*)0x7fff001fed13 = t395;
    *(uint8_t*)0x7fff001fed12 = t396;
    *(uint8_t*)0x7fff001fed11 = t397;
    *(uint64_t*)0x7fff001fed10 = v3071;

    // 0x14157d690: mov qword ptr [r11 + r10], rdx
    *(uint8_t*)0x7fff001fed17 = t398;
    *(uint8_t*)0x7fff001fed16 = t399;
    *(uint8_t*)0x7fff001fed15 = t400;
    *(uint8_t*)0x7fff001fed14 = t401;
    *(uint8_t*)0x7fff001fed13 = t402;
    *(uint8_t*)0x7fff001fed12 = t403;
    *(uint8_t*)0x7fff001fed11 = t404;
    *(uint64_t*)0x7fff001fed10 = v3473;

    // 0x14157d6cf: mov qword ptr [r10 + r8], rax
    *(uint8_t*)0x7fff001fed17 = t405;
    *(uint8_t*)0x7fff001fed16 = t406;
    *(uint8_t*)0x7fff001fed15 = t407;
    *(uint8_t*)0x7fff001fed14 = t408;
    *(uint8_t*)0x7fff001fed13 = t409;
    *(uint8_t*)0x7fff001fed12 = t410;
    *(uint8_t*)0x7fff001fed11 = t411;
    *(uint64_t*)0x7fff001fed10 = v3539;

    // 0x14157d721: mov qword ptr [r10 + r8], r11
    *(uint64_t*)0x7fff001fed10 = v3610;

    // 0x14157d735: mov qword ptr [rbp - 0x60], r15
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x1;
    *(uint8_t*)0x7fff001fedd3 = 0x40;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x3d;
    *(uint64_t*)0x7fff001fedd0 = v2965;

    // 0x14157d764: mov qword ptr [rdi + r11], r8
    *(uint64_t*)0x7fff001fed10 = v3591;

    // 0x14157d7b6: mov qword ptr [r8 + rdi], r10
    *(uint8_t*)0x7fff001fed17 = 0xa;
    *(uint8_t*)0x7fff001fed16 = 0x5a;
    *(uint8_t*)0x7fff001fed15 = 0x2d;
    *(uint8_t*)0x7fff001fed14 = 0x96;
    *(uint8_t*)0x7fff001fed13 = 0x77;
    *(uint8_t*)0x7fff001fed12 = 0x99;
    *(uint8_t*)0x7fff001fed11 = 0x31;
    *(uint64_t*)0x7fff001fed10 = v3768;

    // 0x14157d7ea: cmp rcx, r10
    *(bytes<0>*)<sym> = 0x2163389889fc290d;

    // 0x14157d7f0: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v3839;

    // 0x14157d800: cmp rcx, r10
    *(bytes<0>*)<sym> = 0x2163389889fc290e;

    // 0x14157d87e: mov qword ptr [r8 + rdi], r10
    *(uint8_t*)0x7fff001ff03f = 0xc;
    *(uint8_t*)0x7fff001ff03e = 0x3c;
    *(uint8_t*)0x7fff001ff03d = 0xf7;
    *(uint8_t*)0x7fff001ff03c = 0xb1;
    *(uint8_t*)0x7fff001ff03b = 0x36;
    *(uint8_t*)0x7fff001ff03a = 0x9b;
    *(uint8_t*)0x7fff001ff039 = 0xd7;
    *(uint64_t*)0x7fff001ff038 = v3986;

    // 0x14157d8f3: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = 0x7a;
    *(uint8_t*)0x7fff001fed46 = 0xda;
    *(uint8_t*)0x7fff001fed45 = 0x70;
    *(uint8_t*)0x7fff001fed44 = 0xd3;
    *(uint8_t*)0x7fff001fed43 = 0x9;
    *(uint8_t*)0x7fff001fed42 = 0x85;
    *(uint8_t*)0x7fff001fed41 = 0x74;
    *(uint64_t*)0x7fff001fed40 = v4114;

    // 0x14157d928: mov qword ptr [r8 + rdi], r10
    *(uint8_t*)0x7fff001ff02f = 0x0;
    *(uint8_t*)0x7fff001ff02e = 0x0;
    *(uint8_t*)0x7fff001ff02d = 0x0;
    *(uint8_t*)0x7fff001ff02c = 0x0;
    *(uint8_t*)0x7fff001ff02b = 0x0;
    *(uint8_t*)0x7fff001ff02a = 0x0;
    *(uint8_t*)0x7fff001ff029 = 0x0;
    *(uint64_t*)0x7fff001ff028 = v4168;

    // 0x14157d97f: mov qword ptr [rbp - 0xe8], rdx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v4258;

    // 0x14157d98a: mov dword ptr [rdi + r10], edx
    *(uint8_t*)0x7fff001ff023 = 0x0;
    *(uint8_t*)0x7fff001ff022 = 0x0;
    *(uint8_t*)0x7fff001ff021 = 0x0;
    *(uint8_t*)0x7fff001ff020 = 0x0;
    *(uint32_t*)0x7fff001ff020 = 0x0;

    // 0x14157da1d: mov qword ptr [rdi + rdx], r8
    *(uint8_t*)0x7fff001ff037 = 0x0;
    *(uint8_t*)0x7fff001ff036 = 0x0;
    *(uint8_t*)0x7fff001ff035 = 0x0;
    *(uint8_t*)0x7fff001ff034 = 0x0;
    *(uint8_t*)0x7fff001ff033 = 0x0;
    *(uint8_t*)0x7fff001ff032 = 0x0;
    *(uint8_t*)0x7fff001ff031 = 0x0;
    *(uint64_t*)0x7fff001ff030 = v4427;

    // 0x14157da4d: cmp rcx, rdx
    *(bytes<0>*)<sym> = 0xbd6e153a64b0a0cc;

    // 0x14157da60: cmp rcx, rdx
    *(bytes<0>*)<sym> = 0xbd6e153a64b0a0cb;

    // 0x14157da66: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v4513;

    // 0x14157da88: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = 0xa;
    *(uint8_t*)0x7fff001fed76 = 0x5a;
    *(uint8_t*)0x7fff001fed75 = 0x2d;
    *(uint8_t*)0x7fff001fed74 = 0x96;
    *(uint8_t*)0x7fff001fed73 = 0x77;
    *(uint8_t*)0x7fff001fed72 = 0x99;
    *(uint8_t*)0x7fff001fed71 = 0x31;
    *(uint64_t*)0x7fff001fed70 = v4557;

    // 0x14157dac7: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = 0xa;
    *(uint8_t*)0x7fff001fed56 = 0x5a;
    *(uint8_t*)0x7fff001fed55 = 0x2d;
    *(uint8_t*)0x7fff001fed54 = 0x96;
    *(uint8_t*)0x7fff001fed53 = 0x77;
    *(uint8_t*)0x7fff001fed52 = 0x99;
    *(uint8_t*)0x7fff001fed51 = 0x31;
    *(uint64_t*)0x7fff001fed50 = v4621;

    // 0x14157db06: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = 0xa;
    *(uint8_t*)0x7fff001fed6e = 0x5a;
    *(uint8_t*)0x7fff001fed6d = 0x2d;
    *(uint8_t*)0x7fff001fed6c = 0x96;
    *(uint8_t*)0x7fff001fed6b = 0x77;
    *(uint8_t*)0x7fff001fed6a = 0x99;
    *(uint8_t*)0x7fff001fed69 = 0x31;
    *(uint64_t*)0x7fff001fed68 = v4685;

    // 0x14157db3a: mov qword ptr [rbp - 0xd0], r14
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x7f;
    *(uint8_t*)0x7fff001fed64 = 0xff;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x1f;
    *(uint8_t*)0x7fff001fed61 = 0xf0;
    *(uint64_t*)0x7fff001fed60 = v3527;

    // 0x14157db4b: mov qword ptr [rbp - 0x28], r11
    *(uint64_t*)0x7fff001fee08 = v3871;

    // 0x14157dbbb: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = 0xa;
    *(uint8_t*)0x7fff001fed5e = 0x5a;
    *(uint8_t*)0x7fff001fed5d = 0x2d;
    *(uint8_t*)0x7fff001fed5c = 0x96;
    *(uint8_t*)0x7fff001fed5b = 0x77;
    *(uint8_t*)0x7fff001fed5a = 0x99;
    *(uint8_t*)0x7fff001fed59 = 0x31;
    *(uint64_t*)0x7fff001fed58 = v4795;

    // 0x14157dbe3: mov qword ptr [rcx + rdx], r8
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x1c;
    *(uint8_t*)0x7fff001ff009 = 0x7;
    *(uint64_t*)0x7fff001ff008 = v4945;

    // 0x14157dd0c: cmp r15, rcx
    *(bytes<0>*)<sym> = t412;

    // 0x14157dd17: and eax, ebx
    *(bytes<0>*)<sym> = t413;

    // 0x14157dd19: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = t414;
    *(uint8_t*)0x7fff001fed86 = t415;
    *(uint8_t*)0x7fff001fed85 = t416;
    *(uint8_t*)0x7fff001fed84 = t417;
    *(uint8_t*)0x7fff001fed83 = t418;
    *(uint8_t*)0x7fff001fed82 = t419;
    *(uint8_t*)0x7fff001fed81 = t420;
    *(uint64_t*)0x7fff001fed80 = v5310;

    // 0x14157dd53: mov qword ptr [rbp - 0xb8], r12
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x7f;
    *(uint8_t*)0x7fff001fed7c = 0xff;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x1f;
    *(uint8_t*)0x7fff001fed79 = 0xee;
    *(uint64_t*)0x7fff001fed78 = v2673;

    // 0x14157de17: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v5606;

    // 0x14157de37: and eax, r9d
    *(bytes<0>*)<sym> = t421;

    // 0x14157de3d: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t422;
    *(uint8_t*)0x7fff001fee1e = t423;
    *(uint8_t*)0x7fff001fee1d = t424;
    *(uint8_t*)0x7fff001fee1c = t425;
    *(uint8_t*)0x7fff001fee1b = t426;
    *(uint8_t*)0x7fff001fee1a = t427;
    *(uint8_t*)0x7fff001fee19 = t428;
    *(uint64_t*)0x7fff001fee18 = v5650;

    // 0x14157df79: mov qword ptr [rbp - 0x98], rsi
    *(uint8_t*)0x7fff001fed9f = 0xee;
    *(uint8_t*)0x7fff001fed9e = 0x51;
    *(uint8_t*)0x7fff001fed9d = 0xc1;
    *(uint8_t*)0x7fff001fed9c = 0x22;
    *(uint8_t*)0x7fff001fed9b = 0x34;
    *(uint8_t*)0x7fff001fed9a = 0x4b;
    *(uint8_t*)0x7fff001fed99 = 0x16;
    *(uint64_t*)0x7fff001fed98 = v4839;

    // 0x14157df90: mov qword ptr [rbp - 0xa8], rsi
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v6059;

    // 0x14157dfab: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v6087;

    // 0x14157e0de: mov qword ptr [rbp - 0x20], rdi
    *(uint64_t*)0x7fff001fee10 = v6452;

    // 0x14157e103: mov qword ptr [rbp - 0x10], rsi
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6498;

    // 0x14157e12c: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = t429;
    *(uint8_t*)0x7fff001feda6 = t430;
    *(uint8_t*)0x7fff001feda5 = t431;
    *(uint8_t*)0x7fff001feda4 = t432;
    *(uint8_t*)0x7fff001feda3 = t433;
    *(uint8_t*)0x7fff001feda2 = t434;
    *(uint8_t*)0x7fff001feda1 = t435;
    *(uint64_t*)0x7fff001feda0 = v6539;

    // 0x14157e155: and esi, r11d
    *(bytes<0>*)<sym> = t436;

    // 0x14157e187: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t437;
    *(uint8_t*)0x7fff001fee0e = t438;
    *(uint8_t*)0x7fff001fee0d = t439;
    *(uint8_t*)0x7fff001fee0c = t440;
    *(uint8_t*)0x7fff001fee0b = t441;
    *(uint8_t*)0x7fff001fee0a = t442;
    *(uint8_t*)0x7fff001fee09 = t443;
    *(uint64_t*)0x7fff001fee08 = v6640;

    // 0x14157e1c3: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = t444;
    *(uint8_t*)0x7fff001fee06 = t445;
    *(uint8_t*)0x7fff001fee05 = t446;
    *(uint8_t*)0x7fff001fee04 = t447;
    *(uint8_t*)0x7fff001fee03 = t448;
    *(uint8_t*)0x7fff001fee02 = t449;
    *(uint8_t*)0x7fff001fee01 = t450;
    *(uint64_t*)0x7fff001fee00 = v6733;

    // 0x14157e1e8: mov qword ptr [rbp - 0x20], rsi
    *(uint8_t*)0x7fff001fee17 = 0x6;
    *(uint8_t*)0x7fff001fee16 = 0x13;
    *(uint8_t*)0x7fff001fee15 = 0x72;
    *(uint8_t*)0x7fff001fee14 = 0xe1;
    *(uint8_t*)0x7fff001fee13 = 0xd;
    *(uint8_t*)0x7fff001fee12 = 0x9d;
    *(uint8_t*)0x7fff001fee11 = 0x99;
    *(uint64_t*)0x7fff001fee10 = v6765;

    // 0x14157e1f3: mov qword ptr [r14], rdx
    *(uint8_t*)0x7fff001fee47 = t444;
    *(uint8_t*)0x7fff001fee46 = t445;
    *(uint8_t*)0x7fff001fee45 = t446;
    *(uint8_t*)0x7fff001fee44 = t447;
    *(uint8_t*)0x7fff001fee43 = t448;
    *(uint8_t*)0x7fff001fee42 = t449;
    *(uint8_t*)0x7fff001fee41 = t450;
    *(uint64_t*)0x7fff001fee40 = v6733;

    // 0x14157e215: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = t451;
    *(uint8_t*)0x7fff001fee2e = t452;
    *(uint8_t*)0x7fff001fee2d = t453;
    *(uint8_t*)0x7fff001fee2c = t454;
    *(uint8_t*)0x7fff001fee2b = t455;
    *(uint8_t*)0x7fff001fee2a = t456;
    *(uint8_t*)0x7fff001fee29 = t457;
    *(uint64_t*)0x7fff001fee28 = v6828;

    // 0x14157e223: mov qword ptr [r14 + 8], rdx
    *(uint8_t*)0x7fff001fee4f = t458;
    *(uint8_t*)0x7fff001fee4e = t459;
    *(uint8_t*)0x7fff001fee4d = t460;
    *(uint8_t*)0x7fff001fee4c = t461;
    *(uint8_t*)0x7fff001fee4b = t462;
    *(uint8_t*)0x7fff001fee4a = t463;
    *(uint8_t*)0x7fff001fee49 = t464;
    *(uint64_t*)0x7fff001fee48 = v6852;

    // 0x14157e29e: mov qword ptr [r14 + 0x30], r10
    *(uint8_t*)0x7fff001fee77 = t465;
    *(uint8_t*)0x7fff001fee76 = t466;
    *(uint8_t*)0x7fff001fee75 = t467;
    *(uint8_t*)0x7fff001fee74 = t468;
    *(uint8_t*)0x7fff001fee73 = t469;
    *(uint8_t*)0x7fff001fee72 = t470;
    *(uint8_t*)0x7fff001fee71 = t471;
    *(uint64_t*)0x7fff001fee70 = v6997;

    // 0x14157e2e1: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = t472;
    *(uint8_t*)0x7fff001fedf6 = t473;
    *(uint8_t*)0x7fff001fedf5 = t474;
    *(uint8_t*)0x7fff001fedf4 = t475;
    *(uint8_t*)0x7fff001fedf3 = t476;
    *(uint8_t*)0x7fff001fedf2 = t477;
    *(uint8_t*)0x7fff001fedf1 = t478;
    *(uint64_t*)0x7fff001fedf0 = v7051;

    // 0x14157e2f9: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = t479;
    *(uint8_t*)0x7fff001fedfe = t480;
    *(uint8_t*)0x7fff001fedfd = t481;
    *(uint8_t*)0x7fff001fedfc = t482;
    *(uint8_t*)0x7fff001fedfb = t483;
    *(uint8_t*)0x7fff001fedfa = t484;
    *(uint8_t*)0x7fff001fedf9 = t485;
    *(uint64_t*)0x7fff001fedf8 = v7084;

    // 0x14157e32b: mov qword ptr [r10 + 0x50], rax
    *(uint8_t*)0x7fff001fee97 = t486;
    *(uint8_t*)0x7fff001fee96 = t487;
    *(uint8_t*)0x7fff001fee95 = t488;
    *(uint8_t*)0x7fff001fee94 = t489;
    *(uint8_t*)0x7fff001fee93 = t490;
    *(uint8_t*)0x7fff001fee92 = t491;
    *(uint8_t*)0x7fff001fee91 = t492;
    *(uint64_t*)0x7fff001fee90 = v7150;

    // 0x14157e357: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = t493;
    *(uint8_t*)0x7fff001fede6 = t494;
    *(uint8_t*)0x7fff001fede5 = t495;
    *(uint8_t*)0x7fff001fede4 = t496;
    *(uint8_t*)0x7fff001fede3 = t497;
    *(uint8_t*)0x7fff001fede2 = t498;
    *(uint8_t*)0x7fff001fede1 = t499;
    *(uint64_t*)0x7fff001fede0 = v7205;

    // 0x14157e391: mov qword ptr [rbp - 0x88], r8
    *(uint8_t*)0x7fff001fedaf = t500;
    *(uint8_t*)0x7fff001fedae = t501;
    *(uint8_t*)0x7fff001fedad = t502;
    *(uint8_t*)0x7fff001fedac = t503;
    *(uint8_t*)0x7fff001fedab = t455;
    *(uint8_t*)0x7fff001fedaa = t456;
    *(uint8_t*)0x7fff001feda9 = t457;
    *(uint64_t*)0x7fff001feda8 = v6995;

    // 0x14157e3a2: mov qword ptr [r10 + 0x88], rax
    *(uint8_t*)0x7fff001feecf = t504;
    *(uint8_t*)0x7fff001feece = t505;
    *(uint8_t*)0x7fff001feecd = t506;
    *(uint8_t*)0x7fff001feecc = t507;
    *(uint8_t*)0x7fff001feecb = t508;
    *(uint8_t*)0x7fff001feeca = t509;
    *(uint8_t*)0x7fff001feec9 = t510;
    *(uint64_t*)0x7fff001feec8 = v7315;

    // 0x14157e3f7: mov qword ptr [r10 + 0xa8], rcx
    *(uint8_t*)0x7fff001feeef = t511;
    *(uint8_t*)0x7fff001feeee = t512;
    *(uint8_t*)0x7fff001feeed = t513;
    *(uint8_t*)0x7fff001feeec = t514;
    *(uint8_t*)0x7fff001feeeb = t515;
    *(uint8_t*)0x7fff001feeea = t516;
    *(uint8_t*)0x7fff001feee9 = t517;
    *(uint64_t*)0x7fff001feee8 = v7388;

    // 0x14157e42e: mov qword ptr [r10 + 0xe8], rcx
    *(uint8_t*)0x7fff001fef2f = t518;
    *(uint8_t*)0x7fff001fef2e = t519;
    *(uint8_t*)0x7fff001fef2d = t520;
    *(uint8_t*)0x7fff001fef2c = t521;
    *(uint8_t*)0x7fff001fef2b = t522;
    *(uint8_t*)0x7fff001fef2a = t523;
    *(uint8_t*)0x7fff001fef29 = t524;
    *(uint64_t*)0x7fff001fef28 = v7443;

    // 0x14157e4a2: mov qword ptr [r8 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v7562;

    // 0x14157e4cc: mov qword ptr [r8 + 0xf8], rcx
    *(uint8_t*)0x7fff001fef3f = t525;
    *(uint8_t*)0x7fff001fef3e = t526;
    *(uint8_t*)0x7fff001fef3d = t527;
    *(uint8_t*)0x7fff001fef3c = t528;
    *(uint8_t*)0x7fff001fef3b = t529;
    *(uint8_t*)0x7fff001fef3a = t530;
    *(uint8_t*)0x7fff001fef39 = t531;
    *(uint64_t*)0x7fff001fef38 = v7597;

    // 0x14157e500: mov qword ptr [r8 + 0x100], rax
    *(uint8_t*)0x7fff001fef47 = t532;
    *(uint8_t*)0x7fff001fef46 = t533;
    *(uint8_t*)0x7fff001fef45 = t534;
    *(uint8_t*)0x7fff001fef44 = t535;
    *(uint8_t*)0x7fff001fef43 = t536;
    *(uint8_t*)0x7fff001fef42 = t537;
    *(uint8_t*)0x7fff001fef41 = t538;
    *(uint64_t*)0x7fff001fef40 = v7662;

    // 0x14157e538: mov qword ptr [r8 + 0x108], rcx
    *(uint8_t*)0x7fff001fef4f = t539;
    *(uint8_t*)0x7fff001fef4e = t540;
    *(uint8_t*)0x7fff001fef4d = t541;
    *(uint8_t*)0x7fff001fef4c = t542;
    *(uint8_t*)0x7fff001fef4b = t543;
    *(uint8_t*)0x7fff001fef4a = t544;
    *(uint8_t*)0x7fff001fef49 = t545;
    *(uint64_t*)0x7fff001fef48 = v7707;

    // 0x14157e570: mov qword ptr [r8 + 0x128], rcx
    *(uint8_t*)0x7fff001fef6f = t546;
    *(uint8_t*)0x7fff001fef6e = t547;
    *(uint8_t*)0x7fff001fef6d = t548;
    *(uint8_t*)0x7fff001fef6c = t549;
    *(uint8_t*)0x7fff001fef6b = t550;
    *(uint8_t*)0x7fff001fef6a = t551;
    *(uint8_t*)0x7fff001fef69 = t552;
    *(uint64_t*)0x7fff001fef68 = v7752;

    // 0x14157e5aa: mov qword ptr [r8 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t553;
    *(uint8_t*)0x7fff001fefb6 = t554;
    *(uint8_t*)0x7fff001fefb5 = t555;
    *(uint8_t*)0x7fff001fefb4 = t556;
    *(uint8_t*)0x7fff001fefb3 = t557;
    *(uint8_t*)0x7fff001fefb2 = t558;
    *(uint8_t*)0x7fff001fefb1 = t559;
    *(uint64_t*)0x7fff001fefb0 = v7807;

    // 0x14157e5db: mov qword ptr [r8 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t560;
    *(uint8_t*)0x7fff001fefde = t561;
    *(uint8_t*)0x7fff001fefdd = t562;
    *(uint8_t*)0x7fff001fefdc = t563;
    *(uint8_t*)0x7fff001fefdb = t564;
    *(uint8_t*)0x7fff001fefda = t565;
    *(uint8_t*)0x7fff001fefd9 = t566;
    *(uint64_t*)0x7fff001fefd8 = v7856;

    // 0x1403f6d57: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3f;
    *(uint8_t*)0x7fff001fee39 = 0x6d;
    *(uint64_t*)0x7fff001fee38 = 0x1403f6d5c;

    // 0x1403f6d64: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3f;
    *(uint8_t*)0x7fff001feff9 = 0x6d;
    *(uint64_t*)0x7fff001feff8 = 0x1403f6d68;

    // 0x1401c07d6: push r15
    *(uint8_t*)0x7fff001feff7 = t567;
    *(uint8_t*)0x7fff001feff6 = t568;
    *(uint8_t*)0x7fff001feff5 = t569;
    *(uint8_t*)0x7fff001feff4 = t570;
    *(uint8_t*)0x7fff001feff3 = t571;
    *(uint8_t*)0x7fff001feff2 = t572;
    *(uint8_t*)0x7fff001feff1 = t573;
    *(uint64_t*)0x7fff001feff0 = v8049;

    // 0x1401c07d8: push r14
    *(uint8_t*)0x7fff001fefef = t574;
    *(uint8_t*)0x7fff001fefee = t575;
    *(uint8_t*)0x7fff001fefed = t576;
    *(uint8_t*)0x7fff001fefec = t577;
    *(uint8_t*)0x7fff001fefeb = t578;
    *(uint8_t*)0x7fff001fefea = t579;
    *(uint8_t*)0x7fff001fefe9 = t580;
    *(uint64_t*)0x7fff001fefe8 = v8025;

    // 0x1401c07da: push r13
    *(uint8_t*)0x7fff001fefe7 = t581;
    *(uint8_t*)0x7fff001fefe6 = t582;
    *(uint8_t*)0x7fff001fefe5 = t583;
    *(uint8_t*)0x7fff001fefe4 = t584;
    *(uint8_t*)0x7fff001fefe3 = t585;
    *(uint8_t*)0x7fff001fefe2 = t586;
    *(uint8_t*)0x7fff001fefe1 = t587;
    *(uint64_t*)0x7fff001fefe0 = v8047;

    // 0x1401c07dc: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v8023;

    // 0x1401c07de: push rsi
    *(uint8_t*)0x7fff001fefd7 = t588;
    *(uint8_t*)0x7fff001fefd6 = t589;
    *(uint8_t*)0x7fff001fefd5 = t590;
    *(uint8_t*)0x7fff001fefd4 = t591;
    *(uint8_t*)0x7fff001fefd3 = t592;
    *(uint8_t*)0x7fff001fefd2 = t593;
    *(uint8_t*)0x7fff001fefd1 = t594;
    *(uint64_t*)0x7fff001fefd0 = v8033;

    // 0x1401c07df: push rdi
    *(uint8_t*)0x7fff001fefcf = t595;
    *(uint8_t*)0x7fff001fefce = t596;
    *(uint8_t*)0x7fff001fefcd = t597;
    *(uint8_t*)0x7fff001fefcc = t598;
    *(uint8_t*)0x7fff001fefcb = t599;
    *(uint8_t*)0x7fff001fefca = t600;
    *(uint8_t*)0x7fff001fefc9 = t601;
    *(uint64_t*)0x7fff001fefc8 = v8065;

    // 0x1401c07e0: push rbp
    *(uint8_t*)0x7fff001fefc7 = t602;
    *(uint8_t*)0x7fff001fefc6 = t603;
    *(uint8_t*)0x7fff001fefc5 = t604;
    *(uint8_t*)0x7fff001fefc4 = t605;
    *(uint8_t*)0x7fff001fefc3 = t606;
    *(uint8_t*)0x7fff001fefc2 = t607;
    *(uint8_t*)0x7fff001fefc1 = t608;
    *(uint64_t*)0x7fff001fefc0 = v8055;

    // 0x1401c07e1: push rbx
    *(uint8_t*)0x7fff001fefbf = t609;
    *(uint8_t*)0x7fff001fefbe = t610;
    *(uint8_t*)0x7fff001fefbd = t611;
    *(uint8_t*)0x7fff001fefbc = t612;
    *(uint8_t*)0x7fff001fefbb = t613;
    *(uint8_t*)0x7fff001fefba = t614;
    *(uint8_t*)0x7fff001fefb9 = t615;
    *(uint64_t*)0x7fff001fefb8 = v8063;

    // 0x1401c07ef: mov qword ptr [rsp + 0x30], rdx
    *(uint8_t*)0x7fff001fef17 = t616;
    *(uint8_t*)0x7fff001fef16 = t617;
    *(uint8_t*)0x7fff001fef15 = t618;
    *(uint8_t*)0x7fff001fef14 = t619;
    *(uint8_t*)0x7fff001fef13 = t620;
    *(uint8_t*)0x7fff001fef12 = t621;
    *(uint8_t*)0x7fff001fef11 = t622;
    *(uint64_t*)0x7fff001fef10 = v8069;

    // 0x1401c08d6: call rax
    *(uint8_t*)0x7fff001feedf = 0x0;
    *(uint8_t*)0x7fff001feede = 0x0;
    *(uint8_t*)0x7fff001feedd = 0x0;
    *(uint8_t*)0x7fff001feedc = 0x1;
    *(uint8_t*)0x7fff001feedb = 0x40;
    *(uint8_t*)0x7fff001feeda = 0x1c;
    *(uint8_t*)0x7fff001feed9 = 0x8;
    *(uint64_t*)0x7fff001feed8 = 0x1401c08d8;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feed7 = 0x0;
    *(uint8_t*)0x7fff001feed6 = 0x0;
    *(uint8_t*)0x7fff001feed5 = 0x0;
    *(uint8_t*)0x7fff001feed4 = 0x0;
    *(uint8_t*)0x7fff001feed3 = 0x0;
    *(uint8_t*)0x7fff001feed2 = 0x0;
    *(uint8_t*)0x7fff001feed1 = 0x0;
    *(uint64_t*)0x7fff001feed0 = v8286;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001feecf = t623;
    *(uint8_t*)0x7fff001feece = t624;
    *(uint8_t*)0x7fff001feecd = t625;
    *(uint8_t*)0x7fff001feecc = t626;
    *(uint8_t*)0x7fff001feecb = t627;
    *(uint8_t*)0x7fff001feeca = t628;
    *(uint8_t*)0x7fff001feec9 = t629;
    *(uint64_t*)0x7fff001feec8 = v8197;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001feec7 = t630;
    *(uint8_t*)0x7fff001feec6 = t631;
    *(uint8_t*)0x7fff001feec5 = t632;
    *(uint8_t*)0x7fff001feec4 = t633;
    *(uint8_t*)0x7fff001feec3 = t634;
    *(uint8_t*)0x7fff001feec2 = t635;
    *(uint8_t*)0x7fff001feec1 = t636;
    *(uint64_t*)0x7fff001feec0 = v8195;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001feebf = 0xc;
    *(uint8_t*)0x7fff001feebe = 0x3c;
    *(uint8_t*)0x7fff001feebd = 0xf7;
    *(uint8_t*)0x7fff001feebc = 0xb1;
    *(uint8_t*)0x7fff001feebb = 0x36;
    *(uint8_t*)0x7fff001feeba = 0x9b;
    *(uint8_t*)0x7fff001feeb9 = 0xd7;
    *(uint64_t*)0x7fff001feeb8 = v8214;

    // 0x140150009: call r9
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x0;
    *(uint8_t*)0x7fff001fee8c = 0x1;
    *(uint8_t*)0x7fff001fee8b = 0x40;
    *(uint8_t*)0x7fff001fee8a = 0x15;
    *(uint8_t*)0x7fff001fee89 = 0x0;
    *(uint64_t*)0x7fff001fee88 = 0x14015000c;

    // 0x140097d8e: push rsi
    *(uint8_t*)0x7fff001fee87 = 0x6e;
    *(uint8_t*)0x7fff001fee86 = 0xe;
    *(uint8_t*)0x7fff001fee85 = 0xf6;
    *(uint8_t*)0x7fff001fee84 = 0x51;
    *(uint8_t*)0x7fff001fee83 = 0x5c;
    *(uint8_t*)0x7fff001fee82 = 0x70;
    *(uint8_t*)0x7fff001fee81 = 0x10;
    *(uint64_t*)0x7fff001fee80 = v8448;

    // 0x140097d8f: push rdi
    *(uint8_t*)0x7fff001fee7f = 0x0;
    *(uint8_t*)0x7fff001fee7e = 0x0;
    *(uint8_t*)0x7fff001fee7d = 0x0;
    *(uint8_t*)0x7fff001fee7c = 0x0;
    *(uint8_t*)0x7fff001fee7b = 0x0;
    *(uint8_t*)0x7fff001fee7a = 0x0;
    *(uint8_t*)0x7fff001fee79 = 0x0;
    *(uint64_t*)0x7fff001fee78 = v8485;

    // 0x140097d90: push rbx
    *(uint8_t*)0x7fff001fee77 = 0x16;
    *(uint8_t*)0x7fff001fee76 = 0xe1;
    *(uint8_t*)0x7fff001fee75 = 0x72;
    *(uint8_t*)0x7fff001fee74 = 0x3a;
    *(uint8_t*)0x7fff001fee73 = 0xc;
    *(uint8_t*)0x7fff001fee72 = 0x47;
    *(uint8_t*)0x7fff001fee71 = 0x6b;
    *(uint64_t*)0x7fff001fee70 = v8498;

    // 0x140097e17: test r11, rcx
    *(bytes<0>*)<sym> = 0x1;
```
