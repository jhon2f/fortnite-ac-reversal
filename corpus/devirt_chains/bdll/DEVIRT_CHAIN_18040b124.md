# Devirtualized pseudocode — chain bdll_18040b124

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x18040b124` |
| seed | `0x695f249753bf8621` |
| insns_emulated | `3808` |
| expected_insns | `1069` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xb0298e54db681b37` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1056 |
| raw mem_writes | 6542 |
| stmts after lifting | 2470 |
| constant-only writes before fold | 1474 |
| constant-only writes after fold  | 1474 |
| byte-stores coalesced | 133 |
| stmts killed by DCE | 885 |
| CSE duplicate RHS avoided | 53 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.52 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x1076e07c237d7c81
   rdx = 0x10
   r12 = 0x0
   r13 = 0x0
   rsp = 0x7fff001fef48
   rip = 0xb0298e54db681b39
```

## CSE common sub-expressions

```
    t1 = (v3307 ^ v2053)
    t2 = (v5433 ^ v5429)
    t3 = (v5435 * v5429)
    t4 = (v5446 >> 0x3c)
    t5 = (v5455 >> 0x20)
    t6 = (v5457 >> (zext<64>(extract<7:0>(v5448)) & 0x3f))
    t7 = (v5473 ^ v5471)
    t8 = (v5475 * v5471)
    t9 = (v5486 >> 0x3c)
   t10 = (v5495 >> 0x20)
   t11 = (v5497 >> (zext<64>(extract<7:0>(v5488)) & 0x3f))
   t12 = (v5464 ^ v5442)
   t13 = (v5511 * v5429)
   t14 = (v5504 ^ v5482)
   t15 = (v5522 * v5471)
   t16 = (v5518 ^ v5529)
   t17 = (v5540 ^ v5533)
   t18 = (v5564 ^ v5562)
   t19 = (v5566 * v5562)
   t20 = (v5577 >> 0x3c)
   t21 = (v5586 >> 0x20)
   t22 = (v5588 >> (zext<64>(extract<7:0>(v5579)) & 0x3f))
   t23 = (v5595 ^ v5573)
   t24 = (v5602 * v5562)
   t25 = (v5609 ^ v5529)
   t26 = (v5620 ^ v5613)
   t27 = (v5644 ^ v5642)
   t28 = (v5646 * v5642)
   t29 = (v5657 >> 0x3c)
   t30 = (v5666 >> 0x20)
   t31 = (v5668 >> (zext<64>(extract<7:0>(v5659)) & 0x3f))
   t32 = (v5675 ^ v5653)
   t33 = (v5682 * v5642)
   t34 = (v5689 ^ v5529)
   t35 = (v5700 ^ v5693)
   t36 = (v5768 | v5549)
   t37 = (v5770 | v5709)
   t38 = concat(extract<63:8>(v5777), ((v5782 == 1) ? 0x1 : 0x0))
   t39 = concat(extract<63:8>(v5777), (((v5782 == 1) ? 0x1 : 0x0) | v5202))
   t40 = zext<?>(v5794)
   t41 = zext<?>(v5797)
   t42 = (v5896 | v5755)
   t43 = (v5738 * v5898)
   t44 = (v5922 - v5920)
   t45 = (v5924 + v5943)
   t46 = (v5999 - v5920)
   t47 = (v6001 - v5953)
   t48 = (v6365 - v5920)
   t49 = (v6367 - v5953)
   t50 = (v6375 - v6188)
   t51 = (v6391 + v6383)
   t52 = (v6401 + v5916)
   t53 = (v6409 + v5953)
   t54 = (v6417 + v6188)
   t55 = (v6433 + v6425)
   t56 = -(v6703)
   t57 = (v6721 + v6703)
   t58 = -(v6941)
   t59 = (v6951 * v5798)
   t60 = (v6941 + v6959)
   t61 = (v6959 + v6721)
   t62 = (v6979 * v6703)
   t63 = (v6981 - v6971)
   t64 = -(v6971)
   t65 = (v6993 - v6703)
   t66 = (v7003 + v3449)
   t67 = (v6963 + v7021)
   t68 = (v7011 - v7021)
   t69 = (v6985 - v7021)
   t70 = (v7025 + v7051)
   t71 = (v7041 - v7051)
   t72 = (v7083 | v5622)
   t73 = (v7100 - v7098)
   t74 = (v7085 | v5542)
   t75 = concat(extract<63:8>(v7119), ((v7124 == 0) ? 0x1 : 0x0))
   t76 = concat(0x0, (0xfe & ((v7124 == 0) ? 0x1 : 0x0)))
   t77 = concat(0x0, ((0xfe & ((v7124 == 0) ? 0x1 : 0x0)) & 0x7e))
   t78 = zext<?>(v7154)
   t79 = zext<?>(v7168)
   t80 = (v7169 * v7102)
   t81 = -(v7098)
   t82 = (v7176 + v7098)
   t83 = (v7182 - v7176)
   t84 = (v7102 - v7176)
   t85 = (v7190 + v7208)
   t86 = (v7220 - v7208)
   t87 = (v7342 - v7349)
   t88 = (v7349 + v7392)
   t89 = -(v7396)
   t90 = (v7440 - v7421)
   t91 = (v7442 + v7433)
   t92 = (v7423 * v7458)
   t93 = (v7421 + v7460)
   t94 = (v7392 + v7460)
   t95 = (v7450 - v7460)
   t96 = -(v7466)
   t97 = (v7474 - v7492)
   t98 = (v7504 + v7496)
   t99 = (v7464 + v7492)
  t100 = (v7482 - v7492)
  t101 = (v7514 + v7530)
  t102 = (v7522 - v7530)
  t103 = -(v7610)
  t104 = (v7620 + v7610)
  t105 = -(v7633)
  t106 = (v7635 * v7458)
  t107 = (v7647 * v7610)
  t108 = (v7661 - v7633)
  t109 = (v7633 + v7643)
  t110 = (v7653 - v7643)
  t111 = (v7663 - v7643)
  t112 = (v7643 + v7620)
  t113 = (v7649 - v7695)
  t114 = (v7671 + v7713)
  t115 = (v7687 - v7713)
  t116 = (v7703 - v7713)
  t117 = (v7717 + v7741)
  t118 = (v7733 - v7741)
  t119 = concat(extract<63:8>(v7865), 0x0)
  t120 = (v8115 * v5898)
  t121 = -(v8123)
  t122 = (v8127 - v8137)
  t123 = (v8149 + v8141)
  t124 = (v8141 - v8159)
  t125 = (v8171 + v8163)
  t126 = (v8123 + v3339)
  t127 = (v8185 + v8137)
  t128 = (v8193 + v8159)
  t129 = (v8209 + v7784)
  t130 = (v8225 + v8217)
  t131 = (v8455 * v8453)
  t132 = (v8461 >> 0x20)
  t133 = (v8470 >> 0x3c)
  t134 = (v8463 >> (zext<64>(extract<7:0>(v8472)) & 0x3f))
  t135 = (v8457 ^ v8479)
  t136 = (v8517 * v8453)
  t137 = (v8524 ^ v8291)
  t138 = (v8579 * v8528)
  t139 = (v8585 ^ v8581)
  t140 = zext<?>(v8607)
  t141 = (v8617 * v8528)
  t142 = (v8623 ^ v8619)
  t143 = (((~(v8672) & ~(v8676)) == 1) ? v8625 : v8668)
  t144 = (v8680 * v8528)
  t145 = (v8686 ^ v8291)
  t146 = (v8699 ^ v8682)
  t147 = (v8713 * v8528)
  t148 = (v8719 - v8715)
  t149 = extract<63:56>(v2059)
  t150 = extract<55:48>(v2059)
  t151 = extract<47:40>(v2059)
  t152 = extract<39:32>(v2059)
  t153 = extract<31:24>(v2059)
  t154 = extract<23:16>(v2059)
  t155 = extract<15:8>(v2059)
  t156 = extract<63:56>(v2050)
  t157 = extract<55:48>(v2050)
  t158 = extract<47:40>(v2050)
  t159 = extract<39:32>(v2050)
  t160 = extract<31:24>(v2050)
  t161 = extract<23:16>(v2050)
  t162 = extract<15:8>(v2050)
  t163 = extract<63:56>(v2056)
  t164 = extract<55:48>(v2056)
  t165 = extract<47:40>(v2056)
  t166 = extract<39:32>(v2056)
  t167 = extract<31:24>(v2056)
  t168 = extract<23:16>(v2056)
  t169 = extract<15:8>(v2056)
  t170 = extract<63:56>(v2048)
  t171 = extract<55:48>(v2048)
  t172 = extract<47:40>(v2048)
  t173 = extract<39:32>(v2048)
  t174 = extract<31:24>(v2048)
  t175 = extract<23:16>(v2048)
  t176 = extract<15:8>(v2048)
  t177 = extract<63:56>(v2049)
  t178 = extract<55:48>(v2049)
  t179 = extract<47:40>(v2049)
  t180 = extract<39:32>(v2049)
  t181 = extract<31:24>(v2049)
  t182 = extract<23:16>(v2049)
  t183 = extract<15:8>(v2049)
  t184 = extract<63:56>(v2055)
  t185 = extract<55:48>(v2055)
  t186 = extract<47:40>(v2055)
  t187 = extract<39:32>(v2055)
  t188 = extract<31:24>(v2055)
  t189 = extract<23:16>(v2055)
  t190 = extract<15:8>(v2055)
  t191 = extract<63:56>(v2054)
  t192 = extract<55:48>(v2054)
  t193 = extract<47:40>(v2054)
  t194 = extract<39:32>(v2054)
  t195 = extract<31:24>(v2054)
  t196 = extract<23:16>(v2054)
  t197 = extract<15:8>(v2054)
  t198 = extract<63:56>(v2051)
  t199 = extract<55:48>(v2051)
  t200 = extract<47:40>(v2051)
  t201 = extract<39:32>(v2051)
  t202 = extract<31:24>(v2051)
  t203 = extract<23:16>(v2051)
  t204 = extract<15:8>(v2051)
  t205 = extract<63:56>(v2247)
  t206 = extract<55:48>(v2247)
  t207 = extract<47:40>(v2247)
  t208 = extract<39:32>(v2247)
  t209 = extract<31:24>(v2247)
  t210 = extract<23:16>(v2247)
  t211 = extract<15:8>(v2247)
  t212 = extract<63:56>(v2058)
  t213 = extract<55:48>(v2058)
  t214 = extract<47:40>(v2058)
  t215 = extract<39:32>(v2058)
  t216 = extract<31:24>(v2058)
  t217 = extract<23:16>(v2058)
  t218 = extract<15:8>(v2058)
  t219 = extract<63:56>(v2053)
  t220 = extract<55:48>(v2053)
  t221 = extract<47:40>(v2053)
  t222 = extract<39:32>(v2053)
  t223 = extract<31:24>(v2053)
  t224 = extract<23:16>(v2053)
  t225 = extract<15:8>(v2053)
  t226 = extract<63:56>(v2057)
  t227 = extract<55:48>(v2057)
  t228 = extract<47:40>(v2057)
  t229 = extract<39:32>(v2057)
  t230 = extract<31:24>(v2057)
  t231 = extract<23:16>(v2057)
  t232 = extract<15:8>(v2057)
  t233 = extract<63:56>(v3315)
  t234 = extract<55:48>(v3315)
  t235 = extract<47:40>(v3315)
  t236 = extract<39:32>(v3315)
  t237 = extract<31:24>(v3315)
  t238 = extract<23:16>(v3315)
  t239 = extract<15:8>(v3315)
  t240 = extract<63:56>(v3371)
  t241 = extract<55:48>(v3371)
  t242 = extract<47:40>(v3371)
  t243 = extract<39:32>(v3371)
  t244 = extract<31:24>(v3371)
  t245 = extract<23:16>(v3371)
  t246 = extract<15:8>(v3371)
  t247 = extract<63:56>(v3384)
  t248 = extract<55:48>(v3384)
  t249 = extract<47:40>(v3384)
  t250 = extract<39:32>(v3384)
  t251 = extract<31:24>(v3384)
  t252 = extract<23:16>(v3384)
  t253 = extract<15:8>(v3384)
  t254 = extract<63:56>(v3397)
  t255 = extract<55:48>(v3397)
  t256 = extract<47:40>(v3397)
  t257 = extract<39:32>(v3397)
  t258 = extract<31:24>(v3397)
  t259 = extract<23:16>(v3397)
  t260 = extract<15:8>(v3397)
  t261 = extract<63:56>(v3410)
  t262 = extract<55:48>(v3410)
  t263 = extract<47:40>(v3410)
  t264 = extract<39:32>(v3410)
  t265 = extract<31:24>(v3410)
  t266 = extract<23:16>(v3410)
  t267 = extract<15:8>(v3410)
  t268 = extract<63:56>(v3436)
  t269 = extract<55:48>(v3436)
  t270 = extract<47:40>(v3436)
  t271 = extract<39:32>(v3436)
  t272 = extract<31:24>(v3436)
  t273 = extract<23:16>(v3436)
  t274 = extract<15:8>(v3436)
  t275 = extract<63:56>(v3449)
  t276 = extract<55:48>(v3449)
  t277 = extract<47:40>(v3449)
  t278 = extract<39:32>(v3449)
  t279 = extract<31:24>(v3449)
  t280 = extract<23:16>(v3449)
  t281 = extract<15:8>(v3449)
  t282 = extract<63:56>(v3462)
  t283 = extract<55:48>(v3462)
  t284 = extract<47:40>(v3462)
  t285 = extract<39:32>(v3462)
  t286 = extract<31:24>(v3462)
  t287 = extract<23:16>(v3462)
  t288 = extract<15:8>(v3462)
  t289 = extract<63:56>(v3475)
  t290 = extract<55:48>(v3475)
  t291 = extract<47:40>(v3475)
  t292 = extract<39:32>(v3475)
  t293 = extract<31:24>(v3475)
  t294 = extract<23:16>(v3475)
  t295 = extract<15:8>(v3475)
  t296 = extract<63:56>(v5542)
  t297 = extract<55:48>(v5542)
  t298 = extract<47:40>(v5542)
  t299 = extract<39:32>(v5542)
  t300 = extract<31:24>(v5542)
  t301 = extract<23:16>(v5542)
  t302 = extract<15:8>(v5542)
  t303 = extract<63:56>(v5622)
  t304 = extract<55:48>(v5622)
  t305 = extract<47:40>(v5622)
  t306 = extract<39:32>(v5622)
  t307 = extract<31:24>(v5622)
  t308 = extract<23:16>(v5622)
  t309 = extract<15:8>(v5622)
  t310 = extract<63:56>(v5702)
  t311 = extract<55:48>(v5702)
  t312 = extract<47:40>(v5702)
  t313 = extract<39:32>(v5702)
  t314 = extract<31:24>(v5702)
  t315 = extract<23:16>(v5702)
  t316 = extract<15:8>(v5702)
  t317 = (((v5782 == 1) ? 0x1 : 0x0) | v5202)
  t318 = zext<?>(v5793)
  t319 = (v5794 & 0x1)
  t320 = extract<63:56>(v5798)
  t321 = extract<55:48>(v5798)
  t322 = extract<47:40>(v5798)
  t323 = extract<39:32>(v5798)
  t324 = extract<31:24>(v5797)
  t325 = extract<23:16>(v5797)
  t326 = extract<15:8>(v5797)
  t327 = extract<63:56>(v5898)
  t328 = extract<55:48>(v5898)
  t329 = extract<47:40>(v5898)
  t330 = extract<39:32>(v5898)
  t331 = extract<31:24>(v5898)
  t332 = extract<23:16>(v5898)
  t333 = extract<15:8>(v5898)
  t334 = extract<63:56>(v5920)
  t335 = extract<55:48>(v5920)
  t336 = extract<47:40>(v5920)
  t337 = extract<39:32>(v5920)
  t338 = extract<31:24>(v5920)
  t339 = extract<23:16>(v5920)
  t340 = extract<15:8>(v5920)
  t341 = extract<63:56>(v6449)
  t342 = extract<55:48>(v6449)
  t343 = extract<47:40>(v6449)
  t344 = extract<39:32>(v6449)
  t345 = extract<31:24>(v6449)
  t346 = extract<23:16>(v6449)
  t347 = extract<15:8>(v6449)
  t348 = ((0xfe & ((v7124 == 0) ? 0x1 : 0x0)) & 0x7e)
  t349 = zext<?>(v7153)
  t350 = extract<31:24>(v7154)
  t351 = extract<23:16>(v7154)
  t352 = extract<15:8>(v7154)
  t353 = (0x1 | v7154)
  t354 = extract<63:56>(v7234)
  t355 = extract<55:48>(v7234)
  t356 = extract<47:40>(v7234)
  t357 = extract<39:32>(v7234)
  t358 = extract<31:24>(v7234)
  t359 = extract<23:16>(v7234)
  t360 = extract<15:8>(v7234)
  t361 = extract<63:56>(v7784)
  t362 = extract<55:48>(v7784)
  t363 = extract<47:40>(v7784)
  t364 = extract<39:32>(v7784)
  t365 = extract<31:24>(v7784)
  t366 = extract<23:16>(v7784)
  t367 = extract<15:8>(v7784)
  t368 = extract<63:56>(v7075)
  t369 = extract<55:48>(v7075)
  t370 = extract<47:40>(v7075)
  t371 = extract<39:32>(v7075)
  t372 = extract<31:24>(v7075)
  t373 = extract<23:16>(v7075)
  t374 = extract<15:8>(v7075)
  t375 = extract<63:56>(v7808)
  t376 = extract<55:48>(v7808)
  t377 = extract<47:40>(v7808)
  t378 = extract<39:32>(v7808)
  t379 = extract<31:24>(v7808)
  t380 = extract<23:16>(v7808)
  t381 = extract<15:8>(v7808)
  t382 = extract<63:56>(v7556)
  t383 = extract<55:48>(v7556)
  t384 = extract<47:40>(v7556)
  t385 = extract<39:32>(v7556)
  t386 = extract<31:24>(v7556)
  t387 = extract<23:16>(v7556)
  t388 = extract<15:8>(v7556)
  t389 = extract<63:56>(v7765)
  t390 = extract<55:48>(v7765)
  t391 = extract<47:40>(v7765)
  t392 = extract<39:32>(v7765)
  t393 = extract<31:24>(v7765)
  t394 = extract<23:16>(v7765)
  t395 = extract<15:8>(v7765)
  t396 = extract<63:56>(v8285)
  t397 = extract<55:48>(v8285)
  t398 = extract<47:40>(v8285)
  t399 = extract<39:32>(v8285)
  t400 = extract<31:24>(v8285)
  t401 = extract<23:16>(v8285)
  t402 = extract<15:8>(v8285)
  t403 = extract<63:56>(v8289)
  t404 = extract<55:48>(v8289)
  t405 = extract<47:40>(v8289)
  t406 = extract<39:32>(v8289)
  t407 = extract<31:24>(v8289)
  t408 = extract<23:16>(v8289)
  t409 = extract<15:8>(v8289)
  t410 = extract<63:56>(v8309)
  t411 = extract<55:48>(v8309)
  t412 = extract<47:40>(v8309)
  t413 = extract<39:32>(v8309)
  t414 = extract<31:24>(v8309)
  t415 = extract<23:16>(v8309)
  t416 = extract<15:8>(v8309)
  t417 = extract<63:56>(v8305)
  t418 = extract<55:48>(v8305)
  t419 = extract<47:40>(v8305)
  t420 = extract<39:32>(v8305)
  t421 = extract<31:24>(v8305)
  t422 = extract<23:16>(v8305)
  t423 = extract<15:8>(v8305)
  t424 = extract<63:56>(v8263)
  t425 = extract<55:48>(v8263)
  t426 = extract<47:40>(v8263)
  t427 = extract<39:32>(v8263)
  t428 = extract<31:24>(v8263)
  t429 = extract<23:16>(v8263)
  t430 = extract<15:8>(v8263)
  t431 = extract<63:56>(v8319)
  t432 = extract<55:48>(v8319)
  t433 = extract<47:40>(v8319)
  t434 = extract<39:32>(v8319)
  t435 = extract<31:24>(v8319)
  t436 = extract<23:16>(v8319)
  t437 = extract<15:8>(v8319)
  t438 = extract<63:56>(v8297)
  t439 = extract<55:48>(v8297)
  t440 = extract<47:40>(v8297)
  t441 = extract<39:32>(v8297)
  t442 = extract<31:24>(v8297)
  t443 = extract<23:16>(v8297)
  t444 = extract<15:8>(v8297)
  t445 = extract<63:56>(v8445)
  t446 = extract<55:48>(v8445)
  t447 = extract<47:40>(v8445)
  t448 = extract<39:32>(v8445)
  t449 = extract<31:24>(v8445)
  t450 = extract<23:16>(v8445)
  t451 = extract<15:8>(v8445)
  t452 = extract<63:56>(v8447)
  t453 = extract<55:48>(v8447)
  t454 = extract<47:40>(v8447)
  t455 = extract<39:32>(v8447)
  t456 = extract<31:24>(v8447)
  t457 = extract<23:16>(v8447)
  t458 = extract<15:8>(v8447)
  t459 = extract<31:0>(v8587)
  t460 = -(v8634)
  t461 = extract<63:56>(v8291)
  t462 = extract<55:48>(v8291)
  t463 = extract<47:40>(v8291)
  t464 = extract<39:32>(v8291)
  t465 = extract<31:24>(v8291)
  t466 = extract<23:16>(v8291)
  t467 = extract<15:8>(v8291)
  t468 = extract<7:0>(v8715)
  t469 = (0x2 * extract<7:0>(v8715))
  t470 = (0x3 * extract<7:0>(v8715))
  t471 = (0x4 * extract<7:0>(v8715))
  t472 = (0x5 * extract<7:0>(v8715))
  t473 = (0x6 * extract<7:0>(v8715))
  t474 = (0x7 * extract<7:0>(v8715))
  t475 = (0x8 * extract<7:0>(v8715))
  t476 = (0x9 * extract<7:0>(v8715))
  t477 = (0xa * extract<7:0>(v8715))
  t478 = (0xb * extract<7:0>(v8715))
  t479 = (0xc * extract<7:0>(v8715))
  t480 = (0xd * extract<7:0>(v8715))
  t481 = (0xe * extract<7:0>(v8715))
  t482 = (0xf * extract<7:0>(v8715))
  t483 = (0x10 * extract<7:0>(v8715))
  t484 = (0x11 * extract<7:0>(v8715))
  t485 = (0x12 * extract<7:0>(v8715))
  t486 = (0x13 * extract<7:0>(v8715))
  t487 = (0x14 * extract<7:0>(v8715))
  t488 = (0x15 * extract<7:0>(v8715))
  t489 = (0x16 * extract<7:0>(v8715))
  t490 = (0x17 * extract<7:0>(v8715))
  t491 = (0x18 * extract<7:0>(v8715))
  t492 = (0x19 * extract<7:0>(v8715))
  t493 = (0x1a * extract<7:0>(v8715))
  t494 = (0x1b * extract<7:0>(v8715))
  t495 = (0x1c * extract<7:0>(v8715))
  t496 = (0x1d * extract<7:0>(v8715))
  t497 = (0x1e * extract<7:0>(v8715))
  t498 = (0x1f * extract<7:0>(v8715))
  t499 = (0x20 * extract<7:0>(v8715))
  t500 = (0x21 * extract<7:0>(v8715))
  t501 = (0x22 * extract<7:0>(v8715))
  t502 = (0x23 * extract<7:0>(v8715))
  t503 = (0x24 * extract<7:0>(v8715))
  t504 = (0x25 * extract<7:0>(v8715))
  t505 = (0x26 * extract<7:0>(v8715))
  t506 = (0x27 * extract<7:0>(v8715))
  t507 = (0x28 * extract<7:0>(v8715))
  t508 = (0x29 * extract<7:0>(v8715))
  t509 = (0x2a * extract<7:0>(v8715))
  t510 = (0x2b * extract<7:0>(v8715))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x1801db4b3: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x181629648: mov rbp, rsp
    rbp = v2770;

    // 0x181629652: mov r11, qword ptr [r12 + 0xc0]
    r11 = v2398;

    // 0x18162965a: mov r10, qword ptr [r12 + 0x170]
    r10 = v2411;

    // 0x181629662: mov r14, qword ptr [r12 + 0x198]
    r14 = v2731;

    // 0x181629685: mov rcx, rax
    rcx = v2809;

    // 0x1816296ac: mov r9, r8
    r9 = v2865;

    // 0x1816296e8: imul rdx, rcx
    rdx = v2840;

    // 0x1816296f9: mov r9, r10
    r9 = v2794;

    // 0x1816296fc: xor r9, rdi
    r9 = v2958;

    // 0x181629703: mov rcx, r9
    rcx = v2969;

    // 0x18162970a: mov r11, r9
    r11 = v2969;

    // 0x181629728: mov rdi, r10
    rdi = v2794;

    // 0x18162972b: xor rdi, rdx
    rdi = v3017;

    // 0x181629732: mov rcx, rdi
    rcx = v3028;

    // 0x181629739: mov r9, rdi
    r9 = v3028;

    // 0x18162974d: mov rbx, r11
    rbx = v3013;

    // 0x181629767: mov r9, r10
    r9 = v2794;

    // 0x18162976a: mov r11, r10
    r11 = v2794;

    // 0x181629774: xor r9, rdx
    r9 = v3086;

    // 0x18162977b: mov rcx, r9
    rcx = v3110;

    // 0x181629782: mov r10, r9
    r10 = v3110;

    // 0x1816297b9: mov r9, r11
    r9 = v3090;

    // 0x1816297bc: xor r9, rdi
    r9 = v3193;

    // 0x1816297c3: mov rcx, r9
    rcx = v3204;

    // 0x1816297ca: mov r10, r9
    r10 = v3204;

    // 0x1816297f5: mov rdx, rcx
    rdx = v3265;

    // 0x18162981d: xor rdi, qword ptr [r12 + 0x138]
    rdi = t1;

    // 0x18162983a: add rcx, qword ptr [r12 + 0x50]
    rcx = v2234;

    // 0x181629846: mov rcx, qword ptr [r12]
    rcx = v2710;

    // 0x181629851: mov rcx, qword ptr [r12 + 8]
    rcx = v2059;

    // 0x18162985d: mov rcx, qword ptr [r12 + 0x38]
    rcx = v2050;

    // 0x181629869: mov rcx, qword ptr [r12 + 0x78]
    rcx = v2048;

    // 0x181629872: mov rcx, qword ptr [r12 + 0x80]
    rcx = v2049;

    // 0x181629890: mov rcx, qword ptr [r12 + 0xc8]
    rcx = v2051;

    // 0x18162989f: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2247;

    // 0x1816298ae: mov rcx, qword ptr [r12 + 0x120]
    rcx = v2058;

    // 0x1816298bd: mov rcx, qword ptr [r12 + 0x178]
    rcx = v2057;

    // 0x1816298e1: mov rdi, r15
    rdi = v3490;

    // 0x1816298e4: xor rdi, rsi
    rdi = v3492;

    // 0x1816298eb: mov rcx, rdi
    rcx = v3503;

    // 0x1816298f2: mov rdx, rdi
    rdx = v3503;

    // 0x18162990d: mov rdi, r15
    rdi = v3490;

    // 0x181629910: xor rdi, rsi
    rdi = v3543;

    // 0x181629917: mov rcx, rdi
    rcx = v3554;

    // 0x18162991e: mov r9, rdi
    r9 = v3554;

    // 0x181629932: mov r10, r9
    r10 = v3590;

    // 0x18162993f: mov rdi, r15
    rdi = v3490;

    // 0x181629942: xor rdi, rsi
    rdi = v3603;

    // 0x181629949: mov rcx, rdi
    rcx = v3614;

    // 0x181629950: mov r9, rdi
    r9 = v3614;

    // 0x181629971: mov r13, r10
    r13 = v3601;

    // 0x1816299aa: mov r14, qword ptr [rbp - 0x18]
    r14 = v2792;

    // 0x1816299b3: or r11, rcx
    r11 = v3645;

    // 0x1816299cb: mov r11, r15
    r11 = v3490;

    // 0x1816299ce: xor r11, r9
    r11 = v3752;

    // 0x1816299d5: mov rcx, r11
    rcx = v3763;

    // 0x1816299dc: mov rbx, r11
    rbx = v3763;

    // 0x181629a15: imul r10, rcx
    r10 = v3717;

    // 0x181629a1c: imul rdi, qword ptr [rbp - 0x20]
    rdi = v3864;

    // 0x181629a3d: mov r14, r15
    r14 = v3490;

    // 0x181629a57: mov rsi, r15
    rsi = v3490;

    // 0x181629a69: mov r10, rsi
    r10 = v3937;

    // 0x181629a72: mov rsi, rdx
    rsi = v3976;

    // 0x181629a7c: mov r11, r15
    r11 = v3490;

    // 0x181629ac9: mov rsi, rdi
    rsi = v3902;

    // 0x181629ad0: mov rax, rdi
    rax = v3902;

    // 0x181629ae1: mov rax, rdi
    rax = v3902;

    // 0x181629aea: mov rdx, rax
    rdx = v4169;

    // 0x181629b2d: mov rcx, rdx
    rcx = v4178;

    // 0x181629ba5: mov r9, qword ptr [rbp - 0x20]
    r9 = v4139;

    // 0x181629bca: mov rax, qword ptr [rbp - 0x50]
    rax = v3937;

    // 0x181629bf0: mov rdx, qword ptr [rbp - 0x70]
    rdx = v3902;

    // 0x181629c17: mov rax, qword ptr [rbp - 0x98]
    rax = v4178;

    // 0x181629c20: mov rsi, rdx
    rsi = v4707;

    // 0x181629c74: or rdi, r10
    rdi = v4866;

    // 0x181629c88: or rdi, r8
    rdi = v4880;

    // 0x181629c95: mov rdx, rdi
    rdx = v4896;

    // 0x181629c98: xor rdx, r8
    rdx = v4903;

    // 0x181629c9f: mov rcx, rdx
    rcx = v4914;

    // 0x181629ca6: mov rsi, rdx
    rsi = v4914;

    // 0x181629cbd: mov r10, rdi
    r10 = v4896;

    // 0x181629cc0: xor r10, r9
    r10 = v4950;

    // 0x181629cc7: mov rcx, r10
    rcx = v4961;

    // 0x181629cce: mov rdx, r10
    rdx = v4961;

    // 0x181629cf0: mov r9, rdi
    r9 = v4896;

    // 0x181629cf3: xor r9, r8
    r9 = v5012;

    // 0x181629cfa: mov rcx, r9
    rcx = v5023;

    // 0x181629d01: mov r10, r9
    r10 = v5023;

    // 0x181629d3c: xor rdi, r8
    rdi = v5095;

    // 0x181629d43: mov rcx, rdi
    rcx = v5104;

    // 0x181629d4a: mov r9, rdi
    r9 = v5104;

    // 0x181629d80: or rax, qword ptr [rbp - 0x28]
    rax = v5192;

    // 0x181629d84: imul rax, qword ptr [rbp - 0x30]
    rax = v4095;

    // 0x181629d8c: mov r15, qword ptr [rbp - 0x60]
    r15 = v2897;

    // 0x181629d90: imul rax, r15
    rax = v5216;

    // 0x181629d9e: mov r11, qword ptr [rbp - 0x78]
    r11 = v2796;

    // 0x181629dac: mov rdx, qword ptr [rbp - 0x18]
    rdx = v2792;

    // 0x181629db6: mov rsi, rdx
    rsi = v5245;

    // 0x181629dcc: mov rdi, qword ptr [rbp - 0x48]
    rdi = v2865;

    // 0x181629dd0: imul rdx, rdi
    rdx = v5273;

    // 0x181629e0f: imul rdx, rdi
    rdx = v5316;

    // 0x181629e1d: mov rdi, qword ptr [rbp - 0xb0]
    rdi = v2794;

    // 0x181629e24: xor rdi, rax
    rdi = v5347;

    // 0x181629e2b: mov rcx, rdi
    rcx = v5358;

    // 0x181629e32: mov r8, rdi
    r8 = v5358;

    // 0x181629e4b: mov r10, r8
    r10 = v5409;

    // 0x181629e5f: mov rbx, qword ptr [rbp - 0x58]
    rbx = v3475;

    // 0x181629e63: mov rdi, rbx
    rdi = v5431;

    // 0x181629e66: xor rdi, rsi
    rdi = t2;

    // 0x181629e69: imul rdi, rsi
    rdi = t3;

    // 0x181629e6d: mov rcx, rdi
    rcx = v5442;

    // 0x181629e70: shr rcx, 0x3c
    rcx = t4;

    // 0x181629e74: mov rdx, rdi
    rdx = v5442;

    // 0x181629e77: shr rdx, 0x20
    rdx = t5;

    // 0x181629e7b: shr rdx, cl
    rdx = t6;

    // 0x181629e88: mov r9, rbx
    r9 = v5431;

    // 0x181629e8b: xor r9, r8
    r9 = t7;

    // 0x181629e8e: imul r9, r8
    r9 = t8;

    // 0x181629e92: mov rcx, r9
    rcx = v5482;

    // 0x181629e95: shr rcx, 0x3c
    rcx = t9;

    // 0x181629e99: mov rax, r9
    rax = v5482;

    // 0x181629e9c: shr rax, 0x20
    rax = t10;

    // 0x181629ea0: shr rax, cl
    rax = t11;

    // 0x181629ea3: xor rdx, rdi
    rdx = t12;

    // 0x181629ea6: imul rdx, rsi
    rdx = t13;

    // 0x181629eaa: xor rax, r9
    rax = t14;

    // 0x181629ead: imul rax, r8
    rax = t15;

    // 0x181629eb1: xor rdx, rax
    rdx = t16;

    // 0x181629ebe: xor rcx, rdx
    rcx = t17;

    // 0x181629ec1: mov r8, rcx
    r8 = v5542;

    // 0x181629ed5: mov rsi, rbx
    rsi = v5431;

    // 0x181629ed8: xor rsi, rdx
    rsi = t18;

    // 0x181629edb: imul rsi, rdx
    rsi = t19;

    // 0x181629edf: mov rcx, rsi
    rcx = v5573;

    // 0x181629ee2: shr rcx, 0x3c
    rcx = t20;

    // 0x181629ee6: mov rdi, rsi
    rdi = v5573;

    // 0x181629ee9: shr rdi, 0x20
    rdi = t21;

    // 0x181629eed: shr rdi, cl
    rdi = t22;

    // 0x181629ef0: xor rdi, rsi
    rdi = t23;

    // 0x181629ef3: imul rdi, rdx
    rdi = t24;

    // 0x181629ef7: xor rdi, rax
    rdi = t25;

    // 0x181629f04: xor rcx, rdi
    rcx = t26;

    // 0x181629f07: mov r13, rcx
    r13 = v5622;

    // 0x181629f1b: mov rdi, rbx
    rdi = v5431;

    // 0x181629f1e: xor rdi, rdx
    rdi = t27;

    // 0x181629f21: imul rdi, rdx
    rdi = t28;

    // 0x181629f25: mov rcx, rdi
    rcx = v5653;

    // 0x181629f28: shr rcx, 0x3c
    rcx = t29;

    // 0x181629f2c: mov rsi, rdi
    rsi = v5653;

    // 0x181629f2f: shr rsi, 0x20
    rsi = t30;

    // 0x181629f33: shr rsi, cl
    rsi = t31;

    // 0x181629f36: xor rsi, rdi
    rsi = t32;

    // 0x181629f39: imul rsi, rdx
    rsi = t33;

    // 0x181629f3d: xor rsi, rax
    rsi = t34;

    // 0x181629f4a: xor rax, rsi
    rax = t35;

    // 0x181629f4d: mov rsi, rax
    rsi = v5702;

    // 0x181629f73: sub r12, rdx
    r12 = v5736;

    // 0x181629f7c: mov r9, rax
    r9 = v5748;

    // 0x181629f83: mov rax, r13
    rax = v5629;

    // 0x181629f86: or rax, r8
    rax = t36;

    // 0x181629f89: or rax, rsi
    rax = t37;

    // 0x181629f8c: sete al
    rax = t38;

    // 0x181629f8f: or al, byte ptr [rbp - 0x38]
    rax = t39;

    // 0x181629f92: movzx eax, al
    rax = t40;

    // 0x181629f95: and eax, r15d
    rax = t41;

    // 0x181629f98: mov r10, rax
    r10 = v5798;

    // 0x181629f9f: mov rdi, qword ptr [rbp - 0x28]
    rdi = v3834;

    // 0x181629fb4: mov rsi, qword ptr [rbp - 0x90]
    rsi = v3906;

    // 0x181629fbb: xor rsi, rax
    rsi = v5838;

    // 0x181629fc2: mov rcx, rsi
    rcx = v5849;

    // 0x181629fc9: mov r13, rsi
    r13 = v5849;

    // 0x181629fde: mov rax, r10
    rax = v5805;

    // 0x181629fe1: or rax, r9
    rax = t42;

    // 0x181629fe8: imul r12, rax
    r12 = t43;

    // 0x181629fec: lea rsi, [rdx + r12]
    rsi = v5916;

    // 0x181629ff0: mov r9, r13
    r9 = v5889;

    // 0x181629ff3: sub r9, rsi
    r9 = t44;

    // 0x18162a004: add r9, rax
    r9 = t45;

    // 0x18162a007: imul r9, rdi
    r9 = v5945;

    // 0x18162a015: mov rdi, r14
    rdi = v5295;

    // 0x18162a018: mov rbx, r14
    rbx = v5295;

    // 0x18162a01b: xor rbx, rax
    rbx = v5957;

    // 0x18162a022: mov rcx, rbx
    rcx = v5970;

    // 0x18162a029: mov r11, rbx
    r11 = v5970;

    // 0x18162a03d: sub r14, rsi
    r14 = t46;

    // 0x18162a040: sub r14, r9
    r14 = t47;

    // 0x18162a054: mov r15, rdi
    r15 = v5959;

    // 0x18162a057: xor r15, rbx
    r15 = v6028;

    // 0x18162a05e: mov rcx, r15
    rcx = v6039;

    // 0x18162a065: mov rax, r15
    rax = v6039;

    // 0x18162a083: mov r10, rdi
    r10 = v5959;

    // 0x18162a086: xor r10, rbx
    r10 = v6086;

    // 0x18162a08d: mov rcx, r10
    rcx = v6097;

    // 0x18162a094: mov r15, r10
    r15 = v6097;

    // 0x18162a0c2: mov r8, qword ptr [rbp - 0x78]
    r8 = v2796;

    // 0x18162a0c9: mov rsi, qword ptr [rbp - 0x48]
    rsi = v2865;

    // 0x18162a0db: imul r14, r8
    r14 = v6009;

    // 0x18162a0ef: mov r11, rdi
    r11 = v5959;

    // 0x18162a0f2: xor r11, r10
    r11 = v6201;

    // 0x18162a0f9: mov rcx, r11
    rcx = v6212;

    // 0x18162a100: mov r15, r11
    r15 = v6212;

    // 0x18162a12b: mov r11, r8
    r11 = v6283;

    // 0x18162a138: mov r15, rdi
    r15 = v5959;

    // 0x18162a13b: xor r15, r10
    r15 = v6287;

    // 0x18162a142: mov rcx, r15
    rcx = v6298;

    // 0x18162a149: mov r8, r15
    r8 = v6298;

    // 0x18162a167: mov rax, r8
    rax = v6347;

    // 0x18162a16a: sub rax, qword ptr [rbp - 0x10]
    rax = t48;

    // 0x18162a16e: sub rax, r9
    rax = t49;

    // 0x18162a171: sub rax, r14
    rax = t50;

    // 0x18162a17e: add rcx, rax
    rcx = t51;

    // 0x18162a181: add rdx, qword ptr [rbp - 0xa0]
    rdx = v3358;

    // 0x18162a188: add rdx, r12
    rdx = t52;

    // 0x18162a18b: add rdx, r9
    rdx = t53;

    // 0x18162a18e: add rdx, r14
    rdx = t54;

    // 0x18162a19b: add rax, rdx
    rax = t55;

    // 0x18162a1a2: mov r12, r11
    r12 = v6329;

    // 0x18162a1a5: add rax, rcx
    rax = v6435;

    // 0x18162a1c8: mov r8, rdi
    r8 = v5959;

    // 0x18162a1ec: mov rsi, r9
    rsi = v6572;

    // 0x18162a1f3: or rax, rsi
    rax = v6582;

    // 0x18162a236: mov r8, qword ptr [rbp - 0x100]
    r8 = v3384;

    // 0x18162a23d: sub rax, r8
    rax = t56;

    // 0x18162a240: add rax, rsi
    rax = v6705;

    // 0x18162a243: imul rax, qword ptr [rbp - 0x40]
    rax = v6713;

    // 0x18162a248: mov r15, qword ptr [rbp - 0x90]
    r15 = v3906;

    // 0x18162a283: mov r10, r9
    r10 = v6812;

    // 0x18162a28a: or rdx, r10
    rdx = v6822;

    // 0x18162a28d: mov r10, qword ptr [rbp - 0x50]
    r10 = v3937;

    // 0x18162a2c2: lea rcx, [rax + r8]
    rcx = t57;

    // 0x18162a2c6: sub rdx, rcx
    rdx = t58;

    // 0x18162a2c9: add rdx, r9
    rdx = v6943;

    // 0x18162a2cc: imul rdx, qword ptr [rbp - 0x18]
    rdx = t59;

    // 0x18162a2d1: add rcx, rdx
    rcx = t60;

    // 0x18162a2d4: add rdx, rax
    rdx = t61;

    // 0x18162a2e1: imul r11, r8
    r11 = t62;

    // 0x18162a2e5: sub r11, rdx
    r11 = t63;

    // 0x18162a2e8: neg rdx
    rdx = t64;

    // 0x18162a2eb: mov rsi, rdx
    rsi = v6993;

    // 0x18162a2ee: sub rdx, r8
    rdx = t65;

    // 0x18162a2f1: add rdx, qword ptr [rbp - 0x108]
    rdx = t66;

    // 0x18162a2f8: mov rdi, qword ptr [rbp - 0x28]
    rdi = v5820;

    // 0x18162a2fc: imul rsi, rdi
    rsi = v7001;

    // 0x18162a300: add rcx, rsi
    rcx = t67;

    // 0x18162a303: sub rdx, rsi
    rdx = t68;

    // 0x18162a306: sub r11, rsi
    r11 = t69;

    // 0x18162a309: mov r8, qword ptr [rbp - 0xc0]
    r8 = v6175;

    // 0x18162a310: imul rdx, r8
    rdx = v7033;

    // 0x18162a314: add rcx, rdx
    rcx = t70;

    // 0x18162a317: sub r11, rdx
    r11 = t71;

    // 0x18162a31e: add r11, rcx
    r11 = v7055;

    // 0x18162a321: mov rdx, qword ptr [rbp - 0x58]
    rdx = v5702;

    // 0x18162a325: or rdx, qword ptr [rbp - 0xc8]
    rdx = t72;

    // 0x18162a32c: mov r9, qword ptr [rbp - 0x78]
    r9 = v2796;

    // 0x18162a335: mov rax, qword ptr [rbp - 0x118]
    rax = v3315;

    // 0x18162a33c: mov r10, qword ptr [rbp - 0x80]
    r10 = v3397;

    // 0x18162a340: sub r10, rax
    r10 = t73;

    // 0x18162a348: or rdx, qword ptr [rbp - 0xd0]
    rdx = t74;

    // 0x18162a34f: mov rsi, qword ptr [rbp - 0x38]
    rsi = v5192;

    // 0x18162a356: setne dl
    rdx = t75;

    // 0x18162a359: and sil, dl
    rsi = t76;

    // 0x18162a35c: or sil, bl
    rsi = t76;

    // 0x18162a35f: and sil, cl
    rsi = t77;

    // 0x18162a362: movzx edx, sil
    rdx = t78;

    // 0x18162a36b: mov rbx, rdi
    rbx = v7019;

    // 0x18162a36e: or ecx, edx
    rcx = t79;

    // 0x18162a370: imul rcx, r10
    rcx = t80;

    // 0x18162a374: mov rsi, qword ptr [rbp - 0x30]
    rsi = v5959;

    // 0x18162a378: sub rsi, rax
    rsi = t81;

    // 0x18162a37b: lea rdi, [rcx + rax]
    rdi = t82;

    // 0x18162a37f: sub rsi, rcx
    rsi = t83;

    // 0x18162a382: sub r10, rcx
    r10 = t84;

    // 0x18162a385: imul rsi, r8
    rsi = v7192;

    // 0x18162a389: add rdi, rsi
    rdi = t85;

    // 0x18162a38c: mov rax, r10
    rax = v7200;

    // 0x18162a38f: sub rax, rsi
    rax = t86;

    // 0x18162a396: add rax, rdi
    rax = v7212;

    // 0x18162a39d: mov r14, qword ptr [rbp - 0x70]
    r14 = v4649;

    // 0x18162a3ad: mov rdi, qword ptr [rbp - 0xf0]
    rdi = v4670;

    // 0x18162a3b7: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v4707;

    // 0x18162a3ca: or r14, rcx
    r14 = v7265;

    // 0x18162a3d3: mov rax, qword ptr [rbp - 0xe8]
    rax = v4805;

    // 0x18162a3e1: mov rsi, rax
    rsi = v7331;

    // 0x18162a3f1: mov rax, qword ptr [rbp - 0x120]
    rax = v3410;

    // 0x18162a3f8: sub r14, rax
    r14 = t87;

    // 0x18162a3fb: add r14, rsi
    r14 = v7351;

    // 0x18162a3fe: mov rsi, qword ptr [rbp - 0x68]
    rsi = v4717;

    // 0x18162a406: or rdi, rsi
    rdi = v7369;

    // 0x18162a40c: mov r10, qword ptr [rbp - 0x40]
    r10 = v5748;

    // 0x18162a410: imul r14, r10
    r14 = v7359;

    // 0x18162a414: add rax, r14
    rax = t88;

    // 0x18162a417: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v4823;

    // 0x18162a422: sub rdi, rax
    rdi = t89;

    // 0x18162a425: mov rsi, rax
    rsi = v7396;

    // 0x18162a428: add rdi, rcx
    rdi = v7413;

    // 0x18162a438: mov rax, qword ptr [rbp - 0x130]
    rax = v3462;

    // 0x18162a43f: sub rax, rsi
    rax = t90;

    // 0x18162a442: add rax, rcx
    rax = t91;

    // 0x18162a445: mov rdx, qword ptr [rbp - 0x18]
    rdx = v5798;

    // 0x18162a449: imul rdi, rdx
    rdi = t92;

    // 0x18162a44d: lea rcx, [rsi + rdi]
    rcx = t93;

    // 0x18162a451: add r14, rdi
    r14 = t94;

    // 0x18162a454: sub rax, rdi
    rax = t95;

    // 0x18162a457: neg r14
    r14 = t96;

    // 0x18162a45a: mov rsi, r14
    rsi = v7482;

    // 0x18162a45d: imul rsi, rbx
    rsi = v7490;

    // 0x18162a461: sub rax, rsi
    rax = t97;

    // 0x18162a46e: add rdi, rax
    rdi = t98;

    // 0x18162a471: add rcx, rsi
    rcx = t99;

    // 0x18162a474: sub r14, rsi
    r14 = t100;

    // 0x18162a477: imul rdi, r8
    rdi = v7506;

    // 0x18162a47b: mov rbx, r8
    rbx = v7049;

    // 0x18162a47e: add rcx, rdi
    rcx = t101;

    // 0x18162a481: sub r14, rdi
    r14 = t102;

    // 0x18162a488: add r14, rcx
    r14 = v7536;

    // 0x18162a495: mov rax, qword ptr [rbp - 0x140]
    rax = v3423;

    // 0x18162a4af: mov r8, qword ptr [rbp - 0x30]
    r8 = v5959;

    // 0x18162a4b6: add rsi, rax
    rsi = v7566;

    // 0x18162a4b9: mov rax, qword ptr [rbp - 0x148]
    rax = v3436;

    // 0x18162a4c0: sub r8, rax
    r8 = t103;

    // 0x18162a4c3: imul r8, r10
    r8 = v7612;

    // 0x18162a4c7: mov rdi, r15
    rdi = v6725;

    // 0x18162a4cd: lea r9, [r8 + rax]
    r9 = t104;

    // 0x18162a4d1: sub rdi, r9
    rdi = t105;

    // 0x18162a4d4: imul rdi, rdx
    rdi = t106;

    // 0x18162a4e2: imul rcx, rax
    rcx = t107;

    // 0x18162a4e6: sub r15, r9
    r15 = t105;

    // 0x18162a4e9: mov rax, qword ptr [rbp - 0x150]
    rax = v3371;

    // 0x18162a4f0: sub rax, r9
    rax = t108;

    // 0x18162a4f3: add r9, rdi
    r9 = t109;

    // 0x18162a4f6: sub r15, rdi
    r15 = t110;

    // 0x18162a4f9: sub rax, rdi
    rax = t111;

    // 0x18162a4fc: add rdi, r8
    rdi = t112;

    // 0x18162a4ff: sub rcx, rdi
    rcx = t113;

    // 0x18162a502: mov rdx, qword ptr [rbp - 0x28]
    rdx = v5820;

    // 0x18162a506: imul r15, rdx
    r15 = v7679;

    // 0x18162a50a: add r9, r15
    r9 = t114;

    // 0x18162a50d: sub rax, r15
    rax = t115;

    // 0x18162a510: sub rcx, r15
    rcx = t116;

    // 0x18162a513: imul rax, rbx
    rax = v7725;

    // 0x18162a517: add r9, rax
    r9 = t117;

    // 0x18162a51a: sub rcx, rax
    rcx = t118;

    // 0x18162a521: add rcx, r9
    rcx = v7745;

    // 0x18162a524: mov rax, qword ptr [rbp - 0x128]
    rax = v3812;

    // 0x18162a52b: or rax, qword ptr [rbp - 0x138]
    rax = v3732;

    // 0x18162a532: mov rax, qword ptr [rbp - 0x110]
    rax = v2673;

    // 0x18162a539: mov r10, qword ptr [rbp - 0x10]
    r10 = v6449;

    // 0x18162a544: mov r8, qword ptr [rbp - 0x80]
    r8 = v7234;

    // 0x18162a561: mov r8, rax
    r8 = v7782;

    // 0x18162a56a: mov ecx, dword ptr [rbp - 0x50]
    rcx = t78;

    // 0x18162a56d: and cl, al
    rcx = t119;

    // 0x18162a572: or rax, rbx
    rax = v7534;

    // 0x18162a575: or rax, r12
    rax = v7876;

    // 0x18162a582: imul rcx, rax
    rcx = v7890;

    // 0x18162a5ac: mov rdi, qword ptr [rbp - 0xa0]
    rdi = v3358;

    // 0x18162a5b6: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v3265;

    // 0x18162a5c1: sub r13, rax
    r13 = v5889;

    // 0x18162a5d5: mov r11, rdx
    r11 = v7711;

    // 0x18162a5d8: add rax, rdi
    rax = v7923;

    // 0x18162a5db: add rax, r13
    rax = v7963;

    // 0x18162a5fc: add rdx, rcx
    rdx = v7991;

    // 0x18162a625: add rcx, rax
    rcx = v8044;

    // 0x18162a673: add rax, rcx
    rax = v8113;

    // 0x18162a676: imul rax, qword ptr [rbp - 0x60]
    rax = t120;

    // 0x18162a67b: sub rcx, rax
    rcx = t121;

    // 0x18162a67e: mov rdx, rcx
    rdx = v8127;

    // 0x18162a681: imul rdx, r11
    rdx = v8135;

    // 0x18162a685: sub rcx, rdx
    rcx = t122;

    // 0x18162a692: add rsi, rcx
    rsi = t123;

    // 0x18162a695: imul rsi, rbx
    rsi = v8151;

    // 0x18162a699: sub rcx, rsi
    rcx = t124;

    // 0x18162a6a6: add rdi, rcx
    rdi = t125;

    // 0x18162a6ad: add rax, qword ptr [rbp - 0x158]
    rax = t126;

    // 0x18162a6b4: add rax, rdx
    rax = t127;

    // 0x18162a6b7: add rax, rsi
    rax = t128;

    // 0x18162a6ba: add rax, rdi
    rax = v8201;

    // 0x18162a6bd: add rax, r10
    rax = t129;

    // 0x18162a6ca: add rcx, rax
    rcx = t130;

    // 0x18162a6cd: mov r12, r8
    r12 = v7854;

    // 0x18162a6d7: pop rbp
    rbp = v2057;

    // 0x1803c3496: mov rsp, r12
    rsp = v8235;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v7075;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v7808;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v7556;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = v7602;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v7765;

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
    rax = v7906;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x180019c50: mov r15, r8
    r15 = v8269;

    // 0x180019c53: mov rbp, rdx
    rbp = v8279;

    // 0x180019c56: mov rsi, rcx
    rsi = v8277;

    // 0x180019c59: mov r14, qword ptr [rsp + 0xd0]
    r14 = v5335;

    // 0x180019c6b: mov rdi, r9
    rdi = v8291;

    // 0x180019c6e: imul rdi, rdx
    rdi = t131;

    // 0x180019c72: mov r8, rdi
    r8 = v8457;

    // 0x180019c75: shr r8, 0x20
    r8 = t132;

    // 0x180019c79: mov rcx, rdi
    rcx = v8457;

    // 0x180019c7c: shr rcx, 0x3c
    rcx = t133;

    // 0x180019c80: shr r8, cl
    r8 = t134;

    // 0x180019c8c: mov r12, qword ptr [r15 + 8]
    r12 = 0x0;

    // 0x180019c94: mov rcx, rax
    rcx = v8496;

    // 0x180019c97: sub rcx, r12
    rcx = v8498;

    // 0x180019ca3: xor rdi, r8
    rdi = t135;

    // 0x180019ca6: imul rdi, rdx
    rdi = t136;

    // 0x180019caa: xor rdi, r9
    rdi = t137;

    // 0x180019cb2: mov r13, qword ptr [r15]
    r13 = 0x0;

    // 0x180019cb5: mov rcx, r12
    rcx = v8494;

    // 0x180019cb8: sub rcx, r13
    rcx = v8548;

    // 0x180019cc0: lea r8, [rcx + r14]
    r8 = v8451;

    // 0x180019cc4: sub rax, r13
    rax = v8496;

    // 0x180019cd1: imul rcx, rdi
    rcx = t138;

    // 0x180019cdf: xor r15, rcx
    r15 = t139;

    // 0x180019ce7: mov rbp, rax
    rbp = v8571;

    // 0x180019cea: mov ecx, r15d
    rcx = t140;

    // 0x180019cfa: imul rcx, rdi
    rcx = t141;

    // 0x180019d08: xor rdx, rcx
    rdx = t142;

    // 0x180019d0b: mov rcx, rdx
    rcx = v8625;

    // 0x180019d0e: xor rcx, rbp
    rcx = v8632;

    // 0x180019d11: add rbp, rax
    rbp = v8571;

    // 0x180019d1c: cmovbe rbp, r8
    rbp = v8569;

    // 0x180019d23: cmova rbp, rdx
    rbp = t143;

    // 0x180019d31: imul rax, rdi
    rax = t144;

    // 0x180019d44: xor rcx, r9
    rcx = t145;

    // 0x180019d47: xor rcx, rax
    rcx = t146;

    // 0x180019d54: imul rax, rdi
    rax = t147;

    // 0x180019d5f: sub r8, rax
    r8 = t148;

    // 0x180019d62: mov rdx, rbp
    rdx = v8678;

    // 0x180019d65: call r8
    rsp = 0x7fff001fef48;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t149;
    *(uint8_t*)0x7fff001fee4e = t150;
    *(uint8_t*)0x7fff001fee4d = t151;
    *(uint8_t*)0x7fff001fee4c = t152;
    *(uint8_t*)0x7fff001fee4b = t153;
    *(uint8_t*)0x7fff001fee4a = t154;
    *(uint8_t*)0x7fff001fee49 = t155;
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
    *(uint8_t*)0x7fff001fee7f = t156;
    *(uint8_t*)0x7fff001fee7e = t157;
    *(uint8_t*)0x7fff001fee7d = t158;
    *(uint8_t*)0x7fff001fee7c = t159;
    *(uint8_t*)0x7fff001fee7b = t160;
    *(uint8_t*)0x7fff001fee7a = t161;
    *(uint8_t*)0x7fff001fee79 = t162;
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
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t163;
    *(uint8_t*)0x7fff001fee26 = t164;
    *(uint8_t*)0x7fff001fee25 = t165;
    *(uint8_t*)0x7fff001fee24 = t166;
    *(uint8_t*)0x7fff001fee23 = t167;
    *(uint8_t*)0x7fff001fee22 = t168;
    *(uint8_t*)0x7fff001fee21 = t169;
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
    *(uint8_t*)0x7fff001feebf = t170;
    *(uint8_t*)0x7fff001feebe = t171;
    *(uint8_t*)0x7fff001feebd = t172;
    *(uint8_t*)0x7fff001feebc = t173;
    *(uint8_t*)0x7fff001feebb = t174;
    *(uint8_t*)0x7fff001feeba = t175;
    *(uint8_t*)0x7fff001feeb9 = t176;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t177;
    *(uint8_t*)0x7fff001feec6 = t178;
    *(uint8_t*)0x7fff001feec5 = t179;
    *(uint8_t*)0x7fff001feec4 = t180;
    *(uint8_t*)0x7fff001feec3 = t181;
    *(uint8_t*)0x7fff001feec2 = t182;
    *(uint8_t*)0x7fff001feec1 = t183;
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
    *(uint8_t*)0x7fff001feee7 = t184;
    *(uint8_t*)0x7fff001feee6 = t185;
    *(uint8_t*)0x7fff001feee5 = t186;
    *(uint8_t*)0x7fff001feee4 = t187;
    *(uint8_t*)0x7fff001feee3 = t188;
    *(uint8_t*)0x7fff001feee2 = t189;
    *(uint8_t*)0x7fff001feee1 = t190;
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
    *(uint8_t*)0x7fff001feeff = t191;
    *(uint8_t*)0x7fff001feefe = t192;
    *(uint8_t*)0x7fff001feefd = t193;
    *(uint8_t*)0x7fff001feefc = t194;
    *(uint8_t*)0x7fff001feefb = t195;
    *(uint8_t*)0x7fff001feefa = t196;
    *(uint8_t*)0x7fff001feef9 = t197;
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
    *(uint8_t*)0x7fff001fef0f = t198;
    *(uint8_t*)0x7fff001fef0e = t199;
    *(uint8_t*)0x7fff001fef0d = t200;
    *(uint8_t*)0x7fff001fef0c = t201;
    *(uint8_t*)0x7fff001fef0b = t202;
    *(uint8_t*)0x7fff001fef0a = t203;
    *(uint8_t*)0x7fff001fef09 = t204;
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
    *(uint8_t*)0x7fff001fef37 = t205;
    *(uint8_t*)0x7fff001fef36 = t206;
    *(uint8_t*)0x7fff001fef35 = t207;
    *(uint8_t*)0x7fff001fef34 = t208;
    *(uint8_t*)0x7fff001fef33 = t209;
    *(uint8_t*)0x7fff001fef32 = t210;
    *(uint8_t*)0x7fff001fef31 = t211;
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
    *(uint8_t*)0x7fff001fef67 = t212;
    *(uint8_t*)0x7fff001fef66 = t213;
    *(uint8_t*)0x7fff001fef65 = t214;
    *(uint8_t*)0x7fff001fef64 = t215;
    *(uint8_t*)0x7fff001fef63 = t216;
    *(uint8_t*)0x7fff001fef62 = t217;
    *(uint8_t*)0x7fff001fef61 = t218;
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
    *(uint8_t*)0x7fff001fef7f = t219;
    *(uint8_t*)0x7fff001fef7e = t220;
    *(uint8_t*)0x7fff001fef7d = t221;
    *(uint8_t*)0x7fff001fef7c = t222;
    *(uint8_t*)0x7fff001fef7b = t223;
    *(uint8_t*)0x7fff001fef7a = t224;
    *(uint8_t*)0x7fff001fef79 = t225;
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
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t226;
    *(uint8_t*)0x7fff001fefbe = t227;
    *(uint8_t*)0x7fff001fefbd = t228;
    *(uint8_t*)0x7fff001fefbc = t229;
    *(uint8_t*)0x7fff001fefbb = t230;
    *(uint8_t*)0x7fff001fefba = t231;
    *(uint8_t*)0x7fff001fefb9 = t232;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x18040b13b: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1801db4c4: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1801db4d5: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x181629647: push rbp
    *(uint8_t*)0x7fff001fee37 = t226;
    *(uint8_t*)0x7fff001fee36 = t227;
    *(uint8_t*)0x7fff001fee35 = t228;
    *(uint8_t*)0x7fff001fee34 = t229;
    *(uint8_t*)0x7fff001fee33 = t230;
    *(uint8_t*)0x7fff001fee32 = t231;
    *(uint8_t*)0x7fff001fee31 = t232;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x181629681: mov qword ptr [rbp - 0x18], r11
    *(uint64_t*)0x7fff001fee18 = v2792;

    // 0x1816296a5: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x996ffda5b2f2554;

    // 0x1816296af: mov qword ptr [rbp - 0x48], r8
    *(uint64_t*)0x7fff001fede8 = v2865;

    // 0x1816296c0: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x5475ce30a62080a6;

    // 0x1816296c7: mov qword ptr [rbp - 0x60], r8
    *(uint64_t*)0x7fff001fedd0 = v2897;

    // 0x1816296d5: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x5475ce30a62080a5;

    // 0x1816296db: mov byte ptr [rbp - 1], cl
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x1816296e4: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v2933;

    // 0x18162976d: mov qword ptr [rbp - 0xb0], r10
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v2794;

    // 0x181629796: mov qword ptr [rbp - 0x40], rbx
    *(uint64_t*)0x7fff001fedf0 = v3075;

    // 0x1816297e8: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x876fbb8eba76142f;

    // 0x1816297f8: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v3265;

    // 0x181629809: mov qword ptr [rbp - 0x78], r14
    *(uint8_t*)0x7fff001fedbf = 0xe4;
    *(uint8_t*)0x7fff001fedbe = 0xeb;
    *(uint8_t*)0x7fff001fedbd = 0x51;
    *(uint8_t*)0x7fff001fedbc = 0x93;
    *(uint8_t*)0x7fff001fedbb = 0xe8;
    *(uint8_t*)0x7fff001fedba = 0x4a;
    *(uint8_t*)0x7fff001fedb9 = 0xb2;
    *(uint64_t*)0x7fff001fedb8 = v2796;

    // 0x181629825: mov qword ptr [rbp - 0x118], rdi
    *(uint8_t*)0x7fff001fed1f = t233;
    *(uint8_t*)0x7fff001fed1e = t234;
    *(uint8_t*)0x7fff001fed1d = t235;
    *(uint8_t*)0x7fff001fed1c = t236;
    *(uint8_t*)0x7fff001fed1b = t237;
    *(uint8_t*)0x7fff001fed1a = t238;
    *(uint8_t*)0x7fff001fed19 = t239;
    *(uint64_t*)0x7fff001fed18 = v3315;

    // 0x18162983f: mov qword ptr [rbp - 0x158], rcx
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x1;
    *(uint8_t*)0x7fff001fecdb = 0x7f;
    *(uint8_t*)0x7fff001fecda = 0xff;
    *(uint8_t*)0x7fff001fecd9 = 0xb6;
    *(uint64_t*)0x7fff001fecd8 = v3339;

    // 0x18162984a: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = 0x1c;
    *(uint8_t*)0x7fff001fed96 = 0x82;
    *(uint8_t*)0x7fff001fed95 = 0x82;
    *(uint8_t*)0x7fff001fed94 = 0x27;
    *(uint8_t*)0x7fff001fed93 = 0x23;
    *(uint8_t*)0x7fff001fed92 = 0xa0;
    *(uint8_t*)0x7fff001fed91 = 0xff;
    *(uint64_t*)0x7fff001fed90 = v3358;

    // 0x181629856: mov qword ptr [rbp - 0x150], rcx
    *(uint8_t*)0x7fff001fece7 = t240;
    *(uint8_t*)0x7fff001fece6 = t241;
    *(uint8_t*)0x7fff001fece5 = t242;
    *(uint8_t*)0x7fff001fece4 = t243;
    *(uint8_t*)0x7fff001fece3 = t244;
    *(uint8_t*)0x7fff001fece2 = t245;
    *(uint8_t*)0x7fff001fece1 = t246;
    *(uint64_t*)0x7fff001fece0 = v3371;

    // 0x181629862: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = t247;
    *(uint8_t*)0x7fff001fed36 = t248;
    *(uint8_t*)0x7fff001fed35 = t249;
    *(uint8_t*)0x7fff001fed34 = t250;
    *(uint8_t*)0x7fff001fed33 = t251;
    *(uint8_t*)0x7fff001fed32 = t252;
    *(uint8_t*)0x7fff001fed31 = t253;
    *(uint64_t*)0x7fff001fed30 = v3384;

    // 0x18162986e: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t254;
    *(uint8_t*)0x7fff001fedb6 = t255;
    *(uint8_t*)0x7fff001fedb5 = t256;
    *(uint8_t*)0x7fff001fedb4 = t257;
    *(uint8_t*)0x7fff001fedb3 = t258;
    *(uint8_t*)0x7fff001fedb2 = t259;
    *(uint8_t*)0x7fff001fedb1 = t260;
    *(uint64_t*)0x7fff001fedb0 = v3397;

    // 0x18162987a: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = t261;
    *(uint8_t*)0x7fff001fed16 = t262;
    *(uint8_t*)0x7fff001fed15 = t263;
    *(uint8_t*)0x7fff001fed14 = t264;
    *(uint8_t*)0x7fff001fed13 = t265;
    *(uint8_t*)0x7fff001fed12 = t266;
    *(uint8_t*)0x7fff001fed11 = t267;
    *(uint64_t*)0x7fff001fed10 = v3410;

    // 0x181629889: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v3423;

    // 0x181629898: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = t268;
    *(uint8_t*)0x7fff001fecee = t269;
    *(uint8_t*)0x7fff001feced = t270;
    *(uint8_t*)0x7fff001fecec = t271;
    *(uint8_t*)0x7fff001feceb = t272;
    *(uint8_t*)0x7fff001fecea = t273;
    *(uint8_t*)0x7fff001fece9 = t274;
    *(uint64_t*)0x7fff001fece8 = v3436;

    // 0x1816298a7: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = t275;
    *(uint8_t*)0x7fff001fed2e = t276;
    *(uint8_t*)0x7fff001fed2d = t277;
    *(uint8_t*)0x7fff001fed2c = t278;
    *(uint8_t*)0x7fff001fed2b = t279;
    *(uint8_t*)0x7fff001fed2a = t280;
    *(uint8_t*)0x7fff001fed29 = t281;
    *(uint64_t*)0x7fff001fed28 = v3449;

    // 0x1816298b6: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = t282;
    *(uint8_t*)0x7fff001fed06 = t283;
    *(uint8_t*)0x7fff001fed05 = t284;
    *(uint8_t*)0x7fff001fed04 = t285;
    *(uint8_t*)0x7fff001fed03 = t286;
    *(uint8_t*)0x7fff001fed02 = t287;
    *(uint8_t*)0x7fff001fed01 = t288;
    *(uint64_t*)0x7fff001fed00 = v3462;

    // 0x1816298c5: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = t289;
    *(uint8_t*)0x7fff001fedde = t290;
    *(uint8_t*)0x7fff001feddd = t291;
    *(uint8_t*)0x7fff001feddc = t292;
    *(uint8_t*)0x7fff001feddb = t293;
    *(uint8_t*)0x7fff001fedda = t294;
    *(uint8_t*)0x7fff001fedd9 = t295;
    *(uint64_t*)0x7fff001fedd8 = v3475;

    // 0x181629974: mov qword ptr [rbp - 0x10], r10
    *(uint64_t*)0x7fff001fee20 = v3601;

    // 0x1816299b6: mov qword ptr [rbp - 0x138], r11
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v3732;

    // 0x1816299fd: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v3812;

    // 0x181629a0e: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v3834;

    // 0x181629a45: mov dword ptr [rbp - 0x88], eax
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint8_t*)0x7fff001feda8 = 0x0;
    *(uint32_t*)0x7fff001feda8 = 0x0;

    // 0x181629a60: cmp r13d, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x181629a6c: mov qword ptr [rbp - 0x50], rsi
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v3937;

    // 0x181629a85: test eax, 0x7fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x181629a94: test edx, 0x7fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x181629abb: mov qword ptr [rbp - 0x30], r8
    *(uint64_t*)0x7fff001fee00 = v4095;

    // 0x181629acc: mov qword ptr [rbp - 0x70], rdi
    *(uint64_t*)0x7fff001fedc0 = v3902;

    // 0x181629ad7: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v4139;

    // 0x181629af4: mov dword ptr [rbp - 0x38], edi
    *(uint32_t*)0x7fff001fedf8 = 0x0;

    // 0x181629afb: mov dword ptr [rbp - 0x68], eax
    *(uint32_t*)0x7fff001fedc8 = 0x0;

    // 0x181629b16: mov qword ptr [rbp - 0x110], r12
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x7f;
    *(uint8_t*)0x7fff001fed24 = 0xff;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x1f;
    *(uint8_t*)0x7fff001fed21 = 0xee;
    *(uint64_t*)0x7fff001fed20 = v2673;

    // 0x181629b20: cmp eax, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x181629b30: mov qword ptr [rbp - 0x98], rdx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v4178;

    // 0x181629b51: cmp r8d, edi
    *(bytes<0>*)<sym> = 0x1000;

    // 0x181629b6d: cmp eax, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x181629b75: test ebx, 0x7fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x181629b89: test eax, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x181629b9c: cmp edx, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x181629bb4: mov qword ptr [rbp - 0x90], r14
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v3906;

    // 0x181629bc2: test eax, 0x7fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x181629bd8: test edx, 0x7fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x181629bec: mov qword ptr [rbp - 0x20], r9
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v4628;

    // 0x181629bf7: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v4649;

    // 0x181629c04: mov qword ptr [rbp - 0xf0], rdx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v4670;

    // 0x181629c0d: cmp dword ptr [rbp - 0x68], edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x181629c23: mov qword ptr [rbp - 0xe0], rdx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v4707;

    // 0x181629c2a: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v4717;

    // 0x181629c33: mov dword ptr [rbp - 0x84], edx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint32_t*)0x7fff001fedac = 0x0;

    // 0x181629c3b: cmp dword ptr [rbp - 0x38], edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x181629c43: test esi, 0x7fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x181629c50: mov qword ptr [rbp - 0xe8], rdx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v4805;

    // 0x181629c5b: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v4823;

    // 0x181629d7c: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v5192;

    // 0x181629e3c: mov qword ptr [rdx + r9], rsi
    *(uint8_t*)0x7fff001ff027 = 0x0;
    *(uint8_t*)0x7fff001ff026 = 0x0;
    *(uint8_t*)0x7fff001ff025 = 0x0;
    *(uint8_t*)0x7fff001ff024 = 0x0;
    *(uint8_t*)0x7fff001ff023 = 0x0;
    *(uint8_t*)0x7fff001ff022 = 0x0;
    *(uint8_t*)0x7fff001ff021 = 0x0;
    *(uint64_t*)0x7fff001ff020 = v5335;

    // 0x181629e4e: mov qword ptr [rbp - 0xd8], r8
    *(uint8_t*)0x7fff001fed5f = 0x83;
    *(uint8_t*)0x7fff001fed5e = 0x9d;
    *(uint8_t*)0x7fff001fed5d = 0x2c;
    *(uint8_t*)0x7fff001fed5c = 0xb;
    *(uint8_t*)0x7fff001fed5b = 0xe7;
    *(uint8_t*)0x7fff001fed5a = 0xe2;
    *(uint8_t*)0x7fff001fed59 = 0xe2;
    *(uint64_t*)0x7fff001fed58 = v5409;

    // 0x181629ec4: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = t296;
    *(uint8_t*)0x7fff001fed66 = t297;
    *(uint8_t*)0x7fff001fed65 = t298;
    *(uint8_t*)0x7fff001fed64 = t299;
    *(uint8_t*)0x7fff001fed63 = t300;
    *(uint8_t*)0x7fff001fed62 = t301;
    *(uint8_t*)0x7fff001fed61 = t302;
    *(uint64_t*)0x7fff001fed60 = v5542;

    // 0x181629f0a: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = t303;
    *(uint8_t*)0x7fff001fed6e = t304;
    *(uint8_t*)0x7fff001fed6d = t305;
    *(uint8_t*)0x7fff001fed6c = t306;
    *(uint8_t*)0x7fff001fed6b = t307;
    *(uint8_t*)0x7fff001fed6a = t308;
    *(uint8_t*)0x7fff001fed69 = t309;
    *(uint64_t*)0x7fff001fed68 = v5622;

    // 0x181629f50: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t310;
    *(uint8_t*)0x7fff001fedde = t311;
    *(uint8_t*)0x7fff001feddd = t312;
    *(uint8_t*)0x7fff001feddc = t313;
    *(uint8_t*)0x7fff001feddb = t314;
    *(uint8_t*)0x7fff001fedda = t315;
    *(uint8_t*)0x7fff001fedd9 = t316;
    *(uint64_t*)0x7fff001fedd8 = v5702;

    // 0x181629f7f: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v5748;

    // 0x181629f92: movzx eax, al
    *(bytes<0>*)<sym> = t317;
    *(bytes<0>*)<sym> = t318;

    // 0x181629f95: and eax, r15d
    *(bytes<0>*)<sym> = t319;

    // 0x181629f9b: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t320;
    *(uint8_t*)0x7fff001fee1e = t321;
    *(uint8_t*)0x7fff001fee1d = t322;
    *(uint8_t*)0x7fff001fee1c = t323;
    *(uint8_t*)0x7fff001fee1b = t324;
    *(uint8_t*)0x7fff001fee1a = t325;
    *(uint8_t*)0x7fff001fee19 = t326;
    *(uint64_t*)0x7fff001fee18 = v5798;

    // 0x181629fa6: mov qword ptr [rbp - 0x28], rdi
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5820;

    // 0x181629fe4: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t327;
    *(uint8_t*)0x7fff001fedd6 = t328;
    *(uint8_t*)0x7fff001fedd5 = t329;
    *(uint8_t*)0x7fff001fedd4 = t330;
    *(uint8_t*)0x7fff001fedd3 = t331;
    *(uint8_t*)0x7fff001fedd2 = t332;
    *(uint8_t*)0x7fff001fedd1 = t333;
    *(uint64_t*)0x7fff001fedd0 = v5898;

    // 0x181629ff6: mov qword ptr [rbp - 0x10], rsi
    *(uint8_t*)0x7fff001fee27 = t334;
    *(uint8_t*)0x7fff001fee26 = t335;
    *(uint8_t*)0x7fff001fee25 = t336;
    *(uint8_t*)0x7fff001fee24 = t337;
    *(uint8_t*)0x7fff001fee23 = t338;
    *(uint8_t*)0x7fff001fee22 = t339;
    *(uint8_t*)0x7fff001fee21 = t340;
    *(uint64_t*)0x7fff001fee20 = v5920;

    // 0x18162a0d4: mov qword ptr [rbp - 0xc0], r8
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v6175;

    // 0x18162a124: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xc6dd5723344fe075;

    // 0x18162a163: mov qword ptr [rbp - 0x48], r8
    *(uint8_t*)0x7fff001fedef = 0x1d;
    *(uint8_t*)0x7fff001fedee = 0xed;
    *(uint8_t*)0x7fff001feded = 0xc7;
    *(uint8_t*)0x7fff001fedec = 0xff;
    *(uint8_t*)0x7fff001fedeb = 0x2f;
    *(uint8_t*)0x7fff001fedea = 0xf0;
    *(uint8_t*)0x7fff001fede9 = 0x65;
    *(uint64_t*)0x7fff001fede8 = v6347;

    // 0x18162a1a8: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t341;
    *(uint8_t*)0x7fff001fee26 = t342;
    *(uint8_t*)0x7fff001fee25 = t343;
    *(uint8_t*)0x7fff001fee24 = t344;
    *(uint8_t*)0x7fff001fee23 = t345;
    *(uint8_t*)0x7fff001fee22 = t346;
    *(uint8_t*)0x7fff001fee21 = t347;
    *(uint64_t*)0x7fff001fee20 = v6449;

    // 0x18162a1cb: mov qword ptr [rbp - 0x30], rdi
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v5959;

    // 0x18162a1d9: cmp esi, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18162a1e1: cmp eax, esi
    *(bytes<0>*)<sym> = 0xfffffe01;

    // 0x18162a20c: cmp r9d, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x18162a26b: cmp dword ptr [rbp - 0x88], ebx
    *(bytes<0>*)<sym> = 0xfffffe01;

    // 0x18162a277: cmp edx, ebx
    *(bytes<0>*)<sym> = 0xfffffe01;

    // 0x18162a299: cmp r9d, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x18162a2b1: cmp esi, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x18162a362: movzx edx, sil
    *(bytes<0>*)<sym> = t348;
    *(bytes<0>*)<sym> = t349;

    // 0x18162a366: mov dword ptr [rbp - 0x50], edx
    *(uint8_t*)0x7fff001fede3 = t350;
    *(uint8_t*)0x7fff001fede2 = t351;
    *(uint8_t*)0x7fff001fede1 = t352;
    *(uint32_t*)0x7fff001fede0 = v7154;

    // 0x18162a36e: or ecx, edx
    *(bytes<0>*)<sym> = t353;

    // 0x18162a399: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t354;
    *(uint8_t*)0x7fff001fedb6 = t355;
    *(uint8_t*)0x7fff001fedb5 = t356;
    *(uint8_t*)0x7fff001fedb4 = t357;
    *(uint8_t*)0x7fff001fedb3 = t358;
    *(uint8_t*)0x7fff001fedb2 = t359;
    *(uint8_t*)0x7fff001fedb1 = t360;
    *(uint64_t*)0x7fff001fedb0 = v7234;

    // 0x18162a3b4: cmp r14d, edi
    *(bytes<0>*)<sym> = 0x27;

    // 0x18162a3cd: cmp eax, dword ptr [rbp - 0x84]
    *(bytes<0>*)<sym> = 0x0;

    // 0x18162a53d: mov qword ptr [rax], r10
    *(uint8_t*)0x7fff001fee47 = t361;
    *(uint8_t*)0x7fff001fee46 = t362;
    *(uint8_t*)0x7fff001fee45 = t363;
    *(uint8_t*)0x7fff001fee44 = t364;
    *(uint8_t*)0x7fff001fee43 = t365;
    *(uint8_t*)0x7fff001fee42 = t366;
    *(uint8_t*)0x7fff001fee41 = t367;
    *(uint64_t*)0x7fff001fee40 = v7784;

    // 0x18162a540: mov qword ptr [rax + 0x38], r11
    *(uint8_t*)0x7fff001fee7f = t368;
    *(uint8_t*)0x7fff001fee7e = t369;
    *(uint8_t*)0x7fff001fee7d = t370;
    *(uint8_t*)0x7fff001fee7c = t371;
    *(uint8_t*)0x7fff001fee7b = t372;
    *(uint8_t*)0x7fff001fee7a = t373;
    *(uint8_t*)0x7fff001fee79 = t374;
    *(uint64_t*)0x7fff001fee78 = v7075;

    // 0x18162a548: mov qword ptr [rax + 0x78], r8
    *(uint8_t*)0x7fff001feebf = t375;
    *(uint8_t*)0x7fff001feebe = t376;
    *(uint8_t*)0x7fff001feebd = t377;
    *(uint8_t*)0x7fff001feebc = t378;
    *(uint8_t*)0x7fff001feebb = t379;
    *(uint8_t*)0x7fff001feeba = t380;
    *(uint8_t*)0x7fff001feeb9 = t381;
    *(uint64_t*)0x7fff001feeb8 = v7808;

    // 0x18162a54c: mov qword ptr [rax + 0x80], r14
    *(uint8_t*)0x7fff001feec7 = t382;
    *(uint8_t*)0x7fff001feec6 = t383;
    *(uint8_t*)0x7fff001feec5 = t384;
    *(uint8_t*)0x7fff001feec4 = t385;
    *(uint8_t*)0x7fff001feec3 = t386;
    *(uint8_t*)0x7fff001feec2 = t387;
    *(uint8_t*)0x7fff001feec1 = t388;
    *(uint64_t*)0x7fff001feec0 = v7556;

    // 0x18162a553: mov qword ptr [rax + 0x88], rsi
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint64_t*)0x7fff001feec8 = v7602;

    // 0x18162a55a: mov qword ptr [rax + 0xc8], rcx
    *(uint8_t*)0x7fff001fef0f = t389;
    *(uint8_t*)0x7fff001fef0e = t390;
    *(uint8_t*)0x7fff001fef0d = t391;
    *(uint8_t*)0x7fff001fef0c = t392;
    *(uint8_t*)0x7fff001fef0b = t393;
    *(uint8_t*)0x7fff001fef0a = t394;
    *(uint8_t*)0x7fff001fef09 = t395;
    *(uint64_t*)0x7fff001fef08 = v7765;

    // 0x18162a59b: mov qword ptr [r8 + 0x170], rax
    *(uint64_t*)0x7fff001fefb0 = v7906;

    // 0x18162a5ff: mov qword ptr [r8 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v8003;

    // 0x18162a628: mov qword ptr [r8 + 0x1a0], rcx
    *(uint64_t*)0x7fff001fefe0 = v8046;

    // 0x18162a639: mov qword ptr [r8 + 0x1a8], rax
    *(uint64_t*)0x7fff001fefe8 = v8065;

    // 0x18162a654: mov qword ptr [r8 + 0x1b0], rax
    *(uint64_t*)0x7fff001feff0 = v8088;

    // 0x1803c3499: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3c;
    *(uint8_t*)0x7fff001fee39 = 0x34;
    *(uint64_t*)0x7fff001fee38 = 0x1803c349e;

    // 0x1803c34a6: call 0x180019c40
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3c;
    *(uint8_t*)0x7fff001feff9 = 0x34;
    *(uint64_t*)0x7fff001feff8 = 0x1803c34ab;

    // 0x180019c40: push r15
    *(uint8_t*)0x7fff001feff7 = t396;
    *(uint8_t*)0x7fff001feff6 = t397;
    *(uint8_t*)0x7fff001feff5 = t398;
    *(uint8_t*)0x7fff001feff4 = t399;
    *(uint8_t*)0x7fff001feff3 = t400;
    *(uint8_t*)0x7fff001feff2 = t401;
    *(uint8_t*)0x7fff001feff1 = t402;
    *(uint64_t*)0x7fff001feff0 = v8285;

    // 0x180019c42: push r14
    *(uint8_t*)0x7fff001fefef = t403;
    *(uint8_t*)0x7fff001fefee = t404;
    *(uint8_t*)0x7fff001fefed = t405;
    *(uint8_t*)0x7fff001fefec = t406;
    *(uint8_t*)0x7fff001fefeb = t407;
    *(uint8_t*)0x7fff001fefea = t408;
    *(uint8_t*)0x7fff001fefe9 = t409;
    *(uint64_t*)0x7fff001fefe8 = v8289;

    // 0x180019c44: push r13
    *(uint8_t*)0x7fff001fefe7 = t410;
    *(uint8_t*)0x7fff001fefe6 = t411;
    *(uint8_t*)0x7fff001fefe5 = t412;
    *(uint8_t*)0x7fff001fefe4 = t413;
    *(uint8_t*)0x7fff001fefe3 = t414;
    *(uint8_t*)0x7fff001fefe2 = t415;
    *(uint8_t*)0x7fff001fefe1 = t416;
    *(uint64_t*)0x7fff001fefe0 = v8309;

    // 0x180019c46: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v8299;

    // 0x180019c48: push rsi
    *(uint8_t*)0x7fff001fefd7 = t417;
    *(uint8_t*)0x7fff001fefd6 = t418;
    *(uint8_t*)0x7fff001fefd5 = t419;
    *(uint8_t*)0x7fff001fefd4 = t420;
    *(uint8_t*)0x7fff001fefd3 = t421;
    *(uint8_t*)0x7fff001fefd2 = t422;
    *(uint8_t*)0x7fff001fefd1 = t423;
    *(uint64_t*)0x7fff001fefd0 = v8305;

    // 0x180019c49: push rdi
    *(uint8_t*)0x7fff001fefcf = t424;
    *(uint8_t*)0x7fff001fefce = t425;
    *(uint8_t*)0x7fff001fefcd = t426;
    *(uint8_t*)0x7fff001fefcc = t427;
    *(uint8_t*)0x7fff001fefcb = t428;
    *(uint8_t*)0x7fff001fefca = t429;
    *(uint8_t*)0x7fff001fefc9 = t430;
    *(uint64_t*)0x7fff001fefc8 = v8263;

    // 0x180019c4a: push rbp
    *(uint8_t*)0x7fff001fefc7 = t431;
    *(uint8_t*)0x7fff001fefc6 = t432;
    *(uint8_t*)0x7fff001fefc5 = t433;
    *(uint8_t*)0x7fff001fefc4 = t434;
    *(uint8_t*)0x7fff001fefc3 = t435;
    *(uint8_t*)0x7fff001fefc2 = t436;
    *(uint8_t*)0x7fff001fefc1 = t437;
    *(uint64_t*)0x7fff001fefc0 = v8319;

    // 0x180019c4b: push rbx
    *(uint8_t*)0x7fff001fefbf = t438;
    *(uint8_t*)0x7fff001fefbe = t439;
    *(uint8_t*)0x7fff001fefbd = t440;
    *(uint8_t*)0x7fff001fefbc = t441;
    *(uint8_t*)0x7fff001fefbb = t442;
    *(uint8_t*)0x7fff001fefba = t443;
    *(uint8_t*)0x7fff001fefb9 = t444;
    *(uint64_t*)0x7fff001fefb8 = v8297;

    // 0x180019c83: test r14, r14
    *(bytes<0>*)<sym> = v8451;

    // 0x180019c9a: cmp r14, rcx
    *(bytes<0>*)<sym> = v8451;

    // 0x180019cad: mov qword ptr [rsp + 0x60], r15
    *(uint8_t*)0x7fff001fefb7 = t445;
    *(uint8_t*)0x7fff001fefb6 = t446;
    *(uint8_t*)0x7fff001fefb5 = t447;
    *(uint8_t*)0x7fff001fefb4 = t448;
    *(uint8_t*)0x7fff001fefb3 = t449;
    *(uint8_t*)0x7fff001fefb2 = t450;
    *(uint8_t*)0x7fff001fefb1 = t451;
    *(uint64_t*)0x7fff001fefb0 = v8445;

    // 0x180019cbb: mov qword ptr [rsp + 0x48], rcx
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint64_t*)0x7fff001fef98 = v8550;

    // 0x180019ce2: mov qword ptr [rsp + 0x30], rbp
    *(uint8_t*)0x7fff001fef87 = t452;
    *(uint8_t*)0x7fff001fef86 = t453;
    *(uint8_t*)0x7fff001fef85 = t454;
    *(uint8_t*)0x7fff001fef84 = t455;
    *(uint8_t*)0x7fff001fef83 = t456;
    *(uint8_t*)0x7fff001fef82 = t457;
    *(uint8_t*)0x7fff001fef81 = t458;
    *(uint64_t*)0x7fff001fef80 = v8447;

    // 0x180019cea: mov ecx, r15d
    *(bytes<0>*)<sym> = t459;

    // 0x180019d14: cmp rbp, r8
    *(bytes<0>*)<sym> = 0xfffffffffffffff0;

    // 0x180019d17: mov qword ptr [rsp + 0x58], r8
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = v8569;

    // 0x180019d20: cmp rax, rcx
    *(bytes<0>*)<sym> = t460;

    // 0x180019d3f: mov qword ptr [rsp + 0x50], r9
    *(uint8_t*)0x7fff001fefa7 = t461;
    *(uint8_t*)0x7fff001fefa6 = t462;
    *(uint8_t*)0x7fff001fefa5 = t463;
    *(uint8_t*)0x7fff001fefa4 = t464;
    *(uint8_t*)0x7fff001fefa3 = t465;
    *(uint8_t*)0x7fff001fefa2 = t466;
    *(uint8_t*)0x7fff001fefa1 = t467;
    *(uint64_t*)0x7fff001fefa0 = v8291;

    // 0x180019d65: call r8
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x1;
    *(uint8_t*)0x7fff001fef4b = 0x80;
    *(uint8_t*)0x7fff001fef4a = 0x1;
    *(uint8_t*)0x7fff001fef49 = 0x9d;
    *(uint64_t*)0x7fff001fef48 = 0x180019d68;

    // 0xb0298e54db6806db: add byte ptr [rax], al
    *(uint8_t*)0x0 = t468;
    *(uint8_t*)0x0 = t468;

    // 0xb0298e54db6806dd: add byte ptr [rax], al
    *(uint8_t*)0x0 = t469;
    *(uint8_t*)0x0 = t469;

    // 0xb0298e54db6806df: add byte ptr [rax], al
    *(uint8_t*)0x0 = t470;
    *(uint8_t*)0x0 = t470;

    // 0xb0298e54db6806e1: add byte ptr [rax], al
    *(uint8_t*)0x0 = t471;
    *(uint8_t*)0x0 = t471;

    // 0xb0298e54db6806e3: add byte ptr [rax], al
    *(uint8_t*)0x0 = t472;
    *(uint8_t*)0x0 = t472;

    // 0xb0298e54db6806e5: add byte ptr [rax], al
    *(uint8_t*)0x0 = t473;
    *(uint8_t*)0x0 = t473;

    // 0xb0298e54db6806e7: add byte ptr [rax], al
    *(uint8_t*)0x0 = t474;
    *(uint8_t*)0x0 = t474;

    // 0xb0298e54db6806e9: add byte ptr [rax], al
    *(uint8_t*)0x0 = t475;
    *(uint8_t*)0x0 = t475;

    // 0xb0298e54db6806eb: add byte ptr [rax], al
    *(uint8_t*)0x0 = t476;
    *(uint8_t*)0x0 = t476;

    // 0xb0298e54db6806ed: add byte ptr [rax], al
    *(uint8_t*)0x0 = t477;
    *(uint8_t*)0x0 = t477;

    // 0xb0298e54db6806ef: add byte ptr [rax], al
    *(uint8_t*)0x0 = t478;
    *(uint8_t*)0x0 = t478;

    // 0xb0298e54db6806f1: add byte ptr [rax], al
    *(uint8_t*)0x0 = t479;
    *(uint8_t*)0x0 = t479;

    // 0xb0298e54db6806f3: add byte ptr [rax], al
    *(uint8_t*)0x0 = t480;
    *(uint8_t*)0x0 = t480;

    // 0xb0298e54db6806f5: add byte ptr [rax], al
    *(uint8_t*)0x0 = t481;
    *(uint8_t*)0x0 = t481;

    // 0xb0298e54db6806f7: add byte ptr [rax], al
    *(uint8_t*)0x0 = t482;
    *(uint8_t*)0x0 = t482;

    // 0xb0298e54db6806f9: add byte ptr [rax], al
    *(uint8_t*)0x0 = t483;
    *(uint8_t*)0x0 = t483;

    // 0xb0298e54db6806fb: add byte ptr [rax], al
    *(uint8_t*)0x0 = t484;
    *(uint8_t*)0x0 = t484;

    // 0xb0298e54db6806fd: add byte ptr [rax], al
    *(uint8_t*)0x0 = t485;
    *(uint8_t*)0x0 = t485;

    // 0xb0298e54db6806ff: add byte ptr [rax], al
    *(uint8_t*)0x0 = t486;
    *(uint8_t*)0x0 = t486;

    // 0xb0298e54db680701: add byte ptr [rax], al
    *(uint8_t*)0x0 = t487;
    *(uint8_t*)0x0 = t487;

    // 0xb0298e54db680703: add byte ptr [rax], al
    *(uint8_t*)0x0 = t488;
    *(uint8_t*)0x0 = t488;

    // 0xb0298e54db680705: add byte ptr [rax], al
    *(uint8_t*)0x0 = t489;
    *(uint8_t*)0x0 = t489;

    // 0xb0298e54db680707: add byte ptr [rax], al
    *(uint8_t*)0x0 = t490;
    *(uint8_t*)0x0 = t490;

    // 0xb0298e54db680709: add byte ptr [rax], al
    *(uint8_t*)0x0 = t491;
    *(uint8_t*)0x0 = t491;

    // 0xb0298e54db68070b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t492;
    *(uint8_t*)0x0 = t492;

    // 0xb0298e54db68070d: add byte ptr [rax], al
    *(uint8_t*)0x0 = t493;
    *(uint8_t*)0x0 = t493;

    // 0xb0298e54db68070f: add byte ptr [rax], al
    *(uint8_t*)0x0 = t494;
    *(uint8_t*)0x0 = t494;

    // 0xb0298e54db680711: add byte ptr [rax], al
    *(uint8_t*)0x0 = t495;
    *(uint8_t*)0x0 = t495;

    // 0xb0298e54db680713: add byte ptr [rax], al
    *(uint8_t*)0x0 = t496;
    *(uint8_t*)0x0 = t496;

    // 0xb0298e54db680715: add byte ptr [rax], al
    *(uint8_t*)0x0 = t497;
    *(uint8_t*)0x0 = t497;

    // 0xb0298e54db680717: add byte ptr [rax], al
    *(uint8_t*)0x0 = t498;
    *(uint8_t*)0x0 = t498;

    // 0xb0298e54db680719: add byte ptr [rax], al
    *(uint8_t*)0x0 = t499;
    *(uint8_t*)0x0 = t499;

    // 0xb0298e54db68071b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t500;
    *(uint8_t*)0x0 = t500;

    // 0xb0298e54db68071d: add byte ptr [rax], al
    *(uint8_t*)0x0 = t501;
    *(uint8_t*)0x0 = t501;

    // 0xb0298e54db68071f: add byte ptr [rax], al
    *(uint8_t*)0x0 = t502;
    *(uint8_t*)0x0 = t502;

    // 0xb0298e54db680721: add byte ptr [rax], al
    *(uint8_t*)0x0 = t503;
    *(uint8_t*)0x0 = t503;

    // 0xb0298e54db680723: add byte ptr [rax], al
    *(uint8_t*)0x0 = t504;
    *(uint8_t*)0x0 = t504;

    // 0xb0298e54db680725: add byte ptr [rax], al
    *(uint8_t*)0x0 = t505;
    *(uint8_t*)0x0 = t505;

    // 0xb0298e54db680727: add byte ptr [rax], al
    *(uint8_t*)0x0 = t506;
    *(uint8_t*)0x0 = t506;

    // 0xb0298e54db680729: add byte ptr [rax], al
    *(uint8_t*)0x0 = t507;
    *(uint8_t*)0x0 = t507;

    // 0xb0298e54db68072b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t508;
    *(uint8_t*)0x0 = t508;

    // 0xb0298e54db68072d: add byte ptr [rax], al
    *(uint8_t*)0x0 = t509;
    *(uint8_t*)0x0 = t509;

    // 0xb0298e54db68072f: add byte ptr [rax], al
    *(uint8_t*)0x0 = t510;
    *(uint8_t*)0x0 = t510;
```
