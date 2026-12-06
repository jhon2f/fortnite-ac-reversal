# Devirtualized pseudocode — chain driver_14041b04c

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14041b04c` |
| seed | `0xd8527903c1469fe6` |
| insns_emulated | `3819` |
| expected_insns | `1157` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x923ace792ecdcc47` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1080 |
| raw mem_writes | 6598 |
| stmts after lifting | 2562 |
| constant-only writes before fold | 1458 |
| constant-only writes after fold  | 1458 |
| byte-stores coalesced | 140 |
| stmts killed by DCE | 791 |
| CSE duplicate RHS avoided | 52 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.53 |

## Final register state (meta.final_regs)

```
   rax = 0x923ace792ecdb7f7
   rcx = 0x0
   rdx = 0x120089
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x923ace792ecdcc49
```

## CSE common sub-expressions

```
    t1 = (v5388 ^ v5384)
    t2 = (v5390 * v5384)
    t3 = (v5401 >> 0x3c)
    t4 = (v5410 >> 0x20)
    t5 = (v5412 >> (zext<64>(extract<7:0>(v5403)) & 0x3f))
    t6 = (v5428 ^ v5426)
    t7 = (v5430 * v5426)
    t8 = (v5441 >> 0x3c)
    t9 = (v5450 >> 0x20)
   t10 = (v5452 >> (zext<64>(extract<7:0>(v5443)) & 0x3f))
   t11 = (v5419 ^ v5397)
   t12 = (v5466 * v5384)
   t13 = (v5459 ^ v5437)
   t14 = (v5477 * v5426)
   t15 = (v5484 ^ v5473)
   t16 = (v5495 + v5488)
   t17 = (v5507 ^ v5505)
   t18 = (v5509 * v5505)
   t19 = (v5520 >> 0x3c)
   t20 = (v5529 >> 0x20)
   t21 = (v5531 >> (zext<64>(extract<7:0>(v5522)) & 0x3f))
   t22 = (v5538 ^ v5516)
   t23 = (v5545 * v5505)
   t24 = (v5552 ^ v5473)
   t25 = (v5563 ^ v5556)
   t26 = (v5574 ^ v5572)
   t27 = (v5576 * v5572)
   t28 = (v5587 >> 0x3c)
   t29 = (v5596 >> 0x20)
   t30 = (v5598 >> (zext<64>(extract<7:0>(v5589)) & 0x3f))
   t31 = (v5605 ^ v5583)
   t32 = (v5612 * v5572)
   t33 = (v5619 ^ v5473)
   t34 = (v5630 ^ v5623)
   t35 = (v5632 | v5565)
   t36 = concat(0x0, ((v5651 == 1) ? 0x1 : 0x0))
   t37 = (v5657 ^ v5655)
   t38 = (v5659 * v5655)
   t39 = (v5670 >> 0x3c)
   t40 = (v5679 >> 0x20)
   t41 = (v5681 >> (zext<64>(extract<7:0>(v5672)) & 0x3f))
   t42 = (v5688 ^ v5666)
   t43 = (v5695 * v5655)
   t44 = (v5702 ^ v5473)
   t45 = concat(0x0, ((v5721 == 1) ? 0x1 : 0x0))
   t46 = zext<?>(v5784)
   t47 = (v5497 * v5792)
   t48 = (v6003 - v5990)
   t49 = (v6026 + v5990)
   t50 = (v6249 - v6241)
   t51 = (v6259 + v6251)
   t52 = (v6381 - v6273)
   t53 = (v6332 - v6273)
   t54 = (v6408 - v6404)
   t55 = (v6428 ^ v6424)
   t56 = (v6430 * v6424)
   t57 = (v6441 >> 0x3c)
   t58 = (v6450 >> 0x20)
   t59 = (v6452 >> (zext<64>(extract<7:0>(v6443)) & 0x3f))
   t60 = (v6466 + v6416)
   t61 = (v6459 ^ v6437)
   t62 = (v6476 * v6424)
   t63 = (v6489 ^ v6487)
   t64 = (v6491 * v6487)
   t65 = (v6502 >> 0x3c)
   t66 = (v6511 >> 0x20)
   t67 = (v6513 >> (zext<64>(extract<7:0>(v6504)) & 0x3f))
   t68 = (v6520 ^ v6498)
   t69 = (v6527 * v6487)
   t70 = (v6483 ^ v6534)
   t71 = (v6547 ^ v6545)
   t72 = (v6549 * v6545)
   t73 = (v6560 >> 0x3c)
   t74 = (v6569 >> 0x20)
   t75 = (v6571 >> (zext<64>(extract<7:0>(v6562)) & 0x3f))
   t76 = (v6585 ^ v6538)
   t77 = (v6578 ^ v6556)
   t78 = (v6594 * v6545)
   t79 = (v6601 ^ v6534)
   t80 = (v6612 ^ v6605)
   t81 = (v6614 | v6587)
   t82 = (v6630 ^ v6628)
   t83 = (v6634 * v6628)
   t84 = (v6645 >> 0x3c)
   t85 = (v6654 >> 0x20)
   t86 = (v6656 >> (zext<64>(extract<7:0>(v6647)) & 0x3f))
   t87 = (v6663 ^ v6641)
   t88 = (v6670 * v6628)
   t89 = (v6677 ^ v6534)
   t90 = (v6688 ^ v6681)
   t91 = (v6712 + v6273)
   t92 = (v6722 - v6714)
   t93 = (v6690 | v6621)
   t94 = concat(0x0, ((v6761 == 1) ? 0x1 : 0x0))
   t95 = (v6803 ^ v6801)
   t96 = (v6805 * v6801)
   t97 = (v6816 >> 0x3c)
   t98 = (v6825 >> 0x20)
   t99 = (v6827 >> (zext<64>(extract<7:0>(v6818)) & 0x3f))
  t100 = zext<?>(v6847)
  t101 = (v6834 ^ v6812)
  t102 = (v6855 * v6801)
  t103 = (v6862 ^ v6534)
  t104 = (v6866 - v6273)
  t105 = (v6873 - v6404)
  t106 = (v6889 - v6745)
  t107 = (v6905 + v6897)
  t108 = (v6714 + v2805)
  t109 = (v6915 + v6745)
  t110 = (v6907 * v6848)
  t111 = (v6923 + v6948)
  t112 = (v6950 + v6931)
  t113 = -(v7020)
  t114 = (v7064 - v7020)
  t115 = (v6981 - v7090)
  t116 = (v7074 + v7108)
  t117 = (v7098 - v7108)
  t118 = (v7120 * v6935)
  t119 = (v7128 + v7112)
  t120 = zext<?>(v7142)
  t121 = zext<?>(v7145)
  t122 = (v7146 + v7146)
  t123 = (v7140 + v7161)
  t124 = (v7163 - v7153)
  t125 = (v7165 & v7175)
  t126 = (v7184 >> 0x24)
  t127 = (v7193 >> 0x23)
  t128 = zext<?>(v7202)
  t129 = (v7167 & v7175)
  t130 = concat(0x0, (((~(v7226) & ~(v7230)) == 1) ? 0x1 : 0x0))
  t131 = zext<?>(v7234)
  t132 = zext<?>(v7267)
  t133 = zext<?>(v7293)
  t134 = zext<?>(v7302)
  t135 = (v7303 << 0x24)
  t136 = (v7311 | v7210)
  t137 = (v7325 - v7327)
  t138 = (v7341 - v7327)
  t139 = (v7327 + v7365)
  t140 = -(v7365)
  t141 = (v7381 * v7389)
  t142 = (v7391 + v7373)
  t143 = concat(extract<63:8>(v7235), 0x0)
  t144 = concat(extract<63:8>(v7395), 0x1)
  t145 = concat(extract<63:8>(v7395), 0x0)
  t146 = (v7490 | v7359)
  t147 = (v7512 | v7514)
  t148 = (v7539 * v7532)
  t149 = (v7577 * v7532)
  t150 = (v7612 * v7532)
  t151 = -(v7695)
  t152 = (v7695 + v7743)
  t153 = -(v7743)
  t154 = (v7759 * v7389)
  t155 = (v7767 + v7751)
  t156 = (v7850 - v7826)
  t157 = (v7866 + v7858)
  t158 = (v7901 * v5785)
  t159 = (v7907 + v7903)
  t160 = (v7962 - v7958)
  t161 = -(v3073)
  t162 = (v7903 - v7919)
  t163 = (v8039 + v8047)
  t164 = (v8049 + 0xbeb14)
  t165 = (v8039 - v8059)
  t166 = (v8071 + v8063)
  t167 = (v8166 * v8174)
  t168 = (v8176 + v8158)
  t169 = (v8205 * v8213)
  t170 = (v8242 * v8213)
  t171 = (v8348 - v8338)
  t172 = (v8368 * v8311)
  t173 = (v8376 + v8360)
  t174 = (v8403 - v8410)
  t175 = (v8428 + v8420)
  t176 = (v8410 + v8442)
  t177 = -(v8442)
  t178 = (v8458 * v8174)
  t179 = (v8466 + v8450)
  t180 = (v8621 * v5785)
  t181 = (v8635 + v8627)
  t182 = (v8627 - v8645)
  t183 = (v8657 + v8649)
  t184 = (v8659 * v8174)
  t185 = (v8623 + v8582)
  t186 = (v8671 + v7919)
  t187 = (v8679 + v8059)
  t188 = (v8695 + v8645)
  t189 = (v8703 + v8667)
  t190 = (v8711 + v6958)
  t191 = (v8727 + v8719)
  t192 = extract<63:56>(v2048)
  t193 = extract<55:48>(v2048)
  t194 = extract<47:40>(v2048)
  t195 = extract<39:32>(v2048)
  t196 = extract<31:24>(v2048)
  t197 = extract<23:16>(v2048)
  t198 = extract<15:8>(v2048)
  t199 = extract<63:56>(v2050)
  t200 = extract<55:48>(v2050)
  t201 = extract<47:40>(v2050)
  t202 = extract<39:32>(v2050)
  t203 = extract<31:24>(v2050)
  t204 = extract<23:16>(v2050)
  t205 = extract<15:8>(v2050)
  t206 = extract<63:56>(v2054)
  t207 = extract<55:48>(v2054)
  t208 = extract<47:40>(v2054)
  t209 = extract<39:32>(v2054)
  t210 = extract<31:24>(v2054)
  t211 = extract<23:16>(v2054)
  t212 = extract<15:8>(v2054)
  t213 = extract<63:56>(v2058)
  t214 = extract<55:48>(v2058)
  t215 = extract<47:40>(v2058)
  t216 = extract<39:32>(v2058)
  t217 = extract<31:24>(v2058)
  t218 = extract<23:16>(v2058)
  t219 = extract<15:8>(v2058)
  t220 = extract<63:56>(v2056)
  t221 = extract<55:48>(v2056)
  t222 = extract<47:40>(v2056)
  t223 = extract<39:32>(v2056)
  t224 = extract<31:24>(v2056)
  t225 = extract<23:16>(v2056)
  t226 = extract<15:8>(v2056)
  t227 = extract<63:56>(v2051)
  t228 = extract<55:48>(v2051)
  t229 = extract<47:40>(v2051)
  t230 = extract<39:32>(v2051)
  t231 = extract<31:24>(v2051)
  t232 = extract<23:16>(v2051)
  t233 = extract<15:8>(v2051)
  t234 = extract<63:56>(v2053)
  t235 = extract<55:48>(v2053)
  t236 = extract<47:40>(v2053)
  t237 = extract<39:32>(v2053)
  t238 = extract<31:24>(v2053)
  t239 = extract<23:16>(v2053)
  t240 = extract<15:8>(v2053)
  t241 = extract<63:56>(v2055)
  t242 = extract<55:48>(v2055)
  t243 = extract<47:40>(v2055)
  t244 = extract<39:32>(v2055)
  t245 = extract<31:24>(v2055)
  t246 = extract<23:16>(v2055)
  t247 = extract<15:8>(v2055)
  t248 = extract<63:56>(v2057)
  t249 = extract<55:48>(v2057)
  t250 = extract<47:40>(v2057)
  t251 = extract<39:32>(v2057)
  t252 = extract<31:24>(v2057)
  t253 = extract<23:16>(v2057)
  t254 = extract<15:8>(v2057)
  t255 = extract<63:56>(v2403)
  t256 = extract<55:48>(v2403)
  t257 = extract<47:40>(v2403)
  t258 = extract<39:32>(v2403)
  t259 = extract<31:24>(v2403)
  t260 = extract<23:16>(v2403)
  t261 = extract<15:8>(v2403)
  t262 = extract<63:56>(v2059)
  t263 = extract<55:48>(v2059)
  t264 = extract<47:40>(v2059)
  t265 = extract<39:32>(v2059)
  t266 = extract<31:24>(v2059)
  t267 = extract<23:16>(v2059)
  t268 = extract<15:8>(v2059)
  t269 = extract<63:56>(v2049)
  t270 = extract<55:48>(v2049)
  t271 = extract<47:40>(v2049)
  t272 = extract<39:32>(v2049)
  t273 = extract<31:24>(v2049)
  t274 = extract<23:16>(v2049)
  t275 = extract<15:8>(v2049)
  t276 = extract<63:56>(v2818)
  t277 = extract<55:48>(v2818)
  t278 = extract<47:40>(v2818)
  t279 = extract<39:32>(v2818)
  t280 = extract<31:24>(v2818)
  t281 = extract<23:16>(v2818)
  t282 = extract<15:8>(v2818)
  t283 = extract<63:56>(v2831)
  t284 = extract<55:48>(v2831)
  t285 = extract<47:40>(v2831)
  t286 = extract<39:32>(v2831)
  t287 = extract<31:24>(v2831)
  t288 = extract<23:16>(v2831)
  t289 = extract<15:8>(v2831)
  t290 = extract<63:56>(v2963)
  t291 = extract<55:48>(v2963)
  t292 = extract<47:40>(v2963)
  t293 = extract<39:32>(v2963)
  t294 = extract<31:24>(v2963)
  t295 = extract<23:16>(v2963)
  t296 = extract<15:8>(v2963)
  t297 = extract<63:56>(v2980)
  t298 = extract<55:48>(v2980)
  t299 = extract<47:40>(v2980)
  t300 = extract<39:32>(v2980)
  t301 = extract<31:24>(v2980)
  t302 = extract<23:16>(v2980)
  t303 = extract<15:8>(v2980)
  t304 = extract<63:56>(v3006)
  t305 = extract<55:48>(v3006)
  t306 = extract<47:40>(v3006)
  t307 = extract<39:32>(v3006)
  t308 = extract<31:24>(v3006)
  t309 = extract<23:16>(v3006)
  t310 = extract<15:8>(v3006)
  t311 = extract<63:56>(v3021)
  t312 = extract<55:48>(v3021)
  t313 = extract<47:40>(v3021)
  t314 = extract<39:32>(v3021)
  t315 = extract<31:24>(v3021)
  t316 = extract<23:16>(v3021)
  t317 = extract<15:8>(v3021)
  t318 = extract<63:56>(v3034)
  t319 = extract<55:48>(v3034)
  t320 = extract<47:40>(v3034)
  t321 = extract<39:32>(v3034)
  t322 = extract<31:24>(v3034)
  t323 = extract<23:16>(v3034)
  t324 = extract<15:8>(v3034)
  t325 = extract<63:56>(v3047)
  t326 = extract<55:48>(v3047)
  t327 = extract<47:40>(v3047)
  t328 = extract<39:32>(v3047)
  t329 = extract<31:24>(v3047)
  t330 = extract<23:16>(v3047)
  t331 = extract<15:8>(v3047)
  t332 = extract<63:56>(v3060)
  t333 = extract<55:48>(v3060)
  t334 = extract<47:40>(v3060)
  t335 = extract<39:32>(v3060)
  t336 = extract<31:24>(v3060)
  t337 = extract<23:16>(v3060)
  t338 = extract<15:8>(v3060)
  t339 = extract<63:56>(v3073)
  t340 = extract<55:48>(v3073)
  t341 = extract<47:40>(v3073)
  t342 = extract<39:32>(v3073)
  t343 = extract<31:24>(v3073)
  t344 = extract<23:16>(v3073)
  t345 = extract<15:8>(v3073)
  t346 = (v5706 - v5713)
  t347 = (extract<31:0>(v5782) & extract<31:0>(v5653))
  t348 = extract<63:56>(v5785)
  t349 = extract<55:48>(v5785)
  t350 = extract<47:40>(v5785)
  t351 = extract<39:32>(v5785)
  t352 = extract<31:24>(v5784)
  t353 = extract<23:16>(v5784)
  t354 = extract<15:8>(v5784)
  t355 = (extract<31:0>(v6799) & 0x1)
  t356 = extract<63:56>(v6848)
  t357 = extract<55:48>(v6848)
  t358 = extract<47:40>(v6848)
  t359 = extract<39:32>(v6848)
  t360 = extract<31:24>(v6847)
  t361 = extract<23:16>(v6847)
  t362 = extract<15:8>(v6847)
  t363 = extract<63:56>(v6958)
  t364 = extract<55:48>(v6958)
  t365 = extract<47:40>(v6958)
  t366 = extract<39:32>(v6958)
  t367 = extract<31:24>(v6958)
  t368 = extract<23:16>(v6958)
  t369 = extract<15:8>(v6958)
  t370 = extract<31:0>(v7140)
  t371 = (v7142 & 0xf0e9a703)
  t372 = (extract<31:0>(v7195) & 0x455e296)
  t373 = (v7210 - v7177)
  t374 = (extract<31:0>(v7232) | v7202)
  t375 = (v7177 - v7161)
  t376 = (extract<31:0>(v7186) + zext<?>(v7244))
  t377 = (v7267 - v7234)
  t378 = (v7293 + 0x22af14b)
  t379 = extract<63:56>(v7439)
  t380 = extract<55:48>(v7439)
  t381 = extract<47:40>(v7439)
  t382 = extract<39:32>(v7439)
  t383 = extract<31:24>(v7439)
  t384 = extract<23:16>(v7439)
  t385 = extract<15:8>(v7439)
  t386 = extract<63:56>(v7132)
  t387 = extract<55:48>(v7132)
  t388 = extract<47:40>(v7132)
  t389 = extract<39:32>(v7132)
  t390 = extract<31:24>(v7132)
  t391 = extract<23:16>(v7132)
  t392 = extract<15:8>(v7132)
  t393 = extract<63:56>(v7395)
  t394 = extract<55:48>(v7395)
  t395 = extract<47:40>(v7395)
  t396 = extract<39:32>(v7395)
  t397 = extract<31:24>(v7395)
  t398 = extract<23:16>(v7395)
  t399 = extract<15:8>(v7395)
  t400 = extract<63:56>(v7492)
  t401 = extract<55:48>(v7492)
  t402 = extract<47:40>(v7492)
  t403 = extract<39:32>(v7492)
  t404 = extract<31:24>(v7492)
  t405 = extract<23:16>(v7492)
  t406 = extract<15:8>(v7492)
  t407 = extract<63:56>(v7532)
  t408 = extract<55:48>(v7532)
  t409 = extract<47:40>(v7532)
  t410 = extract<39:32>(v7532)
  t411 = extract<31:24>(v7532)
  t412 = extract<23:16>(v7532)
  t413 = extract<15:8>(v7532)
  t414 = extract<63:56>(v7556)
  t415 = extract<55:48>(v7556)
  t416 = extract<47:40>(v7556)
  t417 = extract<39:32>(v7556)
  t418 = extract<31:24>(v7556)
  t419 = extract<23:16>(v7556)
  t420 = extract<15:8>(v7556)
  t421 = extract<63:56>(v7589)
  t422 = extract<55:48>(v7589)
  t423 = extract<47:40>(v7589)
  t424 = extract<39:32>(v7589)
  t425 = extract<31:24>(v7589)
  t426 = extract<23:16>(v7589)
  t427 = extract<15:8>(v7589)
  t428 = extract<63:56>(v7624)
  t429 = extract<55:48>(v7624)
  t430 = extract<47:40>(v7624)
  t431 = extract<39:32>(v7624)
  t432 = extract<31:24>(v7624)
  t433 = extract<23:16>(v7624)
  t434 = extract<15:8>(v7624)
  t435 = extract<63:56>(v7771)
  t436 = extract<55:48>(v7771)
  t437 = extract<47:40>(v7771)
  t438 = extract<39:32>(v7771)
  t439 = extract<31:24>(v7771)
  t440 = extract<23:16>(v7771)
  t441 = extract<15:8>(v7771)
  t442 = extract<63:56>(v7805)
  t443 = extract<55:48>(v7805)
  t444 = extract<47:40>(v7805)
  t445 = extract<39:32>(v7805)
  t446 = extract<31:24>(v7805)
  t447 = extract<23:16>(v7805)
  t448 = extract<15:8>(v7805)
  t449 = extract<63:56>(v7826)
  t450 = extract<55:48>(v7826)
  t451 = extract<47:40>(v7826)
  t452 = extract<39:32>(v7826)
  t453 = extract<31:24>(v7826)
  t454 = extract<23:16>(v7826)
  t455 = extract<15:8>(v7826)
  t456 = extract<63:56>(v7939)
  t457 = extract<55:48>(v7939)
  t458 = extract<47:40>(v7939)
  t459 = extract<39:32>(v7939)
  t460 = extract<31:24>(v7939)
  t461 = extract<23:16>(v7939)
  t462 = extract<15:8>(v7939)
  t463 = extract<63:56>(v8180)
  t464 = extract<55:48>(v8180)
  t465 = extract<47:40>(v8180)
  t466 = extract<39:32>(v8180)
  t467 = extract<31:24>(v8180)
  t468 = extract<23:16>(v8180)
  t469 = extract<15:8>(v8180)
  t470 = extract<63:56>(v8219)
  t471 = extract<55:48>(v8219)
  t472 = extract<47:40>(v8219)
  t473 = extract<39:32>(v8219)
  t474 = extract<31:24>(v8219)
  t475 = extract<23:16>(v8219)
  t476 = extract<15:8>(v8219)
  t477 = extract<63:56>(v8254)
  t478 = extract<55:48>(v8254)
  t479 = extract<47:40>(v8254)
  t480 = extract<39:32>(v8254)
  t481 = extract<31:24>(v8254)
  t482 = extract<23:16>(v8254)
  t483 = extract<15:8>(v8254)
  t484 = extract<63:56>(v8317)
  t485 = extract<55:48>(v8317)
  t486 = extract<47:40>(v8317)
  t487 = extract<39:32>(v8317)
  t488 = extract<31:24>(v8317)
  t489 = extract<23:16>(v8317)
  t490 = extract<15:8>(v8317)
  t491 = extract<63:56>(v8380)
  t492 = extract<55:48>(v8380)
  t493 = extract<47:40>(v8380)
  t494 = extract<39:32>(v8380)
  t495 = extract<31:24>(v8380)
  t496 = extract<23:16>(v8380)
  t497 = extract<15:8>(v8380)
  t498 = extract<63:56>(v8470)
  t499 = extract<55:48>(v8470)
  t500 = extract<47:40>(v8470)
  t501 = extract<39:32>(v8470)
  t502 = extract<31:24>(v8470)
  t503 = extract<23:16>(v8470)
  t504 = extract<15:8>(v8470)
  t505 = extract<7:0>(v8797)
  t506 = (0x2 * extract<7:0>(v8797))
  t507 = (0x3 * extract<7:0>(v8797))
  t508 = (0x4 * extract<7:0>(v8797))
  t509 = (0x5 * extract<7:0>(v8797))
  t510 = (0x6 * extract<7:0>(v8797))
  t511 = (0x7 * extract<7:0>(v8797))
  t512 = (0x8 * extract<7:0>(v8797))
  t513 = (0x9 * extract<7:0>(v8797))
  t514 = (0xa * extract<7:0>(v8797))
  t515 = (0xb * extract<7:0>(v8797))
  t516 = (0xc * extract<7:0>(v8797))
  t517 = (0xd * extract<7:0>(v8797))
  t518 = (0xe * extract<7:0>(v8797))
  t519 = (0xf * extract<7:0>(v8797))
  t520 = (0x10 * extract<7:0>(v8797))
  t521 = (0x11 * extract<7:0>(v8797))
  t522 = (0x12 * extract<7:0>(v8797))
  t523 = (0x13 * extract<7:0>(v8797))
  t524 = (0x14 * extract<7:0>(v8797))
  t525 = (0x15 * extract<7:0>(v8797))
  t526 = (0x16 * extract<7:0>(v8797))
  t527 = (0x17 * extract<7:0>(v8797))
  t528 = (0x18 * extract<7:0>(v8797))
  t529 = (0x19 * extract<7:0>(v8797))
  t530 = (0x1a * extract<7:0>(v8797))
  t531 = (0x1b * extract<7:0>(v8797))
  t532 = (0x1c * extract<7:0>(v8797))
  t533 = (0x1d * extract<7:0>(v8797))
  t534 = (0x1e * extract<7:0>(v8797))
  t535 = (0x1f * extract<7:0>(v8797))
  t536 = (0x20 * extract<7:0>(v8797))
  t537 = (0x21 * extract<7:0>(v8797))
  t538 = (0x22 * extract<7:0>(v8797))
  t539 = (0x23 * extract<7:0>(v8797))
  t540 = (0x24 * extract<7:0>(v8797))
  t541 = (0x25 * extract<7:0>(v8797))
  t542 = (0x26 * extract<7:0>(v8797))
  t543 = (0x27 * extract<7:0>(v8797))
  t544 = (0x28 * extract<7:0>(v8797))
  t545 = (0x29 * extract<7:0>(v8797))
  t546 = (0x2a * extract<7:0>(v8797))
  t547 = (0x2b * extract<7:0>(v8797))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14004774c: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1425177dc: mov rbp, rsp
    rbp = v2783;

    // 0x1425177e6: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x1425177f1: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x1425177fd: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x142517815: mov rdx, qword ptr [r12 + 0xa8]
    rdx = v2315;

    // 0x14251781d: mov r13, qword ptr [r12 + 0x1a0]
    r13 = v2744;

    // 0x142517837: mov rsi, rcx
    rsi = v2878;

    // 0x142517841: mov rcx, rdx
    rcx = v2857;

    // 0x142517844: mov r9, rdx
    r9 = v2857;

    // 0x142517885: mov r11, r9
    r11 = v2886;

    // 0x14251788b: mov rax, qword ptr [r12 + 0x50]
    rax = v2054;

    // 0x142517894: imul rcx, rsi
    rcx = v2926;

    // 0x142517898: mov rax, qword ptr [r12 + 0x88]
    rax = v2058;

    // 0x1425178a7: mov rax, qword ptr [r12 + 0xc0]
    rax = v2390;

    // 0x1425178b6: mov rax, qword ptr [r12 + 0xe8]
    rax = v2051;

    // 0x1425178c5: mov r9, qword ptr [r12 + 0xf0]
    r9 = v2406;

    // 0x1425178cd: mov rax, qword ptr [r12 + 0xf8]
    rax = v2053;

    // 0x1425178dc: mov rax, qword ptr [r12 + 0x120]
    rax = v2057;

    // 0x1425178eb: mov rax, qword ptr [r12 + 0x150]
    rax = v2403;

    // 0x1425178fa: mov rax, qword ptr [r12 + 0x158]
    rax = v2059;

    // 0x142517909: mov rax, qword ptr [r12 + 0x170]
    rax = v2049;

    // 0x142517918: mov rax, qword ptr [r12 + 0x198]
    rax = v2729;

    // 0x14251792b: mov rdx, r8
    rdx = v2882;

    // 0x142517981: imul r10, r8
    r10 = v3184;

    // 0x14251799f: mov r8, rdx
    r8 = v3110;

    // 0x1425179a9: mov rax, r8
    rax = v3247;

    // 0x1425179bc: imul rcx, rdi
    rcx = v3267;

    // 0x1425179e6: imul rdx, rsi
    rdx = v3306;

    // 0x1425179f5: mov r10, r9
    r10 = v3019;

    // 0x1425179ff: mov rax, r9
    rax = v3019;

    // 0x142517a10: mov rdi, rax
    rdi = v3379;

    // 0x142517a1a: mov rcx, rax
    rcx = v3401;

    // 0x142517a1d: mov r9, rdx
    r9 = v3402;

    // 0x142517a2d: mov r10, rax
    r10 = v3412;

    // 0x142517a56: add rax, rcx
    rax = v3406;

    // 0x142517a8c: mov rcx, rax
    rcx = v3470;

    // 0x142517a98: mov r11, rax
    r11 = v3470;

    // 0x142517ad6: mov r10, rax
    r10 = v3470;

    // 0x142517ae6: mov rdx, rax
    rdx = v3470;

    // 0x142517b4f: mov rdx, rcx
    rdx = v3838;

    // 0x142517b80: mov rdi, qword ptr [rbp - 0x20]
    rdi = v3152;

    // 0x142517b84: imul rcx, rdi
    rcx = v3866;

    // 0x142517b98: imul r9, rsi
    r9 = v3929;

    // 0x142517bac: mov rax, r8
    rax = v3247;

    // 0x142517bc8: imul rcx, rax
    rcx = v3978;

    // 0x142517bcc: mov r11, qword ptr [rbp - 0x28]
    r11 = v2953;

    // 0x142517be7: mov rcx, r8
    rcx = v3247;

    // 0x142517bfa: imul rdx, rax
    rdx = v4051;

    // 0x142517c18: mov rcx, r8
    rcx = v3247;

    // 0x142517c2b: imul rdx, rax
    rdx = v4111;

    // 0x142517c46: mov rcx, r8
    rcx = v3247;

    // 0x142517c59: imul rdx, rax
    rdx = v4171;

    // 0x142517c74: mov rcx, r8
    rcx = v3247;

    // 0x142517c87: imul rdx, rax
    rdx = v4231;

    // 0x142517cb2: imul rcx, rax
    rcx = v4289;

    // 0x142517ce5: mov rsi, qword ptr [rbp - 0xd0]
    rsi = v2993;

    // 0x142517d1d: mov r14, rbx
    r14 = v4394;

    // 0x142517d27: mov rcx, r14
    rcx = v4407;

    // 0x142517d2e: mov rax, r14
    rax = v4407;

    // 0x142517d49: mov r12, rbx
    r12 = v4394;

    // 0x142517d53: mov rcx, r12
    rcx = v4458;

    // 0x142517d5a: mov r11, r12
    r11 = v4458;

    // 0x142517d61: shr r11, cl
    r11 = v4473;

    // 0x142517d90: mov rax, rbx
    rax = v4394;

    // 0x142517d9a: mov rcx, rax
    rcx = v4547;

    // 0x142517da1: mov r10, rax
    r10 = v4547;

    // 0x142517dc2: imul r8, rdi
    r8 = v4347;

    // 0x142517dd7: mov r10, rax
    r10 = v4611;

    // 0x142517df8: mov rcx, rbx
    rcx = v4654;

    // 0x142517dff: mov r12, rbx
    r12 = v4654;

    // 0x142517e2f: mov rbx, rcx
    rbx = v4715;

    // 0x142517e32: add rdx, r10
    rdx = v4621;

    // 0x142517e35: mov r15, qword ptr [rbp - 0x10]
    r15 = v3213;

    // 0x142517e39: imul rdx, r15
    rdx = v4728;

    // 0x142517e40: mov r10, rdx
    r10 = v4742;

    // 0x142517e50: mov r14, qword ptr [rbp - 8]
    r14 = v2888;

    // 0x142517e81: mov r8, qword ptr [rbp - 0x28]
    r8 = v2953;

    // 0x142517eac: mov r12, qword ptr [rbp - 0x20]
    r12 = v3152;

    // 0x142517eb0: imul rcx, r12
    rcx = v4773;

    // 0x142517ebf: add rdx, rax
    rdx = v4611;

    // 0x142517ec9: add rsi, rax
    rsi = v4876;

    // 0x142517ecc: mov rax, r15
    rax = v4736;

    // 0x142517ecf: imul rsi, r15
    rsi = v4888;

    // 0x142517ed6: mov r8, rsi
    r8 = v4902;

    // 0x142517ee6: mov r15, r13
    r15 = v2859;

    // 0x142517eec: imul rdx, rax
    rdx = v4868;

    // 0x142517f07: mov rdi, qword ptr [rbp - 0x68]
    rdi = v3379;

    // 0x142517f0b: mov rax, rdi
    rax = v4964;

    // 0x142517f11: mov rcx, rax
    rcx = v4968;

    // 0x142517f21: mov rsi, rax
    rsi = v4977;

    // 0x142517f26: mov rbx, rdi
    rbx = v4987;

    // 0x142517f33: mov rax, qword ptr [rbp - 0x70]
    rax = v3412;

    // 0x142517f40: mov rdi, r10
    rdi = v4750;

    // 0x142517f57: mov r10, qword ptr [rbp - 0x18]
    r10 = v2880;

    // 0x142517f5b: imul rdi, r10
    rdi = v5043;

    // 0x142517f78: imul r8, r10
    r8 = v5089;

    // 0x142517f83: imul rsi, r10
    rsi = v4985;

    // 0x142517f98: add rax, rcx
    rax = v4973;

    // 0x142517fa7: mov rdi, qword ptr [rbp - 0x48]
    rdi = v3345;

    // 0x142517fbc: add rdi, rdi
    rdi = v5169;

    // 0x142517fc9: lea rcx, [rax + r8]
    rcx = v5184;

    // 0x142517fcd: mov rbx, rcx
    rbx = v5186;

    // 0x142517fd0: sub rcx, rdi
    rcx = v5186;

    // 0x142517fd9: mov rdi, rax
    rdi = v5136;

    // 0x142518021: mov rax, rdi
    rax = v5305;

    // 0x142518041: imul rcx, r10
    rcx = v5343;

    // 0x142518059: mov r9, qword ptr [rbp - 0xe0]
    r9 = v2980;

    // 0x142518060: mov rsi, r9
    rsi = v5386;

    // 0x142518063: xor rsi, rax
    rsi = t1;

    // 0x142518066: imul rsi, rax
    rsi = t2;

    // 0x14251806a: mov rcx, rsi
    rcx = v5397;

    // 0x14251806d: shr rcx, 0x3c
    rcx = t3;

    // 0x142518071: mov rdx, rsi
    rdx = v5397;

    // 0x142518074: shr rdx, 0x20
    rdx = t4;

    // 0x142518078: shr rdx, cl
    rdx = t5;

    // 0x142518085: mov r8, r9
    r8 = v5386;

    // 0x142518088: xor r8, rdi
    r8 = t6;

    // 0x14251808b: imul r8, rdi
    r8 = t7;

    // 0x14251808f: mov rcx, r8
    rcx = v5437;

    // 0x142518092: shr rcx, 0x3c
    rcx = t8;

    // 0x142518096: mov rbx, r8
    rbx = v5437;

    // 0x142518099: shr rbx, 0x20
    rbx = t9;

    // 0x14251809d: shr rbx, cl
    rbx = t10;

    // 0x1425180a0: xor rdx, rsi
    rdx = t11;

    // 0x1425180a3: imul rdx, rax
    rdx = t12;

    // 0x1425180a7: xor rbx, r8
    rbx = t13;

    // 0x1425180aa: imul rbx, rdi
    rbx = t14;

    // 0x1425180ae: xor rbx, rdx
    rbx = t15;

    // 0x1425180bb: add rax, rbx
    rax = t16;

    // 0x1425180c8: mov rdi, r9
    rdi = v5386;

    // 0x1425180cb: xor rdi, rsi
    rdi = t17;

    // 0x1425180ce: imul rdi, rsi
    rdi = t18;

    // 0x1425180d2: mov rcx, rdi
    rcx = v5516;

    // 0x1425180d5: shr rcx, 0x3c
    rcx = t19;

    // 0x1425180d9: mov r8, rdi
    r8 = v5516;

    // 0x1425180dc: shr r8, 0x20
    r8 = t20;

    // 0x1425180e0: shr r8, cl
    r8 = t21;

    // 0x1425180e3: xor r8, rdi
    r8 = t22;

    // 0x1425180e6: imul r8, rsi
    r8 = t23;

    // 0x1425180ea: xor r8, rdx
    r8 = t24;

    // 0x1425180f7: xor rdi, r8
    rdi = t25;

    // 0x142518104: mov r8, r9
    r8 = v5386;

    // 0x142518107: xor r8, rsi
    r8 = t26;

    // 0x14251810a: imul r8, rsi
    r8 = t27;

    // 0x14251810e: mov rcx, r8
    rcx = v5583;

    // 0x142518111: shr rcx, 0x3c
    rcx = t28;

    // 0x142518115: mov rbx, r8
    rbx = v5583;

    // 0x142518118: shr rbx, 0x20
    rbx = t29;

    // 0x14251811c: shr rbx, cl
    rbx = t30;

    // 0x14251811f: xor rbx, r8
    rbx = t31;

    // 0x142518122: imul rbx, rsi
    rbx = t32;

    // 0x142518126: xor rbx, rdx
    rbx = t33;

    // 0x142518133: xor rcx, rbx
    rcx = t34;

    // 0x142518138: or rcx, rdi
    rcx = t35;

    // 0x14251813b: sete sil
    rsi = t36;

    // 0x142518149: mov r8, r9
    r8 = v5386;

    // 0x14251814c: xor r8, rdi
    r8 = t37;

    // 0x14251814f: imul r8, rdi
    r8 = t38;

    // 0x142518153: mov rcx, r8
    rcx = v5666;

    // 0x142518156: shr rcx, 0x3c
    rcx = t39;

    // 0x14251815a: mov rbx, r8
    rbx = v5666;

    // 0x14251815d: shr rbx, 0x20
    rbx = t40;

    // 0x142518161: shr rbx, cl
    rbx = t41;

    // 0x142518164: xor rbx, r8
    rbx = t42;

    // 0x142518167: imul rbx, rdi
    rbx = t43;

    // 0x14251816b: xor rbx, rdx
    rbx = t44;

    // 0x142518185: mov rdx, qword ptr [rbp - 0x40]
    rdx = v4011;

    // 0x14251819b: mov rdx, qword ptr [rbp - 0x88]
    rdx = v4071;

    // 0x1425181b7: mov rdx, qword ptr [rbp - 0x78]
    rdx = v4131;

    // 0x1425181cd: mov rdx, qword ptr [rbp - 0x58]
    rdx = v4191;

    // 0x1425181da: sete cl
    rcx = t45;

    // 0x1425181dd: and ecx, esi
    rcx = t46;

    // 0x1425181df: mov r13, rcx
    r13 = v5785;

    // 0x1425181f0: mov r8, r9
    r8 = v5778;

    // 0x1425181f3: xor r8, rdi
    r8 = v5805;

    // 0x1425181fa: mov rcx, r8
    rcx = v5816;

    // 0x142518201: mov rsi, r8
    rsi = v5816;

    // 0x142518215: mov r14, r9
    r14 = v5778;

    // 0x142518218: xor r14, rbx
    r14 = v5845;

    // 0x14251821f: mov rcx, r14
    rcx = v5856;

    // 0x142518226: mov rdx, r14
    rdx = v5856;

    // 0x142518241: mov rdi, r9
    rdi = v5778;

    // 0x14251824e: xor rdi, r10
    rdi = v5916;

    // 0x142518255: mov rcx, rdi
    rcx = v5925;

    // 0x14251825c: mov r8, rdi
    r8 = v5925;

    // 0x14251828a: imul rax, r13
    rax = t47;

    // 0x14251829e: sub rsi, rax
    rsi = t48;

    // 0x1425182a9: imul rsi, r8
    rsi = v6005;

    // 0x1425182c1: mov r8, r9
    r8 = v5778;

    // 0x1425182cb: xor r8, rdi
    r8 = v6050;

    // 0x1425182d2: mov rcx, r8
    rcx = v6072;

    // 0x1425182d9: mov r14, r8
    r14 = v6072;

    // 0x142518312: mov r10, rdi
    r10 = v6152;

    // 0x142518323: mov r8, r9
    r8 = v5778;

    // 0x142518326: xor r8, rdi
    r8 = v6172;

    // 0x14251832d: mov rcx, r8
    rcx = v6183;

    // 0x142518334: mov r14, r8
    r14 = v6183;

    // 0x14251834c: add rsi, rax
    rsi = t49;

    // 0x14251834f: mov rax, r14
    rax = v6223;

    // 0x142518352: sub rax, rsi
    rax = t50;

    // 0x14251835f: add r9, rax
    r9 = t51;

    // 0x142518366: add r9, rsi
    r9 = v6241;

    // 0x142518373: mov rdi, qword ptr [rbp - 0x60]
    rdi = v4394;

    // 0x14251837e: mov rcx, rdi
    rcx = v6292;

    // 0x142518385: mov rax, rdi
    rax = v6292;

    // 0x142518399: mov rcx, qword ptr [rbp - 0x10]
    rcx = v3213;

    // 0x14251839d: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v4726;

    // 0x1425183ad: mov rdx, r15
    rdx = v4921;

    // 0x1425183c3: sub r13, r9
    r13 = t52;

    // 0x1425183cd: imul r13, rcx
    r13 = v6383;

    // 0x1425183d1: sub rax, r9
    rax = t53;

    // 0x1425183d4: sub rax, r13
    rax = t54;

    // 0x1425183e1: mov r15, qword ptr [rbp - 0x30]
    r15 = v2963;

    // 0x1425183e5: mov r11, r15
    r11 = v6426;

    // 0x1425183e8: xor r11, rdi
    r11 = t55;

    // 0x1425183eb: imul r11, rdi
    r11 = t56;

    // 0x1425183ef: mov rcx, r11
    rcx = v6437;

    // 0x1425183f2: shr rcx, 0x3c
    rcx = t57;

    // 0x1425183f6: mov r8, r11
    r8 = v6437;

    // 0x1425183f9: shr r8, 0x20
    r8 = t58;

    // 0x1425183fd: shr r8, cl
    r8 = t59;

    // 0x14251840a: add r12, rax
    r12 = t60;

    // 0x14251840d: xor r8, r11
    r8 = t61;

    // 0x142518410: imul r8, rdi
    r8 = t62;

    // 0x14251841e: mov r11, r15
    r11 = v6426;

    // 0x142518421: xor r11, rax
    r11 = t63;

    // 0x142518424: imul r11, rax
    r11 = t64;

    // 0x142518428: mov rcx, r11
    rcx = v6498;

    // 0x14251842b: shr rcx, 0x3c
    rcx = t65;

    // 0x14251842f: mov rdi, r11
    rdi = v6498;

    // 0x142518432: shr rdi, 0x20
    rdi = t66;

    // 0x142518436: shr rdi, cl
    rdi = t67;

    // 0x142518439: xor rdi, r11
    rdi = t68;

    // 0x14251843c: imul rdi, rax
    rdi = t69;

    // 0x142518440: xor r8, rdi
    r8 = t70;

    // 0x14251844d: mov r11, r15
    r11 = v6426;

    // 0x142518450: xor r11, rax
    r11 = t71;

    // 0x142518453: imul r11, rax
    r11 = t72;

    // 0x142518457: mov rcx, r11
    rcx = v6556;

    // 0x14251845a: shr rcx, 0x3c
    rcx = t73;

    // 0x14251845e: mov rbx, r11
    rbx = v6556;

    // 0x142518461: shr rbx, 0x20
    rbx = t74;

    // 0x142518465: shr rbx, cl
    rbx = t75;

    // 0x142518472: xor rcx, r8
    rcx = t76;

    // 0x142518475: xor rbx, r11
    rbx = t77;

    // 0x142518478: imul rbx, rax
    rbx = t78;

    // 0x14251847c: xor rbx, rdi
    rbx = t79;

    // 0x142518489: xor rax, rbx
    rax = t80;

    // 0x14251848c: or rax, rcx
    rax = t81;

    // 0x142518499: mov r11, r15
    r11 = v6426;

    // 0x14251849c: mov r10, r15
    r10 = v6426;

    // 0x14251849f: xor r11, r8
    r11 = t82;

    // 0x1425184a2: imul r11, r8
    r11 = t83;

    // 0x1425184a6: mov rcx, r11
    rcx = v6641;

    // 0x1425184a9: shr rcx, 0x3c
    rcx = t84;

    // 0x1425184ad: mov rbx, r11
    rbx = v6641;

    // 0x1425184b0: shr rbx, 0x20
    rbx = t85;

    // 0x1425184b4: shr rbx, cl
    rbx = t86;

    // 0x1425184b7: xor rbx, r11
    rbx = t87;

    // 0x1425184ba: imul rbx, r8
    rbx = t88;

    // 0x1425184be: xor rbx, rdi
    rbx = t89;

    // 0x1425184cb: xor rcx, rbx
    rcx = t90;

    // 0x1425184d2: mov rsi, qword ptr [rbp - 0x18]
    rsi = v2880;

    // 0x1425184da: lea rdx, [r12 + r13]
    rdx = v6404;

    // 0x1425184de: add rdx, r9
    rdx = t91;

    // 0x1425184eb: sub r8, rdx
    r8 = t92;

    // 0x1425184f9: imul r8, r11
    r8 = v6724;

    // 0x142518500: or rcx, rax
    rcx = t93;

    // 0x14251850d: mov rcx, qword ptr [rbp - 0x38]
    rcx = v4251;

    // 0x142518523: mov rcx, qword ptr [rbp - 0x80]
    rcx = v4309;

    // 0x14251852f: sete r11b
    r11 = t94;

    // 0x142518533: mov r15, r11
    r15 = v6797;

    // 0x142518540: mov rbx, r10
    rbx = v6632;

    // 0x142518543: xor rbx, r11
    rbx = t95;

    // 0x142518546: imul rbx, r11
    rbx = t96;

    // 0x14251854a: mov rcx, rbx
    rcx = v6812;

    // 0x14251854d: shr rcx, 0x3c
    rcx = t97;

    // 0x142518551: mov r14, rbx
    r14 = v6812;

    // 0x142518554: shr r14, 0x20
    r14 = t98;

    // 0x142518558: shr r14, cl
    r14 = t99;

    // 0x14251855b: mov rax, qword ptr [rbp - 0x138]
    rax = v5024;

    // 0x142518562: mov rcx, qword ptr [rbp - 0x130]
    rcx = v5053;

    // 0x14251856d: and r15d, esi
    r15 = t100;

    // 0x142518570: xor r14, rbx
    r14 = t101;

    // 0x142518573: imul r14, r11
    r14 = t102;

    // 0x142518577: xor r14, rdi
    r14 = t103;

    // 0x14251857a: sub r14, r9
    r14 = t104;

    // 0x14251857d: sub r14, r13
    r14 = t105;

    // 0x142518580: sub r14, r12
    r14 = v6881;

    // 0x142518583: sub r14, r8
    r14 = t106;

    // 0x142518590: add rcx, r14
    rcx = t107;

    // 0x142518593: add rdx, qword ptr [rbp - 0x108]
    rdx = t108;

    // 0x14251859a: add rdx, r8
    rdx = t109;

    // 0x14251859d: imul rcx, r15
    rcx = t110;

    // 0x1425185a1: mov r9, r15
    r9 = v6848;

    // 0x1425185b2: add rdx, rax
    rdx = t111;

    // 0x1425185b5: add rdx, rcx
    rdx = t112;

    // 0x1425185bc: mov r8, qword ptr [rbp - 0x98]
    r8 = v2818;

    // 0x1425185c3: mov rcx, qword ptr [rbp - 0x158]
    rcx = v3470;

    // 0x1425185ca: sub r8, rcx
    r8 = v6977;

    // 0x1425185cd: mov rsi, qword ptr [rbp - 8]
    rsi = v6013;

    // 0x1425185d1: or rsi, qword ptr [rbp - 0x20]
    rsi = v6989;

    // 0x1425185dd: imul rsi, r8
    rsi = v6981;

    // 0x1425185e1: lea rdx, [rsi + rcx]
    rdx = v7016;

    // 0x1425185e5: mov r13, qword ptr [rbp - 0xa8]
    r13 = v4921;

    // 0x1425185f5: mov rdi, r10
    rdi = v6845;

    // 0x1425185fb: sub rdi, rdx
    rdi = t113;

    // 0x1425185fe: mov r12, qword ptr [rbp - 0xb0]
    r12 = v6343;

    // 0x142518609: mov rcx, qword ptr [rbp - 0x30]
    rcx = v2963;

    // 0x14251860d: sub rcx, rdx
    rcx = t114;

    // 0x142518610: add rdx, rdi
    rdx = v7020;

    // 0x142518613: sub rcx, rdi
    rcx = v7066;

    // 0x142518616: add rdi, rsi
    rdi = v7016;

    // 0x142518619: sub r8, rdi
    r8 = t115;

    // 0x14251861c: mov r15, qword ptr [rbp - 0x118]
    r15 = v6732;

    // 0x142518623: imul rcx, r15
    rcx = v7082;

    // 0x142518627: add rdx, rcx
    rdx = t116;

    // 0x14251862a: sub r8, rcx
    r8 = t117;

    // 0x14251862d: imul r8, r9
    r8 = t118;

    // 0x142518631: add r8, rdx
    r8 = t119;

    // 0x142518634: mov r11, qword ptr [rbp - 0xe0]
    r11 = v2980;

    // 0x14251863b: mov ecx, r11d
    rcx = t120;

    // 0x14251863e: and ecx, 0xf0e9a703
    rcx = t121;

    // 0x142518644: add rcx, rcx
    rcx = t122;

    // 0x14251864c: lea rdx, [r11 + rsi]
    rdx = t123;

    // 0x142518650: mov rdi, rdx
    rdi = v7163;

    // 0x142518653: sub rdx, rcx
    rdx = t124;

    // 0x142518660: and rdi, rax
    rdi = t125;

    // 0x142518663: mov r14, r11
    r14 = v7140;

    // 0x142518666: shr r14, 0x24
    r14 = t126;

    // 0x14251866a: mov r9, r11
    r9 = v7140;

    // 0x14251866d: shr r9, 0x23
    r9 = t127;

    // 0x142518671: and r9d, 0x455e296
    r9 = t128;

    // 0x142518678: and rdx, rax
    rdx = t129;

    // 0x142518680: seta bl
    rbx = t130;

    // 0x142518683: or ebx, r9d
    rbx = t131;

    // 0x142518689: mov rsi, qword ptr [rbp - 0x70]
    rsi = v5070;

    // 0x14251868d: mov rdi, qword ptr [rbp - 0x148]
    rdi = v5097;

    // 0x14251869f: adc r14d, 0
    r14 = t132;

    // 0x1425186a3: mov rsi, qword ptr [rbp - 0x150]
    rsi = v4935;

    // 0x1425186aa: mov rdi, qword ptr [rbp - 0x68]
    rdi = v5112;

    // 0x1425186ae: mov r9, qword ptr [rbp - 0x140]
    r9 = v5365;

    // 0x1425186b9: sub r14d, ebx
    r14 = t133;

    // 0x1425186bc: add r14d, 0x22af14b
    r14 = t134;

    // 0x1425186c3: shl r14, 0x24
    r14 = t135;

    // 0x1425186c7: or r14, rdx
    r14 = t136;

    // 0x1425186ca: mov rdx, r14
    rdx = v7318;

    // 0x1425186cd: mov rdi, qword ptr [rbp - 0x170]
    rdi = v2831;

    // 0x1425186d4: sub rdx, rdi
    rdx = t137;

    // 0x1425186db: mov rsi, qword ptr [rbp - 0x100]
    rsi = v3021;

    // 0x1425186e2: sub rsi, rdi
    rsi = t138;

    // 0x1425186e5: sub rsi, rdx
    rsi = v7343;

    // 0x1425186e8: mov rax, r15
    rax = v7106;

    // 0x1425186eb: imul rsi, r15
    rsi = v7351;

    // 0x1425186ef: add rsi, rdx
    rsi = v7361;

    // 0x1425186f2: add rdi, rsi
    rdi = t139;

    // 0x1425186f5: neg rsi
    rsi = t140;

    // 0x1425186f8: mov r15, qword ptr [rbp - 0x38]
    r15 = v6848;

    // 0x1425186fc: imul rsi, r15
    rsi = t141;

    // 0x142518700: add rsi, rdi
    rsi = t142;

    // 0x142518708: mov rdi, qword ptr [rbp - 0xa0]
    rdi = v2844;

    // 0x14251870f: mov rcx, qword ptr [rbp - 0x60]
    rcx = v6767;

    // 0x142518713: sub rdi, rcx
    rdi = v7407;

    // 0x142518716: mov bl, byte ptr [rbp - 0x50]
    rbx = t143;

    // 0x14251871b: mov r9, qword ptr [rbp - 0x120]
    r9 = v6128;

    // 0x142518726: mov r9, qword ptr [rbp - 0xe8]
    r9 = v2673;

    // 0x14251872d: mov r13, qword ptr [rbp - 0x18]
    r13 = v6958;

    // 0x14251873c: setne sil
    rsi = t144;

    // 0x142518740: or sil, bl
    rsi = t144;

    // 0x142518743: and sil, dl
    rsi = t145;

    // 0x142518746: mov rdx, r15
    rdx = v7389;

    // 0x142518749: or rdx, rax
    rdx = t146;

    // 0x142518750: mov r13, rax
    r13 = v7359;

    // 0x142518753: mov rbx, rdx
    rbx = v7492;

    // 0x142518756: mov r8, qword ptr [rbp - 0x10]
    r8 = v6391;

    // 0x14251875a: or rbx, r8
    rbx = t147;

    // 0x14251875d: or rbx, r12
    rbx = v7516;

    // 0x142518764: or rbx, rax
    rbx = v7523;

    // 0x142518767: mov rdx, rdi
    rdx = v7411;

    // 0x14251876a: imul rdx, rbx
    rdx = t148;

    // 0x142518775: add rdx, rcx
    rdx = v7541;

    // 0x14251877c: mov rdx, qword ptr [rbp - 0x30]
    rdx = v2963;

    // 0x142518780: sub rdx, r10
    rdx = v7575;

    // 0x142518783: imul rdx, rbx
    rdx = t149;

    // 0x142518787: add rdx, r10
    rdx = v7585;

    // 0x14251878e: mov rdx, r11
    rdx = v7140;

    // 0x142518791: mov rsi, qword ptr [rbp - 0x128]
    rsi = v5778;

    // 0x142518798: sub rdx, rsi
    rdx = v7608;

    // 0x14251879b: imul rdx, rbx
    rdx = t150;

    // 0x14251879f: add rdx, rsi
    rdx = v7620;

    // 0x1425187a9: mov rdx, r10
    rdx = v6845;

    // 0x1425187ce: mov rcx, qword ptr [rbp - 0x178]
    rcx = v3006;

    // 0x1425187d5: sub r10, rcx
    r10 = t151;

    // 0x1425187d8: add r10, rdx
    r10 = v7697;

    // 0x1425187df: mov rsi, r12
    rsi = v7058;

    // 0x1425187e2: mov rdx, qword ptr [rbp - 0x160]
    rdx = v3885;

    // 0x1425187e9: sub rdx, rcx
    rdx = t151;

    // 0x1425187ec: sub rdx, r10
    rdx = v7721;

    // 0x1425187ef: imul rdx, r13
    rdx = v7729;

    // 0x1425187f3: mov rbx, r13
    rbx = v7510;

    // 0x1425187f6: add rdx, r10
    rdx = v7737;

    // 0x1425187f9: add rcx, rdx
    rcx = t152;

    // 0x1425187fc: neg rdx
    rdx = t153;

    // 0x1425187ff: imul rdx, r15
    rdx = t154;

    // 0x142518803: add rdx, rcx
    rdx = t155;

    // 0x14251880d: mov rdx, rax
    rdx = v7530;

    // 0x142518810: or rdx, r8
    rdx = v7514;

    // 0x142518813: mov r11, r8
    r11 = v7514;

    // 0x142518816: mov rax, qword ptr [rbp - 0xc0]
    rax = v3060;

    // 0x14251881d: mov rcx, qword ptr [rbp - 0x40]
    rcx = v5761;

    // 0x142518821: sub rax, rcx
    rax = v7801;

    // 0x14251882b: mov r10, rdx
    r10 = v7792;

    // 0x14251882e: imul rdx, rax
    rdx = v7805;

    // 0x142518847: sub rax, rcx
    rax = v7843;

    // 0x14251884a: sub rax, rdx
    rax = t156;

    // 0x142518857: add rcx, rax
    rcx = t157;

    // 0x14251885a: mov r15, rcx
    r15 = v7868;

    // 0x14251885d: mov rax, qword ptr [rbp - 0xb8]
    rax = v3019;

    // 0x142518864: mov rdx, qword ptr [rbp - 0x168]
    rdx = v3862;

    // 0x14251887f: imul rdi, qword ptr [rbp - 0x28]
    rdi = t158;

    // 0x14251888e: add r12, rdi
    r12 = t159;

    // 0x142518891: mov r9, qword ptr [rbp - 8]
    r9 = v6991;

    // 0x142518895: imul r12, r9
    r12 = v7909;

    // 0x142518899: imul r9, rax
    r9 = v7882;

    // 0x1425188a0: mov rax, qword ptr [rbp - 0xc8]
    rax = v3047;

    // 0x1425188a7: mov rcx, qword ptr [rbp - 0x48]
    rcx = v5727;

    // 0x1425188ab: sub rax, rcx
    rax = v7935;

    // 0x1425188b5: imul r10, rax
    r10 = v7939;

    // 0x1425188b9: sub r14, rcx
    r14 = v7318;

    // 0x1425188bc: sub r14, r10
    r14 = t160;

    // 0x1425188bf: mov rax, rsi
    rax = v7717;

    // 0x1425188d8: mov rsi, qword ptr [rbp - 0x98]
    rsi = v7254;

    // 0x1425188df: sub r8, rsi
    r8 = v7999;

    // 0x1425188e2: mov rcx, r11
    rcx = v7799;

    // 0x1425188e5: imul r8, r11
    r8 = v8003;

    // 0x1425188e9: add r8, rsi
    r8 = v8013;

    // 0x1425188ec: mov r11, rsi
    r11 = v8001;

    // 0x1425188ef: sub r11, qword ptr [rbp - 0xf0]
    r11 = t161;

    // 0x1425188fa: sub rdi, r12
    rdi = t162;

    // 0x142518907: lea r13, [rdi + rsi]
    r13 = t163;

    // 0x14251890b: add r13, 0xbeb14
    r13 = t164;

    // 0x142518912: imul r13, rcx
    r13 = v8051;

    // 0x142518916: sub rdi, r13
    rdi = t165;

    // 0x142518923: add r15, rdi
    r15 = t166;

    // 0x14251892a: or rax, rcx
    rax = v8011;

    // 0x14251892d: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v3086;

    // 0x142518934: sub rcx, rdx
    rcx = v8092;

    // 0x142518937: imul rcx, rax
    rcx = v8094;

    // 0x14251893b: mov rsi, rdx
    rsi = v7927;

    // 0x14251893e: mov rdx, qword ptr [rbp - 0x90]
    rdx = v5305;

    // 0x142518945: sub rdx, rsi
    rdx = v8108;

    // 0x142518948: add rsi, rcx
    rsi = v8102;

    // 0x142518951: mov rax, qword ptr [rbp - 0xb8]
    rax = v7882;

    // 0x14251895b: mov r9, rbx
    r9 = v7741;

    // 0x14251895e: imul rdx, rbx
    rdx = v8126;

    // 0x142518968: mov rbx, qword ptr [rbp - 0x38]
    rbx = v6848;

    // 0x14251896c: imul rax, rbx
    rax = t167;

    // 0x142518970: add rax, rsi
    rax = t168;

    // 0x142518973: mov rsi, qword ptr [rbp - 0xe8]
    rsi = v2673;

    // 0x142518981: mov rax, qword ptr [rbp - 0x100]
    rax = v3021;

    // 0x142518988: mov rcx, qword ptr [rbp - 0x80]
    rcx = v6784;

    // 0x14251898c: sub rax, rcx
    rax = v8201;

    // 0x14251898f: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v7532;

    // 0x142518996: imul rax, rdx
    rax = t169;

    // 0x14251899a: add rax, rcx
    rax = v8215;

    // 0x1425189a4: mov rax, qword ptr [rbp - 0x180]
    rax = v3034;

    // 0x1425189ab: mov rcx, qword ptr [rbp - 0x88]
    rcx = v5744;

    // 0x1425189b2: sub rax, rcx
    rax = v8238;

    // 0x1425189b5: imul rax, rdx
    rax = t170;

    // 0x1425189b9: add rax, rcx
    rax = v8250;

    // 0x1425189c3: mov rcx, rsi
    rcx = v8188;

    // 0x1425189c6: mov rax, qword ptr [rbp - 0x48]
    rax = v5727;

    // 0x1425189ca: add rax, r10
    rax = v7958;

    // 0x1425189cd: mov rsi, qword ptr [rbp - 0xc8]
    rsi = v7939;

    // 0x1425189d7: add rax, r14
    rax = v8277;

    // 0x1425189da: sub rsi, r14
    rsi = v8287;

    // 0x1425189dd: mov r14, qword ptr [rbp - 0x50]
    r14 = v7492;

    // 0x1425189e5: add rsi, rax
    rsi = v8295;

    // 0x1425189ef: mov rax, qword ptr [rbp - 0x40]
    rax = v5761;

    // 0x1425189f3: mov rdx, qword ptr [rbp - 0x30]
    rdx = v7826;

    // 0x1425189f7: add rax, rdx
    rax = v8338;

    // 0x1425189fa: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v7805;

    // 0x142518a01: sub rsi, rdx
    rsi = t171;

    // 0x142518a04: mov rdx, qword ptr [rbp - 8]
    rdx = v7984;

    // 0x142518a08: add rax, rdx
    rax = v8340;

    // 0x142518a0b: sub rsi, rdx
    rsi = v8350;

    // 0x142518a0e: imul rsi, r14
    rsi = t172;

    // 0x142518a12: add rsi, rax
    rsi = t173;

    // 0x142518a26: mov r14, qword ptr [rbp - 0xa8]
    r14 = v4921;

    // 0x142518a30: mov r10, qword ptr [rbp - 0xf0]
    r10 = v3073;

    // 0x142518a37: sub rax, r10
    rax = t174;

    // 0x142518a3a: sub rax, r11
    rax = v8412;

    // 0x142518a47: add rsi, rax
    rsi = t175;

    // 0x142518a4a: imul rsi, r9
    rsi = v8430;

    // 0x142518a4e: add rsi, r11
    rsi = v8438;

    // 0x142518a51: add r10, rsi
    r10 = t176;

    // 0x142518a54: neg rsi
    rsi = t177;

    // 0x142518a57: imul rsi, rbx
    rsi = t178;

    // 0x142518a5b: add rsi, r10
    rsi = t179;

    // 0x142518a6c: mov r8, rcx
    r8 = v8273;

    // 0x142518a7c: mov rdx, qword ptr [rbp - 0x108]
    rdx = v2805;

    // 0x142518a83: mov rcx, rdx
    rcx = v8511;

    // 0x142518a96: imul rsi, qword ptr [rbp - 0x10]
    rsi = v8525;

    // 0x142518ac5: mov rsi, rdx
    rsi = v8511;

    // 0x142518ac8: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v2993;

    // 0x142518adf: add rcx, rax
    rcx = v8594;

    // 0x142518af3: imul rcx, qword ptr [rbp - 0x28]
    rcx = t180;

    // 0x142518af8: sub rdi, r15
    rdi = v8063;

    // 0x142518b05: add rax, rdi
    rax = t181;

    // 0x142518b08: imul rax, r9
    rax = v8637;

    // 0x142518b0c: sub rdi, rax
    rdi = t182;

    // 0x142518b19: add rsi, rdi
    rsi = t183;

    // 0x142518b1c: imul rsi, rbx
    rsi = t184;

    // 0x142518b20: add rcx, rdx
    rcx = t185;

    // 0x142518b23: add rcx, r12
    rcx = t186;

    // 0x142518b26: add rcx, r13
    rcx = t187;

    // 0x142518b29: add rcx, r15
    rcx = v8687;

    // 0x142518b2c: add rcx, rax
    rcx = t188;

    // 0x142518b2f: add rcx, rsi
    rcx = t189;

    // 0x142518b32: add rcx, qword ptr [rbp - 0x18]
    rcx = t190;

    // 0x142518b40: add rax, rcx
    rax = t191;

    // 0x142518b43: mov r12, r8
    r12 = v8500;

    // 0x142518b4d: pop rbp
    rbp = v2057;

    // 0x1403f8947: mov rsp, r12
    rsp = v8737;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7132;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7395;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v7556;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v7589;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v7624;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v7771;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v8180;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v8219;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v8254;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v8317;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v8380;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v8470;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1403f8957: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t192;
    *(uint8_t*)0x7fff001fee4e = t193;
    *(uint8_t*)0x7fff001fee4d = t194;
    *(uint8_t*)0x7fff001fee4c = t195;
    *(uint8_t*)0x7fff001fee4b = t196;
    *(uint8_t*)0x7fff001fee4a = t197;
    *(uint8_t*)0x7fff001fee49 = t198;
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
    *(uint8_t*)0x7fff001fee77 = t199;
    *(uint8_t*)0x7fff001fee76 = t200;
    *(uint8_t*)0x7fff001fee75 = t201;
    *(uint8_t*)0x7fff001fee74 = t202;
    *(uint8_t*)0x7fff001fee73 = t203;
    *(uint8_t*)0x7fff001fee72 = t204;
    *(uint8_t*)0x7fff001fee71 = t205;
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
    *(uint8_t*)0x7fff001fee97 = t206;
    *(uint8_t*)0x7fff001fee96 = t207;
    *(uint8_t*)0x7fff001fee95 = t208;
    *(uint8_t*)0x7fff001fee94 = t209;
    *(uint8_t*)0x7fff001fee93 = t210;
    *(uint8_t*)0x7fff001fee92 = t211;
    *(uint8_t*)0x7fff001fee91 = t212;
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
    *(uint8_t*)0x7fff001feecf = t213;
    *(uint8_t*)0x7fff001feece = t214;
    *(uint8_t*)0x7fff001feecd = t215;
    *(uint8_t*)0x7fff001feecc = t216;
    *(uint8_t*)0x7fff001feecb = t217;
    *(uint8_t*)0x7fff001feeca = t218;
    *(uint8_t*)0x7fff001feec9 = t219;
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
    *(uint8_t*)0x7fff001fee27 = t220;
    *(uint8_t*)0x7fff001fee26 = t221;
    *(uint8_t*)0x7fff001fee25 = t222;
    *(uint8_t*)0x7fff001fee24 = t223;
    *(uint8_t*)0x7fff001fee23 = t224;
    *(uint8_t*)0x7fff001fee22 = t225;
    *(uint8_t*)0x7fff001fee21 = t226;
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
    *(uint8_t*)0x7fff001fef2f = t227;
    *(uint8_t*)0x7fff001fef2e = t228;
    *(uint8_t*)0x7fff001fef2d = t229;
    *(uint8_t*)0x7fff001fef2c = t230;
    *(uint8_t*)0x7fff001fef2b = t231;
    *(uint8_t*)0x7fff001fef2a = t232;
    *(uint8_t*)0x7fff001fef29 = t233;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t234;
    *(uint8_t*)0x7fff001fef3e = t235;
    *(uint8_t*)0x7fff001fef3d = t236;
    *(uint8_t*)0x7fff001fef3c = t237;
    *(uint8_t*)0x7fff001fef3b = t238;
    *(uint8_t*)0x7fff001fef3a = t239;
    *(uint8_t*)0x7fff001fef39 = t240;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t241;
    *(uint8_t*)0x7fff001fef46 = t242;
    *(uint8_t*)0x7fff001fef45 = t243;
    *(uint8_t*)0x7fff001fef44 = t244;
    *(uint8_t*)0x7fff001fef43 = t245;
    *(uint8_t*)0x7fff001fef42 = t246;
    *(uint8_t*)0x7fff001fef41 = t247;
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
    *(uint8_t*)0x7fff001fef67 = t248;
    *(uint8_t*)0x7fff001fef66 = t249;
    *(uint8_t*)0x7fff001fef65 = t250;
    *(uint8_t*)0x7fff001fef64 = t251;
    *(uint8_t*)0x7fff001fef63 = t252;
    *(uint8_t*)0x7fff001fef62 = t253;
    *(uint8_t*)0x7fff001fef61 = t254;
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
    *(uint8_t*)0x7fff001fef97 = t255;
    *(uint8_t*)0x7fff001fef96 = t256;
    *(uint8_t*)0x7fff001fef95 = t257;
    *(uint8_t*)0x7fff001fef94 = t258;
    *(uint8_t*)0x7fff001fef93 = t259;
    *(uint8_t*)0x7fff001fef92 = t260;
    *(uint8_t*)0x7fff001fef91 = t261;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t262;
    *(uint8_t*)0x7fff001fef9e = t263;
    *(uint8_t*)0x7fff001fef9d = t264;
    *(uint8_t*)0x7fff001fef9c = t265;
    *(uint8_t*)0x7fff001fef9b = t266;
    *(uint8_t*)0x7fff001fef9a = t267;
    *(uint8_t*)0x7fff001fef99 = t268;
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
    *(uint8_t*)0x7fff001fefb7 = t269;
    *(uint8_t*)0x7fff001fefb6 = t270;
    *(uint8_t*)0x7fff001fefb5 = t271;
    *(uint8_t*)0x7fff001fefb4 = t272;
    *(uint8_t*)0x7fff001fefb3 = t273;
    *(uint8_t*)0x7fff001fefb2 = t274;
    *(uint8_t*)0x7fff001fefb1 = t275;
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
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x0;
    *(uint8_t*)0x7fff001fefbb = 0x0;
    *(uint8_t*)0x7fff001fefba = 0x0;
    *(uint8_t*)0x7fff001fefb9 = 0x0;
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

    // 0x14041b063: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14004775d: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14004776b: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x140047780: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x1425177db: push rbp
    *(uint8_t*)0x7fff001fee37 = t248;
    *(uint8_t*)0x7fff001fee36 = t249;
    *(uint8_t*)0x7fff001fee35 = t250;
    *(uint8_t*)0x7fff001fee34 = t251;
    *(uint8_t*)0x7fff001fee33 = t252;
    *(uint8_t*)0x7fff001fee32 = t253;
    *(uint8_t*)0x7fff001fee31 = t254;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1425177ea: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = 0x36;
    *(uint8_t*)0x7fff001fed2e = 0x42;
    *(uint8_t*)0x7fff001fed2d = 0x3b;
    *(uint8_t*)0x7fff001fed2c = 0x8d;
    *(uint8_t*)0x7fff001fed2b = 0x28;
    *(uint8_t*)0x7fff001fed2a = 0x6;
    *(uint8_t*)0x7fff001fed29 = 0x75;
    *(uint64_t*)0x7fff001fed28 = v2805;

    // 0x1425177f6: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = t276;
    *(uint8_t*)0x7fff001fed9e = t277;
    *(uint8_t*)0x7fff001fed9d = t278;
    *(uint8_t*)0x7fff001fed9c = t279;
    *(uint8_t*)0x7fff001fed9b = t280;
    *(uint8_t*)0x7fff001fed9a = t281;
    *(uint8_t*)0x7fff001fed99 = t282;
    *(uint64_t*)0x7fff001fed98 = v2818;

    // 0x142517802: mov qword ptr [rbp - 0x170], rax
    *(uint8_t*)0x7fff001fecc7 = t283;
    *(uint8_t*)0x7fff001fecc6 = t284;
    *(uint8_t*)0x7fff001fecc5 = t285;
    *(uint8_t*)0x7fff001fecc4 = t286;
    *(uint8_t*)0x7fff001fecc3 = t287;
    *(uint8_t*)0x7fff001fecc2 = t288;
    *(uint8_t*)0x7fff001fecc1 = t289;
    *(uint64_t*)0x7fff001fecc0 = v2831;

    // 0x14251780e: mov qword ptr [rbp - 0xa0], rax
    *(uint64_t*)0x7fff001fed90 = v2844;

    // 0x142517831: cmp r13, rax
    *(bytes<0>*)<sym> = 0x5d18c24a0036d9e;

    // 0x14251784a: mov qword ptr [rbp - 8], rcx
    *(uint64_t*)0x7fff001fee28 = v2888;

    // 0x142517890: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t290;
    *(uint8_t*)0x7fff001fee06 = t291;
    *(uint8_t*)0x7fff001fee05 = t292;
    *(uint8_t*)0x7fff001fee04 = t293;
    *(uint8_t*)0x7fff001fee03 = t294;
    *(uint8_t*)0x7fff001fee02 = t295;
    *(uint8_t*)0x7fff001fee01 = t296;
    *(uint64_t*)0x7fff001fee00 = v2963;

    // 0x1425178a0: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = t297;
    *(uint8_t*)0x7fff001fed56 = t298;
    *(uint8_t*)0x7fff001fed55 = t299;
    *(uint8_t*)0x7fff001fed54 = t300;
    *(uint8_t*)0x7fff001fed53 = t301;
    *(uint8_t*)0x7fff001fed52 = t302;
    *(uint8_t*)0x7fff001fed51 = t303;
    *(uint64_t*)0x7fff001fed50 = v2980;

    // 0x1425178af: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x1;
    *(uint8_t*)0x7fff001fed63 = 0x40;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x3d;
    *(uint64_t*)0x7fff001fed60 = v2993;

    // 0x1425178be: mov qword ptr [rbp - 0x178], rax
    *(uint8_t*)0x7fff001fecbf = t304;
    *(uint8_t*)0x7fff001fecbe = t305;
    *(uint8_t*)0x7fff001fecbd = t306;
    *(uint8_t*)0x7fff001fecbc = t307;
    *(uint8_t*)0x7fff001fecbb = t308;
    *(uint8_t*)0x7fff001fecba = t309;
    *(uint8_t*)0x7fff001fecb9 = t310;
    *(uint64_t*)0x7fff001fecb8 = v3006;

    // 0x1425178d5: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = t311;
    *(uint8_t*)0x7fff001fed36 = t312;
    *(uint8_t*)0x7fff001fed35 = t313;
    *(uint8_t*)0x7fff001fed34 = t314;
    *(uint8_t*)0x7fff001fed33 = t315;
    *(uint8_t*)0x7fff001fed32 = t316;
    *(uint8_t*)0x7fff001fed31 = t317;
    *(uint64_t*)0x7fff001fed30 = v3021;

    // 0x1425178e4: mov qword ptr [rbp - 0x180], rax
    *(uint8_t*)0x7fff001fecb7 = t318;
    *(uint8_t*)0x7fff001fecb6 = t319;
    *(uint8_t*)0x7fff001fecb5 = t320;
    *(uint8_t*)0x7fff001fecb4 = t321;
    *(uint8_t*)0x7fff001fecb3 = t322;
    *(uint8_t*)0x7fff001fecb2 = t323;
    *(uint8_t*)0x7fff001fecb1 = t324;
    *(uint64_t*)0x7fff001fecb0 = v3034;

    // 0x1425178f3: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = t325;
    *(uint8_t*)0x7fff001fed6e = t326;
    *(uint8_t*)0x7fff001fed6d = t327;
    *(uint8_t*)0x7fff001fed6c = t328;
    *(uint8_t*)0x7fff001fed6b = t329;
    *(uint8_t*)0x7fff001fed6a = t330;
    *(uint8_t*)0x7fff001fed69 = t331;
    *(uint64_t*)0x7fff001fed68 = v3047;

    // 0x142517902: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = t332;
    *(uint8_t*)0x7fff001fed76 = t333;
    *(uint8_t*)0x7fff001fed75 = t334;
    *(uint8_t*)0x7fff001fed74 = t335;
    *(uint8_t*)0x7fff001fed73 = t336;
    *(uint8_t*)0x7fff001fed72 = t337;
    *(uint8_t*)0x7fff001fed71 = t338;
    *(uint64_t*)0x7fff001fed70 = v3060;

    // 0x142517911: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = t339;
    *(uint8_t*)0x7fff001fed46 = t340;
    *(uint8_t*)0x7fff001fed45 = t341;
    *(uint8_t*)0x7fff001fed44 = t342;
    *(uint8_t*)0x7fff001fed43 = t343;
    *(uint8_t*)0x7fff001fed42 = t344;
    *(uint8_t*)0x7fff001fed41 = t345;
    *(uint64_t*)0x7fff001fed40 = v3073;

    // 0x142517920: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = 0xc6;
    *(uint8_t*)0x7fff001fed3e = 0x18;
    *(uint8_t*)0x7fff001fed3d = 0x82;
    *(uint8_t*)0x7fff001fed3c = 0xd9;
    *(uint8_t*)0x7fff001fed3b = 0xe2;
    *(uint8_t*)0x7fff001fed3a = 0x1b;
    *(uint8_t*)0x7fff001fed39 = 0xc0;
    *(uint64_t*)0x7fff001fed38 = v3086;

    // 0x142517927: mov qword ptr [rcx + r8], rdx
    *(uint8_t*)0x7fff001ff027 = 0x0;
    *(uint8_t*)0x7fff001ff026 = 0x0;
    *(uint8_t*)0x7fff001ff025 = 0x7f;
    *(uint8_t*)0x7fff001ff024 = 0xff;
    *(uint8_t*)0x7fff001ff023 = 0x0;
    *(uint8_t*)0x7fff001ff022 = 0x1f;
    *(uint8_t*)0x7fff001ff021 = 0xf0;
    *(uint64_t*)0x7fff001ff020 = v2955;

    // 0x142517945: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x6313f3edf7304cdb;

    // 0x142517959: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x6313f3edf7304cdc;

    // 0x142517960: mov qword ptr [rbp - 0x20], r8
    *(uint64_t*)0x7fff001fee10 = v3152;

    // 0x142517991: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x31abc7d2319a67ec;

    // 0x142517998: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v3213;

    // 0x1425179a2: mov qword ptr [rbp - 0x28], r11
    *(uint64_t*)0x7fff001fee08 = v2953;

    // 0x1425179ea: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v2880;

    // 0x1425179f1: mov qword ptr [rbp - 0x48], r10
    *(uint64_t*)0x7fff001fede8 = v3345;

    // 0x1425179f8: mov qword ptr [rbp - 0xb8], r9
    *(uint64_t*)0x7fff001fed78 = v3019;

    // 0x142517a13: mov qword ptr [rbp - 0x68], rax
    *(uint64_t*)0x7fff001fedc8 = v3379;

    // 0x142517a30: mov qword ptr [rbp - 0x70], rax
    *(uint64_t*)0x7fff001fedc0 = v3412;

    // 0x142517a4c: mov qword ptr [rbp - 0x90], r9
    *(uint64_t*)0x7fff001feda0 = v3449;

    // 0x142517a9b: mov qword ptr [rbp - 0x158], rax
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v3470;

    // 0x142517ab0: cmp edi, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x142517ab7: cmp r15d, r10d
    *(bytes<0>*)<sym> = 0x3111a5d;

    // 0x142517afc: test r11d, 0x3ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x142517b0d: cmp r15d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142517b1a: cmp ecx, ebx
    *(bytes<0>*)<sym> = 0x1ad61e7;

    // 0x142517b79: mov qword ptr [rbp - 0x160], r9
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v3885;

    // 0x142517b88: mov qword ptr [rbp - 0x168], rdx
    *(uint8_t*)0x7fff001feccf = 0x71;
    *(uint8_t*)0x7fff001fecce = 0xc6;
    *(uint8_t*)0x7fff001feccd = 0xb5;
    *(uint8_t*)0x7fff001feccc = 0x87;
    *(uint8_t*)0x7fff001feccb = 0x9f;
    *(uint8_t*)0x7fff001fecca = 0x11;
    *(uint8_t*)0x7fff001fecc9 = 0x1a;
    *(uint64_t*)0x7fff001fecc8 = v3862;

    // 0x142517bd6: mov qword ptr [rbp - 0x40], rdx
    *(uint64_t*)0x7fff001fedf0 = v4011;

    // 0x142517c04: mov qword ptr [rbp - 0x88], r10
    *(uint64_t*)0x7fff001feda8 = v4071;

    // 0x142517c35: mov qword ptr [rbp - 0x78], rsi
    *(uint64_t*)0x7fff001fedb8 = v4131;

    // 0x142517c63: mov qword ptr [rbp - 0x58], rsi
    *(uint64_t*)0x7fff001fedd8 = v4191;

    // 0x142517c91: mov qword ptr [rbp - 0x38], r10
    *(uint64_t*)0x7fff001fedf8 = v4251;

    // 0x142517cbc: mov qword ptr [rbp - 0x80], rdx
    *(uint64_t*)0x7fff001fedb0 = v4309;

    // 0x142517d42: mov qword ptr [rbp - 0xe8], r12
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x7f;
    *(uint8_t*)0x7fff001fed4c = 0xff;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x1f;
    *(uint8_t*)0x7fff001fed49 = 0xee;
    *(uint64_t*)0x7fff001fed48 = v2673;

    // 0x142517d8c: mov qword ptr [rbp - 0x60], rbx
    *(uint64_t*)0x7fff001fedd0 = v4394;

    // 0x142517e1d: cmp r12, rcx
    *(bytes<0>*)<sym> = 0xe85215425d475352;

    // 0x142517eb4: mov qword ptr [rbp - 0xb0], rbx
    *(uint64_t*)0x7fff001fed80 = v4726;

    // 0x142517ef3: mov qword ptr [rbp - 0x150], rdi
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x7f;
    *(uint8_t*)0x7fff001fece4 = 0xff;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x1f;
    *(uint8_t*)0x7fff001fece1 = 0xed;
    *(uint64_t*)0x7fff001fece0 = v4935;

    // 0x142517f4d: mov qword ptr [rbp - 0x138], r10
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x7f;
    *(uint8_t*)0x7fff001fecfc = 0xff;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x1f;
    *(uint8_t*)0x7fff001fecf9 = 0xed;
    *(uint64_t*)0x7fff001fecf8 = v5024;

    // 0x142517f5f: mov qword ptr [rbp - 0x130], rdi
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v5053;

    // 0x142517f71: mov qword ptr [rbp - 0x70], rdi
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x7f;
    *(uint8_t*)0x7fff001fedc4 = 0xff;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x1f;
    *(uint8_t*)0x7fff001fedc1 = 0xed;
    *(uint64_t*)0x7fff001fedc0 = v5070;

    // 0x142517f7c: mov qword ptr [rbp - 0x148], r8
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v5097;

    // 0x142517f87: mov qword ptr [rbp - 0x68], rsi
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x2;
    *(uint64_t*)0x7fff001fedc8 = v5112;

    // 0x142517fab: mov qword ptr [rcx + rdi], r9
    *(uint8_t*)0x7fff001ff02f = 0x0;
    *(uint8_t*)0x7fff001ff02e = 0x0;
    *(uint8_t*)0x7fff001ff02d = 0x0;
    *(uint8_t*)0x7fff001ff02c = 0x0;
    *(uint8_t*)0x7fff001ff02b = 0x0;
    *(uint8_t*)0x7fff001ff02a = 0x0;
    *(uint8_t*)0x7fff001ff029 = 0x0;
    *(uint64_t*)0x7fff001ff028 = v3949;

    // 0x142517ff8: cmp rbx, r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x142518001: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142518013: mov qword ptr [rbp - 0x90], rdi
    *(uint8_t*)0x7fff001feda7 = 0x92;
    *(uint8_t*)0x7fff001feda6 = 0x3a;
    *(uint8_t*)0x7fff001feda5 = 0xce;
    *(uint8_t*)0x7fff001feda4 = 0x79;
    *(uint8_t*)0x7fff001feda3 = 0x2e;
    *(uint8_t*)0x7fff001feda2 = 0xcd;
    *(uint8_t*)0x7fff001feda1 = 0xb7;
    *(uint64_t*)0x7fff001feda0 = v5305;

    // 0x142518048: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001fecf7 = 0x92;
    *(uint8_t*)0x7fff001fecf6 = 0x3a;
    *(uint8_t*)0x7fff001fecf5 = 0xce;
    *(uint8_t*)0x7fff001fecf4 = 0x79;
    *(uint8_t*)0x7fff001fecf3 = 0x2e;
    *(uint8_t*)0x7fff001fecf2 = 0xcd;
    *(uint8_t*)0x7fff001fecf1 = 0xb7;
    *(uint64_t*)0x7fff001fecf0 = v5365;

    // 0x142518178: cmp rbx, rcx
    *(bytes<0>*)<sym> = t346;

    // 0x14251818d: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v5727;

    // 0x1425181a6: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v5744;

    // 0x1425181bf: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v5761;

    // 0x1425181dd: and ecx, esi
    *(bytes<0>*)<sym> = t347;

    // 0x1425181e2: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t348;
    *(uint8_t*)0x7fff001fee0e = t349;
    *(uint8_t*)0x7fff001fee0d = t350;
    *(uint8_t*)0x7fff001fee0c = t351;
    *(uint8_t*)0x7fff001fee0b = t352;
    *(uint8_t*)0x7fff001fee0a = t353;
    *(uint8_t*)0x7fff001fee09 = t354;
    *(uint64_t*)0x7fff001fee08 = v5785;

    // 0x1425182a5: mov qword ptr [rbp - 8], r8
    *(uint64_t*)0x7fff001fee28 = v6013;

    // 0x1425182b0: mov qword ptr [rbp - 0x58], rdi
    *(uint8_t*)0x7fff001feddf = 0xf7;
    *(uint8_t*)0x7fff001fedde = 0x3d;
    *(uint8_t*)0x7fff001feddd = 0xef;
    *(uint8_t*)0x7fff001feddc = 0x9f;
    *(uint8_t*)0x7fff001feddb = 0xfd;
    *(uint8_t*)0x7fff001fedda = 0xff;
    *(uint8_t*)0x7fff001fedd9 = 0xfb;
    *(uint64_t*)0x7fff001fedd8 = v6030;

    // 0x1425182c4: mov qword ptr [rbp - 0x128], r9
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v5778;

    // 0x1425182fd: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = 0x6a;
    *(uint8_t*)0x7fff001fed16 = 0xe2;
    *(uint8_t*)0x7fff001fed15 = 0x8c;
    *(uint8_t*)0x7fff001fed14 = 0x3;
    *(uint8_t*)0x7fff001fed13 = 0x20;
    *(uint8_t*)0x7fff001fed12 = 0x55;
    *(uint8_t*)0x7fff001fed11 = 0x63;
    *(uint64_t*)0x7fff001fed10 = v6128;

    // 0x142518315: mov qword ptr [rbp - 0x20], rdi
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v6152;

    // 0x142518348: mov qword ptr [rbp - 0x78], r14
    *(uint8_t*)0x7fff001fedbf = 0x4;
    *(uint8_t*)0x7fff001fedbe = 0x6c;
    *(uint8_t*)0x7fff001fedbd = 0x2d;
    *(uint8_t*)0x7fff001fedbc = 0x25;
    *(uint8_t*)0x7fff001fedbb = 0xc7;
    *(uint8_t*)0x7fff001fedba = 0xab;
    *(uint8_t*)0x7fff001fedb9 = 0x8c;
    *(uint64_t*)0x7fff001fedb8 = v6223;

    // 0x1425183a6: mov qword ptr [rbp - 0xb0], rsi
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v6343;

    // 0x1425183b0: mov qword ptr [rbp - 0xa8], r15
    *(uint8_t*)0x7fff001fed8f = 0x9d;
    *(uint8_t*)0x7fff001fed8e = 0xf0;
    *(uint8_t*)0x7fff001fed8d = 0xa8;
    *(uint8_t*)0x7fff001fed8c = 0xb9;
    *(uint8_t*)0x7fff001fed8b = 0x1d;
    *(uint8_t*)0x7fff001fed8a = 0x57;
    *(uint8_t*)0x7fff001fed89 = 0x41;
    *(uint64_t*)0x7fff001fed88 = v4921;

    // 0x1425183c9: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6391;

    // 0x1425184f2: mov qword ptr [rbp - 0x118], r11
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v6732;

    // 0x142518515: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v6767;

    // 0x14251852b: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v6784;

    // 0x14251856d: and r15d, esi
    *(bytes<0>*)<sym> = t355;

    // 0x1425185a4: mov qword ptr [rbp - 0x38], r15
    *(uint8_t*)0x7fff001fedff = t356;
    *(uint8_t*)0x7fff001fedfe = t357;
    *(uint8_t*)0x7fff001fedfd = t358;
    *(uint8_t*)0x7fff001fedfc = t359;
    *(uint8_t*)0x7fff001fedfb = t360;
    *(uint8_t*)0x7fff001fedfa = t361;
    *(uint8_t*)0x7fff001fedf9 = t362;
    *(uint64_t*)0x7fff001fedf8 = v6848;

    // 0x1425185b8: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = t363;
    *(uint8_t*)0x7fff001fee1e = t364;
    *(uint8_t*)0x7fff001fee1d = t365;
    *(uint8_t*)0x7fff001fee1c = t366;
    *(uint8_t*)0x7fff001fee1b = t367;
    *(uint8_t*)0x7fff001fee1a = t368;
    *(uint8_t*)0x7fff001fee19 = t369;
    *(uint64_t*)0x7fff001fee18 = v6958;

    // 0x1425185d5: mov qword ptr [rbp - 8], rsi
    *(uint64_t*)0x7fff001fee28 = v6991;

    // 0x14251863b: mov ecx, r11d
    *(bytes<0>*)<sym> = t370;

    // 0x14251863e: and ecx, 0xf0e9a703
    *(bytes<0>*)<sym> = t371;

    // 0x142518671: and r9d, 0x455e296
    *(bytes<0>*)<sym> = t372;

    // 0x14251867d: cmp rdx, rdi
    *(bytes<0>*)<sym> = t373;

    // 0x142518683: or ebx, r9d
    *(bytes<0>*)<sym> = t374;

    // 0x142518686: cmp rdi, rsi
    *(bytes<0>*)<sym> = t375;

    // 0x142518698: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v7254;

    // 0x14251869f: adc r14d, 0
    *(bytes<0>*)<sym> = t376;

    // 0x1425186b5: mov qword ptr [rdi + rsi], r9
    *(uint8_t*)0x7fff001ff00f = 0x92;
    *(uint8_t*)0x7fff001ff00e = 0x3a;
    *(uint8_t*)0x7fff001ff00d = 0xce;
    *(uint8_t*)0x7fff001ff00c = 0x79;
    *(uint8_t*)0x7fff001ff00b = 0x2e;
    *(uint8_t*)0x7fff001ff00a = 0xcd;
    *(uint8_t*)0x7fff001ff009 = 0xb7;
    *(uint64_t*)0x7fff001ff008 = v7280;

    // 0x1425186b9: sub r14d, ebx
    *(bytes<0>*)<sym> = t377;

    // 0x1425186bc: add r14d, 0x22af14b
    *(bytes<0>*)<sym> = t378;

    // 0x142518731: mov qword ptr [r9], r13
    *(uint8_t*)0x7fff001fee47 = t379;
    *(uint8_t*)0x7fff001fee46 = t380;
    *(uint8_t*)0x7fff001fee45 = t381;
    *(uint8_t*)0x7fff001fee44 = t382;
    *(uint8_t*)0x7fff001fee43 = t383;
    *(uint8_t*)0x7fff001fee42 = t384;
    *(uint8_t*)0x7fff001fee41 = t385;
    *(uint64_t*)0x7fff001fee40 = v7439;

    // 0x142518734: mov qword ptr [r9 + 8], r8
    *(uint8_t*)0x7fff001fee4f = t386;
    *(uint8_t*)0x7fff001fee4e = t387;
    *(uint8_t*)0x7fff001fee4d = t388;
    *(uint8_t*)0x7fff001fee4c = t389;
    *(uint8_t*)0x7fff001fee4b = t390;
    *(uint8_t*)0x7fff001fee4a = t391;
    *(uint8_t*)0x7fff001fee49 = t392;
    *(uint64_t*)0x7fff001fee48 = v7132;

    // 0x142518738: mov qword ptr [r9 + 0x30], rsi
    *(uint8_t*)0x7fff001fee77 = t393;
    *(uint8_t*)0x7fff001fee76 = t394;
    *(uint8_t*)0x7fff001fee75 = t395;
    *(uint8_t*)0x7fff001fee74 = t396;
    *(uint8_t*)0x7fff001fee73 = t397;
    *(uint8_t*)0x7fff001fee72 = t398;
    *(uint8_t*)0x7fff001fee71 = t399;
    *(uint64_t*)0x7fff001fee70 = v7395;

    // 0x14251874c: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = t400;
    *(uint8_t*)0x7fff001fede6 = t401;
    *(uint8_t*)0x7fff001fede5 = t402;
    *(uint8_t*)0x7fff001fede4 = t403;
    *(uint8_t*)0x7fff001fede3 = t404;
    *(uint8_t*)0x7fff001fede2 = t405;
    *(uint8_t*)0x7fff001fede1 = t406;
    *(uint64_t*)0x7fff001fede0 = v7492;

    // 0x14251876e: mov qword ptr [rbp - 0xa0], rbx
    *(uint8_t*)0x7fff001fed97 = t407;
    *(uint8_t*)0x7fff001fed96 = t408;
    *(uint8_t*)0x7fff001fed95 = t409;
    *(uint8_t*)0x7fff001fed94 = t410;
    *(uint8_t*)0x7fff001fed93 = t411;
    *(uint8_t*)0x7fff001fed92 = t412;
    *(uint8_t*)0x7fff001fed91 = t413;
    *(uint64_t*)0x7fff001fed90 = v7532;

    // 0x142518778: mov qword ptr [r9 + 0x48], rdx
    *(uint8_t*)0x7fff001fee8f = t414;
    *(uint8_t*)0x7fff001fee8e = t415;
    *(uint8_t*)0x7fff001fee8d = t416;
    *(uint8_t*)0x7fff001fee8c = t417;
    *(uint8_t*)0x7fff001fee8b = t418;
    *(uint8_t*)0x7fff001fee8a = t419;
    *(uint8_t*)0x7fff001fee89 = t420;
    *(uint64_t*)0x7fff001fee88 = v7556;

    // 0x14251878a: mov qword ptr [r9 + 0x50], rdx
    *(uint8_t*)0x7fff001fee97 = t421;
    *(uint8_t*)0x7fff001fee96 = t422;
    *(uint8_t*)0x7fff001fee95 = t423;
    *(uint8_t*)0x7fff001fee94 = t424;
    *(uint8_t*)0x7fff001fee93 = t425;
    *(uint8_t*)0x7fff001fee92 = t426;
    *(uint8_t*)0x7fff001fee91 = t427;
    *(uint64_t*)0x7fff001fee90 = v7589;

    // 0x1425187a2: mov qword ptr [r9 + 0x88], rdx
    *(uint8_t*)0x7fff001feecf = t428;
    *(uint8_t*)0x7fff001feece = t429;
    *(uint8_t*)0x7fff001feecd = t430;
    *(uint8_t*)0x7fff001feecc = t431;
    *(uint8_t*)0x7fff001feecb = t432;
    *(uint8_t*)0x7fff001feeca = t433;
    *(uint8_t*)0x7fff001feec9 = t434;
    *(uint64_t*)0x7fff001feec8 = v7624;

    // 0x142518806: mov qword ptr [r9 + 0xe8], rdx
    *(uint8_t*)0x7fff001fef2f = t435;
    *(uint8_t*)0x7fff001fef2e = t436;
    *(uint8_t*)0x7fff001fef2d = t437;
    *(uint8_t*)0x7fff001fef2c = t438;
    *(uint8_t*)0x7fff001fef2b = t439;
    *(uint8_t*)0x7fff001fef2a = t440;
    *(uint8_t*)0x7fff001fef29 = t441;
    *(uint64_t*)0x7fff001fef28 = v7771;

    // 0x142518824: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = t442;
    *(uint8_t*)0x7fff001fed76 = t443;
    *(uint8_t*)0x7fff001fed75 = t444;
    *(uint8_t*)0x7fff001fed74 = t445;
    *(uint8_t*)0x7fff001fed73 = t446;
    *(uint8_t*)0x7fff001fed72 = t447;
    *(uint8_t*)0x7fff001fed71 = t448;
    *(uint64_t*)0x7fff001fed70 = v7805;

    // 0x142518832: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = t449;
    *(uint8_t*)0x7fff001fee06 = t450;
    *(uint8_t*)0x7fff001fee05 = t451;
    *(uint8_t*)0x7fff001fee04 = t452;
    *(uint8_t*)0x7fff001fee03 = t453;
    *(uint8_t*)0x7fff001fee02 = t454;
    *(uint8_t*)0x7fff001fee01 = t455;
    *(uint64_t*)0x7fff001fee00 = v7826;

    // 0x14251886e: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = 0x8e;
    *(uint8_t*)0x7fff001fed7e = 0x39;
    *(uint8_t*)0x7fff001fed7d = 0x4a;
    *(uint8_t*)0x7fff001fed7c = 0x78;
    *(uint8_t*)0x7fff001fed7b = 0x60;
    *(uint8_t*)0x7fff001fed7a = 0xee;
    *(uint8_t*)0x7fff001fed79 = 0xe5;
    *(uint64_t*)0x7fff001fed78 = v7882;

    // 0x1425188ae: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = t456;
    *(uint8_t*)0x7fff001fed6e = t457;
    *(uint8_t*)0x7fff001fed6d = t458;
    *(uint8_t*)0x7fff001fed6c = t459;
    *(uint8_t*)0x7fff001fed6b = t460;
    *(uint8_t*)0x7fff001fed6a = t461;
    *(uint8_t*)0x7fff001fed69 = t462;
    *(uint64_t*)0x7fff001fed68 = v7939;

    // 0x1425188ca: mov qword ptr [rbp - 8], r15
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v7984;

    // 0x14251897a: mov qword ptr [rsi + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = t463;
    *(uint8_t*)0x7fff001fef36 = t464;
    *(uint8_t*)0x7fff001fef35 = t465;
    *(uint8_t*)0x7fff001fef34 = t466;
    *(uint8_t*)0x7fff001fef33 = t467;
    *(uint8_t*)0x7fff001fef32 = t468;
    *(uint8_t*)0x7fff001fef31 = t469;
    *(uint64_t*)0x7fff001fef30 = v8180;

    // 0x14251899d: mov qword ptr [rsi + 0xf8], rax
    *(uint8_t*)0x7fff001fef3f = t470;
    *(uint8_t*)0x7fff001fef3e = t471;
    *(uint8_t*)0x7fff001fef3d = t472;
    *(uint8_t*)0x7fff001fef3c = t473;
    *(uint8_t*)0x7fff001fef3b = t474;
    *(uint8_t*)0x7fff001fef3a = t475;
    *(uint8_t*)0x7fff001fef39 = t476;
    *(uint64_t*)0x7fff001fef38 = v8219;

    // 0x1425189bc: mov qword ptr [rsi + 0x120], rax
    *(uint8_t*)0x7fff001fef67 = t477;
    *(uint8_t*)0x7fff001fef66 = t478;
    *(uint8_t*)0x7fff001fef65 = t479;
    *(uint8_t*)0x7fff001fef64 = t480;
    *(uint8_t*)0x7fff001fef63 = t481;
    *(uint8_t*)0x7fff001fef62 = t482;
    *(uint8_t*)0x7fff001fef61 = t483;
    *(uint64_t*)0x7fff001fef60 = v8254;

    // 0x1425189e8: mov qword ptr [rcx + 0x150], rsi
    *(uint8_t*)0x7fff001fef97 = t484;
    *(uint8_t*)0x7fff001fef96 = t485;
    *(uint8_t*)0x7fff001fef95 = t486;
    *(uint8_t*)0x7fff001fef94 = t487;
    *(uint8_t*)0x7fff001fef93 = t488;
    *(uint8_t*)0x7fff001fef92 = t489;
    *(uint8_t*)0x7fff001fef91 = t490;
    *(uint64_t*)0x7fff001fef90 = v8317;

    // 0x142518a15: mov qword ptr [rcx + 0x158], rsi
    *(uint8_t*)0x7fff001fef9f = t491;
    *(uint8_t*)0x7fff001fef9e = t492;
    *(uint8_t*)0x7fff001fef9d = t493;
    *(uint8_t*)0x7fff001fef9c = t494;
    *(uint8_t*)0x7fff001fef9b = t495;
    *(uint8_t*)0x7fff001fef9a = t496;
    *(uint8_t*)0x7fff001fef99 = t497;
    *(uint64_t*)0x7fff001fef98 = v8380;

    // 0x142518a5e: mov qword ptr [rcx + 0x170], rsi
    *(uint8_t*)0x7fff001fefb7 = t498;
    *(uint8_t*)0x7fff001fefb6 = t499;
    *(uint8_t*)0x7fff001fefb5 = t500;
    *(uint8_t*)0x7fff001fefb4 = t501;
    *(uint8_t*)0x7fff001fefb3 = t502;
    *(uint8_t*)0x7fff001fefb2 = t503;
    *(uint8_t*)0x7fff001fefb1 = t504;
    *(uint64_t*)0x7fff001fefb0 = v8470;

    // 0x142518a65: mov qword ptr [rcx + 0x198], r8
    *(uint8_t*)0x7fff001fefdf = 0x89;
    *(uint8_t*)0x7fff001fefde = 0x9;
    *(uint8_t*)0x7fff001fefdd = 0x96;
    *(uint8_t*)0x7fff001fefdc = 0x4;
    *(uint8_t*)0x7fff001fefdb = 0xa3;
    *(uint8_t*)0x7fff001fefda = 0x15;
    *(uint8_t*)0x7fff001fefd9 = 0xa3;
    *(uint64_t*)0x7fff001fefd8 = v8017;

    // 0x142518aab: mov qword ptr [r8 + 0x1a0], rcx
    *(uint8_t*)0x7fff001fefe7 = 0x65;
    *(uint8_t*)0x7fff001fefe6 = 0xf5;
    *(uint8_t*)0x7fff001fefe5 = 0x71;
    *(uint8_t*)0x7fff001fefe4 = 0x11;
    *(uint8_t*)0x7fff001fefe3 = 0x34;
    *(uint8_t*)0x7fff001fefe2 = 0xb6;
    *(uint8_t*)0x7fff001fefe1 = 0x2a;
    *(uint64_t*)0x7fff001fefe0 = v8547;

    // 0x142518ae2: mov qword ptr [r8 + 0x1a8], rcx
    *(uint8_t*)0x7fff001fefef = 0x0;
    *(uint8_t*)0x7fff001fefee = 0x0;
    *(uint8_t*)0x7fff001fefed = 0x0;
    *(uint8_t*)0x7fff001fefec = 0x1;
    *(uint8_t*)0x7fff001fefeb = 0x40;
    *(uint8_t*)0x7fff001fefea = 0x49;
    *(uint8_t*)0x7fff001fefe9 = 0xfa;
    *(uint64_t*)0x7fff001fefe8 = v8602;

    // 0x1403f894a: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3f;
    *(uint8_t*)0x7fff001fee39 = 0x89;
    *(uint64_t*)0x7fff001fee38 = 0x1403f894f;

    // 0x1403f8957: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3f;
    *(uint8_t*)0x7fff001feff9 = 0x89;
    *(uint64_t*)0x7fff001feff8 = 0x1403f895b;

    // 0x923ace792ecdb7f7: add byte ptr [rax], al
    *(uint8_t*)0x923ace792ecdb7f7 = t505;
    *(uint8_t*)0x923ace792ecdb7f7 = t505;

    // 0x923ace792ecdb7f9: add byte ptr [rax], al
    *(uint8_t*)0x923ace792ecdb7f7 = t506;
    *(uint8_t*)0x923ace792ecdb7f7 = t506;

    // 0x923ace792ecdb7fb: add byte ptr [rax], al
    *(uint8_t*)0x923ace792ecdb7f7 = t507;
    *(uint8_t*)0x923ace792ecdb7f7 = t507;

    // 0x923ace792ecdb7fd: add byte ptr [rax], al
    *(uint8_t*)0x923ace792ecdb7f7 = t508;
    *(uint8_t*)0x923ace792ecdb7f7 = t508;

    // 0x923ace792ecdb7ff: add byte ptr [rax], al
    *(uint8_t*)0x923ace792ecdb7f7 = t509;
    *(uint8_t*)0x923ace792ecdb7f7 = t509;

    // 0x923ace792ecdb801: add byte ptr [rax], al
    *(uint8_t*)0x923ace792ecdb7f7 = t510;
    *(uint8_t*)0x923ace792ecdb7f7 = t510;

    // 0x923ace792ecdb803: add byte ptr [rax], al
    *(uint8_t*)0x923ace792ecdb7f7 = t511;
    *(uint8_t*)0x923ace792ecdb7f7 = t511;

    // 0x923ace792ecdb805: add byte ptr [rax], al
    *(uint8_t*)0x923ace792ecdb7f7 = t512;
    *(uint8_t*)0x923ace792ecdb7f7 = t512;

    // 0x923ace792ecdb807: add byte ptr [rax], al
    *(uint8_t*)0x923ace792ecdb7f7 = t513;
    *(uint8_t*)0x923ace792ecdb7f7 = t513;

    // 0x923ace792ecdb809: add byte ptr [rax], al
    *(uint8_t*)0x923ace792ecdb7f7 = t514;
    *(uint8_t*)0x923ace792ecdb7f7 = t514;

    // 0x923ace792ecdb80b: add byte ptr [rax], al
    *(uint8_t*)0x923ace792ecdb7f7 = t515;
    *(uint8_t*)0x923ace792ecdb7f7 = t515;

    // 0x923ace792ecdb80d: add byte ptr [rax], al
    *(uint8_t*)0x923ace792ecdb7f7 = t516;
    *(uint8_t*)0x923ace792ecdb7f7 = t516;

    // 0x923ace792ecdb80f: add byte ptr [rax], al
    *(uint8_t*)0x923ace792ecdb7f7 = t517;
    *(uint8_t*)0x923ace792ecdb7f7 = t517;

    // 0x923ace792ecdb811: add byte ptr [rax], al
    *(uint8_t*)0x923ace792ecdb7f7 = t518;
    *(uint8_t*)0x923ace792ecdb7f7 = t518;

    // 0x923ace792ecdb813: add byte ptr [rax], al
    *(uint8_t*)0x923ace792ecdb7f7 = t519;
    *(uint8_t*)0x923ace792ecdb7f7 = t519;

    // 0x923ace792ecdb815: add byte ptr [rax], al
    *(uint8_t*)0x923ace792ecdb7f7 = t520;
    *(uint8_t*)0x923ace792ecdb7f7 = t520;

    // 0x923ace792ecdb817: add byte ptr [rax], al
    *(uint8_t*)0x923ace792ecdb7f7 = t521;
    *(uint8_t*)0x923ace792ecdb7f7 = t521;

    // 0x923ace792ecdb819: add byte ptr [rax], al
    *(uint8_t*)0x923ace792ecdb7f7 = t522;
    *(uint8_t*)0x923ace792ecdb7f7 = t522;

    // 0x923ace792ecdb81b: add byte ptr [rax], al
    *(uint8_t*)0x923ace792ecdb7f7 = t523;
    *(uint8_t*)0x923ace792ecdb7f7 = t523;

    // 0x923ace792ecdb81d: add byte ptr [rax], al
    *(uint8_t*)0x923ace792ecdb7f7 = t524;
    *(uint8_t*)0x923ace792ecdb7f7 = t524;

    // 0x923ace792ecdb81f: add byte ptr [rax], al
    *(uint8_t*)0x923ace792ecdb7f7 = t525;
    *(uint8_t*)0x923ace792ecdb7f7 = t525;

    // 0x923ace792ecdb821: add byte ptr [rax], al
    *(uint8_t*)0x923ace792ecdb7f7 = t526;
    *(uint8_t*)0x923ace792ecdb7f7 = t526;

    // 0x923ace792ecdb823: add byte ptr [rax], al
    *(uint8_t*)0x923ace792ecdb7f7 = t527;
    *(uint8_t*)0x923ace792ecdb7f7 = t527;

    // 0x923ace792ecdb825: add byte ptr [rax], al
    *(uint8_t*)0x923ace792ecdb7f7 = t528;
    *(uint8_t*)0x923ace792ecdb7f7 = t528;

    // 0x923ace792ecdb827: add byte ptr [rax], al
    *(uint8_t*)0x923ace792ecdb7f7 = t529;
    *(uint8_t*)0x923ace792ecdb7f7 = t529;

    // 0x923ace792ecdb829: add byte ptr [rax], al
    *(uint8_t*)0x923ace792ecdb7f7 = t530;
    *(uint8_t*)0x923ace792ecdb7f7 = t530;

    // 0x923ace792ecdb82b: add byte ptr [rax], al
    *(uint8_t*)0x923ace792ecdb7f7 = t531;
    *(uint8_t*)0x923ace792ecdb7f7 = t531;

    // 0x923ace792ecdb82d: add byte ptr [rax], al
    *(uint8_t*)0x923ace792ecdb7f7 = t532;
    *(uint8_t*)0x923ace792ecdb7f7 = t532;

    // 0x923ace792ecdb82f: add byte ptr [rax], al
    *(uint8_t*)0x923ace792ecdb7f7 = t533;
    *(uint8_t*)0x923ace792ecdb7f7 = t533;

    // 0x923ace792ecdb831: add byte ptr [rax], al
    *(uint8_t*)0x923ace792ecdb7f7 = t534;
    *(uint8_t*)0x923ace792ecdb7f7 = t534;

    // 0x923ace792ecdb833: add byte ptr [rax], al
    *(uint8_t*)0x923ace792ecdb7f7 = t535;
    *(uint8_t*)0x923ace792ecdb7f7 = t535;

    // 0x923ace792ecdb835: add byte ptr [rax], al
    *(uint8_t*)0x923ace792ecdb7f7 = t536;
    *(uint8_t*)0x923ace792ecdb7f7 = t536;

    // 0x923ace792ecdb837: add byte ptr [rax], al
    *(uint8_t*)0x923ace792ecdb7f7 = t537;
    *(uint8_t*)0x923ace792ecdb7f7 = t537;

    // 0x923ace792ecdb839: add byte ptr [rax], al
    *(uint8_t*)0x923ace792ecdb7f7 = t538;
    *(uint8_t*)0x923ace792ecdb7f7 = t538;

    // 0x923ace792ecdb83b: add byte ptr [rax], al
    *(uint8_t*)0x923ace792ecdb7f7 = t539;
    *(uint8_t*)0x923ace792ecdb7f7 = t539;

    // 0x923ace792ecdb83d: add byte ptr [rax], al
    *(uint8_t*)0x923ace792ecdb7f7 = t540;
    *(uint8_t*)0x923ace792ecdb7f7 = t540;

    // 0x923ace792ecdb83f: add byte ptr [rax], al
    *(uint8_t*)0x923ace792ecdb7f7 = t541;
    *(uint8_t*)0x923ace792ecdb7f7 = t541;

    // 0x923ace792ecdb841: add byte ptr [rax], al
    *(uint8_t*)0x923ace792ecdb7f7 = t542;
    *(uint8_t*)0x923ace792ecdb7f7 = t542;

    // 0x923ace792ecdb843: add byte ptr [rax], al
    *(uint8_t*)0x923ace792ecdb7f7 = t543;
    *(uint8_t*)0x923ace792ecdb7f7 = t543;

    // 0x923ace792ecdb845: add byte ptr [rax], al
    *(uint8_t*)0x923ace792ecdb7f7 = t544;
    *(uint8_t*)0x923ace792ecdb7f7 = t544;

    // 0x923ace792ecdb847: add byte ptr [rax], al
    *(uint8_t*)0x923ace792ecdb7f7 = t545;
    *(uint8_t*)0x923ace792ecdb7f7 = t545;

    // 0x923ace792ecdb849: add byte ptr [rax], al
    *(uint8_t*)0x923ace792ecdb7f7 = t546;
    *(uint8_t*)0x923ace792ecdb7f7 = t546;

    // 0x923ace792ecdb84b: add byte ptr [rax], al
    *(uint8_t*)0x923ace792ecdb7f7 = t547;
    *(uint8_t*)0x923ace792ecdb7f7 = t547;
```
