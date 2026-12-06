# Devirtualized pseudocode — chain driver_14045f339

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14045f339` |
| seed | `0x4158f4b6c11e226` |
| insns_emulated | `1244` |
| expected_insns | `1099` |
| halt_reason | `cpu_fault=3 (disasm='xgetbv' va=0x140272053)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x140272053` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1098 |
| raw mem_writes | 1570 |
| stmts after lifting | 2668 |
| constant-only writes before fold | 1698 |
| constant-only writes after fold  | 1698 |
| byte-stores coalesced | 158 |
| stmts killed by DCE | 970 |
| CSE duplicate RHS avoided | 8 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.05 |

## Final register state (meta.final_regs)

```
   rax = 0x306a9
   rcx = 0x0
   rdx = 0xbfebfbff
   r12 = 0x284e605932263a14
   r13 = 0x0
   rsp = 0x7fff001fee00
   rip = 0x140272053
```

## CSE common sub-expressions

```
    t1 = (v5343 ^ v5339)
    t2 = (v5345 * v5339)
    t3 = (v5356 >> 0x3c)
    t4 = (v5387 >> 0x20)
    t5 = zext<?>(v5398)
    t6 = (v5391 >> (zext<64>(extract<7:0>(v5358)) & 0x3f))
    t7 = (v5420 ^ v5418)
    t8 = (v5424 * v5418)
    t9 = (v5435 >> 0x3c)
   t10 = (v5444 >> 0x20)
   t11 = zext<?>(v5455)
   t12 = (v5448 >> (zext<64>(extract<7:0>(v5437)) & 0x3f))
   t13 = (v5401 ^ v5352)
   t14 = (v5465 * v5339)
   t15 = (v5458 ^ v5431)
   t16 = (v5476 * v5418)
   t17 = (v5483 ^ v5472)
   t18 = (v5496 ^ v5494)
   t19 = (v5500 * v5494)
   t20 = (v5511 >> 0x3c)
   t21 = (v5520 >> 0x20)
   t22 = zext<?>(v5531)
   t23 = (v5524 >> (zext<64>(extract<7:0>(v5513)) & 0x3f))
   t24 = (v5541 ^ v5487)
   t25 = (v5534 ^ v5507)
   t26 = (v5550 * v5494)
   t27 = (v5557 ^ v5472)
   t28 = (v5568 ^ v5561)
   t29 = (v5570 | v5543)
   t30 = concat(extract<63:8>(v5487), ((v5656 == 1) ? 0x1 : 0x0))
   t31 = (v5662 ^ v5660)
   t32 = (v5666 * v5660)
   t33 = (v5677 >> 0x3c)
   t34 = (v5686 >> 0x20)
   t35 = zext<?>(v5697)
   t36 = (v5690 >> (zext<64>(extract<7:0>(v5679)) & 0x3f))
   t37 = (v5700 ^ v5673)
   t38 = (v5707 * v5660)
   t39 = concat(extract<63:8>(v5487), (((v5656 == 1) ? 0x1 : 0x0) & 0x1))
   t40 = (v5714 ^ v5472)
   t41 = concat(0x0, ((v5740 == 1) ? 0x1 : 0x0))
   t42 = zext<?>(v5747)
   t43 = zext<?>(v5750)
   t44 = (v5762 ^ v5760)
   t45 = (v5764 * v5760)
   t46 = (v5775 >> 0x3c)
   t47 = (v5784 >> 0x20)
   t48 = zext<?>(v5795)
   t49 = (v5788 >> (zext<64>(extract<7:0>(v5777)) & 0x3f))
   t50 = (v5798 ^ v5771)
   t51 = (v5805 * v5760)
   t52 = (v5812 ^ v5472)
   t53 = (v5834 - v4784)
   t54 = (v5836 - v4965)
   t55 = (v5852 - v5647)
   t56 = (v5868 + v5860)
   t57 = (v5870 * v5758)
   t58 = (v5896 + v5904)
   t59 = (v5931 * v5933)
   t60 = (v5994 * v5933)
   t61 = (v6000 * v5933)
   t62 = (v5933 * v5945)
   t63 = -(v6054)
   t64 = (v6002 + v6058)
   t65 = (v5996 + v6058)
   t66 = (v6006 + v6058)
   t67 = (v6054 + v5953)
   t68 = (v6117 + v6074)
   t69 = (v6132 + v6074)
   t70 = (v6160 - v6204)
   t71 = (v6176 - v6204)
   t72 = (v6186 - v6204)
   t73 = (v6194 + v6204)
   t74 = (v6252 - v6268)
   t75 = (v6260 + v6268)
   t76 = (v6272 * v5908)
   t77 = (v6280 + v6290)
   t78 = zext<?>(v6442)
   t79 = (v6470 * v6452)
   t80 = (v6452 * v6476)
   t81 = extract<127:64>((zext<?>(v6452) * 0x809cf30369e25e18))
   t82 = (v6479 + v6472)
   t83 = (v6478 + v6491)
   t84 = ((v6501 + v6483) + zext<?>(v6495))
   t85 = (v6559 - v6557)
   t86 = (v6630 - v6632)
   t87 = (v6626 - v6632)
   t88 = (v6648 - v6644)
   t89 = (v6644 + v6632)
   t90 = (v6713 | v6715)
   t91 = -(v6686)
   t92 = (v6735 * v6717)
   t93 = (v6694 + v6743)
   t94 = (v6757 | v6764)
   t95 = (v6780 | v6771)
   t96 = (v6801 * v6794)
   t97 = (v6807 + v6803)
   t98 = (v6833 | v6764)
   t99 = (v6840 | v4635)
  t100 = (v6847 | v6819)
  t101 = (v6861 * v6854)
  t102 = (v6867 + v6863)
  t103 = (v6869 * v4029)
  t104 = (v6809 * v6890)
  t105 = (v7026 * v7019)
  t106 = (v7032 + v7028)
  t107 = (v7034 * v4042)
  t108 = -(v7167)
  t109 = (v7191 * v7167)
  t110 = (v7193 - v7187)
  t111 = (v7167 + v7211)
  t112 = -(v7211)
  t113 = (v7227 * v6771)
  t114 = (v7235 + v7219)
  t115 = (v7381 * v6854)
  t116 = (v7387 + v7383)
  t117 = (v7389 * v4068)
  t118 = (v6794 * v3022)
  t119 = (v7441 * v7443)
  t120 = (v7451 * v7449)
  t121 = extract<127:64>((zext<?>(v7451) * 0xf1270228c433b0b0))
  t122 = (v7454 + v7445)
  t123 = (v7453 + v7466)
  t124 = ((v7476 + v7458) + zext<?>(v7470))
  t125 = -(v7541)
  t126 = (v7561 * v7541)
  t127 = (v7563 - v7557)
  t128 = (v7545 - v7581)
  t129 = (v7619 - v7581)
  t130 = (v7581 + v7567)
  t131 = (v7621 - v7567)
  t132 = (v7637 + v7612)
  t133 = (v7629 + v7606)
  t134 = (v7645 - v7606)
  t135 = (v7669 + v7661)
  t136 = (v7671 * v7017)
  t137 = (v7679 + v7653)
  t138 = (v7702 * v7443)
  t139 = (v7710 * v7708)
  t140 = extract<127:64>((zext<?>(v7710) * 0xe7ee1c3463a8d796))
  t141 = (v7713 + v7704)
  t142 = (v7717 + v7727)
  t143 = ((v7737 + v7719) + zext<?>(v7731))
  t144 = (v7896 + v7894)
  t145 = (v7898 * v7932)
  t146 = (v7924 + v7934)
  t147 = (v8081 * v7932)
  t148 = (v8133 + v8089)
  t149 = (v8149 + v8141)
  t150 = (v8151 + v5910)
  t151 = (v8468 * v8466)
  t152 = (v8474 >> 0x20)
  t153 = (v8483 >> 0x3c)
  t154 = (v8476 >> (zext<64>(extract<7:0>(v8485)) & 0x3f))
  t155 = (v8492 ^ v8470)
  t156 = (v8501 * v8466)
  t157 = (v8508 ^ v8464)
  t158 = (v8519 * v8512)
  t159 = (v8525 ^ v8521)
  t160 = concat(extract<63:8>(v8527), 0x0)
  t161 = concat(extract<63:8>(v8527), 0x8)
  t162 = extract<63:56>(v2048)
  t163 = extract<55:48>(v2048)
  t164 = extract<47:40>(v2048)
  t165 = extract<39:32>(v2048)
  t166 = extract<31:24>(v2048)
  t167 = extract<23:16>(v2048)
  t168 = extract<15:8>(v2048)
  t169 = extract<63:56>(v2050)
  t170 = extract<55:48>(v2050)
  t171 = extract<47:40>(v2050)
  t172 = extract<39:32>(v2050)
  t173 = extract<31:24>(v2050)
  t174 = extract<23:16>(v2050)
  t175 = extract<15:8>(v2050)
  t176 = extract<63:56>(v2054)
  t177 = extract<55:48>(v2054)
  t178 = extract<47:40>(v2054)
  t179 = extract<39:32>(v2054)
  t180 = extract<31:24>(v2054)
  t181 = extract<23:16>(v2054)
  t182 = extract<15:8>(v2054)
  t183 = extract<63:56>(v2058)
  t184 = extract<55:48>(v2058)
  t185 = extract<47:40>(v2058)
  t186 = extract<39:32>(v2058)
  t187 = extract<31:24>(v2058)
  t188 = extract<23:16>(v2058)
  t189 = extract<15:8>(v2058)
  t190 = extract<63:56>(v2056)
  t191 = extract<55:48>(v2056)
  t192 = extract<47:40>(v2056)
  t193 = extract<39:32>(v2056)
  t194 = extract<31:24>(v2056)
  t195 = extract<23:16>(v2056)
  t196 = extract<15:8>(v2056)
  t197 = extract<63:56>(v2051)
  t198 = extract<55:48>(v2051)
  t199 = extract<47:40>(v2051)
  t200 = extract<39:32>(v2051)
  t201 = extract<31:24>(v2051)
  t202 = extract<23:16>(v2051)
  t203 = extract<15:8>(v2051)
  t204 = extract<63:56>(v2053)
  t205 = extract<55:48>(v2053)
  t206 = extract<47:40>(v2053)
  t207 = extract<39:32>(v2053)
  t208 = extract<31:24>(v2053)
  t209 = extract<23:16>(v2053)
  t210 = extract<15:8>(v2053)
  t211 = extract<63:56>(v2055)
  t212 = extract<55:48>(v2055)
  t213 = extract<47:40>(v2055)
  t214 = extract<39:32>(v2055)
  t215 = extract<31:24>(v2055)
  t216 = extract<23:16>(v2055)
  t217 = extract<15:8>(v2055)
  t218 = extract<63:56>(v2057)
  t219 = extract<55:48>(v2057)
  t220 = extract<47:40>(v2057)
  t221 = extract<39:32>(v2057)
  t222 = extract<31:24>(v2057)
  t223 = extract<23:16>(v2057)
  t224 = extract<15:8>(v2057)
  t225 = extract<63:56>(v2403)
  t226 = extract<55:48>(v2403)
  t227 = extract<47:40>(v2403)
  t228 = extract<39:32>(v2403)
  t229 = extract<31:24>(v2403)
  t230 = extract<23:16>(v2403)
  t231 = extract<15:8>(v2403)
  t232 = extract<63:56>(v2059)
  t233 = extract<55:48>(v2059)
  t234 = extract<47:40>(v2059)
  t235 = extract<39:32>(v2059)
  t236 = extract<31:24>(v2059)
  t237 = extract<23:16>(v2059)
  t238 = extract<15:8>(v2059)
  t239 = extract<63:56>(v2049)
  t240 = extract<55:48>(v2049)
  t241 = extract<47:40>(v2049)
  t242 = extract<39:32>(v2049)
  t243 = extract<31:24>(v2049)
  t244 = extract<23:16>(v2049)
  t245 = extract<15:8>(v2049)
  t246 = extract<63:56>(v3022)
  t247 = extract<55:48>(v3022)
  t248 = extract<47:40>(v3022)
  t249 = extract<39:32>(v3022)
  t250 = extract<31:24>(v3022)
  t251 = extract<23:16>(v3022)
  t252 = extract<15:8>(v3022)
  t253 = extract<63:56>(v3977)
  t254 = extract<55:48>(v3977)
  t255 = extract<47:40>(v3977)
  t256 = extract<39:32>(v3977)
  t257 = extract<31:24>(v3977)
  t258 = extract<23:16>(v3977)
  t259 = extract<15:8>(v3977)
  t260 = extract<63:56>(v4016)
  t261 = extract<55:48>(v4016)
  t262 = extract<47:40>(v4016)
  t263 = extract<39:32>(v4016)
  t264 = extract<31:24>(v4016)
  t265 = extract<23:16>(v4016)
  t266 = extract<15:8>(v4016)
  t267 = extract<63:56>(v4029)
  t268 = extract<55:48>(v4029)
  t269 = extract<47:40>(v4029)
  t270 = extract<39:32>(v4029)
  t271 = extract<31:24>(v4029)
  t272 = extract<23:16>(v4029)
  t273 = extract<15:8>(v4029)
  t274 = extract<63:56>(v4042)
  t275 = extract<55:48>(v4042)
  t276 = extract<47:40>(v4042)
  t277 = extract<39:32>(v4042)
  t278 = extract<31:24>(v4042)
  t279 = extract<23:16>(v4042)
  t280 = extract<15:8>(v4042)
  t281 = extract<63:56>(v4055)
  t282 = extract<55:48>(v4055)
  t283 = extract<47:40>(v4055)
  t284 = extract<39:32>(v4055)
  t285 = extract<31:24>(v4055)
  t286 = extract<23:16>(v4055)
  t287 = extract<15:8>(v4055)
  t288 = extract<63:56>(v4068)
  t289 = extract<55:48>(v4068)
  t290 = extract<47:40>(v4068)
  t291 = extract<39:32>(v4068)
  t292 = extract<31:24>(v4068)
  t293 = extract<23:16>(v4068)
  t294 = extract<15:8>(v4068)
  t295 = extract<63:56>(v4107)
  t296 = extract<55:48>(v4107)
  t297 = extract<47:40>(v4107)
  t298 = extract<39:32>(v4107)
  t299 = extract<31:24>(v4107)
  t300 = extract<23:16>(v4107)
  t301 = extract<15:8>(v4107)
  t302 = extract<31:0>(v5358)
  t303 = extract<31:0>(v5437)
  t304 = extract<31:0>(v5513)
  t305 = extract<31:0>(v5679)
  t306 = (v5725 - v5732)
  t307 = (((v5656 == 1) ? 0x1 : 0x0) & 0x1)
  t308 = zext<?>(v5746)
  t309 = (extract<31:0>(v5744) & v5747)
  t310 = extract<31:0>(v5777)
  t311 = extract<63:56>(v5816)
  t312 = extract<55:48>(v5816)
  t313 = extract<47:40>(v5816)
  t314 = extract<39:32>(v5816)
  t315 = extract<31:24>(v5816)
  t316 = extract<23:16>(v5816)
  t317 = extract<15:8>(v5816)
  t318 = extract<63:56>(v5910)
  t319 = extract<55:48>(v5910)
  t320 = extract<47:40>(v5910)
  t321 = extract<39:32>(v5910)
  t322 = extract<31:24>(v5910)
  t323 = extract<23:16>(v5910)
  t324 = extract<15:8>(v5910)
  t325 = (0x1 | v5750)
  t326 = extract<63:56>(v6452)
  t327 = extract<55:48>(v6452)
  t328 = extract<47:40>(v6452)
  t329 = extract<39:32>(v6452)
  t330 = extract<31:24>(v6442)
  t331 = extract<23:16>(v6442)
  t332 = extract<15:8>(v6442)
  t333 = extract<63:56>(v6450)
  t334 = extract<55:48>(v6450)
  t335 = extract<47:40>(v6450)
  t336 = extract<39:32>(v6450)
  t337 = extract<31:24>(v5750)
  t338 = extract<23:16>(v5750)
  t339 = extract<15:8>(v5750)
  t340 = extract<63:56>(v6717)
  t341 = extract<55:48>(v6717)
  t342 = extract<47:40>(v6717)
  t343 = extract<39:32>(v6717)
  t344 = extract<31:24>(v6717)
  t345 = extract<23:16>(v6717)
  t346 = extract<15:8>(v6717)
  t347 = extract<63:56>(v6916)
  t348 = extract<55:48>(v6916)
  t349 = extract<47:40>(v6916)
  t350 = extract<39:32>(v6916)
  t351 = extract<31:24>(v6916)
  t352 = extract<23:16>(v6916)
  t353 = extract<15:8>(v6916)
  t354 = extract<63:56>(v6294)
  t355 = extract<55:48>(v6294)
  t356 = extract<47:40>(v6294)
  t357 = extract<39:32>(v6294)
  t358 = extract<31:24>(v6294)
  t359 = extract<23:16>(v6294)
  t360 = extract<15:8>(v6294)
  t361 = extract<63:56>(v6747)
  t362 = extract<55:48>(v6747)
  t363 = extract<47:40>(v6747)
  t364 = extract<39:32>(v6747)
  t365 = extract<31:24>(v6747)
  t366 = extract<23:16>(v6747)
  t367 = extract<15:8>(v6747)
  t368 = extract<63:56>(v6892)
  t369 = extract<55:48>(v6892)
  t370 = extract<47:40>(v6892)
  t371 = extract<39:32>(v6892)
  t372 = extract<31:24>(v6892)
  t373 = extract<23:16>(v6892)
  t374 = extract<15:8>(v6892)
  t375 = extract<63:56>(v6877)
  t376 = extract<55:48>(v6877)
  t377 = extract<47:40>(v6877)
  t378 = extract<39:32>(v6877)
  t379 = extract<31:24>(v6877)
  t380 = extract<23:16>(v6877)
  t381 = extract<15:8>(v6877)
  t382 = extract<63:56>(v7042)
  t383 = extract<55:48>(v7042)
  t384 = extract<47:40>(v7042)
  t385 = extract<39:32>(v7042)
  t386 = extract<31:24>(v7042)
  t387 = extract<23:16>(v7042)
  t388 = extract<15:8>(v7042)
  t389 = extract<63:56>(v7239)
  t390 = extract<55:48>(v7239)
  t391 = extract<47:40>(v7239)
  t392 = extract<39:32>(v7239)
  t393 = extract<31:24>(v7239)
  t394 = extract<23:16>(v7239)
  t395 = extract<15:8>(v7239)
  t396 = extract<63:56>(v7397)
  t397 = extract<55:48>(v7397)
  t398 = extract<47:40>(v7397)
  t399 = extract<39:32>(v7397)
  t400 = extract<31:24>(v7397)
  t401 = extract<23:16>(v7397)
  t402 = extract<15:8>(v7397)
  t403 = extract<63:56>(v7422)
  t404 = extract<55:48>(v7422)
  t405 = extract<47:40>(v7422)
  t406 = extract<39:32>(v7422)
  t407 = extract<31:24>(v7422)
  t408 = extract<23:16>(v7422)
  t409 = extract<15:8>(v7422)
  t410 = extract<63:56>(v7683)
  t411 = extract<55:48>(v7683)
  t412 = extract<47:40>(v7683)
  t413 = extract<39:32>(v7683)
  t414 = extract<31:24>(v7683)
  t415 = extract<23:16>(v7683)
  t416 = extract<15:8>(v7683)
  t417 = extract<63:56>(v7938)
  t418 = extract<55:48>(v7938)
  t419 = extract<47:40>(v7938)
  t420 = extract<39:32>(v7938)
  t421 = extract<31:24>(v7938)
  t422 = extract<23:16>(v7938)
  t423 = extract<15:8>(v7938)
  t424 = extract<63:56>(v8231)
  t425 = extract<55:48>(v8231)
  t426 = extract<47:40>(v8231)
  t427 = extract<39:32>(v8231)
  t428 = extract<31:24>(v8231)
  t429 = extract<23:16>(v8231)
  t430 = extract<15:8>(v8231)
  t431 = extract<63:56>(v8207)
  t432 = extract<55:48>(v8207)
  t433 = extract<47:40>(v8207)
  t434 = extract<39:32>(v8207)
  t435 = extract<31:24>(v8207)
  t436 = extract<23:16>(v8207)
  t437 = extract<15:8>(v8207)
  t438 = extract<63:56>(v8229)
  t439 = extract<55:48>(v8229)
  t440 = extract<47:40>(v8229)
  t441 = extract<39:32>(v8229)
  t442 = extract<31:24>(v8229)
  t443 = extract<23:16>(v8229)
  t444 = extract<15:8>(v8229)
  t445 = extract<63:56>(v8205)
  t446 = extract<55:48>(v8205)
  t447 = extract<47:40>(v8205)
  t448 = extract<39:32>(v8205)
  t449 = extract<31:24>(v8205)
  t450 = extract<23:16>(v8205)
  t451 = extract<15:8>(v8205)
  t452 = extract<63:56>(v8215)
  t453 = extract<55:48>(v8215)
  t454 = extract<47:40>(v8215)
  t455 = extract<39:32>(v8215)
  t456 = extract<31:24>(v8215)
  t457 = extract<23:16>(v8215)
  t458 = extract<15:8>(v8215)
  t459 = extract<63:56>(v8247)
  t460 = extract<55:48>(v8247)
  t461 = extract<47:40>(v8247)
  t462 = extract<39:32>(v8247)
  t463 = extract<31:24>(v8247)
  t464 = extract<23:16>(v8247)
  t465 = extract<15:8>(v8247)
  t466 = extract<63:56>(v8245)
  t467 = extract<55:48>(v8245)
  t468 = extract<47:40>(v8245)
  t469 = extract<39:32>(v8245)
  t470 = extract<31:24>(v8245)
  t471 = extract<23:16>(v8245)
  t472 = extract<15:8>(v8245)
  t473 = (v8527 - 0x40)
  t474 = (v8527 - 0x320)
  t475 = extract<63:56>(v8462)
  t476 = extract<55:48>(v8462)
  t477 = extract<47:40>(v8462)
  t478 = extract<39:32>(v8462)
  t479 = extract<31:24>(v8462)
  t480 = extract<23:16>(v8462)
  t481 = extract<15:8>(v8462)
  t482 = extract<63:56>(v8527)
  t483 = extract<55:48>(v8527)
  t484 = extract<47:40>(v8527)
  t485 = extract<39:32>(v8527)
  t486 = extract<31:24>(v8527)
  t487 = extract<23:16>(v8527)
  t488 = extract<15:8>(v8527)
  t489 = extract<63:56>(v8464)
  t490 = extract<55:48>(v8464)
  t491 = extract<47:40>(v8464)
  t492 = extract<39:32>(v8464)
  t493 = extract<31:24>(v8464)
  t494 = extract<23:16>(v8464)
  t495 = extract<15:8>(v8464)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14015a8e9: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140fd0032: mov rbp, rsp
    rbp = v2770;

    // 0x140fd003c: mov r15, r12
    r15 = v2673;

    // 0x140fd003f: mov rdx, qword ptr [r12 + 0xc0]
    rdx = v2390;

    // 0x140fd0047: mov r8, qword ptr [r12 + 0xf0]
    r8 = v2406;

    // 0x140fd0056: mov rbx, qword ptr [r12 + 0x198]
    rbx = v2731;

    // 0x140fd008f: mov r9, rdi
    r9 = v2851;

    // 0x140fd00a5: mov r14, rdi
    r14 = v2872;

    // 0x140fd00c4: or rcx, r9
    rcx = v2853;

    // 0x140fd00ca: mov rdi, rdx
    rdi = v2794;

    // 0x140fd00d4: mov rdx, rsi
    rdx = v2918;

    // 0x140fd00e7: imul r10, rcx
    r10 = v2932;

    // 0x140fd0109: mov rcx, rdi
    rcx = v2916;

    // 0x140fd010c: mov r8, rdi
    r8 = v2916;

    // 0x140fd012a: add rax, qword ptr [r12 + 0x158]
    rax = v2059;

    // 0x140fd0164: imul r10, r14
    r10 = v3043;

    // 0x140fd0168: mov rax, qword ptr [r12 + 0xa8]
    rax = v2315;

    // 0x140fd017a: mov rdx, rax
    rdx = v3098;

    // 0x140fd0186: imul rcx, r9
    rcx = v3124;

    // 0x140fd01c1: mov r12, rcx
    r12 = v3190;

    // 0x140fd01e1: imul rdx, r14
    rdx = v3219;

    // 0x140fd021f: imul rdi, r9
    rdi = v3258;

    // 0x140fd0268: imul rdx, r9
    rdx = v3390;

    // 0x140fd02a3: imul rdi, r11
    rdi = v3440;

    // 0x140fd02bc: mov r8, r9
    r8 = v3497;

    // 0x140fd02c6: mov rdx, r8
    rdx = v3510;

    // 0x140fd02d3: mov rsi, r8
    rsi = v3510;

    // 0x140fd02f1: mov rbx, r9
    rbx = v3497;

    // 0x140fd02fb: mov rdx, rbx
    rdx = v3582;

    // 0x140fd0302: mov rdi, rbx
    rdi = v3582;

    // 0x140fd031c: mov r14, r9
    r14 = v3497;

    // 0x140fd0326: mov rdx, r14
    rdx = v3633;

    // 0x140fd032d: mov r13, r14
    r13 = v3633;

    // 0x140fd0349: mov r8, r12
    r8 = v3198;

    // 0x140fd034c: imul r8, r11
    r8 = v3692;

    // 0x140fd0350: mov rcx, qword ptr [rbp - 0x10]
    rcx = v3343;

    // 0x140fd0354: imul rcx, r11
    rcx = v3698;

    // 0x140fd039e: mov r14, r9
    r14 = v3497;

    // 0x140fd03a8: mov rdx, r14
    rdx = v3800;

    // 0x140fd03af: mov r13, r14
    r13 = v3800;

    // 0x140fd03ec: mov rdx, r9
    rdx = v3876;

    // 0x140fd03f3: mov r13, r9
    r13 = v3876;

    // 0x140fd041f: mov rax, qword ptr [r15]
    rax = v2710;

    // 0x140fd0430: mov rcx, qword ptr [r15 + 8]
    rcx = v2048;

    // 0x140fd0451: mov rcx, qword ptr [r15 + 0x30]
    rcx = v2050;

    // 0x140fd045c: mov rcx, qword ptr [r15 + 0x50]
    rcx = v2054;

    // 0x140fd0467: mov rcx, qword ptr [r15 + 0x88]
    rcx = v2058;

    // 0x140fd0472: mov rcx, qword ptr [r15 + 0xe8]
    rcx = v2051;

    // 0x140fd0480: mov rcx, qword ptr [r15 + 0x120]
    rcx = v2057;

    // 0x140fd04aa: mov rcx, qword ptr [r15 + 0x170]
    rcx = v2049;

    // 0x140fd04de: mov rcx, qword ptr [rbp - 0x28]
    rcx = v2944;

    // 0x140fd0504: mov r9, rax
    r9 = v4163;

    // 0x140fd0507: mov rdi, rax
    rdi = v4163;

    // 0x140fd050a: xor r9, rsi
    r9 = v4176;

    // 0x140fd0511: mov rdx, r9
    rdx = v4189;

    // 0x140fd0518: mov r8, qword ptr [rbp - 0x30]
    r8 = v2809;

    // 0x140fd0523: mov r10, r9
    r10 = v4189;

    // 0x140fd0541: mov r14, rdi
    r14 = v4180;

    // 0x140fd0544: xor r14, r9
    r14 = v4252;

    // 0x140fd054b: mov rdx, r14
    rdx = v4263;

    // 0x140fd0552: mov rsi, r14
    rsi = v4263;

    // 0x140fd0577: mov r11, qword ptr [rbp - 0x50]
    r11 = v2874;

    // 0x140fd058f: sub r9, r12
    r9 = v4353;

    // 0x140fd0592: mov r8, r12
    r8 = v4327;

    // 0x140fd0595: imul r9, rcx
    r9 = v4355;

    // 0x140fd05ca: mov rbx, rdi
    rbx = v4180;

    // 0x140fd05cd: xor rbx, r10
    rbx = v4424;

    // 0x140fd05d4: mov rdx, rbx
    rdx = v4435;

    // 0x140fd05db: mov r14, rbx
    r14 = v4435;

    // 0x140fd061d: mov rbx, rdi
    rbx = v4180;

    // 0x140fd0627: xor rbx, r10
    rbx = v4522;

    // 0x140fd062e: mov rdx, rbx
    rdx = v4544;

    // 0x140fd0635: mov r14, rbx
    r14 = v4544;

    // 0x140fd0686: mov r14, rdi
    r14 = v4180;

    // 0x140fd0689: xor r14, r10
    r14 = v4659;

    // 0x140fd0690: mov rdx, r14
    rdx = v4670;

    // 0x140fd0697: mov rdi, r14
    rdi = v4670;

    // 0x140fd06b5: add r9, r8
    r9 = v4365;

    // 0x140fd06b8: mov rax, rdi
    rax = v4714;

    // 0x140fd06dc: add r13, r9
    r13 = v4732;

    // 0x140fd06ff: mov rbx, r9
    rbx = v4796;

    // 0x140fd0702: xor rbx, r10
    rbx = v4800;

    // 0x140fd0709: mov rdx, rbx
    rdx = v4811;

    // 0x140fd0710: mov rsi, qword ptr [rbp - 0x30]
    rsi = v2809;

    // 0x140fd071a: mov r8, rbx
    r8 = v4811;

    // 0x140fd0727: xor r8, rbx
    r8 = v4811;

    // 0x140fd0738: mov r14, r9
    r14 = v4796;

    // 0x140fd073b: xor r14, r10
    r14 = v4874;

    // 0x140fd0742: mov rdx, r14
    rdx = v4885;

    // 0x140fd0749: mov rbx, r14
    rbx = v4885;

    // 0x140fd0756: xor rbx, r14
    rbx = v4885;

    // 0x140fd075f: mov r12, rsi
    r12 = v4824;

    // 0x140fd0762: mov r14, qword ptr [rbp - 0x70]
    r14 = v2853;

    // 0x140fd077d: imul rdx, rcx
    rdx = v4944;

    // 0x140fd07a1: mov rdi, rdx
    rdi = v5014;

    // 0x140fd07b2: mov rdx, r9
    rdx = v4796;

    // 0x140fd07b5: xor rdx, rsi
    rdx = v5029;

    // 0x140fd07bc: mov r10, rdx
    r10 = v5040;

    // 0x140fd07c3: mov rbx, rdx
    rbx = v5040;

    // 0x140fd07d1: mov rcx, qword ptr [rbp - 0x20]
    rcx = v3314;

    // 0x140fd07d5: mov r10, qword ptr [rbp - 0x10]
    r10 = v3700;

    // 0x140fd07d9: mov r11, qword ptr [rbp - 0x48]
    r11 = v3478;

    // 0x140fd07e1: xor rbx, rdx
    rbx = v5040;

    // 0x140fd080f: mov r10, r9
    r10 = v4796;

    // 0x140fd0812: xor r10, rsi
    r10 = v5134;

    // 0x140fd0819: mov rdx, r10
    rdx = v5145;

    // 0x140fd0820: mov r11, r10
    r11 = v5145;

    // 0x140fd082d: xor r11, r10
    r11 = v5145;

    // 0x140fd0866: xor r9, rsi
    r9 = v5248;

    // 0x140fd086d: mov rdx, r9
    rdx = v5257;

    // 0x140fd0874: mov r10, r9
    r10 = v5257;

    // 0x140fd0881: xor r10, r9
    r10 = v5257;

    // 0x140fd0892: mov r9, r10
    r9 = v5301;

    // 0x140fd0898: mov rdi, qword ptr [rbp - 0x18]
    rdi = v4965;

    // 0x140fd08a9: mov r11, qword ptr [rbp - 0x80]
    r11 = v4042;

    // 0x140fd08ad: mov rbx, r11
    rbx = v5341;

    // 0x140fd08b0: xor rbx, r14
    rbx = t1;

    // 0x140fd08b3: imul rbx, r14
    rbx = t2;

    // 0x140fd08b7: mov rdx, rbx
    rdx = v5352;

    // 0x140fd08ba: shr rdx, 0x3c
    rdx = t3;

    // 0x140fd08cb: mov r8, rbx
    r8 = v5352;

    // 0x140fd08d1: shr r8, cl
    r8 = t4;

    // 0x140fd08d4: mov ecx, edx
    rcx = t5;

    // 0x140fd08d6: shr r8, cl
    r8 = t6;

    // 0x140fd08f0: mov rdx, r11
    rdx = v5341;

    // 0x140fd08f3: mov rax, r11
    rax = v5341;

    // 0x140fd08f6: xor rdx, rsi
    rdx = t7;

    // 0x140fd08f9: imul rdx, rsi
    rdx = t8;

    // 0x140fd08fd: mov r11, rdx
    r11 = v5431;

    // 0x140fd0900: shr r11, 0x3c
    r11 = t9;

    // 0x140fd0904: mov r9, rdx
    r9 = v5431;

    // 0x140fd090a: shr r9, cl
    r9 = t10;

    // 0x140fd090d: mov ecx, r11d
    rcx = t11;

    // 0x140fd0910: shr r9, cl
    r9 = t12;

    // 0x140fd0913: xor r8, rbx
    r8 = t13;

    // 0x140fd0916: imul r8, r14
    r8 = t14;

    // 0x140fd091a: xor r9, rdx
    r9 = t15;

    // 0x140fd091d: imul r9, rsi
    r9 = t16;

    // 0x140fd0921: xor r9, r8
    r9 = t17;

    // 0x140fd092e: mov r11, rax
    r11 = v5422;

    // 0x140fd0931: mov r14, rax
    r14 = v5422;

    // 0x140fd0934: xor r11, rsi
    r11 = t18;

    // 0x140fd0937: imul r11, rsi
    r11 = t19;

    // 0x140fd093b: mov rdx, r11
    rdx = v5507;

    // 0x140fd093e: shr rdx, 0x3c
    rdx = t20;

    // 0x140fd0942: mov rbx, r11
    rbx = v5507;

    // 0x140fd0948: shr rbx, cl
    rbx = t21;

    // 0x140fd094b: mov ecx, edx
    rcx = t22;

    // 0x140fd094d: shr rbx, cl
    rbx = t23;

    // 0x140fd095a: xor rcx, r9
    rcx = t24;

    // 0x140fd095d: xor rbx, r11
    rbx = t25;

    // 0x140fd0960: imul rbx, rsi
    rbx = t26;

    // 0x140fd0964: xor rbx, r8
    rbx = t27;

    // 0x140fd0971: xor rdx, rbx
    rdx = t28;

    // 0x140fd0983: mov rax, qword ptr [rbp - 0x30]
    rax = v2809;

    // 0x140fd0989: mov rax, qword ptr [rbp - 0x40]
    rax = v3161;

    // 0x140fd0990: lea r11, [rdi + r10]
    r11 = v5329;

    // 0x140fd09ac: imul rbx, rsi
    rbx = v5626;

    // 0x140fd09b0: or rdx, rcx
    rdx = t29;

    // 0x140fd09b3: sete r9b
    r9 = t30;

    // 0x140fd09c1: mov r15, r14
    r15 = v5498;

    // 0x140fd09c4: mov rsi, r14
    rsi = v5498;

    // 0x140fd09c7: xor r15, rdi
    r15 = t31;

    // 0x140fd09ca: imul r15, rdi
    r15 = t32;

    // 0x140fd09ce: mov rdx, r15
    rdx = v5673;

    // 0x140fd09d1: shr rdx, 0x3c
    rdx = t33;

    // 0x140fd09d5: mov r14, r15
    r14 = v5673;

    // 0x140fd09db: shr r14, cl
    r14 = t34;

    // 0x140fd09de: mov ecx, edx
    rcx = t35;

    // 0x140fd09e0: shr r14, cl
    r14 = t36;

    // 0x140fd09e3: xor r14, r15
    r14 = t37;

    // 0x140fd09e6: imul r14, rdi
    r14 = t38;

    // 0x140fd09ea: and r9b, al
    r9 = t39;

    // 0x140fd09ed: xor r14, r8
    r14 = t40;

    // 0x140fd0a02: sete al
    rax = t41;

    // 0x140fd0a05: movzx ecx, r9b
    rcx = t42;

    // 0x140fd0a09: and eax, ecx
    rax = t43;

    // 0x140fd0a0b: mov rdi, rax
    rdi = v5751;

    // 0x140fd0a18: mov r14, rsi
    r14 = v5664;

    // 0x140fd0a1b: xor r14, rax
    r14 = t44;

    // 0x140fd0a1e: imul r14, rax
    r14 = t45;

    // 0x140fd0a22: mov rdx, r14
    rdx = v5771;

    // 0x140fd0a25: shr rdx, 0x3c
    rdx = t46;

    // 0x140fd0a29: mov rsi, r14
    rsi = v5771;

    // 0x140fd0a2f: shr rsi, cl
    rsi = t47;

    // 0x140fd0a32: mov ecx, edx
    rcx = t48;

    // 0x140fd0a34: shr rsi, cl
    rsi = t49;

    // 0x140fd0a37: xor rsi, r14
    rsi = t50;

    // 0x140fd0a3a: imul rsi, rax
    rsi = t51;

    // 0x140fd0a3e: xor rsi, r8
    rsi = t52;

    // 0x140fd0a48: mov rax, rsi
    rax = v5816;

    // 0x140fd0a4b: sub rax, r13
    rax = t53;

    // 0x140fd0a4e: sub rax, qword ptr [rbp - 0x18]
    rax = t54;

    // 0x140fd0a52: sub rax, r10
    rax = v5844;

    // 0x140fd0a55: sub rax, rbx
    rax = t55;

    // 0x140fd0a62: add rcx, rax
    rcx = t56;

    // 0x140fd0a7c: imul rcx, rdi
    rcx = t57;

    // 0x140fd0a80: mov r12, rdi
    r12 = v5758;

    // 0x140fd0a83: add rax, rcx
    rax = t58;

    // 0x140fd0a98: mov r9, qword ptr [rbp - 0xd8]
    r9 = v3977;

    // 0x140fd0a9f: imul rdi, r9
    rdi = t59;

    // 0x140fd0aa3: mov rdx, qword ptr [rbp - 0x28]
    rdx = v4309;

    // 0x140fd0ab5: mov rax, rdx
    rax = v5941;

    // 0x140fd0abc: add rax, rdi
    rax = v5935;

    // 0x140fd0acd: mov rdi, qword ptr [rbp - 0x30]
    rdi = v2809;

    // 0x140fd0aec: imul r10, r9
    r10 = t60;

    // 0x140fd0afa: imul r11, r9
    r11 = t61;

    // 0x140fd0afe: imul r9, rcx
    r9 = t62;

    // 0x140fd0b0a: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v4150;

    // 0x140fd0b14: add rsi, r10
    rsi = v5996;

    // 0x140fd0b17: add rsi, rdx
    rsi = v6036;

    // 0x140fd0b1a: mov r15, qword ptr [rbp - 0x90]
    r15 = v4335;

    // 0x140fd0b21: imul rsi, r15
    rsi = v6044;

    // 0x140fd0b25: sub rdx, rsi
    rdx = t63;

    // 0x140fd0b28: add r11, rdx
    r11 = t64;

    // 0x140fd0b2b: add r10, rdx
    r10 = t65;

    // 0x140fd0b2e: add r9, rdx
    r9 = t66;

    // 0x140fd0b31: add rsi, rax
    rsi = t67;

    // 0x140fd0b3c: mov rax, r8
    rax = v5986;

    // 0x140fd0b42: mov rbx, qword ptr [rbp - 0x88]
    rbx = v4762;

    // 0x140fd0b5b: add rax, r10
    rax = t68;

    // 0x140fd0b5e: sub rax, r11
    rax = v6136;

    // 0x140fd0b61: add rcx, r10
    rcx = t69;

    // 0x140fd0b64: sub rcx, r11
    rcx = v6152;

    // 0x140fd0b67: add r10, qword ptr [rbp - 0xa8]
    r10 = v6074;

    // 0x140fd0b6e: sub r10, r11
    r10 = v6168;

    // 0x140fd0b71: mov rdx, r9
    rdx = v6082;

    // 0x140fd0b74: sub rdx, r11
    rdx = v6184;

    // 0x140fd0b77: add rsi, r11
    rsi = v6090;

    // 0x140fd0b7a: mov r14, qword ptr [rbp - 0x78]
    r14 = v4952;

    // 0x140fd0b7e: imul rax, r14
    rax = v6144;

    // 0x140fd0b82: sub rcx, rax
    rcx = t70;

    // 0x140fd0b85: sub r10, rax
    r10 = t71;

    // 0x140fd0b88: sub rdx, rax
    rdx = t72;

    // 0x140fd0b8b: add rsi, rax
    rsi = t73;

    // 0x140fd0b93: sub r10, rcx
    r10 = v6216;

    // 0x140fd0b96: sub rdx, rcx
    rdx = v6224;

    // 0x140fd0b99: add rsi, rcx
    rsi = v6232;

    // 0x140fd0b9c: imul r10, qword ptr [rbp - 0x20]
    r10 = v6244;

    // 0x140fd0ba1: sub rdx, r10
    rdx = t74;

    // 0x140fd0ba4: add rsi, r10
    rsi = t75;

    // 0x140fd0ba7: mov r11, r12
    r11 = v5908;

    // 0x140fd0baa: imul rdx, r12
    rdx = t76;

    // 0x140fd0bae: add rsi, rdx
    rsi = t77;

    // 0x140fd0bb9: mov r10, rdi
    r10 = v5967;

    // 0x140fd0bc2: mov rdx, qword ptr [rbp - 0x40]
    rdx = v3161;

    // 0x140fd0bc8: mov rcx, qword ptr [rbp - 0x70]
    rcx = v2853;

    // 0x140fd0bd3: mov rdx, qword ptr [rbp - 0x50]
    rdx = v2874;

    // 0x140fd0bff: mov rax, qword ptr [rbp - 0x58]
    rax = v5014;

    // 0x140fd0c07: or eax, r11d
    rax = t78;

    // 0x140fd0c0a: mov r13, r12
    r13 = v5908;

    // 0x140fd0c0d: or eax, edx
    rax = t78;

    // 0x140fd0c1d: imul rcx, rax
    rcx = t79;

    // 0x140fd0c2b: mul rdx
    rax = t80;
    rdx = t81;

    // 0x140fd0c2e: add rdx, rcx
    rdx = t82;

    // 0x140fd0c3b: add rax, rcx
    rax = t83;

    // 0x140fd0c48: adc rcx, rdx
    rcx = t84;

    // 0x140fd0c4b: mov rdx, qword ptr [rbp - 0x108]
    rdx = v4003;

    // 0x140fd0c56: mov rdi, qword ptr [rbp - 0x110]
    rdi = v3990;

    // 0x140fd0c68: mov rax, rdx
    rax = v6524;

    // 0x140fd0c6b: add rax, rdi
    rax = v6519;

    // 0x140fd0c6e: add rax, rcx
    rax = v6513;

    // 0x140fd0c71: mov rdx, qword ptr [rbp - 0x98]
    rdx = v4068;

    // 0x140fd0c78: mov r9, qword ptr [rbp - 0x118]
    r9 = v4016;

    // 0x140fd0c7f: sub r9, rdx
    r9 = t85;

    // 0x140fd0c82: mov r12, qword ptr [rbp - 0x170]
    r12 = v2888;

    // 0x140fd0c95: or rdi, rbx
    rdi = v6124;

    // 0x140fd0cbc: mov r10, r8
    r10 = v6617;

    // 0x140fd0cbf: lea r8, [rdx + rdi]
    r8 = v6557;

    // 0x140fd0cc3: sub r10, r8
    r10 = t86;

    // 0x140fd0cc6: mov r9, r14
    r9 = v6202;

    // 0x140fd0cc9: imul r10, r14
    r10 = v6634;

    // 0x140fd0ccd: sub rcx, r8
    rcx = t87;

    // 0x140fd0cd0: sub rcx, r10
    rcx = t88;

    // 0x140fd0cd3: add rdi, r10
    rdi = v6644;

    // 0x140fd0cd6: add r10, r8
    r10 = t89;

    // 0x140fd0cd9: mov r8, qword ptr [rbp - 0x10]
    r8 = v5579;

    // 0x140fd0ce1: add rdi, rcx
    rdi = v6664;

    // 0x140fd0ce4: add r10, rcx
    r10 = v6672;

    // 0x140fd0cee: mov rcx, r13
    rcx = v6450;

    // 0x140fd0cf1: mov rdx, qword ptr [rbp - 0x20]
    rdx = v5634;

    // 0x140fd0cf5: or rcx, rdx
    rcx = t90;

    // 0x140fd0cfc: neg rdi
    rdi = t91;

    // 0x140fd0cff: imul rdi, rcx
    rdi = t92;

    // 0x140fd0d03: add r10, rdi
    r10 = t93;

    // 0x140fd0d06: mov rcx, r14
    rcx = v6202;

    // 0x140fd0d0c: or r8, r13
    r8 = v6450;

    // 0x140fd0d0f: or r9, r8
    r9 = t94;

    // 0x140fd0d12: mov rdi, r15
    rdi = v6052;

    // 0x140fd0d15: or rdi, qword ptr [rbp - 0x28]
    rdi = v6778;

    // 0x140fd0d19: or rdi, r9
    rdi = t95;

    // 0x140fd0d1c: or rdi, rbx
    rdi = v6787;

    // 0x140fd0d29: imul r14, rdi
    r14 = t96;

    // 0x140fd0d37: add r11, r14
    r11 = t97;

    // 0x140fd0d3a: mov rbx, qword ptr [rbp - 0x100]
    rbx = v4503;

    // 0x140fd0d48: or r12, rdx
    r12 = v6715;

    // 0x140fd0d4b: or r12, rcx
    r12 = v6826;

    // 0x140fd0d4e: or r12, r8
    r12 = t98;

    // 0x140fd0d51: or r12, qword ptr [rbp - 0xf8]
    r12 = t99;

    // 0x140fd0d58: or r12, rbx
    r12 = t100;

    // 0x140fd0d65: imul rbx, r12
    rbx = t101;

    // 0x140fd0d73: add r14, rbx
    r14 = t102;

    // 0x140fd0d76: imul r14, qword ptr [rbp - 0x130]
    r14 = t103;

    // 0x140fd0d7e: mov rbx, qword ptr [rbp - 0xe0]
    rbx = v5221;

    // 0x140fd0d8c: mov r8, qword ptr [rbp - 0x140]
    r8 = v3497;

    // 0x140fd0d93: imul r11, r8
    r11 = t104;

    // 0x140fd0d9a: mov rcx, qword ptr [rbp - 0x48]
    rcx = v5367;

    // 0x140fd0da7: mov rbx, qword ptr [rbp - 0x138]
    rbx = v2792;

    // 0x140fd0dae: mov r13, qword ptr [rbp - 0x18]
    r13 = v5910;

    // 0x140fd0db9: mov rsi, qword ptr [rbp - 0x50]
    rsi = v6523;

    // 0x140fd0dd1: mov r11, rbx
    r11 = v6914;

    // 0x140fd0dde: mov r15, qword ptr [rbp - 0x40]
    r15 = v6717;

    // 0x140fd0de2: or rax, r15
    rax = v7017;

    // 0x140fd0def: imul rdx, rax
    rdx = t105;

    // 0x140fd0dfd: add rax, rdx
    rax = t106;

    // 0x140fd0e00: imul rax, qword ptr [rbp - 0x80]
    rax = t107;

    // 0x140fd0e0c: mov r14, qword ptr [rbp - 0xa0]
    r14 = v4150;

    // 0x140fd0e13: mov rdx, r14
    rdx = v7057;

    // 0x140fd0e16: or rdx, r8
    rdx = v6890;

    // 0x140fd0e19: lea rax, [r14 + r8]
    rax = v6890;

    // 0x140fd0e1d: mov rsi, rax
    rsi = v7068;

    // 0x140fd0e2d: mov r10, r8
    r10 = v6890;

    // 0x140fd0e57: mov rsi, qword ptr [rbp - 0x148]
    rsi = v4055;

    // 0x140fd0e5e: sub rax, rsi
    rax = t108;

    // 0x140fd0e61: add rax, r14
    rax = v7169;

    // 0x140fd0e64: mov rcx, qword ptr [rbp - 0x90]
    rcx = v4335;

    // 0x140fd0e6b: imul rax, rcx
    rax = v7177;

    // 0x140fd0e79: imul rdx, rsi
    rdx = t109;

    // 0x140fd0e7d: sub rdx, rax
    rdx = t110;

    // 0x140fd0e80: mov r10, qword ptr [rbp - 0x88]
    r10 = v4762;

    // 0x140fd0e8b: add rdx, rax
    rdx = v7187;

    // 0x140fd0e8e: add rsi, rdx
    rsi = t111;

    // 0x140fd0e91: neg rdx
    rdx = t112;

    // 0x140fd0e94: imul rdx, r9
    rdx = t113;

    // 0x140fd0e98: add rdx, rsi
    rdx = t114;

    // 0x140fd0ea2: mov rsi, r10
    rsi = v7205;

    // 0x140fd0ea5: mov r8, qword ptr [rbp - 0xc0]
    r8 = v2796;

    // 0x140fd0ecc: add rax, r8
    rax = v7260;

    // 0x140fd0eeb: add r9, rdx
    r9 = v7274;

    // 0x140fd0eee: mov r14, qword ptr [rbp - 0x78]
    r14 = v4952;

    // 0x140fd0ef6: add rax, r9
    rax = v7308;

    // 0x140fd0ef9: sub rdx, r9
    rdx = v7274;

    // 0x140fd0efc: add rsi, rdx
    rsi = v7320;

    // 0x140fd0eff: mov r9, qword ptr [rbp - 0x10]
    r9 = v5579;

    // 0x140fd0f07: add rax, rsi
    rax = v7338;

    // 0x140fd0f0a: sub rdx, rsi
    rdx = v7320;

    // 0x140fd0f11: add rdx, rax
    rdx = v7342;

    // 0x140fd0f25: imul rax, r12
    rax = t115;

    // 0x140fd0f33: add rdx, rax
    rdx = t116;

    // 0x140fd0f36: imul rdx, qword ptr [rbp - 0x98]
    rdx = t117;

    // 0x140fd0f57: imul rdi, qword ptr [rbp - 0x198]
    rdi = t118;

    // 0x140fd0f5f: add rdi, rax
    rdi = v7418;

    // 0x140fd0f73: mov rbx, qword ptr [rbp - 0x58]
    rbx = v6452;

    // 0x140fd0f77: imul rsi, rbx
    rsi = t119;

    // 0x140fd0f85: mov rax, rbx
    rax = v7443;

    // 0x140fd0f88: mul rdx
    rax = t120;
    rdx = t121;

    // 0x140fd0f8b: add rdx, rsi
    rdx = t122;

    // 0x140fd0f98: add rax, rsi
    rax = t123;

    // 0x140fd0fa5: adc rsi, rdx
    rsi = t124;

    // 0x140fd0fa8: mov rdx, qword ptr [rbp - 0x158]
    rdx = v4094;

    // 0x140fd0fb3: mov rdi, qword ptr [rbp - 0x160]
    rdi = v4081;

    // 0x140fd0fc1: add rdx, rdi
    rdx = v7494;

    // 0x140fd0fc4: add rdx, rsi
    rdx = v7488;

    // 0x140fd0fd5: mov rsi, qword ptr [rbp - 0x168]
    rsi = v4107;

    // 0x140fd0fdc: mov rdi, qword ptr [rbp - 0xa8]
    rdi = v4180;

    // 0x140fd0fe3: sub rdi, rsi
    rdi = t125;

    // 0x140fd0fe6: mov rax, rcx
    rax = v7185;

    // 0x140fd0fe9: mov r8, rcx
    r8 = v7185;

    // 0x140fd0fec: imul rax, rdi
    rax = v7545;

    // 0x140fd0ffa: imul rdx, rsi
    rdx = t126;

    // 0x140fd0ffe: mov rcx, rsi
    rcx = v7541;

    // 0x140fd1001: sub rdx, rax
    rdx = t127;

    // 0x140fd1008: add rdx, rax
    rdx = v7557;

    // 0x140fd100b: mov rax, r9
    rax = v7336;

    // 0x140fd100e: or rax, r14
    rax = v7306;

    // 0x140fd1011: sub rdi, rdx
    rdi = t128;

    // 0x140fd1014: imul rdi, rax
    rdi = v7598;

    // 0x140fd1026: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v3085;

    // 0x140fd102d: sub rsi, rdx
    rsi = t129;

    // 0x140fd1030: add rdx, rcx
    rdx = t130;

    // 0x140fd1033: sub rsi, rcx
    rsi = t131;

    // 0x140fd1036: add rsi, rax
    rsi = t132;

    // 0x140fd1039: add rdx, rdi
    rdx = t133;

    // 0x140fd103c: sub rsi, rdi
    rsi = t134;

    // 0x140fd1049: add rax, rsi
    rax = t135;

    // 0x140fd104c: imul rax, r15
    rax = t136;

    // 0x140fd1050: add rax, rdx
    rax = t137;

    // 0x140fd1064: imul rsi, rbx
    rsi = t138;

    // 0x140fd1072: mov rax, rbx
    rax = v7443;

    // 0x140fd1075: mul rcx
    rax = t139;
    rdx = t140;

    // 0x140fd1078: mov rcx, rax
    rcx = v7712;

    // 0x140fd107b: add rdx, rsi
    rdx = t141;

    // 0x140fd1088: add rcx, rax
    rcx = t142;

    // 0x140fd1095: adc rsi, rdx
    rsi = t143;

    // 0x140fd1098: mov rdx, qword ptr [rbp - 0x178]
    rdx = v4133;

    // 0x140fd10a3: mov rax, rcx
    rax = v7729;

    // 0x140fd10a9: mov rdi, qword ptr [rbp - 0x180]
    rdi = v4120;

    // 0x140fd10b4: add rdx, rdi
    rdx = v7762;

    // 0x140fd10b7: add rdx, rsi
    rdx = v7749;

    // 0x140fd10d9: mov rsi, qword ptr [rbp - 0x28]
    rsi = v4309;

    // 0x140fd10e1: mov rdx, qword ptr [rbp - 0x150]
    rdx = v4714;

    // 0x140fd10e8: sub rdx, rcx
    rdx = v7820;

    // 0x140fd10fc: add rax, rcx
    rax = v7816;

    // 0x140fd10ff: mov rdx, qword ptr [rbp - 0x128]
    rdx = v5301;

    // 0x140fd1106: sub rdx, rax
    rdx = v7852;

    // 0x140fd111a: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v5816;

    // 0x140fd1121: sub rdx, rax
    rdx = v7876;

    // 0x140fd1124: sub rdx, rcx
    rdx = v7878;

    // 0x140fd1127: mov rdi, rdx
    rdi = v7886;

    // 0x140fd1134: add rdx, rdi
    rdx = t144;

    // 0x140fd1137: add rax, qword ptr [rbp - 0xb8]
    rax = v3953;

    // 0x140fd113e: add rax, rcx
    rax = v7906;

    // 0x140fd114e: mov rbx, qword ptr [rbp - 0xd0]
    rbx = v6450;

    // 0x140fd1155: imul rdx, rbx
    rdx = t145;

    // 0x140fd1159: add rcx, rdx
    rcx = t146;

    // 0x140fd1189: add rcx, rdx
    rcx = v7969;

    // 0x140fd118c: imul rcx, r8
    rcx = v7971;

    // 0x140fd11a4: sub rdx, rsi
    rdx = v7983;

    // 0x140fd11b4: imul rdi, r14
    rdi = v8015;

    // 0x140fd11cc: sub rdx, r8
    rdx = v8027;

    // 0x140fd11dc: imul r9, qword ptr [rbp - 0x20]
    r9 = v8059;

    // 0x140fd11f1: imul r10, rbx
    r10 = t147;

    // 0x140fd11f5: add rax, qword ptr [rbp - 0x1a0]
    rax = v2916;

    // 0x140fd11ff: add rax, rsi
    rax = v8101;

    // 0x140fd1205: add rax, r8
    rax = v8117;

    // 0x140fd120b: add rax, r10
    rax = t148;

    // 0x140fd1218: add rcx, rax
    rcx = t149;

    // 0x140fd121b: add rcx, qword ptr [rbp - 0x18]
    rcx = t150;

    // 0x140fd121f: mov r12, r11
    r12 = v6997;

    // 0x140fd1229: pop rbp
    rbp = v2057;

    // 0x1403ae66d: mov rsp, r12
    rsp = v8167;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6294;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6747;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v6892;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v6877;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v7042;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v7239;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7362;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v7397;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v7422;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7683;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140043b58: mov rsi, r8
    rsi = v8201;

    // 0x140043b5b: mov rdi, rdx
    rdi = v8251;

    // 0x140043b5e: mov rbx, rcx
    rbx = v8195;

    // 0x140043b6b: mov rdx, rcx
    rdx = v8195;

    // 0x140043b6e: imul rdx, rax
    rdx = t151;

    // 0x140043b72: mov r15, rdx
    r15 = v8470;

    // 0x140043b75: shr r15, 0x20
    r15 = t152;

    // 0x140043b79: mov rcx, rdx
    rcx = v8470;

    // 0x140043b7c: shr rcx, 0x3c
    rcx = t153;

    // 0x140043b80: shr r15, cl
    r15 = t154;

    // 0x140043b83: movabs r12, 0x284e605932263a14
    r12 = 0x284e605932263a14;

    // 0x140043b8d: xor r15, rdx
    r15 = t155;

    // 0x140043b90: imul r15, rax
    r15 = t156;

    // 0x140043b94: xor r15, rbx
    r15 = t157;

    // 0x140043ba1: imul rax, r15
    rax = t158;

    // 0x140043baf: xor r8, rax
    r8 = t159;

    // 0x140043bb2: xor r13d, r13d
    r13 = 0x0;

    // 0x140043bb5: lea r14, [rsp + 0x30]
    r14 = 0x7fff001feec0;

    // 0x140043bba: mov rcx, r14
    rcx = v8541;

    // 0x14027c200: mov rax, rcx
    rax = v8543;

    // 0x14027c219: movlhps xmm0, xmm0
    zmm0 = 0x0;

    // 0x140272012: sub rsp, 0x10
    rsp = 0x7fff001fee00;

    // 0x14027201c: mov r9d, eax
    r9 = 0xd;

    // 0x140272026: xor r8b, r8b
    r8 = t160;

    // 0x140272029: cpuid
    rax = 0x306a9;
    rdx = 0xbfebfbff;

    // 0x140272040: mov bl, 8
    rbx = 0x2100808;

    // 0x140272042: mov r8b, bl
    r8 = t161;

    // 0x140272051: xor ecx, ecx
    rcx = 0x0;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t162;
    *(uint8_t*)0x7fff001fee4e = t163;
    *(uint8_t*)0x7fff001fee4d = t164;
    *(uint8_t*)0x7fff001fee4c = t165;
    *(uint8_t*)0x7fff001fee4b = t166;
    *(uint8_t*)0x7fff001fee4a = t167;
    *(uint8_t*)0x7fff001fee49 = t168;
    *(uint64_t*)0x7fff001fee48 = v2048;

    // 0x14038d068: movups xmmword ptr [rsp + 0x18], xmm2
    *(uint128_t*)0x7fff001fee50 = 0x0;

    // 0x14038d06d: movups xmmword ptr [rsp + 0x28], xmm12
    *(uint128_t*)0x7fff001fee60 = 0x0;

    // 0x14038d073: mov qword ptr [rsp + 0x38], r8
    *(uint8_t*)0x7fff001fee77 = t169;
    *(uint8_t*)0x7fff001fee76 = t170;
    *(uint8_t*)0x7fff001fee75 = t171;
    *(uint8_t*)0x7fff001fee74 = t172;
    *(uint8_t*)0x7fff001fee73 = t173;
    *(uint8_t*)0x7fff001fee72 = t174;
    *(uint8_t*)0x7fff001fee71 = t175;
    *(uint64_t*)0x7fff001fee70 = v2050;

    // 0x14038d078: movups xmmword ptr [rsp + 0x40], xmm9
    *(uint128_t*)0x7fff001fee78 = 0x0;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t176;
    *(uint8_t*)0x7fff001fee96 = t177;
    *(uint8_t*)0x7fff001fee95 = t178;
    *(uint8_t*)0x7fff001fee94 = t179;
    *(uint8_t*)0x7fff001fee93 = t180;
    *(uint8_t*)0x7fff001fee92 = t181;
    *(uint8_t*)0x7fff001fee91 = t182;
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
    *(uint8_t*)0x7fff001feecf = t183;
    *(uint8_t*)0x7fff001feece = t184;
    *(uint8_t*)0x7fff001feecd = t185;
    *(uint8_t*)0x7fff001feecc = t186;
    *(uint8_t*)0x7fff001feecb = t187;
    *(uint8_t*)0x7fff001feeca = t188;
    *(uint8_t*)0x7fff001feec9 = t189;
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
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t190;
    *(uint8_t*)0x7fff001fee26 = t191;
    *(uint8_t*)0x7fff001fee25 = t192;
    *(uint8_t*)0x7fff001fee24 = t193;
    *(uint8_t*)0x7fff001fee23 = t194;
    *(uint8_t*)0x7fff001fee22 = t195;
    *(uint8_t*)0x7fff001fee21 = t196;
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
    *(uint8_t*)0x7fff001fef2f = t197;
    *(uint8_t*)0x7fff001fef2e = t198;
    *(uint8_t*)0x7fff001fef2d = t199;
    *(uint8_t*)0x7fff001fef2c = t200;
    *(uint8_t*)0x7fff001fef2b = t201;
    *(uint8_t*)0x7fff001fef2a = t202;
    *(uint8_t*)0x7fff001fef29 = t203;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t204;
    *(uint8_t*)0x7fff001fef3e = t205;
    *(uint8_t*)0x7fff001fef3d = t206;
    *(uint8_t*)0x7fff001fef3c = t207;
    *(uint8_t*)0x7fff001fef3b = t208;
    *(uint8_t*)0x7fff001fef3a = t209;
    *(uint8_t*)0x7fff001fef39 = t210;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t211;
    *(uint8_t*)0x7fff001fef46 = t212;
    *(uint8_t*)0x7fff001fef45 = t213;
    *(uint8_t*)0x7fff001fef44 = t214;
    *(uint8_t*)0x7fff001fef43 = t215;
    *(uint8_t*)0x7fff001fef42 = t216;
    *(uint8_t*)0x7fff001fef41 = t217;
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
    *(uint8_t*)0x7fff001fef67 = t218;
    *(uint8_t*)0x7fff001fef66 = t219;
    *(uint8_t*)0x7fff001fef65 = t220;
    *(uint8_t*)0x7fff001fef64 = t221;
    *(uint8_t*)0x7fff001fef63 = t222;
    *(uint8_t*)0x7fff001fef62 = t223;
    *(uint8_t*)0x7fff001fef61 = t224;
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

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t225;
    *(uint8_t*)0x7fff001fef96 = t226;
    *(uint8_t*)0x7fff001fef95 = t227;
    *(uint8_t*)0x7fff001fef94 = t228;
    *(uint8_t*)0x7fff001fef93 = t229;
    *(uint8_t*)0x7fff001fef92 = t230;
    *(uint8_t*)0x7fff001fef91 = t231;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t232;
    *(uint8_t*)0x7fff001fef9e = t233;
    *(uint8_t*)0x7fff001fef9d = t234;
    *(uint8_t*)0x7fff001fef9c = t235;
    *(uint8_t*)0x7fff001fef9b = t236;
    *(uint8_t*)0x7fff001fef9a = t237;
    *(uint8_t*)0x7fff001fef99 = t238;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t239;
    *(uint8_t*)0x7fff001fefb6 = t240;
    *(uint8_t*)0x7fff001fefb5 = t241;
    *(uint8_t*)0x7fff001fefb4 = t242;
    *(uint8_t*)0x7fff001fefb3 = t243;
    *(uint8_t*)0x7fff001fefb2 = t244;
    *(uint8_t*)0x7fff001fefb1 = t245;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14038d15a: movups xmmword ptr [rsp + 0x180], xmm1
    *(uint128_t*)0x7fff001fefb8 = 0x0;

    // 0x14038d162: movups xmmword ptr [rsp + 0x190], xmm13
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x14045f350: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14015a8fa: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14015a90b: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x140fd0031: push rbp
    *(uint8_t*)0x7fff001fee37 = t218;
    *(uint8_t*)0x7fff001fee36 = t219;
    *(uint8_t*)0x7fff001fee35 = t220;
    *(uint8_t*)0x7fff001fee34 = t221;
    *(uint8_t*)0x7fff001fee33 = t222;
    *(uint8_t*)0x7fff001fee32 = t223;
    *(uint8_t*)0x7fff001fee31 = t224;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140fd004f: mov qword ptr [rbp - 0xc0], r8
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v2796;

    // 0x140fd0075: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x77bbe026076255e1;

    // 0x140fd0078: setb byte ptr [rbp - 4]
    *(uint8_t*)0x7fff001fee2c = 0x0;

    // 0x140fd0088: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x77bbe026076255e2;

    // 0x140fd009e: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x9039d295ccb311f4;

    // 0x140fd00b2: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x9039d295ccb311f3;

    // 0x140fd00bd: mov qword ptr [rbp - 0x170], rcx
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v2888;

    // 0x140fd00ee: mov qword ptr [rbp - 0x28], r10
    *(uint64_t*)0x7fff001fee08 = v2944;

    // 0x140fd00f5: mov qword ptr [rbp - 0x190], rdx
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint64_t*)0x7fff001feca0 = v2963;

    // 0x140fd010f: mov qword ptr [rbp - 0x1a0], rdi
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x0;
    *(uint8_t*)0x7fff001fec94 = 0x1;
    *(uint8_t*)0x7fff001fec93 = 0x40;
    *(uint8_t*)0x7fff001fec92 = 0x0;
    *(uint8_t*)0x7fff001fec91 = 0x3d;
    *(uint64_t*)0x7fff001fec90 = v2916;

    // 0x140fd0132: mov qword ptr [rbp - 0x198], rax
    *(uint8_t*)0x7fff001fec9f = t246;
    *(uint8_t*)0x7fff001fec9e = t247;
    *(uint8_t*)0x7fff001fec9d = t248;
    *(uint8_t*)0x7fff001fec9c = t249;
    *(uint8_t*)0x7fff001fec9b = t250;
    *(uint8_t*)0x7fff001fec9a = t251;
    *(uint8_t*)0x7fff001fec99 = t252;
    *(uint64_t*)0x7fff001fec98 = v3022;

    // 0x140fd0160: mov qword ptr [rbp - 0x50], r14
    *(uint64_t*)0x7fff001fede0 = v2874;

    // 0x140fd0170: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x7f;
    *(uint8_t*)0x7fff001fed84 = 0xff;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x1f;
    *(uint8_t*)0x7fff001fed81 = 0xf0;
    *(uint64_t*)0x7fff001fed80 = v3085;

    // 0x140fd019a: cmp rbx, rdi
    *(bytes<0>*)<sym> = 0x20575187c2051520;

    // 0x140fd021b: mov qword ptr [rbp - 0x70], r9
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v2853;

    // 0x140fd0226: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v3314;

    // 0x140fd023a: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v3343;

    // 0x140fd0279: mov qword ptr [rbp - 0x30], rbx
    *(uint64_t*)0x7fff001fee00 = v2809;

    // 0x140fd02aa: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v3478;

    // 0x140fd0345: mov qword ptr [rbp - 0x40], r11
    *(uint64_t*)0x7fff001fedf0 = v3161;

    // 0x140fd0358: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v3700;

    // 0x140fd035f: mov qword ptr [rbp - 0x188], rsi
    *(uint8_t*)0x7fff001fecaf = 0xf3;
    *(uint8_t*)0x7fff001fecae = 0xdf;
    *(uint8_t*)0x7fff001fecad = 0x71;
    *(uint8_t*)0x7fff001fecac = 0x1c;
    *(uint8_t*)0x7fff001fecab = 0xa5;
    *(uint8_t*)0x7fff001fecaa = 0xaa;
    *(uint8_t*)0x7fff001feca9 = 0xde;
    *(uint64_t*)0x7fff001feca8 = v3715;

    // 0x140fd0382: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xa0f78921f2fb7827;

    // 0x140fd038a: mov dword ptr [rbp - 0x68], edx
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint8_t*)0x7fff001fedc8 = 0x0;
    *(uint32_t*)0x7fff001fedc8 = 0x0;

    // 0x140fd0397: mov qword ptr [rbp - 0x140], r9
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x60;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x4;
    *(uint64_t*)0x7fff001fecf0 = v3497;

    // 0x140fd03d0: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x600dc88e3131b128;

    // 0x140fd03d7: mov byte ptr [rbp - 3], r11b
    *(uint8_t*)0x7fff001fee2d = 0x0;

    // 0x140fd041c: cmp r13, rax
    *(bytes<0>*)<sym> = 0xdfb38b8f49a1712;

    // 0x140fd0422: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = 0xa7;
    *(uint8_t*)0x7fff001fed7e = 0xaa;
    *(uint8_t*)0x7fff001fed7d = 0xdc;
    *(uint8_t*)0x7fff001fed7c = 0x4a;
    *(uint8_t*)0x7fff001fed7b = 0xe9;
    *(uint8_t*)0x7fff001fed7a = 0xdc;
    *(uint8_t*)0x7fff001fed79 = 0xea;
    *(uint64_t*)0x7fff001fed78 = v3953;

    // 0x140fd0429: mov qword ptr [rbp - 0x138], r15
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x7f;
    *(uint8_t*)0x7fff001fecfc = 0xff;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x1f;
    *(uint8_t*)0x7fff001fecf9 = 0xee;
    *(uint64_t*)0x7fff001fecf8 = v2792;

    // 0x140fd0434: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = t253;
    *(uint8_t*)0x7fff001fed5e = t254;
    *(uint8_t*)0x7fff001fed5d = t255;
    *(uint8_t*)0x7fff001fed5c = t256;
    *(uint8_t*)0x7fff001fed5b = t257;
    *(uint8_t*)0x7fff001fed5a = t258;
    *(uint8_t*)0x7fff001fed59 = t259;
    *(uint64_t*)0x7fff001fed58 = v3977;

    // 0x140fd043f: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v3990;

    // 0x140fd044a: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v4003;

    // 0x140fd0455: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = t260;
    *(uint8_t*)0x7fff001fed1e = t261;
    *(uint8_t*)0x7fff001fed1d = t262;
    *(uint8_t*)0x7fff001fed1c = t263;
    *(uint8_t*)0x7fff001fed1b = t264;
    *(uint8_t*)0x7fff001fed1a = t265;
    *(uint8_t*)0x7fff001fed19 = t266;
    *(uint64_t*)0x7fff001fed18 = v4016;

    // 0x140fd0460: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = t267;
    *(uint8_t*)0x7fff001fed06 = t268;
    *(uint8_t*)0x7fff001fed05 = t269;
    *(uint8_t*)0x7fff001fed04 = t270;
    *(uint8_t*)0x7fff001fed03 = t271;
    *(uint8_t*)0x7fff001fed02 = t272;
    *(uint8_t*)0x7fff001fed01 = t273;
    *(uint64_t*)0x7fff001fed00 = v4029;

    // 0x140fd046e: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t274;
    *(uint8_t*)0x7fff001fedb6 = t275;
    *(uint8_t*)0x7fff001fedb5 = t276;
    *(uint8_t*)0x7fff001fedb4 = t277;
    *(uint8_t*)0x7fff001fedb3 = t278;
    *(uint8_t*)0x7fff001fedb2 = t279;
    *(uint8_t*)0x7fff001fedb1 = t280;
    *(uint64_t*)0x7fff001fedb0 = v4042;

    // 0x140fd0479: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = t281;
    *(uint8_t*)0x7fff001fecee = t282;
    *(uint8_t*)0x7fff001feced = t283;
    *(uint8_t*)0x7fff001fecec = t284;
    *(uint8_t*)0x7fff001feceb = t285;
    *(uint8_t*)0x7fff001fecea = t286;
    *(uint8_t*)0x7fff001fece9 = t287;
    *(uint64_t*)0x7fff001fece8 = v4055;

    // 0x140fd0487: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = t288;
    *(uint8_t*)0x7fff001fed9e = t289;
    *(uint8_t*)0x7fff001fed9d = t290;
    *(uint8_t*)0x7fff001fed9c = t291;
    *(uint8_t*)0x7fff001fed9b = t292;
    *(uint8_t*)0x7fff001fed9a = t293;
    *(uint8_t*)0x7fff001fed99 = t294;
    *(uint64_t*)0x7fff001fed98 = v4068;

    // 0x140fd0495: mov qword ptr [rbp - 0x160], rcx
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v4081;

    // 0x140fd04a3: mov qword ptr [rbp - 0x158], rcx
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v4094;

    // 0x140fd04b1: mov qword ptr [rbp - 0x168], rcx
    *(uint8_t*)0x7fff001feccf = t295;
    *(uint8_t*)0x7fff001fecce = t296;
    *(uint8_t*)0x7fff001feccd = t297;
    *(uint8_t*)0x7fff001feccc = t298;
    *(uint8_t*)0x7fff001feccb = t299;
    *(uint8_t*)0x7fff001fecca = t300;
    *(uint8_t*)0x7fff001fecc9 = t301;
    *(uint64_t*)0x7fff001fecc8 = v4107;

    // 0x140fd04bf: mov qword ptr [rbp - 0x180], rcx
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint64_t*)0x7fff001fecb0 = v4120;

    // 0x140fd04cd: mov qword ptr [rbp - 0x178], rcx
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint64_t*)0x7fff001fecb8 = v4133;

    // 0x140fd04e6: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v4150;

    // 0x140fd04f7: mov dword ptr [rbp - 0x64], edx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint32_t*)0x7fff001fedcc = 0x0;

    // 0x140fd056c: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v4309;

    // 0x140fd057e: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v4335;

    // 0x140fd05aa: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x2ae3900bd679f66a;

    // 0x140fd05b0: mov qword ptr [rbp - 0x120], rdx
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v4400;

    // 0x140fd05bd: mov dword ptr [rbp - 0x60], ebx
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint8_t*)0x7fff001fedd0 = 0x0;
    *(uint32_t*)0x7fff001fedd0 = 0x0;

    // 0x140fd05fe: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xbec38630ae11e4c7;

    // 0x140fd0604: mov qword ptr [rbp - 0x100], rdx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v4503;

    // 0x140fd060f: mov byte ptr [rbp - 2], r12b
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x140fd0620: mov qword ptr [rbp - 0xa8], rdi
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v4180;

    // 0x140fd0664: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xa89f04e91c909146;

    // 0x140fd066a: mov qword ptr [rbp - 0xf8], rdx
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v4635;

    // 0x140fd0678: mov dword ptr [rbp - 0x5c], r10d
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint32_t*)0x7fff001fedd4 = 0x0;

    // 0x140fd06ae: mov qword ptr [rbp - 0x150], rdi
    *(uint8_t*)0x7fff001fece7 = 0xab;
    *(uint8_t*)0x7fff001fece6 = 0x62;
    *(uint8_t*)0x7fff001fece5 = 0xf8;
    *(uint8_t*)0x7fff001fece4 = 0x7a;
    *(uint8_t*)0x7fff001fece3 = 0x49;
    *(uint8_t*)0x7fff001fece2 = 0x25;
    *(uint8_t*)0x7fff001fece1 = 0x63;
    *(uint64_t*)0x7fff001fece0 = v4714;

    // 0x140fd06d1: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v4762;

    // 0x140fd0779: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v4952;

    // 0x140fd0781: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v4965;

    // 0x140fd0797: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = 0x5f;
    *(uint8_t*)0x7fff001fed46 = 0x4e;
    *(uint8_t*)0x7fff001fed45 = 0x81;
    *(uint8_t*)0x7fff001fed44 = 0xae;
    *(uint8_t*)0x7fff001fed43 = 0x1e;
    *(uint8_t*)0x7fff001fed42 = 0xed;
    *(uint8_t*)0x7fff001fed41 = 0x80;
    *(uint64_t*)0x7fff001fed40 = v4996;

    // 0x140fd07a4: mov qword ptr [rbp - 0x58], rdx
    *(uint64_t*)0x7fff001fedd8 = v5014;

    // 0x140fd07dd: mov qword ptr [r10 + rcx], r11
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x4;
    *(uint8_t*)0x7fff001ff009 = 0x3b;
    *(uint64_t*)0x7fff001ff008 = v5077;

    // 0x140fd07f8: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = 0x7;
    *(uint8_t*)0x7fff001fed4e = 0xb7;
    *(uint8_t*)0x7fff001fed4d = 0x60;
    *(uint8_t*)0x7fff001fed4c = 0xca;
    *(uint8_t*)0x7fff001fed4b = 0xc0;
    *(uint8_t*)0x7fff001fed4a = 0x5d;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v5110;

    // 0x140fd0802: mov byte ptr [rbp - 1], bl
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x140fd084f: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = 0xa1;
    *(uint8_t*)0x7fff001fed56 = 0xfb;
    *(uint8_t*)0x7fff001fed55 = 0x1e;
    *(uint8_t*)0x7fff001fed54 = 0x42;
    *(uint8_t*)0x7fff001fed53 = 0xa8;
    *(uint8_t*)0x7fff001fed52 = 0x1d;
    *(uint8_t*)0x7fff001fed51 = 0x72;
    *(uint64_t*)0x7fff001fed50 = v5221;

    // 0x140fd0859: mov dword ptr [rbp - 0x34], edx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint32_t*)0x7fff001fedfc = 0x0;

    // 0x140fd088b: mov qword ptr [rbp - 0x128], r10
    *(uint8_t*)0x7fff001fed0f = 0x15;
    *(uint8_t*)0x7fff001fed0e = 0x67;
    *(uint8_t*)0x7fff001fed0d = 0x49;
    *(uint8_t*)0x7fff001fed0c = 0x60;
    *(uint8_t*)0x7fff001fed0b = 0xc7;
    *(uint8_t*)0x7fff001fed0a = 0x18;
    *(uint8_t*)0x7fff001fed09 = 0x17;
    *(uint64_t*)0x7fff001fed08 = v5301;

    // 0x140fd08c3: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x12;
    *(uint8_t*)0x7fff001fedea = 0xea;
    *(uint8_t*)0x7fff001fede9 = 0x8;
    *(uint64_t*)0x7fff001fede8 = v5367;

    // 0x140fd08d4: mov ecx, edx
    *(bytes<0>*)<sym> = t302;

    // 0x140fd090d: mov ecx, r11d
    *(bytes<0>*)<sym> = t303;

    // 0x140fd094b: mov ecx, edx
    *(bytes<0>*)<sym> = t304;

    // 0x140fd097b: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5579;

    // 0x140fd09a8: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v5634;

    // 0x140fd09de: mov ecx, edx
    *(bytes<0>*)<sym> = t305;

    // 0x140fd09fa: cmp r14, rcx
    *(bytes<0>*)<sym> = t306;

    // 0x140fd0a05: movzx ecx, r9b
    *(bytes<0>*)<sym> = t307;
    *(bytes<0>*)<sym> = t308;

    // 0x140fd0a09: and eax, ecx
    *(bytes<0>*)<sym> = t309;

    // 0x140fd0a32: mov ecx, edx
    *(bytes<0>*)<sym> = t310;

    // 0x140fd0a41: mov qword ptr [rbp - 0xc8], rsi
    *(uint8_t*)0x7fff001fed6f = t311;
    *(uint8_t*)0x7fff001fed6e = t312;
    *(uint8_t*)0x7fff001fed6d = t313;
    *(uint8_t*)0x7fff001fed6c = t314;
    *(uint8_t*)0x7fff001fed6b = t315;
    *(uint8_t*)0x7fff001fed6a = t316;
    *(uint8_t*)0x7fff001fed69 = t317;
    *(uint64_t*)0x7fff001fed68 = v5816;

    // 0x140fd0a86: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t318;
    *(uint8_t*)0x7fff001fee1e = t319;
    *(uint8_t*)0x7fff001fee1d = t320;
    *(uint8_t*)0x7fff001fee1c = t321;
    *(uint8_t*)0x7fff001fee1b = t322;
    *(uint8_t*)0x7fff001fee1a = t323;
    *(uint8_t*)0x7fff001fee19 = t324;
    *(uint64_t*)0x7fff001fee18 = v5910;

    // 0x140fd0c07: or eax, r11d
    *(bytes<0>*)<sym> = t325;

    // 0x140fd0c0f: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t326;
    *(uint8_t*)0x7fff001fedde = t327;
    *(uint8_t*)0x7fff001feddd = t328;
    *(uint8_t*)0x7fff001feddc = t329;
    *(uint8_t*)0x7fff001feddb = t330;
    *(uint8_t*)0x7fff001fedda = t331;
    *(uint8_t*)0x7fff001fedd9 = t332;
    *(uint64_t*)0x7fff001fedd8 = v6452;

    // 0x140fd0c64: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v6523;

    // 0x140fd0ce7: mov qword ptr [rbp - 0xd0], r13
    *(uint8_t*)0x7fff001fed67 = t333;
    *(uint8_t*)0x7fff001fed66 = t334;
    *(uint8_t*)0x7fff001fed65 = t335;
    *(uint8_t*)0x7fff001fed64 = t336;
    *(uint8_t*)0x7fff001fed63 = t337;
    *(uint8_t*)0x7fff001fed62 = t338;
    *(uint8_t*)0x7fff001fed61 = t339;
    *(uint64_t*)0x7fff001fed60 = v6450;

    // 0x140fd0cf8: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = t340;
    *(uint8_t*)0x7fff001fedf6 = t341;
    *(uint8_t*)0x7fff001fedf5 = t342;
    *(uint8_t*)0x7fff001fedf4 = t343;
    *(uint8_t*)0x7fff001fedf3 = t344;
    *(uint8_t*)0x7fff001fedf2 = t345;
    *(uint8_t*)0x7fff001fedf1 = t346;
    *(uint64_t*)0x7fff001fedf0 = v6717;

    // 0x140fd0db2: mov qword ptr [rbx], r13
    *(uint8_t*)0x7fff001fee47 = t347;
    *(uint8_t*)0x7fff001fee46 = t348;
    *(uint8_t*)0x7fff001fee45 = t349;
    *(uint8_t*)0x7fff001fee44 = t350;
    *(uint8_t*)0x7fff001fee43 = t351;
    *(uint8_t*)0x7fff001fee42 = t352;
    *(uint8_t*)0x7fff001fee41 = t353;
    *(uint64_t*)0x7fff001fee40 = v6916;

    // 0x140fd0db5: mov qword ptr [rbx + 8], rsi
    *(uint8_t*)0x7fff001fee4f = t354;
    *(uint8_t*)0x7fff001fee4e = t355;
    *(uint8_t*)0x7fff001fee4d = t356;
    *(uint8_t*)0x7fff001fee4c = t357;
    *(uint8_t*)0x7fff001fee4b = t358;
    *(uint8_t*)0x7fff001fee4a = t359;
    *(uint8_t*)0x7fff001fee49 = t360;
    *(uint64_t*)0x7fff001fee48 = v6294;

    // 0x140fd0dbd: mov qword ptr [rbx + 0x10], rsi
    *(uint64_t*)0x7fff001fee50 = v6940;

    // 0x140fd0dc1: mov qword ptr [rbx + 0x18], rax
    *(uint64_t*)0x7fff001fee58 = v6549;

    // 0x140fd0dc5: mov qword ptr [rbx + 0x30], r10
    *(uint8_t*)0x7fff001fee77 = t361;
    *(uint8_t*)0x7fff001fee76 = t362;
    *(uint8_t*)0x7fff001fee75 = t363;
    *(uint8_t*)0x7fff001fee74 = t364;
    *(uint8_t*)0x7fff001fee73 = t365;
    *(uint8_t*)0x7fff001fee72 = t366;
    *(uint8_t*)0x7fff001fee71 = t367;
    *(uint64_t*)0x7fff001fee70 = v6747;

    // 0x140fd0dc9: mov qword ptr [rbx + 0x48], r11
    *(uint8_t*)0x7fff001fee8f = t368;
    *(uint8_t*)0x7fff001fee8e = t369;
    *(uint8_t*)0x7fff001fee8d = t370;
    *(uint8_t*)0x7fff001fee8c = t371;
    *(uint8_t*)0x7fff001fee8b = t372;
    *(uint8_t*)0x7fff001fee8a = t373;
    *(uint8_t*)0x7fff001fee89 = t374;
    *(uint64_t*)0x7fff001fee88 = v6892;

    // 0x140fd0dcd: mov qword ptr [rbx + 0x50], r14
    *(uint8_t*)0x7fff001fee97 = t375;
    *(uint8_t*)0x7fff001fee96 = t376;
    *(uint8_t*)0x7fff001fee95 = t377;
    *(uint8_t*)0x7fff001fee94 = t378;
    *(uint8_t*)0x7fff001fee93 = t379;
    *(uint8_t*)0x7fff001fee92 = t380;
    *(uint8_t*)0x7fff001fee91 = t381;
    *(uint64_t*)0x7fff001fee90 = v6877;

    // 0x140fd0e05: mov qword ptr [rbx + 0x88], rax
    *(uint8_t*)0x7fff001feecf = t382;
    *(uint8_t*)0x7fff001feece = t383;
    *(uint8_t*)0x7fff001feecd = t384;
    *(uint8_t*)0x7fff001feecc = t385;
    *(uint8_t*)0x7fff001feecb = t386;
    *(uint8_t*)0x7fff001feeca = t387;
    *(uint8_t*)0x7fff001feec9 = t388;
    *(uint64_t*)0x7fff001feec8 = v7042;

    // 0x140fd0e44: cmp rsi, r10
    *(bytes<0>*)<sym> = 0x0;

    // 0x140fd0e4d: cmp rsi, rax
    *(bytes<0>*)<sym> = v7091;

    // 0x140fd0e9b: mov qword ptr [r11 + 0xe8], rdx
    *(uint8_t*)0x7fff001fef2f = t389;
    *(uint8_t*)0x7fff001fef2e = t390;
    *(uint8_t*)0x7fff001fef2d = t391;
    *(uint8_t*)0x7fff001fef2c = t392;
    *(uint8_t*)0x7fff001fef2b = t393;
    *(uint8_t*)0x7fff001fef2a = t394;
    *(uint8_t*)0x7fff001fef29 = t395;
    *(uint64_t*)0x7fff001fef28 = v7239;

    // 0x140fd0f14: mov qword ptr [r11 + 0xf0], rdx
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v7362;

    // 0x140fd0f3e: mov qword ptr [r11 + 0x120], rdx
    *(uint8_t*)0x7fff001fef67 = t396;
    *(uint8_t*)0x7fff001fef66 = t397;
    *(uint8_t*)0x7fff001fef65 = t398;
    *(uint8_t*)0x7fff001fef64 = t399;
    *(uint8_t*)0x7fff001fef63 = t400;
    *(uint8_t*)0x7fff001fef62 = t401;
    *(uint8_t*)0x7fff001fef61 = t402;
    *(uint64_t*)0x7fff001fef60 = v7397;

    // 0x140fd0f62: mov qword ptr [r11 + 0x158], rdi
    *(uint8_t*)0x7fff001fef9f = t403;
    *(uint8_t*)0x7fff001fef9e = t404;
    *(uint8_t*)0x7fff001fef9d = t405;
    *(uint8_t*)0x7fff001fef9c = t406;
    *(uint8_t*)0x7fff001fef9b = t407;
    *(uint8_t*)0x7fff001fef9a = t408;
    *(uint8_t*)0x7fff001fef99 = t409;
    *(uint64_t*)0x7fff001fef98 = v7422;

    // 0x140fd0fc7: mov qword ptr [r11 + 0x160], rax
    *(uint64_t*)0x7fff001fefa0 = v7498;

    // 0x140fd0fce: mov qword ptr [r11 + 0x168], rdx
    *(uint64_t*)0x7fff001fefa8 = v7511;

    // 0x140fd1053: mov qword ptr [r11 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t410;
    *(uint8_t*)0x7fff001fefb6 = t411;
    *(uint8_t*)0x7fff001fefb5 = t412;
    *(uint8_t*)0x7fff001fefb4 = t413;
    *(uint8_t*)0x7fff001fefb3 = t414;
    *(uint8_t*)0x7fff001fefb2 = t415;
    *(uint8_t*)0x7fff001fefb1 = t416;
    *(uint64_t*)0x7fff001fefb0 = v7683;

    // 0x140fd10ba: mov qword ptr [r11 + 0x178], rax
    *(uint64_t*)0x7fff001fefb8 = v7755;

    // 0x140fd10c1: mov qword ptr [r11 + 0x180], rdx
    *(uint64_t*)0x7fff001fefc0 = v7774;

    // 0x140fd115c: mov qword ptr [r11 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t417;
    *(uint8_t*)0x7fff001fefde = t418;
    *(uint8_t*)0x7fff001fefdd = t419;
    *(uint8_t*)0x7fff001fefdc = t420;
    *(uint8_t*)0x7fff001fefdb = t421;
    *(uint8_t*)0x7fff001fefda = t422;
    *(uint8_t*)0x7fff001fefd9 = t423;
    *(uint64_t*)0x7fff001fefd8 = v7938;

    // 0x1403ae670: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3a;
    *(uint8_t*)0x7fff001fee39 = 0xe6;
    *(uint64_t*)0x7fff001fee38 = 0x1403ae675;

    // 0x1403ae67d: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3a;
    *(uint8_t*)0x7fff001feff9 = 0xe6;
    *(uint64_t*)0x7fff001feff8 = 0x1403ae681;

    // 0x140043b16: push r15
    *(uint8_t*)0x7fff001feff7 = t424;
    *(uint8_t*)0x7fff001feff6 = t425;
    *(uint8_t*)0x7fff001feff5 = t426;
    *(uint8_t*)0x7fff001feff4 = t427;
    *(uint8_t*)0x7fff001feff3 = t428;
    *(uint8_t*)0x7fff001feff2 = t429;
    *(uint8_t*)0x7fff001feff1 = t430;
    *(uint64_t*)0x7fff001feff0 = v8231;

    // 0x140043b18: push r14
    *(uint8_t*)0x7fff001fefef = t431;
    *(uint8_t*)0x7fff001fefee = t432;
    *(uint8_t*)0x7fff001fefed = t433;
    *(uint8_t*)0x7fff001fefec = t434;
    *(uint8_t*)0x7fff001fefeb = t435;
    *(uint8_t*)0x7fff001fefea = t436;
    *(uint8_t*)0x7fff001fefe9 = t437;
    *(uint64_t*)0x7fff001fefe8 = v8207;

    // 0x140043b1a: push r13
    *(uint8_t*)0x7fff001fefe7 = t438;
    *(uint8_t*)0x7fff001fefe6 = t439;
    *(uint8_t*)0x7fff001fefe5 = t440;
    *(uint8_t*)0x7fff001fefe4 = t441;
    *(uint8_t*)0x7fff001fefe3 = t442;
    *(uint8_t*)0x7fff001fefe2 = t443;
    *(uint8_t*)0x7fff001fefe1 = t444;
    *(uint64_t*)0x7fff001fefe0 = v8229;

    // 0x140043b1c: push r12
    *(uint8_t*)0x7fff001fefdf = t445;
    *(uint8_t*)0x7fff001fefde = t446;
    *(uint8_t*)0x7fff001fefdd = t447;
    *(uint8_t*)0x7fff001fefdc = t448;
    *(uint8_t*)0x7fff001fefdb = t449;
    *(uint8_t*)0x7fff001fefda = t450;
    *(uint8_t*)0x7fff001fefd9 = t451;
    *(uint64_t*)0x7fff001fefd8 = v8205;

    // 0x140043b1e: push rsi
    *(uint8_t*)0x7fff001fefd7 = t452;
    *(uint8_t*)0x7fff001fefd6 = t453;
    *(uint8_t*)0x7fff001fefd5 = t454;
    *(uint8_t*)0x7fff001fefd4 = t455;
    *(uint8_t*)0x7fff001fefd3 = t456;
    *(uint8_t*)0x7fff001fefd2 = t457;
    *(uint8_t*)0x7fff001fefd1 = t458;
    *(uint64_t*)0x7fff001fefd0 = v8215;

    // 0x140043b1f: push rdi
    *(uint8_t*)0x7fff001fefcf = t459;
    *(uint8_t*)0x7fff001fefce = t460;
    *(uint8_t*)0x7fff001fefcd = t461;
    *(uint8_t*)0x7fff001fefcc = t462;
    *(uint8_t*)0x7fff001fefcb = t463;
    *(uint8_t*)0x7fff001fefca = t464;
    *(uint8_t*)0x7fff001fefc9 = t465;
    *(uint64_t*)0x7fff001fefc8 = v8247;

    // 0x140043b20: push rbx
    *(uint8_t*)0x7fff001fefc7 = t466;
    *(uint8_t*)0x7fff001fefc6 = t467;
    *(uint8_t*)0x7fff001fefc5 = t468;
    *(uint8_t*)0x7fff001fefc4 = t469;
    *(uint8_t*)0x7fff001fefc3 = t470;
    *(uint8_t*)0x7fff001fefc2 = t471;
    *(uint8_t*)0x7fff001fefc1 = t472;
    *(uint64_t*)0x7fff001fefc0 = v8245;

    // 0x140043b28: movdqa xmmword ptr [rsp + 0x120], xmm10
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x0;
    *(uint8_t*)0x7fff001fefbb = 0x0;
    *(uint8_t*)0x7fff001fefba = 0x0;
    *(uint8_t*)0x7fff001fefb9 = 0x0;
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint128_t*)0x7fff001fefb0 = 0x0;

    // 0x140043b32: movdqa xmmword ptr [rsp + 0x110], xmm9
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x140043b3c: movdqa xmmword ptr [rsp + 0x100], xmm8
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint128_t*)0x7fff001fef90 = 0x0;

    // 0x140043b46: movdqa xmmword ptr [rsp + 0xf0], xmm7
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

    // 0x140043b4f: movdqa xmmword ptr [rsp + 0xe0], xmm6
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

    // 0x140043bbf: call 0x14027c200
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x0;
    *(uint8_t*)0x7fff001fee8c = 0x1;
    *(uint8_t*)0x7fff001fee8b = 0x40;
    *(uint8_t*)0x7fff001fee8a = 0x4;
    *(uint8_t*)0x7fff001fee89 = 0x3b;
    *(uint64_t*)0x7fff001fee88 = 0x140043bc4;

    // 0x14027c21c: cmp r8, 0x40
    *(bytes<0>*)<sym> = t473;

    // 0x14027c222: test byte ptr [rip + 0xab017], 2
    *(bytes<0>*)<sym> = 0x2;

    // 0x14027c22b: cmp r8, 0x320
    *(bytes<0>*)<sym> = t474;

    // 0x14027c340: push rdi
    *(uint8_t*)0x7fff001fee87 = t475;
    *(uint8_t*)0x7fff001fee86 = t476;
    *(uint8_t*)0x7fff001fee85 = t477;
    *(uint8_t*)0x7fff001fee84 = t478;
    *(uint8_t*)0x7fff001fee83 = t479;
    *(uint8_t*)0x7fff001fee82 = t480;
    *(uint8_t*)0x7fff001fee81 = t481;
    *(uint64_t*)0x7fff001fee80 = v8462;

    // 0x14027c341: test byte ptr [rip + 0xaaef8], 1
    *(bytes<0>*)<sym> = 0x0;

    // 0x14027c37c: call 0x14027c3c0
    *(uint8_t*)0x7fff001fee7f = 0x0;
    *(uint8_t*)0x7fff001fee7e = 0x0;
    *(uint8_t*)0x7fff001fee7d = 0x0;
    *(uint8_t*)0x7fff001fee7c = 0x1;
    *(uint8_t*)0x7fff001fee7b = 0x40;
    *(uint8_t*)0x7fff001fee7a = 0x27;
    *(uint8_t*)0x7fff001fee79 = 0xc3;
    *(uint64_t*)0x7fff001fee78 = 0x14027c381;

    // 0x14027c3c0: push r9
    *(uint8_t*)0x7fff001fee77 = 0x1;
    *(uint8_t*)0x7fff001fee76 = 0x1;
    *(uint8_t*)0x7fff001fee75 = 0x1;
    *(uint8_t*)0x7fff001fee74 = 0x1;
    *(uint8_t*)0x7fff001fee73 = 0x1;
    *(uint8_t*)0x7fff001fee72 = 0x1;
    *(uint8_t*)0x7fff001fee71 = 0x1;
    *(uint64_t*)0x7fff001fee70 = v8568;

    // 0x14027c3c2: push r8
    *(uint8_t*)0x7fff001fee6f = t482;
    *(uint8_t*)0x7fff001fee6e = t483;
    *(uint8_t*)0x7fff001fee6d = t484;
    *(uint8_t*)0x7fff001fee6c = t485;
    *(uint8_t*)0x7fff001fee6b = t486;
    *(uint8_t*)0x7fff001fee6a = t487;
    *(uint8_t*)0x7fff001fee69 = t488;
    *(uint64_t*)0x7fff001fee68 = v8527;

    // 0x14027c3c4: push rdx
    *(uint8_t*)0x7fff001fee67 = 0x0;
    *(uint8_t*)0x7fff001fee66 = 0x0;
    *(uint8_t*)0x7fff001fee65 = 0x0;
    *(uint8_t*)0x7fff001fee64 = 0x0;
    *(uint8_t*)0x7fff001fee63 = 0x0;
    *(uint8_t*)0x7fff001fee62 = 0x0;
    *(uint8_t*)0x7fff001fee61 = 0x0;
    *(uint64_t*)0x7fff001fee60 = v8570;

    // 0x14027c3c5: push rcx
    *(uint8_t*)0x7fff001fee5f = 0x0;
    *(uint8_t*)0x7fff001fee5e = 0x0;
    *(uint8_t*)0x7fff001fee5d = 0x7f;
    *(uint8_t*)0x7fff001fee5c = 0xff;
    *(uint8_t*)0x7fff001fee5b = 0x0;
    *(uint8_t*)0x7fff001fee5a = 0x1f;
    *(uint8_t*)0x7fff001fee59 = 0xee;
    *(uint64_t*)0x7fff001fee58 = v8543;

    // 0x14027c3c6: push rax
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x7f;
    *(uint8_t*)0x7fff001fee54 = 0xff;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x1f;
    *(uint8_t*)0x7fff001fee51 = 0xee;
    *(uint64_t*)0x7fff001fee50 = v8564;

    // 0x14027c3cb: movaps xmmword ptr [rsp + 0x20], xmm0
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint8_t*)0x7fff001fee47 = 0x0;
    *(uint8_t*)0x7fff001fee46 = 0x0;
    *(uint8_t*)0x7fff001fee45 = 0x0;
    *(uint8_t*)0x7fff001fee44 = 0x0;
    *(uint8_t*)0x7fff001fee43 = 0x0;
    *(uint8_t*)0x7fff001fee42 = 0x0;
    *(uint8_t*)0x7fff001fee41 = 0x0;
    *(uint128_t*)0x7fff001fee40 = 0x0;

    // 0x14027c3d0: call 0x140272010
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x1;
    *(uint8_t*)0x7fff001fee1b = 0x40;
    *(uint8_t*)0x7fff001fee1a = 0x27;
    *(uint8_t*)0x7fff001fee19 = 0xc3;
    *(uint64_t*)0x7fff001fee18 = 0x14027c3d5;

    // 0x140272010: push rbx
    *(uint8_t*)0x7fff001fee17 = t489;
    *(uint8_t*)0x7fff001fee16 = t490;
    *(uint8_t*)0x7fff001fee15 = t491;
    *(uint8_t*)0x7fff001fee14 = t492;
    *(uint8_t*)0x7fff001fee13 = t493;
    *(uint8_t*)0x7fff001fee12 = t494;
    *(uint8_t*)0x7fff001fee11 = t495;
    *(uint64_t*)0x7fff001fee10 = v8464;

    // 0x14027202b: mov dword ptr [rsp], eax
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x3;
    *(uint8_t*)0x7fff001fee01 = 0x6;
    *(uint32_t*)0x7fff001fee00 = 0x306a9;

    // 0x14027202e: mov dword ptr [rsp + 4], ebx
    *(uint8_t*)0x7fff001fee07 = 0x2;
    *(uint8_t*)0x7fff001fee06 = 0x10;
    *(uint8_t*)0x7fff001fee05 = 0x8;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint32_t*)0x7fff001fee04 = 0x2100800;

    // 0x140272032: mov dword ptr [rsp + 8], ecx
    *(uint8_t*)0x7fff001fee0b = 0x7f;
    *(uint8_t*)0x7fff001fee0a = 0xba;
    *(uint8_t*)0x7fff001fee09 = 0xe3;
    *(uint32_t*)0x7fff001fee08 = 0x7fbae3ff;

    // 0x140272036: mov dword ptr [rsp + 0xc], edx
    *(uint8_t*)0x7fff001fee0f = 0xbf;
    *(uint8_t*)0x7fff001fee0e = 0xeb;
    *(uint8_t*)0x7fff001fee0d = 0xfb;
    *(uint8_t*)0x7fff001fee0c = 0xff;
    *(uint32_t*)0x7fff001fee0c = 0xbfebfbff;
```
