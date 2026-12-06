# Devirtualized pseudocode — chain bdll_1803d9dfe

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803d9dfe` |
| seed | `0x2805eb3522bfa621` |
| insns_emulated | `3750` |
| expected_insns | `1069` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xf4c2ebc8ab3a6a33` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1054 |
| raw mem_writes | 6414 |
| stmts after lifting | 2382 |
| constant-only writes before fold | 1415 |
| constant-only writes after fold  | 1415 |
| byte-stores coalesced | 126 |
| stmts killed by DCE | 766 |
| CSE duplicate RHS avoided | 53 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.68 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0xa919b7bece534cd5
   rdx = 0x7fff001ff0c0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fef98
   rip = 0xf4c2ebc8ab3a6a35
```

## CSE common sub-expressions

```
    t1 = (v3165 + v3452)
    t2 = (v4429 ^ v4425)
    t3 = (v4431 * v4425)
    t4 = (v4442 >> 0x3c)
    t5 = (v4451 >> 0x20)
    t6 = (v4453 >> (zext<64>(extract<7:0>(v4444)) & 0x3f))
    t7 = (v4460 ^ v4438)
    t8 = (v4478 * v4425)
    t9 = (v4491 ^ v4489)
   t10 = (v4493 * v4489)
   t11 = (v4504 >> 0x3c)
   t12 = (v4513 >> 0x20)
   t13 = (v4515 >> (zext<64>(extract<7:0>(v4506)) & 0x3f))
   t14 = (v4522 ^ v4500)
   t15 = (v4529 * v4489)
   t16 = (v4536 ^ v4485)
   t17 = (v4549 ^ v4547)
   t18 = (v4551 * v4547)
   t19 = (v4562 >> 0x3c)
   t20 = (v4571 >> 0x20)
   t21 = (v4573 >> (zext<64>(extract<7:0>(v4564)) & 0x3f))
   t22 = (v4587 ^ v4540)
   t23 = (v4580 ^ v4558)
   t24 = (v4607 * v4547)
   t25 = (v4614 ^ v4485)
   t26 = (v4627 ^ v4625)
   t27 = (v4629 * v4625)
   t28 = (v4640 >> 0x3c)
   t29 = (v4649 >> 0x20)
   t30 = (v4651 >> (zext<64>(extract<7:0>(v4642)) & 0x3f))
   t31 = (v4665 ^ v4618)
   t32 = (v4658 ^ v4636)
   t33 = (v4687 * v4625)
   t34 = (v4694 ^ v4485)
   t35 = (v4705 ^ v4698)
   t36 = (v4811 | v4589)
   t37 = (v4813 | v4714)
   t38 = concat(0xe10514, (0x1 | ((v4825 == 1) ? 0x1 : 0x0)))
   t39 = zext<?>(v5303)
   t40 = zext<?>(v5306)
   t41 = (v4809 * v5307)
   t42 = (v5353 - v5325)
   t43 = (v5363 + v5355)
   t44 = concat(extract<63:8>(v5355), 0x0)
   t45 = (v5588 + v5373)
   t46 = (v5595 - v5388)
   t47 = (v5611 + v5603)
   t48 = (v5638 - v5625)
   t49 = (v5648 + v5640)
   t50 = (v6037 + v5373)
   t51 = (v6044 - v5388)
   t52 = (v6060 - v5784)
   t53 = (v6076 + v6068)
   t54 = (v6088 + v5325)
   t55 = (v6096 + v5625)
   t56 = (v6104 + v5784)
   t57 = (v6120 + v6112)
   t58 = (v6211 | v4589)
   t59 = (v6213 | v4667)
   t60 = concat(0x0, ((v6272 == 0) ? 0x1 : 0x0))
   t61 = (v6650 - v6618)
   t62 = (v6652 - v6646)
   t63 = (v6718 * v6720)
   t64 = (v6694 + v6722)
   t65 = (v6710 - v6722)
   t66 = (v6702 - v6722)
   t67 = (v6726 + v6754)
   t68 = (v6742 - v6754)
   t69 = (v6734 - v6754)
   t70 = (v6813 + v6788)
   t71 = (v6836 * v6838)
   t72 = (v6840 + v6844)
   t73 = (v6854 + v6844)
   t74 = (v6844 + v6838)
   t75 = (v6846 - v6872)
   t76 = (v6884 - v6872)
   t77 = (v6864 - v6872)
   t78 = (v6872 + v3432)
   t79 = (v6571 - v6902)
   t80 = (v6919 + v6912)
   t81 = (v6876 * v6720)
   t82 = (v6941 - v6937)
   t83 = (v6894 - v6937)
   t84 = (v6955 - v6951)
   t85 = (v6927 - v6937)
   t86 = (v6977 - v6951)
   t87 = (v7003 + v6995)
   t88 = (v6902 + v6937)
   t89 = (v7013 + v6993)
   t90 = (v7037 + v7029)
   t91 = (v7039 + v7047)
   t92 = (v7070 - v6678)
   t93 = (v7080 * v7072)
   t94 = (v7088 - v6678)
   t95 = (v7095 - v7082)
   t96 = (v7111 + v7103)
   t97 = (v7082 + v7132)
   t98 = (v7072 - v7136)
   t99 = (v7136 + v6678)
  t100 = (v7171 >> 0x27)
  t101 = (v7173 - v6678)
  t102 = (v7180 - v7082)
  t103 = (v7188 - v7132)
  t104 = (v7226 + v7210)
  t105 = (v7253 - v7251)
  t106 = (v7274 | v7281)
  t107 = (v7283 * v7255)
  t108 = (v7304 & v7296)
  t109 = (v7306 - v7251)
  t110 = (v7251 + v7290)
  t111 = (v7313 - v7290)
  t112 = (v7337 + v7321)
  t113 = concat(0x0, (0x1 | ((v4825 == 1) ? 0x1 : 0x0)))
  t114 = zext<?>(v7769)
  t115 = zext<?>(v7772)
  t116 = (v7990 * v5307)
  t117 = (v7984 - v7998)
  t118 = (v8010 + v8002)
  t119 = (v8002 - v8020)
  t120 = (v8032 + v8024)
  t121 = (v8054 + v8046)
  t122 = (v8046 - v8064)
  t123 = (v8078 + v8076)
  t124 = (v7998 + v2977)
  t125 = (v8092 + v8020)
  t126 = (v8108 + v8064)
  t127 = (v8124 + v6156)
  t128 = (v8140 + v8132)
  t129 = (v8340 * v8338)
  t130 = (v8346 >> 0x20)
  t131 = (v8355 >> 0x3c)
  t132 = (v8348 >> (zext<64>(extract<7:0>(v8357)) & 0x3f))
  t133 = (v8364 ^ v8342)
  t134 = (v8373 * v8338)
  t135 = (v8380 ^ v8334)
  t136 = (v8371 << 0x27)
  t137 = (v8391 | v8204)
  t138 = (v8405 * v8384)
  t139 = (v8411 ^ v8334)
  t140 = (v8413 ^ v8407)
  t141 = (v8427 * v8384)
  t142 = (v8433 - v8429)
  t143 = extract<63:56>(v2059)
  t144 = extract<55:48>(v2059)
  t145 = extract<47:40>(v2059)
  t146 = extract<39:32>(v2059)
  t147 = extract<31:24>(v2059)
  t148 = extract<23:16>(v2059)
  t149 = extract<15:8>(v2059)
  t150 = extract<63:56>(v2050)
  t151 = extract<55:48>(v2050)
  t152 = extract<47:40>(v2050)
  t153 = extract<39:32>(v2050)
  t154 = extract<31:24>(v2050)
  t155 = extract<23:16>(v2050)
  t156 = extract<15:8>(v2050)
  t157 = extract<63:56>(v2056)
  t158 = extract<55:48>(v2056)
  t159 = extract<47:40>(v2056)
  t160 = extract<39:32>(v2056)
  t161 = extract<31:24>(v2056)
  t162 = extract<23:16>(v2056)
  t163 = extract<15:8>(v2056)
  t164 = extract<63:56>(v2048)
  t165 = extract<55:48>(v2048)
  t166 = extract<47:40>(v2048)
  t167 = extract<39:32>(v2048)
  t168 = extract<31:24>(v2048)
  t169 = extract<23:16>(v2048)
  t170 = extract<15:8>(v2048)
  t171 = extract<63:56>(v2049)
  t172 = extract<55:48>(v2049)
  t173 = extract<47:40>(v2049)
  t174 = extract<39:32>(v2049)
  t175 = extract<31:24>(v2049)
  t176 = extract<23:16>(v2049)
  t177 = extract<15:8>(v2049)
  t178 = extract<63:56>(v2055)
  t179 = extract<55:48>(v2055)
  t180 = extract<47:40>(v2055)
  t181 = extract<39:32>(v2055)
  t182 = extract<31:24>(v2055)
  t183 = extract<23:16>(v2055)
  t184 = extract<15:8>(v2055)
  t185 = extract<63:56>(v2054)
  t186 = extract<55:48>(v2054)
  t187 = extract<47:40>(v2054)
  t188 = extract<39:32>(v2054)
  t189 = extract<31:24>(v2054)
  t190 = extract<23:16>(v2054)
  t191 = extract<15:8>(v2054)
  t192 = extract<63:56>(v2051)
  t193 = extract<55:48>(v2051)
  t194 = extract<47:40>(v2051)
  t195 = extract<39:32>(v2051)
  t196 = extract<31:24>(v2051)
  t197 = extract<23:16>(v2051)
  t198 = extract<15:8>(v2051)
  t199 = extract<63:56>(v2247)
  t200 = extract<55:48>(v2247)
  t201 = extract<47:40>(v2247)
  t202 = extract<39:32>(v2247)
  t203 = extract<31:24>(v2247)
  t204 = extract<23:16>(v2247)
  t205 = extract<15:8>(v2247)
  t206 = extract<63:56>(v2058)
  t207 = extract<55:48>(v2058)
  t208 = extract<47:40>(v2058)
  t209 = extract<39:32>(v2058)
  t210 = extract<31:24>(v2058)
  t211 = extract<23:16>(v2058)
  t212 = extract<15:8>(v2058)
  t213 = extract<63:56>(v2053)
  t214 = extract<55:48>(v2053)
  t215 = extract<47:40>(v2053)
  t216 = extract<39:32>(v2053)
  t217 = extract<31:24>(v2053)
  t218 = extract<23:16>(v2053)
  t219 = extract<15:8>(v2053)
  t220 = extract<63:56>(v2057)
  t221 = extract<55:48>(v2057)
  t222 = extract<47:40>(v2057)
  t223 = extract<39:32>(v2057)
  t224 = extract<31:24>(v2057)
  t225 = extract<23:16>(v2057)
  t226 = extract<15:8>(v2057)
  t227 = extract<63:56>(v2996)
  t228 = extract<55:48>(v2996)
  t229 = extract<47:40>(v2996)
  t230 = extract<39:32>(v2996)
  t231 = extract<31:24>(v2996)
  t232 = extract<23:16>(v2996)
  t233 = extract<15:8>(v2996)
  t234 = extract<63:56>(v3061)
  t235 = extract<55:48>(v3061)
  t236 = extract<47:40>(v3061)
  t237 = extract<39:32>(v3061)
  t238 = extract<31:24>(v3061)
  t239 = extract<23:16>(v3061)
  t240 = extract<15:8>(v3061)
  t241 = extract<63:56>(v3074)
  t242 = extract<55:48>(v3074)
  t243 = extract<47:40>(v3074)
  t244 = extract<39:32>(v3074)
  t245 = extract<31:24>(v3074)
  t246 = extract<23:16>(v3074)
  t247 = extract<15:8>(v3074)
  t248 = extract<63:56>(v3087)
  t249 = extract<55:48>(v3087)
  t250 = extract<47:40>(v3087)
  t251 = extract<39:32>(v3087)
  t252 = extract<31:24>(v3087)
  t253 = extract<23:16>(v3087)
  t254 = extract<15:8>(v3087)
  t255 = extract<63:56>(v3100)
  t256 = extract<55:48>(v3100)
  t257 = extract<47:40>(v3100)
  t258 = extract<39:32>(v3100)
  t259 = extract<31:24>(v3100)
  t260 = extract<23:16>(v3100)
  t261 = extract<15:8>(v3100)
  t262 = extract<63:56>(v3113)
  t263 = extract<55:48>(v3113)
  t264 = extract<47:40>(v3113)
  t265 = extract<39:32>(v3113)
  t266 = extract<31:24>(v3113)
  t267 = extract<23:16>(v3113)
  t268 = extract<15:8>(v3113)
  t269 = extract<63:56>(v3471)
  t270 = extract<55:48>(v3471)
  t271 = extract<47:40>(v3471)
  t272 = extract<39:32>(v3471)
  t273 = extract<31:24>(v3471)
  t274 = extract<23:16>(v3471)
  t275 = extract<15:8>(v3471)
  t276 = extract<63:56>(v4589)
  t277 = extract<55:48>(v4589)
  t278 = extract<47:40>(v4589)
  t279 = extract<39:32>(v4589)
  t280 = extract<31:24>(v4589)
  t281 = extract<23:16>(v4589)
  t282 = extract<15:8>(v4589)
  t283 = extract<63:56>(v4667)
  t284 = extract<55:48>(v4667)
  t285 = extract<47:40>(v4667)
  t286 = extract<39:32>(v4667)
  t287 = extract<31:24>(v4667)
  t288 = extract<23:16>(v4667)
  t289 = extract<15:8>(v4667)
  t290 = extract<63:56>(v4707)
  t291 = extract<55:48>(v4707)
  t292 = extract<47:40>(v4707)
  t293 = extract<39:32>(v4707)
  t294 = extract<31:24>(v4707)
  t295 = extract<23:16>(v4707)
  t296 = extract<15:8>(v4707)
  t297 = ((v4825 == 1) ? 0x1 : 0x0)
  t298 = (0x1 | ((v4825 == 1) ? 0x1 : 0x0))
  t299 = zext<?>(v5302)
  t300 = (v5303 & 0x1)
  t301 = extract<63:56>(v5307)
  t302 = extract<55:48>(v5307)
  t303 = extract<47:40>(v5307)
  t304 = extract<39:32>(v5307)
  t305 = extract<31:24>(v5306)
  t306 = extract<23:16>(v5306)
  t307 = extract<15:8>(v5306)
  t308 = extract<63:56>(v5325)
  t309 = extract<55:48>(v5325)
  t310 = extract<47:40>(v5325)
  t311 = extract<39:32>(v5325)
  t312 = extract<31:24>(v5325)
  t313 = extract<23:16>(v5325)
  t314 = extract<15:8>(v5325)
  t315 = extract<63:56>(v5625)
  t316 = extract<55:48>(v5625)
  t317 = extract<47:40>(v5625)
  t318 = extract<39:32>(v5625)
  t319 = extract<31:24>(v5625)
  t320 = extract<23:16>(v5625)
  t321 = extract<15:8>(v5625)
  t322 = extract<63:56>(v6156)
  t323 = extract<55:48>(v6156)
  t324 = extract<47:40>(v6156)
  t325 = extract<39:32>(v6156)
  t326 = extract<31:24>(v6156)
  t327 = extract<23:16>(v6156)
  t328 = extract<15:8>(v6156)
  t329 = extract<63:56>(v6164)
  t330 = extract<55:48>(v6164)
  t331 = extract<47:40>(v6164)
  t332 = extract<39:32>(v6164)
  t333 = extract<31:24>(v6164)
  t334 = extract<23:16>(v6164)
  t335 = extract<15:8>(v6164)
  t336 = extract<63:56>(v6817)
  t337 = extract<55:48>(v6817)
  t338 = extract<47:40>(v6817)
  t339 = extract<39:32>(v6817)
  t340 = extract<31:24>(v6817)
  t341 = extract<23:16>(v6817)
  t342 = extract<15:8>(v6817)
  t343 = extract<63:56>(v7051)
  t344 = extract<55:48>(v7051)
  t345 = extract<47:40>(v7051)
  t346 = extract<39:32>(v7051)
  t347 = extract<31:24>(v7051)
  t348 = extract<23:16>(v7051)
  t349 = extract<15:8>(v7051)
  t350 = extract<63:56>(v7230)
  t351 = extract<55:48>(v7230)
  t352 = extract<47:40>(v7230)
  t353 = extract<39:32>(v7230)
  t354 = extract<31:24>(v7230)
  t355 = extract<23:16>(v7230)
  t356 = extract<15:8>(v7230)
  t357 = extract<63:56>(v7341)
  t358 = extract<55:48>(v7341)
  t359 = extract<47:40>(v7341)
  t360 = extract<39:32>(v7341)
  t361 = extract<31:24>(v7341)
  t362 = extract<23:16>(v7341)
  t363 = extract<15:8>(v7341)
  t364 = zext<?>(v7768)
  t365 = (v7769 & 0x1)
  t366 = extract<63:56>(v8198)
  t367 = extract<55:48>(v8198)
  t368 = extract<47:40>(v8198)
  t369 = extract<39:32>(v8198)
  t370 = extract<31:24>(v8198)
  t371 = extract<23:16>(v8198)
  t372 = extract<15:8>(v8198)
  t373 = extract<63:56>(v8202)
  t374 = extract<55:48>(v8202)
  t375 = extract<47:40>(v8202)
  t376 = extract<39:32>(v8202)
  t377 = extract<31:24>(v8202)
  t378 = extract<23:16>(v8202)
  t379 = extract<15:8>(v8202)
  t380 = extract<63:56>(v8218)
  t381 = extract<55:48>(v8218)
  t382 = extract<47:40>(v8218)
  t383 = extract<39:32>(v8218)
  t384 = extract<31:24>(v8218)
  t385 = extract<23:16>(v8218)
  t386 = extract<15:8>(v8218)
  t387 = extract<63:56>(v8176)
  t388 = extract<55:48>(v8176)
  t389 = extract<47:40>(v8176)
  t390 = extract<39:32>(v8176)
  t391 = extract<31:24>(v8176)
  t392 = extract<23:16>(v8176)
  t393 = extract<15:8>(v8176)
  t394 = extract<63:56>(v8232)
  t395 = extract<55:48>(v8232)
  t396 = extract<47:40>(v8232)
  t397 = extract<39:32>(v8232)
  t398 = extract<31:24>(v8232)
  t399 = extract<23:16>(v8232)
  t400 = extract<15:8>(v8232)
  t401 = extract<63:56>(v8210)
  t402 = extract<55:48>(v8210)
  t403 = extract<47:40>(v8210)
  t404 = extract<39:32>(v8210)
  t405 = extract<31:24>(v8210)
  t406 = extract<23:16>(v8210)
  t407 = extract<15:8>(v8210)
  t408 = extract<7:0>(v8429)
  t409 = (0x2 * extract<7:0>(v8429))
  t410 = (0x3 * extract<7:0>(v8429))
  t411 = (0x4 * extract<7:0>(v8429))
  t412 = (0x5 * extract<7:0>(v8429))
  t413 = (0x6 * extract<7:0>(v8429))
  t414 = (0x7 * extract<7:0>(v8429))
  t415 = (0x8 * extract<7:0>(v8429))
  t416 = (0x9 * extract<7:0>(v8429))
  t417 = (0xa * extract<7:0>(v8429))
  t418 = (0xb * extract<7:0>(v8429))
  t419 = (0xc * extract<7:0>(v8429))
  t420 = (0xd * extract<7:0>(v8429))
  t421 = (0xe * extract<7:0>(v8429))
  t422 = (0xf * extract<7:0>(v8429))
  t423 = (0x10 * extract<7:0>(v8429))
  t424 = (0x11 * extract<7:0>(v8429))
  t425 = (0x12 * extract<7:0>(v8429))
  t426 = (0x13 * extract<7:0>(v8429))
  t427 = (0x14 * extract<7:0>(v8429))
  t428 = (0x15 * extract<7:0>(v8429))
  t429 = (0x16 * extract<7:0>(v8429))
  t430 = (0x17 * extract<7:0>(v8429))
  t431 = (0x18 * extract<7:0>(v8429))
  t432 = (0x19 * extract<7:0>(v8429))
  t433 = (0x1a * extract<7:0>(v8429))
  t434 = (0x1b * extract<7:0>(v8429))
  t435 = (0x1c * extract<7:0>(v8429))
  t436 = (0x1d * extract<7:0>(v8429))
  t437 = (0x1e * extract<7:0>(v8429))
  t438 = (0x1f * extract<7:0>(v8429))
  t439 = (0x20 * extract<7:0>(v8429))
  t440 = (0x21 * extract<7:0>(v8429))
  t441 = (0x22 * extract<7:0>(v8429))
  t442 = (0x23 * extract<7:0>(v8429))
  t443 = (0x24 * extract<7:0>(v8429))
  t444 = (0x25 * extract<7:0>(v8429))
  t445 = (0x26 * extract<7:0>(v8429))
  t446 = (0x27 * extract<7:0>(v8429))
  t447 = (0x28 * extract<7:0>(v8429))
  t448 = (0x29 * extract<7:0>(v8429))
  t449 = (0x2a * extract<7:0>(v8429))
  t450 = (0x2b * extract<7:0>(v8429))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x180af0569: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x18046e74f: mov rbp, rsp
    rbp = v2770;

    // 0x18046e759: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x18046e764: mov r15, qword ptr [r12 + 0xc0]
    r15 = v2398;

    // 0x18046e76c: mov r14, qword ptr [r12 + 0x198]
    r14 = v2731;

    // 0x18046e7b8: mov rdx, rax
    rdx = v2869;

    // 0x18046e7cf: imul rsi, rdi
    rsi = v2889;

    // 0x18046e7de: mov rsi, rdx
    rsi = v2930;

    // 0x18046e7f7: imul rdx, rsi
    rdx = v2954;

    // 0x18046e80b: mov rdx, qword ptr [r12 + 8]
    rdx = v2059;

    // 0x18046e844: mov rdx, qword ptr [r12 + 0x38]
    rdx = v2050;

    // 0x18046e850: mov rdx, qword ptr [r12 + 0x78]
    rdx = v2048;

    // 0x18046e85c: mov rdx, qword ptr [r12 + 0x80]
    rdx = v2049;

    // 0x18046e86b: mov rdx, qword ptr [r12 + 0xb8]
    rdx = v2054;

    // 0x18046e87a: mov rdx, qword ptr [r12 + 0xc8]
    rdx = v2051;

    // 0x18046e889: mov rdx, qword ptr [r12 + 0x170]
    rdx = v2411;

    // 0x18046e8b3: mov rbx, qword ptr [r12 + 0x138]
    rbx = v2053;

    // 0x18046e8d3: mov r8, rdx
    r8 = v3169;

    // 0x18046e8d6: xor r8, rdi
    r8 = v3171;

    // 0x18046e8dd: mov rcx, r8
    rcx = v3182;

    // 0x18046e8e4: mov rsi, r8
    rsi = v3182;

    // 0x18046e8f8: mov r10, rdx
    r10 = v3169;

    // 0x18046e8fb: xor r10, r9
    r10 = v3211;

    // 0x18046e902: mov rcx, r10
    rcx = v3222;

    // 0x18046e909: mov r11, r10
    r11 = v3222;

    // 0x18046e93b: mov r9, rdx
    r9 = v3169;

    // 0x18046e93e: xor r9, r8
    r9 = v3289;

    // 0x18046e945: mov rcx, r9
    rcx = v3300;

    // 0x18046e94c: mov r10, r9
    r10 = v3300;

    // 0x18046e977: mov r10, rdx
    r10 = v3169;

    // 0x18046e97a: xor r10, r9
    r10 = v3356;

    // 0x18046e981: mov rcx, r10
    rcx = v3367;

    // 0x18046e988: mov r11, r10
    r11 = v3367;

    // 0x18046e98f: shr r11, cl
    r11 = v3382;

    // 0x18046e9d4: add rbx, rsi
    rbx = t1;

    // 0x18046ea02: mov r12, r15
    r12 = v2805;

    // 0x18046ea0f: mov r9, rdx
    r9 = v3169;

    // 0x18046ea16: mov r10, rdx
    r10 = v3169;

    // 0x18046eaae: imul rsi, rdx
    rsi = v3521;

    // 0x18046eacb: mov r8, rax
    r8 = v2869;

    // 0x18046eade: mov r9, qword ptr [rbp - 0x38]
    r9 = v2865;

    // 0x18046eae2: imul rcx, r9
    rcx = v3827;

    // 0x18046eafa: mov r11, r10
    r11 = v3903;

    // 0x18046eb33: mov r15, r11
    r15 = v3905;

    // 0x18046eb40: imul rdi, rcx
    rdi = v3872;

    // 0x18046eb64: mov rsi, r14
    rsi = v2807;

    // 0x18046eb6a: mov rdx, rax
    rdx = v2869;

    // 0x18046eb7d: imul rdi, rcx
    rdi = v4038;

    // 0x18046eb94: mov rdx, rax
    rdx = v2869;

    // 0x18046eba7: imul rdi, rcx
    rdi = v4087;

    // 0x18046ebbe: mov rdx, rax
    rdx = v2869;

    // 0x18046ebd1: imul rdi, rcx
    rdi = v4136;

    // 0x18046ebd8: mov rdx, r12
    rdx = v3519;

    // 0x18046ec0a: imul r12, r9
    r12 = v4218;

    // 0x18046ec2e: imul rcx, r10
    rcx = v4257;

    // 0x18046ec65: mov r11, rsi
    r11 = v4320;

    // 0x18046ec68: xor r11, r9
    r11 = v4322;

    // 0x18046ec6f: mov rcx, r11
    rcx = v4333;

    // 0x18046ec76: mov r10, r11
    r10 = v4333;

    // 0x18046ec80: imul rdi, r15
    rdi = v4296;

    // 0x18046ec98: mov r11, rsi
    r11 = v4320;

    // 0x18046ec9b: xor r11, r9
    r11 = v4385;

    // 0x18046eca2: mov rcx, r11
    rcx = v4396;

    // 0x18046eca9: mov rax, r11
    rax = v4396;

    // 0x18046ecbd: mov rdx, qword ptr [rbp - 0x68]
    rdx = v2996;

    // 0x18046ecc1: mov r13, rdx
    r13 = v4427;

    // 0x18046ecc4: xor r13, r15
    r13 = t2;

    // 0x18046ecc7: imul r13, r15
    r13 = t3;

    // 0x18046eccb: mov rcx, r13
    rcx = v4438;

    // 0x18046ecce: shr rcx, 0x3c
    rcx = t4;

    // 0x18046ecd2: mov rdi, r13
    rdi = v4438;

    // 0x18046ecd5: shr rdi, 0x20
    rdi = t5;

    // 0x18046ecd9: shr rdi, cl
    rdi = t6;

    // 0x18046ece3: xor rdi, r13
    rdi = t7;

    // 0x18046ece6: imul rdi, r15
    rdi = t8;

    // 0x18046ecf4: mov r15, rdx
    r15 = v4427;

    // 0x18046ecf7: xor r15, r9
    r15 = t9;

    // 0x18046ecfa: imul r15, r9
    r15 = t10;

    // 0x18046ecfe: mov rcx, r15
    rcx = v4500;

    // 0x18046ed01: shr rcx, 0x3c
    rcx = t11;

    // 0x18046ed05: mov r11, r15
    r11 = v4500;

    // 0x18046ed08: shr r11, 0x20
    r11 = t12;

    // 0x18046ed0c: shr r11, cl
    r11 = t13;

    // 0x18046ed0f: xor r11, r15
    r11 = t14;

    // 0x18046ed12: imul r11, r9
    r11 = t15;

    // 0x18046ed16: xor r11, rdi
    r11 = t16;

    // 0x18046ed23: mov r13, rdx
    r13 = v4427;

    // 0x18046ed26: xor r13, r15
    r13 = t17;

    // 0x18046ed29: imul r13, r15
    r13 = t18;

    // 0x18046ed2d: mov rcx, r13
    rcx = v4558;

    // 0x18046ed30: shr rcx, 0x3c
    rcx = t19;

    // 0x18046ed34: mov r9, r13
    r9 = v4558;

    // 0x18046ed37: shr r9, 0x20
    r9 = t20;

    // 0x18046ed3b: shr r9, cl
    r9 = t21;

    // 0x18046ed48: xor r8, r11
    r8 = t22;

    // 0x18046ed4f: xor r9, r13
    r9 = t23;

    // 0x18046ed52: imul r9, r15
    r9 = t24;

    // 0x18046ed56: xor r9, rdi
    r9 = t25;

    // 0x18046ed63: mov r15, rdx
    r15 = v4427;

    // 0x18046ed66: xor r15, r11
    r15 = t26;

    // 0x18046ed69: imul r15, r11
    r15 = t27;

    // 0x18046ed6d: mov rcx, r15
    rcx = v4636;

    // 0x18046ed70: shr rcx, 0x3c
    rcx = t28;

    // 0x18046ed74: mov r13, r15
    r13 = v4636;

    // 0x18046ed77: shr r13, 0x20
    r13 = t29;

    // 0x18046ed7b: shr r13, cl
    r13 = t30;

    // 0x18046ed88: xor rcx, r9
    rcx = t31;

    // 0x18046ed8b: mov r9, rcx
    r9 = v4667;

    // 0x18046ed95: xor r13, r15
    r13 = t32;

    // 0x18046ed98: imul r13, r11
    r13 = t33;

    // 0x18046ed9c: xor r13, rdi
    r13 = t34;

    // 0x18046eda9: xor rcx, r13
    rcx = t35;

    // 0x18046edac: mov rdi, rcx
    rdi = v4707;

    // 0x18046edc8: mov rcx, qword ptr [rbp - 0x30]
    rcx = v2930;

    // 0x18046edcc: imul rdx, rcx
    rdx = v4731;

    // 0x18046edde: imul rdx, rcx
    rdx = v4756;

    // 0x18046ee00: mov r11, rcx
    r11 = v4801;

    // 0x18046ee03: mov rcx, r9
    rcx = v4674;

    // 0x18046ee06: or rcx, r8
    rcx = t36;

    // 0x18046ee09: or rcx, rdi
    rcx = t37;

    // 0x18046ee1a: mov r9, rsi
    r9 = v4320;

    // 0x18046ee1d: xor r9, rdi
    r9 = v4831;

    // 0x18046ee24: mov rcx, r9
    rcx = v4842;

    // 0x18046ee2b: mov r15, r9
    r15 = v4842;

    // 0x18046ee73: mov rdi, rsi
    rdi = v4320;

    // 0x18046ee76: xor rdi, rax
    rdi = v4926;

    // 0x18046ee7d: mov rcx, rdi
    rcx = v4937;

    // 0x18046ee84: mov r9, rdi
    r9 = v4937;

    // 0x18046eebc: xor rsi, rax
    rsi = v5010;

    // 0x18046eec3: mov rcx, rsi
    rcx = v5019;

    // 0x18046eeca: mov rdi, rsi
    rdi = v5019;

    // 0x18046ef07: mov r15, qword ptr [rbp - 0x60]
    r15 = v3126;

    // 0x18046ef0b: mov r9, r15
    r9 = v5103;

    // 0x18046ef0e: xor r9, rdi
    r9 = v5101;

    // 0x18046ef15: mov rcx, r9
    rcx = v5114;

    // 0x18046ef1c: mov rdx, r9
    rdx = v5114;

    // 0x18046ef30: mov rax, r15
    rax = v5103;

    // 0x18046ef33: xor rax, r10
    rax = v5143;

    // 0x18046ef3a: mov rcx, rax
    rcx = v5154;

    // 0x18046ef41: mov r13, rax
    r13 = v5154;

    // 0x18046ef73: mov rdi, r15
    rdi = v5103;

    // 0x18046ef76: xor rdi, rax
    rdi = v5221;

    // 0x18046ef7d: mov rcx, rdi
    rcx = v5232;

    // 0x18046ef84: mov r10, rdi
    r10 = v5232;

    // 0x18046efa8: or sil, byte ptr [rbp - 1]
    rsi = t38;

    // 0x18046efac: movzx ecx, sil
    rcx = t39;

    // 0x18046efb0: and ecx, dword ptr [rbp - 0x38]
    rcx = t40;

    // 0x18046efb7: imul r11, rcx
    r11 = t41;

    // 0x18046efbf: mov r13, qword ptr [rbp - 0x78]
    r13 = v4017;

    // 0x18046efc6: mov rbx, qword ptr [rbp - 0x10]
    rbx = v3924;

    // 0x18046efcc: mov rsi, qword ptr [rbp - 0x20]
    rsi = v4758;

    // 0x18046efd0: sub rsi, r11
    rsi = t42;

    // 0x18046efdd: add rdi, rsi
    rdi = t43;

    // 0x18046efe0: mov r11, rsi
    r11 = v5355;

    // 0x18046efea: imul rdi, rcx
    rdi = v5365;

    // 0x18046f006: sete sil
    rsi = t44;

    // 0x18046f014: mov r9, r15
    r9 = v5103;

    // 0x18046f017: xor r9, rax
    r9 = v5416;

    // 0x18046f01e: mov rcx, r9
    rcx = v5427;

    // 0x18046f025: mov r10, r9
    r10 = v5427;

    // 0x18046f039: mov r8, qword ptr [rbp - 0x28]
    r8 = v4169;

    // 0x18046f048: and sil, bl
    rsi = t44;

    // 0x18046f06e: mov r10, rcx
    r10 = v5513;

    // 0x18046f07b: mov r8, r15
    r8 = v5103;

    // 0x18046f07e: xor r8, rax
    r8 = v5517;

    // 0x18046f085: mov rcx, r8
    rcx = v5528;

    // 0x18046f08c: mov r9, r8
    r9 = v5528;

    // 0x18046f0ab: add r9, r11
    r9 = t45;

    // 0x18046f0ae: sub r9, rdi
    r9 = t46;

    // 0x18046f0bb: add rsi, r9
    rsi = t47;

    // 0x18046f0c2: lea rcx, [rdi + rsi]
    rcx = v5388;

    // 0x18046f0ca: mov rax, r11
    rax = v5373;

    // 0x18046f0cd: sub rax, rcx
    rax = t48;

    // 0x18046f0da: add r8, rax
    r8 = t49;

    // 0x18046f0e7: mov r15, rbx
    r15 = v5511;

    // 0x18046f0ea: mov r9, rbx
    r9 = v5511;

    // 0x18046f0ed: xor r9, rdx
    r9 = v5658;

    // 0x18046f0f4: mov rcx, r9
    rcx = v5671;

    // 0x18046f0fb: mov rax, r9
    rax = v5671;

    // 0x18046f102: shr rax, cl
    rax = v5686;

    // 0x18046f112: xor rbx, r9
    rbx = v5707;

    // 0x18046f119: mov rcx, rbx
    rcx = v5716;

    // 0x18046f120: mov r14, rbx
    r14 = v5716;

    // 0x18046f135: mov r12, qword ptr [rbp - 0xc0]
    r12 = v3905;

    // 0x18046f149: imul r8, rcx
    r8 = v5650;

    // 0x18046f16e: mov r9, r15
    r9 = v5660;

    // 0x18046f171: xor r9, rdx
    r9 = v5814;

    // 0x18046f178: mov rcx, r9
    rcx = v5825;

    // 0x18046f17f: mov rbx, r9
    rbx = v5825;

    // 0x18046f1ae: mov rbx, r15
    rbx = v5660;

    // 0x18046f1b8: xor rbx, rdx
    rbx = v5884;

    // 0x18046f1bf: mov rcx, rbx
    rcx = v5906;

    // 0x18046f1c6: mov r14, rbx
    r14 = v5906;

    // 0x18046f1ff: xor r15, r14
    r15 = v5988;

    // 0x18046f206: mov rcx, r15
    rcx = v5997;

    // 0x18046f20d: mov r10, r15
    r10 = v5997;

    // 0x18046f221: add r10, r11
    r10 = t50;

    // 0x18046f224: sub r10, rdi
    r10 = t51;

    // 0x18046f227: sub r10, rsi
    r10 = v6052;

    // 0x18046f22a: sub r10, r8
    r10 = t52;

    // 0x18046f237: add rax, r10
    rax = t53;

    // 0x18046f23a: mov rcx, qword ptr [rbp - 0x58]
    rcx = v4741;

    // 0x18046f245: add rcx, qword ptr [rbp - 0x50]
    rcx = t54;

    // 0x18046f249: add rcx, qword ptr [rbp - 0x40]
    rcx = t55;

    // 0x18046f24d: add rcx, r8
    rcx = t56;

    // 0x18046f25a: add rsi, rcx
    rsi = t57;

    // 0x18046f266: mov r11, rcx
    r11 = v6132;

    // 0x18046f26d: add rsi, rax
    rsi = v6122;

    // 0x18046f270: mov r10, rsi
    r10 = v6156;

    // 0x18046f287: mov rdi, qword ptr [rbp - 0xc8]
    rdi = v4707;

    // 0x18046f28e: or rdi, qword ptr [rbp - 0x48]
    rdi = t58;

    // 0x18046f292: mov r9, qword ptr [rbp - 0x78]
    r9 = v4017;

    // 0x18046f2a5: mov r8, qword ptr [rbp - 0x10]
    r8 = v3924;

    // 0x18046f2ae: or rdi, qword ptr [rbp - 0xd0]
    rdi = t59;

    // 0x18046f2b5: setne cl
    rcx = t60;

    // 0x18046f2b8: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v5077;

    // 0x18046f2bf: or rsi, qword ptr [rbp - 0xb0]
    rsi = v4986;

    // 0x18046f2c8: or rsi, qword ptr [rbp - 0xb8]
    rsi = v4902;

    // 0x18046f2d4: mov rcx, r8
    rcx = v6253;

    // 0x18046f2d9: mov r14, qword ptr [rbp - 0x70]
    r14 = v5559;

    // 0x18046f2e4: mov rdi, qword ptr [rbp - 0x110]
    rdi = v2835;

    // 0x18046f2eb: or rdi, rcx
    rdi = v6319;

    // 0x18046f2ee: or rdi, rdx
    rdi = v6339;

    // 0x18046f2f1: or rdi, r13
    rdi = v6346;

    // 0x18046f2fe: imul rcx, rdi
    rcx = v6360;

    // 0x18046f30c: mov rax, rdi
    rax = v6353;

    // 0x18046f30f: mul rdx
    rax = v6366;

    // 0x18046f312: add rdx, rcx
    rdx = v6362;

    // 0x18046f32f: mov rcx, qword ptr [rbp - 0x100]
    rcx = v3022;

    // 0x18046f33a: mov r8, qword ptr [rbp - 0x108]
    r8 = v3009;

    // 0x18046f348: mov rcx, rdx
    rcx = v6416;

    // 0x18046f34b: add rcx, r8
    rcx = v6411;

    // 0x18046f34e: add rcx, rsi
    rcx = v6405;

    // 0x18046f351: mov rbx, qword ptr [rbp - 0x80]
    rbx = v2673;

    // 0x18046f366: imul rsi, rdi
    rsi = v6462;

    // 0x18046f374: mov rax, rdi
    rax = v6353;

    // 0x18046f377: mul rdx
    rax = v6468;

    // 0x18046f37a: add rdx, rsi
    rdx = v6464;

    // 0x18046f39b: mov rdx, qword ptr [rbp - 0x118]
    rdx = v3048;

    // 0x18046f3a6: mov rcx, qword ptr [rbp - 0x120]
    rcx = v3035;

    // 0x18046f3b4: add rdx, rcx
    rdx = v6524;

    // 0x18046f3b7: add rdx, rsi
    rdx = v6518;

    // 0x18046f3c2: mov r8, qword ptr [rbp - 0xe0]
    r8 = v3519;

    // 0x18046f3c9: mov rax, r8
    rax = v6571;

    // 0x18046f3cc: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v3937;

    // 0x18046f3d3: sub rax, rdx
    rax = v6573;

    // 0x18046f3d6: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v3755;

    // 0x18046f3e0: imul rcx, qword ptr [rbp - 0xf8]
    rcx = v6587;

    // 0x18046f3e8: mov rsi, rcx
    rsi = v6595;

    // 0x18046f3fb: add rdx, rsi
    rdx = v6599;

    // 0x18046f40e: mov r10, qword ptr [rbp - 0x30]
    r10 = v2930;

    // 0x18046f412: imul rax, r10
    rax = v6636;

    // 0x18046f416: mov rsi, qword ptr [rbp - 0x130]
    rsi = v3061;

    // 0x18046f41d: sub rsi, rdx
    rsi = t61;

    // 0x18046f420: mov rcx, rdx
    rcx = v6618;

    // 0x18046f423: mov rdx, qword ptr [rbp - 0x68]
    rdx = v2996;

    // 0x18046f427: mov r13, qword ptr [rbp - 0xa0]
    r13 = v5660;

    // 0x18046f42e: sub rdx, r13
    rdx = v6662;

    // 0x18046f431: imul rdx, r10
    rdx = v6666;

    // 0x18046f435: add rdx, r13
    rdx = v6674;

    // 0x18046f43e: sub rsi, rax
    rsi = t62;

    // 0x18046f444: mov rax, rsi
    rax = v6702;

    // 0x18046f447: mov r12, qword ptr [rbp - 0x18]
    r12 = v5307;

    // 0x18046f44b: imul rax, r12
    rax = t63;

    // 0x18046f44f: add rcx, rax
    rcx = t64;

    // 0x18046f452: sub r13, rax
    r13 = t65;

    // 0x18046f455: sub rsi, rax
    rsi = t66;

    // 0x18046f458: mov rax, r13
    rax = v6734;

    // 0x18046f45b: mov r15, qword ptr [rbp - 0x20]
    r15 = v5375;

    // 0x18046f45f: imul rax, r15
    rax = v6750;

    // 0x18046f463: add rcx, rax
    rcx = t67;

    // 0x18046f466: sub rsi, rax
    rsi = t68;

    // 0x18046f469: sub r13, rax
    r13 = t69;

    // 0x18046f46c: mov rax, rsi
    rax = v6766;

    // 0x18046f473: add rcx, rax
    rcx = v6758;

    // 0x18046f476: sub r13, rax
    r13 = v6774;

    // 0x18046f479: mov rax, r11
    rax = v6143;

    // 0x18046f47c: or rax, qword ptr [rbp - 0x28]
    rax = v5771;

    // 0x18046f480: imul r13, rax
    r13 = v6796;

    // 0x18046f484: add r13, rcx
    r13 = t70;

    // 0x18046f495: mov rdi, qword ptr [rbp - 0x150]
    rdi = v3074;

    // 0x18046f49c: imul rcx, rdi
    rcx = t71;

    // 0x18046f4a0: mov r11, qword ptr [rbp - 0x138]
    r11 = v3452;

    // 0x18046f4a7: add rcx, r11
    rcx = t72;

    // 0x18046f4aa: mov rsi, qword ptr [rbp - 0x88]
    rsi = v3100;

    // 0x18046f4b1: add rsi, r11
    rsi = t73;

    // 0x18046f4b4: add r11, rdi
    r11 = t74;

    // 0x18046f4b7: imul rsi, r10
    rsi = v6856;

    // 0x18046f4bb: sub rcx, rsi
    rcx = t75;

    // 0x18046f4be: mov r10, qword ptr [rbp - 0x140]
    r10 = v3471;

    // 0x18046f4c5: sub r10, rsi
    r10 = t76;

    // 0x18046f4c8: sub r11, rsi
    r11 = t77;

    // 0x18046f4cb: add rsi, qword ptr [rbp - 0x148]
    rsi = t78;

    // 0x18046f4df: sub r8, rsi
    r8 = t79;

    // 0x18046f4e2: add r8, rdi
    r8 = t80;

    // 0x18046f4e5: mov r13, r12
    r13 = v6720;

    // 0x18046f4e8: imul rcx, r12
    rcx = t81;

    // 0x18046f4ec: mov rdi, r10
    rdi = v6886;

    // 0x18046f4ef: sub rdi, rcx
    rdi = t82;

    // 0x18046f4f2: imul rdi, r15
    rdi = v6943;

    // 0x18046f4f6: sub r11, rcx
    r11 = t83;

    // 0x18046f4f9: sub r11, rdi
    r11 = t84;

    // 0x18046f500: mov r12, r14
    r12 = v6317;

    // 0x18046f503: sub r8, rcx
    r8 = t85;

    // 0x18046f506: sub r8, rdi
    r8 = t86;

    // 0x18046f509: mov r10, rdi
    r10 = v6951;

    // 0x18046f50c: sub r8, r11
    r8 = v6985;

    // 0x18046f519: add rdi, r8
    rdi = t87;

    // 0x18046f51c: add rsi, rcx
    rsi = t88;

    // 0x18046f51f: add rsi, r10
    rsi = t89;

    // 0x18046f522: add rsi, r11
    rsi = v7021;

    // 0x18046f52f: add rcx, rsi
    rcx = t90;

    // 0x18046f532: imul rdi, rax
    rdi = v7005;

    // 0x18046f536: add rcx, rdi
    rcx = t91;

    // 0x18046f53d: mov r14, qword ptr [rbp - 0x158]
    r14 = v3087;

    // 0x18046f544: sub r14, rdx
    r14 = t92;

    // 0x18046f547: mov rsi, r13
    rsi = v6935;

    // 0x18046f54a: imul rsi, r14
    rsi = t93;

    // 0x18046f55b: sub rcx, rdx
    rcx = t94;

    // 0x18046f55e: sub rcx, rsi
    rcx = t95;

    // 0x18046f56b: add rdi, rcx
    rdi = t96;

    // 0x18046f57e: imul rdi, r15
    rdi = v7113;

    // 0x18046f582: lea r10, [rsi + rdi]
    r10 = t97;

    // 0x18046f586: sub r14, r10
    r14 = t98;

    // 0x18046f589: add r10, rdx
    r10 = t99;

    // 0x18046f592: mov r13, qword ptr [rbp - 0x68]
    r13 = v2996;

    // 0x18046f596: mov r11, r13
    r11 = v7169;

    // 0x18046f599: shr r11, cl
    r11 = t100;

    // 0x18046f59c: sub r11, rdx
    r11 = t101;

    // 0x18046f59f: sub r11, rsi
    r11 = t102;

    // 0x18046f5a2: sub r11, rdi
    r11 = t103;

    // 0x18046f5a5: mov rcx, r14
    rcx = v7138;

    // 0x18046f5ac: add r10, rcx
    r10 = v7146;

    // 0x18046f5af: sub r11, rcx
    r11 = v7196;

    // 0x18046f5b2: imul r11, rax
    r11 = v7218;

    // 0x18046f5b6: add r11, r10
    r11 = t104;

    // 0x18046f5b9: mov r14, rbx
    r14 = v6438;

    // 0x18046f5c3: mov rsi, qword ptr [rbp - 0x88]
    rsi = v3100;

    // 0x18046f5ca: mov rcx, qword ptr [rbp - 0x160]
    rcx = v3113;

    // 0x18046f5d1: sub rcx, rsi
    rcx = t105;

    // 0x18046f5d4: mov r10, qword ptr [rbp - 0x30]
    r10 = v2930;

    // 0x18046f5d8: mov rdx, r10
    rdx = v7263;

    // 0x18046f5de: or rdx, r12
    rdx = v7267;

    // 0x18046f5e1: mov rbx, qword ptr [rbp - 0x18]
    rbx = v5307;

    // 0x18046f5e5: or rdx, rbx
    rdx = t106;

    // 0x18046f5e8: imul rdx, rcx
    rdx = t107;

    // 0x18046f5f9: mov rdi, r13
    rdi = v7169;

    // 0x18046f5fc: and rdi, rcx
    rdi = t108;

    // 0x18046f5ff: sub rdi, rsi
    rdi = t109;

    // 0x18046f602: add rsi, rdx
    rsi = t110;

    // 0x18046f605: sub rdi, rdx
    rdi = t111;

    // 0x18046f608: imul rdi, rax
    rdi = v7329;

    // 0x18046f60c: add rdi, rsi
    rdi = t112;

    // 0x18046f624: mov r11, qword ptr [rbp - 0x60]
    r11 = v3126;

    // 0x18046f62c: mov r8, r10
    r8 = v7263;

    // 0x18046f63d: mov rdx, r8
    rdx = v7372;

    // 0x18046f644: add rdx, rdi
    rdx = v7366;

    // 0x18046f665: add rdi, r8
    rdi = v7392;

    // 0x18046f66c: sub r8, rdi
    r8 = v7392;

    // 0x18046f66f: add rsi, r8
    rsi = v7424;

    // 0x18046f672: add r11, r8
    r11 = v7424;

    // 0x18046f675: mov r8, qword ptr [rbp - 0xd8]
    r8 = v5401;

    // 0x18046f67c: add r8, rsi
    r8 = v7432;

    // 0x18046f67f: add rsi, rcx
    rsi = v7296;

    // 0x18046f686: mov rcx, r11
    rcx = v7440;

    // 0x18046f689: sub rcx, r8
    rcx = v7470;

    // 0x18046f690: sub rsi, r8
    rsi = v7458;

    // 0x18046f693: sub rsi, rcx
    rsi = v7484;

    // 0x18046f696: imul rsi, rax
    rsi = v7492;

    // 0x18046f69a: add rdi, rdx
    rdi = v7384;

    // 0x18046f69d: add rdi, r8
    rdi = v7466;

    // 0x18046f6a0: add rdi, rcx
    rdi = v7480;

    // 0x18046f6a3: add rdi, rsi
    rdi = v7500;

    // 0x18046f6b0: mov r8, qword ptr [rbp - 0x168]
    r8 = v3152;

    // 0x18046f6b7: mov rcx, r8
    rcx = v7538;

    // 0x18046f6c8: mov rax, r8
    rax = v7538;

    // 0x18046f6ce: mov r13, rax
    r13 = v7550;

    // 0x18046f6d1: add rdx, rcx
    rdx = v7542;

    // 0x18046f6d4: mov r14, qword ptr [rbp - 0x90]
    r14 = v3139;

    // 0x18046f6df: add r15, rdx
    r15 = v7557;

    // 0x18046f6e2: mov r9, qword ptr [rbp - 0x48]
    r9 = v6224;

    // 0x18046f6ea: mov r11, r9
    r11 = v7581;

    // 0x18046f6fb: mov r10, r9
    r10 = v7590;

    // 0x18046f70c: mov rax, r9
    rax = v7590;

    // 0x18046f712: mov rcx, rax
    rcx = v7606;

    // 0x18046f715: add rdx, r10
    rdx = v7598;

    // 0x18046f71c: mov r10, r11
    r10 = v7621;

    // 0x18046f723: add r10, rdx
    r10 = v7613;

    // 0x18046f726: add rcx, r13
    rcx = v7555;

    // 0x18046f744: mov rax, r8
    rax = v7538;

    // 0x18046f747: mov rbx, r8
    rbx = v7538;

    // 0x18046f74d: mov r8, rax
    r8 = v7667;

    // 0x18046f750: add rdx, r13
    rdx = v7657;

    // 0x18046f757: add r15, rdx
    r15 = v7674;

    // 0x18046f768: mov rax, r9
    rax = v7590;

    // 0x18046f76e: mov r14, rax
    r14 = v7702;

    // 0x18046f771: add rdx, rsi
    rdx = v7694;

    // 0x18046f778: add r11, rdx
    r11 = v7709;

    // 0x18046f77b: add r8, rax
    r8 = v7702;

    // 0x18046f78a: or al, byte ptr [rbp - 1]
    rax = t113;

    // 0x18046f78d: movzx eax, al
    rax = t114;

    // 0x18046f790: and eax, dword ptr [rbp - 0x38]
    rax = t115;

    // 0x18046f79b: add rcx, r8
    rcx = v7784;

    // 0x18046f7a1: mov r13, qword ptr [rbp - 0x10]
    r13 = v6319;

    // 0x18046f7a5: or r13, qword ptr [rbp - 0x50]
    r13 = v7804;

    // 0x18046f7ad: mov rax, rbx
    rax = v7665;

    // 0x18046f7bd: mov rsi, rax
    rsi = v7821;

    // 0x18046f7c0: add rdx, r12
    rdx = v7813;

    // 0x18046f7c3: mov rbx, qword ptr [rbp - 0x90]
    rbx = v3139;

    // 0x18046f7ce: add rbx, rdx
    rbx = v7828;

    // 0x18046f7d1: add rsi, r14
    rsi = v7707;

    // 0x18046f7d7: sub rsi, r8
    rsi = v7850;

    // 0x18046f7da: sbb rbx, r15
    rbx = v7858;

    // 0x18046f7dd: mov rax, r13
    rax = v7806;

    // 0x18046f7e7: or rdx, rbx
    rdx = v7884;

    // 0x18046f7ea: add rax, rcx
    rax = v7788;

    // 0x18046f7f0: mov r12, qword ptr [rbp - 0x80]
    r12 = v2673;

    // 0x18046f82c: mov rdi, qword ptr [rbp - 0x30]
    rdi = v2930;

    // 0x18046f83a: imul rdi, rax
    rdi = v7982;

    // 0x18046f84b: imul rax, qword ptr [rbp - 0x18]
    rax = t116;

    // 0x18046f850: sub rdi, rax
    rdi = t117;

    // 0x18046f85d: add rcx, rdi
    rcx = t118;

    // 0x18046f860: imul rcx, qword ptr [rbp - 0x20]
    rcx = v8012;

    // 0x18046f865: sub rdi, rcx
    rdi = t119;

    // 0x18046f872: add rdx, rdi
    rdx = t120;

    // 0x18046f87a: sub rdi, rdx
    rdi = v8024;

    // 0x18046f887: add rsi, rdi
    rsi = t121;

    // 0x18046f88a: imul rsi, qword ptr [rbp - 0x28]
    rsi = v8056;

    // 0x18046f88f: sub rdi, rsi
    rdi = t122;

    // 0x18046f892: mov r8, rdi
    r8 = v8068;

    // 0x18046f89f: add rdi, r8
    rdi = t123;

    // 0x18046f8a7: add rax, qword ptr [rbp - 0x170]
    rax = t124;

    // 0x18046f8ae: add rax, rcx
    rax = t125;

    // 0x18046f8b1: add rax, rdx
    rax = v8100;

    // 0x18046f8b4: add rax, rsi
    rax = t126;

    // 0x18046f8b7: add rax, rdi
    rax = v8116;

    // 0x18046f8ba: add rax, qword ptr [rbp - 0x58]
    rax = t127;

    // 0x18046f8c8: add rcx, rax
    rcx = t128;

    // 0x18046f8d2: pop rbp
    rbp = v2057;

    // 0x1803bb974: mov rsp, r12
    rsp = v7916;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v6817;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v7051;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v7230;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v7341;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v2247;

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
    rax = v7528;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18012540a: mov rdi, r8
    rdi = v8182;

    // 0x18012540d: mov rsi, rcx
    rsi = v8190;

    // 0x18012541a: mov r10, r8
    r10 = v8182;

    // 0x18012541d: imul r10, rax
    r10 = t129;

    // 0x180125421: mov rbx, r10
    rbx = v8342;

    // 0x180125424: shr rbx, 0x20
    rbx = t130;

    // 0x180125428: mov rcx, r10
    rcx = v8342;

    // 0x18012542b: shr rcx, 0x3c
    rcx = t131;

    // 0x18012542f: shr rbx, cl
    rbx = t132;

    // 0x180125432: mov r8, rdx
    r8 = v8192;

    // 0x180125435: xor rbx, r10
    rbx = t133;

    // 0x180125438: imul rbx, rax
    rbx = t134;

    // 0x18012543c: xor rbx, rdi
    rbx = t135;

    // 0x18012543f: shl r8, 0x27
    r8 = t136;

    // 0x180125443: or r8, r9
    r8 = t137;

    // 0x180125450: imul rax, rbx
    rax = t138;

    // 0x18012545e: xor rcx, rdi
    rcx = t139;

    // 0x180125461: xor rcx, rax
    rcx = t140;

    // 0x18012546e: imul rax, rbx
    rax = t141;

    // 0x180125479: sub r9, rax
    r9 = t142;

    // 0x18012547c: mov rdx, rsi
    rdx = v8336;

    // 0x18012547f: call r9
    rsp = 0x7fff001fef98;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t143;
    *(uint8_t*)0x7fff001fee4e = t144;
    *(uint8_t*)0x7fff001fee4d = t145;
    *(uint8_t*)0x7fff001fee4c = t146;
    *(uint8_t*)0x7fff001fee4b = t147;
    *(uint8_t*)0x7fff001fee4a = t148;
    *(uint8_t*)0x7fff001fee49 = t149;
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
    *(uint128_t*)0x7fff001fee58 = 0x0;

    // 0x180390149: movups xmmword ptr [rsp + 0x30], xmm3
    *(uint128_t*)0x7fff001fee68 = 0x0;

    // 0x18039014e: mov qword ptr [rsp + 0x40], r8
    *(uint8_t*)0x7fff001fee7f = t150;
    *(uint8_t*)0x7fff001fee7e = t151;
    *(uint8_t*)0x7fff001fee7d = t152;
    *(uint8_t*)0x7fff001fee7c = t153;
    *(uint8_t*)0x7fff001fee7b = t154;
    *(uint8_t*)0x7fff001fee7a = t155;
    *(uint8_t*)0x7fff001fee79 = t156;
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
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t157;
    *(uint8_t*)0x7fff001fee26 = t158;
    *(uint8_t*)0x7fff001fee25 = t159;
    *(uint8_t*)0x7fff001fee24 = t160;
    *(uint8_t*)0x7fff001fee23 = t161;
    *(uint8_t*)0x7fff001fee22 = t162;
    *(uint8_t*)0x7fff001fee21 = t163;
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
    *(uint8_t*)0x7fff001feebf = t164;
    *(uint8_t*)0x7fff001feebe = t165;
    *(uint8_t*)0x7fff001feebd = t166;
    *(uint8_t*)0x7fff001feebc = t167;
    *(uint8_t*)0x7fff001feebb = t168;
    *(uint8_t*)0x7fff001feeba = t169;
    *(uint8_t*)0x7fff001feeb9 = t170;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t171;
    *(uint8_t*)0x7fff001feec6 = t172;
    *(uint8_t*)0x7fff001feec5 = t173;
    *(uint8_t*)0x7fff001feec4 = t174;
    *(uint8_t*)0x7fff001feec3 = t175;
    *(uint8_t*)0x7fff001feec2 = t176;
    *(uint8_t*)0x7fff001feec1 = t177;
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
    *(uint8_t*)0x7fff001feee7 = t178;
    *(uint8_t*)0x7fff001feee6 = t179;
    *(uint8_t*)0x7fff001feee5 = t180;
    *(uint8_t*)0x7fff001feee4 = t181;
    *(uint8_t*)0x7fff001feee3 = t182;
    *(uint8_t*)0x7fff001feee2 = t183;
    *(uint8_t*)0x7fff001feee1 = t184;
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
    *(uint8_t*)0x7fff001feeff = t185;
    *(uint8_t*)0x7fff001feefe = t186;
    *(uint8_t*)0x7fff001feefd = t187;
    *(uint8_t*)0x7fff001feefc = t188;
    *(uint8_t*)0x7fff001feefb = t189;
    *(uint8_t*)0x7fff001feefa = t190;
    *(uint8_t*)0x7fff001feef9 = t191;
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
    *(uint8_t*)0x7fff001fef0f = t192;
    *(uint8_t*)0x7fff001fef0e = t193;
    *(uint8_t*)0x7fff001fef0d = t194;
    *(uint8_t*)0x7fff001fef0c = t195;
    *(uint8_t*)0x7fff001fef0b = t196;
    *(uint8_t*)0x7fff001fef0a = t197;
    *(uint8_t*)0x7fff001fef09 = t198;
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
    *(uint8_t*)0x7fff001fef37 = t199;
    *(uint8_t*)0x7fff001fef36 = t200;
    *(uint8_t*)0x7fff001fef35 = t201;
    *(uint8_t*)0x7fff001fef34 = t202;
    *(uint8_t*)0x7fff001fef33 = t203;
    *(uint8_t*)0x7fff001fef32 = t204;
    *(uint8_t*)0x7fff001fef31 = t205;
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
    *(uint8_t*)0x7fff001fef67 = t206;
    *(uint8_t*)0x7fff001fef66 = t207;
    *(uint8_t*)0x7fff001fef65 = t208;
    *(uint8_t*)0x7fff001fef64 = t209;
    *(uint8_t*)0x7fff001fef63 = t210;
    *(uint8_t*)0x7fff001fef62 = t211;
    *(uint8_t*)0x7fff001fef61 = t212;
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
    *(uint8_t*)0x7fff001fef7f = t213;
    *(uint8_t*)0x7fff001fef7e = t214;
    *(uint8_t*)0x7fff001fef7d = t215;
    *(uint8_t*)0x7fff001fef7c = t216;
    *(uint8_t*)0x7fff001fef7b = t217;
    *(uint8_t*)0x7fff001fef7a = t218;
    *(uint8_t*)0x7fff001fef79 = t219;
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
    *(uint8_t*)0x7fff001fefbf = t220;
    *(uint8_t*)0x7fff001fefbe = t221;
    *(uint8_t*)0x7fff001fefbd = t222;
    *(uint8_t*)0x7fff001fefbc = t223;
    *(uint8_t*)0x7fff001fefbb = t224;
    *(uint8_t*)0x7fff001fefba = t225;
    *(uint8_t*)0x7fff001fefb9 = t226;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803d9e15: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x180af057a: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x180af058b: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x18046e74e: push rbp
    *(uint8_t*)0x7fff001fee37 = t220;
    *(uint8_t*)0x7fff001fee36 = t221;
    *(uint8_t*)0x7fff001fee35 = t222;
    *(uint8_t*)0x7fff001fee34 = t223;
    *(uint8_t*)0x7fff001fee33 = t224;
    *(uint8_t*)0x7fff001fee32 = t225;
    *(uint8_t*)0x7fff001fee31 = t226;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x18046e75d: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0x98;
    *(uint8_t*)0x7fff001fed9e = 0xcf;
    *(uint8_t*)0x7fff001fed9d = 0x66;
    *(uint8_t*)0x7fff001fed9c = 0xb0;
    *(uint8_t*)0x7fff001fed9b = 0x64;
    *(uint8_t*)0x7fff001fed9a = 0x1e;
    *(uint8_t*)0x7fff001fed99 = 0x64;
    *(uint64_t*)0x7fff001fed98 = v2792;

    // 0x18046e78d: cmp r14, rax
    *(bytes<0>*)<sym> = 0x899b897f67b7dd27;

    // 0x18046e794: mov qword ptr [rbp - 0x110], rsi
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v2835;

    // 0x18046e7a7: cmp r14, rax
    *(bytes<0>*)<sym> = 0x899b897f67b7dd28;

    // 0x18046e7cb: mov qword ptr [rbp - 0x38], rdi
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v2865;

    // 0x18046e7e1: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v2930;

    // 0x18046e7fb: mov qword ptr [rbp - 0x80], r12
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x7f;
    *(uint8_t*)0x7fff001fedb4 = 0xff;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x1f;
    *(uint8_t*)0x7fff001fedb1 = 0xee;
    *(uint64_t*)0x7fff001fedb0 = v2673;

    // 0x18046e804: mov qword ptr [rbp - 0x170], rdx
    *(uint8_t*)0x7fff001fecc7 = 0xcf;
    *(uint8_t*)0x7fff001fecc6 = 0xe5;
    *(uint8_t*)0x7fff001fecc5 = 0xb3;
    *(uint8_t*)0x7fff001fecc4 = 0x7f;
    *(uint8_t*)0x7fff001fecc3 = 0xec;
    *(uint8_t*)0x7fff001fecc2 = 0xf2;
    *(uint8_t*)0x7fff001fecc1 = 0x9a;
    *(uint64_t*)0x7fff001fecc0 = v2977;

    // 0x18046e810: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fedcf = t227;
    *(uint8_t*)0x7fff001fedce = t228;
    *(uint8_t*)0x7fff001fedcd = t229;
    *(uint8_t*)0x7fff001fedcc = t230;
    *(uint8_t*)0x7fff001fedcb = t231;
    *(uint8_t*)0x7fff001fedca = t232;
    *(uint8_t*)0x7fff001fedc9 = t233;
    *(uint64_t*)0x7fff001fedc8 = v2996;

    // 0x18046e819: mov qword ptr [rbp - 0x108], rdx
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v3009;

    // 0x18046e825: mov qword ptr [rbp - 0x100], rdx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v3022;

    // 0x18046e831: mov qword ptr [rbp - 0x120], rdx
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v3035;

    // 0x18046e83d: mov qword ptr [rbp - 0x118], rdx
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v3048;

    // 0x18046e849: mov qword ptr [rbp - 0x130], rdx
    *(uint8_t*)0x7fff001fed07 = t234;
    *(uint8_t*)0x7fff001fed06 = t235;
    *(uint8_t*)0x7fff001fed05 = t236;
    *(uint8_t*)0x7fff001fed04 = t237;
    *(uint8_t*)0x7fff001fed03 = t238;
    *(uint8_t*)0x7fff001fed02 = t239;
    *(uint8_t*)0x7fff001fed01 = t240;
    *(uint64_t*)0x7fff001fed00 = v3061;

    // 0x18046e855: mov qword ptr [rbp - 0x150], rdx
    *(uint8_t*)0x7fff001fece7 = t241;
    *(uint8_t*)0x7fff001fece6 = t242;
    *(uint8_t*)0x7fff001fece5 = t243;
    *(uint8_t*)0x7fff001fece4 = t244;
    *(uint8_t*)0x7fff001fece3 = t245;
    *(uint8_t*)0x7fff001fece2 = t246;
    *(uint8_t*)0x7fff001fece1 = t247;
    *(uint64_t*)0x7fff001fece0 = v3074;

    // 0x18046e864: mov qword ptr [rbp - 0x158], rdx
    *(uint8_t*)0x7fff001fecdf = t248;
    *(uint8_t*)0x7fff001fecde = t249;
    *(uint8_t*)0x7fff001fecdd = t250;
    *(uint8_t*)0x7fff001fecdc = t251;
    *(uint8_t*)0x7fff001fecdb = t252;
    *(uint8_t*)0x7fff001fecda = t253;
    *(uint8_t*)0x7fff001fecd9 = t254;
    *(uint64_t*)0x7fff001fecd8 = v3087;

    // 0x18046e873: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fedaf = t255;
    *(uint8_t*)0x7fff001fedae = t256;
    *(uint8_t*)0x7fff001fedad = t257;
    *(uint8_t*)0x7fff001fedac = t258;
    *(uint8_t*)0x7fff001fedab = t259;
    *(uint8_t*)0x7fff001fedaa = t260;
    *(uint8_t*)0x7fff001feda9 = t261;
    *(uint64_t*)0x7fff001feda8 = v3100;

    // 0x18046e882: mov qword ptr [rbp - 0x160], rdx
    *(uint8_t*)0x7fff001fecd7 = t262;
    *(uint8_t*)0x7fff001fecd6 = t263;
    *(uint8_t*)0x7fff001fecd5 = t264;
    *(uint8_t*)0x7fff001fecd4 = t265;
    *(uint8_t*)0x7fff001fecd3 = t266;
    *(uint8_t*)0x7fff001fecd2 = t267;
    *(uint8_t*)0x7fff001fecd1 = t268;
    *(uint64_t*)0x7fff001fecd0 = v3113;

    // 0x18046e891: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v3126;

    // 0x18046e89d: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v3139;

    // 0x18046e8ac: mov qword ptr [rbp - 0x168], rdx
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v3152;

    // 0x18046e9b9: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = 0x9a;
    *(uint8_t*)0x7fff001fecee = 0xcf;
    *(uint8_t*)0x7fff001feced = 0x42;
    *(uint8_t*)0x7fff001fecec = 0xf2;
    *(uint8_t*)0x7fff001feceb = 0x80;
    *(uint8_t*)0x7fff001fecea = 0x41;
    *(uint8_t*)0x7fff001fece9 = 0xe5;
    *(uint64_t*)0x7fff001fece8 = v3432;

    // 0x18046e9cd: mov qword ptr [rbp - 0x138], rsi
    *(uint8_t*)0x7fff001fecff = 0x96;
    *(uint8_t*)0x7fff001fecfe = 0xf1;
    *(uint8_t*)0x7fff001fecfd = 0xe3;
    *(uint8_t*)0x7fff001fecfc = 0x8f;
    *(uint8_t*)0x7fff001fecfb = 0x55;
    *(uint8_t*)0x7fff001fecfa = 0x83;
    *(uint8_t*)0x7fff001fecf9 = 0x88;
    *(uint64_t*)0x7fff001fecf8 = v3452;

    // 0x18046e9d7: mov qword ptr [rbp - 0x140], rbx
    *(uint8_t*)0x7fff001fecf7 = t269;
    *(uint8_t*)0x7fff001fecf6 = t270;
    *(uint8_t*)0x7fff001fecf5 = t271;
    *(uint8_t*)0x7fff001fecf4 = t272;
    *(uint8_t*)0x7fff001fecf3 = t273;
    *(uint8_t*)0x7fff001fecf2 = t274;
    *(uint8_t*)0x7fff001fecf1 = t275;
    *(uint64_t*)0x7fff001fecf0 = v3471;

    // 0x18046ea49: cmp ebx, r11d
    *(bytes<0>*)<sym> = 0x10;

    // 0x18046ea56: test r13d, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x18046ea69: cmp r10d, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x18046ea93: mov qword ptr [rbp - 0xf0], r8
    *(uint8_t*)0x7fff001fed47 = 0x57;
    *(uint8_t*)0x7fff001fed46 = 0x9;
    *(uint8_t*)0x7fff001fed45 = 0xe4;
    *(uint8_t*)0x7fff001fed44 = 0x52;
    *(uint8_t*)0x7fff001fed43 = 0xac;
    *(uint8_t*)0x7fff001fed42 = 0x7b;
    *(uint8_t*)0x7fff001fed41 = 0x7a;
    *(uint64_t*)0x7fff001fed40 = v3755;

    // 0x18046eaa7: mov qword ptr [rbp - 0xf8], rdx
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v3802;

    // 0x18046eaf3: cmp r14, r8
    *(bytes<0>*)<sym> = 0x2310a96c0cb9efc6;

    // 0x18046eb0a: cmp r14, r8
    *(bytes<0>*)<sym> = 0x52e71015da6b1a84;

    // 0x18046eb11: mov qword ptr [rbp - 0x10], r10
    *(uint64_t*)0x7fff001fee20 = v3924;

    // 0x18046eb19: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v3937;

    // 0x18046eb2a: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x52e71015da6b1a83;

    // 0x18046eb36: mov qword ptr [rbp - 0xc0], r11
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v3905;

    // 0x18046eb57: mov dword ptr [rbp - 0x18], edx
    *(uint32_t*)0x7fff001fee18 = 0x0;

    // 0x18046ebdb: mov qword ptr [rbp - 0xe0], r12
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x7f;
    *(uint8_t*)0x7fff001fed54 = 0xff;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x1f;
    *(uint8_t*)0x7fff001fed51 = 0xf0;
    *(uint64_t*)0x7fff001fed50 = v3519;

    // 0x18046ebe5: mov qword ptr [rbp - 0x28], r11
    *(uint64_t*)0x7fff001fee08 = v4169;

    // 0x18046ebf3: mov qword ptr [rbp - 0x78], rsi
    *(uint8_t*)0x7fff001fedbf = 0xfa;
    *(uint8_t*)0x7fff001fedbe = 0x3e;
    *(uint8_t*)0x7fff001fedbd = 0x7a;
    *(uint8_t*)0x7fff001fedbc = 0x5c;
    *(uint8_t*)0x7fff001fedbb = 0x40;
    *(uint8_t*)0x7fff001fedba = 0x30;
    *(uint8_t*)0x7fff001fedb9 = 0xb9;
    *(uint64_t*)0x7fff001fedb8 = v4017;

    // 0x18046ed4b: mov qword ptr [rbp - 0x48], r8
    *(uint8_t*)0x7fff001fedef = t276;
    *(uint8_t*)0x7fff001fedee = t277;
    *(uint8_t*)0x7fff001feded = t278;
    *(uint8_t*)0x7fff001fedec = t279;
    *(uint8_t*)0x7fff001fedeb = t280;
    *(uint8_t*)0x7fff001fedea = t281;
    *(uint8_t*)0x7fff001fede9 = t282;
    *(uint64_t*)0x7fff001fede8 = v4589;

    // 0x18046ed8e: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = t283;
    *(uint8_t*)0x7fff001fed66 = t284;
    *(uint8_t*)0x7fff001fed65 = t285;
    *(uint8_t*)0x7fff001fed64 = t286;
    *(uint8_t*)0x7fff001fed63 = t287;
    *(uint8_t*)0x7fff001fed62 = t288;
    *(uint8_t*)0x7fff001fed61 = t289;
    *(uint64_t*)0x7fff001fed60 = v4667;

    // 0x18046edaf: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = t290;
    *(uint8_t*)0x7fff001fed6e = t291;
    *(uint8_t*)0x7fff001fed6d = t292;
    *(uint8_t*)0x7fff001fed6c = t293;
    *(uint8_t*)0x7fff001fed6b = t294;
    *(uint8_t*)0x7fff001fed6a = t295;
    *(uint8_t*)0x7fff001fed69 = t296;
    *(uint64_t*)0x7fff001fed68 = v4707;

    // 0x18046edd0: mov qword ptr [rbp - 0x58], rdx
    *(uint64_t*)0x7fff001fedd8 = v4741;

    // 0x18046ede2: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v4758;

    // 0x18046ede9: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = 0x6e;
    *(uint8_t*)0x7fff001fed0e = 0x5d;
    *(uint8_t*)0x7fff001fed0d = 0xd3;
    *(uint8_t*)0x7fff001fed0c = 0x1d;
    *(uint8_t*)0x7fff001fed0b = 0xd;
    *(uint8_t*)0x7fff001fed0a = 0xab;
    *(uint8_t*)0x7fff001fed09 = 0xa0;
    *(uint64_t*)0x7fff001fed08 = v4773;

    // 0x18046ee0c: sete byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = t297;
    *(uint8_t*)0x7fff001fee2f = t297;

    // 0x18046ee5c: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v4902;

    // 0x18046ee66: mov byte ptr [rbp - 4], dl
    *(uint8_t*)0x7fff001fee2c = 0x1;

    // 0x18046eea5: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v4986;

    // 0x18046eeaf: mov byte ptr [rbp - 3], bl
    *(uint8_t*)0x7fff001fee2d = 0x1;

    // 0x18046eef0: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v5077;

    // 0x18046eefa: mov byte ptr [rbp - 2], bl
    *(uint8_t*)0x7fff001fee2e = 0x1;

    // 0x18046efac: movzx ecx, sil
    *(bytes<0>*)<sym> = t298;
    *(bytes<0>*)<sym> = t299;

    // 0x18046efb0: and ecx, dword ptr [rbp - 0x38]
    *(bytes<0>*)<sym> = t300;

    // 0x18046efb3: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t301;
    *(uint8_t*)0x7fff001fee1e = t302;
    *(uint8_t*)0x7fff001fee1d = t303;
    *(uint8_t*)0x7fff001fee1c = t304;
    *(uint8_t*)0x7fff001fee1b = t305;
    *(uint8_t*)0x7fff001fee1a = t306;
    *(uint8_t*)0x7fff001fee19 = t307;
    *(uint64_t*)0x7fff001fee18 = v5307;

    // 0x18046efbb: mov qword ptr [rbp - 0x50], r11
    *(uint8_t*)0x7fff001fede7 = t308;
    *(uint8_t*)0x7fff001fede6 = t309;
    *(uint8_t*)0x7fff001fede5 = t310;
    *(uint8_t*)0x7fff001fede4 = t311;
    *(uint8_t*)0x7fff001fede3 = t312;
    *(uint8_t*)0x7fff001fede2 = t313;
    *(uint8_t*)0x7fff001fede1 = t314;
    *(uint64_t*)0x7fff001fede0 = v5325;

    // 0x18046efe6: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5375;

    // 0x18046efff: mov qword ptr [rbp - 0xd8], r14
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v5401;

    // 0x18046f03d: mov dword ptr [rcx + r8], r14d
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint8_t*)0x7fff001fecb0 = 0x0;
    *(uint32_t*)0x7fff001fecb0 = 0x0;

    // 0x18046f05a: cmp r10, rax
    *(bytes<0>*)<sym> = 0x752fc6b7a2ce736d;

    // 0x18046f09d: mov qword ptr [rbp - 0x70], r10
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v5559;

    // 0x18046f0c6: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = t315;
    *(uint8_t*)0x7fff001fedf6 = t316;
    *(uint8_t*)0x7fff001fedf5 = t317;
    *(uint8_t*)0x7fff001fedf4 = t318;
    *(uint8_t*)0x7fff001fedf3 = t319;
    *(uint8_t*)0x7fff001fedf2 = t320;
    *(uint8_t*)0x7fff001fedf1 = t321;
    *(uint64_t*)0x7fff001fedf0 = v5625;

    // 0x18046f145: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5771;

    // 0x18046f15d: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x7993c63e25b52c86;

    // 0x18046f19d: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0xa26005a01fd0b16e;

    // 0x18046f1b1: mov qword ptr [rbp - 0xa0], r15
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v5660;

    // 0x18046f1ef: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x3f629bdcbcd701e5;

    // 0x18046f269: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v6132;

    // 0x18046f273: mov qword ptr [rbp - 0x58], rsi
    *(uint8_t*)0x7fff001feddf = t322;
    *(uint8_t*)0x7fff001fedde = t323;
    *(uint8_t*)0x7fff001feddd = t324;
    *(uint8_t*)0x7fff001feddc = t325;
    *(uint8_t*)0x7fff001feddb = t326;
    *(uint8_t*)0x7fff001fedda = t327;
    *(uint8_t*)0x7fff001fedd9 = t328;
    *(uint64_t*)0x7fff001fedd8 = v6156;

    // 0x18046f283: mov qword ptr [rbp - 0x50], r13
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v6193;

    // 0x18046f29c: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v6224;

    // 0x18046f2e0: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6319;

    // 0x18046f355: mov qword ptr [rbx], r10
    *(uint8_t*)0x7fff001fee47 = t329;
    *(uint8_t*)0x7fff001fee46 = t330;
    *(uint8_t*)0x7fff001fee45 = t331;
    *(uint8_t*)0x7fff001fee44 = t332;
    *(uint8_t*)0x7fff001fee43 = t333;
    *(uint8_t*)0x7fff001fee42 = t334;
    *(uint8_t*)0x7fff001fee41 = t335;
    *(uint64_t*)0x7fff001fee40 = v6164;

    // 0x18046f358: mov qword ptr [rbx + 0x18], rax
    *(uint8_t*)0x7fff001fee5f = 0x0;
    *(uint8_t*)0x7fff001fee5e = 0x0;
    *(uint8_t*)0x7fff001fee5d = 0x0;
    *(uint8_t*)0x7fff001fee5c = 0x0;
    *(uint8_t*)0x7fff001fee5b = 0x0;
    *(uint8_t*)0x7fff001fee5a = 0x0;
    *(uint8_t*)0x7fff001fee59 = 0x0;
    *(uint64_t*)0x7fff001fee58 = v6415;

    // 0x18046f397: mov qword ptr [rbx + 0x20], rcx
    *(uint8_t*)0x7fff001fee67 = 0x0;
    *(uint8_t*)0x7fff001fee66 = 0x0;
    *(uint8_t*)0x7fff001fee65 = 0x0;
    *(uint8_t*)0x7fff001fee64 = 0x0;
    *(uint8_t*)0x7fff001fee63 = 0x0;
    *(uint8_t*)0x7fff001fee62 = 0x0;
    *(uint8_t*)0x7fff001fee61 = 0x0;
    *(uint64_t*)0x7fff001fee60 = v6430;

    // 0x18046f3ba: mov qword ptr [rbx + 0x28], rax
    *(uint8_t*)0x7fff001fee6f = 0x0;
    *(uint8_t*)0x7fff001fee6e = 0x0;
    *(uint8_t*)0x7fff001fee6d = 0x0;
    *(uint8_t*)0x7fff001fee6c = 0x0;
    *(uint8_t*)0x7fff001fee6b = 0x0;
    *(uint8_t*)0x7fff001fee6a = 0x0;
    *(uint8_t*)0x7fff001fee69 = 0x0;
    *(uint64_t*)0x7fff001fee68 = v6528;

    // 0x18046f3be: mov qword ptr [rbx + 0x30], rdx
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x0;
    *(uint8_t*)0x7fff001fee74 = 0x0;
    *(uint8_t*)0x7fff001fee73 = 0x0;
    *(uint8_t*)0x7fff001fee72 = 0x0;
    *(uint8_t*)0x7fff001fee71 = 0x0;
    *(uint64_t*)0x7fff001fee70 = v6541;

    // 0x18046f487: mov qword ptr [rbx + 0x38], r13
    *(uint8_t*)0x7fff001fee7f = t336;
    *(uint8_t*)0x7fff001fee7e = t337;
    *(uint8_t*)0x7fff001fee7d = t338;
    *(uint8_t*)0x7fff001fee7c = t339;
    *(uint8_t*)0x7fff001fee7b = t340;
    *(uint8_t*)0x7fff001fee7a = t341;
    *(uint8_t*)0x7fff001fee79 = t342;
    *(uint64_t*)0x7fff001fee78 = v6817;

    // 0x18046f539: mov qword ptr [rbx + 0x78], rcx
    *(uint8_t*)0x7fff001feebf = t343;
    *(uint8_t*)0x7fff001feebe = t344;
    *(uint8_t*)0x7fff001feebd = t345;
    *(uint8_t*)0x7fff001feebc = t346;
    *(uint8_t*)0x7fff001feebb = t347;
    *(uint8_t*)0x7fff001feeba = t348;
    *(uint8_t*)0x7fff001feeb9 = t349;
    *(uint64_t*)0x7fff001feeb8 = v7051;

    // 0x18046f5bc: mov qword ptr [rbx + 0x80], r11
    *(uint8_t*)0x7fff001feec7 = t350;
    *(uint8_t*)0x7fff001feec6 = t351;
    *(uint8_t*)0x7fff001feec5 = t352;
    *(uint8_t*)0x7fff001feec4 = t353;
    *(uint8_t*)0x7fff001feec3 = t354;
    *(uint8_t*)0x7fff001feec2 = t355;
    *(uint8_t*)0x7fff001feec1 = t356;
    *(uint64_t*)0x7fff001feec0 = v7230;

    // 0x18046f60f: mov qword ptr [r14 + 0xc8], rdi
    *(uint8_t*)0x7fff001fef0f = t357;
    *(uint8_t*)0x7fff001fef0e = t358;
    *(uint8_t*)0x7fff001fef0d = t359;
    *(uint8_t*)0x7fff001fef0c = t360;
    *(uint8_t*)0x7fff001fef0b = t361;
    *(uint8_t*)0x7fff001fef0a = t362;
    *(uint8_t*)0x7fff001fef09 = t363;
    *(uint64_t*)0x7fff001fef08 = v7341;

    // 0x18046f78d: movzx eax, al
    *(bytes<0>*)<sym> = t298;
    *(bytes<0>*)<sym> = t364;

    // 0x18046f790: and eax, dword ptr [rbp - 0x38]
    *(bytes<0>*)<sym> = t365;

    // 0x18046f7f4: mov qword ptr [r12 + 0x170], rdi
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x7f;
    *(uint8_t*)0x7fff001fefb3 = 0xff;
    *(uint8_t*)0x7fff001fefb2 = 0xff;
    *(uint8_t*)0x7fff001fefb1 = 0xff;
    *(uint64_t*)0x7fff001fefb0 = v7528;

    // 0x18046f7fc: mov qword ptr [r12 + 0x180], rax
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint64_t*)0x7fff001fefc0 = v7900;

    // 0x18046f804: mov qword ptr [r12 + 0x188], rdx
    *(uint64_t*)0x7fff001fefc8 = v7908;

    // 0x18046f824: mov qword ptr [r12 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v7961;

    // 0x1803bb977: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3b;
    *(uint8_t*)0x7fff001fee39 = 0xb9;
    *(uint64_t*)0x7fff001fee38 = 0x1803bb97c;

    // 0x1803bb984: call 0x1801253fe
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3b;
    *(uint8_t*)0x7fff001feff9 = 0xb9;
    *(uint64_t*)0x7fff001feff8 = 0x1803bb989;

    // 0x1801253fe: push r15
    *(uint8_t*)0x7fff001feff7 = t366;
    *(uint8_t*)0x7fff001feff6 = t367;
    *(uint8_t*)0x7fff001feff5 = t368;
    *(uint8_t*)0x7fff001feff4 = t369;
    *(uint8_t*)0x7fff001feff3 = t370;
    *(uint8_t*)0x7fff001feff2 = t371;
    *(uint8_t*)0x7fff001feff1 = t372;
    *(uint64_t*)0x7fff001feff0 = v8198;

    // 0x180125400: push r14
    *(uint8_t*)0x7fff001fefef = t373;
    *(uint8_t*)0x7fff001fefee = t374;
    *(uint8_t*)0x7fff001fefed = t375;
    *(uint8_t*)0x7fff001fefec = t376;
    *(uint8_t*)0x7fff001fefeb = t377;
    *(uint8_t*)0x7fff001fefea = t378;
    *(uint8_t*)0x7fff001fefe9 = t379;
    *(uint64_t*)0x7fff001fefe8 = v8202;

    // 0x180125402: push rsi
    *(uint8_t*)0x7fff001fefe7 = t380;
    *(uint8_t*)0x7fff001fefe6 = t381;
    *(uint8_t*)0x7fff001fefe5 = t382;
    *(uint8_t*)0x7fff001fefe4 = t383;
    *(uint8_t*)0x7fff001fefe3 = t384;
    *(uint8_t*)0x7fff001fefe2 = t385;
    *(uint8_t*)0x7fff001fefe1 = t386;
    *(uint64_t*)0x7fff001fefe0 = v8218;

    // 0x180125403: push rdi
    *(uint8_t*)0x7fff001fefdf = t387;
    *(uint8_t*)0x7fff001fefde = t388;
    *(uint8_t*)0x7fff001fefdd = t389;
    *(uint8_t*)0x7fff001fefdc = t390;
    *(uint8_t*)0x7fff001fefdb = t391;
    *(uint8_t*)0x7fff001fefda = t392;
    *(uint8_t*)0x7fff001fefd9 = t393;
    *(uint64_t*)0x7fff001fefd8 = v8176;

    // 0x180125404: push rbp
    *(uint8_t*)0x7fff001fefd7 = t394;
    *(uint8_t*)0x7fff001fefd6 = t395;
    *(uint8_t*)0x7fff001fefd5 = t396;
    *(uint8_t*)0x7fff001fefd4 = t397;
    *(uint8_t*)0x7fff001fefd3 = t398;
    *(uint8_t*)0x7fff001fefd2 = t399;
    *(uint8_t*)0x7fff001fefd1 = t400;
    *(uint64_t*)0x7fff001fefd0 = v8232;

    // 0x180125405: push rbx
    *(uint8_t*)0x7fff001fefcf = t401;
    *(uint8_t*)0x7fff001fefce = t402;
    *(uint8_t*)0x7fff001fefcd = t403;
    *(uint8_t*)0x7fff001fefcc = t404;
    *(uint8_t*)0x7fff001fefcb = t405;
    *(uint8_t*)0x7fff001fefca = t406;
    *(uint8_t*)0x7fff001fefc9 = t407;
    *(uint64_t*)0x7fff001fefc8 = v8210;

    // 0x18012547f: call r9
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x1;
    *(uint8_t*)0x7fff001fef9b = 0x80;
    *(uint8_t*)0x7fff001fef9a = 0x12;
    *(uint8_t*)0x7fff001fef99 = 0x54;
    *(uint64_t*)0x7fff001fef98 = 0x180125482;

    // 0xf4c2ebc8ab3a5601: add byte ptr [rax], al
    *(uint8_t*)0x0 = t408;
    *(uint8_t*)0x0 = t408;

    // 0xf4c2ebc8ab3a5603: add byte ptr [rax], al
    *(uint8_t*)0x0 = t409;
    *(uint8_t*)0x0 = t409;

    // 0xf4c2ebc8ab3a5605: add byte ptr [rax], al
    *(uint8_t*)0x0 = t410;
    *(uint8_t*)0x0 = t410;

    // 0xf4c2ebc8ab3a5607: add byte ptr [rax], al
    *(uint8_t*)0x0 = t411;
    *(uint8_t*)0x0 = t411;

    // 0xf4c2ebc8ab3a5609: add byte ptr [rax], al
    *(uint8_t*)0x0 = t412;
    *(uint8_t*)0x0 = t412;

    // 0xf4c2ebc8ab3a560b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t413;
    *(uint8_t*)0x0 = t413;

    // 0xf4c2ebc8ab3a560d: add byte ptr [rax], al
    *(uint8_t*)0x0 = t414;
    *(uint8_t*)0x0 = t414;

    // 0xf4c2ebc8ab3a560f: add byte ptr [rax], al
    *(uint8_t*)0x0 = t415;
    *(uint8_t*)0x0 = t415;

    // 0xf4c2ebc8ab3a5611: add byte ptr [rax], al
    *(uint8_t*)0x0 = t416;
    *(uint8_t*)0x0 = t416;

    // 0xf4c2ebc8ab3a5613: add byte ptr [rax], al
    *(uint8_t*)0x0 = t417;
    *(uint8_t*)0x0 = t417;

    // 0xf4c2ebc8ab3a5615: add byte ptr [rax], al
    *(uint8_t*)0x0 = t418;
    *(uint8_t*)0x0 = t418;

    // 0xf4c2ebc8ab3a5617: add byte ptr [rax], al
    *(uint8_t*)0x0 = t419;
    *(uint8_t*)0x0 = t419;

    // 0xf4c2ebc8ab3a5619: add byte ptr [rax], al
    *(uint8_t*)0x0 = t420;
    *(uint8_t*)0x0 = t420;

    // 0xf4c2ebc8ab3a561b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t421;
    *(uint8_t*)0x0 = t421;

    // 0xf4c2ebc8ab3a561d: add byte ptr [rax], al
    *(uint8_t*)0x0 = t422;
    *(uint8_t*)0x0 = t422;

    // 0xf4c2ebc8ab3a561f: add byte ptr [rax], al
    *(uint8_t*)0x0 = t423;
    *(uint8_t*)0x0 = t423;

    // 0xf4c2ebc8ab3a5621: add byte ptr [rax], al
    *(uint8_t*)0x0 = t424;
    *(uint8_t*)0x0 = t424;

    // 0xf4c2ebc8ab3a5623: add byte ptr [rax], al
    *(uint8_t*)0x0 = t425;
    *(uint8_t*)0x0 = t425;

    // 0xf4c2ebc8ab3a5625: add byte ptr [rax], al
    *(uint8_t*)0x0 = t426;
    *(uint8_t*)0x0 = t426;

    // 0xf4c2ebc8ab3a5627: add byte ptr [rax], al
    *(uint8_t*)0x0 = t427;
    *(uint8_t*)0x0 = t427;

    // 0xf4c2ebc8ab3a5629: add byte ptr [rax], al
    *(uint8_t*)0x0 = t428;
    *(uint8_t*)0x0 = t428;

    // 0xf4c2ebc8ab3a562b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t429;
    *(uint8_t*)0x0 = t429;

    // 0xf4c2ebc8ab3a562d: add byte ptr [rax], al
    *(uint8_t*)0x0 = t430;
    *(uint8_t*)0x0 = t430;

    // 0xf4c2ebc8ab3a562f: add byte ptr [rax], al
    *(uint8_t*)0x0 = t431;
    *(uint8_t*)0x0 = t431;

    // 0xf4c2ebc8ab3a5631: add byte ptr [rax], al
    *(uint8_t*)0x0 = t432;
    *(uint8_t*)0x0 = t432;

    // 0xf4c2ebc8ab3a5633: add byte ptr [rax], al
    *(uint8_t*)0x0 = t433;
    *(uint8_t*)0x0 = t433;

    // 0xf4c2ebc8ab3a5635: add byte ptr [rax], al
    *(uint8_t*)0x0 = t434;
    *(uint8_t*)0x0 = t434;

    // 0xf4c2ebc8ab3a5637: add byte ptr [rax], al
    *(uint8_t*)0x0 = t435;
    *(uint8_t*)0x0 = t435;

    // 0xf4c2ebc8ab3a5639: add byte ptr [rax], al
    *(uint8_t*)0x0 = t436;
    *(uint8_t*)0x0 = t436;

    // 0xf4c2ebc8ab3a563b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t437;
    *(uint8_t*)0x0 = t437;

    // 0xf4c2ebc8ab3a563d: add byte ptr [rax], al
    *(uint8_t*)0x0 = t438;
    *(uint8_t*)0x0 = t438;

    // 0xf4c2ebc8ab3a563f: add byte ptr [rax], al
    *(uint8_t*)0x0 = t439;
    *(uint8_t*)0x0 = t439;

    // 0xf4c2ebc8ab3a5641: add byte ptr [rax], al
    *(uint8_t*)0x0 = t440;
    *(uint8_t*)0x0 = t440;

    // 0xf4c2ebc8ab3a5643: add byte ptr [rax], al
    *(uint8_t*)0x0 = t441;
    *(uint8_t*)0x0 = t441;

    // 0xf4c2ebc8ab3a5645: add byte ptr [rax], al
    *(uint8_t*)0x0 = t442;
    *(uint8_t*)0x0 = t442;

    // 0xf4c2ebc8ab3a5647: add byte ptr [rax], al
    *(uint8_t*)0x0 = t443;
    *(uint8_t*)0x0 = t443;

    // 0xf4c2ebc8ab3a5649: add byte ptr [rax], al
    *(uint8_t*)0x0 = t444;
    *(uint8_t*)0x0 = t444;

    // 0xf4c2ebc8ab3a564b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t445;
    *(uint8_t*)0x0 = t445;

    // 0xf4c2ebc8ab3a564d: add byte ptr [rax], al
    *(uint8_t*)0x0 = t446;
    *(uint8_t*)0x0 = t446;

    // 0xf4c2ebc8ab3a564f: add byte ptr [rax], al
    *(uint8_t*)0x0 = t447;
    *(uint8_t*)0x0 = t447;

    // 0xf4c2ebc8ab3a5651: add byte ptr [rax], al
    *(uint8_t*)0x0 = t448;
    *(uint8_t*)0x0 = t448;

    // 0xf4c2ebc8ab3a5653: add byte ptr [rax], al
    *(uint8_t*)0x0 = t449;
    *(uint8_t*)0x0 = t449;

    // 0xf4c2ebc8ab3a5655: add byte ptr [rax], al
    *(uint8_t*)0x0 = t450;
    *(uint8_t*)0x0 = t450;
```
