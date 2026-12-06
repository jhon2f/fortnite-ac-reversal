# Devirtualized pseudocode — chain driver_1403a55a0

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403a55a0` |
| seed | `0xd1175871979fb972` |
| insns_emulated | `3747` |
| expected_insns | `1610` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x4749e42421f6988` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1497 |
| raw mem_writes | 5746 |
| stmts after lifting | 3173 |
| constant-only writes before fold | 2119 |
| constant-only writes after fold  | 2119 |
| byte-stores coalesced | 154 |
| stmts killed by DCE | 1340 |
| CSE duplicate RHS avoided | 52 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 4.97 |

## Final register state (meta.final_regs)

```
   rax = 0x4749e42421f5952
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x4749e42421f698a
```

## CSE common sub-expressions

```
    t1 = (v2950 - v2825)
    t2 = (v2952 - v2943)
    t3 = (v2990 + v2982)
    t4 = (v2825 - v3293)
    t5 = (v2943 + v3295)
    t6 = (v3747 + v3739)
    t7 = (v3749 + v3757)
    t8 = (v5493 - v5484)
    t9 = (v5503 + v5495)
   t10 = (v5484 + v5513)
   t11 = (v5523 + v5515)
   t12 = (v5525 + v5535)
   t13 = (v5579 - v5572)
   t14 = (v5589 + v5581)
   t15 = (v5572 + v5513)
   t16 = (v5607 + v5599)
   t17 = (v5609 + v5617)
   t18 = (v5661 - v5654)
   t19 = (v5671 + v5663)
   t20 = (v5654 + v5513)
   t21 = (v5689 + v5681)
   t22 = (v5691 + v5699)
   t23 = (v5743 - v5736)
   t24 = (v5753 + v5745)
   t25 = (v5736 + v5513)
   t26 = (v5771 + v5763)
   t27 = (v5773 + v5781)
   t28 = (v5825 - v5818)
   t29 = (v5835 + v5827)
   t30 = (v5818 + v5513)
   t31 = (v5853 + v5845)
   t32 = (v5855 + v5863)
   t33 = (v5907 - v5900)
   t34 = (v5917 + v5909)
   t35 = (v5900 + v5513)
   t36 = (v5935 + v5927)
   t37 = (v5937 + v5945)
   t38 = (v6198 - v6200)
   t39 = (v6202 - v6191)
   t40 = (v6218 + v6210)
   t41 = (v5491 - v6230)
   t42 = (v6245 + v6237)
   t43 = (v6279 + v6287)
   t44 = (v6191 + v6200)
   t45 = -(v6614)
   t46 = (v6361 + v6637)
   t47 = (v7289 ^ v7285)
   t48 = (v7291 * v7285)
   t49 = (v7302 >> 0x3c)
   t50 = (v7311 >> 0x20)
   t51 = (v7313 >> (zext<64>(extract<7:0>(v7304)) & 0x3f))
   t52 = (v7320 ^ v7298)
   t53 = (v7338 ^ v7336)
   t54 = (v7340 * v7336)
   t55 = (v7351 >> 0x3c)
   t56 = (v7360 >> 0x20)
   t57 = (v7362 >> (zext<64>(extract<7:0>(v7353)) & 0x3f))
   t58 = (v7334 * v7285)
   t59 = (v7369 ^ v7347)
   t60 = (v7380 * v7336)
   t61 = (v7393 ^ v7391)
   t62 = (v7397 * v7391)
   t63 = (v7408 >> 0x3c)
   t64 = (v7417 >> 0x20)
   t65 = (v7419 >> (zext<64>(extract<7:0>(v7410)) & 0x3f))
   t66 = (v7426 ^ v7404)
   t67 = (v7433 * v7391)
   t68 = (v7440 ^ v7387)
   t69 = (v7451 ^ v7444)
   t70 = (v7462 ^ v7460)
   t71 = (v7464 * v7460)
   t72 = (v7475 >> 0x3c)
   t73 = (v7484 >> 0x20)
   t74 = (v7486 >> (zext<64>(extract<7:0>(v7477)) & 0x3f))
   t75 = (v7493 ^ v7471)
   t76 = (v7500 * v7460)
   t77 = (v7507 ^ v7387)
   t78 = (v7518 ^ v7511)
   t79 = (v7376 ^ v7387)
   t80 = (v7545 + v7527)
   t81 = (v7520 | v7453)
   t82 = concat(0x0, ((v7567 == 1) ? 0x1 : 0x0))
   t83 = (v7573 ^ v7571)
   t84 = (v7575 * v7571)
   t85 = (v7586 >> 0x3c)
   t86 = (v7595 >> 0x20)
   t87 = (v7597 >> (zext<64>(extract<7:0>(v7588)) & 0x3f))
   t88 = (v7604 ^ v7582)
   t89 = (v7611 * v7571)
   t90 = (v7618 ^ v7387)
   t91 = concat(0x0, ((v7637 == 1) ? 0x1 : 0x0))
   t92 = zext<?>(v7643)
   t93 = (v7547 * v7644)
   t94 = (v7688 - v7662)
   t95 = (v8219 - v8095)
   t96 = (v8190 - v8095)
   t97 = (v8300 + v8252)
   t98 = (v8356 - v8095)
   t99 = (v8382 + v8374)
  t100 = (v8425 - v8417)
  t101 = (v8449 - v8441)
  t102 = (v8095 + v5286)
  t103 = (v8491 + v8483)
  t104 = (v8563 * v8519)
  t105 = (v8587 - v8591)
  t106 = (v8622 - v8591)
  t107 = (v8692 - v8696)
  t108 = -(v8696)
  t109 = concat(extract<63:8>(v8728), 0x0)
  t110 = concat(extract<63:8>(v8728), 0x1)
  t111 = (v9086 - v9110)
  t112 = (v9157 * v8529)
  t113 = (v9165 + v9155)
  t114 = (v7702 - v9169)
  t115 = (v9189 - v9169)
  t116 = (v9219 - v9199)
  t117 = (v9250 + v9242)
  t118 = (v9262 - v9199)
  t119 = (v9331 + v9323)
  t120 = (v9401 * v9381)
  t121 = (v9499 * v9501)
  t122 = (v9515 * v9509)
  t123 = (v9517 + v9503)
  t124 = (v9501 * v9513)
  t125 = (v9529 + v5312)
  t126 = (v9509 * v9497)
  t127 = (v9541 + v9533)
  t128 = (v9812 + v6637)
  t129 = (v9933 + v9480)
  t130 = (v9935 + v9926)
  t131 = (v9951 + v9480)
  t132 = (v9953 + v9963)
  t133 = zext<?>(v9980)
  t134 = zext<?>(v9989)
  t135 = zext<?>(v10000)
  t136 = (v9943 >> 0x20)
  t137 = zext<?>(v10195)
  t138 = (v9970 >> 0x20)
  t139 = zext<?>(v10215)
  t140 = zext<?>(v10224)
  t141 = (v10818 - v10816)
  t142 = (v10828 + v10820)
  t143 = (v10816 + v10328)
  t144 = (v10860 - v10852)
  t145 = (v10872 + v10870)
  t146 = (v10936 * v10938)
  t147 = (v10944 * v10938)
  t148 = (v10950 + v10946)
  t149 = (v10972 + v10964)
  t150 = (v10994 + v10986)
  t151 = (v11016 + v11008)
  t152 = (v11038 + v11030)
  t153 = (v11060 + v11052)
  t154 = (v10940 + v10330)
  t155 = (v11122 + v8507)
  t156 = (v11138 + v11130)
  t157 = extract<63:56>(v2048)
  t158 = extract<55:48>(v2048)
  t159 = extract<47:40>(v2048)
  t160 = extract<39:32>(v2048)
  t161 = extract<31:24>(v2048)
  t162 = extract<23:16>(v2048)
  t163 = extract<15:8>(v2048)
  t164 = extract<63:56>(v2050)
  t165 = extract<55:48>(v2050)
  t166 = extract<47:40>(v2050)
  t167 = extract<39:32>(v2050)
  t168 = extract<31:24>(v2050)
  t169 = extract<23:16>(v2050)
  t170 = extract<15:8>(v2050)
  t171 = extract<63:56>(v2054)
  t172 = extract<55:48>(v2054)
  t173 = extract<47:40>(v2054)
  t174 = extract<39:32>(v2054)
  t175 = extract<31:24>(v2054)
  t176 = extract<23:16>(v2054)
  t177 = extract<15:8>(v2054)
  t178 = extract<63:56>(v2058)
  t179 = extract<55:48>(v2058)
  t180 = extract<47:40>(v2058)
  t181 = extract<39:32>(v2058)
  t182 = extract<31:24>(v2058)
  t183 = extract<23:16>(v2058)
  t184 = extract<15:8>(v2058)
  t185 = extract<63:56>(v2056)
  t186 = extract<55:48>(v2056)
  t187 = extract<47:40>(v2056)
  t188 = extract<39:32>(v2056)
  t189 = extract<31:24>(v2056)
  t190 = extract<23:16>(v2056)
  t191 = extract<15:8>(v2056)
  t192 = extract<63:56>(v2051)
  t193 = extract<55:48>(v2051)
  t194 = extract<47:40>(v2051)
  t195 = extract<39:32>(v2051)
  t196 = extract<31:24>(v2051)
  t197 = extract<23:16>(v2051)
  t198 = extract<15:8>(v2051)
  t199 = extract<63:56>(v2053)
  t200 = extract<55:48>(v2053)
  t201 = extract<47:40>(v2053)
  t202 = extract<39:32>(v2053)
  t203 = extract<31:24>(v2053)
  t204 = extract<23:16>(v2053)
  t205 = extract<15:8>(v2053)
  t206 = extract<63:56>(v2055)
  t207 = extract<55:48>(v2055)
  t208 = extract<47:40>(v2055)
  t209 = extract<39:32>(v2055)
  t210 = extract<31:24>(v2055)
  t211 = extract<23:16>(v2055)
  t212 = extract<15:8>(v2055)
  t213 = extract<63:56>(v2057)
  t214 = extract<55:48>(v2057)
  t215 = extract<47:40>(v2057)
  t216 = extract<39:32>(v2057)
  t217 = extract<31:24>(v2057)
  t218 = extract<23:16>(v2057)
  t219 = extract<15:8>(v2057)
  t220 = extract<63:56>(v2403)
  t221 = extract<55:48>(v2403)
  t222 = extract<47:40>(v2403)
  t223 = extract<39:32>(v2403)
  t224 = extract<31:24>(v2403)
  t225 = extract<23:16>(v2403)
  t226 = extract<15:8>(v2403)
  t227 = extract<63:56>(v2059)
  t228 = extract<55:48>(v2059)
  t229 = extract<47:40>(v2059)
  t230 = extract<39:32>(v2059)
  t231 = extract<31:24>(v2059)
  t232 = extract<23:16>(v2059)
  t233 = extract<15:8>(v2059)
  t234 = extract<63:56>(v2049)
  t235 = extract<55:48>(v2049)
  t236 = extract<47:40>(v2049)
  t237 = extract<39:32>(v2049)
  t238 = extract<31:24>(v2049)
  t239 = extract<23:16>(v2049)
  t240 = extract<15:8>(v2049)
  t241 = extract<63:56>(v2952)
  t242 = extract<55:48>(v2952)
  t243 = extract<47:40>(v2952)
  t244 = extract<39:32>(v2952)
  t245 = extract<31:24>(v2952)
  t246 = extract<23:16>(v2952)
  t247 = extract<15:8>(v2952)
  t248 = extract<63:56>(v2825)
  t249 = extract<55:48>(v2825)
  t250 = extract<47:40>(v2825)
  t251 = extract<39:32>(v2825)
  t252 = extract<31:24>(v2825)
  t253 = extract<23:16>(v2825)
  t254 = extract<15:8>(v2825)
  t255 = extract<63:56>(v3295)
  t256 = extract<55:48>(v3295)
  t257 = extract<47:40>(v3295)
  t258 = extract<39:32>(v3295)
  t259 = extract<31:24>(v3295)
  t260 = extract<23:16>(v3295)
  t261 = extract<15:8>(v3295)
  t262 = extract<63:56>(v5269)
  t263 = extract<55:48>(v5269)
  t264 = extract<47:40>(v5269)
  t265 = extract<39:32>(v5269)
  t266 = extract<31:24>(v5269)
  t267 = extract<23:16>(v5269)
  t268 = extract<15:8>(v5269)
  t269 = extract<63:56>(v5299)
  t270 = extract<55:48>(v5299)
  t271 = extract<47:40>(v5299)
  t272 = extract<39:32>(v5299)
  t273 = extract<31:24>(v5299)
  t274 = extract<23:16>(v5299)
  t275 = extract<15:8>(v5299)
  t276 = extract<63:56>(v5312)
  t277 = extract<55:48>(v5312)
  t278 = extract<47:40>(v5312)
  t279 = extract<39:32>(v5312)
  t280 = extract<31:24>(v5312)
  t281 = extract<23:16>(v5312)
  t282 = extract<15:8>(v5312)
  t283 = extract<63:56>(v5340)
  t284 = extract<55:48>(v5340)
  t285 = extract<47:40>(v5340)
  t286 = extract<39:32>(v5340)
  t287 = extract<31:24>(v5340)
  t288 = extract<23:16>(v5340)
  t289 = extract<15:8>(v5340)
  t290 = extract<63:56>(v5353)
  t291 = extract<55:48>(v5353)
  t292 = extract<47:40>(v5353)
  t293 = extract<39:32>(v5353)
  t294 = extract<31:24>(v5353)
  t295 = extract<23:16>(v5353)
  t296 = extract<15:8>(v5353)
  t297 = extract<63:56>(v5366)
  t298 = extract<55:48>(v5366)
  t299 = extract<47:40>(v5366)
  t300 = extract<39:32>(v5366)
  t301 = extract<31:24>(v5366)
  t302 = extract<23:16>(v5366)
  t303 = extract<15:8>(v5366)
  t304 = extract<63:56>(v5405)
  t305 = extract<55:48>(v5405)
  t306 = extract<47:40>(v5405)
  t307 = extract<39:32>(v5405)
  t308 = extract<31:24>(v5405)
  t309 = extract<23:16>(v5405)
  t310 = extract<15:8>(v5405)
  t311 = extract<63:56>(v6319)
  t312 = extract<55:48>(v6319)
  t313 = extract<47:40>(v6319)
  t314 = extract<39:32>(v6319)
  t315 = extract<31:24>(v6319)
  t316 = extract<23:16>(v6319)
  t317 = extract<15:8>(v6319)
  t318 = extract<63:56>(v6637)
  t319 = extract<55:48>(v6637)
  t320 = extract<47:40>(v6637)
  t321 = extract<39:32>(v6637)
  t322 = extract<31:24>(v6637)
  t323 = extract<23:16>(v6637)
  t324 = extract<15:8>(v6637)
  t325 = extract<63:56>(v6656)
  t326 = extract<55:48>(v6656)
  t327 = extract<47:40>(v6656)
  t328 = extract<39:32>(v6656)
  t329 = extract<31:24>(v6656)
  t330 = extract<23:16>(v6656)
  t331 = extract<15:8>(v6656)
  t332 = extract<63:56>(v7527)
  t333 = extract<55:48>(v7527)
  t334 = extract<47:40>(v7527)
  t335 = extract<39:32>(v7527)
  t336 = extract<31:24>(v7527)
  t337 = extract<23:16>(v7527)
  t338 = extract<15:8>(v7527)
  t339 = (v7622 - v7629)
  t340 = (extract<31:0>(v7641) & extract<31:0>(v7569))
  t341 = extract<63:56>(v7644)
  t342 = extract<55:48>(v7644)
  t343 = extract<47:40>(v7644)
  t344 = extract<39:32>(v7644)
  t345 = extract<31:24>(v7643)
  t346 = extract<23:16>(v7643)
  t347 = extract<15:8>(v7643)
  t348 = extract<63:56>(v8742)
  t349 = extract<55:48>(v8742)
  t350 = extract<47:40>(v8742)
  t351 = extract<39:32>(v8742)
  t352 = extract<31:24>(v8742)
  t353 = extract<23:16>(v8742)
  t354 = extract<15:8>(v8742)
  t355 = extract<63:56>(v8507)
  t356 = extract<55:48>(v8507)
  t357 = extract<47:40>(v8507)
  t358 = extract<39:32>(v8507)
  t359 = extract<31:24>(v8507)
  t360 = extract<23:16>(v8507)
  t361 = extract<15:8>(v8507)
  t362 = extract<63:56>(v8680)
  t363 = extract<55:48>(v8680)
  t364 = extract<47:40>(v8680)
  t365 = extract<39:32>(v8680)
  t366 = extract<31:24>(v8680)
  t367 = extract<23:16>(v8680)
  t368 = extract<15:8>(v8680)
  t369 = extract<63:56>(v9037)
  t370 = extract<55:48>(v9037)
  t371 = extract<47:40>(v9037)
  t372 = extract<39:32>(v9037)
  t373 = extract<31:24>(v9037)
  t374 = extract<23:16>(v9037)
  t375 = extract<15:8>(v9037)
  t376 = extract<63:56>(v9134)
  t377 = extract<55:48>(v9134)
  t378 = extract<47:40>(v9134)
  t379 = extract<39:32>(v9134)
  t380 = extract<31:24>(v9134)
  t381 = extract<23:16>(v9134)
  t382 = extract<15:8>(v9134)
  t383 = extract<63:56>(v9347)
  t384 = extract<55:48>(v9347)
  t385 = extract<47:40>(v9347)
  t386 = extract<39:32>(v9347)
  t387 = extract<31:24>(v9347)
  t388 = extract<23:16>(v9347)
  t389 = extract<15:8>(v9347)
  t390 = extract<63:56>(v9366)
  t391 = extract<55:48>(v9366)
  t392 = extract<47:40>(v9366)
  t393 = extract<39:32>(v9366)
  t394 = extract<31:24>(v9366)
  t395 = extract<23:16>(v9366)
  t396 = extract<15:8>(v9366)
  t397 = extract<63:56>(v9445)
  t398 = extract<55:48>(v9445)
  t399 = extract<47:40>(v9445)
  t400 = extract<39:32>(v9445)
  t401 = extract<31:24>(v9445)
  t402 = extract<23:16>(v9445)
  t403 = extract<15:8>(v9445)
  t404 = extract<63:56>(v9482)
  t405 = extract<55:48>(v9482)
  t406 = extract<47:40>(v9482)
  t407 = extract<39:32>(v9482)
  t408 = extract<31:24>(v9482)
  t409 = extract<23:16>(v9482)
  t410 = extract<15:8>(v9482)
  t411 = extract<63:56>(v9557)
  t412 = extract<55:48>(v9557)
  t413 = extract<47:40>(v9557)
  t414 = extract<39:32>(v9557)
  t415 = extract<31:24>(v9557)
  t416 = extract<23:16>(v9557)
  t417 = extract<15:8>(v9557)
  t418 = extract<63:56>(v9850)
  t419 = extract<55:48>(v9850)
  t420 = extract<47:40>(v9850)
  t421 = extract<39:32>(v9850)
  t422 = extract<31:24>(v9850)
  t423 = extract<23:16>(v9850)
  t424 = extract<15:8>(v9850)
  t425 = extract<31:0>((v9943 + v9978))
  t426 = extract<31:0>(v9970)
  t427 = (v9989 + 0x9358e759)
  t428 = (extract<31:0>(v10186) + 0xf9f3c15b)
  t429 = extract<31:0>(v10208)
  t430 = (v10215 + 0xf9f3c15b)
  t431 = extract<63:56>(v10888)
  t432 = extract<55:48>(v10888)
  t433 = extract<47:40>(v10888)
  t434 = extract<39:32>(v10888)
  t435 = extract<31:24>(v10888)
  t436 = extract<23:16>(v10888)
  t437 = extract<15:8>(v10888)
  t438 = extract<7:0>(v11208)
  t439 = (0x2 * extract<7:0>(v11208))
  t440 = (0x3 * extract<7:0>(v11208))
  t441 = (0x4 * extract<7:0>(v11208))
  t442 = (0x5 * extract<7:0>(v11208))
  t443 = (0x6 * extract<7:0>(v11208))
  t444 = (0x7 * extract<7:0>(v11208))
  t445 = (0x8 * extract<7:0>(v11208))
  t446 = (0x9 * extract<7:0>(v11208))
  t447 = (0xa * extract<7:0>(v11208))
  t448 = (0xb * extract<7:0>(v11208))
  t449 = (0xc * extract<7:0>(v11208))
  t450 = (0xd * extract<7:0>(v11208))
  t451 = (0xe * extract<7:0>(v11208))
  t452 = (0xf * extract<7:0>(v11208))
  t453 = (0x10 * extract<7:0>(v11208))
  t454 = (0x11 * extract<7:0>(v11208))
  t455 = (0x12 * extract<7:0>(v11208))
  t456 = (0x13 * extract<7:0>(v11208))
  t457 = (0x14 * extract<7:0>(v11208))
  t458 = (0x15 * extract<7:0>(v11208))
  t459 = (0x16 * extract<7:0>(v11208))
  t460 = (0x17 * extract<7:0>(v11208))
  t461 = (0x18 * extract<7:0>(v11208))
  t462 = (0x19 * extract<7:0>(v11208))
  t463 = (0x1a * extract<7:0>(v11208))
  t464 = (0x1b * extract<7:0>(v11208))
  t465 = (0x1c * extract<7:0>(v11208))
  t466 = (0x1d * extract<7:0>(v11208))
  t467 = (0x1e * extract<7:0>(v11208))
  t468 = (0x1f * extract<7:0>(v11208))
  t469 = (0x20 * extract<7:0>(v11208))
  t470 = (0x21 * extract<7:0>(v11208))
  t471 = (0x22 * extract<7:0>(v11208))
  t472 = (0x23 * extract<7:0>(v11208))
  t473 = (0x24 * extract<7:0>(v11208))
  t474 = (0x25 * extract<7:0>(v11208))
  t475 = (0x26 * extract<7:0>(v11208))
  t476 = (0x27 * extract<7:0>(v11208))
  t477 = (0x28 * extract<7:0>(v11208))
  t478 = (0x29 * extract<7:0>(v11208))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141aa1137: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141ce9338: mov rbp, rsp
    rbp = v2803;

    // 0x141ce9342: mov r14, qword ptr [r12 + 0x120]
    r14 = v2057;

    // 0x141ce934a: mov rcx, qword ptr [r12 + 0x1ac]
    rcx = v2764;

    // 0x141ce938d: mov rdi, qword ptr [r12 + 0x1a4]
    rdi = v2749;

    // 0x141ce93ca: sub rcx, r14
    rcx = t1;

    // 0x141ce93d8: sub rcx, rbx
    rcx = t2;

    // 0x141ce93e5: add r13, rcx
    r13 = t3;

    // 0x141ce93f5: mov rdi, r11
    rdi = v3000;

    // 0x141ce93ff: mov rcx, rdi
    rcx = v3013;

    // 0x141ce9406: mov rdx, rdi
    rdx = v3013;

    // 0x141ce941a: mov r9, r11
    r9 = v3000;

    // 0x141ce9424: mov rcx, r9
    rcx = v3053;

    // 0x141ce942b: mov r10, r9
    r10 = v3053;

    // 0x141ce9453: mov r9, rax
    r9 = v3113;

    // 0x141ce9464: mov rdi, r11
    rdi = v3000;

    // 0x141ce946e: mov rcx, rdi
    rcx = v3144;

    // 0x141ce9475: mov r8, rdi
    r8 = v3144;

    // 0x141ce9496: mov r10, rax
    r10 = v3193;

    // 0x141ce94a7: mov rdi, r11
    rdi = v3000;

    // 0x141ce94b1: mov rcx, rdi
    rcx = v3224;

    // 0x141ce94b8: mov r8, rdi
    r8 = v3224;

    // 0x141ce94d9: mov rdx, rax
    rdx = v3273;

    // 0x141ce94e7: sub r14, rcx
    r14 = t4;

    // 0x141ce950a: mov rcx, r10
    rcx = v3200;

    // 0x141ce9523: mov r8, r11
    r8 = v3000;

    // 0x141ce952d: mov rcx, r8
    rcx = v3390;

    // 0x141ce9534: mov r10, r8
    r10 = v3390;

    // 0x141ce954b: mov r15, r11
    r15 = v3000;

    // 0x141ce9555: mov rcx, r15
    rcx = v3437;

    // 0x141ce955c: mov r8, r15
    r8 = v3437;

    // 0x141ce9596: mov r14, r11
    r14 = v3000;

    // 0x141ce95a0: mov rcx, r14
    rcx = v3524;

    // 0x141ce95a7: mov r15, r14
    r15 = v3524;

    // 0x141ce95da: mov r15, r11
    r15 = v3000;

    // 0x141ce95e4: mov rcx, r15
    rcx = v3607;

    // 0x141ce95eb: mov rsi, r12
    rsi = v2673;

    // 0x141ce95f5: mov r12, r15
    r12 = v3607;

    // 0x141ce962f: or rcx, rax
    rcx = v3714;

    // 0x141ce9639: add rbx, qword ptr [rbp - 0x18]
    rbx = t5;

    // 0x141ce9647: add rax, rbx
    rax = t6;

    // 0x141ce964a: imul r13, rcx
    r13 = v2992;

    // 0x141ce964e: add rax, r13
    rax = t7;

    // 0x141ce968c: mov rdx, qword ptr [rsi + 0xf0]
    rdx = v2406;

    // 0x141ce969d: mov rsi, rdx
    rsi = v3840;

    // 0x141ce96a0: xor rsi, rax
    rsi = v3842;

    // 0x141ce96a7: mov rcx, rsi
    rcx = v3853;

    // 0x141ce96ae: mov r8, rsi
    r8 = v3853;

    // 0x141ce96c5: mov rdi, rdx
    rdi = v3840;

    // 0x141ce96c8: xor rdi, rsi
    rdi = v3889;

    // 0x141ce96cf: mov rcx, rdi
    rcx = v3900;

    // 0x141ce96d6: mov r14, rdi
    r14 = v3900;

    // 0x141ce96f5: mov rbx, rdx
    rbx = v3840;

    // 0x141ce96ff: mov rsi, rdx
    rsi = v3840;

    // 0x141ce9702: xor rsi, rax
    rsi = v3944;

    // 0x141ce9709: mov rcx, rsi
    rcx = v3968;

    // 0x141ce9710: mov r10, rsi
    r10 = v3968;

    // 0x141ce9727: xor rbx, r9
    rbx = v4004;

    // 0x141ce972e: mov rcx, rbx
    rcx = v4013;

    // 0x141ce9735: mov rdi, rbx
    rdi = v4013;

    // 0x141ce9754: mov rax, r11
    rax = v3000;

    // 0x141ce975e: mov rcx, rax
    rcx = v4068;

    // 0x141ce9765: mov r9, rax
    r9 = v4068;

    // 0x141ce977c: mov r12, r11
    r12 = v3000;

    // 0x141ce9786: mov rcx, r12
    rcx = v4115;

    // 0x141ce978d: mov rsi, r12
    rsi = v4115;

    // 0x141ce97ac: mov r12, r11
    r12 = v3000;

    // 0x141ce97bd: mov rcx, r12
    rcx = v4181;

    // 0x141ce97c4: mov rbx, r12
    rbx = v4181;

    // 0x141ce97e2: mov rcx, r11
    rcx = v4226;

    // 0x141ce97e9: mov rax, r11
    rax = v4226;

    // 0x141ce9817: mov rcx, qword ptr [rbp - 0x60]
    rcx = v2928;

    // 0x141ce9879: mov rax, qword ptr [rbp - 0x48]
    rax = v3273;

    // 0x141ce98b2: mov rsi, rax
    rsi = v4497;

    // 0x141ce98bf: mov rdx, qword ptr [rbp - 0x70]
    rdx = v3334;

    // 0x141ce98d8: or rax, rsi
    rax = v4569;

    // 0x141ce98e5: imul rcx, rax
    rcx = v4578;

    // 0x141ce98f3: mul rdx
    rax = v4584;

    // 0x141ce98f6: or rdx, rcx
    rdx = v4580;

    // 0x141ce996a: mov r14, qword ptr [rbp - 0x90]
    r14 = v2887;

    // 0x141ce9971: mov r10, r14
    r10 = v4717;

    // 0x141ce997b: mov rcx, r10
    rcx = v4728;

    // 0x141ce9982: mov rdi, r10
    rdi = v4728;

    // 0x141ce999d: mov r10, r14
    r10 = v4717;

    // 0x141ce99a0: mov r15, r14
    r15 = v4717;

    // 0x141ce99aa: mov rcx, r10
    rcx = v4781;

    // 0x141ce99b1: mov rbx, r10
    rbx = v4781;

    // 0x141ce99ed: mov r8, r15
    r8 = v4772;

    // 0x141ce99f7: mov rcx, r8
    rcx = v4867;

    // 0x141ce99fe: mov r10, r8
    r10 = v4867;

    // 0x141ce9a4a: mov r10, r15
    r10 = v4772;

    // 0x141ce9a54: mov rcx, r10
    rcx = v4973;

    // 0x141ce9a5b: mov r14, r10
    r14 = v4973;

    // 0x141ce9a95: mov r8, rcx
    r8 = v5050;

    // 0x141ce9aa9: mov rdi, rcx
    rdi = v5081;

    // 0x141ce9ab8: mov r14, qword ptr [rbp - 0x60]
    r14 = v2928;

    // 0x141ce9abf: mov rsi, rcx
    rsi = v5115;

    // 0x141ce9ac6: mov r11, qword ptr [rbp - 0x50]
    r11 = v4482;

    // 0x141ce9ae5: or rax, r8
    rax = v5180;

    // 0x141ce9ae8: or rax, rsi
    rax = v5182;

    // 0x141ce9af2: or rax, rdi
    rax = v5189;

    // 0x141ce9aff: imul rcx, rax
    rcx = v5214;

    // 0x141ce9b10: mov rsi, rdx
    rsi = v5222;

    // 0x141ce9b1d: imul rcx, rax
    rcx = v5232;

    // 0x141ce9b3e: mov rax, qword ptr [rbp - 0x110]
    rax = v2673;

    // 0x141ce9b51: imul rdx, qword ptr [rax + 0xf8]
    rdx = v2053;

    // 0x141ce9b63: mov rcx, qword ptr [rax]
    rcx = v2710;

    // 0x141ce9b6d: mov rcx, qword ptr [rax + 8]
    rcx = v2048;

    // 0x141ce9b78: mov rcx, qword ptr [rax + 0x30]
    rcx = v2050;

    // 0x141ce9b83: mov rcx, qword ptr [rax + 0xa8]
    rcx = v2315;

    // 0x141ce9b91: mov r8, qword ptr [rax + 0xc0]
    r8 = v2390;

    // 0x141ce9b98: mov rcx, qword ptr [rax + 0xe8]
    rcx = v2051;

    // 0x141ce9ba6: mov rcx, qword ptr [rax + 0x100]
    rcx = v2055;

    // 0x141ce9bb4: mov rcx, qword ptr [rax + 0x150]
    rcx = v2403;

    // 0x141ce9bde: mov rcx, qword ptr [rax + 0x170]
    rcx = v2049;

    // 0x141ce9bfa: mov rcx, qword ptr [rax + 0x19c]
    rcx = v2736;

    // 0x141ce9c1a: mov rax, qword ptr [rbp - 0xb8]
    rax = v3769;

    // 0x141ce9c30: mov r13, qword ptr [rbp - 0x58]
    r13 = v2827;

    // 0x141ce9c37: mov r10, qword ptr [rbp - 0x40]
    r10 = v2952;

    // 0x141ce9c3b: mov rcx, r10
    rcx = v5491;

    // 0x141ce9c3e: sub rcx, rax
    rcx = t8;

    // 0x141ce9c4b: add rdx, rcx
    rdx = t9;

    // 0x141ce9c4e: mov rdi, qword ptr [rbp - 0x18]
    rdi = v3295;

    // 0x141ce9c52: add rax, rdi
    rax = t10;

    // 0x141ce9c5f: add rcx, rax
    rcx = t11;

    // 0x141ce9c62: mov rbx, qword ptr [rbp - 0xc0]
    rbx = v3721;

    // 0x141ce9c69: imul rdx, rbx
    rdx = v5505;

    // 0x141ce9c6d: add rcx, rdx
    rcx = t12;

    // 0x141ce9c86: mov rcx, r10
    rcx = v5491;

    // 0x141ce9c89: sub rcx, rax
    rcx = t13;

    // 0x141ce9c96: add rdx, rcx
    rdx = t14;

    // 0x141ce9c99: add rax, rdi
    rax = t15;

    // 0x141ce9ca6: add rcx, rax
    rcx = t16;

    // 0x141ce9ca9: imul rdx, rbx
    rdx = v5591;

    // 0x141ce9cad: add rcx, rdx
    rcx = t17;

    // 0x141ce9cc6: mov rcx, r10
    rcx = v5491;

    // 0x141ce9cc9: sub rcx, rax
    rcx = t18;

    // 0x141ce9cd6: add rdx, rcx
    rdx = t19;

    // 0x141ce9cd9: add rax, rdi
    rax = t20;

    // 0x141ce9ce6: add rcx, rax
    rcx = t21;

    // 0x141ce9ce9: imul rdx, rbx
    rdx = v5673;

    // 0x141ce9ced: add rcx, rdx
    rcx = t22;

    // 0x141ce9d06: mov rcx, r10
    rcx = v5491;

    // 0x141ce9d09: sub rcx, rax
    rcx = t23;

    // 0x141ce9d16: add rdx, rcx
    rdx = t24;

    // 0x141ce9d19: add rax, rdi
    rax = t25;

    // 0x141ce9d26: add rcx, rax
    rcx = t26;

    // 0x141ce9d29: imul rdx, rbx
    rdx = v5755;

    // 0x141ce9d2d: add rcx, rdx
    rcx = t27;

    // 0x141ce9d46: mov rcx, r10
    rcx = v5491;

    // 0x141ce9d49: sub rcx, rax
    rcx = t28;

    // 0x141ce9d56: add rdx, rcx
    rdx = t29;

    // 0x141ce9d59: add rax, rdi
    rax = t30;

    // 0x141ce9d66: add rcx, rax
    rcx = t31;

    // 0x141ce9d69: imul rdx, rbx
    rdx = v5837;

    // 0x141ce9d6d: add rcx, rdx
    rcx = t32;

    // 0x141ce9d86: mov rax, r10
    rax = v5491;

    // 0x141ce9d89: sub rax, rcx
    rax = t33;

    // 0x141ce9d96: add rdx, rax
    rdx = t34;

    // 0x141ce9d99: add rcx, rdi
    rcx = t35;

    // 0x141ce9da6: add rax, rcx
    rax = t36;

    // 0x141ce9da9: imul rdx, rbx
    rdx = v5919;

    // 0x141ce9dad: add rax, rdx
    rax = t37;

    // 0x141ce9db0: mov rcx, qword ptr [rbp - 0x20]
    rcx = v3690;

    // 0x141ce9dba: mov rsi, rcx
    rsi = v5966;

    // 0x141ce9dfe: mov rcx, r15
    rcx = v6049;

    // 0x141ce9e01: mov rdi, r8
    rdi = v5338;

    // 0x141ce9e0e: mov rax, rcx
    rax = v6066;

    // 0x141ce9e34: imul rsi, rbx
    rsi = v6086;

    // 0x141ce9e68: imul rsi, rbx
    rsi = v6151;

    // 0x141ce9e7c: mov rsi, r12
    rsi = v5457;

    // 0x141ce9e7f: mov r11, qword ptr [rbp - 0xf8]
    r11 = v2825;

    // 0x141ce9e86: sub rsi, r11
    rsi = t38;

    // 0x141ce9e89: sub rsi, rax
    rsi = t39;

    // 0x141ce9e96: add rdx, rsi
    rdx = t40;

    // 0x141ce9ea6: sub r10, rsi
    r10 = t41;

    // 0x141ce9eb3: add rdi, r10
    rdi = t42;

    // 0x141ce9eb6: mov r10, qword ptr [rbp - 0xa0]
    r10 = v2874;

    // 0x141ce9ec4: sub rsi, rdx
    rsi = v6261;

    // 0x141ce9ed4: imul rdi, rbx
    rdi = v6247;

    // 0x141ce9ed8: add r8, rdi
    r8 = t43;

    // 0x141ce9edb: add rax, r11
    rax = t44;

    // 0x141ce9ede: add rax, rdx
    rax = v6299;

    // 0x141ce9ee5: add rax, r8
    rax = v6307;

    // 0x141ce9eff: mov rdi, r14
    rdi = v5113;

    // 0x141ce9f13: mov r11, qword ptr [rbp - 0xe8]
    r11 = v5325;

    // 0x141ce9f3a: mov rdx, r15
    rdx = v6049;

    // 0x141ce9f43: mov rsi, rdx
    rsi = v6419;

    // 0x141ce9f53: imul rdx, rbx
    rdx = v6431;

    // 0x141ce9f5e: sub rcx, rax
    rcx = v6447;

    // 0x141ce9f74: add r14, rax
    r14 = v6481;

    // 0x141ce9f7b: add r14, rsi
    r14 = v6489;

    // 0x141ce9f83: mov r15, qword ptr [rbp - 0x98]
    r15 = v3840;

    // 0x141ce9f8a: mov rcx, r15
    rcx = v6511;

    // 0x141ce9f9e: mov rax, r11
    rax = v6536;

    // 0x141ce9fb7: mov rdx, rsi
    rdx = v6564;

    // 0x141ce9fbe: add rdx, rdi
    rdx = v6549;

    // 0x141ce9fc1: mov r9, rdx
    r9 = v6577;

    // 0x141ce9fc4: add rdx, rax
    rdx = v6542;

    // 0x141ce9fc7: mov rax, qword ptr [rbp - 0x68]
    rax = v5444;

    // 0x141ce9fd7: mov rcx, qword ptr [rbp - 0x48]
    rcx = v5050;

    // 0x141ce9fdb: mov rdi, qword ptr [rbp - 0x100]
    rdi = v5405;

    // 0x141ce9ffb: sub rax, rdi
    rax = t45;

    // 0x141cea005: add r8, rax
    r8 = t46;

    // 0x141cea050: mov r9, rdx
    r9 = v6587;

    // 0x141cea060: mov rdi, rdx
    rdi = v6587;

    // 0x141cea098: mov rax, qword ptr [rbp - 0x98]
    rax = v3840;

    // 0x141cea0ce: mov r11, r13
    r11 = v6695;

    // 0x141cea0d7: mov rax, qword ptr [rbp - 0x40]
    rax = v6677;

    // 0x141cea12a: mov rdx, qword ptr [rbp - 0x10]
    rdx = v6319;

    // 0x141cea167: mov r10, qword ptr [rbp - 0x58]
    r10 = v2827;

    // 0x141cea18a: add rcx, rdx
    rcx = v7205;

    // 0x141cea1a5: mov r8, qword ptr [rbp - 0xe0]
    r8 = v5366;

    // 0x141cea1ac: mov rax, r8
    rax = v7287;

    // 0x141cea1af: xor rax, rdx
    rax = t47;

    // 0x141cea1b2: imul rax, rdx
    rax = t48;

    // 0x141cea1b6: mov rcx, rax
    rcx = v7298;

    // 0x141cea1b9: shr rcx, 0x3c
    rcx = t49;

    // 0x141cea1bd: mov rsi, rax
    rsi = v7298;

    // 0x141cea1c0: shr rsi, 0x20
    rsi = t50;

    // 0x141cea1c4: shr rsi, cl
    rsi = t51;

    // 0x141cea1c7: xor rsi, rax
    rsi = t52;

    // 0x141cea1ca: mov r9, rsi
    r9 = v7327;

    // 0x141cea1d7: mov rdi, r8
    rdi = v7287;

    // 0x141cea1da: xor rdi, rsi
    rdi = t53;

    // 0x141cea1dd: imul rdi, rsi
    rdi = t54;

    // 0x141cea1e1: mov rcx, rdi
    rcx = v7347;

    // 0x141cea1e4: shr rcx, 0x3c
    rcx = t55;

    // 0x141cea1e8: mov rax, rdi
    rax = v7347;

    // 0x141cea1eb: shr rax, 0x20
    rax = t56;

    // 0x141cea1ef: shr rax, cl
    rax = t57;

    // 0x141cea1f2: imul r9, rdx
    r9 = t58;

    // 0x141cea1f6: xor rax, rdi
    rax = t59;

    // 0x141cea1f9: imul rax, rsi
    rax = t60;

    // 0x141cea207: mov rsi, r8
    rsi = v7287;

    // 0x141cea20a: mov r11, r8
    r11 = v7287;

    // 0x141cea20d: xor rsi, rdx
    rsi = t61;

    // 0x141cea210: imul rsi, rdx
    rsi = t62;

    // 0x141cea214: mov rcx, rsi
    rcx = v7404;

    // 0x141cea217: shr rcx, 0x3c
    rcx = t63;

    // 0x141cea21b: mov r8, rsi
    r8 = v7404;

    // 0x141cea21e: shr r8, 0x20
    r8 = t64;

    // 0x141cea222: shr r8, cl
    r8 = t65;

    // 0x141cea225: xor r8, rsi
    r8 = t66;

    // 0x141cea228: imul r8, rdx
    r8 = t67;

    // 0x141cea22c: xor r8, rax
    r8 = t68;

    // 0x141cea239: xor rdi, r8
    rdi = t69;

    // 0x141cea246: mov rsi, r11
    rsi = v7395;

    // 0x141cea249: xor rsi, rdx
    rsi = t70;

    // 0x141cea24c: imul rsi, rdx
    rsi = t71;

    // 0x141cea250: mov rcx, rsi
    rcx = v7471;

    // 0x141cea253: shr rcx, 0x3c
    rcx = t72;

    // 0x141cea257: mov r8, rsi
    r8 = v7471;

    // 0x141cea25a: shr r8, 0x20
    r8 = t73;

    // 0x141cea25e: shr r8, cl
    r8 = t74;

    // 0x141cea261: xor r8, rsi
    r8 = t75;

    // 0x141cea264: imul r8, rdx
    r8 = t76;

    // 0x141cea268: xor r8, rax
    r8 = t77;

    // 0x141cea275: xor rcx, r8
    rcx = t78;

    // 0x141cea278: xor r9, rax
    r9 = t79;

    // 0x141cea28c: add rsi, r9
    rsi = t80;

    // 0x141cea291: or rcx, rdi
    rcx = t81;

    // 0x141cea294: sete dl
    rdx = t82;

    // 0x141cea2a1: mov r8, r11
    r8 = v7395;

    // 0x141cea2a4: xor r8, rdi
    r8 = t83;

    // 0x141cea2a7: imul r8, rdi
    r8 = t84;

    // 0x141cea2ab: mov rcx, r8
    rcx = v7582;

    // 0x141cea2ae: shr rcx, 0x3c
    rcx = t85;

    // 0x141cea2b2: mov r9, r8
    r9 = v7582;

    // 0x141cea2b5: shr r9, 0x20
    r9 = t86;

    // 0x141cea2b9: shr r9, cl
    r9 = t87;

    // 0x141cea2bc: xor r9, r8
    r9 = t88;

    // 0x141cea2bf: imul r9, rdi
    r9 = t89;

    // 0x141cea2c3: xor r9, rax
    r9 = t90;

    // 0x141cea2d8: sete al
    rax = t91;

    // 0x141cea2db: and eax, edx
    rax = t92;

    // 0x141cea2e1: imul rsi, rax
    rsi = t93;

    // 0x141cea2e8: mov rdi, qword ptr [rbp - 0xa0]
    rdi = v2874;

    // 0x141cea2ff: sub rax, rsi
    rax = t94;

    // 0x141cea306: mov r14, qword ptr [rbp - 0x118]
    r14 = v3314;

    // 0x141cea34f: mov r15, r14
    r15 = v7702;

    // 0x141cea359: mov rcx, r15
    rcx = v7813;

    // 0x141cea360: mov r9, r15
    r9 = v7813;

    // 0x141cea367: shr r9, cl
    r9 = v7828;

    // 0x141cea374: mov r13, r14
    r13 = v7702;

    // 0x141cea37e: mov rcx, r13
    rcx = v7853;

    // 0x141cea385: mov r8, r13
    r8 = v7853;

    // 0x141cea3b7: mov r15, r14
    r15 = v7702;

    // 0x141cea3c1: mov rcx, r15
    rcx = v7931;

    // 0x141cea3c8: mov r12, r15
    r12 = v7931;

    // 0x141cea3f3: mov r12, r14
    r12 = v7702;

    // 0x141cea3fd: mov rcx, r12
    rcx = v7998;

    // 0x141cea404: mov r13, r12
    r13 = v7998;

    // 0x141cea43b: add rax, rsi
    rax = v7662;

    // 0x141cea44e: mov r10, rdx
    r10 = v8123;

    // 0x141cea45b: mov rsi, qword ptr [rbp - 0x98]
    rsi = v3840;

    // 0x141cea462: xor rsi, rdx
    rsi = v8132;

    // 0x141cea469: mov rcx, rsi
    rcx = v8143;

    // 0x141cea470: mov r15, rsi
    r15 = v8143;

    // 0x141cea488: mov rsi, r15
    rsi = v8183;

    // 0x141cea4a6: sub rdx, rax
    rdx = t95;

    // 0x141cea4b4: sub rsi, rax
    rsi = t96;

    // 0x141cea4b7: sub rsi, rdx
    rsi = v8244;

    // 0x141cea4c4: mov r9, qword ptr [rbp - 0x90]
    r9 = v2887;

    // 0x141cea4d2: mov rcx, r9
    rcx = v8271;

    // 0x141cea4d9: mov rbx, r9
    rbx = v8271;

    // 0x141cea4ed: add rcx, rsi
    rcx = t97;

    // 0x141cea509: mov rdi, r10
    rdi = v8130;

    // 0x141cea510: mov r8, rbx
    r8 = v8321;

    // 0x141cea513: sub r8, rax
    r8 = t98;

    // 0x141cea516: sub r8, rdx
    r8 = v8358;

    // 0x141cea519: sub r8, rcx
    r8 = v8366;

    // 0x141cea526: add rsi, r8
    rsi = t99;

    // 0x141cea529: add rcx, rdx
    rcx = v8229;

    // 0x141cea52c: mov r10, qword ptr [rbp - 0x48]
    r10 = v5050;

    // 0x141cea534: mov r9, qword ptr [rbp - 0x28]
    r9 = v5115;

    // 0x141cea538: or r9, qword ptr [rbp - 0x50]
    r9 = v4482;

    // 0x141cea53c: lea rdx, [rax + rcx]
    rdx = v8095;

    // 0x141cea540: add rdx, rsi
    rdx = v8415;

    // 0x141cea54d: sub r8, rdx
    r8 = t100;

    // 0x141cea554: mov r12, r9
    r12 = v8408;

    // 0x141cea557: add rdx, r8
    rdx = v8417;

    // 0x141cea564: sub r9, rdx
    r9 = t101;

    // 0x141cea567: add rax, qword ptr [rbp - 0x128]
    rax = t102;

    // 0x141cea56e: add rax, rcx
    rax = v8459;

    // 0x141cea571: add rax, rsi
    rax = v8467;

    // 0x141cea574: add rax, r8
    rax = v8475;

    // 0x141cea581: add r13, rax
    r13 = t103;

    // 0x141cea584: mov rbx, qword ptr [rbp - 0xc8]
    rbx = v5137;

    // 0x141cea58f: add r13, r9
    r13 = v8493;

    // 0x141cea592: mov rcx, qword ptr [rbp - 0x160]
    rcx = v5299;

    // 0x141cea599: mov rsi, qword ptr [rbp - 0x10]
    rsi = v7152;

    // 0x141cea59d: sub rcx, rsi
    rcx = v8515;

    // 0x141cea5a0: mov r15, qword ptr [rbp - 0x20]
    r15 = v7644;

    // 0x141cea5a4: or r15, qword ptr [rbp - 0x18]
    r15 = v8527;

    // 0x141cea5a8: mov rax, r10
    rax = v8400;

    // 0x141cea5ab: or rax, rdi
    rax = v8343;

    // 0x141cea5b5: or rax, r15
    rax = v8529;

    // 0x141cea5b8: or rax, r11
    rax = v8556;

    // 0x141cea5bb: imul rax, rcx
    rax = t104;

    // 0x141cea5bf: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v5431;

    // 0x141cea5c6: mov rcx, rdx
    rcx = v8574;

    // 0x141cea5db: add rax, rsi
    rax = v8570;

    // 0x141cea5de: mov r10, rsi
    r10 = v8517;

    // 0x141cea5e1: mov rcx, qword ptr [rbp - 0x58]
    rcx = v2827;

    // 0x141cea5eb: mov rdi, qword ptr [rbp - 0x150]
    rdi = v6342;

    // 0x141cea5f2: mov rsi, rdi
    rsi = v8618;

    // 0x141cea5f8: sub r8, rax
    r8 = t105;

    // 0x141cea603: sub rsi, rax
    rsi = t106;

    // 0x141cea606: sub rsi, r8
    rsi = v8652;

    // 0x141cea609: add r8, rax
    r8 = v8591;

    // 0x141cea610: add r8, rsi
    r8 = v8668;

    // 0x141cea623: mov rax, qword ptr [rbp - 0x108]
    rax = v5312;

    // 0x141cea62a: sub rcx, rax
    rcx = t107;

    // 0x141cea631: mov rdx, r10
    rdx = v8599;

    // 0x141cea634: sub rdx, rax
    rdx = t108;

    // 0x141cea637: sub rdx, rcx
    rdx = v8712;

    // 0x141cea63a: add rcx, rax
    rcx = v8696;

    // 0x141cea63d: mov rax, rbx
    rax = v8501;

    // 0x141cea644: add rdx, rcx
    rdx = v8728;

    // 0x141cea64b: mov cl, byte ptr [rbp - 3]
    rcx = t109;

    // 0x141cea64e: and cl, byte ptr [rbp - 2]
    rcx = t109;

    // 0x141cea651: and cl, byte ptr [rbp - 4]
    rcx = t109;

    // 0x141cea654: or cl, byte ptr [rbp - 1]
    rcx = t110;

    // 0x141cea657: and cl, byte ptr [rbp - 0x70]
    rcx = t110;

    // 0x141cea66d: imul rax, rcx
    rax = v8811;

    // 0x141cea67e: imul r11, qword ptr [rbp - 0xe8]
    r11 = v5325;

    // 0x141cea686: mov rax, rdi
    rax = v8618;

    // 0x141cea689: mov rcx, rdi
    rcx = v8618;

    // 0x141cea6f6: mov rax, qword ptr [rbp - 0x110]
    rax = v2673;

    // 0x141cea704: mov rcx, qword ptr [rbp - 0x10]
    rcx = v8742;

    // 0x141cea70c: mov rcx, qword ptr [rbp - 0x170]
    rcx = v5254;

    // 0x141cea722: mov r13, rax
    r13 = v9013;

    // 0x141cea73d: mov rdx, qword ptr [rbp - 0x178]
    rdx = v5340;

    // 0x141cea744: sub rax, rdx
    rax = t111;

    // 0x141cea747: add rax, rcx
    rax = v9112;

    // 0x141cea74a: mov r8, qword ptr [rbp - 0xc8]
    r8 = v5137;

    // 0x141cea755: add rax, rdx
    rax = v9110;

    // 0x141cea75f: mov rax, qword ptr [rbp - 0x98]
    rax = v3840;

    // 0x141cea766: mov rcx, qword ptr [rbp - 0x148]
    rcx = v7205;

    // 0x141cea770: imul rax, r15
    rax = t112;

    // 0x141cea774: add rax, rcx
    rax = t113;

    // 0x141cea777: sub r14, rax
    r14 = t114;

    // 0x141cea782: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v5431;

    // 0x141cea789: sub rcx, rax
    rcx = t115;

    // 0x141cea78c: mov rdx, rax
    rdx = v9169;

    // 0x141cea78f: sub rcx, r14
    rcx = v9191;

    // 0x141cea79a: mov rdi, rcx
    rdi = v9209;

    // 0x141cea7a7: mov rsi, qword ptr [rbp - 0x58]
    rsi = v2827;

    // 0x141cea7ae: sub rax, rdx
    rax = t116;

    // 0x141cea7b1: sub rax, r14
    rax = v9226;

    // 0x141cea7b4: sub rax, rcx
    rax = v9234;

    // 0x141cea7c1: add rcx, rax
    rcx = t117;

    // 0x141cea7d1: sub rax, rdx
    rax = t118;

    // 0x141cea7d4: add rdx, r14
    rdx = v9199;

    // 0x141cea7d7: sub rax, r14
    rax = v9269;

    // 0x141cea7da: add rdx, rdi
    rdx = v9277;

    // 0x141cea7dd: sub rax, rdi
    rax = v9285;

    // 0x141cea7e0: mov rdi, qword ptr [rbp - 0x28]
    rdi = v8439;

    // 0x141cea7e8: add rdx, rcx
    rdx = v9293;

    // 0x141cea7eb: sub rax, rcx
    rax = v9301;

    // 0x141cea7f8: add rcx, rax
    rcx = t119;

    // 0x141cea7ff: mov r14, r8
    r14 = v9128;

    // 0x141cea802: add rcx, rdx
    rcx = v9315;

    // 0x141cea80c: mov rax, qword ptr [rbp - 0x188]
    rax = v5269;

    // 0x141cea81a: mov rax, qword ptr [rbp - 0x40]
    rax = v8130;

    // 0x141cea81e: mov rsi, qword ptr [rbp - 0x180]
    rsi = v5353;

    // 0x141cea837: add rcx, rsi
    rcx = v9381;

    // 0x141cea844: imul rdx, rsi
    rdx = t120;

    // 0x141cea856: add rdx, rsi
    rdx = v9403;

    // 0x141cea85e: add rcx, rdx
    rcx = v9393;

    // 0x141cea861: sub rsi, rdx
    rsi = v9409;

    // 0x141cea868: add rsi, rcx
    rsi = v9425;

    // 0x141cea87c: imul rax, qword ptr [rbp - 0x70]
    rax = v9464;

    // 0x141cea88e: mov r15, qword ptr [rbp - 0xf8]
    r15 = v2825;

    // 0x141cea895: imul rcx, r15
    rcx = v9480;

    // 0x141cea8ae: mov rdi, qword ptr [rbp - 0xe0]
    rdi = v5366;

    // 0x141cea8b5: imul rcx, rdi
    rcx = t121;

    // 0x141cea8b9: mov r12, qword ptr [rbp - 0x190]
    r12 = v5189;

    // 0x141cea8c0: imul r12, rdi
    r12 = v9501;

    // 0x141cea8d2: imul rsi, r12
    rsi = t122;

    // 0x141cea8d6: add rsi, rcx
    rsi = t123;

    // 0x141cea8d9: imul rdi, rdx
    rdi = t124;

    // 0x141cea8dd: add rdi, qword ptr [rbp - 0x108]
    rdi = t125;

    // 0x141cea8e4: imul r12, rax
    r12 = t126;

    // 0x141cea8e8: add r12, rdi
    r12 = t127;

    // 0x141cea8ef: add r12, rsi
    r12 = v9521;

    // 0x141cea903: or rdi, qword ptr [rbp - 0x50]
    rdi = v4482;

    // 0x141cea907: mov r11, rdi
    r11 = v9592;

    // 0x141cea90a: mov r10, qword ptr [rbp - 0x198]
    r10 = v5379;

    // 0x141cea91f: mov rax, rdi
    rax = v9603;

    // 0x141cea925: mov rcx, rax
    rcx = v9611;

    // 0x141cea936: add rdx, rax
    rdx = v9620;

    // 0x141cea939: mov r9, qword ptr [rbp - 0x1a0]
    r9 = v5392;

    // 0x141cea948: add r8, rdx
    r8 = v9624;

    // 0x141cea94b: add rcx, r10
    rcx = v9601;

    // 0x141cea969: mov rax, rdi
    rax = v9603;

    // 0x141cea96f: add rdx, rsi
    rdx = v9668;

    // 0x141cea976: add r11, rdx
    r11 = v9681;

    // 0x141cea979: mov rdx, qword ptr [rbp - 0x140]
    rdx = v3802;

    // 0x141cea980: sub rdx, r10
    rdx = v9701;

    // 0x141cea983: mov rsi, qword ptr [rbp - 0x138]
    rsi = v3821;

    // 0x141cea98a: sbb rsi, r9
    rsi = v9711;

    // 0x141cea98d: add rdx, rax
    rdx = v9703;

    // 0x141cea993: mov rax, qword ptr [rbp - 0x1b0]
    rax = v4497;

    // 0x141cea9a2: add rdx, rcx
    rdx = v9650;

    // 0x141cea9cf: add rax, qword ptr [rbp - 0x100]
    rax = v5405;

    // 0x141cea9e8: add rcx, qword ptr [rbp - 0xb0]
    rcx = t128;

    // 0x141cea9f4: add rax, rcx
    rax = v9802;

    // 0x141cea9f7: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v6656;

    // 0x141cea9fe: sub rdx, rcx
    rdx = v9836;

    // 0x141ceaa05: add rdx, rax
    rdx = v9828;

    // 0x141ceaa0f: mov rcx, qword ptr [rbp - 0x1b8]
    rcx = v4621;

    // 0x141ceaa16: mov rdx, qword ptr [rbp - 0x1a8]
    rdx = v5418;

    // 0x141ceaa21: mov rax, qword ptr [rbp - 0x130]
    rax = v4600;

    // 0x141ceaa2b: add rdx, rcx
    rdx = v9873;

    // 0x141ceaa2e: add rdx, qword ptr [rbp - 0x68]
    rdx = v6597;

    // 0x141ceaa4a: mov r11, qword ptr [rbp - 0x58]
    r11 = v2827;

    // 0x141ceaa5b: add rax, r15
    rax = t129;

    // 0x141ceaa5e: add rax, rcx
    rax = t130;

    // 0x141ceaa6b: add rcx, r15
    rcx = t131;

    // 0x141ceaa7b: add rcx, rdx
    rcx = t132;

    // 0x141ceaa83: lea edi, [rax + rsi]
    rdi = t133;

    // 0x141ceaa86: mov r14, qword ptr [rbp - 0x18]
    r14 = v7670;

    // 0x141ceaa8e: mov edx, ecx
    rdx = t134;

    // 0x141ceaa90: sub edx, edi
    rdx = t134;

    // 0x141ceaa92: add edx, esi
    rdx = t135;

    // 0x141ceaa9c: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v2874;

    // 0x141ceaaad: mov r10, qword ptr [rbp - 0x88]
    r10 = v8212;

    // 0x141ceab15: shr rax, 0x20
    rax = t136;

    // 0x141ceab1e: add eax, edx
    rax = t137;

    // 0x141ceab24: shr rcx, 0x20
    rcx = t138;

    // 0x141ceab28: sub ecx, eax
    rcx = t139;

    // 0x141ceab2a: add ecx, edx
    rcx = t140;

    // 0x141ceab30: mov r15, r10
    r15 = v10036;

    // 0x141ceab67: mov r10, qword ptr [rbp - 0x128]
    r10 = v5286;

    // 0x141ceab6e: mov r12, qword ptr [rbp - 0x120]
    r12 = v5338;

    // 0x141ceacbd: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v7527;

    // 0x141ceacc4: mov rdx, qword ptr [rbp - 0x158]
    rdx = v8183;

    // 0x141ceaccb: sub rdx, rcx
    rdx = t141;

    // 0x141ceacd8: add rax, rdx
    rax = t142;

    // 0x141ceacdb: mov r8, qword ptr [rbp - 0x40]
    r8 = v8130;

    // 0x141ceace3: add rcx, r10
    rcx = t143;

    // 0x141ceace6: add rcx, rax
    rcx = v10844;

    // 0x141ceacf3: sub rax, rcx
    rax = t144;

    // 0x141ceacf6: mov rsi, rcx
    rsi = v10852;

    // 0x141cead03: add rcx, rsi
    rcx = t145;

    // 0x141cead06: mov r9, qword ptr [rbp - 0x48]
    r9 = v5050;

    // 0x141cead0e: add rcx, rax
    rcx = v10874;

    // 0x141cead3d: mov rcx, qword ptr [rbp - 0x20]
    rcx = v7644;

    // 0x141cead41: imul rax, rcx
    rax = t146;

    // 0x141cead4f: imul rdx, rcx
    rdx = t147;

    // 0x141cead5d: add rcx, rdx
    rcx = t148;

    // 0x141cead64: sub rdx, rcx
    rdx = v10946;

    // 0x141cead71: add rsi, rdx
    rsi = t149;

    // 0x141cead78: sub rdx, rsi
    rdx = v10964;

    // 0x141cead85: add rdi, rdx
    rdi = t150;

    // 0x141cead8c: sub rdx, rdi
    rdx = v10986;

    // 0x141cead99: add r8, rdx
    r8 = t151;

    // 0x141ceada0: sub rdx, r8
    rdx = v11008;

    // 0x141ceadad: add r9, rdx
    r9 = t152;

    // 0x141ceadb5: sub rdx, r9
    rdx = v11030;

    // 0x141ceadc2: add r10, rdx
    r10 = t153;

    // 0x141ceadcd: add rax, r12
    rax = t154;

    // 0x141ceadd0: add rax, rcx
    rax = v11074;

    // 0x141ceadd3: add rax, rsi
    rax = v11082;

    // 0x141ceadd6: add rax, rdi
    rax = v11090;

    // 0x141ceadd9: add rax, r8
    rax = v11098;

    // 0x141ceaddc: add rax, r9
    rax = v11106;

    // 0x141ceaddf: add rax, r10
    rax = v11114;

    // 0x141ceade2: add rax, qword ptr [r13]
    rax = t155;

    // 0x141ceadf0: add rcx, rax
    rcx = t156;

    // 0x141ceadf3: mov r12, r13
    r12 = v9082;

    // 0x141ceadfd: pop rbp
    rbp = v2057;

    // 0x1403c640a: mov rsp, r12
    rsp = v11148;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v8680;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v9037;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v9050;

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
    r9 = v9134;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v9347;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v9366;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v9445;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v9482;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v9557;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v9850;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1403c641a: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t157;
    *(uint8_t*)0x7fff001fee4e = t158;
    *(uint8_t*)0x7fff001fee4d = t159;
    *(uint8_t*)0x7fff001fee4c = t160;
    *(uint8_t*)0x7fff001fee4b = t161;
    *(uint8_t*)0x7fff001fee4a = t162;
    *(uint8_t*)0x7fff001fee49 = t163;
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
    *(uint8_t*)0x7fff001fee77 = t164;
    *(uint8_t*)0x7fff001fee76 = t165;
    *(uint8_t*)0x7fff001fee75 = t166;
    *(uint8_t*)0x7fff001fee74 = t167;
    *(uint8_t*)0x7fff001fee73 = t168;
    *(uint8_t*)0x7fff001fee72 = t169;
    *(uint8_t*)0x7fff001fee71 = t170;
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
    *(uint8_t*)0x7fff001fee97 = t171;
    *(uint8_t*)0x7fff001fee96 = t172;
    *(uint8_t*)0x7fff001fee95 = t173;
    *(uint8_t*)0x7fff001fee94 = t174;
    *(uint8_t*)0x7fff001fee93 = t175;
    *(uint8_t*)0x7fff001fee92 = t176;
    *(uint8_t*)0x7fff001fee91 = t177;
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
    *(uint8_t*)0x7fff001feecf = t178;
    *(uint8_t*)0x7fff001feece = t179;
    *(uint8_t*)0x7fff001feecd = t180;
    *(uint8_t*)0x7fff001feecc = t181;
    *(uint8_t*)0x7fff001feecb = t182;
    *(uint8_t*)0x7fff001feeca = t183;
    *(uint8_t*)0x7fff001feec9 = t184;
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
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t185;
    *(uint8_t*)0x7fff001fee26 = t186;
    *(uint8_t*)0x7fff001fee25 = t187;
    *(uint8_t*)0x7fff001fee24 = t188;
    *(uint8_t*)0x7fff001fee23 = t189;
    *(uint8_t*)0x7fff001fee22 = t190;
    *(uint8_t*)0x7fff001fee21 = t191;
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
    *(uint8_t*)0x7fff001fef2f = t192;
    *(uint8_t*)0x7fff001fef2e = t193;
    *(uint8_t*)0x7fff001fef2d = t194;
    *(uint8_t*)0x7fff001fef2c = t195;
    *(uint8_t*)0x7fff001fef2b = t196;
    *(uint8_t*)0x7fff001fef2a = t197;
    *(uint8_t*)0x7fff001fef29 = t198;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t199;
    *(uint8_t*)0x7fff001fef3e = t200;
    *(uint8_t*)0x7fff001fef3d = t201;
    *(uint8_t*)0x7fff001fef3c = t202;
    *(uint8_t*)0x7fff001fef3b = t203;
    *(uint8_t*)0x7fff001fef3a = t204;
    *(uint8_t*)0x7fff001fef39 = t205;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t206;
    *(uint8_t*)0x7fff001fef46 = t207;
    *(uint8_t*)0x7fff001fef45 = t208;
    *(uint8_t*)0x7fff001fef44 = t209;
    *(uint8_t*)0x7fff001fef43 = t210;
    *(uint8_t*)0x7fff001fef42 = t211;
    *(uint8_t*)0x7fff001fef41 = t212;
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
    *(uint8_t*)0x7fff001fef67 = t213;
    *(uint8_t*)0x7fff001fef66 = t214;
    *(uint8_t*)0x7fff001fef65 = t215;
    *(uint8_t*)0x7fff001fef64 = t216;
    *(uint8_t*)0x7fff001fef63 = t217;
    *(uint8_t*)0x7fff001fef62 = t218;
    *(uint8_t*)0x7fff001fef61 = t219;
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
    *(uint8_t*)0x7fff001fef97 = t220;
    *(uint8_t*)0x7fff001fef96 = t221;
    *(uint8_t*)0x7fff001fef95 = t222;
    *(uint8_t*)0x7fff001fef94 = t223;
    *(uint8_t*)0x7fff001fef93 = t224;
    *(uint8_t*)0x7fff001fef92 = t225;
    *(uint8_t*)0x7fff001fef91 = t226;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t227;
    *(uint8_t*)0x7fff001fef9e = t228;
    *(uint8_t*)0x7fff001fef9d = t229;
    *(uint8_t*)0x7fff001fef9c = t230;
    *(uint8_t*)0x7fff001fef9b = t231;
    *(uint8_t*)0x7fff001fef9a = t232;
    *(uint8_t*)0x7fff001fef99 = t233;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t234;
    *(uint8_t*)0x7fff001fefb6 = t235;
    *(uint8_t*)0x7fff001fefb5 = t236;
    *(uint8_t*)0x7fff001fefb4 = t237;
    *(uint8_t*)0x7fff001fefb3 = t238;
    *(uint8_t*)0x7fff001fefb2 = t239;
    *(uint8_t*)0x7fff001fefb1 = t240;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14038d15a: movups xmmword ptr [rsp + 0x180], xmm1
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

    // 0x1403a55b7: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141aa1148: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141aa1162: mov qword ptr [r12 + 0x19c], rdx
    *(uint64_t*)0x7fff001fefdc = v2736;

    // 0x141aa1174: mov qword ptr [r12 + 0x1a4], rdx
    *(uint64_t*)0x7fff001fefe4 = v2749;

    // 0x141aa1189: mov qword ptr [r12 + 0x1ac], rdx
    *(uint64_t*)0x7fff001fefec = v2764;

    // 0x141ce9337: push rbp
    *(uint8_t*)0x7fff001fee37 = t213;
    *(uint8_t*)0x7fff001fee36 = t214;
    *(uint8_t*)0x7fff001fee35 = t215;
    *(uint8_t*)0x7fff001fee34 = t216;
    *(uint8_t*)0x7fff001fee33 = t217;
    *(uint8_t*)0x7fff001fee32 = t218;
    *(uint8_t*)0x7fff001fee31 = t219;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141ce935c: cmp rcx, rax
    *(bytes<0>*)<sym> = 0xfb79a6f7cbf2ddb1;

    // 0x141ce936d: cmp rcx, rax
    *(bytes<0>*)<sym> = 0xe265f9db3f264a09;

    // 0x141ce9370: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x141ce9380: cmp rcx, rax
    *(bytes<0>*)<sym> = 0xfb79a6f7cbf2ddb2;

    // 0x141ce9386: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v2874;

    // 0x141ce9395: mov qword ptr [rbp - 0x90], rdi
    *(uint64_t*)0x7fff001feda0 = v2887;

    // 0x141ce93a8: cmp rcx, rax
    *(bytes<0>*)<sym> = 0xe265f9db3f264a0a;

    // 0x141ce93ab: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0x24;
    *(uint8_t*)0x7fff001fedde = 0x29;
    *(uint8_t*)0x7fff001feddd = 0x59;
    *(uint8_t*)0x7fff001feddc = 0x11;
    *(uint8_t*)0x7fff001feddb = 0xfd;
    *(uint8_t*)0x7fff001fedda = 0x80;
    *(uint8_t*)0x7fff001fedd9 = 0x21;
    *(uint64_t*)0x7fff001fedd8 = v2827;

    // 0x141ce93b2: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v2928;

    // 0x141ce93cd: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = t241;
    *(uint8_t*)0x7fff001fedf6 = t242;
    *(uint8_t*)0x7fff001fedf5 = t243;
    *(uint8_t*)0x7fff001fedf4 = t244;
    *(uint8_t*)0x7fff001fedf3 = t245;
    *(uint8_t*)0x7fff001fedf2 = t246;
    *(uint8_t*)0x7fff001fedf1 = t247;
    *(uint64_t*)0x7fff001fedf0 = v2952;

    // 0x141ce93d1: mov qword ptr [rbp - 0xf8], r14
    *(uint8_t*)0x7fff001fed3f = t248;
    *(uint8_t*)0x7fff001fed3e = t249;
    *(uint8_t*)0x7fff001fed3d = t250;
    *(uint8_t*)0x7fff001fed3c = t251;
    *(uint8_t*)0x7fff001fed3b = t252;
    *(uint8_t*)0x7fff001fed3a = t253;
    *(uint8_t*)0x7fff001fed39 = t254;
    *(uint64_t*)0x7fff001fed38 = v2825;

    // 0x141ce9456: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v3113;

    // 0x141ce9499: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v3193;

    // 0x141ce94dc: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v3273;

    // 0x141ce94ea: mov qword ptr [rbp - 0x18], r14
    *(uint8_t*)0x7fff001fee1f = t255;
    *(uint8_t*)0x7fff001fee1e = t256;
    *(uint8_t*)0x7fff001fee1d = t257;
    *(uint8_t*)0x7fff001fee1c = t258;
    *(uint8_t*)0x7fff001fee1b = t259;
    *(uint8_t*)0x7fff001fee1a = t260;
    *(uint8_t*)0x7fff001fee19 = t261;
    *(uint64_t*)0x7fff001fee18 = v3295;

    // 0x141ce94f6: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0xf4;
    *(uint8_t*)0x7fff001fed1a = 0xbe;
    *(uint8_t*)0x7fff001fed19 = 0x3d;
    *(uint64_t*)0x7fff001fed18 = v3314;

    // 0x141ce9503: mov qword ptr [rbp - 0x70], rax
    *(uint64_t*)0x7fff001fedc0 = v3334;

    // 0x141ce9586: mov dword ptr [rbp - 0xb0], ecx
    *(uint32_t*)0x7fff001fed80 = 0x0;

    // 0x141ce95cd: mov dword ptr [rbp - 0x10], ecx
    *(uint32_t*)0x7fff001fee20 = 0x0;

    // 0x141ce95ee: mov qword ptr [rbp - 0x110], r12
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x7f;
    *(uint8_t*)0x7fff001fed24 = 0xff;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x1f;
    *(uint8_t*)0x7fff001fed21 = 0xee;
    *(uint64_t*)0x7fff001fed20 = v2673;

    // 0x141ce961e: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v3690;

    // 0x141ce9632: mov qword ptr [rbp - 0xc0], rcx
    *(uint64_t*)0x7fff001fed70 = v3721;

    // 0x141ce9656: mov qword ptr [rbp - 0xb8], rax
    *(uint64_t*)0x7fff001fed78 = v3769;

    // 0x141ce967a: mov qword ptr [rbp - 0x140], rdx
    *(uint8_t*)0x7fff001fecf7 = 0x4c;
    *(uint8_t*)0x7fff001fecf6 = 0x7;
    *(uint8_t*)0x7fff001fecf5 = 0x90;
    *(uint8_t*)0x7fff001fecf4 = 0x71;
    *(uint8_t*)0x7fff001fecf3 = 0x1e;
    *(uint8_t*)0x7fff001fecf2 = 0x87;
    *(uint8_t*)0x7fff001fecf1 = 0x90;
    *(uint64_t*)0x7fff001fecf0 = v3802;

    // 0x141ce9685: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v3821;

    // 0x141ce96f8: mov qword ptr [rbp - 0x98], rdx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v3840;

    // 0x141ce97af: mov qword ptr [rbp - 0x1c0], r11
    *(uint8_t*)0x7fff001fec77 = 0x0;
    *(uint8_t*)0x7fff001fec76 = 0x0;
    *(uint8_t*)0x7fff001fec75 = 0x0;
    *(uint8_t*)0x7fff001fec74 = 0x0;
    *(uint8_t*)0x7fff001fec73 = 0x31;
    *(uint8_t*)0x7fff001fec72 = 0x20;
    *(uint8_t*)0x7fff001fec71 = 0x68;
    *(uint64_t*)0x7fff001fec70 = v3000;

    // 0x141ce9807: mov qword ptr [rbp - 0x88], r8
    *(uint64_t*)0x7fff001feda8 = v3929;

    // 0x141ce982e: cmp rax, rdx
    *(bytes<0>*)<sym> = 0x991420640981a064;

    // 0x141ce9835: mov dword ptr [rbp - 0x30], r9d
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint8_t*)0x7fff001fee00 = 0x1;
    *(uint32_t*)0x7fff001fee00 = 0x1;

    // 0x141ce983d: mov byte ptr [rbp - 4], r8b
    *(uint8_t*)0x7fff001fee2c = 0x0;

    // 0x141ce984d: cmp rbx, rax
    *(bytes<0>*)<sym> = 0xcd53d44d423cf6c9;

    // 0x141ce9853: mov dword ptr [rbp - 0x34], edx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x1;
    *(uint32_t*)0x7fff001fedfc = 0x1;

    // 0x141ce985a: mov byte ptr [rbp - 3], r15b
    *(uint8_t*)0x7fff001fee2d = 0x0;

    // 0x141ce986a: cmp rsi, rax
    *(bytes<0>*)<sym> = 0xf01f19c2df0c8121;

    // 0x141ce9870: mov dword ptr [rbp - 0x2c], edx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x1;
    *(uint32_t*)0x7fff001fee04 = 0x1;

    // 0x141ce9876: mov byte ptr [rbp - 2], bl
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x141ce98a9: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v4482;

    // 0x141ce98b5: mov qword ptr [rbp - 0x1b0], rax
    *(uint8_t*)0x7fff001fec87 = 0x0;
    *(uint8_t*)0x7fff001fec86 = 0x0;
    *(uint8_t*)0x7fff001fec85 = 0x0;
    *(uint8_t*)0x7fff001fec84 = 0x0;
    *(uint8_t*)0x7fff001fec83 = 0x0;
    *(uint8_t*)0x7fff001fec82 = 0x0;
    *(uint8_t*)0x7fff001fec81 = 0x0;
    *(uint64_t*)0x7fff001fec80 = v4497;

    // 0x141ce98c5: mov qword ptr [rbp - 0x70], rdx
    *(uint64_t*)0x7fff001fedc0 = v4521;

    // 0x141ce9906: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v4600;

    // 0x141ce991a: mov qword ptr [rbp - 0x1b8], rax
    *(uint8_t*)0x7fff001fec7f = 0x0;
    *(uint8_t*)0x7fff001fec7e = 0x0;
    *(uint8_t*)0x7fff001fec7d = 0x0;
    *(uint8_t*)0x7fff001fec7c = 0x0;
    *(uint8_t*)0x7fff001fec7b = 0x0;
    *(uint8_t*)0x7fff001fec7a = 0x0;
    *(uint8_t*)0x7fff001fec79 = 0x0;
    *(uint64_t*)0x7fff001fec78 = v4621;

    // 0x141ce9933: mov dword ptr [rbp - 0x7c], ecx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint32_t*)0x7fff001fedb4 = 0x0;

    // 0x141ce9948: mov dword ptr [rbp - 0x78], ecx
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint8_t*)0x7fff001fedb8 = 0x0;
    *(uint32_t*)0x7fff001fedb8 = 0x0;

    // 0x141ce995d: mov dword ptr [rbp - 0x74], ecx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint32_t*)0x7fff001fedbc = 0x0;

    // 0x141ce99d2: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x57ec9346c043b734;

    // 0x141ce99dc: mov dword ptr [rbp - 0xd4], r8d
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint32_t*)0x7fff001fed5c = 0x0;

    // 0x141ce9a1b: mov qword ptr [rbp - 0xa8], rbx
    *(uint64_t*)0x7fff001fed88 = v4817;

    // 0x141ce9a2f: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x7521ce36d77a48ea;

    // 0x141ce9a39: mov dword ptr [rbp - 0xd0], r8d
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint8_t*)0x7fff001fed60 = 0x0;
    *(uint32_t*)0x7fff001fed60 = 0x0;

    // 0x141ce9a79: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x6683795b6f9214fd;

    // 0x141ce9a86: mov dword ptr [rbp - 0xcc], r8d
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint32_t*)0x7fff001fed64 = 0x0;

    // 0x141ce9a98: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v5050;

    // 0x141ce9ac2: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v5115;

    // 0x141ce9acd: mov qword ptr [rbp - 0xc8], rdi
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v5137;

    // 0x141ce9aeb: mov qword ptr [rbp - 0x190], rax
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint64_t*)0x7fff001feca0 = v5189;

    // 0x141ce9b4a: mov qword ptr [rbp - 0x170], rsi
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x60;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x4;
    *(uint64_t*)0x7fff001fecc0 = v5254;

    // 0x141ce9b59: mov qword ptr [rbp - 0x188], rdx
    *(uint8_t*)0x7fff001fecaf = t262;
    *(uint8_t*)0x7fff001fecae = t263;
    *(uint8_t*)0x7fff001fecad = t264;
    *(uint8_t*)0x7fff001fecac = t265;
    *(uint8_t*)0x7fff001fecab = t266;
    *(uint8_t*)0x7fff001fecaa = t267;
    *(uint8_t*)0x7fff001feca9 = t268;
    *(uint64_t*)0x7fff001feca8 = v5269;

    // 0x141ce9b66: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = 0x6c;
    *(uint8_t*)0x7fff001fed0e = 0xe8;
    *(uint8_t*)0x7fff001fed0d = 0xc9;
    *(uint8_t*)0x7fff001fed0c = 0x62;
    *(uint8_t*)0x7fff001fed0b = 0x50;
    *(uint8_t*)0x7fff001fed0a = 0xa3;
    *(uint8_t*)0x7fff001fed09 = 0x70;
    *(uint64_t*)0x7fff001fed08 = v5286;

    // 0x141ce9b71: mov qword ptr [rbp - 0x160], rcx
    *(uint8_t*)0x7fff001fecd7 = t269;
    *(uint8_t*)0x7fff001fecd6 = t270;
    *(uint8_t*)0x7fff001fecd5 = t271;
    *(uint8_t*)0x7fff001fecd4 = t272;
    *(uint8_t*)0x7fff001fecd3 = t273;
    *(uint8_t*)0x7fff001fecd2 = t274;
    *(uint8_t*)0x7fff001fecd1 = t275;
    *(uint64_t*)0x7fff001fecd0 = v5299;

    // 0x141ce9b7c: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = t276;
    *(uint8_t*)0x7fff001fed2e = t277;
    *(uint8_t*)0x7fff001fed2d = t278;
    *(uint8_t*)0x7fff001fed2c = t279;
    *(uint8_t*)0x7fff001fed2b = t280;
    *(uint8_t*)0x7fff001fed2a = t281;
    *(uint8_t*)0x7fff001fed29 = t282;
    *(uint64_t*)0x7fff001fed28 = v5312;

    // 0x141ce9b8a: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x7f;
    *(uint8_t*)0x7fff001fed4c = 0xff;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x1f;
    *(uint8_t*)0x7fff001fed49 = 0xf0;
    *(uint64_t*)0x7fff001fed48 = v5325;

    // 0x141ce9b9f: mov qword ptr [rbp - 0x178], rcx
    *(uint8_t*)0x7fff001fecbf = t283;
    *(uint8_t*)0x7fff001fecbe = t284;
    *(uint8_t*)0x7fff001fecbd = t285;
    *(uint8_t*)0x7fff001fecbc = t286;
    *(uint8_t*)0x7fff001fecbb = t287;
    *(uint8_t*)0x7fff001fecba = t288;
    *(uint8_t*)0x7fff001fecb9 = t289;
    *(uint64_t*)0x7fff001fecb8 = v5340;

    // 0x141ce9bad: mov qword ptr [rbp - 0x180], rcx
    *(uint8_t*)0x7fff001fecb7 = t290;
    *(uint8_t*)0x7fff001fecb6 = t291;
    *(uint8_t*)0x7fff001fecb5 = t292;
    *(uint8_t*)0x7fff001fecb4 = t293;
    *(uint8_t*)0x7fff001fecb3 = t294;
    *(uint8_t*)0x7fff001fecb2 = t295;
    *(uint8_t*)0x7fff001fecb1 = t296;
    *(uint64_t*)0x7fff001fecb0 = v5353;

    // 0x141ce9bbb: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = t297;
    *(uint8_t*)0x7fff001fed56 = t298;
    *(uint8_t*)0x7fff001fed55 = t299;
    *(uint8_t*)0x7fff001fed54 = t300;
    *(uint8_t*)0x7fff001fed53 = t301;
    *(uint8_t*)0x7fff001fed52 = t302;
    *(uint8_t*)0x7fff001fed51 = t303;
    *(uint64_t*)0x7fff001fed50 = v5366;

    // 0x141ce9bc9: mov qword ptr [rbp - 0x198], rcx
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x0;
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x0;
    *(uint64_t*)0x7fff001fec98 = v5379;

    // 0x141ce9bd7: mov qword ptr [rbp - 0x1a0], rcx
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x0;
    *(uint8_t*)0x7fff001fec94 = 0x0;
    *(uint8_t*)0x7fff001fec93 = 0x0;
    *(uint8_t*)0x7fff001fec92 = 0x0;
    *(uint8_t*)0x7fff001fec91 = 0x0;
    *(uint64_t*)0x7fff001fec90 = v5392;

    // 0x141ce9be5: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = t304;
    *(uint8_t*)0x7fff001fed36 = t305;
    *(uint8_t*)0x7fff001fed35 = t306;
    *(uint8_t*)0x7fff001fed34 = t307;
    *(uint8_t*)0x7fff001fed33 = t308;
    *(uint8_t*)0x7fff001fed32 = t309;
    *(uint8_t*)0x7fff001fed31 = t310;
    *(uint64_t*)0x7fff001fed30 = v5405;

    // 0x141ce9bf3: mov qword ptr [rbp - 0x1a8], rcx
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x0;
    *(uint8_t*)0x7fff001fec8c = 0x0;
    *(uint8_t*)0x7fff001fec8b = 0x0;
    *(uint8_t*)0x7fff001fec8a = 0x0;
    *(uint8_t*)0x7fff001fec89 = 0x0;
    *(uint64_t*)0x7fff001fec88 = v5418;

    // 0x141ce9c01: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = 0x93;
    *(uint8_t*)0x7fff001fed46 = 0x95;
    *(uint8_t*)0x7fff001fed45 = 0x5b;
    *(uint8_t*)0x7fff001fed44 = 0x57;
    *(uint8_t*)0x7fff001fed43 = 0x61;
    *(uint8_t*)0x7fff001fed42 = 0xb2;
    *(uint8_t*)0x7fff001fed41 = 0xc9;
    *(uint64_t*)0x7fff001fed40 = v5431;

    // 0x141ce9c0f: mov qword ptr [rbp - 0x68], rax
    *(uint64_t*)0x7fff001fedc8 = v5444;

    // 0x141ce9d74: movups xmmword ptr [rcx + r12], xmm0
    *(uint8_t*)0x7fff001fec5f = 0x0;
    *(uint8_t*)0x7fff001fec5e = 0x0;
    *(uint8_t*)0x7fff001fec5d = 0x0;
    *(uint8_t*)0x7fff001fec5c = 0x0;
    *(uint8_t*)0x7fff001fec5b = 0x0;
    *(uint8_t*)0x7fff001fec5a = 0x0;
    *(uint8_t*)0x7fff001fec59 = 0x0;
    *(uint8_t*)0x7fff001fec58 = 0x0;
    *(uint8_t*)0x7fff001fec57 = 0x4c;
    *(uint8_t*)0x7fff001fec56 = 0x7;
    *(uint8_t*)0x7fff001fec55 = 0x90;
    *(uint8_t*)0x7fff001fec54 = 0x71;
    *(uint128_t*)0x7fff001fec50 = 0x4c0790711e87903e;

    // 0x141ce9de6: mov dword ptr [rax + r12], ecx
    *(uint8_t*)0x7fff001fec53 = 0x22;
    *(uint8_t*)0x7fff001fec52 = 0x82;
    *(uint8_t*)0x7fff001fec51 = 0x70;
    *(uint32_t*)0x7fff001fec50 = 0x22827012;

    // 0x141ce9e04: mov qword ptr [rbp - 0x120], r8
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x1;
    *(uint8_t*)0x7fff001fed13 = 0x40;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x3d;
    *(uint64_t*)0x7fff001fed10 = v5338;

    // 0x141ce9ee8: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t311;
    *(uint8_t*)0x7fff001fee26 = t312;
    *(uint8_t*)0x7fff001fee25 = t313;
    *(uint8_t*)0x7fff001fee24 = t314;
    *(uint8_t*)0x7fff001fee23 = t315;
    *(uint8_t*)0x7fff001fee22 = t316;
    *(uint8_t*)0x7fff001fee21 = t317;
    *(uint64_t*)0x7fff001fee20 = v6319;

    // 0x141ce9ef4: mov qword ptr [rbp - 0x150], rax
    *(uint8_t*)0x7fff001fece7 = 0x4c;
    *(uint8_t*)0x7fff001fece6 = 0x7;
    *(uint8_t*)0x7fff001fece5 = 0x90;
    *(uint8_t*)0x7fff001fece4 = 0x71;
    *(uint8_t*)0x7fff001fece3 = 0x22;
    *(uint8_t*)0x7fff001fece2 = 0x82;
    *(uint8_t*)0x7fff001fece1 = 0x70;
    *(uint64_t*)0x7fff001fece0 = v6342;

    // 0x141ce9fac: mov qword ptr [rbp - 0x18], rdi
    *(uint64_t*)0x7fff001fee18 = v6549;

    // 0x141ce9fd3: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v6597;

    // 0x141ce9fe6: mov qword ptr [rbp - 0x168], rcx
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v6616;

    // 0x141ce9ffe: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = t318;
    *(uint8_t*)0x7fff001fed86 = t319;
    *(uint8_t*)0x7fff001fed85 = t320;
    *(uint8_t*)0x7fff001fed84 = t321;
    *(uint8_t*)0x7fff001fed83 = t322;
    *(uint8_t*)0x7fff001fed82 = t323;
    *(uint8_t*)0x7fff001fed81 = t324;
    *(uint64_t*)0x7fff001fed80 = v6637;

    // 0x141cea008: mov qword ptr [rbp - 0xb8], r8
    *(uint8_t*)0x7fff001fed7f = t325;
    *(uint8_t*)0x7fff001fed7e = t326;
    *(uint8_t*)0x7fff001fed7d = t327;
    *(uint8_t*)0x7fff001fed7c = t328;
    *(uint8_t*)0x7fff001fed7b = t329;
    *(uint8_t*)0x7fff001fed7a = t330;
    *(uint8_t*)0x7fff001fed79 = t331;
    *(uint64_t*)0x7fff001fed78 = v6656;

    // 0x141cea01c: mov qword ptr [rbp - 0x40], r9
    *(uint64_t*)0x7fff001fedf0 = v6677;

    // 0x141cea05d: mov dword ptr [rbp - 0x20], eax
    *(uint32_t*)0x7fff001fee10 = 0x0;

    // 0x141cea06f: cmp ecx, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141cea075: cmp r12d, r10d
    *(bytes<0>*)<sym> = 0x1f5952;

    // 0x141cea0db: cmp qword ptr [rbp - 0x18], rax
    *(bytes<0>*)<sym> = v6549;

    // 0x141cea0e6: cmp rax, r13
    *(bytes<0>*)<sym> = v6998;

    // 0x141cea102: test edi, 0x1ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141cea10f: cmp r12d, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141cea11c: cmp r9d, dword ptr [rbp - 0x20]
    *(bytes<0>*)<sym> = 0x4f2121;

    // 0x141cea132: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v7152;

    // 0x141cea156: mov qword ptr [rbp - 0x148], rdx
    *(uint8_t*)0x7fff001fecef = 0x4;
    *(uint8_t*)0x7fff001fecee = 0x74;
    *(uint8_t*)0x7fff001feced = 0x9e;
    *(uint8_t*)0x7fff001fecec = 0x42;
    *(uint8_t*)0x7fff001feceb = 0x42;
    *(uint8_t*)0x7fff001fecea = 0x1f;
    *(uint8_t*)0x7fff001fece9 = 0x59;
    *(uint64_t*)0x7fff001fece8 = v7205;

    // 0x141cea197: mov qword ptr [rax + r14], rcx
    *(uint8_t*)0x7fff001ff00f = 0x4;
    *(uint8_t*)0x7fff001ff00e = 0x74;
    *(uint8_t*)0x7fff001ff00d = 0x9e;
    *(uint8_t*)0x7fff001ff00c = 0x42;
    *(uint8_t*)0x7fff001ff00b = 0x42;
    *(uint8_t*)0x7fff001ff00a = 0x1f;
    *(uint8_t*)0x7fff001ff009 = 0x59;
    *(uint64_t*)0x7fff001ff008 = v7264;

    // 0x141cea27b: mov qword ptr [rbp - 0xc0], r9
    *(uint8_t*)0x7fff001fed77 = t332;
    *(uint8_t*)0x7fff001fed76 = t333;
    *(uint8_t*)0x7fff001fed75 = t334;
    *(uint8_t*)0x7fff001fed74 = t335;
    *(uint8_t*)0x7fff001fed73 = t336;
    *(uint8_t*)0x7fff001fed72 = t337;
    *(uint8_t*)0x7fff001fed71 = t338;
    *(uint64_t*)0x7fff001fed70 = v7527;

    // 0x141cea2d0: cmp r9, rax
    *(bytes<0>*)<sym> = t339;

    // 0x141cea2db: and eax, edx
    *(bytes<0>*)<sym> = t340;

    // 0x141cea2dd: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t341;
    *(uint8_t*)0x7fff001fee16 = t342;
    *(uint8_t*)0x7fff001fee15 = t343;
    *(uint8_t*)0x7fff001fee14 = t344;
    *(uint8_t*)0x7fff001fee13 = t345;
    *(uint8_t*)0x7fff001fee12 = t346;
    *(uint8_t*)0x7fff001fee11 = t347;
    *(uint64_t*)0x7fff001fee10 = v7644;

    // 0x141cea2f1: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v7670;

    // 0x141cea329: cmp ebx, edx
    *(bytes<0>*)<sym> = 0xfffffff9;

    // 0x141cea48b: mov qword ptr [rbp - 0x158], r15
    *(uint8_t*)0x7fff001fecdf = 0xc1;
    *(uint8_t*)0x7fff001fecde = 0x47;
    *(uint8_t*)0x7fff001fecdd = 0x84;
    *(uint8_t*)0x7fff001fecdc = 0x43;
    *(uint8_t*)0x7fff001fecdb = 0xea;
    *(uint8_t*)0x7fff001fecda = 0x71;
    *(uint8_t*)0x7fff001fecd9 = 0x64;
    *(uint64_t*)0x7fff001fecd8 = v8183;

    // 0x141cea4ad: mov qword ptr [rbp - 0x88], r11
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v8212;

    // 0x141cea4fe: mov qword ptr [rbp - 0x90], rbx
    *(uint8_t*)0x7fff001feda7 = 0x7;
    *(uint8_t*)0x7fff001feda6 = 0x9d;
    *(uint8_t*)0x7fff001feda5 = 0x60;
    *(uint8_t*)0x7fff001feda4 = 0x5a;
    *(uint8_t*)0x7fff001feda3 = 0x93;
    *(uint8_t*)0x7fff001feda2 = 0x3d;
    *(uint8_t*)0x7fff001feda1 = 0x58;
    *(uint64_t*)0x7fff001feda0 = v8321;

    // 0x141cea50c: mov qword ptr [rbp - 0x40], r10
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v8130;

    // 0x141cea5ae: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v8538;

    // 0x141cea5fb: mov qword ptr [rbp - 0x28], r12
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v8439;

    // 0x141cea647: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = t348;
    *(uint8_t*)0x7fff001fee26 = t349;
    *(uint8_t*)0x7fff001fee25 = t350;
    *(uint8_t*)0x7fff001fee24 = t351;
    *(uint8_t*)0x7fff001fee23 = t352;
    *(uint8_t*)0x7fff001fee22 = t353;
    *(uint8_t*)0x7fff001fee21 = t354;
    *(uint64_t*)0x7fff001fee20 = v8742;

    // 0x141cea65f: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v8793;

    // 0x141cea6cc: cmp edx, eax
    *(bytes<0>*)<sym> = 0x1;

    // 0x141cea6dd: cmp r9d, eax
    *(bytes<0>*)<sym> = 0xcfe00000;

    // 0x141cea6e5: test esi, 0x3fffffff
    *(bytes<0>*)<sym> = 0x30200000;

    // 0x141cea6f4: cmp eax, ebx
    *(bytes<0>*)<sym> = 0x40000;

    // 0x141cea6fd: mov qword ptr [rax], r13
    *(uint8_t*)0x7fff001fee47 = t355;
    *(uint8_t*)0x7fff001fee46 = t356;
    *(uint8_t*)0x7fff001fee45 = t357;
    *(uint8_t*)0x7fff001fee44 = t358;
    *(uint8_t*)0x7fff001fee43 = t359;
    *(uint8_t*)0x7fff001fee42 = t360;
    *(uint8_t*)0x7fff001fee41 = t361;
    *(uint64_t*)0x7fff001fee40 = v8507;

    // 0x141cea700: mov qword ptr [rax + 8], r8
    *(uint8_t*)0x7fff001fee4f = t362;
    *(uint8_t*)0x7fff001fee4e = t363;
    *(uint8_t*)0x7fff001fee4d = t364;
    *(uint8_t*)0x7fff001fee4c = t365;
    *(uint8_t*)0x7fff001fee4b = t366;
    *(uint8_t*)0x7fff001fee4a = t367;
    *(uint8_t*)0x7fff001fee49 = t368;
    *(uint64_t*)0x7fff001fee48 = v8680;

    // 0x141cea708: mov qword ptr [rax + 0x30], rcx
    *(uint8_t*)0x7fff001fee77 = t369;
    *(uint8_t*)0x7fff001fee76 = t370;
    *(uint8_t*)0x7fff001fee75 = t371;
    *(uint8_t*)0x7fff001fee74 = t372;
    *(uint8_t*)0x7fff001fee73 = t373;
    *(uint8_t*)0x7fff001fee72 = t374;
    *(uint8_t*)0x7fff001fee71 = t375;
    *(uint64_t*)0x7fff001fee70 = v9037;

    // 0x141cea713: mov qword ptr [rax + 0x48], rcx
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x60;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x4;
    *(uint64_t*)0x7fff001fee88 = v9050;

    // 0x141cea71b: mov qword ptr [rax + 0xa8], r11
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x7f;
    *(uint8_t*)0x7fff001feeec = 0xff;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x1f;
    *(uint8_t*)0x7fff001feee9 = 0xf0;
    *(uint64_t*)0x7fff001feee8 = v8827;

    // 0x141cea758: mov qword ptr [r13 + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t376;
    *(uint8_t*)0x7fff001fef2e = t377;
    *(uint8_t*)0x7fff001fef2d = t378;
    *(uint8_t*)0x7fff001fef2c = t379;
    *(uint8_t*)0x7fff001fef2b = t380;
    *(uint8_t*)0x7fff001fef2a = t381;
    *(uint8_t*)0x7fff001fef29 = t382;
    *(uint64_t*)0x7fff001fef28 = v9134;

    // 0x141cea805: mov qword ptr [r13 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = t383;
    *(uint8_t*)0x7fff001fef36 = t384;
    *(uint8_t*)0x7fff001fef35 = t385;
    *(uint8_t*)0x7fff001fef34 = t386;
    *(uint8_t*)0x7fff001fef33 = t387;
    *(uint8_t*)0x7fff001fef32 = t388;
    *(uint8_t*)0x7fff001fef31 = t389;
    *(uint64_t*)0x7fff001fef30 = v9347;

    // 0x141cea813: mov qword ptr [r13 + 0xf8], rax
    *(uint8_t*)0x7fff001fef3f = t390;
    *(uint8_t*)0x7fff001fef3e = t391;
    *(uint8_t*)0x7fff001fef3d = t392;
    *(uint8_t*)0x7fff001fef3c = t393;
    *(uint8_t*)0x7fff001fef3b = t394;
    *(uint8_t*)0x7fff001fef3a = t395;
    *(uint8_t*)0x7fff001fef39 = t396;
    *(uint64_t*)0x7fff001fef38 = v9366;

    // 0x141cea86b: mov qword ptr [r13 + 0x100], rsi
    *(uint8_t*)0x7fff001fef47 = t397;
    *(uint8_t*)0x7fff001fef46 = t398;
    *(uint8_t*)0x7fff001fef45 = t399;
    *(uint8_t*)0x7fff001fef44 = t400;
    *(uint8_t*)0x7fff001fef43 = t401;
    *(uint8_t*)0x7fff001fef42 = t402;
    *(uint8_t*)0x7fff001fef41 = t403;
    *(uint64_t*)0x7fff001fef40 = v9445;

    // 0x141cea899: mov qword ptr [r13 + 0x120], rcx
    *(uint8_t*)0x7fff001fef67 = t404;
    *(uint8_t*)0x7fff001fef66 = t405;
    *(uint8_t*)0x7fff001fef65 = t406;
    *(uint8_t*)0x7fff001fef64 = t407;
    *(uint8_t*)0x7fff001fef63 = t408;
    *(uint8_t*)0x7fff001fef62 = t409;
    *(uint8_t*)0x7fff001fef61 = t410;
    *(uint64_t*)0x7fff001fef60 = v9482;

    // 0x141cea9a8: mov qword ptr [r13 + 0x150], r12
    *(uint8_t*)0x7fff001fef97 = t411;
    *(uint8_t*)0x7fff001fef96 = t412;
    *(uint8_t*)0x7fff001fef95 = t413;
    *(uint8_t*)0x7fff001fef94 = t414;
    *(uint8_t*)0x7fff001fef93 = t415;
    *(uint8_t*)0x7fff001fef92 = t416;
    *(uint8_t*)0x7fff001fef91 = t417;
    *(uint64_t*)0x7fff001fef90 = v9557;

    // 0x141cea9af: mov qword ptr [r13 + 0x168], rsi
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = v9755;

    // 0x141cea9b6: mov qword ptr [r13 + 0x160], rdx
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint64_t*)0x7fff001fefa0 = v9747;

    // 0x141ceaa08: mov qword ptr [r13 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = t418;
    *(uint8_t*)0x7fff001fefb6 = t419;
    *(uint8_t*)0x7fff001fefb5 = t420;
    *(uint8_t*)0x7fff001fefb4 = t421;
    *(uint8_t*)0x7fff001fefb3 = t422;
    *(uint8_t*)0x7fff001fefb2 = t423;
    *(uint8_t*)0x7fff001fefb1 = t424;
    *(uint64_t*)0x7fff001fefb0 = v9850;

    // 0x141ceaa32: mov qword ptr [r13 + 0x180], rdx
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint64_t*)0x7fff001fefc0 = v9892;

    // 0x141ceaa39: mov qword ptr [r13 + 0x178], rax
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x0;
    *(uint8_t*)0x7fff001fefbb = 0x0;
    *(uint8_t*)0x7fff001fefba = 0x0;
    *(uint8_t*)0x7fff001fefb9 = 0x0;
    *(uint64_t*)0x7fff001fefb8 = v9879;

    // 0x141ceaa83: lea edi, [rax + rsi]
    *(bytes<0>*)<sym> = t425;

    // 0x141ceaa8e: mov edx, ecx
    *(bytes<0>*)<sym> = t426;

    // 0x141ceaa92: add edx, esi
    *(bytes<0>*)<sym> = t427;

    // 0x141ceab0e: mov dword ptr [r13 + 0x198], edx
    *(uint8_t*)0x7fff001fefdb = 0x6c;
    *(uint8_t*)0x7fff001fefda = 0xa7;
    *(uint8_t*)0x7fff001fefd9 = 0x18;
    *(uint8_t*)0x7fff001fefd8 = 0xa7;
    *(uint32_t*)0x7fff001fefd8 = 0x6ca718a7;

    // 0x141ceab1e: add eax, edx
    *(bytes<0>*)<sym> = t428;

    // 0x141ceab28: sub ecx, eax
    *(bytes<0>*)<sym> = t429;

    // 0x141ceab2a: add ecx, edx
    *(bytes<0>*)<sym> = t430;

    // 0x141ceab60: mov dword ptr [r13 + 0x19c], eax
    *(uint8_t*)0x7fff001fefdf = 0x6;
    *(uint8_t*)0x7fff001fefde = 0xc;
    *(uint8_t*)0x7fff001fefdd = 0x3e;
    *(uint32_t*)0x7fff001fefdc = 0x60c3ea5;

    // 0x141ceabd7: mov dword ptr [r13 + 0x1a0], esi
    *(uint8_t*)0x7fff001fefe3 = 0xef;
    *(uint8_t*)0x7fff001fefe2 = 0xca;
    *(uint8_t*)0x7fff001fefe1 = 0x41;
    *(uint8_t*)0x7fff001fefe0 = 0xf2;
    *(uint32_t*)0x7fff001fefe0 = 0xefca41f2;

    // 0x141ceac2e: mov dword ptr [r13 + 0x1a4], eax
    *(uint8_t*)0x7fff001fefe7 = 0xbe;
    *(uint8_t*)0x7fff001fefe6 = 0x1b;
    *(uint8_t*)0x7fff001fefe5 = 0x9a;
    *(uint32_t*)0x7fff001fefe4 = 0xbe1b9ac8;

    // 0x141ceac7e: mov dword ptr [r13 + 0x1a8], ecx
    *(uint8_t*)0x7fff001fefeb = 0xe8;
    *(uint8_t*)0x7fff001fefea = 0x74;
    *(uint8_t*)0x7fff001fefe9 = 0x29;
    *(uint8_t*)0x7fff001fefe8 = 0xb5;
    *(uint32_t*)0x7fff001fefe8 = 0xe87429b5;

    // 0x141ceacb6: mov dword ptr [r13 + 0x1ac], eax
    *(uint8_t*)0x7fff001fefef = 0x65;
    *(uint8_t*)0x7fff001fefee = 0xaa;
    *(uint8_t*)0x7fff001fefed = 0xb7;
    *(uint32_t*)0x7fff001fefec = 0x65aab783;

    // 0x141cead11: mov qword ptr [r13 + 0x1b0], rcx
    *(uint8_t*)0x7fff001feff7 = t431;
    *(uint8_t*)0x7fff001feff6 = t432;
    *(uint8_t*)0x7fff001feff5 = t433;
    *(uint8_t*)0x7fff001feff4 = t434;
    *(uint8_t*)0x7fff001feff3 = t435;
    *(uint8_t*)0x7fff001feff2 = t436;
    *(uint8_t*)0x7fff001feff1 = t437;
    *(uint64_t*)0x7fff001feff0 = v10888;

    // 0x141cead2c: mov qword ptr [r13 + 0x1b8], rax
    *(uint64_t*)0x7fff001feff8 = v10917;

    // 0x1403c640d: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3c;
    *(uint8_t*)0x7fff001fee39 = 0x64;
    *(uint64_t*)0x7fff001fee38 = 0x1403c6412;

    // 0x1403c641a: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3c;
    *(uint8_t*)0x7fff001feff9 = 0x64;
    *(uint64_t*)0x7fff001feff8 = 0x1403c641e;

    // 0x4749e42421f5952: add byte ptr [rax], al
    *(uint8_t*)0x4749e42421f5952 = t438;
    *(uint8_t*)0x4749e42421f5952 = t438;

    // 0x4749e42421f5954: add byte ptr [rax], al
    *(uint8_t*)0x4749e42421f5952 = t439;
    *(uint8_t*)0x4749e42421f5952 = t439;

    // 0x4749e42421f5956: add byte ptr [rax], al
    *(uint8_t*)0x4749e42421f5952 = t440;
    *(uint8_t*)0x4749e42421f5952 = t440;

    // 0x4749e42421f5958: add byte ptr [rax], al
    *(uint8_t*)0x4749e42421f5952 = t441;
    *(uint8_t*)0x4749e42421f5952 = t441;

    // 0x4749e42421f595a: add byte ptr [rax], al
    *(uint8_t*)0x4749e42421f5952 = t442;
    *(uint8_t*)0x4749e42421f5952 = t442;

    // 0x4749e42421f595c: add byte ptr [rax], al
    *(uint8_t*)0x4749e42421f5952 = t443;
    *(uint8_t*)0x4749e42421f5952 = t443;

    // 0x4749e42421f595e: add byte ptr [rax], al
    *(uint8_t*)0x4749e42421f5952 = t444;
    *(uint8_t*)0x4749e42421f5952 = t444;

    // 0x4749e42421f5960: add byte ptr [rax], al
    *(uint8_t*)0x4749e42421f5952 = t445;
    *(uint8_t*)0x4749e42421f5952 = t445;

    // 0x4749e42421f5962: add byte ptr [rax], al
    *(uint8_t*)0x4749e42421f5952 = t446;
    *(uint8_t*)0x4749e42421f5952 = t446;

    // 0x4749e42421f5964: add byte ptr [rax], al
    *(uint8_t*)0x4749e42421f5952 = t447;
    *(uint8_t*)0x4749e42421f5952 = t447;

    // 0x4749e42421f5966: add byte ptr [rax], al
    *(uint8_t*)0x4749e42421f5952 = t448;
    *(uint8_t*)0x4749e42421f5952 = t448;

    // 0x4749e42421f5968: add byte ptr [rax], al
    *(uint8_t*)0x4749e42421f5952 = t449;
    *(uint8_t*)0x4749e42421f5952 = t449;

    // 0x4749e42421f596a: add byte ptr [rax], al
    *(uint8_t*)0x4749e42421f5952 = t450;
    *(uint8_t*)0x4749e42421f5952 = t450;

    // 0x4749e42421f596c: add byte ptr [rax], al
    *(uint8_t*)0x4749e42421f5952 = t451;
    *(uint8_t*)0x4749e42421f5952 = t451;

    // 0x4749e42421f596e: add byte ptr [rax], al
    *(uint8_t*)0x4749e42421f5952 = t452;
    *(uint8_t*)0x4749e42421f5952 = t452;

    // 0x4749e42421f5970: add byte ptr [rax], al
    *(uint8_t*)0x4749e42421f5952 = t453;
    *(uint8_t*)0x4749e42421f5952 = t453;

    // 0x4749e42421f5972: add byte ptr [rax], al
    *(uint8_t*)0x4749e42421f5952 = t454;
    *(uint8_t*)0x4749e42421f5952 = t454;

    // 0x4749e42421f5974: add byte ptr [rax], al
    *(uint8_t*)0x4749e42421f5952 = t455;
    *(uint8_t*)0x4749e42421f5952 = t455;

    // 0x4749e42421f5976: add byte ptr [rax], al
    *(uint8_t*)0x4749e42421f5952 = t456;
    *(uint8_t*)0x4749e42421f5952 = t456;

    // 0x4749e42421f5978: add byte ptr [rax], al
    *(uint8_t*)0x4749e42421f5952 = t457;
    *(uint8_t*)0x4749e42421f5952 = t457;

    // 0x4749e42421f597a: add byte ptr [rax], al
    *(uint8_t*)0x4749e42421f5952 = t458;
    *(uint8_t*)0x4749e42421f5952 = t458;

    // 0x4749e42421f597c: add byte ptr [rax], al
    *(uint8_t*)0x4749e42421f5952 = t459;
    *(uint8_t*)0x4749e42421f5952 = t459;

    // 0x4749e42421f597e: add byte ptr [rax], al
    *(uint8_t*)0x4749e42421f5952 = t460;
    *(uint8_t*)0x4749e42421f5952 = t460;

    // 0x4749e42421f5980: add byte ptr [rax], al
    *(uint8_t*)0x4749e42421f5952 = t461;
    *(uint8_t*)0x4749e42421f5952 = t461;

    // 0x4749e42421f5982: add byte ptr [rax], al
    *(uint8_t*)0x4749e42421f5952 = t462;
    *(uint8_t*)0x4749e42421f5952 = t462;

    // 0x4749e42421f5984: add byte ptr [rax], al
    *(uint8_t*)0x4749e42421f5952 = t463;
    *(uint8_t*)0x4749e42421f5952 = t463;

    // 0x4749e42421f5986: add byte ptr [rax], al
    *(uint8_t*)0x4749e42421f5952 = t464;
    *(uint8_t*)0x4749e42421f5952 = t464;

    // 0x4749e42421f5988: add byte ptr [rax], al
    *(uint8_t*)0x4749e42421f5952 = t465;
    *(uint8_t*)0x4749e42421f5952 = t465;

    // 0x4749e42421f598a: add byte ptr [rax], al
    *(uint8_t*)0x4749e42421f5952 = t466;
    *(uint8_t*)0x4749e42421f5952 = t466;

    // 0x4749e42421f598c: add byte ptr [rax], al
    *(uint8_t*)0x4749e42421f5952 = t467;
    *(uint8_t*)0x4749e42421f5952 = t467;

    // 0x4749e42421f598e: add byte ptr [rax], al
    *(uint8_t*)0x4749e42421f5952 = t468;
    *(uint8_t*)0x4749e42421f5952 = t468;

    // 0x4749e42421f5990: add byte ptr [rax], al
    *(uint8_t*)0x4749e42421f5952 = t469;
    *(uint8_t*)0x4749e42421f5952 = t469;

    // 0x4749e42421f5992: add byte ptr [rax], al
    *(uint8_t*)0x4749e42421f5952 = t470;
    *(uint8_t*)0x4749e42421f5952 = t470;

    // 0x4749e42421f5994: add byte ptr [rax], al
    *(uint8_t*)0x4749e42421f5952 = t471;
    *(uint8_t*)0x4749e42421f5952 = t471;

    // 0x4749e42421f5996: add byte ptr [rax], al
    *(uint8_t*)0x4749e42421f5952 = t472;
    *(uint8_t*)0x4749e42421f5952 = t472;

    // 0x4749e42421f5998: add byte ptr [rax], al
    *(uint8_t*)0x4749e42421f5952 = t473;
    *(uint8_t*)0x4749e42421f5952 = t473;

    // 0x4749e42421f599a: add byte ptr [rax], al
    *(uint8_t*)0x4749e42421f5952 = t474;
    *(uint8_t*)0x4749e42421f5952 = t474;

    // 0x4749e42421f599c: add byte ptr [rax], al
    *(uint8_t*)0x4749e42421f5952 = t475;
    *(uint8_t*)0x4749e42421f5952 = t475;

    // 0x4749e42421f599e: add byte ptr [rax], al
    *(uint8_t*)0x4749e42421f5952 = t476;
    *(uint8_t*)0x4749e42421f5952 = t476;

    // 0x4749e42421f59a0: add byte ptr [rax], al
    *(uint8_t*)0x4749e42421f5952 = t477;
    *(uint8_t*)0x4749e42421f5952 = t477;

    // 0x4749e42421f59a2: add byte ptr [rax], al
    *(uint8_t*)0x4749e42421f5952 = t478;
    *(uint8_t*)0x4749e42421f5952 = t478;
```
