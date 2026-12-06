# Devirtualized pseudocode — chain bdll_180399cea

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x180399cea` |
| seed | `0x405f22d7df53e79f` |
| insns_emulated | `3711` |
| expected_insns | `1255` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x5262d9979df63f00` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1236 |
| raw mem_writes | 6070 |
| stmts after lifting | 2704 |
| constant-only writes before fold | 1346 |
| constant-only writes after fold  | 1346 |
| byte-stores coalesced | 136 |
| stmts killed by DCE | 850 |
| CSE duplicate RHS avoided | 91 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.50 |

## Final register state (meta.final_regs)

```
   rax = 0x5262d9979df62cb2
   rcx = 0x0
   rdx = 0x0
   r12 = 0xb24ed861324edbb3
   r13 = 0xe1cca2dff601582
   rsp = 0x7fff001fef68
   rip = 0x5262d9979df63f02
```

## CSE common sub-expressions

```
    t1 = (v5359 ^ v5355)
    t2 = (v5361 * v5355)
    t3 = (v5372 >> 0x3c)
    t4 = (v5381 >> 0x20)
    t5 = (v5383 >> (zext<64>(extract<7:0>(v5374)) & 0x3f))
    t6 = (v5399 ^ v5397)
    t7 = (v5401 * v5397)
    t8 = (v5412 >> 0x3c)
    t9 = (v5421 >> 0x20)
   t10 = (v5423 >> (zext<64>(extract<7:0>(v5414)) & 0x3f))
   t11 = (v5390 ^ v5368)
   t12 = (v5437 * v5355)
   t13 = (v5430 ^ v5408)
   t14 = (v5448 * v5397)
   t15 = (v5444 ^ v5455)
   t16 = (v5466 ^ v5459)
   t17 = (v5477 ^ v5475)
   t18 = (v5479 * v5475)
   t19 = (v5490 >> 0x3c)
   t20 = (v5499 >> 0x20)
   t21 = (v5501 >> (zext<64>(extract<7:0>(v5492)) & 0x3f))
   t22 = (v5508 ^ v5486)
   t23 = (v5515 * v5475)
   t24 = (v5522 ^ v5455)
   t25 = (v5533 ^ v5526)
   t26 = (v5544 ^ v5542)
   t27 = (v5546 * v5542)
   t28 = (v5557 >> 0x3c)
   t29 = (v5566 >> 0x20)
   t30 = (v5568 >> (zext<64>(extract<7:0>(v5559)) & 0x3f))
   t31 = (v5535 | v5468)
   t32 = (v5575 ^ v5553)
   t33 = (v5589 * v5542)
   t34 = (v5596 ^ v5455)
   t35 = (v5607 ^ v5600)
   t36 = (v5609 | v5582)
   t37 = concat(0x0, ((v5699 == 1) ? 0x1 : 0x0))
   t38 = zext<?>(v5705)
   t39 = (v5728 ^ v5726)
   t40 = (v5730 * v5726)
   t41 = (v5741 >> 0x3c)
   t42 = (v5750 >> 0x20)
   t43 = (v5752 >> (zext<64>(extract<7:0>(v5743)) & 0x3f))
   t44 = (v5759 ^ v5737)
   t45 = (v5766 * v5726)
   t46 = (v5773 ^ v5455)
   t47 = (v5659 + v5777)
   t48 = (v5795 - v5690)
   t49 = (v5805 + v5797)
   t50 = (v5807 * v5713)
   t51 = (v5815 + v5690)
   t52 = (v5832 - v5819)
   t53 = (v5884 + v5834)
   t54 = (v6253 - v5815)
   t55 = (v6279 ^ v6277)
   t56 = (v6281 * v6277)
   t57 = (v6292 >> 0x3c)
   t58 = (v6301 >> 0x20)
   t59 = (v6303 >> (zext<64>(extract<7:0>(v6294)) & 0x3f))
   t60 = (v6317 + v6269)
   t61 = (v6310 ^ v6288)
   t62 = (v6327 * v6277)
   t63 = (v6340 ^ v6338)
   t64 = (v6342 * v6338)
   t65 = (v6353 >> 0x3c)
   t66 = (v6362 >> 0x20)
   t67 = (v6364 >> (zext<64>(extract<7:0>(v6355)) & 0x3f))
   t68 = (v6371 ^ v6349)
   t69 = (v6378 * v6338)
   t70 = (v6334 ^ v6385)
   t71 = (v6398 ^ v6396)
   t72 = (v6400 * v6396)
   t73 = (v6411 >> 0x3c)
   t74 = (v6420 >> 0x20)
   t75 = (v6422 >> (zext<64>(extract<7:0>(v6413)) & 0x3f))
   t76 = (v6436 ^ v6389)
   t77 = (v6429 ^ v6407)
   t78 = (v6445 * v6396)
   t79 = (v6452 ^ v6385)
   t80 = (v6463 ^ v6456)
   t81 = (v6465 | v6438)
   t82 = (v6481 ^ v6479)
   t83 = (v6483 * v6479)
   t84 = (v6494 >> 0x3c)
   t85 = (v6503 >> 0x20)
   t86 = (v6505 >> (zext<64>(extract<7:0>(v6496)) & 0x3f))
   t87 = (v6512 ^ v6490)
   t88 = (v6519 * v6479)
   t89 = (v6526 ^ v6385)
   t90 = (v6537 ^ v6530)
   t91 = (v6539 | v6472)
   t92 = concat(0x0, ((v6564 == 1) ? 0x1 : 0x0))
   t93 = (v6570 ^ v6568)
   t94 = (v6572 * v6568)
   t95 = (v6583 >> 0x3c)
   t96 = (v6592 >> 0x20)
   t97 = (v6594 >> (zext<64>(extract<7:0>(v6585)) & 0x3f))
   t98 = (v6601 ^ v6579)
   t99 = (v6615 * v6568)
  t100 = (v6622 ^ v6385)
  t101 = (v5659 + v6626)
  t102 = (v6644 - v5690)
  t103 = (v6652 - v5815)
  t104 = (v6684 + v6676)
  t105 = (v6704 + v5819)
  t106 = (v6738 + v6736)
  t107 = (v6786 >> 0x17)
  t108 = zext<?>(v6808)
  t109 = zext<?>(v6811)
  t110 = zext<?>(v6821)
  t111 = zext<?>(v6836)
  t112 = zext<?>(v6852)
  t113 = (v6853 << 0x17)
  t114 = zext<?>(v6870)
  t115 = zext<?>(v6873)
  t116 = (v6874 | v6863)
  t117 = (v6888 >> 0x2e)
  t118 = zext<?>(v6899)
  t119 = zext<?>(v6902)
  t120 = zext<?>(v6910)
  t121 = zext<?>(v6913)
  t122 = zext<?>(v6921)
  t123 = zext<?>(v6932)
  t124 = zext<?>(v6935)
  t125 = zext<?>(v6952)
  t126 = zext<?>(v6960)
  t127 = zext<?>(v6968)
  t128 = zext<?>(v6991)
  t129 = zext<?>(v7023)
  t130 = (v7024 << 0x2e)
  t131 = (v6881 & v7050)
  t132 = (v7052 | v7043)
  t133 = (v7059 * v7068)
  t134 = (v7074 * v7068)
  t135 = (v7066 - v6890)
  t136 = (v7092 + v6890)
  t137 = (v7070 - v7096)
  t138 = (v7076 - v7096)
  t139 = (v7078 - v7096)
  t140 = (v7162 | v7164)
  t141 = (v7184 * v7166)
  t142 = (v7150 - v7186)
  t143 = (v7126 - v7186)
  t144 = (v7152 + v7186)
  t145 = (v7285 ^ v7302)
  t146 = (v7324 | v7160)
  t147 = (v7345 - v2980)
  t148 = (v7347 * v7338)
  t149 = (v7370 - v7372)
  t150 = (v7374 * v7338)
  t151 = (v7090 | v7397)
  t152 = (v7435 - v6806)
  t153 = (v7439 * v7417)
  t154 = (v7447 + v6806)
  t155 = (v7437 - v7295)
  t156 = (v7470 + v7478)
  t157 = (v7552 + v7580)
  t158 = (v7580 - v7501)
  t159 = (v7590 - v7295)
  t160 = (v7598 + v7606)
  t161 = (v7608 * v7166)
  t162 = (v7480 - v7616)
  t163 = (v7620 - v7501)
  t164 = (v7501 + v7295)
  t165 = (v7636 + v7616)
  t166 = (v7652 + v7644)
  t167 = (v7702 - v7540)
  t168 = (v7721 - v7698)
  t169 = (v7729 + v7548)
  t170 = (v7761 * v7763)
  t171 = (v7763 + v7753)
  t172 = (v7765 + v7753)
  t173 = (v7743 + v7729)
  t174 = (v7769 - v7698)
  t175 = (v7777 - v7698)
  t176 = (v7813 - v7853)
  t177 = (v7785 - v7853)
  t178 = (v7829 - v7853)
  t179 = (v7845 + v7853)
  t180 = (v7857 * v5706)
  t181 = (v7865 - v7889)
  t182 = (v7873 - v7889)
  t183 = (v7881 + v7889)
  t184 = (v7977 - v7968)
  t185 = (v7987 + v7979)
  t186 = (v8010 - v7997)
  t187 = (v8026 + v8018)
  t188 = (v8028 * v8036)
  t189 = (v7989 - v7997)
  t190 = (v8042 - v8038)
  t191 = (v7997 + v7968)
  t192 = (v8062 + v8038)
  t193 = (v8078 + v8070)
  t194 = (v7582 * v7417)
  t195 = (v8096 + v7795)
  t196 = (v8036 * v8185)
  t197 = (v8177 + v8193)
  t198 = (v8169 - v8193)
  t199 = (v8185 - v8193)
  t200 = (v8253 + v2980)
  t201 = (v8319 * v7397)
  t202 = (v8327 + v8308)
  t203 = zext<?>(v8339)
  t204 = zext<?>(v8344)
  t205 = zext<?>(v8362)
  t206 = zext<?>(v8371)
  t207 = zext<?>(v8380)
  t208 = (v8372 << 0x17)
  t209 = (v8345 | v8388)
  t210 = (v7382 + v7372)
  t211 = zext<?>(v8545)
  t212 = (v8395 & v8554)
  t213 = (v8546 << 0x2e)
  t214 = (v8556 | v8563)
  t215 = (v8579 + v8577)
  t216 = (v8581 - v8570)
  t217 = (v8597 + v8589)
  t218 = (v8599 * v8607)
  t219 = (v8609 + v8570)
  t220 = (v8623 - v8613)
  t221 = (v8638 + v8630)
  t222 = (v8759 - v8613)
  t223 = (v8788 + v8780)
  t224 = (v8949 + v8947)
  t225 = (v9088 * v8607)
  t226 = (v9078 - v9096)
  t227 = (v9108 + v9100)
  t228 = (v9132 + v9130)
  t229 = (v9162 + v9096)
  t230 = (v9194 + v9186)
  t231 = (v9196 + v8412)
  t232 = (v9452 * v9450)
  t233 = (v9458 >> 0x20)
  t234 = (v9467 >> 0x3c)
  t235 = (v9460 >> (zext<64>(extract<7:0>(v9469)) & 0x3f))
  t236 = (v9476 ^ v9454)
  t237 = (v9483 * v9450)
  t238 = (v9490 ^ v9442)
  t239 = (v9501 * v9494)
  t240 = -(v9503)
  t241 = (v9519 * v9494)
  t242 = -(v9521)
  t243 = (v9448 * v9494)
  t244 = -(v9548)
  t245 = (v9564 * v9494)
  t246 = (v9570 ^ v9442)
  t247 = (v9572 ^ v9566)
  t248 = (v9444 * v9494)
  t249 = (v9590 - v9586)
  t250 = extract<63:56>(v2059)
  t251 = extract<55:48>(v2059)
  t252 = extract<47:40>(v2059)
  t253 = extract<39:32>(v2059)
  t254 = extract<31:24>(v2059)
  t255 = extract<23:16>(v2059)
  t256 = extract<15:8>(v2059)
  t257 = extract<63:56>(v2050)
  t258 = extract<55:48>(v2050)
  t259 = extract<47:40>(v2050)
  t260 = extract<39:32>(v2050)
  t261 = extract<31:24>(v2050)
  t262 = extract<23:16>(v2050)
  t263 = extract<15:8>(v2050)
  t264 = extract<63:56>(v2056)
  t265 = extract<55:48>(v2056)
  t266 = extract<47:40>(v2056)
  t267 = extract<39:32>(v2056)
  t268 = extract<31:24>(v2056)
  t269 = extract<23:16>(v2056)
  t270 = extract<15:8>(v2056)
  t271 = extract<63:56>(v2048)
  t272 = extract<55:48>(v2048)
  t273 = extract<47:40>(v2048)
  t274 = extract<39:32>(v2048)
  t275 = extract<31:24>(v2048)
  t276 = extract<23:16>(v2048)
  t277 = extract<15:8>(v2048)
  t278 = extract<63:56>(v2049)
  t279 = extract<55:48>(v2049)
  t280 = extract<47:40>(v2049)
  t281 = extract<39:32>(v2049)
  t282 = extract<31:24>(v2049)
  t283 = extract<23:16>(v2049)
  t284 = extract<15:8>(v2049)
  t285 = extract<63:56>(v2055)
  t286 = extract<55:48>(v2055)
  t287 = extract<47:40>(v2055)
  t288 = extract<39:32>(v2055)
  t289 = extract<31:24>(v2055)
  t290 = extract<23:16>(v2055)
  t291 = extract<15:8>(v2055)
  t292 = extract<63:56>(v2054)
  t293 = extract<55:48>(v2054)
  t294 = extract<47:40>(v2054)
  t295 = extract<39:32>(v2054)
  t296 = extract<31:24>(v2054)
  t297 = extract<23:16>(v2054)
  t298 = extract<15:8>(v2054)
  t299 = extract<63:56>(v2051)
  t300 = extract<55:48>(v2051)
  t301 = extract<47:40>(v2051)
  t302 = extract<39:32>(v2051)
  t303 = extract<31:24>(v2051)
  t304 = extract<23:16>(v2051)
  t305 = extract<15:8>(v2051)
  t306 = extract<63:56>(v2247)
  t307 = extract<55:48>(v2247)
  t308 = extract<47:40>(v2247)
  t309 = extract<39:32>(v2247)
  t310 = extract<31:24>(v2247)
  t311 = extract<23:16>(v2247)
  t312 = extract<15:8>(v2247)
  t313 = extract<63:56>(v2058)
  t314 = extract<55:48>(v2058)
  t315 = extract<47:40>(v2058)
  t316 = extract<39:32>(v2058)
  t317 = extract<31:24>(v2058)
  t318 = extract<23:16>(v2058)
  t319 = extract<15:8>(v2058)
  t320 = extract<63:56>(v2053)
  t321 = extract<55:48>(v2053)
  t322 = extract<47:40>(v2053)
  t323 = extract<39:32>(v2053)
  t324 = extract<31:24>(v2053)
  t325 = extract<23:16>(v2053)
  t326 = extract<15:8>(v2053)
  t327 = extract<63:56>(v2057)
  t328 = extract<55:48>(v2057)
  t329 = extract<47:40>(v2057)
  t330 = extract<39:32>(v2057)
  t331 = extract<31:24>(v2057)
  t332 = extract<23:16>(v2057)
  t333 = extract<15:8>(v2057)
  t334 = extract<63:56>(v2818)
  t335 = extract<55:48>(v2818)
  t336 = extract<47:40>(v2818)
  t337 = extract<39:32>(v2818)
  t338 = extract<31:24>(v2818)
  t339 = extract<23:16>(v2818)
  t340 = extract<15:8>(v2818)
  t341 = extract<63:56>(v2831)
  t342 = extract<55:48>(v2831)
  t343 = extract<47:40>(v2831)
  t344 = extract<39:32>(v2831)
  t345 = extract<31:24>(v2831)
  t346 = extract<23:16>(v2831)
  t347 = extract<15:8>(v2831)
  t348 = extract<63:56>(v2908)
  t349 = extract<55:48>(v2908)
  t350 = extract<47:40>(v2908)
  t351 = extract<39:32>(v2908)
  t352 = extract<31:24>(v2908)
  t353 = extract<23:16>(v2908)
  t354 = extract<15:8>(v2908)
  t355 = extract<63:56>(v2941)
  t356 = extract<55:48>(v2941)
  t357 = extract<47:40>(v2941)
  t358 = extract<39:32>(v2941)
  t359 = extract<31:24>(v2941)
  t360 = extract<23:16>(v2941)
  t361 = extract<15:8>(v2941)
  t362 = extract<63:56>(v2954)
  t363 = extract<55:48>(v2954)
  t364 = extract<47:40>(v2954)
  t365 = extract<39:32>(v2954)
  t366 = extract<31:24>(v2954)
  t367 = extract<23:16>(v2954)
  t368 = extract<15:8>(v2954)
  t369 = extract<63:56>(v2967)
  t370 = extract<55:48>(v2967)
  t371 = extract<47:40>(v2967)
  t372 = extract<39:32>(v2967)
  t373 = extract<31:24>(v2967)
  t374 = extract<23:16>(v2967)
  t375 = extract<15:8>(v2967)
  t376 = extract<63:56>(v2980)
  t377 = extract<55:48>(v2980)
  t378 = extract<47:40>(v2980)
  t379 = extract<39:32>(v2980)
  t380 = extract<31:24>(v2980)
  t381 = extract<23:16>(v2980)
  t382 = extract<15:8>(v2980)
  t383 = extract<63:56>(v2993)
  t384 = extract<55:48>(v2993)
  t385 = extract<47:40>(v2993)
  t386 = extract<39:32>(v2993)
  t387 = extract<31:24>(v2993)
  t388 = extract<23:16>(v2993)
  t389 = extract<15:8>(v2993)
  t390 = extract<63:56>(v3006)
  t391 = extract<55:48>(v3006)
  t392 = extract<47:40>(v3006)
  t393 = extract<39:32>(v3006)
  t394 = extract<31:24>(v3006)
  t395 = extract<23:16>(v3006)
  t396 = extract<15:8>(v3006)
  t397 = extract<63:56>(v3032)
  t398 = extract<55:48>(v3032)
  t399 = extract<47:40>(v3032)
  t400 = extract<39:32>(v3032)
  t401 = extract<31:24>(v3032)
  t402 = extract<23:16>(v3032)
  t403 = extract<15:8>(v3032)
  t404 = (extract<31:0>(v5703) & 0x1)
  t405 = extract<63:56>(v5706)
  t406 = extract<55:48>(v5706)
  t407 = extract<47:40>(v5706)
  t408 = extract<39:32>(v5706)
  t409 = extract<31:24>(v5705)
  t410 = extract<23:16>(v5705)
  t411 = extract<15:8>(v5705)
  t412 = extract<63:56>(v5777)
  t413 = extract<55:48>(v5777)
  t414 = extract<47:40>(v5777)
  t415 = extract<39:32>(v5777)
  t416 = extract<31:24>(v5777)
  t417 = extract<23:16>(v5777)
  t418 = extract<15:8>(v5777)
  t419 = extract<63:56>(v5819)
  t420 = extract<55:48>(v5819)
  t421 = extract<47:40>(v5819)
  t422 = extract<39:32>(v5819)
  t423 = extract<31:24>(v5819)
  t424 = extract<23:16>(v5819)
  t425 = extract<15:8>(v5819)
  t426 = extract<63:56>(v6626)
  t427 = extract<55:48>(v6626)
  t428 = extract<47:40>(v6626)
  t429 = extract<39:32>(v6626)
  t430 = extract<31:24>(v6626)
  t431 = extract<23:16>(v6626)
  t432 = extract<15:8>(v6626)
  t433 = extract<63:56>(v6765)
  t434 = extract<55:48>(v6765)
  t435 = extract<47:40>(v6765)
  t436 = extract<39:32>(v6765)
  t437 = extract<31:24>(v6765)
  t438 = extract<23:16>(v6765)
  t439 = extract<15:8>(v6765)
  t440 = extract<63:56>(v6788)
  t441 = extract<55:48>(v6788)
  t442 = extract<47:40>(v6788)
  t443 = extract<39:32>(v6788)
  t444 = extract<31:24>(v6788)
  t445 = extract<23:16>(v6788)
  t446 = extract<15:8>(v6788)
  t447 = extract<31:0>(v6806)
  t448 = (v6808 << 0xb)
  t449 = (v6811 & extract<31:0>(v6788))
  t450 = extract<31:24>(v6821)
  t451 = extract<23:16>(v6821)
  t452 = extract<15:8>(v6821)
  t453 = extract<7:0>(v6821)
  t454 = extract<31:0>((v6812 + v6788))
  t455 = extract<63:56>(v6812)
  t456 = extract<55:48>(v6812)
  t457 = extract<47:40>(v6812)
  t458 = extract<39:32>(v6812)
  t459 = extract<31:24>(v6811)
  t460 = extract<23:16>(v6811)
  t461 = extract<15:8>(v6811)
  t462 = (v6836 - v6821)
  t463 = extract<31:0>(v6784)
  t464 = (v6870 & 0x7fffff)
  t465 = (v6899 >> 0xc)
  t466 = extract<31:0>((v6903 + v6892))
  t467 = (v6902 & extract<31:0>(v6892))
  t468 = (v6910 - v6913)
  t469 = extract<31:0>(v6890)
  t470 = (v6932 & 0x7fffff)
  t471 = extract<31:24>(v6935)
  t472 = extract<23:16>(v6935)
  t473 = extract<15:8>(v6935)
  t474 = extract<7:0>(v6935)
  t475 = (v6811 & 0x7ff800)
  t476 = (v6836 & 0x7fffff)
  t477 = (v6852 & 0x7fffff)
  t478 = extract<31:24>(v6968)
  t479 = extract<23:16>(v6968)
  t480 = extract<15:8>(v6968)
  t481 = extract<7:0>(v6968)
  t482 = (v6960 - v6952)
  t483 = (v6921 + zext<?>(v6985))
  t484 = (v6960 - v6968)
  t485 = (v6991 - zext<?>(v7015))
  t486 = extract<63:56>(v7024)
  t487 = extract<55:48>(v7024)
  t488 = extract<47:40>(v7024)
  t489 = extract<39:32>(v7024)
  t490 = extract<31:24>(v7023)
  t491 = extract<23:16>(v7023)
  t492 = extract<15:8>(v7023)
  t493 = extract<63:56>(v7166)
  t494 = extract<55:48>(v7166)
  t495 = extract<47:40>(v7166)
  t496 = extract<39:32>(v7166)
  t497 = extract<31:24>(v7166)
  t498 = extract<23:16>(v7166)
  t499 = extract<15:8>(v7166)
  t500 = extract<63:56>(v7304)
  t501 = extract<55:48>(v7304)
  t502 = extract<47:40>(v7304)
  t503 = extract<39:32>(v7304)
  t504 = extract<31:24>(v7304)
  t505 = extract<23:16>(v7304)
  t506 = extract<15:8>(v7304)
  t507 = extract<63:56>(v7355)
  t508 = extract<55:48>(v7355)
  t509 = extract<47:40>(v7355)
  t510 = extract<39:32>(v7355)
  t511 = extract<31:24>(v7355)
  t512 = extract<23:16>(v7355)
  t513 = extract<15:8>(v7355)
  t514 = extract<63:56>(v7382)
  t515 = extract<55:48>(v7382)
  t516 = extract<47:40>(v7382)
  t517 = extract<39:32>(v7382)
  t518 = extract<31:24>(v7382)
  t519 = extract<23:16>(v7382)
  t520 = extract<15:8>(v7382)
  t521 = extract<63:56>(v7397)
  t522 = extract<55:48>(v7397)
  t523 = extract<47:40>(v7397)
  t524 = extract<39:32>(v7397)
  t525 = extract<31:24>(v7397)
  t526 = extract<23:16>(v7397)
  t527 = extract<15:8>(v7397)
  t528 = extract<63:56>(v7417)
  t529 = extract<55:48>(v7417)
  t530 = extract<47:40>(v7417)
  t531 = extract<39:32>(v7417)
  t532 = extract<31:24>(v7417)
  t533 = extract<23:16>(v7417)
  t534 = extract<15:8>(v7417)
  t535 = extract<63:56>(v7451)
  t536 = extract<55:48>(v7451)
  t537 = extract<47:40>(v7451)
  t538 = extract<39:32>(v7451)
  t539 = extract<31:24>(v7451)
  t540 = extract<23:16>(v7451)
  t541 = extract<15:8>(v7451)
  t542 = extract<63:56>(v7677)
  t543 = extract<55:48>(v7677)
  t544 = extract<47:40>(v7677)
  t545 = extract<39:32>(v7677)
  t546 = extract<31:24>(v7677)
  t547 = extract<23:16>(v7677)
  t548 = extract<15:8>(v7677)
  t549 = extract<63:56>((v7382 + v7372))
  t550 = extract<55:48>((v7382 + v7372))
  t551 = extract<47:40>((v7382 + v7372))
  t552 = extract<39:32>((v7382 + v7372))
  t553 = extract<31:24>((v7382 + v7372))
  t554 = extract<23:16>((v7382 + v7372))
  t555 = extract<15:8>((v7382 + v7372))
  t556 = extract<63:56>(v7945)
  t557 = extract<55:48>(v7945)
  t558 = extract<47:40>(v7945)
  t559 = extract<39:32>(v7945)
  t560 = extract<31:24>(v7945)
  t561 = extract<23:16>(v7945)
  t562 = extract<15:8>(v7945)
  t563 = extract<31:0>((0x2570 + v7975))
  t564 = (v8339 & 0x7fffff)
  t565 = (v8344 - v6935)
  t566 = ((v6811 + extract<31:0>(v6788)) + zext<?>(v8354))
  t567 = (v8362 - v6821)
  t568 = (0x7fffff & v8371)
  t569 = (v8380 - v6968)
  t570 = extract<63:56>(v8412)
  t571 = extract<55:48>(v8412)
  t572 = extract<47:40>(v8412)
  t573 = extract<39:32>(v8412)
  t574 = extract<31:24>(v8412)
  t575 = extract<23:16>(v8412)
  t576 = extract<15:8>(v8412)
  t577 = extract<63:56>(v7264)
  t578 = extract<55:48>(v7264)
  t579 = extract<47:40>(v7264)
  t580 = extract<39:32>(v7264)
  t581 = extract<31:24>(v7264)
  t582 = extract<23:16>(v7264)
  t583 = extract<15:8>(v7264)
  t584 = extract<63:56>(v8436)
  t585 = extract<55:48>(v8436)
  t586 = extract<47:40>(v8436)
  t587 = extract<39:32>(v8436)
  t588 = extract<31:24>(v8436)
  t589 = extract<23:16>(v8436)
  t590 = extract<15:8>(v8436)
  t591 = extract<63:56>(v8449)
  t592 = extract<55:48>(v8449)
  t593 = extract<47:40>(v8449)
  t594 = extract<39:32>(v8449)
  t595 = extract<31:24>(v8449)
  t596 = extract<23:16>(v8449)
  t597 = extract<15:8>(v8449)
  t598 = extract<63:56>(v8088)
  t599 = extract<55:48>(v8088)
  t600 = extract<47:40>(v8088)
  t601 = extract<39:32>(v8088)
  t602 = extract<31:24>(v8088)
  t603 = extract<23:16>(v8088)
  t604 = extract<15:8>(v8088)
  t605 = extract<63:56>(v8100)
  t606 = extract<55:48>(v8100)
  t607 = extract<47:40>(v8100)
  t608 = extract<39:32>(v8100)
  t609 = extract<31:24>(v8100)
  t610 = extract<23:16>(v8100)
  t611 = extract<15:8>(v8100)
  t612 = extract<63:56>(v8484)
  t613 = extract<55:48>(v8484)
  t614 = extract<47:40>(v8484)
  t615 = extract<39:32>(v8484)
  t616 = extract<31:24>(v8484)
  t617 = extract<23:16>(v8484)
  t618 = extract<15:8>(v8484)
  t619 = extract<63:56>(v8245)
  t620 = extract<55:48>(v8245)
  t621 = extract<47:40>(v8245)
  t622 = extract<39:32>(v8245)
  t623 = extract<31:24>(v8245)
  t624 = extract<23:16>(v8245)
  t625 = extract<15:8>(v8245)
  t626 = extract<63:56>(v8255)
  t627 = extract<55:48>(v8255)
  t628 = extract<47:40>(v8255)
  t629 = extract<39:32>(v8255)
  t630 = extract<31:24>(v8255)
  t631 = extract<23:16>(v8255)
  t632 = extract<15:8>(v8255)
  t633 = extract<63:56>(v8519)
  t634 = extract<55:48>(v8519)
  t635 = extract<47:40>(v8519)
  t636 = extract<39:32>(v8519)
  t637 = extract<31:24>(v8519)
  t638 = extract<23:16>(v8519)
  t639 = extract<15:8>(v8519)
  t640 = extract<63:56>(v8331)
  t641 = extract<55:48>(v8331)
  t642 = extract<47:40>(v8331)
  t643 = extract<39:32>(v8331)
  t644 = extract<31:24>(v8331)
  t645 = extract<23:16>(v8331)
  t646 = extract<15:8>(v8331)
  t647 = (v7023 + zext<?>(v8404))
  t648 = extract<63:56>(v8836)
  t649 = extract<55:48>(v8836)
  t650 = extract<47:40>(v8836)
  t651 = extract<39:32>(v8836)
  t652 = extract<31:24>(v8836)
  t653 = extract<23:16>(v8836)
  t654 = extract<15:8>(v8836)
  t655 = extract<63:56>(v9260)
  t656 = extract<55:48>(v9260)
  t657 = extract<47:40>(v9260)
  t658 = extract<39:32>(v9260)
  t659 = extract<31:24>(v9260)
  t660 = extract<23:16>(v9260)
  t661 = extract<15:8>(v9260)
  t662 = extract<63:56>(v9264)
  t663 = extract<55:48>(v9264)
  t664 = extract<47:40>(v9264)
  t665 = extract<39:32>(v9264)
  t666 = extract<31:24>(v9264)
  t667 = extract<23:16>(v9264)
  t668 = extract<15:8>(v9264)
  t669 = extract<63:56>(v9284)
  t670 = extract<55:48>(v9284)
  t671 = extract<47:40>(v9284)
  t672 = extract<39:32>(v9284)
  t673 = extract<31:24>(v9284)
  t674 = extract<23:16>(v9284)
  t675 = extract<15:8>(v9284)
  t676 = extract<63:56>(v9280)
  t677 = extract<55:48>(v9280)
  t678 = extract<47:40>(v9280)
  t679 = extract<39:32>(v9280)
  t680 = extract<31:24>(v9280)
  t681 = extract<23:16>(v9280)
  t682 = extract<15:8>(v9280)
  t683 = extract<63:56>(v9238)
  t684 = extract<55:48>(v9238)
  t685 = extract<47:40>(v9238)
  t686 = extract<39:32>(v9238)
  t687 = extract<31:24>(v9238)
  t688 = extract<23:16>(v9238)
  t689 = extract<15:8>(v9238)
  t690 = extract<63:56>(v9294)
  t691 = extract<55:48>(v9294)
  t692 = extract<47:40>(v9294)
  t693 = extract<39:32>(v9294)
  t694 = extract<31:24>(v9294)
  t695 = extract<23:16>(v9294)
  t696 = extract<15:8>(v9294)
  t697 = extract<63:56>(v9272)
  t698 = extract<55:48>(v9272)
  t699 = extract<47:40>(v9272)
  t700 = extract<39:32>(v9272)
  t701 = extract<31:24>(v9272)
  t702 = extract<23:16>(v9272)
  t703 = extract<15:8>(v9272)
  t704 = extract<63:56>(v9244)
  t705 = extract<55:48>(v9244)
  t706 = extract<47:40>(v9244)
  t707 = extract<39:32>(v9244)
  t708 = extract<31:24>(v9244)
  t709 = extract<23:16>(v9244)
  t710 = extract<15:8>(v9244)
  t711 = extract<63:56>(v9254)
  t712 = extract<55:48>(v9254)
  t713 = extract<47:40>(v9254)
  t714 = extract<39:32>(v9254)
  t715 = extract<31:24>(v9254)
  t716 = extract<23:16>(v9254)
  t717 = extract<15:8>(v9254)
  t718 = extract<7:0>(v9592)
  t719 = (0x2 * extract<7:0>(v9592))
  t720 = (0x3 * extract<7:0>(v9592))
  t721 = (0x4 * extract<7:0>(v9592))
  t722 = (0x5 * extract<7:0>(v9592))
  t723 = (0x6 * extract<7:0>(v9592))
  t724 = (0x7 * extract<7:0>(v9592))
  t725 = (0x8 * extract<7:0>(v9592))
  t726 = (0x9 * extract<7:0>(v9592))
  t727 = (0xa * extract<7:0>(v9592))
  t728 = (0xb * extract<7:0>(v9592))
  t729 = (0xc * extract<7:0>(v9592))
  t730 = (0xd * extract<7:0>(v9592))
  t731 = (0xe * extract<7:0>(v9592))
  t732 = (0xf * extract<7:0>(v9592))
  t733 = (0x10 * extract<7:0>(v9592))
  t734 = (0x11 * extract<7:0>(v9592))
  t735 = (0x12 * extract<7:0>(v9592))
  t736 = (0x13 * extract<7:0>(v9592))
  t737 = (0x14 * extract<7:0>(v9592))
  t738 = (0x15 * extract<7:0>(v9592))
  t739 = (0x16 * extract<7:0>(v9592))
  t740 = (0x17 * extract<7:0>(v9592))
  t741 = (0x18 * extract<7:0>(v9592))
  t742 = (0x19 * extract<7:0>(v9592))
  t743 = (0x1a * extract<7:0>(v9592))
  t744 = (0x1b * extract<7:0>(v9592))
  t745 = (0x1c * extract<7:0>(v9592))
  t746 = (0x1d * extract<7:0>(v9592))
  t747 = (0x1e * extract<7:0>(v9592))
  t748 = (0x1f * extract<7:0>(v9592))
  t749 = (0x20 * extract<7:0>(v9592))
  t750 = (0x21 * extract<7:0>(v9592))
  t751 = (0x22 * extract<7:0>(v9592))
  t752 = (0x23 * extract<7:0>(v9592))
  t753 = (0x24 * extract<7:0>(v9592))
  t754 = (0x25 * extract<7:0>(v9592))
  t755 = (0x26 * extract<7:0>(v9592))
  t756 = (0x27 * extract<7:0>(v9592))
  t757 = (0x28 * extract<7:0>(v9592))
  t758 = (0x29 * extract<7:0>(v9592))
  t759 = (0x2a * extract<7:0>(v9592))
  t760 = (0x2b * extract<7:0>(v9592))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x180050136: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1808643c1: mov rbp, rsp
    rbp = v2783;

    // 0x1808643cb: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x1808643d6: mov r10, qword ptr [r12 + 8]
    r10 = v2059;

    // 0x1808643df: mov rax, qword ptr [r12 + 0x38]
    rax = v2050;

    // 0x1808643eb: mov r14, qword ptr [r12 + 0x50]
    r14 = v2234;

    // 0x1808643f0: mov r9, qword ptr [r12 + 0xc0]
    r9 = v2398;

    // 0x1808643f8: mov rax, qword ptr [r12 + 0x1a0]
    rax = v2744;

    // 0x180864429: mov rdx, rcx
    rdx = v2880;

    // 0x18086443c: mov rdx, qword ptr [r12 + 0x78]
    rdx = v2048;

    // 0x180864448: imul rdi, rbx
    rdi = v2900;

    // 0x180864452: mov rdx, qword ptr [r12 + 0x80]
    rdx = v2049;

    // 0x180864461: mov r8, qword ptr [r12 + 0xa0]
    r8 = v2055;

    // 0x180864470: mov r11, qword ptr [r12 + 0xb8]
    r11 = v2054;

    // 0x18086447c: mov rdx, qword ptr [r12 + 0xc8]
    rdx = v2051;

    // 0x18086448b: mov r13, qword ptr [r12 + 0xf0]
    r13 = v2247;

    // 0x180864497: mov r15, qword ptr [r12 + 0x120]
    r15 = v2058;

    // 0x1808644a3: mov rdx, qword ptr [r12 + 0x170]
    rdx = v2411;

    // 0x1808644b2: mov rdx, qword ptr [r12 + 0x178]
    rdx = v2057;

    // 0x1808644ba: mov rdi, qword ptr [r12 + 0x198]
    rdi = v2729;

    // 0x1808644e1: mov rdi, rcx
    rdi = v2880;

    // 0x1808644f4: imul r8, rbx
    r8 = v3081;

    // 0x180864519: mov rdi, rcx
    rdi = v2880;

    // 0x18086452c: imul r8, rbx
    r8 = v3143;

    // 0x180864551: mov rdi, rcx
    rdi = v2880;

    // 0x180864564: imul r8, rbx
    r8 = v3205;

    // 0x180864589: mov rdi, rcx
    rdi = v2880;

    // 0x18086459c: imul r8, rbx
    r8 = v3267;

    // 0x1808645c1: mov rsi, rcx
    rsi = v2880;

    // 0x1808645d4: imul rdi, rbx
    rdi = v3329;

    // 0x1808645d8: mov r8, r9
    r8 = v2846;

    // 0x180864651: mov rdi, r11
    rdi = v3456;

    // 0x18086466e: imul r8, rbx
    r8 = v3489;

    // 0x180864685: mov r10, r11
    r10 = v3456;

    // 0x180864698: imul rdi, rbx
    rdi = v3538;

    // 0x1808646c4: imul r8, rbx
    r8 = v3588;

    // 0x1808646cb: imul r9, rbx
    r9 = v3402;

    // 0x1808646e3: mov rbx, r11
    rbx = v3640;

    // 0x1808646f8: mov r14, qword ptr [rbp - 0x20]
    r14 = v3034;

    // 0x1808646fc: mov r10, r14
    r10 = v3668;

    // 0x180864709: mov r9, r14
    r9 = v3668;

    // 0x18086470c: mov rcx, r14
    rcx = v3668;

    // 0x180864728: mov r15, rcx
    r15 = v3690;

    // 0x18086472b: mov r13, rcx
    r13 = v3690;

    // 0x180864735: mov rcx, r15
    rcx = v3735;

    // 0x18086473c: mov r10, r15
    r10 = v3735;

    // 0x18086475a: mov r14, r13
    r14 = v3726;

    // 0x180864764: mov rcx, r14
    rcx = v3793;

    // 0x180864772: mov r12, r14
    r12 = v3793;

    // 0x18086479d: mov r14, r13
    r14 = v3726;

    // 0x1808647a7: mov rcx, r14
    rcx = v3871;

    // 0x1808647ae: mov r12, r14
    r12 = v3871;

    // 0x1808647f7: mov r12, r13
    r12 = v3726;

    // 0x180864801: mov rcx, r12
    rcx = v3974;

    // 0x180864808: mov r13, r12
    r13 = v3974;

    // 0x180864841: mov rsi, qword ptr [rcx + rdi]
    rsi = v3420;

    // 0x180864862: add rcx, r9
    rcx = v3939;

    // 0x180864865: mov r12, rcx
    r12 = v4067;

    // 0x180864879: mov rdx, rsi
    rdx = v4046;

    // 0x18086488a: mov r10, rax
    r10 = v4110;

    // 0x18086488d: mov r15, rax
    r15 = v4110;

    // 0x1808648de: mov r13, qword ptr [rbp - 0x28]
    r13 = v2848;

    // 0x180864954: mov r11, r8
    r11 = v4386;

    // 0x18086495e: mov rcx, r11
    rcx = v4404;

    // 0x180864965: mov r9, r11
    r9 = v4404;

    // 0x180864980: mov r14, r8
    r14 = v4386;

    // 0x18086498a: mov rcx, r14
    rcx = v4455;

    // 0x180864991: mov r11, r14
    r11 = v4455;

    // 0x1808649af: mov r15, r8
    r15 = v4386;

    // 0x1808649b9: mov rcx, r15
    rcx = v4513;

    // 0x1808649c0: mov r10, r15
    r10 = v4513;

    // 0x1808649f2: mov rcx, r8
    rcx = v4578;

    // 0x1808649f9: mov r14, r8
    r14 = v4578;

    // 0x180864a47: mov r14, r9
    r14 = v4684;

    // 0x180864a5c: mov r10, rax
    r10 = v4720;

    // 0x180864ae5: mov r11, rsi
    r11 = v4046;

    // 0x180864aef: mov rcx, r11
    rcx = v4927;

    // 0x180864af6: mov r9, r11
    r9 = v4927;

    // 0x180864b1a: mov r11, rsi
    r11 = v4046;

    // 0x180864b24: mov rcx, r11
    rcx = v4994;

    // 0x180864b2b: mov rdx, r11
    rdx = v4994;

    // 0x180864b3f: mov r15, rsi
    r15 = v4046;

    // 0x180864b49: mov rcx, r15
    rcx = v5034;

    // 0x180864b50: mov r12, r15
    r12 = v5034;

    // 0x180864ba5: imul rdi, rax
    rdi = v5137;

    // 0x180864bad: mov r9, rax
    r9 = v5126;

    // 0x180864bc7: mov r10, rsi
    r10 = v4046;

    // 0x180864bd1: mov rcx, r10
    rcx = v5200;

    // 0x180864bd8: mov r11, r10
    r11 = v5200;

    // 0x180864bdf: shr r11, cl
    r11 = v5215;

    // 0x180864bfe: mov r10, rax
    r10 = v5264;

    // 0x180864c12: mov rcx, rsi
    rcx = v5277;

    // 0x180864c19: mov rax, rsi
    rax = v5277;

    // 0x180864c26: mov r14, r10
    r14 = v5306;

    // 0x180864c48: mov rbx, qword ptr [rbp - 0x50]
    rbx = v2818;

    // 0x180864c4c: mov r8, rbx
    r8 = v5357;

    // 0x180864c4f: xor r8, rdi
    r8 = t1;

    // 0x180864c52: imul r8, rdi
    r8 = t2;

    // 0x180864c56: mov rcx, r8
    rcx = v5368;

    // 0x180864c59: shr rcx, 0x3c
    rcx = t3;

    // 0x180864c5d: mov rsi, r8
    rsi = v5368;

    // 0x180864c60: shr rsi, 0x20
    rsi = t4;

    // 0x180864c64: shr rsi, cl
    rsi = t5;

    // 0x180864c71: mov r11, rbx
    r11 = v5357;

    // 0x180864c74: xor r11, r10
    r11 = t6;

    // 0x180864c77: imul r11, r10
    r11 = t7;

    // 0x180864c7b: mov rcx, r11
    rcx = v5408;

    // 0x180864c7e: shr rcx, 0x3c
    rcx = t8;

    // 0x180864c82: mov rdx, r11
    rdx = v5408;

    // 0x180864c85: shr rdx, 0x20
    rdx = t9;

    // 0x180864c89: shr rdx, cl
    rdx = t10;

    // 0x180864c8c: xor rsi, r8
    rsi = t11;

    // 0x180864c8f: imul rsi, rdi
    rsi = t12;

    // 0x180864c93: xor rdx, r11
    rdx = t13;

    // 0x180864c96: imul rdx, r10
    rdx = t14;

    // 0x180864c9a: xor rsi, rdx
    rsi = t15;

    // 0x180864ca7: xor rdi, rsi
    rdi = t16;

    // 0x180864cb4: mov r8, rbx
    r8 = v5357;

    // 0x180864cb7: xor r8, rsi
    r8 = t17;

    // 0x180864cba: imul r8, rsi
    r8 = t18;

    // 0x180864cbe: mov rcx, r8
    rcx = v5486;

    // 0x180864cc1: shr rcx, 0x3c
    rcx = t19;

    // 0x180864cc5: mov r10, r8
    r10 = v5486;

    // 0x180864cc8: shr r10, 0x20
    r10 = t20;

    // 0x180864ccc: shr r10, cl
    r10 = t21;

    // 0x180864ccf: xor r10, r8
    r10 = t22;

    // 0x180864cd2: imul r10, rsi
    r10 = t23;

    // 0x180864cd6: xor r10, rdx
    r10 = t24;

    // 0x180864ce3: xor rsi, r10
    rsi = t25;

    // 0x180864cf0: mov r10, rbx
    r10 = v5357;

    // 0x180864cf3: xor r10, r8
    r10 = t26;

    // 0x180864cf6: imul r10, r8
    r10 = t27;

    // 0x180864cfa: mov rcx, r10
    rcx = v5553;

    // 0x180864cfd: shr rcx, 0x3c
    rcx = t28;

    // 0x180864d01: mov r11, r10
    r11 = v5553;

    // 0x180864d04: shr r11, 0x20
    r11 = t29;

    // 0x180864d08: shr r11, cl
    r11 = t30;

    // 0x180864d0b: or rsi, rdi
    rsi = t31;

    // 0x180864d0e: xor r11, r10
    r11 = t32;

    // 0x180864d11: imul r11, r8
    r11 = t33;

    // 0x180864d15: xor r11, rdx
    r11 = t34;

    // 0x180864d22: xor rcx, r11
    rcx = t35;

    // 0x180864d2f: mov rdi, r9
    rdi = v5160;

    // 0x180864d32: imul rdi, r8
    rdi = v5616;

    // 0x180864d4a: mov r9, qword ptr [rbp - 0x10]
    r9 = v2876;

    // 0x180864d51: mov r12, r13
    r12 = v4228;

    // 0x180864d57: sub rdi, r10
    rdi = v5620;

    // 0x180864d6f: imul r13, rax
    r13 = v5669;

    // 0x180864d73: or rcx, rsi
    rcx = t36;

    // 0x180864d7b: sete al
    rax = t37;

    // 0x180864d7e: and eax, r9d
    rax = t38;

    // 0x180864d81: mov r11, rax
    r11 = v5706;

    // 0x180864d92: mov rsi, rbx
    rsi = v5357;

    // 0x180864d95: xor rsi, rax
    rsi = t39;

    // 0x180864d98: imul rsi, rax
    rsi = t40;

    // 0x180864d9c: mov rcx, rsi
    rcx = v5737;

    // 0x180864d9f: shr rcx, 0x3c
    rcx = t41;

    // 0x180864da3: mov r8, rsi
    r8 = v5737;

    // 0x180864da6: shr r8, 0x20
    r8 = t42;

    // 0x180864daa: shr r8, cl
    r8 = t43;

    // 0x180864dad: xor r8, rsi
    r8 = t44;

    // 0x180864db0: imul r8, rax
    r8 = t45;

    // 0x180864db4: xor r8, rdx
    r8 = t46;

    // 0x180864dbe: lea rax, [rdi + r8]
    rax = t47;

    // 0x180864dc2: sub rax, r13
    rax = t48;

    // 0x180864dcf: add r9, rax
    r9 = t49;

    // 0x180864dd2: imul r9, r11
    r9 = t50;

    // 0x180864dd6: lea rcx, [r9 + r13]
    rcx = t51;

    // 0x180864dde: mov rax, rdi
    rax = v5659;

    // 0x180864de1: sub rax, rcx
    rax = t52;

    // 0x180864dee: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v3019;

    // 0x180864df5: mov r14, rsi
    r14 = v5844;

    // 0x180864df8: xor r14, r11
    r14 = v5842;

    // 0x180864dff: mov rcx, r14
    rcx = v5855;

    // 0x180864e06: mov rdx, r14
    rdx = v5855;

    // 0x180864e0d: shr rdx, cl
    rdx = v5870;

    // 0x180864e1a: add r8, rax
    r8 = t53;

    // 0x180864e2e: mov r14, rsi
    r14 = v5844;

    // 0x180864e31: xor r14, r11
    r14 = v5905;

    // 0x180864e38: mov rcx, r14
    rcx = v5916;

    // 0x180864e3f: mov rax, r14
    rax = v5916;

    // 0x180864e6a: mov r14, rsi
    r14 = v5844;

    // 0x180864e6d: xor r14, rdx
    r14 = v5972;

    // 0x180864e74: mov rcx, r14
    rcx = v5983;

    // 0x180864e7b: mov r15, r14
    r15 = v5983;

    // 0x180864e9f: mov r12, qword ptr [rbp - 8]
    r12 = v3640;

    // 0x180864eb4: or rcx, r11
    rcx = v5965;

    // 0x180864ec4: mov r14, rsi
    r14 = v5844;

    // 0x180864ec7: xor r14, r11
    r14 = v6076;

    // 0x180864ece: mov rcx, r14
    rcx = v6087;

    // 0x180864ed5: mov r15, r14
    r15 = v6087;

    // 0x180864f00: mov r15, r11
    r15 = v6158;

    // 0x180864f0d: mov r14, rsi
    r14 = v5844;

    // 0x180864f10: xor r14, r11
    r14 = v6162;

    // 0x180864f17: mov rcx, r14
    rcx = v6173;

    // 0x180864f1e: mov rsi, r14
    rsi = v6173;

    // 0x180864f4d: sub rax, r9
    rax = t54;

    // 0x180864f50: sub rax, r8
    rax = v6261;

    // 0x180864f5d: mov r15, rbx
    r15 = v5357;

    // 0x180864f60: xor r15, r14
    r15 = t55;

    // 0x180864f63: imul r15, r14
    r15 = t56;

    // 0x180864f67: mov rcx, r15
    rcx = v6288;

    // 0x180864f6a: shr rcx, 0x3c
    rcx = t57;

    // 0x180864f6e: mov r11, r15
    r11 = v6288;

    // 0x180864f71: shr r11, 0x20
    r11 = t58;

    // 0x180864f75: shr r11, cl
    r11 = t59;

    // 0x180864f82: add rdx, rax
    rdx = t60;

    // 0x180864f85: xor r11, r15
    r11 = t61;

    // 0x180864f88: imul r11, r14
    r11 = t62;

    // 0x180864f96: mov r15, rbx
    r15 = v5357;

    // 0x180864f99: xor r15, r14
    r15 = t63;

    // 0x180864f9c: imul r15, r14
    r15 = t64;

    // 0x180864fa0: mov rcx, r15
    rcx = v6349;

    // 0x180864fa3: shr rcx, 0x3c
    rcx = t65;

    // 0x180864fa7: mov rax, r15
    rax = v6349;

    // 0x180864faa: shr rax, 0x20
    rax = t66;

    // 0x180864fae: shr rax, cl
    rax = t67;

    // 0x180864fb1: xor rax, r15
    rax = t68;

    // 0x180864fb4: imul rax, r14
    rax = t69;

    // 0x180864fb8: xor r11, rax
    r11 = t70;

    // 0x180864fc5: mov r15, rbx
    r15 = v5357;

    // 0x180864fc8: xor r15, r14
    r15 = t71;

    // 0x180864fcb: imul r15, r14
    r15 = t72;

    // 0x180864fcf: mov rcx, r15
    rcx = v6407;

    // 0x180864fd2: shr rcx, 0x3c
    rcx = t73;

    // 0x180864fd6: mov r12, r15
    r12 = v6407;

    // 0x180864fd9: shr r12, 0x20
    r12 = t74;

    // 0x180864fdd: shr r12, cl
    r12 = t75;

    // 0x180864fea: xor rcx, r11
    rcx = t76;

    // 0x180864fed: xor r12, r15
    r12 = t77;

    // 0x180864ff0: imul r12, r14
    r12 = t78;

    // 0x180864ff4: xor r12, rax
    r12 = t79;

    // 0x180865001: xor r11, r12
    r11 = t80;

    // 0x180865004: or r11, rcx
    r11 = t81;

    // 0x180865011: mov r15, rbx
    r15 = v5357;

    // 0x180865014: xor r15, r14
    r15 = t82;

    // 0x180865017: imul r15, r14
    r15 = t83;

    // 0x18086501b: mov rcx, r15
    rcx = v6490;

    // 0x18086501e: shr rcx, 0x3c
    rcx = t84;

    // 0x180865022: mov r12, r15
    r12 = v6490;

    // 0x180865025: shr r12, 0x20
    r12 = t85;

    // 0x180865029: shr r12, cl
    r12 = t86;

    // 0x18086502c: xor r12, r15
    r12 = t87;

    // 0x18086502f: imul r12, r14
    r12 = t88;

    // 0x180865033: xor r12, rax
    r12 = t89;

    // 0x180865040: xor rcx, r12
    rcx = t90;

    // 0x180865043: mov r15, qword ptr [rbp - 0xa8]
    r15 = v6204;

    // 0x180865050: or rcx, r11
    rcx = t91;

    // 0x180865053: sete sil
    rsi = t92;

    // 0x180865061: mov r14, rbx
    r14 = v5357;

    // 0x180865064: xor r14, r11
    r14 = t93;

    // 0x180865067: imul r14, r11
    r14 = t94;

    // 0x18086506b: mov rcx, r14
    rcx = v6579;

    // 0x18086506e: shr rcx, 0x3c
    rcx = t95;

    // 0x180865072: mov r12, r14
    r12 = v6579;

    // 0x180865075: shr r12, 0x20
    r12 = t96;

    // 0x180865079: shr r12, cl
    r12 = t97;

    // 0x18086507f: xor r12, r14
    r12 = t98;

    // 0x180865082: imul r12, r11
    r12 = t99;

    // 0x180865086: xor r12, rax
    r12 = t100;

    // 0x180865090: add rdi, r12
    rdi = t101;

    // 0x180865093: sub rdi, r13
    rdi = t102;

    // 0x180865096: sub rdi, r9
    rdi = t103;

    // 0x180865099: sub rdi, r8
    rdi = v6660;

    // 0x18086509c: sub rdi, rdx
    rdi = v6668;

    // 0x1808650a9: add rax, rdi
    rax = t104;

    // 0x1808650ac: mov rcx, qword ptr [rbp - 0x48]
    rcx = v5145;

    // 0x1808650b7: add rcx, r10
    rcx = v6696;

    // 0x1808650ba: add rcx, qword ptr [rbp - 0x40]
    rcx = t105;

    // 0x1808650be: add rcx, r8
    rcx = v6712;

    // 0x1808650c1: add rcx, rdx
    rcx = v6720;

    // 0x1808650c4: mov rdx, rcx
    rdx = v6728;

    // 0x1808650d1: add rcx, rdx
    rcx = t106;

    // 0x1808650d8: mov r14, rsi
    r14 = v6608;

    // 0x1808650e2: add rcx, rax
    rcx = v6740;

    // 0x1808650e9: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v2941;

    // 0x1808650f0: mov rax, rdx
    rax = v6784;

    // 0x1808650f3: shr rax, 0x17
    rax = t107;

    // 0x1808650fb: mov rsi, qword ptr [rbp - 0x130]
    rsi = v2831;

    // 0x180865102: mov edi, esi
    rdi = t108;

    // 0x180865104: shl edi, 0xb
    rdi = t109;

    // 0x180865107: mov r8d, edi
    r8 = t109;

    // 0x18086510a: and r8d, eax
    r8 = t110;

    // 0x180865114: lea ecx, [rdi + rax]
    rcx = t111;

    // 0x18086511e: mov eax, ecx
    rax = t111;

    // 0x180865120: sub ecx, r8d
    rcx = t112;

    // 0x180865123: mov r9d, ecx
    r9 = t112;

    // 0x180865126: shl rcx, 0x17
    rcx = t113;

    // 0x18086512a: mov r13d, edx
    r13 = t114;

    // 0x18086512d: and r13d, 0x7fffff
    r13 = t115;

    // 0x180865134: or r13, rcx
    r13 = t116;

    // 0x180865137: mov rcx, rdx
    rcx = v6784;

    // 0x18086513a: mov r10, rdx
    r10 = v6784;

    // 0x18086513d: shr rcx, 0x2e
    rcx = t117;

    // 0x180865141: mov edx, esi
    rdx = t118;

    // 0x180865143: shr edx, 0xc
    rdx = t119;

    // 0x180865146: lea r8d, [rdx + rcx]
    r8 = t120;

    // 0x18086514a: and edx, ecx
    rdx = t121;

    // 0x18086514c: sub r8d, edx
    r8 = t122;

    // 0x180865154: mov ecx, r10d
    rcx = t123;

    // 0x180865157: and ecx, edx
    rcx = t124;

    // 0x18086515f: mov ecx, edi
    rcx = t109;

    // 0x180865161: and ecx, 0x7ff800
    rcx = t125;

    // 0x180865167: and eax, edx
    rax = t126;

    // 0x180865169: and r9d, edx
    r9 = t127;

    // 0x180865175: adc r8d, 0
    r8 = t128;

    // 0x180865180: mov rdx, qword ptr [rbp - 0x18]
    rdx = v4213;

    // 0x18086518d: mov rax, r8
    rax = v6992;

    // 0x180865190: sbb eax, 0
    rax = t129;

    // 0x180865197: shl rax, 0x2e
    rax = t130;

    // 0x1808651a5: and r13, rcx
    r13 = t131;

    // 0x1808651a8: or r13, rax
    r13 = t132;

    // 0x1808651ab: mov rcx, r13
    rcx = v7059;

    // 0x1808651b8: imul r13, rdx
    r13 = t133;

    // 0x1808651bc: mov rdi, rbx
    rdi = v5357;

    // 0x1808651bf: mov rax, rbx
    rax = v5357;

    // 0x1808651c2: imul rdi, rdx
    rdi = t134;

    // 0x1808651c6: sub rcx, r10
    rcx = t135;

    // 0x1808651c9: mov r9, qword ptr [rbp - 0x60]
    r9 = v5126;

    // 0x1808651cd: imul rcx, r9
    rcx = v7082;

    // 0x1808651d1: add rcx, r10
    rcx = t136;

    // 0x1808651d4: sub r13, rcx
    r13 = t137;

    // 0x1808651d7: mov r10, qword ptr [rbp - 0x30]
    r10 = v5306;

    // 0x1808651df: sub rax, rcx
    rax = t138;

    // 0x1808651e2: sub rax, r13
    rax = v7118;

    // 0x1808651e5: sub rdi, rcx
    rdi = t139;

    // 0x1808651e8: sub rdi, r13
    rdi = v7134;

    // 0x1808651eb: mov rdx, rdi
    rdx = v7142;

    // 0x1808651ee: add r13, rcx
    r13 = v7096;

    // 0x1808651f1: mov r8, qword ptr [rbp - 0x10]
    r8 = v5706;

    // 0x1808651f5: mov r11, r8
    r11 = v7160;

    // 0x1808651f8: mov rdi, qword ptr [rbp - 0x68]
    rdi = v5677;

    // 0x1808651fc: or r11, rdi
    r11 = t140;

    // 0x180865203: mov rcx, rax
    rcx = v7126;

    // 0x180865206: imul rcx, r11
    rcx = t141;

    // 0x18086520a: sub rdx, rcx
    rdx = t142;

    // 0x18086520d: sub rax, rcx
    rax = t143;

    // 0x180865210: add r13, rcx
    r13 = t144;

    // 0x180865213: mov rcx, rdx
    rcx = v7190;

    // 0x180865216: mov r11, qword ptr [rbp - 0xa0]
    r11 = v6050;

    // 0x180865221: sub rax, rcx
    rax = v7198;

    // 0x180865224: add r13, rcx
    r13 = v7206;

    // 0x180865227: mov rcx, r15
    rcx = v6546;

    // 0x18086522a: or rcx, r14
    rcx = v6752;

    // 0x180865231: mov r14, rcx
    r14 = v7240;

    // 0x180865238: add r13, rax
    r13 = v7230;

    // 0x180865245: mov rbx, qword ptr [rbp - 0x28]
    rbx = v2848;

    // 0x180865266: mov rcx, qword ptr [rbp - 0x38]
    rcx = v3006;

    // 0x18086526a: xor rdx, rcx
    rdx = t145;

    // 0x180865271: mov rdx, rdi
    rdx = v7164;

    // 0x180865274: or rdx, r11
    rdx = v7322;

    // 0x180865277: or rdx, r8
    rdx = t146;

    // 0x18086527a: or rdx, r14
    rdx = v7331;

    // 0x18086527d: mov rax, qword ptr [rbp - 0x78]
    rax = v2993;

    // 0x180865281: sub rax, qword ptr [rbp - 0xc8]
    rax = t147;

    // 0x180865288: imul rax, rdx
    rax = t148;

    // 0x180865290: mov rax, rcx
    rax = v7302;

    // 0x180865293: mov rdi, qword ptr [rbp - 0x140]
    rdi = v2908;

    // 0x18086529a: sub rax, rdi
    rax = t149;

    // 0x18086529d: imul rax, rdx
    rax = t150;

    // 0x1808652a5: or rdx, r10
    rdx = v7338;

    // 0x1808652af: mov rcx, r9
    rcx = v7090;

    // 0x1808652b2: or r9, rdx
    r9 = t151;

    // 0x1808652bc: mov rax, qword ptr [rbp - 0x80]
    rax = v2967;

    // 0x1808652c0: mov rdx, rsi
    rdx = v6806;

    // 0x1808652c3: sub rax, rsi
    rax = t152;

    // 0x1808652c6: imul rax, r9
    rax = t153;

    // 0x1808652ca: add rax, rsi
    rax = t154;

    // 0x1808652d1: sub rdx, r15
    rdx = t155;

    // 0x1808652de: add rdx, rax
    rdx = t156;

    // 0x1808652e1: mov r9, rcx
    r9 = v7415;

    // 0x1808652e4: mov rsi, rcx
    rsi = v7415;

    // 0x1808652e7: or r9, r10
    r9 = v7488;

    // 0x1808652ea: mov r10, r9
    r10 = v7492;

    // 0x1808652ed: imul r10, rdx
    r10 = v7480;

    // 0x1808652f9: mov rax, qword ptr [rbp - 0x70]
    rax = v4110;

    // 0x18086531e: mov r11, rbx
    r11 = v7548;

    // 0x180865327: mov rcx, rax
    rcx = v7560;

    // 0x18086532a: mov r14, qword ptr [rbp - 0x20]
    r14 = v3034;

    // 0x180865331: mov rax, qword ptr [rbp - 0x148]
    rax = v2954;

    // 0x180865338: add r11, rax
    r11 = t157;

    // 0x18086533b: sub rax, r10
    rax = t158;

    // 0x18086533e: sub rax, r15
    rax = t159;

    // 0x18086534b: add rax, r12
    rax = t160;

    // 0x18086534e: imul rax, qword ptr [rbp - 0x18]
    rax = t161;

    // 0x180865353: sub rdx, rax
    rdx = t162;

    // 0x180865356: sub rdx, r10
    rdx = t163;

    // 0x180865359: add r10, r15
    r10 = t164;

    // 0x18086535c: add r10, rax
    r10 = t165;

    // 0x180865369: add rax, r10
    rax = t166;

    // 0x18086536c: mov r10, qword ptr [rbp - 8]
    r10 = v7240;

    // 0x180865370: mov r12, qword ptr [rbp - 0xa0]
    r12 = v6050;

    // 0x180865377: or r10, r12
    r10 = v7664;

    // 0x18086537e: add rax, rdx
    rax = v7654;

    // 0x180865385: mov r15, rcx
    r15 = v7568;

    // 0x180865388: imul r15, rsi
    r15 = v7696;

    // 0x18086538c: mov rdx, rdi
    rdx = v7372;

    // 0x180865393: sub rdx, r8
    rdx = t167;

    // 0x180865396: sub rdx, r15
    rdx = t168;

    // 0x180865399: lea rdi, [rdx + rbx]
    rdi = t169;

    // 0x1808653a2: sub rbx, rdi
    rbx = v7548;

    // 0x1808653a5: mov rsi, rbx
    rsi = v7743;

    // 0x1808653b5: mov rcx, qword ptr [rbp - 0x50]
    rcx = v7304;

    // 0x1808653b9: imul rax, rcx
    rax = t170;

    // 0x1808653bd: add rcx, rsi
    rcx = t171;

    // 0x1808653c0: add rax, rsi
    rax = t172;

    // 0x1808653c3: add rbx, rdx
    rbx = t173;

    // 0x1808653d3: mov r8, r15
    r8 = v7698;

    // 0x1808653d6: sub rcx, r15
    rcx = t174;

    // 0x1808653d9: sub rax, r15
    rax = t175;

    // 0x1808653df: sub r14, rdi
    r14 = v7821;

    // 0x1808653e5: add r8, rdi
    r8 = v7837;

    // 0x1808653e8: imul rcx, qword ptr [rbp - 0x68]
    rcx = v7805;

    // 0x1808653ed: sub rax, rcx
    rax = t176;

    // 0x1808653f0: sub rbx, rcx
    rbx = t177;

    // 0x1808653f3: sub r14, rcx
    r14 = t178;

    // 0x1808653f6: add r8, rcx
    r8 = t179;

    // 0x1808653f9: imul rax, qword ptr [rbp - 0x10]
    rax = t180;

    // 0x1808653fe: sub rbx, rax
    rbx = t181;

    // 0x180865401: sub r14, rax
    r14 = t182;

    // 0x180865404: add r8, rax
    r8 = t183;

    // 0x180865407: mov r15, r12
    r15 = v7664;

    // 0x18086540e: sub r14, rbx
    r14 = v7901;

    // 0x180865411: add r8, rbx
    r8 = v7909;

    // 0x180865414: mov rbx, qword ptr [rbp - 8]
    rbx = v7240;

    // 0x18086541c: add r8, r14
    r8 = v7931;

    // 0x18086542d: mov r12, qword ptr [rbp - 0x28]
    r12 = v2848;

    // 0x180865434: mov r14, qword ptr [rbp - 0xb8]
    r14 = v2941;

    // 0x18086543b: mov rcx, r14
    rcx = v7975;

    // 0x18086543e: sub rcx, rax
    rcx = t184;

    // 0x18086544b: add rsi, rcx
    rsi = t185;

    // 0x18086544e: imul r9, rsi
    r9 = v7989;

    // 0x180865462: sub rcx, r9
    rcx = t186;

    // 0x18086546f: add rdi, rcx
    rdi = t187;

    // 0x180865472: mov r8, qword ptr [rbp - 0x18]
    r8 = v7166;

    // 0x180865476: imul rdi, r8
    rdi = t188;

    // 0x18086547a: sub rsi, r9
    rsi = t189;

    // 0x18086547d: sub rsi, rdi
    rsi = t190;

    // 0x180865484: add r9, rax
    r9 = t191;

    // 0x180865487: add r9, rdi
    r9 = t192;

    // 0x180865494: add rax, r9
    rax = t193;

    // 0x180865497: add rax, rsi
    rax = v8080;

    // 0x18086549a: imul r11, qword ptr [rbp - 0xd8]
    r11 = t194;

    // 0x1808654a2: add r11, rdx
    r11 = t195;

    // 0x1808654bf: imul r9, qword ptr [rbp - 0x60]
    r9 = v8119;

    // 0x1808654ce: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v2846;

    // 0x1808654ee: add r9, rdx
    r9 = v8127;

    // 0x1808654f1: sub rcx, rdx
    rcx = v8139;

    // 0x1808654fa: imul r8, r9
    r8 = t196;

    // 0x1808654fe: add rsi, r8
    rsi = t197;

    // 0x180865501: sub rcx, r8
    rcx = t198;

    // 0x180865504: sub r9, r8
    r9 = t199;

    // 0x18086550b: add rsi, rcx
    rsi = v8197;

    // 0x18086550e: sub r9, rcx
    r9 = v8213;

    // 0x180865515: add r9, rsi
    r9 = v8225;

    // 0x180865518: mov r8, qword ptr [rbp - 0x78]
    r8 = v7355;

    // 0x18086551c: add r8, qword ptr [rbp - 0xc8]
    r8 = t200;

    // 0x180865523: mov rsi, qword ptr [rbp - 0x128]
    rsi = v4740;

    // 0x180865531: mov rcx, qword ptr [rbp - 0x120]
    rcx = v4720;

    // 0x180865544: mov rcx, qword ptr [rbp - 0x118]
    rcx = v4684;

    // 0x180865550: mov rdi, qword ptr [rbp - 0xb0]
    rdi = v3019;

    // 0x180865557: mov rdx, rdi
    rdx = v8315;

    // 0x18086555d: imul rdx, qword ptr [rbp - 0xe0]
    rdx = t201;

    // 0x180865565: add rdx, rsi
    rdx = t202;

    // 0x180865568: lea ecx, [r14 + 0x2570]
    rcx = t203;

    // 0x180865574: and ecx, ebx
    rcx = t204;

    // 0x18086557c: mov rsi, qword ptr [rbp - 0xe8]
    rsi = v6812;

    // 0x180865583: adc esi, dword ptr [rbp - 0x40]
    rsi = t205;

    // 0x180865586: sub esi, dword ptr [rbp - 0x94]
    rsi = t206;

    // 0x18086558c: and ebx, esi
    rbx = t207;

    // 0x18086558e: shl rsi, 0x17
    rsi = t208;

    // 0x180865592: or rcx, rsi
    rcx = t209;

    // 0x18086559b: mov r12, qword ptr [rbp - 0x138]
    r12 = v2673;

    // 0x1808655a2: mov rbx, qword ptr [rbp - 0x48]
    rbx = v6765;

    // 0x1808655af: mov rsi, qword ptr [rbp - 0x20]
    rsi = v7677;

    // 0x1808655b8: mov rsi, qword ptr [rbp - 0x70]
    rsi = v7945;

    // 0x1808655d1: mov rax, qword ptr [rbp - 0x80]
    rax = v7451;

    // 0x1808655ed: mov rax, qword ptr [rbp - 0x38]
    rax = t210;

    // 0x180865601: mov rax, qword ptr [rbp - 0x58]
    rax = v7024;

    // 0x180865605: adc eax, 0
    rax = t211;

    // 0x180865612: and rcx, rdx
    rcx = t212;

    // 0x180865615: shl rax, 0x2e
    rax = t213;

    // 0x180865619: or rcx, rax
    rcx = t214;

    // 0x18086561c: mov r10, qword ptr [rbp - 0xd0]
    r10 = v2805;

    // 0x180865623: mov rax, qword ptr [rbp - 0x108]
    rax = v5777;

    // 0x18086562a: add rax, r10
    rax = t215;

    // 0x18086562d: sub rax, rcx
    rax = t216;

    // 0x18086563a: add rdx, rax
    rdx = t217;

    // 0x18086563d: mov r14, qword ptr [rbp - 0x10]
    r14 = v5706;

    // 0x180865641: imul rdx, r14
    rdx = t218;

    // 0x180865645: add rdx, rcx
    rdx = t219;

    // 0x180865656: sub rcx, rdx
    rcx = t220;

    // 0x180865663: add rax, rcx
    rax = t221;

    // 0x180865670: mov r11, rdi
    r11 = v8315;

    // 0x180865673: mov r8, rdi
    r8 = v8315;

    // 0x180865676: xor r8, rsi
    r8 = v8648;

    // 0x18086567d: mov rcx, r8
    rcx = v8661;

    // 0x180865684: mov rdi, r8
    rdi = v8661;

    // 0x18086569b: xor r11, r8
    r11 = v8697;

    // 0x1808656a2: mov rcx, r11
    rcx = v8706;

    // 0x1808656a9: mov r9, r11
    r9 = v8706;

    // 0x1808656ce: mov rsi, rax
    rsi = v8640;

    // 0x1808656d5: sub rcx, rdx
    rcx = t222;

    // 0x1808656d8: sub rcx, rsi
    rcx = v8772;

    // 0x1808656e5: add rdi, rcx
    rdi = t223;

    // 0x1808656e8: lea rcx, [rdx + rsi]
    rcx = v8613;

    // 0x1808656ec: sub rax, rsi
    rax = v8640;

    // 0x1808656ef: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v6204;

    // 0x1808656fa: add rcx, rdi
    rcx = v8798;

    // 0x1808656fd: sub rax, rdi
    rax = v8800;

    // 0x180865700: mov rdi, qword ptr [rbp - 0xf0]
    rdi = v6608;

    // 0x18086570b: add rax, rcx
    rax = v8814;

    // 0x180865716: mov r8, qword ptr [rbp - 0x150]
    r8 = v2844;

    // 0x18086571d: mov rcx, qword ptr [rbp - 0x110]
    rcx = v5337;

    // 0x180865734: mov r11, qword ptr [rbp - 0x30]
    r11 = v5306;

    // 0x180865741: sub rcx, rax
    rcx = v8883;

    // 0x180865748: add rcx, rax
    rcx = v8879;

    // 0x18086574b: mov rsi, qword ptr [rbp - 0x100]
    rsi = v6233;

    // 0x180865752: sub rsi, rcx
    rsi = v8905;

    // 0x180865766: mov rdx, qword ptr [rbp - 0xf8]
    rdx = v6626;

    // 0x18086576d: sub rdx, rcx
    rdx = v8929;

    // 0x180865770: sub rdx, rax
    rdx = v8931;

    // 0x180865773: mov rsi, rdx
    rsi = v8939;

    // 0x180865780: add rdx, rsi
    rdx = t224;

    // 0x180865787: mov rsi, r10
    rsi = v8577;

    // 0x18086578d: add rsi, rcx
    rsi = v8965;

    // 0x180865790: add rsi, rax
    rsi = v8973;

    // 0x1808657a0: add rax, rdx
    rax = v8991;

    // 0x1808657bd: mov rdi, qword ptr [rbp - 0x60]
    rdi = v5126;

    // 0x1808657c1: imul r10, rdi
    r10 = v9022;

    // 0x1808657cf: imul rdi, rax
    rdi = v9036;

    // 0x1808657e4: sub rdi, rax
    rdi = v9038;

    // 0x1808657f4: imul rcx, qword ptr [rbp - 0x68]
    rcx = v9066;

    // 0x180865809: imul rdx, r14
    rdx = t225;

    // 0x18086580d: sub rdi, rdx
    rdi = t226;

    // 0x18086581a: add rsi, rdi
    rsi = t227;

    // 0x180865821: sub rdi, rsi
    rdi = v9100;

    // 0x180865824: mov r9, rdi
    r9 = v9122;

    // 0x180865831: add rdi, r9
    rdi = t228;

    // 0x18086583c: add r10, rax
    r10 = v9146;

    // 0x180865842: add r10, rdx
    r10 = t229;

    // 0x180865845: add r10, rsi
    r10 = v9170;

    // 0x180865848: add r10, rdi
    r10 = v9178;

    // 0x180865855: add rax, r10
    rax = t230;

    // 0x180865858: add rax, rbx
    rax = t231;

    // 0x180865862: pop rbp
    rbp = v2057;

    // 0x180405ee3: mov rsp, r12
    rsp = v8410;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v7264;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v8436;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v8449;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v8088;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v8100;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v8484;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v2051;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v8255;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v8519;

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
    rax = v8331;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x1801975d8: mov r15, rcx
    r15 = v9252;

    // 0x1801975e5: movabs r12, 0xb24ed861324edbb3
    r12 = 0xb24ed861324edbb3;

    // 0x180197603: mov rdx, rcx
    rdx = v9252;

    // 0x180197606: imul rdx, rax
    rdx = t232;

    // 0x18019760a: mov r13, rdx
    r13 = v9454;

    // 0x18019760d: shr r13, 0x20
    r13 = t233;

    // 0x180197611: mov rcx, rdx
    rcx = v9454;

    // 0x180197614: shr rcx, 0x3c
    rcx = t234;

    // 0x180197618: shr r13, cl
    r13 = t235;

    // 0x18019761b: xor r13, rdx
    r13 = t236;

    // 0x18019761e: imul r13, rax
    r13 = t237;

    // 0x180197622: xor r13, r15
    r13 = t238;

    // 0x18019762f: imul rax, r13
    rax = t239;

    // 0x18019763a: neg rax
    rax = t240;

    // 0x18019763d: mov rcx, qword ptr [rcx + rax]
    rcx = 0x0;

    // 0x18019764b: imul rax, r13
    rax = t241;

    // 0x180197656: neg rax
    rax = t242;

    // 0x180197662: imul rdi, r13
    rdi = t243;

    // 0x18019766d: neg rdi
    rdi = t244;

    // 0x180197670: mov rdx, qword ptr [rax + rdi]
    rdx = 0x0;

    // 0x18019767e: imul rax, r13
    rax = t245;

    // 0x18019768c: xor rbx, r15
    rbx = t246;

    // 0x18019768f: xor rbx, rax
    rbx = t247;

    // 0x180197692: imul rsi, r13
    rsi = t248;

    // 0x18019769d: sub rax, rsi
    rax = t249;

    // 0x1801976a0: mov r8, rbx
    r8 = v9579;

    // 0x1801976a3: call rax
    rsp = 0x7fff001fef68;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t250;
    *(uint8_t*)0x7fff001fee4e = t251;
    *(uint8_t*)0x7fff001fee4d = t252;
    *(uint8_t*)0x7fff001fee4c = t253;
    *(uint8_t*)0x7fff001fee4b = t254;
    *(uint8_t*)0x7fff001fee4a = t255;
    *(uint8_t*)0x7fff001fee49 = t256;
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
    *(uint8_t*)0x7fff001fee7f = t257;
    *(uint8_t*)0x7fff001fee7e = t258;
    *(uint8_t*)0x7fff001fee7d = t259;
    *(uint8_t*)0x7fff001fee7c = t260;
    *(uint8_t*)0x7fff001fee7b = t261;
    *(uint8_t*)0x7fff001fee7a = t262;
    *(uint8_t*)0x7fff001fee79 = t263;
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
    *(uint8_t*)0x7fff001fee27 = t264;
    *(uint8_t*)0x7fff001fee26 = t265;
    *(uint8_t*)0x7fff001fee25 = t266;
    *(uint8_t*)0x7fff001fee24 = t267;
    *(uint8_t*)0x7fff001fee23 = t268;
    *(uint8_t*)0x7fff001fee22 = t269;
    *(uint8_t*)0x7fff001fee21 = t270;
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
    *(uint8_t*)0x7fff001feebf = t271;
    *(uint8_t*)0x7fff001feebe = t272;
    *(uint8_t*)0x7fff001feebd = t273;
    *(uint8_t*)0x7fff001feebc = t274;
    *(uint8_t*)0x7fff001feebb = t275;
    *(uint8_t*)0x7fff001feeba = t276;
    *(uint8_t*)0x7fff001feeb9 = t277;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t278;
    *(uint8_t*)0x7fff001feec6 = t279;
    *(uint8_t*)0x7fff001feec5 = t280;
    *(uint8_t*)0x7fff001feec4 = t281;
    *(uint8_t*)0x7fff001feec3 = t282;
    *(uint8_t*)0x7fff001feec2 = t283;
    *(uint8_t*)0x7fff001feec1 = t284;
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
    *(uint8_t*)0x7fff001feee7 = t285;
    *(uint8_t*)0x7fff001feee6 = t286;
    *(uint8_t*)0x7fff001feee5 = t287;
    *(uint8_t*)0x7fff001feee4 = t288;
    *(uint8_t*)0x7fff001feee3 = t289;
    *(uint8_t*)0x7fff001feee2 = t290;
    *(uint8_t*)0x7fff001feee1 = t291;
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
    *(uint8_t*)0x7fff001feeff = t292;
    *(uint8_t*)0x7fff001feefe = t293;
    *(uint8_t*)0x7fff001feefd = t294;
    *(uint8_t*)0x7fff001feefc = t295;
    *(uint8_t*)0x7fff001feefb = t296;
    *(uint8_t*)0x7fff001feefa = t297;
    *(uint8_t*)0x7fff001feef9 = t298;
    *(uint64_t*)0x7fff001feef8 = v2054;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v2250;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint64_t*)0x7fff001fef00 = v2398;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t299;
    *(uint8_t*)0x7fff001fef0e = t300;
    *(uint8_t*)0x7fff001fef0d = t301;
    *(uint8_t*)0x7fff001fef0c = t302;
    *(uint8_t*)0x7fff001fef0b = t303;
    *(uint8_t*)0x7fff001fef0a = t304;
    *(uint8_t*)0x7fff001fef09 = t305;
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
    *(uint8_t*)0x7fff001fef37 = t306;
    *(uint8_t*)0x7fff001fef36 = t307;
    *(uint8_t*)0x7fff001fef35 = t308;
    *(uint8_t*)0x7fff001fef34 = t309;
    *(uint8_t*)0x7fff001fef33 = t310;
    *(uint8_t*)0x7fff001fef32 = t311;
    *(uint8_t*)0x7fff001fef31 = t312;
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
    *(uint8_t*)0x7fff001fef67 = t313;
    *(uint8_t*)0x7fff001fef66 = t314;
    *(uint8_t*)0x7fff001fef65 = t315;
    *(uint8_t*)0x7fff001fef64 = t316;
    *(uint8_t*)0x7fff001fef63 = t317;
    *(uint8_t*)0x7fff001fef62 = t318;
    *(uint8_t*)0x7fff001fef61 = t319;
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
    *(uint128_t*)0x7fff001fef68 = 0x0;

    // 0x180390200: mov qword ptr [rsp + 0x140], r13
    *(uint8_t*)0x7fff001fef7f = t320;
    *(uint8_t*)0x7fff001fef7e = t321;
    *(uint8_t*)0x7fff001fef7d = t322;
    *(uint8_t*)0x7fff001fef7c = t323;
    *(uint8_t*)0x7fff001fef7b = t324;
    *(uint8_t*)0x7fff001fef7a = t325;
    *(uint8_t*)0x7fff001fef79 = t326;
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
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t327;
    *(uint8_t*)0x7fff001fefbe = t328;
    *(uint8_t*)0x7fff001fefbd = t329;
    *(uint8_t*)0x7fff001fefbc = t330;
    *(uint8_t*)0x7fff001fefbb = t331;
    *(uint8_t*)0x7fff001fefba = t332;
    *(uint8_t*)0x7fff001fefb9 = t333;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x180399d01: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x180050147: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x180050155: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x18005016a: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x1808643c0: push rbp
    *(uint8_t*)0x7fff001fee37 = t327;
    *(uint8_t*)0x7fff001fee36 = t328;
    *(uint8_t*)0x7fff001fee35 = t329;
    *(uint8_t*)0x7fff001fee34 = t330;
    *(uint8_t*)0x7fff001fee33 = t331;
    *(uint8_t*)0x7fff001fee32 = t332;
    *(uint8_t*)0x7fff001fee31 = t333;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1808643cf: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = 0x50;
    *(uint8_t*)0x7fff001fed66 = 0x79;
    *(uint8_t*)0x7fff001fed65 = 0x69;
    *(uint8_t*)0x7fff001fed64 = 0xc7;
    *(uint8_t*)0x7fff001fed63 = 0x93;
    *(uint8_t*)0x7fff001fed62 = 0xab;
    *(uint8_t*)0x7fff001fed61 = 0xb8;
    *(uint64_t*)0x7fff001fed60 = v2805;

    // 0x1808643db: mov qword ptr [rbp - 0x50], r10
    *(uint8_t*)0x7fff001fede7 = t334;
    *(uint8_t*)0x7fff001fede6 = t335;
    *(uint8_t*)0x7fff001fede5 = t336;
    *(uint8_t*)0x7fff001fede4 = t337;
    *(uint8_t*)0x7fff001fede3 = t338;
    *(uint8_t*)0x7fff001fede2 = t339;
    *(uint8_t*)0x7fff001fede1 = t340;
    *(uint64_t*)0x7fff001fede0 = v2818;

    // 0x1808643e4: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = t341;
    *(uint8_t*)0x7fff001fed06 = t342;
    *(uint8_t*)0x7fff001fed05 = t343;
    *(uint8_t*)0x7fff001fed04 = t344;
    *(uint8_t*)0x7fff001fed03 = t345;
    *(uint8_t*)0x7fff001fed02 = t346;
    *(uint8_t*)0x7fff001fed01 = t347;
    *(uint64_t*)0x7fff001fed00 = v2831;

    // 0x180864419: cmp rax, rcx
    *(bytes<0>*)<sym> = 0x73fc8e0686f62358;

    // 0x180864441: mov qword ptr [rbp - 0x140], rdx
    *(uint8_t*)0x7fff001fecf7 = t348;
    *(uint8_t*)0x7fff001fecf6 = t349;
    *(uint8_t*)0x7fff001fecf5 = t350;
    *(uint8_t*)0x7fff001fecf4 = t351;
    *(uint8_t*)0x7fff001fecf3 = t352;
    *(uint8_t*)0x7fff001fecf2 = t353;
    *(uint8_t*)0x7fff001fecf1 = t354;
    *(uint64_t*)0x7fff001fecf0 = v2908;

    // 0x18086445a: mov qword ptr [rbp - 0xb8], rdx
    *(uint8_t*)0x7fff001fed7f = t355;
    *(uint8_t*)0x7fff001fed7e = t356;
    *(uint8_t*)0x7fff001fed7d = t357;
    *(uint8_t*)0x7fff001fed7c = t358;
    *(uint8_t*)0x7fff001fed7b = t359;
    *(uint8_t*)0x7fff001fed7a = t360;
    *(uint8_t*)0x7fff001fed79 = t361;
    *(uint64_t*)0x7fff001fed78 = v2941;

    // 0x180864469: mov qword ptr [rbp - 0x148], r8
    *(uint8_t*)0x7fff001fecef = t362;
    *(uint8_t*)0x7fff001fecee = t363;
    *(uint8_t*)0x7fff001feced = t364;
    *(uint8_t*)0x7fff001fecec = t365;
    *(uint8_t*)0x7fff001feceb = t366;
    *(uint8_t*)0x7fff001fecea = t367;
    *(uint8_t*)0x7fff001fece9 = t368;
    *(uint64_t*)0x7fff001fece8 = v2954;

    // 0x180864478: mov qword ptr [rbp - 0x80], r11
    *(uint8_t*)0x7fff001fedb7 = t369;
    *(uint8_t*)0x7fff001fedb6 = t370;
    *(uint8_t*)0x7fff001fedb5 = t371;
    *(uint8_t*)0x7fff001fedb4 = t372;
    *(uint8_t*)0x7fff001fedb3 = t373;
    *(uint8_t*)0x7fff001fedb2 = t374;
    *(uint8_t*)0x7fff001fedb1 = t375;
    *(uint64_t*)0x7fff001fedb0 = v2967;

    // 0x180864484: mov qword ptr [rbp - 0xc8], rdx
    *(uint8_t*)0x7fff001fed6f = t376;
    *(uint8_t*)0x7fff001fed6e = t377;
    *(uint8_t*)0x7fff001fed6d = t378;
    *(uint8_t*)0x7fff001fed6c = t379;
    *(uint8_t*)0x7fff001fed6b = t380;
    *(uint8_t*)0x7fff001fed6a = t381;
    *(uint8_t*)0x7fff001fed69 = t382;
    *(uint64_t*)0x7fff001fed68 = v2980;

    // 0x180864493: mov qword ptr [rbp - 0x78], r13
    *(uint8_t*)0x7fff001fedbf = t383;
    *(uint8_t*)0x7fff001fedbe = t384;
    *(uint8_t*)0x7fff001fedbd = t385;
    *(uint8_t*)0x7fff001fedbc = t386;
    *(uint8_t*)0x7fff001fedbb = t387;
    *(uint8_t*)0x7fff001fedba = t388;
    *(uint8_t*)0x7fff001fedb9 = t389;
    *(uint64_t*)0x7fff001fedb8 = v2993;

    // 0x18086449f: mov qword ptr [rbp - 0x38], r15
    *(uint8_t*)0x7fff001fedff = t390;
    *(uint8_t*)0x7fff001fedfe = t391;
    *(uint8_t*)0x7fff001fedfd = t392;
    *(uint8_t*)0x7fff001fedfc = t393;
    *(uint8_t*)0x7fff001fedfb = t394;
    *(uint8_t*)0x7fff001fedfa = t395;
    *(uint8_t*)0x7fff001fedf9 = t396;
    *(uint64_t*)0x7fff001fedf8 = v3006;

    // 0x1808644ab: mov qword ptr [rbp - 0xb0], rdx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v3019;

    // 0x1808644c2: mov qword ptr [rbp - 0x20], rdi
    *(uint64_t*)0x7fff001fee10 = v3034;

    // 0x1808644d0: mov qword ptr [rdi + rsi], r8
    *(uint8_t*)0x7fff001fedaf = t362;
    *(uint8_t*)0x7fff001fedae = t363;
    *(uint8_t*)0x7fff001fedad = t364;
    *(uint8_t*)0x7fff001fedac = t365;
    *(uint8_t*)0x7fff001fedab = t366;
    *(uint8_t*)0x7fff001fedaa = t367;
    *(uint8_t*)0x7fff001feda9 = t368;
    *(uint64_t*)0x7fff001feda8 = v2954;

    // 0x180864508: mov qword ptr [rdi + rsi], r11
    *(uint8_t*)0x7fff001fedaf = t369;
    *(uint8_t*)0x7fff001fedae = t370;
    *(uint8_t*)0x7fff001fedad = t371;
    *(uint8_t*)0x7fff001fedac = t372;
    *(uint8_t*)0x7fff001fedab = t373;
    *(uint8_t*)0x7fff001fedaa = t374;
    *(uint8_t*)0x7fff001feda9 = t375;
    *(uint64_t*)0x7fff001feda8 = v2967;

    // 0x180864540: mov qword ptr [rdi + rsi], r15
    *(uint8_t*)0x7fff001fedaf = t390;
    *(uint8_t*)0x7fff001fedae = t391;
    *(uint8_t*)0x7fff001fedad = t392;
    *(uint8_t*)0x7fff001fedac = t393;
    *(uint8_t*)0x7fff001fedab = t394;
    *(uint8_t*)0x7fff001fedaa = t395;
    *(uint8_t*)0x7fff001feda9 = t396;
    *(uint64_t*)0x7fff001feda8 = v3006;

    // 0x180864578: mov qword ptr [rdi + rsi], r10
    *(uint8_t*)0x7fff001fedaf = t334;
    *(uint8_t*)0x7fff001fedae = t335;
    *(uint8_t*)0x7fff001fedad = t336;
    *(uint8_t*)0x7fff001fedac = t337;
    *(uint8_t*)0x7fff001fedab = t338;
    *(uint8_t*)0x7fff001fedaa = t339;
    *(uint8_t*)0x7fff001feda9 = t340;
    *(uint64_t*)0x7fff001feda8 = v2818;

    // 0x1808645b0: mov qword ptr [rdi + rsi], rdx
    *(uint8_t*)0x7fff001fedaf = t397;
    *(uint8_t*)0x7fff001fedae = t398;
    *(uint8_t*)0x7fff001fedad = t399;
    *(uint8_t*)0x7fff001fedac = t400;
    *(uint8_t*)0x7fff001fedab = t401;
    *(uint8_t*)0x7fff001fedaa = t402;
    *(uint8_t*)0x7fff001feda9 = t403;
    *(uint64_t*)0x7fff001feda8 = v3032;

    // 0x1808645db: mov qword ptr [rbp - 0xc0], r9
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x7f;
    *(uint8_t*)0x7fff001fed74 = 0xff;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x1f;
    *(uint8_t*)0x7fff001fed71 = 0xf0;
    *(uint64_t*)0x7fff001fed70 = v2846;

    // 0x1808645f2: mov qword ptr [rsi + rdx], r13
    *(uint8_t*)0x7fff001fedaf = t383;
    *(uint8_t*)0x7fff001fedae = t384;
    *(uint8_t*)0x7fff001fedad = t385;
    *(uint8_t*)0x7fff001fedac = t386;
    *(uint8_t*)0x7fff001fedab = t387;
    *(uint8_t*)0x7fff001fedaa = t388;
    *(uint8_t*)0x7fff001feda9 = t389;
    *(uint64_t*)0x7fff001feda8 = v2993;

    // 0x180864654: mov qword ptr [rbp - 0x150], r14
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x1;
    *(uint8_t*)0x7fff001fece3 = 0x7f;
    *(uint8_t*)0x7fff001fece2 = 0xff;
    *(uint8_t*)0x7fff001fece1 = 0xb6;
    *(uint64_t*)0x7fff001fece0 = v2844;

    // 0x1808646ac: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0xe6;
    *(uint8_t*)0x7fff001fee0e = 0x8;
    *(uint8_t*)0x7fff001fee0d = 0x66;
    *(uint8_t*)0x7fff001fee0c = 0x40;
    *(uint8_t*)0x7fff001fee0b = 0x88;
    *(uint8_t*)0x7fff001fee0a = 0x7b;
    *(uint8_t*)0x7fff001fee09 = 0xe3;
    *(uint64_t*)0x7fff001fee08 = v2848;

    // 0x1808646c0: mov qword ptr [rbp - 0x10], rbx
    *(uint64_t*)0x7fff001fee20 = v2876;

    // 0x1808646dc: cmp rax, r10
    *(bytes<0>*)<sym> = 0xfa0ee12b288e2040;

    // 0x1808646e6: mov qword ptr [rbp - 8], r11
    *(uint64_t*)0x7fff001fee28 = v3640;

    // 0x1808646ea: mov qword ptr [r9 + rdx], rcx
    *(uint64_t*)0x7fff001feda8 = v3439;

    // 0x180864713: cmp r11, r10
    *(bytes<0>*)<sym> = 0x68;

    // 0x18086476b: mov qword ptr [rbp - 0x138], r12
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x7f;
    *(uint8_t*)0x7fff001fecfc = 0xff;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x1f;
    *(uint8_t*)0x7fff001fecf9 = 0xee;
    *(uint64_t*)0x7fff001fecf8 = v2673;

    // 0x18086481c: mov qword ptr [rcx + rsi], rdx
    *(uint8_t*)0x7fff001fedaf = 0x8a;
    *(uint8_t*)0x7fff001fedae = 0x55;
    *(uint8_t*)0x7fff001fedad = 0x1d;
    *(uint8_t*)0x7fff001fedac = 0xdd;
    *(uint64_t*)0x7fff001feda8 = v3420;

    // 0x180864834: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xbfb15d24e5c8db13;

    // 0x180864890: mov qword ptr [rbp - 0x70], rax
    *(uint64_t*)0x7fff001fedc0 = v4110;

    // 0x1808648da: mov qword ptr [rbp - 0x18], r12
    *(uint64_t*)0x7fff001fee18 = v4213;

    // 0x1808648ef: mov dword ptr [rbp - 0x58], eax
    *(uint32_t*)0x7fff001fedd8 = 0xabb6338;

    // 0x180864928: cmp r14d, r9d
    *(bytes<0>*)<sym> = 0x52800;

    // 0x18086493a: cmp edi, r9d
    *(bytes<0>*)<sym> = 0xfff8b800;

    // 0x180864a4a: mov qword ptr [rbp - 0x118], r9
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0xf;
    *(uint8_t*)0x7fff001fed1a = 0x4b;
    *(uint8_t*)0x7fff001fed19 = 0x46;
    *(uint64_t*)0x7fff001fed18 = v4684;

    // 0x180864a5f: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0xda;
    *(uint8_t*)0x7fff001fed12 = 0x32;
    *(uint8_t*)0x7fff001fed11 = 0xcc;
    *(uint64_t*)0x7fff001fed10 = v4720;

    // 0x180864a69: mov qword ptr [rbp - 0x128], r8
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x3;
    *(uint8_t*)0x7fff001fed09 = 0xd2;
    *(uint64_t*)0x7fff001fed08 = v4740;

    // 0x180864a83: cmp r8d, edi
    *(bytes<0>*)<sym> = 0xfffffad1;

    // 0x180864a9e: cmp r10d, r8d
    *(bytes<0>*)<sym> = 0xfffffc7b;

    // 0x180864aa8: test edi, 0x7ff
    *(bytes<0>*)<sym> = 0x47b;

    // 0x180864ba9: mov qword ptr [rbp - 0x48], rdi
    *(uint64_t*)0x7fff001fede8 = v5145;

    // 0x180864bb0: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v5126;

    // 0x180864bf8: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xcd6f7ddb55483cd9;

    // 0x180864c29: mov qword ptr [rbp - 0x30], r10
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v5306;

    // 0x180864c37: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = 0xc2;
    *(uint8_t*)0x7fff001fed26 = 0xab;
    *(uint8_t*)0x7fff001fed25 = 0x8a;
    *(uint8_t*)0x7fff001fed24 = 0xcc;
    *(uint8_t*)0x7fff001fed23 = 0x3;
    *(uint8_t*)0x7fff001fed22 = 0x9c;
    *(uint8_t*)0x7fff001fed21 = 0xdf;
    *(uint64_t*)0x7fff001fed20 = v5337;

    // 0x180864d6b: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v5677;

    // 0x180864d7e: and eax, r9d
    *(bytes<0>*)<sym> = t404;

    // 0x180864d84: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t405;
    *(uint8_t*)0x7fff001fee26 = t406;
    *(uint8_t*)0x7fff001fee25 = t407;
    *(uint8_t*)0x7fff001fee24 = t408;
    *(uint8_t*)0x7fff001fee23 = t409;
    *(uint8_t*)0x7fff001fee22 = t410;
    *(uint8_t*)0x7fff001fee21 = t411;
    *(uint64_t*)0x7fff001fee20 = v5706;

    // 0x180864db7: mov qword ptr [rbp - 0x108], r8
    *(uint8_t*)0x7fff001fed2f = t412;
    *(uint8_t*)0x7fff001fed2e = t413;
    *(uint8_t*)0x7fff001fed2d = t414;
    *(uint8_t*)0x7fff001fed2c = t415;
    *(uint8_t*)0x7fff001fed2b = t416;
    *(uint8_t*)0x7fff001fed2a = t417;
    *(uint8_t*)0x7fff001fed29 = t418;
    *(uint64_t*)0x7fff001fed28 = v5777;

    // 0x180864dda: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = t419;
    *(uint8_t*)0x7fff001fedf6 = t420;
    *(uint8_t*)0x7fff001fedf5 = t421;
    *(uint8_t*)0x7fff001fedf4 = t422;
    *(uint8_t*)0x7fff001fedf3 = t423;
    *(uint8_t*)0x7fff001fedf2 = t424;
    *(uint8_t*)0x7fff001fedf1 = t425;
    *(uint64_t*)0x7fff001fedf0 = v5819;

    // 0x180864ea9: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v6050;

    // 0x180864ef9: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180864f2e: mov qword ptr [rbp - 0xa8], r15
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v6204;

    // 0x180864f3f: mov qword ptr [rbp - 0x100], rsi
    *(uint8_t*)0x7fff001fed37 = 0x99;
    *(uint8_t*)0x7fff001fed36 = 0xd8;
    *(uint8_t*)0x7fff001fed35 = 0x8;
    *(uint8_t*)0x7fff001fed34 = 0x64;
    *(uint8_t*)0x7fff001fed33 = 0xcc;
    *(uint8_t*)0x7fff001fed32 = 0x77;
    *(uint8_t*)0x7fff001fed31 = 0x5a;
    *(uint64_t*)0x7fff001fed30 = v6233;

    // 0x180865089: mov qword ptr [rbp - 0xf8], r12
    *(uint8_t*)0x7fff001fed3f = t426;
    *(uint8_t*)0x7fff001fed3e = t427;
    *(uint8_t*)0x7fff001fed3d = t428;
    *(uint8_t*)0x7fff001fed3c = t429;
    *(uint8_t*)0x7fff001fed3b = t430;
    *(uint8_t*)0x7fff001fed3a = t431;
    *(uint8_t*)0x7fff001fed39 = t432;
    *(uint64_t*)0x7fff001fed38 = v6626;

    // 0x1808650db: mov qword ptr [rbp - 0xf0], rsi
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v6608;

    // 0x1808650e5: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t433;
    *(uint8_t*)0x7fff001fedee = t434;
    *(uint8_t*)0x7fff001feded = t435;
    *(uint8_t*)0x7fff001fedec = t436;
    *(uint8_t*)0x7fff001fedeb = t437;
    *(uint8_t*)0x7fff001fedea = t438;
    *(uint8_t*)0x7fff001fede9 = t439;
    *(uint64_t*)0x7fff001fede8 = v6765;

    // 0x1808650f7: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t440;
    *(uint8_t*)0x7fff001fedf6 = t441;
    *(uint8_t*)0x7fff001fedf5 = t442;
    *(uint8_t*)0x7fff001fedf4 = t443;
    *(uint8_t*)0x7fff001fedf3 = t444;
    *(uint8_t*)0x7fff001fedf2 = t445;
    *(uint8_t*)0x7fff001fedf1 = t446;
    *(uint64_t*)0x7fff001fedf0 = v6788;

    // 0x180865102: mov edi, esi
    *(bytes<0>*)<sym> = t447;

    // 0x180865104: shl edi, 0xb
    *(bytes<0>*)<sym> = t448;

    // 0x18086510a: and r8d, eax
    *(bytes<0>*)<sym> = t449;

    // 0x18086510d: mov dword ptr [rbp - 0x94], r8d
    *(uint8_t*)0x7fff001fed9f = t450;
    *(uint8_t*)0x7fff001fed9e = t451;
    *(uint8_t*)0x7fff001fed9d = t452;
    *(uint8_t*)0x7fff001fed9c = t453;
    *(uint32_t*)0x7fff001fed9c = v6821;

    // 0x180865114: lea ecx, [rdi + rax]
    *(bytes<0>*)<sym> = t454;

    // 0x180865117: mov qword ptr [rbp - 0xe8], rdi
    *(uint8_t*)0x7fff001fed4f = t455;
    *(uint8_t*)0x7fff001fed4e = t456;
    *(uint8_t*)0x7fff001fed4d = t457;
    *(uint8_t*)0x7fff001fed4c = t458;
    *(uint8_t*)0x7fff001fed4b = t459;
    *(uint8_t*)0x7fff001fed4a = t460;
    *(uint8_t*)0x7fff001fed49 = t461;
    *(uint64_t*)0x7fff001fed48 = v6812;

    // 0x180865120: sub ecx, r8d
    *(bytes<0>*)<sym> = t462;

    // 0x18086512a: mov r13d, edx
    *(bytes<0>*)<sym> = t463;

    // 0x18086512d: and r13d, 0x7fffff
    *(bytes<0>*)<sym> = t464;

    // 0x180865141: mov edx, esi
    *(bytes<0>*)<sym> = t447;

    // 0x180865143: shr edx, 0xc
    *(bytes<0>*)<sym> = t465;

    // 0x180865146: lea r8d, [rdx + rcx]
    *(bytes<0>*)<sym> = t466;

    // 0x18086514a: and edx, ecx
    *(bytes<0>*)<sym> = t467;

    // 0x18086514c: sub r8d, edx
    *(bytes<0>*)<sym> = t468;

    // 0x180865154: mov ecx, r10d
    *(bytes<0>*)<sym> = t469;

    // 0x180865157: and ecx, edx
    *(bytes<0>*)<sym> = t470;

    // 0x180865159: mov dword ptr [rbp - 0x8c], ecx
    *(uint8_t*)0x7fff001feda7 = t471;
    *(uint8_t*)0x7fff001feda6 = t472;
    *(uint8_t*)0x7fff001feda5 = t473;
    *(uint8_t*)0x7fff001feda4 = t474;
    *(uint32_t*)0x7fff001feda4 = v6935;

    // 0x180865161: and ecx, 0x7ff800
    *(bytes<0>*)<sym> = t475;

    // 0x180865167: and eax, edx
    *(bytes<0>*)<sym> = t476;

    // 0x180865169: and r9d, edx
    *(bytes<0>*)<sym> = t477;

    // 0x18086516c: mov dword ptr [rbp - 0x90], r9d
    *(uint8_t*)0x7fff001feda3 = t478;
    *(uint8_t*)0x7fff001feda2 = t479;
    *(uint8_t*)0x7fff001feda1 = t480;
    *(uint8_t*)0x7fff001feda0 = t481;
    *(uint32_t*)0x7fff001feda0 = v6968;

    // 0x180865173: cmp eax, ecx
    *(bytes<0>*)<sym> = t482;

    // 0x180865175: adc r8d, 0
    *(bytes<0>*)<sym> = t483;

    // 0x180865187: mov dword ptr [rdx + rcx], edi
    *(uint8_t*)0x7fff001fedab = 0xa;
    *(uint8_t*)0x7fff001fedaa = 0xbb;
    *(uint8_t*)0x7fff001feda9 = 0x63;
    *(uint32_t*)0x7fff001feda8 = 0xabb6338;

    // 0x18086518a: cmp eax, r9d
    *(bytes<0>*)<sym> = t484;

    // 0x180865190: sbb eax, 0
    *(bytes<0>*)<sym> = t485;

    // 0x180865193: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t486;
    *(uint8_t*)0x7fff001fedde = t487;
    *(uint8_t*)0x7fff001feddd = t488;
    *(uint8_t*)0x7fff001feddc = t489;
    *(uint8_t*)0x7fff001feddb = t490;
    *(uint8_t*)0x7fff001fedda = t491;
    *(uint8_t*)0x7fff001fedd9 = t492;
    *(uint64_t*)0x7fff001fedd8 = v7024;

    // 0x1808651ff: mov qword ptr [rbp - 0x18], r11
    *(uint8_t*)0x7fff001fee1f = t493;
    *(uint8_t*)0x7fff001fee1e = t494;
    *(uint8_t*)0x7fff001fee1d = t495;
    *(uint8_t*)0x7fff001fee1c = t496;
    *(uint8_t*)0x7fff001fee1b = t497;
    *(uint8_t*)0x7fff001fee1a = t498;
    *(uint8_t*)0x7fff001fee19 = t499;
    *(uint64_t*)0x7fff001fee18 = v7166;

    // 0x180865234: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v7240;

    // 0x18086526d: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = t500;
    *(uint8_t*)0x7fff001fede6 = t501;
    *(uint8_t*)0x7fff001fede5 = t502;
    *(uint8_t*)0x7fff001fede4 = t503;
    *(uint8_t*)0x7fff001fede3 = t504;
    *(uint8_t*)0x7fff001fede2 = t505;
    *(uint8_t*)0x7fff001fede1 = t506;
    *(uint64_t*)0x7fff001fede0 = v7304;

    // 0x18086528c: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t507;
    *(uint8_t*)0x7fff001fedbe = t508;
    *(uint8_t*)0x7fff001fedbd = t509;
    *(uint8_t*)0x7fff001fedbc = t510;
    *(uint8_t*)0x7fff001fedbb = t511;
    *(uint8_t*)0x7fff001fedba = t512;
    *(uint8_t*)0x7fff001fedb9 = t513;
    *(uint64_t*)0x7fff001fedb8 = v7355;

    // 0x1808652a1: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t514;
    *(uint8_t*)0x7fff001fedfe = t515;
    *(uint8_t*)0x7fff001fedfd = t516;
    *(uint8_t*)0x7fff001fedfc = t517;
    *(uint8_t*)0x7fff001fedfb = t518;
    *(uint8_t*)0x7fff001fedfa = t519;
    *(uint8_t*)0x7fff001fedf9 = t520;
    *(uint64_t*)0x7fff001fedf8 = v7382;

    // 0x1808652a8: mov qword ptr [rbp - 0xe0], rdx
    *(uint8_t*)0x7fff001fed57 = t521;
    *(uint8_t*)0x7fff001fed56 = t522;
    *(uint8_t*)0x7fff001fed55 = t523;
    *(uint8_t*)0x7fff001fed54 = t524;
    *(uint8_t*)0x7fff001fed53 = t525;
    *(uint8_t*)0x7fff001fed52 = t526;
    *(uint8_t*)0x7fff001fed51 = t527;
    *(uint64_t*)0x7fff001fed50 = v7397;

    // 0x1808652b5: mov qword ptr [rbp - 0xd8], r9
    *(uint8_t*)0x7fff001fed5f = t528;
    *(uint8_t*)0x7fff001fed5e = t529;
    *(uint8_t*)0x7fff001fed5d = t530;
    *(uint8_t*)0x7fff001fed5c = t531;
    *(uint8_t*)0x7fff001fed5b = t532;
    *(uint8_t*)0x7fff001fed5a = t533;
    *(uint8_t*)0x7fff001fed59 = t534;
    *(uint64_t*)0x7fff001fed58 = v7417;

    // 0x1808652cd: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t535;
    *(uint8_t*)0x7fff001fedb6 = t536;
    *(uint8_t*)0x7fff001fedb5 = t537;
    *(uint8_t*)0x7fff001fedb4 = t538;
    *(uint8_t*)0x7fff001fedb3 = t539;
    *(uint8_t*)0x7fff001fedb2 = t540;
    *(uint8_t*)0x7fff001fedb1 = t541;
    *(uint64_t*)0x7fff001fedb0 = v7451;

    // 0x180865381: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t542;
    *(uint8_t*)0x7fff001fee16 = t543;
    *(uint8_t*)0x7fff001fee15 = t544;
    *(uint8_t*)0x7fff001fee14 = t545;
    *(uint8_t*)0x7fff001fee13 = t546;
    *(uint8_t*)0x7fff001fee12 = t547;
    *(uint8_t*)0x7fff001fee11 = t548;
    *(uint64_t*)0x7fff001fee10 = v7677;

    // 0x18086538f: add qword ptr [rbp - 0x38], rdi
    *(uint8_t*)0x7fff001fedff = t549;
    *(uint8_t*)0x7fff001fedfe = t550;
    *(uint8_t*)0x7fff001fedfd = t551;
    *(uint8_t*)0x7fff001fedfc = t552;
    *(uint8_t*)0x7fff001fedfb = t553;
    *(uint8_t*)0x7fff001fedfa = t554;
    *(uint8_t*)0x7fff001fedf9 = t555;
    *(uint64_t*)0x7fff001fedf8 = t210;

    // 0x18086541f: mov qword ptr [rbp - 0x70], r8
    *(uint8_t*)0x7fff001fedc7 = t556;
    *(uint8_t*)0x7fff001fedc6 = t557;
    *(uint8_t*)0x7fff001fedc5 = t558;
    *(uint8_t*)0x7fff001fedc4 = t559;
    *(uint8_t*)0x7fff001fedc3 = t560;
    *(uint8_t*)0x7fff001fedc2 = t561;
    *(uint8_t*)0x7fff001fedc1 = t562;
    *(uint64_t*)0x7fff001fedc0 = v7945;

    // 0x180865568: lea ecx, [r14 + 0x2570]
    *(bytes<0>*)<sym> = t563;

    // 0x180865574: and ecx, ebx
    *(bytes<0>*)<sym> = t564;

    // 0x180865576: cmp ecx, dword ptr [rbp - 0x8c]
    *(bytes<0>*)<sym> = t565;

    // 0x180865583: adc esi, dword ptr [rbp - 0x40]
    *(bytes<0>*)<sym> = t566;

    // 0x180865586: sub esi, dword ptr [rbp - 0x94]
    *(bytes<0>*)<sym> = t567;

    // 0x18086558c: and ebx, esi
    *(bytes<0>*)<sym> = t568;

    // 0x180865595: cmp ebx, dword ptr [rbp - 0x90]
    *(bytes<0>*)<sym> = t569;

    // 0x1808655a6: mov qword ptr [r12], rbx
    *(uint8_t*)0x7fff001fee47 = t570;
    *(uint8_t*)0x7fff001fee46 = t571;
    *(uint8_t*)0x7fff001fee45 = t572;
    *(uint8_t*)0x7fff001fee44 = t573;
    *(uint8_t*)0x7fff001fee43 = t574;
    *(uint8_t*)0x7fff001fee42 = t575;
    *(uint8_t*)0x7fff001fee41 = t576;
    *(uint64_t*)0x7fff001fee40 = v8412;

    // 0x1808655aa: mov qword ptr [r12 + 8], r13
    *(uint8_t*)0x7fff001fee4f = t577;
    *(uint8_t*)0x7fff001fee4e = t578;
    *(uint8_t*)0x7fff001fee4d = t579;
    *(uint8_t*)0x7fff001fee4c = t580;
    *(uint8_t*)0x7fff001fee4b = t581;
    *(uint8_t*)0x7fff001fee4a = t582;
    *(uint8_t*)0x7fff001fee49 = t583;
    *(uint64_t*)0x7fff001fee48 = v7264;

    // 0x1808655b3: mov qword ptr [r12 + 0x38], rsi
    *(uint8_t*)0x7fff001fee7f = t584;
    *(uint8_t*)0x7fff001fee7e = t585;
    *(uint8_t*)0x7fff001fee7d = t586;
    *(uint8_t*)0x7fff001fee7c = t587;
    *(uint8_t*)0x7fff001fee7b = t588;
    *(uint8_t*)0x7fff001fee7a = t589;
    *(uint8_t*)0x7fff001fee79 = t590;
    *(uint64_t*)0x7fff001fee78 = v8436;

    // 0x1808655bc: mov qword ptr [r12 + 0x78], rsi
    *(uint8_t*)0x7fff001feebf = t591;
    *(uint8_t*)0x7fff001feebe = t592;
    *(uint8_t*)0x7fff001feebd = t593;
    *(uint8_t*)0x7fff001feebc = t594;
    *(uint8_t*)0x7fff001feebb = t595;
    *(uint8_t*)0x7fff001feeba = t596;
    *(uint8_t*)0x7fff001feeb9 = t597;
    *(uint64_t*)0x7fff001feeb8 = v8449;

    // 0x1808655c1: mov qword ptr [r12 + 0x80], rax
    *(uint8_t*)0x7fff001feec7 = t598;
    *(uint8_t*)0x7fff001feec6 = t599;
    *(uint8_t*)0x7fff001feec5 = t600;
    *(uint8_t*)0x7fff001feec4 = t601;
    *(uint8_t*)0x7fff001feec3 = t602;
    *(uint8_t*)0x7fff001feec2 = t603;
    *(uint8_t*)0x7fff001feec1 = t604;
    *(uint64_t*)0x7fff001feec0 = v8088;

    // 0x1808655c9: mov qword ptr [r12 + 0xa0], r11
    *(uint8_t*)0x7fff001feee7 = t605;
    *(uint8_t*)0x7fff001feee6 = t606;
    *(uint8_t*)0x7fff001feee5 = t607;
    *(uint8_t*)0x7fff001feee4 = t608;
    *(uint8_t*)0x7fff001feee3 = t609;
    *(uint8_t*)0x7fff001feee2 = t610;
    *(uint8_t*)0x7fff001feee1 = t611;
    *(uint64_t*)0x7fff001feee0 = v8100;

    // 0x1808655d5: mov qword ptr [r12 + 0xb8], rax
    *(uint8_t*)0x7fff001feeff = t612;
    *(uint8_t*)0x7fff001feefe = t613;
    *(uint8_t*)0x7fff001feefd = t614;
    *(uint8_t*)0x7fff001feefc = t615;
    *(uint8_t*)0x7fff001feefb = t616;
    *(uint8_t*)0x7fff001feefa = t617;
    *(uint8_t*)0x7fff001feef9 = t618;
    *(uint64_t*)0x7fff001feef8 = v8484;

    // 0x1808655dd: mov qword ptr [r12 + 0xc0], r9
    *(uint8_t*)0x7fff001fef07 = t619;
    *(uint8_t*)0x7fff001fef06 = t620;
    *(uint8_t*)0x7fff001fef05 = t621;
    *(uint8_t*)0x7fff001fef04 = t622;
    *(uint8_t*)0x7fff001fef03 = t623;
    *(uint8_t*)0x7fff001fef02 = t624;
    *(uint8_t*)0x7fff001fef01 = t625;
    *(uint64_t*)0x7fff001fef00 = v8245;

    // 0x1808655e5: mov qword ptr [r12 + 0xf0], r8
    *(uint8_t*)0x7fff001fef37 = t626;
    *(uint8_t*)0x7fff001fef36 = t627;
    *(uint8_t*)0x7fff001fef35 = t628;
    *(uint8_t*)0x7fff001fef34 = t629;
    *(uint8_t*)0x7fff001fef33 = t630;
    *(uint8_t*)0x7fff001fef32 = t631;
    *(uint8_t*)0x7fff001fef31 = t632;
    *(uint64_t*)0x7fff001fef30 = v8255;

    // 0x1808655f1: mov qword ptr [r12 + 0x120], rax
    *(uint8_t*)0x7fff001fef67 = t633;
    *(uint8_t*)0x7fff001fef66 = t634;
    *(uint8_t*)0x7fff001fef65 = t635;
    *(uint8_t*)0x7fff001fef64 = t636;
    *(uint8_t*)0x7fff001fef63 = t637;
    *(uint8_t*)0x7fff001fef62 = t638;
    *(uint8_t*)0x7fff001fef61 = t639;
    *(uint64_t*)0x7fff001fef60 = v8519;

    // 0x1808655f9: mov qword ptr [r12 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = t640;
    *(uint8_t*)0x7fff001fefb6 = t641;
    *(uint8_t*)0x7fff001fefb5 = t642;
    *(uint8_t*)0x7fff001fefb4 = t643;
    *(uint8_t*)0x7fff001fefb3 = t644;
    *(uint8_t*)0x7fff001fefb2 = t645;
    *(uint8_t*)0x7fff001fefb1 = t646;
    *(uint64_t*)0x7fff001fefb0 = v8331;

    // 0x180865605: adc eax, 0
    *(bytes<0>*)<sym> = t647;

    // 0x18086570e: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t648;
    *(uint8_t*)0x7fff001fefde = t649;
    *(uint8_t*)0x7fff001fefdd = t650;
    *(uint8_t*)0x7fff001fefdc = t651;
    *(uint8_t*)0x7fff001fefdb = t652;
    *(uint8_t*)0x7fff001fefda = t653;
    *(uint8_t*)0x7fff001fefd9 = t654;
    *(uint64_t*)0x7fff001fefd8 = v8836;

    // 0x1808657a3: mov qword ptr [r12 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v8999;

    // 0x180405ee6: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x40;
    *(uint8_t*)0x7fff001fee39 = 0x5e;
    *(uint64_t*)0x7fff001fee38 = 0x180405eeb;

    // 0x180405ef3: call 0x1801975be
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x40;
    *(uint8_t*)0x7fff001feff9 = 0x5e;
    *(uint64_t*)0x7fff001feff8 = 0x180405ef8;

    // 0x1801975be: push r15
    *(uint8_t*)0x7fff001feff7 = t655;
    *(uint8_t*)0x7fff001feff6 = t656;
    *(uint8_t*)0x7fff001feff5 = t657;
    *(uint8_t*)0x7fff001feff4 = t658;
    *(uint8_t*)0x7fff001feff3 = t659;
    *(uint8_t*)0x7fff001feff2 = t660;
    *(uint8_t*)0x7fff001feff1 = t661;
    *(uint64_t*)0x7fff001feff0 = v9260;

    // 0x1801975c0: push r14
    *(uint8_t*)0x7fff001fefef = t662;
    *(uint8_t*)0x7fff001fefee = t663;
    *(uint8_t*)0x7fff001fefed = t664;
    *(uint8_t*)0x7fff001fefec = t665;
    *(uint8_t*)0x7fff001fefeb = t666;
    *(uint8_t*)0x7fff001fefea = t667;
    *(uint8_t*)0x7fff001fefe9 = t668;
    *(uint64_t*)0x7fff001fefe8 = v9264;

    // 0x1801975c2: push r13
    *(uint8_t*)0x7fff001fefe7 = t669;
    *(uint8_t*)0x7fff001fefe6 = t670;
    *(uint8_t*)0x7fff001fefe5 = t671;
    *(uint8_t*)0x7fff001fefe4 = t672;
    *(uint8_t*)0x7fff001fefe3 = t673;
    *(uint8_t*)0x7fff001fefe2 = t674;
    *(uint8_t*)0x7fff001fefe1 = t675;
    *(uint64_t*)0x7fff001fefe0 = v9284;

    // 0x1801975c4: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v9274;

    // 0x1801975c6: push rsi
    *(uint8_t*)0x7fff001fefd7 = t676;
    *(uint8_t*)0x7fff001fefd6 = t677;
    *(uint8_t*)0x7fff001fefd5 = t678;
    *(uint8_t*)0x7fff001fefd4 = t679;
    *(uint8_t*)0x7fff001fefd3 = t680;
    *(uint8_t*)0x7fff001fefd2 = t681;
    *(uint8_t*)0x7fff001fefd1 = t682;
    *(uint64_t*)0x7fff001fefd0 = v9280;

    // 0x1801975c7: push rdi
    *(uint8_t*)0x7fff001fefcf = t683;
    *(uint8_t*)0x7fff001fefce = t684;
    *(uint8_t*)0x7fff001fefcd = t685;
    *(uint8_t*)0x7fff001fefcc = t686;
    *(uint8_t*)0x7fff001fefcb = t687;
    *(uint8_t*)0x7fff001fefca = t688;
    *(uint8_t*)0x7fff001fefc9 = t689;
    *(uint64_t*)0x7fff001fefc8 = v9238;

    // 0x1801975c8: push rbp
    *(uint8_t*)0x7fff001fefc7 = t690;
    *(uint8_t*)0x7fff001fefc6 = t691;
    *(uint8_t*)0x7fff001fefc5 = t692;
    *(uint8_t*)0x7fff001fefc4 = t693;
    *(uint8_t*)0x7fff001fefc3 = t694;
    *(uint8_t*)0x7fff001fefc2 = t695;
    *(uint8_t*)0x7fff001fefc1 = t696;
    *(uint64_t*)0x7fff001fefc0 = v9294;

    // 0x1801975c9: push rbx
    *(uint8_t*)0x7fff001fefbf = t697;
    *(uint8_t*)0x7fff001fefbe = t698;
    *(uint8_t*)0x7fff001fefbd = t699;
    *(uint8_t*)0x7fff001fefbc = t700;
    *(uint8_t*)0x7fff001fefbb = t701;
    *(uint8_t*)0x7fff001fefba = t702;
    *(uint8_t*)0x7fff001fefb9 = t703;
    *(uint64_t*)0x7fff001fefb8 = v9272;

    // 0x1801975ce: mov qword ptr [rsp + 0x40], r8
    *(uint8_t*)0x7fff001fefb7 = t704;
    *(uint8_t*)0x7fff001fefb6 = t705;
    *(uint8_t*)0x7fff001fefb5 = t706;
    *(uint8_t*)0x7fff001fefb4 = t707;
    *(uint8_t*)0x7fff001fefb3 = t708;
    *(uint8_t*)0x7fff001fefb2 = t709;
    *(uint8_t*)0x7fff001fefb1 = t710;
    *(uint64_t*)0x7fff001fefb0 = v9244;

    // 0x1801975d3: mov qword ptr [rsp + 0x38], rdx
    *(uint8_t*)0x7fff001fefaf = t711;
    *(uint8_t*)0x7fff001fefae = t712;
    *(uint8_t*)0x7fff001fefad = t713;
    *(uint8_t*)0x7fff001fefac = t714;
    *(uint8_t*)0x7fff001fefab = t715;
    *(uint8_t*)0x7fff001fefaa = t716;
    *(uint8_t*)0x7fff001fefa9 = t717;
    *(uint64_t*)0x7fff001fefa8 = v9254;

    // 0x18019765d: mov qword ptr [rsp + 0x30], rax
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint64_t*)0x7fff001fefa0 = v9535;

    // 0x1801976a3: call rax
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x1;
    *(uint8_t*)0x7fff001fef6b = 0x80;
    *(uint8_t*)0x7fff001fef6a = 0x19;
    *(uint8_t*)0x7fff001fef69 = 0x76;
    *(uint64_t*)0x7fff001fef68 = 0x1801976a5;

    // 0x5262d9979df62cb2: add byte ptr [rax], al
    *(uint8_t*)0x5262d9979df62cb2 = t718;
    *(uint8_t*)0x5262d9979df62cb2 = t718;

    // 0x5262d9979df62cb4: add byte ptr [rax], al
    *(uint8_t*)0x5262d9979df62cb2 = t719;
    *(uint8_t*)0x5262d9979df62cb2 = t719;

    // 0x5262d9979df62cb6: add byte ptr [rax], al
    *(uint8_t*)0x5262d9979df62cb2 = t720;
    *(uint8_t*)0x5262d9979df62cb2 = t720;

    // 0x5262d9979df62cb8: add byte ptr [rax], al
    *(uint8_t*)0x5262d9979df62cb2 = t721;
    *(uint8_t*)0x5262d9979df62cb2 = t721;

    // 0x5262d9979df62cba: add byte ptr [rax], al
    *(uint8_t*)0x5262d9979df62cb2 = t722;
    *(uint8_t*)0x5262d9979df62cb2 = t722;

    // 0x5262d9979df62cbc: add byte ptr [rax], al
    *(uint8_t*)0x5262d9979df62cb2 = t723;
    *(uint8_t*)0x5262d9979df62cb2 = t723;

    // 0x5262d9979df62cbe: add byte ptr [rax], al
    *(uint8_t*)0x5262d9979df62cb2 = t724;
    *(uint8_t*)0x5262d9979df62cb2 = t724;

    // 0x5262d9979df62cc0: add byte ptr [rax], al
    *(uint8_t*)0x5262d9979df62cb2 = t725;
    *(uint8_t*)0x5262d9979df62cb2 = t725;

    // 0x5262d9979df62cc2: add byte ptr [rax], al
    *(uint8_t*)0x5262d9979df62cb2 = t726;
    *(uint8_t*)0x5262d9979df62cb2 = t726;

    // 0x5262d9979df62cc4: add byte ptr [rax], al
    *(uint8_t*)0x5262d9979df62cb2 = t727;
    *(uint8_t*)0x5262d9979df62cb2 = t727;

    // 0x5262d9979df62cc6: add byte ptr [rax], al
    *(uint8_t*)0x5262d9979df62cb2 = t728;
    *(uint8_t*)0x5262d9979df62cb2 = t728;

    // 0x5262d9979df62cc8: add byte ptr [rax], al
    *(uint8_t*)0x5262d9979df62cb2 = t729;
    *(uint8_t*)0x5262d9979df62cb2 = t729;

    // 0x5262d9979df62cca: add byte ptr [rax], al
    *(uint8_t*)0x5262d9979df62cb2 = t730;
    *(uint8_t*)0x5262d9979df62cb2 = t730;

    // 0x5262d9979df62ccc: add byte ptr [rax], al
    *(uint8_t*)0x5262d9979df62cb2 = t731;
    *(uint8_t*)0x5262d9979df62cb2 = t731;

    // 0x5262d9979df62cce: add byte ptr [rax], al
    *(uint8_t*)0x5262d9979df62cb2 = t732;
    *(uint8_t*)0x5262d9979df62cb2 = t732;

    // 0x5262d9979df62cd0: add byte ptr [rax], al
    *(uint8_t*)0x5262d9979df62cb2 = t733;
    *(uint8_t*)0x5262d9979df62cb2 = t733;

    // 0x5262d9979df62cd2: add byte ptr [rax], al
    *(uint8_t*)0x5262d9979df62cb2 = t734;
    *(uint8_t*)0x5262d9979df62cb2 = t734;

    // 0x5262d9979df62cd4: add byte ptr [rax], al
    *(uint8_t*)0x5262d9979df62cb2 = t735;
    *(uint8_t*)0x5262d9979df62cb2 = t735;

    // 0x5262d9979df62cd6: add byte ptr [rax], al
    *(uint8_t*)0x5262d9979df62cb2 = t736;
    *(uint8_t*)0x5262d9979df62cb2 = t736;

    // 0x5262d9979df62cd8: add byte ptr [rax], al
    *(uint8_t*)0x5262d9979df62cb2 = t737;
    *(uint8_t*)0x5262d9979df62cb2 = t737;

    // 0x5262d9979df62cda: add byte ptr [rax], al
    *(uint8_t*)0x5262d9979df62cb2 = t738;
    *(uint8_t*)0x5262d9979df62cb2 = t738;

    // 0x5262d9979df62cdc: add byte ptr [rax], al
    *(uint8_t*)0x5262d9979df62cb2 = t739;
    *(uint8_t*)0x5262d9979df62cb2 = t739;

    // 0x5262d9979df62cde: add byte ptr [rax], al
    *(uint8_t*)0x5262d9979df62cb2 = t740;
    *(uint8_t*)0x5262d9979df62cb2 = t740;

    // 0x5262d9979df62ce0: add byte ptr [rax], al
    *(uint8_t*)0x5262d9979df62cb2 = t741;
    *(uint8_t*)0x5262d9979df62cb2 = t741;

    // 0x5262d9979df62ce2: add byte ptr [rax], al
    *(uint8_t*)0x5262d9979df62cb2 = t742;
    *(uint8_t*)0x5262d9979df62cb2 = t742;

    // 0x5262d9979df62ce4: add byte ptr [rax], al
    *(uint8_t*)0x5262d9979df62cb2 = t743;
    *(uint8_t*)0x5262d9979df62cb2 = t743;

    // 0x5262d9979df62ce6: add byte ptr [rax], al
    *(uint8_t*)0x5262d9979df62cb2 = t744;
    *(uint8_t*)0x5262d9979df62cb2 = t744;

    // 0x5262d9979df62ce8: add byte ptr [rax], al
    *(uint8_t*)0x5262d9979df62cb2 = t745;
    *(uint8_t*)0x5262d9979df62cb2 = t745;

    // 0x5262d9979df62cea: add byte ptr [rax], al
    *(uint8_t*)0x5262d9979df62cb2 = t746;
    *(uint8_t*)0x5262d9979df62cb2 = t746;

    // 0x5262d9979df62cec: add byte ptr [rax], al
    *(uint8_t*)0x5262d9979df62cb2 = t747;
    *(uint8_t*)0x5262d9979df62cb2 = t747;

    // 0x5262d9979df62cee: add byte ptr [rax], al
    *(uint8_t*)0x5262d9979df62cb2 = t748;
    *(uint8_t*)0x5262d9979df62cb2 = t748;

    // 0x5262d9979df62cf0: add byte ptr [rax], al
    *(uint8_t*)0x5262d9979df62cb2 = t749;
    *(uint8_t*)0x5262d9979df62cb2 = t749;

    // 0x5262d9979df62cf2: add byte ptr [rax], al
    *(uint8_t*)0x5262d9979df62cb2 = t750;
    *(uint8_t*)0x5262d9979df62cb2 = t750;

    // 0x5262d9979df62cf4: add byte ptr [rax], al
    *(uint8_t*)0x5262d9979df62cb2 = t751;
    *(uint8_t*)0x5262d9979df62cb2 = t751;

    // 0x5262d9979df62cf6: add byte ptr [rax], al
    *(uint8_t*)0x5262d9979df62cb2 = t752;
    *(uint8_t*)0x5262d9979df62cb2 = t752;

    // 0x5262d9979df62cf8: add byte ptr [rax], al
    *(uint8_t*)0x5262d9979df62cb2 = t753;
    *(uint8_t*)0x5262d9979df62cb2 = t753;

    // 0x5262d9979df62cfa: add byte ptr [rax], al
    *(uint8_t*)0x5262d9979df62cb2 = t754;
    *(uint8_t*)0x5262d9979df62cb2 = t754;

    // 0x5262d9979df62cfc: add byte ptr [rax], al
    *(uint8_t*)0x5262d9979df62cb2 = t755;
    *(uint8_t*)0x5262d9979df62cb2 = t755;

    // 0x5262d9979df62cfe: add byte ptr [rax], al
    *(uint8_t*)0x5262d9979df62cb2 = t756;
    *(uint8_t*)0x5262d9979df62cb2 = t756;

    // 0x5262d9979df62d00: add byte ptr [rax], al
    *(uint8_t*)0x5262d9979df62cb2 = t757;
    *(uint8_t*)0x5262d9979df62cb2 = t757;

    // 0x5262d9979df62d02: add byte ptr [rax], al
    *(uint8_t*)0x5262d9979df62cb2 = t758;
    *(uint8_t*)0x5262d9979df62cb2 = t758;

    // 0x5262d9979df62d04: add byte ptr [rax], al
    *(uint8_t*)0x5262d9979df62cb2 = t759;
    *(uint8_t*)0x5262d9979df62cb2 = t759;

    // 0x5262d9979df62d06: add byte ptr [rax], al
    *(uint8_t*)0x5262d9979df62cb2 = t760;
    *(uint8_t*)0x5262d9979df62cb2 = t760;
```
