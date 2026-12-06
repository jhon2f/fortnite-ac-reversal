# Devirtualized pseudocode — chain bdll_1803c9729

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803c9729` |
| seed | `0xfb389ecd8cb55888` |
| insns_emulated | `3747` |
| expected_insns | `1091` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1444` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1018 |
| raw mem_writes | 6482 |
| stmts after lifting | 2394 |
| constant-only writes before fold | 1344 |
| constant-only writes after fold  | 1344 |
| byte-stores coalesced | 123 |
| stmts killed by DCE | 719 |
| CSE duplicate RHS avoided | 55 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.47 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x1446
```

## CSE common sub-expressions

```
    t1 = (v2792 - v2834)
    t2 = (v3212 + v3193)
    t3 = (v3267 + v3248)
    t4 = zext<?>(v3370)
    t5 = zext<?>(v3375)
    t6 = (v3383 >> 0x1d)
    t7 = concat(0x0, ((v3414 == 1) ? 0x1 : 0x0))
    t8 = zext<?>(v3422)
    t9 = (v3431 << 0x1d)
   t10 = (v3376 | v3433)
   t11 = (v3447 >> 0x3a)
   t12 = concat(extract<63:8>(v3423), ((v3461 == 1) ? 0x1 : 0x0))
   t13 = concat(0x0, (((v3414 == 1) ? 0x1 : 0x0) & ((v3461 == 1) ? 0x1 : 0x0)))
   t14 = concat(0x0, ((((v3414 == 1) ? 0x1 : 0x0) & ((v3461 == 1) ? 0x1 : 0x0)) + extract<7:0>(v3449)))
   t15 = zext<?>(v3481)
   t16 = (v3482 << 0x3a)
   t17 = (v3440 & v3491)
   t18 = (v3493 | v3484)
   t19 = (v3729 - v2834)
   t20 = (v3975 - v3544)
   t21 = (v3985 + v3731)
   t22 = (v4016 - v2834)
   t23 = (v4018 - v4012)
   t24 = (v4012 + v2834)
   t25 = (v5615 - v5617)
   t26 = (v5662 + v5617)
   t27 = concat(extract<63:8>(v5668), 0x0)
   t28 = (v5752 + v5750)
   t29 = (v5754 - v5733)
   t30 = (v5733 + v3173)
   t31 = (v5778 + v5770)
   t32 = (v5780 + v5788)
   t33 = (v5822 - v5820)
   t34 = zext<?>(v5857)
   t35 = (v5903 + v5820)
   t36 = (v5945 - v5938)
   t37 = (v5959 + v5961)
   t38 = (v5963 - v5938)
   t39 = (v5965 - v5955)
   t40 = (v5955 + v5985)
   t41 = (v5993 + v5981)
   t42 = (v6020 + v5750)
   t43 = (v6022 - v5938)
   t44 = (v6063 + v5985)
   t45 = -(v6092)
   t46 = (v6102 + v6092)
   t47 = (v6136 * v5961)
   t48 = (v6163 * v6165)
   t49 = (v6167 + v6155)
   t50 = (v6165 + v6155)
   t51 = (v6155 + v5961)
   t52 = (v6187 - v6129)
   t53 = (v6197 + v6205)
   t54 = (v6221 - v6129)
   t55 = (v6229 + v6205)
   t56 = (v6245 - v6261)
   t57 = (v6253 + v6261)
   t58 = (v6281 + v6273)
   t59 = (v6283 + v6291)
   t60 = (v6325 - v6316)
   t61 = (v6327 + v6335)
   t62 = (v6362 * v6323)
   t63 = (v6368 - v6316)
   t64 = (v6376 + v6335)
   t65 = (v6392 - v6410)
   t66 = (v6400 + v6410)
   t67 = (v6430 + v6422)
   t68 = (v6432 + v6451)
   t69 = (v6486 - v6502)
   t70 = (v6494 + v6502)
   t71 = (v6522 + v6514)
   t72 = (v6524 + v6532)
   t73 = (v7138 & v7136)
   t74 = (v7173 >> 0x23)
   t75 = zext<?>(v7274)
   t76 = zext<?>(v7281)
   t77 = zext<?>(v7284)
   t78 = zext<?>(v7294)
   t79 = zext<?>(v7305)
   t80 = zext<?>(v7325)
   t81 = zext<?>(v7333)
   t82 = zext<?>(v7341)
   t83 = (v7272 >> 0x1b)
   t84 = (v7358 >> 0x1b)
   t85 = concat(0x0, (((~(v7396) & ~(v7400)) == 1) ? 0x1 : 0x0))
   t86 = concat(0x0, (((~(v7413) & ~(v7417)) == 1) ? 0x1 : 0x0))
   t87 = zext<?>(v7428)
   t88 = (v7445 >> 0x1a)
   t89 = zext<?>(v7454)
   t90 = zext<?>(v7462)
   t91 = zext<?>(v7465)
   t92 = zext<?>(v7473)
   t93 = zext<?>(v7482)
   t94 = zext<?>(v7489)
   t95 = zext<?>(v7497)
   t96 = concat(0x0, (((~(v7516) & ~(v7520)) == 1) ? 0x1 : 0x0))
   t97 = zext<?>(v7531)
   t98 = zext<?>(v7540)
   t99 = zext<?>(v7549)
  t100 = (v7541 << 0x1b)
  t101 = (v7342 | v7559)
  t102 = (v7596 >> 0x36)
  t103 = (v7616 >> 0x36)
  t104 = concat(0x0, (((~(v7634) & ~(v7638)) == 1) ? 0x1 : 0x0))
  t105 = concat(0x0, ((v7654 == 1) ? 0x1 : 0x0))
  t106 = zext<?>(v7658)
  t107 = zext<?>(v7666)
  t108 = concat(0x0, ((v7686 == 1) ? 0x1 : 0x0))
  t109 = zext<?>(v7690)
  t110 = concat(0x0, (((~(v7707) & ~(v7711)) == 1) ? 0x1 : 0x0))
  t111 = zext<?>(v7715)
  t112 = zext<?>(v7723)
  t113 = zext<?>(v7732)
  t114 = (v7743 >> 0x35)
  t115 = zext<?>(v7752)
  t116 = zext<?>(v7760)
  t117 = zext<?>(v7763)
  t118 = concat(0x0, (((~(v7780) & ~(v7784)) == 1) ? 0x1 : 0x0))
  t119 = concat(0x0, ((v7932 == 1) ? 0x1 : 0x0))
  t120 = zext<?>(v7936)
  t121 = zext<?>(v7944)
  t122 = zext<?>(v7952)
  t123 = zext<?>(v7961)
  t124 = zext<?>(v7970)
  t125 = zext<?>(v7979)
  t126 = (v7566 & v7988)
  t127 = (v7980 << 0x36)
  t128 = (v7990 | v7997)
  t129 = (v8004 - v8011)
  t130 = (v8013 - v8021)
  t131 = (v8064 * v7741)
  t132 = (v8066 - v8072)
  t133 = (v8068 - v8072)
  t134 = (v8096 + v8122)
  t135 = (v8112 - v8122)
  t136 = (v8142 + v8126)
  t137 = extract<63:56>(v2059)
  t138 = extract<55:48>(v2059)
  t139 = extract<47:40>(v2059)
  t140 = extract<39:32>(v2059)
  t141 = extract<31:24>(v2059)
  t142 = extract<23:16>(v2059)
  t143 = extract<15:8>(v2059)
  t144 = extract<63:56>(v2050)
  t145 = extract<55:48>(v2050)
  t146 = extract<47:40>(v2050)
  t147 = extract<39:32>(v2050)
  t148 = extract<31:24>(v2050)
  t149 = extract<23:16>(v2050)
  t150 = extract<15:8>(v2050)
  t151 = extract<63:56>(v2056)
  t152 = extract<55:48>(v2056)
  t153 = extract<47:40>(v2056)
  t154 = extract<39:32>(v2056)
  t155 = extract<31:24>(v2056)
  t156 = extract<23:16>(v2056)
  t157 = extract<15:8>(v2056)
  t158 = extract<63:56>(v2048)
  t159 = extract<55:48>(v2048)
  t160 = extract<47:40>(v2048)
  t161 = extract<39:32>(v2048)
  t162 = extract<31:24>(v2048)
  t163 = extract<23:16>(v2048)
  t164 = extract<15:8>(v2048)
  t165 = extract<63:56>(v2049)
  t166 = extract<55:48>(v2049)
  t167 = extract<47:40>(v2049)
  t168 = extract<39:32>(v2049)
  t169 = extract<31:24>(v2049)
  t170 = extract<23:16>(v2049)
  t171 = extract<15:8>(v2049)
  t172 = extract<63:56>(v2055)
  t173 = extract<55:48>(v2055)
  t174 = extract<47:40>(v2055)
  t175 = extract<39:32>(v2055)
  t176 = extract<31:24>(v2055)
  t177 = extract<23:16>(v2055)
  t178 = extract<15:8>(v2055)
  t179 = extract<63:56>(v2054)
  t180 = extract<55:48>(v2054)
  t181 = extract<47:40>(v2054)
  t182 = extract<39:32>(v2054)
  t183 = extract<31:24>(v2054)
  t184 = extract<23:16>(v2054)
  t185 = extract<15:8>(v2054)
  t186 = extract<63:56>(v2051)
  t187 = extract<55:48>(v2051)
  t188 = extract<47:40>(v2051)
  t189 = extract<39:32>(v2051)
  t190 = extract<31:24>(v2051)
  t191 = extract<23:16>(v2051)
  t192 = extract<15:8>(v2051)
  t193 = extract<63:56>(v2247)
  t194 = extract<55:48>(v2247)
  t195 = extract<47:40>(v2247)
  t196 = extract<39:32>(v2247)
  t197 = extract<31:24>(v2247)
  t198 = extract<23:16>(v2247)
  t199 = extract<15:8>(v2247)
  t200 = extract<63:56>(v2058)
  t201 = extract<55:48>(v2058)
  t202 = extract<47:40>(v2058)
  t203 = extract<39:32>(v2058)
  t204 = extract<31:24>(v2058)
  t205 = extract<23:16>(v2058)
  t206 = extract<15:8>(v2058)
  t207 = extract<63:56>(v2053)
  t208 = extract<55:48>(v2053)
  t209 = extract<47:40>(v2053)
  t210 = extract<39:32>(v2053)
  t211 = extract<31:24>(v2053)
  t212 = extract<23:16>(v2053)
  t213 = extract<15:8>(v2053)
  t214 = extract<63:56>(v2057)
  t215 = extract<55:48>(v2057)
  t216 = extract<47:40>(v2057)
  t217 = extract<39:32>(v2057)
  t218 = extract<31:24>(v2057)
  t219 = extract<23:16>(v2057)
  t220 = extract<15:8>(v2057)
  t221 = extract<63:56>(v2792)
  t222 = extract<55:48>(v2792)
  t223 = extract<47:40>(v2792)
  t224 = extract<39:32>(v2792)
  t225 = extract<31:24>(v2792)
  t226 = extract<23:16>(v2792)
  t227 = extract<15:8>(v2792)
  t228 = extract<63:56>(v2844)
  t229 = extract<55:48>(v2844)
  t230 = extract<47:40>(v2844)
  t231 = extract<39:32>(v2844)
  t232 = extract<31:24>(v2844)
  t233 = extract<23:16>(v2844)
  t234 = extract<15:8>(v2844)
  t235 = extract<63:56>(v3214)
  t236 = extract<55:48>(v3214)
  t237 = extract<47:40>(v3214)
  t238 = extract<39:32>(v3214)
  t239 = extract<31:24>(v3214)
  t240 = extract<23:16>(v3214)
  t241 = extract<15:8>(v3214)
  t242 = extract<63:56>(v3269)
  t243 = extract<55:48>(v3269)
  t244 = extract<47:40>(v3269)
  t245 = extract<39:32>(v3269)
  t246 = extract<31:24>(v3269)
  t247 = extract<23:16>(v3269)
  t248 = extract<15:8>(v3269)
  t249 = extract<31:0>((0x8 + v3368))
  t250 = (v3370 & 0x1fffffff)
  t251 = extract<63:56>(v3368)
  t252 = extract<55:48>(v3368)
  t253 = extract<47:40>(v3368)
  t254 = extract<39:32>(v3368)
  t255 = extract<31:24>(v3368)
  t256 = extract<23:16>(v3368)
  t257 = extract<15:8>(v3368)
  t258 = (v3375 - 0x8)
  t259 = (extract<31:0>(v3398) + extract<31:0>(v3420))
  t260 = (v3422 & 0x1fffffff)
  t261 = ((((v3414 == 1) ? 0x1 : 0x0) & ((v3461 == 1) ? 0x1 : 0x0)) + extract<7:0>(v3449))
  t262 = zext<?>(v3480)
  t263 = extract<63:56>(v3819)
  t264 = extract<55:48>(v3819)
  t265 = extract<47:40>(v3819)
  t266 = extract<39:32>(v3819)
  t267 = extract<31:24>(v3819)
  t268 = extract<23:16>(v3819)
  t269 = extract<15:8>(v3819)
  t270 = extract<63:56>(v3832)
  t271 = extract<55:48>(v3832)
  t272 = extract<47:40>(v3832)
  t273 = extract<39:32>(v3832)
  t274 = extract<31:24>(v3832)
  t275 = extract<23:16>(v3832)
  t276 = extract<15:8>(v3832)
  t277 = extract<63:56>(v3845)
  t278 = extract<55:48>(v3845)
  t279 = extract<47:40>(v3845)
  t280 = extract<39:32>(v3845)
  t281 = extract<31:24>(v3845)
  t282 = extract<23:16>(v3845)
  t283 = extract<15:8>(v3845)
  t284 = extract<63:56>(v3858)
  t285 = extract<55:48>(v3858)
  t286 = extract<47:40>(v3858)
  t287 = extract<39:32>(v3858)
  t288 = extract<31:24>(v3858)
  t289 = extract<23:16>(v3858)
  t290 = extract<15:8>(v3858)
  t291 = extract<63:56>(v3871)
  t292 = extract<55:48>(v3871)
  t293 = extract<47:40>(v3871)
  t294 = extract<39:32>(v3871)
  t295 = extract<31:24>(v3871)
  t296 = extract<23:16>(v3871)
  t297 = extract<15:8>(v3871)
  t298 = extract<63:56>(v3884)
  t299 = extract<55:48>(v3884)
  t300 = extract<47:40>(v3884)
  t301 = extract<39:32>(v3884)
  t302 = extract<31:24>(v3884)
  t303 = extract<23:16>(v3884)
  t304 = extract<15:8>(v3884)
  t305 = extract<63:56>(v3897)
  t306 = extract<55:48>(v3897)
  t307 = extract<47:40>(v3897)
  t308 = extract<39:32>(v3897)
  t309 = extract<31:24>(v3897)
  t310 = extract<23:16>(v3897)
  t311 = extract<15:8>(v3897)
  t312 = extract<63:56>(v5668)
  t313 = extract<55:48>(v5668)
  t314 = extract<47:40>(v5668)
  t315 = extract<39:32>(v5668)
  t316 = extract<31:24>(v5668)
  t317 = extract<23:16>(v5668)
  t318 = extract<15:8>(v5668)
  t319 = extract<63:56>(v5792)
  t320 = extract<55:48>(v5792)
  t321 = extract<47:40>(v5792)
  t322 = extract<39:32>(v5792)
  t323 = extract<31:24>(v5792)
  t324 = extract<23:16>(v5792)
  t325 = extract<15:8>(v5792)
  t326 = extract<31:0>(v5693)
  t327 = extract<63:56>(v5907)
  t328 = extract<55:48>(v5907)
  t329 = extract<47:40>(v5907)
  t330 = extract<39:32>(v5907)
  t331 = extract<31:24>(v5907)
  t332 = extract<23:16>(v5907)
  t333 = extract<15:8>(v5907)
  t334 = extract<63:56>(v6001)
  t335 = extract<55:48>(v6001)
  t336 = extract<47:40>(v6001)
  t337 = extract<39:32>(v6001)
  t338 = extract<31:24>(v6001)
  t339 = extract<23:16>(v6001)
  t340 = extract<15:8>(v6001)
  t341 = extract<63:56>(v6067)
  t342 = extract<55:48>(v6067)
  t343 = extract<47:40>(v6067)
  t344 = extract<39:32>(v6067)
  t345 = extract<31:24>(v6067)
  t346 = extract<23:16>(v6067)
  t347 = extract<15:8>(v6067)
  t348 = extract<63:56>(v6106)
  t349 = extract<55:48>(v6106)
  t350 = extract<47:40>(v6106)
  t351 = extract<39:32>(v6106)
  t352 = extract<31:24>(v6106)
  t353 = extract<23:16>(v6106)
  t354 = extract<15:8>(v6106)
  t355 = extract<63:56>(v6295)
  t356 = extract<55:48>(v6295)
  t357 = extract<47:40>(v6295)
  t358 = extract<39:32>(v6295)
  t359 = extract<31:24>(v6295)
  t360 = extract<23:16>(v6295)
  t361 = extract<15:8>(v6295)
  t362 = extract<63:56>(v6455)
  t363 = extract<55:48>(v6455)
  t364 = extract<47:40>(v6455)
  t365 = extract<39:32>(v6455)
  t366 = extract<31:24>(v6455)
  t367 = extract<23:16>(v6455)
  t368 = extract<15:8>(v6455)
  t369 = extract<63:56>(v6536)
  t370 = extract<55:48>(v6536)
  t371 = extract<47:40>(v6536)
  t372 = extract<39:32>(v6536)
  t373 = extract<31:24>(v6536)
  t374 = extract<23:16>(v6536)
  t375 = extract<15:8>(v6536)
  t376 = extract<31:0>(v7272)
  t377 = extract<31:0>((v7275 + v7279))
  t378 = (v7274 & extract<31:0>(v7279))
  t379 = (v7284 + v7284)
  t380 = (v7281 - v7294)
  t381 = (v7274 & 0x7ffffff)
  t382 = (v7281 & 0x7ffffff)
  t383 = (v7305 & 0x7ffffff)
  t384 = -(v7325)
  t385 = (v7325 - v7333)
  t386 = extract<31:0>(v7419)
  t387 = (extract<31:0>(v7351) + extract<31:0>(v7402))
  t388 = (v7325 >> 0x1a)
  t389 = extract<31:0>((v7455 + (v7437 * 0x2)))
  t390 = (v7462 & extract<31:0>(v7447))
  t391 = (extract<31:0>(v7362) + extract<31:0>(v7419))
  t392 = extract<31:0>((v7474 + v7437))
  t393 = (v7482 & 0x7ffffff)
  t394 = (v7428 & 0x7ffffff)
  t395 = (v7341 - v7333)
  t396 = extract<31:0>(v7522)
  t397 = (v7465 + extract<31:0>(v7522))
  t398 = (v7482 - v7531)
  t399 = (0x7ffffff & v7540)
  t400 = extract<63:56>(v7598)
  t401 = extract<55:48>(v7598)
  t402 = extract<47:40>(v7598)
  t403 = extract<39:32>(v7598)
  t404 = extract<31:24>(v7598)
  t405 = extract<23:16>(v7598)
  t406 = extract<15:8>(v7598)
  t407 = -(v7497)
  t408 = (extract<31:0>(v7656) & extract<31:0>(v7402))
  t409 = (v7658 | extract<31:0>(v7640))
  t410 = (v7473 & 0x7ffffff)
  t411 = (extract<31:0>(v7688) & extract<31:0>(v7419))
  t412 = (v7497 - v7489)
  t413 = (extract<31:0>(v7713) | v7690)
  t414 = extract<31:0>(v7618)
  t415 = (v7723 + v7666)
  t416 = (v7497 >> 0x1a)
  t417 = extract<31:0>((v7753 + (v7733 * 0x2)))
  t418 = (v7760 & extract<31:0>(v7745))
  t419 = (v7549 - v7489)
  t420 = extract<63:56>(v7801)
  t421 = extract<55:48>(v7801)
  t422 = extract<47:40>(v7801)
  t423 = extract<39:32>(v7801)
  t424 = extract<31:24>(v7801)
  t425 = extract<23:16>(v7801)
  t426 = extract<15:8>(v7801)
  t427 = extract<63:56>(v7814)
  t428 = extract<55:48>(v7814)
  t429 = extract<47:40>(v7814)
  t430 = extract<39:32>(v7814)
  t431 = extract<31:24>(v7814)
  t432 = extract<23:16>(v7814)
  t433 = extract<15:8>(v7814)
  t434 = extract<63:56>(v7827)
  t435 = extract<55:48>(v7827)
  t436 = extract<47:40>(v7827)
  t437 = extract<39:32>(v7827)
  t438 = extract<31:24>(v7827)
  t439 = extract<23:16>(v7827)
  t440 = extract<15:8>(v7827)
  t441 = extract<63:56>(v7840)
  t442 = extract<55:48>(v7840)
  t443 = extract<47:40>(v7840)
  t444 = extract<39:32>(v7840)
  t445 = extract<31:24>(v7840)
  t446 = extract<23:16>(v7840)
  t447 = extract<15:8>(v7840)
  t448 = extract<63:56>(v7853)
  t449 = extract<55:48>(v7853)
  t450 = extract<47:40>(v7853)
  t451 = extract<39:32>(v7853)
  t452 = extract<31:24>(v7853)
  t453 = extract<23:16>(v7853)
  t454 = extract<15:8>(v7853)
  t455 = extract<63:56>(v7866)
  t456 = extract<55:48>(v7866)
  t457 = extract<47:40>(v7866)
  t458 = extract<39:32>(v7866)
  t459 = extract<31:24>(v7866)
  t460 = extract<23:16>(v7866)
  t461 = extract<15:8>(v7866)
  t462 = extract<63:56>(v7879)
  t463 = extract<55:48>(v7879)
  t464 = extract<47:40>(v7879)
  t465 = extract<39:32>(v7879)
  t466 = extract<31:24>(v7879)
  t467 = extract<23:16>(v7879)
  t468 = extract<15:8>(v7879)
  t469 = extract<63:56>(v7892)
  t470 = extract<55:48>(v7892)
  t471 = extract<47:40>(v7892)
  t472 = extract<39:32>(v7892)
  t473 = extract<31:24>(v7892)
  t474 = extract<23:16>(v7892)
  t475 = extract<15:8>(v7892)
  t476 = extract<63:56>(v7907)
  t477 = extract<55:48>(v7907)
  t478 = extract<47:40>(v7907)
  t479 = extract<39:32>(v7907)
  t480 = extract<31:24>(v7907)
  t481 = extract<23:16>(v7907)
  t482 = extract<15:8>(v7907)
  t483 = (v7531 & 0x7ffffff)
  t484 = (extract<31:0>(v7934) & extract<31:0>(v7522))
  t485 = (v7936 | extract<31:0>(v7905))
  t486 = (v7944 + v7763)
  t487 = (v7732 + extract<31:0>(v7598))
  t488 = (v7961 + v7715)
  t489 = (v7970 - v7952)
  t490 = extract<63:56>(v8045)
  t491 = extract<55:48>(v8045)
  t492 = extract<47:40>(v8045)
  t493 = extract<39:32>(v8045)
  t494 = extract<31:24>(v8045)
  t495 = extract<23:16>(v8045)
  t496 = extract<15:8>(v8045)
  t497 = extract<63:56>(v8146)
  t498 = extract<55:48>(v8146)
  t499 = extract<47:40>(v8146)
  t500 = extract<39:32>(v8146)
  t501 = extract<31:24>(v8146)
  t502 = extract<23:16>(v8146)
  t503 = extract<15:8>(v8146)
  t504 = (v3916 | extract<7:0>(v8488))
  t505 = ((v3916 | extract<7:0>(v8488)) + extract<7:0>(v8488))
  t506 = (((v3916 | extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488))
  t507 = ((((v3916 | extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488))
  t508 = (((((v3916 | extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488))
  t509 = ((((((v3916 | extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488))
  t510 = (((((((v3916 | extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488))
  t511 = ((((((((v3916 | extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488))
  t512 = (((((((((v3916 | extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488))
  t513 = ((((((((((v3916 | extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488))
  t514 = (((((((((((v3916 | extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488))
  t515 = ((((((((((((v3916 | extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488))
  t516 = (((((((((((((v3916 | extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488))
  t517 = ((((((((((((((v3916 | extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488))
  t518 = (((((((((((((((v3916 | extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488))
  t519 = ((((((((((((((((v3916 | extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488))
  t520 = (((((((((((((((((v3916 | extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488))
  t521 = ((((((((((((((((((v3916 | extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488))
  t522 = (((((((((((((((((((v3916 | extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488))
  t523 = ((((((((((((((((((((v3916 | extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488))
  t524 = (((((((((((((((((((((v3916 | extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488))
  t525 = ((((((((((((((((((((((v3916 | extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488))
  t526 = (((((((((((((((((((((((v3916 | extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488))
  t527 = ((((((((((((((((((((((((v3916 | extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488))
  t528 = (((((((((((((((((((((((((v3916 | extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488))
  t529 = ((((((((((((((((((((((((((v3916 | extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488))
  t530 = (((((((((((((((((((((((((((v3916 | extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488))
  t531 = ((((((((((((((((((((((((((((v3916 | extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488))
  t532 = (((((((((((((((((((((((((((((v3916 | extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488))
  t533 = ((((((((((((((((((((((((((((((v3916 | extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488))
  t534 = (((((((((((((((((((((((((((((((v3916 | extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488))
  t535 = ((((((((((((((((((((((((((((((((v3916 | extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488))
  t536 = (((((((((((((((((((((((((((((((((v3916 | extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488))
  t537 = ((((((((((((((((((((((((((((((((((v3916 | extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488))
  t538 = (((((((((((((((((((((((((((((((((((v3916 | extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488))
  t539 = ((((((((((((((((((((((((((((((((((((v3916 | extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488))
  t540 = (((((((((((((((((((((((((((((((((((((v3916 | extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488))
  t541 = ((((((((((((((((((((((((((((((((((((((v3916 | extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488))
  t542 = (((((((((((((((((((((((((((((((((((((((v3916 | extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488))
  t543 = ((((((((((((((((((((((((((((((((((((((((v3916 | extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488))
  t544 = (((((((((((((((((((((((((((((((((((((((((v3916 | extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488))
  t545 = ((((((((((((((((((((((((((((((((((((((((((v3916 | extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488)) + extract<7:0>(v8488))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x180afdf62: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180d6f8f1: mov rbp, rsp
    rbp = v2770;

    // 0x180d6f8fb: mov rsi, qword ptr [r12 + 0xb8]
    rsi = v2054;

    // 0x180d6f90a: mov r8, qword ptr [r12 + 0x170]
    r8 = v2411;

    // 0x180d6f912: mov r10, qword ptr [r12 + 0x198]
    r10 = v2731;

    // 0x180d6f93a: sub rsi, rdi
    rsi = t1;

    // 0x180d6f93d: imul rsi, rax
    rsi = v2836;

    // 0x180d6f958: mov rdx, r8
    rdx = v2805;

    // 0x180d6f95b: xor rdx, rax
    rdx = v2868;

    // 0x180d6f962: mov rcx, rdx
    rcx = v2879;

    // 0x180d6f969: mov r14, rdx
    r14 = v2879;

    // 0x180d6f98a: mov rdx, r8
    rdx = v2805;

    // 0x180d6f98d: mov r9, r8
    r9 = v2805;

    // 0x180d6f990: xor rdx, rax
    rdx = v2927;

    // 0x180d6f997: mov rcx, rdx
    rcx = v2940;

    // 0x180d6f99e: mov r8, rdx
    r8 = v2940;

    // 0x180d6f9c9: mov r8, r9
    r8 = v2931;

    // 0x180d6f9cc: mov r11, r9
    r11 = v2931;

    // 0x180d6f9cf: xor r8, rax
    r8 = v2996;

    // 0x180d6f9d6: mov rcx, r8
    rcx = v3009;

    // 0x180d6f9dd: mov r9, r8
    r9 = v3009;

    // 0x180d6fa10: mov r8, r11
    r8 = v3000;

    // 0x180d6fa13: xor r8, rdx
    r8 = v3081;

    // 0x180d6fa1a: mov rcx, r8
    rcx = v3092;

    // 0x180d6fa21: mov r9, r8
    r9 = v3092;

    // 0x180d6fa28: shr r9, cl
    r9 = v3107;

    // 0x180d6fa75: mov rax, qword ptr [r12 + 0x38]
    rax = v2050;

    // 0x180d6fa7a: add rax, rdx
    rax = t2;

    // 0x180d6fa81: mov rdx, qword ptr [r12 + 0xc0]
    rdx = v2398;

    // 0x180d6fa9e: mov rdx, qword ptr [r12 + 0x80]
    rdx = v2049;

    // 0x180d6faa6: add rdx, rax
    rdx = t3;

    // 0x180d6fabe: add rax, qword ptr [r12 + 0x50]
    rax = v2234;

    // 0x180d6faf5: mov rcx, qword ptr [r12 + 8]
    rcx = v2059;

    // 0x180d6fafa: lea r10d, [rcx + 8]
    r10 = t4;

    // 0x180d6fb03: and r10d, eax
    r10 = t5;

    // 0x180d6fb06: mov rax, rcx
    rax = v3368;

    // 0x180d6fb09: mov r8, rcx
    r8 = v3368;

    // 0x180d6fb10: shr rax, 0x1d
    rax = t6;

    // 0x180d6fb1a: setb cl
    rcx = t7;

    // 0x180d6fb1d: add eax, ecx
    rax = t8;

    // 0x180d6fb1f: mov rdx, rax
    rdx = v3423;

    // 0x180d6fb22: shl rdx, 0x1d
    rdx = t9;

    // 0x180d6fb26: or r10, rdx
    r10 = t10;

    // 0x180d6fb29: mov rdx, r8
    rdx = v3385;

    // 0x180d6fb2c: shr rdx, 0x3a
    rdx = t11;

    // 0x180d6fb35: sete al
    rax = t12;

    // 0x180d6fb38: and cl, al
    rcx = t13;

    // 0x180d6fb3a: add cl, dl
    rcx = t14;

    // 0x180d6fb3c: movzx eax, cl
    rax = t15;

    // 0x180d6fb3f: shl rax, 0x3a
    rax = t16;

    // 0x180d6fb4d: and r10, rcx
    r10 = t17;

    // 0x180d6fb54: mov r9, r11
    r9 = v3000;

    // 0x180d6fb61: mov r13, r8
    r13 = v3500;

    // 0x180d6fb64: xor r13, rbx
    r13 = v3504;

    // 0x180d6fb6b: mov rcx, r13
    rcx = v3515;

    // 0x180d6fb72: mov r11, r13
    r11 = v3515;

    // 0x180d6fb7c: or r10, rax
    r10 = t18;

    // 0x180d6fb90: mov r13, r8
    r13 = v3500;

    // 0x180d6fb93: xor r13, rbx
    r13 = v3562;

    // 0x180d6fb9a: mov rcx, r13
    rcx = v3573;

    // 0x180d6fba1: mov r15, r13
    r15 = v3573;

    // 0x180d6fbd3: mov rbx, r8
    rbx = v3500;

    // 0x180d6fbda: xor rbx, r11
    rbx = v3640;

    // 0x180d6fbe1: mov rcx, rbx
    rcx = v3662;

    // 0x180d6fbe8: mov r13, rbx
    r13 = v3662;

    // 0x180d6fc10: mov r11, r10
    r11 = v3544;

    // 0x180d6fc13: sub r11, rdi
    r11 = t19;

    // 0x180d6fc18: or rcx, rax
    rcx = v3622;

    // 0x180d6fc31: xor r8, r13
    r8 = v3757;

    // 0x180d6fc38: mov rcx, r8
    rcx = v3766;

    // 0x180d6fc3f: mov rdx, r8
    rdx = v3766;

    // 0x180d6fc50: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x180d6fc5b: mov rax, qword ptr [r12 + 0x78]
    rax = v2048;

    // 0x180d6fc67: mov rax, qword ptr [r12 + 0xa0]
    rax = v2055;

    // 0x180d6fc76: mov rax, qword ptr [r12 + 0xc8]
    rax = v2051;

    // 0x180d6fc82: mov rax, qword ptr [r12 + 0xf0]
    rax = v2247;

    // 0x180d6fc8e: mov rax, qword ptr [r12 + 0x120]
    rax = v2058;

    // 0x180d6fc9a: mov rax, qword ptr [r12 + 0x138]
    rax = v2053;

    // 0x180d6fca9: mov rax, qword ptr [r12 + 0x178]
    rax = v2057;

    // 0x180d6fcb8: mov rax, qword ptr [rbp - 8]
    rax = v2844;

    // 0x180d6fceb: mov rdx, rcx
    rdx = v3973;

    // 0x180d6fcee: sub rdx, r10
    rdx = t20;

    // 0x180d6fcf1: imul rdx, rax
    rdx = v3977;

    // 0x180d6fcf5: mov r12, rax
    r12 = v3966;

    // 0x180d6fcfc: add rdx, r11
    rdx = t21;

    // 0x180d6fcff: mov r13, qword ptr [rbp - 0x18]
    r13 = v3355;

    // 0x180d6fd03: imul rdx, r13
    rdx = v4002;

    // 0x180d6fd07: mov rsi, qword ptr [rbp - 0x30]
    rsi = v3368;

    // 0x180d6fd0b: sub rsi, rdi
    rsi = t22;

    // 0x180d6fd0e: sub rsi, rdx
    rsi = t23;

    // 0x180d6fd11: add rdx, rdi
    rdx = t24;

    // 0x180d6fd14: mov r10, rdi
    r10 = v2834;

    // 0x180d6fd17: mov r11, qword ptr [rbp - 0x10]
    r11 = v2821;

    // 0x180d6fd1b: imul rsi, r11
    rsi = v4026;

    // 0x180d6fd31: mov r8, rsi
    r8 = v4050;

    // 0x180d6fd4a: or rdi, r8
    rdi = v4065;

    // 0x180d6fd4f: mov r8, rsi
    r8 = v4050;

    // 0x180d6fd71: or rdi, rdx
    rdi = v4165;

    // 0x180d6fd7a: imul rcx, r12
    rcx = v4179;

    // 0x180d6fd81: imul rcx, r13
    rcx = v4199;

    // 0x180d6fd8f: mov rdx, rsi
    rdx = v4050;

    // 0x180d6fda0: mov r8, rdx
    r8 = v4248;

    // 0x180d6fda7: or rdi, r8
    rdi = v4215;

    // 0x180d6fdd5: add rdi, r8
    rdi = v4326;

    // 0x180d6fdde: imul rdi, r11
    rdi = v4342;

    // 0x180d6fdf4: mov r12, qword ptr [rbp - 0x20]
    r12 = v2807;

    // 0x180d6fdfb: mov rdx, qword ptr [rbp - 0x38]
    rdx = v3233;

    // 0x180d6fe12: mov r13, rsi
    r13 = v4406;

    // 0x180d6fe2f: mov rdi, r9
    rdi = v3502;

    // 0x180d6fe32: xor rdi, rdx
    rdi = v4433;

    // 0x180d6fe39: mov rcx, rdi
    rcx = v4444;

    // 0x180d6fe40: mov r8, rdi
    r8 = v4444;

    // 0x180d6fe57: mov r11, rcx
    r11 = v4475;

    // 0x180d6fe6b: mov rdi, r9
    rdi = v3502;

    // 0x180d6fe6e: mov r10, r9
    r10 = v3502;

    // 0x180d6fe71: xor rdi, rdx
    rdi = v4496;

    // 0x180d6fe78: mov rcx, rdi
    rcx = v4509;

    // 0x180d6fe7f: mov rsi, rdi
    rsi = v4509;

    // 0x180d6fe8c: mov rax, r8
    rax = v4538;

    // 0x180d6fea7: mov rdi, r9
    rdi = v3502;

    // 0x180d6feaa: xor rdi, rdx
    rdi = v4569;

    // 0x180d6feb1: mov rcx, rdi
    rcx = v4580;

    // 0x180d6feb8: mov rbx, rdi
    rbx = v4580;

    // 0x180d6feea: mov rsi, r10
    rsi = v4500;

    // 0x180d6feed: xor rsi, rdx
    rsi = v4647;

    // 0x180d6fef4: mov rcx, rsi
    rcx = v4658;

    // 0x180d6fefb: mov r8, rsi
    r8 = v4658;

    // 0x180d6ff1c: mov rdx, rcx
    rdx = v4707;

    // 0x180d6ff26: mov rcx, qword ptr [rbp - 0x10]
    rcx = v2821;

    // 0x180d6ff2a: imul r13, rcx
    r13 = v4414;

    // 0x180d6ff35: imul r11, rcx
    r11 = v4483;

    // 0x180d6ff55: mov rdi, qword ptr [rbp - 0x18]
    rdi = v3355;

    // 0x180d6ff68: sub r11, r14
    r11 = v4784;

    // 0x180d6ff75: imul r11, rax
    r11 = v4786;

    // 0x180d6ff8a: mov rsi, r10
    rsi = v4500;

    // 0x180d6ff94: xor rsi, rdx
    rsi = v4820;

    // 0x180d6ff9b: mov rcx, rsi
    rcx = v4842;

    // 0x180d6ffa2: mov r8, rsi
    r8 = v4842;

    // 0x180d6ffd2: mov r12, rax
    r12 = v4923;

    // 0x180d6ffdf: mov rax, r10
    rax = v4500;

    // 0x180d6ffe2: xor rax, rdx
    rax = v4927;

    // 0x180d6ffe9: mov rcx, rax
    rcx = v4938;

    // 0x180d6fff0: mov r8, rax
    r8 = v4938;

    // 0x180d70012: add r11, r14
    r11 = v4807;

    // 0x180d70025: mov r10, qword ptr [rbp - 8]
    r10 = v3966;

    // 0x180d7003a: mov rsi, qword ptr [rbp - 0x58]
    rsi = v3500;

    // 0x180d7003e: xor rsi, rax
    rsi = v5051;

    // 0x180d70045: mov rcx, rsi
    rcx = v5062;

    // 0x180d7004c: mov rdx, rsi
    rdx = v5062;

    // 0x180d70068: add rbx, r11
    rbx = v5005;

    // 0x180d70078: mov rsi, qword ptr [rbp - 0x28]
    rsi = v4362;

    // 0x180d7007c: mov r9, rsi
    r9 = v5142;

    // 0x180d7007f: xor r9, r8
    r9 = v5140;

    // 0x180d70086: mov rcx, r9
    rcx = v5153;

    // 0x180d7008d: mov r11, r9
    r11 = v5153;

    // 0x180d700b5: mov r9, rsi
    r9 = v5142;

    // 0x180d700b8: xor r9, r8
    r9 = v5203;

    // 0x180d700bf: mov rcx, r9
    rcx = v5214;

    // 0x180d700c6: mov rdx, r9
    rdx = v5214;

    // 0x180d700f1: mov r9, rsi
    r9 = v5142;

    // 0x180d700f4: xor r9, r8
    r9 = v5270;

    // 0x180d700fb: mov rcx, r9
    rcx = v5281;

    // 0x180d70102: mov r11, r9
    r11 = v5281;

    // 0x180d70123: imul rdi, r10
    rdi = v5184;

    // 0x180d70127: mov r10, qword ptr [rbp - 0x20]
    r10 = v2807;

    // 0x180d7012e: mov rax, qword ptr [rbp - 0x10]
    rax = v2821;

    // 0x180d7014a: imul r14, r13
    r14 = v5358;

    // 0x180d70162: mov r9, rsi
    r9 = v5142;

    // 0x180d70165: mov rax, rsi
    rax = v5142;

    // 0x180d70168: xor r9, r8
    r9 = v5388;

    // 0x180d7016f: mov rcx, r9
    rcx = v5401;

    // 0x180d70176: mov r15, r9
    r15 = v5401;

    // 0x180d701a7: xor rax, r8
    rax = v5467;

    // 0x180d701ae: mov rcx, rax
    rcx = v5476;

    // 0x180d701b5: mov r15, rax
    r15 = v5476;

    // 0x180d70200: add rcx, rax
    rcx = v5584;

    // 0x180d7020a: mov rcx, qword ptr [rbp - 0x90]
    rcx = v3897;

    // 0x180d70211: mov rdx, qword ptr [rbp - 0x30]
    rdx = v3368;

    // 0x180d70215: sub rcx, rdx
    rcx = t25;

    // 0x180d70218: mov rax, rsi
    rax = v5507;

    // 0x180d7021b: mov r9, rsi
    r9 = v5507;

    // 0x180d70222: mov rdi, r13
    rdi = v5366;

    // 0x180d70229: or rax, r13
    rax = v5366;

    // 0x180d7022c: imul rcx, rax
    rcx = v5619;

    // 0x180d70230: mov r12, rax
    r12 = v5655;

    // 0x180d70233: add rcx, rdx
    rcx = t26;

    // 0x180d7023a: mov r14, r10
    r14 = v5341;

    // 0x180d70242: mov cl, byte ptr [rbp - 0x50]
    rcx = t27;

    // 0x180d7024d: or rax, qword ptr [rbp - 0xa8]
    rax = v4969;

    // 0x180d70254: mov rbx, qword ptr [rbp - 8]
    rbx = v5033;

    // 0x180d70258: mov rsi, rbx
    rsi = v5718;

    // 0x180d7025b: or rsi, rax
    rsi = v5720;

    // 0x180d7025e: mov r13, rax
    r13 = v5711;

    // 0x180d70261: mov rdx, qword ptr [rbp - 0x60]
    rdx = v3214;

    // 0x180d70265: imul rdx, rsi
    rdx = v5731;

    // 0x180d70269: mov r15, rsi
    r15 = v5722;

    // 0x180d70273: mov r8, qword ptr [rbp - 0xb0]
    r8 = v2792;

    // 0x180d7027a: mov rax, qword ptr [rbp - 0x68]
    rax = v3193;

    // 0x180d7027e: add rax, r8
    rax = t28;

    // 0x180d70281: sub rax, rdx
    rax = t29;

    // 0x180d70284: add rdx, qword ptr [rbp - 0x70]
    rdx = t30;

    // 0x180d70292: add rsi, rdx
    rsi = t31;

    // 0x180d70295: imul rax, r12
    rax = v5762;

    // 0x180d70299: add rsi, rax
    rsi = t32;

    // 0x180d702a0: mov rax, qword ptr [rbp - 0xd0]
    rax = v4905;

    // 0x180d702ae: mov rsi, qword ptr [rbp - 0x118]
    rsi = v3819;

    // 0x180d702b5: mov r11, qword ptr [rbp - 0x110]
    r11 = v3832;

    // 0x180d702bc: sub r11, rsi
    r11 = t33;

    // 0x180d702c9: mov r10, qword ptr [rbp - 0x108]
    r10 = v3946;

    // 0x180d702d0: or r10, qword ptr [rbp - 0x128]
    r10 = v3711;

    // 0x180d702d9: mov edx, ecx
    rdx = t34;

    // 0x180d702db: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v4794;

    // 0x180d702e4: or r10, qword ptr [rbp - 0x130]
    r10 = v3622;

    // 0x180d702f8: or rax, r12
    rax = v5666;

    // 0x180d702fb: imul rax, r11
    rax = v5824;

    // 0x180d702ff: add rax, rsi
    rax = t35;

    // 0x180d70321: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v3269;

    // 0x180d70328: sub rsi, rcx
    rsi = t36;

    // 0x180d7032b: imul rsi, r15
    rsi = v5947;

    // 0x180d7032f: mov r10, qword ptr [rbp - 0x80]
    r10 = v3248;

    // 0x180d70333: mov r11, qword ptr [rbp - 0x40]
    r11 = v3858;

    // 0x180d70337: lea rdx, [r10 + r11]
    rdx = t37;

    // 0x180d7033b: sub rdx, rcx
    rdx = t38;

    // 0x180d7033e: sub rdx, rsi
    rdx = t39;

    // 0x180d70341: imul rdx, r12
    rdx = v5973;

    // 0x180d70348: add rsi, rax
    rsi = t40;

    // 0x180d7034b: add rsi, rdx
    rsi = t41;

    // 0x180d70355: mov rdx, r10
    rdx = v5959;

    // 0x180d70358: add rdx, r8
    rdx = t42;

    // 0x180d7035b: sub rdx, rcx
    rdx = t43;

    // 0x180d7035e: mov rcx, r13
    rcx = v5729;

    // 0x180d70361: or rcx, rdi
    rcx = v5642;

    // 0x180d70367: mov rsi, rbx
    rsi = v5718;

    // 0x180d7036a: or rcx, r9
    rcx = v6047;

    // 0x180d7036d: imul rcx, rdx
    rcx = v6030;

    // 0x180d70371: add rcx, rax
    rcx = t44;

    // 0x180d7037f: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v4729;

    // 0x180d70389: mov rax, qword ptr [rbp - 0x48]
    rax = v3845;

    // 0x180d7038d: sub rcx, rax
    rcx = t45;

    // 0x180d70390: imul rcx, r12
    rcx = v6094;

    // 0x180d70394: add rcx, rax
    rcx = t46;

    // 0x180d703a5: mov rdx, r14
    rdx = v5687;

    // 0x180d703b5: imul rcx, r11
    rcx = t47;

    // 0x180d703c6: mov r15, rdx
    r15 = v6127;

    // 0x180d703e0: mov r8, qword ptr [rbp - 0x98]
    r8 = v3884;

    // 0x180d703e7: imul rdi, r8
    rdi = t48;

    // 0x180d703eb: add rdi, rdx
    rdi = t49;

    // 0x180d703ee: add r8, rdx
    r8 = t50;

    // 0x180d703f1: mov r9, r11
    r9 = v5961;

    // 0x180d703f4: add rdx, r11
    rdx = t51;

    // 0x180d703f7: sub r9, rax
    r9 = t52;

    // 0x180d70404: add r9, r11
    r9 = t53;

    // 0x180d70407: mov rbx, r13
    rbx = v5729;

    // 0x180d7040e: sub rcx, rbx
    rcx = v6138;

    // 0x180d70411: sub rcx, rax
    rcx = t54;

    // 0x180d70414: add rcx, r11
    rcx = t55;

    // 0x180d70417: sub r9, rbx
    r9 = v6207;

    // 0x180d7041a: add rbx, rax
    rbx = v6129;

    // 0x180d7041d: imul rcx, rsi
    rcx = v6237;

    // 0x180d70421: sub r9, rcx
    r9 = t56;

    // 0x180d70424: add rbx, rcx
    rbx = t57;

    // 0x180d70431: add rax, rbx
    rax = t58;

    // 0x180d70434: imul r9, r12
    r9 = v6265;

    // 0x180d70438: add rax, r9
    rax = t59;

    // 0x180d7044c: mov r15, qword ptr [rbp - 0x78]
    r15 = v3871;

    // 0x180d70450: mov rcx, r15
    rcx = v6323;

    // 0x180d70453: sub rcx, rax
    rcx = t60;

    // 0x180d70460: add rcx, r9
    rcx = t61;

    // 0x180d7046a: mov r11, r13
    r11 = v5729;

    // 0x180d7047b: imul rbx, r15
    rbx = t62;

    // 0x180d7047f: sub rbx, r11
    rbx = v6364;

    // 0x180d70482: sub rbx, rax
    rbx = t63;

    // 0x180d70485: add rbx, r9
    rbx = t64;

    // 0x180d70488: sub rcx, r11
    rcx = v6337;

    // 0x180d7048b: add r11, rax
    r11 = v6316;

    // 0x180d7048e: mov rax, rsi
    rax = v6054;

    // 0x180d70491: imul rbx, rsi
    rbx = v6384;

    // 0x180d70495: sub rcx, rbx
    rcx = t65;

    // 0x180d70498: add r11, rbx
    r11 = t66;

    // 0x180d704a5: add rsi, r11
    rsi = t67;

    // 0x180d704af: imul rcx, r12
    rcx = v6414;

    // 0x180d704b3: add rsi, rcx
    rsi = t68;

    // 0x180d704be: sub rdi, r8
    rdi = v6171;

    // 0x180d704c1: sub rdx, r8
    rdx = v6189;

    // 0x180d704c4: add r8, r14
    r8 = v6144;

    // 0x180d704c7: imul rdi, rax
    rdi = v6478;

    // 0x180d704cb: sub rdx, rdi
    rdx = t69;

    // 0x180d704ce: add r8, rdi
    r8 = t70;

    // 0x180d704db: add rax, r8
    rax = t71;

    // 0x180d704de: imul rdx, r12
    rdx = v6506;

    // 0x180d704e2: add rax, rdx
    rax = t72;

    // 0x180d704e9: mov r10, qword ptr [rbp - 0x28]
    r10 = v4362;

    // 0x180d70519: mov rax, r10
    rax = v6555;

    // 0x180d7052a: mov rdi, r10
    rdi = v6555;

    // 0x180d70547: mov r14, qword ptr [rbp - 0x120]
    r14 = v4744;

    // 0x180d70571: mov r8, r10
    r8 = v6555;

    // 0x180d70578: mov r9, r10
    r9 = v6555;

    // 0x180d705e2: mov rax, rcx
    rax = v6907;

    // 0x180d705e8: mov r8, rax
    r8 = v6918;

    // 0x180d705ff: mov rax, rdi
    rax = v6900;

    // 0x180d70617: mov rsi, rax
    rsi = v6946;

    // 0x180d70677: mov rcx, r15
    rcx = v6323;

    // 0x180d7067a: and rcx, rax
    rcx = t73;

    // 0x180d70683: mov rdi, rax
    rdi = v7154;

    // 0x180d70686: mov rsi, rdx
    rsi = v7155;

    // 0x180d70689: mov r11, qword ptr [rbp - 0x88]
    r11 = v4500;

    // 0x180d70693: mov rcx, r15
    rcx = v6323;

    // 0x180d70696: shr rcx, 0x23
    rcx = t74;

    // 0x180d7069a: mov rax, r10
    rax = v6555;

    // 0x180d706a0: mov r8, rax
    r8 = v7184;

    // 0x180d706a3: mov rcx, rdx
    rcx = v7185;

    // 0x180d706a6: imul r11, qword ptr [rbp - 0xf0]
    r11 = v7165;

    // 0x180d706b9: mov rax, r10
    rax = v7208;

    // 0x180d706bf: mov r9, rdx
    r9 = v7218;

    // 0x180d706c2: mov rdx, rax
    rdx = v7217;

    // 0x180d706c5: add rdx, r8
    rdx = v7189;

    // 0x180d706d4: add rdx, rdi
    rdx = v7159;

    // 0x180d706da: mov r10, qword ptr [rbp - 0x98]
    r10 = v3884;

    // 0x180d706e1: lea r8d, [r10 + rdx]
    r8 = t75;

    // 0x180d706e5: mov edi, r8d
    rdi = t75;

    // 0x180d706e8: mov rax, qword ptr [rbp - 0x90]
    rax = v3897;

    // 0x180d706ef: lea esi, [r8 + rax]
    rsi = t76;

    // 0x180d706f3: and r8d, eax
    r8 = t77;

    // 0x180d706f6: mov r15, rax
    r15 = v7279;

    // 0x180d706f9: add r8d, r8d
    r8 = t78;

    // 0x180d706fc: mov r14d, esi
    r14 = t76;

    // 0x180d706ff: sub esi, r8d
    rsi = t79;

    // 0x180d7070b: and edi, eax
    rdi = t80;

    // 0x180d7070d: and r14d, eax
    r14 = t81;

    // 0x180d70710: and esi, eax
    rsi = t82;

    // 0x180d70717: shr r10, 0x1b
    r10 = t83;

    // 0x180d7071b: mov r8, r15
    r8 = v7292;

    // 0x180d7071e: mov rax, r15
    rax = v7292;

    // 0x180d70721: shr r8, 0x1b
    r8 = t84;

    // 0x180d70725: mov r13, rdx
    r13 = v7256;

    // 0x180d70737: seta r12b
    r12 = t85;

    // 0x180d70740: seta cl
    rcx = t86;

    // 0x180d70746: add r10d, r12d
    r10 = t87;

    // 0x180d70749: add r13d, r10d
    r13 = t87;

    // 0x180d7074c: mov rbx, rax
    rbx = v7360;

    // 0x180d7074f: shr rbx, 0x1a
    rbx = t88;

    // 0x180d70753: shr edi, 0x1a
    rdi = t89;

    // 0x180d70756: lea edi, [rdi + r13*2]
    rdi = t90;

    // 0x180d7075a: and edi, ebx
    rdi = t91;

    // 0x180d7075c: add r8d, ecx
    r8 = t92;

    // 0x180d7075f: lea eax, [r8 + r13]
    rax = t93;

    // 0x180d70763: mov ebx, eax
    rbx = t93;

    // 0x180d7076a: and ebx, ecx
    rbx = t94;

    // 0x180d7076c: and r13d, ecx
    r13 = t95;

    // 0x180d7077a: seta cl
    rcx = t96;

    // 0x180d70780: add edi, ecx
    rdi = t97;

    // 0x180d70782: sub eax, edi
    rax = t98;

    // 0x180d70784: and r11d, eax
    r11 = t99;

    // 0x180d70787: mov r14d, r11d
    r14 = t99;

    // 0x180d7078a: shl rax, 0x1b
    rax = t100;

    // 0x180d7078e: or rsi, rax
    rsi = t101;

    // 0x180d7079c: mov r11, qword ptr [rbp - 0x90]
    r11 = v3897;

    // 0x180d707a3: mov rax, r11
    rax = v7594;

    // 0x180d707a6: shr rax, 0x36
    rax = t102;

    // 0x180d707ae: mov rcx, qword ptr [rbp - 0x98]
    rcx = v3884;

    // 0x180d707b5: shr rcx, 0x36
    rcx = t103;

    // 0x180d707be: seta al
    rax = t104;

    // 0x180d707cb: sete r15b
    r15 = t105;

    // 0x180d707cf: and r15d, r12d
    r15 = t106;

    // 0x180d707d2: or r15d, eax
    r15 = t107;

    // 0x180d707df: sete r9b
    r9 = t108;

    // 0x180d707e3: and r9d, dword ptr [rbp - 0x40]
    r9 = t109;

    // 0x180d707ec: seta al
    rax = t110;

    // 0x180d707ef: or eax, r9d
    rax = t111;

    // 0x180d707f2: add edx, ecx
    rdx = t112;

    // 0x180d707f4: add edx, r15d
    rdx = t113;

    // 0x180d707f7: mov r15, r11
    r15 = v7594;

    // 0x180d707fa: mov r8, r11
    r8 = v7594;

    // 0x180d707fd: shr r8, 0x35
    r8 = t114;

    // 0x180d70801: shr r13d, 0x1a
    r13 = t115;

    // 0x180d70805: lea r9d, [r13 + rdx*2]
    r9 = t116;

    // 0x180d7080a: and r9d, r8d
    r9 = t117;

    // 0x180d70813: mov r12, qword ptr [rbp - 0x148]
    r12 = v2673;

    // 0x180d7081a: mov r11, qword ptr [rbp - 0x138]
    r11 = v5596;

    // 0x180d70825: mov rbx, qword ptr [rbp - 0x30]
    rbx = v5668;

    // 0x180d7082e: mov rbx, qword ptr [rbp - 0x70]
    rbx = v5792;

    // 0x180d70837: mov rbx, qword ptr [rbp - 0x68]
    rbx = v5907;

    // 0x180d70840: mov rbx, qword ptr [rbp - 0xa0]
    rbx = v6001;

    // 0x180d7084f: mov rbx, qword ptr [rbp - 0x38]
    rbx = v6067;

    // 0x180d7085b: mov rbx, qword ptr [rbp - 0x80]
    rbx = v6106;

    // 0x180d70867: mov rbx, qword ptr [rbp - 0x60]
    rbx = v6295;

    // 0x180d70873: mov rbx, qword ptr [rbp - 0x20]
    rbx = v6455;

    // 0x180d7087f: seta r8b
    r8 = t118;

    // 0x180d70883: mov rbx, qword ptr [rbp - 0x50]
    rbx = v6536;

    // 0x180d70897: sete bl
    rbx = t119;

    // 0x180d7089a: and ebx, dword ptr [rbp - 0x28]
    rbx = t120;

    // 0x180d7089d: or ebx, r8d
    rbx = t121;

    // 0x180d708a0: add ebx, r9d
    rbx = t122;

    // 0x180d708a3: add edx, dword ptr [rbp - 0x78]
    rdx = t123;

    // 0x180d708a6: add edx, eax
    rdx = t124;

    // 0x180d708a8: sub edx, ebx
    rdx = t125;

    // 0x180d708b4: and rsi, rax
    rsi = t126;

    // 0x180d708b7: shl rdx, 0x36
    rdx = t127;

    // 0x180d708bb: or rsi, rdx
    rsi = t128;

    // 0x180d708be: mov rax, qword ptr [rbp - 0x48]
    rax = v7118;

    // 0x180d708c2: sub rsi, rax
    rsi = t129;

    // 0x180d708c5: mov rcx, qword ptr [rbp - 0x88]
    rcx = v7193;

    // 0x180d708cf: sub rsi, rcx
    rsi = t130;

    // 0x180d708d2: mov r8, qword ptr [rbp - 0xf8]
    r8 = v5666;

    // 0x180d708d9: imul rsi, r8
    rsi = v8031;

    // 0x180d708dd: add rsi, rax
    rsi = v8041;

    // 0x180d708f2: mov rcx, r15
    rcx = v7741;

    // 0x180d708f5: imul rax, r15
    rax = t131;

    // 0x180d708f9: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v2792;

    // 0x180d70900: sub rcx, rdx
    rcx = t132;

    // 0x180d70903: mov rsi, qword ptr [rbp - 0x100]
    rsi = v5729;

    // 0x180d7090e: sub rax, rdx
    rax = t133;

    // 0x180d70911: add rdx, rsi
    rdx = v8072;

    // 0x180d70914: sub rax, rsi
    rax = v8088;

    // 0x180d70917: sub rcx, rsi
    rcx = v8074;

    // 0x180d7091a: mov rdi, qword ptr [rbp - 8]
    rdi = v5033;

    // 0x180d7091e: imul rax, rdi
    rax = v8104;

    // 0x180d70922: add rdx, rax
    rdx = t134;

    // 0x180d70925: sub rcx, rax
    rcx = t135;

    // 0x180d70928: imul rcx, r8
    rcx = v8134;

    // 0x180d7092c: add rcx, rdx
    rcx = t136;

    // 0x180d70948: mov rsi, qword ptr [rbp - 0xc8]
    rsi = v3153;

    // 0x180d70953: mov rdx, qword ptr [rbp - 0x18]
    rdx = v5102;

    // 0x180d70957: sub rdx, rax
    rdx = v8181;

    // 0x180d70967: add rax, qword ptr [rbp - 0xc0]
    rax = v3806;

    // 0x180d7097b: imul rcx, rdi
    rcx = v8193;

    // 0x180d709a2: add rax, rcx
    rax = v8248;

    // 0x180d709a5: imul rax, qword ptr [rbp - 0xb8]
    rax = v8250;

    // 0x180d709c5: sub rcx, rdx
    rcx = v8262;

    // 0x180d709d5: imul rsi, rdi
    rsi = v8294;

    // 0x180d709e9: imul rdi, qword ptr [rbp - 0x58]
    rdi = v8316;

    // 0x180d70a0a: add rax, rdx
    rax = v8350;

    // 0x180d70a13: add rax, r8
    rax = v8374;

    // 0x180d70a2d: pop rbp
    rbp = v2057;

    // 0x1803d5aed: mov rsp, r12
    rsp = v7786;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v7801;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v7814;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v7827;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v7840;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v7853;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v7866;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v7879;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = 0x600000000400;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v7892;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v7907;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v8045;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v8146;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x1803d5afd: call rax
    rsp = 0x7fff001feff8;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t137;
    *(uint8_t*)0x7fff001fee4e = t138;
    *(uint8_t*)0x7fff001fee4d = t139;
    *(uint8_t*)0x7fff001fee4c = t140;
    *(uint8_t*)0x7fff001fee4b = t141;
    *(uint8_t*)0x7fff001fee4a = t142;
    *(uint8_t*)0x7fff001fee49 = t143;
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
    *(uint8_t*)0x7fff001fee7f = t144;
    *(uint8_t*)0x7fff001fee7e = t145;
    *(uint8_t*)0x7fff001fee7d = t146;
    *(uint8_t*)0x7fff001fee7c = t147;
    *(uint8_t*)0x7fff001fee7b = t148;
    *(uint8_t*)0x7fff001fee7a = t149;
    *(uint8_t*)0x7fff001fee79 = t150;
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
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t151;
    *(uint8_t*)0x7fff001fee26 = t152;
    *(uint8_t*)0x7fff001fee25 = t153;
    *(uint8_t*)0x7fff001fee24 = t154;
    *(uint8_t*)0x7fff001fee23 = t155;
    *(uint8_t*)0x7fff001fee22 = t156;
    *(uint8_t*)0x7fff001fee21 = t157;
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
    *(uint8_t*)0x7fff001feebf = t158;
    *(uint8_t*)0x7fff001feebe = t159;
    *(uint8_t*)0x7fff001feebd = t160;
    *(uint8_t*)0x7fff001feebc = t161;
    *(uint8_t*)0x7fff001feebb = t162;
    *(uint8_t*)0x7fff001feeba = t163;
    *(uint8_t*)0x7fff001feeb9 = t164;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t165;
    *(uint8_t*)0x7fff001feec6 = t166;
    *(uint8_t*)0x7fff001feec5 = t167;
    *(uint8_t*)0x7fff001feec4 = t168;
    *(uint8_t*)0x7fff001feec3 = t169;
    *(uint8_t*)0x7fff001feec2 = t170;
    *(uint8_t*)0x7fff001feec1 = t171;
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
    *(uint8_t*)0x7fff001feee7 = t172;
    *(uint8_t*)0x7fff001feee6 = t173;
    *(uint8_t*)0x7fff001feee5 = t174;
    *(uint8_t*)0x7fff001feee4 = t175;
    *(uint8_t*)0x7fff001feee3 = t176;
    *(uint8_t*)0x7fff001feee2 = t177;
    *(uint8_t*)0x7fff001feee1 = t178;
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
    *(uint8_t*)0x7fff001feeff = t179;
    *(uint8_t*)0x7fff001feefe = t180;
    *(uint8_t*)0x7fff001feefd = t181;
    *(uint8_t*)0x7fff001feefc = t182;
    *(uint8_t*)0x7fff001feefb = t183;
    *(uint8_t*)0x7fff001feefa = t184;
    *(uint8_t*)0x7fff001feef9 = t185;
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
    *(uint8_t*)0x7fff001fef0f = t186;
    *(uint8_t*)0x7fff001fef0e = t187;
    *(uint8_t*)0x7fff001fef0d = t188;
    *(uint8_t*)0x7fff001fef0c = t189;
    *(uint8_t*)0x7fff001fef0b = t190;
    *(uint8_t*)0x7fff001fef0a = t191;
    *(uint8_t*)0x7fff001fef09 = t192;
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
    *(uint8_t*)0x7fff001fef37 = t193;
    *(uint8_t*)0x7fff001fef36 = t194;
    *(uint8_t*)0x7fff001fef35 = t195;
    *(uint8_t*)0x7fff001fef34 = t196;
    *(uint8_t*)0x7fff001fef33 = t197;
    *(uint8_t*)0x7fff001fef32 = t198;
    *(uint8_t*)0x7fff001fef31 = t199;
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
    *(uint8_t*)0x7fff001fef67 = t200;
    *(uint8_t*)0x7fff001fef66 = t201;
    *(uint8_t*)0x7fff001fef65 = t202;
    *(uint8_t*)0x7fff001fef64 = t203;
    *(uint8_t*)0x7fff001fef63 = t204;
    *(uint8_t*)0x7fff001fef62 = t205;
    *(uint8_t*)0x7fff001fef61 = t206;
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
    *(uint8_t*)0x7fff001fef7f = t207;
    *(uint8_t*)0x7fff001fef7e = t208;
    *(uint8_t*)0x7fff001fef7d = t209;
    *(uint8_t*)0x7fff001fef7c = t210;
    *(uint8_t*)0x7fff001fef7b = t211;
    *(uint8_t*)0x7fff001fef7a = t212;
    *(uint8_t*)0x7fff001fef79 = t213;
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
    *(uint8_t*)0x7fff001fefbf = t214;
    *(uint8_t*)0x7fff001fefbe = t215;
    *(uint8_t*)0x7fff001fefbd = t216;
    *(uint8_t*)0x7fff001fefbc = t217;
    *(uint8_t*)0x7fff001fefbb = t218;
    *(uint8_t*)0x7fff001fefba = t219;
    *(uint8_t*)0x7fff001fefb9 = t220;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint8_t*)0x7fff001fefc8 = 0x0;
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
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

    // 0x1803c9740: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x180afdf73: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x180afdf84: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x180d6f8f0: push rbp
    *(uint8_t*)0x7fff001fee37 = t214;
    *(uint8_t*)0x7fff001fee36 = t215;
    *(uint8_t*)0x7fff001fee35 = t216;
    *(uint8_t*)0x7fff001fee34 = t217;
    *(uint8_t*)0x7fff001fee33 = t218;
    *(uint8_t*)0x7fff001fee32 = t219;
    *(uint8_t*)0x7fff001fee31 = t220;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180d6f903: mov qword ptr [rbp - 0xb0], rsi
    *(uint8_t*)0x7fff001fed87 = t221;
    *(uint8_t*)0x7fff001fed86 = t222;
    *(uint8_t*)0x7fff001fed85 = t223;
    *(uint8_t*)0x7fff001fed84 = t224;
    *(uint8_t*)0x7fff001fed83 = t225;
    *(uint8_t*)0x7fff001fed82 = t226;
    *(uint8_t*)0x7fff001fed81 = t227;
    *(uint64_t*)0x7fff001fed80 = v2792;

    // 0x180d6f924: cmp r10, rax
    *(bytes<0>*)<sym> = 0x58a1bea1d0a24ed4;

    // 0x180d6f92f: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v2821;

    // 0x180d6f941: mov qword ptr [rbp - 8], rsi
    *(uint8_t*)0x7fff001fee2f = t228;
    *(uint8_t*)0x7fff001fee2e = t229;
    *(uint8_t*)0x7fff001fee2d = t230;
    *(uint8_t*)0x7fff001fee2c = t231;
    *(uint8_t*)0x7fff001fee2b = t232;
    *(uint8_t*)0x7fff001fee2a = t233;
    *(uint8_t*)0x7fff001fee29 = t234;
    *(uint64_t*)0x7fff001fee28 = v2844;

    // 0x180d6fa3f: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xc422854379254f46;

    // 0x180d6fa4c: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v3153;

    // 0x180d6fa60: mov qword ptr [rbp - 0x70], rax
    *(uint64_t*)0x7fff001fedc0 = v3173;

    // 0x180d6fa71: mov qword ptr [rbp - 0x68], rdx
    *(uint64_t*)0x7fff001fedc8 = v3193;

    // 0x180d6fa7d: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t235;
    *(uint8_t*)0x7fff001fedd6 = t236;
    *(uint8_t*)0x7fff001fedd5 = t237;
    *(uint8_t*)0x7fff001fedd4 = t238;
    *(uint8_t*)0x7fff001fedd3 = t239;
    *(uint8_t*)0x7fff001fedd2 = t240;
    *(uint8_t*)0x7fff001fedd1 = t241;
    *(uint64_t*)0x7fff001fedd0 = v3214;

    // 0x180d6fa89: mov qword ptr [rbp - 0x38], rdx
    *(uint64_t*)0x7fff001fedf8 = v3233;

    // 0x180d6fa9a: mov qword ptr [rbp - 0x80], rax
    *(uint64_t*)0x7fff001fedb0 = v3248;

    // 0x180d6faa9: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed97 = t242;
    *(uint8_t*)0x7fff001fed96 = t243;
    *(uint8_t*)0x7fff001fed95 = t244;
    *(uint8_t*)0x7fff001fed94 = t245;
    *(uint8_t*)0x7fff001fed93 = t246;
    *(uint8_t*)0x7fff001fed92 = t247;
    *(uint8_t*)0x7fff001fed91 = t248;
    *(uint64_t*)0x7fff001fed90 = v3269;

    // 0x180d6fac3: mov qword ptr [rbp - 0x150], rax
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x1;
    *(uint8_t*)0x7fff001fece3 = 0x7f;
    *(uint8_t*)0x7fff001fece2 = 0xff;
    *(uint8_t*)0x7fff001fece1 = 0xb6;
    *(uint64_t*)0x7fff001fece0 = v3294;

    // 0x180d6fad4: mov qword ptr [rbp - 0x20], r10
    *(uint64_t*)0x7fff001fee10 = v2807;

    // 0x180d6fad8: cmp r10, rax
    *(bytes<0>*)<sym> = 0xa6a320b3c0baf809;

    // 0x180d6faeb: cmp r10, rax
    *(bytes<0>*)<sym> = 0xa6a320b3c0baf80a;

    // 0x180d6faf1: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v3355;

    // 0x180d6fafa: lea r10d, [rcx + 8]
    *(bytes<0>*)<sym> = t249;

    // 0x180d6fb03: and r10d, eax
    *(bytes<0>*)<sym> = t250;

    // 0x180d6fb0c: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t251;
    *(uint8_t*)0x7fff001fee06 = t252;
    *(uint8_t*)0x7fff001fee05 = t253;
    *(uint8_t*)0x7fff001fee04 = t254;
    *(uint8_t*)0x7fff001fee03 = t255;
    *(uint8_t*)0x7fff001fee02 = t256;
    *(uint8_t*)0x7fff001fee01 = t257;
    *(uint64_t*)0x7fff001fee00 = v3368;

    // 0x180d6fb16: cmp r10d, 8
    *(bytes<0>*)<sym> = t258;

    // 0x180d6fb1d: add eax, ecx
    *(bytes<0>*)<sym> = t259;

    // 0x180d6fb30: test eax, 0x1fffffff
    *(bytes<0>*)<sym> = t260;

    // 0x180d6fb3c: movzx eax, cl
    *(bytes<0>*)<sym> = t261;
    *(bytes<0>*)<sym> = t262;

    // 0x180d6fbc2: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v3622;

    // 0x180d6fbd6: mov qword ptr [rbp - 0x58], r8
    *(uint64_t*)0x7fff001fedd8 = v3500;

    // 0x180d6fc09: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v3711;

    // 0x180d6fc49: mov qword ptr [rbp - 0x148], r12
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x7f;
    *(uint8_t*)0x7fff001fecec = 0xff;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x1f;
    *(uint8_t*)0x7fff001fece9 = 0xee;
    *(uint64_t*)0x7fff001fece8 = v2673;

    // 0x180d6fc54: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = 0x70;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x5c;
    *(uint8_t*)0x7fff001fed74 = 0x42;
    *(uint8_t*)0x7fff001fed73 = 0xff;
    *(uint8_t*)0x7fff001fed72 = 0x39;
    *(uint8_t*)0x7fff001fed71 = 0x8a;
    *(uint64_t*)0x7fff001fed70 = v3806;

    // 0x180d6fc60: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = t263;
    *(uint8_t*)0x7fff001fed1e = t264;
    *(uint8_t*)0x7fff001fed1d = t265;
    *(uint8_t*)0x7fff001fed1c = t266;
    *(uint8_t*)0x7fff001fed1b = t267;
    *(uint8_t*)0x7fff001fed1a = t268;
    *(uint8_t*)0x7fff001fed19 = t269;
    *(uint64_t*)0x7fff001fed18 = v3819;

    // 0x180d6fc6f: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = t270;
    *(uint8_t*)0x7fff001fed26 = t271;
    *(uint8_t*)0x7fff001fed25 = t272;
    *(uint8_t*)0x7fff001fed24 = t273;
    *(uint8_t*)0x7fff001fed23 = t274;
    *(uint8_t*)0x7fff001fed22 = t275;
    *(uint8_t*)0x7fff001fed21 = t276;
    *(uint64_t*)0x7fff001fed20 = v3832;

    // 0x180d6fc7e: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t277;
    *(uint8_t*)0x7fff001fedee = t278;
    *(uint8_t*)0x7fff001feded = t279;
    *(uint8_t*)0x7fff001fedec = t280;
    *(uint8_t*)0x7fff001fedeb = t281;
    *(uint8_t*)0x7fff001fedea = t282;
    *(uint8_t*)0x7fff001fede9 = t283;
    *(uint64_t*)0x7fff001fede8 = v3845;

    // 0x180d6fc8a: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t284;
    *(uint8_t*)0x7fff001fedf6 = t285;
    *(uint8_t*)0x7fff001fedf5 = t286;
    *(uint8_t*)0x7fff001fedf4 = t287;
    *(uint8_t*)0x7fff001fedf3 = t288;
    *(uint8_t*)0x7fff001fedf2 = t289;
    *(uint8_t*)0x7fff001fedf1 = t290;
    *(uint64_t*)0x7fff001fedf0 = v3858;

    // 0x180d6fc96: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t291;
    *(uint8_t*)0x7fff001fedbe = t292;
    *(uint8_t*)0x7fff001fedbd = t293;
    *(uint8_t*)0x7fff001fedbc = t294;
    *(uint8_t*)0x7fff001fedbb = t295;
    *(uint8_t*)0x7fff001fedba = t296;
    *(uint8_t*)0x7fff001fedb9 = t297;
    *(uint64_t*)0x7fff001fedb8 = v3871;

    // 0x180d6fca2: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = t298;
    *(uint8_t*)0x7fff001fed9e = t299;
    *(uint8_t*)0x7fff001fed9d = t300;
    *(uint8_t*)0x7fff001fed9c = t301;
    *(uint8_t*)0x7fff001fed9b = t302;
    *(uint8_t*)0x7fff001fed9a = t303;
    *(uint8_t*)0x7fff001fed99 = t304;
    *(uint64_t*)0x7fff001fed98 = v3884;

    // 0x180d6fcb1: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t305;
    *(uint8_t*)0x7fff001feda6 = t306;
    *(uint8_t*)0x7fff001feda5 = t307;
    *(uint8_t*)0x7fff001feda4 = t308;
    *(uint8_t*)0x7fff001feda3 = t309;
    *(uint8_t*)0x7fff001feda2 = t310;
    *(uint8_t*)0x7fff001feda1 = t311;
    *(uint64_t*)0x7fff001feda0 = v3897;

    // 0x180d6fcbc: mov dword ptr [rax + rdi], esi
    *(uint8_t*)0x3 = 0x0;
    *(uint8_t*)0x2 = 0x0;
    *(uint8_t*)0x1 = 0x0;
    *(uint32_t*)0x0 = 0x8;

    // 0x180d6fcd8: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v3946;

    // 0x180d6fcf8: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v3966;

    // 0x180d6fd3d: cmp edi, edx
    *(bytes<0>*)<sym> = 0x10;

    // 0x180d6fd56: cmp edx, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d6fd98: cmp edi, 0x30
    *(bytes<0>*)<sym> = 0x8;

    // 0x180d6fdb1: test edx, 0x7ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d6fde6: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint64_t*)0x7fff001fee08 = v4362;

    // 0x180d6fe8f: mov qword ptr [rbp - 0x140], r8
    *(uint8_t*)0x7fff001fecf7 = 0x1f;
    *(uint8_t*)0x7fff001fecf6 = 0x40;
    *(uint8_t*)0x7fff001fecf5 = 0x5;
    *(uint8_t*)0x7fff001fecf4 = 0x58;
    *(uint8_t*)0x7fff001fecf3 = 0x23;
    *(uint8_t*)0x7fff001fecf2 = 0x6d;
    *(uint8_t*)0x7fff001fecf1 = 0x49;
    *(uint64_t*)0x7fff001fecf0 = v4538;

    // 0x180d6fed9: mov qword ptr [rbp - 0xe0], r9
    *(uint8_t*)0x7fff001fed57 = 0x45;
    *(uint8_t*)0x7fff001fed56 = 0x2;
    *(uint8_t*)0x7fff001fed55 = 0x88;
    *(uint8_t*)0x7fff001fed54 = 0x3c;
    *(uint8_t*)0x7fff001fed53 = 0xaf;
    *(uint8_t*)0x7fff001fed52 = 0x1f;
    *(uint8_t*)0x7fff001fed51 = 0x71;
    *(uint64_t*)0x7fff001fed50 = v4629;

    // 0x180d6ff1f: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = 0xed;
    *(uint8_t*)0x7fff001fed5e = 0xe2;
    *(uint8_t*)0x7fff001fed5d = 0xd9;
    *(uint8_t*)0x7fff001fed5c = 0xdc;
    *(uint8_t*)0x7fff001fed5b = 0x87;
    *(uint8_t*)0x7fff001fed5a = 0x85;
    *(uint8_t*)0x7fff001fed59 = 0x46;
    *(uint64_t*)0x7fff001fed58 = v4707;

    // 0x180d6ff2e: mov qword ptr [rbp - 0xe8], r13
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x4;
    *(uint64_t*)0x7fff001fed48 = v4729;

    // 0x180d6ff39: mov qword ptr [rbp - 0x120], r11
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x3;
    *(uint64_t*)0x7fff001fed10 = v4744;

    // 0x180d6ff6e: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v4794;

    // 0x180d6ff8d: mov qword ptr [rbp - 0x88], r10
    *(uint64_t*)0x7fff001feda8 = v4500;

    // 0x180d6ffc8: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = 0x44;
    *(uint8_t*)0x7fff001fed66 = 0xe;
    *(uint8_t*)0x7fff001fed65 = 0xf;
    *(uint8_t*)0x7fff001fed64 = 0xaf;
    *(uint8_t*)0x7fff001fed63 = 0x1a;
    *(uint8_t*)0x7fff001fed62 = 0xcb;
    *(uint8_t*)0x7fff001fed61 = 0x9b;
    *(uint64_t*)0x7fff001fed60 = v4905;

    // 0x180d70001: mov qword ptr [rbp - 0xa8], r12
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v4969;

    // 0x180d7002c: mov qword ptr [rbp - 8], r10
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v5033;

    // 0x180d70060: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = 0x29;
    *(uint8_t*)0x7fff001fee1e = 0x92;
    *(uint8_t*)0x7fff001fee1d = 0xda;
    *(uint8_t*)0x7fff001fee1c = 0x2;
    *(uint8_t*)0x7fff001fee1b = 0x72;
    *(uint8_t*)0x7fff001fee1a = 0x1f;
    *(uint8_t*)0x7fff001fee19 = 0x14;
    *(uint64_t*)0x7fff001fee18 = v5102;

    // 0x180d70196: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x948b2da33912d097;

    // 0x180d70203: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = 0xf2;
    *(uint8_t*)0x7fff001fecfe = 0x20;
    *(uint8_t*)0x7fff001fecfd = 0x98;
    *(uint8_t*)0x7fff001fecfc = 0xe;
    *(uint8_t*)0x7fff001fecfb = 0x14;
    *(uint8_t*)0x7fff001fecfa = 0x11;
    *(uint8_t*)0x7fff001fecf9 = 0x5c;
    *(uint64_t*)0x7fff001fecf8 = v5596;

    // 0x180d7021e: mov qword ptr [rbp - 0x10], rsi
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5507;

    // 0x180d70225: mov qword ptr [rbp - 0x58], r13
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v5366;

    // 0x180d70236: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t312;
    *(uint8_t*)0x7fff001fee06 = t313;
    *(uint8_t*)0x7fff001fee05 = t314;
    *(uint8_t*)0x7fff001fee04 = t315;
    *(uint8_t*)0x7fff001fee03 = t316;
    *(uint8_t*)0x7fff001fee02 = t317;
    *(uint8_t*)0x7fff001fee01 = t318;
    *(uint64_t*)0x7fff001fee00 = v5668;

    // 0x180d7026c: mov qword ptr [rbp - 0xf0], rsi
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v5722;

    // 0x180d7029c: mov qword ptr [rbp - 0x70], rsi
    *(uint8_t*)0x7fff001fedc7 = t319;
    *(uint8_t*)0x7fff001fedc6 = t320;
    *(uint8_t*)0x7fff001fedc5 = t321;
    *(uint8_t*)0x7fff001fedc4 = t322;
    *(uint8_t*)0x7fff001fedc3 = t323;
    *(uint8_t*)0x7fff001fedc2 = t324;
    *(uint8_t*)0x7fff001fedc1 = t325;
    *(uint64_t*)0x7fff001fedc0 = v5792;

    // 0x180d702d9: mov edx, ecx
    *(bytes<0>*)<sym> = t326;

    // 0x180d70302: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t327;
    *(uint8_t*)0x7fff001fedce = t328;
    *(uint8_t*)0x7fff001fedcd = t329;
    *(uint8_t*)0x7fff001fedcc = t330;
    *(uint8_t*)0x7fff001fedcb = t331;
    *(uint8_t*)0x7fff001fedca = t332;
    *(uint8_t*)0x7fff001fedc9 = t333;
    *(uint64_t*)0x7fff001fedc8 = v5907;

    // 0x180d7034e: mov qword ptr [rbp - 0xa0], rsi
    *(uint8_t*)0x7fff001fed97 = t334;
    *(uint8_t*)0x7fff001fed96 = t335;
    *(uint8_t*)0x7fff001fed95 = t336;
    *(uint8_t*)0x7fff001fed94 = t337;
    *(uint8_t*)0x7fff001fed93 = t338;
    *(uint8_t*)0x7fff001fed92 = t339;
    *(uint8_t*)0x7fff001fed91 = t340;
    *(uint64_t*)0x7fff001fed90 = v6001;

    // 0x180d70374: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t341;
    *(uint8_t*)0x7fff001fedfe = t342;
    *(uint8_t*)0x7fff001fedfd = t343;
    *(uint8_t*)0x7fff001fedfc = t344;
    *(uint8_t*)0x7fff001fedfb = t345;
    *(uint8_t*)0x7fff001fedfa = t346;
    *(uint8_t*)0x7fff001fedf9 = t347;
    *(uint64_t*)0x7fff001fedf8 = v6067;

    // 0x180d70397: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t348;
    *(uint8_t*)0x7fff001fedb6 = t349;
    *(uint8_t*)0x7fff001fedb5 = t350;
    *(uint8_t*)0x7fff001fedb4 = t351;
    *(uint8_t*)0x7fff001fedb3 = t352;
    *(uint8_t*)0x7fff001fedb2 = t353;
    *(uint8_t*)0x7fff001fedb1 = t354;
    *(uint64_t*)0x7fff001fedb0 = v6106;

    // 0x180d7043b: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t355;
    *(uint8_t*)0x7fff001fedd6 = t356;
    *(uint8_t*)0x7fff001fedd5 = t357;
    *(uint8_t*)0x7fff001fedd4 = t358;
    *(uint8_t*)0x7fff001fedd3 = t359;
    *(uint8_t*)0x7fff001fedd2 = t360;
    *(uint8_t*)0x7fff001fedd1 = t361;
    *(uint64_t*)0x7fff001fedd0 = v6295;

    // 0x180d70463: mov qword ptr [rbp - 0x100], r13
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v5729;

    // 0x180d704a8: mov qword ptr [rbp - 0xf8], r12
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v5666;

    // 0x180d704b6: mov qword ptr [rbp - 0x20], rsi
    *(uint8_t*)0x7fff001fee17 = t362;
    *(uint8_t*)0x7fff001fee16 = t363;
    *(uint8_t*)0x7fff001fee15 = t364;
    *(uint8_t*)0x7fff001fee14 = t365;
    *(uint8_t*)0x7fff001fee13 = t366;
    *(uint8_t*)0x7fff001fee12 = t367;
    *(uint8_t*)0x7fff001fee11 = t368;
    *(uint64_t*)0x7fff001fee10 = v6455;

    // 0x180d704e5: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t369;
    *(uint8_t*)0x7fff001fede6 = t370;
    *(uint8_t*)0x7fff001fede5 = t371;
    *(uint8_t*)0x7fff001fede4 = t372;
    *(uint8_t*)0x7fff001fede3 = t373;
    *(uint8_t*)0x7fff001fede2 = t374;
    *(uint8_t*)0x7fff001fede1 = t375;
    *(uint64_t*)0x7fff001fede0 = v6536;

    // 0x180d70539: cmp ecx, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d7054e: movups xmmword ptr [r14 + r9], xmm0
    *(uint8_t*)0x7fff001ff02f = 0x0;
    *(uint8_t*)0x7fff001ff02e = 0x0;
    *(uint8_t*)0x7fff001ff02d = 0x0;
    *(uint8_t*)0x7fff001ff02c = 0x0;
    *(uint8_t*)0x7fff001ff02b = 0x0;
    *(uint8_t*)0x7fff001ff02a = 0x0;
    *(uint8_t*)0x7fff001ff029 = 0x0;
    *(uint8_t*)0x7fff001ff028 = 0x0;
    *(uint8_t*)0x7fff001ff027 = 0x0;
    *(uint8_t*)0x7fff001ff026 = 0x0;
    *(uint8_t*)0x7fff001ff025 = 0x0;
    *(uint8_t*)0x7fff001ff024 = 0x0;
    *(uint8_t*)0x7fff001ff023 = 0x0;
    *(uint8_t*)0x7fff001ff022 = 0x0;
    *(uint8_t*)0x7fff001ff021 = 0x0;
    *(uint128_t*)0x7fff001ff020 = 0x0;

    // 0x180d70553: cmp r8d, ebx
    *(bytes<0>*)<sym> = 0x12a11c48;

    // 0x180d70586: cmp ebx, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d7058f: test edi, 0x1fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d705a2: cmp eax, edx
    *(bytes<0>*)<sym> = 0x19c4ada9;

    // 0x180d70620: cmp r14d, edi
    *(bytes<0>*)<sym> = 0x7e63688;

    // 0x180d70644: cmp r11d, edi
    *(bytes<0>*)<sym> = 0xd5daea9;

    // 0x180d7064a: test esi, 0x1fffffff
    *(bytes<0>*)<sym> = 0xd5daea9;

    // 0x180d70669: mov qword ptr [rbp - 0x48], r14
    *(uint8_t*)0x7fff001fedef = 0xff;
    *(uint8_t*)0x7fff001fedee = 0xef;
    *(uint8_t*)0x7fff001feded = 0x1f;
    *(uint8_t*)0x7fff001fedec = 0x74;
    *(uint8_t*)0x7fff001fedeb = 0xf5;
    *(uint8_t*)0x7fff001fedea = 0x99;
    *(uint8_t*)0x7fff001fede9 = 0x6f;
    *(uint64_t*)0x7fff001fede8 = v7118;

    // 0x180d706ae: mov qword ptr [rbp - 0x88], r11
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x10;
    *(uint8_t*)0x7fff001fedad = 0xe0;
    *(uint8_t*)0x7fff001fedac = 0x8b;
    *(uint8_t*)0x7fff001fedab = 0xa;
    *(uint8_t*)0x7fff001fedaa = 0x66;
    *(uint8_t*)0x7fff001feda9 = 0x90;
    *(uint64_t*)0x7fff001feda8 = v7193;

    // 0x180d706e1: lea r8d, [r10 + rdx]
    *(bytes<0>*)<sym> = t376;

    // 0x180d706ef: lea esi, [r8 + rax]
    *(bytes<0>*)<sym> = t377;

    // 0x180d706f3: and r8d, eax
    *(bytes<0>*)<sym> = t378;

    // 0x180d706f9: add r8d, r8d
    *(bytes<0>*)<sym> = t379;

    // 0x180d706ff: sub esi, r8d
    *(bytes<0>*)<sym> = t380;

    // 0x180d7070b: and edi, eax
    *(bytes<0>*)<sym> = t381;

    // 0x180d7070d: and r14d, eax
    *(bytes<0>*)<sym> = t382;

    // 0x180d70710: and esi, eax
    *(bytes<0>*)<sym> = t383;

    // 0x180d70735: cmp ebx, edi
    *(bytes<0>*)<sym> = t384;

    // 0x180d7073d: cmp edi, r14d
    *(bytes<0>*)<sym> = t385;

    // 0x180d70743: mov dword ptr [rbp - 0x40], ecx
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint32_t*)0x7fff001fedf0 = t386;

    // 0x180d70746: add r10d, r12d
    *(bytes<0>*)<sym> = t387;

    // 0x180d70753: shr edi, 0x1a
    *(bytes<0>*)<sym> = t388;

    // 0x180d70756: lea edi, [rdi + r13*2]
    *(bytes<0>*)<sym> = t389;

    // 0x180d7075a: and edi, ebx
    *(bytes<0>*)<sym> = t390;

    // 0x180d7075c: add r8d, ecx
    *(bytes<0>*)<sym> = t391;

    // 0x180d7075f: lea eax, [r8 + r13]
    *(bytes<0>*)<sym> = t392;

    // 0x180d7076a: and ebx, ecx
    *(bytes<0>*)<sym> = t393;

    // 0x180d7076c: and r13d, ecx
    *(bytes<0>*)<sym> = t394;

    // 0x180d70777: cmp esi, r14d
    *(bytes<0>*)<sym> = t395;

    // 0x180d7077d: mov dword ptr [rbp - 0x28], ecx
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint32_t*)0x7fff001fee08 = t396;

    // 0x180d70780: add edi, ecx
    *(bytes<0>*)<sym> = t397;

    // 0x180d70782: sub eax, edi
    *(bytes<0>*)<sym> = t398;

    // 0x180d70784: and r11d, eax
    *(bytes<0>*)<sym> = t399;

    // 0x180d707aa: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t400;
    *(uint8_t*)0x7fff001fedbe = t401;
    *(uint8_t*)0x7fff001fedbd = t402;
    *(uint8_t*)0x7fff001fedbc = t403;
    *(uint8_t*)0x7fff001fedbb = t404;
    *(uint8_t*)0x7fff001fedba = t405;
    *(uint8_t*)0x7fff001fedb9 = t406;
    *(uint64_t*)0x7fff001fedb8 = v7598;

    // 0x180d707bb: cmp r15d, r13d
    *(bytes<0>*)<sym> = t407;

    // 0x180d707c4: test r10d, 0x7ffffff
    *(bytes<0>*)<sym> = t394;

    // 0x180d707cf: and r15d, r12d
    *(bytes<0>*)<sym> = t408;

    // 0x180d707d2: or r15d, eax
    *(bytes<0>*)<sym> = t409;

    // 0x180d707d8: test r8d, 0x7ffffff
    *(bytes<0>*)<sym> = t410;

    // 0x180d707e3: and r9d, dword ptr [rbp - 0x40]
    *(bytes<0>*)<sym> = t411;

    // 0x180d707e9: cmp r13d, ebx
    *(bytes<0>*)<sym> = t412;

    // 0x180d707ef: or eax, r9d
    *(bytes<0>*)<sym> = t413;

    // 0x180d707f2: add edx, ecx
    *(bytes<0>*)<sym> = t414;

    // 0x180d707f4: add edx, r15d
    *(bytes<0>*)<sym> = t415;

    // 0x180d70801: shr r13d, 0x1a
    *(bytes<0>*)<sym> = t416;

    // 0x180d70805: lea r9d, [r13 + rdx*2]
    *(bytes<0>*)<sym> = t417;

    // 0x180d7080a: and r9d, r8d
    *(bytes<0>*)<sym> = t418;

    // 0x180d70810: cmp r14d, ebx
    *(bytes<0>*)<sym> = t419;

    // 0x180d70821: mov qword ptr [r12], r11
    *(uint8_t*)0x7fff001fee47 = 0xf2;
    *(uint8_t*)0x7fff001fee46 = 0x20;
    *(uint8_t*)0x7fff001fee45 = 0x98;
    *(uint8_t*)0x7fff001fee44 = 0xe;
    *(uint8_t*)0x7fff001fee43 = 0x14;
    *(uint8_t*)0x7fff001fee42 = 0x11;
    *(uint8_t*)0x7fff001fee41 = 0x5c;
    *(uint64_t*)0x7fff001fee40 = v7788;

    // 0x180d70829: mov qword ptr [r12 + 8], rbx
    *(uint8_t*)0x7fff001fee4f = t420;
    *(uint8_t*)0x7fff001fee4e = t421;
    *(uint8_t*)0x7fff001fee4d = t422;
    *(uint8_t*)0x7fff001fee4c = t423;
    *(uint8_t*)0x7fff001fee4b = t424;
    *(uint8_t*)0x7fff001fee4a = t425;
    *(uint8_t*)0x7fff001fee49 = t426;
    *(uint64_t*)0x7fff001fee48 = v7801;

    // 0x180d70832: mov qword ptr [r12 + 0x38], rbx
    *(uint8_t*)0x7fff001fee7f = t427;
    *(uint8_t*)0x7fff001fee7e = t428;
    *(uint8_t*)0x7fff001fee7d = t429;
    *(uint8_t*)0x7fff001fee7c = t430;
    *(uint8_t*)0x7fff001fee7b = t431;
    *(uint8_t*)0x7fff001fee7a = t432;
    *(uint8_t*)0x7fff001fee79 = t433;
    *(uint64_t*)0x7fff001fee78 = v7814;

    // 0x180d7083b: mov qword ptr [r12 + 0x78], rbx
    *(uint8_t*)0x7fff001feebf = t434;
    *(uint8_t*)0x7fff001feebe = t435;
    *(uint8_t*)0x7fff001feebd = t436;
    *(uint8_t*)0x7fff001feebc = t437;
    *(uint8_t*)0x7fff001feebb = t438;
    *(uint8_t*)0x7fff001feeba = t439;
    *(uint8_t*)0x7fff001feeb9 = t440;
    *(uint64_t*)0x7fff001feeb8 = v7827;

    // 0x180d70847: mov qword ptr [r12 + 0x80], rbx
    *(uint8_t*)0x7fff001feec7 = t441;
    *(uint8_t*)0x7fff001feec6 = t442;
    *(uint8_t*)0x7fff001feec5 = t443;
    *(uint8_t*)0x7fff001feec4 = t444;
    *(uint8_t*)0x7fff001feec3 = t445;
    *(uint8_t*)0x7fff001feec2 = t446;
    *(uint8_t*)0x7fff001feec1 = t447;
    *(uint64_t*)0x7fff001feec0 = v7840;

    // 0x180d70853: mov qword ptr [r12 + 0xb8], rbx
    *(uint8_t*)0x7fff001feeff = t448;
    *(uint8_t*)0x7fff001feefe = t449;
    *(uint8_t*)0x7fff001feefd = t450;
    *(uint8_t*)0x7fff001feefc = t451;
    *(uint8_t*)0x7fff001feefb = t452;
    *(uint8_t*)0x7fff001feefa = t453;
    *(uint8_t*)0x7fff001feef9 = t454;
    *(uint64_t*)0x7fff001feef8 = v7853;

    // 0x180d7085f: mov qword ptr [r12 + 0xc8], rbx
    *(uint8_t*)0x7fff001fef0f = t455;
    *(uint8_t*)0x7fff001fef0e = t456;
    *(uint8_t*)0x7fff001fef0d = t457;
    *(uint8_t*)0x7fff001fef0c = t458;
    *(uint8_t*)0x7fff001fef0b = t459;
    *(uint8_t*)0x7fff001fef0a = t460;
    *(uint8_t*)0x7fff001fef09 = t461;
    *(uint64_t*)0x7fff001fef08 = v7866;

    // 0x180d7086b: mov qword ptr [r12 + 0xf0], rbx
    *(uint8_t*)0x7fff001fef37 = t462;
    *(uint8_t*)0x7fff001fef36 = t463;
    *(uint8_t*)0x7fff001fef35 = t464;
    *(uint8_t*)0x7fff001fef34 = t465;
    *(uint8_t*)0x7fff001fef33 = t466;
    *(uint8_t*)0x7fff001fef32 = t467;
    *(uint8_t*)0x7fff001fef31 = t468;
    *(uint64_t*)0x7fff001fef30 = v7879;

    // 0x180d70877: mov qword ptr [r12 + 0x120], rbx
    *(uint8_t*)0x7fff001fef67 = t469;
    *(uint8_t*)0x7fff001fef66 = t470;
    *(uint8_t*)0x7fff001fef65 = t471;
    *(uint8_t*)0x7fff001fef64 = t472;
    *(uint8_t*)0x7fff001fef63 = t473;
    *(uint8_t*)0x7fff001fef62 = t474;
    *(uint8_t*)0x7fff001fef61 = t475;
    *(uint64_t*)0x7fff001fef60 = v7892;

    // 0x180d70887: mov qword ptr [r12 + 0x138], rbx
    *(uint8_t*)0x7fff001fef7f = t476;
    *(uint8_t*)0x7fff001fef7e = t477;
    *(uint8_t*)0x7fff001fef7d = t478;
    *(uint8_t*)0x7fff001fef7c = t479;
    *(uint8_t*)0x7fff001fef7b = t480;
    *(uint8_t*)0x7fff001fef7a = t481;
    *(uint8_t*)0x7fff001fef79 = t482;
    *(uint64_t*)0x7fff001fef78 = v7907;

    // 0x180d70891: test edi, 0x7ffffff
    *(bytes<0>*)<sym> = t483;

    // 0x180d7089a: and ebx, dword ptr [rbp - 0x28]
    *(bytes<0>*)<sym> = t484;

    // 0x180d7089d: or ebx, r8d
    *(bytes<0>*)<sym> = t485;

    // 0x180d708a0: add ebx, r9d
    *(bytes<0>*)<sym> = t486;

    // 0x180d708a3: add edx, dword ptr [rbp - 0x78]
    *(bytes<0>*)<sym> = t487;

    // 0x180d708a6: add edx, eax
    *(bytes<0>*)<sym> = t488;

    // 0x180d708a8: sub edx, ebx
    *(bytes<0>*)<sym> = t489;

    // 0x180d708e0: mov qword ptr [r12 + 0x170], rsi
    *(uint8_t*)0x7fff001fefb7 = t490;
    *(uint8_t*)0x7fff001fefb6 = t491;
    *(uint8_t*)0x7fff001fefb5 = t492;
    *(uint8_t*)0x7fff001fefb4 = t493;
    *(uint8_t*)0x7fff001fefb3 = t494;
    *(uint8_t*)0x7fff001fefb2 = t495;
    *(uint8_t*)0x7fff001fefb1 = t496;
    *(uint64_t*)0x7fff001fefb0 = v8045;

    // 0x180d7092f: mov qword ptr [r12 + 0x178], rcx
    *(uint8_t*)0x7fff001fefbf = t497;
    *(uint8_t*)0x7fff001fefbe = t498;
    *(uint8_t*)0x7fff001fefbd = t499;
    *(uint8_t*)0x7fff001fefbc = t500;
    *(uint8_t*)0x7fff001fefbb = t501;
    *(uint8_t*)0x7fff001fefba = t502;
    *(uint8_t*)0x7fff001fefb9 = t503;
    *(uint64_t*)0x7fff001fefb8 = v8146;

    // 0x180d70982: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = 0xbe;
    *(uint8_t*)0x7fff001fefde = 0xf6;
    *(uint8_t*)0x7fff001fefdd = 0xd9;
    *(uint8_t*)0x7fff001fefdc = 0x26;
    *(uint8_t*)0x7fff001fefdb = 0x1c;
    *(uint8_t*)0x7fff001fefda = 0xfd;
    *(uint8_t*)0x7fff001fefd9 = 0xa2;
    *(uint64_t*)0x7fff001fefd8 = v8223;

    // 0x1803d5af0: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3d;
    *(uint8_t*)0x7fff001fee39 = 0x5a;
    *(uint64_t*)0x7fff001fee38 = 0x1803d5af5;

    // 0x1803d5afd: call rax
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3d;
    *(uint8_t*)0x7fff001feff9 = 0x5a;
    *(uint64_t*)0x7fff001feff8 = 0x1803d5aff;

    // 0x0: or byte ptr [rax], al
    *(uint8_t*)0x0 = t504;
    *(uint8_t*)0x0 = t504;

    // 0x2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t505;
    *(uint8_t*)0x0 = t505;

    // 0x4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t506;
    *(uint8_t*)0x0 = t506;

    // 0x6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t507;
    *(uint8_t*)0x0 = t507;

    // 0x8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t508;
    *(uint8_t*)0x0 = t508;

    // 0xa: add byte ptr [rax], al
    *(uint8_t*)0x0 = t509;
    *(uint8_t*)0x0 = t509;

    // 0xc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t510;
    *(uint8_t*)0x0 = t510;

    // 0xe: add byte ptr [rax], al
    *(uint8_t*)0x0 = t511;
    *(uint8_t*)0x0 = t511;

    // 0x10: add byte ptr [rax], al
    *(uint8_t*)0x0 = t512;
    *(uint8_t*)0x0 = t512;

    // 0x12: add byte ptr [rax], al
    *(uint8_t*)0x0 = t513;
    *(uint8_t*)0x0 = t513;

    // 0x14: add byte ptr [rax], al
    *(uint8_t*)0x0 = t514;
    *(uint8_t*)0x0 = t514;

    // 0x16: add byte ptr [rax], al
    *(uint8_t*)0x0 = t515;
    *(uint8_t*)0x0 = t515;

    // 0x18: add byte ptr [rax], al
    *(uint8_t*)0x0 = t516;
    *(uint8_t*)0x0 = t516;

    // 0x1a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t517;
    *(uint8_t*)0x0 = t517;

    // 0x1c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t518;
    *(uint8_t*)0x0 = t518;

    // 0x1e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t519;
    *(uint8_t*)0x0 = t519;

    // 0x20: add byte ptr [rax], al
    *(uint8_t*)0x0 = t520;
    *(uint8_t*)0x0 = t520;

    // 0x22: add byte ptr [rax], al
    *(uint8_t*)0x0 = t521;
    *(uint8_t*)0x0 = t521;

    // 0x24: add byte ptr [rax], al
    *(uint8_t*)0x0 = t522;
    *(uint8_t*)0x0 = t522;

    // 0x26: add byte ptr [rax], al
    *(uint8_t*)0x0 = t523;
    *(uint8_t*)0x0 = t523;

    // 0x28: add byte ptr [rax], al
    *(uint8_t*)0x0 = t524;
    *(uint8_t*)0x0 = t524;

    // 0x2a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t525;
    *(uint8_t*)0x0 = t525;

    // 0x2c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t526;
    *(uint8_t*)0x0 = t526;

    // 0x2e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t527;
    *(uint8_t*)0x0 = t527;

    // 0x30: add byte ptr [rax], al
    *(uint8_t*)0x0 = t528;
    *(uint8_t*)0x0 = t528;

    // 0x32: add byte ptr [rax], al
    *(uint8_t*)0x0 = t529;
    *(uint8_t*)0x0 = t529;

    // 0x34: add byte ptr [rax], al
    *(uint8_t*)0x0 = t530;
    *(uint8_t*)0x0 = t530;

    // 0x36: add byte ptr [rax], al
    *(uint8_t*)0x0 = t531;
    *(uint8_t*)0x0 = t531;

    // 0x38: add byte ptr [rax], al
    *(uint8_t*)0x0 = t532;
    *(uint8_t*)0x0 = t532;

    // 0x3a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t533;
    *(uint8_t*)0x0 = t533;

    // 0x3c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t534;
    *(uint8_t*)0x0 = t534;

    // 0x3e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t535;
    *(uint8_t*)0x0 = t535;

    // 0x40: add byte ptr [rax], al
    *(uint8_t*)0x0 = t536;
    *(uint8_t*)0x0 = t536;

    // 0x42: add byte ptr [rax], al
    *(uint8_t*)0x0 = t537;
    *(uint8_t*)0x0 = t537;

    // 0x44: add byte ptr [rax], al
    *(uint8_t*)0x0 = t538;
    *(uint8_t*)0x0 = t538;

    // 0x46: add byte ptr [rax], al
    *(uint8_t*)0x0 = t539;
    *(uint8_t*)0x0 = t539;

    // 0x48: add byte ptr [rax], al
    *(uint8_t*)0x0 = t540;
    *(uint8_t*)0x0 = t540;

    // 0x4a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t541;
    *(uint8_t*)0x0 = t541;

    // 0x4c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t542;
    *(uint8_t*)0x0 = t542;

    // 0x4e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t543;
    *(uint8_t*)0x0 = t543;

    // 0x50: add byte ptr [rax], al
    *(uint8_t*)0x0 = t544;
    *(uint8_t*)0x0 = t544;

    // 0x52: add byte ptr [rax], al
    *(uint8_t*)0x0 = t545;
    *(uint8_t*)0x0 = t545;
```
