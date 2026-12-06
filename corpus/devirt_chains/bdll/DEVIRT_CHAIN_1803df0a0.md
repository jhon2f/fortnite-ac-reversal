# Devirtualized pseudocode — chain bdll_1803df0a0

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803df0a0` |
| seed | `0x19b3a1b674b0097` |
| insns_emulated | `3934` |
| expected_insns | `1263` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x3465c76186eb56ce` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1200 |
| raw mem_writes | 6628 |
| stmts after lifting | 2748 |
| constant-only writes before fold | 1587 |
| constant-only writes after fold  | 1587 |
| byte-stores coalesced | 138 |
| stmts killed by DCE | 860 |
| CSE duplicate RHS avoided | 53 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.60 |

## Final register state (meta.final_regs)

```
   rax = 0x3465c76186eb42a2
   rcx = 0xabe9467af47f7d59
   rdx = 0x7252c99d6e43b2ae
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefb8
   rip = 0x3465c76186eb56d0
```

## CSE common sub-expressions

```
    t1 = (v2992 - v2805)
    t2 = concat(extract<63:8>(v2054), 0x1)
    t3 = (v4330 + v3527)
    t4 = (v3408 - v4337)
    t5 = (v4353 + v4345)
    t6 = (v4410 - v4337)
    t7 = (v4412 + v4365)
    t8 = (v4442 + v4434)
    t9 = (v4444 + v4452)
   t10 = (v5407 ^ v5403)
   t11 = (v5409 * v5403)
   t12 = (v5420 >> 0x3c)
   t13 = (v5429 >> 0x20)
   t14 = (v5431 >> (zext<64>(extract<7:0>(v5422)) & 0x3f))
   t15 = (v5438 ^ v5416)
   t16 = (v5454 ^ v5452)
   t17 = (v5456 * v5452)
   t18 = (v5467 >> 0x3c)
   t19 = (v5476 >> 0x20)
   t20 = (v5478 >> (zext<64>(extract<7:0>(v5469)) & 0x3f))
   t21 = (v5445 * v5403)
   t22 = (v5485 ^ v5463)
   t23 = (v5496 * v5452)
   t24 = (v5503 ^ v5492)
   t25 = (v5516 ^ v5514)
   t26 = (v5520 * v5514)
   t27 = (v5531 >> 0x3c)
   t28 = (v5540 >> 0x20)
   t29 = (v5542 >> (zext<64>(extract<7:0>(v5533)) & 0x3f))
   t30 = (v5556 ^ v5507)
   t31 = (v5549 ^ v5527)
   t32 = (v5578 * v5514)
   t33 = (v5585 ^ v5492)
   t34 = (v5596 ^ v5589)
   t35 = (v5656 | v5598)
   t36 = concat(extract<63:8>(v5405), ((v5663 == 1) ? 0x1 : 0x0))
   t37 = (v5669 ^ v5667)
   t38 = (v5671 * v5667)
   t39 = (v5682 >> 0x3c)
   t40 = (v5691 >> 0x20)
   t41 = (v5693 >> (zext<64>(extract<7:0>(v5684)) & 0x3f))
   t42 = (v5700 ^ v5678)
   t43 = (v5707 * v5667)
   t44 = (v5714 ^ v5492)
   t45 = (v5732 ^ v5725)
   t46 = concat(0x0, ((v5746 == 1) ? 0x1 : 0x0))
   t47 = (v5765 ^ v5763)
   t48 = (v5767 * v5763)
   t49 = (v5778 >> 0x3c)
   t50 = (v5787 >> 0x20)
   t51 = (v5789 >> (zext<64>(extract<7:0>(v5780)) & 0x3f))
   t52 = (v5796 ^ v5774)
   t53 = (v5823 * v5763)
   t54 = (v5830 ^ v5492)
   t55 = (v5861 ^ v5857)
   t56 = (v5863 * v5857)
   t57 = (v5874 >> 0x3c)
   t58 = (v5883 >> 0x20)
   t59 = (v5885 >> (zext<64>(extract<7:0>(v5876)) & 0x3f))
   t60 = (v5899 + v5849)
   t61 = (v5892 ^ v5870)
   t62 = (v5909 * v5857)
   t63 = (v5922 ^ v5920)
   t64 = (v5924 * v5920)
   t65 = (v5935 >> 0x3c)
   t66 = (v5944 >> 0x20)
   t67 = (v5946 >> (zext<64>(extract<7:0>(v5937)) & 0x3f))
   t68 = (v5953 ^ v5931)
   t69 = (v5960 * v5920)
   t70 = (v5916 ^ v5967)
   t71 = (v5982 ^ v5975)
   t72 = concat(0x0, ((v5996 == 1) ? 0x1 : 0x0))
   t73 = (v6009 ^ v6007)
   t74 = (v6011 * v6007)
   t75 = (v6022 >> 0x3c)
   t76 = (v6031 >> 0x20)
   t77 = (v6033 >> (zext<64>(extract<7:0>(v6024)) & 0x3f))
   t78 = (v6040 ^ v6018)
   t79 = (v6062 * v6007)
   t80 = (v6069 ^ v5967)
   t81 = (v6080 ^ v6073)
   t82 = concat(0x0, ((v6094 == 1) ? 0x1 : 0x0))
   t83 = (v6111 ^ v6109)
   t84 = (v6113 * v6109)
   t85 = (v6124 >> 0x3c)
   t86 = (v6133 >> 0x20)
   t87 = (v6135 >> (zext<64>(extract<7:0>(v6126)) & 0x3f))
   t88 = (v6089 | v5991)
   t89 = (v6142 ^ v6120)
   t90 = (v6156 * v6109)
   t91 = (v6163 ^ v5967)
   t92 = (v6174 ^ v6167)
   t93 = (v6176 | v6149)
   t94 = concat(0x0, ((v6199 == 0) ? 0x1 : 0x0))
   t95 = (v6359 ^ v6357)
   t96 = (v6361 * v6357)
   t97 = (v6372 >> 0x3c)
   t98 = (v6381 >> 0x20)
   t99 = (v6383 >> (zext<64>(extract<7:0>(v6374)) & 0x3f))
  t100 = (v6399 ^ v6397)
  t101 = (v6401 * v6397)
  t102 = (v6412 >> 0x3c)
  t103 = (v6421 >> 0x20)
  t104 = (v6423 >> (zext<64>(extract<7:0>(v6414)) & 0x3f))
  t105 = (v6390 ^ v6368)
  t106 = (v6437 * v6357)
  t107 = (v6430 ^ v6408)
  t108 = (v6448 * v6397)
  t109 = (v6455 ^ v6444)
  t110 = (v6466 ^ v6459)
  t111 = (v6490 ^ v6488)
  t112 = (v6492 * v6488)
  t113 = (v6503 >> 0x3c)
  t114 = (v6512 >> 0x20)
  t115 = (v6514 >> (zext<64>(extract<7:0>(v6505)) & 0x3f))
  t116 = (v6521 ^ v6499)
  t117 = (v6528 * v6488)
  t118 = (v6535 ^ v6444)
  t119 = (v6570 ^ v6563)
  t120 = concat(0x0, ((v6584 == 1) ? 0x1 : 0x0))
  t121 = (v6601 ^ v6599)
  t122 = (v6603 * v6599)
  t123 = (v6614 >> 0x3c)
  t124 = (v6623 >> 0x20)
  t125 = (v6625 >> (zext<64>(extract<7:0>(v6616)) & 0x3f))
  t126 = (v6632 ^ v6610)
  t127 = (v6639 * v6599)
  t128 = (v6646 ^ v6444)
  t129 = (v6657 ^ v6650)
  t130 = (v6579 | v6475)
  t131 = (v6677 | v6659)
  t132 = concat(0x0, ((v6696 == 0) ? 0x1 : 0x0))
  t133 = zext<?>(v6700)
  t134 = (v7257 - v7255)
  t135 = (v7304 - v7311)
  t136 = (v7321 + v7313)
  t137 = (v7535 ^ v7537)
  t138 = (v7539 - v7399)
  t139 = (v7586 - v7399)
  t140 = (v7651 + v7636)
  t141 = (v7700 ^ v7537)
  t142 = (v7715 - v7708)
  t143 = (v7733 - v7740)
  t144 = (v7756 + v7748)
  t145 = (v7827 & v7537)
  t146 = (v7829 + v7829)
  t147 = (v7819 + v7537)
  t148 = (v7844 - v7836)
  t149 = (v7856 >> 0x23)
  t150 = zext<?>(v7878)
  t151 = (v7886 - v7800)
  t152 = (v7846 & v7902)
  t153 = (v7918 >> 0x24)
  t154 = zext<?>(v7942)
  t155 = (v7848 & v7902)
  t156 = zext<?>(v7966)
  t157 = (v7967 << 0x24)
  t158 = (v7951 - v7975)
  t159 = (v7990 + v7983)
  t160 = (v8020 | v5598)
  t161 = (v8035 - v8037)
  t162 = concat(extract<63:8>(v7920), 0x1)
  t163 = (v8022 | v5558)
  t164 = concat(extract<63:8>(v8067), ((v8072 == 0) ? 0x1 : 0x0))
  t165 = concat(extract<63:8>(v8067), (((v8072 == 0) ? 0x1 : 0x0) | 0x1))
  t166 = concat(extract<63:8>(v8067), ((((v8072 == 0) ? 0x1 : 0x0) | 0x1) & 0xdf))
  t167 = zext<?>(v8091)
  t168 = (v8094 * v8039)
  t169 = (v8105 & 0xffffffffffffff00)
  t170 = (v8107 - v8037)
  t171 = (v8114 + v6887)
  t172 = (v8101 + v8037)
  t173 = (v8122 - v8101)
  t174 = concat(0x0, (((v6094 == 1) ? 0x1 : 0x0) & ((v6181 == 1) ? 0x1 : 0x0)))
  t175 = zext<?>(v8182)
  t176 = zext<?>(v8185)
  t177 = (v8186 | v2924)
  t178 = (v8207 * v8218)
  t179 = (v8351 - v8349)
  t180 = (v8368 | v6468)
  t181 = concat(0x0, ((v8375 == 1) ? 0x1 : 0x0))
  t182 = zext<?>(v8453)
  t183 = (v8454 | v2850)
  t184 = (v8468 * v8353)
  t185 = (v8477 + v8349)
  t186 = (v8534 - v8575)
  t187 = (v8577 + v8568)
  t188 = (v8781 - v8818)
  t189 = (v8820 + v8811)
  t190 = zext<?>(v8899)
  t191 = concat(extract<63:8>(v8900), (((v5996 == 1) ? 0x1 : 0x0) & ((v6181 == 1) ? 0x1 : 0x0)))
  t192 = zext<?>(v8910)
  t193 = zext<?>(v8915)
  t194 = (v8916 | v2924)
  t195 = zext<?>(v8988)
  t196 = concat(extract<63:8>(v8989), 0x0)
  t197 = (v8880 * v9014)
  t198 = (v9014 * v8872)
  t199 = extract<127:64>((zext<?>(v9014) * 0x3542160bbac1ef16))
  t200 = (v9026 + v9021)
  t201 = (v9025 + v3688)
  t202 = (v9030 + zext<?>(v9040))
  t203 = zext<?>(v9380)
  t204 = (v9449 * v9447)
  t205 = (v9455 >> 0x20)
  t206 = (v9464 >> 0x3c)
  t207 = (v9457 >> (zext<64>(extract<7:0>(v9466)) & 0x3f))
  t208 = (v9473 ^ v9451)
  t209 = (v9480 * v9447)
  t210 = (v9487 ^ v9338)
  t211 = (v9498 * v9491)
  t212 = (v9504 ^ v9338)
  t213 = (v9506 ^ v9500)
  t214 = (v9520 * v9491)
  t215 = (v9526 - v9522)
  t216 = extract<63:56>(v2059)
  t217 = extract<55:48>(v2059)
  t218 = extract<47:40>(v2059)
  t219 = extract<39:32>(v2059)
  t220 = extract<31:24>(v2059)
  t221 = extract<23:16>(v2059)
  t222 = extract<15:8>(v2059)
  t223 = extract<63:56>(v2050)
  t224 = extract<55:48>(v2050)
  t225 = extract<47:40>(v2050)
  t226 = extract<39:32>(v2050)
  t227 = extract<31:24>(v2050)
  t228 = extract<23:16>(v2050)
  t229 = extract<15:8>(v2050)
  t230 = extract<63:56>(v2056)
  t231 = extract<55:48>(v2056)
  t232 = extract<47:40>(v2056)
  t233 = extract<39:32>(v2056)
  t234 = extract<31:24>(v2056)
  t235 = extract<23:16>(v2056)
  t236 = extract<15:8>(v2056)
  t237 = extract<63:56>(v2048)
  t238 = extract<55:48>(v2048)
  t239 = extract<47:40>(v2048)
  t240 = extract<39:32>(v2048)
  t241 = extract<31:24>(v2048)
  t242 = extract<23:16>(v2048)
  t243 = extract<15:8>(v2048)
  t244 = extract<63:56>(v2049)
  t245 = extract<55:48>(v2049)
  t246 = extract<47:40>(v2049)
  t247 = extract<39:32>(v2049)
  t248 = extract<31:24>(v2049)
  t249 = extract<23:16>(v2049)
  t250 = extract<15:8>(v2049)
  t251 = extract<63:56>(v2055)
  t252 = extract<55:48>(v2055)
  t253 = extract<47:40>(v2055)
  t254 = extract<39:32>(v2055)
  t255 = extract<31:24>(v2055)
  t256 = extract<23:16>(v2055)
  t257 = extract<15:8>(v2055)
  t258 = extract<63:56>(v2054)
  t259 = extract<55:48>(v2054)
  t260 = extract<47:40>(v2054)
  t261 = extract<39:32>(v2054)
  t262 = extract<31:24>(v2054)
  t263 = extract<23:16>(v2054)
  t264 = extract<15:8>(v2054)
  t265 = extract<63:56>(v2051)
  t266 = extract<55:48>(v2051)
  t267 = extract<47:40>(v2051)
  t268 = extract<39:32>(v2051)
  t269 = extract<31:24>(v2051)
  t270 = extract<23:16>(v2051)
  t271 = extract<15:8>(v2051)
  t272 = extract<63:56>(v2247)
  t273 = extract<55:48>(v2247)
  t274 = extract<47:40>(v2247)
  t275 = extract<39:32>(v2247)
  t276 = extract<31:24>(v2247)
  t277 = extract<23:16>(v2247)
  t278 = extract<15:8>(v2247)
  t279 = extract<63:56>(v2058)
  t280 = extract<55:48>(v2058)
  t281 = extract<47:40>(v2058)
  t282 = extract<39:32>(v2058)
  t283 = extract<31:24>(v2058)
  t284 = extract<23:16>(v2058)
  t285 = extract<15:8>(v2058)
  t286 = extract<63:56>(v2053)
  t287 = extract<55:48>(v2053)
  t288 = extract<47:40>(v2053)
  t289 = extract<39:32>(v2053)
  t290 = extract<31:24>(v2053)
  t291 = extract<23:16>(v2053)
  t292 = extract<15:8>(v2053)
  t293 = extract<63:56>(v2057)
  t294 = extract<55:48>(v2057)
  t295 = extract<47:40>(v2057)
  t296 = extract<39:32>(v2057)
  t297 = extract<31:24>(v2057)
  t298 = extract<23:16>(v2057)
  t299 = extract<15:8>(v2057)
  t300 = extract<63:56>(v2805)
  t301 = extract<55:48>(v2805)
  t302 = extract<47:40>(v2805)
  t303 = extract<39:32>(v2805)
  t304 = extract<31:24>(v2805)
  t305 = extract<23:16>(v2805)
  t306 = extract<15:8>(v2805)
  t307 = extract<63:56>(v3449)
  t308 = extract<55:48>(v3449)
  t309 = extract<47:40>(v3449)
  t310 = extract<39:32>(v3449)
  t311 = extract<31:24>(v3449)
  t312 = extract<23:16>(v3449)
  t313 = extract<15:8>(v3449)
  t314 = extract<63:56>(v3475)
  t315 = extract<55:48>(v3475)
  t316 = extract<47:40>(v3475)
  t317 = extract<39:32>(v3475)
  t318 = extract<31:24>(v3475)
  t319 = extract<23:16>(v3475)
  t320 = extract<15:8>(v3475)
  t321 = extract<63:56>(v3488)
  t322 = extract<55:48>(v3488)
  t323 = extract<47:40>(v3488)
  t324 = extract<39:32>(v3488)
  t325 = extract<31:24>(v3488)
  t326 = extract<23:16>(v3488)
  t327 = extract<15:8>(v3488)
  t328 = extract<63:56>(v3501)
  t329 = extract<55:48>(v3501)
  t330 = extract<47:40>(v3501)
  t331 = extract<39:32>(v3501)
  t332 = extract<31:24>(v3501)
  t333 = extract<23:16>(v3501)
  t334 = extract<15:8>(v3501)
  t335 = extract<63:56>(v3527)
  t336 = extract<55:48>(v3527)
  t337 = extract<47:40>(v3527)
  t338 = extract<39:32>(v3527)
  t339 = extract<31:24>(v3527)
  t340 = extract<23:16>(v3527)
  t341 = extract<15:8>(v3527)
  t342 = extract<63:56>(v3553)
  t343 = extract<55:48>(v3553)
  t344 = extract<47:40>(v3553)
  t345 = extract<39:32>(v3553)
  t346 = extract<31:24>(v3553)
  t347 = extract<23:16>(v3553)
  t348 = extract<15:8>(v3553)
  t349 = extract<63:56>(v3566)
  t350 = extract<55:48>(v3566)
  t351 = extract<47:40>(v3566)
  t352 = extract<39:32>(v3566)
  t353 = extract<31:24>(v3566)
  t354 = extract<23:16>(v3566)
  t355 = extract<15:8>(v3566)
  t356 = extract<63:56>(v3579)
  t357 = extract<55:48>(v3579)
  t358 = extract<47:40>(v3579)
  t359 = extract<39:32>(v3579)
  t360 = extract<31:24>(v3579)
  t361 = extract<23:16>(v3579)
  t362 = extract<15:8>(v3579)
  t363 = extract<63:56>(v4504)
  t364 = extract<55:48>(v4504)
  t365 = extract<47:40>(v4504)
  t366 = extract<39:32>(v4504)
  t367 = extract<31:24>(v4504)
  t368 = extract<23:16>(v4504)
  t369 = extract<15:8>(v4504)
  t370 = extract<63:56>(v5558)
  t371 = extract<55:48>(v5558)
  t372 = extract<47:40>(v5558)
  t373 = extract<39:32>(v5558)
  t374 = extract<31:24>(v5558)
  t375 = extract<23:16>(v5558)
  t376 = extract<15:8>(v5558)
  t377 = extract<63:56>(v5598)
  t378 = extract<55:48>(v5598)
  t379 = extract<47:40>(v5598)
  t380 = extract<39:32>(v5598)
  t381 = extract<31:24>(v5598)
  t382 = extract<23:16>(v5598)
  t383 = extract<15:8>(v5598)
  t384 = extract<63:56>(v5741)
  t385 = extract<55:48>(v5741)
  t386 = extract<47:40>(v5741)
  t387 = extract<39:32>(v5741)
  t388 = extract<31:24>(v5741)
  t389 = extract<23:16>(v5741)
  t390 = extract<15:8>(v5741)
  t391 = extract<31:0>(v5998)
  t392 = extract<63:56>(v6468)
  t393 = extract<55:48>(v6468)
  t394 = extract<47:40>(v6468)
  t395 = extract<39:32>(v6468)
  t396 = extract<31:24>(v6468)
  t397 = extract<23:16>(v6468)
  t398 = extract<15:8>(v6468)
  t399 = extract<63:56>(v6659)
  t400 = extract<55:48>(v6659)
  t401 = extract<47:40>(v6659)
  t402 = extract<39:32>(v6659)
  t403 = extract<31:24>(v6659)
  t404 = extract<23:16>(v6659)
  t405 = extract<15:8>(v6659)
  t406 = extract<31:0>(v6698)
  t407 = ((v6696 == 0) ? 0x1 : 0x0)
  t408 = extract<63:56>(v7539)
  t409 = extract<55:48>(v7539)
  t410 = extract<47:40>(v7539)
  t411 = extract<39:32>(v7539)
  t412 = extract<31:24>(v7539)
  t413 = extract<23:16>(v7539)
  t414 = extract<15:8>(v7539)
  t415 = (extract<31:0>(v7860) & 0x255f97)
  t416 = (v7911 - v7904)
  t417 = ((0x12afcb + extract<31:0>(v7920)) + zext<?>(v7936))
  t418 = (v7911 - v7951)
  t419 = (v7942 - (v7878 + zext<?>(v7960)))
  t420 = ((((v8072 == 0) ? 0x1 : 0x0) | 0x1) & 0xdf)
  t421 = zext<?>(v8090)
  t422 = extract<63:56>(v8153)
  t423 = extract<55:48>(v8153)
  t424 = extract<47:40>(v8153)
  t425 = extract<39:32>(v8153)
  t426 = extract<31:24>(v8153)
  t427 = extract<23:16>(v8153)
  t428 = extract<15:8>(v8153)
  t429 = (((v6094 == 1) ? 0x1 : 0x0) & ((v6181 == 1) ? 0x1 : 0x0))
  t430 = zext<?>(v8181)
  t431 = (v8182 & extract<31:0>(v5998))
  t432 = extract<63:56>(v7679)
  t433 = extract<55:48>(v7679)
  t434 = extract<47:40>(v7679)
  t435 = extract<39:32>(v7679)
  t436 = extract<31:24>(v7679)
  t437 = extract<23:16>(v7679)
  t438 = extract<15:8>(v7679)
  t439 = extract<63:56>(v8012)
  t440 = extract<55:48>(v8012)
  t441 = extract<47:40>(v8012)
  t442 = extract<39:32>(v8012)
  t443 = extract<31:24>(v8012)
  t444 = extract<23:16>(v8012)
  t445 = extract<15:8>(v8012)
  t446 = extract<63:56>(v8414)
  t447 = extract<55:48>(v8414)
  t448 = extract<47:40>(v8414)
  t449 = extract<39:32>(v8414)
  t450 = extract<31:24>(v8414)
  t451 = extract<23:16>(v8414)
  t452 = extract<15:8>(v8414)
  t453 = extract<63:56>(v8249)
  t454 = extract<55:48>(v8249)
  t455 = extract<47:40>(v8249)
  t456 = extract<39:32>(v8249)
  t457 = extract<31:24>(v8249)
  t458 = extract<23:16>(v8249)
  t459 = extract<15:8>(v8249)
  t460 = (extract<31:0>(v8451) & extract<31:0>(v8449))
  t461 = extract<63:56>(v8481)
  t462 = extract<55:48>(v8481)
  t463 = extract<47:40>(v8481)
  t464 = extract<39:32>(v8481)
  t465 = extract<31:24>(v8481)
  t466 = extract<23:16>(v8481)
  t467 = extract<15:8>(v8481)
  t468 = extract<63:56>(v8597)
  t469 = extract<55:48>(v8597)
  t470 = extract<47:40>(v8597)
  t471 = extract<39:32>(v8597)
  t472 = extract<31:24>(v8597)
  t473 = extract<23:16>(v8597)
  t474 = extract<15:8>(v8597)
  t475 = extract<63:56>(v8840)
  t476 = extract<55:48>(v8840)
  t477 = extract<47:40>(v8840)
  t478 = extract<39:32>(v8840)
  t479 = extract<31:24>(v8840)
  t480 = extract<23:16>(v8840)
  t481 = extract<15:8>(v8840)
  t482 = (((v5996 == 1) ? 0x1 : 0x0) & ((v6181 == 1) ? 0x1 : 0x0))
  t483 = zext<?>(v8909)
  t484 = (extract<31:0>(v8913) & v8910)
  t485 = extract<63:56>(v9038)
  t486 = extract<55:48>(v9038)
  t487 = extract<47:40>(v9038)
  t488 = extract<39:32>(v9038)
  t489 = extract<31:24>(v9038)
  t490 = extract<23:16>(v9038)
  t491 = extract<15:8>(v9038)
  t492 = extract<63:56>(v9046)
  t493 = extract<55:48>(v9046)
  t494 = extract<47:40>(v9046)
  t495 = extract<39:32>(v9046)
  t496 = extract<31:24>(v9046)
  t497 = extract<23:16>(v9046)
  t498 = extract<15:8>(v9046)
  t499 = concat(v9066, v9067, v9068, v9069, v9070, v9071, v9072, v9073, v9055, v9056, v9057, v9058, v9059, v9060, v9061, v9062)
  t500 = extract<63:56>(v9364)
  t501 = extract<55:48>(v9364)
  t502 = extract<47:40>(v9364)
  t503 = extract<39:32>(v9364)
  t504 = extract<31:24>(v9364)
  t505 = extract<23:16>(v9364)
  t506 = extract<15:8>(v9364)
  t507 = extract<63:56>(v9322)
  t508 = extract<55:48>(v9322)
  t509 = extract<47:40>(v9322)
  t510 = extract<39:32>(v9322)
  t511 = extract<31:24>(v9322)
  t512 = extract<23:16>(v9322)
  t513 = extract<15:8>(v9322)
  t514 = extract<63:56>(v9356)
  t515 = extract<55:48>(v9356)
  t516 = extract<47:40>(v9356)
  t517 = extract<39:32>(v9356)
  t518 = extract<31:24>(v9356)
  t519 = extract<23:16>(v9356)
  t520 = extract<15:8>(v9356)
  t521 = extract<7:0>(v9528)
  t522 = (0x2 * extract<7:0>(v9528))
  t523 = (0x3 * extract<7:0>(v9528))
  t524 = (0x4 * extract<7:0>(v9528))
  t525 = (0x5 * extract<7:0>(v9528))
  t526 = (0x6 * extract<7:0>(v9528))
  t527 = (0x7 * extract<7:0>(v9528))
  t528 = (0x8 * extract<7:0>(v9528))
  t529 = (0x9 * extract<7:0>(v9528))
  t530 = (0xa * extract<7:0>(v9528))
  t531 = (0xb * extract<7:0>(v9528))
  t532 = (0xc * extract<7:0>(v9528))
  t533 = (0xd * extract<7:0>(v9528))
  t534 = (0xe * extract<7:0>(v9528))
  t535 = (0xf * extract<7:0>(v9528))
  t536 = (0x10 * extract<7:0>(v9528))
  t537 = (0x11 * extract<7:0>(v9528))
  t538 = (0x12 * extract<7:0>(v9528))
  t539 = (0x13 * extract<7:0>(v9528))
  t540 = (0x14 * extract<7:0>(v9528))
  t541 = (0x15 * extract<7:0>(v9528))
  t542 = (0x16 * extract<7:0>(v9528))
  t543 = (0x17 * extract<7:0>(v9528))
  t544 = (0x18 * extract<7:0>(v9528))
  t545 = (0x19 * extract<7:0>(v9528))
  t546 = (0x1a * extract<7:0>(v9528))
  t547 = (0x1b * extract<7:0>(v9528))
  t548 = (0x1c * extract<7:0>(v9528))
  t549 = (0x1d * extract<7:0>(v9528))
  t550 = (0x1e * extract<7:0>(v9528))
  t551 = (0x1f * extract<7:0>(v9528))
  t552 = (0x20 * extract<7:0>(v9528))
  t553 = (0x21 * extract<7:0>(v9528))
  t554 = (0x22 * extract<7:0>(v9528))
  t555 = (0x23 * extract<7:0>(v9528))
  t556 = (0x24 * extract<7:0>(v9528))
  t557 = (0x25 * extract<7:0>(v9528))
  t558 = (0x26 * extract<7:0>(v9528))
  t559 = (0x27 * extract<7:0>(v9528))
  t560 = (0x28 * extract<7:0>(v9528))
  t561 = (0x29 * extract<7:0>(v9528))
  t562 = (0x2a * extract<7:0>(v9528))
  t563 = (0x2b * extract<7:0>(v9528))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x180ab8e09: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180b1757d: mov rbp, rsp
    rbp = v2783;

    // 0x180b17587: mov r8, qword ptr [r12 + 0xa0]
    r8 = v2055;

    // 0x180b17593: mov rdi, qword ptr [r12 + 0x170]
    rdi = v2411;

    // 0x180b1759b: mov rdx, qword ptr [r12 + 0x1a0]
    rdx = v2744;

    // 0x180b17636: sub rsi, r8
    rsi = t1;

    // 0x180b17647: mov rdx, rdi
    rdx = v2818;

    // 0x180b1764a: mov r13, rdi
    r13 = v2818;

    // 0x180b17650: mov rbx, rdi
    rbx = v2818;

    // 0x180b17675: mov r10, rdx
    r10 = v3008;

    // 0x180b17678: xor r10, r9
    r10 = v3062;

    // 0x180b1767f: mov rcx, r10
    rcx = v3073;

    // 0x180b17686: mov rax, r10
    rax = v3073;

    // 0x180b17690: or rdi, r8
    rdi = v3030;

    // 0x180b176a4: mov r9, rdx
    r9 = v3008;

    // 0x180b176a7: xor r9, r8
    r9 = v3120;

    // 0x180b176ae: mov rcx, r9
    rcx = v3131;

    // 0x180b176b5: mov r10, r9
    r10 = v3131;

    // 0x180b176e0: sete r14b
    r14 = t2;

    // 0x180b176f2: mov r10, rdx
    r10 = v3008;

    // 0x180b176f5: xor r10, r9
    r10 = v3204;

    // 0x180b176fc: mov rcx, r10
    rcx = v3215;

    // 0x180b17703: mov r11, r10
    r11 = v3215;

    // 0x180b1772f: mov r15, r9
    r15 = v3290;

    // 0x180b17743: mov r10, rdx
    r10 = v3008;

    // 0x180b17746: xor r10, r9
    r10 = v3305;

    // 0x180b1774d: mov rcx, r10
    rcx = v3316;

    // 0x180b17754: mov r11, r10
    r11 = v3316;

    // 0x180b17792: imul r8, rcx
    r8 = v3173;

    // 0x180b17796: mov r14, rcx
    r14 = v3395;

    // 0x180b177a0: mov r9, r11
    r9 = v3408;

    // 0x180b177ac: mov rcx, qword ptr [r12]
    rcx = v2710;

    // 0x180b177b7: mov rax, qword ptr [r12 + 8]
    rax = v2059;

    // 0x180b177c0: mov rcx, qword ptr [r12 + 0x50]
    rcx = v2234;

    // 0x180b177cc: mov rcx, qword ptr [r12 + 0x78]
    rcx = v2048;

    // 0x180b177d8: mov rcx, qword ptr [r12 + 0x80]
    rcx = v2049;

    // 0x180b177e7: mov rcx, qword ptr [r12 + 0xb8]
    rcx = v2054;

    // 0x180b177f6: mov rax, qword ptr [r12 + 0xc0]
    rax = v2398;

    // 0x180b17805: mov rax, qword ptr [r12 + 0xf0]
    rax = v2247;

    // 0x180b17823: mov rcx, qword ptr [r12 + 0x120]
    rcx = v2058;

    // 0x180b17832: mov rax, qword ptr [r12 + 0x138]
    rax = v2053;

    // 0x180b17841: mov rcx, qword ptr [r12 + 0x178]
    rcx = v2057;

    // 0x180b1786e: mov rcx, qword ptr [r12 + 0x198]
    rcx = v2729;

    // 0x180b1787d: mov rax, qword ptr [rbp - 0x78]
    rax = v2805;

    // 0x180b17889: mov rcx, qword ptr [rbp - 0x98]
    rcx = v2924;

    // 0x180b17890: or rcx, qword ptr [rbp - 0x38]
    rcx = v3646;

    // 0x180b17894: imul r9, rcx
    r9 = v3428;

    // 0x180b178ff: or rdi, rsi
    rdi = v3755;

    // 0x180b17909: mov rsi, r15
    rsi = v3794;

    // 0x180b1790f: imul rsi, r14
    rsi = v3798;

    // 0x180b17913: mov r8, r11
    r8 = v3408;

    // 0x180b1791f: imul r8, rcx
    r8 = v3828;

    // 0x180b1793d: or rdi, rsi
    rdi = v3861;

    // 0x180b17940: mov rsi, r15
    rsi = v3794;

    // 0x180b17946: imul rsi, r14
    rsi = v3902;

    // 0x180b1794a: mov r8, r11
    r8 = v3408;

    // 0x180b17956: imul r8, rcx
    r8 = v3932;

    // 0x180b17974: or rdi, rsi
    rdi = v3965;

    // 0x180b17977: mov rsi, r15
    rsi = v3794;

    // 0x180b1797d: imul rsi, r14
    rsi = v4006;

    // 0x180b17981: mov r8, r11
    r8 = v3408;

    // 0x180b1798d: imul r8, rcx
    r8 = v4036;

    // 0x180b179ad: or r9, rsi
    r9 = v4050;

    // 0x180b179b0: mov rsi, r15
    rsi = v3794;

    // 0x180b179b6: imul rsi, r14
    rsi = v4110;

    // 0x180b179ba: mov rdi, r11
    rdi = v3408;

    // 0x180b179ce: imul rdi, rcx
    rdi = v4134;

    // 0x180b179e2: or rbx, rsi
    rbx = v4144;

    // 0x180b179e9: mov r13, r15
    r13 = v3794;

    // 0x180b179ef: mov rsi, r14
    rsi = v3406;

    // 0x180b179f2: imul r13, r14
    r13 = v4217;

    // 0x180b179f6: mov r14, r11
    r14 = v3408;

    // 0x180b179ff: imul r14, rcx
    r14 = v4241;

    // 0x180b17a03: mov r8, r15
    r8 = v3794;

    // 0x180b17a06: sub r8, rdx
    r8 = v4253;

    // 0x180b17a09: imul r8, rsi
    r8 = v4255;

    // 0x180b17a11: mov r9, rsi
    r9 = v4225;

    // 0x180b17a18: mov r15, r11
    r15 = v3408;

    // 0x180b17a1b: sub r15, rdx
    r15 = v4291;

    // 0x180b17a1e: mov r10, rdx
    r10 = v3008;

    // 0x180b17a28: imul r15, rcx
    r15 = v4314;

    // 0x180b17a36: mov rsi, qword ptr [rbp - 0x10]
    rsi = v2820;

    // 0x180b17a3d: add rax, qword ptr [rbp - 0xd0]
    rax = t3;

    // 0x180b17a44: sub r11, rax
    r11 = t4;

    // 0x180b17a51: add rcx, r11
    rcx = t5;

    // 0x180b17a61: mov r8, qword ptr [rbp - 0xe0]
    r8 = v3514;

    // 0x180b17a86: mov rsi, r8
    rsi = v4372;

    // 0x180b17a89: sub rsi, rax
    rsi = t6;

    // 0x180b17a8c: add rsi, rdx
    rsi = t7;

    // 0x180b17a8f: mov r8, qword ptr [rbp - 0x18]
    r8 = v2979;

    // 0x180b17a97: sub rsi, r8
    rsi = v4420;

    // 0x180b17aa4: add rdx, rsi
    rdx = t8;

    // 0x180b17aa7: imul rdi, r9
    rdi = v4402;

    // 0x180b17aab: add rdx, rdi
    rdx = t9;

    // 0x180b17aae: sub rcx, r8
    rcx = v4355;

    // 0x180b17ab1: add r8, rax
    r8 = v4337;

    // 0x180b17ab9: sub rcx, rdx
    rcx = v4464;

    // 0x180b17abc: add r8, rdx
    r8 = v4472;

    // 0x180b17ac4: add r8, rcx
    r8 = v4492;

    // 0x180b17acb: mov rdx, qword ptr [rbp - 0x28]
    rdx = v3633;

    // 0x180b17acf: mov rcx, rdx
    rcx = v4523;

    // 0x180b17ae0: mov r9, rdx
    r9 = v4523;

    // 0x180b17ae6: mov rbx, rcx
    rbx = v4527;

    // 0x180b17b29: mov rdi, rax
    rdi = v4628;

    // 0x180b17b2c: mov rcx, rdx
    rcx = v4629;

    // 0x180b17b2f: mov r10, rdx
    r10 = v4629;

    // 0x180b17b3e: mov rsi, r8
    rsi = v4646;

    // 0x180b17b45: mov rax, r9
    rax = v4538;

    // 0x180b17b4b: mov r12, r8
    r12 = v4646;

    // 0x180b17b56: add r8, rax
    r8 = v4661;

    // 0x180b17b66: mov rax, r9
    rax = v4700;

    // 0x180b17b69: sbb rax, rdx
    rax = v4715;

    // 0x180b17b6c: mov rax, qword ptr [rbp - 0x58]
    rax = v4197;

    // 0x180b17b81: add rdi, r8
    rdi = v4682;

    // 0x180b17b9b: add rsi, qword ptr [rbp - 0x50]
    rsi = v4600;

    // 0x180b17b9f: add rsi, r11
    rsi = v4565;

    // 0x180b17ba2: add rsi, rdx
    rsi = v4782;

    // 0x180b17ba5: add rsi, r10
    rsi = v4639;

    // 0x180b17bae: mov rdx, rcx
    rdx = v4818;

    // 0x180b17bb1: sbb rdx, r9
    rdx = v4833;

    // 0x180b17bb4: mov rdx, qword ptr [rbp - 0x20]
    rdx = v4263;

    // 0x180b17bd6: mov r15, qword ptr [rbp - 0x10]
    r15 = v2820;

    // 0x180b17c05: or rax, rcx
    rax = v4931;

    // 0x180b17c08: mov rdx, qword ptr [rbp - 0x68]
    rdx = v3008;

    // 0x180b17c0c: sub rdx, rax
    rdx = v4975;

    // 0x180b17c14: add rdx, rax
    rdx = v4968;

    // 0x180b17c24: mov rcx, qword ptr [rbp - 0x90]
    rcx = v3540;

    // 0x180b17c4f: mov r14, qword ptr [rbp - 0x28]
    r14 = v3633;

    // 0x180b17c53: mov r8, r14
    r8 = v5038;

    // 0x180b17c56: xor r8, rsi
    r8 = v5036;

    // 0x180b17c5d: mov rcx, r8
    rcx = v5049;

    // 0x180b17c64: mov rdi, r8
    rdi = v5049;

    // 0x180b17c7b: mov r10, r14
    r10 = v5038;

    // 0x180b17c7e: xor r10, r9
    r10 = v5085;

    // 0x180b17c85: mov rcx, r10
    rcx = v5096;

    // 0x180b17c8c: mov r8, r10
    r8 = v5096;

    // 0x180b17cae: mov r10, r14
    r10 = v5038;

    // 0x180b17cb1: xor r10, r9
    r10 = v5147;

    // 0x180b17cb8: mov rcx, r10
    rcx = v5158;

    // 0x180b17cbf: mov r11, r10
    r11 = v5158;

    // 0x180b17cf7: mov r10, r14
    r10 = v5038;

    // 0x180b17cfa: xor r10, r9
    r10 = v5224;

    // 0x180b17d01: mov rcx, r10
    rcx = v5235;

    // 0x180b17d08: mov r11, r10
    r11 = v5235;

    // 0x180b17d40: mov r10, r14
    r10 = v5038;

    // 0x180b17d43: xor r10, r8
    r10 = v5311;

    // 0x180b17d4a: mov rcx, r10
    rcx = v5322;

    // 0x180b17d51: mov r9, r10
    r9 = v5322;

    // 0x180b17d7c: mov r14, rcx
    r14 = v5383;

    // 0x180b17d8d: mov rbx, qword ptr [rbp - 0xc0]
    rbx = v3566;

    // 0x180b17d94: mov r9, rbx
    r9 = v5405;

    // 0x180b17d97: xor r9, rdi
    r9 = t10;

    // 0x180b17d9a: imul r9, rdi
    r9 = t11;

    // 0x180b17d9e: mov rcx, r9
    rcx = v5416;

    // 0x180b17da1: shr rcx, 0x3c
    rcx = t12;

    // 0x180b17da5: mov r8, r9
    r8 = v5416;

    // 0x180b17da8: shr r8, 0x20
    r8 = t13;

    // 0x180b17dac: shr r8, cl
    r8 = t14;

    // 0x180b17daf: xor r8, r9
    r8 = t15;

    // 0x180b17dbc: mov r11, rbx
    r11 = v5405;

    // 0x180b17dbf: xor r11, r10
    r11 = t16;

    // 0x180b17dc2: imul r11, r10
    r11 = t17;

    // 0x180b17dc6: mov rcx, r11
    rcx = v5463;

    // 0x180b17dc9: shr rcx, 0x3c
    rcx = t18;

    // 0x180b17dcd: mov r9, r11
    r9 = v5463;

    // 0x180b17dd0: shr r9, 0x20
    r9 = t19;

    // 0x180b17dd4: shr r9, cl
    r9 = t20;

    // 0x180b17dd7: imul r8, rdi
    r8 = t21;

    // 0x180b17ddb: xor r9, r11
    r9 = t22;

    // 0x180b17dde: imul r9, r10
    r9 = t23;

    // 0x180b17de2: xor r9, r8
    r9 = t24;

    // 0x180b17def: mov r10, rbx
    r10 = v5405;

    // 0x180b17df2: mov r13, rbx
    r13 = v5405;

    // 0x180b17df5: xor r10, rdi
    r10 = t25;

    // 0x180b17df8: imul r10, rdi
    r10 = t26;

    // 0x180b17dfc: mov rcx, r10
    rcx = v5527;

    // 0x180b17dff: shr rcx, 0x3c
    rcx = t27;

    // 0x180b17e03: mov r11, r10
    r11 = v5527;

    // 0x180b17e06: shr r11, 0x20
    r11 = t28;

    // 0x180b17e0a: shr r11, cl
    r11 = t29;

    // 0x180b17e17: xor rcx, r9
    rcx = t30;

    // 0x180b17e1a: mov r9, rcx
    r9 = v5558;

    // 0x180b17e24: xor r11, r10
    r11 = t31;

    // 0x180b17e27: imul r11, rdi
    r11 = t32;

    // 0x180b17e2b: xor r11, r8
    r11 = t33;

    // 0x180b17e38: xor r10, r11
    r10 = t34;

    // 0x180b17e49: mov r14, qword ptr [rbp - 0x18]
    r14 = v2979;

    // 0x180b17e5e: sub rdi, rsi
    rdi = v5642;

    // 0x180b17e65: mov rcx, r9
    rcx = v5565;

    // 0x180b17e68: or rcx, r10
    rcx = t35;

    // 0x180b17e6b: sete bl
    rbx = t36;

    // 0x180b17e78: mov r10, r13
    r10 = v5518;

    // 0x180b17e7b: xor r10, r9
    r10 = t37;

    // 0x180b17e7e: imul r10, r9
    r10 = t38;

    // 0x180b17e82: mov rcx, r10
    rcx = v5678;

    // 0x180b17e85: shr rcx, 0x3c
    rcx = t39;

    // 0x180b17e89: mov r11, r10
    r11 = v5678;

    // 0x180b17e8c: shr r11, 0x20
    r11 = t40;

    // 0x180b17e90: shr r11, cl
    r11 = t41;

    // 0x180b17e93: xor r11, r10
    r11 = t42;

    // 0x180b17e96: imul r11, r9
    r11 = t43;

    // 0x180b17e9d: xor r11, r8
    r11 = t44;

    // 0x180b17eac: xor r9, r11
    r9 = t45;

    // 0x180b17eb6: sete cl
    rcx = t46;

    // 0x180b17eb9: mov rbx, rcx
    rbx = v5759;

    // 0x180b17ec6: mov r11, r13
    r11 = v5518;

    // 0x180b17ec9: xor r11, r10
    r11 = t47;

    // 0x180b17ecc: imul r11, r10
    r11 = t48;

    // 0x180b17ed0: mov rcx, r11
    rcx = v5774;

    // 0x180b17ed3: shr rcx, 0x3c
    rcx = t49;

    // 0x180b17ed7: mov r9, r11
    r9 = v5774;

    // 0x180b17eda: shr r9, 0x20
    r9 = t50;

    // 0x180b17ede: shr r9, cl
    r9 = t51;

    // 0x180b17eeb: xor r9, r11
    r9 = t52;

    // 0x180b17eee: imul r9, r10
    r9 = t53;

    // 0x180b17ef2: xor r9, r8
    r9 = t54;

    // 0x180b17ef5: add rdi, rsi
    rdi = v5616;

    // 0x180b17ef8: sub r9, rdi
    r9 = v5834;

    // 0x180b17f05: mov r13, qword ptr [rbp - 0x40]
    r13 = v3449;

    // 0x180b17f09: mov r11, r13
    r11 = v5859;

    // 0x180b17f0c: xor r11, r8
    r11 = t55;

    // 0x180b17f0f: imul r11, r8
    r11 = t56;

    // 0x180b17f13: mov rcx, r11
    rcx = v5870;

    // 0x180b17f16: shr rcx, 0x3c
    rcx = t57;

    // 0x180b17f1a: mov r10, r11
    r10 = v5870;

    // 0x180b17f1d: shr r10, 0x20
    r10 = t58;

    // 0x180b17f21: shr r10, cl
    r10 = t59;

    // 0x180b17f2e: add r15, r9
    r15 = t60;

    // 0x180b17f31: xor r10, r11
    r10 = t61;

    // 0x180b17f34: imul r10, r8
    r10 = t62;

    // 0x180b17f42: mov r11, r13
    r11 = v5859;

    // 0x180b17f45: xor r11, r9
    r11 = t63;

    // 0x180b17f48: imul r11, r9
    r11 = t64;

    // 0x180b17f4c: mov rcx, r11
    rcx = v5931;

    // 0x180b17f4f: shr rcx, 0x3c
    rcx = t65;

    // 0x180b17f53: mov r8, r11
    r8 = v5931;

    // 0x180b17f56: shr r8, 0x20
    r8 = t66;

    // 0x180b17f5a: shr r8, cl
    r8 = t67;

    // 0x180b17f5d: xor r8, r11
    r8 = t68;

    // 0x180b17f60: imul r8, r9
    r8 = t69;

    // 0x180b17f68: xor r10, r8
    r10 = t70;

    // 0x180b17f77: xor r9, r10
    r9 = t71;

    // 0x180b17f7a: sete cl
    rcx = t72;

    // 0x180b17f8a: mov r11, r13
    r11 = v5859;

    // 0x180b17f8d: xor r11, r10
    r11 = t73;

    // 0x180b17f90: imul r11, r10
    r11 = t74;

    // 0x180b17f94: mov rcx, r11
    rcx = v6018;

    // 0x180b17f97: shr rcx, 0x3c
    rcx = t75;

    // 0x180b17f9b: mov rbx, r11
    rbx = v6018;

    // 0x180b17f9e: shr rbx, 0x20
    rbx = t76;

    // 0x180b17fa2: shr rbx, cl
    rbx = t77;

    // 0x180b17faf: mov r14, qword ptr [rbp - 0x60]
    r14 = v4504;

    // 0x180b17fb7: xor rbx, r11
    rbx = t78;

    // 0x180b17fba: imul rbx, r10
    rbx = t79;

    // 0x180b17fbe: xor rbx, r8
    rbx = t80;

    // 0x180b17fcd: xor rdx, rbx
    rdx = t81;

    // 0x180b17fd0: sete cl
    rcx = t82;

    // 0x180b17fe1: mov r11, r13
    r11 = v5859;

    // 0x180b17fe4: xor r11, r10
    r11 = t83;

    // 0x180b17fe7: imul r11, r10
    r11 = t84;

    // 0x180b17feb: mov rcx, r11
    rcx = v6120;

    // 0x180b17fee: shr rcx, 0x3c
    rcx = t85;

    // 0x180b17ff2: mov rbx, r11
    rbx = v6120;

    // 0x180b17ff5: shr rbx, 0x20
    rbx = t86;

    // 0x180b17ff9: shr rbx, cl
    rbx = t87;

    // 0x180b17ffc: or rdx, r9
    rdx = t88;

    // 0x180b17fff: xor rbx, r11
    rbx = t89;

    // 0x180b18002: imul rbx, r10
    rbx = t90;

    // 0x180b18006: xor rbx, r8
    rbx = t91;

    // 0x180b18013: xor rcx, rbx
    rcx = t92;

    // 0x180b1801d: or rcx, rdx
    rcx = t93;

    // 0x180b1802c: setne r8b
    r8 = t94;

    // 0x180b18030: add r15, rdi
    r15 = v5841;

    // 0x180b1803d: mov rdx, qword ptr [rbp - 0x68]
    rdx = v3008;

    // 0x180b18041: xor rdx, rax
    rdx = v6215;

    // 0x180b18048: mov rcx, rdx
    rcx = v6226;

    // 0x180b1804f: mov rdi, rdx
    rdi = v6226;

    // 0x180b1806b: mov r14, qword ptr [rbp - 0x70]
    r14 = v2894;

    // 0x180b18083: sub rsi, r15
    rsi = v6304;

    // 0x180b1808a: mov rcx, rdi
    rcx = v6266;

    // 0x180b1808d: sub rcx, r15
    rcx = v6318;

    // 0x180b18094: sub rcx, rsi
    rcx = v6320;

    // 0x180b180ae: mov r9, r13
    r9 = v5859;

    // 0x180b180b1: xor r9, r8
    r9 = t95;

    // 0x180b180b4: imul r9, r8
    r9 = t96;

    // 0x180b180b8: mov rcx, r9
    rcx = v6368;

    // 0x180b180bb: shr rcx, 0x3c
    rcx = t97;

    // 0x180b180bf: mov rdx, r9
    rdx = v6368;

    // 0x180b180c2: shr rdx, 0x20
    rdx = t98;

    // 0x180b180c6: shr rdx, cl
    rdx = t99;

    // 0x180b180d3: mov r11, r13
    r11 = v5859;

    // 0x180b180d6: xor r11, r10
    r11 = t100;

    // 0x180b180d9: imul r11, r10
    r11 = t101;

    // 0x180b180dd: mov rcx, r11
    rcx = v6408;

    // 0x180b180e0: shr rcx, 0x3c
    rcx = t102;

    // 0x180b180e4: mov rbx, r11
    rbx = v6408;

    // 0x180b180e7: shr rbx, 0x20
    rbx = t103;

    // 0x180b180eb: shr rbx, cl
    rbx = t104;

    // 0x180b180ee: xor rdx, r9
    rdx = t105;

    // 0x180b180f1: imul rdx, r8
    rdx = t106;

    // 0x180b180f5: xor rbx, r11
    rbx = t107;

    // 0x180b180f8: imul rbx, r10
    rbx = t108;

    // 0x180b180fc: xor rbx, rdx
    rbx = t109;

    // 0x180b18109: xor rcx, rbx
    rcx = t110;

    // 0x180b1810c: mov rbx, rcx
    rbx = v6468;

    // 0x180b18120: mov r9, r13
    r9 = v5859;

    // 0x180b18123: xor r9, r8
    r9 = t111;

    // 0x180b18126: imul r9, r8
    r9 = t112;

    // 0x180b1812a: mov rcx, r9
    rcx = v6499;

    // 0x180b1812d: shr rcx, 0x3c
    rcx = t113;

    // 0x180b18131: mov r10, r9
    r10 = v6499;

    // 0x180b18134: shr r10, 0x20
    r10 = t114;

    // 0x180b18138: shr r10, cl
    r10 = t115;

    // 0x180b1813b: xor r10, r9
    r10 = t116;

    // 0x180b1813e: imul r10, r8
    r10 = t117;

    // 0x180b18142: mov rcx, qword ptr [rbp - 0x30]
    rcx = v4225;

    // 0x180b18151: xor r10, rdx
    r10 = t118;

    // 0x180b18160: xor r9, r10
    r9 = t119;

    // 0x180b18163: sete cl
    rcx = t120;

    // 0x180b18177: mov r8, r13
    r8 = v5859;

    // 0x180b1817a: xor r8, r10
    r8 = t121;

    // 0x180b1817d: imul r8, r10
    r8 = t122;

    // 0x180b18181: mov rcx, r8
    rcx = v6610;

    // 0x180b18184: shr rcx, 0x3c
    rcx = t123;

    // 0x180b18188: mov r11, r8
    r11 = v6610;

    // 0x180b1818b: shr r11, 0x20
    r11 = t124;

    // 0x180b1818f: shr r11, cl
    r11 = t125;

    // 0x180b18192: xor r11, r8
    r11 = t126;

    // 0x180b18195: imul r11, r10
    r11 = t127;

    // 0x180b18199: xor r11, rdx
    r11 = t128;

    // 0x180b181a6: xor rdx, r11
    rdx = t129;

    // 0x180b181b0: or r9, rbx
    r9 = t130;

    // 0x180b181b5: or r9, rdx
    r9 = t131;

    // 0x180b181b8: setne cl
    rcx = t132;

    // 0x180b181bb: mov r10d, ecx
    r10 = t133;

    // 0x180b181ce: mov r9, r12
    r9 = v6203;

    // 0x180b181d8: mov rcx, r9
    rcx = v6721;

    // 0x180b181df: mov rbx, r9
    rbx = v6721;

    // 0x180b181fa: mov r9, r12
    r9 = v6203;

    // 0x180b181fd: mov r14, r12
    r14 = v6203;

    // 0x180b18207: mov rcx, r9
    rcx = v6774;

    // 0x180b1820e: mov r11, r9
    r11 = v6774;

    // 0x180b1821f: mov r8, qword ptr [rbp - 0x38]
    r8 = v2954;

    // 0x180b18231: add rdx, r15
    rdx = v6207;

    // 0x180b1823e: sub r9, rdx
    r9 = v6846;

    // 0x180b18267: mov rbx, r14
    rbx = v6765;

    // 0x180b1826a: mov rax, r14
    rax = v6765;

    // 0x180b18274: mov rcx, rbx
    rcx = v6896;

    // 0x180b1827b: mov r14, rbx
    r14 = v6896;

    // 0x180b182a3: mov r13, r10
    r13 = v6960;

    // 0x180b182b7: mov rbx, rax
    rbx = v6887;

    // 0x180b182c8: mov rcx, rbx
    rcx = v6997;

    // 0x180b182cf: mov r15, rbx
    r15 = v6997;

    // 0x180b18315: mov rcx, rax
    rcx = v7095;

    // 0x180b1831c: mov r12, rax
    r12 = v7095;

    // 0x180b18330: sub r12, qword ptr [rbp - 0x80]
    r12 = v7135;

    // 0x180b18334: sub r12, rsi
    r12 = v7142;

    // 0x180b18337: sub r12, rdi
    r12 = v7150;

    // 0x180b1833a: sub r12, r9
    r12 = v7158;

    // 0x180b1834a: add rdx, qword ptr [rbp - 0xe8]
    rdx = v3436;

    // 0x180b18351: add rdx, r9
    rdx = v7184;

    // 0x180b1836b: mov r13, rdx
    r13 = v7212;

    // 0x180b18375: add rcx, rax
    rcx = v7202;

    // 0x180b1837c: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v3501;

    // 0x180b18383: mov rdi, qword ptr [rbp - 0x88]
    rdi = v3475;

    // 0x180b1838a: sub rdi, rdx
    rdi = t134;

    // 0x180b1838d: mov rax, qword ptr [rbp - 0x28]
    rax = v5383;

    // 0x180b18391: or rax, qword ptr [rbp - 0x20]
    rax = v5624;

    // 0x180b1839c: or rax, qword ptr [rbp - 0x58]
    rax = v5805;

    // 0x180b183a0: mov rcx, rax
    rcx = v7287;

    // 0x180b183b1: mov r8, qword ptr [rbp - 0x10]
    r8 = v2820;

    // 0x180b183b8: lea r9, [rdx + rcx]
    r9 = v7255;

    // 0x180b183bc: sub rsi, r9
    rsi = t135;

    // 0x180b183c9: add rdx, rsi
    rdx = t136;

    // 0x180b183cc: mov r15, qword ptr [rbp - 0xb8]
    r15 = v6286;

    // 0x180b183d7: add rcx, rdx
    rcx = v7333;

    // 0x180b183da: sub rdi, rcx
    rdi = v7259;

    // 0x180b183f7: mov r12, rsi
    r12 = v7364;

    // 0x180b18401: add rdx, r9
    rdx = v7311;

    // 0x180b18404: mov r8, qword ptr [rbp - 0x30]
    r8 = v6541;

    // 0x180b1840c: add rdx, rdi
    rdx = v7385;

    // 0x180b18419: mov r14, qword ptr [rbp - 0xb0]
    r14 = v6887;

    // 0x180b18420: mov rsi, r14
    rsi = v7409;

    // 0x180b1842a: mov rcx, rsi
    rcx = v7420;

    // 0x180b18431: mov r10, rsi
    r10 = v7420;

    // 0x180b1844f: mov rcx, r14
    rcx = v7465;

    // 0x180b18456: mov rbx, r14
    rbx = v7465;

    // 0x180b18488: mov r14, r12
    r14 = v7372;

    // 0x180b1848b: mov r10, qword ptr [rbp - 0xd8]
    r10 = v3553;

    // 0x180b18492: xor r14, r10
    r14 = t137;

    // 0x180b1849c: sub r14, rdx
    r14 = t138;

    // 0x180b1849f: mov r9, qword ptr [rbp - 0x40]
    r9 = v6818;

    // 0x180b184a7: mov rsi, qword ptr [rbp - 0x90]
    rsi = v3540;

    // 0x180b184ae: mov r11, rsi
    r11 = v7571;

    // 0x180b184c5: mov rdi, rsi
    rdi = v7571;

    // 0x180b184dd: sub r12, rdx
    r12 = t139;

    // 0x180b184e0: sub r12, r14
    r12 = v7643;

    // 0x180b184e3: add r12, rcx
    r12 = t140;

    // 0x180b184e6: add r14, rdx
    r14 = v7399;

    // 0x180b184ed: add r14, r12
    r14 = v7667;

    // 0x180b184fa: mov rdx, qword ptr [rbp - 0x10]
    rdx = v2820;

    // 0x180b1850e: xor r11, r10
    r11 = t141;

    // 0x180b18511: mov rcx, qword ptr [rbp - 0x170]
    rcx = v3488;

    // 0x180b18518: sub rcx, r11
    rcx = t142;

    // 0x180b1851f: mov rsi, rcx
    rsi = v7717;

    // 0x180b1852f: add r11, rax
    r11 = v7708;

    // 0x180b18532: sub rcx, r11
    rcx = t143;

    // 0x180b1853f: add rdx, rcx
    rdx = t144;

    // 0x180b18542: mov r13, r15
    r13 = v7331;

    // 0x180b18549: add rax, rdx
    rax = v7768;

    // 0x180b1854c: sub rsi, rax
    rsi = v7729;

    // 0x180b1854f: add rdx, r11
    rdx = v7740;

    // 0x180b18556: add rdx, rsi
    rdx = v7788;

    // 0x180b18573: mov rax, r12
    rax = v7819;

    // 0x180b18576: and rax, r10
    rax = t145;

    // 0x180b18579: add rax, rax
    rax = t146;

    // 0x180b1857c: lea rdi, [r12 + r10]
    rdi = t147;

    // 0x180b18580: mov r11, rdi
    r11 = v7844;

    // 0x180b18583: sub rdi, rax
    rdi = t148;

    // 0x180b18586: mov rcx, r10
    rcx = v7537;

    // 0x180b18589: mov r15, r10
    r15 = v7537;

    // 0x180b1858c: shr rcx, 0x23
    rcx = t149;

    // 0x180b18590: mov rsi, r12
    rsi = v7819;

    // 0x180b18593: mov rax, r12
    rax = v7819;

    // 0x180b1859a: and ecx, r12d
    rcx = t150;

    // 0x180b1859d: mov r8, qword ptr [rbp - 0xd0]
    r8 = v3527;

    // 0x180b185a4: sub r8, rdx
    r8 = t151;

    // 0x180b185ab: mov r10, r9
    r10 = v7565;

    // 0x180b185bb: and r11, r9
    r11 = t152;

    // 0x180b185be: mov r12, r15
    r12 = v7858;

    // 0x180b185c1: shr r12, 0x24
    r12 = t153;

    // 0x180b185cc: adc eax, r12d
    rax = t154;

    // 0x180b185cf: and rdi, r9
    rdi = t155;

    // 0x180b185d5: sbb eax, ecx
    rax = t156;

    // 0x180b185d7: add r8, rdx
    r8 = v7800;

    // 0x180b185da: shl rax, 0x24
    rax = t157;

    // 0x180b185de: sub rdi, r8
    rdi = t158;

    // 0x180b185e1: add rdi, rax
    rdi = t159;

    // 0x180b185e4: mov r15, qword ptr [rbp - 0x108]
    r15 = v7212;

    // 0x180b185ef: add rdi, r8
    rdi = v7975;

    // 0x180b185f2: mov rsi, qword ptr [rbp - 0x140]
    rsi = v5741;

    // 0x180b185f9: or rsi, qword ptr [rbp - 0x148]
    rsi = t160;

    // 0x180b18600: mov rax, qword ptr [rbp - 0x10]
    rax = v2820;

    // 0x180b18606: mov r11, qword ptr [rbp - 0x78]
    r11 = v2805;

    // 0x180b1860a: mov rcx, r11
    rcx = v8033;

    // 0x180b1860d: mov rdx, qword ptr [rbp - 0x178]
    rdx = v3618;

    // 0x180b18614: sub rcx, rdx
    rcx = t161;

    // 0x180b18617: mov r8, qword ptr [rbp - 0x30]
    r8 = v6541;

    // 0x180b1861b: mov r9, r8
    r9 = v8047;

    // 0x180b1861e: or r9, r13
    r9 = v7766;

    // 0x180b18621: mov r12b, byte ptr [rbp - 2]
    r12 = t162;

    // 0x180b18628: or rsi, qword ptr [rbp - 0x150]
    rsi = t163;

    // 0x180b1862f: setne sil
    rsi = t164;

    // 0x180b18633: or sil, r12b
    rsi = t165;

    // 0x180b18636: and sil, al
    rsi = t166;

    // 0x180b18639: movzx eax, sil
    rax = t167;

    // 0x180b1863d: or rax, r9
    rax = v8092;

    // 0x180b18640: imul rax, rcx
    rax = t168;

    // 0x180b18644: mov rsi, r11
    rsi = v8033;

    // 0x180b18647: and rsi, 0xffffffffffffff00
    rsi = t169;

    // 0x180b1864e: sub rsi, rdx
    rsi = t170;

    // 0x180b18651: add rsi, qword ptr [rbp - 0xb0]
    rsi = t171;

    // 0x180b18658: lea rcx, [rax + rdx]
    rcx = t172;

    // 0x180b1865c: sub rsi, rax
    rsi = t173;

    // 0x180b1865f: mov rax, r15
    rax = v8006;

    // 0x180b18662: or rax, r10
    rax = v7900;

    // 0x180b18669: add rsi, rcx
    rsi = v8130;

    // 0x180b18670: mov rcx, qword ptr [rbp - 0x50]
    rcx = v6096;

    // 0x180b18674: and cl, byte ptr [rbp - 0x60]
    rcx = t174;

    // 0x180b18677: movzx ecx, cl
    rcx = t175;

    // 0x180b1867a: and ecx, dword ptr [rbp - 0x18]
    rcx = t176;

    // 0x180b1867d: or rcx, qword ptr [rbp - 0x98]
    rcx = t177;

    // 0x180b18684: or rcx, r8
    rcx = v8193;

    // 0x180b18687: or rcx, rax
    rcx = v8200;

    // 0x180b1868a: mov rax, qword ptr [rbp - 0xc8]
    rax = v3501;

    // 0x180b18691: mov rdx, qword ptr [rbp - 0x68]
    rdx = v3008;

    // 0x180b18695: sub rax, rdx
    rax = v8214;

    // 0x180b18698: imul rcx, rax
    rcx = t178;

    // 0x180b186b6: add rcx, rdx
    rcx = v8226;

    // 0x180b186b9: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v3514;

    // 0x180b186c0: mov rax, rdx
    rax = v8257;

    // 0x180b186ec: mov rax, r11
    rax = v8316;

    // 0x180b186ef: mov r13, qword ptr [rbp - 0x90]
    r13 = v3540;

    // 0x180b186f9: mov r8, r15
    r8 = v8006;

    // 0x180b18700: add rax, r13
    rax = v8325;

    // 0x180b18703: mov rsi, qword ptr [rbp - 0x110]
    rsi = v7539;

    // 0x180b1870a: mov r10, qword ptr [rbp - 0xd8]
    r10 = v3553;

    // 0x180b18711: sub r10, rsi
    r10 = t179;

    // 0x180b18716: mov r15, qword ptr [rbp - 0x120]
    r15 = v6659;

    // 0x180b1871d: or r15, qword ptr [rbp - 0x128]
    r15 = t180;

    // 0x180b18724: mov r12, qword ptr [rbp - 0x168]
    r12 = v2673;

    // 0x180b1872b: mov r15, qword ptr [rbp - 0x48]
    r15 = v7236;

    // 0x180b18740: mov rdi, qword ptr [rbp - 0x78]
    rdi = v8153;

    // 0x180b1875c: sete dl
    rdx = t181;

    // 0x180b1875f: mov rax, qword ptr [rbp - 0x130]
    rax = v6586;

    // 0x180b18766: and eax, edx
    rax = t182;

    // 0x180b18768: or rax, qword ptr [rbp - 0x1b8]
    rax = t183;

    // 0x180b1876f: or rax, r8
    rax = v8461;

    // 0x180b18772: mov r14, r8
    r14 = v8335;

    // 0x180b18775: imul rax, r10
    rax = t184;

    // 0x180b18779: add rax, rsi
    rax = t185;

    // 0x180b1879e: mov rax, rcx
    rax = v8511;

    // 0x180b187ae: mov r8, r13
    r8 = v8325;

    // 0x180b187b8: mov r13, rdx
    r13 = v8521;

    // 0x180b187c2: mov rdi, qword ptr [rbp - 0x80]
    rdi = v7595;

    // 0x180b187cc: mov rax, qword ptr [rbp - 0xc0]
    rax = v3566;

    // 0x180b187d3: sub rsi, rax
    rsi = t186;

    // 0x180b187d6: add rsi, rcx
    rsi = t187;

    // 0x180b187dd: add rsi, rax
    rsi = v8575;

    // 0x180b187e8: mov r10, qword ptr [rbp - 0x58]
    r10 = v5805;

    // 0x180b187ec: or r9, r10
    r9 = v8616;

    // 0x180b187ef: or r9, qword ptr [rbp - 0x88]
    r9 = v7269;

    // 0x180b187f6: mov rcx, qword ptr [rbp - 0x10]
    rcx = v2820;

    // 0x180b18800: mov rax, qword ptr [rbp - 0x160]
    rax = v4874;

    // 0x180b1880a: mov rcx, qword ptr [rbp - 0x68]
    rcx = v3008;

    // 0x180b1880e: sub rcx, rax
    rcx = v8658;

    // 0x180b18815: mov rdx, qword ptr [rbp - 0x118]
    rdx = v7364;

    // 0x180b1881c: sub rdx, rax
    rdx = v8672;

    // 0x180b1881f: add rax, rcx
    rax = v8668;

    // 0x180b18822: sub rdx, rcx
    rdx = v8674;

    // 0x180b18825: mov r15, qword ptr [rbp - 0x40]
    r15 = v6818;

    // 0x180b1882d: add rdx, rax
    rdx = v8682;

    // 0x180b18830: sub r11, rdx
    r11 = v8316;

    // 0x180b18837: add r11, rdx
    r11 = v8704;

    // 0x180b1885c: mov rax, rcx
    rax = v8754;

    // 0x180b18862: mov rdx, r8
    rdx = v8530;

    // 0x180b18878: mov rax, qword ptr [rbp - 0x188]
    rax = v3579;

    // 0x180b1887f: sub rdx, rax
    rdx = t188;

    // 0x180b18882: add rdx, rcx
    rdx = t189;

    // 0x180b18889: add rdx, rax
    rdx = v8818;

    // 0x180b1888c: mov rsi, qword ptr [rbp - 0x190]
    rsi = v3605;

    // 0x180b188a4: mov rdi, qword ptr [rbp - 0x198]
    rdi = v3592;

    // 0x180b188c6: mov eax, dword ptr [rbp - 0x18]
    rax = t190;

    // 0x180b188c9: and al, byte ptr [rbp - 0x60]
    rax = t191;

    // 0x180b188cc: movzx eax, al
    rax = t192;

    // 0x180b188cf: mov r8, qword ptr [rbp - 0x50]
    r8 = v6096;

    // 0x180b188d3: and r8d, eax
    r8 = t193;

    // 0x180b188d6: or r8, qword ptr [rbp - 0x98]
    r8 = t194;

    // 0x180b188e6: mov rax, qword ptr [rbp - 0x70]
    rax = v2894;

    // 0x180b188ef: mov rsi, qword ptr [rbp - 0x1b0]
    rsi = v3290;

    // 0x180b18901: mov rdx, qword ptr [rbp - 0x38]
    rdx = v2954;

    // 0x180b1890a: mov r9, qword ptr [rbp - 0x138]
    r9 = v6960;

    // 0x180b18914: mov eax, dword ptr [rbp - 0xa0]
    rax = t195;

    // 0x180b1891a: and al, dl
    rax = t196;

    // 0x180b1891f: or rax, r8
    rax = v8923;

    // 0x180b18922: or rax, rsi
    rax = v9000;

    // 0x180b18925: or rax, r9
    rax = v9007;

    // 0x180b18928: imul rdi, rax
    rdi = t197;

    // 0x180b1892c: mul rcx
    rax = t198;
    rdx = t199;

    // 0x180b1892f: add rdx, rdi
    rdx = t200;

    // 0x180b18932: add rax, qword ptr [rbp - 0x1a0]
    rax = t201;

    // 0x180b18939: adc rdx, qword ptr [rbp - 0x1a8]
    rdx = t202;

    // 0x180b1897a: mov rax, qword ptr [rbp - 0x28]
    rax = v5383;

    // 0x180b18982: add rcx, qword ptr [rbp - 0x1c0]
    rcx = v3462;

    // 0x180b18989: mov rsi, r10
    rsi = v8616;

    // 0x180b1898c: or rsi, qword ptr [rbp - 0x20]
    rsi = v5624;

    // 0x180b189a8: add rax, rdx
    rax = v9136;

    // 0x180b189af: sub rdx, rax
    rdx = v9132;

    // 0x180b189bc: add rsi, rdx
    rsi = v9158;

    // 0x180b189c7: sub rdx, rsi
    rdx = v9150;

    // 0x180b189d4: add rdi, rdx
    rdi = v9180;

    // 0x180b189dc: sub rdx, rdi
    rdx = v9172;

    // 0x180b189e9: add r8, rdx
    r8 = v9202;

    // 0x180b189f0: sub rdx, r8
    rdx = v9194;

    // 0x180b189fd: add r9, rdx
    r9 = v9224;

    // 0x180b18a04: add rax, rcx
    rax = v9113;

    // 0x180b18a07: add rax, rsi
    rax = v9238;

    // 0x180b18a0a: add rax, rdi
    rax = v9246;

    // 0x180b18a0d: add rax, r8
    rax = v9254;

    // 0x180b18a10: add rax, r9
    rax = v9262;

    // 0x180b18a2b: pop rbp
    rbp = v2057;

    // 0x1803c69e7: mov rsp, r12
    rsp = v8377;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v2050;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v7679;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v8012;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v8414;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v8249;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v2051;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v2247;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v8341;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v8481;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v8597;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v8724;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v8840;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = t203;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x18001438d: mov rsi, rcx
    rsi = v9336;

    // 0x18001439a: mov r8, rdx
    r8 = v9338;

    // 0x18001439d: imul r8, rax
    r8 = t204;

    // 0x1800143a1: mov r9, r8
    r9 = v9451;

    // 0x1800143a4: shr r9, 0x20
    r9 = t205;

    // 0x1800143a8: mov rcx, r8
    rcx = v9451;

    // 0x1800143ab: shr rcx, 0x3c
    rcx = t206;

    // 0x1800143af: shr r9, cl
    r9 = t207;

    // 0x1800143b2: xor r9, r8
    r9 = t208;

    // 0x1800143b5: imul r9, rax
    r9 = t209;

    // 0x1800143b9: xor r9, rdx
    r9 = t210;

    // 0x1800143c6: imul rax, r9
    rax = t211;

    // 0x1800143d4: xor rdi, rdx
    rdi = t212;

    // 0x1800143d7: xor rdi, rax
    rdi = t213;

    // 0x1800143e4: imul rbx, r9
    rbx = t214;

    // 0x1800143ef: sub rax, rbx
    rax = t215;

    // 0x1800143f2: mov rcx, rdi
    rcx = v9513;

    // 0x1800143f5: call rax
    rsp = 0x7fff001fefb8;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t216;
    *(uint8_t*)0x7fff001fee4e = t217;
    *(uint8_t*)0x7fff001fee4d = t218;
    *(uint8_t*)0x7fff001fee4c = t219;
    *(uint8_t*)0x7fff001fee4b = t220;
    *(uint8_t*)0x7fff001fee4a = t221;
    *(uint8_t*)0x7fff001fee49 = t222;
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
    *(uint8_t*)0x7fff001fee7f = t223;
    *(uint8_t*)0x7fff001fee7e = t224;
    *(uint8_t*)0x7fff001fee7d = t225;
    *(uint8_t*)0x7fff001fee7c = t226;
    *(uint8_t*)0x7fff001fee7b = t227;
    *(uint8_t*)0x7fff001fee7a = t228;
    *(uint8_t*)0x7fff001fee79 = t229;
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
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t230;
    *(uint8_t*)0x7fff001fee26 = t231;
    *(uint8_t*)0x7fff001fee25 = t232;
    *(uint8_t*)0x7fff001fee24 = t233;
    *(uint8_t*)0x7fff001fee23 = t234;
    *(uint8_t*)0x7fff001fee22 = t235;
    *(uint8_t*)0x7fff001fee21 = t236;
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
    *(uint8_t*)0x7fff001feebf = t237;
    *(uint8_t*)0x7fff001feebe = t238;
    *(uint8_t*)0x7fff001feebd = t239;
    *(uint8_t*)0x7fff001feebc = t240;
    *(uint8_t*)0x7fff001feebb = t241;
    *(uint8_t*)0x7fff001feeba = t242;
    *(uint8_t*)0x7fff001feeb9 = t243;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t244;
    *(uint8_t*)0x7fff001feec6 = t245;
    *(uint8_t*)0x7fff001feec5 = t246;
    *(uint8_t*)0x7fff001feec4 = t247;
    *(uint8_t*)0x7fff001feec3 = t248;
    *(uint8_t*)0x7fff001feec2 = t249;
    *(uint8_t*)0x7fff001feec1 = t250;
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
    *(uint8_t*)0x7fff001feee7 = t251;
    *(uint8_t*)0x7fff001feee6 = t252;
    *(uint8_t*)0x7fff001feee5 = t253;
    *(uint8_t*)0x7fff001feee4 = t254;
    *(uint8_t*)0x7fff001feee3 = t255;
    *(uint8_t*)0x7fff001feee2 = t256;
    *(uint8_t*)0x7fff001feee1 = t257;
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
    *(uint8_t*)0x7fff001feeff = t258;
    *(uint8_t*)0x7fff001feefe = t259;
    *(uint8_t*)0x7fff001feefd = t260;
    *(uint8_t*)0x7fff001feefc = t261;
    *(uint8_t*)0x7fff001feefb = t262;
    *(uint8_t*)0x7fff001feefa = t263;
    *(uint8_t*)0x7fff001feef9 = t264;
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
    *(uint8_t*)0x7fff001fef0f = t265;
    *(uint8_t*)0x7fff001fef0e = t266;
    *(uint8_t*)0x7fff001fef0d = t267;
    *(uint8_t*)0x7fff001fef0c = t268;
    *(uint8_t*)0x7fff001fef0b = t269;
    *(uint8_t*)0x7fff001fef0a = t270;
    *(uint8_t*)0x7fff001fef09 = t271;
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
    *(uint8_t*)0x7fff001fef37 = t272;
    *(uint8_t*)0x7fff001fef36 = t273;
    *(uint8_t*)0x7fff001fef35 = t274;
    *(uint8_t*)0x7fff001fef34 = t275;
    *(uint8_t*)0x7fff001fef33 = t276;
    *(uint8_t*)0x7fff001fef32 = t277;
    *(uint8_t*)0x7fff001fef31 = t278;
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
    *(uint8_t*)0x7fff001fef67 = t279;
    *(uint8_t*)0x7fff001fef66 = t280;
    *(uint8_t*)0x7fff001fef65 = t281;
    *(uint8_t*)0x7fff001fef64 = t282;
    *(uint8_t*)0x7fff001fef63 = t283;
    *(uint8_t*)0x7fff001fef62 = t284;
    *(uint8_t*)0x7fff001fef61 = t285;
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
    *(uint8_t*)0x7fff001fef7f = t286;
    *(uint8_t*)0x7fff001fef7e = t287;
    *(uint8_t*)0x7fff001fef7d = t288;
    *(uint8_t*)0x7fff001fef7c = t289;
    *(uint8_t*)0x7fff001fef7b = t290;
    *(uint8_t*)0x7fff001fef7a = t291;
    *(uint8_t*)0x7fff001fef79 = t292;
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
    *(uint8_t*)0x7fff001fefbf = t293;
    *(uint8_t*)0x7fff001fefbe = t294;
    *(uint8_t*)0x7fff001fefbd = t295;
    *(uint8_t*)0x7fff001fefbc = t296;
    *(uint8_t*)0x7fff001fefbb = t297;
    *(uint8_t*)0x7fff001fefba = t298;
    *(uint8_t*)0x7fff001fefb9 = t299;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x180390239: mov qword ptr [rsp + 0x198], r10
    *(uint8_t*)0x7fff001fefd7 = 0x0;
    *(uint8_t*)0x7fff001fefd6 = 0x0;
    *(uint8_t*)0x7fff001fefd5 = 0x0;
    *(uint8_t*)0x7fff001fefd4 = 0x0;
    *(uint8_t*)0x7fff001fefd3 = 0x0;
    *(uint8_t*)0x7fff001fefd2 = 0x0;
    *(uint8_t*)0x7fff001fefd1 = 0x0;
    *(uint64_t*)0x7fff001fefd0 = 0x0;

    // 0x1803df0b7: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x180ab8e1a: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x180ab8e28: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x180ab8e3d: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x180b1757c: push rbp
    *(uint8_t*)0x7fff001fee37 = t293;
    *(uint8_t*)0x7fff001fee36 = t294;
    *(uint8_t*)0x7fff001fee35 = t295;
    *(uint8_t*)0x7fff001fee34 = t296;
    *(uint8_t*)0x7fff001fee33 = t297;
    *(uint8_t*)0x7fff001fee32 = t298;
    *(uint8_t*)0x7fff001fee31 = t299;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180b1758f: mov qword ptr [rbp - 0x78], r8
    *(uint8_t*)0x7fff001fedbf = t300;
    *(uint8_t*)0x7fff001fedbe = t301;
    *(uint8_t*)0x7fff001fedbd = t302;
    *(uint8_t*)0x7fff001fedbc = t303;
    *(uint8_t*)0x7fff001fedbb = t304;
    *(uint8_t*)0x7fff001fedba = t305;
    *(uint8_t*)0x7fff001fedb9 = t306;
    *(uint64_t*)0x7fff001fedb8 = v2805;

    // 0x180b175a3: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = 0x6d;
    *(uint8_t*)0x7fff001fee26 = 0x47;
    *(uint8_t*)0x7fff001fee25 = 0x7a;
    *(uint8_t*)0x7fff001fee24 = 0x50;
    *(uint8_t*)0x7fff001fee23 = 0x52;
    *(uint8_t*)0x7fff001fee22 = 0xd2;
    *(uint8_t*)0x7fff001fee21 = 0xf8;
    *(uint64_t*)0x7fff001fee20 = v2820;

    // 0x180b175b3: cmp rdx, rax
    *(bytes<0>*)<sym> = 0xcc52cf11b94deaa9;

    // 0x180b175b9: mov qword ptr [rbp - 0x1b8], rcx
    *(uint8_t*)0x7fff001fec7f = 0x0;
    *(uint8_t*)0x7fff001fec7e = 0x0;
    *(uint8_t*)0x7fff001fec7d = 0x0;
    *(uint8_t*)0x7fff001fec7c = 0x0;
    *(uint8_t*)0x7fff001fec7b = 0x0;
    *(uint8_t*)0x7fff001fec7a = 0x0;
    *(uint8_t*)0x7fff001fec79 = 0x0;
    *(uint64_t*)0x7fff001fec78 = v2850;

    // 0x180b175ca: cmp rdx, rax
    *(bytes<0>*)<sym> = 0xf99e034f0581f569;

    // 0x180b175cd: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x1;

    // 0x180b175dd: cmp rdx, rax
    *(bytes<0>*)<sym> = 0xe49f835fc8ac05d2;

    // 0x180b175e3: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v2894;

    // 0x180b175f3: cmp rdx, rax
    *(bytes<0>*)<sym> = 0xe49f835fc8ac05d1;

    // 0x180b175f9: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v2924;

    // 0x180b1760c: cmp rdx, rax
    *(bytes<0>*)<sym> = 0xcc52cf11b94deaaa;

    // 0x180b17612: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v2954;

    // 0x180b17620: cmp rdx, rax
    *(bytes<0>*)<sym> = 0xf99e034f0581f56a;

    // 0x180b1762b: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint64_t*)0x7fff001fee18 = v2979;

    // 0x180b1765e: cmp r8, 0x5c
    *(bytes<0>*)<sym> = 0x0;

    // 0x180b176dd: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180b176e4: mov byte ptr [rbp - 3], r14b
    *(uint8_t*)0x7fff001fee2d = 0x1;

    // 0x180b17717: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v3116;

    // 0x180b17728: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180b17732: mov qword ptr [rbp - 0x1b0], r9
    *(uint8_t*)0x7fff001fec87 = 0x0;
    *(uint8_t*)0x7fff001fec86 = 0x0;
    *(uint8_t*)0x7fff001fec85 = 0x0;
    *(uint8_t*)0x7fff001fec84 = 0x0;
    *(uint8_t*)0x7fff001fec83 = 0x0;
    *(uint8_t*)0x7fff001fec82 = 0x0;
    *(uint8_t*)0x7fff001fec81 = 0x0;
    *(uint64_t*)0x7fff001fec80 = v3290;

    // 0x180b17778: cmp r11, r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x180b17785: mov dword ptr [rbp - 0xa4], r9d
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x1;
    *(uint32_t*)0x7fff001fed8c = 0x1;

    // 0x180b177b0: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = 0x88;
    *(uint8_t*)0x7fff001fed4e = 0x65;
    *(uint8_t*)0x7fff001fed4d = 0x6b;
    *(uint8_t*)0x7fff001fed4c = 0x80;
    *(uint8_t*)0x7fff001fed4b = 0xb3;
    *(uint8_t*)0x7fff001fed4a = 0xfc;
    *(uint8_t*)0x7fff001fed49 = 0xbe;
    *(uint64_t*)0x7fff001fed48 = v3436;

    // 0x180b177bc: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t307;
    *(uint8_t*)0x7fff001fedf6 = t308;
    *(uint8_t*)0x7fff001fedf5 = t309;
    *(uint8_t*)0x7fff001fedf4 = t310;
    *(uint8_t*)0x7fff001fedf3 = t311;
    *(uint8_t*)0x7fff001fedf2 = t312;
    *(uint8_t*)0x7fff001fedf1 = t313;
    *(uint64_t*)0x7fff001fedf0 = v3449;

    // 0x180b177c5: mov qword ptr [rbp - 0x1c0], rcx
    *(uint8_t*)0x7fff001fec77 = 0x0;
    *(uint8_t*)0x7fff001fec76 = 0x0;
    *(uint8_t*)0x7fff001fec75 = 0x0;
    *(uint8_t*)0x7fff001fec74 = 0x1;
    *(uint8_t*)0x7fff001fec73 = 0x7f;
    *(uint8_t*)0x7fff001fec72 = 0xff;
    *(uint8_t*)0x7fff001fec71 = 0xb6;
    *(uint64_t*)0x7fff001fec70 = v3462;

    // 0x180b177d1: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = t314;
    *(uint8_t*)0x7fff001fedae = t315;
    *(uint8_t*)0x7fff001fedad = t316;
    *(uint8_t*)0x7fff001fedac = t317;
    *(uint8_t*)0x7fff001fedab = t318;
    *(uint8_t*)0x7fff001fedaa = t319;
    *(uint8_t*)0x7fff001feda9 = t320;
    *(uint64_t*)0x7fff001feda8 = v3475;

    // 0x180b177e0: mov qword ptr [rbp - 0x170], rcx
    *(uint8_t*)0x7fff001fecc7 = t321;
    *(uint8_t*)0x7fff001fecc6 = t322;
    *(uint8_t*)0x7fff001fecc5 = t323;
    *(uint8_t*)0x7fff001fecc4 = t324;
    *(uint8_t*)0x7fff001fecc3 = t325;
    *(uint8_t*)0x7fff001fecc2 = t326;
    *(uint8_t*)0x7fff001fecc1 = t327;
    *(uint64_t*)0x7fff001fecc0 = v3488;

    // 0x180b177ef: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = t328;
    *(uint8_t*)0x7fff001fed6e = t329;
    *(uint8_t*)0x7fff001fed6d = t330;
    *(uint8_t*)0x7fff001fed6c = t331;
    *(uint8_t*)0x7fff001fed6b = t332;
    *(uint8_t*)0x7fff001fed6a = t333;
    *(uint8_t*)0x7fff001fed69 = t334;
    *(uint64_t*)0x7fff001fed68 = v3501;

    // 0x180b177fe: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x7f;
    *(uint8_t*)0x7fff001fed54 = 0xff;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x1f;
    *(uint8_t*)0x7fff001fed51 = 0xf0;
    *(uint64_t*)0x7fff001fed50 = v3514;

    // 0x180b1780d: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = t335;
    *(uint8_t*)0x7fff001fed66 = t336;
    *(uint8_t*)0x7fff001fed65 = t337;
    *(uint8_t*)0x7fff001fed64 = t338;
    *(uint8_t*)0x7fff001fed63 = t339;
    *(uint8_t*)0x7fff001fed62 = t340;
    *(uint8_t*)0x7fff001fed61 = t341;
    *(uint64_t*)0x7fff001fed60 = v3527;

    // 0x180b1781c: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x60;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x4;
    *(uint64_t*)0x7fff001feda0 = v3540;

    // 0x180b1782b: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = t342;
    *(uint8_t*)0x7fff001fed5e = t343;
    *(uint8_t*)0x7fff001fed5d = t344;
    *(uint8_t*)0x7fff001fed5c = t345;
    *(uint8_t*)0x7fff001fed5b = t346;
    *(uint8_t*)0x7fff001fed5a = t347;
    *(uint8_t*)0x7fff001fed59 = t348;
    *(uint64_t*)0x7fff001fed58 = v3553;

    // 0x180b1783a: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = t349;
    *(uint8_t*)0x7fff001fed76 = t350;
    *(uint8_t*)0x7fff001fed75 = t351;
    *(uint8_t*)0x7fff001fed74 = t352;
    *(uint8_t*)0x7fff001fed73 = t353;
    *(uint8_t*)0x7fff001fed72 = t354;
    *(uint8_t*)0x7fff001fed71 = t355;
    *(uint64_t*)0x7fff001fed70 = v3566;

    // 0x180b17849: mov qword ptr [rbp - 0x188], rcx
    *(uint8_t*)0x7fff001fecaf = t356;
    *(uint8_t*)0x7fff001fecae = t357;
    *(uint8_t*)0x7fff001fecad = t358;
    *(uint8_t*)0x7fff001fecac = t359;
    *(uint8_t*)0x7fff001fecab = t360;
    *(uint8_t*)0x7fff001fecaa = t361;
    *(uint8_t*)0x7fff001feca9 = t362;
    *(uint64_t*)0x7fff001feca8 = v3579;

    // 0x180b17858: mov qword ptr [rbp - 0x198], rcx
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x0;
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x0;
    *(uint64_t*)0x7fff001fec98 = v3592;

    // 0x180b17867: mov qword ptr [rbp - 0x190], rcx
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint64_t*)0x7fff001feca0 = v3605;

    // 0x180b17876: mov qword ptr [rbp - 0x178], rcx
    *(uint8_t*)0x7fff001fecbf = 0x4b;
    *(uint8_t*)0x7fff001fecbe = 0xa7;
    *(uint8_t*)0x7fff001fecbd = 0x9d;
    *(uint8_t*)0x7fff001fecbc = 0xae;
    *(uint8_t*)0x7fff001fecbb = 0x69;
    *(uint8_t*)0x7fff001fecba = 0x4e;
    *(uint8_t*)0x7fff001fecb9 = 0x69;
    *(uint64_t*)0x7fff001fecb8 = v3618;

    // 0x180b17885: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v3633;

    // 0x180b178a6: mov qword ptr [rbp - 0x180], r10
    *(uint8_t*)0x7fff001fecb7 = 0xe8;
    *(uint8_t*)0x7fff001fecb6 = 0x62;
    *(uint8_t*)0x7fff001fecb5 = 0x1c;
    *(uint8_t*)0x7fff001fecb4 = 0xeb;
    *(uint8_t*)0x7fff001fecb3 = 0xcb;
    *(uint8_t*)0x7fff001fecb2 = 0x4e;
    *(uint8_t*)0x7fff001fecb1 = 0x2f;
    *(uint64_t*)0x7fff001fecb0 = v3661;

    // 0x180b178bc: mov qword ptr [rbp - 0x1a0], r8
    *(uint8_t*)0x7fff001fec97 = 0xca;
    *(uint8_t*)0x7fff001fec96 = 0xbd;
    *(uint8_t*)0x7fff001fec95 = 0xe9;
    *(uint8_t*)0x7fff001fec94 = 0xf4;
    *(uint8_t*)0x7fff001fec93 = 0x45;
    *(uint8_t*)0x7fff001fec92 = 0x3e;
    *(uint8_t*)0x7fff001fec91 = 0x10;
    *(uint64_t*)0x7fff001fec90 = v3688;

    // 0x180b178c7: mov qword ptr [rbp - 0x1a8], rsi
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x0;
    *(uint8_t*)0x7fff001fec8c = 0x0;
    *(uint8_t*)0x7fff001fec8b = 0x0;
    *(uint8_t*)0x7fff001fec8a = 0x0;
    *(uint8_t*)0x7fff001fec89 = 0x0;
    *(uint64_t*)0x7fff001fec88 = v3707;

    // 0x180b178f3: cmp rsi, r13
    *(bytes<0>*)<sym> = v3755;

    // 0x180b17930: cmp rsi, 0x40
    *(bytes<0>*)<sym> = 0x0;

    // 0x180b17967: cmp rsi, 0x30
    *(bytes<0>*)<sym> = 0x0;

    // 0x180b17998: cmp rsi, 0x20
    *(bytes<0>*)<sym> = 0x0;

    // 0x180b179d2: cmp rsi, r13
    *(bytes<0>*)<sym> = v4144;

    // 0x180b179e5: mov qword ptr [rbp - 0x58], rbx
    *(uint64_t*)0x7fff001fedd8 = v4197;

    // 0x180b17a0d: mov qword ptr [rbp - 0x20], r8
    *(uint64_t*)0x7fff001fee10 = v4263;

    // 0x180b17a14: mov qword ptr [rbp - 0x30], rsi
    *(uint64_t*)0x7fff001fee00 = v4225;

    // 0x180b17a21: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v3008;

    // 0x180b17ac7: mov qword ptr [rbp - 0x60], r8
    *(uint8_t*)0x7fff001fedd7 = t363;
    *(uint8_t*)0x7fff001fedd6 = t364;
    *(uint8_t*)0x7fff001fedd5 = t365;
    *(uint8_t*)0x7fff001fedd4 = t366;
    *(uint8_t*)0x7fff001fedd3 = t367;
    *(uint8_t*)0x7fff001fedd2 = t368;
    *(uint8_t*)0x7fff001fedd1 = t369;
    *(uint64_t*)0x7fff001fedd0 = v4504;

    // 0x180b17b02: add qword ptr [rbp - 0x20], r10
    *(uint64_t*)0x7fff001fee10 = v4263;

    // 0x180b17b15: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v4600;

    // 0x180b17b19: mov qword ptr [rbp - 0x168], r12
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x7f;
    *(uint8_t*)0x7fff001feccc = 0xff;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x1f;
    *(uint8_t*)0x7fff001fecc9 = 0xee;
    *(uint64_t*)0x7fff001fecc8 = v2673;

    // 0x180b17b63: cmp r8, rax
    *(bytes<0>*)<sym> = v4682;

    // 0x180b17bab: cmp rdi, r8
    *(bytes<0>*)<sym> = v4745;

    // 0x180b17bb8: movdqu xmmword ptr [r15 + rdx], xmm0
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint8_t*)0x7fff001fed38 = 0x0;
    *(uint8_t*)0x7fff001fed37 = 0xca;
    *(uint8_t*)0x7fff001fed36 = 0xbd;
    *(uint8_t*)0x7fff001fed35 = 0xe9;
    *(uint8_t*)0x7fff001fed34 = 0xf4;
    *(uint8_t*)0x7fff001fed33 = 0x45;
    *(uint8_t*)0x7fff001fed32 = 0x3e;
    *(uint8_t*)0x7fff001fed31 = 0x10;
    *(uint128_t*)0x7fff001fed30 = 0xcabde9f4453e10ea;

    // 0x180b17bc8: mov qword ptr [rbp - 0x160], rax
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v4874;

    // 0x180b17bfb: cmp rcx, rsi
    *(bytes<0>*)<sym> = v4931;

    // 0x180b17d6f: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x711af0c7a837876a;

    // 0x180b17d7f: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5383;

    // 0x180b17e1d: mov qword ptr [rbp - 0x150], rcx
    *(uint8_t*)0x7fff001fece7 = t370;
    *(uint8_t*)0x7fff001fece6 = t371;
    *(uint8_t*)0x7fff001fece5 = t372;
    *(uint8_t*)0x7fff001fece4 = t373;
    *(uint8_t*)0x7fff001fece3 = t374;
    *(uint8_t*)0x7fff001fece2 = t375;
    *(uint8_t*)0x7fff001fece1 = t376;
    *(uint64_t*)0x7fff001fece0 = v5558;

    // 0x180b17e3b: mov qword ptr [rbp - 0x148], r10
    *(uint8_t*)0x7fff001fecef = t377;
    *(uint8_t*)0x7fff001fecee = t378;
    *(uint8_t*)0x7fff001feced = t379;
    *(uint8_t*)0x7fff001fecec = t380;
    *(uint8_t*)0x7fff001feceb = t381;
    *(uint8_t*)0x7fff001fecea = t382;
    *(uint8_t*)0x7fff001fece9 = t383;
    *(uint64_t*)0x7fff001fece8 = v5598;

    // 0x180b17e50: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5624;

    // 0x180b17eaf: mov qword ptr [rbp - 0x140], r9
    *(uint8_t*)0x7fff001fecf7 = t384;
    *(uint8_t*)0x7fff001fecf6 = t385;
    *(uint8_t*)0x7fff001fecf5 = t386;
    *(uint8_t*)0x7fff001fecf4 = t387;
    *(uint8_t*)0x7fff001fecf3 = t388;
    *(uint8_t*)0x7fff001fecf2 = t389;
    *(uint8_t*)0x7fff001fecf1 = t390;
    *(uint64_t*)0x7fff001fecf0 = v5741;

    // 0x180b17ee7: mov qword ptr [rbp - 0x58], rbx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v5805;

    // 0x180b17f7d: mov dword ptr [rbp - 0x18], ecx
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint32_t*)0x7fff001fee18 = t391;

    // 0x180b17fb3: mov qword ptr [rcx + r14], rdx
    *(uint8_t*)0xffffffffffffffef = 0x0;
    *(uint8_t*)0xffffffffffffffee = 0x0;
    *(uint8_t*)0xffffffffffffffed = 0x0;
    *(uint8_t*)0xffffffffffffffec = 0x0;
    *(uint8_t*)0xffffffffffffffeb = 0x0;
    *(uint8_t*)0xffffffffffffffea = 0x0;
    *(uint8_t*)0xffffffffffffffe9 = 0x0;
    *(uint64_t*)0xffffffffffffffe8 = v4989;

    // 0x180b17fd3: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v6096;

    // 0x180b18064: mov qword ptr [rbp - 0x158], rdi
    *(uint8_t*)0x7fff001fecdf = 0xaf;
    *(uint8_t*)0x7fff001fecde = 0x5;
    *(uint8_t*)0x7fff001fecdd = 0xc7;
    *(uint8_t*)0x7fff001fecdc = 0x20;
    *(uint8_t*)0x7fff001fecdb = 0x79;
    *(uint8_t*)0x7fff001fecda = 0x77;
    *(uint8_t*)0x7fff001fecd9 = 0x7e;
    *(uint64_t*)0x7fff001fecd8 = v6266;

    // 0x180b18072: mov qword ptr [rbp - 0xb8], r8
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v6286;

    // 0x180b18090: mov qword ptr [rbp - 0x80], r15
    *(uint64_t*)0x7fff001fedb0 = v6207;

    // 0x180b1810f: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = t392;
    *(uint8_t*)0x7fff001fed0e = t393;
    *(uint8_t*)0x7fff001fed0d = t394;
    *(uint8_t*)0x7fff001fed0c = t395;
    *(uint8_t*)0x7fff001fed0b = t396;
    *(uint8_t*)0x7fff001fed0a = t397;
    *(uint8_t*)0x7fff001fed09 = t398;
    *(uint64_t*)0x7fff001fed08 = v6468;

    // 0x180b18149: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v6541;

    // 0x180b18166: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v6586;

    // 0x180b181a9: mov qword ptr [rbp - 0x120], rdx
    *(uint8_t*)0x7fff001fed17 = t399;
    *(uint8_t*)0x7fff001fed16 = t400;
    *(uint8_t*)0x7fff001fed15 = t401;
    *(uint8_t*)0x7fff001fed14 = t402;
    *(uint8_t*)0x7fff001fed13 = t403;
    *(uint8_t*)0x7fff001fed12 = t404;
    *(uint8_t*)0x7fff001fed11 = t405;
    *(uint64_t*)0x7fff001fed10 = v6659;

    // 0x180b181bb: mov r10d, ecx
    *(bytes<0>*)<sym> = t406;

    // 0x180b181be: mov dword ptr [rbp - 0xa0], ecx
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint8_t*)0x7fff001fed90 = t407;
    *(uint32_t*)0x7fff001fed90 = t406;

    // 0x180b18229: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v6818;

    // 0x180b18252: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0xcbc8e3d833bfc4b6;

    // 0x180b18259: mov byte ptr [rbp - 1], r12b
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x180b1829c: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x81f57bb43eb38550;

    // 0x180b182a6: mov qword ptr [rbp - 0x138], r10
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v6960;

    // 0x180b182ba: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v6887;

    // 0x180b182f8: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xd9695a0bf97e3c93;

    // 0x180b182fe: mov dword ptr [rbp - 0x9c], ebx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint32_t*)0x7fff001fed94 = 0x0;

    // 0x180b1836e: mov qword ptr [rbp - 0x108], rdx
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v7212;

    // 0x180b18378: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = 0xb4;
    *(uint8_t*)0x7fff001fedee = 0x6a;
    *(uint8_t*)0x7fff001feded = 0x18;
    *(uint8_t*)0x7fff001fedec = 0x93;
    *(uint8_t*)0x7fff001fedeb = 0xaf;
    *(uint8_t*)0x7fff001fedea = 0x11;
    *(uint8_t*)0x7fff001fede9 = 0xf0;
    *(uint64_t*)0x7fff001fede8 = v7236;

    // 0x180b18395: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v7269;

    // 0x180b183fa: mov qword ptr [rbp - 0x118], rsi
    *(uint8_t*)0x7fff001fed1f = 0xcd;
    *(uint8_t*)0x7fff001fed1e = 0x7a;
    *(uint8_t*)0x7fff001fed1d = 0x16;
    *(uint8_t*)0x7fff001fed1c = 0x45;
    *(uint8_t*)0x7fff001fed1b = 0x6d;
    *(uint8_t*)0x7fff001fed1a = 0x7e;
    *(uint8_t*)0x7fff001fed19 = 0x4e;
    *(uint64_t*)0x7fff001fed18 = v7364;

    // 0x180b18495: mov qword ptr [rbp - 0x110], r14
    *(uint8_t*)0x7fff001fed27 = t408;
    *(uint8_t*)0x7fff001fed26 = t409;
    *(uint8_t*)0x7fff001fed25 = t410;
    *(uint8_t*)0x7fff001fed24 = t411;
    *(uint8_t*)0x7fff001fed23 = t412;
    *(uint8_t*)0x7fff001fed22 = t413;
    *(uint8_t*)0x7fff001fed21 = t414;
    *(uint64_t*)0x7fff001fed20 = v7539;

    // 0x180b184cc: mov qword ptr [rbp - 0x80], rdi
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x6;
    *(uint64_t*)0x7fff001fedb0 = v7595;

    // 0x180b184d4: cmp r12, r11
    *(bytes<0>*)<sym> = 0x9ff922c04;

    // 0x180b1859a: and ecx, r12d
    *(bytes<0>*)<sym> = t415;

    // 0x180b185c9: cmp r11, rsi
    *(bytes<0>*)<sym> = t416;

    // 0x180b185cc: adc eax, r12d
    *(bytes<0>*)<sym> = t417;

    // 0x180b185d2: cmp r11, rdi
    *(bytes<0>*)<sym> = t418;

    // 0x180b185d5: sbb eax, ecx
    *(bytes<0>*)<sym> = t419;

    // 0x180b18639: movzx eax, sil
    *(bytes<0>*)<sym> = t420;
    *(bytes<0>*)<sym> = t421;

    // 0x180b1866c: mov qword ptr [rbp - 0x78], rsi
    *(uint8_t*)0x7fff001fedbf = t422;
    *(uint8_t*)0x7fff001fedbe = t423;
    *(uint8_t*)0x7fff001fedbd = t424;
    *(uint8_t*)0x7fff001fedbc = t425;
    *(uint8_t*)0x7fff001fedbb = t426;
    *(uint8_t*)0x7fff001fedba = t427;
    *(uint8_t*)0x7fff001fedb9 = t428;
    *(uint64_t*)0x7fff001fedb8 = v8153;

    // 0x180b18677: movzx ecx, cl
    *(bytes<0>*)<sym> = t429;
    *(bytes<0>*)<sym> = t430;

    // 0x180b1867a: and ecx, dword ptr [rbp - 0x18]
    *(bytes<0>*)<sym> = t431;

    // 0x180b186df: cmp r12, rax
    *(bytes<0>*)<sym> = 0xfffffffa006d19f4;

    // 0x180b1872f: mov qword ptr [r12], r15
    *(uint8_t*)0x7fff001fee47 = 0xb4;
    *(uint8_t*)0x7fff001fee46 = 0x6a;
    *(uint8_t*)0x7fff001fee45 = 0x18;
    *(uint8_t*)0x7fff001fee44 = 0x93;
    *(uint8_t*)0x7fff001fee43 = 0xaf;
    *(uint8_t*)0x7fff001fee42 = 0x11;
    *(uint8_t*)0x7fff001fee41 = 0xf0;
    *(uint64_t*)0x7fff001fee40 = v8379;

    // 0x180b18733: mov qword ptr [r12 + 0x78], r14
    *(uint8_t*)0x7fff001feebf = t432;
    *(uint8_t*)0x7fff001feebe = t433;
    *(uint8_t*)0x7fff001feebd = t434;
    *(uint8_t*)0x7fff001feebc = t435;
    *(uint8_t*)0x7fff001feebb = t436;
    *(uint8_t*)0x7fff001feeba = t437;
    *(uint8_t*)0x7fff001feeb9 = t438;
    *(uint64_t*)0x7fff001feeb8 = v7679;

    // 0x180b18738: mov qword ptr [r12 + 0x80], rdi
    *(uint8_t*)0x7fff001feec7 = t439;
    *(uint8_t*)0x7fff001feec6 = t440;
    *(uint8_t*)0x7fff001feec5 = t441;
    *(uint8_t*)0x7fff001feec4 = t442;
    *(uint8_t*)0x7fff001feec3 = t443;
    *(uint8_t*)0x7fff001feec2 = t444;
    *(uint8_t*)0x7fff001feec1 = t445;
    *(uint64_t*)0x7fff001feec0 = v8012;

    // 0x180b18744: mov qword ptr [r12 + 0xa0], rdi
    *(uint8_t*)0x7fff001feee7 = t446;
    *(uint8_t*)0x7fff001feee6 = t447;
    *(uint8_t*)0x7fff001feee5 = t448;
    *(uint8_t*)0x7fff001feee4 = t449;
    *(uint8_t*)0x7fff001feee3 = t450;
    *(uint8_t*)0x7fff001feee2 = t451;
    *(uint8_t*)0x7fff001feee1 = t452;
    *(uint64_t*)0x7fff001feee0 = v8414;

    // 0x180b1874c: mov qword ptr [r12 + 0xb8], rcx
    *(uint8_t*)0x7fff001feeff = t453;
    *(uint8_t*)0x7fff001feefe = t454;
    *(uint8_t*)0x7fff001feefd = t455;
    *(uint8_t*)0x7fff001feefc = t456;
    *(uint8_t*)0x7fff001feefb = t457;
    *(uint8_t*)0x7fff001feefa = t458;
    *(uint8_t*)0x7fff001feef9 = t459;
    *(uint64_t*)0x7fff001feef8 = v8249;

    // 0x180b18754: mov qword ptr [r12 + 0xf8], rax
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x60;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x4;
    *(uint64_t*)0x7fff001fef38 = v8341;

    // 0x180b18766: and eax, edx
    *(bytes<0>*)<sym> = t460;

    // 0x180b1877c: mov qword ptr [r12 + 0x120], rax
    *(uint8_t*)0x7fff001fef67 = t461;
    *(uint8_t*)0x7fff001fef66 = t462;
    *(uint8_t*)0x7fff001fef65 = t463;
    *(uint8_t*)0x7fff001fef64 = t464;
    *(uint8_t*)0x7fff001fef63 = t465;
    *(uint8_t*)0x7fff001fef62 = t466;
    *(uint8_t*)0x7fff001fef61 = t467;
    *(uint64_t*)0x7fff001fef60 = v8481;

    // 0x180b187bf: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x400;

    // 0x180b187e0: mov qword ptr [r12 + 0x138], rsi
    *(uint8_t*)0x7fff001fef7f = t468;
    *(uint8_t*)0x7fff001fef7e = t469;
    *(uint8_t*)0x7fff001fef7d = t470;
    *(uint8_t*)0x7fff001fef7c = t471;
    *(uint8_t*)0x7fff001fef7b = t472;
    *(uint8_t*)0x7fff001fef7a = t473;
    *(uint8_t*)0x7fff001fef79 = t474;
    *(uint64_t*)0x7fff001fef78 = v8597;

    // 0x180b1883a: mov qword ptr [r12 + 0x170], r11
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v8724;

    // 0x180b1886f: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x400;

    // 0x180b188be: mov qword ptr [r12 + 0x178], rdx
    *(uint8_t*)0x7fff001fefbf = t475;
    *(uint8_t*)0x7fff001fefbe = t476;
    *(uint8_t*)0x7fff001fefbd = t477;
    *(uint8_t*)0x7fff001fefbc = t478;
    *(uint8_t*)0x7fff001fefbb = t479;
    *(uint8_t*)0x7fff001fefba = t480;
    *(uint8_t*)0x7fff001fefb9 = t481;
    *(uint64_t*)0x7fff001fefb8 = v8840;

    // 0x180b188c6: mov eax, dword ptr [rbp - 0x18]
    *(bytes<0>*)<sym> = t391;

    // 0x180b188cc: movzx eax, al
    *(bytes<0>*)<sym> = t482;
    *(bytes<0>*)<sym> = t483;

    // 0x180b188d3: and r8d, eax
    *(bytes<0>*)<sym> = t484;

    // 0x180b18914: mov eax, dword ptr [rbp - 0xa0]
    *(bytes<0>*)<sym> = t406;

    // 0x180b18940: mov qword ptr [r12 + 0x180], rax
    *(uint8_t*)0x7fff001fefc7 = t485;
    *(uint8_t*)0x7fff001fefc6 = t486;
    *(uint8_t*)0x7fff001fefc5 = t487;
    *(uint8_t*)0x7fff001fefc4 = t488;
    *(uint8_t*)0x7fff001fefc3 = t489;
    *(uint8_t*)0x7fff001fefc2 = t490;
    *(uint8_t*)0x7fff001fefc1 = t491;
    *(uint64_t*)0x7fff001fefc0 = v9038;

    // 0x180b18948: mov qword ptr [r12 + 0x188], rdx
    *(uint8_t*)0x7fff001fefcf = t492;
    *(uint8_t*)0x7fff001fefce = t493;
    *(uint8_t*)0x7fff001fefcd = t494;
    *(uint8_t*)0x7fff001fefcc = t495;
    *(uint8_t*)0x7fff001fefcb = t496;
    *(uint8_t*)0x7fff001fefca = t497;
    *(uint8_t*)0x7fff001fefc9 = t498;
    *(uint64_t*)0x7fff001fefc8 = v9046;

    // 0x180b18968: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = 0xe7;
    *(uint8_t*)0x7fff001fefde = 0x1c;
    *(uint8_t*)0x7fff001fefdd = 0x85;
    *(uint8_t*)0x7fff001fefdc = 0xb;
    *(uint8_t*)0x7fff001fefdb = 0x67;
    *(uint8_t*)0x7fff001fefda = 0x69;
    *(uint8_t*)0x7fff001fefd9 = 0x58;
    *(uint64_t*)0x7fff001fefd8 = v9086;

    // 0x1803c69ea: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3c;
    *(uint8_t*)0x7fff001fee39 = 0x69;
    *(uint64_t*)0x7fff001fee38 = 0x1803c69ef;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    *(bytes<0>*)<sym> = t499;

    // 0x1803c69f7: call 0x180014386
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3c;
    *(uint8_t*)0x7fff001feff9 = 0x69;
    *(uint64_t*)0x7fff001feff8 = 0x1803c69fc;

    // 0x180014386: push rsi
    *(uint8_t*)0x7fff001feff7 = t500;
    *(uint8_t*)0x7fff001feff6 = t501;
    *(uint8_t*)0x7fff001feff5 = t502;
    *(uint8_t*)0x7fff001feff4 = t503;
    *(uint8_t*)0x7fff001feff3 = t504;
    *(uint8_t*)0x7fff001feff2 = t505;
    *(uint8_t*)0x7fff001feff1 = t506;
    *(uint64_t*)0x7fff001feff0 = v9364;

    // 0x180014387: push rdi
    *(uint8_t*)0x7fff001fefef = t507;
    *(uint8_t*)0x7fff001fefee = t508;
    *(uint8_t*)0x7fff001fefed = t509;
    *(uint8_t*)0x7fff001fefec = t510;
    *(uint8_t*)0x7fff001fefeb = t511;
    *(uint8_t*)0x7fff001fefea = t512;
    *(uint8_t*)0x7fff001fefe9 = t513;
    *(uint64_t*)0x7fff001fefe8 = v9322;

    // 0x180014388: push rbx
    *(uint8_t*)0x7fff001fefe7 = t514;
    *(uint8_t*)0x7fff001fefe6 = t515;
    *(uint8_t*)0x7fff001fefe5 = t516;
    *(uint8_t*)0x7fff001fefe4 = t517;
    *(uint8_t*)0x7fff001fefe3 = t518;
    *(uint8_t*)0x7fff001fefe2 = t519;
    *(uint8_t*)0x7fff001fefe1 = t520;
    *(uint64_t*)0x7fff001fefe0 = v9356;

    // 0x1800143f5: call rax
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x1;
    *(uint8_t*)0x7fff001fefbb = 0x80;
    *(uint8_t*)0x7fff001fefba = 0x1;
    *(uint8_t*)0x7fff001fefb9 = 0x43;
    *(uint64_t*)0x7fff001fefb8 = 0x1800143f7;

    // 0x3465c76186eb42a2: add byte ptr [rax], al
    *(uint8_t*)0x3465c76186eb42a2 = t521;
    *(uint8_t*)0x3465c76186eb42a2 = t521;

    // 0x3465c76186eb42a4: add byte ptr [rax], al
    *(uint8_t*)0x3465c76186eb42a2 = t522;
    *(uint8_t*)0x3465c76186eb42a2 = t522;

    // 0x3465c76186eb42a6: add byte ptr [rax], al
    *(uint8_t*)0x3465c76186eb42a2 = t523;
    *(uint8_t*)0x3465c76186eb42a2 = t523;

    // 0x3465c76186eb42a8: add byte ptr [rax], al
    *(uint8_t*)0x3465c76186eb42a2 = t524;
    *(uint8_t*)0x3465c76186eb42a2 = t524;

    // 0x3465c76186eb42aa: add byte ptr [rax], al
    *(uint8_t*)0x3465c76186eb42a2 = t525;
    *(uint8_t*)0x3465c76186eb42a2 = t525;

    // 0x3465c76186eb42ac: add byte ptr [rax], al
    *(uint8_t*)0x3465c76186eb42a2 = t526;
    *(uint8_t*)0x3465c76186eb42a2 = t526;

    // 0x3465c76186eb42ae: add byte ptr [rax], al
    *(uint8_t*)0x3465c76186eb42a2 = t527;
    *(uint8_t*)0x3465c76186eb42a2 = t527;

    // 0x3465c76186eb42b0: add byte ptr [rax], al
    *(uint8_t*)0x3465c76186eb42a2 = t528;
    *(uint8_t*)0x3465c76186eb42a2 = t528;

    // 0x3465c76186eb42b2: add byte ptr [rax], al
    *(uint8_t*)0x3465c76186eb42a2 = t529;
    *(uint8_t*)0x3465c76186eb42a2 = t529;

    // 0x3465c76186eb42b4: add byte ptr [rax], al
    *(uint8_t*)0x3465c76186eb42a2 = t530;
    *(uint8_t*)0x3465c76186eb42a2 = t530;

    // 0x3465c76186eb42b6: add byte ptr [rax], al
    *(uint8_t*)0x3465c76186eb42a2 = t531;
    *(uint8_t*)0x3465c76186eb42a2 = t531;

    // 0x3465c76186eb42b8: add byte ptr [rax], al
    *(uint8_t*)0x3465c76186eb42a2 = t532;
    *(uint8_t*)0x3465c76186eb42a2 = t532;

    // 0x3465c76186eb42ba: add byte ptr [rax], al
    *(uint8_t*)0x3465c76186eb42a2 = t533;
    *(uint8_t*)0x3465c76186eb42a2 = t533;

    // 0x3465c76186eb42bc: add byte ptr [rax], al
    *(uint8_t*)0x3465c76186eb42a2 = t534;
    *(uint8_t*)0x3465c76186eb42a2 = t534;

    // 0x3465c76186eb42be: add byte ptr [rax], al
    *(uint8_t*)0x3465c76186eb42a2 = t535;
    *(uint8_t*)0x3465c76186eb42a2 = t535;

    // 0x3465c76186eb42c0: add byte ptr [rax], al
    *(uint8_t*)0x3465c76186eb42a2 = t536;
    *(uint8_t*)0x3465c76186eb42a2 = t536;

    // 0x3465c76186eb42c2: add byte ptr [rax], al
    *(uint8_t*)0x3465c76186eb42a2 = t537;
    *(uint8_t*)0x3465c76186eb42a2 = t537;

    // 0x3465c76186eb42c4: add byte ptr [rax], al
    *(uint8_t*)0x3465c76186eb42a2 = t538;
    *(uint8_t*)0x3465c76186eb42a2 = t538;

    // 0x3465c76186eb42c6: add byte ptr [rax], al
    *(uint8_t*)0x3465c76186eb42a2 = t539;
    *(uint8_t*)0x3465c76186eb42a2 = t539;

    // 0x3465c76186eb42c8: add byte ptr [rax], al
    *(uint8_t*)0x3465c76186eb42a2 = t540;
    *(uint8_t*)0x3465c76186eb42a2 = t540;

    // 0x3465c76186eb42ca: add byte ptr [rax], al
    *(uint8_t*)0x3465c76186eb42a2 = t541;
    *(uint8_t*)0x3465c76186eb42a2 = t541;

    // 0x3465c76186eb42cc: add byte ptr [rax], al
    *(uint8_t*)0x3465c76186eb42a2 = t542;
    *(uint8_t*)0x3465c76186eb42a2 = t542;

    // 0x3465c76186eb42ce: add byte ptr [rax], al
    *(uint8_t*)0x3465c76186eb42a2 = t543;
    *(uint8_t*)0x3465c76186eb42a2 = t543;

    // 0x3465c76186eb42d0: add byte ptr [rax], al
    *(uint8_t*)0x3465c76186eb42a2 = t544;
    *(uint8_t*)0x3465c76186eb42a2 = t544;

    // 0x3465c76186eb42d2: add byte ptr [rax], al
    *(uint8_t*)0x3465c76186eb42a2 = t545;
    *(uint8_t*)0x3465c76186eb42a2 = t545;

    // 0x3465c76186eb42d4: add byte ptr [rax], al
    *(uint8_t*)0x3465c76186eb42a2 = t546;
    *(uint8_t*)0x3465c76186eb42a2 = t546;

    // 0x3465c76186eb42d6: add byte ptr [rax], al
    *(uint8_t*)0x3465c76186eb42a2 = t547;
    *(uint8_t*)0x3465c76186eb42a2 = t547;

    // 0x3465c76186eb42d8: add byte ptr [rax], al
    *(uint8_t*)0x3465c76186eb42a2 = t548;
    *(uint8_t*)0x3465c76186eb42a2 = t548;

    // 0x3465c76186eb42da: add byte ptr [rax], al
    *(uint8_t*)0x3465c76186eb42a2 = t549;
    *(uint8_t*)0x3465c76186eb42a2 = t549;

    // 0x3465c76186eb42dc: add byte ptr [rax], al
    *(uint8_t*)0x3465c76186eb42a2 = t550;
    *(uint8_t*)0x3465c76186eb42a2 = t550;

    // 0x3465c76186eb42de: add byte ptr [rax], al
    *(uint8_t*)0x3465c76186eb42a2 = t551;
    *(uint8_t*)0x3465c76186eb42a2 = t551;

    // 0x3465c76186eb42e0: add byte ptr [rax], al
    *(uint8_t*)0x3465c76186eb42a2 = t552;
    *(uint8_t*)0x3465c76186eb42a2 = t552;

    // 0x3465c76186eb42e2: add byte ptr [rax], al
    *(uint8_t*)0x3465c76186eb42a2 = t553;
    *(uint8_t*)0x3465c76186eb42a2 = t553;

    // 0x3465c76186eb42e4: add byte ptr [rax], al
    *(uint8_t*)0x3465c76186eb42a2 = t554;
    *(uint8_t*)0x3465c76186eb42a2 = t554;

    // 0x3465c76186eb42e6: add byte ptr [rax], al
    *(uint8_t*)0x3465c76186eb42a2 = t555;
    *(uint8_t*)0x3465c76186eb42a2 = t555;

    // 0x3465c76186eb42e8: add byte ptr [rax], al
    *(uint8_t*)0x3465c76186eb42a2 = t556;
    *(uint8_t*)0x3465c76186eb42a2 = t556;

    // 0x3465c76186eb42ea: add byte ptr [rax], al
    *(uint8_t*)0x3465c76186eb42a2 = t557;
    *(uint8_t*)0x3465c76186eb42a2 = t557;

    // 0x3465c76186eb42ec: add byte ptr [rax], al
    *(uint8_t*)0x3465c76186eb42a2 = t558;
    *(uint8_t*)0x3465c76186eb42a2 = t558;

    // 0x3465c76186eb42ee: add byte ptr [rax], al
    *(uint8_t*)0x3465c76186eb42a2 = t559;
    *(uint8_t*)0x3465c76186eb42a2 = t559;

    // 0x3465c76186eb42f0: add byte ptr [rax], al
    *(uint8_t*)0x3465c76186eb42a2 = t560;
    *(uint8_t*)0x3465c76186eb42a2 = t560;

    // 0x3465c76186eb42f2: add byte ptr [rax], al
    *(uint8_t*)0x3465c76186eb42a2 = t561;
    *(uint8_t*)0x3465c76186eb42a2 = t561;

    // 0x3465c76186eb42f4: add byte ptr [rax], al
    *(uint8_t*)0x3465c76186eb42a2 = t562;
    *(uint8_t*)0x3465c76186eb42a2 = t562;

    // 0x3465c76186eb42f6: add byte ptr [rax], al
    *(uint8_t*)0x3465c76186eb42a2 = t563;
    *(uint8_t*)0x3465c76186eb42a2 = t563;
```
