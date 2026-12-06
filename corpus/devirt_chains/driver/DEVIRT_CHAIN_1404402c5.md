# Devirtualized pseudocode — chain driver_1404402c5

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1404402c5` |
| seed | `0xc6e8579241a5c9bf` |
| insns_emulated | `3806` |
| expected_insns | `1164` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xd2398a20ef73b559` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1107 |
| raw mem_writes | 6298 |
| stmts after lifting | 2329 |
| constant-only writes before fold | 1168 |
| constant-only writes after fold  | 1168 |
| byte-stores coalesced | 109 |
| stmts killed by DCE | 652 |
| CSE duplicate RHS avoided | 69 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.45 |

## Final register state (meta.final_regs)

```
   rax = 0xd2398a20ef73a131
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0xd2398a20ef73b55b
```

## CSE common sub-expressions

```
    t1 = (v3159 - v3081)
    t2 = (v3161 + v3111)
    t3 = (v3169 - v3179)
    t4 = (v3194 + v3186)
    t5 = (v3236 - v3081)
    t6 = (v3246 - v3179)
    t7 = (v3256 + v3248)
    t8 = (v3266 + v3081)
    t9 = (v3268 + v3179)
   t10 = (v3299 - v3295)
   t11 = (v3295 + v3287)
   t12 = zext<?>(v3321)
   t13 = zext<?>(v3339)
   t14 = zext<?>(v3347)
   t15 = zext<?>(v3350)
   t16 = zext<?>(v3364)
   t17 = concat(extract<63:16>(v3365), (extract<15:0>(v3364) + zext<?>(v3374)))
   t18 = zext<?>(v3388)
   t19 = zext<?>(v3396)
   t20 = zext<?>(v3473)
   t21 = (v3238 - v3478)
   t22 = (v3495 + v3487)
   t23 = (v3478 + v3081)
   t24 = (v3509 + v3505)
   t25 = concat(0x287e75e64458aa, v3408)
   t26 = zext<?>(v3529)
   t27 = concat(extract<63:8>(v3530), (v3408 & 0x1f))
   t28 = zext<?>(v3552)
   t29 = concat(extract<63:8>(v3553), (extract<7:0>(v3552) & 0x1f))
   t30 = concat(extract<63:8>(v3487), ((v3573 == 0) ? 0x1 : 0x0))
   t31 = concat(extract<63:8>(v3577), (v3408 & 0x1f))
   t32 = concat(extract<63:8>(v3487), (((v3573 == 0) ? 0x1 : 0x0) - zext<?>(v3588)))
   t33 = concat(extract<63:8>(v3487), ((((v3573 == 0) ? 0x1 : 0x0) - zext<?>(v3588)) << 0x5))
   t34 = concat(extract<63:8>(v3487), (((((v3573 == 0) ? 0x1 : 0x0) - zext<?>(v3588)) << 0x5) | (v3408 & 0x1f)))
   t35 = zext<?>(v3633)
   t36 = concat(extract<63:8>(v3652), (extract<7:0>(v3633) & v3408))
   t37 = zext<?>(v3661)
   t38 = concat(extract<63:8>(v3662), (extract<7:0>((v3634 + v3527)) - (extract<7:0>(v3633) & v3408)))
   t39 = zext<?>(v3676)
   t40 = concat(extract<63:8>(v3664), (extract<7:0>((v3634 + v3527)) & 0x1f))
   t41 = concat(0x287e75e64458aa, (v3408 >> 0x5))
   t42 = zext<?>(v3707)
   t43 = concat(extract<63:8>(v3726), (extract<7:0>(v3707) & (v3408 >> 0x5)))
   t44 = concat(0x287e75e64458aa, (((v3408 >> 0x5) + extract<7:0>(v3707)) + zext<?>(v3737)))
   t45 = concat(extract<63:8>(v3662), ((extract<7:0>((v3634 + v3527)) - (extract<7:0>(v3633) & v3408)) & 0x1f))
   t46 = concat(0x287e75e64458aa, ((((v3408 >> 0x5) + extract<7:0>(v3707)) + zext<?>(v3737)) - ((extract<7:0>(v3707) & (v3408 >> 0x5)) + zext<?>(v3760))))
   t47 = concat(0x287e75e64458aa, (((((v3408 >> 0x5) + extract<7:0>(v3707)) + zext<?>(v3737)) - ((extract<7:0>(v3707) & (v3408 >> 0x5)) + zext<?>(v3760))) << 0x5))
   t48 = concat(0x287e75e64458aa, ((((((v3408 >> 0x5) + extract<7:0>(v3707)) + zext<?>(v3737)) - ((extract<7:0>(v3707) & (v3408 >> 0x5)) + zext<?>(v3760))) << 0x5) | ((extract<7:0>((v3634 + v3527)) - (extract<7:0>(v3633) & v3408)) & 0x1f)))
   t49 = concat(v3099, v3100, v3101, v3102, v3405, v3406, v3407, v3789)
   t50 = (v5270 ^ v5266)
   t51 = (v5272 * v5266)
   t52 = (v5283 >> 0x3c)
   t53 = (v5292 >> 0x20)
   t54 = (v5294 >> (zext<64>(extract<7:0>(v5285)) & 0x3f))
   t55 = (v5310 ^ v5308)
   t56 = (v5312 * v5308)
   t57 = (v5323 >> 0x3c)
   t58 = (v5332 >> 0x20)
   t59 = (v5334 >> (zext<64>(extract<7:0>(v5325)) & 0x3f))
   t60 = (v5301 ^ v5279)
   t61 = (v5348 * v5266)
   t62 = (v5341 ^ v5319)
   t63 = (v5359 * v5308)
   t64 = (v5372 ^ v5370)
   t65 = (v5374 * v5370)
   t66 = (v5385 >> 0x3c)
   t67 = (v5394 >> 0x20)
   t68 = (v5396 >> (zext<64>(extract<7:0>(v5387)) & 0x3f))
   t69 = (v5403 ^ v5381)
   t70 = (v5410 * v5370)
   t71 = (v5417 ^ v5355)
   t72 = (v5430 ^ v5428)
   t73 = (v5432 * v5428)
   t74 = (v5443 >> 0x3c)
   t75 = (v5452 >> 0x20)
   t76 = (v5454 >> (zext<64>(extract<7:0>(v5445)) & 0x3f))
   t77 = (v5468 ^ v5421)
   t78 = (v5461 ^ v5439)
   t79 = (v5477 * v5428)
   t80 = (v5484 ^ v5355)
   t81 = (v5495 ^ v5488)
   t82 = (v5366 ^ v5355)
   t83 = (v5522 + v5504)
   t84 = (v5497 | v5470)
   t85 = concat(0x0, ((v5544 == 1) ? 0x1 : 0x0))
   t86 = (v5588 ^ v5586)
   t87 = (v5590 * v5586)
   t88 = (v5601 >> 0x3c)
   t89 = (v5610 >> 0x20)
   t90 = (v5612 >> (zext<64>(extract<7:0>(v5603)) & 0x3f))
   t91 = (v5619 ^ v5597)
   t92 = (v5639 * v5586)
   t93 = (v5646 ^ v5355)
   t94 = concat(0x0, ((v5665 == 1) ? 0x1 : 0x0))
   t95 = zext<?>(v5671)
   t96 = (v5524 * v5672)
   t97 = (v5716 - v5690)
   t98 = (v5726 + v5690)
   t99 = (v5742 ^ v5738)
  t100 = (v5744 * v5738)
  t101 = (v5755 >> 0x3c)
  t102 = (v5764 >> 0x20)
  t103 = (v5766 >> (zext<64>(extract<7:0>(v5757)) & 0x3f))
  t104 = (v5773 ^ v5751)
  t105 = (v5787 * v5738)
  t106 = (v5800 ^ v5798)
  t107 = (v5802 * v5798)
  t108 = (v5813 >> 0x3c)
  t109 = (v5822 >> 0x20)
  t110 = (v5824 >> (zext<64>(extract<7:0>(v5815)) & 0x3f))
  t111 = (v5831 ^ v5809)
  t112 = (v5838 * v5798)
  t113 = (v5794 ^ v5845)
  t114 = (v5856 ^ v5849)
  t115 = (v5867 ^ v5865)
  t116 = (v5869 * v5865)
  t117 = (v5880 >> 0x3c)
  t118 = (v5889 >> 0x20)
  t119 = (v5891 >> (zext<64>(extract<7:0>(v5882)) & 0x3f))
  t120 = (v5898 ^ v5876)
  t121 = (v5905 * v5865)
  t122 = (v5912 ^ v5845)
  t123 = (v5923 ^ v5916)
  t124 = (v5934 ^ v5932)
  t125 = (v5936 * v5932)
  t126 = (v5947 >> 0x3c)
  t127 = (v5943 >> 0x20)
  t128 = (v5958 >> (zext<64>(extract<7:0>(v5951)) & 0x3f))
  t129 = (v5925 | v5858)
  t130 = (v5965 ^ v5949)
  t131 = (v5979 * v5932)
  t132 = (v5986 ^ v5845)
  t133 = (v5997 ^ v5990)
  t134 = (v5999 | v5972)
  t135 = concat(0x0, ((v6018 == 0) ? 0x1 : 0x0))
  t136 = (v6231 - v5730)
  t137 = (v5730 + v6245)
  t138 = (v6270 - v6268)
  t139 = -(v6268)
  t140 = (v6497 - v5730)
  t141 = (v6507 - v6301)
  t142 = (v6523 + v6515)
  t143 = (v6249 + v6537)
  t144 = (v6280 - v6537)
  t145 = (v6555 + v6547)
  t146 = (v6569 ^ v6565)
  t147 = (v6571 * v6565)
  t148 = (v6582 >> 0x3c)
  t149 = (v6591 >> 0x20)
  t150 = (v6593 >> (zext<64>(extract<7:0>(v6584)) & 0x3f))
  t151 = (v6600 ^ v6578)
  t152 = (v6616 ^ v6614)
  t153 = (v6618 * v6614)
  t154 = (v6629 >> 0x3c)
  t155 = (v6638 >> 0x20)
  t156 = (v6640 >> (zext<64>(extract<7:0>(v6631)) & 0x3f))
  t157 = (v6607 * v6565)
  t158 = (v6647 ^ v6625)
  t159 = (v6658 * v6614)
  t160 = (v6665 ^ v6654)
  t161 = (v6678 ^ v6676)
  t162 = (v6680 * v6676)
  t163 = (v6691 >> 0x3c)
  t164 = (v6700 >> 0x20)
  t165 = (v6702 >> (zext<64>(extract<7:0>(v6693)) & 0x3f))
  t166 = (v6716 ^ v6669)
  t167 = (v6709 ^ v6687)
  t168 = (v6725 * v6676)
  t169 = (v6732 ^ v6654)
  t170 = (v6743 ^ v6736)
  t171 = (v6745 | v6718)
  t172 = (v6761 ^ v6759)
  t173 = (v6763 * v6759)
  t174 = (v6774 >> 0x3c)
  t175 = (v6783 >> 0x20)
  t176 = (v6785 >> (zext<64>(extract<7:0>(v6776)) & 0x3f))
  t177 = (v6792 ^ v6770)
  t178 = (v6799 * v6759)
  t179 = (v6806 ^ v6654)
  t180 = (v6817 ^ v6810)
  t181 = (v6819 | v6752)
  t182 = concat(0x0, ((v6876 == 1) ? 0x1 : 0x0))
  t183 = (v6884 ^ v6882)
  t184 = (v6886 * v6882)
  t185 = (v6897 >> 0x3c)
  t186 = (v6906 >> 0x20)
  t187 = (v6908 >> (zext<64>(extract<7:0>(v6899)) & 0x3f))
  t188 = (v6915 ^ v6893)
  t189 = (v6940 * v6882)
  t190 = (v6947 ^ v6654)
  t191 = (v6969 - v5730)
  t192 = (v6979 - v6301)
  t193 = (v7011 + v7003)
  t194 = (v7044 * v7046)
  t195 = (v7052 * v7046)
  t196 = (v7058 * v7054)
  t197 = (v7060 + v7048)
  t198 = (v7072 * v7054)
  t199 = (v7080 * v7078)
  t200 = (v7103 & v7105)
  t201 = (v7105 >> 0x4)
  t202 = (v7121 * v7046)
  t203 = (v7082 + v7074)
  t204 = (v7114 + v7132)
  t205 = (v7074 - v7150)
  t206 = (v7154 + v7128)
  t207 = (v7132 + v2990)
  t208 = (v7186 - v7150)
  t209 = (v7178 - v7150)
  t210 = (v7234 - v7222)
  t211 = (v7188 - v7150)
  t212 = (v7258 - v7222)
  t213 = (v7150 + v7064)
  t214 = (v7162 - v7274)
  t215 = (v7282 + v7274)
  t216 = (v7402 * v7398)
  t217 = (v7416 * v7400)
  t218 = (v7422 * v7400)
  t219 = (v7435 * v7433)
  t220 = (v7418 + v7441)
  t221 = (v7429 - v7441)
  t222 = (v7437 - v7441)
  t223 = (v7447 + v7482)
  t224 = (v7463 - v7482)
  t225 = (v7455 - v7482)
  t226 = (v7568 * v7564)
  t227 = (v7593 + v7570)
  t228 = (v7107 + v7600)
  t229 = (v7616 * v7566)
  t230 = (v7622 * v7566)
  t231 = (v7633 * v7566)
  t232 = (v7618 + v7639)
  t233 = (v7629 - v7639)
  t234 = (v7635 - v7639)
  t235 = (v7643 + v7669)
  t236 = (v7659 - v7669)
  t237 = (v7651 - v7669)
  t238 = zext<?>(v7759)
  t239 = zext<?>(v7767)
  t240 = zext<?>(v7783)
  t241 = zext<?>(v7792)
  t242 = zext<?>(v7800)
  t243 = (v7808 * v7801)
  t244 = (v7814 * v7801)
  t245 = (v7820 * v5672)
  t246 = (v7826 * v7822)
  t247 = (v7828 + v7810)
  t248 = (v7840 * v7822)
  t249 = (v7842 + v7816)
  t250 = (v7865 + v7846)
  t251 = (v7832 + v7881)
  t252 = (v7895 - v7881)
  t253 = (v7911 + v7846)
  t254 = (v7913 - v7881)
  t255 = (v7885 + v7941)
  t256 = (v7897 - v7941)
  t257 = (v7965 - v7881)
  t258 = (v7981 - v7937)
  t259 = (v8064 - v8066)
  t260 = (v8121 + v8066)
  t261 = (v8146 * v8148)
  t262 = (v8167 * v8165)
  t263 = (v8169 + v8150)
  t264 = (v8161 * v8144)
  t265 = (v8185 * v8148)
  t266 = (v8148 * v8165)
  t267 = (v8187 + v8181)
  t268 = (v8191 + v8181)
  t269 = (v8254 - v8256)
  t270 = (v8046 - v8279)
  t271 = (v8295 + v8287)
  t272 = (v8322 - v8279)
  t273 = (v8279 + v8318)
  t274 = (v8324 - v8318)
  t275 = (v8356 - v8348)
  t276 = (v8409 + v5504)
  t277 = (v8411 * v8419)
  t278 = (v8425 - v8421)
  t279 = (v8447 - v8439)
  t280 = (v8457 + v8449)
  t281 = (v8471 - v8439)
  t282 = (v8491 + v8489)
  t283 = (v8439 + v2792)
  t284 = (v8517 + v8509)
  t285 = (v8550 * v8419)
  t286 = (v8556 * v8419)
  t287 = (v8562 + v8558)
  t288 = (v8558 - v8572)
  t289 = (v8584 + v8576)
  t290 = (v8606 + v8598)
  t291 = (v8598 - v8616)
  t292 = (v8640 + v8632)
  t293 = (v8662 + v8654)
  t294 = (v8552 + v3016)
  t295 = (v8676 + v8572)
  t296 = (v8692 + v8616)
  t297 = (v8732 + v8724)
  t298 = (v8734 + v7025)
  t299 = extract<63:56>(v2048)
  t300 = extract<55:48>(v2048)
  t301 = extract<47:40>(v2048)
  t302 = extract<39:32>(v2048)
  t303 = extract<31:24>(v2048)
  t304 = extract<23:16>(v2048)
  t305 = extract<15:8>(v2048)
  t306 = extract<63:56>(v2050)
  t307 = extract<55:48>(v2050)
  t308 = extract<47:40>(v2050)
  t309 = extract<39:32>(v2050)
  t310 = extract<31:24>(v2050)
  t311 = extract<23:16>(v2050)
  t312 = extract<15:8>(v2050)
  t313 = extract<63:56>(v2054)
  t314 = extract<55:48>(v2054)
  t315 = extract<47:40>(v2054)
  t316 = extract<39:32>(v2054)
  t317 = extract<31:24>(v2054)
  t318 = extract<23:16>(v2054)
  t319 = extract<15:8>(v2054)
  t320 = extract<63:56>(v2058)
  t321 = extract<55:48>(v2058)
  t322 = extract<47:40>(v2058)
  t323 = extract<39:32>(v2058)
  t324 = extract<31:24>(v2058)
  t325 = extract<23:16>(v2058)
  t326 = extract<15:8>(v2058)
  t327 = extract<63:56>(v2056)
  t328 = extract<55:48>(v2056)
  t329 = extract<47:40>(v2056)
  t330 = extract<39:32>(v2056)
  t331 = extract<31:24>(v2056)
  t332 = extract<23:16>(v2056)
  t333 = extract<15:8>(v2056)
  t334 = extract<63:56>(v2051)
  t335 = extract<55:48>(v2051)
  t336 = extract<47:40>(v2051)
  t337 = extract<39:32>(v2051)
  t338 = extract<31:24>(v2051)
  t339 = extract<23:16>(v2051)
  t340 = extract<15:8>(v2051)
  t341 = extract<63:56>(v2053)
  t342 = extract<55:48>(v2053)
  t343 = extract<47:40>(v2053)
  t344 = extract<39:32>(v2053)
  t345 = extract<31:24>(v2053)
  t346 = extract<23:16>(v2053)
  t347 = extract<15:8>(v2053)
  t348 = extract<63:56>(v2055)
  t349 = extract<55:48>(v2055)
  t350 = extract<47:40>(v2055)
  t351 = extract<39:32>(v2055)
  t352 = extract<31:24>(v2055)
  t353 = extract<23:16>(v2055)
  t354 = extract<15:8>(v2055)
  t355 = extract<63:56>(v2057)
  t356 = extract<55:48>(v2057)
  t357 = extract<47:40>(v2057)
  t358 = extract<39:32>(v2057)
  t359 = extract<31:24>(v2057)
  t360 = extract<23:16>(v2057)
  t361 = extract<15:8>(v2057)
  t362 = extract<63:56>(v2403)
  t363 = extract<55:48>(v2403)
  t364 = extract<47:40>(v2403)
  t365 = extract<39:32>(v2403)
  t366 = extract<31:24>(v2403)
  t367 = extract<23:16>(v2403)
  t368 = extract<15:8>(v2403)
  t369 = extract<63:56>(v2059)
  t370 = extract<55:48>(v2059)
  t371 = extract<47:40>(v2059)
  t372 = extract<39:32>(v2059)
  t373 = extract<31:24>(v2059)
  t374 = extract<23:16>(v2059)
  t375 = extract<15:8>(v2059)
  t376 = extract<63:56>(v2049)
  t377 = extract<55:48>(v2049)
  t378 = extract<47:40>(v2049)
  t379 = extract<39:32>(v2049)
  t380 = extract<31:24>(v2049)
  t381 = extract<23:16>(v2049)
  t382 = extract<15:8>(v2049)
  t383 = extract<63:56>(v2805)
  t384 = extract<55:48>(v2805)
  t385 = extract<47:40>(v2805)
  t386 = extract<39:32>(v2805)
  t387 = extract<31:24>(v2805)
  t388 = extract<23:16>(v2805)
  t389 = extract<15:8>(v2805)
  t390 = extract<63:56>(v2977)
  t391 = extract<55:48>(v2977)
  t392 = extract<47:40>(v2977)
  t393 = extract<39:32>(v2977)
  t394 = extract<31:24>(v2977)
  t395 = extract<23:16>(v2977)
  t396 = extract<15:8>(v2977)
  t397 = extract<63:56>(v3003)
  t398 = extract<55:48>(v3003)
  t399 = extract<47:40>(v3003)
  t400 = extract<39:32>(v3003)
  t401 = extract<31:24>(v3003)
  t402 = extract<23:16>(v3003)
  t403 = extract<15:8>(v3003)
  t404 = extract<63:56>(v3029)
  t405 = extract<55:48>(v3029)
  t406 = extract<47:40>(v3029)
  t407 = extract<39:32>(v3029)
  t408 = extract<31:24>(v3029)
  t409 = extract<23:16>(v3029)
  t410 = extract<15:8>(v3029)
  t411 = extract<63:56>(v3055)
  t412 = extract<55:48>(v3055)
  t413 = extract<47:40>(v3055)
  t414 = extract<39:32>(v3055)
  t415 = extract<31:24>(v3055)
  t416 = extract<23:16>(v3055)
  t417 = extract<15:8>(v3055)
  t418 = extract<63:56>(v3068)
  t419 = extract<55:48>(v3068)
  t420 = extract<47:40>(v3068)
  t421 = extract<39:32>(v3068)
  t422 = extract<31:24>(v3068)
  t423 = extract<23:16>(v3068)
  t424 = extract<15:8>(v3068)
  t425 = extract<63:56>(v3083)
  t426 = extract<55:48>(v3083)
  t427 = extract<47:40>(v3083)
  t428 = extract<39:32>(v3083)
  t429 = extract<31:24>(v3083)
  t430 = extract<23:16>(v3083)
  t431 = extract<15:8>(v3083)
  t432 = extract<63:56>(v3081)
  t433 = extract<55:48>(v3081)
  t434 = extract<47:40>(v3081)
  t435 = extract<39:32>(v3081)
  t436 = extract<31:24>(v3081)
  t437 = extract<23:16>(v3081)
  t438 = extract<15:8>(v3081)
  t439 = extract<31:0>(v3055)
  t440 = extract<63:56>(v3322)
  t441 = extract<55:48>(v3322)
  t442 = extract<47:40>(v3322)
  t443 = extract<39:32>(v3322)
  t444 = (v3321 & 0x1fffff)
  t445 = extract<31:0>((0x1 + v3322))
  t446 = (v3347 & 0x1fffff)
  t447 = (v3321 >> 0x15)
  t448 = (v3350 - v3339)
  t449 = (extract<31:0>(v3380) << 0x15)
  t450 = (v3388 | v3350)
  t451 = extract<31:24>(v3396)
  t452 = extract<23:16>(v3396)
  t453 = extract<15:8>(v3396)
  t454 = zext<?>(v3408)
  t455 = extract<31:0>(v3527)
  t456 = extract<63:56>(v3474)
  t457 = extract<55:48>(v3474)
  t458 = extract<47:40>(v3474)
  t459 = extract<39:32>(v3474)
  t460 = extract<31:24>(v3473)
  t461 = extract<23:16>(v3473)
  t462 = extract<15:8>(v3473)
  t463 = (v3473 - 0x1)
  t464 = ((extract<7:0>(v3552) & 0x1f) - 0x1f)
  t465 = ((extract<7:0>(v3552) & 0x1f) - (v3408 & 0x1f))
  t466 = (0xc7c81667 << (zext<32>((((((v3573 == 0) ? 0x1 : 0x0) - zext<?>(v3588)) << 0x5) | (v3408 & 0x1f))) & 0x1f))
  t467 = extract<63:56>(v3634)
  t468 = extract<55:48>(v3634)
  t469 = extract<47:40>(v3634)
  t470 = extract<39:32>(v3634)
  t471 = extract<31:24>(v3633)
  t472 = extract<23:16>(v3633)
  t473 = extract<15:8>(v3633)
  t474 = extract<31:0>((v3634 + v3527))
  t475 = (v3633 & 0x3ff)
  t476 = extract<31:24>(v3676)
  t477 = extract<23:16>(v3676)
  t478 = extract<15:8>(v3676)
  t479 = extract<7:0>(v3676)
  t480 = (v3633 >> 0x5)
  t481 = ((extract<7:0>((v3634 + v3527)) & 0x1f) - (v3408 & 0x1f))
  t482 = ((extract<7:0>((v3634 + v3527)) & 0x1f) - ((extract<7:0>((v3634 + v3527)) - (extract<7:0>(v3633) & v3408)) & 0x1f))
  t483 = extract<63:56>(v5504)
  t484 = extract<55:48>(v5504)
  t485 = extract<47:40>(v5504)
  t486 = extract<39:32>(v5504)
  t487 = extract<31:24>(v5504)
  t488 = extract<23:16>(v5504)
  t489 = extract<15:8>(v5504)
  t490 = (v5650 - v5657)
  t491 = (extract<31:0>(v5669) & extract<31:0>(v5584))
  t492 = extract<63:56>(v5672)
  t493 = extract<55:48>(v5672)
  t494 = extract<47:40>(v5672)
  t495 = extract<39:32>(v5672)
  t496 = extract<31:24>(v5671)
  t497 = extract<23:16>(v5671)
  t498 = extract<15:8>(v5671)
  t499 = extract<63:56>(v6951)
  t500 = extract<55:48>(v6951)
  t501 = extract<47:40>(v6951)
  t502 = extract<39:32>(v6951)
  t503 = extract<31:24>(v6951)
  t504 = extract<23:16>(v6951)
  t505 = extract<15:8>(v6951)
  t506 = extract<63:56>(v7025)
  t507 = extract<55:48>(v7025)
  t508 = extract<47:40>(v7025)
  t509 = extract<39:32>(v7025)
  t510 = extract<31:24>(v7025)
  t511 = extract<23:16>(v7025)
  t512 = extract<15:8>(v7025)
  t513 = extract<63:56>(v7374)
  t514 = extract<55:48>(v7374)
  t515 = extract<47:40>(v7374)
  t516 = extract<39:32>(v7374)
  t517 = extract<31:24>(v7374)
  t518 = extract<23:16>(v7374)
  t519 = extract<15:8>(v7374)
  t520 = extract<63:56>(v7364)
  t521 = extract<55:48>(v7364)
  t522 = extract<47:40>(v7364)
  t523 = extract<39:32>(v7364)
  t524 = extract<31:24>(v7364)
  t525 = extract<23:16>(v7364)
  t526 = extract<15:8>(v7364)
  t527 = extract<63:56>(v7545)
  t528 = extract<55:48>(v7545)
  t529 = extract<47:40>(v7545)
  t530 = extract<39:32>(v7545)
  t531 = extract<31:24>(v7545)
  t532 = extract<23:16>(v7545)
  t533 = extract<15:8>(v7545)
  t534 = extract<63:56>(v7736)
  t535 = extract<55:48>(v7736)
  t536 = extract<47:40>(v7736)
  t537 = extract<39:32>(v7736)
  t538 = extract<31:24>(v7736)
  t539 = extract<23:16>(v7736)
  t540 = extract<15:8>(v7736)
  t541 = (v3633 >> 0x14)
  t542 = (v3633 & 0xfffff)
  t543 = (v7767 - v3676)
  t544 = (v7759 + zext<?>(v7777))
  t545 = (v7783 << 0x14)
  t546 = (v7792 | v7767)
  t547 = extract<63:56>(v8023)
  t548 = extract<55:48>(v8023)
  t549 = extract<47:40>(v8023)
  t550 = extract<39:32>(v8023)
  t551 = extract<31:24>(v8023)
  t552 = extract<23:16>(v8023)
  t553 = extract<15:8>(v8023)
  t554 = extract<63:56>(v8125)
  t555 = extract<55:48>(v8125)
  t556 = extract<47:40>(v8125)
  t557 = extract<39:32>(v8125)
  t558 = extract<31:24>(v8125)
  t559 = extract<23:16>(v8125)
  t560 = extract<15:8>(v8125)
  t561 = extract<63:56>(v8235)
  t562 = extract<55:48>(v8235)
  t563 = extract<47:40>(v8235)
  t564 = extract<39:32>(v8235)
  t565 = extract<31:24>(v8235)
  t566 = extract<23:16>(v8235)
  t567 = extract<15:8>(v8235)
  t568 = extract<63:56>(v8390)
  t569 = extract<55:48>(v8390)
  t570 = extract<47:40>(v8390)
  t571 = extract<39:32>(v8390)
  t572 = extract<31:24>(v8390)
  t573 = extract<23:16>(v8390)
  t574 = extract<15:8>(v8390)
  t575 = extract<63:56>(v8531)
  t576 = extract<55:48>(v8531)
  t577 = extract<47:40>(v8531)
  t578 = extract<39:32>(v8531)
  t579 = extract<31:24>(v8531)
  t580 = extract<23:16>(v8531)
  t581 = extract<15:8>(v8531)
  t582 = extract<7:0>(v8810)
  t583 = (0x2 * extract<7:0>(v8810))
  t584 = (0x3 * extract<7:0>(v8810))
  t585 = (0x4 * extract<7:0>(v8810))
  t586 = (0x5 * extract<7:0>(v8810))
  t587 = (0x6 * extract<7:0>(v8810))
  t588 = (0x7 * extract<7:0>(v8810))
  t589 = (0x8 * extract<7:0>(v8810))
  t590 = (0x9 * extract<7:0>(v8810))
  t591 = (0xa * extract<7:0>(v8810))
  t592 = (0xb * extract<7:0>(v8810))
  t593 = (0xc * extract<7:0>(v8810))
  t594 = (0xd * extract<7:0>(v8810))
  t595 = (0xe * extract<7:0>(v8810))
  t596 = (0xf * extract<7:0>(v8810))
  t597 = (0x10 * extract<7:0>(v8810))
  t598 = (0x11 * extract<7:0>(v8810))
  t599 = (0x12 * extract<7:0>(v8810))
  t600 = (0x13 * extract<7:0>(v8810))
  t601 = (0x14 * extract<7:0>(v8810))
  t602 = (0x15 * extract<7:0>(v8810))
  t603 = (0x16 * extract<7:0>(v8810))
  t604 = (0x17 * extract<7:0>(v8810))
  t605 = (0x18 * extract<7:0>(v8810))
  t606 = (0x19 * extract<7:0>(v8810))
  t607 = (0x1a * extract<7:0>(v8810))
  t608 = (0x1b * extract<7:0>(v8810))
  t609 = (0x1c * extract<7:0>(v8810))
  t610 = (0x1d * extract<7:0>(v8810))
  t611 = (0x1e * extract<7:0>(v8810))
  t612 = (0x1f * extract<7:0>(v8810))
  t613 = (0x20 * extract<7:0>(v8810))
  t614 = (0x21 * extract<7:0>(v8810))
  t615 = (0x22 * extract<7:0>(v8810))
  t616 = (0x23 * extract<7:0>(v8810))
  t617 = (0x24 * extract<7:0>(v8810))
  t618 = (0x25 * extract<7:0>(v8810))
  t619 = (0x26 * extract<7:0>(v8810))
  t620 = (0x27 * extract<7:0>(v8810))
  t621 = (0x28 * extract<7:0>(v8810))
  t622 = (0x29 * extract<7:0>(v8810))
  t623 = (0x2a * extract<7:0>(v8810))
  t624 = (0x2b * extract<7:0>(v8810))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x142653428: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141705112: mov rbp, rsp
    rbp = v2770;

    // 0x14170511c: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x141705127: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x141705133: mov r9, qword ptr [r12 + 0xa8]
    r9 = v2315;

    // 0x14170513b: mov rsi, qword ptr [r12 + 0x198]
    rsi = v2731;

    // 0x1417051ac: mov r15, r8
    r15 = v2887;

    // 0x1417051ba: imul rdx, rcx
    rdx = v2862;

    // 0x1417051c4: mov rcx, qword ptr [r12 + 0x30]
    rcx = v2050;

    // 0x1417051d9: mov rcx, qword ptr [r12 + 0x88]
    rcx = v2058;

    // 0x1417051e5: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2390;

    // 0x1417051f4: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v2051;

    // 0x141705203: mov r14, qword ptr [r12 + 0xf0]
    r14 = v2406;

    // 0x141705212: mov rdx, qword ptr [r12 + 0xf8]
    rdx = v2053;

    // 0x141705221: mov rcx, qword ptr [r12 + 0x120]
    rcx = v2057;

    // 0x141705230: mov rdi, qword ptr [r12 + 0x158]
    rdi = v2059;

    // 0x141705238: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2049;

    // 0x141705269: mov rdx, r11
    rdx = v3118;

    // 0x141705283: mov rdx, r9
    rdx = v2818;

    // 0x141705286: sub rdx, rdi
    rdx = t1;

    // 0x141705289: add rdx, rcx
    rdx = t2;

    // 0x141705299: sub rdx, rbx
    rdx = t3;

    // 0x1417052a6: add r10, rdx
    r10 = t4;

    // 0x1417052b7: add r10, r8
    r10 = v3196;

    // 0x1417052c1: sub rcx, rdi
    rcx = t5;

    // 0x1417052c4: mov r8, rcx
    r8 = v3238;

    // 0x1417052c7: sub r8, rbx
    r8 = t6;

    // 0x1417052d4: add rdx, r8
    rdx = t7;

    // 0x1417052e1: add r8, rdi
    r8 = t8;

    // 0x1417052e8: add r8, rbx
    r8 = t9;

    // 0x1417052eb: imul r10, r13
    r10 = v3228;

    // 0x1417052ef: mov rbx, rdx
    rbx = v3258;

    // 0x1417052f2: sub rbx, r10
    rbx = t10;

    // 0x1417052f5: imul rbx, r15
    rbx = v3301;

    // 0x1417052f9: add r10, r8
    r10 = t11;

    // 0x1417052fc: mov r15d, dword ptr [rbx + r10]
    r15 = t12;

    // 0x14170530c: mov r10d, r15d
    r10 = t12;

    // 0x14170530f: and r10d, ebx
    r10 = t13;

    // 0x141705312: lea r14d, [r15 + 1]
    r14 = t14;

    // 0x141705316: and r14d, ebx
    r14 = t15;

    // 0x141705319: imul rdx, r13
    rdx = v3258;

    // 0x14170531d: mov ebx, r15d
    rbx = t12;

    // 0x141705320: shr ebx, 0x15
    rbx = t16;

    // 0x141705326: adc bx, 0
    rbx = t17;

    // 0x14170532a: shl ebx, 0x15
    rbx = t18;

    // 0x14170532d: or ebx, r14d
    rbx = t19;

    // 0x141705341: mov r8, qword ptr [rbp - 0x10]
    r8 = v2833;

    // 0x141705359: imul r10, r13
    r10 = v3432;

    // 0x14170536d: movzx r14d, byte ptr [r8 + rdx]
    r14 = t20;

    // 0x14170537f: mov rax, rsi
    rax = v2820;

    // 0x141705382: sub rcx, rdx
    rcx = t21;

    // 0x14170538f: add r8, rcx
    r8 = t22;

    // 0x141705392: imul r8, r13
    r8 = v3497;

    // 0x141705396: add rdx, rdi
    rdx = t23;

    // 0x141705399: add rdx, r8
    rdx = t24;

    // 0x1417053a6: mov r10b, byte ptr [r8 + rdx]
    r10 = t25;

    // 0x1417053aa: mov ebx, r10d
    rbx = t26;

    // 0x1417053ad: and bl, 0x1f
    rbx = t27;

    // 0x1417053b0: mov rsi, r14
    rsi = v3474;

    // 0x1417053b7: dec r14d
    r14 = t28;

    // 0x1417053ba: and r14b, 0x1f
    r14 = t29;

    // 0x1417053c2: setne cl
    rcx = t30;

    // 0x1417053c5: mov r15d, esi
    r15 = t20;

    // 0x1417053c8: and r15b, 0x1f
    r15 = t31;

    // 0x1417053cf: sbb cl, 0
    rcx = t32;

    // 0x1417053d2: shl cl, 5
    rcx = t33;

    // 0x1417053d5: or cl, r15b
    rcx = t34;

    // 0x1417053e6: shl edi, cl
    rdi = t35;

    // 0x1417053ef: mov ecx, edi
    rcx = t35;

    // 0x1417053f1: and cl, r10b
    rcx = t36;

    // 0x1417053f4: lea r14d, [rdi + r10]
    r14 = t37;

    // 0x1417053f8: mov r15d, r14d
    r15 = t37;

    // 0x1417053fb: sub r14b, cl
    r14 = t38;

    // 0x1417053fe: mov ecx, edi
    rcx = t35;

    // 0x141705400: and ecx, 0x3ff
    rcx = t39;

    // 0x14170540c: and r15b, 0x1f
    r15 = t40;

    // 0x141705410: shr r10b, 5
    r10 = t41;

    // 0x141705414: mov ecx, edi
    rcx = t35;

    // 0x141705416: shr ecx, 5
    rcx = t42;

    // 0x141705420: mov r12d, ecx
    r12 = t42;

    // 0x141705423: and r12b, r10b
    r12 = t43;

    // 0x141705429: adc r10b, cl
    r10 = t44;

    // 0x14170542c: and r14b, 0x1f
    r14 = t45;

    // 0x141705433: sbb r10b, r12b
    r10 = t46;

    // 0x141705436: shl r10b, 5
    r10 = t47;

    // 0x14170543a: or r10b, r14b
    r10 = t48;

    // 0x14170545b: mov r15, qword ptr [rbp - 0x28]
    r15 = v3122;

    // 0x141705463: mov rdi, qword ptr [rbp - 0x20]
    rdi = v3206;

    // 0x14170546b: mov rsi, qword ptr [rbp - 0x10]
    rsi = v2833;

    // 0x141705472: sub rdx, r8
    rdx = v3823;

    // 0x141705478: add rcx, r8
    rcx = v3839;

    // 0x14170547b: mov rbx, qword ptr [rbp - 0x18]
    rbx = v2944;

    // 0x14170547f: imul rdx, rbx
    rdx = v3831;

    // 0x141705490: mov rcx, qword ptr [rdx + rcx]
    rcx = t49;

    // 0x1417054bd: sub rcx, rdx
    rcx = v3905;

    // 0x1417054c3: add r14, rdx
    r14 = v3925;

    // 0x1417054c6: imul rcx, rbx
    rcx = v3917;

    // 0x1417054da: mov r13, qword ptr [rbp - 0x98]
    r13 = v3016;

    // 0x141705500: mov rsi, r10
    rsi = v3988;

    // 0x141705509: sub rcx, rdx
    rcx = v4000;

    // 0x14170550f: add r8, rdx
    r8 = v4016;

    // 0x141705512: imul rcx, rbx
    rcx = v4008;

    // 0x141705541: sub rcx, r11
    rcx = v4082;

    // 0x141705544: imul rcx, rbx
    rcx = v4094;

    // 0x14170554b: add rdx, r11
    rdx = v4106;

    // 0x141705562: mov rdx, r15
    rdx = v3811;

    // 0x141705578: mov rbx, r10
    rbx = v3988;

    // 0x14170558b: mov r11, rdi
    r11 = v3815;

    // 0x141705592: add rdx, rsi
    rdx = v4190;

    // 0x141705595: mov r10, qword ptr [rbp - 0x38]
    r10 = v2906;

    // 0x141705599: imul rdx, r10
    rdx = v4204;

    // 0x1417055bd: mov rsi, qword ptr [rbp - 0x30]
    rsi = v2887;

    // 0x1417055c1: imul r12, rsi
    r12 = v4245;

    // 0x1417055e9: mov rdi, rax
    rdi = v3485;

    // 0x141705610: add r15, rdx
    r15 = v4325;

    // 0x14170562d: imul r15, r10
    r15 = v4337;

    // 0x14170564e: imul rcx, rsi
    rcx = v4376;

    // 0x14170566d: mov rsi, qword ptr [rbp - 0x90]
    rsi = v3042;

    // 0x141705674: mov r9, rsi
    r9 = v4452;

    // 0x1417056ba: mov rdi, r8
    rdi = v4556;

    // 0x1417056cc: add rdi, rax
    rdi = v4569;

    // 0x1417056d6: mov r10, rdx
    r10 = v4592;

    // 0x1417056dd: add r10, rdi
    r10 = v4584;

    // 0x141705744: mov rax, qword ptr [rbp - 0x90]
    rax = v3042;

    // 0x14170575e: mov r9, rcx
    r9 = v4622;

    // 0x141705778: mov r8, qword ptr [rbp - 0x78]
    r8 = v3871;

    // 0x141705832: mov rax, qword ptr [rbp - 0x98]
    rax = v3016;

    // 0x141705839: mov rsi, qword ptr [rbp - 0x60]
    rsi = v4538;

    // 0x14170585a: mov r11, qword ptr [rbp - 0x88]
    r11 = v4295;

    // 0x141705867: mov r13, qword ptr [rbp - 0x30]
    r13 = v2887;

    // 0x14170586b: imul rdx, r13
    rdx = v5185;

    // 0x141705894: add rax, rsi
    rax = v5246;

    // 0x1417058a1: mov rbx, qword ptr [rbp - 0x40]
    rbx = v3474;

    // 0x1417058a5: mov rsi, rbx
    rsi = v5268;

    // 0x1417058a8: xor rsi, rdx
    rsi = t50;

    // 0x1417058ab: imul rsi, rdx
    rsi = t51;

    // 0x1417058af: mov rcx, rsi
    rcx = v5279;

    // 0x1417058b2: shr rcx, 0x3c
    rcx = t52;

    // 0x1417058b6: mov r8, rsi
    r8 = v5279;

    // 0x1417058b9: shr r8, 0x20
    r8 = t53;

    // 0x1417058bd: shr r8, cl
    r8 = t54;

    // 0x1417058ca: mov r9, rbx
    r9 = v5268;

    // 0x1417058cd: xor r9, rdi
    r9 = t55;

    // 0x1417058d0: imul r9, rdi
    r9 = t56;

    // 0x1417058d4: mov rcx, r9
    rcx = v5319;

    // 0x1417058d7: shr rcx, 0x3c
    rcx = t57;

    // 0x1417058db: mov r10, r9
    r10 = v5319;

    // 0x1417058de: shr r10, 0x20
    r10 = t58;

    // 0x1417058e2: shr r10, cl
    r10 = t59;

    // 0x1417058e5: xor r8, rsi
    r8 = t60;

    // 0x1417058e8: imul r8, rdx
    r8 = t61;

    // 0x1417058ec: xor r10, r9
    r10 = t62;

    // 0x1417058ef: imul r10, rdi
    r10 = t63;

    // 0x1417058fd: mov rdi, rbx
    rdi = v5268;

    // 0x141705900: xor rdi, rsi
    rdi = t64;

    // 0x141705903: imul rdi, rsi
    rdi = t65;

    // 0x141705907: mov rcx, rdi
    rcx = v5381;

    // 0x14170590a: shr rcx, 0x3c
    rcx = t66;

    // 0x14170590e: mov rdx, rdi
    rdx = v5381;

    // 0x141705911: shr rdx, 0x20
    rdx = t67;

    // 0x141705915: shr rdx, cl
    rdx = t68;

    // 0x141705918: xor rdx, rdi
    rdx = t69;

    // 0x14170591b: imul rdx, rsi
    rdx = t70;

    // 0x14170591f: xor rdx, r8
    rdx = t71;

    // 0x14170592c: mov rdi, rbx
    rdi = v5268;

    // 0x14170592f: xor rdi, rsi
    rdi = t72;

    // 0x141705932: imul rdi, rsi
    rdi = t73;

    // 0x141705936: mov rcx, rdi
    rcx = v5439;

    // 0x141705939: shr rcx, 0x3c
    rcx = t74;

    // 0x14170593d: mov r9, rdi
    r9 = v5439;

    // 0x141705940: shr r9, 0x20
    r9 = t75;

    // 0x141705944: shr r9, cl
    r9 = t76;

    // 0x141705951: xor rcx, rdx
    rcx = t77;

    // 0x141705954: xor r9, rdi
    r9 = t78;

    // 0x141705957: imul r9, rsi
    r9 = t79;

    // 0x14170595b: xor r9, r8
    r9 = t80;

    // 0x141705968: xor rdi, r9
    rdi = t81;

    // 0x14170596b: xor r10, r8
    r10 = t82;

    // 0x14170597c: add rdx, r10
    rdx = t83;

    // 0x141705981: or rdi, rcx
    rdi = t84;

    // 0x14170598e: mov rdi, qword ptr [rbp - 0x10]
    rdi = v4036;

    // 0x141705992: mov rcx, qword ptr [rcx + rdi]
    rcx = v4813;

    // 0x1417059a4: mov rdi, qword ptr [rbp - 0x70]
    rdi = v4122;

    // 0x1417059a8: mov rcx, qword ptr [rcx + rdi]
    rcx = v4813;

    // 0x1417059b0: mov rcx, qword ptr [rbp - 0x50]
    rcx = v4479;

    // 0x1417059b8: sete sil
    rsi = t85;

    // 0x1417059c6: mov r10, rbx
    r10 = v5268;

    // 0x1417059c9: xor r10, rdi
    r10 = t86;

    // 0x1417059cc: imul r10, rdi
    r10 = t87;

    // 0x1417059d0: mov rcx, r10
    rcx = v5597;

    // 0x1417059d3: shr rcx, 0x3c
    rcx = t88;

    // 0x1417059d7: mov r9, r10
    r9 = v5597;

    // 0x1417059da: shr r9, 0x20
    r9 = t89;

    // 0x1417059de: shr r9, cl
    r9 = t90;

    // 0x1417059e1: mov rcx, qword ptr [rbp - 0x58]
    rcx = v4521;

    // 0x1417059e9: xor r9, r10
    r9 = t91;

    // 0x1417059ec: imul r9, rdi
    r9 = t92;

    // 0x1417059f0: xor r9, r8
    r9 = t93;

    // 0x141705a05: sete al
    rax = t94;

    // 0x141705a08: and eax, esi
    rax = t95;

    // 0x141705a0e: imul rdx, rax
    rdx = t96;

    // 0x141705a15: mov r10, qword ptr [rbp - 0x38]
    r10 = v2906;

    // 0x141705a2a: sub rbx, rdx
    rbx = t97;

    // 0x141705a2d: imul rbx, rax
    rbx = v5718;

    // 0x141705a31: add rbx, rdx
    rbx = t98;

    // 0x141705a3e: mov r9, qword ptr [rbp - 0x68]
    r9 = v3081;

    // 0x141705a42: mov rdx, r9
    rdx = v5740;

    // 0x141705a45: xor rdx, rax
    rdx = t99;

    // 0x141705a48: imul rdx, rax
    rdx = t100;

    // 0x141705a4c: mov rcx, rdx
    rcx = v5751;

    // 0x141705a4f: shr rcx, 0x3c
    rcx = t101;

    // 0x141705a53: mov rsi, rdx
    rsi = v5751;

    // 0x141705a56: shr rsi, 0x20
    rsi = t102;

    // 0x141705a5a: shr rsi, cl
    rsi = t103;

    // 0x141705a61: xor rsi, rdx
    rsi = t104;

    // 0x141705a64: imul rsi, rax
    rsi = t105;

    // 0x141705a72: mov rdi, r9
    rdi = v5740;

    // 0x141705a75: xor rdi, rdx
    rdi = t106;

    // 0x141705a78: imul rdi, rdx
    rdi = t107;

    // 0x141705a7c: mov rcx, rdi
    rcx = v5809;

    // 0x141705a7f: shr rcx, 0x3c
    rcx = t108;

    // 0x141705a83: mov rax, rdi
    rax = v5809;

    // 0x141705a86: shr rax, 0x20
    rax = t109;

    // 0x141705a8a: shr rax, cl
    rax = t110;

    // 0x141705a8d: xor rax, rdi
    rax = t111;

    // 0x141705a90: imul rax, rdx
    rax = t112;

    // 0x141705a94: xor rsi, rax
    rsi = t113;

    // 0x141705aa1: xor rdx, rsi
    rdx = t114;

    // 0x141705aae: mov rdi, r9
    rdi = v5740;

    // 0x141705ab1: xor rdi, rsi
    rdi = t115;

    // 0x141705ab4: imul rdi, rsi
    rdi = t116;

    // 0x141705ab8: mov rcx, rdi
    rcx = v5876;

    // 0x141705abb: shr rcx, 0x3c
    rcx = t117;

    // 0x141705abf: mov r8, rdi
    r8 = v5876;

    // 0x141705ac2: shr r8, 0x20
    r8 = t118;

    // 0x141705ac6: shr r8, cl
    r8 = t119;

    // 0x141705ac9: xor r8, rdi
    r8 = t120;

    // 0x141705acc: imul r8, rsi
    r8 = t121;

    // 0x141705ad0: xor r8, rax
    r8 = t122;

    // 0x141705add: xor rsi, r8
    rsi = t123;

    // 0x141705aea: mov r8, r9
    r8 = v5740;

    // 0x141705aed: xor r8, rdi
    r8 = t124;

    // 0x141705af0: imul r8, rdi
    r8 = t125;

    // 0x141705af4: mov rcx, r8
    rcx = v5943;

    // 0x141705af7: mov r9, r8
    r9 = v5943;

    // 0x141705afa: shr rcx, 0x3c
    rcx = t126;

    // 0x141705afe: shr r8, 0x20
    r8 = t127;

    // 0x141705b02: shr r8, cl
    r8 = t128;

    // 0x141705b05: or rsi, rdx
    rsi = t129;

    // 0x141705b08: xor r8, r9
    r8 = t130;

    // 0x141705b0b: imul r8, rdi
    r8 = t131;

    // 0x141705b0f: xor r8, rax
    r8 = t132;

    // 0x141705b1c: xor rax, r8
    rax = t133;

    // 0x141705b21: or rax, rsi
    rax = t134;

    // 0x141705b24: setne cl
    rcx = t135;

    // 0x141705b2d: mov r10, rax
    r10 = v6024;

    // 0x141705b3e: mov r9, r14
    r9 = v5582;

    // 0x141705b41: mov rax, r14
    rax = v5582;

    // 0x141705b44: xor rax, rsi
    rax = v6044;

    // 0x141705b4b: mov rcx, rax
    rcx = v6057;

    // 0x141705b52: mov rdx, rax
    rdx = v6057;

    // 0x141705b69: mov r8, r14
    r8 = v5582;

    // 0x141705b6c: xor r8, rdi
    r8 = v6093;

    // 0x141705b73: mov rcx, r8
    rcx = v6104;

    // 0x141705b7a: mov rax, r8
    rax = v6104;

    // 0x141705b9c: mov rdi, r14
    rdi = v5582;

    // 0x141705b9f: xor rdi, rsi
    rdi = v6155;

    // 0x141705ba6: mov rcx, rdi
    rcx = v6166;

    // 0x141705bad: mov r8, rdi
    r8 = v6166;

    // 0x141705be5: sub r15, rbx
    r15 = t136;

    // 0x141705bec: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v2792;

    // 0x141705bf3: lea r14, [rbx + rsi]
    r14 = t137;

    // 0x141705bf7: add r14, r15
    r14 = v6247;

    // 0x141705bfd: mov r8, r13
    r8 = v5212;

    // 0x141705c03: lea rsi, [rbx + r15]
    rsi = v5730;

    // 0x141705c11: sub r12, rsi
    r12 = t138;

    // 0x141705c14: neg rsi
    rsi = t139;

    // 0x141705c1f: imul r12, rdi
    r12 = v6272;

    // 0x141705c36: mov r8, r9
    r8 = v6046;

    // 0x141705c39: mov r10, r9
    r10 = v6046;

    // 0x141705c40: xor r8, rdi
    r8 = v6321;

    // 0x141705c47: mov rcx, r8
    rcx = v6345;

    // 0x141705c4e: mov r9, r8
    r9 = v6345;

    // 0x141705c7d: mov r8, rdi
    r8 = v6408;

    // 0x141705c91: mov r9, r10
    r9 = v6325;

    // 0x141705c94: xor r9, rdx
    r9 = v6428;

    // 0x141705c9b: mov rcx, r9
    rcx = v6439;

    // 0x141705ca2: mov rdi, r9
    rdi = v6439;

    // 0x141705cba: mov rax, rdi
    rax = v6479;

    // 0x141705cbd: sub rax, rbx
    rax = t140;

    // 0x141705cc0: sub rax, r15
    rax = v6499;

    // 0x141705cc3: sub rax, r12
    rax = t141;

    // 0x141705cd0: add r13, rax
    r13 = t142;

    // 0x141705cd7: lea rax, [r12 + r13]
    rax = v6301;

    // 0x141705cdb: add r14, rax
    r14 = t143;

    // 0x141705cde: sub rsi, rax
    rsi = t144;

    // 0x141705ceb: add rdi, rsi
    rdi = t145;

    // 0x141705cf8: mov r10, qword ptr [rbp - 0x48]
    r10 = v3003;

    // 0x141705cfc: mov r9, r10
    r9 = v6567;

    // 0x141705cff: xor r9, rsi
    r9 = t146;

    // 0x141705d02: imul r9, rsi
    r9 = t147;

    // 0x141705d06: mov rcx, r9
    rcx = v6578;

    // 0x141705d09: shr rcx, 0x3c
    rcx = t148;

    // 0x141705d0d: mov rdx, r9
    rdx = v6578;

    // 0x141705d10: shr rdx, 0x20
    rdx = t149;

    // 0x141705d14: shr rdx, cl
    rdx = t150;

    // 0x141705d17: xor rdx, r9
    rdx = t151;

    // 0x141705d24: mov rax, r10
    rax = v6567;

    // 0x141705d27: xor rax, r11
    rax = t152;

    // 0x141705d2a: imul rax, r11
    rax = t153;

    // 0x141705d2e: mov rcx, rax
    rcx = v6625;

    // 0x141705d31: shr rcx, 0x3c
    rcx = t154;

    // 0x141705d35: mov r9, rax
    r9 = v6625;

    // 0x141705d38: shr r9, 0x20
    r9 = t155;

    // 0x141705d3c: shr r9, cl
    r9 = t156;

    // 0x141705d3f: imul rdx, rsi
    rdx = t157;

    // 0x141705d43: xor r9, rax
    r9 = t158;

    // 0x141705d46: imul r9, r11
    r9 = t159;

    // 0x141705d4a: xor r9, rdx
    r9 = t160;

    // 0x141705d57: mov rsi, r10
    rsi = v6567;

    // 0x141705d5a: xor rsi, rax
    rsi = t161;

    // 0x141705d5d: imul rsi, rax
    rsi = t162;

    // 0x141705d61: mov rcx, rsi
    rcx = v6687;

    // 0x141705d64: shr rcx, 0x3c
    rcx = t163;

    // 0x141705d68: mov r11, rsi
    r11 = v6687;

    // 0x141705d6b: shr r11, 0x20
    r11 = t164;

    // 0x141705d6f: shr r11, cl
    r11 = t165;

    // 0x141705d7c: xor rcx, r9
    rcx = t166;

    // 0x141705d7f: xor r11, rsi
    r11 = t167;

    // 0x141705d82: imul r11, rax
    r11 = t168;

    // 0x141705d86: xor r11, rdx
    r11 = t169;

    // 0x141705d93: xor rsi, r11
    rsi = t170;

    // 0x141705d96: or rsi, rcx
    rsi = t171;

    // 0x141705da3: mov r9, r10
    r9 = v6567;

    // 0x141705da6: xor r9, rax
    r9 = t172;

    // 0x141705da9: imul r9, rax
    r9 = t173;

    // 0x141705dad: mov rcx, r9
    rcx = v6770;

    // 0x141705db0: shr rcx, 0x3c
    rcx = t174;

    // 0x141705db4: mov r11, r9
    r11 = v6770;

    // 0x141705db7: shr r11, 0x20
    r11 = t175;

    // 0x141705dbb: shr r11, cl
    r11 = t176;

    // 0x141705dbe: xor r11, r9
    r11 = t177;

    // 0x141705dc1: imul r11, rax
    r11 = t178;

    // 0x141705dc5: xor r11, rdx
    r11 = t179;

    // 0x141705dd2: xor rax, r11
    rax = t180;

    // 0x141705dd5: mov r8, qword ptr [rbp - 0x18]
    r8 = v4284;

    // 0x141705ddc: mov r9, qword ptr [rbp - 0x88]
    r9 = v4295;

    // 0x141705df1: add r14, rdi
    r14 = v6539;

    // 0x141705df6: or rax, rsi
    rax = t181;

    // 0x141705df9: sete cl
    rcx = t182;

    // 0x141705dfc: mov rsi, rcx
    rsi = v6878;

    // 0x141705e09: mov r11, r10
    r11 = v6567;

    // 0x141705e0c: xor r11, rax
    r11 = t183;

    // 0x141705e0f: imul r11, rax
    r11 = t184;

    // 0x141705e13: mov rcx, r11
    rcx = v6893;

    // 0x141705e16: shr rcx, 0x3c
    rcx = t185;

    // 0x141705e1a: mov r10, r11
    r10 = v6893;

    // 0x141705e1d: shr r10, 0x20
    r10 = t186;

    // 0x141705e21: shr r10, cl
    r10 = t187;

    // 0x141705e2b: xor r10, r11
    r10 = t188;

    // 0x141705e2e: imul r10, rax
    r10 = t189;

    // 0x141705e32: xor r10, rdx
    r10 = t190;

    // 0x141705e39: mov rax, r10
    rax = v6951;

    // 0x141705e3c: sub rax, rbx
    rax = t191;

    // 0x141705e3f: sub rax, r15
    rax = v6971;

    // 0x141705e42: sub rax, r12
    rax = t192;

    // 0x141705e45: sub rax, r13
    rax = v6987;

    // 0x141705e48: sub rax, rdi
    rax = v6995;

    // 0x141705e55: add rcx, rax
    rcx = t193;

    // 0x141705e5c: add rcx, r14
    rcx = v6856;

    // 0x141705e6d: mov rdi, qword ptr [rbp - 0xc8]
    rdi = v2805;

    // 0x141705e74: imul rax, rdi
    rax = t194;

    // 0x141705e78: mov rcx, qword ptr [rbp - 0x10]
    rcx = v5672;

    // 0x141705e7c: imul rcx, rdi
    rcx = t195;

    // 0x141705e8a: imul r14, rcx
    r14 = t196;

    // 0x141705e8e: add r14, rax
    r14 = t197;

    // 0x141705e9b: imul r15, rcx
    r15 = t198;

    // 0x141705ea9: mov r12, rdi
    r12 = v7046;

    // 0x141705eac: imul r12, r13
    r12 = t199;

    // 0x141705ec3: mov rdx, qword ptr [rbp - 0x60]
    rdx = v5550;

    // 0x141705ec7: and rax, rdx
    rax = t200;

    // 0x141705eca: shr rdx, cl
    rdx = t201;

    // 0x141705ed0: imul r13, rdi
    r13 = t202;

    // 0x141705ed4: add r12, r15
    r12 = t203;

    // 0x141705ed7: add rdx, r12
    rdx = t204;

    // 0x141705eda: mov r10, qword ptr [rbp - 0x40]
    r10 = v5698;

    // 0x141705ede: imul rdx, r10
    rdx = v7140;

    // 0x141705ee2: sub r15, rdx
    r15 = t205;

    // 0x141705ee5: add r15, r13
    r15 = t206;

    // 0x141705ef2: mov rbx, qword ptr [rbp - 0x50]
    rbx = v6046;

    // 0x141705efa: add rcx, r12
    rcx = v7132;

    // 0x141705efd: lea rdi, [r12 + rbx]
    rdi = v7132;

    // 0x141705f01: add r12, qword ptr [rbp - 0xd8]
    r12 = t207;

    // 0x141705f08: mov r11, r15
    r11 = v7162;

    // 0x141705f0b: mov r13, qword ptr [rbp - 0x38]
    r13 = v6024;

    // 0x141705f13: sub rdi, rdx
    rdi = t208;

    // 0x141705f16: sub rdi, r11
    rdi = v7204;

    // 0x141705f19: mov r8, qword ptr [rbp - 0x20]
    r8 = v6288;

    // 0x141705f1d: imul rdi, r8
    rdi = v7212;

    // 0x141705f21: sub rcx, rdx
    rcx = t209;

    // 0x141705f24: sub rcx, r11
    rcx = v7226;

    // 0x141705f27: sub rcx, rdi
    rcx = t210;

    // 0x141705f2a: sub r12, rdx
    r12 = t211;

    // 0x141705f2d: sub r12, r11
    r12 = v7250;

    // 0x141705f30: sub r12, rdi
    r12 = t212;

    // 0x141705f33: add rdi, r11
    rdi = v7222;

    // 0x141705f36: add rdx, r14
    rdx = t213;

    // 0x141705f39: sub r15, rdi
    r15 = t214;

    // 0x141705f3c: add rdx, rdi
    rdx = t215;

    // 0x141705f3f: mov r14, qword ptr [rbp - 0xb8]
    r14 = v6408;

    // 0x141705f4a: sub r12, rcx
    r12 = v7266;

    // 0x141705f4d: sub r15, rcx
    r15 = v7290;

    // 0x141705f50: add rdx, rcx
    rdx = v7298;

    // 0x141705f53: mov rsi, qword ptr [rbp - 0x30]
    rsi = v6839;

    // 0x141705f5b: sub r15, r12
    r15 = v7320;

    // 0x141705f5e: add rdx, r12
    rdx = v7328;

    // 0x141705f61: mov r12, qword ptr [rbp - 0x48]
    r12 = v6922;

    // 0x141705f69: add rdx, r15
    rdx = v7350;

    // 0x141705f6c: mov r9, qword ptr [rbp - 0xc0]
    r9 = v2673;

    // 0x141705f73: mov rcx, qword ptr [rbp - 0x18]
    rcx = v7025;

    // 0x141705f88: mov r11, qword ptr [rbp - 0x80]
    r11 = v2977;

    // 0x141705f8c: mov rcx, r11
    rcx = v7400;

    // 0x141705f8f: imul rcx, rdx
    rcx = t216;

    // 0x141705f93: add rcx, rbx
    rcx = v7404;

    // 0x141705fa0: imul rdi, r11
    rdi = t217;

    // 0x141705fa7: imul rdx, r11
    rdx = t218;

    // 0x141705fab: mov rbx, r11
    rbx = v7400;

    // 0x141705fb8: imul r11, rbx
    r11 = t219;

    // 0x141705fbc: imul rcx, r10
    rcx = v7408;

    // 0x141705fc0: mov r15, r10
    r15 = v7148;

    // 0x141705fc3: add rdi, rcx
    rdi = t220;

    // 0x141705fc6: sub rdx, rcx
    rdx = t221;

    // 0x141705fc9: sub r11, rcx
    r11 = t222;

    // 0x141705fcc: mov rcx, r13
    rcx = v7198;

    // 0x141705fcf: or rcx, r8
    rcx = v7220;

    // 0x141705fd2: mov rbx, rdx
    rbx = v7455;

    // 0x141705fd5: imul rbx, rcx
    rbx = v7480;

    // 0x141705fd9: add rdi, rbx
    rdi = t223;

    // 0x141705fdc: sub r11, rbx
    r11 = t224;

    // 0x141705fdf: sub rdx, rbx
    rdx = t225;

    // 0x141705fe6: mov r10, r14
    r10 = v7306;

    // 0x141705fe9: add rdi, r11
    rdi = v7486;

    // 0x141705fec: sub rdx, r11
    rdx = v7502;

    // 0x141705fef: mov r8, r12
    r8 = v7358;

    // 0x141705ff2: or r8, rsi
    r8 = v7336;

    // 0x141705ff9: add rdx, rdi
    rdx = v7516;

    // 0x14170600a: mov r14, qword ptr [rbp - 0xe0]
    r14 = v3029;

    // 0x141706011: mov rdi, r14
    rdi = v7566;

    // 0x141706014: imul rdi, rdx
    rdi = t226;

    // 0x141706018: mov rsi, qword ptr [rbp - 0x88]
    rsi = v4295;

    // 0x141706031: add rbx, rdi
    rbx = t227;

    // 0x141706034: add rax, rbx
    rax = t228;

    // 0x141706041: imul rbx, r14
    rbx = t229;

    // 0x141706048: imul rdx, r14
    rdx = t230;

    // 0x141706056: imul rdi, r14
    rdi = t231;

    // 0x14170605a: imul rax, r15
    rax = v7608;

    // 0x14170605e: add rbx, rax
    rbx = t232;

    // 0x141706061: sub rdx, rax
    rdx = t233;

    // 0x141706064: sub rdi, rax
    rdi = t234;

    // 0x141706067: mov rax, rdx
    rax = v7651;

    // 0x14170606a: imul rax, rcx
    rax = v7667;

    // 0x14170606e: add rbx, rax
    rbx = t235;

    // 0x141706071: sub rdi, rax
    rdi = t236;

    // 0x141706074: sub rdx, rax
    rdx = t237;

    // 0x14170607b: mov r11, r10
    r11 = v7514;

    // 0x14170607e: add rbx, rdi
    rbx = v7673;

    // 0x141706081: sub rdx, rdi
    rdx = v7689;

    // 0x141706088: mov r10, r8
    r10 = v7534;

    // 0x14170608f: add rdx, rbx
    rdx = v7703;

    // 0x141706099: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v3634;

    // 0x1417060a0: mov eax, edx
    rax = t35;

    // 0x1417060a2: shr eax, 0x14
    rax = t238;

    // 0x1417060a5: and edx, 0xfffff
    rdx = t239;

    // 0x1417060b1: adc eax, 0
    rax = t240;

    // 0x1417060b4: shl eax, 0x14
    rax = t241;

    // 0x1417060b7: or eax, edx
    rax = t242;

    // 0x1417060c3: imul rdx, rax
    rdx = t243;

    // 0x1417060d1: imul rdi, rax
    rdi = t244;

    // 0x1417060d5: mov rbx, rax
    rbx = v7801;

    // 0x1417060d8: imul rbx, qword ptr [rbp - 0x10]
    rbx = t245;

    // 0x1417060e7: imul rax, rbx
    rax = t246;

    // 0x1417060eb: add rax, rdx
    rax = t247;

    // 0x1417060f8: imul rdx, rbx
    rdx = t248;

    // 0x1417060fc: add rdx, rdi
    rdx = t249;

    // 0x141706119: add rbx, rdx
    rbx = t250;

    // 0x14170611c: imul rbx, r15
    rbx = v7873;

    // 0x141706120: add rax, rbx
    rax = t251;

    // 0x141706123: mov r8, qword ptr [rbp - 0x90]
    r8 = v3042;

    // 0x14170612a: lea r14, [rdx + r8]
    r14 = v7846;

    // 0x14170612e: sub r14, rbx
    r14 = t252;

    // 0x141706131: mov rdi, r14
    rdi = v7897;

    // 0x141706138: mov r12, qword ptr [rbp - 0x28]
    r12 = v5145;

    // 0x14170613c: add r12, rdx
    r12 = t253;

    // 0x14170613f: sub r12, rbx
    r12 = t254;

    // 0x141706142: sub r12, rdi
    r12 = v7921;

    // 0x141706145: imul r12, qword ptr [rbp - 0x20]
    r12 = v7929;

    // 0x14170614a: lea r15, [rdi + r12]
    r15 = v7937;

    // 0x14170614e: add rax, r15
    rax = t255;

    // 0x141706151: sub r14, r15
    r14 = t256;

    // 0x141706162: add r15, rdx
    r15 = v7846;

    // 0x141706165: sub r15, rbx
    r15 = t257;

    // 0x141706168: sub r15, rdi
    r15 = v7973;

    // 0x14170616b: sub r15, r12
    r15 = t258;

    // 0x14170616e: mov r8, r11
    r8 = v7701;

    // 0x141706175: add rax, r14
    rax = v7943;

    // 0x141706178: sub r15, r14
    r15 = v7989;

    // 0x14170617f: add r15, rax
    r15 = v8003;

    // 0x141706193: mov rax, rsi
    rax = v7574;

    // 0x14170619e: mov r12, qword ptr [rbp - 0xf0]
    r12 = v3055;

    // 0x1417061a5: mov rdi, r12
    rdi = v8062;

    // 0x1417061a8: mov r14, qword ptr [rbp - 0xe8]
    r14 = v3322;

    // 0x1417061af: sub rdi, r14
    rdi = t259;

    // 0x1417061b8: mov rbx, rax
    rbx = v8078;

    // 0x1417061bb: mov r11, qword ptr [rbp - 0x30]
    r11 = v6839;

    // 0x1417061bf: or rbx, r11
    rbx = v8087;

    // 0x1417061c2: mov r10, qword ptr [rbp - 0x48]
    r10 = v6922;

    // 0x1417061c6: or rbx, r10
    rbx = v8096;

    // 0x1417061c9: or rbx, rcx
    rbx = v7473;

    // 0x1417061cc: or rbx, r8
    rbx = v8105;

    // 0x1417061cf: mov rsi, r8
    rsi = v7997;

    // 0x1417061d2: imul rbx, rdi
    rbx = v8068;

    // 0x1417061d6: add rbx, r14
    rbx = t260;

    // 0x1417061ee: mov r13, qword ptr [rbp - 0xf8]
    r13 = v3068;

    // 0x1417061f5: imul rbx, r13
    rbx = t261;

    // 0x1417061fd: imul rcx, r13
    rcx = v8148;

    // 0x14170620b: mov r15, rcx
    r15 = v8161;

    // 0x14170620e: imul r15, r14
    r15 = t262;

    // 0x141706212: add r15, rbx
    r15 = t263;

    // 0x141706215: imul rcx, rdi
    rcx = t264;

    // 0x141706223: imul rdi, r13
    rdi = t265;

    // 0x141706227: imul r13, r14
    r13 = t266;

    // 0x14170622b: add rdi, rcx
    rdi = t267;

    // 0x14170622e: add r13, rcx
    r13 = t268;

    // 0x141706235: add r15, rdi
    r15 = v8173;

    // 0x141706238: sub r13, rdi
    r13 = v8203;

    // 0x141706240: add r13, r15
    r13 = v8215;

    // 0x14170624a: mov rdi, qword ptr [rbp - 0x100]
    rdi = v3083;

    // 0x141706251: mov r8, qword ptr [rbp - 0x70]
    r8 = v5567;

    // 0x141706255: sub rdi, r8
    rdi = t269;

    // 0x141706258: mov r15, qword ptr [rbp - 0x38]
    r15 = v6024;

    // 0x14170625c: or rax, r15
    rax = v8266;

    // 0x141706263: add r8, rax
    r8 = v8256;

    // 0x141706266: sub rdx, r8
    rdx = t270;

    // 0x141706273: add rcx, rdx
    rcx = t271;

    // 0x141706276: mov rdx, rsi
    rdx = v8119;

    // 0x141706279: mov rbx, rsi
    rbx = v8119;

    // 0x14170627c: mov r14, qword ptr [rbp - 0x20]
    r14 = v6288;

    // 0x141706280: or rdx, r14
    rdx = v8309;

    // 0x141706283: imul rcx, rdx
    rcx = v8297;

    // 0x141706287: mov rdx, r12
    rdx = v8062;

    // 0x14170628a: sub rdx, r8
    rdx = t272;

    // 0x14170628d: add r8, rcx
    r8 = t273;

    // 0x141706290: sub rdx, rcx
    rdx = t274;

    // 0x141706293: add rcx, rax
    rcx = v8318;

    // 0x141706296: mov rax, rdi
    rax = v8258;

    // 0x141706299: sub rax, rcx
    rax = t275;

    // 0x1417062a0: add r8, rdx
    r8 = v8332;

    // 0x1417062a3: sub rax, rdx
    rax = v8358;

    // 0x1417062aa: add rax, r8
    rax = v8370;

    // 0x1417062be: add rcx, qword ptr [rbp - 0x78]
    rcx = t276;

    // 0x1417062c2: mov rdi, qword ptr [rbp - 0x10]
    rdi = v5672;

    // 0x1417062c6: imul rcx, rdi
    rcx = t277;

    // 0x1417062d4: sub rax, rcx
    rax = t278;

    // 0x1417062db: add rax, rcx
    rax = v8421;

    // 0x1417062de: mov rdx, qword ptr [rbp - 0x68]
    rdx = v6479;

    // 0x1417062e2: sub rdx, rax
    rdx = t279;

    // 0x1417062ef: add rcx, rdx
    rcx = t280;

    // 0x1417062f6: mov rdx, qword ptr [rbp - 0x58]
    rdx = v6951;

    // 0x1417062fa: sub rdx, rax
    rdx = t281;

    // 0x1417062fd: sub rdx, rcx
    rdx = v8473;

    // 0x141706300: mov rsi, rdx
    rsi = v8481;

    // 0x14170630d: add rdx, rsi
    rdx = t282;

    // 0x141706310: add rax, qword ptr [rbp - 0xb0]
    rax = t283;

    // 0x141706317: add rax, rcx
    rax = v8501;

    // 0x141706324: add rcx, rax
    rcx = t284;

    // 0x14170632b: add rcx, rdx
    rcx = v8519;

    // 0x14170633f: imul rax, rdi
    rax = t285;

    // 0x14170634d: imul rdx, rdi
    rdx = t286;

    // 0x14170635b: add rcx, rdx
    rcx = t287;

    // 0x14170635e: imul rcx, qword ptr [rbp - 0x40]
    rcx = v8564;

    // 0x141706363: sub rdx, rcx
    rdx = t288;

    // 0x141706370: add rsi, rdx
    rsi = t289;

    // 0x141706377: sub rdx, rsi
    rdx = v8576;

    // 0x141706384: add r8, rdx
    r8 = t290;

    // 0x141706387: imul r8, r14
    r8 = v8608;

    // 0x14170638b: sub rdx, r8
    rdx = t291;

    // 0x141706392: sub rdx, rbx
    rdx = v8620;

    // 0x14170639f: add rdi, rdx
    rdi = t292;

    // 0x1417063a6: sub rdx, rdi
    rdx = v8632;

    // 0x1417063b3: add r11, rdx
    r11 = t293;

    // 0x1417063ba: add rax, qword ptr [rbp - 0x98]
    rax = t294;

    // 0x1417063c1: add rax, rcx
    rax = t295;

    // 0x1417063c4: add rax, rsi
    rax = v8684;

    // 0x1417063c7: add rax, r8
    rax = t296;

    // 0x1417063ca: add rax, rbx
    rax = v8700;

    // 0x1417063cd: add rax, rdi
    rax = v8708;

    // 0x1417063d0: add rax, r11
    rax = v8716;

    // 0x1417063dd: add rcx, rax
    rcx = t297;

    // 0x1417063e0: add rcx, qword ptr [rbp - 0x18]
    rcx = t298;

    // 0x1417063e4: mov r12, r9
    r12 = v7372;

    // 0x1417063ee: pop rbp
    rbp = v2057;

    // 0x1403d5699: mov rsp, r12
    rsp = v8750;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7364;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7545;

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
    r9 = v7736;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v8023;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v8125;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v8235;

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
    rdx = v8390;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1403d56a9: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t299;
    *(uint8_t*)0x7fff001fee4e = t300;
    *(uint8_t*)0x7fff001fee4d = t301;
    *(uint8_t*)0x7fff001fee4c = t302;
    *(uint8_t*)0x7fff001fee4b = t303;
    *(uint8_t*)0x7fff001fee4a = t304;
    *(uint8_t*)0x7fff001fee49 = t305;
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
    *(uint8_t*)0x7fff001fee77 = t306;
    *(uint8_t*)0x7fff001fee76 = t307;
    *(uint8_t*)0x7fff001fee75 = t308;
    *(uint8_t*)0x7fff001fee74 = t309;
    *(uint8_t*)0x7fff001fee73 = t310;
    *(uint8_t*)0x7fff001fee72 = t311;
    *(uint8_t*)0x7fff001fee71 = t312;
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
    *(uint8_t*)0x7fff001fee97 = t313;
    *(uint8_t*)0x7fff001fee96 = t314;
    *(uint8_t*)0x7fff001fee95 = t315;
    *(uint8_t*)0x7fff001fee94 = t316;
    *(uint8_t*)0x7fff001fee93 = t317;
    *(uint8_t*)0x7fff001fee92 = t318;
    *(uint8_t*)0x7fff001fee91 = t319;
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
    *(uint8_t*)0x7fff001feecf = t320;
    *(uint8_t*)0x7fff001feece = t321;
    *(uint8_t*)0x7fff001feecd = t322;
    *(uint8_t*)0x7fff001feecc = t323;
    *(uint8_t*)0x7fff001feecb = t324;
    *(uint8_t*)0x7fff001feeca = t325;
    *(uint8_t*)0x7fff001feec9 = t326;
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
    *(uint8_t*)0x7fff001fee27 = t327;
    *(uint8_t*)0x7fff001fee26 = t328;
    *(uint8_t*)0x7fff001fee25 = t329;
    *(uint8_t*)0x7fff001fee24 = t330;
    *(uint8_t*)0x7fff001fee23 = t331;
    *(uint8_t*)0x7fff001fee22 = t332;
    *(uint8_t*)0x7fff001fee21 = t333;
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
    *(uint8_t*)0x7fff001fef2f = t334;
    *(uint8_t*)0x7fff001fef2e = t335;
    *(uint8_t*)0x7fff001fef2d = t336;
    *(uint8_t*)0x7fff001fef2c = t337;
    *(uint8_t*)0x7fff001fef2b = t338;
    *(uint8_t*)0x7fff001fef2a = t339;
    *(uint8_t*)0x7fff001fef29 = t340;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t341;
    *(uint8_t*)0x7fff001fef3e = t342;
    *(uint8_t*)0x7fff001fef3d = t343;
    *(uint8_t*)0x7fff001fef3c = t344;
    *(uint8_t*)0x7fff001fef3b = t345;
    *(uint8_t*)0x7fff001fef3a = t346;
    *(uint8_t*)0x7fff001fef39 = t347;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t348;
    *(uint8_t*)0x7fff001fef46 = t349;
    *(uint8_t*)0x7fff001fef45 = t350;
    *(uint8_t*)0x7fff001fef44 = t351;
    *(uint8_t*)0x7fff001fef43 = t352;
    *(uint8_t*)0x7fff001fef42 = t353;
    *(uint8_t*)0x7fff001fef41 = t354;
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
    *(uint8_t*)0x7fff001fef67 = t355;
    *(uint8_t*)0x7fff001fef66 = t356;
    *(uint8_t*)0x7fff001fef65 = t357;
    *(uint8_t*)0x7fff001fef64 = t358;
    *(uint8_t*)0x7fff001fef63 = t359;
    *(uint8_t*)0x7fff001fef62 = t360;
    *(uint8_t*)0x7fff001fef61 = t361;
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
    *(uint8_t*)0x7fff001fef97 = t362;
    *(uint8_t*)0x7fff001fef96 = t363;
    *(uint8_t*)0x7fff001fef95 = t364;
    *(uint8_t*)0x7fff001fef94 = t365;
    *(uint8_t*)0x7fff001fef93 = t366;
    *(uint8_t*)0x7fff001fef92 = t367;
    *(uint8_t*)0x7fff001fef91 = t368;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t369;
    *(uint8_t*)0x7fff001fef9e = t370;
    *(uint8_t*)0x7fff001fef9d = t371;
    *(uint8_t*)0x7fff001fef9c = t372;
    *(uint8_t*)0x7fff001fef9b = t373;
    *(uint8_t*)0x7fff001fef9a = t374;
    *(uint8_t*)0x7fff001fef99 = t375;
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
    *(uint8_t*)0x7fff001fefb7 = t376;
    *(uint8_t*)0x7fff001fefb6 = t377;
    *(uint8_t*)0x7fff001fefb5 = t378;
    *(uint8_t*)0x7fff001fefb4 = t379;
    *(uint8_t*)0x7fff001fefb3 = t380;
    *(uint8_t*)0x7fff001fefb2 = t381;
    *(uint8_t*)0x7fff001fefb1 = t382;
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

    // 0x1404402dc: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x142653439: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14265344a: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141705111: push rbp
    *(uint8_t*)0x7fff001fee37 = t355;
    *(uint8_t*)0x7fff001fee36 = t356;
    *(uint8_t*)0x7fff001fee35 = t357;
    *(uint8_t*)0x7fff001fee34 = t358;
    *(uint8_t*)0x7fff001fee33 = t359;
    *(uint8_t*)0x7fff001fee32 = t360;
    *(uint8_t*)0x7fff001fee31 = t361;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141705120: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0x78;
    *(uint8_t*)0x7fff001fed86 = 0x70;
    *(uint8_t*)0x7fff001fed85 = 0x1a;
    *(uint8_t*)0x7fff001fed84 = 0xc1;
    *(uint8_t*)0x7fff001fed83 = 0xc3;
    *(uint8_t*)0x7fff001fed82 = 0x47;
    *(uint8_t*)0x7fff001fed81 = 0xf7;
    *(uint64_t*)0x7fff001fed80 = v2792;

    // 0x14170512c: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = t383;
    *(uint8_t*)0x7fff001fed6e = t384;
    *(uint8_t*)0x7fff001fed6d = t385;
    *(uint8_t*)0x7fff001fed6c = t386;
    *(uint8_t*)0x7fff001fed6b = t387;
    *(uint8_t*)0x7fff001fed6a = t388;
    *(uint8_t*)0x7fff001fed69 = t389;
    *(uint64_t*)0x7fff001fed68 = v2805;

    // 0x14170515a: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v2833;

    // 0x14170517b: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0x1081a16b5bc17f44;

    // 0x14170518f: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0xaaa891fb407625f8;

    // 0x1417051a0: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0xaaa891fb407625f7;

    // 0x1417051a6: mov byte ptr [rbp - 1], cl
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x1417051af: mov qword ptr [rbp - 0x30], r8
    *(uint64_t*)0x7fff001fee00 = v2887;

    // 0x1417051b6: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v2944;

    // 0x1417051c9: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t390;
    *(uint8_t*)0x7fff001fedb6 = t391;
    *(uint8_t*)0x7fff001fedb5 = t392;
    *(uint8_t*)0x7fff001fedb4 = t393;
    *(uint8_t*)0x7fff001fedb3 = t394;
    *(uint8_t*)0x7fff001fedb2 = t395;
    *(uint8_t*)0x7fff001fedb1 = t396;
    *(uint64_t*)0x7fff001fedb0 = v2977;

    // 0x1417051d2: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x60;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x4;
    *(uint64_t*)0x7fff001fed58 = v2990;

    // 0x1417051e1: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t397;
    *(uint8_t*)0x7fff001fedee = t398;
    *(uint8_t*)0x7fff001feded = t399;
    *(uint8_t*)0x7fff001fedec = t400;
    *(uint8_t*)0x7fff001fedeb = t401;
    *(uint8_t*)0x7fff001fedea = t402;
    *(uint8_t*)0x7fff001fede9 = t403;
    *(uint64_t*)0x7fff001fede8 = v3003;

    // 0x1417051ed: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x1;
    *(uint8_t*)0x7fff001fed9b = 0x40;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x3d;
    *(uint64_t*)0x7fff001fed98 = v3016;

    // 0x1417051fc: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = t404;
    *(uint8_t*)0x7fff001fed56 = t405;
    *(uint8_t*)0x7fff001fed55 = t406;
    *(uint8_t*)0x7fff001fed54 = t407;
    *(uint8_t*)0x7fff001fed53 = t408;
    *(uint8_t*)0x7fff001fed52 = t409;
    *(uint8_t*)0x7fff001fed51 = t410;
    *(uint64_t*)0x7fff001fed50 = v3029;

    // 0x14170520b: mov qword ptr [rbp - 0x90], r14
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v3042;

    // 0x14170521a: mov qword ptr [rbp - 0xf0], rdx
    *(uint8_t*)0x7fff001fed47 = t411;
    *(uint8_t*)0x7fff001fed46 = t412;
    *(uint8_t*)0x7fff001fed45 = t413;
    *(uint8_t*)0x7fff001fed44 = t414;
    *(uint8_t*)0x7fff001fed43 = t415;
    *(uint8_t*)0x7fff001fed42 = t416;
    *(uint8_t*)0x7fff001fed41 = t417;
    *(uint64_t*)0x7fff001fed40 = v3055;

    // 0x141705229: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = t418;
    *(uint8_t*)0x7fff001fed3e = t419;
    *(uint8_t*)0x7fff001fed3d = t420;
    *(uint8_t*)0x7fff001fed3c = t421;
    *(uint8_t*)0x7fff001fed3b = t422;
    *(uint8_t*)0x7fff001fed3a = t423;
    *(uint8_t*)0x7fff001fed39 = t424;
    *(uint64_t*)0x7fff001fed38 = v3068;

    // 0x141705240: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = t425;
    *(uint8_t*)0x7fff001fed36 = t426;
    *(uint8_t*)0x7fff001fed35 = t427;
    *(uint8_t*)0x7fff001fed34 = t428;
    *(uint8_t*)0x7fff001fed33 = t429;
    *(uint8_t*)0x7fff001fed32 = t430;
    *(uint8_t*)0x7fff001fed31 = t431;
    *(uint64_t*)0x7fff001fed30 = v3083;

    // 0x141705251: mov qword ptr [rcx + rax], rdx
    *(uint8_t*)0x7fff001fed97 = t411;
    *(uint8_t*)0x7fff001fed96 = t412;
    *(uint8_t*)0x7fff001fed95 = t413;
    *(uint8_t*)0x7fff001fed94 = t414;
    *(uint8_t*)0x7fff001fed93 = t415;
    *(uint8_t*)0x7fff001fed92 = t416;
    *(uint8_t*)0x7fff001fed91 = t417;
    *(uint64_t*)0x7fff001fed90 = v3055;

    // 0x14170526f: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v3122;

    // 0x1417052af: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v3206;

    // 0x1417052e4: mov qword ptr [rbp - 0x68], rdi
    *(uint8_t*)0x7fff001fedcf = t432;
    *(uint8_t*)0x7fff001fedce = t433;
    *(uint8_t*)0x7fff001fedcd = t434;
    *(uint8_t*)0x7fff001fedcc = t435;
    *(uint8_t*)0x7fff001fedcb = t436;
    *(uint8_t*)0x7fff001fedca = t437;
    *(uint8_t*)0x7fff001fedc9 = t438;
    *(uint64_t*)0x7fff001fedc8 = v3081;

    // 0x1417052fc: mov r15d, dword ptr [rbx + r10]
    *(bytes<0>*)<sym> = t439;

    // 0x141705300: mov qword ptr [rbp - 0xe8], r15
    *(uint8_t*)0x7fff001fed4f = t440;
    *(uint8_t*)0x7fff001fed4e = t441;
    *(uint8_t*)0x7fff001fed4d = t442;
    *(uint8_t*)0x7fff001fed4c = t443;
    *(uint8_t*)0x7fff001fed4b = t415;
    *(uint8_t*)0x7fff001fed4a = t416;
    *(uint8_t*)0x7fff001fed49 = t417;
    *(uint64_t*)0x7fff001fed48 = v3322;

    // 0x14170530f: and r10d, ebx
    *(bytes<0>*)<sym> = t444;

    // 0x141705312: lea r14d, [r15 + 1]
    *(bytes<0>*)<sym> = t445;

    // 0x141705316: and r14d, ebx
    *(bytes<0>*)<sym> = t446;

    // 0x141705320: shr ebx, 0x15
    *(bytes<0>*)<sym> = t447;

    // 0x141705323: cmp r14d, r10d
    *(bytes<0>*)<sym> = t448;

    // 0x14170532a: shl ebx, 0x15
    *(bytes<0>*)<sym> = t449;

    // 0x14170532d: or ebx, r14d
    *(bytes<0>*)<sym> = t450;

    // 0x141705330: mov dword ptr [rdx + r8], ebx
    *(uint8_t*)0x7fff001fed93 = t451;
    *(uint8_t*)0x7fff001fed92 = t452;
    *(uint8_t*)0x7fff001fed91 = t453;
    *(uint32_t*)0x7fff001fed90 = v3396;

    // 0x141705355: mov qword ptr [rbp - 0x38], r13
    *(uint64_t*)0x7fff001fedf8 = v2906;

    // 0x14170536d: movzx r14d, byte ptr [r8 + rdx]
    *(bytes<0>*)<sym> = t454;

    // 0x1417053aa: mov ebx, r10d
    *(bytes<0>*)<sym> = t455;

    // 0x1417053b3: mov qword ptr [rbp - 0x40], r14
    *(uint8_t*)0x7fff001fedf7 = t456;
    *(uint8_t*)0x7fff001fedf6 = t457;
    *(uint8_t*)0x7fff001fedf5 = t458;
    *(uint8_t*)0x7fff001fedf4 = t459;
    *(uint8_t*)0x7fff001fedf3 = t460;
    *(uint8_t*)0x7fff001fedf2 = t461;
    *(uint8_t*)0x7fff001fedf1 = t462;
    *(uint64_t*)0x7fff001fedf0 = v3474;

    // 0x1417053b7: dec r14d
    *(bytes<0>*)<sym> = t463;

    // 0x1417053be: cmp r14b, 0x1f
    *(bytes<0>*)<sym> = t464;

    // 0x1417053cc: cmp r14b, r15b
    *(bytes<0>*)<sym> = t465;

    // 0x1417053e6: shl edi, cl
    *(bytes<0>*)<sym> = t466;

    // 0x1417053e8: mov qword ptr [rbp - 0xd0], rdi
    *(uint8_t*)0x7fff001fed67 = t467;
    *(uint8_t*)0x7fff001fed66 = t468;
    *(uint8_t*)0x7fff001fed65 = t469;
    *(uint8_t*)0x7fff001fed64 = t470;
    *(uint8_t*)0x7fff001fed63 = t471;
    *(uint8_t*)0x7fff001fed62 = t472;
    *(uint8_t*)0x7fff001fed61 = t473;
    *(uint64_t*)0x7fff001fed60 = v3634;

    // 0x1417053f4: lea r14d, [rdi + r10]
    *(bytes<0>*)<sym> = t474;

    // 0x141705400: and ecx, 0x3ff
    *(bytes<0>*)<sym> = t475;

    // 0x141705406: mov dword ptr [rbp - 0xa4], ecx
    *(uint8_t*)0x7fff001fed8f = t476;
    *(uint8_t*)0x7fff001fed8e = t477;
    *(uint8_t*)0x7fff001fed8d = t478;
    *(uint8_t*)0x7fff001fed8c = t479;
    *(uint32_t*)0x7fff001fed8c = v3676;

    // 0x141705416: shr ecx, 5
    *(bytes<0>*)<sym> = t480;

    // 0x141705419: mov qword ptr [rbp - 0xc0], r12
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x7f;
    *(uint8_t*)0x7fff001fed74 = 0xff;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x1f;
    *(uint8_t*)0x7fff001fed71 = 0xee;
    *(uint64_t*)0x7fff001fed70 = v2673;

    // 0x141705426: cmp r15b, bl
    *(bytes<0>*)<sym> = t481;

    // 0x141705430: cmp r15b, r14b
    *(bytes<0>*)<sym> = t482;

    // 0x141705494: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = v3099;
    *(uint8_t*)0x7fff001fedbe = v3100;
    *(uint8_t*)0x7fff001fedbd = v3101;
    *(uint8_t*)0x7fff001fedbc = v3102;
    *(uint8_t*)0x7fff001fedbb = v3405;
    *(uint8_t*)0x7fff001fedba = v3406;
    *(uint8_t*)0x7fff001fedb9 = v3407;
    *(uint64_t*)0x7fff001fedb8 = v3871;

    // 0x141705519: mov qword ptr [rbp - 0x10], r8
    *(uint64_t*)0x7fff001fee20 = v4036;

    // 0x141705551: mov qword ptr [rbp - 0x70], rdx
    *(uint64_t*)0x7fff001fedc0 = v4122;

    // 0x1417055d5: cmp rax, rcx
    *(bytes<0>*)<sym> = 0xd313ade03ca5229c;

    // 0x141705644: mov qword ptr [rbp - 0x88], rdi
    *(uint8_t*)0x7fff001fedaf = 0xc9;
    *(uint8_t*)0x7fff001fedae = 0x3a;
    *(uint8_t*)0x7fff001fedad = 0xae;
    *(uint8_t*)0x7fff001fedac = 0x87;
    *(uint8_t*)0x7fff001fedab = 0xad;
    *(uint8_t*)0x7fff001fedaa = 0xf9;
    *(uint8_t*)0x7fff001feda9 = 0xea;
    *(uint64_t*)0x7fff001feda8 = v4295;

    // 0x14170568b: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v4479;

    // 0x141705692: mov qword ptr [rbp - 0x18], r8
    *(uint64_t*)0x7fff001fee18 = v4284;

    // 0x14170569e: mov qword ptr [rbp - 0x58], rdx
    *(uint64_t*)0x7fff001fedd8 = v4521;

    // 0x1417056af: mov qword ptr [rbp - 0x60], rax
    *(uint64_t*)0x7fff001fedd0 = v4538;

    // 0x1417056c8: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v4569;

    // 0x14170571e: cmp eax, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141705727: cmp r13d, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x141705767: cmp qword ptr [rbp - 0x28], rdi
    *(bytes<0>*)<sym> = v4569;

    // 0x14170577c: mov qword ptr [rsi + r14], r8
    *(uint8_t*)0x7fff001fed97 = v3099;
    *(uint8_t*)0x7fff001fed96 = v3100;
    *(uint8_t*)0x7fff001fed95 = v3101;
    *(uint8_t*)0x7fff001fed94 = v3102;
    *(uint8_t*)0x7fff001fed93 = v3405;
    *(uint8_t*)0x7fff001fed92 = v3406;
    *(uint8_t*)0x7fff001fed91 = v3407;
    *(uint64_t*)0x7fff001fed90 = v4813;

    // 0x141705780: cmp rcx, rdi
    *(bytes<0>*)<sym> = v4622;

    // 0x1417057d5: test r9d, 0x7ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1417057eb: cmp r9d, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1417057f7: cmp edi, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1417057ff: test ecx, 0x7ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14170582e: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0xd2;
    *(uint8_t*)0x7fff001fee0e = 0x39;
    *(uint8_t*)0x7fff001fee0d = 0x8a;
    *(uint8_t*)0x7fff001fee0c = 0x20;
    *(uint8_t*)0x7fff001fee0b = 0xef;
    *(uint8_t*)0x7fff001fee0a = 0x73;
    *(uint8_t*)0x7fff001fee09 = 0xa1;
    *(uint64_t*)0x7fff001fee08 = v5145;

    // 0x14170596e: mov qword ptr [rbp - 0x78], r10
    *(uint8_t*)0x7fff001fedbf = t483;
    *(uint8_t*)0x7fff001fedbe = t484;
    *(uint8_t*)0x7fff001fedbd = t485;
    *(uint8_t*)0x7fff001fedbc = t486;
    *(uint8_t*)0x7fff001fedbb = t487;
    *(uint8_t*)0x7fff001fedba = t488;
    *(uint8_t*)0x7fff001fedb9 = t489;
    *(uint64_t*)0x7fff001fedb8 = v5504;

    // 0x141705996: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = v3099;
    *(uint8_t*)0x7fff001fedd6 = v3100;
    *(uint8_t*)0x7fff001fedd5 = v3101;
    *(uint8_t*)0x7fff001fedd4 = v3102;
    *(uint8_t*)0x7fff001fedd3 = v3405;
    *(uint8_t*)0x7fff001fedd2 = v3406;
    *(uint8_t*)0x7fff001fedd1 = v3407;
    *(uint64_t*)0x7fff001fedd0 = v5550;

    // 0x1417059ac: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = v3099;
    *(uint8_t*)0x7fff001fedc6 = v3100;
    *(uint8_t*)0x7fff001fedc5 = v3101;
    *(uint8_t*)0x7fff001fedc4 = v3102;
    *(uint8_t*)0x7fff001fedc3 = v3405;
    *(uint8_t*)0x7fff001fedc2 = v3406;
    *(uint8_t*)0x7fff001fedc1 = v3407;
    *(uint64_t*)0x7fff001fedc0 = v5567;

    // 0x1417059e5: mov qword ptr [rcx + r15], rax
    *(uint8_t*)0x7fff001ff00f = 0xd2;
    *(uint8_t*)0x7fff001ff00e = 0x39;
    *(uint8_t*)0x7fff001ff00d = 0x8a;
    *(uint8_t*)0x7fff001ff00c = 0x20;
    *(uint8_t*)0x7fff001ff00b = 0xef;
    *(uint8_t*)0x7fff001ff00a = 0x73;
    *(uint8_t*)0x7fff001ff009 = 0xa1;
    *(uint64_t*)0x7fff001ff008 = v5258;

    // 0x1417059fd: cmp r9, rax
    *(bytes<0>*)<sym> = t490;

    // 0x141705a08: and eax, esi
    *(bytes<0>*)<sym> = t491;

    // 0x141705a0a: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t492;
    *(uint8_t*)0x7fff001fee26 = t493;
    *(uint8_t*)0x7fff001fee25 = t494;
    *(uint8_t*)0x7fff001fee24 = t495;
    *(uint8_t*)0x7fff001fee23 = t496;
    *(uint8_t*)0x7fff001fee22 = t497;
    *(uint8_t*)0x7fff001fee21 = t498;
    *(uint64_t*)0x7fff001fee20 = v5672;

    // 0x141705a1c: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v5698;

    // 0x141705b30: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v6024;

    // 0x141705c1b: mov qword ptr [rbp - 0x20], rdi
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v6288;

    // 0x141705c3c: mov qword ptr [rbp - 0x50], r9
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v6046;

    // 0x141705c6c: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x8242107a39df8f7;

    // 0x141705c80: mov qword ptr [rbp - 0xb8], rdi
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v6408;

    // 0x141705cb6: mov qword ptr [rbp - 0x68], rdi
    *(uint8_t*)0x7fff001fedcf = 0x46;
    *(uint8_t*)0x7fff001fedce = 0x9f;
    *(uint8_t*)0x7fff001fedcd = 0xec;
    *(uint8_t*)0x7fff001fedcc = 0x5f;
    *(uint8_t*)0x7fff001fedcb = 0x93;
    *(uint8_t*)0x7fff001fedca = 0x3a;
    *(uint8_t*)0x7fff001fedc9 = 0x14;
    *(uint64_t*)0x7fff001fedc8 = v6479;

    // 0x141705de9: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v6839;

    // 0x141705e27: mov qword ptr [rbp - 0x48], rsi
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v6922;

    // 0x141705e35: mov qword ptr [rbp - 0x58], r10
    *(uint8_t*)0x7fff001feddf = t499;
    *(uint8_t*)0x7fff001fedde = t500;
    *(uint8_t*)0x7fff001feddd = t501;
    *(uint8_t*)0x7fff001feddc = t502;
    *(uint8_t*)0x7fff001feddb = t503;
    *(uint8_t*)0x7fff001fedda = t504;
    *(uint8_t*)0x7fff001fedd9 = t505;
    *(uint64_t*)0x7fff001fedd8 = v6951;

    // 0x141705e5f: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t506;
    *(uint8_t*)0x7fff001fee1e = t507;
    *(uint8_t*)0x7fff001fee1d = t508;
    *(uint8_t*)0x7fff001fee1c = t509;
    *(uint8_t*)0x7fff001fee1b = t510;
    *(uint8_t*)0x7fff001fee1a = t511;
    *(uint8_t*)0x7fff001fee19 = t512;
    *(uint64_t*)0x7fff001fee18 = v7025;

    // 0x141705f77: mov qword ptr [r9], rcx
    *(uint8_t*)0x7fff001fee47 = t513;
    *(uint8_t*)0x7fff001fee46 = t514;
    *(uint8_t*)0x7fff001fee45 = t515;
    *(uint8_t*)0x7fff001fee44 = t516;
    *(uint8_t*)0x7fff001fee43 = t517;
    *(uint8_t*)0x7fff001fee42 = t518;
    *(uint8_t*)0x7fff001fee41 = t519;
    *(uint64_t*)0x7fff001fee40 = v7374;

    // 0x141705f7a: mov qword ptr [r9 + 8], rdx
    *(uint8_t*)0x7fff001fee4f = t520;
    *(uint8_t*)0x7fff001fee4e = t521;
    *(uint8_t*)0x7fff001fee4d = t522;
    *(uint8_t*)0x7fff001fee4c = t523;
    *(uint8_t*)0x7fff001fee4b = t524;
    *(uint8_t*)0x7fff001fee4a = t525;
    *(uint8_t*)0x7fff001fee49 = t526;
    *(uint64_t*)0x7fff001fee48 = v7364;

    // 0x141705ffc: mov qword ptr [r9 + 0x30], rdx
    *(uint8_t*)0x7fff001fee77 = t527;
    *(uint8_t*)0x7fff001fee76 = t528;
    *(uint8_t*)0x7fff001fee75 = t529;
    *(uint8_t*)0x7fff001fee74 = t530;
    *(uint8_t*)0x7fff001fee73 = t531;
    *(uint8_t*)0x7fff001fee72 = t532;
    *(uint8_t*)0x7fff001fee71 = t533;
    *(uint64_t*)0x7fff001fee70 = v7545;

    // 0x14170608b: mov qword ptr [rbp - 0x80], r8
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v7534;

    // 0x141706092: mov qword ptr [r9 + 0xe8], rdx
    *(uint8_t*)0x7fff001fef2f = t534;
    *(uint8_t*)0x7fff001fef2e = t535;
    *(uint8_t*)0x7fff001fef2d = t536;
    *(uint8_t*)0x7fff001fef2c = t537;
    *(uint8_t*)0x7fff001fef2b = t538;
    *(uint8_t*)0x7fff001fef2a = t539;
    *(uint8_t*)0x7fff001fef29 = t540;
    *(uint64_t*)0x7fff001fef28 = v7736;

    // 0x1417060a2: shr eax, 0x14
    *(bytes<0>*)<sym> = t541;

    // 0x1417060a5: and edx, 0xfffff
    *(bytes<0>*)<sym> = t542;

    // 0x1417060ab: cmp edx, dword ptr [rbp - 0xa4]
    *(bytes<0>*)<sym> = t543;

    // 0x1417060b1: adc eax, 0
    *(bytes<0>*)<sym> = t544;

    // 0x1417060b4: shl eax, 0x14
    *(bytes<0>*)<sym> = t545;

    // 0x1417060b7: or eax, edx
    *(bytes<0>*)<sym> = t546;

    // 0x141706182: mov qword ptr [r9 + 0xf0], r15
    *(uint8_t*)0x7fff001fef37 = t547;
    *(uint8_t*)0x7fff001fef36 = t548;
    *(uint8_t*)0x7fff001fef35 = t549;
    *(uint8_t*)0x7fff001fef34 = t550;
    *(uint8_t*)0x7fff001fef33 = t551;
    *(uint8_t*)0x7fff001fef32 = t552;
    *(uint8_t*)0x7fff001fef31 = t553;
    *(uint64_t*)0x7fff001fef30 = v8023;

    // 0x1417061d9: mov qword ptr [r9 + 0xf8], rbx
    *(uint8_t*)0x7fff001fef3f = t554;
    *(uint8_t*)0x7fff001fef3e = t555;
    *(uint8_t*)0x7fff001fef3d = t556;
    *(uint8_t*)0x7fff001fef3c = t557;
    *(uint8_t*)0x7fff001fef3b = t558;
    *(uint8_t*)0x7fff001fef3a = t559;
    *(uint8_t*)0x7fff001fef39 = t560;
    *(uint64_t*)0x7fff001fef38 = v8125;

    // 0x141706243: mov qword ptr [r9 + 0x120], r13
    *(uint8_t*)0x7fff001fef67 = t561;
    *(uint8_t*)0x7fff001fef66 = t562;
    *(uint8_t*)0x7fff001fef65 = t563;
    *(uint8_t*)0x7fff001fef64 = t564;
    *(uint8_t*)0x7fff001fef63 = t565;
    *(uint8_t*)0x7fff001fef62 = t566;
    *(uint8_t*)0x7fff001fef61 = t567;
    *(uint64_t*)0x7fff001fef60 = v8235;

    // 0x1417062ad: mov qword ptr [r9 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t568;
    *(uint8_t*)0x7fff001fefb6 = t569;
    *(uint8_t*)0x7fff001fefb5 = t570;
    *(uint8_t*)0x7fff001fefb4 = t571;
    *(uint8_t*)0x7fff001fefb3 = t572;
    *(uint8_t*)0x7fff001fefb2 = t573;
    *(uint8_t*)0x7fff001fefb1 = t574;
    *(uint64_t*)0x7fff001fefb0 = v8390;

    // 0x14170632e: mov qword ptr [r9 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t575;
    *(uint8_t*)0x7fff001fefde = t576;
    *(uint8_t*)0x7fff001fefdd = t577;
    *(uint8_t*)0x7fff001fefdc = t578;
    *(uint8_t*)0x7fff001fefdb = t579;
    *(uint8_t*)0x7fff001fefda = t580;
    *(uint8_t*)0x7fff001fefd9 = t581;
    *(uint64_t*)0x7fff001fefd8 = v8531;

    // 0x1403d569c: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3d;
    *(uint8_t*)0x7fff001fee39 = 0x56;
    *(uint64_t*)0x7fff001fee38 = 0x1403d56a1;

    // 0x1403d56a9: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3d;
    *(uint8_t*)0x7fff001feff9 = 0x56;
    *(uint64_t*)0x7fff001feff8 = 0x1403d56ad;

    // 0xd2398a20ef73a131: add byte ptr [rax], al
    *(uint8_t*)0xd2398a20ef73a131 = t582;
    *(uint8_t*)0xd2398a20ef73a131 = t582;

    // 0xd2398a20ef73a133: add byte ptr [rax], al
    *(uint8_t*)0xd2398a20ef73a131 = t583;
    *(uint8_t*)0xd2398a20ef73a131 = t583;

    // 0xd2398a20ef73a135: add byte ptr [rax], al
    *(uint8_t*)0xd2398a20ef73a131 = t584;
    *(uint8_t*)0xd2398a20ef73a131 = t584;

    // 0xd2398a20ef73a137: add byte ptr [rax], al
    *(uint8_t*)0xd2398a20ef73a131 = t585;
    *(uint8_t*)0xd2398a20ef73a131 = t585;

    // 0xd2398a20ef73a139: add byte ptr [rax], al
    *(uint8_t*)0xd2398a20ef73a131 = t586;
    *(uint8_t*)0xd2398a20ef73a131 = t586;

    // 0xd2398a20ef73a13b: add byte ptr [rax], al
    *(uint8_t*)0xd2398a20ef73a131 = t587;
    *(uint8_t*)0xd2398a20ef73a131 = t587;

    // 0xd2398a20ef73a13d: add byte ptr [rax], al
    *(uint8_t*)0xd2398a20ef73a131 = t588;
    *(uint8_t*)0xd2398a20ef73a131 = t588;

    // 0xd2398a20ef73a13f: add byte ptr [rax], al
    *(uint8_t*)0xd2398a20ef73a131 = t589;
    *(uint8_t*)0xd2398a20ef73a131 = t589;

    // 0xd2398a20ef73a141: add byte ptr [rax], al
    *(uint8_t*)0xd2398a20ef73a131 = t590;
    *(uint8_t*)0xd2398a20ef73a131 = t590;

    // 0xd2398a20ef73a143: add byte ptr [rax], al
    *(uint8_t*)0xd2398a20ef73a131 = t591;
    *(uint8_t*)0xd2398a20ef73a131 = t591;

    // 0xd2398a20ef73a145: add byte ptr [rax], al
    *(uint8_t*)0xd2398a20ef73a131 = t592;
    *(uint8_t*)0xd2398a20ef73a131 = t592;

    // 0xd2398a20ef73a147: add byte ptr [rax], al
    *(uint8_t*)0xd2398a20ef73a131 = t593;
    *(uint8_t*)0xd2398a20ef73a131 = t593;

    // 0xd2398a20ef73a149: add byte ptr [rax], al
    *(uint8_t*)0xd2398a20ef73a131 = t594;
    *(uint8_t*)0xd2398a20ef73a131 = t594;

    // 0xd2398a20ef73a14b: add byte ptr [rax], al
    *(uint8_t*)0xd2398a20ef73a131 = t595;
    *(uint8_t*)0xd2398a20ef73a131 = t595;

    // 0xd2398a20ef73a14d: add byte ptr [rax], al
    *(uint8_t*)0xd2398a20ef73a131 = t596;
    *(uint8_t*)0xd2398a20ef73a131 = t596;

    // 0xd2398a20ef73a14f: add byte ptr [rax], al
    *(uint8_t*)0xd2398a20ef73a131 = t597;
    *(uint8_t*)0xd2398a20ef73a131 = t597;

    // 0xd2398a20ef73a151: add byte ptr [rax], al
    *(uint8_t*)0xd2398a20ef73a131 = t598;
    *(uint8_t*)0xd2398a20ef73a131 = t598;

    // 0xd2398a20ef73a153: add byte ptr [rax], al
    *(uint8_t*)0xd2398a20ef73a131 = t599;
    *(uint8_t*)0xd2398a20ef73a131 = t599;

    // 0xd2398a20ef73a155: add byte ptr [rax], al
    *(uint8_t*)0xd2398a20ef73a131 = t600;
    *(uint8_t*)0xd2398a20ef73a131 = t600;

    // 0xd2398a20ef73a157: add byte ptr [rax], al
    *(uint8_t*)0xd2398a20ef73a131 = t601;
    *(uint8_t*)0xd2398a20ef73a131 = t601;

    // 0xd2398a20ef73a159: add byte ptr [rax], al
    *(uint8_t*)0xd2398a20ef73a131 = t602;
    *(uint8_t*)0xd2398a20ef73a131 = t602;

    // 0xd2398a20ef73a15b: add byte ptr [rax], al
    *(uint8_t*)0xd2398a20ef73a131 = t603;
    *(uint8_t*)0xd2398a20ef73a131 = t603;

    // 0xd2398a20ef73a15d: add byte ptr [rax], al
    *(uint8_t*)0xd2398a20ef73a131 = t604;
    *(uint8_t*)0xd2398a20ef73a131 = t604;

    // 0xd2398a20ef73a15f: add byte ptr [rax], al
    *(uint8_t*)0xd2398a20ef73a131 = t605;
    *(uint8_t*)0xd2398a20ef73a131 = t605;

    // 0xd2398a20ef73a161: add byte ptr [rax], al
    *(uint8_t*)0xd2398a20ef73a131 = t606;
    *(uint8_t*)0xd2398a20ef73a131 = t606;

    // 0xd2398a20ef73a163: add byte ptr [rax], al
    *(uint8_t*)0xd2398a20ef73a131 = t607;
    *(uint8_t*)0xd2398a20ef73a131 = t607;

    // 0xd2398a20ef73a165: add byte ptr [rax], al
    *(uint8_t*)0xd2398a20ef73a131 = t608;
    *(uint8_t*)0xd2398a20ef73a131 = t608;

    // 0xd2398a20ef73a167: add byte ptr [rax], al
    *(uint8_t*)0xd2398a20ef73a131 = t609;
    *(uint8_t*)0xd2398a20ef73a131 = t609;

    // 0xd2398a20ef73a169: add byte ptr [rax], al
    *(uint8_t*)0xd2398a20ef73a131 = t610;
    *(uint8_t*)0xd2398a20ef73a131 = t610;

    // 0xd2398a20ef73a16b: add byte ptr [rax], al
    *(uint8_t*)0xd2398a20ef73a131 = t611;
    *(uint8_t*)0xd2398a20ef73a131 = t611;

    // 0xd2398a20ef73a16d: add byte ptr [rax], al
    *(uint8_t*)0xd2398a20ef73a131 = t612;
    *(uint8_t*)0xd2398a20ef73a131 = t612;

    // 0xd2398a20ef73a16f: add byte ptr [rax], al
    *(uint8_t*)0xd2398a20ef73a131 = t613;
    *(uint8_t*)0xd2398a20ef73a131 = t613;

    // 0xd2398a20ef73a171: add byte ptr [rax], al
    *(uint8_t*)0xd2398a20ef73a131 = t614;
    *(uint8_t*)0xd2398a20ef73a131 = t614;

    // 0xd2398a20ef73a173: add byte ptr [rax], al
    *(uint8_t*)0xd2398a20ef73a131 = t615;
    *(uint8_t*)0xd2398a20ef73a131 = t615;

    // 0xd2398a20ef73a175: add byte ptr [rax], al
    *(uint8_t*)0xd2398a20ef73a131 = t616;
    *(uint8_t*)0xd2398a20ef73a131 = t616;

    // 0xd2398a20ef73a177: add byte ptr [rax], al
    *(uint8_t*)0xd2398a20ef73a131 = t617;
    *(uint8_t*)0xd2398a20ef73a131 = t617;

    // 0xd2398a20ef73a179: add byte ptr [rax], al
    *(uint8_t*)0xd2398a20ef73a131 = t618;
    *(uint8_t*)0xd2398a20ef73a131 = t618;

    // 0xd2398a20ef73a17b: add byte ptr [rax], al
    *(uint8_t*)0xd2398a20ef73a131 = t619;
    *(uint8_t*)0xd2398a20ef73a131 = t619;

    // 0xd2398a20ef73a17d: add byte ptr [rax], al
    *(uint8_t*)0xd2398a20ef73a131 = t620;
    *(uint8_t*)0xd2398a20ef73a131 = t620;

    // 0xd2398a20ef73a17f: add byte ptr [rax], al
    *(uint8_t*)0xd2398a20ef73a131 = t621;
    *(uint8_t*)0xd2398a20ef73a131 = t621;

    // 0xd2398a20ef73a181: add byte ptr [rax], al
    *(uint8_t*)0xd2398a20ef73a131 = t622;
    *(uint8_t*)0xd2398a20ef73a131 = t622;

    // 0xd2398a20ef73a183: add byte ptr [rax], al
    *(uint8_t*)0xd2398a20ef73a131 = t623;
    *(uint8_t*)0xd2398a20ef73a131 = t623;

    // 0xd2398a20ef73a185: add byte ptr [rax], al
    *(uint8_t*)0xd2398a20ef73a131 = t624;
    *(uint8_t*)0xd2398a20ef73a131 = t624;
```
