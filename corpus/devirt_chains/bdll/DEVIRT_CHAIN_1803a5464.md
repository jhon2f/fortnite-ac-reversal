# Devirtualized pseudocode — chain bdll_1803a5464

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803a5464` |
| seed | `0x205c328263c04d39` |
| insns_emulated | `1209` |
| expected_insns | `1038` |
| halt_reason | `cpu_fault=1 (disasm='div r11' va=0x18000fc0a)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x18000fc0a` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1070 |
| raw mem_writes | 1580 |
| stmts after lifting | 2650 |
| constant-only writes before fold | 1612 |
| constant-only writes after fold  | 1612 |
| byte-stores coalesced | 161 |
| stmts killed by DCE | 932 |
| CSE duplicate RHS avoided | 46 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.07 |

## Final register state (meta.final_regs)

```
   rax = 0xffffffffffffffff
   rcx = 0x1
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fee40
   rip = 0x18000fc0a
```

## CSE common sub-expressions

```
    t1 = (v3064 + v3379)
    t2 = (v3066 + v3419)
    t3 = (v3068 + v3479)
    t4 = zext<?>(v3960)
    t5 = zext<?>(v3963)
    t6 = zext<?>(v3973)
    t7 = zext<?>(v3976)
    t8 = (v4002 >> 0x18)
    t9 = zext<?>(v4011)
   t10 = zext<?>(v4014)
   t11 = zext<?>(v4047)
   t12 = zext<?>(v4056)
   t13 = (v4048 << 0x18)
   t14 = (v3977 | v4064)
   t15 = (v4087 >> 0x30)
   t16 = zext<?>(v4096)
   t17 = (v4160 & v4071)
   t18 = (v4152 << 0x30)
   t19 = (v4162 | v4169)
   t20 = -(v3958)
   t21 = (v5165 * v3025)
   t22 = (v5173 ^ v5171)
   t23 = (v5175 * v5171)
   t24 = (v5186 >> 0x3c)
   t25 = (v5195 >> 0x20)
   t26 = (v5197 >> (zext<64>(extract<7:0>(v5188)) & 0x3f))
   t27 = (v5204 ^ v5182)
   t28 = (v5220 ^ v5218)
   t29 = (v5222 * v5218)
   t30 = (v5233 >> 0x3c)
   t31 = (v5242 >> 0x20)
   t32 = (v5244 >> (zext<64>(extract<7:0>(v5235)) & 0x3f))
   t33 = (v5211 * v5171)
   t34 = (v5251 ^ v5229)
   t35 = (v5262 * v5218)
   t36 = (v5258 ^ v5269)
   t37 = (v5282 ^ v5280)
   t38 = (v5284 * v5280)
   t39 = (v5295 >> 0x3c)
   t40 = (v5304 >> 0x20)
   t41 = (v5306 >> (zext<64>(extract<7:0>(v5297)) & 0x3f))
   t42 = (v5320 ^ v5273)
   t43 = (v5313 ^ v5291)
   t44 = (v5342 * v5280)
   t45 = (v5349 ^ v5269)
   t46 = (v5360 ^ v5353)
   t47 = (v5444 | v5362)
   t48 = concat(0x66d63cb6b66868, ((v5451 == 1) ? 0x1 : 0x0))
   t49 = (v5464 ^ v5462)
   t50 = (v5466 * v5462)
   t51 = (v5477 >> 0x3c)
   t52 = (v5486 >> 0x20)
   t53 = (v5488 >> (zext<64>(extract<7:0>(v5479)) & 0x3f))
   t54 = (v5495 ^ v5473)
   t55 = (v5502 * v5462)
   t56 = (v5509 ^ v5269)
   t57 = (v5520 ^ v5513)
   t58 = concat(0x0, ((v5527 == 1) ? 0x1 : 0x0))
   t59 = (v5167 ^ v5555)
   t60 = (v5557 * v5555)
   t61 = (v5568 >> 0x3c)
   t62 = (v5577 >> 0x20)
   t63 = (v5579 >> (zext<64>(extract<7:0>(v5570)) & 0x3f))
   t64 = (v5586 ^ v5564)
   t65 = (v5593 * v5555)
   t66 = (v5600 ^ v5269)
   t67 = (v5640 + v5632)
   t68 = (v5522 | v5362)
   t69 = (v6151 | v5322)
   t70 = concat(0x4ed7d94d2fb6b4, ((v6192 == 0) ? 0x1 : 0x0))
   t71 = concat(0x4ed7d94d2fb6b4, (((v6192 == 0) ? 0x1 : 0x0) | 0x1))
   t72 = concat(0x4ed7d94d2fb6b4, ((((v6192 == 0) ? 0x1 : 0x0) | 0x1) & 0xe7))
   t73 = zext<?>(v6211)
   t74 = (v6221 * v6214)
   t75 = (v6227 + v6223)
   t76 = (v6237 * v6390)
   t77 = (v6407 + v6390)
   t78 = (v6426 - v6419)
   t79 = (v6409 - v6419)
   t80 = (v6516 - v6587)
   t81 = (v6680 << 0x2a)
   t82 = (v6682 + v3012)
   t83 = (v6697 * v6689)
   t84 = (v6699 + v6533)
   t85 = (v6725 * v6689)
   t86 = (v6727 + v6759)
   t87 = -(v6835)
   t88 = -(v6881)
   t89 = (v6883 & v6868)
   t90 = (v6835 >> 0x25)
   t91 = zext<?>(v6930)
   t92 = zext<?>(v6939)
   t93 = (v6900 & v6868)
   t94 = zext<?>(v6963)
   t95 = (v6964 << 0x25)
   t96 = (v6989 | v6948)
   t97 = (v7005 ^ v7003)
   t98 = (v7007 * v7003)
   t99 = (v7018 >> 0x3c)
  t100 = (v7027 >> 0x20)
  t101 = (v7029 >> (zext<64>(extract<7:0>(v7020)) & 0x3f))
  t102 = (v7036 ^ v7014)
  t103 = (v7060 * v7003)
  t104 = (v7073 ^ v7071)
  t105 = (v7075 * v7071)
  t106 = (v7086 >> 0x3c)
  t107 = (v7095 >> 0x20)
  t108 = (v7097 >> (zext<64>(extract<7:0>(v7088)) & 0x3f))
  t109 = (v7104 ^ v7082)
  t110 = (v7111 * v7071)
  t111 = (v7118 ^ v7067)
  t112 = (v7129 ^ v7122)
  t113 = (v7140 ^ v7138)
  t114 = (v7142 * v7138)
  t115 = (v7153 >> 0x3c)
  t116 = (v7162 >> 0x20)
  t117 = (v7164 >> (zext<64>(extract<7:0>(v7155)) & 0x3f))
  t118 = (v7171 ^ v7149)
  t119 = (v7178 * v7138)
  t120 = (v7185 ^ v7067)
  t121 = (v7196 ^ v7189)
  t122 = (v6996 ^ v7205)
  t123 = (v7207 * v7205)
  t124 = (v7218 >> 0x3c)
  t125 = (v7227 >> 0x20)
  t126 = (v7229 >> (zext<64>(extract<7:0>(v7220)) & 0x3f))
  t127 = (v7198 | v7131)
  t128 = (v7236 ^ v7214)
  t129 = (v7250 * v7205)
  t130 = (v7257 ^ v7067)
  t131 = (v7268 ^ v7261)
  t132 = (v7270 | v7243)
  t133 = concat(0x0, ((v7289 == 0) ? 0x1 : 0x0))
  t134 = (v7419 & 0xffffffffffffff00)
  t135 = (v7415 | v7421)
  t136 = (v7435 * v7428)
  t137 = (v7441 * v7428)
  t138 = (v7443 + v7417)
  t139 = (v7455 + v7437)
  t140 = -(v7478)
  t141 = (v7496 * v7478)
  t142 = (v7759 + v3051)
  t143 = (v7761 + v7755)
  t144 = (v7783 + v7777)
  t145 = (v7832 - v7577)
  t146 = (v7858 + v7850)
  t147 = extract<63:56>(v2059)
  t148 = extract<55:48>(v2059)
  t149 = extract<47:40>(v2059)
  t150 = extract<39:32>(v2059)
  t151 = extract<31:24>(v2059)
  t152 = extract<23:16>(v2059)
  t153 = extract<15:8>(v2059)
  t154 = extract<63:56>(v2050)
  t155 = extract<55:48>(v2050)
  t156 = extract<47:40>(v2050)
  t157 = extract<39:32>(v2050)
  t158 = extract<31:24>(v2050)
  t159 = extract<23:16>(v2050)
  t160 = extract<15:8>(v2050)
  t161 = extract<63:56>(v2056)
  t162 = extract<55:48>(v2056)
  t163 = extract<47:40>(v2056)
  t164 = extract<39:32>(v2056)
  t165 = extract<31:24>(v2056)
  t166 = extract<23:16>(v2056)
  t167 = extract<15:8>(v2056)
  t168 = extract<63:56>(v2048)
  t169 = extract<55:48>(v2048)
  t170 = extract<47:40>(v2048)
  t171 = extract<39:32>(v2048)
  t172 = extract<31:24>(v2048)
  t173 = extract<23:16>(v2048)
  t174 = extract<15:8>(v2048)
  t175 = extract<63:56>(v2049)
  t176 = extract<55:48>(v2049)
  t177 = extract<47:40>(v2049)
  t178 = extract<39:32>(v2049)
  t179 = extract<31:24>(v2049)
  t180 = extract<23:16>(v2049)
  t181 = extract<15:8>(v2049)
  t182 = extract<63:56>(v2055)
  t183 = extract<55:48>(v2055)
  t184 = extract<47:40>(v2055)
  t185 = extract<39:32>(v2055)
  t186 = extract<31:24>(v2055)
  t187 = extract<23:16>(v2055)
  t188 = extract<15:8>(v2055)
  t189 = extract<63:56>(v2054)
  t190 = extract<55:48>(v2054)
  t191 = extract<47:40>(v2054)
  t192 = extract<39:32>(v2054)
  t193 = extract<31:24>(v2054)
  t194 = extract<23:16>(v2054)
  t195 = extract<15:8>(v2054)
  t196 = extract<63:56>(v2051)
  t197 = extract<55:48>(v2051)
  t198 = extract<47:40>(v2051)
  t199 = extract<39:32>(v2051)
  t200 = extract<31:24>(v2051)
  t201 = extract<23:16>(v2051)
  t202 = extract<15:8>(v2051)
  t203 = extract<63:56>(v2247)
  t204 = extract<55:48>(v2247)
  t205 = extract<47:40>(v2247)
  t206 = extract<39:32>(v2247)
  t207 = extract<31:24>(v2247)
  t208 = extract<23:16>(v2247)
  t209 = extract<15:8>(v2247)
  t210 = extract<63:56>(v2058)
  t211 = extract<55:48>(v2058)
  t212 = extract<47:40>(v2058)
  t213 = extract<39:32>(v2058)
  t214 = extract<31:24>(v2058)
  t215 = extract<23:16>(v2058)
  t216 = extract<15:8>(v2058)
  t217 = extract<63:56>(v2053)
  t218 = extract<55:48>(v2053)
  t219 = extract<47:40>(v2053)
  t220 = extract<39:32>(v2053)
  t221 = extract<31:24>(v2053)
  t222 = extract<23:16>(v2053)
  t223 = extract<15:8>(v2053)
  t224 = extract<63:56>(v2057)
  t225 = extract<55:48>(v2057)
  t226 = extract<47:40>(v2057)
  t227 = extract<39:32>(v2057)
  t228 = extract<31:24>(v2057)
  t229 = extract<23:16>(v2057)
  t230 = extract<15:8>(v2057)
  t231 = extract<63:56>(v2805)
  t232 = extract<55:48>(v2805)
  t233 = extract<47:40>(v2805)
  t234 = extract<39:32>(v2805)
  t235 = extract<31:24>(v2805)
  t236 = extract<23:16>(v2805)
  t237 = extract<15:8>(v2805)
  t238 = extract<63:56>(v2960)
  t239 = extract<55:48>(v2960)
  t240 = extract<47:40>(v2960)
  t241 = extract<39:32>(v2960)
  t242 = extract<31:24>(v2960)
  t243 = extract<23:16>(v2960)
  t244 = extract<15:8>(v2960)
  t245 = extract<63:56>(v2973)
  t246 = extract<55:48>(v2973)
  t247 = extract<47:40>(v2973)
  t248 = extract<39:32>(v2973)
  t249 = extract<31:24>(v2973)
  t250 = extract<23:16>(v2973)
  t251 = extract<15:8>(v2973)
  t252 = extract<63:56>(v2986)
  t253 = extract<55:48>(v2986)
  t254 = extract<47:40>(v2986)
  t255 = extract<39:32>(v2986)
  t256 = extract<31:24>(v2986)
  t257 = extract<23:16>(v2986)
  t258 = extract<15:8>(v2986)
  t259 = extract<63:56>(v3012)
  t260 = extract<55:48>(v3012)
  t261 = extract<47:40>(v3012)
  t262 = extract<39:32>(v3012)
  t263 = extract<31:24>(v3012)
  t264 = extract<23:16>(v3012)
  t265 = extract<15:8>(v3012)
  t266 = extract<63:56>(v3025)
  t267 = extract<55:48>(v3025)
  t268 = extract<47:40>(v3025)
  t269 = extract<39:32>(v3025)
  t270 = extract<31:24>(v3025)
  t271 = extract<23:16>(v3025)
  t272 = extract<15:8>(v3025)
  t273 = extract<63:56>(v3051)
  t274 = extract<55:48>(v3051)
  t275 = extract<47:40>(v3051)
  t276 = extract<39:32>(v3051)
  t277 = extract<31:24>(v3051)
  t278 = extract<23:16>(v3051)
  t279 = extract<15:8>(v3051)
  t280 = extract<63:56>(v3398)
  t281 = extract<55:48>(v3398)
  t282 = extract<47:40>(v3398)
  t283 = extract<39:32>(v3398)
  t284 = extract<31:24>(v3398)
  t285 = extract<23:16>(v3398)
  t286 = extract<15:8>(v3398)
  t287 = extract<63:56>(v3438)
  t288 = extract<55:48>(v3438)
  t289 = extract<47:40>(v3438)
  t290 = extract<39:32>(v3438)
  t291 = extract<31:24>(v3438)
  t292 = extract<23:16>(v3438)
  t293 = extract<15:8>(v3438)
  t294 = extract<63:56>(v3498)
  t295 = extract<55:48>(v3498)
  t296 = extract<47:40>(v3498)
  t297 = extract<39:32>(v3498)
  t298 = extract<31:24>(v3498)
  t299 = extract<23:16>(v3498)
  t300 = extract<15:8>(v3498)
  t301 = extract<31:0>(v3958)
  t302 = (v3960 & 0xffffff)
  t303 = (v3973 & 0xffffff)
  t304 = extract<31:0>(v4004)
  t305 = (v4011 & 0xffffff)
  t306 = (0xffffff & v4047)
  t307 = extract<31:0>(v4089)
  t308 = extract<63:56>(v4176)
  t309 = extract<55:48>(v4176)
  t310 = extract<47:40>(v4176)
  t311 = extract<39:32>(v4176)
  t312 = extract<31:24>(v4176)
  t313 = extract<23:16>(v4176)
  t314 = extract<15:8>(v4176)
  t315 = extract<63:56>(v4557)
  t316 = extract<55:48>(v4557)
  t317 = extract<47:40>(v4557)
  t318 = extract<39:32>(v4557)
  t319 = extract<31:24>(v4557)
  t320 = extract<23:16>(v4557)
  t321 = extract<15:8>(v4557)
  t322 = extract<63:56>(v5322)
  t323 = extract<55:48>(v5322)
  t324 = extract<47:40>(v5322)
  t325 = extract<39:32>(v5322)
  t326 = extract<31:24>(v5322)
  t327 = extract<23:16>(v5322)
  t328 = extract<15:8>(v5322)
  t329 = extract<63:56>(v5362)
  t330 = extract<55:48>(v5362)
  t331 = extract<47:40>(v5362)
  t332 = extract<39:32>(v5362)
  t333 = extract<31:24>(v5362)
  t334 = extract<23:16>(v5362)
  t335 = extract<15:8>(v5362)
  t336 = extract<63:56>(v5604)
  t337 = extract<55:48>(v5604)
  t338 = extract<47:40>(v5604)
  t339 = extract<39:32>(v5604)
  t340 = extract<31:24>(v5604)
  t341 = extract<23:16>(v5604)
  t342 = extract<15:8>(v5604)
  t343 = ((((v6192 == 0) ? 0x1 : 0x0) | 0x1) & 0xe7)
  t344 = zext<?>(v6210)
  t345 = extract<63:56>(v6392)
  t346 = extract<55:48>(v6392)
  t347 = extract<47:40>(v6392)
  t348 = extract<39:32>(v6392)
  t349 = extract<31:24>(v6392)
  t350 = extract<23:16>(v6392)
  t351 = extract<15:8>(v6392)
  t352 = extract<63:56>(v6849)
  t353 = extract<55:48>(v6849)
  t354 = extract<47:40>(v6849)
  t355 = extract<39:32>(v6849)
  t356 = extract<31:24>(v6849)
  t357 = extract<23:16>(v6849)
  t358 = extract<15:8>(v6849)
  t359 = (v6891 - 0x1)
  t360 = (0xffffffff + zext<?>(v6924))
  t361 = (v6930 - extract<31:0>(v6915))
  t362 = (v6939 + zext<?>(v6957))
  t363 = extract<63:56>(v6976)
  t364 = extract<55:48>(v6976)
  t365 = extract<47:40>(v6976)
  t366 = extract<39:32>(v6976)
  t367 = extract<31:24>(v6976)
  t368 = extract<23:16>(v6976)
  t369 = extract<15:8>(v6976)
  t370 = extract<63:56>(v7047)
  t371 = extract<55:48>(v7047)
  t372 = extract<47:40>(v7047)
  t373 = extract<39:32>(v7047)
  t374 = extract<31:24>(v7047)
  t375 = extract<23:16>(v7047)
  t376 = extract<15:8>(v7047)
  t377 = extract<63:56>(v7306)
  t378 = extract<55:48>(v7306)
  t379 = extract<47:40>(v7306)
  t380 = extract<39:32>(v7306)
  t381 = extract<31:24>(v7306)
  t382 = extract<23:16>(v7306)
  t383 = extract<15:8>(v7306)
  t384 = extract<63:56>(v7369)
  t385 = extract<55:48>(v7369)
  t386 = extract<47:40>(v7369)
  t387 = extract<39:32>(v7369)
  t388 = extract<31:24>(v7369)
  t389 = extract<23:16>(v7369)
  t390 = extract<15:8>(v7369)
  t391 = extract<63:56>(v6601)
  t392 = extract<55:48>(v6601)
  t393 = extract<47:40>(v6601)
  t394 = extract<39:32>(v6601)
  t395 = extract<31:24>(v6601)
  t396 = extract<23:16>(v6601)
  t397 = extract<15:8>(v6601)
  t398 = extract<63:56>(v6763)
  t399 = extract<55:48>(v6763)
  t400 = extract<47:40>(v6763)
  t401 = extract<39:32>(v6763)
  t402 = extract<31:24>(v6763)
  t403 = extract<23:16>(v6763)
  t404 = extract<15:8>(v6763)
  t405 = extract<63:56>(v7459)
  t406 = extract<55:48>(v7459)
  t407 = extract<47:40>(v7459)
  t408 = extract<39:32>(v7459)
  t409 = extract<31:24>(v7459)
  t410 = extract<23:16>(v7459)
  t411 = extract<15:8>(v7459)
  t412 = extract<63:56>(v7542)
  t413 = extract<55:48>(v7542)
  t414 = extract<47:40>(v7542)
  t415 = extract<39:32>(v7542)
  t416 = extract<31:24>(v7542)
  t417 = extract<23:16>(v7542)
  t418 = extract<15:8>(v7542)
  t419 = extract<63:56>(v7791)
  t420 = extract<55:48>(v7791)
  t421 = extract<47:40>(v7791)
  t422 = extract<39:32>(v7791)
  t423 = extract<31:24>(v7791)
  t424 = extract<23:16>(v7791)
  t425 = extract<15:8>(v7791)
  t426 = extract<63:56>(v8135)
  t427 = extract<55:48>(v8135)
  t428 = extract<47:40>(v8135)
  t429 = extract<39:32>(v8135)
  t430 = extract<31:24>(v8135)
  t431 = extract<23:16>(v8135)
  t432 = extract<15:8>(v8135)
  t433 = extract<63:56>(v8139)
  t434 = extract<55:48>(v8139)
  t435 = extract<47:40>(v8139)
  t436 = extract<39:32>(v8139)
  t437 = extract<31:24>(v8139)
  t438 = extract<23:16>(v8139)
  t439 = extract<15:8>(v8139)
  t440 = extract<63:56>(v8159)
  t441 = extract<55:48>(v8159)
  t442 = extract<47:40>(v8159)
  t443 = extract<39:32>(v8159)
  t444 = extract<31:24>(v8159)
  t445 = extract<23:16>(v8159)
  t446 = extract<15:8>(v8159)
  t447 = extract<63:56>(v8149)
  t448 = extract<55:48>(v8149)
  t449 = extract<47:40>(v8149)
  t450 = extract<39:32>(v8149)
  t451 = extract<31:24>(v8149)
  t452 = extract<23:16>(v8149)
  t453 = extract<15:8>(v8149)
  t454 = extract<63:56>(v8155)
  t455 = extract<55:48>(v8155)
  t456 = extract<47:40>(v8155)
  t457 = extract<39:32>(v8155)
  t458 = extract<31:24>(v8155)
  t459 = extract<23:16>(v8155)
  t460 = extract<15:8>(v8155)
  t461 = extract<63:56>(v8113)
  t462 = extract<55:48>(v8113)
  t463 = extract<47:40>(v8113)
  t464 = extract<39:32>(v8113)
  t465 = extract<31:24>(v8113)
  t466 = extract<23:16>(v8113)
  t467 = extract<15:8>(v8113)
  t468 = extract<63:56>(v8169)
  t469 = extract<55:48>(v8169)
  t470 = extract<47:40>(v8169)
  t471 = extract<39:32>(v8169)
  t472 = extract<31:24>(v8169)
  t473 = extract<23:16>(v8169)
  t474 = extract<15:8>(v8169)
  t475 = extract<63:56>(v8147)
  t476 = extract<55:48>(v8147)
  t477 = extract<47:40>(v8147)
  t478 = extract<39:32>(v8147)
  t479 = extract<31:24>(v8147)
  t480 = extract<23:16>(v8147)
  t481 = extract<15:8>(v8147)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x180859240: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1810ddaaf: mov rbp, rsp
    rbp = v2770;

    // 0x1810ddab9: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x1810ddac4: mov rax, qword ptr [r12 + 8]
    rax = v2059;

    // 0x1810ddacd: mov r14, qword ptr [r12 + 0x50]
    r14 = v2234;

    // 0x1810ddad9: mov rbx, qword ptr [r12 + 0xc0]
    rbx = v2398;

    // 0x1810ddae1: mov rdx, qword ptr [r12 + 0x198]
    rdx = v2731;

    // 0x1810ddb1e: mov rcx, rdx
    rcx = v2833;

    // 0x1810ddb24: mov rdx, rax
    rdx = v2893;

    // 0x1810ddb31: mov rdi, r13
    rdi = v2899;

    // 0x1810ddb57: add rsi, r8
    rsi = v2944;

    // 0x1810ddb5a: mov rdi, qword ptr [r12 + 0xa0]
    rdi = v2055;

    // 0x1810ddb69: mov rdi, qword ptr [r12 + 0xb8]
    rdi = v2054;

    // 0x1810ddb78: mov rdi, qword ptr [r12 + 0xc8]
    rdi = v2051;

    // 0x1810ddb96: mov rax, qword ptr [r12 + 0x120]
    rax = v2058;

    // 0x1810ddba2: mov rdi, qword ptr [r12 + 0x138]
    rdi = v2053;

    // 0x1810ddbb1: mov rax, qword ptr [r12 + 0x170]
    rax = v2411;

    // 0x1810ddbbd: mov rdi, qword ptr [r12 + 0x178]
    rdi = v2057;

    // 0x1810ddbcc: mov r9, qword ptr [r12 + 0x38]
    r9 = v2050;

    // 0x1810ddbd1: mov r15, qword ptr [r12 + 0x78]
    r15 = v2048;

    // 0x1810ddbd6: mov rax, qword ptr [r12 + 0x80]
    rax = v2049;

    // 0x1810ddc01: mov rdi, r13
    rdi = v2899;

    // 0x1810ddc1b: add rsi, r8
    rsi = v3118;

    // 0x1810ddc39: mov r8, r13
    r8 = v2899;

    // 0x1810ddc53: add rdi, r10
    rdi = v3171;

    // 0x1810ddc79: mov r8, r13
    r8 = v2899;

    // 0x1810ddc97: add rdi, r10
    rdi = v3246;

    // 0x1810ddcb5: mov rdi, r13
    rdi = v2899;

    // 0x1810ddccf: add r10, r8
    r10 = v3304;

    // 0x1810ddcdf: mov r11, r13
    r11 = v2899;

    // 0x1810ddd17: add r9, r14
    r9 = t1;

    // 0x1810ddd32: add r15, r9
    r15 = t2;

    // 0x1810ddd64: add rax, r9
    rax = t3;

    // 0x1810ddd80: mov rdx, rax
    rdx = v3534;

    // 0x1810dddaa: mov r9, rax
    r9 = v3575;

    // 0x1810dddc3: mov rsi, rax
    rsi = v3596;

    // 0x1810dddc6: or rsi, rdx
    rsi = v3609;

    // 0x1810dddc9: mov r14, rdx
    r14 = v3536;

    // 0x1810dddd0: imul r8, rsi
    r8 = v3341;

    // 0x1810dddfc: mov r8, r13
    r8 = v2899;

    // 0x1810dde0f: imul r10, rsi
    r10 = v3687;

    // 0x1810dde6e: mov r10, rbx
    r10 = v2831;

    // 0x1810dde7e: sub r8, rdi
    r8 = v3812;

    // 0x1810dde9e: lea rdx, [rdi + rax]
    rdx = v3768;

    // 0x1810ddea2: sub r8, rdi
    r8 = v3847;

    // 0x1810ddead: add rdx, r11
    rdx = v3855;

    // 0x1810ddeb0: sub r8, r11
    r8 = v3857;

    // 0x1810ddec8: mov rdx, r13
    rdx = v2899;

    // 0x1810ddedb: mov rdx, qword ptr [rbp - 0x98]
    rdx = v2861;

    // 0x1810ddee2: or rdx, r9
    rdx = v3932;

    // 0x1810ddee5: imul rax, rdx
    rax = v3924;

    // 0x1810ddef5: mov r12, qword ptr [rbp - 0x60]
    r12 = v3012;

    // 0x1810ddef9: mov r11d, r12d
    r11 = t4;

    // 0x1810ddefc: and r11d, edi
    r11 = t5;

    // 0x1810ddeff: mov rax, r8
    rax = v3910;

    // 0x1810ddf02: lea esi, [r8 + r12]
    rsi = t6;

    // 0x1810ddf06: and esi, edi
    rsi = t7;

    // 0x1810ddf10: mov r14, r12
    r14 = v3958;

    // 0x1810ddf13: shr r14, 0x18
    r14 = t8;

    // 0x1810ddf17: mov r15d, r14d
    r15 = t9;

    // 0x1810ddf1a: and r15d, edi
    r15 = t10;

    // 0x1810ddf2a: add r14d, r8d
    r14 = t11;

    // 0x1810ddf2d: and edi, r14d
    rdi = t12;

    // 0x1810ddf30: shl r14, 0x18
    r14 = t13;

    // 0x1810ddf34: or rsi, r14
    rsi = t14;

    // 0x1810ddf37: mov r11, rax
    r11 = v3971;

    // 0x1810ddf3e: mov r14, r12
    r14 = v3958;

    // 0x1810ddf41: shr r14, 0x30
    r14 = t15;

    // 0x1810ddf45: add r14d, r11d
    r14 = t16;

    // 0x1810ddf65: add edi, r14d
    rdi = t16;

    // 0x1810ddf72: and rax, rsi
    rax = t17;

    // 0x1810ddf75: shl rdi, 0x30
    rdi = t18;

    // 0x1810ddf79: or rax, rdi
    rax = t19;

    // 0x1810ddf8d: mov r15, rcx
    r15 = v2891;

    // 0x1810ddfa3: imul rsi, rdx
    rsi = v4215;

    // 0x1810ddfcd: mov r11, qword ptr [rbp - 0x18]
    r11 = v3536;

    // 0x1810ddfd5: add rax, rdx
    rax = v4270;

    // 0x1810ddfe9: mov r9, qword ptr [rbp - 0x68]
    r9 = v3038;

    // 0x1810ddfed: mov rdi, r9
    rdi = v4305;

    // 0x1810ddff0: xor rdi, rdx
    rdi = v4303;

    // 0x1810ddff7: mov rcx, rdi
    rcx = v4316;

    // 0x1810ddffe: mov rsi, rdi
    rsi = v4316;

    // 0x1810de015: mov r8, r9
    r8 = v4305;

    // 0x1810de018: xor r8, rdi
    r8 = v4352;

    // 0x1810de01f: mov rcx, r8
    rcx = v4363;

    // 0x1810de026: mov rax, r8
    rax = v4363;

    // 0x1810de045: mov rdi, r9
    rdi = v4305;

    // 0x1810de048: xor rdi, rdx
    rdi = v4407;

    // 0x1810de04f: mov rcx, rdi
    rcx = v4418;

    // 0x1810de056: mov r8, rdi
    r8 = v4418;

    // 0x1810de05d: shr r8, cl
    r8 = v4433;

    // 0x1810de081: mov r8, r9
    r8 = v4305;

    // 0x1810de084: xor r8, rdx
    r8 = v4474;

    // 0x1810de08b: mov rcx, r8
    rcx = v4485;

    // 0x1810de092: mov r10, r8
    r10 = v4485;

    // 0x1810de0b3: mov rbx, qword ptr [rbp - 0x28]
    rbx = v3910;

    // 0x1810de0b7: mov rdx, rbx
    rdx = v4541;

    // 0x1810de0ba: sub rdx, r12
    rdx = t20;

    // 0x1810de0c1: add rdx, r12
    rdx = v3958;

    // 0x1810de0f6: mov r10, r9
    r10 = v4305;

    // 0x1810de0f9: xor r10, rdi
    r10 = v4620;

    // 0x1810de100: mov rcx, r10
    rcx = v4631;

    // 0x1810de107: mov r11, r10
    r11 = v4631;

    // 0x1810de141: mov r8, rbx
    r8 = v4541;

    // 0x1810de144: xor r8, rdi
    r8 = v4710;

    // 0x1810de14b: mov rcx, r8
    rcx = v4721;

    // 0x1810de152: mov rsi, r8
    rsi = v4721;

    // 0x1810de169: mov r11, rbx
    r11 = v4541;

    // 0x1810de16c: mov r12, rbx
    r12 = v4541;

    // 0x1810de16f: xor r11, r10
    r11 = v4757;

    // 0x1810de176: mov rcx, r11
    rcx = v4770;

    // 0x1810de17d: mov r8, r11
    r8 = v4770;

    // 0x1810de19f: mov r10, rbx
    r10 = v4541;

    // 0x1810de1a2: xor r10, rdi
    r10 = v4821;

    // 0x1810de1a9: mov rcx, r10
    rcx = v4832;

    // 0x1810de1b0: mov r11, r10
    r11 = v4832;

    // 0x1810de1e5: mov r9, qword ptr [rbp - 0x10]
    r9 = v2895;

    // 0x1810de1fd: sub r8, rdx
    r8 = v4923;

    // 0x1810de215: mov r11, rbx
    r11 = v4541;

    // 0x1810de218: xor r11, r10
    r11 = v4946;

    // 0x1810de21f: mov rcx, r11
    rcx = v4957;

    // 0x1810de226: mov r14, r11
    r14 = v4957;

    // 0x1810de23a: mov rbx, r9
    rbx = v4997;

    // 0x1810de252: mov r9, rax
    r9 = v5030;

    // 0x1810de25f: mov r10, r12
    r10 = v4761;

    // 0x1810de262: xor r10, rdi
    r10 = v5034;

    // 0x1810de269: mov rcx, r10
    rcx = v5045;

    // 0x1810de270: mov r11, r10
    r11 = v5045;

    // 0x1810de295: add r8, rdx
    r8 = v4897;

    // 0x1810de298: mov rax, r11
    rax = v5105;

    // 0x1810de29b: sub rax, r8
    rax = v5131;

    // 0x1810de2af: add rbx, r8
    rbx = v5123;

    // 0x1810de2c0: imul r13, qword ptr [rbp - 0xa8]
    r13 = t21;

    // 0x1810de2d2: mov rax, r13
    rax = v5167;

    // 0x1810de2d5: xor rax, rsi
    rax = t22;

    // 0x1810de2d8: imul rax, rsi
    rax = t23;

    // 0x1810de2dc: mov rcx, rax
    rcx = v5182;

    // 0x1810de2df: shr rcx, 0x3c
    rcx = t24;

    // 0x1810de2e3: mov rdx, rax
    rdx = v5182;

    // 0x1810de2e6: shr rdx, 0x20
    rdx = t25;

    // 0x1810de2ea: shr rdx, cl
    rdx = t26;

    // 0x1810de2ed: xor rdx, rax
    rdx = t27;

    // 0x1810de2fa: mov r10, r13
    r10 = v5167;

    // 0x1810de2fd: xor r10, r8
    r10 = t28;

    // 0x1810de300: imul r10, r8
    r10 = t29;

    // 0x1810de304: mov rcx, r10
    rcx = v5229;

    // 0x1810de307: shr rcx, 0x3c
    rcx = t30;

    // 0x1810de30b: mov rax, r10
    rax = v5229;

    // 0x1810de30e: shr rax, 0x20
    rax = t31;

    // 0x1810de312: shr rax, cl
    rax = t32;

    // 0x1810de315: imul rdx, rsi
    rdx = t33;

    // 0x1810de319: xor rax, r10
    rax = t34;

    // 0x1810de31c: imul rax, r8
    rax = t35;

    // 0x1810de320: xor rdx, rax
    rdx = t36;

    // 0x1810de32d: mov r8, r13
    r8 = v5167;

    // 0x1810de330: xor r8, rsi
    r8 = t37;

    // 0x1810de333: imul r8, rsi
    r8 = t38;

    // 0x1810de337: mov rcx, r8
    rcx = v5291;

    // 0x1810de33a: shr rcx, 0x3c
    rcx = t39;

    // 0x1810de33e: mov r11, r8
    r11 = v5291;

    // 0x1810de341: shr r11, 0x20
    r11 = t40;

    // 0x1810de345: shr r11, cl
    r11 = t41;

    // 0x1810de352: xor rcx, rdx
    rcx = t42;

    // 0x1810de355: mov rdi, rcx
    rdi = v5322;

    // 0x1810de35f: xor r11, r8
    r11 = t43;

    // 0x1810de362: imul r11, rsi
    r11 = t44;

    // 0x1810de366: xor r11, rax
    r11 = t45;

    // 0x1810de373: xor r8, r11
    r8 = t46;

    // 0x1810de37d: mov rdx, r15
    rdx = v4196;

    // 0x1810de391: mov rsi, qword ptr [rbp - 0x20]
    rsi = v3577;

    // 0x1810de3a2: sub r10, rbx
    r10 = v5417;

    // 0x1810de3b3: mov rcx, rdi
    rcx = v5329;

    // 0x1810de3b6: or rcx, r8
    rcx = t47;

    // 0x1810de3b9: sete dl
    rdx = t48;

    // 0x1810de3c9: mov r11, r13
    r11 = v5167;

    // 0x1810de3cc: xor r11, r8
    r11 = t49;

    // 0x1810de3cf: imul r11, r8
    r11 = t50;

    // 0x1810de3d3: mov rcx, r11
    rcx = v5473;

    // 0x1810de3d6: shr rcx, 0x3c
    rcx = t51;

    // 0x1810de3da: mov r14, r11
    r14 = v5473;

    // 0x1810de3dd: shr r14, 0x20
    r14 = t52;

    // 0x1810de3e1: shr r14, cl
    r14 = t53;

    // 0x1810de3e4: xor r14, r11
    r14 = t54;

    // 0x1810de3e7: imul r14, r8
    r14 = t55;

    // 0x1810de3eb: xor r14, rax
    r14 = t56;

    // 0x1810de3f8: xor r15, r14
    r15 = t57;

    // 0x1810de400: sete sil
    rsi = t58;

    // 0x1810de409: mov rdi, rsi
    rdi = v5535;

    // 0x1810de41a: xor r13, rdx
    r13 = t59;

    // 0x1810de41d: imul r13, rdx
    r13 = t60;

    // 0x1810de421: mov rcx, r13
    rcx = v5564;

    // 0x1810de424: shr rcx, 0x3c
    rcx = t61;

    // 0x1810de428: mov rsi, r13
    rsi = v5564;

    // 0x1810de42b: shr rsi, 0x20
    rsi = t62;

    // 0x1810de42f: shr rsi, cl
    rsi = t63;

    // 0x1810de432: xor rsi, r13
    rsi = t64;

    // 0x1810de435: imul rsi, rdx
    rsi = t65;

    // 0x1810de439: xor rsi, rax
    rsi = t66;

    // 0x1810de443: mov rax, rsi
    rax = v5604;

    // 0x1810de446: sub rax, rbx
    rax = v5622;

    // 0x1810de449: sub rax, r10
    rax = v5624;

    // 0x1810de456: add r13, rax
    r13 = t67;

    // 0x1810de463: mov r9, r12
    r9 = v4761;

    // 0x1810de466: mov r8, r12
    r8 = v4761;

    // 0x1810de469: xor r8, rax
    r8 = v5650;

    // 0x1810de470: mov rcx, r8
    rcx = v5663;

    // 0x1810de477: mov rsi, r8
    rsi = v5663;

    // 0x1810de48e: xor r12, r11
    r12 = v5699;

    // 0x1810de495: mov rcx, r12
    rcx = v5708;

    // 0x1810de49c: mov r8, r12
    r8 = v5708;

    // 0x1810de4be: mov r11, r9
    r11 = v5652;

    // 0x1810de4c1: xor r11, rax
    r11 = v5759;

    // 0x1810de4c8: mov rcx, r11
    rcx = v5770;

    // 0x1810de4cf: mov r12, r11
    r12 = v5770;

    // 0x1810de501: mov r14, qword ptr [rbp - 0xc0]
    r14 = v4196;

    // 0x1810de50b: mov rax, qword ptr [rbp - 0x18]
    rax = v3536;

    // 0x1810de516: add rdi, rbx
    rdi = v5155;

    // 0x1810de523: sub r11, rdi
    r11 = v5862;

    // 0x1810de546: mov rdx, r9
    rdx = v5652;

    // 0x1810de549: xor rdx, r12
    rdx = v5905;

    // 0x1810de550: mov rcx, rdx
    rcx = v5916;

    // 0x1810de557: mov rax, rdx
    rax = v5916;

    // 0x1810de58d: xor r9, rax
    r9 = v5991;

    // 0x1810de594: mov rcx, r9
    rcx = v6000;

    // 0x1810de59b: mov r8, r9
    r8 = v6000;

    // 0x1810de5a2: shr r8, cl
    r8 = v6015;

    // 0x1810de5af: sub r8, rbx
    r8 = v6040;

    // 0x1810de5b2: sub r8, r10
    r8 = v6047;

    // 0x1810de5b5: sub r8, r13
    r8 = v6055;

    // 0x1810de5b8: sub r8, r11
    r8 = v6063;

    // 0x1810de5c8: add rdi, qword ptr [rbp - 0xb8]
    rdi = v2792;

    // 0x1810de5cf: add rdi, r11
    rdi = v6089;

    // 0x1810de5df: mov r13, rdx
    r13 = v5984;

    // 0x1810de5ea: add rcx, rax
    rcx = v6107;

    // 0x1810de5f1: or r15, qword ptr [rbp - 0xc8]
    r15 = t68;

    // 0x1810de5f8: mov r12, qword ptr [rbp - 0x78]
    r12 = v5872;

    // 0x1810de5fc: or r13, r12
    r13 = v6158;

    // 0x1810de608: mov r9, qword ptr [rbp - 0x58]
    r9 = v3596;

    // 0x1810de60f: or r15, qword ptr [rbp - 0xd0]
    r15 = t69;

    // 0x1810de616: setne cl
    rcx = t70;

    // 0x1810de619: or cl, r9b
    rcx = t71;

    // 0x1810de61c: and cl, al
    rcx = t72;

    // 0x1810de61e: movzx eax, cl
    rax = t73;

    // 0x1810de621: or rax, r13
    rax = v6212;

    // 0x1810de62e: imul rcx, rax
    rcx = t74;

    // 0x1810de63c: add rax, rcx
    rax = t75;

    // 0x1810de63f: mov r8, rax
    r8 = v6229;

    // 0x1810de642: mov r10, r14
    r10 = v5839;

    // 0x1810de64e: mov rsi, qword ptr [rbp - 0x138]
    rsi = v2999;

    // 0x1810de655: mov rdx, rsi
    rdx = v6258;

    // 0x1810de65f: mov r14, qword ptr [rbp - 0x10]
    r14 = v5535;

    // 0x1810de663: or r14, qword ptr [rbp - 0x88]
    r14 = v5427;

    // 0x1810de66a: mov rcx, qword ptr [rbp - 0x50]
    rcx = v4692;

    // 0x1810de66e: or rcx, qword ptr [rbp - 0x90]
    rcx = v4905;

    // 0x1810de679: mov rax, r14
    rax = v6279;

    // 0x1810de680: or rax, rcx
    rax = v6288;

    // 0x1810de683: mov r15, qword ptr [rbp - 0x80]
    r15 = v5076;

    // 0x1810de687: or rax, r15
    rax = v6326;

    // 0x1810de68a: mov rcx, qword ptr [rbp - 0x38]
    rcx = v3398;

    // 0x1810de692: sub rdx, rcx
    rdx = v6269;

    // 0x1810de695: add rcx, qword ptr [rbp - 0x40]
    rcx = v3358;

    // 0x1810de6aa: add rdi, rdx
    rdi = v6359;

    // 0x1810de6b1: mov rcx, qword ptr [rbp - 0x48]
    rcx = v2805;

    // 0x1810de6b5: imul r8, rcx
    r8 = t76;

    // 0x1810de6bd: mov rdi, qword ptr [rbp - 0x100]
    rdi = v3419;

    // 0x1810de6c4: add rdi, rcx
    rdi = t77;

    // 0x1810de6d4: mov rdx, qword ptr [rbp - 0x108]
    rdx = v3438;

    // 0x1810de6db: sub rdx, rcx
    rdx = t78;

    // 0x1810de6e2: sub rdi, rcx
    rdi = t79;

    // 0x1810de6e5: sub rdi, rdx
    rdi = v6440;

    // 0x1810de6ef: add rcx, rdx
    rcx = v6456;

    // 0x1810de703: add rdx, rdi
    rdx = v6474;

    // 0x1810de724: mov rcx, r8
    rcx = v6516;

    // 0x1810de72a: mov rdx, rsi
    rdx = v6258;

    // 0x1810de734: mov rsi, qword ptr [rbp - 0x118]
    rsi = v3498;

    // 0x1810de73f: sub rcx, rsi
    rcx = v6535;

    // 0x1810de742: add rsi, qword ptr [rbp - 0x120]
    rsi = v3459;

    // 0x1810de75a: add r11, rcx
    r11 = v6567;

    // 0x1810de75d: mov rcx, qword ptr [rbp - 0x158]
    rcx = v2973;

    // 0x1810de764: sub r8, rcx
    r8 = t80;

    // 0x1810de76b: add r8, rcx
    r8 = v6587;

    // 0x1810de76e: mov rcx, qword ptr [rbp - 0x160]
    rcx = v2986;

    // 0x1810de775: mov rsi, qword ptr [rbp - 0x150]
    rsi = v3189;

    // 0x1810de77c: sub rcx, rsi
    rcx = v6609;

    // 0x1810de783: mov rdi, qword ptr [rbp - 0x68]
    rdi = v3038;

    // 0x1810de787: sub rdi, rsi
    rdi = v6625;

    // 0x1810de78a: sub rdi, rcx
    rdi = v6627;

    // 0x1810de791: add rdi, rcx
    rdi = v6621;

    // 0x1810de794: add rdi, rsi
    rdi = v6611;

    // 0x1810de797: mov rcx, r10
    rcx = v6239;

    // 0x1810de7a0: mov rax, qword ptr [rbp - 0xb0]
    rax = v3051;

    // 0x1810de7a7: shl rax, cl
    rax = t81;

    // 0x1810de7aa: add rax, qword ptr [rbp - 0x60]
    rax = t82;

    // 0x1810de7b8: imul rcx, rax
    rcx = t83;

    // 0x1810de7bc: add rcx, rdx
    rcx = t84;

    // 0x1810de7bf: or r9, rbx
    r9 = v6178;

    // 0x1810de7c2: or rbx, qword ptr [rbp - 0x98]
    rbx = v2861;

    // 0x1810de7d3: imul r10, rax
    r10 = t85;

    // 0x1810de7d7: or rbx, r12
    rbx = v6718;

    // 0x1810de7da: or rbx, r14
    rbx = v6731;

    // 0x1810de7dd: or rbx, qword ptr [rbp - 0x20]
    rbx = v6738;

    // 0x1810de7e1: or rbx, r15
    rbx = v6745;

    // 0x1810de7e4: imul rcx, rbx
    rcx = v6703;

    // 0x1810de7e8: add r10, rcx
    r10 = t86;

    // 0x1810de7eb: mov rax, qword ptr [rbp - 0x70]
    rax = v2927;

    // 0x1810de7ef: mov rdx, qword ptr [rbp - 0x28]
    rdx = v3910;

    // 0x1810de7f3: sub rax, rdx
    rax = v6771;

    // 0x1810de7f6: mov rcx, r9
    rcx = v6711;

    // 0x1810de7f9: mov r14, qword ptr [rbp - 0x10]
    r14 = v5535;

    // 0x1810de7fd: or rcx, r14
    rcx = v6783;

    // 0x1810de800: or rcx, r13
    rcx = v6787;

    // 0x1810de80b: add rax, rdx
    rax = v6773;

    // 0x1810de812: mov r15, qword ptr [rbp - 0x178]
    r15 = v2960;

    // 0x1810de819: sub rdx, r15
    rdx = t87;

    // 0x1810de820: add rdx, r15
    rdx = v6835;

    // 0x1810de831: mov rsi, qword ptr [rbp - 0x148]
    rsi = v3653;

    // 0x1810de838: mov rcx, rsi
    rcx = v6870;

    // 0x1810de83e: mov rdx, r15
    rdx = v6835;

    // 0x1810de841: neg rdx
    rdx = t88;

    // 0x1810de844: and rdx, rax
    rdx = t89;

    // 0x1810de847: mov r9, rsi
    r9 = v6870;

    // 0x1810de84a: sub r9, r15
    r9 = t87;

    // 0x1810de851: shr r15, 0x25
    r15 = t90;

    // 0x1810de859: adc esi, -1
    rsi = t91;

    // 0x1810de85c: sub esi, r15d
    rsi = t92;

    // 0x1810de85f: and r9, rax
    r9 = t93;

    // 0x1810de865: adc esi, 0
    rsi = t94;

    // 0x1810de868: mov rax, qword ptr [rbp - 0x140]
    rax = v3749;

    // 0x1810de86f: mov rcx, qword ptr [rbp - 0x130]
    rcx = v3941;

    // 0x1810de876: mov rdx, qword ptr [rbp - 0xf8]
    rdx = v4176;

    // 0x1810de881: shl rsi, 0x25
    rsi = t95;

    // 0x1810de885: or rsi, r9
    rsi = t96;

    // 0x1810de892: mov rdx, rsi
    rdx = v6996;

    // 0x1810de895: xor rdx, rax
    rdx = t97;

    // 0x1810de898: imul rdx, rax
    rdx = t98;

    // 0x1810de89c: mov rcx, rdx
    rcx = v7014;

    // 0x1810de89f: shr rcx, 0x3c
    rcx = t99;

    // 0x1810de8a3: mov r9, rdx
    r9 = v7014;

    // 0x1810de8a6: shr r9, 0x20
    r9 = t100;

    // 0x1810de8aa: shr r9, cl
    r9 = t101;

    // 0x1810de8b7: mov r15, qword ptr [rbp - 0xf0]
    r15 = v4284;

    // 0x1810de8be: mov r12, qword ptr [rbp - 0xe0]
    r12 = v4557;

    // 0x1810de8c9: xor r9, rdx
    r9 = t102;

    // 0x1810de8cc: imul r9, rax
    r9 = t103;

    // 0x1810de8da: mov rdx, rsi
    rdx = v6996;

    // 0x1810de8dd: xor rdx, rax
    rdx = t104;

    // 0x1810de8e0: imul rdx, rax
    rdx = t105;

    // 0x1810de8e4: mov rcx, rdx
    rcx = v7082;

    // 0x1810de8e7: shr rcx, 0x3c
    rcx = t106;

    // 0x1810de8eb: mov r15, rdx
    r15 = v7082;

    // 0x1810de8ee: shr r15, 0x20
    r15 = t107;

    // 0x1810de8f2: shr r15, cl
    r15 = t108;

    // 0x1810de8f5: xor r15, rdx
    r15 = t109;

    // 0x1810de8f8: imul r15, rax
    r15 = t110;

    // 0x1810de8fc: xor r15, r9
    r15 = t111;

    // 0x1810de909: xor rdx, r15
    rdx = t112;

    // 0x1810de916: mov r15, rsi
    r15 = v6996;

    // 0x1810de919: xor r15, rax
    r15 = t113;

    // 0x1810de91c: imul r15, rax
    r15 = t114;

    // 0x1810de920: mov rcx, r15
    rcx = v7149;

    // 0x1810de923: shr rcx, 0x3c
    rcx = t115;

    // 0x1810de927: mov r12, r15
    r12 = v7149;

    // 0x1810de92a: shr r12, 0x20
    r12 = t116;

    // 0x1810de92e: shr r12, cl
    r12 = t117;

    // 0x1810de931: xor r12, r15
    r12 = t118;

    // 0x1810de934: imul r12, rax
    r12 = t119;

    // 0x1810de938: xor r12, r9
    r12 = t120;

    // 0x1810de945: xor rax, r12
    rax = t121;

    // 0x1810de952: xor rsi, r15
    rsi = t122;

    // 0x1810de955: imul rsi, r15
    rsi = t123;

    // 0x1810de959: mov rcx, rsi
    rcx = v7214;

    // 0x1810de95c: shr rcx, 0x3c
    rcx = t124;

    // 0x1810de960: mov r12, rsi
    r12 = v7214;

    // 0x1810de963: shr r12, 0x20
    r12 = t125;

    // 0x1810de967: shr r12, cl
    r12 = t126;

    // 0x1810de96a: or rax, rdx
    rax = t127;

    // 0x1810de96d: xor r12, rsi
    r12 = t128;

    // 0x1810de970: imul r12, r15
    r12 = t129;

    // 0x1810de974: xor r12, r9
    r12 = t130;

    // 0x1810de981: xor rcx, r12
    rcx = t131;

    // 0x1810de986: or rcx, rax
    rcx = t132;

    // 0x1810de989: mov r12, qword ptr [rbp - 0x170]
    r12 = v2673;

    // 0x1810de990: mov rax, qword ptr [rbp - 0x18]
    rax = v6132;

    // 0x1810de998: mov rax, qword ptr [rbp - 0x38]
    rax = v6392;

    // 0x1810de9a1: mov rax, qword ptr [rbp - 0x40]
    rax = v6371;

    // 0x1810de9aa: mov rax, qword ptr [rbp - 0x48]
    rax = v6486;

    // 0x1810de9bb: mov rax, qword ptr [rbp - 0x70]
    rax = v6816;

    // 0x1810de9c7: mov rax, qword ptr [rbp - 0x28]
    rax = v6849;

    // 0x1810de9eb: setne dl
    rdx = t133;

    // 0x1810de9ee: mov rsi, qword ptr [rbp - 0x60]
    rsi = v3012;

    // 0x1810de9f2: mov rax, rsi
    rax = v7417;

    // 0x1810de9f5: and rax, 0xffffffffffffff00
    rax = t134;

    // 0x1810de9fb: or rdx, rax
    rdx = t135;

    // 0x1810dea08: imul rax, rdx
    rax = t136;

    // 0x1810dea16: imul rcx, rdx
    rcx = t137;

    // 0x1810dea1a: add rcx, rsi
    rcx = t138;

    // 0x1810dea1d: imul rcx, qword ptr [rbp - 0x58]
    rcx = v7447;

    // 0x1810dea22: add rcx, rax
    rcx = t139;

    // 0x1810dea2d: mov rax, qword ptr [rbp - 0xa8]
    rax = v3025;

    // 0x1810dea34: mov rcx, qword ptr [rbp - 0x168]
    rcx = v3717;

    // 0x1810dea3b: sub rcx, rax
    rcx = t140;

    // 0x1810dea3e: mov r15, qword ptr [rbp - 0x88]
    r15 = v5427;

    // 0x1810dea53: imul rdx, rax
    rdx = t141;

    // 0x1810dea57: sub rdx, rcx
    rdx = v7498;

    // 0x1810dea5e: add rdx, rcx
    rdx = v7492;

    // 0x1810dea61: add rax, rdx
    rax = v7478;

    // 0x1810dea6b: add rdx, rax
    rdx = v7522;

    // 0x1810dea80: mov rcx, qword ptr [rbp - 0x128]
    rcx = v4576;

    // 0x1810dea92: add rax, rcx
    rax = v7563;

    // 0x1810dea95: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v5105;

    // 0x1810deab6: mov rdi, qword ptr [rbp - 0x68]
    rdi = v3038;

    // 0x1810deabe: mov r8, qword ptr [rbp - 0x180]
    r8 = v3072;

    // 0x1810deac5: sub rdi, r8
    rdi = v7607;

    // 0x1810deac8: mov rsi, qword ptr [rbp - 0x80]
    rsi = v5076;

    // 0x1810deae1: mov r10, qword ptr [rbp - 0x50]
    r10 = v6288;

    // 0x1810deaf3: add rdx, r14
    rdx = v7645;

    // 0x1810deafa: or rsi, r10
    rsi = v7639;

    // 0x1810deb01: sub r9, r8
    r9 = v7609;

    // 0x1810deb04: sub r9, rsi
    r9 = v7670;

    // 0x1810deb0c: add r8, rsi
    r8 = v7666;

    // 0x1810deb0f: sub rdi, rsi
    rdi = v7615;

    // 0x1810deb12: add r8, r9
    r8 = v7686;

    // 0x1810deb15: sub rdi, r9
    rdi = v7698;

    // 0x1810deb1c: add rdi, r8
    rdi = v7706;

    // 0x1810deb31: mov r8, qword ptr [rbp - 0xa0]
    r8 = v2831;

    // 0x1810deb54: add r8, qword ptr [rbp - 0xb0]
    r8 = t142;

    // 0x1810deb5b: add r8, rdi
    r8 = t143;

    // 0x1810deb5e: imul r8, rbx
    r8 = v7769;

    // 0x1810deb6f: add rdi, r8
    rdi = t144;

    // 0x1810deb87: sub rdi, r11
    rdi = v7812;

    // 0x1810deb8e: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v5604;

    // 0x1810deb95: sub rcx, rax
    rcx = t145;

    // 0x1810deb98: sub rcx, r11
    rcx = v7834;

    // 0x1810deb9b: sub rcx, rdi
    rcx = v7842;

    // 0x1810deba8: add rsi, rcx
    rsi = t146;

    // 0x1810debb2: add rax, r11
    rax = v7868;

    // 0x1810debb5: add rax, rdi
    rax = v7876;

    // 0x1810debc5: mov rdi, qword ptr [rbp - 0x10]
    rdi = v5535;

    // 0x1810debcd: add rcx, rsi
    rcx = v7894;

    // 0x1810debe6: sub r14, rdx
    r14 = v7641;

    // 0x1810debf3: add rcx, r14
    rcx = v7941;

    // 0x1810debfa: sub r14, rcx
    r14 = v7933;

    // 0x1810dec07: add rsi, r14
    rsi = v7963;

    // 0x1810dec0e: sub r14, rsi
    r14 = v7955;

    // 0x1810dec1b: add rdi, r14
    rdi = v7985;

    // 0x1810dec23: sub r14, rdi
    r14 = v7977;

    // 0x1810dec30: add r8, r14
    r8 = v8007;

    // 0x1810dec38: add rax, qword ptr [rbp - 0x188]
    rax = v2818;

    // 0x1810dec3f: add rax, rdx
    rax = v8021;

    // 0x1810dec42: add rax, rcx
    rax = v8029;

    // 0x1810dec45: add rax, rsi
    rax = v8037;

    // 0x1810dec48: add rax, rdi
    rax = v8045;

    // 0x1810dec4b: add rax, r8
    rax = v8053;

    // 0x1810dec66: pop rbp
    rbp = v2057;

    // 0x180402b8f: mov rsp, r12
    rsp = v7291;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v7306;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v7319;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v7332;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v6579;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = v7356;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v7369;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v6601;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v6655;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v2247;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v6763;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v7459;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v7542;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v7726;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v7791;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x180123253: mov rbx, r8
    rbx = v8119;

    // 0x180185a9d: mov rsi, rdx
    rsi = v8462;

    // 0x180185aa0: mov rbx, rcx
    rbx = v8470;

    // 0x180185aad: mov rdx, rcx
    rdx = v8470;

    // 0x180185ab4: mov r15, rdx
    r15 = v8572;

    // 0x180185abb: mov rcx, rdx
    rcx = v8572;

    // 0x180185acc: xor r15, rbx
    r15 = 0xdd1d73d274abf43c;

    // 0x180185ae7: mov rdi, qword ptr [rcx + rax]
    rdi = 0x0;

    // 0x180185b1f: mov r14, qword ptr [rdx + rax]
    r14 = 0x0;

    // 0x18000fb78: push rbx
    rsp = 0x7fff001fee40;

    // 0x18000fb79: mov r11, rdx
    r11 = v8689;

    // 0x18000fb7c: mov r9, rcx
    r9 = v8653;

    // 0x18000fb89: mov rdx, r8
    rdx = v8706;

    // 0x18000fb90: mov r10, rdx
    r10 = v8785;

    // 0x18000fb97: mov rcx, rdx
    rcx = v8785;

    // 0x18000fbc3: xor rcx, rax
    rcx = 0x1;

    // 0x18000fbde: xor r8, rax
    r8 = 0x3;

    // 0x18000fbf9: xor rsi, rax
    rsi = 0x2;

    // 0x18000fbfc: mov r10, rcx
    r10 = v8840;

    // 0x18000fc04: mov rax, r10
    rax = v8877;

    // 0x18000fc0a: div r11
    rax = 0xffffffffffffffff;
    rdx = 0x0;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t147;
    *(uint8_t*)0x7fff001fee4e = t148;
    *(uint8_t*)0x7fff001fee4d = t149;
    *(uint8_t*)0x7fff001fee4c = t150;
    *(uint8_t*)0x7fff001fee4b = t151;
    *(uint8_t*)0x7fff001fee4a = t152;
    *(uint8_t*)0x7fff001fee49 = t153;
    *(uint64_t*)0x7fff001fee48 = v2059;

    // 0x18039013e: mov qword ptr [rsp + 0x20], rax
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
    *(uint8_t*)0x7fff001fee7f = t154;
    *(uint8_t*)0x7fff001fee7e = t155;
    *(uint8_t*)0x7fff001fee7d = t156;
    *(uint8_t*)0x7fff001fee7c = t157;
    *(uint8_t*)0x7fff001fee7b = t158;
    *(uint8_t*)0x7fff001fee7a = t159;
    *(uint8_t*)0x7fff001fee79 = t160;
    *(uint64_t*)0x7fff001fee78 = v2050;

    // 0x180390153: movups xmmword ptr [rsp + 0x48], xmm11
    *(uint8_t*)0x7fff001fee87 = 0x0;
    *(uint8_t*)0x7fff001fee86 = 0x0;
    *(uint8_t*)0x7fff001fee85 = 0x0;
    *(uint8_t*)0x7fff001fee84 = 0x0;
    *(uint8_t*)0x7fff001fee83 = 0x0;
    *(uint8_t*)0x7fff001fee82 = 0x0;
    *(uint8_t*)0x7fff001fee81 = 0x0;
    *(uint128_t*)0x7fff001fee80 = 0x0;

    // 0x180390247: push rax
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t161;
    *(uint8_t*)0x7fff001fee26 = t162;
    *(uint8_t*)0x7fff001fee25 = t163;
    *(uint8_t*)0x7fff001fee24 = t164;
    *(uint8_t*)0x7fff001fee23 = t165;
    *(uint8_t*)0x7fff001fee22 = t166;
    *(uint8_t*)0x7fff001fee21 = t167;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x180390259: mov qword ptr [rsp + 0x70], rbx
    *(uint64_t*)0x7fff001fee90 = v2234;

    // 0x18039015e: movups xmmword ptr [rsp + 0x60], xmm8
    *(uint128_t*)0x7fff001fee98 = 0x0;

    // 0x180390164: movups xmmword ptr [rsp + 0x70], xmm7
    *(uint128_t*)0x7fff001feea8 = 0x0;

    // 0x180390169: mov qword ptr [rsp + 0x80], rcx
    *(uint8_t*)0x7fff001feebf = t168;
    *(uint8_t*)0x7fff001feebe = t169;
    *(uint8_t*)0x7fff001feebd = t170;
    *(uint8_t*)0x7fff001feebc = t171;
    *(uint8_t*)0x7fff001feebb = t172;
    *(uint8_t*)0x7fff001feeba = t173;
    *(uint8_t*)0x7fff001feeb9 = t174;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t175;
    *(uint8_t*)0x7fff001feec6 = t176;
    *(uint8_t*)0x7fff001feec5 = t177;
    *(uint8_t*)0x7fff001feec4 = t178;
    *(uint8_t*)0x7fff001feec3 = t179;
    *(uint8_t*)0x7fff001feec2 = t180;
    *(uint8_t*)0x7fff001feec1 = t181;
    *(uint64_t*)0x7fff001feec0 = v2049;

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
    *(uint8_t*)0x7fff001feee7 = t182;
    *(uint8_t*)0x7fff001feee6 = t183;
    *(uint8_t*)0x7fff001feee5 = t184;
    *(uint8_t*)0x7fff001feee4 = t185;
    *(uint8_t*)0x7fff001feee3 = t186;
    *(uint8_t*)0x7fff001feee2 = t187;
    *(uint8_t*)0x7fff001feee1 = t188;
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
    *(uint8_t*)0x7fff001feeff = t189;
    *(uint8_t*)0x7fff001feefe = t190;
    *(uint8_t*)0x7fff001feefd = t191;
    *(uint8_t*)0x7fff001feefc = t192;
    *(uint8_t*)0x7fff001feefb = t193;
    *(uint8_t*)0x7fff001feefa = t194;
    *(uint8_t*)0x7fff001feef9 = t195;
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
    *(uint8_t*)0x7fff001fef0f = t196;
    *(uint8_t*)0x7fff001fef0e = t197;
    *(uint8_t*)0x7fff001fef0d = t198;
    *(uint8_t*)0x7fff001fef0c = t199;
    *(uint8_t*)0x7fff001fef0b = t200;
    *(uint8_t*)0x7fff001fef0a = t201;
    *(uint8_t*)0x7fff001fef09 = t202;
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
    *(uint128_t*)0x7fff001fef20 = 0x0;

    // 0x1803901ce: mov qword ptr [rsp + 0xf8], rbx
    *(uint8_t*)0x7fff001fef37 = t203;
    *(uint8_t*)0x7fff001fef36 = t204;
    *(uint8_t*)0x7fff001fef35 = t205;
    *(uint8_t*)0x7fff001fef34 = t206;
    *(uint8_t*)0x7fff001fef33 = t207;
    *(uint8_t*)0x7fff001fef32 = t208;
    *(uint8_t*)0x7fff001fef31 = t209;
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
    *(uint8_t*)0x7fff001fef57 = 0x0;
    *(uint8_t*)0x7fff001fef56 = 0x0;
    *(uint8_t*)0x7fff001fef55 = 0x0;
    *(uint8_t*)0x7fff001fef54 = 0x0;
    *(uint8_t*)0x7fff001fef53 = 0x0;
    *(uint8_t*)0x7fff001fef52 = 0x0;
    *(uint8_t*)0x7fff001fef51 = 0x0;
    *(uint128_t*)0x7fff001fef50 = 0x0;

    // 0x1803901ef: mov qword ptr [rsp + 0x128], rsi
    *(uint8_t*)0x7fff001fef67 = t210;
    *(uint8_t*)0x7fff001fef66 = t211;
    *(uint8_t*)0x7fff001fef65 = t212;
    *(uint8_t*)0x7fff001fef64 = t213;
    *(uint8_t*)0x7fff001fef63 = t214;
    *(uint8_t*)0x7fff001fef62 = t215;
    *(uint8_t*)0x7fff001fef61 = t216;
    *(uint64_t*)0x7fff001fef60 = v2058;

    // 0x1803901f7: movups xmmword ptr [rsp + 0x130], xmm9
    *(uint128_t*)0x7fff001fef68 = 0x0;

    // 0x180390200: mov qword ptr [rsp + 0x140], r13
    *(uint8_t*)0x7fff001fef7f = t217;
    *(uint8_t*)0x7fff001fef7e = t218;
    *(uint8_t*)0x7fff001fef7d = t219;
    *(uint8_t*)0x7fff001fef7c = t220;
    *(uint8_t*)0x7fff001fef7b = t221;
    *(uint8_t*)0x7fff001fef7a = t222;
    *(uint8_t*)0x7fff001fef79 = t223;
    *(uint64_t*)0x7fff001fef78 = v2053;

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t224;
    *(uint8_t*)0x7fff001fefbe = t225;
    *(uint8_t*)0x7fff001fefbd = t226;
    *(uint8_t*)0x7fff001fefbc = t227;
    *(uint8_t*)0x7fff001fefbb = t228;
    *(uint8_t*)0x7fff001fefba = t229;
    *(uint8_t*)0x7fff001fefb9 = t230;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803a547b: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x180859251: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x180859262: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1810ddaae: push rbp
    *(uint8_t*)0x7fff001fee37 = t224;
    *(uint8_t*)0x7fff001fee36 = t225;
    *(uint8_t*)0x7fff001fee35 = t226;
    *(uint8_t*)0x7fff001fee34 = t227;
    *(uint8_t*)0x7fff001fee33 = t228;
    *(uint8_t*)0x7fff001fee32 = t229;
    *(uint8_t*)0x7fff001fee31 = t230;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1810ddabd: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = 0xda;
    *(uint8_t*)0x7fff001fed7e = 0x81;
    *(uint8_t*)0x7fff001fed7d = 0x7b;
    *(uint8_t*)0x7fff001fed7c = 0x6b;
    *(uint8_t*)0x7fff001fed7b = 0x27;
    *(uint8_t*)0x7fff001fed7a = 0x2e;
    *(uint8_t*)0x7fff001fed79 = 0x9a;
    *(uint64_t*)0x7fff001fed78 = v2792;

    // 0x1810ddac9: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t231;
    *(uint8_t*)0x7fff001fedee = t232;
    *(uint8_t*)0x7fff001feded = t233;
    *(uint8_t*)0x7fff001fedec = t234;
    *(uint8_t*)0x7fff001fedeb = t235;
    *(uint8_t*)0x7fff001fedea = t236;
    *(uint8_t*)0x7fff001fede9 = t237;
    *(uint64_t*)0x7fff001fede8 = v2805;

    // 0x1810ddad2: mov qword ptr [rbp - 0x188], r14
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x1;
    *(uint8_t*)0x7fff001fecab = 0x7f;
    *(uint8_t*)0x7fff001fecaa = 0xff;
    *(uint8_t*)0x7fff001feca9 = 0xb6;
    *(uint64_t*)0x7fff001feca8 = v2818;

    // 0x1810ddb02: cmp rdx, rax
    *(bytes<0>*)<sym> = 0xf9858d18b36a06cf;

    // 0x1810ddb08: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v2861;

    // 0x1810ddb1b: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0xf9858d18b36a06d0;

    // 0x1810ddb4c: mov qword ptr [rbp - 0x70], rdi
    *(uint64_t*)0x7fff001fedc0 = v2927;

    // 0x1810ddb62: mov qword ptr [rbp - 0x178], rdi
    *(uint8_t*)0x7fff001fecbf = t238;
    *(uint8_t*)0x7fff001fecbe = t239;
    *(uint8_t*)0x7fff001fecbd = t240;
    *(uint8_t*)0x7fff001fecbc = t241;
    *(uint8_t*)0x7fff001fecbb = t242;
    *(uint8_t*)0x7fff001fecba = t243;
    *(uint8_t*)0x7fff001fecb9 = t244;
    *(uint64_t*)0x7fff001fecb8 = v2960;

    // 0x1810ddb71: mov qword ptr [rbp - 0x158], rdi
    *(uint8_t*)0x7fff001fecdf = t245;
    *(uint8_t*)0x7fff001fecde = t246;
    *(uint8_t*)0x7fff001fecdd = t247;
    *(uint8_t*)0x7fff001fecdc = t248;
    *(uint8_t*)0x7fff001fecdb = t249;
    *(uint8_t*)0x7fff001fecda = t250;
    *(uint8_t*)0x7fff001fecd9 = t251;
    *(uint64_t*)0x7fff001fecd8 = v2973;

    // 0x1810ddb80: mov qword ptr [rbp - 0x160], rdi
    *(uint8_t*)0x7fff001fecd7 = t252;
    *(uint8_t*)0x7fff001fecd6 = t253;
    *(uint8_t*)0x7fff001fecd5 = t254;
    *(uint8_t*)0x7fff001fecd4 = t255;
    *(uint8_t*)0x7fff001fecd3 = t256;
    *(uint8_t*)0x7fff001fecd2 = t257;
    *(uint8_t*)0x7fff001fecd1 = t258;
    *(uint64_t*)0x7fff001fecd0 = v2986;

    // 0x1810ddb8f: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x60;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x4;
    *(uint64_t*)0x7fff001fecf8 = v2999;

    // 0x1810ddb9e: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t259;
    *(uint8_t*)0x7fff001fedd6 = t260;
    *(uint8_t*)0x7fff001fedd5 = t261;
    *(uint8_t*)0x7fff001fedd4 = t262;
    *(uint8_t*)0x7fff001fedd3 = t263;
    *(uint8_t*)0x7fff001fedd2 = t264;
    *(uint8_t*)0x7fff001fedd1 = t265;
    *(uint64_t*)0x7fff001fedd0 = v3012;

    // 0x1810ddbaa: mov qword ptr [rbp - 0xa8], rdi
    *(uint8_t*)0x7fff001fed8f = t266;
    *(uint8_t*)0x7fff001fed8e = t267;
    *(uint8_t*)0x7fff001fed8d = t268;
    *(uint8_t*)0x7fff001fed8c = t269;
    *(uint8_t*)0x7fff001fed8b = t270;
    *(uint8_t*)0x7fff001fed8a = t271;
    *(uint8_t*)0x7fff001fed89 = t272;
    *(uint64_t*)0x7fff001fed88 = v3025;

    // 0x1810ddbb9: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v3038;

    // 0x1810ddbc5: mov qword ptr [rbp - 0xb0], rdi
    *(uint8_t*)0x7fff001fed87 = t273;
    *(uint8_t*)0x7fff001fed86 = t274;
    *(uint8_t*)0x7fff001fed85 = t275;
    *(uint8_t*)0x7fff001fed84 = t276;
    *(uint8_t*)0x7fff001fed83 = t277;
    *(uint8_t*)0x7fff001fed82 = t278;
    *(uint8_t*)0x7fff001fed81 = t279;
    *(uint64_t*)0x7fff001fed80 = v3051;

    // 0x1810ddbed: mov qword ptr [rbp - 0x180], r11
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint64_t*)0x7fff001fecb0 = v3072;

    // 0x1810ddc65: mov qword ptr [rbp - 0x150], rdi
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v3189;

    // 0x1810ddc90: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v2895;

    // 0x1810ddca4: mov dword ptr [r8 + rdi], r11d
    *(uint8_t*)0x7fff001ff02b = 0x0;
    *(uint8_t*)0x7fff001ff02a = 0x0;
    *(uint8_t*)0x7fff001ff029 = 0x0;
    *(uint8_t*)0x7fff001ff028 = 0x0;
    *(uint32_t*)0x7fff001ff028 = 0x0;

    // 0x1810ddd02: mov qword ptr [rbp - 0x40], r11
    *(uint64_t*)0x7fff001fedf0 = v3358;

    // 0x1810ddd13: mov qword ptr [rbp - 0x30], r14
    *(uint64_t*)0x7fff001fee00 = v3379;

    // 0x1810ddd1a: mov qword ptr [rbp - 0x38], r9
    *(uint8_t*)0x7fff001fedff = t280;
    *(uint8_t*)0x7fff001fedfe = t281;
    *(uint8_t*)0x7fff001fedfd = t282;
    *(uint8_t*)0x7fff001fedfc = t283;
    *(uint8_t*)0x7fff001fedfb = t284;
    *(uint8_t*)0x7fff001fedfa = t285;
    *(uint8_t*)0x7fff001fedf9 = t286;
    *(uint64_t*)0x7fff001fedf8 = v3398;

    // 0x1810ddd2b: mov qword ptr [rbp - 0x100], r9
    *(uint8_t*)0x7fff001fed37 = 0x95;
    *(uint8_t*)0x7fff001fed36 = 0x12;
    *(uint8_t*)0x7fff001fed35 = 0xd6;
    *(uint8_t*)0x7fff001fed34 = 0xfe;
    *(uint8_t*)0x7fff001fed33 = 0xda;
    *(uint8_t*)0x7fff001fed32 = 0x60;
    *(uint8_t*)0x7fff001fed31 = 0xf4;
    *(uint64_t*)0x7fff001fed30 = v3419;

    // 0x1810ddd35: mov qword ptr [rbp - 0x108], r15
    *(uint8_t*)0x7fff001fed2f = t287;
    *(uint8_t*)0x7fff001fed2e = t288;
    *(uint8_t*)0x7fff001fed2d = t289;
    *(uint8_t*)0x7fff001fed2c = t290;
    *(uint8_t*)0x7fff001fed2b = t291;
    *(uint8_t*)0x7fff001fed2a = t292;
    *(uint8_t*)0x7fff001fed29 = t293;
    *(uint64_t*)0x7fff001fed28 = v3438;

    // 0x1810ddd49: mov qword ptr [rbp - 0x120], rdx
    *(uint8_t*)0x7fff001fed17 = 0x26;
    *(uint8_t*)0x7fff001fed16 = 0x36;
    *(uint8_t*)0x7fff001fed15 = 0x3;
    *(uint8_t*)0x7fff001fed14 = 0x4;
    *(uint8_t*)0x7fff001fed13 = 0x16;
    *(uint8_t*)0x7fff001fed12 = 0x11;
    *(uint8_t*)0x7fff001fed11 = 0xab;
    *(uint64_t*)0x7fff001fed10 = v3459;

    // 0x1810ddd5d: mov qword ptr [rbp - 0x110], r9
    *(uint8_t*)0x7fff001fed27 = 0xff;
    *(uint8_t*)0x7fff001fed26 = 0xff;
    *(uint8_t*)0x7fff001fed25 = 0xff;
    *(uint8_t*)0x7fff001fed24 = 0xff;
    *(uint8_t*)0x7fff001fed23 = 0xff;
    *(uint8_t*)0x7fff001fed22 = 0xff;
    *(uint8_t*)0x7fff001fed21 = 0xff;
    *(uint64_t*)0x7fff001fed20 = v3479;

    // 0x1810ddd67: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = t294;
    *(uint8_t*)0x7fff001fed1e = t295;
    *(uint8_t*)0x7fff001fed1d = t296;
    *(uint8_t*)0x7fff001fed1c = t297;
    *(uint8_t*)0x7fff001fed1b = t298;
    *(uint8_t*)0x7fff001fed1a = t299;
    *(uint8_t*)0x7fff001fed19 = t300;
    *(uint64_t*)0x7fff001fed18 = v3498;

    // 0x1810ddd7a: cmp rcx, r11
    *(bytes<0>*)<sym> = 0x9044fc1e647933fa;

    // 0x1810ddd8d: mov dword ptr [r11 + r10], esi
    *(uint8_t*)0x7fff001ff023 = 0x0;
    *(uint8_t*)0x7fff001ff022 = 0x0;
    *(uint8_t*)0x7fff001ff021 = 0x0;
    *(uint8_t*)0x7fff001ff020 = 0x0;
    *(uint32_t*)0x7fff001ff020 = 0x0;

    // 0x1810ddd9b: mov qword ptr [rbp - 0x170], r12
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x7f;
    *(uint8_t*)0x7fff001fecc4 = 0xff;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x1f;
    *(uint8_t*)0x7fff001fecc1 = 0xee;
    *(uint64_t*)0x7fff001fecc0 = v2673;

    // 0x1810ddda4: cmp rcx, rsi
    *(bytes<0>*)<sym> = 0xd4cce8b4c17e88da;

    // 0x1810dddb9: cmp rcx, rsi
    *(bytes<0>*)<sym> = 0xd4cce8b4c17e88d9;

    // 0x1810dddbf: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v3596;

    // 0x1810dddcc: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v3536;

    // 0x1810ddde8: mov qword ptr [rbp - 0x148], rax
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v3653;

    // 0x1810dde27: mov qword ptr [rbp - 0x168], rsi
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v3717;

    // 0x1810dde4b: mov qword ptr [rbp - 0x140], rdi
    *(uint8_t*)0x7fff001fecf7 = 0xf;
    *(uint8_t*)0x7fff001fecf6 = 0xed;
    *(uint8_t*)0x7fff001fecf5 = 0x4a;
    *(uint8_t*)0x7fff001fecf4 = 0x79;
    *(uint8_t*)0x7fff001fecf3 = 0x4b;
    *(uint8_t*)0x7fff001fecf2 = 0x4c;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v3749;

    // 0x1810dde71: mov qword ptr [rbp - 0xa0], rbx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x7f;
    *(uint8_t*)0x7fff001fed94 = 0xff;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x1f;
    *(uint8_t*)0x7fff001fed91 = 0xf0;
    *(uint64_t*)0x7fff001fed90 = v2831;

    // 0x1810ddea5: mov qword ptr [rbp - 0x20], r9
    *(uint64_t*)0x7fff001fee10 = v3577;

    // 0x1810ddee9: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = 0xf0;
    *(uint8_t*)0x7fff001fed06 = 0x13;
    *(uint8_t*)0x7fff001fed05 = 0x35;
    *(uint8_t*)0x7fff001fed04 = 0x85;
    *(uint8_t*)0x7fff001fed03 = 0xb4;
    *(uint8_t*)0x7fff001fed02 = 0xd3;
    *(uint8_t*)0x7fff001fed01 = 0xec;
    *(uint64_t*)0x7fff001fed00 = v3941;

    // 0x1810ddef9: mov r11d, r12d
    *(bytes<0>*)<sym> = t301;

    // 0x1810ddefc: and r11d, edi
    *(bytes<0>*)<sym> = t302;

    // 0x1810ddf02: lea esi, [r8 + r12]
    *(bytes<0>*)<sym> = t301;

    // 0x1810ddf06: and esi, edi
    *(bytes<0>*)<sym> = t303;

    // 0x1810ddf08: mov qword ptr [rbp - 0x28], r8
    *(uint64_t*)0x7fff001fee08 = v3910;

    // 0x1810ddf17: mov r15d, r14d
    *(bytes<0>*)<sym> = t304;

    // 0x1810ddf1a: and r15d, edi
    *(bytes<0>*)<sym> = t305;

    // 0x1810ddf20: cmp r11d, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1810ddf2a: add r14d, r8d
    *(bytes<0>*)<sym> = t304;

    // 0x1810ddf2d: and edi, r14d
    *(bytes<0>*)<sym> = t306;

    // 0x1810ddf45: add r14d, r11d
    *(bytes<0>*)<sym> = t307;

    // 0x1810ddf4b: cmp r15d, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1810ddf54: test r8d, 0xffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1810ddf7c: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = t308;
    *(uint8_t*)0x7fff001fed3e = t309;
    *(uint8_t*)0x7fff001fed3d = t310;
    *(uint8_t*)0x7fff001fed3c = t311;
    *(uint8_t*)0x7fff001fed3b = t312;
    *(uint8_t*)0x7fff001fed3a = t313;
    *(uint8_t*)0x7fff001fed39 = t314;
    *(uint64_t*)0x7fff001fed38 = v4176;

    // 0x1810ddfd8: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = 0xd5;
    *(uint8_t*)0x7fff001fed46 = 0x33;
    *(uint8_t*)0x7fff001fed45 = 0x61;
    *(uint8_t*)0x7fff001fed44 = 0xe3;
    *(uint8_t*)0x7fff001fed43 = 0xa4;
    *(uint8_t*)0x7fff001fed42 = 0xbd;
    *(uint8_t*)0x7fff001fed41 = 0x7;
    *(uint64_t*)0x7fff001fed40 = v4284;

    // 0x1810de0c4: mov qword ptr [rbp - 0xe0], rdx
    *(uint8_t*)0x7fff001fed57 = t315;
    *(uint8_t*)0x7fff001fed56 = t316;
    *(uint8_t*)0x7fff001fed55 = t317;
    *(uint8_t*)0x7fff001fed54 = t318;
    *(uint8_t*)0x7fff001fed53 = t319;
    *(uint8_t*)0x7fff001fed52 = t320;
    *(uint8_t*)0x7fff001fed51 = t321;
    *(uint64_t*)0x7fff001fed50 = v4557;

    // 0x1810de0ce: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = 0xd6;
    *(uint8_t*)0x7fff001fed0e = 0x44;
    *(uint8_t*)0x7fff001fed0d = 0x73;
    *(uint8_t*)0x7fff001fed0c = 0xcf;
    *(uint8_t*)0x7fff001fed0b = 0x8a;
    *(uint8_t*)0x7fff001fed0a = 0xa3;
    *(uint8_t*)0x7fff001fed09 = 0x82;
    *(uint64_t*)0x7fff001fed08 = v4576;

    // 0x1810de125: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xcf54a9e56ac2309e;

    // 0x1810de133: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v4692;

    // 0x1810de1ec: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v4905;

    // 0x1810de24c: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x5fac2bb798a95164;

    // 0x1810de280: mov qword ptr [rbp - 0x80], r9
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v5076;

    // 0x1810de28e: mov qword ptr [rbp - 0xe8], r11
    *(uint8_t*)0x7fff001fed4f = 0x96;
    *(uint8_t*)0x7fff001fed4e = 0x2f;
    *(uint8_t*)0x7fff001fed4d = 0x6c;
    *(uint8_t*)0x7fff001fed4c = 0x78;
    *(uint8_t*)0x7fff001fed4b = 0x67;
    *(uint8_t*)0x7fff001fed4a = 0xc9;
    *(uint8_t*)0x7fff001fed49 = 0xe9;
    *(uint64_t*)0x7fff001fed48 = v5105;

    // 0x1810de358: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = t322;
    *(uint8_t*)0x7fff001fed66 = t323;
    *(uint8_t*)0x7fff001fed65 = t324;
    *(uint8_t*)0x7fff001fed64 = t325;
    *(uint8_t*)0x7fff001fed63 = t326;
    *(uint8_t*)0x7fff001fed62 = t327;
    *(uint8_t*)0x7fff001fed61 = t328;
    *(uint64_t*)0x7fff001fed60 = v5322;

    // 0x1810de376: mov qword ptr [rbp - 0xc8], r8
    *(uint8_t*)0x7fff001fed6f = t329;
    *(uint8_t*)0x7fff001fed6e = t330;
    *(uint8_t*)0x7fff001fed6d = t331;
    *(uint8_t*)0x7fff001fed6c = t332;
    *(uint8_t*)0x7fff001fed6b = t333;
    *(uint8_t*)0x7fff001fed6a = t334;
    *(uint8_t*)0x7fff001fed69 = t335;
    *(uint64_t*)0x7fff001fed68 = v5362;

    // 0x1810de380: mov qword ptr [rbp - 0xc0], r15
    *(uint8_t*)0x7fff001fed77 = 0x66;
    *(uint8_t*)0x7fff001fed76 = 0xd6;
    *(uint8_t*)0x7fff001fed75 = 0x3c;
    *(uint8_t*)0x7fff001fed74 = 0xb6;
    *(uint8_t*)0x7fff001fed73 = 0xb6;
    *(uint8_t*)0x7fff001fed72 = 0x68;
    *(uint8_t*)0x7fff001fed71 = 0x68;
    *(uint64_t*)0x7fff001fed70 = v4196;

    // 0x1810de38c: mov byte ptr [rbp - 1], cl
    *(uint8_t*)0x7fff001fee2f = 0xe6;

    // 0x1810de3a8: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v5427;

    // 0x1810de40c: mov qword ptr [rbp - 0x10], rsi
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5535;

    // 0x1810de43c: mov qword ptr [rbp - 0xd8], rsi
    *(uint8_t*)0x7fff001fed5f = t336;
    *(uint8_t*)0x7fff001fed5e = t337;
    *(uint8_t*)0x7fff001fed5d = t338;
    *(uint8_t*)0x7fff001fed5c = t339;
    *(uint8_t*)0x7fff001fed5b = t340;
    *(uint8_t*)0x7fff001fed5a = t341;
    *(uint8_t*)0x7fff001fed59 = t342;
    *(uint64_t*)0x7fff001fed58 = v5604;

    // 0x1810de52a: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v5872;

    // 0x1810de577: cmp rax, rcx
    *(bytes<0>*)<sym> = 0xde03705b116996fa;

    // 0x1810de5e2: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5984;

    // 0x1810de5ed: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x4e;
    *(uint8_t*)0x7fff001fee1e = 0xd7;
    *(uint8_t*)0x7fff001fee1d = 0xd9;
    *(uint8_t*)0x7fff001fee1c = 0x4d;
    *(uint8_t*)0x7fff001fee1b = 0x2f;
    *(uint8_t*)0x7fff001fee1a = 0xb6;
    *(uint8_t*)0x7fff001fee19 = 0xb4;
    *(uint64_t*)0x7fff001fee18 = v6132;

    // 0x1810de61e: movzx eax, cl
    *(bytes<0>*)<sym> = t343;
    *(bytes<0>*)<sym> = t344;

    // 0x1810de675: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v6288;

    // 0x1810de67c: mov qword ptr [rbp - 0x30], r14
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v6279;

    // 0x1810de6ad: mov qword ptr [rbp - 0x40], rdi
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x1;
    *(uint8_t*)0x7fff001fedf3 = 0x80;
    *(uint8_t*)0x7fff001fedf2 = 0x30;
    *(uint8_t*)0x7fff001fedf1 = 0x48;
    *(uint64_t*)0x7fff001fedf0 = v6371;

    // 0x1810de6b9: mov qword ptr [rbp - 0x38], r8
    *(uint8_t*)0x7fff001fedff = t345;
    *(uint8_t*)0x7fff001fedfe = t346;
    *(uint8_t*)0x7fff001fedfd = t347;
    *(uint8_t*)0x7fff001fedfc = t348;
    *(uint8_t*)0x7fff001fedfb = t349;
    *(uint8_t*)0x7fff001fedfa = t350;
    *(uint8_t*)0x7fff001fedf9 = t351;
    *(uint64_t*)0x7fff001fedf8 = v6392;

    // 0x1810de706: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x7f;
    *(uint8_t*)0x7fff001fedec = 0xff;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x1f;
    *(uint8_t*)0x7fff001fede9 = 0xf3;
    *(uint64_t*)0x7fff001fede8 = v6486;

    // 0x1810de803: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v6794;

    // 0x1810de80e: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v6816;

    // 0x1810de823: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = t352;
    *(uint8_t*)0x7fff001fee0e = t353;
    *(uint8_t*)0x7fff001fee0d = t354;
    *(uint8_t*)0x7fff001fee0c = t355;
    *(uint8_t*)0x7fff001fee0b = t356;
    *(uint8_t*)0x7fff001fee0a = t357;
    *(uint8_t*)0x7fff001fee09 = t358;
    *(uint64_t*)0x7fff001fee08 = v6849;

    // 0x1810de855: cmp rdx, 1
    *(bytes<0>*)<sym> = t359;

    // 0x1810de859: adc esi, -1
    *(bytes<0>*)<sym> = t360;

    // 0x1810de85c: sub esi, r15d
    *(bytes<0>*)<sym> = t361;

    // 0x1810de862: cmp r9, rcx
    *(bytes<0>*)<sym> = v6948;

    // 0x1810de865: adc esi, 0
    *(bytes<0>*)<sym> = t362;

    // 0x1810de87d: mov qword ptr [rcx + rax], rdx
    *(uint8_t*)0x7fff001feca7 = t363;
    *(uint8_t*)0x7fff001feca6 = t364;
    *(uint8_t*)0x7fff001feca5 = t365;
    *(uint8_t*)0x7fff001feca4 = t366;
    *(uint8_t*)0x7fff001feca3 = t367;
    *(uint8_t*)0x7fff001feca2 = t368;
    *(uint8_t*)0x7fff001feca1 = t369;
    *(uint64_t*)0x7fff001feca0 = v6976;

    // 0x1810de8c5: mov qword ptr [rcx + r15], r12
    *(uint8_t*)0x7fff001feca7 = t370;
    *(uint8_t*)0x7fff001feca6 = t371;
    *(uint8_t*)0x7fff001feca5 = t372;
    *(uint8_t*)0x7fff001feca4 = t373;
    *(uint8_t*)0x7fff001feca3 = t374;
    *(uint8_t*)0x7fff001feca2 = t375;
    *(uint8_t*)0x7fff001feca1 = t376;
    *(uint64_t*)0x7fff001feca0 = v7047;

    // 0x1810de994: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v7293;

    // 0x1810de99c: mov qword ptr [r12 + 8], rax
    *(uint8_t*)0x7fff001fee4f = t377;
    *(uint8_t*)0x7fff001fee4e = t378;
    *(uint8_t*)0x7fff001fee4d = t379;
    *(uint8_t*)0x7fff001fee4c = t380;
    *(uint8_t*)0x7fff001fee4b = t381;
    *(uint8_t*)0x7fff001fee4a = t382;
    *(uint8_t*)0x7fff001fee49 = t383;
    *(uint64_t*)0x7fff001fee48 = v7306;

    // 0x1810de9a5: mov qword ptr [r12 + 0x38], rax
    *(uint8_t*)0x7fff001fee7f = 0x0;
    *(uint8_t*)0x7fff001fee7e = 0x0;
    *(uint8_t*)0x7fff001fee7d = 0x0;
    *(uint8_t*)0x7fff001fee7c = 0x1;
    *(uint8_t*)0x7fff001fee7b = 0x80;
    *(uint8_t*)0x7fff001fee7a = 0x30;
    *(uint8_t*)0x7fff001fee79 = 0x48;
    *(uint64_t*)0x7fff001fee78 = v7319;

    // 0x1810de9ae: mov qword ptr [r12 + 0x78], rax
    *(uint64_t*)0x7fff001feeb8 = v7332;

    // 0x1810de9b3: mov qword ptr [r12 + 0x80], r11
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0x0;
    *(uint8_t*)0x7fff001feec4 = 0x0;
    *(uint8_t*)0x7fff001feec3 = 0x0;
    *(uint8_t*)0x7fff001feec2 = 0x0;
    *(uint8_t*)0x7fff001feec1 = 0x0;
    *(uint64_t*)0x7fff001feec0 = v6579;

    // 0x1810de9bf: mov qword ptr [r12 + 0x88], rax
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint64_t*)0x7fff001feec8 = v7356;

    // 0x1810de9cb: mov qword ptr [r12 + 0xa0], rax
    *(uint8_t*)0x7fff001feee7 = t384;
    *(uint8_t*)0x7fff001feee6 = t385;
    *(uint8_t*)0x7fff001feee5 = t386;
    *(uint8_t*)0x7fff001feee4 = t387;
    *(uint8_t*)0x7fff001feee3 = t388;
    *(uint8_t*)0x7fff001feee2 = t389;
    *(uint8_t*)0x7fff001feee1 = t390;
    *(uint64_t*)0x7fff001feee0 = v7369;

    // 0x1810de9d3: mov qword ptr [r12 + 0xb8], r8
    *(uint8_t*)0x7fff001feeff = t391;
    *(uint8_t*)0x7fff001feefe = t392;
    *(uint8_t*)0x7fff001feefd = t393;
    *(uint8_t*)0x7fff001feefc = t394;
    *(uint8_t*)0x7fff001feefb = t395;
    *(uint8_t*)0x7fff001feefa = t396;
    *(uint8_t*)0x7fff001feef9 = t397;
    *(uint64_t*)0x7fff001feef8 = v6601;

    // 0x1810de9db: mov qword ptr [r12 + 0xc8], rdi
    *(uint8_t*)0x7fff001fef0f = 0x0;
    *(uint8_t*)0x7fff001fef0e = 0x0;
    *(uint8_t*)0x7fff001fef0d = 0x0;
    *(uint8_t*)0x7fff001fef0c = 0x0;
    *(uint8_t*)0x7fff001fef0b = 0x0;
    *(uint8_t*)0x7fff001fef0a = 0x0;
    *(uint8_t*)0x7fff001fef09 = 0x0;
    *(uint64_t*)0x7fff001fef08 = v6655;

    // 0x1810de9e3: mov qword ptr [r12 + 0xf8], r10
    *(uint8_t*)0x7fff001fef3f = t398;
    *(uint8_t*)0x7fff001fef3e = t399;
    *(uint8_t*)0x7fff001fef3d = t400;
    *(uint8_t*)0x7fff001fef3c = t401;
    *(uint8_t*)0x7fff001fef3b = t402;
    *(uint8_t*)0x7fff001fef3a = t403;
    *(uint8_t*)0x7fff001fef39 = t404;
    *(uint64_t*)0x7fff001fef38 = v6763;

    // 0x1810dea25: mov qword ptr [r12 + 0x120], rcx
    *(uint8_t*)0x7fff001fef67 = t405;
    *(uint8_t*)0x7fff001fef66 = t406;
    *(uint8_t*)0x7fff001fef65 = t407;
    *(uint8_t*)0x7fff001fef64 = t408;
    *(uint8_t*)0x7fff001fef63 = t409;
    *(uint8_t*)0x7fff001fef62 = t410;
    *(uint8_t*)0x7fff001fef61 = t411;
    *(uint64_t*)0x7fff001fef60 = v7459;

    // 0x1810dea6e: mov qword ptr [r12 + 0x138], rdx
    *(uint8_t*)0x7fff001fef7f = t412;
    *(uint8_t*)0x7fff001fef7e = t413;
    *(uint8_t*)0x7fff001fef7d = t414;
    *(uint8_t*)0x7fff001fef7c = t415;
    *(uint8_t*)0x7fff001fef7b = t416;
    *(uint8_t*)0x7fff001fef7a = t417;
    *(uint8_t*)0x7fff001fef79 = t418;
    *(uint64_t*)0x7fff001fef78 = v7542;

    // 0x1810deb1f: mov qword ptr [r12 + 0x170], rdi
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v7726;

    // 0x1810deb72: mov qword ptr [r12 + 0x178], rdi
    *(uint8_t*)0x7fff001fefbf = t419;
    *(uint8_t*)0x7fff001fefbe = t420;
    *(uint8_t*)0x7fff001fefbd = t421;
    *(uint8_t*)0x7fff001fefbc = t422;
    *(uint8_t*)0x7fff001fefbb = t423;
    *(uint8_t*)0x7fff001fefba = t424;
    *(uint8_t*)0x7fff001fefb9 = t425;
    *(uint64_t*)0x7fff001fefb8 = v7791;

    // 0x1810debd0: mov qword ptr [r12 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v7908;

    // 0x180402b92: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x40;
    *(uint8_t*)0x7fff001fee39 = 0x2b;
    *(uint64_t*)0x7fff001fee38 = 0x180402b97;

    // 0x180402b9f: call 0x1801231ef
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x40;
    *(uint8_t*)0x7fff001feff9 = 0x2b;
    *(uint64_t*)0x7fff001feff8 = 0x180402ba4;

    // 0x1801231ef: push r15
    *(uint8_t*)0x7fff001feff7 = t426;
    *(uint8_t*)0x7fff001feff6 = t427;
    *(uint8_t*)0x7fff001feff5 = t428;
    *(uint8_t*)0x7fff001feff4 = t429;
    *(uint8_t*)0x7fff001feff3 = t430;
    *(uint8_t*)0x7fff001feff2 = t431;
    *(uint8_t*)0x7fff001feff1 = t432;
    *(uint64_t*)0x7fff001feff0 = v8135;

    // 0x1801231f1: push r14
    *(uint8_t*)0x7fff001fefef = t433;
    *(uint8_t*)0x7fff001fefee = t434;
    *(uint8_t*)0x7fff001fefed = t435;
    *(uint8_t*)0x7fff001fefec = t436;
    *(uint8_t*)0x7fff001fefeb = t437;
    *(uint8_t*)0x7fff001fefea = t438;
    *(uint8_t*)0x7fff001fefe9 = t439;
    *(uint64_t*)0x7fff001fefe8 = v8139;

    // 0x1801231f3: push r13
    *(uint8_t*)0x7fff001fefe7 = t440;
    *(uint8_t*)0x7fff001fefe6 = t441;
    *(uint8_t*)0x7fff001fefe5 = t442;
    *(uint8_t*)0x7fff001fefe4 = t443;
    *(uint8_t*)0x7fff001fefe3 = t444;
    *(uint8_t*)0x7fff001fefe2 = t445;
    *(uint8_t*)0x7fff001fefe1 = t446;
    *(uint64_t*)0x7fff001fefe0 = v8159;

    // 0x1801231f5: push r12
    *(uint8_t*)0x7fff001fefdf = t447;
    *(uint8_t*)0x7fff001fefde = t448;
    *(uint8_t*)0x7fff001fefdd = t449;
    *(uint8_t*)0x7fff001fefdc = t450;
    *(uint8_t*)0x7fff001fefdb = t451;
    *(uint8_t*)0x7fff001fefda = t452;
    *(uint8_t*)0x7fff001fefd9 = t453;
    *(uint64_t*)0x7fff001fefd8 = v8149;

    // 0x1801231f7: push rsi
    *(uint8_t*)0x7fff001fefd7 = t454;
    *(uint8_t*)0x7fff001fefd6 = t455;
    *(uint8_t*)0x7fff001fefd5 = t456;
    *(uint8_t*)0x7fff001fefd4 = t457;
    *(uint8_t*)0x7fff001fefd3 = t458;
    *(uint8_t*)0x7fff001fefd2 = t459;
    *(uint8_t*)0x7fff001fefd1 = t460;
    *(uint64_t*)0x7fff001fefd0 = v8155;

    // 0x1801231f8: push rdi
    *(uint8_t*)0x7fff001fefcf = t461;
    *(uint8_t*)0x7fff001fefce = t462;
    *(uint8_t*)0x7fff001fefcd = t463;
    *(uint8_t*)0x7fff001fefcc = t464;
    *(uint8_t*)0x7fff001fefcb = t465;
    *(uint8_t*)0x7fff001fefca = t466;
    *(uint8_t*)0x7fff001fefc9 = t467;
    *(uint64_t*)0x7fff001fefc8 = v8113;

    // 0x1801231f9: push rbp
    *(uint8_t*)0x7fff001fefc7 = t468;
    *(uint8_t*)0x7fff001fefc6 = t469;
    *(uint8_t*)0x7fff001fefc5 = t470;
    *(uint8_t*)0x7fff001fefc4 = t471;
    *(uint8_t*)0x7fff001fefc3 = t472;
    *(uint8_t*)0x7fff001fefc2 = t473;
    *(uint8_t*)0x7fff001fefc1 = t474;
    *(uint64_t*)0x7fff001fefc0 = v8169;

    // 0x1801231fa: push rbx
    *(uint8_t*)0x7fff001fefbf = t475;
    *(uint8_t*)0x7fff001fefbe = t476;
    *(uint8_t*)0x7fff001fefbd = t477;
    *(uint8_t*)0x7fff001fefbc = t478;
    *(uint8_t*)0x7fff001fefbb = t479;
    *(uint8_t*)0x7fff001fefba = t480;
    *(uint8_t*)0x7fff001fefb9 = t481;
    *(uint64_t*)0x7fff001fefb8 = v8147;

    // 0x180123202: movapd xmmword ptr [rsp + 0xe0], xmm10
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

    // 0x18012320c: movapd xmmword ptr [rsp + 0xd0], xmm9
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

    // 0x180123216: movapd xmmword ptr [rsp + 0xc0], xmm8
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

    // 0x180123220: movapd xmmword ptr [rsp + 0xb0], xmm7
    *(uint8_t*)0x7fff001fef7f = 0x0;
    *(uint8_t*)0x7fff001fef7e = 0x0;
    *(uint8_t*)0x7fff001fef7d = 0x0;
    *(uint8_t*)0x7fff001fef7c = 0x0;
    *(uint8_t*)0x7fff001fef7b = 0x0;
    *(uint8_t*)0x7fff001fef7a = 0x0;
    *(uint8_t*)0x7fff001fef79 = 0x0;
    *(uint8_t*)0x7fff001fef77 = 0x0;
    *(uint8_t*)0x7fff001fef76 = 0x0;
    *(uint8_t*)0x7fff001fef75 = 0x0;
    *(uint8_t*)0x7fff001fef74 = 0x0;
    *(uint8_t*)0x7fff001fef73 = 0x0;
    *(uint8_t*)0x7fff001fef72 = 0x0;
    *(uint8_t*)0x7fff001fef71 = 0x0;
    *(uint128_t*)0x7fff001fef70 = 0x0;

    // 0x180123229: movapd xmmword ptr [rsp + 0xa0], xmm6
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

    // 0x18012323a: mov qword ptr [rax], r9
    *(uint8_t*)0x7fff001ff01f = 0x0;
    *(uint8_t*)0x7fff001ff01e = 0x0;
    *(uint8_t*)0x7fff001ff01d = 0x0;
    *(uint8_t*)0x7fff001ff01c = 0x0;
    *(uint8_t*)0x7fff001ff01b = 0x0;
    *(uint8_t*)0x7fff001ff01a = 0x0;
    *(uint8_t*)0x7fff001ff019 = 0x0;
    *(uint64_t*)0x7fff001ff018 = v8141;

    // 0x18012323d: mov qword ptr [rsp + 0x70], rax
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x7f;
    *(uint8_t*)0x7fff001fef34 = 0xff;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x1f;
    *(uint8_t*)0x7fff001fef31 = 0xf0;
    *(uint64_t*)0x7fff001fef30 = v8390;

    // 0x180123242: mov qword ptr [rsp + 0x98], rax
    *(uint8_t*)0x7fff001fef5f = 0x0;
    *(uint8_t*)0x7fff001fef5e = 0x0;
    *(uint8_t*)0x7fff001fef5d = 0x7f;
    *(uint8_t*)0x7fff001fef5c = 0xff;
    *(uint8_t*)0x7fff001fef5b = 0x0;
    *(uint8_t*)0x7fff001fef5a = 0x1f;
    *(uint8_t*)0x7fff001fef59 = 0xf0;
    *(uint64_t*)0x7fff001fef58 = v8390;

    // 0x18012324a: test r8, r8
    *(bytes<0>*)<sym> = v8119;

    // 0x180123256: mov qword ptr [rsp + 0x60], rcx
    *(uint8_t*)0x7fff001fef27 = 0x0;
    *(uint8_t*)0x7fff001fef26 = 0x0;
    *(uint8_t*)0x7fff001fef25 = 0x7f;
    *(uint8_t*)0x7fff001fef24 = 0xff;
    *(uint8_t*)0x7fff001fef23 = 0x0;
    *(uint8_t*)0x7fff001fef22 = 0x1f;
    *(uint8_t*)0x7fff001fef21 = 0xf3;
    *(uint64_t*)0x7fff001fef20 = v8127;

    // 0x18012325b: mov word ptr [rcx], 0
    *(uint8_t*)0x7fff001ff3f1 = 0x0;
    *(uint8_t*)0x7fff001ff3f0 = 0x0;
    *(uint16_t*)0x7fff001ff3f0 = 0x0;

    // 0x180123260: mov qword ptr [rsp + 0x68], rdx
    *(uint8_t*)0x7fff001fef2f = 0x0;
    *(uint8_t*)0x7fff001fef2e = 0x0;
    *(uint8_t*)0x7fff001fef2d = 0x0;
    *(uint8_t*)0x7fff001fef2c = 0x0;
    *(uint8_t*)0x7fff001fef2b = 0x0;
    *(uint8_t*)0x7fff001fef2a = 0x0;
    *(uint8_t*)0x7fff001fef29 = 0x0;
    *(uint64_t*)0x7fff001fef28 = v8129;

    // 0x180123272: call 0x180185a90
    *(uint8_t*)0x7fff001feebf = 0x0;
    *(uint8_t*)0x7fff001feebe = 0x0;
    *(uint8_t*)0x7fff001feebd = 0x0;
    *(uint8_t*)0x7fff001feebc = 0x1;
    *(uint8_t*)0x7fff001feebb = 0x80;
    *(uint8_t*)0x7fff001feeba = 0x12;
    *(uint8_t*)0x7fff001feeb9 = 0x32;
    *(uint64_t*)0x7fff001feeb8 = 0x180123277;

    // 0x180185a90: push r15
    *(uint8_t*)0x7fff001feeb7 = t426;
    *(uint8_t*)0x7fff001feeb6 = t427;
    *(uint8_t*)0x7fff001feeb5 = t428;
    *(uint8_t*)0x7fff001feeb4 = t429;
    *(uint8_t*)0x7fff001feeb3 = t430;
    *(uint8_t*)0x7fff001feeb2 = t431;
    *(uint8_t*)0x7fff001feeb1 = t432;
    *(uint64_t*)0x7fff001feeb0 = v8135;

    // 0x180185a92: push r14
    *(uint8_t*)0x7fff001feeaf = t433;
    *(uint8_t*)0x7fff001feeae = t434;
    *(uint8_t*)0x7fff001feead = t435;
    *(uint8_t*)0x7fff001feeac = t436;
    *(uint8_t*)0x7fff001feeab = t437;
    *(uint8_t*)0x7fff001feeaa = t438;
    *(uint8_t*)0x7fff001feea9 = t439;
    *(uint64_t*)0x7fff001feea8 = v8139;

    // 0x180185a94: push r12
    *(uint8_t*)0x7fff001feea7 = t447;
    *(uint8_t*)0x7fff001feea6 = t448;
    *(uint8_t*)0x7fff001feea5 = t449;
    *(uint8_t*)0x7fff001feea4 = t450;
    *(uint8_t*)0x7fff001feea3 = t451;
    *(uint8_t*)0x7fff001feea2 = t452;
    *(uint8_t*)0x7fff001feea1 = t453;
    *(uint64_t*)0x7fff001feea0 = v8149;

    // 0x180185a96: push rsi
    *(uint8_t*)0x7fff001fee9f = t454;
    *(uint8_t*)0x7fff001fee9e = t455;
    *(uint8_t*)0x7fff001fee9d = t456;
    *(uint8_t*)0x7fff001fee9c = t457;
    *(uint8_t*)0x7fff001fee9b = t458;
    *(uint8_t*)0x7fff001fee9a = t459;
    *(uint8_t*)0x7fff001fee99 = t460;
    *(uint64_t*)0x7fff001fee98 = v8155;

    // 0x180185a97: push rdi
    *(uint8_t*)0x7fff001fee97 = t461;
    *(uint8_t*)0x7fff001fee96 = t462;
    *(uint8_t*)0x7fff001fee95 = t463;
    *(uint8_t*)0x7fff001fee94 = t464;
    *(uint8_t*)0x7fff001fee93 = t465;
    *(uint8_t*)0x7fff001fee92 = t466;
    *(uint8_t*)0x7fff001fee91 = t467;
    *(uint64_t*)0x7fff001fee90 = v8113;

    // 0x180185a98: push rbx
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x0;
    *(uint8_t*)0x7fff001fee8c = 0x1;
    *(uint8_t*)0x7fff001fee8b = 0x80;
    *(uint8_t*)0x7fff001fee8a = 0x30;
    *(uint8_t*)0x7fff001fee89 = 0x48;
    *(uint64_t*)0x7fff001fee88 = v8433;

    // 0x180185b75: call r9
    *(uint8_t*)0x7fff001fee5f = 0x0;
    *(uint8_t*)0x7fff001fee5e = 0x0;
    *(uint8_t*)0x7fff001fee5d = 0x0;
    *(uint8_t*)0x7fff001fee5c = 0x1;
    *(uint8_t*)0x7fff001fee5b = 0x80;
    *(uint8_t*)0x7fff001fee5a = 0x18;
    *(uint8_t*)0x7fff001fee59 = 0x5b;
    *(uint64_t*)0x7fff001fee58 = 0x180185b78;

    // 0x18000fb76: push rsi
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x0;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x0;
    *(uint64_t*)0x7fff001fee50 = v8564;

    // 0x18000fb77: push rdi
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint64_t*)0x7fff001fee48 = v8635;

    // 0x18000fb78: push rbx
    *(uint8_t*)0x7fff001fee47 = 0x5f;
    *(uint8_t*)0x7fff001fee46 = 0x80;
    *(uint8_t*)0x7fff001fee45 = 0xd0;
    *(uint8_t*)0x7fff001fee44 = 0x93;
    *(uint8_t*)0x7fff001fee43 = 0xcf;
    *(uint8_t*)0x7fff001fee42 = 0x5c;
    *(uint8_t*)0x7fff001fee41 = 0x13;
    *(uint64_t*)0x7fff001fee40 = v8566;

    // 0x18000fbff: test r8, rcx
    *(bytes<0>*)<sym> = 0x1;
```
