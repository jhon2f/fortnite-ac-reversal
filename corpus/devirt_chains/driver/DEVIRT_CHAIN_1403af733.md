# Devirtualized pseudocode — chain driver_1403af733

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403af733` |
| seed | `0x4de7d211e04404dc` |
| insns_emulated | `3602` |
| expected_insns | `1223` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xfe35733f51df8399` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1154 |
| raw mem_writes | 5863 |
| stmts after lifting | 2467 |
| constant-only writes before fold | 1260 |
| constant-only writes after fold  | 1260 |
| byte-stores coalesced | 116 |
| stmts killed by DCE | 705 |
| CSE duplicate RHS avoided | 61 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.78 |

## Final register state (meta.final_regs)

```
   rax = 0xfe35733f51df717f
   rcx = 0x140329498
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0xfe35733f51df839b
```

## CSE common sub-expressions

```
    t1 = (v2997 + v2794)
    t2 = (v2999 + v2990)
    t3 = (v3245 - v3243)
    t4 = (v4248 - v3243)
    t5 = (v4250 + v4241)
    t6 = (v4266 + v4258)
    t7 = (v5470 ^ v5466)
    t8 = (v5472 * v5466)
    t9 = (v5483 >> 0x3c)
   t10 = (v5492 >> 0x20)
   t11 = (v5494 >> (zext<64>(extract<7:0>(v5485)) & 0x3f))
   t12 = (v5510 ^ v5508)
   t13 = (v5512 * v5508)
   t14 = (v5523 >> 0x3c)
   t15 = (v5532 >> 0x20)
   t16 = (v5534 >> (zext<64>(extract<7:0>(v5525)) & 0x3f))
   t17 = (v5501 ^ v5479)
   t18 = (v5548 * v5466)
   t19 = (v5541 ^ v5519)
   t20 = (v5559 * v5508)
   t21 = (v5572 ^ v5570)
   t22 = (v5574 * v5570)
   t23 = (v5585 >> 0x3c)
   t24 = (v5594 >> 0x20)
   t25 = (v5596 >> (zext<64>(extract<7:0>(v5587)) & 0x3f))
   t26 = (v5603 ^ v5581)
   t27 = (v5610 * v5570)
   t28 = (v5617 ^ v5566)
   t29 = (v5630 ^ v5628)
   t30 = (v5632 * v5628)
   t31 = (v5643 >> 0x3c)
   t32 = (v5652 >> 0x20)
   t33 = (v5654 >> (zext<64>(extract<7:0>(v5645)) & 0x3f))
   t34 = (v5668 ^ v5621)
   t35 = (v5661 ^ v5639)
   t36 = (v5677 * v5628)
   t37 = (v5684 ^ v5566)
   t38 = (v5695 ^ v5688)
   t39 = (v5555 ^ v5566)
   t40 = (v5722 + v5704)
   t41 = (v5697 | v5670)
   t42 = concat(0x0, ((v5744 == 1) ? 0x1 : 0x0))
   t43 = (v5750 ^ v5748)
   t44 = (v5752 * v5748)
   t45 = (v5763 >> 0x3c)
   t46 = (v5772 >> 0x20)
   t47 = (v5774 >> (zext<64>(extract<7:0>(v5765)) & 0x3f))
   t48 = (v5781 ^ v5759)
   t49 = (v5788 * v5748)
   t50 = (v5795 ^ v5566)
   t51 = concat(0x0, ((v5814 == 1) ? 0x1 : 0x0))
   t52 = zext<?>(v5820)
   t53 = (v5724 * v5828)
   t54 = (v6117 - v6102)
   t55 = (v6140 + v6102)
   t56 = (v6260 - v6267)
   t57 = (v6287 ^ v6283)
   t58 = (v6289 * v6283)
   t59 = (v6300 >> 0x3c)
   t60 = (v6309 >> 0x20)
   t61 = (v6311 >> (zext<64>(extract<7:0>(v6302)) & 0x3f))
   t62 = (v6325 + v6275)
   t63 = (v6318 ^ v6296)
   t64 = (v6335 * v6283)
   t65 = (v6348 ^ v6346)
   t66 = (v6352 * v6346)
   t67 = (v6363 >> 0x3c)
   t68 = (v6372 >> 0x20)
   t69 = (v6374 >> (zext<64>(extract<7:0>(v6365)) & 0x3f))
   t70 = (v6381 ^ v6359)
   t71 = (v6388 * v6346)
   t72 = (v6395 ^ v6342)
   t73 = (v6406 ^ v6399)
   t74 = (v6285 ^ v6415)
   t75 = (v6428 * v6415)
   t76 = (v6439 >> 0x3c)
   t77 = (v6448 >> 0x20)
   t78 = (v6450 >> (zext<64>(extract<7:0>(v6441)) & 0x3f))
   t79 = (v6457 ^ v6435)
   t80 = (v6464 * v6415)
   t81 = (v6471 ^ v6342)
   t82 = (v6484 ^ v6482)
   t83 = (v6486 * v6482)
   t84 = (v6497 >> 0x3c)
   t85 = (v6506 >> 0x20)
   t86 = (v6508 >> (zext<64>(extract<7:0>(v6499)) & 0x3f))
   t87 = (v6522 ^ v6475)
   t88 = (v6524 | v6408)
   t89 = (v6515 ^ v6493)
   t90 = (v6538 * v6482)
   t91 = (v6545 ^ v6342)
   t92 = (v6556 ^ v6549)
   t93 = (v6558 | v6531)
   t94 = concat(0x0, ((v6581 == 0) ? 0x1 : 0x0))
   t95 = zext<?>(v6653)
   t96 = (v6661 - v6585)
   t97 = (v6663 * v6654)
   t98 = (v6671 + v6585)
   t99 = (v6644 - v6677)
  t100 = (v6687 + v6679)
  t101 = -(v6677)
  t102 = (v6737 + v6729)
  t103 = (v6751 ^ v6747)
  t104 = (v6753 * v6747)
  t105 = (v6764 >> 0x3c)
  t106 = (v6773 >> 0x20)
  t107 = (v6775 >> (zext<64>(extract<7:0>(v6766)) & 0x3f))
  t108 = (v6791 ^ v6789)
  t109 = (v6793 * v6789)
  t110 = (v6804 >> 0x3c)
  t111 = (v6813 >> 0x20)
  t112 = (v6815 >> (zext<64>(extract<7:0>(v6806)) & 0x3f))
  t113 = (v6782 ^ v6760)
  t114 = (v6829 * v6747)
  t115 = (v6822 ^ v6800)
  t116 = (v6840 * v6789)
  t117 = (v6836 ^ v6847)
  t118 = (v6858 ^ v6851)
  t119 = (v6869 ^ v6867)
  t120 = (v6871 * v6867)
  t121 = (v6882 >> 0x3c)
  t122 = (v6891 >> 0x20)
  t123 = (v6893 >> (zext<64>(extract<7:0>(v6884)) & 0x3f))
  t124 = (v6900 ^ v6878)
  t125 = (v6907 * v6867)
  t126 = (v6914 ^ v6847)
  t127 = (v6925 ^ v6918)
  t128 = (v6927 | v6860)
  t129 = concat(0x0, ((v6969 == 1) ? 0x1 : 0x0))
  t130 = concat(0x0, (((v6969 == 1) ? 0x1 : 0x0) & 0x1))
  t131 = (v6982 ^ v6980)
  t132 = (v6984 * v6980)
  t133 = (v6995 >> 0x3c)
  t134 = (v7004 >> 0x20)
  t135 = (v7006 >> (zext<64>(extract<7:0>(v6997)) & 0x3f))
  t136 = (v7013 ^ v6991)
  t137 = (v7020 * v6980)
  t138 = (v7027 ^ v6847)
  t139 = concat(0x0, ((v7046 == 1) ? 0x1 : 0x0))
  t140 = zext<?>(v7053)
  t141 = zext<?>(v7056)
  t142 = (v7066 ^ v7064)
  t143 = (v7068 * v7064)
  t144 = (v7079 >> 0x3c)
  t145 = (v7088 >> 0x20)
  t146 = (v7090 >> (zext<64>(extract<7:0>(v7081)) & 0x3f))
  t147 = (v7097 ^ v7075)
  t148 = (v7104 * v7064)
  t149 = (v7111 ^ v6847)
  t150 = (v7133 - v6585)
  t151 = (v7135 - v6671)
  t152 = (v7151 - v6960)
  t153 = (v7167 + v7159)
  t154 = (v6585 + v3058)
  t155 = (v7177 + v6671)
  t156 = (v7193 + v6960)
  t157 = (v7209 + v7201)
  t158 = (v7169 * v7057)
  t159 = (v7211 + v7219)
  t160 = (v7246 & v7242)
  t161 = (v7248 + v7248)
  t162 = (v7242 + v7244)
  t163 = (v7263 - v7255)
  t164 = (v7265 & v7275)
  t165 = (v7267 & v7275)
  t166 = (v7291 >> 0x29)
  t167 = (v7300 >> 0x28)
  t168 = zext<?>(v7309)
  t169 = concat(0x0, (((~(v7326) & ~(v7330)) == 1) ? 0x1 : 0x0))
  t170 = zext<?>(v7334)
  t171 = zext<?>(v7350)
  t172 = zext<?>(v7359)
  t173 = zext<?>(v7368)
  t174 = (v7369 << 0x29)
  t175 = (v7377 | v7284)
  t176 = (v7391 - v7384)
  t177 = (v7401 * v5821)
  t178 = (v7384 + v7403)
  t179 = (v7435 - v7407)
  t180 = (v7453 - v7407)
  t181 = (v7460 - v7445)
  t182 = (v7476 + v7468)
  t183 = (v7495 - v7407)
  t184 = (v7497 + v7488)
  t185 = (v7532 >> 0xc)
  t186 = (v7478 * v6675)
  t187 = (v7534 - v7407)
  t188 = (v7556 - v7445)
  t189 = (v7564 - v7552)
  t190 = (v7505 - v7445)
  t191 = (v7586 - v7552)
  t192 = (v7610 + v7602)
  t193 = (v7407 + v7445)
  t194 = (v7445 + v7403)
  t195 = (v7636 - v7628)
  t196 = (v7620 + v7552)
  t197 = (v7638 - v7552)
  t198 = (v7662 + v7680)
  t199 = (v7670 - v7680)
  t200 = (v7692 * v7057)
  t201 = (v7711 + v7684)
  t202 = concat(extract<63:8>(v7680), 0x0)
  t203 = concat(extract<63:8>(v7715), 0x1)
  t204 = concat(extract<63:8>(v7715), 0x0)
  t205 = zext<?>(v7765)
  t206 = (v7777 - v7770)
  t207 = (v7779 + v7787)
  t208 = (v7799 * v7789)
  t209 = (v7810 - v7806)
  t210 = (v7812 - v7770)
  t211 = (v7820 + v7787)
  t212 = (v7789 - v7806)
  t213 = (v7806 + v7770)
  t214 = (v7872 + v7864)
  t215 = (v7057 | v7678)
  t216 = (v7856 * v7882)
  t217 = (v7874 + v7900)
  t218 = zext<?>(v7925)
  t219 = zext<?>(v7928)
  t220 = zext<?>(v7936)
  t221 = zext<?>(v7941)
  t222 = zext<?>(v7950)
  t223 = zext<?>(v7955)
  t224 = zext<?>(v7963)
  t225 = zext<?>(v7971)
  t226 = (v7979 >> 0x18)
  t227 = zext<?>(v7988)
  t228 = zext<?>(v7991)
  t229 = (v8001 >> 0x18)
  t230 = zext<?>(v8010)
  t231 = zext<?>(v8013)
  t232 = concat(0x0, (((~(v8030) & ~(v8034)) == 1) ? 0x1 : 0x0))
  t233 = concat(0x0, (((~(v8047) & ~(v8051)) == 1) ? 0x1 : 0x0))
  t234 = zext<?>(v8055)
  t235 = zext<?>(v8066)
  t236 = zext<?>(v8074)
  t237 = zext<?>(v8083)
  t238 = zext<?>(v8092)
  t239 = (v8084 << 0x18)
  t240 = (v7972 | v8100)
  t241 = (v8114 >> 0x30)
  t242 = (v7923 >> 0x30)
  t243 = zext<?>(v8130)
  t244 = zext<?>(v8133)
  t245 = concat(0x0, (((~(v8150) & ~(v8154)) == 1) ? 0x1 : 0x0))
  t246 = zext<?>(v8175)
  t247 = concat(0x0, ((v8196 == 1) ? 0x1 : 0x0))
  t248 = zext<?>(v8200)
  t249 = zext<?>(v8208)
  t250 = concat(0x0, (((~(v8225) & ~(v8229)) == 1) ? 0x1 : 0x0))
  t251 = zext<?>(v8274)
  t252 = zext<?>(v8283)
  t253 = concat(0x0, ((v8304 == 1) ? 0x1 : 0x0))
  t254 = zext<?>(v8308)
  t255 = zext<?>(v8316)
  t256 = zext<?>(v8324)
  t257 = zext<?>(v8333)
  t258 = zext<?>(v8342)
  t259 = zext<?>(v8351)
  t260 = (v8107 & v8360)
  t261 = (v8352 << 0x30)
  t262 = (v8362 | v8369)
  t263 = (v8394 | v3691)
  t264 = (v8401 | v8385)
  t265 = (v8415 - v8376)
  t266 = (v8417 * v8408)
  t267 = (v8425 + v8376)
  t268 = (v8448 - v8376)
  t269 = (v8450 * v8408)
  t270 = (v8458 + v8376)
  t271 = (v8501 - v8485)
  t272 = (v8503 + v8511)
  t273 = (v8521 * v8523)
  t274 = (v8485 + v8525)
  t275 = (v8494 - v8529)
  t276 = (v8545 + v8537)
  t277 = (v8525 + v8555)
  t278 = (v8513 - v8559)
  t279 = (v8588 * v8567)
  t280 = (v8594 - v8529)
  t281 = (v8596 - v8555)
  t282 = (v8604 - v8590)
  t283 = (v8612 + v8511)
  t284 = (v8628 * v8523)
  t285 = (v8634 + v8630)
  t286 = (v8630 - v8644)
  t287 = (v8648 + v8656)
  t288 = (v8690 + v8682)
  t289 = (v8692 * v8586)
  t290 = (v8682 - v8700)
  t291 = (v8656 + v8704)
  t292 = (v8755 * v8763)
  t293 = (v8790 - v8590)
  t294 = (v8800 * v8763)
  t295 = (v8555 + v8529)
  t296 = (v8812 + v8590)
  t297 = (v8836 + v8828)
  t298 = (v8838 + v8808)
  t299 = (v8867 * v5821)
  t300 = (v8869 + v8873)
  t301 = (v8873 - v8883)
  t302 = (v8893 + v8885)
  t303 = (v8895 * v8586)
  t304 = (v8907 - v8883)
  t305 = (v8909 - v8903)
  t306 = (v8927 + v8925)
  t307 = (v8883 + v3058)
  t308 = (v8937 + v8903)
  t309 = (v8953 + v8945)
  t310 = (v8929 * v8963)
  t311 = (v8955 + v8965)
  t312 = (v8996 + v8988)
  t313 = (v8988 - v9006)
  t314 = (v9018 + v9010)
  t315 = (v9020 * v8963)
  t316 = (v8875 + v8644)
  t317 = (v9040 + v8700)
  t318 = (v9056 + v9006)
  t319 = (v9064 + v9028)
  t320 = (v9080 + v9072)
  t321 = (v9082 + v7223)
  t322 = extract<63:56>(v2048)
  t323 = extract<55:48>(v2048)
  t324 = extract<47:40>(v2048)
  t325 = extract<39:32>(v2048)
  t326 = extract<31:24>(v2048)
  t327 = extract<23:16>(v2048)
  t328 = extract<15:8>(v2048)
  t329 = extract<63:56>(v2050)
  t330 = extract<55:48>(v2050)
  t331 = extract<47:40>(v2050)
  t332 = extract<39:32>(v2050)
  t333 = extract<31:24>(v2050)
  t334 = extract<23:16>(v2050)
  t335 = extract<15:8>(v2050)
  t336 = extract<63:56>(v2054)
  t337 = extract<55:48>(v2054)
  t338 = extract<47:40>(v2054)
  t339 = extract<39:32>(v2054)
  t340 = extract<31:24>(v2054)
  t341 = extract<23:16>(v2054)
  t342 = extract<15:8>(v2054)
  t343 = extract<63:56>(v2058)
  t344 = extract<55:48>(v2058)
  t345 = extract<47:40>(v2058)
  t346 = extract<39:32>(v2058)
  t347 = extract<31:24>(v2058)
  t348 = extract<23:16>(v2058)
  t349 = extract<15:8>(v2058)
  t350 = extract<63:56>(v2056)
  t351 = extract<55:48>(v2056)
  t352 = extract<47:40>(v2056)
  t353 = extract<39:32>(v2056)
  t354 = extract<31:24>(v2056)
  t355 = extract<23:16>(v2056)
  t356 = extract<15:8>(v2056)
  t357 = extract<63:56>(v2051)
  t358 = extract<55:48>(v2051)
  t359 = extract<47:40>(v2051)
  t360 = extract<39:32>(v2051)
  t361 = extract<31:24>(v2051)
  t362 = extract<23:16>(v2051)
  t363 = extract<15:8>(v2051)
  t364 = extract<63:56>(v2053)
  t365 = extract<55:48>(v2053)
  t366 = extract<47:40>(v2053)
  t367 = extract<39:32>(v2053)
  t368 = extract<31:24>(v2053)
  t369 = extract<23:16>(v2053)
  t370 = extract<15:8>(v2053)
  t371 = extract<63:56>(v2055)
  t372 = extract<55:48>(v2055)
  t373 = extract<47:40>(v2055)
  t374 = extract<39:32>(v2055)
  t375 = extract<31:24>(v2055)
  t376 = extract<23:16>(v2055)
  t377 = extract<15:8>(v2055)
  t378 = extract<63:56>(v2057)
  t379 = extract<55:48>(v2057)
  t380 = extract<47:40>(v2057)
  t381 = extract<39:32>(v2057)
  t382 = extract<31:24>(v2057)
  t383 = extract<23:16>(v2057)
  t384 = extract<15:8>(v2057)
  t385 = extract<63:56>(v2403)
  t386 = extract<55:48>(v2403)
  t387 = extract<47:40>(v2403)
  t388 = extract<39:32>(v2403)
  t389 = extract<31:24>(v2403)
  t390 = extract<23:16>(v2403)
  t391 = extract<15:8>(v2403)
  t392 = extract<63:56>(v2059)
  t393 = extract<55:48>(v2059)
  t394 = extract<47:40>(v2059)
  t395 = extract<39:32>(v2059)
  t396 = extract<31:24>(v2059)
  t397 = extract<23:16>(v2059)
  t398 = extract<15:8>(v2059)
  t399 = extract<63:56>(v2049)
  t400 = extract<55:48>(v2049)
  t401 = extract<47:40>(v2049)
  t402 = extract<39:32>(v2049)
  t403 = extract<31:24>(v2049)
  t404 = extract<23:16>(v2049)
  t405 = extract<15:8>(v2049)
  t406 = extract<63:56>(v2794)
  t407 = extract<55:48>(v2794)
  t408 = extract<47:40>(v2794)
  t409 = extract<39:32>(v2794)
  t410 = extract<31:24>(v2794)
  t411 = extract<23:16>(v2794)
  t412 = extract<15:8>(v2794)
  t413 = extract<63:56>(v3007)
  t414 = extract<55:48>(v3007)
  t415 = extract<47:40>(v3007)
  t416 = extract<39:32>(v3007)
  t417 = extract<31:24>(v3007)
  t418 = extract<23:16>(v3007)
  t419 = extract<15:8>(v3007)
  t420 = extract<63:56>(v3071)
  t421 = extract<55:48>(v3071)
  t422 = extract<47:40>(v3071)
  t423 = extract<39:32>(v3071)
  t424 = extract<31:24>(v3071)
  t425 = extract<23:16>(v3071)
  t426 = extract<15:8>(v3071)
  t427 = extract<63:56>(v3084)
  t428 = extract<55:48>(v3084)
  t429 = extract<47:40>(v3084)
  t430 = extract<39:32>(v3084)
  t431 = extract<31:24>(v3084)
  t432 = extract<23:16>(v3084)
  t433 = extract<15:8>(v3084)
  t434 = extract<63:56>(v3110)
  t435 = extract<55:48>(v3110)
  t436 = extract<47:40>(v3110)
  t437 = extract<39:32>(v3110)
  t438 = extract<31:24>(v3110)
  t439 = extract<23:16>(v3110)
  t440 = extract<15:8>(v3110)
  t441 = extract<63:56>(v3123)
  t442 = extract<55:48>(v3123)
  t443 = extract<47:40>(v3123)
  t444 = extract<39:32>(v3123)
  t445 = extract<31:24>(v3123)
  t446 = extract<23:16>(v3123)
  t447 = extract<15:8>(v3123)
  t448 = extract<63:56>(v3149)
  t449 = extract<55:48>(v3149)
  t450 = extract<47:40>(v3149)
  t451 = extract<39:32>(v3149)
  t452 = extract<31:24>(v3149)
  t453 = extract<23:16>(v3149)
  t454 = extract<15:8>(v3149)
  t455 = extract<63:56>(v3175)
  t456 = extract<55:48>(v3175)
  t457 = extract<47:40>(v3175)
  t458 = extract<39:32>(v3175)
  t459 = extract<31:24>(v3175)
  t460 = extract<23:16>(v3175)
  t461 = extract<15:8>(v3175)
  t462 = extract<63:56>(v3188)
  t463 = extract<55:48>(v3188)
  t464 = extract<47:40>(v3188)
  t465 = extract<39:32>(v3188)
  t466 = extract<31:24>(v3188)
  t467 = extract<23:16>(v3188)
  t468 = extract<15:8>(v3188)
  t469 = extract<63:56>(v3201)
  t470 = extract<55:48>(v3201)
  t471 = extract<47:40>(v3201)
  t472 = extract<39:32>(v3201)
  t473 = extract<31:24>(v3201)
  t474 = extract<23:16>(v3201)
  t475 = extract<15:8>(v3201)
  t476 = extract<63:56>(v4353)
  t477 = extract<55:48>(v4353)
  t478 = extract<47:40>(v4353)
  t479 = extract<39:32>(v4353)
  t480 = extract<31:24>(v4353)
  t481 = extract<23:16>(v4353)
  t482 = extract<15:8>(v4353)
  t483 = extract<63:56>(v5704)
  t484 = extract<55:48>(v5704)
  t485 = extract<47:40>(v5704)
  t486 = extract<39:32>(v5704)
  t487 = extract<31:24>(v5704)
  t488 = extract<23:16>(v5704)
  t489 = extract<15:8>(v5704)
  t490 = (v5799 - v5806)
  t491 = (extract<31:0>(v5818) & extract<31:0>(v5746))
  t492 = extract<63:56>(v5821)
  t493 = extract<55:48>(v5821)
  t494 = extract<47:40>(v5821)
  t495 = extract<39:32>(v5821)
  t496 = extract<31:24>(v5820)
  t497 = extract<23:16>(v5820)
  t498 = extract<15:8>(v5820)
  t499 = extract<63:56>(v6162)
  t500 = extract<55:48>(v6162)
  t501 = extract<47:40>(v6162)
  t502 = extract<39:32>(v6162)
  t503 = extract<31:24>(v6162)
  t504 = extract<23:16>(v6162)
  t505 = extract<15:8>(v6162)
  t506 = extract<63:56>(v6285)
  t507 = extract<55:48>(v6285)
  t508 = extract<47:40>(v6285)
  t509 = extract<39:32>(v6285)
  t510 = extract<31:24>(v6285)
  t511 = extract<23:16>(v6285)
  t512 = extract<15:8>(v6285)
  t513 = (extract<31:0>(v6583) & 0x1)
  t514 = (v7031 - v7038)
  t515 = (((v6969 == 1) ? 0x1 : 0x0) & 0x1)
  t516 = zext<?>(v7052)
  t517 = (extract<31:0>(v7050) & v7053)
  t518 = extract<63:56>(v7115)
  t519 = extract<55:48>(v7115)
  t520 = extract<47:40>(v7115)
  t521 = extract<39:32>(v7115)
  t522 = extract<31:24>(v7115)
  t523 = extract<23:16>(v7115)
  t524 = extract<15:8>(v7115)
  t525 = extract<63:56>(v7223)
  t526 = extract<55:48>(v7223)
  t527 = extract<47:40>(v7223)
  t528 = extract<39:32>(v7223)
  t529 = extract<31:24>(v7223)
  t530 = extract<23:16>(v7223)
  t531 = extract<15:8>(v7223)
  t532 = (extract<31:0>(v7302) & 0x60fdf4)
  t533 = (v7284 - v7277)
  t534 = (extract<31:0>(v7332) | v7309)
  t535 = (v7277 - v7242)
  t536 = (extract<31:0>(v7293) + zext<?>(v7344))
  t537 = (v7350 - v7334)
  t538 = (v7359 + 0x307efa)
  t539 = extract<63:56>(v6675)
  t540 = extract<55:48>(v6675)
  t541 = extract<47:40>(v6675)
  t542 = extract<39:32>(v6675)
  t543 = extract<31:24>(v6653)
  t544 = extract<23:16>(v6653)
  t545 = extract<15:8>(v6653)
  t546 = extract<63:56>(v7057)
  t547 = extract<55:48>(v7057)
  t548 = extract<47:40>(v7057)
  t549 = extract<39:32>(v7057)
  t550 = extract<31:24>(v7056)
  t551 = extract<23:16>(v7056)
  t552 = extract<15:8>(v7056)
  t553 = extract<63:56>(v7715)
  t554 = extract<55:48>(v7715)
  t555 = extract<47:40>(v7715)
  t556 = extract<39:32>(v7715)
  t557 = extract<31:24>(v7715)
  t558 = extract<23:16>(v7715)
  t559 = extract<15:8>(v7715)
  t560 = extract<31:0>(v7758)
  t561 = extract<63:56>(v7882)
  t562 = extract<55:48>(v7882)
  t563 = extract<47:40>(v7882)
  t564 = extract<39:32>(v7882)
  t565 = extract<31:24>(v7882)
  t566 = extract<23:16>(v7882)
  t567 = extract<15:8>(v7882)
  t568 = extract<63:56>(v7904)
  t569 = extract<55:48>(v7904)
  t570 = extract<47:40>(v7904)
  t571 = extract<39:32>(v7904)
  t572 = extract<31:24>(v7904)
  t573 = extract<23:16>(v7904)
  t574 = extract<15:8>(v7904)
  t575 = extract<31:0>(v7923)
  t576 = (v7925 | extract<31:0>(v7244))
  t577 = extract<31:0>((v7530 + v7244))
  t578 = (v7936 - v7928)
  t579 = extract<31:0>(v7244)
  t580 = (v7950 & 0xffffff)
  t581 = (v7936 & 0xffffff)
  t582 = (v7941 & 0xffffff)
  t583 = extract<31:0>(v7981)
  t584 = (v7988 & 0xffffff)
  t585 = extract<31:0>((v8003 + v7981))
  t586 = (extract<31:0>(v7981) | extract<31:0>(v8003))
  t587 = (v7955 - v7963)
  t588 = (v7971 - v7963)
  t589 = (v8010 + extract<31:0>(v8036))
  t590 = (v8055 & 0xffffff)
  t591 = (v8055 - v8013)
  t592 = (v8074 - extract<31:0>(v8053))
  t593 = (0xffffff & v8083)
  t594 = extract<31:0>(v8123)
  t595 = (v8130 | extract<31:0>(v8116))
  t596 = (v7991 - v8066)
  t597 = (extract<31:0>(v8003) + extract<31:0>(v8036))
  t598 = (v8175 & 0xffffff)
  t599 = (extract<31:0>(v8198) & extract<31:0>(v8036))
  t600 = (v8200 | extract<31:0>(v8156))
  t601 = (v8092 - v8066)
  t602 = extract<63:56>(v8233)
  t603 = extract<55:48>(v8233)
  t604 = extract<47:40>(v8233)
  t605 = extract<39:32>(v8233)
  t606 = extract<31:24>(v8233)
  t607 = extract<23:16>(v8233)
  t608 = extract<15:8>(v8233)
  t609 = extract<63:56>(v8246)
  t610 = extract<55:48>(v8246)
  t611 = extract<47:40>(v8246)
  t612 = extract<39:32>(v8246)
  t613 = extract<31:24>(v8246)
  t614 = extract<23:16>(v8246)
  t615 = extract<15:8>(v8246)
  t616 = extract<63:56>(v8259)
  t617 = extract<55:48>(v8259)
  t618 = extract<47:40>(v8259)
  t619 = extract<39:32>(v8259)
  t620 = extract<31:24>(v8259)
  t621 = extract<23:16>(v8259)
  t622 = extract<15:8>(v8259)
  t623 = (v8013 + extract<31:0>(v8053))
  t624 = -(v8274)
  t625 = (v8283 & 0xffffff)
  t626 = (extract<31:0>(v8306) & extract<31:0>(v8053))
  t627 = (v8308 | extract<31:0>(v8272))
  t628 = (v8316 + v8133)
  t629 = (extract<31:0>(v8123) + extract<31:0>(v8116))
  t630 = (v8333 + v8208)
  t631 = (v8342 - v8324)
  t632 = extract<63:56>(v8429)
  t633 = extract<55:48>(v8429)
  t634 = extract<47:40>(v8429)
  t635 = extract<39:32>(v8429)
  t636 = extract<31:24>(v8429)
  t637 = extract<23:16>(v8429)
  t638 = extract<15:8>(v8429)
  t639 = extract<63:56>(v8462)
  t640 = extract<55:48>(v8462)
  t641 = extract<47:40>(v8462)
  t642 = extract<39:32>(v8462)
  t643 = extract<31:24>(v8462)
  t644 = extract<23:16>(v8462)
  t645 = extract<15:8>(v8462)
  t646 = extract<63:56>(v8567)
  t647 = extract<55:48>(v8567)
  t648 = extract<47:40>(v8567)
  t649 = extract<39:32>(v8567)
  t650 = extract<31:24>(v8567)
  t651 = extract<23:16>(v8567)
  t652 = extract<15:8>(v8567)
  t653 = extract<63:56>(v8769)
  t654 = extract<55:48>(v8769)
  t655 = extract<47:40>(v8769)
  t656 = extract<39:32>(v8769)
  t657 = extract<31:24>(v8769)
  t658 = extract<23:16>(v8769)
  t659 = extract<15:8>(v8769)
  t660 = extract<63:56>(v8846)
  t661 = extract<55:48>(v8846)
  t662 = extract<47:40>(v8846)
  t663 = extract<39:32>(v8846)
  t664 = extract<31:24>(v8846)
  t665 = extract<23:16>(v8846)
  t666 = extract<15:8>(v8846)
  t667 = extract<63:56>(v8969)
  t668 = extract<55:48>(v8969)
  t669 = extract<47:40>(v8969)
  t670 = extract<39:32>(v8969)
  t671 = extract<31:24>(v8969)
  t672 = extract<23:16>(v8969)
  t673 = extract<15:8>(v8969)
  t674 = extract<7:0>(v9158)
  t675 = (0x2 * extract<7:0>(v9158))
  t676 = (0x3 * extract<7:0>(v9158))
  t677 = (0x4 * extract<7:0>(v9158))
  t678 = (0x5 * extract<7:0>(v9158))
  t679 = (0x6 * extract<7:0>(v9158))
  t680 = (0x7 * extract<7:0>(v9158))
  t681 = (0x8 * extract<7:0>(v9158))
  t682 = (0x9 * extract<7:0>(v9158))
  t683 = (0xa * extract<7:0>(v9158))
  t684 = (0xb * extract<7:0>(v9158))
  t685 = (0xc * extract<7:0>(v9158))
  t686 = (0xd * extract<7:0>(v9158))
  t687 = (0xe * extract<7:0>(v9158))
  t688 = (0xf * extract<7:0>(v9158))
  t689 = (0x10 * extract<7:0>(v9158))
  t690 = (0x11 * extract<7:0>(v9158))
  t691 = (0x12 * extract<7:0>(v9158))
  t692 = (0x13 * extract<7:0>(v9158))
  t693 = (0x14 * extract<7:0>(v9158))
  t694 = (0x15 * extract<7:0>(v9158))
  t695 = (0x16 * extract<7:0>(v9158))
  t696 = (0x17 * extract<7:0>(v9158))
  t697 = (0x18 * extract<7:0>(v9158))
  t698 = (0x19 * extract<7:0>(v9158))
  t699 = (0x1a * extract<7:0>(v9158))
  t700 = (0x1b * extract<7:0>(v9158))
  t701 = (0x1c * extract<7:0>(v9158))
  t702 = (0x1d * extract<7:0>(v9158))
  t703 = (0x1e * extract<7:0>(v9158))
  t704 = (0x1f * extract<7:0>(v9158))
  t705 = (0x20 * extract<7:0>(v9158))
  t706 = (0x21 * extract<7:0>(v9158))
  t707 = (0x22 * extract<7:0>(v9158))
  t708 = (0x23 * extract<7:0>(v9158))
  t709 = (0x24 * extract<7:0>(v9158))
  t710 = (0x25 * extract<7:0>(v9158))
  t711 = (0x26 * extract<7:0>(v9158))
  t712 = (0x27 * extract<7:0>(v9158))
  t713 = (0x28 * extract<7:0>(v9158))
  t714 = (0x29 * extract<7:0>(v9158))
  t715 = (0x2a * extract<7:0>(v9158))
  t716 = (0x2b * extract<7:0>(v9158))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x140134456: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1426e5de9: mov rbp, rsp
    rbp = v2770;

    // 0x1426e5df3: mov r9, qword ptr [r12 + 0xc0]
    r9 = v2390;

    // 0x1426e5dfb: mov rdi, qword ptr [r12 + 0x150]
    rdi = v2403;

    // 0x1426e5e07: mov r10, qword ptr [r12 + 0x198]
    r10 = v2731;

    // 0x1426e5e23: mov rcx, rsi
    rcx = v2818;

    // 0x1426e5e26: mov r11, rsi
    r11 = v2818;

    // 0x1426e5e4e: mov r8, rdx
    r8 = v2867;

    // 0x1426e5e7d: mov r13, rdx
    r13 = v2929;

    // 0x1426e5e94: mov rbx, r9
    rbx = v2792;

    // 0x1426e5e9e: mov r9, rcx
    r9 = v2967;

    // 0x1426e5ebf: add rcx, rdi
    rcx = t1;

    // 0x1426e5ec2: add rcx, rax
    rcx = t2;

    // 0x1426e5ec5: mov rdx, rcx
    rdx = v3007;

    // 0x1426e5ee6: or r13, r8
    r13 = v2869;

    // 0x1426e5ee9: imul rsi, r13
    rsi = v2842;

    // 0x1426e5eed: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x1426e5ef8: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x1426e5f04: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x1426e5f19: mov rax, qword ptr [r12 + 0x50]
    rax = v2054;

    // 0x1426e5f25: mov rax, qword ptr [r12 + 0x88]
    rax = v2058;

    // 0x1426e5f31: mov rax, qword ptr [r12 + 0xa8]
    rax = v2315;

    // 0x1426e5f3d: mov rax, qword ptr [r12 + 0xe8]
    rax = v2051;

    // 0x1426e5f4c: mov rax, qword ptr [r12 + 0xf0]
    rax = v2406;

    // 0x1426e5f5b: mov rax, qword ptr [r12 + 0x100]
    rax = v2055;

    // 0x1426e5f6a: mov rax, qword ptr [r12 + 0x158]
    rax = v2059;

    // 0x1426e5f79: mov rax, qword ptr [r12 + 0x170]
    rax = v2049;

    // 0x1426e5f93: mov rsi, r11
    rsi = v2822;

    // 0x1426e5f96: sub rsi, rax
    rsi = v3227;

    // 0x1426e5f99: imul rsi, r13
    rsi = v3229;

    // 0x1426e5fa8: mov r8, rdx
    r8 = v3015;

    // 0x1426e5fab: sub r8, rsi
    r8 = t3;

    // 0x1426e5fc2: mov r9, rdi
    r9 = v3241;

    // 0x1426e5fc9: mov r15, rcx
    r15 = v3255;

    // 0x1426e6029: mov rcx, rdx
    rcx = v3348;

    // 0x1426e603c: mov r9, rcx
    r9 = v3457;

    // 0x1426e603f: mov r14, rcx
    r14 = v3457;

    // 0x1426e6049: mov rcx, r9
    rcx = v3477;

    // 0x1426e6050: mov rax, r9
    rax = v3477;

    // 0x1426e6067: mov r11, r14
    r11 = v3468;

    // 0x1426e6071: mov rcx, r11
    rcx = v3524;

    // 0x1426e6078: mov rbx, r11
    rbx = v3524;

    // 0x1426e6090: mov rdx, rax
    rdx = v3553;

    // 0x1426e60b6: mov r11, r14
    r11 = v3468;

    // 0x1426e60c0: mov rcx, r11
    rcx = v3617;

    // 0x1426e60c7: mov rbx, r11
    rbx = v3617;

    // 0x1426e610b: mov r11, r14
    r11 = v3468;

    // 0x1426e6115: mov rcx, r11
    rcx = v3731;

    // 0x1426e611c: mov rbx, r11
    rbx = v3731;

    // 0x1426e615c: mov rbx, r14
    rbx = v3468;

    // 0x1426e6166: mov rcx, rbx
    rcx = v3839;

    // 0x1426e616d: mov r9, rbx
    r9 = v3839;

    // 0x1426e618a: mov r11, r14
    r11 = v3468;

    // 0x1426e6194: mov rcx, r11
    rcx = v3897;

    // 0x1426e619b: mov rbx, r11
    rbx = v3897;

    // 0x1426e61a2: shr rbx, cl
    rbx = v3912;

    // 0x1426e61db: sub rcx, r8
    rcx = v3969;

    // 0x1426e61de: add r8, rsi
    r8 = v3243;

    // 0x1426e61e1: imul rcx, r13
    rcx = v3988;

    // 0x1426e61e5: mov rax, qword ptr [rbp - 0x48]
    rax = v2792;

    // 0x1426e6202: mov r12, rax
    r12 = v4008;

    // 0x1426e620f: mov r11, rdi
    r11 = v3955;

    // 0x1426e622e: mov r12, rax
    r12 = v4008;

    // 0x1426e628b: mov rdi, qword ptr [rbp - 0x28]
    rdi = v2794;

    // 0x1426e628f: sub rdi, rsi
    rdi = t4;

    // 0x1426e6292: add rdi, rcx
    rdi = t5;

    // 0x1426e629f: add rcx, rdi
    rcx = t6;

    // 0x1426e62a6: mov rbx, qword ptr [rbp - 0x10]
    rbx = v3969;

    // 0x1426e62aa: mov rdi, rbx
    rdi = v4280;

    // 0x1426e62ad: sub rdi, rcx
    rdi = v4282;

    // 0x1426e62b0: add rcx, rsi
    rcx = v3243;

    // 0x1426e62b3: imul rdi, r13
    rdi = v4284;

    // 0x1426e62b7: mov r8, qword ptr [rbp - 0xd0]
    r8 = v3214;

    // 0x1426e62c2: mov rcx, r8
    rcx = v4304;

    // 0x1426e62cc: mov rdi, rbx
    rdi = v4280;

    // 0x1426e62cf: sub rdi, rcx
    rdi = v4331;

    // 0x1426e62d2: add rcx, rsi
    rcx = v3243;

    // 0x1426e62d5: imul rdi, r13
    rdi = v4333;

    // 0x1426e62d9: mov r14, qword ptr [rbp - 0x80]
    r14 = v3007;

    // 0x1426e62ee: mov rdi, rax
    rdi = v4008;

    // 0x1426e6304: mov r11, rax
    r11 = v4395;

    // 0x1426e6324: mov r9, qword ptr [rbp - 0x88]
    r9 = v2967;

    // 0x1426e632e: mov rax, rdx
    rax = v3868;

    // 0x1426e6335: mov rcx, rbx
    rcx = v4280;

    // 0x1426e6338: mov rdi, rbx
    rdi = v4280;

    // 0x1426e633b: sub rdi, r9
    rdi = v4450;

    // 0x1426e633e: mov rbx, r9
    rbx = v4444;

    // 0x1426e6341: imul rdi, r13
    rdi = v4452;

    // 0x1426e6349: mov rdx, rcx
    rdx = v4448;

    // 0x1426e634c: sub rdx, r11
    rdx = v4470;

    // 0x1426e634f: imul rdx, r13
    rdx = v4472;

    // 0x1426e635b: mov r9, rax
    r9 = v4442;

    // 0x1426e6362: sub rcx, r8
    rcx = v4448;

    // 0x1426e6365: imul rcx, r13
    rcx = v4512;

    // 0x1426e636d: add rbx, rsi
    rbx = v3243;

    // 0x1426e6370: add r11, rsi
    r11 = v3243;

    // 0x1426e6377: add r8, rsi
    r8 = v3243;

    // 0x1426e63ae: mov r8, rax
    r8 = v4621;

    // 0x1426e63df: mov r11, qword ptr [rbp - 0x38]
    r11 = v3136;

    // 0x1426e63e3: mov rdi, r11
    rdi = v4672;

    // 0x1426e63f9: imul rax, r8
    rax = v4655;

    // 0x1426e63fd: mov rdi, r8
    rdi = v4623;

    // 0x1426e6421: add rcx, rdx
    rcx = v4745;

    // 0x1426e6424: mov r8, qword ptr [rbp - 0x20]
    r8 = v2899;

    // 0x1426e6428: imul rcx, r8
    rcx = v4757;

    // 0x1426e6452: imul rsi, qword ptr [rbp - 0x18]
    rsi = v4798;

    // 0x1426e648f: imul r9, rdi
    r9 = v4884;

    // 0x1426e64b3: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v3162;

    // 0x1426e64ba: mov rcx, rsi
    rcx = v4931;

    // 0x1426e64cb: mov rax, rcx
    rax = v4935;

    // 0x1426e64d1: mov rdi, rax
    rdi = v4946;

    // 0x1426e64dc: imul r12, r8
    r12 = v4923;

    // 0x1426e64fa: mov r14, rdx
    r14 = v4981;

    // 0x1426e64fd: mov rdx, rax
    rdx = v4980;

    // 0x1426e6500: add rdx, rdi
    rdx = v4951;

    // 0x1426e652c: mov rsi, rdx
    rsi = v4989;

    // 0x1426e6533: mov rdi, rdx
    rdi = v4989;

    // 0x1426e6576: mov rax, rdx
    rax = v4989;

    // 0x1426e65f5: mov rax, rdx
    rax = v5379;

    // 0x1426e6615: imul rcx, qword ptr [rbp - 0x18]
    rcx = v5425;

    // 0x1426e662e: mov r10, qword ptr [rbp - 0x30]
    r10 = v3123;

    // 0x1426e6632: mov rsi, r10
    rsi = v5468;

    // 0x1426e6635: xor rsi, rdx
    rsi = t7;

    // 0x1426e6638: imul rsi, rdx
    rsi = t8;

    // 0x1426e663c: mov rcx, rsi
    rcx = v5479;

    // 0x1426e663f: shr rcx, 0x3c
    rcx = t9;

    // 0x1426e6643: mov r9, rsi
    r9 = v5479;

    // 0x1426e6646: shr r9, 0x20
    r9 = t10;

    // 0x1426e664a: shr r9, cl
    r9 = t11;

    // 0x1426e6657: mov r8, r10
    r8 = v5468;

    // 0x1426e665a: xor r8, rdi
    r8 = t12;

    // 0x1426e665d: imul r8, rdi
    r8 = t13;

    // 0x1426e6661: mov rcx, r8
    rcx = v5519;

    // 0x1426e6664: shr rcx, 0x3c
    rcx = t14;

    // 0x1426e6668: mov rax, r8
    rax = v5519;

    // 0x1426e666b: shr rax, 0x20
    rax = t15;

    // 0x1426e666f: shr rax, cl
    rax = t16;

    // 0x1426e6672: xor r9, rsi
    r9 = t17;

    // 0x1426e6675: imul r9, rdx
    r9 = t18;

    // 0x1426e6679: xor rax, r8
    rax = t19;

    // 0x1426e667c: imul rax, rdi
    rax = t20;

    // 0x1426e668a: mov rdi, r10
    rdi = v5468;

    // 0x1426e668d: xor rdi, rsi
    rdi = t21;

    // 0x1426e6690: imul rdi, rsi
    rdi = t22;

    // 0x1426e6694: mov rcx, rdi
    rcx = v5581;

    // 0x1426e6697: shr rcx, 0x3c
    rcx = t23;

    // 0x1426e669b: mov rdx, rdi
    rdx = v5581;

    // 0x1426e669e: shr rdx, 0x20
    rdx = t24;

    // 0x1426e66a2: shr rdx, cl
    rdx = t25;

    // 0x1426e66a5: xor rdx, rdi
    rdx = t26;

    // 0x1426e66a8: imul rdx, rsi
    rdx = t27;

    // 0x1426e66ac: xor rdx, rax
    rdx = t28;

    // 0x1426e66b9: mov rdi, r10
    rdi = v5468;

    // 0x1426e66bc: xor rdi, rsi
    rdi = t29;

    // 0x1426e66bf: imul rdi, rsi
    rdi = t30;

    // 0x1426e66c3: mov rcx, rdi
    rcx = v5639;

    // 0x1426e66c6: shr rcx, 0x3c
    rcx = t31;

    // 0x1426e66ca: mov r8, rdi
    r8 = v5639;

    // 0x1426e66cd: shr r8, 0x20
    r8 = t32;

    // 0x1426e66d1: shr r8, cl
    r8 = t33;

    // 0x1426e66de: xor rcx, rdx
    rcx = t34;

    // 0x1426e66e1: xor r8, rdi
    r8 = t35;

    // 0x1426e66e4: imul r8, rsi
    r8 = t36;

    // 0x1426e66e8: xor r8, rax
    r8 = t37;

    // 0x1426e66f5: xor rdi, r8
    rdi = t38;

    // 0x1426e66f8: xor r9, rax
    r9 = t39;

    // 0x1426e670c: add rsi, r9
    rsi = t40;

    // 0x1426e6711: or rdi, rcx
    rdi = t41;

    // 0x1426e6714: sete dl
    rdx = t42;

    // 0x1426e6721: mov r9, r10
    r9 = v5468;

    // 0x1426e6724: xor r9, rdi
    r9 = t43;

    // 0x1426e6727: imul r9, rdi
    r9 = t44;

    // 0x1426e672b: mov rcx, r9
    rcx = v5759;

    // 0x1426e672e: shr rcx, 0x3c
    rcx = t45;

    // 0x1426e6732: mov r8, r9
    r8 = v5759;

    // 0x1426e6735: shr r8, 0x20
    r8 = t46;

    // 0x1426e6739: shr r8, cl
    r8 = t47;

    // 0x1426e673c: xor r8, r9
    r8 = t48;

    // 0x1426e673f: imul r8, rdi
    r8 = t49;

    // 0x1426e6743: xor r8, rax
    r8 = t50;

    // 0x1426e6758: sete al
    rax = t51;

    // 0x1426e675b: and eax, edx
    rax = t52;

    // 0x1426e675d: mov r11, rax
    r11 = v5821;

    // 0x1426e676e: mov r10, qword ptr [rbp - 0x68]
    r10 = v3097;

    // 0x1426e6772: mov rax, r10
    rax = v5843;

    // 0x1426e677c: mov rcx, rax
    rcx = v5854;

    // 0x1426e6783: mov rdx, rax
    rdx = v5854;

    // 0x1426e679a: mov r9, r10
    r9 = v5843;

    // 0x1426e67a4: mov rcx, r9
    rcx = v5901;

    // 0x1426e67ab: mov rax, r9
    rax = v5901;

    // 0x1426e67cd: mov r8, r10
    r8 = v5843;

    // 0x1426e67d7: mov rcx, r8
    rcx = v5963;

    // 0x1426e67de: mov r9, r8
    r9 = v5963;

    // 0x1426e6819: mov r8, r10
    r8 = v5843;

    // 0x1426e6823: mov rcx, r8
    rcx = v6046;

    // 0x1426e682a: mov r9, r8
    r9 = v6046;

    // 0x1426e684b: imul rsi, r11
    rsi = t53;

    // 0x1426e684f: mov r11, qword ptr [rbp - 0xe0]
    r11 = v4623;

    // 0x1426e6869: sub r15, rsi
    r15 = t54;

    // 0x1426e6873: imul r15, rdi
    r15 = v6119;

    // 0x1426e687c: mov rcx, qword ptr [rbp - 0x58]
    rcx = v4480;

    // 0x1426e6880: mov rdx, qword ptr [rbp - 0x50]
    rdx = v4543;

    // 0x1426e6884: mov rcx, qword ptr [rcx + rdx]
    rcx = v4353;

    // 0x1426e6890: mov r9, rdi
    r9 = v6175;

    // 0x1426e68a1: mov r8, r10
    r8 = v5843;

    // 0x1426e68ab: mov rcx, r8
    rcx = v6194;

    // 0x1426e68b2: mov rdx, r8
    rdx = v6194;

    // 0x1426e68bc: mov rcx, qword ptr [rbp - 0x10]
    rcx = v4520;

    // 0x1426e68c0: mov r10, qword ptr [rbp - 0x60]
    r10 = v4562;

    // 0x1426e68c4: mov rcx, qword ptr [rcx + r10]
    rcx = v4353;

    // 0x1426e68cb: mov r10, r9
    r10 = v6229;

    // 0x1426e68dc: add r15, rsi
    r15 = t55;

    // 0x1426e68df: sub rdx, r15
    rdx = t56;

    // 0x1426e68ec: mov r8, rcx
    r8 = v6227;

    // 0x1426e68ef: mov rdi, rcx
    rdi = v6227;

    // 0x1426e68f2: xor rdi, rsi
    rdi = t57;

    // 0x1426e68f5: imul rdi, rsi
    rdi = t58;

    // 0x1426e68f9: mov rcx, rdi
    rcx = v6296;

    // 0x1426e68fc: shr rcx, 0x3c
    rcx = t59;

    // 0x1426e6900: mov rax, rdi
    rax = v6296;

    // 0x1426e6903: shr rax, 0x20
    rax = t60;

    // 0x1426e6907: shr rax, cl
    rax = t61;

    // 0x1426e6914: add r13, rdx
    r13 = t62;

    // 0x1426e6917: xor rax, rdi
    rax = t63;

    // 0x1426e691a: imul rax, rsi
    rax = t64;

    // 0x1426e6928: mov rsi, r8
    rsi = v6285;

    // 0x1426e692b: mov r9, r8
    r9 = v6285;

    // 0x1426e692e: xor rsi, rdx
    rsi = t65;

    // 0x1426e6931: imul rsi, rdx
    rsi = t66;

    // 0x1426e6935: mov rcx, rsi
    rcx = v6359;

    // 0x1426e6938: shr rcx, 0x3c
    rcx = t67;

    // 0x1426e693c: mov rdi, rsi
    rdi = v6359;

    // 0x1426e693f: shr rdi, 0x20
    rdi = t68;

    // 0x1426e6943: shr rdi, cl
    rdi = t69;

    // 0x1426e6946: xor rdi, rsi
    rdi = t70;

    // 0x1426e6949: imul rdi, rdx
    rdi = t71;

    // 0x1426e694d: xor rdi, rax
    rdi = t72;

    // 0x1426e695a: xor rdx, rdi
    rdx = t73;

    // 0x1426e696b: xor r8, rdi
    r8 = t74;

    // 0x1426e696e: imul r8, rdi
    r8 = t75;

    // 0x1426e6972: mov rcx, r8
    rcx = v6435;

    // 0x1426e6975: shr rcx, 0x3c
    rcx = t76;

    // 0x1426e6979: mov rsi, r8
    rsi = v6435;

    // 0x1426e697c: shr rsi, 0x20
    rsi = t77;

    // 0x1426e6980: shr rsi, cl
    rsi = t78;

    // 0x1426e6983: xor rsi, r8
    rsi = t79;

    // 0x1426e6986: imul rsi, rdi
    rsi = t80;

    // 0x1426e698a: xor rsi, rax
    rsi = t81;

    // 0x1426e6997: mov r8, r9
    r8 = v6350;

    // 0x1426e699a: xor r8, rdi
    r8 = t82;

    // 0x1426e699d: imul r8, rdi
    r8 = t83;

    // 0x1426e69a1: mov rcx, r8
    rcx = v6493;

    // 0x1426e69a4: shr rcx, 0x3c
    rcx = t84;

    // 0x1426e69a8: mov r9, r8
    r9 = v6493;

    // 0x1426e69ab: shr r9, 0x20
    r9 = t85;

    // 0x1426e69af: shr r9, cl
    r9 = t86;

    // 0x1426e69bc: xor rcx, rsi
    rcx = t87;

    // 0x1426e69bf: or rcx, rdx
    rcx = t88;

    // 0x1426e69c2: xor r9, r8
    r9 = t89;

    // 0x1426e69c5: imul r9, rdi
    r9 = t90;

    // 0x1426e69c9: xor r9, rax
    r9 = t91;

    // 0x1426e69d6: xor rax, r9
    rax = t92;

    // 0x1426e69df: or rax, rcx
    rax = t93;

    // 0x1426e69e2: setne dil
    rdi = t94;

    // 0x1426e69e6: add r13, r15
    r13 = v6267;

    // 0x1426e69f3: mov rsi, qword ptr [rbp - 0x70]
    rsi = v3468;

    // 0x1426e69fe: mov rcx, rsi
    rcx = v6604;

    // 0x1426e6a05: mov rdx, rsi
    rdx = v6604;

    // 0x1426e6a1a: mov rsi, qword ptr [rbp - 0x20]
    rsi = v2899;

    // 0x1426e6a1e: and edi, esi
    rdi = t95;

    // 0x1426e6a2a: sub r9, r13
    r9 = t96;

    // 0x1426e6a2d: imul r9, rdi
    r9 = t97;

    // 0x1426e6a31: mov r15, rdi
    r15 = v6654;

    // 0x1426e6a34: lea rax, [r9 + r13]
    rax = t98;

    // 0x1426e6a38: sub rdx, rax
    rdx = t99;

    // 0x1426e6a45: add r10, rdx
    r10 = t100;

    // 0x1426e6a48: mov rcx, qword ptr [rbp - 0x40]
    rcx = v4442;

    // 0x1426e6a52: neg rax
    rax = t101;

    // 0x1426e6a59: sub rax, r10
    rax = v6717;

    // 0x1426e6a66: add r12, rax
    r12 = t102;

    // 0x1426e6a73: mov rbx, qword ptr [rbp - 0x90]
    rbx = v3188;

    // 0x1426e6a7a: mov rdi, rbx
    rdi = v6749;

    // 0x1426e6a7d: xor rdi, rsi
    rdi = t103;

    // 0x1426e6a80: imul rdi, rsi
    rdi = t104;

    // 0x1426e6a84: mov rcx, rdi
    rcx = v6760;

    // 0x1426e6a87: shr rcx, 0x3c
    rcx = t105;

    // 0x1426e6a8b: mov rdx, rdi
    rdx = v6760;

    // 0x1426e6a8e: shr rdx, 0x20
    rdx = t106;

    // 0x1426e6a92: shr rdx, cl
    rdx = t107;

    // 0x1426e6a9f: mov r11, rbx
    r11 = v6749;

    // 0x1426e6aa2: xor r11, r8
    r11 = t108;

    // 0x1426e6aa5: imul r11, r8
    r11 = t109;

    // 0x1426e6aa9: mov rcx, r11
    rcx = v6800;

    // 0x1426e6aac: shr rcx, 0x3c
    rcx = t110;

    // 0x1426e6ab0: mov rax, r11
    rax = v6800;

    // 0x1426e6ab3: shr rax, 0x20
    rax = t111;

    // 0x1426e6ab7: shr rax, cl
    rax = t112;

    // 0x1426e6aba: xor rdx, rdi
    rdx = t113;

    // 0x1426e6abd: imul rdx, rsi
    rdx = t114;

    // 0x1426e6ac1: xor rax, r11
    rax = t115;

    // 0x1426e6ac4: imul rax, r8
    rax = t116;

    // 0x1426e6ac8: xor rdx, rax
    rdx = t117;

    // 0x1426e6ad5: xor rsi, rdx
    rsi = t118;

    // 0x1426e6ae2: mov rdi, rbx
    rdi = v6749;

    // 0x1426e6ae5: xor rdi, rdx
    rdi = t119;

    // 0x1426e6ae8: imul rdi, rdx
    rdi = t120;

    // 0x1426e6aec: mov rcx, rdi
    rcx = v6878;

    // 0x1426e6aef: shr rcx, 0x3c
    rcx = t121;

    // 0x1426e6af3: mov r8, rdi
    r8 = v6878;

    // 0x1426e6af6: shr r8, 0x20
    r8 = t122;

    // 0x1426e6afa: shr r8, cl
    r8 = t123;

    // 0x1426e6afd: xor r8, rdi
    r8 = t124;

    // 0x1426e6b00: imul r8, rdx
    r8 = t125;

    // 0x1426e6b04: xor r8, rax
    r8 = t126;

    // 0x1426e6b11: xor rcx, r8
    rcx = t127;

    // 0x1426e6b14: mov r11, qword ptr [rbp - 0xa0]
    r11 = v2807;

    // 0x1426e6b1e: mov rdi, qword ptr [rbp - 0x18]
    rdi = v2867;

    // 0x1426e6b2c: imul r12, rdx
    r12 = v6739;

    // 0x1426e6b30: or rcx, rsi
    rcx = t128;

    // 0x1426e6b33: sete dl
    rdx = t129;

    // 0x1426e6b36: and dl, dil
    rdx = t130;

    // 0x1426e6b43: mov rdi, rbx
    rdi = v6749;

    // 0x1426e6b46: xor rdi, rsi
    rdi = t131;

    // 0x1426e6b49: imul rdi, rsi
    rdi = t132;

    // 0x1426e6b4d: mov rcx, rdi
    rcx = v6991;

    // 0x1426e6b50: shr rcx, 0x3c
    rcx = t133;

    // 0x1426e6b54: mov r8, rdi
    r8 = v6991;

    // 0x1426e6b57: shr r8, 0x20
    r8 = t134;

    // 0x1426e6b5b: shr r8, cl
    r8 = t135;

    // 0x1426e6b5e: xor r8, rdi
    r8 = t136;

    // 0x1426e6b61: imul r8, rsi
    r8 = t137;

    // 0x1426e6b65: xor r8, rax
    r8 = t138;

    // 0x1426e6b7b: sete r14b
    r14 = t139;

    // 0x1426e6b7f: movzx ecx, dl
    rcx = t140;

    // 0x1426e6b82: and r14d, ecx
    r14 = t141;

    // 0x1426e6b8f: mov rsi, rbx
    rsi = v6749;

    // 0x1426e6b92: xor rsi, rdx
    rsi = t142;

    // 0x1426e6b95: imul rsi, rdx
    rsi = t143;

    // 0x1426e6b99: mov rcx, rsi
    rcx = v7075;

    // 0x1426e6b9c: shr rcx, 0x3c
    rcx = t144;

    // 0x1426e6ba0: mov rdi, rsi
    rdi = v7075;

    // 0x1426e6ba3: shr rdi, 0x20
    rdi = t145;

    // 0x1426e6ba7: shr rdi, cl
    rdi = t146;

    // 0x1426e6baa: xor rdi, rsi
    rdi = t147;

    // 0x1426e6bad: imul rdi, rdx
    rdi = t148;

    // 0x1426e6bb1: xor rdi, rax
    rdi = t149;

    // 0x1426e6bbb: mov rax, rdi
    rax = v7115;

    // 0x1426e6bbe: sub rax, r13
    rax = t150;

    // 0x1426e6bc1: sub rax, r9
    rax = t151;

    // 0x1426e6bc4: sub rax, r10
    rax = v7143;

    // 0x1426e6bc7: sub rax, r12
    rax = t152;

    // 0x1426e6bd4: add rcx, rax
    rcx = t153;

    // 0x1426e6bd7: add r13, qword ptr [rbp - 0xd8]
    r13 = t154;

    // 0x1426e6bde: add r13, r9
    r13 = t155;

    // 0x1426e6be1: add r13, r10
    r13 = v7185;

    // 0x1426e6be4: add r13, r12
    r13 = t156;

    // 0x1426e6bf1: add rax, r13
    rax = t157;

    // 0x1426e6bf4: imul rcx, r14
    rcx = t158;

    // 0x1426e6bf8: add rax, rcx
    rax = t159;

    // 0x1426e6c09: mov r13, qword ptr [rbp - 0xc0]
    r13 = v3110;

    // 0x1426e6c10: mov rax, r13
    rax = v7244;

    // 0x1426e6c13: and rax, rdx
    rax = t160;

    // 0x1426e6c16: add rax, rax
    rax = t161;

    // 0x1426e6c19: lea rcx, [rdx + r13]
    rcx = t162;

    // 0x1426e6c1d: mov rsi, rcx
    rsi = v7263;

    // 0x1426e6c20: sub rcx, rax
    rcx = t163;

    // 0x1426e6c2d: and rsi, rax
    rsi = t164;

    // 0x1426e6c30: and rcx, rax
    rcx = t165;

    // 0x1426e6c33: mov rax, r13
    rax = v7244;

    // 0x1426e6c36: shr rax, 0x29
    rax = t166;

    // 0x1426e6c3a: mov rdi, r13
    rdi = v7244;

    // 0x1426e6c3d: shr rdi, 0x28
    rdi = t167;

    // 0x1426e6c41: and edi, 0x60fdf4
    rdi = t168;

    // 0x1426e6c4c: seta bl
    rbx = t169;

    // 0x1426e6c4f: or ebx, edi
    rbx = t170;

    // 0x1426e6c54: adc eax, 0
    rax = t171;

    // 0x1426e6c57: sub eax, ebx
    rax = t172;

    // 0x1426e6c59: add eax, 0x307efa
    rax = t173;

    // 0x1426e6c5e: shl rax, 0x29
    rax = t174;

    // 0x1426e6c62: or rax, rcx
    rax = t175;

    // 0x1426e6c65: mov r8, qword ptr [rbp - 0xa8]
    r8 = v3071;

    // 0x1426e6c6c: sub r8, rax
    r8 = t176;

    // 0x1426e6c6f: mov r10, r8
    r10 = v7393;

    // 0x1426e6c72: imul r10, qword ptr [rbp - 0x30]
    r10 = t177;

    // 0x1426e6c77: add rax, r10
    rax = t178;

    // 0x1426e6c7a: mov rcx, qword ptr [rbp - 0x10]
    rcx = v6229;

    // 0x1426e6c7e: or rcx, qword ptr [rbp - 0x38]
    rcx = v6127;

    // 0x1426e6c86: mov rdi, qword ptr [rbp - 0x28]
    rdi = v2794;

    // 0x1426e6c8a: sub rdi, rax
    rdi = t179;

    // 0x1426e6c8d: imul rdi, rcx
    rdi = v7437;

    // 0x1426e6c9b: mov r9, r11
    r9 = v6934;

    // 0x1426e6ca1: sub rcx, rax
    rcx = t180;

    // 0x1426e6ca4: sub rcx, rdi
    rcx = t181;

    // 0x1426e6cb1: add r11, rcx
    r11 = t182;

    // 0x1426e6cc1: mov rsi, qword ptr [rbp - 0x48]
    rsi = v2792;

    // 0x1426e6cc5: sub rsi, rax
    rsi = t183;

    // 0x1426e6cc8: add rsi, rcx
    rsi = t184;

    // 0x1426e6cd4: mov r12, qword ptr [rbp - 0x50]
    r12 = v6162;

    // 0x1426e6cd8: mov rdx, r12
    rdx = v7530;

    // 0x1426e6cdb: shr rdx, cl
    rdx = t185;

    // 0x1426e6ce2: imul r11, r15
    r11 = t186;

    // 0x1426e6ce6: sub rdx, rax
    rdx = t187;

    // 0x1426e6ce9: sub rdx, rdi
    rdx = t188;

    // 0x1426e6cec: sub rdx, r11
    rdx = t189;

    // 0x1426e6cef: mov rbx, qword ptr [rbp - 0x40]
    rbx = v6699;

    // 0x1426e6cf7: sub rsi, rdi
    rsi = t190;

    // 0x1426e6cfa: sub rsi, r11
    rsi = t191;

    // 0x1426e6cfd: sub rsi, rdx
    rsi = v7594;

    // 0x1426e6d0a: add rcx, rsi
    rcx = t192;

    // 0x1426e6d0d: add rax, rdi
    rax = t193;

    // 0x1426e6d10: add rdi, r10
    rdi = t194;

    // 0x1426e6d13: mov rsi, r8
    rsi = v7393;

    // 0x1426e6d16: sub rsi, rdi
    rsi = t195;

    // 0x1426e6d19: add rax, r11
    rax = t196;

    // 0x1426e6d1c: sub rsi, r11
    rsi = t197;

    // 0x1426e6d1f: add rax, rdx
    rax = v7646;

    // 0x1426e6d22: sub rsi, rdx
    rsi = v7654;

    // 0x1426e6d25: mov r8, qword ptr [rbp - 0x20]
    r8 = v6947;

    // 0x1426e6d29: imul rcx, r8
    rcx = v7612;

    // 0x1426e6d2d: add rax, rcx
    rax = t198;

    // 0x1426e6d30: sub rsi, rcx
    rsi = t199;

    // 0x1426e6d37: imul rsi, r14
    rsi = t200;

    // 0x1426e6d3b: add rsi, rax
    rsi = t201;

    // 0x1426e6d45: mov rdx, r9
    rdx = v7451;

    // 0x1426e6d4c: mov cl, byte ptr [rbp - 1]
    rcx = t202;

    // 0x1426e6d51: mov sil, byte ptr [rbp - 0x58]
    rsi = t203;

    // 0x1426e6d55: or sil, cl
    rsi = t203;

    // 0x1426e6d58: and sil, al
    rsi = t204;

    // 0x1426e6d5b: mov eax, esi
    rax = t205;

    // 0x1426e6d6a: mov rsi, qword ptr [rbp - 0x100]
    rsi = v3084;

    // 0x1426e6d71: sub rsi, rcx
    rsi = t206;

    // 0x1426e6d7e: add rsi, rdx
    rsi = t207;

    // 0x1426e6d84: or eax, r15d
    rax = t95;

    // 0x1426e6d87: imul rax, rsi
    rax = t208;

    // 0x1426e6d8b: mov rdi, qword ptr [rbp - 0x98]
    rdi = v3175;

    // 0x1426e6d92: sub rdi, rax
    rdi = t209;

    // 0x1426e6d95: sub rdi, rcx
    rdi = t210;

    // 0x1426e6d98: add rdi, rdx
    rdi = t211;

    // 0x1426e6d9b: sub rsi, rax
    rsi = t212;

    // 0x1426e6d9e: add rax, rcx
    rax = t213;

    // 0x1426e6da5: sub rsi, rdi
    rsi = v7836;

    // 0x1426e6da8: add rax, rdi
    rax = v7844;

    // 0x1426e6db5: add rcx, rax
    rcx = t214;

    // 0x1426e6db8: or r14, r8
    r14 = t215;

    // 0x1426e6dbf: imul rsi, r14
    rsi = t216;

    // 0x1426e6dc3: add rcx, rsi
    rcx = t217;

    // 0x1426e6dcd: mov r11, r12
    r11 = v7530;

    // 0x1426e6dd0: mov eax, r11d
    rax = t218;

    // 0x1426e6dd3: or eax, r13d
    rax = t219;

    // 0x1426e6dd6: lea r10d, [r12 + r13]
    r10 = t220;

    // 0x1426e6dda: mov ecx, r10d
    rcx = t220;

    // 0x1426e6ddd: sub r10d, eax
    r10 = t221;

    // 0x1426e6de0: mov edx, r13d
    rdx = t222;

    // 0x1426e6de8: and edx, eax
    rdx = t223;

    // 0x1426e6dea: and ecx, eax
    rcx = t224;

    // 0x1426e6dec: and r10d, eax
    r10 = t225;

    // 0x1426e6def: mov r12, r13
    r12 = v7244;

    // 0x1426e6df2: shr r12, 0x18
    r12 = t226;

    // 0x1426e6df6: mov edi, r12d
    rdi = t227;

    // 0x1426e6df9: and edi, eax
    rdi = t228;

    // 0x1426e6e01: mov rbx, r11
    rbx = v7923;

    // 0x1426e6e04: shr rbx, 0x18
    rbx = t229;

    // 0x1426e6e08: lea r14d, [rbx + r12]
    r14 = t230;

    // 0x1426e6e0c: or r12d, ebx
    r12 = t231;

    // 0x1426e6e13: seta sil
    rsi = t232;

    // 0x1426e6e1d: seta r8b
    r8 = t233;

    // 0x1426e6e21: add r14d, esi
    r14 = t234;

    // 0x1426e6e24: mov ecx, r14d
    rcx = t234;

    // 0x1426e6e27: and ecx, r9d
    rcx = t235;

    // 0x1426e6e2a: sub r14d, r12d
    r14 = t236;

    // 0x1426e6e2d: sub r14d, r8d
    r14 = t237;

    // 0x1426e6e30: and r9d, r14d
    r9 = t238;

    // 0x1426e6e33: shl r14, 0x18
    r14 = t239;

    // 0x1426e6e37: or r10, r14
    r10 = t240;

    // 0x1426e6e3a: mov rdx, r13
    rdx = v7244;

    // 0x1426e6e3d: shr rdx, 0x30
    rdx = t241;

    // 0x1426e6e41: shr r11, 0x30
    r11 = t242;

    // 0x1426e6e45: mov r14d, r11d
    r14 = t243;

    // 0x1426e6e48: or r14d, edx
    r14 = t244;

    // 0x1426e6e4f: seta al
    rax = t245;

    // 0x1426e6e5c: mov r13, qword ptr [rbp - 0x80]
    r13 = v4826;

    // 0x1426e6e60: mov r15, qword ptr [rbp - 0xe8]
    r15 = v5447;

    // 0x1426e6e6b: add ebx, esi
    rbx = t246;

    // 0x1426e6e75: sete dil
    rdi = t247;

    // 0x1426e6e79: and edi, esi
    rdi = t248;

    // 0x1426e6e7b: or edi, eax
    rdi = t249;

    // 0x1426e6e82: mov r9, qword ptr [rbp - 0xc8]
    r9 = v2673;

    // 0x1426e6e89: mov rsi, qword ptr [rbp - 0x18]
    rsi = v7223;

    // 0x1426e6e90: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v7715;

    // 0x1426e6e9b: mov rsi, qword ptr [rbp - 0x98]
    rsi = v7904;

    // 0x1426e6ea6: seta al
    rax = t250;

    // 0x1426e6ea9: add r12d, r8d
    r12 = t251;

    // 0x1426e6eac: neg r12d
    r12 = t252;

    // 0x1426e6eb8: sete cl
    rcx = t253;

    // 0x1426e6ebb: and ecx, r8d
    rcx = t254;

    // 0x1426e6ebe: or ecx, eax
    rcx = t255;

    // 0x1426e6ec0: add ecx, r14d
    rcx = t256;

    // 0x1426e6ec3: add r11d, edx
    r11 = t257;

    // 0x1426e6ec6: add r11d, edi
    r11 = t258;

    // 0x1426e6ec9: sub r11d, ecx
    r11 = t259;

    // 0x1426e6ed6: and r10, rax
    r10 = t260;

    // 0x1426e6ed9: shl r11, 0x30
    r11 = t261;

    // 0x1426e6edd: or r10, r11
    r10 = t262;

    // 0x1426e6ee0: mov rcx, qword ptr [rbp - 0x110]
    rcx = v3593;

    // 0x1426e6eee: mov rax, qword ptr [rbp - 0x118]
    rax = v2929;

    // 0x1426e6ef5: or rax, qword ptr [rbp - 0x28]
    rax = v7882;

    // 0x1426e6ef9: or rax, qword ptr [rbp - 0x108]
    rax = t263;

    // 0x1426e6f00: or rax, rcx
    rax = t264;

    // 0x1426e6f03: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v3110;

    // 0x1426e6f0a: sub rcx, r10
    rcx = t265;

    // 0x1426e6f0d: imul rcx, rax
    rcx = t266;

    // 0x1426e6f11: add rcx, r10
    rcx = t267;

    // 0x1426e6f18: mov rcx, qword ptr [rbp - 0x120]
    rcx = v3149;

    // 0x1426e6f1f: sub rcx, r10
    rcx = t268;

    // 0x1426e6f22: imul rcx, rax
    rcx = t269;

    // 0x1426e6f26: add rcx, r10
    rcx = t270;

    // 0x1426e6f3a: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v2807;

    // 0x1426e6f51: mov r8, qword ptr [rbp - 0xb0]
    r8 = v3201;

    // 0x1426e6f58: sub r8, rcx
    r8 = t271;

    // 0x1426e6f65: add r8, rsi
    r8 = t272;

    // 0x1426e6f68: mov rdx, r8
    rdx = v8513;

    // 0x1426e6f6b: mov rdi, qword ptr [rbp - 0x30]
    rdi = v5821;

    // 0x1426e6f6f: imul rdx, rdi
    rdx = t273;

    // 0x1426e6f73: add rcx, rdx
    rcx = t274;

    // 0x1426e6f76: sub rax, rcx
    rax = t275;

    // 0x1426e6f83: add r10, rax
    r10 = t276;

    // 0x1426e6f86: imul r10, qword ptr [rbp - 0x70]
    r10 = v8547;

    // 0x1426e6f8b: add rdx, r10
    rdx = t277;

    // 0x1426e6f8e: sub r8, rdx
    r8 = t278;

    // 0x1426e6f98: mov r9, qword ptr [rbp - 0x60]
    r9 = v6675;

    // 0x1426e6f9c: mov rdx, r9
    rdx = v8586;

    // 0x1426e6f9f: imul rdx, r8
    rdx = t279;

    // 0x1426e6fa3: mov r8, qword ptr [rbp - 0x68]
    r8 = v6285;

    // 0x1426e6fa7: sub r8, rcx
    r8 = t280;

    // 0x1426e6faa: sub r8, r10
    r8 = t281;

    // 0x1426e6fad: sub r8, rdx
    r8 = t282;

    // 0x1426e6fb0: add r8, rsi
    r8 = t283;

    // 0x1426e6fbd: imul r14, rdi
    r14 = t284;

    // 0x1426e6fcb: add r15, r14
    r15 = t285;

    // 0x1426e6fce: imul r15, qword ptr [rbp - 0x38]
    r15 = v8636;

    // 0x1426e6fd3: sub r14, r15
    r14 = t286;

    // 0x1426e6fe0: lea r13, [r14 + r12]
    r13 = t287;

    // 0x1426e6fe9: mov rdi, qword ptr [rbp - 0xd0]
    rdi = v3214;

    // 0x1426e6ff0: mov r11, qword ptr [rbp - 0xb8]
    r11 = v3162;

    // 0x1426e6ff7: sub rdi, r11
    rdi = v8664;

    // 0x1426e6ffa: mov rsi, qword ptr [rbp - 0x40]
    rsi = v6699;

    // 0x1426e7002: sub r14, r13
    r14 = v8648;

    // 0x1426e700f: add rbx, r14
    rbx = t288;

    // 0x1426e7012: imul rbx, r9
    rbx = t289;

    // 0x1426e7016: sub r14, rbx
    r14 = t290;

    // 0x1426e7019: add r12, r14
    r12 = t291;

    // 0x1426e7020: or rsi, r9
    rsi = v8586;

    // 0x1426e7027: mov rdi, r11
    rdi = v8666;

    // 0x1426e702a: mov r11, qword ptr [rbp - 0x88]
    r11 = v5379;

    // 0x1426e7031: sub r11, rdi
    r11 = v8737;

    // 0x1426e7034: add rdi, rsi
    rdi = v8731;

    // 0x1426e7037: sub r11, rsi
    r11 = v8739;

    // 0x1426e703a: mov rax, qword ptr [rbp - 0x28]
    rax = v7882;

    // 0x1426e703e: imul r11, rax
    r11 = t292;

    // 0x1426e7042: add r11, rdi
    r11 = v8765;

    // 0x1426e7045: mov rdi, qword ptr [rbp - 0xc8]
    rdi = v2673;

    // 0x1426e7053: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v8567;

    // 0x1426e705a: sub rsi, rdx
    rsi = t293;

    // 0x1426e705d: sub rsi, r8
    rsi = v8792;

    // 0x1426e7060: imul rsi, rax
    rsi = t294;

    // 0x1426e7064: add r10, rcx
    r10 = t295;

    // 0x1426e7067: add r10, rdx
    r10 = t296;

    // 0x1426e706a: add r10, r8
    r10 = v8820;

    // 0x1426e7077: add rcx, r10
    rcx = t297;

    // 0x1426e707a: add rcx, rsi
    rcx = t298;

    // 0x1426e7084: mov r10, rdi
    r10 = v8777;

    // 0x1426e7091: imul rcx, qword ptr [rbp - 0x30]
    rcx = t299;

    // 0x1426e7096: mov rdx, qword ptr [rbp - 0x48]
    rdx = v2792;

    // 0x1426e709a: add rcx, rdx
    rcx = t300;

    // 0x1426e709d: mov rdi, qword ptr [rbp - 0xf0]
    rdi = v5704;

    // 0x1426e70a4: sub rdx, rdi
    rdx = t301;

    // 0x1426e70b1: add rsi, rdx
    rsi = t302;

    // 0x1426e70b4: imul rsi, r9
    rsi = t303;

    // 0x1426e70b8: mov rdx, qword ptr [rbp - 0x90]
    rdx = v7115;

    // 0x1426e70bf: sub rdx, rdi
    rdx = t304;

    // 0x1426e70c2: sub rdx, rsi
    rdx = t305;

    // 0x1426e70c5: mov r8, rdx
    r8 = v8917;

    // 0x1426e70d2: add rdx, r8
    rdx = t306;

    // 0x1426e70d5: add rdi, qword ptr [rbp - 0xd8]
    rdi = t307;

    // 0x1426e70dc: add rdi, rsi
    rdi = t308;

    // 0x1426e70e9: add rsi, rdi
    rsi = t309;

    // 0x1426e70ec: mov rdi, qword ptr [rbp - 0x78]
    rdi = v7057;

    // 0x1426e70f0: imul rdx, rdi
    rdx = t310;

    // 0x1426e70f4: add rsi, rdx
    rsi = t311;

    // 0x1426e70fe: sub r14, r12
    r14 = v8704;

    // 0x1426e710b: add rdx, r14
    rdx = t312;

    // 0x1426e710e: imul rdx, qword ptr [rbp - 0x20]
    rdx = v8998;

    // 0x1426e7113: sub r14, rdx
    r14 = t313;

    // 0x1426e7120: add rsi, r14
    rsi = t314;

    // 0x1426e7123: imul rsi, rdi
    rsi = t315;

    // 0x1426e7127: add rcx, r15
    rcx = t316;

    // 0x1426e712a: add rcx, r13
    rcx = v9032;

    // 0x1426e712d: add rcx, rbx
    rcx = t317;

    // 0x1426e7130: add rcx, r12
    rcx = v9048;

    // 0x1426e7133: add rcx, rdx
    rcx = t318;

    // 0x1426e7136: add rcx, rsi
    rcx = t319;

    // 0x1426e7143: add rax, rcx
    rax = t320;

    // 0x1426e7146: add rax, qword ptr [rbp - 0x18]
    rax = t321;

    // 0x1426e714a: mov r12, r10
    r12 = v8865;

    // 0x1426e7154: pop rbp
    rbp = v2057;

    // 0x1403c02fe: mov rsp, r12
    rsp = v9098;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v8246;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v8259;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v8429;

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
    r9 = v8462;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v8769;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v8846;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1403c030e: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t322;
    *(uint8_t*)0x7fff001fee4e = t323;
    *(uint8_t*)0x7fff001fee4d = t324;
    *(uint8_t*)0x7fff001fee4c = t325;
    *(uint8_t*)0x7fff001fee4b = t326;
    *(uint8_t*)0x7fff001fee4a = t327;
    *(uint8_t*)0x7fff001fee49 = t328;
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
    *(uint8_t*)0x7fff001fee77 = t329;
    *(uint8_t*)0x7fff001fee76 = t330;
    *(uint8_t*)0x7fff001fee75 = t331;
    *(uint8_t*)0x7fff001fee74 = t332;
    *(uint8_t*)0x7fff001fee73 = t333;
    *(uint8_t*)0x7fff001fee72 = t334;
    *(uint8_t*)0x7fff001fee71 = t335;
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
    *(uint8_t*)0x7fff001fee97 = t336;
    *(uint8_t*)0x7fff001fee96 = t337;
    *(uint8_t*)0x7fff001fee95 = t338;
    *(uint8_t*)0x7fff001fee94 = t339;
    *(uint8_t*)0x7fff001fee93 = t340;
    *(uint8_t*)0x7fff001fee92 = t341;
    *(uint8_t*)0x7fff001fee91 = t342;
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
    *(uint8_t*)0x7fff001feecf = t343;
    *(uint8_t*)0x7fff001feece = t344;
    *(uint8_t*)0x7fff001feecd = t345;
    *(uint8_t*)0x7fff001feecc = t346;
    *(uint8_t*)0x7fff001feecb = t347;
    *(uint8_t*)0x7fff001feeca = t348;
    *(uint8_t*)0x7fff001feec9 = t349;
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
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t350;
    *(uint8_t*)0x7fff001fee26 = t351;
    *(uint8_t*)0x7fff001fee25 = t352;
    *(uint8_t*)0x7fff001fee24 = t353;
    *(uint8_t*)0x7fff001fee23 = t354;
    *(uint8_t*)0x7fff001fee22 = t355;
    *(uint8_t*)0x7fff001fee21 = t356;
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
    *(uint8_t*)0x7fff001fef2f = t357;
    *(uint8_t*)0x7fff001fef2e = t358;
    *(uint8_t*)0x7fff001fef2d = t359;
    *(uint8_t*)0x7fff001fef2c = t360;
    *(uint8_t*)0x7fff001fef2b = t361;
    *(uint8_t*)0x7fff001fef2a = t362;
    *(uint8_t*)0x7fff001fef29 = t363;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t364;
    *(uint8_t*)0x7fff001fef3e = t365;
    *(uint8_t*)0x7fff001fef3d = t366;
    *(uint8_t*)0x7fff001fef3c = t367;
    *(uint8_t*)0x7fff001fef3b = t368;
    *(uint8_t*)0x7fff001fef3a = t369;
    *(uint8_t*)0x7fff001fef39 = t370;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t371;
    *(uint8_t*)0x7fff001fef46 = t372;
    *(uint8_t*)0x7fff001fef45 = t373;
    *(uint8_t*)0x7fff001fef44 = t374;
    *(uint8_t*)0x7fff001fef43 = t375;
    *(uint8_t*)0x7fff001fef42 = t376;
    *(uint8_t*)0x7fff001fef41 = t377;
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
    *(uint8_t*)0x7fff001fef67 = t378;
    *(uint8_t*)0x7fff001fef66 = t379;
    *(uint8_t*)0x7fff001fef65 = t380;
    *(uint8_t*)0x7fff001fef64 = t381;
    *(uint8_t*)0x7fff001fef63 = t382;
    *(uint8_t*)0x7fff001fef62 = t383;
    *(uint8_t*)0x7fff001fef61 = t384;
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
    *(uint8_t*)0x7fff001fef97 = t385;
    *(uint8_t*)0x7fff001fef96 = t386;
    *(uint8_t*)0x7fff001fef95 = t387;
    *(uint8_t*)0x7fff001fef94 = t388;
    *(uint8_t*)0x7fff001fef93 = t389;
    *(uint8_t*)0x7fff001fef92 = t390;
    *(uint8_t*)0x7fff001fef91 = t391;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t392;
    *(uint8_t*)0x7fff001fef9e = t393;
    *(uint8_t*)0x7fff001fef9d = t394;
    *(uint8_t*)0x7fff001fef9c = t395;
    *(uint8_t*)0x7fff001fef9b = t396;
    *(uint8_t*)0x7fff001fef9a = t397;
    *(uint8_t*)0x7fff001fef99 = t398;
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
    *(uint8_t*)0x7fff001fefb7 = t399;
    *(uint8_t*)0x7fff001fefb6 = t400;
    *(uint8_t*)0x7fff001fefb5 = t401;
    *(uint8_t*)0x7fff001fefb4 = t402;
    *(uint8_t*)0x7fff001fefb3 = t403;
    *(uint8_t*)0x7fff001fefb2 = t404;
    *(uint8_t*)0x7fff001fefb1 = t405;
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

    // 0x1403af74a: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x140134467: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x140134478: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1426e5de8: push rbp
    *(uint8_t*)0x7fff001fee37 = t378;
    *(uint8_t*)0x7fff001fee36 = t379;
    *(uint8_t*)0x7fff001fee35 = t380;
    *(uint8_t*)0x7fff001fee34 = t381;
    *(uint8_t*)0x7fff001fee33 = t382;
    *(uint8_t*)0x7fff001fee32 = t383;
    *(uint8_t*)0x7fff001fee31 = t384;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1426e5e03: mov qword ptr [rbp - 0x28], rdi
    *(uint8_t*)0x7fff001fee0f = t406;
    *(uint8_t*)0x7fff001fee0e = t407;
    *(uint8_t*)0x7fff001fee0d = t408;
    *(uint8_t*)0x7fff001fee0c = t409;
    *(uint8_t*)0x7fff001fee0b = t410;
    *(uint8_t*)0x7fff001fee0a = t411;
    *(uint8_t*)0x7fff001fee09 = t412;
    *(uint64_t*)0x7fff001fee08 = v2794;

    // 0x1426e5e48: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x1a563159d5ab102;

    // 0x1426e5e51: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v2867;

    // 0x1426e5e61: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x16132ab24b746950;

    // 0x1426e5e67: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v2899;

    // 0x1426e5e77: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x16132ab24b74694f;

    // 0x1426e5e80: mov qword ptr [rbp - 0x118], rdx
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v2929;

    // 0x1426e5e97: mov qword ptr [rbp - 0x48], r9
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x1;
    *(uint8_t*)0x7fff001fedeb = 0x40;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x3d;
    *(uint64_t*)0x7fff001fede8 = v2792;

    // 0x1426e5ea1: mov qword ptr [rbp - 0x88], rcx
    *(uint64_t*)0x7fff001feda8 = v2967;

    // 0x1426e5ec8: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t413;
    *(uint8_t*)0x7fff001fedb6 = t414;
    *(uint8_t*)0x7fff001fedb5 = t415;
    *(uint8_t*)0x7fff001fedb4 = t416;
    *(uint8_t*)0x7fff001fedb3 = t417;
    *(uint8_t*)0x7fff001fedb2 = t418;
    *(uint8_t*)0x7fff001fedb1 = t419;
    *(uint64_t*)0x7fff001fedb0 = v3007;

    // 0x1426e5ef1: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = 0x64;
    *(uint8_t*)0x7fff001fed5e = 0xd9;
    *(uint8_t*)0x7fff001fed5d = 0x26;
    *(uint8_t*)0x7fff001fed5c = 0xee;
    *(uint8_t*)0x7fff001fed5b = 0x25;
    *(uint8_t*)0x7fff001fed5a = 0xa5;
    *(uint8_t*)0x7fff001fed59 = 0xe7;
    *(uint64_t*)0x7fff001fed58 = v3058;

    // 0x1426e5efd: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = t420;
    *(uint8_t*)0x7fff001fed8e = t421;
    *(uint8_t*)0x7fff001fed8d = t422;
    *(uint8_t*)0x7fff001fed8c = t423;
    *(uint8_t*)0x7fff001fed8b = t424;
    *(uint8_t*)0x7fff001fed8a = t425;
    *(uint8_t*)0x7fff001fed89 = t426;
    *(uint64_t*)0x7fff001fed88 = v3071;

    // 0x1426e5f09: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = t427;
    *(uint8_t*)0x7fff001fed36 = t428;
    *(uint8_t*)0x7fff001fed35 = t429;
    *(uint8_t*)0x7fff001fed34 = t430;
    *(uint8_t*)0x7fff001fed33 = t431;
    *(uint8_t*)0x7fff001fed32 = t432;
    *(uint8_t*)0x7fff001fed31 = t433;
    *(uint64_t*)0x7fff001fed30 = v3084;

    // 0x1426e5f15: mov qword ptr [rbp - 0x68], rax
    *(uint64_t*)0x7fff001fedc8 = v3097;

    // 0x1426e5f1e: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = t434;
    *(uint8_t*)0x7fff001fed76 = t435;
    *(uint8_t*)0x7fff001fed75 = t436;
    *(uint8_t*)0x7fff001fed74 = t437;
    *(uint8_t*)0x7fff001fed73 = t438;
    *(uint8_t*)0x7fff001fed72 = t439;
    *(uint8_t*)0x7fff001fed71 = t440;
    *(uint64_t*)0x7fff001fed70 = v3110;

    // 0x1426e5f2d: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t441;
    *(uint8_t*)0x7fff001fee06 = t442;
    *(uint8_t*)0x7fff001fee05 = t443;
    *(uint8_t*)0x7fff001fee04 = t444;
    *(uint8_t*)0x7fff001fee03 = t445;
    *(uint8_t*)0x7fff001fee02 = t446;
    *(uint8_t*)0x7fff001fee01 = t447;
    *(uint64_t*)0x7fff001fee00 = v3123;

    // 0x1426e5f39: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v3136;

    // 0x1426e5f45: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = t448;
    *(uint8_t*)0x7fff001fed16 = t449;
    *(uint8_t*)0x7fff001fed15 = t450;
    *(uint8_t*)0x7fff001fed14 = t451;
    *(uint8_t*)0x7fff001fed13 = t452;
    *(uint8_t*)0x7fff001fed12 = t453;
    *(uint8_t*)0x7fff001fed11 = t454;
    *(uint64_t*)0x7fff001fed10 = v3149;

    // 0x1426e5f54: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v3162;

    // 0x1426e5f63: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = t455;
    *(uint8_t*)0x7fff001fed9e = t456;
    *(uint8_t*)0x7fff001fed9d = t457;
    *(uint8_t*)0x7fff001fed9c = t458;
    *(uint8_t*)0x7fff001fed9b = t459;
    *(uint8_t*)0x7fff001fed9a = t460;
    *(uint8_t*)0x7fff001fed99 = t461;
    *(uint64_t*)0x7fff001fed98 = v3175;

    // 0x1426e5f72: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t462;
    *(uint8_t*)0x7fff001feda6 = t463;
    *(uint8_t*)0x7fff001feda5 = t464;
    *(uint8_t*)0x7fff001feda4 = t465;
    *(uint8_t*)0x7fff001feda3 = t466;
    *(uint8_t*)0x7fff001feda2 = t467;
    *(uint8_t*)0x7fff001feda1 = t468;
    *(uint64_t*)0x7fff001feda0 = v3188;

    // 0x1426e5f81: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = t469;
    *(uint8_t*)0x7fff001fed86 = t470;
    *(uint8_t*)0x7fff001fed85 = t471;
    *(uint8_t*)0x7fff001fed84 = t472;
    *(uint8_t*)0x7fff001fed83 = t473;
    *(uint8_t*)0x7fff001fed82 = t474;
    *(uint8_t*)0x7fff001fed81 = t475;
    *(uint64_t*)0x7fff001fed80 = v3201;

    // 0x1426e5f8c: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v3214;

    // 0x1426e5fd8: cmp r14d, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1426e5ffd: cmp r11d, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1426e6007: test r9d, 0xffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1426e60a5: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v3593;

    // 0x1426e60db: mov qword ptr [rbp - 0x78], rdx
    *(uint64_t*)0x7fff001fedb8 = v3575;

    // 0x1426e60f1: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v3691;

    // 0x1426e613e: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x624a3b00cac246a0;

    // 0x1426e6144: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v3802;

    // 0x1426e6158: mov qword ptr [rbp - 0x70], r14
    *(uint64_t*)0x7fff001fedc0 = v3468;

    // 0x1426e61d7: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v3969;

    // 0x1426e61fb: mov qword ptr [rbp - 0xc8], r12
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x7f;
    *(uint8_t*)0x7fff001fed6c = 0xff;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x1f;
    *(uint8_t*)0x7fff001fed69 = 0xee;
    *(uint64_t*)0x7fff001fed68 = v2673;

    // 0x1426e6218: cmp r15d, r9d
    *(bytes<0>*)<sym> = 0xff4e902c;

    // 0x1426e6248: cmp r14d, r15d
    *(bytes<0>*)<sym> = 0xffb2f6d6;

    // 0x1426e6252: test r11d, 0xffffff
    *(bytes<0>*)<sym> = 0x4d092a;

    // 0x1426e627a: mov qword ptr [rcx + r8], r9
    *(uint64_t*)0x7fff001fed08 = v4221;

    // 0x1426e62be: mov qword ptr [rdi + rcx], r8
    *(uint64_t*)0x7fff001fed08 = v4304;

    // 0x1426e62dd: mov qword ptr [rdi + rcx], r14
    *(uint8_t*)0x7fff001fed0f = t476;
    *(uint8_t*)0x7fff001fed0e = t477;
    *(uint8_t*)0x7fff001fed0d = t478;
    *(uint8_t*)0x7fff001fed0c = t479;
    *(uint8_t*)0x7fff001fed0b = t480;
    *(uint8_t*)0x7fff001fed0a = t481;
    *(uint8_t*)0x7fff001fed09 = t482;
    *(uint64_t*)0x7fff001fed08 = v4353;

    // 0x1426e6353: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v4480;

    // 0x1426e635e: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v4442;

    // 0x1426e6369: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v4520;

    // 0x1426e6373: mov qword ptr [rbp - 0x50], r11
    *(uint64_t*)0x7fff001fede0 = v4543;

    // 0x1426e637a: mov qword ptr [rbp - 0x60], r8
    *(uint64_t*)0x7fff001fedd0 = v4562;

    // 0x1426e6395: cmp r10, r8
    *(bytes<0>*)<sym> = 0x90204f275fee5c55;

    // 0x1426e6398: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x1426e63a8: cmp r10, r8
    *(bytes<0>*)<sym> = 0x90204f275fee5c56;

    // 0x1426e63b1: mov qword ptr [rdi + rbx], r14
    *(uint8_t*)0x7fff001fed0f = t476;
    *(uint8_t*)0x7fff001fed0e = t477;
    *(uint8_t*)0x7fff001fed0d = t478;
    *(uint8_t*)0x7fff001fed0c = t479;
    *(uint8_t*)0x7fff001fed0b = t480;
    *(uint8_t*)0x7fff001fed0a = t481;
    *(uint8_t*)0x7fff001fed09 = t482;
    *(uint64_t*)0x7fff001fed08 = v4353;

    // 0x1426e6400: mov qword ptr [rbp - 0xe0], r8
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v4623;

    // 0x1426e645a: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = 0x80;
    *(uint8_t*)0x7fff001fedb6 = 0xac;
    *(uint8_t*)0x7fff001fedb5 = 0x10;
    *(uint8_t*)0x7fff001fedb4 = 0x1d;
    *(uint8_t*)0x7fff001fedb3 = 0x27;
    *(uint8_t*)0x7fff001fedb2 = 0x34;
    *(uint8_t*)0x7fff001fedb1 = 0xc4;
    *(uint64_t*)0x7fff001fedb0 = v4826;

    // 0x1426e6478: mov qword ptr [rbp - 0xa0], r10
    *(uint8_t*)0x7fff001fed97 = 0xfc;
    *(uint8_t*)0x7fff001fed96 = 0xce;
    *(uint8_t*)0x7fff001fed95 = 0x88;
    *(uint8_t*)0x7fff001fed94 = 0xb1;
    *(uint8_t*)0x7fff001fed93 = 0x54;
    *(uint8_t*)0x7fff001fed92 = 0x99;
    *(uint8_t*)0x7fff001fed91 = 0xfa;
    *(uint64_t*)0x7fff001fed90 = v2807;

    // 0x1426e6543: cmp ebx, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1426e654c: cmp eax, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1426e6591: cmp ebx, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1426e659a: test esi, 0x1ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1426e65ab: cmp r8d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1426e65b9: test edi, 0x1ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1426e65e7: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fedaf = 0xfe;
    *(uint8_t*)0x7fff001fedae = 0x35;
    *(uint8_t*)0x7fff001fedad = 0x73;
    *(uint8_t*)0x7fff001fedac = 0x3f;
    *(uint8_t*)0x7fff001fedab = 0x51;
    *(uint8_t*)0x7fff001fedaa = 0xdf;
    *(uint8_t*)0x7fff001feda9 = 0x71;
    *(uint64_t*)0x7fff001feda8 = v5379;

    // 0x1426e661d: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = 0xfe;
    *(uint8_t*)0x7fff001fed4e = 0x35;
    *(uint8_t*)0x7fff001fed4d = 0x73;
    *(uint8_t*)0x7fff001fed4c = 0x3f;
    *(uint8_t*)0x7fff001fed4b = 0x51;
    *(uint8_t*)0x7fff001fed4a = 0xdf;
    *(uint8_t*)0x7fff001fed49 = 0x71;
    *(uint64_t*)0x7fff001fed48 = v5447;

    // 0x1426e66fb: mov qword ptr [rbp - 0xf0], r9
    *(uint8_t*)0x7fff001fed47 = t483;
    *(uint8_t*)0x7fff001fed46 = t484;
    *(uint8_t*)0x7fff001fed45 = t485;
    *(uint8_t*)0x7fff001fed44 = t486;
    *(uint8_t*)0x7fff001fed43 = t487;
    *(uint8_t*)0x7fff001fed42 = t488;
    *(uint8_t*)0x7fff001fed41 = t489;
    *(uint64_t*)0x7fff001fed40 = v5704;

    // 0x1426e6750: cmp r8, rax
    *(bytes<0>*)<sym> = t490;

    // 0x1426e675b: and eax, edx
    *(bytes<0>*)<sym> = t491;

    // 0x1426e6760: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t492;
    *(uint8_t*)0x7fff001fee06 = t493;
    *(uint8_t*)0x7fff001fee05 = t494;
    *(uint8_t*)0x7fff001fee04 = t495;
    *(uint8_t*)0x7fff001fee03 = t496;
    *(uint8_t*)0x7fff001fee02 = t497;
    *(uint8_t*)0x7fff001fee01 = t498;
    *(uint64_t*)0x7fff001fee00 = v5821;

    // 0x1426e686f: mov qword ptr [rbp - 0x38], rdi
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v6127;

    // 0x1426e6888: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = t499;
    *(uint8_t*)0x7fff001fede6 = t500;
    *(uint8_t*)0x7fff001fede5 = t501;
    *(uint8_t*)0x7fff001fede4 = t502;
    *(uint8_t*)0x7fff001fede3 = t503;
    *(uint8_t*)0x7fff001fede2 = t504;
    *(uint8_t*)0x7fff001fede1 = t505;
    *(uint64_t*)0x7fff001fede0 = v6162;

    // 0x1426e68ce: mov qword ptr [rbp - 0x10], r9
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6229;

    // 0x1426e6967: mov qword ptr [rbp - 0x68], r8
    *(uint8_t*)0x7fff001fedcf = t506;
    *(uint8_t*)0x7fff001fedce = t507;
    *(uint8_t*)0x7fff001fedcd = t508;
    *(uint8_t*)0x7fff001fedcc = t509;
    *(uint8_t*)0x7fff001fedcb = t510;
    *(uint8_t*)0x7fff001fedca = t511;
    *(uint8_t*)0x7fff001fedc9 = t512;
    *(uint64_t*)0x7fff001fedc8 = v6285;

    // 0x1426e6a1e: and edi, esi
    *(bytes<0>*)<sym> = t513;

    // 0x1426e6a4e: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v6699;

    // 0x1426e6b28: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v6947;

    // 0x1426e6b72: cmp r8, rcx
    *(bytes<0>*)<sym> = t514;

    // 0x1426e6b7f: movzx ecx, dl
    *(bytes<0>*)<sym> = t515;
    *(bytes<0>*)<sym> = t516;

    // 0x1426e6b82: and r14d, ecx
    *(bytes<0>*)<sym> = t517;

    // 0x1426e6bb4: mov qword ptr [rbp - 0x90], rdi
    *(uint8_t*)0x7fff001feda7 = t518;
    *(uint8_t*)0x7fff001feda6 = t519;
    *(uint8_t*)0x7fff001feda5 = t520;
    *(uint8_t*)0x7fff001feda4 = t521;
    *(uint8_t*)0x7fff001feda3 = t522;
    *(uint8_t*)0x7fff001feda2 = t523;
    *(uint8_t*)0x7fff001feda1 = t524;
    *(uint64_t*)0x7fff001feda0 = v7115;

    // 0x1426e6bfb: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t525;
    *(uint8_t*)0x7fff001fee1e = t526;
    *(uint8_t*)0x7fff001fee1d = t527;
    *(uint8_t*)0x7fff001fee1c = t528;
    *(uint8_t*)0x7fff001fee1b = t529;
    *(uint8_t*)0x7fff001fee1a = t530;
    *(uint8_t*)0x7fff001fee19 = t531;
    *(uint64_t*)0x7fff001fee18 = v7223;

    // 0x1426e6c41: and edi, 0x60fdf4
    *(bytes<0>*)<sym> = t532;

    // 0x1426e6c49: cmp rcx, rsi
    *(bytes<0>*)<sym> = t533;

    // 0x1426e6c4f: or ebx, edi
    *(bytes<0>*)<sym> = t534;

    // 0x1426e6c51: cmp rsi, rdx
    *(bytes<0>*)<sym> = t535;

    // 0x1426e6c54: adc eax, 0
    *(bytes<0>*)<sym> = t536;

    // 0x1426e6c57: sub eax, ebx
    *(bytes<0>*)<sym> = t537;

    // 0x1426e6c59: add eax, 0x307efa
    *(bytes<0>*)<sym> = t538;

    // 0x1426e6c82: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v7417;

    // 0x1426e6cde: mov qword ptr [rbp - 0x60], r15
    *(uint8_t*)0x7fff001fedd7 = t539;
    *(uint8_t*)0x7fff001fedd6 = t540;
    *(uint8_t*)0x7fff001fedd5 = t541;
    *(uint8_t*)0x7fff001fedd4 = t542;
    *(uint8_t*)0x7fff001fedd3 = t543;
    *(uint8_t*)0x7fff001fedd2 = t544;
    *(uint8_t*)0x7fff001fedd1 = t545;
    *(uint64_t*)0x7fff001fedd0 = v6675;

    // 0x1426e6d33: mov qword ptr [rbp - 0x78], r14
    *(uint8_t*)0x7fff001fedbf = t546;
    *(uint8_t*)0x7fff001fedbe = t547;
    *(uint8_t*)0x7fff001fedbd = t548;
    *(uint8_t*)0x7fff001fedbc = t549;
    *(uint8_t*)0x7fff001fedbb = t550;
    *(uint8_t*)0x7fff001fedba = t551;
    *(uint8_t*)0x7fff001fedb9 = t552;
    *(uint64_t*)0x7fff001fedb8 = v7057;

    // 0x1426e6d3e: mov qword ptr [rbp - 0xa8], rsi
    *(uint8_t*)0x7fff001fed8f = t553;
    *(uint8_t*)0x7fff001fed8e = t554;
    *(uint8_t*)0x7fff001fed8d = t555;
    *(uint8_t*)0x7fff001fed8c = t556;
    *(uint8_t*)0x7fff001fed8b = t557;
    *(uint8_t*)0x7fff001fed8a = t558;
    *(uint8_t*)0x7fff001fed89 = t559;
    *(uint64_t*)0x7fff001fed88 = v7715;

    // 0x1426e6d5b: mov eax, esi
    *(bytes<0>*)<sym> = t560;

    // 0x1426e6dbb: mov qword ptr [rbp - 0x28], r14
    *(uint8_t*)0x7fff001fee0f = t561;
    *(uint8_t*)0x7fff001fee0e = t562;
    *(uint8_t*)0x7fff001fee0d = t563;
    *(uint8_t*)0x7fff001fee0c = t564;
    *(uint8_t*)0x7fff001fee0b = t565;
    *(uint8_t*)0x7fff001fee0a = t566;
    *(uint8_t*)0x7fff001fee09 = t567;
    *(uint64_t*)0x7fff001fee08 = v7882;

    // 0x1426e6dc6: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = t568;
    *(uint8_t*)0x7fff001fed9e = t569;
    *(uint8_t*)0x7fff001fed9d = t570;
    *(uint8_t*)0x7fff001fed9c = t571;
    *(uint8_t*)0x7fff001fed9b = t572;
    *(uint8_t*)0x7fff001fed9a = t573;
    *(uint8_t*)0x7fff001fed99 = t574;
    *(uint64_t*)0x7fff001fed98 = v7904;

    // 0x1426e6dd0: mov eax, r11d
    *(bytes<0>*)<sym> = t575;

    // 0x1426e6dd3: or eax, r13d
    *(bytes<0>*)<sym> = t576;

    // 0x1426e6dd6: lea r10d, [r12 + r13]
    *(bytes<0>*)<sym> = t577;

    // 0x1426e6ddd: sub r10d, eax
    *(bytes<0>*)<sym> = t578;

    // 0x1426e6de0: mov edx, r13d
    *(bytes<0>*)<sym> = t579;

    // 0x1426e6de8: and edx, eax
    *(bytes<0>*)<sym> = t580;

    // 0x1426e6dea: and ecx, eax
    *(bytes<0>*)<sym> = t581;

    // 0x1426e6dec: and r10d, eax
    *(bytes<0>*)<sym> = t582;

    // 0x1426e6df6: mov edi, r12d
    *(bytes<0>*)<sym> = t583;

    // 0x1426e6df9: and edi, eax
    *(bytes<0>*)<sym> = t584;

    // 0x1426e6e08: lea r14d, [rbx + r12]
    *(bytes<0>*)<sym> = t585;

    // 0x1426e6e0c: or r12d, ebx
    *(bytes<0>*)<sym> = t586;

    // 0x1426e6e11: cmp edx, ecx
    *(bytes<0>*)<sym> = t587;

    // 0x1426e6e1a: cmp r10d, ecx
    *(bytes<0>*)<sym> = t588;

    // 0x1426e6e21: add r14d, esi
    *(bytes<0>*)<sym> = t589;

    // 0x1426e6e27: and ecx, r9d
    *(bytes<0>*)<sym> = t590;

    // 0x1426e6e2a: sub r14d, r12d
    *(bytes<0>*)<sym> = t591;

    // 0x1426e6e2d: sub r14d, r8d
    *(bytes<0>*)<sym> = t592;

    // 0x1426e6e30: and r9d, r14d
    *(bytes<0>*)<sym> = t593;

    // 0x1426e6e45: mov r14d, r11d
    *(bytes<0>*)<sym> = t594;

    // 0x1426e6e48: or r14d, edx
    *(bytes<0>*)<sym> = t595;

    // 0x1426e6e4d: cmp edi, ecx
    *(bytes<0>*)<sym> = t596;

    // 0x1426e6e67: mov qword ptr [rdi + r13], r15
    *(uint8_t*)0x7fff001ff00f = 0xfe;
    *(uint8_t*)0x7fff001ff00e = 0x35;
    *(uint8_t*)0x7fff001ff00d = 0x73;
    *(uint8_t*)0x7fff001ff00c = 0x3f;
    *(uint8_t*)0x7fff001ff00b = 0x51;
    *(uint8_t*)0x7fff001ff00a = 0xdf;
    *(uint8_t*)0x7fff001ff009 = 0x71;
    *(uint64_t*)0x7fff001ff008 = v8162;

    // 0x1426e6e6b: add ebx, esi
    *(bytes<0>*)<sym> = t597;

    // 0x1426e6e6f: test ebx, 0xffffff
    *(bytes<0>*)<sym> = t598;

    // 0x1426e6e79: and edi, esi
    *(bytes<0>*)<sym> = t599;

    // 0x1426e6e7b: or edi, eax
    *(bytes<0>*)<sym> = t600;

    // 0x1426e6e7f: cmp r9d, ecx
    *(bytes<0>*)<sym> = t601;

    // 0x1426e6e8d: mov qword ptr [r9], rsi
    *(uint8_t*)0x7fff001fee47 = t602;
    *(uint8_t*)0x7fff001fee46 = t603;
    *(uint8_t*)0x7fff001fee45 = t604;
    *(uint8_t*)0x7fff001fee44 = t605;
    *(uint8_t*)0x7fff001fee43 = t606;
    *(uint8_t*)0x7fff001fee42 = t607;
    *(uint8_t*)0x7fff001fee41 = t608;
    *(uint64_t*)0x7fff001fee40 = v8233;

    // 0x1426e6e97: mov qword ptr [r9 + 8], rsi
    *(uint8_t*)0x7fff001fee4f = t609;
    *(uint8_t*)0x7fff001fee4e = t610;
    *(uint8_t*)0x7fff001fee4d = t611;
    *(uint8_t*)0x7fff001fee4c = t612;
    *(uint8_t*)0x7fff001fee4b = t613;
    *(uint8_t*)0x7fff001fee4a = t614;
    *(uint8_t*)0x7fff001fee49 = t615;
    *(uint64_t*)0x7fff001fee48 = v8246;

    // 0x1426e6ea2: mov qword ptr [r9 + 0x30], rsi
    *(uint8_t*)0x7fff001fee77 = t616;
    *(uint8_t*)0x7fff001fee76 = t617;
    *(uint8_t*)0x7fff001fee75 = t618;
    *(uint8_t*)0x7fff001fee74 = t619;
    *(uint8_t*)0x7fff001fee73 = t620;
    *(uint8_t*)0x7fff001fee72 = t621;
    *(uint8_t*)0x7fff001fee71 = t622;
    *(uint64_t*)0x7fff001fee70 = v8259;

    // 0x1426e6ea9: add r12d, r8d
    *(bytes<0>*)<sym> = t623;

    // 0x1426e6eac: neg r12d
    *(bytes<0>*)<sym> = t624;

    // 0x1426e6eb1: test r12d, 0xffffff
    *(bytes<0>*)<sym> = t625;

    // 0x1426e6ebb: and ecx, r8d
    *(bytes<0>*)<sym> = t626;

    // 0x1426e6ebe: or ecx, eax
    *(bytes<0>*)<sym> = t627;

    // 0x1426e6ec0: add ecx, r14d
    *(bytes<0>*)<sym> = t628;

    // 0x1426e6ec3: add r11d, edx
    *(bytes<0>*)<sym> = t629;

    // 0x1426e6ec6: add r11d, edi
    *(bytes<0>*)<sym> = t630;

    // 0x1426e6ec9: sub r11d, ecx
    *(bytes<0>*)<sym> = t631;

    // 0x1426e6f14: mov qword ptr [r9 + 0x50], rcx
    *(uint8_t*)0x7fff001fee97 = t632;
    *(uint8_t*)0x7fff001fee96 = t633;
    *(uint8_t*)0x7fff001fee95 = t634;
    *(uint8_t*)0x7fff001fee94 = t635;
    *(uint8_t*)0x7fff001fee93 = t636;
    *(uint8_t*)0x7fff001fee92 = t637;
    *(uint8_t*)0x7fff001fee91 = t638;
    *(uint64_t*)0x7fff001fee90 = v8429;

    // 0x1426e6f29: mov qword ptr [r9 + 0xe8], rcx
    *(uint8_t*)0x7fff001fef2f = t639;
    *(uint8_t*)0x7fff001fef2e = t640;
    *(uint8_t*)0x7fff001fef2d = t641;
    *(uint8_t*)0x7fff001fef2c = t642;
    *(uint8_t*)0x7fff001fef2b = t643;
    *(uint8_t*)0x7fff001fef2a = t644;
    *(uint8_t*)0x7fff001fef29 = t645;
    *(uint64_t*)0x7fff001fef28 = v8462;

    // 0x1426e6f91: mov qword ptr [rbp - 0xb0], r8
    *(uint8_t*)0x7fff001fed87 = t646;
    *(uint8_t*)0x7fff001fed86 = t647;
    *(uint8_t*)0x7fff001fed85 = t648;
    *(uint8_t*)0x7fff001fed84 = t649;
    *(uint8_t*)0x7fff001fed83 = t650;
    *(uint8_t*)0x7fff001fed82 = t651;
    *(uint8_t*)0x7fff001fed81 = t652;
    *(uint64_t*)0x7fff001fed80 = v8567;

    // 0x1426e704c: mov qword ptr [rdi + 0xf0], r11
    *(uint8_t*)0x7fff001fef37 = t653;
    *(uint8_t*)0x7fff001fef36 = t654;
    *(uint8_t*)0x7fff001fef35 = t655;
    *(uint8_t*)0x7fff001fef34 = t656;
    *(uint8_t*)0x7fff001fef33 = t657;
    *(uint8_t*)0x7fff001fef32 = t658;
    *(uint8_t*)0x7fff001fef31 = t659;
    *(uint64_t*)0x7fff001fef30 = v8769;

    // 0x1426e707d: mov qword ptr [rdi + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t660;
    *(uint8_t*)0x7fff001fefb6 = t661;
    *(uint8_t*)0x7fff001fefb5 = t662;
    *(uint8_t*)0x7fff001fefb4 = t663;
    *(uint8_t*)0x7fff001fefb3 = t664;
    *(uint8_t*)0x7fff001fefb2 = t665;
    *(uint8_t*)0x7fff001fefb1 = t666;
    *(uint64_t*)0x7fff001fefb0 = v8846;

    // 0x1426e70f7: mov qword ptr [r10 + 0x198], rsi
    *(uint8_t*)0x7fff001fefdf = t667;
    *(uint8_t*)0x7fff001fefde = t668;
    *(uint8_t*)0x7fff001fefdd = t669;
    *(uint8_t*)0x7fff001fefdc = t670;
    *(uint8_t*)0x7fff001fefdb = t671;
    *(uint8_t*)0x7fff001fefda = t672;
    *(uint8_t*)0x7fff001fefd9 = t673;
    *(uint64_t*)0x7fff001fefd8 = v8969;

    // 0x1403c0301: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3c;
    *(uint8_t*)0x7fff001fee39 = 0x3;
    *(uint64_t*)0x7fff001fee38 = 0x1403c0306;

    // 0x1403c030e: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3c;
    *(uint8_t*)0x7fff001feff9 = 0x3;
    *(uint64_t*)0x7fff001feff8 = 0x1403c0312;

    // 0xfe35733f51df717f: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t674;
    *(uint8_t*)0xfe35733f51df717f = t674;

    // 0xfe35733f51df7181: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t675;
    *(uint8_t*)0xfe35733f51df717f = t675;

    // 0xfe35733f51df7183: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t676;
    *(uint8_t*)0xfe35733f51df717f = t676;

    // 0xfe35733f51df7185: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t677;
    *(uint8_t*)0xfe35733f51df717f = t677;

    // 0xfe35733f51df7187: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t678;
    *(uint8_t*)0xfe35733f51df717f = t678;

    // 0xfe35733f51df7189: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t679;
    *(uint8_t*)0xfe35733f51df717f = t679;

    // 0xfe35733f51df718b: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t680;
    *(uint8_t*)0xfe35733f51df717f = t680;

    // 0xfe35733f51df718d: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t681;
    *(uint8_t*)0xfe35733f51df717f = t681;

    // 0xfe35733f51df718f: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t682;
    *(uint8_t*)0xfe35733f51df717f = t682;

    // 0xfe35733f51df7191: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t683;
    *(uint8_t*)0xfe35733f51df717f = t683;

    // 0xfe35733f51df7193: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t684;
    *(uint8_t*)0xfe35733f51df717f = t684;

    // 0xfe35733f51df7195: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t685;
    *(uint8_t*)0xfe35733f51df717f = t685;

    // 0xfe35733f51df7197: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t686;
    *(uint8_t*)0xfe35733f51df717f = t686;

    // 0xfe35733f51df7199: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t687;
    *(uint8_t*)0xfe35733f51df717f = t687;

    // 0xfe35733f51df719b: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t688;
    *(uint8_t*)0xfe35733f51df717f = t688;

    // 0xfe35733f51df719d: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t689;
    *(uint8_t*)0xfe35733f51df717f = t689;

    // 0xfe35733f51df719f: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t690;
    *(uint8_t*)0xfe35733f51df717f = t690;

    // 0xfe35733f51df71a1: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t691;
    *(uint8_t*)0xfe35733f51df717f = t691;

    // 0xfe35733f51df71a3: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t692;
    *(uint8_t*)0xfe35733f51df717f = t692;

    // 0xfe35733f51df71a5: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t693;
    *(uint8_t*)0xfe35733f51df717f = t693;

    // 0xfe35733f51df71a7: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t694;
    *(uint8_t*)0xfe35733f51df717f = t694;

    // 0xfe35733f51df71a9: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t695;
    *(uint8_t*)0xfe35733f51df717f = t695;

    // 0xfe35733f51df71ab: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t696;
    *(uint8_t*)0xfe35733f51df717f = t696;

    // 0xfe35733f51df71ad: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t697;
    *(uint8_t*)0xfe35733f51df717f = t697;

    // 0xfe35733f51df71af: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t698;
    *(uint8_t*)0xfe35733f51df717f = t698;

    // 0xfe35733f51df71b1: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t699;
    *(uint8_t*)0xfe35733f51df717f = t699;

    // 0xfe35733f51df71b3: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t700;
    *(uint8_t*)0xfe35733f51df717f = t700;

    // 0xfe35733f51df71b5: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t701;
    *(uint8_t*)0xfe35733f51df717f = t701;

    // 0xfe35733f51df71b7: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t702;
    *(uint8_t*)0xfe35733f51df717f = t702;

    // 0xfe35733f51df71b9: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t703;
    *(uint8_t*)0xfe35733f51df717f = t703;

    // 0xfe35733f51df71bb: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t704;
    *(uint8_t*)0xfe35733f51df717f = t704;

    // 0xfe35733f51df71bd: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t705;
    *(uint8_t*)0xfe35733f51df717f = t705;

    // 0xfe35733f51df71bf: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t706;
    *(uint8_t*)0xfe35733f51df717f = t706;

    // 0xfe35733f51df71c1: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t707;
    *(uint8_t*)0xfe35733f51df717f = t707;

    // 0xfe35733f51df71c3: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t708;
    *(uint8_t*)0xfe35733f51df717f = t708;

    // 0xfe35733f51df71c5: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t709;
    *(uint8_t*)0xfe35733f51df717f = t709;

    // 0xfe35733f51df71c7: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t710;
    *(uint8_t*)0xfe35733f51df717f = t710;

    // 0xfe35733f51df71c9: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t711;
    *(uint8_t*)0xfe35733f51df717f = t711;

    // 0xfe35733f51df71cb: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t712;
    *(uint8_t*)0xfe35733f51df717f = t712;

    // 0xfe35733f51df71cd: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t713;
    *(uint8_t*)0xfe35733f51df717f = t713;

    // 0xfe35733f51df71cf: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t714;
    *(uint8_t*)0xfe35733f51df717f = t714;

    // 0xfe35733f51df71d1: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t715;
    *(uint8_t*)0xfe35733f51df717f = t715;

    // 0xfe35733f51df71d3: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t716;
    *(uint8_t*)0xfe35733f51df717f = t716;
```
