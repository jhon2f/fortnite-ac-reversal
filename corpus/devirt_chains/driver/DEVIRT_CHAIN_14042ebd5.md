# Devirtualized pseudocode — chain driver_14042ebd5

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14042ebd5` |
| seed | `0x82247697fb4b6384` |
| insns_emulated | `3779` |
| expected_insns | `1218` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x7d08dd0546897730` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1151 |
| raw mem_writes | 6226 |
| stmts after lifting | 2463 |
| constant-only writes before fold | 1291 |
| constant-only writes after fold  | 1291 |
| byte-stores coalesced | 121 |
| stmts killed by DCE | 691 |
| CSE duplicate RHS avoided | 59 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.64 |

## Final register state (meta.final_regs)

```
   rax = 0x7d08dd05468963aa
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x7d08dd0546897732
```

## CSE common sub-expressions

```
    t1 = concat(v4144, v4145, v4146, v4147, v4148, v4149, v4150, v4898)
    t2 = (v5301 ^ v5297)
    t3 = (v5303 * v5297)
    t4 = (v5314 >> 0x3c)
    t5 = (v5323 >> 0x20)
    t6 = (v5325 >> (zext<64>(extract<7:0>(v5316)) & 0x3f))
    t7 = (v5332 ^ v5310)
    t8 = (v5359 * v5297)
    t9 = (v5372 ^ v5370)
   t10 = (v5374 * v5370)
   t11 = (v5385 >> 0x3c)
   t12 = (v5394 >> 0x20)
   t13 = (v5396 >> (zext<64>(extract<7:0>(v5387)) & 0x3f))
   t14 = (v5403 ^ v5381)
   t15 = (v5410 * v5370)
   t16 = (v5366 ^ v5417)
   t17 = (v5428 ^ v5421)
   t18 = (v5439 ^ v5437)
   t19 = (v5441 * v5437)
   t20 = (v5452 >> 0x3c)
   t21 = (v5461 >> 0x20)
   t22 = (v5463 >> (zext<64>(extract<7:0>(v5454)) & 0x3f))
   t23 = (v5470 ^ v5448)
   t24 = (v5477 * v5437)
   t25 = (v5484 ^ v5417)
   t26 = (v5497 ^ v5495)
   t27 = (v5499 * v5495)
   t28 = (v5510 >> 0x3c)
   t29 = (v5519 >> 0x20)
   t30 = (v5521 >> (zext<64>(extract<7:0>(v5512)) & 0x3f))
   t31 = (v5535 ^ v5488)
   t32 = (v5537 | v5430)
   t33 = (v5528 ^ v5506)
   t34 = (v5551 * v5495)
   t35 = (v5558 ^ v5417)
   t36 = (v5569 ^ v5562)
   t37 = (v5571 | v5544)
   t38 = concat(0x0, ((v5635 == 1) ? 0x1 : 0x0))
   t39 = zext<?>(v5645)
   t40 = zext<?>(v5695)
   t41 = (v5763 * v5696)
   t42 = (v5771 + v5743)
   t43 = (v5787 ^ v5783)
   t44 = (v5789 * v5783)
   t45 = (v5800 >> 0x3c)
   t46 = (v5809 >> 0x20)
   t47 = (v5811 >> (zext<64>(extract<7:0>(v5802)) & 0x3f))
   t48 = (v5818 ^ v5796)
   t49 = (v5834 ^ v5832)
   t50 = (v5836 * v5832)
   t51 = (v5847 >> 0x3c)
   t52 = (v5856 >> 0x20)
   t53 = (v5858 >> (zext<64>(extract<7:0>(v5849)) & 0x3f))
   t54 = (v5825 * v5783)
   t55 = (v5865 ^ v5843)
   t56 = (v5876 * v5832)
   t57 = (v5883 ^ v5872)
   t58 = (v5896 ^ v5894)
   t59 = (v5898 * v5894)
   t60 = (v5909 >> 0x3c)
   t61 = (v5918 >> 0x20)
   t62 = (v5920 >> (zext<64>(extract<7:0>(v5911)) & 0x3f))
   t63 = (v5934 ^ v5887)
   t64 = (v5927 ^ v5905)
   t65 = (v5943 * v5894)
   t66 = (v5950 ^ v5872)
   t67 = (v5961 ^ v5954)
   t68 = (v5963 | v5936)
   t69 = (v5979 ^ v5977)
   t70 = (v5981 * v5977)
   t71 = (v5992 >> 0x3c)
   t72 = (v6001 >> 0x20)
   t73 = (v6003 >> (zext<64>(extract<7:0>(v5994)) & 0x3f))
   t74 = (v6010 ^ v5988)
   t75 = (v6017 * v5977)
   t76 = (v6024 ^ v5872)
   t77 = (v6035 ^ v6028)
   t78 = (v6057 - v5775)
   t79 = (v6037 | v5970)
   t80 = concat(0x0, ((v6089 == 1) ? 0x1 : 0x0))
   t81 = zext<?>(v6095)
   t82 = (v6118 ^ v6116)
   t83 = (v6120 * v6116)
   t84 = (v6131 >> 0x3c)
   t85 = (v6140 >> 0x20)
   t86 = (v6142 >> (zext<64>(extract<7:0>(v6133)) & 0x3f))
   t87 = (v6149 ^ v6127)
   t88 = (v6156 * v6116)
   t89 = (v6163 ^ v5872)
   t90 = (v6185 - v5775)
   t91 = (v6187 - v6080)
   t92 = (v6203 + v6195)
   t93 = (v6217 ^ v6213)
   t94 = (v6219 * v6213)
   t95 = (v6230 >> 0x3c)
   t96 = (v6239 >> 0x20)
   t97 = (v6241 >> (zext<64>(extract<7:0>(v6232)) & 0x3f))
   t98 = (v6248 ^ v6226)
   t99 = (v6264 ^ v6262)
  t100 = (v6266 * v6262)
  t101 = (v6277 >> 0x3c)
  t102 = (v6286 >> 0x20)
  t103 = (v6288 >> (zext<64>(extract<7:0>(v6279)) & 0x3f))
  t104 = (v6255 * v6213)
  t105 = (v6295 ^ v6273)
  t106 = (v6306 * v6262)
  t107 = (v6313 ^ v6302)
  t108 = (v6326 ^ v6324)
  t109 = (v6330 * v6324)
  t110 = (v6341 >> 0x3c)
  t111 = (v6350 >> 0x20)
  t112 = (v6352 >> (zext<64>(extract<7:0>(v6343)) & 0x3f))
  t113 = (v6366 ^ v6317)
  t114 = (v6359 ^ v6337)
  t115 = (v6375 * v6324)
  t116 = (v6382 ^ v6302)
  t117 = (v6393 ^ v6386)
  t118 = (v6205 * v6103)
  t119 = (v6080 + v6402)
  t120 = (v6419 + v5775)
  t121 = (v6429 - v6421)
  t122 = (v6395 | v6368)
  t123 = concat(extract<63:8>(v6445), ((v6450 == 1) ? 0x1 : 0x0))
  t124 = concat(extract<63:8>(v6445), 0x0)
  t125 = (v6463 ^ v6461)
  t126 = (v6465 * v6461)
  t127 = (v6476 >> 0x3c)
  t128 = (v6485 >> 0x20)
  t129 = (v6487 >> (zext<64>(extract<7:0>(v6478)) & 0x3f))
  t130 = (v6494 ^ v6472)
  t131 = (v6501 * v6461)
  t132 = (v6508 ^ v6302)
  t133 = concat(0x0, ((v6527 == 1) ? 0x1 : 0x0))
  t134 = (v6546 ^ v6544)
  t135 = (v6548 * v6544)
  t136 = (v6559 >> 0x3c)
  t137 = (v6568 >> 0x20)
  t138 = (v6570 >> (zext<64>(extract<7:0>(v6561)) & 0x3f))
  t139 = (v6577 ^ v6555)
  t140 = (v6584 * v6544)
  t141 = (v6591 ^ v6302)
  t142 = (v6613 - v5775)
  t143 = (v6615 - v6080)
  t144 = (v6623 - v6402)
  t145 = (v6647 + v6639)
  t146 = (v6421 + v3816)
  t147 = (v6673 + v6665)
  t148 = (v6758 - v6748)
  t149 = (v6744 + v6770)
  t150 = (v6740 - v6774)
  t151 = (v6792 - v6748)
  t152 = (v6748 + v6770)
  t153 = (v6794 - v6770)
  t154 = (v6818 * v6820)
  t155 = (v6802 + v6822)
  t156 = (v6810 - v6822)
  t157 = (v6782 - v6822)
  t158 = (v6826 + v6852)
  t159 = (v6864 - v6852)
  t160 = (v6866 * v6922)
  t161 = (v6940 + v6856)
  t162 = (v6963 - v6790)
  t163 = (v6975 - v6965)
  t164 = (v6965 + v6987)
  t165 = (v6977 - v6987)
  t166 = (v6967 - v6987)
  t167 = (v6991 + v7019)
  t168 = (v7033 - v7031)
  t169 = (v7061 | v7054)
  t170 = (v7074 | v6820)
  t171 = (v7035 * v7092)
  t172 = (v7099 + v7023)
  t173 = (v7142 - v6756)
  t174 = (v7166 | v7045)
  t175 = (v7173 | v6820)
  t176 = (v7180 * v7144)
  t177 = (v7187 + v6756)
  t178 = (v7522 - v7518)
  t179 = (v7538 + v7530)
  t180 = (v7548 + v7560)
  t181 = -(v7560)
  t182 = (v7572 * v7092)
  t183 = (v7580 + v7564)
  t184 = (v7643 * v7619)
  t185 = (v7607 + v7650)
  t186 = (v7662 - v7654)
  t187 = (v7664 + v7617)
  t188 = (v7619 - v7650)
  t189 = (v7650 + v4122)
  t190 = (v7680 - v7696)
  t191 = (v7688 + v7696)
  t192 = (v7700 * v6922)
  t193 = (v7708 + v7716)
  t194 = (v7736 * v7732)
  t195 = (v7742 - v7730)
  t196 = (v7732 * v7863)
  t197 = (v7885 + v7744)
  t198 = (v7889 - v7899)
  t199 = (v7911 + v7903)
  t200 = (v7865 + v3894)
  t201 = (v7738 - v7899)
  t202 = (v7921 + v7899)
  t203 = (v7913 * v7945)
  t204 = (v7929 - v7947)
  t205 = (v7937 + v7947)
  t206 = (v7951 * v7967)
  t207 = (v7959 + v7969)
  t208 = concat(extract<63:8>(v7973), 0x0)
  t209 = (v8131 * v8122)
  t210 = (v8137 + v8133)
  t211 = (v8139 * v3907)
  t212 = (v8166 * v8162)
  t213 = (v8176 * v8172)
  t214 = (v8182 * v8184)
  t215 = (v8186 + v8168)
  t216 = (v8200 - v8164)
  t217 = (v8207 * v8162)
  t218 = (v8219 + v8215)
  t219 = (v8229 * v8184)
  t220 = (v8221 + v8178)
  t221 = (v8231 + v8178)
  t222 = (v8235 * v7945)
  t223 = (v8190 + v8253)
  t224 = (v8243 - v8253)
  t225 = (v8265 * v8129)
  t226 = (v8273 + v8257)
  t227 = (v8307 - v8300)
  t228 = (v8317 + v8309)
  t229 = (v7152 | v7045)
  t230 = (v8327 | v8251)
  t231 = (v8334 * v8319)
  t232 = (v8347 + v8341)
  t233 = (v8374 - v8376)
  t234 = (v8376 + v8390)
  t235 = -(v8394)
  t236 = (v8390 + v8414)
  t237 = (v8378 - v8418)
  t238 = (v8438 - v8412)
  t239 = (v8412 + v8426)
  t240 = (v8445 - v8426)
  t241 = (v8525 * v8251)
  t242 = (v8505 * v8428)
  t243 = (v8455 - v8537)
  t244 = (v8549 + v8541)
  t245 = (v8453 + v8537)
  t246 = (v8428 - v8537)
  t247 = (v8559 + v8577)
  t248 = (v8589 - v8577)
  t249 = (v8591 * v6922)
  t250 = (v8599 + v8581)
  t251 = (v8628 + v6167)
  t252 = (v8636 * v8653)
  t253 = (v8646 - v8655)
  t254 = (v8667 + v8659)
  t255 = (v8677 + v8655)
  t256 = (v8740 + v6595)
  t257 = (v8517 - v8533)
  t258 = (v8836 + v8828)
  t259 = (v8828 - v8846)
  t260 = (v8858 + v8850)
  t261 = (v8860 * v8653)
  t262 = (v8850 - v8868)
  t263 = (v8880 + v8872)
  t264 = (v8902 + v8533)
  t265 = (v8910 + v8846)
  t266 = (v8918 + v8868)
  t267 = (v8942 + v8934)
  t268 = (v8944 + v6689)
  t269 = extract<63:56>(v2048)
  t270 = extract<55:48>(v2048)
  t271 = extract<47:40>(v2048)
  t272 = extract<39:32>(v2048)
  t273 = extract<31:24>(v2048)
  t274 = extract<23:16>(v2048)
  t275 = extract<15:8>(v2048)
  t276 = extract<63:56>(v2050)
  t277 = extract<55:48>(v2050)
  t278 = extract<47:40>(v2050)
  t279 = extract<39:32>(v2050)
  t280 = extract<31:24>(v2050)
  t281 = extract<23:16>(v2050)
  t282 = extract<15:8>(v2050)
  t283 = extract<63:56>(v2054)
  t284 = extract<55:48>(v2054)
  t285 = extract<47:40>(v2054)
  t286 = extract<39:32>(v2054)
  t287 = extract<31:24>(v2054)
  t288 = extract<23:16>(v2054)
  t289 = extract<15:8>(v2054)
  t290 = extract<63:56>(v2058)
  t291 = extract<55:48>(v2058)
  t292 = extract<47:40>(v2058)
  t293 = extract<39:32>(v2058)
  t294 = extract<31:24>(v2058)
  t295 = extract<23:16>(v2058)
  t296 = extract<15:8>(v2058)
  t297 = extract<63:56>(v2056)
  t298 = extract<55:48>(v2056)
  t299 = extract<47:40>(v2056)
  t300 = extract<39:32>(v2056)
  t301 = extract<31:24>(v2056)
  t302 = extract<23:16>(v2056)
  t303 = extract<15:8>(v2056)
  t304 = extract<63:56>(v2051)
  t305 = extract<55:48>(v2051)
  t306 = extract<47:40>(v2051)
  t307 = extract<39:32>(v2051)
  t308 = extract<31:24>(v2051)
  t309 = extract<23:16>(v2051)
  t310 = extract<15:8>(v2051)
  t311 = extract<63:56>(v2053)
  t312 = extract<55:48>(v2053)
  t313 = extract<47:40>(v2053)
  t314 = extract<39:32>(v2053)
  t315 = extract<31:24>(v2053)
  t316 = extract<23:16>(v2053)
  t317 = extract<15:8>(v2053)
  t318 = extract<63:56>(v2055)
  t319 = extract<55:48>(v2055)
  t320 = extract<47:40>(v2055)
  t321 = extract<39:32>(v2055)
  t322 = extract<31:24>(v2055)
  t323 = extract<23:16>(v2055)
  t324 = extract<15:8>(v2055)
  t325 = extract<63:56>(v2057)
  t326 = extract<55:48>(v2057)
  t327 = extract<47:40>(v2057)
  t328 = extract<39:32>(v2057)
  t329 = extract<31:24>(v2057)
  t330 = extract<23:16>(v2057)
  t331 = extract<15:8>(v2057)
  t332 = extract<63:56>(v2403)
  t333 = extract<55:48>(v2403)
  t334 = extract<47:40>(v2403)
  t335 = extract<39:32>(v2403)
  t336 = extract<31:24>(v2403)
  t337 = extract<23:16>(v2403)
  t338 = extract<15:8>(v2403)
  t339 = extract<63:56>(v2059)
  t340 = extract<55:48>(v2059)
  t341 = extract<47:40>(v2059)
  t342 = extract<39:32>(v2059)
  t343 = extract<31:24>(v2059)
  t344 = extract<23:16>(v2059)
  t345 = extract<15:8>(v2059)
  t346 = extract<63:56>(v2049)
  t347 = extract<55:48>(v2049)
  t348 = extract<47:40>(v2049)
  t349 = extract<39:32>(v2049)
  t350 = extract<31:24>(v2049)
  t351 = extract<23:16>(v2049)
  t352 = extract<15:8>(v2049)
  t353 = extract<63:56>(v3829)
  t354 = extract<55:48>(v3829)
  t355 = extract<47:40>(v3829)
  t356 = extract<39:32>(v3829)
  t357 = extract<31:24>(v3829)
  t358 = extract<23:16>(v3829)
  t359 = extract<15:8>(v3829)
  t360 = extract<63:56>(v3842)
  t361 = extract<55:48>(v3842)
  t362 = extract<47:40>(v3842)
  t363 = extract<39:32>(v3842)
  t364 = extract<31:24>(v3842)
  t365 = extract<23:16>(v3842)
  t366 = extract<15:8>(v3842)
  t367 = extract<63:56>(v3855)
  t368 = extract<55:48>(v3855)
  t369 = extract<47:40>(v3855)
  t370 = extract<39:32>(v3855)
  t371 = extract<31:24>(v3855)
  t372 = extract<23:16>(v3855)
  t373 = extract<15:8>(v3855)
  t374 = extract<63:56>(v3868)
  t375 = extract<55:48>(v3868)
  t376 = extract<47:40>(v3868)
  t377 = extract<39:32>(v3868)
  t378 = extract<31:24>(v3868)
  t379 = extract<23:16>(v3868)
  t380 = extract<15:8>(v3868)
  t381 = extract<63:56>(v3881)
  t382 = extract<55:48>(v3881)
  t383 = extract<47:40>(v3881)
  t384 = extract<39:32>(v3881)
  t385 = extract<31:24>(v3881)
  t386 = extract<23:16>(v3881)
  t387 = extract<15:8>(v3881)
  t388 = extract<63:56>(v3894)
  t389 = extract<55:48>(v3894)
  t390 = extract<47:40>(v3894)
  t391 = extract<39:32>(v3894)
  t392 = extract<31:24>(v3894)
  t393 = extract<23:16>(v3894)
  t394 = extract<15:8>(v3894)
  t395 = extract<63:56>(v3907)
  t396 = extract<55:48>(v3907)
  t397 = extract<47:40>(v3907)
  t398 = extract<39:32>(v3907)
  t399 = extract<31:24>(v3907)
  t400 = extract<23:16>(v3907)
  t401 = extract<15:8>(v3907)
  t402 = extract<63:56>(v3920)
  t403 = extract<55:48>(v3920)
  t404 = extract<47:40>(v3920)
  t405 = extract<39:32>(v3920)
  t406 = extract<31:24>(v3920)
  t407 = extract<23:16>(v3920)
  t408 = extract<15:8>(v3920)
  t409 = extract<63:56>(v3933)
  t410 = extract<55:48>(v3933)
  t411 = extract<47:40>(v3933)
  t412 = extract<39:32>(v3933)
  t413 = extract<31:24>(v3933)
  t414 = extract<23:16>(v3933)
  t415 = extract<15:8>(v3933)
  t416 = extract<63:56>(v3946)
  t417 = extract<55:48>(v3946)
  t418 = extract<47:40>(v3946)
  t419 = extract<39:32>(v3946)
  t420 = extract<31:24>(v3946)
  t421 = extract<23:16>(v3946)
  t422 = extract<15:8>(v3946)
  t423 = extract<63:56>(v3959)
  t424 = extract<55:48>(v3959)
  t425 = extract<47:40>(v3959)
  t426 = extract<39:32>(v3959)
  t427 = extract<31:24>(v3959)
  t428 = extract<23:16>(v3959)
  t429 = extract<15:8>(v3959)
  t430 = ((v5635 == 0) ? 0x1 : 0x0)
  t431 = (extract<31:0>(v5639) | 0x1)
  t432 = (v5645 & 0x1)
  t433 = extract<63:56>(v5696)
  t434 = extract<55:48>(v5696)
  t435 = extract<47:40>(v5696)
  t436 = extract<39:32>(v5696)
  t437 = extract<31:24>(v5695)
  t438 = extract<23:16>(v5695)
  t439 = extract<15:8>(v5695)
  t440 = (extract<31:0>(v6093) & 0x1)
  t441 = extract<63:56>(v6096)
  t442 = extract<55:48>(v6096)
  t443 = extract<47:40>(v6096)
  t444 = extract<39:32>(v6096)
  t445 = extract<31:24>(v6095)
  t446 = extract<23:16>(v6095)
  t447 = extract<15:8>(v6095)
  t448 = extract<63:56>(v6167)
  t449 = extract<55:48>(v6167)
  t450 = extract<47:40>(v6167)
  t451 = extract<39:32>(v6167)
  t452 = extract<31:24>(v6167)
  t453 = extract<23:16>(v6167)
  t454 = extract<15:8>(v6167)
  t455 = (v6512 - v6519)
  t456 = extract<63:56>(v6595)
  t457 = extract<55:48>(v6595)
  t458 = extract<47:40>(v6595)
  t459 = extract<39:32>(v6595)
  t460 = extract<31:24>(v6595)
  t461 = extract<23:16>(v6595)
  t462 = extract<15:8>(v6595)
  t463 = extract<63:56>(v6689)
  t464 = extract<55:48>(v6689)
  t465 = extract<47:40>(v6689)
  t466 = extract<39:32>(v6689)
  t467 = extract<31:24>(v6689)
  t468 = extract<23:16>(v6689)
  t469 = extract<15:8>(v6689)
  t470 = extract<63:56>(v6922)
  t471 = extract<55:48>(v6922)
  t472 = extract<47:40>(v6922)
  t473 = extract<39:32>(v6922)
  t474 = extract<63:56>(v6944)
  t475 = extract<55:48>(v6944)
  t476 = extract<47:40>(v6944)
  t477 = extract<39:32>(v6944)
  t478 = extract<31:24>(v6944)
  t479 = extract<23:16>(v6944)
  t480 = extract<15:8>(v6944)
  t481 = extract<63:56>(v7045)
  t482 = extract<55:48>(v7045)
  t483 = extract<47:40>(v7045)
  t484 = extract<39:32>(v7045)
  t485 = extract<63:56>(v7074)
  t486 = extract<55:48>(v7074)
  t487 = extract<47:40>(v7074)
  t488 = extract<39:32>(v7074)
  t489 = extract<31:24>(v7074)
  t490 = extract<23:16>(v7074)
  t491 = extract<15:8>(v7074)
  t492 = extract<63:56>(v7103)
  t493 = extract<55:48>(v7103)
  t494 = extract<47:40>(v7103)
  t495 = extract<39:32>(v7103)
  t496 = extract<31:24>(v7103)
  t497 = extract<23:16>(v7103)
  t498 = extract<15:8>(v7103)
  t499 = extract<63:56>(v7584)
  t500 = extract<55:48>(v7584)
  t501 = extract<47:40>(v7584)
  t502 = extract<39:32>(v7584)
  t503 = extract<31:24>(v7584)
  t504 = extract<23:16>(v7584)
  t505 = extract<15:8>(v7584)
  t506 = extract<63:56>(v7992)
  t507 = extract<55:48>(v7992)
  t508 = extract<47:40>(v7992)
  t509 = extract<39:32>(v7992)
  t510 = extract<31:24>(v7992)
  t511 = extract<23:16>(v7992)
  t512 = extract<15:8>(v7992)
  t513 = extract<63:56>(v8005)
  t514 = extract<55:48>(v8005)
  t515 = extract<47:40>(v8005)
  t516 = extract<39:32>(v8005)
  t517 = extract<31:24>(v8005)
  t518 = extract<23:16>(v8005)
  t519 = extract<15:8>(v8005)
  t520 = extract<63:56>(v8018)
  t521 = extract<55:48>(v8018)
  t522 = extract<47:40>(v8018)
  t523 = extract<39:32>(v8018)
  t524 = extract<31:24>(v8018)
  t525 = extract<23:16>(v8018)
  t526 = extract<15:8>(v8018)
  t527 = extract<63:56>(v7191)
  t528 = extract<55:48>(v7191)
  t529 = extract<47:40>(v7191)
  t530 = extract<39:32>(v7191)
  t531 = extract<31:24>(v7191)
  t532 = extract<23:16>(v7191)
  t533 = extract<15:8>(v7191)
  t534 = extract<63:56>(v8042)
  t535 = extract<55:48>(v8042)
  t536 = extract<47:40>(v8042)
  t537 = extract<39:32>(v8042)
  t538 = extract<31:24>(v8042)
  t539 = extract<23:16>(v8042)
  t540 = extract<15:8>(v8042)
  t541 = extract<63:56>(v7720)
  t542 = extract<55:48>(v7720)
  t543 = extract<47:40>(v7720)
  t544 = extract<39:32>(v7720)
  t545 = extract<31:24>(v7720)
  t546 = extract<23:16>(v7720)
  t547 = extract<15:8>(v7720)
  t548 = extract<63:56>(v7973)
  t549 = extract<55:48>(v7973)
  t550 = extract<47:40>(v7973)
  t551 = extract<39:32>(v7973)
  t552 = extract<31:24>(v7973)
  t553 = extract<23:16>(v7973)
  t554 = extract<15:8>(v7973)
  t555 = extract<63:56>(v8147)
  t556 = extract<55:48>(v8147)
  t557 = extract<47:40>(v8147)
  t558 = extract<39:32>(v8147)
  t559 = extract<31:24>(v8147)
  t560 = extract<23:16>(v8147)
  t561 = extract<15:8>(v8147)
  t562 = extract<63:56>(v8277)
  t563 = extract<55:48>(v8277)
  t564 = extract<47:40>(v8277)
  t565 = extract<39:32>(v8277)
  t566 = extract<31:24>(v8277)
  t567 = extract<23:16>(v8277)
  t568 = extract<15:8>(v8277)
  t569 = extract<63:56>(v8355)
  t570 = extract<55:48>(v8355)
  t571 = extract<47:40>(v8355)
  t572 = extract<39:32>(v8355)
  t573 = extract<31:24>(v8355)
  t574 = extract<23:16>(v8355)
  t575 = extract<15:8>(v8355)
  t576 = extract<63:56>(v8603)
  t577 = extract<55:48>(v8603)
  t578 = extract<47:40>(v8603)
  t579 = extract<39:32>(v8603)
  t580 = extract<31:24>(v8603)
  t581 = extract<23:16>(v8603)
  t582 = extract<15:8>(v8603)
  t583 = extract<63:56>(v8693)
  t584 = extract<55:48>(v8693)
  t585 = extract<47:40>(v8693)
  t586 = extract<39:32>(v8693)
  t587 = extract<31:24>(v8693)
  t588 = extract<23:16>(v8693)
  t589 = extract<15:8>(v8693)
  t590 = extract<7:0>(v9020)
  t591 = (0x2 * extract<7:0>(v9020))
  t592 = (0x3 * extract<7:0>(v9020))
  t593 = (0x4 * extract<7:0>(v9020))
  t594 = (0x5 * extract<7:0>(v9020))
  t595 = (0x6 * extract<7:0>(v9020))
  t596 = (0x7 * extract<7:0>(v9020))
  t597 = (0x8 * extract<7:0>(v9020))
  t598 = (0x9 * extract<7:0>(v9020))
  t599 = (0xa * extract<7:0>(v9020))
  t600 = (0xb * extract<7:0>(v9020))
  t601 = (0xc * extract<7:0>(v9020))
  t602 = (0xd * extract<7:0>(v9020))
  t603 = (0xe * extract<7:0>(v9020))
  t604 = (0xf * extract<7:0>(v9020))
  t605 = (0x10 * extract<7:0>(v9020))
  t606 = (0x11 * extract<7:0>(v9020))
  t607 = (0x12 * extract<7:0>(v9020))
  t608 = (0x13 * extract<7:0>(v9020))
  t609 = (0x14 * extract<7:0>(v9020))
  t610 = (0x15 * extract<7:0>(v9020))
  t611 = (0x16 * extract<7:0>(v9020))
  t612 = (0x17 * extract<7:0>(v9020))
  t613 = (0x18 * extract<7:0>(v9020))
  t614 = (0x19 * extract<7:0>(v9020))
  t615 = (0x1a * extract<7:0>(v9020))
  t616 = (0x1b * extract<7:0>(v9020))
  t617 = (0x1c * extract<7:0>(v9020))
  t618 = (0x1d * extract<7:0>(v9020))
  t619 = (0x1e * extract<7:0>(v9020))
  t620 = (0x1f * extract<7:0>(v9020))
  t621 = (0x20 * extract<7:0>(v9020))
  t622 = (0x21 * extract<7:0>(v9020))
  t623 = (0x22 * extract<7:0>(v9020))
  t624 = (0x23 * extract<7:0>(v9020))
  t625 = (0x24 * extract<7:0>(v9020))
  t626 = (0x25 * extract<7:0>(v9020))
  t627 = (0x26 * extract<7:0>(v9020))
  t628 = (0x27 * extract<7:0>(v9020))
  t629 = (0x28 * extract<7:0>(v9020))
  t630 = (0x29 * extract<7:0>(v9020))
  t631 = (0x2a * extract<7:0>(v9020))
  t632 = (0x2b * extract<7:0>(v9020))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1410e65a9: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1428364cb: mov rbp, rsp
    rbp = v2770;

    // 0x1428364d5: mov r15, qword ptr [r12 + 0xc0]
    r15 = v2390;

    // 0x1428364e1: mov r14, qword ptr [r12 + 0xf0]
    r14 = v2406;

    // 0x1428364e9: mov rbx, qword ptr [r12 + 0x198]
    rbx = v2731;

    // 0x1428364f1: mov r10, r12
    r10 = v2673;

    // 0x142836523: mov rdx, rcx
    rdx = v2841;

    // 0x142836526: mov r9, rcx
    r9 = v2841;

    // 0x142836529: xor rdx, rax
    rdx = v2843;

    // 0x142836530: mov rcx, rdx
    rcx = v2856;

    // 0x142836537: mov rsi, rdx
    rsi = v2856;

    // 0x14283654f: mov rdi, rsi
    rdi = v2894;

    // 0x14283655c: mov rdx, r9
    rdx = v2847;

    // 0x14283655f: mov r8, r9
    r8 = v2847;

    // 0x142836562: xor rdx, rax
    rdx = v2900;

    // 0x142836569: mov rcx, rdx
    rcx = v2913;

    // 0x142836570: mov rsi, rdx
    rsi = v2913;

    // 0x14283658b: mov r15, rdi
    r15 = v2898;

    // 0x1428365b1: mov rsi, r8
    rsi = v2904;

    // 0x1428365b8: xor rsi, rax
    rsi = v3001;

    // 0x1428365bf: mov rcx, rsi
    rcx = v3023;

    // 0x1428365c6: mov rdi, rsi
    rdi = v3023;

    // 0x1428365cd: shr rdi, cl
    rdi = v3038;

    // 0x1428365f9: or rcx, rdx
    rcx = v2981;

    // 0x142836609: mov rsi, r8
    rsi = v2904;

    // 0x14283660c: xor rsi, rdx
    rsi = v3126;

    // 0x142836613: mov rcx, rsi
    rcx = v3137;

    // 0x14283661a: mov rdi, rsi
    rdi = v3137;

    // 0x142836655: imul r9, rcx
    r9 = v2944;

    // 0x14283668d: mov r13, rbx
    r13 = v2807;

    // 0x142836690: mov r10, qword ptr [r10 + 0xa8]
    r10 = v2315;

    // 0x1428366b2: mov rbx, r14
    rbx = v2805;

    // 0x1428366b5: xor rbx, rdi
    rbx = v3326;

    // 0x1428366bc: mov rcx, rbx
    rcx = v3337;

    // 0x1428366c3: mov rdx, rbx
    rdx = v3337;

    // 0x1428366eb: mov rdi, r14
    rdi = v2805;

    // 0x1428366ee: xor rdi, rsi
    rdi = v3387;

    // 0x1428366f5: mov rcx, rdi
    rcx = v3398;

    // 0x1428366fc: mov r8, rdi
    r8 = v3398;

    // 0x142836727: mov rdi, r14
    rdi = v2805;

    // 0x142836731: xor rdi, rdx
    rdi = v3454;

    // 0x142836738: mov rcx, rdi
    rcx = v3476;

    // 0x14283673f: mov rbx, rdi
    rbx = v3476;

    // 0x142836766: or rcx, rsi
    rcx = v3447;

    // 0x14283677d: xor r14, rsi
    r14 = v3570;

    // 0x142836784: mov rcx, r14
    rcx = v3579;

    // 0x14283678b: mov rbx, r14
    rbx = v3579;

    // 0x1428367bd: imul r15, rcx
    r15 = v3368;

    // 0x1428367c1: mov r8, rcx
    r8 = v3650;

    // 0x1428367c4: mov rbx, r10
    rbx = v3295;

    // 0x1428367c7: mov rdx, r10
    rdx = v3295;

    // 0x1428367ca: mov rdi, qword ptr [rbp - 0x58]
    rdi = v2792;

    // 0x14283680a: mov r10, r15
    r10 = v3742;

    // 0x14283681c: sub r12, rcx
    r12 = v3762;

    // 0x14283681f: add r11, rcx
    r11 = v3778;

    // 0x142836822: imul r12, r14
    r12 = v3786;

    // 0x142836829: mov rax, qword ptr [rbp - 0xc8]
    rax = v2673;

    // 0x142836830: mov rcx, qword ptr [rax]
    rcx = v2710;

    // 0x14283683a: mov rcx, qword ptr [rax + 8]
    rcx = v2048;

    // 0x142836842: mov rcx, qword ptr [rax + 0x30]
    rcx = v2050;

    // 0x14283684d: mov rcx, qword ptr [rax + 0x50]
    rcx = v2054;

    // 0x142836855: mov rcx, qword ptr [rax + 0x88]
    rcx = v2058;

    // 0x142836863: mov rcx, qword ptr [rax + 0xe8]
    rcx = v2051;

    // 0x142836871: mov rcx, qword ptr [rax + 0xf8]
    rcx = v2053;

    // 0x14283687f: mov rcx, qword ptr [rax + 0x100]
    rcx = v2055;

    // 0x14283688d: mov rcx, qword ptr [rax + 0x120]
    rcx = v2057;

    // 0x14283689b: mov rcx, qword ptr [rax + 0x150]
    rcx = v2403;

    // 0x1428368a9: mov rcx, qword ptr [rax + 0x158]
    rcx = v2059;

    // 0x1428368b4: mov rcx, qword ptr [rax + 0x170]
    rcx = v2049;

    // 0x1428368ee: mov rax, qword ptr [rbp - 0x18]
    rax = v3299;

    // 0x1428368f6: imul rdi, r8
    rdi = v4008;

    // 0x1428368fa: mov r9, rbx
    r9 = v3663;

    // 0x142836915: imul rsi, rdi
    rsi = v4032;

    // 0x142836929: mov r11, r9
    r11 = v4014;

    // 0x14283697d: imul rsi, r8
    rsi = v4173;

    // 0x142836987: imul rcx, rdi
    rcx = v4187;

    // 0x1428369ce: mov r9, rax
    r9 = v4006;

    // 0x1428369e4: imul r11, r8
    r11 = v4288;

    // 0x1428369f2: mov rdi, qword ptr [rbp - 0x30]
    rdi = v3218;

    // 0x1428369f6: imul rbx, rdi
    rbx = v4259;

    // 0x142836a0d: mov r11, qword ptr [rbp - 0x10]
    r11 = v3271;

    // 0x142836a11: imul rdx, r11
    rdx = v4351;

    // 0x142836a33: imul rcx, r14
    rcx = v4391;

    // 0x142836a47: mov r9, rax
    r9 = v4006;

    // 0x142836a77: imul r9, rdi
    r9 = v4486;

    // 0x142836a7e: imul rsi, r8
    rsi = v4459;

    // 0x142836aa9: sub rdx, rcx
    rdx = v4549;

    // 0x142836ab9: imul rsi, r14
    rsi = v4567;

    // 0x142836ad7: sub r15, rcx
    r15 = v4609;

    // 0x142836ae7: add r9, rcx
    r9 = v4641;

    // 0x142836af1: add r9, r15
    r9 = v4657;

    // 0x142836b22: mov rsi, rcx
    rsi = v4716;

    // 0x142836b25: mov rdx, qword ptr [rbp - 0x88]
    rdx = v2805;

    // 0x142836b2c: mov rax, rdx
    rax = v4726;

    // 0x142836b5c: add rdx, rcx
    rdx = v4739;

    // 0x142836b5f: imul rsi, r11
    rsi = v4724;

    // 0x142836b8f: mov r11, rdx
    r11 = v4758;

    // 0x142836b96: mov rsi, rdx
    rsi = v4758;

    // 0x142836bc3: mov rax, qword ptr [rbp - 0xd8]
    rax = v3907;

    // 0x142836bf1: mov r11, rdx
    r11 = v4758;

    // 0x142836c2c: mov rdi, qword ptr [rdi + rbx]
    rdi = t1;

    // 0x142836c9d: mov r15, qword ptr [rbp - 0x60]
    r15 = v3740;

    // 0x142836ca1: imul rcx, r15
    rcx = v5199;

    // 0x142836cb2: mov rdi, qword ptr [rbp - 0x20]
    rdi = v2904;

    // 0x142836cb6: xor rdi, rdx
    rdi = v5231;

    // 0x142836cbd: mov rcx, rdi
    rcx = v5242;

    // 0x142836cc4: mov rsi, rdi
    rsi = v5242;

    // 0x142836ce3: mov rdi, rsi
    rdi = v5291;

    // 0x142836cf0: mov r13, qword ptr [rbp - 0x38]
    r13 = v3946;

    // 0x142836cf4: mov rdx, r13
    rdx = v5299;

    // 0x142836cf7: xor rdx, rax
    rdx = t2;

    // 0x142836cfa: imul rdx, rax
    rdx = t3;

    // 0x142836cfe: mov rcx, rdx
    rcx = v5310;

    // 0x142836d01: shr rcx, 0x3c
    rcx = t4;

    // 0x142836d05: mov rsi, rdx
    rsi = v5310;

    // 0x142836d08: shr rsi, 0x20
    rsi = t5;

    // 0x142836d0c: shr rsi, cl
    rsi = t6;

    // 0x142836d13: mov r8, rdi
    r8 = v5339;

    // 0x142836d1a: xor rsi, rdx
    rsi = t7;

    // 0x142836d1d: imul rsi, rax
    rsi = t8;

    // 0x142836d2b: mov rdi, r13
    rdi = v5299;

    // 0x142836d2e: xor rdi, rdx
    rdi = t9;

    // 0x142836d31: imul rdi, rdx
    rdi = t10;

    // 0x142836d35: mov rcx, rdi
    rcx = v5381;

    // 0x142836d38: shr rcx, 0x3c
    rcx = t11;

    // 0x142836d3c: mov rax, rdi
    rax = v5381;

    // 0x142836d3f: shr rax, 0x20
    rax = t12;

    // 0x142836d43: shr rax, cl
    rax = t13;

    // 0x142836d46: xor rax, rdi
    rax = t14;

    // 0x142836d49: imul rax, rdx
    rax = t15;

    // 0x142836d4d: xor rsi, rax
    rsi = t16;

    // 0x142836d5a: xor rdx, rsi
    rdx = t17;

    // 0x142836d67: mov r9, r13
    r9 = v5299;

    // 0x142836d6a: xor r9, rdi
    r9 = t18;

    // 0x142836d6d: imul r9, rdi
    r9 = t19;

    // 0x142836d71: mov rcx, r9
    rcx = v5448;

    // 0x142836d74: shr rcx, 0x3c
    rcx = t20;

    // 0x142836d78: mov rsi, r9
    rsi = v5448;

    // 0x142836d7b: shr rsi, 0x20
    rsi = t21;

    // 0x142836d7f: shr rsi, cl
    rsi = t22;

    // 0x142836d82: xor rsi, r9
    rsi = t23;

    // 0x142836d85: imul rsi, rdi
    rsi = t24;

    // 0x142836d89: xor rsi, rax
    rsi = t25;

    // 0x142836d96: mov r9, r13
    r9 = v5299;

    // 0x142836d99: xor r9, rdi
    r9 = t26;

    // 0x142836d9c: imul r9, rdi
    r9 = t27;

    // 0x142836da0: mov rcx, r9
    rcx = v5506;

    // 0x142836da3: shr rcx, 0x3c
    rcx = t28;

    // 0x142836da7: mov r10, r9
    r10 = v5506;

    // 0x142836daa: shr r10, 0x20
    r10 = t29;

    // 0x142836dae: shr r10, cl
    r10 = t30;

    // 0x142836dbb: xor rcx, rsi
    rcx = t31;

    // 0x142836dbe: or rcx, rdx
    rcx = t32;

    // 0x142836dc1: xor r10, r9
    r10 = t33;

    // 0x142836dc4: imul r10, rdi
    r10 = t34;

    // 0x142836dc8: xor r10, rax
    r10 = t35;

    // 0x142836dd5: xor rsi, r10
    rsi = t36;

    // 0x142836de5: imul rax, qword ptr [rbp - 0x30]
    rax = v5580;

    // 0x142836dea: mov r11, qword ptr [rbp - 0x70]
    r11 = v3293;

    // 0x142836df1: mov r9, qword ptr [rbp - 0x10]
    r9 = v3271;

    // 0x142836e09: imul rdx, rdi
    rdx = v5618;

    // 0x142836e0d: or rsi, rcx
    rsi = t37;

    // 0x142836e15: sete cl
    rcx = t38;

    // 0x142836e1c: or ecx, dword ptr [rbp - 0x40]
    rcx = t39;

    // 0x142836e1f: mov r10, rcx
    r10 = v5646;

    // 0x142836e2c: mov rdi, qword ptr [rbp - 0x88]
    rdi = v2805;

    // 0x142836e33: xor rdi, rsi
    rdi = v5655;

    // 0x142836e3a: mov rcx, rdi
    rcx = v5666;

    // 0x142836e41: mov r8, rdi
    r8 = v5666;

    // 0x142836e4b: and r10d, r9d
    r10 = t40;

    // 0x142836e67: mov rcx, r8
    rcx = v5725;

    // 0x142836e7a: imul rax, r10
    rax = t41;

    // 0x142836e7e: add rax, rdx
    rax = t42;

    // 0x142836e8b: mov r12, qword ptr [rbp - 0xb0]
    r12 = v3868;

    // 0x142836e92: mov rdi, r12
    rdi = v5785;

    // 0x142836e95: xor rdi, rdx
    rdi = t43;

    // 0x142836e98: imul rdi, rdx
    rdi = t44;

    // 0x142836e9c: mov rcx, rdi
    rcx = v5796;

    // 0x142836e9f: shr rcx, 0x3c
    rcx = t45;

    // 0x142836ea3: mov rsi, rdi
    rsi = v5796;

    // 0x142836ea6: shr rsi, 0x20
    rsi = t46;

    // 0x142836eaa: shr rsi, cl
    rsi = t47;

    // 0x142836ead: xor rsi, rdi
    rsi = t48;

    // 0x142836eba: mov r10, r12
    r10 = v5785;

    // 0x142836ebd: xor r10, r9
    r10 = t49;

    // 0x142836ec0: imul r10, r9
    r10 = t50;

    // 0x142836ec4: mov rcx, r10
    rcx = v5843;

    // 0x142836ec7: shr rcx, 0x3c
    rcx = t51;

    // 0x142836ecb: mov rdi, r10
    rdi = v5843;

    // 0x142836ece: shr rdi, 0x20
    rdi = t52;

    // 0x142836ed2: shr rdi, cl
    rdi = t53;

    // 0x142836ed5: imul rsi, rdx
    rsi = t54;

    // 0x142836ed9: xor rdi, r10
    rdi = t55;

    // 0x142836edc: imul rdi, r9
    rdi = t56;

    // 0x142836ee0: xor rdi, rsi
    rdi = t57;

    // 0x142836eed: mov r9, r12
    r9 = v5785;

    // 0x142836ef0: xor r9, rdx
    r9 = t58;

    // 0x142836ef3: imul r9, rdx
    r9 = t59;

    // 0x142836ef7: mov rcx, r9
    rcx = v5905;

    // 0x142836efa: shr rcx, 0x3c
    rcx = t60;

    // 0x142836efe: mov r10, r9
    r10 = v5905;

    // 0x142836f01: shr r10, 0x20
    r10 = t61;

    // 0x142836f05: shr r10, cl
    r10 = t62;

    // 0x142836f12: xor rcx, rdi
    rcx = t63;

    // 0x142836f15: xor r10, r9
    r10 = t64;

    // 0x142836f18: imul r10, rdx
    r10 = t65;

    // 0x142836f1c: xor r10, rsi
    r10 = t66;

    // 0x142836f29: xor rdi, r10
    rdi = t67;

    // 0x142836f2c: or rdi, rcx
    rdi = t68;

    // 0x142836f39: mov r9, r12
    r9 = v5785;

    // 0x142836f3c: xor r9, rdx
    r9 = t69;

    // 0x142836f3f: imul r9, rdx
    r9 = t70;

    // 0x142836f43: mov rcx, r9
    rcx = v5988;

    // 0x142836f46: shr rcx, 0x3c
    rcx = t71;

    // 0x142836f4a: mov r10, r9
    r10 = v5988;

    // 0x142836f4d: shr r10, 0x20
    r10 = t72;

    // 0x142836f51: shr r10, cl
    r10 = t73;

    // 0x142836f54: xor r10, r9
    r10 = t74;

    // 0x142836f57: imul r10, rdx
    r10 = t75;

    // 0x142836f5b: xor r10, rsi
    r10 = t76;

    // 0x142836f68: xor rcx, r10
    rcx = t77;

    // 0x142836f6e: mov r14, r11
    r14 = v5592;

    // 0x142836f71: mov r9, r15
    r9 = v5217;

    // 0x142836f81: sub rdx, rax
    rdx = t78;

    // 0x142836f8c: imul rdx, r8
    rdx = v6059;

    // 0x142836f90: or rcx, rdi
    rcx = t79;

    // 0x142836f98: sete cl
    rcx = t80;

    // 0x142836f9b: and ecx, r9d
    rcx = t81;

    // 0x142836f9e: mov r15, rcx
    r15 = v6096;

    // 0x142836faf: mov r9, r12
    r9 = v5785;

    // 0x142836fb2: xor r9, rdi
    r9 = t82;

    // 0x142836fb5: imul r9, rdi
    r9 = t83;

    // 0x142836fb9: mov rcx, r9
    rcx = v6127;

    // 0x142836fbc: shr rcx, 0x3c
    rcx = t84;

    // 0x142836fc0: mov r8, r9
    r8 = v6127;

    // 0x142836fc3: shr r8, 0x20
    r8 = t85;

    // 0x142836fc7: shr r8, cl
    r8 = t86;

    // 0x142836fca: xor r8, r9
    r8 = t87;

    // 0x142836fcd: imul r8, rdi
    r8 = t88;

    // 0x142836fd1: xor r8, rsi
    r8 = t89;

    // 0x142836fd8: mov rcx, r8
    rcx = v6167;

    // 0x142836fdb: sub rcx, rax
    rcx = t90;

    // 0x142836fde: sub rcx, rdx
    rcx = t91;

    // 0x142836feb: add r11, rcx
    r11 = t92;

    // 0x142836ff8: mov r8, qword ptr [rbp - 0xb8]
    r8 = v3959;

    // 0x142836fff: mov rdi, r8
    rdi = v6215;

    // 0x142837002: xor rdi, rsi
    rdi = t93;

    // 0x142837005: imul rdi, rsi
    rdi = t94;

    // 0x142837009: mov rcx, rdi
    rcx = v6226;

    // 0x14283700c: shr rcx, 0x3c
    rcx = t95;

    // 0x142837010: mov rbx, rdi
    rbx = v6226;

    // 0x142837013: shr rbx, 0x20
    rbx = t96;

    // 0x142837017: shr rbx, cl
    rbx = t97;

    // 0x14283701a: xor rbx, rdi
    rbx = t98;

    // 0x142837027: mov r10, r8
    r10 = v6215;

    // 0x14283702a: xor r10, r9
    r10 = t99;

    // 0x14283702d: imul r10, r9
    r10 = t100;

    // 0x142837031: mov rcx, r10
    rcx = v6273;

    // 0x142837034: shr rcx, 0x3c
    rcx = t101;

    // 0x142837038: mov rdi, r10
    rdi = v6273;

    // 0x14283703b: shr rdi, 0x20
    rdi = t102;

    // 0x14283703f: shr rdi, cl
    rdi = t103;

    // 0x142837042: imul rbx, rsi
    rbx = t104;

    // 0x142837046: xor rdi, r10
    rdi = t105;

    // 0x142837049: imul rdi, r9
    rdi = t106;

    // 0x14283704d: xor rdi, rbx
    rdi = t107;

    // 0x14283705a: mov r9, r8
    r9 = v6215;

    // 0x14283705d: mov r12, r8
    r12 = v6215;

    // 0x142837060: xor r9, rsi
    r9 = t108;

    // 0x142837063: imul r9, rsi
    r9 = t109;

    // 0x142837067: mov rcx, r9
    rcx = v6337;

    // 0x14283706a: shr rcx, 0x3c
    rcx = t110;

    // 0x14283706e: mov r10, r9
    r10 = v6337;

    // 0x142837071: shr r10, 0x20
    r10 = t111;

    // 0x142837075: shr r10, cl
    r10 = t112;

    // 0x142837082: xor rcx, rdi
    rcx = t113;

    // 0x142837085: xor r10, r9
    r10 = t114;

    // 0x142837088: imul r10, rsi
    r10 = t115;

    // 0x14283708c: xor r10, rbx
    r10 = t116;

    // 0x142837099: xor rsi, r10
    rsi = t117;

    // 0x14283709c: imul r11, r15
    r11 = t118;

    // 0x1428370a0: mov r9, qword ptr [rbp - 0x48]
    r9 = v4596;

    // 0x1428370a7: mov r8, r14
    r8 = v6046;

    // 0x1428370ad: lea r14, [rdx + r11]
    r14 = t119;

    // 0x1428370b1: add r14, rax
    r14 = t120;

    // 0x1428370be: sub r15, r14
    r15 = t121;

    // 0x1428370c9: or rsi, rcx
    rsi = t122;

    // 0x1428370cc: sete sil
    rsi = t123;

    // 0x1428370d0: and sil, r9b
    rsi = t124;

    // 0x1428370dd: mov r9, r12
    r9 = v6328;

    // 0x1428370e0: xor r9, rdi
    r9 = t125;

    // 0x1428370e3: imul r9, rdi
    r9 = t126;

    // 0x1428370e7: mov rcx, r9
    rcx = v6472;

    // 0x1428370ea: shr rcx, 0x3c
    rcx = t127;

    // 0x1428370ee: mov r10, r9
    r10 = v6472;

    // 0x1428370f1: shr r10, 0x20
    r10 = t128;

    // 0x1428370f5: shr r10, cl
    r10 = t129;

    // 0x1428370f8: xor r10, r9
    r10 = t130;

    // 0x1428370fb: imul r10, rdi
    r10 = t131;

    // 0x1428370ff: xor r10, rbx
    r10 = t132;

    // 0x142837114: sete dil
    rdi = t133;

    // 0x14283711e: mov r9, rdi
    r9 = v6535;

    // 0x14283712b: mov rdi, r12
    rdi = v6328;

    // 0x14283712e: xor rdi, rsi
    rdi = t134;

    // 0x142837131: imul rdi, rsi
    rdi = t135;

    // 0x142837135: mov rcx, rdi
    rcx = v6555;

    // 0x142837138: shr rcx, 0x3c
    rcx = t136;

    // 0x14283713c: mov r10, rdi
    r10 = v6555;

    // 0x14283713f: shr r10, 0x20
    r10 = t137;

    // 0x142837143: shr r10, cl
    r10 = t138;

    // 0x142837146: xor r10, rdi
    r10 = t139;

    // 0x142837149: imul r10, rsi
    r10 = t140;

    // 0x14283714d: xor r10, rbx
    r10 = t141;

    // 0x142837157: mov rcx, r10
    rcx = v6595;

    // 0x14283715a: sub rcx, rax
    rcx = t142;

    // 0x14283715d: sub rcx, rdx
    rcx = t143;

    // 0x142837160: sub rcx, r11
    rcx = t144;

    // 0x142837163: sub rcx, r15
    rcx = v6631;

    // 0x142837170: add rax, rcx
    rax = t145;

    // 0x142837173: add r14, qword ptr [rbp - 0xe8]
    r14 = t146;

    // 0x14283717a: add r14, r15
    r14 = v6657;

    // 0x142837187: add rcx, r14
    rcx = t147;

    // 0x14283718a: mov r10, r9
    r10 = v6542;

    // 0x142837191: add rcx, rax
    rcx = v6675;

    // 0x1428371a3: mov rax, qword ptr [rbp - 0x78]
    rax = v3974;

    // 0x1428371aa: mov rdx, qword ptr [rbp - 0x80]
    rdx = v3829;

    // 0x1428371ae: sub rdx, rax
    rdx = v6728;

    // 0x1428371b1: mov rcx, rdx
    rcx = v6730;

    // 0x1428371b4: mov r11, rdx
    r11 = v6730;

    // 0x1428371b7: mov rsi, qword ptr [rbp - 0x30]
    rsi = v3218;

    // 0x1428371bb: imul rcx, rsi
    rcx = v6738;

    // 0x1428371bf: add rax, rcx
    rax = v6744;

    // 0x1428371c2: mov r12, qword ptr [rbp - 0xa8]
    r12 = v5046;

    // 0x1428371c9: mov rdx, r12
    rdx = v6756;

    // 0x1428371cc: sub rdx, rax
    rdx = t148;

    // 0x1428371cf: mov r14, qword ptr [rbp - 0x28]
    r14 = v5598;

    // 0x1428371d3: imul rdx, r14
    rdx = v6760;

    // 0x1428371d7: add rcx, rdx
    rcx = t149;

    // 0x1428371da: sub r11, rcx
    r11 = t150;

    // 0x1428371dd: mov r8, qword ptr [rbp - 0x38]
    r8 = v3946;

    // 0x1428371e1: mov rcx, r8
    rcx = v6790;

    // 0x1428371e4: sub rcx, rax
    rcx = t151;

    // 0x1428371e7: add rax, rdx
    rax = t152;

    // 0x1428371ea: sub rcx, rdx
    rcx = t153;

    // 0x1428371ed: mov rdx, r11
    rdx = v6782;

    // 0x1428371f0: mov rdi, qword ptr [rbp - 0x20]
    rdi = v5696;

    // 0x1428371f4: imul rdx, rdi
    rdx = t154;

    // 0x1428371f8: add rax, rdx
    rax = t155;

    // 0x1428371fb: sub rcx, rdx
    rcx = t156;

    // 0x1428371fe: sub r11, rdx
    r11 = t157;

    // 0x142837201: mov r9, qword ptr [rbp - 0x10]
    r9 = v6067;

    // 0x142837205: imul rcx, r9
    rcx = v6834;

    // 0x142837209: add rax, rcx
    rax = t158;

    // 0x14283720c: mov rdx, r11
    rdx = v6842;

    // 0x14283720f: sub rdx, rcx
    rdx = t159;

    // 0x142837212: mov rcx, r10
    rcx = v6683;

    // 0x142837215: mov r11, r10
    r11 = v6683;

    // 0x14283721f: mov rbx, r13
    rbx = v6439;

    // 0x142837229: or rcx, r13
    rcx = v6439;

    // 0x142837233: mov r10, qword ptr [rbp - 0x40]
    r10 = v6096;

    // 0x142837237: or rcx, r10
    rcx = v6920;

    // 0x14283723e: imul rdx, rcx
    rdx = t160;

    // 0x142837242: add rdx, rax
    rdx = t161;

    // 0x142837249: mov rdx, qword ptr [rbp - 0x90]
    rdx = v3842;

    // 0x142837250: mov rax, r8
    rax = v6790;

    // 0x142837253: sub rdx, r8
    rdx = t162;

    // 0x142837256: mov r8, qword ptr [rbp - 0x68]
    r8 = v3855;

    // 0x14283725a: sub r8, rax
    r8 = t163;

    // 0x14283725d: mov rcx, rsi
    rcx = v6742;

    // 0x142837260: imul rcx, rdx
    rcx = v6967;

    // 0x142837264: add rax, rcx
    rax = t164;

    // 0x142837267: sub r8, rcx
    r8 = t165;

    // 0x14283726a: sub rdx, rcx
    rdx = t166;

    // 0x14283726d: mov r13, r14
    r13 = v6768;

    // 0x142837270: mov rcx, r8
    rcx = v6999;

    // 0x142837273: imul rcx, r14
    rcx = v7017;

    // 0x142837277: add rax, rcx
    rax = t167;

    // 0x14283727a: mov rsi, rcx
    rsi = v7019;

    // 0x14283727d: mov rcx, rdx
    rcx = v7007;

    // 0x142837280: sub rcx, rsi
    rcx = t168;

    // 0x142837283: mov rdx, r11
    rdx = v6876;

    // 0x142837286: or rdx, r10
    rdx = v6920;

    // 0x142837289: mov r11, r9
    r11 = v6850;

    // 0x14283728c: or r11, rbx
    r11 = v7052;

    // 0x14283728f: mov r14, rdx
    r14 = v7045;

    // 0x142837296: or r14, r11
    r14 = t169;

    // 0x14283729d: or r14, rdi
    r14 = t170;

    // 0x1428372a0: imul rcx, r14
    rcx = t171;

    // 0x1428372a4: add rcx, rax
    rcx = t172;

    // 0x1428372ae: mov r10, qword ptr [rbp - 0xa0]
    r10 = v3201;

    // 0x1428372b5: or r10, qword ptr [rbp - 0x130]
    r10 = v3097;

    // 0x1428372c3: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v3868;

    // 0x1428372ca: sub rsi, r12
    rsi = t173;

    // 0x1428372d0: or r10, qword ptr [rbp - 0xe0]
    r10 = v2988;

    // 0x1428372d7: or r10, r11
    r10 = v7152;

    // 0x1428372da: or r10, rdx
    r10 = t174;

    // 0x1428372dd: or r10, rdi
    r10 = t175;

    // 0x1428372e0: imul r10, rsi
    r10 = t176;

    // 0x1428372e4: add r10, r12
    r10 = t177;

    // 0x1428372ed: mov rax, qword ptr [rbp - 0x78]
    rax = v3974;

    // 0x1428372f6: mov rdx, rax
    rdx = v7201;

    // 0x14283730b: mov rcx, rax
    rcx = v7201;

    // 0x142837348: or r13, rax
    r13 = v7321;

    // 0x142837392: or rcx, rax
    rcx = v7471;

    // 0x1428373aa: mov rsi, qword ptr [rbp - 0x98]
    rsi = v3881;

    // 0x1428373b1: sub rsi, rcx
    rsi = v7502;

    // 0x1428373b4: mov rdx, rsi
    rdx = v7504;

    // 0x1428373b7: mov rdi, rsi
    rdi = v7504;

    // 0x1428373ba: mov r8, qword ptr [rbp - 0x30]
    r8 = v3218;

    // 0x1428373be: imul rdx, r8
    rdx = v7512;

    // 0x1428373c2: sub rax, rcx
    rax = v7494;

    // 0x1428373c5: sub rax, rdx
    rax = t178;

    // 0x1428373d2: add rsi, rax
    rsi = t179;

    // 0x1428373d5: lea rax, [rdx + rcx]
    rax = v7518;

    // 0x1428373d9: mov rcx, rdi
    rcx = v7514;

    // 0x1428373df: imul rsi, qword ptr [rbp - 0x28]
    rsi = v7540;

    // 0x1428373e4: add rax, rsi
    rax = t180;

    // 0x1428373e7: sub rcx, rsi
    rcx = t181;

    // 0x1428373ea: imul rcx, r14
    rcx = t182;

    // 0x1428373ee: add rcx, rax
    rcx = t183;

    // 0x1428373f8: mov rdi, qword ptr [rbp - 0x88]
    rdi = v2805;

    // 0x1428373ff: mov rax, rdi
    rax = v7603;

    // 0x142837402: mov rdx, qword ptr [rbp - 0x120]
    rdx = v4101;

    // 0x142837424: or rbx, qword ptr [rbp - 0x20]
    rbx = v5696;

    // 0x142837428: imul rbx, rax
    rbx = t184;

    // 0x14283742c: add rdx, rbx
    rdx = t185;

    // 0x14283742f: mov rsi, qword ptr [rbp - 0x110]
    rsi = v5155;

    // 0x142837436: sub rsi, rdx
    rsi = t186;

    // 0x142837439: add rsi, rcx
    rsi = t187;

    // 0x14283743c: sub rax, rbx
    rax = t188;

    // 0x14283743f: add rbx, qword ptr [rbp - 0x128]
    rbx = t189;

    // 0x142837446: imul rsi, qword ptr [rbp - 0x10]
    rsi = v7672;

    // 0x14283744b: sub rax, rsi
    rax = t190;

    // 0x14283744e: add rbx, rsi
    rbx = t191;

    // 0x142837451: imul rax, qword ptr [rbp - 0x48]
    rax = t192;

    // 0x142837456: add rbx, rax
    rbx = t193;

    // 0x142837459: mov rax, r8
    rax = v7516;

    // 0x14283745c: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v3894;

    // 0x142837463: imul rax, rcx
    rax = v7730;

    // 0x142837471: imul r15, rax
    r15 = t194;

    // 0x142837475: mov r13, r15
    r13 = v7738;

    // 0x142837478: sub r13, rcx
    r13 = t195;

    // 0x142837485: mov rsi, rdi
    rsi = v7603;

    // 0x142837488: mov r14, rdi
    r14 = v7603;

    // 0x14283748b: xor rsi, rdx
    rsi = v7752;

    // 0x142837492: mov rcx, rsi
    rcx = v7765;

    // 0x142837499: mov rdi, rsi
    rdi = v7765;

    // 0x1428374a3: lea r12, [r14 + r13]
    r12 = v7744;

    // 0x1428374b1: xor r14, r9
    r14 = v7796;

    // 0x1428374b8: mov rcx, r14
    rcx = v7805;

    // 0x1428374bf: mov r8, r14
    r8 = v7805;

    // 0x1428374e4: imul rax, rcx
    rax = t196;

    // 0x1428374fc: add rcx, r13
    rcx = t197;

    // 0x1428374ff: mov rsi, qword ptr [rbp - 0x28]
    rsi = v5598;

    // 0x142837503: imul r12, rsi
    r12 = v7794;

    // 0x142837507: sub rcx, r12
    rcx = t198;

    // 0x142837514: add rdx, rcx
    rdx = t199;

    // 0x142837517: add rax, qword ptr [rbp - 0xd0]
    rax = t200;

    // 0x14283751e: sub r15, r12
    r15 = t201;

    // 0x142837521: add rax, r12
    rax = t202;

    // 0x142837524: mov r14, qword ptr [rbp - 0x20]
    r14 = v5696;

    // 0x142837528: imul rdx, r14
    rdx = t203;

    // 0x14283752c: sub r15, rdx
    r15 = t204;

    // 0x14283752f: add rax, rdx
    rax = t205;

    // 0x142837532: mov rdx, qword ptr [rbp - 0x68]
    rdx = v7074;

    // 0x142837536: imul r15, rdx
    r15 = t206;

    // 0x14283753a: add rax, r15
    rax = t207;

    // 0x14283753d: mov rcx, qword ptr [rbp - 0x140]
    rcx = v3628;

    // 0x142837544: or rcx, qword ptr [rbp - 0x148]
    rcx = v3550;

    // 0x14283754b: mov r15, qword ptr [rbp - 0xc8]
    r15 = v2673;

    // 0x142837552: mov rcx, qword ptr [rbp - 0x50]
    rcx = v6689;

    // 0x142837559: mov rcx, qword ptr [rbp - 0x80]
    rcx = v6944;

    // 0x142837561: mov rcx, qword ptr [rbp - 0x90]
    rcx = v7103;

    // 0x142837573: mov rcx, qword ptr [rbp - 0x98]
    rcx = v7584;

    // 0x14283758f: setne al
    rax = t208;

    // 0x142837592: mov rdi, qword ptr [rbp - 0xe0]
    rdi = v2988;

    // 0x142837599: or rdi, rsi
    rdi = v7897;

    // 0x14283759c: mov r12, rsi
    r12 = v7897;

    // 0x14283759f: or rdi, qword ptr [rbp - 0xa0]
    rdi = v8081;

    // 0x1428375a6: and al, byte ptr [rbp - 2]
    rax = t208;

    // 0x1428375a9: or al, byte ptr [rbp - 1]
    rax = t208;

    // 0x1428375b3: or rcx, rdx
    rcx = v7967;

    // 0x1428375b6: mov r10, rdx
    r10 = v7967;

    // 0x1428375c3: imul rax, rcx
    rax = t209;

    // 0x1428375d1: add rcx, rax
    rcx = t210;

    // 0x1428375d4: imul rcx, qword ptr [rbp - 0xd8]
    rcx = t211;

    // 0x1428375ed: mov r9, qword ptr [rbp - 0x138]
    r9 = v3920;

    // 0x1428375f4: mov rdx, r9
    rdx = v8164;

    // 0x1428375f7: imul rdx, rcx
    rdx = t212;

    // 0x1428375fb: imul rdi, r9
    rdi = v8164;

    // 0x142837603: imul rsi, rdi
    rsi = t213;

    // 0x142837607: mov rax, rdi
    rax = v8172;

    // 0x142837614: imul rax, rdi
    rax = t214;

    // 0x142837618: add rax, rdx
    rax = t215;

    // 0x142837628: sub rdx, r9
    rdx = t216;

    // 0x14283762b: imul rdx, rcx
    rdx = t217;

    // 0x142837639: add rcx, rdx
    rcx = t218;

    // 0x14283763c: mov rdx, r9
    rdx = v8164;

    // 0x14283763f: imul rdx, rdi
    rdx = t219;

    // 0x142837643: add rcx, rsi
    rcx = t220;

    // 0x142837646: add rdx, rsi
    rdx = t221;

    // 0x142837649: mov rdi, r14
    rdi = v7945;

    // 0x14283764c: imul rcx, r14
    rcx = t222;

    // 0x142837650: add rax, rcx
    rax = t223;

    // 0x142837653: sub rdx, rcx
    rdx = t224;

    // 0x142837656: imul rdx, r10
    rdx = t225;

    // 0x14283765a: add rdx, rax
    rdx = t226;

    // 0x14283766e: mov r14, qword ptr [rbp - 0x70]
    r14 = v3293;

    // 0x142837675: mov rdx, qword ptr [rbp - 0x150]
    rdx = v3933;

    // 0x14283767c: sub rdx, rax
    rdx = t227;

    // 0x142837689: add rcx, rdx
    rcx = t228;

    // 0x14283768c: or r11, qword ptr [rbp - 0x38]
    r11 = t229;

    // 0x142837690: or r11, rdi
    r11 = t230;

    // 0x142837693: imul r11, rcx
    r11 = t231;

    // 0x1428376a4: add rcx, r11
    rcx = t232;

    // 0x1428376ae: mov r10, qword ptr [rbp - 0xb8]
    r10 = v3959;

    // 0x1428376b5: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v5046;

    // 0x1428376bc: sub r10, rdx
    r10 = t233;

    // 0x1428376bf: mov r8, qword ptr [rbp - 0x30]
    r8 = v3218;

    // 0x1428376c3: mov rax, r8
    rax = v8386;

    // 0x1428376c6: imul rax, r10
    rax = v8378;

    // 0x1428376ca: add rdx, rax
    rdx = t234;

    // 0x1428376cd: mov rcx, qword ptr [rbp - 0x78]
    rcx = v3974;

    // 0x1428376d1: sub rcx, rdx
    rcx = t235;

    // 0x1428376d4: mov rsi, rdx
    rsi = v8394;

    // 0x1428376d7: imul rcx, r12
    rcx = v8404;

    // 0x1428376db: add rax, rcx
    rax = t236;

    // 0x1428376de: mov rdx, rcx
    rdx = v8414;

    // 0x1428376e1: sub r10, rax
    r10 = t237;

    // 0x1428376f1: sub rcx, rsi
    rcx = t238;

    // 0x1428376f4: lea rax, [rsi + rdx]
    rax = t239;

    // 0x1428376f8: sub rcx, rdx
    rcx = t240;

    // 0x1428376fb: mov rdx, qword ptr [rbp - 0x118]
    rdx = v5725;

    // 0x14283771d: mov rdx, r8
    rdx = v8386;

    // 0x142837720: imul r9, r8
    r9 = v8483;

    // 0x142837731: imul r8, r12
    r8 = v8493;

    // 0x142837735: mov rsi, rdi
    rsi = v8251;

    // 0x142837746: imul rdx, r11
    rdx = v8511;

    // 0x142837750: imul r11, rdi
    r11 = t241;

    // 0x142837754: imul rsi, r10
    rsi = t242;

    // 0x142837758: sub rcx, rsi
    rcx = t243;

    // 0x142837765: add rdi, rcx
    rdi = t244;

    // 0x142837768: add rax, rsi
    rax = t245;

    // 0x14283776b: sub r10, rsi
    r10 = t246;

    // 0x14283776e: mov r13, qword ptr [rbp - 0x10]
    r13 = v6067;

    // 0x142837772: imul rdi, r13
    rdi = v8551;

    // 0x142837776: add rax, rdi
    rax = t247;

    // 0x142837779: mov rcx, r10
    rcx = v8567;

    // 0x14283777c: sub rcx, rdi
    rcx = t248;

    // 0x14283777f: imul rcx, qword ptr [rbp - 0x48]
    rcx = t249;

    // 0x142837784: add rcx, rax
    rcx = t250;

    // 0x142837787: mov rdi, r15
    rdi = v7990;

    // 0x14283779b: mov r10, qword ptr [rbp - 0xe8]
    r10 = v3816;

    // 0x1428377a5: add rax, qword ptr [rbp - 0x60]
    rax = t251;

    // 0x1428377b6: mov r14, qword ptr [rbp - 0x40]
    r14 = v6096;

    // 0x1428377ba: imul rax, r14
    rax = t252;

    // 0x1428377be: sub rcx, rax
    rcx = t253;

    // 0x1428377cb: add rsi, rcx
    rsi = t254;

    // 0x1428377d8: add rcx, rax
    rcx = t255;

    // 0x1428377db: mov r12, qword ptr [rbp - 0x100]
    r12 = v6902;

    // 0x1428377e6: add rcx, rsi
    rcx = v8679;

    // 0x1428377f0: mov r15, qword ptr [rbp - 0x58]
    r15 = v2792;

    // 0x14283780d: sub rax, rcx
    rax = v8714;

    // 0x14283781d: add rsi, qword ptr [rbp - 0x108]
    rsi = t256;

    // 0x142837836: add rax, rcx
    rax = v8760;

    // 0x142837839: add rax, rsi
    rax = v8762;

    // 0x142837843: mov rcx, qword ptr [rbp - 0x18]
    rcx = v5339;

    // 0x142837857: add rax, rbx
    rax = v8801;

    // 0x142837861: sub r9, r11
    r9 = t257;

    // 0x14283786e: add rax, r9
    rax = t258;

    // 0x142837871: imul rax, r13
    rax = v8838;

    // 0x142837875: sub r9, rax
    r9 = t259;

    // 0x142837882: add rcx, r9
    rcx = t260;

    // 0x142837885: imul rcx, r14
    rcx = t261;

    // 0x142837889: sub r9, rcx
    r9 = t262;

    // 0x142837896: add rsi, r9
    rsi = t263;

    // 0x1428378a3: add rdx, r11
    rdx = t264;

    // 0x1428378a6: add rdx, rax
    rdx = t265;

    // 0x1428378a9: add rdx, rcx
    rdx = t266;

    // 0x1428378ac: add rdx, rsi
    rdx = v8926;

    // 0x1428378b9: add rax, rdx
    rax = t267;

    // 0x1428378bc: add rax, qword ptr [rbp - 0x50]
    rax = t268;

    // 0x1428378c0: mov r12, rdi
    r12 = v8611;

    // 0x1428378ca: pop rbp
    rbp = v2057;

    // 0x14043460d: mov rsp, r12
    rsp = v8960;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v8005;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v8018;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v2054;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v7191;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v8042;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7720;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v7973;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v8147;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v8277;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v8355;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v8603;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14043461d: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t269;
    *(uint8_t*)0x7fff001fee4e = t270;
    *(uint8_t*)0x7fff001fee4d = t271;
    *(uint8_t*)0x7fff001fee4c = t272;
    *(uint8_t*)0x7fff001fee4b = t273;
    *(uint8_t*)0x7fff001fee4a = t274;
    *(uint8_t*)0x7fff001fee49 = t275;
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
    *(uint8_t*)0x7fff001fee77 = t276;
    *(uint8_t*)0x7fff001fee76 = t277;
    *(uint8_t*)0x7fff001fee75 = t278;
    *(uint8_t*)0x7fff001fee74 = t279;
    *(uint8_t*)0x7fff001fee73 = t280;
    *(uint8_t*)0x7fff001fee72 = t281;
    *(uint8_t*)0x7fff001fee71 = t282;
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

    // 0x14038d07e: mov qword ptr [rsp + 0x50], r12
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x60;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x4;
    *(uint64_t*)0x7fff001fee88 = 0x600000000400;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t283;
    *(uint8_t*)0x7fff001fee96 = t284;
    *(uint8_t*)0x7fff001fee95 = t285;
    *(uint8_t*)0x7fff001fee94 = t286;
    *(uint8_t*)0x7fff001fee93 = t287;
    *(uint8_t*)0x7fff001fee92 = t288;
    *(uint8_t*)0x7fff001fee91 = t289;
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
    *(uint8_t*)0x7fff001feecf = t290;
    *(uint8_t*)0x7fff001feece = t291;
    *(uint8_t*)0x7fff001feecd = t292;
    *(uint8_t*)0x7fff001feecc = t293;
    *(uint8_t*)0x7fff001feecb = t294;
    *(uint8_t*)0x7fff001feeca = t295;
    *(uint8_t*)0x7fff001feec9 = t296;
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
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t297;
    *(uint8_t*)0x7fff001fee26 = t298;
    *(uint8_t*)0x7fff001fee25 = t299;
    *(uint8_t*)0x7fff001fee24 = t300;
    *(uint8_t*)0x7fff001fee23 = t301;
    *(uint8_t*)0x7fff001fee22 = t302;
    *(uint8_t*)0x7fff001fee21 = t303;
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
    *(uint8_t*)0x7fff001fef2f = t304;
    *(uint8_t*)0x7fff001fef2e = t305;
    *(uint8_t*)0x7fff001fef2d = t306;
    *(uint8_t*)0x7fff001fef2c = t307;
    *(uint8_t*)0x7fff001fef2b = t308;
    *(uint8_t*)0x7fff001fef2a = t309;
    *(uint8_t*)0x7fff001fef29 = t310;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t311;
    *(uint8_t*)0x7fff001fef3e = t312;
    *(uint8_t*)0x7fff001fef3d = t313;
    *(uint8_t*)0x7fff001fef3c = t314;
    *(uint8_t*)0x7fff001fef3b = t315;
    *(uint8_t*)0x7fff001fef3a = t316;
    *(uint8_t*)0x7fff001fef39 = t317;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t318;
    *(uint8_t*)0x7fff001fef46 = t319;
    *(uint8_t*)0x7fff001fef45 = t320;
    *(uint8_t*)0x7fff001fef44 = t321;
    *(uint8_t*)0x7fff001fef43 = t322;
    *(uint8_t*)0x7fff001fef42 = t323;
    *(uint8_t*)0x7fff001fef41 = t324;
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
    *(uint8_t*)0x7fff001fef67 = t325;
    *(uint8_t*)0x7fff001fef66 = t326;
    *(uint8_t*)0x7fff001fef65 = t327;
    *(uint8_t*)0x7fff001fef64 = t328;
    *(uint8_t*)0x7fff001fef63 = t329;
    *(uint8_t*)0x7fff001fef62 = t330;
    *(uint8_t*)0x7fff001fef61 = t331;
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
    *(uint8_t*)0x7fff001fef97 = t332;
    *(uint8_t*)0x7fff001fef96 = t333;
    *(uint8_t*)0x7fff001fef95 = t334;
    *(uint8_t*)0x7fff001fef94 = t335;
    *(uint8_t*)0x7fff001fef93 = t336;
    *(uint8_t*)0x7fff001fef92 = t337;
    *(uint8_t*)0x7fff001fef91 = t338;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t339;
    *(uint8_t*)0x7fff001fef9e = t340;
    *(uint8_t*)0x7fff001fef9d = t341;
    *(uint8_t*)0x7fff001fef9c = t342;
    *(uint8_t*)0x7fff001fef9b = t343;
    *(uint8_t*)0x7fff001fef9a = t344;
    *(uint8_t*)0x7fff001fef99 = t345;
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
    *(uint8_t*)0x7fff001fefb7 = t346;
    *(uint8_t*)0x7fff001fefb6 = t347;
    *(uint8_t*)0x7fff001fefb5 = t348;
    *(uint8_t*)0x7fff001fefb4 = t349;
    *(uint8_t*)0x7fff001fefb3 = t350;
    *(uint8_t*)0x7fff001fefb2 = t351;
    *(uint8_t*)0x7fff001fefb1 = t352;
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

    // 0x14042ebec: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1410e65ba: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1410e65cb: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1428364ca: push rbp
    *(uint8_t*)0x7fff001fee37 = t325;
    *(uint8_t*)0x7fff001fee36 = t326;
    *(uint8_t*)0x7fff001fee35 = t327;
    *(uint8_t*)0x7fff001fee34 = t328;
    *(uint8_t*)0x7fff001fee33 = t329;
    *(uint8_t*)0x7fff001fee32 = t330;
    *(uint8_t*)0x7fff001fee31 = t331;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1428364dd: mov qword ptr [rbp - 0x58], r15
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x1;
    *(uint8_t*)0x7fff001feddb = 0x40;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x3d;
    *(uint64_t*)0x7fff001fedd8 = v2792;

    // 0x1428364f4: mov qword ptr [rbp - 0xc8], r12
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x7f;
    *(uint8_t*)0x7fff001fed6c = 0xff;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x1f;
    *(uint8_t*)0x7fff001fed69 = 0xee;
    *(uint64_t*)0x7fff001fed68 = v2673;

    // 0x1428365a0: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v2988;

    // 0x1428365b4: mov qword ptr [rbp - 0x20], r8
    *(uint64_t*)0x7fff001fee10 = v2904;

    // 0x1428365da: mov qword ptr [rbp - 0x28], r15
    *(uint64_t*)0x7fff001fee08 = v2970;

    // 0x1428365f0: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v3097;

    // 0x14283663a: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142836640: mov qword ptr [rbp - 0xa0], rdx
    *(uint64_t*)0x7fff001fed90 = v3201;

    // 0x142836651: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v3218;

    // 0x142836663: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x6559abe7e89cc9ad;

    // 0x142836666: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x142836676: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x6559abe7e89cc9ae;

    // 0x14283667c: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v3271;

    // 0x1428366a1: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v3299;

    // 0x14283672a: mov qword ptr [rbp - 0x88], r14
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v2805;

    // 0x142836753: mov qword ptr [rbp - 0x50], r8
    *(uint64_t*)0x7fff001fede0 = v3434;

    // 0x142836769: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v3550;

    // 0x1428367ac: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v3628;

    // 0x1428367fc: cmp r13, rax
    *(bytes<0>*)<sym> = 0x5e3cf734ac0af132;

    // 0x142836833: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = 0x58;
    *(uint8_t*)0x7fff001fed4e = 0xe1;
    *(uint8_t*)0x7fff001fed4d = 0x4a;
    *(uint8_t*)0x7fff001fed4c = 0xb1;
    *(uint8_t*)0x7fff001fed4b = 0x68;
    *(uint8_t*)0x7fff001fed4a = 0xf4;
    *(uint8_t*)0x7fff001fed49 = 0xca;
    *(uint64_t*)0x7fff001fed48 = v3816;

    // 0x14283683e: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t353;
    *(uint8_t*)0x7fff001fedb6 = t354;
    *(uint8_t*)0x7fff001fedb5 = t355;
    *(uint8_t*)0x7fff001fedb4 = t356;
    *(uint8_t*)0x7fff001fedb3 = t357;
    *(uint8_t*)0x7fff001fedb2 = t358;
    *(uint8_t*)0x7fff001fedb1 = t359;
    *(uint64_t*)0x7fff001fedb0 = v3829;

    // 0x142836846: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = t360;
    *(uint8_t*)0x7fff001feda6 = t361;
    *(uint8_t*)0x7fff001feda5 = t362;
    *(uint8_t*)0x7fff001feda4 = t363;
    *(uint8_t*)0x7fff001feda3 = t364;
    *(uint8_t*)0x7fff001feda2 = t365;
    *(uint8_t*)0x7fff001feda1 = t366;
    *(uint64_t*)0x7fff001feda0 = v3842;

    // 0x142836851: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = t367;
    *(uint8_t*)0x7fff001fedce = t368;
    *(uint8_t*)0x7fff001fedcd = t369;
    *(uint8_t*)0x7fff001fedcc = t370;
    *(uint8_t*)0x7fff001fedcb = t371;
    *(uint8_t*)0x7fff001fedca = t372;
    *(uint8_t*)0x7fff001fedc9 = t373;
    *(uint64_t*)0x7fff001fedc8 = v3855;

    // 0x14283685c: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = t374;
    *(uint8_t*)0x7fff001fed86 = t375;
    *(uint8_t*)0x7fff001fed85 = t376;
    *(uint8_t*)0x7fff001fed84 = t377;
    *(uint8_t*)0x7fff001fed83 = t378;
    *(uint8_t*)0x7fff001fed82 = t379;
    *(uint8_t*)0x7fff001fed81 = t380;
    *(uint64_t*)0x7fff001fed80 = v3868;

    // 0x14283686a: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = t381;
    *(uint8_t*)0x7fff001fed9e = t382;
    *(uint8_t*)0x7fff001fed9d = t383;
    *(uint8_t*)0x7fff001fed9c = t384;
    *(uint8_t*)0x7fff001fed9b = t385;
    *(uint8_t*)0x7fff001fed9a = t386;
    *(uint8_t*)0x7fff001fed99 = t387;
    *(uint64_t*)0x7fff001fed98 = v3881;

    // 0x142836878: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = t388;
    *(uint8_t*)0x7fff001fed66 = t389;
    *(uint8_t*)0x7fff001fed65 = t390;
    *(uint8_t*)0x7fff001fed64 = t391;
    *(uint8_t*)0x7fff001fed63 = t392;
    *(uint8_t*)0x7fff001fed62 = t393;
    *(uint8_t*)0x7fff001fed61 = t394;
    *(uint64_t*)0x7fff001fed60 = v3894;

    // 0x142836886: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = t395;
    *(uint8_t*)0x7fff001fed5e = t396;
    *(uint8_t*)0x7fff001fed5d = t397;
    *(uint8_t*)0x7fff001fed5c = t398;
    *(uint8_t*)0x7fff001fed5b = t399;
    *(uint8_t*)0x7fff001fed5a = t400;
    *(uint8_t*)0x7fff001fed59 = t401;
    *(uint64_t*)0x7fff001fed58 = v3907;

    // 0x142836894: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = t402;
    *(uint8_t*)0x7fff001fecfe = t403;
    *(uint8_t*)0x7fff001fecfd = t404;
    *(uint8_t*)0x7fff001fecfc = t405;
    *(uint8_t*)0x7fff001fecfb = t406;
    *(uint8_t*)0x7fff001fecfa = t407;
    *(uint8_t*)0x7fff001fecf9 = t408;
    *(uint64_t*)0x7fff001fecf8 = v3920;

    // 0x1428368a2: mov qword ptr [rbp - 0x150], rcx
    *(uint8_t*)0x7fff001fece7 = t409;
    *(uint8_t*)0x7fff001fece6 = t410;
    *(uint8_t*)0x7fff001fece5 = t411;
    *(uint8_t*)0x7fff001fece4 = t412;
    *(uint8_t*)0x7fff001fece3 = t413;
    *(uint8_t*)0x7fff001fece2 = t414;
    *(uint8_t*)0x7fff001fece1 = t415;
    *(uint64_t*)0x7fff001fece0 = v3933;

    // 0x1428368b0: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t416;
    *(uint8_t*)0x7fff001fedfe = t417;
    *(uint8_t*)0x7fff001fedfd = t418;
    *(uint8_t*)0x7fff001fedfc = t419;
    *(uint8_t*)0x7fff001fedfb = t420;
    *(uint8_t*)0x7fff001fedfa = t421;
    *(uint8_t*)0x7fff001fedf9 = t422;
    *(uint64_t*)0x7fff001fedf8 = v3946;

    // 0x1428368bb: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = t423;
    *(uint8_t*)0x7fff001fed7e = t424;
    *(uint8_t*)0x7fff001fed7d = t425;
    *(uint8_t*)0x7fff001fed7c = t426;
    *(uint8_t*)0x7fff001fed7b = t427;
    *(uint8_t*)0x7fff001fed7a = t428;
    *(uint8_t*)0x7fff001fed79 = t429;
    *(uint64_t*)0x7fff001fed78 = v3959;

    // 0x1428368d0: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v3974;

    // 0x14283692c: mov qword ptr [rbp - 0xc0], r9
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x7f;
    *(uint8_t*)0x7fff001fed74 = 0xff;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x1f;
    *(uint8_t*)0x7fff001fed71 = 0xf0;
    *(uint64_t*)0x7fff001fed70 = v4014;

    // 0x142836936: mov qword ptr [rbp - 0x120], rsi
    *(uint8_t*)0x7fff001fed17 = 0x67;
    *(uint8_t*)0x7fff001fed16 = 0x99;
    *(uint8_t*)0x7fff001fed15 = 0x99;
    *(uint8_t*)0x7fff001fed14 = 0x43;
    *(uint8_t*)0x7fff001fed13 = 0x5f;
    *(uint8_t*)0x7fff001fed12 = 0x2c;
    *(uint8_t*)0x7fff001fed11 = 0x98;
    *(uint64_t*)0x7fff001fed10 = v4101;

    // 0x14283694a: mov qword ptr [rbp - 0x128], r9
    *(uint8_t*)0x7fff001fed0f = 0x8b;
    *(uint8_t*)0x7fff001fed0e = 0xf4;
    *(uint8_t*)0x7fff001fed0d = 0xf6;
    *(uint8_t*)0x7fff001fed0c = 0x6c;
    *(uint8_t*)0x7fff001fed0b = 0xe9;
    *(uint8_t*)0x7fff001fed0a = 0xbb;
    *(uint8_t*)0x7fff001fed09 = 0xaf;
    *(uint64_t*)0x7fff001fed08 = v4122;

    // 0x14283695b: mov qword ptr [rsi + rcx], r9
    *(uint8_t*)0x7fff001fecd7 = 0x8b;
    *(uint8_t*)0x7fff001fecd6 = 0xf4;
    *(uint8_t*)0x7fff001fecd5 = 0xf6;
    *(uint8_t*)0x7fff001fecd4 = 0x6c;
    *(uint8_t*)0x7fff001fecd3 = 0xe9;
    *(uint8_t*)0x7fff001fecd2 = 0xbb;
    *(uint8_t*)0x7fff001fecd1 = 0xaf;
    *(uint64_t*)0x7fff001fecd0 = v4122;

    // 0x1428369e8: mov qword ptr [rbp - 0x40], r8
    *(uint64_t*)0x7fff001fedf0 = v3661;

    // 0x142836a2f: mov qword ptr [rbp - 0x60], r14
    *(uint64_t*)0x7fff001fedd0 = v3740;

    // 0x142836ac9: cmp r13, rdx
    *(bytes<0>*)<sym> = 0xed2cc912ca90fbd8;

    // 0x142836ad0: mov qword ptr [rbp - 0x48], rdi
    *(uint64_t*)0x7fff001fede8 = v4596;

    // 0x142836afe: mov qword ptr [rbp - 0x70], r13
    *(uint8_t*)0x7fff001fedc7 = 0xd3;
    *(uint8_t*)0x7fff001fedc6 = 0x58;
    *(uint8_t*)0x7fff001fedc5 = 0x4e;
    *(uint8_t*)0x7fff001fedc4 = 0x3f;
    *(uint8_t*)0x7fff001fedc3 = 0x1f;
    *(uint8_t*)0x7fff001fedc2 = 0xd2;
    *(uint8_t*)0x7fff001fedc1 = 0xfc;
    *(uint64_t*)0x7fff001fedc0 = v3293;

    // 0x142836b63: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v4766;

    // 0x142836ba5: cmp ecx, 0x8963aa
    *(bytes<0>*)<sym> = 0x0;

    // 0x142836bb2: cmp r15d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142836c04: test ecx, 0xffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x142836c11: cmp r10d, 0xdd0546
    *(bytes<0>*)<sym> = 0x0;

    // 0x142836c1f: cmp r8d, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x142836c30: mov qword ptr [rbp - 0xa8], rdi
    *(uint8_t*)0x7fff001fed8f = v4144;
    *(uint8_t*)0x7fff001fed8e = v4145;
    *(uint8_t*)0x7fff001fed8d = v4146;
    *(uint8_t*)0x7fff001fed8c = v4147;
    *(uint8_t*)0x7fff001fed8b = v4148;
    *(uint8_t*)0x7fff001fed8a = v4149;
    *(uint8_t*)0x7fff001fed89 = v4150;
    *(uint64_t*)0x7fff001fed88 = v5046;

    // 0x142836c41: test esi, 0xffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x142836c71: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = 0x7d;
    *(uint8_t*)0x7fff001fed26 = 0x8;
    *(uint8_t*)0x7fff001fed25 = 0xdd;
    *(uint8_t*)0x7fff001fed24 = 0x5;
    *(uint8_t*)0x7fff001fed23 = 0x46;
    *(uint8_t*)0x7fff001fed22 = 0x89;
    *(uint8_t*)0x7fff001fed21 = 0x63;
    *(uint64_t*)0x7fff001fed20 = v5155;

    // 0x142836cd8: mov qword ptr [rcx + r9], rax
    *(uint8_t*)0x7fff001ff00f = 0x7d;
    *(uint8_t*)0x7fff001ff00e = 0x8;
    *(uint8_t*)0x7fff001ff00d = 0xdd;
    *(uint8_t*)0x7fff001ff00c = 0x5;
    *(uint8_t*)0x7fff001ff00b = 0x46;
    *(uint8_t*)0x7fff001ff00a = 0x89;
    *(uint8_t*)0x7fff001ff009 = 0x63;
    *(uint64_t*)0x7fff001ff008 = v5223;

    // 0x142836d16: mov qword ptr [rbp - 0x18], rdi
    *(uint8_t*)0x7fff001fee1f = 0x6c;
    *(uint8_t*)0x7fff001fee1e = 0x8e;
    *(uint8_t*)0x7fff001fee1d = 0x6c;
    *(uint8_t*)0x7fff001fee1c = 0xda;
    *(uint8_t*)0x7fff001fee1b = 0x2a;
    *(uint8_t*)0x7fff001fee1a = 0xd;
    *(uint8_t*)0x7fff001fee19 = 0x20;
    *(uint64_t*)0x7fff001fee18 = v5339;

    // 0x142836df8: mov qword ptr [rbp - 0x28], rdi
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5598;

    // 0x142836e18: setne byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = t430;
    *(uint8_t*)0x7fff001fee2e = t430;

    // 0x142836e1c: or ecx, dword ptr [rbp - 0x40]
    *(bytes<0>*)<sym> = t431;

    // 0x142836e4b: and r10d, r9d
    *(bytes<0>*)<sym> = t432;

    // 0x142836e4e: mov qword ptr [rbp - 0x20], r10
    *(uint8_t*)0x7fff001fee17 = t433;
    *(uint8_t*)0x7fff001fee16 = t434;
    *(uint8_t*)0x7fff001fee15 = t435;
    *(uint8_t*)0x7fff001fee14 = t436;
    *(uint8_t*)0x7fff001fee13 = t437;
    *(uint8_t*)0x7fff001fee12 = t438;
    *(uint8_t*)0x7fff001fee11 = t439;
    *(uint64_t*)0x7fff001fee10 = v5696;

    // 0x142836e5d: mov qword ptr [rbp - 0x118], r8
    *(uint8_t*)0x7fff001fed1f = 0x8f;
    *(uint8_t*)0x7fff001fed1e = 0x7b;
    *(uint8_t*)0x7fff001fed1d = 0x64;
    *(uint8_t*)0x7fff001fed1c = 0xac;
    *(uint8_t*)0x7fff001fed1b = 0x3a;
    *(uint8_t*)0x7fff001fed1a = 0x61;
    *(uint8_t*)0x7fff001fed19 = 0xf4;
    *(uint64_t*)0x7fff001fed18 = v5725;

    // 0x142836f88: mov qword ptr [rbp - 0x10], r8
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6067;

    // 0x142836f9b: and ecx, r9d
    *(bytes<0>*)<sym> = t440;

    // 0x142836fa1: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = t441;
    *(uint8_t*)0x7fff001fedf6 = t442;
    *(uint8_t*)0x7fff001fedf5 = t443;
    *(uint8_t*)0x7fff001fedf4 = t444;
    *(uint8_t*)0x7fff001fedf3 = t445;
    *(uint8_t*)0x7fff001fedf2 = t446;
    *(uint8_t*)0x7fff001fedf1 = t447;
    *(uint64_t*)0x7fff001fedf0 = v6096;

    // 0x142836fd4: mov qword ptr [rbp - 0x60], r8
    *(uint8_t*)0x7fff001fedd7 = t448;
    *(uint8_t*)0x7fff001fedd6 = t449;
    *(uint8_t*)0x7fff001fedd5 = t450;
    *(uint8_t*)0x7fff001fedd4 = t451;
    *(uint8_t*)0x7fff001fedd3 = t452;
    *(uint8_t*)0x7fff001fedd2 = t453;
    *(uint8_t*)0x7fff001fedd1 = t454;
    *(uint64_t*)0x7fff001fedd0 = v6167;

    // 0x14283710c: cmp r10, rcx
    *(bytes<0>*)<sym> = t455;

    // 0x142837150: mov qword ptr [rbp - 0x108], r10
    *(uint8_t*)0x7fff001fed2f = t456;
    *(uint8_t*)0x7fff001fed2e = t457;
    *(uint8_t*)0x7fff001fed2d = t458;
    *(uint8_t*)0x7fff001fed2c = t459;
    *(uint8_t*)0x7fff001fed2b = t460;
    *(uint8_t*)0x7fff001fed2a = t461;
    *(uint8_t*)0x7fff001fed29 = t462;
    *(uint64_t*)0x7fff001fed28 = v6595;

    // 0x142837194: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = t463;
    *(uint8_t*)0x7fff001fede6 = t464;
    *(uint8_t*)0x7fff001fede5 = t465;
    *(uint8_t*)0x7fff001fede4 = t466;
    *(uint8_t*)0x7fff001fede3 = t467;
    *(uint8_t*)0x7fff001fede2 = t468;
    *(uint8_t*)0x7fff001fede1 = t469;
    *(uint64_t*)0x7fff001fede0 = v6689;

    // 0x142837218: mov qword ptr [rbp - 0xf8], r10
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v6683;

    // 0x142837222: mov qword ptr [rbp - 0xf0], r13
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v6439;

    // 0x14283722c: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v6902;

    // 0x14283723a: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t470;
    *(uint8_t*)0x7fff001fedee = t471;
    *(uint8_t*)0x7fff001feded = t472;
    *(uint8_t*)0x7fff001fedec = t473;
    *(uint8_t*)0x7fff001fedeb = t445;
    *(uint8_t*)0x7fff001fedea = t446;
    *(uint8_t*)0x7fff001fede9 = t447;
    *(uint64_t*)0x7fff001fede8 = v6922;

    // 0x142837245: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fedb7 = t474;
    *(uint8_t*)0x7fff001fedb6 = t475;
    *(uint8_t*)0x7fff001fedb5 = t476;
    *(uint8_t*)0x7fff001fedb4 = t477;
    *(uint8_t*)0x7fff001fedb3 = t478;
    *(uint8_t*)0x7fff001fedb2 = t479;
    *(uint8_t*)0x7fff001fedb1 = t480;
    *(uint64_t*)0x7fff001fedb0 = v6944;

    // 0x142837292: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = t481;
    *(uint8_t*)0x7fff001fedfe = t482;
    *(uint8_t*)0x7fff001fedfd = t483;
    *(uint8_t*)0x7fff001fedfc = t484;
    *(uint8_t*)0x7fff001fedfb = t445;
    *(uint8_t*)0x7fff001fedfa = t446;
    *(uint8_t*)0x7fff001fedf9 = t447;
    *(uint64_t*)0x7fff001fedf8 = v7045;

    // 0x142837299: mov qword ptr [rbp - 0x68], r14
    *(uint8_t*)0x7fff001fedcf = t485;
    *(uint8_t*)0x7fff001fedce = t486;
    *(uint8_t*)0x7fff001fedcd = t487;
    *(uint8_t*)0x7fff001fedcc = t488;
    *(uint8_t*)0x7fff001fedcb = t489;
    *(uint8_t*)0x7fff001fedca = t490;
    *(uint8_t*)0x7fff001fedc9 = t491;
    *(uint64_t*)0x7fff001fedc8 = v7074;

    // 0x1428372a7: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = t492;
    *(uint8_t*)0x7fff001feda6 = t493;
    *(uint8_t*)0x7fff001feda5 = t494;
    *(uint8_t*)0x7fff001feda4 = t495;
    *(uint8_t*)0x7fff001feda3 = t496;
    *(uint8_t*)0x7fff001feda2 = t497;
    *(uint8_t*)0x7fff001feda1 = t498;
    *(uint64_t*)0x7fff001feda0 = v7103;

    // 0x1428372bc: mov qword ptr [rbp - 0xa0], r10
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v7124;

    // 0x142837314: cmp edi, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14283731e: cmp esi, edi
    *(bytes<0>*)<sym> = 0xf8000001;

    // 0x14283734d: test edx, 0x7ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14283735b: cmp esi, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14283736a: test ebx, 0x7e00001
    *(bytes<0>*)<sym> = 0x7e00001;

    // 0x142837378: cmp edi, esi
    *(bytes<0>*)<sym> = 0xffe00001;

    // 0x1428373f1: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = t499;
    *(uint8_t*)0x7fff001fed9e = t500;
    *(uint8_t*)0x7fff001fed9d = t501;
    *(uint8_t*)0x7fff001fed9c = t502;
    *(uint8_t*)0x7fff001fed9b = t503;
    *(uint8_t*)0x7fff001fed9a = t504;
    *(uint8_t*)0x7fff001fed99 = t505;
    *(uint64_t*)0x7fff001fed98 = v7584;

    // 0x142837556: mov qword ptr [r15], rcx
    *(uint8_t*)0x7fff001fee47 = t506;
    *(uint8_t*)0x7fff001fee46 = t507;
    *(uint8_t*)0x7fff001fee45 = t508;
    *(uint8_t*)0x7fff001fee44 = t509;
    *(uint8_t*)0x7fff001fee43 = t510;
    *(uint8_t*)0x7fff001fee42 = t511;
    *(uint8_t*)0x7fff001fee41 = t512;
    *(uint64_t*)0x7fff001fee40 = v7992;

    // 0x14283755d: mov qword ptr [r15 + 8], rcx
    *(uint8_t*)0x7fff001fee4f = t513;
    *(uint8_t*)0x7fff001fee4e = t514;
    *(uint8_t*)0x7fff001fee4d = t515;
    *(uint8_t*)0x7fff001fee4c = t516;
    *(uint8_t*)0x7fff001fee4b = t517;
    *(uint8_t*)0x7fff001fee4a = t518;
    *(uint8_t*)0x7fff001fee49 = t519;
    *(uint64_t*)0x7fff001fee48 = v8005;

    // 0x142837568: mov qword ptr [r15 + 0x30], rcx
    *(uint8_t*)0x7fff001fee77 = t520;
    *(uint8_t*)0x7fff001fee76 = t521;
    *(uint8_t*)0x7fff001fee75 = t522;
    *(uint8_t*)0x7fff001fee74 = t523;
    *(uint8_t*)0x7fff001fee73 = t524;
    *(uint8_t*)0x7fff001fee72 = t525;
    *(uint8_t*)0x7fff001fee71 = t526;
    *(uint64_t*)0x7fff001fee70 = v8018;

    // 0x14283756c: mov qword ptr [r15 + 0x88], r10
    *(uint8_t*)0x7fff001feecf = t527;
    *(uint8_t*)0x7fff001feece = t528;
    *(uint8_t*)0x7fff001feecd = t529;
    *(uint8_t*)0x7fff001feecc = t530;
    *(uint8_t*)0x7fff001feecb = t531;
    *(uint8_t*)0x7fff001feeca = t532;
    *(uint8_t*)0x7fff001feec9 = t533;
    *(uint64_t*)0x7fff001feec8 = v7191;

    // 0x14283757a: mov qword ptr [r15 + 0xe8], rcx
    *(uint8_t*)0x7fff001fef2f = t534;
    *(uint8_t*)0x7fff001fef2e = t535;
    *(uint8_t*)0x7fff001fef2d = t536;
    *(uint8_t*)0x7fff001fef2c = t537;
    *(uint8_t*)0x7fff001fef2b = t538;
    *(uint8_t*)0x7fff001fef2a = t539;
    *(uint8_t*)0x7fff001fef29 = t540;
    *(uint64_t*)0x7fff001fef28 = v8042;

    // 0x142837581: mov qword ptr [r15 + 0xf0], rbx
    *(uint8_t*)0x7fff001fef37 = t541;
    *(uint8_t*)0x7fff001fef36 = t542;
    *(uint8_t*)0x7fff001fef35 = t543;
    *(uint8_t*)0x7fff001fef34 = t544;
    *(uint8_t*)0x7fff001fef33 = t545;
    *(uint8_t*)0x7fff001fef32 = t546;
    *(uint8_t*)0x7fff001fef31 = t547;
    *(uint64_t*)0x7fff001fef30 = v7720;

    // 0x142837588: mov qword ptr [r15 + 0xf8], rax
    *(uint8_t*)0x7fff001fef3f = t548;
    *(uint8_t*)0x7fff001fef3e = t549;
    *(uint8_t*)0x7fff001fef3d = t550;
    *(uint8_t*)0x7fff001fef3c = t551;
    *(uint8_t*)0x7fff001fef3b = t552;
    *(uint8_t*)0x7fff001fef3a = t553;
    *(uint8_t*)0x7fff001fef39 = t554;
    *(uint64_t*)0x7fff001fef38 = v7973;

    // 0x1428375dc: mov qword ptr [r15 + 0x100], rcx
    *(uint8_t*)0x7fff001fef47 = t555;
    *(uint8_t*)0x7fff001fef46 = t556;
    *(uint8_t*)0x7fff001fef45 = t557;
    *(uint8_t*)0x7fff001fef44 = t558;
    *(uint8_t*)0x7fff001fef43 = t559;
    *(uint8_t*)0x7fff001fef42 = t560;
    *(uint8_t*)0x7fff001fef41 = t561;
    *(uint64_t*)0x7fff001fef40 = v8147;

    // 0x14283765d: mov qword ptr [r15 + 0x120], rdx
    *(uint8_t*)0x7fff001fef67 = t562;
    *(uint8_t*)0x7fff001fef66 = t563;
    *(uint8_t*)0x7fff001fef65 = t564;
    *(uint8_t*)0x7fff001fef64 = t565;
    *(uint8_t*)0x7fff001fef63 = t566;
    *(uint8_t*)0x7fff001fef62 = t567;
    *(uint8_t*)0x7fff001fef61 = t568;
    *(uint64_t*)0x7fff001fef60 = v8277;

    // 0x1428376a7: mov qword ptr [r15 + 0x150], rcx
    *(uint8_t*)0x7fff001fef97 = t569;
    *(uint8_t*)0x7fff001fef96 = t570;
    *(uint8_t*)0x7fff001fef95 = t571;
    *(uint8_t*)0x7fff001fef94 = t572;
    *(uint8_t*)0x7fff001fef93 = t573;
    *(uint8_t*)0x7fff001fef92 = t574;
    *(uint8_t*)0x7fff001fef91 = t575;
    *(uint64_t*)0x7fff001fef90 = v8355;

    // 0x14283778a: mov qword ptr [r15 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t576;
    *(uint8_t*)0x7fff001fefb6 = t577;
    *(uint8_t*)0x7fff001fefb5 = t578;
    *(uint8_t*)0x7fff001fefb4 = t579;
    *(uint8_t*)0x7fff001fefb3 = t580;
    *(uint8_t*)0x7fff001fefb2 = t581;
    *(uint8_t*)0x7fff001fefb1 = t582;
    *(uint64_t*)0x7fff001fefb0 = v8603;

    // 0x1428377e9: mov qword ptr [r15 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t583;
    *(uint8_t*)0x7fff001fefde = t584;
    *(uint8_t*)0x7fff001fefdd = t585;
    *(uint8_t*)0x7fff001fefdc = t586;
    *(uint8_t*)0x7fff001fefdb = t587;
    *(uint8_t*)0x7fff001fefda = t588;
    *(uint8_t*)0x7fff001fefd9 = t589;
    *(uint64_t*)0x7fff001fefd8 = v8693;

    // 0x14283783c: mov qword ptr [rdi + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = 0xdd;
    *(uint8_t*)0x7fff001fefe6 = 0xf0;
    *(uint8_t*)0x7fff001fefe5 = 0x82;
    *(uint8_t*)0x7fff001fefe4 = 0xbf;
    *(uint8_t*)0x7fff001fefe3 = 0xcc;
    *(uint8_t*)0x7fff001fefe2 = 0x81;
    *(uint8_t*)0x7fff001fefe1 = 0xa4;
    *(uint64_t*)0x7fff001fefe0 = v8770;

    // 0x14283785a: mov qword ptr [rdi + 0x1a8], rax
    *(uint8_t*)0x7fff001fefef = 0xd3;
    *(uint8_t*)0x7fff001fefee = 0x87;
    *(uint8_t*)0x7fff001fefed = 0xb8;
    *(uint8_t*)0x7fff001fefec = 0xef;
    *(uint8_t*)0x7fff001fefeb = 0x40;
    *(uint8_t*)0x7fff001fefea = 0x97;
    *(uint8_t*)0x7fff001fefe9 = 0x85;
    *(uint64_t*)0x7fff001fefe8 = v8809;

    // 0x140434610: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x43;
    *(uint8_t*)0x7fff001fee39 = 0x46;
    *(uint64_t*)0x7fff001fee38 = 0x140434615;

    // 0x14043461d: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x43;
    *(uint8_t*)0x7fff001feff9 = 0x46;
    *(uint64_t*)0x7fff001feff8 = 0x140434621;

    // 0x7d08dd05468963aa: add byte ptr [rax], al
    *(uint8_t*)0x7d08dd05468963aa = t590;
    *(uint8_t*)0x7d08dd05468963aa = t590;

    // 0x7d08dd05468963ac: add byte ptr [rax], al
    *(uint8_t*)0x7d08dd05468963aa = t591;
    *(uint8_t*)0x7d08dd05468963aa = t591;

    // 0x7d08dd05468963ae: add byte ptr [rax], al
    *(uint8_t*)0x7d08dd05468963aa = t592;
    *(uint8_t*)0x7d08dd05468963aa = t592;

    // 0x7d08dd05468963b0: add byte ptr [rax], al
    *(uint8_t*)0x7d08dd05468963aa = t593;
    *(uint8_t*)0x7d08dd05468963aa = t593;

    // 0x7d08dd05468963b2: add byte ptr [rax], al
    *(uint8_t*)0x7d08dd05468963aa = t594;
    *(uint8_t*)0x7d08dd05468963aa = t594;

    // 0x7d08dd05468963b4: add byte ptr [rax], al
    *(uint8_t*)0x7d08dd05468963aa = t595;
    *(uint8_t*)0x7d08dd05468963aa = t595;

    // 0x7d08dd05468963b6: add byte ptr [rax], al
    *(uint8_t*)0x7d08dd05468963aa = t596;
    *(uint8_t*)0x7d08dd05468963aa = t596;

    // 0x7d08dd05468963b8: add byte ptr [rax], al
    *(uint8_t*)0x7d08dd05468963aa = t597;
    *(uint8_t*)0x7d08dd05468963aa = t597;

    // 0x7d08dd05468963ba: add byte ptr [rax], al
    *(uint8_t*)0x7d08dd05468963aa = t598;
    *(uint8_t*)0x7d08dd05468963aa = t598;

    // 0x7d08dd05468963bc: add byte ptr [rax], al
    *(uint8_t*)0x7d08dd05468963aa = t599;
    *(uint8_t*)0x7d08dd05468963aa = t599;

    // 0x7d08dd05468963be: add byte ptr [rax], al
    *(uint8_t*)0x7d08dd05468963aa = t600;
    *(uint8_t*)0x7d08dd05468963aa = t600;

    // 0x7d08dd05468963c0: add byte ptr [rax], al
    *(uint8_t*)0x7d08dd05468963aa = t601;
    *(uint8_t*)0x7d08dd05468963aa = t601;

    // 0x7d08dd05468963c2: add byte ptr [rax], al
    *(uint8_t*)0x7d08dd05468963aa = t602;
    *(uint8_t*)0x7d08dd05468963aa = t602;

    // 0x7d08dd05468963c4: add byte ptr [rax], al
    *(uint8_t*)0x7d08dd05468963aa = t603;
    *(uint8_t*)0x7d08dd05468963aa = t603;

    // 0x7d08dd05468963c6: add byte ptr [rax], al
    *(uint8_t*)0x7d08dd05468963aa = t604;
    *(uint8_t*)0x7d08dd05468963aa = t604;

    // 0x7d08dd05468963c8: add byte ptr [rax], al
    *(uint8_t*)0x7d08dd05468963aa = t605;
    *(uint8_t*)0x7d08dd05468963aa = t605;

    // 0x7d08dd05468963ca: add byte ptr [rax], al
    *(uint8_t*)0x7d08dd05468963aa = t606;
    *(uint8_t*)0x7d08dd05468963aa = t606;

    // 0x7d08dd05468963cc: add byte ptr [rax], al
    *(uint8_t*)0x7d08dd05468963aa = t607;
    *(uint8_t*)0x7d08dd05468963aa = t607;

    // 0x7d08dd05468963ce: add byte ptr [rax], al
    *(uint8_t*)0x7d08dd05468963aa = t608;
    *(uint8_t*)0x7d08dd05468963aa = t608;

    // 0x7d08dd05468963d0: add byte ptr [rax], al
    *(uint8_t*)0x7d08dd05468963aa = t609;
    *(uint8_t*)0x7d08dd05468963aa = t609;

    // 0x7d08dd05468963d2: add byte ptr [rax], al
    *(uint8_t*)0x7d08dd05468963aa = t610;
    *(uint8_t*)0x7d08dd05468963aa = t610;

    // 0x7d08dd05468963d4: add byte ptr [rax], al
    *(uint8_t*)0x7d08dd05468963aa = t611;
    *(uint8_t*)0x7d08dd05468963aa = t611;

    // 0x7d08dd05468963d6: add byte ptr [rax], al
    *(uint8_t*)0x7d08dd05468963aa = t612;
    *(uint8_t*)0x7d08dd05468963aa = t612;

    // 0x7d08dd05468963d8: add byte ptr [rax], al
    *(uint8_t*)0x7d08dd05468963aa = t613;
    *(uint8_t*)0x7d08dd05468963aa = t613;

    // 0x7d08dd05468963da: add byte ptr [rax], al
    *(uint8_t*)0x7d08dd05468963aa = t614;
    *(uint8_t*)0x7d08dd05468963aa = t614;

    // 0x7d08dd05468963dc: add byte ptr [rax], al
    *(uint8_t*)0x7d08dd05468963aa = t615;
    *(uint8_t*)0x7d08dd05468963aa = t615;

    // 0x7d08dd05468963de: add byte ptr [rax], al
    *(uint8_t*)0x7d08dd05468963aa = t616;
    *(uint8_t*)0x7d08dd05468963aa = t616;

    // 0x7d08dd05468963e0: add byte ptr [rax], al
    *(uint8_t*)0x7d08dd05468963aa = t617;
    *(uint8_t*)0x7d08dd05468963aa = t617;

    // 0x7d08dd05468963e2: add byte ptr [rax], al
    *(uint8_t*)0x7d08dd05468963aa = t618;
    *(uint8_t*)0x7d08dd05468963aa = t618;

    // 0x7d08dd05468963e4: add byte ptr [rax], al
    *(uint8_t*)0x7d08dd05468963aa = t619;
    *(uint8_t*)0x7d08dd05468963aa = t619;

    // 0x7d08dd05468963e6: add byte ptr [rax], al
    *(uint8_t*)0x7d08dd05468963aa = t620;
    *(uint8_t*)0x7d08dd05468963aa = t620;

    // 0x7d08dd05468963e8: add byte ptr [rax], al
    *(uint8_t*)0x7d08dd05468963aa = t621;
    *(uint8_t*)0x7d08dd05468963aa = t621;

    // 0x7d08dd05468963ea: add byte ptr [rax], al
    *(uint8_t*)0x7d08dd05468963aa = t622;
    *(uint8_t*)0x7d08dd05468963aa = t622;

    // 0x7d08dd05468963ec: add byte ptr [rax], al
    *(uint8_t*)0x7d08dd05468963aa = t623;
    *(uint8_t*)0x7d08dd05468963aa = t623;

    // 0x7d08dd05468963ee: add byte ptr [rax], al
    *(uint8_t*)0x7d08dd05468963aa = t624;
    *(uint8_t*)0x7d08dd05468963aa = t624;

    // 0x7d08dd05468963f0: add byte ptr [rax], al
    *(uint8_t*)0x7d08dd05468963aa = t625;
    *(uint8_t*)0x7d08dd05468963aa = t625;

    // 0x7d08dd05468963f2: add byte ptr [rax], al
    *(uint8_t*)0x7d08dd05468963aa = t626;
    *(uint8_t*)0x7d08dd05468963aa = t626;

    // 0x7d08dd05468963f4: add byte ptr [rax], al
    *(uint8_t*)0x7d08dd05468963aa = t627;
    *(uint8_t*)0x7d08dd05468963aa = t627;

    // 0x7d08dd05468963f6: add byte ptr [rax], al
    *(uint8_t*)0x7d08dd05468963aa = t628;
    *(uint8_t*)0x7d08dd05468963aa = t628;

    // 0x7d08dd05468963f8: add byte ptr [rax], al
    *(uint8_t*)0x7d08dd05468963aa = t629;
    *(uint8_t*)0x7d08dd05468963aa = t629;

    // 0x7d08dd05468963fa: add byte ptr [rax], al
    *(uint8_t*)0x7d08dd05468963aa = t630;
    *(uint8_t*)0x7d08dd05468963aa = t630;

    // 0x7d08dd05468963fc: add byte ptr [rax], al
    *(uint8_t*)0x7d08dd05468963aa = t631;
    *(uint8_t*)0x7d08dd05468963aa = t631;

    // 0x7d08dd05468963fe: add byte ptr [rax], al
    *(uint8_t*)0x7d08dd05468963aa = t632;
    *(uint8_t*)0x7d08dd05468963aa = t632;
```
