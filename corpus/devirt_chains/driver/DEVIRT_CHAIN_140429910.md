# Devirtualized pseudocode — chain driver_140429910

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140429910` |
| seed | `0xe9504798aea71b2b` |
| insns_emulated | `4000` |
| expected_insns | `1255` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x14f6` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1184 |
| raw mem_writes | 6596 |
| stmts after lifting | 7780 |
| constant-only writes before fold | 6819 |
| constant-only writes after fold  | 6819 |
| byte-stores coalesced | 119 |
| stmts killed by DCE | 6159 |
| CSE duplicate RHS avoided | 10 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.16 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x7fff001ff038
   rdx = 0x20006
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x14f8
```

## CSE common sub-expressions

```
    t1 = (v4812 - v4814)
    t2 = (v4828 - v4814)
    t3 = (v4846 + v4838)
    t4 = (v5597 ^ v5593)
    t5 = (v5599 * v5593)
    t6 = (v5610 >> 0x3c)
    t7 = (v5619 >> 0x20)
    t8 = (v5621 >> (zext<64>(extract<7:0>(v5612)) & 0x3f))
    t9 = (v5628 ^ v5606)
   t10 = (v5644 ^ v5642)
   t11 = (v5646 * v5642)
   t12 = (v5657 >> 0x3c)
   t13 = (v5666 >> 0x20)
   t14 = (v5668 >> (zext<64>(extract<7:0>(v5659)) & 0x3f))
   t15 = (v5635 * v5593)
   t16 = (v5675 ^ v5653)
   t17 = (v5686 * v5642)
   t18 = (v5682 ^ v5693)
   t19 = (v5706 ^ v5704)
   t20 = (v5708 * v5704)
   t21 = (v5719 >> 0x3c)
   t22 = (v5728 >> 0x20)
   t23 = (v5730 >> (zext<64>(extract<7:0>(v5721)) & 0x3f))
   t24 = (v5744 ^ v5697)
   t25 = (v5737 ^ v5715)
   t26 = (v5766 * v5704)
   t27 = (v5773 ^ v5693)
   t28 = (v5784 ^ v5777)
   t29 = (v5808 ^ v5806)
   t30 = (v5810 * v5806)
   t31 = (v5821 >> 0x3c)
   t32 = (v5830 >> 0x20)
   t33 = (v5832 >> (zext<64>(extract<7:0>(v5823)) & 0x3f))
   t34 = (v5839 ^ v5817)
   t35 = (v5846 * v5806)
   t36 = (v5853 ^ v5693)
   t37 = (v5864 ^ v5857)
   t38 = (v5924 | v5753)
   t39 = (v5926 | v5873)
   t40 = concat(0x0, ((v5938 == 1) ? 0x1 : 0x0))
   t41 = (v5953 ^ v5951)
   t42 = (v5955 * v5951)
   t43 = (v5966 >> 0x3c)
   t44 = (v5975 >> 0x20)
   t45 = (v5977 >> (zext<64>(extract<7:0>(v5968)) & 0x3f))
   t46 = (v5984 ^ v5962)
   t47 = (v5991 * v5951)
   t48 = (v5998 ^ v5693)
   t49 = (v6025 + v6017)
   t50 = (v6054 ^ v6050)
   t51 = (v6056 * v6050)
   t52 = (v6067 >> 0x3c)
   t53 = (v6076 >> 0x20)
   t54 = (v6078 >> (zext<64>(extract<7:0>(v6069)) & 0x3f))
   t55 = (v6085 ^ v6063)
   t56 = (v6100 * v6050)
   t57 = (v6113 ^ v6111)
   t58 = (v6117 * v6111)
   t59 = (v6128 >> 0x3c)
   t60 = (v6137 >> 0x20)
   t61 = (v6139 >> (zext<64>(extract<7:0>(v6130)) & 0x3f))
   t62 = (v6146 ^ v6124)
   t63 = (v6153 * v6111)
   t64 = (v6160 ^ v6107)
   t65 = (v6171 ^ v6164)
   t66 = (v6052 ^ v6180)
   t67 = (v6182 * v6180)
   t68 = (v6193 >> 0x3c)
   t69 = (v6202 >> 0x20)
   t70 = (v6204 >> (zext<64>(extract<7:0>(v6195)) & 0x3f))
   t71 = (v6211 ^ v6189)
   t72 = (v6218 * v6180)
   t73 = (v6225 ^ v6107)
   t74 = (v6238 ^ v6236)
   t75 = (v6242 * v6236)
   t76 = (v6253 >> 0x3c)
   t77 = (v6262 >> 0x20)
   t78 = (v6264 >> (zext<64>(extract<7:0>(v6255)) & 0x3f))
   t79 = (v6278 ^ v6229)
   t80 = (v6280 | v6173)
   t81 = (v6271 ^ v6249)
   t82 = (v6294 * v6236)
   t83 = (v6301 ^ v6107)
   t84 = (v6312 ^ v6305)
   t85 = (v6314 | v6287)
   t86 = concat(0x0, ((v6369 == 1) ? 0x1 : 0x0))
   t87 = (v6377 ^ v6375)
   t88 = (v6379 * v6375)
   t89 = (v6390 >> 0x3c)
   t90 = (v6399 >> 0x20)
   t91 = (v6401 >> (zext<64>(extract<7:0>(v6392)) & 0x3f))
   t92 = (v6408 ^ v6386)
   t93 = (v6435 * v6375)
   t94 = (v6442 ^ v6107)
   t95 = (v6484 ^ v6482)
   t96 = (v6486 * v6482)
   t97 = (v6497 >> 0x3c)
   t98 = (v6506 >> 0x20)
   t99 = (v6508 >> (zext<64>(extract<7:0>(v6499)) & 0x3f))
  t100 = (v6522 + v6474)
  t101 = (v6515 ^ v6493)
  t102 = (v6532 * v6482)
  t103 = (v6545 ^ v6543)
  t104 = (v6547 * v6543)
  t105 = (v6558 >> 0x3c)
  t106 = (v6567 >> 0x20)
  t107 = (v6569 >> (zext<64>(extract<7:0>(v6560)) & 0x3f))
  t108 = (v6576 ^ v6554)
  t109 = (v6583 * v6543)
  t110 = (v6590 ^ v6539)
  t111 = (v6601 ^ v6594)
  t112 = (v6612 ^ v6610)
  t113 = (v6614 * v6610)
  t114 = (v6625 >> 0x3c)
  t115 = (v6634 >> 0x20)
  t116 = (v6636 >> (zext<64>(extract<7:0>(v6627)) & 0x3f))
  t117 = (v6643 ^ v6621)
  t118 = (v6650 * v6610)
  t119 = (v6657 ^ v6539)
  t120 = (v6668 ^ v6661)
  t121 = (v6679 ^ v6677)
  t122 = (v6681 * v6677)
  t123 = (v6692 >> 0x3c)
  t124 = (v6688 >> 0x20)
  t125 = (v6703 >> (zext<64>(extract<7:0>(v6696)) & 0x3f))
  t126 = (v6670 | v6603)
  t127 = (v6710 ^ v6694)
  t128 = (v6724 * v6677)
  t129 = (v6731 ^ v6539)
  t130 = (v6742 ^ v6735)
  t131 = (v6744 | v6717)
  t132 = concat(0x0, ((v6808 == 1) ? 0x1 : 0x0))
  t133 = zext<?>(v6814)
  t134 = (v7089 - v7081)
  t135 = (v7091 + v7110)
  t136 = (v7517 + v7091)
  t137 = (v7711 - v7713)
  t138 = (v7760 - v7713)
  t139 = (v7806 - v7770)
  t140 = (v7882 | v7884)
  t141 = (v7554 + v7884)
  t142 = (v7893 - v7886)
  t143 = (v7905 & v7907)
  t144 = (v7895 & v7907)
  t145 = (v7884 >> 0x26)
  t146 = zext<?>(v7939)
  t147 = zext<?>(v7955)
  t148 = (v7897 & v7907)
  t149 = zext<?>(v7979)
  t150 = (v7980 << 0x26)
  t151 = (v7964 - v7995)
  t152 = (v7997 + v7988)
  t153 = (v8164 - v7742)
  t154 = (v8166 - v7733)
  t155 = (v8184 + v8182)
  t156 = (v8194 | v5786)
  t157 = (v8196 | v5746)
  t158 = concat(0x7fff001ff0, ((v8223 == 0) ? 0x1 : 0x0))
  t159 = concat(0x7fff001ff0, (((v8223 == 0) ? 0x1 : 0x0) | 0x1))
  t160 = concat(0x7fff001ff0, ((((v8223 == 0) ? 0x1 : 0x0) | 0x1) & 0xf3))
  t161 = zext<?>(v8242)
  t162 = (v8245 * v8186)
  t163 = (v8258 - v8252)
  t164 = (v8274 + v8266)
  t165 = (v8252 + v7752)
  t166 = (v8324 - v8306)
  t167 = (v8326 + v8345)
  t168 = zext<?>(v8355)
  t169 = zext<?>(v8360)
  t170 = zext<?>(v8370)
  t171 = zext<?>(v8373)
  t172 = zext<?>(v8381)
  t173 = zext<?>(v8390)
  t174 = zext<?>(v8399)
  t175 = zext<?>(v8407)
  t176 = zext<?>(v8416)
  t177 = zext<?>(v8419)
  t178 = zext<?>(v8428)
  t179 = (v8436 >> 0x1a)
  t180 = zext<?>(v8445)
  t181 = zext<?>(v8448)
  t182 = (v8463 >> 0x19)
  t183 = zext<?>(v8472)
  t184 = concat(0x0, (((~(v8489) & ~(v8493)) == 1) ? 0x1 : 0x0))
  t185 = zext<?>(v8505)
  t186 = zext<?>(v8516)
  t187 = zext<?>(v8525)
  t188 = (v8526 << 0x1a)
  t189 = (v8429 | v8536)
  t190 = zext<?>(v8550)
  t191 = zext<?>(v8558)
  t192 = (v8566 >> 0x34)
  t193 = (v8353 >> 0x33)
  t194 = zext<?>(v8582)
  t195 = concat(0x0, (((~(v8599) & ~(v8603)) == 1) ? 0x1 : 0x0))
  t196 = zext<?>(v8624)
  t197 = zext<?>(v8632)
  t198 = concat(0x0, ((v8653 == 1) ? 0x1 : 0x0))
  t199 = zext<?>(v8657)
  t200 = zext<?>(v8665)
  t201 = zext<?>(v8673)
  t202 = concat(extract<63:16>(v8568), (extract<15:0>(v8568) + zext<?>(v8683)))
  t203 = zext<?>(v8773)
  t204 = (v8543 & v8782)
  t205 = zext<?>(v8791)
  t206 = (v8792 << 0x34)
  t207 = (v8784 + v8800)
  t208 = (v8807 + v8827)
  t209 = (v8815 + v8326)
  t210 = (v9016 + v6446)
  t211 = extract<63:56>(v2048)
  t212 = extract<55:48>(v2048)
  t213 = extract<47:40>(v2048)
  t214 = extract<39:32>(v2048)
  t215 = extract<31:24>(v2048)
  t216 = extract<23:16>(v2048)
  t217 = extract<15:8>(v2048)
  t218 = extract<63:56>(v2050)
  t219 = extract<55:48>(v2050)
  t220 = extract<47:40>(v2050)
  t221 = extract<39:32>(v2050)
  t222 = extract<31:24>(v2050)
  t223 = extract<23:16>(v2050)
  t224 = extract<15:8>(v2050)
  t225 = extract<63:56>(v2054)
  t226 = extract<55:48>(v2054)
  t227 = extract<47:40>(v2054)
  t228 = extract<39:32>(v2054)
  t229 = extract<31:24>(v2054)
  t230 = extract<23:16>(v2054)
  t231 = extract<15:8>(v2054)
  t232 = extract<63:56>(v2058)
  t233 = extract<55:48>(v2058)
  t234 = extract<47:40>(v2058)
  t235 = extract<39:32>(v2058)
  t236 = extract<31:24>(v2058)
  t237 = extract<23:16>(v2058)
  t238 = extract<15:8>(v2058)
  t239 = extract<63:56>(v2056)
  t240 = extract<55:48>(v2056)
  t241 = extract<47:40>(v2056)
  t242 = extract<39:32>(v2056)
  t243 = extract<31:24>(v2056)
  t244 = extract<23:16>(v2056)
  t245 = extract<15:8>(v2056)
  t246 = extract<63:56>(v2051)
  t247 = extract<55:48>(v2051)
  t248 = extract<47:40>(v2051)
  t249 = extract<39:32>(v2051)
  t250 = extract<31:24>(v2051)
  t251 = extract<23:16>(v2051)
  t252 = extract<15:8>(v2051)
  t253 = extract<63:56>(v2053)
  t254 = extract<55:48>(v2053)
  t255 = extract<47:40>(v2053)
  t256 = extract<39:32>(v2053)
  t257 = extract<31:24>(v2053)
  t258 = extract<23:16>(v2053)
  t259 = extract<15:8>(v2053)
  t260 = extract<63:56>(v2055)
  t261 = extract<55:48>(v2055)
  t262 = extract<47:40>(v2055)
  t263 = extract<39:32>(v2055)
  t264 = extract<31:24>(v2055)
  t265 = extract<23:16>(v2055)
  t266 = extract<15:8>(v2055)
  t267 = extract<63:56>(v2057)
  t268 = extract<55:48>(v2057)
  t269 = extract<47:40>(v2057)
  t270 = extract<39:32>(v2057)
  t271 = extract<31:24>(v2057)
  t272 = extract<23:16>(v2057)
  t273 = extract<15:8>(v2057)
  t274 = extract<63:56>(v2403)
  t275 = extract<55:48>(v2403)
  t276 = extract<47:40>(v2403)
  t277 = extract<39:32>(v2403)
  t278 = extract<31:24>(v2403)
  t279 = extract<23:16>(v2403)
  t280 = extract<15:8>(v2403)
  t281 = extract<63:56>(v2059)
  t282 = extract<55:48>(v2059)
  t283 = extract<47:40>(v2059)
  t284 = extract<39:32>(v2059)
  t285 = extract<31:24>(v2059)
  t286 = extract<23:16>(v2059)
  t287 = extract<15:8>(v2059)
  t288 = extract<63:56>(v2049)
  t289 = extract<55:48>(v2049)
  t290 = extract<47:40>(v2049)
  t291 = extract<39:32>(v2049)
  t292 = extract<31:24>(v2049)
  t293 = extract<23:16>(v2049)
  t294 = extract<15:8>(v2049)
  t295 = extract<63:56>(v3031)
  t296 = extract<55:48>(v3031)
  t297 = extract<47:40>(v3031)
  t298 = extract<39:32>(v3031)
  t299 = extract<31:24>(v3031)
  t300 = extract<23:16>(v3031)
  t301 = extract<15:8>(v3031)
  t302 = extract<63:56>(v3044)
  t303 = extract<55:48>(v3044)
  t304 = extract<47:40>(v3044)
  t305 = extract<39:32>(v3044)
  t306 = extract<31:24>(v3044)
  t307 = extract<23:16>(v3044)
  t308 = extract<15:8>(v3044)
  t309 = extract<63:56>(v3070)
  t310 = extract<55:48>(v3070)
  t311 = extract<47:40>(v3070)
  t312 = extract<39:32>(v3070)
  t313 = extract<31:24>(v3070)
  t314 = extract<23:16>(v3070)
  t315 = extract<15:8>(v3070)
  t316 = extract<63:56>(v3083)
  t317 = extract<55:48>(v3083)
  t318 = extract<47:40>(v3083)
  t319 = extract<39:32>(v3083)
  t320 = extract<31:24>(v3083)
  t321 = extract<23:16>(v3083)
  t322 = extract<15:8>(v3083)
  t323 = extract<63:56>(v3109)
  t324 = extract<55:48>(v3109)
  t325 = extract<47:40>(v3109)
  t326 = extract<39:32>(v3109)
  t327 = extract<31:24>(v3109)
  t328 = extract<23:16>(v3109)
  t329 = extract<15:8>(v3109)
  t330 = extract<63:56>(v3122)
  t331 = extract<55:48>(v3122)
  t332 = extract<47:40>(v3122)
  t333 = extract<39:32>(v3122)
  t334 = extract<31:24>(v3122)
  t335 = extract<23:16>(v3122)
  t336 = extract<15:8>(v3122)
  t337 = extract<63:56>(v3135)
  t338 = extract<55:48>(v3135)
  t339 = extract<47:40>(v3135)
  t340 = extract<39:32>(v3135)
  t341 = extract<31:24>(v3135)
  t342 = extract<23:16>(v3135)
  t343 = extract<15:8>(v3135)
  t344 = extract<63:56>(v3148)
  t345 = extract<55:48>(v3148)
  t346 = extract<47:40>(v3148)
  t347 = extract<39:32>(v3148)
  t348 = extract<31:24>(v3148)
  t349 = extract<23:16>(v3148)
  t350 = extract<15:8>(v3148)
  t351 = extract<63:56>(v3161)
  t352 = extract<55:48>(v3161)
  t353 = extract<47:40>(v3161)
  t354 = extract<39:32>(v3161)
  t355 = extract<31:24>(v3161)
  t356 = extract<23:16>(v3161)
  t357 = extract<15:8>(v3161)
  t358 = extract<63:56>(v3174)
  t359 = extract<55:48>(v3174)
  t360 = extract<47:40>(v3174)
  t361 = extract<39:32>(v3174)
  t362 = extract<31:24>(v3174)
  t363 = extract<23:16>(v3174)
  t364 = extract<15:8>(v3174)
  t365 = extract<63:56>(v5746)
  t366 = extract<55:48>(v5746)
  t367 = extract<47:40>(v5746)
  t368 = extract<39:32>(v5746)
  t369 = extract<31:24>(v5746)
  t370 = extract<23:16>(v5746)
  t371 = extract<15:8>(v5746)
  t372 = extract<63:56>(v5786)
  t373 = extract<55:48>(v5786)
  t374 = extract<47:40>(v5786)
  t375 = extract<39:32>(v5786)
  t376 = extract<31:24>(v5786)
  t377 = extract<23:16>(v5786)
  t378 = extract<15:8>(v5786)
  t379 = extract<63:56>(v5866)
  t380 = extract<55:48>(v5866)
  t381 = extract<47:40>(v5866)
  t382 = extract<39:32>(v5866)
  t383 = extract<31:24>(v5866)
  t384 = extract<23:16>(v5866)
  t385 = extract<15:8>(v5866)
  t386 = extract<63:56>(v6446)
  t387 = extract<55:48>(v6446)
  t388 = extract<47:40>(v6446)
  t389 = extract<39:32>(v6446)
  t390 = extract<31:24>(v6446)
  t391 = extract<23:16>(v6446)
  t392 = extract<15:8>(v6446)
  t393 = (extract<31:0>(v6812) | 0x1)
  t394 = extract<63:56>(v7091)
  t395 = extract<55:48>(v7091)
  t396 = extract<47:40>(v7091)
  t397 = extract<39:32>(v7091)
  t398 = extract<31:24>(v7091)
  t399 = extract<23:16>(v7091)
  t400 = extract<15:8>(v7091)
  t401 = extract<63:56>(v7863)
  t402 = extract<55:48>(v7863)
  t403 = extract<47:40>(v7863)
  t404 = extract<39:32>(v7863)
  t405 = extract<31:24>(v7863)
  t406 = extract<23:16>(v7863)
  t407 = extract<15:8>(v7863)
  t408 = (0x180 | extract<31:0>(v7923))
  t409 = (v7916 - v7909)
  t410 = ((0x180 + extract<31:0>(v7923)) + zext<?>(v7949))
  t411 = (v7916 - v7964)
  t412 = (v7955 - (v7939 + zext<?>(v7973)))
  t413 = ((((v8223 == 0) ? 0x1 : 0x0) | 0x1) & 0xf3)
  t414 = zext<?>(v8241)
  t415 = extract<63:56>(v8326)
  t416 = extract<55:48>(v8326)
  t417 = extract<47:40>(v8326)
  t418 = extract<39:32>(v8326)
  t419 = extract<31:24>(v8326)
  t420 = extract<23:16>(v8326)
  t421 = extract<15:8>(v8326)
  t422 = extract<31:0>(v8353)
  t423 = (v8355 & 0x3ffffff)
  t424 = (v8370 & 0x355043)
  t425 = (v8373 + v8373)
  t426 = (0x355043 + extract<31:0>(v8353))
  t427 = (v8390 & 0x3ffffff)
  t428 = -(v8381)
  t429 = extract<31:0>((v8353 + v8408))
  t430 = (v8416 + 0x355043)
  t431 = (v8419 & 0x3ffffff)
  t432 = extract<31:0>(v8438)
  t433 = (v8445 & 0x3ffffff)
  t434 = extract<31:24>(v8448)
  t435 = extract<23:16>(v8448)
  t436 = extract<15:8>(v8448)
  t437 = (extract<31:0>(v8465) & 0x124dda8)
  t438 = (v8428 - v8399)
  t439 = (v8399 - v8360)
  t440 = ((extract<31:0>(v8438) + 0x926ed4) + zext<?>(v8499))
  t441 = (v8505 - v8472)
  t442 = (v8516 - extract<31:0>(v8495))
  t443 = (v8525 & 0x3ffffff)
  t444 = (v8505 & 0x3ffffff)
  t445 = (extract<31:0>(v8575) & 0x492)
  t446 = (v8550 - v8558)
  t447 = (v8472 | extract<31:0>(v8495))
  t448 = -(v8624)
  t449 = (v8632 & 0x3ffffff)
  t450 = (extract<31:0>(v8655) & extract<31:0>(v8495))
  t451 = (v8657 | extract<31:0>(v8605))
  t452 = (v8665 | v8582)
  t453 = (v8558 - v8448)
  t454 = extract<63:56>(v8717)
  t455 = extract<55:48>(v8717)
  t456 = extract<47:40>(v8717)
  t457 = extract<39:32>(v8717)
  t458 = extract<31:24>(v8717)
  t459 = extract<23:16>(v8717)
  t460 = extract<15:8>(v8717)
  t461 = extract<63:56>(v8017)
  t462 = extract<55:48>(v8017)
  t463 = extract<47:40>(v8017)
  t464 = extract<39:32>(v8017)
  t465 = extract<31:24>(v8017)
  t466 = extract<23:16>(v8017)
  t467 = extract<15:8>(v8017)
  t468 = extract<63:56>(v8296)
  t469 = extract<55:48>(v8296)
  t470 = extract<47:40>(v8296)
  t471 = extract<39:32>(v8296)
  t472 = extract<31:24>(v8296)
  t473 = extract<23:16>(v8296)
  t474 = extract<15:8>(v8296)
  t475 = (extract<31:0>(v8765) - v8673)
  t476 = (v8773 + 0x249)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x140221c76: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141ad8c26: mov rbp, rsp
    rbp = v2770;

    // 0x141ad8c30: mov rsi, qword ptr [r12 + 0xa8]
    rsi = v2315;

    // 0x141ad8c3c: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2406;

    // 0x141ad8c48: mov r15, qword ptr [r12 + 0x198]
    r15 = v2731;

    // 0x141ad8c62: mov rdi, rdx
    rdi = v2837;

    // 0x141ad8c77: mov rcx, r11
    rcx = v2843;

    // 0x141ad8c9a: or rcx, rax
    rcx = v2871;

    // 0x141ad8ce1: mov rax, rcx
    rax = v2901;

    // 0x141ad8ceb: mov r13, rdi
    r13 = v2839;

    // 0x141ad8cf2: mov rcx, qword ptr [r12]
    rcx = v2710;

    // 0x141ad8cfd: mov rcx, qword ptr [r12 + 8]
    rcx = v2048;

    // 0x141ad8d06: mov rcx, qword ptr [r12 + 0x30]
    rcx = v2050;

    // 0x141ad8d1b: mov rcx, qword ptr [r12 + 0x50]
    rcx = v2054;

    // 0x141ad8d24: mov rcx, qword ptr [r12 + 0x88]
    rcx = v2058;

    // 0x141ad8d33: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2390;

    // 0x141ad8d42: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v2051;

    // 0x141ad8d51: mov rcx, qword ptr [r12 + 0xf8]
    rcx = v2053;

    // 0x141ad8d60: mov rcx, qword ptr [r12 + 0x100]
    rcx = v2055;

    // 0x141ad8d6c: mov rcx, qword ptr [r12 + 0x120]
    rcx = v2057;

    // 0x141ad8d7b: mov rcx, qword ptr [r12 + 0x158]
    rcx = v2059;

    // 0x141ad8d8a: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2049;

    // 0x141ad8da8: mov rdx, rcx
    rdx = v3187;

    // 0x141ad8dab: mov r10, rcx
    r10 = v3187;

    // 0x141ad8dae: xor rdx, rax
    rdx = v3189;

    // 0x141ad8db5: mov rcx, rdx
    rcx = v3202;

    // 0x141ad8dbc: mov rsi, rdx
    rsi = v3202;

    // 0x141ad8dd3: mov r8, r10
    r8 = v3193;

    // 0x141ad8dd6: xor r8, rdi
    r8 = v3238;

    // 0x141ad8ddd: mov rcx, r8
    rcx = v3249;

    // 0x141ad8de4: mov rdx, r8
    rdx = v3249;

    // 0x141ad8dfc: mov rbx, rsi
    rbx = v3278;

    // 0x141ad8e09: mov rsi, r10
    rsi = v3193;

    // 0x141ad8e0c: mov rdi, r10
    rdi = v3193;

    // 0x141ad8e0f: xor rdi, rax
    rdi = v3302;

    // 0x141ad8e16: mov rcx, rdi
    rcx = v3315;

    // 0x141ad8e1d: mov r8, rdi
    r8 = v3315;

    // 0x141ad8e59: mov r14, rax
    r14 = v3393;

    // 0x141ad8e62: or rdx, rcx
    rdx = v3346;

    // 0x141ad8e72: mov rdi, r10
    rdi = v3193;

    // 0x141ad8e75: xor rdi, rdx
    rdi = v3430;

    // 0x141ad8e7c: mov rcx, rdi
    rcx = v3441;

    // 0x141ad8e83: mov r8, rdi
    r8 = v3441;

    // 0x141ad8ea9: mov r10, rdx
    r10 = v3505;

    // 0x141ad8eba: mov r8, rsi
    r8 = v3304;

    // 0x141ad8ebd: xor r8, rdi
    r8 = v3509;

    // 0x141ad8ec4: mov rcx, r8
    rcx = v3531;

    // 0x141ad8ecb: mov rdx, r8
    rdx = v3531;

    // 0x141ad8eed: mov rdi, rsi
    rdi = v3304;

    // 0x141ad8ef0: xor rdi, rax
    rdi = v3589;

    // 0x141ad8ef7: mov rcx, rdi
    rcx = v3600;

    // 0x141ad8efe: mov r8, rdi
    r8 = v3600;

    // 0x141ad8f1f: imul r9, r10
    r9 = v2981;

    // 0x141ad8f35: mov r13, r15
    r13 = v3683;

    // 0x141ad8f3c: mov rdx, qword ptr [rbp - 8]
    rdx = v3057;

    // 0x141ad8f40: mov rcx, rdx
    rcx = v3703;

    // 0x141ad8f50: mov rdi, rdx
    rdi = v3703;

    // 0x141ad8f59: mov r8, r11
    r8 = v2843;

    // 0x141ad8f5f: mov r10, rdx
    r10 = v3703;

    // 0x141ad8f62: mov r9, r8
    r9 = v3735;

    // 0x141ad8f78: mov r15, r8
    r15 = v3764;

    // 0x141ad8f85: mov rdx, rax
    rdx = v3707;

    // 0x141ad8f9c: mov r13, r10
    r13 = v3743;

    // 0x141ad8f9f: mov r12, r10
    r12 = v3743;

    // 0x141ad8fa6: sub r13, r11
    r13 = v3823;

    // 0x141ad8faf: mov rax, r13
    rax = v3834;

    // 0x141ad8fb5: mov r10, rdx
    r10 = v3792;

    // 0x141ad8fdb: mov r11, qword ptr [rbp - 0x38]
    r11 = v2851;

    // 0x141ad8fe7: mov rax, r13
    rax = v3902;

    // 0x141ad9019: mov rcx, r11
    rcx = v3925;

    // 0x141ad904d: mov r9, rdx
    r9 = v4119;

    // 0x141ad9057: mov rcx, r9
    rcx = v4153;

    // 0x141ad905e: mov rax, r9
    rax = v4153;

    // 0x141ad9082: mov r9, rdx
    r9 = v4119;

    // 0x141ad908c: mov rcx, r9
    rcx = v4220;

    // 0x141ad9093: mov rdi, r9
    rdi = v4220;

    // 0x141ad90b1: mov r10, rdx
    r10 = v4119;

    // 0x141ad90bb: mov rcx, r10
    rcx = v4278;

    // 0x141ad90c2: mov rsi, r10
    rsi = v4278;

    // 0x141ad90f4: mov rcx, rdx
    rcx = v4343;

    // 0x141ad90fb: mov r9, rdx
    r9 = v4343;

    // 0x141ad9144: mov rdx, rax
    rdx = v4447;

    // 0x141ad914e: mov rax, qword ptr [rbp - 0x78]
    rax = v3683;

    // 0x141ad9161: mov rcx, qword ptr [rbp - 0x48]
    rcx = v3668;

    // 0x141ad9174: mov r15, qword ptr [rbp - 0x60]
    r15 = v2818;

    // 0x141ad917b: mov r9, qword ptr [rbp - 0x10]
    r9 = v2952;

    // 0x141ad918f: mov r12, qword ptr [rbp - 0x20]
    r12 = v3560;

    // 0x141ad9193: imul rax, r12
    rax = v4516;

    // 0x141ad9197: mov rdi, qword ptr [rbp - 0x50]
    rdi = v3393;

    // 0x141ad919e: mov r14, qword ptr [rbp - 0x18]
    r14 = v2839;

    // 0x141ad9201: imul rcx, r12
    rcx = v4658;

    // 0x141ad920c: mov rax, qword ptr [rbp - 8]
    rax = v3057;

    // 0x141ad9221: mov r8, qword ptr [rbp - 0xa8]
    r8 = v3096;

    // 0x141ad9228: mov rdx, r8
    rdx = v4704;

    // 0x141ad9245: imul rcx, r12
    rcx = v4728;

    // 0x141ad9290: mov rsi, r13
    rsi = v4484;

    // 0x141ad9293: mov r9, qword ptr [rbp - 0xa0]
    r9 = v3148;

    // 0x141ad929a: sub rsi, r9
    rsi = t1;

    // 0x141ad92a1: mov rdi, r10
    rdi = v4708;

    // 0x141ad92a4: sub rdi, r9
    rdi = t2;

    // 0x141ad92a7: sub rdi, rsi
    rdi = v4830;

    // 0x141ad92aa: imul rdx, r12
    rdx = v4804;

    // 0x141ad92ae: add rdx, rdi
    rdx = t3;

    // 0x141ad92b1: mov rcx, qword ptr [rcx + r13]
    rcx = v4682;

    // 0x141ad92bc: add rsi, r9
    rsi = v4814;

    // 0x141ad92e1: mov r10, r15
    r10 = v4495;

    // 0x141ad9333: mov r9, qword ptr [rbp - 0x28]
    r9 = v2792;

    // 0x141ad933a: mov r15, r13
    r15 = v4484;

    // 0x141ad934d: sub r15, rcx
    r15 = v5005;

    // 0x141ad9354: imul rdi, r12
    rdi = v4965;

    // 0x141ad935b: sub rdx, rcx
    rdx = v5029;

    // 0x141ad935e: sub rdx, r15
    rdx = v5037;

    // 0x141ad9367: add rbx, rcx
    rbx = v5061;

    // 0x141ad936a: add rbx, r15
    rbx = v5069;

    // 0x141ad9371: add rbx, rdx
    rbx = v5077;

    // 0x141ad9385: mov r13, r10
    r13 = v4903;

    // 0x141ad9398: mov rcx, r8
    rcx = v4704;

    // 0x141ad939b: sub rcx, r11
    rcx = v5129;

    // 0x141ad93b5: sub rdi, rdx
    rdi = v5156;

    // 0x141ad93c9: add r9, r11
    r9 = v4883;

    // 0x141ad93cc: add r9, rdx
    r9 = v5164;

    // 0x141ad93e0: mov rdi, r11
    rdi = v4883;

    // 0x141ad93e3: xor rdi, rdx
    rdi = v5217;

    // 0x141ad93ea: mov rcx, rdi
    rcx = v5228;

    // 0x141ad93f1: mov r8, rdi
    r8 = v5228;

    // 0x141ad9408: mov r10, r11
    r10 = v4883;

    // 0x141ad940b: xor r10, r9
    r10 = v5264;

    // 0x141ad9412: mov rcx, r10
    rcx = v5275;

    // 0x141ad9419: mov rdi, r10
    rdi = v5275;

    // 0x141ad943b: mov r10, r11
    r10 = v4883;

    // 0x141ad943e: mov rbx, r11
    rbx = v4883;

    // 0x141ad9441: xor r10, r9
    r10 = v5326;

    // 0x141ad9448: mov rcx, r10
    rcx = v5339;

    // 0x141ad944f: mov r11, r10
    r11 = v5339;

    // 0x141ad9487: mov r10, rbx
    r10 = v5330;

    // 0x141ad948a: mov r15, rbx
    r15 = v5330;

    // 0x141ad9494: xor r10, r9
    r10 = v5405;

    // 0x141ad949b: mov rcx, r10
    rcx = v5429;

    // 0x141ad94a2: mov r11, r10
    r11 = v5429;

    // 0x141ad94d5: mov r9, r15
    r9 = v5409;

    // 0x141ad94d8: xor r9, r8
    r9 = v5501;

    // 0x141ad94df: mov rcx, r9
    rcx = v5512;

    // 0x141ad94e6: mov r10, r9
    r10 = v5512;

    // 0x141ad9511: mov rbx, rcx
    rbx = v5573;

    // 0x141ad9522: mov r15, qword ptr [rbp - 0x40]
    r15 = v3070;

    // 0x141ad9526: mov rdi, r15
    rdi = v5595;

    // 0x141ad9529: xor rdi, r9
    rdi = t4;

    // 0x141ad952c: imul rdi, r9
    rdi = t5;

    // 0x141ad9530: mov rcx, rdi
    rcx = v5606;

    // 0x141ad9533: shr rcx, 0x3c
    rcx = t6;

    // 0x141ad9537: mov r8, rdi
    r8 = v5606;

    // 0x141ad953a: shr r8, 0x20
    r8 = t7;

    // 0x141ad953e: shr r8, cl
    r8 = t8;

    // 0x141ad9541: xor r8, rdi
    r8 = t9;

    // 0x141ad954e: mov r11, r15
    r11 = v5595;

    // 0x141ad9551: xor r11, r10
    r11 = t10;

    // 0x141ad9554: imul r11, r10
    r11 = t11;

    // 0x141ad9558: mov rcx, r11
    rcx = v5653;

    // 0x141ad955b: shr rcx, 0x3c
    rcx = t12;

    // 0x141ad955f: mov rdi, r11
    rdi = v5653;

    // 0x141ad9562: shr rdi, 0x20
    rdi = t13;

    // 0x141ad9566: shr rdi, cl
    rdi = t14;

    // 0x141ad9569: imul r8, r9
    r8 = t15;

    // 0x141ad956d: xor rdi, r11
    rdi = t16;

    // 0x141ad9570: imul rdi, r10
    rdi = t17;

    // 0x141ad9574: xor r8, rdi
    r8 = t18;

    // 0x141ad9581: mov r10, r15
    r10 = v5595;

    // 0x141ad9584: xor r10, r9
    r10 = t19;

    // 0x141ad9587: imul r10, r9
    r10 = t20;

    // 0x141ad958b: mov rcx, r10
    rcx = v5715;

    // 0x141ad958e: shr rcx, 0x3c
    rcx = t21;

    // 0x141ad9592: mov r11, r10
    r11 = v5715;

    // 0x141ad9595: shr r11, 0x20
    r11 = t22;

    // 0x141ad9599: shr r11, cl
    r11 = t23;

    // 0x141ad95a6: xor rcx, r8
    rcx = t24;

    // 0x141ad95a9: mov r14, rcx
    r14 = v5746;

    // 0x141ad95b3: xor r11, r10
    r11 = t25;

    // 0x141ad95b6: imul r11, r9
    r11 = t26;

    // 0x141ad95ba: xor r11, rdi
    r11 = t27;

    // 0x141ad95c7: xor rcx, r11
    rcx = t28;

    // 0x141ad95ca: mov r11, rcx
    r11 = v5786;

    // 0x141ad95de: mov r9, r15
    r9 = v5595;

    // 0x141ad95e1: xor r9, r8
    r9 = t29;

    // 0x141ad95e4: imul r9, r8
    r9 = t30;

    // 0x141ad95e8: mov rcx, r9
    rcx = v5817;

    // 0x141ad95eb: shr rcx, 0x3c
    rcx = t31;

    // 0x141ad95ef: mov r10, r9
    r10 = v5817;

    // 0x141ad95f2: shr r10, 0x20
    r10 = t32;

    // 0x141ad95f6: shr r10, cl
    r10 = t33;

    // 0x141ad95f9: xor r10, r9
    r10 = t34;

    // 0x141ad95fc: imul r10, r8
    r10 = t35;

    // 0x141ad9600: xor r10, rdi
    r10 = t36;

    // 0x141ad960d: xor rcx, r10
    rcx = t37;

    // 0x141ad9610: mov r9, rcx
    r9 = v5866;

    // 0x141ad9631: sub r8, rdx
    r8 = v5910;

    // 0x141ad9638: mov rcx, r11
    rcx = v5793;

    // 0x141ad963b: or rcx, r14
    rcx = t38;

    // 0x141ad963e: or rcx, r9
    rcx = t39;

    // 0x141ad9647: sete r12b
    r12 = t40;

    // 0x141ad9658: mov r9, r15
    r9 = v5595;

    // 0x141ad965b: xor r9, rax
    r9 = t41;

    // 0x141ad965e: imul r9, rax
    r9 = t42;

    // 0x141ad9662: mov rcx, r9
    rcx = v5962;

    // 0x141ad9665: shr rcx, 0x3c
    rcx = t43;

    // 0x141ad9669: mov r10, r9
    r10 = v5962;

    // 0x141ad966c: shr r10, 0x20
    r10 = t44;

    // 0x141ad9670: shr r10, cl
    r10 = t45;

    // 0x141ad9673: xor r10, r9
    r10 = t46;

    // 0x141ad9676: imul r10, rax
    r10 = t47;

    // 0x141ad967a: xor r10, rdi
    r10 = t48;

    // 0x141ad967d: add r8, rdx
    r8 = v5886;

    // 0x141ad9680: sub r10, r8
    r10 = v6002;

    // 0x141ad968d: add rax, r10
    rax = t49;

    // 0x141ad96a5: mov r10, qword ptr [rbp - 0x98]
    r10 = v3044;

    // 0x141ad96ac: mov r9, r10
    r9 = v6052;

    // 0x141ad96af: xor r9, rdx
    r9 = t50;

    // 0x141ad96b2: imul r9, rdx
    r9 = t51;

    // 0x141ad96b6: mov rcx, r9
    rcx = v6063;

    // 0x141ad96b9: shr rcx, 0x3c
    rcx = t52;

    // 0x141ad96bd: mov rdi, r9
    rdi = v6063;

    // 0x141ad96c0: shr rdi, 0x20
    rdi = t53;

    // 0x141ad96c4: shr rdi, cl
    rdi = t54;

    // 0x141ad96c7: add rax, r8
    rax = v6009;

    // 0x141ad96ca: xor rdi, r9
    rdi = t55;

    // 0x141ad96cd: imul rdi, rdx
    rdi = t56;

    // 0x141ad96db: mov r8, r10
    r8 = v6052;

    // 0x141ad96de: mov r11, r10
    r11 = v6052;

    // 0x141ad96e1: xor r8, rdx
    r8 = t57;

    // 0x141ad96e4: imul r8, rdx
    r8 = t58;

    // 0x141ad96e8: mov rcx, r8
    rcx = v6124;

    // 0x141ad96eb: shr rcx, 0x3c
    rcx = t59;

    // 0x141ad96ef: mov r9, r8
    r9 = v6124;

    // 0x141ad96f2: shr r9, 0x20
    r9 = t60;

    // 0x141ad96f6: shr r9, cl
    r9 = t61;

    // 0x141ad96f9: xor r9, r8
    r9 = t62;

    // 0x141ad96fc: imul r9, rdx
    r9 = t63;

    // 0x141ad9700: xor r9, rdi
    r9 = t64;

    // 0x141ad970d: xor rdx, r9
    rdx = t65;

    // 0x141ad971a: xor r10, r9
    r10 = t66;

    // 0x141ad971d: imul r10, r9
    r10 = t67;

    // 0x141ad9721: mov rcx, r10
    rcx = v6189;

    // 0x141ad9724: shr rcx, 0x3c
    rcx = t68;

    // 0x141ad9728: mov r8, r10
    r8 = v6189;

    // 0x141ad972b: shr r8, 0x20
    r8 = t69;

    // 0x141ad972f: shr r8, cl
    r8 = t70;

    // 0x141ad9732: xor r8, r10
    r8 = t71;

    // 0x141ad9735: imul r8, r9
    r8 = t72;

    // 0x141ad9739: xor r8, rdi
    r8 = t73;

    // 0x141ad9746: mov r10, r11
    r10 = v6115;

    // 0x141ad9749: mov r14, r11
    r14 = v6115;

    // 0x141ad974c: xor r10, r9
    r10 = t74;

    // 0x141ad974f: imul r10, r9
    r10 = t75;

    // 0x141ad9753: mov rcx, r10
    rcx = v6249;

    // 0x141ad9756: shr rcx, 0x3c
    rcx = t76;

    // 0x141ad975a: mov r11, r10
    r11 = v6249;

    // 0x141ad975d: shr r11, 0x20
    r11 = t77;

    // 0x141ad9761: shr r11, cl
    r11 = t78;

    // 0x141ad976e: xor rcx, r8
    rcx = t79;

    // 0x141ad9771: or rcx, rdx
    rcx = t80;

    // 0x141ad9774: xor r11, r10
    r11 = t81;

    // 0x141ad9777: imul r11, r9
    r11 = t82;

    // 0x141ad977b: xor r11, rdi
    r11 = t83;

    // 0x141ad9788: xor r8, r11
    r8 = t84;

    // 0x141ad979a: sub rdx, rax
    rdx = v6330;

    // 0x141ad97ac: or r8, rcx
    r8 = t85;

    // 0x141ad97af: sete r9b
    r9 = t86;

    // 0x141ad97b3: mov r10, r9
    r10 = v6371;

    // 0x141ad97c0: mov r9, r14
    r9 = v6240;

    // 0x141ad97c3: xor r9, r8
    r9 = t87;

    // 0x141ad97c6: imul r9, r8
    r9 = t88;

    // 0x141ad97ca: mov rcx, r9
    rcx = v6386;

    // 0x141ad97cd: shr rcx, 0x3c
    rcx = t89;

    // 0x141ad97d1: mov r11, r9
    r11 = v6386;

    // 0x141ad97d4: shr r11, 0x20
    r11 = t90;

    // 0x141ad97d8: shr r11, cl
    r11 = t91;

    // 0x141ad97de: mov r14, r10
    r14 = v6415;

    // 0x141ad97e5: xor r11, r9
    r11 = t92;

    // 0x141ad97e8: imul r11, r8
    r11 = t93;

    // 0x141ad97ec: xor r11, rdi
    r11 = t94;

    // 0x141ad97f6: mov r8, r11
    r8 = v6446;

    // 0x141ad97f9: sub r8, rax
    r8 = v6464;

    // 0x141ad97fc: sub r8, rdx
    r8 = v6466;

    // 0x141ad9809: mov r10, r15
    r10 = v5595;

    // 0x141ad980c: xor r10, r9
    r10 = t95;

    // 0x141ad980f: imul r10, r9
    r10 = t96;

    // 0x141ad9813: mov rcx, r10
    rcx = v6493;

    // 0x141ad9816: shr rcx, 0x3c
    rcx = t97;

    // 0x141ad981a: mov rdi, r10
    rdi = v6493;

    // 0x141ad981d: shr rdi, 0x20
    rdi = t98;

    // 0x141ad9821: shr rdi, cl
    rdi = t99;

    // 0x141ad982e: add rsi, r8
    rsi = t100;

    // 0x141ad9831: xor rdi, r10
    rdi = t101;

    // 0x141ad9834: imul rdi, r9
    rdi = t102;

    // 0x141ad9842: mov r9, r15
    r9 = v5595;

    // 0x141ad9845: xor r9, r8
    r9 = t103;

    // 0x141ad9848: imul r9, r8
    r9 = t104;

    // 0x141ad984c: mov rcx, r9
    rcx = v6554;

    // 0x141ad984f: shr rcx, 0x3c
    rcx = t105;

    // 0x141ad9853: mov r10, r9
    r10 = v6554;

    // 0x141ad9856: shr r10, 0x20
    r10 = t106;

    // 0x141ad985a: shr r10, cl
    r10 = t107;

    // 0x141ad985d: xor r10, r9
    r10 = t108;

    // 0x141ad9860: imul r10, r8
    r10 = t109;

    // 0x141ad9864: xor r10, rdi
    r10 = t110;

    // 0x141ad9871: xor r8, r10
    r8 = t111;

    // 0x141ad987e: mov r10, r15
    r10 = v5595;

    // 0x141ad9881: xor r10, r9
    r10 = t112;

    // 0x141ad9884: imul r10, r9
    r10 = t113;

    // 0x141ad9888: mov rcx, r10
    rcx = v6621;

    // 0x141ad988b: shr rcx, 0x3c
    rcx = t114;

    // 0x141ad988f: mov r11, r10
    r11 = v6621;

    // 0x141ad9892: shr r11, 0x20
    r11 = t115;

    // 0x141ad9896: shr r11, cl
    r11 = t116;

    // 0x141ad9899: xor r11, r10
    r11 = t117;

    // 0x141ad989c: imul r11, r9
    r11 = t118;

    // 0x141ad98a0: xor r11, rdi
    r11 = t119;

    // 0x141ad98ad: xor r9, r11
    r9 = t120;

    // 0x141ad98ba: mov r11, r15
    r11 = v5595;

    // 0x141ad98bd: xor r11, r10
    r11 = t121;

    // 0x141ad98c0: imul r11, r10
    r11 = t122;

    // 0x141ad98c4: mov rcx, r11
    rcx = v6688;

    // 0x141ad98c7: mov rbx, r11
    rbx = v6688;

    // 0x141ad98ca: shr rcx, 0x3c
    rcx = t123;

    // 0x141ad98ce: shr r11, 0x20
    r11 = t124;

    // 0x141ad98d2: shr r11, cl
    r11 = t125;

    // 0x141ad98d5: or r9, r8
    r9 = t126;

    // 0x141ad98d8: xor r11, rbx
    r11 = t127;

    // 0x141ad98db: imul r11, r10
    r11 = t128;

    // 0x141ad98df: xor r11, rdi
    r11 = t129;

    // 0x141ad98ec: xor rcx, r11
    rcx = t130;

    // 0x141ad98f3: mov r8, qword ptr [rbp - 0x18]
    r8 = v2839;

    // 0x141ad9901: add r11, rax
    r11 = v6092;

    // 0x141ad990e: sub rdi, r11
    rdi = v6776;

    // 0x141ad991d: or rcx, r9
    rcx = t131;

    // 0x141ad9925: sete cl
    rcx = t132;

    // 0x141ad9928: or ecx, dword ptr [rbp - 0x20]
    rcx = t133;

    // 0x141ad992e: mov rbx, rcx
    rbx = v6822;

    // 0x141ad993f: mov r10, qword ptr [rbp - 0x68]
    r10 = v3304;

    // 0x141ad9943: xor r10, r8
    r10 = v6842;

    // 0x141ad994a: mov rcx, r10
    rcx = v6853;

    // 0x141ad9951: mov r9, r10
    r9 = v6853;

    // 0x141ad9966: sub r9, rax
    r9 = v6893;

    // 0x141ad9969: sub r9, rdx
    r9 = v6900;

    // 0x141ad996c: sub r9, rsi
    r9 = v6908;

    // 0x141ad996f: sub r9, rdi
    r9 = v6916;

    // 0x141ad997f: add r11, qword ptr [rbp - 0xb0]
    r11 = v3018;

    // 0x141ad9986: add r11, rdi
    r11 = v6942;

    // 0x141ad999a: add r11, rax
    r11 = v6964;

    // 0x141ad99a1: mov rdi, qword ptr [rbp - 0x58]
    rdi = v2805;

    // 0x141ad99a5: mov rsi, rdi
    rsi = v6991;

    // 0x141ad99b6: mov rax, rsi
    rax = v6995;

    // 0x141ad99bc: mov rcx, rax
    rcx = v7006;

    // 0x141ad99c7: mov rdx, rdi
    rdx = v6991;

    // 0x141ad99ca: mov rax, rdi
    rax = v6991;

    // 0x141ad99ec: mov r15, rax
    r15 = v7049;

    // 0x141ad9a04: mov rax, qword ptr [rbp - 0x30]
    rax = v3031;

    // 0x141ad9a08: sub rax, r14
    rax = t134;

    // 0x141ad9a19: lea r13, [rax + r11]
    r13 = t135;

    // 0x141ad9a22: or r12, qword ptr [rbp - 0x50]
    r12 = v5892;

    // 0x141ad9a2a: add r15, rcx
    r15 = v7011;

    // 0x141ad9a54: mov rbx, r15
    rbx = v7136;

    // 0x141ad9a5b: mov rsi, r15
    rsi = v7136;

    // 0x141ad9a9e: mov rcx, r15
    rcx = v7136;

    // 0x141ad9b11: sub r11, r13
    r11 = v7110;

    // 0x141ad9b14: mov rdx, r11
    rdx = v7517;

    // 0x141ad9b17: add r11, qword ptr [rbp - 0x30]
    r11 = t136;

    // 0x141ad9b1b: mov rbx, qword ptr [rbp - 0x60]
    rbx = v2818;

    // 0x141ad9b27: mov r10, qword ptr [rbp - 0xe0]
    r10 = v4858;

    // 0x141ad9b2e: mov rax, r10
    rax = v7554;

    // 0x141ad9b3d: add r13, r14
    r13 = v7081;

    // 0x141ad9b40: mov r8, qword ptr [rbp - 0x20]
    r8 = v7118;

    // 0x141ad9b48: sub r11, r9
    r11 = v7527;

    // 0x141ad9b4b: sub rax, r9
    rax = v7581;

    // 0x141ad9b4e: add r13, r9
    r13 = v7589;

    // 0x141ad9b51: mov rsi, qword ptr [rbp - 8]
    rsi = v6340;

    // 0x141ad9b55: or rsi, qword ptr [rbp - 0x48]
    rsi = v6415;

    // 0x141ad9b5d: mov r12, qword ptr [rbp - 0x40]
    r12 = v6786;

    // 0x141ad9b61: or rsi, r12
    rsi = v7647;

    // 0x141ad9b68: sub rax, r11
    rax = v7611;

    // 0x141ad9b6b: add r13, r11
    r13 = v7619;

    // 0x141ad9b7b: mov r15, qword ptr [rbp - 0x18]
    r15 = v6822;

    // 0x141ad9b83: add rcx, rax
    rcx = v7678;

    // 0x141ad9b8a: mov r9, qword ptr [rbp - 0x98]
    r9 = v3044;

    // 0x141ad9b91: mov rdi, qword ptr [rbp - 0x110]
    rdi = v3122;

    // 0x141ad9b98: sub r9, rdi
    r9 = t137;

    // 0x141ad9b9b: mov r14, qword ptr [rbp - 0x10]
    r14 = v5573;

    // 0x141ad9b9f: mov rcx, r14
    rcx = v7723;

    // 0x141ad9bbd: mov rbx, qword ptr [rbp - 0x28]
    rbx = v2792;

    // 0x141ad9bc7: mov rdx, r11
    rdx = v7752;

    // 0x141ad9bca: sub rdx, rdi
    rdx = t138;

    // 0x141ad9bcd: add rdi, rcx
    rdi = v7713;

    // 0x141ad9bd0: sub rdx, rcx
    rdx = v7762;

    // 0x141ad9bd7: add rcx, rdx
    rcx = v7786;

    // 0x141ad9bda: sub r9, rcx
    r9 = v7715;

    // 0x141ad9bdd: mov r8, qword ptr [rbp - 0x80]
    r8 = v3135;

    // 0x141ad9be1: sub r8, rdi
    r8 = t139;

    // 0x141ad9be4: lea rcx, [rdi + rdx]
    rcx = v7770;

    // 0x141ad9be8: sub r8, rdx
    r8 = v7808;

    // 0x141ad9beb: mov rdx, r9
    rdx = v7798;

    // 0x141ad9bf6: add rcx, rdx
    rcx = v7816;

    // 0x141ad9bf9: sub r8, rdx
    r8 = v7818;

    // 0x141ad9c00: add r8, rcx
    r8 = v7843;

    // 0x141ad9c07: mov rcx, r10
    rcx = v7554;

    // 0x141ad9c0a: mov r8, qword ptr [rbp - 0x118]
    r8 = v3161;

    // 0x141ad9c11: or rcx, r8
    rcx = t140;

    // 0x141ad9c14: lea r13, [r10 + r8]
    r13 = t141;

    // 0x141ad9c18: mov rdx, r13
    rdx = v7893;

    // 0x141ad9c1b: sub r13, rcx
    r13 = t142;

    // 0x141ad9c1e: mov rcx, r8
    rcx = v7884;

    // 0x141ad9c2b: and rcx, r9
    rcx = t143;

    // 0x141ad9c2e: and rdx, r9
    rdx = t144;

    // 0x141ad9c31: shr r8, 0x26
    r8 = t145;

    // 0x141ad9c3c: or edi, r8d
    rdi = t146;

    // 0x141ad9c42: adc r10d, r8d
    r10 = t147;

    // 0x141ad9c45: and r13, r9
    r13 = t148;

    // 0x141ad9c4b: sbb r10d, edi
    r10 = t149;

    // 0x141ad9c4e: shl r10, 0x26
    r10 = t150;

    // 0x141ad9c52: mov rcx, qword ptr [rbp - 0x128]
    rcx = v3109;

    // 0x141ad9c59: sub r13, rcx
    r13 = t151;

    // 0x141ad9c5c: add r13, r10
    r13 = t152;

    // 0x141ad9c63: add r13, rcx
    r13 = v7995;

    // 0x141ad9c82: mov r10, qword ptr [rbp - 0x60]
    r10 = v2818;

    // 0x141ad9c89: mov r8, qword ptr [rbp - 0x108]
    r8 = v3774;

    // 0x141ad9ca0: mov r8, qword ptr [rbp - 0x38]
    r8 = v4093;

    // 0x141ad9cab: mov r8, qword ptr [rbp - 0x100]
    r8 = v4447;

    // 0x141ad9cb6: mov rdi, qword ptr [rbp - 0x58]
    rdi = v2805;

    // 0x141ad9cba: sub rcx, rdi
    rcx = v8027;

    // 0x141ad9cc1: sub rdx, rdi
    rdx = v8035;

    // 0x141ad9cc4: add rdi, rcx
    rdi = v8095;

    // 0x141ad9cc7: sub rdx, rcx
    rdx = v8099;

    // 0x141ad9cd7: add rcx, r8
    rcx = v8125;

    // 0x141ad9cde: add rcx, rdi
    rcx = v8107;

    // 0x141ad9ce5: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v3148;

    // 0x141ad9cec: sub rcx, rbx
    rcx = t153;

    // 0x141ad9cef: sub rcx, rax
    rcx = t154;

    // 0x141ad9cf2: mov rdx, rcx
    rdx = v8174;

    // 0x141ad9cff: add rcx, rdx
    rcx = t155;

    // 0x141ad9d02: mov r9, qword ptr [rbp - 0xc0]
    r9 = v5866;

    // 0x141ad9d09: or r9, qword ptr [rbp - 0xc8]
    r9 = t156;

    // 0x141ad9d10: mov rdi, r10
    rdi = v8033;

    // 0x141ad9d1e: or r9, qword ptr [rbp - 0xd0]
    r9 = t157;

    // 0x141ad9d25: setne bl
    rbx = t158;

    // 0x141ad9d28: or bl, r8b
    rbx = t159;

    // 0x141ad9d2b: and bl, dl
    rbx = t160;

    // 0x141ad9d2d: movzx r9d, bl
    r9 = t161;

    // 0x141ad9d31: or r9, rsi
    r9 = v8243;

    // 0x141ad9d34: imul r9, rcx
    r9 = t162;

    // 0x141ad9d38: mov rcx, qword ptr [rbp - 0x138]
    rcx = v2923;

    // 0x141ad9d42: sub rcx, r9
    rcx = t163;

    // 0x141ad9d4f: add rax, rcx
    rax = t164;

    // 0x141ad9d52: add r9, r11
    r9 = t165;

    // 0x141ad9d59: add r9, rax
    r9 = v8284;

    // 0x141ad9d6d: mov rax, qword ptr [rbp - 0x88]
    rax = v3174;

    // 0x141ad9d74: sub rax, rcx
    rax = t166;

    // 0x141ad9d88: lea r10, [rax + r8]
    r10 = t167;

    // 0x141ad9d90: mov rdi, qword ptr [rbp - 0x140]
    rdi = v3083;

    // 0x141ad9d97: mov eax, edi
    rax = t168;

    // 0x141ad9d9e: and eax, esi
    rax = t169;

    // 0x141ad9da6: mov ecx, edi
    rcx = t170;

    // 0x141ad9da8: and ecx, r14d
    rcx = t171;

    // 0x141ad9dab: add ecx, ecx
    rcx = t172;

    // 0x141ad9dad: add r14d, edi
    r14 = t173;

    // 0x141ad9db0: and r14d, esi
    r14 = t174;

    // 0x141ad9db3: neg ecx
    rcx = t175;

    // 0x141ad9db5: lea edx, [rdi + rcx]
    rdx = t176;

    // 0x141ad9db8: add edx, 0x355043
    rdx = t177;

    // 0x141ad9dbe: and edx, esi
    rdx = t178;

    // 0x141ad9dc0: mov r15, rdi
    r15 = v8353;

    // 0x141ad9dc3: shr r15, 0x1a
    r15 = t179;

    // 0x141ad9dc7: mov ecx, r15d
    rcx = t180;

    // 0x141ad9dca: and ecx, esi
    rcx = t181;

    // 0x141ad9dcf: mov rcx, rdi
    rcx = v8353;

    // 0x141ad9dd2: shr rcx, 0x19
    rcx = t182;

    // 0x141ad9dd6: and ecx, 0x124dda8
    rcx = t183;

    // 0x141ad9de1: seta bl
    rbx = t184;

    // 0x141ad9de7: adc r15d, 0x926ed4
    r15 = t185;

    // 0x141ad9dee: mov eax, r15d
    rax = t185;

    // 0x141ad9df1: sub eax, ecx
    rax = t186;

    // 0x141ad9df3: sub eax, ebx
    rax = t187;

    // 0x141ad9df5: mov r14d, eax
    r14 = t187;

    // 0x141ad9df8: shl rax, 0x1a
    rax = t188;

    // 0x141ad9dfc: or rdx, rax
    rdx = t189;

    // 0x141ad9dff: and r14d, esi
    r14 = t190;

    // 0x141ad9e02: and r15d, esi
    r15 = t191;

    // 0x141ad9e05: mov rax, rdi
    rax = v8353;

    // 0x141ad9e08: shr rax, 0x34
    rax = t192;

    // 0x141ad9e0c: shr rdi, 0x33
    rdi = t193;

    // 0x141ad9e10: and edi, 0x492
    rdi = t194;

    // 0x141ad9e1b: seta sil
    rsi = t195;

    // 0x141ad9e29: mov r12, qword ptr [rbp - 0xf8]
    r12 = v5089;

    // 0x141ad9e30: mov r11, qword ptr [rbp - 0xf0]
    r11 = v5198;

    // 0x141ad9e3b: or ecx, ebx
    rcx = t196;

    // 0x141ad9e3d: neg ecx
    rcx = t197;

    // 0x141ad9e48: sete r14b
    r14 = t198;

    // 0x141ad9e4c: and r14d, ebx
    r14 = t199;

    // 0x141ad9e4f: or r14d, esi
    r14 = t200;

    // 0x141ad9e52: or r14d, edi
    r14 = t201;

    // 0x141ad9e59: mov r12, qword ptr [rbp - 0x120]
    r12 = v2673;

    // 0x141ad9e60: mov rbx, qword ptr [rbp - 0x70]
    rbx = v6972;

    // 0x141ad9e68: mov rcx, qword ptr [rbp - 0x30]
    rcx = v7692;

    // 0x141ad9e71: mov rcx, qword ptr [rbp - 0x80]
    rcx = v7863;

    // 0x141ad9e82: mov rcx, qword ptr [rbp - 0x38]
    rcx = v8145;

    // 0x141ad9e96: adc ax, 0
    rax = t202;

    // 0x141ad9e9a: sub eax, r14d
    rax = t203;

    // 0x141ad9ea7: and rdx, rcx
    rdx = t204;

    // 0x141ad9eaa: add eax, 0x249
    rax = t205;

    // 0x141ad9eaf: shl rax, 0x34
    rax = t206;

    // 0x141ad9eb3: add rdx, rax
    rdx = t207;

    // 0x141ad9eb6: sub r8, r10
    r8 = v8345;

    // 0x141ad9eb9: mov rax, r8
    rax = v8815;

    // 0x141ad9ebc: mov rcx, qword ptr [rbp - 0x28]
    rcx = v8306;

    // 0x141ad9ec3: add rdx, rax
    rdx = t208;

    // 0x141ad9ecb: add r8, qword ptr [rbp - 0x88]
    r8 = t209;

    // 0x141ad9ed2: sub r8, rdx
    r8 = v8847;

    // 0x141ad9eda: add rax, qword ptr [rbp - 0xe8]
    rax = v8827;

    // 0x141ad9ee1: add r10, rcx
    r10 = v8825;

    // 0x141ad9ee4: sub rax, rdx
    rax = v8867;

    // 0x141ad9ee7: add r10, rdx
    r10 = v8875;

    // 0x141ad9eea: sub rax, r8
    rax = v8883;

    // 0x141ad9eed: add r10, r8
    r10 = v8891;

    // 0x141ad9efd: mov r14, qword ptr [rbp - 0x18]
    r14 = v6822;

    // 0x141ad9f05: add rcx, rax
    rcx = v8917;

    // 0x141ad9f1e: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v3018;

    // 0x141ad9f25: mov rcx, rsi
    rcx = v8959;

    // 0x141ad9f45: mov r11, qword ptr [rbp - 0x40]
    r11 = v6786;

    // 0x141ad9f4d: add rcx, rdx
    rcx = v8983;

    // 0x141ad9f62: add rax, qword ptr [rbp - 0xd8]
    rax = t210;

    // 0x141ad9f6e: mov r10, qword ptr [rbp - 0xa8]
    r10 = v3096;

    // 0x141ad9f75: mov rdx, rsi
    rdx = v8959;

    // 0x141ad9f88: add rcx, rax
    rcx = v9044;

    // 0x141ad9f9d: mov rdx, qword ptr [rbp - 0x10]
    rdx = v5573;

    // 0x141ad9fbd: add rdx, rcx
    rdx = v9085;

    // 0x141ad9fc5: sub rcx, rdx
    rcx = v9081;

    // 0x141ad9fd2: lea rdi, [rcx + rsi]
    rdi = v9107;

    // 0x141ad9fde: sub rcx, rdi
    rcx = v9099;

    // 0x141ad9feb: add r8, rcx
    r8 = v9123;

    // 0x141ad9ff3: sub rcx, r8
    rcx = v9115;

    // 0x141ada000: add r9, rcx
    r9 = v9145;

    // 0x141ada00e: sub rcx, r9
    rcx = v9137;

    // 0x141ada011: add rcx, rsi
    rcx = v9107;

    // 0x141ada018: add rax, r10
    rax = v9030;

    // 0x141ada01b: add rax, rdx
    rax = v9187;

    // 0x141ada01e: add rax, rdi
    rax = v9195;

    // 0x141ada021: add rax, r8
    rax = v9203;

    // 0x141ada024: add rax, r9
    rax = v9211;

    // 0x141ada027: add rax, rcx
    rax = v9219;

    // 0x141ada041: pop rbp
    rbp = v2057;

    // 0x1403fefde: mov rsp, r12
    rsp = v8689;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v8704;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v8717;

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
    r9 = v8017;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v8741;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v8296;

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
    rdx = v8931;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1403fefee: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t211;
    *(uint8_t*)0x7fff001fee4e = t212;
    *(uint8_t*)0x7fff001fee4d = t213;
    *(uint8_t*)0x7fff001fee4c = t214;
    *(uint8_t*)0x7fff001fee4b = t215;
    *(uint8_t*)0x7fff001fee4a = t216;
    *(uint8_t*)0x7fff001fee49 = t217;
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
    *(uint8_t*)0x7fff001fee77 = t218;
    *(uint8_t*)0x7fff001fee76 = t219;
    *(uint8_t*)0x7fff001fee75 = t220;
    *(uint8_t*)0x7fff001fee74 = t221;
    *(uint8_t*)0x7fff001fee73 = t222;
    *(uint8_t*)0x7fff001fee72 = t223;
    *(uint8_t*)0x7fff001fee71 = t224;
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
    *(uint8_t*)0x7fff001fee97 = t225;
    *(uint8_t*)0x7fff001fee96 = t226;
    *(uint8_t*)0x7fff001fee95 = t227;
    *(uint8_t*)0x7fff001fee94 = t228;
    *(uint8_t*)0x7fff001fee93 = t229;
    *(uint8_t*)0x7fff001fee92 = t230;
    *(uint8_t*)0x7fff001fee91 = t231;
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
    *(uint8_t*)0x7fff001feecf = t232;
    *(uint8_t*)0x7fff001feece = t233;
    *(uint8_t*)0x7fff001feecd = t234;
    *(uint8_t*)0x7fff001feecc = t235;
    *(uint8_t*)0x7fff001feecb = t236;
    *(uint8_t*)0x7fff001feeca = t237;
    *(uint8_t*)0x7fff001feec9 = t238;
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
    *(uint8_t*)0x7fff001fee27 = t239;
    *(uint8_t*)0x7fff001fee26 = t240;
    *(uint8_t*)0x7fff001fee25 = t241;
    *(uint8_t*)0x7fff001fee24 = t242;
    *(uint8_t*)0x7fff001fee23 = t243;
    *(uint8_t*)0x7fff001fee22 = t244;
    *(uint8_t*)0x7fff001fee21 = t245;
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
    *(uint8_t*)0x7fff001fef2f = t246;
    *(uint8_t*)0x7fff001fef2e = t247;
    *(uint8_t*)0x7fff001fef2d = t248;
    *(uint8_t*)0x7fff001fef2c = t249;
    *(uint8_t*)0x7fff001fef2b = t250;
    *(uint8_t*)0x7fff001fef2a = t251;
    *(uint8_t*)0x7fff001fef29 = t252;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t253;
    *(uint8_t*)0x7fff001fef3e = t254;
    *(uint8_t*)0x7fff001fef3d = t255;
    *(uint8_t*)0x7fff001fef3c = t256;
    *(uint8_t*)0x7fff001fef3b = t257;
    *(uint8_t*)0x7fff001fef3a = t258;
    *(uint8_t*)0x7fff001fef39 = t259;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t260;
    *(uint8_t*)0x7fff001fef46 = t261;
    *(uint8_t*)0x7fff001fef45 = t262;
    *(uint8_t*)0x7fff001fef44 = t263;
    *(uint8_t*)0x7fff001fef43 = t264;
    *(uint8_t*)0x7fff001fef42 = t265;
    *(uint8_t*)0x7fff001fef41 = t266;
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
    *(uint8_t*)0x7fff001fef67 = t267;
    *(uint8_t*)0x7fff001fef66 = t268;
    *(uint8_t*)0x7fff001fef65 = t269;
    *(uint8_t*)0x7fff001fef64 = t270;
    *(uint8_t*)0x7fff001fef63 = t271;
    *(uint8_t*)0x7fff001fef62 = t272;
    *(uint8_t*)0x7fff001fef61 = t273;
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
    *(uint8_t*)0x7fff001fef97 = t274;
    *(uint8_t*)0x7fff001fef96 = t275;
    *(uint8_t*)0x7fff001fef95 = t276;
    *(uint8_t*)0x7fff001fef94 = t277;
    *(uint8_t*)0x7fff001fef93 = t278;
    *(uint8_t*)0x7fff001fef92 = t279;
    *(uint8_t*)0x7fff001fef91 = t280;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t281;
    *(uint8_t*)0x7fff001fef9e = t282;
    *(uint8_t*)0x7fff001fef9d = t283;
    *(uint8_t*)0x7fff001fef9c = t284;
    *(uint8_t*)0x7fff001fef9b = t285;
    *(uint8_t*)0x7fff001fef9a = t286;
    *(uint8_t*)0x7fff001fef99 = t287;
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
    *(uint8_t*)0x7fff001fefb7 = t288;
    *(uint8_t*)0x7fff001fefb6 = t289;
    *(uint8_t*)0x7fff001fefb5 = t290;
    *(uint8_t*)0x7fff001fefb4 = t291;
    *(uint8_t*)0x7fff001fefb3 = t292;
    *(uint8_t*)0x7fff001fefb2 = t293;
    *(uint8_t*)0x7fff001fefb1 = t294;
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

    // 0x140429927: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x140221c87: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x140221c98: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141ad8c25: push rbp
    *(uint8_t*)0x7fff001fee37 = t267;
    *(uint8_t*)0x7fff001fee36 = t268;
    *(uint8_t*)0x7fff001fee35 = t269;
    *(uint8_t*)0x7fff001fee34 = t270;
    *(uint8_t*)0x7fff001fee33 = t271;
    *(uint8_t*)0x7fff001fee32 = t272;
    *(uint8_t*)0x7fff001fee31 = t273;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141ad8c38: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v2792;

    // 0x141ad8c44: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v2805;

    // 0x141ad8c5c: cmp r15, rax
    *(bytes<0>*)<sym> = 0xa351e44376fe2fe0;

    // 0x141ad8c7e: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v2851;

    // 0x141ad8c8f: cmp rax, 2
    *(bytes<0>*)<sym> = 0x0;

    // 0x141ad8c9d: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v2901;

    // 0x141ad8cb8: mov qword ptr [rbp - 0x60], r15
    *(uint8_t*)0x7fff001fedd7 = 0x42;
    *(uint8_t*)0x7fff001fedd6 = 0x5c;
    *(uint8_t*)0x7fff001fedd5 = 0x6b;
    *(uint8_t*)0x7fff001fedd4 = 0x7f;
    *(uint8_t*)0x7fff001fedd3 = 0x6;
    *(uint8_t*)0x7fff001fedd2 = 0xcc;
    *(uint8_t*)0x7fff001fedd1 = 0xad;
    *(uint64_t*)0x7fff001fedd0 = v2818;

    // 0x141ad8cbc: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = 0xae;
    *(uint8_t*)0x7fff001fecfe = 0xa5;
    *(uint8_t*)0x7fff001fecfd = 0x2c;
    *(uint8_t*)0x7fff001fecfc = 0x63;
    *(uint8_t*)0x7fff001fecfb = 0x17;
    *(uint8_t*)0x7fff001fecfa = 0xd;
    *(uint8_t*)0x7fff001fecf9 = 0xdd;
    *(uint64_t*)0x7fff001fecf8 = v2923;

    // 0x141ad8cc6: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v2952;

    // 0x141ad8cee: mov qword ptr [rbp - 0x18], rdi
    *(uint64_t*)0x7fff001fee18 = v2839;

    // 0x141ad8cf6: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = 0xca;
    *(uint8_t*)0x7fff001fed86 = 0x3d;
    *(uint8_t*)0x7fff001fed85 = 0x27;
    *(uint8_t*)0x7fff001fed84 = 0x8;
    *(uint8_t*)0x7fff001fed83 = 0xfd;
    *(uint8_t*)0x7fff001fed82 = 0x61;
    *(uint8_t*)0x7fff001fed81 = 0x53;
    *(uint64_t*)0x7fff001fed80 = v3018;

    // 0x141ad8d02: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t295;
    *(uint8_t*)0x7fff001fee06 = t296;
    *(uint8_t*)0x7fff001fee05 = t297;
    *(uint8_t*)0x7fff001fee04 = t298;
    *(uint8_t*)0x7fff001fee03 = t299;
    *(uint8_t*)0x7fff001fee02 = t300;
    *(uint8_t*)0x7fff001fee01 = t301;
    *(uint64_t*)0x7fff001fee00 = v3031;

    // 0x141ad8d0b: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = t302;
    *(uint8_t*)0x7fff001fed9e = t303;
    *(uint8_t*)0x7fff001fed9d = t304;
    *(uint8_t*)0x7fff001fed9c = t305;
    *(uint8_t*)0x7fff001fed9b = t306;
    *(uint8_t*)0x7fff001fed9a = t307;
    *(uint8_t*)0x7fff001fed99 = t308;
    *(uint64_t*)0x7fff001fed98 = v3044;

    // 0x141ad8d17: mov qword ptr [rbp - 8], rcx
    *(uint64_t*)0x7fff001fee28 = v3057;

    // 0x141ad8d20: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = t309;
    *(uint8_t*)0x7fff001fedf6 = t310;
    *(uint8_t*)0x7fff001fedf5 = t311;
    *(uint8_t*)0x7fff001fedf4 = t312;
    *(uint8_t*)0x7fff001fedf3 = t313;
    *(uint8_t*)0x7fff001fedf2 = t314;
    *(uint8_t*)0x7fff001fedf1 = t315;
    *(uint64_t*)0x7fff001fedf0 = v3070;

    // 0x141ad8d2c: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = t316;
    *(uint8_t*)0x7fff001fecf6 = t317;
    *(uint8_t*)0x7fff001fecf5 = t318;
    *(uint8_t*)0x7fff001fecf4 = t319;
    *(uint8_t*)0x7fff001fecf3 = t320;
    *(uint8_t*)0x7fff001fecf2 = t321;
    *(uint8_t*)0x7fff001fecf1 = t322;
    *(uint64_t*)0x7fff001fecf0 = v3083;

    // 0x141ad8d3b: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x1;
    *(uint8_t*)0x7fff001fed8b = 0x40;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x3d;
    *(uint64_t*)0x7fff001fed88 = v3096;

    // 0x141ad8d4a: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = t323;
    *(uint8_t*)0x7fff001fed0e = t324;
    *(uint8_t*)0x7fff001fed0d = t325;
    *(uint8_t*)0x7fff001fed0c = t326;
    *(uint8_t*)0x7fff001fed0b = t327;
    *(uint8_t*)0x7fff001fed0a = t328;
    *(uint8_t*)0x7fff001fed09 = t329;
    *(uint64_t*)0x7fff001fed08 = v3109;

    // 0x141ad8d59: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = t330;
    *(uint8_t*)0x7fff001fed26 = t331;
    *(uint8_t*)0x7fff001fed25 = t332;
    *(uint8_t*)0x7fff001fed24 = t333;
    *(uint8_t*)0x7fff001fed23 = t334;
    *(uint8_t*)0x7fff001fed22 = t335;
    *(uint8_t*)0x7fff001fed21 = t336;
    *(uint64_t*)0x7fff001fed20 = v3122;

    // 0x141ad8d68: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t337;
    *(uint8_t*)0x7fff001fedb6 = t338;
    *(uint8_t*)0x7fff001fedb5 = t339;
    *(uint8_t*)0x7fff001fedb4 = t340;
    *(uint8_t*)0x7fff001fedb3 = t341;
    *(uint8_t*)0x7fff001fedb2 = t342;
    *(uint8_t*)0x7fff001fedb1 = t343;
    *(uint64_t*)0x7fff001fedb0 = v3135;

    // 0x141ad8d74: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = t344;
    *(uint8_t*)0x7fff001fed96 = t345;
    *(uint8_t*)0x7fff001fed95 = t346;
    *(uint8_t*)0x7fff001fed94 = t347;
    *(uint8_t*)0x7fff001fed93 = t348;
    *(uint8_t*)0x7fff001fed92 = t349;
    *(uint8_t*)0x7fff001fed91 = t350;
    *(uint64_t*)0x7fff001fed90 = v3148;

    // 0x141ad8d83: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = t351;
    *(uint8_t*)0x7fff001fed1e = t352;
    *(uint8_t*)0x7fff001fed1d = t353;
    *(uint8_t*)0x7fff001fed1c = t354;
    *(uint8_t*)0x7fff001fed1b = t355;
    *(uint8_t*)0x7fff001fed1a = t356;
    *(uint8_t*)0x7fff001fed19 = t357;
    *(uint64_t*)0x7fff001fed18 = v3161;

    // 0x141ad8d92: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = t358;
    *(uint8_t*)0x7fff001fedae = t359;
    *(uint8_t*)0x7fff001fedad = t360;
    *(uint8_t*)0x7fff001fedac = t361;
    *(uint8_t*)0x7fff001fedab = t362;
    *(uint8_t*)0x7fff001fedaa = t363;
    *(uint8_t*)0x7fff001feda9 = t364;
    *(uint64_t*)0x7fff001feda8 = v3174;

    // 0x141ad8e3e: mov qword ptr [rbp - 0x70], rbx
    *(uint64_t*)0x7fff001fedc0 = v3300;

    // 0x141ad8e5c: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v3393;

    // 0x141ad8ea3: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141ad8eb6: mov qword ptr [rbp - 0x68], rsi
    *(uint64_t*)0x7fff001fedc8 = v3304;

    // 0x141ad8ed8: mov qword ptr [rbp - 0x20], r10
    *(uint64_t*)0x7fff001fee10 = v3560;

    // 0x141ad8f2a: mov qword ptr [rbp - 0x48], r9
    *(uint64_t*)0x7fff001fede8 = v3668;

    // 0x141ad8f38: mov qword ptr [rbp - 0x78], r15
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x6;
    *(uint8_t*)0x7fff001fedba = 0xcc;
    *(uint8_t*)0x7fff001fedb9 = 0xef;
    *(uint64_t*)0x7fff001fedb8 = v3683;

    // 0x141ad8f7e: mov qword ptr [rbp - 0x108], r15
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x3f;
    *(uint8_t*)0x7fff001fed2b = 0xff;
    *(uint8_t*)0x7fff001fed2a = 0xff;
    *(uint8_t*)0x7fff001fed29 = 0xfc;
    *(uint64_t*)0x7fff001fed28 = v3774;

    // 0x141ad8f95: mov qword ptr [rbp - 0x120], r12
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x7f;
    *(uint8_t*)0x7fff001fed14 = 0xff;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x1f;
    *(uint8_t*)0x7fff001fed11 = 0xee;
    *(uint64_t*)0x7fff001fed10 = v2673;

    // 0x141ad8fba: cmp rcx, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x141ad8fd7: cmp r11, 1
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x141ad8fed: cmp rax, rcx
    *(bytes<0>*)<sym> = 0xffffffc000000400;

    // 0x141ad8ff3: cmp rcx, 1
    *(bytes<0>*)<sym> = 0x3ffffffffd;

    // 0x141ad9007: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x3fe;

    // 0x141ad9015: cmp rdi, 1
    *(bytes<0>*)<sym> = 0x3ffffffbff;

    // 0x141ad9022: cmp r9, rdi
    *(bytes<0>*)<sym> = 0x0;

    // 0x141ad9028: cmp r15, r9
    *(bytes<0>*)<sym> = 0x2;

    // 0x141ad902d: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v4093;

    // 0x141ad9147: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v4447;

    // 0x141ad91ca: cmp cx, 2
    *(bytes<0>*)<sym> = 0xffc;

    // 0x141ad91df: mov word ptr [rax + r13], cx
    *(uint16_t*)0x7fff001fece8 = 0xfffe;

    // 0x141ad9210: mov qword ptr [rcx + r13], rax
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x60;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x4;
    *(uint64_t*)0x7fff001fece8 = v4682;

    // 0x141ad925a: cmp r15, rax
    *(bytes<0>*)<sym> = 0xd6beb16ee222e67b;

    // 0x141ad926d: cmp r15, rsi
    *(bytes<0>*)<sym> = 0xd6beb16ee222e67c;

    // 0x141ad92b5: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x60;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x4;
    *(uint64_t*)0x7fff001fed50 = v4858;

    // 0x141ad9304: cmp r15, rdx
    *(bytes<0>*)<sym> = 0xc3e5f5adc46daaa2;

    // 0x141ad9374: mov qword ptr [rbp - 0xf8], rbx
    *(uint8_t*)0x7fff001fed3f = 0xe;
    *(uint8_t*)0x7fff001fed3e = 0x1;
    *(uint8_t*)0x7fff001fed3d = 0x4a;
    *(uint8_t*)0x7fff001fed3c = 0xf2;
    *(uint8_t*)0x7fff001fed3b = 0x76;
    *(uint8_t*)0x7fff001fed3a = 0xdf;
    *(uint8_t*)0x7fff001fed39 = 0xdc;
    *(uint64_t*)0x7fff001fed38 = v5089;

    // 0x141ad93cf: mov qword ptr [rbp - 0xf0], r9
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v5198;

    // 0x141ad948d: mov qword ptr [rbp - 0xe8], rbx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v5330;

    // 0x141ad9504: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x4d35029b9769f91c;

    // 0x141ad9514: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5573;

    // 0x141ad95ac: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = t365;
    *(uint8_t*)0x7fff001fed66 = t366;
    *(uint8_t*)0x7fff001fed65 = t367;
    *(uint8_t*)0x7fff001fed64 = t368;
    *(uint8_t*)0x7fff001fed63 = t369;
    *(uint8_t*)0x7fff001fed62 = t370;
    *(uint8_t*)0x7fff001fed61 = t371;
    *(uint64_t*)0x7fff001fed60 = v5746;

    // 0x141ad95cd: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = t372;
    *(uint8_t*)0x7fff001fed6e = t373;
    *(uint8_t*)0x7fff001fed6d = t374;
    *(uint8_t*)0x7fff001fed6c = t375;
    *(uint8_t*)0x7fff001fed6b = t376;
    *(uint8_t*)0x7fff001fed6a = t377;
    *(uint8_t*)0x7fff001fed69 = t378;
    *(uint64_t*)0x7fff001fed68 = v5786;

    // 0x141ad9613: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = t379;
    *(uint8_t*)0x7fff001fed76 = t380;
    *(uint8_t*)0x7fff001fed75 = t381;
    *(uint8_t*)0x7fff001fed74 = t382;
    *(uint8_t*)0x7fff001fed73 = t383;
    *(uint8_t*)0x7fff001fed72 = t384;
    *(uint8_t*)0x7fff001fed71 = t385;
    *(uint64_t*)0x7fff001fed70 = v5866;

    // 0x141ad9623: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v5892;

    // 0x141ad9694: mov qword ptr [rbp - 0xb8], r12
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v5944;

    // 0x141ad97a1: mov qword ptr [rbp - 8], r9
    *(uint64_t*)0x7fff001fee28 = v6340;

    // 0x141ad97e1: mov qword ptr [rbp - 0x48], r10
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v6415;

    // 0x141ad97ef: mov qword ptr [rbp - 0xd8], r11
    *(uint8_t*)0x7fff001fed5f = t386;
    *(uint8_t*)0x7fff001fed5e = t387;
    *(uint8_t*)0x7fff001fed5d = t388;
    *(uint8_t*)0x7fff001fed5c = t389;
    *(uint8_t*)0x7fff001fed5b = t390;
    *(uint8_t*)0x7fff001fed5a = t391;
    *(uint8_t*)0x7fff001fed59 = t392;
    *(uint64_t*)0x7fff001fed58 = v6446;

    // 0x141ad9915: mov qword ptr [rbp - 0x40], r10
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v6786;

    // 0x141ad9928: or ecx, dword ptr [rbp - 0x20]
    *(bytes<0>*)<sym> = t393;

    // 0x141ad9931: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v6822;

    // 0x141ad999d: mov qword ptr [rbp - 0x70], r11
    *(uint8_t*)0x7fff001fedc7 = 0x3f;
    *(uint8_t*)0x7fff001fedc6 = 0xa5;
    *(uint8_t*)0x7fff001fedc5 = 0x85;
    *(uint8_t*)0x7fff001fedc4 = 0x54;
    *(uint8_t*)0x7fff001fedc3 = 0xd0;
    *(uint8_t*)0x7fff001fedc2 = 0x49;
    *(uint8_t*)0x7fff001fedc1 = 0x8d;
    *(uint64_t*)0x7fff001fedc0 = v6972;

    // 0x141ad9a0b: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t394;
    *(uint8_t*)0x7fff001fee06 = t395;
    *(uint8_t*)0x7fff001fee05 = t396;
    *(uint8_t*)0x7fff001fee04 = t397;
    *(uint8_t*)0x7fff001fee03 = t398;
    *(uint8_t*)0x7fff001fee02 = t399;
    *(uint8_t*)0x7fff001fee01 = t400;
    *(uint64_t*)0x7fff001fee00 = v7091;

    // 0x141ad9a26: mov qword ptr [rbp - 0x20], r12
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v7118;

    // 0x141ad9a6b: cmp r9d, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x141ad9a75: cmp eax, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141ad9abe: test ebx, 0x3ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141ad9ad2: cmp r12d, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141ad9adc: cmp edi, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141ad9b59: mov qword ptr [rbp - 8], rsi
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v7629;

    // 0x141ad9b86: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x7f;
    *(uint8_t*)0x7fff001fee04 = 0xff;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x1f;
    *(uint8_t*)0x7fff001fee01 = 0xf0;
    *(uint64_t*)0x7fff001fee00 = v7692;

    // 0x141ad9bf2: mov qword ptr [rbp - 0x68], rsi
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v7649;

    // 0x141ad9c03: mov qword ptr [rbp - 0x80], r8
    *(uint8_t*)0x7fff001fedb7 = t401;
    *(uint8_t*)0x7fff001fedb6 = t402;
    *(uint8_t*)0x7fff001fedb5 = t403;
    *(uint8_t*)0x7fff001fedb4 = t404;
    *(uint8_t*)0x7fff001fedb3 = t405;
    *(uint8_t*)0x7fff001fedb2 = t406;
    *(uint8_t*)0x7fff001fedb1 = t407;
    *(uint64_t*)0x7fff001fedb0 = v7863;

    // 0x141ad9c3c: or edi, r8d
    *(bytes<0>*)<sym> = t408;

    // 0x141ad9c3f: cmp rdx, rcx
    *(bytes<0>*)<sym> = t409;

    // 0x141ad9c42: adc r10d, r8d
    *(bytes<0>*)<sym> = t410;

    // 0x141ad9c48: cmp rdx, r13
    *(bytes<0>*)<sym> = t411;

    // 0x141ad9c4b: sbb r10d, edi
    *(bytes<0>*)<sym> = t412;

    // 0x141ad9ce1: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v8145;

    // 0x141ad9d2d: movzx r9d, bl
    *(bytes<0>*)<sym> = t413;
    *(bytes<0>*)<sym> = t414;

    // 0x141ad9d69: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x1f;
    *(uint8_t*)0x7fff001fee0e = 0xc4;
    *(uint8_t*)0x7fff001fee0d = 0x92;
    *(uint8_t*)0x7fff001fee0c = 0x20;
    *(uint8_t*)0x7fff001fee0b = 0x32;
    *(uint8_t*)0x7fff001fee0a = 0xa2;
    *(uint8_t*)0x7fff001fee09 = 0x7f;
    *(uint64_t*)0x7fff001fee08 = v8306;

    // 0x141ad9d77: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = t415;
    *(uint8_t*)0x7fff001fedae = t416;
    *(uint8_t*)0x7fff001fedad = t417;
    *(uint8_t*)0x7fff001fedac = t418;
    *(uint8_t*)0x7fff001fedab = t419;
    *(uint8_t*)0x7fff001fedaa = t420;
    *(uint8_t*)0x7fff001feda9 = t421;
    *(uint64_t*)0x7fff001feda8 = v8326;

    // 0x141ad9d97: mov eax, edi
    *(bytes<0>*)<sym> = t422;

    // 0x141ad9d9e: and eax, esi
    *(bytes<0>*)<sym> = t423;

    // 0x141ad9da6: mov ecx, edi
    *(bytes<0>*)<sym> = t422;

    // 0x141ad9da8: and ecx, r14d
    *(bytes<0>*)<sym> = t424;

    // 0x141ad9dab: add ecx, ecx
    *(bytes<0>*)<sym> = t425;

    // 0x141ad9dad: add r14d, edi
    *(bytes<0>*)<sym> = t426;

    // 0x141ad9db0: and r14d, esi
    *(bytes<0>*)<sym> = t427;

    // 0x141ad9db3: neg ecx
    *(bytes<0>*)<sym> = t428;

    // 0x141ad9db5: lea edx, [rdi + rcx]
    *(bytes<0>*)<sym> = t429;

    // 0x141ad9db8: add edx, 0x355043
    *(bytes<0>*)<sym> = t430;

    // 0x141ad9dbe: and edx, esi
    *(bytes<0>*)<sym> = t431;

    // 0x141ad9dc7: mov ecx, r15d
    *(bytes<0>*)<sym> = t432;

    // 0x141ad9dca: and ecx, esi
    *(bytes<0>*)<sym> = t433;

    // 0x141ad9dcc: mov dword ptr [rbp - 0x58], ecx
    *(uint8_t*)0x7fff001feddb = t434;
    *(uint8_t*)0x7fff001fedda = t435;
    *(uint8_t*)0x7fff001fedd9 = t436;
    *(uint32_t*)0x7fff001fedd8 = v8448;

    // 0x141ad9dd6: and ecx, 0x124dda8
    *(bytes<0>*)<sym> = t437;

    // 0x141ad9dde: cmp edx, r14d
    *(bytes<0>*)<sym> = t438;

    // 0x141ad9de4: cmp r14d, eax
    *(bytes<0>*)<sym> = t439;

    // 0x141ad9de7: adc r15d, 0x926ed4
    *(bytes<0>*)<sym> = t440;

    // 0x141ad9df1: sub eax, ecx
    *(bytes<0>*)<sym> = t441;

    // 0x141ad9df3: sub eax, ebx
    *(bytes<0>*)<sym> = t442;

    // 0x141ad9dff: and r14d, esi
    *(bytes<0>*)<sym> = t443;

    // 0x141ad9e02: and r15d, esi
    *(bytes<0>*)<sym> = t444;

    // 0x141ad9e10: and edi, 0x492
    *(bytes<0>*)<sym> = t445;

    // 0x141ad9e18: cmp r14d, r15d
    *(bytes<0>*)<sym> = t446;

    // 0x141ad9e37: mov qword ptr [r14 + r12], r11
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x0;
    *(uint8_t*)0x7fff001ff00b = 0x0;
    *(uint8_t*)0x7fff001ff00a = 0x0;
    *(uint8_t*)0x7fff001ff009 = 0x0;
    *(uint64_t*)0x7fff001ff008 = v8611;

    // 0x141ad9e3b: or ecx, ebx
    *(bytes<0>*)<sym> = t447;

    // 0x141ad9e3d: neg ecx
    *(bytes<0>*)<sym> = t448;

    // 0x141ad9e42: test ecx, 0x3ffffff
    *(bytes<0>*)<sym> = t449;

    // 0x141ad9e4c: and r14d, ebx
    *(bytes<0>*)<sym> = t450;

    // 0x141ad9e4f: or r14d, esi
    *(bytes<0>*)<sym> = t451;

    // 0x141ad9e52: or r14d, edi
    *(bytes<0>*)<sym> = t452;

    // 0x141ad9e55: cmp r15d, dword ptr [rbp - 0x58]
    *(bytes<0>*)<sym> = t453;

    // 0x141ad9e64: mov qword ptr [r12], rbx
    *(uint8_t*)0x7fff001fee47 = 0x3f;
    *(uint8_t*)0x7fff001fee46 = 0xa5;
    *(uint8_t*)0x7fff001fee45 = 0x85;
    *(uint8_t*)0x7fff001fee44 = 0x54;
    *(uint8_t*)0x7fff001fee43 = 0xd0;
    *(uint8_t*)0x7fff001fee42 = 0x49;
    *(uint8_t*)0x7fff001fee41 = 0x8d;
    *(uint64_t*)0x7fff001fee40 = v8691;

    // 0x141ad9e6c: mov qword ptr [r12 + 8], rcx
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x7f;
    *(uint8_t*)0x7fff001fee4c = 0xff;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x1f;
    *(uint8_t*)0x7fff001fee49 = 0xf0;
    *(uint64_t*)0x7fff001fee48 = v8704;

    // 0x141ad9e75: mov qword ptr [r12 + 0x30], rcx
    *(uint8_t*)0x7fff001fee77 = t454;
    *(uint8_t*)0x7fff001fee76 = t455;
    *(uint8_t*)0x7fff001fee75 = t456;
    *(uint8_t*)0x7fff001fee74 = t457;
    *(uint8_t*)0x7fff001fee73 = t458;
    *(uint8_t*)0x7fff001fee72 = t459;
    *(uint8_t*)0x7fff001fee71 = t460;
    *(uint64_t*)0x7fff001fee70 = v8717;

    // 0x141ad9e7a: mov qword ptr [r12 + 0xe8], r13
    *(uint8_t*)0x7fff001fef2f = t461;
    *(uint8_t*)0x7fff001fef2e = t462;
    *(uint8_t*)0x7fff001fef2d = t463;
    *(uint8_t*)0x7fff001fef2c = t464;
    *(uint8_t*)0x7fff001fef2b = t465;
    *(uint8_t*)0x7fff001fef2a = t466;
    *(uint8_t*)0x7fff001fef29 = t467;
    *(uint64_t*)0x7fff001fef28 = v8017;

    // 0x141ad9e86: mov qword ptr [r12 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v8741;

    // 0x141ad9e8e: mov qword ptr [r12 + 0x120], r9
    *(uint8_t*)0x7fff001fef67 = t468;
    *(uint8_t*)0x7fff001fef66 = t469;
    *(uint8_t*)0x7fff001fef65 = t470;
    *(uint8_t*)0x7fff001fef64 = t471;
    *(uint8_t*)0x7fff001fef63 = t472;
    *(uint8_t*)0x7fff001fef62 = t473;
    *(uint8_t*)0x7fff001fef61 = t474;
    *(uint64_t*)0x7fff001fef60 = v8296;

    // 0x141ad9e9a: sub eax, r14d
    *(bytes<0>*)<sym> = t475;

    // 0x141ad9eaa: add eax, 0x249
    *(bytes<0>*)<sym> = t476;

    // 0x141ad9f08: mov qword ptr [r12 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x2;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v8931;

    // 0x141ad9f50: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = 0x49;
    *(uint8_t*)0x7fff001fefde = 0x79;
    *(uint8_t*)0x7fff001fefdd = 0x7;
    *(uint8_t*)0x7fff001fefdc = 0x54;
    *(uint8_t*)0x7fff001fefdb = 0x7;
    *(uint8_t*)0x7fff001fefda = 0x7c;
    *(uint8_t*)0x7fff001fefd9 = 0x48;
    *(uint64_t*)0x7fff001fefd8 = v8997;

    // 0x141ad9f8b: mov qword ptr [r12 + 0x1a0], rcx
    *(uint8_t*)0x7fff001fefe7 = 0x0;
    *(uint8_t*)0x7fff001fefe6 = 0x0;
    *(uint8_t*)0x7fff001fefe5 = 0x0;
    *(uint8_t*)0x7fff001fefe4 = 0x1;
    *(uint8_t*)0x7fff001fefe3 = 0x40;
    *(uint8_t*)0x7fff001fefe2 = 0x46;
    *(uint8_t*)0x7fff001fefe1 = 0xc8;
    *(uint64_t*)0x7fff001fefe0 = v9052;

    // 0x1403fefe1: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3f;
    *(uint8_t*)0x7fff001fee39 = 0xef;
    *(uint64_t*)0x7fff001fee38 = 0x1403fefe6;

    // 0x1403fefee: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3f;
    *(uint8_t*)0x7fff001feff9 = 0xef;
    *(uint64_t*)0x7fff001feff8 = 0x1403feff2;

    // 0x14f6: add byte ptr [rax], al
    *(uint8_t*)0x0 = 0x0;
```
