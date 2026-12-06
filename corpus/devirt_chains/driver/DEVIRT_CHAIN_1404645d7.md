# Devirtualized pseudocode — chain driver_1404645d7

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1404645d7` |
| seed | `0x997d759e2ba3b0e2` |
| insns_emulated | `3976` |
| expected_insns | `1303` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1466` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1208 |
| raw mem_writes | 6671 |
| stmts after lifting | 2741 |
| constant-only writes before fold | 1448 |
| constant-only writes after fold  | 1448 |
| byte-stores coalesced | 143 |
| stmts killed by DCE | 808 |
| CSE duplicate RHS avoided | 57 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.35 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x7fff001ff068
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x1468
```

## CSE common sub-expressions

```
    t1 = concat(extract<63:8>(v2053), 0x0)
    t2 = (v2846 * v2794)
    t3 = (v2874 - v2872)
    t4 = (v2899 + v2889)
    t5 = (v3093 - v2915)
    t6 = (v3109 + v3101)
    t7 = (v3121 + v2915)
    t8 = zext<?>(v3188)
    t9 = zext<?>(v3197)
   t10 = zext<?>(v3221)
   t11 = zext<?>(v3224)
   t12 = (v3125 + v2782)
   t13 = (v3233 + 0xffffffffffffff50)
   t14 = -(v3125)
   t15 = zext<?>(v3393)
   t16 = (v3475 * v2794)
   t17 = (v3477 + v2782)
   t18 = (v3481 + 0xffffffffffffff50)
   t19 = (v3489 - v3468)
   t20 = (v3505 + v3497)
   t21 = concat(extract<63:8>(v2053), 0x1)
   t22 = (v3468 + v2876)
   t23 = (v3528 + v3524)
   t24 = (v4029 - v4031)
   t25 = (v4047 - v4031)
   t26 = (v5687 ^ v5683)
   t27 = (v5689 * v5683)
   t28 = (v5700 >> 0x3c)
   t29 = (v5709 >> 0x20)
   t30 = (v5711 >> (zext<64>(extract<7:0>(v5702)) & 0x3f))
   t31 = (v5718 ^ v5696)
   t32 = (v5734 ^ v5732)
   t33 = (v5738 * v5732)
   t34 = (v5749 >> 0x3c)
   t35 = (v5758 >> 0x20)
   t36 = (v5760 >> (zext<64>(extract<7:0>(v5751)) & 0x3f))
   t37 = (v5725 * v5683)
   t38 = (v5767 ^ v5745)
   t39 = (v5778 * v5732)
   t40 = (v5793 ^ v5791)
   t41 = (v5795 * v5791)
   t42 = (v5806 >> 0x3c)
   t43 = (v5815 >> 0x20)
   t44 = (v5817 >> (zext<64>(extract<7:0>(v5808)) & 0x3f))
   t45 = (v5824 ^ v5802)
   t46 = (v5831 * v5791)
   t47 = (v5838 ^ v5774)
   t48 = (v5849 ^ v5842)
   t49 = (v5860 ^ v5858)
   t50 = (v5862 * v5858)
   t51 = (v5873 >> 0x3c)
   t52 = (v5882 >> 0x20)
   t53 = (v5884 >> (zext<64>(extract<7:0>(v5875)) & 0x3f))
   t54 = (v5891 ^ v5869)
   t55 = (v5898 * v5858)
   t56 = (v5905 ^ v5774)
   t57 = (v5916 ^ v5909)
   t58 = (v5789 ^ v5774)
   t59 = (v5943 + v5925)
   t60 = (v5918 | v5851)
   t61 = concat(0x0, ((v5965 == 1) ? 0x1 : 0x0))
   t62 = (v5971 ^ v5969)
   t63 = (v5973 * v5969)
   t64 = (v5984 >> 0x3c)
   t65 = (v5993 >> 0x20)
   t66 = (v5995 >> (zext<64>(extract<7:0>(v5986)) & 0x3f))
   t67 = (v6002 ^ v5980)
   t68 = (v6009 * v5969)
   t69 = (v6016 ^ v5774)
   t70 = concat(0x0, ((v6035 == 1) ? 0x1 : 0x0))
   t71 = zext<?>(v6041)
   t72 = (v6066 ^ v6062)
   t73 = (v6068 * v6062)
   t74 = (v6079 >> 0x3c)
   t75 = (v6088 >> 0x20)
   t76 = (v6090 >> (zext<64>(extract<7:0>(v6081)) & 0x3f))
   t77 = (v6097 ^ v6075)
   t78 = (v6113 ^ v6111)
   t79 = (v6115 * v6111)
   t80 = (v6126 >> 0x3c)
   t81 = (v6135 >> 0x20)
   t82 = (v6137 >> (zext<64>(extract<7:0>(v6128)) & 0x3f))
   t83 = (v6104 * v6062)
   t84 = (v6144 ^ v6122)
   t85 = (v6155 * v6111)
   t86 = (v6162 ^ v6151)
   t87 = (v6175 ^ v6173)
   t88 = (v6177 * v6173)
   t89 = (v6188 >> 0x3c)
   t90 = (v6197 >> 0x20)
   t91 = (v6199 >> (zext<64>(extract<7:0>(v6190)) & 0x3f))
   t92 = (v6213 ^ v6166)
   t93 = (v6206 ^ v6184)
   t94 = (v6233 * v6173)
   t95 = (v6240 ^ v6151)
   t96 = (v6251 ^ v6244)
   t97 = (v5945 * v6049)
   t98 = (v6297 - v6271)
   t99 = (v6311 | v6253)
  t100 = concat(extract<63:8>(v6313), ((v6318 == 1) ? 0x1 : 0x0))
  t101 = (v6324 ^ v6322)
  t102 = (v6326 * v6322)
  t103 = (v6337 >> 0x3c)
  t104 = (v6346 >> 0x20)
  t105 = (v6348 >> (zext<64>(extract<7:0>(v6339)) & 0x3f))
  t106 = (v6355 ^ v6333)
  t107 = (v6362 * v6322)
  t108 = concat(0x0, (0x1 & ((v6318 == 1) ? 0x1 : 0x0)))
  t109 = (v6369 ^ v6151)
  t110 = (v6389 ^ v6382)
  t111 = concat(0x0, ((v6403 == 1) ? 0x1 : 0x0))
  t112 = (v6422 ^ v6420)
  t113 = (v6424 * v6420)
  t114 = (v6435 >> 0x3c)
  t115 = (v6444 >> 0x20)
  t116 = (v6446 >> (zext<64>(extract<7:0>(v6437)) & 0x3f))
  t117 = (v6453 ^ v6431)
  t118 = (v6460 * v6420)
  t119 = (v6467 ^ v6151)
  t120 = (v6307 + v6271)
  t121 = (v6497 - v6489)
  t122 = (v6507 + v6499)
  t123 = zext<?>(v6518)
  t124 = zext<?>(v6521)
  t125 = (v6509 * v6529)
  t126 = concat(extract<63:8>(v6064), 0x1)
  t127 = (v6646 + v6489)
  t128 = (v6907 - v6870)
  t129 = (v6870 + v6917)
  t130 = (v6945 - v6943)
  t131 = (v6967 - v6959)
  t132 = (v6981 ^ v6977)
  t133 = (v6983 * v6977)
  t134 = (v6994 >> 0x3c)
  t135 = (v7003 >> 0x20)
  t136 = (v7005 >> (zext<64>(extract<7:0>(v6996)) & 0x3f))
  t137 = (v7021 ^ v7019)
  t138 = (v7023 * v7019)
  t139 = (v7034 >> 0x3c)
  t140 = (v7043 >> 0x20)
  t141 = (v7045 >> (zext<64>(extract<7:0>(v7036)) & 0x3f))
  t142 = (v7012 ^ v6990)
  t143 = (v7059 * v6977)
  t144 = (v7052 ^ v7030)
  t145 = (v7070 * v7019)
  t146 = (v7077 ^ v7066)
  t147 = concat(0xdf63c6ff7664a2, ((v7122 == 1) ? 0x1 : 0x0))
  t148 = (v7132 ^ v7130)
  t149 = (v7134 * v7130)
  t150 = (v7145 >> 0x3c)
  t151 = (v7154 >> 0x20)
  t152 = (v7156 >> (zext<64>(extract<7:0>(v7147)) & 0x3f))
  t153 = (v7163 ^ v7141)
  t154 = (v7170 * v7130)
  t155 = (v7177 ^ v7066)
  t156 = concat(0xe94edf48d07a30, ((v7196 == 1) ? 0x1 : 0x0))
  t157 = (v7206 ^ v7204)
  t158 = (v7208 * v7204)
  t159 = (v7219 >> 0x3c)
  t160 = (v7228 >> 0x20)
  t161 = (v7230 >> (zext<64>(extract<7:0>(v7221)) & 0x3f))
  t162 = (v7237 ^ v7215)
  t163 = (v7244 * v7204)
  t164 = (v7251 ^ v7066)
  t165 = concat(extract<63:8>(v7141), ((v7270 == 1) ? 0x1 : 0x0))
  t166 = (v7280 ^ v7278)
  t167 = (v7282 * v7278)
  t168 = (v7293 >> 0x3c)
  t169 = (v7302 >> 0x20)
  t170 = (v7304 >> (zext<64>(extract<7:0>(v7295)) & 0x3f))
  t171 = (v7311 ^ v7289)
  t172 = (v7335 * v7278)
  t173 = (v7342 ^ v7066)
  t174 = (v7364 - v6870)
  t175 = (v7366 - v6917)
  t176 = (v7398 + v7390)
  t177 = (v6870 + v3266)
  t178 = (v7408 + v6917)
  t179 = (v7440 + v7432)
  t180 = concat(0xe94edf48d07a30, (((v7196 == 1) ? 0x1 : 0x0) & ((v7122 == 1) ? 0x1 : 0x0)))
  t181 = concat(0xe94edf48d07a30, ((((v7196 == 1) ? 0x1 : 0x0) & ((v7122 == 1) ? 0x1 : 0x0)) & ((v7270 == 1) ? 0x1 : 0x0)))
  t182 = zext<?>(v7465)
  t183 = (v7500 * v7502)
  t184 = (v7510 * v7508)
  t185 = (v7516 * v7502)
  t186 = (v7527 + v7512)
  t187 = (v7537 | v6279)
  t188 = (v7529 * v7539)
  t189 = (v7504 + v7546)
  t190 = (v7512 - v7546)
  t191 = (v7546 + v7583)
  t192 = (v7523 - v7587)
  t193 = (v7571 + v7611)
  t194 = (v7621 - v7583)
  t195 = (v7583 + v7563)
  t196 = (v7749 * v7550)
  t197 = (v7757 + v7723)
  t198 = (v7778 - v7761)
  t199 = (v7788 + v7780)
  t200 = (v7802 - v7761)
  t201 = (v7804 - v7798)
  t202 = (v7822 + v7820)
  t203 = (v7798 + v7761)
  t204 = (v7840 + v7832)
  t205 = (v7913 | v6215)
  t206 = (v7924 * v7611)
  t207 = (v7915 | v6253)
  t208 = concat(extract<63:8>(v7930), ((v7935 == 0) ? 0x1 : 0x0))
  t209 = zext<?>(v7947)
  t210 = (v7948 | v7581)
  t211 = (v7950 * v7611)
  t212 = (v7963 * v7961)
  t213 = (v7965 + v7926)
  t214 = (v7957 * v7922)
  t215 = (v7993 * v7985)
  t216 = (v7611 * v7961)
  t217 = (v7995 + v7977)
  t218 = (v7999 + v7977)
  t219 = (v8066 | v7581)
  t220 = (v8073 * v4509)
  t221 = (v8080 + v4631)
  t222 = concat(0xd6c4356a821830, ((v7196 == 1) ? 0x1 : 0x0))
  t223 = concat(0xd6c4356a821830, (((v7196 == 1) ? 0x1 : 0x0) & ((v7270 == 1) ? 0x1 : 0x0)))
  t224 = concat(0xd6c4356a821830, ((((v7196 == 1) ? 0x1 : 0x0) & ((v7270 == 1) ? 0x1 : 0x0)) & ((v7122 == 1) ? 0x1 : 0x0)))
  t225 = zext<?>(v8157)
  t226 = zext<?>(v8172)
  t227 = (v8238 | v8245)
  t228 = (v8247 | v8213)
  t229 = (v8254 * v8125)
  t230 = extract<127:64>((zext<?>(v8254) * 0xb3623902c33bdde4))
  t231 = (v8265 + v8094)
  t232 = ((v8270 + v8111) + zext<?>(v8280))
  t233 = (v8294 + v8278)
  t234 = ((v8315 + v8286) + zext<?>(v8298))
  t235 = -(v8336)
  t236 = (v8340 * v8064)
  t237 = (v7771 - v8336)
  t238 = (v8352 - v8348)
  t239 = (v8370 + v8360)
  t240 = (v8382 + v8368)
  t241 = (v8336 + v8386)
  t242 = -(v8386)
  t243 = (v8506 * v8245)
  t244 = (v8498 - v8508)
  t245 = (v8471 + v8508)
  t246 = (v8490 - v8508)
  t247 = (v8528 + v8544)
  t248 = (v8536 - v8544)
  t249 = (v8659 * v8245)
  t250 = (v8667 + v8647)
  t251 = -(v8671)
  t252 = (v8679 + v8703)
  t253 = (v8685 - v8703)
  t254 = (v8693 - v8703)
  t255 = (v9065 + v9057)
  t256 = (v9067 * v7539)
  t257 = (v9048 + v9079)
  t258 = (v9099 - v9091)
  t259 = (v9083 + v9101)
  t260 = (v9057 + v2794)
  t261 = (v9117 - v9079)
  t262 = (v9125 - v9135)
  t263 = (v9135 + v9091)
  t264 = (v9159 + v9151)
  t265 = (v9192 + v6471)
  t266 = (v9200 * v9208)
  t267 = (v9190 - v9210)
  t268 = (v9232 + v9224)
  t269 = (v9224 + v7346)
  t270 = (v9264 + v9256)
  t271 = (v9282 + v9274)
  t272 = (v9216 + v5925)
  t273 = (v9336 * v9338)
  t274 = (v9344 * v9338)
  t275 = (v9350 + v9346)
  t276 = (v9346 - v9360)
  t277 = (v9364 + v9372)
  t278 = (v9374 * v9208)
  t279 = (v9364 - v9376)
  t280 = (v9388 + v9380)
  t281 = (v9380 - v9398)
  t282 = (v9372 + v9402)
  t283 = (v9430 + v9422)
  t284 = (v9452 + v9444)
  t285 = (v9340 + v3580)
  t286 = (v9466 + v9360)
  t287 = (v9474 + v9376)
  t288 = (v9482 + v9398)
  t289 = (v9514 + v8824)
  t290 = (v9530 + v9522)
  t291 = zext<?>(v9596)
  t292 = extract<63:56>(v2048)
  t293 = extract<55:48>(v2048)
  t294 = extract<47:40>(v2048)
  t295 = extract<39:32>(v2048)
  t296 = extract<31:24>(v2048)
  t297 = extract<23:16>(v2048)
  t298 = extract<15:8>(v2048)
  t299 = extract<63:56>(v2050)
  t300 = extract<55:48>(v2050)
  t301 = extract<47:40>(v2050)
  t302 = extract<39:32>(v2050)
  t303 = extract<31:24>(v2050)
  t304 = extract<23:16>(v2050)
  t305 = extract<15:8>(v2050)
  t306 = extract<63:56>(v2054)
  t307 = extract<55:48>(v2054)
  t308 = extract<47:40>(v2054)
  t309 = extract<39:32>(v2054)
  t310 = extract<31:24>(v2054)
  t311 = extract<23:16>(v2054)
  t312 = extract<15:8>(v2054)
  t313 = extract<63:56>(v2058)
  t314 = extract<55:48>(v2058)
  t315 = extract<47:40>(v2058)
  t316 = extract<39:32>(v2058)
  t317 = extract<31:24>(v2058)
  t318 = extract<23:16>(v2058)
  t319 = extract<15:8>(v2058)
  t320 = extract<63:56>(v2056)
  t321 = extract<55:48>(v2056)
  t322 = extract<47:40>(v2056)
  t323 = extract<39:32>(v2056)
  t324 = extract<31:24>(v2056)
  t325 = extract<23:16>(v2056)
  t326 = extract<15:8>(v2056)
  t327 = extract<63:56>(v2051)
  t328 = extract<55:48>(v2051)
  t329 = extract<47:40>(v2051)
  t330 = extract<39:32>(v2051)
  t331 = extract<31:24>(v2051)
  t332 = extract<23:16>(v2051)
  t333 = extract<15:8>(v2051)
  t334 = extract<63:56>(v2053)
  t335 = extract<55:48>(v2053)
  t336 = extract<47:40>(v2053)
  t337 = extract<39:32>(v2053)
  t338 = extract<31:24>(v2053)
  t339 = extract<23:16>(v2053)
  t340 = extract<15:8>(v2053)
  t341 = extract<63:56>(v2055)
  t342 = extract<55:48>(v2055)
  t343 = extract<47:40>(v2055)
  t344 = extract<39:32>(v2055)
  t345 = extract<31:24>(v2055)
  t346 = extract<23:16>(v2055)
  t347 = extract<15:8>(v2055)
  t348 = extract<63:56>(v2057)
  t349 = extract<55:48>(v2057)
  t350 = extract<47:40>(v2057)
  t351 = extract<39:32>(v2057)
  t352 = extract<31:24>(v2057)
  t353 = extract<23:16>(v2057)
  t354 = extract<15:8>(v2057)
  t355 = extract<63:56>(v2403)
  t356 = extract<55:48>(v2403)
  t357 = extract<47:40>(v2403)
  t358 = extract<39:32>(v2403)
  t359 = extract<31:24>(v2403)
  t360 = extract<23:16>(v2403)
  t361 = extract<15:8>(v2403)
  t362 = extract<63:56>(v2059)
  t363 = extract<55:48>(v2059)
  t364 = extract<47:40>(v2059)
  t365 = extract<39:32>(v2059)
  t366 = extract<31:24>(v2059)
  t367 = extract<23:16>(v2059)
  t368 = extract<15:8>(v2059)
  t369 = extract<63:56>(v2049)
  t370 = extract<55:48>(v2049)
  t371 = extract<47:40>(v2049)
  t372 = extract<39:32>(v2049)
  t373 = extract<31:24>(v2049)
  t374 = extract<23:16>(v2049)
  t375 = extract<15:8>(v2049)
  t376 = extract<63:56>(v2794)
  t377 = extract<55:48>(v2794)
  t378 = extract<47:40>(v2794)
  t379 = extract<39:32>(v2794)
  t380 = extract<31:24>(v2794)
  t381 = extract<23:16>(v2794)
  t382 = extract<15:8>(v2794)
  t383 = extract<63:56>(v2848)
  t384 = extract<55:48>(v2848)
  t385 = extract<47:40>(v2848)
  t386 = extract<39:32>(v2848)
  t387 = extract<31:24>(v2848)
  t388 = extract<23:16>(v2848)
  t389 = extract<15:8>(v2848)
  t390 = extract<63:56>(v3175)
  t391 = extract<55:48>(v3175)
  t392 = extract<47:40>(v3175)
  t393 = extract<39:32>(v3175)
  t394 = extract<31:24>(v3175)
  t395 = extract<23:16>(v3175)
  t396 = extract<15:8>(v3175)
  t397 = (extract<31:0>(v3175) - 0xd0a4c14a)
  t398 = (v3188 + 0x43043025)
  t399 = extract<31:0>((v3168 + v3206))
  t400 = (v3221 + 0xbcfbcfdb)
  t401 = extract<63:56>(v3279)
  t402 = extract<55:48>(v3279)
  t403 = extract<47:40>(v3279)
  t404 = extract<39:32>(v3279)
  t405 = extract<31:24>(v3279)
  t406 = extract<23:16>(v3279)
  t407 = extract<15:8>(v3279)
  t408 = extract<63:56>(v3292)
  t409 = extract<55:48>(v3292)
  t410 = extract<47:40>(v3292)
  t411 = extract<39:32>(v3292)
  t412 = extract<31:24>(v3292)
  t413 = extract<23:16>(v3292)
  t414 = extract<15:8>(v3292)
  t415 = extract<63:56>(v3312)
  t416 = extract<55:48>(v3312)
  t417 = extract<47:40>(v3312)
  t418 = extract<39:32>(v3312)
  t419 = extract<31:24>(v3312)
  t420 = extract<23:16>(v3312)
  t421 = extract<15:8>(v3312)
  t422 = extract<63:56>(v3325)
  t423 = extract<55:48>(v3325)
  t424 = extract<47:40>(v3325)
  t425 = extract<39:32>(v3325)
  t426 = extract<31:24>(v3325)
  t427 = extract<23:16>(v3325)
  t428 = extract<15:8>(v3325)
  t429 = extract<63:56>(v3366)
  t430 = extract<55:48>(v3366)
  t431 = extract<47:40>(v3366)
  t432 = extract<39:32>(v3366)
  t433 = extract<31:24>(v3366)
  t434 = extract<23:16>(v3366)
  t435 = extract<15:8>(v3366)
  t436 = extract<63:56>(v3379)
  t437 = extract<55:48>(v3379)
  t438 = extract<47:40>(v3379)
  t439 = extract<39:32>(v3379)
  t440 = extract<31:24>(v3379)
  t441 = extract<23:16>(v3379)
  t442 = extract<15:8>(v3379)
  t443 = extract<15:0>(v2055)
  t444 = zext<?>(v3392)
  t445 = extract<63:56>(v3407)
  t446 = extract<55:48>(v3407)
  t447 = extract<47:40>(v3407)
  t448 = extract<39:32>(v3407)
  t449 = extract<31:24>(v3407)
  t450 = extract<23:16>(v3407)
  t451 = extract<15:8>(v3407)
  t452 = extract<31:24>(v3224)
  t453 = extract<23:16>(v3224)
  t454 = extract<15:8>(v3224)
  t455 = extract<7:0>(v3224)
  t456 = extract<7:0>(v2055)
  t457 = extract<63:56>(v3901)
  t458 = extract<55:48>(v3901)
  t459 = extract<47:40>(v3901)
  t460 = extract<39:32>(v3901)
  t461 = extract<31:24>(v3901)
  t462 = extract<23:16>(v3901)
  t463 = extract<15:8>(v3901)
  t464 = extract<63:56>(v5925)
  t465 = extract<55:48>(v5925)
  t466 = extract<47:40>(v5925)
  t467 = extract<39:32>(v5925)
  t468 = extract<31:24>(v5925)
  t469 = extract<23:16>(v5925)
  t470 = extract<15:8>(v5925)
  t471 = (v6020 - v6027)
  t472 = (extract<31:0>(v6039) & extract<31:0>(v5967))
  t473 = extract<63:56>(v6042)
  t474 = extract<55:48>(v6042)
  t475 = extract<47:40>(v6042)
  t476 = extract<39:32>(v6042)
  t477 = extract<31:24>(v6041)
  t478 = extract<23:16>(v6041)
  t479 = extract<15:8>(v6041)
  t480 = extract<63:56>(v6215)
  t481 = extract<55:48>(v6215)
  t482 = extract<47:40>(v6215)
  t483 = extract<39:32>(v6215)
  t484 = extract<31:24>(v6215)
  t485 = extract<23:16>(v6215)
  t486 = extract<15:8>(v6215)
  t487 = extract<63:56>(v6253)
  t488 = extract<55:48>(v6253)
  t489 = extract<47:40>(v6253)
  t490 = extract<39:32>(v6253)
  t491 = extract<31:24>(v6253)
  t492 = extract<23:16>(v6253)
  t493 = extract<15:8>(v6253)
  t494 = extract<63:56>(v6398)
  t495 = extract<55:48>(v6398)
  t496 = extract<47:40>(v6398)
  t497 = extract<39:32>(v6398)
  t498 = extract<31:24>(v6398)
  t499 = extract<23:16>(v6398)
  t500 = extract<15:8>(v6398)
  t501 = extract<63:56>(v6471)
  t502 = extract<55:48>(v6471)
  t503 = extract<47:40>(v6471)
  t504 = extract<39:32>(v6471)
  t505 = extract<31:24>(v6471)
  t506 = extract<23:16>(v6471)
  t507 = extract<15:8>(v6471)
  t508 = (0x1 & ((v6318 == 1) ? 0x1 : 0x0))
  t509 = zext<?>(v6517)
  t510 = (extract<31:0>(v6418) & v6518)
  t511 = extract<63:56>(v6522)
  t512 = extract<55:48>(v6522)
  t513 = extract<47:40>(v6522)
  t514 = extract<39:32>(v6522)
  t515 = extract<31:24>(v6521)
  t516 = extract<23:16>(v6521)
  t517 = extract<15:8>(v6521)
  t518 = (v7107 - v7114)
  t519 = ((v7122 == 1) ? 0x1 : 0x0)
  t520 = (v7181 - v7188)
  t521 = ((v7196 == 1) ? 0x1 : 0x0)
  t522 = (v7255 - v7262)
  t523 = ((v7270 == 1) ? 0x1 : 0x0)
  t524 = extract<63:56>(v7346)
  t525 = extract<55:48>(v7346)
  t526 = extract<47:40>(v7346)
  t527 = extract<39:32>(v7346)
  t528 = extract<31:24>(v7346)
  t529 = extract<23:16>(v7346)
  t530 = extract<15:8>(v7346)
  t531 = ((((v7196 == 1) ? 0x1 : 0x0) & ((v7122 == 1) ? 0x1 : 0x0)) & ((v7270 == 1) ? 0x1 : 0x0))
  t532 = zext<?>(v7464)
  t533 = extract<63:56>(v7481)
  t534 = extract<55:48>(v7481)
  t535 = extract<47:40>(v7481)
  t536 = extract<39:32>(v7481)
  t537 = extract<31:24>(v7481)
  t538 = extract<23:16>(v7481)
  t539 = extract<15:8>(v7481)
  t540 = extract<63:56>(v7539)
  t541 = extract<55:48>(v7539)
  t542 = extract<47:40>(v7539)
  t543 = extract<39:32>(v7539)
  t544 = extract<31:24>(v7539)
  t545 = extract<23:16>(v7539)
  t546 = extract<15:8>(v7539)
  t547 = extract<63:56>(v7700)
  t548 = extract<55:48>(v7700)
  t549 = extract<47:40>(v7700)
  t550 = extract<39:32>(v7700)
  t551 = extract<31:24>(v7700)
  t552 = extract<23:16>(v7700)
  t553 = extract<15:8>(v7700)
  t554 = extract<63:56>(v7894)
  t555 = extract<55:48>(v7894)
  t556 = extract<47:40>(v7894)
  t557 = extract<39:32>(v7894)
  t558 = extract<31:24>(v7894)
  t559 = extract<23:16>(v7894)
  t560 = extract<15:8>(v7894)
  t561 = ((v7935 == 0) ? 0x1 : 0x0)
  t562 = zext<?>(v7946)
  t563 = extract<63:56>(v8045)
  t564 = extract<55:48>(v8045)
  t565 = extract<47:40>(v8045)
  t566 = extract<39:32>(v8045)
  t567 = extract<31:24>(v8045)
  t568 = extract<23:16>(v8045)
  t569 = extract<15:8>(v8045)
  t570 = extract<31:0>(v8150)
  t571 = ((((v7196 == 1) ? 0x1 : 0x0) & ((v7270 == 1) ? 0x1 : 0x0)) & ((v7122 == 1) ? 0x1 : 0x0))
  t572 = zext<?>(v8171)
  t573 = extract<63:56>(v8296)
  t574 = extract<55:48>(v8296)
  t575 = extract<47:40>(v8296)
  t576 = extract<39:32>(v8296)
  t577 = extract<31:24>(v8296)
  t578 = extract<23:16>(v8296)
  t579 = extract<15:8>(v8296)
  t580 = extract<63:56>(v8317)
  t581 = extract<55:48>(v8317)
  t582 = extract<47:40>(v8317)
  t583 = extract<39:32>(v8317)
  t584 = extract<31:24>(v8317)
  t585 = extract<23:16>(v8317)
  t586 = extract<15:8>(v8317)
  t587 = extract<63:56>(v8824)
  t588 = extract<55:48>(v8824)
  t589 = extract<47:40>(v8824)
  t590 = extract<39:32>(v8824)
  t591 = extract<31:24>(v8824)
  t592 = extract<23:16>(v8824)
  t593 = extract<15:8>(v8824)
  t594 = extract<63:56>(v8837)
  t595 = extract<55:48>(v8837)
  t596 = extract<47:40>(v8837)
  t597 = extract<39:32>(v8837)
  t598 = extract<31:24>(v8837)
  t599 = extract<23:16>(v8837)
  t600 = extract<15:8>(v8837)
  t601 = extract<63:56>(v8850)
  t602 = extract<55:48>(v8850)
  t603 = extract<47:40>(v8850)
  t604 = extract<39:32>(v8850)
  t605 = extract<31:24>(v8850)
  t606 = extract<23:16>(v8850)
  t607 = extract<15:8>(v8850)
  t608 = extract<63:56>(v8863)
  t609 = extract<55:48>(v8863)
  t610 = extract<47:40>(v8863)
  t611 = extract<39:32>(v8863)
  t612 = extract<31:24>(v8863)
  t613 = extract<23:16>(v8863)
  t614 = extract<15:8>(v8863)
  t615 = extract<63:56>(v8084)
  t616 = extract<55:48>(v8084)
  t617 = extract<47:40>(v8084)
  t618 = extract<39:32>(v8084)
  t619 = extract<31:24>(v8084)
  t620 = extract<23:16>(v8084)
  t621 = extract<15:8>(v8084)
  t622 = extract<63:56>(v8887)
  t623 = extract<55:48>(v8887)
  t624 = extract<47:40>(v8887)
  t625 = extract<39:32>(v8887)
  t626 = extract<31:24>(v8887)
  t627 = extract<23:16>(v8887)
  t628 = extract<15:8>(v8887)
  t629 = extract<63:56>(v8900)
  t630 = extract<55:48>(v8900)
  t631 = extract<47:40>(v8900)
  t632 = extract<39:32>(v8900)
  t633 = extract<31:24>(v8900)
  t634 = extract<23:16>(v8900)
  t635 = extract<15:8>(v8900)
  t636 = extract<63:56>(v8416)
  t637 = extract<55:48>(v8416)
  t638 = extract<47:40>(v8416)
  t639 = extract<39:32>(v8416)
  t640 = extract<31:24>(v8416)
  t641 = extract<23:16>(v8416)
  t642 = extract<15:8>(v8416)
  t643 = extract<63:56>(v8568)
  t644 = extract<55:48>(v8568)
  t645 = extract<47:40>(v8568)
  t646 = extract<39:32>(v8568)
  t647 = extract<31:24>(v8568)
  t648 = extract<23:16>(v8568)
  t649 = extract<15:8>(v8568)
  t650 = extract<63:56>(v8619)
  t651 = extract<55:48>(v8619)
  t652 = extract<47:40>(v8619)
  t653 = extract<39:32>(v8619)
  t654 = extract<31:24>(v8619)
  t655 = extract<23:16>(v8619)
  t656 = extract<15:8>(v8619)
  t657 = extract<63:56>(v8755)
  t658 = extract<55:48>(v8755)
  t659 = extract<47:40>(v8755)
  t660 = extract<39:32>(v8755)
  t661 = extract<31:24>(v8755)
  t662 = extract<23:16>(v8755)
  t663 = extract<15:8>(v8755)
  t664 = extract<63:56>(v9169)
  t665 = extract<55:48>(v9169)
  t666 = extract<47:40>(v9169)
  t667 = extract<39:32>(v9169)
  t668 = extract<31:24>(v9169)
  t669 = extract<23:16>(v9169)
  t670 = extract<15:8>(v9169)
  t671 = extract<63:56>(v9298)
  t672 = extract<55:48>(v9298)
  t673 = extract<47:40>(v9298)
  t674 = extract<39:32>(v9298)
  t675 = extract<31:24>(v9298)
  t676 = extract<23:16>(v9298)
  t677 = extract<15:8>(v9298)
  t678 = extract<63:56>(v9317)
  t679 = extract<55:48>(v9317)
  t680 = extract<47:40>(v9317)
  t681 = extract<39:32>(v9317)
  t682 = extract<31:24>(v9317)
  t683 = extract<23:16>(v9317)
  t684 = extract<15:8>(v9317)
  t685 = concat(v8890, v8891, v8892, v8893, v8894, v8895, v8896, v8897, v8903, v8904, v8905, v8906, v8907, v8908, v8909, v8910)
  t686 = extract<7:0>(v9601)
  t687 = (0x2 * extract<7:0>(v9601))
  t688 = (0x3 * extract<7:0>(v9601))
  t689 = (0x4 * extract<7:0>(v9601))
  t690 = (0x5 * extract<7:0>(v9601))
  t691 = (0x6 * extract<7:0>(v9601))
  t692 = (0x7 * extract<7:0>(v9601))
  t693 = (0x8 * extract<7:0>(v9601))
  t694 = (0x9 * extract<7:0>(v9601))
  t695 = (0xa * extract<7:0>(v9601))
  t696 = (0xb * extract<7:0>(v9601))
  t697 = (0xc * extract<7:0>(v9601))
  t698 = (0xd * extract<7:0>(v9601))
  t699 = (0xe * extract<7:0>(v9601))
  t700 = (0xf * extract<7:0>(v9601))
  t701 = (0x10 * extract<7:0>(v9601))
  t702 = (0x11 * extract<7:0>(v9601))
  t703 = (0x12 * extract<7:0>(v9601))
  t704 = (0x13 * extract<7:0>(v9601))
  t705 = (0x14 * extract<7:0>(v9601))
  t706 = (0x15 * extract<7:0>(v9601))
  t707 = (0x16 * extract<7:0>(v9601))
  t708 = (0x17 * extract<7:0>(v9601))
  t709 = (0x18 * extract<7:0>(v9601))
  t710 = (0x19 * extract<7:0>(v9601))
  t711 = (0x1a * extract<7:0>(v9601))
  t712 = (0x1b * extract<7:0>(v9601))
  t713 = (0x1c * extract<7:0>(v9601))
  t714 = (0x1d * extract<7:0>(v9601))
  t715 = (0x1e * extract<7:0>(v9601))
  t716 = (0x1f * extract<7:0>(v9601))
  t717 = (0x20 * extract<7:0>(v9601))
  t718 = (0x21 * extract<7:0>(v9601))
  t719 = (0x22 * extract<7:0>(v9601))
  t720 = (0x23 * extract<7:0>(v9601))
  t721 = (0x24 * extract<7:0>(v9601))
  t722 = (0x25 * extract<7:0>(v9601))
  t723 = (0x26 * extract<7:0>(v9601))
  t724 = (0x27 * extract<7:0>(v9601))
  t725 = (0x28 * extract<7:0>(v9601))
  t726 = (0x29 * extract<7:0>(v9601))
  t727 = (0x2a * extract<7:0>(v9601))
  t728 = (0x2b * extract<7:0>(v9601))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1424f9b2e: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1415a9ed4: mov rbp, rsp
    rbp = v2770;

    // 0x1415a9ede: mov rdi, qword ptr [r12 + 0xa8]
    rdi = v2315;

    // 0x1415a9ee6: mov r10, qword ptr [r12 + 0x170]
    r10 = v2049;

    // 0x1415a9eee: mov r11, qword ptr [r12 + 0x198]
    r11 = v2731;

    // 0x1415a9f03: setb r13b
    r13 = t1;

    // 0x1415a9f1d: mov r8, rdx
    r8 = v2831;

    // 0x1415a9f2e: imul rsi, r10
    rsi = t2;

    // 0x1415a9f4d: mov rdx, rsi
    rdx = v2848;

    // 0x1415a9f50: mov r14, rsi
    r14 = v2848;

    // 0x1415a9f5a: sub rdx, r9
    rdx = t3;

    // 0x1415a9f6a: add rcx, rdx
    rcx = t4;

    // 0x1415a9f6d: imul rcx, r8
    rcx = v2907;

    // 0x1415a9f9c: mov rax, rdx
    rax = v2966;

    // 0x1415a9fd4: mov rdx, rdi
    rdx = v2792;

    // 0x1415a9fde: mov r9, qword ptr [r12 + 0xf0]
    r9 = v2406;

    // 0x1415a9ffc: add r8, rsi
    r8 = v3085;

    // 0x1415a9fff: sub r8, rcx
    r8 = t5;

    // 0x1415aa00c: add rsi, r8
    rsi = t6;

    // 0x1415aa00f: mov rdx, rax
    rdx = v2968;

    // 0x1415aa012: imul rsi, rax
    rsi = v3111;

    // 0x1415aa016: add rsi, rcx
    rsi = t7;

    // 0x1415aa047: mov r8, qword ptr [r12 + 0x150]
    r8 = v2403;

    // 0x1415aa053: sub r8d, ecx
    r8 = t8;

    // 0x1415aa056: add r8d, 0x43043025
    r8 = t9;

    // 0x1415aa05d: imul r8d, edx
    r8 = t9;

    // 0x1415aa065: lea ebx, [rcx + r8]
    rbx = t10;

    // 0x1415aa069: add ebx, 0xbcfbcfdb
    rbx = t11;

    // 0x1415aa06f: lea r9, [rsi + rbp]
    r9 = t12;

    // 0x1415aa073: add r9, -0xb0
    r9 = t13;

    // 0x1415aa07a: neg rsi
    rsi = t14;

    // 0x1415aa085: mov rcx, qword ptr [r12]
    rcx = v2710;

    // 0x1415aa090: mov rcx, qword ptr [r12 + 8]
    rcx = v2048;

    // 0x1415aa09c: mov rcx, qword ptr [r12 + 0x30]
    rcx = v2050;

    // 0x1415aa0af: mov rax, qword ptr [r12 + 0x50]
    rax = v2054;

    // 0x1415aa0b8: mov rcx, qword ptr [r12 + 0x88]
    rcx = v2058;

    // 0x1415aa0c7: mov rax, qword ptr [r12 + 0xc0]
    rax = v2390;

    // 0x1415aa0ed: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v2051;

    // 0x1415aa0fc: mov rcx, qword ptr [r12 + 0xf8]
    rcx = v2053;

    // 0x1415aa108: movzx ecx, word ptr [r12 + 0x100]
    rcx = t15;

    // 0x1415aa118: mov r8, qword ptr [r12 + 0x120]
    r8 = v2057;

    // 0x1415aa16f: imul r9, r10
    r9 = t16;

    // 0x1415aa173: add r9, rbp
    r9 = t17;

    // 0x1415aa176: add r9, -0xb0
    r9 = t18;

    // 0x1415aa17d: sub r9, rsi
    r9 = t19;

    // 0x1415aa18a: add r10, r9
    r10 = t20;

    // 0x1415aa18d: or r13b, dl
    r13 = t21;

    // 0x1415aa194: imul r10, r9
    r10 = v3507;

    // 0x1415aa198: add rsi, r14
    rsi = t22;

    // 0x1415aa19b: add rsi, r10
    rsi = t23;

    // 0x1415aa1c9: mov r10, r12
    r10 = v3576;

    // 0x1415aa1cc: mov rdx, rax
    rdx = v3338;

    // 0x1415aa1e2: imul rbx, r9
    rbx = v3600;

    // 0x1415aa218: mov r8, qword ptr [rbp - 0x90]
    r8 = v2981;

    // 0x1415aa223: mov rax, qword ptr [rbp - 0x38]
    rax = v3063;

    // 0x1415aa22b: mov rbx, r12
    rbx = v3576;

    // 0x1415aa234: sub r10, r14
    r10 = v3682;

    // 0x1415aa23a: add r9, r14
    r9 = v3698;

    // 0x1415aa23d: mov rsi, qword ptr [rbp - 0xc8]
    rsi = v2936;

    // 0x1415aa252: add r9, r10
    r9 = v3706;

    // 0x1415aa27e: mov rsi, r8
    rsi = v3662;

    // 0x1415aa285: mov r8, rax
    r8 = v3666;

    // 0x1415aa28f: sub r9, r10
    r9 = v3775;

    // 0x1415aa295: add rcx, r10
    rcx = v3791;

    // 0x1415aa29c: add rcx, r9
    rcx = v3799;

    // 0x1415aa2d4: mov r14, r8
    r14 = v3769;

    // 0x1415aa2da: sub r9, r10
    r9 = v3855;

    // 0x1415aa2e0: add rcx, r10
    rcx = v3871;

    // 0x1415aa2e7: add rcx, r9
    rcx = v3879;

    // 0x1415aa2f4: mov rax, qword ptr [rbp - 0x30]
    rax = v3379;

    // 0x1415aa31a: mov r10, r14
    r10 = v3853;

    // 0x1415aa324: sub r8, r9
    r8 = v3941;

    // 0x1415aa32a: add rcx, r9
    rcx = v3957;

    // 0x1415aa331: add rcx, r8
    rcx = v3965;

    // 0x1415aa34e: mov r14, rdi
    r14 = v2792;

    // 0x1415aa369: mov rcx, r12
    rcx = v4027;

    // 0x1415aa36c: mov rdi, qword ptr [rbp - 0x40]
    rdi = v3312;

    // 0x1415aa370: sub rcx, rdi
    rcx = t24;

    // 0x1415aa37e: mov r8, rax
    r8 = v4045;

    // 0x1415aa381: sub r8, rdi
    r8 = t25;

    // 0x1415aa384: sub r8, rcx
    r8 = v4049;

    // 0x1415aa387: add rcx, rdi
    rcx = v4031;

    // 0x1415aa3b9: mov rdi, r10
    rdi = v3935;

    // 0x1415aa3bc: sub r8, r9
    r8 = v4100;

    // 0x1415aa3c6: add rcx, r9
    rcx = v4126;

    // 0x1415aa3c9: add rcx, r8
    rcx = v4134;

    // 0x1415aa3dc: mov r15, rdx
    r15 = v3580;

    // 0x1415aa3e6: mov rcx, rdx
    rcx = v3580;

    // 0x1415aa3f9: mov rdx, qword ptr [rbp - 0x10]
    rdx = v3031;

    // 0x1415aa430: mov r12, rdi
    r12 = v4112;

    // 0x1415aa437: add rcx, r10
    rcx = v4258;

    // 0x1415aa43a: mov r13, qword ptr [rbp - 0x20]
    r13 = v2831;

    // 0x1415aa43e: imul r9, r13
    r9 = v4215;

    // 0x1415aa452: mov rax, qword ptr [rbp - 0x50]
    rax = v2968;

    // 0x1415aa456: imul rdi, rax
    rdi = v4296;

    // 0x1415aa487: mov r9, rsi
    r9 = v3765;

    // 0x1415aa4a1: add r8, r10
    r8 = v4374;

    // 0x1415aa4a4: imul rcx, r13
    rcx = v4337;

    // 0x1415aa4b8: imul r15, rax
    r15 = v4408;

    // 0x1415aa4bc: mov r10, rax
    r10 = v4304;

    // 0x1415aa52d: add rdx, r8
    rdx = v4536;

    // 0x1415aa533: imul rcx, r13
    rcx = v4552;

    // 0x1415aa557: imul r8, r10
    r8 = v4574;

    // 0x1415aa58c: mov r13, qword ptr [rbp - 0x28]
    r13 = v3164;

    // 0x1415aa594: add r9, rax
    r9 = v4662;

    // 0x1415aa5a3: mov rcx, qword ptr [rbp - 0x18]
    rcx = v3630;

    // 0x1415aa5a7: mov r10, rcx
    r10 = v4697;

    // 0x1415aa5ad: mov rbx, rcx
    rbx = v4697;

    // 0x1415aa5b0: mov rsi, rcx
    rsi = v4697;

    // 0x1415aa5c1: mov r8, r9
    r8 = v4726;

    // 0x1415aa5cf: add r8, rdx
    r8 = v4739;

    // 0x1415aa5d9: mov rax, r11
    rax = v4751;

    // 0x1415aa61b: add r10, rbx
    r10 = v4818;

    // 0x1415aa634: add rsi, r9
    rsi = v4845;

    // 0x1415aa637: add rsi, r11
    rsi = v4837;

    // 0x1415aa67f: mov r10, r12
    r10 = v4791;

    // 0x1415aa693: adc r11, rsi
    r11 = v4871;

    // 0x1415aa6bb: mov rdx, r10
    rdx = v5071;

    // 0x1415aa6ce: mov rcx, r11
    rcx = v5054;

    // 0x1415aa6ed: mov rax, r8
    rax = v5142;

    // 0x1415aa6fb: mov rcx, r13
    rcx = v5155;

    // 0x1415aa705: mov r10, rcx
    r10 = v5168;

    // 0x1415aa718: mov r15, rax
    r15 = v5188;

    // 0x1415aa72b: mov r14, rbx
    r14 = v5215;

    // 0x1415aa731: mov rax, qword ptr [rbp - 0xd0]
    rax = v3580;

    // 0x1415aa738: mov rsi, qword ptr [rbp - 0x18]
    rsi = v4947;

    // 0x1415aa754: imul rsi, qword ptr [rbp - 0x20]
    rsi = v5266;

    // 0x1415aa78d: mov rax, qword ptr [rbp - 0x10]
    rax = v5054;

    // 0x1415aa7b6: mov r11, rdx
    r11 = v5281;

    // 0x1415aa80f: or r11, rbx
    r11 = v5468;

    // 0x1415aa823: mov r12, qword ptr [rbp - 0x58]
    r12 = v2796;

    // 0x1415aa831: add rdi, r11
    rdi = v5586;

    // 0x1415aa834: mov r15, qword ptr [rbp - 0x50]
    r15 = v2968;

    // 0x1415aa838: imul rdi, r15
    rdi = v5594;

    // 0x1415aa868: add rax, rcx
    rax = v5660;

    // 0x1415aa87c: mov r8, qword ptr [rbp - 0xb8]
    r8 = v3366;

    // 0x1415aa883: mov rdx, r8
    rdx = v5685;

    // 0x1415aa886: xor rdx, rax
    rdx = t26;

    // 0x1415aa889: imul rdx, rax
    rdx = t27;

    // 0x1415aa88d: mov rcx, rdx
    rcx = v5696;

    // 0x1415aa890: shr rcx, 0x3c
    rcx = t28;

    // 0x1415aa894: mov rdi, rdx
    rdi = v5696;

    // 0x1415aa897: shr rdi, 0x20
    rdi = t29;

    // 0x1415aa89b: shr rdi, cl
    rdi = t30;

    // 0x1415aa89e: xor rdi, rdx
    rdi = t31;

    // 0x1415aa8ab: mov rsi, r8
    rsi = v5685;

    // 0x1415aa8ae: mov r10, r8
    r10 = v5685;

    // 0x1415aa8b1: xor rsi, rdx
    rsi = t32;

    // 0x1415aa8b4: imul rsi, rdx
    rsi = t33;

    // 0x1415aa8b8: mov rcx, rsi
    rcx = v5745;

    // 0x1415aa8bb: shr rcx, 0x3c
    rcx = t34;

    // 0x1415aa8bf: mov r8, rsi
    r8 = v5745;

    // 0x1415aa8c2: shr r8, 0x20
    r8 = t35;

    // 0x1415aa8c6: shr r8, cl
    r8 = t36;

    // 0x1415aa8c9: imul rdi, rax
    rdi = t37;

    // 0x1415aa8cd: xor r8, rsi
    r8 = t38;

    // 0x1415aa8d0: imul r8, rdx
    r8 = t39;

    // 0x1415aa8d4: mov r9, r8
    r9 = v5785;

    // 0x1415aa8e1: mov rdx, r10
    rdx = v5736;

    // 0x1415aa8e4: xor rdx, rax
    rdx = t40;

    // 0x1415aa8e7: imul rdx, rax
    rdx = t41;

    // 0x1415aa8eb: mov rcx, rdx
    rcx = v5802;

    // 0x1415aa8ee: shr rcx, 0x3c
    rcx = t42;

    // 0x1415aa8f2: mov r8, rdx
    r8 = v5802;

    // 0x1415aa8f5: shr r8, 0x20
    r8 = t43;

    // 0x1415aa8f9: shr r8, cl
    r8 = t44;

    // 0x1415aa8fc: xor r8, rdx
    r8 = t45;

    // 0x1415aa8ff: imul r8, rax
    r8 = t46;

    // 0x1415aa903: xor r8, rdi
    r8 = t47;

    // 0x1415aa910: xor rsi, r8
    rsi = t48;

    // 0x1415aa91d: mov rdx, r10
    rdx = v5736;

    // 0x1415aa920: xor rdx, rax
    rdx = t49;

    // 0x1415aa923: imul rdx, rax
    rdx = t50;

    // 0x1415aa927: mov rcx, rdx
    rcx = v5869;

    // 0x1415aa92a: shr rcx, 0x3c
    rcx = t51;

    // 0x1415aa92e: mov r8, rdx
    r8 = v5869;

    // 0x1415aa931: shr r8, 0x20
    r8 = t52;

    // 0x1415aa935: shr r8, cl
    r8 = t53;

    // 0x1415aa938: xor r8, rdx
    r8 = t54;

    // 0x1415aa93b: imul r8, rax
    r8 = t55;

    // 0x1415aa93f: xor r8, rdi
    r8 = t56;

    // 0x1415aa94c: xor rcx, r8
    rcx = t57;

    // 0x1415aa94f: xor r9, rdi
    r9 = t58;

    // 0x1415aa960: add rdx, r9
    rdx = t59;

    // 0x1415aa965: or rcx, rsi
    rcx = t60;

    // 0x1415aa968: sete al
    rax = t61;

    // 0x1415aa975: mov r8, r10
    r8 = v5736;

    // 0x1415aa978: xor r8, rsi
    r8 = t62;

    // 0x1415aa97b: imul r8, rsi
    r8 = t63;

    // 0x1415aa97f: mov rcx, r8
    rcx = v5980;

    // 0x1415aa982: shr rcx, 0x3c
    rcx = t64;

    // 0x1415aa986: mov r9, r8
    r9 = v5980;

    // 0x1415aa989: shr r9, 0x20
    r9 = t65;

    // 0x1415aa98d: shr r9, cl
    r9 = t66;

    // 0x1415aa990: xor r9, r8
    r9 = t67;

    // 0x1415aa993: imul r9, rsi
    r9 = t68;

    // 0x1415aa997: xor r9, rdi
    r9 = t69;

    // 0x1415aa9ac: sete cl
    rcx = t70;

    // 0x1415aa9af: and ecx, eax
    rcx = t71;

    // 0x1415aa9b1: mov r10, rcx
    r10 = v6042;

    // 0x1415aa9c5: mov rbx, qword ptr [rbp - 0x48]
    rbx = v3175;

    // 0x1415aa9c9: mov rsi, rbx
    rsi = v6064;

    // 0x1415aa9cc: xor rsi, rax
    rsi = t72;

    // 0x1415aa9cf: imul rsi, rax
    rsi = t73;

    // 0x1415aa9d3: mov rcx, rsi
    rcx = v6075;

    // 0x1415aa9d6: shr rcx, 0x3c
    rcx = t74;

    // 0x1415aa9da: mov rdi, rsi
    rdi = v6075;

    // 0x1415aa9dd: shr rdi, 0x20
    rdi = t75;

    // 0x1415aa9e1: shr rdi, cl
    rdi = t76;

    // 0x1415aa9e4: xor rdi, rsi
    rdi = t77;

    // 0x1415aa9f1: mov r9, rbx
    r9 = v6064;

    // 0x1415aa9f4: xor r9, r8
    r9 = t78;

    // 0x1415aa9f7: imul r9, r8
    r9 = t79;

    // 0x1415aa9fb: mov rcx, r9
    rcx = v6122;

    // 0x1415aa9fe: shr rcx, 0x3c
    rcx = t80;

    // 0x1415aaa02: mov rsi, r9
    rsi = v6122;

    // 0x1415aaa05: shr rsi, 0x20
    rsi = t81;

    // 0x1415aaa09: shr rsi, cl
    rsi = t82;

    // 0x1415aaa0c: imul rdi, rax
    rdi = t83;

    // 0x1415aaa10: xor rsi, r9
    rsi = t84;

    // 0x1415aaa13: imul rsi, r8
    rsi = t85;

    // 0x1415aaa17: xor rsi, rdi
    rsi = t86;

    // 0x1415aaa24: mov r8, rbx
    r8 = v6064;

    // 0x1415aaa27: xor r8, rax
    r8 = t87;

    // 0x1415aaa2a: imul r8, rax
    r8 = t88;

    // 0x1415aaa2e: mov rcx, r8
    rcx = v6184;

    // 0x1415aaa31: shr rcx, 0x3c
    rcx = t89;

    // 0x1415aaa35: mov r9, r8
    r9 = v6184;

    // 0x1415aaa38: shr r9, 0x20
    r9 = t90;

    // 0x1415aaa3c: shr r9, cl
    r9 = t91;

    // 0x1415aaa49: xor rcx, rsi
    rcx = t92;

    // 0x1415aaa53: xor r9, r8
    r9 = t93;

    // 0x1415aaa56: imul r9, rax
    r9 = t94;

    // 0x1415aaa5a: xor r9, rdi
    r9 = t95;

    // 0x1415aaa67: xor rsi, r9
    rsi = t96;

    // 0x1415aaa71: imul rdx, r10
    rdx = t97;

    // 0x1415aaa78: mov r11, qword ptr [rbp - 0x20]
    r11 = v2831;

    // 0x1415aaa8d: sub r8, rdx
    r8 = t98;

    // 0x1415aaa90: imul r8, rax
    r8 = v6299;

    // 0x1415aaa94: mov rax, rcx
    rax = v6215;

    // 0x1415aaa97: or rax, rsi
    rax = t99;

    // 0x1415aaa9a: sete al
    rax = t100;

    // 0x1415aaaa7: mov r9, rbx
    r9 = v6064;

    // 0x1415aaaaa: xor r9, rsi
    r9 = t101;

    // 0x1415aaaad: imul r9, rsi
    r9 = t102;

    // 0x1415aaab1: mov rcx, r9
    rcx = v6333;

    // 0x1415aaab4: shr rcx, 0x3c
    rcx = t103;

    // 0x1415aaab8: mov r10, r9
    r10 = v6333;

    // 0x1415aaabb: shr r10, 0x20
    r10 = t104;

    // 0x1415aaabf: shr r10, cl
    r10 = t105;

    // 0x1415aaac2: xor r10, r9
    r10 = t106;

    // 0x1415aaac5: imul r10, rsi
    r10 = t107;

    // 0x1415aaac9: and r11b, al
    r11 = t108;

    // 0x1415aaacc: mov rsi, r11
    rsi = v6373;

    // 0x1415aaacf: xor r10, rdi
    r10 = t109;

    // 0x1415aaade: xor rcx, r10
    rcx = t110;

    // 0x1415aaae8: sete al
    rax = t111;

    // 0x1415aaaeb: mov r10, rax
    r10 = v6416;

    // 0x1415aaaf8: mov r9, rbx
    r9 = v6064;

    // 0x1415aaafb: xor r9, rax
    r9 = t112;

    // 0x1415aaafe: imul r9, rax
    r9 = t113;

    // 0x1415aab02: mov rcx, r9
    rcx = v6431;

    // 0x1415aab05: shr rcx, 0x3c
    rcx = t114;

    // 0x1415aab09: mov r11, r9
    r11 = v6431;

    // 0x1415aab0c: shr r11, 0x20
    r11 = t115;

    // 0x1415aab10: shr r11, cl
    r11 = t116;

    // 0x1415aab13: xor r11, r9
    r11 = t117;

    // 0x1415aab16: imul r11, rax
    r11 = t118;

    // 0x1415aab1a: xor r11, rdi
    r11 = t119;

    // 0x1415aab24: add r8, rdx
    r8 = t120;

    // 0x1415aab27: mov rax, r11
    rax = v6471;

    // 0x1415aab2a: sub rax, r8
    rax = t121;

    // 0x1415aab37: add rdi, rax
    rdi = t122;

    // 0x1415aab3a: movzx eax, sil
    rax = t123;

    // 0x1415aab3e: and r10d, eax
    r10 = t124;

    // 0x1415aab41: mov r11, r10
    r11 = v6522;

    // 0x1415aab52: mov r14, qword ptr [rbp - 0x10]
    r14 = v5054;

    // 0x1415aab56: mov rsi, r14
    rsi = v6544;

    // 0x1415aab60: mov rcx, rsi
    rcx = v6555;

    // 0x1415aab67: mov rax, rsi
    rax = v6555;

    // 0x1415aab7e: mov r9, r14
    r9 = v6544;

    // 0x1415aab88: mov rcx, r9
    rcx = v6602;

    // 0x1415aab8f: mov r10, r9
    r10 = v6602;

    // 0x1415aab96: shr r10, cl
    r10 = v6617;

    // 0x1415aaba4: imul rdi, r11
    rdi = t125;

    // 0x1415aabbf: setne bl
    rbx = t126;

    // 0x1415aabcf: mov rsi, r14
    rsi = v6544;

    // 0x1415aabd9: mov rcx, rsi
    rcx = v6694;

    // 0x1415aabe0: mov r9, rsi
    r9 = v6694;

    // 0x1415aac1f: mov rsi, r14
    rsi = v6544;

    // 0x1415aac29: mov rcx, rsi
    rcx = v6788;

    // 0x1415aac30: mov r9, rsi
    r9 = v6788;

    // 0x1415aac37: shr r9, cl
    r9 = v6803;

    // 0x1415aac63: add rdi, r8
    rdi = t127;

    // 0x1415aac6b: mov rax, r15
    rax = v5602;

    // 0x1415aac7e: sub r10, rdi
    r10 = t128;

    // 0x1415aac81: imul r10, rcx
    r10 = v6909;

    // 0x1415aac85: mov rcx, qword ptr [rbp - 0x38]
    rcx = v3063;

    // 0x1415aac92: lea rax, [rdi + r10]
    rax = t129;

    // 0x1415aaca0: sub rbx, rax
    rbx = t130;

    // 0x1415aaca7: add rax, rbx
    rax = v6943;

    // 0x1415aacb4: sub r15, rax
    r15 = t131;

    // 0x1415aacc1: mov r11, qword ptr [rbp - 0x40]
    r11 = v3312;

    // 0x1415aacc5: mov rdx, r11
    rdx = v6979;

    // 0x1415aacc8: xor rdx, rax
    rdx = t132;

    // 0x1415aaccb: imul rdx, rax
    rdx = t133;

    // 0x1415aaccf: mov rcx, rdx
    rcx = v6990;

    // 0x1415aacd2: shr rcx, 0x3c
    rcx = t134;

    // 0x1415aacd6: mov r13, rdx
    r13 = v6990;

    // 0x1415aacd9: shr r13, 0x20
    r13 = t135;

    // 0x1415aacdd: shr r13, cl
    r13 = t136;

    // 0x1415aacea: mov r8, r11
    r8 = v6979;

    // 0x1415aaced: xor r8, rsi
    r8 = t137;

    // 0x1415aacf0: imul r8, rsi
    r8 = t138;

    // 0x1415aacf4: mov rcx, r8
    rcx = v7030;

    // 0x1415aacf7: shr rcx, 0x3c
    rcx = t139;

    // 0x1415aacfb: mov r9, r8
    r9 = v7030;

    // 0x1415aacfe: shr r9, 0x20
    r9 = t140;

    // 0x1415aad02: shr r9, cl
    r9 = t141;

    // 0x1415aad05: xor r13, rdx
    r13 = t142;

    // 0x1415aad08: imul r13, rax
    r13 = t143;

    // 0x1415aad0c: xor r9, r8
    r9 = t144;

    // 0x1415aad0f: imul r9, rsi
    r9 = t145;

    // 0x1415aad24: xor r9, r13
    r9 = t146;

    // 0x1415aad34: sete r12b
    r12 = t147;

    // 0x1415aad46: mov rdx, r11
    rdx = v6979;

    // 0x1415aad49: xor rdx, rax
    rdx = t148;

    // 0x1415aad4c: imul rdx, rax
    rdx = t149;

    // 0x1415aad50: mov rcx, rdx
    rcx = v7141;

    // 0x1415aad53: shr rcx, 0x3c
    rcx = t150;

    // 0x1415aad57: mov rsi, rdx
    rsi = v7141;

    // 0x1415aad5a: shr rsi, 0x20
    rsi = t151;

    // 0x1415aad5e: shr rsi, cl
    rsi = t152;

    // 0x1415aad61: xor rsi, rdx
    rsi = t153;

    // 0x1415aad64: imul rsi, rax
    rsi = t154;

    // 0x1415aad68: xor rsi, r13
    rsi = t155;

    // 0x1415aad78: sete r14b
    r14 = t156;

    // 0x1415aad8a: mov rsi, r11
    rsi = v6979;

    // 0x1415aad8d: xor rsi, rax
    rsi = t157;

    // 0x1415aad90: imul rsi, rax
    rsi = t158;

    // 0x1415aad94: mov rcx, rsi
    rcx = v7215;

    // 0x1415aad97: shr rcx, 0x3c
    rcx = t159;

    // 0x1415aad9b: mov r8, rsi
    r8 = v7215;

    // 0x1415aad9e: shr r8, 0x20
    r8 = t160;

    // 0x1415aada2: shr r8, cl
    r8 = t161;

    // 0x1415aada5: xor r8, rsi
    r8 = t162;

    // 0x1415aada8: imul r8, rax
    r8 = t163;

    // 0x1415aadac: xor r8, r13
    r8 = t164;

    // 0x1415aadbc: sete dl
    rdx = t165;

    // 0x1415aadcc: mov rsi, r11
    rsi = v6979;

    // 0x1415aadcf: xor rsi, rax
    rsi = t166;

    // 0x1415aadd2: imul rsi, rax
    rsi = t167;

    // 0x1415aadd6: mov rcx, rsi
    rcx = v7289;

    // 0x1415aadd9: shr rcx, 0x3c
    rcx = t168;

    // 0x1415aaddd: mov r9, rsi
    r9 = v7289;

    // 0x1415aade0: shr r9, 0x20
    r9 = t169;

    // 0x1415aade4: shr r9, cl
    r9 = t170;

    // 0x1415aade7: mov rcx, qword ptr [rbp - 0x70]
    rcx = v4903;

    // 0x1415aadeb: mov r8, qword ptr [rbp - 0x68]
    r8 = v4930;

    // 0x1415aadfa: xor r9, rsi
    r9 = t171;

    // 0x1415aadfd: imul r9, rax
    r9 = t172;

    // 0x1415aae01: xor r9, r13
    r9 = t173;

    // 0x1415aae08: mov rax, r9
    rax = v7346;

    // 0x1415aae0b: sub rax, rdi
    rax = t174;

    // 0x1415aae0e: sub rax, r10
    rax = t175;

    // 0x1415aae11: sub rax, rbx
    rax = v7374;

    // 0x1415aae14: sub rax, r15
    rax = v7382;

    // 0x1415aae21: add rcx, rax
    rcx = t176;

    // 0x1415aae24: add rdi, qword ptr [rbp - 0xd8]
    rdi = t177;

    // 0x1415aae2b: add rdi, r10
    rdi = t178;

    // 0x1415aae2e: add rdi, rbx
    rdi = v7416;

    // 0x1415aae31: add rdi, r15
    rdi = v7424;

    // 0x1415aae3e: add rsi, rdi
    rsi = t179;

    // 0x1415aae41: and r14b, r12b
    r14 = t180;

    // 0x1415aae44: and r14b, dl
    r14 = t181;

    // 0x1415aae47: movzx edi, r14b
    rdi = t182;

    // 0x1415aae52: mov r11, rdi
    r11 = v7468;

    // 0x1415aae55: add rsi, rcx
    rsi = v7442;

    // 0x1415aae66: mov rsi, qword ptr [rbp - 0x88]
    rsi = v3279;

    // 0x1415aae6d: imul rdi, rsi
    rdi = t183;

    // 0x1415aae7b: mov rcx, rsi
    rcx = v7502;

    // 0x1415aae7e: imul rcx, rax
    rcx = t184;

    // 0x1415aae85: imul rax, rsi
    rax = t185;

    // 0x1415aae89: mov rsi, qword ptr [rbp - 0x10]
    rsi = v5054;

    // 0x1415aae8d: add rsi, rcx
    rsi = t186;

    // 0x1415aae90: mov r9, qword ptr [rbp - 0x20]
    r9 = v6522;

    // 0x1415aae94: or r9, qword ptr [rbp - 0x18]
    r9 = t187;

    // 0x1415aae98: imul rsi, r9
    rsi = t188;

    // 0x1415aae9c: mov r12, r9
    r12 = v7539;

    // 0x1415aaea3: add rdi, rsi
    rdi = t189;

    // 0x1415aaea6: sub rcx, rsi
    rcx = t190;

    // 0x1415aaea9: lea rdx, [rcx + r8]
    rdx = v7571;

    // 0x1415aaead: mov r14, qword ptr [rbp - 0x48]
    r14 = v6889;

    // 0x1415aaeb1: imul rdx, r14
    rdx = v7579;

    // 0x1415aaeb5: add rsi, rdx
    rsi = t191;

    // 0x1415aaeb8: sub rax, rsi
    rax = t192;

    // 0x1415aaebb: mov r9, rax
    r9 = v7595;

    // 0x1415aaebe: mov rbx, qword ptr [rbp - 0x38]
    rbx = v6930;

    // 0x1415aaec6: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v3325;

    // 0x1415aaecd: add rcx, rsi
    rcx = t193;

    // 0x1415aaed0: sub rcx, r9
    rcx = v7613;

    // 0x1415aaed3: sub rcx, rdx
    rcx = t194;

    // 0x1415aaed6: add rdx, rdi
    rdx = t195;

    // 0x1415aaed9: sub rax, r9
    rax = v7595;

    // 0x1415aaedc: add rdx, r9
    rdx = v7637;

    // 0x1415aaedf: mov r15, qword ptr [rbp - 0x30]
    r15 = v7090;

    // 0x1415aaee7: sub rax, rcx
    rax = v7645;

    // 0x1415aaeea: add rdx, rcx
    rdx = v7653;

    // 0x1415aaef1: mov r13, r11
    r13 = v7479;

    // 0x1415aaef8: add rdx, rax
    rdx = v7675;

    // 0x1415aaf0c: mov r10, qword ptr [rbp - 0x58]
    r10 = v2796;

    // 0x1415aaf30: imul rax, r12
    rax = t196;

    // 0x1415aaf34: add rax, rcx
    rax = t197;

    // 0x1415aaf44: mov rdi, rcx
    rdi = v7771;

    // 0x1415aaf47: sub rdi, rax
    rdi = t198;

    // 0x1415aaf54: add r9, rdi
    r9 = t199;

    // 0x1415aaf57: imul r9, r14
    r9 = v7790;

    // 0x1415aaf5b: mov rdi, qword ptr [rbp - 0x60]
    rdi = v3292;

    // 0x1415aaf5f: sub rdi, rax
    rdi = t200;

    // 0x1415aaf62: sub rdi, r9
    rdi = t201;

    // 0x1415aaf65: mov r11, rdi
    r11 = v7812;

    // 0x1415aaf72: add rdi, r11
    rdi = t202;

    // 0x1415aaf75: add r9, rax
    r9 = t203;

    // 0x1415aaf82: add r8, r9
    r8 = t204;

    // 0x1415aaf85: or r13, r15
    r13 = v7661;

    // 0x1415aaf88: mov r15, r13
    r15 = v7850;

    // 0x1415aaf92: mov r12, rbx
    r12 = v7605;

    // 0x1415aaf95: or r15, rbx
    r15 = v7605;

    // 0x1415aafa0: add r8, rdi
    r8 = v7842;

    // 0x1415aafaa: mov rax, qword ptr [rbp - 0xf8]
    rax = v6398;

    // 0x1415aafb1: or rax, qword ptr [rbp - 0x100]
    rax = t205;

    // 0x1415aafc6: imul r11, rsi
    r11 = t206;

    // 0x1415aafca: or rax, qword ptr [rbp - 0x108]
    rax = t207;

    // 0x1415aafd1: setne al
    rax = t208;

    // 0x1415aafd4: or al, byte ptr [rbp - 7]
    rax = t208;

    // 0x1415aafd7: movzx edi, al
    rdi = t209;

    // 0x1415aafda: or rdi, r14
    rdi = t210;

    // 0x1415aafdd: imul rdi, rsi
    rdi = t211;

    // 0x1415aafeb: mov rax, rdi
    rax = v7957;

    // 0x1415aafee: imul rax, rbx
    rax = t212;

    // 0x1415aaff2: add rax, r11
    rax = t213;

    // 0x1415aaff5: imul rdi, r9
    rdi = t214;

    // 0x1415ab000: mov r11, rsi
    r11 = v7611;

    // 0x1415ab003: sub r11, r9
    r11 = v7983;

    // 0x1415ab00a: imul r9, r11
    r9 = t215;

    // 0x1415ab00e: imul rsi, rbx
    rsi = t216;

    // 0x1415ab012: add r9, rdi
    r9 = t217;

    // 0x1415ab015: add rsi, rdi
    rsi = t218;

    // 0x1415ab01c: mov r8, r12
    r8 = v7870;

    // 0x1415ab01f: add rax, r9
    rax = v7969;

    // 0x1415ab022: sub rsi, r9
    rsi = v8011;

    // 0x1415ab029: add rsi, rax
    rsi = v8025;

    // 0x1415ab033: mov rdi, qword ptr [rbp - 0x10]
    rdi = v7539;

    // 0x1415ab037: or r15, rdi
    r15 = v8064;

    // 0x1415ab03a: or r15, r14
    r15 = t219;

    // 0x1415ab03d: imul r15, qword ptr [rbp - 0x80]
    r15 = t220;

    // 0x1415ab042: add r15, qword ptr [rbp - 0x148]
    r15 = t221;

    // 0x1415ab056: mov rax, qword ptr [rbp - 0x178]
    rax = v3353;

    // 0x1415ab06a: mov rsi, qword ptr [rbp - 0x98]
    rsi = v3340;

    // 0x1415ab084: mov al, byte ptr [rbp - 2]
    rax = t222;

    // 0x1415ab087: and al, byte ptr [rbp - 1]
    rax = t223;

    // 0x1415ab08a: and al, byte ptr [rbp - 3]
    rax = t224;

    // 0x1415ab08d: mov edx, eax
    rdx = t225;

    // 0x1415ab092: mov rax, qword ptr [rbp - 0x28]
    rax = v3164;

    // 0x1415ab099: movzx edx, dl
    rdx = t226;

    // 0x1415ab09e: mov r10, rdx
    r10 = v8175;

    // 0x1415ab0b4: or r11, r8
    r11 = v8023;

    // 0x1415ab0b7: mov rax, r11
    rax = v8220;

    // 0x1415ab0ba: mov r14, qword ptr [rbp - 0x18]
    r14 = v6279;

    // 0x1415ab0be: or rax, r14
    rax = v8229;

    // 0x1415ab0c1: or rax, r10
    rax = v8231;

    // 0x1415ab0c4: mov rbx, qword ptr [rbp - 0x20]
    rbx = v6522;

    // 0x1415ab0c8: or rax, rbx
    rax = t227;

    // 0x1415ab0cb: or rax, rdx
    rax = t228;

    // 0x1415ab0d2: mul r12
    rax = t229;
    rdx = t230;

    // 0x1415ab0d5: add rdx, rsi
    rdx = v8266;

    // 0x1415ab0d8: add rax, r9
    rax = t231;

    // 0x1415ab0db: adc rdx, r13
    rdx = t232;

    // 0x1415ab0e8: add rsi, rax
    rsi = t233;

    // 0x1415ab0f9: adc rax, rdx
    rax = t234;

    // 0x1415ab103: mov rax, qword ptr [rbp - 0xb8]
    rax = v3366;

    // 0x1415ab10a: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v7322;

    // 0x1415ab111: sub rdx, rax
    rdx = t235;

    // 0x1415ab114: imul rdx, rdi
    rdx = t236;

    // 0x1415ab118: sub rcx, rax
    rcx = t237;

    // 0x1415ab11b: sub rcx, rdx
    rcx = t238;

    // 0x1415ab11e: mov rsi, rdx
    rsi = v8348;

    // 0x1415ab12b: add rdx, rcx
    rdx = t239;

    // 0x1415ab12e: mov r10, qword ptr [rbp - 0x48]
    r10 = v6889;

    // 0x1415ab132: imul rdx, r10
    rdx = v8372;

    // 0x1415ab136: add rdx, rsi
    rdx = t240;

    // 0x1415ab139: add rax, rdx
    rax = t241;

    // 0x1415ab13c: neg rdx
    rdx = t242;

    // 0x1415ab13f: mov r13, qword ptr [rbp - 0x60]
    r13 = v7872;

    // 0x1415ab147: add rdx, rax
    rdx = v8394;

    // 0x1415ab154: mov rax, qword ptr [rbp - 0xc0]
    rax = v3050;

    // 0x1415ab15b: mov r8, rax
    r8 = v8426;

    // 0x1415ab162: mov rdi, qword ptr [rbp - 0x150]
    rdi = v5010;

    // 0x1415ab16d: mov rsi, qword ptr [rbp - 0x160]
    rsi = v4791;

    // 0x1415ab174: add rsi, r8
    rsi = v8443;

    // 0x1415ab188: imul rsi, r14
    rsi = v8453;

    // 0x1415ab18c: add r9, rsi
    r9 = v8467;

    // 0x1415ab19c: mov r12, rcx
    r12 = v8490;

    // 0x1415ab19f: imul r12, rbx
    r12 = t243;

    // 0x1415ab1a3: sub r8, r12
    r8 = t244;

    // 0x1415ab1a6: add r8, qword ptr [rbp - 0x130]
    r8 = v8512;

    // 0x1415ab1ad: add r9, r12
    r9 = t245;

    // 0x1415ab1b0: sub rcx, r12
    rcx = t246;

    // 0x1415ab1b3: imul r8, r10
    r8 = v8520;

    // 0x1415ab1b7: add r9, r8
    r9 = t247;

    // 0x1415ab1ba: sub rcx, r8
    rcx = t248;

    // 0x1415ab1c1: add rcx, r9
    rcx = v8548;

    // 0x1415ab1c4: mov rsi, qword ptr [rbp - 0x58]
    rsi = v2796;

    // 0x1415ab1d2: mov rsi, qword ptr [rbp - 0x180]
    rsi = v3407;

    // 0x1415ab1d9: sub rsi, rax
    rsi = v8589;

    // 0x1415ab1e4: or r8, qword ptr [rbp - 0x40]
    r8 = v8601;

    // 0x1415ab1e8: imul r8, rsi
    r8 = v8591;

    // 0x1415ab1ec: add r8, rax
    r8 = v8615;

    // 0x1415ab1fd: mov r12, qword ptr [rbp - 0x158]
    r12 = v5071;

    // 0x1415ab208: mov rsi, qword ptr [rbp - 0x188]
    rsi = v3420;

    // 0x1415ab20f: sub r12, rsi
    r12 = v8631;

    // 0x1415ab212: imul r12, r14
    r12 = v8639;

    // 0x1415ab216: sub r9, rsi
    r9 = v8633;

    // 0x1415ab21c: imul r9, rbx
    r9 = t249;

    // 0x1415ab220: add r9, r12
    r9 = t250;

    // 0x1415ab223: lea r12, [r9 + rsi]
    r12 = v8671;

    // 0x1415ab22b: sub rsi, r9
    rsi = t251;

    // 0x1415ab22e: neg r9
    r9 = t251;

    // 0x1415ab231: mov rax, r9
    rax = v8693;

    // 0x1415ab234: imul rax, r10
    rax = v8701;

    // 0x1415ab238: add r12, rax
    r12 = t252;

    // 0x1415ab23b: sub rsi, rax
    rsi = t253;

    // 0x1415ab23e: sub r9, rax
    r9 = t254;

    // 0x1415ab246: add r12, rsi
    r12 = v8707;

    // 0x1415ab249: sub r9, rsi
    r9 = v8723;

    // 0x1415ab254: add r9, r12
    r9 = v8735;

    // 0x1415ab261: mov rdi, qword ptr [rbp - 0x190]
    rdi = v3446;

    // 0x1415ab268: sub rdi, r12
    rdi = v8767;

    // 0x1415ab270: mov rsi, qword ptr [rbp - 0x198]
    rsi = v3433;

    // 0x1415ab277: sbb rsi, r13
    rsi = v8779;

    // 0x1415ab284: mov rbx, qword ptr [rbp - 0x90]
    rbx = v4676;

    // 0x1415ab28b: mov r14, qword ptr [rbp - 0x140]
    r14 = v5664;

    // 0x1415ab298: mov rbx, qword ptr [rbp - 0x110]
    rbx = v6846;

    // 0x1415ab2a6: mov rbx, qword ptr [rbp - 0x168]
    rbx = v2673;

    // 0x1415ab2ad: mov r14, qword ptr [rbp - 0x68]
    r14 = v7481;

    // 0x1415ab2b4: mov r10, qword ptr [rbp - 0x88]
    r10 = v7700;

    // 0x1415ab2bf: mov r10, qword ptr [rbp - 0xf0]
    r10 = v7894;

    // 0x1415ab2ca: mov r10, qword ptr [rbp - 0xa0]
    r10 = v8045;

    // 0x1415ab2df: mov r10, qword ptr [rbp - 0x98]
    r10 = v8317;

    // 0x1415ab2ed: mov r10, qword ptr [rbp - 0x50]
    r10 = v8296;

    // 0x1415ab310: mov rcx, qword ptr [rbp - 0x118]
    rcx = v6758;

    // 0x1415ab319: mov rax, qword ptr [rbp - 0xc8]
    rax = v2936;

    // 0x1415ab320: or rax, r11
    rax = v8220;

    // 0x1415ab323: or rax, qword ptr [rbp - 0x28]
    rax = v8175;

    // 0x1415ab327: or rax, rcx
    rax = v8950;

    // 0x1415ab331: add rdx, rsi
    rdx = v8980;

    // 0x1415ab334: add rax, r12
    rax = v8765;

    // 0x1415ab36a: mov rdx, qword ptr [rbp - 0x1a0]
    rdx = v2848;

    // 0x1415ab371: add rdx, rax
    rdx = t255;

    // 0x1415ab374: imul rdx, qword ptr [rbp - 0x10]
    rdx = t256;

    // 0x1415ab379: mov rdi, rdx
    rdi = v9075;

    // 0x1415ab38d: add rcx, rdi
    rcx = t257;

    // 0x1415ab390: mov rsi, qword ptr [rbp - 0x170]
    rsi = v4004;

    // 0x1415ab397: sub rsi, rcx
    rsi = t258;

    // 0x1415ab39a: add rdx, rsi
    rdx = t259;

    // 0x1415ab39d: add rax, qword ptr [rbp - 0x1a8]
    rax = t260;

    // 0x1415ab3a4: sub rax, rdi
    rax = t261;

    // 0x1415ab3a7: mov r10, qword ptr [rbp - 0x48]
    r10 = v6889;

    // 0x1415ab3ab: imul rdx, r10
    rdx = v9109;

    // 0x1415ab3af: sub rax, rdx
    rax = t262;

    // 0x1415ab3b7: add rdx, rcx
    rdx = t263;

    // 0x1415ab3c4: add rcx, rdx
    rcx = t264;

    // 0x1415ab3c7: add rcx, rax
    rcx = v9161;

    // 0x1415ab3db: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v3266;

    // 0x1415ab3e5: add rax, qword ptr [rbp - 0x128]
    rax = t265;

    // 0x1415ab3ec: mov r8, qword ptr [rbp - 0x20]
    r8 = v6522;

    // 0x1415ab3f0: imul rax, r8
    rax = t266;

    // 0x1415ab401: sub rdx, rax
    rdx = t267;

    // 0x1415ab40e: add rsi, rdx
    rsi = t268;

    // 0x1415ab411: add rdx, qword ptr [rbp - 0x70]
    rdx = t269;

    // 0x1415ab415: mov r9, qword ptr [rbp - 0x38]
    r9 = v6930;

    // 0x1415ab41d: sub rdx, rsi
    rdx = v9242;

    // 0x1415ab42a: add rdi, rdx
    rdi = t270;

    // 0x1415ab42d: add rsi, rax
    rsi = v9210;

    // 0x1415ab43a: add rax, rsi
    rax = t271;

    // 0x1415ab43d: mov r11, qword ptr [rbp - 0x40]
    r11 = v7479;

    // 0x1415ab445: add rax, rdi
    rax = v9284;

    // 0x1415ab44f: add rcx, qword ptr [rbp - 0x78]
    rcx = t272;

    // 0x1415ab464: mov rcx, qword ptr [rbp - 0x138]
    rcx = v6042;

    // 0x1415ab46b: imul rax, rcx
    rax = t273;

    // 0x1415ab479: imul rsi, rcx
    rsi = t274;

    // 0x1415ab487: add rcx, rsi
    rcx = t275;

    // 0x1415ab48a: imul rcx, qword ptr [rbp - 0x18]
    rcx = v9352;

    // 0x1415ab48f: sub rsi, rcx
    rsi = t276;

    // 0x1415ab49c: lea rdi, [rsi + rdx]
    rdi = t277;

    // 0x1415ab4a0: imul rdi, r8
    rdi = t278;

    // 0x1415ab4a4: sub rsi, rdi
    rsi = t279;

    // 0x1415ab4b1: add r8, rsi
    r8 = t280;

    // 0x1415ab4b4: imul r8, r10
    r8 = v9390;

    // 0x1415ab4b8: sub rsi, r8
    rsi = t281;

    // 0x1415ab4bb: add rdx, rsi
    rdx = t282;

    // 0x1415ab4c2: sub rsi, rdx
    rsi = v9402;

    // 0x1415ab4cf: add r9, rsi
    r9 = t283;

    // 0x1415ab4d7: sub rsi, r9
    rsi = v9422;

    // 0x1415ab4e4: add r10, rsi
    r10 = t284;

    // 0x1415ab4eb: add rax, qword ptr [rbp - 0xd0]
    rax = t285;

    // 0x1415ab4f2: add rax, rcx
    rax = t286;

    // 0x1415ab4f5: add rax, rdi
    rax = t287;

    // 0x1415ab4f8: add rax, r8
    rax = t288;

    // 0x1415ab4fb: add rax, rdx
    rax = v9490;

    // 0x1415ab4fe: add rax, r9
    rax = v9498;

    // 0x1415ab501: add rax, r10
    rax = v9506;

    // 0x1415ab504: add rax, r14
    rax = t289;

    // 0x1415ab511: add rcx, rax
    rcx = t290;

    // 0x1415ab514: mov r12, rbx
    r12 = v8822;

    // 0x1415ab51e: pop rbp
    rbp = v2057;

    // 0x140439656: mov rsp, r12
    rsp = v9540;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v8837;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v8850;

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
    rsi = v8863;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = t291;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v8416;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v8568;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v8619;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = v8755;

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
    rdx = v9169;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140439666: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t292;
    *(uint8_t*)0x7fff001fee4e = t293;
    *(uint8_t*)0x7fff001fee4d = t294;
    *(uint8_t*)0x7fff001fee4c = t295;
    *(uint8_t*)0x7fff001fee4b = t296;
    *(uint8_t*)0x7fff001fee4a = t297;
    *(uint8_t*)0x7fff001fee49 = t298;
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
    *(uint8_t*)0x7fff001fee77 = t299;
    *(uint8_t*)0x7fff001fee76 = t300;
    *(uint8_t*)0x7fff001fee75 = t301;
    *(uint8_t*)0x7fff001fee74 = t302;
    *(uint8_t*)0x7fff001fee73 = t303;
    *(uint8_t*)0x7fff001fee72 = t304;
    *(uint8_t*)0x7fff001fee71 = t305;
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
    *(uint8_t*)0x7fff001fee97 = t306;
    *(uint8_t*)0x7fff001fee96 = t307;
    *(uint8_t*)0x7fff001fee95 = t308;
    *(uint8_t*)0x7fff001fee94 = t309;
    *(uint8_t*)0x7fff001fee93 = t310;
    *(uint8_t*)0x7fff001fee92 = t311;
    *(uint8_t*)0x7fff001fee91 = t312;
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
    *(uint8_t*)0x7fff001feecf = t313;
    *(uint8_t*)0x7fff001feece = t314;
    *(uint8_t*)0x7fff001feecd = t315;
    *(uint8_t*)0x7fff001feecc = t316;
    *(uint8_t*)0x7fff001feecb = t317;
    *(uint8_t*)0x7fff001feeca = t318;
    *(uint8_t*)0x7fff001feec9 = t319;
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
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t320;
    *(uint8_t*)0x7fff001fee26 = t321;
    *(uint8_t*)0x7fff001fee25 = t322;
    *(uint8_t*)0x7fff001fee24 = t323;
    *(uint8_t*)0x7fff001fee23 = t324;
    *(uint8_t*)0x7fff001fee22 = t325;
    *(uint8_t*)0x7fff001fee21 = t326;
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
    *(uint128_t*)0x7fff001fef18 = 0x0;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t327;
    *(uint8_t*)0x7fff001fef2e = t328;
    *(uint8_t*)0x7fff001fef2d = t329;
    *(uint8_t*)0x7fff001fef2c = t330;
    *(uint8_t*)0x7fff001fef2b = t331;
    *(uint8_t*)0x7fff001fef2a = t332;
    *(uint8_t*)0x7fff001fef29 = t333;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t334;
    *(uint8_t*)0x7fff001fef3e = t335;
    *(uint8_t*)0x7fff001fef3d = t336;
    *(uint8_t*)0x7fff001fef3c = t337;
    *(uint8_t*)0x7fff001fef3b = t338;
    *(uint8_t*)0x7fff001fef3a = t339;
    *(uint8_t*)0x7fff001fef39 = t340;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t341;
    *(uint8_t*)0x7fff001fef46 = t342;
    *(uint8_t*)0x7fff001fef45 = t343;
    *(uint8_t*)0x7fff001fef44 = t344;
    *(uint8_t*)0x7fff001fef43 = t345;
    *(uint8_t*)0x7fff001fef42 = t346;
    *(uint8_t*)0x7fff001fef41 = t347;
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
    *(uint8_t*)0x7fff001fef67 = t348;
    *(uint8_t*)0x7fff001fef66 = t349;
    *(uint8_t*)0x7fff001fef65 = t350;
    *(uint8_t*)0x7fff001fef64 = t351;
    *(uint8_t*)0x7fff001fef63 = t352;
    *(uint8_t*)0x7fff001fef62 = t353;
    *(uint8_t*)0x7fff001fef61 = t354;
    *(uint64_t*)0x7fff001fef60 = v2057;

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
    *(uint8_t*)0x7fff001fef97 = t355;
    *(uint8_t*)0x7fff001fef96 = t356;
    *(uint8_t*)0x7fff001fef95 = t357;
    *(uint8_t*)0x7fff001fef94 = t358;
    *(uint8_t*)0x7fff001fef93 = t359;
    *(uint8_t*)0x7fff001fef92 = t360;
    *(uint8_t*)0x7fff001fef91 = t361;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t362;
    *(uint8_t*)0x7fff001fef9e = t363;
    *(uint8_t*)0x7fff001fef9d = t364;
    *(uint8_t*)0x7fff001fef9c = t365;
    *(uint8_t*)0x7fff001fef9b = t366;
    *(uint8_t*)0x7fff001fef9a = t367;
    *(uint8_t*)0x7fff001fef99 = t368;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t369;
    *(uint8_t*)0x7fff001fefb6 = t370;
    *(uint8_t*)0x7fff001fefb5 = t371;
    *(uint8_t*)0x7fff001fefb4 = t372;
    *(uint8_t*)0x7fff001fefb3 = t373;
    *(uint8_t*)0x7fff001fefb2 = t374;
    *(uint8_t*)0x7fff001fefb1 = t375;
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

    // 0x1404645ee: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1424f9b3f: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1424f9b50: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1415a9ed3: push rbp
    *(uint8_t*)0x7fff001fee37 = t348;
    *(uint8_t*)0x7fff001fee36 = t349;
    *(uint8_t*)0x7fff001fee35 = t350;
    *(uint8_t*)0x7fff001fee34 = t351;
    *(uint8_t*)0x7fff001fee33 = t352;
    *(uint8_t*)0x7fff001fee32 = t353;
    *(uint8_t*)0x7fff001fee31 = t354;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1415a9f00: cmp r11, rax
    *(bytes<0>*)<sym> = 0x9bfbd7c36e955f65;

    // 0x1415a9f07: mov byte ptr [rbp - 7], r13b
    *(uint8_t*)0x7fff001fee29 = 0x0;

    // 0x1415a9f17: cmp r11, rax
    *(bytes<0>*)<sym> = 0x9bfbd7c36e955f66;

    // 0x1415a9f20: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v2831;

    // 0x1415a9f32: mov qword ptr [rbp - 0x1a8], r10
    *(uint8_t*)0x7fff001fec8f = t376;
    *(uint8_t*)0x7fff001fec8e = t377;
    *(uint8_t*)0x7fff001fec8d = t378;
    *(uint8_t*)0x7fff001fec8c = t379;
    *(uint8_t*)0x7fff001fec8b = t380;
    *(uint8_t*)0x7fff001fec8a = t381;
    *(uint8_t*)0x7fff001fec89 = t382;
    *(uint64_t*)0x7fff001fec88 = v2794;

    // 0x1415a9f53: mov qword ptr [rbp - 0x1a0], rsi
    *(uint8_t*)0x7fff001fec97 = t383;
    *(uint8_t*)0x7fff001fec96 = t384;
    *(uint8_t*)0x7fff001fec95 = t385;
    *(uint8_t*)0x7fff001fec94 = t386;
    *(uint8_t*)0x7fff001fec93 = t387;
    *(uint8_t*)0x7fff001fec92 = t388;
    *(uint8_t*)0x7fff001fec91 = t389;
    *(uint64_t*)0x7fff001fec90 = v2848;

    // 0x1415a9f7d: cmp r11, rax
    *(bytes<0>*)<sym> = 0x4cd2fd6166caad2d;

    // 0x1415a9f83: mov qword ptr [rbp - 0xc8], rdx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v2936;

    // 0x1415a9f96: cmp r11, rax
    *(bytes<0>*)<sym> = 0x4cd2fd6166caad2e;

    // 0x1415a9fb6: mov qword ptr [rbp - 0x90], rdx
    *(uint64_t*)0x7fff001feda0 = v2981;

    // 0x1415a9fc0: mov qword ptr [rbp - 0x1b0], rsi
    *(uint8_t*)0x7fff001fec87 = 0x1e;
    *(uint8_t*)0x7fff001fec86 = 0x3;
    *(uint8_t*)0x7fff001fec85 = 0xf1;
    *(uint8_t*)0x7fff001fec84 = 0x1f;
    *(uint8_t*)0x7fff001fec83 = 0x74;
    *(uint8_t*)0x7fff001fec82 = 0x56;
    *(uint8_t*)0x7fff001fec81 = 0x6e;
    *(uint64_t*)0x7fff001fec80 = v2972;

    // 0x1415a9fda: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v3031;

    // 0x1415a9fe6: mov qword ptr [rbp - 0xc0], r9
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v3050;

    // 0x1415a9ff1: mov qword ptr [rbp - 0x38], r9
    *(uint64_t*)0x7fff001fedf8 = v3063;

    // 0x1415aa023: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xed237c8165fa05fd;

    // 0x1415aa037: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xed237c8165fa05fe;

    // 0x1415aa04f: mov qword ptr [rbp - 0x48], r8
    *(uint8_t*)0x7fff001fedef = t390;
    *(uint8_t*)0x7fff001fedee = t391;
    *(uint8_t*)0x7fff001feded = t392;
    *(uint8_t*)0x7fff001fedec = t393;
    *(uint8_t*)0x7fff001fedeb = t394;
    *(uint8_t*)0x7fff001fedea = t395;
    *(uint8_t*)0x7fff001fede9 = t396;
    *(uint64_t*)0x7fff001fede8 = v3175;

    // 0x1415aa053: sub r8d, ecx
    *(bytes<0>*)<sym> = t397;

    // 0x1415aa056: add r8d, 0x43043025
    *(bytes<0>*)<sym> = t398;

    // 0x1415aa061: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v2968;

    // 0x1415aa065: lea ebx, [rcx + r8]
    *(bytes<0>*)<sym> = t399;

    // 0x1415aa069: add ebx, 0xbcfbcfdb
    *(bytes<0>*)<sym> = t400;

    // 0x1415aa081: mov qword ptr [rbp - 0x28], r15
    *(uint64_t*)0x7fff001fee08 = v3164;

    // 0x1415aa089: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = 0x26;
    *(uint8_t*)0x7fff001fed5e = 0xed;
    *(uint8_t*)0x7fff001fed5d = 0xf8;
    *(uint8_t*)0x7fff001fed5c = 0x20;
    *(uint8_t*)0x7fff001fed5b = 0x50;
    *(uint8_t*)0x7fff001fed5a = 0x90;
    *(uint8_t*)0x7fff001fed59 = 0x5e;
    *(uint64_t*)0x7fff001fed58 = v3266;

    // 0x1415aa095: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = t401;
    *(uint8_t*)0x7fff001fedae = t402;
    *(uint8_t*)0x7fff001fedad = t403;
    *(uint8_t*)0x7fff001fedac = t404;
    *(uint8_t*)0x7fff001fedab = t405;
    *(uint8_t*)0x7fff001fedaa = t406;
    *(uint8_t*)0x7fff001feda9 = t407;
    *(uint64_t*)0x7fff001feda8 = v3279;

    // 0x1415aa0a1: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = t408;
    *(uint8_t*)0x7fff001fedd6 = t409;
    *(uint8_t*)0x7fff001fedd5 = t410;
    *(uint8_t*)0x7fff001fedd4 = t411;
    *(uint8_t*)0x7fff001fedd3 = t412;
    *(uint8_t*)0x7fff001fedd2 = t413;
    *(uint8_t*)0x7fff001fedd1 = t414;
    *(uint64_t*)0x7fff001fedd0 = v3292;

    // 0x1415aa0ab: mov word ptr [rbp - 0x80], ax
    *(uint16_t*)0x7fff001fedb0 = 0x400;

    // 0x1415aa0b4: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t415;
    *(uint8_t*)0x7fff001fedf6 = t416;
    *(uint8_t*)0x7fff001fedf5 = t417;
    *(uint8_t*)0x7fff001fedf4 = t418;
    *(uint8_t*)0x7fff001fedf3 = t419;
    *(uint8_t*)0x7fff001fedf2 = t420;
    *(uint8_t*)0x7fff001fedf1 = t421;
    *(uint64_t*)0x7fff001fedf0 = v3312;

    // 0x1415aa0c0: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = t422;
    *(uint8_t*)0x7fff001fed96 = t423;
    *(uint8_t*)0x7fff001fed95 = t424;
    *(uint8_t*)0x7fff001fed94 = t425;
    *(uint8_t*)0x7fff001fed93 = t426;
    *(uint8_t*)0x7fff001fed92 = t427;
    *(uint8_t*)0x7fff001fed91 = t428;
    *(uint64_t*)0x7fff001fed90 = v3325;

    // 0x1415aa0d7: mov qword ptr [rbp - 0x98], rcx
    *(uint64_t*)0x7fff001fed98 = v3340;

    // 0x1415aa0e6: mov qword ptr [rbp - 0x178], rcx
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint64_t*)0x7fff001fecb8 = v3353;

    // 0x1415aa0f5: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = t429;
    *(uint8_t*)0x7fff001fed7e = t430;
    *(uint8_t*)0x7fff001fed7d = t431;
    *(uint8_t*)0x7fff001fed7c = t432;
    *(uint8_t*)0x7fff001fed7b = t433;
    *(uint8_t*)0x7fff001fed7a = t434;
    *(uint8_t*)0x7fff001fed79 = t435;
    *(uint64_t*)0x7fff001fed78 = v3366;

    // 0x1415aa104: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t436;
    *(uint8_t*)0x7fff001fee06 = t437;
    *(uint8_t*)0x7fff001fee05 = t438;
    *(uint8_t*)0x7fff001fee04 = t439;
    *(uint8_t*)0x7fff001fee03 = t440;
    *(uint8_t*)0x7fff001fee02 = t441;
    *(uint8_t*)0x7fff001fee01 = t442;
    *(uint64_t*)0x7fff001fee00 = v3379;

    // 0x1415aa108: movzx ecx, word ptr [r12 + 0x100]
    *(bytes<0>*)<sym> = t443;
    *(bytes<0>*)<sym> = t444;

    // 0x1415aa111: mov qword ptr [rbp - 0x168], r12
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x7f;
    *(uint8_t*)0x7fff001feccc = 0xff;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x1f;
    *(uint8_t*)0x7fff001fecc9 = 0xee;
    *(uint64_t*)0x7fff001fecc8 = v2673;

    // 0x1415aa120: mov qword ptr [rbp - 0x180], r8
    *(uint8_t*)0x7fff001fecb7 = t445;
    *(uint8_t*)0x7fff001fecb6 = t446;
    *(uint8_t*)0x7fff001fecb5 = t447;
    *(uint8_t*)0x7fff001fecb4 = t448;
    *(uint8_t*)0x7fff001fecb3 = t449;
    *(uint8_t*)0x7fff001fecb2 = t450;
    *(uint8_t*)0x7fff001fecb1 = t451;
    *(uint64_t*)0x7fff001fecb0 = v3407;

    // 0x1415aa12f: mov qword ptr [rbp - 0x188], r8
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x0;
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0x0;
    *(uint64_t*)0x7fff001feca8 = v3420;

    // 0x1415aa13e: mov qword ptr [rbp - 0x198], r8
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x0;
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x0;
    *(uint64_t*)0x7fff001fec98 = v3433;

    // 0x1415aa14d: mov qword ptr [rbp - 0x190], r8
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint64_t*)0x7fff001feca0 = v3446;

    // 0x1415aa154: mov dword ptr [rsi + r9], ebx
    *(uint8_t*)0x7fff001ff06b = t452;
    *(uint8_t*)0x7fff001ff06a = t453;
    *(uint8_t*)0x7fff001ff069 = t454;
    *(uint8_t*)0x7fff001ff068 = t455;
    *(uint32_t*)0x7fff001ff068 = v3224;

    // 0x1415aa1b1: mov byte ptr [r10 + rsi], bl
    *(uint8_t*)0x7fff001fed80 = 0x2b;

    // 0x1415aa1fa: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v3630;

    // 0x1415aa25f: mov word ptr [r10 + r9], cx
    *(uint8_t*)0x7fff001ff06d = t347;
    *(uint8_t*)0x7fff001ff06c = t456;
    *(uint16_t*)0x7fff001ff06c = v3392;

    // 0x1415aa2ad: mov word ptr [r9 + rcx], ax
    *(uint8_t*)0x7fff001ff06f = 0x4;
    *(uint8_t*)0x7fff001ff06e = 0x0;
    *(uint16_t*)0x7fff001ff06e = 0x400;

    // 0x1415aa2f8: mov qword ptr [r9 + rcx], rax
    *(uint8_t*)0x7fff001ff077 = t457;
    *(uint8_t*)0x7fff001ff076 = t458;
    *(uint8_t*)0x7fff001ff075 = t459;
    *(uint8_t*)0x7fff001ff074 = t460;
    *(uint8_t*)0x7fff001ff073 = t461;
    *(uint8_t*)0x7fff001ff072 = t462;
    *(uint8_t*)0x7fff001ff071 = t463;
    *(uint64_t*)0x7fff001ff070 = v3901;

    // 0x1415aa35e: mov qword ptr [r8 + rcx], r9
    *(uint8_t*)0x7fff001ff07f = 0x0;
    *(uint8_t*)0x7fff001ff07e = 0x0;
    *(uint8_t*)0x7fff001ff07d = 0x7f;
    *(uint8_t*)0x7fff001ff07c = 0xff;
    *(uint8_t*)0x7fff001ff07b = 0x0;
    *(uint8_t*)0x7fff001ff07a = 0x1f;
    *(uint8_t*)0x7fff001ff079 = 0xf0;
    *(uint64_t*)0x7fff001ff078 = v4006;

    // 0x1415aa3d6: movdqu xmmword ptr [r8 + rcx], xmm0
    *(uint8_t*)0x7fff001ff0b7 = 0x0;
    *(uint8_t*)0x7fff001ff0b6 = 0x0;
    *(uint8_t*)0x7fff001ff0b5 = 0x0;
    *(uint8_t*)0x7fff001ff0b4 = 0x0;
    *(uint8_t*)0x7fff001ff0b3 = 0x0;
    *(uint8_t*)0x7fff001ff0b2 = 0x0;
    *(uint8_t*)0x7fff001ff0b1 = 0x0;
    *(uint8_t*)0x7fff001ff0b0 = 0x0;
    *(uint8_t*)0x7fff001ff0af = 0x0;
    *(uint8_t*)0x7fff001ff0ae = 0x0;
    *(uint8_t*)0x7fff001ff0ad = 0x0;
    *(uint8_t*)0x7fff001ff0ac = 0x0;
    *(uint8_t*)0x7fff001ff0ab = 0x0;
    *(uint8_t*)0x7fff001ff0aa = 0x0;
    *(uint8_t*)0x7fff001ff0a9 = 0x0;
    *(uint128_t*)0x7fff001ff0a8 = 0x0;

    // 0x1415aa3df: mov qword ptr [rbp - 0xd0], rdx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x1;
    *(uint8_t*)0x7fff001fed63 = 0x40;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x3d;
    *(uint64_t*)0x7fff001fed60 = v3580;

    // 0x1415aa506: mov qword ptr [rbp - 0x58], r11
    *(uint8_t*)0x7fff001feddf = 0xdf;
    *(uint8_t*)0x7fff001fedde = 0x63;
    *(uint8_t*)0x7fff001feddd = 0xc6;
    *(uint8_t*)0x7fff001feddc = 0xff;
    *(uint8_t*)0x7fff001feddb = 0x76;
    *(uint8_t*)0x7fff001fedda = 0x64;
    *(uint8_t*)0x7fff001fedd9 = 0xa2;
    *(uint64_t*)0x7fff001fedd8 = v2796;

    // 0x1415aa514: mov qword ptr [rbp - 0x170], r14
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x7f;
    *(uint8_t*)0x7fff001fecc4 = 0xff;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x1f;
    *(uint8_t*)0x7fff001fecc1 = 0xf0;
    *(uint64_t*)0x7fff001fecc0 = v4004;

    // 0x1415aa51f: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = 0xe3;
    *(uint8_t*)0x7fff001fedb6 = 0x53;
    *(uint8_t*)0x7fff001fedb5 = 0x6;
    *(uint8_t*)0x7fff001fedb4 = 0xc0;
    *(uint8_t*)0x7fff001fedb3 = 0x1d;
    *(uint8_t*)0x7fff001fedb2 = 0xc9;
    *(uint8_t*)0x7fff001fedb1 = 0x60;
    *(uint64_t*)0x7fff001fedb0 = v4509;

    // 0x1415aa57c: mov qword ptr [rbp - 0x148], rdx
    *(uint8_t*)0x7fff001fecef = 0x1c;
    *(uint8_t*)0x7fff001fecee = 0xad;
    *(uint8_t*)0x7fff001feced = 0x79;
    *(uint8_t*)0x7fff001fecec = 0x3e;
    *(uint8_t*)0x7fff001feceb = 0xe2;
    *(uint8_t*)0x7fff001fecea = 0x56;
    *(uint8_t*)0x7fff001fece9 = 0x90;
    *(uint64_t*)0x7fff001fece8 = v4631;

    // 0x1415aa597: mov qword ptr [rbp - 0x90], r9
    *(uint8_t*)0x7fff001feda7 = 0xa0;
    *(uint8_t*)0x7fff001feda6 = 0x10;
    *(uint8_t*)0x7fff001feda5 = 0x2f;
    *(uint8_t*)0x7fff001feda4 = 0x2;
    *(uint8_t*)0x7fff001feda3 = 0xec;
    *(uint8_t*)0x7fff001feda2 = 0xfe;
    *(uint8_t*)0x7fff001feda1 = 0xf1;
    *(uint64_t*)0x7fff001feda0 = v4676;

    // 0x1415aa657: mov qword ptr [rbp - 0x70], r11
    *(uint64_t*)0x7fff001fedc0 = v4903;

    // 0x1415aa662: mov qword ptr [rbp - 0x68], r15
    *(uint64_t*)0x7fff001fedc8 = v4930;

    // 0x1415aa674: mov qword ptr [rbp - 0x18], r10
    *(uint64_t*)0x7fff001fee18 = v4947;

    // 0x1415aa678: mov qword ptr [rbp - 0x160], r12
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0xa;
    *(uint8_t*)0x7fff001fecd4 = 0x1c;
    *(uint8_t*)0x7fff001fecd3 = 0x84;
    *(uint8_t*)0x7fff001fecd2 = 0xfb;
    *(uint8_t*)0x7fff001fecd1 = 0xc7;
    *(uint64_t*)0x7fff001fecd0 = v4791;

    // 0x1415aa689: cmp rdx, r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1415aa690: cmp r12, r8
    *(bytes<0>*)<sym> = 0xa1c80800000;

    // 0x1415aa696: mov qword ptr [rbp - 0x150], r11
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x9;
    *(uint8_t*)0x7fff001fece2 = 0x94;
    *(uint8_t*)0x7fff001fece1 = 0xf7;
    *(uint64_t*)0x7fff001fece0 = v5010;

    // 0x1415aa6a3: cmp rax, rcx
    *(bytes<0>*)<sym> = 0x7130a5ca;

    // 0x1415aa6be: mov qword ptr [rbp - 0x158], r10
    *(uint8_t*)0x7fff001fecdf = 0x38;
    *(uint8_t*)0x7fff001fecde = 0x50;
    *(uint8_t*)0x7fff001fecdd = 0x2d;
    *(uint8_t*)0x7fff001fecdc = 0xac;
    *(uint8_t*)0x7fff001fecdb = 0xf6;
    *(uint8_t*)0x7fff001fecda = 0x2c;
    *(uint8_t*)0x7fff001fecd9 = 0x6d;
    *(uint64_t*)0x7fff001fecd8 = v5071;

    // 0x1415aa6ca: mov qword ptr [rbp - 0x10], r11
    *(uint64_t*)0x7fff001fee20 = v5054;

    // 0x1415aa6e2: mov qword ptr [rbp - 0x78], rsi
    *(uint64_t*)0x7fff001fedb8 = v5127;

    // 0x1415aa73f: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v5237;

    // 0x1415aa77f: cmp rcx, r15
    *(bytes<0>*)<sym> = 0x2f87bd41;

    // 0x1415aa7bf: cmp qword ptr [rbp - 0x78], r10
    *(bytes<0>*)<sym> = 0xfff33a51c0000000;

    // 0x1415aa7cc: cmp r10, rdx
    *(bytes<0>*)<sym> = 0xffaf475180000000;

    // 0x1415aa7e2: cmp rbx, r14
    *(bytes<0>*)<sym> = 0xfffffffe72897416;

    // 0x1415aa7fb: cmp r14, r15
    *(bytes<0>*)<sym> = 0xc6bb45f5;

    // 0x1415aa812: mov qword ptr [rbp - 0x130], r11
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v5549;

    // 0x1415aa86b: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v5664;

    // 0x1415aa952: mov qword ptr [rbp - 0x78], r9
    *(uint8_t*)0x7fff001fedbf = t464;
    *(uint8_t*)0x7fff001fedbe = t465;
    *(uint8_t*)0x7fff001fedbd = t466;
    *(uint8_t*)0x7fff001fedbc = t467;
    *(uint8_t*)0x7fff001fedbb = t468;
    *(uint8_t*)0x7fff001fedba = t469;
    *(uint8_t*)0x7fff001fedb9 = t470;
    *(uint64_t*)0x7fff001fedb8 = v5925;

    // 0x1415aa9a4: cmp r9, rcx
    *(bytes<0>*)<sym> = t471;

    // 0x1415aa9af: and ecx, eax
    *(bytes<0>*)<sym> = t472;

    // 0x1415aa9b4: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = t473;
    *(uint8_t*)0x7fff001fecfe = t474;
    *(uint8_t*)0x7fff001fecfd = t475;
    *(uint8_t*)0x7fff001fecfc = t476;
    *(uint8_t*)0x7fff001fecfb = t477;
    *(uint8_t*)0x7fff001fecfa = t478;
    *(uint8_t*)0x7fff001fecf9 = t479;
    *(uint64_t*)0x7fff001fecf8 = v6042;

    // 0x1415aaa4c: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = t480;
    *(uint8_t*)0x7fff001fed36 = t481;
    *(uint8_t*)0x7fff001fed35 = t482;
    *(uint8_t*)0x7fff001fed34 = t483;
    *(uint8_t*)0x7fff001fed33 = t484;
    *(uint8_t*)0x7fff001fed32 = t485;
    *(uint8_t*)0x7fff001fed31 = t486;
    *(uint64_t*)0x7fff001fed30 = v6215;

    // 0x1415aaa6a: mov qword ptr [rbp - 0x108], rsi
    *(uint8_t*)0x7fff001fed2f = t487;
    *(uint8_t*)0x7fff001fed2e = t488;
    *(uint8_t*)0x7fff001fed2d = t489;
    *(uint8_t*)0x7fff001fed2c = t490;
    *(uint8_t*)0x7fff001fed2b = t491;
    *(uint8_t*)0x7fff001fed2a = t492;
    *(uint8_t*)0x7fff001fed29 = t493;
    *(uint64_t*)0x7fff001fed28 = v6253;

    // 0x1415aaa7f: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v6279;

    // 0x1415aaae1: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = t494;
    *(uint8_t*)0x7fff001fed3e = t495;
    *(uint8_t*)0x7fff001fed3d = t496;
    *(uint8_t*)0x7fff001fed3c = t497;
    *(uint8_t*)0x7fff001fed3b = t498;
    *(uint8_t*)0x7fff001fed3a = t499;
    *(uint8_t*)0x7fff001fed39 = t500;
    *(uint64_t*)0x7fff001fed38 = v6398;

    // 0x1415aab1d: mov qword ptr [rbp - 0x128], r11
    *(uint8_t*)0x7fff001fed0f = t501;
    *(uint8_t*)0x7fff001fed0e = t502;
    *(uint8_t*)0x7fff001fed0d = t503;
    *(uint8_t*)0x7fff001fed0c = t504;
    *(uint8_t*)0x7fff001fed0b = t505;
    *(uint8_t*)0x7fff001fed0a = t506;
    *(uint8_t*)0x7fff001fed09 = t507;
    *(uint64_t*)0x7fff001fed08 = v6471;

    // 0x1415aab3a: movzx eax, sil
    *(bytes<0>*)<sym> = t508;
    *(bytes<0>*)<sym> = t509;

    // 0x1415aab3e: and r10d, eax
    *(bytes<0>*)<sym> = t510;

    // 0x1415aab44: mov qword ptr [rbp - 0x20], r10
    *(uint8_t*)0x7fff001fee17 = t511;
    *(uint8_t*)0x7fff001fee16 = t512;
    *(uint8_t*)0x7fff001fee15 = t513;
    *(uint8_t*)0x7fff001fee14 = t514;
    *(uint8_t*)0x7fff001fee13 = t515;
    *(uint8_t*)0x7fff001fee12 = t516;
    *(uint8_t*)0x7fff001fee11 = t517;
    *(uint64_t*)0x7fff001fee10 = v6522;

    // 0x1415aabb8: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = 0x8e;
    *(uint8_t*)0x7fff001fed16 = 0x1;
    *(uint8_t*)0x7fff001fed15 = 0xb0;
    *(uint8_t*)0x7fff001fed14 = 0xf6;
    *(uint8_t*)0x7fff001fed13 = 0xe1;
    *(uint8_t*)0x7fff001fed12 = 0xfa;
    *(uint8_t*)0x7fff001fed11 = 0xb5;
    *(uint64_t*)0x7fff001fed10 = v6659;

    // 0x1415aabc2: mov byte ptr [rbp - 6], bl
    *(uint8_t*)0x7fff001fee2a = 0x1;

    // 0x1415aac00: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xcd9b20b77e7a8a0d;

    // 0x1415aac06: mov qword ptr [rbp - 0x118], rdx
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v6758;

    // 0x1415aac11: mov byte ptr [rbp - 5], r10b
    *(uint8_t*)0x7fff001fee2b = 0x1;

    // 0x1415aac56: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = 0xbd;
    *(uint8_t*)0x7fff001fed26 = 0xf4;
    *(uint8_t*)0x7fff001fed25 = 0x11;
    *(uint8_t*)0x7fff001fed24 = 0x4d;
    *(uint8_t*)0x7fff001fed23 = 0x44;
    *(uint8_t*)0x7fff001fed22 = 0xf8;
    *(uint8_t*)0x7fff001fed21 = 0x76;
    *(uint64_t*)0x7fff001fed20 = v6846;

    // 0x1415aac60: mov byte ptr [rbp - 4], cl
    *(uint8_t*)0x7fff001fee2c = 0x1;

    // 0x1415aac70: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v6889;

    // 0x1415aac8e: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v6930;

    // 0x1415aad1c: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v7090;

    // 0x1415aad31: cmp r9, rax
    *(bytes<0>*)<sym> = t518;

    // 0x1415aad38: mov byte ptr [rbp - 3], r12b
    *(uint8_t*)0x7fff001fee2d = t519;
    *(uint8_t*)0x7fff001fee2d = t519;

    // 0x1415aad75: cmp rsi, rax
    *(bytes<0>*)<sym> = t520;

    // 0x1415aad7c: mov byte ptr [rbp - 2], r14b
    *(uint8_t*)0x7fff001fee2e = t521;
    *(uint8_t*)0x7fff001fee2e = t521;

    // 0x1415aadb9: cmp r8, rax
    *(bytes<0>*)<sym> = t522;

    // 0x1415aadbf: mov byte ptr [rbp - 1], dl
    *(uint8_t*)0x7fff001fee2f = t523;
    *(uint8_t*)0x7fff001fee2f = t523;

    // 0x1415aadf3: mov qword ptr [rbp - 0xe0], r8
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v7322;

    // 0x1415aae04: mov qword ptr [rbp - 0x70], r9
    *(uint8_t*)0x7fff001fedc7 = t524;
    *(uint8_t*)0x7fff001fedc6 = t525;
    *(uint8_t*)0x7fff001fedc5 = t526;
    *(uint8_t*)0x7fff001fedc4 = t527;
    *(uint8_t*)0x7fff001fedc3 = t528;
    *(uint8_t*)0x7fff001fedc2 = t529;
    *(uint8_t*)0x7fff001fedc1 = t530;
    *(uint64_t*)0x7fff001fedc0 = v7346;

    // 0x1415aae47: movzx edi, r14b
    *(bytes<0>*)<sym> = t531;
    *(bytes<0>*)<sym> = t532;

    // 0x1415aae58: mov qword ptr [rbp - 0x68], rsi
    *(uint8_t*)0x7fff001fedcf = t533;
    *(uint8_t*)0x7fff001fedce = t534;
    *(uint8_t*)0x7fff001fedcd = t535;
    *(uint8_t*)0x7fff001fedcc = t536;
    *(uint8_t*)0x7fff001fedcb = t537;
    *(uint8_t*)0x7fff001fedca = t538;
    *(uint8_t*)0x7fff001fedc9 = t539;
    *(uint64_t*)0x7fff001fedc8 = v7481;

    // 0x1415aae9f: mov qword ptr [rbp - 0x10], r9
    *(uint8_t*)0x7fff001fee27 = t540;
    *(uint8_t*)0x7fff001fee26 = t541;
    *(uint8_t*)0x7fff001fee25 = t542;
    *(uint8_t*)0x7fff001fee24 = t543;
    *(uint8_t*)0x7fff001fee23 = t544;
    *(uint8_t*)0x7fff001fee22 = t545;
    *(uint8_t*)0x7fff001fee21 = t546;
    *(uint64_t*)0x7fff001fee20 = v7539;

    // 0x1415aaef4: mov qword ptr [rbp - 0x40], r11
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v7479;

    // 0x1415aaefb: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fedaf = t547;
    *(uint8_t*)0x7fff001fedae = t548;
    *(uint8_t*)0x7fff001fedad = t549;
    *(uint8_t*)0x7fff001fedac = t550;
    *(uint8_t*)0x7fff001fedab = t551;
    *(uint8_t*)0x7fff001fedaa = t552;
    *(uint8_t*)0x7fff001feda9 = t553;
    *(uint64_t*)0x7fff001feda8 = v7700;

    // 0x1415aaf8b: mov qword ptr [rbp - 0xe8], r13
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v7850;

    // 0x1415aaf9c: mov qword ptr [rbp - 0x60], r15
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v7872;

    // 0x1415aafa3: mov qword ptr [rbp - 0xf0], r8
    *(uint8_t*)0x7fff001fed47 = t554;
    *(uint8_t*)0x7fff001fed46 = t555;
    *(uint8_t*)0x7fff001fed45 = t556;
    *(uint8_t*)0x7fff001fed44 = t557;
    *(uint8_t*)0x7fff001fed43 = t558;
    *(uint8_t*)0x7fff001fed42 = t559;
    *(uint8_t*)0x7fff001fed41 = t560;
    *(uint64_t*)0x7fff001fed40 = v7894;

    // 0x1415aafd7: movzx edi, al
    *(bytes<0>*)<sym> = t561;
    *(bytes<0>*)<sym> = t562;

    // 0x1415ab02c: mov qword ptr [rbp - 0xa0], rsi
    *(uint8_t*)0x7fff001fed97 = t563;
    *(uint8_t*)0x7fff001fed96 = t564;
    *(uint8_t*)0x7fff001fed95 = t565;
    *(uint8_t*)0x7fff001fed94 = t566;
    *(uint8_t*)0x7fff001fed93 = t567;
    *(uint8_t*)0x7fff001fed92 = t568;
    *(uint8_t*)0x7fff001fed91 = t569;
    *(uint64_t*)0x7fff001fed90 = v8045;

    // 0x1415ab08d: mov edx, eax
    *(bytes<0>*)<sym> = t570;

    // 0x1415ab099: movzx edx, dl
    *(bytes<0>*)<sym> = t571;
    *(bytes<0>*)<sym> = t572;

    // 0x1415ab0a1: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v8175;

    // 0x1415ab0eb: mov qword ptr [rbp - 0x50], rsi
    *(uint8_t*)0x7fff001fede7 = t573;
    *(uint8_t*)0x7fff001fede6 = t574;
    *(uint8_t*)0x7fff001fede5 = t575;
    *(uint8_t*)0x7fff001fede4 = t576;
    *(uint8_t*)0x7fff001fede3 = t577;
    *(uint8_t*)0x7fff001fede2 = t578;
    *(uint8_t*)0x7fff001fede1 = t579;
    *(uint64_t*)0x7fff001fede0 = v8296;

    // 0x1415ab0fc: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = t580;
    *(uint8_t*)0x7fff001fed9e = t581;
    *(uint8_t*)0x7fff001fed9d = t582;
    *(uint8_t*)0x7fff001fed9c = t583;
    *(uint8_t*)0x7fff001fed9b = t584;
    *(uint8_t*)0x7fff001fed9a = t585;
    *(uint8_t*)0x7fff001fed99 = t586;
    *(uint64_t*)0x7fff001fed98 = v8317;

    // 0x1415ab292: mov qword ptr [rax + rbx], r14
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x0;
    *(uint8_t*)0x7fff001ff00b = 0x0;
    *(uint8_t*)0x7fff001ff00a = 0x0;
    *(uint8_t*)0x7fff001ff009 = 0x0;
    *(uint64_t*)0x7fff001ff008 = v8793;

    // 0x1415ab2b1: mov qword ptr [rbx], r14
    *(uint8_t*)0x7fff001fee47 = t587;
    *(uint8_t*)0x7fff001fee46 = t588;
    *(uint8_t*)0x7fff001fee45 = t589;
    *(uint8_t*)0x7fff001fee44 = t590;
    *(uint8_t*)0x7fff001fee43 = t591;
    *(uint8_t*)0x7fff001fee42 = t592;
    *(uint8_t*)0x7fff001fee41 = t593;
    *(uint64_t*)0x7fff001fee40 = v8824;

    // 0x1415ab2bb: mov qword ptr [rbx + 8], r10
    *(uint8_t*)0x7fff001fee4f = t594;
    *(uint8_t*)0x7fff001fee4e = t595;
    *(uint8_t*)0x7fff001fee4d = t596;
    *(uint8_t*)0x7fff001fee4c = t597;
    *(uint8_t*)0x7fff001fee4b = t598;
    *(uint8_t*)0x7fff001fee4a = t599;
    *(uint8_t*)0x7fff001fee49 = t600;
    *(uint64_t*)0x7fff001fee48 = v8837;

    // 0x1415ab2c6: mov qword ptr [rbx + 0x30], r10
    *(uint8_t*)0x7fff001fee77 = t601;
    *(uint8_t*)0x7fff001fee76 = t602;
    *(uint8_t*)0x7fff001fee75 = t603;
    *(uint8_t*)0x7fff001fee74 = t604;
    *(uint8_t*)0x7fff001fee73 = t605;
    *(uint8_t*)0x7fff001fee72 = t606;
    *(uint8_t*)0x7fff001fee71 = t607;
    *(uint64_t*)0x7fff001fee70 = v8850;

    // 0x1415ab2d1: mov qword ptr [rbx + 0x88], r10
    *(uint8_t*)0x7fff001feecf = t608;
    *(uint8_t*)0x7fff001feece = t609;
    *(uint8_t*)0x7fff001feecd = t610;
    *(uint8_t*)0x7fff001feecc = t611;
    *(uint8_t*)0x7fff001feecb = t612;
    *(uint8_t*)0x7fff001feeca = t613;
    *(uint8_t*)0x7fff001feec9 = t614;
    *(uint64_t*)0x7fff001feec8 = v8863;

    // 0x1415ab2d8: mov qword ptr [rbx + 0xa8], r15
    *(uint8_t*)0x7fff001feeef = t615;
    *(uint8_t*)0x7fff001feeee = t616;
    *(uint8_t*)0x7fff001feeed = t617;
    *(uint8_t*)0x7fff001feeec = t618;
    *(uint8_t*)0x7fff001feeeb = t619;
    *(uint8_t*)0x7fff001feeea = t620;
    *(uint8_t*)0x7fff001feee9 = t621;
    *(uint64_t*)0x7fff001feee8 = v8084;

    // 0x1415ab2e6: mov qword ptr [rbx + 0xe0], r10
    *(uint8_t*)0x7fff001fef27 = t622;
    *(uint8_t*)0x7fff001fef26 = t623;
    *(uint8_t*)0x7fff001fef25 = t624;
    *(uint8_t*)0x7fff001fef24 = t625;
    *(uint8_t*)0x7fff001fef23 = t626;
    *(uint8_t*)0x7fff001fef22 = t627;
    *(uint8_t*)0x7fff001fef21 = t628;
    *(uint64_t*)0x7fff001fef20 = v8887;

    // 0x1415ab2f1: mov qword ptr [rbx + 0xd8], r10
    *(uint8_t*)0x7fff001fef1f = t629;
    *(uint8_t*)0x7fff001fef1e = t630;
    *(uint8_t*)0x7fff001fef1d = t631;
    *(uint8_t*)0x7fff001fef1c = t632;
    *(uint8_t*)0x7fff001fef1b = t633;
    *(uint8_t*)0x7fff001fef1a = t634;
    *(uint8_t*)0x7fff001fef19 = t635;
    *(uint64_t*)0x7fff001fef18 = v8900;

    // 0x1415ab2f8: mov qword ptr [rbx + 0xe8], rdx
    *(uint8_t*)0x7fff001fef2f = t636;
    *(uint8_t*)0x7fff001fef2e = t637;
    *(uint8_t*)0x7fff001fef2d = t638;
    *(uint8_t*)0x7fff001fef2c = t639;
    *(uint8_t*)0x7fff001fef2b = t640;
    *(uint8_t*)0x7fff001fef2a = t641;
    *(uint8_t*)0x7fff001fef29 = t642;
    *(uint64_t*)0x7fff001fef28 = v8416;

    // 0x1415ab2ff: mov qword ptr [rbx + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = t643;
    *(uint8_t*)0x7fff001fef36 = t644;
    *(uint8_t*)0x7fff001fef35 = t645;
    *(uint8_t*)0x7fff001fef34 = t646;
    *(uint8_t*)0x7fff001fef33 = t647;
    *(uint8_t*)0x7fff001fef32 = t648;
    *(uint8_t*)0x7fff001fef31 = t649;
    *(uint64_t*)0x7fff001fef30 = v8568;

    // 0x1415ab306: mov qword ptr [rbx + 0x120], r8
    *(uint8_t*)0x7fff001fef67 = t650;
    *(uint8_t*)0x7fff001fef66 = t651;
    *(uint8_t*)0x7fff001fef65 = t652;
    *(uint8_t*)0x7fff001fef64 = t653;
    *(uint8_t*)0x7fff001fef63 = t654;
    *(uint8_t*)0x7fff001fef62 = t655;
    *(uint8_t*)0x7fff001fef61 = t656;
    *(uint64_t*)0x7fff001fef60 = v8619;

    // 0x1415ab33a: mov qword ptr [rbx + 0x128], r9
    *(uint8_t*)0x7fff001fef6f = t657;
    *(uint8_t*)0x7fff001fef6e = t658;
    *(uint8_t*)0x7fff001fef6d = t659;
    *(uint8_t*)0x7fff001fef6c = t660;
    *(uint8_t*)0x7fff001fef6b = t661;
    *(uint8_t*)0x7fff001fef6a = t662;
    *(uint8_t*)0x7fff001fef69 = t663;
    *(uint64_t*)0x7fff001fef68 = v8755;

    // 0x1415ab341: mov qword ptr [rbx + 0x168], rdx
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = v9005;

    // 0x1415ab348: mov qword ptr [rbx + 0x160], rax
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint64_t*)0x7fff001fefa0 = v8997;

    // 0x1415ab3ca: mov qword ptr [rbx + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t664;
    *(uint8_t*)0x7fff001fefb6 = t665;
    *(uint8_t*)0x7fff001fefb5 = t666;
    *(uint8_t*)0x7fff001fefb4 = t667;
    *(uint8_t*)0x7fff001fefb3 = t668;
    *(uint8_t*)0x7fff001fefb2 = t669;
    *(uint8_t*)0x7fff001fefb1 = t670;
    *(uint64_t*)0x7fff001fefb0 = v9169;

    // 0x1415ab448: mov qword ptr [rbx + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t671;
    *(uint8_t*)0x7fff001fefde = t672;
    *(uint8_t*)0x7fff001fefdd = t673;
    *(uint8_t*)0x7fff001fefdc = t674;
    *(uint8_t*)0x7fff001fefdb = t675;
    *(uint8_t*)0x7fff001fefda = t676;
    *(uint8_t*)0x7fff001fefd9 = t677;
    *(uint64_t*)0x7fff001fefd8 = v9298;

    // 0x1415ab453: mov qword ptr [rbx + 0x1a0], rcx
    *(uint8_t*)0x7fff001fefe7 = t678;
    *(uint8_t*)0x7fff001fefe6 = t679;
    *(uint8_t*)0x7fff001fefe5 = t680;
    *(uint8_t*)0x7fff001fefe4 = t681;
    *(uint8_t*)0x7fff001fefe3 = t682;
    *(uint8_t*)0x7fff001fefe2 = t683;
    *(uint8_t*)0x7fff001fefe1 = t684;
    *(uint64_t*)0x7fff001fefe0 = v9317;

    // 0x140439659: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x43;
    *(uint8_t*)0x7fff001fee39 = 0x96;
    *(uint64_t*)0x7fff001fee38 = 0x14043965e;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    *(bytes<0>*)<sym> = t685;

    // 0x140439666: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x43;
    *(uint8_t*)0x7fff001feff9 = 0x96;
    *(uint64_t*)0x7fff001feff8 = 0x14043966a;

    // 0x0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t686;
    *(uint8_t*)0x0 = t686;

    // 0x2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t687;
    *(uint8_t*)0x0 = t687;

    // 0x4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t688;
    *(uint8_t*)0x0 = t688;

    // 0x6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t689;
    *(uint8_t*)0x0 = t689;

    // 0x8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t690;
    *(uint8_t*)0x0 = t690;

    // 0xa: add byte ptr [rax], al
    *(uint8_t*)0x0 = t691;
    *(uint8_t*)0x0 = t691;

    // 0xc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t692;
    *(uint8_t*)0x0 = t692;

    // 0xe: add byte ptr [rax], al
    *(uint8_t*)0x0 = t693;
    *(uint8_t*)0x0 = t693;

    // 0x10: add byte ptr [rax], al
    *(uint8_t*)0x0 = t694;
    *(uint8_t*)0x0 = t694;

    // 0x12: add byte ptr [rax], al
    *(uint8_t*)0x0 = t695;
    *(uint8_t*)0x0 = t695;

    // 0x14: add byte ptr [rax], al
    *(uint8_t*)0x0 = t696;
    *(uint8_t*)0x0 = t696;

    // 0x16: add byte ptr [rax], al
    *(uint8_t*)0x0 = t697;
    *(uint8_t*)0x0 = t697;

    // 0x18: add byte ptr [rax], al
    *(uint8_t*)0x0 = t698;
    *(uint8_t*)0x0 = t698;

    // 0x1a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t699;
    *(uint8_t*)0x0 = t699;

    // 0x1c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t700;
    *(uint8_t*)0x0 = t700;

    // 0x1e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t701;
    *(uint8_t*)0x0 = t701;

    // 0x20: add byte ptr [rax], al
    *(uint8_t*)0x0 = t702;
    *(uint8_t*)0x0 = t702;

    // 0x22: add byte ptr [rax], al
    *(uint8_t*)0x0 = t703;
    *(uint8_t*)0x0 = t703;

    // 0x24: add byte ptr [rax], al
    *(uint8_t*)0x0 = t704;
    *(uint8_t*)0x0 = t704;

    // 0x26: add byte ptr [rax], al
    *(uint8_t*)0x0 = t705;
    *(uint8_t*)0x0 = t705;

    // 0x28: add byte ptr [rax], al
    *(uint8_t*)0x0 = t706;
    *(uint8_t*)0x0 = t706;

    // 0x2a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t707;
    *(uint8_t*)0x0 = t707;

    // 0x2c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t708;
    *(uint8_t*)0x0 = t708;

    // 0x2e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t709;
    *(uint8_t*)0x0 = t709;

    // 0x30: add byte ptr [rax], al
    *(uint8_t*)0x0 = t710;
    *(uint8_t*)0x0 = t710;

    // 0x32: add byte ptr [rax], al
    *(uint8_t*)0x0 = t711;
    *(uint8_t*)0x0 = t711;

    // 0x34: add byte ptr [rax], al
    *(uint8_t*)0x0 = t712;
    *(uint8_t*)0x0 = t712;

    // 0x36: add byte ptr [rax], al
    *(uint8_t*)0x0 = t713;
    *(uint8_t*)0x0 = t713;

    // 0x38: add byte ptr [rax], al
    *(uint8_t*)0x0 = t714;
    *(uint8_t*)0x0 = t714;

    // 0x3a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t715;
    *(uint8_t*)0x0 = t715;

    // 0x3c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t716;
    *(uint8_t*)0x0 = t716;

    // 0x3e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t717;
    *(uint8_t*)0x0 = t717;

    // 0x40: add byte ptr [rax], al
    *(uint8_t*)0x0 = t718;
    *(uint8_t*)0x0 = t718;

    // 0x42: add byte ptr [rax], al
    *(uint8_t*)0x0 = t719;
    *(uint8_t*)0x0 = t719;

    // 0x44: add byte ptr [rax], al
    *(uint8_t*)0x0 = t720;
    *(uint8_t*)0x0 = t720;

    // 0x46: add byte ptr [rax], al
    *(uint8_t*)0x0 = t721;
    *(uint8_t*)0x0 = t721;

    // 0x48: add byte ptr [rax], al
    *(uint8_t*)0x0 = t722;
    *(uint8_t*)0x0 = t722;

    // 0x4a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t723;
    *(uint8_t*)0x0 = t723;

    // 0x4c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t724;
    *(uint8_t*)0x0 = t724;

    // 0x4e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t725;
    *(uint8_t*)0x0 = t725;

    // 0x50: add byte ptr [rax], al
    *(uint8_t*)0x0 = t726;
    *(uint8_t*)0x0 = t726;

    // 0x52: add byte ptr [rax], al
    *(uint8_t*)0x0 = t727;
    *(uint8_t*)0x0 = t727;

    // 0x54: add byte ptr [rax], al
    *(uint8_t*)0x0 = t728;
    *(uint8_t*)0x0 = t728;
```
