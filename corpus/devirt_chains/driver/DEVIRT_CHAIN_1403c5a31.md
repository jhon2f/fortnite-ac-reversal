# Devirtualized pseudocode — chain driver_1403c5a31

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403c5a31` |
| seed | `0xfb12d08834722aa7` |
| insns_emulated | `4000` |
| expected_insns | `848` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x8f704458a60ceb80` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1710 |
| raw mem_writes | 6120 |
| stmts after lifting | 3736 |
| constant-only writes before fold | 2253 |
| constant-only writes after fold  | 2253 |
| byte-stores coalesced | 199 |
| stmts killed by DCE | 1544 |
| CSE duplicate RHS avoided | 48 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.36 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0xdc3596107e73cb60
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefb8
   rip = 0x8f704458a60ceb82
```

## CSE common sub-expressions

```
    t1 = (v5077 ^ v5073)
    t2 = (v5079 * v5073)
    t3 = (v5090 >> 0x3c)
    t4 = (v5099 >> 0x20)
    t5 = (v5101 >> (zext<64>(extract<7:0>(v5092)) & 0x3f))
    t6 = (v5108 ^ v5086)
    t7 = (v5160 * v5073)
    t8 = (v5173 ^ v5171)
    t9 = (v5175 * v5171)
   t10 = (v5186 >> 0x3c)
   t11 = (v5195 >> 0x20)
   t12 = (v5197 >> (zext<64>(extract<7:0>(v5188)) & 0x3f))
   t13 = (v5204 ^ v5182)
   t14 = (v5211 * v5171)
   t15 = (v5167 ^ v5218)
   t16 = (v5231 ^ v5229)
   t17 = (v5233 * v5229)
   t18 = (v5244 >> 0x3c)
   t19 = (v5253 >> 0x20)
   t20 = (v5255 >> (zext<64>(extract<7:0>(v5246)) & 0x3f))
   t21 = (v5269 ^ v5222)
   t22 = (v5262 ^ v5240)
   t23 = (v5278 * v5229)
   t24 = (v5285 ^ v5218)
   t25 = (v5296 ^ v5289)
   t26 = (v5298 | v5271)
   t27 = concat(0xe3a9c5, ((v5338 == 1) ? 0x1 : 0x0))
   t28 = (v5344 ^ v5342)
   t29 = (v5346 * v5342)
   t30 = (v5357 >> 0x3c)
   t31 = (v5366 >> 0x20)
   t32 = (v5368 >> (zext<64>(extract<7:0>(v5359)) & 0x3f))
   t33 = (v5375 ^ v5353)
   t34 = (v5399 * v5342)
   t35 = (v5406 ^ v5218)
   t36 = concat(0x0, ((v5434 == 1) ? 0x1 : 0x0))
   t37 = (v5462 ^ v5460)
   t38 = (v5464 * v5460)
   t39 = (v5475 >> 0x3c)
   t40 = (v5484 >> 0x20)
   t41 = (v5486 >> (zext<64>(extract<7:0>(v5477)) & 0x3f))
   t42 = (v5493 ^ v5471)
   t43 = (v5500 * v5460)
   t44 = (v5507 ^ v5218)
   t45 = (v5522 + v5511)
   t46 = (v5511 - v4614)
   t47 = (v5581 + v5573)
   t48 = (v5879 - v5877)
   t49 = (v5794 - v5895)
   t50 = (v5911 - v5877)
   t51 = (v6022 - v6015)
   t52 = (v6024 + v6032)
   t53 = (v6015 + v6042)
   t54 = (v6048 - v6055)
   t55 = (v6071 + v6063)
   t56 = (v6034 - v6085)
   t57 = -(v6055)
   t58 = (v6136 + v6032)
   t59 = (v6562 - v6555)
   t60 = (v6572 + v6564)
   t61 = (v6602 + v6596)
   t62 = (v6762 + v6754)
   t63 = (v7182 * v7180)
   t64 = (v7197 + v6610)
   t65 = (v7965 * v7184)
   t66 = (v7978 ^ v7976)
   t67 = (v7982 * v7976)
   t68 = (v7993 >> 0x3c)
   t69 = (v8002 >> 0x20)
   t70 = (v8004 >> (zext<64>(extract<7:0>(v7995)) & 0x3f))
   t71 = (v8011 ^ v7989)
   t72 = (v8029 ^ v8025)
   t73 = (v8031 * v8025)
   t74 = (v8042 >> 0x3c)
   t75 = (v8051 >> 0x20)
   t76 = (v8053 >> (zext<64>(extract<7:0>(v8044)) & 0x3f))
   t77 = (v8018 * v7976)
   t78 = (v8060 ^ v8038)
   t79 = (v8071 * v8025)
   t80 = (v8067 ^ v8078)
   t81 = (v8091 ^ v8089)
   t82 = (v8104 * v8089)
   t83 = (v8115 >> 0x3c)
   t84 = (v8124 >> 0x20)
   t85 = (v8126 >> (zext<64>(extract<7:0>(v8117)) & 0x3f))
   t86 = (v8140 ^ v8082)
   t87 = (v8133 ^ v8111)
   t88 = (v8160 * v8089)
   t89 = (v8167 ^ v8078)
   t90 = (v8178 ^ v8171)
   t91 = (v8027 ^ v8200)
   t92 = (v8202 * v8200)
   t93 = (v8213 >> 0x3c)
   t94 = (v8222 >> 0x20)
   t95 = (v8224 >> (zext<64>(extract<7:0>(v8215)) & 0x3f))
   t96 = (v8231 ^ v8209)
   t97 = (v8238 * v8200)
   t98 = (v8245 ^ v8078)
   t99 = (v8256 ^ v8249)
  t100 = (v8392 | v8142)
  t101 = (v8394 | v8265)
  t102 = concat(0x0, ((v8406 == 1) ? 0x1 : 0x0))
  t103 = (v9194 ^ v9192)
  t104 = (v9196 * v9192)
  t105 = (v9207 >> 0x3c)
  t106 = (v9216 >> 0x20)
  t107 = (v9218 >> (zext<64>(extract<7:0>(v9209)) & 0x3f))
  t108 = (v9225 ^ v9203)
  t109 = (v9232 * v9192)
  t110 = (v9239 ^ v8078)
  t111 = (v9297 + v9289)
  t112 = (v10318 * v7392)
  t113 = (v10325 - v10340)
  t114 = (v10364 - v10356)
  t115 = (v10382 - v10356)
  t116 = (v10561 + v8027)
  t117 = (v10608 * v10610)
  t118 = (v10616 * v10610)
  t119 = (v10612 + v10622)
  t120 = (v10618 + v10622)
  t121 = (v10743 * v10739)
  t122 = (v10787 - v10777)
  t123 = (v10904 * v10785)
  t124 = (v10940 - v10938)
  t125 = concat(extract<63:8>(v10938), 0x1)
  t126 = (v11056 - v11038)
  t127 = (v11177 | v8180)
  t128 = (v11179 | v8142)
  t129 = concat(extract<63:8>(v11284), ((v11191 == 0) ? 0x1 : 0x0))
  t130 = concat(extract<63:8>(v11284), (((v11191 == 0) ? 0x1 : 0x0) | 0x1))
  t131 = concat(0x0, (0x3 & (((v11191 == 0) ? 0x1 : 0x0) | 0x1)))
  t132 = zext<?>(v11349)
  t133 = (v11352 * v11359)
  t134 = (v11367 * v11361)
  t135 = (v11369 + v10325)
  t136 = (v11359 * v11365)
  t137 = (v11381 + v8753)
  t138 = (v11361 * v11393)
  t139 = (v11395 + v11385)
  t140 = (v11452 * v11432)
  t141 = (v11478 - v11432)
  t142 = (v11548 & v11535)
  t143 = (v11038 >> 0x24)
  t144 = zext<?>(v11590)
  t145 = (v11591 << 0x24)
  t146 = (v11550 + v11608)
  t147 = (v11616 + v11599)
  t148 = (v11632 * v7056)
  t149 = (v11643 * v11645)
  t150 = (v11647 + v11608)
  t151 = (v11639 + v11608)
  t152 = (v11608 + v11645)
  t153 = (v11800 - v11798)
  t154 = (v11810 + v11802)
  t155 = (v12314 * v12312)
  t156 = (v12320 >> 0x20)
  t157 = (v12329 >> 0x3c)
  t158 = (v12322 >> (zext<64>(extract<7:0>(v12331)) & 0x3f))
  t159 = (v12338 ^ v12316)
  t160 = (v12345 * v12312)
  t161 = (v12352 ^ v12310)
  t162 = (v12363 * v12356)
  t163 = (v12369 ^ v12310)
  t164 = (v12371 ^ v12365)
  t165 = (v12385 * v12356)
  t166 = (v12391 ^ v12387)
  t167 = (v12400 * v12356)
  t168 = (v12406 - v12402)
  t169 = extract<63:56>(v2048)
  t170 = extract<55:48>(v2048)
  t171 = extract<47:40>(v2048)
  t172 = extract<39:32>(v2048)
  t173 = extract<31:24>(v2048)
  t174 = extract<23:16>(v2048)
  t175 = extract<15:8>(v2048)
  t176 = extract<63:56>(v2050)
  t177 = extract<55:48>(v2050)
  t178 = extract<47:40>(v2050)
  t179 = extract<39:32>(v2050)
  t180 = extract<31:24>(v2050)
  t181 = extract<23:16>(v2050)
  t182 = extract<15:8>(v2050)
  t183 = extract<63:56>(v2054)
  t184 = extract<55:48>(v2054)
  t185 = extract<47:40>(v2054)
  t186 = extract<39:32>(v2054)
  t187 = extract<31:24>(v2054)
  t188 = extract<23:16>(v2054)
  t189 = extract<15:8>(v2054)
  t190 = extract<63:56>(v2058)
  t191 = extract<55:48>(v2058)
  t192 = extract<47:40>(v2058)
  t193 = extract<39:32>(v2058)
  t194 = extract<31:24>(v2058)
  t195 = extract<23:16>(v2058)
  t196 = extract<15:8>(v2058)
  t197 = extract<63:56>(v2056)
  t198 = extract<55:48>(v2056)
  t199 = extract<47:40>(v2056)
  t200 = extract<39:32>(v2056)
  t201 = extract<31:24>(v2056)
  t202 = extract<23:16>(v2056)
  t203 = extract<15:8>(v2056)
  t204 = extract<63:56>(v2051)
  t205 = extract<55:48>(v2051)
  t206 = extract<47:40>(v2051)
  t207 = extract<39:32>(v2051)
  t208 = extract<31:24>(v2051)
  t209 = extract<23:16>(v2051)
  t210 = extract<15:8>(v2051)
  t211 = extract<63:56>(v2053)
  t212 = extract<55:48>(v2053)
  t213 = extract<47:40>(v2053)
  t214 = extract<39:32>(v2053)
  t215 = extract<31:24>(v2053)
  t216 = extract<23:16>(v2053)
  t217 = extract<15:8>(v2053)
  t218 = extract<63:56>(v2055)
  t219 = extract<55:48>(v2055)
  t220 = extract<47:40>(v2055)
  t221 = extract<39:32>(v2055)
  t222 = extract<31:24>(v2055)
  t223 = extract<23:16>(v2055)
  t224 = extract<15:8>(v2055)
  t225 = extract<63:56>(v2057)
  t226 = extract<55:48>(v2057)
  t227 = extract<47:40>(v2057)
  t228 = extract<39:32>(v2057)
  t229 = extract<31:24>(v2057)
  t230 = extract<23:16>(v2057)
  t231 = extract<15:8>(v2057)
  t232 = extract<63:56>(v2403)
  t233 = extract<55:48>(v2403)
  t234 = extract<47:40>(v2403)
  t235 = extract<39:32>(v2403)
  t236 = extract<31:24>(v2403)
  t237 = extract<23:16>(v2403)
  t238 = extract<15:8>(v2403)
  t239 = extract<63:56>(v2059)
  t240 = extract<55:48>(v2059)
  t241 = extract<47:40>(v2059)
  t242 = extract<39:32>(v2059)
  t243 = extract<31:24>(v2059)
  t244 = extract<23:16>(v2059)
  t245 = extract<15:8>(v2059)
  t246 = extract<63:56>(v2049)
  t247 = extract<55:48>(v2049)
  t248 = extract<47:40>(v2049)
  t249 = extract<39:32>(v2049)
  t250 = extract<31:24>(v2049)
  t251 = extract<23:16>(v2049)
  t252 = extract<15:8>(v2049)
  t253 = extract<63:56>(v2805)
  t254 = extract<55:48>(v2805)
  t255 = extract<47:40>(v2805)
  t256 = extract<39:32>(v2805)
  t257 = extract<31:24>(v2805)
  t258 = extract<23:16>(v2805)
  t259 = extract<15:8>(v2805)
  t260 = extract<63:56>(v2818)
  t261 = extract<55:48>(v2818)
  t262 = extract<47:40>(v2818)
  t263 = extract<39:32>(v2818)
  t264 = extract<31:24>(v2818)
  t265 = extract<23:16>(v2818)
  t266 = extract<15:8>(v2818)
  t267 = extract<63:56>(v2962)
  t268 = extract<55:48>(v2962)
  t269 = extract<47:40>(v2962)
  t270 = extract<39:32>(v2962)
  t271 = extract<31:24>(v2962)
  t272 = extract<23:16>(v2962)
  t273 = extract<15:8>(v2962)
  t274 = extract<63:56>(v3015)
  t275 = extract<55:48>(v3015)
  t276 = extract<47:40>(v3015)
  t277 = extract<39:32>(v3015)
  t278 = extract<31:24>(v3015)
  t279 = extract<23:16>(v3015)
  t280 = extract<15:8>(v3015)
  t281 = extract<63:56>(v3028)
  t282 = extract<55:48>(v3028)
  t283 = extract<47:40>(v3028)
  t284 = extract<39:32>(v3028)
  t285 = extract<31:24>(v3028)
  t286 = extract<23:16>(v3028)
  t287 = extract<15:8>(v3028)
  t288 = (v5419 - v5426)
  t289 = extract<63:56>(v5530)
  t290 = extract<55:48>(v5530)
  t291 = extract<47:40>(v5530)
  t292 = extract<39:32>(v5530)
  t293 = extract<31:24>(v5530)
  t294 = extract<23:16>(v5530)
  t295 = extract<15:8>(v5530)
  t296 = extract<63:56>(v5973)
  t297 = extract<55:48>(v5973)
  t298 = extract<47:40>(v5973)
  t299 = extract<39:32>(v5973)
  t300 = extract<31:24>(v5973)
  t301 = extract<23:16>(v5973)
  t302 = extract<15:8>(v5973)
  t303 = extract<63:56>(v5992)
  t304 = extract<55:48>(v5992)
  t305 = extract<47:40>(v5992)
  t306 = extract<39:32>(v5992)
  t307 = extract<31:24>(v5992)
  t308 = extract<23:16>(v5992)
  t309 = extract<15:8>(v5992)
  t310 = extract<63:56>(v6093)
  t311 = extract<55:48>(v6093)
  t312 = extract<47:40>(v6093)
  t313 = extract<39:32>(v6093)
  t314 = extract<31:24>(v6093)
  t315 = extract<23:16>(v6093)
  t316 = extract<15:8>(v6093)
  t317 = extract<63:56>(v6519)
  t318 = extract<55:48>(v6519)
  t319 = extract<47:40>(v6519)
  t320 = extract<39:32>(v6519)
  t321 = extract<31:24>(v6519)
  t322 = extract<23:16>(v6519)
  t323 = extract<15:8>(v6519)
  t324 = extract<63:56>(v6610)
  t325 = extract<55:48>(v6610)
  t326 = extract<47:40>(v6610)
  t327 = extract<39:32>(v6610)
  t328 = extract<31:24>(v6610)
  t329 = extract<23:16>(v6610)
  t330 = extract<15:8>(v6610)
  t331 = extract<63:56>(v6772)
  t332 = extract<55:48>(v6772)
  t333 = extract<47:40>(v6772)
  t334 = extract<39:32>(v6772)
  t335 = extract<31:24>(v6772)
  t336 = extract<23:16>(v6772)
  t337 = extract<15:8>(v6772)
  t338 = extract<63:56>(v6926)
  t339 = extract<55:48>(v6926)
  t340 = extract<47:40>(v6926)
  t341 = extract<39:32>(v6926)
  t342 = extract<31:24>(v6926)
  t343 = extract<23:16>(v6926)
  t344 = extract<15:8>(v6926)
  t345 = extract<63:56>(v7029)
  t346 = extract<55:48>(v7029)
  t347 = extract<47:40>(v7029)
  t348 = extract<39:32>(v7029)
  t349 = extract<31:24>(v7029)
  t350 = extract<23:16>(v7029)
  t351 = extract<15:8>(v7029)
  t352 = extract<63:56>(v7056)
  t353 = extract<55:48>(v7056)
  t354 = extract<47:40>(v7056)
  t355 = extract<39:32>(v7056)
  t356 = extract<31:24>(v7056)
  t357 = extract<23:16>(v7056)
  t358 = extract<15:8>(v7056)
  t359 = extract<63:56>(v7201)
  t360 = extract<55:48>(v7201)
  t361 = extract<47:40>(v7201)
  t362 = extract<39:32>(v7201)
  t363 = extract<31:24>(v7201)
  t364 = extract<23:16>(v7201)
  t365 = extract<15:8>(v7201)
  t366 = extract<63:56>(v7286)
  t367 = extract<55:48>(v7286)
  t368 = extract<47:40>(v7286)
  t369 = extract<39:32>(v7286)
  t370 = extract<31:24>(v7286)
  t371 = extract<23:16>(v7286)
  t372 = extract<15:8>(v7286)
  t373 = extract<63:56>(v7312)
  t374 = extract<55:48>(v7312)
  t375 = extract<47:40>(v7312)
  t376 = extract<39:32>(v7312)
  t377 = extract<31:24>(v7312)
  t378 = extract<23:16>(v7312)
  t379 = extract<15:8>(v7312)
  t380 = extract<63:56>(v7340)
  t381 = extract<55:48>(v7340)
  t382 = extract<47:40>(v7340)
  t383 = extract<39:32>(v7340)
  t384 = extract<31:24>(v7340)
  t385 = extract<23:16>(v7340)
  t386 = extract<15:8>(v7340)
  t387 = extract<63:56>(v7353)
  t388 = extract<55:48>(v7353)
  t389 = extract<47:40>(v7353)
  t390 = extract<39:32>(v7353)
  t391 = extract<31:24>(v7353)
  t392 = extract<23:16>(v7353)
  t393 = extract<15:8>(v7353)
  t394 = extract<63:56>(v7366)
  t395 = extract<55:48>(v7366)
  t396 = extract<47:40>(v7366)
  t397 = extract<39:32>(v7366)
  t398 = extract<31:24>(v7366)
  t399 = extract<23:16>(v7366)
  t400 = extract<15:8>(v7366)
  t401 = extract<63:56>(v7392)
  t402 = extract<55:48>(v7392)
  t403 = extract<47:40>(v7392)
  t404 = extract<39:32>(v7392)
  t405 = extract<31:24>(v7392)
  t406 = extract<23:16>(v7392)
  t407 = extract<15:8>(v7392)
  t408 = extract<63:56>(v7405)
  t409 = extract<55:48>(v7405)
  t410 = extract<47:40>(v7405)
  t411 = extract<39:32>(v7405)
  t412 = extract<31:24>(v7405)
  t413 = extract<23:16>(v7405)
  t414 = extract<15:8>(v7405)
  t415 = extract<63:56>(v7418)
  t416 = extract<55:48>(v7418)
  t417 = extract<47:40>(v7418)
  t418 = extract<39:32>(v7418)
  t419 = extract<31:24>(v7418)
  t420 = extract<23:16>(v7418)
  t421 = extract<15:8>(v7418)
  t422 = extract<63:56>(v8027)
  t423 = extract<55:48>(v8027)
  t424 = extract<47:40>(v8027)
  t425 = extract<39:32>(v8027)
  t426 = extract<31:24>(v8027)
  t427 = extract<23:16>(v8027)
  t428 = extract<15:8>(v8027)
  t429 = extract<63:56>(v8142)
  t430 = extract<55:48>(v8142)
  t431 = extract<47:40>(v8142)
  t432 = extract<39:32>(v8142)
  t433 = extract<31:24>(v8142)
  t434 = extract<23:16>(v8142)
  t435 = extract<15:8>(v8142)
  t436 = extract<63:56>(v8180)
  t437 = extract<55:48>(v8180)
  t438 = extract<47:40>(v8180)
  t439 = extract<39:32>(v8180)
  t440 = extract<31:24>(v8180)
  t441 = extract<23:16>(v8180)
  t442 = extract<15:8>(v8180)
  t443 = extract<63:56>(v8258)
  t444 = extract<55:48>(v8258)
  t445 = extract<47:40>(v8258)
  t446 = extract<39:32>(v8258)
  t447 = extract<31:24>(v8258)
  t448 = extract<23:16>(v8258)
  t449 = extract<15:8>(v8258)
  t450 = extract<63:56>(v9243)
  t451 = extract<55:48>(v9243)
  t452 = extract<47:40>(v9243)
  t453 = extract<39:32>(v9243)
  t454 = extract<31:24>(v9243)
  t455 = extract<23:16>(v9243)
  t456 = extract<15:8>(v9243)
  t457 = extract<63:56>(v10325)
  t458 = extract<55:48>(v10325)
  t459 = extract<47:40>(v10325)
  t460 = extract<39:32>(v10325)
  t461 = extract<31:24>(v10325)
  t462 = extract<23:16>(v10325)
  t463 = extract<15:8>(v10325)
  t464 = extract<63:56>(v10481)
  t465 = extract<55:48>(v10481)
  t466 = extract<47:40>(v10481)
  t467 = extract<39:32>(v10481)
  t468 = extract<31:24>(v10481)
  t469 = extract<23:16>(v10481)
  t470 = extract<15:8>(v10481)
  t471 = extract<63:56>(v10801)
  t472 = extract<55:48>(v10801)
  t473 = extract<47:40>(v10801)
  t474 = extract<39:32>(v10801)
  t475 = extract<31:24>(v10801)
  t476 = extract<23:16>(v10801)
  t477 = extract<15:8>(v10801)
  t478 = extract<63:56>(v10954)
  t479 = extract<55:48>(v10954)
  t480 = extract<47:40>(v10954)
  t481 = extract<39:32>(v10954)
  t482 = extract<31:24>(v10954)
  t483 = extract<23:16>(v10954)
  t484 = extract<15:8>(v10954)
  t485 = extract<63:56>(v11212)
  t486 = extract<55:48>(v11212)
  t487 = extract<47:40>(v11212)
  t488 = extract<39:32>(v11212)
  t489 = extract<31:24>(v11212)
  t490 = extract<23:16>(v11212)
  t491 = extract<15:8>(v11212)
  t492 = extract<63:56>(v10565)
  t493 = extract<55:48>(v10565)
  t494 = extract<47:40>(v10565)
  t495 = extract<39:32>(v10565)
  t496 = extract<31:24>(v10565)
  t497 = extract<23:16>(v10565)
  t498 = extract<15:8>(v10565)
  t499 = extract<63:56>(v11260)
  t500 = extract<55:48>(v11260)
  t501 = extract<47:40>(v11260)
  t502 = extract<39:32>(v11260)
  t503 = extract<31:24>(v11260)
  t504 = extract<23:16>(v11260)
  t505 = extract<15:8>(v11260)
  t506 = extract<63:56>(v11284)
  t507 = extract<55:48>(v11284)
  t508 = extract<47:40>(v11284)
  t509 = extract<39:32>(v11284)
  t510 = extract<31:24>(v11284)
  t511 = extract<23:16>(v11284)
  t512 = extract<15:8>(v11284)
  t513 = extract<63:56>(v11032)
  t514 = extract<55:48>(v11032)
  t515 = extract<47:40>(v11032)
  t516 = extract<39:32>(v11032)
  t517 = extract<31:24>(v11032)
  t518 = extract<23:16>(v11032)
  t519 = extract<15:8>(v11032)
  t520 = extract<63:56>(v11086)
  t521 = extract<55:48>(v11086)
  t522 = extract<47:40>(v11086)
  t523 = extract<39:32>(v11086)
  t524 = extract<31:24>(v11086)
  t525 = extract<23:16>(v11086)
  t526 = extract<15:8>(v11086)
  t527 = (0x3 & (((v11191 == 0) ? 0x1 : 0x0) | 0x1))
  t528 = zext<?>(v11348)
  t529 = extract<63:56>(v11411)
  t530 = extract<55:48>(v11411)
  t531 = extract<47:40>(v11411)
  t532 = extract<39:32>(v11411)
  t533 = extract<31:24>(v11411)
  t534 = extract<23:16>(v11411)
  t535 = extract<15:8>(v11411)
  t536 = extract<63:56>(v11516)
  t537 = extract<55:48>(v11516)
  t538 = extract<47:40>(v11516)
  t539 = extract<39:32>(v11516)
  t540 = extract<31:24>(v11516)
  t541 = extract<23:16>(v11516)
  t542 = extract<15:8>(v11516)
  t543 = (extract<31:0>(v11568) + zext<?>(v11584))
  t544 = extract<63:56>(v12206)
  t545 = extract<55:48>(v12206)
  t546 = extract<47:40>(v12206)
  t547 = extract<39:32>(v12206)
  t548 = extract<31:24>(v12206)
  t549 = extract<23:16>(v12206)
  t550 = extract<15:8>(v12206)
  t551 = extract<63:56>(v12238)
  t552 = extract<55:48>(v12238)
  t553 = extract<47:40>(v12238)
  t554 = extract<39:32>(v12238)
  t555 = extract<31:24>(v12238)
  t556 = extract<23:16>(v12238)
  t557 = extract<15:8>(v12238)
  t558 = extract<63:56>(v12236)
  t559 = extract<55:48>(v12236)
  t560 = extract<47:40>(v12236)
  t561 = extract<39:32>(v12236)
  t562 = extract<31:24>(v12236)
  t563 = extract<23:16>(v12236)
  t564 = extract<15:8>(v12236)
  t565 = extract<7:0>(v12402)
  t566 = (0x2 * extract<7:0>(v12402))
  t567 = (0x3 * extract<7:0>(v12402))
  t568 = (0x4 * extract<7:0>(v12402))
  t569 = (0x5 * extract<7:0>(v12402))
  t570 = (0x6 * extract<7:0>(v12402))
  t571 = (0x7 * extract<7:0>(v12402))
  t572 = (0x8 * extract<7:0>(v12402))
  t573 = (0x9 * extract<7:0>(v12402))
  t574 = (0xa * extract<7:0>(v12402))
  t575 = (0xb * extract<7:0>(v12402))
  t576 = (0xc * extract<7:0>(v12402))
  t577 = (0xd * extract<7:0>(v12402))
  t578 = (0xe * extract<7:0>(v12402))
  t579 = (0xf * extract<7:0>(v12402))
  t580 = (0x10 * extract<7:0>(v12402))
  t581 = (0x11 * extract<7:0>(v12402))
  t582 = (0x12 * extract<7:0>(v12402))
  t583 = (0x13 * extract<7:0>(v12402))
  t584 = (0x14 * extract<7:0>(v12402))
  t585 = (0x15 * extract<7:0>(v12402))
  t586 = (0x16 * extract<7:0>(v12402))
  t587 = (0x17 * extract<7:0>(v12402))
  t588 = (0x18 * extract<7:0>(v12402))
  t589 = (0x19 * extract<7:0>(v12402))
  t590 = (0x1a * extract<7:0>(v12402))
  t591 = (0x1b * extract<7:0>(v12402))
  t592 = (0x1c * extract<7:0>(v12402))
  t593 = (0x1d * extract<7:0>(v12402))
  t594 = (0x1e * extract<7:0>(v12402))
  t595 = (0x1f * extract<7:0>(v12402))
  t596 = (0x20 * extract<7:0>(v12402))
  t597 = (0x21 * extract<7:0>(v12402))
  t598 = (0x22 * extract<7:0>(v12402))
  t599 = (0x23 * extract<7:0>(v12402))
  t600 = (0x24 * extract<7:0>(v12402))
  t601 = (0x25 * extract<7:0>(v12402))
  t602 = (0x26 * extract<7:0>(v12402))
  t603 = (0x27 * extract<7:0>(v12402))
  t604 = (0x28 * extract<7:0>(v12402))
  t605 = (0x29 * extract<7:0>(v12402))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1411287cd: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140ea1a83: mov rbp, rsp
    rbp = v2770;

    // 0x140ea1a8d: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x140ea1a98: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x140ea1aa4: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x140ea1ab9: mov rdx, qword ptr [r12 + 0xc0]
    rdx = v2390;

    // 0x140ea1ac1: mov r9, qword ptr [r12 + 0x198]
    r9 = v2731;

    // 0x140ea1b03: mov r8, rsi
    r8 = v2904;

    // 0x140ea1b0d: mov rdi, rdx
    rdi = v2844;

    // 0x140ea1b1e: mov rdx, rax
    rdx = v2940;

    // 0x140ea1b31: mov rdx, qword ptr [r12 + 0x50]
    rdx = v2054;

    // 0x140ea1b3e: add rsi, rcx
    rsi = v2919;

    // 0x140ea1b41: mov r8, qword ptr [r12 + 0xa8]
    r8 = v2315;

    // 0x140ea1b4d: mov rdx, qword ptr [r12 + 0xf0]
    rdx = v2406;

    // 0x140ea1b64: mov rcx, qword ptr [r12 + 0x158]
    rcx = v2059;

    // 0x140ea1b73: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2049;

    // 0x140ea1b8d: mov rsi, rdx
    rsi = v3000;

    // 0x140ea1ba2: mov r13, rdx
    r13 = v3073;

    // 0x140ea1bba: mov rdx, rdi
    rdx = v2927;

    // 0x140ea1be7: mov rcx, r11
    rcx = v3147;

    // 0x140ea1bed: mov r8, rdx
    r8 = v3138;

    // 0x140ea1c0b: mov rdx, rsi
    rdx = v3054;

    // 0x140ea1c0e: xor rdx, rbx
    rdx = v3188;

    // 0x140ea1c15: mov rcx, rdx
    rcx = v3199;

    // 0x140ea1c1c: mov r10, rdx
    r10 = v3199;

    // 0x140ea1c3a: mov r12, rsi
    r12 = v3054;

    // 0x140ea1c3d: xor r12, r14
    r12 = v3235;

    // 0x140ea1c44: mov rcx, r12
    rcx = v3257;

    // 0x140ea1c4b: mov r9, r12
    r9 = v3257;

    // 0x140ea1c6d: mov r14, rsi
    r14 = v3054;

    // 0x140ea1c74: xor r14, rbx
    r14 = v3308;

    // 0x140ea1c7b: mov rcx, r14
    rcx = v3330;

    // 0x140ea1c82: mov r12, r14
    r12 = v3330;

    // 0x140ea1cb6: or r10, rcx
    r10 = v3361;

    // 0x140ea1cc6: mov r14, rsi
    r14 = v3054;

    // 0x140ea1cc9: xor r14, r10
    r14 = v3415;

    // 0x140ea1cd0: mov rcx, r14
    rcx = v3426;

    // 0x140ea1cd7: mov r12, r14
    r12 = v3426;

    // 0x140ea1d0d: imul r15, rax
    r15 = v3180;

    // 0x140ea1d1b: mov rcx, qword ptr [rbp - 0x48]
    rcx = v2846;

    // 0x140ea1d5d: mov r11, rsi
    r11 = v3483;

    // 0x140ea1d60: xor r11, rdi
    r11 = v3569;

    // 0x140ea1d67: mov rcx, r11
    rcx = v3580;

    // 0x140ea1d6e: mov rdx, r11
    rdx = v3580;

    // 0x140ea1d82: mov rax, rsi
    rax = v3483;

    // 0x140ea1d85: xor rax, rbx
    rax = v3609;

    // 0x140ea1d8c: mov rcx, rax
    rcx = v3620;

    // 0x140ea1d93: mov r12, rax
    r12 = v3620;

    // 0x140ea1dc9: mov r11, rsi
    r11 = v3483;

    // 0x140ea1dcc: xor r11, rdi
    r11 = v3687;

    // 0x140ea1dd3: mov rcx, r11
    rcx = v3709;

    // 0x140ea1dda: mov rbx, r11
    rbx = v3709;

    // 0x140ea1dff: mov r12, qword ptr [rbp - 0x30]
    r12 = v2904;

    // 0x140ea1e09: or rcx, rax
    rcx = v3680;

    // 0x140ea1e1a: xor rsi, rax
    rsi = v3798;

    // 0x140ea1e21: mov rcx, rsi
    rcx = v3807;

    // 0x140ea1e28: mov rbx, rsi
    rbx = v3807;

    // 0x140ea1e53: mov rcx, rax
    rcx = v3868;

    // 0x140ea1e5d: sub r13, r10
    r13 = v3888;

    // 0x140ea1e6d: imul r8, rcx
    r8 = v3561;

    // 0x140ea1e74: mov rcx, qword ptr [rbp - 8]
    rcx = v3138;

    // 0x140ea1e7f: add rcx, r10
    rcx = v3936;

    // 0x140ea1e82: mov rsi, qword ptr [rbp - 0x50]
    rsi = v3073;

    // 0x140ea1e8a: add rcx, rax
    rcx = v3944;

    // 0x140ea1e9b: mov r10, qword ptr [rbp - 0x48]
    r10 = v2846;

    // 0x140ea1ec3: mov r14, r12
    r14 = v3776;

    // 0x140ea1ed6: sub rcx, rdx
    rcx = v4030;

    // 0x140ea1eed: add rax, rdx
    rax = v4056;

    // 0x140ea1f01: mov r12, rsi
    r12 = v3952;

    // 0x140ea1f04: add rcx, rdi
    rcx = v4074;

    // 0x140ea1f15: mov rdi, qword ptr [rbp - 0x78]
    rdi = v3054;

    // 0x140ea1f19: mov rdx, rdi
    rdx = v4109;

    // 0x140ea1f1c: xor rdx, rax
    rdx = v4107;

    // 0x140ea1f23: mov rcx, rdx
    rcx = v4120;

    // 0x140ea1f2a: mov rsi, rdx
    rsi = v4120;

    // 0x140ea1f41: mov r8, rdi
    r8 = v4109;

    // 0x140ea1f44: mov r15, rdi
    r15 = v4109;

    // 0x140ea1f47: xor r8, rdx
    r8 = v4156;

    // 0x140ea1f4e: mov rcx, r8
    rcx = v4169;

    // 0x140ea1f55: mov rdi, r8
    rdi = v4169;

    // 0x140ea1f66: mov r9, rsi
    r9 = v4202;

    // 0x140ea1f81: mov rsi, r15
    rsi = v4160;

    // 0x140ea1f84: xor rsi, rdx
    rsi = v4233;

    // 0x140ea1f8b: mov rcx, rsi
    rcx = v4244;

    // 0x140ea1f92: mov rax, rsi
    rax = v4244;

    // 0x140ea1fb0: mov rsi, r15
    rsi = v4160;

    // 0x140ea1fb3: xor rsi, rdx
    rsi = v4291;

    // 0x140ea1fba: mov rcx, rsi
    rcx = v4302;

    // 0x140ea1fc1: mov r8, rsi
    r8 = v4302;

    // 0x140ea1ffc: imul rdx, qword ptr [rbp - 0x88]
    rdx = v4369;

    // 0x140ea2017: mov r8, r15
    r8 = v4160;

    // 0x140ea201a: xor r8, rsi
    r8 = v4397;

    // 0x140ea2021: mov rcx, r8
    rcx = v4408;

    // 0x140ea2028: mov r9, r8
    r9 = v4408;

    // 0x140ea204f: mov r11, rsi
    r11 = v4472;

    // 0x140ea205c: mov r8, r15
    r8 = v4160;

    // 0x140ea205f: xor r8, rsi
    r8 = v4476;

    // 0x140ea2066: mov rcx, r8
    rcx = v4487;

    // 0x140ea206d: mov r9, r8
    r9 = v4487;

    // 0x140ea20a6: mov r8, r15
    r8 = v4160;

    // 0x140ea20a9: xor r8, rsi
    r8 = v4574;

    // 0x140ea20b0: mov rcx, r8
    rcx = v4585;

    // 0x140ea20b7: mov rdi, r8
    rdi = v4585;

    // 0x140ea20c1: add rax, rdx
    rax = v4377;

    // 0x140ea20d5: mov r8, r15
    r8 = v4160;

    // 0x140ea20d8: mov r9, r15
    r9 = v4160;

    // 0x140ea20db: xor r8, rsi
    r8 = v4633;

    // 0x140ea20e2: mov rcx, r8
    rcx = v4646;

    // 0x140ea20e9: mov rdx, r8
    rdx = v4646;

    // 0x140ea20fa: mov r15, r10
    r15 = v3979;

    // 0x140ea213e: mov rdi, r9
    rdi = v4637;

    // 0x140ea2141: mov r10, r9
    r10 = v4637;

    // 0x140ea2144: xor rdi, rsi
    rdi = v4758;

    // 0x140ea214b: mov rcx, rdi
    rcx = v4771;

    // 0x140ea2152: mov r9, rdi
    r9 = v4771;

    // 0x140ea2190: mov rdi, r10
    rdi = v4762;

    // 0x140ea2193: mov r11, r10
    r11 = v4762;

    // 0x140ea2196: xor rdi, rsi
    rdi = v4856;

    // 0x140ea219d: mov rcx, rdi
    rcx = v4869;

    // 0x140ea21a4: mov r8, rdi
    r8 = v4869;

    // 0x140ea21b5: mov rdi, r14
    rdi = v4019;

    // 0x140ea21df: mov r10, r9
    r10 = v4962;

    // 0x140ea21f0: mov r8, r11
    r8 = v4860;

    // 0x140ea21f3: xor r8, rdi
    r8 = v4968;

    // 0x140ea21fa: mov rcx, r8
    rcx = v4979;

    // 0x140ea2201: mov r9, r8
    r9 = v4979;

    // 0x140ea2223: mov rdx, r9
    rdx = v5037;

    // 0x140ea2229: sub rdx, r13
    rdx = v5057;

    // 0x140ea2236: mov r14, qword ptr [rbp - 0x20]
    r14 = v2962;

    // 0x140ea223a: mov r8, r14
    r8 = v5075;

    // 0x140ea223d: xor r8, rsi
    r8 = t1;

    // 0x140ea2240: imul r8, rsi
    r8 = t2;

    // 0x140ea2244: mov rcx, r8
    rcx = v5086;

    // 0x140ea2247: shr rcx, 0x3c
    rcx = t3;

    // 0x140ea224b: mov rdi, r8
    rdi = v5086;

    // 0x140ea224e: shr rdi, 0x20
    rdi = t4;

    // 0x140ea2252: shr rdi, cl
    rdi = t5;

    // 0x140ea226e: add rcx, rax
    rcx = v4614;

    // 0x140ea227e: xor rdi, r8
    rdi = t6;

    // 0x140ea2281: imul rdi, rsi
    rdi = t7;

    // 0x140ea228f: mov r8, r14
    r8 = v5075;

    // 0x140ea2292: xor r8, rsi
    r8 = t8;

    // 0x140ea2295: imul r8, rsi
    r8 = t9;

    // 0x140ea2299: mov rcx, r8
    rcx = v5182;

    // 0x140ea229c: shr rcx, 0x3c
    rcx = t10;

    // 0x140ea22a0: mov rdx, r8
    rdx = v5182;

    // 0x140ea22a3: shr rdx, 0x20
    rdx = t11;

    // 0x140ea22a7: shr rdx, cl
    rdx = t12;

    // 0x140ea22aa: xor rdx, r8
    rdx = t13;

    // 0x140ea22ad: imul rdx, rsi
    rdx = t14;

    // 0x140ea22b1: xor rdi, rdx
    rdi = t15;

    // 0x140ea22be: mov r8, r14
    r8 = v5075;

    // 0x140ea22c1: xor r8, rsi
    r8 = t16;

    // 0x140ea22c4: imul r8, rsi
    r8 = t17;

    // 0x140ea22c8: mov rcx, r8
    rcx = v5240;

    // 0x140ea22cb: shr rcx, 0x3c
    rcx = t18;

    // 0x140ea22cf: mov r11, r8
    r11 = v5240;

    // 0x140ea22d2: shr r11, 0x20
    r11 = t19;

    // 0x140ea22d6: shr r11, cl
    r11 = t20;

    // 0x140ea22e3: xor rcx, rdi
    rcx = t21;

    // 0x140ea22e6: xor r11, r8
    r11 = t22;

    // 0x140ea22e9: imul r11, rsi
    r11 = t23;

    // 0x140ea22ed: xor r11, rdx
    r11 = t24;

    // 0x140ea22fa: xor rsi, r11
    rsi = t25;

    // 0x140ea2300: mov r15, r12
    r15 = v4086;

    // 0x140ea2311: or rsi, rcx
    rsi = t26;

    // 0x140ea2314: sete bl
    rbx = t27;

    // 0x140ea2321: mov rdi, r14
    rdi = v5075;

    // 0x140ea2324: xor rdi, rsi
    rdi = t28;

    // 0x140ea2327: imul rdi, rsi
    rdi = t29;

    // 0x140ea232b: mov rcx, rdi
    rcx = v5353;

    // 0x140ea232e: shr rcx, 0x3c
    rcx = t30;

    // 0x140ea2332: mov r8, rdi
    r8 = v5353;

    // 0x140ea2335: shr r8, 0x20
    r8 = t31;

    // 0x140ea2339: shr r8, cl
    r8 = t32;

    // 0x140ea2346: mov r11, qword ptr [rbp - 8]
    r11 = v3958;

    // 0x140ea234a: mov r12, qword ptr [rbp - 0x58]
    r12 = v4088;

    // 0x140ea2352: xor r8, rdi
    r8 = t33;

    // 0x140ea2355: imul r8, rsi
    r8 = t34;

    // 0x140ea235c: mov r12, r15
    r12 = v5307;

    // 0x140ea235f: xor r8, rdx
    r8 = t35;

    // 0x140ea2374: sete sil
    rsi = t36;

    // 0x140ea238b: mov rdi, r14
    rdi = v5075;

    // 0x140ea238e: xor rdi, rsi
    rdi = t37;

    // 0x140ea2391: imul rdi, rsi
    rdi = t38;

    // 0x140ea2395: mov rcx, rdi
    rcx = v5471;

    // 0x140ea2398: shr rcx, 0x3c
    rcx = t39;

    // 0x140ea239c: mov r14, rdi
    r14 = v5471;

    // 0x140ea239f: shr r14, 0x20
    r14 = t40;

    // 0x140ea23a3: shr r14, cl
    r14 = t41;

    // 0x140ea23a6: xor r14, rdi
    r14 = t42;

    // 0x140ea23a9: imul r14, rsi
    r14 = t43;

    // 0x140ea23ad: xor r14, rdx
    r14 = t44;

    // 0x140ea23ba: mov r11, qword ptr [rbp - 0x90]
    r11 = v2792;

    // 0x140ea23c4: add rcx, r14
    rcx = t45;

    // 0x140ea23cb: sub r14, rax
    r14 = t46;

    // 0x140ea23ce: sub r14, r13
    r14 = v5549;

    // 0x140ea23d1: sub r14, r9
    r14 = v5557;

    // 0x140ea23d4: sub r14, r10
    r14 = v5565;

    // 0x140ea23e1: add rsi, r14
    rsi = t47;

    // 0x140ea23ee: mov r8, qword ptr [rbp - 0x40]
    r8 = v3483;

    // 0x140ea23f2: xor r8, rdi
    r8 = v5591;

    // 0x140ea23f9: mov rcx, r8
    rcx = v5602;

    // 0x140ea2400: mov rdx, r8
    rdx = v5602;

    // 0x140ea240a: mov rbx, qword ptr [rbp - 0x80]
    rbx = v3868;

    // 0x140ea2420: mov rcx, rdx
    rcx = v5662;

    // 0x140ea2426: sub rcx, r13
    rcx = v5671;

    // 0x140ea2429: sub rcx, r9
    rcx = v5679;

    // 0x140ea2431: sub rcx, r10
    rcx = v5687;

    // 0x140ea2434: sub rcx, rsi
    rcx = v5699;

    // 0x140ea2447: add rax, qword ptr [rbp - 0x60]
    rax = v5725;

    // 0x140ea244b: add rax, r10
    rax = v5733;

    // 0x140ea244e: add rax, rsi
    rax = v5741;

    // 0x140ea2462: add rcx, rdi
    rcx = v5759;

    // 0x140ea2469: mov r8, qword ptr [rbp - 0xa0]
    r8 = v2805;

    // 0x140ea2470: mov r10, qword ptr [rbp - 0x78]
    r10 = v3054;

    // 0x140ea2474: sub r8, r10
    r8 = v5790;

    // 0x140ea2477: mov r11, qword ptr [rbp - 0x38]
    r11 = v4690;

    // 0x140ea247b: mov r9, r11
    r9 = v5802;

    // 0x140ea247e: mov rbx, qword ptr [rbp - 0x10]
    rbx = v5316;

    // 0x140ea2482: or r9, rbx
    r9 = v5806;

    // 0x140ea2485: mov rsi, qword ptr [rbp - 0x88]
    rsi = v3489;

    // 0x140ea248c: or r9, rsi
    r9 = v5815;

    // 0x140ea248f: mov rcx, qword ptr [rbp - 0x68]
    rcx = v4516;

    // 0x140ea2493: or r9, rcx
    r9 = v5817;

    // 0x140ea24a0: imul rax, rsi
    rax = v5833;

    // 0x140ea24b9: or rcx, rsi
    rcx = v5815;

    // 0x140ea24bc: mov rsi, rcx
    rsi = v5864;

    // 0x140ea24bf: imul rsi, r8
    rsi = v5794;

    // 0x140ea24c3: lea rdi, [r10 + rsi]
    rdi = v5873;

    // 0x140ea24c7: mov r10, qword ptr [rbp - 0x98]
    r10 = v3015;

    // 0x140ea24ce: sub r10, rdi
    r10 = t48;

    // 0x140ea24d5: mov r12, r11
    r12 = v5802;

    // 0x140ea24d8: add rsi, r10
    rsi = v5873;

    // 0x140ea24db: sub r8, rsi
    r8 = t49;

    // 0x140ea24de: mov r11, qword ptr [rbp - 0x70]
    r11 = v2831;

    // 0x140ea24e2: sub r11, rdi
    r11 = t50;

    // 0x140ea24e5: sub r11, r10
    r11 = v5913;

    // 0x140ea24e8: add r10, rdi
    r10 = v5877;

    // 0x140ea24eb: mov rsi, r8
    rsi = v5903;

    // 0x140ea24ee: mov r15, qword ptr [rbp - 0x30]
    r15 = v5008;

    // 0x140ea24f6: sub r11, rsi
    r11 = v5921;

    // 0x140ea24f9: sub r8, rsi
    r8 = v5903;

    // 0x140ea24fc: add r10, rsi
    r10 = v5929;

    // 0x140ea2503: sub r8, r11
    r8 = v5953;

    // 0x140ea250d: add r10, r11
    r10 = v5961;

    // 0x140ea2521: mov r10, qword ptr [rbp - 0x48]
    r10 = v2846;

    // 0x140ea2528: mov r8, qword ptr [rbp - 0x18]
    r8 = v3028;

    // 0x140ea252c: sub r8, r14
    r8 = t51;

    // 0x140ea2539: add r8, rsi
    r8 = t52;

    // 0x140ea253c: imul rcx, r8
    rcx = v6034;

    // 0x140ea254d: add r14, rcx
    r14 = t53;

    // 0x140ea2550: sub rdi, r14
    rdi = t54;

    // 0x140ea255d: add r13, rdi
    r13 = t55;

    // 0x140ea2564: add rcx, r13
    rcx = v6042;

    // 0x140ea2567: sub r8, rcx
    r8 = t56;

    // 0x140ea256e: mov rcx, r8
    rcx = v6093;

    // 0x140ea2575: mov r11, qword ptr [rbp - 0x40]
    r11 = v3483;

    // 0x140ea2579: sub r11, r14
    r11 = t57;

    // 0x140ea257c: sub r11, r13
    r11 = v6120;

    // 0x140ea257f: sub r11, rcx
    r11 = v6128;

    // 0x140ea2589: add r11, rsi
    r11 = t58;

    // 0x140ea258c: mov rdi, qword ptr [rbp - 0x90]
    rdi = v2792;

    // 0x140ea259a: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v4202;

    // 0x140ea25b5: sub rdi, rbx
    rdi = v6186;

    // 0x140ea25c5: mov rdi, qword ptr [rbp - 8]
    rdi = v5442;

    // 0x140ea25d0: sub rdx, rbx
    rdx = v6232;

    // 0x140ea25d3: sub rdx, r12
    rdx = v6240;

    // 0x140ea25e3: mov r8, rsi
    r8 = v6258;

    // 0x140ea25e6: sub rax, qword ptr [rbp - 0x20]
    rax = v5835;

    // 0x140ea2600: sub rax, rdx
    rax = v6268;

    // 0x140ea2618: sub rax, rdx
    rax = v6301;

    // 0x140ea2628: mov rdx, qword ptr [rbp - 0x10]
    rdx = v5316;

    // 0x140ea2634: sub rax, rsi
    rax = v6334;

    // 0x140ea2644: mov rsi, rdi
    rsi = v6226;

    // 0x140ea264b: sub rax, r15
    rax = v6369;

    // 0x140ea265b: mov r10, r11
    r10 = v6155;

    // 0x140ea2662: mov rax, qword ptr [rbp - 0x18]
    rax = v6093;

    // 0x140ea2666: sub rax, rcx
    rax = v6417;

    // 0x140ea2669: sub rax, r10
    rax = v6419;

    // 0x140ea2674: mov rcx, rsi
    rcx = v6387;

    // 0x140ea2677: sub r11, r10
    r11 = v6155;

    // 0x140ea267a: sub r11, rax
    r11 = v6452;

    // 0x140ea267d: mov rsi, qword ptr [rbp - 0x80]
    rsi = v5633;

    // 0x140ea2695: or rsi, rcx
    rsi = v6450;

    // 0x140ea2698: mov rax, qword ptr [rbp - 0xa0]
    rax = v5973;

    // 0x140ea26a3: mov rcx, qword ptr [rbp - 0x98]
    rcx = v5992;

    // 0x140ea26aa: add rcx, rax
    rcx = v6517;

    // 0x140ea26ad: mov r8, qword ptr [rbp - 0xe0]
    r8 = v2673;

    // 0x140ea26b4: mov rax, qword ptr [rbp - 0x28]
    rax = v5771;

    // 0x140ea26cd: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v2818;

    // 0x140ea26d4: sub rcx, rax
    rcx = t59;

    // 0x140ea26e1: add rdx, rcx
    rdx = t60;

    // 0x140ea26e4: or r9, qword ptr [rbp - 0x30]
    r9 = v5826;

    // 0x140ea26e8: or r9, rsi
    r9 = v6582;

    // 0x140ea26eb: imul r9, rdx
    r9 = v6574;

    // 0x140ea26fc: add rcx, r9
    rcx = t61;

    // 0x140ea2703: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v2874;

    // 0x140ea270a: or rcx, qword ptr [rbp - 0x10]
    rcx = v6629;

    // 0x140ea2715: or rcx, qword ptr [rbp - 0xd0]
    rcx = v6638;

    // 0x140ea2723: or rcx, rsi
    rcx = v6652;

    // 0x140ea2730: imul rax, rcx
    rax = v6666;

    // 0x140ea2734: mov rdx, rcx
    rdx = v6659;

    // 0x140ea275a: imul rax, rdx
    rax = v6699;

    // 0x140ea277a: add r13, r14
    r13 = v6055;

    // 0x140ea277d: add r13, qword ptr [rbp - 0xb8]
    r13 = v6730;

    // 0x140ea2784: add r13, r10
    r13 = v6738;

    // 0x140ea2787: add r13, qword ptr [rbp - 0x18]
    r13 = v6746;

    // 0x140ea2795: add rax, r13
    rax = t62;

    // 0x140ea2798: add rax, r11
    rax = v6764;

    // 0x140ea27a2: mov rcx, qword ptr [rbp - 0x90]
    rcx = v2792;

    // 0x140ea27a9: mov rax, qword ptr [rbp - 0xa8]
    rax = v4202;

    // 0x140ea27b3: add rax, rbx
    rax = v6795;

    // 0x140ea27b6: add rax, r12
    rax = v6803;

    // 0x140ea27b9: mov rdx, rax
    rdx = v6811;

    // 0x140ea27c9: add rax, qword ptr [rbp - 0x50]
    rax = v6823;

    // 0x140ea27d4: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v5037;

    // 0x140ea27db: mov rdi, qword ptr [rbp - 0x40]
    rdi = v6165;

    // 0x140ea2804: add rcx, rax
    rcx = v6886;

    // 0x140ea281f: mov rax, qword ptr [rbp - 0x58]
    rax = v5530;

    // 0x140ea2834: imul rax, qword ptr [rbp - 0x88]
    rax = v6939;

    // 0x140ea2843: add rax, qword ptr [rbp - 0x20]
    rax = v6945;

    // 0x140ea2847: add rax, qword ptr [rbp - 0x38]
    rax = v6953;

    // 0x140ea284b: add rax, qword ptr [rbp - 0x70]
    rax = v6961;

    // 0x140ea284f: add rax, qword ptr [rbp - 0x68]
    rax = v6969;

    // 0x140ea2853: add rax, r15
    rax = v6977;

    // 0x140ea2856: add rax, qword ptr [rbp - 0x60]
    rax = v6985;

    // 0x140ea286b: mov r12, r8
    r12 = v6527;

    // 0x140ea2875: pop rbp
    rbp = v2057;

    // 0x1404d6ded: mov rbp, rsp
    rbp = v7034;

    // 0x1404d6df7: mov r9, qword ptr [r12 + 0x88]
    r9 = v2058;

    // 0x1404d6dff: mov r15, qword ptr [r12 + 0x198]
    r15 = v6831;

    // 0x1404d6e3a: mov rdi, rdx
    rdi = v7105;

    // 0x1404d6e3d: mov r14, qword ptr [r12 + 0xa8]
    r14 = v2315;

    // 0x1404d6e68: mov rsi, rax
    rsi = v7144;

    // 0x1404d6e6b: mov r13, rax
    r13 = v7144;

    // 0x1404d6e7e: imul rax, rdx
    rax = v7160;

    // 0x1404d6e8f: mov rcx, r9
    rcx = v7056;

    // 0x1404d6e92: mov rbx, r9
    rbx = v7056;

    // 0x1404d6e99: imul rcx, rdx
    rcx = t63;

    // 0x1404d6e9d: add rcx, qword ptr [r12 + 0x30]
    rcx = t64;

    // 0x1404d6ee2: mov rdx, qword ptr [r12]
    rdx = v6529;

    // 0x1404d6eed: mov rdx, qword ptr [r12 + 8]
    rdx = v6519;

    // 0x1404d6eff: mov rdx, qword ptr [r12 + 0x50]
    rdx = v2054;

    // 0x1404d6f0b: mov r9, qword ptr [r12 + 0xc0]
    r9 = v2390;

    // 0x1404d6f13: mov rdx, qword ptr [r12 + 0xf0]
    rdx = v6684;

    // 0x1404d6f22: mov rdx, qword ptr [r12 + 0xf8]
    rdx = v2053;

    // 0x1404d6f31: mov rdx, qword ptr [r12 + 0x100]
    rdx = v2055;

    // 0x1404d6f40: mov rdx, qword ptr [r12 + 0x120]
    rdx = v2057;

    // 0x1404d6f4f: mov rdx, qword ptr [r12 + 0x128]
    rdx = v6715;

    // 0x1404d6f5e: mov rdx, qword ptr [r12 + 0x150]
    rdx = v2403;

    // 0x1404d6f6d: mov rdx, qword ptr [r12 + 0x158]
    rdx = v2059;

    // 0x1404d6f7c: mov rdx, qword ptr [r12 + 0x170]
    rdx = v6772;

    // 0x1404d6f95: mov rax, qword ptr [rdx + rax]
    rax = v2844;

    // 0x1404d6fc2: add rax, rcx
    rax = v7222;

    // 0x1404d6ffa: sub rcx, rdx
    rcx = v7547;

    // 0x1404d700d: add rax, rdx
    rax = v7573;

    // 0x1404d7014: add rax, rsi
    rax = v7581;

    // 0x1404d7045: add rcx, rdx
    rcx = v7603;

    // 0x1404d7080: sub rdx, rsi
    rdx = v7689;

    // 0x1404d7096: add rcx, rsi
    rcx = v7734;

    // 0x1404d70aa: add rdx, r10
    rdx = v7752;

    // 0x1404d70db: mov r12, rcx
    r12 = v7812;

    // 0x1404d716b: imul rax, rbx
    rax = t65;

    // 0x1404d7179: mov rdx, rax
    rdx = v7972;

    // 0x1404d717c: mov r9, rax
    r9 = v7972;

    // 0x1404d717f: xor rdx, rsi
    rdx = t66;

    // 0x1404d7182: imul rdx, rsi
    rdx = t67;

    // 0x1404d7186: mov rcx, rdx
    rcx = v7989;

    // 0x1404d7189: shr rcx, 0x3c
    rcx = t68;

    // 0x1404d718d: mov rax, rdx
    rax = v7989;

    // 0x1404d7190: shr rax, 0x20
    rax = t69;

    // 0x1404d7194: shr rax, cl
    rax = t70;

    // 0x1404d7197: xor rax, rdx
    rax = t71;

    // 0x1404d71a4: mov rdx, r9
    rdx = v7980;

    // 0x1404d71a7: mov r13, r9
    r13 = v7980;

    // 0x1404d71aa: xor r13, rbx
    r13 = t72;

    // 0x1404d71ad: imul r13, rbx
    r13 = t73;

    // 0x1404d71b1: mov rcx, r13
    rcx = v8038;

    // 0x1404d71b4: shr rcx, 0x3c
    rcx = t74;

    // 0x1404d71b8: mov r9, r13
    r9 = v8038;

    // 0x1404d71bb: shr r9, 0x20
    r9 = t75;

    // 0x1404d71bf: shr r9, cl
    r9 = t76;

    // 0x1404d71c2: imul rax, rsi
    rax = t77;

    // 0x1404d71c6: xor r9, r13
    r9 = t78;

    // 0x1404d71c9: imul r9, rbx
    r9 = t79;

    // 0x1404d71cd: xor rax, r9
    rax = t80;

    // 0x1404d71da: mov rbx, rdx
    rbx = v8027;

    // 0x1404d71e4: xor rbx, rsi
    rbx = t81;

    // 0x1404d71e7: imul rbx, rsi
    rbx = t82;

    // 0x1404d71eb: mov rcx, rbx
    rcx = v8111;

    // 0x1404d71ee: shr rcx, 0x3c
    rcx = t83;

    // 0x1404d71f2: mov r13, rbx
    r13 = v8111;

    // 0x1404d71f5: shr r13, 0x20
    r13 = t84;

    // 0x1404d71f9: shr r13, cl
    r13 = t85;

    // 0x1404d7206: xor rdi, rax
    rdi = t86;

    // 0x1404d7210: xor r13, rbx
    r13 = t87;

    // 0x1404d7213: imul r13, rsi
    r13 = t88;

    // 0x1404d7217: xor r13, r9
    r13 = t89;

    // 0x1404d7224: xor rax, r13
    rax = t90;

    // 0x1404d7227: mov r10, rax
    r10 = v8180;

    // 0x1404d723b: xor rdx, rax
    rdx = t91;

    // 0x1404d723e: imul rdx, rax
    rdx = t92;

    // 0x1404d7242: mov rcx, rdx
    rcx = v8209;

    // 0x1404d7245: shr rcx, 0x3c
    rcx = t93;

    // 0x1404d7249: mov rbx, rdx
    rbx = v8209;

    // 0x1404d724c: shr rbx, 0x20
    rbx = t94;

    // 0x1404d7250: shr rbx, cl
    rbx = t95;

    // 0x1404d7253: xor rbx, rdx
    rbx = t96;

    // 0x1404d7256: imul rbx, rax
    rbx = t97;

    // 0x1404d725a: xor rbx, r9
    rbx = t98;

    // 0x1404d7267: xor rax, rbx
    rax = t99;

    // 0x1404d726a: mov rcx, rax
    rcx = v8258;

    // 0x1404d7280: mov rax, qword ptr [rbp - 0x20]
    rax = v7841;

    // 0x1404d728c: mov rax, qword ptr [rbp - 0x18]
    rax = v7879;

    // 0x1404d7298: mov rax, qword ptr [rbp - 0x10]
    rax = v7917;

    // 0x1404d72af: mov rdx, qword ptr [rbp - 0x28]
    rdx = v7260;

    // 0x1404d72b9: mov rax, r10
    rax = v8187;

    // 0x1404d72bc: or rax, rdi
    rax = t100;

    // 0x1404d72bf: or rax, rcx
    rax = t101;

    // 0x1404d72c7: sete al
    rax = t102;

    // 0x1404d7331: mov r11, qword ptr [rbp - 0x80]
    r11 = v7299;

    // 0x1404d7335: mov r8, r11
    r8 = v8513;

    // 0x1404d733f: mov rcx, r8
    rcx = v8524;

    // 0x1404d7346: mov rsi, r8
    rsi = v8524;

    // 0x1404d735a: mov rax, r11
    rax = v8513;

    // 0x1404d7364: mov rcx, rax
    rcx = v8564;

    // 0x1404d736b: mov rdx, rax
    rdx = v8564;

    // 0x1404d738d: mov r8, r11
    r8 = v8513;

    // 0x1404d7397: mov rcx, r8
    rcx = v8626;

    // 0x1404d739e: mov rdi, r8
    rdi = v8626;

    // 0x1404d73bc: mov r8, r11
    r8 = v8513;

    // 0x1404d73c6: mov rcx, r8
    rcx = v8684;

    // 0x1404d73cd: mov rbx, r8
    rbx = v8684;

    // 0x1404d7402: mov r8, qword ptr [rbp - 0x40]
    r8 = v8289;

    // 0x1404d7406: mov r8, qword ptr [r8 + rax]
    r8 = v2844;

    // 0x1404d740e: mov r8, qword ptr [rbp - 0x20]
    r8 = v8306;

    // 0x1404d7412: mov r8, qword ptr [r8 + rax]
    r8 = v2844;

    // 0x1404d741d: mov r8, qword ptr [rbp - 0x18]
    r8 = v8323;

    // 0x1404d7421: mov r8, qword ptr [r8 + rax]
    r8 = v2844;

    // 0x1404d742c: mov rbx, qword ptr [rbp - 0x28]
    rbx = v8412;

    // 0x1404d7430: mov r8, qword ptr [rbp - 0x50]
    r8 = v8374;

    // 0x1404d7434: or rbx, r8
    rbx = v8798;

    // 0x1404d743e: mov r14, rbx
    r14 = v8800;

    // 0x1404d7465: mov r14, qword ptr [rbp - 0x10]
    r14 = v8340;

    // 0x1404d7469: mov r14, qword ptr [r14 + rax]
    r14 = v2844;

    // 0x1404d746d: add r14, rbx
    r14 = v8861;

    // 0x1404d7474: mov rbx, qword ptr [rbp - 0x38]
    rbx = v8355;

    // 0x1404d7478: mov rbx, qword ptr [rbx + rax]
    rbx = v2844;

    // 0x1404d7480: mov r14, qword ptr [rbp - 0x60]
    r14 = v7086;

    // 0x1404d7488: mov rbx, qword ptr [r13 + rax]
    rbx = v2844;

    // 0x1404d7491: mov rbx, rax
    rbx = v8749;

    // 0x1404d749c: mov r13, r14
    r13 = v8897;

    // 0x1404d74e3: add rax, r12
    rax = v8985;

    // 0x1404d74f1: mov r14, r8
    r14 = v8798;

    // 0x1404d74f4: sub r12, rax
    r12 = v8985;

    // 0x1404d74fe: mov rax, qword ptr [r10 + rbx]
    rax = v2844;

    // 0x1404d753c: mov rcx, r11
    rcx = v9111;

    // 0x1404d7543: mov r8, r11
    r8 = v9111;

    // 0x1404d756e: mov rsi, rax
    rsi = v9172;

    // 0x1404d7582: mov rdx, qword ptr [rbp - 0x88]
    rdx = v8027;

    // 0x1404d7589: xor rdx, rax
    rdx = t103;

    // 0x1404d758c: imul rdx, rax
    rdx = t104;

    // 0x1404d7590: mov rcx, rdx
    rcx = v9203;

    // 0x1404d7593: shr rcx, 0x3c
    rcx = t105;

    // 0x1404d7597: mov rdi, rdx
    rdi = v9203;

    // 0x1404d759a: shr rdi, 0x20
    rdi = t106;

    // 0x1404d759e: shr rdi, cl
    rdi = t107;

    // 0x1404d75a1: xor rdi, rdx
    rdi = t108;

    // 0x1404d75a4: imul rdi, rax
    rdi = t109;

    // 0x1404d75a8: xor rdi, r9
    rdi = t110;

    // 0x1404d75ab: mov rcx, rdi
    rcx = v9243;

    // 0x1404d75c3: sub rax, r10
    rax = v9267;

    // 0x1404d75ca: add rax, r10
    rax = v9263;

    // 0x1404d75cd: sub rcx, rax
    rcx = v9250;

    // 0x1404d75da: add r11, rcx
    r11 = t111;

    // 0x1404d75e7: mov rdi, qword ptr [rbp - 0x30]
    rdi = v7433;

    // 0x1404d75eb: mov rsi, rdi
    rsi = v9309;

    // 0x1404d75f5: mov rcx, rsi
    rcx = v9320;

    // 0x1404d75fc: mov r10, rsi
    r10 = v9320;

    // 0x1404d760b: add r11, rax
    r11 = v9281;

    // 0x1404d761f: mov rsi, rdi
    rsi = v9309;

    // 0x1404d7629: mov rcx, rsi
    rcx = v9383;

    // 0x1404d7630: mov rax, rsi
    rax = v9383;

    // 0x1404d764e: mov rsi, rdi
    rsi = v9309;

    // 0x1404d7651: mov r9, rdi
    r9 = v9309;

    // 0x1404d765b: mov rcx, rsi
    rcx = v9443;

    // 0x1404d7662: mov r8, rsi
    r8 = v9443;

    // 0x1404d769b: mov r8, r15
    r8 = v7058;

    // 0x1404d76a5: mov rdi, qword ptr [rbp - 0x48]
    rdi = v7107;

    // 0x1404d76b6: sub r14, r11
    r14 = v9545;

    // 0x1404d76db: mov rbx, r9
    rbx = v9434;

    // 0x1404d76de: mov rsi, r9
    rsi = v9434;

    // 0x1404d76e8: mov rcx, rsi
    rcx = v9605;

    // 0x1404d76ef: mov r9, rsi
    r9 = v9605;

    // 0x1404d771f: mov rdi, rax
    rdi = v9686;

    // 0x1404d772c: mov r9, rbx
    r9 = v9594;

    // 0x1404d7736: mov rcx, r9
    rcx = v9701;

    // 0x1404d773d: mov rax, r9
    rax = v9701;

    // 0x1404d774c: mov r12, rdi
    r12 = v9732;

    // 0x1404d775d: sub rax, r11
    rax = v9763;

    // 0x1404d7760: sub rax, r14
    rax = v9770;

    // 0x1404d776d: mov rdi, qword ptr [rbp - 0x78]
    rdi = v8753;

    // 0x1404d7771: mov r9, rdi
    r9 = v9788;

    // 0x1404d777b: mov rcx, r9
    rcx = v9799;

    // 0x1404d7782: mov rdx, r9
    rdx = v9799;

    // 0x1404d77aa: mov r9, rdi
    r9 = v9788;

    // 0x1404d77ad: mov rax, rdi
    rax = v9788;

    // 0x1404d77b7: mov rcx, r9
    rcx = v9862;

    // 0x1404d77be: mov rdi, r9
    rdi = v9862;

    // 0x1404d77e9: mov rsi, rax
    rsi = v9853;

    // 0x1404d77ec: mov r15, rax
    r15 = v9853;

    // 0x1404d77f6: mov rcx, rsi
    rcx = v9931;

    // 0x1404d77fd: mov r9, rsi
    r9 = v9931;

    // 0x1404d782c: add rdx, r11
    rdx = v9353;

    // 0x1404d7839: sub rsi, rdx
    rsi = v10010;

    // 0x1404d7858: mov rax, r15
    rax = v9922;

    // 0x1404d785b: mov r12, r15
    r12 = v9922;

    // 0x1404d7865: mov rcx, rax
    rcx = v10059;

    // 0x1404d786c: mov r15, rax
    r15 = v10059;

    // 0x1404d7873: shr r15, cl
    r15 = v10074;

    // 0x1404d7895: mov r15, rcx
    r15 = v10130;

    // 0x1404d78a2: mov rax, r12
    rax = v10050;

    // 0x1404d78ac: mov rcx, rax
    rcx = v10145;

    // 0x1404d78b3: mov r12, qword ptr [rbp - 0x110]
    r12 = v7019;

    // 0x1404d78ba: mov r9, rax
    r9 = v10145;

    // 0x1404d78d8: sub r9, r11
    r9 = v10196;

    // 0x1404d78db: sub r9, r14
    r9 = v10214;

    // 0x1404d78de: sub r9, r10
    r9 = v10222;

    // 0x1404d78e1: sub r9, rsi
    r9 = v10230;

    // 0x1404d78f1: add rdx, qword ptr [rbp - 0xa8]
    rdx = v7273;

    // 0x1404d78f8: add rdx, rsi
    rdx = v10256;

    // 0x1404d7913: add rax, rcx
    rax = v10274;

    // 0x1404d7927: imul rax, qword ptr [rbp - 0xa0]
    rax = t112;

    // 0x1404d7936: mov rcx, qword ptr [rbp - 0x90]
    rcx = v7405;

    // 0x1404d793d: sub rax, rcx
    rax = t113;

    // 0x1404d7940: mov r8, qword ptr [rbp - 0x50]
    r8 = v8374;

    // 0x1404d7948: add rax, rcx
    rax = v10340;

    // 0x1404d794b: mov rsi, qword ptr [rbp - 0x70]
    rsi = v7286;

    // 0x1404d794f: sub rsi, rax
    rsi = t114;

    // 0x1404d7952: mov rdx, qword ptr [rbp - 0x28]
    rdx = v8412;

    // 0x1404d7956: mov rcx, rdx
    rcx = v10374;

    // 0x1404d795d: mov rdi, qword ptr [rbp - 0x30]
    rdi = v7433;

    // 0x1404d7961: sub rdi, rax
    rdi = t115;

    // 0x1404d7964: add rax, rcx
    rax = v10356;

    // 0x1404d7967: sub rdi, rcx
    rdi = v10384;

    // 0x1404d796a: sub rsi, rcx
    rsi = v10366;

    // 0x1404d796d: mov rcx, rdi
    rcx = v10400;

    // 0x1404d7970: mov r9, qword ptr [rbp - 0x38]
    r9 = v9555;

    // 0x1404d7978: add rax, rcx
    rax = v10392;

    // 0x1404d797b: mov rdi, rcx
    rdi = v10420;

    // 0x1404d797e: mov rcx, rsi
    rcx = v10408;

    // 0x1404d7981: sub rcx, rdi
    rcx = v10434;

    // 0x1404d7984: mov rsi, qword ptr [rbp - 0x58]
    rsi = v10020;

    // 0x1404d7988: or rsi, r15
    rsi = v10178;

    // 0x1404d798b: mov rdi, rsi
    rdi = v10446;

    // 0x1404d798e: mov r13, rsi
    r13 = v10446;

    // 0x1404d7991: mov r14, qword ptr [rbp - 0x40]
    r14 = v9732;

    // 0x1404d7995: or rdi, r14
    rdi = v10457;

    // 0x1404d79a0: add rcx, rax
    rcx = v10424;

    // 0x1404d79bb: or r10, r9
    r10 = v10524;

    // 0x1404d79be: or r10, rdx
    r10 = v10531;

    // 0x1404d79c1: mov rdi, rdx
    rdi = v10374;

    // 0x1404d79c4: or r10, rsi
    r10 = v10538;

    // 0x1404d79c7: or r10, r14
    r10 = v10547;

    // 0x1404d79ca: imul r10, qword ptr [rbp - 0x178]
    r10 = v7201;

    // 0x1404d79d2: add r10, qword ptr [rbp - 0x88]
    r10 = t116;

    // 0x1404d79d9: mov rax, qword ptr [rbp - 0x80]
    rax = v7299;

    // 0x1404d79dd: mov rcx, qword ptr [rbp - 0x10]
    rcx = v8884;

    // 0x1404d79e8: add rcx, rax
    rcx = v10573;

    // 0x1404d79f9: mov rax, qword ptr [rbp - 0x170]
    rax = v7312;

    // 0x1404d7a00: imul rcx, rax
    rcx = t117;

    // 0x1404d7a0e: imul rdx, rax
    rdx = t118;

    // 0x1404d7a12: mov rax, qword ptr [rbp - 0xe0]
    rax = v9018;

    // 0x1404d7a19: add rcx, rax
    rcx = t119;

    // 0x1404d7a1c: add rdx, rax
    rdx = t120;

    // 0x1404d7a1f: mov rsi, qword ptr [rbp - 0xe8]
    rsi = v9001;

    // 0x1404d7a26: add rsi, qword ptr [rbp - 0xf8]
    rsi = v8941;

    // 0x1404d7a31: mov r11, rdi
    r11 = v10545;

    // 0x1404d7a34: sub rdx, rcx
    rdx = v10632;

    // 0x1404d7a37: mov rax, qword ptr [rbp - 0xf0]
    rax = v9039;

    // 0x1404d7a3e: sub rax, rcx
    rax = v10664;

    // 0x1404d7a41: add rsi, rcx
    rsi = v10642;

    // 0x1404d7a44: or r14, r9
    r14 = v10418;

    // 0x1404d7a4b: sub rax, rdx
    rax = v10666;

    // 0x1404d7a4e: add rsi, rdx
    rsi = v10674;

    // 0x1404d7a62: add rcx, rax
    rcx = v10711;

    // 0x1404d7a6f: mov rsi, qword ptr [rbp - 0x100]
    rsi = v8820;

    // 0x1404d7a84: mov rax, qword ptr [rbp - 0x68]
    rax = v7056;

    // 0x1404d7a88: mov rdx, rax
    rdx = v10741;

    // 0x1404d7a8b: imul rdx, rdi
    rdx = t121;

    // 0x1404d7a8f: add rdx, qword ptr [rbp - 0x108]
    rdx = v10745;

    // 0x1404d7a96: add rsi, rax
    rsi = v10741;

    // 0x1404d7a9d: add rsi, rdx
    rsi = v10757;

    // 0x1404d7aa0: add rdx, rax
    rdx = v10741;

    // 0x1404d7aa3: mov r9, rax
    r9 = v10741;

    // 0x1404d7aa6: mov rax, qword ptr [rbp - 0x18]
    rax = v8863;

    // 0x1404d7aaa: sub rax, rdx
    rax = t122;

    // 0x1404d7ab1: add rax, rsi
    rax = v10769;

    // 0x1404d7ab8: mov rdx, r8
    rdx = v10350;

    // 0x1404d7abb: mov rax, qword ptr [rbp - 0x98]
    rax = v7327;

    // 0x1404d7ae2: add r8, rax
    r8 = v10822;

    // 0x1404d7af3: add rdx, rsi
    rdx = v10836;

    // 0x1404d7afa: add r8, rdx
    r8 = v10862;

    // 0x1404d7afd: sub rsi, rdx
    rsi = v10836;

    // 0x1404d7b00: mov rdx, r14
    rdx = v10682;

    // 0x1404d7b07: add r8, rdx
    r8 = v10884;

    // 0x1404d7b0a: add rdx, rax
    rdx = v10822;

    // 0x1404d7b17: imul r11, r9
    r11 = t123;

    // 0x1404d7b1b: add r11, rsi
    r11 = v10906;

    // 0x1404d7b1e: sub r11, rdx
    r11 = v10910;

    // 0x1404d7b25: add r11, r8
    r11 = v10888;

    // 0x1404d7b28: mov rax, qword ptr [rbp - 0x180]
    rax = v7340;

    // 0x1404d7b2f: mov rdx, qword ptr [rbp - 0x20]
    rdx = v8903;

    // 0x1404d7b33: sub rdx, rax
    rdx = t124;

    // 0x1404d7b3a: add rdx, rax
    rdx = v10938;

    // 0x1404d7b41: mov al, byte ptr [rbp - 3]
    rax = t125;

    // 0x1404d7b46: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v9668;

    // 0x1404d7b5e: or rdx, r13
    rdx = v11007;

    // 0x1404d7b6b: imul r8, rdx
    r8 = v11016;

    // 0x1404d7b7c: imul rsi, qword ptr [rbp - 0x188]
    rsi = v7353;

    // 0x1404d7b84: mov rdx, r14
    rdx = v10682;

    // 0x1404d7b87: mov r15, qword ptr [rbp - 0x190]
    r15 = v7366;

    // 0x1404d7bae: mov rax, qword ptr [rbp - 0x118]
    rax = v8768;

    // 0x1404d7bb5: sub rax, r15
    rax = t126;

    // 0x1404d7bb8: add r8, rax
    r8 = v11058;

    // 0x1404d7bbb: add r9, r15
    r9 = v11038;

    // 0x1404d7bc2: add r8, r9
    r8 = v11074;

    // 0x1404d7bc5: mov rdx, qword ptr [rbp - 0x50]
    rdx = v8374;

    // 0x1404d7bc9: mov rbx, qword ptr [rbp - 0x198]
    rbx = v7379;

    // 0x1404d7be2: add r9, rbx
    r9 = v11096;

    // 0x1404d7c01: add rax, rbx
    rax = v11124;

    // 0x1404d7c09: add r9, rax
    r9 = v11136;

    // 0x1404d7c0c: sub rbx, rax
    rbx = v11124;

    // 0x1404d7c0f: mov rax, qword ptr [rbp - 0x30]
    rax = v10459;

    // 0x1404d7c13: or rax, qword ptr [rbp - 0x38]
    rax = v9555;

    // 0x1404d7c1b: add rbx, r9
    rbx = v11140;

    // 0x1404d7c1e: mov rax, qword ptr [rbp - 0x158]
    rax = v8258;

    // 0x1404d7c25: or rax, qword ptr [rbp - 0x160]
    rax = t127;

    // 0x1404d7c2c: or rax, qword ptr [rbp - 0x168]
    rax = t128;

    // 0x1404d7c33: mov rax, qword ptr [rbp - 0x120]
    rax = v8922;

    // 0x1404d7c41: mov rdx, qword ptr [rax + rdx]
    rdx = v2844;

    // 0x1404d7c45: mov rax, qword ptr [rbp - 0x48]
    rax = v10297;

    // 0x1404d7c4d: mov rax, qword ptr [rbp - 0x70]
    rax = v10481;

    // 0x1404d7c5b: mov rax, qword ptr [rbp - 0x10]
    rax = v10589;

    // 0x1404d7c69: mov rax, qword ptr [rbp - 0x18]
    rax = v10801;

    // 0x1404d7c7d: mov rax, qword ptr [rbp - 0x20]
    rax = v10954;

    // 0x1404d7ca1: setne al
    rax = t129;

    // 0x1404d7ca4: or al, byte ptr [rbp - 1]
    rax = t130;

    // 0x1404d7ca7: mov rcx, qword ptr [rbp - 0x58]
    rcx = v10511;

    // 0x1404d7cab: and cl, al
    rcx = t131;

    // 0x1404d7cad: movzx eax, cl
    rax = t132;

    // 0x1404d7cb0: or rax, r14
    rax = v11350;

    // 0x1404d7cb3: mov r8, qword ptr [rbp - 0xa0]
    r8 = v7392;

    // 0x1404d7cba: imul rax, r8
    rax = t133;

    // 0x1404d7ccc: imul rsi, rax
    rsi = t134;

    // 0x1404d7cd0: add rsi, qword ptr [rbp - 0xb8]
    rsi = t135;

    // 0x1404d7cd7: imul r8, rcx
    r8 = t136;

    // 0x1404d7cdb: add r8, qword ptr [rbp - 0x78]
    r8 = t137;

    // 0x1404d7ce9: imul rax, rcx
    rax = t138;

    // 0x1404d7ced: add rax, r8
    rax = t139;

    // 0x1404d7cf4: add rax, rsi
    rax = v11373;

    // 0x1404d7cff: mov rcx, qword ptr [rbp - 0x128]
    rcx = v8800;

    // 0x1404d7d06: mov r9, qword ptr [rbp - 0x90]
    r9 = v7405;

    // 0x1404d7d1f: mov rsi, rcx
    rsi = v11434;

    // 0x1404d7d3a: imul rsi, r9
    rsi = t140;

    // 0x1404d7d3e: add rsi, rcx
    rsi = v11454;

    // 0x1404d7d45: add rax, r9
    rax = v11432;

    // 0x1404d7d48: mov r8, qword ptr [rbp - 0x140]
    r8 = v8783;

    // 0x1404d7d4f: sub r8, r9
    r8 = t141;

    // 0x1404d7d52: add r8, rcx
    r8 = v11480;

    // 0x1404d7d55: add rax, rsi
    rax = v11470;

    // 0x1404d7d58: sub r8, rsi
    r8 = v11488;

    // 0x1404d7d5f: add r8, rax
    r8 = v11496;

    // 0x1404d7d74: mov r8, qword ptr [rbp - 0x130]
    r8 = v8968;

    // 0x1404d7d7b: mov rsi, r8
    rsi = v11537;

    // 0x1404d7d81: lea rax, [r15 + r8]
    rax = v11038;

    // 0x1404d7d85: and rax, rcx
    rax = t142;

    // 0x1404d7d92: mov r10, qword ptr [rbp - 0xd8]
    r10 = v7058;

    // 0x1404d7d9c: shr r15, 0x24
    r15 = t143;

    // 0x1404d7da7: adc r8d, r15d
    r8 = t144;

    // 0x1404d7daa: shl r8, 0x24
    r8 = t145;

    // 0x1404d7dbb: add rax, rsi
    rax = t146;

    // 0x1404d7dbe: add rax, r8
    rax = t147;

    // 0x1404d7dc4: imul rdi, qword ptr [rbp - 0x68]
    rdi = t148;

    // 0x1404d7dd3: mov r9, qword ptr [rbp - 0x1a8]
    r9 = v7418;

    // 0x1404d7dda: imul r8, r9
    r8 = t149;

    // 0x1404d7dde: add r8, rsi
    r8 = t150;

    // 0x1404d7de1: add rdi, rsi
    rdi = t151;

    // 0x1404d7de4: add rsi, r9
    rsi = t152;

    // 0x1404d7de7: mov r11, qword ptr [rbp - 0x50]
    r11 = v8374;

    // 0x1404d7def: sub r8, rax
    r8 = v11651;

    // 0x1404d7df2: mov r9, qword ptr [rbp - 0x28]
    r9 = v8412;

    // 0x1404d7dfa: sub rdi, rax
    rdi = v11659;

    // 0x1404d7dfd: sub rdi, r8
    rdi = v11695;

    // 0x1404d7e00: mov rbx, qword ptr [rbp - 0x38]
    rbx = v9555;

    // 0x1404d7e08: sub rsi, rax
    rsi = v11667;

    // 0x1404d7e0b: sub rsi, r8
    rsi = v11717;

    // 0x1404d7e0e: sub rsi, rdi
    rsi = v11725;

    // 0x1404d7e16: add rax, rcx
    rax = v11561;

    // 0x1404d7e19: add rax, r8
    rax = v11745;

    // 0x1404d7e1c: add rax, rdi
    rax = v11753;

    // 0x1404d7e2c: add rcx, rsi
    rcx = v11771;

    // 0x1404d7e37: mov rcx, qword ptr [rbp - 0x150]
    rcx = v9058;

    // 0x1404d7e3e: mov rsi, qword ptr [rbp - 0x138]
    rsi = v9243;

    // 0x1404d7e45: sub rsi, rcx
    rsi = t153;

    // 0x1404d7e52: add rax, rsi
    rax = t154;

    // 0x1404d7e59: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v7273;

    // 0x1404d7e63: add rcx, rax
    rcx = v11826;

    // 0x1404d7e69: mov r8, rcx
    r8 = v11834;

    // 0x1404d7e8a: add rcx, rax
    rcx = v11864;

    // 0x1404d7ecd: mov r10, qword ptr [rbp - 0x1a0]
    r10 = v7325;

    // 0x1404d7ee4: add rcx, rax
    rcx = v11951;

    // 0x1404d7ef9: mov rcx, qword ptr [rbp - 0x148]
    rcx = v9172;

    // 0x1404d7f1c: add rcx, rdx
    rcx = v11992;

    // 0x1404d7f23: sub rdx, rcx
    rdx = v11988;

    // 0x1404d7f30: add rsi, rdx
    rsi = v12014;

    // 0x1404d7f37: sub rdx, rsi
    rdx = v12006;

    // 0x1404d7f44: add rdi, rdx
    rdi = v12036;

    // 0x1404d7f4b: sub rdx, rdi
    rdx = v12028;

    // 0x1404d7f58: add r8, rdx
    r8 = v12058;

    // 0x1404d7f60: sub rdx, r8
    rdx = v12050;

    // 0x1404d7f6d: add r9, rdx
    r9 = v12080;

    // 0x1404d7f74: add rax, r10
    rax = v11939;

    // 0x1404d7f77: add rax, rcx
    rax = v12094;

    // 0x1404d7f7a: add rax, rsi
    rax = v12102;

    // 0x1404d7f7d: add rax, rdi
    rax = v12110;

    // 0x1404d7f80: add rax, r8
    rax = v12118;

    // 0x1404d7f83: add rax, r9
    rax = v12126;

    // 0x1404d7f9e: pop rbp
    rbp = v7029;

    // 0x140412469: mov rsp, r12
    rsp = v10158;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v11212;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v10565;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v11236;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v10723;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v11260;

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
    rax = v10930;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v11284;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v11032;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v11086;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = v11169;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v11411;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v11516;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v11779;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1401b0885: mov rsi, rdx
    rsi = v12242;

    // 0x1401b0888: mov rdi, rcx
    rdi = v12186;

    // 0x1401b0895: mov rdx, rcx
    rdx = v12186;

    // 0x1401b0898: imul rdx, rax
    rdx = t155;

    // 0x1401b089c: mov rbx, rdx
    rbx = v12316;

    // 0x1401b089f: shr rbx, 0x20
    rbx = t156;

    // 0x1401b08a3: mov rcx, rdx
    rcx = v12316;

    // 0x1401b08a6: shr rcx, 0x3c
    rcx = t157;

    // 0x1401b08aa: shr rbx, cl
    rbx = t158;

    // 0x1401b08ad: xor rbx, rdx
    rbx = t159;

    // 0x1401b08b0: imul rbx, rax
    rbx = t160;

    // 0x1401b08b4: xor rbx, rdi
    rbx = t161;

    // 0x1401b08c1: imul rax, rbx
    rax = t162;

    // 0x1401b08cf: xor rcx, rdi
    rcx = t163;

    // 0x1401b08d2: xor rcx, rax
    rcx = t164;

    // 0x1401b08df: imul rax, rbx
    rax = t165;

    // 0x1401b08ed: xor r8, rax
    r8 = t166;

    // 0x1401b08fa: imul rax, rbx
    rax = t167;

    // 0x1401b0905: sub r9, rax
    r9 = t168;

    // 0x1401b0908: xor edx, edx
    rdx = 0x0;

    // 0x1401b090a: call r9
    rsp = 0x7fff001fefb8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t169;
    *(uint8_t*)0x7fff001fee4e = t170;
    *(uint8_t*)0x7fff001fee4d = t171;
    *(uint8_t*)0x7fff001fee4c = t172;
    *(uint8_t*)0x7fff001fee4b = t173;
    *(uint8_t*)0x7fff001fee4a = t174;
    *(uint8_t*)0x7fff001fee49 = t175;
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
    *(uint8_t*)0x7fff001fee77 = t176;
    *(uint8_t*)0x7fff001fee76 = t177;
    *(uint8_t*)0x7fff001fee75 = t178;
    *(uint8_t*)0x7fff001fee74 = t179;
    *(uint8_t*)0x7fff001fee73 = t180;
    *(uint8_t*)0x7fff001fee72 = t181;
    *(uint8_t*)0x7fff001fee71 = t182;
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
    *(uint8_t*)0x7fff001fee97 = t183;
    *(uint8_t*)0x7fff001fee96 = t184;
    *(uint8_t*)0x7fff001fee95 = t185;
    *(uint8_t*)0x7fff001fee94 = t186;
    *(uint8_t*)0x7fff001fee93 = t187;
    *(uint8_t*)0x7fff001fee92 = t188;
    *(uint8_t*)0x7fff001fee91 = t189;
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
    *(uint8_t*)0x7fff001feecf = t190;
    *(uint8_t*)0x7fff001feece = t191;
    *(uint8_t*)0x7fff001feecd = t192;
    *(uint8_t*)0x7fff001feecc = t193;
    *(uint8_t*)0x7fff001feecb = t194;
    *(uint8_t*)0x7fff001feeca = t195;
    *(uint8_t*)0x7fff001feec9 = t196;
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
    *(uint8_t*)0x7fff001fee27 = t197;
    *(uint8_t*)0x7fff001fee26 = t198;
    *(uint8_t*)0x7fff001fee25 = t199;
    *(uint8_t*)0x7fff001fee24 = t200;
    *(uint8_t*)0x7fff001fee23 = t201;
    *(uint8_t*)0x7fff001fee22 = t202;
    *(uint8_t*)0x7fff001fee21 = t203;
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
    *(uint8_t*)0x7fff001fef2f = t204;
    *(uint8_t*)0x7fff001fef2e = t205;
    *(uint8_t*)0x7fff001fef2d = t206;
    *(uint8_t*)0x7fff001fef2c = t207;
    *(uint8_t*)0x7fff001fef2b = t208;
    *(uint8_t*)0x7fff001fef2a = t209;
    *(uint8_t*)0x7fff001fef29 = t210;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t211;
    *(uint8_t*)0x7fff001fef3e = t212;
    *(uint8_t*)0x7fff001fef3d = t213;
    *(uint8_t*)0x7fff001fef3c = t214;
    *(uint8_t*)0x7fff001fef3b = t215;
    *(uint8_t*)0x7fff001fef3a = t216;
    *(uint8_t*)0x7fff001fef39 = t217;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t218;
    *(uint8_t*)0x7fff001fef46 = t219;
    *(uint8_t*)0x7fff001fef45 = t220;
    *(uint8_t*)0x7fff001fef44 = t221;
    *(uint8_t*)0x7fff001fef43 = t222;
    *(uint8_t*)0x7fff001fef42 = t223;
    *(uint8_t*)0x7fff001fef41 = t224;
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
    *(uint8_t*)0x7fff001fef67 = t225;
    *(uint8_t*)0x7fff001fef66 = t226;
    *(uint8_t*)0x7fff001fef65 = t227;
    *(uint8_t*)0x7fff001fef64 = t228;
    *(uint8_t*)0x7fff001fef63 = t229;
    *(uint8_t*)0x7fff001fef62 = t230;
    *(uint8_t*)0x7fff001fef61 = t231;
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
    *(uint8_t*)0x7fff001fef97 = t232;
    *(uint8_t*)0x7fff001fef96 = t233;
    *(uint8_t*)0x7fff001fef95 = t234;
    *(uint8_t*)0x7fff001fef94 = t235;
    *(uint8_t*)0x7fff001fef93 = t236;
    *(uint8_t*)0x7fff001fef92 = t237;
    *(uint8_t*)0x7fff001fef91 = t238;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t239;
    *(uint8_t*)0x7fff001fef9e = t240;
    *(uint8_t*)0x7fff001fef9d = t241;
    *(uint8_t*)0x7fff001fef9c = t242;
    *(uint8_t*)0x7fff001fef9b = t243;
    *(uint8_t*)0x7fff001fef9a = t244;
    *(uint8_t*)0x7fff001fef99 = t245;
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
    *(uint8_t*)0x7fff001fefb7 = t246;
    *(uint8_t*)0x7fff001fefb6 = t247;
    *(uint8_t*)0x7fff001fefb5 = t248;
    *(uint8_t*)0x7fff001fefb4 = t249;
    *(uint8_t*)0x7fff001fefb3 = t250;
    *(uint8_t*)0x7fff001fefb2 = t251;
    *(uint8_t*)0x7fff001fefb1 = t252;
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

    // 0x1403c5a48: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1411287de: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1411287ef: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x140ea1a82: push rbp
    *(uint8_t*)0x7fff001fee37 = t225;
    *(uint8_t*)0x7fff001fee36 = t226;
    *(uint8_t*)0x7fff001fee35 = t227;
    *(uint8_t*)0x7fff001fee34 = t228;
    *(uint8_t*)0x7fff001fee33 = t229;
    *(uint8_t*)0x7fff001fee32 = t230;
    *(uint8_t*)0x7fff001fee31 = t231;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140ea1a91: mov qword ptr [rbp - 0x90], rax
    *(uint64_t*)0x7fff001feda0 = v2792;

    // 0x140ea1a9d: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = t253;
    *(uint8_t*)0x7fff001fed96 = t254;
    *(uint8_t*)0x7fff001fed95 = t255;
    *(uint8_t*)0x7fff001fed94 = t256;
    *(uint8_t*)0x7fff001fed93 = t257;
    *(uint8_t*)0x7fff001fed92 = t258;
    *(uint8_t*)0x7fff001fed91 = t259;
    *(uint64_t*)0x7fff001fed90 = v2805;

    // 0x140ea1aa9: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = t260;
    *(uint8_t*)0x7fff001fed3e = t261;
    *(uint8_t*)0x7fff001fed3d = t262;
    *(uint8_t*)0x7fff001fed3c = t263;
    *(uint8_t*)0x7fff001fed3b = t264;
    *(uint8_t*)0x7fff001fed3a = t265;
    *(uint8_t*)0x7fff001fed39 = t266;
    *(uint64_t*)0x7fff001fed38 = v2818;

    // 0x140ea1ab5: mov qword ptr [rbp - 0x70], rax
    *(uint64_t*)0x7fff001fedc0 = v2831;

    // 0x140ea1ae2: cmp r9, rax
    *(bytes<0>*)<sym> = 0x8beee0013ff3a11d;

    // 0x140ea1ae9: mov qword ptr [rbp - 0xf0], rsi
    *(uint64_t*)0x7fff001fed40 = v2874;

    // 0x140ea1afc: cmp r9, rax
    *(bytes<0>*)<sym> = 0x8beee0013ff3a11e;

    // 0x140ea1b06: mov qword ptr [rbp - 0x30], rsi
    *(uint64_t*)0x7fff001fee00 = v2904;

    // 0x140ea1b10: mov qword ptr [rbp - 0xb0], rdx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x1;
    *(uint8_t*)0x7fff001fed83 = 0x40;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x3d;
    *(uint64_t*)0x7fff001fed80 = v2844;

    // 0x140ea1b36: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = t267;
    *(uint8_t*)0x7fff001fee16 = t268;
    *(uint8_t*)0x7fff001fee15 = t269;
    *(uint8_t*)0x7fff001fee14 = t270;
    *(uint8_t*)0x7fff001fee13 = t271;
    *(uint8_t*)0x7fff001fee12 = t272;
    *(uint8_t*)0x7fff001fee11 = t273;
    *(uint64_t*)0x7fff001fee10 = v2962;

    // 0x140ea1b49: mov qword ptr [rbp - 0x10], r8
    *(uint64_t*)0x7fff001fee20 = v2987;

    // 0x140ea1b5d: mov qword ptr [rbp - 0xe8], rcx
    *(uint64_t*)0x7fff001fed48 = v3002;

    // 0x140ea1b6c: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = t274;
    *(uint8_t*)0x7fff001fed9e = t275;
    *(uint8_t*)0x7fff001fed9d = t276;
    *(uint8_t*)0x7fff001fed9c = t277;
    *(uint8_t*)0x7fff001fed9b = t278;
    *(uint8_t*)0x7fff001fed9a = t279;
    *(uint8_t*)0x7fff001fed99 = t280;
    *(uint64_t*)0x7fff001fed98 = v3015;

    // 0x140ea1b7b: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t281;
    *(uint8_t*)0x7fff001fee1e = t282;
    *(uint8_t*)0x7fff001fee1d = t283;
    *(uint8_t*)0x7fff001fee1c = t284;
    *(uint8_t*)0x7fff001fee1b = t285;
    *(uint8_t*)0x7fff001fee1a = t286;
    *(uint8_t*)0x7fff001fee19 = t287;
    *(uint64_t*)0x7fff001fee18 = v3028;

    // 0x140ea1b89: mov qword ptr [rcx + rsi], rdx
    *(uint8_t*)0x14032b477 = 0x0;
    *(uint8_t*)0x14032b476 = 0x0;
    *(uint8_t*)0x14032b475 = 0x0;
    *(uint8_t*)0x14032b474 = 0x0;
    *(uint8_t*)0x14032b473 = 0x0;
    *(uint8_t*)0x14032b472 = 0x0;
    *(uint8_t*)0x14032b471 = 0x0;
    *(uint64_t*)0x14032b470 = v3000;

    // 0x140ea1b9c: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x4c2ad1296c1705d6;

    // 0x140ea1ba5: mov qword ptr [rbp - 0x50], rdx
    *(uint64_t*)0x7fff001fede0 = v3073;

    // 0x140ea1bb6: mov qword ptr [rbp - 0x48], r9
    *(uint64_t*)0x7fff001fede8 = v2846;

    // 0x140ea1bf0: mov qword ptr [rbp - 8], rdx
    *(uint64_t*)0x7fff001fee28 = v3138;

    // 0x140ea1c33: mov qword ptr [rbp - 0xe0], r12
    *(uint64_t*)0x7fff001fed50 = v2673;

    // 0x140ea1c70: mov qword ptr [rbp - 0x78], rsi
    *(uint64_t*)0x7fff001fedb8 = v3054;

    // 0x140ea1cf5: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140ea1d06: mov qword ptr [rbp - 0x88], rax
    *(uint64_t*)0x7fff001feda8 = v3489;

    // 0x140ea1dc5: mov qword ptr [rbp - 0x40], rsi
    *(uint64_t*)0x7fff001fedf0 = v3483;

    // 0x140ea1deb: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v3656;

    // 0x140ea1e46: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x140ea1e56: mov qword ptr [rbp - 0x80], rax
    *(uint64_t*)0x7fff001fedb0 = v3868;

    // 0x140ea1e8d: mov qword ptr [rbp - 8], rcx
    *(uint64_t*)0x7fff001fee28 = v3958;

    // 0x140ea1f07: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v4088;

    // 0x140ea1f69: mov qword ptr [rbp - 0xa8], rsi
    *(uint64_t*)0x7fff001fed88 = v4202;

    // 0x140ea2048: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x855c573eaa4cd0a8;

    // 0x140ea207a: mov qword ptr [rbp - 0x68], r11
    *(uint64_t*)0x7fff001fedc8 = v4516;

    // 0x140ea2103: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v4690;

    // 0x140ea212d: mov qword ptr [rbp - 0xd8], rcx
    *(uint64_t*)0x7fff001fed58 = v4745;

    // 0x140ea2179: mov qword ptr [rbp - 0xd0], rsi
    *(uint64_t*)0x7fff001fed60 = v4834;

    // 0x140ea21cd: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x8d869ed67918ce6c;

    // 0x140ea21d4: mov qword ptr [rbp - 0xc0], rsi
    *(uint64_t*)0x7fff001fed70 = v4949;

    // 0x140ea220e: mov qword ptr [rbp - 0x30], r10
    *(uint64_t*)0x7fff001fee00 = v5008;

    // 0x140ea221c: mov qword ptr [rbp - 0xc8], r9
    *(uint64_t*)0x7fff001fed68 = v5037;

    // 0x140ea226a: mov qword ptr [rbp - 0x60], rcx
    *(uint64_t*)0x7fff001fedd0 = v5129;

    // 0x140ea2309: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v5316;

    // 0x140ea234e: mov qword ptr [rcx + r11], r12
    *(uint64_t*)0x7fff001fed30 = v5386;

    // 0x140ea236c: cmp r8, rcx
    *(bytes<0>*)<sym> = t288;

    // 0x140ea237d: mov qword ptr [rbp - 8], rsi
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v5442;

    // 0x140ea23c7: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = t289;
    *(uint8_t*)0x7fff001fedde = t290;
    *(uint8_t*)0x7fff001feddd = t291;
    *(uint8_t*)0x7fff001feddc = t292;
    *(uint8_t*)0x7fff001feddb = t293;
    *(uint8_t*)0x7fff001fedda = t294;
    *(uint8_t*)0x7fff001fedd9 = t295;
    *(uint64_t*)0x7fff001fedd8 = v5530;

    // 0x140ea2411: mov qword ptr [rbp - 0x80], rbx
    *(uint64_t*)0x7fff001fedb0 = v5633;

    // 0x140ea2465: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v5771;

    // 0x140ea24b5: mov qword ptr [rbp - 0x20], rdi
    *(uint64_t*)0x7fff001fee10 = v5849;

    // 0x140ea2506: mov qword ptr [rbp - 0xa0], r8
    *(uint8_t*)0x7fff001fed97 = t296;
    *(uint8_t*)0x7fff001fed96 = t297;
    *(uint8_t*)0x7fff001fed95 = t298;
    *(uint8_t*)0x7fff001fed94 = t299;
    *(uint8_t*)0x7fff001fed93 = t300;
    *(uint8_t*)0x7fff001fed92 = t301;
    *(uint8_t*)0x7fff001fed91 = t302;
    *(uint64_t*)0x7fff001fed90 = v5973;

    // 0x140ea2510: mov qword ptr [rbp - 0x98], r10
    *(uint8_t*)0x7fff001fed9f = t303;
    *(uint8_t*)0x7fff001fed9e = t304;
    *(uint8_t*)0x7fff001fed9d = t305;
    *(uint8_t*)0x7fff001fed9c = t306;
    *(uint8_t*)0x7fff001fed9b = t307;
    *(uint8_t*)0x7fff001fed9a = t308;
    *(uint8_t*)0x7fff001fed99 = t309;
    *(uint64_t*)0x7fff001fed98 = v5992;

    // 0x140ea256a: mov qword ptr [rbp - 0x18], r8
    *(uint8_t*)0x7fff001fee1f = t310;
    *(uint8_t*)0x7fff001fee1e = t311;
    *(uint8_t*)0x7fff001fee1d = t312;
    *(uint8_t*)0x7fff001fee1c = t313;
    *(uint8_t*)0x7fff001fee1b = t314;
    *(uint8_t*)0x7fff001fee1a = t315;
    *(uint8_t*)0x7fff001fee19 = t316;
    *(uint64_t*)0x7fff001fee18 = v6093;

    // 0x140ea2582: mov qword ptr [rbp - 0xb8], rcx
    *(uint64_t*)0x7fff001fed78 = v6114;

    // 0x140ea2596: mov qword ptr [rbp - 0x40], rdi
    *(uint64_t*)0x7fff001fedf0 = v6165;

    // 0x140ea25fc: mov qword ptr [rbp - 0x38], rdx
    *(uint64_t*)0x7fff001fedf8 = v6286;

    // 0x140ea2614: mov qword ptr [rbp - 0x70], rdx
    *(uint64_t*)0x7fff001fedc0 = v6319;

    // 0x140ea2630: mov qword ptr [rbp - 0x68], rsi
    *(uint64_t*)0x7fff001fedc8 = v6354;

    // 0x140ea2670: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v6435;

    // 0x140ea2689: mov qword ptr [rbp - 0x50], r8
    *(uint64_t*)0x7fff001fede0 = v6474;

    // 0x140ea2691: mov qword ptr [rbp - 0x60], rdi
    *(uint64_t*)0x7fff001fedd0 = v6489;

    // 0x140ea26b8: mov qword ptr [r8], rax
    *(uint64_t*)0x7fff001fee40 = v6529;

    // 0x140ea26bb: mov qword ptr [r8 + 8], rcx
    *(uint8_t*)0x7fff001fee4f = t317;
    *(uint8_t*)0x7fff001fee4e = t318;
    *(uint8_t*)0x7fff001fee4d = t319;
    *(uint8_t*)0x7fff001fee4c = t320;
    *(uint8_t*)0x7fff001fee4b = t321;
    *(uint8_t*)0x7fff001fee4a = t322;
    *(uint8_t*)0x7fff001fee49 = t323;
    *(uint64_t*)0x7fff001fee48 = v6519;

    // 0x140ea26ff: mov qword ptr [r8 + 0x30], rcx
    *(uint8_t*)0x7fff001fee77 = t324;
    *(uint8_t*)0x7fff001fee76 = t325;
    *(uint8_t*)0x7fff001fee75 = t326;
    *(uint8_t*)0x7fff001fee74 = t327;
    *(uint8_t*)0x7fff001fee73 = t328;
    *(uint8_t*)0x7fff001fee72 = t329;
    *(uint8_t*)0x7fff001fee71 = t330;
    *(uint64_t*)0x7fff001fee70 = v6610;

    // 0x140ea2749: mov qword ptr [r8 + 0xf0], rcx
    *(uint64_t*)0x7fff001fef30 = v6684;

    // 0x140ea2773: mov qword ptr [r8 + 0x128], rcx
    *(uint64_t*)0x7fff001fef68 = v6715;

    // 0x140ea279b: mov qword ptr [r8 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t331;
    *(uint8_t*)0x7fff001fefb6 = t332;
    *(uint8_t*)0x7fff001fefb5 = t333;
    *(uint8_t*)0x7fff001fefb4 = t334;
    *(uint8_t*)0x7fff001fefb3 = t335;
    *(uint8_t*)0x7fff001fefb2 = t336;
    *(uint8_t*)0x7fff001fefb1 = t337;
    *(uint64_t*)0x7fff001fefb0 = v6772;

    // 0x140ea27cd: mov qword ptr [r8 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v6831;

    // 0x140ea2807: mov qword ptr [r8 + 0x1a0], rcx
    *(uint64_t*)0x7fff001fefe0 = v6894;

    // 0x140ea2818: mov qword ptr [r8 + 0x1a8], rax
    *(uint64_t*)0x7fff001fefe8 = v6913;

    // 0x140ea2823: mov qword ptr [r8 + 0x1b0], rax
    *(uint8_t*)0x7fff001feff7 = t338;
    *(uint8_t*)0x7fff001feff6 = t339;
    *(uint8_t*)0x7fff001feff5 = t340;
    *(uint8_t*)0x7fff001feff4 = t341;
    *(uint8_t*)0x7fff001feff3 = t342;
    *(uint8_t*)0x7fff001feff2 = t343;
    *(uint8_t*)0x7fff001feff1 = t344;
    *(uint64_t*)0x7fff001feff0 = v6926;

    // 0x1404d6dec: push rbp
    *(uint8_t*)0x7fff001fee37 = t345;
    *(uint8_t*)0x7fff001fee36 = t346;
    *(uint8_t*)0x7fff001fee35 = t347;
    *(uint8_t*)0x7fff001fee34 = t348;
    *(uint8_t*)0x7fff001fee33 = t349;
    *(uint8_t*)0x7fff001fee32 = t350;
    *(uint8_t*)0x7fff001fee31 = t351;
    *(uint64_t*)0x7fff001fee30 = v7029;

    // 0x1404d6e21: cmp r15, rax
    *(bytes<0>*)<sym> = 0x1e32e9eba018cdcc;

    // 0x1404d6e34: cmp r15, rax
    *(bytes<0>*)<sym> = 0x4e78932c903ecb60;

    // 0x1404d6e4f: cmp r15, rax
    *(bytes<0>*)<sym> = 0x4e78932c903ecb5f;

    // 0x1404d6e55: mov byte ptr [rbp - 3], al
    *(uint8_t*)0x7fff001fee2d = 0x1;

    // 0x1404d6e95: mov qword ptr [rbp - 0x68], r9
    *(uint8_t*)0x7fff001fedcf = t352;
    *(uint8_t*)0x7fff001fedce = t353;
    *(uint8_t*)0x7fff001fedcd = t354;
    *(uint8_t*)0x7fff001fedcc = t355;
    *(uint8_t*)0x7fff001fedcb = t356;
    *(uint8_t*)0x7fff001fedca = t357;
    *(uint8_t*)0x7fff001fedc9 = t358;
    *(uint64_t*)0x7fff001fedc8 = v7056;

    // 0x1404d6ea2: mov qword ptr [rbp - 0x178], rcx
    *(uint8_t*)0x7fff001fecbf = t359;
    *(uint8_t*)0x7fff001fecbe = t360;
    *(uint8_t*)0x7fff001fecbd = t361;
    *(uint8_t*)0x7fff001fecbc = t362;
    *(uint8_t*)0x7fff001fecbb = t363;
    *(uint8_t*)0x7fff001fecba = t364;
    *(uint8_t*)0x7fff001fecb9 = t365;
    *(uint64_t*)0x7fff001fecb8 = v7201;

    // 0x1404d6ec0: cmp r15, rdx
    *(bytes<0>*)<sym> = 0xf8256970b030c5bd;

    // 0x1404d6ec3: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x1404d6ed4: cmp r15, rdx
    *(bytes<0>*)<sym> = 0xf8256970b030c5be;

    // 0x1404d6edb: mov qword ptr [rbp - 0x110], r12
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x7f;
    *(uint8_t*)0x7fff001fed24 = 0xff;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x1f;
    *(uint8_t*)0x7fff001fed21 = 0xee;
    *(uint64_t*)0x7fff001fed20 = v7019;

    // 0x1404d6ee6: mov qword ptr [rbp - 0xa8], rdx
    *(uint8_t*)0x7fff001fed8f = 0xb9;
    *(uint8_t*)0x7fff001fed8e = 0xda;
    *(uint8_t*)0x7fff001fed8d = 0x8f;
    *(uint8_t*)0x7fff001fed8c = 0x4e;
    *(uint8_t*)0x7fff001fed8b = 0xf0;
    *(uint8_t*)0x7fff001fed8a = 0xf;
    *(uint8_t*)0x7fff001fed89 = 0xd7;
    *(uint64_t*)0x7fff001fed88 = v7273;

    // 0x1404d6ef2: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fedc7 = t366;
    *(uint8_t*)0x7fff001fedc6 = t367;
    *(uint8_t*)0x7fff001fedc5 = t368;
    *(uint8_t*)0x7fff001fedc4 = t369;
    *(uint8_t*)0x7fff001fedc3 = t370;
    *(uint8_t*)0x7fff001fedc2 = t371;
    *(uint8_t*)0x7fff001fedc1 = t372;
    *(uint64_t*)0x7fff001fedc0 = v7286;

    // 0x1404d6efb: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x60;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x4;
    *(uint64_t*)0x7fff001fedb0 = v7299;

    // 0x1404d6f04: mov qword ptr [rbp - 0x170], rdx
    *(uint8_t*)0x7fff001fecc7 = t373;
    *(uint8_t*)0x7fff001fecc6 = t374;
    *(uint8_t*)0x7fff001fecc5 = t375;
    *(uint8_t*)0x7fff001fecc4 = t376;
    *(uint8_t*)0x7fff001fecc3 = t377;
    *(uint8_t*)0x7fff001fecc2 = t378;
    *(uint8_t*)0x7fff001fecc1 = t379;
    *(uint64_t*)0x7fff001fecc0 = v7312;

    // 0x1404d6f1b: mov qword ptr [rbp - 0x98], rdx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v7327;

    // 0x1404d6f2a: mov qword ptr [rbp - 0x180], rdx
    *(uint8_t*)0x7fff001fecb7 = t380;
    *(uint8_t*)0x7fff001fecb6 = t381;
    *(uint8_t*)0x7fff001fecb5 = t382;
    *(uint8_t*)0x7fff001fecb4 = t383;
    *(uint8_t*)0x7fff001fecb3 = t384;
    *(uint8_t*)0x7fff001fecb2 = t385;
    *(uint8_t*)0x7fff001fecb1 = t386;
    *(uint64_t*)0x7fff001fecb0 = v7340;

    // 0x1404d6f39: mov qword ptr [rbp - 0x188], rdx
    *(uint8_t*)0x7fff001fecaf = t387;
    *(uint8_t*)0x7fff001fecae = t388;
    *(uint8_t*)0x7fff001fecad = t389;
    *(uint8_t*)0x7fff001fecac = t390;
    *(uint8_t*)0x7fff001fecab = t391;
    *(uint8_t*)0x7fff001fecaa = t392;
    *(uint8_t*)0x7fff001feca9 = t393;
    *(uint64_t*)0x7fff001feca8 = v7353;

    // 0x1404d6f48: mov qword ptr [rbp - 0x190], rdx
    *(uint8_t*)0x7fff001feca7 = t394;
    *(uint8_t*)0x7fff001feca6 = t395;
    *(uint8_t*)0x7fff001feca5 = t396;
    *(uint8_t*)0x7fff001feca4 = t397;
    *(uint8_t*)0x7fff001feca3 = t398;
    *(uint8_t*)0x7fff001feca2 = t399;
    *(uint8_t*)0x7fff001feca1 = t400;
    *(uint64_t*)0x7fff001feca0 = v7366;

    // 0x1404d6f57: mov qword ptr [rbp - 0x198], rdx
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x0;
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x0;
    *(uint64_t*)0x7fff001fec98 = v7379;

    // 0x1404d6f66: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed97 = t401;
    *(uint8_t*)0x7fff001fed96 = t402;
    *(uint8_t*)0x7fff001fed95 = t403;
    *(uint8_t*)0x7fff001fed94 = t404;
    *(uint8_t*)0x7fff001fed93 = t405;
    *(uint8_t*)0x7fff001fed92 = t406;
    *(uint8_t*)0x7fff001fed91 = t407;
    *(uint64_t*)0x7fff001fed90 = v7392;

    // 0x1404d6f75: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = t408;
    *(uint8_t*)0x7fff001feda6 = t409;
    *(uint8_t*)0x7fff001feda5 = t410;
    *(uint8_t*)0x7fff001feda4 = t411;
    *(uint8_t*)0x7fff001feda3 = t412;
    *(uint8_t*)0x7fff001feda2 = t413;
    *(uint8_t*)0x7fff001feda1 = t414;
    *(uint64_t*)0x7fff001feda0 = v7405;

    // 0x1404d6f84: mov qword ptr [rbp - 0x1a8], rdx
    *(uint8_t*)0x7fff001fec8f = t415;
    *(uint8_t*)0x7fff001fec8e = t416;
    *(uint8_t*)0x7fff001fec8d = t417;
    *(uint8_t*)0x7fff001fec8c = t418;
    *(uint8_t*)0x7fff001fec8b = t419;
    *(uint8_t*)0x7fff001fec8a = t420;
    *(uint8_t*)0x7fff001fec89 = t421;
    *(uint64_t*)0x7fff001fec88 = v7418;

    // 0x1404d6f99: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v7433;

    // 0x1404d6fbe: mov qword ptr [rbp - 0x28], r8
    *(uint64_t*)0x7fff001fee08 = v7260;

    // 0x1404d6fe2: mov qword ptr [rbp - 0x48], rdi
    *(uint64_t*)0x7fff001fede8 = v7107;

    // 0x1404d7079: mov qword ptr [rbp - 0x1a0], r9
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x0;
    *(uint8_t*)0x7fff001fec94 = 0x1;
    *(uint8_t*)0x7fff001fec93 = 0x40;
    *(uint8_t*)0x7fff001fec92 = 0x0;
    *(uint8_t*)0x7fff001fec91 = 0x3d;
    *(uint64_t*)0x7fff001fec90 = v7325;

    // 0x1404d70b7: mov qword ptr [rcx + rax], rdx
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x1b;
    *(uint8_t*)0x7fff001ff009 = 0x8;
    *(uint64_t*)0x7fff001ff008 = v7764;

    // 0x1404d70fb: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v7841;

    // 0x1404d711c: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v7879;

    // 0x1404d713d: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v7917;

    // 0x1404d71dd: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fedaf = t422;
    *(uint8_t*)0x7fff001fedae = t423;
    *(uint8_t*)0x7fff001fedad = t424;
    *(uint8_t*)0x7fff001fedac = t425;
    *(uint8_t*)0x7fff001fedab = t426;
    *(uint8_t*)0x7fff001fedaa = t427;
    *(uint8_t*)0x7fff001feda9 = t428;
    *(uint64_t*)0x7fff001feda8 = v8027;

    // 0x1404d7209: mov qword ptr [rbp - 0x168], rdi
    *(uint8_t*)0x7fff001feccf = t429;
    *(uint8_t*)0x7fff001fecce = t430;
    *(uint8_t*)0x7fff001feccd = t431;
    *(uint8_t*)0x7fff001feccc = t432;
    *(uint8_t*)0x7fff001feccb = t433;
    *(uint8_t*)0x7fff001fecca = t434;
    *(uint8_t*)0x7fff001fecc9 = t435;
    *(uint64_t*)0x7fff001fecc8 = v8142;

    // 0x1404d722a: mov qword ptr [rbp - 0x160], rax
    *(uint8_t*)0x7fff001fecd7 = t436;
    *(uint8_t*)0x7fff001fecd6 = t437;
    *(uint8_t*)0x7fff001fecd5 = t438;
    *(uint8_t*)0x7fff001fecd4 = t439;
    *(uint8_t*)0x7fff001fecd3 = t440;
    *(uint8_t*)0x7fff001fecd2 = t441;
    *(uint8_t*)0x7fff001fecd1 = t442;
    *(uint64_t*)0x7fff001fecd0 = v8180;

    // 0x1404d726d: mov qword ptr [rbp - 0x158], rax
    *(uint8_t*)0x7fff001fecdf = t443;
    *(uint8_t*)0x7fff001fecde = t444;
    *(uint8_t*)0x7fff001fecdd = t445;
    *(uint8_t*)0x7fff001fecdc = t446;
    *(uint8_t*)0x7fff001fecdb = t447;
    *(uint8_t*)0x7fff001fecda = t448;
    *(uint8_t*)0x7fff001fecd9 = t449;
    *(uint64_t*)0x7fff001fecd8 = v8258;

    // 0x1404d7274: mov qword ptr [rbp - 0x60], r11
    *(uint64_t*)0x7fff001fedd0 = v7086;

    // 0x1404d727c: mov qword ptr [rbp - 0x40], r12
    *(uint64_t*)0x7fff001fedf0 = v8289;

    // 0x1404d7288: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v8306;

    // 0x1404d7294: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v8323;

    // 0x1404d72a0: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v8340;

    // 0x1404d72a8: mov qword ptr [rbp - 0x38], r8
    *(uint64_t*)0x7fff001fedf8 = v8355;

    // 0x1404d72b5: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v8374;

    // 0x1404d72cc: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v8412;

    // 0x1404d740a: mov qword ptr [rbp - 0x78], r8
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x1;
    *(uint8_t*)0x7fff001fedbb = 0x40;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x3d;
    *(uint64_t*)0x7fff001fedb8 = v8753;

    // 0x1404d7416: mov qword ptr [rbp - 0x118], r8
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x1;
    *(uint8_t*)0x7fff001fed1b = 0x40;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x3d;
    *(uint64_t*)0x7fff001fed18 = v8768;

    // 0x1404d7425: mov qword ptr [rbp - 0x140], r8
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x1;
    *(uint8_t*)0x7fff001fecf3 = 0x40;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x3d;
    *(uint64_t*)0x7fff001fecf0 = v8783;

    // 0x1404d7437: mov qword ptr [rbp - 0x128], rbx
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v8800;

    // 0x1404d7446: mov qword ptr [rbp - 0x100], r14
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v8820;

    // 0x1404d745e: mov qword ptr [rbp - 0x108], rbx
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v8844;

    // 0x1404d7470: mov qword ptr [rbp - 0x18], r14
    *(uint64_t*)0x7fff001fee18 = v8863;

    // 0x1404d747c: mov qword ptr [rbp - 0x10], rbx
    *(uint64_t*)0x7fff001fee20 = v8884;

    // 0x1404d748d: mov qword ptr [rbp - 0x20], rbx
    *(uint64_t*)0x7fff001fee10 = v8903;

    // 0x1404d749f: mov qword ptr [rbp - 0x120], r12
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v8922;

    // 0x1404d74b3: mov qword ptr [rbp - 0xf8], r14
    *(uint8_t*)0x7fff001fed3f = 0x8e;
    *(uint8_t*)0x7fff001fed3e = 0xf7;
    *(uint8_t*)0x7fff001fed3d = 0xf0;
    *(uint8_t*)0x7fff001fed3c = 0x36;
    *(uint8_t*)0x7fff001fed3b = 0x14;
    *(uint8_t*)0x7fff001fed3a = 0x1e;
    *(uint8_t*)0x7fff001fed39 = 0x47;
    *(uint64_t*)0x7fff001fed38 = v8941;

    // 0x1404d74cf: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v8968;

    // 0x1404d74ea: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v9001;

    // 0x1404d74f7: mov qword ptr [rbp - 0xe0], r12
    *(uint8_t*)0x7fff001fed57 = 0xaa;
    *(uint8_t*)0x7fff001fed56 = 0x7c;
    *(uint8_t*)0x7fff001fed55 = 0xd6;
    *(uint8_t*)0x7fff001fed54 = 0x45;
    *(uint8_t*)0x7fff001fed53 = 0xfe;
    *(uint8_t*)0x7fff001fed52 = 0x54;
    *(uint8_t*)0x7fff001fed51 = 0xd1;
    *(uint64_t*)0x7fff001fed50 = v9018;

    // 0x1404d7505: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = 0xaa;
    *(uint8_t*)0x7fff001fed46 = 0x7c;
    *(uint8_t*)0x7fff001fed45 = 0xd6;
    *(uint8_t*)0x7fff001fed44 = 0x47;
    *(uint8_t*)0x7fff001fed43 = 0x3e;
    *(uint8_t*)0x7fff001fed42 = 0x55;
    *(uint8_t*)0x7fff001fed41 = 0xf;
    *(uint64_t*)0x7fff001fed40 = v9039;

    // 0x1404d750f: mov qword ptr [rbp - 0x150], rdx
    *(uint8_t*)0x7fff001fece7 = 0xa7;
    *(uint8_t*)0x7fff001fece6 = 0x7;
    *(uint8_t*)0x7fff001fece5 = 0x50;
    *(uint8_t*)0x7fff001fece4 = 0xe2;
    *(uint8_t*)0x7fff001fece3 = 0xbf;
    *(uint8_t*)0x7fff001fece2 = 0x34;
    *(uint8_t*)0x7fff001fece1 = 0x9;
    *(uint64_t*)0x7fff001fece0 = v9058;

    // 0x1404d7561: cmp r8, rax
    *(bytes<0>*)<sym> = 0x4bc9de5f309e651a;

    // 0x1404d7571: mov qword ptr [rbp - 0x148], rax
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v9172;

    // 0x1404d75ae: mov qword ptr [rbp - 0x138], rdi
    *(uint8_t*)0x7fff001fecff = t450;
    *(uint8_t*)0x7fff001fecfe = t451;
    *(uint8_t*)0x7fff001fecfd = t452;
    *(uint8_t*)0x7fff001fecfc = t453;
    *(uint8_t*)0x7fff001fecfb = t454;
    *(uint8_t*)0x7fff001fecfa = t455;
    *(uint8_t*)0x7fff001fecf9 = t456;
    *(uint64_t*)0x7fff001fecf8 = v9243;

    // 0x1404d7695: mov byte ptr [rbp - 2], al
    *(uint8_t*)0x7fff001fee2e = 0x2;

    // 0x1404d769e: mov qword ptr [rbp - 0xd8], r15
    *(uint8_t*)0x7fff001fed5f = 0xd;
    *(uint8_t*)0x7fff001fed5e = 0x1d;
    *(uint8_t*)0x7fff001fed5d = 0x41;
    *(uint8_t*)0x7fff001fed5c = 0x4d;
    *(uint8_t*)0x7fff001fed5b = 0x4c;
    *(uint8_t*)0x7fff001fed5a = 0x9b;
    *(uint8_t*)0x7fff001fed59 = 0xff;
    *(uint64_t*)0x7fff001fed58 = v7058;

    // 0x1404d76bc: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v9555;

    // 0x1404d76c7: mov qword ptr [rbp - 0xc8], rdx
    *(uint8_t*)0x7fff001fed6f = 0xdb;
    *(uint8_t*)0x7fff001fed6e = 0xc7;
    *(uint8_t*)0x7fff001fed6d = 0xff;
    *(uint8_t*)0x7fff001fed6c = 0x7f;
    *(uint8_t*)0x7fff001fed6b = 0xff;
    *(uint8_t*)0x7fff001fed6a = 0xf7;
    *(uint8_t*)0x7fff001fed69 = 0x3b;
    *(uint64_t*)0x7fff001fed68 = v9572;

    // 0x1404d7715: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = 0xb0;
    *(uint8_t*)0x7fff001fed76 = 0xfe;
    *(uint8_t*)0x7fff001fed75 = 0x29;
    *(uint8_t*)0x7fff001fed74 = 0x67;
    *(uint8_t*)0x7fff001fed73 = 0xb0;
    *(uint8_t*)0x7fff001fed72 = 0x8;
    *(uint8_t*)0x7fff001fed71 = 0xe5;
    *(uint64_t*)0x7fff001fed70 = v9668;

    // 0x1404d774f: mov qword ptr [rbp - 0x40], rdi
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v9732;

    // 0x1404d7840: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v10020;

    // 0x1404d788f: cmp r15, rax
    *(bytes<0>*)<sym> = 0x9d457d1f8b79155b;

    // 0x1404d78d4: mov qword ptr [rbp - 0x60], r9
    *(uint8_t*)0x7fff001fedd7 = 0xac;
    *(uint8_t*)0x7fff001fedd6 = 0x13;
    *(uint8_t*)0x7fff001fedd5 = 0xd1;
    *(uint8_t*)0x7fff001fedd4 = 0x5c;
    *(uint8_t*)0x7fff001fedd3 = 0xbf;
    *(uint8_t*)0x7fff001fedd2 = 0x2;
    *(uint8_t*)0x7fff001fedd1 = 0x2b;
    *(uint64_t*)0x7fff001fedd0 = v10196;

    // 0x1404d790c: mov qword ptr [rbp - 0xd0], r15
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v10178;

    // 0x1404d7916: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0xbe;
    *(uint8_t*)0x7fff001fedee = 0x6a;
    *(uint8_t*)0x7fff001feded = 0xb;
    *(uint8_t*)0x7fff001fedec = 0x5b;
    *(uint8_t*)0x7fff001fedeb = 0xb9;
    *(uint8_t*)0x7fff001fedea = 0x83;
    *(uint8_t*)0x7fff001fede9 = 0x52;
    *(uint64_t*)0x7fff001fede8 = v10297;

    // 0x1404d792f: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = t457;
    *(uint8_t*)0x7fff001fed7e = t458;
    *(uint8_t*)0x7fff001fed7d = t459;
    *(uint8_t*)0x7fff001fed7c = t460;
    *(uint8_t*)0x7fff001fed7b = t461;
    *(uint8_t*)0x7fff001fed7a = t462;
    *(uint8_t*)0x7fff001fed79 = t463;
    *(uint64_t*)0x7fff001fed78 = v10325;

    // 0x1404d7998: mov qword ptr [rbp - 0x30], rdi
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v10459;

    // 0x1404d79a3: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = t464;
    *(uint8_t*)0x7fff001fedc6 = t465;
    *(uint8_t*)0x7fff001fedc5 = t466;
    *(uint8_t*)0x7fff001fedc4 = t467;
    *(uint8_t*)0x7fff001fedc3 = t468;
    *(uint8_t*)0x7fff001fedc2 = t469;
    *(uint8_t*)0x7fff001fedc1 = t470;
    *(uint64_t*)0x7fff001fedc0 = v10481;

    // 0x1404d79b3: mov qword ptr [rbp - 0x58], r10
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v10511;

    // 0x1404d79eb: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x60;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x4;
    *(uint64_t*)0x7fff001fee20 = v10589;

    // 0x1404d7ab4: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t471;
    *(uint8_t*)0x7fff001fee1e = t472;
    *(uint8_t*)0x7fff001fee1d = t473;
    *(uint8_t*)0x7fff001fee1c = t474;
    *(uint8_t*)0x7fff001fee1b = t475;
    *(uint8_t*)0x7fff001fee1a = t476;
    *(uint8_t*)0x7fff001fee19 = t477;
    *(uint64_t*)0x7fff001fee18 = v10801;

    // 0x1404d7b3d: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = t478;
    *(uint8_t*)0x7fff001fee16 = t479;
    *(uint8_t*)0x7fff001fee15 = t480;
    *(uint8_t*)0x7fff001fee14 = t481;
    *(uint8_t*)0x7fff001fee13 = t482;
    *(uint8_t*)0x7fff001fee12 = t483;
    *(uint8_t*)0x7fff001fee11 = t484;
    *(uint64_t*)0x7fff001fee10 = v10954;

    // 0x1404d7c49: mov qword ptr [r12], rax
    *(uint8_t*)0x7fff001fee47 = 0xbe;
    *(uint8_t*)0x7fff001fee46 = 0x6a;
    *(uint8_t*)0x7fff001fee45 = 0xb;
    *(uint8_t*)0x7fff001fee44 = 0x5b;
    *(uint8_t*)0x7fff001fee43 = 0xb9;
    *(uint8_t*)0x7fff001fee42 = 0x83;
    *(uint8_t*)0x7fff001fee41 = 0x52;
    *(uint64_t*)0x7fff001fee40 = v11199;

    // 0x1404d7c51: mov qword ptr [r12 + 8], rax
    *(uint8_t*)0x7fff001fee4f = t485;
    *(uint8_t*)0x7fff001fee4e = t486;
    *(uint8_t*)0x7fff001fee4d = t487;
    *(uint8_t*)0x7fff001fee4c = t488;
    *(uint8_t*)0x7fff001fee4b = t489;
    *(uint8_t*)0x7fff001fee4a = t490;
    *(uint8_t*)0x7fff001fee49 = t491;
    *(uint64_t*)0x7fff001fee48 = v11212;

    // 0x1404d7c56: mov qword ptr [r12 + 0x30], r10
    *(uint8_t*)0x7fff001fee77 = t492;
    *(uint8_t*)0x7fff001fee76 = t493;
    *(uint8_t*)0x7fff001fee75 = t494;
    *(uint8_t*)0x7fff001fee74 = t495;
    *(uint8_t*)0x7fff001fee73 = t496;
    *(uint8_t*)0x7fff001fee72 = t497;
    *(uint8_t*)0x7fff001fee71 = t498;
    *(uint64_t*)0x7fff001fee70 = v10565;

    // 0x1404d7c5f: mov qword ptr [r12 + 0x48], rax
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x60;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x4;
    *(uint64_t*)0x7fff001fee88 = v11236;

    // 0x1404d7c64: mov qword ptr [r12 + 0x50], rcx
    *(uint8_t*)0x7fff001fee97 = 0x55;
    *(uint8_t*)0x7fff001fee96 = 0x83;
    *(uint8_t*)0x7fff001fee95 = 0x29;
    *(uint8_t*)0x7fff001fee94 = 0xba;
    *(uint8_t*)0x7fff001fee93 = 0x1;
    *(uint8_t*)0x7fff001fee92 = 0xab;
    *(uint8_t*)0x7fff001fee91 = 0x2e;
    *(uint64_t*)0x7fff001fee90 = v10723;

    // 0x1404d7c6d: mov qword ptr [r12 + 0x88], rax
    *(uint8_t*)0x7fff001feecf = t499;
    *(uint8_t*)0x7fff001feece = t500;
    *(uint8_t*)0x7fff001feecd = t501;
    *(uint8_t*)0x7fff001feecc = t502;
    *(uint8_t*)0x7fff001feecb = t503;
    *(uint8_t*)0x7fff001feeca = t504;
    *(uint8_t*)0x7fff001feec9 = t505;
    *(uint64_t*)0x7fff001feec8 = v11260;

    // 0x1404d7c75: mov qword ptr [r12 + 0xf0], r11
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v10930;

    // 0x1404d7c81: mov qword ptr [r12 + 0xf8], rax
    *(uint8_t*)0x7fff001fef3f = t506;
    *(uint8_t*)0x7fff001fef3e = t507;
    *(uint8_t*)0x7fff001fef3d = t508;
    *(uint8_t*)0x7fff001fef3c = t509;
    *(uint8_t*)0x7fff001fef3b = t510;
    *(uint8_t*)0x7fff001fef3a = t511;
    *(uint8_t*)0x7fff001fef39 = t512;
    *(uint64_t*)0x7fff001fef38 = v11284;

    // 0x1404d7c89: mov qword ptr [r12 + 0x100], rsi
    *(uint8_t*)0x7fff001fef47 = t513;
    *(uint8_t*)0x7fff001fef46 = t514;
    *(uint8_t*)0x7fff001fef45 = t515;
    *(uint8_t*)0x7fff001fef44 = t516;
    *(uint8_t*)0x7fff001fef43 = t517;
    *(uint8_t*)0x7fff001fef42 = t518;
    *(uint8_t*)0x7fff001fef41 = t519;
    *(uint64_t*)0x7fff001fef40 = v11032;

    // 0x1404d7c91: mov qword ptr [r12 + 0x120], r8
    *(uint8_t*)0x7fff001fef67 = t520;
    *(uint8_t*)0x7fff001fef66 = t521;
    *(uint8_t*)0x7fff001fef65 = t522;
    *(uint8_t*)0x7fff001fef64 = t523;
    *(uint8_t*)0x7fff001fef63 = t524;
    *(uint8_t*)0x7fff001fef62 = t525;
    *(uint8_t*)0x7fff001fef61 = t526;
    *(uint64_t*)0x7fff001fef60 = v11086;

    // 0x1404d7c99: mov qword ptr [r12 + 0x128], rbx
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = v11169;

    // 0x1404d7cad: movzx eax, cl
    *(bytes<0>*)<sym> = t527;
    *(bytes<0>*)<sym> = t528;

    // 0x1404d7cf7: mov qword ptr [r12 + 0x150], rax
    *(uint8_t*)0x7fff001fef97 = t529;
    *(uint8_t*)0x7fff001fef96 = t530;
    *(uint8_t*)0x7fff001fef95 = t531;
    *(uint8_t*)0x7fff001fef94 = t532;
    *(uint8_t*)0x7fff001fef93 = t533;
    *(uint8_t*)0x7fff001fef92 = t534;
    *(uint8_t*)0x7fff001fef91 = t535;
    *(uint64_t*)0x7fff001fef90 = v11411;

    // 0x1404d7d62: mov qword ptr [r12 + 0x158], r8
    *(uint8_t*)0x7fff001fef9f = t536;
    *(uint8_t*)0x7fff001fef9e = t537;
    *(uint8_t*)0x7fff001fef9d = t538;
    *(uint8_t*)0x7fff001fef9c = t539;
    *(uint8_t*)0x7fff001fef9b = t540;
    *(uint8_t*)0x7fff001fef9a = t541;
    *(uint8_t*)0x7fff001fef99 = t542;
    *(uint64_t*)0x7fff001fef98 = v11516;

    // 0x1404d7da4: cmp rax, rsi
    *(bytes<0>*)<sym> = v11550;

    // 0x1404d7da7: adc r8d, r15d
    *(bytes<0>*)<sym> = t543;

    // 0x1404d7e2f: mov qword ptr [r12 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x2a;
    *(uint64_t*)0x7fff001fefb0 = v11779;

    // 0x1404d7e8d: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = 0x8f;
    *(uint8_t*)0x7fff001fefde = 0xc;
    *(uint8_t*)0x7fff001fefdd = 0x72;
    *(uint8_t*)0x7fff001fefdc = 0x22;
    *(uint8_t*)0x7fff001fefdb = 0x9e;
    *(uint8_t*)0x7fff001fefda = 0x8;
    *(uint8_t*)0x7fff001fefd9 = 0xad;
    *(uint64_t*)0x7fff001fefd8 = v11876;

    // 0x1404d7eaf: mov qword ptr [r12 + 0x1a0], rcx
    *(uint64_t*)0x7fff001fefe0 = v11906;

    // 0x1404d7ee7: mov qword ptr [r12 + 0x1a8], rcx
    *(uint64_t*)0x7fff001fefe8 = v11959;

    // 0x14041246c: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x41;
    *(uint8_t*)0x7fff001fee39 = 0x24;
    *(uint64_t*)0x7fff001fee38 = 0x140412471;

    // 0x140412479: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x41;
    *(uint8_t*)0x7fff001feff9 = 0x24;
    *(uint64_t*)0x7fff001feff8 = 0x14041247d;

    // 0x1401b087e: push rsi
    *(uint8_t*)0x7fff001feff7 = t544;
    *(uint8_t*)0x7fff001feff6 = t545;
    *(uint8_t*)0x7fff001feff5 = t546;
    *(uint8_t*)0x7fff001feff4 = t547;
    *(uint8_t*)0x7fff001feff3 = t548;
    *(uint8_t*)0x7fff001feff2 = t549;
    *(uint8_t*)0x7fff001feff1 = t550;
    *(uint64_t*)0x7fff001feff0 = v12206;

    // 0x1401b087f: push rdi
    *(uint8_t*)0x7fff001fefef = t551;
    *(uint8_t*)0x7fff001fefee = t552;
    *(uint8_t*)0x7fff001fefed = t553;
    *(uint8_t*)0x7fff001fefec = t554;
    *(uint8_t*)0x7fff001fefeb = t555;
    *(uint8_t*)0x7fff001fefea = t556;
    *(uint8_t*)0x7fff001fefe9 = t557;
    *(uint64_t*)0x7fff001fefe8 = v12238;

    // 0x1401b0880: push rbx
    *(uint8_t*)0x7fff001fefe7 = t558;
    *(uint8_t*)0x7fff001fefe6 = t559;
    *(uint8_t*)0x7fff001fefe5 = t560;
    *(uint8_t*)0x7fff001fefe4 = t561;
    *(uint8_t*)0x7fff001fefe3 = t562;
    *(uint8_t*)0x7fff001fefe2 = t563;
    *(uint8_t*)0x7fff001fefe1 = t564;
    *(uint64_t*)0x7fff001fefe0 = v12236;

    // 0x1401b090a: call r9
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x1;
    *(uint8_t*)0x7fff001fefbb = 0x40;
    *(uint8_t*)0x7fff001fefba = 0x1b;
    *(uint8_t*)0x7fff001fefb9 = 0x9;
    *(uint64_t*)0x7fff001fefb8 = 0x1401b090d;

    // 0x8f704458a60cdb32: add byte ptr [rax], al
    *(uint8_t*)0x0 = t565;
    *(uint8_t*)0x0 = t565;

    // 0x8f704458a60cdb34: add byte ptr [rax], al
    *(uint8_t*)0x0 = t566;
    *(uint8_t*)0x0 = t566;

    // 0x8f704458a60cdb36: add byte ptr [rax], al
    *(uint8_t*)0x0 = t567;
    *(uint8_t*)0x0 = t567;

    // 0x8f704458a60cdb38: add byte ptr [rax], al
    *(uint8_t*)0x0 = t568;
    *(uint8_t*)0x0 = t568;

    // 0x8f704458a60cdb3a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t569;
    *(uint8_t*)0x0 = t569;

    // 0x8f704458a60cdb3c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t570;
    *(uint8_t*)0x0 = t570;

    // 0x8f704458a60cdb3e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t571;
    *(uint8_t*)0x0 = t571;

    // 0x8f704458a60cdb40: add byte ptr [rax], al
    *(uint8_t*)0x0 = t572;
    *(uint8_t*)0x0 = t572;

    // 0x8f704458a60cdb42: add byte ptr [rax], al
    *(uint8_t*)0x0 = t573;
    *(uint8_t*)0x0 = t573;

    // 0x8f704458a60cdb44: add byte ptr [rax], al
    *(uint8_t*)0x0 = t574;
    *(uint8_t*)0x0 = t574;

    // 0x8f704458a60cdb46: add byte ptr [rax], al
    *(uint8_t*)0x0 = t575;
    *(uint8_t*)0x0 = t575;

    // 0x8f704458a60cdb48: add byte ptr [rax], al
    *(uint8_t*)0x0 = t576;
    *(uint8_t*)0x0 = t576;

    // 0x8f704458a60cdb4a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t577;
    *(uint8_t*)0x0 = t577;

    // 0x8f704458a60cdb4c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t578;
    *(uint8_t*)0x0 = t578;

    // 0x8f704458a60cdb4e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t579;
    *(uint8_t*)0x0 = t579;

    // 0x8f704458a60cdb50: add byte ptr [rax], al
    *(uint8_t*)0x0 = t580;
    *(uint8_t*)0x0 = t580;

    // 0x8f704458a60cdb52: add byte ptr [rax], al
    *(uint8_t*)0x0 = t581;
    *(uint8_t*)0x0 = t581;

    // 0x8f704458a60cdb54: add byte ptr [rax], al
    *(uint8_t*)0x0 = t582;
    *(uint8_t*)0x0 = t582;

    // 0x8f704458a60cdb56: add byte ptr [rax], al
    *(uint8_t*)0x0 = t583;
    *(uint8_t*)0x0 = t583;

    // 0x8f704458a60cdb58: add byte ptr [rax], al
    *(uint8_t*)0x0 = t584;
    *(uint8_t*)0x0 = t584;

    // 0x8f704458a60cdb5a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t585;
    *(uint8_t*)0x0 = t585;

    // 0x8f704458a60cdb5c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t586;
    *(uint8_t*)0x0 = t586;

    // 0x8f704458a60cdb5e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t587;
    *(uint8_t*)0x0 = t587;

    // 0x8f704458a60cdb60: add byte ptr [rax], al
    *(uint8_t*)0x0 = t588;
    *(uint8_t*)0x0 = t588;

    // 0x8f704458a60cdb62: add byte ptr [rax], al
    *(uint8_t*)0x0 = t589;
    *(uint8_t*)0x0 = t589;

    // 0x8f704458a60cdb64: add byte ptr [rax], al
    *(uint8_t*)0x0 = t590;
    *(uint8_t*)0x0 = t590;

    // 0x8f704458a60cdb66: add byte ptr [rax], al
    *(uint8_t*)0x0 = t591;
    *(uint8_t*)0x0 = t591;

    // 0x8f704458a60cdb68: add byte ptr [rax], al
    *(uint8_t*)0x0 = t592;
    *(uint8_t*)0x0 = t592;

    // 0x8f704458a60cdb6a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t593;
    *(uint8_t*)0x0 = t593;

    // 0x8f704458a60cdb6c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t594;
    *(uint8_t*)0x0 = t594;

    // 0x8f704458a60cdb6e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t595;
    *(uint8_t*)0x0 = t595;

    // 0x8f704458a60cdb70: add byte ptr [rax], al
    *(uint8_t*)0x0 = t596;
    *(uint8_t*)0x0 = t596;

    // 0x8f704458a60cdb72: add byte ptr [rax], al
    *(uint8_t*)0x0 = t597;
    *(uint8_t*)0x0 = t597;

    // 0x8f704458a60cdb74: add byte ptr [rax], al
    *(uint8_t*)0x0 = t598;
    *(uint8_t*)0x0 = t598;

    // 0x8f704458a60cdb76: add byte ptr [rax], al
    *(uint8_t*)0x0 = t599;
    *(uint8_t*)0x0 = t599;

    // 0x8f704458a60cdb78: add byte ptr [rax], al
    *(uint8_t*)0x0 = t600;
    *(uint8_t*)0x0 = t600;

    // 0x8f704458a60cdb7a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t601;
    *(uint8_t*)0x0 = t601;

    // 0x8f704458a60cdb7c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t602;
    *(uint8_t*)0x0 = t602;

    // 0x8f704458a60cdb7e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t603;
    *(uint8_t*)0x0 = t603;

    // 0x8f704458a60cdb80: add byte ptr [rax], al
    *(uint8_t*)0x0 = t604;
    *(uint8_t*)0x0 = t604;

    // 0x8f704458a60cdb82: add byte ptr [rax], al
    *(uint8_t*)0x0 = t605;
    *(uint8_t*)0x0 = t605;
```
