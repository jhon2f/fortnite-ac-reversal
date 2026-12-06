# Devirtualized pseudocode — chain bdll_1803a4879

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803a4879` |
| seed | `0x5f8dc397f53f2677` |
| insns_emulated | `3695` |
| expected_insns | `1227` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xae0cea6c12c98801` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1204 |
| raw mem_writes | 6216 |
| stmts after lifting | 2800 |
| constant-only writes before fold | 1589 |
| constant-only writes after fold  | 1589 |
| byte-stores coalesced | 147 |
| stmts killed by DCE | 922 |
| CSE duplicate RHS avoided | 51 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.54 |

## Final register state (meta.final_regs)

```
   rax = 0xae0cea6c12c975a1
   rcx = 0x8dfb0b41af9b2578
   rdx = 0xc17352012139089e
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0xae0cea6c12c98803
```

## CSE common sub-expressions

```
    t1 = (v4353 - v4305)
    t2 = (v4363 - v4349)
    t3 = (v4589 + v4355)
    t4 = (v4596 - v4604)
    t5 = (v4635 + v4627)
    t6 = (v6065 ^ v6061)
    t7 = (v6067 * v6061)
    t8 = (v6095 >> 0x3c)
    t9 = (v6118 >> 0x20)
   t10 = zext<?>(v6127)
   t11 = (v6120 >> (zext<64>(extract<7:0>(v6099)) & 0x3f))
   t12 = (v6151 ^ v6149)
   t13 = (v6153 * v6149)
   t14 = (v6164 >> 0x3c)
   t15 = (v6130 ^ v6074)
   t16 = (v6192 >> 0x20)
   t17 = zext<?>(v6201)
   t18 = (v6194 >> (zext<64>(extract<7:0>(v6168)) & 0x3f))
   t19 = (v6185 * v6211)
   t20 = (v6204 ^ v6160)
   t21 = (v6217 * v6149)
   t22 = (v6230 ^ v6228)
   t23 = (v6232 * v6228)
   t24 = (v6243 >> 0x3c)
   t25 = (v6213 ^ v6224)
   t26 = (v6261 >> 0x20)
   t27 = zext<?>(v6270)
   t28 = (v6263 >> (zext<64>(extract<7:0>(v6247)) & 0x3f))
   t29 = (v6280 ^ v6254)
   t30 = (v6273 ^ v6239)
   t31 = (v6289 * v6228)
   t32 = (v6296 ^ v6224)
   t33 = (v6307 ^ v6300)
   t34 = (v6309 | v6282)
   t35 = concat(0x0, ((v6349 == 1) ? 0x1 : 0x0))
   t36 = (v6361 ^ v6359)
   t37 = (v6363 * v6359)
   t38 = (v6374 >> 0x3c)
   t39 = (v6408 >> 0x20)
   t40 = zext<?>(v6417)
   t41 = (v6410 >> (zext<64>(extract<7:0>(v6378)) & 0x3f))
   t42 = (v6420 ^ v6370)
   t43 = (v6427 * v6359)
   t44 = concat(0x0, (((v6349 == 1) ? 0x1 : 0x0) & 0x1))
   t45 = (v6434 ^ v6224)
   t46 = concat(0x0, ((v6467 == 1) ? 0x1 : 0x0))
   t47 = (v6475 ^ v6473)
   t48 = (v6477 * v6473)
   t49 = (v6488 >> 0x3c)
   t50 = (v6516 >> 0x20)
   t51 = zext<?>(v6525)
   t52 = (v6518 >> (zext<64>(extract<7:0>(v6492)) & 0x3f))
   t53 = (v6528 ^ v6484)
   t54 = (v6561 * v6473)
   t55 = (v6568 ^ v6224)
   t56 = (v6590 - v5993)
   t57 = (v6592 - v6057)
   t58 = (v6608 - v6340)
   t59 = (v6624 + v6616)
   t60 = zext<?>(v6635)
   t61 = zext<?>(v6638)
   t62 = (v6626 * v6639)
   t63 = (v6680 + v6688)
   t64 = (v6743 | v6758)
   t65 = (v6736 | v6760)
   t66 = (v6805 * v6787)
   t67 = (v6811 + v6807)
   t68 = (v6872 - v6904)
   t69 = (v6935 * v6870)
   t70 = (v6954 - v6900)
   t71 = (v6906 + v6931)
   t72 = (v6962 - v6931)
   t73 = (v6978 * v6745)
   t74 = (v6986 + v6970)
   t75 = (v7038 * v7040)
   t76 = (v7042 + v7058)
   t77 = (v7066 - v7020)
   t78 = (v7058 + v7040)
   t79 = (v7177 - v7191)
   t80 = (v7193 - v7187)
   t81 = (v7326 * v6639)
   t82 = (v7407 >> 0x39)
   t83 = (v7376 + v7384)
   t84 = (v7435 * v7437)
   t85 = (v7437 - v7409)
   t86 = (v7409 + v7453)
   t87 = (v7439 - v7457)
   t88 = (v7443 - v7479)
   t89 = zext<?>(v7503)
   t90 = zext<?>(v7506)
   t91 = zext<?>(v7523)
   t92 = (v7526 * v7405)
   t93 = (v7137 - v7473)
   t94 = (v7574 + v7570)
   t95 = (v7487 - v7570)
   t96 = zext<?>(v7628)
   t97 = zext<?>(v7633)
   t98 = zext<?>(v7641)
   t99 = zext<?>(v7650)
  t100 = zext<?>(v7653)
  t101 = zext<?>(v7662)
  t102 = (v7670 >> 0x19)
  t103 = (v7679 >> 0x18)
  t104 = zext<?>(v7688)
  t105 = concat(0x0, ((v7705 == 1) ? 0x1 : 0x0))
  t106 = concat(0x0, (((~(v7722) & ~(v7726)) == 1) ? 0x1 : 0x0))
  t107 = zext<?>(v7730)
  t108 = zext<?>(v7741)
  t109 = zext<?>(v7746)
  t110 = zext<?>(v7754)
  t111 = zext<?>(v7763)
  t112 = zext<?>(v7772)
  t113 = (v7764 << 0x19)
  t114 = (v7663 | v7780)
  t115 = (v7794 >> 0x32)
  t116 = (v7501 >> 0x31)
  t117 = zext<?>(v7810)
  t118 = concat(0x0, ((v7827 == 1) ? 0x1 : 0x0))
  t119 = concat(0x0, ((v7847 == 1) ? 0x1 : 0x0))
  t120 = zext<?>(v7851)
  t121 = zext<?>(v7859)
  t122 = zext<?>(v7867)
  t123 = zext<?>(v7875)
  t124 = concat(0x0, ((v7896 == 1) ? 0x1 : 0x0))
  t125 = zext<?>(v7900)
  t126 = concat(0x0, (((~(v7917) & ~(v7921)) == 1) ? 0x1 : 0x0))
  t127 = zext<?>(v7925)
  t128 = zext<?>(v7933)
  t129 = zext<?>(v7942)
  t130 = zext<?>(v7951)
  t131 = (v7960 & v7787)
  t132 = (v7962 - v7473)
  t133 = zext<?>(v7985)
  t134 = (v7986 << 0x32)
  t135 = (v7977 + v7994)
  t136 = (v8001 - v7570)
  t137 = (v8039 + v8035)
  t138 = (v8027 - v8035)
  t139 = (v8049 * v6639)
  t140 = (v8057 + v8041)
  t141 = (v8069 * v6787)
  t142 = (v8075 + v8071)
  t143 = (v8077 * v2965)
  t144 = (v8108 & v8100)
  t145 = (v8117 * v8119)
  t146 = (v8119 - v8110)
  t147 = (v8110 + v8137)
  t148 = (v8121 - v8141)
  t149 = (v8163 - v8141)
  t150 = (v8125 - v8189)
  t151 = (v8173 + v8209)
  t152 = (v8197 - v8209)
  t153 = (v8221 * v8233)
  t154 = (v8240 + v8213)
  t155 = (v8382 | v8375)
  t156 = (v8396 * v8389)
  t157 = (v8402 + v8398)
  t158 = (v8404 * v3600)
  t159 = (v8535 * v8233)
  t160 = (v8563 + v8543)
  t161 = zext<?>(v8625)
  t162 = (v8731 + v8729)
  t163 = (v8733 * v8623)
  t164 = (v8759 + v8767)
  t165 = (v8916 * v8623)
  t166 = (v8960 + v8924)
  t167 = (v8968 + v6692)
  t168 = (v8984 + v8976)
  t169 = (v9196 * v9194)
  t170 = (v9202 >> 0x20)
  t171 = (v9211 >> 0x3c)
  t172 = (v9204 >> (zext<64>(extract<7:0>(v9213)) & 0x3f))
  t173 = (v9220 ^ v9198)
  t174 = (v9227 * v9194)
  t175 = (v9234 ^ v9036)
  t176 = (v9262 * v9238)
  t177 = (v9268 ^ v9036)
  t178 = (v9270 ^ v9264)
  t179 = (v9284 * v9238)
  t180 = (v9290 ^ v9286)
  t181 = (v9238 * v9192)
  t182 = (v9329 - v9325)
  t183 = extract<63:56>(v2059)
  t184 = extract<55:48>(v2059)
  t185 = extract<47:40>(v2059)
  t186 = extract<39:32>(v2059)
  t187 = extract<31:24>(v2059)
  t188 = extract<23:16>(v2059)
  t189 = extract<15:8>(v2059)
  t190 = extract<63:56>(v2050)
  t191 = extract<55:48>(v2050)
  t192 = extract<47:40>(v2050)
  t193 = extract<39:32>(v2050)
  t194 = extract<31:24>(v2050)
  t195 = extract<23:16>(v2050)
  t196 = extract<15:8>(v2050)
  t197 = extract<63:56>(v2056)
  t198 = extract<55:48>(v2056)
  t199 = extract<47:40>(v2056)
  t200 = extract<39:32>(v2056)
  t201 = extract<31:24>(v2056)
  t202 = extract<23:16>(v2056)
  t203 = extract<15:8>(v2056)
  t204 = extract<63:56>(v2048)
  t205 = extract<55:48>(v2048)
  t206 = extract<47:40>(v2048)
  t207 = extract<39:32>(v2048)
  t208 = extract<31:24>(v2048)
  t209 = extract<23:16>(v2048)
  t210 = extract<15:8>(v2048)
  t211 = extract<63:56>(v2049)
  t212 = extract<55:48>(v2049)
  t213 = extract<47:40>(v2049)
  t214 = extract<39:32>(v2049)
  t215 = extract<31:24>(v2049)
  t216 = extract<23:16>(v2049)
  t217 = extract<15:8>(v2049)
  t218 = extract<63:56>(v2055)
  t219 = extract<55:48>(v2055)
  t220 = extract<47:40>(v2055)
  t221 = extract<39:32>(v2055)
  t222 = extract<31:24>(v2055)
  t223 = extract<23:16>(v2055)
  t224 = extract<15:8>(v2055)
  t225 = extract<63:56>(v2054)
  t226 = extract<55:48>(v2054)
  t227 = extract<47:40>(v2054)
  t228 = extract<39:32>(v2054)
  t229 = extract<31:24>(v2054)
  t230 = extract<23:16>(v2054)
  t231 = extract<15:8>(v2054)
  t232 = extract<63:56>(v2051)
  t233 = extract<55:48>(v2051)
  t234 = extract<47:40>(v2051)
  t235 = extract<39:32>(v2051)
  t236 = extract<31:24>(v2051)
  t237 = extract<23:16>(v2051)
  t238 = extract<15:8>(v2051)
  t239 = extract<63:56>(v2247)
  t240 = extract<55:48>(v2247)
  t241 = extract<47:40>(v2247)
  t242 = extract<39:32>(v2247)
  t243 = extract<31:24>(v2247)
  t244 = extract<23:16>(v2247)
  t245 = extract<15:8>(v2247)
  t246 = extract<63:56>(v2058)
  t247 = extract<55:48>(v2058)
  t248 = extract<47:40>(v2058)
  t249 = extract<39:32>(v2058)
  t250 = extract<31:24>(v2058)
  t251 = extract<23:16>(v2058)
  t252 = extract<15:8>(v2058)
  t253 = extract<63:56>(v2053)
  t254 = extract<55:48>(v2053)
  t255 = extract<47:40>(v2053)
  t256 = extract<39:32>(v2053)
  t257 = extract<31:24>(v2053)
  t258 = extract<23:16>(v2053)
  t259 = extract<15:8>(v2053)
  t260 = extract<63:56>(v2057)
  t261 = extract<55:48>(v2057)
  t262 = extract<47:40>(v2057)
  t263 = extract<39:32>(v2057)
  t264 = extract<31:24>(v2057)
  t265 = extract<23:16>(v2057)
  t266 = extract<15:8>(v2057)
  t267 = extract<63:56>(v3496)
  t268 = extract<55:48>(v3496)
  t269 = extract<47:40>(v3496)
  t270 = extract<39:32>(v3496)
  t271 = extract<31:24>(v3496)
  t272 = extract<23:16>(v3496)
  t273 = extract<15:8>(v3496)
  t274 = extract<63:56>(v3509)
  t275 = extract<55:48>(v3509)
  t276 = extract<47:40>(v3509)
  t277 = extract<39:32>(v3509)
  t278 = extract<31:24>(v3509)
  t279 = extract<23:16>(v3509)
  t280 = extract<15:8>(v3509)
  t281 = extract<63:56>(v3535)
  t282 = extract<55:48>(v3535)
  t283 = extract<47:40>(v3535)
  t284 = extract<39:32>(v3535)
  t285 = extract<31:24>(v3535)
  t286 = extract<23:16>(v3535)
  t287 = extract<15:8>(v3535)
  t288 = extract<63:56>(v3548)
  t289 = extract<55:48>(v3548)
  t290 = extract<47:40>(v3548)
  t291 = extract<39:32>(v3548)
  t292 = extract<31:24>(v3548)
  t293 = extract<23:16>(v3548)
  t294 = extract<15:8>(v3548)
  t295 = extract<63:56>(v3561)
  t296 = extract<55:48>(v3561)
  t297 = extract<47:40>(v3561)
  t298 = extract<39:32>(v3561)
  t299 = extract<31:24>(v3561)
  t300 = extract<23:16>(v3561)
  t301 = extract<15:8>(v3561)
  t302 = extract<63:56>(v3574)
  t303 = extract<55:48>(v3574)
  t304 = extract<47:40>(v3574)
  t305 = extract<39:32>(v3574)
  t306 = extract<31:24>(v3574)
  t307 = extract<23:16>(v3574)
  t308 = extract<15:8>(v3574)
  t309 = extract<63:56>(v3587)
  t310 = extract<55:48>(v3587)
  t311 = extract<47:40>(v3587)
  t312 = extract<39:32>(v3587)
  t313 = extract<31:24>(v3587)
  t314 = extract<23:16>(v3587)
  t315 = extract<15:8>(v3587)
  t316 = extract<63:56>(v3600)
  t317 = extract<55:48>(v3600)
  t318 = extract<47:40>(v3600)
  t319 = extract<39:32>(v3600)
  t320 = extract<31:24>(v3600)
  t321 = extract<23:16>(v3600)
  t322 = extract<15:8>(v3600)
  t323 = extract<63:56>(v3613)
  t324 = extract<55:48>(v3613)
  t325 = extract<47:40>(v3613)
  t326 = extract<39:32>(v3613)
  t327 = extract<31:24>(v3613)
  t328 = extract<23:16>(v3613)
  t329 = extract<15:8>(v3613)
  t330 = extract<63:56>(v4394)
  t331 = extract<55:48>(v4394)
  t332 = extract<47:40>(v4394)
  t333 = extract<39:32>(v4394)
  t334 = extract<31:24>(v4394)
  t335 = extract<23:16>(v4394)
  t336 = extract<15:8>(v4394)
  t337 = extract<63:56>(v4637)
  t338 = extract<55:48>(v4637)
  t339 = extract<47:40>(v4637)
  t340 = extract<39:32>(v4637)
  t341 = extract<31:24>(v4637)
  t342 = extract<23:16>(v4637)
  t343 = extract<15:8>(v4637)
  t344 = extract<63:56>(v5230)
  t345 = extract<55:48>(v5230)
  t346 = extract<47:40>(v5230)
  t347 = extract<39:32>(v5230)
  t348 = extract<31:24>(v5230)
  t349 = extract<23:16>(v5230)
  t350 = extract<15:8>(v5230)
  t351 = extract<31:0>(v6099)
  t352 = extract<31:0>(v6168)
  t353 = extract<31:0>(v6247)
  t354 = extract<31:0>(v6378)
  t355 = (v6445 - v6452)
  t356 = extract<31:0>(v6492)
  t357 = extract<63:56>(v6572)
  t358 = extract<55:48>(v6572)
  t359 = extract<47:40>(v6572)
  t360 = extract<39:32>(v6572)
  t361 = extract<31:24>(v6572)
  t362 = extract<23:16>(v6572)
  t363 = extract<15:8>(v6572)
  t364 = (((v6349 == 1) ? 0x1 : 0x0) & 0x1)
  t365 = zext<?>(v6634)
  t366 = (extract<31:0>(v6471) & v6635)
  t367 = extract<63:56>(v6692)
  t368 = extract<55:48>(v6692)
  t369 = extract<47:40>(v6692)
  t370 = extract<39:32>(v6692)
  t371 = extract<31:24>(v6692)
  t372 = extract<23:16>(v6692)
  t373 = extract<15:8>(v6692)
  t374 = extract<63:56>(v6639)
  t375 = extract<55:48>(v6639)
  t376 = extract<47:40>(v6639)
  t377 = extract<39:32>(v6639)
  t378 = extract<31:24>(v6638)
  t379 = extract<23:16>(v6638)
  t380 = extract<15:8>(v6638)
  t381 = extract<63:56>(v6760)
  t382 = extract<55:48>(v6760)
  t383 = extract<47:40>(v6760)
  t384 = extract<39:32>(v6760)
  t385 = extract<31:24>(v6760)
  t386 = extract<23:16>(v6760)
  t387 = extract<15:8>(v6760)
  t388 = extract<63:56>(v6787)
  t389 = extract<55:48>(v6787)
  t390 = extract<47:40>(v6787)
  t391 = extract<39:32>(v6787)
  t392 = extract<31:24>(v6787)
  t393 = extract<23:16>(v6787)
  t394 = extract<15:8>(v6787)
  t395 = extract<63:56>(v6813)
  t396 = extract<55:48>(v6813)
  t397 = extract<47:40>(v6813)
  t398 = extract<39:32>(v6813)
  t399 = extract<31:24>(v6813)
  t400 = extract<23:16>(v6813)
  t401 = extract<15:8>(v6813)
  t402 = extract<63:56>(v6990)
  t403 = extract<55:48>(v6990)
  t404 = extract<47:40>(v6990)
  t405 = extract<39:32>(v6990)
  t406 = extract<31:24>(v6990)
  t407 = extract<23:16>(v6990)
  t408 = extract<15:8>(v6990)
  t409 = extract<63:56>(v7416)
  t410 = extract<55:48>(v7416)
  t411 = extract<47:40>(v7416)
  t412 = extract<39:32>(v7416)
  t413 = extract<31:24>(v7416)
  t414 = extract<23:16>(v7416)
  t415 = extract<15:8>(v7416)
  t416 = extract<31:0>(v7501)
  t417 = (v7503 & 0xb30ae)
  t418 = extract<31:0>((v7507 * 0x2))
  t419 = extract<63:56>(v7528)
  t420 = extract<55:48>(v7528)
  t421 = extract<47:40>(v7528)
  t422 = extract<39:32>(v7528)
  t423 = extract<31:24>(v7528)
  t424 = extract<23:16>(v7528)
  t425 = extract<15:8>(v7528)
  t426 = extract<63:56>(v7473)
  t427 = extract<55:48>(v7473)
  t428 = extract<47:40>(v7473)
  t429 = extract<39:32>(v7473)
  t430 = extract<31:24>(v7473)
  t431 = extract<23:16>(v7473)
  t432 = extract<15:8>(v7473)
  t433 = extract<63:56>(v7609)
  t434 = extract<55:48>(v7609)
  t435 = extract<47:40>(v7609)
  t436 = extract<39:32>(v7609)
  t437 = extract<31:24>(v7609)
  t438 = extract<23:16>(v7609)
  t439 = extract<15:8>(v7609)
  t440 = extract<31:0>((v7501 + v7499))
  t441 = (v7628 & 0x1ffffff)
  t442 = -(v7523)
  t443 = extract<31:0>((v7501 + v7642))
  t444 = (v7650 + 0xb30ae)
  t445 = (v7653 & 0x1ffffff)
  t446 = (extract<31:0>(v7681) & 0x1b82f6c)
  t447 = (v7633 - 0xb30ae)
  t448 = (v7662 - v7633)
  t449 = (extract<31:0>(v7672) + extract<31:0>(v7711))
  t450 = extract<31:0>((v7731 + v7739))
  t451 = (v7741 & 0x1ffffff)
  t452 = (v7741 - v7688)
  t453 = (v7754 - extract<31:0>(v7728))
  t454 = (0x1ffffff & v7763)
  t455 = (extract<31:0>(v7803) & 0x181d)
  t456 = (v7746 - 0x1dc17b6)
  t457 = (v7730 & 0x1ffffff)
  t458 = (extract<31:0>(v7849) & extract<31:0>(v7711))
  t459 = (v7851 | extract<31:0>(v7833))
  t460 = (v7688 | extract<31:0>(v7728))
  t461 = -(v7867)
  t462 = (v7875 & 0x1ffffff)
  t463 = (extract<31:0>(v7898) & extract<31:0>(v7728))
  t464 = (v7772 - v7746)
  t465 = (extract<31:0>(v7923) | v7900)
  t466 = (v7925 + v7810)
  t467 = (v7859 + extract<31:0>(v7796))
  t468 = (v7942 - v7933)
  t469 = (v7951 + 0xc0e)
  t470 = extract<63:56>(v8288)
  t471 = extract<55:48>(v8288)
  t472 = extract<47:40>(v8288)
  t473 = extract<39:32>(v8288)
  t474 = extract<31:24>(v8288)
  t475 = extract<23:16>(v8288)
  t476 = extract<15:8>(v8288)
  t477 = extract<63:56>(v8301)
  t478 = extract<55:48>(v8301)
  t479 = extract<47:40>(v8301)
  t480 = extract<39:32>(v8301)
  t481 = extract<31:24>(v8301)
  t482 = extract<23:16>(v8301)
  t483 = extract<15:8>(v8301)
  t484 = extract<63:56>(v8314)
  t485 = extract<55:48>(v8314)
  t486 = extract<47:40>(v8314)
  t487 = extract<39:32>(v8314)
  t488 = extract<31:24>(v8314)
  t489 = extract<23:16>(v8314)
  t490 = extract<15:8>(v8314)
  t491 = extract<63:56>(v8327)
  t492 = extract<55:48>(v8327)
  t493 = extract<47:40>(v8327)
  t494 = extract<39:32>(v8327)
  t495 = extract<31:24>(v8327)
  t496 = extract<23:16>(v8327)
  t497 = extract<15:8>(v8327)
  t498 = extract<63:56>(v8061)
  t499 = extract<55:48>(v8061)
  t500 = extract<47:40>(v8061)
  t501 = extract<39:32>(v8061)
  t502 = extract<31:24>(v8061)
  t503 = extract<23:16>(v8061)
  t504 = extract<15:8>(v8061)
  t505 = extract<63:56>(v8085)
  t506 = extract<55:48>(v8085)
  t507 = extract<47:40>(v8085)
  t508 = extract<39:32>(v8085)
  t509 = extract<31:24>(v8085)
  t510 = extract<23:16>(v8085)
  t511 = extract<15:8>(v8085)
  t512 = extract<63:56>(v8244)
  t513 = extract<55:48>(v8244)
  t514 = extract<47:40>(v8244)
  t515 = extract<39:32>(v8244)
  t516 = extract<31:24>(v8244)
  t517 = extract<23:16>(v8244)
  t518 = extract<15:8>(v8244)
  t519 = extract<63:56>(v8412)
  t520 = extract<55:48>(v8412)
  t521 = extract<47:40>(v8412)
  t522 = extract<39:32>(v8412)
  t523 = extract<31:24>(v8412)
  t524 = extract<23:16>(v8412)
  t525 = extract<15:8>(v8412)
  t526 = extract<63:56>(v8571)
  t527 = extract<55:48>(v8571)
  t528 = extract<47:40>(v8571)
  t529 = extract<39:32>(v8571)
  t530 = extract<31:24>(v8571)
  t531 = extract<23:16>(v8571)
  t532 = extract<15:8>(v8571)
  t533 = (0x1 | v6638)
  t534 = extract<63:56>(v8771)
  t535 = extract<55:48>(v8771)
  t536 = extract<47:40>(v8771)
  t537 = extract<39:32>(v8771)
  t538 = extract<31:24>(v8771)
  t539 = extract<23:16>(v8771)
  t540 = extract<15:8>(v8771)
  t541 = extract<63:56>(v9042)
  t542 = extract<55:48>(v9042)
  t543 = extract<47:40>(v9042)
  t544 = extract<39:32>(v9042)
  t545 = extract<31:24>(v9042)
  t546 = extract<23:16>(v9042)
  t547 = extract<15:8>(v9042)
  t548 = extract<63:56>(v9046)
  t549 = extract<55:48>(v9046)
  t550 = extract<47:40>(v9046)
  t551 = extract<39:32>(v9046)
  t552 = extract<31:24>(v9046)
  t553 = extract<23:16>(v9046)
  t554 = extract<15:8>(v9046)
  t555 = extract<63:56>(v9066)
  t556 = extract<55:48>(v9066)
  t557 = extract<47:40>(v9066)
  t558 = extract<39:32>(v9066)
  t559 = extract<31:24>(v9066)
  t560 = extract<23:16>(v9066)
  t561 = extract<15:8>(v9066)
  t562 = extract<63:56>(v9062)
  t563 = extract<55:48>(v9062)
  t564 = extract<47:40>(v9062)
  t565 = extract<39:32>(v9062)
  t566 = extract<31:24>(v9062)
  t567 = extract<23:16>(v9062)
  t568 = extract<15:8>(v9062)
  t569 = extract<63:56>(v9020)
  t570 = extract<55:48>(v9020)
  t571 = extract<47:40>(v9020)
  t572 = extract<39:32>(v9020)
  t573 = extract<31:24>(v9020)
  t574 = extract<23:16>(v9020)
  t575 = extract<15:8>(v9020)
  t576 = extract<63:56>(v9054)
  t577 = extract<55:48>(v9054)
  t578 = extract<47:40>(v9054)
  t579 = extract<39:32>(v9054)
  t580 = extract<31:24>(v9054)
  t581 = extract<23:16>(v9054)
  t582 = extract<15:8>(v9054)
  t583 = extract<7:0>(v9331)
  t584 = (0x2 * extract<7:0>(v9331))
  t585 = (0x3 * extract<7:0>(v9331))
  t586 = (0x4 * extract<7:0>(v9331))
  t587 = (0x5 * extract<7:0>(v9331))
  t588 = (0x6 * extract<7:0>(v9331))
  t589 = (0x7 * extract<7:0>(v9331))
  t590 = (0x8 * extract<7:0>(v9331))
  t591 = (0x9 * extract<7:0>(v9331))
  t592 = (0xa * extract<7:0>(v9331))
  t593 = (0xb * extract<7:0>(v9331))
  t594 = (0xc * extract<7:0>(v9331))
  t595 = (0xd * extract<7:0>(v9331))
  t596 = (0xe * extract<7:0>(v9331))
  t597 = (0xf * extract<7:0>(v9331))
  t598 = (0x10 * extract<7:0>(v9331))
  t599 = (0x11 * extract<7:0>(v9331))
  t600 = (0x12 * extract<7:0>(v9331))
  t601 = (0x13 * extract<7:0>(v9331))
  t602 = (0x14 * extract<7:0>(v9331))
  t603 = (0x15 * extract<7:0>(v9331))
  t604 = (0x16 * extract<7:0>(v9331))
  t605 = (0x17 * extract<7:0>(v9331))
  t606 = (0x18 * extract<7:0>(v9331))
  t607 = (0x19 * extract<7:0>(v9331))
  t608 = (0x1a * extract<7:0>(v9331))
  t609 = (0x1b * extract<7:0>(v9331))
  t610 = (0x1c * extract<7:0>(v9331))
  t611 = (0x1d * extract<7:0>(v9331))
  t612 = (0x1e * extract<7:0>(v9331))
  t613 = (0x1f * extract<7:0>(v9331))
  t614 = (0x20 * extract<7:0>(v9331))
  t615 = (0x21 * extract<7:0>(v9331))
  t616 = (0x22 * extract<7:0>(v9331))
  t617 = (0x23 * extract<7:0>(v9331))
  t618 = (0x24 * extract<7:0>(v9331))
  t619 = (0x25 * extract<7:0>(v9331))
  t620 = (0x26 * extract<7:0>(v9331))
  t621 = (0x27 * extract<7:0>(v9331))
  t622 = (0x28 * extract<7:0>(v9331))
  t623 = (0x29 * extract<7:0>(v9331))
  t624 = (0x2a * extract<7:0>(v9331))
  t625 = (0x2b * extract<7:0>(v9331))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x181378aec: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180559b7f: mov rbp, rsp
    rbp = v2770;

    // 0x180559b89: mov r11, qword ptr [r12 + 0x198]
    r11 = v2731;

    // 0x180559bec: imul rdi, rsi
    rdi = v2882;

    // 0x180559c26: mov rsi, qword ptr [r12 + 0xc0]
    rsi = v2398;

    // 0x180559c40: mov rcx, rdx
    rcx = v2969;

    // 0x180559c56: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2411;

    // 0x180559c74: mov r10, rsi
    r10 = v3048;

    // 0x180559c77: xor r10, r14
    r10 = v3050;

    // 0x180559c8f: mov rdx, r10
    rdx = v3061;

    // 0x180559c9b: mov rdi, r10
    rdi = v3061;

    // 0x180559cb1: mov rbx, rsi
    rbx = v3048;

    // 0x180559cb4: xor rbx, r11
    rbx = v3119;

    // 0x180559cbb: mov rdx, rbx
    rdx = v3130;

    // 0x180559cc4: imul r8, r9
    r8 = v3019;

    // 0x180559ccb: mov r8, rbx
    r8 = v3130;

    // 0x180559ceb: mov r10, rsi
    r10 = v3048;

    // 0x180559cee: xor r10, r9
    r10 = v3193;

    // 0x180559cf5: mov rdx, r10
    rdx = v3204;

    // 0x180559d09: mov r11, r10
    r11 = v3204;

    // 0x180559d43: mov rbx, qword ptr [rbp - 0x48]
    rbx = v2792;

    // 0x180559d81: xor rsi, r14
    rsi = v3360;

    // 0x180559d88: mov rdx, rsi
    rdx = v3369;

    // 0x180559d91: mov r11, rsi
    r11 = v3369;

    // 0x180559dea: mov rdx, qword ptr [r12]
    rdx = v2710;

    // 0x180559df5: mov rdx, qword ptr [r12 + 8]
    rdx = v2059;

    // 0x180559e01: mov rdx, qword ptr [r12 + 0x38]
    rdx = v2050;

    // 0x180559e0d: mov rdx, qword ptr [r12 + 0x50]
    rdx = v2234;

    // 0x180559e19: mov rdx, qword ptr [r12 + 0x78]
    rdx = v2048;

    // 0x180559e25: mov rdx, qword ptr [r12 + 0x80]
    rdx = v2049;

    // 0x180559e34: mov rdx, qword ptr [r12 + 0xb8]
    rdx = v2054;

    // 0x180559e43: mov rdx, qword ptr [r12 + 0xc8]
    rdx = v2051;

    // 0x180559e52: mov rdx, qword ptr [r12 + 0xf0]
    rdx = v2247;

    // 0x180559e61: mov rdx, qword ptr [r12 + 0x120]
    rdx = v2058;

    // 0x180559e70: mov rdx, qword ptr [r12 + 0x138]
    rdx = v2053;

    // 0x180559eca: mov r9, qword ptr [rbp - 0x28]
    r9 = v2969;

    // 0x180559ed1: sub r15, rcx
    r15 = v3695;

    // 0x180559ed8: add r10, rcx
    r10 = v3711;

    // 0x180559edb: mov rax, qword ptr [rbp - 0xd8]
    rax = v2911;

    // 0x180559ee2: or rax, r8
    rax = v3481;

    // 0x180559ee9: imul r15, rax
    r15 = v3703;

    // 0x180559f08: mov r11, rax
    r11 = v3761;

    // 0x180559f0b: xor r11, rdi
    r11 = v3763;

    // 0x180559f12: mov rdx, r11
    rdx = v3774;

    // 0x180559f1f: mov r10, r11
    r10 = v3774;

    // 0x180559f3c: mov r12, rax
    r12 = v3761;

    // 0x180559f3f: xor r12, r15
    r12 = v3809;

    // 0x180559f46: mov rdx, r12
    rdx = v3831;

    // 0x180559f4f: xor r10, r11
    r10 = v3774;

    // 0x180559f56: mov rdi, r12
    rdi = v3831;

    // 0x180559f76: mov r15, rax
    r15 = v3761;

    // 0x180559f79: xor r15, r11
    r15 = v3893;

    // 0x180559f80: mov rdx, r15
    rdx = v3904;

    // 0x180559f96: mov r10, r15
    r10 = v3904;

    // 0x180559fa2: xor r10, r15
    r10 = v3904;

    // 0x180559fee: xor rax, rsi
    rax = v4019;

    // 0x180559ff5: mov rdx, rax
    rdx = v4028;

    // 0x180559ffe: mov r12, rax
    r12 = v4028;

    // 0x18055a036: mov rdi, qword ptr [rbp - 0x10]
    rdi = v3304;

    // 0x18055a042: mov rdx, rcx
    rdx = v4110;

    // 0x18055a048: sub r10, rax
    r10 = v4127;

    // 0x18055a04b: mov r14, qword ptr [rbp - 0x38]
    r14 = v2965;

    // 0x18055a052: add r15, rax
    r15 = v4145;

    // 0x18055a055: mov r11, qword ptr [rbp - 0x20]
    r11 = v3729;

    // 0x18055a059: imul r10, r11
    r10 = v4135;

    // 0x18055a06e: mov r15, rbx
    r15 = v3293;

    // 0x18055a081: mov rbx, rdi
    rbx = v4117;

    // 0x18055a088: mov rdi, rdx
    rdi = v4125;

    // 0x18055a092: sub rax, rcx
    rax = v4217;

    // 0x18055a098: add rsi, rcx
    rsi = v4233;

    // 0x18055a09b: imul rax, r11
    rax = v4225;

    // 0x18055a0b3: mov rcx, rbx
    rcx = v4207;

    // 0x18055a0c6: mov rcx, r14
    rcx = v4143;

    // 0x18055a0c9: mov r10, r14
    r10 = v4143;

    // 0x18055a0ea: mov r14, rdi
    r14 = v4211;

    // 0x18055a0ed: add r11, rdx
    r11 = v4325;

    // 0x18055a0f0: mov r9, qword ptr [rbp - 0x18]
    r9 = v2952;

    // 0x18055a0f4: imul r11, r9
    r11 = v4339;

    // 0x18055a0f8: mov rax, qword ptr [rbp - 0xe0]
    rax = v3600;

    // 0x18055a0ff: sub rax, rsi
    rax = t1;

    // 0x18055a102: mov rdi, rax
    rdi = v4355;

    // 0x18055a105: sub rdi, r11
    rdi = t2;

    // 0x18055a10f: mov r11, rsi
    r11 = v4305;

    // 0x18055a112: imul rdi, r8
    rdi = v4365;

    // 0x18055a14b: mov r12, qword ptr [rbp - 0x98]
    r12 = v3626;

    // 0x18055a152: sub rdi, r12
    rdi = v4420;

    // 0x18055a155: mov r13, qword ptr [rbp - 8]
    r13 = v3639;

    // 0x18055a159: sbb rdx, r13
    rdx = v4441;

    // 0x18055a164: add rdi, r12
    rdi = v4460;

    // 0x18055a185: mov rsi, rbx
    rsi = v4207;

    // 0x18055a1a8: mov rsi, r14
    rsi = v4337;

    // 0x18055a1af: add rcx, rdi
    rcx = v4565;

    // 0x18055a1bf: add rdx, rax
    rdx = t3;

    // 0x18055a1c2: imul rcx, r9
    rcx = v4579;

    // 0x18055a1d0: sub rdx, rcx
    rdx = t4;

    // 0x18055a1dd: add rax, rdx
    rax = t5;

    // 0x18055a1ee: mov r14, r15
    r14 = v4188;

    // 0x18055a21e: imul rdx, r8
    rdx = v4686;

    // 0x18055a222: mov r13, r8
    r13 = v3481;

    // 0x18055a258: mov rdi, rsi
    rdi = v4573;

    // 0x18055a25f: mov r8, qword ptr [rbp - 0x28]
    r8 = v2969;

    // 0x18055a266: sub rax, rcx
    rax = v4780;

    // 0x18055a269: mov r11, r10
    r11 = v4303;

    // 0x18055a26f: add rdx, rcx
    rdx = v4798;

    // 0x18055a272: mov r15, qword ptr [rbp - 0x20]
    r15 = v3729;

    // 0x18055a276: imul rax, r15
    rax = v4788;

    // 0x18055a28e: mov rcx, r14
    rcx = v4658;

    // 0x18055a2ae: mov r10, qword ptr [rbp - 0x58]
    r10 = v3680;

    // 0x18055a2b2: mov r12, r10
    r12 = v4870;

    // 0x18055a2b5: xor r12, r9
    r12 = v4868;

    // 0x18055a2c4: mov rsi, r12
    rsi = v4881;

    // 0x18055a2d3: mov rdi, r12
    rdi = v4881;

    // 0x18055a2df: sub r14, rbx
    r14 = v4913;

    // 0x18055a2e2: mov r8, rbx
    r8 = v4921;

    // 0x18055a2e5: imul r14, r15
    r14 = v4943;

    // 0x18055a2fa: mov rsi, r10
    rsi = v4870;

    // 0x18055a2fd: mov rbx, r10
    rbx = v4870;

    // 0x18055a300: xor rsi, r15
    rsi = v4968;

    // 0x18055a307: mov r14, rsi
    r14 = v4981;

    // 0x18055a31f: mov r10, rcx
    r10 = v5006;

    // 0x18055a326: mov rax, rsi
    rax = v4981;

    // 0x18055a333: xor rdi, r12
    rdi = v4881;

    // 0x18055a347: mov r14, rbx
    r14 = v4972;

    // 0x18055a34a: mov r11, rbx
    r11 = v4972;

    // 0x18055a34d: xor r14, r9
    r14 = v5063;

    // 0x18055a354: mov rsi, r14
    rsi = v5076;

    // 0x18055a363: mov r12, r14
    r12 = v5076;

    // 0x18055a37c: xor r12, r14
    r12 = v5076;

    // 0x18055a389: mov r14, r11
    r14 = v5067;

    // 0x18055a38c: xor r14, rdi
    r14 = v5137;

    // 0x18055a393: mov rsi, r14
    rsi = v5148;

    // 0x18055a3a2: mov r9, r14
    r9 = v5148;

    // 0x18055a3d2: mov rdi, qword ptr [rbp - 8]
    rdi = v4637;

    // 0x18055a3d6: imul rdi, r13
    rdi = v5228;

    // 0x18055a3de: mov r15, qword ptr [rbp - 0x48]
    r15 = v2792;

    // 0x18055a3f7: add r8, r10
    r8 = v5014;

    // 0x18055a411: mov r14, r11
    r14 = v5067;

    // 0x18055a414: xor r14, r9
    r14 = v5306;

    // 0x18055a41b: mov rsi, r14
    rsi = v5317;

    // 0x18055a423: mov rdx, r14
    rdx = v5317;

    // 0x18055a42f: xor rdx, r14
    rdx = v5317;

    // 0x18055a457: mov r8, qword ptr [rbp - 0xd0]
    r8 = v3027;

    // 0x18055a45e: mov r12, r8
    r12 = v5389;

    // 0x18055a461: xor r12, r10
    r12 = v5387;

    // 0x18055a471: mov rsi, r12
    rsi = v5400;

    // 0x18055a479: mov rax, r12
    rax = v5400;

    // 0x18055a48f: mov r9, r8
    r9 = v5389;

    // 0x18055a492: mov r13, r8
    r13 = v5389;

    // 0x18055a495: xor r9, r14
    r9 = v5450;

    // 0x18055a49c: mov r8, r9
    r8 = v5463;

    // 0x18055a4ae: mov rsi, r9
    rsi = v5463;

    // 0x18055a4bb: xor rax, r12
    rax = v5400;

    // 0x18055a4c2: xor rsi, r9
    rsi = v5463;

    // 0x18055a4d0: mov r11, qword ptr [rbp - 0x50]
    r11 = v2850;

    // 0x18055a4e5: sub rdi, rbx
    rdi = v5562;

    // 0x18055a4e8: imul rdi, rcx
    rdi = v5564;

    // 0x18055a512: mov r10, r13
    r10 = v5454;

    // 0x18055a515: xor r10, r8
    r10 = v5612;

    // 0x18055a51c: mov rsi, r10
    rsi = v5623;

    // 0x18055a524: mov r14, r10
    r14 = v5623;

    // 0x18055a530: xor r14, r10
    r14 = v5623;

    // 0x18055a565: mov r10, r13
    r10 = v5454;

    // 0x18055a568: xor r10, r9
    r10 = v5712;

    // 0x18055a56f: mov rsi, r10
    rsi = v5723;

    // 0x18055a577: mov r14, r10
    r14 = v5723;

    // 0x18055a58d: mov rsi, qword ptr [rbp - 0x60]
    rsi = v4167;

    // 0x18055a595: xor r14, r10
    r14 = v5723;

    // 0x18055a5c0: mov r10, rsi
    r10 = v5841;

    // 0x18055a5cd: mov r9, r13
    r9 = v5454;

    // 0x18055a5d0: xor r9, r8
    r9 = v5845;

    // 0x18055a5d7: mov rsi, r9
    rsi = v5856;

    // 0x18055a5e9: mov rdx, qword ptr [rbp - 0x80]
    rdx = v4253;

    // 0x18055a5f1: mov rdx, r9
    rdx = v5856;

    // 0x18055a616: add rdi, rbx
    rdi = v5572;

    // 0x18055a619: mov rax, rdx
    rax = v5943;

    // 0x18055a630: add r8, rdi
    r8 = v5961;

    // 0x18055a633: mov rax, qword ptr [rbp - 0x18]
    rax = v2952;

    // 0x18055a637: mov rbx, qword ptr [rbp - 0x30]
    rbx = v4573;

    // 0x18055a643: mov r12, r15
    r12 = v5245;

    // 0x18055a65d: imul r15, rax
    r15 = v6036;

    // 0x18055a66b: mov rdi, qword ptr [rbp - 0xb0]
    rdi = v3496;

    // 0x18055a672: mov r13, rdi
    r13 = v6063;

    // 0x18055a675: xor r13, rax
    r13 = t6;

    // 0x18055a678: imul r13, rax
    r13 = t7;

    // 0x18055a685: mov rsi, r13
    rsi = v6074;

    // 0x18055a68a: shr rsi, cl
    rsi = t8;

    // 0x18055a69e: mov r9, r13
    r9 = v6074;

    // 0x18055a6a1: shr r9, 0x20
    r9 = t9;

    // 0x18055a6a5: mov ecx, esi
    rcx = t10;

    // 0x18055a6a7: shr r9, cl
    r9 = t11;

    // 0x18055a6ae: add r11, r10
    r11 = v6106;

    // 0x18055a6bb: mov r14, rdi
    r14 = v6063;

    // 0x18055a6be: xor r14, rbx
    r14 = t12;

    // 0x18055a6c1: imul r14, rbx
    r14 = t13;

    // 0x18055a6c5: mov rsi, r14
    rsi = v6160;

    // 0x18055a6ca: shr rsi, cl
    rsi = t14;

    // 0x18055a6da: xor r9, r13
    r9 = t15;

    // 0x18055a6dd: mov r13, r14
    r13 = v6160;

    // 0x18055a6e0: shr r13, 0x20
    r13 = t16;

    // 0x18055a6e4: mov ecx, esi
    rcx = t17;

    // 0x18055a6e6: shr r13, cl
    r13 = t18;

    // 0x18055a6f3: imul r9, rcx
    r9 = t19;

    // 0x18055a6f7: xor r13, r14
    r13 = t20;

    // 0x18055a6fa: imul r13, rbx
    r13 = t21;

    // 0x18055a708: mov rbx, rdi
    rbx = v6063;

    // 0x18055a70b: xor rbx, r11
    rbx = t22;

    // 0x18055a70e: imul rbx, r11
    rbx = t23;

    // 0x18055a712: mov rsi, rbx
    rsi = v6239;

    // 0x18055a717: shr rsi, cl
    rsi = t24;

    // 0x18055a71a: xor r9, r13
    r9 = t25;

    // 0x18055a71d: mov r14, rbx
    r14 = v6239;

    // 0x18055a720: shr r14, 0x20
    r14 = t26;

    // 0x18055a724: mov ecx, esi
    rcx = t27;

    // 0x18055a726: shr r14, cl
    r14 = t28;

    // 0x18055a733: xor rcx, r9
    rcx = t29;

    // 0x18055a736: xor r14, rbx
    r14 = t30;

    // 0x18055a739: imul r14, r11
    r14 = t31;

    // 0x18055a73d: xor r14, r13
    r14 = t32;

    // 0x18055a74a: xor rsi, r14
    rsi = t33;

    // 0x18055a750: mov r12, qword ptr [rbp - 0xc8]
    r12 = v3481;

    // 0x18055a762: imul rax, r9
    rax = v6177;

    // 0x18055a766: or rsi, rcx
    rsi = t34;

    // 0x18055a77c: sete r9b
    r9 = t35;

    // 0x18055a78a: mov rbx, rdi
    rbx = v6063;

    // 0x18055a78d: xor rbx, r11
    rbx = t36;

    // 0x18055a790: imul rbx, r11
    rbx = t37;

    // 0x18055a794: mov rsi, rbx
    rsi = v6370;

    // 0x18055a799: shr rsi, cl
    rsi = t38;

    // 0x18055a79c: mov rcx, qword ptr [rbp - 0x78]
    rcx = v4373;

    // 0x18055a7a0: mov r14, qword ptr [rbp - 0x68]
    r14 = v4394;

    // 0x18055a7a9: mov r14, rbx
    r14 = v6370;

    // 0x18055a7ac: shr r14, 0x20
    r14 = t39;

    // 0x18055a7b0: mov ecx, esi
    rcx = t40;

    // 0x18055a7b2: shr r14, cl
    r14 = t41;

    // 0x18055a7b5: xor r14, rbx
    r14 = t42;

    // 0x18055a7b8: imul r14, r11
    r14 = t43;

    // 0x18055a7bc: and r9b, r12b
    r9 = t44;

    // 0x18055a7bf: xor r14, r13
    r14 = t45;

    // 0x18055a7d1: sete sil
    rsi = t46;

    // 0x18055a7d5: mov r14, rsi
    r14 = v6469;

    // 0x18055a7e2: mov rbx, rdi
    rbx = v6063;

    // 0x18055a7e5: xor rbx, r11
    rbx = t47;

    // 0x18055a7e8: imul rbx, r11
    rbx = t48;

    // 0x18055a7ec: mov rsi, rbx
    rsi = v6484;

    // 0x18055a7f1: shr rsi, cl
    rsi = t49;

    // 0x18055a7f4: mov rcx, qword ptr [rbp - 0x128]
    rcx = v4608;

    // 0x18055a7fb: mov rdx, qword ptr [rbp - 8]
    rdx = v5230;

    // 0x18055a7ff: mov r12, qword ptr [rbp - 0x110]
    r12 = v4721;

    // 0x18055a80a: mov rdx, rbx
    rdx = v6484;

    // 0x18055a80d: shr rdx, 0x20
    rdx = t50;

    // 0x18055a811: mov ecx, esi
    rcx = t51;

    // 0x18055a813: shr rdx, cl
    rdx = t52;

    // 0x18055a820: mov rsi, qword ptr [rbp - 0x108]
    rsi = v4820;

    // 0x18055a833: mov rsi, qword ptr [rbp - 0x100]
    rsi = v4953;

    // 0x18055a83a: mov rdi, qword ptr [rbp - 0x10]
    rdi = v5271;

    // 0x18055a841: xor rdx, rbx
    rdx = t53;

    // 0x18055a844: imul rdx, r11
    rdx = t54;

    // 0x18055a848: xor rdx, r13
    rdx = t55;

    // 0x18055a84f: mov rcx, rdx
    rcx = v6572;

    // 0x18055a852: sub rcx, r8
    rcx = t56;

    // 0x18055a855: sub rcx, r15
    rcx = t57;

    // 0x18055a858: sub rcx, r10
    rcx = v6600;

    // 0x18055a85b: sub rcx, rax
    rcx = t58;

    // 0x18055a868: add rdx, rcx
    rdx = t59;

    // 0x18055a86b: movzx ecx, r9b
    rcx = t60;

    // 0x18055a86f: and r14d, ecx
    r14 = t61;

    // 0x18055a87c: add r8, r10
    r8 = v6654;

    // 0x18055a88f: imul rdx, r14
    rdx = t62;

    // 0x18055a893: add rax, rdx
    rax = t63;

    // 0x18055a89a: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v2820;

    // 0x18055a8a1: mov rdi, qword ptr [rbp - 0x20]
    rdi = v6044;

    // 0x18055a8a5: or rcx, rdi
    rcx = v6713;

    // 0x18055a8af: or rcx, qword ptr [rbp - 0x60]
    rcx = v6722;

    // 0x18055a8ba: mov rax, r14
    rax = v6639;

    // 0x18055a8bd: mov r12, r14
    r12 = v6639;

    // 0x18055a8c4: mov r14, qword ptr [rbp - 0x18]
    r14 = v6327;

    // 0x18055a8c8: or rax, r14
    rax = t64;

    // 0x18055a8cf: or rcx, rax
    rcx = t65;

    // 0x18055a8d2: mov r8, qword ptr [rbp - 0x30]
    r8 = v6005;

    // 0x18055a8d6: or rcx, r8
    rcx = v6778;

    // 0x18055a8ea: imul rax, rcx
    rax = t66;

    // 0x18055a8f8: add rcx, rax
    rcx = t67;

    // 0x18055a8ff: mov r11, qword ptr [rbp - 0x28]
    r11 = v5544;

    // 0x18055a903: mov rax, r11
    rax = v6832;

    // 0x18055a906: mov rdx, qword ptr [rbp - 0x58]
    rdx = v3680;

    // 0x18055a92a: add rax, rdx
    rax = v6836;

    // 0x18055a92d: sub rcx, rdx
    rcx = v6844;

    // 0x18055a930: mov r9, qword ptr [rbp - 0x90]
    r9 = v3509;

    // 0x18055a937: lea rdx, [rcx + r9]
    rdx = v6870;

    // 0x18055a93b: mov rbx, qword ptr [rbp - 0x50]
    rbx = v5914;

    // 0x18055a93f: mov rsi, rbx
    rsi = v6874;

    // 0x18055a946: mov r10, qword ptr [rbp - 0x88]
    r10 = v3613;

    // 0x18055a94d: add r10, rcx
    r10 = v6882;

    // 0x18055a950: sub r10, rsi
    r10 = v6884;

    // 0x18055a953: imul r10, rdi
    r10 = v6892;

    // 0x18055a957: lea rdi, [rsi + r10]
    rdi = v6900;

    // 0x18055a95b: add rax, rdi
    rax = v6904;

    // 0x18055a95e: sub rdx, rdi
    rdx = t68;

    // 0x18055a961: mov rdi, r8
    rdi = v6785;

    // 0x18055a964: or rdi, r14
    rdi = v6758;

    // 0x18055a967: imul rdx, rdi
    rdx = v6914;

    // 0x18055a96e: imul r13, r9
    r13 = t69;

    // 0x18055a972: add r13, rcx
    r13 = v6942;

    // 0x18055a975: sub r13, rsi
    r13 = v6946;

    // 0x18055a978: sub r13, r10
    r13 = t70;

    // 0x18055a97b: add rax, rdx
    rax = t71;

    // 0x18055a97e: sub r13, rdx
    r13 = t72;

    // 0x18055a981: imul r13, r12
    r13 = t73;

    // 0x18055a985: add r13, rax
    r13 = t74;

    // 0x18055a996: mov r14, qword ptr [rbp - 0x48]
    r14 = v2792;

    // 0x18055a99d: mov rcx, qword ptr [rbp - 0x38]
    rcx = v2965;

    // 0x18055a9b2: imul rsi, r11
    rsi = v7026;

    // 0x18055a9c0: mov r10, qword ptr [rbp - 0xa0]
    r10 = v3535;

    // 0x18055a9c7: imul r11, r10
    r11 = t75;

    // 0x18055a9d8: mov rdx, rax
    rdx = v7054;

    // 0x18055a9de: add r11, rdx
    r11 = t76;

    // 0x18055a9e1: sub r11, rcx
    r11 = t77;

    // 0x18055a9e8: mov r12, rbx
    r12 = v6874;

    // 0x18055aa15: mov r9, qword ptr [rbp - 0x70]
    r9 = v5006;

    // 0x18055aa1f: lea rcx, [rsi + r11]
    rcx = v7034;

    // 0x18055aa2c: add rdx, r10
    rdx = t78;

    // 0x18055aa2f: mov rdi, qword ptr [rbp - 0x20]
    rdi = v6044;

    // 0x18055aa33: imul r9, rdi
    r9 = v7169;

    // 0x18055aa37: mov rax, qword ptr [rbp - 0x38]
    rax = v2965;

    // 0x18055aa3b: sub rdx, rax
    rdx = t79;

    // 0x18055aa3e: sub rdx, r9
    rdx = t80;

    // 0x18055aa41: sub rdx, r11
    rdx = v7201;

    // 0x18055aa44: mov rbx, qword ptr [rbp - 0x30]
    rbx = v6005;

    // 0x18055aa5f: sub rcx, r11
    rcx = v7240;

    // 0x18055aa62: sub rcx, rdx
    rcx = v7248;

    // 0x18055aa83: imul r10, qword ptr [rbp - 0x18]
    r10 = v7266;

    // 0x18055aa8b: sub rcx, r11
    rcx = v7292;

    // 0x18055aa8e: sub rcx, rdx
    rcx = v7300;

    // 0x18055aaa4: add rsi, r11
    rsi = v7334;

    // 0x18055aaaa: add rsi, rdx
    rsi = v7350;

    // 0x18055aabd: imul r8, qword ptr [rbp - 0x10]
    r8 = t81;

    // 0x18055aacb: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v3496;

    // 0x18055aad2: mov rdx, rsi
    rdx = v7405;

    // 0x18055aad5: shr rdx, cl
    rdx = t82;

    // 0x18055aad8: add rax, r8
    rax = t83;

    // 0x18055aaec: mov r11, qword ptr [rbp - 0xa8]
    r11 = v3548;

    // 0x18055aaf3: imul r15, r11
    r15 = t84;

    // 0x18055aaf7: sub r11, rdx
    r11 = t85;

    // 0x18055aafa: mov rax, r11
    rax = v7443;

    // 0x18055aafd: imul rax, qword ptr [rbp - 0x28]
    rax = v7451;

    // 0x18055ab02: add rdx, rax
    rdx = t86;

    // 0x18055ab05: sub r15, rdx
    r15 = t87;

    // 0x18055ab08: mov r9, rdx
    r9 = v7457;

    // 0x18055ab0f: add rax, r15
    rax = v7453;

    // 0x18055ab12: sub r11, rax
    r11 = t88;

    // 0x18055ab1f: mov r8, qword ptr [rbp - 0x130]
    r8 = v3561;

    // 0x18055ab26: mov edx, r8d
    rdx = t89;

    // 0x18055ab29: and edx, eax
    rdx = t90;

    // 0x18055ab31: lea ecx, [rcx + rdx*2]
    rcx = t91;

    // 0x18055ab34: mov rdx, qword ptr [rbp - 8]
    rdx = v6813;

    // 0x18055ab38: imul rdx, rsi
    rdx = t92;

    // 0x18055ab44: sub r13, r9
    r13 = t93;

    // 0x18055ab47: sub r13, r15
    r13 = v7554;

    // 0x18055ab4a: imul r13, rdi
    r13 = v7562;

    // 0x18055ab4e: lea rdx, [r9 + r15]
    rdx = v7473;

    // 0x18055ab52: add rdx, r13
    rdx = t94;

    // 0x18055ab55: sub r11, r13
    r11 = t95;

    // 0x18055ab58: mov rsi, r11
    rsi = v7584;

    // 0x18055ab66: add rdx, rsi
    rdx = v7576;

    // 0x18055ab70: lea edi, [r8 + rax]
    rdi = t96;

    // 0x18055ab7a: and edi, r14d
    rdi = t97;

    // 0x18055ab7d: neg ecx
    rcx = t98;

    // 0x18055ab7f: lea r12d, [r8 + rcx]
    r12 = t99;

    // 0x18055ab83: add r12d, 0xb30ae
    r12 = t100;

    // 0x18055ab8a: and r12d, r14d
    r12 = t101;

    // 0x18055ab8d: mov rsi, r8
    rsi = v7501;

    // 0x18055ab90: shr rsi, 0x19
    rsi = t102;

    // 0x18055ab94: mov rcx, r8
    rcx = v7501;

    // 0x18055ab97: shr rcx, 0x18
    rcx = t103;

    // 0x18055ab9b: and ecx, 0x1b82f6c
    rcx = t104;

    // 0x18055aba6: setb r9b
    r9 = t105;

    // 0x18055abaf: seta bl
    rbx = t106;

    // 0x18055abb2: add esi, r9d
    rsi = t107;

    // 0x18055abba: lea r10d, [rsi + rax]
    r10 = t108;

    // 0x18055abbe: mov edi, r10d
    rdi = t108;

    // 0x18055abc1: and edi, r14d
    rdi = t109;

    // 0x18055abc4: sub r10d, ecx
    r10 = t110;

    // 0x18055abc7: sub r10d, ebx
    r10 = t111;

    // 0x18055abca: and r14d, r10d
    r14 = t112;

    // 0x18055abcd: shl r10, 0x19
    r10 = t113;

    // 0x18055abd1: or r12, r10
    r12 = t114;

    // 0x18055abd4: mov r10, r8
    r10 = v7501;

    // 0x18055abd7: shr r10, 0x32
    r10 = t115;

    // 0x18055abdb: shr r8, 0x31
    r8 = t116;

    // 0x18055abdf: and r8d, 0x181d
    r8 = t117;

    // 0x18055abea: setb dl
    rdx = t118;

    // 0x18055abf5: sete al
    rax = t119;

    // 0x18055abf8: and eax, r9d
    rax = t120;

    // 0x18055abfb: or eax, edx
    rax = t121;

    // 0x18055abfd: or ecx, ebx
    rcx = t122;

    // 0x18055abff: neg ecx
    rcx = t123;

    // 0x18055ac09: sete dl
    rdx = t124;

    // 0x18055ac0c: and edx, ebx
    rdx = t125;

    // 0x18055ac13: seta cl
    rcx = t126;

    // 0x18055ac16: or ecx, edx
    rcx = t127;

    // 0x18055ac18: add ecx, r8d
    rcx = t128;

    // 0x18055ac1b: add eax, r10d
    rax = t129;

    // 0x18055ac1e: sub eax, ecx
    rax = t130;

    // 0x18055ac2a: and rcx, r12
    rcx = t131;

    // 0x18055ac2d: sub rcx, qword ptr [rbp - 0x70]
    rcx = t132;

    // 0x18055ac31: sub rcx, r15
    rcx = v7969;

    // 0x18055ac34: add eax, 0xc0e
    rax = t133;

    // 0x18055ac39: shl rax, 0x32
    rax = t134;

    // 0x18055ac3d: add rcx, rax
    rcx = t135;

    // 0x18055ac40: sub rcx, r13
    rcx = t136;

    // 0x18055ac43: mov rax, qword ptr [rbp - 0x88]
    rax = v7594;

    // 0x18055ac4a: sub rcx, rax
    rcx = v8009;

    // 0x18055ac4d: sub r11, rax
    r11 = v7584;

    // 0x18055ac50: imul rcx, qword ptr [rbp - 0x18]
    rcx = v8019;

    // 0x18055ac55: mov rax, qword ptr [rbp - 0xa8]
    rax = v7609;

    // 0x18055ac5c: add rax, rcx
    rax = t137;

    // 0x18055ac5f: sub r11, rcx
    r11 = t138;

    // 0x18055ac62: imul r11, qword ptr [rbp - 0x10]
    r11 = t139;

    // 0x18055ac67: add r11, rax
    r11 = t140;

    // 0x18055ac74: imul rax, qword ptr [rbp - 0xb8]
    rax = t141;

    // 0x18055ac86: add rdi, rax
    rdi = t142;

    // 0x18055ac89: imul rdi, qword ptr [rbp - 0x38]
    rdi = t143;

    // 0x18055aca9: mov r9, qword ptr [rbp - 0xb0]
    r9 = v3496;

    // 0x18055acb0: and r9, r14
    r9 = t144;

    // 0x18055acbd: mov rcx, qword ptr [rbp - 0x160]
    rcx = v3574;

    // 0x18055acc4: imul rsi, rcx
    rsi = t145;

    // 0x18055acc8: sub rcx, r9
    rcx = t146;

    // 0x18055accb: mov r8, rcx
    r8 = v8125;

    // 0x18055acce: mov r15, qword ptr [rbp - 0x28]
    r15 = v5544;

    // 0x18055acd2: imul r8, r15
    r8 = v8133;

    // 0x18055acd6: add r9, r8
    r9 = t147;

    // 0x18055acd9: sub rsi, r9
    rsi = t148;

    // 0x18055acdc: mov r13, qword ptr [rbp - 0x50]
    r13 = v5914;

    // 0x18055ace4: mov r10, qword ptr [rbp - 0x168]
    r10 = v3587;

    // 0x18055aceb: sub r10, r9
    r10 = t149;

    // 0x18055acee: add r9, rsi
    r9 = v8141;

    // 0x18055acf1: sub r10, rsi
    r10 = v8165;

    // 0x18055acf4: add rsi, r8
    rsi = v8137;

    // 0x18055acf7: sub rcx, rsi
    rcx = t150;

    // 0x18055acfa: mov rsi, r10
    rsi = v8181;

    // 0x18055acfd: mov r10, qword ptr [rbp - 0x20]
    r10 = v6044;

    // 0x18055ad01: imul rsi, r10
    rsi = v8205;

    // 0x18055ad05: add r9, rsi
    r9 = t151;

    // 0x18055ad08: sub rcx, rsi
    rcx = t152;

    // 0x18055ad0b: mov rsi, qword ptr [rbp - 0x68]
    rsi = v6760;

    // 0x18055ad0f: mov rax, rsi
    rax = v8229;

    // 0x18055ad12: or rax, qword ptr [rbp - 0x30]
    rax = v8231;

    // 0x18055ad16: imul rcx, rax
    rcx = t153;

    // 0x18055ad1a: add rcx, r9
    rcx = t154;

    // 0x18055ad1f: mov r8, qword ptr [rbp - 0x148]
    r8 = v4081;

    // 0x18055ad33: mov r9, qword ptr [rbp - 0x170]
    r9 = v3429;

    // 0x18055ad41: mov r12, qword ptr [rbp - 0x158]
    r12 = v2673;

    // 0x18055ad48: mov r9, qword ptr [rbp - 0x40]
    r9 = v6692;

    // 0x18055ad50: mov r9, qword ptr [rbp - 8]
    r9 = v7528;

    // 0x18055ad59: mov r9, qword ptr [rbp - 0x58]
    r9 = v6990;

    // 0x18055ad62: mov r9, qword ptr [rbp - 0xa0]
    r9 = v7416;

    // 0x18055ad8d: or rsi, qword ptr [rbp - 0xd8]
    rsi = v8229;

    // 0x18055ad94: or rsi, r8
    rsi = t155;

    // 0x18055ada1: imul rcx, rsi
    rcx = t156;

    // 0x18055adaf: add rdi, rcx
    rdi = t157;

    // 0x18055adb2: imul rdi, qword ptr [rbp - 0xe0]
    rdi = t158;

    // 0x18055adcc: mov rdi, qword ptr [rbp - 0xd0]
    rdi = v3027;

    // 0x18055ade7: mov rcx, rdi
    rcx = v8445;

    // 0x18055adea: imul rcx, r15
    rcx = v8453;

    // 0x18055adf7: mov rsi, qword ptr [rbp - 0x90]
    rsi = v7107;

    // 0x18055ae05: sub rsi, r8
    rsi = v8485;

    // 0x18055ae15: imul rdx, r10
    rdx = v8507;

    // 0x18055ae1c: sub rdi, r8
    rdi = v8519;

    // 0x18055ae22: imul rdi, rax
    rdi = t159;

    // 0x18055ae29: add rcx, r8
    rcx = v8493;

    // 0x18055ae2c: add rcx, rdx
    rcx = v8515;

    // 0x18055ae2f: add rcx, rdi
    rcx = t160;

    // 0x18055ae32: mov rsi, qword ptr [rbp - 0x180]
    rsi = v3665;

    // 0x18055ae39: mov r8, qword ptr [rbp - 0x138]
    r8 = v4420;

    // 0x18055ae40: sub r8, rsi
    r8 = v8581;

    // 0x18055ae43: mov rdx, qword ptr [rbp - 0x188]
    rdx = v3652;

    // 0x18055ae4a: mov rdi, qword ptr [rbp - 0x140]
    rdi = v4441;

    // 0x18055ae51: sbb rdi, rdx
    rdi = v8593;

    // 0x18055ae5c: mov rax, qword ptr [rbp - 0xc8]
    rax = v3481;

    // 0x18055ae66: mov r11, qword ptr [rbp - 0x10]
    r11 = v6639;

    // 0x18055ae6a: or eax, r11d
    rax = t161;

    // 0x18055ae71: mov rcx, r8
    rcx = v8583;

    // 0x18055ae78: add rcx, rsi
    rcx = v8579;

    // 0x18055aeaa: sub rcx, rax
    rcx = v8695;

    // 0x18055aead: mov rbx, qword ptr [rbp - 0x30]
    rbx = v6005;

    // 0x18055aeb5: mov rdx, qword ptr [rbp - 0x78]
    rdx = v6572;

    // 0x18055aeb9: sub rdx, rax
    rdx = v8711;

    // 0x18055aebc: sub rdx, rcx
    rdx = v8713;

    // 0x18055aebf: mov rsi, rdx
    rsi = v8721;

    // 0x18055aecc: add rdx, rsi
    rdx = t162;

    // 0x18055aecf: add rax, qword ptr [rbp - 0xe8]
    rax = v3483;

    // 0x18055aed6: add rax, rcx
    rax = v8741;

    // 0x18055aee6: imul rdx, r11
    rdx = t163;

    // 0x18055aeea: add rcx, rdx
    rcx = t164;

    // 0x18055aeff: mov rax, qword ptr [rbp - 0x98]
    rax = v5478;

    // 0x18055af0a: add rdx, qword ptr [rbp - 0x190]
    rdx = v3522;

    // 0x18055af29: lea rax, [rcx + rsi]
    rax = v8812;

    // 0x18055af2d: imul rax, r15
    rax = v8814;

    // 0x18055af45: sub rcx, rdi
    rcx = v8820;

    // 0x18055af55: imul r8, r10
    r8 = v8852;

    // 0x18055af6d: sub rcx, r9
    rcx = v8864;

    // 0x18055af7d: imul r10, qword ptr [rbp - 0x18]
    r10 = v8896;

    // 0x18055af88: imul rcx, r11
    rcx = t165;

    // 0x18055af8f: add rax, rdi
    rax = v8928;

    // 0x18055af95: add rax, r9
    rax = v8944;

    // 0x18055af9b: add rax, rcx
    rax = t166;

    // 0x18055af9e: add rax, qword ptr [rbp - 0x40]
    rax = t167;

    // 0x18055afac: add rcx, rax
    rcx = t168;

    // 0x18055afb6: pop rbp
    rbp = v2057;

    // 0x180400018: mov rsp, r12
    rsp = v8286;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v8301;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v8314;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v8327;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v8061;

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
    r9 = v8244;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v2247;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v8412;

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
    rax = v8571;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x18006d77f: mov rsi, rcx
    rsi = v9034;

    // 0x18006d796: mov r8, rdx
    r8 = v9036;

    // 0x18006d799: imul r8, rax
    r8 = t169;

    // 0x18006d79d: mov r15, r8
    r15 = v9198;

    // 0x18006d7a0: shr r15, 0x20
    r15 = t170;

    // 0x18006d7a4: mov rcx, r8
    rcx = v9198;

    // 0x18006d7a7: shr rcx, 0x3c
    rcx = t171;

    // 0x18006d7ab: shr r15, cl
    r15 = t172;

    // 0x18006d7ae: xor r15, r8
    r15 = t173;

    // 0x18006d7b1: imul r15, rax
    r15 = t174;

    // 0x18006d7b5: xor r15, rdx
    r15 = t175;

    // 0x18006d7d3: imul rax, r15
    rax = t176;

    // 0x18006d7e1: xor rdi, rdx
    rdi = t177;

    // 0x18006d7e4: xor rdi, rax
    rdi = t178;

    // 0x18006d7f1: imul rax, r15
    rax = t179;

    // 0x18006d7ff: xor rbx, rax
    rbx = t180;

    // 0x18006d83f: and r8d, 0x1ff
    r8 = 0x0;

    // 0x18006d846: shr r9, 9
    r9 = 0x0;

    // 0x18006d84a: imul r15, r14
    r15 = t181;

    // 0x18006d855: sub rax, r15
    rax = t182;

    // 0x18006d858: mov rcx, rdi
    rcx = v9277;

    // 0x18006d85b: mov rdx, rbx
    rdx = v9292;

    // 0x18006d862: pop rbx
    rbx = v9054;

    // 0x18006d863: pop rdi
    rdi = v9020;

    // 0x18006d864: pop rsi
    rsi = v9062;

    // 0x18006d865: pop r12
    r12 = v9056;

    // 0x18006d867: pop r13
    r13 = v9066;

    // 0x18006d869: pop r14
    r14 = v9046;

    // 0x18006d86b: pop r15
    r15 = v9042;
    rsp = 0x7fff001feff8;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t183;
    *(uint8_t*)0x7fff001fee4e = t184;
    *(uint8_t*)0x7fff001fee4d = t185;
    *(uint8_t*)0x7fff001fee4c = t186;
    *(uint8_t*)0x7fff001fee4b = t187;
    *(uint8_t*)0x7fff001fee4a = t188;
    *(uint8_t*)0x7fff001fee49 = t189;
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
    *(uint8_t*)0x7fff001fee7f = t190;
    *(uint8_t*)0x7fff001fee7e = t191;
    *(uint8_t*)0x7fff001fee7d = t192;
    *(uint8_t*)0x7fff001fee7c = t193;
    *(uint8_t*)0x7fff001fee7b = t194;
    *(uint8_t*)0x7fff001fee7a = t195;
    *(uint8_t*)0x7fff001fee79 = t196;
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
    *(uint8_t*)0x7fff001fee27 = t197;
    *(uint8_t*)0x7fff001fee26 = t198;
    *(uint8_t*)0x7fff001fee25 = t199;
    *(uint8_t*)0x7fff001fee24 = t200;
    *(uint8_t*)0x7fff001fee23 = t201;
    *(uint8_t*)0x7fff001fee22 = t202;
    *(uint8_t*)0x7fff001fee21 = t203;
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
    *(uint8_t*)0x7fff001feebf = t204;
    *(uint8_t*)0x7fff001feebe = t205;
    *(uint8_t*)0x7fff001feebd = t206;
    *(uint8_t*)0x7fff001feebc = t207;
    *(uint8_t*)0x7fff001feebb = t208;
    *(uint8_t*)0x7fff001feeba = t209;
    *(uint8_t*)0x7fff001feeb9 = t210;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t211;
    *(uint8_t*)0x7fff001feec6 = t212;
    *(uint8_t*)0x7fff001feec5 = t213;
    *(uint8_t*)0x7fff001feec4 = t214;
    *(uint8_t*)0x7fff001feec3 = t215;
    *(uint8_t*)0x7fff001feec2 = t216;
    *(uint8_t*)0x7fff001feec1 = t217;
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
    *(uint8_t*)0x7fff001feee7 = t218;
    *(uint8_t*)0x7fff001feee6 = t219;
    *(uint8_t*)0x7fff001feee5 = t220;
    *(uint8_t*)0x7fff001feee4 = t221;
    *(uint8_t*)0x7fff001feee3 = t222;
    *(uint8_t*)0x7fff001feee2 = t223;
    *(uint8_t*)0x7fff001feee1 = t224;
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
    *(uint8_t*)0x7fff001feeff = t225;
    *(uint8_t*)0x7fff001feefe = t226;
    *(uint8_t*)0x7fff001feefd = t227;
    *(uint8_t*)0x7fff001feefc = t228;
    *(uint8_t*)0x7fff001feefb = t229;
    *(uint8_t*)0x7fff001feefa = t230;
    *(uint8_t*)0x7fff001feef9 = t231;
    *(uint64_t*)0x7fff001feef8 = v2054;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v2250;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint64_t*)0x7fff001fef00 = v2398;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t232;
    *(uint8_t*)0x7fff001fef0e = t233;
    *(uint8_t*)0x7fff001fef0d = t234;
    *(uint8_t*)0x7fff001fef0c = t235;
    *(uint8_t*)0x7fff001fef0b = t236;
    *(uint8_t*)0x7fff001fef0a = t237;
    *(uint8_t*)0x7fff001fef09 = t238;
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
    *(uint8_t*)0x7fff001fef37 = t239;
    *(uint8_t*)0x7fff001fef36 = t240;
    *(uint8_t*)0x7fff001fef35 = t241;
    *(uint8_t*)0x7fff001fef34 = t242;
    *(uint8_t*)0x7fff001fef33 = t243;
    *(uint8_t*)0x7fff001fef32 = t244;
    *(uint8_t*)0x7fff001fef31 = t245;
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
    *(uint8_t*)0x7fff001fef67 = t246;
    *(uint8_t*)0x7fff001fef66 = t247;
    *(uint8_t*)0x7fff001fef65 = t248;
    *(uint8_t*)0x7fff001fef64 = t249;
    *(uint8_t*)0x7fff001fef63 = t250;
    *(uint8_t*)0x7fff001fef62 = t251;
    *(uint8_t*)0x7fff001fef61 = t252;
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
    *(uint8_t*)0x7fff001fef7f = t253;
    *(uint8_t*)0x7fff001fef7e = t254;
    *(uint8_t*)0x7fff001fef7d = t255;
    *(uint8_t*)0x7fff001fef7c = t256;
    *(uint8_t*)0x7fff001fef7b = t257;
    *(uint8_t*)0x7fff001fef7a = t258;
    *(uint8_t*)0x7fff001fef79 = t259;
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
    *(uint8_t*)0x7fff001fefbf = t260;
    *(uint8_t*)0x7fff001fefbe = t261;
    *(uint8_t*)0x7fff001fefbd = t262;
    *(uint8_t*)0x7fff001fefbc = t263;
    *(uint8_t*)0x7fff001fefbb = t264;
    *(uint8_t*)0x7fff001fefba = t265;
    *(uint8_t*)0x7fff001fefb9 = t266;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803a4890: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x181378afd: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x181378b0e: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x180559b7e: push rbp
    *(uint8_t*)0x7fff001fee37 = t260;
    *(uint8_t*)0x7fff001fee36 = t261;
    *(uint8_t*)0x7fff001fee35 = t262;
    *(uint8_t*)0x7fff001fee34 = t263;
    *(uint8_t*)0x7fff001fee33 = t264;
    *(uint8_t*)0x7fff001fee32 = t265;
    *(uint8_t*)0x7fff001fee31 = t266;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180559baa: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xa406cef3a3e316af;

    // 0x180559bb1: mov qword ptr [rbp - 0xb8], rsi
    *(uint64_t*)0x7fff001fed78 = v2820;

    // 0x180559bc4: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xa406cef3a3e316b0;

    // 0x180559bcb: mov qword ptr [rbp - 0x50], rsi
    *(uint64_t*)0x7fff001fede0 = v2850;

    // 0x180559bfc: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x6954b2f6c9c07195;

    // 0x180559c03: mov qword ptr [rbp - 0xd8], rsi
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v2911;

    // 0x180559c17: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x6954b2f6c9c07196;

    // 0x180559c1a: mov qword ptr [rbp - 0x48], r11
    *(uint8_t*)0x7fff001fedef = 0xdc;
    *(uint8_t*)0x7fff001fedee = 0x6;
    *(uint8_t*)0x7fff001feded = 0x2a;
    *(uint8_t*)0x7fff001fedec = 0x7f;
    *(uint8_t*)0x7fff001fedeb = 0x1a;
    *(uint8_t*)0x7fff001fedea = 0x71;
    *(uint8_t*)0x7fff001fede9 = 0x2d;
    *(uint64_t*)0x7fff001fede8 = v2792;

    // 0x180559c22: mov qword ptr [rbp - 0x18], r9
    *(uint64_t*)0x7fff001fee18 = v2952;

    // 0x180559c38: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v2969;

    // 0x180559c3c: mov qword ptr [rbp - 0x38], rsi
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x7f;
    *(uint8_t*)0x7fff001fedfc = 0xff;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x1f;
    *(uint8_t*)0x7fff001fedf9 = 0xf0;
    *(uint64_t*)0x7fff001fedf8 = v2965;

    // 0x180559c5e: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v3027;

    // 0x180559cfb: mov dword ptr [rbp - 0x40], r13d
    *(uint32_t*)0x7fff001fedf0 = 0xa85a4642;

    // 0x180559d55: mov qword ptr [rbp - 0x10], r9
    *(uint64_t*)0x7fff001fee20 = v3304;

    // 0x180559d6c: mov qword ptr [rbp - 0x178], rdx
    *(uint8_t*)0x7fff001fecbf = 0xff;
    *(uint8_t*)0x7fff001fecbe = 0xaf;
    *(uint8_t*)0x7fff001fecbd = 0x6f;
    *(uint8_t*)0x7fff001fecbc = 0xff;
    *(uint8_t*)0x7fff001fecbb = 0xf7;
    *(uint8_t*)0x7fff001fecba = 0x8f;
    *(uint8_t*)0x7fff001fecb9 = 0xfb;
    *(uint64_t*)0x7fff001fecb8 = v3340;

    // 0x180559db7: mov qword ptr [rbp - 0x170], rcx
    *(uint8_t*)0x7fff001fecc7 = 0xb1;
    *(uint8_t*)0x7fff001fecc6 = 0xc3;
    *(uint8_t*)0x7fff001fecc5 = 0x41;
    *(uint8_t*)0x7fff001fecc4 = 0xb7;
    *(uint8_t*)0x7fff001fecc3 = 0x89;
    *(uint8_t*)0x7fff001fecc2 = 0x3b;
    *(uint8_t*)0x7fff001fecc1 = 0xaa;
    *(uint64_t*)0x7fff001fecc0 = v3429;

    // 0x180559dda: cmp rbx, rdx
    *(bytes<0>*)<sym> = 0x40254b7a39c20384;

    // 0x180559dee: mov qword ptr [rbp - 0xe8], rdx
    *(uint8_t*)0x7fff001fed4f = 0xaf;
    *(uint8_t*)0x7fff001fed4e = 0x92;
    *(uint8_t*)0x7fff001fed4d = 0xdc;
    *(uint8_t*)0x7fff001fed4c = 0x7a;
    *(uint8_t*)0x7fff001fed4b = 0xf8;
    *(uint8_t*)0x7fff001fed4a = 0x91;
    *(uint8_t*)0x7fff001fed49 = 0xaf;
    *(uint64_t*)0x7fff001fed48 = v3483;

    // 0x180559dfa: mov qword ptr [rbp - 0xb0], rdx
    *(uint8_t*)0x7fff001fed87 = t267;
    *(uint8_t*)0x7fff001fed86 = t268;
    *(uint8_t*)0x7fff001fed85 = t269;
    *(uint8_t*)0x7fff001fed84 = t270;
    *(uint8_t*)0x7fff001fed83 = t271;
    *(uint8_t*)0x7fff001fed82 = t272;
    *(uint8_t*)0x7fff001fed81 = t273;
    *(uint64_t*)0x7fff001fed80 = v3496;

    // 0x180559e06: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = t274;
    *(uint8_t*)0x7fff001feda6 = t275;
    *(uint8_t*)0x7fff001feda5 = t276;
    *(uint8_t*)0x7fff001feda4 = t277;
    *(uint8_t*)0x7fff001feda3 = t278;
    *(uint8_t*)0x7fff001feda2 = t279;
    *(uint8_t*)0x7fff001feda1 = t280;
    *(uint64_t*)0x7fff001feda0 = v3509;

    // 0x180559e12: mov qword ptr [rbp - 0x190], rdx
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x1;
    *(uint8_t*)0x7fff001feca3 = 0x7f;
    *(uint8_t*)0x7fff001feca2 = 0xff;
    *(uint8_t*)0x7fff001feca1 = 0xb6;
    *(uint64_t*)0x7fff001feca0 = v3522;

    // 0x180559e1e: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed97 = t281;
    *(uint8_t*)0x7fff001fed96 = t282;
    *(uint8_t*)0x7fff001fed95 = t283;
    *(uint8_t*)0x7fff001fed94 = t284;
    *(uint8_t*)0x7fff001fed93 = t285;
    *(uint8_t*)0x7fff001fed92 = t286;
    *(uint8_t*)0x7fff001fed91 = t287;
    *(uint64_t*)0x7fff001fed90 = v3535;

    // 0x180559e2d: mov qword ptr [rbp - 0xa8], rdx
    *(uint8_t*)0x7fff001fed8f = t288;
    *(uint8_t*)0x7fff001fed8e = t289;
    *(uint8_t*)0x7fff001fed8d = t290;
    *(uint8_t*)0x7fff001fed8c = t291;
    *(uint8_t*)0x7fff001fed8b = t292;
    *(uint8_t*)0x7fff001fed8a = t293;
    *(uint8_t*)0x7fff001fed89 = t294;
    *(uint64_t*)0x7fff001fed88 = v3548;

    // 0x180559e3c: mov qword ptr [rbp - 0x130], rdx
    *(uint8_t*)0x7fff001fed07 = t295;
    *(uint8_t*)0x7fff001fed06 = t296;
    *(uint8_t*)0x7fff001fed05 = t297;
    *(uint8_t*)0x7fff001fed04 = t298;
    *(uint8_t*)0x7fff001fed03 = t299;
    *(uint8_t*)0x7fff001fed02 = t300;
    *(uint8_t*)0x7fff001fed01 = t301;
    *(uint64_t*)0x7fff001fed00 = v3561;

    // 0x180559e4b: mov qword ptr [rbp - 0x160], rdx
    *(uint8_t*)0x7fff001fecd7 = t302;
    *(uint8_t*)0x7fff001fecd6 = t303;
    *(uint8_t*)0x7fff001fecd5 = t304;
    *(uint8_t*)0x7fff001fecd4 = t305;
    *(uint8_t*)0x7fff001fecd3 = t306;
    *(uint8_t*)0x7fff001fecd2 = t307;
    *(uint8_t*)0x7fff001fecd1 = t308;
    *(uint64_t*)0x7fff001fecd0 = v3574;

    // 0x180559e5a: mov qword ptr [rbp - 0x168], rdx
    *(uint8_t*)0x7fff001feccf = t309;
    *(uint8_t*)0x7fff001fecce = t310;
    *(uint8_t*)0x7fff001feccd = t311;
    *(uint8_t*)0x7fff001feccc = t312;
    *(uint8_t*)0x7fff001feccb = t313;
    *(uint8_t*)0x7fff001fecca = t314;
    *(uint8_t*)0x7fff001fecc9 = t315;
    *(uint64_t*)0x7fff001fecc8 = v3587;

    // 0x180559e69: mov qword ptr [rbp - 0xe0], rdx
    *(uint8_t*)0x7fff001fed57 = t316;
    *(uint8_t*)0x7fff001fed56 = t317;
    *(uint8_t*)0x7fff001fed55 = t318;
    *(uint8_t*)0x7fff001fed54 = t319;
    *(uint8_t*)0x7fff001fed53 = t320;
    *(uint8_t*)0x7fff001fed52 = t321;
    *(uint8_t*)0x7fff001fed51 = t322;
    *(uint64_t*)0x7fff001fed50 = v3600;

    // 0x180559e78: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fedaf = t323;
    *(uint8_t*)0x7fff001fedae = t324;
    *(uint8_t*)0x7fff001fedad = t325;
    *(uint8_t*)0x7fff001fedac = t326;
    *(uint8_t*)0x7fff001fedab = t327;
    *(uint8_t*)0x7fff001fedaa = t328;
    *(uint8_t*)0x7fff001feda9 = t329;
    *(uint64_t*)0x7fff001feda8 = v3613;

    // 0x180559e87: mov qword ptr [rbp - 0x98], rdx
    *(uint64_t*)0x7fff001fed98 = v3626;

    // 0x180559e96: mov qword ptr [rbp - 8], rdx
    *(uint64_t*)0x7fff001fee28 = v3639;

    // 0x180559ea2: mov qword ptr [rbp - 0x188], rdx
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x0;
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0x0;
    *(uint64_t*)0x7fff001feca8 = v3652;

    // 0x180559eb1: mov qword ptr [rbp - 0x180], rdx
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint64_t*)0x7fff001fecb0 = v3665;

    // 0x180559ec6: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v3680;

    // 0x180559ee5: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v3729;

    // 0x180559f35: mov qword ptr [rbp - 0x158], r12
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x7f;
    *(uint8_t*)0x7fff001fecdc = 0xff;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x1f;
    *(uint8_t*)0x7fff001fecd9 = 0xee;
    *(uint64_t*)0x7fff001fecd8 = v2673;

    // 0x180559fd9: mov qword ptr [rbp - 0x150], rcx
    *(uint8_t*)0x7fff001fece7 = 0xe3;
    *(uint8_t*)0x7fff001fece6 = 0xb5;
    *(uint8_t*)0x7fff001fece5 = 0xda;
    *(uint8_t*)0x7fff001fece4 = 0xbf;
    *(uint8_t*)0x7fff001fece3 = 0xf8;
    *(uint8_t*)0x7fff001fece2 = 0xbb;
    *(uint8_t*)0x7fff001fece1 = 0xca;
    *(uint64_t*)0x7fff001fece0 = v3999;

    // 0x18055a021: mov qword ptr [rbp - 0x148], rax
    *(uint8_t*)0x7fff001fecef = 0x91;
    *(uint8_t*)0x7fff001fecee = 0xfb;
    *(uint8_t*)0x7fff001feced = 0x13;
    *(uint8_t*)0x7fff001fecec = 0x34;
    *(uint8_t*)0x7fff001feceb = 0x52;
    *(uint8_t*)0x7fff001fecea = 0x76;
    *(uint8_t*)0x7fff001fece9 = 0x8b;
    *(uint64_t*)0x7fff001fece8 = v4081;

    // 0x18055a060: mov qword ptr [rbp - 0x60], r15
    *(uint64_t*)0x7fff001fedd0 = v4167;

    // 0x18055a0a2: mov qword ptr [rbp - 0x80], rsi
    *(uint64_t*)0x7fff001fedb0 = v4253;

    // 0x18055a10b: mov qword ptr [rbp - 0x78], r11
    *(uint64_t*)0x7fff001fedb8 = v4373;

    // 0x18055a116: mov qword ptr [rbp - 0x68], rdi
    *(uint8_t*)0x7fff001fedcf = t330;
    *(uint8_t*)0x7fff001fedce = t331;
    *(uint8_t*)0x7fff001fedcd = t332;
    *(uint8_t*)0x7fff001fedcc = t333;
    *(uint8_t*)0x7fff001fedcb = t334;
    *(uint8_t*)0x7fff001fedca = t335;
    *(uint8_t*)0x7fff001fedc9 = t336;
    *(uint64_t*)0x7fff001fedc8 = v4394;

    // 0x18055a134: mov qword ptr [rbp - 0x138], rdi
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v4420;

    // 0x18055a144: mov qword ptr [rbp - 0x140], rdx
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v4441;

    // 0x18055a167: mov qword ptr [rbp - 0x120], rdi
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v4488;

    // 0x18055a171: mov qword ptr [rbp - 0x118], rdx
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v4507;

    // 0x18055a1c9: mov qword ptr [rbp - 0x128], r11
    *(uint8_t*)0x7fff001fed0f = 0x3d;
    *(uint8_t*)0x7fff001fed0e = 0x67;
    *(uint8_t*)0x7fff001fed0d = 0x16;
    *(uint8_t*)0x7fff001fed0c = 0xc6;
    *(uint8_t*)0x7fff001fed0b = 0xa8;
    *(uint8_t*)0x7fff001fed0a = 0x64;
    *(uint8_t*)0x7fff001fed09 = 0xaa;
    *(uint64_t*)0x7fff001fed08 = v4608;

    // 0x18055a1e0: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = t337;
    *(uint8_t*)0x7fff001fee2e = t338;
    *(uint8_t*)0x7fff001fee2d = t339;
    *(uint8_t*)0x7fff001fee2c = t340;
    *(uint8_t*)0x7fff001fee2b = t341;
    *(uint8_t*)0x7fff001fee2a = t342;
    *(uint8_t*)0x7fff001fee29 = t343;
    *(uint64_t*)0x7fff001fee28 = v4637;

    // 0x18055a225: mov qword ptr [rbp - 0xc8], r8
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v3481;

    // 0x18055a22f: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v4721;

    // 0x18055a25b: mov qword ptr [rbp - 0x30], rsi
    *(uint64_t*)0x7fff001fee00 = v4573;

    // 0x18055a27d: mov qword ptr [rbp - 0x108], rdx
    *(uint8_t*)0x7fff001fed2f = 0x82;
    *(uint8_t*)0x7fff001fed2e = 0xcb;
    *(uint8_t*)0x7fff001fed2d = 0xf2;
    *(uint8_t*)0x7fff001fed2c = 0xa8;
    *(uint8_t*)0x7fff001fed2b = 0xfe;
    *(uint8_t*)0x7fff001fed2a = 0x7d;
    *(uint8_t*)0x7fff001fed29 = 0xe4;
    *(uint64_t*)0x7fff001fed28 = v4820;

    // 0x18055a2e9: mov qword ptr [rbp - 0x100], r14
    *(uint8_t*)0x7fff001fed37 = 0xba;
    *(uint8_t*)0x7fff001fed36 = 0x59;
    *(uint8_t*)0x7fff001fed35 = 0x46;
    *(uint8_t*)0x7fff001fed34 = 0x48;
    *(uint8_t*)0x7fff001fed33 = 0xa7;
    *(uint8_t*)0x7fff001fed32 = 0xaa;
    *(uint8_t*)0x7fff001fed31 = 0xc2;
    *(uint64_t*)0x7fff001fed30 = v4953;

    // 0x18055a322: mov qword ptr [rbp - 0x70], rcx
    *(uint64_t*)0x7fff001fedc0 = v5006;

    // 0x18055a3da: mov qword ptr [rbp - 8], rdi
    *(uint8_t*)0x7fff001fee2f = t344;
    *(uint8_t*)0x7fff001fee2e = t345;
    *(uint8_t*)0x7fff001fee2d = t346;
    *(uint8_t*)0x7fff001fee2c = t347;
    *(uint8_t*)0x7fff001fee2b = t348;
    *(uint8_t*)0x7fff001fee2a = t349;
    *(uint8_t*)0x7fff001fee29 = t350;
    *(uint64_t*)0x7fff001fee28 = v5230;

    // 0x18055a3f1: mov dword ptr [rbp - 0xbc], edi
    *(uint8_t*)0x7fff001fed77 = 0x98;
    *(uint8_t*)0x7fff001fed76 = 0x54;
    *(uint8_t*)0x7fff001fed75 = 0x45;
    *(uint8_t*)0x7fff001fed74 = 0xf2;
    *(uint32_t*)0x7fff001fed74 = 0x985445f2;

    // 0x18055a3fa: mov qword ptr [rbp - 0x10], r8
    *(uint64_t*)0x7fff001fee20 = v5271;

    // 0x18055a446: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x7d80e9b639e8a13a;

    // 0x18055a4a7: mov qword ptr [rbp - 0x98], r11
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v5478;

    // 0x18055a4d7: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5544;

    // 0x18055a501: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v5599;

    // 0x18055a54d: mov qword ptr [rbp - 0xf0], rsi
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v5690;

    // 0x18055a5b1: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x7911add1b6897fae;

    // 0x18055a5b8: mov qword ptr [rbp - 0x60], r8
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v5828;

    // 0x18055a5ed: movups xmmword ptr [rcx + rdx], xmm0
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
    *(uint128_t*)0x7fff001fec90 = 0x0;

    // 0x18055a604: mov qword ptr [rbp - 0x50], r10
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v5914;

    // 0x18055a612: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fedb7 = 0x69;
    *(uint8_t*)0x7fff001fedb6 = 0x81;
    *(uint8_t*)0x7fff001fedb5 = 0x69;
    *(uint8_t*)0x7fff001fedb4 = 0xde;
    *(uint8_t*)0x7fff001fedb3 = 0xf6;
    *(uint8_t*)0x7fff001fedb2 = 0x29;
    *(uint8_t*)0x7fff001fedb1 = 0xc;
    *(uint64_t*)0x7fff001fedb0 = v5943;

    // 0x18055a63d: mov qword ptr [rbp - 0x30], rbx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v6005;

    // 0x18055a659: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v6044;

    // 0x18055a6a5: mov ecx, esi
    *(bytes<0>*)<sym> = t351;

    // 0x18055a6e4: mov ecx, esi
    *(bytes<0>*)<sym> = t352;

    // 0x18055a724: mov ecx, esi
    *(bytes<0>*)<sym> = t353;

    // 0x18055a75e: mov qword ptr [rbp - 0x18], r9
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v6327;

    // 0x18055a7a4: movups xmmword ptr [r14 + rcx], xmm1
    *(uint8_t*)0xf = 0x0;
    *(uint8_t*)0xe = 0x0;
    *(uint8_t*)0xd = 0x0;
    *(uint8_t*)0xc = 0x0;
    *(uint8_t*)0xb = 0x0;
    *(uint8_t*)0xa = 0x0;
    *(uint8_t*)0x9 = 0x0;
    *(uint8_t*)0x8 = 0x0;
    *(uint128_t*)0x0 = 0x0;

    // 0x18055a7b0: mov ecx, esi
    *(bytes<0>*)<sym> = t354;

    // 0x18055a7ce: cmp r14, rcx
    *(bytes<0>*)<sym> = t355;

    // 0x18055a806: mov qword ptr [rdx + rcx], r12
    *(uint8_t*)0x17 = 0x0;
    *(uint8_t*)0x16 = 0x0;
    *(uint8_t*)0x15 = 0x0;
    *(uint8_t*)0x14 = 0x0;
    *(uint8_t*)0x13 = 0x0;
    *(uint8_t*)0x12 = 0x0;
    *(uint8_t*)0x11 = 0x0;
    *(uint64_t*)0x10 = v6503;

    // 0x18055a811: mov ecx, esi
    *(bytes<0>*)<sym> = t356;

    // 0x18055a83e: mov dword ptr [rsi + rdi], ecx
    *(uint8_t*)0x7fff001fec93 = 0xa8;
    *(uint8_t*)0x7fff001fec92 = 0x5a;
    *(uint8_t*)0x7fff001fec91 = 0x46;
    *(uint32_t*)0x7fff001fec90 = 0xa85a4642;

    // 0x18055a84b: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = t357;
    *(uint8_t*)0x7fff001fedbe = t358;
    *(uint8_t*)0x7fff001fedbd = t359;
    *(uint8_t*)0x7fff001fedbc = t360;
    *(uint8_t*)0x7fff001fedbb = t361;
    *(uint8_t*)0x7fff001fedba = t362;
    *(uint8_t*)0x7fff001fedb9 = t363;
    *(uint64_t*)0x7fff001fedb8 = v6572;

    // 0x18055a86b: movzx ecx, r9b
    *(bytes<0>*)<sym> = t364;
    *(bytes<0>*)<sym> = t365;

    // 0x18055a86f: and r14d, ecx
    *(bytes<0>*)<sym> = t366;

    // 0x18055a896: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t367;
    *(uint8_t*)0x7fff001fedf6 = t368;
    *(uint8_t*)0x7fff001fedf5 = t369;
    *(uint8_t*)0x7fff001fedf4 = t370;
    *(uint8_t*)0x7fff001fedf3 = t371;
    *(uint8_t*)0x7fff001fedf2 = t372;
    *(uint8_t*)0x7fff001fedf1 = t373;
    *(uint64_t*)0x7fff001fedf0 = v6692;

    // 0x18055a8c0: mov qword ptr [rbp - 0x10], r14
    *(uint8_t*)0x7fff001fee27 = t374;
    *(uint8_t*)0x7fff001fee26 = t375;
    *(uint8_t*)0x7fff001fee25 = t376;
    *(uint8_t*)0x7fff001fee24 = t377;
    *(uint8_t*)0x7fff001fee23 = t378;
    *(uint8_t*)0x7fff001fee22 = t379;
    *(uint8_t*)0x7fff001fee21 = t380;
    *(uint64_t*)0x7fff001fee20 = v6639;

    // 0x18055a8cb: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t381;
    *(uint8_t*)0x7fff001fedce = t382;
    *(uint8_t*)0x7fff001fedcd = t383;
    *(uint8_t*)0x7fff001fedcc = t384;
    *(uint8_t*)0x7fff001fedcb = t385;
    *(uint8_t*)0x7fff001fedca = t386;
    *(uint8_t*)0x7fff001fedc9 = t387;
    *(uint64_t*)0x7fff001fedc8 = v6760;

    // 0x18055a8d9: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = t388;
    *(uint8_t*)0x7fff001fed7e = t389;
    *(uint8_t*)0x7fff001fed7d = t390;
    *(uint8_t*)0x7fff001fed7c = t391;
    *(uint8_t*)0x7fff001fed7b = t392;
    *(uint8_t*)0x7fff001fed7a = t393;
    *(uint8_t*)0x7fff001fed79 = t394;
    *(uint64_t*)0x7fff001fed78 = v6787;

    // 0x18055a8fb: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2f = t395;
    *(uint8_t*)0x7fff001fee2e = t396;
    *(uint8_t*)0x7fff001fee2d = t397;
    *(uint8_t*)0x7fff001fee2c = t398;
    *(uint8_t*)0x7fff001fee2b = t399;
    *(uint8_t*)0x7fff001fee2a = t400;
    *(uint8_t*)0x7fff001fee29 = t401;
    *(uint64_t*)0x7fff001fee28 = v6813;

    // 0x18055a988: mov qword ptr [rbp - 0x58], r13
    *(uint8_t*)0x7fff001feddf = t402;
    *(uint8_t*)0x7fff001fedde = t403;
    *(uint8_t*)0x7fff001feddd = t404;
    *(uint8_t*)0x7fff001feddc = t405;
    *(uint8_t*)0x7fff001feddb = t406;
    *(uint8_t*)0x7fff001fedda = t407;
    *(uint8_t*)0x7fff001fedd9 = t408;
    *(uint64_t*)0x7fff001fedd8 = v6990;

    // 0x18055aa01: mov qword ptr [rbp - 0x90], rdi
    *(uint8_t*)0x7fff001feda7 = 0xf8;
    *(uint8_t*)0x7fff001feda6 = 0x9;
    *(uint8_t*)0x7fff001feda5 = 0xf9;
    *(uint8_t*)0x7fff001feda4 = 0x2e;
    *(uint8_t*)0x7fff001feda3 = 0x34;
    *(uint8_t*)0x7fff001feda2 = 0x51;
    *(uint8_t*)0x7fff001feda1 = 0x21;
    *(uint64_t*)0x7fff001feda0 = v7107;

    // 0x18055aadb: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = t409;
    *(uint8_t*)0x7fff001fed96 = t410;
    *(uint8_t*)0x7fff001fed95 = t411;
    *(uint8_t*)0x7fff001fed94 = t412;
    *(uint8_t*)0x7fff001fed93 = t413;
    *(uint8_t*)0x7fff001fed92 = t414;
    *(uint8_t*)0x7fff001fed91 = t415;
    *(uint64_t*)0x7fff001fed90 = v7416;

    // 0x18055ab26: mov edx, r8d
    *(bytes<0>*)<sym> = t416;

    // 0x18055ab29: and edx, eax
    *(bytes<0>*)<sym> = t417;

    // 0x18055ab31: lea ecx, [rcx + rdx*2]
    *(bytes<0>*)<sym> = t418;

    // 0x18055ab3c: mov qword ptr [rbp - 8], rdx
    *(uint8_t*)0x7fff001fee2f = t419;
    *(uint8_t*)0x7fff001fee2e = t420;
    *(uint8_t*)0x7fff001fee2d = t421;
    *(uint8_t*)0x7fff001fee2c = t422;
    *(uint8_t*)0x7fff001fee2b = t423;
    *(uint8_t*)0x7fff001fee2a = t424;
    *(uint8_t*)0x7fff001fee29 = t425;
    *(uint64_t*)0x7fff001fee28 = v7528;

    // 0x18055ab40: mov qword ptr [rbp - 0x70], r9
    *(uint8_t*)0x7fff001fedc7 = t426;
    *(uint8_t*)0x7fff001fedc6 = t427;
    *(uint8_t*)0x7fff001fedc5 = t428;
    *(uint8_t*)0x7fff001fedc4 = t429;
    *(uint8_t*)0x7fff001fedc3 = t430;
    *(uint8_t*)0x7fff001fedc2 = t431;
    *(uint8_t*)0x7fff001fedc1 = t432;
    *(uint64_t*)0x7fff001fedc0 = v7473;

    // 0x18055ab5f: mov qword ptr [rbp - 0x88], rsi
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v7594;

    // 0x18055ab69: mov qword ptr [rbp - 0xa8], rdx
    *(uint8_t*)0x7fff001fed8f = t433;
    *(uint8_t*)0x7fff001fed8e = t434;
    *(uint8_t*)0x7fff001fed8d = t435;
    *(uint8_t*)0x7fff001fed8c = t436;
    *(uint8_t*)0x7fff001fed8b = t437;
    *(uint8_t*)0x7fff001fed8a = t438;
    *(uint8_t*)0x7fff001fed89 = t439;
    *(uint64_t*)0x7fff001fed88 = v7609;

    // 0x18055ab70: lea edi, [r8 + rax]
    *(bytes<0>*)<sym> = t440;

    // 0x18055ab7a: and edi, r14d
    *(bytes<0>*)<sym> = t441;

    // 0x18055ab7d: neg ecx
    *(bytes<0>*)<sym> = t442;

    // 0x18055ab7f: lea r12d, [r8 + rcx]
    *(bytes<0>*)<sym> = t443;

    // 0x18055ab83: add r12d, 0xb30ae
    *(bytes<0>*)<sym> = t444;

    // 0x18055ab8a: and r12d, r14d
    *(bytes<0>*)<sym> = t445;

    // 0x18055ab9b: and ecx, 0x1b82f6c
    *(bytes<0>*)<sym> = t446;

    // 0x18055aba4: cmp edi, eax
    *(bytes<0>*)<sym> = t447;

    // 0x18055abac: cmp r12d, edi
    *(bytes<0>*)<sym> = t448;

    // 0x18055abb2: add esi, r9d
    *(bytes<0>*)<sym> = t449;

    // 0x18055abba: lea r10d, [rsi + rax]
    *(bytes<0>*)<sym> = t450;

    // 0x18055abc1: and edi, r14d
    *(bytes<0>*)<sym> = t451;

    // 0x18055abc4: sub r10d, ecx
    *(bytes<0>*)<sym> = t452;

    // 0x18055abc7: sub r10d, ebx
    *(bytes<0>*)<sym> = t453;

    // 0x18055abca: and r14d, r10d
    *(bytes<0>*)<sym> = t454;

    // 0x18055abdf: and r8d, 0x181d
    *(bytes<0>*)<sym> = t455;

    // 0x18055abe8: cmp edi, eax
    *(bytes<0>*)<sym> = t456;

    // 0x18055abef: test esi, 0x1ffffff
    *(bytes<0>*)<sym> = t457;

    // 0x18055abf8: and eax, r9d
    *(bytes<0>*)<sym> = t458;

    // 0x18055abfb: or eax, edx
    *(bytes<0>*)<sym> = t459;

    // 0x18055abfd: or ecx, ebx
    *(bytes<0>*)<sym> = t460;

    // 0x18055abff: neg ecx
    *(bytes<0>*)<sym> = t461;

    // 0x18055ac03: test ecx, 0x1ffffff
    *(bytes<0>*)<sym> = t462;

    // 0x18055ac0c: and edx, ebx
    *(bytes<0>*)<sym> = t463;

    // 0x18055ac10: cmp r14d, edi
    *(bytes<0>*)<sym> = t464;

    // 0x18055ac16: or ecx, edx
    *(bytes<0>*)<sym> = t465;

    // 0x18055ac18: add ecx, r8d
    *(bytes<0>*)<sym> = t466;

    // 0x18055ac1b: add eax, r10d
    *(bytes<0>*)<sym> = t467;

    // 0x18055ac1e: sub eax, ecx
    *(bytes<0>*)<sym> = t468;

    // 0x18055ac34: add eax, 0xc0e
    *(bytes<0>*)<sym> = t469;

    // 0x18055ad4c: mov qword ptr [r12], r9
    *(uint8_t*)0x7fff001fee47 = t470;
    *(uint8_t*)0x7fff001fee46 = t471;
    *(uint8_t*)0x7fff001fee45 = t472;
    *(uint8_t*)0x7fff001fee44 = t473;
    *(uint8_t*)0x7fff001fee43 = t474;
    *(uint8_t*)0x7fff001fee42 = t475;
    *(uint8_t*)0x7fff001fee41 = t476;
    *(uint64_t*)0x7fff001fee40 = v8288;

    // 0x18055ad54: mov qword ptr [r12 + 8], r9
    *(uint8_t*)0x7fff001fee4f = t477;
    *(uint8_t*)0x7fff001fee4e = t478;
    *(uint8_t*)0x7fff001fee4d = t479;
    *(uint8_t*)0x7fff001fee4c = t480;
    *(uint8_t*)0x7fff001fee4b = t481;
    *(uint8_t*)0x7fff001fee4a = t482;
    *(uint8_t*)0x7fff001fee49 = t483;
    *(uint64_t*)0x7fff001fee48 = v8301;

    // 0x18055ad5d: mov qword ptr [r12 + 0x38], r9
    *(uint8_t*)0x7fff001fee7f = t484;
    *(uint8_t*)0x7fff001fee7e = t485;
    *(uint8_t*)0x7fff001fee7d = t486;
    *(uint8_t*)0x7fff001fee7c = t487;
    *(uint8_t*)0x7fff001fee7b = t488;
    *(uint8_t*)0x7fff001fee7a = t489;
    *(uint8_t*)0x7fff001fee79 = t490;
    *(uint64_t*)0x7fff001fee78 = v8314;

    // 0x18055ad69: mov qword ptr [r12 + 0x78], r9
    *(uint8_t*)0x7fff001feebf = t491;
    *(uint8_t*)0x7fff001feebe = t492;
    *(uint8_t*)0x7fff001feebd = t493;
    *(uint8_t*)0x7fff001feebc = t494;
    *(uint8_t*)0x7fff001feebb = t495;
    *(uint8_t*)0x7fff001feeba = t496;
    *(uint8_t*)0x7fff001feeb9 = t497;
    *(uint64_t*)0x7fff001feeb8 = v8327;

    // 0x18055ad6e: mov qword ptr [r12 + 0x80], r11
    *(uint8_t*)0x7fff001feec7 = t498;
    *(uint8_t*)0x7fff001feec6 = t499;
    *(uint8_t*)0x7fff001feec5 = t500;
    *(uint8_t*)0x7fff001feec4 = t501;
    *(uint8_t*)0x7fff001feec3 = t502;
    *(uint8_t*)0x7fff001feec2 = t503;
    *(uint8_t*)0x7fff001feec1 = t504;
    *(uint64_t*)0x7fff001feec0 = v8061;

    // 0x18055ad76: mov qword ptr [r12 + 0xc0], rdi
    *(uint8_t*)0x7fff001fef07 = t505;
    *(uint8_t*)0x7fff001fef06 = t506;
    *(uint8_t*)0x7fff001fef05 = t507;
    *(uint8_t*)0x7fff001fef04 = t508;
    *(uint8_t*)0x7fff001fef03 = t509;
    *(uint8_t*)0x7fff001fef02 = t510;
    *(uint8_t*)0x7fff001fef01 = t511;
    *(uint64_t*)0x7fff001fef00 = v8085;

    // 0x18055ad7e: mov qword ptr [r12 + 0xc8], rcx
    *(uint8_t*)0x7fff001fef0f = t512;
    *(uint8_t*)0x7fff001fef0e = t513;
    *(uint8_t*)0x7fff001fef0d = t514;
    *(uint8_t*)0x7fff001fef0c = t515;
    *(uint8_t*)0x7fff001fef0b = t516;
    *(uint8_t*)0x7fff001fef0a = t517;
    *(uint8_t*)0x7fff001fef09 = t518;
    *(uint64_t*)0x7fff001fef08 = v8244;

    // 0x18055adba: mov qword ptr [r12 + 0x120], rdi
    *(uint8_t*)0x7fff001fef67 = t519;
    *(uint8_t*)0x7fff001fef66 = t520;
    *(uint8_t*)0x7fff001fef65 = t521;
    *(uint8_t*)0x7fff001fef64 = t522;
    *(uint8_t*)0x7fff001fef63 = t523;
    *(uint8_t*)0x7fff001fef62 = t524;
    *(uint8_t*)0x7fff001fef61 = t525;
    *(uint64_t*)0x7fff001fef60 = v8412;

    // 0x18055ae54: mov qword ptr [r12 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t526;
    *(uint8_t*)0x7fff001fefb6 = t527;
    *(uint8_t*)0x7fff001fefb5 = t528;
    *(uint8_t*)0x7fff001fefb4 = t529;
    *(uint8_t*)0x7fff001fefb3 = t530;
    *(uint8_t*)0x7fff001fefb2 = t531;
    *(uint8_t*)0x7fff001fefb1 = t532;
    *(uint64_t*)0x7fff001fefb0 = v8571;

    // 0x18055ae6a: or eax, r11d
    *(bytes<0>*)<sym> = t533;

    // 0x18055ae7e: mov qword ptr [r12 + 0x188], rdi
    *(uint64_t*)0x7fff001fefc8 = v8651;

    // 0x18055ae86: mov qword ptr [r12 + 0x180], rcx
    *(uint64_t*)0x7fff001fefc0 = v8643;

    // 0x18055aeed: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t534;
    *(uint8_t*)0x7fff001fefde = t535;
    *(uint8_t*)0x7fff001fefdd = t536;
    *(uint8_t*)0x7fff001fefdc = t537;
    *(uint8_t*)0x7fff001fefdb = t538;
    *(uint8_t*)0x7fff001fefda = t539;
    *(uint8_t*)0x7fff001fefd9 = t540;
    *(uint64_t*)0x7fff001fefd8 = v8771;

    // 0x18040001b: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x40;
    *(uint8_t*)0x7fff001fee39 = 0x0;
    *(uint64_t*)0x7fff001fee38 = 0x180400020;

    // 0x180400028: call 0x18006d770
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x40;
    *(uint8_t*)0x7fff001feff9 = 0x0;
    *(uint64_t*)0x7fff001feff8 = 0x18040002d;

    // 0x18006d770: push r15
    *(uint8_t*)0x7fff001feff7 = t541;
    *(uint8_t*)0x7fff001feff6 = t542;
    *(uint8_t*)0x7fff001feff5 = t543;
    *(uint8_t*)0x7fff001feff4 = t544;
    *(uint8_t*)0x7fff001feff3 = t545;
    *(uint8_t*)0x7fff001feff2 = t546;
    *(uint8_t*)0x7fff001feff1 = t547;
    *(uint64_t*)0x7fff001feff0 = v9042;

    // 0x18006d772: push r14
    *(uint8_t*)0x7fff001fefef = t548;
    *(uint8_t*)0x7fff001fefee = t549;
    *(uint8_t*)0x7fff001fefed = t550;
    *(uint8_t*)0x7fff001fefec = t551;
    *(uint8_t*)0x7fff001fefeb = t552;
    *(uint8_t*)0x7fff001fefea = t553;
    *(uint8_t*)0x7fff001fefe9 = t554;
    *(uint64_t*)0x7fff001fefe8 = v9046;

    // 0x18006d774: push r13
    *(uint8_t*)0x7fff001fefe7 = t555;
    *(uint8_t*)0x7fff001fefe6 = t556;
    *(uint8_t*)0x7fff001fefe5 = t557;
    *(uint8_t*)0x7fff001fefe4 = t558;
    *(uint8_t*)0x7fff001fefe3 = t559;
    *(uint8_t*)0x7fff001fefe2 = t560;
    *(uint8_t*)0x7fff001fefe1 = t561;
    *(uint64_t*)0x7fff001fefe0 = v9066;

    // 0x18006d776: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v9056;

    // 0x18006d778: push rsi
    *(uint8_t*)0x7fff001fefd7 = t562;
    *(uint8_t*)0x7fff001fefd6 = t563;
    *(uint8_t*)0x7fff001fefd5 = t564;
    *(uint8_t*)0x7fff001fefd4 = t565;
    *(uint8_t*)0x7fff001fefd3 = t566;
    *(uint8_t*)0x7fff001fefd2 = t567;
    *(uint8_t*)0x7fff001fefd1 = t568;
    *(uint64_t*)0x7fff001fefd0 = v9062;

    // 0x18006d779: push rdi
    *(uint8_t*)0x7fff001fefcf = t569;
    *(uint8_t*)0x7fff001fefce = t570;
    *(uint8_t*)0x7fff001fefcd = t571;
    *(uint8_t*)0x7fff001fefcc = t572;
    *(uint8_t*)0x7fff001fefcb = t573;
    *(uint8_t*)0x7fff001fefca = t574;
    *(uint8_t*)0x7fff001fefc9 = t575;
    *(uint64_t*)0x7fff001fefc8 = v9020;

    // 0x18006d77a: push rbx
    *(uint8_t*)0x7fff001fefc7 = t576;
    *(uint8_t*)0x7fff001fefc6 = t577;
    *(uint8_t*)0x7fff001fefc5 = t578;
    *(uint8_t*)0x7fff001fefc4 = t579;
    *(uint8_t*)0x7fff001fefc3 = t580;
    *(uint8_t*)0x7fff001fefc2 = t581;
    *(uint8_t*)0x7fff001fefc1 = t582;
    *(uint64_t*)0x7fff001fefc0 = v9054;

    // 0x18006d7bf: mov qword ptr [rcx], 0
    *(uint8_t*)0x7 = 0x0;
    *(uint8_t*)0x6 = 0x0;
    *(uint8_t*)0x5 = 0x0;
    *(uint8_t*)0x4 = 0x0;
    *(uint8_t*)0x3 = 0x0;
    *(uint8_t*)0x2 = 0x0;
    *(uint8_t*)0x1 = 0x0;
    *(uint64_t*)0x0 = 0x0;

    // 0x18006d802: test r9, r9
    *(bytes<0>*)<sym> = 0x0;

    // 0xae0cea6c12c975a1: add byte ptr [rax], al
    *(uint8_t*)0xae0cea6c12c975a1 = t583;
    *(uint8_t*)0xae0cea6c12c975a1 = t583;

    // 0xae0cea6c12c975a3: add byte ptr [rax], al
    *(uint8_t*)0xae0cea6c12c975a1 = t584;
    *(uint8_t*)0xae0cea6c12c975a1 = t584;

    // 0xae0cea6c12c975a5: add byte ptr [rax], al
    *(uint8_t*)0xae0cea6c12c975a1 = t585;
    *(uint8_t*)0xae0cea6c12c975a1 = t585;

    // 0xae0cea6c12c975a7: add byte ptr [rax], al
    *(uint8_t*)0xae0cea6c12c975a1 = t586;
    *(uint8_t*)0xae0cea6c12c975a1 = t586;

    // 0xae0cea6c12c975a9: add byte ptr [rax], al
    *(uint8_t*)0xae0cea6c12c975a1 = t587;
    *(uint8_t*)0xae0cea6c12c975a1 = t587;

    // 0xae0cea6c12c975ab: add byte ptr [rax], al
    *(uint8_t*)0xae0cea6c12c975a1 = t588;
    *(uint8_t*)0xae0cea6c12c975a1 = t588;

    // 0xae0cea6c12c975ad: add byte ptr [rax], al
    *(uint8_t*)0xae0cea6c12c975a1 = t589;
    *(uint8_t*)0xae0cea6c12c975a1 = t589;

    // 0xae0cea6c12c975af: add byte ptr [rax], al
    *(uint8_t*)0xae0cea6c12c975a1 = t590;
    *(uint8_t*)0xae0cea6c12c975a1 = t590;

    // 0xae0cea6c12c975b1: add byte ptr [rax], al
    *(uint8_t*)0xae0cea6c12c975a1 = t591;
    *(uint8_t*)0xae0cea6c12c975a1 = t591;

    // 0xae0cea6c12c975b3: add byte ptr [rax], al
    *(uint8_t*)0xae0cea6c12c975a1 = t592;
    *(uint8_t*)0xae0cea6c12c975a1 = t592;

    // 0xae0cea6c12c975b5: add byte ptr [rax], al
    *(uint8_t*)0xae0cea6c12c975a1 = t593;
    *(uint8_t*)0xae0cea6c12c975a1 = t593;

    // 0xae0cea6c12c975b7: add byte ptr [rax], al
    *(uint8_t*)0xae0cea6c12c975a1 = t594;
    *(uint8_t*)0xae0cea6c12c975a1 = t594;

    // 0xae0cea6c12c975b9: add byte ptr [rax], al
    *(uint8_t*)0xae0cea6c12c975a1 = t595;
    *(uint8_t*)0xae0cea6c12c975a1 = t595;

    // 0xae0cea6c12c975bb: add byte ptr [rax], al
    *(uint8_t*)0xae0cea6c12c975a1 = t596;
    *(uint8_t*)0xae0cea6c12c975a1 = t596;

    // 0xae0cea6c12c975bd: add byte ptr [rax], al
    *(uint8_t*)0xae0cea6c12c975a1 = t597;
    *(uint8_t*)0xae0cea6c12c975a1 = t597;

    // 0xae0cea6c12c975bf: add byte ptr [rax], al
    *(uint8_t*)0xae0cea6c12c975a1 = t598;
    *(uint8_t*)0xae0cea6c12c975a1 = t598;

    // 0xae0cea6c12c975c1: add byte ptr [rax], al
    *(uint8_t*)0xae0cea6c12c975a1 = t599;
    *(uint8_t*)0xae0cea6c12c975a1 = t599;

    // 0xae0cea6c12c975c3: add byte ptr [rax], al
    *(uint8_t*)0xae0cea6c12c975a1 = t600;
    *(uint8_t*)0xae0cea6c12c975a1 = t600;

    // 0xae0cea6c12c975c5: add byte ptr [rax], al
    *(uint8_t*)0xae0cea6c12c975a1 = t601;
    *(uint8_t*)0xae0cea6c12c975a1 = t601;

    // 0xae0cea6c12c975c7: add byte ptr [rax], al
    *(uint8_t*)0xae0cea6c12c975a1 = t602;
    *(uint8_t*)0xae0cea6c12c975a1 = t602;

    // 0xae0cea6c12c975c9: add byte ptr [rax], al
    *(uint8_t*)0xae0cea6c12c975a1 = t603;
    *(uint8_t*)0xae0cea6c12c975a1 = t603;

    // 0xae0cea6c12c975cb: add byte ptr [rax], al
    *(uint8_t*)0xae0cea6c12c975a1 = t604;
    *(uint8_t*)0xae0cea6c12c975a1 = t604;

    // 0xae0cea6c12c975cd: add byte ptr [rax], al
    *(uint8_t*)0xae0cea6c12c975a1 = t605;
    *(uint8_t*)0xae0cea6c12c975a1 = t605;

    // 0xae0cea6c12c975cf: add byte ptr [rax], al
    *(uint8_t*)0xae0cea6c12c975a1 = t606;
    *(uint8_t*)0xae0cea6c12c975a1 = t606;

    // 0xae0cea6c12c975d1: add byte ptr [rax], al
    *(uint8_t*)0xae0cea6c12c975a1 = t607;
    *(uint8_t*)0xae0cea6c12c975a1 = t607;

    // 0xae0cea6c12c975d3: add byte ptr [rax], al
    *(uint8_t*)0xae0cea6c12c975a1 = t608;
    *(uint8_t*)0xae0cea6c12c975a1 = t608;

    // 0xae0cea6c12c975d5: add byte ptr [rax], al
    *(uint8_t*)0xae0cea6c12c975a1 = t609;
    *(uint8_t*)0xae0cea6c12c975a1 = t609;

    // 0xae0cea6c12c975d7: add byte ptr [rax], al
    *(uint8_t*)0xae0cea6c12c975a1 = t610;
    *(uint8_t*)0xae0cea6c12c975a1 = t610;

    // 0xae0cea6c12c975d9: add byte ptr [rax], al
    *(uint8_t*)0xae0cea6c12c975a1 = t611;
    *(uint8_t*)0xae0cea6c12c975a1 = t611;

    // 0xae0cea6c12c975db: add byte ptr [rax], al
    *(uint8_t*)0xae0cea6c12c975a1 = t612;
    *(uint8_t*)0xae0cea6c12c975a1 = t612;

    // 0xae0cea6c12c975dd: add byte ptr [rax], al
    *(uint8_t*)0xae0cea6c12c975a1 = t613;
    *(uint8_t*)0xae0cea6c12c975a1 = t613;

    // 0xae0cea6c12c975df: add byte ptr [rax], al
    *(uint8_t*)0xae0cea6c12c975a1 = t614;
    *(uint8_t*)0xae0cea6c12c975a1 = t614;

    // 0xae0cea6c12c975e1: add byte ptr [rax], al
    *(uint8_t*)0xae0cea6c12c975a1 = t615;
    *(uint8_t*)0xae0cea6c12c975a1 = t615;

    // 0xae0cea6c12c975e3: add byte ptr [rax], al
    *(uint8_t*)0xae0cea6c12c975a1 = t616;
    *(uint8_t*)0xae0cea6c12c975a1 = t616;

    // 0xae0cea6c12c975e5: add byte ptr [rax], al
    *(uint8_t*)0xae0cea6c12c975a1 = t617;
    *(uint8_t*)0xae0cea6c12c975a1 = t617;

    // 0xae0cea6c12c975e7: add byte ptr [rax], al
    *(uint8_t*)0xae0cea6c12c975a1 = t618;
    *(uint8_t*)0xae0cea6c12c975a1 = t618;

    // 0xae0cea6c12c975e9: add byte ptr [rax], al
    *(uint8_t*)0xae0cea6c12c975a1 = t619;
    *(uint8_t*)0xae0cea6c12c975a1 = t619;

    // 0xae0cea6c12c975eb: add byte ptr [rax], al
    *(uint8_t*)0xae0cea6c12c975a1 = t620;
    *(uint8_t*)0xae0cea6c12c975a1 = t620;

    // 0xae0cea6c12c975ed: add byte ptr [rax], al
    *(uint8_t*)0xae0cea6c12c975a1 = t621;
    *(uint8_t*)0xae0cea6c12c975a1 = t621;

    // 0xae0cea6c12c975ef: add byte ptr [rax], al
    *(uint8_t*)0xae0cea6c12c975a1 = t622;
    *(uint8_t*)0xae0cea6c12c975a1 = t622;

    // 0xae0cea6c12c975f1: add byte ptr [rax], al
    *(uint8_t*)0xae0cea6c12c975a1 = t623;
    *(uint8_t*)0xae0cea6c12c975a1 = t623;

    // 0xae0cea6c12c975f3: add byte ptr [rax], al
    *(uint8_t*)0xae0cea6c12c975a1 = t624;
    *(uint8_t*)0xae0cea6c12c975a1 = t624;

    // 0xae0cea6c12c975f5: add byte ptr [rax], al
    *(uint8_t*)0xae0cea6c12c975a1 = t625;
    *(uint8_t*)0xae0cea6c12c975a1 = t625;
```
